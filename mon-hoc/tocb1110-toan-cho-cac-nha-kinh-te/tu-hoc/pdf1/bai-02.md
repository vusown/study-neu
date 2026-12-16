# Bài 2 — Đạo hàm và vi phân của hàm số (Phần 1)

::: bang Bài này trong bộ tài liệu
Bài 2 mở đầu **Nhóm 2. Đạo hàm một biến** (Bài 2, 3). Bài này dạy đạo hàm là gì, cách tính đạo hàm bằng các quy tắc (lũy thừa, tổng, tích, thương, hàm hợp), đạo hàm cấp hai và cách đọc ý nghĩa kinh tế (tốc độ thay đổi, tốc độ thay đổi phần trăm). Mọi bài sau (cận biên, cực trị, tích phân) đều dùng kỹ năng tính đạo hàm ở đây, nên hãy làm thật chắc.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 2.1.a. Đạo hàm theo định nghĩa, tốc độ thay đổi | 2.1 | 4 | 10, 12, 245, 285 | Đề mẫu 2 (câu 245) | |
| 2.1.b. Tốc độ thay đổi tương đối và phần trăm | 2.1 | 4 | 13, 116, 125, 279 | | |
| 2.2.a. Quy tắc lũy thừa và tổng | 2.2 | 2 | 11, 112 | | |
| 2.2.b. Quy tắc tích và thương | 2.2 | 4 | 14, 15, 113, 122 | | |
| 2.2.c. Tích có hàm mũ $e^{kx}$ | 2.2 | 3 | 301, 311, 323 | | 29/11/2026 mã 26723, 26724 câu 6; 12/12/2026 mã 26723 câu 6 |
| 2.3.a. Đạo hàm của hàm hợp (tính trực tiếp) | 2.3 | 4 | 16, 114, 115, 283 | | |
| 2.3.b. Tốc độ thay đổi theo thời gian qua hàm hợp | 2.3 | 2 | 17, 126 | | |
| 2.4.a. Tính đạo hàm cấp hai | 2.4 | 2 | 18, 123 | | |
| 2.4.b. Ý nghĩa đạo hàm cấp hai: tốc độ của tốc độ | 2.4 | 4 | 19, 124, 166, 260 | Đề mẫu 3 (câu 260) | |

Tổng cộng **29 câu**. Đề thi thật nào cũng có một câu "giá trị đạo hàm của tích $e^{kx}(x+a)$ tại $x=0$" (Dạng 2.2.c): đây là câu dễ lấy điểm nhất của bài.
:::

## Dạng 2.1.a. Đạo hàm theo định nghĩa và tốc độ thay đổi

*(thuộc chủ đề 2.1)*

::: kien_thuc
**Tốc độ thay đổi là gì?** Khi một đại lượng $y$ phụ thuộc vào $x$ (ví dụ lợi nhuận phụ thuộc sản lượng), ta muốn biết: $x$ tăng thêm một chút thì $y$ thay đổi nhanh hay chậm, tăng hay giảm.

**1. Hàm bậc nhất: tốc độ không đổi.** Với $L(x) = mx + b$, mỗi khi $x$ tăng 1 thì $L$ tăng đúng $m$. Ví dụ $L(x) = 3x + 1$: $L(0)=1$, $L(1)=4$, $L(2)=7$, mỗi bước tăng 3. Số $m = 3$ là **độ dốc** của đường thẳng.

**2. Hàm bất kỳ: tốc độ thay đổi theo từng chỗ.** Với $f(x) = x^2$: từ $x=1$ lên $x=2$ thì $f$ tăng $4 - 1 = 3$; từ $x=2$ lên $x=3$ thì $f$ tăng $9 - 4 = 5$. Càng về sau càng tăng nhanh. Vì vậy ta phải nói tốc độ **tại một điểm**.

**3. Tốc độ thay đổi trung bình** khi $x$ đi từ $c$ đến $c+h$ ($h$ là bước tăng của $x$):

$$
\text{Tốc độ}_{\text{tb}} = \frac{f(c+h) - f(c)}{h}
$$

Đây là độ dốc của **cát tuyến** (đường thẳng nối hai điểm trên đồ thị). Ví dụ $f(x) = x^2$, $c = 1$, $h = 1$: $\dfrac{f(2) - f(1)}{1} = \dfrac{4 - 1}{1} = 3$.

**4. Tốc độ thay đổi tức thời** tại $x = c$: cho bước $h$ nhỏ dần về 0 (ký hiệu $h \to 0$, đọc "h tiến tới 0"):

$$
\text{Tốc độ}_{\text{tt}} = \lim_{h \to 0} \frac{f(c+h) - f(c)}{h}
$$

Với $f(x) = x^2$ tại $c=1$: $f(1+h) = (1+h)^2 = 1 + 2h + h^2$, nên $\dfrac{f(1+h) - f(1)}{h} = \dfrac{2h + h^2}{h} = 2 + h$. Cho $h \to 0$ được $2$. Thử số: $h = 1$ cho $3$, $h = 0.5$ cho $2.5$, $h = 0.1$ cho $2.1$: các số tiến dần về $2$.

**5. Đạo hàm** là tên gọi của tốc độ thay đổi tức thời, viết là $f'(x)$ (đọc "f phẩy x") hoặc $\dfrac{df}{dx}$. Quá trình tính đạo hàm gọi là **phép toán vi phân**. Nếu $f'(c)$ tồn tại thì nói $f$ **khả vi** tại $c$.

**6. Hai ý nghĩa của $f'(c)$** (bài giảng):
- **Độ dốc của tiếp tuyến** với đồ thị tại điểm $(c;\, f(c))$: $m_{tt} = f'(c)$. Tiếp tuyến là đường thẳng "chạm" đồ thị tại điểm đó.
- **Tốc độ thay đổi** của $f$ theo $x$ tại $x = c$. Đơn vị: (đơn vị của $f$) trên (đơn vị của $x$), ví dụ "đô la mỗi nghìn sản phẩm", "người mỗi tháng".

**7. Ý nghĩa dấu của đạo hàm:** $f'(c) > 0$ thì $f$ **đang tăng** tại $c$; $f'(c) < 0$ thì $f$ **đang giảm** tại $c$.

**8. Tốc độ thay đổi và thay đổi thực tế.** "Thay đổi thực tế trong tháng thứ 16" là từ cuối tháng 15 ($x = 15$) đến cuối tháng 16 ($x = 16$), bằng $P(16) - P(15)$. Số này **xấp xỉ** $P'(15)$ nhưng không bằng đúng.

**Công cụ cần dùng ngay (học kỹ ở Dạng 2.2.a):** đạo hàm của hằng số bằng 0; $(x^n)' = n x^{n-1}$; hằng số nhân giữ nguyên; tổng thì đạo hàm từng số hạng. Ví dụ $(x^2 + 20x + 8000)' = 2x + 20 + 0 = 2x + 20$.

**Nhắc lại khai triển** (Bài 0, mục 0.4): $(a+b)^2 = a^2 + 2ab + b^2$. Ví dụ $(x+h)^2 = x^2 + 2xh + h^2$. Quên số hạng giữa $2xh$ là lỗi phổ biến nhất khi tính đạo hàm bằng định nghĩa.
:::

![Cát tuyến tiến dần tới tiếp tuyến](../hinh/b02-cat-tuyen.png)

*Nhìn vào đâu: các đường màu là cát tuyến nối điểm $(1;\, 1)$ với điểm $(1+h;\, (1+h)^2)$. Khi $h$ nhỏ dần (2, rồi 1, rồi 0.5), độ dốc giảm từ 4 xuống 3 rồi 2.5, và đường quay dần về tiếp tuyến màu đỏ có độ dốc 2. Đó chính là $f'(1) = 2$.*

::: cong_thuc
**Định nghĩa đạo hàm:**

$$
f'(x) = \frac{df}{dx} = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}
$$

$f(x+h)$: giá trị hàm khi thay $x$ bằng $x+h$. $h$: bước tăng rất nhỏ của $x$. Dùng khi đề yêu cầu "tính đạo hàm theo định nghĩa" hoặc "bằng giới hạn".

**Ý nghĩa:**

$$
m_{tt} = f'(c), \qquad \text{tốc độ thay đổi của } f \text{ tại } x=c \text{ là } f'(c)
$$

**Dấu:** $f'(c) > 0$ thì $f$ tăng tại $c$; $f'(c) < 0$ thì $f$ giảm tại $c$.

**Thay đổi thực tế** trong đơn vị thứ $k+1$ của $x$:

$$
\Delta f = f(k+1) - f(k) \approx f'(k)
$$
:::

::: nhan_dien
- **Từ khóa:** "tốc độ thay đổi", "tốc độ tăng", "đang tăng hay giảm", "độ dốc tiếp tuyến", "theo định nghĩa".
- **Đề yêu cầu:** một hàm $f'(x)$ (tốc độ theo $x$), hoặc một con số $f'(c)$, hoặc kết luận tăng/giảm.
- **Phương pháp:** tính đạo hàm (bằng định nghĩa hoặc bằng quy tắc), thay số, đọc dấu.
- **Các bước:**
  1. Đổi đơn vị của đề về đơn vị của biến: "9,000 sản phẩm" khi $x$ tính bằng nghìn thì $x = 9$; "năm 2022" khi $t$ tính từ năm 2010 thì $t = 2022 - 2010 = 12$.
  2. Tính $f'(x)$.
  3. Thay $x = c$ vào $f'(x)$ (không thay vào $f(x)$).
  4. Ghi đơn vị và kết luận: dương thì tăng, âm thì giảm.
  5. Nếu đề hỏi "thay đổi thực tế trong đơn vị thứ $k+1$" thì tính $f(k+1) - f(k)$.
:::

::: vi_du
**Ví dụ 1 (rất dễ).** Cho $f(x) = 5x - 2$. Tính $f'(x)$ theo định nghĩa.

$f(x+h) = 5(x+h) - 2 = 5x + 5h - 2$.

$f(x+h) - f(x) = (5x + 5h - 2) - (5x - 2) = 5h$.

$\dfrac{f(x+h) - f(x)}{h} = \dfrac{5h}{h} = 5$. Cho $h \to 0$ vẫn là $5$. Vậy $f'(x) = 5$, đúng bằng độ dốc của đường thẳng.

**Ví dụ 2.** Cho $f(x) = 3x^2$. Tính $f'(x)$ theo định nghĩa rồi tính $f'(2)$.

$f(x+h) = 3(x+h)^2 = 3(x^2 + 2xh + h^2) = 3x^2 + 6xh + 3h^2$.

$f(x+h) - f(x) = 3x^2 + 6xh + 3h^2 - 3x^2 = 6xh + 3h^2$.

$\dfrac{6xh + 3h^2}{h} = 6x + 3h$. Cho $h \to 0$: $f'(x) = 6x$. Thay $x = 2$: $f'(2) = 6 \cdot 2 = 12$.

**Ví dụ 3.** Doanh thu $R(x) = 100x - x^2$ (nghìn đô la, $x$ trăm sản phẩm). Tại 6,000 sản phẩm doanh thu tăng hay giảm?

$6{,}000$ sản phẩm là $x = 60$ (vì $x$ tính bằng trăm). $R'(x) = 100 - 2x$. $R'(60) = 100 - 120 = -20$. Vì $-20 < 0$ nên doanh thu đang giảm (khoảng 20 nghìn đô la mỗi trăm sản phẩm).
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 2.1.a (4 câu)

:::: cau Câu 10 · Ví dụ 1, Bài 2 · 📖 Ví dụ bài giảng
Lợi nhuận của một công ty khi sản xuất và tiêu thụ $x$ nghìn đơn vị một loại sản phẩm là: $P(x) = -400x^2 + 6{,}800x - 12{,}000$ đô-la.

a) Tính tốc độ thay đổi của lợi nhuận theo mức sản xuất $x$.

b) Lợi nhuận đang tăng hay giảm tại mức sản xuất 9,000 đơn vị sản phẩm?

::: giai
**Kết quả:** a) $P'(x) = -800x + 6{,}800$ đô-la mỗi nghìn đơn vị sản phẩm. b) $P'(9) = -400 < 0$: lợi nhuận đang giảm.

**Cách giải từng bước:**

**a)** Tốc độ thay đổi của lợi nhuận là đạo hàm $P'(x)$. Tính theo định nghĩa:

1. Tính $P(x+h)$: thay $x$ bằng $x+h$.

$$
\begin{aligned}
P(x+h) &= -400(x+h)^2 + 6{,}800(x+h) - 12{,}000 \\
&= -400(x^2 + 2xh + h^2) + 6{,}800x + 6{,}800h - 12{,}000 \\
&= -400x^2 - 800xh - 400h^2 + 6{,}800x + 6{,}800h - 12{,}000
\end{aligned}
$$

2. Trừ $P(x) = -400x^2 + 6{,}800x - 12{,}000$: các số hạng $-400x^2$, $6{,}800x$, $-12{,}000$ triệt tiêu, còn

$$
P(x+h) - P(x) = -800xh - 400h^2 + 6{,}800h
$$

3. Chia cho $h$ (mỗi số hạng đều có $h$):

$$
\frac{P(x+h) - P(x)}{h} = -800x - 400h + 6{,}800
$$

4. Cho $h \to 0$: số hạng $-400h$ về 0, được $P'(x) = -800x + 6{,}800$.

(Cách nhanh bằng quy tắc lũy thừa: $(-400x^2)' = -400 \cdot 2x = -800x$; $(6{,}800x)' = 6{,}800$; $(-12{,}000)' = 0$. Cùng kết quả.)

**b)** 1. Đổi đơn vị: $x$ tính bằng nghìn, nên 9,000 đơn vị là $x = 9$.

2. Thay số: $P'(9) = -800 \cdot 9 + 6{,}800 = -7{,}200 + 6{,}800 = -400$.

3. Vì $P'(9) = -400 < 0$ nên lợi nhuận **đang giảm** tại mức 9,000 sản phẩm (giảm khoảng 400 đô la khi sản xuất thêm một nghìn sản phẩm).

![Lợi nhuận và tiếp tuyến tại x = 9](../hinh/b02-loi-nhuan.png)

*Nhìn vào đâu: đỉnh của đường lợi nhuận ở $x = 8.5$. Điểm $x = 9$ nằm ngay bên phải đỉnh, tiếp tuyến màu đỏ đi xuống (độ dốc $-400$), nên lợi nhuận đang giảm dù vẫn còn rất cao.*

