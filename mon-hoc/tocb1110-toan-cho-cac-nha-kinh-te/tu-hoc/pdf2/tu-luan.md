# Tự học phần tự luận — Toán cho các nhà kinh tế (TOCB1110)

Tài liệu này dạy cách làm **3 câu tự luận** (mỗi câu 2 điểm, tổng 6 trên 10 điểm) cho người đã lâu không học toán. Mỗi dạng đi theo đúng một trình tự: nhận diện đề → kiến thức nền → công thức → nghĩa của từng ký hiệu → quy trình → ví dụ thật dễ → giải đề thi thật → cách trình bày lấy điểm → lỗi hay gặp → bài luyện có lời giải.

**Nguồn:** đề thi thật 29/11/2026 (mã 26723, 26724, 26725) và 12/12/2026 ca 1 (mã 26723), 3 đề mẫu hệ từ xa, ngân hàng câu hỏi của môn trong repo study-neu. Mọi đáp số trong tài liệu đã được tính lại độc lập. Đáp án đề thi thật là đáp án tham khảo của trung tâm luyện thi, không phải đáp án chính thức của trường. Các ví dụ dễ ở mục 6 của mỗi dạng là **ví dụ biên soạn** để tập, không phải câu trong đề.

## Đề thi có gì

Đề cuối kỳ 60 phút: 8 câu trắc nghiệm × 0,5 điểm và 3 câu tự luận × 2 điểm. Bảng dưới liệt kê đúng các câu tự luận trong mọi đề đang có:

| Đề | Câu 1 | Câu 2 | Câu 3 |
|---|---|---|---|
| Đề mẫu 1 | Tối ưu doanh thu một biến | Nguyên hàm (chia đa thức) | Lagrange: lợi ích với ngân sách |
| Đề mẫu 2 | Cực trị tuyệt đối trên đoạn | Giá trị tương lai dòng thu nhập (từng phần) | Xấp xỉ số gia hàm hai biến |
| Đề mẫu 3 | Doanh thu tối đa (đạo hàm thương) | Tìm hàm cầu (đổi biến) | Lagrange: $f = x^2 y$ |
| Thật 29/11 · 26723 | **Dạng 1** khảo sát hàm một biến | **Dạng 2** tích phân từng phần | **Dạng 3A** cực trị không điều kiện |
| Thật 29/11 · 26724 | **Dạng 1** | **Dạng 2** | **Dạng 3A** |
| Thật 29/11 · 26725 | **Dạng 1** | **Dạng 2** | **Dạng 3A** (trùng 26724) |
| Thật 12/12 · 26723 | **Dạng 1** | **Dạng 2** | **Dạng 3B** Lagrange lợi ích |

Nhận xét từ 4 đề thật đã có:

- Câu 1 luôn là **xét tăng, giảm và tìm cực trị** của hàm dạng tích hai lũy thừa, ví dụ $y = (2x-1)^2(1-3x)^3$.
- Câu 2 luôn là **tích phân từng phần** dạng $\int_0^1 (ax+b)e^{kx}\,dx$.
- Câu 3 là hàm hai biến: **cực trị không điều kiện** (3 mã đề ngày 29/11) hoặc **Lagrange** (ngày 12/12). Hai cách giải khác nhau nên tài liệu tách thành Dạng 3A và Dạng 3B.

::: chu_y Không có gì chắc chắn
Bốn đề thật là bằng chứng đề hay lặp dạng, không phải cam kết đề sau giống hệt. Đề mẫu còn có các biến thể khác (tối ưu ứng dụng, đổi biến, xấp xỉ). Phần cuối tài liệu giải cả các câu đề mẫu đó.
:::

## Phân bổ 60 phút gợi ý

| Phần | Thời gian | Việc cần làm |
|---|---|---|
| 8 câu trắc nghiệm | 15 phút | Câu nhận ra ngay làm trước, câu tính lâu để sau |
| Tự luận câu 1 | 13 phút | Đạo hàm, đặt nhân tử chung, bảng xét dấu, kết luận |
| Tự luận câu 2 | 10 phút | Đặt $u$, $dv$, tính $du$, $v$, áp công thức, thay cận |
| Tự luận câu 3 | 15 phút | Nhận ra có hay không có ràng buộc rồi giải |
| Soát lại | 7 phút | Dấu, phép tính, điều kiện, câu kết luận |

## Ôn đại số trước khi học

Phần lớn điểm mất ở tự luận là do sai đại số, không phải sai kiến thức mới. Bảy việc dưới đây dùng ở mọi dạng.

**1. Chuyển vế đổi dấu.** Giải $2x + 4 = 10$:

$$
2x = 10 - 4 \quad\Rightarrow\quad 2x = 6 \quad\Rightarrow\quad x = \dfrac{6}{2} = 3
$$

**2. Đặt nhân tử chung.** Nếu mọi hạng tử cùng chứa một thừa số thì rút nó ra ngoài: $6x^2 + 4x = 2x(3x + 2)$.

**3. Tích bằng 0.** Một tích bằng 0 khi một trong các thừa số bằng 0:

$$
(2x-1)(13-30x) = 0 \quad\Leftrightarrow\quad 2x - 1 = 0 \ \text{ hoặc } \ 13 - 30x = 0
$$

**4. Quy tắc lũy thừa.** Với $x > 0$:

$$
x^{a} \cdot x^{b} = x^{a+b}, \qquad \dfrac{x^{a}}{x^{b}} = x^{a-b}, \qquad x^{-a} = \dfrac{1}{x^{a}}, \qquad (xy)^{a} = x^{a} y^{a}
$$

Ví dụ: $x^{-0{,}75} \cdot x^{-0{,}25} = x^{-1} = \dfrac{1}{x}$.

**5. Cộng trừ phân số.** Quy đồng mẫu: $1 - \dfrac{39}{30} = \dfrac{30}{30} - \dfrac{39}{30} = -\dfrac{9}{30} = -\dfrac{3}{10}$.

**6. Lũy thừa số âm.** Mũ chẵn ra số dương, mũ lẻ giữ dấu âm: $\left(-\dfrac{2}{15}\right)^2 = \dfrac{4}{225}$, $\left(-\dfrac{3}{10}\right)^3 = -\dfrac{27}{1000}$.

**7. Giải hệ hai phương trình bậc nhất bằng phép thế.** Rút một ẩn từ phương trình đầu, thay vào phương trình sau, được phương trình một ẩn. Ví dụ hệ $x + y = 5$ và $x - y = 1$: rút $x = 5 - y$, thay vào phương trình sau: $5 - y - y = 1 \Rightarrow -2y = -4 \Rightarrow y = 2$, rồi $x = 5 - 2 = 3$.

# Dạng 1. Xét tăng, giảm và tìm cực trị hàm một biến

## 1. Nhận diện đề

Đề hỏi "xác định khoảng tăng, giảm và tìm cực trị của hàm số". Hàm trong đề thật luôn là tích của hai lũy thừa bậc nhất, ví dụ $y = (2x-1)^2(1-3x)^3$.

## 2. Kiến thức nền: đạo hàm là độ dốc

Đạo hàm $y'$ (đọc là "y phẩy") tại một điểm là **độ dốc** của đồ thị tại điểm đó:

- $y' > 0$ trên một khoảng: đồ thị đi lên, hàm **tăng** (đồng biến).
- $y' < 0$ trên một khoảng: đồ thị đi xuống, hàm **giảm** (nghịch biến).
- Tại điểm hàm đổi chiều, đồ thị nằm ngang nên $y' = 0$.

![Đạo hàm là độ dốc](../hinh/tl-dao-ham-do-doc.png)

*Hình 1. Với $y = x^2$: bên trái gốc tọa độ đồ thị đi xuống ($y' < 0$), bên phải đi lên ($y' > 0$). Tại $x = 1$, tiếp tuyến có độ dốc $y'(1) = 2$.*

**Cực trị** là chỗ hàm đổi chiều:

