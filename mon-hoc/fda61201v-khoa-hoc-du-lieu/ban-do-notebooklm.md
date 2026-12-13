# Bản đồ tra cứu cho NotebookLM — Khoa học dữ liệu cơ bản trong kinh tế và kinh doanh (Introduction to Data Science in Economics and Business)

> File này giúp NotebookLM (và người đọc) **biết câu hỏi, kiến thức nằm ở file nào, mục nào**.
> Tạo tự động bằng `scripts/tao-ban-do-notebooklm.py`, đừng sửa tay. Sửa ngân hàng hoặc đề cương xong thì chạy lại script.
>
> **Hướng dẫn cho NotebookLM khi trả lời:**
> - Luôn dẫn **số câu gốc** ("câu N" trong `ngan-hang-cau-hoi.md`) và tên file nguồn.
> - Đáp án trắc nghiệm lấy đúng phương án có ✅. Không tự suy luận đáp án khác, kể cả khi bài giảng nói khác (xem các câu ⚡).
> - Câu tự luận chỉ có **đáp án gợi ý**; phần đánh ⚠️ là phần không có trong bài giảng.

## Thông tin môn

| | |
|---|---|
| Mã học phần | FDA.6.1.2.01.V |
| Học kỳ | 15/11 |
| Hình thức thi cuối kỳ | Trắc nghiệm trên giấy, 20 câu, 60 phút, mỗi câu 0,5 điểm |
| Tổng số câu trong ngân hàng | **221** |

## 1. Nguồn tải lên NotebookLM

Tạo **một notebook cho mỗi môn**, tải lên các file sau.

| File | Nội dung | Dùng khi hỏi |
|---|---|---|
| `ban-do-notebooklm.md` | Bản đồ này | Câu hỏi nằm ở đâu, chủ đề nào có câu nào |
| `ngan-hang-theo-chu-de.md` | 221 câu gom theo bài, chủ đề, mỗi chủ đề có dòng 🔑 Ghi nhớ | Học thuộc, ôn theo chủ đề, tạo quiz |
| `ngan-hang-cau-hoi.md` | Cùng 221 câu, xếp theo nguồn (đề thi, lần làm hệ thống) | Tra số câu gốc, nguồn của câu |
| `de-cuong.md` | Tóm tắt kiến thức theo bài, mức ⭐, mục 🎯 Đề hỏi gì | Giải thích kiến thức, vì sao đáp án đúng |
| `cach-hoc-thuoc.md` | Đề ra gì, bảng thuộc lòng, bẫy, cặp dễ nhầm, lịch học | Mẹo nhớ, bẫy đề, kế hoạch ôn |
| `README.md` | Thông tin môn, cách tính điểm, lịch học | Điểm, điều kiện thi, hình thức thi |
| `tai-lieu/00-de-cuong-chi-tiet-hoc-phan.pdf` | `tai-lieu/00-de-cuong-chi-tiet-hoc-phan.pdf` | Tài liệu gốc |
| `tai-lieu/00-du-lieu-thuc-hanh.zip` | Dữ liệu thực hành | Tài liệu gốc |
| `tai-lieu/00-tai-lieu-doc.pdf` | Tài liệu đọc (bản đầy đủ, v1.4) | Tài liệu gốc |
| `tai-lieu/bai-1-gioi-thieu-khoa-hoc-du-lieu.pdf` | bai-1-gioi-thieu-khoa-hoc-du-lieu.pdf | Tài liệu gốc |
| `tai-lieu/bai-2-gioi-thieu-python-b1.pdf` | bai-2-gioi-thieu-python-b1.pdf | Tài liệu gốc |
| `tai-lieu/bai-3-gioi-thieu-python-b2.pdf` | bai-3-gioi-thieu-python-b2.pdf | Tài liệu gốc |
| `tai-lieu/bai-4-thu-vien-pandas.pdf` | bai-4-thu-vien-pandas.pdf | Tài liệu gốc |
| `tai-lieu/bai-5-nhap-va-luu-tru-du-lieu.pdf` | bai-5-nhap-va-luu-tru-du-lieu.pdf | Tài liệu gốc |
| `tai-lieu/bai-6-lam-sach-va-chuan-bi-du-lieu.pdf` | bai-6-lam-sach-va-chuan-bi-du-lieu.pdf | Tài liệu gốc |
| `tai-lieu/bai-7-sap-xep-bien-doi-du-lieu.pdf` | bai-7-sap-xep-bien-doi-du-lieu.pdf | Tài liệu gốc |
| `tai-lieu/bai-8-truc-quan-hoa-du-lieu.pdf` | bai-8-truc-quan-hoa-du-lieu.pdf | Tài liệu gốc |
| `tai-lieu/bai-9-mo-hinh-hoc-may-co-giam-sat.pdf` | bai-9-mo-hinh-hoc-may-co-giam-sat.pdf | Tài liệu gốc |
| `tai-lieu/hinh` | hinh | Tài liệu gốc |

