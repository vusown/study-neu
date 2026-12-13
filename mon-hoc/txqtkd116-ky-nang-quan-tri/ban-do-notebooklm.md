# Bản đồ tra cứu cho NotebookLM — Kỹ năng quản trị (Management Skills)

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
| Mã học phần | **TXQTKD116** (CTDH, hệ từ xa). Đề cương chi tiết ghi **QTKD1130** |
| Học kỳ | 06/09 |
| Hình thức thi cuối kỳ | Thi trên giấy, **90 phút**. CTDH ghi **trắc nghiệm 5 điểm + tự luận và bài tập 5 điểm**. Đề thi mẫu có 4 câu tự luận (1 + 3 + 3 + 3 điểm). **Cần xác minh** cấu trúc đề thật |
| Tổng số câu trong ngân hàng | **270** |

## 1. Nguồn tải lên NotebookLM

Tạo **một notebook cho mỗi môn**, tải lên các file sau.

| File | Nội dung | Dùng khi hỏi |
|---|---|---|
| `ban-do-notebooklm.md` | Bản đồ này | Câu hỏi nằm ở đâu, chủ đề nào có câu nào |
| `ngan-hang-theo-chu-de.md` | 270 câu gom theo bài, chủ đề, mỗi chủ đề có dòng 🔑 Ghi nhớ | Học thuộc, ôn theo chủ đề, tạo quiz |
| `ngan-hang-cau-hoi.md` | Cùng 270 câu, xếp theo nguồn (đề thi, lần làm hệ thống) | Tra số câu gốc, nguồn của câu |
| `de-cuong.md` | Tóm tắt kiến thức theo bài, mức ⭐, mục 🎯 Đề hỏi gì | Giải thích kiến thức, vì sao đáp án đúng |
| `cach-hoc-thuoc.md` | Đề ra gì, bảng thuộc lòng, bẫy, cặp dễ nhầm, lịch học | Mẹo nhớ, bẫy đề, kế hoạch ôn |
| `README.md` | Thông tin môn, cách tính điểm, lịch học | Điểm, điều kiện thi, hình thức thi |
| `de-thi-mau.md` | Giải đề thi mẫu: từng đề theo đúng thứ tự câu, kèm bài làm mẫu | Luyện đề mẫu, đáp án câu X của đề mẫu Y |
| `tai-lieu/00-chuong-trinh-day-hoc.docx` | Chương trình dạy học | Tài liệu gốc. Nếu NotebookLM không nhận .docx thì mở bằng Google Docs rồi thêm từ Drive |
| `tai-lieu/00-de-cuong-chi-tiet-hoc-phan.pdf` | Đề cương chi tiết học phần | Tài liệu gốc |
| `tai-lieu/00-de-thi-mau.docx` | Đề thi mẫu | Tài liệu gốc. Nếu NotebookLM không nhận .docx thì mở bằng Google Docs rồi thêm từ Drive |
| `tai-lieu/bai-1-tong-quan-ky-nang-quan-tri-slide.pdf` | Bài 1 — Tổng quan về kỹ năng quản trị — slide | Tài liệu gốc |
| `tai-lieu/bai-1-tong-quan-ky-nang-quan-tri.pdf` | Bài 1 — Tổng quan về kỹ năng quản trị | Tài liệu gốc |
| `tai-lieu/bai-2-ky-nang-quan-ly-thoi-gian-slide.pdf` | Bài 2 — Kỹ năng quản lý thời gian — slide | Tài liệu gốc |
| `tai-lieu/bai-2-ky-nang-quan-ly-thoi-gian.pdf` | Bài 2 — Kỹ năng quản lý thời gian | Tài liệu gốc |
| `tai-lieu/bai-3-ky-nang-dam-phan-slide.pdf` | Bài 3 — Kỹ năng đàm phán — slide | Tài liệu gốc |
| `tai-lieu/bai-3-ky-nang-dam-phan.pdf` | Bài 3 — Kỹ năng đàm phán | Tài liệu gốc |
| `tai-lieu/bai-4-ky-nang-ra-quyet-dinh-giai-quyet-van-de-slide.pdf` | Bài 4 — Kỹ năng ra quyết định và giải quyết vấn đề — slide | Tài liệu gốc |
| `tai-lieu/bai-4-ky-nang-ra-quyet-dinh-giai-quyet-van-de.pdf` | Bài 4 — Kỹ năng ra quyết định và giải quyết vấn đề | Tài liệu gốc |
| `tai-lieu/bai-5-ky-nang-lap-ke-hoach-kinh-doanh.pdf` | Bài 5 — Kỹ năng lập kế hoạch kinh doanh (scan) | Tài liệu gốc. Bản scan, NotebookLM có thể đọc sót chữ |
| `tai-lieu/bai-6-ky-nang-thiet-ke-yeu-to-thuong-hieu.pdf` | Bài 6 — Kỹ năng thiết kế các yếu tố thương hiệu (scan) | Tài liệu gốc. Bản scan, NotebookLM có thể đọc sót chữ |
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