- Đang giảm chuyển sang tăng ($y'$ đổi dấu từ − sang +): **cực tiểu**, đáy của một thung lũng.
- Đang tăng chuyển sang giảm ($y'$ đổi dấu từ + sang −): **cực đại**, đỉnh của một ngọn đồi.
- $y' = 0$ nhưng **không đổi dấu**: không phải cực trị.

## 3. Công thức cần nhớ

$$
(x^{n})' = n x^{n-1}, \qquad (c)' = 0, \qquad (c \cdot u)' = c \cdot u'
$$

Đạo hàm của tích (quy tắc tích):

$$
(u \cdot v)' = u' \cdot v + u \cdot v'
$$

Đạo hàm của lũy thừa một biểu thức (quy tắc hàm hợp):

$$
\left[(ax+b)^{n}\right]' = n(ax+b)^{n-1} \cdot a
$$

Ví dụ: $\left[(2x-1)^2\right]' = 2(2x-1) \cdot 2 = 4(2x-1)$ và $\left[(1-3x)^3\right]' = 3(1-3x)^2 \cdot (-3) = -9(1-3x)^2$. Thừa số cuối ($2$ và $-3$) là hệ số của $x$ trong ngoặc, rất hay bị quên.

## 4. Nghĩa của ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| $D = \mathbb{R}$ | Tập xác định: mọi số thực $x$ đều thay vào được |
| $y'$ | Đạo hàm của $y$ theo $x$ |
| $(a; b)$ | Khoảng các số nằm giữa $a$ và $b$, không lấy hai đầu |
| $x_{CT}$, $y_{CT}$ | Hoành độ và giá trị cực tiểu |
| $x_{CĐ}$, $y_{CĐ}$ | Hoành độ và giá trị cực đại |

## 5. Quy trình 5 bước

1. Ghi tập xác định. Hàm là tích các đa thức nên $D = \mathbb{R}$.
2. Tính $y'$ bằng quy tắc tích và hàm hợp, rồi **đặt nhân tử chung** để $y'$ thành tích các thừa số bậc nhất.
3. Giải $y' = 0$ (cho từng thừa số bằng 0), xếp các nghiệm từ nhỏ đến lớn.
4. Lập bảng xét dấu $y'$. Thừa số có mũ chẵn, như $(1-3x)^2$, luôn $\ge 0$ nên không làm $y'$ đổi dấu.
5. Kết luận khoảng tăng, khoảng giảm, điểm cực đại, cực tiểu và giá trị hàm tại đó.

## 6. Ví dụ thật dễ (ví dụ biên soạn)

Xét tăng, giảm và tìm cực trị của $y = x^3 - 3x$.

Bước 1. $D = \mathbb{R}$.

Bước 2. $y' = 3x^2 - 3 = 3(x^2 - 1) = 3(x-1)(x+1)$.

Bước 3. $y' = 0 \Leftrightarrow x - 1 = 0$ hoặc $x + 1 = 0 \Leftrightarrow x = 1$ hoặc $x = -1$.

Bước 4. Thử một số trong mỗi khoảng để biết dấu:

| Khoảng | Số thử | $y'$ | Hàm số |
|---|---|---|---|
| $(-\infty; -1)$ | $x = -2$: $y' = 3(-3)(-1) = 9$ | + | tăng |
| $(-1; 1)$ | $x = 0$: $y' = 3(-1)(1) = -3$ | − | giảm |
| $(1; +\infty)$ | $x = 2$: $y' = 3(1)(3) = 9$ | + | tăng |

Bước 5. Hàm tăng trên $(-\infty; -1)$ và $(1; +\infty)$, giảm trên $(-1; 1)$. Tại $x = -1$, $y'$ đổi từ + sang − nên cực đại $y_{CĐ} = (-1)^3 - 3(-1) = -1 + 3 = 2$. Tại $x = 1$, $y'$ đổi từ − sang + nên cực tiểu $y_{CT} = 1 - 3 = -2$.

## 7. Giải đề thi thật

**Đề 12/12/2026 ca 1, mã 26723, câu 1** (trùng câu 1 mã 26724 ngày 29/11/2026). Xác định khoảng tăng, giảm và tìm cực trị của hàm số

$$
y = (2x-1)^2(1-3x)^3
$$

**Bước 1. Tập xác định.** $D = \mathbb{R}$.

**Bước 2. Tính đạo hàm.** Đặt $u = (2x-1)^2$ và $v = (1-3x)^3$. Theo mục 3:

$$
u' = 2(2x-1) \cdot 2 = 4(2x-1), \qquad v' = 3(1-3x)^2 \cdot (-3) = -9(1-3x)^2
$$

Theo quy tắc tích $y' = u'v + uv'$:

$$
y' = 4(2x-1)(1-3x)^3 - 9(2x-1)^2(1-3x)^2
$$

Hai hạng tử cùng chứa $(2x-1)$ và $(1-3x)^2$. Rút nhân tử chung $(2x-1)(1-3x)^2$ ra ngoài:

- Hạng tử thứ nhất còn lại $4(1-3x)$.
- Hạng tử thứ hai còn lại $-9(2x-1)$.

$$
y' = (2x-1)(1-3x)^2 \left[ 4(1-3x) - 9(2x-1) \right]
$$

Phá ngoặc vuông: $4(1-3x) = 4 - 12x$ và $-9(2x-1) = -18x + 9$, cộng lại: $4 - 12x - 18x + 9 = 13 - 30x$. Vậy

$$
y' = (2x-1)(1-3x)^2(13-30x)
$$

**Bước 3. Giải $y' = 0$.**

- $2x - 1 = 0 \Rightarrow 2x = 1 \Rightarrow x = \dfrac{1}{2}$.
- $1 - 3x = 0 \Rightarrow 3x = 1 \Rightarrow x = \dfrac{1}{3}$.
- $13 - 30x = 0 \Rightarrow 30x = 13 \Rightarrow x = \dfrac{13}{30}$.

Xếp thứ tự: $\dfrac{1}{3} \approx 0{,}333$, $\dfrac{13}{30} \approx 0{,}433$, $\dfrac{1}{2} = 0{,}5$, nên $\dfrac{1}{3} < \dfrac{13}{30} < \dfrac{1}{2}$.

**Bước 4. Bảng xét dấu.** Xét dấu từng thừa số rồi nhân lại:

| Khoảng | $2x - 1$ | $(1-3x)^2$ | $13 - 30x$ | $y'$ |
|---|---|---|---|---|
| $\left(-\infty; \frac{1}{3}\right)$ | − | + | + | − |
| $\left(\frac{1}{3}; \frac{13}{30}\right)$ | − | + | + | − |
| $\left(\frac{13}{30}; \frac{1}{2}\right)$ | − | + | − | + |
| $\left(\frac{1}{2}; +\infty\right)$ | + | + | − | − |

Cách biết dấu: $2x - 1$ âm khi $x < \frac{1}{2}$, dương khi $x > \frac{1}{2}$. $13 - 30x$ dương khi $x < \frac{13}{30}$, âm khi $x > \frac{13}{30}$. $(1-3x)^2$ là bình phương nên luôn dương, chỉ bằng 0 tại $x = \frac{1}{3}$.

Bảng biến thiên:

| $x$ | $-\infty$ | | $\frac{1}{3}$ | | $\frac{13}{30}$ | | $\frac{1}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $y'$ | | − | 0 | − | 0 | + | 0 | − | |
| $y$ | | ↘ | $0$ | ↘ | $-\frac{3}{6250}$ | ↗ | $0$ | ↘ | |

**Bước 5. Tính giá trị cực trị.** Tại $x = \dfrac{13}{30}$:

$$
2x - 1 = \dfrac{26}{30} - 1 = -\dfrac{4}{30} = -\dfrac{2}{15}, \qquad 1 - 3x = 1 - \dfrac{39}{30} = -\dfrac{9}{30} = -\dfrac{3}{10}
$$

$$
y_{CT} = \left(-\dfrac{2}{15}\right)^2 \cdot \left(-\dfrac{3}{10}\right)^3 = \dfrac{4}{225} \cdot \left(-\dfrac{27}{1000}\right) = -\dfrac{108}{225000} = -\dfrac{3}{6250} = -0{,}00048
$$

Tại $x = \dfrac{1}{2}$: $2x - 1 = 0$ nên $y_{CĐ} = 0$.

**Kết luận.**

- Hàm số giảm trên $\left(-\infty; \frac{13}{30}\right)$ và $\left(\frac{1}{2}; +\infty\right)$, tăng trên $\left(\frac{13}{30}; \frac{1}{2}\right)$.
- Cực tiểu tại $x = \frac{13}{30}$, $y_{CT} = -\frac{3}{6250}$. Cực đại tại $x = \frac{1}{2}$, $y_{CĐ} = 0$.
- $x = \frac{1}{3}$ không phải cực trị vì $y'$ không đổi dấu khi đi qua.

![Đồ thị câu 1 đề 12/12/2026](../hinh/tl-d1-do-thi-1212.png)

*Hình 2. Đồ thị đúng hàm của đề (trục tung phóng 1000 lần vì giá trị rất nhỏ). Tại $x = \frac{1}{3}$ đồ thị nằm ngang nhưng vẫn đi xuống, không đổi chiều.*

## 8. Cách trình bày lấy điểm

::: trinh_bay
$D = \mathbb{R}$.

$y' = 2(2x-1) \cdot 2 \cdot (1-3x)^3 + (2x-1)^2 \cdot 3(1-3x)^2 \cdot (-3) = (2x-1)(1-3x)^2(13-30x)$.

$y' = 0 \Leftrightarrow x = \frac{1}{3}$ hoặc $x = \frac{13}{30}$ hoặc $x = \frac{1}{2}$.

Vì $(1-3x)^2 \ge 0$ nên dấu $y'$ là dấu của $(2x-1)(13-30x)$: $y' < 0$ khi $x < \frac{13}{30}$ (qua $\frac{1}{3}$ không đổi dấu), $y' > 0$ khi $\frac{13}{30} < x < \frac{1}{2}$, $y' < 0$ khi $x > \frac{1}{2}$.

Kết luận: hàm giảm trên $\left(-\infty; \frac{13}{30}\right)$ và $\left(\frac{1}{2}; +\infty\right)$, tăng trên $\left(\frac{13}{30}; \frac{1}{2}\right)$. Cực tiểu tại $x = \frac{13}{30}$, $y_{CT} = -\frac{3}{6250}$. Cực đại tại $x = \frac{1}{2}$, $y_{CĐ} = 0$. $x = \frac{1}{3}$ không là cực trị.
:::

Bài làm phải có đủ 4 phần: đạo hàm đã rút gọn, nghiệm của $y' = 0$, dấu của $y'$ (bảng hoặc lời), câu kết luận có giá trị cực trị.

## 9. Lỗi hay gặp

- Quên nhân hệ số của $x$ trong ngoặc: $\left[(1-3x)^3\right]' = 3(1-3x)^2$ là **sai**, phải nhân thêm $(-3)$.
- Phá ngoặc sai dấu ở bước $-9(2x-1) = -18x + 9$ (dấu trừ nhân vào cả số 1).
- Kết luận mọi nghiệm của $y' = 0$ đều là cực trị. Nghiệm của thừa số mũ chẵn (ở đây $x = \frac{1}{3}$) không làm $y'$ đổi dấu.
- Viết "hàm giảm trên $\left(-\infty; \frac{1}{3}\right) \cup \left(\frac{1}{3}; \frac{13}{30}\right)$" là được nhưng không cần tách, vì hàm giảm liên tục qua $\frac{1}{3}$.
- Quên tính giá trị cực trị $y_{CT}$, $y_{CĐ}$.

## 10. Bài luyện (câu trong đề thật)

::: luyen Bài luyện Dạng 1
**Bài 1.1** (đề 29/11/2026, mã 26723, câu 1). Xác định khoảng tăng, giảm và tìm cực trị của $y = (-5x+2)^3(2x-5)^2$.

**Bài 1.2** (đề 29/11/2026, mã 26725, câu 1). Xác định khoảng tăng, giảm và tìm cực trị của $y = (1-2x)^2(1+3x)^3$.

Tự làm trước, rồi mới xem lời giải ngay dưới.
:::

**Lời giải bài 1.1.** $D = \mathbb{R}$. Đặt $u = (-5x+2)^3$, $v = (2x-5)^2$:

$$
u' = 3(-5x+2)^2 \cdot (-5) = -15(-5x+2)^2, \qquad v' = 2(2x-5) \cdot 2 = 4(2x-5)
$$

$$
y' = -15(-5x+2)^2(2x-5)^2 + 4(-5x+2)^3(2x-5)
$$

Rút nhân tử chung $(-5x+2)^2(2x-5)$: hạng tử đầu còn $-15(2x-5)$, hạng tử sau còn $4(-5x+2)$.

$$
y' = (-5x+2)^2(2x-5)\left[-15(2x-5) + 4(-5x+2)\right] = (-5x+2)^2(2x-5)(-30x + 75 - 20x + 8) = (-5x+2)^2(2x-5)(83 - 50x)
$$

$y' = 0$: $-5x + 2 = 0 \Rightarrow x = \frac{2}{5}$; $2x - 5 = 0 \Rightarrow x = \frac{5}{2}$; $83 - 50x = 0 \Rightarrow x = \frac{83}{50}$. Thứ tự: $\frac{2}{5} = 0{,}4 < \frac{83}{50} = 1{,}66 < \frac{5}{2} = 2{,}5$.

| Khoảng | $(-5x+2)^2$ | $2x - 5$ | $83 - 50x$ | $y'$ |
|---|---|---|---|---|
| $\left(-\infty; \frac{2}{5}\right)$ | + | − | + | − |
| $\left(\frac{2}{5}; \frac{83}{50}\right)$ | + | − | + | − |
| $\left(\frac{83}{50}; \frac{5}{2}\right)$ | + | − | − | + |
| $\left(\frac{5}{2}; +\infty\right)$ | + | + | − | − |

Tại $x = \frac{83}{50}$: $-5x + 2 = -\frac{415}{50} + \frac{100}{50} = -\frac{315}{50} = -\frac{63}{10}$ và $2x - 5 = \frac{166}{50} - \frac{250}{50} = -\frac{84}{50} = -\frac{42}{25}$.

$$
y_{CT} = \left(-\dfrac{63}{10}\right)^3 \cdot \left(-\dfrac{42}{25}\right)^2 = -\dfrac{250047}{1000} \cdot \dfrac{1764}{625} \approx -705{,}73
$$

Kết luận: hàm giảm trên $\left(-\infty; \frac{83}{50}\right)$ và $\left(\frac{5}{2}; +\infty\right)$, tăng trên $\left(\frac{83}{50}; \frac{5}{2}\right)$. Cực tiểu tại $x = \frac{83}{50}$, $y_{CT} \approx -705{,}73$. Cực đại tại $x = \frac{5}{2}$, $y_{CĐ} = 0$. $x = \frac{2}{5}$ không là cực trị.

**Lời giải bài 1.2.** $D = \mathbb{R}$. Đặt $u = (1-2x)^2$, $v = (1+3x)^3$: $u' = 2(1-2x) \cdot (-2) = -4(1-2x)$, $v' = 3(1+3x)^2 \cdot 3 = 9(1+3x)^2$.

$$
y' = -4(1-2x)(1+3x)^3 + 9(1-2x)^2(1+3x)^2 = (1-2x)(1+3x)^2\left[-4(1+3x) + 9(1-2x)\right]
$$

Trong ngoặc: $-4 - 12x + 9 - 18x = 5 - 30x$. Vậy $y' = (1-2x)(1+3x)^2(5-30x)$.

$y' = 0$: $x = \frac{1}{2}$, $x = -\frac{1}{3}$, $x = \frac{5}{30} = \frac{1}{6}$. Thứ tự: $-\frac{1}{3} < \frac{1}{6} < \frac{1}{2}$.

| Khoảng | $1 - 2x$ | $(1+3x)^2$ | $5 - 30x$ | $y'$ |
|---|---|---|---|---|
| $\left(-\infty; -\frac{1}{3}\right)$ | + | + | + | + |
| $\left(-\frac{1}{3}; \frac{1}{6}\right)$ | + | + | + | + |
| $\left(\frac{1}{6}; \frac{1}{2}\right)$ | + | + | − | − |
| $\left(\frac{1}{2}; +\infty\right)$ | − | + | − | + |

Tại $x = \frac{1}{6}$: $1 - 2x = \frac{2}{3}$, $1 + 3x = \frac{3}{2}$, nên $y_{CĐ} = \left(\frac{2}{3}\right)^2 \left(\frac{3}{2}\right)^3 = \frac{4}{9} \cdot \frac{27}{8} = \frac{108}{72} = \frac{3}{2}$.

Kết luận: hàm tăng trên $\left(-\infty; \frac{1}{6}\right)$ và $\left(\frac{1}{2}; +\infty\right)$, giảm trên $\left(\frac{1}{6}; \frac{1}{2}\right)$. Cực đại tại $x = \frac{1}{6}$, $y_{CĐ} = \frac{3}{2}$. Cực tiểu tại $x = \frac{1}{2}$, $y_{CT} = 0$. $x = -\frac{1}{3}$ không là cực trị.

::: meo Mẹo kiểm tra nhanh
Nhìn số mũ: thừa số mũ chẵn cho nghiệm "không đổi dấu", hai thừa số còn lại cho một cực đại và một cực tiểu. Nếu bài của anh ra hai cực đại hoặc không có cực trị nào thì gần như chắc chắn đã sai dấu.
:::

# Dạng 2. Tích phân từng phần

## 1. Nhận diện đề

Đề cho $I = \int_0^1 (\text{bậc nhất}) \cdot e^{kx}\,dx$, ví dụ $\int_0^1 (1-x)e^{-2x}\,dx$. Đây là tích của hai loại hàm khác nhau (đa thức và hàm mũ), không lấy nguyên hàm trực tiếp được, phải dùng **từng phần**.

## 2. Kiến thức nền

**Nguyên hàm** là phép ngược của đạo hàm: $F(x)$ là nguyên hàm của $f(x)$ nếu $F'(x) = f(x)$. Ví dụ $x^2$ là nguyên hàm của $2x$ vì $(x^2)' = 2x$.

**Tích phân xác định** $\int_a^b f(x)\,dx$ là diện tích có dấu giữa đồ thị $f$ và trục hoành, từ $x = a$ đến $x = b$. Tính bằng công thức Newton – Leibniz:

$$
\int_a^b f(x)\,dx = F(b) - F(a) = \Big[ F(x) \Big]_a^b
$$

Luôn lấy **cận trên trừ cận dưới**.

## 3. Công thức cần nhớ

Ba nguyên hàm dùng trong dạng này ($C$ là hằng số tùy ý):

$$
\int e^{kx}\,dx = \dfrac{1}{k} e^{kx} + C, \qquad \int dx = x + C, \qquad \int x^{n}\,dx = \dfrac{x^{n+1}}{n+1} + C
$$

Ví dụ: $\int e^{-2x}\,dx = -\dfrac{1}{2}e^{-2x} + C$. Kiểm tra: $\left(-\dfrac{1}{2}e^{-2x}\right)' = -\dfrac{1}{2} \cdot (-2) e^{-2x} = e^{-2x}$, đúng.

Công thức tích phân từng phần:

$$
\int_a^b u\,dv = \Big[ u v \Big]_a^b - \int_a^b v\,du
$$

## 4. Nghĩa của ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| $u$ | Phần sẽ lấy đạo hàm. Chọn phần đa thức, như $1 - x$ |
| $du$ | $du = u' \, dx$. Với $u = 1 - x$ thì $du = -dx$ |
| $dv$ | Phần còn lại, sẽ lấy nguyên hàm. Chọn $dv = e^{kx}\,dx$ |
| $v$ | Một nguyên hàm của $dv$, không cần $+C$ |
| $\big[ uv \big]_0^1$ | Giá trị $uv$ tại $x = 1$ trừ giá trị tại $x = 0$ |

Vì sao chọn $u$ là đa thức: đạo hàm của $1 - x$ là hằng số $-1$, nên tích phân còn lại chỉ còn $\int e^{kx}\,dx$, tính được ngay.

## 5. Quy trình 5 bước

1. Đặt $u$ = phần đa thức, $dv = e^{kx}\,dx$.
2. Tính $du = u'\,dx$ và $v = \frac{1}{k} e^{kx}$. Viết rõ 4 dòng này ra giấy.
3. Thay vào công thức: $I = \big[ uv \big]_0^1 - \int_0^1 v\,du$.
4. Tính phần ngoặc vuông (thay cận) và tính tích phân còn lại.
5. Cộng lại, rút gọn, ghi giá trị gần đúng.

## 6. Ví dụ thật dễ (ví dụ biên soạn)

Tính $I = \int_0^1 x e^{x}\,dx$.

Bước 1–2. $u = x \Rightarrow du = dx$. $dv = e^{x}\,dx \Rightarrow v = e^{x}$.

Bước 3. $I = \big[ x e^{x} \big]_0^1 - \int_0^1 e^{x}\,dx$.

Bước 4. $\big[ x e^{x} \big]_0^1 = 1 \cdot e^1 - 0 \cdot e^0 = e$. $\int_0^1 e^{x}\,dx = \big[ e^{x} \big]_0^1 = e - 1$.

Bước 5. $I = e - (e - 1) = 1$.

## 7. Giải đề thi thật

**Đề 12/12/2026 ca 1, mã 26723, câu 2.** Tìm tích phân

$$
I = \int_0^1 (1-x)e^{-2x}\,dx
$$

**Bước 1–2. Đặt $u$, $dv$.**

$$
u = 1 - x \ \Rightarrow\ du = -dx, \qquad dv = e^{-2x}\,dx \ \Rightarrow\ v = -\dfrac{1}{2} e^{-2x}
$$

**Bước 3. Thay vào công thức.**

$$
I = \Big[ -\dfrac{1}{2}(1-x)e^{-2x} \Big]_0^1 - \int_0^1 \left(-\dfrac{1}{2}e^{-2x}\right)(-dx)
$$

Trong tích phân sau có hai dấu trừ nhân nhau thành dấu cộng, nên $\left(-\frac{1}{2}e^{-2x}\right)(-dx) = \frac{1}{2}e^{-2x}\,dx$:

$$
I = \Big[ -\dfrac{1}{2}(1-x)e^{-2x} \Big]_0^1 - \dfrac{1}{2}\int_0^1 e^{-2x}\,dx
$$

**Bước 4a. Phần ngoặc vuông.** Tại $x = 1$: $1 - x = 0$ nên giá trị bằng $0$. Tại $x = 0$: $-\frac{1}{2} \cdot 1 \cdot e^{0} = -\frac{1}{2}$. Lấy trên trừ dưới:

$$
0 - \left(-\dfrac{1}{2}\right) = \dfrac{1}{2}
$$

**Bước 4b. Tích phân còn lại.**

$$
\int_0^1 e^{-2x}\,dx = \Big[ -\dfrac{1}{2}e^{-2x} \Big]_0^1 = -\dfrac{1}{2}e^{-2} - \left(-\dfrac{1}{2}\right) = \dfrac{1}{2}\left(1 - e^{-2}\right)
$$

**Bước 5. Ghép lại.**

$$
I = \dfrac{1}{2} - \dfrac{1}{2} \cdot \dfrac{1}{2}\left(1 - e^{-2}\right) = \dfrac{1}{2} - \dfrac{1}{4} + \dfrac{1}{4}e^{-2} = \dfrac{1}{4} + \dfrac{1}{4}e^{-2} = \dfrac{1 + e^{-2}}{4} \approx 0{,}2838
$$

(Bấm máy: $e^{-2} \approx 0{,}1353$, nên $I \approx \frac{1{,}1353}{4} \approx 0{,}2838$.)

![Diện tích của tích phân câu 2](../hinh/tl-d2-dien-tich-1212.png)

*Hình 3. Trên đoạn $[0; 1]$ hàm $(1-x)e^{-2x}$ không âm, nên tích phân là diện tích phần tô, phải ra số dương. Kết quả $0{,}2838$ hợp lý.*

::: meo Kiểm tra kết quả bằng đạo hàm
Gộp lại, một nguyên hàm của $(1-x)e^{-2x}$ là $F(x) = -\frac{1}{2}(1-x)e^{-2x} + \frac{1}{4}e^{-2x}$. Lấy đạo hàm: $\frac{1}{2}e^{-2x} + (1-x)e^{-2x} - \frac{1}{2}e^{-2x} = (1-x)e^{-2x}$, đúng hàm ban đầu. Khi có thời gian, kiểm tra kiểu này để chắc không sai dấu.
:::

## 8. Cách trình bày lấy điểm

::: trinh_bay
Đặt $u = 1 - x \Rightarrow du = -dx$; $dv = e^{-2x}dx \Rightarrow v = -\frac{1}{2}e^{-2x}$.

$I = \Big[ -\frac{1}{2}(1-x)e^{-2x} \Big]_0^1 - \frac{1}{2}\int_0^1 e^{-2x}dx = \frac{1}{2} - \frac{1}{2}\Big[ -\frac{1}{2}e^{-2x} \Big]_0^1 = \frac{1}{2} - \frac{1}{4}\left(1 - e^{-2}\right)$

$= \frac{1}{4} + \frac{1}{4}e^{-2}$. Vậy $I = \frac{1 + e^{-2}}{4} \approx 0{,}2838$.
:::

## 9. Lỗi hay gặp

- Quên hệ số $\frac{1}{k}$: $\int e^{-2x}dx = e^{-2x}$ là **sai**, phải là $-\frac{1}{2}e^{-2x}$.
- Quên dấu của $du$: với $u = 1 - x$ thì $du = -dx$, không phải $dx$. Lỗi này làm kết quả sai dấu ở phần tích phân còn lại.
- Thay cận ngược (dưới trừ trên).
- Chọn ngược $u = e^{-2x}$, $dv = (1-x)dx$: tích phân còn lại khó hơn đề ban đầu.
- Dừng ở dạng chưa rút gọn, không ghi giá trị gần đúng.

## 10. Bài luyện (câu trong đề thật)

::: luyen Bài luyện Dạng 2
**Bài 2.1** (đề 29/11/2026, mã 26723, câu 2). Tính $I = \int_0^1 (x+2)e^{-3x}\,dx$.

**Bài 2.2** (đề 29/11/2026, mã 26724, câu 2). Tính $I = \int_0^1 (1-3x)e^{2x}\,dx$.

**Bài 2.3** (đề 29/11/2026, mã 26725, câu 2). Tính $I = \int_0^1 (x-3)e^{2x}\,dx$.
:::

**Lời giải bài 2.1.** $u = x + 2 \Rightarrow du = dx$; $dv = e^{-3x}dx \Rightarrow v = -\frac{1}{3}e^{-3x}$.

$$
I = \Big[ -\dfrac{1}{3}(x+2)e^{-3x} \Big]_0^1 + \dfrac{1}{3}\int_0^1 e^{-3x}\,dx
$$

Ngoặc vuông: tại $x = 1$ là $-\frac{1}{3} \cdot 3 \cdot e^{-3} = -e^{-3}$; tại $x = 0$ là $-\frac{1}{3} \cdot 2 = -\frac{2}{3}$. Hiệu: $-e^{-3} + \frac{2}{3}$.

Tích phân còn lại: $\int_0^1 e^{-3x}dx = \Big[ -\frac{1}{3}e^{-3x} \Big]_0^1 = \frac{1}{3}\left(1 - e^{-3}\right)$, nhân $\frac{1}{3}$ được $\frac{1}{9}\left(1 - e^{-3}\right)$.

$$
I = -e^{-3} + \dfrac{2}{3} + \dfrac{1}{9} - \dfrac{1}{9}e^{-3} = \dfrac{7}{9} - \dfrac{10}{9}e^{-3} = \dfrac{7 - 10e^{-3}}{9} \approx 0{,}7225
$$

**Lời giải bài 2.2.** $u = 1 - 3x \Rightarrow du = -3dx$; $dv = e^{2x}dx \Rightarrow v = \frac{1}{2}e^{2x}$.

$$
I = \Big[ \dfrac{1}{2}(1-3x)e^{2x} \Big]_0^1 - \int_0^1 \dfrac{1}{2}e^{2x}(-3\,dx) = \Big[ \dfrac{1}{2}(1-3x)e^{2x} \Big]_0^1 + \dfrac{3}{2}\int_0^1 e^{2x}\,dx
$$

Ngoặc vuông: tại $x = 1$ là $\frac{1}{2}(-2)e^{2} = -e^{2}$; tại $x = 0$ là $\frac{1}{2}$. Hiệu: $-e^{2} - \frac{1}{2}$.

Tích phân còn lại: $\int_0^1 e^{2x}dx = \frac{1}{2}\left(e^{2} - 1\right)$, nhân $\frac{3}{2}$ được $\frac{3}{4}\left(e^{2} - 1\right)$.

$$
I = -e^{2} - \dfrac{1}{2} + \dfrac{3}{4}e^{2} - \dfrac{3}{4} = -\dfrac{1}{4}e^{2} - \dfrac{5}{4} = -\dfrac{e^{2} + 5}{4} \approx -3{,}10
$$

Kết quả âm là hợp lý: trên phần lớn đoạn $[0; 1]$ thừa số $1 - 3x$ âm (khi $x > \frac{1}{3}$) và $e^{2x}$ lớn dần.

**Lời giải bài 2.3.** $u = x - 3 \Rightarrow du = dx$; $dv = e^{2x}dx \Rightarrow v = \frac{1}{2}e^{2x}$.

$$
I = \Big[ \dfrac{1}{2}(x-3)e^{2x} \Big]_0^1 - \dfrac{1}{2}\int_0^1 e^{2x}\,dx
$$

Ngoặc vuông: tại $x = 1$ là $\frac{1}{2}(-2)e^{2} = -e^{2}$; tại $x = 0$ là $\frac{1}{2}(-3) = -\frac{3}{2}$. Hiệu: $-e^{2} + \frac{3}{2}$.

Tích phân còn lại: $\frac{1}{2} \cdot \frac{1}{2}\left(e^{2} - 1\right) = \frac{1}{4}\left(e^{2} - 1\right)$.

$$
I = -e^{2} + \dfrac{3}{2} - \dfrac{1}{4}e^{2} + \dfrac{1}{4} = -\dfrac{5}{4}e^{2} + \dfrac{7}{4} = \dfrac{7 - 5e^{2}}{4} \approx -7{,}49
$$

# Dạng 3A. Cực trị hàm hai biến không có điều kiện

## 1. Nhận diện đề

Đề cho $w = f(x, y)$ (thường là đa thức bậc hai theo $x$ và $y$) và chỉ hỏi "tìm cực trị", **không** cho thêm phương trình ràng buộc nào như ngân sách. Có ràng buộc thì chuyển sang Dạng 3B.

## 2. Kiến thức nền: đạo hàm riêng

Hàm hai biến $w = f(x, y)$ có hai đạo hàm riêng:

- $w'_x$: đạo hàm theo $x$, **coi $y$ là hằng số**.
- $w'_y$: đạo hàm theo $y$, **coi $x$ là hằng số**.

Ví dụ với $w = 5x^2 + 2xy + 3y^2$:

- Theo $x$: $5x^2 \to 10x$; $2xy \to 2y$ (vì $2y$ là hằng số nhân với $x$); $3y^2 \to 0$ (không chứa $x$). Vậy $w'_x = 10x + 2y$.
- Theo $y$: $5x^2 \to 0$; $2xy \to 2x$; $3y^2 \to 6y$. Vậy $w'_y = 2x + 6y$.

Tại điểm cực trị, mặt cong nằm ngang theo mọi hướng, nên cả hai đạo hàm riêng bằng 0. Điểm như vậy gọi là **điểm dừng**.

## 3. Công thức cần nhớ

Điều kiện cần (tìm điểm dừng):

$$
\begin{cases} w'_x = 0 \\ w'_y = 0 \end{cases}
$$

Điều kiện đủ: tính các đạo hàm riêng cấp hai tại điểm dừng và

$$
D = w''_{xx} \cdot w''_{yy} - \left(w''_{xy}\right)^2
$$

| Điều kiện | Kết luận |
|---|---|
| $D > 0$ và $w''_{xx} > 0$ | Cực tiểu |
| $D > 0$ và $w''_{xx} < 0$ | Cực đại |
| $D < 0$ | Không có cực trị (điểm yên ngựa) |
| $D = 0$ | Chưa kết luận được |

## 4. Nghĩa của ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| $w''_{xx}$ | Lấy $w'_x$ đạo hàm tiếp theo $x$. Bài giảng và đáp án còn ký hiệu là $a_{11}$ |
| $w''_{yy}$ | Lấy $w'_y$ đạo hàm tiếp theo $y$, ký hiệu $a_{22}$ |
| $w''_{xy}$ | Lấy $w'_x$ đạo hàm theo $y$ (bằng lấy $w'_y$ đạo hàm theo $x$), ký hiệu $a_{12}$ |
| $D$ | Định thức để phân loại điểm dừng |
| $M(x_0; y_0)$ | Điểm dừng tìm được |

## 5. Quy trình 5 bước

1. Tính $w'_x$ và $w'_y$.
2. Giải hệ $w'_x = 0$, $w'_y = 0$ bằng phép thế, được điểm dừng $M$.
3. Tính $w''_{xx}$, $w''_{yy}$, $w''_{xy}$ (với đa thức bậc hai đây là các hằng số).
4. Tính $D$, xem dấu $D$ rồi dấu $w''_{xx}$ để kết luận.
5. Tính giá trị cực trị $w(M)$.

## 6. Ví dụ thật dễ (ví dụ biên soạn)

Tìm cực trị của $w = x^2 + y^2 - 2x + 4y$.

Bước 1. $w'_x = 2x - 2$, $w'_y = 2y + 4$.

Bước 2. $2x - 2 = 0 \Rightarrow x = 1$. $2y + 4 = 0 \Rightarrow 2y = -4 \Rightarrow y = -2$. Điểm dừng $M(1; -2)$.

Bước 3. $w''_{xx} = 2$, $w''_{yy} = 2$, $w''_{xy} = 0$.

Bước 4. $D = 2 \cdot 2 - 0^2 = 4 > 0$ và $w''_{xx} = 2 > 0$ nên $M$ là điểm cực tiểu.

Bước 5. $w_{CT} = 1 + 4 - 2 - 8 = -5$.

## 7. Giải đề thi thật

**Đề 29/11/2026, mã 26723, câu 3.** Tìm cực trị của hàm số

$$
w = 5x^2 + 2xy + 3y^2 - x + 3y + 1
$$

**Bước 1. Đạo hàm riêng cấp một.**

$$
w'_x = 10x + 2y - 1, \qquad w'_y = 2x + 6y + 3
$$

**Bước 2. Giải hệ.**

$$
\begin{cases} 10x + 2y - 1 = 0 & (1) \\ 2x + 6y + 3 = 0 & (2) \end{cases}
$$

Từ (1): $2y = 1 - 10x$, nên $y = \dfrac{1 - 10x}{2}$.

Thay vào (2): $2x + 6 \cdot \dfrac{1 - 10x}{2} + 3 = 0$. Vì $6 \cdot \frac{1}{2} = 3$ nên:

$$
2x + 3(1 - 10x) + 3 = 0 \ \Rightarrow\ 2x + 3 - 30x + 3 = 0 \ \Rightarrow\ -28x + 6 = 0 \ \Rightarrow\ 28x = 6 \ \Rightarrow\ x = \dfrac{6}{28} = \dfrac{3}{14}
$$

Thay $x = \frac{3}{14}$ vào $y = \frac{1 - 10x}{2}$: $10x = \frac{30}{14}$, $1 - \frac{30}{14} = \frac{14}{14} - \frac{30}{14} = -\frac{16}{14}$, chia 2 được $y = -\frac{8}{14} = -\frac{4}{7}$.

Điểm dừng $M\left(\dfrac{3}{14}; -\dfrac{4}{7}\right)$.

Thử lại vào (2): $2 \cdot \frac{3}{14} + 6 \cdot \left(-\frac{4}{7}\right) + 3 = \frac{3}{7} - \frac{24}{7} + \frac{21}{7} = 0$. Đúng.

**Bước 3. Đạo hàm riêng cấp hai.**

$$
a_{11} = w''_{xx} = 10, \qquad a_{12} = w''_{xy} = 2, \qquad a_{22} = w''_{yy} = 6
$$

**Bước 4. Phân loại.**

$$
D = a_{11} a_{22} - a_{12}^2 = 10 \cdot 6 - 2^2 = 60 - 4 = 56 > 0, \qquad a_{11} = 10 > 0
$$

Nên $M$ là điểm **cực tiểu**.

**Bước 5. Giá trị cực tiểu.** Quy đồng mẫu 196 ($= 14^2$) cho từng hạng tử:

| Hạng tử | Giá trị tại $M$ | Mẫu 196 |
|---|---|---|
| $5x^2$ | $5 \cdot \frac{9}{196}$ | $\frac{45}{196}$ |
| $2xy$ | $2 \cdot \frac{3}{14} \cdot \left(-\frac{4}{7}\right) = -\frac{24}{98}$ | $-\frac{48}{196}$ |
| $3y^2$ | $3 \cdot \frac{16}{49} = \frac{48}{49}$ | $\frac{192}{196}$ |
| $-x$ | $-\frac{3}{14}$ | $-\frac{42}{196}$ |
| $3y$ | $-\frac{12}{7}$ | $-\frac{336}{196}$ |
| $1$ | $1$ | $\frac{196}{196}$ |

Cộng tử số: $45 - 48 + 192 - 42 - 336 + 196 = 7$. Vậy $w_{CT} = \dfrac{7}{196} = \dfrac{1}{28}$.

**Kết luận.** Hàm số đạt cực tiểu tại $M\left(\frac{3}{14}; -\frac{4}{7}\right)$, $w_{CT} = \frac{1}{28}$.

![Đường mức của w](../hinh/tl-d3a-duong-muc.png)

*Hình 4. Mỗi vòng là tập các điểm có cùng giá trị $w$. Các vòng thu nhỏ dần về $M$, nơi $w$ nhỏ nhất bằng $\frac{1}{28}$.*

## 8. Cách trình bày lấy điểm

::: trinh_bay
Điều kiện cần: $w'_x = 10x + 2y - 1 = 0$, $w'_y = 2x + 6y + 3 = 0$.

Từ phương trình đầu $y = \frac{1 - 10x}{2}$, thế vào phương trình sau: $2x + 3(1 - 10x) + 3 = 0 \Leftrightarrow x = \frac{3}{14}$, suy ra $y = -\frac{4}{7}$. Điểm dừng $M\left(\frac{3}{14}; -\frac{4}{7}\right)$.

Điều kiện đủ: $a_{11} = 10$, $a_{12} = 2$, $a_{22} = 6$; $D = 10 \cdot 6 - 2^2 = 56 > 0$, $a_{11} > 0$.

Vậy hàm đạt cực tiểu tại $M\left(\frac{3}{14}; -\frac{4}{7}\right)$, $w_{CT} = \frac{1}{28}$.
:::

## 9. Lỗi hay gặp

- Đạo hàm $2xy$ theo $x$ ra $2x$ (sai), đúng là $2y$.
- Quên bình phương $a_{12}$, hoặc $a_{12}$ âm mà viết $D = a_{11}a_{22} + a_{12}$.
- Thấy $D < 0$ mà vẫn xét dấu $a_{11}$ để kết luận cực trị. $D < 0$ thì không có cực trị.
- Sai khi quy đồng lúc tính $w(M)$. Có máy tính thì bấm thẳng $w$ tại $M$ để đối chiếu.

## 10. Bài luyện (câu trong đề thật)

::: luyen Bài luyện Dạng 3A
**Bài 3A.1** (đề 29/11/2026, mã 26724 và 26725, câu 3). Tìm cực trị của $w = x^2 - 2xy + 5y^2 + x + 2y + 5$.
:::

**Lời giải.** $w'_x = 2x - 2y + 1 = 0$ (1), $w'_y = -2x + 10y + 2 = 0$ (2).

Cộng (1) với (2), hai số hạng $2x$ và $-2x$ triệt tiêu: $8y + 3 = 0 \Rightarrow y = -\frac{3}{8}$.

Từ (1): $2x = 2y - 1 = -\frac{6}{8} - 1 = -\frac{14}{8}$, nên $x = -\frac{7}{8}$. Điểm dừng $M\left(-\frac{7}{8}; -\frac{3}{8}\right)$.

$a_{11} = 2$, $a_{12} = -2$, $a_{22} = 10$. $D = 2 \cdot 10 - (-2)^2 = 20 - 4 = 16 > 0$, $a_{11} = 2 > 0$: cực tiểu.

Giá trị (mẫu 64): $x^2 = \frac{49}{64}$; $-2xy = -2 \cdot \frac{21}{64} = -\frac{42}{64}$; $5y^2 = \frac{45}{64}$; $x = -\frac{56}{64}$; $2y = -\frac{48}{64}$; $5 = \frac{320}{64}$. Tổng tử: $49 - 42 + 45 - 56 - 48 + 320 = 268$. $w_{CT} = \frac{268}{64} = \frac{67}{16}$.

Kết luận: cực tiểu tại $M\left(-\frac{7}{8}; -\frac{3}{8}\right)$, $w_{CT} = \frac{67}{16}$.

# Dạng 3B. Cực trị có điều kiện: phương pháp Lagrange

## 1. Nhận diện đề

Đề có **hai thứ**: một hàm cần làm lớn nhất hoặc nhỏ nhất (lợi ích, sản lượng, lợi nhuận) và **một phương trình ràng buộc** (ngân sách, tổng nguồn lực). Câu chữ thường là "có $M$ USD để mua hai loại hàng, giá $p_1$, $p_2$… nên mua bao nhiêu để lợi ích lớn nhất".

Đề thật 12/12/2026 (câu 3) và đề mẫu 1, đề mẫu 3 đều là dạng này.

## 2. Kiến thức nền

**Vì sao không dùng cách của Dạng 3A:** hàm lợi ích $U = 80x^{0{,}25}y^{0{,}75}$ tăng mãi khi mua thêm hàng, nên không có cực đại tự do. Điểm tốt nhất phải tìm **trên đường ngân sách** $2x + 5y = 320$ (tiêu hết tiền).

**Ý tưởng Lagrange:** gộp hàm mục tiêu và ràng buộc thành một hàm mới $L$ có thêm biến phụ $\lambda$ (đọc là "lam-đa"), rồi cho các đạo hàm riêng của $L$ bằng 0 như Dạng 3A.

**Đạo hàm lũy thừa số mũ thập phân** vẫn theo quy tắc $(x^{n})' = n x^{n-1}$:

$$
\left(x^{0{,}25}\right)' = 0{,}25\,x^{0{,}25 - 1} = 0{,}25\,x^{-0{,}75}, \qquad \left(y^{0{,}75}\right)' = 0{,}75\,y^{-0{,}25}
$$

## 3. Công thức cần nhớ

Bài toán: tìm cực trị của $f(x, y)$ với điều kiện $g(x, y) = b$.

$$
L(x, y, \lambda) = f(x, y) + \lambda\left[b - g(x, y)\right]
$$

Điều kiện cần:

$$
\begin{cases} L'_x = f'_x - \lambda g'_x = 0 \\ L'_y = f'_y - \lambda g'_y = 0 \\ L'_\lambda = b - g(x, y) = 0 \end{cases}
$$

Chia hai phương trình đầu cho nhau để khử $\lambda$:

$$
\dfrac{f'_x}{f'_y} = \dfrac{g'_x}{g'_y}
$$

Với bài lợi ích – ngân sách $p_1 x + p_2 y = M$: $\dfrac{U'_x}{U'_y} = \dfrac{p_1}{p_2}$ (tỉ số lợi ích cận biên bằng tỉ số giá).

Điều kiện đủ (đáp án tham khảo của đề thật dùng): định thức bao

$$
|\bar{H}| = \begin{vmatrix} 0 & g_1 & g_2 \\ g_1 & L_{11} & L_{12} \\ g_2 & L_{12} & L_{22} \end{vmatrix} = -g_1^2 L_{22} + 2 g_1 g_2 L_{12} - g_2^2 L_{11}
$$

$|\bar{H}| > 0$: cực đại có điều kiện. $|\bar{H}| < 0$: cực tiểu có điều kiện.

## 4. Nghĩa của ký hiệu

| Ký hiệu | Nghĩa trong bài lợi ích |
|---|---|
| $x$, $y$ | Số đơn vị hàng hóa thứ nhất, thứ hai ($x, y > 0$) |
| $U(x, y)$ | Hàm lợi ích cần làm lớn nhất |
| $p_1$, $p_2$, $M$ | Giá hai hàng và ngân sách: $p_1 x + p_2 y = M$ |
| $\lambda$ | Nhân tử Lagrange: lợi ích tăng thêm khoảng bao nhiêu khi ngân sách tăng 1 USD |
| $g_1$, $g_2$ | Đạo hàm của ràng buộc theo $x$, $y$ (ở đây chính là $p_1$, $p_2$) |
| $L_{11}$, $L_{12}$, $L_{22}$ | Đạo hàm riêng cấp hai của $L$ theo $xx$, $xy$, $yy$ |

## 5. Quy trình 6 bước

1. Gọi tên biến, viết ràng buộc $g(x, y) = b$.
2. Lập hàm Lagrange $L$.
3. Tính $L'_x$, $L'_y$, $L'_\lambda$, cho bằng 0.
4. Chia phương trình (1) cho (2) để khử $\lambda$, được quan hệ giữa $y$ và $x$.
5. Thế quan hệ đó vào ràng buộc, tìm $x$, $y$, rồi $\lambda$.
6. Kiểm tra điều kiện đủ, tính giá trị tối ưu, viết câu kết luận trả lời đúng câu hỏi.

## 6. Ví dụ thật dễ (ví dụ biên soạn)

Tìm $x$, $y$ để $f = xy$ lớn nhất với điều kiện $x + y = 10$.

Bước 2. $L = xy + \lambda(10 - x - y)$.

Bước 3. $L'_x = y - \lambda = 0$; $L'_y = x - \lambda = 0$; $L'_\lambda = 10 - x - y = 0$.

Bước 4. Từ hai phương trình đầu: $y = \lambda$ và $x = \lambda$, nên $x = y$.

Bước 5. Thế vào ràng buộc: $x + x = 10 \Rightarrow 2x = 10 \Rightarrow x = 5$, $y = 5$, $\lambda = 5$.

Bước 6. $f_{max} = 5 \cdot 5 = 25$. (Thử một điểm khác trên ràng buộc: $x = 4$, $y = 6$ cho $f = 24 < 25$.)

## 7. Giải đề thi thật

**Đề 12/12/2026 ca 1, mã 26723, câu 3.** Một người tiêu dùng chi 320 USD cho hai loại hàng hóa, giá 2 USD và 5 USD mỗi đơn vị. Lợi ích $U(x, y) = 80x^{0{,}25}y^{0{,}75}$. Người đó nên mua bao nhiêu đơn vị mỗi loại để lợi ích tối đa? Lợi ích tối đa là bao nhiêu?

**Bước 1. Đặt biến và ràng buộc.** Gọi $x, y > 0$ là số đơn vị hàng thứ nhất, thứ hai. Tiền chi: $2x + 5y = 320$.

**Bước 2. Hàm Lagrange.**

$$
L = 80x^{0{,}25}y^{0{,}75} + \lambda\left(320 - 2x - 5y\right)
$$

**Bước 3. Đạo hàm riêng cấp một.** Khi lấy đạo hàm theo $x$, coi $y$ và $\lambda$ là hằng số: $80 \cdot 0{,}25 = 20$ và $\lambda(320 - 2x - 5y)$ cho $-2\lambda$. Tương tự theo $y$: $80 \cdot 0{,}75 = 60$.

$$
\begin{cases} L'_x = 20x^{-0{,}75}y^{0{,}75} - 2\lambda = 0 & (1) \\ L'_y = 60x^{0{,}25}y^{-0{,}25} - 5\lambda = 0 & (2) \\ L'_\lambda = 320 - 2x - 5y = 0 & (3) \end{cases}
$$

**Bước 4. Khử $\lambda$.** Chuyển vế: (1) cho $20x^{-0{,}75}y^{0{,}75} = 2\lambda$, (2) cho $60x^{0{,}25}y^{-0{,}25} = 5\lambda$. Chia vế theo vế:

$$
\dfrac{20x^{-0{,}75}y^{0{,}75}}{60x^{0{,}25}y^{-0{,}25}} = \dfrac{2\lambda}{5\lambda} = \dfrac{2}{5}
$$

Rút gọn vế trái theo quy tắc chia lũy thừa (trừ số mũ):

- Hệ số: $\frac{20}{60} = \frac{1}{3}$.
- Phần $x$: $x^{-0{,}75 - 0{,}25} = x^{-1}$.
- Phần $y$: $y^{0{,}75 - (-0{,}25)} = y^{1}$.

$$
\dfrac{1}{3} \cdot \dfrac{y}{x} = \dfrac{2}{5} \ \Rightarrow\ \dfrac{y}{3x} = \dfrac{2}{5} \ \Rightarrow\ 5y = 6x \ \Rightarrow\ y = \dfrac{6}{5}x
$$

**Bước 5. Thế vào ràng buộc (3).**

$$
2x + 5 \cdot \dfrac{6}{5}x = 320 \ \Rightarrow\ 2x + 6x = 320 \ \Rightarrow\ 8x = 320 \ \Rightarrow\ x = 40
$$

$$
y = \dfrac{6}{5} \cdot 40 = 48
$$

Kiểm tra ngân sách: $2 \cdot 40 + 5 \cdot 48 = 80 + 240 = 320$. Đúng.

Tìm $\lambda$ từ (1): $\lambda = 10x^{-0{,}75}y^{0{,}75} = 10\left(\dfrac{y}{x}\right)^{0{,}75} = 10 \cdot 1{,}2^{0{,}75} \approx 11{,}4653$.

**Bước 6a. Điều kiện đủ.** Đạo hàm riêng cấp hai:

$$
L_{11} = -15x^{-1{,}75}y^{0{,}75}, \qquad L_{12} = 15x^{-0{,}75}y^{-0{,}25}, \qquad L_{22} = -15x^{0{,}25}y^{-1{,}25}
$$

Tại $M(40; 48)$: $L_{11} \approx -0{,}4299$, $L_{12} \approx 0{,}3583$, $L_{22} \approx -0{,}2986$; $g_1 = 2$, $g_2 = 5$.

$$
|\bar{H}| = -2^2 \cdot (-0{,}2986) + 2 \cdot 2 \cdot 5 \cdot 0{,}3583 - 5^2 \cdot (-0{,}4299) \approx 1{,}194 + 7{,}166 + 10{,}749 \approx 19{,}11 > 0
$$

Vậy $M(40; 48)$ là điểm cực đại có điều kiện.

**Bước 6b. Lợi ích tối đa.** Mẹo tính nhẩm: $48 = 1{,}2 \cdot 40$, nên

$$
40^{0{,}25} \cdot 48^{0{,}75} = 40^{0{,}25} \cdot 40^{0{,}75} \cdot 1{,}2^{0{,}75} = 40 \cdot 1{,}2^{0{,}75} \approx 40 \cdot 1{,}14653 = 45{,}861
$$

$$
U_{max} = 80 \cdot 45{,}861 \approx 3668{,}9
$$

**Kết luận.** Người tiêu dùng nên mua 40 đơn vị hàng thứ nhất và 48 đơn vị hàng thứ hai. Lợi ích tối đa khoảng 3668,9. Ý nghĩa của $\lambda \approx 11{,}47$: nếu ngân sách tăng thêm 1 USD, lợi ích tối đa tăng thêm khoảng 11,47.

![Đường ngân sách và đường bàng quan](../hinh/tl-d3b-ngan-sach-1212.png)

*Hình 5. Vùng tô là các giỏ hàng mua được với 320 USD. Đường bàng quan $U = 3668{,}9$ chỉ chạm vùng này tại đúng một điểm $(40; 48)$. Đường $U = 3000$ cắt đường ngân sách nên còn tăng lợi ích được.*

::: chu_y Về điều kiện đủ
Slide bài giảng Bài 12 không dùng định thức bao, chỉ tìm nghiệm rồi so sánh giá trị. Đáp án tham khảo của đề thật có tính $|\bar{H}|$. Viết thêm bước này chỉ có lợi. Nếu không kịp, ít nhất phải ghi được hàm $L$, hệ 3 phương trình, $x$, $y$, $U_{max}$ và câu kết luận.
:::

## 8. Cách trình bày lấy điểm

::: trinh_bay
Gọi $x, y > 0$ là số đơn vị hàng thứ nhất, thứ hai. Ràng buộc: $2x + 5y = 320$.

$L = 80x^{0{,}25}y^{0{,}75} + \lambda(320 - 2x - 5y)$.

$L'_x = 20x^{-0{,}75}y^{0{,}75} - 2\lambda = 0$ (1); $L'_y = 60x^{0{,}25}y^{-0{,}25} - 5\lambda = 0$ (2); $L'_\lambda = 320 - 2x - 5y = 0$ (3).

Chia (1) cho (2): $\frac{y}{3x} = \frac{2}{5} \Leftrightarrow y = \frac{6}{5}x$. Thế vào (3): $8x = 320 \Leftrightarrow x = 40$, $y = 48$, $\lambda \approx 11{,}4653$.

Tại $M(40; 48)$: $L_{11} \approx -0{,}4299$, $L_{12} \approx 0{,}3583$, $L_{22} \approx -0{,}2986$, $g_1 = 2$, $g_2 = 5$; $|\bar{H}| \approx 19{,}11 > 0$ nên $M$ là cực đại có điều kiện.

$U_{max} = 80 \cdot 40^{0{,}25} \cdot 48^{0{,}75} \approx 3668{,}9$. Vậy nên mua 40 đơn vị hàng thứ nhất, 48 đơn vị hàng thứ hai.
:::

## 9. Lỗi hay gặp

- Nhầm số mũ khi đạo hàm: $\left(x^{0{,}25}\right)' = 0{,}25x^{-0{,}75}$, số mũ mới là $0{,}25 - 1 = -0{,}75$ (không phải $-1{,}25$).
- Chia (1) cho (2) nhưng vế phải viết $\frac{5}{2}$ thay vì $\frac{2}{5}$ (phải giữ đúng thứ tự $\frac{2\lambda}{5\lambda}$).
- Có $y = \frac{6}{5}x$ rồi quên thế vào ngân sách, hoặc thế sai: $5 \cdot \frac{6}{5}x = 6x$.
- Không kiểm tra ngân sách sau khi tìm $x$, $y$.
- Chỉ ghi $x$, $y$ mà không trả lời "lợi ích tối đa bằng bao nhiêu".
- Gặp ràng buộc có $x^2$ (như đề mẫu 3) mà chia hai vế cho $x$ không xét trường hợp $x = 0$.

## 10. Bài luyện (câu trong đề mẫu)

::: luyen Bài luyện Dạng 3B
**Bài 3B.1** (đề mẫu 1, câu 3). Một người tiêu dùng có 400 USD để mua hai loại hàng hóa, giá 8 USD và 10 USD mỗi đơn vị. Hàm lợi ích $U(x, y) = 5x^{0{,}4}y^{0{,}6}$. Tìm số đơn vị mỗi loại để lợi ích tối đa.

**Bài 3B.2** (đề mẫu 3, câu 3). Tìm giá trị cực đại của $f(x, y) = x^2 y$ với điều kiện $x^2 + y = 3$.
:::

**Lời giải bài 3B.1.** Ràng buộc $8x + 10y = 400$. $L = 5x^{0{,}4}y^{0{,}6} + \lambda(400 - 8x - 10y)$.

$$
L'_x = 2x^{-0{,}6}y^{0{,}6} - 8\lambda = 0 \ (1), \qquad L'_y = 3x^{0{,}4}y^{-0{,}4} - 10\lambda = 0 \ (2), \qquad 400 - 8x - 10y = 0 \ (3)
$$

($5 \cdot 0{,}4 = 2$ và $5 \cdot 0{,}6 = 3$.) Chia (1) cho (2):

$$
\dfrac{2x^{-0{,}6}y^{0{,}6}}{3x^{0{,}4}y^{-0{,}4}} = \dfrac{8}{10} \ \Rightarrow\ \dfrac{2}{3} \cdot \dfrac{y}{x} = \dfrac{4}{5} \ \Rightarrow\ \dfrac{y}{x} = \dfrac{4}{5} \cdot \dfrac{3}{2} = \dfrac{6}{5} \ \Rightarrow\ y = \dfrac{6}{5}x
$$

Thế vào (3): $8x + 10 \cdot \frac{6}{5}x = 400 \Rightarrow 8x + 12x = 400 \Rightarrow 20x = 400 \Rightarrow x = 20$, $y = 24$. Kiểm tra: $8 \cdot 20 + 10 \cdot 24 = 160 + 240 = 400$.

Kết luận: mua 20 đơn vị hàng thứ nhất và 24 đơn vị hàng thứ hai. (Lợi ích khi đó $U = 5 \cdot 20^{0{,}4} \cdot 24^{0{,}6} \approx 111{,}56$, đề không hỏi.)

**Lời giải bài 3B.2.** Ràng buộc $x^2 + y = 3$. $L = x^2 y + \lambda(3 - x^2 - y)$.

$$
L'_x = 2xy - 2\lambda x = 0 \ (1), \qquad L'_y = x^2 - \lambda = 0 \ (2), \qquad 3 - x^2 - y = 0 \ (3)
$$

(1) viết thành $2x(y - \lambda) = 0$, nên $x = 0$ hoặc $y = \lambda$.

- Trường hợp $x = 0$: từ (3) $y = 3$, $f(0; 3) = 0$.
- Trường hợp $y = \lambda$: từ (2) $\lambda = x^2$, nên $y = x^2$. Thế vào (3): $x^2 + x^2 = 3 \Rightarrow x^2 = \frac{3}{2}$, $x = \pm\sqrt{\frac{3}{2}}$, $y = \frac{3}{2}$. Khi đó $f = x^2 y = \frac{3}{2} \cdot \frac{3}{2} = \frac{9}{4}$.

So sánh: $\frac{9}{4} > 0$. Giá trị cực đại của $f$ là $\frac{9}{4}$, đạt tại $\left(\pm\sqrt{\frac{3}{2}}; \frac{3}{2}\right)$.

# Các câu tự luận khác trong đề mẫu

Đề mẫu có 5 câu không thuộc 4 dạng trên. Chưa thấy trong đề thật, nhưng nằm trong đề cương nên nên biết cách làm. Mỗi câu ghi gọn các bước.

## Tối ưu một biến (đề mẫu 1 câu 1, đề mẫu 3 câu 1, đề mẫu 2 câu 1)

Cùng công cụ với Dạng 1: lập hàm, đạo hàm, cho bằng 0, kiểm tra cực đại/cực tiểu.

**Đề mẫu 1, câu 1.** Tàu chở tối đa 60 người, nhóm từ 40 người. Nhóm 40 người thì mỗi người trả 80 đô la; mỗi người vượt quá 40 làm giá mỗi người giảm 1 đô la. Tìm quy mô nhóm để doanh thu lớn nhất.

Gọi $x$ là số người vượt quá 40, $0 \le x \le 20$. Số người $40 + x$, giá mỗi người $80 - x$.

$$
R(x) = (40 + x)(80 - x) = 3200 - 40x + 80x - x^2 = 3200 + 40x - x^2
$$

$R'(x) = 40 - 2x = 0 \Rightarrow x = 20$. $R''(x) = -2 < 0$ nên là cực đại. $x = 20$ nằm trong $[0; 20]$. Doanh thu lớn nhất khi nhóm có $40 + 20 = 60$ người, mỗi người trả 60 đô la, $R = 60 \cdot 60 = 3600$ đô la.

**Đề mẫu 3, câu 1.** $R(t) = \dfrac{80t - t^2}{t^2 + 80}$ triệu đô la. Khi nào doanh thu lớn nhất?

Quy tắc thương $\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}$ với $u = 80t - t^2$, $u' = 80 - 2t$, $v = t^2 + 80$, $v' = 2t$:

