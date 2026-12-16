# Vẽ hình Bài 11 (cực trị hàm hai biến). Chạy: python3 hinh/ve_bai_11.py  (từ thư mục tu-hoc)
import os
from fractions import Fraction as F
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': 0.3})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=150, bbox_inches='tight')
    plt.close(fig)
    print('đã vẽ', name)


def grad_zero(fx, fy, p, tol=1e-9):
    return abs(fx(*p)) < tol and abs(fy(*p)) < tol


# ---------- 1. Ba hình dạng mặt cong: cực tiểu, cực đại, yên ngựa ----------
X, Y = np.meshgrid(np.linspace(-2, 2, 41), np.linspace(-2, 2, 41))
fig = plt.figure(figsize=(9.6, 3.4))
mats = [(X**2 + Y**2, 'Cực tiểu: $z = x^2 + y^2$\n(cái bát, đáy thấp nhất)', 'Blues'),
        (-(X**2 + Y**2), 'Cực đại: $z = -x^2 - y^2$\n(đỉnh đồi, cao nhất)', 'Reds'),
        (Y**2 - X**2, 'Yên ngựa: $z = y^2 - x^2$\n(lên theo $y$, xuống theo $x$)', 'Greens')]
for k, (Z, t, cm) in enumerate(mats):
    ax = fig.add_subplot(1, 3, k + 1, projection='3d')
    ax.plot_surface(X, Y, Z, cmap=cm, alpha=0.85, linewidth=0)
    ax.scatter([0], [0], [0], color='k', s=30)
    ax.set_title(t, fontsize=9)
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_zlabel('$z$')
    ax.view_init(25, -60)
assert mats[0][0][20, 20] == 0 and mats[0][0].min() == 0      # đáy bát tại (0,0)
assert mats[1][0].max() == 0                                   # đỉnh đồi tại (0,0)
save(fig, 'b11-ba-loai-mat-cong.png')

# ---------- 2. Yên ngựa z = y^2 - x^2 (câu 92, 93): mặt 3D + đường mức ----------
f = lambda x, y: y**2 - x**2
assert grad_zero(lambda x, y: -2 * x, lambda x, y: 2 * y, (0, 0))
assert (-2) * 2 - 0**2 == -4
fig = plt.figure(figsize=(9.6, 3.8))
ax = fig.add_subplot(1, 2, 1, projection='3d')
ax.plot_surface(X, Y, f(X, Y), cmap='coolwarm', alpha=0.8, linewidth=0)
t = np.linspace(-2, 2, 50)
ax.plot(t, 0 * t, f(t, 0 * t), 'r-', lw=2.5, label='cắt theo trục $x$: $z=-x^2$ (cực đại)')
ax.plot(0 * t, t, f(0 * t, t), 'b-', lw=2.5, label='cắt theo trục $y$: $z=y^2$ (cực tiểu)')
ax.scatter([0], [0], [f(0, 0)], color='k', s=40)
ax.set_title('Mặt $z = y^2 - x^2$, điểm yên ngựa $(0, 0)$')
ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_zlabel('$z$')
ax.legend(fontsize=7, loc='upper left'); ax.view_init(25, -55)
ax2 = fig.add_subplot(1, 2, 2)
cs = ax2.contour(X, Y, f(X, Y), levels=[-3, -2, -1, -0.3, 0.3, 1, 2, 3], cmap='coolwarm')
ax2.clabel(cs, fontsize=7)
ax2.plot(0, 0, 'ko'); ax2.annotate('(0, 0): yên ngựa, $D=-4$', (0, 0), (0.15, 0.25), fontsize=8)
ax2.set_aspect('equal'); ax2.set_xlabel('$x$'); ax2.set_ylabel('$y$')
ax2.set_title('Đường mức: hai họ hyperbol cắt chéo nhau')
save(fig, 'b11-yen-ngua.png')

# ---------- 3. Ví dụ 3 (câu 94): f = x^3 - y^3 - 3xy ----------
f = lambda x, y: x**3 - y**3 - 3 * x * y
fx = lambda x, y: 3 * x**2 - 3 * y
fy = lambda x, y: -3 * y**2 - 3 * x
D = lambda x, y: (6 * x) * (-6 * y) - (-3)**2
for p in [(0, 0), (-1, 1)]:
    assert grad_zero(fx, fy, p)
