# Bản đồ tra cứu cho NotebookLM — Nguyên lý kế toán (Accounting Principles)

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
| Mã học phần | TXKTKE01 |
| Học kỳ | 15/11 |
| Hình thức thi cuối kỳ | Trắc nghiệm kết hợp tự luận. Thời gian làm bài: 90 phút. Theo đề thi mẫu: Phần I trắc nghiệm 10 câu (4đ), Phần II Đúng/Sai có giải thích 2 nhận định (2đ), Phần III bài tập tổng hợp — xác định KQKD, lập bút toán kết chuyển, lập BCĐKT (4đ) |
| Tổng số câu trong ngân hàng | **235** |

## 1. Nguồn tải lên NotebookLM

Tạo **một notebook cho mỗi môn**, tải lên các file sau.

| File | Nội dung | Dùng khi hỏi |
|---|---|---|
| `ban-do-notebooklm.md` | Bản đồ này | Câu hỏi nằm ở đâu, chủ đề nào có câu nào |
| `ngan-hang-theo-chu-de.md` | 235 câu gom theo bài, chủ đề, mỗi chủ đề có dòng 🔑 Ghi nhớ | Học thuộc, ôn theo chủ đề, tạo quiz |
| `ngan-hang-cau-hoi.md` | Cùng 235 câu, xếp theo nguồn (đề thi, lần làm hệ thống) | Tra số câu gốc, nguồn của câu |
| `de-cuong.md` | Tóm tắt kiến thức theo bài, mức ⭐, mục 🎯 Đề hỏi gì | Giải thích kiến thức, vì sao đáp án đúng |
| `cach-hoc-thuoc.md` | Đề ra gì, bảng thuộc lòng, bẫy, cặp dễ nhầm, lịch học | Mẹo nhớ, bẫy đề, kế hoạch ôn |
| `README.md` | Thông tin môn, cách tính điểm, lịch học | Điểm, điều kiện thi, hình thức thi |
| `de-thi-that.md` | Đề thi thật: nhận xét đề, đáp án từng mã đề, trỏ về số câu ngân hàng | Luyện đề, đáp án câu X của mã đề Y |
| `tai-lieu/00-chuong-trinh-day-hoc-txktke01.docx` | tai-lieu/00-chuong-trinh-day-hoc-txktke01.docx | Tài liệu gốc. Nếu NotebookLM không nhận .docx thì mở bằng Google Docs rồi thêm từ Drive |
| `tai-lieu/00-dap-an-de-thi-that-2026-06-13-ma-125-3.pdf` | 125.3 | Tài liệu gốc |
| `tai-lieu/00-dap-an-de-thi-that-2026-06-13-ma-125-4.pdf` | 125.4 | Tài liệu gốc |
| `tai-lieu/00-dap-an-de-thi-that-2026-06-13-ma-125-5.pdf` | 125.5 | Tài liệu gốc |
| `tai-lieu/00-dap-an-de-thi-that-2026-06-13-ma-125-6.pdf` | 125.6 | Tài liệu gốc |
| `tai-lieu/00-de-cuong-chi-tiet-ktke1101-doi-chieu.pdf` | Đề cương chi tiết KTKE1101 — đối chiếu phạm vi, khác mã học phần | Tài liệu gốc |
| `tai-lieu/00-de-thi-mau-tu-xa.pdf` | đề thi mẫu | Tài liệu gốc |
| `tai-lieu/bai-1-tong-quan-ve-ke-toan.pdf` | Bài 1 — Tổng quan về kế toán | Tài liệu gốc |
| `tai-lieu/bai-2-ghi-nhan-trong-he-thong-ke-toan.pdf` | Bài 2 — Ghi nhận trong hệ thống kế toán | Tài liệu gốc |
| `tai-lieu/bai-3-ke-toan-doanh-thu-chi-phi.pdf` | Bài 3 — Kế toán doanh thu, chi phí và xác định kết quả kinh doanh | Tài liệu gốc |
| `tai-lieu/bai-4-ke-toan-tai-san.pdf` | Bài 4 — Kế toán tài sản | Tài liệu gốc |
| `tai-lieu/bai-5-ke-toan-no-phai-tra-von-chu-so-huu.pdf` | Bài 5 — Kế toán nợ phải trả và vốn chủ sở hữu | Tài liệu gốc |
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

