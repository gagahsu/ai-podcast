"""合成「循環型」助眠音樂：照 sample.m4a 的風格做一首約 2 分半的曲子，再重複接成需要的長度。

sample.m4a 前 10 分鐘的分析結果（2026-12-01）：
    - 一首 151.7 秒的曲子重複播放（自相關 0.99），每輪結尾淡出約 5 秒再從頭開始
    - C 大調，主要用 C E F D G A，B 很少（沒有導音，不緊張）
    - 能量 62% 在 300Hz 以下、3kHz 以上幾乎沒有：很暗、很溫暖
    - 400–1400Hz 一條連音旋律＋中音域分解和弦＋厚低音鋪底；約 16 秒一組樂句，「厚」「薄」交替
    - 音符間隔多半 0.21／0.45 秒（約 64–68 BPM 的十六分／八分音符）、立體聲很寬、音量平均
這裡只模仿這些「風格參數」，旋律和和弦進行是自己隨機生成的，不抄原曲。

結構（64 BPM、4/4，一小節一個和弦，4 小節一組樂句，共 40 小節 ≈ 150 秒＋殘響尾巴）：
    薄（旋律＋輕的分解和弦）與厚（再加低音、鋪底、次低音）交替，最後一句淡出、停在 C。

需要：跟 make_sleep_music.py 一樣（mido、scipy、pedalboard、numpy、FluidSynth、鋼琴 SoundFont）。

用法：
    py tools/make_loop_music.py                                   # 一輪 → build/loop_music.flac（立體聲）
    py tools/make_loop_music.py --repeat 4 --out build/loop_10min.flac
    py tools/make_loop_music.py --seed 3                          # 換一首
"""

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import mido
import numpy as np
from pedalboard import Compressor, Pedalboard, Reverb
from scipy.signal import butter, sosfilt

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_episode import find_ffmpeg  # noqa: E402
from make_sleep_music import DEFAULT_FS, DEFAULT_SF2, SR, load_env, read_wav, render  # noqa: E402

BPM = 64
BEAT = 60 / BPM
BAR = 4 * BEAT
TPB = 480
SCALE_PC = (0, 2, 4, 5, 7, 9)                    # C 大調去掉 B（六聲音階）
MEL = [m for m in range(67, 87) if m % 12 in SCALE_PC]   # G4–D6，約 390–1170Hz

# 根音（低音）、鋪底、分解和弦的音、旋律強拍偏好的和弦音
CHORDS = {
    "C":     {"bass": 36, "pad": [48, 55, 60, 64], "arp": [60, 64, 67, 72], "tones": {0, 4, 7}},
    "Cadd9": {"bass": 36, "pad": [48, 55, 62, 64], "arp": [60, 62, 64, 67], "tones": {0, 2, 4, 7}},
    "Am":    {"bass": 45, "pad": [45, 52, 57, 60], "arp": [57, 60, 64, 69], "tones": {9, 0, 4}},
    "F":     {"bass": 41, "pad": [41, 53, 57, 60], "arp": [57, 60, 65, 69], "tones": {5, 9, 0}},
    "Fadd9": {"bass": 41, "pad": [41, 53, 55, 57], "arp": [55, 57, 60, 65], "tones": {5, 9, 0, 7}},
    "Dm7":   {"bass": 38, "pad": [50, 53, 57, 60], "arp": [57, 60, 62, 65], "tones": {2, 5, 9, 0}},
    "Gsus4": {"bass": 43, "pad": [43, 55, 60, 62], "arp": [55, 60, 62, 67], "tones": {7, 0, 2}},
}
PROG = {
    "A": ["C", "Am", "F", "Gsus4"],
    "B": ["F", "Cadd9", "Dm7", "Gsus4"],
    "C": ["Am", "Fadd9", "C", "Gsus4"],
    "END": ["F", "Gsus4", "C", "C"],
}
# (樂句, 厚／薄)：約 15 秒一句、厚薄交替，像 sample 頻譜看到的
FORM = [("A", "thin"), ("A", "full"), ("B", "full"), ("B", "thin"), ("A", "full"),
        ("C", "thin"), ("B", "full"), ("A", "full"), ("C", "thin"), ("END", "thin")]
