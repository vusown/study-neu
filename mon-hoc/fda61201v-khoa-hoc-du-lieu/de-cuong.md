# Đề cương — Khoa học dữ liệu cơ bản trong kinh tế và kinh doanh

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

## Mục lục

- [Bài 1: Giới thiệu về khoa học dữ liệu và ứng dụng](#bài-1-giới-thiệu-về-khoa-học-dữ-liệu-và-ứng-dụng--)
- [Bài 2: Ngôn ngữ lập trình Python — Phần 1](#bài-2-ngôn-ngữ-lập-trình-python--phần-1--)
- [Bài 3: Ngôn ngữ lập trình Python — Phần 2](#bài-3-ngôn-ngữ-lập-trình-python--phần-2--)
- [Bài 4: Thư viện NumPy](#bài-4-thư-viện-numpy--)
- [Bài 5: Thư viện Pandas](#bài-5-thư-viện-pandas--)
- [Bài 6: Nhập và lưu trữ dữ liệu](#bài-6-nhập-và-lưu-trữ-dữ-liệu--)
- [Bài 7: Tiền xử lý dữ liệu](#bài-7-tiền-xử-lý-dữ-liệu--)
- [Bài 8: Chuyển hoá và biến đổi dữ liệu](#bài-8-chuyển-hoá-và-biến-đổi-dữ-liệu--)
- [Bài 9: Trực quan hoá dữ liệu](#bài-9-trực-quan-hoá-dữ-liệu--)
- [Phụ lục: Học máy có giám sát (ngoài 9 bài chính thức)](#phụ-lục-học-máy-có-giám-sát-ngoài-9-bài-chính-thức--)

---

## Bài 1: Giới thiệu về khoa học dữ liệu và ứng dụng — ⭐⭐

> Slide `bai-1-gioi-thieu-khoa-hoc-du-lieu.pdf`. Ma trận đề: 2 câu (1 Nhớ, 1 Hiểu).

### Tóm tắt
- Trong kinh tế, kinh doanh, quyết định **không còn chỉ dựa vào kinh nghiệm**. KHDL giúp biến **dữ liệu thô → thông tin, tri thức → hành động ra quyết định**.
- **Định nghĩa:** KHDL là lĩnh vực **liên ngành**, kết hợp **Toán học & Thống kê**, **Khoa học máy tính** và **Kiến thức chuyên ngành**. Mục tiêu: khai thác dữ liệu để tìm hiểu biết có giá trị, hỗ trợ **phân tích, dự báo, ra quyết định**.
- **Sơ đồ đơn giản:** Dữ liệu (nguyên liệu đầu vào) → Phân tích & Mô hình (công cụ xử lý) → Quyết định (kết quả kinh doanh). Nói cách khác: dữ liệu là **nguyên liệu thô**, phân tích là **chế biến**, quyết định kinh doanh là **thành phẩm**.
- Người làm KHDL **không chỉ cần biết code** mà còn phải hiểu bài toán thực tế.
- Dự án KHDL **bắt đầu bằng xác định đúng vấn đề kinh doanh**, không bắt đầu bằng dữ liệu hay lập trình. Không nên hỏi "Có dữ liệu rồi, dùng mô hình gì?", nên hỏi "Doanh nghiệp đang cần quyết định điều gì?".
- **Kết quả chỉ có giá trị khi người ra quyết định hiểu và dùng được** → cần trực quan hoá và **kể chuyện bằng dữ liệu** (data storytelling).

### Ba trụ cột của KHDL

| Trụ cột | Vai trò |
|---|---|
| Toán học & Thống kê | Đo lường, mô hình hoá, kiểm định giả thuyết, đánh giá độ tin cậy của kết quả |
| Khoa học máy tính | Lưu trữ, xử lý, tự động hoá, xây dựng mô hình trên dữ liệu lớn |
| Kiến thức chuyên ngành | Hiểu đúng bối cảnh, đặt đúng câu hỏi, diễn giải kết quả phù hợp thực tế |

### Đặc thù của KHDL trong kinh tế và kinh doanh

| Khía cạnh | Đặc thù |
|---|---|
| Dữ liệu | **Phản ánh hành vi con người**, chịu tác động của thông tin bất cân xứng và yếu tố vĩ mô → phân tích, giải thích thận trọng |
| Mô hình | Không chỉ cần chính xác mà phải **minh bạch, dễ giải thích**, phù hợp lý thuyết kinh tế, quản trị |
| Mục tiêu cốt lõi | **Hiệu quả kinh tế, tối ưu vận hành, quản trị rủi ro** |

KHDL trong kinh doanh không chỉ trả lời "mô hình dự đoán đúng đến đâu" mà còn phải trả lời "kết quả này giúp ra quyết định gì, tạo ra giá trị kinh tế như thế nào" (→ đánh giá mô hình theo **tác động thực tiễn**).

### Ứng dụng theo lĩnh vực

| Lĩnh vực | Ứng dụng |
|---|---|
| Marketing | Phân nhóm khách hàng; dự đoán khách hàng tiềm năng; **đánh giá hiệu quả quảng cáo** |
| Tài chính – Ngân hàng | Chấm điểm tín dụng; phát hiện giao dịch bất thường; dự báo rủi ro vỡ nợ |
| Bán lẻ | Dự báo nhu cầu; tối ưu tồn kho; gợi ý sản phẩm |
| Nhân sự | Dự đoán nghỉ việc; phân tích hiệu suất nhân viên; tối ưu tuyển dụng |
| Vận hành | Tối ưu quy trình; dự báo lỗi hệ thống; giảm chi phí vận hành |

### Quy trình CRISP-DM (6 giai đoạn, có tính chu kỳ)

CRISP-DM = **Cross-Industry Standard Process for Data Mining**, quy trình chuẩn phổ biến nhất trong các dự án khai thác và khoa học dữ liệu.

| Bước | Giai đoạn | Việc chính |
|---|---|---|
| 1 | **Hiểu rõ nghiệp vụ** (Business Understanding) | Xác định mục tiêu, nhu cầu kinh doanh, **chuyển thành bài toán dữ liệu cụ thể** (kèm tiêu chí thành công) |
| 2 | Hiểu rõ dữ liệu (Data Understanding) | Thu thập dữ liệu ban đầu, khám phá đặc tính, **đánh giá chất lượng** |
| 3 | Chuẩn bị dữ liệu (Data Preparation) | Làm sạch, định dạng, gộp nhóm, chuyển đổi thành tập hoàn chỉnh |
| 4 | Xây dựng mô hình (Modeling) | Áp dụng thuật toán học máy, thống kê để trích xuất tri thức |
| 5 | Đánh giá (Evaluation) | Kiểm thử bằng chỉ số hiệu suất, bảo đảm đáp ứng **mục tiêu kinh doanh** |
| 6 | Triển khai (Deployment) | Đưa vào hệ thống thực tế, lập kế hoạch giám sát, bảo trì |

Tóm tắt bài giảng viết gọn: **Xác định vấn đề → hiểu dữ liệu → chuẩn bị dữ liệu → phân tích/mô hình hoá → đánh giá → truyền đạt kết quả**.

- **Ví dụ xác định vấn đề:** vấn đề "doanh thu giảm" → mục tiêu phân tích: tìm sản phẩm, khu vực, thời điểm, nhóm khách hàng/kênh có doanh thu giảm mạnh → dữ liệu cần: doanh số, sản phẩm, khu vực, khách hàng, thời gian, kênh → tiêu chí thành công: tìm được nguyên nhân chính có bằng chứng và đề xuất hành động.
- **Hiểu dữ liệu:** nguồn (hệ thống bán hàng, CRM, website và ứng dụng, mạng xã hội, báo cáo tài chính, cơ sở dữ liệu giao dịch, khảo sát…); xem **cấu trúc** (bảng, cột, biến), **ý nghĩa biến**, **chất lượng** (thiếu, trùng, sai định dạng, bất thường), **mức độ phù hợp** với câu hỏi.
- **Chuẩn bị dữ liệu** gồm 4 việc: (1) **làm sạch** (thiếu, trùng lặp, lỗi nhập liệu, sai định dạng, giá trị không hợp lý); (2) **khám phá** (cấu trúc, phân phối, giá trị thiếu, ngoại lệ, quan hệ giữa các biến); (3) **biến đổi** (chuẩn hoá định dạng, nối bảng, tạo biến mới, phân nhóm); (4) **kiểm định** (đầy đủ, chính xác, nhất quán, duy nhất, phù hợp). "Chất lượng dữ liệu quyết định chất lượng kết quả phân tích."

### Bốn loại phân tích

| Loại | Câu hỏi | Ví dụ |
|---|---|---|
| Mô tả (Descriptive) | **Điều gì đã xảy ra?** | Doanh thu tháng này tăng hay giảm? |
| Chẩn đoán (Diagnostic) | **Vì sao** điều đó xảy ra? | Doanh thu giảm do nhóm sản phẩm nào? |
| Dự báo (Predictive) | Điều gì **có thể xảy ra tiếp theo**? (mô hình thống kê, học máy) | Doanh thu tháng sau là bao nhiêu? |
| Đề xuất (Prescriptive) | **Chúng ta nên làm gì?** (gợi ý hành động tối ưu) | Nên khuyến mãi cho nhóm khách hàng nào? |

### Trực quan hoá và truyền đạt kết quả
- Trực quan hoá giúp: nhìn nhanh xu hướng, so sánh nhóm, phát hiện bất thường, truyền đạt thông điệp rõ ràng. Các loại biểu đồ: đường (theo thời gian), cột (so sánh nhóm), scatter (quan hệ hai biến), boxplot (so sánh phân phối, phát hiện ngoại lệ), histogram (phân phối một biến), dashboard (theo dõi nhiều chỉ số) — chi tiết ở [Bài 9](#bài-9-trực-quan-hoá-dữ-liệu--).
- Truyền đạt: xác định **người nghe** (ai ra quyết định) → làm rõ **mục tiêu** (họ cần biết gì để hành động) → trình bày có cấu trúc **bối cảnh → phát hiện → ý nghĩa → đề xuất**.
- **Ví dụ ngân hàng** (chiến dịch mời gửi tiết kiệm): câu hỏi kinh doanh "chọn đúng nhóm khách hàng phản hồi cao nhất"; mục tiêu phân tích "dự đoán khả năng khách đồng ý gửi tiết kiệm và các yếu tố ảnh hưởng"; dữ liệu: tuổi, nghề nghiệp, thu nhập, lịch sử giao dịch, kênh liên hệ, kết quả chiến dịch trước; đầu ra: danh sách khách ưu tiên, chân dung nhóm tiềm năng, khuyến nghị hành động; tiêu chí thành công: tỷ lệ phản hồi cao hơn, chi phí trên mỗi khách chuyển đổi thấp hơn, giải thích được cho nhà quản lý.

### Câu ôn tập cuối slide (đáp án của slide)
1. KHDL là gì? → **Lĩnh vực kết hợp toán học, khoa học máy tính và kiến thức chuyên ngành**.
2. Thành phần KHÔNG thuộc quy trình KHDL? → **Phát triển phần cứng máy tính**.
3. Nguồn dữ liệu phổ biến trong kinh tế, kinh doanh? → **Hệ thống ERP, CRM, dữ liệu giao dịch, dữ liệu khách hàng**.

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (23 câu):** 4 loại phân tích dữ liệu (Descriptive/Diagnostic/Predictive/Prescriptive), 3 trụ cột KHDL (câu "không phải trụ cột" → Quản lý nhân sự), đặc thù dữ liệu kinh tế, kinh doanh (**phản ánh hành vi con người**) và vai trò chiến lược của dữ liệu (tài sản chiến lược tạo lợi thế cạnh tranh; nguyên liệu đầu vào để trích xuất tri thức), quy trình CRISP-DM (**Business Understanding là bước đầu tiên**, tiền xử lý gồm làm sạch, chuẩn hoá, tạo đặc trưng mới; làm sạch xử lý thiếu/trùng lặp; chọn thuật toán theo mục tiêu bài toán và đặc điểm dữ liệu; đánh giá mô hình theo **tác động thực tiễn** vì mục đích cuối là hiệu quả, lợi nhuận), các vị trí nghề nghiệp (⚠️ không có trong slide: Operations Analyst — quy trình vận hành và chuỗi cung ứng; Financial Data Analyst — dự báo tài chính, phân tích báo cáo; Marketing Analyst — phân tích hiệu quả chi phí quảng cáo; chuyên gia phân tích dữ liệu — khám phá xu hướng và diễn giải dữ liệu) và kỹ năng **data storytelling**.
- **Cặp dễ nhầm:** bước đầu của CRISP-DM là **hiểu nghiệp vụ, xác định bài toán**; còn bước đầu của 5 bước *xây dựng mô hình học máy* (slide học máy) là **thu thập dữ liệu**.

---

## Bài 2: Ngôn ngữ lập trình Python — Phần 1 — ⭐⭐

> Slide `bai-2-gioi-thieu-python-b1.pdf` (Buổi 2, ví dụ quán NeuTech Coffee). Ma trận đề: 3 câu (Nhớ, Hiểu, Vận dụng).

### Python và Google Colab
- Python: ngôn ngữ **thông dịch** (máy đọc và chạy từng dòng, không cần biên dịch trước) và **kiểu động** (kiểu của biến tự xác định khi gán giá trị, không khai báo kiểu trước).
- Tác giả **Guido van Rossum**, ra đời **1991**; mã nguồn mở, miễn phí, chạy mọi hệ điều hành; file đuôi **`.py`**; in ra màn hình bằng **`print(...)`**. Mạnh cho KHDL và AI nhờ NumPy, pandas, matplotlib.
- **Google Colab** (colab.research.google.com): miễn phí, không cần cài Python, chạy trên trình duyệt, notebook tự lưu vào Google Drive. Chạy ô bằng nút ▶ hoặc **Shift + Enter**, kết quả hiện ngay dưới ô.
- Hai loại ô: **Code cell** (gõ và chạy code) và **Text cell** (viết chú thích, tiêu đề bằng Markdown, không chạy như code).

### Biến và quy tắc đặt tên
- Biến như **chiếc hộp dán nhãn**: tên biến là nhãn, giá trị là thứ trong hộp; gán bằng toán tử **`=`**.
- Quy tắc: **bắt đầu bằng chữ cái hoặc `_`, không bắt đầu bằng số**; không dùng từ khoá (`for`, `while`, `class`, `if`…); nên đặt tên có nghĩa (`gia_ca_phe` dễ hiểu hơn `x`). Python **phân biệt chữ hoa, chữ thường**.
- Ví dụ hợp lệ/không hợp lệ (câu ôn tập slide): `so_ly` hợp lệ; `2so_ly` (bắt đầu bằng số), `gia-ca-phe` (có dấu `-`), `while` (từ khoá) không hợp lệ.

```python
ten_quan = "NeuTech Coffee"
so_ban = 12; gia_ca_phe_den = 20000
print("Quán có", so_ban, "bàn")      # Quán có 12 bàn
```

### Các kiểu dữ liệu cơ bản

| Kiểu | Tên | Nhóm | Ví dụ |
|---|---|---|---|
| Số nguyên | `int` | Kiểu số | `4` |
| Số thực | `float` | Kiểu số | `3.14159` |
| Logic | `bool` | Kiểu logic | `True` / `False` |
| Chuỗi ký tự | `str` | Kiểu chuỗi | `"Cà phê sữa"` |
| Danh sách | `list` | Tuần tự (có thứ tự) | `['đen','sữa']` |
| Bộ giá trị | `tuple` | Tuần tự (bất biến) | `(1, 3, 2025)` |
| Từ điển | `dict` | Ánh xạ khoá–giá trị | `{'sữa': 25000}` |
| Tập hợp | `set` | Không thứ tự, không trùng | `{'đen','sữa'}` |

Kiểm tra kiểu bằng **`type(x)`**, ví dụ `type(4)` → `<class 'int'>`.

### Toán tử số học

| Toán tử | Ý nghĩa | Ví dụ | Kết quả |
|---|---|---|---|
| `+` | Cộng | `2 + 3` | `5` |
| `-` | Trừ | `5 - 2` | `3` |
| `*` | Nhân | `4 * 2` | `8` |
| `/` | Chia (**luôn ra float**) | `6 / 3` | `2.0` |
| `//` | Chia lấy phần nguyên | `7 // 2` | `3` |
| `%` | Chia lấy dư (modulo) | `7 % 2` | `1` |
| `**` | Luỹ thừa | `2 ** 3` | `8` |

- `/` luôn trả float kể cả khi chia hết: `4 / 2` → `2.0`; `80000 / 3` → `26666.666666666668`. Cần phần nguyên dùng `//`, cần phần dư dùng `%`.
- Thứ tự ưu tiên ⚠️ (không có trong slide, đề hay hỏi): `**` trước `*`, `/`, `//`, `%` (cùng mức, tính trái sang phải), rồi đến `+`, `-`. Ví dụ `3 * 2 ** 3` = 3 · 8 = `24`; `10 % 3 * 2` = 1 · 2 = `2`.

### Chuỗi, logic, so sánh, ép kiểu
- Chuỗi đặt trong `"..."` hoặc `'...'`; chuỗi đã có nháy kép thì bọc bằng nháy đơn: `'Note: "ít đường, nhiều đá"'`.
- `bool` có `True`/`False`, thường sinh ra từ phép so sánh: `80000 >= 50000` → `True`; `"trà đào" == "đen"` → `False`.
- So sánh: `==`, `!=`, `>`, `>=`, `<`, `<=`. Logic: `and` (cả hai đúng), `or` (chỉ cần một đúng), `not` (đảo ngược). `==` so sánh theo giá trị: `5 == 5.0` → `True`.
- Ép kiểu bằng `int()`, `float()`, `str()` (và `bool()`). Cùng dữ liệu `"12"`: hiển thị thì dùng như chuỗi, tính toán thì `int("12")`. **Không phải chuỗi nào cũng ép được**: `float("Cà phê")` báo lỗi.

```python
so_ban = "12"
print("Quán có " + so_ban + " bàn")   # Quán có 12 bàn  (+ giữa hai chuỗi là nối chuỗi)
print(int(so_ban) + 3)                # 15

la_thanh_vien = True
tong_tien = 80000
duoc_giam = (la_thanh_vien and tong_tien >= 50000)
print(duoc_giam)        # True
print(not duoc_giam)    # False
```

### Cấu trúc dữ liệu tuần tự: list, tuple, set
- **list** = tờ thực đơn, **sửa được** (thêm/bớt), dùng `[ ]`, chứa mọi kiểu kể cả list khác. **tuple** = hoá đơn đã in, **cố định**, dùng `( )`. Cả hai **có thứ tự**.
- **Indexing:** Python **đếm từ 0**; đếm ngược từ cuối bằng số âm (`-1` là phần tử cuối).

| Phần tử | Cà phê đen | Cà phê sữa | Bạc xỉu | Trà đào |
|---|---|---|---|---|
| Chỉ số dương | 0 | 1 | 2 | 3 |
| Chỉ số âm | −4 | −3 | −2 | −1 |

- **Slicing** `danh_sach[bat_dau : ket_thuc]`: lấy từ `bat_dau` **đến trước** `ket_thuc` (không lấy phần tử ở vị trí kết thúc). Áp dụng cho cả chuỗi: `s[1:4]`, `s[-2:]`.

```python
thuc_don = ["Cà phê đen", "Cà phê sữa", "Bạc xỉu", "Trà đào"]
print(thuc_don[0])      # Cà phê đen
print(thuc_don[-1])     # Trà đào
print(thuc_don[1:3])    # ['Cà phê sữa', 'Bạc xỉu']
```

- **set** dùng `{ }`, **không quan tâm thứ tự, tự loại phần tử trùng**, không truy cập bằng chỉ số.

```python
nhom = {"cà phê", "trà", "cà phê"}
print(nhom)                  # {'cà phê', 'trà'}  (thứ tự in có thể khác)
print({1, 2, 3} == {3, 2, 1})   # True
```

- **Mutable và immutable** (khác biệt quan trọng nhất giữa list và tuple):

| Kiểu | Thay đổi được? |
|---|---|
| `list` | Được (mutable) |
| `str` | Không (immutable) |
| `tuple` | Không (immutable) — gán `ngay[0] = 17` báo **TypeError** |

```python
thuc_don = ["Cà phê đen", "Cà phê sữa"]
thuc_don[0] = "Cà phê muối"   # OK
print(thuc_don)               # ['Cà phê muối', 'Cà phê sữa']
ngay = (16, 12, 2023)
# ngay[0] = 17                # LỖI: tuple bất biến
```

- Bổ sung theo TLĐ và đề: `append()` thêm một phần tử vào cuối list (sửa trực tiếp list); `y = x` với list **không sao chép** mà cho hai tên cùng **tham chiếu** một list (sửa qua `x` thì `y` cũng đổi); `list()` hoặc `[]` tạo list rỗng (`{}` là dict rỗng); toán tử `in` kiểm tra phần tử có trong list/chuỗi/tuple/set; `+` nối hai tuple thành tuple mới.

### Câu ôn tập cuối slide (đáp án của slide)
`bool` lưu Đúng/Sai · tên hợp lệ `so_ly` · `7 % 3` = `1` · lấy phần nguyên dùng `//` · `"12"` → số nguyên dùng `int()` · kiểu có thứ tự và thay đổi được là `list` · `thuc_don[2]` = Bạc xỉu · `thuc_don[-1]` = Trà đào · set **tự loại bỏ phần tử trùng** · list đổi được, tuple thì không.

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (23 câu):** quy tắc đặt tên biến (`2value` không hợp lệ) và khai báo (`x = 5`, không khai kiểu), Python phân biệt chữ hoa-thường, phân biệt list (sửa qua chỉ số, `append()`, toán tử `in`, gán `=` là tham chiếu, chỉ số âm, `list()` rỗng) với tuple (bất biến → `TypeError`, nối bằng `+`), hàm `type()`, cắt chuỗi bằng slicing và chỉ số âm (`s[-2:]`, `s[1:4]`, `"abc"[1] + "xyz"[0]` = `"bx"`), toán tử số học và thứ tự ưu tiên (`**` trước `*`/`%`), so sánh `==` giữa int/float (`5 == 5.0` → True), ép kiểu (`int()`/`float()`/`str()`/`bool()`), `set` không cho phần tử trùng (`len` của set có phần tử lặp).

---

## Bài 3: Ngôn ngữ lập trình Python — Phần 2 — ⭐⭐⭐

> Slide `bai-3-gioi-thieu-python-b2.pdf` (Buổi 3). Ma trận đề: 3 câu (Nhớ, Hiểu, Vận dụng).

### Phương thức chuỗi

| Phương thức | Tác dụng | Ví dụ → Kết quả |
|---|---|---|
| `lower()` | Đổi thành chữ thường | `"AN".lower()` → `"an"` |
| `upper()` | Đổi thành chữ HOA | `"an".upper()` → `"AN"` |
| `strip()` | Bỏ khoảng trắng 2 đầu | `" an ".strip()` → `"an"` |
| `replace(a,b)` | Thay a bằng b | `"đen".replace("đ","b")` → `"ben"` |
| `split()` | Tách chuỗi thành list | `"a b c".split()` → `['a','b','c']` |
| `join(list)` | Ghép list thành chuỗi | `", ".join(["a","b"])` → `"a, b"` |

Các phương thức này **không sửa chuỗi gốc** (chuỗi bất biến) mà tạo chuỗi mới → muốn giữ kết quả phải gán lại vào biến.

### f-string
Thêm chữ **`f`** trước chuỗi, đặt tên biến trong `{ }`:

```python
ten_khach = "An"; so_ly = 3; thanh_tien = 105000
print(f"Khách {ten_khach} mua {so_ly} ly, tổng {thanh_tien}đ")
# Khách An mua 3 ly, tổng 105000đ
```

### Từ điển (dict)
- Lưu cặp **khoá : giá trị**, tra cứu theo khoá rất nhanh, cập nhật được. Truy cập bằng `bang_gia["Bạc xỉu"]` (không dùng chỉ số số `bang_gia[0]`).
- Gán cho khoá đã có → **sửa**; gán cho khoá mới → **thêm**. Khoá không trùng: khai báo trùng khoá thì giá trị sau **ghi đè**.
- Theo TLĐ: duyệt khoá và giá trị bằng `for k, v in d.items()`; `d.keys()`, `d.values()` lấy khoá, giá trị; `in` kiểm tra **theo khoá**; giá trị có thể là list.

```python
bang_gia = {"Cà phê đen": 20000, "Cà phê sữa": 25000, "Bạc xỉu": 30000}
print(bang_gia["Bạc xỉu"])        # 30000
bang_gia["Bạc xỉu"] = 32000       # sửa giá
bang_gia["Cà phê muối"] = 28000   # thêm món
```

### Câu lệnh điều kiện if / elif / else
- Mỗi điều kiện **kết thúc bằng dấu `:`**; khối lệnh xác định bằng **lùi đầu dòng (thụt lề)**, không dùng `{}`.
- Kiểm tra **từ trên xuống**; gặp điều kiện đúng đầu tiên thì chạy nhánh đó và **bỏ qua các nhánh còn lại**. Khối `else` là tuỳ chọn.
- Sơ đồ khối của slide (quy tắc ưu đãi): Bắt đầu → "Là thành viên?" — Đúng → Giảm 10%; Sai → "Tổng ≥ 50K?" — Đúng → Tặng nước; Sai → Giá niêm yết.

```python
la_thanh_vien = False
tong_tien = 80000
if la_thanh_vien:
    print("Giảm 10% cho thành viên")
elif tong_tien >= 50000:
    print("Tặng 1 ly trà miễn phí")
else:
    print("Tính theo giá niêm yết")
print("Cảm ơn quý khách!")
# Tặng 1 ly trà miễn phí
# Cảm ơn quý khách!

so_ly = 12
loai_don = "đơn lớn" if so_ly > 10 else "đơn nhỏ"   # điều kiện một dòng
print(loai_don)   # đơn lớn
```

### Vòng lặp for và while
- **for** duyệt mọi thứ **duyệt được (iterable)**: list, tuple, range, set, chuỗi (dict thì duyệt theo khoá). **Không** duyệt trực tiếp được số nguyên `int`. Dùng khi biết trước dãy/số lần lặp.
- **while** lặp **chừng nào điều kiện còn True**, dừng khi điều kiện thành False. Phải có dòng đưa điều kiện tới sai (`so_ly_con -= 1`), thiếu thì **lặp vô hạn**.
- Sơ đồ khối while: gán `so_ly_con = 3` → kiểm tra `so_ly_con > 0?` — Đúng → in và giảm 1 → quay lại kiểm tra; Sai → "Hết đơn!".

```python
don_hang = ["Cà phê sữa", "Trà đào", "Cà phê sữa"]
for ly in don_hang:
    print("Đang pha:", ly)
print("Xong đơn!")

so_ly_con = 3
while so_ly_con > 0:
    print("Còn", so_ly_con, "ly cần pha")
    so_ly_con -= 1          # bớt 1 mỗi vòng
print("Hết đơn!")
# Còn 3 ly cần pha / Còn 2 ly cần pha / Còn 1 ly cần pha / Hết đơn!

bang_gia = {"Cà phê sữa": 25000, "Trà đào": 35000}
tong = 0
for mon in don_hang:
    tong = tong + bang_gia[mon]
print("Tổng hóa đơn:", tong, "đ")   # Tổng hóa đơn: 85000 đ
```

### Hàm (def, return)
- Hàm là **nhóm câu lệnh có tên, tái sử dụng**. Khai báo bằng **`def`**, tham số trong `( )`, **`return`** trả kết quả.
- **Tham số bắt buộc** đứng trước, **tham số tuỳ chọn** (có giá trị mặc định) đứng sau. Không truyền tham số tuỳ chọn → dùng giá trị mặc định.
- Hàm chỉ trả về một đối tượng; `return a, b` thực chất trả về **một tuple**.
- Theo TLĐ: hàm **không có `return` trả về `None`**; biến tạo trong hàm là **biến cục bộ**, gọi ở ngoài báo `NameError` và không ảnh hưởng biến cùng tên bên ngoài. ⚠️ Câu lệnh đặt sau `return` trong cùng khối không bao giờ chạy (hàm kết thúc ngay khi gặp `return`).

```python
def tinh_thanh_tien(don_gia, so_luong):
    return don_gia * so_luong
print(tinh_thanh_tien(25000, 3))     # 75000

def tinh_hoa_don(tong, giam_gia=0):
    return tong * (1 - giam_gia)
print(tinh_hoa_don(100000))          # 100000
print(tinh_hoa_don(100000, 0.1))     # 90000.0

def thong_ke_don(don, bang_gia):
    so_ly = len(don)
    tong = sum(bang_gia[ly] for ly in don)
    return so_ly, tong               # trả về tuple
so_ly, tong = thong_ke_don(["Cà phê sữa", "Trà đào", "Cà phê sữa"], bang_gia)
print(f"Đơn có {so_ly} ly, tổng {tong}đ")   # Đơn có 3 ly, tổng 85000đ
```

⚠️ Slide ghi kết quả `tinh_hoa_don(100000)` là `100000.0`; thực tế `100000 * (1 - 0)` là phép nhân hai số nguyên nên in `100000`, chỉ lời gọi có `0.1` mới ra `90000.0`.

**Luyện tập 3 (hàm tính hoá đơn hoàn chỉnh):** tổng đơn 85000, thành viên giảm 10% → 85000 × 0.9 = **`76500.0`** (in `Tổng hóa đơn: 76500.0đ`).

### Câu ôn tập cuối slide (đáp án của slide)
`lower()` đổi chữ thường · `strip()` bỏ khoảng trắng hai đầu · f-string đúng là `f"Khách {ten}"` · lấy giá là `bang_gia["Bạc xỉu"]` · khối lệnh trong `if` xác định bằng **thụt lề** · tổng đơn = **85000** · `int` **không duyệt được** bằng `for` · while thiếu dòng tiến tới sai → **lặp vô hạn** · không truyền `giam_gia` → dùng mặc định 0 · `return so_ly, tong` trả về **tuple**.

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (27 câu):** cấu trúc if/elif/else và thụt lề ⚡ (khối `else` là tuỳ chọn, không có thì bỏ qua khi điều kiện sai), vòng lặp for/while (đọc code `while` đếm số vòng, dừng khi điều kiện sai, for duyệt được mọi iterable, for biết trước số lần lặp còn while thì không), hàm số (cú pháp `def tên():`, tham số mặc định, biến cục bộ không ảnh hưởng biến cùng tên bên ngoài, hàm không `return` trả về `None` — `print(add(2,3))` với hàm chỉ `print` in `5` rồi `None`, câu lệnh sau `return` không bao giờ chạy), phương thức dictionary (`keys()`/`values()`/`items()`, thêm/sửa khoá, khoá không trùng — khai báo trùng thì ghi đè, giá trị có thể là list, toán tử `in` kiểm tra theo khoá), và một câu lạc vào bài này về `.loc`/`.iloc` của Pandas.

---

## Bài 4: Thư viện NumPy — ⭐⭐

> ⚠️ **Không có file slide và không có chương riêng trong TLĐ** cho bài này; ngân hàng câu hỏi chưa có câu nào. Ma trận đề ghi Bài 4 có 2 câu (Hiểu, Vận dụng) — vì TLĐ đặt Pandas ở Bài 4, cần xác minh 2 câu này hỏi NumPy hay Pandas.

### Những gì về NumPy có trong các bài khác
- NumPy là thư viện cung cấp **mảng đa chiều `ndarray`** cùng nhiều hàm toán học hiệu năng cao cho vector, ma trận, tensor (slide học máy). Quy ước nhập: `import numpy as np`.
- `np.nan` biểu diễn giá trị thiếu kiểu số (Bài 7).
- `np.array([30, 50, 70, 90, 100]).reshape(-1, 1)`: đổi mảng **1 chiều** (5 phần tử) thành mảng **2 chiều** kích thước (5, 1). Số `1` = bắt buộc 1 cột; `-1` = để NumPy **tự tính số dòng** cho khớp tổng số phần tử. Lý do (TLĐ): các bộ biến đổi của scikit-learn (`MinMaxScaler`, `StandardScaler`) bắt buộc đầu vào là mảng 2 chiều dạng (số dòng, số cột).

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (0 câu).** Chưa có dữ liệu.

---

## Bài 5: Thư viện Pandas — ⭐⭐⭐

> Slide `bai-4-thu-vien-pandas.pdf` (file tự ghi "Bài 2"). Ma trận đề: 2 câu (Hiểu, Vận dụng).

### Giới thiệu
- Pandas: thư viện **mã nguồn mở** viết bằng Python **từ năm 2008**, chuyên xử lý, phân tích, thao tác dữ liệu. Ưu điểm: xử lý hàng triệu dòng, cú pháp ngắn gọn, công cụ làm sạch và biến đổi mạnh, tích hợp trực quan hoá và AI/ML. Nhập: `import pandas as pd`.

### Series và DataFrame
- **Series**: mảng **1 chiều** có **nhãn chỉ mục**; gồm Series Index, Series Name, Series Values. Nhãn mặc định là số **0, 1, 2…** (giống list), có thể đặt bằng chuỗi.
- **DataFrame**: bảng **2 chiều** (hàng và cột) có nhãn hàng và cột. Ba thành phần: **`df.columns`** (các cột), **`df.index`** (các hàng), **`df.values`** (dữ liệu).
- Quan hệ: DataFrame là tập các cột, **mỗi cột là một Series**. Ví dụ slide: Series `apples` [3, 2, 0, 1] + Series `oranges` [0, 3, 7, 2] = DataFrame 2 cột `apples`, `oranges`, index 0–3.

```python
import pandas as pd
s = pd.Series([5, 4, 3, 2, 1])            # khởi tạo từ list, index tự sinh 0..4
s2 = pd.Series({'a': 1, 'b': 2, 'c': 3})  # khởi tạo từ dict: khoá thành nhãn index

data = {
    'Tên': ['An', 'Bình', 'Minh'],
    'Tuổi': [15, 20, 25],
    'Giới Tính': ['Nam', 'Nữ', 'Nữ'],
}
df = pd.DataFrame(data)    # khoá dict thành tên cột, index mặc định 0, 1, 2
print(df)
#     Tên  Tuổi Giới Tính
# 0    An    15       Nam
# 1  Bình    20        Nữ
# 2  Minh    25        Nữ
```

### Khám phá dữ liệu cơ bản

| Lệnh | Trả về |
|---|---|
| `df.head(n=5)` | n dòng **đầu** (mặc định 5) |
| `df.tail(n=5)` | n dòng **cuối** (mặc định 5) |
| `df.sample(n)` | n dòng **ngẫu nhiên** (TLĐ: không truyền n thì mặc định 1) |
| `df.shape` | Kích thước **(số hàng, số cột)** — thuộc tính, không có `()` |
| `df.info()` | Số hàng, số cột, **kiểu dữ liệu từng cột**, **Non-Null Count** (số giá trị không trống), bộ nhớ sử dụng |
| `df.describe()` | Thống kê tóm tắt **các cột số**: `count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max` |

**Tư duy phân tích:** `info()` phát hiện bất thường về **kiểu dữ liệu** (cột "Độ tuổi" kiểu `object` → không thuần số, cần làm sạch, chuyển kiểu); `describe()` phát hiện bất thường về **giá trị** (cột "Độ tuổi" có `max` = 200).

### Công thức các đại lượng của describe()

Với cột có $n$ giá trị hợp lệ $x_{1}, x_{2}, \ldots, x_{n}$ (`count` = $n$, không tính NaN):

$$
\text{mean} = \bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_{i}
$$

$$
\text{std} = s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}\left(x_{i}-\bar{x}\right)^{2} }
$$

- `25%`, `50%`, `75%` là các **tứ phân vị** $Q_{1}$, $Q_{2}$ (= **trung vị**, median), $Q_{3}$: lần lượt có khoảng 25%, 50%, 75% số quan sát nhỏ hơn hoặc bằng giá trị đó.
- ⚠️ Slide chỉ ghi "độ lệch chuẩn", không ghi công thức. Pandas `describe()`/`std()` mặc định chia cho $n-1$ (độ lệch chuẩn mẫu), khác công thức chia $N$ dùng ở ví dụ Z-score Bài 7.
- ⚠️ Khoảng tứ phân vị $\text{IQR} = Q_{3} - Q_{1}$ đo độ phân tán của 50% dữ liệu ở giữa; boxplot vẽ râu tới $1.5 \cdot \text{IQR}$ (xem Bài 9) — không có trong slide.

### Truy xuất dữ liệu
- **Index** lưu nhãn dọc theo các trục: Series → nhãn từng phần tử; DataFrame → 2 trục, **hàng `df.index`**, **cột `df.columns`**.
- **Theo cột:** `df[['Cột_1', 'Cột_2']]` (ngoặc vuông kép, trả DataFrame); một cột viết gọn `df['Cột_1']` (trả Series). Không dùng `df.get('A','B')` để lấy nhiều cột.

```python
df[['Tên', 'Giới Tính']]
#     Tên Giới Tính
# 0    An       Nam
# 1  Bình        Nữ
# 2  Minh        Nữ
```

- **Theo hàng và cột:** slide dùng `df` có index nhãn `'a', 'b', 'c'`.

| | `df.loc[hàng, cột]` | `df.iloc[hàng, cột]` |
|---|---|---|
| Chọn theo | **Nhãn** (label) | **Vị trí số nguyên**, đếm từ 0 |
| Ví dụ slide | `df.loc[['a','c'], ['Tên','Tuổi']]` | `df.iloc[[0, 2], [0, 1]]` |
| Kết quả | hàng a (An, 15), hàng c (Minh, 25) | giống bên trái |
| Slicing | `'a':'c'` **lấy cả nhãn cuối** | `0:3` **không lấy vị trí cuối** (như `range`) |
| Lỗi hay gặp | nhãn không có trong index → `KeyError` | vị trí vượt phạm vi → `IndexError` (df 10 hàng thì `df.iloc[10]` lỗi) |

Ví dụ thêm (TLĐ và đề): `df.loc['b', 'Ten']` → `'Binh'`; `df.loc['b':, :'Tuoi']`; `df.iloc[1, 0]` → `'Binh'`; `df.iloc[1:, :2]`; `df.iloc[-1]` = dòng cuối; `df.iloc[::2]` = các dòng ở vị trí chẵn; `df.iloc[:, 1:3]` = mọi hàng, cột vị trí 1 và 2; `df.iloc[2:7, 1:4]` = hàng 2–6, cột 1–3. `df.loc[5]` chỉ chạy khi index **có nhãn 5**; với index mặc định 0, 1, 2… thì nhãn trùng số thứ tự nên `df.loc[1:3, "A"]` lấy hàng **1, 2, 3**.

### Lọc dữ liệu bằng "mặt nạ"
- **Bước 1:** tạo mặt nạ True/False, ví dụ `mask = df['Tuổi'] > 15` (một Series kiểu bool). **Bước 2:** ốp mặt nạ `df[mask]` → chỉ giữ hàng True.
- Nhiều điều kiện: **`&`** (và), **`|`** (hoặc), **`~`** (phủ định); **mỗi điều kiện bọc trong ngoặc đơn `()`**. Không dùng `and`/`or` của Python.

```python
# df có index 'a','b','c': An 15 Nam / Bình 20 Nữ / Minh 25 Nữ
mask = df['Tuổi'] > 15
mask            # a False, b True, c True
df[mask]        # b Bình 20 Nữ ; c Minh 25 Nữ

mask = (df['Tuổi'] > 15) & (df['Tên'] == 'Bình')
df[mask]        # b Bình 20 Nữ
```

- Theo đề: tạo cột mới `df['flag'] = df['value'] > 10` (cột bool); `df["total"] = df["a"] + df["b"]` (tổng hai cột); `df['age'] = 20` (broadcast một giá trị cho mọi hàng).

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (30 câu):** khởi tạo Series (`pd.Series(list)`)/DataFrame (`pd.DataFrame(dict)`), index mặc định tự sinh số nguyên từ 0 khi không chỉ định, `df.columns` lấy tên cột, `df.tail()` mặc định 5 dòng, chọn cột bằng `df[[...]]` (không dùng `df.get()`), `.loc` theo nhãn (index phải có nhãn đó mới hoạt động, chỉ nhận nhãn không nhận vị trí) vs `.iloc` theo vị trí (đếm từ 0, chặn trên không bao gồm, chấp nhận chỉ số âm/slicing `::2` để lấy dòng cuối/dòng chẵn, vượt phạm vi báo `IndexError`, không nhận tên cột dạng chuỗi), `df.describe()` (count/mean/std/min/phân vị/max) vs `df.info()` (tổng số dòng, danh sách cột, số non-null, kiểu dữ liệu), so sánh cột với số trả Series True/False, lọc nhiều điều kiện bằng `&` và ngoặc đơn cho từng điều kiện (không dùng `and`), gán cột mới bằng tổng hai cột hoặc broadcast (`df['age'] = 20`).

---

## Bài 6: Nhập và lưu trữ dữ liệu — ⭐⭐

> Slide `bai-5-nhap-va-luu-tru-du-lieu.pdf`. Ma trận đề: 2 câu (Hiểu, Vận dụng). Dữ liệu thực hành: thư mục `Bai5/Data` trong file zip.

### CSV (Comma-Separated Values)
- Tệp **văn bản thuần** (plain text) chứa bảng đơn giản; mỗi dòng một bản ghi, các giá trị ngăn bởi **ký tự phân tách**: dấu phẩy `,`, chấm phẩy `;` hoặc tab `\t`. Ví dụ `id,name,price` / `1,Apple,20` → bảng 3 cột.
- Phổ biến vì **cực nhẹ** (không định dạng màu, công thức) và **độc lập hệ thống** (MISA, SAP, HubSpot, CRM… đều xuất/nhập CSV).

### Đọc CSV: `pd.read_csv()`
- Mặc định coi **dòng đầu tiên là tiêu đề cột (header)**, tự suy luận kiểu dữ liệu từng cột, tự gán **chỉ số dòng 0, 1, 2…**.

| Tình huống | Tham số |
|---|---|
| File không có dòng tiêu đề (ERP/WMS xuất thẳng dữ liệu) | `header=None` (cột đặt tên 0, 1, 2…) hoặc tự đặt tên bằng **`names=[...]`** |
| Ký tự phân tách khác dấu phẩy (Việt Nam/châu Âu dùng `,` làm dấu thập phân nên phần mềm kế toán xuất `;`; file log dùng tab) | **`sep=';'`**, `sep='\t'` |
| Dùng một cột định danh (Mã hàng, Mã giao dịch) làm index | **`index_col='Ma_Hang'`** |
| Bỏ dòng rác đầu file (tên công ty, tên báo cáo, ngày lập) | **`skiprows=N`** hoặc `skiprows=[0, 1, 2, 3]` |
| Chỉ đọc thử N dòng đầu để xem trước (TLĐ) | **`nrows=100`** |
| Chuyển cột ngày tháng (mặc định đọc thành chuỗi `object`) sang `datetime64` | **`parse_dates=['Thoi_Gian']`** |
| Hiển thị đúng tiếng Việt | `encoding='utf-8-sig'` |

```python
import pandas as pd
df_don_hang = pd.read_csv('data/don_hang_ban_le.csv', encoding='utf-8-sig')
print(df_don_hang.head(3))

# File không có header: tự đặt tên cột
ten_cot = ['So_Luong', 'Don_Gia', 'Thanh_Tien', 'Ten_Hang_Hoa', 'Ma_Phieu']
df_xuat_kho = pd.read_csv('data/xuat_kho_raw.csv', names=ten_cot, encoding='utf-8-sig')

# sep=';' vì file xuất từ MISA định dạng Việt Nam; Ma_Hang làm Index
df_ton_kho = pd.read_csv('data/bao_cao_ton_kho.csv', sep=';',
                         index_col='Ma_Hang', encoding='utf-8-sig')

# Bỏ 4 dòng đầu (3 dòng tiêu đề trang + 1 dòng trống)
df_cong_no = pd.read_csv('data/bao_cao_misa_dirty.csv',
                         skiprows=[0, 1, 2, 3], encoding='utf-8-sig')
```

- Theo đề: file có dòng mô tả **ở giữa** header và dữ liệu thì bỏ đúng các dòng đó bằng chỉ số, ví dụ header ở dòng 0, mô tả ở dòng 1, 2 → `skiprows=[1, 2]`; ghi chú ở dòng 0, header ở dòng 1 → `skiprows=[0], header=0`. Tiêu đề nằm ở dòng thứ 3 của file không header → `df = pd.read_csv(path, header=None); df.columns = df.iloc[2]; df = df.drop(2)`.
- ⚠️ Lỗi `Error tokenizing data. C expected 5 fields, saw 7` (số cột không đều): tạm bỏ dòng lỗi bằng `on_bad_lines="skip"`, ghi log và kiểm tra nguồn — không có trong slide/TLĐ, theo đáp án hệ thống.

### Xuất CSV: `to_csv()`
- **`index=False`**: không ghi thừa cột số thứ tự 0, 1, 2… vô nghĩa. **`encoding='utf-8-sig'`**: bắt buộc với tiếng Việt để Excel trên Windows hiển thị đúng dấu.

```python
df_ht = df_don_hang[df_don_hang['Trang_Thai'] == 'Hoan thanh']
df_ht.to_csv('data/don_hang_hoan_thanh.csv', index=False, encoding='utf-8-sig')
```

### Excel và CSV

| Tiêu chí | Microsoft Excel (XLSX) | CSV (văn bản phẳng) |
|---|---|---|
| Định dạng | Tệp **nhị phân** phức tạp | Tệp **văn bản** thuần tuý |
| Số trang tính | Chứa được **nhiều sheet** | **Duy nhất một** bảng phẳng |
| Dung lượng | Thường nặng hơn nhiều | Rất nhẹ, dễ truyền tải |
| Tính năng bổ trợ | Định dạng màu, công thức, biểu đồ | Chỉ lưu dữ liệu thô |

### Đọc và xuất Excel
- `pd.read_excel()` **mặc định chỉ nạp sheet đầu tiên**; đọc sheet cụ thể dùng **`sheet_name=`**.
- `pd.ExcelFile(duong_dan)` mở file **một lần**, xem danh sách sheet bằng `.sheet_names`, đọc từng sheet bằng `.parse(sheet_name=...)` → nhanh hơn khi đọc nhiều sheet.
- Xuất nhiều sheet vào một file: **`pd.ExcelWriter`** kết hợp **`with`** (tự đóng file an toàn sau khi ghi), mỗi DataFrame gọi `.to_excel(writer, sheet_name=..., index=False)`.
- Theo TLĐ: Pandas đọc/ghi `.xlsx` qua thư viện **`openpyxl`**; openpyxl còn dùng để mở lại file và định dạng (in đậm, tô màu tiêu đề, độ rộng cột, chèn công thức SUM, AVERAGE, IF).

```python
duong_dan = 'data/bao_cao_doanh_nghiep.xlsx'
# Cách 1: đọc thẳng một sheet
df_bh = pd.read_excel(duong_dan, sheet_name='Lich_Su_Ban_Hang')
# Cách 2: ExcelFile để duyệt cấu trúc file trước
xls = pd.ExcelFile(duong_dan)
print('Cac sheet:', xls.sheet_names)   # ['Nhan_Vien', 'Lich_Su_Ban_Hang']
df_nv = xls.parse(sheet_name='Nhan_Vien')

with pd.ExcelWriter('data/bao_cao_quy_1_2025.xlsx') as writer:
    df_nv.to_excel(writer, sheet_name='Danh_Sach_NV', index=False)
    df_bh.to_excel(writer, sheet_name='Giao_Dich_Ban_Hang', index=False)
```

### Xử lý sự cố khi nhập dữ liệu
- **Phát hiện ô trống:** Pandas ghi nhận ô trống là **NaN** (Not a Number). Tác hại: sai lệch tính lương, thống kê nhân sự, lỗi mô hình dự báo. Đếm theo cột: `df_nv.isnull().sum()`.
- **Sơ đồ chọn cách xử lý (slide 3.3):** Phát hiện ô trống (NaN) → hai nhánh:
  - Cột **định danh cốt lõi** bị trống (Họ tên) → **`dropna`**: loại bỏ hàng, dòng đó không có giá trị phân tích.
  - Có thể **suy luận/mặc định** (Lương, Chức vụ) → **`fillna`**: điền giá trị thay thế ("Chưa phân công") hoặc lương trung bình.

```python
df_nv_sach = df_nv.dropna(subset=['Ho_Ten'])        # PA1: bỏ hàng thiếu Ho_Ten
df_nv_filled = df_nv.copy()                          # PA2: điền
df_nv_filled['Chuc_Vu'] = df_nv_filled['Chuc_Vu'].fillna('Chua phan cong')
df_nv_filled['Luong_Co_Ban'] = df_nv_filled['Luong_Co_Ban'].fillna(
    df_nv_filled['Luong_Co_Ban'].mean())             # điền lương trung bình

df_bh_dt = pd.read_excel('data/bao_cao_doanh_nghiep.xlsx',
                         sheet_name='Lich_Su_Ban_Hang', parse_dates=['Thoi_Gian'])
thang_2 = df_bh_dt[df_bh_dt['Thoi_Gian'].dt.month == 2]   # lọc giao dịch tháng 2
print(f'So giao dich thang 2: {len(thang_2)}')
```

- Theo TLĐ: chuyển ngày sau khi đã đọc bằng `pd.to_datetime(df["order_date"], errors="coerce")` (ngày lỗi thành `NaT`), có thể chỉ định `format="%d/%m/%Y"`. Đổi kiểu cột số bị đọc thành chuỗi bằng **`.astype(int)`**; `astype` báo lỗi nếu còn NaN nên **`fillna()` trước rồi `astype()`** sau: `df_ds["Dan_So"].fillna(0).astype(int)`.

### Bộ quy tắc vàng (sơ đồ tổng kết slide)

| 1. NHẬP (Read) | 2. LÀM SẠCH (Clean) | 3. XUẤT (Write) |
|---|---|---|
| `read_csv(sep, header, index_col)`, `read_excel(sheet_name, skiprows)` | `.isnull().sum()`, `dropna()`, `fillna()`, `parse_dates` | `to_csv(index=False, utf-8-sig)`, `to_excel(ExcelWriter)` |

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (27 câu):** tham số `header`/`names`/`index_col`/`sep` khi đọc CSV (đọc file mặc định dùng dòng đầu làm header, `names` tự đặt tên cột, `sep="\t"`/`sep=";"` tuỳ ký tự phân tách), đọc nhiều sheet Excel bằng `pd.ExcelFile`/`sheet_name` (mặc định đọc sheet đầu tiên, mở file một lần để tối ưu hiệu năng khi đọc nhiều sheet), thư viện `openpyxl`, đổi kiểu dữ liệu bằng `.astype()`, xử lý file có dòng mô tả thừa (`skiprows`, kết hợp `header=None`+`df.iloc[]`+`drop()` khi tiêu đề nằm sâu trong file), `nrows` để xem trước dữ liệu, lỗi tokenizing khi đọc CSV, xuất dữ liệu bằng `to_csv()`/`to_excel()` (đúng tên file, `index=False` để bỏ cột chỉ mục) và ghi nhiều sheet bằng `ExcelWriter`.

---

## Bài 7: Tiền xử lý dữ liệu — ⭐⭐⭐

> Slide `bai-6-lam-sach-va-chuan-bi-du-lieu.pdf`. Ma trận đề: 2 câu (Hiểu, Vận dụng).

### Dữ liệu thiếu (missing data)
- **Khái niệm:** một hoặc nhiều giá trị **không được ghi lại hoặc không tồn tại**. Các dạng biểu diễn: **`NaN`** (Not a Number), **`NULL`**, **`None`**, **`""`** (chuỗi rỗng), **`-999`** (giá trị sentinel). Trong Pandas, thiếu kiểu số là `NaN` (`np.nan`); thiếu kiểu thời gian là `NaT`.
- Ví dụ slide (bảng sinh viên 5 hàng × 5 cột): slide ghi "Tổng 6 ô thiếu / 25 ô = 24% missing". ⚠️ Bảng in trên slide chỉ có 5 ô NaN (5/25 = 20%), con số 6 ô không khớp hình.
- **Tỷ lệ thiếu** của một cột:

$$
\text{Tỷ lệ thiếu} = \frac{\text{số ô thiếu} }{\text{tổng số ô} } \times 100\%
$$

| Nguyên nhân | Ví dụ |
|---|---|
| Lỗi thu thập dữ liệu | Cảm biến hỏng, form bỏ trống, lỗi nhập liệu |
| Người dùng không phản hồi | Bỏ qua câu hỏi khảo sát, từ chối cung cấp |
| Lỗi ghép nối dữ liệu | JOIN các bảng không khớp (thiếu foreign key) |
| Dữ liệu lịch sử | Thêm cột mới nhưng bản ghi cũ không có dữ liệu |
| Giá trị không áp dụng | Thông tin không thực sự tồn tại |

| Tác động | Ý nghĩa |
|---|---|
| ↓ Hiệu suất | Mô hình không học được đầy đủ các mẫu (pattern) |
| Bias | Dự đoán thiên lệch về nhóm có dữ liệu đầy đủ |
| Crash | Thuật toán học máy báo lỗi khi đầu vào có giá trị thiếu |
| Variance | Giảm phương sai ảo nếu điền sai cách |

### Phát hiện dữ liệu thiếu

```python
import pandas as pd
import numpy as np
data_missing = {
    'Tên': ['An', 'Nam', 'Chi', 'Linh', 'Vy'],
    'Tuổi': [25, np.nan, 30, 28, None],
    'Lương': [1500, 1800, np.nan, 2200, 1600],
    'Phòng ban': ['IT', 'Marketing', None, 'IT', 'Marketing'],
}
df_missing = pd.DataFrame(data_missing)
#     Tên  Tuổi   Lương  Phòng ban
# 0    An  25.0  1500.0         IT
# 1   Nam   NaN  1800.0  Marketing
# 2   Chi  30.0     NaN       None
# 3  Linh  28.0  2200.0         IT
# 4    Vy   NaN  1600.0  Marketing
```

| Lệnh | Kết quả với `df_missing` |
|---|---|
| `df_missing.isna()` hoặc `.isnull()` | DataFrame True/False, **True = thiếu** |
| `df_missing.notna()` hoặc `.notnull()` | Ngược lại, **True = có dữ liệu** |
| `df_missing.isna().sum()` | Số ô thiếu **theo từng cột**: Tên 0, Tuổi 2, Lương 1, Phòng ban 1 |
| `df_missing[['Tuổi', 'Lương']].isna().sum()` | Tuổi 2, Lương 1 |
| `df_missing.isna().any()` | Cột nào có thiếu: Tên False, Tuổi True, Lương True, Phòng ban True |
| `df_missing.isna().sum().sum()` | **Tổng** số ô thiếu cả bảng: **4** |
| `df.isnull().mean()` (đề) | **Tỷ lệ** thiếu theo từng cột (trung bình của True = 1, False = 0) |

### Xử lý dữ liệu thiếu

| Cách | Làm gì | Khi nào dùng |
|---|---|---|
| **Loại bỏ** (Deletion) | Xoá hàng/cột có dữ liệu thiếu | Tỷ lệ thiếu nhỏ (**< 5%**) |
| **Thay thế** (Imputation) | Điền **trung bình, trung vị hoặc mode** | Dữ liệu thiếu **ngẫu nhiên** |
| **Dự đoán** (Prediction) | Kỹ thuật dự đoán giá trị thiếu (phức tạp) | Dữ liệu thiếu **có quy luật** (phân tích nguyên nhân, xử lý cẩn thận) hoặc dữ liệu quan trọng |

**Loại bỏ — `dropna()`:**

| Lệnh | Tác dụng | Kết quả với `df_missing` |
|---|---|---|
| `dropna()` = `dropna(how='any')` (mặc định `axis=0`) | Xoá **hàng** có **ít nhất một** ô thiếu | Còn hàng 0 (An), 3 (Linh) |
| `dropna(how='all')` | Xoá hàng **thiếu toàn bộ** | Không xoá hàng nào |
| `dropna(axis=1)` | Xoá **cột** có ít nhất một ô thiếu | Chỉ còn cột Tên |
| `dropna(subset=['Lương', 'Phòng ban'], how='all')` | Chỉ xét các cột được chỉ định | Xoá hàng 2 (Chi thiếu cả Lương và Phòng ban) |
| `dropna(thresh=2)` | Giữ hàng có **ít nhất 2 giá trị không thiếu** | Ví dụ bảng điểm: xoá hàng Đông (chỉ có Họ tên) |

```python
student_data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Đông'],
    'Toán': [8.0, np.nan, np.nan, np.nan],
    'Văn':  [7.5, 6.0, np.nan, np.nan],
    'Anh':  [9.0, 8.5, 7.0, np.nan],
}
df_students = pd.DataFrame(student_data)
df_cleaned = df_students.dropna(thresh=2)
# Giữ An (4 giá trị), Bình (3), Chi (2: Họ tên, Anh); bỏ Đông (1: chỉ Họ tên)
```

Nhược điểm lớn nhất của xoá hàng: **giảm kích thước mẫu**. Cột thiếu quá nhiều (ví dụ 90%) thì nên **loại bỏ cột**.

**Thay thế — `fillna()`, `ffill()`, `bfill()`:**

```python
# a) Giá trị cố định cho từng cột
df_fill_fixed = df_missing.fillna({'Tuổi': 0, 'Lương': 0, 'Phòng ban': 'Chưa xác định'})
# b) Trung bình: Lương thiếu của Chi = (1500 + 1800 + 2200 + 1600) / 4 = 1775.0
df_fill_mean = df_missing.copy()
df_fill_mean['Lương'] = df_fill_mean['Lương'].fillna(df_fill_mean['Lương'].mean())
# c) Trung vị: Tuổi thiếu của Nam, Vy = median(25, 30, 28) = 28.0
df_fill_median = df_missing.copy()
df_fill_median['Tuổi'] = df_fill_median['Tuổi'].fillna(df_fill_median['Tuổi'].median())
# d) Mode (giá trị xuất hiện nhiều nhất) cho biến phân loại; mode() trả Series nên lấy [0]
df_fill_mode = df_missing.copy()
df_fill_mode['Phòng ban'] = df_fill_mode['Phòng ban'].fillna(df_fill_mode['Phòng ban'].mode()[0])
# IT và Marketing cùng xuất hiện 2 lần, mode()[0] lấy 'IT' -> Chi được điền 'IT'
# e) Giá trị trước đó (forward fill)
df_filled = df_missing.ffill()     # hoặc ffill(axis=0)
# Nam lấy Tuổi 25.0 của An; Chi lấy Lương 1800.0, Phòng ban 'Marketing' của Nam; Vy lấy Tuổi 28.0
# f) Giá trị đứng sau (backward fill)
df_filled = df_missing.bfill()
# Nam lấy Tuổi 30.0 của Chi; Chi lấy Lương 2200.0, Phòng ban 'IT' của Linh; Vy vẫn NaN (không có hàng sau)
```

Công thức điền:

$$
\text{mean} = \frac{1500 + 1800 + 2200 + 1600}{4} = 1775
$$

- **Mean** bị kéo về phía **ngoại lai (outlier)**, **median** ít bị ảnh hưởng → dữ liệu có outlier (ví dụ vài khách mua rất nhiều lần) nên điền **median**. Biến **phân loại** (Giới tính, Tỉnh thành) điền **mode** (Mode imputation). Dữ liệu thiếu có quy luật → **phân tích nguyên nhân trước** rồi mới chọn cách xử lý.

### Dữ liệu trùng lặp (duplicate data)
- **Khái niệm:** bản ghi **xuất hiện nhiều hơn một lần**, cùng hoặc gần giống nội dung. **Trùng lặp chính xác**: mọi cột giống hệt. **Trùng lặp gần đúng**: khác nhỏ do viết tắt, lỗi chính tả, định dạng (ví dụ "Trần Bình" và "Tran Binh"; "Minh" và "minh").

| Nguyên nhân | Tác động |
|---|---|
| Gộp nhiều nguồn (JOIN, UNION nhiều bảng, file, hệ thống) | **Bias thống kê**: dòng trùng làm tăng trọng số nhóm đó → phân phối lệch |
| Nhập liệu thủ công (submit form nhiều lần) | **Giảm độ chính xác**: mô hình overfit trên dữ liệu trùng |
| Đồng bộ dữ liệu lỗi (chèn nhiều lần) | **Sai số đánh giá**: test trùng train → metric không thật |
| Copy/Paste dữ liệu | **Lãng phí tài nguyên**: bộ nhớ, thời gian huấn luyện |
| Crawl dữ liệu web nhiều lần | |

"Thu thập thiếu dữ liệu" là nguyên nhân gây **thiếu**, không phải gây **trùng**.

```python
data_khachhang = {
    'TenKH': ['Nam', 'Hoa', 'Nam', 'Trung', 'Hoa', 'Thanh'],
    'Tuoi': [25, 30, 25, 35, 30, 28],
    'ThanhPho': ['Hà Nội', 'TP.HCM', 'Hà Nội', 'Đà Nẵng', 'TP.HCM', 'Hà Nội'],
    'SoDienThoai': ['0123456789', '0987654321', '0123456789',
                    '0111222333', '0987654321', '0999888777'],
}
df_khachhang = pd.DataFrame(data_khachhang)
df_khachhang.duplicated()          # F, F, True, F, True, F  (đánh dấu lần xuất hiện SAU)
df_khachhang.duplicated().sum()    # 2  -> có 2 hàng bị lặp
df_khachhang[df_khachhang.duplicated()]        # hàng 2 (Nam), 4 (Hoa)
df_khachhang.drop_duplicates(subset=['ThanhPho'])  # giữ hàng đầu mỗi thành phố: 0, 1, 3
df_khachhang.drop_duplicates(keep='first')     # mặc định: giữ hàng trước -> 0, 1, 3, 5
df_khachhang.drop_duplicates(keep='last')      # giữ hàng sau cùng -> 2, 3, 4, 5
df_khachhang.drop_duplicates(keep=False)       # xoá mọi hàng có trùng -> 3, 5
```

### Chuẩn hoá dữ liệu (Normalization / Standardization)
- **Khái niệm:** biến đổi các đặc trưng về **cùng một thang đo** để thuật toán học máy ổn định và chính xác hơn.
- **Vì sao cần:** đơn vị khác nhau, độ lớn lệch nhau → mô hình **dựa trên khoảng cách bị thiên vị số lớn**, chỉ học từ đặc trưng thang đo lớn, bỏ qua đặc trưng thang đo nhỏ (dù có thể quan trọng hơn).
- **Normalization (chuẩn hoá):** co giãn về khoảng cố định, thường $[0, 1]$. **Standardization (tiêu chuẩn hoá):** biến đổi theo mean và std để có mean = 0, std = 1.

**Min-Max Scaling** (về khoảng $[0, 1]$, không làm mất phân phối ban đầu):

$$
X' = \frac{X - X_{\min} }{X_{\max} - X_{\min} }
$$

**Z-Score Standardization** (mean = 0, std = 1; không bị giới hạn khoảng, thường nằm trong $-3$ đến $+3$):

$$
X' = \frac{X - \text{mean} }{\text{std} }, \qquad \text{mean} = \frac{1}{N}\sum_{i=1}^{N} X_{i}, \qquad \text{std} = \sqrt{\frac{1}{N}\sum_{i=1}^{N}\left(X_{i} - \text{mean}\right)^{2} }
$$

**Ví dụ tính tay** (slide), điểm $D = [30, 50, 70, 90, 100]$:

- Min-Max: $X_{\min} = 30$, $X_{\max} = 100$, khoảng $= 100 - 30 = 70$.
- Z-score:

$$
\text{mean} = \frac{30 + 50 + 70 + 90 + 100}{5} = 68
$$

$$
\text{std} = \sqrt{\frac{(-38)^{2} + (-18)^{2} + 2^{2} + 22^{2} + 32^{2} }{5} } = \sqrt{\frac{3280}{5} } = \sqrt{656} \approx 25.61
$$

| $X$ | $X - X_{\min}$ | Min-Max $X'$ | $X - \text{mean}$ | Z-score $X'$ |
|---|---|---|---|---|
| 30 | 0 | 0/70 = 0.00 | −38 | −38/25.61 = −1.48 |
| 50 | 20 | 20/70 = 0.29 | −18 | −18/25.61 = −0.70 |
| 70 | 40 | 40/70 = 0.57 | 2 | 2/25.61 = 0.08 |
| 90 | 60 | 60/70 = 0.86 | 22 | 22/25.61 = 0.86 |
| 100 | 70 | 70/70 = 1.00 | 32 | 32/25.61 = 1.25 |

⚠️ Slide ghi 0.07 và 1.24 (cắt bớt chữ số); làm tròn đúng là 0.08 và 1.25 (code in `0.07808688`, `1.2493901`).

![Min-Max và Z-score cho D = [30, 50, 70, 90, 100]](tai-lieu/hinh/bai7-minmax-zscore.png)

_Cùng năm điểm sau hai cách chuẩn hoá: Min-Max giữ khoảng cách tương đối và dồn về [0, 1]; Z-score dời tâm về 0 (mean = 68) và chia cho std = 25.61._

```python
import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler
data = np.array([30, 50, 70, 90, 100]).reshape(-1, 1)   # 1D -> 2D (5, 1)
scaled = MinMaxScaler().fit_transform(data)
# [[0.] [0.28571429] [0.57142857] [0.85714286] [1.]]
z = StandardScaler().fit_transform(data)
# [[-1.48365074] [-0.70278193] [0.07808688] [0.85895569] [1.2493901]]
```

- `fit_transform()` = `fit()` (học/tính min, max hoặc mean, std) + `transform()` (áp công thức). `StandardScaler` dùng std chia $N$ nên khớp số tính tay; còn `df[cot].std()` của Pandas chia $N-1$.
- Theo đề: cột gần như hằng số (99.9% là "Việt Nam") → **loại bỏ** vì độ biến thiên quá thấp, gần như không có thông tin.

### Bài tập cuối slide (tóm tắt yêu cầu)
1. Dữ liệu thiếu: đếm thiếu theo cột và tổng; xoá hàng có từ 2 giá trị thiếu trở lên (`thresh` phù hợp); điền DiemToan, DiemLy, DiemHoa bằng **trung vị**, cột Lop bằng **mode**; kiểm tra không còn thiếu.
2. Trùng lặp: tìm trùng chính xác (mọi cột trừ MaDon); chuẩn hoá cột KhachHang về cùng chữ hoa/thường ("Minh" và "minh") rồi kiểm tra trùng theo `['KhachHang', 'SanPham', 'ThanhPho']`; xoá trùng giữ lần đầu; so sánh số hàng trước/sau.
3. Chuẩn hoá: `MinMaxScaler` và `StandardScaler` cho DiemThi, SoGioHoc, kiểm tra mean ≈ 0, std ≈ 1.

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (24 câu):** quy trình làm sạch dữ liệu bắt đầu bằng khám phá/hiểu dữ liệu, biểu diễn/phát hiện giá trị thiếu (`NaN`/`NaT`, `isnull().sum()`/`isna().sum()` theo cột, `isnull().mean()` tỷ lệ thiếu), chiến lược xử lý thiếu (loại cột quá nhiều thiếu — vd ~90%, mean bị kéo lệch bởi outlier trong khi median bền vững hơn, mode cho biến phân loại, `dropna()` mặc định xoá hàng (`axis=0` = theo hàng) — nhược điểm chính là giảm kích thước mẫu, `dropna(axis=1)` xoá cột, `fillna(0)` điền giá trị cố định, phân tích nguyên nhân trước khi xử lý), chuẩn hoá dữ liệu (mục tiêu đưa về cùng thang đo, `StandardScaler` với phân phối chuẩn → đa số nằm trong [−3, 3]) và cột ít biến thiên nên loại bỏ, dữ liệu trùng lặp (`drop_duplicates()`, `duplicated().sum()` = 5 nghĩa là có 5 hàng bị lặp, nguyên nhân: lỗi nhập liệu/ghi nhận trùng/gộp nguồn — khác với nguyên nhân gây thiếu dữ liệu).

---

## Bài 8: Chuyển hoá và biến đổi dữ liệu — ⭐⭐

> Slide `bai-7-sap-xep-bien-doi-du-lieu.pdf` (Sắp xếp và biến đổi dữ liệu). Ma trận đề: 1 câu (Hiểu).

### Chỉ số phân cấp (MultiIndex / hierarchical indexing)
- Cho phép **một trục (hàng hoặc cột) có nhiều cấp chỉ số**, tổ chức dữ liệu nhiều cấp độ.
- Nên dùng khi: dữ liệu **có cấu trúc phân cấp** (Quốc gia → Thành phố, Kênh → Chiến dịch); cần **tổng hợp thống kê theo nhiều chiều** cùng lúc; muốn truy xuất nhóm dữ liệu linh hoạt (`loc`, `xs`).
- Thao tác chính: `set_index()`, `sort_index()`, `groupby(level=...)`, `reset_index()`; TLĐ thêm `swaplevel()` (hoán đổi thứ tự các cấp) và truy cập một phần `df.loc["UK"]`.

```python
df_multi = df.set_index(['Country', 'City'])   # 2 cột thành MultiIndex
df_sorted = df_multi.sort_index()              # sắp alphabet theo từng cấp
# Country  City         Sales
# UK       London        1300
# UK       Manchester    1100
# USA      Los Angeles   1800
# Vietnam  Hanoi         1000

summary = df.groupby(level='Channel').sum()   # tổng theo cấp Channel
#           Spend  Impressions
# Email       300         8000
# Facebook    800        18000
# Google     1100        27000
df_flat = summary.reset_index()   # index trở lại thành CỘT dữ liệu (trước khi merge, xuất file)
```

- `df.set_index('ID')` biến cột ID thành chỉ số hàng; Index dùng để **định danh và truy cập** các hàng. `reset_index()` → index cũ **trở thành một cột dữ liệu**.

### Kết hợp dữ liệu: `pd.merge()` và `pd.concat()`
- **`pd.merge()`** nối theo **cột khoá chung** (giống JOIN trong SQL), 4 kiểu `how=`:

| `how=` | Giữ lại |
|---|---|
| `'inner'` (**mặc định**) | Chỉ dòng có khoá xuất hiện ở **cả hai** bảng |
| `'left'` | **Toàn bộ bảng trái**; NaN nếu bảng phải không khớp |
| `'right'` | **Toàn bộ bảng phải** |
| `'outer'` | Tất cả dòng của cả hai; NaN nếu không khớp |

- Thực tế **ưu tiên left join** để không mất dữ liệu bảng chính. Khoá khác tên giữa hai bảng: `left_on='id', right_on='cust_id'`; nối theo index bảng phải: `right_index=True` (đề). Sai lầm nghiêm trọng nhất khi merge: **sai khoá kết nối**.

```python
pd.merge(left, right, on='key', how='left')
pd.merge(left, right, left_on='id', right_on='cust_id')

# Ví dụ 3 bảng: gán khách hàng vào giao dịch, rồi gán chiến dịch (left join giữ cả 6 giao dịch,
# kể cả giao dịch không có campaign -> không mất doanh thu)
df1 = pd.merge(transactions, customers, on='customer_id', how='left')
df2 = pd.merge(df1, campaigns, on='campaign_id', how='left')
revenue_by_channel = df2.groupby('channel')['amount'].sum()
```

- **`pd.concat()`** nối theo **trục**: `axis=0` nối theo **hàng (dọc)** — ghép các bảng **cùng cấu trúc cột**; `axis=1` nối theo cột (ngang); `keys=[...]` tạo MultiIndex phân biệt nguồn; `join='outer'` giữ tất cả cột (NaN nếu thiếu).
- Phân biệt: **merge theo khoá, concat theo trục**.

```python
concat_df = pd.concat(
    objs=[df_enterprise, df_contract, df_additional],
    axis=0, join='outer',
    keys=['Doanh nghiep', 'Hop dong', 'Bo sung'],
    names=['Nguon du lieu'],
)
```

### Xoay trục: `stack()`, `unstack()`, `pivot()`, `melt()`
- **`stack()`**: chuyển **cột thành hàng** — từ dạng **rộng sang dài**, đưa tên cột vào trục chỉ số (tạo **MultiIndex**, kết quả thường là Series). **`unstack()`**: xoay ngược về dạng rộng.

```python
df = pd.DataFrame(data).set_index('Linh_vuc')     # cột: 2021, 2022, 2023
df_long = df.stack()                              # rộng -> dài
df_long.index.set_names(['Linh_vuc', 'Nam'], inplace=True)
df_long.name = 'So_vu_xu_phat'
df_wide = df_long.unstack()                       # dài -> rộng
```

- Theo TLĐ: `pivot()` / `melt()` là cặp xoay trục theo cột giá trị; **`pivot` tương đương `set_index` rồi `unstack`**.
  - `df.pivot(index="date", columns="item", values="value")`: dòng là các ngày, **giá trị của cột "item" thành tên cột mới**, ô điền từ "value" (dài → rộng). Không tính tổng (tính tổng theo nhóm là `groupby`/`pivot_table`).
  - `pd.melt(df, id_vars="key", value_vars=["A", "B"])`: chuyển các cột A, B **thành các hàng** (cột `variable`, `value`), giữ "key" làm cột định danh (rộng → dài). Khác `stack()` ở chỗ `melt` đưa cột thành **dữ liệu trong cột mới**, không tạo MultiIndex.

| | Dạng rộng (wide) | Dạng dài (long/tidy) |
|---|---|---|
| Đặc điểm | Dễ đọc; phù hợp **báo cáo**, pivot table, Excel | **Mỗi hàng là một quan sát**; **nhiều hàng, ít cột** |
| Được yêu cầu bởi | Người đọc báo cáo | `groupby()`, seaborn, plotly |
| Tạo bằng | `unstack()`, `pivot()`, `pivot_table()` | `stack()`, `melt()` |

Nguyên tắc: **lưu trữ ở dạng dài**, chỉ chuyển sang dạng rộng khi cần báo cáo hoặc so sánh theo thời gian.

- **`groupby()`** chia dữ liệu thành các **nhóm theo khoá** rồi tổng hợp (`sum`, `mean`…).

### Bài tập cuối slide
Dữ liệu vi phạm hành chính (Thương mại, Tài chính, Lao động; 2021–2023): `set_index('Linh_vuc')` → `stack()` thành dạng dài, đặt tên Series `So_vu_xu_phat` → `groupby(level='Nam').mean()` → `unstack()` về dạng rộng và so với dữ liệu ban đầu → nâng cao: tạo 2 bảng Dân sự, Hình sự rồi `concat` cả 3 với `keys`.

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (24 câu):** `merge()` theo khoá (các kiểu `how=` — `inner` mặc định chỉ giữ khoá khớp cả hai bảng, `right`, `left` ưu tiên bảng chính, `right_index=True` nối theo index bên phải; bổ sung thông tin khách hàng = ghép theo cột dựa trên khoá; sai khoá kết nối là lỗi nghiêm trọng nhất) vs `concat()` theo trục (`axis=0` xếp chồng hàng cho các bảng cùng cấu trúc cột), `MultiIndex`/chỉ số phân cấp (nhiều cấp chỉ số trên một trục, áp dụng cho cả trục hàng và cột), `set_index()`/`reset_index()` (index cũ trở thành cột dữ liệu), `stack()` (tạo MultiIndex) vs `unstack()` vs `melt()` (chuyển cột thành hàng dữ liệu mới), `groupby()` chia nhóm theo khoá, chuyển đổi rộng–dài bằng `pivot()`/`melt()` (dạng dài: nhiều hàng ít cột) và khi nào nên giữ dạng wide (báo cáo bảng)/long.

---

## Bài 9: Trực quan hoá dữ liệu — ⭐⭐⭐

> Slide `bai-8-truc-quan-hoa-du-lieu.pdf`. Ma trận đề: 3 câu (Nhớ, Hiểu, Vận dụng). Notebook thực hành `Bai8/Bài8_Tutorial.ipynb` và dữ liệu `Bai8/sales_sample.csv` (60 giao dịch) trong file zip; các hình dưới đây vẽ lại từ đúng dữ liệu và code đó.

### Vai trò và định nghĩa
- Dữ liệu dạng bảng khó đọc, khó thấy quy luật. Trực quan hoá giúp: **nhìn nhanh xu hướng**, **so sánh nhóm**, **phát hiện điểm bất thường**, **hiểu mối quan hệ giữa các biến**, **truyền đạt kết quả** dễ hiểu.
- **Định nghĩa:** quá trình biểu diễn thông tin, dữ liệu bằng **hình ảnh** (biểu đồ, đồ thị, bản đồ, dashboard). Mục tiêu không phải làm dữ liệu đẹp hơn mà giúp người xem **hiểu nhanh hơn, ra quyết định tốt hơn**.
- Biểu đồ tốt trả lời 3 câu hỏi: dữ liệu đang nói gì? thông tin nào quan trọng nhất? người xem nên hiểu/hành động thế nào?
- **Công cụ:** **Matplotlib** — thư viện **nền tảng**, kiểm soát chi tiết từng thành phần, hợp khi cần tuỳ chỉnh kỹ. **Seaborn** — **xây dựng trên Matplotlib**, cú pháp ngắn, hợp vẽ nhanh biểu đồ thống kê, giao diện mặc định đẹp.

### Thiết lập chung (notebook thực hành)

```python
import pandas as pd
import matplotlib.pyplot as plt     # viết tắt plt theo quy ước
import seaborn as sns               # viết tắt sns
sns.set_theme(style="whitegrid")    # nền trắng có lưới
plt.rcParams["figure.figsize"] = (10, 6)   # rcParams: cấu hình tham số MẶC ĐỊNH
plt.rcParams["axes.titlesize"] = 18
plt.rcParams["axes.labelsize"] = 13

df = pd.read_csv("sales_sample.csv")
print("Số dòng, số cột:", df.shape)   # (60, 14)
df.info()
df.isna().sum()
```

Các hàm Matplotlib cơ bản: `plt.figure(figsize=(10, 6))` tạo vùng vẽ; `plt.xlabel()`, `plt.ylabel()` nhãn trục; **`plt.title()` đặt tiêu đề**; `plt.grid()` lưới; `plt.tight_layout()` tự căn để nhãn không bị cắt; `plt.show()` hiển thị.

### Sáu loại biểu đồ cơ bản

| Biểu đồ | Dùng để | Hàm |
|---|---|---|
| Đường (Line chart) | Xu hướng **theo thời gian** | `plt.plot()` |
| Cột (Bar chart) | **So sánh giá trị giữa các nhóm** | `plt.bar()` (`plt.barh()` cột ngang) |
| Phân phối (Histogram) | **Phân phối của một biến số** | `plt.hist()` |
| Phân tán (Scatter plot) | **Mối quan hệ giữa hai biến số** | `plt.scatter()` |
| Hộp (Boxplot) | Phân phối, **trung vị, độ phân tán, giá trị ngoại lai** | `plt.boxplot()` ⚠️ (slide không có code) |
| Nhiệt (Heatmap) | Mức độ tương quan hoặc **ma trận giá trị** bằng màu | `sns.heatmap()` |

**1) Line chart** — giá trị tăng hay giảm, xu hướng chung, giai đoạn tăng/giảm mạnh, điểm bất thường.

```python
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
monthly_sales = df.groupby("Month")["Sales"].sum().reindex(month_order)  # tránh sắp theo alphabet
plt.figure(figsize=(10, 6))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o", linewidth=2.5)
plt.xlabel("Month"); plt.ylabel("Total Sales"); plt.title("Sales Trend by Month")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout(); plt.show()
```

![Line chart tổng doanh thu theo tháng](tai-lieu/hinh/bai9-line-chart.png)

_Doanh thu tăng dần từ đầu năm (đáy tháng 2: 68,000), đạt đỉnh tháng 8 (130,000) rồi giảm về cuối năm — dấu hiệu mùa vụ hoặc chiến dịch bán hàng._

**2) Bar chart** — nhóm cao nhất, thấp nhất, khoảng cách giữa các nhóm, nhóm cần ưu tiên. Tên danh mục dài thì dùng **cột ngang `plt.barh()`** (đề).

```python
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
plt.bar(category_sales.index, category_sales.values)
plt.grid(axis="y", linestyle="--", alpha=0.5)
```

![Bar chart doanh thu theo nhóm sản phẩm](tai-lieu/hinh/bai9-bar-chart.png)

_Electronics và Grocery doanh thu cao nhất; Beauty thấp hơn rõ rệt, cần xem lại nhu cầu, tồn kho, giá bán hoặc marketing._

**3) Histogram** — giá trị tập trung ở đâu, lệch trái/phải, có nhiều giá trị bất thường, phân bố đều hay tập trung. Dữ liệu liên tục được chia thành các **khoảng (bin)**; `bins=20` là chia thành 20 khoảng.

```python
plt.hist(df["Sales"], bins=20, edgecolor="black")
plt.xlabel("Sales"); plt.ylabel("Frequency"); plt.title("Distribution of Sales")
```

![Histogram phân phối Sales, bins=20](tai-lieu/hinh/bai9-histogram.png)

_Phần lớn giao dịch ở mức 10,000–27,000; chỉ vài giao dịch trên 29,000._

- **Độ rộng bin (bin width)** quyết định hình dạng: cùng dữ liệu nhưng bin khác nhau cho hình khác nhau. Bin **quá nhỏ** → biểu đồ **nhiễu**, khó thấy xu hướng; bin **quá lớn** → mất chi tiết (có thể che mất phân phối hai đỉnh — bimodal, ví dụ lớp phân hoá rõ thành nhóm giỏi và nhóm yếu). ⚠️ Hình so sánh số bin dưới đây tự vẽ thêm để minh hoạ câu hỏi của đề, slide không có.

![Cùng dữ liệu Sales vẽ với 4, 20 và 60 bin](tai-lieu/hinh/bai9-histogram-bin-width.png)

_Cùng 60 giá trị Sales: 4 bin (rộng ≈ 5,550) chỉ còn một khối thô; 60 bin (rộng ≈ 370) lởm chởm, khó đọc xu hướng._

**4) Scatter plot** — hai biến có tăng cùng nhau không, biến này tăng thì biến kia giảm không, có nhóm nổi bật, có ngoại lai. **Mỗi điểm là một quan sát** (ví dụ chi phí quảng cáo và doanh thu).

```python
plt.scatter(df["Sales"], df["Profit"], alpha=0.8)   # alpha: điểm hơi trong suốt khi chồng nhau
```

![Scatter plot Sales và Profit](tai-lieu/hinh/bai9-scatter.png)

_Xu hướng dương: doanh thu càng cao lợi nhuận thường càng cao; điểm doanh thu cao mà lợi nhuận thấp (Sales ≈ 26,000 nhưng Profit ≈ 3,200) cần kiểm tra chiết khấu, chi phí._

**5) Heatmap** — thể hiện giá trị bằng **màu**, quan sát nhiều giá trị cùng lúc, phát hiện nhanh vùng cao/thấp (doanh thu theo khu vực × danh mục, tương quan giữa các biến, khung giờ cao điểm trong tuần).

```python
sales_matrix = df.pivot_table(values="Sales", index="Category",
                              columns="Region", aggfunc="sum")
sns.heatmap(sales_matrix, annot=True, fmt=",.0f", cmap="Blues", linewidths=0.5)
# annot=True: ghi số trong ô; cmap="Blues": màu càng đậm giá trị càng lớn
```

![Heatmap doanh thu theo nhóm sản phẩm và khu vực](tai-lieu/hinh/bai9-heatmap.png)

_Grocery rất mạnh ở North (101,500) và West (111,000) nhưng yếu ở East (24,900); Beauty yếu nhất ở West (15,500). Slide 17 minh hoạ heatmap với số liệu khác, hình này dùng dữ liệu thực hành._

**6) Boxplot** — so sánh phân phối giữa các nhóm: đường giữa hộp là **trung vị**, hai cạnh hộp là $Q_{1}$ và $Q_{3}$ (độ dài hộp là IQR), râu kéo tới giá trị xa nhất trong phạm vi $1.5 \cdot \text{IQR}$, điểm ngoài râu là **ngoại lai** ⚠️ (quy tắc râu không có trong slide).

![Boxplot doanh thu theo nhóm sản phẩm](tai-lieu/hinh/bai9-boxplot.png)

_Electronics có trung vị doanh thu mỗi giao dịch cao nhất (≈ 24,000); Beauty thấp nhất; dữ liệu mẫu không có điểm ngoại lai. Hình vẽ thêm từ dữ liệu thực hành, slide chỉ có hình minh hoạ boxplot._

### Chọn biểu đồ phù hợp
Không có biểu đồ nào hợp mọi tình huống; chọn dựa trên **loại dữ liệu, mục tiêu phân tích, thông điệp, người xem**. Câu hỏi đầu tiên: **mục tiêu trình bày là so sánh, phân bố, mối quan hệ hay thành phần?**

| Muốn xem | Dùng |
|---|---|
| Phân phối | Histogram hoặc boxplot |
| So sánh nhóm | Bar chart |
| Xu hướng theo thời gian | Line chart (**không** dùng khi dữ liệu không có thứ tự/chuỗi rõ ràng) |
| Quan hệ giữa hai biến số | Scatter plot |
| Tỷ trọng (thành phần) | Pie chart hoặc stacked bar — **chỉ khi số nhóm ít** |
| Ma trận nhiều giá trị | Heatmap |

### Nguyên tắc vẽ biểu đồ

| Nguyên tắc | Nội dung |
|---|---|
| 1. Đúng tỷ lệ | Kích thước, chiều cao, độ dài, diện tích phản ánh đúng giá trị; không bóp méo/cắt trục làm chênh lệch trông lớn hơn thực tế (→ **Trung thực — Truthful**) |
| 2. Rõ ràng | Có **tiêu đề, nhãn trục, đơn vị đo, chú thích**; người xem biết đang nói về biến, thời gian, nhóm nào |
| 3. Dựa trên dữ liệu | Làm nổi bật khác biệt **có thật**; không tạo khác biệt giả bằng màu, hiệu ứng, trang trí |
| 4. Chuẩn hoá đơn vị | Tiền tệ, chuỗi thời gian: chú ý đơn vị, lạm phát, tỷ giá, quy mô |
| 5. Chiều dữ liệu | Số chiều trên biểu đồ **không vượt số chiều của dữ liệu** (bảng 2D không cần biểu đồ **3D** — 3D làm mất tính chính xác, khó so sánh) |
| 6. Có bối cảnh | Nguồn dữ liệu, giai đoạn, điều kiện so sánh, giới hạn của kết luận |

**Lỗi thường gặp:** chọn sai loại biểu đồ; **quá nhiều màu**; quá nhiều thông tin; thiếu tiêu đề/nhãn trục; không ghi đơn vị; **biểu đồ tròn với quá nhiều nhóm**; làm đẹp nhưng không rõ thông điệp. "Biểu đồ không cần phức tạp, cần giúp người xem hiểu nhanh hơn."

Theo đề (⚠️ không có trong slide): tiêu đề tốt **truyền đạt thông điệp chính**; **gắn nhãn trực tiếp** và dùng chú thích nhấn mạnh điểm quan trọng; tránh viết tắt khó hiểu; dùng màu có chủ đích, tránh cặp màu **không thân thiện với người mù màu**; giai đoạn **khám phá** ưu tiên **rõ ràng và nhanh** để phát hiện xu hướng, mẫu lặp, bất thường.

### Diễn giải và kể chuyện bằng dữ liệu
- Khi đọc biểu đồ, tự hỏi: biến nào, đơn vị gì, xu hướng chính, nhóm cao/thấp nhất, điểm bất thường, **ý nghĩa trong bối cảnh thực tế**. Diễn giải đi **từ quan sát dữ liệu đến ý nghĩa kinh doanh** (không chỉ nói "miền Bắc cao nhất, miền Trung thấp nhất" mà nêu hàm ý và việc cần phân tích thêm).
- **Báo cáo phân tích** gồm: mục tiêu → mô tả dữ liệu → các bước xử lý → biểu đồ và kết quả chính → diễn giải → kết luận và đề xuất (trình bày trên Colab notebook hoặc slide).
- **Kể chuyện bằng dữ liệu** (data storytelling): kết hợp dữ liệu và nghệ thuật kể chuyện để truyền đạt rõ ràng, hấp dẫn; cấu trúc **Bối cảnh → Câu hỏi phân tích → Insight/phát hiện chính → Hành động đề xuất**.

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (23 câu):** mục tiêu trực quan hoá ở giai đoạn khám phá (ưu tiên rõ ràng và nhanh để phát hiện mẫu, phát hiện xu hướng/bất thường) và các nguyên tắc trình bày (Trung thực — Truthful, gắn nhãn/chú thích rõ ràng, tránh viết tắt khó hiểu, tiêu đề truyền đạt thông điệp chính, dùng màu có chủ đích và thân thiện người mù màu, hạn chế biểu đồ 3D vì làm mất tính chính xác/khó so sánh), không có biểu đồ "tốt nhất" cho mọi tình huống, cách chọn biểu đồ theo mục tiêu trình bày (so sánh/phân bố/mối quan hệ/thành phần), các loại biểu đồ cơ bản (histogram — bin width ảnh hưởng hình dạng phân phối, phát hiện bimodal; scatter plot cho quan hệ 2 biến; line chart cho dữ liệu theo thời gian, không dùng khi dữ liệu không có thứ tự; heatmap cho dữ liệu ma trận/khung giờ cao điểm; `barh` khi tên danh mục dài) và cú pháp Matplotlib cơ bản (`plt.title()`, `plt.rcParams`).

---

## Phụ lục: Học máy có giám sát (ngoài 9 bài chính thức) — ⭐⭐

> Slide `bai-9-mo-hinh-hoc-may-co-giam-sat.pdf`, tương ứng Bài 9 của TLĐ nhưng **không có trong kế hoạch dạy học của đề cương chi tiết**. 20 câu trắc nghiệm hệ thống liên quan nằm trong mục "Ngoài 9 bài chính thức — Học máy có giám sát" ở [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md).

### Khái niệm cơ bản
- **Học máy (Machine Learning)** là một lĩnh vực của **trí tuệ nhân tạo (AI)**: dùng dữ liệu và thuật toán để bắt chước cách con người học, dần cải thiện độ chính xác. Thay vì lập trình tường minh các quy tắc, ta "dạy" máy học quy tắc **từ dữ liệu**. Mục tiêu: mô hình **dự đoán hoặc ra quyết định tự động**.
- Quan hệ bao hàm (sơ đồ vòng tròn): **Trí tuệ nhân tạo ⊃ Học máy ⊃ Học sâu**. Bốn hình thức học máy: **có giám sát**, **không giám sát**, **bán giám sát**, **tăng cường**.

| Hình thức (TLĐ) | Dữ liệu huấn luyện |
|---|---|
| Có giám sát (Supervised) | **Đã gán nhãn** (đặc trưng + nhãn) |
| Không giám sát (Unsupervised) | **Chưa gán nhãn**, mô hình tự tìm cấu trúc, quy luật |
| Bán giám sát (Semi-supervised) | Ít mẫu có nhãn, nhiều mẫu chưa có nhãn |
| Tăng cường (Reinforcement) | Không cần nhãn; tác nhân tương tác môi trường, nhận thưởng/phạt (thử và sai) |

- **Chu trình khai thác dữ liệu** (sơ đồ vòng 7 bước quanh "Dữ liệu"): 1 Xác định bài toán → 2 Thu thập dữ liệu → 3 Khám phá dữ liệu → 4 Xử lý dữ liệu → 5 Xây dựng mô hình → 6 Đánh giá mô hình → 7 Triển khai và giám sát → quay lại 1.
- **5 bước xây dựng mô hình học máy:** Bước 1 **thu thập dữ liệu** từ các nguồn → Bước 2 làm sạch dữ liệu, trích xuất đặc trưng → Bước 3 xây dựng mô hình với phương pháp phù hợp → Bước 4 đánh giá mô hình → Bước 5 triển khai mô hình.
- Thư viện: **scikit-learn** (nhiều thuật toán học máy, dễ dùng), NumPy (mảng `ndarray`), Pandas.

### Học có giám sát: hồi quy và phân lớp
- Mỗi mẫu gồm **đặc trưng đầu vào (features)** và **giá trị đầu ra (label)** đã biết. Ví dụ biến "Buy" nhận 0/1 là **label**.

| Bài toán | Dự đoán giá trị thuộc miền | Ví dụ |
|---|---|---|
| **Hồi quy** (Regression) | **Liên tục và vô hạn** | Giá nhà, nhiệt độ, lượng mưa, doanh thu |
| **Phân lớp** (Classification) | **Rời rạc và hữu hạn** | Phân loại giá nhà (low/medium/high), email spam/không spam, bệnh/khoẻ |

Sơ đồ của slide: bảng features (Diện tích, Số phòng ngủ, Tuổi nhà) + label (Giá) → Xây dựng mô hình học máy → Dự đoán nhãn của mẫu mới (1200 m², 4 phòng, 30 năm) → hồi quy cho ra **232 (nghìn USD)**, phân lớp cho ra **medium**.

- **Chia Train–Test:** mục tiêu đánh giá **khả năng tổng quát hoá**. Tập huấn luyện (train) để huấn luyện; tập kiểm tra (test) để đánh giá sau huấn luyện. Tỷ lệ phổ biến **80/20** hoặc **70/30**. **Không dùng dữ liệu test khi huấn luyện**; dữ liệu lớn có thể chia thêm **validation set** để tinh chỉnh tham số.

### Hồi quy tuyến tính (Linear Regression)
Ví dụ: diện tích $x_{1}$ càng lớn giá càng cao, số phòng ngủ $x_{2}$ càng nhiều giá càng cao, tuổi nhà $x_{3}$ càng lớn giá càng giảm → biểu diễn bằng hàm tuyến tính với vector đặc trưng $x = [x_{1}, x_{2}, x_{3}]$ và vector trọng số $w = [w_{1}, w_{2}, w_{3}]$:

$$
f(x) = w_{1}x_{1} + w_{2}x_{2} + w_{3}x_{3} = x^{T} w
$$

Cho $N$ mẫu $\left(x^{(j)}, y^{(j)}\right)$, tìm $w$ để **trung bình sai số bình phương** nhỏ nhất (hàm mất mát, chính là MSE chia thêm 2):

$$
J(w) = \frac{1}{2N}\sum_{j=1}^{N}\left(y^{(j)} - \left(x^{(j)}\right)^{T} w\right)^{2}
$$

$J(w)$ là hàm bậc hai của $w$ với hệ số dương nên đạt cực tiểu tại nghiệm của $J'(w) = 0$. Đặt $X = \left[x^{(1)}, x^{(2)}, \ldots, x^{(N)}\right]$ và $y = \left[y^{(1)}, y^{(2)}, \ldots, y^{(N)}\right]^{T}$:

$$
w^{*} = \arg\min_{w} J(w) = \left(X X^{T}\right)^{\dagger} X y
$$

($\dagger$ là giả nghịch đảo; nếu $X X^{T}$ khả nghịch thì bằng nghịch đảo thường.) TLĐ thêm hệ số tự do **bias** $b$ ("bias trick": thêm $x_{0} = 1$) để đường hồi quy không bị buộc đi qua gốc toạ độ:

$$
f(x) = b + w_{1}x_{1} + w_{2}x_{2} + \cdots + w_{m}x_{m}
$$

**Ví dụ tính (TLĐ, 4 ngôi nhà):** (2000 m², 5 phòng, 45 năm, 400), (1000, 3, 40, 200), (1500, 3, 30, 300), (800, 2, 30, 170) → $w \approx [0.207, -7.818, 0.497]$. Nhà mới (1200, 4, 30):

$$
f(x) = 1200 \times 0.207 + 4 \times (-7.818) + 30 \times 0.497 \approx 232.52 \text{ (nghìn USD)}
$$

⚠️ TLĐ in ma trận $X$ có tuổi nhà thứ tư là 36, nhưng bảng dữ liệu là 30; tính lại với 30 mới ra đúng $w$ và 232.52.

- **Ưu điểm:** dễ hiểu, nhanh, hiệu quả với dữ liệu tuyến tính. **Hạn chế:** không phù hợp khi quan hệ đầu vào–đầu ra **phi tuyến**.

### Đánh giá mô hình hồi quy
Với $n$ mẫu kiểm tra, $y_{i}$ là giá trị **quan sát** (slide ký hiệu $H^{obs}$), $\hat{y_{i} }$ là giá trị **dự báo** ($H^{pred}$), $\bar{y}$ và $\bar{\hat{y} }$ là trung bình của chúng:

$$
\text{MAE} = \frac{1}{n}\sum_{i=1}^{n}\left\lvert y_{i} - \hat{y}_{i} \right\rvert
$$

$$
\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^{n}\left(y_{i} - \hat{y}_{i}\right)^{2} }
$$

$$
\text{NSE} = 1 - \frac{\sum_{i=1}^{n}\left(y_{i} - \hat{y}_{i}\right)^{2} }{\sum_{i=1}^{n}\left(y_{i} - \bar{y}\right)^{2} }
$$

$$
R^{2} = \left[\frac{\sum_{i=1}^{n}\left(y_{i} - \bar{y}\right)\left(\hat{y}_{i} - \bar{\hat{y} }\right)}{\sqrt{\sum_{i=1}^{n}\left(y_{i} - \bar{y}\right)^{2} }\sqrt{\sum_{i=1}^{n}\left(\hat{y}_{i} - \bar{\hat{y} }\right)^{2} } }\right]^{2}
$$

| Độ đo | Miền giá trị | Tốt khi |
|---|---|---|
| MAE, RMSE | $\geq 0$ (cùng đơn vị với biến mục tiêu) | **Càng nhỏ** càng tốt (RMSE = 5 tốt hơn RMSE = 12) |
| NSE | $(-\infty, 1]$ | **Càng gần 1** |
| $R^{2}$ | $[0, 1]$ | **Càng gần 1**; $R^{2} = 0.92$ nghĩa là mô hình **giải thích được khoảng 92% sự biến thiên** của biến mục tiêu |

- ⚠️ $R^{2}$ trên slide là **bình phương hệ số tương quan** giữa giá trị quan sát và dự báo. Hàm `r2_score` của scikit-learn lại tính theo công thức của **NSE** (nên code slide in nhãn "NSE" bằng `r2_score`); hai số chỉ bằng nhau khi đánh giá hồi quy tuyến tính có hệ số tự do trên chính tập huấn luyện.

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.metrics import mean_absolute_error as MAE
from sklearn.metrics import mean_squared_error as RMSE   # ⚠️ thực ra là MSE

data = pd.read_csv('USA_Housing.csv')
dt_train, dt_test = train_test_split(data, test_size=0.3, shuffle=True)
X_train = dt_train.drop("Gia", axis=1); y_train = dt_train["Gia"]
X_test = dt_test.drop("Gia", axis=1);   y_test = dt_test["Gia"]

model = LinearRegression()
model.fit(X_train, y_train)            # huấn luyện trên tập train
print('w=', model.coef_)               # các trọng số
print('w0=', model.intercept_)         # hệ số tự do (bias)
y_pred = model.predict(X_test)         # dự đoán tập test
print("NSE: %.2f" % r2_score(y_test, y_pred))
print('MAE:', MAE(y_test, y_pred))
print('RMSE:', RMSE(y_test, y_pred))
```

⚠️ Code slide có hai chỗ chưa khớp: (1) phần mô tả ghi chia 80/20 nhưng `test_size=0.3` là 70/30; (2) `mean_squared_error` trả **MSE**, muốn RMSE phải lấy căn bậc hai (`np.sqrt(...)`, hoặc `root_mean_squared_error` ở scikit-learn bản mới).

### Hồi quy Logistic (Logistic Regression)
- Dùng cho bài toán **phân lớp** (dù tên là "hồi quy"). Ví dụ: 20 sinh viên ôn thi 0–6 giờ; học nhiều không chắc đỗ, học ít không chắc trượt, nhưng **học càng nhiều khả năng đỗ càng cao** → cần hàm biến đầu ra thành **xác suất** trong $(0, 1)$: **hàm sigmoid**.

$$
f(x) = \text{sigmoid}(x) = \frac{1}{1 + e^{-x} }
$$

- Sigmoid có giá trị trong khoảng $(0, 1)$; $x$ càng lớn thì $\text{sigmoid}(x)$ càng gần 1, $x$ càng nhỏ (âm) thì càng gần 0; $\text{sigmoid}(0) = 0.5$.

![Dữ liệu 20 sinh viên và hàm sigmoid](tai-lieu/hinh/ml-sigmoid.png)

_Trái: dữ liệu bảng slide 27 (giờ học 0.5–5.5; đỗ = 1, trượt = 0), vùng 1.75–3.5 giờ lẫn cả đỗ và trượt. Phải: hàm sigmoid như slide 29, ngưỡng 0.5 tại x = 0._

Hàm phân lớp và quy tắc gán nhãn:

$$
\hat{y}_{i} = f\left(w^{T} x_{i}\right) = \frac{1}{1 + e^{-w^{T} x_{i} } }
$$

Nếu $\hat{y_{i} } \geq 0.5$ thì gán nhãn **1**, ngược lại gán nhãn **0**. Ví dụ đề: xác suất 0.48 < 0.5 → lớp 0 ("không mua"); 0.75 ≥ 0.5 → lớp 1; xác suất 0.65 khi đổi ngưỡng từ 0.5 lên 0.7 → chuyển **từ lớp 1 sang lớp 0**.

Đặt $z^{(j)} = f\left(w^{T} x^{(j)}\right)$ là xác suất mẫu $j$ thuộc lớp 1. Xác suất gán đúng nhãn $y^{(j)}$ là $\left(z^{(j)}\right)^{y^{(j)} }\left(1 - z^{(j)}\right)^{1 - y^{(j)} }$. Cực đại tích các xác suất này khó, nên chuyển thành cực tiểu **negative log likelihood**:

$$
J(w) = -\sum_{j=1}^{N}\left[y^{(j)} \log z^{(j)} + \left(1 - y^{(j)}\right)\log\left(1 - z^{(j)}\right)\right]
$$

Tìm $w$ bằng **Gradient Descent**, công thức cập nhật ($\eta$ là tốc độ học):

$$
w = w + \eta\left(y^{(j)} - z^{(j)}\right)x^{(j)}
$$

### Đánh giá mô hình phân lớp
**Ma trận nhầm lẫn (Confusion Matrix):**

| | Dự đoán: True (1) | Dự đoán: False (0) |
|---|---|---|
| **Thực tế: True (1)** | **TP** (True Positive) | **FN** (False Negative) |
| **Thực tế: False (0)** | **FP** (False Positive) | **TN** (True Negative) |

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}
$$

$$
\text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}
$$

$$
\text{F1-score} = \frac{2 \times \text{Precision} \times \text{Recall} }{\text{Precision} + \text{Recall} }
$$

- **Precision**: trong các mẫu mô hình gán nhãn 1, bao nhiêu phần đúng là 1. **Recall**: trong các mẫu thực tế là 1, mô hình tìm ra được bao nhiêu. Ví dụ đề: TP = 40, FP = 10 → Precision = 40/50 = **0.80**. Precision = 0.95, Recall = 0.50 → dự đoán nhãn 1 rất đáng tin nhưng **bỏ sót nhiều mẫu thực tế là 1**.

```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, accuracy_score, recall_score, f1_score
data = pd.read_csv('./Data/loan_prediction_dataset.csv')   # 1.000 hồ sơ vay
# đặc trưng: age, income, credit_score, dependents, home_owner; nhãn: loan_approved (0/1)
train_data, test_data = train_test_split(data, test_size=0.2, shuffle=True)
X_train = train_data.drop("loan_approved", axis=1); y_train = train_data["loan_approved"]
X_test = test_data.drop("loan_approved", axis=1);   y_test = test_data["loan_approved"]
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print('Accuracy_score: ', accuracy_score(y_test, y_pred))
print('Precision_score: ', precision_score(y_test, y_pred, average="micro"))
print('Recall_score: ', recall_score(y_test, y_pred, average="micro"))
print('f1_score:', f1_score(y_test, y_pred, average="micro"))
```

⚠️ Với bài toán 2 lớp, `average="micro"` làm Precision, Recall, F1 đều **bằng Accuracy**; muốn đúng công thức ở trên (theo lớp 1) thì bỏ tham số `average` (mặc định `"binary"`).

### 🎯 Đề hỏi gì
- **Trắc nghiệm hệ thống (20 câu):** học máy thuộc **trí tuệ nhân tạo**; học có giám sát dùng dữ liệu **đã gán nhãn**, không giám sát dùng dữ liệu **chưa gán nhãn**; biến mục tiêu là **label**; tập dùng để huấn luyện là **tập huấn luyện**; bước đầu của quy trình xây dựng mô hình là **thu thập dữ liệu**; hồi quy tuyến tính dự báo **giá trị liên tục** (dự báo doanh thu theo chi phí quảng cáo là bài toán hồi quy); hồi quy logistic giải bài toán **phân lớp**, hàm **sigmoid** chuyển đầu ra thành **xác suất**, so xác suất với **ngưỡng** (0.5 hoặc ngưỡng mới) để ra lớp 0/1; ma trận nhầm lẫn (TP = thực tế 1, dự đoán 1), tính Precision, diễn giải Precision cao – Recall thấp; $R^{2}$ càng gần 1 càng tốt và $R^{2} = 0.92$ là giải thích 92% biến thiên; RMSE nhỏ hơn thì mô hình tốt hơn.
