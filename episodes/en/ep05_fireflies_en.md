# Why Forest｜Episode 5: Why do fireflies glow?

- 中文版：`episodes/ep05_fireflies.md`（[CHT] 為什麼森林｜第 5 集：為什麼螢火蟲會發光？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：螢火蟲肚子的最後面會自己發光，那是幾乎不熱的「冷光」；螢火蟲用一閃一閃的光說話、找到朋友，每一種閃的方式都不一樣；牠們需要黑暗，光才看得清楚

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
@旁白 {storytelling, warm, slow} Night came to the forest. By the little river, the water flowed gently, and the little bugs sang softly in the grass.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, sat on a big rock by the river. They listened to the sound of the water.
[停頓 2秒]
@旁白 {storytelling, warm, a little wonder} Suddenly, in the grass, a tiny little light came on. It went dark. Then it lit up again.
[停頓 1秒]
@棉棉 {slow, soft, amazed} Lili, look. Over there, a little light is flying.
[停頓 1秒]
@栗栗 {excited but soft} It's a firefly! One, two, three…… So many fireflies, blinking, blinking.
[停頓 1秒]
@棉棉 {slow, soft, dreamy} So pretty. Their little bottoms look like little lanterns.
[停頓 1秒]
@栗栗 {curious, thinking hard} But fireflies don't have lamps. Why do fireflies glow?
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} I don't know…… Let's go and ask Grandpa Gugu.
[停頓 1秒]
@旁白 {storytelling, warm, slow} One little firefly followed them to the big oak tree, blinking, blinking.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[背景 夜晚蟲鳴]
[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why do fireflies glow?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> What a good question. Look, this little firefly came here with you, too.
[停頓 1秒]
@咕咕爺爺 {slow, clear} At the very end of a firefly's tummy, there is a part that glows. Its body makes the light all by itself.
[停頓 2秒]
@棉棉 {slow, soft, curious} Is that light hot?
[停頓 1秒]
@咕咕爺爺 {slow, gentle, reassuring} No, it isn't. A firefly's light is a cool light. It makes almost no heat, so the firefly never gets burned.
[停頓 2秒]
@栗栗 {curious} Then why do they blink?
[停頓 1秒]
@咕咕爺爺 {slow, like sharing a secret} Because fireflies talk with their light. Blink, blink. It's like saying hello to a friend: I'm here! Where are you?
[停頓 2秒]
@咕咕爺爺 {slow, gentle} Each kind of firefly blinks in its own way. Some blink fast, and some blink slow. That way, they know which lights are their friends.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} Fireflies love dark nights. When the night is dark, their tiny lights are easy to see.
[停頓 2秒]
@栗栗 {quiet, understanding} So when it gets dark, the fireflies come out, and talk with their lights.
[停頓 1秒]
@咕咕爺爺 {kind, warm} That's right. Now, let's play a little game with the little firefly.
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} Lie down, and let your body feel soft. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Imagine a tiny little firefly, resting in your hand.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Slowly breathe in, and the little firefly gently lights up.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} Slowly breathe out, and the little firefly's light slowly goes dark.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} Breathe in, light up. Breathe out, go dark.
[停頓 5秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. Light up, go dark. They breathed slowly, with the little firefly in their hands.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} The little firefly is right there in your hand. Blink, blink. It stays with you, quietly.
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

[音量 -1dB]
@旁白 {slowing down, softer} Lili and Mumu gave a tiny little yawn. <yawn> Their eyes slowly got very sleepy.
[音量 0dB]
[停頓 2秒]
@棉棉 {very sleepy, soft} Good night, Lili……
[停頓 2秒]
[音量 -2dB]
@栗栗 {very sleepy, soft} Good night, Mumu……
[音量 0dB]
[停頓 2秒]
[音量 -1dB]
@旁白 {slower, softer} Mumu slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She curled up her tail, like a little blanket.
[音量 0dB]
[停頓 3秒]
@旁白 {slower, softer} The little firefly rested at the door of the tree hole. Blink, blink. It was like a tiny night light.
[停頓 3秒]
@旁白 {very slow, very soft} In the grass, the little bugs are still softly singing their little songs.
[停頓 3秒]
@旁白 {very slow, almost whispering} The wind slowly became quiet. The leaves slowly became quiet, too.
[停頓 4秒]
@旁白 {very slow, almost whispering} The little firefly's light blinks slower and slower, softer and softer. Lili's eyes slowly, slowly close.
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} Good night, Lili.
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Go to sleep, with the little firefly in your hand.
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
標題：[EN] Why Forest｜Episode 5: Why do fireflies glow?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

Lili the little squirrel and her friend Mumu are sitting by the river when tiny lights start blinking in the grass. Fireflies don't have lamps, so how do they glow? Grandpa Gugu says fireflies talk with their light, and asks everyone to imagine a little firefly resting in their hand, lighting up and going dark, breath by breath…

✨ What we learn
A firefly has a special part at the end of its tummy that glows. Its body makes the light all by itself, and the light is a "cool light" that makes almost no heat. Fireflies blink to talk to each other and find their friends, and each kind of firefly blinks in its own way. They need dark nights, so their tiny lights are easy to see.

