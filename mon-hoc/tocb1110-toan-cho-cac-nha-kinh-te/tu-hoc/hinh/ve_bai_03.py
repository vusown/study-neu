# Vẽ hình Bài 3 (Đạo hàm và vi phân của hàm số, Phần 2). Chạy: python3 hinh/ve_bai_03.py
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9.5, 'axes.grid': True,
                     'grid.alpha': 0.3, 'figure.dpi': 150})


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, ten), dpi=150)
    plt.close(fig)
    print('Đã vẽ', ten)


# 1) Chi phí cận biên và chi phí thực tế (Ví dụ 1, câu 20): C(x) = x^2/8 + 3x + 98 tại x0 = 36
C = lambda x: x**2 / 8 + 3 * x + 98
dC = lambda x: x / 4 + 3
x0 = 36
assert dC(x0) == 12 and abs((C(37) - C(36)) - 12.125) < 1e-9 and C(36) == 368
fig, ax = plt.subplots(figsize=(6.4, 3.8))
x = np.linspace(33.5, 38.5, 200)
ax.plot(x, C(x), color='#1f5f8b', lw=2, label=r'$C(x)=\frac{1}{8}x^2+3x+98$')
ax.plot(x, C(x0) + dC(x0) * (x - x0), '--', color='#c62828', lw=1.4,
        label=r"Tiếp tuyến tại $x=36$, độ dốc $C'(36)=12$")
ax.plot([36, 37], [C(36), C(36)], color='gray', lw=1)
ax.plot([37, 37], [C(36), C(37)], color='#2e7d32', lw=2.5, label='Chi phí thực tế $C(37)-C(36)=12.125$')
ax.plot([37.06, 37.06], [C(36), C(36) + 12], color='#c62828', lw=2.5,
        label=r"Ước tính bằng cận biên $C'(36)=12$")