> **Nguồn:** bài giảng chữ và slide Bài 1–6 trong [`tai-lieu/`](tai-lieu/README.md), đã đối chiếu lại từng bài (12/2026). Ý chỉ có trên slide ghi "(slide)". Ý lấy từ đáp án trắc nghiệm hệ thống mà bài giảng không có ghi "(hệ thống)". ⚠️ là ý bài giảng không nói thẳng, phải tự lập luận.
>
> **Cách đọc file này:** mỗi bài mở đầu bằng 🎯 **Đề hỏi gì**, sau đó là **nội dung cần đọc** viết liền mạch theo đúng thứ tự cần dùng khi làm bài, cuối bài là **trắc nghiệm cần nhớ**. Câu hỏi và đáp án đầy đủ: [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md). Bài làm mẫu cho 4 đề: [de-thi-mau.md](de-thi-mau.md).
>
> ⚡ là chỗ **đáp án hệ thống khác bài giảng**. Làm trên hệ thống thì theo hệ thống; thi giấy thì viết theo bài giảng.

## 3. Các phần của `ngan-hang-cau-hoi.md`

| Phần | Câu gốc | Số câu |
|---|---|---|
| Đề thi mẫu (4 đề, tự luận) | 1–23 | 23 |
| Bài 1 — Câu hỏi trong bài giảng và slide | 24–36 | 13 |
| Bài 2 — Câu hỏi trong bài giảng và slide | 37–57 | 21 |
| Bài 3 — Câu hỏi trong bài giảng và slide | 58–87 | 30 |
| Bài 4 — Câu hỏi trong bài giảng | 88–100 | 13 |
| Bài 5 — Câu hỏi trong bài giảng | 101–113 | 13 |
| Bài 6 — Câu hỏi trong bài giảng | 114–126 | 13 |
| Trắc nghiệm hệ thống — lần 1 | 127–155 | 29 |
| Trắc nghiệm hệ thống — lần 2 | 156–182 | 27 |
| Trắc nghiệm hệ thống — lần 3 | 183–208 | 26 |
| Trắc nghiệm hệ thống — lần 4 | 209–237 | 29 |
| Trắc nghiệm hệ thống — lần 5 | 238–262 | 25 |
| Trắc nghiệm hệ thống — lần 6 | 263–270 | 8 |

## 4. Bản đồ chủ đề

Mỗi dòng là một chủ đề trong `ngan-hang-theo-chu-de.md`. Cột **Câu gốc** dùng để tìm câu trong `ngan-hang-cau-hoi.md`; tìm một số câu trong cột này để biết câu đó thuộc chủ đề nào.

### Bài 1 — Tổng quan về kỹ năng quản trị (59 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 1.1 | Nhà quản trị và cấp quản trị | 13 | 28–30, 33, 154–155, 157, 167, 179, 227–228, 230, 238 | 29, 157, 228 | cao · chiến lược · trung gian · quản đốc phân xưởng · chiến thuật · cơ sở · đốc công · tác nghiệp · nghề lãnh đạo doanh nghiệp · nghề ra quyết định · có thể là chủ doanh nghiệp · người tư vấn, tham mưu |
| 1.2 | Vai trò của nhà quản trị (Mintzberg) | 8 | 26, 158, 169, 193, 206, 224, 229, 235 | 158, 235 | 10 vai trò, 3 nhóm |
| 1.3 | Kỹ năng quản trị theo cấp (Katz) | 25 | 1–2, 7–8, 14–15, 19, 24–25, 27, 32, 34, 136, 148, 159–160, 185, 205, 207, 240, 252, 257, 260, 263, 270 | 34, 257, 270 | chuyên môn, nhân sự, tư duy · Cấp cao: tư duy · Cấp cơ sở: chuyên môn · Nhân sự quan trọng như nhau · Giao tiếp · nhân sự · 3 nhóm · đàm phán, ra quyết định, giải quyết vấn đề · giám đốc, phó giám đốc |
| 1.4 | Kỹ năng: bẩm sinh hay đào tạo | 11 | 20–21, 31, 138, 145, 147, 178, 188, 215, 221, 269 | — | 98% do đào tạo, 2% bẩm sinh · đào tạo + rèn luyện thực tế · hành vi · giải quyết công việc, tình huống · bộc lộ trong quá trình thực hiện công việc · có thể đào tạo và phát triển · có bằng cấp |
| 1.5 | Tình huống Bài 1 | 2 | 35–36 | — | 10 vai trò Mintzberg · 3 kỹ năng Katz |

