# 為什麼森林（暫定名）｜第 12 集：為什麼貓咪會呼嚕呼嚕？

- 目標聽眾：3–6 歲，睡前在床上聽
- 預估長度：約 8–10 分鐘（慢速朗讀＋停頓，實際以生成結果為準）
- 本集知識點：貓咪的呼嚕聲是從喉嚨裡發出來的；吸氣、吐氣的時候都會呼嚕，所以可以一直不停，而且嘴巴是閉著的；小貓咪出生沒幾天就會呼嚕，喝奶的時候也會呼嚕；貓咪覺得舒服、安心的時候，常常會呼嚕呼嚕

## 角色設定

同第 1 集（旁白、栗栗、棉棉、咕咕爺爺），聲音設定見 `generate_episode.py` 的 `CHARACTERS`。

固定設定：每集栗栗會帶著一個「為什麼」去找咕咕爺爺，最後在樹洞裡睡著。咕咕爺爺總是最後一個說晚安的角色。

## 腳本格式說明（程式會讀）

- `@角色 {style} 台詞` → 一句語音；style 用簡短英文（官方建議），例如 {warm, slow}
- 台詞裡可以放英文的聲音標記：`<short pause>`、`<long pause>`、`<breath>`、`<exhales>`、`<chuckle>`、`<yawn>`、`<whispering>`
- `[停頓 N秒]` → 插入靜音
- `[音效 名稱]` → 插入音效（佔時間）；`[音效 名稱 疊]` → 疊在下一句底下（不佔時間）；`[音效 名稱 剪 自動]` → 自動剪掉前一句句尾被切斷的氣音再插入（也可寫秒數，例如 `剪 0.42秒`）
- `[背景 名稱]` → 從這裡開始循環播放背景（淡入，換下一段時交叉淡化）；`[背景 停]` → 淡出（`[背景 停 180秒]` 指定淡出長度）；`[背景 A B]` → 同時播多個
- `[共用 名稱]` → 插入 `episodes/shared.md` 裡的共用片段（每集一樣的開場、放鬆、咕咕爺爺登場）
- `[音量 -6dB]` → 之後的台詞都調小（或調大）這麼多，直到下一個 `[音量]`；只在組裝時處理，不影響配音快取
- 其他文字（標題、說明）程式會略過

---

## 一、開場儀式（約 40 秒，每集固定）

[共用 開場]

## 二、放鬆（約 40 秒，每集固定）

[共用 放鬆]

## 三、故事・前段（語速正常偏慢，可以有一點活潑）

