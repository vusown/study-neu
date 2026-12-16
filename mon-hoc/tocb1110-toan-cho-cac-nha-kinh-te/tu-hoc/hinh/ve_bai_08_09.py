# Vẽ hình cho Bài 8 và Bài 9 (giáo trình tự học TOCB1110, PDF1).
# Chạy: python3 hinh/ve_bai_08_09.py  (từ thư mục tu-hoc hoặc bất kỳ đâu)
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
E = np.e
plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': 0.3})


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, ten), dpi=200)
    plt.close(fig)
    print('Đã vẽ', ten)


def tp(f, a, b, n=20000):
    """Tích phân số (Simpson rất mịn) để kiểm tra lời giải."""
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def hinh_thang(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h / 2 * (y[0] + y[-1] + 2 * y[1:-1].sum())


def simpson(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def ve_hinh_thang(ax, xs, ys, mau='#f4a261'):
    for k in range(len(xs) - 1):
        ax.fill([xs[k], xs[k], xs[k + 1], xs[k + 1]], [0, ys[k], ys[k + 1], 0],
                facecolor=mau, edgecolor='#9c4a00', alpha=0.45, lw=1)
    ax.plot(xs, ys, 'o', color='#9c4a00', ms=4)


# ---------------- Bài 8 ----------------
# Câu 67: diện tích dưới y = ln x trên [1; e]
f = np.log
A = tp(f, 1, E)
assert abs(A - 1) < 1e-6
fig, ax = plt.subplots(figsize=(7, 3.3))
x = np.linspace(0.25, 3.2, 400)
ax.plot(x, f(x), color='#1f5f8b', lw=2, label=r'$y=\ln x$')
xx = np.linspace(1, E, 200)
ax.fill_between(xx, f(xx), color='#8ecae6', alpha=0.6, label=r'$A=\int_1^e \ln x\,dx = 1$')
ax.axhline(0, color='k', lw=0.8); ax.axvline(E, color='#c62828', ls='--', lw=1)
ax.plot([1], [0], 'ko'); ax.annotate('(1; 0): $\\ln 1 = 0$', (1, 0), (1.05, -0.55))
ax.plot([E], [1], 'o', color='#c62828'); ax.annotate('(e; 1): $\\ln e = 1$', (E, 1), (2.0, 1.15))
ax.text(E + 0.03, -0.9, 'x = e', color='#c62828')
ax.set_xlim(0.2, 3.3); ax.set_ylim(-1.2, 1.5)
ax.set_xlabel('x'); ax.set_ylabel('y'); ax.set_title('Câu 67: miền dưới $y=\\ln x$, trên trục hoành, từ x = 1 đến x = e')
ax.legend(loc='lower right'); luu(fig, 'b08-ln-dien-tich.png')

# Bốn tích phân từng phần trong đề thật (câu 305, 315, 318, 326)
de = [
    ('Câu 305: $(x+2)e^{-3x}$', lambda x: (x + 2) * np.exp(-3 * x), (7 - 10 * E**-3) / 9),
    ('Câu 315: $(1-3x)e^{2x}$', lambda x: (1 - 3 * x) * np.exp(2 * x), -(E**2 + 5) / 4),
    ('Câu 318: $(x-3)e^{2x}$', lambda x: (x - 3) * np.exp(2 * x), (7 - 5 * E**2) / 4),
    ('Câu 326: $(1-x)e^{-2x}$', lambda x: (1 - x) * np.exp(-2 * x), (1 + E**-2) / 4),
]
fig, axs = plt.subplots(2, 2, figsize=(7, 5.4))
for ax, (ten, g, kq) in zip(axs.flat, de):
    assert abs(tp(g, 0, 1) - kq) < 1e-6, ten
    x = np.linspace(0, 1, 300); y = g(x)
    ax.plot(x, y, color='#1f5f8b', lw=2)
    ax.fill_between(x, y, where=y >= 0, color='#8ecae6', alpha=0.7)
    ax.fill_between(x, y, where=y < 0, color='#f4a3a3', alpha=0.7)
    ax.axhline(0, color='k', lw=0.8)
    ax.set_title(ten + f'  →  I ≈ {kq:.4f}', fontsize=8.5)
    ax.set_xlabel('x', fontsize=8)
fig.suptitle('Tích phân từng phần trong đề thật: xanh = phần dương, đỏ = phần âm', fontsize=9.5)
luu(fig, 'b08-de-that-tich-phan.png')

# Câu 68: dòng thu nhập và giá trị tương lai
f = lambda t: 3000 + 50 * t
g = lambda t: (3000 + 50 * t) * np.exp(0.04 * (5 - t))
FV = tp(g, 0, 5)
assert abs(FV - 17274.04) < 0.05
assert abs(tp(f, 0, 5) - 15625) < 1e-6
fig, ax = plt.subplots(figsize=(7, 3.3))
t = np.linspace(0, 5, 200)
ax.fill_between(t, g(t), color='#b7e4c7', alpha=0.8, label=f'FV = diện tích ≈ {FV:,.2f} đô la')
ax.plot(t, g(t), color='#2e7d32', lw=2, label=r'$f(t)\,e^{0.04(5-t)}$ (đã cộng lãi đến năm 5)')
ax.plot(t, f(t), color='#1f5f8b', lw=2, ls='--', label=r'$f(t)=3000+50t$ (thu nhập mỗi năm)')
for t0 in (0, 5):
    ax.plot([t0], [g(t0)], 'o', color='#2e7d32')
ax.annotate(f'({0}; {g(0):,.0f})', (0, g(0)), (0.2, g(0) + 60))
ax.annotate(f'(5; {g(5):,.0f})', (5, g(5)), (3.9, g(5) + 120))
ax.set_ylim(0, 4200); ax.set_xlabel('t (năm)'); ax.set_ylabel('đô la mỗi năm')
ax.set_title('Câu 68: giá trị tương lai của dòng thu nhập (r = 4%, T = 5)')
ax.legend(loc='lower right', fontsize=8); luu(fig, 'b08-fv-dong-thu-nhap.png')

# Câu 70: phương trình logistic N(t) = 26 e^{0.65t} / (12 + e^{0.65t})
N = lambda t: 26 * np.exp(0.65 * t) / (12 + np.exp(0.65 * t))
assert abs(N(0) - 2) < 1e-12
assert abs(N(6) - 20.92) < 0.01
# kiểm tra N thỏa phương trình dN/dt = 0.025 N (26 - N)
tt = np.linspace(0, 10, 7); h = 1e-6
assert np.allclose((N(tt + h) - N(tt - h)) / (2 * h), 0.025 * N(tt) * (26 - N(tt)), atol=1e-4)
fig, ax = plt.subplots(figsize=(7, 3.3))
t = np.linspace(0, 12, 300)
ax.plot(t, N(t), color='#6a1b9a', lw=2, label=r'$N(t)=\dfrac{26e^{0.65t}}{12+e^{0.65t}}$')
ax.axhline(26, color='gray', ls='--', lw=1); ax.text(0.2, 26.4, 'M = 26 (toàn bộ nhân viên)', color='gray')
ax.plot([0], [2], 'o', color='#6a1b9a'); ax.annotate('(0; 2): 6 giờ sáng', (0, 2), (0.6, 1.0))
ax.plot([6], [N(6)], 'o', color='#c62828'); ax.annotate(f'(6; {N(6):.2f}): giữa trưa', (6, N(6)), (6.4, 17))
ax.annotate('', (6, 26), (6, N(6)), arrowprops=dict(arrowstyle='<->', color='#c62828'))
ax.text(5.85, 23.3, '≈ 5 người chưa nghe', color='#c62828', ha='right')
ax.set_xlabel('t (giờ kể từ 6 giờ sáng)'); ax.set_ylabel('N (số người đã nghe)'); ax.set_ylim(0, 29)
ax.set_title('Câu 70: đường cong logistic của tin đồn'); ax.legend(loc='lower right')
luu(fig, 'b08-logistic.png')

# ---------------- Bài 9 ----------------
# Câu 71: hình thang n = 5 cho e^x / x trên [1; 2]
f = lambda x: np.exp(x) / x
T5 = hinh_thang(f, 1, 2, 5)
assert abs(T5 - 3.06526) < 1e-5
fig, ax = plt.subplots(figsize=(7, 3.3))
xs = np.linspace(1, 2, 6); ve_hinh_thang(ax, xs, f(xs))
x = np.linspace(0.9, 2.1, 300); ax.plot(x, f(x), color='#1f5f8b', lw=2, label=r'$f(x)=e^x/x$')
for k, xk in enumerate(xs):
    ax.text(xk, -0.32, f'$x_{k+1}$={xk:g}', ha='center', fontsize=7.5)
    ax.text(xk, f(xk) + 0.08, f'{f(xk):.5f}', ha='center', fontsize=7)
ax.set_ylim(-0.5, 4.2); ax.set_xlim(0.9, 2.1); ax.axhline(0, color='k', lw=0.8)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title(f'Câu 71: 5 hình thang, mỗi hình rộng Δx = 0.2 → tổng diện tích ≈ {T5:.4f}')
ax.legend(loc='upper left'); luu(fig, 'b09-hinh-thang-ex-x.png')


def ve_simpson(ax, f, a, b, n, mau='#90be6d'):
    xs = np.linspace(a, b, n + 1); ys = f(xs)
    for k in range(0, n, 2):
        px = xs[k:k + 3]; py = ys[k:k + 3]
        c = np.polyfit(px, py, 2)
        xx = np.linspace(px[0], px[-1], 100)
        ax.fill_between(xx, np.polyval(c, xx), color=mau, alpha=0.45 if k % 4 == 0 else 0.3,
                        edgecolor='#386641')
        ax.plot(xx, np.polyval(c, xx), color='#386641', lw=1.4, ls='--')
    ax.plot(xs, ys, 'o', color='#386641', ms=4)
    return xs, ys


# Câu 72: Simpson n = 4 cho e^x / x
S4 = simpson(f, 1, 2, 4)
assert abs(S4 - 3.059239) < 1e-6
fig, ax = plt.subplots(figsize=(7, 3.3))
xs, ys = ve_simpson(ax, f, 1, 2, 4)
x = np.linspace(0.9, 2.1, 300); ax.plot(x, f(x), color='#1f5f8b', lw=1.5, label=r'$f(x)=e^x/x$')
hs = [1, 4, 2, 4, 1]
for k, xk in enumerate(xs):
    ax.text(xk, -0.32, f'$x_{k+1}$={xk:g}', ha='center', fontsize=7.5)
    ax.text(xk, ys[k] + 0.1, f'hệ số {hs[k]}', ha='center', fontsize=7, color='#386641')
ax.set_ylim(-0.5, 4.2); ax.set_xlim(0.9, 2.1); ax.axhline(0, color='k', lw=0.8)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title(f'Câu 72: 2 mảnh parabol (mỗi mảnh phủ 2 đoạn) → ≈ {S4:.6f}')
ax.legend(loc='upper left'); luu(fig, 'b09-simpson-ex-x.png')

# Câu 194, 227: hình thang n = 5 cho e^{x^2}; câu 292: Simpson n = 4
f = lambda x: np.exp(x**2)
T5 = hinh_thang(f, 0, 1, 5); S4 = simpson(f, 0, 1, 4); I = tp(f, 0, 1)
assert round(T5, 5) == 1.48065 and round(S4, 5) == 1.46371 and round(I, 5) == 1.46265
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3), sharey=True)
x = np.linspace(0, 1, 300)
xs = np.linspace(0, 1, 6); ve_hinh_thang(axs[0], xs, f(xs))
axs[0].plot(x, f(x), color='#1f5f8b', lw=2)
axs[0].set_title(f'Hình thang n = 5: ≈ {T5:.5f}\n(nóc thẳng nằm TRÊN đường cong)', fontsize=8.5)
ve_simpson(axs[1], f, 0, 1, 4); axs[1].plot(x, f(x), color='#1f5f8b', lw=1.5)
axs[1].set_title(f'Simpson n = 4: ≈ {S4:.5f}\n(nóc parabol gần như trùng đường cong)', fontsize=8.5)
for ax in axs:
    ax.set_xlabel('x'); ax.axhline(0, color='k', lw=0.8); ax.set_ylim(0, 2.9)
