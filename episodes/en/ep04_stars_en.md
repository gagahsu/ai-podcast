# Why Forest｜Episode 4: Why are there stars in the sky?

- 中文版：`episodes/ep04_stars.md`（[CHT] 為什麼森林｜第 4 集：為什麼天上有星星？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：星星是很大、很亮的大球，因為離我們很遠很遠，看起來才只有一個小亮點；太陽也是一顆星星，是離我們最近的那一顆；白天星星也在天上，只是太陽太亮了，我們看不到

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

[背景 夜晚蟲鳴]
@旁白 {storytelling, warm, slow} Night came to the forest. On the little hill by the big oak tree, the little bugs began to sing softly.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, lay together on the grass of the hill. They looked up at the sky.
[停頓 2秒]
@旁白 {storytelling, warm, slow} The sky was dark. It was full of tiny, tiny lights, twinkling, twinkling.
[停頓 1秒]
@棉棉 {slow, soft, amazed} Wow…… Lili, look. So many stars.
[停頓 1秒]
@栗栗 {curious, lively} One, two, three…… So many! I can't count them all.
[停頓 1秒]
@栗栗 {curious, thinking hard} But in the daytime, there are no stars in the sky. Do the stars only come out at night?
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} Hmm…… And they are so small. What are stars, really?
[停頓 1秒]
@栗栗 {curious, thoughtful} Why are there stars in the sky? Let's go and ask Grandpa Gugu. Grandpa Gugu is awake every night. He must know the stars very well.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why are there stars in the sky?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> What a good question. Every night, I stay awake with the stars.
[停頓 1秒]
@咕咕爺爺 {slow, clear} Stars are really very, very big balls. They are bright, and hot, and they make their own light.
[停頓 2秒]
@棉棉 {slow, soft, surprised} Very, very big? But they look so tiny.
[停頓 1秒]
@咕咕爺爺 {slow, gentle} Because the stars are far, far, far away from us. Even a very big thing looks like a tiny light, when it is far away.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} It's like the window of the little house down the hill. Up close, it is a big window. But from up here on the hill, it is just a tiny light.
[停頓 2秒]
@咕咕爺爺 {slow, like sharing a secret} Let me tell you a little secret. The sun in the daytime is a star, too.
[停頓 2秒]
@栗栗 {quiet, amazed} The sun is a star, too?
[停頓 1秒]
@咕咕爺爺 {slow, very warm} That's right. The sun is the star closest to us. So it looks big and warm, and it lights up the whole day.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} The other stars are still in the sky in the daytime, too. But the sun is so bright, it covers up their tiny lights. So we can't see them.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} When the sun goes down, and the sky gets dark, their tiny lights come out, one by one.
[停頓 2秒]
@咕咕爺爺 {gentle, guiding} Let's play a little game. Lie down, and let your body feel soft. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Imagine a soft, dark sky above your head. In the sky, one little star lights up.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, slow} Next to it, a second star lights up. A little farther away, a third star lights up, too.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} Each little star is a sun, very, very far away. It is twinkling at you, softly.
[停頓 4秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. They imagined three little stars in the sky.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} When your eyes are closed, the stars are still in the sky. They shine quietly, and stay with everyone in the forest.
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} Lili and Mumu gave a tiny little yawn. <yawn> Their eyes slowly got very sleepy.
[停頓 2秒]
@棉棉 {very sleepy, soft} Good night, Lili……
[停頓 2秒]
[音量 -2dB]
@栗栗 {very sleepy, soft} Good night, Mumu……
[音量 0dB]
[停頓 2秒]
@旁白 {slower, softer} Mumu slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She curled up her tail, like a little blanket.
[停頓 3秒]
[音量 -2dB]
@旁白 {slower, softer} From the tree hole, she could see a little piece of sky, and one tiny little star.
[停頓 3秒]
@旁白 {very slow, very soft} On the hill, the little bugs are still softly singing their little songs.
[停頓 3秒]
@旁白 {very slow, almost whispering} The wind slowly became quiet. The leaves slowly became quiet, too.
[停頓 4秒]
@旁白 {very slow, almost whispering} The little star shines softly. Lili's eyes slowly, slowly close.
[音量 0dB]
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} Good night, Lili.
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. The stars in the sky will stay with you, while you sleep.
[停頓 3秒]
[背景 停]
@旁白 {very soft, very slow, drawn out} Good night, Why Forest.
[停頓 3秒]

## 七、助眠尾段（約 10 分鐘，只有環境音，沒有說話）

