# Vẽ hình cho Bài 4 (PDF1 tự học trắc nghiệm). Chạy: python3 hinh/ve_bai_04.py
# Sinh các file hinh/b04-*.png. Mọi điểm đánh dấu tính từ chính hàm số, có assert kiểm tra khớp lời giải.
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
TANG, GIAM = '#2e8b57', '#c0392b'      # xanh = tăng, đỏ = giảm
LEN, XUONG = '#2c7fb8', '#e67e22'      # lõm lên, lõm xuống


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, ten), dpi=150)
    plt.close(fig)
    print('Đã vẽ', ten)


def truc(ax, xlabel='$x$', ylabel='$y$'):
    ax.axhline(0, color='black', lw=0.8)
    ax.axvline(0, color='black', lw=0.8)
    ax.grid(alpha=0.3)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def to_khoang(ax, f, a, b, mau, nhan=None, n=400):
    x = np.linspace(a, b, n)
    ax.plot(x, f(x), color=mau, lw=2.4, label=nhan)


def dau(ax, x0, y0, chu, mau='black', dx=0, dy=0, ha='center'):
    ax.plot([x0], [y0], 'o', color=mau, ms=6, zorder=5)
    ax.annotate(chu, (x0, y0), xytext=(x0 + dx, y0 + dy), ha=ha, fontsize=9,
                arrowprops=dict(arrowstyle='-', color='gray', lw=0.6) if (dx or dy) else None)


def gan(a, b, tol=1e-9):
    return abs(a - b) < tol


# ---------- 1. Ba parabol đề thật (câu 302, 312, 324) ----------
fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.6))
de = [
    (lambda x: 4 * x**2 + 12 * x - 5, -1.5, (-5, 2), 'Câu 302: $f=4x^2+12x-5$', ('D', -1e9, -1.5)),
    (lambda x: 2 * x**2 - 8 * x + 5, 2.0, (-2.5, 5.5), 'Câu 312: $f=2x^2-8x+5$', ('C', -2, -1)),
    (lambda x: 3 * x**2 - 8 * x + 4, 4 / 3, (-5.5, 4.5), 'Câu 324: $f=3x^2-8x+4$', ('D', -5, -2)),
]
for ax, (f, x0, (a, b), tieu_de, (chu, p, q)) in zip(axs, de):
    # đỉnh parabol: f'(x0) = 0, kiểm tra bằng sai phân
    h = 1e-6
    assert abs((f(x0 + h) - f(x0 - h)) / (2 * h)) < 1e-4
    to_khoang(ax, f, a, x0, GIAM, 'giảm')
    to_khoang(ax, f, x0, b, TANG, 'tăng')
    ax.axvspan(max(p, a), q, color=GIAM, alpha=0.12)
    dau(ax, x0, f(x0), f'đỉnh $x={x0:.3g}$' if x0 != 4 / 3 else r'đỉnh $x=\frac{4}{3}$', dy=(f(a) - f(x0)) * 0.25)
    ax.set_title(tieu_de + f'\nvùng tô = phương án {chu}', fontsize=9)
    truc(ax)
    ax.legend(fontsize=8, loc='upper center')
assert gan(de[0][0](-1.5), -14) and gan(de[1][0](2), -3) and gan(de[2][0](4 / 3), -4 / 3)
luu(fig, 'b04-parabol-de-that.png')

# ---------- 2. y = x^3 - 3x + 2 (câu 239) ----------
f = lambda x: x**3 - 3 * x + 2
assert gan(f(-1), 4) and gan(f(1), 0)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -2.3, -1, TANG, 'tăng')
to_khoang(ax, f, -1, 1, GIAM, 'giảm')
to_khoang(ax, f, 1, 2.3, TANG)
ax.axvspan(-1, 1, color=GIAM, alpha=0.1)
dau(ax, -1, f(-1), 'cực đại $(-1;\\,4)$', dy=0.9)
dau(ax, 1, f(1), 'cực tiểu $(1;\\,0)$', dy=-1.4)
truc(ax)
ax.set_ylim(-3, 6.5)
ax.set_title('Câu 239: $y=x^3-3x+2$ giảm trên $(-1;\\,1)$', fontsize=11)
ax.legend(fontsize=9)
luu(fig, 'b04-bac-ba-239.png')