axs[0].set_ylabel(r'$y=e^{x^2}$')
fig.suptitle(f'Câu 194, 227, 292: $\\int_0^1 e^{{x^2}}dx$ (giá trị đúng ≈ {I:.5f})', fontsize=9.5)
luu(fig, 'b09-ex2-hinh-thang-simpson.png')

# Câu 73: bể bơi
xs = np.arange(0, 37, 4); hs = np.array([0, 9, 10, 8, 7, 10, 12, 13, 11, 0])
S = 4 / 2 * (hs[0] + hs[-1] + 2 * hs[1:-1].sum())
assert S == 320
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3), gridspec_kw={'width_ratios': [1, 1]})
ax = axs[0]
# vẽ bể bơi đối xứng tượng trưng: bờ trên = h/2, bờ dưới = -h/2
ax.fill_between(xs, hs / 2, -hs / 2, color='#8ecae6', alpha=0.6)
ax.plot(xs, hs / 2, 'k-', lw=1); ax.plot(xs, -hs / 2, 'k-', lw=1)
for xk, hk in zip(xs, hs):
    ax.plot([xk, xk], [-hk / 2, hk / 2], color='#c62828', lw=1)
    ax.text(xk, hk / 2 + 0.4, str(hk), ha='center', fontsize=7.5, color='#c62828')
