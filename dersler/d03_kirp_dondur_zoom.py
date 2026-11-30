"""Ders 3 - Geometrik işlemler: ROI, bölgesel bulanıklık, döndürme, zoom.

Fareyle bir dikdörtgen çiz, dört sonuç tek panelde görünür.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2
import numpy as np

from ortak import cikti_yolu, gorsel_yukle, yazi


def bolgeyi_bulaniklastir(img, x, y, w, h, k=31):
    sonuc = img.copy()
    sonuc[y:y + h, x:x + w] = cv2.GaussianBlur(sonuc[y:y + h, x:x + w], (k, k), 0)
    return sonuc


def dondur(img, aci):
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), aci, 1.0)
    # kesilme olmasın diye yeni sınırları hesapla
    cos, sin = abs(M[0, 0]), abs(M[0, 1])
    yw, yh = int(h * sin + w * cos), int(h * cos + w * sin)
    M[0, 2] += yw / 2 - w / 2
    M[1, 2] += yh / 2 - h / 2
    return cv2.resize(cv2.warpAffine(img, M, (yw, yh)), (w, h))


def zoom(img, kat=2.0):
    h, w = img.shape[:2]
    kh, kw = int(h / kat), int(w / kat)
    y0, x0 = (h - kh) // 2, (w - kw) // 2
    return cv2.resize(img[y0:y0 + kh, x0:x0 + kw], (w, h), interpolation=cv2.INTER_CUBIC)


def panel(img, roi):
    x, y, w, h = roi
    isaretli = img.copy()
    cv2.rectangle(isaretli, (x, y), (x + w, y + h), (0, 255, 255), 2)
    parcalar = [
        (isaretli, "ROI"),
        (bolgeyi_bulaniklastir(img, *roi), "ROI bulanik"),
        (dondur(img, 30), "30 derece"),
        (zoom(img, 2), "2x zoom"),
    ]
    for p, ad in parcalar:
        yazi(p, ad)
    ust = np.hstack([parcalar[0][0], parcalar[1][0]])
    alt = np.hstack([parcalar[2][0], parcalar[3][0]])
    return cv2.resize(np.vstack([ust, alt]), None, fx=0.6, fy=0.6)


def main():
    img = cv2.resize(gorsel_yukle(), (640, 480))
    roi = cv2.selectROI("ROI sec (Enter)", img, showCrosshair=True)
    cv2.destroyWindow("ROI sec (Enter)")
    if roi[2] == 0 or roi[3] == 0:
        roi = (160, 120, 320, 240)
    sonuc = panel(img, tuple(int(v) for v in roi))
    cv2.imwrite(str(cikti_yolu("ders3_panel.png")), sonuc)
    cv2.imshow("Ders 3", sonuc)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
