# Bộ nhớ làm việc của Claude cho repo này

> File này chép lại **toàn bộ bộ nhớ** mà Claude Code đã ghi qua các phiên làm việc (sở thích, quy tắc người dùng đã dặn, ghi chú từng môn), để một phiên Claude mới (Claude chat trên claude.ai, Claude Code ở máy khác) đọc là biết cách làm việc ngay.
>
> - Đọc cùng [CLAUDE.md](CLAUDE.md) (quy ước repo). Khi hai file khác nhau, CLAUDE.md thắng.
> - Giải đề trên Claude chat: dùng [prompt-giai-de.md](prompt-giai-de.md).
> - Tên bạn học trong các ghi chú diễn đàn đã được ẩn vì repo công khai.

## Chung

### Mục đích repo study-neu

_Mục đích repo study-neu — kho tài liệu/đề cương/ngân hàng câu hỏi các môn ĐH Kinh tế Quốc dân, viết tiếng Việt_

<a id="study-neu-purpose"></a>

Repo study-neu dùng để tổng hợp tài liệu, đề cương, ngân hàng câu hỏi và cách ôn tập hiệu quả cho từng môn học ở ĐH Kinh tế Quốc dân (NEU). Người dùng giao tiếp bằng tiếng Việt.

**Why:** Người dùng đang học ở NEU và muốn có một chỗ duy nhất để học hiệu quả.
**How to apply:** Trả lời và viết nội dung bằng tiếng Việt; không bịa thông tin cụ thể về môn học (mã HP, giảng viên, đề thi) — để trống hoặc đánh dấu cần xác minh.

### Mã học kỳ

_Cách ghi học kỳ ở NEU (đào tạo từ xa) — dùng mã học kỳ dạng \"05/07\", không phải ngày_

<a id="ma-hoc-ky"></a>

Học kỳ của người dùng được ghi bằng **mã học kỳ** dạng `05/07` (một năm có 4 học kỳ, không theo chu kỳ cố định). `05/07` là mã học kỳ, **không phải ngày thi**. Hai môn TXPSD01 và TXICT01 thuộc học kỳ `05/07`. Môn Nguyên lý kế toán (TXKTKE01) thuộc học kỳ `15/11` (người dùng nói "kỳ học 15 tháng 11" — ghi nguyên dạng `15/11` làm mã, không hiểu là ngày).

