"""Vẽ hình cho Bài 2 (giáo trình tự học TOCB1110). Chạy: python3 hinh/ve_bai_02.py
Sinh các file hinh/b02-*.png. Mọi điểm đánh dấu tính từ chính hàm số, có assert khớp lời giải."""
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def dao_ham(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def khung(ax, xl, yl, tieu_de):
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.set_title(tieu_de)
    ax.grid(alpha=0.3)


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, ten), dpi=150)
    plt.close(fig)
    print("Đã vẽ", ten)


def tiep_tuyen(ax, f, x0, slope, x_rong, mau="tab:red", nhan=None):
    xs = np.linspace(x0 - x_rong, x0 + x_rong, 50)
    ax.plot(xs, f(x0) + slope * (xs - x0), "--", color=mau, lw=1.6,
            label=nhan or f"tiếp tuyến, độ dốc = {slope:g}")
    ax.plot([x0], [f(x0)], "o", color=mau, zorder=5)


# 1) Cát tuyến tiến dần tới tiếp tuyến: f(x) = x^2 tại c = 1
f = lambda x: x ** 2
c = 1
assert abs(dao_ham(f, c) - 2) < 1e-6
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(-0.3, 3.2, 200)
ax.plot(xs, f(xs), color="tab:blue", lw=2, label=r"$f(x)=x^2$")
for h, mau in [(2, "tab:orange"), (1, "tab:green"), (0.5, "tab:purple")]:
    m = (f(c + h) - f(c)) / h
    assert abs(m - (2 + h)) < 1e-9          # (f(1+h)-f(1))/h = 2 + h
    xx = np.linspace(-0.3, 3.2, 50)
    ax.plot(xx, f(c) + m * (xx - c), color=mau, lw=1, alpha=0.8,
            label=f"cát tuyến h = {h:g}: độ dốc {m:g}")
    ax.plot([c + h], [f(c + h)], "o", color=mau)
tiep_tuyen(ax, f, c, 2, 2, nhan="tiếp tuyến tại x = 1: độ dốc 2")
ax.annotate("(1; 1)", (1, 1), textcoords="offset points", xytext=(8, -14))
ax.set_ylim(-2, 10)
khung(ax, "x", "y", "Khi h → 0, cát tuyến quay dần thành tiếp tuyến")
ax.legend(fontsize=8, loc="upper left")
luu(fig, "b02-cat-tuyen.png")

# 2) Câu 10: P(x) = -400x^2 + 6800x - 12000, tiếp tuyến tại x = 9
P = lambda x: -400 * x ** 2 + 6800 * x - 12000
assert abs(dao_ham(P, 9) - (-400)) < 1e-4
assert P(9) == 16800 and P(8.5) == 16900
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(2, 15, 300)
ax.plot(xs, P(xs), color="tab:blue", lw=2, label=r"$P(x)=-400x^2+6800x-12000$")
tiep_tuyen(ax, P, 9, -400, 3)
ax.plot([8.5], [P(8.5)], "s", color="tab:green")
ax.annotate("đỉnh (8.5; 16 900)", (8.5, P(8.5)), textcoords="offset points", xytext=(-110, 6))
ax.annotate("(9; 16 800)\n$P'(9)=-400$", (9, P(9)), textcoords="offset points", xytext=(10, -2))
ax.axhline(0, color="black", lw=0.6)
khung(ax, "x (nghìn đơn vị sản phẩm)", "P (đô la)", "Lợi nhuận và tiếp tuyến tại x = 9")
ax.legend(fontsize=8, loc="lower center")
luu(fig, "b02-loi-nhuan.png")

# 3) Câu 12: P(x) = x^2 + 20x + 8000; tốc độ tại 15 so với thay đổi thực tế 15 -> 16
P = lambda x: x ** 2 + 20 * x + 8000
assert abs(dao_ham(P, 15) - 50) < 1e-4 and P(16) - P(15) == 51
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(13.5, 17, 200)
ax.plot(xs, P(xs), color="tab:blue", lw=2, label=r"$P(x)=x^2+20x+8000$")
tiep_tuyen(ax, P, 15, 50, 1.5)
ax.plot([16], [P(16)], "o", color="tab:green")
ax.plot([15, 16], [P(15), P(15)], color="gray", lw=1)
ax.plot([16, 16], [P(15), P(16)], color="tab:green", lw=2.5,
        label="thay đổi thực tế P(16) − P(15) = 51")
ax.plot([16], [P(15) + 50], "x", color="tab:red", ms=8)
ax.annotate("tiếp tuyến dự báo +50", (16, P(15) + 50), textcoords="offset points", xytext=(6, -16), color="tab:red")
ax.annotate("(15; 8 525)", (15, P(15)), textcoords="offset points", xytext=(-70, 6))
ax.annotate("(16; 8 576)", (16, P(16)), textcoords="offset points", xytext=(6, 4))
khung(ax, "x (tháng)", "P (người)", "Tốc độ tại tháng 15 (50) gần bằng thay đổi thực tế (51)")
ax.legend(fontsize=8, loc="upper left")
luu(fig, "b02-dan-so-thang.png")

