# 2027 新年賀卡與家書 V5｜Agent 交接
2026-12-29 · Abe 指示 · Codex 整理 · 設計方向已選，尚未實作、實測或發布

**第一、二層由 Codex 與 Muse 協作。第三層由 Abe 邀請 Claude Code 提意見。** Abe 終審。這次只存交接文件，不啟動製作、部署或寄送。V5 為工作代號。

先讀 [原交接稿](HANDOFF-2027-NEW-YEAR.md)、[Issue #4 的設計複核](https://github.com/AbrahamChan1965/greetings/issues/4#issuecomment-8197135666)、[原始設計文件](https://docs.google.com/document/d/1wiz-vKAVY1TbDDfCF9RpmvLJ3QiW2zpORCdpXmTT_h8/edit) 與 [聖誕 V4 實驗](christmas/share-v4/README.md)。本稿更新封面方向與分工，保留舊稿供追溯。預計入口 `/2027-new-year/` 尚未上線。

## 12/29 補充｜收件人在聊天視窗就收到邀請

**Abe 已定方向**：預覽本身是一封短邀請。點開前就能看出這封家書寫給誰、送上甚麼祝福、如何讀信。不要從年度報告或回顧 2026 開始。稱呼照定稿，正文不動。以下是 Codex 提案，待 Muse 評議與 Abe 終審。

### 可直接試排的隨訊文字
繁中

> 親愛的家人、同工和同行天路的弟兄姊妹：
>
> 2027 新年平安！我們寫了一封家書送給您，想和您分享過去一年的恩典與新一年的盼望。請點開這封信。

English

> Dear family, co-workers, and brothers and sisters on the heavenly road,
>
> Happy New Year, and grace and peace to you. We’ve written you a letter to share what we’re grateful for and what we hope for in 2027. Please open it here.

每則末行單獨放同語正式網址。繁中、英文稱呼依 Drive 定稿。簡中等講員轉交 Claude 確認。隨訊為邀請草案，勿代換信件首段。

### 三種顯示情況
1. **只見標題**。OG 與 Twitter 標題使用「2027 新年平安！請打開寫給您的家書」／「Happy New Year 2027! Open our letter to you」。分享摘要採「親愛的家人、同工和同行天路的弟兄姊妹，邀請您與我們一同回望恩典，展望新年。」英文用「Join us in giving thanks for the past year and looking ahead with hope.」。網頁與信件標題仍用原主題。
2. **只見圖片**。紅梅分享圖保留書法與祝語，試加一行低調的「給您的一封家書」／「A letter for you」。避免假按鈕。若縮圖字太小，優先保住主題和祝語。微信另版用真實 QR 與「長按識別，打開家書」。
3. **只有文字或網址**。預設分享「邀請＋網址」，另提供只複製網址。不能假定平台會顯示摘要；純網址若無預覽就無法傳達邀請。測試完整邀請與短句「2027 新年平安！有一封家書送給您，請點開。」各配網址。避免同一段長文在訊息和預覽重複。

### 打開之後
同一網址先顯示紅梅封面，首屏可立即點「打開家書」或直接上滑讀信。雪花、字型、音樂、影片均不阻塞。一次翻頁後見稱呼和問安。沿用 [Claude Code 評議](https://github.com/AbrahamChan1965/greetings/issues/4#issuecomment-8199595450)。[一分鐘短片提案](https://github.com/AbrahamChan1965/greetings/issues/4#issuecomment-8209556388) 暫置線鉈段後，點播可略過，位置待議。

### Muse 會診與驗收
WhatsApp、Messenger、LINE、微信、SMS／iMessage 分別比較隨訊加網址與單獨貼網址。記錄截圖、標題截斷處、是否出圖、點擊後語言、能否立即讀信。先看聊天截圖三秒，能否說出「這是給我的新年家書，點開就能讀」？三秒是設計測試目標，非平台承諾。未實測不標通過。

## 共同設計決定
- 構想「翻過這一年」。年度主題「靠主的靈成事」／「靠主的灵成事」／「By the Spirit」，取意於撒迦利亞書 4:6，不當作逐字引文。保留「成事」。祝語「2027 新年蒙恩」／「Happy New Year 2027」。各語言獨立成版。經文出處、機構與署名放內頁，封面先保留主題與祝福。
- 視覺母稿為 Abe 在對話中選中的 `Apricot-gold plum blossom New Year card.png`，本次未附圖。開始製作前核對原圖。保留墨藍行書的筆勢、杏金紙紋、右下向左伸展的朱紅梅枝及朱紅祝語。英文採有筆勢且易讀的藝術手寫字。逐字校對繁簡字形，尤其「靈」。英文與簡中紅梅版待設計。
- 避免滿屏元素互搶與純白空底兩個極端。早期深紫金框卡片、星光日出卷頁、大字年份方案不再沿用。「翻頁」交給打開家書的動作。即使單獨收到圖片，也是一張完整的新年賀卡。

## 第一層｜Rich Preview
- 初始 HTML 直接輸出同語標題、描述、og:url、og:image、實際尺寸、圖片替代文字及 Twitter Card。使用公開 HTTPS 絕對網址，圖檔版本化。三語分享後重開仍是原語言。預覽不依賴 JS、動畫、音樂或跳轉。
- 靜態母圖上只點綴少量雪花，避開題字。另做約 1.91:1 橫圖、1:1 方圖和 9:16 手機全屏構圖，不能將直圖放大硬裁。橫圖另驗中央方裁，保護「靠」「事」、祝語及主要梅花。圖片不畫假按鈕。
- WhatsApp 先測橫圖，Messenger、LINE 各自測試橫圖與方裁。SMS／iMessage 先測方圖及圖標，純文字簡訊須能只靠網址進入。微信分別測直接貼網址、站內分享，另備可長按識別的實碼海報，附文字入口。微信曾只出連結，勿承諾一定出圖。
- 聖誕 V4 參考尺寸為橫圖 1731×909、方圖 1254×1254、直圖 941×1672。原圖曾先被裁掉標題與教堂，提高像素無法挽救裁切。分享預覽大小及快取由平台決定。先單獨貼網址驗收，平台需要不同圖時再分入口，共用同一賀卡。
- 參考 [Apple TN3156](https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages)、[Meta](https://developers.facebook.com/documentation/sharing/webmasters)、[WhatsApp](https://faq.whatsapp.com/453914586839706/)、[微信 JS-SDK](https://developers.weixin.qq.com/doc/service/guide/h5/jssdk.html)。

## 第二層｜動態新年賀卡
- 點開連結立即看見同款直版賀卡，桌面等比完整呈現。直接在此頁開始飄雪，省去額外靜態過場。底圖無雪，靜態預覽與動畫首幀盡量共用雪點位置，避免雙重雪花。整張卡可點，另有清晰的「打開家書」入口。語言切換和暫停按鈕不觸發開信。
- 參照 [感恩節](thanksgiving/index.html) 的 fall、sway 持續下落和輕微橫移。只動雪，書法、祝語、梅枝靜止。冷調珍珠白雪粒與少量細緻六角冰晶，避開字區或降低透明度。錯開起點，首屏已有雪，不整批重置。遠景 25–35 秒、中景 15–25 秒、近景 10–18 秒落完全程。首版不做積雪、消融、背景影片或 GIF。
- 建議透明 Canvas、requestAnimationFrame，預繪雪花，限制像素密度，動畫層不攔截點擊。手機先試 15–25 片、24–30 fps，慢機減量或停動。離頁、開信即停，減少動態偏好及腳本故障時保留靜態卡和原生讀信連結。音樂待定，經操作才載入，不阻塞開信。
- 暫定傳輸預算為預覽圖 200 KB、手機底圖 350 KB、飄雪程式 10 KB 以內。這些是試作目標，尚無實測值。

## 第三層｜請 Claude Code 獨立評議
Abe 稍後邀請。本輪先評閱讀結構，不代寫正文。請在 Issue #4 另列「保留、修訂、理由、驗收方法」，勿覆寫其他人的版本。
1. 從紅梅封面翻入暖色單欄信紙，是否順暢？可略過約 400ms 翻頁。手機左右約 22px，中文 20px 行高 1.65，英文 21px 行高 1.5，桌面欄寬約 660px，均為試排起點。
2. 稱呼、正文、經文、照片與圖說、署名、回信如何順讀？預留 Stella 的要點。聚會、[聖言靈禱](https://devotions.wordnspirit.com/)、影音、奉獻及分享置於信末，有資料才顯示。回信按既定 info@thegoldenlampstand.org 路由，發布前驗證。奉獻與回信分開，QR 旁另有可點入口。
3. 保留 card.json 與 schema，補齊正文區塊及三語驗證。原稿 JSON 失敗仍見導語，但語言和分享失效。建議預生成可讀 HTML，缺圖與腳本故障也能讀信。切換語言保留段落位置。核對聚會按鈕目的地、影音渲染、複製失敗備援及所有同語預覽。

## 協作與驗收
- 建議 Codex 備封面、三種比例和飄雪原型，Muse 複核渠道、快取、部署與真機驗收。開始前在 [Issue #4](https://github.com/AbrahamChan1965/greetings/issues/4) 認領檔案及分支，避免同檔並改。待 Abe 決定後再合併發布。保留首頁、感恩節、聖誕原卡和 V3/V4 入口。
- 先交靜態縮圖、動態封面、開信銜接樣張。測 320/390px、桌面、橫豎屏、放大字體、低速網絡、關閉動效與中英文長短差異。逐渠道記錄裝置、預覽截圖、是否裁字、點擊到達、動畫流暢度、讀信及返回。區分模擬與真機，未測明列。發佈前核對部署記錄，避免重複上線或寄送。
