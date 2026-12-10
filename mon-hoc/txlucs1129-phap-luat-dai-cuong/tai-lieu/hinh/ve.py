"""Vẽ lại các sơ đồ trong bài giảng/slide Pháp luật đại cương (TXLUCS1129).

Chạy: python3 tai-lieu/hinh/ve.py   (từ thư mục môn hoặc bất kỳ đâu)
Kết quả: các file PNG nằm cùng thư mục với script.

Nội dung từng hình lấy đúng theo bài giảng/slide:
- bo-may-nha-nuoc.png      : Bài 1, slide 16 (các cơ quan theo HP 2013) + quan hệ bầu/thành lập trong bài giảng mục 1.2.4
- he-thong-toa-an.png      : Bài 1, slide 25 (Hệ thống các Tòa án nhân dân)
- he-thong-vbqppl.png      : Bài 2, bài giảng mục 2.7.3.3 (Điều 4 Luật BHVBQPPL 2015)
- phan-loai-vppl.png       : Bài 2, slide 17 (Phân loại vi phạm pháp luật) + mục 2.6.2.3 (4 loại TNPL)
- hang-thua-ke.png         : Bài 4, bài giảng mục 5.5.3.2 (Điều 651 BLDS 2015) và slide 39
- thu-tuc-to-tung.png      : Bài 3 slide 39, Bài 4 slide 47, Bài 5 slide 23
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams["font.family"] = "DejaVu Sans"
OUT = os.path.dirname(os.path.abspath(__file__))
DPI = 150

C_QL = "#c62828"     # cơ quan quyền lực
C_HC = "#1565c0"     # cơ quan hành chính
C_TP = "#2e7d32"     # cơ quan tư pháp
C_CTN = "#6a1b9a"    # nguyên thủ
C_KHAC = "#616161"   # khác
C_ND = "#ef6c00"     # nhân dân


def box(ax, x, y, w, h, text, color, fs=10, tc="white", bold=True, alpha=1.0):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.12",
                       fc=color, ec="black", lw=1, alpha=alpha)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", wrap=True)


def arrow(ax, x1, y1, x2, y2, label=None, color="black", ls="-", lx=0, ly=0, fs=8.5):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.3, ls=ls,
                                shrinkA=0, shrinkB=0))
    if label:
        ax.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label, ha="center",
                va="center", fontsize=fs, color=color,
                bbox=dict(fc="white", ec="none", pad=1))


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=DPI, facecolor="white",
                bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- 1. Bộ máy nhà nước
def bo_may():
    fig, ax = plt.subplots(figsize=(15, 7.6))
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 7.6)
    ax.axis("off")
    ax.text(7.5, 7.35, "Các cơ quan trong bộ máy nhà nước CHXHCN Việt Nam (Hiến pháp 2013)",
            ha="center", fontsize=13, fontweight="bold")

    # Nhân dân
    box(ax, 5.4, 6.55, 3.6, 0.6, "Cử tri cả nước", C_ND, 10.5)
    box(ax, 13.2, 6.55, 3.0, 0.6, "Nhân dân địa phương", C_ND, 10.5)

    # Quốc hội, HĐND
    box(ax, 5.4, 5.1, 4.6, 0.95,
        "QUỐC HỘI (Đ.69)\ncơ quan đại biểu cao nhất của Nhân dân,\ncơ quan quyền lực nhà nước cao nhất",
        C_QL, 9.5)
    box(ax, 13.2, 5.1, 3.4, 0.95,
        "HỘI ĐỒNG NHÂN DÂN (Đ.113)\ncơ quan quyền lực\nnhà nước ở địa phương", C_QL, 9.5)
    arrow(ax, 5.4, 6.25, 5.4, 5.58, "bầu", C_ND)
    arrow(ax, 13.2, 6.25, 13.2, 5.58, "bầu", C_ND)

    # Hàng dưới Quốc hội
    y = 2.75
    h = 1.25
    items = [
        (1.2, "CHỦ TỊCH NƯỚC\n(Đ.86, 88)\nngười đứng đầu\nNhà nước", C_CTN),
        (3.55, "CHÍNH PHỦ\n(Đ.94, 96)\ncơ quan hành chính\nnhà nước cao nhất", C_HC),
        (5.9, "TÒA ÁN\nNHÂN DÂN (Đ.102)\ncơ quan xét xử,\nquyền tư pháp", C_TP),
        (8.25, "VIỆN KIỂM SÁT\nNHÂN DÂN (Đ.107)\nthực hành quyền\ncông tố, kiểm sát\nhoạt động tư pháp", C_TP),
        (10.6, "HỘI ĐỒNG BẦU CỬ\nQUỐC GIA (Đ.117)\nvà KIỂM TOÁN\nNHÀ NƯỚC (Đ.118)", C_KHAC),
    ]
    for x, t, c in items:
        box(ax, x, y, 2.15, 1.45, t, c, 8.5)

    # Mũi tên từ QH
    arrow(ax, 3.6, 4.62, 1.2, y + 0.73, "bầu (UBTVQH\nđề nghị)", C_QL, lx=-0.35, ly=0.15, fs=8)
    arrow(ax, 4.4, 4.62, 3.55, y + 0.73, "bầu Thủ tướng,\nphê chuẩn PTT,\nBộ trưởng", C_QL, lx=-0.05, ly=0.05, fs=8)
    arrow(ax, 7.2, 4.62, 10.6, y + 0.73, "thành lập", C_QL, lx=0.25, ly=0.1, fs=8)

    # UBND
    box(ax, 13.2, y, 2.9, 1.45,
        "ỦY BAN NHÂN DÂN (Đ.114)\ncơ quan chấp hành của HĐND,\ncơ quan hành chính\nnhà nước ở địa phương",
        C_HC, 8.5)
    arrow(ax, 13.2, 4.62, 13.2, y + 0.73, "bầu (cùng cấp)", C_QL)

    # chú thích quan hệ
    ax.text(3.55, 1.85, "cơ quan chấp hành của Quốc hội;\nbáo cáo, chịu trách nhiệm trước QH",
            ha="center", va="top", fontsize=8, color=C_HC)
    ax.text(13.2, 1.85, "chịu trách nhiệm trước HĐND\nvà cơ quan hành chính cấp trên",
            ha="center", va="top", fontsize=8, color=C_HC)

    # Chú giải
    leg = [(C_ND, "Nhân dân (bầu cử)"), (C_QL, "Cơ quan quyền lực (đại biểu)"),
           (C_HC, "Cơ quan hành chính (quản lý nhà nước)"), (C_TP, "Cơ quan tư pháp"),
           (C_CTN, "Nguyên thủ quốc gia"), (C_KHAC, "Cơ quan hiến định độc lập")]
    for i, (c, t) in enumerate(leg):
        xx = 0.5 + (i % 3) * 5.0
        yy = 0.75 - (i // 3) * 0.45
        ax.add_patch(FancyBboxPatch((xx, yy - 0.13), 0.35, 0.26,
                                    boxstyle="round,pad=0.01", fc=c, ec="black"))
        ax.text(xx + 0.5, yy, t, va="center", fontsize=9)
    save(fig, "bo-may-nha-nuoc.png")


# ---------------------------------------------------------------- 2. Hệ thống Tòa án
def toa_an():
    fig, ax = plt.subplots(figsize=(6.2, 5.2))
    ax.set_xlim(0, 6.2)
    ax.set_ylim(0, 5.2)
    ax.axis("off")
    box(ax, 3.1, 4.75, 4.4, 0.55, "Hệ thống các Tòa án nhân dân", "white", 11, tc="black")
    labels = ["Tòa án nhân dân tối cao", "Tòa án nhân dân cấp cao",
              "Tòa án nhân dân cấp tỉnh", "Tòa án nhân dân cấp huyện",
              "Các Tòa án khác do luật định\n(Tòa án quân sự)"]
    ys = [3.95, 3.2, 2.45, 1.7, 0.85]
    for t, yy in zip(labels, ys):
        box(ax, 3.4, yy, 3.8, 0.55 if "\n" not in t else 0.75, t, "#4a7bd0", 9.5)
        ax.plot([0.9, 0.9], [4.45, yy], color="black", lw=1)
        arrow(ax, 0.9, yy, 1.5, yy)
    save(fig, "he-thong-toa-an.png")


# ---------------------------------------------------------------- 3. Hệ thống VBQPPL
def vbqppl():
    rows = [
        ("Hiến pháp, luật, nghị quyết của Quốc hội", C_QL),
        ("Lệnh, quyết định của Chủ tịch nước", C_CTN),
        ("Nghị định của Chính phủ", C_HC),
        ("Quyết định của Thủ tướng Chính phủ", C_HC),
        ("Nghị quyết của Hội đồng Thẩm phán TANDTC;\nThông tư của Chánh án TANDTC", C_TP),
        ("Thông tư của Viện trưởng VKSNDTC", C_TP),
        ("Thông tư của Bộ trưởng, Thủ trưởng cơ quan ngang bộ", C_HC),
        ("Quyết định của Tổng Kiểm toán nhà nước", C_KHAC),
        ("Nghị quyết liên tịch (UBTVQH hoặc Chính phủ\nvới Đoàn Chủ tịch UBTW MTTQ Việt Nam)", C_KHAC),
        ("Thông tư liên tịch (Chánh án TANDTC, Viện trưởng VKSNDTC,\nBộ trưởng, Thủ trưởng cơ quan ngang bộ)", C_KHAC),
        ("Văn bản quy phạm pháp luật của HĐND, UBND", "#8d6e63"),
    ]
    n = len(rows)
    fig, ax = plt.subplots(figsize=(10, 8.4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, n * 0.72 + 1.1)
    ax.axis("off")
    ax.text(5, n * 0.72 + 0.75,
            "Hệ thống văn bản quy phạm pháp luật (Điều 4 Luật BHVBQPPL 2015, theo bài giảng)",
            ha="center", fontsize=12, fontweight="bold")
    for i, (t, c) in enumerate(rows):
        yy = n * 0.72 - i * 0.72
        w = 5.0 + i * 0.36
        box(ax, 5, yy, w, 0.6, t, c, 9 if "\n" in t else 10)
    ax.annotate("", xy=(0.25, 0.4), xytext=(0.25, n * 0.72 + 0.2),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#424242"))
    ax.text(0.45, n * 0.72 / 2 + 0.3, "Hiến pháp cao nhất;\nluật và văn bản thấp hơn\nphải phù hợp Hiến pháp",
            fontsize=8.5, va="center", rotation=90, color="#424242")
    save(fig, "he-thong-vbqppl.png")


# ---------------------------------------------------------------- 4. Phân loại VPPL
def vppl():
    fig, ax = plt.subplots(figsize=(11, 4.6))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.6)
    ax.axis("off")
    box(ax, 5.5, 4.05, 3.2, 0.6, "Vi phạm pháp luật", "#37474f", 11)
    xs = [1.4, 4.1, 6.9, 9.6]
    vp = ["Vi phạm hình sự\n(tội phạm)", "Vi phạm hành chính", "Vi phạm dân sự", "Vi phạm kỷ luật"]
    tn = ["Trách nhiệm\nhình sự", "Trách nhiệm\nhành chính", "Trách nhiệm\ndân sự", "Trách nhiệm\nkỷ luật"]
    cs = [C_QL, C_HC, C_TP, C_CTN]
    ax.plot([xs[0], xs[-1]], [3.35, 3.35], color="black", lw=1.2)
    ax.plot([5.5, 5.5], [3.75, 3.35], color="black", lw=1.2)
    for x, a, b, c in zip(xs, vp, tn, cs):
        arrow(ax, x, 3.35, x, 2.95)
        box(ax, x, 2.55, 2.3, 0.75, a, c, 9.5)
        arrow(ax, x, 2.17, x, 1.55, "bị áp dụng", "black", fs=8)
        box(ax, x, 1.1, 2.3, 0.8, b, c, 9.5, alpha=0.75)
    ax.text(5.5, 0.35, "Tương ứng với bốn loại vi phạm pháp luật có bốn loại trách nhiệm pháp lý "
            "(bài giảng Bài 2, mục 2.6.2.3).",
            ha="center", fontsize=8.5, style="italic")
    save(fig, "phan-loai-vppl.png")


# ---------------------------------------------------------------- 5. Hàng thừa kế
def thua_ke():
    H1, H2, H3 = "#1565c0", "#2e7d32", "#ef6c00"
    fig, ax = plt.subplots(figsize=(13, 9.2))
    ax.set_xlim(0, 13)
    ax.set_ylim(-0.6, 9.2)
    ax.axis("off")
    ax.text(6.5, 8.95, "Ba hàng thừa kế theo pháp luật (Điều 651 BLDS 2015) nhìn từ NGƯỜI CHẾT",
            ha="center", fontsize=13, fontweight="bold")
    W, Hh = 2.55, 0.78
    nodes = {
        "cu": (6.5, 8.0, "Cụ nội, cụ ngoại", H3),
        "ongba_n": (4.3, 6.75, "Ông nội, bà nội", H2),
        "ongba_ng": (8.7, 6.75, "Ông ngoại, bà ngoại", H2),
        "bac_n": (1.4, 5.45, "Bác, chú, cô ruột\n(anh chị em của cha)", H3),
        "cha": (4.3, 5.45, "Cha đẻ, cha nuôi", H1),
        "me": (8.7, 5.45, "Mẹ đẻ, mẹ nuôi", H1),
        "bac_ng": (11.6, 5.45, "Bác, cậu, dì ruột\n(anh chị em của mẹ)", H3),
        "ace": (3.0, 4.1, "Anh ruột, chị ruột,\nem ruột", H2),
        "chet": (6.5, 4.1, "NGƯỜI CHẾT\n(để lại di sản)", "#212121"),
        "vc": (10.0, 4.1, "Vợ / chồng", H1),
        "chau_ace": (3.0, 2.7, "Cháu ruột\n(con của anh chị em)", H3),
        "con": (6.5, 2.7, "Con đẻ, con nuôi", H1),
        "chau": (6.5, 1.45, "Cháu ruột\n(con của con)", H2),
        "chat": (6.5, 0.2, "Chắt ruột\n(con của cháu)", H3),
    }
    edges = [("cu", "ongba_n"), ("cu", "ongba_ng"), ("ongba_n", "cha"), ("ongba_n", "bac_n"),
             ("ongba_ng", "me"), ("ongba_ng", "bac_ng"), ("cha", "chet"), ("me", "chet"),
             ("cha", "ace"), ("me", "ace"), ("ace", "chau_ace"), ("chet", "con"),
             ("con", "chau"), ("chau", "chat")]
    for a, b in edges:
        xa, ya = nodes[a][:2]
        xb, yb = nodes[b][:2]
        ax.plot([xa, xb], [ya - Hh / 2, yb + Hh / 2], color="#9e9e9e", lw=1.2, zorder=0)
    ax.plot([6.5 + W / 2, 10.0 - W / 2], [4.1, 4.1], color="#9e9e9e", lw=1.2, ls="--", zorder=0)
    ax.text(8.25, 4.25, "hôn nhân", fontsize=8, ha="center", color="#616161")
    for k, (x, y, t, c) in nodes.items():
        box(ax, x, y, W, Hh, t, c, 9.5)
    for y0, tag in [(1.45, "hàng 2 khi người chết là ông, bà"), (0.2, "hàng 3 khi người chết là cụ")]:
        ax.text(6.5 + W / 2 + 0.15, y0, tag, fontsize=8.3, va="center", color="#424242")
    ax.text(3.0 - W / 2 - 0.1, 2.7, "hàng 3 khi người chết\nlà bác, chú, cậu, cô, dì",
            fontsize=8.3, va="center", ha="right", color="#424242")
    # thế vị
    ax.annotate("", xy=(6.5 - W / 2 - 0.05, 2.55), xytext=(6.5 - W / 2 - 0.05, 1.6),
                arrowprops=dict(arrowstyle="-|>", color="#b71c1c", lw=1.4, ls="--"))
    ax.text(4.95, 1.85, "Thế vị (Đ.652): con chết trước\nhoặc cùng lúc → cháu hưởng\nphần của cha/mẹ cháu",
            fontsize=8, ha="right", va="center", color="#b71c1c")
    leg = [(H1, "Hàng thứ nhất"), (H2, "Hàng thứ hai"), (H3, "Hàng thứ ba")]
    for i, (c, t) in enumerate(leg):
        xx = 0.3
        yy = 8.3 - i * 0.45
        ax.add_patch(FancyBboxPatch((xx, yy - 0.13), 0.35, 0.26, boxstyle="round,pad=0.01",
                                    fc=c, ec="black"))
        ax.text(xx + 0.5, yy, t, va="center", fontsize=9.5)
    ax.text(9.0, 8.45, "Cùng hàng hưởng bằng nhau; hàng sau chỉ hưởng\nkhi không còn ai ở hàng trước "
            "(chết, không có\nquyền hưởng, bị truất quyền, từ chối nhận).", fontsize=8.3, va="top")
    save(fig, "hang-thua-ke.png")


# ---------------------------------------------------------------- 6. Thủ tục tố tụng
def to_tung():
    rows = [
        ("Tố tụng hành chính\n(Bài 3, slide 39)", "#7b1fa2",
         ["Khởi kiện và\nthụ lý vụ án", "Chuẩn bị\nxét xử", "Thủ tục xét xử\nsơ thẩm",
          "Thủ tục\nphúc thẩm", "Thủ tục giám đốc\nthẩm, tái thẩm"]),
        ("Tố tụng dân sự\nthủ tục thông thường\n(Bài 4, slide 47)", "#2e7d32",
         ["Khởi kiện và\nthụ lý vụ án", "Phản tố", "Chuẩn bị\nxét xử", "Xét xử", "Thi hành án"]),
        ("Tố tụng hình sự\n(Bài 5, slide 23)", "#c62828",
         ["Khởi tố\nvụ án hình sự", "Điều tra", "Truy tố", "Xét xử", "Thi hành án"]),
    ]
    fig, ax = plt.subplots(figsize=(14, 5.2))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 5.2)
    ax.axis("off")
    ax.text(7, 4.95, "Các bước giải quyết vụ án theo slide bài giảng", ha="center",
            fontsize=13, fontweight="bold")
    for r, (name, c, steps) in enumerate(rows):
        y = 3.95 - r * 1.5
        ax.text(1.15, y, name, ha="center", va="center", fontsize=9.5, fontweight="bold", color=c)
        for i, s in enumerate(steps):
            x = 3.25 + i * 2.35
            box(ax, x, y, 1.95, 0.95, s, c, 9)
            if i:
                arrow(ax, x - 2.35 + 0.98, y, x - 0.98, y)
    save(fig, "thu-tuc-to-tung.png")


if __name__ == "__main__":
    bo_may()
    toa_an()
    vbqppl()
    vppl()
    thua_ke()
    to_tung()
    print("Đã vẽ xong vào", OUT)
