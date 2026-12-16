# Vẽ hình cho Bài 6 — Phép toán tích phân (Phần 1)
# Chạy: python3 hinh/ve_bai_06.py   (sinh hinh/b06-*.png)
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.grid': True,
                     'grid.alpha': 0.3, "figure.dpi": 200})
XANH, CAM, DO, LUC, TIM = '#1f77b4', '#ff7f0e', '#d62728', '#2ca02c', '#6a1b9a'


def tp(f, a, b, n=200001):
    """Tích phân số (quy tắc hình thang, lưới rất mịn) để kiểm tra kết quả."""
    x = np.linspace(a, b, n)
    return np.trapezoid(f(x), x)


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, ten), dpi=200)
    plt.close(fig)
    print('Đã vẽ', ten)


def truc(ax):
    ax.axhline(0, color='k', lw=0.8)
    ax.axvline(0, color='k', lw=0.8)


# 1) Họ nguyên hàm của f(x) = 3x^2: y = x^3 + C, tiếp tuyến tại x = 1 song song
fig, ax = plt.subplots(figsize=(7, 3.3))
x = np.linspace(-1.6, 1.8, 400)
for C, mau in [(-2, LUC), (0, XANH), (2, CAM)]:
    ax.plot(x, x**3 + C, color=mau, lw=2, label=rf'$y = x^3 {C:+d}$' if C else r'$y = x^3$')
    y1 = 1 + C
    xt = np.linspace(0.4, 1.6, 10)
    ax.plot(xt, y1 + 3 * (xt - 1), '--', color=mau, lw=1)
    ax.plot(1, y1, 'o', color=mau)
assert abs((1**3 + 2) - 3) < 1e-12
ax.annotate('cùng độ dốc 3 tại x = 1\n(vì đạo hàm đều là $3x^2$)', xy=(1, 3), xytext=(-1.55, 4.3),
            arrowprops=dict(arrowstyle='->'), fontsize=9)
truc(ax); ax.set_ylim(-6, 7)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title(r'Họ nguyên hàm của $f(x) = 3x^2$: các đường $y = x^3 + C$')
ax.legend(loc='lower right', fontsize=9)
luu(fig, 'b06-ho-nguyen-ham.png')

# 2) Ví dụ 3: C(q) = q^3 - 30q^2 + 400q + 212
Cq = lambda q: q**3 - 30 * q**2 + 400 * q + 212
C0 = lambda q: q**3 - 30 * q**2 + 400 * q
assert Cq(2) == 900 and Cq(5) == 1587 and C0(5) == 1375
fig, ax = plt.subplots(figsize=(7, 3.3))
q = np.linspace(0, 8, 300)
ax.plot(q, Cq(q), color=XANH, lw=2, label=r'$C(q) = q^3 - 30q^2 + 400q + 212$ (đúng)')
ax.plot(q, C0(q), '--', color='gray', lw=1.5, label=r'$q^3 - 30q^2 + 400q$ (quên hằng số)')
for qq, yy, txt, dx, dy in [(2, 900, '(2; 900)\nđiều kiện cho trước', -1.9, 250),
                            (5, 1587, '(5; 1587) đáp số', -2.6, 250)]:
    ax.plot(qq, yy, 'o', color=DO)
    ax.annotate(txt, xy=(qq, yy), xytext=(qq + dx, yy + dy), fontsize=9, arrowprops=dict(arrowstyle='->'))
ax.plot(5, 1375, 'o', color='gray'); ax.annotate('1375 (sai)', xy=(5, 1375), xytext=(5.5, 1050), fontsize=9,
                                               arrowprops=dict(arrowstyle='->', color='gray'))
ax.set_xlabel('q (đơn vị sản phẩm)'); ax.set_ylabel('C (đô-la)')
ax.set_title('Ví dụ 3: hàm chi phí tìm được từ chi phí cận biên')
ax.legend(loc='lower right', fontsize=8.5); ax.set_ylim(-100, 2300)
luu(fig, 'b06-vd3-chi-phi.png')