# ---------- 3. Ví dụ 1: f = x^2/(x-3) (câu 32) ----------
f = lambda x: x**2 / (x - 3)
fp = lambda x: x * (x - 6) / (x - 3)**2
assert gan(f(0), 0) and gan(f(6), 12) and gan(fp(-1), 7 / 16) and gan(fp(1), -1.25) and gan(fp(4), -8)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -6, 0, TANG, 'tăng')
to_khoang(ax, f, 0, 2.6, GIAM, 'giảm')
to_khoang(ax, f, 3.45, 6, GIAM)
to_khoang(ax, f, 6, 11, TANG)
ax.axvline(3, color='gray', ls='--', lw=1)
ax.text(3.1, -14, '$x=3$: hàm không xác định', fontsize=8, color='gray')
dau(ax, 0, 0, 'cực đại $(0;\\,0)$', dx=-2.2, dy=6)
dau(ax, 6, 12, 'cực tiểu $(6;\\,12)$', dy=-7)
truc(ax)
ax.set_ylim(-18, 30)
ax.set_title('Ví dụ 1: $f(x)=\\dfrac{x^2}{x-3}$', fontsize=11)
ax.legend(fontsize=9, loc='upper left')
luu(fig, 'b04-vd1-phan-thuc.png')

# ---------- 4. Câu 289: f = -x^3 + 3x và f' = -3x^2 + 3 ----------
f = lambda x: -x**3 + 3 * x
fp = lambda x: -3 * x**2 + 3
assert gan(fp(-1), 0) and gan(fp(1), 0) and gan(f(-1), -2) and gan(f(1), 2)
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6))
ax = axs[0]
to_khoang(ax, f, -2.2, -1, GIAM, 'giảm')
to_khoang(ax, f, -1, 1, TANG, 'tăng')
to_khoang(ax, f, 1, 2.2, GIAM)
dau(ax, -1, -2, 'cực tiểu', dy=-1.2)
dau(ax, 1, 2, 'cực đại', dy=1.0)
truc(ax, ylabel='$f(x)$')
ax.set_ylim(-4, 4)
ax.set_title('Hàm $f(x)=-x^3+3x$', fontsize=10)
ax.legend(fontsize=8, loc='lower left')
ax = axs[1]
x = np.linspace(-2.2, 2.2, 400)
ax.plot(x, fp(x), color='black', lw=2)
ax.fill_between(x, fp(x), 0, where=fp(x) < 0, color=GIAM, alpha=0.25, label="$f'<0$ (f giảm)")
ax.fill_between(x, fp(x), 0, where=fp(x) > 0, color=TANG, alpha=0.25, label="$f'>0$ (f tăng)")
dau(ax, -1, 0, '$x=-1$', dy=-2.2)
dau(ax, 1, 0, '$x=1$', dy=-2.2)
truc(ax, ylabel="$f'(x)$")
ax.set_ylim(-12, 5)
ax.set_title("Đạo hàm $f'(x)=-3x^2+3$: âm – dương – âm", fontsize=10)
ax.legend(fontsize=8, loc='lower center')
luu(fig, 'b04-f-va-dao-ham-289.png')

# ---------- 5. Ví dụ 2: f = 2x^4 - 4x^2 + 3 (câu 33) ----------
f = lambda x: 2 * x**4 - 4 * x**2 + 3
fp = lambda x: 8 * x**3 - 8 * x
assert gan(f(-1), 1) and gan(f(0), 3) and gan(f(1), 1)
assert gan(fp(-2), -48) and gan(fp(-0.5), 3) and gan(fp(0.25), -15 / 8) and gan(fp(2), 48)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -1.6, -1, GIAM, 'giảm')
to_khoang(ax, f, -1, 0, TANG, 'tăng')
to_khoang(ax, f, 0, 1, GIAM)
to_khoang(ax, f, 1, 1.6, TANG)
dau(ax, -1, 1, 'A$(-1;\\,1)$ cực tiểu', dy=-0.9)
dau(ax, 0, 3, 'B$(0;\\,3)$ cực đại', dy=1.0)
dau(ax, 1, 1, 'C$(1;\\,1)$ cực tiểu', dy=-0.9)
truc(ax)
ax.set_ylim(-0.5, 6)
ax.set_title('Ví dụ 2: $f(x)=2x^4-4x^2+3$', fontsize=11)
ax.legend(fontsize=9, loc='upper center')
luu(fig, 'b04-vd2-cuc-tri.png')

