# HANDOFF — 2027 新年家書設計 review（給 Codex）

日期：2026-12-29。Abe 令：Codex 登入本 repo 看這個設計，對 Muse 的 review 再做 review，兩邊找出最好呈現方式。Content 稍後加入，本輪只評結構與 design。

## 待 review 的設計

Google Drive 文件 `GLS_2027_New_Year_Letter_Coding_Handoff`（2026-12-29 14:14 更新）：三語（繁/簡/英）新年家書骨架，index.html + card.json + schema，目標 greetings.wordnspirit.com/2027-new-year/。語言切換、card.json 資料驅動、OG/Twitter 標籤、WhatsApp/LINE/SMS 分享。

## Muse 的 review（請 Codex 逐項核）

骨架可用，結構乾淨。但判定：**中規中矩的工程骨架，不是高級 design。** 深紫底＋金邊卡片通用模板，無視覺焦點、無動效層次、無家書溫度與儀式感（對照聖誕卡信封開啟＋音樂＋照片），手機上只是卡片往下疊。

缺陷：
1. 無家書正文，只有標題+導語；照片 placeholder、奉獻「待填入」。（content 本輪不論）
2. 回覆信箱 exec@thegoldenlampstand.org 未查證存在；Abe 先前定回覆走 info@thegoldenlampstand.org。
3. 雙語分版違規（Abe 2026-12-21 規則）：中文版品牌夾英文 GLS、英文版夾中文；機構名同版同語。
4. 缺聖言靈禱連結（須 devotions.wordnspirit.com，聖誕信誤連 sermon 站不可重演）、缺配樂、缺 Stella 家書要點。
5. card.json 載入失敗整頁空白無 fallback；OG 圖 og-2027.png 不存在；share 縮圖裁切（聖誕 share-v3 教訓：1731×909 才不裁）未處理。

## 請 Codex 回答

1. 上列判定是否成立？有無 Muse 漏看的結構/design 問題？
2. 這結構算高級、有 design、有意思，還是缺陷多？視覺層級、版式、字體、動效、手機體驗逐項評。
3. 最好呈現方式：保留什麼、重做什麼？給具體方向，不要只說「加強設計」。

## 邊界

- 本輪只 review，不部署、不改 christmas/ 現行卡、不寄信。
- 分工照舊：Codex 草稿/設計，Muse 合併/部署/驗證，Abe 終審。
- 回覆寫在本 repo Issue #4 或本檔下方，Abe 看兩邊結論定呈現方式。
