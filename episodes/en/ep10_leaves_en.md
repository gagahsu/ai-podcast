# Why Forest｜Episode 10: Why do leaves turn yellow in autumn?

- 中文版：`episodes/ep10_leaves.md`（[CHT] 為什麼森林｜第 10 集：為什麼葉子秋天會變黃？）
- 目標聽眾：3–6 歲、學英文的台灣孩子（也要讓英語母語的孩子聽得自然），睡前在床上聽
- 逐句翻譯：句數、順序、角色都跟中文版一樣（`tools/bilingual.py` 檢查）
- 本集知識點：葉子裡有綠色的東西，會用陽光幫大樹做食物；葉子裡本來就藏著黃色和橘色（跟紅蘿蔔的橘色一樣），夏天被綠色蓋住了；秋天白天變短、天氣變涼，綠色慢慢不見，黃色就露出來；大樹把葉子裡好的東西收回去，讓葉子落下來，冬天休息，春天再長新葉子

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

[背景 輕風 落葉]
@旁白 {storytelling, warm, slow} It was an autumn evening. A cool wind softly blew through the forest.
[停頓 1秒]
@旁白 {storytelling, warm} Lili the little squirrel and her best friend, Mumu the little bunny, picked up acorns under the big oak tree all day. Now, it was time to go home and sleep.
[停頓 2秒]
@旁白 {storytelling, warm, a little playful} Just then, a yellow leaf slowly floated down from the tree. Softly, it landed on Mumu's ear.
[停頓 2秒]
@棉棉 {slow, soft, surprised} Oh, it's a leaf. It's yellow, and so pretty.
[停頓 1秒]
@栗栗 {curious, thinking} Look, so many leaves on the tree are yellow now. But in summer, they were all green.
[停頓 1秒]
@栗栗 {curious, thinking hard} Why do leaves turn yellow in autumn?
[停頓 1秒]
@棉棉 {slow, soft} I want to know, too. Let's go and ask Grandpa Gugu.
[停頓 1秒]
@旁白 {storytelling, warm, slow} Lili and Mumu carried the yellow leaf to the big oak tree. They looked up, at the highest branch.
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet} Grandpa Gugu, Grandpa Gugu, why do leaves turn yellow in autumn?
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> What a pretty leaf. That's a very good question.
[停頓 1秒]
@咕咕爺爺 {slow, clear} Every leaf has lots of tiny green things inside. They use sunlight to make food for the tree.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} Here's a little secret. Yellow and orange are already hiding inside every leaf. It's the same orange you see in carrots.
[停頓 2秒]
@棉棉 {slow, soft, curious} They are already there? Then why can't we see them in summer?
[停頓 1秒]
@咕咕爺爺 {slow, clear} Because in summer, there is so much green. The green covers up the yellow.
[停頓 2秒]
@咕咕爺爺 {slow, gentle} In autumn, the days get shorter, and the air gets cooler. Then the big tree knows, it's time to get ready to rest.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} The tiny green things slowly go away. And the yellow, hiding inside, comes out, little by little.
[停頓 2秒]
@栗栗 {quiet, amazed} Oh, so the yellow was hiding in the leaf the whole time.
[停頓 1秒]
@咕咕爺爺 {kind, warm} That's right. The tree also takes the good things out of its leaves, and keeps them in its branches. Then, it lets the leaves gently fall.
[停頓 2秒]
@咕咕爺爺 {slow, very warm} In winter, the big tree has a good rest. Then in spring, new little leaves grow on its branches again.
[停頓 2秒]
@咕咕爺爺 {kind, warm} Now, let's pretend to be a tiny little leaf, too. Okay?
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} First, lie down, and keep your body still. Now, slowly close your eyes.
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} You are a yellow leaf on a branch. A cool wind blows, and you gently swing, back and forth.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Slowly breathe out. You leave the branch. In the wind, you slowly float down.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Float a little to the left. Float a little to the right. Slower and slower, lighter and lighter.
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} Last, you gently land on the soft grass. Just like now, you are lying under your soft blanket.
[停頓 5秒]
@旁白 {slow, soft} Lili and Mumu closed their eyes, too. They were each a tiny little leaf, slowly floating down.
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} The leaves that fall lie at the bottom of the big tree, like a little blanket. They stay with the tree, all through the winter.
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