# ---------- 6. Ví dụ 3: R(t) = (63t - t^2)/(t^2 + 63) (câu 34) ----------
R = lambda t: (63 * t - t**2) / (t**2 + 63)
Rp = lambda t: -63 * (t - 7) * (t + 9) / (t**2 + 63)**2
assert gan(R(7), 3.5) and gan(Rp(7), 0) and Rp(1) > 0 and Rp(8) < 0
assert abs(Rp(1) - 0.923) < 1e-3 and abs(Rp(8) + 0.066) < 1e-3
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, R, 0, 7, TANG, 'tăng')
to_khoang(ax, R, 7, 63, GIAM, 'giảm')
dau(ax, 7, 3.5, 'doanh thu tối đa $(7;\\,3.5)$', dx=12, dy=-0.3, ha='left')
ax.axvline(7, color='gray', ls=':', lw=1)
truc(ax, '$t$ (tuần)', '$R(t)$ (triệu đô la)')
ax.set_xlim(-1, 64)
ax.set_title('Ví dụ 3: doanh thu ván trượt $R(t)$', fontsize=11)
ax.legend(fontsize=9)
luu(fig, 'b04-vd3-doanh-thu.png')

# ---------- 7. Câu 139: P(x) = 100x/(x^2 + 25) ----------
P = lambda x: 100 * x / (x**2 + 25)
assert gan(P(5), 10) and gan(P(10), 8) and gan(P(3), 300 / 34) and gan(P(25), 2500 / 650)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, P, 0, 5, TANG, 'tăng')
to_khoang(ax, P, 5, 30, GIAM, 'giảm')
dau(ax, 5, 10, 'cao nhất $(5;\\,10)$', dx=5, dy=0.6, ha='left')
for xx, chu in [(3, 'C'), (10, 'A'), (25, 'B')]:
    ax.plot([xx], [P(xx)], 's', color='gray', ms=4)
    ax.annotate(f'{chu}: $P({xx})\\approx{P(xx):.2f}$', (xx, P(xx)), xytext=(xx + 0.6, P(xx) + 0.5), fontsize=8, color='gray')
truc(ax, '$x$ (tháng)', '$P(x)$ (nghìn USD)')
ax.set_ylim(0, 12)
ax.set_title('Câu 139: lợi nhuận $P(x)=\\dfrac{100x}{x^2+25}$', fontsize=11)
ax.legend(fontsize=9, loc='upper right')
luu(fig, 'b04-loi-nhuan-139.png')

# ---------- 8. Câu 148: y = (2x-1)^3 (x+2)^2 ----------
f = lambda x: (2 * x - 1)**3 * (x + 2)**2
fp = lambda x: 10 * (2 * x - 1)**2 * (x + 2) * (x + 1)
h = 1e-6
for x0 in [-2.3, -1.5, -0.5, 0.3, 0.8]:
    assert abs((f(x0 + h) - f(x0 - h)) / (2 * h) - fp(x0)) < 1e-3
assert gan(f(-2), 0) and gan(f(-1), -27) and gan(f(0.5), 0)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -2.6, -2, TANG, 'tăng')
to_khoang(ax, f, -2, -1, GIAM, 'giảm')
to_khoang(ax, f, -1, 1.0, TANG)
dau(ax, -2, 0, 'cực đại $(-2;\\,0)$', dy=12)
dau(ax, -1, -27, 'cực tiểu $(-1;\\,-27)$', dx=0.6, dy=-6, ha='left')
dau(ax, 0.5, 0, '$x=\\frac{1}{2}$: $y\'=0$ nhưng\nvẫn tăng, không cực trị', mau='gray', dx=-0.4, dy=18, ha='right')
truc(ax)
ax.set_ylim(-60, 40)
ax.set_title('Câu 148: $y=(2x-1)^3(x+2)^2$ có 2 cực trị', fontsize=11)
ax.legend(fontsize=9, loc='lower right')
luu(fig, 'b04-tich-luy-thua-148.png')

# ---------- 9. Tự luận đề thật: câu 304 ----------
f = lambda x: (-5 * x + 2)**3 * (2 * x - 5)**2
fp = lambda x: (-5 * x + 2)**2 * (2 * x - 5) * (83 - 50 * x)
for x0 in [0.1, 0.4, 1.0, 2.0, 2.7]:
    assert abs((f(x0 + h) - f(x0 - h)) / (2 * h) - fp(x0)) < 1e-2
