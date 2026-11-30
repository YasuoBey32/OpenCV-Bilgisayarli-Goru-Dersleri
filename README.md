# OpenCV ile Bilgisayarlı Görü Dersleri

Python ve OpenCV ile adım adım ilerleyen bilgisayarlı görü uygulamaları. Her ders tek bir dosya ve bir öncekinin üzerine yeni bir kavram ekliyor: kurulum kontrolünden başlayıp kamera, geometrik işlemler, canlı filigran ve video kaydına, oradan da **yüz algılama** ve **renk takibine** kadar gidiyor.

[![CI](https://github.com/YasuoBey32/OpenCV-Bilgisayarli-Goru-Dersleri/actions/workflows/ci.yml/badge.svg)](https://github.com/YasuoBey32/OpenCV-Bilgisayarli-Goru-Dersleri/actions) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green) ![NumPy](https://img.shields.io/badge/NumPy-orange) ![Lisans](https://img.shields.io/badge/Lisans-MIT-lightgrey)

## 📚 Dersler

| # | Dosya | Konu | Öne çıkanlar |
|---|-------|------|--------------|
| 0 | `dersler/d00_kurulum_kontrol.py` | Kurulum kontrolü | Sürüm tablosu, ilk pencere |
| 1 | `dersler/d01_goruntu_bilgisi.py` | Görüntüyü tanı | `shape`, `dtype`, gri tonlama, piksel erişimi |
| 2 | `dersler/d02_kamera.py` | Kamera | `VideoCapture`, ayna modu, FPS sayacı, ekran görüntüsü |
| 3 | `dersler/d03_kirp_dondur_zoom.py` | Kırp, döndür, yakınlaştır | Fareyle ROI, bölgesel blur, kesilmeyen döndürme, 2x zoom |
| 4 | `dersler/d04_filigran.py` | Canlı filigran | uint8 taşması vs `cv2.add`, `addWeighted`, klavye kontrolü |
| 5 | `dersler/d05_kenar_video_kayit.py` | Video kaydı | `VideoWriter`, Canny, ilerleme çubuğu, komut satırı argümanları |
| 6 ⭐ | `dersler/d06_yuz_algilama.py` | Yüz ve göz algılama | Haar cascade, gizlilik modu (yüz bulanıklaştırma) |
| 7 ⭐ | `dersler/d07_renk_takibi.py` | Renk takibi | HSV, trackbar, morfoloji, kontur, hareket izi |

⭐ = bu repoya özel ek dersler

<p align="center">
  <img src="docs/ders3_panel.png" width="48%" alt="Ders 3 paneli">
  <img src="docs/ders5_kenar.png" width="48%" alt="Ders 5 Canny kenar bindirme">
</p>

## ⚙️ Kurulum

```bash
git clone https://github.com/YasuoBey32/OpenCV-Bilgisayarli-Goru-Dersleri.git
cd OpenCV-Bilgisayarli-Goru-Dersleri

python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python dersler/d00_kurulum_kontrol.py
```

## ▶️ Kullanım

Dersleri sırayla çalıştır. Kamera açılamazsa kamera dersleri `veri/ornek.mp4`, görsel dersleri `veri/ornek.jpg` dosyasını kullanır; o da yoksa otomatik bir test görseli üretilir.

```bash
python dersler/d01_goruntu_bilgisi.py [gorsel_yolu]
python dersler/d05_kenar_video_kayit.py --sure 15 --cikti deneme.mp4
```

### Tuşlar

| Ders | Tuşlar |
|------|--------|
| 2 Kamera | `m` ayna, `s` kare kaydet, `q` çıkış |
| 4 Filigran | `+`/`-` saydamlık, `w`/`s` parlaklık, `k` kaydet, `q` çıkış |
| 6 Yüz | `b` gizlilik modu, `q` çıkış |
| 7 Renk | trackbar ile HSV aralığı, `r` izi temizle, `q` çıkış |

Kaydedilen kareler ve videolar `ciktilar/` klasörüne yazılır.

## 🗂️ Proje yapısı

```
├── dersler/        # d00 ... d07 ders dosyaları
├── ortak.py        # ortak yardımcılar (görsel/kamera yükleme, yazı, çıktı yolu)
├── veri/           # isteğe bağlı ornek.jpg / ornek.mp4
├── ciktilar/       # üretilen dosyalar (git'e eklenmez)
├── docs/           # README görselleri
├── tests/          # pytest testleri (CI her push’ta çalıştırır)
└── requirements.txt
```

## 🔧 Sık karşılaşılan sorunlar

- **`No module named 'cv2'`**: paketi kurduğun Python ile çalıştırdığın farklı. `python -m pip install -r requirements.txt` kullan.
- **`cv2` has no attribute `CascadeClassifier`**: OpenCV 5.x kurulu. `pip install "opencv-python<5"` ile 4.x'e geç.
- **Kamera açılmıyor**: başka uygulama kullanıyor olabilir; `ortak.py` içinde `kaynak_ac(kamera=1)` dene.
- **Video yazılamıyor**: Ders 5 `mp4v` başarısız olursa otomatik `XVID` + `.avi`'ye geçer.

## 🙏 Kaynak

Konu akışı `@danismanliogrenme` OpenCV workshop'undan ilham alınarak kendi kodlarımla yeniden yazıldı ve genişletildi.

## 👤 Yazar

**Yusuf Alper** · Bursa
Siber güvenlik, RF/donanım Ar-Ge ve yazılım

- GitHub: [@YasuoBey32](https://github.com/YasuoBey32)
- Web: [yusufalper.com.tr](https://www.yusufalper.com.tr)

## 📄 Lisans

MIT, ayrıntılar için [LICENSE](LICENSE).