### Bài 2 — Kỹ năng quản lý thời gian (63 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 2.1 | Thời gian và khái niệm quản lý thời gian | 22 | 37, 50–55, 137, 149, 152, 156, 166, 174–175, 201, 226, 232, 234, 249, 255–256, 264 | 54, 255 | của chung, hằng số · tài sản hao mòn dần · không mua bán, trao đổi được · kiểm soát có ý thức · chính là quản lý bản thân · đầu tư · đầu tư + tiêu dùng thời gian · cân bằng công việc và cuộc sống · kỹ thuật tốt · nâng cao sáng tạo · 4 thế hệ · nhắc lịch, nhắc việc |
| 2.2 | Mục tiêu, kẻ cắp thời gian, nói "không" | 7 | 40, 49, 140, 180, 194, 214, 254 | 140, 180, 194 | kim chỉ nam · mục tiêu thứ 8 · SMART · không biết nói "không" · chính, hỗ trợ, nên có · tập trung vào việc quan trọng nhất · thực hiện các công việc quan trọng trong doanh nghiệp |
| 2.3 | Thứ tự ưu tiên và lập kế hoạch | 28 | 38–39, 41–48, 133, 151, 171–172, 177, 183–184, 187, 191, 198, 209, 211, 217, 220, 222–223, 251, 266 | 184, 187, 251 | ô I · ô II · lập kế hoạch, ưu tiên nhất · ô III · trì hoãn, cắt, giao phó · ô IV · Eisenhower · 5 chữ A · Phát triển cá nhân ở ô II · 80% thời gian cho 20% hoạt động mang lại 80% kết quả · tập trung vào kết quả · tính khẩn cấp và tầm quan trọng của công việc |
| 2.4 | Tình huống quản lý thời gian (đề thi câu 2) | 6 | 3, 9, 16, 22, 56–57 | — | kẻ cắp thời gian · nguyên nhân · biện pháp |

### Bài 3 — Kỹ năng đàm phán (73 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 3.1 | Bản chất và vai trò đàm phán | 7 | 58, 77, 141, 150, 200, 204, 267 | — | 2 hoặc nhiều bên có lợi ích chung và lợi ích xung đột · sự hài lòng · tắc kè hoa · tìm ra giải pháp khả thi cho những sự khác biệt · thỏa mãn nhu cầu · không phải tối thiểu hóa chi phí · quy mô vốn của đối tác |
| 3.2 | Chuẩn bị đàm phán | 32 | 17, 59–63, 65–66, 68, 78, 80, 82–83, 130, 132, 135, 142–144, 163–164, 181, 186, 192, 197, 199, 203, 208, 210, 233, 244, 259 | 59, 80, 82, 132, 143, 164, 192, 199, 203, 233 | chuẩn bị · mong muốn ≠ nhu cầu · phương án thay thế tốt nhất · lãnh đạo · tổng kết · quan sát · không ổn định · Ghi chép, phán đoán sự thật bị che giấu · đề xuất trọn gói · càng nhiều càng tốt · không phải càng nhiều càng tốt, mà đủ thông tin cần thiết · bị giới hạn bởi mong muốn của đối tác |
| 3.3 | Tiến hành: chiến thuật, vùng chồng lấn, bế tắc | 18 | 4, 10, 64, 67, 69–73, 79, 162, 168, 182, 212–213, 245, 248, 250 | 212, 245 | Vùng chồng lấn · rút lui sớm · không nhượng bộ vô điều kiện · phải tìm ra vùng chồng lấn · đúng lúc · không thể hiện đồng ý · thẳng thắn · cùng bàn bạc · tìm tiếng nói chung · khả năng đạt thỏa thuận càng cao |
| 3.4 | Kết thúc, nguyên tắc, lập trường và lợi ích | 11 | 74–76, 81, 146, 161, 173, 195, 202, 253, 262 | 202, 253 | cưa đôi · trọn gói · lập trường · lợi ích · sự hài lòng · lắng nghe · hợp tác · ấn tượng đầu tiên · khôn khéo, linh hoạt · có thể còn vấn đề nhỏ · đàm phán mềm |
| 3.5 | Tình huống đàm phán (đề thi câu 3) | 5 | 23, 84–87 | — | nhu cầu, phạm vi, giới hạn · vùng chồng lấn · phương án thay thế tốt nhất · 3 chiến thuật · win–win |

