# Why Forest｜Episode 8: Why are owls awake at night?

- 中文版：`episodes/ep08_owl.md`（[CHT] 為什麼森林｜第 8 集：為什麼貓頭鷹晚上醒著？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：很多貓頭鷹白天睡覺、晚上醒著，因為牠們要吃的小蟲子，很多晚上才出來；貓頭鷹的眼睛又大又圓，一點點光就看得見；圓圓的臉像一個小碗，可以把聲音收進耳朵裡；羽毛軟軟的，飛的時候幾乎沒有聲音；每一種動物，都有自己睡覺的時間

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
@旁白 {storytelling, warm, slow} It was night. The moon was up above the big oak tree. In the grass, the little bugs were softly singing.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, played under the big oak tree all day. Now, it was time to go home and sleep.
[停頓 2秒]
@棉棉 {slow, soft, sleepy} Lili, every night, when we go to sleep, Grandpa Gugu is still awake.
[停頓 1秒]
@栗栗 {curious, thinking} You're right. In the daytime, when we come to play, Grandpa Gugu is up on his branch. His eyes are closed, and he is sleeping.
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} We sleep at night, and Grandpa Gugu sleeps in the daytime. That's so strange.
[停頓 1秒]
@栗栗 {curious, thinking hard} Why doesn't Grandpa Gugu sleep at night? Why is he awake?
[停頓 1秒]
@棉棉 {slow, soft} Then, let's go and ask Grandpa Gugu.
[停頓 1秒]
@旁白 {storytelling, warm, slow} Lili and Mumu quietly looked up, at the highest branch of the big oak tree.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why are you awake at night, and asleep in the daytime?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> Oh, this is a question about me. Okay, let me tell you, slowly.
[停頓 1秒]
@咕咕爺爺 {slow, clear} Many owls, like me, are awake at night. That's because our dinner, like little bugs, often comes out at night, for a little walk.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} So, when everyone is asleep, that's when I go out to find my dinner.
[停頓 2秒]
@棉棉 {slow, soft, curious} But it's so dark at night. Can you see, Grandpa Gugu?
[停頓 1秒]
@咕咕爺爺 {slow, clear} Yes, I can. Look, my eyes are big and round. With just a little moonlight, and a little starlight, I can see.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} My ears are very good at listening, too. My face is round, like a little bowl. It catches tiny sounds, and sends them into my ears.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} I can even hear a tiny, tiny sound, under the fallen leaves.
[停頓 2秒]
@栗栗 {quiet, amazed} Wow. Grandpa Gugu, your ears are amazing.
[停頓 1秒]
@咕咕爺爺 {kind, warm} And there's more. My feathers are soft. When I fly, I make almost no sound at all. So I don't wake up anyone who is sleeping.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} When the sun comes up, I find a quiet branch. I close my eyes, and have a good, long sleep.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} Every animal has its own time to sleep. You sleep at night, and I sleep in the daytime. Everyone needs lots of sleep.
[停頓 2秒]
@咕咕爺爺 {kind, warm} Now, let's pretend to be little owls, too. Let's listen to the night, with our ears. Okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} First, lie down, and keep your body still. Now, slowly close your eyes.
[停頓 3秒]
[背景 夜晚蟲鳴 河水]
@咕咕爺爺 {gentle, guiding, slow} Little owl, listen quietly. Can you hear the little bugs in the grass, softly singing?
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Now, listen far away. Far, far away, the water in the little river slowly flows.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Last, listen to the sound closest to you. It's you, slowly breathing in, and breathing out.
[停頓 5秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. They were each a little owl, listening quietly.
[停頓 2秒]
[背景 夜晚蟲鳴]
@咕咕爺爺 {gentle, reassuring} The night is full of little sounds. Listen, and feel safe. I will be up in the tree, quietly watching over the forest.
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} Lili and Mumu gave a tiny little yawn. <yawn> Their eyes slowly got very sleepy.
[停頓 2秒]
[音量 -2dB]
@棉棉 {very sleepy, soft} Good night, Lili……
[音量 0dB]
[停頓 2秒]
[音量 -6dB]
@栗栗 {very sleepy, soft} Good night, Mumu……
[音量 0dB]
[停頓 2秒]
@旁白 {slower, softer} Mumu slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She curled up her tail, like a little blanket.
[停頓 3秒]
@旁白 {slower, softer} On the highest branch, Grandpa Gugu's big eyes quietly watched over the forest.
[停頓 3秒]
@旁白 {very slow, very soft} In the grass, the little bugs are still softly singing their little songs.
[停頓 3秒]
@旁白 {very slow, almost whispering} The wind slowly became quiet. The leaves slowly became quiet, too.
[停頓 4秒]
@旁白 {very slow, almost whispering} In the tree hole, Lili's eyes slowly, slowly close.
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} Good night, Lili.
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Grandpa Gugu is in the big tree, gently watching over you.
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

