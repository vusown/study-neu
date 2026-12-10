#!/usr/bin/env python3
"""Vẽ lại các sơ đồ trong bài giảng Nguyên lý kế toán (TXKTKE01) cho de-cuong.md.
Chạy: python3 ve.py  (ghi PNG vào thư mục chứa script)
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})
XANH = "#1f4e79"
DO = "#b03a2e"
XAM = "#555555"


def canvas(w, h, xmax, ymax):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, f"{name}.png"), dpi=150)
    plt.close(fig)
    print("saved", name)


def tk_chu_t(ax, x, y, ten, w=2.6, h=1.0, trai=None, phai=None, fs=10, mau="black"):
    """Tài khoản chữ T: tên ở trên, gạch ngang, gạch dọc giữa. trai/phai: list dòng chữ."""
    ax.text(x, y + 0.12, ten, ha="center", va="bottom", fontsize=fs + 1, fontweight="bold", color=mau)
    ax.plot([x - w / 2, x + w / 2], [y, y], color=mau, lw=1.6)
    ax.plot([x, x], [y, y - h], color=mau, lw=1.6)
    for side, lines in ((-1, trai or []), (1, phai or [])):
        for i, s in enumerate(lines):
            ax.text(x + side * 0.1, y - 0.22 - i * 0.27, s, ha="right" if side < 0 else "left",
                    va="center", fontsize=fs)


def mui_ten(ax, x1, y1, x2, y2, nhan="", mau=XANH, fs=9.5, dy=0.13):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=mau, lw=1.4))
    if nhan:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + dy, nhan, ha="center", va="bottom", fontsize=fs, color=mau)


def hop(ax, x, y, w, h, text, fs=10, mau=XANH, bold_dau=True):
    ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fill=False, ec=mau, lw=1.5))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.45)


# 1) Bài 1 — sơ đồ khái quát phân loại Tài sản và Nguồn vốn (mục 1.2.3.3)
def phan_loai_ts_nv():
    fig, ax = canvas(12, 6.2, 12, 6.2)
    hop(ax, 6, 3.1, 2.0, 0.8, "TÀI SẢN = NGUỒN VỐN\n(TS = NV)", fs=10.5)
    # Tài sản
    hop(ax, 3.4, 4.6, 2.3, 0.6, "Tài sản ngắn hạn", fs=10.5)
    hop(ax, 3.4, 1.6, 2.3, 0.6, "Tài sản dài hạn", fs=10.5)
    mui_ten(ax, 5.0, 3.3, 4.55, 4.35)
    mui_ten(ax, 5.0, 2.9, 4.55, 1.85)
    tsnh = ["Tiền", "Đầu tư tài chính ngắn hạn", "Các khoản phải thu ngắn hạn", "Hàng tồn kho", "Tài sản ngắn hạn khác"]
    tsdh = ["Các khoản phải thu dài hạn", "Tài sản cố định", "Đầu tư tài chính dài hạn", "Bất động sản đầu tư", "Tài sản dài hạn khác"]
    for items, yc in ((tsnh, 4.6), (tsdh, 1.6)):
        for i, s in enumerate(items):
            yy = yc + 1.0 - i * 0.5
            ax.plot([2.25, 1.95], [yc, yy], color=XAM, lw=0.9)
            ax.text(1.9, yy, s, ha="right", va="center", fontsize=10)
    # Nguồn vốn
    hop(ax, 8.6, 4.6, 2.3, 0.6, "Nợ phải trả", fs=10.5)
    hop(ax, 8.6, 1.6, 2.3, 0.6, "Vốn chủ sở hữu", fs=10.5)
    mui_ten(ax, 7.0, 3.3, 7.45, 4.35)
    mui_ten(ax, 7.0, 2.9, 7.45, 1.85)
    npt = ["Nợ ngắn hạn", "Nợ dài hạn"]
    vcsh = ["Vốn góp", "Lợi nhuận chưa phân phối", "Nguồn vốn CSH khác"]
    for items, yc in ((npt, 4.6), (vcsh, 1.6)):
        n = len(items)
        for i, s in enumerate(items):
            yy = yc + (n - 1) * 0.25 - i * 0.5
            ax.plot([9.75, 10.05], [yc, yy], color=XAM, lw=0.9)
            ax.text(10.1, yy, s, ha="left", va="center", fontsize=10)
    ax.text(3.0, 6.0, "PHÍA TÀI SẢN (nguồn lực có gì)", ha="center", fontsize=10.5, color=XANH, fontweight="bold")
    ax.text(9.0, 6.0, "PHÍA NGUỒN VỐN (tài sản từ đâu mà có)", ha="center", fontsize=10.5, color=XANH, fontweight="bold")
    save(fig, "h1-phan-loai-tai-san-nguon-von")


# 2) Bài 2 — quy luật ghi Nợ/Có và số dư thông thường của 6 loại tài khoản (Hình 2.7–2.13)
def quy_luat_no_co():
    fig, ax = canvas(12, 6.4, 12, 6.4)
    loai = [
        ("TK Tài sản", ["Tăng (+)", "", "Số dư Nợ"], ["Giảm (−)"]),
        ("TK Nợ phải trả", ["Giảm (−)"], ["Tăng (+)", "", "Số dư Có"]),
        ("TK Vốn chủ sở hữu", ["Giảm (−)"], ["Tăng (+)", "", "Số dư Có"]),
        ("TK Rút vốn", ["Tăng (+)", "", "Số dư Nợ"], ["Giảm (−)"]),
        ("TK Doanh thu", ["Giảm (−)", "Kết chuyển", "cuối kỳ"], ["Tăng (+)", "", "Không có số dư"]),
        ("TK Chi phí", ["Tăng (+)", "", "Không có số dư"], ["Giảm (−)", "Kết chuyển", "cuối kỳ"]),
    ]
    pos = [(2, 5.3), (6, 5.3), (10, 5.3), (2, 2.4), (6, 2.4), (10, 2.4)]
    for (ten, tr, ph), (x, y) in zip(loai, pos):
        ax.text(x - 0.75, y + 0.55, "Nợ", ha="center", fontsize=9.5, color=XAM)
        ax.text(x + 0.75, y + 0.55, "Có", ha="center", fontsize=9.5, color=XAM)
        tk_chu_t(ax, x, y, ten, w=3.2, h=1.3, trai=tr, phai=ph, fs=10.5)
    ax.text(6, 0.45, "Nhóm ghi tăng bên Nợ: Tài sản, Rút vốn, Chi phí  ·  Nhóm ghi tăng bên Có: Nợ phải trả, Vốn chủ sở hữu, Doanh thu",
            ha="center", fontsize=10, color=DO)
    save(fig, "h2-quy-luat-ghi-no-co")


# 3) Bài 2 — TK Tiền mặt của công ty ĐTN tháng 9/2012 (Hình 2.5)
def tk_tien_dtn():
    fig, ax = canvas(8, 4.4, 8, 4.4)
    ax.text(2.3, 3.75, "Nợ (tăng)", ha="center", fontsize=10, color=XAM)
    ax.text(5.7, 3.75, "Có (giảm)", ha="center", fontsize=10, color=XAM)
    tk_chu_t(ax, 4, 3.4, "TK Tiền mặt — Công ty ĐTN (ngđ)", w=6.4, h=2.6, fs=10.5,
             trai=["(1) Chủ sở hữu góp vốn   15.000", "(4) Thu tiền dịch vụ   1.200",
                   "(6) Thu tiền dịch vụ   1.500", "(9) Khách trả nợ   600"],
             phai=["(2) Mua thiết bị   7.000", "(7) Thuê, lương, điện nước   1.700",
                   "(8) Trả nợ quảng cáo   250", "(10) Chủ sở hữu rút vốn   1.300"])
    ax.plot([0.9, 7.1], [1.95, 1.95], color="black", lw=0.8)
    ax.text(3.9, 1.75, "Cộng PS Nợ   18.300", ha="right", va="center", fontsize=10)
    ax.text(4.1, 1.75, "Cộng PS Có   10.250", ha="left", va="center", fontsize=10)
    ax.text(3.9, 1.3, "Dư Nợ cuối kỳ   8.050", ha="right", va="center", fontsize=10.5, color=DO, fontweight="bold")
    ax.text(4, 0.5, "Số dư = 0 + 18.300 − 10.250 = 8.050 (dư bên Nợ vì TK tài sản)", ha="center", fontsize=10, color=XANH)
    save(fig, "h2-tk-tien-dtn")


# 4) Bài 2 — mối quan hệ giữa 4 báo cáo tài chính của ĐTN (Hình 2.22)
def quan_he_bctc():
    fig, ax = canvas(12, 5.2, 12, 5.2)
    hop(ax, 2.0, 3.7, 3.4, 1.9, "BÁO CÁO KẾT QUẢ KINH DOANH\n1/9–30/9/2012\nDoanh thu 4.700\n− Chi phí 1.950\n= Lợi nhuận ròng 2.750", fs=9.5)
    hop(ax, 6.0, 3.7, 3.2, 1.9, "BÁO CÁO VỐN CHỦ SỞ HỮU\nVCSH 1/9: 0\n+ Đầu tư 15.000 + LN 2.750\n− Rút vốn 1.300\n= VCSH 30/9: 16.450", fs=9.5)
    hop(ax, 10.0, 3.7, 3.6, 1.9, "BẢNG CÂN ĐỐI KẾ TOÁN 30/9/2012\nTiền mặt 8.050 + Phải thu 1.400\n+ Hàng dự trữ 1.600 + Thiết bị 7.000\n= Tổng TS 18.050\n= NPT 1.600 + VCSH 16.450", fs=9.5)
    hop(ax, 10.0, 1.0, 3.6, 1.3, "BÁO CÁO LƯU CHUYỂN TIỀN TỆ\nHĐKD 1.350 − HĐĐT 7.000 + HĐTC 13.700\n= Tiền cuối kỳ 8.050", fs=9.5)
    ax.annotate("", xy=(4.4, 3.7), xytext=(3.7, 3.7), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.6))
    ax.text(4.05, 4.75, "(1) LN ròng 2.750", ha="center", fontsize=9.5, color=DO)
    ax.annotate("", xy=(8.2, 3.7), xytext=(7.6, 3.7), arrowprops=dict(arrowstyle="-|>", color=DO, lw=1.6))
    ax.text(7.9, 4.75, "(2) VCSH cuối kỳ 16.450", ha="center", fontsize=9.5, color=DO)
    ax.annotate("", xy=(10.0, 1.65), xytext=(10.0, 2.75), arrowprops=dict(arrowstyle="<|-|>", color=DO, lw=1.6))
    ax.text(10.1, 2.2, "(3) Tiền 8.050 khớp nhau", ha="left", fontsize=9.5, color=DO)
    ax.text(3.8, 1.0, "Đơn vị: 1.000đ. Thứ tự lập: KQKD → VCSH → CĐKT;\nBCLCTT đối chiếu với số dư Tiền trên CĐKT.",
            ha="center", fontsize=10, color=XANH)
    save(fig, "h2-quan-he-cac-bctc")


# 5) Bài 3 — sơ đồ kế toán xác định kết quả kinh doanh (Hình 3.2 + 3.3); dùng chung cho bài tập đề thi mẫu
def so_do_xdkq(name, trai, phai, xdkq_no, xdkq_co, ghi_chu, h=9.4):
    """Sơ đồ kết chuyển: cột trái các TK chi phí (+ LN chưa PP khi lãi), giữa TK XĐKQ, phải các TK doanh thu.
    xdkq_no/xdkq_co: các dòng ghi ở cuối hai bên TK XĐKQ (dưới các mũi tên)."""
    fig, ax = canvas(13, h, 13, h)
    top = h - 0.9
    xL, xC, xR = 1.9, 6.5, 11.1
    n = max(len(trai), len(phai))
    y_cuoi = top - 1.25 - (n - 1) * 1.0
    day = y_cuoi - 0.45 - 0.3 * max(len(xdkq_no), len(xdkq_co))
    ax.text(xC - 0.6, top + 0.45, "Nợ", ha="center", fontsize=9.5, color=XAM)
    ax.text(xC + 0.6, top + 0.45, "Có", ha="center", fontsize=9.5, color=XAM)
    tk_chu_t(ax, xC, top, "TK Xác định kết quả kinh doanh", w=3.4, h=top - day, fs=9.5)
    for side, lines in ((-1, xdkq_no), (1, xdkq_co)):
        for i, t in enumerate(lines):
            ax.text(xC + side * 0.1, y_cuoi - 0.45 - i * 0.3, t, ha="right" if side < 0 else "left",
                    va="center", fontsize=9.5, color=DO, fontweight="bold")
    for items, xs, chieu in ((trai, xL, 1), (phai, xR, -1)):
        for i, (ten, so, nhan) in enumerate(items):
            y = top - 0.85 - i * 1.0
            if chieu > 0:
                tk_chu_t(ax, xs, y + 0.4, ten, w=2.6, h=0.55, phai=[so] if so else None, fs=9.2)
                mui_ten(ax, xs + 0.1, y - 0.05, xC - 0.05, y - 0.05, nhan, fs=9, dy=0.05)
            else:
                tk_chu_t(ax, xs, y + 0.4, ten, w=2.6, h=0.55, trai=[so] if so else None, fs=9.2)
                mui_ten(ax, xC + 0.05, y - 0.05, xs - 0.1, y - 0.05, nhan, fs=9, dy=0.05)
    ax.text(6.5, 0.3, ghi_chu, ha="center", fontsize=9.5, color=DO)
    save(fig, name)


def so_do_xdkq_tong_quat():
    trai = [("TK Giá vốn hàng bán", "", "(1) K/c giá vốn"),
            ("TK Chi phí tài chính", "", "(2) K/c CP tài chính"),
            ("TK Chi phí bán hàng", "", "(3) K/c CP bán hàng"),
            ("TK Chi phí QLDN", "", "(4) K/c CP QLDN"),
            ("TK Chi phí khác", "", "(5) K/c CP khác"),
            ("TK Chi phí thuế TNDN", "", "(6a) K/c CP thuế TNDN"),
            ("TK Lợi nhuận chưa PP", "", "(10a) K/c lãi")]
    phai = [("TK Doanh thu bán hàng", "", "(7) K/c DT thuần BH, CCDV"),
            ("TK Doanh thu tài chính", "", "(8) K/c DT tài chính"),
            ("TK Thu nhập khác", "", "(9) K/c thu nhập khác"),
            ("TK Chi phí thuế TNDN", "", "(6b) K/c giảm CP thuế"),
            ("TK Lợi nhuận chưa PP", "", "(10b) K/c lỗ")]
    so_do_xdkq("h3-so-do-xac-dinh-kqkd", trai, phai,
               ["Lãi: Σ Có > Σ Nợ → (10a)"], ["Lỗ: Σ Nợ > Σ Có → (10b)"],
               "Mũi tên đi từ TK ghi Có sang TK ghi Nợ. TK Xác định KQKD, TK doanh thu, TK chi phí đều không có số dư cuối kỳ.")


def so_do_xdkq_de_thi_mau():
    trai = [("TK Giá vốn hàng bán", "308.500", "308.500"),
            ("TK Chi phí bán hàng", "56.500", "56.500"),
            ("TK Chi phí QLDN", "116.000", "116.000"),
            ("TK Chi phí tài chính", "32.080", "32.080"),
            ("TK Lợi nhuận chưa PP", "68.820", "68.820 (lãi)")]
    phai = [("TK Doanh thu bán hàng", "568.900", "568.900"),
            ("TK Doanh thu tài chính", "13.000", "13.000")]
    so_do_xdkq("h3-ket-chuyen-de-thi-mau", trai, phai,
               ["Σ PS Nợ 581.900"], ["Σ PS Có 581.900"],
               "Đề thi mẫu Phần III (ĐVT 1.000đ): Lãi = 581.900 − 513.080 = 68.820 → Nợ XĐKQ / Có LN chưa phân phối.",
               h=7.4)


if __name__ == "__main__":
    phan_loai_ts_nv()
    quy_luat_no_co()
    tk_tien_dtn()
    quan_he_bctc()
    so_do_xdkq_tong_quat()
    so_do_xdkq_de_thi_mau()
