#!/usr/bin/env python3
"""Hình cho Bài 7 (ứng dụng của tích phân) trong giáo trình tự học PDF1.
Chạy: python3 hinh/ve_bai_07.py  (ghi hinh/b07-*.png cạnh script này)
Mọi điểm đánh dấu tính từ chính hàm số; assert kiểm tra số khớp lời giải.
"""
import os
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "font.family": "DejaVu Sans",
                     "figure.facecolor": "white", "savefig.facecolor": "white"})
XANH, DO, LUC, CAM, TIM = "#1f77b4", "#d62728", "#2ca02c", "#ff7f0e", "#6a1b9a"


def tp(f, a, b, n=20000):
    """Tích phân số bằng Simpson (n chẵn) để assert."""
    x = np.linspace(a, b, n + 1)
    y = f(x)
    h = (b - a) / n
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def gan(a, b, tol=1e-6):
    assert abs(a - b) < tol, (a, b)


def khung(ax, xl, yl, title):
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.set_title(title)
    ax.grid(True, linewidth=0.4, alpha=0.4)
    ax.axhline(0, color="black", linewidth=0.7)
    ax.axvline(0, color="black", linewidth=0.7)


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, ten + ".png"), dpi=200)
    plt.close(fig)
    print("đã vẽ", ten)


def diem(ax, x, y, nhan, dx=6, dy=6, mau="black"):
    ax.plot([x], [y], "o", color=mau, ms=5, zorder=5)
    ax.annotate(nhan, (x, y), textcoords="offset points", xytext=(dx, dy), fontsize=9)


