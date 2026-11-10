# Why Forest｜Episode 6: Why do seeds grow?

- 中文版：`episodes/ep06_seed.md`（[CHT] 為什麼森林｜第 6 集：為什麼種子會長大？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：種子裡面有一棵小小的寶寶植物，還帶著自己的點心；泥土濕濕的、暖暖的時候，種子喝了水會脹大、醒過來；先長出小根往下鑽，再長出小芽往上找陽光；長出葉子以後，就能用陽光做自己的食物，慢慢長大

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
@旁白 {storytelling, warm, slow} It was a spring night, and the forest felt warm. It rained a little in the daytime, so the soil felt wet and soft.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, took a walk under the big oak tree. They listened to the little bugs singing in the grass.
[停頓 2秒]
@棉棉 {slow, soft, amazed} Lili, look. Something little and green is coming out of the soil.
[停頓 1秒]
@旁白 {storytelling, warm, a little wonder} Lili looked down for a long, long time. It was a tiny sprout, with two little leaves on top. Next to it was an acorn, cracked open.
[停頓 1秒]
@栗栗 {excited but soft} I remember now! Last autumn, I buried an acorn right here. And I forgot about it!
[停頓 1秒]
@棉棉 {slow, soft, dreamy} The acorn you forgot grew a little sprout, all by itself.
[停頓 1秒]
@栗栗 {curious, thinking hard} But an acorn has no mouth, and nobody feeds it. Why do seeds grow?
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} I don't know…… Let's go and ask Grandpa Gugu.
[停頓 1秒]
@旁白 {storytelling, warm, slow} Lili and Mumu gently looked up, at the highest branch of the big oak tree.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why do seeds grow?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> So, you found this little sprout. What a good question.
[停頓 1秒]
@咕咕爺爺 {slow, clear} Inside every seed, there is a tiny baby plant. The baby plant has its own snack, too. And it wears a hard little coat.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} The seed waits in the soil, quietly. When the soil is wet and warm, the seed slowly drinks water, and gets big and round. Then, it wakes up.
[停頓 2秒]
@棉棉 {slow, soft, curious} What happens when it wakes up?
[停頓 1秒]
@咕咕爺爺 {slow, clear} First, the baby plant grows a little root. The root goes down into the soil. It holds on to the soil, and drinks the water in the soil.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} Then, it grows a little sprout. The sprout goes up, up, out of the soil, to find the sunlight.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} At first, the little sprout eats the snack inside the seed. When its little leaves open, the leaves can use sunlight to make their own food. Day by day, it slowly grows bigger.
[停頓 2秒]
@栗栗 {quiet, understanding} So, with water and sunlight, the little sprout slowly grows bigger.
[停頓 1秒]
@咕咕爺爺 {kind, warm} That's right. A long, long time ago, this big oak tree was just a tiny little acorn, too.
[停頓 2秒]
@咕咕爺爺 {kind, warm} Now, let's all be little seeds, too. Okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} First, lie down under your blanket. Gently curl up your body, into a tiny little seed. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} The little seed is lying in the warm soil. Slowly breathe in, like drinking water, and the little seed gets big and round.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} Imagine your little feet growing a little root. Slowly, it goes down, into the soft soil.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} Imagine a little sprout growing on top of your head. Slowly, it goes up, and opens two little leaves.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, very slow} If you like, you can slowly stretch out your body. Then, lie still, all soft and cozy.
[停頓 5秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. They were tiny little seeds, breathing slowly.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} Little seeds don't need to hurry. In the warm soil, day by day, they slowly grow.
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
@旁白 {slower, softer} Under the big oak tree, the little sprout stood quietly in the wet soil.
[停頓 3秒]
@旁白 {very slow, very soft} In the grass, the little bugs are still softly singing their little songs.
[停頓 3秒]
@旁白 {very slow, almost whispering} The wind slowly became quiet. The leaves slowly became quiet, too.
[停頓 4秒]
@旁白 {very slow, almost whispering} In the soil, the little sprout slowly grows. In the tree hole, Lili's eyes slowly, slowly close.
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} Good night, Lili.
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Go to sleep, with the little seed in the soil.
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
標題：[EN] Why Forest｜Episode 6: Why do seeds grow?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

