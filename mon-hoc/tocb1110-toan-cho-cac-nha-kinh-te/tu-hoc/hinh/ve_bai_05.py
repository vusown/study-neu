#!/usr/bin/env python3
"""Hình cho Bài 5 (Một số ứng dụng của đạo hàm, Phần 2) — giáo trình tự học TOCB1110.
Chạy: python3 hinh/ve_bai_05.py  (từ thư mục tu-hoc) -> hinh/b05-*.png
Mọi điểm đánh dấu tính từ chính hàm số; assert kiểm tra các số then chốt khớp lời giải.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "figure.facecolor": "white"})

XANH, DO, CAM, TIM, XAM = "#1f77b4", "#d62728", "#ff7f0e", "#6a3d9a", "#888888"


def khung(ax, xl, yl, title):
    ax.axhline(0, color="black", lw=0.7, zorder=0)
    ax.axvline(0, color="black", lw=0.7, zorder=0)
    ax.grid(True, lw=0.4, alpha=0.5)
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.set_title(title)


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, ten + ".png"), dpi=150)
    plt.close(fig)
    print("đã lưu", ten)


def diem(ax, x, y, nhan, mau="k", dx=8, dy=8):
    ax.plot(x, y, "o", color=mau, ms=6, zorder=5)
    ax.annotate(nhan, (x, y), textcoords="offset points", xytext=(dx, dy), fontsize=9, color=mau)


def gan(a, b, tol=1e-6):
    return abs(a - b) < tol


# ---------- 5.1.a cực trị tuyệt đối trên đoạn đóng ----------
def doan(f, a, b, tu_toi_han, ten, title, ngoai=None, xmin=None, xmax=None):
    """Vẽ f trên đoạn [a,b] (đậm) và phần ngoài đoạn (mờ); đánh dấu mút, số tới hạn."""
    lo = a - 1 if xmin is None else xmin
    hi = b + 1 if xmax is None else xmax
    xs = np.linspace(lo, hi, 500)
    xd = np.linspace(a, b, 400)
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.plot(xs, f(xs), color=XAM, lw=1, ls="--", label="ngoài đoạn đang xét")
    ax.plot(xd, f(xd), color=XANH, lw=2.2, label=f"trên đoạn [{a}; {b}]")
    ax.axvspan(a, b, color=XANH, alpha=0.06)
    ung = [a, b] + list(tu_toi_han)
    vals = {x: f(x) for x in ung}
    xmax_, xmin_ = max(vals, key=vals.get), min(vals, key=vals.get)
    for x in ung:
        if x == xmax_:
            diem(ax, x, vals[x], f"cực đại tuyệt đối ({x}; {vals[x]:g})", DO)
        elif x == xmin_:
            diem(ax, x, vals[x], f"cực tiểu tuyệt đối ({x}; {vals[x]:g})", TIM, dy=-14)
        else:
            diem(ax, x, vals[x], f"({x}; {vals[x]:g})", "k")
    if ngoai is not None:
        diem(ax, ngoai, f(ngoai), f"x = {ngoai} ngoài đoạn, loại", XAM, dy=-14)
    khung(ax, "x", "f(x)", title)
    ax.legend(fontsize=8, loc="best")
    luu(fig, ten)
    return vals


# Câu 38
f38 = lambda x: 2 * x**3 + 3 * x**2 - 12 * x - 7
v = doan(f38, -3, 0, [-2], "b05-c38-doan",
         r"Câu 38: $f(x)=2x^3+3x^2-12x-7$ trên $-3\leq x\leq 0$", ngoai=1, xmin=-3.6, xmax=1.6)
assert v == {-3: 2, 0: -7, -2: 13} and f38(1) == -14

# Câu 144
f144 = lambda x: x**3 - 6 * x**2 + 9 * x + 1
v = doan(f144, 1, 5, [3], "b05-c144-doan",
         r"Câu 144: $f(x)=x^3-6x^2+9x+1$ trên $1\leq x\leq 5$", xmin=-0.3, xmax=5.3)
assert v == {1: 5, 5: 21, 3: 1}

# Câu 264
f264 = lambda x: x**3 - 3 * x**2 - 9 * x + 5
v = doan(f264, -2, 1, [-1], "b05-c264-doan",
         r"Câu 264: $f(x)=x^3-3x^2-9x+5$ trên $-2\leq x\leq 1$", xmin=-2.6, xmax=3.6, ngoai=3)
assert v == {-2: 3, 1: -6, -1: 10} and f264(3) == -22

# ---------- 5.1.b khoảng không đóng ----------
f39 = lambda x: x**2 + 16 / x
xs = np.linspace(0.6, 5, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(xs, f39(xs), color=XANH, lw=2.2, label=r"$f(x)=x^2+\frac{16}{x}$, $x>0$")
assert gan(f39(2), 12) and gan(2 * 2 - 16 / 2**2, 0) and gan(2 + 32 / 2**3, 6)
diem(ax, 2, f39(2), "cực tiểu tuyệt đối (2; 12)", TIM, dy=-16)
ax.annotate("tăng vô hạn khi x → 0⁺", (0.75, f39(0.75)), xytext=(1.2, 26), fontsize=9,
            arrowprops=dict(arrowstyle="->", color=XAM))
ax.annotate("tăng vô hạn khi x → +∞", (4.8, f39(4.8)), xytext=(2.8, 30), fontsize=9,
            arrowprops=dict(arrowstyle="->", color=XAM))
ax.set_ylim(0, 35)
khung(ax, "x", "f(x)", r"Câu 39: chỉ có cực tiểu tuyệt đối, không có cực đại tuyệt đối")
ax.legend(fontsize=9, loc="lower right")
luu(fig, "b05-c39-khoang-mo")

f271 = lambda x: 2 * x + 32 / x
xs = np.linspace(-14, -1.2, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(xs, f271(xs), color=XANH, lw=2.2, label=r"$f(x)=2x+\frac{32}{x}$, $x<0$")
assert gan(f271(-4), -16) and gan(2 - 32 / 16, 0) and gan(64 / (-4) ** 3, -1)
diem(ax, -4, f271(-4), "cực đại tuyệt đối (−4; −16)", DO, dy=10)
ax.annotate("giảm vô hạn khi x → −∞", (-13.5, f271(-13.5)), xytext=(-13, -45), fontsize=9,
            arrowprops=dict(arrowstyle="->", color=XAM))
ax.annotate("giảm vô hạn khi x → 0⁻", (-1.3, f271(-1.3)), xytext=(-6, -42), fontsize=9,
            arrowprops=dict(arrowstyle="->", color=XAM))
ax.set_ylim(-50, 0)
khung(ax, "x", "f(x)", "Câu 271: chỉ có cực đại tuyệt đối, không có cực tiểu tuyệt đối")
ax.legend(fontsize=9, loc="lower center")
luu(fig, "b05-c271-khoang-mo")

# ---------- 5.2 phân tích cận biên ----------
# Câu 40a: R, C, P
R40 = lambda q: q * (22.2 - 1.2 * q)
C40 = lambda q: 0.4 * q**2 + 3 * q + 40
q = np.linspace(0, 16, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(q, R40(q), color=XANH, lw=2, label=r"doanh thu $R(q)=q(22.2-1.2q)$")
ax.plot(q, C40(q), color=CAM, lw=2, label=r"chi phí $C(q)=0.4q^2+3q+40$")
ax.plot(q, R40(q) - C40(q), color=DO, lw=2, label=r"lợi nhuận $P(q)=R(q)-C(q)$")
assert gan(-2.4 * 6 + 22.2, 0.8 * 6 + 3) and gan(R40(6), 90) and gan(C40(6), 72.4) and gan(R40(6) - C40(6), 17.6)
diem(ax, 6, R40(6) - C40(6), "P lớn nhất tại q = 6: P = 17.6", DO, dy=10)
ax.vlines(6, R40(6) - C40(6), R40(6), color=DO, ls=":")
khung(ax, "q (nghìn đơn vị)", "nghìn đô la", "Câu 40a: lợi nhuận lớn nhất khi R'(q) = C'(q), tại q = 6")
ax.legend(fontsize=8, loc="upper left")
luu(fig, "b05-c40a-loi-nhuan")

# Câu 40b: A(q) và C'(q)
A40 = lambda q: C40(q) / q
q = np.linspace(2, 25, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(q, A40(q), color=XANH, lw=2, label=r"chi phí bình quân $A(q)=0.4q+3+\frac{40}{q}$")
ax.plot(q, 0.8 * q + 3, color=CAM, lw=2, label=r"chi phí cận biên $C'(q)=0.8q+3$")
assert gan(A40(10), 11) and gan(0.8 * 10 + 3, 11)
diem(ax, 10, 11, "A = C' tại q = 10 (A nhỏ nhất = 11)", DO, dx=6, dy=-16)
ax.set_ylim(0, 25)
khung(ax, "q (nghìn đơn vị)", "nghìn đô la / nghìn đơn vị",
      "Câu 40b: chi phí bình quân nhỏ nhất tại giao điểm A = C'")
ax.legend(fontsize=8, loc="upper center")
luu(fig, "b05-c40b-chi-phi-binh-quan")

# Câu 145: A(n) với n nguyên
A145 = lambda n: 3 * n + 240 + 900 / n
n = np.linspace(10, 26, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(n, A145(n), color=XANH, lw=2, label=r"$A(n)=3n+240+\frac{900}{n}$")
assert gan(round(A145(17), 2), 343.94) and gan(A145(18), 344) and A145(17) < A145(18)
assert A145(17) < A145(16) and A145(17) < A145(19)
for k, c in [(16, "k"), (17, DO), (18, "k"), (19, "k")]:
    ax.plot(k, A145(k), "o", color=c, ms=6, zorder=5)
    ax.annotate(f"n={k}: {A145(k):.2f}", (k, A145(k)), textcoords="offset points",
                xytext=(-20, 10 if k % 2 else -16), fontsize=8, color=c)
ax.axvline(np.sqrt(300), color=XAM, ls=":", lw=1)
ax.text(np.sqrt(300) + 0.1, 352, r"$\sqrt{300}\approx 17.32$", fontsize=8, color=XAM)
ax.set_ylim(340, 356)
khung(ax, "n (số tầng)", "nghìn đô la / tầng", "Câu 145: so A(17) và A(18) vì số tầng phải nguyên")
ax.legend(fontsize=9, loc="upper right")
luu(fig, "b05-c145-so-tang")

# Câu 182: P(x)=100x/(x^2+25)
P182 = lambda x: 100 * x / (x**2 + 25)
x = np.linspace(0, 30, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, P182(x), color=XANH, lw=2, label=r"$P(x)=\frac{100x}{x^2+25}$")
assert gan(P182(5), 10) and gan(P182(10), 8) and gan(P182(3), 300 / 34)
diem(ax, 5, 10, "lớn nhất (5; 10)", DO)
for k in (3, 10, 25):
    ax.plot(k, P182(k), "o", color=XAM, ms=4)
    ax.annotate(f"P({k}) ≈ {P182(k):.2f}", (k, P182(k)), textcoords="offset points", xytext=(4, 6),
                fontsize=8, color=XAM)
khung(ax, "x (tháng)", "nghìn đô la", "Câu 182: lợi nhuận theo thời gian")
ax.legend(fontsize=9, loc="upper right")
luu(fig, "b05-c182-loi-nhuan")

# Câu 267: R(t)=(80t-t^2)/(t^2+80)
R267 = lambda t: (80 * t - t**2) / (t**2 + 80)
t = np.linspace(0, 40, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(t, R267(t), color=XANH, lw=2, label=r"$R(t)=\frac{80t-t^2}{t^2+80}$")
assert gan(R267(8), 4) and all(R267(8) >= R267(tt) for tt in t)
diem(ax, 8, 4, "lớn nhất (8; 4)", DO)
khung(ax, "t (tuần)", "triệu đô la", "Câu 267: doanh thu đạt tối đa ở tuần thứ 8")
ax.legend(fontsize=9, loc="upper right")
luu(fig, "b05-c267-doanh-thu")

# Câu 287: P(q) = -5q^2 + 32q - 75
P287 = lambda q: q * (37 - 2 * q) - (3 * q**2 + 5 * q + 75)
q = np.linspace(0, 6.4, 300)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(q, P287(q), color=DO, lw=2, label=r"$P(q)=-5q^2+32q-75$")
assert gan(P287(3.2), -23.8) and all(P287(3.2) >= P287(qq) for qq in q)
diem(ax, 3.2, P287(3.2), "cao nhất tại q = 3.2 (P = −23.8)", DO, dx=-60, dy=10)
for k in (3.0, 3.1, 3.3):
    ax.plot(k, P287(k), "o", color=XAM, ms=3)
khung(ax, "q (nghìn đơn vị)", "nghìn đô la", "Câu 287: đỉnh của parabol lợi nhuận")
ax.legend(fontsize=9, loc="lower center")
luu(fig, "b05-c287-loi-nhuan")

# ---------- 5.3 độ co giãn ----------
p = np.linspace(0, np.sqrt(300), 400)
R41 = lambda p: p * (300 - p**2)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(p, R41(p), color=XANH, lw=2, label=r"$R(p)=p(300-p^2)$")
pl, pr = np.linspace(0, 10, 100), np.linspace(10, np.sqrt(300), 100)
ax.fill_between(pl, 0, R41(pl), color="#2ca02c", alpha=0.15, label="E < 1: không co giãn, R tăng")
ax.fill_between(pr, 0, R41(pr), color=DO, alpha=0.12, label="E > 1: co giãn, R giảm")
E41 = lambda p: 2 * p**2 / (300 - p**2)
assert gan(E41(10), 1) and gan(R41(10), 2000) and gan(E41(5), 2 / 11)
diem(ax, 10, 2000, "E = 1: R lớn nhất (10; 2000)", DO, dx=-70, dy=8)
diem(ax, 5, R41(5), "p = 5: E ≈ 0.18", "k", dx=6, dy=-14)
ax.set_ylim(0, 2400)
khung(ax, "p (đô la / cuốn)", "R (đô la / ngày)", "Câu 41: doanh thu theo giá và độ co giãn")
ax.legend(fontsize=8, loc="upper left")
luu(fig, "b05-c41-doanh-thu-gia")

# Câu 143: E(p) cắt đường E = 1
E143 = lambda p: 0.02 * p**2 / (256 - 0.01 * p**2)
p = np.linspace(0, 140, 400)
p0 = np.sqrt(256 / 0.03)
assert gan(E143(p0), 1) and abs(p0 - 92.376) < 1e-3
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(p, E143(p), color=XANH, lw=2, label=r"$E(p)=\frac{0.02p^2}{256-0.01p^2}$")
ax.axhline(1, color=CAM, ls="--", lw=1.2, label="E = 1 (co giãn đơn vị)")
diem(ax, p0, 1, f"p ≈ {p0:.2f}", DO, dx=-70, dy=10)
ax.set_ylim(0, 3)
khung(ax, "p (đô la)", "E(p)", "Câu 143: giá tại đó cầu co giãn đơn vị")
ax.legend(fontsize=9, loc="upper left")
luu(fig, "b05-c143-co-gian-don-vi")

# ---------- 5.4 tối ưu ứng dụng ----------
P42 = lambda x: 75 / x + 300 / (15 - x)
x = np.linspace(1, 14, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, P42(x), color=XANH, lw=2, label=r"$P(x)=\frac{75}{x}+\frac{300}{15-x}$, $1\leq x\leq 14$")
assert gan(P42(5), 45) and gan(round(P42(1), 2), 96.43) and gan(round(P42(14), 2), 305.36)
diem(ax, 5, 45, "nhỏ nhất (5; 45)", DO, dy=-16)
diem(ax, 1, P42(1), "mút x = 1: 96.43", "k")
diem(ax, 14, P42(14), "mút x = 14: 305.36", "k", dx=-110, dy=-4)
khung(ax, "x (dặm, khoảng cách tới nhà máy A)", "P (ppm)", "Câu 42: tổng ô nhiễm theo vị trí ngôi nhà")
ax.legend(fontsize=9, loc="upper center")
luu(fig, "b05-c42-o-nhiem")

R43 = lambda x: (35 + x) * (60 - x)
x = np.linspace(0, 15, 300)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, R43(x), color=XANH, lw=2, label=r"$R(x)=(35+x)(60-x)$, $0\leq x\leq 15$")
assert R43(12) == R43(13) == 2256 and R43(0) == 2100 and R43(15) == 2250 and gan(R43(12.5), 2256.25)
for k, c in [(0, "k"), (12, DO), (13, DO), (15, "k")]:
    diem(ax, k, R43(k), f"x={k}: {R43(k)}", c, dx=-40 if k == 15 else 4, dy=-14 if k in (0, 15) else 8)
ax.axvline(12.5, color=XAM, ls=":", lw=1)
ax.set_ylim(2050, 2300)
khung(ax, "x (số người vượt quá 35)", "R (đô la)", "Câu 43: doanh thu xe buýt, x phải nguyên")
ax.legend(fontsize=9, loc="lower center")
luu(fig, "b05-c43-xe-buyt")

P142 = lambda x: (8 + 2 * x) * (1000 - 100 * x)
x = np.linspace(0, 10, 300)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, P142(x), color=XANH, lw=2, label=r"$P(x)=(8+2x)(1000-100x)$")
assert P142(3) == 9800 and P142(2) == 9600 and P142(2.5) == 9750 and P142(3.5) == 9750
diem(ax, 3, 9800, "x = 3 (giá 26): 9800", DO, dy=8)
for k, g in [(2, 24), (2.5, 25), (3.5, 27)]:
    ax.plot(k, P142(k), "o", color=XAM, ms=4)
    ax.annotate(f"giá {g}", (k, P142(k)), textcoords="offset points", xytext=(-14, -14), fontsize=8, color=XAM)
khung(ax, "x (số lần tăng giá 2 đô la)", "đô la / tháng", "Câu 142: lợi nhuận theo số lần tăng giá")
ax.legend(fontsize=9, loc="lower center")
luu(fig, "b05-c142-loi-nhuan")

R261 = lambda x: (40 + x) * (80 - x)
x = np.linspace(0, 20, 300)
xx = np.linspace(20, 28, 100)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, R261(x), color=XANH, lw=2, label=r"$R(x)=(40+x)(80-x)$, $0\leq x\leq 20$")
ax.plot(xx, R261(xx), color=XAM, lw=1, ls="--", label="ngoài sức chứa tàu")
assert R261(20) == 3600 and R261(0) == 3200 and 40 - 2 * 20 == 0
diem(ax, 20, 3600, "x = 20: 60 người, 3600", DO, dx=-120, dy=6)
diem(ax, 0, 3200, "x = 0: 3200", "k", dy=6)
khung(ax, "x (số người vượt quá 40)", "R (đô la)", "Câu 261: doanh thu thuê tàu")
ax.legend(fontsize=9, loc="lower right")
luu(fig, "b05-c261-thue-tau")

P290 = lambda x: 80 / x + 720 / (18 - x)
x = np.linspace(1, 16, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, P290(x), color=XANH, lw=2, label=r"$P(x)=\frac{80}{x}+\frac{720}{18-x}$, $1\leq x\leq 16$")
assert gan(P290(4.5), 80 / 4.5 + 720 / 13.5) and all(P290(4.5) <= P290(t) for t in x)
diem(ax, 4.5, P290(4.5), f"nhỏ nhất (4.5; {P290(4.5):.2f})", DO, dy=-16)
for k in (10, 12.5, 13.5):
    ax.plot(k, P290(k), "o", color=XAM, ms=4)
    ax.annotate(f"x={k}: {P290(k):.1f}", (k, P290(k)), textcoords="offset points", xytext=(-60, 4),
                fontsize=8, color=XAM)
ax.set_ylim(0, 380)
khung(ax, "x (dặm, khoảng cách tới nhà máy A)", "P (ppm)", "Câu 290: tổng ô nhiễm, miền 1 ≤ x ≤ 16")
ax.legend(fontsize=9, loc="upper center")
luu(fig, "b05-c290-o-nhiem")

print("Mọi assert đều qua.")