assert D(0, 0) == -9 and D(-1, 1) == 27 and 6 * (-1) == -6 and f(-1, 1) == 1
X3, Y3 = np.meshgrid(np.linspace(-2, 1.2, 200), np.linspace(-1.2, 2, 200))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
cs = ax.contour(X3, Y3, f(X3, Y3), levels=[-2, -1, -0.5, 0, 0.5, 0.8, 0.95, 1.5, 3], cmap='viridis')
ax.clabel(cs, fontsize=7)
ax.plot(0, 0, 'ks'); ax.annotate('(0, 0): yên ngựa, $D=-9$', (0, 0), (0.1, -0.6), fontsize=8,
                                  arrowprops=dict(arrowstyle='->'))
ax.plot(-1, 1, 'r^', ms=8); ax.annotate('(−1, 1): cực đại, $D=27$, $f=1$', (-1, 1), (-1.95, 1.8), fontsize=8,
                                         arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_aspect('equal')
ax.set_title('Đường mức của $f = x^3 - y^3 - 3xy$')
save(fig, 'b11-vd3-duong-muc.png')

# ---------- 4. Câu 213: f = x^3 + 3xy + y^3, hai điểm tới hạn, đường tròn x^2+y^2=3 ----------
f = lambda x, y: x**3 + 3 * x * y + y**3
fx = lambda x, y: 3 * x**2 + 3 * y
fy = lambda x, y: 3 * x + 3 * y**2
pts = [(0, 0), (-1, -1)]
for p in pts:
    assert grad_zero(fx, fy, p)
    assert p[0]**2 + p[1] == 0 and p[0] - p[1] == 0 and p[1]**2 + p[0] == 0   # A, C, D đúng
    assert p[0]**2 + p[1]**2 != 3                                            # B sai
X4, Y4 = np.meshgrid(np.linspace(-2.2, 2.2, 200), np.linspace(-2.2, 2.2, 200))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
cs = ax.contour(X4, Y4, f(X4, Y4), levels=[-3, -1, 0, 0.5, 1, 1.5, 3], cmap='viridis', alpha=0.7)
ax.clabel(cs, fontsize=7)
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(np.sqrt(3) * np.cos(th), np.sqrt(3) * np.sin(th), 'r--', lw=1.5, label='$x^2 + y^2 = 3$')
ax.plot(*zip(*pts), 'ko')
ax.annotate('(0, 0)', (0, 0), (0.15, 0.15), fontsize=8)
ax.annotate('(−1, −1)', (-1, -1), (-1.0, -1.45), fontsize=8)
ax.legend(fontsize=8, loc='upper right'); ax.set_aspect('equal')
ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
ax.set_title('Câu 213: hai điểm tới hạn đều không nằm trên đường tròn')
save(fig, 'b11-cau213.png')

# ---------- 5. Câu 297: điểm dừng là tâm của các đường mức (a = 3) ----------
a = 3
f = lambda x, y: x**2 + 3 * y**2 + x * y - a * x + 4 * y + 3
fx = lambda x, y: 2 * x + y - a
fy = lambda x, y: 6 * y + x + 4
assert grad_zero(fx, fy, (2, -1))
assert 2 * 2 + (-1) - 3 == 0
X5, Y5 = np.meshgrid(np.linspace(-1, 5, 200), np.linspace(-3, 1, 200))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
z0 = f(2, -1)
cs = ax.contour(X5, Y5, f(X5, Y5), levels=[z0 + c for c in (0.5, 2, 4, 7, 11)], cmap='Blues_r', vmax=z0 + 16)
ax.clabel(cs, fontsize=7, fmt='%.1f')
ax.plot(2, -1, 'ro'); ax.annotate(f'M(2, −1), $f = {z0:g}$', (2, -1), (2.9, 0.4), fontsize=8,
            arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_aspect('equal')
ax.set_title('Câu 297 với $a = 3$: M là tâm các đường mức (điểm dừng)')
save(fig, 'b11-cau297.png')

# ---------- 6. Câu 179: a = 5, 4, 3 ----------
fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.3))
for ax, a in zip(axs, [5, 4, 3]):
    f = lambda x, y: x**2 + 4 * x * y + a * y**2 + 4 * y
    Dv = 2 * (2 * a) - 4**2
    if a != 4:
        # nghiệm của 2x + 4y = 0, 4x + 2ay + 4 = 0
        yy = -4 / (2 * a - 8); xx = -2 * yy
        assert abs(2 * xx + 4 * yy) < 1e-12 and abs(4 * xx + 2 * a * yy + 4) < 1e-12
        z0 = f(xx, yy)
        lv = [z0 + c for c in ((0.3, 1, 2, 4, 7, 11) if Dv > 0 else (-6, -3, -1, 0, 1, 3, 6))]
        cx, cy = xx, yy
    else:
        assert Dv == 0
        cx, cy = 0, 0
        lv = np.linspace(-20, 20, 11)
    Xg, Yg = np.meshgrid(np.linspace(cx - 7, cx + 7, 300), np.linspace(cy - 4, cy + 4, 300))
    cs = ax.contour(Xg, Yg, f(Xg, Yg), levels=lv, cmap='viridis')
    ax.clabel(cs, fontsize=6, fmt='%g')
    if a != 4:
        ax.plot(xx, yy, 'ro')
        loai = 'cực tiểu' if Dv > 0 else 'yên ngựa'
        ax.set_title(f'$a={a}$: $D={Dv}$, điểm $({xx:g}, {yy:g})$ là {loai}', fontsize=8)
    else:
        ax.set_title('$a=4$: $D=0$, hệ vô nghiệm,\nđường mức là parabol, không có tâm', fontsize=8)
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
save(fig, 'b11-cau179.png')

