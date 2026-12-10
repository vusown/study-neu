"""Vẽ lại các hình minh hoạ cho de-cuong.md môn Kỹ năng quản trị.

Chạy: python3 tai-lieu/hinh/ve.py (từ thư mục môn). Hình lưu cùng thư mục với script.
Nguồn: slide Bài 1 tr.25, Bài 2 tr.26, Bài 3 tr.49–50 và 56, Bài 4 tr.8.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

OUT = Path(__file__).parent
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})


def luu(fig, ten):
    fig.savefig(OUT / f"{ten}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 1. Katz: kỹ năng theo cấp (Bài 1, slide 25). Slide không ghi số, tỷ lệ chỉ để đúng dáng hình.
def katz():
    fig, ax = plt.subplots(figsize=(8, 4.6))
    # ranh giới tư duy|nhân sự và nhân sự|chuyên môn: ở đỉnh (y=3) và đáy (y=0)
    a_top, a_bot = 45, 27
    b_top, b_bot = 83, 65
    ax.add_patch(Polygon([(0, 0), (a_bot, 0), (a_top, 3), (0, 3)], color="#7aa6d6"))
    ax.add_patch(Polygon([(a_bot, 0), (b_bot, 0), (b_top, 3), (a_top, 3)], color="#f2c46d"))
    ax.add_patch(Polygon([(b_bot, 0), (100, 0), (100, 3), (b_top, 3)], color="#8cc98c"))
    for y in (1, 2):
        ax.axhline(y, color="white", lw=2)
    ax.text(17, 1.5, "Kỹ năng\nTƯ DUY", ha="center", va="center", fontsize=12, weight="bold")
    ax.text(55, 1.5, "Kỹ năng\nNHÂN SỰ", ha="center", va="center", fontsize=12, weight="bold")
    ax.text(90, 1.5, "Kỹ năng\nCHUYÊN\nMÔN", ha="center", va="center", fontsize=12, weight="bold")
    ax.set_yticks([2.5, 1.5, 0.5], ["Cấp cao", "Cấp trung", "Cấp cơ sở"])
    ax.set_xticks([])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 3)
    ax.set_title("Mối quan hệ giữa cấp quản trị và kỹ năng (Katz)\n"
                 "Càng lên cao: tư duy rộng ra, chuyên môn hẹp lại; nhân sự giữ nguyên bề rộng",
                 fontsize=11)
    for s in ax.spines.values():
        s.set_visible(False)
    luu(fig, "katz-ky-nang-theo-cap")


# 2. Ma trận Eisenhower (Bài 2, slide 26)
def eisenhower():
    fig, ax = plt.subplots(figsize=(8.5, 6))
    o = [
        (0, 1, "#f4a6a6", "Ô I — LÀM NGAY",
         "• Khủng hoảng\n• Dự án, việc đến hạn\n• Khách hàng phàn nàn"),
        (1, 1, "#9fd3a0", "Ô II — LÊN KẾ HOẠCH, ƯU TIÊN",
         "• Kế hoạch dài hạn\n• Xây dựng quan hệ\n• Tìm kiếm cơ hội\n• Phát triển cá nhân"),
        (0, 0, "#f7d58b", "Ô III — TRÌ HOÃN, CẮT BỚT, GOM",
         "• Việc đột xuất\n• Thư từ, email\n• Họp hành\n• Chuông điện thoại"),
        (1, 0, "#cfcfcf", "Ô IV — LOẠI BỎ",
         "• Nhận xét, bình luận\n• Tán gẫu\n• \"Giải trí\" trong giờ làm"),
    ]
    for x, y, c, t, nd in o:
        ax.add_patch(FancyBboxPatch((x + 0.03, y + 0.03), 0.94, 0.94,
                                    boxstyle="round,pad=0.0,rounding_size=0.04", color=c))
        ax.text(x + 0.5, y + 0.85, t, ha="center", va="center", weight="bold", fontsize=11)
        ax.text(x + 0.1, y + 0.68, nd, ha="left", va="top", fontsize=11, linespacing=1.6)
    ax.text(0.5, 2.07, "KHẨN CẤP", ha="center", weight="bold")
    ax.text(1.5, 2.07, "KHÔNG KHẨN CẤP", ha="center", weight="bold")
    ax.text(-0.07, 1.5, "QUAN TRỌNG", rotation=90, va="center", ha="center", weight="bold")
    ax.text(-0.07, 0.5, "KHÔNG QUAN TRỌNG", rotation=90, va="center", ha="center", weight="bold")
    ax.set_xlim(-0.15, 2.02)
    ax.set_ylim(-0.02, 2.15)
    ax.axis("off")
    luu(fig, "ma-tran-eisenhower")


# 3. Vùng chồng lấn (Bài 3, slide 49–50), số liệu câu xe máy trong đề thi mẫu
def vung_chong_lan():
    fig, axs = plt.subplots(2, 1, figsize=(9, 4.8))
    ca = [
        ("Có vùng chồng lấn: người bán tối thiểu 1.800, người mua tối đa 2.000 → thương lượng được",
         1700, 1800, 2000, 2100, True),
        ("Không có vùng chồng lấn (đề thi): người mua tối đa 1.800 < người bán tối thiểu 2.000",
         1700, 2000, 1800, 2100, False),
    ]
    for ax, (tieu_de, mua_lt, ban_min, mua_max, ban_lt, co) in zip(axs, ca):
        ax.axhline(0, color="black", lw=1.2)
        ax.annotate("", xy=(2160, 0), xytext=(2150, 0), arrowprops=dict(arrowstyle="->"))
        lo, hi = sorted((ban_min, mua_max))
        ax.axvspan(lo, hi, ymin=0.35, ymax=0.65, color="#9fd3a0" if co else "#f4a6a6")
        ax.text((lo + hi) / 2, 0, "VÙNG CHỒNG LẤN" if co else "KHOẢNG HỞ 200 USD",
                ha="center", va="center", fontsize=9, weight="bold",
                bbox=dict(fc="white", ec="none", pad=1))
        diem = [(mua_lt, "Mua: lý tưởng", 1), (mua_max, "Mua: tối đa", 1),
                (ban_min, "Bán: tối thiểu", -1), (ban_lt, "Bán: lý tưởng", -1)]
        for x, nhan, h in diem:
            ax.plot(x, 0, "o", color="#1f4e79" if h > 0 else "#a33")
            so = "" if "lý tưởng" in nhan else "\n" + f"{x:,}".replace(",", ".")
            ax.text(x, 0.55 * h, nhan + so, ha="center",
                    va="bottom" if h > 0 else "top", fontsize=9)
        ax.set_title(tieu_de, fontsize=10)
        ax.set_xlim(1650, 2170)
        ax.set_ylim(-1.3, 1.3)
        ax.axis("off")
    fig.tight_layout()
    luu(fig, "vung-chong-lan")


# 4. Bốn kết quả đàm phán (Bài 3, slide 56)
def ket_qua():
    fig, ax = plt.subplots(figsize=(5.5, 5))
    o = [(0, 1, "#9fd3a0", "THẮNG – THUA\n(tôi thắng, đối tác thua)"),
         (1, 1, "#5cb85c", "THẮNG – THẮNG\n(lý tưởng)"),
         (0, 0, "#f4a6a6", "THUA – THUA"),
         (1, 0, "#f7d58b", "THUA – THẮNG\n(tôi thua, đối tác thắng)")]
    for x, y, c, t in o:
        ax.add_patch(FancyBboxPatch((x + 0.03, y + 0.03), 0.94, 0.94,
                                    boxstyle="round,pad=0,rounding_size=0.04", color=c))
        ax.text(x + 0.5, y + 0.5, t, ha="center", va="center", weight="bold", fontsize=10)
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([0, 2], ["0%", "100%"])
    ax.set_yticks([0, 2], ["0%", "100%"])
    ax.set_xlabel("Sự hài lòng của đối tác")
    ax.set_ylabel("Sự hài lòng của tôi")
    luu(fig, "ket-qua-dam-phan")


# 5. Cây quyết định (Bài 4, slide 8). Chỉ vẽ lại cây, slide không cho lời giải.
def cay():
    fig, ax = plt.subplots(figsize=(10, 6.5))
    ax.axis("off")

    def nut(x, y, ten, vuong):
        if vuong:
            ax.add_patch(plt.Rectangle((x - 0.18, y - 0.18), 0.36, 0.36, fc="#f7d58b", ec="k"))
        else:
            ax.add_patch(plt.Circle((x, y), 0.2, fc="#9fc5e8", ec="k"))
        ax.text(x, y, ten, ha="center", va="center", weight="bold", fontsize=9)

    def canh(x1, y1, x2, y2, nhan):
        ax.plot([x1, x2], [y1, y2], color="k", lw=1)
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, nhan, ha="center", fontsize=8.5,
                bbox=dict(fc="white", ec="none", pad=0.5))

    nut(0, 4, "1", True)
    nut(2.2, 6, "A", False)
    nut(2.2, 2, "B", False)
    canh(0.18, 4.1, 2.0, 6, "XD nhà máy lớn")
    canh(0.18, 3.9, 2.0, 2, "XD nhà máy nhỏ")
    nhanh = [  # (nút cha, toạ độ cha, tên con, toạ độ con, nhãn, vuông?, lá)
        ((2.2, 6), "C", (4.6, 7.2), "Có triển vọng (0,8)", False, [("0,5", "10 tỷ"), ("0,5", "5 tỷ")]),
        ((2.2, 6), "D", (4.6, 4.9), "Không triển vọng (0,2)", False, [("0,1", "10 tỷ"), ("0,9", "6 tỷ")]),
        ((2.2, 2), "2", (4.6, 2.6), "Có triển vọng (0,8)", True, None),
        ((2.2, 2), "G", (4.6, 0.2), "Không triển vọng (0,2)", False, [("0,1", "1 tỷ"), ("0,9", "0,5 tỷ")]),
    ]
    for (px, py), ten, (cx, cy), nhan, vuong, la in nhanh:
        canh(px + 0.2, py, cx - 0.2, cy, nhan)
        nut(cx, cy, ten, vuong)
        if la:
            for k, (p, v) in enumerate(la):
                ly = cy + 0.45 - 0.9 * k
                canh(cx + 0.2, cy, 7.2, ly, p)
                ax.text(7.3, ly, v, va="center", fontsize=9)
    nut(7.0, 3.4, "E", False)
    nut(7.0, 1.8, "F", False)
    canh(4.78, 2.6, 6.8, 3.4, "Mở rộng")
    canh(4.78, 2.6, 6.8, 1.8, "Không mở rộng")
    for cx, cy, la in [(7.0, 3.4, [("0,5", "3 tỷ"), ("0,5", "7 tỷ")]), (7.0, 1.8, [("0,5", "2 tỷ"), ("0,5", "2 tỷ")])]:
        for k, (p, v) in enumerate(la):
            ly = cy + 0.3 - 0.6 * k
            canh(cx + 0.2, cy, 9.0, ly, p)
            ax.text(9.1, ly, v, va="center", fontsize=9)
    ax.text(0, 7.6, "□ nút quyết định   ○ nút biến cố (xác suất)   số cuối nhánh: kết quả", fontsize=9)
    ax.set_xlim(-0.4, 10)
    ax.set_ylim(-0.6, 7.9)
    luu(fig, "cay-quyet-dinh")


if __name__ == "__main__":
    katz()
    eisenhower()
    vung_chong_lan()
    ket_qua()
    cay()
