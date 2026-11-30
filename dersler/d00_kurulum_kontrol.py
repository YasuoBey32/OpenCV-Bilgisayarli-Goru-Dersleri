"""Ders 0 - Kurulum kontrolü: kütüphane sürümleri ve ilk pencere."""
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cv2
import numpy as np

from ortak import yazi


def surumler() -> dict:
    bilgi = {"Python": platform.python_version(), "OpenCV": cv2.__version__, "NumPy": np.__version__}
    for paket in ("matplotlib", "PIL"):
        try:
            mod = __import__(paket)
            bilgi[paket] = getattr(mod, "__version__", "?")
        except ImportError:
            bilgi[paket] = "kurulu değil"
    return bilgi


def main():
    bilgi = surumler()
    tuval = np.full((300, 520, 3), 25, dtype=np.uint8)
    for i, (ad, surum) in enumerate(bilgi.items()):
        print(f"{ad:<12}: {surum}")
        yazi(tuval, f"{ad}: {surum}", (20, 50 + i * 40), (120, 255, 120))
    cv2.imshow("Kurulum tamam - bir tusa bas", tuval)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