# 3) Ví dụ 6: p(x) = -135 sqrt(9 + x^2) + 705
p = lambda x: -135 * np.sqrt(9 + x**2) + 705
x20 = np.sqrt((685 / 135)**2 - 9)
assert abs(p(4) - 30) < 1e-9 and abs(p(0) - 300) < 1e-9 and abs(p(3) - 132.24) < 0.01
assert abs(x20 - 4.09) < 0.01 and abs(p(x20) - 20) < 1e-9
fig, ax = plt.subplots(figsize=(7, 3.3))
x = np.linspace(0, 4.4, 300)
ax.plot(x, p(x), color=XANH, lw=2, label=r'$p(x) = -135\sqrt{9 + x^2} + 705$')
for xx, txt, dx, dy in [(0, '(0; 300)\ncầu bằng 0', 0.25, 10), (3, '(3; 132.24)', 0.2, 40),
                        (4, '(4; 30) điều kiện', -1.9, -15), (x20, '(4.09; 20)', -0.2, 55)]:
    ax.plot(xx, p(xx), 'o', color=DO)
    ax.annotate(txt, xy=(xx, p(xx)), xytext=(xx + dx, p(xx) + dy), fontsize=9, arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('x (trăm đơn vị hàng)'); ax.set_ylabel('p (đô-la/đơn vị)')
ax.set_title('Ví dụ 6: hàm cầu tìm được từ tốc độ thay đổi giá'); ax.set_ylim(-20, 370)
ax.legend(loc='upper right', fontsize=9)
luu(fig, 'b06-vd6-ham-cau.png')

# 4) Câu 250: P(x) = (2/3)x^(3/2) - 8x + C, P(64) = 0
Cc = 8 * 64 - (2 / 3) * 64**1.5
P = lambda x: (2 / 3) * x**1.5 - 8 * x + Cc
assert abs(Cc - 170.67) < 0.01 and abs(P(64)) < 1e-9 and abs(P(144) - 170.67) < 0.01
fig, ax = plt.subplots(figsize=(7, 3.3))
x = np.linspace(0, 160, 400)
ax.plot(x, P(x), color=XANH, lw=2, label=r'$P(x) = \frac{2}{3}x^{3/2} - 8x + 170.67$')
for xx, txt, dx, dy in [(64, '(64; 0) hoà vốn', -10, 45), (144, '(144; 170.67)', -60, 20), (0, '(0; 170.67)', 8, 15)]:
    ax.plot(xx, P(xx), 'o', color=DO)
    ax.annotate(txt, xy=(xx, P(xx)), xytext=(xx + dx, P(xx) + dy), fontsize=9, arrowprops=dict(arrowstyle='->'))
truc(ax)
ax.set_xlabel('x (số ghế bán được)'); ax.set_ylabel('P (trăm đô-la)')
ax.set_title('Câu 250: lợi nhuận tìm từ lợi nhuận cận biên và điểm hoà vốn')
ax.legend(loc='upper center', fontsize=9)
luu(fig, 'b06-c250-loi-nhuan.png')

# 5) Tổng Riemann: xấp xỉ diện tích dưới y = x^2 + 1 trên [0; 2] bằng hình chữ nhật
f = lambda x: x**2 + 1
dung = 8 / 3 + 2
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3), sharey=True)
for ax, n in zip(axs, [6, 24]):
    dx = 2 / n
    xs = np.arange(n) * dx + dx  # điểm mút phải
    tong = np.sum(f(xs)) * dx
    ax.bar(xs - dx / 2, f(xs), width=dx, color=CAM, alpha=0.35, edgecolor=CAM)
    xx = np.linspace(0, 2, 200); ax.plot(xx, f(xx), color=XANH, lw=2)
    ax.set_title(f'n = {n} hình chữ nhật: tổng ≈ {tong:.3f}', fontsize=10)
    ax.set_xlabel('x')
axs[0].set_ylabel('y')
assert abs(tp(f, 0, 2) - dung) < 1e-6
fig.suptitle(r'Diện tích thật dưới $y = x^2 + 1$ trên [0; 2] là $\frac{14}{3} \approx 4.667$', fontsize=11)
luu(fig, 'b06-riemann.png')


