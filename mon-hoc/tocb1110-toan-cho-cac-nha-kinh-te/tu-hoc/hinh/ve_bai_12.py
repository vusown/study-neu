# Vẽ hình Bài 12 (nhân tử Lagrange). Chạy: python3 hinh/ve_bai_12.py
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({'font.size': 10, 'axes.grid': True, 'grid.alpha': 0.3})


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, ten), dpi=150)
    plt.close(fig)


def cobb(A, a, b):
    return lambda x, y: A * x**a * y**b


def ve_ngan_sach(ten, A, a, b, p1, p2, I, x0, y0, tieu_de, them_diem=None, xmax=None, ymax=None):
    """Đường ngân sách p1 x + p2 y = I tiếp xúc đường bàng quan U = U* tại (x0, y0)."""
    U = cobb(A, a, b)
    # kiểm tra: điểm nằm trên đường ngân sách và là điểm tối ưu (tỉ số lợi ích cận biên = tỉ số giá)
    assert abs(p1 * x0 + p2 * y0 - I) < 1e-9
    Ux = A * a * x0**(a - 1) * y0**b
    Uy = A * b * x0**a * y0**(b - 1)
    assert abs(Ux / Uy - p1 / p2) < 1e-9
    Us = U(x0, y0)
    xmax = xmax or I / p1 * 1.05
    ymax = ymax or I / p2 * 1.1
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    xs = np.linspace(0, I / p1, 200)
    ax.plot(xs, (I - p1 * xs) / p2, color='tab:blue', lw=2,
            label=f'Đường ngân sách ${p1}x + {p2}y = {I}$')
    # đường bàng quan U = c: y = (c / (A x^a))^(1/b)
    xx = np.linspace(xmax * 0.02, xmax, 400)
    for c, kieu, nhan in [(0.8 * Us, ':', 'thấp hơn (mua được nhưng chưa tối ưu)'),
                          (Us, '-', f'$U = {Us:.2f}$ (cao nhất chạm được)'),
                          (1.2 * Us, '--', 'cao hơn (không đủ tiền)')]:
        yy = (c / (A * xx**a))**(1 / b)
        ax.plot(xx, yy, kieu, color='tab:red' if c == Us else 'gray', lw=1.6 if c == Us else 1.1,
                label='Đường bàng quan ' + nhan)
    ax.plot(x0, y0, 'ko', zorder=5)
    ax.annotate(f'Tối ưu $({x0:g};\\ {y0:g})$', (x0, y0), xytext=(x0 + xmax * 0.12, y0 - ymax * 0.4),
                arrowprops=dict(arrowstyle='->'))
    if them_diem:
        for nhan, (px, py) in them_diem.items():
            assert abs(p1 * px + p2 * py - I) < 1e-9  # phương án nằm trên đường ngân sách
            assert U(px, py) < Us                    # nhưng lợi ích thấp hơn
            ax.plot(px, py, 's', color='tab:green', ms=5, zorder=5)
            ax.annotate(nhan, (px, py), xytext=(4, 4) if nhan[0] != 'C' else (4, -12), textcoords='offset points', fontsize=8, color='tab:green')
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel('$x$ (đơn vị hàng hóa thứ nhất)')
    ax.set_ylabel('$y$ (đơn vị hàng hóa thứ hai)')
    ax.set_title(tieu_de)
    ax.legend(fontsize=7, loc='upper right')
    luu(fig, ten)
    return Us


# 1) Đề thi thật 12/12/2026: U = 80 x^0.25 y^0.75, 2x + 5y = 320 -> (40; 48), U ≈ 3668.9
Us = ve_ngan_sach('b12-de-that-327.png', 80, 0.25, 0.75, 2, 5, 320, 40, 48,
                  'Đề thật 12/12/2026: đường ngân sách tiếp xúc đường bàng quan', xmax=170, ymax=75)
assert abs(Us - 3668.9) < 0.05

# 2) Ví dụ 4: U = 10 x^0.6 y^0.4, 20x + 30y = 600 -> (18; 8)
Us = ve_ngan_sach('b12-vd4-loi-ich.png', 10, 0.6, 0.4, 20, 30, 600, 18, 8,
                  'Ví dụ 4: $U = 10x^{0.6}y^{0.4}$, ngân sách $20x + 30y = 600$', xmax=32, ymax=24)
assert abs(Us - 130.14) < 0.01

# 3) Câu 161: bốn phương án đều nằm trên đường ngân sách, chỉ D chạm đường bàng quan cao nhất
Us = ve_ngan_sach('b12-cau-161.png', 100, 0.25, 0.75, 2, 5, 280, 35, 42,
                  'Câu 161: cả 4 phương án đều tiêu hết 280, chỉ D tối ưu',
                  them_diem={'A (45; 38)': (45, 38), 'B (30; 44)': (30, 44), 'C (50; 36)': (50, 36)},
                  xmax=110, ymax=65)
assert abs(Us - 4012.86) < 0.01