[背景 夜晚蟲鳴]
@旁白 {storytelling, warm, slow} 晚上，月亮照在森林旁邊，一間小小的木頭房子上。草叢裡的蟲兒，輕輕地唱著歌。
[停頓 1秒]
@旁白 {storytelling, warm} 小松鼠栗栗，和好朋友小兔子棉棉，在森林邊玩了一整天。回家的路上，經過小木屋的屋簷下面。
[停頓 2秒]
@旁白 {storytelling, warm, a little playful} 屋簷下面，有一隻小花貓，縮成一個圓圓的毛球，正在睡覺。
[停頓 2秒]
@棉棉 {whispering, soft} 栗栗，你聽。小花貓的身體裡，有呼嚕呼嚕的聲音。
[停頓 1秒]
@栗栗 {whispering, curious} 真的耶。小小的，低低的，一直呼嚕，呼嚕。
[停頓 1秒]
@栗栗 {whispering, thinking hard} 小花貓的肚子裡，是不是藏著一個小小的馬達？貓咪為什麼會呼嚕呼嚕呢？
[停頓 1秒]
@棉棉 {whispering, soft} 噓，不要吵醒牠。我們回去問咕咕爺爺好了。
[停頓 1秒]
@旁白 {storytelling, warm, slow} 栗栗和棉棉，輕輕地，輕輕地，走回大橡樹下，抬起頭，看向最高的樹枝。
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} 咕咕爺爺，咕咕爺爺，貓咪為什麼會呼嚕呼嚕呀？
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> 你們遇到屋簷下的小花貓了吧。這個問題，真好。
[停頓 1秒]
@咕咕爺爺 {slow, clear} 貓咪的呼嚕聲，是從喉嚨裡來的。喉嚨裡面，有會發出聲音的地方。
[停頓 2秒]
@咕咕爺爺 {slow, gentle} 貓咪吸氣的時候，那裡輕輕地抖動。吐氣的時候，也輕輕地抖動。所以呼嚕聲，可以一直都不停。
[停頓 2秒]
@棉棉 {slow, soft, curious} 小花貓的嘴巴，閉得好好的，也可以呼嚕嗎？
[停頓 1秒]
@咕咕爺爺 {slow, clear} 可以喔。貓咪呼嚕的時候，嘴巴都是閉著的。
[停頓 2秒]
@咕咕爺爺 {slow, like sharing a secret} 小貓咪才出生沒幾天，眼睛都還沒有張開，就會呼嚕了。
[停頓 2秒]
@咕咕爺爺 {slow, very warm} 小貓咪一邊喝奶，一邊呼嚕呼嚕，好像在跟媽媽說：我在這裡，我很好。
[停頓 2秒]
@栗栗 {quiet, curious} 那，屋簷下的小花貓，剛剛為什麼呼嚕呢？
[停頓 1秒]
@咕咕爺爺 {slow, gentle} 貓咪覺得舒服、覺得安心的時候，常常會呼嚕呼嚕。小花貓呀，一定睡得很舒服。
[停頓 2秒]
@栗栗 {quiet, delighted} 所以，呼嚕呼嚕，是貓咪覺得舒服的聲音。
[停頓 1秒]
@咕咕爺爺 {kind, warm} 現在，我們也來學貓咪，輕輕地呼嚕，好不好？
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} 先躺好，身體不要動。眼睛，慢慢地閉起來。
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} 嘴巴輕輕地閉起來。用鼻子，慢慢地吸一口氣。
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, slow} 吐氣的時候，喉嚨小小聲地，哼一個長長的、低低的聲音。
[停頓 6秒]
@咕咕爺爺 {gentle, guiding, very slow} 把手輕輕地放在胸口。哼的時候，胸口會有一點點，麻麻的、抖抖的，就像小貓咪的呼嚕。
[停頓 6秒]
@咕咕爺爺 {gentle, guiding, very slow} 再哼一次，更小聲一點。然後，不用哼了，只要慢慢地呼吸。
[停頓 6秒]
@旁白 {slow, soft} 栗栗和棉棉，也閉上眼睛，像小花貓一樣，輕輕地呼嚕，慢慢地呼吸。
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} 舒舒服服的，安安心心的，就像屋簷下的小花貓一樣，好好地睡吧。
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} 栗栗和棉棉，打了一個小小的哈欠。<yawn> 眼皮，慢慢地變得好睏。
[停頓 2秒]
@棉棉 {very sleepy, soft} 栗栗，晚安……
[停頓 2秒]
[音量 -2dB]
@栗栗 {very sleepy, soft} 棉棉，晚安……
[音量 0dB]
[停頓 2秒]
[音量 -2dB]
@旁白 {slower, softer} 棉棉慢慢地走回草叢裡的家。栗栗爬回橡樹的樹洞裡，把尾巴捲起來，縮成一個圓圓的毛球，就像小花貓一樣。
[停頓 3秒]
@旁白 {slower, softer} 遠遠的屋簷下，小花貓，還在輕輕地呼嚕，呼嚕。
[停頓 3秒]
@旁白 {very slow, very soft} 草叢裡的蟲兒，也輕輕地，唱著小小的歌。
[停頓 3秒]
@旁白 {very slow, almost whispering} 風，慢慢地安靜了。樹葉，也慢慢地安靜了。
[停頓 4秒]
@旁白 {very slow, almost whispering} 栗栗在樹洞裡，眼睛，慢慢地，閉起來了。
[音量 0dB]
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} 晚安，栗栗。
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} 今天的為什麼，我們找到答案了。
[停頓 3秒]
@旁白 {very soft, very slow} 現在，換你閉上眼睛。和屋簷下的小花貓，一起睡覺。
[停頓 3秒]
[背景 停]
[音量 -3dB]
@旁白 {very soft, very slow, drawn out} 晚安，為什麼森林。
[停頓 3秒]

