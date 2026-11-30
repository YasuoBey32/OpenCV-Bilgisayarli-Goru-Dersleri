"""Ders 5 - İşlenmiş video kaydı: Canny kenarlarını bindirip dosyaya yazar."""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2

from ortak import cikti_yolu, kaynak_ac, yazi


def kenar_bindir(kare, alt=60, ust=150):
    gri = cv2.GaussianBlur(cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    kenar = cv2.Canny(gri, alt, ust)
    sonuc = kare.copy()
    sonuc[kenar > 0] = (0, 255, 0)
    return sonuc


def ilerleme(oran, genislik=30):
    dolu = int(oran * genislik)
    print(f"\r[{'#' * dolu}{'.' * (genislik - dolu)}] %{oran * 100:5.1f}", end="", flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sure", type=float, default=10, help="kayıt süresi (sn)")
    p.add_argument("--cikti", default="islenmis_video.mp4")
    args = p.parse_args()

    cap = kaynak_ac()
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    boyut = (640, 480)
    yol = cikti_yolu(args.cikti)
    yazici = cv2.VideoWriter(str(yol), cv2.VideoWriter_fourcc(*"mp4v"), fps, boyut)
    if not yazici.isOpened():
        yol = yol.with_suffix(".avi")
        yazici = cv2.VideoWriter(str(yol), cv2.VideoWriter_fourcc(*"XVID"), fps, boyut)

    baslangic = time.time()
    while (gecen := time.time() - baslangic) < args.sure:
        ok, kare = cap.read()
        if not ok:
            break
        kare = kenar_bindir(cv2.resize(kare, boyut))
        yazi(kare, f"REC {gecen:4.1f}s", (10, 30), (0, 0, 255))
        yazici.write(kare)
        cv2.imshow("Kayit", kare)
        ilerleme(gecen / args.sure)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    print(f"\nKaydedildi: {yol}")
    cap.release()
    yazici.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
