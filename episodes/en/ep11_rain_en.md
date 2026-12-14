# Why Forest｜Episode 11: Why does rain make sounds?

- 中文版：`episodes/ep11_rain.md`（[CHT] 為什麼森林｜第 11 集：為什麼下雨會有聲音？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：雨滴從天上掉下來的時候，自己不太會發出聲音，要碰到東西才有聲音；碰到不一樣的東西，聲音就不一樣：打在葉子上，葉子一抖，聲音清清脆脆；落在泥土、草地上，聲音被軟軟的泥土吸走一些，悶悶的；掉進水裡，會帶進一個很小的空氣泡泡，泡泡抖動，發出小小的、亮亮的聲音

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

[背景 小雨]
@旁白 {storytelling, warm, slow} It was night. A gentle rain began to fall in the forest.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, sat under the big oak tree. The leaves of the big oak tree were like a big umbrella. They kept Lili and Mumu dry.
[停頓 2秒]
@棉棉 {slow, soft} Lili, listen. It's the sound of the rain.
[停頓 1秒]
@栗栗 {curious, listening} Yes. On the leaves up high, the sound is clear and crisp. On the ground by our feet, the sound is soft and dull.
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} And in the little puddle next to us, the sound is tiny and bright. They are all different.
[停頓 1秒]
@栗栗 {curious, thinking hard} The raindrops are all the same. So why do they make different sounds in different places?
[停頓 1秒]
@棉棉 {slow, soft} Grandpa Gugu is awake at night. Let's go and ask Grandpa Gugu.
[停頓 1秒]
@旁白 {storytelling, warm, slow} Lili and Mumu gently looked up, at the highest branch of the big oak tree.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why does rain make sounds?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> You are listening to the rain. That's a very good question.
[停頓 1秒]
@咕咕爺爺 {slow, clear} When a little raindrop falls from the sky, it is very, very quiet.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} It only makes a sound when it lands on something. When it lands on different things, it makes different sounds.
[停頓 2秒]
@棉棉 {slow, soft, curious} Then, where does the sound on the leaves come from?
[停頓 1秒]
@咕咕爺爺 {slow, clear} When a raindrop lands on a leaf, the leaf gently shakes. When the leaf shakes, it makes a clear, crisp sound.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} When raindrops fall on the ground and on the grass, the soft ground takes away some of the sound. So it sounds soft and dull.
[停頓 2秒]
@栗栗 {quiet, curious} Then, what about the little puddle?
[停頓 1秒]
@咕咕爺爺 {slow, like sharing a secret} When a raindrop falls into the water, it brings a tiny, tiny air bubble into the water, too.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} In the water, the little bubble gently shakes, and makes a tiny, bright sound. When it rains on lakes and rivers, a lot of the sound comes from these little bubbles, singing.
[停頓 2秒]
@栗栗 {quiet, amazed} Oh, so the rain sings together with the leaves, the ground, and the little bubbles.
[停頓 1秒]
@咕咕爺爺 {kind, warm} Now, let's all close our eyes and listen to the rain. Okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} First, lie down, and keep your body still. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Listen. The raindrops land on the leaves up high. Clear and crisp.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Now listen again. The raindrops land on the ground. Soft and dull.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} If they sound the same to you, that's okay. Just let the sound of the rain gently wrap around you. With the rain, slowly breathe in, and slowly breathe out.
[停頓 5秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. Quietly, they listened to the gentle rain.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} The big oak tree will keep you dry. Just listen, and feel safe. I'm up in the tree, right here with you.
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} Lili and Mumu gave a tiny little yawn. <yawn> Their eyes slowly got very sleepy.
[停頓 2秒]
@棉棉 {very sleepy, soft} Good night, Lili……
[停頓 2秒]
@栗栗 {very sleepy, soft} Good night, Mumu……
[停頓 2秒]
[音量 -3dB]
@旁白 {slower, softer} Mumu held a big leaf over her head. She slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She curled up her tail, like a little blanket.
[停頓 3秒]
@旁白 {slower, softer} Outside the tree hole, the rain got lighter and lighter, softer and softer.
[停頓 3秒]
[背景 夜晚蟲鳴]
@旁白 {very slow, very soft} The rain stopped. The last few little water drops gently fell from the leaves.
[停頓 3秒]
@旁白 {very slow, very soft} In the grass, the little bugs began to softly sing their little songs again.
[停頓 3秒]
@旁白 {very slow, almost whispering} The wind slowly became quiet. The leaves slowly became quiet, too.
[停頓 4秒]
@旁白 {very slow, almost whispering} In the tree hole, Lili's eyes slowly, slowly close.
[停頓 4秒]
[音量 0dB]
@咕咕爺爺 {whispering, very tender} Good night, Lili.
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
[音量 -3dB]
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Let's all go to sleep, with the little water drops on the leaves.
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