## 七、助眠尾段（約 10 分鐘，只有環境音，沒有說話）

[背景 夜晚蟲鳴慢 河水慢]
[停頓 420秒]
[背景 停 180秒]
[停頓 180秒]

---


## 製作備註（程式不會讀）

**下集預告放在節目說明，不放在音檔裡。** 睡前最後一句話不要讓孩子開始想新問題。

**節目說明（Show notes）**（照 `/new-episode` 樣板，長度照實際生成結果：最後一句台詞結束在 8:03，全長 18:07）
```
[CHT] 為什麼森林｜第 12 集：為什麼貓咪會呼嚕呼嚕？

給 3–6 歲孩子在床上聽的睡前科學小故事。故事約 8 分鐘，之後接 10 分鐘助眠環境音，陪孩子慢慢睡著。

回家的路上，栗栗和棉棉在小木屋的屋簷下，看到一隻縮成毛球睡覺的小花貓，身體裡傳來「呼嚕呼嚕」的聲音。小花貓的肚子裡，是不是藏著一個小小的馬達？咕咕爺爺說，呼嚕聲其實是從……最後，大家一起學貓咪，輕輕地呼嚕，慢慢地呼吸。

🐱 本集知識點
貓咪的呼嚕聲是從喉嚨裡發出來的（喉嚨裡的聲帶在振動）。貓咪吸氣的時候會呼嚕，吐氣的時候也會呼嚕，所以呼嚕聲可以一直不停，而且呼嚕的時候嘴巴是閉著的。呼嚕聲很低沉（大約每秒振動 25–150 次；2023 年的研究發現，貓的聲帶裡有一小塊特別的軟墊，讓牠能發出這麼低的聲音）。小貓咪出生沒幾天、眼睛還沒張開就會呼嚕，喝奶的時候也會呼嚕（有人認為這是小貓和媽媽之間的訊號，科學家還在研究）。貓咪覺得舒服、安心的時候，常常會呼嚕呼嚕（不過貓咪緊張、不舒服的時候有時也會呼嚕，可能是在安撫自己，故事裡沒有提）。

👨‍👩‍👧 爸媽小提醒
睡前可以和孩子一起「學貓咪呼嚕」：閉上嘴巴，用鼻子吐氣時輕輕哼一個低低的長音，把手放在胸口感覺震動，再一次比一次小聲，最後只剩慢慢的呼吸。家裡有貓的話，白天可以輕輕把手放在貓咪身上，感覺呼嚕的震動。

⏱ 故事約 8 分 05 秒，之後是 10 分鐘的助眠環境音（放慢的蟲鳴＋流水），最後 3 分鐘慢慢淡出。全長約 18 分鐘。

本節目故事由人與 AI 共同創作，聲音由 AI（Gemini TTS）生成。

下集預告：為什麼抱抱會覺得安心？

📷 Instagram：@whyforest.tw

副標題（Subtitle）：睡前科學故事：為什麼貓咪會呼嚕呼嚕？
摘要（Summary）：回家的路上，栗栗和棉棉在屋簷下遇到一隻縮成毛球睡覺的小花貓，身體裡傳來呼嚕呼嚕的聲音。咕咕爺爺說了呼嚕聲的小祕密，還帶大家學貓咪輕輕地呼嚕，慢慢地呼吸。故事約 8 分鐘，之後接 10 分鐘助眠環境音。
關鍵字（Tags）：睡前故事, 兒童 podcast, 助眠故事, 科普, 親子, 學齡前, 為什麼, 為什麼森林, 貓咪, 呼嚕, 動物
```

