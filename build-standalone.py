"""Build the standalone website version of the workout page.

Reads fat-loss-plan.html (the artifact page), turns on in-page video playback
and backup export, wraps it in a full HTML document and writes
fat-loss-site/index.html, ready to upload to GitHub Pages or Netlify.
"""
from pathlib import Path

here = Path(__file__).parent
src = (here / "fat-loss-plan.html").read_text(encoding="utf-8")

flag = "const STANDALONE = false;"
assert src.count(flag) == 1, "STANDALONE flag not found exactly once"
src = src.replace(flag, "const STANDALONE = true;")

split_at = src.index('<div class="top">')
head, body = src[:split_at], src[split_at:]

page = (
    "<!doctype html>\n<html lang=\"zh-CN\">\n<head>\n"
    "<meta charset=\"utf-8\">\n"
    "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
    "<meta name=\"theme-color\" content=\"#14161b\">\n"
    "<meta name=\"apple-mobile-web-app-capable\" content=\"yes\">\n"
    "<meta name=\"mobile-web-app-capable\" content=\"yes\">\n"
    "<meta name=\"apple-mobile-web-app-status-bar-style\" content=\"black-translucent\">\n"
    "<meta name=\"apple-mobile-web-app-title\" content=\"减脂训练\">\n"
    "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
    "body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n"
    + head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
    + "</head>\n<body>\n" + body + "\n</body>\n</html>\n"
)

out = here / "fat-loss-site"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(page, encoding="utf-8")
print("wrote", out / "index.html", len(page), "bytes")
