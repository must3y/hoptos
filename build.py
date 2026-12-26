"""src/ içindeki parçaları tek index.html dosyasında birleştirir: python3 build.py
Mağaza uygulamasına girecek dosyalar için: python3 build.py --www (www/ klasörünü hazırlar)"""
import json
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
(ROOT / "index.html").write_text(page, "utf-8")
print("index.html", len(page))

if "--www" in sys.argv:
    out = ROOT / "www"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir()
    for f in ["index.html", "three.module.min.js", "icon.png", "manifest.webmanifest"]:
        shutil.copy(ROOT / f, out / f)
    shutil.copytree(ROOT / "fonts", out / "fonts")
    print("www/", sum(f.stat().st_size for f in out.rglob("*") if f.is_file()) // 1024, "KB")
