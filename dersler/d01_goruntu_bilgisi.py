"""Ders 1 - Görüntüyü tanı: boyut, kanal, veri tipi ve piksel erişimi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2

from ortak import gorsel_yukle, yazi


def ozet(img) -> str:
    h, w = img.shape[:2]
    kanal = 1 if img.ndim == 2 else img.shape[2]
    return f"{w}x{h} px | {kanal} kanal | {img.dtype} | ortalama BGR {tuple(int(v) for v in img.mean(axis=(0, 1)))}"


def main():
    img = gorsel_yukle(sys.argv[1] if len(sys.argv) > 1 else None)
    print(ozet(img))
    gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    print("Gri tonlama:", ozet(gri))
    print("Merkez piksel (BGR):", img[img.shape[0] // 2, img.shape[1] // 2])
    goster = img.copy()
    yazi(goster, ozet(img), (10, 25), olcek=0.5)
    cv2.imshow("Goruntu", goster)
    cv2.imshow("Gri", gri)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