**Lỗi dễ mắc:** thay $x = 9{,}000$ thay vì $x = 9$; khai triển $(x+h)^2$ thiếu $2xh$; thấy điểm $x = 9$ gần đỉnh rồi kết luận "lợi nhuận lớn nhất" (đỉnh thật ở $x = 8.5$, và đề hỏi tăng hay giảm, chỉ cần dấu của $P'(9)$).
:::
::::

:::: cau Câu 12 · Ví dụ 3, Bài 2 · 📖 Ví dụ bài giảng
Ước tính rằng $x$ tháng sau kể từ thời điểm hiện tại, tổng dân số ở một địa phương là: $P(x) = x^2 + 20x + 8{,}000$ người.

a) Tính tốc độ thay đổi dân số theo thời gian ở tháng thứ 15?

b) Thay đổi dân số thực tế trong tháng thứ 16 là bao nhiêu?

::: giai
**Kết quả:** a) $P'(15) = 50$ người/tháng. b) $P(16) - P(15) = 51$ người.

**Cách giải từng bước:**

**a)** 1. Tốc độ thay đổi dân số là đạo hàm: $P'(x) = 2x + 20$ (vì $(x^2)' = 2x$, $(20x)' = 20$, $(8{,}000)' = 0$).

2. Thay $x = 15$: $P'(15) = 2 \cdot 15 + 20 = 30 + 20 = 50$ người/tháng.

**b)** 1. Tháng thứ 16 là khoảng từ $x = 15$ đến $x = 16$, nên thay đổi thực tế là $P(16) - P(15)$.

2. $P(16) = 16^2 + 20 \cdot 16 + 8{,}000 = 256 + 320 + 8{,}000 = 8{,}576$.

3. $P(15) = 15^2 + 20 \cdot 15 + 8{,}000 = 225 + 300 + 8{,}000 = 8{,}525$.

4. $P(16) - P(15) = 8{,}576 - 8{,}525 = 51$ người.

Nhận xét (bổ sung): tốc độ $P'(15) = 50$ gần bằng thay đổi thực tế 51 người. Đạo hàm là một cách ước lượng nhanh thay đổi thực tế.

![Tốc độ tại tháng 15 so với thay đổi thực tế](../hinh/b02-dan-so-thang.png)

*Nhìn vào đâu: đoạn xanh lá thẳng đứng là thay đổi thực tế 51 người từ $x=15$ đến $x=16$. Dấu x đỏ là chỗ tiếp tuyến chỉ tới (tăng 50). Hai số chênh nhau rất ít vì đường cong gần như thẳng trong một tháng.*

**Lỗi dễ mắc:** câu b) lấy $P'(16) = 52$ hoặc chỉ ghi $P(16) = 8{,}576$; câu a) tính $P(15)$ (dân số) thay vì $P'(15)$ (tốc độ).
:::
::::

:::: cau Câu 245 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Dân số của một tỉnh ở thời điểm $t$ năm sau kể từ năm 2010 là $P(t) = \dfrac{30t+8}{t+4}$ triệu người. Tốc độ tăng dân số của tỉnh vào thời điểm cuối năm 2022 gần nhất với giá trị nào sau đây?

::: pa
- A. 0.61 triệu người/năm
- B. 0.44 triệu người/năm
- C. 1.20 triệu người/năm
- D. 0.29 triệu người/năm
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Tốc độ tăng dân số là đạo hàm $P'(t)$. Cuối năm 2022 ứng với $t = 2022 - 2010 = 12$.
2. $P(t)$ là một phân số có biến ở cả tử và mẫu, nên dùng **quy tắc thương** (học kỹ ở Dạng 2.2.b):

$$
\left(\frac{f}{g}\right)' = \frac{f' \cdot g - f \cdot g'}{g^2}
$$

với $f = 30t + 8$ nên $f' = 30$; $g = t + 4$ nên $g' = 1$.

3. Thay vào:

$$
P'(t) = \frac{30(t+4) - (30t+8) \cdot 1}{(t+4)^2} = \frac{30t + 120 - 30t - 8}{(t+4)^2} = \frac{112}{(t+4)^2}
$$

4. Thay $t = 12$: $t + 4 = 16$, $16^2 = 256$, nên $P'(12) = \dfrac{112}{256} = 0.4375 \approx 0.44$ triệu người/năm.

![Dân số tỉnh và tiếp tuyến tại t = 12](../hinh/b02-dan-so-tinh.png)

*Nhìn vào đâu: đường dân số đi lên nhưng thoải dần (gần tới mức 30 triệu). Tại $t = 12$ tiếp tuyến chỉ còn độ dốc khoảng 0.44: mỗi năm dân số tăng chừng 0.44 triệu người.*

**Vì sao các phương án khác sai:**
- A. 0.61: lớn hơn $0.4375$; ứng với thay $t$ nhỏ hơn 12 (ví dụ $t = 9$ cho $\frac{112}{169} \approx 0.66$, gần đó), tức là tính sai năm.
- C. 1.20: không khớp phép tính đúng nào; kiểm tra lại thấy $P'(12)$ chỉ khoảng 0.44.
- D. 0.29: nhỏ hơn đáp án; ứng với thay $t$ lớn hơn (ví dụ $t = 16$ cho $\frac{112}{400} = 0.28$), tức là tính sai năm.

**Lỗi dễ mắc:** quên bình phương mẫu số $(t+4)^2$; đổi dấu khi bỏ ngoặc $-(30t+8) = -30t - 8$; lấy $t = 2022$ hoặc $t = 13$.
:::
::::

:::: cau Câu 285 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Dân số của một địa phương ở thời điểm $t$ năm sau kể từ năm 2015 được mô hình hóa bởi hàm $P(t) = \dfrac{26t+10}{t+5}$ (triệu người). Tốc độ tăng dân số của địa phương đó vào thời điểm cuối năm 2025 gần nhất với giá trị nào sau đây?

::: pa
- A. 1.12 triệu người/năm
- B. 0.53 triệu người/năm
- C. 1.51 triệu người/năm
- D. 0.48 triệu người/năm
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Cuối năm 2025 ứng với $t = 2025 - 2015 = 10$. Tốc độ tăng dân số là $P'(t)$.
2. Quy tắc thương với $f = 26t + 10$ ($f' = 26$), $g = t + 5$ ($g' = 1$):

$$
P'(t) = \frac{26(t+5) - (26t+10) \cdot 1}{(t+5)^2} = \frac{26t + 130 - 26t - 10}{(t+5)^2} = \frac{120}{(t+5)^2}
$$

3. Thay $t = 10$: $(10+5)^2 = 15^2 = 225$, nên $P'(10) = \dfrac{120}{225} \approx 0.5333 \approx 0.53$ triệu người/năm.

**Vì sao các phương án khác sai:**
- A. 1.12 và C. 1.51: lớn hơn hai lần đáp án; không khớp $\frac{120}{225}$, thường do thay sai $t$ (với $t = 5$ được $\frac{120}{100} = 1.2$) hoặc tính sai tử số.
- D. 0.48: gần 0.53 nên dễ chọn nếu làm tròn ẩu hoặc dùng sai $t$ (với $t = 11$ được $\frac{120}{256} \approx 0.47$). Phải tính đúng $\frac{120}{225} = 0.533$.

**Lỗi dễ mắc:** quên bình phương $(t+5)^2$ (ra $\frac{120}{15} = 8$, không có trong phương án); lấy $t = 2025$; đổi dấu sai khi bỏ ngoặc.
:::
::::

### Lỗi hay gặp