$$
\text{Tử số} = (80 - 2t)(t^2 + 80) - (80t - t^2) \cdot 2t = 80t^2 + 6400 - 2t^3 - 160t - 160t^2 + 2t^3 = -80t^2 - 160t + 6400
$$

$= -80(t^2 + 2t - 80) = -80(t + 10)(t - 8)$. $R'(t) = 0 \Rightarrow t = 8$ (loại $t = -10$ vì $t > 0$). $R' > 0$ khi $0 < t < 8$, $R' < 0$ khi $t > 8$: cực đại. $R(8) = \frac{640 - 64}{64 + 80} = \frac{576}{144} = 4$. Doanh thu lớn nhất 4 triệu đô la ở tuần thứ 8.

**Đề mẫu 2, câu 1.** Tìm giá trị lớn nhất, nhỏ nhất của $f(x) = x^3 - 3x^2 - 9x + 5$ trên $[-2; 1]$.

$f'(x) = 3x^2 - 6x - 9 = 3(x^2 - 2x - 3) = 3(x - 3)(x + 1)$. $f' = 0 \Rightarrow x = 3$ (ngoài đoạn, loại) hoặc $x = -1$. So sánh giá trị tại điểm tới hạn và hai đầu mút: $f(-2) = -8 - 12 + 18 + 5 = 3$, $f(-1) = -1 - 3 + 9 + 5 = 10$, $f(1) = 1 - 3 - 9 + 5 = -6$. Lớn nhất $f(-1) = 10$, nhỏ nhất $f(1) = -6$.

