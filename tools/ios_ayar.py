"""`npx cap add ios` sonrası Xcode projesini ayarlar: yalnız iPhone, yalnız yan ekran, ikon, açılış, sürüm.
Kullanım: python3 tools/ios_ayar.py <sürüm> <derleme no>"""
import plistlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "ios" / "App"
version, build = sys.argv[1], sys.argv[2]

f = APP / "App" / "Info.plist"
p = plistlib.loads(f.read_bytes())
p["CFBundleDisplayName"] = "Hoptos"
p["CFBundleLocalizations"] = ["en", "tr", "de", "es", "pt-BR"]
p["ITSAppUsesNonExemptEncryption"] = False
p["LSApplicationCategoryType"] = "public.app-category.action-games"
p["UIRequiresFullScreen"] = True
p["UIStatusBarHidden"] = True
p["UIViewControllerBasedStatusBarAppearance"] = False
p["UIRequiredDeviceCapabilities"] = ["arm64"]
p["UISupportedInterfaceOrientations"] = ["UIInterfaceOrientationLandscapeRight", "UIInterfaceOrientationLandscapeLeft"]
p.pop("UISupportedInterfaceOrientations~ipad", None)
f.write_bytes(plistlib.dumps(p))


def sub(path, pairs):
    s = path.read_text("utf-8")
    for a, b in pairs:
        s, n = re.subn(a, b, s)
        if not n:
            sys.exit(f"{path.name}: bulunamadı: {a}")
    path.write_text(s, "utf-8")


sub(APP / "App.xcodeproj" / "project.pbxproj", [
    (r"MARKETING_VERSION = [^;]*;", f"MARKETING_VERSION = {version};"),
    (r"CURRENT_PROJECT_VERSION = [^;]*;", f"CURRENT_PROJECT_VERSION = {build};"),
    (r'TARGETED_DEVICE_FAMILY = "1,2";', "TARGETED_DEVICE_FAMILY = 1;"),
    (r"IPHONEOS_DEPLOYMENT_TARGET = [^;]*;", "IPHONEOS_DEPLOYMENT_TARGET = 16.0;"),
    # Game Center izni
    (r"(\n\s*)(INFOPLIST_FILE = App/Info.plist;)", r"\1CODE_SIGN_ENTITLEMENTS = App/App.entitlements;\1\2"),
])
(APP / "App" / "App.entitlements").write_bytes(plistlib.dumps({"com.apple.developer.game-center": True}))
# Pencere ve dünya sıralaması eklentisi (Game Center)
shutil.copy(ROOT / "ios-assets" / "SceneDelegate.swift", APP / "App" / "SceneDelegate.swift")
# Yeni Xcode iOS 15'in altını kabul etmiyor; Capacitor parçaları 14.0 ile geldiği için onlar da 16.0'a çekilir
sub(APP / "Podfile", [
    (r"platform :ios, '[0-9.]*'", "platform :ios, '16.0'"),
    (r"( *)assertDeploymentTarget\(installer\)\n", r"""\1assertDeploymentTarget(installer)
\1installer.pods_project.targets.each do |t|
\1  t.build_configurations.each { |c| c.build_settings['IPHONEOS_DEPLOYMENT_TARGET'] = '16.0' }
\1end
\1installer.pods_project.build_configurations.each { |c| c.build_settings['IPHONEOS_DEPLOYMENT_TARGET'] = '16.0' }
"""),
])

art = APP / "App" / "Assets.xcassets"
shutil.copy(ROOT / "ios-assets" / "icon-1024.png", art / "AppIcon.appiconset" / "AppIcon-512@2x.png")
for old in (art / "Splash.imageset").glob("*.png"):
    shutil.copy(ROOT / "ios-assets" / "splash.png", old)
print("Hoptos iOS", version, build, "hazır")