**Why:** Mình từng hiểu nhầm "05/07" thành ngày thi 05/07/2027 và người dùng đã yêu cầu bỏ ngày.
**How to apply:** Cột "Học kỳ" trong README gốc và dòng "Học kỳ" trong README môn ghi đúng mã người dùng đưa; không tự suy ra ngày thi hay năm học. Xem [Mục đích repo study-neu](#study-neu-purpose).

**Bổ sung 13/12/2026:** mã học kỳ chính là ngày bắt đầu kỳ (mã lớp ghi "06092026" = kỳ bắt đầu 06/09/2026). Người dùng nói mỗi kỳ khoảng **2,5–3 tháng**; dùng con số này khi ước tính tháng cho kế hoạch học tập (mục "Kế hoạch học tập dự kiến" trong `README.md` gốc, 7 kỳ 108 TC, tính từ kỳ 15/11/2026, kỳ cuối Khóa luận xong khoảng 9/2028). Vẫn không tự gán ngày thi cho môn.

## Cách làm việc (người dùng đã dặn)

### Đồng bộ bộ nhớ vào repo

_Mọi thay đổi bộ nhớ phải chép cả vào bo-nho-claude.md trong repo rồi commit, push_

<a id="feedback-dong-bo-bo-nho"></a>

Mỗi khi tạo, sửa, xoá một ghi chú bộ nhớ, cập nhật luôn phần tương ứng trong file này (tên bạn học ghi "một bạn học") và commit, push cùng.

**Why:** Ngày 2026-12-11 người dùng muốn dùng Claude chat khi máy tắt, không remote được; phiên mới đọc repo phải biết ngay cách làm việc.

### Giải đề thi mẫu

_Giải đề thi mẫu phải viết thành bài làm như đi thi thật, dễ hiểu, không gợi ý/mẹo_

<a id="feedback-giai-de-mau"></a>

Khi giải đề thi mẫu (file `de-thi-mau.md` của môn): viết thẳng **bài làm mẫu như đang đi thi thật**, trình bày như bài viết tay trên giấy (đoạn văn, gạch "–", đánh số "1/", không in đậm, không bảng, đề bài để trong khung trích dẫn): kết luận ngay, giải thích bằng lời văn dễ hiểu của sinh viên, có ví dụ. Không thêm phần "gợi ý", "nghĩ nhanh", mẹo làm bài, và không chép nguyên văn đáp án dài trong ngân hàng.

Câu tự luận phải **ngắn gọn**: Đúng/Sai chỉ một đoạn (kết luận + lý do chính + 1 ví dụ); tình huống chia 1/ 2/ 3/ theo yêu cầu đề, mỗi ý một dòng, 3–4 ý chính; cả đề 4 câu khoảng 2 trang A4. Ngày 2026-12-11 người dùng xem bản 4 trang của Đề số 1 Kỹ năng quản trị và yêu cầu "giải đề ngắn gọn hơn", rồi dặn ghi lại cách này cho đề tự luận.

Trắc nghiệm: ghi một dòng đáp án gọn `1D 2C 3C …` trước, rồi lời giải mỗi câu một dòng. Môn có toán: công thức phải bằng ký hiệu toán học chuẩn (MathJax khi xuất PDF: Chrome headless + `--virtual-time-budget`), không viết `2^2`, `x^(2/3)`, `sqrt(...)`. Người dùng dặn ngày 2026-12-11 khi giải mã đề 26723 môn Toán.

**Why:** Người dùng vận dụng kiến thức khi thi chứ không nhớ hết câu chữ bài giảng. Họ đã bác bỏ bản chép từ ngân hàng ("giải đề phải giống như đang đi thi thật") và bản có dòng gợi ý ("không cần gợi ý mà làm thẳng luôn").

**How to apply:** Áp dụng cho mọi môn còn lại khi giải đề mẫu hoặc đề thi thử. Môn đã làm: Kỹ năng quản trị (TXQTKD116). Đặt link ở cột "Đề thi mẫu" trên trang chủ. Xem thêm [Nạp câu hỏi từ hệ thống](#feedback-nap-cau-hoi).

### Nạp câu hỏi từ hệ thống

_Khi người dùng dán câu hỏi từ hệ thống học NEU — nạp nhanh vào ngân hàng, chốt đáp án dứt khoát, báo cáo ngắn_

<a id="feedback-nap-cau-hoi"></a>

Khi người dùng dán câu hỏi trắc nghiệm (LTTN/KT) từ hệ thống: format và nạp vào `ngan-hang-cau-hoi.md` (một file duy nhất, CHỈ câu từ hệ thống — người dùng đã yêu cầu xóa hết câu tự soạn, không tự sinh câu hỏi, đáp án in đậm ✅, giải thích `> 💡`), **chốt một đáp án cuối** cho mỗi câu (không gắn ⚠️ "đề xuất"), rồi chỉ báo cáo ngắn bằng bảng đáp án — **không giải thích trong chat**; mọi thông tin (giải thích, bẫy, kiến thức mới) ghi vào file, người dùng tự đọc lại. Chỉ coi là đáp án hệ thống khi người dùng dán phần "The correct answer is" (người dùng từng gõ nhầm đáp án mình chọn thành đáp án hệ thống) — khi đó → ghi đè, đánh dấu ✅, thêm ghi chú bẫy nếu ngược trực giác.

**Why:** Người dùng đang ở giai đoạn gom câu hỏi để có ngân hàng ôn tập; họ yêu cầu "phải đưa ra kết quả cuối" và không cần phân tích dài. Đáp án hệ thống đôi khi ngược suy luận (VD LTTN 1 câu 7 PSD) nên đáp án hệ thống luôn thắng.
Người dùng làm mỗi bài luyện tập **nhiều lần** để gom câu → câu dán vào thường bị **trùng**: so khớp **toàn bộ** nội dung câu hỏi **và cả 4 phương án** với câu đã có (đề giống nhưng 4 phương án khác thì là câu mới; đầu câu giống nhưng vế sau khác cũng là câu mới); chỉ khi đề + phương án đều trùng thì bỏ qua (hoặc cập nhật đáp án nếu có đáp án hệ thống), chỉ thêm câu mới; báo số câu mới / trùng.

**How to apply:** Mỗi lần nhận câu hỏi dán thô: nạp → lọc trùng → chốt đáp án → cập nhật cả `ngan-hang-theo-chu-de.md` (đúng chủ đề, sửa 🔑 Ghi nhớ nếu có ý mới) → trả lời gọn. Người dùng KHÔNG muốn đề thi thử/script, chỉ cần 1 file có tất cả để học thuộc. **Câu tính toán** (ví dụ chỉ tiêu hiệu quả môn QTKD 1) thì dòng 💡 phải giải thích **cách tính từng bước** (công thức, lấy số cột nào, thay số, kết quả, so ngành, phương án nhiễu do tính sai) — người dùng yêu cầu ngày 2026-10-12. Xem [Mục đích repo study-neu](#study-neu-purpose).

### Trả lời câu hỏi diễn đàn

_Câu hỏi diễn đàn / tự luận người dùng dán vào để hỏi đáp án: trả lời ngắn gọn, dạng text, không dùng bảng_

<a id="feedback-tra-loi-dien-dan"></a>

Khi người dùng dán câu hỏi diễn đàn hoặc câu tự luận để xin gợi ý trả lời (không phải nạp vào ngân hàng), trả lời **ngắn gọn**, viết **dạng text** (đoạn văn, gạch đầu dòng), **không dùng bảng**, và viết **bằng giọng sinh viên trả lời thầy cô** (xưng "em", mở bằng "Thưa thầy/cô" hoặc "Em xin trả lời ạ"), để có thể đăng thẳng lên diễn đàn.

Với câu tự luận toán (tối ưu hoá, cực trị...): trình bày **thuần công thức/số liệu và kết luận toán học**, không thêm lời bình phẩm/đánh giá chủ quan (ví dụ: không viết "khá sít sao", "khá bất ngờ", "đáng tiếc"...). Kết luận chỉ nêu đúng điều đề hỏi (vd: so sánh với ngưỡng, nói có đạt hay không) bằng ngôn ngữ trung tính.

Các diễn đàn của trường (elearning.neu.edu.vn) **không bật MathJax/TeX filter**, gõ `$...$` hay `\(...\)` sẽ hiện nguyên văn dấu `$`/lệnh LaTeX chứ không render thành công thức (đã kiểm chứng qua ảnh chụp bài đăng thực tế 2026-10-27). Luôn viết công thức bằng **ký hiệu mũ thường** (x², x³, e^(2x)) và chữ thường, không dùng LaTeX, khi soạn nội dung để dán lên diễn đàn môn học này.

**Không dùng ký tự gạch ngang dài "—"** (em dash) trong văn bản soạn để đăng diễn đàn, kể cả khi dùng để ngắt ý giữa câu. Thay bằng dấu phẩy, dấu hai chấm, hoặc tách thành câu riêng. Áp dụng cho mọi môn, mọi thread diễn đàn.

**Câu hỏi định nghĩa/khái niệm** ("… là gì?"): chỉ trả lời đúng định nghĩa, 1–2 câu, không liên hệ, không ví dụ, không so sánh với khái niệm khác trừ khi đề hỏi (người dùng nhắc 2026-12-23, môn CNXHKH). Nhưng không cụt lủn: viết thành câu đầy đủ, nhắc lại nội dung câu hỏi, có thể thêm một câu ngắn giải thích ý nghĩa từ bài giảng (khoảng 2 câu, như bài các bạn cùng lớp).

**Quy trình trả lời diễn đàn (chốt 2026-12-23, áp dụng mọi lớp):**

1. Xác định môn từ mã lớp (`15112026.<mã HP>.<lớp>`), đọc README, de-cuong.md, bài giảng gốc và grep ngân hàng trước khi trả lời. Kiểm tra cả câu gần nghĩa, không chỉ câu trùng chữ.
2. **Câu hỏi tính điểm:** đề cương các môn ghi đúng 3 điểm, chưa hoàn toàn đúng 2, chưa đúng 1, **sao chép hoặc dùng công cụ hỗ trợ 0 điểm** (Vĩ mô, Kinh tế chính trị thang 1 điểm). Vì vậy không soạn bài để dán thẳng, mà đưa: chỗ đọc trong bài giảng, các ý chính dạng gạch đầu dòng, điểm dễ nhầm, bố cục và độ dài gợi ý, để người dùng tự viết. Góp ý bản nháp nếu lớp cho phép. Giảng viên cho phép dùng AI thì theo quy chế của lớp đó.
3. **Bài không tính điểm** (chào lớp, cảm ơn, chúc): soạn sẵn để dán được.
4. Văn phong gợi ý cho người dùng: mở bằng "Em xin trả lời ạ.", trả lời đúng câu hỏi, khoảng 2 câu với câu ngắn, gạch đầu dòng với câu nhiều ý; không bảng, không LaTeX, không ký tự gạch ngang dài.
5. Ý ngoài bài giảng, số liệu chưa kiểm chứng, chỗ bài giảng khác đáp án hệ thống: báo riêng cho người dùng. Bài tính toán phải tính lại, code phải chạy thử.
6. Đủ 10 điểm bài đăng là tối đa, thường khoảng 4 câu đúng mỗi môn.

**Why:** người dùng chép câu trả lời lên diễn đàn hoặc học thuộc để viết tay; đã nhắc "trả lời cách ngắn gọn thôi", "trả lời dạng text, không sử dụng dạng bảng", "hãy đứng trên vai trò là 1 sinh viên đang đi học để trả lời" (2026-10-12), "câu văn đừng thêm sít sao hay gì cả, đây là toán học" (2026-10-27), xác nhận trực tiếp rằng LaTeX không render trên diễn đàn trường (2026-10-27), và "không sử dụng ký tự — này" cho môn Kinh tế vĩ mô (2026-10-28).

**How to apply:** bám nội dung bài giảng trong repo (de-cuong.md, ngân hàng); nếu câu đã có trong ngân hàng thì nói số câu. Không tự thêm câu diễn đàn vào ngân hàng. Liên quan [Nạp câu hỏi từ hệ thống](#feedback-nap-cau-hoi).

<a id="feedback-tai-lieu-mua"></a>
### Tài liệu mua để làm phao

Tài liệu ôn thi người dùng gửi (đề cương ôn thi sát đề, bản đáp án của trung tâm luyện thi...) là tài liệu họ **mua để làm phao mang vào phòng thi**. Không cần ghi chú hay né "bản quyền", không ghi "không rõ tác giả": lưu file gốc vào `tai-lieu/` và chép đầy đủ nội dung ra Markdown để ôn.

**Why:** người dùng nói (13/12/2026): "bản quyền ko sao kệ ko cần ghi vào vì người ta bán cho tôi để làm phao đó. tôi muốn ôn tập".

**How to apply:** lưu PDF vào repo và chép toàn văn (bảng, công thức LaTeX) vào file .md của môn (vd `de-cuong-sat-de.md`), không chỉ làm mục lục. Câu hỏi trong tài liệu vẫn không nạp vào `ngan-hang-cau-hoi.md` (chỉ câu hệ thống/đề thật).

## Ghi chú riêng từng môn

<a id="project-ke-hoach-hoc-tap"></a>
### Kế hoạch học tập, CTĐT AUM43

Người dùng học **Quản trị kinh doanh (AUM43), hệ từ xa**. Chương trình đào tạo (53 học phần, lịch kỳ của trường, trạng thái từng môn) lưu ở `chuong-trinh-dao-tao.md` gốc repo (sinh bằng script tạm); kế hoạch **6 kỳ × 18 TC** (xong khoảng cuối 6/2028) ở mục "Kế hoạch học tập dự kiến" của `README.md` gốc (13/12/2026).

Điều kiện người dùng xác nhận 13/12/2026: tối đa **18 TC/kỳ**; môn nào học trước cũng được (môn bắt buộc đã học ở kỳ trước thì kỳ trường xếp không còn bắt buộc), **Khóa luận học chung kỳ với các môn khác được** (đã xếp vào kỳ 6 cùng Tư tưởng HCM, Tài chính DN, Quản trị công ty). Tự chọn người dùng chọn (13/12/2026): Kỹ năng quản trị + Hậu cần và chuỗi cung ứng, Điều hành dự án, Kiểm soát, Quản trị công ty, Tái lập DN, Đổi mới trong KD, Chất lượng dịch vụ, Ra quyết định KD, Tạo lập DN khởi nghiệp; không học Quản trị văn phòng; điều kiện làm khóa luận theo QĐ 501/QĐ-ĐHKTQD 07/05/2026 (người dùng chép): tích lũy ≥ 75% tổng TC (107/142), nên sớm nhất kỳ 6; mỗi kỳ cách nhau 2,5–3 tháng (dù lịch CTĐT chỉ liệt kê các kỳ có xếp môn). Giáo dục quốc phòng (8 TC, môn điều kiện) người dùng loại khỏi kế hoạch. **Lịch kỳ của trường (chương trình đào tạo) là hạn chót:** mỗi kỳ trường xếp vài môn bắt buộc, đến kỳ đó phải học, học sớm hơn thì kỳ đó khỏi học; mã kỳ (vd `2027 / 1403`) chỉ dùng để biết thứ tự kỳ, ngày trong mã chỉ tham khảo (người dùng nói 13/12/2026). Kỳ kế hoạch 1–6 ứng với 6 kỳ lịch từ `2027 / 1403` đến `2028 / 2105`; kế hoạch đã kiểm tra không môn nào trễ hạn.

**Why:** người dùng muốn "tính toán để khít chặt càng nhanh càng tốt".

**How to apply:** khi người dùng đổi kế hoạch hay báo kết quả kỳ, cập nhật cả README gốc và `chuong-trinh-dao-tao.md` (sinh bằng script tạm, sửa tay được). Kế hoạch hiện tại đã tối thiểu số kỳ (108 TC / 18 = đúng 6 kỳ, kỳ nào cũng đủ 18 TC, không còn chỗ dư: trượt môn là lùi một kỳ). Còn treo **cần xác minh**: hệ thống ghi tổng 142 TC nhưng danh sách cộng 139 TC (chênh 3 TC ở mục "đã đăng ký 28", repo chỉ biết 25 TC); Giáo dục quốc phòng có cần xong trước tốt nghiệp không. Xem [Mã học kỳ](#ma-hoc-ky).


### Nguyên lý kế toán — môn mới

_Môn Nguyên lý kế toán (TXKTKE01) — 2 file đề cương khác mã học phần đừng lẫn; ngân hàng 212 câu gồm cả đề thi mẫu_

<a id="project-ktke-nguyen-ly-ke-toan"></a>

Môn `mon-hoc/txktke01-nguyen-ly-ke-toan/` (học kỳ `15/11`, xem [Mã học kỳ](#ma-hoc-ky)) có **hai file đề cương khác mã học phần** trong `tai-lieu/`, dễ nhầm:
- `00-chuong-trinh-day-hoc-txktke01.docx` — CTDH thật của môn này, mã **TXKTKE01** (chương trình từ xa), 5 bài, khớp đúng 5 file PDF bài giảng (Chương 1–5).
- `00-de-cuong-chi-tiet-ktke1101-doi-chieu.pdf` — đề cương chi tiết của mã **KTKE1101** (chương trình chính quy), 9 bài / 8 chương (tách riêng hàng tồn kho, tài sản bằng tiền+phải thu, TSCĐ, nợ phải trả, vốn CSH thành các chương khác nhau). Chỉ dùng để đối chiếu phạm vi kiến thức của "Bài 4 — Kế toán tài sản" và "Bài 5 — NPTVCSH" (môn TX gộp nhiều chương KTKE1101 vào một bài), **không phải đề cương chính của môn**.

**Why:** Hai file nằm chung một thư mục tài liệu người dùng cung cấp nhưng khác mã học phần — nếu đọc nhầm PDF 20 trang làm đề cương chính sẽ ghi sai mã học phần, số bài, giảng viên.
**How to apply:** Khi viết/sửa README.md, de-cuong.md của môn này, luôn lấy thông tin chung (mã học phần, cách tính điểm, lịch học) từ file docx TXKTKE01, không lấy từ PDF KTKE1101. Giảng viên dạy trực tiếp TXKTKE01 **chưa xác định** (docx chỉ ghi "Trưởng bộ môn: PGS.TS. Phạm Đức Cường" ký duyệt CTDH). Tính đến 2026-12-03, ngân hàng đã có 215 câu (Bài 1 LTTN 1–2, Bài 2 LTTN 1–3, Bài 3 LTTN 1–3, Bài 4 LTTN 1–3, Bài 5 LTTN 1–2 = câu 1–198; câu 199–207 là Phần I trắc nghiệm của đề thi mẫu (`tai-lieu/00-de-thi-mau-tu-xa.pdf`) — đề này KHÔNG kèm đáp án nên là tự giải, đã gắn nhãn "⚠️ Tự giải, chưa có đáp án hệ thống xác nhận" thay vì ✅; câu 208–211 là Phần II Đúng/Sai có giải thích; câu 212 là Phần III bài tập tổng hợp — xác định KQKD, kết chuyển, lập BCĐKT). Chủ đề con: 1.1–1.3 (23 câu ở 1.2), 2.1–2.3 (23 câu ở 2.2), 3.1–3.3 (32 câu ở 3.1, 4 câu ở 3.3 gồm bài tập tổng hợp), 4.1–4.2, 5.1–5.2. Tất cả 5 bài của môn đã có ít nhất 1 vòng LTTN; môn còn có đề thi mẫu đầy đủ cấu trúc (trắc nghiệm + tự luận + bài tập) trong ngân hàng. Xem [Mục đích repo study-neu](#study-neu-purpose).

**Bẫy script `scripts/nap-cau-hoi.py` với câu định khoản 2 dòng (Nợ.../Có... trên 2 dòng riêng):** hàm `existing_keys()` trích phương án cũ từ file bằng regex chỉ khớp dòng bắt đầu `- A.`, nên phần "Có TK..." ở dòng tiếp theo (không có tiền tố `- X.`) bị bỏ sót khi dựng key dedup cho các câu **đã có sẵn trong ngân hàng**; còn key của câu **mới nạp** lại dùng nguyên văn chuỗi "pa" (gồm đủ cả dòng Nợ lẫn Có). Hai key lệch nhau nên script báo "Mới" dù câu trùng y hệt nội dung (gặp ở câu 89 vs câu mới "chiết khấu thương mại 50tr" trong LTTN Bài 3 lần 3; lặp lại ở câu 107, câu 183, câu 169, câu 175 khi nạp các đợt "ôn tập tổng hợp có đáp án hệ thống" 2026-12-03 — đợt thứ 2 gồm 2 lần dán 30 câu, cả 60 câu đều trùng ngân hàng, kể cả 2 câu dry-run báo nhầm "Mới"). **How to apply:** với mọi câu có phương án định khoản 2 dòng, luôn tự kiểm tra trùng bằng `grep` nội dung đề/phương án trong `ngan-hang-cau-hoi.md` trước khi tin kết quả `--dry-run`, không chỉ dựa vào script.

**Các dạng "trùng giả" khác đã gặp khi nạp đợt ôn tập tổng hợp 90 câu có đáp án hệ thống (2026-12-03), ngoài bug trên:** (1) phương án bị cắt cụt do copy từ trang web (thiếu dấu ")" đóng ngoặc ở cuối) — câu "An Khánh mua 20 chiếc xe máy" trùng câu 34 nhưng phương án mới thiếu ")" nên lệch text; (2) đề có list gạch đầu dòng khi tôi chuyển từ bảng dữ liệu sang text một dòng — câu "Hàng hoá tháng 7/2013" trùng câu 45 nhưng tôi giữ dấu "-" đầu dòng nên lệch text. **How to apply:** không chỉ multi-line Nợ/Có mà MỌI câu nghi trùng (đề giống, chỉ số liệu/câu hỏi cuối khác chút) nên `grep` một đoạn đặc trưng của đề (vài từ đầu, hoặc số liệu đặc trưng) trong `ngan-hang-cau-hoi.md` trước khi tin `--dry-run` báo "Mới". Ngược lại, khi đề hoặc phương án **thật sự khác chữ** dù cùng tình huống/đáp án (vd: "TK TSCĐ" viết tắt vs "TK Tài sản cố định" viết đầy đủ, hỏi "định khoản nào đúng" vs "nghiệp vụ này được ghi"), vẫn tính là câu mới theo đúng quy ước repo (so khớp text chặt, không suy luận ngữ nghĩa).

**Đề thi thật 13/6/2026 (thêm 2026-12-12):** người dùng gửi bản đáp án của một trung tâm (file gốc lưu ở `tai-lieu/00-dap-an-de-thi-that-2026-06-13-ma-125-N.pdf`) cho 4 mã 125.3–125.6. Cấu trúc: Phần I 10 câu TN 2đ (chỉ có dãy đáp án, chưa có câu hỏi, chưa nạp), Phần II 6 Đúng/Sai 3đ, Phần III bài tập 5đ (bảng số dư thiếu X, ghi bổ sung nghiệp vụ bỏ sót, lập BCĐKT). Đã nạp câu 216–235 (ngân hàng còn 235 câu), file `de-thi-that.md`. Câu 222 (mã 125.3) tự giải khác đáp án trung tâm: cước "trả hộ người bán" ghi giảm nợ người bán (không cộng giá gốc) và khấu trừ thuế GTGT cuối kỳ. **How to apply:** khi người dùng gửi ảnh đề gốc, chép câu hỏi Phần I và đối chiếu dãy đáp án trong de-thi-that.md.

### Khoa học dữ liệu — môn mới

_Khoa học dữ liệu cơ bản trong kinh tế và kinh doanh (FDA.6.1.2.01.V) — môn mới, chưa có câu hỏi, lưu ý mismatch số bài giữa đề cương và slide gốc_

<a id="project-khdl-khoa-hoc-du-lieu"></a>

Môn mới thêm vào `mon-hoc/fda61201v-khoa-hoc-du-lieu/` (2026-12-03): "Khoa học dữ liệu cơ bản trong kinh tế và kinh doanh", mã học phần FDA.6.1.2.01.V, 3 tín chỉ, khoa Khoa học dữ liệu và trí tuệ nhân tạo. Thi cuối kỳ: trắc nghiệm giấy 20 câu/60 phút (50%), quá trình KT1+KT2 (40%), chuyên cần LTTN+diễn đàn (10%). Chưa có câu hỏi nào trong ngân hàng — môn vừa khởi tạo khung.

**Quan trọng — mismatch số bài:** đề cương chi tiết học phần (revised 07/2025) định nghĩa 9 bài theo thứ tự: 1 Giới thiệu KHDL, 2 Python phần 1, 3 Python phần 2, 4 NumPy, 5 Pandas, 6 Nhập/lưu trữ dữ liệu, 7 Tiền xử lý, 8 Chuyển hoá/biến đổi, 9 Trực quan hoá. Nhưng các file slide gốc trong `tai-lieu/` (do nhiều giảng viên khác nhau soạn, tên file gốc cũng ghi "Bài N") lại đánh số và gộp nội dung khác hẳn — vd file tự ghi "Bài 2" gộp cả Python lẫn Pandas, và bài slide cuối cùng (thứ 9 theo thứ tự file) nói về "học máy có giám sát" chứ không phải trực quan hoá.

**Why:** đã kiểm tra trang đầu từng file PDF slide, xác nhận tiêu đề nội bộ không khớp bảng kế hoạch dạy học chính thức trong đề cương — không được tự suy đoán/ép khớp, đã ghi chú ⚠️ "cần xác minh" trong README.md và de-cuong.md của môn thay vì bịa.

**How to apply:** `de-cuong.md` của môn dùng cấu trúc 9 bài theo đề cương chính thức (nguồn điểm số/ma trận đề thi đáng tin hơn). Khi có bài giảng/LTTN mới dán vào để nạp câu hỏi, phải hỏi lại người dùng bài giảng đó ứng với bài nào trong 9 bài chính thức trước khi xếp câu hỏi vào `ngan-hang-theo-chu-de.md`, không suy luận từ tên file gốc. Xem thêm [Mục đích repo study-neu](#study-neu-purpose).

### Pháp luật đại cương — môn mới

_Pháp luật đại cương (TXLUCS1129) — môn mới học kỳ 15/11, thi tự luận 100%; repo chia 6 bài theo file bài giảng, lệch số chương của đề cương và CTDH_

<a id="project-pldc-phap-luat-dai-cuong"></a>

Môn `mon-hoc/txlucs1129-phap-luat-dai-cuong/` thêm ngày 2026-12-04. Người dùng nói đây là "môn mới trong kỳ này", nên học kỳ ghi `15/11` theo kỳ gần nhất (xem [Mã học kỳ](#ma-hoc-ky)). Cần xác nhận lại nếu người dùng sửa.

- Đề cương chi tiết mang mã `LUKD1129`, CTDH mang mã `TXLUCS1129`. Hai nguồn lệch nhau: đề cương cho thi 90 phút, CTDH và đề mẫu cho 60 phút. Đề cương xếp Chương 5 là dân sự, Chương 6 là hình sự; CTDH đảo ngược hai chương này.
- Repo đánh số 6 bài theo file bài giảng, ánh xạ sang chương đề cương như sau:
  - Bài 1 = Nhà nước (Ch1).
  - Bài 2 = Pháp luật (Ch2 và Ch3).
  - Bài 3 = Hành chính (Ch4).
  - Bài 4 = Dân sự (Ch5).
  - Bài 5 = Hình sự (Ch6).
  - Bài 6 = Pháp luật quốc tế, chỉ để đọc thêm, không có trong đề cương.
- Đề cương còn chia môn thành 9 "Bài" theo tuần học. Vì vậy khi hệ thống ghi "LTTN bài N", phải đổi số bài theo bảng Lịch học trong README môn. Không xếp theo số bài trên hệ thống.
- Thi cuối kỳ là tự luận 4 câu. Theo đề mẫu (Đề 41-46):
  - Câu 1 là lý thuyết.
  - Câu 2 là tình huống khiếu nại hoặc khởi kiện hành chính.
  - Câu 3 hỏi sự kiện pháp lý, quan hệ pháp luật, chủ thể, lỗi.
  - Câu 4 là nhận định Đúng/Sai.

**Why:** các nguồn đánh số lệch nhau, dễ xếp nhầm câu hỏi vào sai bài.

**How to apply:** khi nạp LTTN, đổi số bài trên hệ thống sang bài trong repo bằng bảng Lịch học trong README môn. Nếu không xác định được bài nào thì hỏi người dùng. Đáp án tự luận soạn theo bài giảng, vì bài giảng dùng luật trước 2025. Phần luật mới đánh dấu ⚠️.

### Kinh tế học vi mô — môn mới

_Môn Kinh tế học vi mô (mon-hoc/kinh-te-hoc-vi-mo) tạo từ ảnh đề thi thật 05/12/2026; mã HP, học kỳ, tín chỉ chưa rõ; đáp án tự giải_

<a id="project-kinh-te-hoc-vi-mo"></a>

Môn **Kinh tế học vi mô** (Microeconomics) được thêm ngày 2026-12-10 chỉ từ ảnh chụp 3 mã đề thi thật (đề 2, 3, 4; thi 05/12/2026, ca 2, TP HCM, 40 câu TN, 60 phút). Khác môn Kinh tế vĩ mô 1 (TXKHMA01). Mã học phần, học kỳ, tín chỉ, đề cương đều **chưa có** → ghi "cần xác minh".

**Why:** Người dùng gửi ảnh đề và yêu cầu giải đề + thêm cột "Đề thi thật" ở trang chủ cho mọi môn. Đáp án do Claude tự giải (7 câu ⚠️), chia 9 "Phần" do repo tự đặt, không phải số bài chính thức.

**How to apply:** Khi người dùng gửi đề cương/mã học phần/đáp án chính thức thì đối chiếu lại: đổi tên thư mục theo mã HP, sửa đáp án ⚠️ theo đáp án chính thức, chia lại phần theo bài. Quy ước file `de-thi-that.md` đã ghi trong CLAUDE.md. Xem [Nạp câu hỏi từ hệ thống](#feedback-nap-cau-hoi).

## Diễn đàn môn học (câu đã hỏi, tránh trùng)

### Diễn đàn Kinh tế chính trị — quy chế chung

_Quy chế chung diễn đàn môn Kinh tế chính trị Mác-Lênin (LLNL1106) — cách chấm điểm, cộng điểm tự luận_

<a id="project-ktct-dien-dan-quychung"></a>

Quy định chung của lớp cho diễn đàn môn **Kinh tế chính trị Mác-Lênin** ([Mã học kỳ](#ma-hoc-ky) 06/09, xem `mon-hoc/txllnl1106-kinh-te-chinh-tri/`):

- Chỉ đặt câu hỏi/trả lời liên quan trực tiếp nội dung môn học.
- Mỗi câu trả lời: đúng được **1 điểm**, sai **0 điểm**.
- Quy đổi: **10 câu trả lời đúng = 1 điểm cộng vào bài tự luận**, tối đa cộng **5 điểm** vào bài tự luận (tức tối đa 50 câu trả lời đúng được tính).
- Thi kết thúc học phần: không được mang điện thoại vào phòng thi, **được mang giáo trình**.
- Giảng viên cụ thể (tên GV) chưa xác định được từ đoạn quy chế này — cần bổ sung khi có thông tin.

**Why:** đây là nguyên văn quy chế do giảng viên đăng lên diễn đàn lớp, dùng để biết cách chấm điểm khi tham gia trả lời/đặt câu hỏi diễn đàn.

**How to apply:** Khi soạn câu hỏi hoặc trả lời cho diễn đàn môn này, nhắc người dùng về giới hạn 50 câu đúng (5 điểm) nếu liên quan, và giữ nội dung bám sát chương trình học (xem [de-cuong.md](mon-hoc/txllnl1106-kinh-te-chinh-tri/de-cuong.md)) để đảm bảo được tính điểm. Theo [Trả lời câu hỏi diễn đàn](#feedback-tra-loi-dien-dan) về văn phong khi soạn trả lời diễn đàn.

### Diễn đàn Chủ nghĩa xã hội khoa học

Diễn đàn lớp Chủ nghĩa xã hội khoa học, mã lớp 15112026.TXLLNL1107.0012, tài liệu ở `mon-hoc/txllnl1107-chu-nghia-xa-hoi-khoa-hoc/`.

- Giảng viên: **GV TS Nguyễn Thị Bích Thủy**, xưng hô "cô". Cô đăng từng câu hỏi ngắn theo chương (tiêu đề dạng "Câu 4- Chương 1 Nhập môn CNXHKH"), sinh viên trả lời trong chủ đề đó.
- Quy chế chấm điểm riêng của lớp chưa rõ.

**Why:** người dùng lần lượt dán câu hỏi của cô để soạn bài trả lời.

**How to apply:** mở bài bằng "Em xin trả lời ạ." (người dùng chọn, không dùng "Thưa cô…"), khoảng 2 câu, bám bài giảng, không trùng nguyên văn bài các bạn đã đăng.

### Diễn đàn Khoa học dữ liệu

Diễn đàn lớp Khoa học dữ liệu trong kinh tế và kinh doanh, mã lớp 15112026.TXTOKT1138.0016, tài liệu ở `mon-hoc/fda61201v-khoa-hoc-du-lieu/` (thư mục dùng mã FDA.6.1.2.01.V của đề cương).

- Giảng viên: **thầy Hà Minh Hoàng**, Khoa Khoa học dữ liệu và Trí tuệ nhân tạo, xưng hô "thầy".
- Quy chế chấm điểm diễn đàn riêng của lớp chưa rõ.

**Why:** người dùng dán bài trên diễn đàn để soạn bài trả lời.

**How to apply:** mở bài "Em xin trả lời ạ.", câu đầy đủ, ngắn gọn, bám bài giảng; có code thì chạy thử trước khi gửi.

### Diễn đàn Nguyên lý kế toán

Diễn đàn lớp Nguyên lý kế toán, mã lớp 15112026.TXKTKE01.0010, tài liệu ở `mon-hoc/txktke01-nguyen-ly-ke-toan/`.

- Giảng viên là nữ, xưng hô **"cô"** (người dùng cho biết 2026-12-23); chưa biết tên.
- Quy chế chấm điểm diễn đàn riêng của lớp chưa rõ.

**Why:** người dùng dán bài trên diễn đàn để soạn bài trả lời.

**How to apply:** mở bài "Em xin trả lời ạ.", bám bài giảng; định khoản viết dạng chữ, mỗi tài khoản một dòng, kiểm tra tổng Nợ bằng tổng Có.

### Diễn đàn Pháp luật đại cương

Diễn đàn lớp Pháp luật đại cương, mã lớp 15112026.TXLUCS1129.0009, tài liệu ở `mon-hoc/txlucs1129-phap-luat-dai-cuong/`.

- Giảng viên: **Phạm Đức Chung**, Khoa Luật (cũng là người soạn slide Bài 3). Xưng hô **"thầy"** (người dùng cho biết 2026-12-23).
- Khóa học 10 tuần, mỗi tuần giảng viên đăng tình huống cơ bản để học viên trả lời rồi chấm điểm.
- Cách chấm theo đề cương chi tiết: đúng 3 điểm, chưa hoàn toàn đúng 2, chưa đúng 1, **sao chép hoặc dùng công cụ hỗ trợ 0 điểm**.

**Why:** quy định của môn cấm dùng công cụ hỗ trợ khi trả lời diễn đàn.

**How to apply:** với câu hỏi tính điểm của lớp này, không soạn bài để dán thẳng; chỉ chỗ đọc trong bài giảng, giải thích, để người dùng tự viết. Đổi cách làm nếu giảng viên có quy chế khác.

### Diễn đàn Vĩ mô — chính sách tiền tệ

_Diễn đàn lớp Kinh tế vĩ mô 1 (TXKHMA01) chủ đề chính sách tiền tệ — giảng viên, quy chế chấm điểm, nội dung thảo luận đã có_

<a id="project-vimo-dien-dan-csTT"></a>

Môn **Kinh tế vĩ mô 1** (mã lớp 06092026.TXKHMA01.0011) có diễn đàn "Thảo luận chủ đề chính sách tiền tệ" do **GV TS Nguyễn Ngọc Đính** phụ trách, mở từ 14/9/2026.

**Quy chế chấm điểm của giảng viên (ghi rõ trong bài mở đầu diễn đàn):**
- Mỗi câu hỏi liên quan đến chương trình học: **1 điểm**.
- Câu hỏi không liên quan đến nội dung chương trình: **không chấm điểm**.
- Không gửi quá nhiều câu hỏi cùng một lúc.
- Không copy-paste nội dung từ AI (ChatGPT, Gemini) một cách không chọn lọc, không đọc hiểu rõ vấn đề — tức là nội dung dán lên diễn đàn phải được chọn lọc/hiểu, không phải chép nguyên văn máy móc.

**Các câu hỏi/ý đã có người hỏi trong thread này (tính đến 26/10/2026), để tránh hỏi trùng:**
1. Giảm lãi suất khi lạm phát cao → rủi ro gì, nên ưu tiên mục tiêu nào? (GV đáp: hạ lãi suất lúc lạm phát cao dễ đẩy lạm phát cao hơn; NHTW thường ưu tiên kiểm soát lạm phát dài hạn).
2. NHTW cần công cụ nào để vừa chống lạm phát vừa chống thất nghiệp hiện nay?
3. Vừa muốn tăng trưởng vừa sợ lạm phát thì ưu tiên cái nào trước? (GV: cả hai, nhưng dài hạn ưu tiên lạm phát).
4. Suy thoái + thất nghiệp cao → NHTW dùng chính sách tiền tệ thế nào? (GV: nới lỏng để kích thích).
5. Giảm lãi suất nhưng doanh nghiệp/người dân không có nhu cầu vay → chính sách tiền tệ còn tác động tổng cầu qua kênh nào khác? (GV: kết hợp chính sách tài khóa, hoặc kênh tỷ giá/xuất khẩu nếu lãi suất giảm làm giảm giá VND).
6. Lạm phát cao → kiểm soát thế nào mà vẫn hạn chế ảnh hưởng xấu tới tăng trưởng? (GV: đánh đổi, thắt chặt tiền tệ cần đi kèm mở rộng tài khóa).
7. Nới lỏng tiền tệ để kích thích tăng trưởng → hệ lụy lạm phát ra sao? (GV: áp lực lạm phát tăng nếu hạ lãi suất quá thấp).
8. Công cụ nào (lãi suất/tỷ giá/cung tiền) hiệu quả nhất để vừa kiểm soát lạm phát vừa hỗ trợ tăng trưởng? (GV: cung tiền là công cụ chính).
9. (26/10/2026, một bạn học — **chưa có GV trả lời** tính đến 28/10/2026): tại sao công cụ tỷ lệ dự trữ bắt buộc lại ít được NHNN dùng trong thực tế so với nghiệp vụ thị trường mở/lãi suất?
10. (28/10/2026, do mình soạn và người dùng đã đăng — **chưa có GV trả lời**): nếu tiền trung lập trong dài hạn (CSTT chỉ tác động biến danh nghĩa, không tác động biến thực tế), vậy CSTT có "vô dụng" với tăng trưởng dài hạn không, và vì sao NHTW vẫn hay bị ép dùng CSTT để "kích thích tăng trưởng" mỗi khi suy giảm?

**Why:** người dùng yêu cầu "đầu tiên ghi nhận thông tin này" (2026-10-28) trước khi xử lý tiếp — khả năng cao sẽ nhờ soạn một câu hỏi/câu trả lời mới để đăng lên đúng thread này.

**How to apply:** nếu được nhờ soạn câu hỏi/trả lời cho diễn đàn này: (1) không hỏi lại ý đã có trong danh sách trên; (2) bám sát nội dung bài giảng chính sách tiền tệ trong [de-cuong.md](mon-hoc/txkhma01-kinh-te-vi-mo-1/de-cuong.md) hoặc ngân hàng câu hỏi môn, không bịa số liệu; (3) văn phong theo [Trả lời câu hỏi diễn đàn](#feedback-tra-loi-dien-dan) (ngắn gọn, xưng "em", không bảng) nhưng đổi ngữ cảnh "trả lời thầy cô dạy Toán" → phù hợp với môn Kinh tế vĩ mô và thầy Đính; (4) nếu soạn nội dung tự viết (không phải chỉ dựa AI) thì không vi phạm quy chế, nhưng vẫn nên thể hiện đã "chọn lọc/hiểu" chứ không dán nguyên văn kiểu máy.

### Diễn đàn Vĩ mô — thất nghiệp

_Diễn đàn lớp Kinh tế vĩ mô 1 (TXKHMA01) chủ đề thất nghiệp — giảng viên, quy chế chấm điểm, nội dung thảo luận đã có_

<a id="project-vimo-dien-dan-that-nghiep"></a>

Môn **Kinh tế vĩ mô 1** (mã lớp 06092026.TXKHMA01.0011) có diễn đàn "Thảo luận chủ đề liên quan đến thất nghiệp" do **GV TS Nguyễn Ngọc Đính** phụ trách, mở từ 14/9/2026. Cùng quy chế chấm điểm như thread chính sách tiền tệ (xem [Diễn đàn Vĩ mô — chính sách tiền tệ](#project-vimo-dien-dan-csTT)): 1 điểm/câu liên quan chương trình, không chấm câu ngoài chương trình, không gửi dồn dập, không copy AI thiếu chọn lọc.

**Các câu hỏi/ý đã có trong thread này (tính đến 26/10/2026), để tránh hỏi trùng:**
1. Sinh viên mới ra trường chưa tìm được việc do kỹ năng chưa phù hợp → thất nghiệp tạm thời hay cơ cấu, tiêu chí phân biệt? (GV: đang tìm việc = tạm thời (ngắn); cung lao động > cầu lao động = cơ cấu (dài)).
2. Vì sao suy thoái kinh tế thường làm thất nghiệp tăng? (GV: số việc làm tạo ra ít hơn).
3. Người có trình độ/kinh nghiệm vẫn thất nghiệp dài do đâu (suy thoái/công nghệ/kỹ năng lệch)? (GV: đây là thất nghiệp cơ cấu, cung > cầu ở lĩnh vực cụ thể).
4. Tỷ lệ thất nghiệp giảm nhưng việc làm bấp bênh/thu nhập thấp (underemployment) thì có phản ánh đúng thị trường lao động cải thiện không, cần thêm chỉ tiêu nào? (GV: nhận xét đúng, nên xem thêm mức lương trung bình theo ngành).
5. Thất nghiệp cao ảnh hưởng thu nhập/đời sống/kinh tế ra sao, nhà nước nên làm gì? (GV: giảm tăng trưởng; cần hỗ trợ đào tạo kỹ năng mới để tái gia nhập thị trường).
6. AI/tự động hóa thay thế việc làm → có phải thách thức lớn nhất với lao động trẻ, giải pháp cốt lõi? (GV: người trẻ phải chuyển đổi sang công việc mới có nhu cầu).
7. (26/10/2026, một bạn học — **chưa có GV trả lời** tính đến 28/10/2026): giới trẻ "về hưu sớm", về quê không tham gia lao động/đóng thuế thì có tính là thất nghiệp không, ảnh hưởng gì đến kinh tế nếu xu hướng này tăng?
8. (26/10/2026, một bạn học — **chưa có GV trả lời** tính đến 28/10/2026): nhân sự văn phòng mất việc do AI/tự động hóa nhưng không đủ kỹ năng chuyển sang vị trí công nghệ cao hơn — xếp hoàn toàn vào thất nghiệp cơ cấu hay giao thoa với thất nghiệp chu kỳ? Giải pháp chính sách vĩ mô căn cơ nhất cho Việt Nam?
9. (28/10/2026, do mình soạn và người dùng đã đăng — **chưa có GV trả lời**): tăng lương tối thiểu tác động khác nhau thế nào giữa lao động kỹ năng thấp và kỹ năng cao (nhóm nào rủi ro mất việc nhiều hơn), và ý nghĩa với việc chính phủ cân nhắc mức tăng lương tối thiểu hàng năm ở Việt Nam?

**Why:** tiếp nối việc "ghi nhận trước" các thread diễn đàn môn Kinh tế vĩ mô 1 mà người dùng đã làm với thread chính sách tiền tệ (2026-10-28), nhiều khả năng sẽ nhờ soạn câu hỏi mới hoặc trả lời cho thread này tương tự.

**How to apply:** nếu được nhờ soạn câu hỏi/trả lời cho thread này: (1) không hỏi lại ý đã có trong danh sách trên (đặc biệt tránh trùng ý "thất nghiệp cơ cấu do AI/tự động hóa" đã bị hỏi 3 lần — câu 3, 6, 8); (2) bám nội dung Bài 4 (Thất nghiệp) trong [de-cuong.md](mon-hoc/txkhma01-kinh-te-vi-mo-1/de-cuong.md) hoặc ngân hàng câu hỏi môn; (3) văn phong theo [Trả lời câu hỏi diễn đàn](#feedback-tra-loi-dien-dan), xưng "em", ngắn gọn, không bảng.

### Diễn đàn Vĩ mô — CPI, lạm phát

_Diễn đàn lớp Kinh tế vĩ mô 1 (TXKHMA01) chủ đề CPI, lạm phát — giảng viên, quy chế chấm điểm, nội dung thảo luận đã có_

<a id="project-vimo-dien-dan-cpi-lamphat"></a>

Môn **Kinh tế vĩ mô 1** (mã lớp 06092026.TXKHMA01.0011) có diễn đàn "Thảo luận chủ đề về CPI, lạm phát" do **GV TS Nguyễn Ngọc Đính** phụ trách, mở từ 14/9/2026. Cùng quy chế chấm điểm như các thread khác (xem [Diễn đàn Vĩ mô — chính sách tiền tệ](#project-vimo-dien-dan-csTT)): 1 điểm/câu liên quan chương trình, không chấm câu ngoài chương trình, không gửi dồn dập, không copy AI thiếu chọn lọc.

**Các câu hỏi/ý đã có trong thread này (tính đến 20/10/2026), để tránh hỏi trùng:**
1. CPI chung (giỏ hàng đại diện) có phản ánh đúng mức tăng chi phí sinh hoạt cho mọi nhóm thu nhập, đặc biệt nhóm thu nhập thấp không? (GV: CPI chỉ phản ánh mức trung bình, không chính xác hoàn toàn cho mọi nhóm).
2. Vì sao CPI không phản ánh đúng chi phí sinh hoạt của từng người/hộ gia đình, yếu tố nào gây khác biệt? (GV: do giỏ hàng tiêu dùng riêng của hộ khác giỏ chung).
3. Chất lượng sản phẩm cải thiện kèm giá tăng → làm sao tách phần tăng do lạm phát và phần do chất lượng tốt hơn? CPI có tính đến thay đổi chất lượng không? (GV: đây là "lệch do chất lượng thay đổi", cơ quan thống kê cần hiệu chỉnh số liệu).
4. CPI tăng cao có luôn đồng nghĩa lạm phát nghiêm trọng không, và ảnh hưởng đời sống ra sao? (GV: CPI tăng cao = lạm phát cao hơn; nếu thu nhập không tăng tương ứng thì mức sống giảm).
5. Vì sao "lạm phát cảm nhận" của người dân khi đi chợ thường cao hơn nhiều so với CPI công bố chính thức? (GV: do giỏ hàng cá nhân khác giỏ hàng trung bình CPI đo, mặt hàng cá nhân dùng có thể tăng giá mạnh hơn mức trung bình).
6. Vì sao có lúc CPI tăng cao nhưng tăng trưởng kinh tế chậm lại/suy thoái, hệ quả gì với đời sống? (GV: CPI tăng mà GDP thực giảm thì mức sống người dân giảm — ngụ ý stagflation).
7. (19/10/2026, một bạn học — **chưa thấy GV trả lời** trong nội dung đã dán): ở Việt Nam bao lâu thì cơ quan thống kê cập nhật lại quyền số giỏ hàng CPI một lần; độ trễ cập nhật này có phải lý do khiến người dân cảm thấy giá sinh hoạt thực tế tăng mạnh hơn con số CPI công bố?
8. (20/10/2026, một bạn học — **chưa thấy GV trả lời**): tăng CPI có đồng nghĩa với lạm phát tăng không?
9. (28/10/2026, do mình soạn và người dùng đã đăng — **chưa có GV trả lời**): thuế đúc tiền (seigniorage) và thuế lạm phát là hai mặt của cùng hiện tượng — vậy sao chính phủ một số nước vẫn chọn in tiền tài trợ chi tiêu thay vì vay/tăng thuế thường, trường hợp nào thuế đúc tiền gần như bắt buộc?

**Why:** tiếp nối việc "ghi nhận trước" các thread diễn đàn môn Kinh tế vĩ mô 1 (đã làm với thread chính sách tiền tệ và thất nghiệp, 2026-10-28), nhiều khả năng sẽ nhờ soạn câu hỏi mới hoặc trả lời cho thread này tương tự.

**How to apply:** nếu được nhờ soạn câu hỏi/trả lời cho thread này: (1) không hỏi lại ý đã có trong danh sách trên — đặc biệt tránh lặp lại ý "giỏ hàng cá nhân khác giỏ CPI trung bình" đã xuất hiện ở cả câu 1, 2 và 5; (2) bám nội dung Bài 1 (Đo lường các biến số kinh tế vĩ mô, mục CPI) và Bài 7 (Lạm phát) trong [de-cuong.md](mon-hoc/txkhma01-kinh-te-vi-mo-1/de-cuong.md) hoặc ngân hàng câu hỏi môn; (3) văn phong theo [Trả lời câu hỏi diễn đàn](#feedback-tra-loi-dien-dan), xưng "em", ngắn gọn, không bảng.

### Diễn đàn Vĩ mô — tiết kiệm, đầu tư

_Diễn đàn lớp Kinh tế vĩ mô 1 (TXKHMA01) chủ đề tiết kiệm, đầu tư — giảng viên, quy chế chấm điểm, nội dung thảo luận đã có_

<a id="project-vimo-dien-dan-tietkiem-dautu"></a>

Môn **Kinh tế vĩ mô 1** (mã lớp 06092026.TXKHMA01.0011) có diễn đàn "Thảo luận chủ đề tiết kiệm, đầu tư" do **GV TS Nguyễn Ngọc Đính** phụ trách, mở từ 14/9/2026. Cùng quy chế chấm điểm như các thread khác (xem [Diễn đàn Vĩ mô — chính sách tiền tệ](#project-vimo-dien-dan-csTT)): 1 điểm/câu liên quan chương trình, không chấm câu ngoài chương trình, không gửi dồn dập, không copy AI thiếu chọn lọc.

**Các câu hỏi/ý đã có trong thread này (tính đến 19/10/2026), để tránh hỏi trùng:**
1. Lãi suất tăng → dân tăng tiết kiệm nhưng DN vay đắt hơn, giảm đầu tư → tác động chung đến S, I, tăng trưởng? (GV: lãi suất tăng → đầu tư giảm → tăng trưởng giảm; lãi suất hình thành từ cung-cầu vốn vay).
2. Có khoản tiền nhàn rỗi, nên cân nhắc gì giữa gửi tiết kiệm và đầu tư (lãi suất, rủi ro, mục tiêu)? (GV: cần phân biệt khái niệm — gửi NH, mua cổ phiếu/trái phiếu đều là "tiết kiệm" theo nghĩa vĩ mô).
3. Dân tăng tiết kiệm nhưng DN còn thận trọng, chưa muốn đầu tư → vốn "ứ đọng" vận động ra sao, ảnh hưởng tăng trưởng? (GV: vốn ứ đọng phản ánh sử dụng vốn kém → tăng trưởng chậm, lãng phí nguồn lực).
4. Tiết kiệm nhiều có luôn tốt không — nếu tiết kiệm quá mức, ít đầu tư/tiêu dùng thì sao? (GV: tiết kiệm dùng cho đầu tư, nhưng hộ gia đình giảm chi tiêu quá mức → tổng cầu thấp → kinh tế chậm lại — ý tưởng gần với "nghịch lý tiết kiệm").
5. Vì sao tăng tỷ lệ tiết kiệm quốc gia thúc đẩy tăng trưởng dài hạn, đánh đổi ngắn hạn lớn nhất là gì? (GV: cần tiết kiệm để có vốn đầu tư; đánh đổi là giảm tiêu dùng hiện tại).
6. (17/10/2026) nguyên tắc đầu tư hợp lý cần tìm hiểu gì — câu hỏi mở, một bạn học khác (không phải GV) đã trả lời bằng kinh nghiệm tài chính cá nhân (quỹ dự phòng, đa dạng hóa, lãi kép), **không có phản hồi chính thức của GV**.
7. (18/10/2026, một bạn học — **chưa thấy GV trả lời**): giữa trữ vàng, giữ tiền mặt, gửi tiết kiệm ngân hàng — cách nào lợi/an toàn hơn trong bối cảnh giá vàng biến động và lãi suất ngân hàng thay đổi?
8. (19/10/2026, một bạn học — **chưa thấy GV trả lời**): hiệu ứng lấn át (crowding out) khi chính phủ phát hành nhiều trái phiếu cho đầu tư công ở Việt Nam — có thực sự đang lấn át vốn đầu tư tư nhân không?
9. (28/10/2026, do mình soạn và người dùng đã đăng — **chưa có GV trả lời**): mua lại cổ phiếu từ nhà đầu tư khác trên thị trường thứ cấp (không phải mua cổ phiếu phát hành mới trực tiếp từ công ty) — giao dịch này có tính vào tiết kiệm quốc dân không, khi không có dòng tiền mới chảy vào công ty?

**Why:** tiếp nối việc "ghi nhận trước" các thread diễn đàn môn Kinh tế vĩ mô 1 (đã làm với thread chính sách tiền tệ, thất nghiệp, CPI/lạm phát — 2026-10-28), nhiều khả năng sẽ tiếp tục nhờ soạn câu hỏi mới hoặc trả lời cho thread này.

**How to apply:** nếu được nhờ soạn câu hỏi/trả lời tiếp cho thread này: (1) không hỏi lại ý đã có trong danh sách trên; (2) bám nội dung Bài 3 (Tiết kiệm, đầu tư và hệ thống tài chính) trong [de-cuong.md](mon-hoc/txkhma01-kinh-te-vi-mo-1/de-cuong.md) hoặc ngân hàng câu hỏi môn, không bịa số liệu; (3) văn phong theo [Trả lời câu hỏi diễn đàn](#feedback-tra-loi-dien-dan), xưng "em", ngắn gọn, không bảng; (4) người dùng có xu hướng muốn câu hỏi diễn đạt **trực tiếp, không viện dẫn ví dụ cụ thể trong bài giảng** (ví dụ đã yêu cầu bỏ ví dụ "anh Tuấn mua trái phiếu" khỏi câu hỏi số 9, chỉ giữ lại khái niệm) — ưu tiên phong cách này cho các câu sau, trừ khi người dùng nói khác.

### Diễn đàn Vĩ mô — tăng trưởng kinh tế

_Diễn đàn lớp Kinh tế vĩ mô 1 (TXKHMA01) chủ đề tăng trưởng kinh tế, thu nhập quốc gia — giảng viên, quy chế chấm điểm, nội dung thảo luận đã có_

<a id="project-vimo-dien-dan-tangtruong"></a>

Môn **Kinh tế vĩ mô 1** (mã lớp 06092026.TXKHMA01.0011) có diễn đàn "Thảo luận chủ đề về tăng trưởng kinh tế, thu nhập quốc gia" do **GV TS Nguyễn Ngọc Đính** phụ trách, mở từ 14/9/2026. Cùng quy chế chấm điểm như các thread khác (xem [Diễn đàn Vĩ mô — chính sách tiền tệ](#project-vimo-dien-dan-csTT)): 1 điểm/câu liên quan chương trình, không chấm câu ngoài chương trình, không gửi dồn dập, không copy AI thiếu chọn lọc.

**Các câu hỏi/ý đã có trong thread này (tính đến 08/10/2026), để tránh hỏi trùng:**
1. GDP thực tăng nhưng dân số tăng tương đương → mức sống đã cải thiện chưa, nên dùng chỉ tiêu nào? (GV: dùng GDP bình quân đầu người).
2. Chỉ tập trung tăng trưởng mà bỏ qua môi trường/chất lượng cuộc sống → có mang lại lợi ích lâu dài không? (GV: sẽ làm giảm chất lượng cuộc sống trong dài hạn).
3. GDP bình quân đầu người tăng nhưng chênh lệch thu nhập giữa các nhóm dân cư ngày càng lớn → đánh giá tăng trưởng thế nào? (GV: dùng thêm hệ số GINI để phản ánh chênh lệch giàu nghèo).
4. Tăng trưởng kinh tế cao có chắc chắn cải thiện thu nhập/mức sống không, yếu tố nào khiến không đi đôi? (GV: nhìn chung cải thiện, nhưng phụ thuộc phân phối lại trong xã hội — có nhóm không hưởng lợi nhiều).
5. Vì sao năng suất lao động là yếu tố quyết định mức sống dài hạn, thay vì tích lũy tài nguyên thiên nhiên hay thặng dư thương mại? (GV: năng suất = lượng hàng hóa tạo ra = mức sống của mỗi lao động).
6. Khi nào tốc độ tăng trưởng GDP cao không đồng nghĩa đời sống/phúc lợi người dân được nâng cao? (GV: liên quan đến phân phối lại thu nhập của chính phủ, "chiếc bánh" lợi ích kinh tế có thể chia không đều).
7. (một bạn học, 8/10/2026): bài tổng hợp khái niệm tăng trưởng kinh tế/thu nhập quốc gia và mối quan hệ hai chiều giữa chúng — không phải câu hỏi gửi GV, chỉ là bài trình bày lại kiến thức.

Không có câu hỏi nào trong đoạn đã dán còn thiếu phản hồi của GV tính đến thời điểm trích (khác với các thread kia thường còn 1-2 câu mới nhất chưa được trả lời).

**Why:** tiếp nối việc "ghi nhận trước" các thread diễn đàn môn Kinh tế vĩ mô 1 (đã làm với 4 thread: chính sách tiền tệ, thất nghiệp, CPI/lạm phát, tiết kiệm-đầu tư — 2026-10-28), nhiều khả năng sẽ tiếp tục nhờ soạn câu hỏi mới cho thread này.

**How to apply:** nếu được nhờ soạn câu hỏi mới cho thread này: (1) không hỏi lại ý đã có trong danh sách trên (đặc biệt tránh lặp lại ý "tăng trưởng không đi đôi với cải thiện đời sống do phân phối lại" đã xuất hiện ở cả câu 3, 4, 6); (2) bám nội dung Bài 2 (Tăng trưởng kinh tế) trong [de-cuong.md](mon-hoc/txkhma01-kinh-te-vi-mo-1/de-cuong.md) — các mục còn chưa khai thác: quy tắc 70/tăng trưởng kép (2.1), lợi suất giảm dần của vốn và giả thuyết hội tụ giữa nước giàu/nghèo (2.3), các chính sách thúc đẩy tăng trưởng khác như đầu tư nước ngoài/giáo dục/dân số/nghiên cứu công nghệ/sở hữu tài sản-pháp quyền (2.4); (3) văn phong theo [Trả lời câu hỏi diễn đàn](#feedback-tra-loi-dien-dan), xưng "em", ngắn gọn, không bảng, diễn đạt trực tiếp không viện dẫn ví dụ cụ thể trong bài giảng (theo sở thích người dùng đã nêu ở [Diễn đàn Vĩ mô — tiết kiệm, đầu tư](#project-vimo-dien-dan-tietkiem-dautu)).

### Diễn đàn Vĩ mô — biến động kinh tế

_Diễn đàn lớp Kinh tế vĩ mô 1 (TXKHMA01) chủ đề biến động kinh tế — giảng viên, quy chế chấm điểm, nội dung thảo luận đã có_

<a id="project-vimo-dien-dan-biendong"></a>

Môn **Kinh tế vĩ mô 1** (mã lớp 06092026.TXKHMA01.0011) có diễn đàn "Thảo luận chủ đề biến động kinh tế" do **GV TS Nguyễn Ngọc Đính** phụ trách, mở từ 14/9/2026. Cùng quy chế chấm điểm như các thread khác (xem [Diễn đàn Vĩ mô — chính sách tiền tệ](#project-vimo-dien-dan-csTT)): 1 điểm/câu liên quan chương trình, không chấm câu ngoài chương trình, không gửi dồn dập, không copy AI thiếu chọn lọc.

**Các câu hỏi/ý đã có trong thread này (tính đến 26/10/2026), để tránh hỏi trùng:**
1. Suy thoái → dấu hiệu kinh tế vĩ mô nào giúp nhận biết thực sự đang suy thoái (chứ không chỉ một vài ngành giảm tạm thời)? (GV: nhìn vào GDP, tỷ lệ thất nghiệp).
2. (một bạn học): vì sao thành phố lớn ở Việt Nam thiếu hụt lao động trong khi tỷ lệ thất nghiệp cả nước lại có xu hướng tăng? — **chưa thấy GV trả lời** trong nội dung đã dán.
3a. Suy thoái → vì sao thất nghiệp tăng, thu nhập giảm, ảnh hưởng gì đến tiêu dùng/đầu tư? (GV: việc làm/thu nhập giảm → người tiêu dùng cắt chi tiêu → vòng xoáy suy thoái mạnh hơn nếu không can thiệp).
3b. (một bạn học): cùng một biến động kinh tế nhưng ảnh hưởng đến từng doanh nghiệp/người lao động lại khác nhau — vì sao? — GV có vẻ chỉ trả lời gộp theo ý 3a, **ý này riêng chưa thấy câu trả lời rõ ràng**.
4. Sản lượng/việc làm giảm nhưng lạm phát vẫn cao (stagflation) → chính sách sẽ khó khăn gì? (GV: chính phủ đối mặt đánh đổi ngắn hạn, muốn giảm lạm phát phải chấp nhận tăng trưởng chậm lại).
5. Nguyên nhân khiến sản xuất, việc làm, thu nhập cùng giảm khi suy thoái, chính phủ nên làm gì để hạn chế? (GV: thường từ sụt giảm tổng cầu, nhưng gần đây sụt giảm tổng cung cũng nhiều — ví dụ khủng hoảng dầu mỏ Trung Đông, đứt gãy chuỗi cung ứng do Covid).
6. Cú sốc cung làm tăng lạm phát kèm suy thoái → NHTW nên ưu tiên chống lạm phát hay thúc đẩy tăng trưởng, đánh đổi lớn nhất là gì? (GV: thường ưu tiên chống lạm phát, đánh đổi là tăng trưởng chậm lại).
7. (26/10/2026, một bạn học — **chưa thấy GV trả lời**): hiệu ứng lấn át khi chính phủ tăng chi tiêu kích cầu lúc suy thoái — thực tế Chính phủ và NHNN phối hợp thế nào để vừa kích thích tài khóa (đầu tư công) vừa giữ lãi suất ổn định, tránh lấn át khu vực tư nhân?

**Why:** tiếp nối việc "ghi nhận trước" các thread diễn đàn môn Kinh tế vĩ mô 1 (đã làm với 5 thread: chính sách tiền tệ, thất nghiệp, CPI/lạm phát, tiết kiệm-đầu tư, tăng trưởng kinh tế — 2026-10-28), nhiều khả năng sẽ tiếp tục nhờ soạn câu hỏi mới hoặc trả lời cho thread này.

**How to apply:** nếu được nhờ soạn câu hỏi mới hoặc trả lời cho thread này: (1) không hỏi/lặp lại ý đã có trong danh sách trên (lưu ý: mô hình AS-AD, cú sốc cung/cầu, đánh đổi lạm phát-tăng trưởng đã được khai thác khá kỹ qua câu 4-6); (2) bám nội dung Bài 5 (Tổng cầu và tổng cung) trong [de-cuong.md](mon-hoc/txkhma01-kinh-te-vi-mo-1/de-cuong.md) hoặc ngân hàng câu hỏi môn; (3) văn phong theo [Trả lời câu hỏi diễn đàn](#feedback-tra-loi-dien-dan), xưng "em", ngắn gọn, không bảng, diễn đạt trực tiếp không viện dẫn ví dụ cụ thể trong bài giảng (theo sở thích người dùng, xem [Diễn đàn Vĩ mô — tiết kiệm, đầu tư](#project-vimo-dien-dan-tietkiem-dautu)); (4) không dùng ký tự gạch ngang dài "—" trong văn bản trả lời (người dùng đã yêu cầu rõ, dùng dấu phẩy/ngoặc đơn thay thế).