## 2. Quy ước đọc

- **Số câu:** trong `ngan-hang-cau-hoi.md`, "**Câu N.**" là **số câu gốc**. Trong `ngan-hang-theo-chu-de.md`, "**Câu k.** _(câu N)_" thì k chỉ là số thứ tự trong file chủ đề, **N mới là số câu gốc**.
- **Mã chủ đề** dạng `2.3` = Bài 2, chủ đề 3 trong `ngan-hang-theo-chu-de.md`.
- **Nguồn câu** ghi cuối đề, ví dụ _(Hệ thống — lần 3)_, _(Đề mẫu 2)_, _(Ôn tập Bài 1)_.

| Ký hiệu | Nghĩa |
|---|---|
| ✅ | Đáp án đúng (trắc nghiệm: đáp án hệ thống/đề thi; tự luận: đáp án gợi ý) |
| ⚡ | Câu có bẫy, hoặc hệ thống chấm khác bài giảng |
| ❌ | Câu từng làm sai |
| ⚠️ | Nội dung không có trong bài giảng, cần xác minh |
| 🔑 | Dòng Ghi nhớ đầu mỗi chủ đề |
| 💡 | Giải thích đáp án |
| 🎯 | Mục "Đề hỏi gì" trong đề cương |
| ⭐⭐⭐ / ⭐⭐ / ⭐ | Chắc chắn ra / hay ra / ít ra |

**Lưu ý về nguồn và cách đánh số bài** (chép từ đầu `de-cuong.md`):

