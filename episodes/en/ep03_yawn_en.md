# Why Forest｜Episode 3: Why do we yawn?

- 中文版：`episodes/ep03_yawn.md`（[CHT] 為什麼森林｜第 3 集：為什麼會打哈欠？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：想睡覺或剛睡醒的時候，我們常常會打哈欠；看到、聽到，甚至只是想到別人打哈欠，自己也會想打，而且越親近的人越容易「傳」過來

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
@旁白 {storytelling, warm, slow} In the forest, the sun went down. On the grass under the big oak tree, the little bugs began to sing softly.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, played all day long. Now, they lay together on the soft grass. They watched the sky slowly turn dark blue.
[停頓 2秒]
@棉棉 {slow, soft, yawning} Ahh…… I'm so sleepy. <yawn>
[停頓 1秒]
@旁白 {storytelling, warm, a little playful} Mumu opened her mouth, and gave a big, big yawn.
[停頓 1秒]
@栗栗 {curious, then yawning} Mumu, you yawned. <yawn> Oh! I yawned, too.
[停頓 1秒]
@栗栗 {curious, thinking hard} That's funny. When you yawned, my mouth opened all by itself.
[停頓 1秒]
@棉棉 {slow, soft, a little puzzled} Hmm…… I just saw you yawn. Now I want to yawn again.
[停頓 1秒]
@栗栗 {curious, thoughtful} Why do we yawn? And how did your yawn jump from you, to me?
[停頓 1秒]
@棉棉 {slow, soft} I don't know…… Grandpa Gugu is awake at night. Let's go and ask Grandpa Gugu.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why do we yawn?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> What a good question. First, let's all yawn together, okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} Lie down, and let your body feel soft. Slowly open your mouth. Now, open it a little bigger.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Take a long, deep breath in, <yawn> then slowly breathe out.
[停頓 4秒]
@旁白 {slow, soft} Lili and Mumu slowly yawned, too, just like Grandpa Gugu.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} If you want to yawn, you can yawn with us. If you can't, that's okay. Just opening your mouth feels nice, too.
[停頓 4秒]
@咕咕爺爺 {slow, clear} When we yawn, we open our mouths wide, and take in a big breath. Our cheeks and our chin stretch, too.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} We often yawn when we are sleepy. We yawn when we wake up in the morning, too. A yawn is like your body gently saying, "I need to rest," or, "It's time to get up."
[停頓 2秒]
@栗栗 {quiet, thinking} Then why did I want to yawn, when Mumu yawned?
[停頓 1秒]
@咕咕爺爺 {slow, like sharing a secret} A yawn can jump from one person to another. When we see someone yawn, or hear someone yawn, we want to yawn, too. Sometimes, just thinking about a yawn makes us yawn.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} And yawns from your family and good friends, the people close to you, jump to you most easily.
[停頓 2秒]
@栗栗 {quiet, delighted} So Mumu's yawn jumped to me, because we are good friends.
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> That's right. Sometimes, when a dog sees its owner yawn, it yawns, too.
[停頓 2秒]
@棉棉 {slow, soft, sleepy} You keep talking about yawns. Now I want to yawn again. <yawn>
[停頓 2秒]
@咕咕爺爺 {very tender} A yawn is your body gently telling you, "You played so much today. It's time to rest."
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} Lili and Mumu gave another little yawn. <yawn> Their eyelids slowly got heavy.
[停頓 2秒]
@棉棉 {very sleepy, soft} Good night, Lili……
[停頓 2秒]
[音量 -2dB]
@栗栗 {very sleepy, soft} Good night, Mumu……
[音量 0dB]
[停頓 2秒]
@旁白 {slower, softer} Mumu slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She curled up her tail, like a little blanket.
[停頓 3秒]
@旁白 {slower, softer} On the grass, the little bugs were still singing their little songs, softly.
[停頓 3秒]
@旁白 {very slow, very soft} In the sky, the stars shone quietly, one by one.
[停頓 3秒]
@旁白 {very slow, almost whispering} The wind slowly became quiet. The leaves slowly became quiet, too.
[停頓 4秒]
@旁白 {very slow, almost whispering} Lili gave a tiny, tiny yawn. Her eyes slowly, slowly close.
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} Good night, Lili.
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Give a little yawn, and let's go to sleep.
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

