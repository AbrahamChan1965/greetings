"""Build the self-contained New Year sharing pages and mail templates."""

from email import policy
from email.message import EmailMessage
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PUBLIC = "https://greetings.wordnspirit.com/newyear-2027/"
ART = "share-v1/"

LANGUAGES = {
    "zh": {
        "lang": "zh-Hant", "locale": "zh_TW", "label": "繁體中文",
        "theme": "靠主的靈成事", "title": "2027 新年蒙恩！有一封家書送給您",
        "greeting": "親愛的家人、同工和同行天路的弟兄姊妹：",
        "message": "願您新年平安。邀請您打開家書，與我們一同感恩，帶著盼望迎接新的一年。",
        "open": "打開新年家書", "poster": "下載微信 QR 海報",
        "org": "基督燈台協會",
        "short": "2027 新年蒙恩！有一封家書送給您，請點開。",
    },
    "sc": {
        "lang": "zh-Hans", "locale": "zh_CN", "label": "简体中文",
        "theme": "靠主的灵成事", "title": "2027 新年蒙恩！有一封家书送给您",
        "greeting": "亲爱的家人、同工和同行天路的弟兄姊妹：",
        "message": "愿您新年平安。邀请您打开家书，与我们一同感恩，带着盼望迎接新的一年。",
        "open": "打开新年家书", "poster": "下载微信 QR 海报",
        "org": "基督灯台协会",
        "short": "2027 新年蒙恩！有一封家书送给您，请点开。",
    },
    "en": {
        "lang": "en", "locale": "en_US", "label": "English",
        "theme": "By the Spirit", "title": "Happy New Year 2027! A letter for you",
        "greeting": "Dear family, co-workers, and brothers and sisters on the heavenly road,",
        "message": "Grace and peace to you. Open our New Year letter and join us in giving thanks and looking ahead with hope.",
        "open": "Open the New Year letter", "poster": "Download the WeChat QR card",
        "org": "The Golden Lampstand Association",
        "short": "Happy New Year 2027! We’ve written you a letter. Open it here.",
    },
}

CHANNELS = {
    "social": ("WhatsApp · Facebook · Messenger · LINE", "wide", 1200, 630),
    "sms": ("SMS / iMessage", "square", 1000, 1000),
    "wechat": ("微信 / WeChat", "square", 1000, 1000),
    "letstalk": ("Letstalk", "square", 1000, 1000),
}

LANDING_CSS = """
*{box-sizing:border-box}
body{margin:0;background:#f8e3ce;color:#23434c;font:16px/1.55 system-ui,sans-serif}
main{width:min(100%,38rem);margin:auto;padding:1rem clamp(.8rem,5vw,2rem) 1.4rem;text-align:center}
.card{display:block;color:inherit;text-decoration:none}
img{display:block;width:min(100%,38svh);height:auto;aspect-ratio:9/16;margin:auto;border-radius:4px}
p{margin:.55rem auto;max-width:31rem;text-wrap:pretty}
.greeting{font-weight:600;margin-top:1rem}
.open{display:inline-block;margin:.35rem auto .5rem;padding:.6rem 1.3rem;border-radius:999px;background:#23434c;color:white;font-weight:600}
.download{color:#23434c;text-underline-offset:.2em}
a:focus-visible{outline:2px solid #23434c;outline-offset:4px}
@media (max-height:650px) and (orientation:portrait){img{width:min(100%,32svh)}}
@media (max-height:440px) and (orientation:landscape){img{width:min(100%,14rem)}}
""".strip()

