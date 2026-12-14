# Why Forest｜Episode 7: Why does the sky get dark at night?

- 中文版：`episodes/ep07_night.md`（[CHT] 為什麼森林｜第 7 集：為什麼晚上天會變黑？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：太陽沒有跑走；我們住的地球是一顆好大好大的球，一直慢慢地轉圈圈，轉得很穩，所以感覺不到；面向太陽的那一邊是白天，背對太陽的那一邊是晚上；地球轉一圈是一整天，我們這邊天黑的時候，地球另一邊正是早上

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

[背景 河水]
@旁白 {storytelling, warm, slow} It was evening. The little river by the forest was shining, gold and bright.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, sat on a big rock by the river. They watched the sun slowly go down behind the mountain.
[停頓 2秒]
@棉棉 {slow, soft, amazed} Lili, look. The sky is turning orange.
[停頓 1秒]
@旁白 {storytelling, warm, a little wonder} Little by little, the sun hid behind the mountain. The sky turned from orange to purple, and then to a deep, dark blue.
[停頓 2秒]
@栗栗 {surprised but soft} Oh, the sun is gone. And the sky is slowly getting dark.
[停頓 1秒]
[背景 河水 夜晚蟲鳴]
@旁白 {storytelling, warm, slow} In the grass, the little bugs began to sing softly.
[停頓 1秒]
@栗栗 {curious, thinking hard} Where does the sun go every night? Why does the sky get dark at night?
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} I don't know…… Let's go and ask Grandpa Gugu.
[停頓 1秒]
[背景 夜晚蟲鳴]
@旁白 {storytelling, warm, slow} Lili and Mumu slowly walked along the little river, back to the big oak tree. They looked up, at the highest branch.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, where did the sun go? Why does the sky get dark at night?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> The sun didn't go anywhere at all.
[停頓 1秒]
@咕咕爺爺 {slow, clear} The place we live on is called the Earth. The Earth is a very, very big ball. It's so big that when we stand on it, it looks flat.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} This big ball is always turning, slowly, round and round. It turns so smoothly that we can't feel it at all.
[停頓 2秒]
@棉棉 {slow, soft, curious} The Earth is turning round and round?
[停頓 1秒]
@咕咕爺爺 {slow, clear} That's right. When our side turns to face the sun, the sunlight shines on us. That's daytime.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} When our side turns away from the sun, the sunlight can't reach us. The sky gets dark, and that's night.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} So, the sun didn't go away. We slowly turned with the Earth, away from the sun.
[停頓 2秒]
@栗栗 {quiet, understanding} So, the sun isn't gone. It's just night on our side.
[停頓 1秒]
@咕咕爺爺 {kind, warm} That's right. Right now, on the other side of the Earth, the little animals are warm in the sunshine. They are just waking up.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} When the Earth turns all the way around, that's one whole day. When our side turns back to face the sun, it will be tomorrow morning.
[停頓 2秒]
@咕咕爺爺 {kind, warm} Now, let's pretend to be a little Earth, too. Okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} First, lie down. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Imagine a warm sun, shining on your little face. Warm and bright. This is daytime.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} Slowly breathe in. And slowly, breathe out.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} If you like, you can slowly turn onto your side. Just like the Earth, turning away from the sun.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} It's okay if you don't turn. Just imagine the sunlight on your face, little by little, getting darker.
[停頓 4秒]
[音量 -2dB]
@咕咕爺爺 {gentle, guiding, very slow} Now, it's night on your side.
[音量 0dB]
[停頓 5秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. They were each a little Earth, breathing slowly.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} When it gets dark, it's time to rest. The sun is still shining, on the other side of the Earth. And on our side, we can sleep, feeling safe.
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} Lili and Mumu gave a tiny little yawn. <yawn> Their eyes slowly got very sleepy.
[停頓 2秒]
@棉棉 {very sleepy, soft} Good night, Lili……
[停頓 2秒]
[音量 -3dB]
@栗栗 {very sleepy, soft} Good night, Mumu……
[音量 0dB]
[停頓 2秒]
@旁白 {slower, softer} Mumu slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She curled up her tail, like a little blanket.
[停頓 3秒]
@旁白 {slower, softer} Now the sky was a deep, soft black.
[停頓 3秒]
[音量 -2dB]
@旁白 {very slow, very soft} In the grass, the little bugs are still softly singing their little songs.
[音量 0dB]
[停頓 3秒]
@旁白 {very slow, almost whispering} The big, big Earth slowly turns. The whole forest faces away from the sun, resting quietly.
[停頓 4秒]
@旁白 {very slow, almost whispering} In the tree hole, Lili's eyes slowly, slowly close.
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} Good night, Lili.
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Go to sleep, with the Earth slowly turning, round and round.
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