- Tính sai $t$: đề "kể từ năm 2014, cuối năm 2021" thì $t = 2021 - 2014 = 7$ (theo cách ngân hàng dùng ở câu 245, 285).
- Quy tắc thương: tử là (đạo hàm tử)$\cdot$(mẫu) $-$ (tử)$\cdot$(đạo hàm mẫu), đúng thứ tự; mẫu phải **bình phương**.
- Nhầm "tốc độ thay đổi" (đạo hàm $P'(t_0)$) với "thay đổi thực tế" ($P(n) - P(n - 1)$).

::: luyen Luyện thêm dạng 2.1.a (bài biên soạn)
**Câu L-2.1.a.1.** Dân số một tỉnh $t$ năm sau kể từ năm 2014 là $P(t) = \dfrac{20t + 6}{t + 3}$ (triệu người). Tốc độ tăng dân số vào cuối năm 2021 gần nhất với:

- A. $0{,}54$ triệu người/năm
- B. $0{,}45$ triệu người/năm
- C. $5{,}4$ triệu người/năm
- D. $-0{,}54$ triệu người/năm

**Đáp án:** A.

1. $t = 2021 - 2014 = 7$.
2. Quy tắc thương: $P'(t) = \dfrac{20(t + 3) - (20t + 6) \cdot 1}{(t + 3)^2} = \dfrac{20t + 60 - 20t - 6}{(t + 3)^2} = \dfrac{54}{(t + 3)^2}$.
3. $P'(7) = \dfrac{54}{10^2} = \dfrac{54}{100} = 0{,}54$ triệu người/năm.

Nhiễu: B là thay $t = 8$ ($\frac{54}{121}$); C là quên bình phương mẫu ($\frac{54}{10}$); D là đảo thứ tự hai số hạng trên tử.
:::

## Dạng 2.1.b. Tốc độ thay đổi tương đối và tốc độ thay đổi phần trăm

*(thuộc chủ đề 2.1)*

::: kien_thuc
**Vì sao cần "tương đối"?** Cùng tăng 500 người mỗi năm, nhưng ý nghĩa rất khác (ví dụ trong bài giảng):
- Thành phố 5 triệu dân: $\dfrac{500}{5{,}000{,}000} = 0.0001$, tức chỉ $0.01\%$, không đáng kể.
- Thị trấn 2,000 dân: $\dfrac{500}{2{,}000} = 0.25$, tức $25\%$, tác động rất lớn.

Vậy ta so tốc độ thay đổi $Q'(x)$ với chính quy mô $Q(x)$ hiện có.

- **Tốc độ thay đổi tương đối** $= \dfrac{Q'(x)}{Q(x)}$: một số thập phân hoặc phân số, **không** nhân 100.
- **Tốc độ thay đổi phần trăm** $= 100 \cdot \dfrac{Q'(x)}{Q(x)}$: đơn vị là "% mỗi đơn vị của $x$" (ví dụ % mỗi năm).

**Nhắc lại phần trăm** (Bài 0, mục 0.2): $0.04 = \dfrac{4}{100} = 4\%$. Nhân với 100 là đổi số thập phân sang phần trăm.

**Đạo hàm của $\dfrac{1}{x}$** (cần cho câu 116): viết $\dfrac{2}{x} = 2x^{-1}$ (Bài 0, mục 0.3), rồi dùng quy tắc lũy thừa: $(2x^{-1})' = 2 \cdot (-1) x^{-2} = -\dfrac{2}{x^2}$. Chú ý dấu trừ.
:::

::: cong_thuc
$$
\text{Tốc độ thay đổi tương đối} = \frac{Q'(x)}{Q(x)}
$$

$$
\text{Tốc độ thay đổi phần trăm} = 100\,\frac{Q'(x)}{Q(x)}
$$

$Q'(x)$: tốc độ thay đổi (đạo hàm). $Q(x)$: giá trị của đại lượng tại thời điểm đó. Phải tính **cả hai** tại cùng một $x$.
:::

::: nhan_dien
- **Từ khóa:** "tốc độ thay đổi tương đối" (chia, không nhân 100), "tốc độ thay đổi phần trăm" (chia rồi nhân 100).
- **Đề yêu cầu:** một con số, đơn vị % mỗi năm (hoặc không có đơn vị nếu là tương đối).
- **Các bước:**
  1. Đổi năm sang biến: $x = \text{năm hỏi} - \text{năm gốc}$.
  2. Tính $Q'(x)$, thay số được $Q'(c)$.
  3. Thay số vào hàm gốc được $Q(c)$.
  4. Lập tỉ số $\dfrac{Q'(c)}{Q(c)}$; nếu hỏi phần trăm thì nhân thêm 100.
:::

::: vi_du
**Ví dụ 1 (rất dễ).** Doanh thu hiện là 200 triệu và đang tăng với tốc độ 10 triệu mỗi năm. Tốc độ thay đổi tương đối là $\dfrac{10}{200} = 0.05$; tốc độ thay đổi phần trăm là $100 \cdot 0.05 = 5\%$ mỗi năm.

**Ví dụ 2.** Cho $Q(x) = x^2 + 6$. Tính tốc độ thay đổi phần trăm tại $x = 2$.

$Q'(x) = 2x$, nên $Q'(2) = 4$. $Q(2) = 2^2 + 6 = 4 + 6 = 10$. Tốc độ phần trăm $= 100 \cdot \dfrac{4}{10} = 40\%$ mỗi đơn vị $x$.

**Ví dụ 3.** Cho $f(x) = x + \dfrac{4}{x}$. Tính tốc độ thay đổi tương đối tại $x = 1$.

$f(x) = x + 4x^{-1}$, nên $f'(x) = 1 - 4x^{-2} = 1 - \dfrac{4}{x^2}$. $f'(1) = 1 - 4 = -3$; $f(1) = 1 + 4 = 5$. Tương đối $= \dfrac{-3}{5} = -0.6$.
:::

![GDP và tốc độ thay đổi phần trăm](../hinh/b02-gdp-phan-tram.png)

*Nhìn vào đâu: bên trái, GDP $N(t)$ tăng và tiếp tuyến tại $t = 10$ có độ dốc 25 (tỷ đô la mỗi năm). Bên phải, tốc độ phần trăm $100\,N'(t)/N(t)$ lại giảm dần: GDP càng lớn thì cùng mức tăng tuyệt đối chiếm tỉ lệ càng nhỏ. Tại $t = 10$ là khoảng 9.77% mỗi năm.*

### Giải toàn bộ câu ngân hàng thuộc dạng 2.1.b (4 câu)

:::: cau Câu 13 · Ví dụ 4, Bài 2 · 📖 Ví dụ bài giảng
Tổng sản phẩm trong nước (GDP) của một quốc gia $t$ năm sau kể từ năm 2000 là $N(t) = t^2 + 5t + 106$ tỷ đô la.

a) Tính tốc độ thay đổi của GDP theo thời gian vào năm 2010.

b) Tính tốc độ thay đổi phần trăm của GDP theo thời gian vào năm 2010.

::: giai
**Kết quả:** a) $N'(10) = 25$ tỷ đô-la mỗi năm. b) khoảng $9.77$ (% mỗi năm).

**Cách giải từng bước:**

**a)** 1. Tốc độ thay đổi của GDP là đạo hàm: $N'(t) = 2t + 5$.

2. Năm 2010 ứng với $t = 2010 - 2000 = 10$.

3. $N'(10) = 2 \cdot 10 + 5 = 25$ tỷ đô la mỗi năm.

**b)** 1. Tính giá trị GDP năm 2010: $N(10) = 10^2 + 5 \cdot 10 + 106 = 100 + 50 + 106 = 256$.

2. Tốc độ thay đổi phần trăm:

$$
100\,\frac{N'(10)}{N(10)} = 100 \cdot \frac{25}{256} = \frac{2500}{256} = 9.765625 \approx 9.77 \ (\%\text{/năm})
$$

Kết luận (bổ sung): năm 2010 GDP tăng khoảng 25 tỷ đô la mỗi năm, tương đương khoảng 9.77% mỗi năm.

**Lỗi dễ mắc:** lấy $t = 2010$; quên nhân 100 (ra $0.0977$, đó là tốc độ **tương đối**); chia ngược $\frac{N(10)}{N'(10)}$.
:::
::::

:::: cau Câu 116 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Tốc độ thay đổi tương đối của $f(x) = x + \dfrac{2}{x}$ theo $x$ tại $x = 1$ là:

::: pa
- A. $1$
- B. $\dfrac{1}{2}$
- C. $\dfrac{1}{3}$
- D. $-\dfrac{1}{3}$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. Tốc độ thay đổi tương đối $= \dfrac{f'(x)}{f(x)}$ (không nhân 100).
2. Viết lại $f(x) = x + 2x^{-1}$. Đạo hàm: $f'(x) = 1 + 2 \cdot (-1)x^{-2} = 1 - 2x^{-2} = 1 - \dfrac{2}{x^2}$.
3. Thay $x = 1$: $f'(1) = 1 - \dfrac{2}{1} = 1 - 2 = -1$; $f(1) = 1 + \dfrac{2}{1} = 3$.
4. Tốc độ tương đối $= \dfrac{f'(1)}{f(1)} = \dfrac{-1}{3} = -\dfrac{1}{3}$.

**Vì sao các phương án khác sai:**
- A. $1$: quên dấu trừ khi đạo hàm $\frac{2}{x}$ (lấy $f'(1) = 1 + 2 = 3$) rồi $\frac{3}{3} = 1$.
- B. $\frac{1}{2}$: không ứng với phép tính đúng nào.
- C. $\frac{1}{3}$: đúng độ lớn nhưng mất dấu trừ của $f'(1) = -1$.

**Lỗi dễ mắc:** viết $(x^{-1})' = x^{-2}$ (thiếu hệ số $-1$); chia cho $1$ thay vì chia cho $f(1) = 3$; nhân thêm 100 (đề hỏi tương đối, không phải phần trăm).
:::
::::

:::: cau Câu 125 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Theo hồ sơ, $x$ năm sau kể từ năm 2020, mức thuế tài sản trung bình của mỗi căn hộ 4 phòng ngủ ở vùng ngoại ô của một thành phố lớn là $T(x) = 3x^2 + 40x + 1{,}800$ đô-la. Tốc độ thay đổi phần trăm của mức thuế tài sản trung bình vào năm 2030 là:

::: pa
- A. 4% mỗi năm
- B. 2% mỗi năm
- C. 5% mỗi năm
- D. 1% mỗi năm
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. Năm 2030 ứng với $x = 2030 - 2020 = 10$.
2. Đạo hàm: $T'(x) = 3 \cdot 2x + 40 = 6x + 40$. Thay số: $T'(10) = 60 + 40 = 100$.
3. Giá trị: $T(10) = 3 \cdot 10^2 + 40 \cdot 10 + 1{,}800 = 300 + 400 + 1{,}800 = 2{,}500$.
4. Tốc độ phần trăm:

$$
100\,\frac{T'(10)}{T(10)} = 100 \cdot \frac{100}{2500} = \frac{10000}{2500} = 4 \ (\%\text{ mỗi năm})
$$

**Vì sao các phương án khác sai:**
- B. 2%: ra khoảng 2 nếu quên số hạng $6x$ trong đạo hàm ($T' = 40$, $100 \cdot \frac{40}{2500} = 1.6$) hoặc đạo hàm $3x^2$ thành $3x$ ($T'(10) = 70$, được 2.8).
- C. 5%: ra gần 5 nếu tính thiếu $T(10)$, ví dụ bỏ số hạng $40x$ ($T(10) = 2{,}100$, $100 \cdot \frac{100}{2100} \approx 4.76$).
- D. 1%: không ứng với phép tính đúng nào.

**Lỗi dễ mắc:** dùng $x = 2030$; quên nhân 100 (ra $0.04$); chia cho $T'(10)$ thay vì $T(10)$.
:::
::::

:::: cau Câu 279 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Theo hồ sơ, $x$ năm sau kể từ năm 2020, mức thuế tài sản trung bình của mỗi căn hộ 4 phòng ngủ ở vùng ngoại ô của một thành phố lớn là $T(x) = 3x^2 + 40x + 1{,}800$ đô-la. Tốc độ thay đổi phần trăm của mức thuế tài sản trung bình vào năm 2030 là:

::: pa
- A. 4 mỗi năm
- B. 2 mỗi năm
- C. 5 mỗi năm
- D. 1 mỗi năm
:::

::: giai
**Đáp án: A.**

Câu này giống hệt câu 125, chỉ khác phương án viết thiếu dấu % (hệ thống ghi "4 mỗi năm", hiểu là 4% mỗi năm).

**Cách giải từng bước:**
1. $x = 2030 - 2020 = 10$.
2. $T'(x) = 6x + 40$, nên $T'(10) = 60 + 40 = 100$.
3. $T(10) = 300 + 400 + 1{,}800 = 2{,}500$.
4. $100 \cdot \dfrac{100}{2500} = 4$, tức 4% mỗi năm.

**Vì sao các phương án khác sai:**
- B. 2: quên $6x$ trong đạo hàm (ra 1.6) hoặc đạo hàm $3x^2$ thành $3x$ (ra 2.8).
- C. 5: tính thiếu $T(10)$ (bỏ $40x$ được $2{,}100$, ra 4.76).
- D. 1: không ứng với phép tính đúng nào.

**Lỗi dễ mắc:** quên nhân 100; dùng $x = 2030$.
:::
::::

### Lỗi hay gặp

- Tốc độ thay đổi tương đối là $\dfrac{f'(x_0)}{f(x_0)}$: chia cho $f$ **tại cùng điểm** $x_0$, không chia cho $f(0)$.
- Quên nhân 100 khi đề hỏi phần trăm, hoặc nhân 100 khi đề chỉ hỏi "tương đối".
- Tính $f(x_0)$ sót số hạng hằng số (như $+650$).

::: luyen Luyện thêm dạng 2.1.b (bài biên soạn)
**Câu L-2.1.b.1.** Mức thuế trung bình $x$ năm sau kể từ năm 2020 là $T(x) = 1{,}5x^2 + 20x + 650$ (đô la). Tốc độ thay đổi phần trăm của mức thuế vào năm 2030 là:

- A. $0{,}05$% mỗi năm
- B. $7{,}7$% mỗi năm
- C. $5$% mỗi năm
- D. $50$% mỗi năm

**Đáp án:** C.

1. $x = 2030 - 2020 = 10$. Đạo hàm: $T'(x) = 3x + 20$, nên $T'(10) = 30 + 20 = 50$.
2. $T(10) = 1{,}5 \cdot 100 + 200 + 650 = 150 + 200 + 650 = 1000$.
3. Phần trăm: $100 \cdot \dfrac{T'(10)}{T(10)} = 100 \cdot \dfrac{50}{1000} = 5$% mỗi năm.

Nhiễu: A là quên nhân 100 nhưng vẫn ghi %; B là chia cho $T(0) = 650$; D là lấy tốc độ tuyệt đối 50 đô la/năm ghi thành %.
:::

## Dạng 2.2.a. Quy tắc lũy thừa và quy tắc tổng

*(thuộc chủ đề 2.2)*

::: kien_thuc
Tính đạo hàm bằng định nghĩa rất dài. Bài giảng cho các quy tắc để tính nhanh.

**1. Hằng số có đạo hàm bằng 0.** Ví dụ $(7)' = 0$, $(-12{,}000)' = 0$. Lý do: hằng số không thay đổi, tốc độ thay đổi bằng 0.

**2. Quy tắc lũy thừa:** $(x^n)' = n x^{n-1}$, đúng với **mọi số thực** $n$ (nguyên, âm, phân số). Cách nhớ: "đem số mũ xuống nhân phía trước, rồi số mũ trừ đi 1".
- $(x^3)' = 3x^2$; $(x)' = (x^1)' = 1 \cdot x^0 = 1$.
- $(x^{-7})' = -7x^{-8}$ (vì $-7 - 1 = -8$, **không phải** $-6$).
- $(x^{1/2})' = \dfrac{1}{2}x^{-1/2}$ (vì $\dfrac{1}{2} - 1 = -\dfrac{1}{2}$).

**3. Hằng số nhân giữ nguyên:** $(c\,f(x))' = c\,f'(x)$. Ví dụ $(5x^4)' = 5 \cdot 4x^3 = 20x^3$.

**4. Quy tắc tổng:** đạo hàm của tổng bằng tổng các đạo hàm, làm từng số hạng một. Hiệu cũng vậy.

**Trước khi đạo hàm, phải đổi căn và phân số về lũy thừa** (Bài 0, mục 0.3):

$$
\sqrt{x} = x^{1/2}, \qquad \frac{1}{x} = x^{-1}, \qquad \frac{1}{x^2} = x^{-2}, \qquad \frac{1}{\sqrt{x}} = x^{-1/2}
$$

Sau khi đạo hàm có thể đổi ngược lại: $x^{-1/2} = \dfrac{1}{\sqrt{x}}$, $x^{-2} = \dfrac{1}{x^2}$, $x^{-3/2} = \dfrac{1}{x\sqrt{x}}$.
:::

::: cong_thuc
$$
\frac{d}{dx}(c) = 0 \qquad \frac{d}{dx}\left(x^n\right) = n\,x^{n-1}
$$

$$
\frac{d}{dx}\big[c\,f(x)\big] = c\,\frac{d}{dx}\big[f(x)\big] \qquad \frac{d}{dx}\big[f(x) + g(x)\big] = \frac{d}{dx}\big[f(x)\big] + \frac{d}{dx}\big[g(x)\big]
$$

Ba đạo hàm hay gặp nên thuộc luôn:

$$
\left(\sqrt{x}\right)' = \frac{1}{2\sqrt{x}} \qquad \left(\frac{1}{x}\right)' = -\frac{1}{x^2} \qquad (x)' = 1
$$
:::

::: nhan_dien
- **Dấu hiệu:** hàm là tổng/hiệu của các số hạng dạng $c\,x^n$, có thể có căn hoặc phân số $\frac{c}{x^k}$, **không** có tích hai biểu thức chứa $x$, không có phân số với tổng ở mẫu.
- **Các bước:**
  1. Đổi mọi căn, phân số sang dạng $c\,x^n$.
  2. Đạo hàm từng số hạng: hệ số nhân với số mũ, số mũ trừ 1.
  3. Hằng số bỏ đi (đạo hàm bằng 0).
  4. Nếu phương án viết bằng căn/phân số thì đổi ngược lại để so.
:::

::: vi_du
**Ví dụ 1 (rất dễ).** $f(x) = 4x^3 - 2x + 9$. Đạo hàm từng số hạng: $(4x^3)' = 4 \cdot 3x^2 = 12x^2$; $(-2x)' = -2$; $(9)' = 0$. Vậy $f'(x) = 12x^2 - 2$.

**Ví dụ 2.** $g(x) = \dfrac{3}{x^2}$. Đổi: $g(x) = 3x^{-2}$. Đạo hàm: $3 \cdot (-2)x^{-3} = -6x^{-3} = -\dfrac{6}{x^3}$.

**Ví dụ 3.** $h(x) = 6\sqrt{x}$. Đổi: $h(x) = 6x^{1/2}$. Đạo hàm: $6 \cdot \dfrac{1}{2} x^{-1/2} = 3x^{-1/2} = \dfrac{3}{\sqrt{x}}$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 2.2.a (2 câu)

:::: cau Câu 11 · Ví dụ 2, Bài 2 · 📖 Ví dụ bài giảng
Tính đạo hàm của các hàm số:

a) $f(x) = -\dfrac{7}{\sqrt{x}}$

b) $g(x) = 2x^5 - 3x^{-7} + 3$

::: giai
**Kết quả:** a) $f'(x) = \dfrac{7}{2}x^{-3/2}$. b) $g'(x) = 10x^4 + 21x^{-8}$.

**Cách giải từng bước:**

**a)** 1. Đổi dạng: $\sqrt{x} = x^{1/2}$, nên $\dfrac{1}{\sqrt{x}} = x^{-1/2}$ và $f(x) = -7x^{-1/2}$.

2. Quy tắc lũy thừa: số mũ $-\dfrac{1}{2}$ đem xuống, số mũ mới là $-\dfrac{1}{2} - 1 = -\dfrac{3}{2}$:

$$
f'(x) = -7 \cdot \left(-\frac{1}{2}\right) x^{-3/2} = \frac{7}{2}x^{-3/2}
$$

3. (Viết cách khác: $\dfrac{7}{2x\sqrt{x}}$, vì $x^{3/2} = x \cdot x^{1/2} = x\sqrt{x}$.)

**b)** 1. Đạo hàm từng số hạng:

$$
g'(x) = 2\,(x^5)' + (-3)\,(x^{-7})' + (3)' = 2(5x^4) + (-3)(-7x^{-8}) + 0
$$

2. Nhân: $2 \cdot 5x^4 = 10x^4$; $(-3)(-7) = 21$ (âm nhân âm ra dương), nên được $21x^{-8}$.

3. $g'(x) = 10x^4 + 21x^{-8}$.

**Lỗi dễ mắc:** $(x^{-7})' = -7x^{-6}$ (sai: $-7 - 1 = -8$); quên đổi dấu $(-3)(-7) = +21$; viết $(x^{-1/2})' = -\frac{1}{2}x^{1/2}$ (cộng 1 vào số mũ thay vì trừ 1).
:::
::::

:::: cau Câu 112 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Hàm nào sau đây là đạo hàm của hàm số $y = x^3 - \sqrt{x} + \dfrac{1}{x}$?

::: pa
- A. $y' = 3x^2 - \dfrac{1}{2\sqrt{x}} - \dfrac{1}{x^2}$
- B. $y' = 3x^2 - \dfrac{1}{\sqrt{x}} + \dfrac{1}{x^2}$
- C. $y' = x^2 - \dfrac{1}{2\sqrt{x}} - \dfrac{1}{x^2}$
- D. $y' = 3x^2 + \dfrac{1}{2\sqrt{x}} - \dfrac{1}{x^2}$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. Đổi dạng: $y = x^3 - x^{1/2} + x^{-1}$.
2. $(x^3)' = 3x^2$.
3. $(x^{1/2})' = \dfrac{1}{2}x^{-1/2} = \dfrac{1}{2\sqrt{x}}$, nên $(-x^{1/2})' = -\dfrac{1}{2\sqrt{x}}$.
4. $(x^{-1})' = -1 \cdot x^{-2} = -\dfrac{1}{x^2}$.
5. Cộng lại: $y' = 3x^2 - \dfrac{1}{2\sqrt{x}} - \dfrac{1}{x^2}$.

**Vì sao các phương án khác sai:**
- B. Sai hai chỗ: thiếu số 2 ở mẫu $\frac{1}{2\sqrt{x}}$ và sai dấu $+\frac{1}{x^2}$ (quên dấu trừ khi đạo hàm $\frac{1}{x}$).
- C. Quên hệ số 3 khi đạo hàm $x^3$ (chỉ hạ số mũ mà không nhân).
- D. Sai dấu số hạng căn: $-\sqrt{x}$ có đạo hàm $-\frac{1}{2\sqrt{x}}$, không phải $+$.

**Lỗi dễ mắc:** nhớ nhầm $(\sqrt{x})' = \frac{1}{\sqrt{x}}$; quên $(\frac{1}{x})'$ mang dấu âm.
:::
::::

### Lỗi hay gặp

- Không đổi căn và phân số thành lũy thừa trước: $\sqrt{x} = x^{1/2}$, $\dfrac{1}{x} = x^{-1}$, $\dfrac{5}{x} = 5x^{-1}$.
- Mũ âm trừ 1 thành **âm hơn**: $x^{-1} \to -x^{-2}$, không phải $x^{0}$.
- Quên hạ số mũ xuống nhân với hệ số, hoặc quên giảm số mũ đi 1. Hằng số có đạo hàm bằng 0.

::: luyen Luyện thêm dạng 2.2.a (bài biên soạn)
**Câu L-2.2.a.1.** Đạo hàm của $y = 2x^4 - 3\sqrt{x} + \dfrac{5}{x}$ là:

- A. $y' = 8x^3 - \dfrac{3}{\sqrt{x}} + \dfrac{5}{x^2}$
- B. $y' = 8x^3 - \dfrac{3}{2\sqrt{x}} - \dfrac{5}{x^2}$
- C. $y' = 8x^4 - \dfrac{3}{2\sqrt{x}} - \dfrac{5}{x^2}$
- D. $y' = 8x^3 + \dfrac{3}{2\sqrt{x}} + \dfrac{5}{x^2}$

**Đáp án:** B.

1. Viết lại: $y = 2x^4 - 3x^{1/2} + 5x^{-1}$.
2. Đạo hàm từng số hạng: $(2x^4)' = 8x^3$; $(3x^{1/2})' = \dfrac{3}{2}x^{-1/2} = \dfrac{3}{2\sqrt{x}}$; $(5x^{-1})' = -5x^{-2} = -\dfrac{5}{x^2}$.
3. Ghép lại: $y' = 8x^3 - \dfrac{3}{2\sqrt{x}} - \dfrac{5}{x^2}$.

Nhiễu: A quên hệ số $\frac{1}{2}$ của căn và sai dấu số hạng cuối; C quên giảm mũ của $x^4$; D sai dấu cả hai số hạng sau.
:::

## Dạng 2.2.b. Quy tắc tích và quy tắc thương

*(thuộc chủ đề 2.2)*

::: kien_thuc
**1. Đạo hàm của tích KHÔNG bằng tích các đạo hàm.** Thử: $x \cdot x = x^2$ có đạo hàm $2x$; nhưng $(x)' \cdot (x)' = 1 \cdot 1 = 1$. Khác nhau. Phải dùng quy tắc tích:

$$
(f \cdot g)' = f' \cdot g + f \cdot g'
$$

Cách nhớ: "đạo hàm cái đầu nhân cái sau, cộng cái đầu nhân đạo hàm cái sau". Kiểm tra: $(x \cdot x)' = 1 \cdot x + x \cdot 1 = 2x$. Đúng.

**2. Quy tắc thương** (khi $g(x) \neq 0$):

$$
\left(\frac{f}{g}\right)' = \frac{f' \cdot g - f \cdot g'}{g^2}
$$

Cách nhớ: "đạo hàm tử nhân mẫu, **trừ** tử nhân đạo hàm mẫu, tất cả chia **mẫu bình phương**". Thứ tự ở tử rất quan trọng: đảo thứ tự là đổi dấu cả kết quả.

**3. Trường hợp đặc biệt hay gặp:**
- Tử là hằng số $K$: $\left(\dfrac{K}{g}\right)' = \dfrac{0 \cdot g - K g'}{g^2} = -\dfrac{K g'}{g^2}$.
- Tử và mẫu đều bậc nhất: $\left(\dfrac{at + b}{t + c}\right)' = \dfrac{a(t+c) - (at+b)}{(t+c)^2} = \dfrac{ac - b}{(t+c)^2}$ (số $at$ triệt tiêu).

**4. Doanh thu = lượng bán × giá:** $R(t) = x(t) \cdot p(t)$. Khi cả lượng và giá cùng thay đổi theo thời gian, tốc độ thay đổi doanh thu dùng quy tắc tích.

**Nhắc lại bỏ ngoặc có dấu trừ** (Bài 0, mục 0.4): $-(2x^2 - 10x + 14) = -2x^2 + 10x - 14$: đổi dấu **mọi** số hạng trong ngoặc.

**Nhắc lại mũ phân số:** $4^{3/2} = (\sqrt{4})^3 = 2^3 = 8$; $4^{1/2} = \sqrt{4} = 2$.
:::

::: cong_thuc
$$
(f \cdot g)' = f' \cdot g + f \cdot g'
$$

$$
\left(\frac{f}{g}\right)' = \frac{f' \cdot g - f \cdot g'}{g^2}, \qquad g \neq 0
$$

$f, g$: hai biểu thức chứa $x$; $f', g'$: đạo hàm của chúng. Dùng quy tắc tích khi hàm là **tích hai biểu thức đều chứa biến**; quy tắc thương khi **mẫu chứa biến**.

**Doanh thu:**

$$
R(t) = x(t)\,p(t) \quad \Rightarrow \quad R'(t) = x'(t)\,p(t) + x(t)\,p'(t)
$$
:::

::: nhan_dien
- **Dấu hiệu tích:** $(\ldots)(\ldots)$, cả hai ngoặc đều có biến; "doanh thu = số lượng × giá" với cả hai thay đổi theo $t$.
- **Dấu hiệu thương:** phân số có biến ở mẫu, mẫu là tổng (như $t + 4$, $0.3x^2 + 2$, $2x$).
- **Các bước:**
  1. Gọi tên $f$ và $g$, viết riêng $f'$ và $g'$ ra nháp.
  2. Thay vào công thức (tích hoặc thương), giữ nguyên ngoặc.
  3. Khai triển, rút gọn tử (cẩn thận dấu trừ).
  4. Nếu đề hỏi giá trị tại một điểm: có thể thay số ngay vào $f, f', g, g'$ rồi tính, đỡ phải rút gọn.
  5. Hỏi "tăng hay giảm": xét dấu kết quả.
:::

::: vi_du
**Ví dụ 1 (tích).** $f(x) = (x^2 + 2)(2x - 1)$. Đặt $u = x^2 + 2$ ($u' = 2x$), $v = 2x - 1$ ($v' = 2$). Khi đó

$$
f'(x) = 2x(2x - 1) + (x^2 + 2) \cdot 2 = 4x^2 - 2x + 2x^2 + 4 = 6x^2 - 2x + 4
$$

**Ví dụ 2 (thương).** $f(x) = \dfrac{x}{x + 1}$. Tử $x$ có đạo hàm 1; mẫu $x + 1$ có đạo hàm 1.

$$
f'(x) = \frac{1 \cdot (x+1) - x \cdot 1}{(x+1)^2} = \frac{x + 1 - x}{(x+1)^2} = \frac{1}{(x+1)^2}
$$

**Ví dụ 3 (tử hằng số).** $p(x) = \dfrac{100}{x^2 + 1}$. $p'(x) = -\dfrac{100 \cdot 2x}{(x^2+1)^2} = -\dfrac{200x}{(x^2+1)^2}$. Tại $x = 1$: $p'(1) = -\dfrac{200}{4} = -50$, giá đang giảm.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 2.2.b (4 câu)

:::: cau Câu 14 · Ví dụ 5, Bài 2 · 📖 Ví dụ bài giảng
Tính đạo hàm của các hàm số:

a) $P(x) = (x - 1)(3x - 2)$

b) $Q(x) = \dfrac{x^2 - 5x + 7}{2x}$

::: giai
**Kết quả:** a) $P'(x) = 6x - 5$. b) $Q'(x) = \dfrac{2x^2 - 14}{4x^2}$ (rút gọn: $\dfrac{x^2 - 7}{2x^2}$).

**Cách giải từng bước:**

**a)** Quy tắc tích với $f = x - 1$ ($f' = 1$) và $g = 3x - 2$ ($g' = 3$):