On a warm spring night, Lili the little squirrel and her friend Mumu find a tiny sprout under the big oak tree. It grew from an acorn Lili buried last autumn, and then forgot! But a seed has no mouth, so how does it grow? Grandpa Gugu says there is a tiny baby plant inside every seed, and asks everyone to curl up under their blanket and become a little seed, slowly growing a root and a sprout…

🌱 What we learn
Inside every seed is a tiny baby plant, with its own food packed inside and a coat on the outside. When the soil is wet and warm, the seed drinks water, gets bigger, and wakes up. First a little root grows down into the soil, then a little sprout grows up to find the sunlight. At first the sprout eats the food inside the seed. Once its leaves open, it can use sunlight to make its own food. Squirrels bury acorns in autumn to eat later, and the ones they never dig up can grow into new oak trees.

👨‍👩‍👧 Parent tip
Put a few mung beans on a wet paper towel with your child, and look at them every day: which comes out first, the root or the sprout? At bedtime, play "be a little seed" again: curl up under the blanket, breathe in like drinking water, then slowly stretch out.

⏱ The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 and a half minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 6 集：為什麼種子會長大？

Next episode: Why does the sky get dark at night?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: how does a tiny seed grow into a plant?
Summary: Lili the little squirrel and her friend Mumu find a tiny sprout growing from an acorn Lili forgot, and wonder how a seed with no mouth can grow. Grandpa Gugu tells them about the baby plant inside every seed, then asks everyone to curl up like a little seed, breathe in like drinking water, and imagine a root and a sprout slowly growing. An 8½-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, seeds, plants, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| seed | 種子 | Inside every seed, there is a tiny baby plant. |
| grow | 長大、長出 | Why do seeds grow? |
| acorn | 橡實 | Last autumn, I buried an acorn right here. |
| sprout | 小芽 | It was a tiny sprout, with two little leaves on top. |
| root | 根 | First, the baby plant grows a little root. |
| soil | 泥土 | The root goes down into the soil. |
| sunlight | 陽光 | The sprout goes up, up, out of the soil, to find the sunlight. |
| curl up | 縮起來 | Gently curl up your body, into a tiny little seed. |

