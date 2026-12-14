# 為什麼森林（暫定名）｜第 13 集：為什麼抱抱會覺得安心？（第一季最後一集）

- 目標聽眾：3–6 歲，睡前在床上聽
- 預估長度：約 8–10 分鐘（慢速朗讀＋停頓，實際以生成結果為準）
- 本集知識點：被溫暖地抱抱時，身體會覺得安全，緊緊的肩膀會鬆開、怦怦跳的心會慢慢穩下來；身體裡會送出一種讓人安心的東西；抱抱不用很用力，輕輕的、暖暖的最舒服；自己輕輕抱住自己，也會安心一點；小兔子寶寶會擠在一起睡，暖暖的

## 角色設定

同第 1 集（旁白、栗栗、棉棉、咕咕爺爺），聲音設定見 `generate_episode.py` 的 `CHARACTERS`。

固定設定：每集栗栗會帶著一個「為什麼」去找咕咕爺爺，最後在樹洞裡睡著。咕咕爺爺總是最後一個說晚安的角色。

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
@旁白 {storytelling, warm, slow} 晚上，風涼涼的。草叢裡的蟲兒，輕輕地唱著歌。
[停頓 1秒]
@旁白 {storytelling, warm} 小松鼠栗栗，和好朋友小兔子棉棉，坐在大橡樹的樹洞口，肩膀靠著肩膀，看著月亮。
[停頓 2秒]
@棉棉 {slow, soft, dreamy} 栗栗，每天晚上睡覺前，兔媽媽都會給我一個抱抱。
[停頓 1秒]
@栗栗 {warm, a little proud, pronounce 抱抱 as bào bào} 我也是。我最喜歡松鼠媽媽的抱抱了。
[停頓 1秒]
@棉棉 {slow, soft, dreamy} 被抱抱的時候，暖暖的。心裡，好像也變得軟軟的，好安心。
[停頓 1秒]
@栗栗 {curious, thinking hard, pronounce 抱抱 as bào bào} 對耶。可是，為什麼抱抱，會讓我們覺得好安心呢？
[停頓 1秒]
@棉棉 {slow, soft} 咕咕爺爺晚上都醒著，我們去問咕咕爺爺好了。
[停頓 1秒]
@旁白 {storytelling, warm, slow} 栗栗和棉棉，從樹洞口探出頭，看向大橡樹最高的樹枝。
[停頓 2秒]

## 四、故事・中段：小實驗（語速慢，知識點講清楚）

[共用 咕咕爺爺登場]
@栗栗 {polite, quiet, pronounce 抱抱 as bào bào} 咕咕爺爺，咕咕爺爺，為什麼抱抱會覺得安心呀？
[停頓 1秒]
@咕咕爺爺 {kind, chuckling} <chuckle> 這是一個暖暖的問題。好，爺爺慢慢說給你們聽。
[停頓 1秒]
@咕咕爺爺 {slow, clear} 被抱抱的時候，暖暖的手，輕輕地圍著你。身體就知道：我很安全，有人在陪我。
[停頓 2秒]
@咕咕爺爺 {slow, gentle} 這時候，身體裡面，會送出一種讓人安心的小東西。
[停頓 2秒]
@咕咕爺爺 {slow, very warm} 緊緊的肩膀，慢慢地鬆開了。怦怦跳的心，也慢慢地，變得穩穩的。
[停頓 2秒]
@棉棉 {slow, soft, understanding} 所以，被兔媽媽抱完，我就好想睡覺。
[停頓 1秒]
@咕咕爺爺 {slow, clear} 對呀。抱抱不用很用力喔。輕輕的、暖暖的抱抱，最舒服了。
[停頓 2秒]
@咕咕爺爺 {slow, gentle} 小兔子寶寶，也會擠在一起睡覺。大家靠在一起，暖暖的，就睡得好好的。
[停頓 2秒]
@棉棉 {slow, soft, smiling} 對呀，我小時候，也是跟哥哥姊姊，擠在一起睡的。
[停頓 1秒]
@栗栗 {quiet, thinking} 可是，如果媽媽不在旁邊，怎麼辦呢？
[停頓 1秒]
@咕咕爺爺 {slow, like sharing a secret} 告訴你們一個小祕密。用自己的手，輕輕地抱住自己，身體也會覺得，安心一點喔。
[停頓 2秒]
@栗栗 {quiet, amazed, pronounce 抱抱 as bào bào} 原來，自己也可以抱抱自己。
[停頓 1秒]
@咕咕爺爺 {kind, warm} 現在，我們來給自己一個抱抱，好不好？
[停頓 1秒]
@咕咕爺爺 {gentle, guiding} 先躺好，身體不要動。眼睛，慢慢地閉起來。
[停頓 3秒]
@咕咕爺爺 {gentle, guiding, slow} 兩隻手輕輕地交叉，抱住自己的肩膀。或是，一隻手放在胸口，一隻手放在肚子上。
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, slow} 感覺看看，手心暖暖的，輕輕地，貼著你。
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} 慢慢地吸氣。慢慢地吐氣。每吐一口氣，身體就更軟一點。
[停頓 5秒]
@咕咕爺爺 {gentle, guiding, very slow} 手累了，就輕輕地放下來，放在被子上。抱抱的暖暖，還會留在你身上。
[停頓 5秒]
@旁白 {slow, soft} 栗栗和棉棉，也閉上眼睛，輕輕地，抱住自己，慢慢地呼吸。
[停頓 2秒]
@咕咕爺爺 {gentle, reassuring} 好朋友在旁邊，家人在旁邊，爺爺也在樹上，一直陪著你們。
[停頓 3秒]

