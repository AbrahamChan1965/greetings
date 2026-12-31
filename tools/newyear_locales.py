#!/usr/bin/env python3
"""Edit one language of the letter and rebuild the synchronized web copies."""

import argparse
import base64
import hashlib
import html
import json
from pathlib import Path
import re
from shutil import which
import subprocess
from tempfile import TemporaryDirectory


SITE = Path(__file__).resolve().parent.parent / "newyear-2027"
DATA = SITE / "letter-locales.json"
COVER_ART = Path("assets/coastal-dawn-cover.jpg")
LOCALES = {"zh": "zh-Hant", "sc": "zh-Hans", "en": "en"}
DEPLOYMENT = "https://greetings.wordnspirit.com/newyear-2027/"
COVER_FIELDS = ("title", "sender", "greeting", "verse")
SECTIONS = (
    "salutation", "opening", "theme-2026", "community", "ministry", "setback",
    "rebuilding", "theme-2027", "outlook", "thanks", "signature",
)


def generated(content, label, value, before, after):
    start = before + " " + label + " START " + after
    stop = before + " " + label + " END " + after
    a, separator, rest = content.partition(start)
    _, end, b = rest.partition(stop)
    if not separator or not end:
        raise ValueError(f"Missing {label} build markers")
    return a + start + "\n" + value + "\n" + stop + b


def validate(data):
    fields = {"cover": COVER_FIELDS, "share": ("subject", "invitation"), "letter": SECTIONS}
    if set(data) != set(fields):
        raise ValueError("Expected cover, share, and letter sections")
    for group, keys in fields.items():
        if set(data[group]) != set(keys):
            raise ValueError(f"Unexpected or missing fields in {group}")
        for key in keys:
            translations = data[group][key]
            if set(translations) != set(LOCALES):
                raise ValueError(f"{group}.{key} requires zh, sc and en")
            if not all(isinstance(t, str) and t.strip() for t in translations.values()):
                raise ValueError(f"{group}.{key} contains an empty or invalid translation")


