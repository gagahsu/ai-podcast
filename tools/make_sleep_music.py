"""合成助眠尾段的音樂（第二季起，接在「晚安，為什麼森林」之後）。

流程：mido 寫 MIDI → FluidSynth＋鋼琴 SoundFont 渲染 → numpy 合成很輕的和弦鋪底 →
scipy／pedalboard 做高通、殘響、低通（7 分鐘後慢慢變暗）→ 峰值 -3 dB。
同一個 --seed 一定生成同一首，所以音檔不必進版控，記下 seed 就能重做。

結構（10 分鐘，升 F 大調五聲音階，3/4 拍、約 52 BPM）：
    0:00–3:00 安撫期：固定和弦 I–vi–IV–Vsus4，主旋律 A／回應句 B 重複（帶小變化）＋輕柔的低音根音
    3:00–7:00 沉澱期：慢慢放慢、改用隨機和弦，只剩主旋律片段，越來越稀疏、力度慢慢降低
    7:00–10:00 入睡期：只剩零星的柔和單音和長留白
檔案本身不淡出：節目組裝時 `[背景 停 180秒]` 會從 7:00 淡出到 10:00。

需要：
    py -m pip install mido scipy pedalboard numpy
    FluidSynth（https://github.com/FluidSynth/fluidsynth/releases ，Windows 版解壓縮即可）
    鋼琴 SoundFont：FreePats「Upright Piano KW」（CC0）
        https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html#UprightKW
路徑可用 .env 或環境變數 FLUIDSYNTH、PIANO_SF2 指定。

用法：
    py tools/make_sleep_music.py                       # 10 分鐘 → assets/sleep_music.flac（單聲道）
    py tools/make_sleep_music.py --minutes 2 --out build/preview.flac
"""

import argparse
import os
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import mido
import numpy as np
from pedalboard import Pedalboard, Reverb
from scipy.signal import butter, sosfilt, sosfilt_zi

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from generate_episode import find_ffmpeg  # noqa: E402  不寫死 ffmpeg（PATH 上有不能用的舊版）

SR = 44100
BPM = 52
BEAT = 60 / BPM
BAR = 3 * BEAT                      # 3/4 拍，搖籃曲的搖擺感
TPB = 480                           # MIDI 每拍 tick 數

HOME = Path.home()
DEFAULT_FS = HOME / "tools/fluidsynth/fluidsynth-v2.6.3-win10-x64-cpp11/bin/fluidsynth.exe"
DEFAULT_SF2 = HOME / "tools/soundfonts/UprightPianoKW/UprightPianoKW-SF2-20220221/UprightPianoKW-20220221.sf2"

# 和弦：根音（低音聲部，放在 44–56 之間，高通濾波 85Hz 不會削到）、鋪底的排法、旋律可用的和弦音（音級）
CHORDS = {
    "I":     {"bass": 54, "pad": [54, 58, 61, 66], "tones": {6, 10, 1}},    # F#  A# C#
    "IV":    {"bass": 47, "pad": [54, 59, 63, 66], "tones": {11, 3, 6}},    # B   D# F#
    "vi":    {"bass": 51, "pad": [54, 58, 61, 63], "tones": {3, 6, 10}},    # D#m F# A#
    "ii":    {"bass": 56, "pad": [56, 59, 63, 68], "tones": {8, 11, 3}},    # G#m B  D#
    "Vsus4": {"bass": 49, "pad": [56, 61, 66, 73], "tones": {1, 6, 8}},     # C#sus4 C# F# G#（沒有導音，張力很低）
}
# 前 3 分鐘固定循環的和弦進行（每個和弦兩小節，一輪 8 小節），讓開頭像「一首歌」
FIXED = ["I", "vi", "IV", "Vsus4"]
# 3 分鐘後慢慢改用這些隨機的進行，打破規律
PROGRESSIONS = [
    ["I", "IV", "I", "I"], ["I", "vi", "IV", "I"], ["I", "IV", "ii", "I"], ["vi", "IV", "I", "I"],
]
# 前 3 分鐘的曲式：主旋律 A 和回應句 B，加撇號的是小變化版
FORM = ["A", "A'", "B", "A'", "B'", "A'", "A'"]
# 升 F 大調五聲音階（F# G# A# C# D#），旋律只用這些音，怎麼疊都不會不和諧
MEL_LO, MEL_HI = 61, 76
PENTA = [m for m in range(MEL_LO, MEL_HI + 1) if (m - 66) % 12 in (0, 2, 4, 7, 9)]
# 每小節的節奏型（以拍為單位的音長），3/4 拍常見的搖籃曲節奏；句尾的小節用比較長的音
BAR_PATTERNS = [[2, 1], [1, 1, 1], [1.5, 0.5, 1], [2, 1]]
END_PATTERNS = [[3], [2, 1]]


