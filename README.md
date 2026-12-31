# SIDERA

**Statistical Inference and Data Exploration for Research in Astronomy**

*From data to discovery · Veriden keşfe*

An open-learning initiative in astronomy, astrostatistics, and scientific computing, founded by Dr. Nurten Filiz Ak.

## GitHub Pages

The website is static and has no external JavaScript libraries or build requirements.

- English: https://sidera-hub.github.io/
- Türkçe: https://sidera-hub.github.io/tr/

## İlk kurulum

1. ZIP dosyasını ayrıştırın. İçindeki `index.html`, `README.md`, `assets/`, `courses/`, `tr/`, `templates/` ve (varsa görünür) `.nojekyll` dosya/klasörlerini **sidera-hub/sidera-hub.github.io** deposunun köküne yükleyin. ZIP dosyasının kendisini yüklemeyin.
2. GitHub web arayüzünde Code > Add file > Upload files seçeneğini kullanabilir ve açtığınız klasörün içindeki dosya ve klasörleri sürükleyebilirsiniz. Depo kökünde `index.html` görünmelidir.
3. Commit changes ile yüklemeyi tamamlayın.
4. Settings > Pages > Build and deployment > Source: Deploy from a branch. Branch: main (veya kullandığınız ana dal), folder: / (root). Save.
5. GitHub Pages dağıtımının tamamlanmasını bekleyin. Ardından yukarıdaki iki adresi ve ders bağlantılarını kontrol edin.

Public repo kullandığımız için tüm yüklenen dosyaları ziyaretçiler görebilir; yayınlanmamış özel notları veya kişisel verileri yüklemeyin.

## Site yapısı

```
index.html                                  # EN ana sayfa
tr/index.html                               # TR ana sayfa
assets/
  catalog.js                                # Tek yerden yönetilen iki dilli ders kataloğu
  site.js                                   # Ortak sayfa ve ders listeleme şablonları
  style.css                                 # SIDERA tasarım sistemi
  sidera-galaxy.png                          # Temsili, üretilmiş görsel
  favicon.png
courses/
  astrostatistics/
    index.html                              # EN ders içeriği
    astronomical-data/index.html            # EN etkileşimli ders
  astroda27-winter-school/index.html         # EN kış okulu programı
tr/courses/
  astrostatistics/
    index.html                              # TR ders içeriği
    astronomical-data/index.html            # TR etkileşimli ders
  astroda27-winter-school/index.html         # TR kış okulu programı
templates/
  lesson-template.html                      # Yeni standart ders sayfası şablonu
```

Yeni derslerin başlık ve özetleri, bağlantıları ve yayın durumları `assets/catalog.js` içinde düzenlenir. Katalogdaki aynı ders kimlikleri iki dilin müfredatlarını birbirine bağlar. Standart dersler için `templates/lesson-template.html` şablonu vardır; Jupyter notları web sayfasına aktarılırken de bu ortak çerçeve kullanılabilir. Özel etkileşimli dersler kendi bağımsız HTML'lerini kullanabilir.

Bir ders eklemek için:
- Yeni ders klasörünü İngilizce ve Türkçe yollarında oluşturun.
- Ortak şablonu kopyalayıp yönlendirme ve dosya yollarını düzeltin; ders metnini ekleyin.
- Katalogda doğru `path`, iki dilde başlık ve açıklama, `type` ve `status` bilgisi girin.
- Bir ders henüz yalnızca kişisel sitede ise `externalUrl`, `colab` ve `github` bağlantılarını kullanın. Bir HTML dosyası gerçekten hazır olmadan `published` olarak işaretlemeyin.
- Yeni kurs bölümü için mevcut kurs index.html dosyasını kopyalayıp `data-course`, sayfa başlığı, açıklama, URL ve dosya derinliğini ayarlayın.

## Başlangıç içeriği

- AstroDA27 Winter School: ayrı program sayfası (TR/EN), ortak Astronomik Veriyi Anlamak dersi hazır; uygulamalı istatistik ve makine öğrenmesi modülleri hazırlık aşamasında.
- Astroistatistik: Astronomik Veriyi Anlamak (TR/EN, SIDERA'ya dahil).
- Ölçüm Hataları ve Dağılımlar: mevcut kişisel sitede yayınlanan Türkçe ders, Colab ve kaynak defter bağlantıları.
- Diğer ders alanları hazırlık aşamasında olup içerik yayınlanmış gibi sunulmaz.

İlk etkileşimli dersin grafikleri öğretimde kullanılmak üzere üretilmiş sentetik/şematik örneklerdir. Mevcut SDSS DR17 defteri gerçek veriyi kullanır. Sitenin açılış görseli de temsili olarak üretilmiştir ve bir teleskop gözlemi olarak değerlendirilmemelidir.

İçerik lisansı sonraki aşamada belirlenecektir.