### Bài 4 — Kỹ năng giải quyết vấn đề và ra quyết định (49 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 4.1 | Vấn đề | 6 | 88–90, 128, 134, 239 | 128, 134 | khoảng cách giữa hiện tại và mong muốn · vấn đề sai lệch · ngay lúc này · trước mắt · dự báo |
| 4.2 | Quyết định và phân loại | 8 | 5, 12, 18, 91–92, 170, 241, 261 | — | sự lựa chọn giữa các khả năng · Mọi cấp đều ra quyết định · Tức thời · Định kỳ · Có chiều sâu · không cần đủ 100% thông tin |
| 4.3 | Quy trình 6 bước | 14 | 6, 93, 127, 131, 165, 190, 196, 225, 231, 236, 243, 246, 265, 268 | 243 | Xác định vấn đề · khả thi → phù hợp → hậu quả · thực hiện · tính khả thi · đánh giá và lựa chọn giải pháp · kiểm tra · đạo đức · xác định phương pháp kiểm tra kết quả · không cần xác định mục tiêu |
| 4.4 | Phương pháp và công cụ | 18 | 11, 13, 94–97, 129, 139, 153, 176, 189, 216, 218–219, 237, 242, 247, 258 | 218, 237 | nhóm · cá nhân · xương cá · Delphi · 6 chiếc nón · xanh lá là "thông tin cần có bổ sung" · cuối cùng là xanh dương · xác suất thành công, thất bại · nhiều thông tin, kiến thức hơn một cá nhân |
| 4.5 | Tình huống ra quyết định | 3 | 98–100 | — | xương cá · cây quyết định · 6 chiếc nón |

### Bài 5 — Kỹ năng lập kế hoạch kinh doanh (13 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 5.1 | Nội dung bản KHKD | 6 | 101–104, 106, 110 | — | tài chính · đều phải trình bày · phù hợp mục đích |
| 5.2 | Sản phẩm, đối thủ, giá | 6 | 105, 107–109, 111–112 | — | trước khi · đối thủ trực tiếp · tiềm tàng · không luôn · thị trường · không đảm bảo |
| 5.3 | Tình huống KHKD | 1 | 113 | — | chu kỳ ngành · bảng phân tích lợi ích sản phẩm |

### Bài 6 — Kỹ năng thiết kế các yếu tố thương hiệu (13 câu)

| Mã | Chủ đề | Số câu | Câu gốc | Câu ⚡ | Từ khóa |
|---|---|---|---|---|---|
| 6.1 | Quan niệm thương hiệu | 5 | 114–118 | — | bên ngoài · bên trong · tồn tại trong tâm trí · rộng hơn nhãn hiệu · chưa phải |
| 6.2 | Quy trình xây dựng thương hiệu | 1 | 119 | — | chiến lược · thiết kế yếu tố · đăng ký bảo hộ và tên miền · marketing mix |
| 6.3 | Thiết kế tên, logo, slogan, nhạc hiệu | 4 | 120–123 | — | ≤ 3 âm tiết · ≤ 2 màu · 15 giây · cụ thể · trừu tượng · lặp lại tên |
| 6.4 | Tình huống thương hiệu | 3 | 124–126 | — | yêu cầu thiết kế |

## 5. Mục lục `de-cuong.md` (Đề cương)