👨‍👩‍👧 Parent tip
At bedtime, "be a firefly" with your child: breathe in and imagine your hand lighting up, then breathe out and let the light slowly go dark. In Taiwan, spring (about March to May) is a great time to see fireflies. When you go, keep your flashlight off and don't catch them, so they can keep talking in the dark.

⏱ The story is about 8 minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 5 集：為什麼螢火蟲會發光？

Next episode: Why do seeds grow?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: why do fireflies glow, and why do they blink?
Summary: Lili the little squirrel and her friend Mumu see tiny lights blinking in the grass by the river, and wonder how fireflies glow without lamps. Grandpa Gugu explains how fireflies talk with their light, then asks everyone to imagine a little firefly in their hand, lighting up as they breathe in and going dark as they breathe out. An 8-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, fireflies, light, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| firefly | 螢火蟲 | It's a firefly! |
| glow | 發光 | Why do fireflies glow? |
| blink | 一閃一閃 | Some blink fast, and some blink slow. |
| lantern | 燈籠 | Their little bottoms look like little lanterns. |
| dark | 暗的 | Fireflies love dark nights. |
| hot | 燙的、熱的 | Is that light hot? |
| breathe in | 吸氣 | Slowly breathe in, and the little firefly gently lights up. |
| night light | 小夜燈 | It was like a tiny night light. |

**在地化紀錄**
- 「森林裡，天黑了。小溪旁邊的草叢裡，溪水輕輕地流，蟲兒輕輕地唱歌。」→ Night came to the forest. By the little river, the water flowed gently, and the little bugs sang softly in the grass.（開頭同第 4 集；「小溪」用 little river 不用 stream／creek：比較好懂，也跟第 2 集英文版的 the little river 一致）
- 「坐在小溪邊的大石頭上，聽著溪水的聲音」→ sat on a big rock by the river. They listened to the sound of the water.（一句分成兩個短句）
- 「一閃，暗了。又一閃，亮了。」→ It went dark. Then it lit up again.（中文的「一閃」英文沒有對應的單音節說法，前面 a tiny little light came on 已經是「亮起來」，後面只說暗、再亮）
- 「一閃一閃的」→ blinking, blinking；「一閃，一閃」→ Blink, blink.（整集固定用 blink，是這集的單字；不用 flash、twinkle：twinkle 在第 4 集是星星）
- 「牠們的屁股，好像一盞一盞的小燈籠」→ Their little bottoms look like little lanterns.（「屁股」用孩子的說法 bottoms，不用 butts；台灣孩子熟悉元宵節的燈籠，lantern 保留當單字）
- 「螢火蟲身上又沒有燈，牠們為什麼會發光呢？」→ But fireflies don't have lamps. Why do fireflies glow?（後半句跟標題問題一字不差）
- 「一隻小螢火蟲，一閃一閃地，跟著他們，飛向大橡樹」→ One little firefly followed them to the big oak tree, blinking, blinking.（「飛向」併進 followed…to）
- 「肚子的最後面，有一個會發光的地方。牠的身體裡，自己就會做出光來。」→ At the very end of a firefly's tummy, there is a part that glows. Its body makes the light all by itself.（tummy 比 belly／abdomen 好懂）
- 「那個光，會不會燙燙的？」→ Is that light hot?
- 「涼涼的光，幾乎一點也不熱，所以牠不會被自己燙到」→ A firefly's light is a cool light. It makes almost no heat, so the firefly never gets burned.（cool light 是英文「冷光」的常見說法，也是孩子懂的字；「幾乎一點也不熱」直譯 almost not hot at all 不自然，改成 makes almost no heat，跟前一句 makes the light 呼應；查核同中文版：幾乎不發熱，不是比周圍冷）
- 「那，牠們為什麼要一閃一閃的呢？」→ Then why do they blink?
- 「用光在說話……我在這裡喔，你在哪裡呀？」→ fireflies talk with their light. Blink, blink. It's like saying hello to a friend: I'm here! Where are you?（中文版的問句是中段孩子的好奇，英文一樣在中段）
- 「認得出自己的朋友」→ they know which lights are their friends（tell…apart、recognize 對孩子太難）
- 「天黑黑的，牠們小小的光，才看得清楚」→ When the night is dark, their tiny lights are easy to see.
- 「跟小螢火蟲，玩一個小遊戲」「先躺好，身體軟軟的。眼睛，慢慢地閉起來。」→ 照第 4 集同一句的譯法。
- 「手心裡，停著一隻小小的螢火蟲」→ a tiny little firefly, resting in your hand（「手心」palm 比較難，用 hand；「停著」用 resting，不用 landing）
- 「吸氣，亮起來。吐氣，暗下去。」→ Breathe in, light up. Breathe out, go dark.（breathe in／out 跟共用放鬆段的說法一致）
- 「跟著手心裡的小螢火蟲，一亮，一暗，慢慢地呼吸」→ Light up, go dark. They breathed slowly, with the little firefly in their hands.（「一亮，一暗」照前一句的說法重複，孩子容易跟上）
- 「安安靜靜地陪著你」→ It stays with you, quietly.（同第 4 集，不用 keep you company）
- 「眼皮，慢慢地變得好睏」「棉棉慢慢地走回草叢裡的家……當作小被子」「草叢裡的蟲兒……」「風，慢慢地安靜了……」→ 照前幾集同一句的譯法。
- 「停在樹洞口……好像一盞小小的夜燈」→ The little firefly rested at the door of the tree hole. Blink, blink. It was like a tiny night light.（「樹洞口」用 the door of the tree hole，比 entrance／opening 好懂；night light 台灣孩子熟悉，當單字）
- 「小螢火蟲的光，越來越慢，越來越輕」→ The little firefly's light blinks slower and slower, softer and softer.（「光越來越慢」英文要有動詞，用 blinks；後段時態同前幾集：最後一句旁白用現在式）
- 「和手心裡的小螢火蟲，一起睡覺」→ Go to sleep, with the little firefly in your hand.
- 中文版的 `[音量]`（棉棉、栗栗前段兩句 -2dB、棉棉中段一句 -2dB、結尾 -3dB）沒有抄，生成後重新量。中文版結尾兩句樣板（晚安森林、晚安栗栗）是替換錄音，英文版不能用，照前幾集英文版直接用模型念的。