KIT_CSS = """
*{box-sizing:border-box}
body{margin:0;background:#f8e3ce;color:#23434c;font:16px/1.5 system-ui,sans-serif}
main{width:min(100% - 2rem,57rem);margin:2rem auto 4rem}
h1,h2{font-family:Georgia,"Noto Serif CJK TC",serif;line-height:1.2}
header{display:grid;grid-template-columns:minmax(0,1fr) min(30%,12rem);gap:1.5rem;align-items:center;margin-bottom:2rem}
header img{width:100%;height:auto;border-radius:4px}
nav{display:flex;gap:.8rem;flex-wrap:wrap}
nav a,button{padding:.42rem .75rem;border-radius:4px;background:#23434c;color:#fff;border:0;font:inherit;cursor:pointer}
article{background:#fff9ef;border:1px solid #c8a98b;padding:clamp(.8rem,4vw,1.5rem);margin:1.25rem 0;border-radius:5px}
article p{margin:.45rem 0}h2{margin:.2rem 0 .65rem}
ul{padding-left:1.3rem}
li{margin:.6rem 0;overflow-wrap:anywhere}
li a{margin-right:.65rem}a{color:#23434c;text-underline-offset:.2em}
.copy{font-size:.85rem;margin:.25rem 0}
a:focus-visible,button:focus-visible{outline:2px solid #944d26;outline-offset:3px}
input{font:inherit;width:100%;margin-top:.5rem}
""".strip()


def share_path(channel, language):
    if channel == "social":
        return f"share-{language}.html"
    if channel == "wechat" and language == "zh":
        return "share-wechat.html"
    return f"share-{channel}-{language}.html"


def share_url(path):
    return PUBLIC + path.removesuffix(".html")


def letter_url(language):
    return PUBLIC + ("" if language == "zh" else f"?lang={language}")


def document(lang, head, body):
    return f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{head}
</head><body>{body}</body></html>
"""


def share_page(channel, language, strings):
    _, shape, width, height = CHANNELS[channel]
    canonical = share_url(share_path(channel, language))
    image = PUBLIC + ART + f"{shape}-{language}.jpg"
    icon = PUBLIC + ART + "icon.jpg"
    title = escape(strings["title"])
    description = escape(strings["greeting"] + " " + strings["message"])
    alt = escape(strings["theme"] + " · " + strings["title"])
    head = f"""<title>{title}</title>
<link rel="canonical" href="{canonical}">
<meta name="description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:site_name" content="{escape(strings['org'])}">
<meta property="og:locale" content="{strings['locale']}">
<meta property="og:image" content="{image}">
<meta property="og:image:secure_url" content="{image}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="{width}">
<meta property="og:image:height" content="{height}">
<meta property="og:image:alt" content="{alt}">
<meta name="twitter:card" content="{'summary_large_image' if shape == 'wide' else 'summary'}">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{alt}">
<link rel="icon" href="{icon}">
<link rel="apple-touch-icon" href="{icon}">
<style>{LANDING_CSS}</style>"""
    poster = (
        f'<p><a class="download" download href="{ART}wechat-{language}.jpg">{escape(strings["poster"])}</a></p>'
        if channel == "wechat" else ""
    )
    body = f"""<main>
<a class="card" href="{letter_url(language)}">
<img src="{ART}portrait-{language}.jpg" width="720" height="1280" alt="{alt}">
<span class="open">{escape(strings['open'])} →</span>
<p class="greeting">{escape(strings['greeting'])}</p>
<p>{escape(strings['message'])}</p></a>
{poster}
</main>"""
    return document(strings["lang"], head, body)


def email_page(language, strings, image):
    title = escape(strings["title"])
    anchor = letter_url(language)
    alt = escape(strings["theme"] + " · " + strings["title"])
    body = f"""<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f8e3ce;color:#23434c;">
<tr><td align="center" style="padding:18px 8px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#fff9ef;">
<tr><td><a href="{anchor}"><img src="{image}" width="600" alt="{alt}" style="display:block;width:100%;max-width:600px;height:auto;border:0;color:#23434c;font:20px Georgia,serif;"></a></td></tr>
<tr><td style="padding:21px 22px;color:#23434c;font:17px/1.55 Georgia,'Times New Roman',serif;">
<p style="margin:0 0 12px;font-weight:bold;">{escape(strings['greeting'])}</p>
<p style="margin:0 0 18px;">{escape(strings['message'])}</p>
<table role="presentation" cellpadding="0" cellspacing="0"><tr><td bgcolor="#23434c" style="padding:11px 17px;">
<a href="{anchor}" style="display:inline-block;color:#ffffff;text-decoration:none;font-weight:bold;">{escape(strings['open'])} →</a>
</td></tr></table>
<p style="margin:16px 0 0;font-size:14px;">{escape(strings['org'])}</p>
</td></tr></table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>"""
    return document(strings["lang"], f"<title>{title}</title>", body)


def kit_page():
    sections = []
    for language, strings in LANGUAGES.items():
        links = []
        for channel, (label, _, _, _) in CHANNELS.items():
            filename = share_path(channel, language)
            url = share_url(filename)
            fallback = strings["short"] + "\n" + url
            links.append(f"""<li><strong>{label}</strong><br>
