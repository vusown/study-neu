#!/usr/bin/env python3
"""Hình Bài 10 (hàm hai biến, đạo hàm riêng) cho PDF1 tự học.
Chạy: python3 hinh/ve_bai_10.py  (ghi hinh/b10-*.png cạnh file này)
Mọi điểm đánh dấu tính từ chính hàm số; các assert kiểm tra số khớp lời giải.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "font.family": "DejaVu Sans",
                     "savefig.facecolor": "white", "figure.facecolor": "white"})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, name + ".png"), dpi=150)
    plt.close(fig)
    print("đã vẽ", name)


def grid2d(ax, xl, yl):
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.grid(True, alpha=0.3)


# ---------------------------------------------------------------- 1) Câu 81: z = x² + y²
f = lambda x, y: x**2 + y**2
fig = plt.figure(figsize=(9.6, 4.2))
ax = fig.add_subplot(1, 2, 1, projection="3d")
g = np.linspace(-3.2, 3.2, 60)
X, Y = np.meshgrid(g, g)
ax.plot_surface(X, Y, f(X, Y), cmap="Blues", alpha=0.55, linewidth=0)
t = np.linspace(0, 2*np.pi, 200)
colors = {1: "#2b8a3e", 4: "#e67700", 9: "#c92a2a"}
for C, col in colors.items():
    r = np.sqrt(C)
    xs, ys = r*np.cos(t), r*np.sin(t)
    assert np.allclose(f(xs, ys), C)          # đường mức nằm đúng trên mặt ở độ cao C
    ax.plot(xs, ys, C, color=col, lw=2)       # giao tuyến với mặt phẳng z = C
    ax.plot(xs, ys, 0, color=col, lw=1.5, ls="--")  # hình chiếu xuống mặt phẳng xy
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
ax.set_title(r"Mặt cong $z = x^2 + y^2$ (paraboloid)")
ax.view_init(elev=22, azim=-55)
ax2 = fig.add_subplot(1, 2, 2)
for C, col in colors.items():
    r = np.sqrt(C)
    ax2.plot(r*np.cos(t), r*np.sin(t), color=col, lw=2, label=f"C = {C}: bán kính {r:g}")
ax2.plot(0, 0, "ko")
ax2.set_aspect("equal"); ax2.set_xlim(-3.6, 3.6); ax2.set_ylim(-3.6, 3.6)
grid2d(ax2, "x", "y")
ax2.set_title(r"Đường mức $x^2 + y^2 = C$ (nhìn từ trên xuống)")
ax2.legend(fontsize=8, loc="upper right")
save(fig, "b10-paraboloid-duong-muc")

# ---------------------------------------------------------------- 2) Câu 191: f = 0.6x + 0.3y qua (4, 7)
f = lambda x, y: 0.6*x + 0.3*y
C0 = f(4, 7)
assert abs(C0 - 4.5) < 1e-12
x = np.linspace(0, 9, 100)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for C in (1.5, 3.0, 6.0):
    ax.plot(x, (C - 0.6*x)/0.3, color="gray", lw=1, ls="--")
    ax.text(0.15, C/0.3 + 0.3, f"C = {C:g}", color="gray", fontsize=8)
yline = 15 - 2*x
assert np.allclose(f(x, yline), 4.5)          # y = 15 − 2x đúng là đường mức C = 4.5
ax.plot(x, yline, color="#c92a2a", lw=2.2, label=r"$C = 4.5$: $y = 15 - 2x$")
ax.plot(4, 7, "ko")
ax.annotate("(4, 7)", (4, 7), xytext=(8, 4), textcoords="offset points")
ax.set_xlim(0, 9); ax.set_ylim(0, 22)
grid2d(ax, "x", "y")
ax.set_title(r"Đường mức của $f(x, y) = 0.6x + 0.3y$ là các đường thẳng song song")
ax.legend(loc="upper right")
save(fig, "b10-duong-muc-tuyen-tinh")

# ---------------------------------------------------------------- 3) Câu 296: U = x^(2/3) y^(1/2), (27, 36)
U = lambda x, y: x**(2/3)*y**0.5
U0 = U(27, 36)
assert abs(U0 - 54) < 1e-9
fig = plt.figure(figsize=(9.6, 4.2))
ax = fig.add_subplot(1, 2, 1, projection="3d")
gx = np.linspace(0.5, 60, 50); gy = np.linspace(0.5, 70, 50)
X, Y = np.meshgrid(gx, gy)
ax.plot_surface(X, Y, U(X, Y), cmap="Greens", alpha=0.55, linewidth=0)
ax.plot([27, 27], [36, 36], [0, U0], color="k", ls=":")
ax.scatter([27], [36], [U0], color="#c92a2a", s=30)
ax.text(27, 36, U0 + 8, "(27, 36, 54)", color="#c92a2a")
xc = np.linspace(17, 60, 100); yc = (U0/xc**(2/3))**2
assert np.allclose(U(xc, yc), U0)
ax.plot(xc, yc, U0, color="#c92a2a", lw=2)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("U")
ax.set_zlim(0, 130); ax.set_ylim(0, 70)
ax.set_title(r"Mặt lợi ích $U = x^{2/3}y^{1/2}$")
ax.view_init(elev=22, azim=-120)
ax2 = fig.add_subplot(1, 2, 2)
cs = ax2.contour(X, Y, U(X, Y), levels=[20, 40, 54, 80, 100], colors=["gray"]*2 + ["#c92a2a"] + ["gray"]*2)
ax2.clabel(cs, fmt="%g", fontsize=8)
ax2.plot(27, 36, "o", color="#c92a2a")
ax2.annotate("(27, 36): U = 54", (27, 36), xytext=(8, 6), textcoords="offset points", color="#c92a2a")
grid2d(ax2, "x (hàng hóa 1)", "y (hàng hóa 2)")
ax2.set_title("Đường mức (đường bàng quan) của U")
save(fig, "b10-mat-loi-ich")

# ---------------------------------------------------------------- 4) Câu 83: x^(3/2) y = 1280 qua (16, 20)
U = lambda x, y: x**1.5*y
assert abs(U(16, 20) - 1280) < 1e-9
x = np.linspace(5, 60, 300)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for C in (640, 2560, 3840):
    ax.plot(x, C/x**1.5, color="gray", lw=1, ls="--")
    ax.text(45, C/45**1.5 + 1.5, f"U = {C:,}".replace(",", "."), color="gray", fontsize=8)
yb = 1280*x**-1.5
assert np.allclose(U(x, yb), 1280)
ax.plot(x, yb, color="#1971c2", lw=2.2, label=r"$x^{3/2}y = 1280$, tức $y = 1280x^{-3/2}$")
ax.plot(16, 20, "ko")
ax.annotate("(16, 20)", (16, 20), xytext=(8, 6), textcoords="offset points")
ax.set_xlim(0, 60); ax.set_ylim(0, 90)
grid2d(ax, "x (hàng hóa 1)", "y (hàng hóa 2)")
ax.set_title("Đường bàng quan qua giỏ hàng (16, 20)")
ax.legend(loc="upper right")
save(fig, "b10-bang-quan")

# ---------------------------------------------------------------- 5) Câu 84: 3x + 2y = 70
Q = lambda x, y: 3*x + 2*y
assert Q(10, 20) == 70 and Q(12, 17) == 70
x = np.linspace(0, 70/3, 50)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, (70 - 3*x)/2, color="#1971c2", lw=2.2, label=r"Đường đẳng lượng $3x + 2y = 70$")
for C in (40, 100):
    xx = np.linspace(0, C/3, 50)
    ax.plot(xx, (C - 3*xx)/2, color="gray", lw=1, ls="--")
    ax.text(C/3 - 1, 1, f"Q = {C}", color="gray", fontsize=8, ha="right")
ax.plot([10, 12], [20, 17], "o", color="#c92a2a")
ax.annotate("(10, 20) hiện tại", (10, 20), xytext=(-100, 4), textcoords="offset points")
ax.annotate("(12, 17)", (12, 17), xytext=(8, -2), textcoords="offset points")
ax.annotate("", xy=(12, 20), xytext=(10, 20), arrowprops=dict(arrowstyle="->", color="#2b8a3e"))
ax.annotate("", xy=(12, 17), xytext=(12, 20), arrowprops=dict(arrowstyle="->", color="#c92a2a"))
ax.text(10.3, 21.2, "x + 2", color="#2b8a3e", fontsize=8)
ax.text(12.5, 18.8, "y − 3", color="#c92a2a", fontsize=8)
ax.set_xlim(0, 35); ax.set_ylim(0, 52)
grid2d(ax, "x (lao động lành nghề)", "y (lao động giản đơn)")
ax.set_title("Giữ sản lượng 70: x tăng 2 thì y phải giảm 3")
ax.legend(loc="upper right")
save(fig, "b10-dang-luong")

# ---------------------------------------------------------------- 6) Câu 298: lát cắt và độ dốc
f = lambda x, y: 2*x**0.8*y**0.2 + y
fy = lambda x, y: 0.4*x**0.8*y**-0.8 + 1
fx = lambda x, y: 1.6*x**-0.2*y**0.2
h = 1e-6
assert abs(fy(2, 2) - 1.4) < 1e-12 and abs((f(2, 2+h) - f(2, 2-h))/(2*h) - 1.4) < 1e-6
assert abs(fx(2, 2) - 1.6) < 1e-12 and abs((f(2+h, 2) - f(2-h, 2))/(2*h) - 1.6) < 1e-6
z0 = f(2, 2)
assert abs(z0 - 6) < 1e-12
fig = plt.figure(figsize=(9.6, 4.0))
ax = fig.add_subplot(1, 2, 1, projection="3d")
g = np.linspace(0.3, 4, 40)
X, Y = np.meshgrid(g, g)
ax.plot_surface(X, Y, f(X, Y), cmap="Blues", alpha=0.45, linewidth=0)
ax.plot(0*g + 2, g, f(2, g), color="#c92a2a", lw=2.5, label="lát cắt x = 2 (y thay đổi)")
ax.plot(g, 0*g + 2, f(g, 2), color="#2b8a3e", lw=2.5, label="lát cắt y = 2 (x thay đổi)")
ax.scatter([2], [2], [z0], color="k", s=25)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
ax.set_title(r"Mặt $z = 2x^{0.8}y^{0.2} + y$")
ax.legend(fontsize=7, loc="upper left")
ax.view_init(elev=20, azim=-60)
ax2 = fig.add_subplot(1, 2, 2)
ax2.plot(g, f(2, g), color="#c92a2a", lw=2, label=r"$z = f(2, y)$")
ax2.plot(g, z0 + 1.4*(g - 2), color="#c92a2a", ls="--", lw=1, label=r"tiếp tuyến, độ dốc $f'_y(2,2) = 1.4$")
ax2.plot(g, f(g, 2), color="#2b8a3e", lw=2, label=r"$z = f(x, 2)$")
ax2.plot(g, z0 + 1.6*(g - 2), color="#2b8a3e", ls="--", lw=1, label=r"tiếp tuyến, độ dốc $f'_x(2,2) = 1.6$")
ax2.plot(2, z0, "ko")
ax2.annotate("(2, 6)", (2, z0), xytext=(8, -12), textcoords="offset points")
grid2d(ax2, "biến đang thay đổi (y hoặc x)", "z")
ax2.set_title("Đạo hàm riêng = độ dốc của lát cắt")
ax2.legend(fontsize=7, loc="upper left")
save(fig, "b10-lat-cat-dao-ham-rieng")

# ---------------------------------------------------------------- 7) Câu 86: Q_K, Q_L tại (750, 991)
Q = lambda K, L: 50*K**0.4*L**0.6
QK = lambda K, L: 20*K**-0.6*L**0.6
QL = lambda K, L: 30*K**0.4*L**-0.4
assert abs(QK(750, 991) - 23.64) < 0.005 and abs(QL(750, 991) - 26.84) < 0.005
assert abs((Q(750+h, 991) - Q(750-h, 991))/(2*h) - QK(750, 991)) < 1e-3
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6))
K = np.linspace(600, 900, 100); L = np.linspace(850, 1130, 100)
q0 = Q(750, 991)
axs[0].plot(K, Q(K, 991), color="#1971c2", lw=2, label=r"$Q(K, 991)$")
axs[0].plot(K, q0 + QK(750, 991)*(K - 750), ls="--", color="#c92a2a", label=r"độ dốc $Q_K \approx 23.64$")
axs[0].plot(750, q0, "ko")
grid2d(axs[0], "K (nghìn USD), giữ L = 991", "Q")
axs[0].set_title("Lát cắt theo vốn")
axs[0].legend(fontsize=8)
axs[1].plot(L, Q(750, L), color="#1971c2", lw=2, label=r"$Q(750, L)$")
axs[1].plot(L, q0 + QL(750, 991)*(L - 991), ls="--", color="#c92a2a", label=r"độ dốc $Q_L \approx 26.84$")
axs[1].plot(991, q0, "ko")
grid2d(axs[1], "L (giờ lao động), giữ K = 750", "Q")
axs[1].set_title("Lát cắt theo lao động")
axs[1].legend(fontsize=8)
save(fig, "b10-san-luong-can-bien")

# ---------------------------------------------------------------- 8) Câu 91: xấp xỉ số gia so với thay đổi thực
U = lambda x, y: (2*x + 3)*(y + 5)
Ux, Uy = 2*(12 + 5), 2*27 + 3
assert (Ux, Uy) == (34, 57)
approx = Ux*3 + Uy*(-2)
real = U(30, 10) - U(27, 12)
assert approx == -12 and real == -24
fig, ax = plt.subplots(figsize=(6.4, 3.4))
bars = ax.bar(["34·(+3)\ncổ phiếu", "57·(−2)\ntrái phiếu", "ΔU xấp xỉ", "ΔU thực"],
              [Ux*3, Uy*(-2), approx, real], color=["#2b8a3e", "#c92a2a", "#1971c2", "gray"])
for b in bars:
    v = b.get_height()
    ax.text(b.get_x() + b.get_width()/2, v + (4 if v > 0 else -12), f"{v:g}", ha="center")
ax.axhline(0, color="k", lw=0.8)
ax.set_ylim(-135, 125)
ax.set_ylabel("thay đổi lợi ích")
ax.set_title("Câu 91c: ΔU ≈ 102 − 114 = −12")
ax.grid(True, axis="y", alpha=0.3)
save(fig, "b10-xap-xi-so-gia")
