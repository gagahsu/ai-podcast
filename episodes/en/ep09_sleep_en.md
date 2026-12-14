# Why Forest｜Episode 9: Why do we need to sleep?

- 中文版：`episodes/ep09_sleep.md`（[CHT] 為什麼森林｜第 9 集：為什麼我們要睡覺？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：玩了一整天，身體用掉好多力氣，睡覺的時候身體休息、把力氣補回來；小朋友睡得深深的時候，身體會送出幫忙長大的東西；腦袋會把今天看到的、學到的事情整理好、收起來；森林裡的大家都要睡覺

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
@旁白 {storytelling, warm, slow} It was night. The moonlight came into the hole in the big oak tree. In the grass, the little bugs were softly singing.
[停頓 1秒]
@旁白 {storytelling, warm} Tonight, Mumu the little bunny came to sleep in the tree hole of her best friend, Lili the little squirrel. The two friends made a soft bed of leaves.
[停頓 2秒]
@棉棉 {slow, soft, sleepy} Lili, it's time to go to sleep.
[停頓 1秒]
@栗栗 {playful, a little reluctant} But I still want to play. I want to jump on the branches. I want to pick up acorns.
[停頓 1秒]
@栗栗 {curious, thinking hard} When we sleep, we can't do anything. Why do we need to sleep?
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} Hmm, I don't know. But every night, I feel so sleepy.
[停頓 1秒]
@棉棉 {slow, soft} Grandpa Gugu is awake at night. Let's go and ask Grandpa Gugu.
[停頓 1秒]
@旁白 {storytelling, warm, slow} Lili and Mumu put their heads out of the tree hole. They looked up, at the highest branch of the big oak tree.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why do we need to sleep?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> You still want to play, right? Okay, let me tell you, slowly.
[停頓 1秒]
@咕咕爺爺 {slow, clear} Today, you ran, you jumped, and you climbed trees. Your body used up lots and lots of energy.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} When you sleep, your body can have a good rest. Slowly, it gets that energy back.
[停頓 2秒]
@棉棉 {slow, soft, understanding} So, after a good sleep, we have energy to play again tomorrow.
[停頓 1秒]
@咕咕爺爺 {slow, clear} That's right. And there's more. When little ones sleep very deeply, the body sends out something special. It helps you grow.
[停頓 2秒]
@栗栗 {quiet, amazed} My body helps me grow, when I sleep?
[停頓 1秒]
@咕咕爺爺 {slow, very warm} Yes. So when you sleep well, your little hands and little feet can grow, day by day.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} Your brain is busy, too. It takes the things you saw and learned today. It sorts them out, and puts them away, one by one.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} It's like putting your toys into a box, one by one, before bed. Tomorrow, when you want them, you can find them.
[停頓 2秒]
@栗栗 {quiet, understanding} Oh, I see. When we sleep, we are still doing something. Our body and our brain are quietly busy.
[停頓 1秒]
@咕咕爺爺 {kind, warm} That's right. In the forest, little birds, little fish, and little bunnies all need to sleep. I need sleep, too. I just sleep in the daytime.
[停頓 2秒]
@咕咕爺爺 {kind, warm} Now, let's say good night to every part of your body. Okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} First, lie down, and keep your body still. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Let's say good night to your little feet. Your feet walked a lot today. Now, they rest, soft and easy.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, slow} Next, say good night to your little tummy. As you breathe, your tummy slowly goes up, and slowly goes down.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Say good night to your little hands, and your shoulders. They feel heavy and soft. They sink into your blanket.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Last, say good night to your little face, and your eyelids. Your eyelids softly close, all the way.
[停頓 5秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. Softly, they said good night to every part of their bodies.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} Sleep well. While you sleep, your body and your brain will get you ready for tomorrow.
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
@旁白 {slower, softer} Mumu curled up on the soft leaf bed. Lili lay down next to Mumu. She curled up her tail, like a little blanket.
[停頓 3秒]
@旁白 {slower, softer} Little feet, resting now. Little hands, resting now. All of today's fun is put away, one by one.
[停頓 3秒]
@旁白 {very slow, very soft} Outside the tree hole, the little bugs are still softly singing their little songs.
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
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Let your body have a good rest, and let's all go to sleep.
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

