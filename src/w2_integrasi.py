"""W2 (contoh kerja): integrasi numerik Trapesium dan Simpson.

Contoh: f(x) = sin(x) pada [0, pi]; nilai analitis = 2.
Untuk kasus Anda sendiri, ubah TIGA hal di bagian "KASUS ANDA":
f, EKSPRESI (versi SymPy dari f, harus sama), dan BATAS.
"""
import math

# ---------------------------- KASUS ANDA ----------------------------
EKSPRESI = "sin(x)"          # tulisan SymPy untuk f
BATAS = ("0", "pi")          # batas bawah dan atas (tulisan SymPy)


def f(x):
    """Fungsi yang diintegralkan; harus sama dengan EKSPRESI."""
    return math.sin(x)
# --------------------------------------------------------------------


def batas_numerik(batas=BATAS):
    """Ubah BATAS menjadi dua bilangan desimal (a, b)."""
    import sympy as sp
    return tuple(float(sp.sympify(s)) for s in batas)


def trapesium(fungsi, a, b, n):
    """Aproksimasi integral dengan aturan Trapesium, n subinterval."""
    if n < 1:
        raise ValueError("n harus bilangan bulat >= 1")
    if a >= b:
        raise ValueError("batas harus memenuhi a < b")
    h = (b - a) / n
    total = (fungsi(a) + fungsi(b)) / 2
    for i in range(1, n):
        total += fungsi(a + i * h)
    return h * total


def simpson(fungsi, a, b, n):
    """Aproksimasi integral dengan aturan Simpson 1/3; n harus genap."""
    if n < 2 or n % 2 != 0:
        raise ValueError("n harus genap dan >= 2")
    if a >= b:
        raise ValueError("batas harus memenuhi a < b")
    h = (b - a) / n
    total = fungsi(a) + fungsi(b)
    for i in range(1, n):
        total += (4 if i % 2 == 1 else 2) * fungsi(a + i * h)
    return h / 3 * total


def nilai_analitis(ekspresi=EKSPRESI, batas=BATAS):
    """Nilai integral eksak lewat SymPy."""
    import sympy as sp
    x = sp.symbols("x")
    bawah, atas = (sp.sympify(s) for s in batas)
    return float(sp.integrate(sp.sympify(ekspresi), (x, bawah, atas)))


def tabel_galat(ns=(2, 4, 8, 16, 32)):
    """Daftar (n, trapesium, simpson, galat_T, galat_S)."""
    a, b = batas_numerik()
    eksak = nilai_analitis()
    baris = []
    for n in ns:
        t = trapesium(f, a, b, n)
        s = simpson(f, a, b, n)
        baris.append((n, t, s, abs(t - eksak), abs(s - eksak)))
    return baris


if __name__ == "__main__":
    print("n   Trapesium    Simpson      galat T      galat S")
    for n, t, s, et, es in tabel_galat():
        print("%-3d %.8f  %.8f  %.2e  %.2e" % (n, t, s, et, es))
