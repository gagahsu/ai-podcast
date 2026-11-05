# 為什麼森林（暫定名）｜第 5 集：為什麼螢火蟲會發光？

- 目標聽眾：3–6 歲，睡前在床上聽
- 預估長度：約 8–10 分鐘（慢速朗讀＋停頓，實際以生成結果為準）
- 本集知識點：螢火蟲肚子的最後面會自己發光，那是幾乎不熱的「冷光」；螢火蟲用一閃一閃的光說話、找到朋友，每一種閃的方式都不一樣；牠們需要黑暗，光才看得清楚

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
- 其他文字（標題、說明）程式會略過

---

## 一、開場儀式（約 40 秒，每集固定）

[共用 開場]

## 二、放鬆（約 40 秒，每集固定）

[共用 放鬆]

## 三、故事・前段（語速正常偏慢，可以有一點活潑）

[背景 夜晚蟲鳴 河水]
@旁白 {storytelling, warm, slow} 森林裡，天黑了。小溪旁邊的草叢裡，溪水輕輕地流，蟲兒輕輕地唱歌。
[停頓 1秒]
@旁白 {storytelling, warm} 小松鼠栗栗，和好朋友小兔子棉棉，坐在小溪邊的大石頭上，聽著溪水的聲音。
[停頓 2秒]
@旁白 {storytelling, warm, a little wonder} 忽然，草叢裡，亮起了一個小小的光點。一閃，暗了。又一閃，亮了。
[停頓 1秒]
[音量 -2dB]
@棉棉 {slow, soft, amazed} 栗栗，你看，那裡有一個小亮光，在飛耶。
[音量 0dB]
[停頓 1秒]
[音量 -2dB]
@栗栗 {excited but soft} 是螢火蟲！一隻、兩隻、三隻……好多隻，一閃一閃的。
[音量 0dB]
[停頓 1秒]
@棉棉 {slow, soft, dreamy} 好漂亮喔。牠們的屁股，好像一盞一盞的小燈籠。
[停頓 1秒]
@栗栗 {curious, thinking hard} 可是，螢火蟲身上又沒有燈，牠們為什麼會發光呢？
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} 我也不知道耶……我們去問咕咕爺爺好了。
[停頓 1秒]
@旁白 {storytelling, warm, slow} 一隻小螢火蟲，一閃一閃地，跟著他們，飛向大橡樹。
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[背景 夜晚蟲鳴]
[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} 咕咕爺爺，咕咕爺爺，螢火蟲為什麼會發光呀？
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> 這個問題真好。你們看，這隻小螢火蟲，也跟著你們一起來了。
[停頓 1秒]
@咕咕爺爺 {slow, clear} 螢火蟲肚子的最後面，有一個會發光的地方。牠的身體裡，自己就會做出光來。
[停頓 2秒]
[音量 -2dB]
@棉棉 {slow, soft, curious} 那個光，會不會燙燙的？
[音量 0dB]
[停頓 1秒]
@咕咕爺爺 {slow, gentle, reassuring} 不會喔。螢火蟲的光，是涼涼的光，幾乎一點也不熱，所以牠不會被自己燙到。
[停頓 2秒]
@栗栗 {curious} 那，牠們為什麼要一閃一閃的呢？
[停頓 1秒]
@咕咕爺爺 {slow, like sharing a secret} 因為螢火蟲，是用光在說話。一閃一閃，就像在跟朋友打招呼：我在這裡喔，你在哪裡呀？
[停頓 2秒]
@咕咕爺爺 {slow, gentle} 每一種螢火蟲，閃的方法都不一樣。有的閃得快，有的閃得慢。這樣，牠們就認得出自己的朋友了。
[停頓 2秒]
@咕咕爺爺 {slow, very warm} 螢火蟲最喜歡暗暗的晚上。天黑黑的，牠們小小的光，才看得清楚。
[停頓 2秒]
@栗栗 {quiet, understanding} 所以，天黑了，螢火蟲才出來用光說話。
[停頓 1秒]
@咕咕爺爺 {kind, warm} 對呀。現在，我們也來跟小螢火蟲，玩一個小遊戲。
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} 先躺好，身體軟軟的。眼睛，慢慢地閉起來。
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} 想像你的手心裡，停著一隻小小的螢火蟲。
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} 慢慢地吸一口氣，小螢火蟲，就輕輕地亮起來。
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} 慢慢地吐氣，小螢火蟲的光，就慢慢地暗下去。
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} 吸氣，亮起來。吐氣，暗下去。
[停頓 5秒]
@旁白 {slow, soft} 栗栗和棉棉，也閉上眼睛，跟著手心裡的小螢火蟲，一亮，一暗，慢慢地呼吸。
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} 小螢火蟲，就在你的手心裡，一閃，一閃，安安靜靜地陪著你。
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} 栗栗和棉棉，打了一個小小的哈欠。<yawn> 眼皮，慢慢地變得好睏。
[停頓 2秒]
@棉棉 {very sleepy, soft} 栗栗，晚安……
[停頓 2秒]
@栗栗 {very sleepy, soft} 棉棉，晚安……
[停頓 2秒]
@旁白 {slower, softer} 棉棉慢慢地走回草叢裡的家。栗栗爬回橡樹的樹洞裡，把尾巴捲起來，當作小被子。
[停頓 3秒]
@旁白 {slower, softer} 那隻小螢火蟲，停在樹洞口，一閃，一閃，好像一盞小小的夜燈。
[停頓 3秒]
@旁白 {very slow, very soft} 草叢裡的蟲兒，還在輕輕地，唱著小小的歌。
[停頓 3秒]
@旁白 {very slow, almost whispering} 風，慢慢地安靜了。樹葉，也慢慢地安靜了。
[停頓 4秒]
@旁白 {very slow, almost whispering} 小螢火蟲的光，越來越慢，越來越輕。栗栗的眼睛，慢慢地，閉起來了。
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} 晚安，栗栗。
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} 今天的為什麼，我們找到答案了。
[停頓 3秒]
@旁白 {very soft, very slow} 現在，換你閉上眼睛。和手心裡的小螢火蟲，一起睡覺。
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