> **Nguồn:** đề cương chi tiết học phần (mục 8 "Kế hoạch dạy học"), 9 file bài giảng trong [`tai-lieu/`](tai-lieu/README.md), [tài liệu đọc](tai-lieu/00-tai-lieu-doc.pdf) (viết tắt **TLĐ**) và [dữ liệu thực hành](tai-lieu/00-du-lieu-thuc-hanh.zip).
>
> **Mức độ ra thi:** ⭐⭐⭐ chắc chắn ra · ⭐⭐ hay ra · ⭐ ít ra. Cột **Nhớ/Hiểu/Vận dụng** theo ma trận đề thi (Phụ lục 1, xem [README.md](README.md)).
>
> **Mỗi bài có mục 🎯 "Đề hỏi gì"**, lấy từ câu ôn tập và trắc nghiệm hệ thống. Câu hỏi và đáp án nằm ở [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md).
>
> ⚡ là chỗ **đáp án hệ thống khác bài giảng** (làm trên hệ thống thì theo đáp án hệ thống). ⚠️ là chỗ **không có trong bài giảng/TLĐ** hoặc **bài giảng in sai/chưa khớp**.
>
> **Đối chiếu số bài.** Số bài dưới đây theo **đề cương chi tiết học phần** (giống ngân hàng câu hỏi). File slide và TLĐ đánh số khác (TLĐ chia 9 bài đúng theo 9 file slide, không có bài NumPy riêng):
>
> | Đề cương này | File slide (giảng viên) | Bài trong TLĐ |
> |---|---|---|
> | Bài 1. Giới thiệu KHDL | `bai-1` (ThS. Ngô Thái Hoà) | Bài 1 |
> | Bài 2. Python phần 1 | `bai-2` — Buổi 2 (M.Sc. Trần Quang Toàn) | Bài 2 |
> | Bài 3. Python phần 2 | `bai-3` — Buổi 3 (M.Sc. Trần Quang Toàn) | Bài 3 |
> | Bài 4. NumPy | **không có file riêng** ⚠️ | không có |
> | Bài 5. Pandas | `bai-4` — file ghi "Bài 2" (ThS. Phạm Tuấn Anh) | Bài 4 |
> | Bài 6. Nhập và lưu trữ dữ liệu | `bai-5` (ThS. Lê Duy Khánh) | Bài 5 |
> | Bài 7. Tiền xử lý dữ liệu | `bai-6` Làm sạch và chuẩn bị dữ liệu (TS. Trần Đức Minh) | Bài 6 |
> | Bài 8. Chuyển hoá và biến đổi dữ liệu | `bai-7` Sắp xếp và biến đổi dữ liệu (ThS. Nguyễn Thị Minh Trang) | Bài 7 |
> | Bài 9. Trực quan hoá dữ liệu | `bai-8` (ThS. Ngô Thái Hoà) | Bài 8 |
> | [Phụ lục — Học máy có giám sát](#phụ-lục-học-máy-có-giám-sát-ngoài-9-bài-chính-thức--) | `bai-9` (TS. Nguyễn Thị Kim Ngân) | Bài 9 |
>
> **Đề thi:** trắc nghiệm 20 câu. Câu "Vận dụng" thường cho một đoạn code ngắn và hỏi kết quả, nên phần code mẫu và **kết quả in ra** bên dưới là phần cần đọc kỹ nhất.

## 3. Các phần của `ngan-hang-cau-hoi.md`

| Phần | Câu gốc | Số câu |
|---|---|---|
| Trắc nghiệm hệ thống — LTTN 1 (Bài 1) | 1–10 | 10 |
| Trắc nghiệm hệ thống — LTTN 2 (Bài 2) | 11–20 | 10 |
| Trắc nghiệm hệ thống — LTTN 3 (Bài 3) | 21–30 | 10 |
| Trắc nghiệm hệ thống — LTTN 5 (Bài 5) | 31–40 | 10 |
| Trắc nghiệm hệ thống — LTTN 6 (Bài 6) | 41–50 | 10 |
| Trắc nghiệm hệ thống — LTTN 7 (Bài 7) | 51–60 | 10 |
| Trắc nghiệm hệ thống — LTTN 8 (Bài 8) | 61–70 | 10 |
| Trắc nghiệm hệ thống — LTTN 9 (Bài 9) | 71–80 | 10 |
| Trắc nghiệm hệ thống — LTTN 9b, ngoài đề cương chính thức (Học máy có giám sát) | 81–92 | 12 |
| Ôn tập tổng hợp — có đáp án hệ thống | 93–110 | 18 |
| Trắc nghiệm hệ thống — ôn tập Bài 1 và Bài 2 (có đáp án hệ thống) | 111–129 | 19 |
| Trắc nghiệm hệ thống — ôn tập vòng lặp, hàm số, dict, .iloc (chưa trả lời, tự giải) | 130–138 | 9 |
| Trắc nghiệm hệ thống — ôn tập Pandas Series/DataFrame (có đáp án hệ thống) | 139–147 | 9 |
| Trắc nghiệm hệ thống — ôn tập Bài 6 (đọc/xuất CSV) và Bài 7 (làm sạch dữ liệu, trùng lặp) (có đáp án hệ thống) | 148–167 | 20 |
| Trắc nghiệm hệ thống — ôn tập merge/concat/MultiIndex, trực quan hoá, học máy (logistic regression) (có đáp án hệ thống) | 168–195 | 28 |
| Ôn tập tổng hợp — có đáp án hệ thống (lần 2) | 196–208 | 13 |
| Trắc nghiệm hệ thống — ôn tập Bài 1/2/3/5 (chưa trả lời, tự giải) | 209–214 | 6 |
| Trắc nghiệm hệ thống — ôn tập Bài 5/6/7/8 (chưa trả lời, tự giải) | 215–221 | 7 |

## 4. Bản đồ chủ đề

Mỗi dòng là một chủ đề trong `ngan-hang-theo-chu-de.md`. Cột **Câu gốc** dùng để tìm câu trong `ngan-hang-cau-hoi.md`; tìm một số câu trong cột này để biết câu đó thuộc chủ đề nào.

### Bài 1 — Giới thiệu về khoa học dữ liệu và ứng dụng (23 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 1.1 | Các loại phân tích dữ liệu | 4 | 2, 6, 118–119 | — |  |
| 1.2 | Vai trò của dữ liệu và quy trình khoa học dữ liệu | 14 | 1, 3–4, 7, 9, 110–111, 113–117, 120, 210 | — |  |
| 1.3 | Vai trò nghề nghiệp trong khoa học dữ liệu | 5 | 5, 8, 10, 112, 209 | — |  |

### Bài 2 — Ngôn ngữ lập trình Python, phần 1 (23 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 2.1 | Biến và quy tắc đặt tên | 4 | 15, 17, 20, 211 | — |  |
| 2.2 | List — kiểu tuần tự có thể thay đổi | 7 | 13, 16, 94, 98, 121, 125–126 | — |  |
| 2.3 | Tuple — kiểu tuần tự bất biến | 4 | 11–12, 14, 18 | — | không sửa được phần tử |
| 2.4 | Chuỗi (string) và slicing | 3 | 19, 123, 127 | — |  |
| 2.5 | Kiểu số và toán tử so sánh | 4 | 96, 122, 124, 129 | — | giá trị |
| 2.6 | Tập hợp (set) | 1 | 128 | — |  |

### Bài 3 — Ngôn ngữ lập trình Python, phần 2 (27 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 3.1 | Cấu trúc điều kiện if / elif / else | 2 | 23, 202 | — | thụt lề (indentation) · sai về thụt lề |
| 3.2 | Vòng lặp for và while | 8 | 22, 25, 29, 130–133, 204 | — | không biết trước · biết trước |
| 3.3 | Hàm số (def, return) | 8 | 26–27, 93, 136–138, 203, 212 | — |  |
| 3.4 | Từ điển (dict) | 8 | 21, 28, 30, 134, 196–197, 207, 213 | — | thêm mới |
| 3.5 | Chỉ mục DataFrame — loc vs iloc | 1 | 24 | — | nhãn · vị trí số nguyên |

### Bài 5 — Thư viện Pandas (30 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 5.1 | DataFrame và Series — cấu trúc cơ bản | 7 | 34–35, 39, 139, 142, 146–147 | — | đều có thể có tên |
| 5.2 | Chọn cột, chọn hàng theo vị trí/nhãn — .loc và .iloc | 15 | 31, 36–37, 40, 105, 108–109, 135, 141, 143, 145, 199, 205, 208, 214 | — | list lồng trong `[]` · vị trí số nguyên, đếm từ 0 · báo lỗi `IndexError` · tên/nhãn |
| 5.3 | Thống kê tóm tắt và lọc điều kiện (boolean) | 6 | 32–33, 38, 144, 206, 216 | — | Series kiểu bool |
| 5.4 | Thêm/gán cột mới | 2 | 99, 140 | — |  |

### Bài 6 — Nhập và lưu trữ dữ liệu (27 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 6.1 | Đọc CSV: header, names, index_col | 9 | 41, 43–44, 48, 150, 153–155, 217 | — | dòng đầu tiên |
| 6.2 | Đọc Excel: ExcelFile, sheet_name, openpyxl | 5 | 42, 46, 50, 100, 198 | — |  |
| 6.3 | Xử lý dữ liệu khi đọc: chuyển kiểu, dòng thừa, lỗi parse | 8 | 45, 47, 49, 149, 151–152, 156–157 | — |  |
| 6.4 | Xuất dữ liệu: to_csv(), to_excel() | 5 | 101, 103–104, 148, 215 | — |  |

### Bài 7 — Tiền xử lý dữ liệu (24 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 7.1 | Giá trị thiếu: biểu diễn và phát hiện | 6 | 52, 54, 60, 106, 159, 166 | — |  |
| 7.2 | Chiến lược xử lý giá trị thiếu | 12 | 51, 55, 57, 59, 107, 160–164, 167, 219 | — | loại bỏ cột · Mode imputation · phân tích nguyên nhân trước · hàng |
| 7.3 | Chuẩn hoá dữ liệu và biến ít biến thiên | 3 | 53, 56, 58 | — | đưa dữ liệu về cùng thang đo · [-3, 3] · loại bỏ |
| 7.4 | Dữ liệu trùng lặp (duplicate data) | 3 | 158, 165, 218 | — | không phải |

### Bài 8 — Chuyển hoá và biến đổi dữ liệu (24 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 8.1 | Kết hợp DataFrame: merge() và concat() | 10 | 61–63, 69, 97, 170–171, 174–175, 177 | — | theo khoá chung · theo trục · toàn bộ hàng của bảng bên phải |
| 8.2 | MultiIndex và set_index() | 7 | 64–66, 95, 168, 172, 220 | — | nhiều cấp chỉ số · cả trục hàng (index) và trục cột (columns) |
| 8.3 | Định dạng rộng/dài: pivot() và melt() | 6 | 67–68, 70, 169, 176, 201 | — | dài (long) sang rộng (wide) · rộng sang dài · wide · long |
| 8.4 | Nhóm dữ liệu: groupby() | 1 | 173 | — |  |

### Bài 9 — Trực quan hoá dữ liệu (23 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 9.1 | Mục tiêu và nguyên tắc trực quan hoá | 10 | 71, 78, 80, 102, 178, 180, 184, 187, 200, 221 | — | phát hiện xu hướng, mẫu lặp và điểm bất thường · mục tiêu trình bày · Trung thực (Truthful) |
| 9.2 | Các loại biểu đồ cơ bản | 11 | 73–77, 79, 179, 181–183, 186 | — | Histogram · Scatter plot · Heatmap · `plt.barh()` |
| 9.3 | Cú pháp Matplotlib cơ bản | 2 | 72, 185 | — |  |

### Ngoài 9 bài chính thức — Học máy có giám sát (20 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| ML.1 | Khái niệm cơ bản học máy | 14 | 86–92, 188–190, 192–195 | — | Học có giám sát (Supervised Learning) · Học không có giám sát (Unsupervised Learning) · Label · tập huấn luyện · Hồi quy tuyến tính (Linear Regression) · liên tục · ngưỡng phân loại |
| ML.2 | Đánh giá mô hình phân loại: ma trận nhầm lẫn, Precision/Recall | 3 | 81–82, 85 | — | Precision · Recall |
| ML.3 | Đánh giá mô hình hồi quy: R², RMSE | 3 | 83–84, 191 | — | RMSE · thấp |

## 5. Mục lục `de-cuong.md` (Đề cương)

- Bài 1: Giới thiệu về khoa học dữ liệu và ứng dụng — ⭐⭐
  - Tóm tắt
  - Ba trụ cột của KHDL
  - Đặc thù của KHDL trong kinh tế và kinh doanh
  - Ứng dụng theo lĩnh vực
  - Quy trình CRISP-DM (6 giai đoạn, có tính chu kỳ)
  - Bốn loại phân tích
  - Trực quan hoá và truyền đạt kết quả
  - Câu ôn tập cuối slide (đáp án của slide)
  - 🎯 Đề hỏi gì
- Bài 2: Ngôn ngữ lập trình Python — Phần 1 — ⭐⭐
  - Python và Google Colab
  - Biến và quy tắc đặt tên
  - Các kiểu dữ liệu cơ bản
  - Toán tử số học
  - Chuỗi, logic, so sánh, ép kiểu
  - Cấu trúc dữ liệu tuần tự: list, tuple, set
  - Câu ôn tập cuối slide (đáp án của slide)
  - 🎯 Đề hỏi gì
- Bài 3: Ngôn ngữ lập trình Python — Phần 2 — ⭐⭐⭐
  - Phương thức chuỗi
  - f-string
  - Từ điển (dict)
  - Câu lệnh điều kiện if / elif / else
  - Vòng lặp for và while
  - Hàm (def, return)
  - Câu ôn tập cuối slide (đáp án của slide)
  - 🎯 Đề hỏi gì
- Bài 4: Thư viện NumPy — ⭐⭐
  - Những gì về NumPy có trong các bài khác
  - 🎯 Đề hỏi gì
- Bài 5: Thư viện Pandas — ⭐⭐⭐
  - Giới thiệu
  - Series và DataFrame
  - Khám phá dữ liệu cơ bản
  - Công thức các đại lượng của describe()
  - Truy xuất dữ liệu
  - Lọc dữ liệu bằng "mặt nạ"
  - 🎯 Đề hỏi gì
- Bài 6: Nhập và lưu trữ dữ liệu — ⭐⭐
  - CSV (Comma-Separated Values)
  - Đọc CSV: `pd.read_csv()`
  - Xuất CSV: `to_csv()`
  - Excel và CSV
  - Đọc và xuất Excel
  - Xử lý sự cố khi nhập dữ liệu
  - Bộ quy tắc vàng (sơ đồ tổng kết slide)
  - 🎯 Đề hỏi gì
- Bài 7: Tiền xử lý dữ liệu — ⭐⭐⭐
  - Dữ liệu thiếu (missing data)
  - Phát hiện dữ liệu thiếu
  - Xử lý dữ liệu thiếu
  - Dữ liệu trùng lặp (duplicate data)
  - Chuẩn hoá dữ liệu (Normalization / Standardization)
  - Bài tập cuối slide (tóm tắt yêu cầu)
  - 🎯 Đề hỏi gì
- Bài 8: Chuyển hoá và biến đổi dữ liệu — ⭐⭐
  - Chỉ số phân cấp (MultiIndex / hierarchical indexing)
  - Kết hợp dữ liệu: `pd.merge()` và `pd.concat()`
  - Xoay trục: `stack()`, `unstack()`, `pivot()`, `melt()`
  - Bài tập cuối slide
  - 🎯 Đề hỏi gì
- Bài 9: Trực quan hoá dữ liệu — ⭐⭐⭐
  - Vai trò và định nghĩa
  - Thiết lập chung (notebook thực hành)
  - Sáu loại biểu đồ cơ bản
  - Chọn biểu đồ phù hợp
  - Nguyên tắc vẽ biểu đồ
  - Diễn giải và kể chuyện bằng dữ liệu
  - 🎯 Đề hỏi gì
- Phụ lục: Học máy có giám sát (ngoài 9 bài chính thức) — ⭐⭐
  - Khái niệm cơ bản
  - Học có giám sát: hồi quy và phân lớp
  - Hồi quy tuyến tính (Linear Regression)
  - Đánh giá mô hình hồi quy
  - Hồi quy Logistic (Logistic Regression)
  - Đánh giá mô hình phân lớp
  - 🎯 Đề hỏi gì

## 6. Mục lục `cach-hoc-thuoc.md` (Cách học thuộc)

- 1. Đề thi ra gì và ưu tiên học
- 2. Cách học thuộc
  - Học theo chủ đề, không học theo số thứ tự
  - Mỗi chủ đề làm 3 bước
  - Môn lập trình: chạy thử code, không chỉ đọc
  - Nhớ đáp án bằng từ khóa, không nhớ chữ cái
- 3. Khung trả lời tự luận
- 4. Bảng phải thuộc lòng
- 5. Quy luật đáp án và bẫy hệ thống
- 6. Những cặp dễ nhầm
- 7. Lịch học thuộc

## 7. Câu hỏi mẫu nên hỏi NotebookLM

- "Câu 2 đáp án là gì, vì sao là bẫy? Giải thích theo đề cương."
- "Tạo quiz 10 câu từ chủ đề 1.1, chỉ dùng câu có sẵn trong ngân hàng, giữ nguyên đáp án ✅."
- "Liệt kê tất cả câu ⚡ của Bài 2 kèm đáp án và lý do là bẫy."
- "Đọc dòng 🔑 Ghi nhớ của mọi chủ đề Bài 1 rồi tóm tắt thành 10 ý."
- "Những cặp khái niệm nào dễ nhầm? Lấy từ cach-hoc-thuoc.md."
- "Tạo Audio Overview ôn Bài 3, nhấn mạnh các câu ⚡."