@旁白 {slowing down, softer} Lili and Mumu gave a tiny little yawn. <yawn> Their eyes slowly got very sleepy.
[停頓 2秒]
@棉棉 {very sleepy, soft} Good night, Lili……
[停頓 2秒]
[音量 -3dB]
@栗栗 {very sleepy, soft} Good night, Mumu……
[停頓 2秒]
[背景 夜晚蟲鳴]
@旁白 {slower, softer} Mumu slowly walked home, to her little home in the grass. Lili climbed back into the hole in the oak tree. She put the yellow leaf next to her pillow. She curled up her tail, like a little blanket.
[停頓 3秒]
@旁白 {slower, softer} Outside the tree hole, the leaves gently fall to the ground, one by one.
[停頓 3秒]
@旁白 {very slow, very soft} The big tree is ready, too. Slowly, it begins to rest.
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
@旁白 {very soft, very slow} Now, it's your turn to close your eyes. Let's all go to sleep, with the little leaves, slowly floating down.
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

**節目說明（Show notes）草稿**（⏱ 的長度照 2026-11-19 生成結果）
```
標題：[EN] Why Forest｜Episode 10: Why do leaves turn yellow in autumn?

A bedtime science story for kids ages 3–6, in simple English. The story is about 8 minutes, followed by 10 minutes of calming nature sounds to help your child drift off to sleep.

On a cool autumn evening, a yellow leaf floats down and lands on Mumu's ear. In summer, all the leaves were green. So why do leaves turn yellow in autumn? Grandpa Gugu tells Lili and Mumu a little secret: the yellow has been… And then everyone becomes a tiny little leaf, slowly floating down in the wind…

🍂 What we learn
Leaves are full of tiny green things (chlorophyll) that use sunlight to make food for the tree. Yellow and orange colors (carotenoids, the same color that makes carrots orange) are already inside the leaf, but in summer there is so much green that it covers them up. In autumn, the days get shorter and the air gets cooler, so the leaf stops making food. The green slowly breaks down and goes away, and the yellow shows through. (Red and purple are different colors that the leaf makes in autumn; the story does not talk about them.) Before the leaves fall, the tree takes the good things out of them and stores them. It rests in winter and grows new leaves in spring.

👨‍👩‍👧 Parent tip
At bedtime, be a little leaf together: close your eyes and keep your body still. Imagine swinging gently in the wind, slowly breathe out, float a little to the left and a little to the right, and land softly in your blanket. In the daytime, you can also pick up leaves of different colors on a walk and compare them. Many trees in Taiwan's lowlands stay green all year, but you can look for Indian almond trees, sweetgum, bald cypress, or ginkgo.

⏱ The story is about 8 minutes, followed by 10 minutes of calming nature sounds (slowed-down crickets and a flowing stream), fading out over the last 3 minutes. About 18 and a half minutes in total.

Story co-created by humans and AI. Voices generated by AI (Gemini TTS).

Chinese version: [CHT] 為什麼森林｜第 10 集：為什麼葉子秋天會變黃？

Next episode: Why does rain make sounds?

📷 Instagram: @whyforest.tw

Subtitle: A bedtime science story in simple English: why do green leaves turn yellow in autumn?
Summary: A yellow leaf lands on Mumu's ear, and Lili the little squirrel wonders: the leaves were green in summer, so why do they turn yellow in autumn? Grandpa Gugu tells them a little secret hiding inside every leaf, then asks everyone to become a tiny leaf, slowly floating down in the wind. An 8-minute story for kids ages 3–6, followed by 10 minutes of calming nature sounds.
Tags: bedtime story, kids podcast, sleep story, English for kids, simple English, science for kids, autumn, leaves, why questions, preschool, Why Forest, 睡前故事, 兒童英文, 英文睡前故事, 親子共讀, 為什麼森林
```