# ---------- 7. Câu 306 và 316: cực tiểu của hàm bậc hai ----------
w1 = lambda x, y: 5 * x**2 + 2 * x * y + 3 * y**2 - x + 3 * y + 1
w2 = lambda x, y: x**2 - 2 * x * y + 5 * y**2 + x + 2 * y + 5
p1 = (F(3, 14), F(-4, 7)); p2 = (F(-7, 8), F(-3, 8))
assert 10 * p1[0] + 2 * p1[1] - 1 == 0 and 2 * p1[0] + 6 * p1[1] + 3 == 0
assert w1(*p1) == F(1, 28) and 10 * 6 - 2**2 == 56
assert 2 * p2[0] - 2 * p2[1] + 1 == 0 and -2 * p2[0] + 10 * p2[1] + 2 == 0
assert w2(*p2) == F(67, 16) and 2 * 10 - (-2)**2 == 16
fig = plt.figure(figsize=(9.6, 3.9))
ax = fig.add_subplot(1, 2, 1, projection='3d')
Xa, Ya = np.meshgrid(np.linspace(-1, 1.4, 50), np.linspace(-1.8, 0.7, 50))
ax.plot_surface(Xa, Ya, w1(Xa, Ya), cmap='Blues', alpha=0.8, linewidth=0)
ax.scatter([float(p1[0])], [float(p1[1])], [float(w1(*p1))], color='r', s=40)
ax.set_title('Câu 306: mặt $w$ hình cái bát,\nđáy tại $M(3/14;\\ -4/7)$, $w = 1/28$', fontsize=9)
ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_zlabel('$w$'); ax.view_init(30, -60)
ax2 = fig.add_subplot(1, 2, 2)
Xb, Yb = np.meshgrid(np.linspace(-3, 1.3, 200), np.linspace(-1.5, 0.8, 200))
cs = ax2.contour(Xb, Yb, w2(Xb, Yb), levels=[float(w2(*p2)) + c for c in (0.2, 0.8, 2, 4, 7)], cmap='Greens_r')
ax2.clabel(cs, fontsize=7, fmt='%.2f')
ax2.plot(float(p2[0]), float(p2[1]), 'ro')
ax2.annotate('$M(-7/8;\\ -3/8)$\n$w = 67/16$', (float(p2[0]), float(p2[1])), (-2.9, 0.25), fontsize=8,
             arrowprops=dict(arrowstyle='->'))