def json_script(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def embedded(path, mime):
    encoded = base64.b64encode(path.read_bytes()).decode()
    return f"data:{mime};base64,{encoded}"


def image_path(data, lang, portrait=False):
    asset = SITE / COVER_ART
    fonts = [SITE / f"book/media-{i}.woff2" for i in range(3)]
    digest = hashlib.sha256()
    phrases = [data["cover"][key][lang] for key in COVER_FIELDS]
    digest.update(json_script(phrases).encode())
    digest.update(b"coastal-portrait-v1" if portrait else b"coastal-landscape-v2")
    for path in [asset, *fonts]:
        digest.update(path.read_bytes())
    postfix = "wechat" if portrait else lang
    return Path(f"assets/share-{postfix}-{digest.hexdigest()[:10]}.jpg")


def cover_markup(data, lang):
    words = {key: html.escape(data["cover"][key][lang]) for key in COVER_FIELDS}
    return (
        f'<div class="{lang}"><h1>{words["title"]}</h1>'
        f'<p class="sender">{words["sender"]}</p>'
        f'<p class="greeting">{words["greeting"]}</p>'
        f'<p class="verse">{words["verse"]}</p></div>'
    )


def share_markup(data, lang, url, image, width, height):
    title = html.escape(data["share"]["subject"][lang], quote=True)
    summary = html.escape(data["share"]["invitation"][lang], quote=True)
    alt = html.escape(" · ".join(data["cover"][key][lang] for key in COVER_FIELDS[:3]), quote=True)
    values = {
        "og:title":title, "og:description":summary, "og:type":"website", "og:url":url,
        "og:image":DEPLOYMENT + image.as_posix(), "og:image:width":str(width),
        "og:image:height":str(height), "og:image:alt":alt,
        "og:locale":{"zh":"zh_TW","sc":"zh_CN","en":"en_US"}[lang],
        "twitter:card":"summary_large_image", "twitter:title":title,
        "twitter:description":summary, "twitter:image":DEPLOYMENT + image.as_posix(),
        "twitter:image:alt":alt,
    }
    return "\n".join(
        f'<meta {"name" if key.startswith("twitter:") else "property"}="{key}" content="{value}">'
        for key, value in values.items()
    )


def share_page(data, lang, is_wechat=False):
    suffix = "wechat" if is_wechat else lang
    target = "index.html" + ("" if lang == "zh" else f"?lang={lang}")
    title = html.escape(data["share"]["subject"][lang])
    introduction = html.escape(data["share"]["invitation"][lang])
    image = image_path(data, lang, is_wechat)
    width, height = (768, 1024) if is_wechat else (1200, 630)
    tags = share_markup(data, lang, f"{DEPLOYMENT}share-{suffix}.html", image, width, height)
    if is_wechat:
        next_step = (
            f'<body style="margin:0;background:#f59a1e;text-align:center;font-family:serif">'
            f'<a href="{target}"><img src="{image.as_posix()}" alt="{title}" '
            'style="width:100%;max-width:540px;display:block;margin:auto"></a>'
            f'<p style="color:#611a10;padding:16px">{introduction}</p></body>'
        )
    else:
        next_step = (f'<meta http-equiv="refresh" content="0;url={target}">'
                     f'<body><p>{introduction}</p><a href="{target}">{title}</a></body>')
    return (f'<!doctype html>\n<html lang="{LOCALES[lang]}">\n'
            '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{title}</title>\n{tags}\n{next_step}\n</html>\n')


def page_outputs(data):
    covers = "\n".join(cover_markup(data, lang) for lang in LOCALES)
    mail = {
        lang: {field: unit[lang] for field, unit in data["share"].items()}
        | {"salutation": data["letter"]["salutation"][lang]}
        for lang in LOCALES
    }
    letters = [
        [""] + [html.escape(data["letter"][key][lang]).replace("\n", "<br>")
                for key in SECTIONS]
        for lang in LOCALES
    ]
    default_meta = share_markup(data, "zh", DEPLOYMENT, image_path(data, "zh"), 1200, 630)

    for path in [SITE / "index.html", SITE / "book/index.html"]:
        current = path.read_text()
        current = generated(current, "META", default_meta, "<!--", "-->")
        art = (embedded(SITE / COVER_ART, "image/jpeg") if path.parent == SITE
               else f"../{COVER_ART.as_posix()}")
        art_tag = f'<img alt="" src="{art}" width="912" height="1368">'
        current = generated(current, "ART", art_tag, "<!--", "-->")
        current = generated(current, "COVER", covers, "<!--", "-->")
        current = generated(current, "SHARE", f"const newYearShare = {json_script(mail)};", "/*", "*/")
        current = generated(current, "LETTER", f"const letters={json_script(letters)};", "/*", "*/")
        yield path, current
    for lang in LOCALES:
        yield SITE / f"share-{lang}.html", share_page(data, lang)
    yield SITE / "share-wechat.html", share_page(data, "zh", is_wechat=True)


def render_share_image(data, lang, portrait, path):
    browser = which("chromium") or which("google-chrome")
    node = which("node")
    if not browser or not node:
        raise RuntimeError("Chromium, Node.js and Playwright are needed when cover text changes")
    width, height = (768, 1024) if portrait else (1200, 630)
    artwork = embedded(SITE / COVER_ART, "image/jpeg")
    faces = "".join(
        f'@font-face{{font-family:{name};src:url("{embedded(SITE / f"book/media-{i}.woff2", "font/woff2")}")}}'
        for i, name in enumerate(("Iansui", "Kalam", "Wenkai"))
    )
    font = {
        "zh": '"Noto Serif CJK TC",Iansui,serif',
        "sc": '"Noto Serif CJK SC",Wenkai,serif',
        "en": 'Georgia,Kalam,serif',
    }[lang]
    if portrait:
        geometry = """
main { background:#f8dcc3; }
.artwork { inset:0; background-size:cover; background-position:center 60%; }
.copy { position:relative; top:7%; left:11%; width:82%; }
h1 { font-size:80px; }
.sender { font-size:30px; }
.greeting { font-size:47px; }
"""
    else:
        geometry = """
main { background:linear-gradient(110deg,#fce9d4,#f6d3b1); }
.artwork {
  left:46%; right:0; top:0; bottom:0; background-size:cover;
  background-position:center 79%; mask-image:linear-gradient(to right,transparent,#000 18%);
}
.copy { position:absolute; left:6%; width:44%; top:50%; transform:translateY(-50%); }
h1 { font-size:68px; }
.sender { font-size:27px; text-wrap:balance; }
html[lang=en] .sender { font-size:24px; }
.greeting { font-size:39px; }
"""
    markup = f"""<!doctype html><html lang="{LOCALES[lang]}"><meta charset=utf-8>
<style>
{faces}
*{{box-sizing:border-box}}
body{{margin:0}}
main{{width:{width}px;height:{height}px;position:relative;overflow:hidden;font-family:{font};color:#244651}}
.artwork{{position:absolute;background-image:url("{artwork}");background-repeat:no-repeat}}
h1,p{{margin:0}}h1{{font-weight:700;line-height:1.13;letter-spacing:.06em}}
html[lang=en] h1{{letter-spacing:-.02em}}
.sender{{line-height:1.3;margin-top:23px}}
.greeting{{line-height:1.18;color:#834d2d;font-weight:600;margin-top:6px}}
.verse{{display:none}}
{geometry}
</style><main><div class="artwork"></div><div class="copy">{cover_markup(data,lang)}</div></main></html>"""
    with TemporaryDirectory(dir=SITE / "assets") as folder:
        temporary = Path(folder)
        source = temporary / "card.html"
        source.write_text(markup)
        jpg = temporary / "card.jpg"
        helper = Path(__file__).with_name("newyear_render_card.cjs")
        subprocess.run([node, str(helper), str(source), str(jpg), str(width), str(height), browser],
                       check=True, timeout=40)
        jpg.replace(path)


def editable_content(data, key):
    group, sep, field = key.partition(".")
    if not sep or group not in data or field not in data[group]:
        raise ValueError("Choose a field from letter-locales.json, such as letter.theme-2027")
    return data[group][field]


def translate(value, locale, models):
    import ctranslate2
    import sentencepiece
    from opencc import OpenCC

    def run(source, pair):
        package = models / f"translate-{pair}-1_9"
        tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(package / "sentencepiece.model"))
        engine = ctranslate2.Translator(str(package / "model"), device="cpu", inter_threads=1, intra_threads=2)
        lines = source.split("\n")
        encoded = [tokenizer.encode(line, out_type=str) for line in lines if line]
        if any(len(line) > 350 for line in encoded):
            raise ValueError("Split this passage into lines of at most 350 tokens before translating")
        results = iter(engine.translate_batch(encoded, beam_size=5, max_decoding_length=600))
        translations = []
        for line in lines:
            result = tokenizer.decode(next(results).hypotheses[0]) if line else ""
            translations.append(result.replace("▁", " ").strip())
        if any(line and not translated for line, translated in zip(lines, translations)):
            raise ValueError("The local model returned an empty translation")
        return "\n".join(translations)

    if locale == "en":
        simplified = run(value, "en_zh")
        return {"en": value, "sc": simplified, "zh": OpenCC("s2t").convert(simplified)}
    simplified = value if locale == "sc" else OpenCC("t2s").convert(value)
    traditional = value if locale == "zh" else OpenCC("s2t").convert(simplified)
    return {"zh": traditional, "sc": simplified, "en": run(simplified, "zh_en")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify each generated file")
    parser.add_argument("--edit", metavar="GROUP.FIELD")
    parser.add_argument("--from", dest="source", choices=LOCALES)
    parser.add_argument("--text-file", type=Path)
    parser.add_argument("--models", type=Path, default=Path.home() / ".cache/newyear-letter-models")
    args = parser.parse_args()
    editing = any((args.edit, args.source, args.text_file))
    if editing and (args.check or not all((args.edit, args.source, args.text_file))):
        parser.error("an edit requires --edit, --from and --text-file together")
    data = json.loads(DATA.read_text())
    validate(data)
    if editing:
        target = editable_content(data, args.edit)
        text = args.text_file.read_text().strip()
        if not text:
            parser.error("the new text is empty")
        target.update(translate(text, args.source, args.models))
        validate(data)

    stale = []
    for lang,portrait in [(key, False) for key in LOCALES] + [("zh", True)]:
        image = SITE / image_path(data, lang, portrait)
        if image.is_file():
            continue
        if args.check:
            stale.append(image)
        else:
            render_share_image(data, lang, portrait, image)
    outputs = list(page_outputs(data))
    if args.check:
        stale.extend(path for path, value in outputs if path.read_text() != value)
        if stale:
            raise SystemExit("Run tools/newyear_locales.py to sync: " + ", ".join(str(p.relative_to(SITE)) for p in stale))
        print("All three languages and their sharing pages are synchronized.")
        return
    if editing:
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    for path, value in outputs:
        path.write_text(value)
    if editing:
        print(f"Updated {args.edit} from {args.source}; the other two languages and web files were rebuilt.")


if __name__ == "__main__":
    main()
