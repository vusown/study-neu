# Cách học thuộc — Khoa học dữ liệu cơ bản trong kinh tế và kinh doanh

> **Mục tiêu: thuộc hết 221 câu** trong [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md) (201 câu thuộc 9 bài chính thức + 20 câu ngoài đề cương — học máy). Đề thi: 20 câu trắc nghiệm trên giấy, 60 phút.
> Kiến thức nền: [de-cuong.md](de-cuong.md).

## Mục lục

- [1. Đề thi ra gì và ưu tiên học](#1-đề-thi-ra-gì-và-ưu-tiên-học)
- [2. Cách học thuộc](#2-cách-học-thuộc)
- [3. Khung trả lời tự luận](#3-khung-trả-lời-tự-luận)
- [4. Bảng phải thuộc lòng](#4-bảng-phải-thuộc-lòng)
- [5. Quy luật đáp án và bẫy hệ thống](#5-quy-luật-đáp-án-và-bẫy-hệ-thống)
- [6. Những cặp dễ nhầm](#6-những-cặp-dễ-nhầm)
- [7. Lịch học thuộc](#7-lịch-học-thuộc)

## 1. Đề thi ra gì và ưu tiên học

| Phần | Điểm / số câu | Dạng | Lấy từ |
|---|---|---|---|
| Thi cuối kỳ | 20 câu, 0,5đ/câu, 60 phút | Trắc nghiệm trên giấy | Toàn bộ 9 bài, theo ma trận đề thi (xem [README.md](README.md)) |
| KT1 | 20 câu | Trắc nghiệm hệ thống, làm 3 lần lấy điểm cao nhất | Tuần 1–4 (Bài 1–4) |
| KT2 | 20 câu | Trắc nghiệm hệ thống, làm 3 lần lấy điểm cao nhất | Tuần 5–8 (Bài 5–8) |
| LTTN 1–9 | 10 câu/bài | Trắc nghiệm hệ thống, làm nhiều lần lấy điểm cao nhất | Từng bài tương ứng |

**Ưu tiên học** (theo ma trận đề thi — Bài 2, 3, 9 có nhiều câu nhất với 3 câu mỗi bài):
1. Bài 2, 3 (Python) và Bài 9 (trực quan hoá) — nhiều câu nhất
2. Bài 4–7 (NumPy, Pandas, nhập/lưu trữ, tiền xử lý) — 2 câu mỗi bài
3. Bài 1, Bài 8 — 1–2 câu

## 2. Cách học thuộc

### Học theo chủ đề, không học theo số thứ tự
Mở [ngan-hang-theo-chu-de.md](ngan-hang-theo-chu-de.md), học từng chủ đề.

### Mỗi chủ đề làm 3 bước
1. Đọc dòng 🔑 **Ghi nhớ**.
2. Che đáp án, tự trả lời từng câu.
3. Câu sai thì đánh dấu ❌, hôm sau làm lại.

### Môn lập trình: chạy thử code, không chỉ đọc
Mở Python (Jupyter/Colab/Google Colab) chạy lại ví dụ trong bài giảng và câu hỏi trắc nghiệm có đoạn code, để nhớ cú pháp chính xác thay vì đoán.

### Nhớ đáp án bằng từ khóa, không nhớ chữ cái
Thứ tự phương án trên hệ thống bị xáo trộn. Nhớ **từ khóa của đáp án đúng** (tên hàm, tên tham số, tên thư viện), không nhớ A/B/C/D.

## 3. Khung trả lời tự luận

> Môn thi trắc nghiệm hoàn toàn, không có phần tự luận. Mục này để trống.

## 4. Bảng phải thuộc lòng

| Nội dung | Câu nhớ |
|---|---|
| Tên biến hợp lệ | Không bắt đầu bằng chữ số (`2value` sai, `value2` đúng) |
| Kiểm tra kiểu dữ liệu | `type(x)` |
| Chỉ số âm | Đếm từ cuối: `s[-1]` là phần tử cuối, `s[-2:]` là 2 phần tử cuối |
| Nối tuple | `+` nối theo đúng thứ tự từng tuple gốc, không đảo chỗ |
| `5 == 5.0` | `True` — `==` so sánh theo giá trị, không phân biệt int/float |
| Precision | `TP/(TP+FP)` — trong số dự đoán là 1, bao nhiêu % thực sự là 1 |
| R² | Tỷ lệ phương sai của biến phụ thuộc được mô hình giải thích (R²=0.92 → giải thích ~92% biến thiên, không phải "sai 92%") |
| RMSE | Càng thấp càng tốt (sai số dự báo càng nhỏ) |

## 5. Quy luật đáp án và bẫy hệ thống

Các câu hệ thống chấm **khác bài giảng** hoặc dễ nhầm. Làm trên hệ thống thì chọn theo cột "Hệ thống chấm".

| Câu hỏi | Hệ thống chấm | Bài giảng / ghi chú |
|---|---|---|
| Cấu trúc if/elif/else có cú pháp dấu `:` đúng, phần thân hiển thị không thụt lề rõ ràng — "có hợp lệ không?" | **Sai về thụt lề (indentation)** _(câu 23)_ ❌ | Từng chọn "Hợp lệ" — sai vì không để ý thụt lề là bắt buộc trong Python, quyết định tính hợp lệ chứ không phải dấu `:` hay thứ tự elif/else |

**Quy luật chung:**
- Phương án có "chỉ", "luôn", "mọi trường hợp", "không cần" thường sai.
- Có phương án "Tất cả đáp án trên" thì kiểm tra từng phương án trước khi chọn.
- Câu về cú pháp Python/Pandas/NumPy: để ý dấu ngoặc, chỉ số bắt đầu từ 0, tên hàm/tham số viết hoa-thường chính xác.

## 6. Những cặp dễ nhầm

| Cặp | Phân biệt |
|---|---|
| List vs Tuple | List `[]` sửa được phần tử qua chỉ số (`list[i] = x`); Tuple `()` bất biến, gán lại chỉ số luôn báo `TypeError` |
| Gán `y = x` (list) vs sao chép | List là tham chiếu — `y = x` rồi sửa qua `x` thì `y` cũng đổi theo vì cùng trỏ một đối tượng, không phải hai bản độc lập |
| `for` vs `while` | `for`: biết trước số lần lặp (duyệt dãy/range/string/list/tuple). `while`: không biết trước, lặp đến khi điều kiện sai (kiểm tra điều kiện TRƯỚC khi chạy thân vòng lặp lần cuối, nên giá trị cuối có thể vượt ngưỡng) |
| `.loc` vs `.iloc` | `.loc`: chọn theo **nhãn** (tên cột/index). `.iloc`: chọn theo **vị trí số nguyên** — dùng nhãn chuỗi với `.iloc` luôn báo lỗi |
| `d.keys()` / `d.values()` / `d.items()` | Lần lượt trả về khoá / giá trị / cặp (khoá, giá trị) của dictionary |
| `df.describe()` vs `df.info()` | `describe()`: thống kê tóm tắt (trung bình, độ lệch chuẩn, phần tư...) của cột số. `info()`: kiểu dữ liệu và số lượng non-null, không phải thống kê |
| Chọn 1 cột vs nhiều cột trong DataFrame | 1 cột: `df["A"]` (trả Series). Nhiều cột: `df[["A","B"]]` — **phải có list lồng trong `[]`** |
| `header=None` + `names=[...]` vs `index_col` | `header=None`: file không có dòng tiêu đề. `names=[...]`: tự đặt tên cột. Cả hai độc lập với `index_col` (chọn cột nào làm chỉ mục) — câu hỏi hay yêu cầu kết hợp cả ba cùng lúc |
| `skiprows` vs `header` khi đọc file có dòng mô tả thừa | `skiprows=[...]` bỏ các dòng mô tả trước; `header=0` (tính trên phần còn lại sau khi skip) mới nhận đúng dòng tiêu đề thật |
| `NaN` vs `NaT` | `NaN`: giá trị thiếu kiểu số. `NaT`: giá trị thiếu kiểu thời gian/ngày tháng |
| Mean / Median / Mode imputation | Điền bằng trung bình / trung vị / giá trị xuất hiện nhiều nhất (mốt) |
| `dropna(axis=0)` vs `axis=1` | `axis=0`: xoá theo **hàng**. `axis=1`: xoá theo **cột** |
| `merge()` vs `concat()` | `merge()`: kết hợp theo **khoá chung** (như JOIN). `concat()`: nối đơn giản theo **trục** (hàng/cột), không cần khoá khớp |
| `merge(how=...)` | `inner` (mặc định): chỉ giữ khoá khớp cả hai bảng. `left`/`right`: ưu tiên giữ toàn bộ bảng chính (trái/phải), bổ sung thông tin khớp từ bảng còn lại |
| `stack()` vs `unstack()` | `stack()`: chuyển cột thành hàng (rộng→dài). `unstack()`: ngược lại, xoay về dạng rộng |
| `groupby()` | Chia dữ liệu thành các nhóm theo khoá (hoặc cấp chỉ số), rồi thống kê tổng hợp theo từng nhóm |
| Sai lầm nghiêm trọng nhất khi merge | Sai khoá kết nối — có thể ghép sai đối tượng, mất dòng hoặc nhân bản dòng |
| Bảng dài (long format) | Nhiều hàng, ít cột — mỗi hàng là một quan sát; phù hợp `groupby()`, seaborn/plotly |
| Khi nào không nên dùng line chart | Khi dữ liệu không có thứ tự/chuỗi rõ ràng — nối điểm bằng đường gây hiểu nhầm có xu hướng liên tục |
| Nguyên tắc dùng màu trong biểu đồ | Dùng có chủ đích để nhấn mạnh thông tin, giới hạn số màu, thân thiện với người mù màu — tránh dùng quá nhiều màu |
| `plt.rcParams` | Lưu trữ và cấu hình các tham số mặc định của Matplotlib (kích thước hình, cỡ chữ...) |
| Logistic Regression dùng cho bài toán gì | Phân lớp (classification) — hàm sigmoid chuyển đầu ra thành xác suất (0,1), ≥ngưỡng thì gán nhãn 1 |
| Thay đổi ngưỡng phân loại | Ngưỡng tăng → dễ bị gán lớp 0 hơn (ít mẫu đạt lớp 1); ngưỡng giảm → dễ gán lớp 1 hơn |
| Biến cục bộ (local) trong hàm | Gán biến bên trong hàm chỉ tạo bản cục bộ, không ảnh hưởng biến cùng tên bên ngoài hàm |
| Khối `else` trong `if` | Là tuỳ chọn; không có `else` thì khi điều kiện sai, chương trình chỉ bỏ qua, không gây lỗi |
| `dict` và khoá trùng | Khoá (key) luôn duy nhất; khai báo trùng khoá thì cặp sau ghi đè cặp trước |
| `"key" in dict` | Toán tử `in` với dict kiểm tra theo **khoá**, không phải theo giá trị |
| `stack()` vs `pd.melt()` | `stack()`: chuyển cột vào trục chỉ số, tạo `MultiIndex`. `melt()`: chuyển cột thành các hàng dữ liệu mới (không tạo MultiIndex) |
| Wide format dùng khi nào | Trình bày báo cáo dạng bảng cho người dùng cuối (dễ đọc); long format phù hợp hơn khi xây mô hình/trực quan hoá xu hướng/phân tích nhiều chiều |
| `pd.ExcelFile` khi đọc nhiều sheet | Mở file một lần, parse từng sheet — tránh mở/giải nén tệp nhiều lần, tối ưu hiệu năng I/O |
| Biểu đồ 3D | Nên hạn chế vì làm mất tính chính xác, khó so sánh chiều cao/diện tích/khoảng cách giữa các giá trị |
| Python phân biệt chữ hoa-thường | `value` và `Value` là hai biến khác nhau (case-sensitive) |
| Cú pháp định nghĩa hàm | `def tên_hàm():` — không có từ khoá `function`/`create function` như ngôn ngữ khác |
| `df.iloc[1:3, 'A']` | **Không hợp lệ** — `.iloc` chỉ nhận vị trí số nguyên, không nhận nhãn cột dạng chuỗi (phải dùng `.loc`) |
| `df.columns` | Trả về tên các cột; `df.index` là chỉ số hàng — không nhầm với `df.keys()`/`df.fields` (không phải cách chuẩn) |
| `df.info()` vs `df.describe()` | `info()`: tổng số dòng, danh sách cột, số lượng non-null, kiểu dữ liệu (cấu trúc). `describe()`: thống kê số liệu (count/mean/std/min/phân vị/max) |
| `df.duplicated().sum()` | Đếm số **hàng bị lặp lại** (đánh dấu True cho bản sao của hàng trước đó), không phải tổng số dòng hay số cột trùng tên |
| `reset_index()` | Index cũ trở thành **một cột dữ liệu** thường; index mới là số nguyên liên tục từ 0 |
| `sep` khi đọc file | Chọn theo ký tự phân tách thực tế của file: `\t` cho tab, `;` cho chấm phẩy, `,` là mặc định của CSV |
| `pivot()` vs `melt()` | `pivot()`: long → wide (giá trị cột `columns` thành tên cột mới). `melt()`: wide → long (`value_vars` gộp thành hàng, giữ `id_vars` làm định danh) |
| `set_index()` vs `reset_index()` | `set_index()`: biến một cột có sẵn thành index. `reset_index()`: đưa index về lại thành cột thường |
| `plot.bar()` vs `plot.barh()` | `bar()`: thanh đứng. `barh()`: thanh ngang — ưu tiên khi danh mục có tên dài, tránh chữ chồng chéo |
| Histogram vs Scatter plot vs Heatmap | Histogram: phân bố 1 biến liên tục (chia bin). Scatter: quan hệ giữa 2 biến liên tục. Heatmap: dữ liệu dạng ma trận 2 chiều (vd ma trận tương quan) |
| Bin width histogram quá nhỏ | Biểu đồ nhiễu, khó nhận diện xu hướng (không phải lỗi hay mất thông tin) |
| Nguyên tắc Trung thực (Truthful) trong trực quan hoá | Vi phạm khi trục/tỷ lệ bị bóp méo để tạo cảm giác xu hướng sai lệch (vd mốc thời gian không đều nhưng vẽ cách đều) |
| Label vs Feature | Label: biến mục tiêu cần dự đoán (vd "Buy" 0/1). Feature: biến đầu vào dùng để dự đoán |
| Học có giám sát vs không giám sát | Có giám sát: dữ liệu đã gán nhãn. Không giám sát: dữ liệu chưa gán nhãn |
| Ngưỡng phân loại (threshold) 0,5 | P(dự báo) < 0,5 → lớp 0; ≥ 0,5 → lớp 1 |
| Precision cao, Recall thấp | Dự đoán nhãn 1 đáng tin cậy, nhưng bỏ sót nhiều mẫu thực sự là 1 |
| `right_index=True` trong `merge()` | Dùng index của DataFrame bên phải làm khoá nối |
| Chỉ số phân cấp (hierarchical indexing) | Tên gọi khác của `MultiIndex` — nhiều cấp nhãn trên một trục |
| 3 trụ cột KHDL | Toán học & Thống kê, Khoa học máy tính, Kiến thức chuyên ngành — "quản lý nhân sự" không phải trụ cột |
| `set` vs `list` | `set` tự loại bỏ phần tử trùng khi khai báo; `list` giữ nguyên, kể cả trùng |
| Thứ tự ưu tiên toán tử số học | `**` (luỹ thừa) trước `*`/`%` (nhân/chia dư); cùng mức thì tính trái sang phải |
| Hàm không có `return` | Giá trị trả về mặc định là `None`, kể cả khi hàm có `print()` bên trong |
| Tham số mặc định (`def f(a, b=2)`) | Dùng khi gọi hàm không truyền đủ đối số; gọi `f(3)` thì `b` tự nhận giá trị mặc định |
| `.iloc[-1]` trên DataFrame | Lấy dòng cuối theo **vị trí** (chỉ số âm hợp lệ với `.iloc`); `.loc[-1]` tìm theo **nhãn** -1, không tồn tại nếu index không có nhãn đó |
| Index mặc định khi tạo Series/DataFrame | Không chỉ định `index` → Pandas tự sinh số nguyên liên tục từ 0 |
| `df.tail()` không truyền tham số | Mặc định trả về 5 dòng cuối (giống `df.head()` mặc định 5 dòng đầu) |
| Lọc nhiều điều kiện trong Pandas | Dùng `&` (không phải `and`), mỗi điều kiện phải bọc trong `()`: `df[(df.A>2) & (df.B<5)]` |
| `df.iloc[::2]` | Slicing `start:stop:step` với step=2 → lấy các hàng ở vị trí chẵn (0,2,4,...) |
| `sep="\t"` khi đọc file | Dùng khi các trường dữ liệu phân tách bằng ký tự tab, không phải dấu phẩy |
| Tiêu đề nằm sâu trong file (không phải dòng 0 hay có sẵn) | `header=None` đọc thô → gán `df.columns = df.iloc[n]` (n là vị trí dòng tiêu đề) → `df.drop(n)` loại dòng đó khỏi dữ liệu |
| `nrows=100` khi đọc CSV | Chỉ đọc 100 dòng đầu để xem trước, không tải toàn bộ file lớn |
| `index=False` khi `to_excel()`/`to_csv()` | Bỏ qua cột chỉ mục khi lưu file; mặc định Pandas lưu cả cột index |
| Mean vs Median khi dữ liệu có outlier lớn | Mean bị kéo lệch mạnh về phía outlier (vì cộng tổng); Median bền vững hơn (vì xếp theo thứ bậc) |
| `drop_duplicates()` vs nguyên nhân gây thiếu dữ liệu | `drop_duplicates()` xoá hàng trùng lặp; nguyên nhân trùng lặp là lỗi nhập liệu/ghi nhận nhiều lần/gộp nguồn — **không phải** do thu thập thiếu dữ liệu (đó là nguyên nhân của missing data) |

## 7. Lịch học thuộc

| Ngày | Nội dung |
|---|---|
| 1 | |
| | Làm 1 đề mẫu/đề thi thử bấm giờ, tự chấm |
| | Ôn bảng thuộc lòng (mục 4), bảng bẫy (mục 5), đọc lại các câu ⚡ và ❌ |
