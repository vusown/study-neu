#!/usr/bin/env python3
"""Vẽ lại các đồ thị trong bài giảng môn Khoa học dữ liệu cơ bản (FDA.6.1.2.01.V).

Chạy:  python3 ve.py   (ghi PNG vào chính thư mục chứa file này)

Chỉ cần numpy + matplotlib (không cần pandas/seaborn).
Dữ liệu biểu đồ Bài 9 đọc trực tiếp từ Bai8/sales_sample.csv trong
../00-du-lieu-thuc-hanh.zip (file dữ liệu thực hành của bài giảng Trực quan hoá),
tổng hợp đúng như code trong notebook Bai8/Bài8_Tutorial.ipynb.
"""
import csv
import io
import os
import zipfile
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ZIP = os.path.join(HERE, "..", "00-du-lieu-thuc-hanh.zip")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.labelsize": 11,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, f"{name}.png"), dpi=150)
    plt.close(fig)
    print("saved", name)


def doc_sales():
    with zipfile.ZipFile(ZIP) as z:
        with z.open("Bai8/sales_sample.csv") as f:
            return list(csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig")))


def nghin(v, _pos=None):
    return f"{v:,.0f}"


rows = doc_sales()
sales = np.array([float(r["Sales"]) for r in rows])
profit = np.array([float(r["Profit"]) for r in rows])

# ---------------------------------------------------------------- Bài 9 (slide bai-8)
# 1) Line chart — tổng Sales theo tháng (groupby("Month")["Sales"].sum().reindex(month_order))
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
m = defaultdict(float)
for r in rows:
    m[r["Month"]] += float(r["Sales"])
monthly = [m[k] for k in month_order]
fig, ax = plt.subplots(figsize=(8, 4.6))
ax.plot(month_order, monthly, marker="o", linewidth=2.5)
ax.set_xlabel("Month")
ax.set_ylabel("Total Sales")
ax.set_title("Sales Trend by Month")
ax.yaxis.set_major_formatter(nghin)
ax.grid(True, linestyle="--", alpha=0.5)
i = int(np.argmax(monthly))
ax.annotate(f"Đỉnh: {month_order[i]} = {monthly[i]:,.0f}", (i, monthly[i]),
            xytext=(i + 0.6, monthly[i] - 4000), fontsize=10)
save(fig, "bai9-line-chart")

# 2) Bar chart — tổng Sales theo Category, sắp giảm dần
c = defaultdict(float)
for r in rows:
    c[r["Category"]] += float(r["Sales"])
cat = sorted(c.items(), key=lambda kv: -kv[1])
fig, ax = plt.subplots(figsize=(7.5, 4.6))
bars = ax.bar([k for k, _ in cat], [v for _, v in cat])
for b, (_, v) in zip(bars, cat):
    ax.text(b.get_x() + b.get_width() / 2, v + 3000, f"{v:,.0f}", ha="center", fontsize=9)
ax.set_xlabel("Category")
ax.set_ylabel("Total Sales")
ax.set_title("Sales by Category")
ax.yaxis.set_major_formatter(nghin)
ax.set_ylim(0, max(v for _, v in cat) * 1.12)
ax.grid(axis="y", linestyle="--", alpha=0.5)
save(fig, "bai9-bar-chart")

# 3) Histogram — phân phối Sales, bins=20
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.hist(sales, bins=20, edgecolor="black")
ax.set_xlabel("Sales")
ax.set_ylabel("Frequency")
ax.set_title("Distribution of Sales")
ax.xaxis.set_major_formatter(nghin)
ax.grid(axis="y", linestyle="--", alpha=0.5)
save(fig, "bai9-histogram")

# 4) Cùng dữ liệu, khác số bin (bin width) -> hình dạng phân phối khác nhau
fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=False)
for ax, b, note in zip(axes, [4, 20, 60],
                       ["bin quá rộng: mất chi tiết", "vừa phải", "bin quá hẹp: nhiễu, lởm chởm"]):
    ax.hist(sales, bins=b, edgecolor="black")
    w = (sales.max() - sales.min()) / b
    ax.set_title(f"bins={b} (rộng ≈ {w:,.0f})\n{note}", fontsize=11)
    ax.set_xlabel("Sales")
    ax.xaxis.set_major_formatter(lambda v, p: f"{v/1000:.0f}k")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
axes[0].set_ylabel("Frequency")
save(fig, "bai9-histogram-bin-width")

# 5) Scatter plot — Sales vs Profit
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.scatter(sales, profit, alpha=0.8)
ax.set_xlabel("Sales")
ax.set_ylabel("Profit")
ax.set_title("Relationship between Sales and Profit")
ax.xaxis.set_major_formatter(nghin)
ax.yaxis.set_major_formatter(nghin)
ax.grid(True, linestyle="--", alpha=0.5)
save(fig, "bai9-scatter")

# 6) Heatmap — pivot_table(values="Sales", index="Category", columns="Region", aggfunc="sum")
cats = sorted({r["Category"] for r in rows})
regs = sorted({r["Region"] for r in rows})
mat = np.zeros((len(cats), len(regs)))
for r in rows:
    mat[cats.index(r["Category"]), regs.index(r["Region"])] += float(r["Sales"])
