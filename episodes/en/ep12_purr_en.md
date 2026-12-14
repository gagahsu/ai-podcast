# Why Forest｜Episode 12: Why do cats purr?

- 中文版：`episodes/ep12_purr.md`（[CHT] 為什麼森林｜第 12 集：為什麼貓咪會呼嚕呼嚕？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：貓咪的呼嚕聲是從喉嚨裡發出來的；吸氣、吐氣的時候都會呼嚕，所以可以一直不停，而且嘴巴是閉著的；小貓咪出生沒幾天就會呼嚕，喝奶的時候也會呼嚕；貓咪覺得舒服、安心的時候，常常會呼嚕呼嚕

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
@旁白 {storytelling, warm, slow} It was night. The moon was shining on a little wooden house, at the edge of the forest. In the grass, the little bugs were softly singing.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, played at the edge of the forest all day. On the way home, they walked under the roof of the little wooden house.
[停頓 2秒]
@旁白 {storytelling, warm, a little playful} Under the roof, a little cat with stripes was sleeping. She was curled up into a round, fluffy ball.
[停頓 2秒]
@棉棉 {whispering, soft} Lili, listen. There's a sound inside the little cat. Purr, purr.
[停頓 1秒]
@栗栗 {whispering, curious} Yes, I hear it. A small, low sound. It keeps going, purr, purr.
[停頓 1秒]
@栗栗 {whispering, thinking hard} Is there a tiny motor hiding in the little cat's tummy? Why do cats purr?
[停頓 1秒]
@棉棉 {whispering, soft} Shh, don't wake her up. Let's go back and ask Grandpa Gugu.
[停頓 1秒]
@旁白 {storytelling, warm, slow} Softly, softly, Lili and Mumu walked back to the big oak tree. They looked up, at the highest branch.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why do cats purr?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> So you met the little cat under the roof. That's a very good question.
[停頓 1秒]
@咕咕爺爺 {slow, clear} A cat's purr comes from its throat. Inside the throat, there is a part that makes sounds.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} When a cat breathes in, that part gently shakes. When it breathes out, it gently shakes, too. So a cat can purr and purr, without stopping.
[停頓 2秒]
@棉棉 {slow, soft, curious} The little cat's mouth was closed tight. Can a cat purr with its mouth closed?
[停頓 1秒]
@咕咕爺爺 {slow, clear} Yes, it can. When a cat purrs, its mouth is closed.
[停頓 2秒]
@咕咕爺爺 {slow, like sharing a secret} When kittens are just a few days old, their eyes are not open yet. But they can already purr.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} When a kitten drinks milk, it purrs and purrs. It's like it is telling its mom, "I'm here. I'm okay."
[停頓 2秒]
@栗栗 {quiet, curious} Then, why was the little cat under the roof purring?
[停頓 1秒]
@咕咕爺爺 {slow, gentle} When cats feel cozy and safe, they often purr. The little cat must feel very cozy, sleeping there.
[停頓 2秒]
@栗栗 {quiet, delighted} So, a purr is the sound of a cozy cat.
[停頓 1秒]
@咕咕爺爺 {kind, warm} Now, let's all purr softly, like a cat. Okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} First, lie down, and keep your body still. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} Gently close your mouth. Through your nose, slowly breathe in.
[停頓 4秒]
@咕咕爺爺 {gentle, guiding, slow} When you breathe out, softly hum a long, low sound.
[停頓 6秒]
@咕咕爺爺 {gentle, guiding, very slow} Gently put your hand on your chest. When you hum, your chest shakes a tiny bit, and it tickles a little. Just like a kitten's purr.
[停頓 6秒]
@咕咕爺爺 {gentle, guiding, very slow} Hum one more time, even softer. Then, you can stop humming. Just breathe slowly.
[停頓 6秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. Like the little cat, they purred softly, and breathed slowly.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} Cozy and safe, just like the little cat under the roof. Now, sleep well.
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} Lili and Mumu gave a tiny little yawn. <yawn> Their eyes slowly got very sleepy.
[停頓 2秒]
@棉棉 {very sleepy, soft} Good night, Lili……
[停頓 2秒]
@栗栗 {very sleepy, soft} Good night, Mumu……
[停頓 2秒]
@旁白 {slower, softer} Mumu slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She wrapped her tail around her, and curled up into a round, fluffy ball, just like the little cat.
[停頓 3秒]
@旁白 {slower, softer} Far away, under the roof, the little cat is still softly purring. Purr, purr.
[停頓 3秒]
@旁白 {very slow, very soft} In the grass, the little bugs are softly singing their little songs, too.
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
@旁白 {very soft, very slow} Today, we found the answer to our why.
[停頓 3秒]
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Let's all go to sleep, with the little cat under the roof.
[停頓 3秒]
[背景 停]
[音量 -4dB]
@旁白 {very soft, very slow, drawn out} Good night, Why Forest.
[停頓 3秒]