yct = f(83 / 50)
assert abs(yct - (-441082908 / 625000)) < 1e-6 and abs(yct + 705.73) < 0.01 and gan(f(2.5), 0)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -0.05, 83 / 50, GIAM, 'giảm')
to_khoang(ax, f, 83 / 50, 2.5, TANG, 'tăng')
to_khoang(ax, f, 2.5, 2.8, GIAM)
dau(ax, 83 / 50, yct, 'cực tiểu $(1.66;\\,-705.73)$', dx=-0.5, dy=-90, ha='right')
dau(ax, 2.5, 0, 'cực đại $(2.5;\\,0)$', dx=0.1, dy=150, ha='center')
dau(ax, 0.4, 0, '$x=0.4$: không cực trị', mau='gray', dx=0.35, dy=130, ha='left')
truc(ax)
ax.set_ylim(-850, 330)
ax.set_title('Câu 304: $y=(-5x+2)^3(2x-5)^2$', fontsize=11)
ax.legend(fontsize=9, loc='upper center')
luu(fig, 'b04-tu-luan-304.png')

# ---------- 10. Tự luận đề thật: câu 314 (vẽ y nhân 10 000) ----------
f = lambda x: (2 * x - 1)**2 * (1 - 3 * x)**3
fp = lambda x: (2 * x - 1) * (1 - 3 * x)**2 * (13 - 30 * x)
for x0 in [0.2, 0.33, 0.4, 0.45, 0.6]:
    assert abs((f(x0 + h) - f(x0 - h)) / (2 * h) - fp(x0)) < 1e-6
assert gan(f(13 / 30), -3 / 6250) and gan(f(0.5), 0) and gan(f(1 / 3), 0)
g = lambda x: f(x) * 1e4
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, g, 0.28, 13 / 30, GIAM, 'giảm')
to_khoang(ax, g, 13 / 30, 0.5, TANG, 'tăng')
to_khoang(ax, g, 0.5, 0.54, GIAM)
dau(ax, 13 / 30, g(13 / 30), 'cực tiểu $x=\\frac{13}{30}$, $y=-0.00048$', dx=-0.06, dy=-6, ha='center')
dau(ax, 0.5, 0, 'cực đại $(\\frac{1}{2};\\,0)$', dx=0.0, dy=3, ha='center')
dau(ax, 1 / 3, 0, '$x=\\frac{1}{3}$: không cực trị', mau='gray', dx=0.0, dy=3, ha='center')
ax.axhline(0, color='black', lw=0.8)
ax.grid(alpha=0.3)
ax.set_xlabel('$x$')
ax.set_ylabel('$y \\times 10\\,000$')
ax.set_ylim(-16, 6)
ax.set_title('Câu 314: $y=(2x-1)^2(1-3x)^3$ (trục tung phóng to 10 000 lần)', fontsize=10)
ax.legend(fontsize=9, loc='lower left')
luu(fig, 'b04-tu-luan-314.png')

# ---------- 11. Tự luận đề thật: câu 317 ----------
f = lambda x: (1 - 2 * x)**2 * (1 + 3 * x)**3
fp = lambda x: (1 - 2 * x) * (1 + 3 * x)**2 * (5 - 30 * x)
for x0 in [-0.5, -0.3, 0.0, 0.3, 0.6]:
    assert abs((f(x0 + h) - f(x0 - h)) / (2 * h) - fp(x0)) < 1e-5
assert gan(f(1 / 6), 1.5) and gan(f(0.5), 0) and gan(f(-1 / 3), 0)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -0.55, 1 / 6, TANG, 'tăng')
to_khoang(ax, f, 1 / 6, 0.5, GIAM, 'giảm')
to_khoang(ax, f, 0.5, 0.66, TANG)
dau(ax, 1 / 6, 1.5, 'cực đại $(\\frac{1}{6};\\,\\frac{3}{2})$', dy=0.45)
dau(ax, 0.5, 0, 'cực tiểu $(\\frac{1}{2};\\,0)$', dy=-0.6)
dau(ax, -1 / 3, 0, '$x=-\\frac{1}{3}$: không cực trị', mau='gray', dx=0.05, dy=0.7, ha='left')
truc(ax)
ax.set_ylim(-1.4, 2.6)
ax.set_title('Câu 317: $y=(1-2x)^2(1+3x)^3$', fontsize=11)
ax.legend(fontsize=9, loc='lower right')
luu(fig, 'b04-tu-luan-317.png')