def load_env():
    env = Path(__file__).resolve().parent.parent / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))


def phase(t, total):
    """回傳 (階段, 階段內進度 0–1)。總長不是 10 分鐘時按比例縮放。"""
    a, b = total * 0.3, total * 0.7
    if t < a:
        return "soothe", t / a
    if t < b:
        return "settle", (t - a) / (b - a)
    return "sleep", (t - b) / (total - b)


class Score:
    """收集音符（秒、MIDI 音高、力度、長度），最後一次寫成 MIDI。"""

    def __init__(self, rng):
        self.rng = rng
        self.notes = []      # (start, pitch, vel, dur)
        self.pedal = []      # (time, down?)
        self.last_mel = None  # 上一個旋律音（避免連續同音）

    def add(self, t, pitch, vel, dur, jitter=0.018):
        # 人性化：觸鍵時間和力度都帶一點隨機偏移
        t = max(0.0, t + self.rng.normal(0, jitter))
        vel = int(np.clip(vel + self.rng.normal(0, 3), 8, 90))
        self.notes.append((t, pitch, vel, dur))

    def write_midi(self, path, attack=0):
        mid = mido.MidiFile(ticks_per_beat=TPB)
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
        tr.append(mido.Message("program_change", program=0, time=0))
        if attack:
            # 消除琴槌敲擊感、讓音慢慢浮出來：用 SoundFont NRPN（99=120、98=產生器 34 attackVolEnv）把每個音的
            # 音量包絡起音拉長。實測比壓縮器有效：壓縮器（attack 2ms、release 150ms）會連琴身一起壓，
            # 起音／琴身的比例完全沒變；這個做法 3500 時從 9 dB 降到約 -4 dB。取樣本身會衰減，
            # 所以起音再長，峰值也大約停在 200–250ms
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


def pick(prev, ch, rng, chord_tone, allow_repeat=False):
    """挑下一個旋律音：約 80% 級進（五聲音階的相鄰音），20% 小跳（隔一個音）。
    不會連續兩個同音（allow_repeat 只給句尾用，機率很低）；強拍偏好和弦音；音域中間的音比較常用。"""
    i = PENTA.index(prev) if prev in PENTA else int(np.argmin([abs(m - prev) for m in PENTA]))
    cand, w = [], []
    for step, weight in ((-1, 4), (1, 4), (-2, 1), (2, 1), (0, 0.3 if allow_repeat else 0)):
        j = i + step
        if weight and 0 <= j < len(PENTA):
            m = PENTA[j]
            if chord_tone and m % 12 in ch["tones"]:
                weight *= 4
            weight *= np.exp(-((m - 68) / 9) ** 2)      # 別一直往音域邊緣飄
            cand.append(m)
            w.append(weight)
    w = np.array(w)
    return int(rng.choice(cand, p=w / w.sum()))


def make_fragment(rng, ch, prev, bars=2, end=False):
    """兩小節（一個和弦）的旋律片段：[(拍位置, 音高, 拍長, 強拍?, 句尾?)]，回傳 (片段, 最後一個音)。"""
    frag, pos = [], 0.0
    for b in range(bars):
        last_bar = b == bars - 1
        pat = END_PATTERNS[rng.integers(len(END_PATTERNS))] if last_bar else \
            BAR_PATTERNS[rng.integers(len(BAR_PATTERNS))]
        if last_bar and end:
            pat = [3]
        for j, dur in enumerate(pat):
            is_end = last_bar and j == len(pat) - 1
            prev = pick(prev, ch, rng, chord_tone=(j == 0 or is_end), allow_repeat=is_end)
            frag.append((pos, prev, dur, j == 0, is_end))
            pos += dur
    return frag, prev


