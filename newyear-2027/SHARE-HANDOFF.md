# 2027 新年家書分享交接

從 [分享選單](share-kit.html) 選繁中、簡中或英文。複製網址可讓聊天軟體嘗試生成預覽。直接複製短訊與網址，也能讓收件人知道連結要打開的是一封家書。使用現行正式站根目錄 `https://greetings.wordnspirit.com/newyear-2027/`。

| 渠道 | 分享頁 | 資產與處理方式 |
| --- | --- | --- |
| WhatsApp、Facebook、Messenger、LINE | `share-zh.html`、`share-sc.html`、`share-en.html` | 共用 1200 × 630 橫圖。初始 HTML 內含站點、同語標題、簡介、絕對網址及圖檔尺寸。 |
| SMS／iMessage | `share-sms-{zh,sc,en}.html` | 1000 × 1000 方圖和獨立圖標。純 SMS 請用短訊與網址。 |
| 微信 | 既有 `share-wechat.html`；簡中和英文用 `share-wechat-{sc,en}.html` | 靜態方圖預覽與三語 QR 海報。QR 直達同語家書。微信是否出現連結卡片須以實機驗收。 |
| Letstalk | `share-letstalk-{zh,sc,en}.html` | 靜態方圖預覽與短訊。官方未公布連結預覽規格，需實機驗收。 |
| Email | `share-email-{zh,sc,en}.html` | 600 像素寬的 HTML 卡片。另附 `share-v1/letter-{zh,sc,en}.eml` 未寄送範本及純文字版。 |

聊天接收頁使用靜態 HTML 和一張直版主圖。點圖或按「打開新年家書」即進入同語正式家書。電郵 HTML 使用一張可點的橫圖、可讀正文和原生連結。EML 有純文字和內嵌圖片版本，沒有收件人或寄送動作。

## 查證

- WhatsApp 要求預覽標記在初始 HTML 的前 300 KB。圖片須為絕對網址，低於 600 KB、寬至少 300 像素且寬高比不超過 4:1。 [WhatsApp 官方連結預覽](https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews/)
- Facebook 建議 1200 × 630，並提供圖片尺寸標記。Messenger 由同一分享除錯工具檢查。更新後如遇舊預覽，先確認圖片新版本的 URL，再請 Meta 重新擷取。 [Meta 圖片規格](https://developers.facebook.com/docs/sharing/webmasters/images) · [分享除錯工具](https://developers.facebook.com/tools/debug/)
- Apple 建議預覽圖至少 900 像素寬，HTML 低於 1 MB，並提供圖標。 [Apple Messages 技術說明](https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages)
- LINE 擷取 `og:title`、`og:description` 和 `og:image`。 [LINE Developers](https://developers.line.biz/en/faq/tags/media/)
- 微信的自訂分享卡需要公眾帳號、已設定的安全網域和 JS-SDK 權限。本版可直接分享 QR 海報，收件人長按或掃碼即可。 [微信官方文件](https://developers.weixin.qq.com/doc/offiaccount/en/OA_Web_Apps/JS-SDK.html)
- Letstalk 可分享連結、圖片與文字。請以實機確定方圖預覽是否顯示。 [Letstalk 官網](https://letstalk.net/)
- Outlook 可阻止自動下載遠端圖片，電郵卡片故保留可獨立操作的文字入口。 [Outlook 圖片下載設定](https://support.microsoft.com/en-us/outlook/block-or-unblock-automatic-picture-downloads-in-classic-outlook-email-messages)

## 部署與驗收

1. 先將 `share-v1/` 放到正式站的同名路徑，再更新 `share-*.html`。原本三個語言網址、微信網址和家書首頁沿用。發佈到現有 R2 `newyear-2027/preview/` 時也放入同樣的相對目錄，讓已轉傳的舊網址照常開啟。正式站的無副檔名網址是 `og:url`。
2. 在正式網域驗證分享頁和每張預覽圖都可直接 GET，且未導向登入或首頁。確認不同語言的預覽圖、摘要和點擊落地頁一致。
3. 實機以各平台的編輯視窗貼入網址驗收，無需發送。微信另測轉發 QR 海報和掃碼。Letstalk 若只顯示網址，使用同語短訊與網址。電郵用正式發送工具匯入 HTML 範本或內嵌圖片 EML，核對有圖和封鎖圖片兩種狀態。

要更新文字時，編輯 `build-share-pages.py` 的語言資料，再執行 `python newyear-2027/build-share-pages.py`。收件頁無外部 JavaScript、第三方字型或播放器。家書本身、影片與配樂由原入口處理。