$$
P'(x) = (x - 1)\frac{d}{dx}[3x - 2] + (3x - 2)\frac{d}{dx}[x - 1] = (x - 1)(3) + (3x - 2)(1)
$$

Khai triển: $3x - 3 + 3x - 2 = 6x - 5$.

(Kiểm tra bằng cách khác: $P(x) = 3x^2 - 2x - 3x + 2 = 3x^2 - 5x + 2$, nên $P'(x) = 6x - 5$. Khớp.)

**b)** Quy tắc thương với $f = x^2 - 5x + 7$ ($f' = 2x - 5$), $g = 2x$ ($g' = 2$), $g^2 = (2x)^2 = 4x^2$:

$$
Q'(x) = \frac{(2x)(2x - 5) - (x^2 - 5x + 7)(2)}{4x^2}
$$

1. Số hạng đầu: $(2x)(2x - 5) = 4x^2 - 10x$.
2. Số hạng sau: $(x^2 - 5x + 7) \cdot 2 = 2x^2 - 10x + 14$.
3. Trừ (đổi dấu cả ba số hạng): $4x^2 - 10x - 2x^2 + 10x - 14 = 2x^2 - 14$.
4. $Q'(x) = \dfrac{2x^2 - 14}{4x^2}$; chia cả tử và mẫu cho 2 được $\dfrac{x^2 - 7}{2x^2}$.

**Lỗi dễ mắc:** a) lấy $f' \cdot g' = 1 \cdot 3 = 3$; b) đảo thứ tự tử thành $f g' - f' g$ (đổi dấu), viết mẫu $2x^2$ thay vì $(2x)^2 = 4x^2$, chỉ đổi dấu số hạng đầu khi bỏ ngoặc.
:::
::::

:::: cau Câu 15 · Ví dụ 6, Bài 2 · 📖 Ví dụ bài giảng
Một nhà sản xuất xác định rằng $t$ tháng sau khi giới thiệu một sản phẩm mới ra thị trường, số lượng sản phẩm bán được là $x(t) = t^2 + 3t$ trăm đơn vị với giá $p(t) = -2t^{3/2} + 30$ đô la mỗi đơn vị.

a) Biểu diễn hàm doanh thu $R(t)$ theo thời gian dưới dạng tích.

b) Tìm tốc độ thay đổi của doanh thu theo thời gian tại thời điểm 4 tháng sau? Doanh thu đang tăng hay giảm ở thời điểm đó?

::: giai
**Kết quả:** a) $R(t) = (t^2 + 3t)(-2t^{3/2} + 30)$ trăm đô la. b) $R'(4) = -14$: doanh thu đang giảm khoảng 14 trăm đô la (1,400 đô la) mỗi tháng.

**Cách giải từng bước:**

**a)** Doanh thu = lượng bán × giá: $R(t) = x(t)\,p(t) = (t^2 + 3t)(-2t^{3/2} + 30)$. Vì $x$ tính bằng trăm đơn vị và $p$ tính bằng đô la nên $R$ tính bằng **trăm đô la**.

**b)** 1. Đạo hàm từng thừa số: $x'(t) = 2t + 3$; $p'(t) = -2 \cdot \dfrac{3}{2}t^{1/2} = -3t^{1/2}$.

2. Quy tắc tích:

$$
R'(t) = (t^2 + 3t)\left(-3t^{1/2}\right) + \left(-2t^{3/2} + 30\right)(2t + 3)
$$

3. Thay $t = 4$, tính trước các mảnh: $4^{1/2} = 2$; $4^{3/2} = 2^3 = 8$.
   - $t^2 + 3t = 16 + 12 = 28$.
   - $-3t^{1/2} = -3 \cdot 2 = -6$.
   - $-2t^{3/2} + 30 = -16 + 30 = 14$.
   - $2t + 3 = 8 + 3 = 11$.

4. $R'(4) = 28 \cdot (-6) + 14 \cdot 11 = -168 + 154 = -14$.

5. Kết luận: $R'(4) = -14 < 0$ nên doanh thu **đang giảm** với tốc độ khoảng 14 trăm đô la, tức 1,400 đô la mỗi tháng.

![Doanh thu R(t) và tiếp tuyến tại t = 4](../hinh/b02-doanh-thu.png)

*Nhìn vào đâu: doanh thu tăng trong khoảng 3 tháng đầu rồi đi xuống vì giá giảm nhanh. Tại $t = 4$ (điểm đỏ, $R = 392$) tiếp tuyến hơi dốc xuống, độ dốc $-14$.*

**Lỗi dễ mắc:** tính $4^{3/2} = 6$ (đúng là $(\sqrt{4})^3 = 8$); kết luận "giảm 14 đô la" (quên đơn vị trăm); lấy $R'(t) = x'(t) \cdot p'(t)$.
:::
::::

:::: cau Câu 113 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Dân số của một địa phương ở thời điểm $t$ năm sau kể từ năm 2015 được mô hình hóa bởi hàm $P(t) = \dfrac{26t + 10}{t + 5}$ (triệu người). Tốc độ tăng dân số của địa phương đó vào thời điểm cuối năm 2025 gần nhất với giá trị nào sau đây?

::: pa
- A. 1.12 triệu người/năm
- B. 0.53 triệu người/năm
- C. 1.51 triệu người/năm
- D. 0.48 triệu người/năm
:::

::: giai
**Đáp án: B.**

(Câu này cùng đề với câu 285 ở Dạng 2.1.a, xuất hiện trong lần luyện tập Bài 2.)