## 五、故事・後段：收進睡眠（越來越慢、越來越輕，不要再有驚喜或問題）

[音量 -2dB]
@旁白 {slowing down, softer} 栗栗和棉棉，打了一個小小的哈欠。<yawn> 眼皮，慢慢地變得好睏。
[停頓 2秒]
[音量 0dB]
@棉棉 {very sleepy, soft} 栗栗，晚安……
[停頓 2秒]
@栗栗 {very sleepy, soft} 棉棉，晚安……
[停頓 2秒]
[音量 -3dB]
@旁白 {slower, softer} 棉棉慢慢地走回草叢裡的家。兔媽媽在家門口，給了棉棉一個，暖暖的抱抱。
[停頓 3秒]
[音量 -1dB]
@旁白 {slower, softer} 栗栗爬回橡樹的樹洞裡，輕輕地，抱著自己毛茸茸的尾巴，當作小被子。
[停頓 3秒]
[音量 0dB]
@旁白 {very slow, very soft} 草叢裡的蟲兒，還在輕輕地，唱著小小的歌。
[停頓 3秒]
@旁白 {very slow, almost whispering} 風，慢慢地安靜了。樹葉，也慢慢地安靜了。
[停頓 4秒]
@旁白 {very slow, almost whispering} 栗栗在樹洞裡，眼睛，慢慢地，閉起來了。
[停頓 4秒]
@咕咕爺爺 {whispering, very tender} 晚安，栗栗。
[停頓 5秒]

## 六、結尾儀式（每集固定）

[背景 搖籃曲]
@旁白 {very soft, very slow} 今天的為什麼，我們找到答案了。
[停頓 3秒]
@旁白 {very soft, very slow} 現在，換你閉上眼睛。給自己一個輕輕的抱抱，一起睡覺。
[停頓 3秒]
[背景 停]
[音量 -3dB]
@旁白 {very soft, very slow, drawn out} 晚安，為什麼森林。
[停頓 3秒]

## 七、助眠尾段（約 10 分鐘，只有環境音，沒有說話）

[背景 夜晚蟲鳴慢 河水慢]
[停頓 420秒]
[背景 停 180秒]
[停頓 180秒]

---


## 製作備註（程式不會讀）

**下集預告放在節目說明，不放在音檔裡。** 睡前最後一句話不要讓孩子開始想新問題。第一季結束的說明也只放在節目說明，音檔跟平常一樣收尾。

