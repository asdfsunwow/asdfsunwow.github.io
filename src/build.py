"""src/*.src.html 에 쓰인 글자만 골라 글꼴을 넣고 완성본 HTML을 만든다.
사용: python3 src/build.py   (필요: pip install fonttools brotli)"""
import base64, html, io, re, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
PRE = Path.home() / ".local/share/fonts/pretendard"
LIB = Path.home() / "Library/Fonts"
SANS = [(400, PRE/"Pretendard-Regular.ttf"), (500, PRE/"Pretendard-Medium.ttf"),
        (600, PRE/"Pretendard-SemiBold.ttf"), (700, PRE/"Pretendard-Bold.ttf")]
SERIF = [(700, LIB/"NotoSerifCJKkr-Bold.otf")]

def face(family, weight, path, chars):
    o = subset.Options(); o.flavor = "woff2"; o.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "tnum"]
    o.name_IDs = [0, 1, 2, 13, 14]; o.hinting = False
    f = TTFont(path); s = subset.Subsetter(o); s.populate(text=chars); s.subset(f)
    b = io.BytesIO(); f.flavor = "woff2"; f.save(b)
    d = base64.b64encode(b.getvalue()).decode()
    return (f'@font-face{{font-family:"{family}";font-weight:{weight};font-display:swap;'
            f'src:url(data:font/woff2;base64,{d}) format("woff2")}}')

def build(src, dst, fonts):
    t = (HERE/src).read_text(encoding="utf8")
    chars = "".join(sorted(set(html.unescape(re.sub(r"<style.*?</style>|<script.*?</script>", "", t, flags=re.S)))
                    | set(map(chr, range(32, 127)))))
    css = "\n".join(face(fam, w, p, chars) for fam, lst in fonts for w, p in lst)
    assert "/*__FONTS__*/" in t
    (OUT/dst).write_text(t.replace("/*__FONTS__*/", css), encoding="utf8")
    print(dst, f"{(OUT/dst).stat().st_size/1024:.0f} KB")

if (HERE/"index.src.html").exists(): build("index.src.html", "index.html", [("YK Sans", SANS), ("YK Serif", SERIF)])
if (HERE/"springlabs.src.html").exists(): build("springlabs.src.html", "springlabs.html", [("SL Sans", SANS)])