**Cách giải từng bước:**
1. Tốc độ tăng dân số là $P'(t)$. Dùng quy tắc thương với $f = 26t + 10$ ($f' = 26$), $g = t + 5$ ($g' = 1$):

$$
P'(t) = \frac{26(t + 5) - (26t + 10) \cdot 1}{(t + 5)^2} = \frac{26t + 130 - 26t - 10}{(t + 5)^2} = \frac{120}{(t + 5)^2}
$$

2. Cuối năm 2025: $t = 2025 - 2015 = 10$.
3. $P'(10) = \dfrac{120}{(10 + 5)^2} = \dfrac{120}{225} = 0.5333\ldots \approx 0.53$ triệu người/năm.

**Vì sao các phương án khác sai:**
- A. 1.12 và C. 1.51: quá lớn so với $\frac{120}{225}$; xuất hiện khi thay sai $t$ hoặc tính sai tử số.
- D. 0.48: gần đáp án, dễ chọn nếu tính ẩu hoặc lấy sai năm; tính đúng $\frac{120}{225} = 0.533$ thì làm tròn ra 0.53.

**Lỗi dễ mắc:** quên bình phương mẫu; quên đổi dấu $-10$ khi bỏ ngoặc (ra tử $140$).
:::
::::

:::: cau Câu 122 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Quản lý của một hãng sản xuất máy nghe nhạc xác định được rằng khi $x$ nghìn chiếc máy nghe nhạc được sản xuất thì sẽ bán được hết với mức giá $p(x) = \dfrac{1{,}500}{0.3x^2 + 2}$ đô la mỗi máy. Tại mức sản xuất 5,000 máy nghe nhạc, kết luận nào đây là đúng?

::: pa
- A. Giá bán bằng 0
- B. Giá bán đang tăng
- C. Giá bán đang giảm
- D. Tất cả kết luận trên đều sai
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Đổi đơn vị: 5,000 máy là $x = 5$ (vì $x$ tính bằng nghìn).
2. "Tăng hay giảm" thì xét dấu của $p'(5)$.
3. Tử là hằng số $1{,}500$ (đạo hàm 0), mẫu $g = 0.3x^2 + 2$ có $g' = 0.6x$. Quy tắc thương:

$$
p'(x) = \frac{0 \cdot (0.3x^2 + 2) - 1500 \cdot 0.6x}{(0.3x^2 + 2)^2} = -\frac{900x}{(0.3x^2 + 2)^2}
$$

4. Tại $x = 5$: tử $900 \cdot 5 = 4{,}500$; mẫu $(0.3 \cdot 25 + 2)^2 = (7.5 + 2)^2 = 9.5^2 = 90.25$.

$$
p'(5) = -\frac{4500}{90.25} \approx -49.86 < 0
$$

5. Đạo hàm âm nên giá bán **đang giảm** (khoảng 49.86 đô la khi sản xuất thêm một nghìn máy).

Mẹo nhanh: mẫu bình phương luôn dương, tử $-900x$ âm khi $x > 0$, nên không cần tính số cũng biết $p'(5) < 0$.

![Giá bán p(x) và tiếp tuyến tại x = 5](../hinh/b02-gia-ban.png)

*Nhìn vào đâu: đường giá đi xuống khi $x$ tăng. Tại $x = 5$ giá khoảng 157.9 đô la (không phải 0) và tiếp tuyến dốc xuống.*

**Vì sao các phương án khác sai:**
- A. Giá tại $x = 5$ là $p(5) = \frac{1500}{9.5} \approx 157.9$ đô la, khác 0.
- B. Sai dấu: quên dấu trừ khi đạo hàm hàm có tử hằng số (hoặc đảo thứ tự tử trong quy tắc thương).
- D. Sai vì C đúng.

**Lỗi dễ mắc:** thay $x = 5{,}000$; nhầm câu hỏi "giá bằng bao nhiêu" với "giá tăng hay giảm"; quên dấu trừ.
:::
::::

### Lỗi hay gặp

- Viết $(uv)' = u'v'$ hoặc $\left(\dfrac{u}{v}\right)' = \dfrac{u'}{v'}$: đều sai. Tích: $u'v + uv'$; thương: $\dfrac{u'v - uv'}{v^2}$.
- Đảo thứ tự trên tử của quy tắc thương ($uv' - u'v$) làm đổi dấu kết quả.
- Quên bình phương mẫu. Với tích đơn giản như $(x - 1)(3x - 2)$, khai triển trước rồi đạo hàm sẽ ít sai hơn.

::: luyen Luyện thêm dạng 2.2.b (bài biên soạn)
**Câu L-2.2.b.1.** Cho $f(x) = \dfrac{2x + 1}{x - 3}$. Giá trị $f'(2)$ là:

- A. $7$
- B. $-7$
- C. $2$
- D. $3$

**Đáp án:** B.

1. $u = 2x + 1 \Rightarrow u' = 2$; $v = x - 3 \Rightarrow v' = 1$.
2. $f'(x) = \dfrac{2(x - 3) - (2x + 1) \cdot 1}{(x - 3)^2} = \dfrac{2x - 6 - 2x - 1}{(x - 3)^2} = \dfrac{-7}{(x - 3)^2}$.
3. $f'(2) = \dfrac{-7}{(2 - 3)^2} = \dfrac{-7}{1} = -7$.

Nhiễu: A đảo thứ tự trên tử ($uv' - u'v$); C là $\dfrac{u'}{v'} = \dfrac{2}{1}$; D dùng dấu cộng trên tử: $2 \cdot (-1) + 5 = 3$.
:::

## Dạng 2.2.c. Đạo hàm của tích có hàm mũ $e^{kx}$ (dạng đề thi thật)

*(thuộc chủ đề 2.2)*

::: kien_thuc
Cả ba đề thi thật đã có (29/11/2026 mã 26723, 26724 và 12/12/2026 mã 26723) đều có câu 6 dạng: **"Giá trị đạo hàm của hàm số $f(x) = e^{kx}(x + a)$ tại $x = 0$ là"**.

**1. Số $e$ và hàm mũ** (Bài 0, mục 0.10): $e \approx 2.718$. Điều quan trọng nhất: $e^0 = 1$ (mọi số khác 0 mũ 0 đều bằng 1).

**2. Đạo hàm của hàm mũ:**
- $(e^x)' = e^x$: hàm $e^x$ có đạo hàm bằng chính nó.
- $(e^{kx})' = k\,e^{kx}$: số $k$ đứng trước $x$ trên số mũ được **đem xuống nhân**. Ví dụ $(e^{4x})' = 4e^{4x}$; $(e^{-2x})' = -2e^{-2x}$.

Công thức thứ hai là trường hợp riêng của quy tắc hàm hợp (Dạng 2.3.a): đặt $u = kx$ thì $(e^u)' = e^u \cdot u' = e^{kx} \cdot k$.

**3. Cách giải nhanh nhất** cho $f(x) = e^{kx}(x + a)$: dùng quy tắc tích với $f_1 = e^{kx}$ ($f_1' = k e^{kx}$), $f_2 = x + a$ ($f_2' = 1$):

$$
f'(x) = k e^{kx}(x + a) + e^{kx} \cdot 1
$$

Thay $x = 0$, mọi $e^{0} = 1$:

$$
f'(0) = k \cdot a + 1
$$

Ví dụ $k = 4$, $a = -2$: $f'(0) = 4 \cdot (-2) + 1 = -7$.
:::

::: chu_y
Bài giảng Bài 2 (TS. Phùng Minh Đức) **không** dạy đạo hàm của $e^x$. Công thức $(e^{kx})' = k\,e^{kx}$ được dùng trong các câu hệ thống (câu 115, 283) và đề thi thật, nên tài liệu này bổ sung ở đây.
:::

::: cong_thuc
$$
(e^x)' = e^x, \qquad (e^{kx})' = k\,e^{kx}, \qquad e^0 = 1
$$

$$
\Big[e^{kx}(x + a)\Big]' = e^{kx}\big(kx + ka + 1\big), \qquad \text{tại } x = 0: \ f'(0) = ka + 1
$$

$k$: hệ số của $x$ trên số mũ (có thể âm). $a$: hằng số cộng với $x$ trong ngoặc (giữ cả dấu).
:::

::: nhan_dien
- **Dấu hiệu:** "giá trị đạo hàm của hàm số $f(x) = e^{\ldots x}(x \pm \ldots)$ tại $x = 0$".
- **Phương pháp:** quy tắc tích + đạo hàm hàm mũ.
- **Các bước:**
  1. Đọc $k$ (số trước $x$ trên mũ) và $a$ (số trong ngoặc, giữ dấu).
  2. Viết $f'(x) = k e^{kx}(x + a) + e^{kx}$.
  3. Thay $x = 0$: $f'(0) = k \cdot a + 1$.
  4. Đừng nhầm với $f(0) = a$ (giá trị hàm, không phải đạo hàm).
:::

::: vi_du
**Ví dụ 1 (dễ).** $f(x) = e^{3x}(2x + 1)$. Tính $f'(0)$.

$f'(x) = 3e^{3x}(2x + 1) + e^{3x} \cdot 2 = e^{3x}(6x + 3 + 2) = e^{3x}(6x + 5)$. Thay $x = 0$: $f'(0) = 1 \cdot 5 = 5$.

(Ở đây ngoặc là $2x + 1$ nên đạo hàm ngoặc bằng 2, công thức nhanh $ka + 1$ không dùng được; phải làm đủ quy tắc tích.)

**Ví dụ 2.** $f(x) = e^{-x}(x + 4)$. Ở đây $k = -1$, $a = 4$: $f'(0) = (-1) \cdot 4 + 1 = -3$.

Kiểm tra đủ bước: $f'(x) = -e^{-x}(x + 4) + e^{-x} = e^{-x}(-x - 3)$, nên $f'(0) = -3$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 2.2.c (3 câu)

:::: cau Câu 301 · Đề thi thật 29/11/2026 — mã 26723 câu 6 · ⭐ ĐỀ THẬT
Giá trị đạo hàm của hàm số $f(x) = e^{4x}(x - 2)$ tại $x = 0$ là:

::: pa
- A. $-8$
- B. $-11$
- C. $-3$
- D. $-7$
:::

::: giai
**Đáp án: D.** (Theo đáp án tham khảo của trung tâm luyện thi, không phải đáp án chính thức của trường; tự tính khớp.)

**Cách giải từng bước:**
1. Quy tắc tích với $e^{4x}$ (đạo hàm $4e^{4x}$) và $x - 2$ (đạo hàm 1):

$$
f'(x) = 4e^{4x}(x - 2) + e^{4x} \cdot 1 = e^{4x}(4x - 8 + 1) = e^{4x}(4x - 7)
$$

2. Thay $x = 0$: $e^{0} = 1$, nên $f'(0) = 1 \cdot (0 - 7) = -7$.

(Công thức nhanh: $k = 4$, $a = -2$, $f'(0) = 4 \cdot (-2) + 1 = -8 + 1 = -7$.)

![Hàm e mũ 4x nhân (x − 2) và tiếp tuyến tại 0](../hinh/b02-mu-tich.png)

*Nhìn vào đâu: tại $x = 0$ đồ thị đi qua $(0;\, -2)$, đó là $f(0)$. Đạo hàm là độ dốc của tiếp tuyến đỏ, bằng $-7$: hai con số khác nhau.*

**Vì sao các phương án khác sai:**
- A. $-8$: quên số hạng thứ hai $e^{4x} \cdot 1$ của quy tắc tích (chỉ lấy $4 \cdot (-2)$).
- B. $-11$: không ứng với phép tính đúng; có thể do vừa nhân sai vừa trừ thêm.
- C. $-3$: lấy $-8$ rồi cộng sai, hoặc nhầm $(e^{4x})' = e^{4x}$ rồi tính $-2 + 1 = -1$ cũng không ra; phương án nhiễu.

**Lỗi dễ mắc:** quên số hạng $e^{4x}$; tính $f(0) = -2$ thay vì $f'(0)$; quên hệ số 4 khi đạo hàm $e^{4x}$.
:::
::::

:::: cau Câu 311 · Đề thi thật 29/11/2026 — mã 26724 câu 6 · ⭐ ĐỀ THẬT
Giá trị đạo hàm của hàm số $f(x) = e^{2x}(x - 3)$ tại $x = 0$ là:

::: pa
- A. $-7$
- B. $-5$
- C. $-3$
- D. $5$
:::

::: giai
**Đáp án: B.** (Theo đáp án tham khảo của trung tâm luyện thi, không phải đáp án chính thức của trường; tự tính khớp.)

**Cách giải từng bước:**
1. Quy tắc tích: $(e^{2x})' = 2e^{2x}$, $(x - 3)' = 1$.

$$
f'(x) = 2e^{2x}(x - 3) + e^{2x} = e^{2x}(2x - 6 + 1) = e^{2x}(2x - 5)
$$

2. Thay $x = 0$: $f'(0) = 1 \cdot (0 - 5) = -5$.

(Công thức nhanh: $k = 2$, $a = -3$: $2 \cdot (-3) + 1 = -5$.)

**Vì sao các phương án khác sai:**
- A. $-7$: trừ số hạng thứ hai thay vì cộng: $-6 - 1 = -7$.
- C. $-3$: đó là $f(0) = e^0(0 - 3) = -3$, giá trị hàm chứ không phải đạo hàm.
- D. $5$: sai dấu, quên rằng $a = -3$ là số âm.

**Lỗi dễ mắc:** tính $f(0)$; quên số hạng $e^{2x}$ (ra $-6$, không có trong phương án nên dễ phân vân).
:::
::::

:::: cau Câu 323 · Đề thi thật 12/12/2026 — mã 26723 câu 6 · ⭐ ĐỀ THẬT
Giá trị đạo hàm của hàm số $f(x) = e^{-2x}(x + 3)$ tại $x = 0$ là:

::: pa
- A. $5$
- B. $-7$
- C. $7$
- D. $-5$
:::

::: giai
**Đáp án: D.** (Theo đáp án tham khảo của trung tâm luyện thi, không phải đáp án chính thức của trường; tự tính khớp.)

**Cách giải từng bước:**
1. $(e^{-2x})' = -2e^{-2x}$ (đem $-2$ xuống, giữ dấu âm); $(x + 3)' = 1$.

$$
f'(x) = -2e^{-2x}(x + 3) + e^{-2x} = e^{-2x}(-2x - 6 + 1) = e^{-2x}(-2x - 5)
$$

2. Thay $x = 0$: $f'(0) = 1 \cdot (0 - 5) = -5$.

(Công thức nhanh: $k = -2$, $a = 3$: $(-2) \cdot 3 + 1 = -6 + 1 = -5$.)

**Vì sao các phương án khác sai:**
- A. $5$: sai dấu toàn bộ.
- B. $-7$: trừ số hạng thứ hai thay vì cộng: $-6 - 1 = -7$.
- C. $7$: quên dấu trừ của số mũ $-2x$ (lấy $k = 2$): $2 \cdot 3 + 1 = 7$.

**Lỗi dễ mắc:** coi $(e^{-2x})' = 2e^{-2x}$ (mất dấu trừ); tính $f(0) = 3$.
:::
::::

### Lỗi hay gặp

- Quên nhân $k$: $(e^{kx})' = k\,e^{kx}$, và $k$ mang cả dấu ($e^{-3x}$ có đạo hàm $-3e^{-3x}$).
- Chỉ lấy một số hạng của quy tắc tích: phải đủ $(e^{kx})'(x + b) + e^{kx}(x + b)'$.
- Nhầm $e^0 = 0$. Đúng là $e^0 = 1$, nên tại $x = 0$ chỉ còn $k \cdot b + 1$.

::: luyen Luyện thêm dạng 2.2.c (bài biên soạn)
**Câu L-2.2.c.1.** Giá trị đạo hàm của $f(x) = e^{-3x}(x + 2)$ tại $x = 0$ là:

- A. $-6$
- B. $7$
- C. $-5$
- D. $-3$

**Đáp án:** C.

1. Quy tắc tích: $f'(x) = (e^{-3x})'(x + 2) + e^{-3x}(x + 2)' = -3e^{-3x}(x + 2) + e^{-3x} \cdot 1$.
2. Thay $x = 0$, $e^0 = 1$: $f'(0) = -3 \cdot 1 \cdot 2 + 1 \cdot 1 = -6 + 1$.
3. $f'(0) = -5$.

Nhiễu: A thiếu số hạng $e^{-3x} \cdot 1$; B quên dấu trừ của $k$ ($3 \cdot 2 + 1$); D nhân hai đạo hàm với nhau ($-3 \cdot 1$).
:::

## Dạng 2.3.a. Đạo hàm của hàm hợp (tính trực tiếp)

*(thuộc chủ đề 2.3)*

::: kien_thuc
**Hàm hợp là gì?** Là "hàm lồng trong hàm". Ví dụ $y = (x^2 + 2)^3$: bên trong là $u = x^2 + 2$, bên ngoài là "lũy thừa 3": $y = u^3$.

**Ví dụ đời thường (bài giảng):** ô tô chạy 50 dặm mỗi giờ, tiêu hao 0.1 gallon xăng mỗi dặm. Mỗi giờ tiêu hao $(0.1 \text{ gallon/dặm}) \times (50 \text{ dặm/giờ}) = 5$ gallon/giờ. Tốc độ "xăng theo giờ" bằng tích hai tốc độ "xăng theo dặm" và "dặm theo giờ". Đó là quy tắc hàm hợp.

**Quy tắc:** nếu $y = f(u)$ và $u = g(x)$ thì

$$
\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}
$$

Cách nhớ: "đạo hàm ngoài (giữ nguyên ruột) nhân đạo hàm ruột".

**Cách làm từng bước:**
1. Đặt $u$ = phần bên trong.
2. Viết $y$ theo $u$, tính $\dfrac{dy}{du}$.
3. Tính $\dfrac{du}{dx}$.
4. Nhân lại, rồi **thay $u$ trở lại theo $x$**.

**Ví dụ nhỏ:** $y = (3x + 1)^2$. Đặt $u = 3x + 1$, $y = u^2$. $\dfrac{dy}{du} = 2u$, $\dfrac{du}{dx} = 3$. Vậy $\dfrac{dy}{dx} = 2u \cdot 3 = 6(3x + 1) = 18x + 6$. Kiểm tra: $(3x+1)^2 = 9x^2 + 6x + 1$ có đạo hàm $18x + 6$. Khớp.

**Hàm mũ là hàm hợp:** $(e^{2x})' = e^{2x} \cdot (2x)' = 2e^{2x}$ (xem Dạng 2.2.c).
:::

::: cong_thuc
$$
\frac{dy}{dx} = \frac{dy}{du} \times \frac{du}{dx}
$$

hoặc tương đương

$$
\frac{dy}{dx} = f'\big[g(x)\big] \times g'(x)
$$

$u = g(x)$: phần bên trong; $f$: phần bên ngoài. Dùng khi có một biểu thức nằm trong lũy thừa, trong mẫu, trong số mũ của $e$, hoặc đề cho sẵn $y$ theo $u$ và $u$ theo $x$.

Hai trường hợp hay gặp:

$$
\Big[(g(x))^n\Big]' = n\,(g(x))^{n-1}\,g'(x), \qquad \Big[e^{g(x)}\Big]' = e^{g(x)}\,g'(x)
$$
:::

::: nhan_dien
- **Dấu hiệu:** ngoặc có lũy thừa (như $(x^2+2)^3$), đề cho "$y = \ldots u \ldots$, trong đó $u = \ldots x \ldots$", hàm $e^{\text{(biểu thức)}}$.
- **Đề yêu cầu:** $\dfrac{dy}{dx}$ (một biểu thức) hoặc độ dốc tiếp tuyến tại một điểm (một số).
- **Các bước:** đặt $u$; tính $\frac{dy}{du}$ và $\frac{du}{dx}$; nhân; thay $u$ theo $x$; rút gọn; thay số nếu cần.
- Có cả tích và hàm hợp (như $(3 - x)e^{2x}$): dùng quy tắc tích bên ngoài, hàm hợp cho từng mảnh.
:::

::: vi_du
**Ví dụ 1 (dễ).** $y = (2x - 5)^4$. Đặt $u = 2x - 5$: $\frac{dy}{du} = 4u^3$, $\frac{du}{dx} = 2$. Vậy $\frac{dy}{dx} = 4u^3 \cdot 2 = 8(2x - 5)^3$.

**Ví dụ 2.** $y = \sqrt{x^2 + 1} = (x^2 + 1)^{1/2}$. Đặt $u = x^2 + 1$: $\frac{dy}{du} = \frac{1}{2}u^{-1/2}$, $\frac{du}{dx} = 2x$. Vậy

$$
\frac{dy}{dx} = \frac{1}{2}(x^2 + 1)^{-1/2} \cdot 2x = \frac{x}{\sqrt{x^2 + 1}}
$$

**Ví dụ 3.** $y = u^2 + u$, trong đó $u = x^3$. $\frac{dy}{du} = 2u + 1$, $\frac{du}{dx} = 3x^2$. $\frac{dy}{dx} = (2x^3 + 1) \cdot 3x^2 = 6x^5 + 3x^2$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 2.3.a (4 câu)

:::: cau Câu 16 · Ví dụ 7, Bài 2 · 📖 Ví dụ bài giảng
Tính đạo hàm của hàm sau: $y = (x^2 + 2)^3 - 3(x^2 + 2)^2 + 1$

::: giai
**Kết quả:** $\dfrac{dy}{dx} = 6x^5 + 12x^3$.

**Cách giải từng bước:**
1. Đặt $u = x^2 + 2$. Khi đó $y = u^3 - 3u^2 + 1$.
2. Đạo hàm theo $u$: $\dfrac{dy}{du} = 3u^2 - 6u$. Đạo hàm của ruột: $\dfrac{du}{dx} = 2x$.
3. Quy tắc hàm hợp:

$$
\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx} = (3u^2 - 6u)(2x) = \big[3(x^2 + 2)^2 - 6(x^2 + 2)\big](2x)
$$

