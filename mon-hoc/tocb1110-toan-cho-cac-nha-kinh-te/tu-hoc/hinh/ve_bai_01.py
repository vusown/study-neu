#!/usr/bin/env python3
"""Hình cho Bài 1 — Hàm số và giới hạn (giáo trình tự học TOCB1110, PDF1).
Chạy từ thư mục tu-hoc:  python3 hinh/ve_bai_01.py  → sinh hinh/b01-*.png
Mỗi hình có assert kiểm tra các số then chốt khớp lời giải trong pdf1/bai-01.md.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "font.family": "DejaVu Sans"})


def khung(ax, xlabel, ylabel, title):
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(True, linewidth=0.4, alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, ten + ".png"), dpi=150)
    plt.close(fig)
    print("đã vẽ", ten)


def gan(a, b, tol=1e-6):
    return abs(a - b) < tol


# 1) Hàm từng khúc (câu 2 — Ví dụ 2): S(t) = 8.1 − 1.7t (t < 3); 6t² − 36t + 57 (t ≥ 3)
def S(t):
    return np.where(t < 3, 8.1 - 1.7 * t, 6 * t**2 - 36 * t + 57)

assert gan(float(S(np.array(2.0))), 4.7)
assert gan(float(S(np.array(7.5))), 124.5)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
t1 = np.linspace(0, 3, 100, endpoint=False)
t2 = np.linspace(3, 8, 200)
ax.plot(t1, 8.1 - 1.7 * t1, color="#1f77b4", lw=2, label=r"nhánh 1: $8.1-1.7t$ (khi $t<3$)")
ax.plot(t2, 6 * t2**2 - 36 * t2 + 57, color="#d62728", lw=2, label=r"nhánh 2: $6t^2-36t+57$ (khi $t\geq 3$)")
ax.plot(3, 8.1 - 1.7 * 3, "o", mfc="white", mec="#1f77b4")          # đầu mút hở của nhánh 1
ax.plot(3, 6 * 9 - 108 + 57, "o", color="#d62728")                  # đầu mút kín của nhánh 2
for tt, lab, off in [(2, "S(2) = 4.7", (-10, 18)), (7.5, "S(7.5) = 124.5", (-95, 0))]:
    yy = float(S(np.array(tt)))
    ax.plot(tt, yy, "ko")
    ax.annotate(lab, (tt, yy), textcoords="offset points", xytext=off)
ax.axvline(3, color="gray", ls=":", lw=1)
ax.text(3.05, 100, "t = 3: đổi công thức", color="gray", fontsize=9)
ax.set_xlim(0, 8.2)
khung(ax, "t (năm kể từ ngày 1 tháng 1 năm 2000)", "S (đô la)", "Hàm từng khúc: chọn đúng nhánh rồi mới thay số")
ax.legend(loc="upper left", fontsize=8.5, frameon=False)
luu(fig, "b01-ham-tung-khuc")

# 2) Máy pha cà phê (câu 3 — Ví dụ 3; câu 121): R, C, P; có lãi khi 2 < x < 17
x = np.linspace(0, 20, 400)
R = -0.27 * x**2 + 51 * x
C = 2.23 * x**2 + 3.5 * x + 85
P = R - C
Pf = lambda v: -2.5 * v**2 + 47.5 * v - 85
assert np.allclose(P, Pf(x))
assert gan(Pf(2), 0) and gan(Pf(17), 0)
assert gan((2.23 * 16 + 14 + 85) / 4, 33.67)
assert gan(Pf(10), 140)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, R, lw=2, color="#1f77b4", label=r"doanh thu $R(x)=-0.27x^2+51x$")
ax.plot(x, C, lw=2, color="#d62728", label=r"chi phí $C(x)=2.23x^2+3.5x+85$")
ax.plot(x, P, lw=2, color="#2e7d32", label=r"lợi nhuận $P(x)=-2.5x^2+47.5x-85$")
ax.fill_between(x, 0, P, where=(P > 0), color="#2e7d32", alpha=0.15)
ax.axhline(0, color="black", lw=0.8)
for v in (2, 17):
    ax.plot(v, 0, "ko")
    ax.annotate(f"x = {v}", (v, 0), textcoords="offset points", xytext=(-8, -16), fontsize=9)
ax.plot(10, Pf(10), "o", color="#2e7d32")
ax.annotate("P(10) = 140", (10, Pf(10)), textcoords="offset points", xytext=(6, 8), fontsize=9)
ax.text(7.5, 30, "có lãi: P > 0", color="#2e7d32", fontsize=9)
ax.set_xlim(0, 20); ax.set_ylim(-120, 950)
khung(ax, "x (nghìn máy)", "nghìn đô la", "Doanh thu, chi phí, lợi nhuận của máy pha cà phê")
ax.legend(loc="upper left", fontsize=8.5, frameon=False)
luu(fig, "b01-may-pha-ca-phe")

# 3) Giấy in (câu 5 — Ví dụ 5): P(x) = (6000 − 400x)(x − 2), đỉnh (8.5; 16 900)
Pg = lambda v: (6000 - 400 * v) * (v - 2)
xv = -6800 / (2 * -400)
assert gan(xv, 8.5) and gan(Pg(xv), 16900)
assert np.allclose(Pg(x), -400 * x**2 + 6800 * x - 12000)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xx = np.linspace(1, 16, 400)
ax.plot(xx, Pg(xx), lw=2, color="#2e7d32", label=r"$P(x)=-400x^2+6\,800x-12\,000$")
ax.axhline(0, color="black", lw=0.8)
ax.plot(xv, Pg(xv), "ko")
ax.annotate("đỉnh (8.5; 16 900)", (xv, Pg(xv)), textcoords="offset points", xytext=(8, -4))
ax.plot(5, Pg(5), "o", color="#1f77b4")
ax.annotate("giá cũ x = 5: P = 12 000", (5, Pg(5)), textcoords="offset points", xytext=(-40, -22), fontsize=9)
for v in (2, 15):
    ax.plot(v, 0, "ko", ms=4)
    ax.annotate(f"x = {v}", (v, 0), textcoords="offset points", xytext=(-8, -15), fontsize=9)
ax.axvline(xv, color="gray", ls=":", lw=1)
ax.set_ylim(-6000, 20000)
khung(ax, "x = giá bán mỗi ream (đô la)", "P (đô la/tháng)", "Lợi nhuận theo giá bán: lớn nhất tại đỉnh parabol")
ax.legend(loc="lower center", fontsize=9, frameon=False)
luu(fig, "b01-giay-in-dinh-parabol")

# 4) Cân bằng cung cầu (câu 6 — Ví dụ 6): S = x² + 14, D = 174 − 6x, (10; 114)
assert gan(10**2 + 14, 114) and gan(174 - 6 * 10, 114)
assert gan((-6 - np.sqrt(36 + 640)) / 2, -16)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(0, np.sqrt(160), 300)
xd = np.linspace(0, 29, 300)
ax.plot(xs, xs**2 + 14, lw=2, color="#d62728", label=r"cung $p=S(x)=x^2+14$")
ax.plot(xd, 174 - 6 * xd, lw=2, color="#1f77b4", label=r"cầu $p=D(x)=174-6x$")
p1 = np.linspace(114, 174, 100)
ax.fill_betweenx(p1, (174 - p1) / 6, np.sqrt(p1 - 14), color="#ffa94d", alpha=0.35)
p2 = np.linspace(14, 114, 100)
ax.fill_betweenx(p2, np.sqrt(p2 - 14), (174 - p2) / 6, color="#74c0fc", alpha=0.35)
ax.text(5.6, 148, "dư thừa (S > D)", fontsize=9)
ax.text(10.5, 60, "thiếu hụt (S < D)", fontsize=9)
ax.plot(10, 114, "ko")
ax.annotate("cân bằng (10; 114)", (10, 114), textcoords="offset points", xytext=(10, 6))
ax.plot([10, 10], [0, 114], color="gray", ls=":", lw=1)
ax.plot([0, 10], [114, 114], color="gray", ls=":", lw=1)
ax.set_xlim(0, 30); ax.set_ylim(0, 190)
ax.set_xticks([0, 10, 20, 29]); ax.set_yticks([14, 114, 174])
khung(ax, "x (đơn vị hàng)", "p (đô la)", "Cân bằng thị trường: giao điểm của cung và cầu")
ax.legend(loc="upper right", fontsize=9, frameon=False)
luu(fig, "b01-can-bang-vd6")

# 5) Cân bằng (câu 120): p = x² + 10x + 3 và p = 31 − x², x = 2, p = 27
assert gan(4 + 20 + 3, 27) and gan(31 - 4, 27)
assert gan((-7)**2 + 5 * (-7) - 14, 0)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xx = np.linspace(0, np.sqrt(31), 300)
ax.plot(xx, xx**2 + 10 * xx + 3, lw=2, color="#d62728", label=r"cung $p=x^2+10x+3$")
ax.plot(xx, 31 - xx**2, lw=2, color="#1f77b4", label=r"cầu $p=31-x^2$")
ax.plot(2, 27, "ko")
ax.annotate("cân bằng (2; 27)", (2, 27), textcoords="offset points", xytext=(10, -4))
ax.plot([2, 2], [0, 27], color="gray", ls=":", lw=1)
ax.set_xlim(0, 5.8); ax.set_ylim(0, 60)
khung(ax, "x (nghìn đơn vị)", "p (đô la/đơn vị)", "Câu 120: chỉ lấy giao điểm có x ≥ 0")
ax.legend(loc="upper right", fontsize=9, frameon=False)
luu(fig, "b01-can-bang-cau120")

# 6) Hòa vốn Emory (câu 7 — Ví dụ 7): R = 1500x − 3x², C = 66500 + 20x; x = 50; x = 35 lỗ 18 375
Re = lambda v: 1500 * v - 3 * v**2
Ce = lambda v: 66500 + 20 * v
assert gan(Re(50), Ce(50)) and gan(1500 - 3 * 50, 1350)
assert gan(Re(35) - Ce(35), -18375)
x443 = (1480 + 1180) / 6
assert gan(Re(x443), Ce(x443), 1e-3) and x443 > 300
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xx = np.linspace(0, 300, 400)
ax.plot(xx, Re(xx), lw=2, color="#1f77b4", label=r"doanh thu $R(x)=1\,500x-3x^2$")
ax.plot(xx, Ce(xx), lw=2, color="#d62728", label=r"chi phí $C(x)=66\,500+20x$")
ax.fill_between(xx, Re(xx), Ce(xx), where=(xx <= 50), color="#d62728", alpha=0.15)
ax.fill_between(xx, Re(xx), Ce(xx), where=(xx >= 50), color="#1f77b4", alpha=0.12)
ax.plot(50, Re(50), "ko")
ax.annotate("hòa vốn x = 50", (50, Re(50)), textcoords="offset points", xytext=(8, -18))
ax.plot([35, 35], [Re(35), Ce(35)], color="black", lw=1.5)
ax.annotate("x = 35: lỗ 18 375", (35, Re(35)), textcoords="offset points", xytext=(-20, -30), fontsize=9)
ax.text(150, 120000, "vùng có lãi (R > C)", color="#1f77b4", fontsize=9)
ax.set_xlim(0, 300); ax.set_ylim(0, 200000)
khung(ax, "x (chiếc ghế), công suất tối đa 300", "đô la", "Hòa vốn: doanh thu cắt chi phí")
ax.legend(loc="upper left", fontsize=9, frameon=False)
luu(fig, "b01-hoa-von-emory")

# 7) Hòa vốn tuyến tính (câu 117 và câu 237)
assert gan(110 * 150, 7500 + 60 * 150) and gan(25 * 200, 3000 + 10 * 200)
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.8))
for ax, (p, F, v, xe, ten, dv) in zip(axs, [(110, 7500, 60, 150, "Câu 117", "đơn vị"), (25, 3000, 10, 200, "Câu 237", "chiếc áo")]):
    xx = np.linspace(0, 2 * xe, 100)
    ax.plot(xx, p * xx, lw=2, color="#1f77b4", label=f"R = {p}x")
    ax.plot(xx, F + v * xx, lw=2, color="#d62728", label=f"C = {F:,}".replace(",", " ") + f" + {v}x")
    ax.plot(xe, p * xe, "ko")
    ax.annotate(f"x = {xe}", (xe, p * xe), textcoords="offset points", xytext=(6, -14))
    ax.axhline(F, color="gray", ls=":", lw=1)
    khung(ax, f"x ({dv})", "đô la", ten)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)
luu(fig, "b01-hoa-von-tuyen-tinh")

# 8) Giới hạn dạng 0/0 (câu 107): f(x) = (x² − 4x + 3)/(x² − 3x + 2) = (x − 3)/(x − 2) với x ≠ 1
g = lambda v: (v - 3) / (v - 2)
assert gan(g(1), 2)
for v in (0.9, 0.99, 1.01, 1.1):
    assert gan((v**2 - 4 * v + 3) / (v**2 - 3 * v + 2), g(v), 1e-9)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xa = np.linspace(-1, 1.85, 300)
xb = np.linspace(2.15, 4, 200)
ax.plot(xa, g(xa), lw=2, color="#1f77b4", label=r"$y=\dfrac{x^2-4x+3}{x^2-3x+2}$")
ax.plot(xb, g(xb), lw=2, color="#1f77b4")
ax.plot(1, 2, "o", mfc="white", mec="#1f77b4", ms=8)
ax.annotate("lỗ hổng tại x = 1\n(hàm không xác định)\nnhưng y tiến tới 2", (1, 2), textcoords="offset points", xytext=(-110, 20), fontsize=9,
            arrowprops=dict(arrowstyle="->", color="gray"))
ax.axvline(2, color="gray", ls="--", lw=1)
ax.text(2.1, 6, "x = 2: mẫu bằng 0", color="gray", fontsize=9)
ax.axhline(0, color="black", lw=0.6)
ax.set_ylim(-8, 8)
khung(ax, "x", "y", "Câu 107: giới hạn tại x = 1 bằng 2 dù f(1) không tồn tại")
ax.legend(loc="lower left", fontsize=10, frameon=False)
luu(fig, "b01-gioi-han-0-0")

# 9) Nồng độ thuốc (câu 9 — Ví dụ 9): C(t) = 0.4/(t^1.2 + 1) + 0.013
Ct = lambda t: 0.4 / (t**1.2 + 1) + 0.013
assert gan(Ct(0), 0.413)
assert abs((Ct(5) - Ct(4)) - (-0.0131)) < 5e-5
assert abs(Ct(1000) - 0.013) < 1e-3
fig, ax = plt.subplots(figsize=(6.4, 3.8))
tt = np.linspace(0, 30, 600)
ax.plot(tt, Ct(tt), lw=2, color="#6a1b9a", label=r"$C(t)=\dfrac{0.4}{t^{1.2}+1}+0.013$")
ax.axhline(0.013, color="#c62828", ls="--", lw=1.2)
ax.text(12, 0.06, "đường y = 0.013: mức tồn dư (dài hạn)", color="#c62828", fontsize=9)
ax.plot(0, Ct(0), "ko")
ax.annotate("C(0) = 0.413", (0, Ct(0)), textcoords="offset points", xytext=(8, -4))
for t0 in (4, 5):
    ax.plot(t0, Ct(t0), "o", color="#1f77b4")
ax.annotate("C(4) ≈ 0.0767", (4, Ct(4)), textcoords="offset points", xytext=(8, 14), fontsize=9)
ax.annotate("C(5) ≈ 0.0636", (5, Ct(5)), textcoords="offset points", xytext=(10, 2), fontsize=9)
ax.set_xlim(0, 30); ax.set_ylim(0, 0.45)
khung(ax, "t (giờ sau khi tiêm)", "C (mg/ml)", "Nồng độ thuốc giảm dần và tiến tới 0.013")
ax.legend(loc="upper right", fontsize=10, frameon=False)
luu(fig, "b01-nong-do-thuoc")

# 10) Dân số dài hạn (câu 110, 294 và câu 270): đều tiến tới 100
P1 = lambda t: 20 * t / (t**2 + 10 * t + 5) - 60 / (2 * t + 1) + 100
P2 = lambda t: 200 / (t**2 + 10 * t + 5) - 80 / (3 * t + 1) + 100
assert gan(P1(0), 40) and gan(P2(0), 60)
assert abs(P1(1e6) - 100) < 1e-3 and abs(P2(1e6) - 100) < 1e-3
fig, ax = plt.subplots(figsize=(6.4, 3.8))
tt = np.linspace(0, 60, 600)
ax.plot(tt, P1(tt), lw=2, color="#1f77b4", label=r"câu 110, 294: $\dfrac{20t}{t^2+10t+5}-\dfrac{60}{2t+1}+100$")
ax.plot(tt, P2(tt), lw=2, color="#2e7d32", label=r"câu 270: $\dfrac{200}{t^2+10t+5}-\dfrac{80}{3t+1}+100$")
ax.axhline(100, color="#c62828", ls="--", lw=1.2)
ax.text(40, 102, "y = 100 (dân số dài hạn)", color="#c62828", fontsize=9)
ax.set_xlim(0, 60); ax.set_ylim(30, 110)
khung(ax, "t (năm kể từ hiện tại)", "P (nghìn người)", "Hai phân thức tiến về 0, chỉ còn lại hằng số 100")
ax.legend(loc="lower right", fontsize=9, frameon=False)
luu(fig, "b01-dan-so-dai-han")