BAR_RHYTHMS = [[2, 2], [1, 1, 2], [3, 1], [1.5, 0.5, 2], [2, 1, 1]]
END_RHYTHMS = [[4], [2, 2]]
TAIL_SEC = 4.0          # 最後一個音之後留給殘響的長度
FADE_SEC = 7.0          # 每輪結尾淡出的長度（sample 約 5–8 秒）


class Score:
    def __init__(self, rng):
        self.rng, self.notes, self.pedal = rng, [], []

    def add(self, t, pitch, vel, dur, jitter=0.015):
        t = max(0.0, t + self.rng.normal(0, jitter))
        vel = int(np.clip(vel + self.rng.normal(0, 2.5), 8, 80))
        self.notes.append((t, pitch, vel, dur))

    def write_midi(self, path, attack):
        mid = mido.MidiFile(ticks_per_beat=TPB)
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
        tr.append(mido.Message("program_change", program=0, time=0))
        if attack:      # 拉長起音、去掉琴槌感（做法和實測見 make_sleep_music.py）
            v = 8192 + attack
            for cc, val in ((99, 120), (98, 34), (6, v >> 7), (38, v & 127)):
                tr.append(mido.Message("control_change", control=cc, value=val, time=0))
        ev = []
        for t, p, v, d in self.notes:
            ev.append((t, 1, mido.Message("note_on", note=p, velocity=v)))
            ev.append((t + d, 0, mido.Message("note_off", note=p, velocity=0)))
        for t, down in self.pedal:
            ev.append((t, 2, mido.Message("control_change", control=64, value=100 if down else 0)))
        ev.sort(key=lambda e: (e[0], e[1]))
        last = 0
        for t, _, msg in ev:
            tick = int(round(t / BEAT * TPB))
            msg.time = max(0, tick - last)
            last = max(last, tick)
            tr.append(msg)
        mid.save(path)


def pick(prev, tones, rng, strong):
    """級進為主（相鄰音權重 4、跳一個音權重 1），強拍偏好和弦音，不連續同音，往音域中間靠。"""
    i = MEL.index(prev) if prev in MEL else int(np.argmin([abs(m - prev) for m in MEL]))
    cand, w = [], []
    for step, weight in ((-1, 4), (1, 4), (-2, 1), (2, 1)):
        j = i + step
        if 0 <= j < len(MEL):
            m = MEL[j]
            if strong and m % 12 in tones:
                weight *= 4
            weight *= np.exp(-((m - 74) / 7) ** 2)
            cand.append(m)
            w.append(weight)
    w = np.array(w)
    return int(rng.choice(cand, p=w / w.sum()))


def make_melody(prog, rng, start):
    """一句（4 小節）旋律：[(拍位置, 音高, 拍長, 強拍?)]。"""
    out, pos, prev = [], 0.0, start
    for b, name in enumerate(prog):
        rhythm = END_RHYTHMS[rng.integers(2)] if b == 3 else BAR_RHYTHMS[rng.integers(len(BAR_RHYTHMS))]
        for j, d in enumerate(rhythm):
            prev = pick(prev, CHORDS[name]["tones"], rng, strong=(j == 0))
            out.append((pos, prev, d, j == 0))
            pos += d
    return out


def vary(mel, rng, amount=0.2):
    """弱拍的音偶爾換成相鄰音階音，強拍不動。"""
    out = []
    for k, (pos, p, d, strong) in enumerate(mel):
        if not strong and rng.random() < amount:
            j = MEL.index(p)
            near = {mel[k - 1][1] if k else None, mel[k + 1][1] if k + 1 < len(mel) else None}
            opts = [MEL[x] for x in (j - 1, j + 1) if 0 <= x < len(MEL) and MEL[x] not in near]
            if opts:
                p = int(rng.choice(opts))
        out.append((pos, p, d, strong))
    return out