**節目說明（Show notes）**（照 `/new-episode` 樣板，長度照實際生成結果：最後一句台詞結束在 7:43，全長 17:46。「第一季到這裡結束」那一行和預告的「（第二季第一集，11/30 開播）」是樣板以外多加的，使用者 2026-11-23 確認保留並加上復播日期；2026-11-23 上架）
```
[CHT] 為什麼森林｜第 13 集：為什麼抱抱會覺得安心？

給 3–6 歲孩子在床上聽的睡前科學小故事。故事約 8 分鐘，之後接 10 分鐘助眠環境音，陪孩子慢慢睡著。

第一季的最後一集。栗栗和棉棉坐在大橡樹的樹洞口，聊起每天睡前媽媽給的抱抱：暖暖的、軟軟的，好安心。為什麼抱抱會讓人覺得安心？如果媽媽不在旁邊，又該怎麼辦呢？咕咕爺爺說了一個小祕密，還帶大家一起……

🤗 本集知識點
被溫暖地抱抱時，身體會覺得安全：緊緊的肩膀會鬆開，怦怦跳的心也會慢慢穩下來（溫暖的觸摸可以降低跟壓力有關的身體反應）。身體裡還會送出一種讓人安心的東西（故事裡說的「安心的小東西」，指的是催產素，有時被叫作「抱抱荷爾蒙」；研究發現，孩子在緊張的任務之後被媽媽抱抱，壓力荷爾蒙皮質醇比較快降下來）。抱抱不用很用力，輕輕的、暖暖的最舒服（研究發現，嬰兒被中等力道抱著最容易平靜，抱太緊反而效果變差）。自己輕輕抱住自己，也會安心一點（一手放胸口、一手放肚子的「自我安撫觸摸」，在大人的研究裡也能降低壓力反應；兒童還沒有同類研究）。剛出生的兔寶寶會在窩裡擠成一團，靠彼此的體溫保暖。

👨‍👩‍👧 爸媽小提醒
睡前給孩子一個不急的、輕輕的抱抱，多抱幾秒。也可以教孩子「自己抱抱自己」：躺在床上，雙手交叉抱住肩膀，或一手放胸口、一手放肚子，感覺手心暖暖的，慢慢呼吸；手累了就放到被子上。孩子半夜醒來、爸媽不在身邊時，也可以用這個方法讓自己安心。

⏱ 故事約 7 分 45 秒，之後是 10 分鐘的助眠環境音（放慢的蟲鳴＋流水），最後 3 分鐘慢慢淡出。全長約 18 分鐘。

本節目故事由人與 AI 共同創作，聲音由 AI（Gemini TTS）生成。

第一季到這裡結束，謝謝每天晚上陪栗栗、棉棉和咕咕爺爺一起找答案的你。

下集預告（第二季第一集，11/30（一）開播）：為什麼雪是白色的？

📷 Instagram：@whyforest.tw

副標題（Subtitle）：睡前科學故事：為什麼抱抱會覺得安心？
摘要（Summary）：栗栗和棉棉坐在樹洞口，聊起睡前媽媽給的暖暖抱抱。咕咕爺爺說了抱抱讓人安心的小祕密，還帶大家一起給自己一個輕輕的抱抱，慢慢地呼吸。故事約 8 分鐘，之後接 10 分鐘助眠環境音。
關鍵字（Tags）：睡前故事, 兒童 podcast, 助眠故事, 科普, 親子, 學齡前, 為什麼, 為什麼森林, 抱抱, 安全感, 情緒
```

**和第 12 集的差異**
- 題目是生活（照 TOPICS.md 季度規劃，「生活」放在每季最後一集），跟第 11 集（天氣）、第 12 集（動物）不同領域。
- 場景：大橡樹的樹洞口 → 樹洞（夜晚蟲鳴），整集都是 `夜晚蟲鳴`，不用新素材。
- 小實驗是「給自己一個抱抱」：雙手交叉抱肩膀，或一手胸口、一手肚子（研究用的自我安撫姿勢）→ 感覺手心的溫暖 → 慢慢呼吸 → 手累了就放下，暖暖還在。最後讓孩子把手放下來，不會抱著手臂睡到手麻。
- 「媽媽不在旁邊怎麼辦」放在中段，用「自己抱抱自己」接住，接著咕咕爺爺說「好朋友、家人、爺爺都陪著你們」。用「家人」不用「爸爸媽媽」，照顧不同家庭的孩子。不提分離、害怕、做惡夢。
- 棉棉說「小時候跟哥哥姊姊擠在一起睡」：棉棉的家人第一次出現，沒有跟前面集數的設定衝突（前面只說「草叢裡的家」）。
- 前段的小驚喜是「兩個人都最喜歡媽媽的抱抱」，中段是「自己也可以抱抱自己」。後段與結尾沒有問句或驚喜。後段「兔媽媽給了棉棉一個暖暖的抱抱」「栗栗抱著自己的尾巴」呼應小實驗。
- 結尾第二句改成「給自己一個輕輕的抱抱，一起睡覺」。
- 「第一季結束」只寫在節目說明，不放在音檔裡（睡前不要讓孩子想「下一季是什麼」）。
- 咕咕爺爺第 1 句的 `<chuckle>`：同第 9 集的說明。
- 生成後照 `/new-episode` 第六步跑 `tools/trim_tails.py` 檢查句尾的吸氣聲。

