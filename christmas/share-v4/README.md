# V4 — Rich Link Preview / 富媒體連結預覽

Three NEW experiment entry points, all share the same mobile portrait landing and use a normal anchor to /christmas/. No JavaScript redirect. The old email link and V3 remain unchanged. All metadata is delivered in initial HTML. No external dependencies, credentials, trackers, or music files.

| Channel | URL (only after Muse deploys) | Image |
|---|---|---|
| WhatsApp first | https://greetings.wordnspirit.com/christmas/share-v4/ | 1731×909 wide V3 artwork, separate V4 asset |
| WeChat second | https://greetings.wordnspirit.com/christmas/share-v4/wechat/ | 1254×1254 graphical thumbnail (no embedded text) |
| SMS/iMessage third | https://greetings.wordnspirit.com/christmas/share-v4/sms/ | 1254×1254 graphical thumbnail and icon, title in metadata |

Send the URL alone so clients can generate a clickable preview. All three open a portrait landing (941×1672) with a tap-anywhere link and visible action. No aspect can force an in-chat preview to occupy a whole phone screen. SMS text-only clients may simply show a URL. Verify WeChat both direct URL paste and opening then native Share; WeChat may not honor OG metadata. If native share customization is necessary, investigate the verified account, JS security domain, and server-side signed WeChat JS-SDK (no SDK or account changes here). Test iOS/Android only where available; report actual results and screenshots, not simulated guarantees. Official references: https://faq.whatsapp.com/453914586839706/ ; https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages ; https://developers.weixin.qq.com/doc/service/guide/h5/jssdk.html .

Deployment: Muse only, no edits outside christmas/share-v4/. Check diff, live 200, HTML OG fields and delivered assets; verify source /christmas/ and /christmas/share-v3/ untouched. Do not resend existing email. 
