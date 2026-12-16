# Hướng dẫn soạn giáo trình tự học TOCB1110 (PDF1 trắc nghiệm, PDF2 tự luận)

Thư mục này chứa **mã nguồn** hai PDF tự học trong `../tai-lieu/`:

- `00-tu-hoc-trac-nghiem.pdf`: nguồn ở `pdf1/`.
- `00-tu-hoc-tu-luan.pdf`: nguồn ở `pdf2/`.

Viết markdown + công thức LaTeX, xuất bằng `node build.mjs pdf1` (KaTeX + Chrome headless). Hình vẽ bằng matplotlib, nằm trong `hinh/`.

## Người đọc

Người học đã **10 năm không học toán**, gần như mất gốc. Mục tiêu: đi từ trang đầu đến trang cuối là tự nhận diện và giải được mọi câu trong phạm vi đề thi TOCB1110 (đề 60 phút: 8 câu trắc nghiệm × 0,5đ + 3 câu tự luận × 2đ).

- Không giả định người học biết số mũ, căn, phân số, quy đồng, chuyển vế, rút gọn, thay giá trị vào hàm, đạo hàm, tích phân, đạo hàm riêng. Dạng nào cần kiến thức nền nào thì nhắc lại ngắn ngay trong dạng đó. Phần nền chung đã có ở Bài 0, có thể ghi "xem Bài 0, mục …".
- Mọi lời giải **không nhảy bước**. Ví dụ: $2x + 4 = 10 \Rightarrow 2x = 10 - 4 \Rightarrow 2x = 6 \Rightarrow x = 3$, mỗi bước một dòng hoặc nối bằng $\Rightarrow$. Khai triển ngoặc, quy đồng, thay số: viết ra phép tính trung gian.
- Tiếng Việt nhất quán, câu ngắn, dễ hiểu. Không dùng thuật ngữ tiếng Anh nếu không cần (nếu cần thì ghi kèm nghĩa).

## Nguồn dữ liệu (trong `..` = thư mục môn)

| Nguồn | Dùng để |
|---|---|
| `ngan-hang-theo-chu-de.md` | **Danh sách câu của bài và chủ đề**, câu gốc, phương án, đáp án, lời giải hiện có. Mỗi câu có `_(câu N)_` là số câu gốc (1–327). |
| `ngan-hang-cau-hoi.md` | Cùng các câu, theo nguồn. Dòng `_(…)_` cuối đề là **nguồn** (Ví dụ bài giảng / Hệ thống / Đề mẫu N / Đề thi …). |
| `de-cuong.md` | Kiến thức, công thức theo bài (đã viết LaTeX). |
| `tai-lieu/bai-N-*.pdf` | Bài giảng gốc (đọc bằng `pdftotext -layout`). Chép đúng tên bài, công thức, đồ thị. |
| `tai-lieu/hinh/*.png`, `tai-lieu/hinh/ve.py` | Hình đã vẽ sẵn cho một số ví dụ (có thể dùng lại bằng đường dẫn `../../tai-lieu/hinh/...` hoặc vẽ lại vào `hinh/`). |
| `cach-hoc-thuoc.md`, `de-thi-that.md` | Bẫy hay gặp, đề thật đã giải. |
| PDF cũ (bản tham khảo, có lỗi) | Văn bản trích: `/tmp/claude-1000/-home-sonvt-Documents-study-study-neu/3d548d60-bbe6-4774-bf74-dfdbef8bf38b/scratchpad/p1.txt` (PDF1 cũ), `/tmp/claude-1000/-home-sonvt-Documents-study-study-neu/3d548d60-bbe6-4774-bf74-dfdbef8bf38b/scratchpad/p2.txt` (PDF2 cũ); ảnh trang PDF cũ: `/tmp/claude-1000/-home-sonvt-Documents-study-study-neu/3d548d60-bbe6-4774-bf74-dfdbef8bf38b/scratchpad/p1img/m*.png`. 25 câu "biên soạn" trong PDF1 cũ đã kiểm tra đúng đáp án, **trừ câu 6** (điểm (2, 3) không nằm trên $x^2 + xy + y^2 = 21$; sửa vế phải thành 19, đáp số $-\frac{7}{8}$ giữ nguyên). Có thể dùng lại làm ví dụ mục D, ghi rõ "tài liệu biên soạn". |