ax.set_title('Bể bơi: đo độ rộng h(x)\ncách nhau 4 feet', fontsize=8.5)
ax.set_xlabel('x (feet)'); ax.set_ylim(-8, 9); ax.set_xticks(xs)
ax.tick_params(axis='x', labelsize=6.5)
ax = axs[1]
ve_hinh_thang(ax, xs, hs)
ax.set_xticks(xs); ax.tick_params(axis='x', labelsize=6.5)
ax.set_title(f'9 hình thang rộng 4 feet\ntổng diện tích = {S:g} feet vuông', fontsize=8.5)
ax.set_xlabel('x (feet)'); ax.set_ylabel('h(x) (feet)'); ax.set_ylim(0, 15)
fig.suptitle('Câu 73: duỗi thẳng bể bơi thành miền dưới đồ thị h(x)', fontsize=9.5)
luu(fig, 'b09-be-boi.png')

# Câu 228: đồ thị gãy khúc
px = [0, 2, 3, 7, 9]; py = [1, 3, 3, -3, -2]
fx = lambda x: np.interp(x, px, py)
xs = np.arange(0, 10); ys = fx(xs)
assert list(ys) == [1, 2, 3, 3, 1.5, 0, -1.5, -3, -2.5, -2]
T9 = hinh_thang(fx, 0, 9, 9)
assert abs(T9 - 2) < 1e-12
assert abs(tp(fx, 0, 9, 90000) - 2) < 1e-6  # nút gãy trùng điểm chia nên hình thang đúng tuyệt đối
fig, ax = plt.subplots(figsize=(7, 3.3))
for k in range(9):
    ax.fill([xs[k], xs[k], xs[k + 1], xs[k + 1]], [0, ys[k], ys[k + 1], 0],
            facecolor='#8ecae6' if ys[k] + ys[k + 1] >= 0 else '#f4a3a3', edgecolor='gray', alpha=0.6)
