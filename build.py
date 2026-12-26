"""src/ içindeki parçaları tek index.html dosyasında birleştirir: python3 build.py
Mağaza uygulamasına girecek dosyalar için: python3 build.py --www (www/ klasörünü hazırlar)"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
PARTS = ["1core.js", "1lang.js", "2models.js", "3data.js", "4sim.js", "5ui.js"]

page = (SRC / "0head.html").read_text("utf-8") + "".join((SRC / p).read_text("utf-8") for p in PARTS)
page += "</script>\n</body>\n</html>\n"
rows = [l.split("|") for l in (SRC / "diller.txt").read_text("utf-8").splitlines() if l.strip()]
table = ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows)
page = page.replace("const TXT = [];", "const TXT = [\n" + table + "\n];")


def app_page(p):
    """Mağaza sürümü: test araçları ve yalnız tarayıcıya ait parçalar pakete girmez.
    Apple 5.6 / 2.3.1: uygulamada ekranda görünmeyen, sonradan açılabilecek hiçbir şey olmamalı."""
    def cut(a, b, new="", keep_end=False):
        nonlocal p
        i = p.index(a)
        j = p.index(b, i) + (0 if keep_end else len(b))
        p = p[:i] + new + p[j:]
    cut("window.HOP = {", "\n")                                             # test araçları
    cut("let headless", "\n")
    for a, b in [("if (headless) return; ", ""), ("if (headless) return go(); ", ""),
                 ("(APP ? '' : `<div class=\"sl\"><b>${L('Tam ekran')}</b><button data-a=\"wide\">${document.fullscreenElement ? L('Çık') : L('Aç')}</button></div>`) + ", "''+ "),
                 ("if (PHONE) wide(true); ", ""),
                 ("if (SOFT) $('soft').classList.remove('hide'); ", "")]:
        assert a in p, a
        p = p.replace(a, b)
    cut("if (b.dataset.a === 'wide') {", " return } ")                       # tam ekran düğmesi
    cut("/* tam ekran: destekleyen", "\n"); cut("async function wide(on)", "\n")
    cut("/* tarayıcı ekran kartını", "\n"); cut("const GPU = (() =>", "\n")
    cut('<div id="soft"', "</div>")
    cut('<meta name="claude:search"', "\n"); cut('<meta name="mobile-web-app-capable"', "\n"); cut('<link rel="manifest"', "\n")
    for lang, msg in {"tr": "Uygulamayı kapatıp yeniden aç.", "en": "Close the app and open it again.", "de": "Schließe die App und öffne sie erneut.",
                      "es": "Cierra la app y ábrela de nuevo.", "pt": "Feche o app e abra de novo."}.items():
        head = re.search(rf"    {lang}: \['([^']+)', '[^']*', '[^']*', '[^']*', '([^']+)'\]", p)
        p = p.replace(head.group(0), f"    {lang}: ['{head.group(1)}', '{msg}', '{msg}', '', '{head.group(2)}']")
    p = "\n".join(l for l in p.split("\n") if not re.match(r'^\["(Bu tarayıcıda yok|Tarayıcın ekran|Tam ekran)', l))
    for bad in ["window.HOP", "headless", "claude", "location.search", "requestFullscreen", "fullscreenElement", "SOFT", "tarayıc", "Tarayıc", "browser", "cdn"]:
        assert bad not in p, "uygulama paketinde kalmamalı: " + bad
    links = set(re.findall(r"https?://[^\s'\"`<)]+", p)) - {"http://www.w3.org/2000/svg"}
    assert all(l.startswith("https://must3y.github.io/hoptos/$") for l in links), links
    return p


(ROOT / "index.html").write_text(page, "utf-8")
print("index.html", len(page))

if "--www" in sys.argv:
    out = ROOT / "www"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir()
    for f in ["three.module.min.js", "icon.png"]:
        shutil.copy(ROOT / f, out / f)
    (out / "index.html").write_text(app_page(page), "utf-8")
    shutil.copytree(ROOT / "fonts", out / "fonts")
    print("www/", sum(f.stat().st_size for f in out.rglob("*") if f.is_file()) // 1024, "KB")
