# Đề cương — Khoa học dữ liệu cơ bản trong kinh tế và kinh doanh

> **Nguồn:** đề cương chi tiết học phần (mục 8 "Kế hoạch dạy học") và bài giảng/slide trong [`tai-lieu/`](tai-lieu/).
>
> **Mức độ ra thi:** ⭐⭐⭐ chắc chắn ra · ⭐⭐ hay ra · ⭐ ít ra. Cột **Nhớ/Hiểu/Vận dụng** theo ma trận đề thi (Phụ lục 1, xem [README.md](README.md)).
>
> **Mỗi bài có mục 🎯 "Đề hỏi gì"**, lấy từ đề thi mẫu, câu ôn tập và trắc nghiệm hệ thống. Câu hỏi và đáp án nằm ở [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md).
>
> ⚡ là chỗ **đáp án hệ thống khác bài giảng**. Làm trên hệ thống thì theo đáp án hệ thống.
>
> ⚠️ Số thứ tự bài dưới đây theo **đề cương chi tiết học phần**, có thể khác số "Bài"/"Buổi" ghi trên file slide gốc — xem bảng đối chiếu ở [README.md § Tài liệu](README.md#tài-liệu).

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

---

## Bài 1: Giới thiệu về khoa học dữ liệu và ứng dụng — ⭐⭐

### Tóm tắt
- Khái niệm và đặc điểm của khoa học dữ liệu
- Vai trò và ứng dụng của khoa học dữ liệu trong kinh tế, tài chính, marketing
- Các bước chính trong vòng đời một dự án khoa học dữ liệu
- Các loại dữ liệu phổ biến trong phân tích kinh doanh
- Giới thiệu ngôn ngữ lập trình Python cho khoa học dữ liệu

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (23 câu):** 4 loại phân tích dữ liệu (Descriptive/Diagnostic/Predictive/Prescriptive), 3 trụ cột KHDL (Toán-Thống kê, Khoa học máy tính, Kiến thức chuyên ngành), đặc thù dữ liệu kinh tế-kinh doanh (phản ánh hành vi con người) và vai trò chiến lược của dữ liệu, quy trình CRISP-DM (Business Understanding là bước đầu tiên, làm sạch dữ liệu xử lý thiếu/trùng lặp, đánh giá mô hình theo tác động thực tiễn), các vị trí nghề nghiệp (Operations Analyst, Financial Data Analyst, Marketing Analyst, chuyên gia phân tích dữ liệu tập trung khám phá xu hướng) và kỹ năng data storytelling.

---

## Bài 2: Ngôn ngữ lập trình Python — Phần 1 — ⭐⭐

### Tóm tắt
- Biến trong Python
- Véc-tơ, kiểu đối tượng có tính tuần tự (list, tuple, …)
- Thực hành với biến và kiểu đối tượng có tính tuần tự

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (23 câu):** quy tắc đặt tên biến và khai báo (Python phân biệt chữ hoa-thường), phân biệt list (có thể sửa qua chỉ số, `append()`, toán tử `in`, gán = tham chiếu, chỉ số âm, `list()` rỗng) với tuple (bất biến, nối bằng `+`), hàm `type()`, cắt chuỗi bằng slicing và chỉ số âm, toán tử số học và thứ tự ưu tiên (`**` trước `*`/`%`), so sánh `==` giữa int/float (`5 == 5.0` → True), ép kiểu (`int()`/`float()`/`str()`/`bool()`), `set` không cho phần tử trùng.

---

## Bài 3: Ngôn ngữ lập trình Python — Phần 2 — ⭐⭐⭐

### Tóm tắt
- Câu lệnh điều kiện
- Vòng lặp
- Hàm số
- Thực hành về câu điều kiện, vòng lặp, hàm số

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (27 câu):** cấu trúc if/elif/else và thụt lề ⚡ (khối `else` là tuỳ chọn, không có thì bỏ qua khi điều kiện sai), vòng lặp for/while (dừng khi điều kiện sai, duyệt được mọi iterable), hàm số (cú pháp `def tên():`, tham số mặc định, biến cục bộ không ảnh hưởng biến cùng tên bên ngoài, hàm không `return` trả về `None`, câu lệnh sau `return` không bao giờ chạy), phương thức dictionary (`keys()`/`values()`/`items()`, thêm/sửa khoá, khoá không trùng — khai báo trùng thì ghi đè, giá trị có thể là list, toán tử `in` kiểm tra theo khoá), và một câu lạc vào bài này về `.loc`/`.iloc` của Pandas.

---

## Bài 4: Thư viện NumPy — ⭐⭐

### Tóm tắt
- Giới thiệu về NumPy và mảng (array)
- Thực hành về mảng một và hai chiều

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (0 câu):**

---

## Bài 5: Thư viện Pandas — ⭐⭐⭐

### Tóm tắt
- Giới thiệu về Pandas và DataFrame
- Thực hành với DataFrame: lọc, nhóm, nối, tính toán

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (30 câu):** khởi tạo Series (`pd.Series(list)`)/DataFrame (`pd.DataFrame(dict)`), index mặc định tự sinh số nguyên từ 0 khi không chỉ định, `df.columns` lấy tên cột, `df.tail()` mặc định 5 dòng, chọn cột bằng `df[[...]]` (không dùng `df.get()`), `.loc` theo nhãn (index phải có nhãn đó mới hoạt động, chỉ nhận nhãn không nhận vị trí) vs `.iloc` theo vị trí (đếm từ 0, chặn trên không bao gồm, chấp nhận chỉ số âm/slicing `::2` để lấy dòng cuối/dòng chẵn, vượt phạm vi báo `IndexError`, không nhận tên cột dạng chuỗi), `df.describe()` (count/mean/std/min/phân vị/max) vs `df.info()` (tổng số dòng, danh sách cột, số non-null, kiểu dữ liệu), lọc nhiều điều kiện bằng `&` và ngoặc đơn cho từng điều kiện (không dùng `and`), gán cột mới bằng tổng hai cột hoặc broadcast (`df['age'] = 20`).

---

## Bài 6: Nhập và lưu trữ dữ liệu — ⭐⭐

### Tóm tắt
- Đọc và lưu dữ liệu ở định dạng văn bản
- Đọc dữ liệu từ Microsoft Excel
- Tương tác với cơ sở dữ liệu
- Thực hành đọc và lưu dữ liệu ở các định dạng trên

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (27 câu):** tham số `header`/`names`/`index_col`/`sep` khi đọc CSV (đọc file mặc định dùng dòng đầu làm header, `names` tự đặt tên cột, `sep="\t"`/`sep=";"` tuỳ ký tự phân tách), đọc nhiều sheet Excel bằng `pd.ExcelFile`/`sheet_name` (mặc định đọc sheet đầu tiên, mở file một lần để tối ưu hiệu năng khi đọc nhiều sheet), thư viện `openpyxl`, đổi kiểu dữ liệu bằng `.astype()`, xử lý file có dòng mô tả thừa (`skiprows`, kết hợp `header=None`+`df.iloc[]`+`drop()` khi tiêu đề nằm sâu trong file), `nrows` để xem trước dữ liệu, lỗi tokenizing khi đọc CSV, xuất dữ liệu bằng `to_csv()`/`to_excel()` (đúng tên file, `index=False` để bỏ cột chỉ mục) và ghi nhiều sheet bằng `ExcelWriter`.

---

## Bài 7: Tiền xử lý dữ liệu — ⭐⭐⭐

### Tóm tắt
- Định dạng dữ liệu cho phù hợp với mục tiêu nghiên cứu
- Xử lý giá trị ngoại lai và giá trị không quan sát được
- Thực hành làm sạch dữ liệu, xử lý dữ liệu ngoại lai, xử lý dữ liệu không quan sát được bằng cách loại bỏ

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (24 câu):** quy trình làm sạch dữ liệu bắt đầu bằng khám phá/hiểu dữ liệu, biểu diễn/phát hiện giá trị thiếu (`NaN`/`NaT`, `isnull().sum()`/`isna().sum()` theo cột), chiến lược xử lý thiếu (loại cột quá nhiều thiếu — vd ~90%, mean bị kéo lệch bởi outlier trong khi median bền vững hơn, mode cho biến phân loại, `dropna()` mặc định xoá hàng — nhược điểm chính là giảm kích thước mẫu, `dropna(axis=1)` xoá cột, `fillna()` điền giá trị cố định, phân tích nguyên nhân trước khi xử lý), chuẩn hoá dữ liệu (`StandardScaler`) và cột ít biến thiên nên loại bỏ, dữ liệu trùng lặp (`drop_duplicates()`, `duplicated().sum()` đếm số hàng bị lặp, nguyên nhân: lỗi nhập liệu/ghi nhận trùng/gộp nguồn — khác với nguyên nhân gây thiếu dữ liệu).

---

## Bài 8: Chuyển hoá và biến đổi dữ liệu — ⭐⭐

### Tóm tắt
- Chuyển đổi dữ liệu dữ định dạng rộng sang định dạng dài và ngược lại
- Mã hoá biến định tính
- Chuẩn hoá biến định lượng
- Tạo đặc trưng mới từ các đặc trưng ban đầu
- Thực hành chuyển hoá và biến đổi dữ liệu

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (24 câu):** `merge()` theo khoá (các kiểu `how=` — `inner` mặc định chỉ giữ khoá khớp cả hai bảng, `right`, `left` ưu tiên bảng chính, `right_index=True` nối theo index bên phải; sai khoá kết nối là lỗi nghiêm trọng nhất) vs `concat()` theo trục (`axis=0` xếp chồng hàng cho các bảng cùng cấu trúc cột), `MultiIndex`/chỉ số phân cấp (nhiều cấp chỉ số trên một trục), `set_index()`/`reset_index()` (index cũ trở thành cột dữ liệu), `stack()` (tạo MultiIndex) vs `unstack()` vs `melt()` (chuyển cột thành hàng dữ liệu mới), `groupby()` chia nhóm theo khoá, chuyển đổi rộng–dài bằng `pivot()`/`melt()` (dạng dài: nhiều hàng ít cột) và khi nào nên giữ dạng wide (báo cáo bảng)/long.

---

## Bài 9: Trực quan hoá dữ liệu — ⭐⭐⭐

### Tóm tắt
- Các loại biểu đồ cơ bản: histogram, scatter, bar
- Nguyên tắc chọn biểu đồ phù hợp để trực quan hoá một biến hoặc nhiều biến
- Nguyên tắc sử dụng màu sắc, hình dạng, kích thước để tăng tính diễn giải của đồ thị
- Diễn giải dữ liệu bằng đồ thị trực quan hoá
- Thực hành vẽ biểu đồ bằng Matplotlib và Seaborn

### Khái niệm / danh sách / con số cần thuộc
-

### 🎯 Đề hỏi gì
- **Đề thi mẫu:**
- **Câu ôn tập:**
- **Trắc nghiệm hệ thống (23 câu):** mục tiêu trực quan hoá ở giai đoạn khám phá (ưu tiên rõ ràng và nhanh để phát hiện mẫu, phát hiện xu hướng/bất thường) và các nguyên tắc trình bày (Trung thực — Truthful, gắn nhãn/chú thích rõ ràng, tránh viết tắt khó hiểu, tiêu đề truyền đạt thông điệp chính, dùng màu có chủ đích và thân thiện người mù màu, hạn chế biểu đồ 3D vì làm mất tính chính xác/khó so sánh), cách chọn biểu đồ theo mục tiêu trình bày (so sánh/phân bố/mối quan hệ/thành phần), các loại biểu đồ cơ bản (histogram — bin width ảnh hưởng hình dạng phân phối, phát hiện bimodal; scatter plot cho quan hệ 2 biến; line chart cho dữ liệu theo thời gian, không dùng khi dữ liệu không có thứ tự; heatmap cho dữ liệu ma trận/khung giờ cao điểm; `barh` khi tên danh mục dài) và cú pháp Matplotlib cơ bản (`plt.title()`, `plt.rcParams`).

> ⚠️ File slide `bai-9-mo-hinh-hoc-may-co-giam-sat.pdf` nói về **học máy có giám sát**, không thuộc 9 bài chính thức ở trên (xem [README.md § Tài liệu](README.md#tài-liệu)). 20 câu trắc nghiệm hệ thống liên quan nằm trong mục riêng "Ngoài 9 bài chính thức — Học máy có giám sát" ở [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md), không gắn vào bài nào ở đề cương này.