ax.plot(px, py, color='#1f5f8b', lw=2)
ax.plot(xs, ys, 'o', color='#1f5f8b', ms=4)
for xk, yk in zip(xs, ys):
    ax.text(xk, yk + (0.3 if yk >= 0 else -0.55), f'{yk:g}', ha='center', fontsize=8)
ax.axhline(0, color='k', lw=0.8); ax.set_xticks(xs); ax.set_ylim(-4, 4.2)
ax.set_xlabel('x'); ax.set_ylabel('y = f(x)')
ax.set_title('Câu 228: đọc f(0), …, f(9) trên đồ thị → hình thang n = 9 cho ≈ 2')
luu(fig, 'b09-do-thi-cau228.png')

# Câu 242: hình thang cho x + 1 (đúng tuyệt đối)
f = lambda x: x + 1
T4 = hinh_thang(f, 0, 1, 4)
assert abs(T4 - 1.5) < 1e-12 and abs(tp(f, 0, 1) - 1.5) < 1e-12
fig, ax = plt.subplots(figsize=(7, 3.3))
xs = np.linspace(0, 1, 5); ve_hinh_thang(ax, xs, f(xs))
x = np.linspace(0, 1, 50); ax.plot(x, f(x), color='#1f5f8b', lw=2, label='y = x + 1')
for xk in xs:
    ax.text(xk, f(xk) + 0.07, f'{f(xk):.2f}', ha='center', fontsize=8)
