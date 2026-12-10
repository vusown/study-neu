"""Hình minh hoạ cho de-cuong.md môn Kinh tế chính trị Mác-Lênin.

Chạy: python3 tai-lieu/hinh/ve.py (từ thư mục môn).
Số liệu lấy từ ví dụ trong bài giảng Bài 3, mục 3.1.3 (hai phương pháp sản xuất GTTD).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).parent
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})


def ngay_lao_dong():
    # (nhãn, thời gian tất yếu t, thời gian thặng dư t')
    ca = [
        ("Ban đầu\n(ngày 8 giờ)", 4, 4),
        ("GTTD tuyệt đối\n(kéo dài ngày lên 10 giờ)", 4, 6),
        ("GTTD tương đối\n(ngày vẫn 8 giờ)", 2, 6),
        ("GTTD tương đối\n(ngày rút còn 6 giờ)", 1, 5),
    ]
    fig, ax = plt.subplots(figsize=(9, 4.2))
    for i, (nhan, t, tp) in enumerate(ca):
        y = len(ca) - 1 - i
        ax.barh(y, t, color="#9fc5e8", edgecolor="k")
        ax.barh(y, tp, left=t, color="#f4a6a6", edgecolor="k")
        ax.text(t / 2, y, f"{t}h" if t < 2 else f"t = {t}h", ha="center", va="center")
        ax.text(t + tp / 2, y, f"t' = {tp}h", ha="center", va="center")
        ax.text(t + tp + 0.2, y, f"m' = {tp}/{t} × 100% = {tp * 100 // t}%", va="center")
    ax.set_yticks(range(len(ca)), [c[0] for c in reversed(ca)])
    ax.set_xlim(0, 15)
    ax.set_xlabel("Giờ trong ngày lao động")
    ax.barh(-5, 0, color="#9fc5e8", label="Thời gian lao động tất yếu (t): bù giá trị sức lao động")
    ax.barh(-5, 0, color="#f4a6a6", label="Thời gian lao động thặng dư (t'): tạo ra m")
    ax.set_ylim(-0.6, len(ca) - 0.4)
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.18), ncol=1, fontsize=9, frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.savefig(OUT / "ngay-lao-dong-gttd.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    ngay_lao_dong()