def ve_dien_tich(ten, f, a, b, xmin, xmax, tieu_de, nhan, ket_qua, chu, vi_tri_chu, xlabel='x', ylabel='y',
                 mau=XANH):
    fig, ax = plt.subplots(figsize=(7, 3.3))
    x = np.linspace(xmin, xmax, 500)
    ax.plot(x, f(x), color=mau, lw=2, label=nhan)
    xs = np.linspace(a, b, 400)
    ax.fill_between(xs, f(xs), 0, where=f(xs) >= 0, color=CAM, alpha=0.4, interpolate=True)
    ax.fill_between(xs, f(xs), 0, where=f(xs) < 0, color=DO, alpha=0.3, interpolate=True)
    gt = tp(f, a, b)
    assert abs(gt - ket_qua) < 1e-4, (ten, gt, ket_qua)
    ax.text(*vi_tri_chu, chu, fontsize=10, ha='center',
            bbox=dict(boxstyle='round', fc='white', ec='gray', alpha=0.9))
    truc(ax); ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.set_title(tieu_de)
    ax.legend(loc='upper left', fontsize=9)
    return fig, ax


# 6) Ví dụ 7: thửa đất dưới y = x^3 + 1, 0 <= x <= 1
fig, ax = ve_dien_tich('vd7', lambda x: x**3 + 1, 0, 1, -0.2, 1.25, 'Ví dụ 7: thửa đất giáp sông',
                       r'bờ sông $y = x^3 + 1$', 1.25, r'$S = \int_0^1 (x^3 + 1)\,dx = 1.25$' + '\n= 12 500 ft²',
                       (0.5, 0.55), xlabel='x (trăm feet)', ylabel='y (trăm feet)')
for xx in [0, 1]:
    ax.plot(xx, xx**3 + 1, 'o', color=DO)
ax.annotate('(1; 2)', xy=(1, 2), xytext=(1.05, 2.2), fontsize=9)
ax.annotate('(0; 1)', xy=(0, 1), xytext=(-0.18, 1.25), fontsize=9)
ax.set_ylim(-0.2, 2.8)
luu(fig, 'b06-vd7-thua-dat.png')

# 7) Ví dụ 8: y = 2x + 1 trên [1; 3]
fig, ax = ve_dien_tich('vd8', lambda x: 2 * x + 1, 1, 3, 0, 3.6, 'Ví dụ 8: miền dưới đường thẳng là hình thang',
                       r'$y = 2x + 1$', 10, r'$S = \int_1^3 (2x + 1)\,dx = 10$', (2, 1.5))
for xx in [1, 3]:
    ax.plot(xx, 2 * xx + 1, 'o', color=DO)
    ax.annotate(f'({xx}; {2 * xx + 1})', xy=(xx, 2 * xx + 1), xytext=(xx - 0.55, 2 * xx + 1.5), fontsize=9)
ax.set_ylim(-0.5, 9)
luu(fig, 'b06-vd8-hinh-thang.png')

# 8) Ví dụ 9b: 1/x - x^2 trên [1; 4] (âm)
fig, ax = ve_dien_tich('vd9b', lambda x: 1 / x - x**2, 1, 4, 0.5, 4.3, 'Ví dụ 9b: tích phân xác định có thể âm',
                       r'$y = \frac{1}{x} - x^2$', np.log(4) - 21,
                       r'$\int_1^4 \left(\frac{1}{x} - x^2\right) dx = \ln 4 - 21 \approx -19.61$', (2.6, -6))
ax.plot(1, 0, 'o', color=DO); ax.annotate('(1; 0)', xy=(1, 0), xytext=(0.6, 1.5), fontsize=9)
ax.plot(4, 1 / 4 - 16, 'o', color=DO); ax.annotate('(4; −15.75)', xy=(4, -15.75), xytext=(3.0, -15.5), fontsize=9)
ax.set_ylim(-18, 4); ax.legend(loc='lower left', fontsize=9)
luu(fig, 'b06-vd9b-tich-phan-am.png')

