#!/usr/bin/env python3
"""Sinh pdf1/01-ban-do.md (bản đồ dạng bài, thống kê đề mẫu/đề thật) và pdf1/99-tra-cuu.md (tra cứu 327 câu)
từ ngân hàng câu hỏi của môn. Chạy lại mỗi khi ngân hàng thay đổi: python3 tao-ban-do.py"""
import re, collections
from pathlib import Path
here = Path(__file__).parent; mon = here.parent
bank = (mon/'ngan-hang-cau-hoi.md').read_text(); topic = (mon/'ngan-hang-theo-chu-de.md').read_text()
src, kind = {}, {}
parts = re.split(r"(?m)^\*\*Câu (\d+)\.\*\* ", bank)
for i in range(1, len(parts), 2):
    n = int(parts[i]); b = parts[i+1].split("\n## ")[0]; first = b.split("\n")[0]
    t = re.findall(r"_\(([^)]*)\)_\s*$", first); src[n] = t[-1] if t else ''
    kind[n] = 'TN' if re.search(r"(?m)^- (\*\*)?A\. ", b) else 'TL'
cur = bai = None; t_of = {}; tname = {}; bname = {}; order = []
for l in topic.split("\n"):
    m = re.match(r"## (Bài (\d+) — .*)", l)
    if m: bai = int(m.group(2)); bname[bai] = m.group(1)
    m = re.match(r"### (\d+\.\d+)\. (.*) \(\d+ câu\)", l)
    if m: cur = m.group(1); tname[cur] = m.group(2); order.append(cur)
    m = re.match(r"\*\*Câu \d+\.\*\* _\(câu (\d+)\)_", l)
    if m: t_of[int(m.group(1))] = cur
assert len(t_of) == 327
DE = [('ĐM1','Đề mẫu 1'),('ĐM2','Đề mẫu 2'),('ĐM3','Đề mẫu 3'),('29/11·23','29/11/2026 — mã 26723'),
      ('29/11·24','mã 26724'),('29/11·25','mã 26725'),('12/12·23','12/12/2026 — mã 26723')]
def de_of(s):
    out = []
    for m in re.finditer(r"Đề mẫu (\d)", s): out.append(f"ĐM{m.group(1)}")
    for m in re.finditer(r"(?:[Đđ]ề thi (\d+/\d+)/2026 — )?mã (\d+) ((?:tự luận )?câu \d+)", s):
        pass
    day = None
    for m in re.finditer(r"(?:[Đđ]ề thi (\d+/\d+)/2026 — )?mã (\d+) ((?:tự luận )?câu \d+)", s):
        if m.group(1): day = m.group(1)
        out.append(f"{day}·{m.group(2)[-2:]}|{m.group(3)}")
    return out
NHOM = [(1,'Hàm số và giới hạn',[1]),(2,'Đạo hàm một biến',[2,3]),(3,'Ứng dụng đạo hàm',[4,5]),
        (4,'Nguyên hàm và tích phân',[6,7,8,9]),(5,'Hàm nhiều biến và tối ưu hóa',[10,11,12])]
rows = collections.OrderedDict((k, dict(cau=[], TN=0, TL=0, **{d[0]: 0 for d in DE})) for k in order)
de_list = collections.defaultdict(list)
for n in sorted(t_of):
    k = t_of[n]; r = rows[k]; r['cau'].append(n); r[kind[n]] += 1
    for d in de_of(src[n]):
        key, _, q = d.partition('|'); r[key] += 1; de_list[key].append((q or '', n, k))