**Đáp án hệ thống / đề mẫu / đáp án tham khảo trong ngân hàng luôn là đáp án ghi ra.** Nếu tự tính ra khác, **không âm thầm sửa**: ghi hộp `::: chu_y` nêu đáp án nguồn, kết quả tự tính, lý do khác biệt.

## Cấu trúc một file bài (PDF1)

```
# Bài N — <đúng tên bài giảng>

::: bang Bài này trong bộ tài liệu
(1–2 câu: thuộc nhóm kiến thức lớn nào trong 5 nhóm; bảng tra cứu:)
| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
:::

## Dạng N.k. <tên dạng>     ← một chủ đề ngân hàng N.k = một dạng; nếu một chủ đề gồm nhiều phương pháp
                               khác hẳn nhau thì tách thành N.k.a, N.k.b (ghi rõ "thuộc chủ đề N.k")

::: kien_thuc
Giải thích từ cơ bản nhất, có ví dụ số nhỏ.
:::

::: cong_thuc
Công thức dạng $$...$$. Dưới mỗi công thức: ý nghĩa từng ký hiệu, khi nào dùng.
:::

::: nhan_dien
- Từ khóa trong đề / dấu hiệu.
- Đề yêu cầu tính gì.
- Công thức / phương pháp.
- Các bước giải theo thứ tự (1., 2., 3. …).
:::

::: vi_du
Ví dụ cực dễ → khó hơn (tài liệu biên soạn, có lời giải đủ bước). 1–3 ví dụ.
:::

![Mô tả](../hinh/bNN-ten.png)

*Nhìn vào đâu: … (một đoạn giải thích đồ thị, in nghiêng ngay dưới ảnh)*

### Giải toàn bộ câu ngân hàng thuộc dạng N.k (x câu)

:::: cau Câu 324 · Đề thi thật 12/12/2026 — mã 26723 câu 7 · ⭐ ĐỀ THẬT
<đề bài chép nguyên văn, toán viết LaTeX>

::: pa
- A. $(-\infty;\, 4)$
- B. $(1;\, 3)$
- C. $(-1;\, 3)$
- D. $(-5;\, -2)$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. …
2. …

**Vì sao các phương án khác sai:**
- A. … (lý do cụ thể, thường là lỗi tính nào dẫn tới số đó)
- B. …
- C. …

**Lỗi dễ mắc:** …
:::
::::
```

Quy tắc của hộp câu hỏi:

- Mở bằng **4 dấu hai chấm** `:::: cau Câu N · <nguồn> · <nhãn>`, đóng bằng `::::`. Hộp con `::: pa`, `::: giai`, `::: chu_y` dùng 3 dấu hai chấm. Tên container phải là `cau` để công cụ kiểm tra đếm được.
- `N` là số câu gốc 1–327 (đúng số `_(câu N)_`). **Mọi câu của bài phải có mặt đúng một lần.**
- Nguồn lấy từ dòng `_(…)_` của câu. Nhãn:
  - `⭐ ĐỀ THẬT` nếu nguồn có "Đề thi" (ghi đủ ngày, mã đề, số câu).
  - `📘 ĐỀ MẪU` nếu có "Đề mẫu".
  - `🖥️ Hệ thống` nếu là LTTN, KT.
  - `📖 Ví dụ bài giảng` nếu là ví dụ bài giảng.
  - Câu có cả đề mẫu và đề thật thì ghi cả hai nhãn.
- **Chép đúng nội dung câu gốc** (số liệu, đơn vị, cách hỏi). Chỉ đổi cách viết toán sang LaTeX: `x^(2/3)` thành $x^{2/3}$, `√L` thành $\sqrt{L}$, `f'_y` thành $f'_y$, `∫₀¹` thành $\int_0^1$. Giữ dấu thập phân như nguồn: ngân hàng dùng dấu chấm kiểu bài giảng (0.5). Đơn vị tiền: nguồn ghi `$25` thì viết "25 đô la" hoặc "25 USD" (không dùng ký hiệu `$` vì trùng dấu công thức).
- **Câu trắc nghiệm:** đủ 4 phương án đúng thứ tự gốc; giải thích **từng phương án sai**.
- **Câu không có phương án** (ví dụ bài giảng, câu tự luận): bỏ `::: pa`. Trong `::: giai` ghi `**Kết quả:** …` thay cho "Đáp án", lời giải đủ bước, rồi **Lỗi dễ mắc**. Câu tự luận đề thật/đề mẫu có thể ghi thêm "Bài giải theo kiểu đi thi: xem PDF2, Dạng …" nhưng vẫn phải giải đủ ở đây.
- Câu có đồ thị, dữ liệu hình học, cung cầu, thặng dư, diện tích, đường mức, tối ưu ràng buộc… thì **vẽ hình** ngay trong hộp giải.
- Câu biên soạn thêm (ví dụ, bài luyện) **không** dùng container `cau`. Đặt trong `::: vi_du` hoặc `::: luyen`, ghi "(tài liệu biên soạn)".