**生成紀錄（2026-10-13）**
- 5 次 API（旁白、栗栗、棉棉、咕咕爺爺各一批，栗栗重新生成一次），共用片段用快取。全長 17:48，故事到 7:44。mp3 -16.9 LUFS、真峰值 -1.0 dBTP。
- 旁白、栗栗：靜音切割切開；棉棉、咕咕爺爺：語音辨識自動切開。整集每句單獨辨識過，沒有重複或多念的句子。
- 咕咕爺爺「告訴你們一個小祕密…安心一點喔」：語音辨識沒聽到最後的「喔」，「點」之後還有約 0.4 秒很輕的聲音（應該就是「喔」），沒有剪。trim_tails 也因此列為「不剪，請用耳朵聽」。
- `tools/trim_tails.py`：其他句子句尾都乾淨，沒有寫切點檔。`[音效 吸氣1]`、`[音效 吸氣2]` 不剪，原因同 ep10（共用切點本來就切在念完的地方）。
- 使用者試聽（第一版）：
  - 栗栗「為什麼抱抱，會讓我們覺得好安心呢」「咕咕爺爺…為什麼抱抱會覺得安心呀」的「抱抱」發音怪（語音辨識也聽成「寶寶」「包包」）。栗栗有「抱抱」的四句 style 加 `pronounce 抱抱 as bào bào`，整批重新生成（1 次 API），四句都辨識成「抱抱」。新的那批第 6 句「棉棉，晚安……」開頭多念一聲睏睏的「嗯」，寫人工切點從「嗯」之後開始（`batch_97c2714d813fda1f.cuts.txt`）。
  - 棉棉「我們去問咕咕爺爺好了」句尾有怪聲：念完安靜 1.2 秒後有一段 -40～-45 dB 的聲音（下一口氣的開頭），比 trim_tails 的門檻（-35 dB）小沒抓到。寫人工切點剪到念完（`batch_1c871f0b0963029e.cuts.txt`）。
  - 咕咕爺爺「晚安，栗栗」念得怪：換成 ep12 同一句的那次（`assets/gugu_goodnight_lili.wav`，見 SOURCES.md；`batch_da17e0950ff17d37.cuts.txt` 寫 `音效:晚安栗栗`）。
- 音量：後段旁白比中段旁白（-16.9）大或差不多：「打了一個小小的哈欠」-17.4 加 `[音量 -2dB]`（→ -19.4）、「棉棉慢慢地走回…」-16.0 加 `[音量 -3dB]`（→ -19.0）、「栗栗爬回…」-18.2 加 `[音量 -1dB]`（→ -19.2）。栗栗、棉棉互道晚安約 -20，不用調。
- 使用者 2026-10-13 試聽（第二版）確認 OK。

**試聽時要特別注意的字**
- 「抱抱」、「安心」、「怦怦跳」（怦 pēng）、「毛茸茸」（茸 róng）、「哥哥姊姊」（姊 jiě）
- 多音字：「肩膀」（膀 bǎng）、「靠著」「看著」「圍著」（著 zhe）、「鬆開」、「穩穩的」、「好想睡覺」（好 hǎo；覺 jiào）、「睡得好好的」（得 de）、「擠在一起」、「交叉」（叉 chā）、「都」（dōu）、「還會留在」「還在」（還 hái）、「小祕密」
- 「兔媽媽」「松鼠媽媽」
- 「栗栗」要唸成 lì lì；「咕咕爺爺」的「咕咕」不要被唸成擬聲怪腔
- **句首要特別聽**（見 CLAUDE.md 待辦）：棉棉「栗栗，每天晚上」、栗栗「我也是」（只有三個字開頭，最容易被吃掉）、咕咕爺爺「這是一個暖暖的問題」「對呀」「告訴你們」都要聽
- 念錯的字，優先改寫句子避開，不要硬調

**知識點查核**
- 觸摸讓身體放鬆、心慢慢穩下來：身體接觸可以降低跟壓力有關的大腦與心臟活動，並促進催產素分泌。北卡羅來納大學的研究發現，常被擁抱的女性催產素比較高、血壓比較低。來源：Metro Parent〈Science Says Hugging is Good for Kids〉https://metroparent.com/parenting/advice/science-says-hugging-is-good-for-kids/ （整理多篇研究的親子媒體報導）
  - 腳本說「怦怦跳的心，也慢慢地，變得穩穩的」，不說「心跳會變慢多少」。