**節目說明（Show notes）草稿**（⏱ 的長度是預估，生成後照實際結果改）
```
標題：[EN] Why Forest｜Episode 8: Why are owls awake at night?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

Every night, when Lili the little squirrel and her friend Mumu go to sleep, Grandpa Gugu is still awake. And in the daytime, he sleeps on his branch. Why are owls awake at night? This time, Grandpa Gugu tells a story about himself: big round eyes, a face like a little bowl, soft feathers… and he asks everyone to become a little owl, and listen to the night…

🦉 What we learn
Many owls are nocturnal: they rest in the trees during the day and come out at night to find food. In Taiwan, the common Collared Scops Owl eats insects, mice, and other small animals. Owls have very big eyes with lots of light-sensing cells, so they can see when it is very dark. The ring of feathers on an owl's face works like a satellite dish, gathering sounds into its ears. Their soft feathers let them fly almost without a sound. Some owls, like the Burrowing Owl, are active in the daytime.

👨‍👩‍👧 Parent tip
At bedtime, after the lights are off, be "little owls" together: close your eyes and take turns saying what sounds you can hear, like the air conditioner, a car far away, or someone walking. Last, listen to your own breathing. In the daytime, you can also cup your hands like little bowls behind your ears, and see if sounds get a little louder.

⏱ The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 and a half minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 8 集：為什麼貓頭鷹晚上醒著？

Next episode: Why do we need to sleep?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: why do owls stay awake when we go to sleep?
Summary: Lili the little squirrel and her friend Mumu notice that Grandpa Gugu sleeps in the daytime and stays awake at night. Grandpa Gugu tells them about his big round eyes, his bowl-shaped face, and his soft, quiet feathers, then asks everyone to lie still, become a little owl, and listen to the night. An 8½-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, owls, night animals, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| owl | 貓頭鷹 | Many owls, like me, are awake at night. |
| awake | 醒著的 | Grandpa Gugu is still awake. |
| daytime | 白天 | Grandpa Gugu sleeps in the daytime. |
| round | 圓的 | Look, my eyes are big and round. |
| bowl | 碗 | My face is round, like a little bowl. |
| ear | 耳朵 | Grandpa Gugu, your ears are amazing. |
| feather | 羽毛 | My feathers are soft. |
| listen | 聽 | Little owl, listen quietly. |

**在地化紀錄**
- 咕咕爺爺的自稱：中文版用第一人稱「爺爺」（爺爺的眼睛、爺爺就看得見），英文版改用 I／my。英文的 Grandpa will… 偶爾可以，整段都這樣說會很繞，孩子也容易搞不清楚是誰在說話。
- 「晚上，月亮掛在大橡樹的上面」→ It was night. The moon was up above the big oak tree.（「掛」直譯 hung 對孩子比較難，用 was up above）
- 「在大橡樹下面玩了一整天，現在，要準備回家睡覺了」→ played under the big oak tree all day. Now, it was time to go home and sleep.
- 「栗栗，我們每天晚上要睡覺的時候，咕咕爺爺都還醒著耶」→ Lili, every night, when we go to sleep, Grandpa Gugu is still awake.（awake 是這集的單字，先讓孩子聽到）
- 「對耶。白天我們來大橡樹下面玩，咕咕爺爺都在樹枝上，閉著眼睛睡覺」→ You're right. In the daytime, when we come to play, Grandpa Gugu is up on his branch. His eyes are closed, and he is sleeping.（一句太長，拆成三個短句；「大橡樹下面」前一句才說過，省略）
- 「好奇怪喔」→ That's so strange.（不用 funny：funny 對學英文的孩子是「好笑」）
- 「為什麼咕咕爺爺，晚上不睡覺，要醒著呢？」→ Why doesn't Grandpa Gugu sleep at night? Why is he awake?（中文是一個問句，英文用兩個短問句，同一句台詞）
- 「那，我們去問咕咕爺爺好了」→ Then, let's go and ask Grandpa Gugu.（同第 5、6 集的 Let's go and ask Grandpa Gugu）
- 「輕輕地，抬起頭，看向大橡樹最高的樹枝」→ quietly looked up, at the highest branch of the big oak tree.
- 「為什麼你晚上醒著，白天睡覺呀？」→ why are you awake at night, and asleep in the daytime?（awake／asleep 成對，好記）
- **「這是在問我自己的事呀。好，爺爺慢慢說給你們聽。」→ Oh, this is a question about me. Okay, let me tell you, slowly.**（中文的「問我自己的事」帶一點好笑的語氣，交給 `<chuckle>`）
- 「我們貓頭鷹，很多都是晚上醒著的。因為我們的晚餐，像是小蟲子，很多都是晚上才出來散步」→ Many owls, like me, are awake at night. That's because our dinner, like little bugs, often comes out at night, for a little walk.（保留中文版的「很多」→ many／often，不說全部的貓頭鷹；「散步」保留 for a little walk，可愛也避開捕捉的描寫）
- 「大家睡覺的時候，就是爺爺出門找晚餐的時候」→ when everyone is asleep, that's when I go out to find my dinner.（呼應共用片段「When everyone in the forest is asleep, Grandpa Gugu stays awake」）
- 「可是，晚上黑黑的，咕咕爺爺看得見嗎？」→ But it's so dark at night. Can you see, Grandpa Gugu?
- 「只要一點點月光，一點點星光，爺爺就看得見」→ With just a little moonlight, and a little starlight, I can see.
- 「爺爺的耳朵，也很會聽喔」→ My ears are very good at listening, too.
- 「臉圓圓的，像一個小碗，可以把小小的聲音，收進耳朵裡」→ My face is round, like a little bowl. It catches tiny sounds, and sends them into my ears.（「收進」用 catches…and sends them into，比 collects 具體）
- 「連落葉下面，很小很小的聲音，爺爺都聽得到」→ I can even hear a tiny, tiny sound, under the fallen leaves.（fallen leaves 是孩子比較少聽到的說法，但 leaves 在後段也出現）
- 「哇，咕咕爺爺的耳朵，好厲害喔」→ Wow. Grandpa Gugu, your ears are amazing.（中文是第三人稱，英文對著他說比較自然）
- 「還有喔，爺爺的羽毛，軟軟的。飛的時候，幾乎一點聲音都沒有，不會吵醒睡覺的大家」→ And there's more. My feathers are soft. When I fly, I make almost no sound at all. So I don't wake up anyone who is sleeping.（wake up 是片語動詞，但孩子很熟，保留）
- 「找一根安靜的樹枝，閉上眼睛，好好地睡覺」→ I find a quiet branch. I close my eyes, and have a good, long sleep.
- 「每一種動物，都有自己睡覺的時間。你們晚上睡，爺爺白天睡。大家都要睡飽飽的」→ Every animal has its own time to sleep. You sleep at night, and I sleep in the daytime. Everyone needs lots of sleep.（「睡飽飽」用 lots of sleep，不用 plenty）
- 「現在，我們也來當一隻小小的貓頭鷹，用耳朵，聽聽看夜晚，好不好？」→ Now, let's pretend to be little owls, too. Let's listen to the night, with our ears. Okay?（pretend、Okay? 同第 6、7 集；中段的問句，跟中文版一樣）
- 「先躺好，身體不要動。眼睛，慢慢地閉起來」→ First, lie down, and keep your body still. Now, slowly close your eyes.
- 「小貓頭鷹的耳朵，靜靜地聽。你有沒有聽到……？」→ Little owl, listen quietly. Can you hear the little bugs in the grass, softly singing?（直接叫聽眾 Little owl，比「小貓頭鷹的耳朵」自然；小實驗裡的問句跟中文版一樣，是引導不是驚喜）
- 「再聽遠一點。遠遠的地方，小河的水，慢慢地流」→ Now, listen far away. Far, far away, the water in the little river slowly flows.
- 「最後，聽聽離你最近的聲音。那是你自己，慢慢地，吸氣，吐氣」→ Last, listen to the sound closest to you. It's you, slowly breathing in, and breathing out.（breathe in／out 同共用放鬆段）
- 「也閉上眼睛，當一隻小小的貓頭鷹，安安靜靜地聽」→ Lili and Mumu closed their eyes, too. They were each a little owl, listening quietly.（同第 7 集 They were each a little Earth 的句型）
- 「夜晚有好多小小的聲音。你們安心地聽著，爺爺會在樹上，靜靜地守著森林」→ The night is full of little sounds. Listen, and feel safe. I will be up in the tree, quietly watching over the forest.（「守著森林」用共用片段的 watch over the forest，孩子每集都聽過；「安心」同第 7 集用 feel safe）
- 「最高的樹枝上，咕咕爺爺的大眼睛，靜靜地，看著森林」→ On the highest branch, Grandpa Gugu's big eyes quietly watched over the forest.（呼應上一段的 watching over）
- 「咕咕爺爺在大樹上，輕輕地陪著你」→ Grandpa Gugu is in the big tree, gently watching over you.（「陪著你」直譯 keeping you company 是慣用語，換成整集用的 watching over；中文版的考量一樣：貓頭鷹醒著，不寫「一起睡覺」）
- 「眼皮，慢慢地變得好睏」「棉棉慢慢地走回草叢裡的家……當作小被子」「草叢裡的蟲兒……」「風，慢慢地安靜了……」「栗栗在樹洞裡，眼睛，慢慢地，閉起來了」→ 照第 6、7 集同一句的譯法。
- 中文版的 `[音量]`（棉棉、栗栗晚安、後段旁白 -4／-3、結尾 -3）沒有抄，生成後重新量。中文版結尾兩句樣板（晚安森林、晚安栗栗）是替換錄音，英文版不能用，照前幾集英文版直接用模型念的。

**知識點**：照中文版的查核（Wild About Utah〈Owls: Silent Hunters〉、Science Trek〈Owls〉、Audubon〈Burrowing Owl〉、農業部、林業及自然保育署），沒有新增事實。英文版一樣用 many／often，不說「所有貓頭鷹」；吃東西只說 dinner, like little bugs，不提老鼠、不描寫捕捉。節目說明 What we learn 照中文版節目說明的知識點（領角鴞英文名 Collared Scops Owl；臉盤像 satellite dish；穴鴞 Burrowing Owl 白天活動）；Parent tip 照中文版的爸媽小提醒。

**生成紀錄（2026-11-14）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API，英文共用片段用快取。棉棉靠靜音切開，其他三個角色用語音辨識切開。
- 逐句辨識核對：39 句都跟台詞對得上，沒有重複或漏念。只差一兩個字、請用耳朵聽的：咕咕爺爺「Good night, Lili.」被聽成 lidly、旁白「Good night, Why Forest.」被聽成 y forest、旁白「Today, we found…」被聽成 we've found、Gugu 多次被聽成 goo goo。
- 切點修正（旁白、棉棉、栗栗改成人工切點檔；咕咕爺爺照自動）：
  - 旁白（`build/segments/batch_a4942110ea69a7f0.cuts.txt`）：第 4 句句尾 quietly 的 -ly 被分到第 5 句開頭（同 ep05–ep07），第 4 句延長到 40.40，第 5 句從 42.00 開始。
  - 棉棉（`batch_482e1ec188165059.cuts.txt`）：第 1 句句尾後的吸氣聲（8.4–9.0，約 -43 dB）剪掉，到 7.95。
  - 栗栗（`batch_efa06daf0023a67f.cuts.txt`）：第 4 句句尾後的聲音（33.0，-34 dB）剪掉，到 31.88（trim_tails 也抓到）；第 5 句「Good night, Mumu……」開頭有一聲「ha」（34.70–35.45，峰 -13 dB，像嘆氣），從 36.22 開始。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：中段 -18.5～-24.5（小實驗的咕咕爺爺 -23～-24.5，比較輕）；加 `[音量]` 的兩句：棉棉「Good night, Lili……」-17.5 → -2dB（-19.5）；栗栗「Good night, Mumu……」-15.9 → -6dB（-19.9；剪掉「ha」後剩下的人聲比較集中，-4dB 只到 -17.9）。後段和結尾 -19.0～-21.8。
- mp3：-17.0 LUFS、真峰值 -0.8 dBFS（同 ep07 英文版，mp3 編碼的過衝）；故事約 8 分 20 秒，全長 18 分 24 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）；這集 Grandpa Gugu 出現很多次，尤其「Grandpa Gugu, Grandpa Gugu, why are you…」
- 「owl」「owls」：要念成 /aʊl/，聽有沒有含糊成 all
- 「awake」「asleep」：兩個字很像，聽 why are you awake at night, and asleep in the daytime 有沒有分清楚
- 「bowl」「fallen leaves」「feathers」「starlight」：這集的生字
- 「Why doesn't Grandpa Gugu sleep at night? Why is he awake?」：兩個問句都要像問句
- 「Okay?」：要像問句、不要太大聲
- 句首單音節：栗栗「You're right.」「Wow.」、棉棉「Then, let's…」「But it's so dark…」、咕咕爺爺 `<chuckle> Oh, this is…`、「Yes, I can.」「And there's more.」「Last, listen…」要聽有沒有被切掉
- 咕咕爺爺第 1 句的 `<chuckle>`：中文版第 7、8 集都要人工切點，英文版第 7 集辨識沒問題，這集一樣要聽
- 關鍵單字的句子：owl、awake、daytime、round、bowl、ear、feather、listen
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