4. Khai triển trong ngoặc vuông:
   - $(x^2 + 2)^2 = x^4 + 4x^2 + 4$, nên $3(x^2 + 2)^2 = 3x^4 + 12x^2 + 12$.
   - $6(x^2 + 2) = 6x^2 + 12$.
   - Trừ: $3x^4 + 12x^2 + 12 - 6x^2 - 12 = 3x^4 + 6x^2$.
5. Nhân với $2x$: $(3x^4 + 6x^2) \cdot 2x = 6x^5 + 12x^3$.

**Lỗi dễ mắc:** quên nhân $\frac{du}{dx} = 2x$ (ra $3x^4 + 6x^2$); khai triển $(x^2 + 2)^2$ thiếu $4x^2$; để nguyên chữ $u$ trong kết quả.
:::
::::

:::: cau Câu 114 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Cho hàm số $y = \dfrac{u}{u + 1}$, trong đó $u = 3x^2 + 1$. Đạo hàm $\dfrac{dy}{dx}$ có kết quả là:

::: pa
- A. $\dfrac{x}{(3x^2 + 2)^2}$
- B. $\dfrac{x}{(3x^2 - 2)^2}$
- C. $-\dfrac{x}{(3x^2 + 2)^2}$
- D. $\dfrac{6x}{(3x^2 + 2)^2}$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. Quy tắc hàm hợp: $\dfrac{dy}{dx} = \dfrac{dy}{du} \cdot \dfrac{du}{dx}$.
2. $\dfrac{dy}{du}$: quy tắc thương với tử $u$ (đạo hàm 1), mẫu $u + 1$ (đạo hàm 1):

$$
\frac{dy}{du} = \frac{1 \cdot (u + 1) - u \cdot 1}{(u + 1)^2} = \frac{1}{(u + 1)^2}
$$

3. $\dfrac{du}{dx} = (3x^2 + 1)' = 6x$.
4. Nhân và thay $u = 3x^2 + 1$ (nên $u + 1 = 3x^2 + 2$):

$$
\frac{dy}{dx} = \frac{1}{(u + 1)^2} \cdot 6x = \frac{6x}{(3x^2 + 2)^2}
$$

**Vì sao các phương án khác sai:**
- A. Thiếu hệ số 6: quên nhân đủ $\frac{du}{dx} = 6x$ (chỉ lấy $x$).
- B. Thiếu hệ số 6 và sai mẫu: $u + 1 = 3x^2 + 2$, không phải $3x^2 - 2$.
- C. Thiếu hệ số 6 và sai dấu (đảo thứ tự tử trong quy tắc thương).

**Lỗi dễ mắc:** dừng ở $\frac{1}{(u+1)^2}$ mà không nhân $\frac{du}{dx}$; thay $u + 1 = 3x^2 + 1$ (quên cộng 1).
:::
::::

:::: cau Câu 115 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Độ dốc của tiếp tuyến với đồ thị hàm số $y = (3 - x)e^{2x}$ tại điểm $x_0 = 0$ bằng bao nhiêu?

::: pa
- A. $1$
- B. $2$
- C. $5$
- D. $-1$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Độ dốc tiếp tuyến tại $x_0$ là $y'(x_0)$.
2. Quy tắc tích với $3 - x$ (đạo hàm $-1$) và $e^{2x}$ (đạo hàm $2e^{2x}$, quy tắc hàm hợp):

$$
y' = (-1)\,e^{2x} + (3 - x) \cdot 2e^{2x} = e^{2x}\big[-1 + 2(3 - x)\big] = e^{2x}(5 - 2x)
$$

3. Thay $x_0 = 0$: $y'(0) = e^0 \cdot (5 - 0) = 1 \cdot 5 = 5$.

![Hàm (3 − x)e mũ 2x và tiếp tuyến tại 0](../hinh/b02-hop-tiep-tuyen.png)

*Nhìn vào đâu: đồ thị đi qua $(0;\, 3)$; tiếp tuyến đỏ tại đó dốc lên, độ dốc 5.*

**Vì sao các phương án khác sai:**
- A. $1$: chỉ là $e^0 = 1$, quên nhân phần còn lại.
- B. $2$: quên hệ số 2 khi đạo hàm $e^{2x}$: $-1 + 3 = 2$.
- D. $-1$: chỉ lấy số hạng đầu $(3 - x)' e^{2x} = -1$, quên số hạng thứ hai.

**Lỗi dễ mắc:** $(e^{2x})' = e^{2x}$ (thiếu 2); $(3 - x)' = 1$ (sai dấu).
:::
::::

:::: cau Câu 283 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Độ dốc của tiếp tuyến với đồ thị hàm số $y = (3 - x)e^{2x}$ tại điểm $x_0 = 0$ bằng bao nhiêu?

::: pa
- A. $1$
- B. $2$
- C. $5$
- D. $-1$
:::

::: giai
**Đáp án: C.**

(Câu này giống hệt câu 115, gặp lại trong lần luyện tổng hợp.)

**Cách giải từng bước:**
1. $y' = (3 - x)' e^{2x} + (3 - x)(e^{2x})' = -e^{2x} + (3 - x) \cdot 2e^{2x}$.
2. Rút gọn: $y' = e^{2x}(-1 + 6 - 2x) = e^{2x}(5 - 2x)$.
3. $y'(0) = 1 \cdot 5 = 5$.

**Vì sao các phương án khác sai:**
- A. $1$: chỉ là $e^0$.
- B. $2$: quên hệ số 2 của $(e^{2x})'$.
- D. $-1$: quên số hạng thứ hai của quy tắc tích.

**Lỗi dễ mắc:** quên dấu trừ khi đạo hàm $3 - x$; quên quy tắc hàm hợp với $e^{2x}$.
:::
::::

### Lỗi hay gặp

- Quên nhân đạo hàm của hàm bên trong: $\dfrac{dy}{dx} = \dfrac{dy}{du} \cdot \dfrac{du}{dx}$, thiếu $\dfrac{du}{dx}$ là sai.
- Tính xong $\dfrac{dy}{du}$ nhưng quên thay $u$ trở lại theo $x$.
- Với $(u)^n$: đạo hàm là $n\,u^{n-1} \cdot u'$, không phải $n\,u^{n-1}$.

::: luyen Luyện thêm dạng 2.3.a (bài biên soạn)
**Câu L-2.3.a.1.** Cho $y = \dfrac{u}{u + 2}$ với $u = 2x^2 + 1$. Đạo hàm $\dfrac{dy}{dx}$ là:

- A. $\dfrac{2}{(2x^2 + 3)^2}$
- B. $-\dfrac{8x}{(2x^2 + 3)^2}$
- C. $\dfrac{4x}{(2x^2 + 3)^2}$
- D. $\dfrac{8x}{(2x^2 + 3)^2}$

**Đáp án:** D.

1. $\dfrac{dy}{du} = \dfrac{1 \cdot (u + 2) - u \cdot 1}{(u + 2)^2} = \dfrac{2}{(u + 2)^2}$.
2. $\dfrac{du}{dx} = 4x$.
3. Nhân và thay $u + 2 = 2x^2 + 3$: $\dfrac{dy}{dx} = \dfrac{2}{(2x^2 + 3)^2} \cdot 4x = \dfrac{8x}{(2x^2 + 3)^2}$.

Nhiễu: A quên nhân $\frac{du}{dx}$; B sai dấu ở quy tắc thương; C tính $\frac{dy}{du}$ ra $\frac{1}{(u + 2)^2}$ (quên tử bằng 2).
:::

## Dạng 2.3.b. Tốc độ thay đổi theo thời gian qua hàm hợp

*(thuộc chủ đề 2.3)*

::: kien_thuc
Bài toán kinh tế hay gặp: **chi phí $C$ phụ thuộc sản lượng $x$**, còn **sản lượng $x$ phụ thuộc thời gian $t$**. Hỏi: chi phí thay đổi theo thời gian nhanh thế nào?

$$
\frac{dC}{dt} = \frac{dC}{dx} \cdot \frac{dx}{dt}
$$

- $\dfrac{dC}{dx}$: chi phí tăng bao nhiêu đô la cho mỗi đơn vị sản phẩm (đô la/đơn vị).
- $\dfrac{dx}{dt}$: mỗi giờ sản xuất thêm bao nhiêu đơn vị (đơn vị/giờ).
- Tích: đô la/giờ (đơn vị "đơn vị" triệt tiêu, giống ví dụ xăng ô tô).