[背景 夜晚蟲鳴慢 河水慢]
[停頓 420秒]
[背景 停 180秒]
[停頓 180秒]

---

## 製作備註（程式不會讀）

**節目說明（Show notes）草稿**（⏱ 那行的長度生成後照實際結果補）
```
標題：[EN] Why Forest｜Episode 4: Why are there stars in the sky?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

Lili the little squirrel and her friend Mumu are lying on a little hill, looking up at a sky full of stars. What are stars, really? And why can't we see them in the daytime? Grandpa Gugu tells them a little secret, and asks everyone to close their eyes and imagine three little stars lighting up…

⭐ What we learn
Stars are very, very big balls that are bright and hot, and make their own light. They look like tiny dots because they are very far away. The sun is a star, too: it is the star closest to us. The other stars are still in the sky in the daytime, but the bright sunny sky hides their light.

👨‍👩‍👧 Parent tip
On a clear night, find one star from the window with your child, and say good night to it. You can also compare: does a streetlight far away look much smaller than when you stand right next to it?

⏱ The story is about 8 minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 4 集：為什麼天上有星星？

Next episode: Why do fireflies glow?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: what are stars, and where do they go in the daytime?
Summary: Lili the little squirrel and her friend Mumu look up at a sky full of stars and wonder what stars really are. Grandpa Gugu tells them a little secret, then asks everyone to close their eyes and imagine three little stars lighting up, one by one. An 8-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, stars, sun, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| star | 星星 | Lili, look. So many stars. |
| sky | 天空 | Why are there stars in the sky? |
| count | 數（數數） | I can't count them all. |
| far away | 很遠 | Because the stars are far, far, far away from us. |
| bright | 亮的 | They are bright, and hot, and they make their own light. |
| sun | 太陽 | The sun is a star, too. |
| window | 窗戶 | It's like the window of the little house down the hill. |
| twinkle | 一閃一閃地發亮 | It is twinkling at you, softly. |

**在地化紀錄**
- 「天黑了」→ Night came to the forest.（"It got dark" 開頭太平；ep03 用 the sun went down，這集中段要講太陽下山，前段避開同一個說法）
- 「蟲兒開始輕輕地唱歌」→ the little bugs began to sing softly（同 ep03，crickets 比較難）。
- 「一閃一閃的」→ twinkling, twinkling。英語孩子熟悉〈Twinkle, Twinkle, Little Star〉（公有領域童謠），只借 twinkle 這個字，沒有引用歌詞。中文版只描述不解釋，英文版一樣。
- 「一顆、兩顆、三顆……好多好多，我數不完」→ One, two, three…… So many! I can't count them all.（英文數數不需要量詞）
- 「星星是晚上才跑出來的嗎？」→ Do the stars only come out at night?（come out 是片語動詞，但跟後面「their tiny lights come out, one by one」呼應，而且是很基本的說法，保留）
- 「星星到底是什麼呢？」→ What are stars, really?
- 「咕咕爺爺晚上都醒著，一定看過好多好多星星」→ Grandpa Gugu is awake every night. He must know the stars very well.（"must have seen" 是完成式推測，對孩子太難，改成 must know…very well，意思接近，句數不變）
- 「很大很大的球，又亮、又熱，自己會發光」→ very, very big balls. They are bright, and hot, and they make their own light.（中文版刻意不說「火球」，英文也不說 balls of fire／burning）
- 「再大的東西，離得很遠，看起來就只剩下一個小亮點」→ Even a very big thing looks like a tiny light, when it is far away.（「亮點」用 tiny light，跟整集的 tiny lights 重複，不用 dot）
- 「山下小屋的窗戶，走近了是一扇大大的窗，從山坡上看……」→ Up close, it is a big window. But from up here on the hill, it is just a tiny light.
- 「太陽是離我們最近的那一顆星星」→ The sun is the star closest to us.
- 「把它們小小的光都蓋住了」→ it covers up their tiny lights.
- 「正在對你，輕輕地眨眼睛」→ It is twinkling at you, softly.（眨眼睛直譯 wink 是單眼眨眼、有調皮的意思，blink 又太像動作描述；用 twinkle 跟前段呼應，也是這集的單字）
- 「陪著森林裡的大家」→ stay with everyone in the forest（keep…company 是慣用語，換成直白的 stay with）
- 「眼皮，慢慢地變得好睏」→ Their eyes slowly got very sleepy.
- 「棉棉慢慢地走回草叢裡的家……當作小被子」、「風，慢慢地安靜了……」→ 照第 2、3 集同一句的譯法。
- 「山坡上的蟲兒，還在輕輕地，唱著小小的歌」→ 照第 1 集的句型（現在式 are still softly singing），地點換成 On the hill。
- 後段時態：跟前三集一樣，故事用過去式，蟲鳴那句和最後一句旁白（The little star shines softly. Lili's eyes slowly, slowly close.）用現在式。
- 「讓天上的星星陪著你，一起睡覺」→ The stars in the sky will stay with you, while you sleep.（不用祈使句 Let the stars…，比較好懂）
- 中文版的 `[音量]` 沒有抄（照中文配音量的），生成後重新量。中文版結尾兩句樣板（晚安森林、晚安栗栗）是替換錄音，英文版不能用，照前幾集英文版直接用模型念的。

**知識點**：照中文版的查核（NASA Space Place、NASA StarChild、NASA Imagine the Universe、StarDate、UCSB ScienceLine、Space.com），沒有新增事實。中文版「沒有比較星星和太陽的大小」「不說火球」「不解釋閃爍原因」英文版也照做。節目說明的「the bright sunny sky hides their light」比中文版的「被太陽的光蓋住」更貼近查核結果（被大氣散射的陽光照亮的天空蓋住星光）。

**生成紀錄（2026-11-01）**
- 旁白、栗栗、棉棉 3 次 API；咕咕爺爺第一次請求卡住（伺服器關了連線，程式沒收到回應、300 秒逾時也沒觸發，跟 ep06 一樣），停掉後經使用者同意重跑，成功。這集共 4–5 次 API（卡住那次可能也算額度）。英文共用片段用快取。
- 旁白（`build/segments/batch_39974cf7eca26c90.cuts.txt`）：語音辨識整批對齊把第 9 句句尾的「became quiet, too」分到第 10 句開頭（差 2 個字以內，沒有警告；同一批音檔兩次跑出來的切點也不一樣）。改成人工切點，每句切在句間的長靜音上。
- 栗栗（`batch_fc6fce489d0a43bc.cuts.txt`）、咕咕爺爺（`batch_989fc6e76b6b6a0c.cuts.txt`）：語音辨識自動切開、逐句核對都對，切點固定成切點檔（避免重新輸出時切點又變）。棉棉靠靜音切開。
- 逐句辨識核對：37 句都跟台詞對得上，沒有重複或漏念。trim_tails 沒有要剪的；「不剪，請用耳朵聽」：旁白「Mumu slowly walked home…」（句尾跟後面沒有明顯停頓）、旁白「The wind slowly became quiet…」、栗栗「Good night, Mumu……」（辨識成 momo）。「Good night, Why Forest.」辨識成 y forest（前幾集也是）。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣，不是這集的問題）。
- 音量（人聲軌每句有聲框平均）：中段 -14.5～-23.0；後段旁白「From the tree hole…」到「The little star shines softly…」4 句 -18.2～-19.4，比前一句 -20.5 大聲，加 `[音量 -2dB]`；栗栗「Good night, Mumu……」-18.7（前一句棉棉 -22.9），加 `[音量 -2dB]`。中段栗栗「Grandpa Gugu, Grandpa Gugu…」-14.5 是全集最大聲（在中段，沒調）。
- 使用者試聽：很多句子開頭有語氣聲，要拿掉。咕咕爺爺 10 句（第 2–10、12 句）開頭有一聲短短的「hmm／mm」或吸氣，接著停 0.4–1.4 秒才開口；栗栗「The sun is a star, too?」、旁白「The sky was dark…」開頭有氣音。切點檔的起點改到開口前，剪掉的部分單獨辨識過（hmm、mm hmm 或沒有字；Whisper 在幾乎無聲時會幻聽成 thank you）。栗栗「But in the daytime…」開頭那一聲辨識是「But」本身，沒剪。棉棉「Hmm……」是台詞，保留。
- mp3：-17.1 LUFS、峰值 -1.0 dBFS；故事約 7 分 56 秒，全長 17 分 59 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）
- 棉棉第一句「Wow……」、第二句「Hmm……」：句首單音節容易被切掉（中文版這兩句也出過問題）
- 「One, two, three……」：聽聽數數的節奏是否自然
- 「far, far, far away」「very, very big」「tiny, tiny lights, twinkling, twinkling」：重複的字有沒有被吃掉或多念
- 關鍵單字的句子：star、sky、count、far away、bright、sun、window、twinkle
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