# 4) Ví dụ 1: f = x^2 - y^2 trên đường tròn x^2 + y^2 = 4
fig, ax = plt.subplots(figsize=(6.4, 3.8))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(2 * np.cos(t), 2 * np.sin(t), color='tab:blue', lw=2.2, label='Ràng buộc $x^2 + y^2 = 4$')
X, Y = np.meshgrid(np.linspace(-3.2, 3.2, 400), np.linspace(-3, 3, 400))
F = X**2 - Y**2
cs = ax.contour(X, Y, F, levels=[-4, -2, 0, 2, 4], colors=['tab:red', 'gray', 'gray', 'gray', 'tab:green'],
                linewidths=[1.8, 0.8, 0.8, 0.8, 1.8])
ax.clabel(cs, fmt=lambda v: f'f={v:g}', fontsize=7)
f = lambda x, y: x**2 - y**2
for (px, py) in [(0, 2), (0, -2)]:
    assert f(px, py) == -4 and px**2 + py**2 == 4
    ax.plot(px, py, 'o', color='tab:red')
    ax.annotate(f'$({px};\\ {py})$, $f = -4$', (px, py), xytext=(8, -14 if py > 0 else 6), textcoords='offset points', fontsize=8)
for (px, py) in [(2, 0), (-2, 0)]:
    assert f(px, py) == 4
    ax.plot(px, py, 'o', color='tab:green')
    ax.annotate(f'$({px};\\ {py})$, $f = 4$', (px, py), xytext=(-30, 8), textcoords='offset points', fontsize=8)
ax.set_aspect('equal')
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-3, 3)
ax.set_xlabel('$x$')
ax.set_ylabel('$y$')
ax.set_title('Ví dụ 1: đường mức của $f = x^2 - y^2$ chạm đường tròn')
ax.legend(fontsize=7, loc='lower right')
luu(fig, 'b12-vd1-duong-tron.png')

# 5) Ví dụ 1 dạng 3D: mặt cong và đường cong nằm trên mặt phía trên đường tròn
fig = plt.figure(figsize=(6.4, 3.8))
ax = fig.add_subplot(111, projection='3d')
X, Y = np.meshgrid(np.linspace(-2.5, 2.5, 60), np.linspace(-2.5, 2.5, 60))
ax.plot_surface(X, Y, X**2 - Y**2, cmap='coolwarm', alpha=0.45, linewidth=0)
cx, cy = 2 * np.cos(t), 2 * np.sin(t)
ax.plot(cx, cy, np.full_like(t, -7), color='tab:blue', lw=1.5, label='Ràng buộc (vẽ dưới đáy)')
ax.plot(cx, cy, cx**2 - cy**2, color='k', lw=2.2, label='Giá trị $f$ dọc ràng buộc')
for (px, py) in [(2, 0), (-2, 0)]:
    ax.scatter(px, py, 4, color='tab:green', s=30)
for (px, py) in [(0, 2), (0, -2)]:
    ax.scatter(px, py, -4, color='tab:red', s=30)
assert np.isclose((cx**2 - cy**2).max(), 4) and np.isclose((cx**2 - cy**2).min(), -4, atol=1e-3)
ax.set_zlim(-7, 7)
ax.set_xlabel('$x$')
ax.set_ylabel('$y$')
ax.set_zlabel('$z = f(x, y)$')
ax.set_title('Đi trên mặt cong dọc ràng buộc: cao nhất 4, thấp nhất $-4$')
ax.legend(fontsize=7, loc='upper left')
luu(fig, 'b12-vd1-mat-cong.png')

# 6) Ví dụ 3: f = xy trên đường tròn x^2 + y^2 = 8
fig, ax = plt.subplots(figsize=(6.4, 3.8))
r = np.sqrt(8)
ax.plot(r * np.cos(t), r * np.sin(t), color='tab:blue', lw=2.2, label='Ràng buộc $x^2 + y^2 = 8$')
X, Y = np.meshgrid(np.linspace(-4.5, 4.5, 400), np.linspace(-3.6, 3.6, 400))
cs = ax.contour(X, Y, X * Y, levels=[-4, -2, 2, 4], colors=['tab:red', 'gray', 'gray', 'tab:green'],
                linewidths=[1.8, 0.8, 0.8, 1.8])
ax.clabel(cs, fmt=lambda v: f'xy={v:g}', fontsize=7)
for (px, py) in [(2, 2), (-2, -2), (-2, 2), (2, -2)]:
    assert px**2 + py**2 == 8
    mau = 'tab:green' if px * py == 4 else 'tab:red'
    ax.plot(px, py, 'o', color=mau)
    ax.annotate(f'$({px};\\ {py})$, $f = {px * py}$', (px, py), xytext=(6, 6), textcoords='offset points', fontsize=8)