# 9) Câu 157/282: sqrt(x)(x + 2) trên [0; 1]
fig, ax = ve_dien_tich('c157', lambda x: np.sqrt(x) * (x + 2), 0, 1, 0, 1.3,
                       'Câu 157, 282: diện tích dưới đường cong', r'$f(x) = \sqrt{x}\,(x + 2)$', 26 / 15,
                       r'$S = \frac{26}{15} \approx 1.733$', (0.62, 0.6))
ax.plot(1, 3, 'o', color=DO); ax.annotate('(1; 3)', xy=(1, 3), xytext=(1.05, 2.6), fontsize=9)
luu(fig, 'b06-c157-can-x.png')

# 10) Câu 254: sqrt(x)(x + 3) trên [0; 4]
fig, ax = ve_dien_tich('c254', lambda x: np.sqrt(x) * (x + 3), 0, 4, 0, 4.6,
                       'Câu 254: diện tích dưới đường cong', r'$f(x) = \sqrt{x}\,(x + 3)$', 28.8,
                       r'$S = \frac{144}{5} = 28.8$', (2.7, 3))
ax.plot(4, 14, 'o', color=DO); ax.annotate('(4; 14)', xy=(4, 14), xytext=(3.3, 15), fontsize=9)
ax.set_ylim(-0.5, 18)
luu(fig, 'b06-c254-can-x.png')

# 11) Câu 162/223: một phần tư hình tròn bán kính 2
fig, ax = ve_dien_tich('c162', lambda x: np.sqrt(np.clip(4 - x**2, 0, None)), 0, 2, -2, 2,
                       'Câu 162, 223: $y = \\sqrt{4 - x^2}$ là nửa trên đường tròn bán kính 2',
                       r'$y = \sqrt{4 - x^2}$', np.pi, r'$\int_0^2 \sqrt{4 - x^2}\,dx = \pi$', (0.85, 0.7))
ax.set_aspect('equal'); ax.set_ylim(-0.3, 2.6); ax.set_xlim(-2.3, 2.3)
ax.plot([0, 2], [0, 0], color=DO, lw=2); ax.text(1, -0.25, 'R = 2', ha='center', fontsize=9, color=DO)
luu(fig, 'b06-c162-phan-tu-tron.png')

# 12) Câu 226: y = x e^(-x^2)
g = lambda x: x * np.exp(-x**2)
assert abs(tp(g, 0, 12) - 0.5) < 1e-6 and abs(tp(lambda x: np.abs(g(x)), -12, 12) - 1) < 1e-6
fig, ax = ve_dien_tich('c226', g, -3.5, 3.5, -3.5, 3.5, 'Câu 226: hai mảnh đối xứng, mỗi mảnh diện tích 1/2',
                       r'$y = x e^{-x^2}$', 0.0, 'mảnh phải: 1/2\nmảnh trái: 1/2\ntổng diện tích = 1', (2.3, -0.35))
ax.set_ylim(-0.55, 0.6)
luu(fig, 'b06-c226-hai-manh.png')

# 13) Câu 275: y = x|x| trên [alpha; beta], minh hoạ alpha = -1, beta = 2
al, be = -1.0, 2.0
h = lambda x: x * np.abs(x)
assert abs(tp(h, al, be) - (al**3 + be**3) / 3) < 1e-6
fig, ax = ve_dien_tich('c275', h, al, be, -1.6, 2.3, r'Câu 275: $y = x|x|$ (minh hoạ $\alpha = -1$, $\beta = 2$)',
                       r'$y = x|x|$', (al**3 + be**3) / 3,
                       'phần âm: ' + r'$\frac{\alpha^3}{3} = -\frac{1}{3}$' + '\nphần dương: ' +
                       r'$\frac{\beta^3}{3} = \frac{8}{3}$' + '\ntổng = ' + r'$\frac{7}{3}$', (-0.6, 2.2))
ax.annotate('x < 0: y = −x²', xy=(-1, -1), xytext=(-1.55, -2.4), fontsize=9, arrowprops=dict(arrowstyle='->'))
ax.annotate('x ≥ 0: y = x²', xy=(1.5, 2.25), xytext=(0.3, 3.6), fontsize=9, arrowprops=dict(arrowstyle='->'))
ax.set_ylim(-3, 5)
luu(fig, 'b06-c275-x-tri-tuyet-doi.png')