# ---------- 7.1 Diện tích giữa hai đường ----------
# Câu 57: y = x^2 (trên) và y = x^3 (dưới) trên [0; 1]
f = lambda x: x**2
g = lambda x: x**3
gan(tp(lambda x: f(x) - g(x), 0, 1), 1 / 12)
assert f(0.5) > g(0.5)
x = np.linspace(-0.1, 1.15, 300)
xs = np.linspace(0, 1, 200)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(x, f(x), color=XANH, label=r"$y = x^2$ (đường trên)")
ax.plot(x, g(x), color=DO, label=r"$y = x^3$ (đường dưới)")
ax.fill_between(xs, g(xs), f(xs), color=LUC, alpha=0.3, label=r"$A = \frac{1}{12}$")
diem(ax, 0, 0, "(0; 0)", 6, -14)
diem(ax, 1, 1, "(1; 1)", -40, 4)
ax.plot([0.5, 0.5], [g(0.5), f(0.5)], "k:", lw=1)
ax.annotate(r"thử $x=0.5$: $0.25 > 0.125$", (0.5, f(0.5)), xytext=(0.52, 0.55), fontsize=9,
            arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_xlim(-0.1, 1.15); ax.set_ylim(-0.15, 1.2)
khung(ax, "x", "y", r"Câu 57: miền giữa $y=x^2$ và $y=x^3$")
ax.legend(loc="upper left", fontsize=9)
luu(fig, "b07-dien-tich-x2-x3")

# Câu 216: y = x (trên) và y = x^2 (dưới) trên [0; 1]
gan(tp(lambda x: x - x**2, 0, 1), 1 / 6)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(x, x, color=XANH, label=r"$y = x$ (đường trên)")
ax.plot(x, x**2, color=DO, label=r"$y = x^2$ (đường dưới)")
ax.fill_between(xs, xs**2, xs, color=LUC, alpha=0.3, label=r"$A = \frac{1}{6}$")
diem(ax, 0, 0, "(0; 0)", 6, -14)
diem(ax, 1, 1, "(1; 1)", -40, 4)
ax.set_xlim(-0.1, 1.15); ax.set_ylim(-0.15, 1.2)
khung(ax, "x", "y", r"Câu 216: miền giữa $y=x$ và $y=x^2$ trên $[0;\,1]$")
ax.legend(loc="upper left", fontsize=9)
luu(fig, "b07-dien-tich-x-x2")

# Câu 58: P1' = 50 + t^2, P2' = 200 + 5t, N = 15, NE = 1687.5
P1 = lambda t: 50 + t**2
P2 = lambda t: 200 + 5 * t
gan(P1(15), P2(15))
gan(tp(lambda t: P2(t) - P1(t), 0, 15), 1687.5)
t = np.linspace(0, 18, 300)
ts = np.linspace(0, 15, 300)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(t, P2(t), color=XANH, label=r"$P_2'(t) = 200 + 5t$ (dự án 2)")
ax.plot(t, P1(t), color=DO, label=r"$P_1'(t) = 50 + t^2$ (dự án 1)")
ax.fill_between(ts, P1(ts), P2(ts), color=LUC, alpha=0.3, label=r"$NE = 1687.5$ trăm đô la")
diem(ax, 15, P1(15), "(15; 275)\nhai tốc độ bằng nhau", -120, 8)
ax.set_xlim(0, 18); ax.set_ylim(0, 380)
khung(ax, "t (năm)", "tốc độ sinh lợi (trăm đô la/năm)", "Câu 58: lợi nhuận vượt trội ròng = diện tích tô")
ax.legend(loc="upper left", fontsize=9)
luu(fig, "b07-ne-cau58")

# Câu 217: P1' = 20 + t^2, P2' = 100 + t, 3 năm đầu, NE = 235.5
P1 = lambda t: 20 + t**2
P2 = lambda t: 100 + t
gan(tp(lambda t: P2(t) - P1(t), 0, 3), 235.5)
N = (1 + math.sqrt(1 + 320)) / 2  # nghiệm dương của t^2 - t - 80 = 0
gan(P1(N), P2(N))
t = np.linspace(0, 11, 300)
ts = np.linspace(0, 3, 100)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(t, P2(t), color=XANH, label=r"$P_2'(t) = 100 + t$")
ax.plot(t, P1(t), color=DO, label=r"$P_1'(t) = 20 + t^2$")
ax.fill_between(ts, P1(ts), P2(ts), color=LUC, alpha=0.35, label=r"3 năm đầu: $NE = 235.5$")
ax.axvline(3, color="gray", ls=":", lw=1)
diem(ax, 3, P2(3), "(3; 103)", 6, 4)
diem(ax, 3, P1(3), "(3; 29)", 6, -12)
diem(ax, N, P1(N), r"$t \approx 9.46$: hai đường cắt nhau", -190, 6)
ax.set_xlim(0, 11); ax.set_ylim(0, 150)
khung(ax, "t (năm)", "trăm đô la/năm", "Câu 217: chỉ lấy diện tích trên đoạn [0; 3]")
ax.legend(loc="lower right", fontsize=9)
luu(fig, "b07-ne-cau217")

# ---------- 7.2.a Lorenz và Gini ----------
# Hình khái niệm: L(x) = x^3 (câu 219), R1 và R2, GI = 1/2
L = lambda x: x**3
gan(2 * tp(lambda x: x - L(x), 0, 1), 0.5)
x = np.linspace(0, 1, 300)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(x, 0, L(x), color=XANH, alpha=0.15)
ax.fill_between(x, L(x), x, color=CAM, alpha=0.4, label=r"$R_1$: giữa $y=x$ và $L(x)$")
ax.plot(x, x, "k--", lw=1.2, label=r"$y = x$: bình đẳng tuyệt đối")
ax.plot(x, L(x), color=DO, lw=2, label=r"$L(x) = x^3$: đường Lorenz")
ax.text(0.62, 0.42, r"$R_1$", fontsize=13)
ax.text(0.82, 0.18, r"phần còn lại", fontsize=9, color=XANH)
ax.text(0.30, 0.62, r"$R_2 = R_1 + $ phần còn lại $= \frac{1}{2}$", fontsize=9)
diem(ax, 0.5, L(0.5), "(0.5; 0.125)", 6, -14, DO)
diem(ax, 0, 0, "(0; 0)", 4, 6)
diem(ax, 1, 1, "(1; 1)", -38, -4)
ax.set_xlim(0, 1.05); ax.set_ylim(0, 1.05)
khung(ax, "x: tỷ lệ người lương thấp nhất", "L(x): tỷ lệ thu nhập", r"Gini $= R_1 : R_2 = 2\int_0^1 [x - L(x)]\,dx$")
ax.legend(loc="upper left", fontsize=8.5)
luu(fig, "b07-gini-khai-niem")

# Câu 59: L1 = x^1.7 (nha sỹ), L2 = 0.8x^2 + 0.2x (nhà thầu)
L1 = lambda x: x**1.7
L2 = lambda x: 0.8 * x**2 + 0.2 * x
G1 = 2 * tp(lambda x: x - L1(x), 0, 1)
G2 = 2 * tp(lambda x: x - L2(x), 0, 1)
gan(G1, 2 * (0.5 - 1 / 2.7), 1e-6)
gan(round(G1, 4), 0.2593); gan(round(G2, 4), 0.2667)
assert G1 < G2
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(x, x, "k--", lw=1.2, label=r"$y = x$")
ax.plot(x, L1(x), color=XANH, lw=2, label=r"$L_1 = x^{1.7}$ (nha sỹ), $GI_1 \approx 0.2593$")
ax.plot(x, L2(x), color=DO, lw=2, label=r"$L_2 = 0.8x^2 + 0.2x$ (nhà thầu), $GI_2 \approx 0.2667$")
diem(ax, 0.5, L1(0.5), f"(0.5; {L1(0.5):.3f})", 6, 2, XANH)
diem(ax, 0.5, L2(0.5), f"(0.5; {L2(0.5):.3f})", 6, -14, DO)
ax.set_xlim(0, 1.02); ax.set_ylim(0, 1.02)
khung(ax, "x: tỷ lệ người lương thấp nhất", "L(x)", "Câu 59: đường nào gần y = x hơn thì công bằng hơn")
ax.legend(loc="upper left", fontsize=8.5)
luu(fig, "b07-lorenz-cau59")

# Câu 218, 256: miền được phép của đường Lorenz (0 <= L(x) <= x)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(x, 0, x, color=LUC, alpha=0.2, label=r"miền được phép: $0 \leq L(x) \leq x$")
ax.plot(x, x, "k--", lw=1.2, label=r"$y = x$")
for xx, ok in [(0.5, [0.3, 0.4, 0.5]), (0.4, [0.1, 0.25, 0.4])]:
    ax.plot([xx, xx], [0, 1], color="gray", lw=0.6, ls=":")
    for yy in ok:
        assert yy <= xx
        ax.plot([xx], [yy], "o", color=LUC, ms=5)
ax.plot([0.5], [0.6], "X", color=DO, ms=9, label="giá trị không thể (nằm trên y = x)")
ax.plot([0.4], [0.55], "X", color=DO, ms=9)
assert 0.6 > 0.5 and 0.55 > 0.4
ax.annotate("L(0.5) = 0.6 ?", (0.5, 0.6), xytext=(0.56, 0.72), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.annotate("L(0.4) = 0.55 ?", (0.4, 0.55), xytext=(0.08, 0.72), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_xlim(0, 1.02); ax.set_ylim(0, 1.02)
khung(ax, "x", "L(x)", "Câu 218, 256: đường Lorenz không bao giờ vượt lên trên y = x")
ax.legend(loc="lower right", fontsize=8.5)
luu(fig, "b07-lorenz-mien")

# ---------- 7.2.b Giá trị trung bình ----------
# Câu 241: f(x) = 2x + 1 trên [0; 4], V = 5
f = lambda x: 2 * x + 1
V = tp(f, 0, 4) / 4
gan(V, 5)
x = np.linspace(-0.3, 4.5, 200)
xs = np.linspace(0, 4, 200)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(xs, 0, f(xs), color=XANH, alpha=0.2, label=r"diện tích dưới $f$: $\int_0^4 (2x+1)\,dx = 20$")
ax.add_patch(plt.Rectangle((0, 0), 4, V, fill=False, ec=DO, lw=2, ls="--", label="hình chữ nhật cao V = 5, rộng 4: diện tích 20"))
ax.plot(x, f(x), color=XANH, lw=2, label=r"$f(x) = 2x + 1$")
diem(ax, 2, f(2), "(2; 5)", 6, -14)
diem(ax, 0, f(0), "(0; 1)", 6, -4)
diem(ax, 4, f(4), "(4; 9)", -40, 2)
ax.set_xlim(-0.3, 4.6); ax.set_ylim(0, 10.5)
khung(ax, "x", "y", "Câu 241: giá trị trung bình = chiều cao hình chữ nhật cùng diện tích")
ax.legend(loc="upper left", fontsize=8.5)
luu(fig, "b07-trung-binh-cau241")

# Câu 164: T(t) = 3 - (t-4)^2/3, trung bình trên [2; 11] = -4/3
T = lambda t: 3 - (t - 4) ** 2 / 3
gan(tp(T, 2, 11), -12)
gan(tp(T, 2, 11) / 9, -4 / 3)
t = np.linspace(0, 12, 300)
ts = np.linspace(2, 11, 300)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(t, T(t), color=XANH, lw=2, label=r"$T(t) = 3 - \frac{1}{3}(t-4)^2$")
ax.fill_between(ts, 0, T(ts), where=T(ts) >= 0, color=LUC, alpha=0.3, label="phần dương (+)")
ax.fill_between(ts, 0, T(ts), where=T(ts) < 0, color=DO, alpha=0.25, label="phần âm (−)")
ax.hlines(-4 / 3, 2, 11, colors=TIM, lw=2, ls="--", label=r"trung bình $= -\frac{4}{3}$")
diem(ax, 2, T(2), "8 giờ: t = 2", -10, 8)
diem(ax, 11, T(11), "17 giờ: t = 11", -95, -4)
diem(ax, 4, T(4), "(4; 3)", 6, 2)
ax.set_xlim(0, 12.3); ax.set_ylim(-15, 5)
khung(ax, "t (giờ kể từ 6 giờ sáng)", "T (độ)", "Câu 164: nhiệt độ trung bình từ 8 giờ đến 17 giờ")
ax.legend(loc="lower left", fontsize=8.5)
luu(fig, "b07-trung-binh-cau164")

# Câu 60: S(t) = 750t / sqrt(4t^2+25), trung bình 6 tháng đầu = 250
S = lambda t: 750 * t / np.sqrt(4 * t**2 + 25)
gan(tp(S, 0, 6), 1500, 1e-4)
t = np.linspace(0, 6.5, 300)
ts = np.linspace(0, 6, 300)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(ts, 0, S(ts), color=XANH, alpha=0.2, label=r"$\int_0^6 S(t)\,dt = 1500$")
ax.plot(t, S(t), color=XANH, lw=2, label=r"$S(t) = \frac{750t}{\sqrt{4t^2+25}}$")
ax.hlines(250, 0, 6, colors=DO, lw=2, ls="--", label="trung bình = 1500 : 6 = 250")
diem(ax, 6, float(S(6)), f"(6; {float(S(6)):.1f})", -70, 6)
gan(float(S(6)), 4500 / 13, 1e-9)
ax.set_xlim(0, 6.6); ax.set_ylim(0, 420)
khung(ax, "t (tháng)", "S (nghìn đô la)", "Câu 60: doanh số trung bình tháng trong 6 tháng đầu")
ax.legend(loc="lower right", fontsize=8.5)
luu(fig, "b07-trung-binh-cau60")

# ---------- 7.3 Dòng thu nhập ----------
# Câu 220: f(t) = 1000, r = 0.05, T = 5; PV = 20000(1 - e^{-0.25}) ≈ 4424
PV = tp(lambda t: 1000 * np.exp(-0.05 * t), 0, 5)
gan(PV, 20000 * (1 - math.exp(-0.25)), 1e-6)
assert round(PV) == 4424
t = np.linspace(0, 5.5, 300)
ts = np.linspace(0, 5, 300)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(t, 1000 + 0 * t, color="gray", lw=1.5, ls="--", label=r"$f(t) = 1000$: tiền nhận mỗi năm")
ax.fill_between(ts, 0, 1000 * np.exp(-0.05 * ts), color=LUC, alpha=0.3, label=r"$PV = \int_0^5 1000e^{-0.05t}\,dt \approx 4424$")
ax.plot(t, 1000 * np.exp(-0.05 * t), color=LUC, lw=2, label=r"$1000e^{-0.05t}$: quy về hôm nay")
diem(ax, 5, 1000 * math.exp(-0.25), f"(5; {1000*math.exp(-0.25):.1f})", -60, -16)
ax.set_xlim(0, 5.6); ax.set_ylim(0, 1150)
khung(ax, "t (năm)", "đô la/năm", "Câu 220: giá trị hiện tại = diện tích dưới đường đã chiết khấu")
ax.legend(loc="lower left", fontsize=8.5)
luu(fig, "b07-pv-cau220")

# Kiểm tra số các câu 61, 62, 265, 280 (không vẽ, chỉ assert)
gan(tp(lambda t: 1200 * np.exp(0.08 * (2 - t)), 0, 2), 15000 * (math.exp(0.16) - 1), 1e-6)
assert round(15000 * (math.exp(0.16) - 1), 2) == 2602.66
assert round(150000 * (1 - math.exp(-0.1)) - 9000, 2) == 5274.39
assert round(80000 * (1 - math.exp(-0.25)) - 12000, 2) == 5695.94
FV265 = tp(lambda t: (5000 + 80 * t) * np.exp(0.06 * (4 - t)), 0, 4)
assert abs(FV265 - 23298.5) < 0.1
gan(tp(lambda t: (100000 + 900 * t) * np.exp(-0.05 * t), 0, 1500, 600000), 2360000, 1e-2)

# ---------- 7.4 Sẵn lòng chi, thặng dư ----------
# Câu 63: D(q) = 10(25 - q^2), WS đến 3 tấn = 660
D = lambda q: 10 * (25 - q**2)
gan(tp(D, 0, 3), 660)
q = np.linspace(0, 5, 300)
qs = np.linspace(0, 3, 200)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(qs, 0, D(qs), color=XANH, alpha=0.25, label=r"$WS = \int_0^3 10(25-q^2)\,dq = 660$")
ax.plot(q, D(q), color=XANH, lw=2, label=r"cầu: $p = 10(25 - q^2)$")
ax.add_patch(plt.Rectangle((0, 0), 3, D(3), fill=False, ec=DO, ls="--", lw=1.5, label="chi thực tế nếu giá 160: 3 × 160 = 480"))
diem(ax, 3, D(3), "(3; 160)", 6, 4)
diem(ax, 0, D(0), "(0; 250)", 6, -4)
ax.set_xlim(0, 5.2); ax.set_ylim(0, 270)
khung(ax, "q (tấn)", "p (đô la/tấn)", "Câu 63: mức sẵn lòng chi = toàn bộ diện tích dưới đường cầu")
ax.legend(loc="upper right", fontsize=8.5)
luu(fig, "b07-ws-cau63")

# Câu 64: cân bằng (10; 80), CS ≈ 66.67, PS ≈ 183.33
D = lambda q: -0.1 * q**2 + 90
S = lambda q: 0.2 * q**2 + q + 50
gan(D(10), 80); gan(S(10), 80)
gan(tp(D, 0, 10) - 800, 200 / 3, 1e-6)
gan(800 - tp(S, 0, 10), 550 / 3, 1e-6)
q = np.linspace(0, 16, 300)
qs = np.linspace(0, 10, 200)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.plot(q, D(q), color=XANH, lw=2, label=r"cầu $D(q) = -0.1q^2 + 90$")
ax.plot(q, S(q), color=DO, lw=2, label=r"cung $S(q) = 0.2q^2 + q + 50$")
ax.fill_between(qs, 80, D(qs), color=XANH, alpha=0.25, label=r"$CS \approx 66.67$")
ax.fill_between(qs, S(qs), 80, color=DO, alpha=0.2, label=r"$PS \approx 183.33$")
ax.hlines(80, 0, 10, colors="black", lw=1, ls="--")
diem(ax, 10, 80, "cân bằng (10; 80)", 6, -14)
ax.set_xlim(0, 16); ax.set_ylim(40, 125)
khung(ax, "q (nghìn lốp)", "p (đô la/chiếc)", "Câu 64: thặng dư tiêu dùng và thặng dư sản xuất")
ax.legend(loc="lower right", fontsize=8.5)
luu(fig, "b07-cs-ps-cau64")

# Câu 207, 221: p = 10 - q, q0 = 4: WS = 32 = CS 8 + chi thực tế 24
D = lambda q: 10 - q
gan(tp(D, 0, 4), 32); gan(tp(D, 0, 4) - 4 * D(4), 8)
q = np.linspace(0, 10.5, 200)
qs = np.linspace(0, 4, 100)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(qs, D(4), D(qs), color=XANH, alpha=0.3, label="CS = 8 (tam giác)")
ax.fill_between(qs, 0, D(4), color=CAM, alpha=0.3, label=r"chi thực tế $p_0 q_0 = 6 \times 4 = 24$")
ax.plot(q, D(q), color=XANH, lw=2, label=r"cầu $p = 10 - q$")
diem(ax, 4, D(4), "(4; 6)", 6, 4)
diem(ax, 0, D(0), "(0; 10)", 6, -4)
ax.text(1.0, 2.5, "WS = 8 + 24 = 32", fontsize=10)
ax.set_xlim(0, 10.5); ax.set_ylim(0, 11)
khung(ax, "q (đơn vị)", "p (đô la)", "Câu 207, 221: sẵn lòng chi = thặng dư + chi thực tế")
ax.legend(loc="upper right", fontsize=8.5)
luu(fig, "b07-cs-cau207-221")

# Câu 249, 257: p = 20 - 2q; CS tại q = 5 bằng 25; WS đến q = 6 bằng 84
D = lambda q: 20 - 2 * q
gan(tp(D, 0, 5) - 5 * D(5), 25); gan(tp(D, 0, 6), 84)
q = np.linspace(0, 10.5, 200)
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3), sharey=True)
qs = np.linspace(0, 5, 100)
axs[0].fill_between(qs, D(5), D(qs), color=XANH, alpha=0.3, label="CS = 25")
axs[0].fill_between(qs, 0, D(5), color=CAM, alpha=0.25, label="chi thực tế 50")
axs[0].plot(q, D(q), color=XANH, lw=2, label=r"$p = 20 - 2q$")
diem(axs[0], 5, D(5), "(5; 10)", 6, 4)
khung(axs[0], "q", "p (đô la)", "Câu 249: CS khi mua 5")
axs[0].legend(loc="upper right", fontsize=8)
qs = np.linspace(0, 6, 100)
axs[1].fill_between(qs, 0, D(qs), color=LUC, alpha=0.3, label="WS = 84")
axs[1].plot(q, D(q), color=XANH, lw=2, label=r"$p = 20 - 2q$")
diem(axs[1], 6, D(6), "(6; 8)", 6, 4)
khung(axs[1], "q", "", "Câu 257: WS khi mua đến 6")
axs[1].legend(loc="upper right", fontsize=8)
for a in axs:
    a.set_xlim(0, 10.5); a.set_ylim(0, 21)
luu(fig, "b07-cs-ws-cau249-257")

# Câu 190: cung p = 8 + 2q, q0 = 4, PS = 16
S = lambda q: 8 + 2 * q
gan(4 * S(4) - tp(S, 0, 4), 16)
q = np.linspace(0, 7, 200)
qs = np.linspace(0, 4, 100)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(qs, S(qs), S(4), color=DO, alpha=0.25, label="PS = 16 (tam giác)")
ax.fill_between(qs, 0, S(qs), color="gray", alpha=0.2, label=r"$\int_0^4 (8+2q)\,dq = 48$")
ax.plot(q, S(q), color=DO, lw=2, label=r"cung $p = 8 + 2q$")
ax.hlines(S(4), 0, 4, colors="black", lw=1, ls="--")
diem(ax, 4, S(4), "(4; 16)", 6, -12)
diem(ax, 0, S(0), "(0; 8)", 6, -4)
ax.set_xlim(0, 7); ax.set_ylim(0, 24)
khung(ax, "q (đơn vị)", "p (đô la)", "Câu 190: thặng dư sản xuất = phần giữa giá 16 và đường cung")
ax.legend(loc="upper left", fontsize=8.5)
luu(fig, "b07-ps-cau190")

# Câu 196: bảng cung, hình thang h = 1, PS ≈ 34.2 nghìn đô la
qq = np.arange(8)
pp = np.array([1.21, 3.19, 3.97, 5.31, 6.72, 8.16, 9.54, 11.03])
dt_thang = float(np.sum((pp[:-1] + pp[1:]) / 2))
gan(dt_thang, 43.01, 1e-9)
gan(7 * 11.03 - dt_thang, 34.2, 1e-9)
fig, ax = plt.subplots(figsize=(7, 3.3))
ax.fill_between(qq, pp, 11.03, color=DO, alpha=0.25, label=r"PS $\approx 77.21 - 43.01 = 34.2$")
for i in range(7):
    ax.fill([qq[i], qq[i + 1], qq[i + 1], qq[i]], [0, 0, pp[i + 1], pp[i]], color="gray", alpha=0.18 + 0.08 * (i % 2), ec="gray")
ax.plot(qq, pp, "o-", color=DO, lw=1.5, ms=4, label="điểm trong bảng (nối thẳng)")
ax.hlines(11.03, 0, 7, colors="black", lw=1, ls="--")
diem(ax, 7, 11.03, "(7; 11.03)", -70, 6)
ax.text(2.2, 1.2, "7 hình thang: tổng 43.01", fontsize=9)
ax.set_xlim(0, 7.4); ax.set_ylim(0, 13)
khung(ax, "q (nghìn đơn vị)", "p (đô la/đơn vị)", "Câu 196: ước tính PS từ bảng bằng hình thang")
ax.legend(loc="upper left", fontsize=8.5)
luu(fig, "b07-ps-bang-cau196")

print("Tất cả assert đã qua.")