> **Nguồn:** bài giảng trong [`tai-lieu/`](tai-lieu/README.md) — 5 bài, mỗi bài là một chương (Chương 1-5); đề thi mẫu [00-de-thi-mau-tu-xa.pdf](tai-lieu/00-de-thi-mau-tu-xa.pdf). Sơ đồ trong bài giảng được vẽ lại bằng matplotlib, script ở [tai-lieu/hinh/ve.py](tai-lieu/hinh/ve.py).
>
> **Mức độ ra thi:** ⭐⭐⭐ chắc chắn ra · ⭐⭐ hay ra · ⭐ ít ra. Mức ⭐ ước lượng theo số câu LTTN của từng bài trong [ngân hàng 215 câu](ngan-hang-cau-hoi.md) và theo đề thi mẫu (chưa có đề thi thật).
>
> **Mỗi bài có mục 🎯 "Đề hỏi gì"** tóm tắt dạng câu của đề thi mẫu, LTTN hệ thống và câu ôn tập cuối bài. Câu hỏi và đáp án đầy đủ ở [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md).
>
> **Đề thi cuối kỳ (theo đề thi mẫu, 90 phút):** Phần I — 10 câu trắc nghiệm (4 điểm); Phần II — 2 nhận định Đúng/Sai có giải thích (2 điểm); Phần III — bài tập tổng hợp (4 điểm): từ bảng số phát sinh các tài khoản, **xác định kết quả kinh doanh, lập bút toán kết chuyển, lập Bảng cân đối kế toán** (xem [mục 3.6](#36-bài-tập-tổng-hợp-phần-iii-đề-thi-xác-định-kqkd-kết-chuyển-lập-bảng-cân-đối-kế-toán)). **Đề thi thật 13/6/2026** ([de-thi-that.md](de-thi-that.md)) chia điểm khác: Phần I 10 câu trắc nghiệm 2 điểm, Phần II 6 nhận định Đúng/Sai 3 điểm, Phần III bài tập 5 điểm (bảng số dư thiếu X, ghi bổ sung nghiệp vụ bỏ sót, lập Bảng cân đối kế toán).
>
> ⚠️ = ý suy luận ngoài bài giảng hoặc chỗ bài giảng có số liệu/ghi chép mâu thuẫn, cần đối chiếu.

## 3. Các phần của `ngan-hang-cau-hoi.md`

| Phần | Câu gốc | Số câu |
|---|---|---|
| Luyện tập trắc nghiệm — lần 1 | 1–20 | 20 |
| Luyện tập trắc nghiệm — lần 2 | 21–35 | 15 |
| Luyện tập trắc nghiệm — lần 1 (Bài 2) | 36–55 | 20 |
| Luyện tập trắc nghiệm — lần 2 (Bài 2) | 56–75 | 20 |
| Luyện tập trắc nghiệm — lần 3 (Bài 2) | 76–77 | 2 |
| Luyện tập trắc nghiệm — lần 1 (Bài 3) | 78–97 | 20 |
| Luyện tập trắc nghiệm — lần 2 (Bài 3) | 98–117 | 20 |
| Luyện tập trắc nghiệm — lần 3 (Bài 3) | 118–122 | 5 |
| Luyện tập trắc nghiệm — lần 1 (Bài 4) | 123–142 | 20 |
| Luyện tập trắc nghiệm — lần 2 (Bài 4) | 143–162 | 20 |
| Luyện tập trắc nghiệm — lần 3 (Bài 4) | 163–166 | 4 |
| Luyện tập trắc nghiệm — lần 1 (Bài 5) | 167–186 | 20 |
| Luyện tập trắc nghiệm — lần 2 (Bài 5) | 187–198 | 12 |
| Đề thi mẫu hệ từ xa — Phần I trắc nghiệm (Đề số 1 và 2) | 199–207 | 9 |
| Đề thi mẫu từ xa — Phần II: Đúng/Sai | 208–211 | 4 |
| Đề thi mẫu từ xa — Phần III: Bài tập tổng hợp | 212–212 | 1 |
| Ôn tập tổng hợp — câu mới (lần 2) | 213–214 | 2 |
| Ôn tập tổng hợp — câu mới (lần 3) | 215–215 | 1 |
| Đề thi thật 13/6/2026 — mã đề 125.3 | 216–222 | 7 |
| Đề thi thật 13/6/2026 — mã đề 125.4 | 223–228 | 6 |
| Đề thi thật 13/6/2026 — mã đề 125.5 | 229–232 | 4 |
| Đề thi thật 13/6/2026 — mã đề 125.6 | 233–235 | 3 |

## 4. Bản đồ chủ đề

Mỗi dòng là một chủ đề trong `ngan-hang-theo-chu-de.md`. Cột **Câu gốc** dùng để tìm câu trong `ngan-hang-cau-hoi.md`; tìm một số câu trong cột này để biết câu đó thuộc chủ đề nào.

### Bài 1 — Tổng quan về kế toán (38 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 1.1 | Bản chất kế toán, đối tượng sử dụng thông tin, các loại kế toán | 7 | 10–11, 15, 19, 21, 24, 35 | 11 | bên trong · bên ngoài |
| 1.2 | Báo cáo tài chính và các yếu tố (tài sản, nợ phải trả, VCSH, doanh thu, chi phí) | 23 | 2–3, 5–9, 12, 14, 16–17, 20, 22, 25–26, 28, 30–31, 33–34, 199, 208–209 | — | tại một thời điểm |
| 1.3 | Nguyên tắc kế toán và chuẩn mực kế toán | 8 | 1, 4, 13, 18, 23, 27, 29, 32 | — | trọng yếu · nguyên tắc trọng yếu |

### Bài 2 — Ghi nhận trong hệ thống kế toán (46 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 2.1 | Phân tích nghiệp vụ bằng phương trình kế toán — ảnh hưởng tới Tài sản/Nguồn vốn | 12 | 36, 42–43, 47, 51, 59–60, 65–68, 73 | — | cùng một bên · tổng bên đó không đổi |
| 2.2 | Tài khoản kế toán và ghi sổ kép — Nợ/Có, xác định nội dung định khoản | 24 | 38–41, 44–46, 48–49, 54–56, 58, 61–64, 69, 71–72, 74, 76, 210, 213 | — | giảm một khoản mục · "thanh toán/trả bằng [phương thức]" |
| 2.3 | Sổ nhật ký, sổ cái, bảng cân đối thử | 10 | 37, 50, 52–53, 57, 70, 75, 77, 215, 233 | — |  |

### Bài 3 — Kế toán doanh thu, chi phí và xác định kết quả kinh doanh (55 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 3.1 | Doanh thu — khái niệm, ghi nhận, đo lường, các khoản giảm trừ và doanh thu nhận trước | 33 | 78–79, 81, 83–84, 87–94, 96, 99, 101, 104–106, 108–109, 111–115, 119, 121–122, 204, 206, 211, 221 | — |  |
| 3.2 | Chi phí, giá vốn hàng bán và kế toán hàng tồn kho | 14 | 80, 82, 85–86, 95, 97–98, 100, 102–103, 117–118, 120, 227 | — |  |
| 3.3 | Xác định kết quả kinh doanh — kết chuyển doanh thu, chi phí, lãi/lỗ | 8 | 107, 110, 116, 212, 222, 228, 232, 235 | — |  |

### Bài 4 — Kế toán tài sản (56 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 4.1 | Tài sản cố định — nguyên giá, khấu hao, sửa chữa/nâng cấp, thanh lý | 36 | 123–125, 127–132, 134, 136, 138–142, 147–148, 151, 153–160, 162, 164–166, 205, 207, 216, 229, 234 | — |  |
| 4.2 | Hàng tồn kho — phương pháp theo dõi, tính giá xuất/nhập kho, hàng gửi bán | 20 | 126, 133, 135, 137, 143–146, 149–150, 152, 161, 163, 200–202, 218, 223–224, 226 | — | theo dõi · nhỏ hơn |

### Bài 5 — Kế toán nợ phải trả và vốn chủ sở hữu (40 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 5.1 | Nợ phải trả — phân loại, nguyên tắc ghi nhận, lãi vay phải trả, thuế TNDN phải nộp | 28 | 168, 170–174, 176, 178–179, 181–182, 184–185, 188–193, 196–198, 203, 214, 219–220, 230–231 | — |  |
| 5.2 | Vốn chủ sở hữu — vốn góp, rút vốn, cổ phiếu quỹ, phát hành cổ phiếu, các quỹ | 12 | 167, 169, 175, 177, 180, 183, 186–187, 194–195, 217, 225 | — |  |

## 5. Mục lục `de-cuong.md` (Đề cương)

- Bài 1: Tổng quan về kế toán
  - 1.1. Bản chất và vai trò của kế toán
  - 1.2. Hệ thống báo cáo tài chính
  - 1.3. Các yếu tố trên báo cáo tài chính
  - 1.4. Phương trình kế toán
  - 1.5. Nguyên tắc kế toán và chuẩn mực
  - Khái niệm / con số cần thuộc
  - 🎯 Đề hỏi gì
- Bài 2: Ghi nhận trong hệ thống kế toán
  - 2.1. Quy trình kế toán và phân tích nghiệp vụ bằng phương trình kế toán
  - 2.2. Tài khoản kế toán và phương pháp ghi sổ kép
  - 2.3. Sổ nhật ký, sổ cái, bảng cân đối thử
  - 2.4. Tổng hợp ảnh hưởng của nghiệp vụ tới các báo cáo tài chính
  - Khái niệm / con số cần thuộc
  - 🎯 Đề hỏi gì
- Bài 3: Kế toán doanh thu, chi phí và xác định kết quả kinh doanh
  - 3.1. Doanh thu: khái niệm, phân loại
  - 3.2. Đo lường và ghi nhận doanh thu
  - 3.3. Phương pháp kế toán doanh thu
  - 3.4. Chi phí: khái niệm, phân loại, ghi nhận
  - 3.5. Xác định kết quả kinh doanh
  - 3.6. Bài tập tổng hợp (Phần III đề thi): xác định KQKD, kết chuyển, lập Bảng cân đối kế toán
  - 3.7. Trình bày trên báo cáo tài chính
  - Khái niệm / con số cần thuộc
  - 🎯 Đề hỏi gì
- Bài 4: Kế toán tài sản
  - 4.1. Tài sản ngắn hạn và kế toán tiền, công nợ phải thu
  - 4.2. Kế toán hàng tồn kho
  - 4.3. Tài sản cố định hữu hình — ghi nhận, nguyên giá
  - 4.4. Khấu hao TSCĐ
  - 4.5. Thanh lý, nhượng bán TSCĐ hữu hình
  - Khái niệm / con số cần thuộc
  - 🎯 Đề hỏi gì
- Bài 5: Kế toán nợ phải trả và vốn chủ sở hữu
  - 5.1. Nợ phải trả: khái niệm, phân loại, nguyên tắc
  - 5.2. Kế toán nợ phải trả ngắn hạn
  - 5.3. Kế toán vốn chủ sở hữu
  - Khái niệm / con số cần thuộc
  - 🎯 Đề hỏi gì

## 6. Mục lục `cach-hoc-thuoc.md` (Cách học thuộc)

- 1. Đề thi ra gì và ưu tiên học
- 2. Cách học thuộc
  - Học theo chủ đề, không học theo số thứ tự
  - Mỗi chủ đề làm 3 bước
  - Nhớ đáp án bằng từ khóa, không nhớ chữ cái
  - Kế toán — luyện định khoản
- 3. Khung trả lời tự luận
  - Câu Đúng/Sai có giải thích
  - Bài tập định khoản / tính toán
- 4. Bảng phải thuộc lòng
- 5. Quy luật đáp án và bẫy hệ thống
- 6. Những cặp dễ nhầm
- 7. Lịch học thuộc

## 7. Câu hỏi mẫu nên hỏi NotebookLM

- "Câu 11 đáp án là gì, vì sao là bẫy? Giải thích theo đề cương."
- "Tạo quiz 10 câu từ chủ đề 1.1, chỉ dùng câu có sẵn trong ngân hàng, giữ nguyên đáp án ✅."
- "Liệt kê tất cả câu ⚡ của Bài 2 kèm đáp án và lý do là bẫy."
- "Đọc dòng 🔑 Ghi nhớ của mọi chủ đề Bài 1 rồi tóm tắt thành 10 ý."
- "Những cặp khái niệm nào dễ nhầm? Lấy từ cach-hoc-thuoc.md."
- "Tạo Audio Overview ôn Bài 3, nhấn mạnh các câu ⚡."