## Nguyên hàm (đề mẫu 1 câu 2, đề mẫu 3 câu 2)

**Đề mẫu 1, câu 2.** Tính $\displaystyle\int \dfrac{x^2 + 1}{x - 1}\,dx$.

Bậc tử (2) lớn hơn bậc mẫu (1) nên chia đa thức trước: $x^2 + 1 = (x - 1)(x + 1) + 2$ (kiểm tra: $(x-1)(x+1) = x^2 - 1$, cộng 2 ra $x^2 + 1$). Do đó

$$
\int \dfrac{x^2 + 1}{x - 1}\,dx = \int \left(x + 1 + \dfrac{2}{x - 1}\right)dx = \dfrac{x^2}{2} + x + 2\ln|x - 1| + C
$$

**Đề mẫu 3, câu 2.** Biết $\dfrac{dp}{dx} = \dfrac{-120x}{\sqrt{4 + x^2}}$ và $p(3) = 50$. Tìm hàm cầu $p(x)$.

Đổi biến $u = 4 + x^2$, $du = 2x\,dx$, nên $x\,dx = \frac{du}{2}$:

$$
p = \int \dfrac{-120x}{\sqrt{4 + x^2}}\,dx = \int \dfrac{-60}{\sqrt{u}}\,du = -60 \cdot 2\sqrt{u} + C = -120\sqrt{4 + x^2} + C
$$

