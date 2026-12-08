import math
import os
import sys
import unittest

os.environ.setdefault("MPLBACKEND", "Agg")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import w2_integrasi as w2  # noqa: E402


class UjiW2(unittest.TestCase):
    def test_nilai_analitis_sin(self):
        hasil = w2.nilai_analitis("sin(x)", ("0", "pi"))
        self.assertAlmostEqual(hasil, 2.0, places=12)

    def test_trapesium_kuadrat_n4(self):
        self.assertAlmostEqual(w2.trapesium(lambda x: x * x, 0, 2, 4), 2.75)

    def test_simpson_kuadrat_eksak(self):
        self.assertAlmostEqual(w2.simpson(lambda x: x * x, 0, 2, 2), 8 / 3)

    def test_simpson_lebih_akurat_dari_trapesium(self):
        t = abs(w2.trapesium(math.sin, 0, math.pi, 8) - 2)
        s = abs(w2.simpson(math.sin, 0, math.pi, 8) - 2)
        self.assertLess(s, t)

    def test_f_cocok_dengan_ekspresi(self):
        # Memeriksa f, EKSPRESI, dan BATAS Anda saling cocok.
        a, b = w2.batas_numerik()
        hampiran = w2.simpson(w2.f, a, b, 1000)
        self.assertAlmostEqual(hampiran, w2.nilai_analitis(), places=6)

    def test_batas_n_tidak_valid(self):
        with self.assertRaises(ValueError):
            w2.trapesium(w2.f, 0, 1, 0)
        with self.assertRaises(ValueError):
            w2.simpson(w2.f, 0, 1, 3)

    def test_batas_terbalik(self):
        with self.assertRaises(ValueError):
            w2.trapesium(w2.f, 1, 0, 4)

    def test_slider_mengubah_judul(self):
        import visual_w2
        fig, slider, ax = visual_w2.buat_figur(4)
        awal = ax.get_title()
        slider.set_val(16)
        self.assertNotEqual(awal, ax.get_title())


if __name__ == "__main__":
    unittest.main()
