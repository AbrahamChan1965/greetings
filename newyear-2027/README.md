# 2027 新年家書

同一頁的繁中、簡中、英文分別使用預設網址、`?lang=sc`、`?lang=en`。在封面切換語言後，「電郵寄送」會起草同語的主旨和邀請。「複製分享連結」會複製同語預覽入口。三個 `share-*.html` 提供不同的分享縮圖，再進入同一個 `index.html` 的對應語言。公開前應整個部署 `newyear-2027/`，包含 `assets/` 和 `book/`。分享預覽的網址以 `tools/newyear_locales.py` 裡的 `DEPLOYMENT` 為準。

## 封面

元旦試看版採用「海岸晨光」。三語共用相同的圖像，問安語和縮圖各自出字。紅梅圖檔 `assets/plum-cover.jpg` 保留作農曆新年素材，紅梅家書的現成版本見提交 `8e9dfaa`。

## 從任何一種語言改稿

`letter-locales.json` 按段落保存三語。不要在兩份 HTML 中分別改正文。使用下面的指令，從新稿所用的語言更新一個段落。工具會在本機翻譯另外兩語，重建獨立版、翻頁版和分享頁。封面文字變動時也會重出對應的分享縮圖。

```sh
python tools/newyear_locales.py --edit letter.theme-2027 --from en --text-file /path/to/revision.txt
python tools/newyear_locales.py --check
```

`--from` 接受 `zh`（繁中）、`sc`（簡中）、`en`。同一指令也接受 `cover.sender` 或 `share.invitation` 等欄位。詞意需要微調時，可在同一份 JSON 檢閱三語，再執行 `python tools/newyear_locales.py` 重建。經文、人名、數字和歷史細節以已核定文字為準。機器翻譯的改稿在寄送前集中審一次即可。

### 安裝本機翻譯

```sh
python -m pip install -r tools/newyear-translation-requirements.txt
mkdir -p "$HOME/.cache/newyear-letter-models"
curl -fL https://argos-net.com/v1/translate-zh_en-1_9.argosmodel -o /tmp/newyear-zh-en.argosmodel
curl -fL https://argos-net.com/v1/translate-en_zh-1_9.argosmodel -o /tmp/newyear-en-zh.argosmodel
unzip -q /tmp/newyear-zh-en.argosmodel -d "$HOME/.cache/newyear-letter-models"
unzip -q /tmp/newyear-en-zh.argosmodel -d "$HOME/.cache/newyear-letter-models"
```

模型只在初次安裝時下載。翻譯不會上傳家書。若要重新繪製分享縮圖，請備妥 Chromium 與 Node.js，並執行 `npm install --no-save playwright`。