- 「身體裡面，會送出一種讓人安心的小東西」：指催產素（oxytocin）。威斯康辛大學麥迪遜分校 Seltzer 等人讓 7–12 歲女孩在陌生人面前即席演講和算數學（壓力測驗），之後被媽媽當面抱抱、或跟媽媽通電話的孩子，催產素上升、皮質醇比較快下降，效果持續到事後。來源：Cap Times 報導 https://captimes.com/news/local/health_med_fit/hugging-by-phone-just-as-good-as-being-there-uw-study-finds/article_64a26490-67c1-5253-b700-625f764acd8b.html ；Seltzer, Ziegler & Pollak (2010), "Social vocalizations can release oxytocin in humans", *Proceedings of the Royal Society B*
  - 這個研究裡媽媽的聲音（電話）也有效，不是只有抱抱才有效；腳本只講抱抱。催產素的作用很複雜，「讓人安心的小東西」是給孩子的簡化說法。
- 「抱抱不用很用力，輕輕的、暖暖的最舒服」：日本東邦大學的研究測量嬰兒被不同力道抱著的反應，中等力道的抱抱比單純被抱在手上更讓嬰兒平靜，抱太緊效果反而下降。來源：South China Morning Post〈Scientists reveal the secret to the perfect hug〉https://scmp.com/yp/discover/lifestyle/article/3089100/scientists-reveal-secret-perfect-hug （Yoshida et al., 2020, *iScience*）
  - 研究是「中等力道」，腳本說「輕輕的、暖暖的」，意思是不要抱太緊。
- 自己抱抱自己：Dreisoerner 等人 (2021) 的隨機對照試驗，159 位 18–35 歲成人做完壓力測驗後，把右手放在胸口、左手放在肚子上、專心感覺手的溫暖和壓力（自我安撫觸摸），跟被陌生人擁抱一樣，皮質醇反應比較低。來源：*Comprehensive Psychoneuroendocrinology* 8:100091 https://doaj.org/article/bafdd50985024ec9bc8f831610a16e63 ；PsyPost 報導 https://www.psypost.org/2021/11/receiving-a-hug-or-engaging-in-self-soothing-touch-reduces-cortisol-levels-following-a-stressful-experience-62168
  - 研究對象是成人，還沒有兒童的同類研究；腳本說「身體也會覺得，安心一點喔」，用「一點」不誇大。小實驗的兩種姿勢之一就是研究用的姿勢。
- 小兔子寶寶擠在一起睡：剛出生的兔寶寶沒辦法自己維持體溫，會在窩裡擠成一團取暖，外圍的寶寶會慢慢往中間鑽。來源：〈Private Heat for Public Warmth: How Huddling Shapes Individual Thermogenic Responses of Rabbit Pups〉*PLoS ONE* (2012) https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3306396/
  - 腳本說「大家靠在一起，暖暖的，就睡得好好的」，研究講的是保暖，「睡得好好的」是故事的說法。
- 2026-10-18 整季統一兩句樣板（見 `assets/SOURCES.md`）：結尾「晚安，為什麼森林。」換成 ep02 那次（旁白批次切點檔最後一行 `音效:晚安森林`，前面加 `[音量 -3dB]`，跟 ep02 一樣大聲），咕咕爺爺「晚安，栗栗。」換成 ep10 那次（咕咕爺爺批次切點檔最後一行 `音效:晚安栗栗`）。其他句子照原本的位置，`--offline` 重新輸出。

**著色畫提示詞（Coloring page prompt）**
畫面：栗栗和棉棉肩膀靠著肩膀，坐在大橡樹的樹洞口，閉著眼睛輕輕地抱住自己；咕咕爺爺在上面的樹枝上陪著他們，天上有圓圓的月亮
> Black and white coloring page for kids aged 3–6, clean thick black outlines, no shading, no gray, no filled black areas, pure white background, large simple shapes that are easy to color, cute storybook style. Portrait 4:5. At the round opening of a tree hollow in a big oak tree, a small squirrel with a big curly fluffy tail, pointed ears with little tufts, big round eyes, and a small fluffy bunny with long upright ears, round body, big round eyes, sitting side by side with their shoulders gently touching. Both have their eyes peacefully closed with soft smiles, and each is gently hugging themselves with arms crossed over their chest, looking calm and cozy. On a branch higher up the same tree, a big round owl wearing round glasses, ear tufts, kind face, standing on a branch, smiling down at them. A big round full moon and a few simple outlined stars in the sky; the sky is left white (not black). Show the tree simply: thick bark lines, the round hollow opening, and a few large simple leaves. Keep the squirrel and bunny large in the front and the background simple. No text, no letters, no numbers, no hearts or symbols anywhere. Use the attached character sheet as reference for the characters' look.