$p(3) = 50$: $-120\sqrt{13} + C = 50 \Rightarrow C = 50 + 120\sqrt{13}$. Vậy $p(x) = -120\sqrt{4 + x^2} + 50 + 120\sqrt{13} \approx -120\sqrt{4 + x^2} + 482{,}67$.

## Giá trị tương lai dòng thu nhập (đề mẫu 2 câu 2)

Dòng thu nhập $f(t) = 5000 + 80t$ đô la mỗi năm trong 4 năm, lãi 6% gộp liên tục. Giá trị tương lai:

$$
FV = e^{rT}\int_0^T f(t)e^{-rt}\,dt = e^{0{,}24}\int_0^4 (5000 + 80t)e^{-0{,}06t}\,dt
$$

Tách: $5000\int_0^4 e^{-0{,}06t}dt = 5000 \cdot \frac{1 - e^{-0{,}24}}{0{,}06} \approx 5000 \cdot 3{,}5562 \approx 17781{,}0$. Phần $80\int_0^4 t e^{-0{,}06t}dt$ dùng từng phần như Dạng 2 ($u = t$, $dv = e^{-0{,}06t}dt$) được $\int_0^4 t e^{-0{,}06t}dt \approx 6{,}8282$, nhân 80 được $546{,}25$. Tổng $\approx 18327{,}25$.