**在地化紀錄**
- 「春天的晚上，森林裡暖暖的。白天才下過一場小雨，泥土摸起來，濕濕的、軟軟的。」→ It was a spring night, and the forest felt warm. It rained a little in the daytime, so the soil felt wet and soft.（「摸起來」併進 felt；「泥土」整集固定用 soil，是這集的單字，不換成 ground、dirt）
- 「在大橡樹下面散步，聽著草叢裡的蟲兒唱歌」→ took a walk under the big oak tree. They listened to the little bugs singing in the grass.（一句分成兩個短句；the little bugs 同前幾集）
- 「泥土裡，冒出一個綠綠的小東西」→ Something little and green is coming out of the soil.
- 「那是一棵小小的芽，頂著兩片小葉子，旁邊還黏著一顆裂開的橡實」→ It was a tiny sprout, with two little leaves on top. Next to it was an acorn, cracked open.（「黏著」直譯 stuck to 不自然，改成 next to；「芽」整集固定用 sprout，不用 seedling、shoot）
- 「我想起來了！這裡是去年秋天，我埋橡實的地方。我把它忘記了！」→ I remember now! Last autumn, I buried an acorn right here. And I forgot about it!（autumn 不用 fall，同 Reel 旁白第 10 集的理由：fall 容易被聽成「掉下來」）
- 「你忘記的橡實，自己長出小芽了耶」→ The acorn you forgot grew a little sprout, all by itself.（all by itself 同第 5 集）
- 「可是，橡實又沒有嘴巴，也沒有人餵它吃東西。小小的種子，為什麼會長大呢？」→ But an acorn has no mouth, and nobody feeds it. Why do seeds grow?（後半句跟標題問題一字不差，所以「小小的」沒有翻）
- 「輕輕地，抬起頭，看向大橡樹最高的樹枝」→ gently looked up, at the highest branch of the big oak tree.
- 「原來，你們找到這棵小芽了。這個問題，真好。」→ So, you found this little sprout. What a good question.
- 「都住著一棵小小的寶寶植物。寶寶旁邊，還帶著自己的點心，外面再穿一件硬硬的小外套。」→ Inside every seed, there is a tiny baby plant. The baby plant has its own snack, too. And it wears a hard little coat.（「住著」直譯 lives 用在植物上有點怪，用 there is；一句分成三個短句。「外套」seed coat 本來就是英文「種皮」的說法，剛好對得上）
- 「喝水，喝得胖胖的，就醒過來了」→ the seed slowly drinks water, and gets big and round. Then, it wakes up.（「胖胖的」直譯 fat 用在種子上，英語孩子聽起來會怪；plump、swell 太難，用 big and round。小實驗那句的「變得胖胖的」也用同樣說法）
- 「醒過來以後呢？」→ What happens when it wakes up?（And after that? 太短，孩子不知道在問什麼）
- 「往下鑽進泥土裡，抓住泥土，也喝泥土裡的水」→ The root goes down into the soil. It holds on to the soil, and drinks the water in the soil.（「鑽」用 goes down，不用 digs、pushes；soil 重複三次是刻意的）
- 「往上，往上，鑽出泥土，去找陽光」→ The sprout goes up, up, out of the soil, to find the sunlight.
- 「小芽一開始，吃的是種子裡的點心……一天一天，慢慢長大」→ At first, the little sprout eats the snack inside the seed. When its little leaves open, the leaves can use sunlight to make their own food. Day by day, it slowly grows bigger.（day by day 是孩子懂的固定說法）
- 「所以，喝了水，曬了太陽，小芽就會慢慢長大」→ So, with water and sunlight, the little sprout slowly grows bigger.（「曬太陽」直譯 sunbathe 不對，用 sunlight，跟前一句一致）
- 「這棵大橡樹，很久很久以前，也只是一顆小小的橡實喔」→ A long, long time ago, this big oak tree was just a tiny little acorn, too.
- 「現在，我們也來當一顆小種子，好不好？」→ Now, let's all be little seeds, too. Okay?（中段的問句，跟中文版一樣）
- 「先躺好，在被子裡，把身體輕輕地縮起來，縮成一顆小小的種子」→ First, lie down under your blanket. Gently curl up your body, into a tiny little seed.（curl up 跟後段「She curled up her tail」同一個說法，當單字）
- 「慢慢地吸一口氣，好像在喝水，小種子就變得胖胖的」→ Slowly breathe in, like drinking water, and the little seed gets big and round.（breathe in 同共用放鬆段和第 5 集）
- 「想像你的小腳，長出一條小根，慢慢地，往下，鑽進軟軟的泥土裡」→ Imagine your little feet growing a little root. Slowly, it goes down, into the soft soil.
- 「想像你的頭頂上，長出一棵小芽，慢慢地，往上，打開兩片小葉子」→ Imagine a little sprout growing on top of your head. Slowly, it goes up, and opens two little leaves.
- 「如果你想，可以把身體，慢慢地伸直。然後，軟軟地，躺好。」→ If you like, you can slowly stretch out your body. Then, lie still, all soft and cozy.（「軟軟地躺好」直譯 lie down softly 不自然；改成 lie still，加 soft and cozy 保留「軟軟」的感覺）
- 「也閉上眼睛，當一顆小小的種子，慢慢地呼吸」→ Lili and Mumu closed their eyes, too. They were tiny little seeds, breathing slowly.
- 「小種子不用急。在暖暖的泥土裡，一天一天，慢慢地長大。」→ Little seeds don't need to hurry. In the warm soil, day by day, they slowly grow.
- 「眼皮，慢慢地變得好睏」「棉棉慢慢地走回草叢裡的家……當作小被子」「草叢裡的蟲兒……」「風，慢慢地安靜了……」→ 照第 5 集同一句的譯法。
- 「那棵小芽，靜靜地站在濕濕的泥土裡」→ the little sprout stood quietly in the wet soil.
- 「小芽在泥土裡，慢慢地長。栗栗在樹洞裡，眼睛，慢慢地，閉起來了。」→ In the soil, the little sprout slowly grows. In the tree hole, Lili's eyes slowly, slowly close.（兩個 In… 開頭的句子對稱，同中文版；後段時態同前幾集：最後一句旁白用現在式）
- 「和泥土裡的小種子，一起睡覺」→ Go to sleep, with the little seed in the soil.（同第 5 集結尾的句型）
- 中文版的 `[音量]`（後段栗栗 -3、旁白 -7、最後兩句 -8、結尾 -6／-3）沒有抄，生成後重新量。中文版結尾兩句樣板（晚安森林、晚安栗栗）是替換錄音，英文版不能用，照前幾集英文版直接用模型念的。
- 中文版避開的多音字（種 zhòng／zhǒng、長 cháng）在英文沒有問題，用了 seed、grow。