fig, ax = plt.subplots(figsize=(7.5, 4.8))
im = ax.imshow(mat, cmap="Blues", aspect="auto")
for i in range(len(cats)):
    for j in range(len(regs)):
        v = mat[i, j]
        ax.text(j, i, f"{v:,.0f}", ha="center", va="center", fontsize=10,
                color="white" if v > mat.max() * 0.6 else "black")
ax.set_xticks(range(len(regs)), regs)
ax.set_yticks(range(len(cats)), cats)
ax.set_xticks(np.arange(-0.5, len(regs)), minor=True)
ax.set_yticks(np.arange(-0.5, len(cats)), minor=True)
ax.grid(which="minor", color="white", linewidth=1)
ax.tick_params(which="minor", length=0)
ax.set_xlabel("Region")
ax.set_ylabel("Category")
ax.set_title("Sales Heatmap by Category and Region")
cb = fig.colorbar(im, ax=ax)
cb.formatter = matplotlib.ticker.FuncFormatter(nghin)
cb.update_ticks()
save(fig, "bai9-heatmap")

# 7) Boxplot — phân phối Sales theo Category (slide chỉ có hình minh hoạ boxplot)
data = [[float(r["Sales"]) for r in rows if r["Category"] == k] for k in cats]
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ax.boxplot(data, whis=1.5)
ax.set_xticks(range(1, len(cats) + 1), cats)
ax.set_xlabel("Category")
ax.set_ylabel("Sales")
ax.set_title("Phân phối Sales theo Category (boxplot)")
ax.yaxis.set_major_formatter(nghin)
ax.grid(axis="y", linestyle="--", alpha=0.5)
save(fig, "bai9-boxplot")

# ---------------------------------------------------------------- Bài 7 (slide bai-6)
# 8) Min-Max và Z-score cho D = [30, 50, 70, 90, 100]
D = np.array([30, 50, 70, 90, 100], dtype=float)
mm = (D - D.min()) / (D.max() - D.min())
z = (D - D.mean()) / D.std()          # std tổng thể (chia N) như slide: 25.61
fig, axes = plt.subplots(3, 1, figsize=(9, 5.2))
series = [
    (D, "Dữ liệu gốc D", (20, 110), "{:.0f}"),
    (mm, "Min-Max: X' = (X − 30) / 70  → [0, 1]", (-0.1, 1.1), "{:.2f}"),
    (z, "Z-score: X' = (X − 68) / 25.61  → mean 0, std 1", (-2, 2), "{:.2f}"),
]
for ax, (vals, title, lim, f) in zip(axes, series):
    ax.axhline(0, color="gray", linewidth=1)
    ax.scatter(vals, np.zeros_like(vals), s=60, zorder=3)
    for x0, v in zip(D, vals):
        ax.annotate(f.format(v), (v, 0), xytext=(0, 9), textcoords="offset points",
                    ha="center", fontsize=10)
    ax.set_xlim(*lim)
    ax.set_ylim(-1, 1.6)
    ax.set_yticks([])
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ax.set_title(title, fontsize=11, loc="left")
save(fig, "bai7-minmax-zscore")

# ---------------------------------------------------------------- Phụ lục học máy (slide bai-9)
# 9) 20 sinh viên: số giờ học và đỗ/trượt (slide 27-28) + hàm sigmoid (slide 29)
hours = np.array([.5, .75, 1, 1.25, 1.5, 1.75, 1.75, 2, 2.25, 2.5,
                  2.75, 3, 3.25, 3.5, 4, 4.25, 4.5, 4.75, 5, 5.5])
passed = np.array([0, 0, 0, 0, 0, 0, 1, 0, 1, 0,
                   1, 0, 1, 0, 1, 1, 1, 1, 1, 1])
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
ax = axes[0]
ax.scatter(hours[passed == 1], passed[passed == 1], marker="s", color="tab:blue", label="đỗ (1)")
ax.scatter(hours[passed == 0], passed[passed == 0], marker="o", color="tab:red", label="trượt (0)")
ax.set_xlim(0, 6)
ax.set_ylim(-0.4, 1.4)
ax.set_yticks([0, 1], ["trượt 0", "đỗ 1"])
ax.set_xlabel("Số giờ học")
ax.set_title("20 sinh viên: số giờ ôn thi và kết quả")
ax.legend(loc="center right", frameon=False)
ax.grid(True, linestyle="--", alpha=0.4)
ax = axes[1]
x = np.linspace(-10, 10, 400)
ax.plot(x, 1 / (1 + np.exp(-x)), color="red", linewidth=2)
ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
ax.axhline(1, color="gray", linestyle=":", linewidth=1)
ax.axhline(0, color="gray", linestyle=":", linewidth=1)
ax.text(-9.5, 0.53, "ngưỡng 0.5", fontsize=10, color="gray")
ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.set_title(r"Hàm sigmoid $f(x) = \dfrac{1}{1 + e^{-x}}$")
ax.set_ylim(-0.05, 1.08)
ax.grid(True, linestyle="--", alpha=0.4)
save(fig, "ml-sigmoid")