## Viết công thức

- **Mọi** biểu thức toán (kể cả $x$, $f(x)$, $2x+4=10$, $x<2$, phân số, số mũ, căn) nằm trong `$...$` hoặc khối `$$...$$` (khối riêng dòng, có dòng trống trước và sau). Không viết `x^2`, `sqrt(`, `f'(x)`, `1/2`, `x²`, `√`, `∫`, `≤` ở ngoài công thức.
- Phân số: `\frac` trong khối, `\dfrac` khi cần to trong dòng. Đạo hàm: `f'(x)`, `f''(x)`, `\dfrac{dy}{dx}`. Đạo hàm riêng: `f'_x`, `f_{xx}`, `\dfrac{\partial f}{\partial x}`. Khoảng: `(-\infty;\, 2)`. Hệ phương trình: `\begin{cases} ... \end{cases}`. Chuỗi biến đổi dài: `\begin{aligned} ... \end{aligned}` trong `$$`.
- Chữ tiếng Việt trong công thức: `\text{tăng}`.
- Không viết raw HTML. Không dùng `<` `>` ngoài công thức (dùng "nhỏ hơn" hoặc đưa vào `$...$`).

## Hình vẽ

- Script `hinh/ve_bai_NN.py` (PDF2: `hinh/ve_tu_luan.py`), chạy lại được: `python3 hinh/ve_bai_NN.py` sinh `hinh/bNN-*.png` (PDF2: `hinh/tl-*.png`).
- matplotlib, `figsize≈(6.4, 3.8)`, `dpi=150`, nhãn trục có tên biến (và đơn vị nếu có), tiêu đề tiếng Việt, chú thích điểm quan trọng (tọa độ), tô vùng diện tích, lưới mờ. Dùng mathtext cho ký hiệu (`r'$f\'(x)$'`).
- **Điểm đánh dấu phải nằm đúng trên đường cong.** Tính tọa độ từ chính hàm số (`y = f(x0)`), thêm `assert` kiểm tra các giá trị then chốt khớp lời giải (ví dụ cực trị, giao điểm, diện tích bằng tích phân số).
- Mỗi hình kèm một đoạn in nghiêng bên dưới: người học cần nhìn vào đâu, hiểu điều gì.
- Hình bắt buộc theo dạng (khi dạng có trong bài):
  - Tăng/giảm và cực trị: đường cong, tô các khoảng tăng/giảm, đánh dấu cực trị.
  - Đạo hàm: tiếp tuyến và độ dốc.
  - Tích phân: tô diện tích dưới đường cong. Hình thang/Simpson: vẽ các hình thang.
  - Hàm hai biến: mặt cong 3D và đường đồng mức. Lagrange: đường ràng buộc tiếp xúc đường mức tại điểm tối ưu.
  - Kinh tế: chi phí, doanh thu, lợi nhuận, cung cầu, thặng dư.
- Không dùng hình minh họa không liên quan tới phép tính.

## Kiểm tra trước khi báo xong

1. `python3 hinh/ve_bai_NN.py` chạy không lỗi (các `assert` qua).
2. `node check.mjs pdf1/bai-NN.md --bai N --pdf` (bài ghép: `--bai 8,9`) báo **✅ Không phát hiện lỗi**:
   - không lỗi KaTeX,
   - không chuỗi toán ngoài công thức,
   - đủ câu, không thừa, không lặp,
   - container cân bằng, ảnh tồn tại.
3. Render vài trang PDF kiểm tra ra ảnh để xem bằng mắt: trang đầu, trang có hình, trang nhiều công thức. Dùng `pdftoppm -r 70 -png -f A -l B <pdf> /tmp/x`, rồi đọc ảnh. Kiểm tra:
   - phương án A–D không vỡ,
   - công thức không tràn lề,
   - hình đúng.
4. Tự tính lại độc lập mọi câu tính toán (python nếu cần).

Báo cáo cuối (ngắn):
- số câu đã đưa vào, số dạng,
- danh sách hình,
- những câu đáp án nguồn khác tự tính (nếu có),
- chỗ nào chưa chắc.