ax2.set_xlabel('$x$'); ax2.set_ylabel('$y$'); ax2.set_aspect('equal')
ax2.set_title('Câu 316: đường mức là các elip lồng nhau', fontsize=9)
save(fig, 'b11-cau306-316.png')

# ---------- 8. Ví dụ 4 (câu 95): lợi nhuận của Kevin ----------
P = lambda x, y: (70 - 5 * x + 4 * y) * (x - 30) + (80 + 6 * x - 7 * y) * (y - 40)
Pg = lambda x, y: -5 * x**2 + 10 * x * y - 7 * y**2 - 20 * x + 240 * y - 5300
for (u, v) in [(0, 0), (1, 2), (53, 55), (40, 41)]:
    assert P(u, v) == Pg(u, v)
assert -10 * 53 + 10 * 55 - 20 == 0 and 10 * 53 - 14 * 55 + 240 == 0 and P(53, 55) == 770
assert (-10) * (-14) - 10**2 == 40
X8, Y8 = np.meshgrid(np.linspace(40, 66, 200), np.linspace(44, 66, 200))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
cs = ax.contour(X8, Y8, P(X8, Y8), levels=[0, 300, 500, 650, 730, 760], cmap='Oranges')
ax.clabel(cs, fontsize=7, fmt='%d')
ax.plot(53, 55, 'r*', ms=12)
ax.annotate('(53, 55): lợi nhuận lớn nhất 770 cents', (53, 55), (54, 61.5), fontsize=8,
            arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('$x$: giá loại nội địa (cents)'); ax.set_ylabel('$y$: giá loại nhập khẩu (cents)')
ax.set_title('Ví dụ 4: đường mức lợi nhuận (cents/ngày)')
save(fig, 'b11-vd4-loi-nhuan.png')

# ---------- 9. Ví dụ 5 (câu 96): kho hàng ----------
A, B, C = (1, 5), (0, 0), (8, 0)
S = lambda x, y: sum((x - p) ** 2 + (y - q) ** 2 for p, q in (A, B, C))
W = (3, F(5, 3))
assert S(*W) == F(164, 3) and 6 * 3 - 18 == 0 and 6 * W[1] - 10 == 0
X9, Y9 = np.meshgrid(np.linspace(-1, 9, 200), np.linspace(-1, 6, 200))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
cs = ax.contour(X9, Y9, S(X9, Y9), levels=[60, 70, 85, 105, 130], cmap='Purples_r', alpha=0.8)
ax.clabel(cs, fontsize=7, fmt='%d')
for nm, (p, q) in zip('ABC', (A, B, C)):
    ax.plot(p, q, 'bs'); ax.annotate(f'{nm}({p}, {q})', (p, q), (p + 0.2, q + 0.2), fontsize=8)
    ax.plot([p, 3], [q, 5 / 3], 'b:', lw=1)
ax.plot(3, 5 / 3, 'r*', ms=12); ax.annotate('W(3; 5/3)', (3, 5 / 3), (3.25, 2.0), fontsize=9, color='r')
ax.set_xlabel('$x$ (mile)'); ax.set_ylabel('$y$ (mile)'); ax.set_aspect('equal')
ax.set_title('Ví dụ 5: tổng bình phương khoảng cách nhỏ nhất tại W')
save(fig, 'b11-vd5-kho-hang.png')

# ---------- 10. Câu 203 và 205 ----------
Sd = lambda x, y: -x**2 + x * y + 10 * x - y**2 + y + 15
Pi = lambda x, y: 100 * x + 80 * y - 3 * x**2 - 2 * x * y - 2 * y**2
assert -2 * 7 + 4 + 10 == 0 and 7 - 2 * 4 + 1 == 0 and (-2) * (-2) - 1 == 3
assert 100 - 6 * 12 - 2 * 14 == 0 and 80 - 2 * 12 - 4 * 14 == 0 and (-6) * (-4) - (-2)**2 == 20
for (u, v) in [(1, 2), (12, 14), (5, 3)]:
    assert Pi(u, v) == u * (100 - 2 * u) + v * (80 - v) - (u**2 + 2 * u * v + v**2)
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.8))
Xs, Ys = np.meshgrid(np.linspace(0, 16, 200), np.linspace(0, 12, 200))
cs = axs[0].contour(Xs, Ys, Sd(Xs, Ys), levels=[20, 35, 45, 50, 51.5], cmap='Greens', vmin=0)
axs[0].clabel(cs, fontsize=7, fmt='%d')
axs[0].plot(7, 4, 'r*', ms=12); axs[0].annotate(f'(7, 4): S = {Sd(7, 4)}', (7, 4), (8, 2), fontsize=8)
for (u, v), dx in [((15, 10), 0.2), ((4, 7), -1.8), ((5, 7), 0.2)]:
    axs[0].plot(u, v, 'kx'); axs[0].annotate(f'({u}, {v})', (u, v), (u + dx, v + 0.3), fontsize=7)