$$
FV \approx e^{0{,}24} \cdot 18327{,}25 \approx 1{,}27125 \cdot 18327{,}25 \approx 23298{,}5 \ \text{đô la}
$$

::: chu_y Lệch với ngân hàng câu hỏi
Lời giải trong ngân hàng (câu 265) ghi kết quả khoảng 23 304 đô la, nhưng chính các số trung gian của nó ($1{,}27125 \cdot 18327{,}24$) cho khoảng 23 298,5. Tính lại độc lập bằng máy cũng ra 23 298,5. Tài liệu này dùng 23 298,5.
:::

## Xấp xỉ số gia hàm hai biến (đề mẫu 2 câu 3)

$Q = 80K^{1/3}L^{1/2}$, $K$ tính theo nghìn đô la. Hiện $K = 8000$, $L = 900$; tăng vốn 2000 đô la ($\Delta K = 2$), giảm 3 giờ lao động ($\Delta L = -3$).

$$
\Delta Q \approx Q'_K \cdot \Delta K + Q'_L \cdot \Delta L
$$

$Q'_K = \frac{80}{3}K^{-2/3}L^{1/2} = \frac{80}{3} \cdot \frac{1}{400} \cdot 30 = 2$ (vì $8000^{1/3} = 20$, $K^{-2/3} = \frac{1}{400}$, $\sqrt{900} = 30$). $Q'_L = 40K^{1/3}L^{-1/2} = 40 \cdot 20 \cdot \frac{1}{30} \approx 26{,}667$.

$\Delta Q \approx 2 \cdot 2 + 26{,}667 \cdot (-3) = 4 - 80 = -76$. Sản lượng giảm khoảng 76 đơn vị.

## Bảng tóm tắt mang theo khi ôn

| Dạng | Dấu hiệu | Các bước | Kiểm tra |
|---|---|---|---|
| 1. Tăng, giảm, cực trị | $y = (ax+b)^m(cx+d)^n$ | $D$ → $y'$ → đặt nhân tử chung → $y' = 0$ → bảng dấu → kết luận | Thừa số mũ chẵn không đổi dấu; có 1 cực đại và 1 cực tiểu |
| 2. Từng phần | $\int_0^1 (ax+b)e^{kx}dx$ | $u$ = đa thức, $dv = e^{kx}dx$ → $du$, $v = \frac{1}{k}e^{kx}$ → $\big[uv\big] - \int v\,du$ | Dấu kết quả hợp với dấu hàm trên $[0; 1]$; đạo hàm lại nguyên hàm |
| 3A. Cực trị tự do | $w = f(x, y)$, không ràng buộc | $w'_x = w'_y = 0$ → điểm dừng → $D = a_{11}a_{22} - a_{12}^2$ → kết luận → $w(M)$ | Thử điểm dừng vào cả hai phương trình |
| 3B. Lagrange | Hàm mục tiêu + ngân sách | $L = f + \lambda(b - g)$ → 3 phương trình → chia (1) cho (2) → thế vào ràng buộc → định thức bao → giá trị tối ưu | Thế $x$, $y$ vào ngân sách phải đúng |