**Điểm mấu chốt:** $\frac{dC}{dx}$ là hàm của $x$, nên tại thời điểm $t_0$ phải thay **$x = x(t_0)$** (sản lượng lúc đó), **không** thay $x = t_0$. Còn $\frac{dx}{dt}$ thì thay $t = t_0$.
:::

::: cong_thuc
$$
\frac{dC}{dt}\bigg|_{t = t_0} = C'\big(x(t_0)\big) \cdot x'(t_0)
$$

$t_0$: thời điểm đề hỏi; $x(t_0)$: sản lượng tại thời điểm đó; $C'(x)$: chi phí cận biên; $x'(t)$: tốc độ sản xuất.
:::

::: nhan_dien
- **Từ khóa:** "chi phí … $x$ đơn vị", "mức sản xuất $t$ giờ sau là $x(t)$", "tốc độ thay đổi của chi phí theo thời gian".
- **Các bước:**
  1. Tính $x(t_0)$: thay $t_0$ vào hàm sản lượng.
  2. Tính $C'(x)$ rồi thay $x = x(t_0)$.
  3. Tính $x'(t)$ rồi thay $t = t_0$.
  4. Nhân hai số ở bước 2 và 3. Đơn vị: đô la mỗi giờ.
  5. Dương thì chi phí đang tăng.
:::

::: vi_du
**Ví dụ 1 (dễ).** $C(x) = x^2 + 10$ đô la, $x(t) = 3t$ đơn vị. Tốc độ thay đổi chi phí lúc $t = 2$?

$x(2) = 6$. $C'(x) = 2x$, nên $C'(6) = 12$. $x'(t) = 3$. $\frac{dC}{dt} = 12 \cdot 3 = 36$ đô la/giờ.

(Nếu thay nhầm $x = 2$: $C'(2) \cdot 3 = 12$, sai.)

**Ví dụ 2.** $C(x) = 0.5x^2 + 5x$, $x(t) = t^2 + 2t$. Tại $t = 3$: $x(3) = 9 + 6 = 15$; $C'(x) = x + 5$, nên $C'(15) = 20$; $x'(t) = 2t + 2$, nên $x'(3) = 8$. $\frac{dC}{dt} = 20 \cdot 8 = 160$ đô la/giờ.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 2.3.b (2 câu)

:::: cau Câu 17 · Ví dụ 8, Bài 2 · 📖 Ví dụ bài giảng
Biết rằng chi phí để sản xuất $x$ đơn vị một loại hàng hóa là: $C(x) = \dfrac{1}{3}x^2 + 4x + 53$ đô-la và mức sản xuất $t$ giờ sau kể từ khi bắt đầu vận hành sản xuất là: $x(t) = 0.2t^2 + 0.03t$ đơn vị. Tính tốc độ thay đổi của chi phí theo thời gian tại thời điểm 4 giờ sau khi bắt đầu sản xuất.

::: giai
**Kết quả:** $\dfrac{dC}{dt} \approx 10.13$ đô-la mỗi giờ (chi phí đang tăng).

**Cách giải từng bước:**
1. Đạo hàm thành phần: $\dfrac{dC}{dx} = \dfrac{1}{3} \cdot 2x + 4 = \dfrac{2}{3}x + 4$; $\dfrac{dx}{dt} = 0.2 \cdot 2t + 0.03 = 0.4t + 0.03$.
2. Quy tắc hàm hợp:

$$
\frac{dC}{dt} = \frac{dC}{dx} \cdot \frac{dx}{dt} = \left(\frac{2}{3}x + 4\right)(0.4t + 0.03)
$$

3. Sản lượng lúc $t = 4$: $x(4) = 0.2 \cdot 16 + 0.03 \cdot 4 = 3.2 + 0.12 = 3.32$ đơn vị.
4. Thay $x = 3.32$: $\dfrac{2}{3} \cdot 3.32 + 4 \approx 2.2133 + 4 = 6.2133$.
5. Thay $t = 4$: $0.4 \cdot 4 + 0.03 = 1.6 + 0.03 = 1.63$.
6. Nhân: $6.2133 \times 1.63 \approx 10.1277 \approx 10.13$ đô la mỗi giờ.
7. Kết luận: 4 giờ sau khi bắt đầu, chi phí sản xuất **tăng** với tốc độ khoảng 10.13 đô la mỗi giờ.

![Chi phí theo thời gian và tiếp tuyến tại t = 4](../hinh/b02-chi-phi-thoi-gian.png)

*Nhìn vào đâu: đây là đồ thị chi phí ghép $C(x(t))$ theo giờ. Tiếp tuyến tại $t = 4$ có độ dốc khoảng 10.13, đúng bằng tích $6.2133 \times 1.63$.*

**Lỗi dễ mắc:** thay $x = 4$ vào $\frac{dC}{dx}$ (ra $6.67 \times 1.63 \approx 10.87$, sai); chỉ tính một trong hai đạo hàm mà không nhân.
:::
::::

:::: cau Câu 126 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Tổng chi phí để sản xuất $q$ đơn vị một loại hàng hóa tại một nhà máy là $C(q) = 0.25q^2 + 2q + 500$ đô-la. Người ta xác định được rằng $t$ giờ sau khi bắt đầu quá trình vận hành sản xuất, số lượng hàng hóa được sản xuất là $q(t) = t^2 + 50t$ đơn vị. Tốc độ thay đổi của chi phí sản xuất theo thời gian ở thời điểm 1 giờ sau khi bắt đầu sản xuất là:

::: pa
- A. 1,430 (đô-la mỗi giờ)
- B. 1,230 (đô-la mỗi giờ)
- C. 430 (đô-la mỗi giờ)
- D. 143 (đô-la mỗi giờ)
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. $\dfrac{dC}{dq} = 0.25 \cdot 2q + 2 = 0.5q + 2$; $\dfrac{dq}{dt} = 2t + 50$.
2. Sản lượng lúc $t = 1$: $q(1) = 1^2 + 50 \cdot 1 = 51$.
3. $\dfrac{dC}{dq}$ tại $q = 51$: $0.5 \cdot 51 + 2 = 25.5 + 2 = 27.5$.
4. $\dfrac{dq}{dt}$ tại $t = 1$: $2 \cdot 1 + 50 = 52$.
5. $\dfrac{dC}{dt} = 27.5 \times 52 = 1{,}430$ đô la mỗi giờ.

(Mẹo nhân: $27.5 \times 52 = 27.5 \times 50 + 27.5 \times 2 = 1{,}375 + 55 = 1{,}430$.)

**Vì sao các phương án khác sai:**
- B. 1,230: không ứng với phép tính đúng; nhân sai một bước.
- C. 430: mất chữ số hàng nghìn khi nhân.
- D. 143: sai vị trí dấu thập phân (lấy $2.75 \times 52$).
- Nếu thay nhầm $q = 1$: $(0.5 + 2) \cdot 52 = 130$, không có trong phương án, nhưng là lỗi hay gặp nhất của dạng.

**Lỗi dễ mắc:** thay $q = t = 1$ vào $\frac{dC}{dq}$; quên nhân $\frac{dq}{dt}$.
:::
::::

### Lỗi hay gặp

- Thay thời điểm $t_0$ vào $C'(q)$: sai. Phải tính sản lượng $q(t_0)$ trước rồi mới thay vào $C'(q)$.
- Quên nhân $\dfrac{dq}{dt}$, tức chỉ trả lời chi phí cận biên.
- Ghi sai đơn vị: kết quả là đô la mỗi giờ (theo thời gian), không phải đô la mỗi đơn vị.

::: luyen Luyện thêm dạng 2.3.b (bài biên soạn)
**Câu L-2.3.b.1.** Chi phí sản xuất $q$ đơn vị là $C(q) = 0{,}5q^2 + 3q + 100$ (đô la). Sau $t$ giờ sản xuất được $q(t) = t^2 + 20t$ đơn vị. Tốc độ thay đổi chi phí theo thời gian lúc $t = 2$ là:

- A. $120$ đô la/giờ
- B. $1128$ đô la/giờ
- C. $47$ đô la/giờ
- D. $24$ đô la/giờ

**Đáp án:** B.

1. Sản lượng lúc $t = 2$: $q(2) = 4 + 40 = 44$.
2. $\dfrac{dC}{dq} = q + 3$, tại $q = 44$ bằng $47$. $\dfrac{dq}{dt} = 2t + 20$, tại $t = 2$ bằng $24$.
3. $\dfrac{dC}{dt} = 47 \cdot 24 = 1128$ đô la/giờ.

Nhiễu: A thay nhầm $t = 2$ vào $C'(q)$ ($5 \cdot 24$); C quên nhân $\frac{dq}{dt}$; D chỉ có $\frac{dq}{dt}$.
:::

## Dạng 2.4.a. Tính đạo hàm cấp hai

*(thuộc chủ đề 2.4)*

::: kien_thuc
**Đạo hàm cấp hai** là đạo hàm của đạo hàm: lấy đạo hàm hai lần liên tiếp.

$$
f''(x) = \big(f'(x)\big)'
$$

Ký hiệu khác: $\dfrac{d^2y}{dx^2}$. Tương tự, đạo hàm cấp $n$ là đạo hàm của đạo hàm cấp $n - 1$, ký hiệu $f^{(n)}(x)$ hoặc $\dfrac{d^ny}{dx^n}$.

**Ý nghĩa:** $f''(x)$ là tốc độ thay đổi của tốc độ thay đổi của $f$ (xem Dạng 2.4.b).

**Ví dụ nhỏ:** $f(x) = x^3$. $f'(x) = 3x^2$. $f''(x) = 6x$. $f'''(x) = 6$.

**Mẹo:** nếu hàm là tích (như $t(2t - 1)^2$), hãy **khai triển thành đa thức trước**, rồi đạo hàm từng số hạng. Như vậy đỡ phải dùng quy tắc tích hai lần.

**Nhắc lại khai triển** (Bài 0, mục 0.4): $(a - b)^2 = a^2 - 2ab + b^2$. Ví dụ $(2t - 1)^2 = 4t^2 - 4t + 1$.
:::

::: cong_thuc
$$
f''(x) = \big(f'(x)\big)', \qquad f^{(n)}(x) = \big(f^{(n-1)}(x)\big)'
$$

$f'$: đạo hàm cấp một; $f''$: cấp hai. Hằng số biến mất sau mỗi lần đạo hàm.
:::

::: nhan_dien
- **Từ khóa:** "đạo hàm cấp hai", $f''$, $\dfrac{d^2y}{dx^2}$.
- **Các bước:**
  1. Nếu có tích/ngoặc lũy thừa: khai triển thành đa thức.
  2. Tính $f'$ bằng quy tắc lũy thừa.
  3. Tính $f''$ bằng cách đạo hàm $f'$ thêm một lần.
  4. So với phương án (chú ý dấu của hằng số).
:::

::: vi_du
**Ví dụ 1 (dễ).** $f(x) = 2x^3 + 5x^2 - x + 4$. $f'(x) = 6x^2 + 10x - 1$. $f''(x) = 12x + 10$.

**Ví dụ 2.** $f(x) = x(x + 3)^2$. Khai triển: $(x + 3)^2 = x^2 + 6x + 9$, nên $f(x) = x^3 + 6x^2 + 9x$. $f'(x) = 3x^2 + 12x + 9$. $f''(x) = 6x + 12$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 2.4.a (2 câu)

:::: cau Câu 18 · Ví dụ 9, Bài 2 · 📖 Ví dụ bài giảng
Tính đạo hàm cấp hai của hàm số: $f(x) = 5x^4 - 3x^2 - 3x + 7$

::: giai
**Kết quả:** $f''(x) = 60x^2 - 6$.

**Cách giải từng bước:**
1. Đạo hàm cấp một (từng số hạng):
   - $(5x^4)' = 5 \cdot 4x^3 = 20x^3$
   - $(-3x^2)' = -3 \cdot 2x = -6x$
   - $(-3x)' = -3$
   - $(7)' = 0$

   Vậy $f'(x) = 20x^3 - 6x - 3$.
2. Đạo hàm cấp hai (đạo hàm tiếp $f'$):
   - $(20x^3)' = 60x^2$
   - $(-6x)' = -6$
   - $(-3)' = 0$

   Vậy $f''(x) = 60x^2 - 6$.

**Lỗi dễ mắc:** giữ lại hằng số $-3$ ở bước cấp hai (đạo hàm của hằng số bằng 0).
:::
::::

:::: cau Câu 123 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Đạo hàm cấp hai của hàm số $f(t) = t(2t - 1)^2$ là:

::: pa
- A. $24t + 8$
- B. $20t - 8$
- C. $24t - 8$
- D. $8(t - 18)$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Khai triển: $(2t - 1)^2 = 4t^2 - 4t + 1$, nên $f(t) = t(4t^2 - 4t + 1) = 4t^3 - 4t^2 + t$.
2. Đạo hàm cấp một: $f'(t) = 12t^2 - 8t + 1$.
3. Đạo hàm cấp hai: $f''(t) = 24t - 8$.

**Vì sao các phương án khác sai:**
- A. $24t + 8$: sai dấu hằng số; $(-8t)' = -8$ chứ không phải $+8$.
- B. $20t - 8$: sai hệ số; $(12t^2)' = 24t$, không phải $20t$.
- D. $8(t - 18) = 8t - 144$: không ứng với phép tính đúng nào.

**Lỗi dễ mắc:** khai triển $(2t - 1)^2$ thành $4t^2 - 1$ (thiếu $-4t$) hoặc $4t^2 + 1$; đạo hàm tích $t \cdot (2t-1)^2$ thành $1 \cdot 2(2t - 1) \cdot 2$ (nhân đạo hàm hai thừa số).
:::
::::

### Lỗi hay gặp

- Khai triển $(a - b)^2$ thiếu số hạng giữa: $(3t - 2)^2 = 9t^2 - 12t + 4$, không phải $9t^2 + 4$.
- Dừng ở $f'$: đề hỏi đạo hàm cấp hai thì phải đạo hàm thêm một lần nữa.
- Đạo hàm lần hai quên nhân số mũ ($27t^2 \to 54t$, không phải $27t$).

::: luyen Luyện thêm dạng 2.4.a (bài biên soạn)
**Câu L-2.4.a.1.** Đạo hàm cấp hai của $f(t) = t(3t - 2)^2$ là:

- A. $54t + 24$
- B. $27t - 24$
- C. $54t - 24$
- D. $54t$

**Đáp án:** C.

1. Khai triển: $(3t - 2)^2 = 9t^2 - 12t + 4$, nên $f(t) = 9t^3 - 12t^2 + 4t$.
2. $f'(t) = 27t^2 - 24t + 4$.
3. $f''(t) = 54t - 24$.

Nhiễu: A sai dấu số hạng $-24$; B quên nhân số mũ 2 khi đạo hàm $27t^2$; D khai triển thiếu $-12t$.
:::

## Dạng 2.4.b. Ý nghĩa đạo hàm cấp hai: tốc độ của tốc độ

*(thuộc chủ đề 2.4)*

::: kien_thuc
**Ba tầng ý nghĩa** khi $Q(t)$ là sản lượng làm được sau $t$ giờ:
- $Q(t)$: đã làm được bao nhiêu sản phẩm (đơn vị).
- $Q'(t)$: **tốc độ sản xuất**, mỗi giờ làm thêm bao nhiêu (đơn vị mỗi giờ).
- $Q''(t)$: **tốc độ thay đổi của tốc độ sản xuất**: tốc độ đang nhanh lên hay chậm lại (đơn vị mỗi giờ, mỗi giờ).

So sánh với xe chạy: $Q$ là quãng đường, $Q'$ là vận tốc, $Q''$ là gia tốc (đạp ga hay phanh).

**Đọc dấu:**
- $Q''(t) < 0$: tốc độ sản xuất đang **giảm** (công nhân mệt dần). Sản lượng $Q$ vẫn có thể đang tăng nếu $Q'(t) > 0$.
- $Q''(t) > 0$: tốc độ sản xuất đang tăng.

**Câu chữ trong đề cần nhận ra:** "tốc độ sản xuất … thay đổi với tốc độ", "tốc độ thay đổi của tốc độ thay đổi dân số" luôn là **đạo hàm cấp hai**.

**Đổi giờ đồng hồ sang $t$:** bắt đầu lúc 8 giờ sáng thì 9 giờ là $t = 1$, 11 giờ là $t = 3$.

**"Năm thứ ba"** là khoảng từ $t = 2$ đến $t = 3$ (năm thứ nhất là từ 0 đến 1). "Tháng đầu tiên của năm thứ ba" bắt đầu tại $t = 2$, kéo dài $\Delta t = \frac{1}{12}$ năm.

**Ước lượng thay đổi nhỏ** (học kỹ ở Bài 3): một đại lượng $F$ thay đổi khoảng $F'(t) \cdot \Delta t$ khi $t$ tăng thêm $\Delta t$. Áp dụng cho $F = P'$ (tốc độ thay đổi dân số): $\Delta P' \approx P''(t) \cdot \Delta t$.
:::

::: cong_thuc
$$
\text{Tốc độ sản xuất} = Q'(t), \qquad \text{tốc độ thay đổi của tốc độ sản xuất} = Q''(t)
$$

$$
\Delta P' \approx P''(t_0)\,\Delta t
$$

Đơn vị của $Q''$: (đơn vị của $Q$) mỗi giờ, mỗi giờ. $\Delta t$: khoảng thời gian (đổi tháng sang năm: 1 tháng $= \frac{1}{12}$ năm).
:::

::: nhan_dien
- **Từ khóa:** "tốc độ … thay đổi với tốc độ", "tốc độ thay đổi của tốc độ", "đơn vị mỗi giờ, mỗi giờ", "nghìn người/năm$^2$".
- **Các bước:**
  1. Đổi giờ hoặc năm sang $t$ (trừ mốc bắt đầu).
  2. Tính $Q'(t)$, rồi $Q''(t)$.
  3. Đề hỏi tốc độ sản xuất thì thay vào $Q'$; hỏi tốc độ của tốc độ thì thay vào $Q''$.
  4. Đề hỏi "thay đổi xấp xỉ bao nhiêu trong một khoảng $\Delta t$" thì nhân $Q''(t_0) \cdot \Delta t$.
:::

::: vi_du
**Ví dụ 1 (dễ).** $Q(t) = -t^3 + 3t^2 + 10t$, bắt đầu lúc 7 giờ. Lúc 9 giờ ($t = 2$): $Q'(t) = -3t^2 + 6t + 10$, $Q'(2) = -12 + 12 + 10 = 10$ đơn vị/giờ. $Q''(t) = -6t + 6$, $Q''(2) = -6$: tốc độ sản xuất đang giảm 6 đơn vị/giờ mỗi giờ.

**Ví dụ 2.** $P(t) = t^3 + 2t$ (nghìn người). Tốc độ thay đổi dân số thay đổi xấp xỉ bao nhiêu trong tháng đầu của năm thứ hai? Năm thứ hai bắt đầu tại $t = 1$. $P''(t) = 6t$, $P''(1) = 6$. $\Delta P' \approx 6 \cdot \frac{1}{12} = 0.5$ nghìn người/năm$^2$.
:::

![Sản lượng Q(t) và tốc độ sản xuất Q'(t)](../hinh/b02-cap-hai.png)

*Nhìn vào đâu (câu 19): bên trái, độ dốc của $Q$ tại $t = 3$ là $Q'(3) = 33$ (tốc độ sản xuất). Bên phải là đồ thị của chính $Q'(t)$; độ dốc của nó tại $t = 3$ là $Q''(3) = -6$, đường đang đi xuống: công nhân vẫn làm thêm sản phẩm nhưng mỗi giờ chậm hơn.*

### Giải toàn bộ câu ngân hàng thuộc dạng 2.4.b (4 câu)

:::: cau Câu 19 · Ví dụ 10, Bài 2 · 📖 Ví dụ bài giảng
Một nghiên cứu về hiệu quả sản xuất tại một nhà máy cho thấy, trung bình một công nhân đến làm việc lúc 8 giờ sáng sẽ sản xuất được $Q(t) = -t^3 + 6t^2 + 24t$ đơn vị sản phẩm $t$ giờ sau đó.

a) Tính tốc độ sản xuất của công nhân tại thời điểm 11 giờ sáng

b) Tốc độ sản xuất của công nhân ở thời điểm 11 giờ sáng thay đổi với tốc độ bằng bao nhiêu?

::: giai
**Kết quả:** a) $R(3) = Q'(3) = 33$ đơn vị mỗi giờ. b) $R'(3) = Q''(3) = -6$ đơn vị mỗi giờ, mỗi giờ.

**Cách giải từng bước:**

**a)** 1. Tốc độ sản xuất là đạo hàm cấp một: $R(t) = Q'(t) = -3t^2 + 12t + 24$.

2. 11 giờ sáng là 3 giờ sau 8 giờ sáng, nên $t = 11 - 8 = 3$.

3. $R(3) = -3 \cdot 3^2 + 12 \cdot 3 + 24 = -27 + 36 + 24 = 33$ đơn vị mỗi giờ.

**b)** 1. Tốc độ thay đổi của tốc độ sản xuất là đạo hàm của $R(t)$, tức đạo hàm cấp hai của $Q$: $R'(t) = Q''(t) = -6t + 12$.