**節目說明（Show notes）草稿**
> 小溪邊的草叢裡，亮起了一閃一閃的小光點。螢火蟲身上沒有燈，為什麼會發光？咕咕爺爺說，螢火蟲是用光在說話，還帶大家想像手心裡停著一隻小螢火蟲，跟著牠一亮、一暗，慢慢地呼吸……
> 本集知識點：螢火蟲肚子末端有發光器，光是身體裡自己做出來的，幾乎不會發熱（冷光）；螢火蟲用一閃一閃的光互相溝通、找到同伴，每一種閃的方式都不一樣；牠們需要黑暗，光才看得清楚。
> 爸媽小提醒：睡前可以和孩子一起「當螢火蟲」：吸氣時想像手心亮起來，吐氣時慢慢暗下去。台灣的春天（大約 3 到 5 月）是賞螢的好季節，賞螢時記得不開手電筒、不抓螢火蟲，讓牠們在黑暗裡好好說話。
> 故事約 7 分 40 秒，之後是 10 分鐘的助眠環境音（放慢的蟲鳴＋流水），最後 3 分鐘慢慢淡出。全長約 18 分鐘。
> 本節目故事由人與 AI 共同創作，聲音由 AI（Gemini TTS）生成。
> 下集預告：為什麼種子會長大？

**和第 4 集的差異**
- 小實驗是「想像手心裡停著一隻螢火蟲，吸氣亮、吐氣暗」，把螢火蟲的一閃一閃接到慢慢呼吸，本身就是放鬆動作；三次引導之間停 3–5 秒。
- 場景：故事前段在小溪邊（`夜晚蟲鳴 河水`，台詞有「溪水輕輕地流」），到大橡樹找咕咕爺爺時換成只有 `夜晚蟲鳴`，之後都在大橡樹和樹洞，沒有溪水。
- 前段的驚喜是「草叢裡亮起光點」；中段的問句是孩子的好奇（光會不會燙、為什麼一閃一閃）。後段與結尾沒有問句或驚喜。
- 說「用光在說話、跟朋友打招呼」，不說「求偶」；說「肚子的最後面」，棉棉用孩子的話說「屁股」。
- 後段「小螢火蟲的光越來越慢、越來越輕」是故事描寫（陪栗栗入睡），不是知識點。
- 結尾第二句改成「和手心裡的小螢火蟲，一起睡覺」，呼應小實驗。
- 生成時 Gemini 把棉棉最後一句「栗栗，晚安……」念了兩次，兩次前面都多一聲睏睏的「嗯／呃」。用人工切點（`build/segments/batch_e0258c0105ecf3ef.cuts.txt`）取第一次，從哼聲之後開始切，沒有重新生成。

**試聽時要特別注意的字**
- 「螢火蟲」（螢 yíng）；「牠」（tā）
- 多音字：「一盞」（zhǎn）、「尾巴」（wěi ba）、「閃得快」「閃得慢」（得 de）、「認得出」（得 de）、「看得清楚」（得 de）、「還在」（還 hái）、「著」（聽著、停著、唱著）、「暗下去」、「涼涼的」（liáng）、「燙燙的」（tàng）、「睏」（kùn）
- 「栗栗」要唸成 lì lì；「咕咕爺爺」的「咕咕」不要被唸成擬聲怪腔
- 「一隻、兩隻、三隻……」：聽數數的節奏是否自然（ep04 栗栗數星星也有類似句子）
- **句首要特別聽**（見 CLAUDE.md 待辦）：「那」「對」「是」等單音節開頭的句子容易被切掉。栗栗「那，牠們為什麼…」、咕咕爺爺「對呀」、栗栗「是螢火蟲！」都要聽
- 念錯的字，優先改寫句子避開，不要硬調