**知識點**：照中文版的查核（National Geographic Education、WSU Ask Dr. Universe、Piedmont Master Gardeners、National Geographic Kids、Firefly Conservation & Research、DarkSky International、PMC 研究、農業部農村發展及水土保持署），沒有新增事實。中文版「說用光說話、跟朋友打招呼，不說求偶」「沒有說所有螢火蟲都會閃」英文版也照做（Each kind of firefly blinks in its own way）。節目說明 Parent tip 的台灣賞螢季（3 到 5 月）照中文版的爸媽小提醒，來源同中文版。

**生成紀錄（2026-11-03）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API，英文共用片段用快取。棉棉靠靜音切開，其他三個角色用語音辨識切開。
- 逐句辨識核對：39 句都跟台詞對得上，沒有重複或漏念。trim_tails：句尾都乾淨；旁白「The little firefly rested…」最後的 night light 被辨識成 nightlight，程式不判斷，請用耳朵聽。
- 句首語氣聲（照 ep04 使用者的試聽意見，先處理掉；四個角色都改成人工切點檔，固定切點）：
  - 棉棉（`build/segments/batch_c765786c26ccc992.cuts.txt`）：第 2–5 句開頭都有一聲「hmm」，再停 0.3–1.3 秒才開口，剪掉。
  - 栗栗（`batch_66be41c23487c96e.cuts.txt`）：「Good night, Mumu……」開頭的「oh」剪掉。「So when it gets dark…」So 後面停約 1 秒，So 是台詞，保留。
  - 咕咕爺爺（`batch_8d362556d2e3722d.cuts.txt`）：「No, it isn't…」「That's right…」開頭各有一聲短短的語氣聲（峰值約 -7～-9 dB，Whisper 聽成 thank you／yeah），剪掉。
  - 旁白（`batch_a7d362196d9cf4dd.cuts.txt`）：語音辨識的自動切點把第 1、4、6 句句尾的最後一個音節（grass、blinking、sleepy）分到下一句開頭（逐句核對時沒有被發現），改成在句間停頓下刀。第 8、11、14 句開頭很輕的氣音（峰值 -20～-29 dB）剪掉。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：中段 -16.8～-23.3；後段旁白「Lili and Mumu gave a tiny little yawn…」-18.5、「Mumu slowly walked home…」-18.4，各加 `[音量 -1dB]`；栗栗「Good night, Mumu……」-17.7（前一句棉棉 -19.3），加 `[音量 -2dB]`。調整後後段和結尾 -19.3～-23.1。
- mp3：-16.9 LUFS、峰值 -1.7 dBFS；故事約 8 分 5 秒，全長 18 分 8 秒。
- 使用者試聽：咕咕爺爺「…It stays with you, quietly.」句尾的吸氣剪掉（切點結束從 128.55 改成 127.40，quietly 在 126.9 念完，128.05 起是約 1 秒的吸氣），其他 OK。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）
- 「firefly」「fireflies」「firefly's」：複數和所有格要念清楚
- 「blinking, blinking」「Blink, blink.」：重複的字有沒有被吃掉或多念
- 「One, two, three……」：聽聽數數的節奏是否自然（中文版這句是栗栗興奮地數）
- 「Their little bottoms look like little lanterns.」：bottoms 有沒有念得自然
- 「lights up」「light up, go dark」：吸氣、吐氣引導那 3 句的節奏
- 句首單音節：棉棉「Lili, look…」、栗栗「It's a firefly!」「Then why do they blink?」「So when it gets dark…」、咕咕爺爺「No, it isn't.」「That's right.」要聽有沒有被切掉
- 關鍵單字的句子：firefly、glow、blink、lantern、dark、hot、breathe in、night light
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
