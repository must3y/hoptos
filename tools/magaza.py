"""App Store sayfasını store/metin.json ve store/iphone69 görüntüleriyle doldurur. Codemagic'te çalışır.
Yalnızca taslak sürümü düzenler; incelemeye göndermez. Anahtar bilgileri Codemagic'in verdiği ortam değişkenlerinden gelir."""
import base64
import hashlib
import io
import json
import os
import re
import sys
import time
from pathlib import Path

import jwt
import requests
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.appstoreconnect.apple.com/v1"
BUNDLE = json.loads((ROOT / "capacitor.config.json").read_text())["appId"]
VERSION = json.loads((ROOT / "package.json").read_text())["version"]
META = json.loads((ROOT / "store" / "metin.json").read_text("utf-8"))
# 6.9 ve 6.3 inç ekranlar (en, boy)
SIZES = {"APP_IPHONE_67": (2868, 1320), "APP_IPHONE_61": (2622, 1206)}
EDIT = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"}
problems = []


def private_key():
    """Codemagic anahtarı düz metin, "@file:yol", "@env:AD", kaçışlı satır ya da yalnız gövde olarak verebilir."""
    k = os.environ["APP_STORE_CONNECT_PRIVATE_KEY"].strip().strip("\"'")
    if k.startswith("@file:"):
        k = Path(k[6:]).expanduser().read_text("utf-8")
    elif k.startswith("@env:"):
        k = os.environ[k[5:]]
    k = k.replace("\\n", "\n").replace("\r", "").strip()
    raw = "".join(re.sub(r"-----[A-Z ]+-----", "", k).split())
    if not raw.startswith("M"):  # gövde bir kez daha base64 ile sarılmışsa aç
        inner = base64.b64decode(raw).decode("utf-8", "ignore")
        raw = "".join(re.sub(r"-----[A-Z ]+-----", "", inner).split())
    return "-----BEGIN PRIVATE KEY-----\n" + "\n".join(raw[i:i + 64] for i in range(0, len(raw), 64)) + "\n-----END PRIVATE KEY-----\n"


def token():
    now = int(time.time())
    return jwt.encode({"iss": os.environ["APP_STORE_CONNECT_ISSUER_ID"], "iat": now, "exp": now + 900, "aud": "appstoreconnect-v1"},
                      private_key(), algorithm="ES256",
                      headers={"kid": os.environ["APP_STORE_CONNECT_KEY_IDENTIFIER"]})


def call(method, path, data=None, params=None):
    for i in range(4):
        r = requests.request(method, API + path, json=data, params=params, timeout=60, headers={"Authorization": "Bearer " + token()})
        if r.status_code != 429 and r.status_code < 500:
            break
        time.sleep(3 * (i + 1))
    if r.status_code >= 400:
        try:
            why = "; ".join(e.get("detail") or e.get("title", "") for e in r.json()["errors"])
        except Exception:
            why = r.text[:300]
        raise RuntimeError(f"{method} {path}: {r.status_code} {why}")
    return r.json() if r.content else {}


def body(kind, attributes=None, id=None, **rel):
    d = {"type": kind}
    if id:
        d["id"] = id
    if attributes:
        d["attributes"] = attributes
    if rel:
        d["relationships"] = {k: {"data": {"type": t, "id": i}} for k, (t, i) in rel.items()}
    return {"data": d}


def attempt(name, fn):
    try:
        fn()
        print("tamam ", name, flush=True)
    except Exception as e:
        problems.append(name)
        print("OLMADI", name, "->", e, flush=True)


def upsert(kind, have, loc, attributes, parent):
    if loc in have:
        call("PATCH", f"/{kind}/{have[loc]}", body(kind, attributes, have[loc]))
        return have[loc]
    try:
        return call("POST", f"/{kind}", body(kind, {"locale": loc, **attributes}, **parent))["data"]["id"]
    except RuntimeError:  # Apple dili kendisi açmış olabilir: listeyi yenile, varsa güncelle
        (rel, (ptype, pid)), = parent.items()
        now = {x["attributes"]["locale"]: x["id"] for x in call("GET", f"/{ptype}/{pid}/{kind}", params={"limit": 50})["data"]}
        if loc not in now:
            raise
        call("PATCH", f"/{kind}/{now[loc]}", body(kind, attributes, now[loc]))
        return now[loc]