def compose(rng):
    sc = Score(rng)
    themes = {"A": make_melody(PROG["A"], rng, 72), "B": make_melody(PROG["B"], rng, 77),
              "C": make_melody(PROG["C"], rng, 76), "END": make_melody(PROG["END"], rng, 74)}
    # 結尾最後一個音落在 C（主音），聽起來「結束了」
    end = themes["END"]
    end[-1] = (end[-1][0], min((m for m in MEL if m % 12 == 0), key=lambda m: abs(m - end[-2][1])),
               end[-1][2], end[-1][3])
    seen = set()
    bars = []           # (start, chord, full?) 給鋪底用
    t = 0.0
    for idx, (name, kind) in enumerate(FORM):
        full = kind == "full"
        mel = vary(themes[name], rng) if name in seen else themes[name]
        seen.add(name)
        last = idx == len(FORM) - 1
        for b, ch_name in enumerate(PROG[name]):
            ch = CHORDS[ch_name]
            t0 = t + b * BAR
            bars.append((t0, ch_name, full))
            sc.pedal += [(max(0, t0 - 0.05), False), (t0 + 0.08, True)]
            final_bar = last and b == 3
            if full:
                sc.add(t0, ch["bass"], 30, BAR * 0.98)                      # 低音根音
                sc.add(t0 + 2 * BEAT, ch["bass"] + 12, 20, 2 * BEAT)        # 第三拍輕輕補高八度
            # 分解和弦：厚的段落八分音符、薄的段落四分音符；最後一小節只彈一次就停
            arp = ch["arp"]
            if final_bar:
                steps = [(0, 0)]
            elif full:
                steps = [(k * 0.5, [0, 1, 2, 3, 2, 1, 2, 1][k]) for k in range(8)]
            else:
                steps = [(k, [0, 2, 1, 2][k]) for k in range(4)]
            for pos, i in steps:
                sc.add(t0 + pos * BEAT, arp[i], (24 if full else 20) - (2 if pos % 1 else 0),
                       (0.5 if full else 1) * BEAT * 1.6)
        for pos, p, d, strong in mel:                                       # 旋律
            fade = 1 - 0.35 * (pos / 16) if last else 1
            sc.add(t + pos * BEAT, p, int((40 if full else 36) * fade) + (3 if strong else 0), d * BEAT * 1.1)
        t += 4 * BAR
    sc.pedal.append((t + TAIL_SEC, False))
    return sc, bars, t