# ---------- 12. Khái niệm lõm lên, lõm xuống với tiếp tuyến ----------
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.4))
for ax, (f, fp, mau, tieu_de) in zip(axs, [
        (lambda x: x**2, lambda x: 2 * x, LEN, "Lõm hướng lên: $f''>0$\nđộ dốc tiếp tuyến tăng dần, đồ thị nằm TRÊN tiếp tuyến"),
        (lambda x: -x**2, lambda x: -2 * x, XUONG, "Lõm hướng xuống: $f''<0$\nđộ dốc tiếp tuyến giảm dần, đồ thị nằm DƯỚI tiếp tuyến")]):
    x = np.linspace(-2, 2, 300)
    ax.plot(x, f(x), color=mau, lw=2.4)
    for x0 in [-1.2, 0.0, 1.2]:
        xx = np.linspace(x0 - 0.7, x0 + 0.7, 10)
        ax.plot(xx, f(x0) + fp(x0) * (xx - x0), color='gray', lw=1, ls='--')
        dau(ax, x0, f(x0), f'dốc ${fp(x0):g}$', dx=0.35 if x0 >= 0 else -0.35, dy=0.6 if mau == LEN else -0.6, mau=mau)
    ax.set_title(tieu_de, fontsize=9)
    truc(ax)
luu(fig, 'b04-lom-tiep-tuyen.png')

# ---------- 13. Ví dụ 4: f = 2x^6 - 5x^4 + 7x - 3 (câu 35) ----------
f = lambda x: 2 * x**6 - 5 * x**4 + 7 * x - 3
fpp = lambda x: 60 * x**2 * (x**2 - 1)
assert gan(fpp(-2), 720) and gan(fpp(-0.5), -45 / 4) and gan(fpp(0.5), -45 / 4) and gan(fpp(5), 36000)
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6))
ax = axs[0]
to_khoang(ax, f, -1.4, -1, LEN, 'lõm lên')
to_khoang(ax, f, -1, 1, XUONG, 'lõm xuống')
to_khoang(ax, f, 1, 1.4, LEN)
dau(ax, -1, f(-1), f'điểm uốn $(-1;\\,{f(-1):g})$', dy=4, dx=0.2)
dau(ax, 1, f(1), f'điểm uốn $(1;\\,{f(1):g})$', dy=-5, dx=-0.1)
assert gan(f(-1), -13) and gan(f(1), 1)
truc(ax, ylabel='$f(x)$')
ax.set_title('Ví dụ 4: $f(x)=2x^6-5x^4+7x-3$', fontsize=10)
ax.legend(fontsize=8, loc='upper center')
ax = axs[1]
x = np.linspace(-1.3, 1.3, 400)
ax.plot(x, fpp(x), color='black', lw=2)
ax.fill_between(x, fpp(x), 0, where=fpp(x) > 0, color=LEN, alpha=0.3, label="$f''>0$")
ax.fill_between(x, fpp(x), 0, where=fpp(x) < 0, color=XUONG, alpha=0.3, label="$f''<0$")
dau(ax, 0, 0, "$x=0$: $f''$ không đổi dấu", dy=12, dx=0.0)
truc(ax, ylabel="$f''(x)$")
ax.set_ylim(-25, 40)
ax.set_title("$f''(x)=60x^2(x^2-1)$", fontsize=10)
ax.legend(fontsize=8, loc='upper center')
luu(fig, 'b04-vd4-lom.png')

# ---------- 14. Ví dụ 5: điểm uốn (câu 36) ----------
f = lambda x: 3 * x**5 - 5 * x**4 - 1
cbrt = lambda x: np.sign(x) * np.abs(x)**(1 / 3)
assert gan(f(1), -3) and gan(f(0), -1)
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6))
ax = axs[0]
to_khoang(ax, f, -0.75, 1, XUONG, 'lõm xuống')
to_khoang(ax, f, 1, 1.75, LEN, 'lõm lên')
dau(ax, 1, -3, 'điểm uốn $(1;\\,-3)$', dx=0.1, dy=1.6)
dau(ax, 0, -1, "$(0;\\,-1)$: $f''=0$ nhưng\nkhông phải điểm uốn", mau='gray', dx=-0.05, dy=1.8)
truc(ax, ylabel='$f(x)$')
ax.set_ylim(-6, 3.5)
ax.set_title('a) $f(x)=3x^5-5x^4-1$', fontsize=10)
ax.legend(fontsize=8, loc='lower left')
ax = axs[1]
to_khoang(ax, cbrt, -2, 0, LEN, 'lõm lên ($x<0$)')
to_khoang(ax, cbrt, 0, 2, XUONG, 'lõm xuống ($x>0$)')
dau(ax, 0, 0, "điểm uốn $(0;\\,0)$\n($g''$ không tồn tại)", dx=0.5, dy=-0.9, ha='left')
truc(ax, ylabel='$g(x)$')
ax.set_title('b) $g(x)=x^{1/3}$', fontsize=10)
ax.legend(fontsize=8, loc='upper left')
luu(fig, 'b04-vd5-diem-uon.png')

