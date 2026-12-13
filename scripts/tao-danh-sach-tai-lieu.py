#!/usr/bin/env python3
"""Tạo tai-lieu/README.md cho từng môn: danh sách mọi file tài liệu gốc kèm link.

Trang GitHub Pages không liệt kê được file trong thư mục, nên link `tai-lieu/` của
mỗi môn trỏ vào file này (GitHub Pages hiển thị README.md làm trang của thư mục).
Chạy lại mỗi khi thêm, đổi tên hoặc xoá file trong tai-lieu/:
    python3 scripts/tao-danh-sach-tai-lieu.py
"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "mon-hoc"
spec = importlib.util.spec_from_file_location("bando", HERE / "tao-ban-do-notebooklm.py")
bando = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bando)

LOAI = {".pdf": "PDF", ".docx": "Word", ".png": "Ảnh", ".jpg": "Ảnh", ".py": "Script Python", ".zip": "Nén"}


def nat(name):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", name)]


def size(p):
    n = p.stat().st_size
    return f"{n / 1048576:.1f} MB" if n >= 1048576 else f"{max(1, round(n / 1024))} KB"


def ngay(y, m, d):
    return f"{int(d)}/{int(m)}/{y}"


def from_name(name):
    """Mô tả dựng từ tên file chuẩn của repo khi README không có."""
    m = re.match(r"00-dap-an-de-thi-that-(\d{4})-(\d\d)-(\d\d)-ma-(.+)\.\w+$", name)
    if m:
        return f"Đáp án đề thi thật {ngay(*m.groups()[:3])}, mã {m.group(4).replace('-', '.')}"
    m = re.match(r"00-de-thi-that-(\d{4})-(\d\d)-(\d\d)-(ma|de)-(.+)\.\w+$", name)
    if m:
        return f"Đề thi thật {ngay(*m.groups()[:3])}, {'mã' if m.group(4) == 'ma' else 'đề số'} {m.group(5)}"
    for k, v in (("00-chuong-trinh-day-hoc", "Chương trình dạy học"), ("00-de-cuong-chi-tiet", "Đề cương chi tiết học phần"),
                 ("00-de-thi-mau", "Đề thi mẫu"), ("00-de-cuong-on-thi-sat-de", "Đề cương ôn thi sát đề")):
        if name.startswith(k):
            return v
    if name == "ve.py":
        return "Script vẽ lại các hình (matplotlib)"
    return ""


def describe(rel, readme):
    line = next((l for l in readme.splitlines() if f"tai-lieu/{rel})" in l), "")
    m = re.search(rf"\[`?([^\]`]+)`?\]\(tai-lieu/{re.escape(rel)}\)", line)
    text = m.group(1).strip() if m else ""
    if line.startswith("|") and (not text or text in (rel, Path(rel).name) or text.lower() in ("pdf", "docx", "slide")):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        idx = next((i for i, c in enumerate(cells) if f"tai-lieu/{rel})" in c), None)
        if idx is not None and text in (rel, Path(rel).name) and idx + 1 < len(cells):
            text = cells[idx + 1]
        else:
            text = bando.describe_material(rel, readme)
    if not text or "tai-lieu/" in text or text in (rel, Path(rel).name) or len(text) < 12:
        text = from_name(Path(rel).name) or text
    return "" if text in (rel, Path(rel).name) or "tai-lieu/" in text else text


def row(f, base, readme):
    rel = f.relative_to(base).as_posix()
    desc = describe(rel, readme)
    return f"| [{rel}]({rel}) | {desc} | {LOAI.get(f.suffix.lower(), f.suffix[1:].upper())} | {size(f)} |"


def main():
    for d in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        tl = d / "tai-lieu"
        if not tl.is_dir():
            continue
        readme = bando.read(d / "README.md")
        title = readme.splitlines()[0].lstrip("# ").strip() if readme else d.name
        files = [f for f in tl.rglob("*") if f.is_file() and f.name not in ("README.md", ".gitkeep")]
        groups = {"Văn bản chung, đề thi": [], "Bài giảng": [], "Khác": [], "Hình vẽ (hinh/)": []}
        for f in sorted(files, key=lambda f: nat(f.relative_to(tl).as_posix())):
            rel = f.relative_to(tl).as_posix()
            if rel.startswith("hinh/"):
                groups["Hình vẽ (hinh/)"].append(f)
            elif f.name.startswith("00-"):
                groups["Văn bản chung, đề thi"].append(f)
            elif f.name.startswith("bai-"):
                groups["Bài giảng"].append(f)
            else:
                groups["Khác"].append(f)
        L = [f"# Tài liệu — {title}", "",
             "> ← [Về trang môn](../README.md). File này tạo tự động bằng "
             "`python3 scripts/tao-danh-sach-tai-lieu.py`, không sửa tay.", ""]
        if not files:
            L.append("Chưa có file.")
        for g, fs in groups.items():
            if not fs:
                continue
            L += [f"## {g} ({len(fs)} file)", "", "| File | Nội dung | Loại | Dung lượng |", "|---|---|---|---|"]
            L += [row(f, tl, readme) for f in fs] + [""]
        (tl / "README.md").write_text("\n".join(L).rstrip() + "\n", encoding="utf-8")
        print("ghi", tl / "README.md", len(files), "file")


if __name__ == "__main__":
    main()