**關鍵單字（Key words）**
| word | 中文 | example |
|---|---|---|
| leaf | 葉子 | Oh, it's a leaf. |
| yellow | 黃色的 | Why do leaves turn yellow in autumn? |
| green | 綠色的 | But in summer, they were all green. |
| autumn | 秋天 | It was an autumn evening. |
| sunlight | 陽光 | They use sunlight to make food for the tree. |
| carrot | 紅蘿蔔 | It's the same orange you see in carrots. |
| branch | 樹枝 | You are a yellow leaf on a branch. |
| float | 飄 | In the wind, you slowly float down. |

**在地化紀錄**
- 咕咕爺爺的自稱：這集中文版沒有用「爺爺」自稱，不用改。
- 季節整集用 autumn，不用 fall（同 Reel 旁白第 10 集的理由：fall 容易被聽成「掉下來」；這集還有 the leaves gently fall 這種動詞用法，更要分開）。
- 「秋天的傍晚，涼涼的風，輕輕地吹過樹林」→ It was an autumn evening. A cool wind softly blew through the forest.（開頭句型同第 8、9 集 It was night.；「樹林」用 forest，跟節目名一致）
- 「在大橡樹下面撿了一整天的橡實，現在，要準備回家睡覺了」→ picked up acorns under the big oak tree all day. Now, it was time to go home and sleep.（後半同第 8 集；acorn 第 1、6、9 集英文版都出現過）
- 「這時候，一片黃黃的葉子，從樹上慢慢地飄下來，輕輕地，落在棉棉的耳朵上」→ Just then, a yellow leaf slowly floated down from the tree. Softly, it landed on Mumu's ear.（一句分成兩個短句；「黃黃的」疊字英文沒有對應，用 yellow；「飄」整集固定用 float，是單字）
- **「咦，是一片葉子。黃黃的，好漂亮。」→ Oh, it's a leaf. It's yellow, and so pretty.**（「咦」是中文的驚訝語氣詞，英文用 Oh；試聽要注意句首 Oh 有沒有被切掉）
- 「你看，樹上好多葉子，都變黃了。夏天的時候，它們明明都是綠色的」→ Look, so many leaves on the tree are yellow now. But in summer, they were all green.（「明明」用 But 表達轉折）
- 「為什麼葉子到了秋天，會變成黃色呢？」→ Why do leaves turn yellow in autumn?（跟標題、Reel 旁白一字不差；turn yellow 的 turn 是「變成」，國小課本少見，但標題就是這樣，整集重複三次）
- 「我也想知道。我們去問咕咕爺爺好了」→ I want to know, too. Let's go and ask Grandpa Gugu.（同第 5、6、8、9 集）
- 「帶著那片黃葉子，走到大橡樹下，抬起頭，看向最高的樹枝」→ Lili and Mumu carried the yellow leaf to the big oak tree. They looked up, at the highest branch.（前面已經說在大橡樹下面撿橡實，「走到」用 carried…to 帶過，不另外說 walked）
- **「好漂亮的一片葉子。這個問題，真好。」→ What a pretty leaf. That's a very good question.**（What a… 是感嘆句不是問句，句尾不要上揚）
- 「每一片葉子裡面，都有好多綠綠的小東西。它們會用陽光，幫大樹做食物」→ Every leaf has lots of tiny green things inside. They use sunlight to make food for the tree.（跟中文版一樣不說 chlorophyll，只放在節目說明；「綠綠的小東西」整集固定 tiny green things）
- **「其實呀，葉子裡面，本來就藏著黃色和橘色。就跟紅蘿蔔的橘色，是一樣的。」→ Here's a little secret. Yellow and orange are already hiding inside every leaf. It's the same orange you see in carrots.**（「其實呀」直譯 Actually 對孩子比較抽象，改成 Here's a little secret.，呼應中文版節目說明「咕咕爺爺說了一個祕密」；這是改寫，請使用者確認。「藏著」用 hiding，跟栗栗後面那句 was hiding 呼應）
- 「本來就有？那夏天的時候，怎麼看不到呢？」→ They are already there? Then why can't we see them in summer?（中段問句，跟中文版一樣）
- 「因為夏天，綠色太多了，把黃色都蓋住了」→ Because in summer, there is so much green. The green covers up the yellow.（cover up 是片語動詞，但意思直白，跟後面「像小被子蓋著」的畫面一致）
- 「到了秋天，白天變短了，天氣也變涼了。大樹就知道，要準備休息了」→ In autumn, the days get shorter, and the air gets cooler. Then the big tree knows, it's time to get ready to rest.（「天氣變涼」用 the air gets cooler，比 weather 具體；擬人說法同中文版）
- 「綠綠的小東西，慢慢地不見了。藏在裡面的黃色，就一點一點，露出來了」→ The tiny green things slowly go away. And the yellow, hiding inside, comes out, little by little.（「不見了」用 go away，不用 disappear／fade；「露出來」用 comes out）
- 「原來，黃色一直躲在葉子裡面」→ Oh, so the yellow was hiding in the leaf the whole time.（「一直」用 the whole time，不用 all along 這種慣用語）
- 「大樹還會把葉子裡好的東西，收回樹枝裡存起來，再讓葉子，輕輕地落下來」→ The tree also takes the good things out of its leaves, and keeps them in its branches. Then, it lets the leaves gently fall.（「好的東西」保留 good things，不說 nutrients；「存起來」用 keeps；分成兩句）
- 「冬天，大樹好好地休息。等到春天，樹枝上，又會長出新的小葉子」→ In winter, the big tree has a good rest. Then in spring, new little leaves grow on its branches again.（have a good rest 同第 9 集）
- 「現在，我們也來當一片小小的葉子，好不好？」→ Now, let's pretend to be a tiny little leaf, too. Okay?（pretend、Okay? 同第 6–9 集）
- 「先躺好，身體不要動。眼睛，慢慢地閉起來」→ First, lie down, and keep your body still. Now, slowly close your eyes.（同第 8、9 集一字不差）
- 「你是樹枝上，一片黃黃的葉子。涼涼的風吹過來，你輕輕地，晃呀晃」→ You are a yellow leaf on a branch. A cool wind blows, and you gently swing, back and forth.（「晃呀晃」不用 sway（比較難），用孩子熟的 swing；back and forth 補出來回晃的畫面）
- 「慢慢地吐一口氣。你離開了樹枝，在風裡，慢慢地，飄下來」→ Slowly breathe out. You leave the branch. In the wind, you slowly float down.（breathe out 同共用放鬆段；「離開」不用 let go of，用 leave）
- 「往左邊飄一點，往右邊飄一點，越來越慢，越來越輕」→ Float a little to the left. Float a little to the right. Slower and slower, lighter and lighter.（「越來越輕」這裡是重量變輕的意思，用 lighter；Float 重複兩次，好記）
- 「最後，你輕輕地，落在軟軟的草地上。就像現在，你躺在軟軟的被子裡」→ Last, you gently land on the soft grass. Just like now, you are lying under your soft blanket.（「被子裡」英文說 under your blanket 比較自然；Last, 同第 8、9 集）
- 「栗栗和棉棉，也閉上眼睛，當一片小小的葉子，慢慢地，飄下來」→ Lili and Mumu closed their eyes, too. They were each a tiny little leaf, slowly floating down.（同第 7、8 集 They were each… 的句型）
- **「落下來的葉子，會蓋在大樹的腳邊，像一條小被子，陪大樹一起過冬天。」→ The leaves that fall lie at the bottom of the big tree, like a little blanket. They stay with the tree, all through the winter.**（「腳邊」直譯 at the tree's feet 在英文不自然，改成 at the bottom of the big tree；「陪」不用 keep…company（慣用語，同第 8 集的考量），用 stay with；「過冬天」用 all through the winter。請使用者確認 at the bottom of 的畫面夠不夠清楚，另一個選項是 on the ground around the big tree）
- 「眼皮，慢慢地變得好睏」「風，慢慢地安靜了……」「栗栗在樹洞裡，眼睛，慢慢地，閉起來了」「互道晚安」→ 照第 6–9 集同一句的譯法。
- 「棉棉慢慢地走回草叢裡的家。栗栗爬回橡樹的樹洞裡，把那片黃葉子放在枕頭旁邊，把尾巴捲起來，當作小被子」→ 前後照第 1–8 集的固定句，中間加 She put the yellow leaf next to her pillow.（一句太長，分成短句）
- 「樹洞外面，葉子一片一片，輕輕地，落在地上」→ Outside the tree hole, the leaves gently fall to the ground, one by one.（Outside the tree hole 同第 9 集；one by one 同第 9 集）
- 「大樹也準備好了，要慢慢地，休息了」→ The big tree is ready, too. Slowly, it begins to rest.
- 「現在，換你閉上眼睛。和慢慢飄下來的小葉子，一起睡覺」→ Now, it's your turn to close your eyes. Let's all go to sleep, with the little leaves, slowly floating down.（前半同第 8、9 集；let's all go to sleep 同第 9 集）
- 中文版的 `[音量]`（棉棉晚安 -4dB、栗栗晚安 -2dB、結尾 -3dB）沒有抄，生成後重新量（英文版另外加的見生成紀錄）。中文版結尾兩句樣板（晚安森林、晚安栗栗）是中文錄音，英文版不能用。
- **咕咕爺爺「Good night, Lili.」固定換成英文樣板**（英文 ep09 起每集固定，使用者 2026-11-16 定的）：腳本照寫台詞，這句前面放 `[音量 0dB]`（後段旁白加了 -3dB）；生成後在咕咕爺爺批次的人工切點檔 `build/segments/<批次檔名>.cuts.txt` 照自動切句的位置寫第 1–15 句，第 16 句（最後一行）寫 `音效:晚安栗栗英`，再 `--offline` 重新輸出，不花額度（同 ep09 英文版，見 assets/SOURCES.md）。

