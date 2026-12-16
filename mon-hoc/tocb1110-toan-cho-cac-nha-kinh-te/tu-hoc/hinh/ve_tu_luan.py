"""Vẽ hình cho PDF tự luận (00-tu-hoc-tu-luan.pdf).
Mọi hình cùng khổ 7 x 3,3 inch, cùng cỡ chữ, để khi in cùng chiều rộng thì to nhỏ đều nhau.
Chạy: python3 ve_tu_luan.py (trong thư mục hinh/)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 11,
                     "axes.labelsize": 10, "legend.fontsize": 9, "xtick.labelsize": 9, "ytick.labelsize": 9})
KHO = (7, 3.3)
XANH, CAM, DO = "#1f5f8b", "#e07b00", "#c62828"


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(f"tl-{ten}.png", dpi=200)
    plt.close(fig)


# 1. Đạo hàm là độ dốc: y = x^2, tiếp tuyến tại x = 1 có hệ số góc 2
f = lambda x: x**2
fig, ax = plt.subplots(figsize=KHO)
xs = np.linspace(-2, 2.2, 300)
ax.plot(xs, f(xs), color=XANH, lw=2, label=r"$y = x^2$")
ax.plot(xs, 2 * xs - 1, color=CAM, lw=1.5, ls="--", label=r"tiếp tuyến tại $x=1$: $y = 2x - 1$")
assert abs(f(1) - (2 * 1 - 1)) < 1e-12
ax.plot([1], [1], "o", color=DO)
ax.annotate("độ dốc = f'(1) = 2", (1, 1), (1.25, -0.6), arrowprops=dict(arrowstyle="->"))
ax.annotate("f' < 0: đi xuống", (-1.2, f(-1.2)), (-1.55, 3.9))
ax.annotate("f' > 0: đi lên", (1.7, f(1.7)), (0.95, 3.9))
ax.axhline(0, color="#999", lw=0.8); ax.axvline(0, color="#999", lw=0.8)
ax.set_ylim(-1.5, 4.8); ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="lower left")
ax.set_title("Đạo hàm cho biết độ dốc của đồ thị tại từng điểm")
ax.grid(alpha=0.3); luu(fig, "dao-ham-do-doc")

# 2. Đồ thị câu 1 đề 12/12/2026: y = (2x-1)^2 (1-3x)^3
f = lambda x: (2 * x - 1) ** 2 * (1 - 3 * x) ** 3
fig, ax = plt.subplots(figsize=KHO)
xs = np.linspace(0.27, 0.545, 400)
ax.plot(xs, f(xs) * 1000, color=XANH, lw=2)
diem = [(1 / 3, "x = 1/3: y' = 0 nhưng\nkhông đổi dấu, không là cực trị", (0.275, -0.9)),
        (13 / 30, "cực tiểu (13/30; −3/6250)", (0.36, -1.35)),
        (1 / 2, "cực đại (1/2; 0)", (0.47, 0.45))]
assert abs(f(13 / 30) - (-3 / 6250)) < 1e-12 and f(0.5) == 0 and abs(f(1 / 3)) < 1e-12
for x0, nhan, vt in diem:
    ax.plot([x0], [f(x0) * 1000], "o", color=DO)
    ax.annotate(nhan, (x0, f(x0) * 1000), vt, arrowprops=dict(arrowstyle="->"))
ax.axhline(0, color="#999", lw=0.8)
ax.set_xlabel("x"); ax.set_ylabel("y × 1000")
ax.set_title(r"Đồ thị $y = (2x-1)^2(1-3x)^3$: giảm, tăng trên (13/30; 1/2), rồi giảm")
ax.set_ylim(-1.6, 1.0); ax.grid(alpha=0.3); luu(fig, "d1-do-thi-1212")

# 3. Tích phân câu 2 đề 12/12/2026: diện tích dưới y = (1-x)e^{-2x} trên [0; 1]
f = lambda x: (1 - x) * np.exp(-2 * x)
fig, ax = plt.subplots(figsize=KHO)
xs = np.linspace(-0.05, 1.15, 300); xa = np.linspace(0, 1, 300)
ax.plot(xs, f(xs), color=XANH, lw=2, label=r"$y = (1-x)e^{-2x}$")
ax.fill_between(xa, f(xa), color=XANH, alpha=0.2, label=r"diện tích $= I \approx 0{,}2838$")
I = np.trapezoid(f(xa), xa)
assert abs(I - (1 + np.exp(-2)) / 4) < 1e-5
ax.plot([0, 1], [f(0), f(1)], "o", color=DO)
ax.annotate("x = 0: y = 1", (0, 1), (0.12, 0.9))
ax.annotate("x = 1: y = 0", (1, 0), (0.78, 0.25), arrowprops=dict(arrowstyle="->"))
ax.axhline(0, color="#999", lw=0.8)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper right")
ax.set_title("Tích phân xác định = diện tích có dấu dưới đường cong")
ax.grid(alpha=0.3); luu(fig, "d2-dien-tich-1212")

# 4. Cực trị không điều kiện: đường mức của w = 5x^2 + 2xy + 3y^2 - x + 3y + 1
w = lambda x, y: 5 * x**2 + 2 * x * y + 3 * y**2 - x + 3 * y + 1
X, Y = np.meshgrid(np.linspace(-0.9, 2.4, 300), np.linspace(-1.7, 0.6, 300))
fig, ax = plt.subplots(figsize=KHO)
cs = ax.contour(X, Y, w(X, Y), levels=[0.1, 0.5, 1, 2, 3], cmap="viridis")
ax.clabel(cs, fontsize=8, fmt=lambda v: f"w = {v:g}".replace(".", ","))
mx, my = 3 / 14, -4 / 7
assert abs(w(mx, my) - 1 / 28) < 1e-12
ax.plot([mx], [my], "o", color=DO)
ax.annotate("M(3/14; −4/7)\nw nhỏ nhất = 1/28", (mx, my), (1.25, -1.0), arrowprops=dict(arrowstyle="->"))
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_aspect("equal")
ax.set_title("Đường mức của w: các vòng khép quanh M, càng ra xa w càng lớn")
luu(fig, "d3a-duong-muc")

# 5. Lagrange câu 3 đề 12/12/2026: đường ngân sách 2x + 5y = 320 tiếp xúc đường bàng quan tại (40; 48)
U = lambda x, y: 80 * x**0.25 * y**0.75
Umax = U(40, 48)
assert 2 * 40 + 5 * 48 == 320 and abs(Umax - 3668.9003) < 1e-3
fig, ax = plt.subplots(figsize=KHO)
xs = np.linspace(1, 160, 400)
ax.plot(xs, (320 - 2 * xs) / 5, color=XANH, lw=2, label="đường ngân sách 2x + 5y = 320")
ax.fill_between(xs, (320 - 2 * xs) / 5, color=XANH, alpha=0.08)
for muc, mau, nhan in [(Umax, CAM, "U = 3668,9 (lớn nhất mua được)"), (3000, "#888", "U = 3000 (thấp hơn)")]:
    yq = (muc / (80 * xs**0.25)) ** (4 / 3)
    ax.plot(xs, yq, color=mau, lw=1.8 if mau == CAM else 1.2, ls="-" if mau == CAM else "--", label=nhan)
ax.plot([40], [48], "o", color=DO)
ax.annotate("điểm tối ưu (40; 48)", (40, 48), (58, 60), arrowprops=dict(arrowstyle="->"))
ax.set_xlim(0, 165); ax.set_ylim(0, 75)
ax.set_xlabel("x: số đơn vị hàng hóa thứ nhất"); ax.set_ylabel("y: hàng hóa thứ hai")
ax.set_title("Lagrange: đường bàng quan cao nhất chạm đường ngân sách tại (40; 48)")
ax.legend(loc="lower left"); ax.grid(alpha=0.3); luu(fig, "d3b-ngan-sach-1212")
print("Đã vẽ 5 hình tl-*.png")