- Đề thi ra gì → đọc phần nào
- Bài 1: Tổng quan về kỹ năng quản trị — ⭐⭐⭐
  - 🎯 Đề hỏi gì
  - 1.1. Nhà quản trị là ai, ở cấp nào
  - 1.2. 10 vai trò của nhà quản trị (Mintzberg) ⭐⭐
  - 1.3. Ba kỹ năng của Katz và quan hệ với cấp quản trị ⭐⭐⭐
  - 1.4. Kỹ năng là gì, có học được không ⭐⭐⭐
  - Trắc nghiệm cần nhớ (37 câu hệ thống)
- Bài 2: Kỹ năng quản lý thời gian — ⭐⭐⭐
  - 🎯 Đề hỏi gì
  - 2.1. Thời gian và quản lý thời gian
  - 2.2. Sơ đồ 5A — quy trình quản lý thời gian ⭐⭐⭐
  - 2.3. Kẻ cắp thời gian và nguyên nhân lãng phí ⭐⭐⭐
  - 2.4. Ma trận Eisenhower — xếp việc theo ưu tiên ⭐⭐⭐
  - 2.5. Các biện pháp — dùng cho phần "đề xuất biện pháp" ⭐⭐⭐
  - Trắc nghiệm cần nhớ (38 câu hệ thống)
- Bài 3: Kỹ năng đàm phán — ⭐⭐⭐
  - 🎯 Đề hỏi gì
  - 3.1. Đàm phán là gì
  - 3.2. Chuẩn bị: mục tiêu, phạm vi, phương án thay thế ⭐⭐⭐
  - 3.3. Mở đầu, trao đổi thông tin, đưa đề nghị
  - 3.4. Vùng chồng lấn — đánh giá tính khả thi ⭐⭐⭐
  - 3.5. Chiến thuật — phần "3 chiến thuật, cách vận dụng, ví dụ" ⭐⭐⭐
  - 3.6. 9 nguyên tắc của người đàm phán giỏi
  - Trắc nghiệm cần nhớ (39 câu hệ thống)
- Bài 4: Kỹ năng giải quyết vấn đề và ra quyết định — ⭐⭐⭐
  - 🎯 Đề hỏi gì
  - 4.1. Vấn đề và vì sao phải xác định đúng vấn đề
  - 4.2. Quyết định và phân loại quyết định ⭐⭐⭐
  - 4.3. Quy trình 6 bước ra quyết định ⭐⭐⭐
  - 4.4. Ra quyết định cá nhân và tập thể ⭐⭐⭐
  - 4.5. Thông tin khi ra quyết định ⚠️
  - 4.6. Công cụ hỗ trợ ra quyết định ⭐⭐
  - Trắc nghiệm cần nhớ (30 câu hệ thống)
- Bài 5: Kỹ năng lập kế hoạch kinh doanh — ⭐
  - 🎯 Đề hỏi gì
  - Nội dung cần đọc
- Bài 6: Kỹ năng thiết kế các yếu tố thương hiệu — ⭐
  - 🎯 Đề hỏi gì
  - Nội dung cần đọc
- Không có bài giảng

## 6. Mục lục `cach-hoc-thuoc.md` (Cách học thuộc)

- 1. Đề thi mẫu ra gì
- 2. Khung trả lời
  - Câu Đúng/Sai (3 dòng)
  - Tình huống quản lý thời gian (câu 2, 3 điểm)
  - Tình huống đàm phán (câu 3, 3 điểm)
- 3. Danh sách phải thuộc lòng (viết tắt để nhớ)
- 4. Bẫy trắc nghiệm hệ thống
- 5. Lịch ôn 7 ngày

## 7. Câu hỏi mẫu nên hỏi NotebookLM

- "Câu 270 đáp án là gì, vì sao là bẫy? Giải thích theo đề cương."
- "Tạo quiz 10 câu từ chủ đề 1.1, chỉ dùng câu có sẵn trong ngân hàng, giữ nguyên đáp án ✅."
- "Liệt kê tất cả câu ⚡ của Bài 2 kèm đáp án và lý do là bẫy."
- "Đọc dòng 🔑 Ghi nhớ của mọi chủ đề Bài 1 rồi tóm tắt thành 10 ý."
- "Những cặp khái niệm nào dễ nhầm? Lấy từ cach-hoc-thuoc.md."
- "Tạo Audio Overview ôn Bài 3, nhấn mạnh các câu ⚡."