axs[0].set_xlabel('$x$: giờ học lý thuyết'); axs[0].set_ylabel('$y$: giờ làm bài luyện tập')
axs[0].set_title('Câu 203: điểm số $S$ cao nhất', fontsize=9)
Xp, Yp = np.meshgrid(np.linspace(4, 20, 200), np.linspace(6, 22, 200))
cs = axs[1].contour(Xp, Yp, Pi(Xp, Yp), levels=[900, 1000, 1080, 1130, 1150], cmap='Oranges', vmin=600)
axs[1].clabel(cs, fontsize=7, fmt='%d')
axs[1].plot(12, 14, 'r*', ms=12); axs[1].annotate(f'(12, 14): π = {Pi(12, 14)}', (12, 14), (12.3, 13.0), fontsize=8)
for (u, v) in [(16, 10), (10, 16), (14, 16)]:
    axs[1].plot(u, v, 'kx'); axs[1].annotate(f'({u}, {v})', (u, v), (u + 0.2, v + 0.3), fontsize=7)
axs[1].set_xlabel('$x$ (trăm đơn vị A)'); axs[1].set_ylabel('$y$ (trăm đơn vị B)')
axs[1].set_title('Câu 205: lợi nhuận $\\pi$ lớn nhất', fontsize=9)
assert Sd(7, 4) == 52 and Pi(12, 14) == 1160
save(fig, 'b11-cau203-205.png')

# ---------- 11. Ví dụ 6 (câu 97): miền tam giác ----------
f = lambda x, y: 4 * x * y - x**2 - 4 * y + 9
cand = {(1, F(1, 2)): 8, (0, 0): 9, (8, 0): -55, (0, 16): -55, (4, 8): 89}
for p, v in cand.items():
    assert f(*p) == v
assert 4 * F(1, 2) - 2 * 1 == 0 and 4 * 1 - 4 == 0
assert all(-9 * xx**2 + 72 * xx - 55 == f(xx, -2 * xx + 16) for xx in range(9))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
X7, Y7 = np.meshgrid(np.linspace(0, 8, 300), np.linspace(0, 16, 300))
Z7 = np.where(Y7 <= -2 * X7 + 16 + 1e-9, f(X7, Y7), np.nan)
cf = ax.contourf(X7, Y7, Z7, levels=14, cmap='RdYlGn', alpha=0.75)
fig.colorbar(cf, ax=ax, label='$f(x, y)$')
ax.plot([0, 8, 0, 0], [0, 0, 16, 0], 'k-', lw=1.5)
for p, v in cand.items():
    ax.plot(float(p[0]), float(p[1]), 'ko')
    off = {(0, 0): (0.3, -1.2), (1, F(1, 2)): (0.4, 0.9)}.get(p, (0.3, 0.4))
    ax.annotate(f'({p[0]}, {p[1]}): f = {v}'.replace('-', '−'), (float(p[0]), float(p[1])),
                (float(p[0]) + off[0], float(p[1]) + off[1]), fontsize=8)
ax.set_xlim(-0.3, 10.5); ax.set_ylim(-1.8, 17)
ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
ax.set_title('Ví dụ 6: max 89 tại (4, 8); min −55 tại (8, 0) và (0, 16)')
save(fig, 'b11-vd6-mien-tam-giac.png')