# 4) Câu 13: N(t) = t^2 + 5t + 106 và tốc độ thay đổi phần trăm 100 N'/N
N = lambda t: t ** 2 + 5 * t + 106
Nd = lambda t: 2 * t + 5
pt = lambda t: 100 * Nd(t) / N(t)
assert N(10) == 256 and Nd(10) == 25 and abs(pt(10) - 9.765625) < 1e-9
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.8))
ts = np.linspace(0, 20, 200)
a1.plot(ts, N(ts), color="tab:blue", lw=2, label=r"$N(t)$")
tiep_tuyen(a1, N, 10, 25, 5, nhan="độ dốc 25")
a1.annotate("(10; 256)", (10, 256), textcoords="offset points", xytext=(-55, 8))
khung(a1, "t (năm từ 2000)", "N (tỷ đô la)", "GDP và tiếp tuyến tại t = 10")
a1.legend(fontsize=8)
a2.plot(ts, pt(ts), color="tab:purple", lw=2, label=r"$100\,N'(t)/N(t)$")
a2.plot([10], [pt(10)], "o", color="tab:red")
a2.annotate("(10; 9.77 %)", (10, pt(10)), textcoords="offset points", xytext=(6, 8))
khung(a2, "t (năm từ 2000)", "% mỗi năm", "Tốc độ thay đổi phần trăm")
a2.legend(fontsize=8)
luu(fig, "b02-gdp-phan-tram.png")

# 5) Câu 245: P(t) = (30t + 8)/(t + 4), tiếp tuyến tại t = 12
P = lambda t: (30 * t + 8) / (t + 4)
assert abs(dao_ham(P, 12) - 112 / 256) < 1e-6 and abs(P(12) - 23) < 1e-12
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ts = np.linspace(0, 30, 300)
ax.plot(ts, P(ts), color="tab:blue", lw=2, label=r"$P(t)=\dfrac{30t+8}{t+4}$")
tiep_tuyen(ax, P, 12, 112 / 256, 8, nhan="tiếp tuyến tại t = 12, độ dốc ≈ 0.44")
ax.annotate("(12; 23)", (12, 23), textcoords="offset points", xytext=(6, -16))
ax.axhline(30, color="gray", ls=":", lw=1)
khung(ax, "t (năm từ 2010)", "P (triệu người)", "Dân số tăng chậm dần; tốc độ năm 2022 ≈ 0.44")
ax.legend(fontsize=8, loc="lower right")
luu(fig, "b02-dan-so-tinh.png")

# 6) Câu 15: R(t) = (t^2 + 3t)(-2t^(3/2) + 30), tiếp tuyến tại t = 4
R = lambda t: (t ** 2 + 3 * t) * (-2 * t ** 1.5 + 30)
assert abs(R(4) - 392) < 1e-9 and abs(dao_ham(R, 4) - (-14)) < 1e-4
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ts = np.linspace(0, 6, 300)
ax.plot(ts, R(ts), color="tab:blue", lw=2, label=r"$R(t)=(t^2+3t)(-2t^{3/2}+30)$")
tiep_tuyen(ax, R, 4, -14, 1.2, nhan="tiếp tuyến tại t = 4, độ dốc −14")
ax.annotate("(4; 392)", (4, 392), textcoords="offset points", xytext=(8, 6))
ax.axhline(0, color="black", lw=0.6)
khung(ax, "t (tháng)", "R (trăm đô la)", "Doanh thu: tại t = 4 đã qua đỉnh, đang giảm")
ax.legend(fontsize=8, loc="lower left")
luu(fig, "b02-doanh-thu.png")

# 7) Câu 122: p(x) = 1500/(0.3x^2 + 2), tiếp tuyến tại x = 5
p = lambda x: 1500 / (0.3 * x ** 2 + 2)
pd5 = -900 * 5 / (0.3 * 25 + 2) ** 2
assert abs(dao_ham(p, 5) - pd5) < 1e-5 and pd5 < 0
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(0, 12, 300)
ax.plot(xs, p(xs), color="tab:blue", lw=2, label=r"$p(x)=\dfrac{1500}{0.3x^2+2}$")
tiep_tuyen(ax, p, 5, pd5, 2, nhan=f"tiếp tuyến tại x = 5, độ dốc ≈ {pd5:.1f}")
ax.annotate(f"(5; {p(5):.1f})", (5, p(5)), textcoords="offset points", xytext=(8, 8))
khung(ax, "x (nghìn máy)", "p (đô la/máy)", "Giá bán giảm dần khi sản xuất nhiều hơn")
ax.legend(fontsize=8)
luu(fig, "b02-gia-ban.png")