# Luyện thêm (bài biên soạn)

Các bài dưới đây **do tài liệu biên soạn** để luyện tay, không phải câu trong đề thi hay ngân hàng câu hỏi. Mỗi bài cùng kiểu với câu đề thật, số liệu đã tính lại bằng máy. Làm ra giấy như đi thi, bấm giờ khoảng 12 phút mỗi bài, xong mới xem lời giải ở phần sau.

## Dạng 1. Xét tăng, giảm và tìm cực trị

**Bài L1.1.** $y = (x-1)^2(x+2)^3$

**Bài L1.2.** $y = (1-x)^2(3x+2)^3$

**Bài L1.3.** $y = (2x+1)^3(x-3)^2$

**Bài L1.4.** $y = (3x-2)^2(1-x)^3$

## Dạng 2. Tích phân từng phần

**Bài L2.1.** $I = \displaystyle\int_0^1 (x+1)e^{2x}\,dx$

**Bài L2.2.** $I = \displaystyle\int_0^1 (2-x)e^{-x}\,dx$

**Bài L2.3.** $I = \displaystyle\int_0^1 (3x-1)e^{-2x}\,dx$

**Bài L2.4.** $I = \displaystyle\int_0^2 (x-1)e^{x}\,dx$ (chú ý cận trên là 2)

## Dạng 3A. Cực trị hai biến không điều kiện

**Bài L3A.1.** $w = x^2 + xy + y^2 - 3x$

**Bài L3A.2.** $w = -2x^2 + 2xy - y^2 + 4x + 1$

**Bài L3A.3.** $w = x^2 + 4xy + y^2 - 2x$

**Bài L3A.4.** $w = 3x^2 - 2xy + 2y^2 + 4x - 6y + 2$

## Dạng 3B. Lagrange

**Bài L3B.1.** Tìm $x$, $y$ để $f = xy$ lớn nhất với điều kiện $2x + 3y = 24$.

**Bài L3B.2.** Một người có 80 USD mua hai loại hàng, giá 4 USD và 2 USD mỗi đơn vị. Lợi ích $U = 10x^{0{,}5}y^{0{,}5}$. Nên mua bao nhiêu mỗi loại để lợi ích tối đa? Lợi ích tối đa bằng bao nhiêu? Kiểm tra điều kiện đủ.

**Bài L3B.3.** Một người có 300 USD mua hai loại hàng, giá 3 USD và 6 USD mỗi đơn vị. Lợi ích $U = 50x^{0{,}4}y^{0{,}6}$. Nên mua bao nhiêu mỗi loại? Lợi ích tối đa bằng bao nhiêu?

**Bài L3B.4.** Doanh nghiệp có sản lượng $Q = 20K^{0{,}25}L^{0{,}75}$, giá một đơn vị vốn 10 USD, một đơn vị lao động 5 USD, tổng chi phí 1000 USD. Chọn $K$, $L$ để sản lượng lớn nhất.

::: meo Mẹo tự kiểm tra bài Cobb – Douglas
Với $U = A x^{a} y^{b}$, $a + b = 1$, ngân sách $p_1 x + p_2 y = M$: kết quả luôn là $x = \dfrac{aM}{p_1}$, $y = \dfrac{bM}{p_2}$ (chi $a$ phần ngân sách cho hàng thứ nhất). Ví dụ đề 12/12: $x = \frac{0{,}25 \cdot 320}{2} = 40$, $y = \frac{0{,}75 \cdot 320}{5} = 48$. Chỉ dùng để **soát đáp số**; bài thi vẫn phải trình bày đủ các bước Lagrange.
:::

# Lời giải bài luyện thêm

## Dạng 1

**Bài L1.1.** $D = \mathbb{R}$. $u = (x-1)^2$, $u' = 2(x-1)$; $v = (x+2)^3$, $v' = 3(x+2)^2$.

$$
y' = 2(x-1)(x+2)^3 + 3(x-1)^2(x+2)^2 = (x-1)(x+2)^2\left[2(x+2) + 3(x-1)\right]
$$

Trong ngoặc: $2x + 4 + 3x - 3 = 5x + 1$. Vậy $y' = (x-1)(x+2)^2(5x+1)$.

$y' = 0$: $x = -2$, $x = -\frac{1}{5}$, $x = 1$. Thứ tự $-2 < -\frac{1}{5} < 1$.

| Khoảng | $x - 1$ | $(x+2)^2$ | $5x + 1$ | $y'$ |
|---|---|---|---|---|
| $(-\infty; -2)$ | − | + | − | + |
| $\left(-2; -\frac{1}{5}\right)$ | − | + | − | + |
| $\left(-\frac{1}{5}; 1\right)$ | − | + | + | − |
| $(1; +\infty)$ | + | + | + | + |

Tại $x = -\frac{1}{5}$: $x - 1 = -\frac{6}{5}$, $x + 2 = \frac{9}{5}$, $y_{CĐ} = \frac{36}{25} \cdot \frac{729}{125} = \frac{26244}{3125} \approx 8{,}398$.

Kết luận: tăng trên $\left(-\infty; -\frac{1}{5}\right)$ và $(1; +\infty)$, giảm trên $\left(-\frac{1}{5}; 1\right)$. Cực đại tại $x = -\frac{1}{5}$, $y_{CĐ} \approx 8{,}398$. Cực tiểu tại $x = 1$, $y_{CT} = 0$. $x = -2$ không là cực trị.

**Bài L1.2.** $u = (1-x)^2$, $u' = 2(1-x) \cdot (-1) = -2(1-x)$; $v = (3x+2)^3$, $v' = 3(3x+2)^2 \cdot 3 = 9(3x+2)^2$.

$$
y' = -2(1-x)(3x+2)^3 + 9(1-x)^2(3x+2)^2 = (1-x)(3x+2)^2\left[-2(3x+2) + 9(1-x)\right]
$$

Trong ngoặc: $-6x - 4 + 9 - 9x = 5 - 15x$. Vậy $y' = (1-x)(3x+2)^2(5 - 15x)$.

$y' = 0$: $x = 1$, $x = -\frac{2}{3}$, $x = \frac{5}{15} = \frac{1}{3}$. Thứ tự $-\frac{2}{3} < \frac{1}{3} < 1$.

| Khoảng | $1 - x$ | $(3x+2)^2$ | $5 - 15x$ | $y'$ |
|---|---|---|---|---|
| $\left(-\infty; -\frac{2}{3}\right)$ | + | + | + | + |
| $\left(-\frac{2}{3}; \frac{1}{3}\right)$ | + | + | + | + |
| $\left(\frac{1}{3}; 1\right)$ | + | + | − | − |
| $(1; +\infty)$ | − | + | − | + |

Tại $x = \frac{1}{3}$: $1 - x = \frac{2}{3}$, $3x + 2 = 3$, $y_{CĐ} = \frac{4}{9} \cdot 27 = 12$.

Kết luận: tăng trên $\left(-\infty; \frac{1}{3}\right)$ và $(1; +\infty)$, giảm trên $\left(\frac{1}{3}; 1\right)$. Cực đại tại $x = \frac{1}{3}$, $y_{CĐ} = 12$. Cực tiểu tại $x = 1$, $y_{CT} = 0$. $x = -\frac{2}{3}$ không là cực trị.

**Bài L1.3.** $u = (2x+1)^3$, $u' = 3(2x+1)^2 \cdot 2 = 6(2x+1)^2$; $v = (x-3)^2$, $v' = 2(x-3)$.

$$
y' = 6(2x+1)^2(x-3)^2 + 2(2x+1)^3(x-3) = (2x+1)^2(x-3)\left[6(x-3) + 2(2x+1)\right]
$$

Trong ngoặc: $6x - 18 + 4x + 2 = 10x - 16$. Vậy $y' = (2x+1)^2(x-3)(10x-16)$.

$y' = 0$: $x = -\frac{1}{2}$, $x = 3$, $x = \frac{16}{10} = \frac{8}{5}$. Thứ tự $-\frac{1}{2} < \frac{8}{5} < 3$.

| Khoảng | $(2x+1)^2$ | $x - 3$ | $10x - 16$ | $y'$ |
|---|---|---|---|---|
| $\left(-\infty; -\frac{1}{2}\right)$ | + | − | − | + |
| $\left(-\frac{1}{2}; \frac{8}{5}\right)$ | + | − | − | + |
| $\left(\frac{8}{5}; 3\right)$ | + | − | + | − |
| $(3; +\infty)$ | + | + | + | + |

Tại $x = \frac{8}{5}$: $2x + 1 = \frac{21}{5}$, $x - 3 = -\frac{7}{5}$, $y_{CĐ} = \frac{9261}{125} \cdot \frac{49}{25} = \frac{453789}{3125} \approx 145{,}21$.

Kết luận: tăng trên $\left(-\infty; \frac{8}{5}\right)$ và $(3; +\infty)$, giảm trên $\left(\frac{8}{5}; 3\right)$. Cực đại tại $x = \frac{8}{5}$, $y_{CĐ} \approx 145{,}21$. Cực tiểu tại $x = 3$, $y_{CT} = 0$. $x = -\frac{1}{2}$ không là cực trị.

**Bài L1.4.** Bài này khác ở chỗ thừa số mũ 3 là $(1-x)^3$. $u = (3x-2)^2$, $u' = 2(3x-2) \cdot 3 = 6(3x-2)$; $v = (1-x)^3$, $v' = 3(1-x)^2 \cdot (-1) = -3(1-x)^2$.

$$
y' = 6(3x-2)(1-x)^3 - 3(3x-2)^2(1-x)^2 = (3x-2)(1-x)^2\left[6(1-x) - 3(3x-2)\right]
$$

Trong ngoặc: $6 - 6x - 9x + 6 = 12 - 15x$. Vậy $y' = (3x-2)(1-x)^2(12 - 15x)$.

$y' = 0$: $x = \frac{2}{3}$, $x = 1$, $x = \frac{12}{15} = \frac{4}{5}$. Thứ tự $\frac{2}{3} < \frac{4}{5} < 1$.

| Khoảng | $3x - 2$ | $(1-x)^2$ | $12 - 15x$ | $y'$ |
|---|---|---|---|---|
| $\left(-\infty; \frac{2}{3}\right)$ | − | + | + | − |
| $\left(\frac{2}{3}; \frac{4}{5}\right)$ | + | + | + | + |
| $\left(\frac{4}{5}; 1\right)$ | + | + | − | − |
| $(1; +\infty)$ | + | + | − | − |

Tại $x = \frac{4}{5}$: $3x - 2 = \frac{2}{5}$, $1 - x = \frac{1}{5}$, $y_{CĐ} = \frac{4}{25} \cdot \frac{1}{125} = \frac{4}{3125} = 0{,}00128$.