L = ["# Bản đồ nội dung và thống kê đề thi", "",
"Bảng dưới gom **327 câu ngân hàng** thành các dạng bài. Mỗi dạng ứng với **một chủ đề** trong file `ngan-hang-theo-chu-de.md` của repo (số dạng = số chủ đề, ví dụ dạng 4.1 = chủ đề 4.1). Một số chủ đề gồm nhiều phương pháp khác nhau được chia nhỏ thêm trong từng chương (ký hiệu 6.4.a, 6.4.b…).", "",
"**Ký hiệu cột đề:**",
"- ĐM1–ĐM3: ba đề mẫu thi từ xa.",
"- 29/11·23, 29/11·24, 29/11·25: đề thật ngày 29/11/2026, mã 26723, 26724, 26725. Mã 26725 mới có phần tự luận.",
"- 12/12·23: đề thật ngày 12/12/2026, mã 26723.",
"",
"Số trong ô là **số câu của đề thuộc dạng đó**. Một câu ngân hàng xuất hiện ở hai đề thì được đếm ở cả hai cột.", "",
"::: chu_y", "Thống kê chỉ cho biết dạng nào **đã từng** ra trong 3 đề mẫu và 4 mã đề thật đã có. Không có nghĩa dạng đó chắc chắn ra ở kỳ thi tới, cũng không có nghĩa dạng chưa ra sẽ không ra. Đề thi lấy từ toàn bộ 12 bài theo ma trận Nhớ 40%, Hiểu 40%, Vận dụng 20%.", ":::", ""]
for nh, ten, bais in NHOM:
    L += [f"## Nhóm {nh}. {ten} (Bài {', '.join(map(str,bais))})", "",
          "| Dạng | Tên dạng (chủ đề ngân hàng) | Số câu | TN | TL | ĐM1 | ĐM2 | ĐM3 | 29/11·23 | 29/11·24 | 29/11·25 | 12/12·23 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in rows.items():
        if int(k.split('.')[0]) not in bais: continue
        cells = [str(r[d[0]] or '') for d in DE]
        hot = ' ⭐' if any(r[d[0]] for d in DE[3:]) else (' 📘' if any(r[d[0]] for d in DE[:3]) else '')
        L.append(f"| {k}{hot} | {tname[k]} | {len(r['cau'])} | {r['TN']} | {r['TL']} | " + " | ".join(cells) + " |")
    L.append("")
tot = {d[0]: sum(r[d[0]] for r in rows.values()) for d in DE}
L += [f"**Tổng:** {sum(len(r['cau']) for r in rows.values())} câu ngân hàng ({sum(r['TN'] for r in rows.values())} trắc nghiệm, {sum(r['TL'] for r in rows.values())} tự luận / ví dụ không có phương án) · {len(rows)} dạng (chủ đề). ⭐ = dạng đã ra trong đề thật · 📘 = mới ra trong đề mẫu.", ""]
L += ["## Câu của từng đề thuộc dạng nào", "", "| Đề | Câu trong đề → câu ngân hàng (dạng) |", "|---|---|"]
for key, _ in DE:
    items = sorted(de_list[key], key=lambda x: (('tự luận' in x[0]), int(re.findall(r'\d+', x[0])[0]) if x[0] else x[1]))
    if key.startswith('ĐM'):
        items = sorted(de_list[key], key=lambda x: x[1])
        s = ' · '.join(f"câu {x[1]} ({x[2]})" for x in items)
    else:
        s = ' · '.join(f"{x[0]} → câu {x[1]} ({x[2]})" for x in items)
    L.append(f"| {key} | {s or '—'} |")
L += ["", "Ghi chú: đề mẫu ghi theo số câu ngân hàng (8 câu trắc nghiệm rồi 3 câu tự luận của mỗi đề). Đề 29/11/2026 mã 26725 chưa có ảnh phần trắc nghiệm nên chỉ có tự luận.", ""]
(here/'pdf1'/'01-ban-do.md').write_text("\n".join(L))
# tra cứu
T = ["# Tra cứu 327 câu ngân hàng", "", "Mỗi câu ngân hàng (số câu trong `ngan-hang-cau-hoi.md`) nằm ở dạng nào trong tài liệu này. Tìm số câu → mở chương, dạng tương ứng (tiêu đề hộp câu hỏi ghi `Câu N`).", "",
     "| Câu | Dạng | Câu | Dạng | Câu | Dạng | Câu | Dạng | Câu | Dạng | Câu | Dạng |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
ns = sorted(t_of); per = (len(ns)+5)//6
for i in range(per):
    cells = []
    for c in range(6):
        j = c*per + i
        cells += [str(ns[j]), t_of[ns[j]]] if j < len(ns) else ['', '']
    T.append("| " + " | ".join(cells) + " |")
(here/'pdf1'/'99-tra-cuu.md').write_text("\n".join(T)+"\n")
print('ok', tot)