2. $R'(3) = -6 \cdot 3 + 12 = -18 + 12 = -6$ đơn vị mỗi giờ, mỗi giờ.

3. Kết luận (bổ sung): lúc 11 giờ sáng tốc độ sản xuất đang giảm khoảng 6 đơn vị/giờ mỗi giờ (sản lượng vẫn tăng vì $Q'(3) = 33 > 0$).

**Lỗi dễ mắc:** lấy $t = 11$; tính $Q(3)$ (sản lượng) thay vì $Q'(3)$; hiểu $R'(3) < 0$ là "sản lượng giảm".
:::
::::

:::: cau Câu 124 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Một nghiên cứu về hiệu quả làm việc tại một ca sáng ở một nhà máy chỉ ra rằng, $t$ giờ sau khi bắt đầu làm việc vào lúc 8 giờ sáng, một công nhân điển hình sẽ sản xuất được $Q(t) = -t^3 + 9t^2 + 15t$ đơn vị sản phẩm. Tốc độ sản xuất của công nhân vào thời điểm 9 giờ sáng thay đổi với tốc độ là:

::: pa
- A. 10 đơn vị mỗi giờ, mỗi giờ
- B. 12 đơn vị mỗi giờ, mỗi giờ
- C. 20 đơn vị mỗi giờ, mỗi giờ
- D. 15 đơn vị mỗi giờ, mỗi giờ
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. "Tốc độ sản xuất … thay đổi với tốc độ" là đạo hàm cấp hai $Q''(t)$.
2. $Q'(t) = -3t^2 + 18t + 15$ (tốc độ sản xuất).
3. $Q''(t) = -6t + 18$.
4. 9 giờ sáng là 1 giờ sau 8 giờ, nên $t = 1$.
5. $Q''(1) = -6 \cdot 1 + 18 = 12$ đơn vị mỗi giờ, mỗi giờ.

**Vì sao các phương án khác sai:**
- A. 10 và C. 20: không ứng với phép tính đúng nào (nếu nhầm $t = 9$ thì $Q''(9) = -36$; nếu tính tốc độ sản xuất $Q'(1) = 30$; cả hai đều không có trong phương án).
- D. 15: đó là $Q'(0) = 15$ (tốc độ sản xuất lúc 8 giờ), nhầm cả đạo hàm cấp và thời điểm.

**Lỗi dễ mắc:** dừng ở $Q'(1) = 30$; lấy $t = 9$.
:::
::::

:::: cau Câu 166 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Một nghiên cứu về hiệu quả làm việc tại một ca sáng ở một nhà máy chỉ ra rằng, $t$ giờ sau khi bắt đầu làm việc vào lúc 8 giờ sáng, một công nhân điển hình sẽ sản xuất được $Q(t) = -t^3 + 9t^2 + 15t$ đơn vị sản phẩm. Tốc độ sản xuất của công nhân vào thời điểm 9 giờ sáng thay đổi với tốc độ là:

::: pa
- A. 10 đơn vị mỗi giờ, mỗi giờ
- B. 12 đơn vị mỗi giờ, mỗi giờ
- C. 20 đơn vị mỗi giờ, mỗi giờ
- D. 15 đơn vị mỗi giờ, mỗi giờ
:::

::: giai
**Đáp án: B.**

(Câu này giống hệt câu 124, gặp lại trong lần luyện tổng hợp 1.)

**Cách giải từng bước:**
1. $Q'(t) = -3t^2 + 18t + 15$; $Q''(t) = -6t + 18$.
2. 9 giờ sáng: $t = 9 - 8 = 1$.
3. $Q''(1) = -6 + 18 = 12$ đơn vị mỗi giờ, mỗi giờ.

**Vì sao các phương án khác sai:**
- A. 10 và C. 20: không khớp phép tính đúng nào.
- D. 15: là $Q'(0)$, tốc độ sản xuất lúc 8 giờ.

**Lỗi dễ mắc:** tính $Q'(1) = 30$ (chỉ là tốc độ sản xuất, chưa phải tốc độ thay đổi của nó).
:::
::::

:::: cau Câu 260 · Đề mẫu 3 — Từ xa · 📘 ĐỀ MẪU
Một dự án về dân số ước lượng được rằng $t$ năm sau kể từ thời điểm hiện tại, dân số ở một khu vực là $P(t) = -t^3 + 9t^2 + 48t + 200$ nghìn người. Tốc độ thay đổi của dân số thay đổi xấp xỉ bao nhiêu trong tháng đầu tiên của năm thứ ba?

::: pa
- A. Tăng $0{,}40$ (nghìn người/năm$^2$)
- B. Tăng $0{,}50$ (nghìn người/năm$^2$)
- C. Tăng $0{,}60$ (nghìn người/năm$^2$)
- D. Tăng $0{,}30$ (nghìn người/năm$^2$)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. "Tốc độ thay đổi của dân số" là $P'(t)$. Hỏi $P'$ **thay đổi** bao nhiêu, nên cần đạo hàm của $P'$, tức $P''$.
2. $P'(t) = -3t^2 + 18t + 48$; $P''(t) = -6t + 18$.
3. Năm thứ ba là khoảng từ $t = 2$ đến $t = 3$. Tháng đầu tiên của năm thứ ba bắt đầu tại $t = 2$, dài $\Delta t = \dfrac{1}{12}$ năm.
4. $P''(2) = -12 + 18 = 6$.
5. Ước lượng:

$$
\Delta P' \approx P''(2) \cdot \Delta t = 6 \cdot \frac{1}{12} = 0.5
$$

6. Kết luận: tốc độ thay đổi dân số tăng khoảng $0{,}50$ (nghìn người/năm$^2$).

(Kiểm tra: tính đúng $P'(2 + \frac{1}{12}) - P'(2) \approx 0.479$, gần 0.50; phương án gần nhất vẫn là B.)

**Vì sao các phương án khác sai:**
- A. 0.40, C. 0.60, D. 0.30: không ứng với $P''(2) \cdot \frac{1}{12}$. Nếu dùng nhầm $t = 3$ thì $P''(3) = 0$ (không thay đổi), cũng không có trong phương án; nếu dùng $P'(2) = 72$ nhân $\frac{1}{12}$ được 6, sai đại lượng.

**Lỗi dễ mắc:** lấy $t = 3$ cho "năm thứ ba"; dùng $P'$ thay vì $P''$; quên đổi 1 tháng thành $\frac{1}{12}$ năm.
:::
::::

### Lỗi hay gặp

- Tính $t$ theo giờ đồng hồ: bắt đầu 7 giờ, hỏi lúc 10 giờ thì $t = 3$, không phải $t = 10$.
- Nhầm đại lượng: "tốc độ sản xuất" là $Q'$; "tốc độ sản xuất thay đổi với tốc độ" là $Q''$.
- Hỏi thay đổi trong một tháng mà $t$ tính theo năm: $\Delta t = \dfrac{1}{12}$, rồi nhân $P''(t_0) \cdot \Delta t$.

::: luyen Luyện thêm dạng 2.4.b (bài biên soạn)
**Câu L-2.4.b.1.** Một công nhân bắt đầu làm lúc 7 giờ sáng, sau $t$ giờ sản xuất được $Q(t) = -t^3 + 6t^2 + 20t$ sản phẩm. Lúc 10 giờ sáng, tốc độ sản xuất thay đổi với tốc độ:

- A. $29$ sản phẩm mỗi giờ
- B. $6$ sản phẩm mỗi giờ, mỗi giờ
- C. $-48$ sản phẩm mỗi giờ, mỗi giờ
- D. $-6$ sản phẩm mỗi giờ, mỗi giờ

**Đáp án:** D.

1. $t = 10 - 7 = 3$.
2. $Q'(t) = -3t^2 + 12t + 20$; $Q''(t) = -6t + 12$.
3. $Q''(3) = -18 + 12 = -6$: tốc độ sản xuất đang giảm 6 sản phẩm mỗi giờ, mỗi giờ.

Nhiễu: A là $Q'(3)$ (tốc độ sản xuất, không phải tốc độ của tốc độ); B sai dấu; C thay $t = 10$.
:::
