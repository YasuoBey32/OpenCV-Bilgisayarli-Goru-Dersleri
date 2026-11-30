"""Kamera/pencere gerektirmeyen fonksiyonların hızlı testleri."""
import sys
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(KOK), str(KOK / "dersler")]

from ortak import test_gorseli as _gorsel  # noqa: E402

IMG = _gorsel()


def test_ozet():
    import d01_goruntu_bilgisi as d1
    assert "640x480" in d1.ozet(IMG)


def test_panel_boyutu():
    import d03_kirp_dondur_zoom as d3
    assert d3.panel(IMG, (100, 100, 200, 150)).shape == (576, 768, 3)


def test_doygunluk():
    import cv2
    a, b = np.array([[250]], np.uint8), np.array([[20]], np.uint8)
    assert (a + b)[0, 0] == 14 and cv2.add(a, b)[0, 0] == 255


def test_kenar():
    import d05_kenar_video_kayit as d5
    assert (d5.kenar_bindir(IMG) == (0, 255, 0)).all(axis=2).any()


def test_yuz_modeli_yuklu():
    import d06_yuz_algilama as d6
    assert not d6.YUZ.empty()


def test_renk_takibi_turuncu():
    import d07_renk_takibi as d7
    m = d7.maske_olustur(IMG, np.array([5, 150, 150]), np.array([25, 255, 255]))
    assert d7.en_buyuk_nesne(m) is not None