ax.set_ylim(0, 2.4); ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title('Câu 242: nóc hình thang trùng đường thẳng → kết quả đúng tuyệt đối 1.50')
ax.legend(loc='upper left'); luu(fig, 'b09-hinh-thang-x-cong-1.png')

# Câu 74: 1/x^2 trên [1; +vô cùng)
f = lambda x: 1 / x**2
for Nn in (2, 5, 10, 100):
    assert abs(tp(f, 1, Nn) - (1 - 1 / Nn)) < 1e-6
fig, ax = plt.subplots(figsize=(7, 3.3))
x = np.linspace(0.6, 10, 400); ax.plot(x, f(x), color='#1f5f8b', lw=2, label=r'$y = 1/x^2$')
xx = np.linspace(1, 10, 300); ax.fill_between(xx, f(xx), color='#8ecae6', alpha=0.6)
for Nn, c in ((2, '#e76f51'), (5, '#f4a261'), (10, '#2a9d8f')):
    ax.axvline(Nn, color=c, ls='--', lw=1)
    ax.text(Nn + 0.1, 0.62, f'N = {Nn}\ndiện tích = {1 - 1/Nn:.2f}', color=c, fontsize=7.5)
ax.annotate('kéo dài mãi về phải,\nnhưng tổng diện tích → 1', (8, 0.03), (6.2, 0.33),
            arrowprops=dict(arrowstyle='->'), fontsize=8)
ax.set_xlim(0.6, 10); ax.set_ylim(0, 1.6); ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title(r'Câu 74: $\int_1^N \frac{1}{x^2}dx = 1 - \frac{1}{N} \to 1$ khi $N \to +\infty$')
ax.legend(loc='upper right'); luu(fig, 'b09-suy-rong-1-x2.png')

# Các tích phân suy rộng khác (câu 75, 76, 77, 183)
fig, axs = plt.subplots(2, 2, figsize=(7, 5.4))
ax = axs[0, 0]; f = lambda x: x * np.exp(-2 * x)
assert abs(tp(f, 0, 40) - 0.25) < 1e-6
x = np.linspace(0, 5, 300); ax.plot(x, f(x), color='#1f5f8b'); ax.fill_between(x, f(x), color='#8ecae6', alpha=0.6)
ax.set_title(r'Câu 75: $\int_0^{+\infty} xe^{-2x}dx = \frac{1}{4}$', fontsize=8.5)
ax = axs[0, 1]; f = lambda x: 3 * np.exp(4 * x)
assert abs(tp(f, -20, 0) - 0.75) < 1e-6
x = np.linspace(-2.5, 0, 300); ax.plot(x, f(x), color='#1f5f8b'); ax.fill_between(x, f(x), color='#8ecae6', alpha=0.6)
ax.set_title(r'Câu 76: $\int_{-\infty}^0 3e^{4x}dx = \frac{3}{4}$', fontsize=8.5)
ax = axs[1, 0]; f = lambda x: x * np.exp(-0.1 * x**2)
assert abs(tp(f, -60, 0) + 5) < 1e-6 and abs(tp(f, 0, 60) - 5) < 1e-6
x = np.linspace(-10, 10, 400); y = f(x); ax.plot(x, y, color='#1f5f8b')
ax.fill_between(x, y, where=x <= 0, color='#f4a3a3', alpha=0.7)
ax.fill_between(x, y, where=x >= 0, color='#8ecae6', alpha=0.7)
ax.text(-8.5, 0.9, '$I_1 = -5$', color='#c62828'); ax.text(4.5, -1.3, '$I_2 = 5$', color='#1f5f8b')
ax.set_title(r'Câu 77: $\int_{-\infty}^{+\infty} xe^{-0.1x^2}dx = -5 + 5 = 0$', fontsize=8.5)
ax = axs[1, 1]; f = lambda x: 1 / ((x - 1) * (x - 2))
assert abs(tp(f, -1e5, 0, 2_000_000) - np.log(2)) < 1e-4
x = np.linspace(-8, 0, 300); ax.plot(x, f(x), color='#1f5f8b'); ax.fill_between(x, f(x), color='#8ecae6', alpha=0.6)
ax.set_title(r'Câu 183, 229, 295: $\int_{-\infty}^0 \frac{dx}{(x-1)(x-2)} = \ln 2$', fontsize=8.5)
for ax in axs.flat:
    ax.axhline(0, color='k', lw=0.8); ax.set_xlabel('x', fontsize=8)