def pad_layer(bars, n, rng):
    """溫暖鋪底＋次低音（薄的段落都比較輕）。每個和弦微微走音的兩條正弦波，換和弦時 2 秒交叉。"""
    pad = np.zeros((n, 2), np.float32)
    sub = np.zeros(n, np.float32)
    xf = 2.0
    for start, name, full in bars:
        s, e = int(start * SR), min(n, int((start + BAR + xf) * SR))
        tt = np.arange(e - s) / SR
        env = np.ones(e - s)
        k = min(int(xf * SR), len(env) // 2)
        r = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
        env[:k], env[-k:] = r, r[::-1]
        sig_l, sig_r = np.zeros(e - s), np.zeros(e - s)
        for m in CHORDS[name]["pad"]:
            f = 440 * 2 ** ((m - 69) / 12)
            for c, side in ((-4, 0), (4, 1)):         # 左右各一條、走音方向相反 → 立體聲變寬
                ff = f * 2 ** (c / 1200)
                ph = rng.uniform(0, 6.3)
                v = np.sin(2 * np.pi * ff * tt + ph) + 0.1 * np.sin(4 * np.pi * ff * tt + ph)
                (sig_l if side == 0 else sig_r)[:] += v
        g = 1.0 if full else 0.7
        pad[s:e, 0] += sig_l * env * g
        pad[s:e, 1] += sig_r * env * g
        f = 440 * 2 ** ((CHORDS[name]["bass"] - 69) / 12)        # 薄的段落次低音也留一點，厚薄差不要太大
        sub[s:e] += np.sin(2 * np.pi * f * tt) * env * (1.0 if full else 0.5)
    return pad / np.abs(pad).max(), sub / max(1e-9, np.abs(sub).max())


def main():
    load_env()
    ap = argparse.ArgumentParser(description="合成循環型助眠音樂（sample.m4a 風格）")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--repeat", type=int, default=1, help="整首重複幾輪（sample 是同一首一直重複）")
    ap.add_argument("--pad-db", type=float, default=-4, help="鋪底相對鋼琴（dB）")
    ap.add_argument("--sub-db", type=float, default=-3, help="次低音相對鋼琴（dB）；sample 300Hz 以下佔 62%%，要很厚")
    ap.add_argument("--lowpass", type=float, default=2200, help="低通截止頻率（Hz），sample 3kHz 以上幾乎沒有聲音")
    ap.add_argument("--attack", type=int, default=5000, help="琴聲起音拉長的量（見 make_sleep_music.py）")
    ap.add_argument("--out", default="build/loop_music.flac")
    a = ap.parse_args()

    fs = Path(os.environ.get("FLUIDSYNTH", DEFAULT_FS))
    sf2 = Path(os.environ.get("PIANO_SF2", DEFAULT_SF2))
    for p, what in ((fs, "FluidSynth"), (sf2, "鋼琴 SoundFont")):
        if not p.exists():
            sys.exit(f"找不到 {what}：{p}（見 make_sleep_music.py 開頭的說明）")

    rng = np.random.default_rng(a.seed)
    score, bars, music_len = compose(rng)
    total = music_len + TAIL_SEC
    n = int(total * SR)
    with tempfile.TemporaryDirectory() as tmp:
        midi, raw = Path(tmp) / "piano.mid", Path(tmp) / "piano.wav"
        score.write_midi(midi, attack=a.attack)
        render(midi, raw, fs, sf2)
        piano = read_wav(raw)
    piano = np.pad(piano, ((0, max(0, n - len(piano))), (0, 0)))[:n]

    rms = np.sqrt(np.mean(piano[np.abs(piano).max(1) > 10 ** (-50 / 20)] ** 2))
    pad, sub = pad_layer(bars, n, rng)
    pad *= rms / np.sqrt(np.mean(pad ** 2)) * 10 ** (a.pad_db / 20)
    sub_rms = np.sqrt(np.mean(sub[np.abs(sub) > 1e-3] ** 2))
    sub = sub * rms / sub_rms * 10 ** (a.sub_db / 20)
    x = (piano + pad + sub[:, None]).astype(np.float32)

    x = sosfilt(butter(2, 30, "high", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    x = x / np.abs(x).max() * 10 ** (-6 / 20)       # 先定好音量，壓縮器的門檻才有意義
    # 輕壓縮讓厚薄段落的音量差小一點（sample 的響度範圍只有 5.8 LU）
    board = Pedalboard([Reverb(room_size=0.75, damping=0.8, wet_level=0.45, dry_level=0.7, width=1.0),
                        Compressor(threshold_db=-20, ratio=2, attack_ms=80, release_ms=600)])
    x = board(x.T.copy(), SR).T
    x = sosfilt(butter(2, a.lowpass, "low", fs=SR, output="sos"), x, axis=0)

    # 每輪結尾淡出（sample 也是淡出後重新開始），開頭 50ms 淡入避免爆音
    env = np.ones(n)
    f = int(FADE_SEC * SR)
    env[-f:] = np.cos(np.linspace(0, np.pi / 2, f)) ** 2
    env[:int(0.05 * SR)] = np.linspace(0, 1, int(0.05 * SR))
    x = x * env[:, None]
    x = np.tile(x, (a.repeat, 1))

    x = x / np.abs(x).max() * 10 ** (-3 / 20)
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([find_ffmpeg(), "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2",
                    "-i", "-", str(out)], input=pcm.tobytes(), check=True)
    print(f"完成：{out}（每輪 {total:.1f} 秒 × {a.repeat} 輪 = {total * a.repeat / 60:.1f} 分鐘，seed {a.seed}）")


if __name__ == "__main__":
    main()