**知識點**：照中文版的查核（College of Saint Benedict & Saint John's University〈Primer on Seed Germination〉、Science News Explores、Missouri Department of Conservation、Northern Woodlands、National Wildlife Federation），沒有新增事實。英文版一樣省略氧氣、二氧化碳和葉綠素；「a hard little coat」同中文版「硬硬的小外套」的簡化（橡實的殼其實是果皮）。節目說明 What we learn 的「松鼠秋天埋橡實、沒被挖回來的可能長成新橡樹」照中文版節目說明，Parent tip 的綠豆實驗照中文版的爸媽小提醒。

**生成紀錄（2026-11-10）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API，英文共用片段用快取。四個角色都用語音辨識切開。
- 逐句辨識核對：39 句都跟台詞對得上，沒有重複或漏念。旁白結尾「Go to sleep, with the little seed in the soil.」的 the 被聽成 a、「Good night, Why Forest.」被聽成 wide forest（why 和 forest 之間有清楚的停頓），請用耳朵聽。trim_tails：句尾都乾淨。
- 切點修正（四個角色都改成人工切點檔）：
  - 旁白（`build/segments/batch_003646865d039f56.cuts.txt`）：自動切點把第 1 句最後的 soft 尾音（約 0.1 秒）分到第 2 句開頭，改在句間的靜音下刀（第 1 句到 10.95、第 2 句從 11.75）。
  - 栗栗（`batch_4a4a226ce5f8fef7.cuts.txt`）：「Good night, Mumu……」開頭的「mmm」（29.05–29.40，峰 -21 dB）剪掉，從 29.90 開始。單獨辨識時 Mumu 聽成 moo moo，名字沒問題。
  - 棉棉（`batch_df4637f73e0e8b04.cuts.txt`）第 2 句（itself）、咕咕爺爺（`batch_1d904d3770cfc58c.cuts.txt`）第 10 句（round）的尾音被切掉一點（切點處 -40～-44 dB），句尾延長到完全安靜（17.10、114.25）。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：中段 -19.9～-22.9；後段栗栗「Good night, Mumu……」-19.1（前一句棉棉 -20.7），加 `[音量 -2dB]`。其他後段和結尾 -19.7～-22.4，沒有調；咕咕爺爺「Good night, Lili.」-27.2。
- mp3：-17.1 LUFS、峰值 -1.7 dBFS；故事約 8 分 36 秒，全長 18 分 39 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）
- 「acorn」（AY-corn）、「sprout」、「soil」：這集的生字，要念清楚
- 「seeds」「seed」：單複數；「Why do seeds grow?」跟標題一樣
- 「big and round」：出現兩次，聽有沒有自然
- 「goes up, up, out of the soil」：重複的 up 有沒有被吃掉
- 「Now, let's all be little seeds, too. Okay?」：Okay 有沒有像問句、不要太大聲
- 句首單音節：栗栗「I remember now!」「But an acorn…」「So, with water…」、咕咕爺爺「So, you found…」「That's right.」「First, …」「Then, …」、棉棉「What happens…」要聽有沒有被切掉
- 關鍵單字的句子：seed、grow、acorn、sprout、root、soil、sunlight、curl up
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
