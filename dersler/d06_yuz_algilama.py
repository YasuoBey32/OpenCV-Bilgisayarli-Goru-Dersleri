"""Ders 6 (ek) - Yüz ve göz algılama: OpenCV ile gelen Haar cascade modelleri.

Ek dosya indirmeye gerek yok. [b] yüzleri bulanıklaştırır (gizlilik modu).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2

from ortak import kaynak_ac, yazi

YUZ = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
GOZ = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")


def yuzleri_bul(kare):
    gri = cv2.equalizeHist(cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY))
    return gri, YUZ.detectMultiScale(gri, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))


def ciz(kare, gri, yuzler, gizle=False):
    for (x, y, w, h) in yuzler:
        if gizle:
            kare[y:y + h, x:x + w] = cv2.GaussianBlur(kare[y:y + h, x:x + w], (51, 51), 0)
            continue
        cv2.rectangle(kare, (x, y), (x + w, y + h), (255, 140, 0), 2)
        ust_yari = gri[y:y + h // 2, x:x + w]
        for (gx, gy, gw, gh) in GOZ.detectMultiScale(ust_yari, 1.1, 8, minSize=(15, 15)):
            cv2.circle(kare, (x + gx + gw // 2, y + gy + gh // 2), gw // 2, (0, 255, 255), 2)
    return kare


def main():
    cap = kaynak_ac()
    gizle = False
    while True:
        ok, kare = cap.read()
        if not ok:
            break
        kare = cv2.flip(cv2.resize(kare, (640, 480)), 1)
        gri, yuzler = yuzleri_bul(kare)
        kare = ciz(kare, gri, yuzler, gizle)
        yazi(kare, f"Yuz: {len(yuzler)}  [b] gizlilik {'ACIK' if gizle else 'kapali'}  [q] cikis")
        cv2.imshow("Yuz algilama", kare)
        tus = cv2.waitKey(1) & 0xFF
        if tus == ord("q"):
            break
        if tus == ord("b"):
            gizle = not gizle
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