**知識點**：照中文版的查核（USDA Forest Service〈Why Leaves Change Color〉、USDA、Britannica〈Why Do Leaves Fall in Autumn?〉、Wikipedia〈Deciduous〉），沒有新增事實。英文版一樣只講黃色和橘色，不說紅色、紫色本來就有；「收回樹枝裡存起來」同中文版是簡化的說法（樹枝、樹幹、根都有）；「像一條小被子」是故事的比喻，不說落葉會保護樹根不凍傷。節目說明 What we learn 照中文版節目說明的知識點（chlorophyll、carotenoids）；Parent tip 照中文版的爸媽小提醒，樹名用英文常用名：欖仁樹 Indian almond tree（Terminalia catappa）、楓香 sweetgum（Liquidambar formosana，Formosan sweetgum）、落羽松 bald cypress、銀杏 ginkgo。

**背景音**：照抄中文版（前段、中段 `輕風 落葉`，互道晚安後換 `夜晚蟲鳴`）。`輕風`、`落葉` 中文版生成時用的是 Freesound 試聽版轉的 wav（見中文版生成紀錄），英文版沿用同一份素材。

**生成紀錄（2026-11-19）**
- 旁白、栗栗、棉棉、咕咕爺爺 4 次 API（免費 key），英文共用片段用快取。棉棉靠靜音切開，旁白、栗栗、咕咕爺爺用語音辨識切開。
- 逐句辨識核對：39 句都跟台詞對得上，沒有重複或漏念。只差一兩個字、請用耳朵聽的：旁白「…at the highest branch.」的 branch 被聽成 brand（-ch 被切到下一句，已修）、旁白「Good night, Why Forest.」被聽成 wise forest（前幾集也是）、棉棉「They are already there?」的 They are 被聽成 there、咕咕爺爺 `<chuckle>` 被聽成 ha、Gugu 被聽成 goo goo、Mumu 有時被聽成 moomoo、Lili 被聽成 lily。
- 切點修正（Claude 離線量的，沒有標「人耳確認」；四個角色都改成人工切點檔，其他句子照自動切句的位置）：
  - 旁白（`build/segments/batch_2938d3dafbdabb74.cuts.txt`）：第 4 句 branch 的 -ch（40.2–40.3）被分到第 5 句開頭（同 ep05–ep08 的 quietly），第 4 句延長到 40.40，第 5 句從 41.80 開始（跳過 40.9–41.3 的吸氣聲）；第 7 句「Mumu slowly walked home…」開頭 61.85–62.05 有一聲（約 -26 dB，被聽成 be），從 63.35 開始；第 13 句句尾 down 被切掉、分到第 14 句開頭，第 13 句延長到 126.50，第 14 句「Good night, Why Forest.」從 127.55 開始（跳過吸氣聲）。
  - 棉棉（`batch_3b3c81469bb48efb.cuts.txt`）：第 4 句「Good night, Lili……」開頭 20.5–21.0 有一聲台詞沒有的「hmm」（約 -19 dB），從 21.70 開始。
  - 栗栗（`batch_bc47e2cb45f7ab52.cuts.txt`）：第 5 句「Good night, Mumu……」開頭 24.8–25.5 有一聲「hmm」（峰 -13 dB）和前面的呼氣（自動切出來 5.2 秒），從 26.30 開始；句尾後 28.7 的一聲剪掉，到 27.60（trim_tails 也抓到）。
  - 咕咕爺爺（`batch_66ac7e7efccd91fe.cuts.txt`）：第 1–15 句照自動切句的位置，最後一句「Good night, Lili.」整句換成 `音效:晚安栗栗英`（英文 ep09 起每集固定換；這次模型念的那句只有 0.9 秒，辨識是 good night lily，沒有試聽）。
