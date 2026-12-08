"""Visualisasi interaktif W2: slider n mengubah pendekatan Trapesium."""
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from w2_integrasi import f, trapesium, batas_numerik


def buat_figur(n_awal=4):
    """Bangun figur dengan slider n. Mengembalikan (fig, slider, ax)."""
    a, b = batas_numerik()
    fig, ax = plt.subplots()
    plt.subplots_adjust(bottom=0.2)
    xs = [a + i * (b - a) / 200 for i in range(201)]
    ax.plot(xs, [f(x) for x in xs])
    poligon = []

    def gambar(n):
        for p in poligon:
            p.remove()
        poligon.clear()
        h = (b - a) / n
        for i in range(n):
            x0, x1 = a + i * h, a + (i + 1) * h
            poligon.extend(ax.fill([x0, x0, x1, x1],
                                   [0, f(x0), f(x1), 0], alpha=0.3))
        hasil = trapesium(f, a, b, n)
        ax.set_title("Trapesium n=%d: %.6f" % (n, hasil))

    gambar(n_awal)
    sumbu = plt.axes([0.15, 0.05, 0.7, 0.04])
    slider = Slider(sumbu, "n", 1, 32, valinit=n_awal, valstep=1)
    slider.on_changed(lambda v: gambar(int(v)))
    return fig, slider, ax


if __name__ == "__main__":
    fig, slider, ax = buat_figur()
    plt.show()
