"""Ders 4 - Piksel aritmetiği ve canlı filigran.

uint8 taşması (NumPy) ile doygunluk (cv2.add) farkını gösterir, sonra
kamera görüntüsüne ayarlanabilir saydamlıkta filigran ekler.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2
import numpy as np

from ortak import cikti_yolu, kaynak_ac, yazi

FILIGRAN_METNI = "Yusuf Alper"


def aritmetik_farki():
    a = np.array([[250]], dtype=np.uint8)
    b = np.array([[20]], dtype=np.uint8)
    print("NumPy  250 + 20 =", int((a + b)[0, 0]), "(255'i aşınca başa sarar)")
    print("cv2.add 250 + 20 =", int(cv2.add(a, b)[0, 0]), "(255'te durur)")


def filigran_katmani(boyut, metin=FILIGRAN_METNI):
    h, w = boyut
    katman = np.zeros((h, w, 3), dtype=np.uint8)
    for y in range(60, h, 140):
        for x in range(-100, w, 300):
            cv2.putText(katman, metin, (x + (y // 140) * 60, y), cv2.FONT_HERSHEY_DUPLEX, 1.0, (255, 255, 255), 2)
    return katman


def main():
    aritmetik_farki()
    cap = kaynak_ac()
    alfa, parlaklik, katman = 0.25, 0, None
    while True:
        ok, kare = cap.read()
        if not ok:
            break
        kare = cv2.flip(cv2.resize(kare, (640, 480)), 1)
        if katman is None:
            katman = filigran_katmani(kare.shape[:2])
        if parlaklik:
            kare = cv2.add(kare, np.full_like(kare, abs(parlaklik))) if parlaklik > 0 else cv2.subtract(kare, np.full_like(kare, -parlaklik))
        sonuc = cv2.addWeighted(kare, 1.0, katman, alfa, 0)
        yazi(sonuc, f"alfa {alfa:.2f} [+/-]  parlaklik {parlaklik:+d} [w/s]  [k] kaydet  [q]", (10, 470), olcek=0.5)
        cv2.imshow("Canli filigran", sonuc)
        tus = cv2.waitKey(1) & 0xFF
        if tus == ord("q"):
            break
        elif tus in (ord("+"), ord("=")):
            alfa = min(1.0, alfa + 0.05)
        elif tus == ord("-"):
            alfa = max(0.0, alfa - 0.05)
        elif tus == ord("w"):
            parlaklik = min(100, parlaklik + 10)
        elif tus == ord("s"):
            parlaklik = max(-100, parlaklik - 10)
        elif tus == ord("k"):
            yol = cikti_yolu(f"filigran_{int(time.time())}.png")
            cv2.imwrite(str(yol), sonuc)
            print("Kaydedildi:", yol)
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