**節目說明（Show notes）草稿**（長度照 2026-11-01 生成的結果：故事 7 分 39 秒，全長 17 分 43 秒）
```
標題：[EN] Why Forest｜Episode 3: Why do we yawn?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

Lili the little squirrel and her friend Mumu are lying on the grass under the big oak tree. Mumu gives a big, big yawn, and then Lili yawns, too! Why do we yawn? And how can a yawn jump from one friend to another? Grandpa Gugu asks everyone to yawn together, very slowly…

🥱 What we learn
We often yawn when we are sleepy, or when we just wake up. When we see, hear, or even think about someone yawning, we often want to yawn, too. And yawns jump most easily between people who are close, like family and good friends.

👨‍👩‍👧 Parent tip
At bedtime, sit face to face with your child and give a slow, big yawn. Does it jump to them? Children under about 4 often don't "catch" yawns yet, so it's okay if nothing happens.

⏱ The story is about 8 minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 3 集：為什麼會打哈欠？

Next episode: Why are there stars in the sky?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: why do we yawn, and why do yawns jump from friend to friend?
Summary: Mumu the little bunny gives a big yawn, and her friend Lili the little squirrel yawns, too. Grandpa Gugu asks everyone to lie down and yawn together, very slowly, to find out how yawns work. An 8-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, yawn, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| yawn | 打哈欠 | Why do we yawn? |
| sleepy | 想睡的 | Ahh…… I'm so sleepy. |
| mouth | 嘴巴 | My mouth opened all by itself. |
| breath | 一口氣 | Take a long, deep breath in. |
| stretch | 伸展 | Our cheeks and our chin stretch, too. |
| wake up | 睡醒 | We yawn when we wake up in the morning, too. |
| owner | 主人 | When a dog sees its owner yawn, it yawns, too. |
| heavy | 重的 | Their eyelids slowly got heavy. |

**在地化紀錄**
- 「哈欠會跑到別人身上」→ a yawn can jump from one person to another。中文版刻意避開「傳染」；英文也不用 contagious、catch a yawn（同樣會聯想到生病，contagious 也太難），用 jump 跟中文的「跑」一樣具體。節目說明的 Parent tip 寫給家長看，用了加引號的 "catch"。
- 「打哈欠／哈欠」→ yawn（動詞、名詞同一個字，整集重複很多次，剛好是這集的主要單字）。中文的 `pronounce 哈欠 as hā qiàn` 提示拿掉。
- 「蟲兒開始輕輕地唱歌」→ the little bugs began to sing softly（crickets 比較難，用 bugs；節目說明的尾段照固定樣板寫 crickets）。
- 「現在，他們一起躺在軟軟的草地上，看天空慢慢變成深藍色」→ 拆成兩個短句：Now, they lay together on the soft grass. They watched the sky slowly turn dark blue.
- 「咦，我也打了一個」→ Oh! I yawned, too.
- 「好奇怪喔」→ That's funny.（strange 也可以，funny 對孩子比較口語）
- 「哈欠為什麼會從你那裡，跑到我這裡來？」→ how did your yawn jump from you, to me?（用 how 比 why 自然）
- 「我們先一起，來打一個哈欠，好不好？」→ First, let's all yawn together, okay?
- 「想打哈欠的話，就跟著打一個。打不出來也沒關係，嘴巴張一張，也很舒服」→ If you want to yawn, you can yawn with us. If you can't, that's okay. Just opening your mouth feels nice, too.
- 「臉頰和下巴，也一起伸一伸」→ Our cheeks and our chin stretch, too.
- 「越是親近的家人和好朋友，他們的哈欠，越容易跑到你身上」→ yawns from your family and good friends, the people close to you, jump to you most easily.（「越…越…」直譯 the closer…the easier… 對孩子太難）
- 「小狗看到主人打哈欠，有時候也會跟著打一個喔」→ Sometimes, when a dog sees its owner yawn, it yawns, too.
- 「今天玩得好累了，該休息囉」→ "You played so much today. It's time to rest."（played so hard 是慣用語，換成直白的 so much）
- 「眼皮，慢慢地變重了」→ Their eyelids slowly got heavy.（eyelids 第 2 集出現過）
- 「棉棉慢慢地走回草叢裡的家……當作小被子」、「風，慢慢地安靜了……」→ 照第 2 集同一句的譯法，兩集一致。
- 「天上的星星，一顆一顆，安安靜靜地亮著」→ In the sky, the stars shone quietly, one by one.
- 「打一個小小的哈欠，一起睡覺」→ Give a little yawn, and let's go to sleep.
- 後段時態：跟前兩集一樣，故事用過去式，最後一句旁白「Her eyes slowly, slowly close.」用現在式。
- 中文版的 `[音量]` 沒有抄（照中文配音量的），生成後重新量。結尾「Good night, Why Forest.」中文版是替換錄音＋`[音量 -3dB]`，英文版不能用中文錄音，照第 2 集英文版直接用模型念的。

**知識點**：照中文版的查核（Cleveland Clinic：想睡、剛睡醒時常打哈欠，看到、聽到、想到都會引發；Norscia & Palagi 2011：越親近越容易被傳；狗會被主人的哈欠傳到；Helt et al. 2010：約 4 歲以後才明顯會被傳），沒有新增事實。打哈欠的成因科學上沒有定論，英文版一樣只講「什麼時候會打」，「A yawn is like your body gently saying…」是比喻。

**生成紀錄（2026-11-01）**
- 旁白、栗栗、棉棉、咕咕爺爺共 4 次 API；英文共用片段用快取。栗栗、咕咕爺爺靠語音辨識切開；旁白、棉棉模型念錯，自動切句失敗，改寫人工切點（沒有重新生成）。
- 旁白（`build/segments/batch_7cd26bbf83d20188.cuts.txt`）：第 2 句（Lili the little squirrel and her best friend…）連念三遍，用第 2 遍。第 3 句模型念成「**Lili** opened her mouth」（單獨辨識確認；同一批其他的 Mumu 都辨識得出來），把第 1 遍第 2 句裡的「Mumu」（20.12–20.80 秒）接上「opened her mouth, and gave a big, big yawn.」（79.58 秒起），拼起來辨識是 moomoo opened her mouth…。**接縫要用耳朵聽**，不自然的話只能重新生成旁白（1 次 API）。
- 棉棉（`batch_4ef90578bd3236d4.cuts.txt`）：第 1 句「I'm so sleepy」念了兩遍，第二遍不用；第 2–5 句句首的吸氣／「hmm」「oh」聲切掉（第 2 句保留台詞本來就有的 Hmm）。
- 栗栗（`batch_bc491c8511bfacb0.cuts.txt`）：trim_tails 剪掉第 1 句句尾的吸氣（7.27 → 6.12 秒）；第 4、7 句句首的吸氣（辨識成 hmm、mmm）切掉。
- 逐句辨識核對：45 句都跟台詞對得上，沒有重複或漏念。栗栗「Mumu, you yawned. <yawn> Oh! I yawned, too.」辨識不到「Oh!」，列入試聽。trim_tails 不剪、請用耳朵聽的句子：旁白「Lili gave a tiny, tiny yawn…」、「Good night, Why Forest.」（Why Forest 聽成 yforest，前兩集也是這樣）。
- 使用者第一次試聽後修改（不花額度）：咕咕爺爺「And yawns from your family…」「A yawn is your body gently telling you…」句首的吸氣剪掉（`batch_9c81bb76f354548c.cuts.txt`，原本是自動切句，照抄位置後改這兩句的起點）；棉棉「…Now I want to yawn again. <yawn>」的哈欠念得不像，換成棉棉第 1 句的哈欠（切成 `assets/yawn_mumu_en.wav`，切點檔寫 `音效:哈欠棉棉英`，見 `assets/SOURCES.md`）。
- 吸氣1、吸氣2 自動剪切都「不剪」（句尾的聲音太大，可能是台詞）：英文共用片段每集都一樣，不是這集的問題。
- 音量（人聲軌每句有聲框平均）：中段 -16.0～-21.3，後段和結尾 -18.0～-21.9。後段最大聲的是栗栗「Good night, Mumu……」（-18.0，前一句棉棉 -21.9），加 `[音量 -2dB]`。中段栗栗「Then why did I want to yawn…」-16.0 是全集最大聲（在中段，沒調）。
- mp3：-16.9 LUFS、峰值 -1.7 dBFS；故事 7 分 39 秒，全長 17 分 43 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）
- `<yawn>` 有五處（棉棉前段、栗栗前段、咕咕爺爺中段、棉棉中段、旁白後段）。中文版第二次生成時五個都只念成一小口氣，換成舊版配音的哈欠（`assets/yawn_*.wav`，同一個角色的聲音）；英文版念得不好的話也可以這樣換，要先問使用者
- 「yawn／yawned」出現很多次，聽聽每次是否一致、有沒有念成 yon
- 關鍵單字的句子：sleepy、mouth、breath、stretch、wake up、owner、heavy
- 句首要特別聽（Ahh……、Oh!、Hmm……、Then……、So……）
- 咕咕爺爺「…deep breath in, <yawn> then slowly breathe out.」：哈欠夾在句中，聽聽有沒有接得不自然
