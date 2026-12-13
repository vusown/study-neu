# Đề cương — Nguyên lý kế toán (TXKTKE01)

> **Nguồn:** bài giảng trong [`tai-lieu/`](tai-lieu/README.md) — 5 bài, mỗi bài là một chương (Chương 1-5); đề thi mẫu [00-de-thi-mau-tu-xa.pdf](tai-lieu/00-de-thi-mau-tu-xa.pdf). Sơ đồ trong bài giảng được vẽ lại bằng matplotlib, script ở [tai-lieu/hinh/ve.py](tai-lieu/hinh/ve.py).
>
> **Mức độ ra thi:** ⭐⭐⭐ chắc chắn ra · ⭐⭐ hay ra · ⭐ ít ra. Mức ⭐ ước lượng theo số câu LTTN của từng bài trong [ngân hàng 215 câu](ngan-hang-cau-hoi.md) và theo đề thi mẫu (chưa có đề thi thật).
>
> **Mỗi bài có mục 🎯 "Đề hỏi gì"** tóm tắt dạng câu của đề thi mẫu, LTTN hệ thống và câu ôn tập cuối bài. Câu hỏi và đáp án đầy đủ ở [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md).
>
> **Đề thi cuối kỳ (theo đề thi mẫu, 90 phút):** Phần I — 10 câu trắc nghiệm (4 điểm); Phần II — 2 nhận định Đúng/Sai có giải thích (2 điểm); Phần III — bài tập tổng hợp (4 điểm): từ bảng số phát sinh các tài khoản, **xác định kết quả kinh doanh, lập bút toán kết chuyển, lập Bảng cân đối kế toán** (xem [mục 3.6](#36-bài-tập-tổng-hợp-phần-iii-đề-thi-xác-định-kqkd-kết-chuyển-lập-bảng-cân-đối-kế-toán)). **Đề thi thật 13/6/2026** ([de-thi-that.md](de-thi-that.md)) chia điểm khác: Phần I 10 câu trắc nghiệm 2 điểm, Phần II 6 nhận định Đúng/Sai 3 điểm, Phần III bài tập 5 điểm (bảng số dư thiếu X, ghi bổ sung nghiệp vụ bỏ sót, lập Bảng cân đối kế toán).
>
> ⚠️ = ý suy luận ngoài bài giảng hoặc chỗ bài giảng có số liệu/ghi chép mâu thuẫn, cần đối chiếu.

## Mục lục

- [Bài 1: Tổng quan về kế toán](#bài-1-tổng-quan-về-kế-toán)
- [Bài 2: Ghi nhận trong hệ thống kế toán](#bài-2-ghi-nhận-trong-hệ-thống-kế-toán)
- [Bài 3: Kế toán doanh thu, chi phí và xác định kết quả kinh doanh](#bài-3-kế-toán-doanh-thu-chi-phí-và-xác-định-kết-quả-kinh-doanh)
- [Bài 4: Kế toán tài sản](#bài-4-kế-toán-tài-sản)
- [Bài 5: Kế toán nợ phải trả và vốn chủ sở hữu](#bài-5-kế-toán-nợ-phải-trả-và-vốn-chủ-sở-hữu)

---

## Bài 1: Tổng quan về kế toán

**Mức độ ra thi: ⭐⭐⭐** (38 câu LTTN; đề thi mẫu có câu "khoản nào không phải tài sản" và 2 nhận định Đúng/Sai về báo cáo nào trình bày thông tin gì)

### 1.1. Bản chất và vai trò của kế toán

- **Khái niệm:** kế toán là một hệ thống thông tin thuộc một tổ chức kinh tế có chức năng nhận biết, đo lường, ghi chép, xử lý và cung cấp thông tin phù hợp, tin cậy, có thể so sánh được về các hoạt động của tổ chức kinh tế đó. Kế toán được coi là "ngôn ngữ chung" của kinh doanh.
- Hai quan điểm: (1) kế toán là nghệ thuật xử lý, đo lường và truyền tin về kết quả hoạt động kinh tế; (2) kế toán là quá trình xác định, đo lường và truyền đạt thông tin kinh tế để người sử dụng đánh giá và ra quyết định. Điểm chung: kế toán liên quan **3 đối tượng** (người làm kế toán, người sử dụng thông tin, các hoạt động kinh doanh); **mục tiêu** là cung cấp thông tin hữu ích cho việc ra quyết định; **sản phẩm trực tiếp** là các báo cáo về tình hình tài chính, kết quả kinh doanh, dòng tiền.
- **Đối tượng sử dụng thông tin** chia 2 nhóm:
  - **Bên trong:** nhà quản trị — cần thông tin kịp thời, chi tiết (giá thành sản phẩm, so sánh phương án, dự báo nhu cầu tiền…).
  - **Bên ngoài:** không tiếp cận trực tiếp sổ sách mà nắm thông tin **qua hệ thống báo cáo** — chủ nợ (khả năng thanh toán gốc, lãi), nhà đầu tư (khả năng sinh lời, hiệu quả sử dụng nguồn lực), cơ quan thuế và quản lý nhà nước (nghĩa vụ thuế, bảo hiểm bắt buộc), đối tượng khác (người lao động, công đoàn, người tiêu dùng).
- **Đặc điểm thông tin kế toán:** chú trọng định lượng (thước đo tiền tệ); hướng tới ra quyết định; phản ánh sự vận động liên tục của nguồn lực; phản ánh quá khứ nhưng dùng để dự báo, ra quyết định cho tương lai.
- **Ba loại kế toán:**

| | Kế toán tài chính | Kế toán quản trị | Kế toán thuế |
|---|---|---|---|
| Phục vụ | Bên ngoài (chủ nợ, nhà đầu tư) | Nhà quản trị (bên trong) | Cơ quan thuế |
| Sản phẩm | Báo cáo tài chính, phạm vi toàn doanh nghiệp | Báo cáo chi tiết theo bộ phận, phương án; dùng cả thông tin phi tài chính | Báo cáo thuế, thu nhập chịu thuế |
| Tính bắt buộc | Bắt buộc, tuân thủ chuẩn mực, luật | Không bắt buộc theo chuẩn mực, theo yêu cầu nhà quản trị | Tuân thủ cao; dựa trên số liệu KTTC nhưng điều chỉnh theo luật thuế; còn nhằm tối đa hóa lợi ích DN qua kế hoạch thuế |

### 1.2. Hệ thống báo cáo tài chính

- BCTC là **sản phẩm hoàn thành** của quy trình kế toán, lập ở giai đoạn cuối, tổng hợp thông tin về **tình hình tài chính** (Tài sản, Nợ phải trả, VCSH) và **tình hình kinh doanh** (doanh thu, chi phí, thu nhập) trong một kỳ.
- **4 báo cáo tài chính cơ bản + thuyết minh:**

| Báo cáo | Trình bày | Thời điểm/thời kỳ |
|---|---|---|
| Báo cáo kết quả kinh doanh (báo cáo thu nhập) | Doanh thu, chi phí, kết quả (lãi/lỗ) | Một thời kỳ |
| Báo cáo vốn chủ sở hữu | VCSH đầu kỳ; tăng do đầu tư thêm, lợi nhuận; giảm do rút vốn, lỗ; VCSH cuối kỳ | Một thời kỳ (khớp kỳ với BC KQKD) |
| Bảng cân đối kế toán | Tài sản, Nợ phải trả, Nguồn VCSH | **Một thời điểm** |
| Báo cáo lưu chuyển tiền tệ | Luồng tiền vào/ra theo 3 hoạt động: kinh doanh, đầu tư, tài chính; tiền đầu kỳ, cuối kỳ | Một thời kỳ |
| Thuyết minh BCTC | Bổ sung, giải trình thông tin đã/chưa trình bày trên các báo cáo khác | — |

- **Mẫu Bảng cân đối kế toán trong bài giảng** (hai bên Tài sản — Nguồn vốn, mỗi bên có cột số đầu kỳ và số cuối kỳ):

| TÀI SẢN | Số đầu kỳ | Số cuối kỳ | NGUỒN VỐN | Số đầu kỳ | Số cuối kỳ |
|---|---|---|---|---|---|
| A. Tài sản ngắn hạn | | | A. Nợ phải trả | | |
| 1. … 2. … 3. … | | | 1. … 2. … 3. … | | |
| B. Tài sản dài hạn | | | B. Nguồn vốn chủ sở hữu | | |
| 1. … 2. … | | | 1. … 2. … | | |
| **Tổng tài sản** | xxx | yyy | **Tổng nguồn vốn** | xxx | yyy |

### 1.3. Các yếu tố trên báo cáo tài chính

- **Tài sản:** nguồn lực do DN **kiểm soát** và có thể thu được lợi ích kinh tế trong tương lai. Điều kiện ghi nhận: thuộc quyền sở hữu **hoặc quyền kiểm soát lâu dài**; chắc chắn thu được lợi ích kinh tế tương lai; giá phí xác định đáng tin cậy. Khái niệm tài sản **rộng hơn quyền sở hữu** (ví dụ tài sản thuê tài chính vẫn là tài sản của DN).
  - **Tài sản ngắn hạn** (luân chuyển, sử dụng, thu hồi trong 1 năm): tiền (VNĐ, ngoại tệ, đá quý tại quỹ, gửi ngân hàng, kho bạc, tiền đang chuyển); đầu tư tài chính ngắn hạn (thu hồi dưới 1 năm); các khoản phải thu (của người mua, **của người bán — ứng trước**, của công nhân viên, của ngân sách — thuế nộp thừa, **thuế GTGT được khấu trừ**); hàng tồn kho (NVL, CCDC, hàng hóa, thành phẩm, **hàng mua đang đi đường**); tài sản ngắn hạn khác (tạm ứng…).
  - **Tài sản dài hạn** (phần còn lại): phải thu dài hạn, TSCĐ, đầu tư tài chính dài hạn (công ty con, liên kết, góp vốn liên doanh dài hạn, cho vay dài hạn), bất động sản đầu tư (nắm giữ để cho thuê hoặc chờ tăng giá), tài sản dài hạn khác (chi phí trả trước dài hạn, XDCB dở dang, ký quỹ dài hạn).
- **Nợ phải trả:** nghĩa vụ **hiện tại** của DN phát sinh từ giao dịch, sự kiện **đã qua** mà DN phải thanh toán từ nguồn lực của mình (mua chịu, dịch vụ chưa trả, vay nợ, cam kết bảo hành, phải trả nhân viên, thuế phải nộp…). Thanh toán bằng: tiền, tài sản khác, cung cấp dịch vụ, thay thế bằng nghĩa vụ khác, chuyển thành VCSH. Chia **nợ ngắn hạn** (dưới 1 năm hoặc 1 chu kỳ KD — phải trả người bán, **người mua ứng trước**, phải trả CNV, phải nộp ngân sách…) và **nợ dài hạn** (trên 1 năm — vay dài hạn, nợ thuê tài chính…).
- **Vốn chủ sở hữu:** phần còn lại của tổng tài sản sau khi trừ nợ phải trả; DN **không phải cam kết thanh toán**. Chia 3 loại: **vốn góp**; **lợi nhuận chưa phân phối**; **nguồn vốn CSH khác** (các quỹ, XDCB, chênh lệch đánh giá lại tài sản, chênh lệch tỷ giá…). Một tài sản có thể hình thành từ nhiều nguồn và một nguồn có thể tài trợ nhiều tài sản.

![Sơ đồ phân loại Tài sản (ngắn hạn, dài hạn) và Nguồn vốn (Nợ phải trả, Vốn chủ sở hữu)](tai-lieu/hinh/h1-phan-loai-tai-san-nguon-von.png)

_Sơ đồ khái quát phân loại Tài sản và Nguồn vốn (Bài 1, mục 1.2.3.3), vẽ lại._

- **Doanh thu:** tổng giá trị lợi ích kinh tế DN thu được trong kỳ từ hoạt động SXKD thông thường, **làm tăng VCSH (trừ góp vốn)**. Doanh thu thường làm tăng một tài sản.
- **Chi phí:** toàn bộ khoản tiêu hao của tài sản được tiêu thụ hoặc dịch vụ được sử dụng trong quá trình kiếm doanh thu (lương, khấu hao, điện nước, vật liệu, bảo hiểm…); làm giảm VCSH (trừ rút vốn, phân phối lợi nhuận).
- **Kết quả kinh doanh:** chênh lệch giữa doanh thu và chi phí.

### 1.4. Phương trình kế toán

Phương trình kế toán cơ bản:

$$
\text{Tài sản} = \text{Nợ phải trả} + \text{Vốn chủ sở hữu}
$$

Phương trình kế toán mở rộng (tách các thành phần làm thay đổi vốn chủ sở hữu):

$$
\text{Tài sản} = \text{Nợ phải trả} + \underbrace{\text{Vốn góp} - \text{Rút vốn} + \text{Doanh thu} - \text{Chi phí} }_{\text{Vốn chủ sở hữu} }
$$

Các công thức suy ra:

$$
\text{Vốn chủ sở hữu} = \text{Tổng tài sản} - \text{Nợ phải trả}
$$

$$
\text{TS ngắn hạn} + \text{TS dài hạn} = \text{Nợ phải trả} + \text{Vốn chủ sở hữu}
$$

Dạng bài hay gặp: cho tài sản, nợ phải trả đầu kỳ, cuối kỳ và các khoản góp thêm, rút vốn, tìm lợi nhuận (hoặc ngược lại):

$$
\text{Lợi nhuận trong kỳ} = \text{VCSH cuối kỳ} - \text{VCSH đầu kỳ} - \text{Vốn góp thêm} + \text{Rút vốn}
$$

với VCSH mỗi thời điểm = Tài sản − Nợ phải trả. ⚠️ Công thức này suy từ phương trình mở rộng, bài giảng không viết riêng.

### 1.5. Nguyên tắc kế toán và chuẩn mực

- Yêu cầu đối với BCTC: khách quan, trung thực, kịp thời, đầy đủ, dễ hiểu, có thể so sánh được.
- **7 nguyên tắc kế toán được thừa nhận chung:**
  1. **Cơ sở dồn tích** — ghi sổ vào thời điểm **phát sinh**, không căn cứ thời điểm thực thu, thực chi tiền.
  2. **Hoạt động liên tục** — giả định DN tiếp tục hoạt động bình thường trong tương lai gần; nếu không thì lập BCTC trên cơ sở khác và phải giải thích.
  3. **Giá gốc** — tài sản ghi theo số tiền đã trả, phải trả hoặc giá trị hợp lý **tại thời điểm ghi nhận**; không được thay đổi trừ khi chuẩn mực quy định khác (giá thị trường tăng cũng không đánh giá lại).
  4. **Phù hợp** — ghi nhận doanh thu phải ghi nhận chi phí tương ứng tạo ra doanh thu đó (kể cả chi phí kỳ trước, chi phí phải trả liên quan).
  5. **Nhất quán** — chính sách, phương pháp kế toán áp dụng thống nhất ít nhất trong một kỳ kế toán năm; thay đổi phải giải trình lý do và ảnh hưởng trong thuyết minh.
  6. **Thận trọng** — lập dự phòng nhưng không quá lớn; không đánh giá cao tài sản, thu nhập; không đánh giá thấp nợ phải trả, chi phí; doanh thu chỉ ghi khi có bằng chứng chắc chắn, chi phí ghi khi có bằng chứng về khả năng phát sinh.
  7. **Trọng yếu** — thông tin trọng yếu nếu thiếu hoặc sai có thể làm sai lệch đáng kể BCTC; xét cả định lượng và định tính.
- **Chuẩn mực quốc tế:** ban hành từ **1973**; gồm IAS, IFRS, IPSAS, IFRS for SMEs, các hướng dẫn; **không có tính áp đặt pháp lý**, chỉ hiệu lực khi được viện dẫn theo luật quốc gia hoặc thỏa thuận các bên.
- **Chuẩn mực Việt Nam:** ban hành chính thức năm **2001**, xây dựng trên cơ sở chuẩn mực quốc tế; đến hết 2012 có **26 chuẩn mực**, đồng thời áp dụng trực tiếp **3 chuẩn mực quốc tế**.
- **Tổ chức ảnh hưởng nghề kế toán:** Bộ Tài chính (ở Việt Nam là cơ quan cao nhất ban hành chế độ, chuẩn mực, quy định hành nghề) và Hiệp hội nghề nghiệp (có nước ban hành chuẩn mực thay Bộ Tài chính).

### Khái niệm / con số cần thuộc

- Tài sản = Nợ phải trả + VCSH; VCSH = Tài sản − Nợ phải trả.
- Bảng cân đối kế toán: **thời điểm**; BC KQKD, BC VCSH, BC LCTT: **thời kỳ**.
- **Ứng trước cho người bán = tài sản** (phải thu); **người mua ứng trước = nợ phải trả**; thuế GTGT được khấu trừ = tài sản; thuế GTGT đầu ra chưa nộp = nợ phải trả; nợ lương người lao động = nợ phải trả; hàng mua đang đi đường = tài sản (hàng tồn kho).
- 7 nguyên tắc: dồn tích, hoạt động liên tục, giá gốc, phù hợp, nhất quán, thận trọng, trọng yếu.
- Chuẩn mực quốc tế 1973; Việt Nam 2001; 26 chuẩn mực VN + 3 chuẩn mực quốc tế áp dụng trực tiếp (hết 2012).

### 🎯 Đề hỏi gì

- **Đề thi mẫu:** "Khoản nào không phải tài sản" (đáp án: khoản nợ lương người lao động — là nợ phải trả); Đúng/Sai "Công nợ phải thu khách hàng trình bày trên báo cáo thu nhập" (Sai — trên Bảng cân đối kế toán); "Trả lương bằng tiền chỉ ảnh hưởng Bảng cân đối kế toán" (Sai — chi phí lương còn làm giảm lợi nhuận trên BC KQKD).
- **LTTN hệ thống:** đối tượng sử dụng thông tin bên trong/bên ngoài và họ cần thông tin gì; báo cáo nào cho biết thông tin gì (BCĐKT, BC VCSH, BC KQKD); khoản mục thuộc tài sản hay nguồn vốn (ứng trước, người mua ứng trước, thuế GTGT…); ghi nhầm khoản mục sang bên kia của BCĐKT thì tổng tài sản, nguồn vốn chênh bao nhiêu; tính lợi nhuận, VCSH từ tài sản, nợ đầu kỳ/cuối kỳ; tình huống nhận diện nguyên tắc (giá gốc khi giá thị trường thay đổi, dồn tích khi bán chịu, phù hợp khi trả trước tiền thuê nhiều năm, hoạt động liên tục…).
- **Câu ôn tập cuối bài:** khái niệm kế toán; phân biệt KTTC — KTQT — kế toán thuế; khái niệm tài sản, phân biệt ngắn hạn/dài hạn; nợ phải trả; VCSH và các bộ phận; công thức kế toán cơ bản và mở rộng. Bài tập: tìm ẩn số X, Y bằng phương trình kế toán; xếp các khoản mục vào TSNH, TSDH, NPT, VCSH.

---

## Bài 2: Ghi nhận trong hệ thống kế toán

**Mức độ ra thi: ⭐⭐⭐** (45 câu LTTN; nền tảng định khoản cho Phần III đề thi; đề thi mẫu có Đúng/Sai về kết cấu TK chi phí)

### 2.1. Quy trình kế toán và phân tích nghiệp vụ bằng phương trình kế toán

- **Quy trình kế toán (Hình 2.1):** Xác định (lựa chọn sự kiện kinh tế — nghiệp vụ) → Ghi chép (ghi chép, phân loại, tóm tắt) → Truyền đạt (lập báo cáo kế toán, phân tích và diễn giải cho người sử dụng).
- **Quá trình xác định nghiệp vụ (Hình 2.2):** tiêu chuẩn là tình hình tài chính (tài sản, nợ phải trả, VCSH) **có bị thay đổi không**. Ví dụ: thảo luận thiết kế sản phẩm với khách hàng tiềm năng — không ghi; mua máy tính, trả tiền thuê cửa hàng — có ghi. Thuê nhân viên, đặt hàng chưa phải nghiệp vụ kinh tế.
- Nghiệp vụ **bên ngoài** (giữa công ty và bên khác) và **bên trong** (nội bộ, ví dụ dùng nguyên liệu để sản xuất).
- **Tác động kép:** mỗi nghiệp vụ ảnh hưởng ít nhất 2 đối tượng, hai vế phương trình luôn cân bằng. Nếu một tài sản tăng thì (1) tài sản khác giảm, hoặc (2) nợ phải trả tăng, hoặc (3) VCSH tăng. Có 4 dạng biến động: TS tăng – TS giảm; NV tăng – NV giảm; TS tăng – NV tăng; TS giảm – NV giảm. ⚠️ Cách gọi "4 dạng" là tổng hợp, bài giảng trình bày qua ví dụ.
- **Ví dụ công ty ĐTN tháng 9/2012 (ngđ, Hình 2.3):**

| NV | Nội dung | Ảnh hưởng |
|---|---|---|
| (1) | Chủ sở hữu góp 15.000 tiền mặt | Tiền +15.000; Vốn đầu tư +15.000 (không phải doanh thu) |
| (2) | Mua thiết bị trả tiền 7.000 | Tiền −7.000; Thiết bị +7.000 (tổng TS không đổi) |
| (3) | Mua chịu văn phòng phẩm 1.600 | VPP +1.600; Phải trả +1.600 |
| (4) | Cung cấp dịch vụ thu tiền 1.200 | Tiền +1.200; Doanh thu +1.200 |
| (5) | Mua chịu quảng cáo 250 | Phải trả +250; Chi phí quảng cáo +250 (VCSH giảm) |
| (6) | Dịch vụ 3.500: thu tiền 1.500, khách nợ 2.000 | Tiền +1.500; Phải thu +2.000; Doanh thu +3.500 |
| (7) | Trả tiền thuê 600, lương 900, điện nước 200 | Tiền −1.700; Chi phí +1.700 |
| (8) | Trả nợ quảng cáo 250 | Tiền −250; Phải trả −250 (không ảnh hưởng VCSH, chi phí đã ghi ở NV5) |
| (9) | Thu nợ khách 600 | Tiền +600; Phải thu −600 (không ghi doanh thu lần nữa) |
| (10) | Chủ sở hữu rút 1.300 | Tiền −1.300; Rút vốn +1.300 (VCSH giảm, **không phải chi phí**) |
| Số dư | | Tiền 8.050 + Phải thu 1.400 + VPP 1.600 + Thiết bị 7.000 = **18.050** = Phải trả 1.600 + VCSH 16.450 |

⚠️ Bài giảng ghi NV6 không thống nhất (lời văn: tiền tăng 1.500, phải thu 2.000; bảng Hình 2.3 lại ghi ngược 2.000 tiền và 1.500 phải thu, dòng số dư tiền in 8.550/9.350). Số dư cuối cùng trên Bảng cân đối kế toán (tiền 8.050, phải thu 1.400) chỉ khớp với cách ghi tiền 1.500, phải thu 2.000 — bảng trên dùng cách này.

### 2.2. Tài khoản kế toán và phương pháp ghi sổ kép

- **Tài khoản kế toán:** công cụ ghi nhận biến động tăng, giảm của từng đối tượng kế toán cụ thể. Kết cấu đơn giản nhất gồm 3 yếu tố: **tên tài khoản, bên Nợ (bên trái), bên Có (bên phải)** — dạng chữ T. "Nợ", "Có" chỉ **vị trí ghi**, không mang nghĩa tăng hay giảm. Tổng số ghi bên Nợ là **số phát sinh Nợ**, bên Có là **số phát sinh Có**; **số dư** = bên tăng − bên giảm.

$$
\text{Số dư cuối kỳ} = \text{Số dư đầu kỳ} + \text{Số phát sinh tăng} - \text{Số phát sinh giảm}
$$

![Tài khoản chữ T Tiền mặt của công ty ĐTN: phát sinh Nợ 18.300, phát sinh Có 10.250, dư Nợ 8.050](tai-lieu/hinh/h2-tk-tien-dtn.png)

_Hình 2.5 vẽ lại: ghi các nghiệp vụ thu, chi tiền của ĐTN vào tài khoản chữ T Tiền mặt._

- **Phương pháp ghi sổ kép:** mỗi nghiệp vụ ghi vào ít nhất 2 tài khoản, ghi Nợ tài khoản này, ghi Có tài khoản khác với **số tiền ghi Nợ = số tiền ghi Có**; do đó sau khi ghi hết các nghiệp vụ, tổng phát sinh Nợ của mọi tài khoản = tổng phát sinh Có.
- **Nguyên tắc ghi Nợ/Có và số dư thông thường (Hình 2.6–2.14):**

![Quy luật ghi Nợ, ghi Có và số dư thông thường của 6 loại tài khoản](tai-lieu/hinh/h2-quy-luat-ghi-no-co.png)

_Hình 2.7–2.13 vẽ lại: TK Tài sản, Rút vốn, Chi phí tăng bên Nợ; TK Nợ phải trả, Vốn chủ sở hữu, Doanh thu tăng bên Có._

| Phương trình mở rộng | Tài sản | = Nợ phải trả | + Vốn góp | − Rút vốn | + Doanh thu | − Chi phí |
|---|---|---|---|---|---|---|
| Ghi bên Nợ | + | − | − | + | − | + |
| Ghi bên Có | − | + | + | − | + | − |
| Số dư thông thường | Nợ | Có | Có | Nợ | không có số dư cuối kỳ | không có số dư cuối kỳ |

- Lý do: Nợ phải trả, VCSH nằm ở vế phải phương trình nên ghi ngược với tài sản; doanh thu làm tăng VCSH nên ghi giống VCSH; chi phí và rút vốn làm giảm VCSH nên ghi ngược VCSH.
- **TK Rút vốn** làm giảm VCSH, **không phải tài khoản thuộc báo cáo kết quả kinh doanh** như Doanh thu, Chi phí.
- Số dư nằm ở bên bất thường là dấu hiệu sai sót (ví dụ TK Thiết bị dư Có); trường hợp đặc biệt được chấp nhận: TK Tiền gửi dư Có khi rút quá số dư (thấu chi).

### 2.3. Sổ nhật ký, sổ cái, bảng cân đối thử

- **Quy trình ghi sổ 3 bước (Hình 2.15):** (1) phân tích nghiệp vụ (căn cứ chứng từ: hóa đơn, séc, phiếu thu…) → (2) ghi sổ nhật ký → (3) chuyển số liệu từ nhật ký sang sổ cái.
- **Sổ nhật ký** (thường dùng sổ nhật ký chung): nơi nghiệp vụ được **ghi lần đầu**, theo **trình tự thời gian**; cột: ngày, tên TK và diễn giải, đối chiếu (tham chiếu), số tiền Nợ, số tiền Có. Tác dụng: thấy ảnh hưởng của từng nghiệp vụ; ghi theo thời gian; kiểm tra cân bằng Nợ–Có của từng bút toán. Cách ghi: TK ghi Nợ sát lề trái, TK ghi Có thụt vào, dòng diễn giải ngay dưới; cột "Đối chiếu" để trống cho tới khi chuyển sổ.
- **Bút toán giản đơn** (2 tài khoản: 1 Nợ, 1 Có) và **bút toán phức tạp** (từ 3 tài khoản trở lên; **TK ghi Nợ viết trước, TK ghi Có viết sau**). Ví dụ (Hình 2.17): mua xe tải 140 triệu, trả tiền 80, nợ 60 → Nợ TK Thiết bị 140 / Có TK Tiền 80, Có TK Phải trả người bán 60.
- **Sổ cái:** tập hợp mọi thông tin của **một tài khoản** cụ thể — biến động tăng, giảm và số dư hiện tại. Dạng phổ biến: **tài khoản 3 cột** (Nợ, Có, Số dư; số dư tính ngay sau mỗi nghiệp vụ). Thứ tự sổ cái theo trật tự BCTC: **Tài sản → Nợ phải trả → VCSH → Rút vốn → Doanh thu → Chi phí**; tài khoản được mã hóa bằng số hiệu (ví dụ 111 Tiền, 411 Vốn chủ sở hữu).
- **Chuyển sổ:** lấy số tiền ghi Nợ (Có) trên nhật ký ghi vào cột Nợ (Có) sổ cái của TK tương ứng, kèm ngày và trang nhật ký; rồi ghi số hiệu TK vào cột "Đối chiếu" trên nhật ký.
- **Bảng cân đối thử:** liệt kê các tài khoản đã dùng và **số dư** của chúng tại một thời điểm (thường cuối kỳ, **trước khi lập BCTC**), xếp theo thứ tự sổ cái; số dư Nợ ghi cột Nợ, số dư Có ghi cột Có; tổng hai cột phải bằng nhau. Ví dụ công ty ANP 30/6/2012: tổng Nợ = tổng Có = 28.700.
  - **Hạn chế:** chỉ kiểm tra **cân bằng số học**; vẫn cân bằng dù bỏ sót nghiệp vụ, ghi trùng (chuyển sổ hai lần), chuyển thiếu cả hai vế, ghi sai tài khoản hoặc sai số tiền ở cả hai vế, chuyển nhầm sổ cái. Bảng **không cân bằng** khi chỉ chuyển một vế, ghi hai vế khác số tiền, cộng sai số dư.

### 2.4. Tổng hợp ảnh hưởng của nghiệp vụ tới các báo cáo tài chính

![Mối quan hệ giữa 4 báo cáo tài chính của công ty ĐTN](tai-lieu/hinh/h2-quan-he-cac-bctc.png)

_Hình 2.22 vẽ lại: (1) lợi nhuận ròng của BC KQKD cộng vào BC VCSH; (2) VCSH cuối kỳ đưa vào Bảng cân đối kế toán; (3) số dư tiền trên BCĐKT khớp BC lưu chuyển tiền tệ._

- BC LCTT của ĐTN: HĐKD = thu tiền doanh thu 3.300 − trả nhà cung cấp, nhân viên 1.950 = 1.350; HĐĐT = mua thiết bị −7.000; HĐTC = vốn đầu tư 15.000 − rút vốn 1.300 = 13.700; tổng 8.050.

### Khái niệm / con số cần thuộc

- Bảng Nợ/Có: Tài sản (Nợ+/Có−), Nợ phải trả (Nợ−/Có+), VCSH (Nợ−/Có+), Rút vốn (Nợ+/Có−), Doanh thu (Nợ−/Có+), Chi phí (Nợ+/Có−).
- Doanh thu, Chi phí (và Xác định kết quả) là TK **tạm thời**, không có số dư cuối kỳ.
- Quy trình ghi sổ: phân tích → nhật ký → sổ cái; bảng cân đối thử lập trước BCTC, chỉ kiểm tra cân bằng số học.
- Bút toán phức tạp: từ 3 TK trở lên, Nợ viết trước, Có viết sau.

### 🎯 Đề hỏi gì

- **Đề thi mẫu:** Đúng/Sai "TK chi phí có kết cấu ngược với TK Vốn chủ sở hữu nhưng không có số dư" (Đúng — tăng ghi Nợ, cuối kỳ kết chuyển hết); "Mua vật tư … được ghi" (Nợ TK Vật tư — vật tư mua về là tài sản, không ghi thẳng chi phí).
- **Đề thi thật 13/6/2026:** Đúng/Sai "bảng cân đối thử cân Nợ = Có thì chính xác" (Sai: bỏ sót, ghi trùng, ghi nhầm tài khoản vẫn cân).
- **LTTN hệ thống:** định khoản cho trước làm tài sản, nguồn vốn biến đổi thế nào (TS tăng–NV tăng, TS tăng–TS giảm…); xác định nội dung kinh tế của định khoản (Nợ Vay dài hạn/Có Tiền mặt = trả nợ vay…); định khoản mua TSCĐ có thuế GTGT trả bằng tiền vay; tính số dư cuối kỳ của TK (hàng hóa, phải trả người bán, phải thu khách hàng); số dư, phát sinh bên Nợ của TK Lợi nhuận chưa phân phối; đặc điểm bảng cân đối thử, khi nào bảng không cân bằng; sổ nhật ký, sổ cái, chuyển sổ là gì.
- **Câu ôn tập cuối bài:** các bước của quy trình kế toán; sự kiện nào cần ghi sổ; các bước ghi sổ; nguyên tắc ghi sổ kép (ví dụ); tác dụng và hạn chế của bảng cân đối thử; ảnh hưởng của nghiệp vụ tới các BCTC. Bài tập: phân tích nghiệp vụ bằng phương trình kế toán; định khoản và phản ánh vào tài khoản chữ T; ghi nhầm "ứng trước cho người bán" sang nguồn vốn thì tổng tài sản, nguồn vốn chênh thế nào.

---

## Bài 3: Kế toán doanh thu, chi phí và xác định kết quả kinh doanh

**Mức độ ra thi: ⭐⭐⭐** (49 câu LTTN; chiếm nhiều câu trắc nghiệm nhất trong đề thi mẫu và là nội dung chính của **Phần III — 4 điểm**)

### 3.1. Doanh thu: khái niệm, phân loại

- **Doanh thu:** tổng giá trị lợi ích kinh tế DN đạt được từ hoạt động SXKD **thông thường**, góp phần làm tăng VCSH; phân biệt với chủ sở hữu góp thêm vốn (cũng tăng VCSH nhưng **không phải doanh thu**). Hoạt động phát sinh doanh thu: bán hàng hóa, sản phẩm; cung cấp dịch vụ; cho vay, cho thuê tài sản; đầu tư.
- **Doanh thu khác thu nhập khác:** thu nhập khác phát sinh **không thường xuyên**, quy mô nhỏ — thu thanh lý, nhượng bán TSCĐ, tiền phạt khách hàng vi phạm hợp đồng, tiền bảo hiểm bồi thường, thu khoản nợ đã xóa sổ.
- Ý nghĩa: từ phương trình mở rộng

$$
\text{Tài sản} = \text{Nợ phải trả} + \underbrace{\text{Vốn đầu tư của CSH} + \underbrace{(\text{Doanh thu} - \text{Chi phí})}_{\text{Lợi nhuận} } }_{\text{Vốn chủ sở hữu} }
$$

doanh thu là nguồn gốc tạo lợi nhuận — một bộ phận của VCSH; tăng doanh thu là tăng VCSH.

- **Phân loại:** 3 loại — doanh thu bán hàng; doanh thu cung cấp dịch vụ; tiền lãi, tiền bản quyền, cổ tức. Ở Việt Nam chia 2 nhóm: **doanh thu hoạt động kinh doanh thông thường** (bán hàng, dịch vụ, kể cả trợ cấp Nhà nước cho DN công ích) và **doanh thu hoạt động tài chính** (tiền bản quyền, lãi cho vay, lãi tiền gửi, lãi bán trả chậm, trả góp, lãi cho thuê tài chính, chênh lệch tỷ giá, lợi nhuận được chia, **chiết khấu thanh toán được hưởng khi mua hàng**).

### 3.2. Đo lường và ghi nhận doanh thu

- Doanh thu đo theo **giá trị hợp lý** của khoản đã thu hoặc sẽ thu, **sau khi trừ các khoản giảm trừ**; các khoản **thu hộ bên thứ ba** (thuế GTGT, thuế doanh thu) không phải lợi ích của DN nên loại khỏi doanh thu.
- **Các khoản giảm trừ doanh thu:** chiết khấu thương mại (khách mua nhiều lần, số lượng lớn); chiết khấu thanh toán (khách trả sớm trong hạn được chiết khấu); giảm giá hàng bán (hàng sai quy cách, phẩm chất, thời gian); doanh thu hàng bán bị trả lại.

$$
\text{Doanh thu thuần} = \text{Doanh thu} - \text{Các khoản giảm trừ doanh thu}
$$

- ⚠️ Mục 3.1.3 bài giảng xếp **chiết khấu thanh toán** vào giảm trừ doanh thu (đáp án LTTN cũng theo cách này), còn mục 3.2.5.1 liệt kê giảm trừ gồm chiết khấu thương mại, hàng bán bị trả lại, giảm giá hàng bán, thuế xuất khẩu, thuế TTĐB, thuế GTGT theo phương pháp trực tiếp. Khi làm trắc nghiệm, khoản **không phải** giảm trừ thường là: giá vốn hàng bán, chi phí vận chuyển, chi phí môi giới, thuế GTGT đầu ra (phương pháp khấu trừ).
- **Hai cơ sở ghi nhận:**

| | Cơ sở tiền | Cơ sở dồn tích |
|---|---|---|
| Ghi doanh thu, chi phí khi | Thực thu, thực chi tiền | Giao dịch phát sinh (hoàn thành giao hàng, dịch vụ), bất kể đã thu, chi tiền chưa |
| Ưu điểm | Đơn giản, khách quan cao | Đảm bảo nguyên tắc phù hợp, theo dõi được giao dịch kéo dài nhiều kỳ |
| Nhược điểm | Không ghi doanh thu đã phát sinh chưa thu tiền; vi phạm nguyên tắc phù hợp | Đôi khi kém khách quan, có phần chủ quan của nhà quản lý |
| Áp dụng | DN rất nhỏ, chủ yếu thu chi tiền | Hầu hết DN |

- Ví dụ Puma: hoàn thành giao hàng tháng 5, khách trả tiền tháng 6, chi phí vận chuyển trả ngay tháng 5 → cơ sở tiền: doanh thu tháng 6, chi phí tháng 5 (không phù hợp); cơ sở dồn tích: cả doanh thu và chi phí ghi tháng 5. ⚠️ Đề ví dụ trong bài giảng ghi "tháng 4/2012", lời giải lại dùng tháng 5, 6.
- **Nguyên tắc "Doanh thu thực hiện" (GAAP):** doanh thu được ghi nhận khi **quyền sở hữu hàng hóa, dịch vụ được chuyển giao và khách hàng chấp nhận thanh toán** — tức là ghi nhận doanh thu trên **cơ sở dồn tích**.
- **5 điều kiện ghi nhận doanh thu bán hàng:** đã chuyển giao phần lớn rủi ro, lợi ích gắn với quyền sở hữu; không còn nắm quyền quản lý, kiểm soát hàng; doanh thu xác định tương đối chắc chắn; đã hoặc sẽ thu được lợi ích kinh tế; xác định được chi phí liên quan.
- **Doanh thu cung cấp dịch vụ** ghi theo **phần công việc hoàn thành** vào ngày lập BCĐKT khi đồng thời: doanh thu xác định tương đối chắc chắn; có khả năng thu lợi ích; xác định được phần việc hoàn thành; xác định được chi phí đã phát sinh và chi phí để hoàn thành.

### 3.3. Phương pháp kế toán doanh thu

- **TK Doanh thu bán hàng và CCDV:** TK tạm thời, ghi tăng bên Có, giảm bên Nợ, không có số dư.
- **TK giảm trừ doanh thu** (Chiết khấu bán hàng, Giảm giá hàng bán, Hàng bán bị trả lại): TK điều chỉnh (contra-account) của TK doanh thu — ghi tăng bên **Nợ**, giảm bên Có, không có số dư. ⚠️ Bài giảng ghi tên "TK Chiết khấu mua hàng" trong danh sách này, nhưng ví dụ ngay sau đó dùng "Chiết khấu bán hàng" — tên đúng là chiết khấu **bán** hàng.
- **Các bút toán chủ yếu (ví dụ Sophan bán hàng cho Mit, giá bán 124 triệu, giá vốn 91 triệu):**

| Nghiệp vụ | Nợ | Có |
|---|---|---|
| Bán hàng — ghi doanh thu | Tiền / Phải thu khách hàng 124 | Doanh thu bán hàng 124 |
| Bán hàng — ghi giá vốn | Giá vốn hàng bán 91 | Hàng hóa, Thành phẩm 91 |
| Hàng bán bị trả lại (giá bán 11, giá vốn 5,7) | Hàng bán bị trả lại 11; Hàng hóa 5,7 | Tiền / Phải thu KH 11; Giá vốn hàng bán 5,7 |
| Giảm giá hàng bán 2,5 | Giảm giá hàng bán 2,5 | Tiền / Phải thu KH 2,5 |
| Chiết khấu bán hàng (thanh toán sớm) 1,2 | Chiết khấu bán hàng 1,2 | Tiền 1,2 |
| Bán chịu có thuế GTGT | Phải thu khách hàng (tổng giá thanh toán) | Doanh thu (giá chưa thuế); Thuế GTGT phải nộp |
| Nhận lãi trái phiếu | Tiền gửi ngân hàng | Doanh thu về lãi trái phiếu (doanh thu tài chính) |
| Lãi dồn tích cuối kỳ chưa nhận | Phải thu về lãi trái phiếu | Doanh thu về lãi trái phiếu |
| Nhận cổ tức bằng tiền | Tiền | Doanh thu cổ tức |
| Bán chứng khoán có lãi (thu 210, giá mua 195) | Tiền gửi ngân hàng 210 | Chứng khoán 195; Lãi nhượng bán chứng khoán 15 |

- Ví dụ lãi trái phiếu Sophan: 50 trái phiếu × mệnh giá 10 triệu × 8% × 1/2 = 20 triệu mỗi kỳ nửa năm. ⚠️ Bảng bút toán ngày 1/1/2013 trong bài giảng ghi "Có Doanh thu về lãi trái phiếu", trong khi lời văn ghi đúng là "Có Phải thu về lãi trái phiếu" (lãi 6 tháng cuối đã ghi doanh thu ngày 31/12).
- **Bút toán điều chỉnh cuối kỳ liên quan doanh thu:**
  - **Doanh thu nhận trước** (đã thu tiền cho hợp đồng nhiều kỳ): khi nhận tiền ghi Nợ Tiền / Có Doanh thu nhận trước (**nợ phải trả**); cuối kỳ phân bổ phần đã thực hiện: Nợ Doanh thu nhận trước / Có Doanh thu. Ví dụ Comin nhận trước 45 triệu, đã làm 1/3 → Nợ DT nhận trước 15 / Có DT 15.
  - **Doanh thu phải thu** (đã cung cấp nhưng chưa thu tiền): Nợ Phải thu khách hàng / Có Doanh thu. Ví dụ Comin xong quảng cáo cho Beal 100 triệu.
- **Bút toán khóa sổ doanh thu:** kết chuyển các khoản giảm trừ (Nợ Doanh thu / Có các TK giảm trừ) để ra doanh thu thuần; rồi kết chuyển doanh thu thuần (Nợ Doanh thu / Có Xác định kết quả).

### 3.4. Chi phí: khái niệm, phân loại, ghi nhận

- **Chi phí:** toàn bộ hao tổn về nhân lực, vật lực thuộc nguồn đầu vào đã tiêu dùng cho SXKD mà DN phải gánh chịu.
- **Chi phí sản xuất (chi phí sản phẩm)** — chỉ có ở DN sản xuất, tạo nên giá thành sản phẩm (hoàn thành hoặc dở dang), gồm 3 khoản (Hình 3-1):
  - chi phí **nguyên liệu trực tiếp**;
  - chi phí **nhân công trực tiếp** (ví dụ lương công nhân sản xuất máy tính);
  - chi phí **sản xuất chung** (khấu hao nhà xưởng, lương người trông coi, giám sát phân xưởng, điện nước phân xưởng…). ⚠️ Các ví dụ sản xuất chung là suy ra từ đề thi mẫu và LTTN, bài giảng chỉ nêu tên khoản mục.
- **Chi phí thời kỳ (chi phí phi sản xuất)** — có ở cả DN sản xuất và thương mại dịch vụ, gắn với doanh thu của kỳ phát sinh, trừ thẳng khi xác định lợi nhuận: **chi phí bán hàng** và **chi phí quản lý doanh nghiệp** (hành chính). Ví dụ đề thi mẫu: lương người giám sát **bộ phận kế toán chi phí** là chi phí thời kỳ (thuộc quản lý doanh nghiệp), còn lương người giám sát bộ phận sản xuất, người trông coi phân xưởng, công nhân sản xuất là chi phí sản xuất.
- **4 nguyên tắc ghi nhận, đo lường chi phí:**
  - **Nguyên tắc tiền:** ghi theo số tiền thực của giao dịch dù chưa trả hết — mua NVL dùng ngay 2.500 USD, đã trả 2.000 USD → chi phí NVL là 2.500 USD.
  - **Dồn tích:** ghi khi phát sinh, không gắn dòng tiền — chi phí lương ghi khi tính lương phải trả, không phải khi chi tiền.
  - **Phù hợp:** chi phí ghi tương ứng với doanh thu cùng kỳ — thiết bị 100.000 USD dùng 5 năm, khấu hao đường thẳng thì chi phí năm đầu là 100.000 / 5 = 20.000 USD. ⚠️ Bài giảng in kết quả 2.000 là nhầm chữ số (đáp án LTTN câu 117 cùng dạng: 100 triệu / 5 năm = 20 triệu); 100.000 / 5 = 20.000.
  - **Trọng yếu:** bỏ qua phân bổ với khoản nhỏ — công cụ dụng cụ giá trị nhỏ tính một lần vào chi phí (đối lập phần nào với nguyên tắc phù hợp).
- **Giá vốn hàng bán:** giá vốn của số hàng đã tiêu thụ (DN sản xuất: giá thực tế thành phẩm xuất kho; DN thương mại: giá thực tế hàng hóa xuất bán được khách chấp nhận). Ghi: Nợ Giá vốn hàng bán / Có Hàng hóa, Thành phẩm, Hàng gửi bán; cuối kỳ: Nợ Xác định kết quả / Có Giá vốn hàng bán.
- **Chi phí bán hàng:** lương và các khoản trích của nhân viên bán hàng, đóng gói, vận chuyển; vật liệu đóng gói, nhiên liệu vận chuyển hàng bán; CCDC, khấu hao TSCĐ bộ phận bán hàng; bảo hành sản phẩm; dịch vụ mua ngoài (thuê kho bãi, bốc vác, hoa hồng đại lý); quảng cáo, chào hàng, tiếp khách bộ phận bán hàng.
- **Chi phí quản lý doanh nghiệp:** lương và các khoản trích của nhân viên quản lý; vật liệu, CCDC, khấu hao TSCĐ, dịch vụ mua ngoài, chi bằng tiền khác cho bộ phận QLDN.
- Hai TK này: bên Nợ tập hợp chi phí phát sinh, bên Có ghi giảm và kết chuyển cuối kỳ, **không có số dư**.

### 3.5. Xác định kết quả kinh doanh

**Kết quả kinh doanh** (lợi nhuận) là phần còn lại của doanh thu, thu nhập sau khi trừ chi phí, thuế theo quy định; tổng hợp từ hoạt động bán hàng, CCDV, hoạt động tài chính và hoạt động khác.

$$
\text{Doanh thu thuần} = \text{Tổng doanh thu bán hàng} - \text{Các khoản giảm trừ doanh thu}
$$

$$
\text{Lợi nhuận gộp} = \text{Doanh thu thuần} - \text{Giá vốn hàng bán}
$$

$$
\begin{aligned}
\text{LN từ hoạt động kinh doanh} = \; & \text{Lợi nhuận gộp} + \text{Doanh thu hoạt động tài chính} - \text{Chi phí tài chính} \\
& - \text{Chi phí bán hàng} - \text{Chi phí quản lý doanh nghiệp}
\end{aligned}
$$

$$
\text{Lợi nhuận khác} = \text{Thu nhập khác} - \text{Chi phí khác}
$$

$$
\text{Tổng lợi nhuận trước thuế} = \text{LN từ hoạt động kinh doanh} + \text{Lợi nhuận khác}
$$

$$
\text{Lợi nhuận sau thuế TNDN} = \text{Tổng lợi nhuận trước thuế} - \text{Chi phí thuế TNDN}
$$

- **Doanh thu tài chính:** lãi tiền gửi, lãi cho vay, lãi bán trả chậm, trả góp, lãi mua bán chứng khoán, chiết khấu thanh toán được hưởng khi mua hàng. **Chi phí tài chính:** lỗ liên doanh, lỗ chuyển nhượng vốn; lãi tiền vay phải trả; lãi trái phiếu phát hành.
- **Thu nhập khác:** thu nhượng bán, thanh lý TSCĐ; thuế được Nhà nước giảm; tiền thưởng của khách hàng không tính vào doanh thu; quà biếu, tặng. **Chi phí khác:** giá trị còn lại và chi phí của TSCĐ nhượng bán, thanh lý; tiền phạt vi phạm hợp đồng; chi phí do ghi nhầm, bỏ sót.
- **TK Xác định kết quả kinh doanh** (không có số dư cuối kỳ):
  - Bên Nợ: kết chuyển giá vốn hàng bán, chi phí tài chính, chi phí bán hàng, chi phí QLDN, chi phí khác, chi phí thuế TNDN; **kết chuyển lãi**.
  - Bên Có: kết chuyển doanh thu thuần bán hàng và CCDV, doanh thu thuần hoạt động tài chính, thu nhập khác, ghi giảm chi phí thuế TNDN; **kết chuyển lỗ**.

![Sơ đồ kế toán xác định kết quả kinh doanh: kết chuyển chi phí, doanh thu sang TK Xác định kết quả và kết chuyển lãi, lỗ](tai-lieu/hinh/h3-so-do-xac-dinh-kqkd.png)

_Hình 3.2 và 3.3 vẽ lại. ⚠️ Phần giải thích của bài giảng ghi "(4): kết chuyển chi phí thuế TNDN", nhưng trên sơ đồ mũi tên (4) đi từ TK Chi phí QLDN — đề cương theo sơ đồ: (4) là kết chuyển chi phí QLDN._

| Bút toán kết chuyển cuối kỳ | Nợ | Có |
|---|---|---|
| Kết chuyển giảm trừ doanh thu | Doanh thu bán hàng | Chiết khấu, Giảm giá, Hàng bán bị trả lại |
| (7) (8) (9) Kết chuyển doanh thu thuần, DT tài chính, thu nhập khác | Doanh thu bán hàng; DT tài chính; Thu nhập khác | Xác định kết quả |
| (1)–(6a) Kết chuyển chi phí | Xác định kết quả | Giá vốn; CP tài chính; CP bán hàng; CP QLDN; CP khác; CP thuế TNDN |
| (10a) Kết chuyển **lãi** (tổng Có > tổng Nợ) | Xác định kết quả | **Lợi nhuận chưa phân phối** |
| (10b) Kết chuyển **lỗ** (tổng Nợ > tổng Có) | Lợi nhuận chưa phân phối | Xác định kết quả |

- Lãi được kết chuyển sang **Lợi nhuận chưa phân phối** (một bộ phận VCSH), không kết chuyển thẳng vào TK Vốn chủ sở hữu hay TK Doanh thu.

### 3.6. Bài tập tổng hợp (Phần III đề thi): xác định KQKD, kết chuyển, lập Bảng cân đối kế toán

Đề thi mẫu (cả Đề số 1 và Đề số 2 cùng số liệu, ĐVT 1.000đ) cho tổng số phát sinh Nợ, Có của các tài khoản tại 31/12/20X7. Các bước làm:

1. **Tách tài khoản:** TK doanh thu, thu nhập (dư Có: DT bán hàng 568.900, DT tài chính 13.000) và TK chi phí (dư Nợ: giá vốn 308.500, CP bán hàng 56.500, CP QLDN 116.000, CP tài chính 32.080) dùng để xác định kết quả; các TK còn lại là TK tài sản, nguồn vốn đưa lên Bảng cân đối kế toán.
2. **Xác định kết quả:** Tổng doanh thu = 581.900; tổng chi phí = 513.080; **lãi 68.820**. Có thể trình bày theo các chỉ tiêu: doanh thu thuần 568.900 − giá vốn 308.500 = lợi nhuận gộp 260.400; + DT tài chính 13.000 − CP tài chính 32.080 − CP bán hàng 56.500 − CP QLDN 116.000 = **68.820**. (Đề không cho thuế TNDN nên dừng ở lợi nhuận trước thuế.)
3. **Bút toán kết chuyển:** Nợ DT bán hàng 568.900, Nợ DT tài chính 13.000 / Có XĐKQ 581.900; Nợ XĐKQ 513.080 / Có Giá vốn 308.500, Có CP bán hàng 56.500, Có CP QLDN 116.000, Có CP tài chính 32.080; Nợ XĐKQ 68.820 / Có Lợi nhuận chưa phân phối 68.820.

![Sơ đồ kết chuyển của bài tập đề thi mẫu: lãi 68.820 kết chuyển sang Lợi nhuận chưa phân phối](tai-lieu/hinh/h3-ket-chuyen-de-thi-mau.png)

_Sơ đồ chữ T các bút toán kết chuyển của đề thi mẫu Phần III._

**Dạng đề thi thật 13/6/2026 (5 điểm, xem [de-thi-that.md](de-thi-that.md), câu 222, 228, 232, 235):** cho **bảng số dư** cuối năm có một số liệu X bị thiếu và 2–3 nghiệp vụ quên ghi sổ.

1. **Tìm X:** tổng dư Nợ = tổng dư Có. Lợi nhuận chưa phân phối ghi trong ngoặc là **lỗ**, cộng vào bên Nợ; hao mòn TSCĐ nằm bên Có.
2. **Định khoản nghiệp vụ bỏ sót:** lãi vay chưa ghi (Nợ Chi phí lãi vay / Có Lãi vay phải trả, tính gốc × lãi suất × số tháng/12); hoàn ứng (Nợ Chi phí, Nợ Tiền mặt / Có Tạm ứng); khấu hao TSCĐ mua giữa năm (tính từ tháng mua, ví dụ 1/8 → 5 tháng); bán hàng gửi bán (doanh thu, giá vốn ghi Có Hàng gửi bán). Kết chuyển doanh thu, chi phí vừa ghi sang Xác định KQKD, lãi hoặc lỗ sang Lợi nhuận chưa phân phối.
3. **Lập lại Bảng cân đối kế toán:** cộng trừ các số dư theo bút toán bổ sung; hao mòn TSCĐ ghi âm bên tài sản; lỗ ghi âm trong vốn chủ sở hữu; kiểm tra tổng tài sản = tổng nguồn vốn.

4. **Lập Bảng cân đối kế toán:** tài sản lấy số dư Nợ các TK tài sản; **Hao mòn TSCĐ (dư Có) ghi âm ở phần tài sản**, trừ vào nguyên giá TSCĐ; nguồn vốn lấy số dư Có các TK nợ phải trả, VCSH; **Lợi nhuận chưa phân phối = 0 + 68.820**. Kiểm tra: Tổng tài sản = 8.500 + 24.700 + 40.000 + 15.600 + (910.000 − 134.080) + 260.900 = **1.125.620** = Tổng nguồn vốn = 34.000 + 67.000 + 60.000 + 445.800 + 450.000 + 68.820. Lời giải đầy đủ ở [ngân hàng câu 212](ngan-hang-cau-hoi.md).

### 3.7. Trình bày trên báo cáo tài chính

- **Báo cáo thu nhập một bước** (Hình 3.4): hai nhóm — tổng doanh thu và thu nhập; tổng chi phí → lợi nhuận thuần. **Nhiều bước** (Hình 3.5): doanh thu thuần → trừ giá vốn = lợi nhuận gộp → trừ chi phí hoạt động = lợi nhuận từ bán hàng, CCDV → cộng thu nhập khác, trừ chi phí khác = lợi nhuận thuần.
- DN sản xuất khác DN thương mại dịch vụ ở **Giá vốn hàng bán** (BC KQKD) và **hàng tồn kho trong tài sản ngắn hạn** (BCĐKT).

Giá vốn hàng bán của DN thương mại dịch vụ:

$$
\text{Giá vốn hàng bán} = \text{Tồn kho đầu kỳ} + \text{Giá trị hàng hóa thu mua trong kỳ} - \text{Tồn kho cuối kỳ}
$$

Giá vốn hàng bán của DN sản xuất:

$$
\text{Giá vốn hàng bán} = \text{Tồn kho SP hoàn thành đầu kỳ} + \text{Giá trị SP sản xuất trong kỳ} - \text{Tồn kho SP hoàn thành cuối kỳ}
$$

Giá trị sản phẩm sản xuất trong kỳ (đề thi mẫu Đề 1 câu 10) và nguyên vật liệu trực tiếp đã dùng (LTTN):

$$
\text{Giá trị SP sản xuất trong kỳ} = \text{SP dở dang đầu kỳ} + \text{Tổng chi phí sản xuất} - \text{SP dở dang cuối kỳ}
$$

$$
\text{NVL trực tiếp đã sử dụng} = \text{Tồn kho NVL thô đầu kỳ} + \text{NVL mua trong kỳ} - \text{Tồn kho NVL thô cuối kỳ}
$$

⚠️ Hai công thức cuối không có trong bài giảng (bài giảng chỉ nói giá trị SP sản xuất "được chú thích riêng"); lấy theo đáp án đề thi mẫu và LTTN.

- Ví dụ Hình 3.6 (đơn vị USD): DN thương mại: tồn đầu 70.000 + mua 650.000 = hàng hiện có 720.000 − tồn cuối 400.000 = giá vốn 320.000. DN sản xuất: thành phẩm đầu kỳ 90.000 + giá trị SP sản xuất 370.000 = 460.000 − thành phẩm cuối kỳ 80.000 = giá vốn 380.000.
- **Hàng tồn kho của DN sản xuất có 3 khoản mục** (Hình 3-7), DN thương mại chỉ có 1 khoản mục hàng tồn kho:

| Khoản mục | Trình bày |
|---|---|
| Tồn kho sản phẩm cuối (thành phẩm) | Sản phẩm đã hoàn thành, sẵn sàng tiêu thụ — tương đương "hàng tồn kho" của DN thương mại |
| Tồn kho sản phẩm dở dang | Sản phẩm đã bắt đầu sản xuất nhưng chưa hoàn thành |
| Tồn kho nguyên vật liệu thô | Nguyên liệu thô hiện có |

- Trên BCĐKT DN sản xuất xếp hàng tồn kho **theo tính thanh khoản**: **sản phẩm cuối → sản phẩm dở dang → nguyên liệu thô** (Hình 3-8: 80.000; 25.200; 22.800; cộng 128.000).

### Khái niệm / con số cần thuộc

- Doanh thu thuần, lợi nhuận gộp, LN từ HĐKD, LN khác, LN trước thuế, LN sau thuế (các công thức trên).
- "Doanh thu thực hiện" = ghi nhận doanh thu trên cơ sở dồn tích (khi chuyển giao quyền sở hữu và khách chấp nhận thanh toán).
- Nhận trước tiền → **Doanh thu nhận trước** (nợ phải trả), định kỳ điều chỉnh vào doanh thu; ghi hết vào doanh thu ngay thì lợi nhuận kỳ đó bị **phóng đại** (ví dụ nhận 12 triệu cho 12 tháng, ghi hết tháng 2 → lợi nhuận tháng 2 tăng thêm 11 triệu).
- Chi phí sản xuất: NVL trực tiếp, nhân công trực tiếp, sản xuất chung; chi phí thời kỳ: bán hàng, QLDN.
- Lãi: Nợ XĐKQ / Có LN chưa phân phối; lỗ: ngược lại.
- Thứ tự hàng tồn kho DN sản xuất trên BCĐKT: thành phẩm, dở dang, nguyên liệu thô.

### 🎯 Đề hỏi gì

- **Đề thi mẫu:** nhận trước tiền hợp đồng → Nợ Tiền / Có Doanh thu nhận trước; tiền nhận cho hợp đồng 3 năm → doanh thu nhận trước, định kỳ điều chỉnh vào doanh thu; ghi hết 12 triệu nhận trước vào doanh thu tháng 2 → lợi nhuận tháng 2 tăng thêm 11 triệu; "Doanh thu thực hiện" = ghi nhận doanh thu trên cơ sở dồn tích; khoản không phải giảm trừ doanh thu (chi phí môi giới); dịch vụ hoàn thành tháng 1, thu tiền tháng 2 → doanh thu tháng 1; chi phí sản xuất trực tiếp (lương công nhân sản xuất); chi phí thời kỳ (lương giám sát bộ phận kế toán chi phí); thứ tự 3 khoản mục tồn kho trên BCĐKT; công thức giá trị sản phẩm sản xuất trong kỳ; Đúng/Sai "doanh thu trình bày trên BC KQKD" (Đúng); **Phần III: xác định KQKD, bút toán kết chuyển, lập BCĐKT**.
- **Đề thi thật 13/6/2026:** Đúng/Sai chiết khấu thanh toán tính trên giá gốc hàng tồn kho (Sai, tính trên số tiền thanh toán), xóa sổ nợ xấu trực tiếp dùng rộng rãi (Sai, vi phạm nguyên tắc phù hợp); **Phần III (5 điểm): bảng số dư thiếu X → tìm X, định khoản nghiệp vụ bỏ sót, lập lại Bảng cân đối kế toán** (xem mục 3.6).
- **LTTN hệ thống:** khoản giảm trừ doanh thu, doanh thu thuần (tính với chiết khấu thương mại, giảm giá, hàng bán bị trả lại); nghiệp vụ nào phát sinh doanh thu (góp vốn, vay tiền, nhận trước tiền không phải doanh thu); cho thuê nhà nhận trước tiền nhiều năm; chiết khấu thanh toán được hưởng khi mua hàng là doanh thu tài chính (Nợ Phải trả người bán / Có DT tài chính); chi phí nào không thuộc CP QLDN, CP bán hàng; giá vốn hàng bán DN sản xuất; NVL trực tiếp sử dụng; bút toán kết chuyển lãi.
- **Câu ôn tập cuối bài:** khái niệm, bản chất doanh thu, thu nhập, chi phí; tiêu chuẩn ghi nhận; trình tự kế toán doanh thu, chi phí; nguyên tắc doanh thu thực hiện, nguyên tắc phù hợp; chi phí sản phẩm và chi phí thời kỳ; giá vốn DN thương mại và DN sản xuất. Bài tập: tính chỉ tiêu còn thiếu trên báo cáo thu nhập; định khoản doanh thu có thuế GTGT, chiết khấu thanh toán, giảm giá, lãi góp vốn, doanh thu nhận trước.

---

## Bài 4: Kế toán tài sản

**Mức độ ra thi: ⭐⭐⭐** (49 câu LTTN — ngang Bài 3; đề thi mẫu có 4 câu TSCĐ, khấu hao, giá gốc hàng nhập kho, ứng trước cho người bán)

### 4.1. Tài sản ngắn hạn và kế toán tiền, công nợ phải thu

- **Tài sản ngắn hạn:** dự tính thực hiện (bán, tiêu dùng, chuyển thành tiền) trong 12 tháng hoặc một chu kỳ kinh doanh: tiền (thanh khoản cao nhất), đầu tư tài chính ngắn hạn, các khoản phải thu, hàng tồn kho, tài sản ngắn hạn khác (tạm ứng, chi phí trả trước, ký quỹ ngắn hạn).
- **Kế toán tiền:** TK Tiền mặt (bên Nợ tăng, bên Có giảm, dư Nợ); TK Tiền gửi ngân hàng kết cấu tương tự.
  - Thu tiền: bán hàng thu ngay, rút TGNH về quỹ, thu nợ khách hàng hoặc khách ứng trước, thu bồi thường, thu lãi, nhận góp vốn bằng tiền.
  - Chi tiền: mua vật tư, hàng hóa; gửi tiền vào ngân hàng; trả nợ, ứng trước cho người bán; chi bồi thường; chi lãi vay; trả lại vốn góp.
  - Ví dụ: bán hàng thu tiền mặt 33.000 gồm thuế GTGT 10% → Nợ Tiền mặt 33.000 / Có Doanh thu 30.000, Có Thuế GTGT đầu ra 3.000. Mua hàng 88.000 gồm thuế → Nợ Hàng hóa 80.000, Nợ Thuế GTGT đầu vào 8.000 / Có Tiền mặt 88.000. Rút TGNH về quỹ 16.000 → Nợ Tiền mặt / Có TGNH.
- **Kế toán phải thu khách hàng:** phát sinh khi thời điểm bán và thu tiền không trùng nhau; theo dõi chi tiết từng người mua, **không bù trừ**. Dùng 2 TK: **Phải thu khách hàng** (TK tài sản, dư Nợ) và **Người mua (khách hàng) ứng trước** (TK nợ phải trả, dư Có).

| Nghiệp vụ | Nợ | Có |
|---|---|---|
| Bán chịu | Phải thu khách hàng (tổng thanh toán) | Doanh thu (giá chưa thuế); Thuế GTGT phải nộp |
| Khách trả nợ | Tiền | Phải thu khách hàng |
| Khách ứng trước | Tiền | Người mua ứng trước |
| Giao hàng trừ vào tiền ứng trước | Người mua ứng trước | Doanh thu; Thuế GTGT phải nộp |
| Hàng giao lớn hơn tiền ứng trước | Người mua ứng trước (số đã ứng); Phải thu khách hàng (phần còn thiếu) | Doanh thu; Thuế GTGT phải nộp |
| Trả lại tiền thừa đã ứng | Người mua ứng trước | Tiền |

### 4.2. Kế toán hàng tồn kho

- **Hàng tồn kho:** tài sản ngắn hạn hữu hình, luân chuyển qua kho, (a) giữ để bán, (b) đang sản xuất để bán, (c) dùng cho sản xuất để bán. Gồm: hàng hóa (kể cả hàng mua đang đi đường, hàng gửi bán, hàng gia công); thành phẩm tồn kho, gửi bán; sản phẩm dở dang; NVL, CCDC.
- **Hai phương pháp theo dõi:** **kê khai thường xuyên** (theo dõi liên tục hàng tồn kho và giá vốn) và **kiểm kê định kỳ** (không theo dõi thường xuyên, kiểm kê cuối kỳ rồi tính ngược giá vốn hàng xuất).
- **Giá gốc hàng nhập kho:** gồm chi phí mua, chi phí chế biến và chi phí liên quan trực tiếp để có hàng ở địa điểm, trạng thái hiện tại.

$$
\text{Giá gốc hàng mua} = \text{Giá mua} + \text{Thuế không được hoàn lại} + \text{Chi phí vận chuyển, bốc xếp, bảo quản} - \text{Chiết khấu thương mại, giảm giá}
$$

- Thuế GTGT được khấu trừ **không** tính vào giá gốc; chi phí vận chuyển do **bên bán chịu** thì người mua **không** cộng vào giá gốc. Ví dụ đề thi mẫu: giá mua 220.000 chưa thuế GTGT 10%, vận chuyển 30.000 do bên bán chịu → giá gốc **220.000**.
- **4 phương pháp tính giá xuất kho** (áp dụng nhất quán trong niên độ):
  1. **Giá đích danh** — xuất lô nào lấy đơn giá lô đó; áp dụng khi ít mặt hàng, giá trị lớn, nhận diện được.
  2. **Nhập trước – xuất trước (FIFO)** — giá xuất theo lô nhập trước; tồn cuối kỳ theo giá lô nhập sau.
  3. **Nhập sau – xuất trước (LIFO)** — giá xuất theo lô nhập sau; tồn cuối kỳ theo giá lô nhập trước. Khi giá tăng, LIFO làm giá trị xuất tăng, tồn kho giảm.
  4. **Bình quân** — tính theo cả kỳ dự trữ hoặc sau mỗi lần nhập:

$$
\text{Đơn giá bình quân} = \frac{\text{Giá trị tồn đầu kỳ} + \text{Giá trị nhập trong kỳ} }{\text{Số lượng tồn đầu kỳ} + \text{Số lượng nhập trong kỳ} }
$$

$$
\text{Giá thực tế hàng xuất kho} = \text{Số lượng xuất} \times \text{Đơn giá bình quân}
$$

- **Ví dụ DN Tân Trúc (bột mì):** tồn 1/1: 3.000 kg × 100; nhập 5/1: 6.000 kg × 108; xuất 7/1: 3.500 kg; xuất 8/1: 2.500 kg; nhập 15/1: 3.000 kg × 90; xuất 18/1: 3.000 kg; tồn cuối 3.000 kg.

| Ngày xuất | FIFO | LIFO |
|---|---|---|
| 7/1 (3.500 kg) | 3.000 × 100 + 500 × 108 = 354.000 | 3.500 × 108 = 378.000 |
| 8/1 (2.500 kg) | 2.500 × 108 = 270.000 | 2.500 × 108 = 270.000 |
| 18/1 (3.000 kg) | 3.000 × 108 = 324.000 | 3.000 × 90 = 270.000 |
| Tồn cuối 3.000 kg | 3.000 × 90 = 270.000 | 3.000 × 100 = 300.000 |

- Ví dụ bình quân cả kỳ (bài giảng đổi số liệu: xuất 7/1 3.500 kg, 8/1 2.500 kg, 18/1 2.000 kg, tồn cuối 4.000 kg):

$$
\text{Đơn giá bình quân} = \frac{3.000 \times 100 + 6.000 \times 108 + 3.000 \times 90}{3.000 + 6.000 + 3.000} = \frac{1.218.000}{12.000} = 101{,}5
$$

Xuất 7/1: 3.500 × 101,5 = 355.250; 8/1: 2.500 × 101,5 = 253.750; 18/1: 2.000 × 101,5 = 203.000; tồn cuối 4.000 × 101,5 = 406.000.
- **Ảnh hưởng tới lợi nhuận (LTTN):** giá **tăng** → LIFO cho giá vốn cao hơn, **lợi nhuận nhỏ hơn FIFO**; giá **giảm** → FIFO cho giá vốn cao hơn, **lợi nhuận FIFO nhỏ hơn LIFO**. Hàng tồn cuối kỳ bị đánh giá thấp → giá vốn cao lên → lợi nhuận thấp đi.
- **Tài khoản và bút toán** (TK Hàng hóa, Thành phẩm, Nguyên vật liệu, Hàng mua đang đi đường, Hàng gửi bán — bên Nợ tăng, bên Có giảm, dư Nợ):

| Nghiệp vụ | Nợ | Có |
|---|---|---|
| Mua hàng nhập kho | NVL / Hàng hóa (giá gốc); Thuế GTGT đầu vào | Tiền / Phải trả người bán |
| Cuối kỳ hàng chưa về | Hàng mua đang đi đường; Thuế GTGT đầu vào | Tiền / Phải trả người bán |
| Kỳ sau hàng về nhập kho | NVL / Hàng hóa | Hàng mua đang đi đường |
| Trả lại hàng mua, chiết khấu TM, giảm giá hàng mua | Tiền / Phải trả người bán | NVL / Hàng hóa; Thuế GTGT đầu vào |
| Xuất NVL cho sản xuất | Chi phí sản xuất | NVL |
| Xuất bán (đã tiêu thụ) | Giá vốn hàng bán | Hàng hóa / Thành phẩm |
| Xuất gửi bán (chưa tiêu thụ) | Hàng gửi bán | Hàng hóa / Thành phẩm |

- ⚠️ Ví dụ cuối mục 4.1.4.5 của bài giảng có lỗi: DN thương mại nhưng ghi "Nợ TK Nguyên vật liệu"; ghi ngày xuất 7/1 xuất 3.500 kg nhưng tính 5.000 kg; giá vốn 5.000 kg theo FIFO phải là 3.000 × 100 + 2.000 × 108 = **516.000**, không phải 5.000 × 108 = 540.000 như bài giảng. Doanh thu đúng: 5.000 × 150 = 750.000, thuế GTGT 75.000, phải thu 825.000.

### 4.3. Tài sản cố định hữu hình — ghi nhận, nguyên giá

- **TSCĐ hữu hình:** có hình thái vật chất, DN nắm giữ để dùng cho SXKD, thỏa **4 tiêu chuẩn**: chắc chắn thu được lợi ích kinh tế tương lai; nguyên giá xác định đáng tin cậy; thời gian sử dụng **từ 1 năm trở lên**; đủ tiêu chuẩn giá trị theo quy định.
- **Nguyên giá:** toàn bộ chi phí DN bỏ ra để có tài sản và đưa vào **trạng thái sẵn sàng sử dụng** (nguyên tắc giá phí/giá gốc), gồm cả vận chuyển, lắp đặt, chạy thử.

$$
\text{NG TSCĐ mua} = \text{Giá mua} + \text{Thuế không được khấu trừ} + \text{Phí tổn trước khi dùng} - \text{Chiết khấu thương mại, giảm giá}
$$

$$
\text{NG TSCĐ tự xây dựng} = \text{Giá thành thực tế} + \text{Chi phí lắp đặt, chạy thử} + \text{Chi phí đưa vào trạng thái sẵn sàng sử dụng}
$$

- Tính vào nguyên giá: lệ phí trước bạ, thuế nhập khẩu, vận chuyển, lắp đặt, chạy thử. **Không** tính: thuế GTGT được khấu trừ, **phí bảo hiểm hàng năm** (phát sinh hàng năm, không tăng tuổi thọ → ghi chi phí hoặc chi phí trả trước).
- Ví dụ Laurelton: ô tô 550 triệu, lệ phí trước bạ 2% → NG = 550 + 550 × 2% = **561 triệu**; bảo hiểm 3 năm 4,5 triệu ghi Nợ Chi phí trả trước / Có Tiền. Đề thi mẫu: ô tô 500 triệu + lệ phí trước bạ 4 triệu, bảo hiểm năm đầu 1 triệu → NG = **504 triệu**.
- **Tăng TSCĐ** (mua, nhận từ XDCB, nhận góp vốn, biếu tặng, tự xây): Nợ TK TSCĐ / Có Tiền, Phải trả người bán…
- **Chi phí trong thời gian sử dụng:**

| | Sửa chữa thường xuyên, bảo dưỡng | Cải tạo, nâng cấp, lắp đặt thêm |
|---|---|---|
| Mục đích | Duy trì hoạt động, thời gian sử dụng bình thường | Tăng công suất, năng lực hoặc thời gian sử dụng |
| Quy mô | Nhỏ, thường xuyên (thay dầu, sơn nhà, thay bánh răng) | Lớn, không thường xuyên |
| Ghi sổ | Nợ Chi phí sửa chữa, bảo dưỡng ("chi phí doanh thu") | Nợ TK TSCĐ — **chi phí vốn hóa** (tăng nguyên giá) |

### 4.4. Khấu hao TSCĐ

- **Hao mòn:** sự giảm dần giá trị TSCĐ do sử dụng, cọ xát, ăn mòn, tiến bộ kỹ thuật (khách quan). **Khấu hao:** tính toán và **phân bổ có hệ thống nguyên giá** vào chi phí từng kỳ (chủ quan, là con số giả định về hao mòn). Về kế toán, giá trị hao mòn = số khấu hao lũy kế.

$$
\text{Giá trị phải khấu hao} = \text{Nguyên giá TSCĐ} - \text{Giá trị thanh lý ước tính}
$$

$$
\text{Giá trị còn lại} = \text{Nguyên giá} - \text{Hao mòn (khấu hao) lũy kế}
$$

- **Yếu tố ảnh hưởng tới khấu hao:** **nguyên giá** và **thời gian sử dụng** (ước tính theo năm, giờ máy hoặc số sản phẩm).
- **Phương pháp đường thẳng (khấu hao đều)** — mức khấu hao như nhau mỗi năm, đơn giản, được ưu tiên dùng trong thực tế:

$$
\text{Mức KH năm} = \text{NG TSCĐ} \times \text{Tỷ lệ KH năm}, \qquad \text{Tỷ lệ KH năm} = \frac{1}{\text{Số năm sử dụng dự kiến} } \times 100\%
$$

Ví dụ: ô tô NG 561 triệu, dùng 6 năm → 561 / 6 = **93,5 triệu/năm**.
- **Phương pháp số dư giảm dần có điều chỉnh** — mức khấu hao giảm dần, dùng cho ngành công nghệ thay đổi nhanh, giúp **thu hồi vốn nhanh**:

$$
\text{Mức KH năm} = \text{Giá trị còn lại đầu năm} \times \text{Tỷ lệ KH nhanh}, \qquad \text{Tỷ lệ KH nhanh} = \text{Tỷ lệ KH đường thẳng} \times \text{Hệ số điều chỉnh}
$$

Năm cuối: mức khấu hao = giá trị còn lại đầu năm − giá trị thanh lý ước tính. Ví dụ Brother (nghìn đồng): NG 1.000.000, 5 năm, tỷ lệ đường thẳng 20%, hệ số 2 → tỷ lệ nhanh 40%:

| Năm | GTCL đầu năm | Mức khấu hao | KH lũy kế | GTCL cuối năm |
|---|---|---|---|---|
| 1 | 1.000.000 | 1.000.000 × 40% = 400.000 | 400.000 | 600.000 |
| 2 | 600.000 | 240.000 | 640.000 | 360.000 |
| 3 | 360.000 | 144.000 | 784.000 | 216.000 |
| 4 | 216.000 | 86.400 | 870.400 | 129.600 |
| 5 | 129.600 | 129.600 − 40.000 = 89.600 | 960.000 | 40.000 |

  ⚠️ Đề ví dụ ghi giá trị thanh lý ước tính 16.000 nhưng bảng tính dùng 40.000; bảng trên chép theo bài giảng.
- **Phương pháp theo số lượng sản phẩm** — cho máy móc trực tiếp sản xuất; mức khấu hao thay đổi theo sản lượng:

$$
\text{Mức KH trong kỳ} = \text{Số lượng SP sản xuất trong kỳ} \times \text{Mức KH bình quân 1 SP}, \qquad \text{Mức KH bình quân 1 SP} = \frac{\text{NG TSCĐ} }{\text{Sản lượng theo công suất thiết kế} }
$$

| Phương pháp | Mức khấu hao hàng năm |
|---|---|
| Đường thẳng | Không đổi |
| Theo số lượng sản phẩm | Thay đổi theo sản lượng |
| Số dư giảm dần có điều chỉnh | Giảm dần |

- **Kế toán khấu hao:** TK **Khấu hao lũy kế** (hao mòn TSCĐ) là **TK điều chỉnh** của TK TSCĐ, kết cấu ngược: hao mòn tăng ghi Có, giảm ghi Nợ, **dư Có** = giá trị hao mòn lũy kế. Trích khấu hao định kỳ: **Nợ TK Chi phí (khấu hao) / Có TK Khấu hao lũy kế** — làm tăng chi phí (BC KQKD) và giảm giá trị còn lại của TSCĐ (BCĐKT). Trên BCĐKT, khấu hao lũy kế trình bày **ghi âm** ở phần tài sản.
- ⚠️ Thay đổi ước tính thời gian sử dụng (câu ôn tập 5): bài giảng không trình bày cách làm; thông lệ là không sửa các năm trước, chỉ phân bổ giá trị còn lại cho thời gian sử dụng còn lại.

### 4.5. Thanh lý, nhượng bán TSCĐ hữu hình

- Các bước: (a) loại bỏ giá trị còn lại (ghi Có TK TSCĐ theo nguyên giá, ghi Nợ TK Khấu hao lũy kế); (b) ghi số tiền thu được (nếu có); (c) chênh lệch giữa tiền thu và giá trị còn lại là lãi hoặc lỗ.

$$
\text{Lãi (lỗ) nhượng bán} = \text{Số tiền thu được} - (\text{Nguyên giá} - \text{Khấu hao lũy kế})
$$

| Trường hợp | Bút toán (ví dụ bài giảng, triệu đồng) |
|---|---|
| Thanh lý TSCĐ đã khấu hao hết (GTCL = 0) | Nợ KH lũy kế 561 / Có Ô tô 561 — không có lãi, lỗ |
| Thanh lý trước khi khấu hao hết, không thu tiền (sau 5 năm: KH lũy kế 561 / 6 × 5 = 467,5) | Nợ KH lũy kế 467,5; Nợ Lỗ do thanh lý 93,5 / Có Ô tô 561 — lỗ = GTCL, ghi vào **Chi phí khác** |
| Nhượng bán có lãi (NG 178, hao mòn 139, giá bán 42; GTCL 39) | Nợ KH lũy kế 139; Nợ Tiền 42 / Có Thiết bị 178; Có Lãi nhượng bán 3 — ghi vào **Doanh thu (thu nhập) khác** |
| Nhượng bán bị lỗ (thu 30) | Nợ KH lũy kế 139; Nợ Tiền 30; Nợ Lỗ nhượng bán 9 / Có Thiết bị 178 — ghi vào **Chi phí khác** |

⚠️ Bài giảng không ghi số tiền lỗ ở ví dụ cuối; 9 = 39 − 30 là tự tính. Bài giảng cũng viết "ghi Có TK Hao mòn lũy kế" khi thanh lý, nhưng bút toán ví dụ ghi đúng là **Nợ** TK Khấu hao lũy kế.

- **TSCĐ vô hình:** phân bổ giá trị gọi là thu hồi dần giá trị, thường theo đường thẳng; TSCĐ vô hình có thời gian sử dụng **vô hạn** thì không phải thu hồi dần giá trị.

### Khái niệm / con số cần thuộc

- 4 tiêu chuẩn TSCĐ hữu hình (lợi ích tương lai, nguyên giá đáng tin cậy, từ 1 năm trở lên, đủ tiêu chuẩn giá trị).
- Nguyên giá gồm lệ phí trước bạ, thuế nhập khẩu, vận chuyển, lắp đặt, chạy thử; không gồm bảo hiểm hàng năm, thuế GTGT được khấu trừ.
- Cải tạo, nâng cấp, lắp đặt thêm = chi phí vốn hóa (Nợ TSCĐ); bảo dưỡng định kỳ = chi phí.
- Số dư TK Khấu hao lũy kế = **giá trị hao mòn lũy kế**; NG − KH lũy kế = giá trị còn lại.
- 3 phương pháp khấu hao: đều (không đổi), số dư giảm dần (giảm dần, thu hồi vốn nhanh), sản lượng (thay đổi); 4 phương pháp tính giá xuất kho: đích danh, FIFO, LIFO, bình quân; 2 phương pháp theo dõi: kê khai thường xuyên, kiểm kê định kỳ.
- Phải thu khách hàng (TS, dư Nợ) — Người mua ứng trước (NPT, dư Có).

### 🎯 Đề hỏi gì

- **Đề thi mẫu:** số dư TK Khấu hao lũy kế phản ánh giá trị hao mòn lũy kế; lắp đặt thêm cho TSCĐ là chi phí vốn hóa; nguyên giá ô tô (500 + lệ phí trước bạ 4 = 504, không cộng bảo hiểm 1); yếu tố ảnh hưởng khấu hao (nguyên giá và thời gian sử dụng); giá gốc NVL khi vận chuyển do bên bán chịu (220.000); ứng trước cho người bán là tài sản.
- **Đề thi thật 13/6/2026:** Đúng/Sai khấu hao nhanh có thời gian ngắn hơn (Sai), khấu hao lũy kế dư Có (Đúng), giá trị thu hồi ảnh hưởng khấu hao (Đúng), kê khai thường xuyên không cần kiểm kê (Sai), giá vốn hàng gửi bán ghi Có Hàng hóa (Sai, ghi Có Hàng gửi bán), DN thương mại không có NVL tồn kho (Đúng), cước FOB điểm đi (người mua chịu, cộng giá gốc); Phần III: khấu hao TSCĐ mua ngày 1/8 tính 5 tháng.
- **LTTN hệ thống:** bút toán khấu hao; khấu hao ảnh hưởng báo cáo nào; nghiệp vụ nào làm tăng nguyên giá; khoản chi không tính vào nguyên giá; thuế nhập khẩu TSCĐ; lãi/lỗ nhượng bán (tính GTCL, so với giá bán); phương pháp khấu hao được ưu tiên dùng (đường thẳng), muốn thu hồi vốn nhanh (số dư giảm dần); khấu hao cho máy tính bấm tay giá trị nhỏ (không phải TSCĐ — tính vào chi phí theo nguyên tắc trọng yếu); thay đổi phương pháp khấu hao (nhất quán, giải trình); giá tăng/giảm thì FIFO, LIFO cho lợi nhuận thế nào; hàng tồn kho DN sản xuất, thương mại không bao gồm gì; nhập kho hàng đi đường kỳ trước; hàng gửi bán; trả lại hàng mua.
- **Câu ôn tập cuối bài:** nguyên tắc giá phí trong ghi nhận TSCĐ; kế toán TSCĐ, phân biệt sửa chữa thường xuyên với cải tạo nâng cấp; tác động của 3 phương pháp khấu hao; tính lãi/lỗ nhượng bán; điều chỉnh khấu hao khi đổi thời gian sử dụng; trao đổi TSCĐ; thu hồi giá trị TSCĐ vô hình. Bài tập: tính giá xuất kho theo bình quân cả kỳ, FIFO, đích danh rồi định khoản; định khoản mua, lắp đặt dây chuyền sản xuất có thuế GTGT, chiết khấu thanh toán và tính khấu hao đều.

---

## Bài 5: Kế toán nợ phải trả và vốn chủ sở hữu

**Mức độ ra thi: ⭐⭐** (34 câu LTTN; đề thi mẫu có 2 câu về phân loại nợ phải trả, khoản nào không phải nợ phải trả)

### 5.1. Nợ phải trả: khái niệm, phân loại, nguyên tắc

- **Nợ phải trả:** nghĩa vụ **hiện tại** phát sinh từ giao dịch, sự kiện **đã qua** mà DN phải thanh toán từ nguồn lực của mình (khi nhận về tài sản, tham gia cam kết hoặc phát sinh nghĩa vụ pháp lý). Thanh toán bằng tiền, tài sản khác, dịch vụ, nghĩa vụ khác, hoặc chuyển thành VCSH.
- **Điều kiện ghi nhận:** (1) xác định được nghĩa vụ hiện tại một cách đáng tin cậy và chắc chắn sẽ phải chi trả; (2) là kết quả của nghiệp vụ đã xảy ra.
- **Nguyên tắc hạch toán:** theo dõi chi tiết **từng chủ nợ**; theo dõi chi tiết **theo thời hạn** để lập kế hoạch thanh toán.
- **Phân loại:** toàn bộ nợ phải trả chia **nợ ngắn hạn** (phải trả trong 12 tháng kể từ ngày lập BCTC hoặc một chu kỳ kinh doanh) và **nợ dài hạn** (các khoản không phải nợ ngắn hạn).

### 5.2. Kế toán nợ phải trả ngắn hạn

| TK (dư Có) | Bên Nợ | Bên Có |
|---|---|---|
| Phải trả người lao động | Đã trả, đã khấu trừ vào lương | Lương, tiền công, thưởng, BHXH phải trả |
| Phải trả người bán | Đã trả, được giảm giá, chiết khấu, trả lại hàng | Mua chịu vật tư, hàng hóa, dịch vụ |
| Vay ngắn hạn phải trả | Đã trả nợ vay | Vay tăng |
| Doanh thu chưa thực hiện (nhận trước) | Phần doanh thu tính cho từng kỳ | Tiền nhận trước phát sinh trong kỳ |
| Nợ dài hạn đến hạn trả | Đã thanh toán | Nợ dài hạn đến hạn được xác định |
| Thuế và các khoản phải nộp Nhà nước | Đã nộp | Phải nộp |

- **Phải trả người lao động:**
  - Tính lương: Nợ Chi phí sản xuất (công nhân trực tiếp), Chi phí bán hàng, Chi phí QLDN / Có Phải trả người lao động.
  - Trích theo lương: tổng **34%** trên tổng lương và phụ cấp; DN chịu **23,5%** (tính vào chi phí), người lao động chịu **10,5%** (trừ vào lương): Nợ Chi phí (lương × 23,5%), Nợ Phải trả NLĐ (lương × 10,5%) / Có Phải trả, phải nộp khác (34%).

| Khoản trích theo lương (%) | DN chịu (tính vào chi phí) | Người lao động chịu (trừ lương) | Tổng |
|---|---|---|---|
| Bảo hiểm xã hội (BHXH) | 17 | 8 | 25 |
| Bảo hiểm y tế (BHYT) | 3 | 1,5 | 4,5 |
| Bảo hiểm thất nghiệp (BHTN) | 1 | 1 | 2 |
| Bảo hiểm tai nạn lao động, bệnh nghề nghiệp | 0,5 | — | 0,5 |
| Cộng bảo hiểm | 21,5 | 10,5 | 32 |
| Kinh phí công đoàn (KPCĐ) | 2 | — | 2 |
| **Tổng** | **23,5** | **10,5** | **34** |

  - Thưởng từ quỹ: Nợ Quỹ khen thưởng, phúc lợi / Có Phải trả NLĐ; BHXH trả thay lương (ốm đau, thai sản): Nợ Phải trả, phải nộp BHXH / Có Phải trả NLĐ; khấu trừ lương: Nợ Phải trả NLĐ / Có Tạm ứng, Thuế TNCN phải nộp, Phải trả phải nộp khác; trả lương: Nợ Phải trả NLĐ / Có Tiền.
- **Phải trả người bán:** nợ ngắn hạn, **không chịu lãi** (trả sớm có thể được chiết khấu thanh toán), theo dõi từng người bán. Mua chịu: Nợ Vật tư, hàng hóa; Nợ Thuế GTGT đầu vào / Có Phải trả người bán. Thanh toán trước hạn được chiết khấu: Nợ Phải trả người bán / Có Tiền, Có **Doanh thu tài chính** (phần chiết khấu). **TK Ứng trước cho người bán** là **TK tài sản** (phải thu người bán), dư Nợ: ứng tiền Nợ Ứng trước cho người bán / Có Tiền; nhận hàng Nợ NVL, Hàng hóa, Thuế GTGT được khấu trừ / Có Ứng trước cho người bán.
- **Vay ngắn hạn:** vay tiền Nợ Tiền / Có Vay ngắn hạn; vay mua hàng Nợ Vật tư, Thuế GTGT / Có Vay ngắn hạn; vay trả nợ khác Nợ Phải trả người bán, Nợ dài hạn đến hạn trả / Có Vay ngắn hạn. **Cuối niên độ ghi lãi chưa đến hạn trả: Nợ Chi phí lãi vay (Chi phí tài chính) / Có Lãi vay phải trả** (nợ phải trả, theo nguyên tắc dồn tích). Khi trả: Nợ Chi phí lãi vay (phần chưa ghi chi phí), Nợ Lãi vay phải trả (phần đã ghi kỳ trước), Nợ Vay ngắn hạn (gốc) / Có Tiền.

$$
\text{Lãi vay của kỳ} = \text{Số tiền gốc} \times \text{Lãi suất} \times \text{Thời gian vay trong kỳ}
$$

- **Doanh thu chưa thực hiện:** nhận tiền trước Nợ Tiền / Có Doanh thu chưa thực hiện; phân bổ từng kỳ Nợ Doanh thu chưa thực hiện / Có Doanh thu bán hàng, CCDV.
- **Nợ dài hạn đến hạn trả:** cuối niên độ Nợ Nợ dài hạn / Có Nợ dài hạn đến hạn trả; khi trả Nợ Nợ dài hạn đến hạn trả / Có Tiền.
- **Thuế GTGT (phương pháp khấu trừ):** mua — Nợ Thuế GTGT được khấu trừ / Có Phải trả người bán, Tiền; bán — Nợ Phải thu KH, Tiền / Có Thuế GTGT đầu ra; khấu trừ — Nợ Thuế GTGT đầu ra / Có Thuế GTGT được khấu trừ; nộp phần còn lại — Nợ Thuế GTGT đầu ra / Có Tiền.

$$
\text{Thuế GTGT phải nộp} = \text{Thuế GTGT đầu ra} - \text{Thuế GTGT đầu vào được khấu trừ}
$$

- **Thuế TNDN:** định kỳ (quý) xác định — Nợ Chi phí thuế TNDN / Có Thuế TNDN phải nộp; nộp — Nợ Thuế TNDN phải nộp / Có Tiền; quyết toán theo năm (thường vào năm sau). Thuế TNDN chưa nộp là **nợ phải trả**.

### 5.3. Kế toán vốn chủ sở hữu

- **VCSH:** vốn của chủ sở hữu, nhà đầu tư góp hoặc hình thành từ kết quả kinh doanh mà DN **không phải cam kết thanh toán**. Gồm: vốn góp (Nhà nước, cá nhân, tổ chức, cổ đông); thặng dư vốn cổ phần (phát hành cao hơn hoặc thấp hơn mệnh giá); lợi nhuận chưa phân phối; các quỹ DN (đầu tư phát triển, dự phòng tài chính…); nguồn vốn đầu tư XDCB; chênh lệch chưa xử lý (tỷ giá, đánh giá lại tài sản); **cổ phiếu quỹ — làm giảm VCSH**.
- **Tài khoản:** Vốn góp của chủ sở hữu (ghi theo **mệnh giá**); Thặng dư vốn cổ phần; Các quỹ doanh nghiệp; Nguồn vốn đầu tư XDCB (do ngân sách, cấp trên cấp, tài trợ, bổ sung từ quỹ đầu tư phát triển). Kết cấu chung: bên Nợ giảm, bên Có tăng, **dư Có**.

| Nghiệp vụ | Nợ | Có |
|---|---|---|
| Nhận vốn góp bằng tiền, vật tư, TSCĐ | Tiền; NVL, CCDC; TSCĐ | Vốn góp của chủ sở hữu |
| Phát hành cổ phiếu khác mệnh giá | Tiền (giá phát hành); Thặng dư vốn CP (nếu giá phát hành < mệnh giá) | Vốn góp (mệnh giá); Thặng dư vốn CP (nếu giá phát hành > mệnh giá) |
| Mua lại cổ phiếu làm cổ phiếu quỹ | Cổ phiếu quỹ | Tiền |
| Tái phát hành cổ phiếu quỹ | Tiền (giá tái phát hành); (Nợ/Có) Thặng dư vốn CP | Cổ phiếu quỹ (giá ghi sổ) |
| Bổ sung vốn từ quỹ, từ XDCB hoàn thành | Các quỹ DN; Nguồn vốn XDCB | Vốn chủ sở hữu khác (vốn kinh doanh) |
| Được biếu tặng tài sản | NVL, CCDC, TSCĐ | Thu nhập khác (sau thuế mới chuyển vào nguồn vốn: Nợ LN chưa phân phối / Có Nguồn vốn CSH khác) |
| Trả cổ tức bằng cổ phiếu | LN chưa phân phối; (Nợ/Có) Thặng dư vốn CP | Vốn góp (mệnh giá) |
| Mua lại cổ phiếu hủy ngay; hủy cổ phiếu quỹ | Vốn góp (mệnh giá); (Nợ/Có) Thặng dư vốn CP | Tiền (giá mua); Cổ phiếu quỹ (giá ghi sổ) |
| Hoàn trả vốn góp | Vốn góp của chủ sở hữu | Tiền |
| Bù lỗ bằng vốn | Vốn góp của chủ sở hữu | LN chưa phân phối |
| Trích lợi nhuận lập quỹ | LN chưa phân phối | Các quỹ DN |
| Nhận quỹ cấp trên cấp, cấp dưới nộp | Tiền | Các quỹ DN |
| Chi tiêu quỹ, nộp quỹ lên cấp trên | Các quỹ DN | Tiền |
| Được cấp vốn XDCB | Tiền; NVL | Nguồn vốn XDCB |
| XDCB hoàn thành bàn giao | Nợ TSCĐ / Có Chi phí XDCB dở dang; đồng thời Nợ Nguồn vốn XDCB / Có Vốn góp | |
| Trả lại vốn XDCB | Nguồn vốn XDCB | Tiền |

- **Cổ phiếu quỹ:** cổ phiếu do chính công ty phát hành rồi mua lại; trình bày trên BCĐKT ở phần VCSH nhưng **ghi âm**, làm **giảm** tổng VCSH.
- ⚠️ Tài liệu dùng lẫn tên "Vốn góp của chủ sở hữu", "Nguồn vốn kinh doanh", "Vốn chủ sở hữu khác" cho phần vốn kinh doanh; khi làm bài theo tên TK đề cho (đề thi mẫu dùng "Nguồn vốn kinh doanh").

### Khái niệm / con số cần thuộc

- Nợ phải trả chia: **nợ ngắn hạn và nợ dài hạn** (không chia theo từng loại khoản nợ).
- Khoản **không phải** nợ phải trả: tiền ứng trước cho người bán (tài sản). Khoản là nợ phải trả: phải trả người bán, thương phiếu phải trả, thuế TNCN, thuế TNDN phải nộp, lương phải trả, người mua ứng trước, doanh thu nhận trước, lãi vay phải trả.
- Trích theo lương 34% = DN 23,5% + NLĐ 10,5%.
- Lãi vay chưa đến hạn cuối kỳ: Nợ Chi phí lãi vay / Có Lãi vay phải trả.
- Cổ phiếu quỹ ghi âm, làm giảm VCSH; vốn góp ghi theo mệnh giá, chênh lệch vào thặng dư vốn cổ phần.

### 🎯 Đề hỏi gì

- **Đề thi mẫu:** toàn bộ nợ phải trả được chia thành nợ ngắn hạn và nợ dài hạn; khoản không phải nợ phải trả (tiền ứng trước cho người bán); số tiền nhận trước cho hợp đồng 3 năm (doanh thu nhận trước — nợ phải trả, định kỳ điều chỉnh vào doanh thu).
- **Đề thi thật 13/6/2026:** Đúng/Sai cổ tức bằng cổ phiếu làm TS và NV cùng giảm (Sai), thặng dư vốn cổ phần dư Nợ hoặc Có (Đúng), thưởng từ quỹ khen thưởng phúc lợi tăng chi phí (Sai), thuế TNCN giảm chi phí lương (Sai), nhận thương phiếu ghi phải trả (Sai), khấu trừ thuế GTGT theo số đầu vào (Sai, theo số nhỏ hơn); Phần III: lãi vay dài hạn chưa ghi = gốc × lãi suất × số tháng/12.
- **LTTN hệ thống:** nguyên tắc ghi nhận nợ phải trả; ý nghĩa phân loại ngắn hạn/dài hạn; điều chỉnh lãi vay phải trả cuối kỳ, tính lãi vay cho kỳ (mua hàng bằng tiền vay, lãi suất theo tháng); doanh thu nhận trước cho hợp đồng 12, 18 tháng — phân bổ cho từng kỳ; bút toán xác định và nộp thuế TNDN; thuế TNDN chưa nộp thuộc nợ phải trả; tính VCSH từ tổng tài sản và nợ phải trả; cổ phiếu quỹ trình bày thế nào, chi phí mua lại cổ phiếu quỹ; phát hành cổ phiếu chênh lệch mệnh giá; trả vốn cho chủ sở hữu; nhận góp vốn bằng NVL; các quỹ DN dùng để làm gì; huy động vốn không bao gồm nghiệp vụ nào.
- **Câu ôn tập cuối bài:** khái niệm, nội dung, nguyên tắc kế toán nợ phải trả; tài khoản và trình tự ghi sổ phải trả người bán, nợ dài hạn đến hạn trả, chi phí đi vay, vay ngắn hạn; thanh toán với ngân sách. 8 nhận định Đúng/Sai về tài sản, nợ phải trả, VCSH, cổ phiếu quỹ, kết quả kinh doanh. Bài tập: vay ngân hàng 3 tỷ, lãi 1%/tháng, 6 tháng, trả gốc lãi khi đáo hạn (bút toán lúc vay, cuối tháng, đáo hạn); trích lập quỹ từ lợi nhuận sau thuế và chi quỹ.
