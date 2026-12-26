"""İmza profilini derleme anında Apple'dan alır. Codemagic'te kayıtlı kopya eskiyse (yeni izin eklendiyse) derleme yine çalışır.
Anahtar bilgileri Codemagic'in verdiği ortam değişkenlerinden gelir."""
import json
import plistlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

NAME = "Hoptos App Store"
BUNDLE = json.loads((Path(__file__).resolve().parent.parent / "capacitor.config.json").read_text())["appId"]
NEED = "com.apple.developer.game-center"
NEW = Path.home() / "Library/Developer/Xcode/UserData/Provisioning Profiles"
DIRS = [NEW, Path.home() / "Library/MobileDevice/Provisioning Profiles"]


def info(path):
    raw = path.read_bytes()
    a, b = raw.find(b"<?xml"), raw.rfind(b"</plist>")
    try:
        return plistlib.loads(raw[a:b + 8]) if a >= 0 and b > a else {}
    except Exception:
        return {}


def rights(path):
    return info(path).get("Entitlements", {})


def ours(path):
    return rights(path).get("application-identifier", "").split(".", 1)[-1] == BUNDLE


with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["app-store-connect", "profiles", "list", "--type", "IOS_APP_STORE", "--state", "ACTIVE",
                    "--name", NAME, "--profiles-dir", tmp, "--save"], check=True)
    found = [p for p in Path(tmp).glob("*.mobileprovision") if ours(p) and rights(p).get(NEED)]
    if not found:
        sys.exit(f"=== HATANIN SEBEBI ===\nApple'daki '{NAME}' profilinde Game Center izni yok ya da profil bulunamadı.")
    best = max(found, key=lambda p: info(p)["CreationDate"])
    for d in DIRS:
        for p in d.glob("*.mobileprovision"):
            if ours(p):
                p.unlink()
                print("eski profil kaldırıldı:", p.name)
    NEW.mkdir(parents=True, exist_ok=True)
    target = NEW / (info(best)["UUID"] + ".mobileprovision")
    shutil.copy(best, target)
    print("yeni profil:", target.name, "| Game Center izni var")
