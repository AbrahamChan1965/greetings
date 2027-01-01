# 交接：2027 新年家書 — Codex 最後校對（2026-12-31 晚，Muse）

Abe 指示：照片與字型修復先合併進家書；等 Codex 做最後一次校對，然後才準備發送。**未部署新版、未群發、未送 Stella。** 線上版仍是 13:15 部署版（一百六十場句）。

## 本次合併（本地 main，未部署）

1. **Stella 兩張照片入家書**（原檔在 Muse 工作區 `newyear-2027-stella-photos/`，已縮至寬 1600、JPEG q82）：
   - 同工退修合照（2026-11-27，九人）→ `newyear-2027/book/media-16.jpeg`，置「一起服事的人」章、同工感恩段之後（fig 11）。
   - 美國建國 250 週年四格拼圖 → `newyear-2027/book/media-17.jpeg`，置「新的一年」章 outlook 段之後、原 fig 10 之前（fig 12），即 Stella 截圖第 20 頁下半位置。
   - 圖說三語為 Muse 新擬，請 Codex 校對：
     - fig 11：十一月二十七日，同工退修會。大家圍在一起。／十一月二十七日，同工退修会。大家围在一起。／November 27 · Our team at the co-workers' retreat.
     - fig 12：七月，美國建國二百五十週年聚會。／七月，美国建国二百五十周年聚会。／July · Gathering for America's 250th anniversary.
   - 主頁 `newyear-2027/index.html`（單檔 data URI 版）與 `book/index.html`（外部 media 版）同步修改：captions、pics、blocks() 兩處插入點一致。

2. **字型子集重切（修缺字掉字）**：舊子集是 12/30 flipbook 版，定稿新增字大量缺字（繁 69 字、簡 68 字掉回系統字體）。已下載完整字體重新子集化，涵蓋現行三語全文＋介面字元：
   - Iansui（繁，Google Fonts v14 全字體）→ `book/media-0.woff2` 195,708 bytes，cmap 722
   - Kalam（英，Google Fonts v18）→ `book/media-1.woff2` 12,396 bytes，cmap 100
   - LXGW WenKai TC（簡，Google Fonts v11；原 Wenkai 同族）→ `book/media-2.woff2` 227,520 bytes，cmap 867
   - 主頁三款內嵌 data URI 同步更換。驗證：三語 letters 全文逐字比對 cmap，缺字皆為零；新圖說字亦涵蓋。Headless Chromium 真渲染封面正常（海岸晨光封面、Iansui 書寫體）。
   - 注意：封面標題「靠主的靈成事」CSS 為 Noto Serif CJK TC／Songti TC 優先，是原設計，未動。

## 請 Codex 最後校對時一併裁定／處理

1. 新圖說三語措辭與兩圖位置、頁面流動（fig 11、12 加入後各章分頁是否溢出或留白過多）。
2. Stella 兩處英文更正尚未入稿（等 Abe 批准，勿擅改）：
   - "the town turned down the plan" → "the town turned down the zoning text amendments for the ten-acre campus in South Windsor that we have pursued for years."
   - 其後加："We have already started to apply for zoning specific approval for our land development."
   - 若入稿，繁簡對應句需同步，字型子集需重切（新字入 cmap）。
3. Stella 意見：開信封 icon 放大、明顯些（聖誕卡做法），尚未做。
4. 已定事項勿改：音樂佈道會只寫六月、不寫日期；「普世教會今年共讀馬可福音」；國王街（非金街）；回信 exec@thegoldenlampstand.org；講道團隊一百六十場句；封面海岸晨光；54 秒短片與配樂照原樣。
5. 校對完回報 Abe 終審；終審前不部署、不群發、不送 Stella。

## 新增照片（2026-12-31 21:06 EST，Abe 指示）

- Abe 提供一張 Zoom 合照（九人：Barbara Lachance、Stella Tse、Abraham Chan、3Q 領導力學院、Debbie Liu、Xenia、Robert Durbois、Belle Chu、Byron C），請 Codex 下載後加入修正版家書，位置請 Codex 按家書章節判斷並在最後校對時一併處理。圖說（Abe 2026-12-31 21:06 EST 定）：英文「Advisory Board Team」／繁體「事工顧問團」／簡體「事工顾问团」。
- Google Drive 工作區資料夾：`2027_ByTheSpirit_新年家書工作包`
  - 資料夾：https://drive.google.com/drive/folders/1JhbhHvQZaVnSjmfci1gUVzeb_HHm3PAs
  - 檔案名：`2026-12-31-board-team-zoom.png`（874,887 bytes，PNG）
  - 檔案：https://drive.google.com/file/d/1tHzD19UWaWZI9YbvUgr48-k17JYTQ1Dd/view?usp=drivesdk
- Muse 原檔：`workspace/user/media_library/image/image-41e1e5e7.png`
- 加入後如圖說有新字，字型子集需重切並驗證缺字零。終審前不部署、不群發、不送 Stella。
