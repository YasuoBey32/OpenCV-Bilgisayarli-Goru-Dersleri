"""Derslerde ortak kullanılan yardımcı fonksiyonlar."""
from pathlib import Path

import cv2
import numpy as np

KOK = Path(__file__).resolve().parent
CIKTI = KOK / "ciktilar"
VERI = KOK / "veri"


def cikti_yolu(ad: str) -> Path:
    CIKTI.mkdir(exist_ok=True)
    return CIKTI / ad


def test_gorseli(genislik: int = 640, yukseklik: int = 480) -> np.ndarray:
    """Görsel dosyası yoksa kullanılacak renkli bir test görüntüsü üretir."""
    img = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)
    # yatay renk geçişi
    img[:, :, 0] = np.linspace(40, 200, genislik, dtype=np.uint8)
    img[:, :, 2] = np.linspace(200, 40, genislik, dtype=np.uint8)[None, :]
    cv2.rectangle(img, (60, 60), (260, 220), (0, 165, 255), -1)
    cv2.circle(img, (450, 300), 90, (60, 220, 60), -1)
    cv2.putText(img, "TEST", (230, 430), cv2.FONT_HERSHEY_DUPLEX, 2, (255, 255, 255), 3)
    return img


def gorsel_yukle(yol: Path | str | None = None) -> np.ndarray:
    """Verilen yoldaki görseli okur, bulamazsa test görseli döndürür."""
    yol = Path(yol) if yol else VERI / "ornek.jpg"
    img = cv2.imread(str(yol))
    if img is None:
        print(f"[bilgi] {yol} bulunamadı, test görseli kullanılıyor.")
        return test_gorseli()
    return img


def kaynak_ac(kamera: int = 0, video: Path | str | None = None) -> cv2.VideoCapture:
    """Önce kamerayı, açılmazsa örnek videoyu açar."""
    cap = cv2.VideoCapture(kamera)
    if cap.isOpened():
        return cap
    video = Path(video) if video else VERI / "ornek.mp4"
    cap = cv2.VideoCapture(str(video))
    if not cap.isOpened():
        raise SystemExit("Kamera veya veri/ornek.mp4 bulunamadı.")
    print(f"[bilgi] Kamera yok, {video.name} oynatılıyor.")
    return cap


def yazi(img, metin, konum=(10, 30), renk=(255, 255, 255), olcek=0.7):
    """Okunaklı olması için gölgeli yazı basar."""
    x, y = konum
    cv2.putText(img, metin, (x + 1, y + 1), cv2.FONT_HERSHEY_SIMPLEX, olcek, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(img, metin, (x, y), cv2.FONT_HERSHEY_SIMPLEX, olcek, renk, 1, cv2.LINE_AA)
