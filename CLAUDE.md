# Hoptos: çalışma notları

- Özgün bir oyun: ad, karakterler, haritalar, görünüm ve müzik bu projeye ait. Başka oyunların adını, karakterini, görselini ya da müziğini ekleme.
- Kaynak `src/` içinde. `index.html` build çıktısıdır, elle düzenleme. Her değişiklikten sonra `python3 build.py`, ikisini birlikte commit et.
- Parçalar aynı modülde sırayla birleşir: 0head (HTML/CSS), 1core (motor, haritalar), 1lang (dil), 2models (modeller), 3data (ses, silah, eşya, görev), 4sim (oyun), 5ui (arayüz, çizim).
- Metinler Türkçe yazılır ve `L('...')` ile gösterilir. Yeni metin için `src/diller.txt` dosyasına satır ekle: TR|EN|DE|ES|PT.
- İçerik global olsun: Türkiye'ye özel ad kullanma.
- Kayıt anahtarı `hoptos1` (localStorage). Eski kayıtlar açılmaya devam etmeli.
- Oyun telefonda hep yan oynanır. Dik tutulan telefonda `#app.rot` alanı 90 derece döner, dokunuşlar `spot(e)` ile çevrilir. Ekran ölçüleri için vw/vh yerine cqw/cqh ve `@container` kullan. Mağaza paketinde yönü landscape kilitle.
- Patrondan sonra `openGate()`: kapı geçit olur, kısa mola (`G.calm`) sonrası gece başlar, oyuncu istediği an geçer. Son haritada ve günün turunda geçit zafer ekranına çıkar (`G.nx`). "Geceye devam" düğmesi yok.
- Gece dengesi: `tests/gece.py` otomatik oyuncuyu ölene kadar gecede tutar; hedef yükseltmesiz 1-3 dakika. Vuruş artışı `nightDm()`, can artışı `hpT()`.
- Tos sırasında ekran dondurma (`hstop`) kullanma: telefonda takılma gibi görünüyor. Titreşim atılım başına bir kez.
- Tur türleri: yolculuk (4 harita, `G.j`, `G.stage`) ve seçilen haritadan başlama (`G.full` false). Yolculuk kaydı `save.run`, her haritanın başında yazılır.
- `main` dalı GitHub Pages ile yayınlanır.
- iPhone paketi: Capacitor 8 + Codemagic (`codemagic.yaml`). `python3 build.py --www` uygulamaya girecek dosyaları hazırlar, `tools/ios_ayar.py` Xcode projesini ayarlar (yalnız iPhone, yalnız yan ekran). `ios/` klasörü depoya girmez. Sürüm `package.json` içindeki "version".
- Capacitor 8.5'in altına inme: Xcode 27 ile derlenen uygulama UIScene olmadan iOS 27'de açılışta kapanır. En düşük iOS sürümü 16.0, `tools/ios_ayar.py` tüm parçalara uygular.
- Mağaza: metinler `store/metin.json`, görüntüler `store/iphone69/<dil>/` (`tests/store.py` üretir), `tools/magaza.py` App Store sayfasını doldurur, incelemeye göndermez.
- Dünya sıralaması: Apple Game Center, yalnız iPhone uygulamasında (`APP` varsa). Tablo kimliği `com.must3y.hoptos.puan`. Yerel kod `ios-assets/SceneDelegate.swift` (`HoptosScores` eklentisi), arayüz `5ui.js` içinde `SIRA`, `gcGo`, `gcList`. Oyuncu adları `esc()` ile yazılır. İzin `App.entitlements`; kimlik izinleri değişirse Apple'da imza profili yenilenmeli; derleme güncelini `tools/profil.py` ile kendisi alır.
- Sıralama dışında oyun dışarıya bağlanmaz; yazı tipleri `fonts/` içinde. Bağlantı, reklam ya da satın alma eklenirse önce `gizlilik.html` ve App Store gizlilik bilgileri güncellenir.
- Depo herkese açık: anahtar, kimlik numarası ya da şifre ekleme.
