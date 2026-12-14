# 為什麼森林｜第二季 Reel 旁白（草稿，還沒生成）

給 `../forestreels` 做精華 Reel 用，不是一集節目。Reel 的結構是「旁白提問 → 角色選段（從正片剪）→ 旁白導流」，觀眾是滑手機的**家長**。

- 只有旁白一個角色，整份是一批：生成一次只花 **1 次 API**，13 集的提問和共用的導流句一起做完。
- 改這裡任何一個字、style 或句子順序，整批快取都會失效，要重新生成，所以要定稿後再生成。
- 語氣跟正片不同：正片的旁白慢、輕、想睡；這裡是對家長說話，溫暖但有精神，不要哄睡的語氣。
- 沒有背景音：Reel 那邊會自己鋪環境音。
- forestreels 用台詞片段，從 `build/reels_s2.timeline.json` 找到每句的秒數（`data/clips/<集名>.json` 的 `hook`／`outro`）。

---

## 提問（每集一句）

@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼雪是白色的？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼蝸牛背著房子？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼月亮會變形狀？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼睡覺要閉上眼睛？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼花會香香的？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼看不見風？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼熊要冬眠？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼星星會一閃一閃？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼心臟會咚咚跳？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼蒲公英會飛？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼海浪會一直來？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼無尾熊那麼愛睡覺？」你會怎麼回答呢？
[停頓 1秒]
@旁白 {warm, clear, inviting, talking to a parent, not sleepy} 孩子問你：「為什麼被子蓋起來會暖暖的？」你會怎麼回答呢？
[停頓 1秒]

## 導流（每集共用）

@旁白 {warm, gentle, inviting, talking to a parent} 完整的睡前故事，在 podcast「為什麼森林」。今天晚上，陪孩子一起聽吧。

---

## 製作備註（程式不會讀）

- 提問、導流句的句型和 style 照抄 `reels_s1.md`（使用者定的系列格式），題目照 `TOPICS.md` 第二季規劃（第 14–26 集）。
- 導流句跟第一季一字不差，但兩份是不同批次（同一批的送出內容不同），所以要分別生成，聲音會有一點不同。
- 規劃表的題目之後有改，這裡也要改，整批重新生成（1 次 API）。
- 「podcast」的念法：第一季生成後要聽，這季同樣要聽。