**和第 11 集的差異**
- 題目是動物（照 TOPICS.md 季度規劃），跟第 10 集（植物）、第 11 集（天氣）不同領域。上一次動物題是第 8 集（貓頭鷹）。
- 場景：森林邊小木屋的屋簷下（夜晚蟲鳴）→ 大橡樹 → 樹洞（夜晚蟲鳴），整集都是 `夜晚蟲鳴`，不用新素材。
- 小花貓不說話（四個角色以外不新增配音角色），也沒有放呼嚕的音效：現有素材沒有，而且呼嚕聲很低沉，疊在人聲底下不容易聽清楚。想加的話，要找 CC0 的貓呼嚕錄音（用 `tools/screen_audio.py` 篩過、不能有喵叫）。
- 前段在小花貓旁邊，棉棉、栗栗用 `whispering`（不要吵醒牠），這也讓孩子跟著放低音量。
- 小實驗是「學貓咪呼嚕」：閉嘴、用鼻子吸氣 → 吐氣時小聲哼一個低低的長音 → 手放胸口感覺震動 → 再小聲一點 → 只剩呼吸。哼長音會讓吐氣變長，有助於放鬆；最後一定收到「不用哼了，只要慢慢地呼吸」，免得孩子一直哼不睡覺。小實驗的停頓比平常長一點（4–6 秒），留時間哼完。
- 「哼」的聲音**不寫進台詞**（例如「嗯——」），TTS 會念出來、語音辨識也認不出來。
- 呼嚕的原因只講「舒服、安心」，貓咪不舒服、緊張時也會呼嚕這一點只放在節目說明，不放進故事，免得孩子擔心小花貓。
- 前段的小驚喜是「肚子裡是不是藏著一個小馬達」，中段是「小貓咪眼睛還沒張開就會呼嚕」。後段與結尾沒有問句或驚喜（後段「還在輕輕地呼嚕，呼嚕」是描寫）。
- 結尾第二句改成「和屋簷下的小花貓，一起睡覺」。
- 咕咕爺爺第 1 句的 `<chuckle>`：同第 9 集的說明。
- 生成後照 `/new-episode` 第六步跑 `tools/trim_tails.py` 檢查句尾的吸氣聲。