<a href="{filename}">查看預覽頁</a>
<button class="copy" type="button" data-copy="{url}">複製網址</button>
<button class="copy" type="button" data-copy="{escape(fallback)}">複製短訊與網址</button></li>""")
        sections.append(f"""<article id="{language}"><h2 lang="{strings["lang"]}">{strings["label"]}</h2>
<p lang="{strings["lang"]}">{escape(strings["short"])}</p><ul>{''.join(links)}
<li><strong>Email</strong><br>
<a href="share-email-{language}.html">HTML 電郵卡片</a>
<a href="{ART}letter-{language}.eml" download>下載電郵範本</a>
<a href="{ART}letter-{language}.txt" download>純文字</a>
<button class="copy" type="button" data-copy="{escape(strings["title"])}">複製主旨</button></li>
</ul></article>""")
    head = f"""<title>2027 新年家書｜分享版本</title>
<meta name="robots" content="noindex">
<style>{KIT_CSS}</style>"""
    body = f"""<main><header><div><h1>2027 新年家書</h1>
<p>選擇收件人的語言，再複製適合平台的網址或開啟電郵範本。</p>
<nav aria-label="選擇語言"><a href="#zh">繁體</a><a href="#sc">简体</a><a href="#en">English</a></nav></div>
<img src="{ART}portrait-zh.jpg" width="720" height="1280" alt="海岸晨光封面"></header>
<p id="status" role="status"></p>
{''.join(sections)}</main>
<script>
document.addEventListener('click', async event => {{
  const button=event.target.closest('button[data-copy]');
  if(!button)return;
  try {{
    await navigator.clipboard.writeText(button.dataset.copy);
    document.getElementById('status').textContent='已複製';
    button.focus();
  }} catch {{
    const field=document.createElement('textarea');
    field.value=button.dataset.copy;
    field.setAttribute('aria-label','選取後複製');
    field.readOnly=true;
    button.parentElement.querySelector('textarea')?.remove();
    button.after(field);
    field.focus();
    field.select();
  }}
}});
</script>"""
    return document("zh-Hant", head, body)


def main():
    (ROOT / ART).mkdir(exist_ok=True)
    for language, strings in LANGUAGES.items():
        for channel in CHANNELS:
            (ROOT / share_path(channel, language)).write_text(share_page(channel, language, strings), encoding="utf-8")
        wide_image = f"wide-{language}.jpg"
        html = email_page(language, strings, PUBLIC + ART + wide_image)
        (ROOT / f"share-email-{language}.html").write_text(html, encoding="utf-8")
        plain = "\n\n".join((strings["title"], strings["greeting"], strings["message"], letter_url(language), strings["org"])) + "\n"
        (ROOT / ART / f"letter-{language}.txt").write_text(plain, encoding="utf-8")
        message = EmailMessage(policy=policy.SMTP)
        message["Subject"] = strings["title"]
        message["X-Unsent"] = "1"
        message.set_content(plain)
        content_id = f"gls-coastal-{language}@wordnspirit.com"
        message.add_alternative(email_page(language, strings, f"cid:{content_id}"), subtype="html")
        related = message.get_body(preferencelist=("html", "plain"))
        related.add_related((ROOT / ART / wide_image).read_bytes(), maintype="image", subtype="jpeg", cid=f"<{content_id}>")
        message.get_payload()[1].set_boundary(f"gls-newyear-2027-{language}-image")
        message.set_boundary(f"gls-newyear-2027-{language}")
        (ROOT / ART / f"letter-{language}.eml").write_bytes(message.as_bytes())
    (ROOT / "share-kit.html").write_text(kit_page(), encoding="utf-8")


if __name__ == "__main__":
    main()
