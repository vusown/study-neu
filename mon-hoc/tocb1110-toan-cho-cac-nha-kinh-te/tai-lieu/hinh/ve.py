#!/usr/bin/env python3
"""Vẽ lại các đồ thị toán học trong ngân hàng câu hỏi môn Toán cho các nhà kinh tế.
Chạy: python3 ve.py  (ghi PNG vào thư mục này)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.size": 12,
    "axes.titlesize": 12,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})

def style(ax, xlabel="x", ylabel="y", legend=True, legend_loc="best", legend_fontsize=10):
    ax.axhline(0, color="black", linewidth=0.8, zorder=0)
    ax.axvline(0, color="black", linewidth=0.8, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel, rotation=0, ha="left", va="bottom")
    ax.yaxis.set_label_coords(0.0, 1.02)
    ax.grid(True, linewidth=0.4, alpha=0.5)
    if legend:
        ax.legend(loc=legend_loc, frameon=False, fontsize=legend_fontsize)

def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"{name}.png", dpi=150)
    plt.close(fig)
    print("saved", name)

def fmt_vnd(n):
    return f"{n:,.0f}".replace(",", ".")

# 1) Bài 1, Ví dụ 6 — cân bằng cung cầu: S(x)=x²+14, D(x)=174-6x, xe=10, pe=114
#    như slide: trục x tới 29 (D(29)=0), vùng "Dư thừa" (giá trên 114) và "Thiếu hụt" (giá dưới 114)
x = np.linspace(0, 29, 400)
xs = np.linspace(0, np.sqrt(174 - 14), 300)
fig, ax = plt.subplots(figsize=(6.4, 4.5))
ax.plot(xs, xs**2 + 14, label="Cung: p = S(x) = x² + 14", color="#d6336c", linewidth=2)
ax.plot(x, 174 - 6*x, label="Cầu: p = D(x) = 174 − 6x", color="#d6336c", linewidth=2, linestyle="--")
p1 = np.linspace(114, 174, 100)
ax.fill_betweenx(p1, (174 - p1)/6, np.sqrt(p1 - 14), color="#74c0fc", alpha=0.5)
p2 = np.linspace(14, 114, 100)
ax.fill_betweenx(p2, np.sqrt(p2 - 14), (174 - p2)/6, color="#faa2c1", alpha=0.5)
ax.text(6.2, 150, "Dư thừa", fontsize=10)
ax.text(11, 50, "Thiếu hụt", fontsize=10)
ax.plot(10, 114, "ko")
ax.annotate("Cân bằng (10, 114)", (10, 114), textcoords="offset points", xytext=(8, 8), fontsize=10)
for yv in (14, 114, 174):
    ax.axhline(yv, color="gray", linewidth=0.6, linestyle=":")
ax.set_xlim(0, 30); ax.set_ylim(0, 190)
ax.set_xticks([0, 10, 20, 29]); ax.set_yticks([14, 114, 174])
style(ax, xlabel="x (đơn vị)", ylabel="p (đô-la)", legend_loc="upper right", legend_fontsize=9)
save(fig, "bai1-vd6-can-bang-cung-cau")

# 2) Bài 1, Ví dụ 7 — hoà vốn: R(x)=1500x-3x^2, C(x)=66500+20x, hoà vốn x=50,p=1350; công suất 300
x = np.linspace(0, 300, 400)
R = 1500*x - 3*x**2
C = 66500 + 20*x
fig, ax = plt.subplots(figsize=(5.8, 4.3))
ax.plot(x, R, label="Doanh thu: R(x) = 1.500x − 3x²", color="#1f77b4")
ax.plot(x, C, label="Chi phí: C(x) = 66.500 + 20x", color="#d62728")
x0 = 50
y0 = 1500*x0 - 3*x0**2
ax.plot(x0, y0, "ko")
ax.annotate("Hoà vốn (x = 50)", (x0, y0), textcoords="offset points", xytext=(10, -28), fontsize=10)
ax.fill_between(x, R, C, where=(x < x0), color="#d62728", alpha=0.08)
ax.fill_between(x, R, C, where=(x >= x0), color="#1f77b4", alpha=0.08)
ax.text(10, 95000, "Thua lỗ", color="#d62728", fontsize=10)
ax.text(170, 160000, "Lợi nhuận", color="#1f77b4", fontsize=10)
ax.set_xlim(0, 300); ax.set_ylim(0, 200000)
style(ax, xlabel="x (chiếc ghế)", ylabel="đô-la", legend_loc="lower right")
save(fig, "bai1-vd7-hoa-von")

# 3) Bài 2, Ví dụ 1 — lợi nhuận P(x) = -400x^2+6800x-12000, tiếp tuyến tại x=9 (P'(9)=-400)
x = np.linspace(0.5, 16.5, 400)
P = -400*x**2 + 6800*x - 12000
fig, ax = plt.subplots(figsize=(6.2, 4.3))
ax.plot(x, P, label="Lợi nhuận: P(x) = −400x² + 6.800x − 12.000", color="#1f77b4")
x9, slope9 = 9, -400
P9 = -400*x9**2 + 6800*x9 - 12000
xt = np.linspace(7, 11, 10)
ax.plot(xt, P9 + slope9*(xt - x9), "--", color="#ff7f0e", label="Tiếp tuyến tại x = 9 (độ dốc −400)")
ax.plot(x9, P9, "ko")
ax.annotate(f"(9, {fmt_vnd(P9)})", (x9, P9), textcoords="offset points", xytext=(-75, -28), fontsize=10)
ax.set_xlim(0.5, 16.5); ax.set_ylim(-14000, 19000)
style(ax, xlabel="x (nghìn đơn vị)", ylabel="P (đô-la)", legend_loc="lower center")
save(fig, "bai2-vd1-loi-nhuan")

# 4) Bài 5, Ví dụ 1 — f(x)=2x^3+3x^2-12x-7 trên [-3,0]
x = np.linspace(-3, 0, 400)
f = 2*x**3 + 3*x**2 - 12*x - 7
fig, ax = plt.subplots(figsize=(5.4, 4.6))
ax.plot(x, f, color="#1f77b4")
pts = [(-3, 2, "mút trái\nf(−3) = 2", (10, -28)),
       (-2, 13, "cực đại tuyệt đối\n(−2, 13)", (-15, 10)),
       (0, -7, "cực tiểu tuyệt đối\n(mút phải)\n(0, −7)", (-110, 5))]
for xi, fi, lab, off in pts:
    ax.plot(xi, fi, "ko")
    ax.annotate(lab, (xi, fi), textcoords="offset points", xytext=off, fontsize=9, ha="left")
ax.set_xlim(-3.6, 0.9); ax.set_ylim(-11, 17)
style(ax, xlabel="x", ylabel="f(x)", legend=False)
save(fig, "bai5-vd1-cuc-tri-doan")

# 5) Bài 5, Ví dụ 2 — f(x)=x^2+16/x trên x>0, cực tiểu tuyệt đối tại x=2
x = np.linspace(0.6, 6, 400)
f = x**2 + 16/x
fig, ax = plt.subplots(figsize=(5.4, 4.3))
ax.plot(x, f, color="#1f77b4")
ax.plot(2, 12, "ko")
ax.annotate("cực tiểu tuyệt đối (2, 12)", (2, 12), textcoords="offset points", xytext=(10, 15), fontsize=10)
ax.set_ylim(0, 40)
style(ax, xlabel="x", ylabel="f(x) = x² + 16/x", legend=False)
save(fig, "bai5-vd2-cuc-tri-khoang")

# 6) Bài 5, Ví dụ 4 — doanh thu theo giá R(p) = p(300-p^2) = 300p - p^3, 0<=p<=sqrt300
p = np.linspace(0, np.sqrt(300), 400)
R = 300*p - p**3
p_unit = 10.0  # E(p)=1 tại p=10
fig, ax = plt.subplots(figsize=(5.8, 4.4))
ax.plot(p, R, color="#1f77b4")
mask1 = p <= p_unit
mask2 = p >= p_unit
ax.fill_between(p[mask1], 0, R[mask1], color="#2ca02c", alpha=0.12)
ax.fill_between(p[mask2], 0, R[mask2], color="#d62728", alpha=0.12)
ax.plot(p_unit, 300*p_unit - p_unit**3, "ko")
ax.annotate("p = 10: co giãn đơn vị (E = 1)\nR đạt cực đại", (p_unit, 300*p_unit - p_unit**3),
            textcoords="offset points", xytext=(-15, 12), ha="right", fontsize=9)
ax.text(3.5, 350, "Cầu không co giãn\n(E < 1)\ntăng p, R tăng", color="#2ca02c", fontsize=9)
ax.text(12.5, 350, "Cầu co giãn\n(E > 1)\ntăng p, R giảm", color="#d62728", fontsize=9)
ax.set_xlim(0, np.sqrt(300)); ax.set_ylim(0, 2300)
style(ax, xlabel="p (đô-la)", ylabel="R(p)", legend=False)
save(fig, "bai5-vd4-doanh-thu-gia")

# 7) Bài 6, Ví dụ 7 — y = x^3+1, dien tich tu 0 den 1
x = np.linspace(0, 1, 200)
y = x**3 + 1
fig, ax = plt.subplots(figsize=(5.2, 4.3))
ax.plot(x, y, color="#1f77b4", label="Bờ sông: y = x³ + 1")
ax.fill_between(x, 0, y, color="#1f77b4", alpha=0.15, label="Thửa đất (diện tích cần tính)")
ax.set_xlim(-0.05, 1.3); ax.set_ylim(0, 2.3)
style(ax, xlabel="x (trăm feet)", ylabel="y (trăm feet)", legend_loc="lower right")
save(fig, "bai6-vd7-dien-tich-thua-dat")

# 8) Bài 7, Ví dụ 1 — diện tích giữa y=x^3 và y=x^2 trên [0,1]
x = np.linspace(0, 1, 200)
fig, ax = plt.subplots(figsize=(5, 4.3))
ax.plot(x, x**2, color="#1f77b4", label="y = x²")
ax.plot(x, x**3, color="#d62728", label="y = x³")
ax.fill_between(x, x**3, x**2, color="#2ca02c", alpha=0.25, label="Diện tích A = 1/12")
ax.set_xlim(-0.05, 1.1); ax.set_ylim(-0.05, 1.1)
style(ax, xlabel="x", ylabel="y", legend_loc="upper left")
save(fig, "bai7-vd1-dien-tich-hai-duong")

# 9) Bài 7, Ví dụ 2 — loi nhuan vuot troi rong giua P1'(t)=50+t^2 và P2'(t)=200+5t, 0..15
t = np.linspace(0, 15, 300)
P1 = 50 + t**2
P2 = 200 + 5*t
fig, ax = plt.subplots(figsize=(5.8, 4.4))
ax.plot(t, P2, color="#1f77b4", label="P₂'(t) = 200 + 5t (dự án 2)")
ax.plot(t, P1, color="#d62728", label="P₁'(t) = 50 + t² (dự án 1)")
ax.fill_between(t, P1, P2, color="#2ca02c", alpha=0.2, label="NE = 1.687,5 trăm đô-la")
ax.set_xlim(0, 15); ax.set_ylim(0, 300)
style(ax, xlabel="t (năm)", ylabel="trăm đô-la mỗi năm", legend_loc="lower right")
save(fig, "bai7-vd2-loi-nhuan-vuot-troi")

# 10) Bài 7, Ví dụ 3 — đường Lorenz L1=x^1.7, L2=0.8x^2+0.2x so với y=x
x = np.linspace(0, 1, 200)
fig, ax = plt.subplots(figsize=(5.2, 5.2))
ax.plot(x, x, "k--", linewidth=1, label="y = x (bình đẳng tuyệt đối)")
ax.plot(x, x**1.7, color="#1f77b4", label="L₁(x) = x^1.7 (nha sỹ), GI₁ ≈ 0,26")
ax.plot(x, 0.8*x**2 + 0.2*x, color="#d62728", label="L₂(x) = 0,8x² + 0,2x (nhà thầu), GI₂ ≈ 0,27")
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
ax.set_aspect("equal")
style(ax, xlabel="Tỷ lệ người lao động", ylabel="Tỷ lệ thu nhập",
      legend_loc="lower right", legend_fontsize=9)
save(fig, "bai7-vd3-duong-lorenz")

# 11) Bài 7, Ví dụ 8 — CS/PS: D(q) = -0.1q^2+90, S(q)=0.2q^2+q+50, can bang q=10,p=80
q = np.linspace(0, 20, 300)
Dq = -0.1*q**2 + 90
Sq = 0.2*q**2 + q + 50
fig, ax = plt.subplots(figsize=(5.8, 4.4))
ax.plot(q, Dq, color="#1f77b4", label="Cầu: p = D(q) = −0,1q² + 90")
ax.plot(q, Sq, color="#d62728", label="Cung: p = S(q) = 0,2q² + q + 50")
q0, p0 = 10, 80
qf = np.linspace(0, q0, 100)
ax.fill_between(qf, p0, -0.1*qf**2+90, color="#1f77b4", alpha=0.2, label="CS")
ax.fill_between(qf, 0.2*qf**2+qf+50, p0, color="#d62728", alpha=0.2, label="PS")
ax.plot(q0, p0, "ko")
ax.annotate("(10, 80)", (q0, p0), textcoords="offset points", xytext=(6, -16))
ax.set_xlim(0, 20); ax.set_ylim(0, 110)
style(ax, xlabel="q (nghìn chiếc)", ylabel="p (đô-la)", legend_loc="lower center", legend_fontsize=9)
save(fig, "bai7-vd8-cs-ps")

# 12) Bài 10, Ví dụ 3 — đường mức của f(x,y)=x^2+y^2 (vòng tròn đồng tâm)
fig, ax = plt.subplots(figsize=(4.8, 4.8))
theta = np.linspace(0, 2*np.pi, 200)
for c, r in zip([1, 4, 9], [1, 2, 3]):
    ax.plot(r*np.cos(theta), r*np.sin(theta), label=f"f(x, y) = {c}  (bán kính {r})")
ax.set_xlim(-3.5, 3.5); ax.set_ylim(-3.5, 3.5)
ax.set_aspect("equal")
style(ax, xlabel="x", ylabel="y", legend_loc="lower right", legend_fontsize=9)
save(fig, "bai10-vd3-duong-muc")

# 13) Bài 10, Ví dụ 5 — đường bàng quan x^1.5 y = 1280 qua (16,20)
#     slide vẽ thêm 3 đường bàng quan khác (một thấp hơn, hai cao hơn, không ghi mức); mức 640, 2.560, 3.840 chọn để minh hoạ
x = np.linspace(6, 60, 300)
fig, ax = plt.subplots(figsize=(5.2, 4.3))
for U in (640, 2560, 3840):
    ax.plot(x, U/np.power(x, 1.5), color="#d6336c", linewidth=1.5)
ax.plot(x, 1280/np.power(x, 1.5), color="#1f77b4", linewidth=2.2, label="x^1,5·y = 1.280")
ax.plot(16, 20, "ko")
ax.annotate("(16, 20)", (16, 20), textcoords="offset points", xytext=(8, 8))
ax.set_xlim(0, 62); ax.set_ylim(0, 90)
style(ax, xlabel="x (hàng hoá 1)", ylabel="y (hàng hoá 2)", legend_loc="upper right")
save(fig, "bai10-vd5-duong-bang-quan")

# 14) Bài 11, Ví dụ 6 — miền tam giác R: A(0,0) B(8,0) C(0,16)
fig, ax = plt.subplots(figsize=(4.8, 4.8))
tri_x = [0, 8, 0, 0]
tri_y = [0, 0, 16, 0]
ax.plot(tri_x, tri_y, color="#1f77b4")
ax.fill(tri_x, tri_y, color="#1f77b4", alpha=0.15)
for (xx, yy), lab in zip([(0, 0), (8, 0), (0, 16)], ["A(0, 0)", "B(8, 0)", "C(0, 16)"]):
    ax.plot(xx, yy, "ko")
    ax.annotate(lab, (xx, yy), textcoords="offset points", xytext=(6, 6))
ax.set_xlim(-1.5, 10); ax.set_ylim(-1.5, 18)
style(ax, xlabel="x", ylabel="y", legend=False)
save(fig, "bai11-vd6-mien-tam-giac")

# 15) LTTN tổng hợp — đọc đồ thị f(x) dạng cực tiểu rồi cực đại, suy ra đồ thị f'(x)
x = np.linspace(-2.2, 2.2, 400)
f = -x**3 + 3*x
fp = -3*x**2 + 3
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
ax = axes[0]
ax.plot(x, f, color="#d6336c", linewidth=2.5, label="f(x) = −x³ + 3x")
style(ax, legend_loc="upper left", legend_fontsize=9)
ax = axes[1]
ax.plot(x, fp, color="#1971c2", linewidth=2.5, label="f'(x) = −3x² + 3")
style(ax, legend_loc="upper right", legend_fontsize=9)
fig.tight_layout()
fig.savefig("lttn-dao-ham-tu-do-thi.png", dpi=150)
plt.close(fig)
print("saved lttn-dao-ham-tu-do-thi")


# ---------------- Hình bổ sung từ slide bài giảng ----------------
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

# 16) Bài 3, Ví dụ 8 — đường tròn x²+y²=25, tiếp tuyến tại (3, 4) và (3, −4)
t = np.linspace(0, 2*np.pi, 400)
fig, ax = plt.subplots(figsize=(5, 5))
ax.plot(5*np.cos(t), 5*np.sin(t), color="#1f77b4", label="x² + y² = 25")
xt = np.linspace(1.2, 5.2, 50)
ax.plot(xt, -0.75*(xt - 3) + 4, color="#d6336c", label="tiếp tuyến tại (3, 4): dy/dx = −3/4")
ax.plot(xt, 0.75*(xt - 3) - 4, color="#f08c00", label="tiếp tuyến tại (3, −4): dy/dx = 3/4")
for py in (4, -4):
    ax.plot(3, py, "ko")
    ax.annotate(f"(3, {py})".replace("-", "−"), (3, py), textcoords="offset points", xytext=(-38, 6 if py > 0 else -16))
ax.set_aspect("equal"); ax.set_xlim(-6.5, 6.5); ax.set_ylim(-6.5, 7.5)
style(ax, legend_loc="upper left", legend_fontsize=8)
save(fig, "bai3-vd8-tiep-tuyen-duong-tron")

# 17) Bài 4, Ví dụ 3 — R(t) = (63t − t²)/(t² + 63), 0 ≤ t ≤ 63, cực đại (7; 3,5)
tt = np.linspace(0, 63, 500)
R = (63*tt - tt**2)/(tt**2 + 63)
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(tt, R, color="#d6336c", linewidth=2, label="R(t) = (63t − t²)/(t² + 63)")
ax.plot(7, 3.5, "ko")
ax.annotate("(7; 3,5)", (7, 3.5), textcoords="offset points", xytext=(8, 4))
ax.plot([7, 7], [0, 3.5], ":", color="gray")
ax.set_xticks([0, 7, 20, 40, 63]); ax.set_xlim(0, 66); ax.set_ylim(0, 4.2)
style(ax, xlabel="t (tuần)", ylabel="R (triệu đô-la)", legend_loc="upper right", legend_fontsize=9)
save(fig, "bai4-vd3-doanh-thu-van-truot")

# 18) Bài 6 — họ nguyên hàm của f(x) = 3x²: y = x³ + C
xx = np.linspace(-2, 2, 300)
fig, ax = plt.subplots(figsize=(5.4, 4.6))
for C in (-2.5, 1.5, 5.5):
    ax.plot(xx, xx**3 + C, color="#1f77b4", linewidth=1, alpha=0.6)
for C, lab, col in ((np.pi, "y = x³ + π", "#2b8a3e"), (0, "y = x³", "#d6336c"), (-5, "y = x³ − 5", "#f08c00")):
    ax.plot(xx, xx**3 + C, color=col, linewidth=2.2, label=lab)
x0 = 1.0
for C in (-5, -2.5, 0, 1.5, np.pi, 5.5):  # tiếp tuyến song song tại x = 1 (độ dốc 3)
    xs_ = np.linspace(0.6, 1.4, 10)
    ax.plot(xs_, x0**3 + C + 3*(xs_ - x0), color="black", linewidth=0.9)
ax.axvline(x0, color="gray", linestyle=":", linewidth=0.8)
ax.set_ylim(-12, 13)
ax.set_title("Họ nguyên hàm của 3x²: dịch nhau theo phương thẳng đứng,\ntiếp tuyến tại cùng x song song", fontsize=10)
style(ax, legend_loc="upper left", legend_fontsize=9)
save(fig, "bai6-ho-nguyen-ham")

# 19) Bài 8, Ví dụ 3 — diện tích dưới y = ln x trên [1; e] bằng 1
xx = np.linspace(0.35, 3.2, 300)
fig, ax = plt.subplots(figsize=(5.6, 4))
ax.plot(xx, np.log(xx), color="#1f77b4", linewidth=2, label="y = ln x")
xf = np.linspace(1, np.e, 100)
ax.fill_between(xf, 0, np.log(xf), color="#faa2c1", alpha=0.6, label="A = ∫₁ᵉ ln x dx = 1")
ax.plot([np.e, np.e], [0, 1], color="gray", linestyle="--")
ax.set_xticks([1, np.e, 3], ["1", "e", "3"])
style(ax, legend_loc="upper left")
save(fig, "bai8-vd3-dien-tich-ln")

# 20) Bài 10 — bốn mặt: nón, paraboloid, nửa ellipsoid, yên ngựa
fig = plt.figure(figsize=(9, 8))
r = np.linspace(0, 2, 40); th = np.linspace(0, 2*np.pi, 60)
Rr, T = np.meshgrid(r, th)
X, Y = Rr*np.cos(T), Rr*np.sin(T)
ax = fig.add_subplot(2, 2, 1, projection="3d"); ax.plot_surface(X, Y, np.sqrt(X**2 + Y**2), cmap="Blues", alpha=0.85)
ax.set_title("(a) Nón z = √(x² + y²)", fontsize=10)
ax = fig.add_subplot(2, 2, 2, projection="3d"); ax.plot_surface(X, Y, X**2 + Y**2, cmap="Reds", alpha=0.85)
ax.set_title("(b) Paraboloid z = x² + y²", fontsize=10)
ax = fig.add_subplot(2, 2, 3, projection="3d")
r1 = np.linspace(0, 1, 40); Rr1, T1 = np.meshgrid(r1, th)
Xe, Ye = np.sqrt(3)*Rr1*np.cos(T1), (3/np.sqrt(2))*Rr1*np.sin(T1)
ax.plot_surface(Xe, Ye, 3*np.sqrt(np.clip(1 - Rr1**2, 0, 1)), cmap="Greens", alpha=0.7)
xc = np.linspace(-np.sqrt(3), np.sqrt(3), 100)
ax.plot(xc, 0*xc, np.sqrt(np.clip(9 - 3*xc**2, 0, None)), color="#1f77b4", linewidth=2.5)
for (a_, b_, c_, lab) in ((0, 0, 3, "(0, 0, 3)"), (np.sqrt(3), 0, 0, "(√3, 0, 0)"), (0, 3*np.sqrt(2)/2, 0, "(0, 3√2/2, 0)")):
    ax.scatter(a_, b_, c_, color="k", s=12); ax.text(a_, b_, c_, " " + lab, fontsize=8)
ax.set_title("(c) Nửa ellipsoid z = √(9 − 3x² − 2y²)", fontsize=10)
ax = fig.add_subplot(2, 2, 4, projection="3d")
g = np.linspace(-2, 2, 40); Xs, Ys = np.meshgrid(g, g)
ax.plot_surface(Xs, Ys, Ys**2 - Xs**2, cmap="Purples", alpha=0.85)
ax.set_title("(d) Yên ngựa z = y² − x²", fontsize=10)
for a3 in fig.axes:
    a3.set_xlabel("x"); a3.set_ylabel("y"); a3.set_zlabel("z"); a3.tick_params(labelsize=7)
save(fig, "bai10-cac-mat-bac-hai")

# 21) Bài 11, Ví dụ 1 — mặt yên ngựa z = y² − x², điểm yên ngựa (0, 0)
fig = plt.figure(figsize=(6, 5))
ax = fig.add_subplot(projection="3d")
ax.plot_surface(Xs, Ys, Ys**2 - Xs**2, cmap="Blues", alpha=0.6)
ax.plot(0*g, g, g**2, color="#d6336c", linewidth=2.5, label="x = 0: z = y² (mở lên)")
ax.plot(g, 0*g, -g**2, color="#f08c00", linewidth=2.5, label="y = 0: z = −x² (mở xuống)")
ax.scatter(0, 0, 0, color="k", s=30)
ax.text(0, 0, 0.4, "Điểm yên ngựa (0, 0)", fontsize=9)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
ax.legend(loc="upper left", fontsize=8, frameon=False)
save(fig, "bai11-vd1-yen-ngua")

# 22) Bài 11, Ví dụ 5 — vị trí kho W tối ưu với A(1, 5), B(0, 0), C(8, 0): W(3, 5/3)
fig, ax = plt.subplots(figsize=(6, 4))
pts = {"A(1, 5)": (1, 5), "B(0, 0)": (0, 0), "C(8, 0)": (8, 0)}
W = (3, 5/3)
for lab, (px, py) in pts.items():
    ax.plot([W[0], px], [W[1], py], "--", color="gray")
    ax.plot(px, py, "s", color="#1f77b4", ms=8)
    ax.annotate(lab, (px, py), textcoords="offset points", xytext=(6, 6))
ax.plot(*W, "o", color="#d6336c", ms=8)
ax.annotate("W(3, 5/3)", W, textcoords="offset points", xytext=(8, -14), color="#d6336c")
ax.set_xlim(-1, 9.5); ax.set_ylim(-1, 6.5); ax.set_aspect("equal")
style(ax, xlabel="x (mile)", ylabel="y (mile)", legend=False)
save(fig, "bai11-vd5-kho-hang")

# 23) Bài 1 — ba hàm cùng có giới hạn bằng 4 khi x → 3 (slide không cho công thức, dùng đường minh hoạ)
xx = np.linspace(0.5, 5.5, 300)
f = 4 + 0.15*(xx - 3)**3 + 0.3*(xx - 3)
fig, axes = plt.subplots(1, 3, figsize=(11, 3.6), sharey=True)
ttl = ["(a) f(3) = 4", "(b) f(3) ≠ 4", "(c) f(3) không xác định"]
for k, ax in enumerate(axes):
    ax.plot(xx, f, color="#1f77b4", linewidth=2)
    if k == 0:
        ax.plot(3, 4, "o", color="#1f77b4")
    else:
        ax.plot(3, 4, "o", mfc="white", mec="#1f77b4", ms=7, zorder=3)
    if k == 1:
        ax.plot(3, 6, "o", color="#1f77b4")
    ax.plot([3, 3], [0, 4], ":", color="gray"); ax.plot([0, 3], [4, 4], ":", color="gray")
    ax.set_xticks([3]); ax.set_yticks([4]); ax.set_xlim(0, 6); ax.set_ylim(0, 8)
    ax.set_title(ttl[k] + "\n" + "lim f(x) = 4 khi x → 3", fontsize=10)
    style(ax, legend=False)
save(fig, "bai1-gioi-han-bang-4")

# 24) Bài 1 — hai trường hợp không tồn tại giới hạn khi x → 2
fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
ax = axes[0]
ax.plot([0, 2], [3, 3], color="#d6336c", linewidth=2); ax.plot([2, 4], [5, 5], color="#d6336c", linewidth=2)
ax.plot(2, 3, "o", color="#d6336c"); ax.plot(2, 5, "o", mfc="white", mec="#d6336c", ms=7, zorder=3)
ax.set_xticks([2]); ax.set_yticks([3, 5]); ax.set_xlim(0, 4.2); ax.set_ylim(0, 6.5)
ax.set_title("(a) Giới hạn trái = 3, giới hạn phải = 5\n⇒ không tồn tại lim f(x) khi x → 2", fontsize=10)
style(ax, legend=False)
ax = axes[1]
for seg in (np.linspace(0, 1.72, 200), np.linspace(2.28, 4, 200)):
    ax.plot(seg, 1/(seg - 2)**2, color="#d6336c", linewidth=2)
ax.axvline(2, color="gray", linestyle="--")
ax.set_xticks([2]); ax.set_yticks([]); ax.set_xlim(0, 4.2); ax.set_ylim(0, 14)
ax.set_title("(b) f(x) tăng vô hạn từ hai phía của x = 2\n⇒ không tồn tại giới hạn (bằng +∞)", fontsize=10)
style(ax, legend=False)
save(fig, "bai1-gioi-han-khong-ton-tai")

# 25) Bài 9, Ví dụ 3 — bể bơi: độ rộng h(x) đo cách nhau 4 feet, quy tắc hình thang T9 = 320
xs9 = np.arange(0, 37, 4)
h9 = np.array([0, 9, 10, 8, 7, 10, 12, 13, 11, 0])
fig, ax = plt.subplots(figsize=(7, 3.6))
for i in range(9):
    ax.fill([xs9[i], xs9[i], xs9[i+1], xs9[i+1]], [0, h9[i], h9[i+1], 0], color="#74c0fc", alpha=0.45, edgecolor="#1f77b4")
ax.plot(xs9, h9, "o-", color="#1f77b4")
for xv, hv in zip(xs9, h9):
    ax.annotate(str(hv), (xv, hv), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=9)
ax.set_xticks(xs9); ax.set_ylim(0, 16)
ax.set_title("Độ rộng bể bơi h(x) đo cách nhau Δx = 4 feet;\nT₉ = (4/2)[0 + 2·80 + 0] = 320 feet vuông", fontsize=10)
style(ax, xlabel="x (feet)", ylabel="h(x) (feet)", legend=False)
save(fig, "bai9-vd3-be-boi")

# 26) Bài 10 — biểu diễn điểm trong không gian ba chiều: (1, 2, 4) và (2, −1, −3)
fig = plt.figure(figsize=(5.5, 5))
ax = fig.add_subplot(projection="3d")
for (a_, b_, c_), col in (((1, 2, 4), "#d6336c"), ((2, -1, -3), "#1f77b4")):
    ax.plot([0, a_, a_], [b_, b_, 0], [0, 0, 0], ":", color="gray")
    ax.plot([a_, a_], [b_, b_], [0, c_], "--", color=col)
    ax.scatter(a_, b_, c_, color=col, s=30); ax.scatter(a_, b_, 0, color=col, s=12, alpha=0.6)
    ax.text(a_, b_, c_, f"  ({a_}, {b_}, {c_})".replace("-", "−"), color=col)
    ax.text(a_, b_, 0, f"  ({a_}, {b_}, 0)".replace("-", "−"), fontsize=8, color="gray")
for v in ((3, 0, 0), (0, 3, 0), (0, 0, 5)):
    ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color="black", linewidth=1)
ax.plot([0, 0], [0, 0], [0, -4], color="black", linewidth=1)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
ax.set_xlim(0, 3); ax.set_ylim(-2, 3); ax.set_zlim(-4, 5)
ax.set_title("Điểm (x, y, z): đi x theo trục x, y theo trục y, rồi lên/xuống z", fontsize=9)
save(fig, "bai10-diem-khong-gian")

print("Xong.")