**節目說明（Show notes）草稿**（⏱ 的長度照 2026-11-23 生成結果）
```
標題：[EN] Why Forest｜Episode 11: Why does rain make sounds?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

On a rainy night, Lili and Mumu sit under the big oak tree and listen. The rain on the leaves, on the ground, and in the little puddle all sound different. But the raindrops are all the same, so why? Grandpa Gugu says a raindrop falling from the sky is very quiet, and the sound in the puddle comes from… And then everyone closes their eyes and quietly listens to the rain…

🌧️ What we learn
A raindrop falling through the air makes almost no sound. It makes a sound when it lands on something. On a leaf, the leaf gently shakes, and the sound is clear and crisp. On soft ground and grass, the soft, loose ground takes in some of the sound, so it sounds soft and dull. When a raindrop falls into water, it often brings a tiny air bubble down with it. The bubble shakes in the water and makes a tiny, bright sound. (Scientists who record rain under the water found that the sound of light rain mostly comes from these bubbles. Not every raindrop brings a bubble, and part of the sound on the water also comes from the drops hitting it.)

👨‍👩‍👧 Parent tip
On a rainy night, lie down together, close your eyes, and listen to the rain. Guess where it is landing: on the window, the roof, the leaves, or an awning. You don't need to guess right. Just breathe slowly with the sound of the rain. In the daytime, you can play with water drops, too: drip water from a spoon onto a plate, a towel, and a bowl of water, and listen to how the sounds are different.

⏱ The story is about 8 minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 and a half minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 11 集：為什麼下雨會有聲音？

Next episode: Why do cats purr?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: why does rain sound different on leaves, on the ground, and in a puddle?
Summary: On a rainy night, Lili the little squirrel and Mumu the little bunny sit under the big oak tree and notice that the rain sounds different on the leaves, on the ground, and in a little puddle. Grandpa Gugu tells them a little secret about the sound of rain, then asks everyone to close their eyes and breathe slowly with the rain. An 8-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, rain, sounds, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| rain | 雨 | Now, let's all close our eyes and listen to the rain. |
| raindrop | 雨滴 | The raindrops are all the same. |
| sound | 聲音 | Why does rain make sounds? |
| umbrella | 雨傘 | The leaves of the big oak tree were like a big umbrella. |
| puddle | 水窪 | Then, what about the little puddle? |
| bubble | 泡泡 | It brings a tiny, tiny air bubble into the water, too. |
| listen | 聽 | Lili, listen. |
| quiet | 安靜的 | It is very, very quiet. |

**在地化紀錄**
- **三種聲音的形容詞（整集固定）**：「清清脆脆」→ clear and crisp（葉子）、「悶悶的、軟軟的」→ soft and dull（地上）、「小小的、亮亮的」→ tiny and bright（水窪）。中文疊字英文沒有對應，用兩個形容詞配對，整集每次都用同一組，好記。跟中文版一樣不用擬聲字（drip、pitter-patter、plink 這類），理由同中文版製作備註（語音辨識不一定認得、TTS 可能念成怪腔）。crisp、dull 比國小課本難一點，**請使用者確認**；另一個選項是葉子只說 clear、地上說 soft and quiet（但 quiet 跟咕咕爺爺「雨滴自己是安安靜靜的」撞字，意思會混在一起）。
- 「晚上，森林裡下起了小小的雨」→ It was night. A gentle rain began to fall in the forest.（開頭句型同第 8、9 集 It was night.；「小小的雨」直譯 little rain 不自然，用 gentle rain，後面「聽著小雨」也用 gentle rain）
- 「躲在大橡樹下面。大橡樹的葉子，像一把大大的傘，幫他們擋住了雨」→ sat under the big oak tree. The leaves of the big oak tree were like a big umbrella. They kept Lili and Mumu dry.（「躲」用 hid 會像在躲壞人，改成 sat；「擋住了雨」用 kept…dry，不用 keep the rain off 這種片語；後面咕咕爺爺「大橡樹會幫你們擋著雨」也用 keep you dry 呼應）
- 「栗栗，你聽，下雨的聲音」→ Lili, listen. It's the sound of the rain.
- **「嗯。上面的葉子…」→ Yes. On the leaves up high…**（「嗯」英文可以寫 Mm，但單一個鼻音很容易被切句當雜訊吃掉，也可能被聽成別的字，改成 Yes.；請使用者確認）
- 「腳旁邊的泥土」→ On the ground by our feet（「泥土」用 dirt／soil 對孩子比較生，用 ground；咕咕爺爺說明時是 the ground and the grass，跟中文「泥土上、草地上」一致）
- 「都不一樣耶」→ They are all different.（「耶」是驚喜語氣，不是問句，句尾不上揚）
- 「雨滴明明都一樣，為什麼掉在不同的地方，聲音就不一樣呢？」→ The raindrops are all the same. So why do they make different sounds in different places?（「明明」用 So 帶出轉折，分成兩句）
- 「咕咕爺爺晚上都醒著，我們去問咕咕爺爺好了」→ Grandpa Gugu is awake at night. Let's go and ask Grandpa Gugu.（同第 9 集一字不差）
- 「輕輕地，抬起頭，看向大橡樹最高的樹枝」→ gently looked up, at the highest branch of the big oak tree.（同第 10 集；branch 的 -ch 在第 10 集被切到下一句，這集這句也在句尾，試聽要注意）
- 「為什麼下雨會有聲音呀？」→ why does rain make sounds?（跟標題、Reel 旁白一字不差）
- 「你們在聽雨呀。這個問題，真好」→ You are listening to the rain. That's a very good question.（「呀」是溫和的語氣，不是問句，用直述句）
- 「自己是安安靜靜的」→ it is very, very quiet.（疊字用 very, very 表達）
- 「要等到雨滴，碰到了東西，才會有聲音」→ It only makes a sound when it lands on something.（「碰到」用 hits 比較準，但睡前聽起來太用力，用 lands on；整集雨滴落到東西上都用 land／fall）
- 「那，葉子上的聲音，是怎麼來的？」→ Then, where does the sound on the leaves come from?
- 「葉子就輕輕地抖一下」→ the leaf gently shakes（「抖」用 shake，不用 vibrate；後面泡泡「抖動」也用 shakes，同一個字）
- 「泥土軟軟的，把聲音吸走了一些」→ the soft ground takes away some of the sound（「吸走」用 absorb 太難、soak up 是片語動詞，用 takes away）
- 「會把一個很小很小的空氣泡泡，一起帶進水裡」→ it brings a tiny, tiny air bubble into the water, too.
- **「湖上、河上，下雨的沙沙聲，有好多，都是這些小泡泡在唱歌喔」→ When it rains on lakes and rivers, a lot of the sound comes from these little bubbles, singing.**（「沙沙聲」是擬聲詞，英文不放；「有好多」照中文版的查核用 a lot of，不說 all）
- 「原來，雨是跟葉子、泥土，還有小泡泡，一起唱歌」→ Oh, so the rain sings together with the leaves, the ground, and the little bubbles.（「原來」用 Oh, so…，同第 10 集）
- 「現在，我們一起，閉上眼睛聽雨，好不好？」→ Now, let's all close our eyes and listen to the rain. Okay?（Okay? 同第 6–10 集）
- 「先躺好，身體不要動。眼睛，慢慢地閉起來」→ 同第 8–10 集一字不差。
- 「聽聽看…清清脆脆的」「再聽聽看…悶悶的，軟軟的」→ Listen. …Clear and crisp. ／ Now listen again. …Soft and dull.（「悶悶的，軟軟的」中文順序是悶在前，英文照前面固定的 soft and dull，不顛倒，孩子比較好記）
- **「分不出來，也沒有關係」→ If they sound the same to you, that's okay.**（直譯 If you can't tell them apart 的 tell apart 是片語，孩子不懂，改成「聽起來一樣也沒關係」）
- 「就讓雨的聲音，輕輕地包住你」→ Just let the sound of the rain gently wrap around you.
- 「跟著雨，慢慢地吸氣，慢慢地吐氣」→ With the rain, slowly breathe in, and slowly breathe out.（breathe in／out 同共用放鬆段）
- 「栗栗和棉棉，也閉上眼睛，靜靜地，聽著小雨」→ Lili and Mumu closed their eyes, too. Quietly, they listened to the gentle rain.（前半同第 10 集）
- **「你們安心地聽，爺爺在樹上，陪著你們」→ Just listen, and feel safe. I'm up in the tree, right here with you.**（咕咕爺爺自稱「爺爺」英文不自然，改用 I；「安心」不用 don't worry（帶出「擔心」的意思），用 feel safe；「陪著」用 right here with you，不用 keep you company 這種慣用語）
- **「棉棉頂著一片大大的葉子，慢慢地走回草叢裡的家」→ Mumu held a big leaf over her head. She slowly walked home, to her little home in the grass.**（「頂著」英文沒有單一的字，用 held…over her head，畫面是拿葉子當傘；後半同第 10 集）
- 「栗栗爬回橡樹的樹洞裡，把尾巴捲起來，當作小被子」→ 同第 1–10 集的固定句。
- 「樹洞外面，小雨，越下越小，越下越輕」→ Outside the tree hole, the rain got lighter and lighter, softer and softer.（「越下越小」雨量變小英文說 lighter；Outside the tree hole 同第 9、10 集）
- 「雨停了。葉子上，最後幾顆小水珠，輕輕地，滴下來」→ The rain stopped. The last few little water drops gently fell from the leaves.（「水珠」整集固定 water drops，跟雨滴 raindrops 分開）
- 「草叢裡的蟲兒，又開始輕輕地，唱起小小的歌」→ In the grass, the little bugs began to softly sing their little songs again.（同第 6–8 集的 little bugs…little songs）
- 「眼皮，慢慢地變得好睏」「風，慢慢地安靜了……」「栗栗在樹洞裡，眼睛，慢慢地，閉起來了」「互道晚安」→ 照第 6–10 集同一句的譯法。
- 「現在，換你閉上眼睛。和葉子上的小水珠，一起睡覺」→ Now, it's your turn to close your eyes. Let's all go to sleep, with the little water drops on the leaves.（前半同第 8–10 集；let's all go to sleep 同第 9、10 集）
- 中文版的 `[音量]`（栗栗「雨滴明明都一樣」-3、「小水窪的聲音呢」-2、「棉棉，晚安」-2、中段旁白 -3、咕咕爺爺 +2、後段旁白 -2、結尾 -3）沒有抄，生成後重新量。中文版結尾兩句樣板（晚安森林、晚安栗栗）是中文錄音，英文版不能用。
- **咕咕爺爺「Good night, Lili.」固定換成英文樣板**（英文 ep09 起每集固定，使用者 2026-11-16 定的）：腳本照寫台詞，這句前面先放 `[音量 0dB]`（後段旁白加了 -3dB，這行讓替換錄音照原音量，同 ep10）。生成後在咕咕爺爺批次的人工切點檔 `build/segments/<批次檔名>.cuts.txt` 照自動切句的位置寫第 1–13 句，第 14 句（最後一行）寫 `音效:晚安栗栗英`，再 `--offline` 重新輸出，不花額度（同 ep09、ep10 英文版，見 assets/SOURCES.md）。

**知識點**：照中文版的查核（Nystuen 等人〈The Anatomy of Underwater Rain Noise〉、Naval Postgraduate School〈Characteristics of sound radiation from large raindrops〉、Prosperetti & Oguz 1993），沒有新增事實。英文版一樣說 a lot of the sound，不說全部都是泡泡；「葉子一抖就發出聲音」「軟軟的地把聲音吸走一些」同中文版是簡化的定性說法（中文版備註：多孔材料吸音只找到科普網站來源）。節目說明 What we learn 照中文版節目說明的知識點；Parent tip 照中文版的爸媽小提醒（「雨棚」翻 awning）。

**背景音**：照抄中文版（前段、中段 `小雨`，「The rain stopped.」那句前面換成 `夜晚蟲鳴`，雨慢慢停、蟲兒回來；助眠尾段 `夜晚蟲鳴慢 河水慢`）。

**生成紀錄（2026-11-23）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API（免費 key），英文共用片段用快取。旁白、咕咕爺爺用語音辨識切開，栗栗靠靜音切開；棉棉自動切不開（見下面），沒有重新生成、沒有用 `--fallback`，改寫人工切點檔。
- 逐句辨識核對：39 句都跟台詞對得上。只差一兩個字、請用耳朵聽的：旁白「Good night, Why Forest.」被聽成 wide forest（前幾集也是）、旁白「The rain stopped.」句首多聽到 but（切點前 87.2–87.4 有一小聲 -43 dB 的氣音，切點在它之後，應該是辨識雜訊）、栗栗「…on the leaves up high…」的 up 被聽成 of、咕咕爺爺 `<chuckle>` 沒被聽到、Gugu 被聽成 goo goo、Mumu 有時被聽成 moomoo、Lili 被聽成 lily。
- 切點修正（Claude 離線量的，沒有標「人耳確認」）：
  - 棉棉（`build/segments/batch_9778cb1322f71c3a.cuts.txt`）：模型把第 4 句「Then, where does the sound on the leaves come from?」念了兩次（第一次 26.95–30.25，中間 32.4–33.3 一聲笑聲被聽成 hehehe，34.15–36.75 重念一次、少了 Then），整批辨識時第 4 句連重念的部分一起切，差 9 個字，自動切句停下來。用第一次；第 5 句「Good night, Lili……」前面 38.10–38.85 有一聲台詞沒有的「mm hmm」，從 39.95 開始。
  - 栗栗（`batch_312629b3961dd81d.cuts.txt`）：第 1–5 句照自動切句的位置；第 6 句「Good night, Mumu……」開頭 33.85–34.40 有一聲「oh」（峰約 -12 dB），從 34.60 開始。
  - 咕咕爺爺（`batch_001deb608571cab9.cuts.txt`）：第 1–13 句照自動切句的位置，第 14 句「Good night, Lili.」整句換成 `音效:晚安栗栗英`（模型念的那句 0.92 秒，辨識是 good night lily，沒有試聽）。
  - 旁白：照自動切句，沒有切點檔。
- trim_tails：句尾都乾淨；栗栗「Good night, Mumu……」的 Mumu 被聽成 momo，分不清句尾，要用耳朵聽（句尾之後到批次結束都很安靜）。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：前段、中段 -18.8～-23.0（小實驗的咕咕爺爺 -18.9～-20.2，比說明知識的那幾句 -20.6～-23.0 大聲一點，沒調）。後段旁白原本 -18.6～-19.7、結尾 -18.7～-20.9，比中段旁白（-19.7～-19.9）大聲，加了 `[音量 -3dB]`：後段旁白「Mumu held a big leaf…」起（-21.6～-22.7），咕咕爺爺「Good night, Lili.」前面 `[音量 0dB]`（替換錄音 -25.5，同 ep09、ep10），結尾三句 `[音量 -3dB]`（-21.7～-23.9）。互道晚安棉棉 -21.0、栗栗 -20.1，沒調。
- mp3：-17.0 LUFS、真峰值 -1.5 dBFS；故事約 8 分 20 秒，全長 18 分 23 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）；「Grandpa Gugu, Grandpa Gugu, why does rain make sounds?」
- 這集的生字：raindrop(s)、puddle、bubble、umbrella、crisp、dull、lakes and rivers
- 三組形容詞要念得清楚、前後一致：clear and crisp、soft and dull、tiny and bright
- 「raindrop」「raindrops」單複數；「water drops」不要跟 raindrops 混在一起
- 問句：栗栗「So why do they make different sounds in different places?」「Then, what about the little puddle?」、棉棉「Then, where does the sound on the leaves come from?」、咕咕爺爺「Okay?」：要像問句、不要太大聲
- 「They are all different.」：驚喜但不是問句，句尾不要上揚
- 句首單音節：栗栗「Yes. On the leaves…」（中文版「嗯」的位置）、「Oh, so the rain…」、棉棉「Lili, listen.」「Then, where…」、咕咕爺爺 `<chuckle> You are listening…`、「It only makes…」「Listen.」「Now listen again.」「Just listen…」要聽有沒有被切掉
- 旁白「…at the highest branch of the big oak tree.」：第 10 集 branch 的 -ch 被切到下一句，這集 tree 在句尾，比較不會；一樣要聽
- 咕咕爺爺第 1 句的 `<chuckle>`：中文版第 7、8 集都要人工切點，這集一樣要聽
- 小實驗（閉眼聽雨）四句要越來越慢、越來越輕
- 關鍵單字的句子：rain、raindrop、sound、umbrella、puddle、bubble、listen、quiet
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
- 這次切點改過的句子：棉棉「Then, where does the sound on the leaves come from?」（模型念了兩次，用第一次，聽 Then 有沒有被切到、後面有沒有殘留笑聲）、棉棉「Good night, Lili……」、栗栗「Good night, Mumu……」（剪掉句首多的一聲，聽 Good 有沒有被切到）
- 旁白「The rain stopped.」句首（辨識多聽到 but）、栗栗「On the leaves up high」（up 被聽成 of）