- trim_tails：除了栗栗第 5 句，沒有要剪的；旁白第 4 句（branch 被聽成 brand）分不清句尾，已照上面改切點。
- 吸氣1、吸氣2 自動剪切都「不剪」（英文共用片段每集一樣）。
- 音量（人聲軌每句有聲框平均）：中段 -17.8～-24.6（小實驗的咕咕爺爺 -22～-24.6）。後段旁白原本 -17.9～-19.4、結尾 -18.5～-19.9，比中段旁白（-19.7～-21.0）大聲，加了 `[音量 -3dB]`：栗栗「Good night, Mumu……」起到後段旁白結束（栗栗 -18.1 → -21.1，跟棉棉 -20.5 差不多；後段旁白 -20.8～-22.3），咕咕爺爺「Good night, Lili.」前面 `[音量 0dB]`（替換錄音 -25.5，同 ep09），結尾三句 `[音量 -3dB]`（-21.4～-22.7）。前段棉棉「I want to know, too…」-15.9 是整集最大聲（在前段，沒調），列入試聽。
- mp3：-17.1 LUFS、真峰值 -1.2 dBFS；故事約 8 分 20 秒，全長 18 分 23 秒。

**試聽時要特別注意的字**
- 名字：Lili、Mumu（MOO-moo，不要念成 MUH-muh）、Grandpa Gugu（不要念成 Google）；「Grandpa Gugu, Grandpa Gugu, why do leaves turn yellow in autumn?」
- 「leaf／leaves」：單複數要聽得出來（a yellow leaf、so many leaves）
- 「autumn」（AW-tum，n 不發音）、「carrots」「sunlight」「branch／branches」「float」：這集的生字
- 「Why do leaves turn yellow in autumn?」（栗栗兩次）、「Then why can't we see them in summer?」「Okay?」：要像問句、不要太大聲；can't 要念清楚
- 「What a pretty leaf.」：感嘆句，不要念成問句
- 「Slower and slower, lighter and lighter.」：要越念越慢、越輕
- 句首單音節：棉棉「Oh, it's a leaf.」（中文版「咦」的位置）、「I want to know, too.」「They are already there?」、栗栗「Look, so many leaves…」「Oh, so the yellow…」、咕咕爺爺 `<chuckle> What a pretty leaf.`、「Here's a little secret.」「Because in summer…」「That's right.」「Last, …」要聽有沒有被切掉
- 咕咕爺爺第 1 句的 `<chuckle>`：中文版第 7、8 集都要人工切點，這集一樣要聽
- 小實驗（當一片葉子）四句要越來越慢、越來越輕
- 關鍵單字的句子：leaf、yellow、green、autumn、sunlight、carrot、branch、float
- 旁白後段 `<yawn>`（Lili and Mumu gave a tiny little yawn）念得好不好
- 「Good night, Why Forest.」：Why Forest 是否清楚
