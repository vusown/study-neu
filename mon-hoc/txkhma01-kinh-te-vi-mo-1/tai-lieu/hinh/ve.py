"""Vẽ lại các hình trong bài giảng Kinh tế vĩ mô 1 cho de-cuong.md.

Chạy: python3 tai-lieu/hinh/ve.py (từ thư mục môn). Hình lưu cùng thư mục.
Mỗi hàm ghi số hình gốc trong bài giảng. Đồ thị lý thuyết vẽ dạng sơ đồ (đường thẳng),
số liệu chỉ ghi khi bài giảng có ghi số; đồ thị số liệu chỉ vẽ khi bài giảng in rõ từng số.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).parent
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.titlepad": 20})
XANH, DO, CAM, XAM = "#1f4e79", "#c0392b", "#e67e22", "#7f8c8d"


def luu(fig, ten):
    fig.savefig(OUT / f"{ten}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def truc(ax, xlab, ylab, xmax=10, ymax=10):
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.text(xmax, -0.25, xlab, ha="right", va="top")
    ax.text(0, ymax * 1.03, ylab, ha="center", va="bottom")


def duong(ax, a, b, x0, x1, nhan, mau=XANH, ls="-", vi_tri=None, lw=2):
    """Vẽ y = a + b x trên [x0, x1], nhãn ở đầu mút (hoặc vi_tri)."""
    ax.plot([x0, x1], [a + b * x0, a + b * x1], color=mau, ls=ls, lw=lw)
    x = x1 if vi_tri is None else vi_tri
    ax.text(x + 0.1, a + b * x, nhan, color=mau, va="center", fontsize=10)


def giao(l1, l2):
    (a1, b1), (a2, b2) = l1, l2
    x = (a2 - a1) / (b1 - b2)
    return x, a1 + b1 * x


def diem(ax, x, y, ten="", xl=None, yl=None, dx=0.15, dy=0.15, chieu=True):
    ax.plot(x, y, "o", color="k", ms=4)
    if ten:
        ax.text(x + dx, y + dy, ten, fontsize=10, weight="bold")
    if chieu:
        ax.plot([x, x], [0, y], ":", color=XAM)
        ax.plot([0, x], [y, y], ":", color=XAM)
    if xl:
        ax.text(x, -0.25, xl, ha="center", va="top")
    if yl:
        ax.text(-0.15, y, yl, ha="right", va="center")


def doc(ax, x, nhan, mau=XANH, ymax=9.5, ls="-"):
    ax.plot([x, x], [0, ymax], color=mau, lw=2, ls=ls)
    ax.text(x, ymax + 0.15, nhan, color=mau, ha="center")


def mui_ten(ax, x0, y0, x1, y1, mau="k"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="->", mutation_scale=14, color=mau, lw=1.5))


# ---------------- Bài 1 ----------------
def h11_dong_chu_chuyen():
    fig, ax = plt.subplots(figsize=(8.5, 6))
    ax.axis("off")
    hop = {
        "hgd": (0.75, 0.5, "HỘ GIA ĐÌNH\n• mua, tiêu dùng hàng hoá\n• bán, sở hữu yếu tố sản xuất"),
        "dn": (0.25, 0.5, "DOANH NGHIỆP\n• sản xuất, bán hàng hoá\n• thuê, mua yếu tố sản xuất"),
        "tthh": (0.5, 0.88, "THỊ TRƯỜNG\nHÀNG HOÁ VÀ DỊCH VỤ"),
        "ttyt": (0.5, 0.12, "THỊ TRƯỜNG\nYẾU TỐ SẢN XUẤT"),
    }
    for k, (x, y, t) in hop.items():
        w, h = (0.3, 0.2) if k in ("hgd", "dn") else (0.28, 0.12)
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01",
                                    fc="#eaf2fb" if k in ("hgd", "dn") else "#fdf2e9", ec="k"))
        ax.text(x, y, t, ha="center", va="center", fontsize=9.5)

    def mt(p, q, nhan, mau, rad, lx, ly):
        ax.add_patch(FancyArrowPatch(p, q, connectionstyle=f"arc3,rad={rad}", arrowstyle="->",
                                     mutation_scale=16, color=mau, lw=2))
        ax.text(lx, ly, nhan, color=mau, ha="center", fontsize=9)

    # vòng ngoài: tiền (đỏ); vòng trong: hàng hoá, yếu tố (xanh)
    mt((0.36, 0.91), (0.12, 0.6), "Doanh thu\n(= GDP)", DO, 0.3, 0.05, 0.84)
    mt((0.88, 0.6), (0.64, 0.91), "Chi tiêu\n(= GDP)", DO, 0.3, 0.95, 0.84)
    mt((0.33, 0.84), (0.25, 0.6), "", XANH, 0.15, 0, 0)
    ax.text(0.33, 0.72, "Hàng hoá,\ndịch vụ bán", color=XANH, fontsize=8.5, ha="center")
    mt((0.75, 0.6), (0.67, 0.84), "", XANH, 0.15, 0, 0)
    ax.text(0.67, 0.72, "Hàng hoá,\ndịch vụ mua", color=XANH, fontsize=8.5, ha="center")
    mt((0.12, 0.4), (0.36, 0.09), "Tiền công, tiền thuê,\nlợi nhuận (= GDP)", DO, 0.3, 0.02, 0.2)
    mt((0.64, 0.09), (0.88, 0.4), "Thu nhập\n(= GDP)", DO, 0.3, 0.95, 0.2)
    mt((0.67, 0.16), (0.75, 0.4), "", XANH, 0.15, 0, 0)
    ax.text(0.67, 0.27, "Lao động, đất,\nvốn", color=XANH, fontsize=8.5, ha="center")
    mt((0.25, 0.4), (0.33, 0.16), "", XANH, 0.15, 0, 0)
    ax.text(0.33, 0.27, "Yếu tố đầu vào\nsản xuất", color=XANH, fontsize=8.5, ha="center")
    ax.text(1.0, -0.02, "Đỏ: luồng tiền.  Xanh: luồng hàng hoá, yếu tố sản xuất", ha="right", va="top", fontsize=8.5)
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(0, 1)
    luu(fig, "h1-1-dong-chu-chuyen")


# ---------------- Bài 3 ----------------
def thi_truong_von(ten, s0, d0, s1=None, d1=None, ghi=()):
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    truc(ax, "Lượng vốn vay", "Lãi suất thực tế")
    duong(ax, *s0, 1, 8.5, "Cung vốn", CAM)
    duong(ax, *d0, 1, 8.5, "Cầu vốn", CAM)
    x0, y0 = giao(s0, d0)
    diem(ax, x0, y0, "E₀", ghi[0], ghi[1])
    if s1:
        duong(ax, *s1, 1.8, 9.3, "Cung vốn mới", DO)
        x1, y1 = giao(s1, d0)
        diem(ax, x1, y1, "E₁", ghi[2], ghi[3])
        mui_ten(ax, 7.0, s0[0] + s0[1] * 7.0, 7.9, s0[0] + s0[1] * 7.0)
    if d1:
        duong(ax, *d1, 1.8, 9.3, "Cầu vốn mới", DO)
        x1, y1 = giao(s0, d1)
        diem(ax, x1, y1, "E₁", ghi[2], ghi[3])
        mui_ten(ax, 2.3, d0[0] + d0[1] * 2.3, 3.2, d0[0] + d0[1] * 2.3)
    luu(fig, ten)


# ---------------- Bài 4 ----------------
def h43_that_nghiep_co_dien():
    fig, ax = plt.subplots(figsize=(6, 4.4))
    truc(ax, "Số lao động", "Tiền lương")
    S, D = (1.0, 0.8), (9.0, -0.8)
    duong(ax, *S, 0.5, 9, "Cung lao động", XANH)
    duong(ax, *D, 0.5, 9.5, "Cầu lao động", XANH)
    xe, ye = giao(S, D)
    diem(ax, xe, ye, "", "L", "W₀")
    wmin = 7.0
    ax.axhline(wmin, color=DO, lw=1.5)
    ax.text(9.9, wmin - 0.45, "Tiền lương\ntối thiểu", color=DO, ha="right", va="top", fontsize=9)
    xd, xs = (wmin - D[0]) / D[1], (wmin - S[0]) / S[1]
    diem(ax, xd, wmin, "", "L_D", None)
    diem(ax, xs, wmin, "", "L_S", None)
    ax.annotate("", xy=(xs, wmin + 0.6), xytext=(xd, wmin + 0.6), arrowprops=dict(arrowstyle="<->"))
    ax.text((xd + xs) / 2, wmin + 0.8, "Dư cung lao động = thất nghiệp", ha="center", fontsize=9)
    luu(fig, "h4-3-that-nghiep-co-dien")


def h42_thoi_gian_that_nghiep_my():
    so = [12, 13.7, 17.7, 18, 18.8, 16.6, 16.7, 15.8, 14.5, 13.4, 12.6, 13.1, 16.6, 19.2, 19.6, 18.4,
          16.8, 16.8, 17.9, 24.4, 33, 39.3, 39.4, 36.5, 33.7, 29.2, 27.5, 25]
    nam = list(range(1990, 2018))
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.bar(nam, so, color="#5b9bd5")
    for n, v in zip(nam, so):
        ax.text(n, v + 0.5, f"{v:g}".replace(".", ","), ha="center", fontsize=7)
    ax.set_ylabel("Số tuần")
    ax.set_xticks(nam[::2], [str(n) for n in nam[::2]], fontsize=8)
    ax.set_title("Khoảng thời gian thất nghiệp bình quân ở Mỹ 1990–2017 (số tuần)", fontsize=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    luu(fig, "h4-2-thoi-gian-that-nghiep-my")


# ---------------- Bài 5 ----------------
def h51_tang_truong_vn():
    nam = list(range(2006, 2018))
    g = [6.98, 7.13, 5.66, 5.40, 6.42, 6.24, 5.25, 5.42, 5.98, 6.68, 6.21, 6.81]
    fig, ax = plt.subplots(figsize=(8, 3.4))
    ax.bar(nam, g, color="#5b9bd5")
    ax.plot(nam, g, "--", color=CAM)
    for n, v in zip(nam, g):
        ax.text(n, v + 0.08, f"{v:.2f}%".replace(".", ","), ha="center", fontsize=8)
    ax.set_ylim(4.5, 7.6)
    ax.set_xticks(nam)
    ax.set_title("Tốc độ tăng trưởng GDP của Việt Nam 2006–2017 (giá so sánh 2010, nguồn GSO)", fontsize=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    luu(fig, "h5-1-tang-truong-gdp-vn")


def h52_53_duong_tong_cau():
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4))
    ax = axs[0]
    truc(ax, "Y", "P")
    AD = (9, -0.9)
    duong(ax, *AD, 1, 9, "AD")
    diem(ax, 3, AD[0] + AD[1] * 3, "A", "Y₀", "P₀")
    diem(ax, 5.5, AD[0] + AD[1] * 5.5, "B", "Y₁", "P₁")
    ax.set_title("Đường tổng cầu dốc xuống (Hình 5.2)", fontsize=10)
    ax = axs[1]
    truc(ax, "Y", "P")
    duong(ax, 8, -0.9, 1, 8.3, "AD₀")
    duong(ax, 10, -0.9, 2, 9.5, "AD₁", DO)
    p0 = 5
    diem(ax, (8 - p0) / 0.9, p0, "", "Y₀", "P₀")
    diem(ax, (10 - p0) / 0.9, p0, "", "Y₁", None)
    mui_ten(ax, (8 - p0) / 0.9 + 0.2, p0 + 0.3, (10 - p0) / 0.9 - 0.2, p0 + 0.3, DO)
    ax.set_title("AD dịch chuyển sang phải (Hình 5.3)", fontsize=10)
    fig.tight_layout()
    luu(fig, "h5-2-5-3-duong-tong-cau")


def h54_56_tong_cung():
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4))
    ax = axs[0]
    truc(ax, "Y", "P")
    doc(ax, 6, "AS_LR")
    duong(ax, 1, 0.9, 1, 9, "AS_SR")
    ax.text(6, -0.25, "Y*", ha="center", va="top")
    ax.set_title("AS dài hạn thẳng đứng tại Y*, AS ngắn hạn dốc lên\n(Hình 5.4, 5.5)", fontsize=10)
    ax = axs[1]
    truc(ax, "Sản lượng, Y", "Mức giá, P")
    AS = (1, 0.9)
    duong(ax, *AS, 1, 8.5, "AS ngắn hạn")
    diem(ax, 6, AS[0] + AS[1] * 6, "", "Y₁", "P₁")
    diem(ax, 3.5, AS[0] + AS[1] * 3.5, "", "Y₂", "P₂")
    mui_ten(ax, 5.8, 0.4, 3.7, 0.4, DO)
    ax.set_title("Giá giảm thì lượng cung ngắn hạn giảm (Hình 5.6)", fontsize=10)
    fig.tight_layout()
    luu(fig, "h5-4-5-6-tong-cung")


def h58_suy_giam_tong_cau():
    fig, ax = plt.subplots(figsize=(6, 4.6))
    truc(ax, "Y", "P")
    ys = 6
    doc(ax, ys, "AS_LR", XAM)
    AS0, AS1 = (1.0, 0.9), (-1.0, 0.9)
    AD0, AD1 = (11.8, -0.9), (9.8, -0.9)
    duong(ax, *AS0, 1, 9.5, "AS₀")
    duong(ax, *AS1, 2, 9.8, "AS₁")
    duong(ax, *AD0, 4, 9.6, "AD₀", DO)
    duong(ax, *AD1, 3.5, 9.4, "AD₁", DO)
    for l1, l2, t, xl, yl in [(AS0, AD0, "A", "Y*", "P₀"), (AS0, AD1, "B", "Y₁", "P₁"), (AS1, AD1, "C", None, "P₂")]:
        x, y = giao(l1, l2)
        diem(ax, x, y, t, xl, yl)
    ax.set_title("Tổng cầu giảm: ngắn hạn A → B (suy thoái),\ndài hạn AS dịch phải, về C tại Y*", fontsize=10)
    luu(fig, "h5-8-suy-giam-tong-cau")


def h59_soc_cung():
    fig, ax = plt.subplots(figsize=(6.2, 4.8))
    truc(ax, "Y", "P")
    ys = 6.5
    doc(ax, ys, "ASLR", XAM)
    AS0, AS1 = (-0.2, 0.9), (1.6, 0.9)
    AD0 = (11.5, -0.9)
    AD1 = (13.3, -0.9)
    AD2 = (9.7, -0.9)
    duong(ax, *AS0, 1, 9.6, "AS₀")
    duong(ax, *AS1, 1, 9.0, "AS₁")
    duong(ax, *AD0, 4.2, 9.4, "AD₀", DO)
    duong(ax, *AD1, 5, 9.8, "AD₁", DO, "--")
    duong(ax, *AD2, 3, 9.0, "AD₂", DO, "--")
    for l1, l2, t, xl, yl in [(AS0, AD0, "A", "Y*", "P₀"), (AS1, AD0, "B", "Y₁", "P₁"),
                              (AS1, AD1, "C", None, "P₂"), (AS1, AD2, "D", "Y₂", None)]:
        x, y = giao(l1, l2)
        diem(ax, x, y, t, xl, yl)
    ax.set_title("Cú sốc cung bất lợi: A → B (lạm phát kèm suy thoái).\n"
                 "Kích cầu AD₀→AD₁: về C (Y*, giá P₂). Cắt cầu AD₀→AD₂: về D (giá P₀, Y₂)", fontsize=9)
    luu(fig, "h5-9-soc-cung-bat-loi")


def h510_so_nhan():
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    truc(ax, "Y", "P", xmax=12)
    p = 4.5
    for a, t, c, ls in [(8, "AD₁", XANH, "-"), (9.5, "AD₂", XAM, "--"), (14, "AD₃", DO, "-")]:
        x0, x1 = (a - 9.5) / 0.9 if a > 9.5 else 0.5, (a - 0.5) / 0.9
        duong(ax, a, -0.9, max(x0, 0.5), min(x1, 11.3), t, c, ls)
    x1, x2, x3 = (8 - p) / 0.9, (9.5 - p) / 0.9, (14 - p) / 0.9
    mui_ten(ax, x1, p, x2, p, XAM)
    mui_ten(ax, x2, p, x3, p, DO)
    ax.text((x1 + x2) / 2, p + 0.35, "16 tỷ USD", ha="center", fontsize=8.5, color=XAM)
    ax.text((x2 + x3) / 2, p + 0.35, "64 tỷ USD", ha="center", fontsize=8.5, color=DO)
    ax.set_title("1. Chính phủ chi thêm 16 tỷ USD: AD₁ → AD₂\n"
            "2. MPC = 0,75 → m = 1/(1 − 0,75) = 4: tổng cầu tăng\n"
            "   4 × 16 = 64 tỷ USD, AD₁ → AD₃", fontsize=9, loc="left")
    luu(fig, "h5-10-hieu-ung-so-nhan")


# ---------------- Bài 6 ----------------
def h64_thi_truong_tien_te():
    fig, ax = plt.subplots(figsize=(5.8, 4.4))
    truc(ax, "Lượng tiền, M", "Lãi suất, i")
    MD = (9, -0.8)
    m0 = 5.5
    doc(ax, m0, "Cung tiền MS₀", XANH)
    duong(ax, *MD, 0.8, 9.5, "Cầu tiền Mᵈ", DO)
    i0 = MD[0] + MD[1] * m0
    diem(ax, m0, i0, "", "M₀", "i₀")
    for i, t in [(i0 + 1.6, "₁"), (i0 - 1.6, "₂")]:
        m = (i - MD[0]) / MD[1]
        diem(ax, m, i, "", "M" + t, "i" + t)
    ax.set_title("i₁: tiền muốn giữ M₁ < M₀ → mua trái phiếu, i giảm.\n"
                 "i₂: tiền muốn giữ M₂ > M₀ → bán trái phiếu, i tăng", fontsize=9)
    luu(fig, "h6-4-can-bang-thi-truong-tien-te")


def h65_co_che_cstt():
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
    ax = axs[0]
    truc(ax, "Lượng tiền", "Lãi suất")
    MD = (9, -0.8)
    for m, t, c in [(4, "MS₂", XAM), (5.5, "MS₀", XANH), (7, "MS₁", DO)]:
        doc(ax, m, t, c)
        diem(ax, m, MD[0] + MD[1] * m, "", None, {"MS₂": "i₂", "MS₀": "i₀", "MS₁": "i₁"}[t])
    duong(ax, *MD, 0.8, 9.5, "MD", XANH)
    ax.set_title("(1) Cung tiền tăng → lãi suất giảm", fontsize=10)
    ax = axs[1]
    truc(ax, "Đầu tư", "Lãi suất")
    I = (9.5, -0.9)
    duong(ax, *I, 1, 9.5, "I(i)")
    for m, s in [(4, "₂"), (5.5, "₀"), (7, "₁")]:
        i = MD[0] + MD[1] * m
        diem(ax, (i - I[0]) / I[1], i, "", "I" + s, "i" + s)
    ax.set_title("(2) Lãi suất giảm → đầu tư tăng", fontsize=10)
    ax = axs[2]
    truc(ax, "Sản lượng", "Mức giá")
    for a, t, c in [(10, "AD(MS₂)", XAM), (11.5, "AD(MS₀)", XANH), (13, "AD(MS₁)", DO)]:
        duong(ax, a, -0.9, 3, 9.8, t, c)
    p = 6.5
    for a, s in [(10, "₂"), (11.5, "₀"), (13, "₁")]:
        diem(ax, (a - p) / 0.9, p, "", "Y" + s, "P₀" if s == "₀" else None)
    ax.set_title("(3) Đầu tư tăng → AD dịch phải, Y tăng", fontsize=10)
    fig.tight_layout()
    luu(fig, "h6-5-co-che-chinh-sach-tien-te")


# ---------------- Bài 7 ----------------
def h71_cau_keo():
    import numpy as np
    fig, ax = plt.subplots(figsize=(5.5, 4.4))
    truc(ax, "Y", "P")
    ys = 6.5
    x = np.linspace(0.5, 7.2, 200)
    y = 2 + 0.25 * x + 0.6 / (ys + 0.9 - x)  # AS nằm ngang khi nhiều nguồn lực nhàn rỗi, dốc đứng gần Y*
    ax.plot(x, y, color=XANH, lw=2)
    ax.text(x[-1], y[-1] + 0.2, "AS₁", color=XANH)
    AS = lambda t: 2 + 0.25 * t + 0.6 / (ys + 0.9 - t)
    for a, t in [(8.5, "AD₁"), (10.5, "AD₂")]:
        duong(ax, a, -0.8, 3, 9.8, t, DO)
    def brentq(f, lo, hi):  # chia đôi, không cần scipy
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
        return (lo + hi) / 2
    for a, t, xl, yl in [(8.5, "A", "Y*", "P₁"), (10.5, "B", "Y₂", "P₂")]:
        xr = brentq(lambda t_: AS(t_) - (a - 0.8 * t_), 0.5, 7.2)
        diem(ax, xr, AS(xr), t, xl, yl)
    ax.set_title("Lạm phát do cầu kéo: AD₁ → AD₂ khi sản lượng\nđã gần mức tự nhiên, giá tăng mạnh", fontsize=9.5)
    luu(fig, "h7-1-lam-phat-cau-keo")


def h72_chi_phi_day():
    fig, ax = plt.subplots(figsize=(5.5, 4.4))
    truc(ax, "Y", "P")
    AS0, AS1, AD0 = (0.5, 0.9), (2.5, 0.9), (11, -0.9)
    duong(ax, *AS0, 1, 9.5, "AS₀")
    duong(ax, *AS1, 0.5, 8.0, "AS₁", DO)
    duong(ax, *AD0, 3, 9.8, "AD₀")
    x0, y0 = giao(AS0, AD0)
    x1, y1 = giao(AS1, AD0)
    diem(ax, x0, y0, "E₀", "Y", "P₀")
    diem(ax, x1, y1, "E₁", "Y₁", "P₁")
    ax.set_title("Lạm phát do chi phí đẩy: AS₀ → AS₁,\ngiá tăng và sản lượng giảm (lạm phát kèm suy thoái)", fontsize=9.5)
    luu(fig, "h7-2-lam-phat-chi-phi-day")


def h73_lam_phat_y():
    fig, ax = plt.subplots(figsize=(5.5, 4.6))
    truc(ax, "Y", "P")
    ys = 5.5
    for k in range(3):
        AS, AD = (-0.5 + 1.6 * k, 0.9), (10.0 + 1.6 * k, -0.9)
        duong(ax, *AS, 1.5, min((9.4 - AS[0]) / AS[1], 9.5), f"AS{'₀₁₂'[k]}")
        duong(ax, *AD, 3.5, 9.6, f"AD{'₀₁₂'[k]}", DO)
        x, y = giao(AS, AD)
        diem(ax, x, y, f"E{'₀₁₂'[k]}", "Y*" if k == 0 else None, f"P{'₀₁₂'[k]}")
    ax.set_title("Lạm phát ỳ: AS và AD cùng dịch lên với tốc độ như nhau,\nsản lượng giữ ở Y*, giá tăng đều", fontsize=9.5)
    luu(fig, "h7-3-lam-phat-y")


def h75_phillips():
    import numpy as np
    fig, ax = plt.subplots(figsize=(5.5, 4))
    u = np.linspace(2.5, 9, 100)
    pi = 6 + (u - 4) * (2 - 6) / 3  # bài giảng vẽ thẳng qua A(7; 2), B(4; 6)
    ax.plot(u, pi, color=XANH, lw=2)
    for x, y, t in [(4, 6, "B"), (7, 2, "A")]:
        ax.plot(x, y, "o", color="k")
        ax.text(x + 0.15, y + 0.2, t, weight="bold")
        ax.plot([x, x], [0, y], ":", color=XAM)
        ax.plot([0, x], [y, y], ":", color=XAM)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 9)
    ax.set_xticks([4, 7])
    ax.set_yticks([2, 6])
    ax.set_xlabel("Tỷ lệ thất nghiệp, U (%)")
    ax.set_ylabel("Tỷ lệ lạm phát, π (%)")
    ax.text(8, 0.6, "Đường Phillips", color=XANH)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    luu(fig, "h7-5-duong-phillips")


def h76_phillips_ad_as():
    fig, axs = plt.subplots(1, 2, figsize=(10, 4))
    ax = axs[0]
    ax.set_xlim(400, 700)
    ax.set_ylim(95, 115)
    AS = lambda y: 105 + (y - 500) * 0.03
    ax.plot([420, 680], [AS(420), AS(680)], color=XANH, lw=2)
    ax.text(680, AS(680), " AS", color=XANH)
    for y, p, t, nhan in [(500, 105, "A", "AD thấp"), (600, 108, "B", "AD cao")]:
        b = -0.04
        a = p - b * y
        ax.plot([420, 680], [a + b * 420, a + b * 680], color=DO, lw=2)
        ax.text(680, a + b * 680, " " + nhan, color=DO)
        ax.plot(y, p, "o", color="k")
        ax.text(y + 5, p + 0.5, t, weight="bold")
        ax.plot([y, y], [95, p], ":", color=XAM)
        ax.plot([400, y], [p, p], ":", color=XAM)
    ax.set_xticks([500, 600], ["500\n(U = 7%)", "600\n(U = 4%)"])
    ax.set_yticks([105, 108])
    ax.set_xlabel("Sản lượng, Y")
    ax.set_ylabel("Mức giá, P")
    ax.set_title("(a) Mô hình AS–AD (năm trước P = 100)", fontsize=10)
    ax = axs[1]
    ax.plot([2.5, 8.5], [9.5, 3.5], color=XANH, lw=2)
    ax.text(8.5, 3.5, " PC", color=XANH)
    for u, pi, t, nhan in [(7, 5, "A", "Y = 500"), (4, 8, "B", "Y = 600")]:
        ax.plot(u, pi, "o", color="k")
        ax.text(u + 0.15, pi + 0.25, t, weight="bold")
        ax.plot([u, u], [0, pi], ":", color=XAM)
        ax.plot([0, u], [pi, pi], ":", color=XAM)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 11)
    ax.set_xticks([4, 7], ["4\n(Y = 600)", "7\n(Y = 500)"])
    ax.set_yticks([5, 8])
    ax.set_xlabel("Tỷ lệ thất nghiệp, U (%)")
    ax.set_ylabel("Tỷ lệ lạm phát, π (%)")
    ax.set_title("(b) Đường Phillips", fontsize=10)
    for a in axs:
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    fig.tight_layout()
    luu(fig, "h7-6-phillips-va-ad-as")


def h77_phillips_dai_han():
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4))
    ax = axs[0]
    truc(ax, "Y", "P")
    doc(ax, 5, "AS_LR")
    for a, t, yl, d in [(9, "AD₁", "P₁", "A"), (11, "AD₂", "P₂", "B")]:
        duong(ax, a, -0.9, 2, 9, t, DO)
        diem(ax, 5, a - 0.9 * 5, d, "Y*" if d == "A" else None, yl)
    ax.set_title("(a) Tổng cầu tăng: chỉ giá tăng", fontsize=10)
    ax = axs[1]
    truc(ax, "U", "π")
    doc(ax, 5, "PC_LR")
    diem(ax, 5, 3, "A", "Uⁿ", None, chieu=False)
    diem(ax, 5, 6.5, "B", None, None, chieu=False)
    mui_ten(ax, 5.4, 3.3, 5.4, 6.2, DO)
    ax.set_title("(b) Lạm phát tăng, thất nghiệp vẫn ở Uⁿ", fontsize=10)
    fig.tight_layout()
    luu(fig, "h7-7-phillips-dai-han")


# ---------------- Bài 8 ----------------
def h81_ty_gia_can_bang():
    fig, ax = plt.subplots(figsize=(5.8, 4.4))
    truc(ax, "Lượng ngoại tệ", "Tỷ giá ngoại tệ")
    S, D = (1, 0.9), (9.5, -0.9)
    duong(ax, *S, 1, 9, "Cung ngoại tệ", XANH)
    duong(ax, *D, 1, 9.5, "Cầu ngoại tệ", DO)
    x0, y0 = giao(S, D)
    diem(ax, x0, y0, "", "Q₀", "E₀")
    for e, t, ten in [(y0 + 2, "E₂", "Dư cung ngoại tệ"), (y0 - 2, "E₁", "Dư cầu ngoại tệ")]:
        xs, xd = (e - S[0]) / S[1], (e - D[0]) / D[1]
        ax.plot([0, max(xs, xd)], [e, e], ":", color=XAM)
        ax.text(-0.15, e, t, ha="right", va="center")
        ax.annotate("", xy=(xs, e), xytext=(xd, e), arrowprops=dict(arrowstyle="<->"))
        ax.text((xs + xd) / 2, e + 0.2, ten, ha="center", fontsize=8.5)
    luu(fig, "h8-1-ty-gia-can-bang")


def h82_bien_dong_ty_gia():
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4))
    S, D = (1, 0.9), (9.5, -0.9)
    ax = axs[0]
    truc(ax, "Lượng USD", "E (VND/USD)")
    duong(ax, *S, 1, 8.5, "S⁰")
    duong(ax, 3, 0.9, 0.5, 7.5, "S¹", DO)
    duong(ax, *D, 1, 9.5, "D⁰")
    x0, y0 = giao(S, D)
    x1, y1 = giao((3, 0.9), D)
    diem(ax, x0, y0, "", None, "E₀")
    diem(ax, x1, y1, "", None, "E₁")
    ax.set_title("a) Cung USD giảm: tỷ giá tăng (VND mất giá)", fontsize=9.5)
    ax = axs[1]
    truc(ax, "Lượng USD", "E (VND/USD)")
    duong(ax, *S, 1, 9, "S⁰")
    duong(ax, *D, 1, 9.5, "D⁰")
    duong(ax, 7.5, -0.9, 0.5, 7.5, "D¹", DO)
    x2, y2 = giao(S, (7.5, -0.9))
    diem(ax, x0, y0, "", None, "E₀")
    diem(ax, x2, y2, "", None, "E₂")
    ax.set_title("b) Cầu USD giảm: tỷ giá giảm (VND lên giá)", fontsize=9.5)
    fig.tight_layout()
    luu(fig, "h8-2-bien-dong-ty-gia")


def h83_ty_gia_co_dinh():
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
    S, D = (1, 0.9), (9.5, -0.9)
    x0, y0 = giao(S, D)
    ax = axs[0]
    truc(ax, "Lượng ngoại tệ", "Tỷ giá")
    duong(ax, *S, 1, 9, "S")
    duong(ax, *D, 1, 9.5, "D")
    duong(ax, 11.5, -0.9, 3, 9.8, "D'", DO, "--")
    ef = y0 + 1.6
    xa, xb = (ef - D[0]) / D[1], (ef - S[0]) / S[1]
    ax.axhline(ef, color=CAM, lw=1.5)
    ax.text(9.8, ef, "E_f", color=CAM, va="center")
    for x, t in [(xa, "A"), (xb, "B")]:
        ax.plot(x, ef, "o", color="k")
        ax.text(x - 0.1, ef + 0.25, t, weight="bold")
    diem(ax, x0, y0, "", None, "E₁")
    ax.set_title("a) Dư cung ngoại tệ (AB) tại E_f:\nNHTW mua ngoại tệ, cầu dịch phải (D → D')\n"
                 "dự trữ ngoại tệ tăng, nội tệ bị định giá thấp", fontsize=9)
    ax = axs[1]
    truc(ax, "Lượng ngoại tệ", "Tỷ giá")
    duong(ax, *S, 1, 9, "S")
    duong(ax, -1, 0.9, 2, 9.5, "S'", DO, "--")
    duong(ax, *D, 1, 9.5, "D")
    ef = y0 - 1.6
    xc, xd = (ef - S[0]) / S[1], (ef - D[0]) / D[1]
    ax.axhline(ef, color=CAM, lw=1.5)
    ax.text(9.8, ef, "E_f", color=CAM, va="center")
    for x, t in [(xc, "C"), (xd, "D")]:
        ax.plot(x, ef, "o", color="k")
        ax.text(x - 0.1, ef - 0.6, t, weight="bold")
    diem(ax, x0, y0, "", None, "E₀")
    ax.set_title("b) Dư cầu ngoại tệ (CD) tại E_f:\nNHTW bán ngoại tệ, cung dịch phải (S → S')\n"
                 "dự trữ ngoại tệ giảm, nội tệ bị định giá cao", fontsize=9)
    fig.tight_layout()
    luu(fig, "h8-3-ty-gia-co-dinh")


def h84_duong_cong_j():
    import numpy as np
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    t = np.linspace(0, 10, 300)
    y = -1.6 * t * np.exp(-0.6 * t) + 1.6 * (1 - np.exp(-0.35 * t)) * 0.9
    ax.plot(t + 1, y, color="green", lw=2)
    ax.axhline(0, color="k", lw=1)
    ax.axvline(0.5, color="k", lw=1)
    ax.annotate("Thời điểm giảm\ngiá nội tệ", xy=(1, 0), xytext=(1.3, 0.9), arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.text(0.3, 0.6, "Thặng dư", rotation=90, fontsize=9, ha="right")
    ax.text(0.3, -0.9, "Thâm hụt", rotation=90, fontsize=9, ha="right")
    ax.text(10.5, -0.15, "Thời gian", ha="right", va="top")
    ax.set_title("Hiệu ứng đường cong J: cán cân thương mại xấu đi trước, cải thiện sau", fontsize=10)
    ax.axis("off")
    luu(fig, "h8-4-duong-cong-j")


if __name__ == "__main__":
    h11_dong_chu_chuyen()
    thi_truong_von("h3-1-can-bang-thi-truong-von", (1, 0.8), (8.5, -0.8), ghi=("1200", "5%"))
    thi_truong_von("h3-2-giam-thue-tien-lai-tiet-kiem", (1, 0.8), (8.5, -0.8), s1=(-1.0, 0.8),
                   ghi=("1200", "5%", "1600", "4%"))
    thi_truong_von("h3-4-cat-giam-tham-hut-ngan-sach", (1, 0.8), (8.5, -0.8), s1=(-1.0, 0.8),
                   ghi=("1200", "5%", "1600", "4%"))
    thi_truong_von("h3-5-giam-thue-dau-tu", (1, 0.8), (8.5, -0.8), d1=(10.5, -0.8),
                   ghi=("1200", "5%", "1600", "6%"))
    h42_thoi_gian_that_nghiep_my()
    h43_that_nghiep_co_dien()
    h51_tang_truong_vn()
    h52_53_duong_tong_cau()
    h54_56_tong_cung()
    h58_suy_giam_tong_cau()
    h59_soc_cung()
    h510_so_nhan()
    h64_thi_truong_tien_te()
    h65_co_che_cstt()
    h71_cau_keo()
    h72_chi_phi_day()
    h73_lam_phat_y()
    h75_phillips()
    h76_phillips_ad_as()
    h77_phillips_dai_han()
    h81_ty_gia_can_bang()
    h82_bien_dong_ty_gia()
    h83_ty_gia_co_dinh()
    h84_duong_cong_j()