**知識點查核**
- 螢火蟲的發光器在腹部末端的下側；發光細胞裡的螢光素（luciferin）在螢光素酶（luciferase）作用下和氧氣反應而發光，是生物自己產生的光（生物發光）。來源：National Geographic Education〈Bioluminescence〉https://education.nationalgeographic.org/resource/bioluminescence/ ；Washington State University Ask Dr. Universe〈What makes fireflies light up at night?〉https://askdruniverse.wsu.edu/2023/08/31/makes-fireflies-light-night/ ；Wikipedia〈Firefly〉https://en.wikipedia.org/wiki/Firefly
  - 腳本說「肚子的最後面」「身體裡自己做出光來」，省略化學反應的細節。
- 螢火蟲的光是「冷光」，能量幾乎都變成光，變成熱的很少（常見說法約 2%）。來源：Piedmont Master Gardeners〈Fireflies: Jewels of the Night〉https://www.piedmontmastergardeners.org/article/fireflies-jewels-of-the-night/ ；National Geographic Kids〈Firefly〉https://kids.nationalgeographic.com/animals/invertebrates/facts/firefly
  - 腳本說「涼涼的光，幾乎一點也不熱」。「涼涼的」是孩子能懂的說法，精確地說是「幾乎不發熱」，不是比周圍冷。
- 螢火蟲用閃光溝通、找到同伴（主要是找配偶）；閃光的節奏、長短因種類而不同，靠這個認出同種。來源：Firefly Conservation & Research〈Light Pollution〉https://www.firefly.org/light-pollution.html ；Wikipedia〈Firefly〉（同上）
  - 腳本把「找配偶」簡化成「跟朋友打招呼」「認得出自己的朋友」。也有一些螢火蟲種類不太會發光、白天活動，腳本只說「每一種閃的方法都不一樣」，沒有說所有螢火蟲都會閃。
- 螢火蟲需要黑暗：人造光會干擾牠們看見彼此的閃光，光害是螢火蟲面臨的第二大威脅（僅次於棲地消失）。來源：DarkSky International〈Fireflies Need the Dark to Talk with Light〉https://darksky.org/news/fireflies-need-the-dark-to-talk-with-light/ ；PMC 研究〈Artificial light impacts the mate success of female fireflies〉https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9364009/
- 台灣約有 65 種螢火蟲，3 到 5 月是春季主要賞螢期（不同種類四季都有）。來源：農業部農村發展及水土保持署「農業易遊網」螢火蟲季 https://ezgo.ardswc.gov.tw/fireflyseason/Home/About 。只用在節目說明的爸媽小提醒，腳本沒有提。
- 腳本沒有寫：螢火蟲其實是甲蟲、不是蒼蠅；幼蟲也會發光；有些幼蟲住在水裡。很有趣，但會變成新的「驚喜」，可以放在節目說明延伸。
- 2026-10-18 整季統一兩句樣板（見 `assets/SOURCES.md`）：結尾「晚安，為什麼森林。」換成 ep02 那次（旁白批次切點檔最後一行 `音效:晚安森林`，前面加 `[音量 -3dB]`，跟 ep02 一樣大聲），咕咕爺爺「晚安，栗栗。」換成 ep10 那次（咕咕爺爺批次切點檔最後一行 `音效:晚安栗栗`）。其他句子照原本的位置，`--offline` 重新輸出。

**著色畫提示詞（Coloring page prompt）**
畫面：栗栗和棉棉坐在小溪邊的大石頭上，看身邊飛舞的螢火蟲
> Black and white coloring page for kids aged 3–6, clean thick black outlines, no shading, no gray, no filled black areas, pure white background, large simple shapes that are easy to color, cute storybook style. Portrait 4:5. A small squirrel with a big curly fluffy tail, pointed ears with little tufts, big round eyes, smiling, and a small fluffy bunny with long upright ears, round body, big round eyes, sitting side by side on a big smooth rock beside a small gentle stream, looking up happily at the fireflies. Five or six cute round fireflies with small wings, each large enough to color, flying around them; each firefly's glowing tail is a simple white outlined circle with a few short lines around it, not filled in. The stream is a simple curving band with a few wavy outlines, with tall grass on the bank. The sky is left white (not black), with a crescent moon and a few simple outlined stars. Keep the characters large and the background simple. No text, no letters, no numbers anywhere. Use the attached character sheet as reference for the characters' look.