# ---------- 15. Câu 140: f'' = 24(x-1)^2 không đổi dấu ----------
f = lambda x: 2 * x**4 - 8 * x**3 + 12 * x**2 - 7 * x + 5
fpp = lambda x: 24 * (x - 1)**2
for x0 in [-1, 0, 1, 2]:
    assert abs((f(x0 + 1e-3) - 2 * f(x0) + f(x0 - 1e-3)) / 1e-6 - fpp(x0)) < 1e-2
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.4))
ax = axs[0]
to_khoang(ax, f, -0.4, 2.2, LEN, 'lõm lên ở mọi nơi')
dau(ax, 1, f(1), f'$x=1$: $f(1)={f(1):g}$', dy=2.5)
assert gan(f(1), 4)
truc(ax, ylabel='$f(x)$')
ax.set_title('Câu 140: $f(x)=2x^4-8x^3+12x^2-7x+5$', fontsize=10)
ax.legend(fontsize=8)
ax = axs[1]
x = np.linspace(-0.4, 2.4, 300)
ax.plot(x, fpp(x), color='black', lw=2)
ax.fill_between(x, fpp(x), 0, color=LEN, alpha=0.3, label="$f''\\geq 0$ cả hai phía")
dau(ax, 1, 0, "$f''(1)=0$ nhưng không đổi dấu", dy=25)
truc(ax, ylabel="$f''(x)$")
ax.set_title("$f''(x)=24(x-1)^2$", fontsize=10)
ax.legend(fontsize=8, loc='upper center')
luu(fig, 'b04-khong-diem-uon-140.png')

# ---------- 16. Câu 141, 187: f = 3x^4 - 8x^3 + 6x^2 - 5x + 1 ----------
f = lambda x: 3 * x**4 - 8 * x**3 + 6 * x**2 - 5 * x + 1
fpp = lambda x: 12 * (3 * x - 1) * (x - 1)
for x0 in [0, 0.5, 2]:
    assert abs((f(x0 + 1e-3) - 2 * f(x0) + f(x0 - 1e-3)) / 1e-6 - fpp(x0)) < 1e-2
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -0.5, 1 / 3, LEN, 'lõm lên')
to_khoang(ax, f, 1 / 3, 1, XUONG, 'lõm xuống')
to_khoang(ax, f, 1, 1.9, LEN)
dau(ax, 1 / 3, f(1 / 3), 'điểm uốn $x=\\frac{1}{3}$', dx=-0.3, dy=-1.5)
dau(ax, 1, f(1), 'điểm uốn $x=1$', dx=0.1, dy=-1.6)
assert gan(f(1), -3)
truc(ax)
ax.set_ylim(-5, 5)
ax.set_title('Câu 141, 187: $f(x)=3x^4-8x^3+6x^2-5x+1$', fontsize=11)
ax.legend(fontsize=9, loc='upper center')
luu(fig, 'b04-lom-141.png')

# ---------- 17. Ví dụ 6: f = 2x^3 + 3x^2 - 12x - 7 (câu 37) ----------
f = lambda x: 2 * x**3 + 3 * x**2 - 12 * x - 7
fpp = lambda x: 12 * x + 6
assert gan(f(-2), 13) and gan(f(1), -14) and gan(fpp(-2), -18) and gan(fpp(1), 18)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
to_khoang(ax, f, -3.4, -0.5, XUONG, "lõm xuống ($f''<0$)")
to_khoang(ax, f, -0.5, 2.3, LEN, "lõm lên ($f''>0$)")
dau(ax, -2, 13, "cực đại $(-2;\\,13)$, $f''(-2)=-18$", dx=0.2, dy=5)
dau(ax, 1, -14, "cực tiểu $(1;\\,-14)$, $f''(1)=18$", dx=-0.3, dy=-8, ha='right')
truc(ax)
ax.set_ylim(-25, 24)
ax.set_title('Ví dụ 6: $f(x)=2x^3+3x^2-12x-7$', fontsize=11)
ax.legend(fontsize=9, loc='upper right')
luu(fig, 'b04-vd6-cap-hai.png')