Kết luận: giảm trên $\left(-\infty; \frac{2}{3}\right)$ và $\left(\frac{4}{5}; +\infty\right)$, tăng trên $\left(\frac{2}{3}; \frac{4}{5}\right)$. Cực tiểu tại $x = \frac{2}{3}$, $y_{CT} = 0$. Cực đại tại $x = \frac{4}{5}$, $y_{CĐ} = \frac{4}{3125}$. $x = 1$ không là cực trị (nghiệm của thừa số bình phương $(1-x)^2$ trong $y'$).

## Dạng 2

**Bài L2.1.** $u = x + 1 \Rightarrow du = dx$; $dv = e^{2x}dx \Rightarrow v = \frac{1}{2}e^{2x}$.

$$
I = \Big[ \dfrac{1}{2}(x+1)e^{2x} \Big]_0^1 - \dfrac{1}{2}\int_0^1 e^{2x}\,dx
$$

Ngoặc vuông: tại $x = 1$ là $\frac{1}{2} \cdot 2 \cdot e^{2} = e^{2}$; tại $x = 0$ là $\frac{1}{2}$. Hiệu $e^{2} - \frac{1}{2}$. Tích phân còn lại: $\frac{1}{2} \cdot \frac{1}{2}(e^{2} - 1) = \frac{1}{4}e^{2} - \frac{1}{4}$.

$$
I = e^{2} - \dfrac{1}{2} - \dfrac{1}{4}e^{2} + \dfrac{1}{4} = \dfrac{3}{4}e^{2} - \dfrac{1}{4} = \dfrac{3e^{2} - 1}{4} \approx 5{,}2918
$$

**Bài L2.2.** $u = 2 - x \Rightarrow du = -dx$; $dv = e^{-x}dx \Rightarrow v = -e^{-x}$.

$$
I = \Big[ -(2-x)e^{-x} \Big]_0^1 - \int_0^1 (-e^{-x})(-dx) = \Big[ -(2-x)e^{-x} \Big]_0^1 - \int_0^1 e^{-x}\,dx
$$

Ngoặc vuông: tại $x = 1$ là $-e^{-1}$; tại $x = 0$ là $-2$. Hiệu $-e^{-1} + 2$. Tích phân còn lại: $\Big[ -e^{-x} \Big]_0^1 = 1 - e^{-1}$.

$$
I = 2 - e^{-1} - (1 - e^{-1}) = 2 - e^{-1} - 1 + e^{-1} = 1
$$

**Bài L2.3.** $u = 3x - 1 \Rightarrow du = 3dx$; $dv = e^{-2x}dx \Rightarrow v = -\frac{1}{2}e^{-2x}$.

$$
I = \Big[ -\dfrac{1}{2}(3x-1)e^{-2x} \Big]_0^1 - \int_0^1 \left(-\dfrac{1}{2}e^{-2x}\right) 3\,dx = \Big[ -\dfrac{1}{2}(3x-1)e^{-2x} \Big]_0^1 + \dfrac{3}{2}\int_0^1 e^{-2x}\,dx
$$

Ngoặc vuông: tại $x = 1$ là $-\frac{1}{2} \cdot 2 \cdot e^{-2} = -e^{-2}$; tại $x = 0$ là $-\frac{1}{2} \cdot (-1) = \frac{1}{2}$. Hiệu $-e^{-2} - \frac{1}{2}$. Tích phân còn lại: $\frac{3}{2} \cdot \frac{1}{2}(1 - e^{-2}) = \frac{3}{4} - \frac{3}{4}e^{-2}$.

$$
I = -e^{-2} - \dfrac{1}{2} + \dfrac{3}{4} - \dfrac{3}{4}e^{-2} = \dfrac{1}{4} - \dfrac{7}{4}e^{-2} = \dfrac{1 - 7e^{-2}}{4} \approx 0{,}0132
$$

Kết quả dương nhưng rất nhỏ: trên $\left[0; \frac{1}{3}\right]$ hàm âm, trên $\left[\frac{1}{3}; 1\right]$ hàm dương, hai phần diện tích gần bù trừ nhau.

**Bài L2.4.** $u = x - 1 \Rightarrow du = dx$; $dv = e^{x}dx \Rightarrow v = e^{x}$.

$$
I = \Big[ (x-1)e^{x} \Big]_0^2 - \int_0^2 e^{x}\,dx
$$

Ngoặc vuông: tại $x = 2$ là $e^{2}$; tại $x = 0$ là $-1$. Hiệu $e^{2} + 1$. Tích phân còn lại: $\Big[ e^{x} \Big]_0^2 = e^{2} - 1$.

$$
I = e^{2} + 1 - (e^{2} - 1) = 2
$$

## Dạng 3A

**Bài L3A.1.** $w'_x = 2x + y - 3 = 0$ (1), $w'_y = x + 2y = 0$ (2). Từ (2): $x = -2y$. Thế vào (1): $-4y + y - 3 = 0 \Rightarrow -3y = 3 \Rightarrow y = -1$, $x = 2$. Điểm dừng $M(2; -1)$.

$a_{11} = 2$, $a_{12} = 1$, $a_{22} = 2$. $D = 2 \cdot 2 - 1^2 = 3 > 0$, $a_{11} > 0$: cực tiểu.

$w_{CT} = 4 + 2 \cdot (-1) + 1 - 6 = -3$. Kết luận: cực tiểu tại $M(2; -1)$, $w_{CT} = -3$.

**Bài L3A.2.** $w'_x = -4x + 2y + 4 = 0$ (1), $w'_y = 2x - 2y = 0$ (2). Từ (2): $y = x$. Thế vào (1): $-4x + 2x + 4 = 0 \Rightarrow -2x = -4 \Rightarrow x = 2$, $y = 2$. Điểm dừng $M(2; 2)$.

$a_{11} = -4$, $a_{12} = 2$, $a_{22} = -2$. $D = (-4)(-2) - 2^2 = 8 - 4 = 4 > 0$, $a_{11} = -4 < 0$: **cực đại**.

$w_{CĐ} = -8 + 8 - 4 + 8 + 1 = 5$. Kết luận: cực đại tại $M(2; 2)$, $w_{CĐ} = 5$.

**Bài L3A.3.** $w'_x = 2x + 4y - 2 = 0$ (1), $w'_y = 4x + 2y = 0$ (2). Từ (2): $y = -2x$. Thế vào (1): $2x - 8x - 2 = 0 \Rightarrow -6x = 2 \Rightarrow x = -\frac{1}{3}$, $y = \frac{2}{3}$. Điểm dừng $M\left(-\frac{1}{3}; \frac{2}{3}\right)$.

$a_{11} = 2$, $a_{12} = 4$, $a_{22} = 2$. $D = 2 \cdot 2 - 4^2 = 4 - 16 = -12 < 0$.

Kết luận: $D < 0$ nên $M$ là điểm yên ngựa, **hàm số không có cực trị**. (Không xét dấu $a_{11}$ trong trường hợp này.)

**Bài L3A.4.** $w'_x = 6x - 2y + 4 = 0$ (1), $w'_y = -2x + 4y - 6 = 0$ (2). Từ (1): $2y = 6x + 4 \Rightarrow y = 3x + 2$. Thế vào (2): $-2x + 4(3x + 2) - 6 = 0 \Rightarrow -2x + 12x + 8 - 6 = 0 \Rightarrow 10x = -2 \Rightarrow x = -\frac{1}{5}$, $y = -\frac{3}{5} + 2 = \frac{7}{5}$.

$a_{11} = 6$, $a_{12} = -2$, $a_{22} = 4$. $D = 24 - 4 = 20 > 0$, $a_{11} > 0$: cực tiểu.

Giá trị (mẫu 25): $3x^2 = \frac{3}{25}$; $-2xy = \frac{14}{25}$; $2y^2 = \frac{98}{25}$; $4x = -\frac{20}{25}$; $-6y = -\frac{210}{25}$; $2 = \frac{50}{25}$. Tổng tử: $3 + 14 + 98 - 20 - 210 + 50 = -65$. $w_{CT} = -\frac{65}{25} = -\frac{13}{5}$.

Kết luận: cực tiểu tại $M\left(-\frac{1}{5}; \frac{7}{5}\right)$, $w_{CT} = -\frac{13}{5}$.

## Dạng 3B

**Bài L3B.1.** $L = xy + \lambda(24 - 2x - 3y)$.

$L'_x = y - 2\lambda = 0$ (1), $L'_y = x - 3\lambda = 0$ (2), $L'_\lambda = 24 - 2x - 3y = 0$ (3).

Từ (1), (2): $y = 2\lambda$, $x = 3\lambda$, nên $\frac{y}{x} = \frac{2}{3}$, $y = \frac{2}{3}x$. Thế vào (3): $2x + 3 \cdot \frac{2}{3}x = 24 \Rightarrow 4x = 24 \Rightarrow x = 6$, $y = 4$, $\lambda = 2$.

Điều kiện đủ: $L_{11} = 0$, $L_{12} = 1$, $L_{22} = 0$, $g_1 = 2$, $g_2 = 3$. $|\bar{H}| = -4 \cdot 0 + 2 \cdot 2 \cdot 3 \cdot 1 - 9 \cdot 0 = 12 > 0$: cực đại có điều kiện.

Kết luận: $f_{max} = 6 \cdot 4 = 24$ tại $x = 6$, $y = 4$.

**Bài L3B.2.** Ràng buộc $4x + 2y = 80$. $L = 10x^{0{,}5}y^{0{,}5} + \lambda(80 - 4x - 2y)$.

$L'_x = 5x^{-0{,}5}y^{0{,}5} - 4\lambda = 0$ (1), $L'_y = 5x^{0{,}5}y^{-0{,}5} - 2\lambda = 0$ (2), $L'_\lambda = 80 - 4x - 2y = 0$ (3).

Chia (1) cho (2): $\dfrac{5x^{-0{,}5}y^{0{,}5}}{5x^{0{,}5}y^{-0{,}5}} = \dfrac{4}{2} \Rightarrow \dfrac{y}{x} = 2 \Rightarrow y = 2x$.

Thế vào (3): $4x + 4x = 80 \Rightarrow x = 10$, $y = 20$. Kiểm tra: $40 + 40 = 80$. $\lambda = \frac{5}{4}\sqrt{\frac{y}{x}} = \frac{5\sqrt{2}}{4} \approx 1{,}7678$.

Điều kiện đủ: $L_{11} = -2{,}5x^{-1{,}5}y^{0{,}5} \approx -0{,}3536$, $L_{12} = 2{,}5x^{-0{,}5}y^{-0{,}5} \approx 0{,}1768$, $L_{22} = -2{,}5x^{0{,}5}y^{-1{,}5} \approx -0{,}0884$; $g_1 = 4$, $g_2 = 2$.

$$
|\bar{H}| = -16 \cdot (-0{,}0884) + 2 \cdot 4 \cdot 2 \cdot 0{,}1768 - 4 \cdot (-0{,}3536) \approx 1{,}414 + 2{,}828 + 1{,}414 \approx 5{,}657 > 0
$$

Cực đại có điều kiện. $U_{max} = 10\sqrt{10 \cdot 20} = 10\sqrt{200} \approx 141{,}42$. Nên mua 10 đơn vị hàng thứ nhất, 20 đơn vị hàng thứ hai.

**Bài L3B.3.** Ràng buộc $3x + 6y = 300$. $L = 50x^{0{,}4}y^{0{,}6} + \lambda(300 - 3x - 6y)$.

$L'_x = 20x^{-0{,}6}y^{0{,}6} - 3\lambda = 0$ (1), $L'_y = 30x^{0{,}4}y^{-0{,}4} - 6\lambda = 0$ (2), $300 - 3x - 6y = 0$ (3). ($50 \cdot 0{,}4 = 20$, $50 \cdot 0{,}6 = 30$.)

Chia (1) cho (2): $\dfrac{20}{30} \cdot \dfrac{y}{x} = \dfrac{3}{6} \Rightarrow \dfrac{2}{3} \cdot \dfrac{y}{x} = \dfrac{1}{2} \Rightarrow \dfrac{y}{x} = \dfrac{3}{4} \Rightarrow y = \dfrac{3}{4}x$.

Thế vào (3): $3x + 6 \cdot \frac{3}{4}x = 300 \Rightarrow 3x + 4{,}5x = 300 \Rightarrow 7{,}5x = 300 \Rightarrow x = 40$, $y = 30$. Kiểm tra: $120 + 180 = 300$.

$U_{max} = 50 \cdot 40^{0{,}4} \cdot 30^{0{,}6} \approx 1682{,}93$. Nên mua 40 đơn vị hàng thứ nhất, 30 đơn vị hàng thứ hai. (Soát bằng mẹo: $x = \frac{0{,}4 \cdot 300}{3} = 40$, $y = \frac{0{,}6 \cdot 300}{6} = 30$.)

**Bài L3B.4.** Ràng buộc chi phí $10K + 5L = 1000$. Hàm Lagrange (dùng chữ $\lambda$, tránh trùng với lao động $L$): $\mathcal{L} = 20K^{0{,}25}L^{0{,}75} + \lambda(1000 - 10K - 5L)$.

$\mathcal{L}'_K = 5K^{-0{,}75}L^{0{,}75} - 10\lambda = 0$ (1), $\mathcal{L}'_L = 15K^{0{,}25}L^{-0{,}25} - 5\lambda = 0$ (2), $1000 - 10K - 5L = 0$ (3).

Chia (1) cho (2): $\dfrac{5}{15} \cdot \dfrac{L}{K} = \dfrac{10}{5} \Rightarrow \dfrac{L}{3K} = 2 \Rightarrow L = 6K$.

Thế vào (3): $10K + 30K = 1000 \Rightarrow 40K = 1000 \Rightarrow K = 25$, $L = 150$. Kiểm tra: $250 + 750 = 1000$.

$Q_{max} = 20 \cdot 25^{0{,}25} \cdot 150^{0{,}75} \approx 1916{,}83$. Doanh nghiệp nên dùng 25 đơn vị vốn và 150 đơn vị lao động.