ax.plot([36, 37], [C(36), C(37)], 'o', color='#1f5f8b')
ax.annotate('(36; 368)', (36, C(36)), xytext=(34.3, 372), arrowprops=dict(arrowstyle='->'))
ax.annotate('(37; 380.125)', (37, C(37)), xytext=(37.4, 374), arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('Sản lượng $x$ (đơn vị)')
ax.set_ylabel('Tổng chi phí $C$ (đô la)')
ax.set_title('Chi phí của đơn vị thứ 37: ước tính 12, thực tế 12.125')
ax.legend(fontsize=7.5, loc='upper left')
luu(fig, 'b03-can-bien-chi-phi.png')

# 2) Lợi nhuận cận biên (Ví dụ 2, câu 21): P(x) = -0.0035x^3 + 0.07x^2 + 25x - 200
P = lambda x: -0.0035 * x**3 + 0.07 * x**2 + 25 * x - 200
dP = lambda x: -0.0105 * x**2 + 0.14 * x + 25
assert abs(dP(10) - 25.35) < 1e-9 and abs(dP(80) + 31) < 1e-9
fig, ax = plt.subplots(figsize=(6.4, 3.8))
x = np.linspace(0, 95, 400)
ax.plot(x, P(x), color='#1f5f8b', lw=2, label=r'$P(x)=-0.0035x^3+0.07x^2+25x-200$')
for a, mau, ten in [(10, '#2e7d32', r"$P'(10)=25.35>0$: nên tăng"), (80, '#c62828', r"$P'(80)=-31<0$: nên giảm")]:
    xx = np.linspace(a - 10, a + 10, 50)
    ax.plot(xx, P(a) + dP(a) * (xx - a), '--', color=mau, lw=1.6, label=ten)
    ax.plot(a, P(a), 'o', color=mau)
    ax.annotate(f'({a}; {P(a):.1f})', (a, P(a)), xytext=(a + 3, P(a) + 60), fontsize=8)
ax.set_xlabel('Sản lượng $x$ (trăm máy ảnh)')
ax.set_ylabel('Lợi nhuận $P$ (nghìn đô la)')
ax.set_title('Dấu của lợi nhuận cận biên quyết định tăng hay giảm sản xuất')
ax.set_ylim(-520, 900)
ax.legend(fontsize=7.5, loc='lower center')
luu(fig, 'b03-loi-nhuan-can-bien.png')

# 3) Sản phẩm cận biên của lao động (câu 310): Q = 48 sqrt(L) tại L = 144
Q = lambda L: 48 * np.sqrt(L)
dQ = lambda L: 24 / np.sqrt(L)
assert dQ(144) == 2 and Q(144) == 576 and 20 / (2 * np.sqrt(100)) == 1
fig, ax = plt.subplots(figsize=(6.4, 3.8))
L = np.linspace(1, 300, 400)
ax.plot(L, Q(L), color='#1f5f8b', lw=2, label=r'$Q=48\sqrt{L}$')
LL = np.linspace(60, 230, 50)
ax.plot(LL, Q(144) + dQ(144) * (LL - 144), '--', color='#c62828', lw=1.5,
        label=r"Tiếp tuyến tại $L=144$: độ dốc $MPL=Q'(144)=2$")
ax.plot(144, Q(144), 'o', color='#c62828')
ax.annotate('(144; 576)', (144, Q(144)), xytext=(165, 480), arrowprops=dict(arrowstyle='->'))
ax.set_xlabel('Lao động $L$ (đơn vị lao động)')
ax.set_ylabel('Sản lượng $Q$')
ax.set_title('Sản phẩm hiện vật cận biên của lao động = độ dốc tiếp tuyến')
ax.legend(fontsize=8, loc='lower right')
luu(fig, 'b03-mpl.png')

# 4) Vi phân dy và số gia Δy (Ví dụ 6, câu 25): f(x) = x^3 - 7x^2 + 2, x0 = 6, dx = 1
f = lambda x: x**3 - 7 * x**2 + 2
df = lambda x: 3 * x**2 - 14 * x
x0, h = 6, 1
assert f(6) == -34 and f(7) == 2 and df(6) == 24
fig, ax = plt.subplots(figsize=(6.4, 3.8))
x = np.linspace(4.8, 7.6, 300)
ax.plot(x, f(x), color='#1f5f8b', lw=2, label=r'$f(x)=x^3-7x^2+2$')
ax.plot(x, f(x0) + df(x0) * (x - x0), '--', color='#c62828', lw=1.4, label=r"Tiếp tuyến tại $x=6$, độ dốc $f'(6)=24$")
ax.plot([6, 7], [f(6), f(6)], color='gray', lw=1)
ax.annotate('', xy=(7, f(7)), xytext=(7, f(6)), arrowprops=dict(arrowstyle='<->', color='#2e7d32', lw=2))
ax.annotate('', xy=(6.9, f(6) + 24), xytext=(6.9, f(6)), arrowprops=dict(arrowstyle='<->', color='#c62828', lw=2))
ax.text(7.05, -16, r'$\Delta y=f(7)-f(6)=36$', color='#2e7d32')
ax.text(6.05, -6, r"$dy=f'(6)\cdot dx=24$", color='#c62828', ha='left')
ax.text(6.35, -38.5, r'$dx=\Delta x=1$', color='gray')
ax.plot([6, 7], [f(6), f(7)], 'o', color='#1f5f8b')
ax.set_xlabel('$x$')
ax.set_ylabel('$y=f(x)$')
ax.set_title(r'Vi phân $dy$ đi theo tiếp tuyến, số gia $\Delta y$ đi theo đường cong')
ax.legend(fontsize=8, loc='upper left')
luu(fig, 'b03-vi-phan.png')

# 5) Đường tròn x^2 + y^2 = 25 và tiếp tuyến tại (3, 4), (3, -4) (Ví dụ 8, câu 27)
assert 3**2 + 4**2 == 25
fig, ax = plt.subplots(figsize=(6.4, 3.8))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(5 * np.cos(t), 5 * np.sin(t), color='#1f5f8b', lw=2, label=r'$x^2+y^2=25$')
xx = np.linspace(0, 6.5, 50)
for (a, b), mau in [((3, 4), '#c62828'), ((3, -4), '#2e7d32')]:
    k = -a / b
    ax.plot(xx, b + k * (xx - a), '--', color=mau, lw=1.5, label=f'Tiếp tuyến tại ({a}; {b}), độ dốc ' + (r'$-\frac{3}{4}$' if k < 0 else r'$\frac{3}{4}$'))
    ax.plot(a, b, 'o', color=mau)
ax.set_aspect('equal')
ax.set_xlim(-6, 15)
ax.set_ylim(-6.5, 6.5)
ax.set_xlabel('$x$')
ax.set_ylabel('$y$')
ax.set_title(r"Độ dốc tiếp tuyến $y'=-\frac{x}{y}$ của đường tròn")
ax.legend(fontsize=7.5, loc='center right')
luu(fig, 'b03-duong-tron.png')

# 6) Đường cong ẩn (x^2 + 2y)^3 = 2xy^2 + 64 tại (0, 2) (câu 134)
F = lambda x, y: (x**2 + 2 * y)**3 - 2 * x * y**2 - 64
Fx = lambda x, y: 6 * x * (x**2 + 2 * y)**2 - 2 * y**2
Fy = lambda x, y: 6 * (x**2 + 2 * y)**2 - 4 * x * y
assert F(0, 2) == 0 and Fx(0, 2) == -8 and Fy(0, 2) == 96
k = -Fx(0, 2) / Fy(0, 2)
assert abs(k - 1 / 12) < 1e-12
fig, ax = plt.subplots(figsize=(6.4, 3.8))
X, Y = np.meshgrid(np.linspace(-3, 3, 500), np.linspace(-1, 4, 500))
ax.contour(X, Y, F(X, Y), levels=[0], colors='#1f5f8b', linewidths=2)
ax.plot([], [], color='#1f5f8b', lw=2, label=r'$(x^2+2y)^3=2xy^2+64$')
xx = np.linspace(-2.5, 2.5, 50)
ax.plot(xx, 2 + k * xx, '--', color='#c62828', lw=1.5, label=r'Tiếp tuyến tại $(0;\,2)$, độ dốc $\frac{1}{12}$')
ax.plot(0, 2, 'o', color='#c62828')
ax.set_xlim(-3, 3)
ax.set_ylim(-1, 4)
ax.set_xlabel('$x$')
ax.set_ylabel('$y$')
ax.set_title('Đường cong cho bởi phương trình ẩn và tiếp tuyến tại (0; 2)')
ax.legend(fontsize=8, loc='lower left')
luu(fig, 'b03-c134-tiep-tuyen.png')

# 7) Đường mức sản lượng Q = 0.05x^2 + 0.16xy + 0.03y^2 qua (50, 100) (câu 135)
Qf = lambda x, y: 0.05 * x**2 + 0.16 * x * y + 0.03 * y**2
Qx = lambda x, y: 0.1 * x + 0.16 * y
Qy = lambda x, y: 0.16 * x + 0.06 * y
Q0 = Qf(50, 100)
assert abs(Q0 - 1225) < 1e-9 and abs(Qx(50, 100) - 21) < 1e-9 and abs(Qy(50, 100) - 14) < 1e-9
k = -Qx(50, 100) / Qy(50, 100)
assert abs(k + 1.5) < 1e-12
# kiểm tra số: tăng x lên 51, giữ Q0 thì y giảm khoảng 1.5
yy = np.linspace(90, 110, 200001)
y51 = yy[np.argmin(abs(Qf(51, yy) - Q0))]
assert abs((y51 - 100) + 1.5) < 0.05
fig, ax = plt.subplots(figsize=(6.4, 3.8))
X, Y = np.meshgrid(np.linspace(30, 70, 400), np.linspace(70, 130, 400))
ax.contour(X, Y, Qf(X, Y), levels=[Q0], colors='#1f5f8b', linewidths=2)
ax.plot([], [], color='#1f5f8b', lw=2, label=r'Đường mức $Q=1225$')
xx = np.linspace(38, 62, 50)
ax.plot(xx, 100 + k * (xx - 50), '--', color='#c62828', lw=1.5, label=r'Tiếp tuyến tại $(50;\,100)$, độ dốc $-1.5$')
ax.plot(50, 100, 'o', color='#c62828')
ax.plot(51, y51, 's', color='#2e7d32', ms=5, label=f'(51; {y51:.2f}): vẫn sản lượng 1225')
ax.set_xlabel('$x$: giờ lao động có kỹ năng')
ax.set_ylabel('$y$: giờ lao động giản đơn')
ax.set_title('Giữ sản lượng không đổi: tăng 1 giờ $x$ thì $y$ giảm khoảng 1.5 giờ')
ax.legend(fontsize=8, loc='upper right')
luu(fig, 'b03-c135-duong-muc.png')

# 8) Tốc độ liên quan (Ví dụ 10, câu 29): C^2 - 3q^3 = 4275, q = 15, dq/dt = 0.2
Cq = lambda q: np.sqrt(4275 + 3 * q**3)
assert Cq(15) == 120
dCdq = 9 * 15**2 / (2 * 120)
assert abs(dCdq - 8.4375) < 1e-12 and abs(dCdq * 0.2 - 1.6875) < 1e-12
fig, ax = plt.subplots(figsize=(6.4, 3.8))
q = np.linspace(5, 25, 300)
ax.plot(q, Cq(q), color='#1f5f8b', lw=2, label=r'$C^2-3q^3=4275$ (phần $C>0$)')
qq = np.linspace(11, 19, 50)
ax.plot(qq, 120 + dCdq * (qq - 15), '--', color='#c62828', lw=1.5, label=r'Tiếp tuyến tại $q=15$: độ dốc $\frac{dC}{dq}=8.4375$')
ax.plot(15, 120, 'o', color='#c62828')
ax.annotate('(15; 120)', (15, 120), xytext=(16.5, 95), arrowprops=dict(arrowstyle='->'))
ax.text(5.5, 190, r'$\frac{dC}{dt}=\frac{dC}{dq}\cdot\frac{dq}{dt}=8.4375\cdot 0.2\approx 1.69$', fontsize=10)
ax.set_xlabel('Sản lượng $q$ (trăm đơn vị)')
ax.set_ylabel('Tổng chi phí $C$ (nghìn đô la)')
ax.set_title('Chi phí thay đổi theo thời gian vì sản lượng thay đổi theo thời gian')
ax.legend(fontsize=8, loc='lower right')
luu(fig, 'b03-toc-do-lien-quan.png')
