"""Ders 2 - Kamera: canlı görüntü, ayna modu, FPS ölçümü, ekran görüntüsü."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2

from ortak import cikti_yolu, kaynak_ac, yazi

GENISLIK, YUKSEKLIK = 640, 480


def main():
    cap = kaynak_ac()
    ayna, onceki = True, time.time()
    while True:
        ok, kare = cap.read()
        if not ok:
            break
        kare = cv2.resize(kare, (GENISLIK, YUKSEKLIK))
        if ayna:
            kare = cv2.flip(kare, 1)
        simdi = time.time()
        fps = 1.0 / max(simdi - onceki, 1e-6)
        onceki = simdi
        yazi(kare, f"FPS: {fps:4.1f}  [m] ayna  [s] kaydet  [q] cikis", (10, 25), olcek=0.55)
        cv2.imshow("Kamera", kare)
        tus = cv2.waitKey(1) & 0xFF
        if tus == ord("q"):
            break
        if tus == ord("m"):
            ayna = not ayna
        if tus == ord("s"):
            yol = cikti_yolu(f"kare_{int(simdi)}.png")
            cv2.imwrite(str(yol), kare)
            print("Kaydedildi:", yol)
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