## 七、助眠尾段（約 10 分鐘，只有環境音，沒有說話）

[背景 夜晚蟲鳴慢 河水慢]
[停頓 420秒]
[背景 停 180秒]
[停頓 180秒]

---

## 製作備註（程式不會讀）

**節目說明（Show notes）草稿**（⏱ 的長度照 2026-11-27 生成結果：最後一句台詞結束在 8:13，全長 18:17）
```
標題：[EN] Why Forest｜Episode 12: Why do cats purr?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

On the way home, Lili and Mumu find a little cat sleeping under the roof of a little wooden house. She is curled up into a round, fluffy ball, and there is a soft sound inside her: purr, purr. Is there a tiny motor hiding in her tummy? Grandpa Gugu says the purr really comes from… And then everyone purrs softly like a cat, and breathes slowly…

🐱 What we learn
A cat's purr comes from its throat (the vocal folds in the cat's voice box shake). Cats purr when they breathe in and when they breathe out, so the purr can keep going without stopping, and they purr with their mouths closed. A purr is a very low sound (about 25–150 shakes every second; a 2023 study found a small, special pad inside the cat's vocal folds that helps make such a low sound). Kittens start to purr when they are just a few days old, before their eyes are open, and they purr while drinking milk (some people think it is a signal between kittens and their mother; scientists are still studying it). Cats often purr when they feel cozy and safe. (Sometimes cats also purr when they are scared or not feeling well, maybe to calm themselves down. The story does not talk about this.)

👨‍👩‍👧 Parent tip
At bedtime, purr like a cat together: close your mouth, and as you breathe out through your nose, softly hum a long, low sound. Put your hand on your chest to feel it shake. Hum a little softer each time, until there is only slow breathing. If you have a cat at home, in the daytime you can gently put your hand on your cat and feel the purr.

⏱ The story is about 8 minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 12 集：為什麼貓咪會呼嚕呼嚕？

Next episode: Why do hugs make us feel safe?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: why do cats purr, and how do they do it?
Summary: On the way home, Lili the little squirrel and Mumu the little bunny find a little cat curled up asleep under a roof, with a soft purr, purr sound inside it. Grandpa Gugu tells them a little secret about the purr, then asks everyone to purr softly like a cat and breathe slowly. An 8-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, cats, purr, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| purr | （貓）呼嚕 | Why do cats purr? |
| throat | 喉嚨 | A cat's purr comes from its throat. |
| kitten | 小貓 | When a kitten drinks milk, it purrs and purrs. |
| hum | 哼（歌） | Hum one more time, even softer. |
| chest | 胸口 | Gently put your hand on your chest. |
| cozy | 舒服的、暖暖的 | When cats feel cozy and safe, they often purr. |
| roof | 屋頂、屋簷 | Under the roof, a little cat with stripes was sleeping. |
| motor | 馬達 | Is there a tiny motor hiding in the little cat's tummy? |

**在地化紀錄**
- **「呼嚕呼嚕」→ purr, purr**：中文的擬聲詞剛好就是英文的動詞 purr，台詞裡的「呼嚕呼嚕」當聲音時寫 Purr, purr.，當動作時寫 purr／purring。英文版這個字出現很多次，正好是這集的主題字。
- **「小花貓」→ a little cat with stripes（第一次），之後都是 the little cat**：「花貓」直譯 tabby cat，tabby 對孩子太難；calico 也難。第一次用 with stripes 帶出畫面（著色畫提示詞也是有條紋的貓），之後重複 the little cat，好記。
- **「牠」（小花貓）→ she**：中文版沒寫小花貓的性別，使用者 2026-11-27 選 she（比較親切）。只有指這隻小花貓的地方用 she/her；咕咕爺爺講一般的貓、小貓（a cat、a kitten）還是用 it/its。
- **「屋簷」→ roof**：eaves 太難；整集用 under the roof（中文版每次「屋簷下」都是 under the roof）。
- 「晚上，月亮照在森林旁邊，一間小小的木頭房子上」→ It was night. The moon was shining on a little wooden house, at the edge of the forest.（開頭句型同第 8、9、11 集 It was night.）
- 「在森林邊玩了一整天」→ played at the edge of the forest all day.（「森林邊」跟上一句同一個說法 at the edge of the forest）
- 「縮成一個圓圓的毛球」→ curled up into a round, fluffy ball（curl up 是片語動詞，但第 1–11 集都有 curled up her tail，孩子聽過；後段栗栗也縮成 a round, fluffy ball，前後呼應）
- 「真的耶。小小的，低低的，一直呼嚕，呼嚕」→ Yes, I hear it. A small, low sound. It keeps going, purr, purr.（「真的耶」用 Yes, I hear it.；「一直」用 keeps going）
- 「小花貓的肚子裡，是不是藏著一個小小的馬達？」→ Is there a tiny motor hiding in the little cat's tummy?（tummy 比 belly／stomach 更像跟孩子說話）
- **「噓，不要吵醒牠」→ Shh, don't wake her up.**（「Shh」是單一個氣音，可能被切句當雜訊吃掉或被語音辨識漏掉，中文版「噓」也有同樣的問題，列入試聽；使用者 2026-11-27 確認保留；wake up 是片語動詞，但非常常見）
- 「輕輕地，輕輕地，走回大橡樹下，抬起頭，看向最高的樹枝」→ Softly, softly, Lili and Mumu walked back to the big oak tree. They looked up, at the highest branch.（「輕輕地」走路用 softly，像躡手躡腳；branch 在句尾，第 10 集 branch 的 -ch 被切到下一句，試聽要注意）
- 「你們遇到屋簷下的小花貓了吧」→ So you met the little cat under the roof.（「了吧」是猜測語氣，用 So… 直述句，不用 didn't you? 這種附加問句）
- 「喉嚨裡面，有會發出聲音的地方」→ Inside the throat, there is a part that makes sounds.（同中文版不說聲帶、喉部；節目說明才寫 vocal folds、voice box）
- 「那裡輕輕地抖動」→ that part gently shakes（「抖動」同第 11 集用 shake，不用 vibrate）
- 「所以呼嚕聲，可以一直都不停」→ So a cat can purr and purr, without stopping.
- 「小花貓的嘴巴，閉得好好的，也可以呼嚕嗎？」→ The little cat's mouth was closed tight. Can a cat purr with its mouth closed?（分成兩句；問題從「小花貓」改成「貓」，答句也是講所有貓）
- 「可以喔。貓咪呼嚕的時候，嘴巴都是閉著的」→ Yes, it can. When a cat purrs, its mouth is closed.
- 「小貓咪才出生沒幾天，眼睛都還沒有張開，就會呼嚕了」→ When kittens are just a few days old, their eyes are not open yet. But they can already purr.（用 But…already 帶出驚喜，對應中文「才…就…」）
- 「好像在跟媽媽說：我在這裡，我很好」→ It's like it is telling its mom, "I'm here. I'm okay."（「好像」用 It's like，跟中文版一樣是比喻、不是定論）
- **「舒服、安心」→ cozy and safe（整集固定）**：comfortable 比較長、念起來容易糊；cozy 是睡前故事常見的字。safe 也跟下一集（Why do hugs make us feel safe?）呼應。「所以，呼嚕呼嚕，是貓咪覺得舒服的聲音」→ So, a purr is the sound of a cozy cat.
- 「小花貓呀，一定睡得很舒服」→ The little cat must feel very cozy, sleeping there.
- 「現在，我們也來學貓咪，輕輕地呼嚕，好不好？」→ Now, let's all purr softly, like a cat. Okay?（Okay? 同第 6–11 集）
- 「先躺好，身體不要動。眼睛，慢慢地閉起來」→ 同第 8–11 集一字不差。
- 「用鼻子，慢慢地吸一口氣」→ Through your nose, slowly breathe in.（breathe in／out 同共用放鬆段）
- 「吐氣的時候，喉嚨小小聲地，哼一個長長的、低低的聲音」→ When you breathe out, softly hum a long, low sound.（「喉嚨」不再說一次，句子比較短；同中文版，哼的聲音不寫進台詞）
- **「胸口會有一點點，麻麻的、抖抖的」→ your chest shakes a tiny bit, and it tickles a little.**（「麻麻的」直譯 tingly 對孩子比較難，用 tickles；分成兩句，最後 Just like a kitten's purr. 單獨一句）
- 「再哼一次，更小聲一點。然後，不用哼了，只要慢慢地呼吸」→ Hum one more time, even softer. Then, you can stop humming. Just breathe slowly.（跟中文版一樣，最後一定收到只剩呼吸）
- 「栗栗和棉棉，也閉上眼睛，像小花貓一樣，輕輕地呼嚕，慢慢地呼吸」→ Lili and Mumu closed their eyes, too. Like the little cat, they purred softly, and breathed slowly.（前半同第 10、11 集）
- 「舒舒服服的，安安心心的，就像屋簷下的小花貓一樣，好好地睡吧」→ Cozy and safe, just like the little cat under the roof. Now, sleep well.（疊字用固定的 cozy and safe；「好好地睡吧」用 sleep well）
- **「把尾巴捲起來，縮成一個圓圓的毛球，就像小花貓一樣」→ She wrapped her tail around her, and curled up into a round, fluffy ball, just like the little cat.**（第 1–11 集固定的 curled up her tail, like a little blanket 這集不用，照中文版改成跟前段小花貓一樣的毛球）
- 「遠遠的屋簷下，小花貓，還在輕輕地呼嚕，呼嚕」→ Far away, under the roof, the little cat is still softly purring. Purr, purr.（後段改用現在式，同第 1 集 the little bugs are still softly singing；描寫，不是問句或驚喜）
- 「草叢裡的蟲兒，也輕輕地，唱著小小的歌」→ In the grass, the little bugs are softly singing their little songs, too.（同第 1 集）
- 「眼皮，慢慢地變得好睏」「風，慢慢地安靜了……」「栗栗在樹洞裡，眼睛，慢慢地，閉起來了」「互道晚安」→ 照第 6–11 集同一句的譯法。
- 「現在，換你閉上眼睛。和屋簷下的小花貓，一起睡覺」→ Now, it's your turn to close your eyes. Let's all go to sleep, with the little cat under the roof.（同第 9–11 集的句型）
- 中文版的 `[音量]`（栗栗「棉棉，晚安」-2、後段旁白 -2、結尾 -3）沒有抄，生成後重新量（見生成紀錄）。中文版的替換錄音（晚安森林、晚安棉棉、晚安栗栗）是中文，英文版不能用。
- **咕咕爺爺「Good night, Lili.」固定換成英文樣板**（英文 ep09 起每集固定，使用者 2026-11-16 定的）：腳本照寫台詞，這句前面先放 `[音量 0dB]`（後段如果加了 `[音量]`，這行讓替換錄音照原音量）。生成後在咕咕爺爺批次的人工切點檔 `build/segments/<批次檔名>.cuts.txt` 照自動切句的位置寫第 1–14 句，第 15 句（最後一行）寫 `音效:晚安栗栗英`，再 `--offline` 重新輸出，不花額度。

**知識點**：照中文版的查核（維也納大學新聞稿、Herbst et al. 2023 *Current Biology*、CFA、PangoVet、Reed College 生物課專題頁），沒有新增事實。What we learn 照中文版節目說明的知識點：「聲帶」寫 vocal folds、「喉部」寫 voice box，「軟墊」寫 a small, special pad；「每秒振動 25–150 次」寫 about 25–150 shakes every second（不寫 hertz）。小貓和媽媽之間的訊號，同中文版用 some people think…scientists are still studying it。貓咪緊張、不舒服也會呼嚕這一點，同中文版只放在節目說明。

**背景音**：照抄中文版（整集 `夜晚蟲鳴`，結尾 `搖籃曲`，助眠尾段 `夜晚蟲鳴慢 河水慢`）。

**生成紀錄（2026-11-27）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API（免費 key），英文共用片段用快取。四個角色都自動切開（棉棉靠靜音，其他三個用語音辨識），沒有重新生成、沒有用 `--fallback`。
- 逐句辨識核對：39 句都跟台詞對得上，沒有重複或漏念。只差一兩個字、請用耳朵聽的：棉棉「Lili, listen.」的 Lili 被聽成 clearly／lately（耳語，批次音檔一開頭 0.00 就有聲音，句首可能被模型截掉一點）、棉棉「…ask Grandpa Gugu」的 Gugu 被聽成 cuckoo、「Good night, Why Forest.」被聽成 wild forest（前幾集也是）、`<chuckle>` 沒被聽到、Lili 被聽成 lily、Mumu 有時被聽成 moo moo／momo。
- 切點修正（Claude 離線量的，沒有標「人耳確認」）：
  - 咕咕爺爺（`build/segments/batch_71e9c77235adc965.cuts.txt`）：第 11 句「When you breathe out, softly hum a long, low sound.」念完（99.2）之後，模型自己哼了一個約 3 秒的長音（100.2–103.1，約 -17 dB，辨識成 hmm），句尾剪到 99.40。第 15 句「Good night, Lili.」整句換成 `音效:晚安栗栗英`（模型念的那句 1.0 秒，辨識是 good night lily，沒有試聽）。其他句子照自動切句的位置。
  - 栗栗（`batch_90a79dc07fd9586e.cuts.txt`）：第 6 句「Good night, Mumu……」開頭有一聲嘆氣（34.9–35.5）和一聲 mmm（36.15–36.35），從 37.30 開始。第 1–5 句照自動切句。
  - 旁白、棉棉：照自動切句，沒有切點檔。
- trim_tails：旁白句尾都乾淨；棉棉「Shh, don't wake her up…」（Gugu 聽成 cuckoo）、栗栗「Good night, Mumu」（聽成 momo）分不清句尾，要用耳朵聽；咕咕爺爺第 11 句就是上面那段哼聲。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：前段、中段 -17.4～-24.2；後段旁白 -20.3～-22.9，跟中段旁白（-20.5～-21.5）差不多，沒調。結尾「Good night, Why Forest.」原本 -16.9，比前兩句（-21）大 4 dB，前面加 `[音量 -4dB]`（改成 -20.9）。棉棉「Shh, don't wake her up.」-27.3、「The little cat's mouth…」-24.2（耳語、輕聲），沒調，試聽覺得太小聲再加。互道晚安棉棉 -22.3、栗栗 -21.3，咕咕爺爺替換錄音 -25.5（同 ep09–ep11）。
- mp3：-17.1 LUFS、真峰值 -1.2 dBFS；故事約 8 分 15 秒，全長 18 分 17 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）；「Grandpa Gugu, Grandpa Gugu, why do cats purr?」
- 這集的生字：purr／purrs／purred／purring、throat、kitten(s)、hum／humming、chest、tickles、cozy、motor、tummy、stripes、fluffy
- 「Purr, purr.」（棉棉、栗栗、後段旁白）：要念成柔和的字，不要念成誇張的擬聲或捲舌拉很長；語音辨識可能聽成 per／pur，只差一兩個字在容許範圍內
- 句首單音節：棉棉「Shh, don't wake her up.」（Shh 最容易被吃掉）、「Lili, listen.」、栗栗「Yes, I hear it.」「So, a purr…」「Then, why was…」、咕咕爺爺 `<chuckle> So you met…`「Yes, it can.」「Hum one more time…」要聽有沒有被切掉
- 前段棉棉、栗栗用 `whispering`：耳語的句首、句尾最容易被切掉
- 問句：栗栗「Is there a tiny motor…?」「Why do cats purr?」「Then, why was the little cat under the roof purring?」、棉棉「Can a cat purr with its mouth closed?」、咕咕爺爺「Okay?」：要像問句、不要太大聲
- 旁白「They looked up, at the highest branch.」：branch 在句尾（第 10 集 -ch 被切到下一句）
- 咕咕爺爺「…telling its mom, "I'm here. I'm okay."」：引號裡那句的語氣
- 咕咕爺爺第 1 句的 `<chuckle>`：中文版第 7、8 集都要人工切點，這集一樣要聽
- 小實驗（學貓咪呼嚕）五句要越來越慢、越來越輕，「hum」那幾句模型可能自己哼出聲，要聽
- 關鍵單字的句子：purr、throat、kitten、hum、chest、cozy、roof、motor
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
- 這次切點改過的句子：咕咕爺爺「When you breathe out, softly hum a long, low sound.」（剪掉句尾模型自己哼的 3 秒；想保留當示範的話，切點檔第 11 句結尾改回 103.21）、栗栗「Good night, Mumu……」（剪掉句首的嘆氣和 mmm，聽 Good 有沒有被切到）、咕咕爺爺「Good night, Lili.」（換成英文樣板）
- 棉棉「Lili, listen.」句首（辨識成 clearly）、「…ask Grandpa Gugu」（辨識成 cuckoo）、「Shh, don't wake her up.」音量偏小