def shots(loc_id, lang):
    files = sorted((ROOT / "store" / "iphone69" / lang).glob("*.jpg"))
    sets = {s["attributes"]["screenshotDisplayType"]: s["id"] for s in call("GET", f"/appStoreVersionLocalizations/{loc_id}/appScreenshotSets")["data"]}
    for kind, size in SIZES.items():
        sid = sets.get(kind) or call("POST", "/appScreenshotSets", body("appScreenshotSets", {"screenshotDisplayType": kind}, appStoreVersionLocalization=("appStoreVersionLocalizations", loc_id)))["data"]["id"]
        for old in call("GET", f"/appScreenshotSets/{sid}/appScreenshots")["data"]:
            call("DELETE", f"/appScreenshots/{old['id']}")
        ids = []
        for f in files:
            im = Image.open(f).convert("RGB")
            raw = f.read_bytes()
            if im.size != size:
                b = io.BytesIO()
                im.resize(size, Image.LANCZOS).save(b, "JPEG", quality=92)
                raw = b.getvalue()
            shot = call("POST", "/appScreenshots", body("appScreenshots", {"fileName": f.name, "fileSize": len(raw)}, appScreenshotSet=("appScreenshotSets", sid)))["data"]
            for op in shot["attributes"]["uploadOperations"]:
                r = requests.request(op["method"], op["url"], data=raw[op["offset"]:op["offset"] + op["length"]], headers={h["name"]: h["value"] for h in op["requestHeaders"]}, timeout=120)
                r.raise_for_status()
            call("PATCH", f"/appScreenshots/{shot['id']}", body("appScreenshots", {"uploaded": True, "sourceFileChecksum": hashlib.md5(raw).hexdigest()}, shot["id"]))
            ids.append(shot["id"])
        call("PATCH", f"/appScreenshotSets/{sid}/relationships/appScreenshots", {"data": [{"type": "appScreenshots", "id": i} for i in ids]})


def main():
    apps = [a for a in call("GET", "/apps", params={"filter[bundleId]": BUNDLE})["data"] if a["attributes"]["bundleId"] == BUNDLE]
    if not apps:
        sys.exit(f"App Store Connect'te {BUNDLE} uygulaması yok. Önce New App ile oluştur.")
    app = apps[0]["id"]
    vs = [v for v in call("GET", f"/apps/{app}/appStoreVersions", params={"filter[platform]": "IOS"})["data"] if v["attributes"]["appStoreState"] in EDIT]
    if vs:
        ver = vs[0]["id"]
        attempt("sürüm " + VERSION, lambda: call("PATCH", f"/appStoreVersions/{ver}", body("appStoreVersions", {"versionString": VERSION}, ver)))
    else:
        ver = call("POST", "/appStoreVersions", body("appStoreVersions", {"platform": "IOS", "versionString": VERSION}, app=("apps", app)))["data"]["id"]
    infos = call("GET", f"/apps/{app}/appInfos")["data"]
    info = next((i for i in infos if (i["attributes"].get("state") or i["attributes"].get("appStoreState")) in EDIT), infos[0])["id"]
    attempt("kategori: Oyunlar / Aksiyon, Macera", lambda: call("PATCH", f"/appInfos/{info}", body("appInfos", id=info, primaryCategory=("appCategories", "GAMES"), primarySubcategoryOne=("appCategories", "GAMES_ACTION"), primarySubcategoryTwo=("appCategories", "GAMES_ADVENTURE"))))
    have_v = {x["attributes"]["locale"]: x["id"] for x in call("GET", f"/appStoreVersions/{ver}/appStoreVersionLocalizations", params={"limit": 50})["data"]}
    have_i = {x["attributes"]["locale"]: x["id"] for x in call("GET", f"/appInfos/{info}/appInfoLocalizations", params={"limit": 50})["data"]}
    for loc, m in META.items():
        attempt(loc + " ad", lambda: upsert("appInfoLocalizations", have_i, loc, {k: m[k] for k in ("name", "subtitle", "privacyPolicyUrl")}, {"appInfo": ("appInfos", info)}))

        def texts():
            have_v[loc] = upsert("appStoreVersionLocalizations", have_v, loc, {k: m[k] for k in ("description", "keywords", "promotionalText", "supportUrl", "marketingUrl")}, {"appStoreVersion": ("appStoreVersions", ver)})

        attempt(loc + " metin", texts)
        if loc in have_v:
            attempt(loc + " görüntüler", lambda: shots(have_v[loc], m["gorsel"]))
    if problems:
        sys.exit("Eksik kalanlar: " + ", ".join(problems))
    print("Mağaza sayfası doldu. İncelemeye gönderme App Store Connect'ten elle yapılır.")


if __name__ == "__main__":
    main()