**生成紀錄（2026-10-13）**
- 4 次 API（旁白、栗栗、棉棉、咕咕爺爺各一批），共用片段用快取。全長 18:06，故事到 8:03。mp3 -16.8 LUFS、真峰值 -1.3 dBTP。
- 旁白：模型把「輕輕地走回大橡樹下」「也閉上眼睛…慢慢地呼吸」「打了一個小小的哈欠」三句念了兩次（批次音檔 76.9–111.7 秒），對齊失敗。寫人工切點 `build/segments/batch_43e6c2777cf5640f.cuts.txt`，用第一遍、跳過第二遍（第二遍的秒數寫在切點檔註解）。
- 旁白「棉棉慢慢地走回草叢裡的家…」：模型起頭先念錯一個短音節（批次 114.05–114.15 秒），停 0.2 秒才重念。語音辨識把它吃掉了，逐句核對沒抓到，是使用者試聽聽出來的（聽起來像「栗」，接著像被切掉）。切點起點從 113.99 改到 114.30。之後全集掃過「句首／句尾孤立短音節」，沒有別的。
- 棉棉：自動對齊失敗，但音檔可用：「噓不要吵醒牠」被辨識成「嘘不要著心它」。寫人工切點 `build/segments/batch_a84160e85f13c157.cuts.txt`；第 2 句句尾很輕的「了」15.1 秒才念完，結尾延到 15.20。「吵醒」使用者試聽確認沒問題。
- 栗栗：語音辨識自動切開，但最後一句「棉棉，晚安……」模型念成「咪咪晚安」（使用者試聽確認）。寫人工切點 `build/segments/batch_fb0af6250cb7e6bc.cuts.txt`：前 5 句照抄自動切點，第 6 句用 `音效:晚安棉棉` 換成 ep11 念對的那次（`assets/lili_goodnight_mianmian.wav`，見 SOURCES.md），不花額度。
- 咕咕爺爺：語音辨識自動切開。整集每句單獨辨識過，沒有重複或多念的句子。咕咕爺爺「可以喔，貓咪呼嚕的時候…」開頭模型自己加了一個短短的笑聲（「呵呵」，約 0.4 秒），台詞完整，使用者試聽後保留。
- `tools/trim_tails.py`：四個角色句尾都乾淨。`[音效 吸氣1]`、`[音效 吸氣2]` 不剪，原因同 ep10（共用切點本來就切在念完的地方）。
- 音量：後段旁白（「棉棉慢慢地走回…」到「閉起來了」）原本 -17.1～-17.7，比中段旁白（-18.7～-19.8）大，加 `[音量 -2dB]`；栗栗「棉棉，晚安……」-14.9，加 `[音量 -2dB]`（同 ep11）；換成 ep11 的錄音後量到 -19.0。
- 使用者 2026-10-13 試聽確認 OK。

**試聽時要特別注意的字**
- 「呼嚕」（hū lu，口語輕聲；不要念成 hū lǔ 很重）、「屋簷」（簷 yán）、「小花貓」、「毛球」、「馬達」
- 多音字：「喉嚨」（嚨 lóng）、「抖動」「抖抖的」、「閉得好好的」（得 de；好 hǎo）、「閉著」（著 zhe）、「哼」（hēng）、「麻麻的」、「還沒有張開」（還 hái）、「都」（dōu）、「縮成」、「捲起來」、「吵醒」
- 「噓」（xū）：可能被念得很重或被語音辨識吃掉，句首要聽
- 「栗栗」要唸成 lì lì；「咕咕爺爺」的「咕咕」不要被唸成擬聲怪腔
- **句首要特別聽**（見 CLAUDE.md 待辦）：棉棉「栗栗，你聽」「噓，不要吵醒牠」、栗栗「真的耶」、咕咕爺爺「你們遇到」「可以喔」都要聽。棉棉、栗栗前段用 `whispering`，耳語的句首最容易被切掉
- 念錯的字，優先改寫句子避開，不要硬調

**知識點查核**
- 呼嚕聲從喉嚨（喉部、聲帶）發出：貓的喉部有兩對聲帶，呼嚕時聲帶振動。2023 年維也納大學等團隊把離體的貓喉部接上管子吹入溫濕的空氣，喉部在沒有肌肉收縮的情況下也能發出呼嚕頻率的聲音；聲帶裡有一塊約 4 毫米的結締組織「墊子」，讓它能發出很低的頻率（約 20–30 赫茲）。這不排除平常呼嚕時肌肉也參與。來源：維也納大學新聞稿〈Cats purr differently than previously thought〉https://medienportal.univie.ac.at/en/media/recent-press-releases/detailansicht-en/artikel/cats-purr-differently-than-previously-thought ；Herbst et al. (2023), "Domestic cat larynges can produce purring frequencies without neural input", *Current Biology*；國際愛貓協會（CFA）〈The How and Why of Cats' Purrs〉https://cfa.org/cat-talk/the-how-and-why-of-cats-purrs/
  - 腳本說「喉嚨裡面，有會發出聲音的地方」，沒有講聲帶、結締組織這些詞。
