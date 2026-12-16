#!/usr/bin/env python3
"""Hình cho Bài 0 (kiến thức nền). Chạy: python3 hinh/ve_bai_00.py"""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
D = Path(__file__).parent; plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
def save(fig, name): fig.tight_layout(); fig.savefig(D/name, dpi=150); plt.close(fig)

# 1. Trục số và khoảng (−∞; 2)
fig, ax = plt.subplots(figsize=(6.4, 1.6))
ax.axhline(0, color='k', lw=1); ax.set_xlim(-4, 6); ax.set_ylim(-1, 1); ax.set_yticks([])
ax.set_xticks(range(-4, 7)); ax.spines[['left','right','top']].set_visible(False)
ax.plot([-4, 2], [0, 0], color='#1f77b4', lw=5, alpha=.6)
ax.plot(2, 0, 'o', ms=10, mfc='white', mec='#1f77b4', mew=2)
ax.annotate(r'$x < 2$: mọi số bên trái 2 (không lấy 2, chấm rỗng)', (0, .25), ha='center', color='#1f77b4')
ax.set_title(r'Khoảng $(-\infty;\,2)$ trên trục số', fontsize=10); save(fig, 'b00-truc-so.png')

# 2. Mặt phẳng tọa độ: đường thẳng y = 2x + 1 và parabol y = x^2 - 4x + 3
x = np.linspace(-1, 5, 300)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(x, 2*x + 1, label=r'$y = 2x + 1$ (đường thẳng)')
ax.plot(x, x**2 - 4*x + 3, label=r'$y = x^2 - 4x + 3$ (parabol)')
for xx in (1, 3):
    yy = xx**2 - 4*xx + 3; assert yy == 0; ax.plot(xx, yy, 'o', color='C1')
ax.annotate('cắt trục hoành\ntại x = 1 và x = 3', (3, 0), (3.4, 4), arrowprops=dict(arrowstyle='->'))
ax.plot(2, -1, 'o', color='C3'); ax.annotate('đỉnh (2; −1)', (2, -1), (0.6, -2.6), arrowprops=dict(arrowstyle='->'))
assert 2**2 - 4*2 + 3 == -1
ax.plot(1, 3, 's', color='C0'); ax.annotate('x = 1 → y = 2·1 + 1 = 3', (1, 3), (-0.9, 7), arrowprops=dict(arrowstyle='->'))
ax.axhline(0, color='k', lw=.8); ax.axvline(0, color='k', lw=.8); ax.grid(alpha=.3)
ax.set_xlabel('x (trục hoành)'); ax.set_ylabel('y (trục tung)'); ax.set_ylim(-3, 11); ax.legend(loc='upper left', fontsize=8)
ax.set_title('Đồ thị: mỗi điểm (x; y) thỏa công thức của hàm'); save(fig, 'b00-do-thi.png')

# 3. Hàm mũ e^x và logarit ln x
fig, ax = plt.subplots(figsize=(6.4, 3.6))
x1 = np.linspace(-2, 2.2, 300); x2 = np.linspace(0.05, 6, 300)
ax.plot(x1, np.exp(x1), label=r'$y = e^{x}$'); ax.plot(x2, np.log(x2), label=r'$y = \ln x$')
ax.plot(0, 1, 'o', color='C0'); ax.annotate(r'$e^{0} = 1$', (0, 1), (-1.9, 2.5), arrowprops=dict(arrowstyle='->'))
ax.plot(1, 0, 'o', color='C1'); ax.annotate(r'$\ln 1 = 0$', (1, 0), (2, -1.6), arrowprops=dict(arrowstyle='->'))
ax.plot(np.e, 1, 'o', color='C1'); ax.annotate(r'$\ln e = 1$', (np.e, 1), (3.6, 0.4), arrowprops=dict(arrowstyle='->'))
ax.axhline(0, color='k', lw=.8); ax.axvline(0, color='k', lw=.8); ax.grid(alpha=.3); ax.set_ylim(-3, 6)
ax.set_xlabel('x'); ax.set_ylabel('y'); ax.legend(); ax.set_title(r'$e^{x}$ luôn dương; $\ln x$ chỉ có nghĩa khi $x > 0$')
save(fig, 'b00-mu-log.png')
print('ok')