def make_theme(rng, start):
    """一整輪固定和弦（8 小節）的主旋律。"""
    theme, prev = [], start
    for k, name in enumerate(FIXED):
        frag, prev = make_fragment(rng, CHORDS[name], prev, end=(k == len(FIXED) - 1))
        theme.append(frag)
    # 主旋律會重複：結尾的音不能跟開頭的音一樣，否則接下一輪時會連續兩個同音
    for _ in range(50):
        if theme[-1][-1][1] != theme[0][0][1]:
            break
        theme[-1], _p = make_fragment(rng, CHORDS[FIXED[-1]], theme[-2][-1][1], end=True)
    return theme


def vary(theme, rng, amount=0.15):
    """小變化：弱拍的音偶爾換成相鄰的五聲音階音（不跟前一個音相同），強拍和句尾不動。"""
    flat = [(k, n) for k, frag in enumerate(theme) for n in frag]
    pitches = [n[1] for _, n in flat]
    for i, (_, (pos, p, dur, strong, end)) in enumerate(flat):
        if not strong and not end and rng.random() < amount:
            j = PENTA.index(p)
            # 換過的音不能跟前一個、後一個音相同
            near = {pitches[i - 1] if i else None, pitches[i + 1] if i + 1 < len(pitches) else None}
            opts = [PENTA[x] for x in (j - 1, j + 1) if 0 <= x < len(PENTA) and PENTA[x] not in near]
            if opts:
                pitches[i] = int(rng.choice(opts))
    out = [[] for _ in theme]
    for (k, (pos, _, dur, strong, end)), p in zip(flat, pitches):
        out[k].append((pos, p, dur, strong, end))
    return out


def play(sc, t0, frag, vel, beat, density, rng):
    """彈一個片段。density < 1 時隨機拿掉弱拍的音（留白）；beat 拉長就是放慢。"""
    for pos, p, dur, strong, end in frag:
        if not strong and rng.random() > density:
            continue
        if p == sc.last_mel:          # 片段接在別的句子後面時，避免跟上一個旋律音相同
            j = PENTA.index(p)
            p = PENTA[j + 1] if j + 1 < len(PENTA) and (j == 0 or rng.random() < 0.5) else PENTA[j - 1]
        accent = 3 if strong else 0
        sc.add(t0 + pos * beat, p, vel + accent - (3 if end else 0), dur * beat * 1.15)
        sc.last_mel = p


def compose(total, rng):
    """寫出鋼琴的 MIDI 音符，並回傳和弦時間表給鋪底用。"""
    sc = Score(rng)
    themes = {"A": make_theme(rng, 68), "B": make_theme(rng, 73)}   # B 從高一點的音開始，當作回應句
    motif = dict(zip(FIXED, themes["A"]))                           # 3 分鐘後只剩主旋律的片段
    chords = []          # (start, end, name)
    t, prev = 0.0, 68
    cycle = 0            # 前 3 分鐘第幾輪
    queue = []           # 接下來的 (和弦, 旋律片段或 None)

    while t < total - 4:
        ph, x = phase(t, total)
        if not queue:
            if ph == "soothe":
                label = FORM[min(cycle, len(FORM) - 1)]
                theme = themes[label[0]]
                if "'" in label:
                    theme = vary(theme, rng)
                queue = list(zip(FIXED, theme))
                cycle += 1
            else:
                # 3 分鐘後：固定進行的機會越來越低，打破規律
                use_fixed = ph == "settle" and rng.random() > x
                names = FIXED if use_fixed else PROGRESSIONS[rng.integers(len(PROGRESSIONS))]
                queue = [(n, motif.get(n)) for n in names]
        name, frag = queue.pop(0)
        ch = CHORDS[name]
        stretch = 1.0 if ph == "soothe" else (1 + 0.3 * x if ph == "settle" else 1.3)   # 漸漸放慢
        beat = BEAT * stretch
        span = 2 * 3 * beat * (2 if ph == "sleep" else 1)       # 入睡期和弦換得更慢
        chords.append((t, min(t + span, total), name))
        # 換和弦時重踩延音踏板，聲音溫暖又不糊
        sc.pedal += [(max(0, t - 0.05), False), (t + 0.08, True)]

        if ph == "soothe":
            sc.add(t, ch["bass"], 30, span * 0.95)
            if rng.random() < 0.5:                              # 偶爾在第二小節輕輕補一個五度
                sc.add(t + 4 * beat, ch["bass"] + 7, 25, 3 * beat)
            play(sc, t, frag, 40, beat, 1.0, rng)
            prev = sc.last_mel
        elif ph == "settle":
            vel_mel, vel_bass = 38 - 12 * x, 28 - 8 * x          # 力度慢慢降低
            if rng.random() < 1 - 0.5 * x:                      # 低音越來越少
                sc.add(t, ch["bass"], vel_bass, span * 0.95)
            if rng.random() < 0.85 - 0.45 * x:                  # 越後面越常整句留白
                if frag is None or rng.random() < 0.3 + 0.5 * x:
                    frag, _ = make_fragment(rng, ch, sc.last_mel or prev)   # 自由的句子
                play(sc, t, frag, vel_mel, beat, 1 - 0.6 * x, rng)
                prev = sc.last_mel
        else:  # sleep：只剩零星單音
            vel = 26 - 7 * x
            k = t + rng.uniform(0.5, 2.5)
            while k < t + span - 2:
                if rng.random() < 0.75 - 0.35 * x:
                    prev = pick(sc.last_mel or prev, ch, rng, chord_tone=True)
                    sc.add(k, prev, vel, 6.0, jitter=0.03)
                    sc.last_mel = prev
                k += rng.uniform(6, 12) * (1 + 0.5 * x)
        t += span
    sc.pedal.append((total, False))
    return sc, chords