- 吸氣、吐氣都會呼嚕，嘴巴閉著：呼嚕在吸氣和吐氣時都會發生，嘴巴保持閉著，這是呼嚕跟喵叫不同的地方。來源：CFA（同上）；PangoVet〈At What Age Do Kittens Start to Purr?〉https://resources.pangovet.com/pet-health-wellness/cats/at-what-age-do-kittens-start-to-purr （獸醫審稿的寵物網站）
- 小貓出生幾天就會呼嚕、喝奶時會呼嚕：多數小貓在出生後 2–7 天開始呼嚕，這時眼睛還沒張開。來源：PangoVet（同上）
  - 「好像在跟媽媽說：我在這裡，我很好」是常見的解讀（呼嚕可能是小貓跟媽媽之間的訊號），還沒有定論，所以腳本用「好像」。**這一點只找到寵物網站的來源**，美國國會圖書館的〈Why and how do cats purr?〉（https://www.loc.gov/everyday-mysteries/zoology/item/why-and-how-do-cats-purr/）在這個環境打不開，正式發布前可以再核對一次。2026-10-13 再試一次還是 403；另外找到 Reed College 生物課的學生專題頁（https://reed.edu/biology/courses/BIO342/2011_syllabus/2011_websites/Purring%20CH&JP/adaptation.html），也把「媽媽和小貓之間的近距離溝通」當成呼嚕起源的假說，並註明還要更多研究。腳本用「好像」，跟這個程度相符。
- 舒服、安心時常呼嚕：一般認為呼嚕代表滿足、邀請互動，也可能是自我安撫（受傷、緊張時也會呼嚕）；「呼嚕的頻率有助於骨骼癒合」只是假說，還沒證實，腳本和節目說明都沒有講。來源：CFA（同上）
- 呼嚕頻率約 25–150 赫茲：來源同上的搜尋摘要（CFA、維也納大學）；只放在節目說明。
- 小實驗的「哼一個長音、胸口會震動」：人哼歌時胸腔會共振，是生活經驗；拿來比喻呼嚕，不是說人的哼聲跟貓的呼嚕原理一樣。
- 2026-10-18 整季統一兩句樣板（見 `assets/SOURCES.md`）：結尾「晚安，為什麼森林。」換成 ep02 那次（旁白批次切點檔最後一行 `音效:晚安森林`，前面加 `[音量 -3dB]`，跟 ep02 一樣大聲），咕咕爺爺「晚安，栗栗。」換成 ep10 那次（咕咕爺爺批次切點檔最後一行 `音效:晚安栗栗`）。其他句子照原本的位置，`--offline` 重新輸出。咕咕爺爺批次原本是自動切句，新寫切點檔後第 4 句「可以喔…」（句首有一聲輕笑，跟上架版相同）語音辨識對不上，使用者試聽確認後標「人耳確認」。

**著色畫提示詞（Coloring page prompt）**
畫面：栗栗和棉棉站在小木屋的屋簷下，輕輕地看著縮成圓圓毛球、正在睡覺的小花貓
> Black and white coloring page for kids aged 3–6, clean thick black outlines, no shading, no gray, no filled black areas, pure white background, large simple shapes that are easy to color, cute storybook style. Portrait 4:5. Under the low roof of a small wooden cottage at the edge of a forest, a little tabby cat is curled up into a round fluffy ball, sleeping peacefully on a simple doormat, eyes closed, tail wrapped around its body, with a few simple stripes drawn as outlines only. Next to the cat, a small squirrel with a big curly fluffy tail, pointed ears with little tufts, big round eyes, smiling, and a small fluffy bunny with long upright ears, round body, big round eyes, are standing quietly side by side, leaning in gently to listen to the cat, the bunny holding a paw to her mouth as if saying "shh". Show the cottage simply: a slanted roof edge with large wooden planks, one round window, and a wooden wall. A round full moon and a few simple stars in the white sky (the sky is left white, not black), a few tufts of grass on the ground. Keep the three animals large and the background simple. No text, no letters, no numbers, no sound symbols anywhere. Use the attached character sheet as reference for the characters' look.
