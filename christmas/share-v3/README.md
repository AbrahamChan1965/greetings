# Christmas SMS share V3 — isolated preview
2026-12-24 (Eastern). Abe requests a no-crop messaging thumbnail and explicitly forbids changes to the 6,000+ already-mailed links and recipient experience.

**Additive only:** `/christmas/share-v3/` is a small HTTP 200 HTML page with static OG/Twitter metadata and versioned JPEG (1731 × 909, 64,622 bytes). For real browsers, top-level JavaScript navigates directly to `/christmas/`; when JS is disabled, the visible fallback opens exactly the same URL. Do not use a server 3xx/meta-refresh: Apple previews do not run JS and require direct metadata. Other clients may behave differently, including preview caching; real-device test required.

Protected original files at base a2e51f104a5b1c06c8b76173e2563566b5de1613:
- christmas/index.html d6cfd14376eb19ba7c42473093174f2393f47150 (2,627,540 bytes)
- christmas/stillwater-iXa1yXr6iak.mp3 ecf409754e21ad70006fc6a1c6d6c2bcf318559f
- original poster and v2 remain untouched.
Never modify these, home page, Thanksgiving page, DNS, Brevo, existing links, music, envelope controls or film link. No resend.

Apple TN3156: https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages.md
Acceptance before production: verify PR only adds files within christmas/share-v3; confirm public original route and exact original assets unaffected; test preview URL on actual iPhone Messages (new URL, fresh conversation if possible) and Android Messages, compare wide, square and compact crop, and tap to confirm exact original envelope opens; check both Chinese/English letter, music control and film link unchanged. Thumbnail image is a distinct sharing design preserving title, star, cross, church, trees and snow with wide safety margins. No universal crop guarantee. No production merge/deploy in this branch. Muse owns production deploy, after Abe's approval; do not duplicate or send external emails.