ax.set_aspect('equal')
ax.set_xlim(-5, 5)
ax.set_ylim(-3.6, 3.6)
ax.set_xlabel('$x$')
ax.set_ylabel('$y$')
ax.set_title('Ví dụ 3: đường mức $xy = \\pm 4$ chạm đường tròn tại 4 điểm')
ax.legend(fontsize=7, loc='lower left')
luu(fig, 'b12-vd3-xy.png')

# 7) Câu 177: f = x^2 + y^2 với x + y = 2 -> (1; 1), f = 2
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(-1.5, 3.5, 100)
ax.plot(xs, 2 - xs, color='tab:blue', lw=2, label='Ràng buộc $x + y = 2$')
for c, mau in [(0.5, 'gray'), (2, 'tab:red'), (4.5, 'gray')]:
    ax.plot(np.sqrt(c) * np.cos(t), np.sqrt(c) * np.sin(t), color=mau, lw=1.8 if c == 2 else 0.9,
            label=f'$x^2 + y^2 = {c:g}$')
assert 1 + 1 == 2 and 1**2 + 1**2 == 2
ax.plot(1, 1, 'ko')
ax.annotate('Cực tiểu $(1;\\ 1)$, $f = 2$', (1, 1), xytext=(1.5, 1.9), arrowprops=dict(arrowstyle='->'))
for nhan, (px, py) in {'A': (1, -1), 'C': (-1, 1), 'D': (-1, -1)}.items():
    ax.plot(px, py, 'x', color='tab:green')
    ax.annotate(nhan, (px, py), xytext=(5, -10), textcoords='offset points', fontsize=8, color='tab:green')
ax.set_aspect('equal')
ax.set_xlim(-5.2, 3.5)
ax.set_ylim(-2.3, 2.5)
ax.set_xlabel('$x$')
ax.set_ylabel('$y$')
ax.set_title('Câu 177: đường tròn nhỏ nhất chạm đường thẳng $x + y = 2$')
ax.legend(fontsize=7, loc='upper left')
luu(fig, 'b12-cau-177.png')

# 8) Ví dụ 6 (rào ba mặt): f = x + 2y với xy = 5000 -> (100; 50), f = 200
fig, ax = plt.subplots(figsize=(6.4, 3.8))
xs = np.linspace(40, 260, 300)
ax.plot(xs, 5000 / xs, color='tab:blue', lw=2, label='Ràng buộc diện tích $xy = 5000$')
for c, mau in [(160, 'gray'), (200, 'tab:red'), (240, 'gray')]:
    ax.plot(xs, (c - xs) / 2, color=mau, lw=1.8 if c == 200 else 0.9, ls='-' if c == 200 else '--',
            label=f'Tổng rào $x + 2y = {c}$')
assert 100 * 50 == 5000 and 100 + 2 * 50 == 200
ax.plot(100, 50, 'ko')
ax.annotate('Tối ưu $(100;\\ 50)$, rào $200$ m', (100, 50), xytext=(130, 75), arrowprops=dict(arrowstyle='->'))
ax.set_xlim(40, 260)
ax.set_ylim(0, 120)
ax.set_xlabel('$x$ (m, cạnh dọc đường cao tốc)')
ax.set_ylabel('$y$ (m, cạnh vuông góc)')
ax.set_title('Ví dụ 6: đường $x + 2y = 200$ vừa chạm đường $xy = 5000$')
ax.legend(fontsize=7, loc='upper right')
luu(fig, 'b12-vd6-rao.png')

# 9) Ý nghĩa lambda (Ví dụ 8, 9): chi phí tối thiểu M theo thể tích k: M(k) = 288 (k/96)^(2/3)
M = lambda k: 288 * (k / 96)**(2 / 3)
dM = lambda k: 288 * (2 / 3) * (k / 96)**(-1 / 3) / 96
assert abs(M(96) - 288) < 1e-9 and abs(dM(96) - 2) < 1e-9          # lambda = 2 đúng như lời giải
assert abs(M(97) - 289.9965) < 1e-3                                 # giải lại chính xác
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ks = np.linspace(20, 170, 300)
ax.plot(ks, M(ks), color='tab:blue', lw=2, label='Chi phí tối thiểu $M(k)$')
ax.plot(ks, 288 + 2 * (ks - 96), '--', color='tab:red', label='Tiếp tuyến tại $k = 96$, độ dốc $\\lambda = 2$')
ax.plot(96, 288, 'ko')
ax.annotate('$k = 96$: $M = 288$', (96, 288), xytext=(40, 320), arrowprops=dict(arrowstyle='->'))
ax.plot(97, 290, 's', color='tab:red')
ax.annotate('$k = 97$: $M \\approx 288 + 2 = 290$', (97, 290), xytext=(105, 250), arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('$k$ = thể tích hộp (inch khối)')
ax.set_ylabel('$M$ = chi phí tối thiểu (USD)')
ax.set_title('Ý nghĩa $\\lambda$: độ dốc của giá trị tối ưu theo $k$')
ax.legend(fontsize=8, loc='upper left')
luu(fig, 'b12-y-nghia-lambda.png')

print('Đã vẽ xong hình Bài 12')