# 14) Ví dụ 12: C'(q) = 3(q - 4)^2, q từ 6 đến 10
fig, ax = ve_dien_tich('vd12', lambda q: 3 * (q - 4)**2, 6, 10, 2, 11, 'Ví dụ 12: thay đổi ròng = diện tích dưới chi phí cận biên',
                       r"$C'(q) = 3(q - 4)^2$", 208, 'C(10) − C(6) = 208 đô-la', (8.4, 30),
                       xlabel='q (đơn vị sản phẩm)', ylabel="C'(q) (đô-la/đơn vị)")
for qq in [6, 10]:
    ax.plot(qq, 3 * (qq - 4)**2, 'o', color=DO)
    ax.annotate(f'({qq}; {3 * (qq - 4)**2})', xy=(qq, 3 * (qq - 4)**2), xytext=(qq - 1.6, 3 * (qq - 4)**2 + 8), fontsize=9)
ax.set_ylim(-5, 125)
luu(fig, 'b06-vd12-thay-doi-rong.png')

# 15) Câu 159 và 248: hai bài thay đổi ròng của chi phí
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3))
for ax, (cv, a, b, kq, nhan, tt) in zip(axs, [
        (lambda q: 5 * q * (q - 4), 6, 12, 1440, r"$C'(q) = 5q(q - 4)$", 'Câu 159: q từ 6 lên 12'),
        (lambda q: 4 * q * (q - 3), 5, 10, 2150 / 3, r"$C'(q) = 4q(q - 3)$", 'Câu 248: q từ 5 lên 10')]):
    q = np.linspace(0, b + 1, 400)
    ax.plot(q, cv(q), color=XANH, lw=2, label=nhan)
    qs = np.linspace(a, b, 300); ax.fill_between(qs, cv(qs), 0, color=CAM, alpha=0.4)
    gt = tp(cv, a, b); assert abs(gt - kq) < 1e-4
    ax.text((a + b) / 2, cv(a) / 2 + 5, f'diện tích = {gt:.2f}', ha='center', fontsize=9,
            bbox=dict(boxstyle='round', fc='white', ec='gray'))
    truc(ax); ax.set_title(tt, fontsize=10); ax.set_xlabel('q'); ax.legend(loc='upper left', fontsize=9)
axs[0].set_ylabel("C'(q) (đô-la/đơn vị)")
luu(fig, 'b06-c159-c248-chi-phi.png')

# 16) Ví dụ 13 và câu 160: khối protein giảm (tích phân âm)
fig, axs = plt.subplots(1, 2, figsize=(7, 3.3))
for ax, (r, a, b, kq, nhan, tt) in zip(axs, [
        (lambda t: -30 / (t + 3)**2, 0, 2, -4, r'$\frac{dm}{dt} = \frac{-30}{(t + 3)^2}$', 'Ví dụ 13: 2 giờ đầu'),
        (lambda t: -20 / (t + 5)**2, 0, 3, -1.5, r'$\frac{dm}{dt} = \frac{-20}{(t + 5)^2}$', 'Câu 160, 170, 293: 3 giờ đầu')]):
    t = np.linspace(0, b + 1.5, 400)
    ax.plot(t, r(t), color=XANH, lw=2, label=nhan)
    ts = np.linspace(a, b, 300); ax.fill_between(ts, r(ts), 0, color=DO, alpha=0.3)
    gt = tp(r, a, b); assert abs(gt - kq) < 1e-6
    ax.text((a + b) / 2, r(a) * 0.35, f'tích phân = {gt:.1f}\n(giảm {abs(gt):.1f} g)', ha='center', fontsize=9,
            bbox=dict(boxstyle='round', fc='white', ec='gray'))
    truc(ax); ax.set_title(tt, fontsize=10); ax.set_xlabel('t (giờ)'); ax.legend(loc='lower right', fontsize=10)
    ax.set_ylim(r(0) * 1.15, 0.6)
axs[0].set_ylabel('tốc độ (g/giờ)')
luu(fig, 'b06-protein.png')
print('Xong, mọi assert đều qua.')