# 8) Câu 301: f(x) = e^(4x)(x - 2), tiếp tuyến tại x = 0
f = lambda x: np.exp(4 * x) * (x - 2)
assert abs(dao_ham(f, 0) - (-7)) < 1e-5 and f(0) == -2
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(-1, 0.45, 300)
ax.plot(xs, f(xs), color="tab:blue", lw=2, label=r"$f(x)=e^{4x}(x-2)$")
tiep_tuyen(ax, f, 0, -7, 0.35, nhan="tiếp tuyến tại x = 0, độ dốc −7")
ax.annotate("(0; −2)", (0, -2), textcoords="offset points", xytext=(8, 4))
ax.axhline(0, color="black", lw=0.6)
ax.axvline(0, color="black", lw=0.6)
khung(ax, "x", "y", r"Câu 301: $f'(0)=-7$ là độ dốc tại x = 0")
ax.legend(fontsize=8, loc="lower left")
luu(fig, "b02-mu-tich.png")

# 9) Câu 115/283: y = (3 - x)e^(2x), tiếp tuyến tại x = 0
y = lambda x: (3 - x) * np.exp(2 * x)
assert abs(dao_ham(y, 0) - 5) < 1e-5 and y(0) == 3
assert abs(dao_ham(y, 2.5)) < 1e-5        # y' = e^(2x)(5 - 2x) = 0 tại x = 2.5
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(-1.5, 1, 300)
ax.plot(xs, y(xs), color="tab:blue", lw=2, label=r"$y=(3-x)e^{2x}$")
tiep_tuyen(ax, y, 0, 5, 0.5, nhan="tiếp tuyến tại x = 0, độ dốc 5")
ax.annotate("(0; 3)", (0, 3), textcoords="offset points", xytext=(-40, 6))
ax.axvline(0, color="black", lw=0.6)
khung(ax, "x", "y", r"Câu 115, 283: độ dốc tiếp tuyến $y'(0)=5$")
ax.legend(fontsize=8, loc="upper left")
luu(fig, "b02-hop-tiep-tuyen.png")

# 10) Câu 17: chi phí theo thời gian C(x(t)), tiếp tuyến tại t = 4
C = lambda x: x ** 2 / 3 + 4 * x + 53
X = lambda t: 0.2 * t ** 2 + 0.03 * t
Ct = lambda t: C(X(t))
assert abs(X(4) - 3.32) < 1e-12
assert abs(dao_ham(Ct, 4) - 10.1277333) < 1e-5
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ts = np.linspace(0, 7, 300)
ax.plot(ts, Ct(ts), color="tab:blue", lw=2, label=r"$C(x(t))$")
tiep_tuyen(ax, Ct, 4, dao_ham(Ct, 4), 1.5, nhan="tiếp tuyến tại t = 4, độ dốc ≈ 10.13")
ax.annotate(f"t = 4: x = 3.32, C ≈ {Ct(4):.2f}", (4, Ct(4)), textcoords="offset points", xytext=(-150, 10))
khung(ax, "t (giờ)", "C (đô la)", "Chi phí theo thời gian: dC/dt = (dC/dx)(dx/dt)")
ax.legend(fontsize=8, loc="upper left")
luu(fig, "b02-chi-phi-thoi-gian.png")

# 11) Câu 19: Q(t) và Q'(t); Q''(3) là độ dốc của Q' tại t = 3
Q = lambda t: -t ** 3 + 6 * t ** 2 + 24 * t
Qd = lambda t: -3 * t ** 2 + 12 * t + 24
assert Qd(3) == 33 and abs(dao_ham(Qd, 3) - (-6)) < 1e-5 and abs(dao_ham(Q, 3) - 33) < 1e-5
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.8))
ts = np.linspace(0, 4, 200)
a1.plot(ts, Q(ts), color="tab:blue", lw=2, label=r"$Q(t)$")
tiep_tuyen(a1, Q, 3, 33, 0.8, nhan="độ dốc Q'(3) = 33")
a1.annotate(f"(3; {Q(3)})", (3, Q(3)), textcoords="offset points", xytext=(-55, 6))
khung(a1, "t (giờ sau 8h)", "Q (đơn vị)", "Sản lượng Q(t)")
a1.legend(fontsize=8, loc="upper left")
a2.plot(ts, Qd(ts), color="tab:green", lw=2, label=r"$Q'(t)$ = tốc độ sản xuất")
tiep_tuyen(a2, Qd, 3, -6, 0.8, nhan="độ dốc Q''(3) = −6")
a2.annotate("(3; 33)", (3, 33), textcoords="offset points", xytext=(6, 6))
a2.set_ylim(20, 40)
khung(a2, "t (giờ sau 8h)", "đơn vị/giờ", "Tốc độ sản xuất Q'(t)")
a2.legend(fontsize=8, loc="lower left")
luu(fig, "b02-cap-hai.png")
