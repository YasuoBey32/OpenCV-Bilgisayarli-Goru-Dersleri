"""Ders 7 (ek) - HSV ile renk takibi.

Trackbar'larla renk aralığını ayarla; en büyük nesnenin merkezi takip
edilir ve hareket izi çizilir. [r] izi temizler, [q] çıkış.
"""
import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2
import numpy as np

from ortak import kaynak_ac, yazi

PENCERE = "Ayarlar"
# varsayılan: mavi tonları
VARSAYILAN = {"H min": 95, "H max": 130, "S min": 80, "S max": 255, "V min": 60, "V max": 255}


def ayar_penceresi():
    cv2.namedWindow(PENCERE)
    for ad, deger in VARSAYILAN.items():
        cv2.createTrackbar(ad, PENCERE, deger, 179 if ad.startswith("H") else 255, lambda _: None)


def aralik():
    d = {ad: cv2.getTrackbarPos(ad, PENCERE) for ad in VARSAYILAN}
    return np.array([d["H min"], d["S min"], d["V min"]]), np.array([d["H max"], d["S max"], d["V max"]])


def maske_olustur(kare, alt, ust):
    hsv = cv2.cvtColor(cv2.GaussianBlur(kare, (11, 11), 0), cv2.COLOR_BGR2HSV)
    maske = cv2.inRange(hsv, alt, ust)
    cekirdek = np.ones((5, 5), np.uint8)
    return cv2.morphologyEx(cv2.morphologyEx(maske, cv2.MORPH_OPEN, cekirdek), cv2.MORPH_CLOSE, cekirdek)


def en_buyuk_nesne(maske, min_alan=500):
    konturlar, _ = cv2.findContours(maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not konturlar:
        return None
    c = max(konturlar, key=cv2.contourArea)
    if cv2.contourArea(c) < min_alan:
        return None
    M = cv2.moments(c)
    return c, (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))


def main():
    cap = kaynak_ac()
    ayar_penceresi()
    iz = deque(maxlen=48)
    while True:
        ok, kare = cap.read()
        if not ok:
            break
        kare = cv2.flip(cv2.resize(kare, (640, 480)), 1)
        maske = maske_olustur(kare, *aralik())
        bulunan = en_buyuk_nesne(maske)
        if bulunan:
            kontur, merkez = bulunan
            (x, y), r = cv2.minEnclosingCircle(kontur)
            cv2.circle(kare, (int(x), int(y)), int(r), (0, 255, 255), 2)
            cv2.circle(kare, merkez, 5, (0, 0, 255), -1)
            iz.appendleft(merkez)
            yazi(kare, f"Konum: {merkez}")
        for i in range(1, len(iz)):
            kalinlik = int(np.sqrt(len(iz) / float(i + 1)) * 2.5)
            cv2.line(kare, iz[i - 1], iz[i], (0, 0, 255), kalinlik)
        cv2.imshow("Renk takibi", kare)
        cv2.imshow("Maske", maske)
        tus = cv2.waitKey(1) & 0xFF
        if tus == ord("q"):
            break
        if tus == ord("r"):
            iz.clear()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