**節目說明（Show notes）草稿**
```
標題：[EN] Why Forest｜Episode 7: Why does the sky get dark at night?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

In the evening, Lili the little squirrel and her friend Mumu sit by the river and watch the sun hide behind the mountain, as the sky turns from orange to purple to deep blue. Where does the sun go every night? Grandpa Gugu says the sun didn't go anywhere at all, and asks everyone to lie in bed and become a little Earth, slowly turning into night…

🌍 What we learn
The Earth is a very big ball, and it is always turning. It turns all the way around about once a day. The half of the Earth that faces the sun has daytime, and the half that faces away has night. The sun looks like it rises in the east and sets in the west, but it is really the Earth that is turning. The Earth turns so smoothly that we, the air, and the oceans all turn along with it, so we can't feel it. When it gets dark where we live, it is morning on the other side of the Earth.

👨‍👩‍👧 Parent tip
In the daytime, use a flashlight as the sun and an orange or a ball as the Earth. Put a small sticker on the ball as "our home," then slowly turn the ball: when is the sticker on the bright side, and when is it on the dark side? At bedtime, play "be a little Earth" again: imagine the sunlight on your face, then slowly turn onto your side and let your side become night.

⏱ The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 and a half minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 7 集：為什麼晚上天會變黑？

Next episode: Why are owls awake at night?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: where does the sun go at night?
Summary: Lili the little squirrel and her friend Mumu watch the sun go down by the river, and wonder where the sun goes every night. Grandpa Gugu tells them about our big, turning Earth, then asks everyone to imagine warm sunlight on their face, slowly turn onto their side, and let their side become night. An 8½-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, day and night, Earth, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| sun | 太陽 | Oh, the sun is gone. |
| Earth | 地球 | The place we live on is called the Earth. |
| ball | 球 | The Earth is a very, very big ball. |
| turn | 轉、轉動 | This big ball is always turning, slowly, round and round. |
| face | 面向、面對 | When our side turns to face the sun, the sunlight shines on us. |
| daytime | 白天 | Warm and bright. This is daytime. |
| dark | 暗的、黑的 | The sky gets dark, and that's night. |
| other side | 另一邊 | The sun is still shining, on the other side of the Earth. |

**在地化紀錄**
- 「傍晚的時候，森林旁邊的小河，閃著金金亮亮的光」→ It was evening. The little river by the forest was shining, gold and bright.（一句分成兩個短句；little river 同前幾集）
- 「看著太陽，慢慢地往山的後面走」→ They watched the sun slowly go down behind the mountain.（太陽「走」直譯 walk 不自然，用 go down；後面「躲到山的後面」用 hid，保留擬人）
- 「天空變成橘色的了」→ The sky is turning orange.（turn 是這集的單字，「變成」也用 turn，讓孩子先聽到這個字）
- 「天空從橘色，變成紫色，再變成深深的藍色」→ The sky turned from orange to purple, and then to a deep, dark blue.
- 「咦，太陽不見了。天，也慢慢變黑了。」→ Oh, the sun is gone. And the sky is slowly getting dark.（「咦」用 Oh，不用 Huh：Huh 聽起來比較像沒聽清楚）
- 「太陽每天晚上，都跑去哪裡了呀？為什麼晚上，天會變黑呢？」→ Where does the sun go every night? Why does the sky get dark at night?（後半句跟標題問題一字不差）
- 「沿著小河，慢慢地走回大橡樹下面，抬起頭，看向最高的樹枝」→ slowly walked along the little river, back to the big oak tree. They looked up, at the highest branch.
- 「太陽去哪裡了？晚上，天為什麼會變黑呀？」→ where did the sun go? Why does the sky get dark at night?
- 「太陽呀，其實哪裡也沒有去喔」→ The sun didn't go anywhere at all.（「呀」「喔」的語氣交給 `<chuckle>` 和 style）
- 「大到我們站在上面，看起來都是平平的」→ It's so big that when we stand on it, it looks flat.
- 「一直慢慢地轉圈圈。轉得好穩好穩，所以我們一點都感覺不到」→ This big ball is always turning, slowly, round and round. It turns so smoothly that we can't feel it at all.（「轉圈圈」整集固定用 turn／turning round and round，不用 spin、rotate：turn 是孩子最熟的字，也跟「翻身」turn onto your side 連起來；「穩」用 smoothly，steady 比較難）
- 「地球，在轉圈圈？」→ The Earth is turning round and round?（中段的問句，跟中文版一樣）
- 「轉到面向太陽……就是白天」「轉到背對太陽，陽光照不到了」→ turns to face the sun… That's daytime.／turns away from the sun, the sunlight can't reach us.（「背對」用 turns away from／faces away from，不用 back to the sun：英語孩子比較少這樣說）
- 「是我們跟著地球，慢慢地轉過去，背對太陽了」→ We slowly turned with the Earth, away from the sun.
- 「所以，太陽沒有不見。是我們這一邊，變成晚上了。」→ So, the sun isn't gone. It's just night on our side.
- 「地球另一邊的小動物，正被太陽照得暖暖的，剛剛起床呢」→ on the other side of the Earth, the little animals are warm in the sunshine. They are just waking up.
- 「地球慢慢地轉一整圈，就是一整天」→ When the Earth turns all the way around, that's one whole day.（「慢慢地」沒有翻：中文版查核備註說「慢慢」指一圈要一整天，不是速度；英文 slowly turns all the way around 容易讓人以為很慢，拿掉比較準確）
- 「現在，我們也來當一顆小小的地球，好不好？」→ Now, let's pretend to be a little Earth, too. Okay?（「當一顆地球」直譯 be an Earth 不自然，加 pretend；Okay? 同第 6 集）
- 「先躺好，眼睛，慢慢地閉起來」→ First, lie down. Now, slowly close your eyes.
- 「慢慢地吸一口氣，再慢慢地，吐出來」→ Slowly breathe in. And slowly, breathe out.（breathe in／out 同共用放鬆段）
- 「慢慢地翻個身，側躺著，好像地球轉過去，背對太陽」→ you can slowly turn onto your side. Just like the Earth, turning away from the sun.（「翻身」用 turn onto your side，不用 roll over：跟地球的 turn 同一個字，孩子聽得出兩者的關聯）
- 「不翻身也沒關係。只要想像，臉上的陽光，一點一點，暗下來」→ It's okay if you don't turn. Just imagine the sunlight on your face, little by little, getting darker.
- **「你的這一邊，變成晚上了。軟軟地，躺好。」→ Now, it's night on your side.**（只翻前半句：中文版試聽後使用者覺得後半句「軟軟地，躺好」聽不懂，切點檔把音檔剪到「變成晚上了」，製作備註寫明重新生成時要把台詞改成只有前半句。英文版是新的一批，直接照改過的版本翻）
- 「也閉上眼睛，當一顆小小的地球，慢慢地呼吸」→ Lili and Mumu closed their eyes, too. They were each a little Earth, breathing slowly.（兩個人各當一顆，用 each，避免 Earths 這個不自然的複數）
- 「天黑了，就是休息的時候。太陽在地球的另一邊，好好地照著。我們這一邊，就安心地睡覺。」→ When it gets dark, it's time to rest. The sun is still shining, on the other side of the Earth. And on our side, we can sleep, feeling safe.（「安心」不用 safe and sound 這個慣用語，用 feeling safe）
- 「眼皮，慢慢地變得好睏」「棉棉慢慢地走回草叢裡的家……當作小被子」「草叢裡的蟲兒……」→ 照第 5、6 集同一句的譯法。
- 「天空，已經變成深深的、軟軟的黑色」→ Now the sky was a deep, soft black.
- 「大大的地球，慢慢地轉。整座森林，都背對著太陽，安安靜靜地休息。」→ The big, big Earth slowly turns. The whole forest faces away from the sun, resting quietly.（後段時態同前幾集：最後幾句旁白用現在式。這裡的 slowly 是睡前的節奏，保留）
- 「栗栗在樹洞裡，眼睛，慢慢地，閉起來了」→ In the tree hole, Lili's eyes slowly, slowly close.（同第 6 集後半句）
- 「和慢慢轉圈圈的地球，一起睡覺」→ Go to sleep, with the Earth slowly turning, round and round.（同第 5、6 集結尾的句型）
- 中文版的 `[音量]`（栗栗「咦」-3、結尾第二句起 -4／-3）沒有抄，生成後重新量。中文版結尾兩句樣板（晚安森林、晚安栗栗）是替換錄音，英文版不能用，照前幾集英文版直接用模型念的。
- 中文版要注意的「轉」（zhuàn／zhuǎn）在英文沒有問題。

**知識點**：照中文版的查核（EU-UNAWE〈Spinning Day and Night〉、EdPlace、EarthSky、NASA StarChild），沒有新增事實。英文版一樣不提地球轉得多快（中文版的考量：怕孩子害怕或興奮），「一直慢慢地轉」翻成 always turning, slowly, round and round；「轉一整圈是一整天」那句拿掉 slowly（見在地化紀錄）。節目說明 What we learn 的「太陽看起來東升西落，其實是地球在轉」「我們和空氣、海水都跟著一起轉」照中文版節目說明；Parent tip 的手電筒＋柳丁實驗照中文版的爸媽小提醒。

**生成紀錄（2026-11-11）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API，英文共用片段用快取。棉棉靠靜音切開，其他三個角色用語音辨識切開。
- 逐句辨識核對：41 句都跟台詞對得上，沒有重複或漏念。只差一兩個字、請用耳朵聽的：棉棉「The sky is turning orange」被聽成 this guy、旁白「Good night, Why Forest.」被聽成 y forest、栗栗「Good night, Mumu」被聽成 momo、旁白 `<yawn>` 被聽成 hmm。
- 切點修正（旁白、栗栗、咕咕爺爺改成人工切點檔；棉棉照自動）：
  - 旁白（`build/segments/batch_c3165ccbf88ff49e.cuts.txt`）：語音辨識的自動切點把第 1、4、5 句最後的音節（bright、softly、branch）分到下一句開頭（同 ep05、ep06），改在句間的靜音下刀；第 2 句開頭的輕吸氣一起剪掉。第 11 句句尾 quietly 的 -ly 被切掉一點，延長到 117.60。第 13 句「Today…」開頭的一聲「oh」（129.9–130.2，峰 -28 dB）剪掉，從 131.55 開始。
  - 栗栗（`batch_ed170a0febb39d60.cuts.txt`）：第 1 句句尾後的「hmm」（6.75–6.95）剪掉，到 5.85（trim_tails 也抓到）；第 4 句「So, the sun isn't gone.」開頭有 0.8 秒的「oh」（21.45–22.25），從 22.38 開始。
  - 咕咕爺爺（`batch_1cc132c34c971e75.cuts.txt`）：第 3 句的起點落在一口輕吸氣中間（20.0–20.3，約 -40 dB），改從 20.40 開始。
- 所有切點都在安靜處（切點前後 40 毫秒 < -45 dB）。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：中段 -19.1～-21.8；加 `[音量]` 的三句：咕咕爺爺「Now, it's night on your side.」-18.3 → -2dB；栗栗「Good night, Mumu……」-18.4（前一句棉棉 -21.7）→ -3dB；旁白「In the grass, the little bugs are still…」-17.7 → -2dB。調整後後段和結尾 -19.4～-22.7。
- mp3：-16.9 LUFS、真峰值 -0.9 dBFS（比 -1 dBTP 的目標高 0.1 dB，限幅器設在 -2 dBFS，是 mp3 編碼的過衝；ep04 英文版 -1.0，沒有改程式）；故事約 8 分 39 秒，全長 18 分 43 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）
- 「Earth」：th 的音、大寫的專有名詞要念得像名字（the Earth）
- 「turn」「turning」「turns away」「turn onto your side」：整集重複很多次，聽有沒有含糊
- 「round and round」：重複的字有沒有被吃掉
- 「It's so big that when we stand on it, it looks flat.」「It turns so smoothly that we can't feel it at all.」：比較長的句子，聽節奏
- 「The Earth is turning round and round?」：要像問句（棉棉的驚訝）
- 「Now, it's night on your side.」：中文版這句後半被剪掉，英文只有前半，聽是不是自然收尾
- 句首單音節：栗栗「Oh, the sun is gone.」「So, the sun isn't gone.」、咕咕爺爺 `<chuckle>` The sun…、「That's right.」「So, the sun didn't…」「First, lie down.」「Now, it's night…」、棉棉「Lili, look.」要聽有沒有被切掉
- 關鍵單字的句子：sun、Earth、ball、turn、face、daytime、dark、other side
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚（ep06 語音辨識聽成 wide forest，使用者試聽沒問題）