def render(midi, out, fluidsynth, sf2):
    cmd = [str(fluidsynth), "-ni", "-q", "-R", "0", "-C", "0", "-g", "0.8",
           "-r", str(SR), "-F", str(out), str(sf2), str(midi)]
    subprocess.run(cmd, check=True)


def read_wav(path):
    with wave.open(str(path)) as w:
        ch = w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
    return x.reshape(-1, ch) if ch > 1 else np.stack([x, x], 1)


def pad_layer(chords, n, rng):
    """很輕、很乾淨的和弦鋪底：每個音兩條微微走音的正弦波＋一點二次泛音，換和弦時 4 秒交叉。"""
    out = np.zeros((n, 2), np.float32)
    xf = 4.0
    for start, end, name in chords:
        s, e = int(start * SR), min(n, int((end + xf) * SR))
        if s >= n:
            break
        t = np.arange(e - s) / SR
        sig = np.zeros(e - s)
        for m in CHORDS[name]["pad"]:
            f = 440 * 2 ** ((m - 69) / 12)
            for c in (-3, 3):
                ff = f * 2 ** (c / 1200)
                ph = rng.uniform(0, 6.3)
                sig += np.sin(2 * np.pi * ff * t + ph) + 0.12 * np.sin(4 * np.pi * ff * t + ph)
        env = np.ones(e - s)
        k = min(int(xf * SR), len(env) // 2)
        r = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
        env[:k] = r
        env[-k:] = r[::-1]
        sig *= env
        out[s:e, 0] += sig * 0.95
        out[s:e, 1] += sig
    return out / np.abs(out).max()


def time_varying_lowpass(x, total, start_hz=1000, end_hz=700, order=2):
    """低通：前 70% 固定在 start_hz，入睡期（7:00 起）慢慢降到 end_hz，像慢慢睡著時聲音變遠。
    這套鋼琴音色只有兩個力度層（約 80 以上才換成較亮的取樣），我們的力度都在弱音層，
    再降力度只會變小聲、不會變悶（實測），所以「霧面悶暖」靠濾波：1kHz 以上的清脆泛音直接磨圓。"""
    block = 2048
    y = np.empty_like(x)
    zi = None
    for s in range(0, len(x), block):
        t = s / SR
        _, p = phase(t, total)
        hz = start_hz if t < total * 0.7 else start_hz * (end_hz / start_hz) ** p
        sos = butter(order, hz, "low", fs=SR, output="sos")
        if zi is None:      # 濾波器狀態只初始化一次，之後逐塊延續，換截止頻率才不會有爆音
            zi = np.repeat(sosfilt_zi(sos)[:, :, None], 2, axis=2) * x[0]
        seg, zi = sosfilt(sos, x[s:s + block], axis=0, zi=zi)
        y[s:s + block] = seg
    return y


def main():
    load_env()
    ap = argparse.ArgumentParser(description="合成助眠尾段音樂")
    ap.add_argument("--minutes", type=float, default=10.08,
                    help="長度（預設 10 分 05 秒：尾段 420＋180 秒，多 5 秒避免背景循環繞回開頭）")
    ap.add_argument("--seed", type=int, default=14)
    ap.add_argument("--pad-db", type=float, default=-20, help="鋪底相對鋼琴的音量（dB），越負越輕")
    ap.add_argument("--attack", type=int, default=5500,
                    help="琴聲起音拉長的量（SoundFont attackVolEnv 偏移，timecents）：0＝原本約 10ms、"
                         "3500≈30ms（v3）、5000 起音約 250ms 才到峰值、6000 以上音會撐住不衰減、不像鋼琴")
    ap.add_argument("--tremolo-hz", type=float, default=8.0, help="琴聲輕微閃動的速度（次／秒）")
    ap.add_argument("--tremolo-depth", type=float, default=0.10,
                    help="閃動的深度（0＝不閃動；0.10＝音量上下約 10%%，照〈月光森林搖籃曲〉量出來的）")
    ap.add_argument("--out", default="assets/sleep_music.flac", help="副檔名決定格式（.flac／.wav／.mp3）")
    ap.add_argument("--stereo", action="store_true", help="輸出立體聲（預設單聲道）")
    a = ap.parse_args()

    fs = Path(os.environ.get("FLUIDSYNTH", DEFAULT_FS))
    sf2 = Path(os.environ.get("PIANO_SF2", DEFAULT_SF2))
    for p, what in ((fs, "FluidSynth"), (sf2, "鋼琴 SoundFont")):
        if not p.exists():
            sys.exit(f"找不到 {what}：{p}（見檔案開頭的說明）")

    total = a.minutes * 60
    rng = np.random.default_rng(a.seed)
    score, chords = compose(total, rng)

    with tempfile.TemporaryDirectory() as tmp:
        midi, raw = Path(tmp) / "piano.mid", Path(tmp) / "piano.wav"
        score.write_midi(midi, attack=a.attack)
        render(midi, raw, fs, sf2)
        piano = read_wav(raw)

    n = int(total * SR)
    piano = np.pad(piano, ((0, max(0, n - len(piano))), (0, 0)))[:n]
    if a.tremolo_depth:     # 很輕的音量閃動，給琴聲一點溫暖的「呼吸感」（只加在鋼琴上）
        t = np.arange(n) / SR
        piano = piano * (1 + a.tremolo_depth * np.sin(2 * np.pi * a.tremolo_hz * t))[:, None]
    rms = np.sqrt(np.mean(piano[np.abs(piano).max(1) > 10 ** (-50 / 20)] ** 2))
    pad = pad_layer(chords, n, rng)
    pad *= rms / np.sqrt(np.mean(pad ** 2)) * 10 ** (a.pad_db / 20)
    x = (piano + pad).astype(np.float32)

    # 高通 85Hz（4 階）：濾掉悶悶的低頻轟鳴；低音聲部最低 G#2 ≈ 104Hz，不受影響
    x = sosfilt(butter(4, 85, "high", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    # 把鋼琴「往後推」：濕聲多、乾聲少、高頻衰減多，像從隔壁房間或棉被外傳進來
    board = Pedalboard([Reverb(room_size=0.65, damping=0.85, wet_level=0.5, dry_level=0.65, width=0.9)])
    x = board(x.T.copy(), SR).T
    x = time_varying_lowpass(x, total)

    if not a.stereo:        # 節目最後輸出單聲道，素材存單聲道就好，檔案小一半
        x = x.mean(1, keepdims=True)
    x = x / np.abs(x).max() * 10 ** (-3 / 20)          # 峰值 -3 dB
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    # 交給 ffmpeg 依副檔名編碼（.flac 無損壓縮，約 WAV 的三分之一）
    ffmpeg = find_ffmpeg()
    subprocess.run([ffmpeg, "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", str(x.shape[1]),
                    "-i", "-", str(out)], input=pcm.tobytes(), check=True)
    mb = out.stat().st_size / 1e6
    print(f"已寫出 {out}（{total / 60:.2f} 分鐘，{mb:.1f} MB，seed={a.seed}，{len(score.notes)} 個鋼琴音）")


if __name__ == "__main__":
    main()