fig.suptitle('Diện tích kéo dài vô hạn nhưng có giá trị hữu hạn → hội tụ', fontsize=9.5)
luu(fig, 'b09-suy-rong-cac-vi-du.png')

# Câu 209 (hội tụ) và câu 274 (phân kỳ)
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3))
ax = axs[0]; f = lambda x: x * np.exp(-x)
assert abs(tp(f, 0, 60) - 1) < 1e-6
x = np.linspace(0, 8, 300); ax.plot(x, f(x), color='#1f5f8b'); ax.fill_between(x, f(x), color='#8ecae6', alpha=0.6)
ax.set_title('Câu 209: $xe^{-x} \\to 0$ rất nhanh\ndiện tích = 1 (hội tụ)', fontsize=8.5)
ax = axs[1]; f = lambda x: (2 * x + 1) * np.exp(3 * x)
x = np.linspace(1, 2, 300); ax.plot(x, f(x), color='#c62828'); ax.fill_between(x, f(x), color='#f4a3a3', alpha=0.6)
assert f(2) > f(1.5) > f(1) > 60
ax.set_title('Câu 274: $(2x+1)e^{3x}$ tăng vọt\ndiện tích → $+\\infty$ (phân kỳ)', fontsize=8.5)
for ax in axs:
    ax.set_xlabel('x', fontsize=8); ax.axhline(0, color='k', lw=0.8)
luu(fig, 'b09-hoi-tu-phan-ky.png')

# Câu 78 và 286: tỷ lệ tồn tại / hỏng
f = lambda x: 0.008 * np.exp(-0.008 * x)
song5 = np.exp(-0.48); hong10 = 1 - np.exp(-0.96); hong5 = 1 - np.exp(-0.48)
assert abs(tp(f, 60, 3000) - song5) < 1e-6 and abs(tp(f, 0, 120) - hong10) < 1e-6
assert round(song5, 4) == 0.6188 and round(hong10, 4) == 0.6171 and round(hong5, 2) == 0.38
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3), sharey=True)
x = np.linspace(0, 400, 400)
for ax in axs:
    ax.plot(x, f(x), color='#1f5f8b'); ax.set_xlabel('x (tháng)'); ax.set_ylim(0, 0.0095)
ax = axs[0]; xx = np.linspace(60, 400, 300)
ax.fill_between(xx, f(xx), color='#8ecae6', alpha=0.7); ax.axvline(60, color='k', ls='--', lw=0.8)
ax.set_title(f'Tồn tại lâu hơn 60 tháng\n$e^{{-0.48}}$ ≈ {song5:.4f}', fontsize=8.5)
ax.set_ylabel(r'$0.008e^{-0.008x}$')
ax = axs[1]; xx = np.linspace(0, 120, 200)
ax.fill_between(xx, f(xx), color='#f4a3a3', alpha=0.7); ax.axvline(120, color='k', ls='--', lw=0.8)
ax.set_title(f'Hỏng trong vòng 120 tháng\n$1-e^{{-0.96}}$ ≈ {hong10:.4f}', fontsize=8.5)
fig.suptitle('Câu 78, 286: tổng diện tích dưới cả đường cong bằng 1', fontsize=9.5)
luu(fig, 'b09-ty-le-ton-tai.png')

print('Tất cả assert đều qua.')