**節目說明（Show notes）草稿**（⏱ 的長度照 2026-11-16 生成結果）
```
標題：[EN] Why Forest｜Episode 9: Why do we need to sleep?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

Tonight, Mumu the little bunny is sleeping over in the tree hole of her friend Lili the little squirrel. But Lili still wants to play: "When we sleep, we can't do anything. Why do we need to sleep?" Grandpa Gugu says that when we sleep, our body and our brain are quietly busy… and then he helps everyone lie down and say good night to every part of the body, one by one…

💤 What we learn
When we sleep, the body rests and gets back the energy we used during the day. When children sleep deeply, the body sends out something that helps them grow (growth hormone; the body makes it in the daytime too, but much more during deep sleep). The brain is busy, too: it sorts out what we saw and learned today and stores it away (this is called memory consolidation). Young children are learning language, movement, and how to get along with others very quickly, so they need more sleep than grown-ups.

👨‍👩‍👧 Parent tip
After the lights are off, say "good night" to the body together: start with the toes, then the legs, the tummy, the hands, and the shoulders, all the way up to the face and eyelids. Each time you name a part, let it go soft. You can also talk about what you did today, then "put it away in a box" to take out again tomorrow.

⏱ The story is about 8 and a half minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 and a half minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 9 集：為什麼我們要睡覺？

Next episode: Why do leaves turn yellow in autumn?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: why do we need to sleep, when we still want to play?
Summary: Mumu the little bunny sleeps over in Lili the little squirrel's tree hole, but Lili still wants to play. Why do we need to sleep? Grandpa Gugu tells them that our body and brain are quietly busy while we sleep, then helps everyone lie down and say good night to every part of the body. An 8½-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, sleep, growing up, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| sleep | 睡覺 | Why do we need to sleep? |
| rest | 休息 | When you sleep, your body can have a good rest. |
| energy | 力氣 | Your body used up lots and lots of energy. |
| grow | 長大 | My body helps me grow, when I sleep? |
| brain | 腦袋 | Your brain is busy, too. |
| toy | 玩具 | It's like putting your toys into a box. |
| tummy | 肚子 | Next, say good night to your little tummy. |
| eyelid | 眼皮 | Your eyelids softly close, all the way. |

**在地化紀錄**
- 咕咕爺爺的自稱：中文版用第一人稱「爺爺」（爺爺慢慢說給你們聽、爺爺也要睡），英文版改用 I／me（同第 8 集）。
- 「晚上，月亮照進大橡樹的樹洞裡」→ It was night. The moonlight came into the hole in the big oak tree.（「照進」用 came into，比 shone 簡單；「月亮照進」改成 moonlight 比較合理）
- 「今天晚上，小兔子棉棉，要在小松鼠栗栗的樹洞裡過夜。兩個好朋友，鋪好了軟軟的葉子床」→ Tonight, Mumu the little bunny came to sleep in the tree hole of her best friend, Lili the little squirrel. The two friends made a soft bed of leaves.（「過夜」不用 sleep over／sleepover：片語動詞，換成 came to sleep in；「鋪」用 made）
- 「栗栗，該睡覺了喔」→ Lili, it's time to go to sleep.
- 「可是，我還想玩。我還想跳樹枝，還想撿橡實」→ But I still want to play. I want to jump on the branches. I want to pick up acorns.（三個 I want 重複，好記；acorn 第 1、6 集英文版也出現過）
- 「睡覺的時候，什麼都不能做。我們為什麼一定要睡覺呢？」→ When we sleep, we can't do anything. Why do we need to sleep?（後半句跟標題一字不差）
- 「嗯，我也不知道耶。可是，我每天晚上，都好想睡覺」→ Hmm, I don't know. But every night, I feel so sleepy.
- 「咕咕爺爺晚上都醒著，我們去問咕咕爺爺好了」→ Grandpa Gugu is awake at night. Let's go and ask Grandpa Gugu.（同第 5、6、8 集的 Let's go and ask Grandpa Gugu）
- 「從樹洞裡探出頭，看向大橡樹最高的樹枝」→ put their heads out of the tree hole. They looked up, at the highest branch of the big oak tree.（「探出頭」不用 peek out：比較難，換成直白的 put their heads out）
- 「還想玩，對不對？好，爺爺慢慢說給你們聽」→ You still want to play, right? Okay, let me tell you, slowly.
- 「你們今天跑呀，跳呀，爬樹呀，身體用掉了好多好多力氣」→ Today, you ran, you jumped, and you climbed trees. Your body used up lots and lots of energy.（「力氣」整集固定用 energy：比 strength 自然，也是孩子常聽到的字；use up 是片語動詞，但意思直白）
- 「把用掉的力氣，慢慢地補回來」→ Slowly, it gets that energy back.（「補回來」不用 recharge、restore，用 gets…back）
- 「所以，睡飽了，明天就又有力氣玩了」→ So, after a good sleep, we have energy to play again tomorrow.
- 「小朋友睡得深深的時候，身體會送出一種，幫忙長大的東西」→ When little ones sleep very deeply, the body sends out something special. It helps you grow.（跟中文版一樣不說出 hormone 這個字，只放在節目說明）
- 「睡覺的時候，身體在幫我長大？」→ My body helps me grow, when I sleep?（中段的小驚喜，跟中文版一樣是問句）
- 「所以睡得好，你的小手、小腳，才能一天一天，好好地長大」→ So when you sleep well, your little hands and little feet can grow, day by day.
- 「你的腦袋，也沒有閒著喔。它會把今天看到的、學到的事情，一件一件，整理好，收起來」→ Your brain is busy, too. It takes the things you saw and learned today. It sorts them out, and puts them away, one by one.（「沒有閒著」直譯 isn't idle 太難，改成 is busy, too；一句太長，分成三個短句；sort out 是片語動詞，但「整理」沒有更簡單的說法，後面接 puts them away 讓意思清楚）
- 「就像睡覺前，把玩具一個一個，收進盒子裡。明天想要的時候，就找得到」→ It's like putting your toys into a box, one by one, before bed. Tomorrow, when you want them, you can find them.
- **「原來，睡覺的時候，不是什麼都沒做。身體和腦袋，都在悄悄地忙」→ Oh, I see. When we sleep, we are still doing something. Our body and our brain are quietly busy.**（「不是什麼都沒做」直譯是雙重否定 we are not doing nothing，學英文的孩子容易聽反，改成肯定句 still doing something；呼應前段「we can't do anything」）
- 「森林裡的小鳥、小魚、小兔子，大家都要睡覺。爺爺也要睡，只是爺爺白天睡」→ In the forest, little birds, little fish, and little bunnies all need to sleep. I need sleep, too. I just sleep in the daytime.（呼應第 2、8 集）
- 「現在，我們來跟身體的每一個地方，說晚安，好不好？」→ Now, let's say good night to every part of your body. Okay?（Okay? 同第 6–8 集）
- 「先躺好，身體不要動。眼睛，慢慢地閉起來」→ First, lie down, and keep your body still. Now, slowly close your eyes.（同第 8 集一字不差）
- 「先跟你的小腳說晚安。小腳今天走了好多路，現在，軟軟地休息」→ Let's say good night to your little feet. Your feet walked a lot today. Now, they rest, soft and easy.（中文連兩句都用「先」，英文前一句已經是 First，這句改成 Let's say；「軟軟地」用 soft and easy）
- 「再跟你的小肚子說晚安。小肚子跟著呼吸，慢慢地鼓起來，又慢慢地扁下去」→ Next, say good night to your little tummy. As you breathe, your tummy slowly goes up, and slowly goes down.（「鼓起來／扁下去」用 goes up／goes down，比 puff up／go flat 簡單；tummy 比 belly、stomach 更像對小孩說話）
- 「跟你的小手、你的肩膀說晚安。它們變得重重的、軟軟的，沉進被子裡」→ Say good night to your little hands, and your shoulders. They feel heavy and soft. They sink into your blanket.
- 「最後，跟你的小臉，和眼皮說晚安。眼皮，輕輕地，蓋好了」→ Last, say good night to your little face, and your eyelids. Your eyelids softly close, all the way.（「蓋好了」用 close, all the way；eyelid 是這集的生字，連說兩次）
- 「栗栗和棉棉，也閉上眼睛，跟身體的每一個地方，輕輕地說晚安」→ Lili and Mumu closed their eyes, too. Softly, they said good night to every part of their bodies.
- 「好好睡吧。你們睡覺的時候，身體和腦袋，會幫你們把明天準備好」→ Sleep well. While you sleep, your body and your brain will get you ready for tomorrow.
- 「棉棉縮在軟軟的葉子床上。栗栗躺在棉棉旁邊，把尾巴捲起來，當作小被子」→ Mumu curled up on the soft leaf bed. Lili lay down next to Mumu. She curled up her tail, like a little blanket.（後半句同第 6–8 集；curled up 前後用了兩次，「縮」和「捲」英文都是 curl up，保留重複）
- 「小腳，休息了。小手，休息了。今天玩過的事情，也一件一件，收好了」→ Little feet, resting now. Little hands, resting now. All of today's fun is put away, one by one.（呼應小實驗和「收玩具」；「玩過的事情」用 today's fun）
- 「樹洞外面，蟲兒還在輕輕地，唱著小小的歌」→ Outside the tree hole, the little bugs are still softly singing their little songs.（同第 6–8 集，把 In the grass 換成 Outside the tree hole）
- 「風，慢慢地安靜了……」「栗栗在樹洞裡，眼睛，慢慢地，閉起來了」→ 照第 6、8 集同一句的譯法。
- 「現在，換你閉上眼睛。讓身體好好地休息，一起睡覺」→ Now, it's your turn to close your eyes. Let your body have a good rest, and let's all go to sleep.
- 中文版的 `[音量]`（咕咕爺爺中段 +2dB、結尾 -3dB）沒有抄，生成後重新量（見生成紀錄）。中文版結尾兩句樣板（晚安森林、晚安栗栗）是中文錄音，英文版不能用。咕咕爺爺「Good night, Lili.」念成 Lila（使用者試聽確認），換成英文樣板 `音效:晚安栗栗英`（英文 ep02 那次，見生成紀錄）。

**知識點**：照中文版的查核（NHLBI〈Why Is Sleep Important?〉、Frontiers for Young Minds 2020 睡眠與學習文章），沒有新增事實。英文版一樣不說「長大只在睡覺時發生」（something special… helps you grow；節目說明寫白天也會分泌，只是深睡時特別多）；「把玩具收進盒子」是比喻。節目說明 What we learn 照中文版節目說明的知識點（growth hormone、memory consolidation），Parent tip 照中文版的爸媽小提醒。

**生成紀錄（2026-11-16）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API，英文共用片段用快取。四個角色都靠語音辨識自動切開（栗栗靜音切開但第 1 句內容對不上，改用語音辨識）。
- 逐句辨識核對：40 句都跟台詞對得上，沒有重複或漏念。只差一兩個字、請用耳朵聽的：棉棉「Lili, it's time…」的 Lili 被聽成 really、咕咕爺爺「Good night, Lili.」被聽成 lila、栗栗「Good night, Mumu……」被聽成 momo、旁白「Good night, Why Forest.」被聽成 yforest（前幾集也是）、咕咕爺爺 `<chuckle>` 被聽成 hmph、Gugu 被聽成 goo goo。
- 切點修正（Claude 離線量的，沒有標「人耳確認」；旁白、咕咕爺爺照自動）：
  - 棉棉（`build/segments/batch_cf7ac7f3db0bb803.cuts.txt`）：第 3 句句尾後 21.4–22.1 秒的一聲「hmm」（峰約 -22 dB）剪掉，到 19.84（trim_tails 抓到）；第 5 句「Good night, Lili……」開頭 30.7–31.0 秒有一聲台詞沒有的「hmm」（約 -20 dB），從 32.60 開始。
  - 栗栗（`batch_b82e662d76bc8408.cuts.txt`）：第 6 句「Good night, Mumu……」前面 39.8–42.7 秒有兩段約 -42～-50 dB 的呼氣聲（自動切出來 4.8 秒，比台詞長很多），從 43.55 開始。
  - 咕咕爺爺（`batch_abcace92ad514d4e.cuts.txt`）：使用者試聽確認最後一句「Good night, Lili.」念成 Lila。第 1–15 句照自動切句的位置，最後一句整句換成 `音效:晚安栗栗英`（英文 ep02 咕咕爺爺那次，使用者選的；英文 ep09 起每集固定換，見 assets/SOURCES.md）。`--offline` 重新輸出，不花額度。
- trim_tails：除了棉棉第 3 句，沒有要剪的；旁白「Lili and Mumu closed their eyes…」「Good night, Why Forest.」、棉棉「Hmm, I don't know…」、栗栗「Good night, Mumu……」、咕咕爺爺「Good night, Lili.」分不清句尾，要用耳朵聽。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：中段 -18.6～-22.0；後段和結尾 -19.8～-23.2。加 `[音量]` 的一句：栗栗「Good night, Mumu……」-18.2 → -3dB（-21.0，跟前一句棉棉 -21.2 差不多）。後段旁白「Little feet, resting now…」-19.8 是後段最大聲，跟中段旁白差不多，沒調。
- mp3：-16.9 LUFS、真峰值 -1.3 dBFS；故事約 8 分 34 秒，全長 18 分 37 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）；「Grandpa Gugu, Grandpa Gugu, why do we need to sleep?」
- 「energy」「eyelids」「shoulders」「tummy」「acorns」：這集的生字
- 「sorts them out, and puts them away」：連音有沒有糊掉
- 「When we sleep, we can't do anything.」：can't 要念清楚，不要聽起來像 can
- 「Why do we need to sleep?」「My body helps me grow, when I sleep?」「You still want to play, right?」「Okay?」：要像問句、不要太大聲
- 句首單音節：棉棉「Hmm, I don't know.」「So, after a good sleep…」、栗栗「But I still want to play.」「Oh, I see.」、咕咕爺爺 `<chuckle> You still want…`、「That's right.」「Yes.」「Next, …」「Last, …」要聽有沒有被切掉
- 咕咕爺爺第 1 句的 `<chuckle>`：中文版第 7、8 集都要人工切點，這集一樣要聽
- 小實驗（身體說晚安）四句要越來越慢、越來越輕
- 關鍵單字的句子：sleep、rest、energy、grow、brain、toy、tummy、eyelid
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
