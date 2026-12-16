# Bài 5 — Một số ứng dụng của đạo hàm (Phần 2)

::: bang Bài này trong bộ tài liệu
Bài 5 thuộc nhóm kiến thức **"Đạo hàm và tối ưu một biến"** (Bài 2–5). Bài 4 dạy tìm cực trị **tương đối** (so với các điểm lân cận); Bài 5 đi tiếp: tìm giá trị **lớn nhất, nhỏ nhất trên cả một khoảng** và dùng nó cho các bài toán kinh tế (lợi nhuận tối đa, chi phí bình quân tối thiểu, độ co giãn của cầu, bài toán tối ưu thực tế). Đây là nguồn của câu tự luận "bài toán tối ưu kinh tế một biến".

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 5.1.a. Cực trị tuyệt đối trên đoạn đóng | 5.1 | 3 | 38, 144, 264 | 264 (Đề mẫu 2) | — |
| 5.1.b. Cực trị tuyệt đối trên khoảng không đóng | 5.1 | 2 | 39, 271 | — | — |
| 5.2. Lợi nhuận tối đa, chi phí bình quân tối thiểu | 5.2 | 6 | 40, 145, 146, 182, 267, 287 | 267 (Đề mẫu 3) | — |
| 5.3. Độ co giãn của cầu theo giá và doanh thu | 5.3 | 5 | 41, 143, 253, 272, 284 | 253 (Đề mẫu 3) | — |
| 5.4. Bài toán tối ưu hoá ứng dụng | 5.4 | 5 | 42, 43, 142, 261, 290 | 261 (Đề mẫu 1) | — |
| **Tổng** | | **21** | | | |
:::

## Nền tảng cần ôn lại trước khi vào bài

::: kien_thuc
Cả bài chỉ dùng lại bốn kỹ năng của Bài 0, Bài 2 và Bài 4. Đọc lướt nếu đã nhớ.

**1. Đạo hàm của lũy thừa** (Bài 2): $(x^n)' = n\,x^{n-1}$, hằng số có đạo hàm bằng $0$, $(k\,x)' = k$.

- $(2x^3)' = 2 \cdot 3x^2 = 6x^2$.
- Phân số có $x$ ở mẫu: viết lại thành lũy thừa âm. $\dfrac{16}{x} = 16x^{-1}$ nên $\left(\dfrac{16}{x}\right)' = 16 \cdot (-1)x^{-2} = -\dfrac{16}{x^2}$.
- Tương tự $\left(-\dfrac{16}{x^2}\right)' = (-16x^{-2})' = 32x^{-3} = \dfrac{32}{x^3}$.

**2. Quy tắc thương** (Bài 2): với $f(x) = \dfrac{u}{v}$ thì

$$
f'(x) = \frac{u'v - uv'}{v^2}.
$$

**3. Số tới hạn** (Bài 4): là giá trị $x = c$ thuộc tập xác định mà $f'(c) = 0$ hoặc $f'(c)$ không xác định.

**4. Giải phương trình** hay gặp:

- Tích bằng $0$: $(x+2)(x-1) = 0 \Rightarrow x + 2 = 0$ hoặc $x - 1 = 0 \Rightarrow x = -2$ hoặc $x = 1$.
- Phân tích tam thức $x^2 + bx + c$: tìm hai số có tích bằng $c$, tổng bằng $b$. Ví dụ $x^2 + x - 2$: hai số $2$ và $-1$ (tích $-2$, tổng $1$) nên $x^2 + x - 2 = (x+2)(x-1)$.
- $x^2 = 16 \Rightarrow x = 4$ hoặc $x = -4$. $x^3 = 8 \Rightarrow x = 2$ (lập phương chỉ có một nghiệm thực).

**5. Đạo hàm cấp hai** (Bài 4): $f''(x)$ là đạo hàm của $f'(x)$. Tại số tới hạn $c$ có $f'(c) = 0$: $f''(c) > 0$ thì đồ thị "lõm lên" (hình cái chén) nên $c$ là điểm thấp; $f''(c) < 0$ thì "lõm xuống" (cái chén úp) nên $c$ là điểm cao.
:::

## Dạng 5.1.a. Cực trị tuyệt đối trên đoạn đóng (thuộc chủ đề 5.1)

::: kien_thuc
**Cực trị tương đối và cực trị tuyệt đối khác nhau thế nào?**

- **Cực đại tương đối** (Bài 4): điểm cao hơn **các điểm ở gần nó**, giống đỉnh một quả đồi nhỏ.
- **Cực đại tuyệt đối** trên khoảng $I$: giá trị $f(c)$ **lớn nhất trong toàn bộ** khoảng $I$, tức $f(c) \ge f(x)$ với mọi $x$ thuộc $I$. Giống đỉnh cao nhất của cả dãy núi.
- **Cực tiểu tuyệt đối**: giá trị $f(c)$ nhỏ nhất trên toàn bộ $I$: $f(c) \le f(x)$ với mọi $x$ thuộc $I$.
- Gọi chung là **cực trị tuyệt đối**.

**Đoạn đóng** là khoảng có lấy cả hai đầu, viết $a \le x \le b$ hoặc $[a;\, b]$. Hai đầu $x = a$, $x = b$ gọi là **điểm mút**.

**Tính chất giá trị cực biên** (bài giảng): nếu $f$ liên tục trên đoạn đóng $a \le x \le b$ thì $f$ **luôn có** cực đại tuyệt đối và cực tiểu tuyệt đối, và chúng chỉ có thể nằm ở **một điểm mút** hoặc ở **một số tới hạn** bên trong đoạn.

Vì vậy không cần vẽ đồ thị: chỉ cần liệt kê các "ứng viên" (số tới hạn bên trong và hai mút), tính $f$ tại từng ứng viên, rồi so sánh.

Ví dụ nhỏ: trên đoạn $0 \le x \le 3$, hàm $f(x) = x$ tăng đều, không có số tới hạn nào. Lớn nhất là $f(3) = 3$ (mút phải), nhỏ nhất là $f(0) = 0$ (mút trái). Cực trị tuyệt đối nằm ở mút, nên **không được quên mút**.
:::

::: cong_thuc
**Thủ tục 3 bước tìm cực trị tuyệt đối trên đoạn $a \le x \le b$:**

$$
\text{Ứng viên} = \lbrace\, \text{số tới hạn } c \text{ với } a < c < b \,\rbrace \cup \lbrace\, a,\ b \,\rbrace
$$

1. Tính $f'(x)$, giải $f'(x) = 0$ (và tìm chỗ $f'$ không xác định). **Chỉ giữ** nghiệm nằm trong $a < x < b$, **loại** nghiệm nằm ngoài.
2. Tính $f$ tại mọi ứng viên (các số tới hạn đã giữ và hai mút $a$, $b$).
3. Giá trị **lớn nhất** là cực đại tuyệt đối, giá trị **nhỏ nhất** là cực tiểu tuyệt đối.

Ký hiệu: $f'(x)$ là đạo hàm; $a$, $b$ là hai đầu đoạn; $c$ là số tới hạn.
:::

::: nhan_dien
- **Từ khóa:** "cực đại tuyệt đối", "cực tiểu tuyệt đối", "giá trị lớn nhất / nhỏ nhất", kèm điều kiện dạng $a \le x \le b$ (có cả hai dấu "nhỏ hơn hoặc bằng"). Đề hệ thống đôi khi gọi đoạn đóng là "khoảng $1 \le x \le 5$", chỉ cần nhìn dấu $\le$ ở hai đầu.
- **Đề yêu cầu:** giá trị (hoặc vị trí) lớn nhất, nhỏ nhất của $f$ trên đoạn.
- **Phương pháp:** thủ tục 3 bước ở trên.
- **Các bước giải:**
  1. Tính $f'(x)$, đặt nhân tử chung, phân tích thành tích.
  2. Giải $f'(x) = 0$, gạch bỏ nghiệm ngoài đoạn.
  3. Lập danh sách: mút trái, các số tới hạn còn lại, mút phải. Thay từng số vào $f$, viết rõ phép tính.
  4. Khoanh số lớn nhất và nhỏ nhất, kết luận.
:::

::: vi_du
**Ví dụ 1 (dễ).** Tìm cực trị tuyệt đối của $f(x) = x^2 - 4x + 1$ trên $0 \le x \le 5$.

1. $f'(x) = 2x - 4$. Giải $2x - 4 = 0 \Rightarrow 2x = 4 \Rightarrow x = 2$. Số $2$ nằm trong $0 < x < 5$: giữ.
2. Thay số:
   - $f(0) = 0 - 0 + 1 = 1$.
   - $f(2) = 4 - 8 + 1 = -3$.
   - $f(5) = 25 - 20 + 1 = 6$.
3. So sánh $1$, $-3$, $6$: lớn nhất $6$ tại $x = 5$ (mút), nhỏ nhất $-3$ tại $x = 2$.

**Ví dụ 2 (có nghiệm phải loại).** Tìm cực trị tuyệt đối của $f(x) = x^3 - 3x$ trên $0 \le x \le 3$.

1. $f'(x) = 3x^2 - 3 = 3(x^2 - 1) = 3(x-1)(x+1)$. Giải $f'(x) = 0 \Rightarrow x = 1$ hoặc $x = -1$.
2. $x = -1$ không nằm trong $0 < x < 3$: **loại**. Giữ $x = 1$.
3. Thay số: $f(0) = 0$; $f(1) = 1 - 3 = -2$; $f(3) = 27 - 9 = 18$.
4. Cực đại tuyệt đối $f(3) = 18$, cực tiểu tuyệt đối $f(1) = -2$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 5.1.a (3 câu)

:::: cau Câu 38 · Ví dụ 1, Bài 5 · 📖 Ví dụ bài giảng
Tìm cực đại tuyệt đối và cực tiểu tuyệt đối của hàm: $f(x) = 2x^3 + 3x^2 - 12x - 7$ trên đoạn $-3 \le x \le 0$.

::: giai
**Kết quả:** cực đại tuyệt đối $f(-2) = 13$; cực tiểu tuyệt đối $f(0) = -7$.

**Cách giải từng bước:**

1. Đạo hàm từng số hạng: $(2x^3)' = 6x^2$, $(3x^2)' = 6x$, $(-12x)' = -12$, $(-7)' = 0$. Vậy

$$
f'(x) = 6x^2 + 6x - 12 = 6(x^2 + x - 2) = 6(x+2)(x-1).
$$

2. Giải $f'(x) = 0$: $x + 2 = 0 \Rightarrow x = -2$; $x - 1 = 0 \Rightarrow x = 1$.
3. Kiểm tra vị trí: $x = -2$ nằm trong $-3 < x < 0$ nên giữ. $x = 1$ lớn hơn $0$, nằm **ngoài** đoạn nên **loại**.
4. Tính $f$ tại các ứng viên $x = -3$, $x = -2$, $x = 0$:

$$
\begin{aligned}
f(-3) &= 2(-27) + 3(9) - 12(-3) - 7 = -54 + 27 + 36 - 7 = 2,\\
f(-2) &= 2(-8) + 3(4) - 12(-2) - 7 = -16 + 12 + 24 - 7 = 13,\\
f(0) &= 0 + 0 - 0 - 7 = -7.
\end{aligned}
$$

5. So sánh $2$, $13$, $-7$: lớn nhất là $13$ (tại $x = -2$), nhỏ nhất là $-7$ (tại $x = 0$, mút phải).

![Đồ thị câu 38 trên đoạn từ -3 đến 0](../hinh/b05-c38-doan.png)

*Nhìn vào đâu: phần đường xanh đậm là đoạn đang xét. Đỉnh $(-2;\, 13)$ là điểm cao nhất của đoạn. Điểm thấp nhất không phải đáy $x = 1$ (nằm ngoài đoạn, nét đứt) mà là mút phải $(0;\, -7)$.*

**Lỗi dễ mắc:**
- Tính cả $f(1) = 2 + 3 - 12 - 7 = -14$ rồi chọn $-14$ làm cực tiểu, trong khi $x = 1$ không thuộc đoạn.
- Quên mút $x = 0$ nên không thấy giá trị nhỏ nhất $-7$.
- Sai dấu khi lũy thừa số âm: $(-3)^3 = -27$, $(-3)^2 = 9$.
:::
::::

:::: cau Câu 144 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Trong các kết luận sau, kết luận nào đúng khi giải bài toán tìm cực trị tuyệt đối của hàm số $f(x) = x^3 - 6x^2 + 9x + 1$ trên khoảng $1 \le x \le 5$?

::: pa
- A. Cực đại tuyệt đối là $f(5)$ và cực tiểu tuyệt đối là $f(3)$
- B. Cực đại tuyệt đối là $f(5)$ và cực tiểu tuyệt đối là $f(1)$
- C. Cực đại tuyệt đối là $f(3)$ và cực tiểu tuyệt đối là $f(1)$
- D. Cực đại tuyệt đối là $f(1)$ và không có cực tiểu tuyệt đối
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. "Khoảng $1 \le x \le 5$" có dấu $\le$ ở hai đầu nên là **đoạn đóng**: dùng thủ tục 3 bước.
2. $f'(x) = 3x^2 - 12x + 9 = 3(x^2 - 4x + 3) = 3(x-1)(x-3)$ (hai số $-1$, $-3$ có tích $3$, tổng $-4$).
3. $f'(x) = 0 \Rightarrow x = 1$ hoặc $x = 3$. Số $x = 1$ trùng mút trái, $x = 3$ nằm bên trong. Ứng viên: $x = 1$, $x = 3$, $x = 5$.
4. Thay số:

$$
\begin{aligned}
f(1) &= 1 - 6 + 9 + 1 = 5,\\
f(3) &= 27 - 54 + 27 + 1 = 1,\\
f(5) &= 125 - 150 + 45 + 1 = 21.
\end{aligned}
$$

5. Lớn nhất $21 = f(5)$, nhỏ nhất $1 = f(3)$.

![Đồ thị câu 144 trên đoạn từ 1 đến 5](../hinh/b05-c144-doan.png)

*Nhìn vào đâu: đáy $(3;\, 1)$ là điểm thấp nhất của đoạn; điểm cao nhất là mút phải $(5;\, 21)$, cao hơn hẳn $f(1) = 5$.*

**Vì sao các phương án khác sai:**
- B. $f(1) = 5$ lớn hơn $f(3) = 1$, nên $f(1)$ không phải nhỏ nhất.
- C. $f(3) = 1$ là giá trị nhỏ nhất, không thể là cực đại. Phương án này thường do chỉ xét hai số tới hạn $1$, $3$ mà quên mút $x = 5$.
- D. Trên đoạn đóng, hàm liên tục **luôn có** cả cực đại và cực tiểu tuyệt đối; hơn nữa $f(1) = 5$ nhỏ hơn $f(5) = 21$.

**Lỗi dễ mắc:** quên tính giá trị tại mút $x = 5$; nghĩ rằng "khoảng" là khoảng mở trong khi đề viết dấu $\le$.
:::
::::

:::: cau Câu 264 · Đề mẫu 2 — Từ xa, câu 9 · 📘 ĐỀ MẪU
Tìm cực đại tuyệt đối và cực tiểu tuyệt đối của hàm $f(x) = x^3 - 3x^2 - 9x + 5$ trên đoạn $-2 \le x \le 1$.

::: giai
**Kết quả:** cực đại tuyệt đối $f(-1) = 10$; cực tiểu tuyệt đối $f(1) = -6$.

**Cách giải từng bước:**

1. $f'(x) = 3x^2 - 6x - 9 = 3(x^2 - 2x - 3) = 3(x-3)(x+1)$ (hai số $-3$ và $1$ có tích $-3$, tổng $-2$).
2. $f'(x) = 0 \Rightarrow x = 3$ hoặc $x = -1$.
3. $x = 3$ nằm ngoài đoạn $-2 \le x \le 1$: **loại**. $x = -1$ nằm trong: giữ.
4. Ứng viên $x = -2$, $x = -1$, $x = 1$:

$$
\begin{aligned}
f(-2) &= -8 - 12 + 18 + 5 = 3,\\
f(-1) &= -1 - 3 + 9 + 5 = 10,\\
f(1) &= 1 - 3 - 9 + 5 = -6.
\end{aligned}
$$

5. Lớn nhất $10$ tại $x = -1$; nhỏ nhất $-6$ tại $x = 1$.

![Đồ thị câu 264 trên đoạn từ -2 đến 1](../hinh/b05-c264-doan.png)

*Nhìn vào đâu: đỉnh $(-1;\, 10)$ là cao nhất; điểm thấp nhất là mút phải $(1;\, -6)$. Đáy của đường cong ở $x = 3$ nằm ngoài đoạn nên không được tính.*

Bài giải theo kiểu đi thi: xem PDF2, phần tối ưu một biến.

**Lỗi dễ mắc:**
- Tính cả $f(3) = 27 - 27 - 27 + 5 = -22$ và chọn $-22$ làm cực tiểu.
- Tính sai $f(-2)$ do dấu: $(-2)^3 = -8$, $-3(-2)^2 = -12$, $-9(-2) = +18$.
:::
::::

### Lỗi hay gặp

- Giữ điểm tới hạn nằm **ngoài** đoạn (như $x = -1$ khi đoạn là $[0;\, 4]$): phải loại.
- Quên tính giá trị tại hai đầu mút; cực trị tuyệt đối hay nằm ở đầu mút.
- So sánh các giá trị $x$ thay vì so sánh các giá trị $f(x)$.

::: luyen Luyện thêm dạng 5.1.a (bài biên soạn)
**Câu L-5.1.a.1.** Cực trị tuyệt đối của $f(x) = x^3 - 3x^2 - 9x + 4$ trên đoạn $0 \le x \le 4$ là:

- A. Cực đại tuyệt đối $f(4)$, cực tiểu tuyệt đối $f(3)$
- B. Cực đại tuyệt đối $f(-1)$, cực tiểu tuyệt đối $f(3)$
- C. Cực đại tuyệt đối $f(0)$, cực tiểu tuyệt đối $f(3)$
- D. Cực đại tuyệt đối $f(0)$, cực tiểu tuyệt đối $f(4)$

**Đáp án:** C.

1. $f'(x) = 3(x - 3)(x + 1) = 0 \Rightarrow x = 3$ (thuộc đoạn) hoặc $x = -1$ (loại, ngoài đoạn).
2. Tính: $f(0) = 4$; $f(3) = 27 - 27 - 27 + 4 = -23$; $f(4) = 64 - 48 - 36 + 4 = -16$.
3. Lớn nhất là $f(0) = 4$, nhỏ nhất là $f(3) = -23$.

Nhiễu: B dùng điểm $x = -1$ ngoài đoạn; A coi đầu mút phải luôn lớn nhất; D bỏ sót điểm tới hạn $x = 3$.
:::

## Dạng 5.1.b. Cực trị tuyệt đối trên khoảng không đóng (thuộc chủ đề 5.1)

::: kien_thuc
Khi khoảng **không đóng** (ví dụ $x > 0$, $x < 0$, $0 < x < 5$), không có hai mút để so sánh và hàm **có thể không có** cực đại hoặc cực tiểu tuyệt đối.

Ví dụ nhỏ: $f(x) = \dfrac{1}{x}$ trên $x > 0$. Khi $x$ càng gần $0$ thì $f$ càng lớn (không có lớn nhất); khi $x$ càng lớn thì $f$ càng gần $0$ nhưng không bao giờ bằng $0$ (không có nhỏ nhất). Hàm này không có cực trị tuyệt đối nào.

**Kiểm tra cực trị tuyệt đối bằng đạo hàm cấp hai** (bài giảng): nếu trên khoảng $I$ hàm $f$ liên tục và chỉ có **duy nhất một** số tới hạn $c$, với $f'(c) = 0$, thì:

- $f''(c) > 0$: $f(c)$ là **cực tiểu tuyệt đối** trên $I$.
- $f''(c) < 0$: $f(c)$ là **cực đại tuyệt đối** trên $I$.

Lý do dễ hiểu: chỉ có một chỗ đổi chiều. Nếu đó là đáy thì hai bên đều đi lên, không chỗ nào thấp hơn đáy.

Muốn biết "có cực trị còn lại không", xem hàm đi về đâu ở hai đầu khoảng: nếu đi lên vô hạn thì không có cực đại tuyệt đối; nếu đi xuống vô hạn thì không có cực tiểu tuyệt đối.
:::

::: cong_thuc
Điều kiện: $c$ là số tới hạn **duy nhất** của $f$ trên $I$ và $f'(c) = 0$.

$$
f''(c) > 0 \;\Rightarrow\; f(c) = \text{cực tiểu tuyệt đối}, \qquad f''(c) < 0 \;\Rightarrow\; f(c) = \text{cực đại tuyệt đối}.
$$

Hai đạo hàm hay dùng trong dạng này (với $k$ là hằng số):

$$
\left(\frac{k}{x}\right)' = -\frac{k}{x^2}, \qquad \left(-\frac{k}{x^2}\right)' = \frac{2k}{x^3}.
$$
:::

::: nhan_dien
- **Từ khóa:** "cực trị tuyệt đối" kèm điều kiện $x > 0$, $x < 0$ hoặc khoảng có dấu $<$ ở đầu; hàm thường có dạng $ax + \dfrac{b}{x}$ hoặc $x^2 + \dfrac{b}{x}$.
- **Đề yêu cầu:** kết luận có cực đại / cực tiểu tuyệt đối hay không, giá trị bao nhiêu.
- **Phương pháp:** đạo hàm cấp hai tại số tới hạn duy nhất, cộng xét hai đầu khoảng.
- **Các bước giải:**
  1. Tính $f'(x)$, giải $f'(x) = 0$, giữ nghiệm thuộc khoảng; kiểm tra chỉ còn **một** nghiệm.
  2. Tính $f''(x)$ rồi $f''(c)$, xem dấu.
  3. Kết luận loại cực trị tuyệt đối; tính $f(c)$ nếu đề hỏi giá trị.
  4. Xét hàm ở hai đầu khoảng để kết luận loại còn lại không tồn tại.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Tìm cực trị tuyệt đối của $f(x) = x + \dfrac{9}{x}$ trên $x > 0$.

1. $f'(x) = 1 - \dfrac{9}{x^2}$. Giải $1 - \dfrac{9}{x^2} = 0 \Rightarrow \dfrac{9}{x^2} = 1 \Rightarrow x^2 = 9 \Rightarrow x = 3$ hoặc $x = -3$. Chỉ giữ $x = 3$ (vì $x > 0$). Số tới hạn duy nhất.
2. $f''(x) = \dfrac{18}{x^3}$, nên $f''(3) = \dfrac{18}{27} = \dfrac{2}{3} > 0$.
3. Vậy $f(3) = 3 + 3 = 6$ là cực tiểu tuyệt đối.
4. Khi $x$ gần $0$ thì $\dfrac{9}{x}$ rất lớn; khi $x$ rất lớn thì $x$ rất lớn. Hàm tăng vô hạn ở hai đầu nên không có cực đại tuyệt đối.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 5.1.b (2 câu)

:::: cau Câu 39 · Ví dụ 2, Bài 5 · 📖 Ví dụ bài giảng
Tìm cực đại tuyệt đối và cực tiểu tuyệt đối (nếu có) của hàm: $f(x) = x^2 + \dfrac{16}{x}$ trên khoảng $x > 0$.

::: giai
**Kết quả:** $f(2) = 12$ là cực tiểu tuyệt đối; hàm không có cực đại tuyệt đối.

**Cách giải từng bước:**

1. Khoảng $x > 0$ không đóng: dùng kiểm tra bằng đạo hàm cấp hai.
2. Viết $f(x) = x^2 + 16x^{-1}$. Đạo hàm:

$$
f'(x) = 2x - 16x^{-2} = 2x - \frac{16}{x^2}.
$$

3. Giải $f'(x) = 0$:

$$
2x - \frac{16}{x^2} = 0 \;\Rightarrow\; 2x = \frac{16}{x^2} \;\Rightarrow\; 2x^3 = 16 \;\Rightarrow\; x^3 = 8 \;\Rightarrow\; x = 2.
$$

   Đây là số tới hạn duy nhất trên $x > 0$ ($x = 0$ làm $f'$ không xác định nhưng không thuộc khoảng).
4. Đạo hàm cấp hai: $f''(x) = 2 + 32x^{-3} = 2 + \dfrac{32}{x^3}$. Thay $x = 2$: $f''(2) = 2 + \dfrac{32}{8} = 2 + 4 = 6 > 0$.
5. Vậy cực tiểu tuyệt đối tại $x = 2$: $f(2) = 2^2 + \dfrac{16}{2} = 4 + 8 = 12$.
6. Khi $x \to 0^{+}$ thì $\dfrac{16}{x}$ tăng vô hạn; khi $x \to +\infty$ thì $x^2$ tăng vô hạn. Vậy không có cực đại tuyệt đối.

![Đồ thị câu 39](../hinh/b05-c39-khoang-mo.png)

*Nhìn vào đâu: đường cong có duy nhất một đáy $(2;\, 12)$, hai nhánh đều đi lên mãi, nên chỉ có giá trị nhỏ nhất, không có giá trị lớn nhất.*

**Lỗi dễ mắc:**
- Kết luận "có cực đại tuyệt đối" chỉ vì thấy có cực tiểu.
- Đạo hàm sai $\dfrac{16}{x}$ thành $16$ hoặc $\dfrac{16}{x^2}$ (thiếu dấu trừ).
- Dùng đạo hàm cấp hai mà không kiểm tra số tới hạn là duy nhất.
:::
::::

:::: cau Câu 271 · Hệ thống — LTTN tổng hợp lần 3 · 🖥️ Hệ thống
Trong các kết luận sau, kết luận nào đúng khi giải bài toán tìm cực trị tuyệt đối của hàm số $f(x) = 2x + \dfrac{32}{x}$ trên khoảng $x < 0$?

::: pa
- A. Bài toán không tìm được cả cực đại tuyệt đối và cực tiểu tuyệt đối.
- B. $f(-4)$ không phải là cực trị tuyệt đối của bài toán.
- C. Cực đại tuyệt đối là $f(-4)$ và không có cực tiểu tuyệt đối.
- D. Cực tiểu tuyệt đối là $f(-4)$ và không có cực đại tuyệt đối.
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Khoảng $x < 0$ không đóng: dùng đạo hàm cấp hai.
2. $f(x) = 2x + 32x^{-1} \Rightarrow f'(x) = 2 - \dfrac{32}{x^2}$.
3. Giải $f'(x) = 0$: $2 = \dfrac{32}{x^2} \Rightarrow 2x^2 = 32 \Rightarrow x^2 = 16 \Rightarrow x = 4$ hoặc $x = -4$. Chỉ giữ $x = -4$ (vì $x < 0$). Số tới hạn duy nhất.
4. $f''(x) = \dfrac{64}{x^3}$. Thay $x = -4$: $(-4)^3 = -64$ nên $f''(-4) = \dfrac{64}{-64} = -1 < 0$. Vậy $f(-4)$ là **cực đại tuyệt đối**.
5. Giá trị: $f(-4) = 2(-4) + \dfrac{32}{-4} = -8 - 8 = -16$.
6. Khi $x \to -\infty$: $2x$ giảm vô hạn nên $f$ giảm vô hạn. Khi $x \to 0^{-}$: $\dfrac{32}{x}$ là số âm rất lớn nên $f$ cũng giảm vô hạn. Vậy không có cực tiểu tuyệt đối.

![Đồ thị câu 271](../hinh/b05-c271-khoang-mo.png)

*Nhìn vào đâu: đường cong có một đỉnh duy nhất $(-4;\, -16)$ và đi xuống mãi ở cả hai phía, nên có lớn nhất, không có nhỏ nhất.*

**Vì sao các phương án khác sai:**
- A. Có cực đại tuyệt đối $f(-4) = -16$, nên "không tìm được cả hai" là sai.
- B. $f(-4)$ chính là cực đại tuyệt đối.
- D. Ngược dấu: $f''(-4) = -1$ âm nên là cực đại. Hay sai do tính $(-4)^3 = 64$ (quên dấu âm).

**Lỗi dễ mắc:** quên dấu âm khi lập phương số âm; không xét hai đầu khoảng nên không dám kết luận "không có cực tiểu tuyệt đối".
:::
::::

### Lỗi hay gặp

- Giữ nghiệm nằm ngoài khoảng xét (như $x = -3$ khi xét $x \gt 0$).
- Trên khoảng mở không có đầu mút để so sánh: dùng dấu $f'$ hoặc $f''$ tại điểm tới hạn duy nhất để kết luận cực tiểu (cực đại) tuyệt đối.
- Kết luận có cả cực đại tuyệt đối trong khi hàm tăng vô hạn ở hai đầu khoảng.

::: luyen Luyện thêm dạng 5.1.b (bài biên soạn)
**Câu L-5.1.b.1.** Kết luận nào đúng về cực trị tuyệt đối của $f(x) = 3x + \dfrac{27}{x}$ trên khoảng $x \gt 0$?

- A. Cực đại tuyệt đối là $f(3) = 18$
- B. Cực tiểu tuyệt đối là $f(-3) = -18$
- C. Hàm không có cực trị tuyệt đối
- D. Cực tiểu tuyệt đối là $f(3) = 18$, không có cực đại tuyệt đối

**Đáp án:** D.

1. $f'(x) = 3 - \dfrac{27}{x^2} = 0 \Rightarrow x^2 = 9 \Rightarrow x = 3$ (loại $x = -3$ vì ngoài khoảng).
2. $f''(x) = \dfrac{54}{x^3} \gt 0$ với $x \gt 0$: điểm tới hạn duy nhất là cực tiểu, nên là cực tiểu tuyệt đối.
3. $f(3) = 9 + 9 = 18$. Khi $x \to 0^+$ hoặc $x \to +\infty$, $f \to +\infty$: không có cực đại tuyệt đối.

Nhiễu: B dùng nghiệm $x = -3$ ngoài khoảng; A nhầm loại cực trị (không xét dấu $f''$).
:::

## Dạng 5.2. Lợi nhuận tối đa, chi phí bình quân tối thiểu (chủ đề 5.2)

::: kien_thuc
**Các hàm kinh tế** (nhắc lại Bài 1 và Bài 3), với $q$ là sản lượng:

- Giá bán mỗi đơn vị $p(q)$ (thường giảm khi bán nhiều).
- **Doanh thu** $R(q) = q \cdot p(q)$: số đơn vị nhân giá mỗi đơn vị.
- **Chi phí** $C(q)$. **Lợi nhuận** $P(q) = R(q) - C(q)$.
- **Chi phí bình quân** (chi phí trung bình mỗi đơn vị) $A(q) = \dfrac{C(q)}{q}$.
- "Cận biên" là đạo hàm: doanh thu cận biên $R'(q)$, chi phí cận biên $C'(q)$.

**Hai nguyên lý của phân tích cận biên** (bài giảng):

1. **Lợi nhuận tối đa** khi doanh thu cận biên bằng chi phí cận biên: $R'(q) = C'(q)$, đồng thời $R''(q) < C''(q)$. Ý nghĩa: còn khi bán thêm một đơn vị mang về nhiều tiền hơn chi phí của nó thì cứ sản xuất thêm; dừng lại đúng lúc hai thứ bằng nhau.
2. **Chi phí bình quân tối thiểu** khi chi phí bình quân bằng chi phí cận biên: $A(q) = C'(q)$. Ý nghĩa: đơn vị làm thêm rẻ hơn mức trung bình thì kéo trung bình xuống; khi bằng nhau thì trung bình thấp nhất.

Cả hai nguyên lý thực chất là **đặt đạo hàm bằng 0**: $P'(q) = R'(q) - C'(q) = 0$ và $A'(q) = 0$. Khi quên công thức, cứ lập hàm cần tối ưu rồi cho đạo hàm bằng $0$.

**Đơn vị "nghìn":** nếu đề nói "$q$ nghìn đơn vị" thì $q = 6$ nghĩa là $6{,}000$ đơn vị.

**Hàm theo thời gian** (câu 182, 267): đôi khi đề cho thẳng lợi nhuận hay doanh thu theo thời gian, dạng phân thức. Khi đó chỉ cần đạo hàm bằng quy tắc thương, cho bằng $0$, loại nghiệm âm (thời gian không âm), xét dấu để chắc là cực đại.
:::

::: cong_thuc
$$
R(q) = q \cdot p(q), \qquad P(q) = R(q) - C(q), \qquad A(q) = \frac{C(q)}{q}
$$

**Lợi nhuận tối đa:**

$$
R'(q) = C'(q) \quad \text{và} \quad R''(q) < C''(q)
$$

**Chi phí bình quân tối thiểu:**

$$
A(q) = C'(q) \quad \Longleftrightarrow \quad A'(q) = 0
$$

Ký hiệu: $q$ sản lượng; $p(q)$ giá; $R$ doanh thu; $C$ chi phí; $P$ lợi nhuận; $A$ chi phí bình quân; dấu phẩy là đạo hàm theo $q$.

Mẹo nhớ: lợi nhuận là "**cận biên = cận biên**", chi phí bình quân là "**bình quân = cận biên**".
:::

::: nhan_dien
- **Từ khóa:** "tối đa hóa lợi nhuận", "giá bán $p(q)$", "tổng chi phí $C(q)$"; "tối thiểu hóa chi phí bình quân / chi phí trung bình mỗi tầng / mỗi đơn vị"; "lợi nhuận (doanh thu) đạt cao nhất sau bao nhiêu tháng / tuần".
- **Đề yêu cầu:** sản lượng $q$ (hoặc thời điểm $t$, số tầng $n$) tối ưu, đôi khi kèm giá trị tối ưu.
- **Phương pháp:** lợi nhuận: $R' = C'$; chi phí bình quân: $A = C'$; hàm cho sẵn theo thời gian: đạo hàm bằng $0$.
- **Các bước giải (lợi nhuận):**
  1. Lập $R(q) = q \cdot p(q)$, khai triển.
  2. Tính $R'(q)$, $C'(q)$; giải $R'(q) = C'(q)$.
  3. Kiểm tra $R'' < C''$.
  4. Đổi đơn vị nếu $q$ tính bằng nghìn.
- **Các bước giải (chi phí bình quân):**
  1. Chia từng số hạng của $C(q)$ cho $q$ để được $A(q)$.
  2. Giải $A(q) = C'(q)$ (hoặc $A'(q) = 0$), loại nghiệm âm.
  3. Nếu biến phải nguyên (số tầng) mà nghiệm lẻ: so $A$ tại hai số nguyên kề.
:::

::: vi_du
**Ví dụ 1 (tài liệu biên soạn).** Giá bán $p(q) = 20 - q$, chi phí $C(q) = q^2 + 4q + 10$. Tìm $q$ để lợi nhuận tối đa và $q$ để chi phí bình quân tối thiểu.

*Lợi nhuận:*
1. $R(q) = q(20 - q) = 20q - q^2$.
2. $R'(q) = 20 - 2q$; $C'(q) = 2q + 4$.
3. $R' = C' \Rightarrow 20 - 2q = 2q + 4 \Rightarrow 20 - 4 = 2q + 2q \Rightarrow 16 = 4q \Rightarrow q = 4$.
4. Kiểm tra: $R''(q) = -2$, $C''(q) = 2$, mà $-2 < 2$: đúng là tối đa.

*Chi phí bình quân:*
1. $A(q) = \dfrac{q^2 + 4q + 10}{q} = q + 4 + \dfrac{10}{q}$.
2. $A = C' \Rightarrow q + 4 + \dfrac{10}{q} = 2q + 4 \Rightarrow \dfrac{10}{q} = q \Rightarrow q^2 = 10 \Rightarrow q = \sqrt{10} \approx 3.16$.

**Ví dụ 2 (tài liệu biên soạn).** Lợi nhuận theo thời gian $P(t) = \dfrac{10t}{t^2 + 4}$, $t \ge 0$. Khi nào lớn nhất?

1. Quy tắc thương với $u = 10t$, $u' = 10$, $v = t^2 + 4$, $v' = 2t$:

$$
P'(t) = \frac{10(t^2 + 4) - 10t \cdot 2t}{(t^2+4)^2} = \frac{10t^2 + 40 - 20t^2}{(t^2+4)^2} = \frac{40 - 10t^2}{(t^2+4)^2}.
$$

2. $P'(t) = 0 \Rightarrow 40 - 10t^2 = 0 \Rightarrow t^2 = 4 \Rightarrow t = 2$ (loại $t = -2$).
3. $P(2) = \dfrac{20}{8} = 2.5$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 5.2 (6 câu)

:::: cau Câu 40 · Ví dụ 3, Bài 5 · 📖 Ví dụ bài giảng
Adam Goodman xác định rằng khi $q$ nghìn đơn vị một loại sản phẩm được sản xuất mỗi tháng, nhà máy của anh ấy có thể bán toàn bộ số sản phẩm đó với giá $p(q) = 22.2 - 1.2q$ đô la mỗi đơn vị. Tổng chi phí để sản xuất $q$ đơn vị đó là: $C(q) = 0.4q^2 + 3q + 40$ nghìn đô la.

- a) Adam cần sản xuất bao nhiêu đơn vị sản phẩm để tối đa hóa lợi nhuận?
- b) Adam cần sản xuất bao nhiêu đơn vị sản phẩm để tối thiểu hóa chi phí bình quân $A(q) = \dfrac{C(q)}{q}$?

::: giai
**Kết quả:** a) $6{,}000$ đơn vị; b) $10{,}000$ đơn vị.

**a) Lợi nhuận tối đa.**

1. Doanh thu: $R(q) = q \cdot p(q) = q(22.2 - 1.2q) = 22.2q - 1.2q^2$.
2. Đạo hàm: $R'(q) = 22.2 - 2.4q$, $R''(q) = -2.4$.
3. Chi phí: $C'(q) = 0.8q + 3$, $C''(q) = 0.8$.
4. Giải $R'(q) = C'(q)$:

$$
22.2 - 2.4q = 0.8q + 3 \;\Rightarrow\; 22.2 - 3 = 0.8q + 2.4q \;\Rightarrow\; 19.2 = 3.2q \;\Rightarrow\; q = 6.
$$

5. Kiểm tra: $R''(6) = -2.4$ nhỏ hơn $C''(6) = 0.8$, đúng điều kiện tối đa.
6. $q$ tính bằng nghìn: $6 \times 1{,}000 = 6{,}000$ đơn vị. (Thêm: $R(6) = 90$, $C(6) = 14.4 + 18 + 40 = 72.4$, lợi nhuận $17.6$ nghìn đô la.)

![Doanh thu, chi phí, lợi nhuận câu 40](../hinh/b05-c40a-loi-nhuan.png)

*Nhìn vào đâu: đường đỏ (lợi nhuận) cao nhất tại $q = 6$, đúng chỗ khoảng cách giữa đường doanh thu (xanh) và đường chi phí (cam) lớn nhất.*

**b) Chi phí bình quân tối thiểu.**

1. Chia từng số hạng cho $q$:

$$
A(q) = \frac{0.4q^2 + 3q + 40}{q} = 0.4q + 3 + \frac{40}{q}.
$$

2. Giải $A(q) = C'(q)$:

$$
0.4q + 3 + \frac{40}{q} = 0.8q + 3 \;\Rightarrow\; \frac{40}{q} = 0.8q - 0.4q = 0.4q \;\Rightarrow\; 40 = 0.4q^2 \;\Rightarrow\; q^2 = 100.
$$

3. $q = 10$ hoặc $q = -10$; loại $-10$ vì sản lượng không âm. Vậy $q = 10$.
4. Đổi đơn vị: $10 \times 1{,}000 = 10{,}000$ đơn vị. (Thêm: $A(10) = 4 + 3 + 4 = 11$, bằng $C'(10) = 8 + 3 = 11$.)

![Chi phí bình quân và chi phí cận biên câu 40](../hinh/b05-c40b-chi-phi-binh-quan.png)

*Nhìn vào đâu: đường chi phí bình quân (xanh) có đáy đúng tại chỗ cắt đường chi phí cận biên (cam), $q = 10$.*

**Lỗi dễ mắc:**
- Trả lời "6" và "10" mà quên đơn vị nghìn.
- Viết $R(q) = p(q)$ (quên nhân $q$).
- Dùng nhầm điều kiện: $A = C'$ cho câu lợi nhuận, $R' = C'$ cho câu chi phí bình quân.
:::
::::

:::: cau Câu 145 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Ước tính rằng chi phí để xây một tòa nhà văn phòng cao $n$ tầng ($n$ là số nguyên) là $C(n) = 3n^2 + 240n + 900$ nghìn đô-la. Hỏi nên xây tòa nhà đó bao nhiêu tầng để giảm thiểu chi phí trung bình cho mỗi tầng?

::: pa
- A. 17 tầng
- B. 16 tầng
- C. 19 tầng
- D. 18 tầng
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Chi phí trung bình mỗi tầng: $A(n) = \dfrac{C(n)}{n} = \dfrac{3n^2}{n} + \dfrac{240n}{n} + \dfrac{900}{n} = 3n + 240 + \dfrac{900}{n}$.
2. Đạo hàm: $A'(n) = 3 - \dfrac{900}{n^2}$.
3. $A'(n) = 0 \Rightarrow 3 = \dfrac{900}{n^2} \Rightarrow 3n^2 = 900 \Rightarrow n^2 = 300 \Rightarrow n = \sqrt{300} \approx 17.32$.
4. Số tầng phải nguyên, nên so hai số nguyên kề $17$ và $18$:

$$
A(17) = 51 + 240 + \frac{900}{17} \approx 51 + 240 + 52.94 = 343.94, \qquad A(18) = 54 + 240 + 50 = 344.
$$

5. $A(17)$ nhỏ hơn $A(18)$, chọn $17$ tầng.

![Chi phí trung bình mỗi tầng câu 145](../hinh/b05-c145-so-tang.png)

*Nhìn vào đâu: đáy của đường cong ở $n \approx 17.32$ (vạch chấm), nhưng chỉ được chọn số nguyên; điểm đỏ $n = 17$ thấp hơn $n = 18$.*

**Vì sao các phương án khác sai:**
- B. $A(16) = 48 + 240 + 56.25 = 344.25$, lớn hơn $A(17)$.
- C. $A(19) = 57 + 240 + 47.37 \approx 344.37$, lớn hơn $A(17)$.
- D. Làm tròn $17.32$ lên $18$ mà không so sánh; $A(18) = 344$ vẫn lớn hơn $A(17)$.

**Lỗi dễ mắc:** làm tròn nghiệm mà không thay số kiểm tra hai số nguyên kề; tìm cực tiểu của $C(n)$ thay vì của chi phí trung bình $A(n)$.
:::
::::

:::: cau Câu 146 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Tại một nhà máy, chi phí để sản xuất $q$ nghìn đơn vị một loại hàng hóa là $C(q) = 3q^2 + 5q + 75$ nghìn đô la. Để tối thiểu hóa chi phí bình quân, nhà máy đó cần sản xuất và bán được số đơn vị sản phẩm là:

::: pa
- A. 4.5 nghìn
- B. 5 nghìn
- C. 5.3 nghìn
- D. 4.8 nghìn
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. $A(q) = \dfrac{3q^2 + 5q + 75}{q} = 3q + 5 + \dfrac{75}{q}$.
2. $C'(q) = 6q + 5$.
3. Giải $A(q) = C'(q)$: $3q + 5 + \dfrac{75}{q} = 6q + 5 \Rightarrow \dfrac{75}{q} = 3q \Rightarrow 75 = 3q^2 \Rightarrow q^2 = 25 \Rightarrow q = 5$ (loại $-5$).
4. Kiểm tra cực tiểu: $A''(q) = \dfrac{150}{q^3}$, $A''(5) = \dfrac{150}{125} = 1.2 > 0$.
5. Vậy $q = 5$ nghìn đơn vị.

**Vì sao các phương án khác sai:** thay vào $A(q)$: $A(4.5) \approx 35.17$, $A(4.8) \approx 35.03$, $A(5) = 15 + 5 + 15 = 35$, $A(5.3) \approx 35.05$. Chỉ $q = 5$ cho giá trị nhỏ nhất và làm $A(q) = C'(q)$ (cả hai bằng $35$); các số $4.5$, $4.8$, $5.3$ chỉ là số gần $5$ để gây nhiễu.

**Lỗi dễ mắc:** đi tìm cực tiểu của $C(q)$ (sẽ ra $q$ âm, vô nghĩa); chia thiếu số hạng khi lập $A(q)$, ví dụ quên chia $5q$ cho $q$.
:::
::::

:::: cau Câu 182 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Lợi nhuận (đơn vị: nghìn đô la) mà một công ty thu được từ việc bán một mẫu điện thoại thông minh mới ở thời điểm $x$ tháng sau kể từ khi ra mắt thị trường được mô hình hóa bởi công thức: $P(x) = \dfrac{100x}{x^2 + 25}$. Sau bao nhiêu tháng, lợi nhuận của công ty đạt mức cao nhất? Mức lợi nhuận cao nhất đó là bao nhiêu?

::: pa
- A. Sau 10 tháng và $P_{\max} = 20$ (nghìn USD)
- B. Sau 25 tháng và $P_{\max} = 25$ (nghìn USD)
- C. Sau 3 tháng và $P_{\max} = 5$ (nghìn USD)
- D. Sau 5 tháng và $P_{\max} = 10$ (nghìn USD)
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Quy tắc thương với $u = 100x$, $u' = 100$, $v = x^2 + 25$, $v' = 2x$:

$$
P'(x) = \frac{100(x^2 + 25) - 100x \cdot 2x}{(x^2+25)^2} = \frac{100x^2 + 2500 - 200x^2}{(x^2+25)^2} = \frac{2500 - 100x^2}{(x^2+25)^2} = \frac{100(25 - x^2)}{(x^2+25)^2}.
$$

2. Mẫu luôn dương, nên $P'(x) = 0 \Rightarrow 25 - x^2 = 0 \Rightarrow x^2 = 25 \Rightarrow x = 5$ (loại $x = -5$ vì thời gian không âm).
3. Xét dấu: với $x$ nhỏ hơn $5$ thì $25 - x^2 > 0$ (lợi nhuận tăng); với $x$ lớn hơn $5$ thì $25 - x^2 < 0$ (giảm). Vậy $x = 5$ là cực đại.
4. $P(5) = \dfrac{100 \cdot 5}{25 + 25} = \dfrac{500}{50} = 10$.

![Lợi nhuận theo tháng câu 182](../hinh/b05-c182-loi-nhuan.png)

*Nhìn vào đâu: đường cong lên nhanh, đạt đỉnh $(5;\, 10)$ rồi giảm dần; các điểm xám $x = 3$, $10$, $25$ đều thấp hơn đỉnh.*

**Vì sao các phương án khác sai:**
- A. $P(10) = \dfrac{1000}{125} = 8$, không phải $20$, và nhỏ hơn $10$.
- B. $x = 25$ là nhầm lấy số $25$ trong mẫu; $P(25) = \dfrac{2500}{650} \approx 3.85$.
- C. $P(3) = \dfrac{300}{34} \approx 8.82$, không phải $5$, và không phải lớn nhất.

**Lỗi dễ mắc:** viết tử số quy tắc thương sai thứ tự ($uv' - u'v$) làm đổi dấu; quên loại $x = -5$.
:::
::::

:::: cau Câu 267 · Đề mẫu 3 — Từ xa, câu 9 · 📘 ĐỀ MẪU
Doanh thu thu được từ việc bán một loại xe đạp điện ở thời điểm $t$ tuần sau khi đưa ra thị trường được cho bởi: $R(t) = \dfrac{80t - t^2}{t^2 + 80}$ triệu đô-la. Thời điểm nào doanh thu đạt tối đa? Doanh thu tối đa bằng bao nhiêu?

::: giai
**Kết quả:** doanh thu tối đa tại tuần thứ $8$, bằng $4$ triệu đô-la.

**Cách giải từng bước:**

1. Quy tắc thương với $u = 80t - t^2$, $u' = 80 - 2t$, $v = t^2 + 80$, $v' = 2t$:

$$
R'(t) = \frac{(80 - 2t)(t^2 + 80) - (80t - t^2) \cdot 2t}{(t^2 + 80)^2}.
$$

2. Khai triển tử số từng phần:

$$
\begin{aligned}
(80 - 2t)(t^2 + 80) &= 80t^2 + 6400 - 2t^3 - 160t,\\
(80t - t^2) \cdot 2t &= 160t^2 - 2t^3.
\end{aligned}
$$

3. Trừ hai kết quả: $80t^2 + 6400 - 2t^3 - 160t - 160t^2 + 2t^3 = -80t^2 - 160t + 6400$.
4. Đặt nhân tử: $-80t^2 - 160t + 6400 = -80(t^2 + 2t - 80) = -80(t + 10)(t - 8)$ (hai số $10$ và $-8$: tích $-80$, tổng $2$).
5. $R'(t) = 0 \Rightarrow t = 8$ hoặc $t = -10$; loại $t = -10$ vì thời gian không âm.
6. Xét dấu: với $t$ từ $0$ tới $8$, $(t+10) > 0$, $(t-8) < 0$, nhân với $-80$ thành dương: $R$ tăng. Với $t$ lớn hơn $8$: $R'$ âm, $R$ giảm. Vậy $t = 8$ là cực đại.
7. $R(8) = \dfrac{640 - 64}{64 + 80} = \dfrac{576}{144} = 4$.

![Doanh thu xe đạp điện câu 267](../hinh/b05-c267-doanh-thu.png)

*Nhìn vào đâu: đỉnh của đường cong tại $(8;\, 4)$: doanh thu tăng trong 8 tuần đầu rồi giảm.*

Bài giải theo kiểu đi thi: xem PDF2, phần tối ưu một biến.

**Lỗi dễ mắc:** khai triển sai tử số (đặc biệt dấu trừ trước ngoặc thứ hai); quên loại nghiệm âm; trả lời thiếu giá trị doanh thu tối đa.
:::
::::

:::: cau Câu 287 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Quản lý một nhà máy xác định rằng khi $q$ nghìn đơn vị một loại sản phẩm được sản xuất mỗi tháng, nhà máy có thể bán tất cả sản phẩm với giá $p(q) = 37 - 2q$ đô-la mỗi đơn vị. Tổng chi phí để sản xuất $q$ đơn vị đó là $C(q) = 3q^2 + 5q + 75$ nghìn đô-la. Để tối đa hóa lợi nhuận, nhà máy cần sản xuất và bán được số đơn vị sản phẩm là:

::: pa
- A. 3,100 đơn vị
- B. 3,000 đơn vị
- C. 3,200 đơn vị
- D. 3,300 đơn vị
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. $R(q) = q(37 - 2q) = 37q - 2q^2$, nên $R'(q) = 37 - 4q$, $R''(q) = -4$.
2. $C'(q) = 6q + 5$, $C''(q) = 6$.
3. Giải $R'(q) = C'(q)$: $37 - 4q = 6q + 5 \Rightarrow 37 - 5 = 6q + 4q \Rightarrow 32 = 10q \Rightarrow q = 3.2$.
4. Kiểm tra: $-4$ nhỏ hơn $6$, đúng là tối đa.
5. Đổi đơn vị: $3.2 \times 1{,}000 = 3{,}200$ đơn vị.

Cách khác (lập thẳng lợi nhuận): $P(q) = 37q - 2q^2 - 3q^2 - 5q - 75 = -5q^2 + 32q - 75$, $P'(q) = -10q + 32 = 0 \Rightarrow q = 3.2$.

![Lợi nhuận câu 287](../hinh/b05-c287-loi-nhuan.png)

*Nhìn vào đâu: parabol úp có đỉnh tại $q = 3.2$; các điểm xám $3.0$, $3.1$, $3.3$ đều thấp hơn đỉnh.*

**Vì sao các phương án khác sai:** $3{,}000$, $3{,}100$, $3{,}300$ đơn vị ứng với $q = 3$, $3.1$, $3.3$, không làm $R'(q) = C'(q)$; thay vào $P(q)$ được $-24$, $-23.85$, $-23.85$, đều nhỏ hơn $P(3.2) = -23.8$.


**Lỗi dễ mắc:** quên gộp $-2q^2$ của doanh thu với $-3q^2$ của chi phí; trả lời $3.2$ đơn vị.
:::
::: chu_y
Ở mức tối ưu, lợi nhuận $P(3.2) = -23.8$ nghìn đô la vẫn **âm** (nhà máy lỗ ít nhất). Đề chỉ hỏi sản lượng nên đáp án $3{,}200$ đơn vị không đổi; ghi lại để người học không bối rối nếu tự tính lợi nhuận.
:::
::::

### Lỗi hay gặp

- Chi phí bình quân $AC(q) = \dfrac{C(q)}{q}$: quên chia chi phí cố định, hoặc giải $C'(q) = 0$ thay vì $AC'(q) = 0$.
- Lợi nhuận $P = R - C$ với $R = q \cdot p(q)$: quên đổi dấu toàn bộ ngoặc $C$.
- Số tầng, số người phải nguyên: nghiệm lẻ thì so sánh hai số nguyên liền kề.
- Đề hỏi sản lượng (nghìn đơn vị) mà trả lời giá hoặc lợi nhuận, hoặc ngược lại.

::: luyen Luyện thêm dạng 5.2 (bài biên soạn)
**Câu L-5.2.1.** Chi phí sản xuất $q$ nghìn đơn vị là $C(q) = 2q^2 + 6q + 128$ (nghìn đô la). Mức sản lượng làm chi phí bình quân nhỏ nhất là:

- A. $11{,}3$ nghìn đơn vị
- B. $8$ nghìn đơn vị
- C. $64$ nghìn đơn vị
- D. $1{,}5$ nghìn đơn vị

**Đáp án:** B.

1. $AC(q) = \dfrac{C(q)}{q} = 2q + 6 + \dfrac{128}{q}$.
2. $AC'(q) = 2 - \dfrac{128}{q^2} = 0 \Rightarrow q^2 = 64 \Rightarrow q = 8$ (loại $-8$).
3. $AC''(q) = \dfrac{256}{q^3} \gt 0$: là cực tiểu. Sản lượng tối ưu 8 nghìn đơn vị.

Nhiễu: A quên hệ số 2 ($q^2 = 128$); C quên lấy căn; D giải nhầm $C'(q) = 4q + 6 = 0$ rồi bỏ dấu.

**Câu L-5.2.2.** Bán $q$ nghìn sản phẩm với giá $p(q) = 40 - 2q$ (đô la), chi phí $C(q) = q^2 + 4q + 50$ (nghìn đô la). Sản lượng làm lợi nhuận lớn nhất là:

- A. $10$ nghìn
- B. $18$ nghìn
- C. $7{,}33$ nghìn
- D. $6$ nghìn

**Đáp án:** D.

1. $R(q) = q(40 - 2q) = 40q - 2q^2$.
2. $P(q) = 40q - 2q^2 - (q^2 + 4q + 50) = -3q^2 + 36q - 50$.
3. $P'(q) = -6q + 36 = 0 \Rightarrow q = 6$; $P'' = -6 \lt 0$ nên là cực đại.

Nhiễu: A tối đa doanh thu ($40 - 4q = 0$); B chia $36$ cho $2$ (quên hệ số $-3$); C quên đổi dấu cả ngoặc $C$ ($-3q^2 + 44q + 50$).
:::

## Dạng 5.3. Độ co giãn của cầu theo giá và doanh thu (chủ đề 5.3)

::: kien_thuc
**Cầu** $q = D(p)$: số hàng người mua muốn mua khi giá là $p$. Giá tăng thì cầu thường giảm.

**Độ co giãn của cầu theo giá** $E(p)$ cho biết: **khi giá tăng 1%, cầu giảm khoảng bao nhiêu phần trăm**. Ví dụ $E = 2$: giá tăng 1% thì cầu giảm khoảng 2%. $E = 0.5$: giá tăng 1% thì cầu chỉ giảm khoảng 0.5%.

Bài giảng định nghĩa có **dấu trừ** phía trước, để $E$ là **số dương** (vì $\dfrac{dq}{dp}$ âm, trừ hai lần thành dương).

**Ba mức co giãn** (so $E$ với **1**):

- $E > 1$: **cầu co giãn**, người mua nhạy cảm với giá.
- $E < 1$: **cầu không co giãn**, người mua ít nhạy cảm.
- $E = 1$: **co giãn đơn vị**.

**Liên hệ với doanh thu** $R(p) = p \cdot q$: tăng giá làm mỗi đơn vị thu thêm tiền nhưng bán được ít đi.

- Cầu không co giãn ($E < 1$): lượng bán giảm ít, nên **tăng giá làm doanh thu tăng**.
- Cầu co giãn ($E > 1$): lượng bán giảm mạnh, nên **tăng giá làm doanh thu giảm**.
- Co giãn đơn vị ($E = 1$): doanh thu **đạt lớn nhất**.

**Khi cầu cho dưới dạng ẩn** (ví dụ $q^2 + 2p^2 = 41$): đạo hàm hai vế theo $p$ (Bài 3, đạo hàm hàm ẩn), nhớ $(q^2)' = 2q \cdot \dfrac{dq}{dp}$, rồi rút $\dfrac{dq}{dp}$.
:::

::: cong_thuc
$$
E(p) = -\frac{p}{q} \cdot \frac{dq}{dp}
$$

Ký hiệu: $p$ giá; $q = D(p)$ lượng cầu tại giá $p$; $\dfrac{dq}{dp} = D'(p)$ đạo hàm của cầu theo giá. Khi đề viết $D(p)$ thì $E = -\dfrac{p \cdot D'(p)}{D(p)}$.

$$
R'(p) = q(p)\left[1 - E(p)\right]
$$

$E < 1 \Rightarrow R'(p) > 0$ (doanh thu tăng khi giá tăng); $E > 1 \Rightarrow R'(p) < 0$ (doanh thu giảm); $E = 1 \Rightarrow R'(p) = 0$ (doanh thu lớn nhất).
:::

::: nhan_dien
- **Từ khóa:** "độ co giãn / hệ số co giãn của cầu theo giá", "co giãn đơn vị", "cầu co giãn, không co giãn", "doanh thu tăng hay giảm khi tăng giá".
- **Đề yêu cầu:** một trong bốn việc: (1) viết $E(p)$ theo $p$; (2) tính $E$ tại một giá; (3) tìm giá để $E = 1$; (4) kết luận doanh thu.
- **Phương pháp:** công thức $E(p) = -\dfrac{p}{q} \cdot \dfrac{dq}{dp}$.
- **Các bước giải:**
  1. Tính $\dfrac{dq}{dp}$ (cầu ẩn thì đạo hàm hàm ẩn).
  2. Lắp vào công thức, rút gọn dấu: trừ nhân trừ thành cộng.
  3. Thay giá $p$ để tính số, hoặc giải $E(p) = 1$ (nhân chéo, chuyển vế), loại giá âm hoặc ngoài miền.
  4. So với $1$ để phân loại, kết luận doanh thu.
:::

::: vi_du
**Ví dụ 1 (tài liệu biên soạn).** Cầu $q = 120 - 3p$. Tính $E$ tại $p = 20$.

1. $\dfrac{dq}{dp} = -3$. Tại $p = 20$: $q = 120 - 60 = 60$.
2. $E = -\dfrac{20}{60} \cdot (-3) = \dfrac{60}{60} = 1$. Cầu co giãn đơn vị tại giá này.

**Ví dụ 2 (tài liệu biên soạn).** Cầu $q = 100 - 2p$.

1. $E(p) = -\dfrac{p}{100 - 2p} \cdot (-2) = \dfrac{2p}{100 - 2p}$.
2. Tại $p = 10$: $E = \dfrac{20}{80} = 0.25$, nhỏ hơn $1$: cầu không co giãn, tăng giá thì doanh thu tăng.
3. Co giãn đơn vị: $\dfrac{2p}{100 - 2p} = 1 \Rightarrow 2p = 100 - 2p \Rightarrow 4p = 100 \Rightarrow p = 25$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 5.3 (5 câu)

:::: cau Câu 41 · Ví dụ 4, Bài 5 · 📖 Ví dụ bài giảng
Người quản lý của một cửa hàng sách xác định rằng khi giá bán mỗi cuốn tiểu thuyết dạng bìa mềm mới xuất bản là $p$ đô la thì cầu hàng ngày đối với cuốn sách đó là $q = 300 - p^2$ cuốn, với $0 \le p \le \sqrt{300}$.

- a) Biểu diễn độ co giãn của cầu theo giá dưới dạng một hàm của $p$.
- b) Tính độ co giãn của cầu theo giá khi giá $p = 5$ và giải thích ý nghĩa của kết quả tính được.
- c) Xác định các mức giá tại đó cầu co giãn, không co giãn, co giãn đơn vị.
- d) Giải thích ý nghĩa kết quả tìm được trong câu c) theo hành vi của hàm doanh thu theo giá.

::: giai
**Kết quả:** a) $E(p) = \dfrac{2p^2}{300 - p^2}$; b) $E(5) \approx 0.18$; c) co giãn đơn vị tại $p = 10$, không co giãn khi $0 \le p < 10$, co giãn khi $10 < p \le \sqrt{300}$; d) doanh thu tăng trên $[0;\, 10)$, lớn nhất tại $p = 10$, giảm trên $(10;\, \sqrt{300}]$.

**a)**
1. $q = 300 - p^2 \Rightarrow \dfrac{dq}{dp} = -2p$.
2. Lắp vào công thức:

$$
E(p) = -\frac{p}{300 - p^2} \cdot (-2p) = \frac{2p^2}{300 - p^2}.
$$

**b)**
1. $E(5) = \dfrac{2 \cdot 25}{300 - 25} = \dfrac{50}{275} = \dfrac{2}{11} \approx 0.18$.
2. Ý nghĩa: ở giá 5 đô la, nếu giá tăng 1% thì cầu giảm khoảng 0.18%. Vì $0.18$ nhỏ hơn $1$ nên cầu không co giãn ở mức giá này.

**c)** Mẫu $300 - p^2$ dương khi $p$ nhỏ hơn $\sqrt{300}$, nên nhân chéo không đổi chiều.
1. Co giãn đơn vị: $\dfrac{2p^2}{300 - p^2} = 1 \Rightarrow 2p^2 = 300 - p^2 \Rightarrow 3p^2 = 300 \Rightarrow p^2 = 100 \Rightarrow p = 10$ (loại $p = -10$).
2. Không co giãn: $E(p) < 1 \Rightarrow 2p^2 < 300 - p^2 \Rightarrow p^2 < 100 \Rightarrow 0 \le p < 10$.
3. Co giãn: $E(p) > 1 \Rightarrow p^2 > 100 \Rightarrow 10 < p \le \sqrt{300}$.

**d)** Dùng $R'(p) = q(p)\left[1 - E(p)\right]$ với $q(p) \ge 0$:
1. $0 \le p < 10$: $E < 1$ nên $R'(p) > 0$: tăng giá thì doanh thu **tăng**.
2. $10 < p \le \sqrt{300}$: $E > 1$ nên $R'(p) < 0$: tăng giá thì doanh thu **giảm**.
3. $p = 10$: $E = 1$ nên $R'(10) = 0$: doanh thu **lớn nhất**, $R(10) = 10 \cdot (300 - 100) = 2000$ đô la mỗi ngày.

![Doanh thu theo giá câu 41](../hinh/b05-c41-doanh-thu-gia.png)

*Nhìn vào đâu: vùng xanh lá (giá dưới 10) là nhánh đi lên, cầu không co giãn; vùng đỏ (giá trên 10) là nhánh đi xuống, cầu co giãn; đỉnh $(10;\, 2000)$ là chỗ co giãn đơn vị.*

**Lỗi dễ mắc:**
- Bỏ dấu trừ nên được $E = -0.18$ rồi so với $-1$.
- Đảo kết luận: "cầu không co giãn thì tăng giá làm doanh thu giảm".
- Giữ nghiệm $p = -10$.
- (Chi tiết biên) tại $p = \sqrt{300}$ thì $q = 0$, $E$ không xác định; bài giảng vẫn ghi "$10 < p \le \sqrt{300}$".
:::
::::

:::: cau Câu 143 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Một hãng hàng không xác định rằng, khi giá của một vé khứ hồi giữa Los Angeles và San Francisco là $p$ đô-la ($0 \le p \le 160$), cầu hàng ngày đối với loại vé đó là $q = 256 - 0{,}01p^2$. Mức giá $p$ tại đó cầu co giãn đơn vị là:

::: pa
- A. 94.36 đô la
- B. 93.36 đô la
- C. 91.36 đô la
- D. 92.36 đô la
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. $\dfrac{dq}{dp} = -0.02p$ (đạo hàm của $0.01p^2$ là $0.02p$).
2. $E(p) = -\dfrac{p}{256 - 0.01p^2} \cdot (-0.02p) = \dfrac{0.02p^2}{256 - 0.01p^2}$.
3. Co giãn đơn vị: $E(p) = 1$:

$$
0.02p^2 = 256 - 0.01p^2 \;\Rightarrow\; 0.02p^2 + 0.01p^2 = 256 \;\Rightarrow\; 0.03p^2 = 256 \;\Rightarrow\; p^2 = \frac{256}{0.03} \approx 8533.33.
$$

4. $p = \sqrt{8533.33} \approx 92.38$ (loại giá âm); thuộc $0 \le p \le 160$. Phương án gần nhất là D. $92.36$.

![Độ co giãn theo giá câu 143](../hinh/b05-c143-co-gian-don-vi.png)

*Nhìn vào đâu: đường $E(p)$ tăng dần và cắt đường ngang $E = 1$ tại $p \approx 92.4$; bên trái cầu không co giãn, bên phải cầu co giãn.*


**Vì sao các phương án khác sai:** A, B, C lệch $1$ đến $2$ đô la so với $92.38$; thay vào $E(p)$ không ra $1$ (ví dụ $p = 94.36$ cho $E \approx 1.07$, $p = 91.36$ cho $E \approx 0.97$).

**Lỗi dễ mắc:** đạo hàm $0.01p^2$ thành $0.01p$; quên chuyển $0.01p^2$ sang vế trái (ra $0.02p^2 = 256$, $p \approx 113.1$).
:::
::: chu_y
Đáp án hệ thống: **D. 92.36 đô la**. Tự tính: $p = \sqrt{256 / 0.03} \approx 92.376$, làm tròn hai chữ số là $92.38$. Chênh lệch nhỏ có lẽ do hệ thống làm tròn trung gian; các phương án còn lại cách nhau đúng 1 đô la nên D vẫn là phương án duy nhất khớp. Đi thi chọn D.
:::
::::

:::: cau Câu 253 · Đề mẫu 3 — Từ xa, câu 1 · 📘 ĐỀ MẪU
Nghiên cứu thị trường chỉ ra rằng cầu đối với một loại đồ chơi trẻ em là $D(p) = -2p + 30$. Tại mức giá $p = 8$, hệ số co giãn của cầu theo giá là:

::: pa
- A. $-1.14$
- B. $1.14$
- C. $-0.57$
- D. $0.57$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. $D'(p) = -2$.
2. $D(8) = -2 \cdot 8 + 30 = -16 + 30 = 14$.
3. $E = -\dfrac{p \cdot D'(p)}{D(p)} = -\dfrac{8 \cdot (-2)}{14} = \dfrac{16}{14} \approx 1.14$.
4. $1.14$ lớn hơn $1$: cầu co giãn tại $p = 8$.


**Vì sao các phương án khác sai:**
- A. $-1.14$: quên dấu trừ trong công thức $E$.
- C. $-0.57$ và D. $0.57$: $\dfrac{8}{14} \approx 0.57$, tức là chỉ lấy $\dfrac{p}{q}$ mà quên nhân với $D'(p) = -2$.

**Lỗi dễ mắc:** quên dấu trừ trước công thức; quên nhân đạo hàm.
:::
::: chu_y
File đáp án Đề mẫu 3 ghi "Đáp án: B. −1.14", nhưng phương án B trong đề là $1.14$ (dương) và phép tính trong chính file đáp án ra $\dfrac{16}{14} = 1.14$. Đó là lỗi đánh máy thừa dấu trừ; ngân hàng giữ đáp án **B. 1.14**.
:::
::::

:::: cau Câu 272 · Hệ thống — LTTN tổng hợp lần 3 · 🖥️ Hệ thống
Nghiên cứu thị trường chỉ ra rằng cầu đối với một loại đồ chơi trẻ em là $D(p) = -1.5p + 25$. Tại mức giá $p = 12$, hệ số co giãn của cầu theo giá là:

::: pa
- A. $-2.57$
- B. $2.57$
- C. $1$
- D. $0.57$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. $D'(p) = -1.5$.
2. $D(12) = -1.5 \cdot 12 + 25 = -18 + 25 = 7$.
3. $E = -\dfrac{12 \cdot (-1.5)}{7} = \dfrac{18}{7} \approx 2.57$.
4. $2.57$ lớn hơn $1$: cầu co giãn mạnh tại giá $12$.

**Vì sao các phương án khác sai:**
- A. $-2.57$: quên dấu trừ trong công thức.
- C. $1$: chỉ đúng khi co giãn đơn vị; ở đây $E = 2.57$.
- D. $0.57$: không ứng với phép tính đúng nào (có thể chép số nhiễu từ câu 253); chỉ lấy $\dfrac{p}{q} = \dfrac{12}{7} \approx 1.71$ cũng không ra $0.57$.

**Lỗi dễ mắc:** tính $D(12)$ sai dấu ($-18 + 25 = 7$); quên dấu trừ.
:::
::::

:::: cau Câu 284 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Khi một mặt hàng được định giá $p$ đô-la mỗi đơn vị, cầu của người tiêu dùng là $q$ đơn vị, trong đó $p$ và $q$ liên hệ với nhau bởi phương trình $q^2 + 2p^2 = 41$. Biểu diễn hệ số co giãn của cầu theo giá như một hàm của giá $p$.

::: pa
- A. $E(p) = -\dfrac{2p^2}{41 - 2p^2}$
- B. $E(p) = \dfrac{p^2}{41 - 2p^2}$
- C. $E(p) = \dfrac{2p^2}{41 - p^2}$
- D. $E(p) = \dfrac{2p^2}{41 - 2p^2}$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Đạo hàm hai vế của $q^2 + 2p^2 = 41$ theo $p$ ($q$ là hàm của $p$): $(q^2)' = 2q \cdot \dfrac{dq}{dp}$, $(2p^2)' = 4p$, $(41)' = 0$:

$$
2q \frac{dq}{dp} + 4p = 0 \;\Rightarrow\; 2q \frac{dq}{dp} = -4p \;\Rightarrow\; \frac{dq}{dp} = -\frac{4p}{2q} = -\frac{2p}{q}.
$$

2. Lắp vào công thức: $E(p) = -\dfrac{p}{q} \cdot \left(-\dfrac{2p}{q}\right) = \dfrac{2p^2}{q^2}$.
3. Từ phương trình: $q^2 = 41 - 2p^2$. Thay vào: $E(p) = \dfrac{2p^2}{41 - 2p^2}$.

**Vì sao các phương án khác sai:**
- A. Thừa dấu trừ: quên rằng trừ nhân trừ thành cộng.
- B. Thiếu hệ số $2$ ở tử: đạo hàm $2p^2$ thành $2p$ (thay vì $4p$), ra $\dfrac{dq}{dp} = -\dfrac{p}{q}$.
- C. Mẫu sai: thay $q^2 = 41 - p^2$, quên hệ số $2$ của $p^2$.

**Lỗi dễ mắc:** quên nhân $\dfrac{dq}{dp}$ khi đạo hàm $q^2$; dừng ở $\dfrac{2p^2}{q^2}$ mà không đổi về theo $p$.
:::
::::

### Lỗi hay gặp

- Quên dấu trừ trong $E(p) = -\dfrac{p}{q}\cdot\dfrac{dq}{dp}$, ra số âm (theo quy ước bài giảng, $E$ của cầu dốc xuống là số dương).
- Thay $q$ tại giá khác, hoặc quên nhân $p$.
- Co giãn đơn vị là $E(p) = 1$; giải sai vì quên dấu trừ trong mẫu $q = 400 - p^2$.
- $q$ cho dạng ẩn (như $q^2 + 2p^2 = 41$) thì tính $\dfrac{dq}{dp}$ bằng đạo hàm ẩn.

::: luyen Luyện thêm dạng 5.3 (bài biên soạn)
**Câu L-5.3.1.** Cầu đối với một mặt hàng là $D(p) = -3p + 60$. Tại giá $p = 12$, hệ số co giãn của cầu theo giá là:

- A. $-1{,}5$
- B. $0{,}67$
- C. $1{,}5$
- D. $3$

**Đáp án:** C.

1. $q = 60 - 36 = 24$; $\dfrac{dq}{dp} = -3$.
2. $E = -\dfrac{p}{q}\cdot\dfrac{dq}{dp} = -\dfrac{12}{24}\cdot(-3)$.
3. $E = \dfrac{36}{24} = 1{,}5$ (cầu co giãn).

Nhiễu: A quên dấu trừ của công thức; B đảo tử mẫu ($\frac{24}{36}$); D quên nhân $\frac{p}{q}$.

**Câu L-5.3.2.** Cầu hàng ngày là $q = 400 - p^2$ với $0 \le p \le 20$. Mức giá tại đó cầu co giãn đơn vị là:

- A. $11{,}55$
- B. $14{,}14$
- C. $20$
- D. $19{,}02$

**Đáp án:** A.

1. $\dfrac{dq}{dp} = -2p$, nên $E(p) = -\dfrac{p}{400 - p^2}\cdot(-2p) = \dfrac{2p^2}{400 - p^2}$.
2. $E = 1 \Rightarrow 2p^2 = 400 - p^2 \Rightarrow 3p^2 = 400 \Rightarrow p^2 = \dfrac{400}{3}$.
3. $p = \sqrt{133{,}33} \approx 11{,}55$.

Nhiễu: B giải $2p^2 = 400$ (quên $-p^2$ ở vế phải); C là giá làm cầu bằng 0; D quên nhân $p$ trong $E$ ($2p = 400 - p^2$).
:::

## Dạng 5.4. Bài toán tối ưu hoá ứng dụng (chủ đề 5.4)

::: kien_thuc
Đây là bài toán "đời thực": đề kể một tình huống bằng lời, ta phải tự **lập hàm số** rồi tìm lớn nhất hoặc nhỏ nhất. Bài giảng đưa ra 5 bước:

1. **Bước 1:** chọn đại lượng cần tối ưu (doanh thu, lợi nhuận, mức ô nhiễm…), đặt tên các biến bằng chữ gợi nhớ ($R$ cho doanh thu, $P$ cho ô nhiễm hoặc lợi nhuận).
2. **Bước 2:** viết quan hệ giữa các biến (có thể vẽ hình).
3. **Bước 3:** biểu diễn đại lượng cần tối ưu theo **một biến**, và xác định **miền giới hạn** của biến (biến chạy từ đâu tới đâu).
4. **Bước 4:** đạo hàm, tìm số tới hạn; so với giá trị tại **điểm mút** (định lý giá trị cực biên) hoặc dùng đạo hàm cấp hai.
5. **Bước 5:** trả lời bằng lời đúng câu hỏi.

**Hai kiểu đề hay gặp:**

- **Kiểu "giảm giá theo số người vượt quá"** (xe buýt, tàu, bình nước): gọi $x$ là số người vượt mức (hoặc số lần tăng giá). Khi đó số người $= \text{mức tối thiểu} + x$, giá mỗi người $= \text{giá gốc} - x$, doanh thu $=$ số người $\times$ giá. Miền của $x$ do sức chứa quyết định. Câu trả lời là **quy mô nhóm** (cộng lại mức tối thiểu), không phải $x$.
- **Kiểu "ô nhiễm tỷ lệ nghịch với khoảng cách"**: nhà cách nhà máy A $x$ dặm thì cách B là $(\text{khoảng cách} - x)$. "Tỷ lệ nghịch" nghĩa là mức ô nhiễm $= \dfrac{\text{lượng thải}}{\text{khoảng cách}}$. Vùng cấm quanh nhà máy cho miền của $x$.

**Nghiệm không nguyên** khi biến là số người: xét hai số nguyên kề.
:::

::: cong_thuc
Kiểu "giảm giá theo số người vượt quá" (mức tối thiểu $N$, giá gốc $G$, giảm $1$ cho mỗi người vượt):

$$
R(x) = (N + x)(G - x), \qquad 0 \le x \le \text{sức chứa} - N
$$

Kiểu "ô nhiễm tỷ lệ nghịch" (hai nhà máy cách nhau $d$, thải $a$ và $b$):

$$
P(x) = \frac{a}{x} + \frac{b}{d - x}, \qquad P'(x) = -\frac{a}{x^2} + \frac{b}{(d - x)^2}
$$

Giải $P'(x) = 0$: $\dfrac{b}{(d-x)^2} = \dfrac{a}{x^2} \Rightarrow b\,x^2 = a\,(d - x)^2$, rồi lấy căn hai vế (hai vế dương).
:::

::: nhan_dien
- **Từ khóa:** "xác định quy mô nhóm để doanh thu tối đa", "giảm 1 đô la cho mỗi người vượt quá", "mỗi lần tăng giá… bán ít hơn…", "nồng độ ô nhiễm giảm tỷ lệ nghịch với khoảng cách", "vị trí nào để giảm thiểu".
- **Đề yêu cầu:** giá trị của biến (quy mô nhóm, giá bán, vị trí) làm đại lượng lớn nhất / nhỏ nhất.
- **Phương pháp:** 5 bước, nhớ miền biến và điểm mút.
- **Các bước giải:**
  1. Đặt $x$ và ghi miền của $x$.
  2. Viết hàm cần tối ưu theo $x$, khai triển nếu là tích.
  3. Đạo hàm, cho bằng $0$, giải.
  4. Loại nghiệm ngoài miền; so giá trị tại số tới hạn và hai mút; nếu cần số nguyên thì xét hai số kề.
  5. Đổi về đại lượng đề hỏi (cộng mức tối thiểu, tính giá bán…).
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Một rạp phim bán vé giá 10 đô la, mỗi buổi có 200 khách. Mỗi lần giảm giá 1 đô la thì có thêm 40 khách. Giá vé nào cho doanh thu lớn nhất?

1. Gọi $x$ là số lần giảm giá 1 đô la, $0 \le x \le 10$. Giá vé $10 - x$, số khách $200 + 40x$.
2. $R(x) = (10 - x)(200 + 40x) = 2000 + 400x - 200x - 40x^2 = 2000 + 200x - 40x^2$.
3. $R'(x) = 200 - 80x = 0 \Rightarrow 80x = 200 \Rightarrow x = 2.5$.
4. So: $R(0) = 2000$; $R(2.5) = 7.5 \times 300 = 2250$; $R(10) = 0$. Lớn nhất tại $x = 2.5$.
5. Giá vé $10 - 2.5 = 7.5$ đô la, doanh thu $2250$ đô la.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 5.4 (5 câu)

:::: cau Câu 42 · Ví dụ 5, Bài 5 · 📖 Ví dụ bài giảng
Hai nhà máy công nghiệp A và B cách nhau 15 dặm và thải ra lần lượt 75 ppm (phần triệu) và 300 ppm một loại vật chất hạt. Mỗi nhà máy được bao quanh bởi một khu vực giới hạn có bán kính 1 dặm, ở đó không cho phép nhà ở, và nồng độ chất ô nhiễm đến một điểm Q bất kỳ từ mỗi nhà máy giảm tỷ lệ nghịch với khoảng cách từ nhà máy đó đến Q. Hỏi một ngôi nhà nên ở vị trí nào trên con đường nối hai nhà máy để giảm thiểu ô nhiễm đến từ cả hai nhà máy?

::: giai
**Kết quả:** ngôi nhà cách nhà máy A 5 dặm (cách B 10 dặm), mức ô nhiễm nhỏ nhất 45 ppm.

**Cách giải từng bước:**

1. **Bước 1.** Gọi $P$ là tổng mức ô nhiễm tại ngôi nhà (ppm), $x$ là khoảng cách từ nhà tới A (dặm). Khi đó khoảng cách tới B là $15 - x$.
2. **Miền của $x$:** nhà phải cách A ít nhất 1 dặm ($x \ge 1$) và cách B ít nhất 1 dặm ($15 - x \ge 1 \Rightarrow x \le 14$). Vậy $1 \le x \le 14$.
3. **Bước 2, 3.** Tỷ lệ nghịch với khoảng cách:

$$
P(x) = \frac{75}{x} + \frac{300}{15 - x} \;\to\; \min.
$$

4. **Bước 4.** Đạo hàm ($\left(\dfrac{300}{15-x}\right)' = \dfrac{300}{(15-x)^2}$ vì đạo hàm của $15 - x$ là $-1$, hai dấu trừ triệt tiêu):

$$
P'(x) = -\frac{75}{x^2} + \frac{300}{(15 - x)^2}.
$$

5. $P'(x) = 0 \Rightarrow \dfrac{300}{(15-x)^2} = \dfrac{75}{x^2} \Rightarrow 300x^2 = 75(15 - x)^2 \Rightarrow 4x^2 = (15 - x)^2$.
6. Hai vế dương, lấy căn: $2x = 15 - x \Rightarrow 3x = 15 \Rightarrow x = 5$ (trường hợp $2x = -(15 - x)$ cho $x = -15$, loại).
7. So với hai mút:

$$
P(1) = 75 + \frac{300}{14} \approx 96.43, \qquad P(5) = 15 + 30 = 45, \qquad P(14) = \frac{75}{14} + 300 \approx 305.36.
$$

8. **Bước 5.** Nhỏ nhất $45$ ppm tại $x = 5$.

![Tổng ô nhiễm câu 42](../hinh/b05-c42-o-nhiem.png)

*Nhìn vào đâu: đường cong chỉ vẽ trên $1 \le x \le 14$ (vùng được phép xây nhà); đáy $(5;\, 45)$ thấp hơn hẳn hai mút.*

**Lỗi dễ mắc:** lấy miền $0 < x < 15$ (quên vùng cấm); không so với hai mút; giữ nghiệm $x = -15$; đặt ô nhiễm tỷ lệ thuận ($75x$) thay vì tỷ lệ nghịch.
:::
::::

:::: cau Câu 43 · Ví dụ 6, Bài 5 · 📖 Ví dụ bài giảng
Một công ty xe buýt cho các nhóm có từ 35 người trở lên thuê những chiếc xe buýt 50 chỗ. Nếu nhóm có đúng 35 người thì mỗi người sẽ trả 60 đô la. Nếu nhóm có trên 35 người thì chi phí tính cho mỗi người sẽ được giảm đi 1 đô la với mỗi một người vượt quá số lượng 35. Xác định quy mô của nhóm để doanh thu của công ty xe buýt đạt tối đa.

::: giai
**Kết quả:** nhóm 47 hoặc 48 người, doanh thu tối đa 2,256 đô la.

**Cách giải từng bước:**

1. **Bước 1.** Gọi $R$ là doanh thu (đô la), $x$ là số người vượt quá 35. Xe 50 chỗ nên $35 + x \le 50 \Rightarrow x \le 15$. Miền: $0 \le x \le 15$.
2. **Bước 2, 3.** Số người $35 + x$, giá mỗi người $60 - x$:

$$
R(x) = (35 + x)(60 - x) = 2100 - 35x + 60x - x^2 = 2100 + 25x - x^2.
$$

3. **Bước 4.** $R'(x) = 25 - 2x = 0 \Rightarrow 2x = 25 \Rightarrow x = 12.5$.
4. Số người phải nguyên: xét $x = 12$ và $x = 13$, cùng hai mút:
   - $R(12) = 47 \times 48 = 2256$.
   - $R(13) = 48 \times 47 = 2256$.
   - $R(0) = 35 \times 60 = 2100$.
   - $R(15) = 50 \times 45 = 2250$.
5. **Bước 5.** Lớn nhất $2256$ tại $x = 12$ hoặc $x = 13$, tức nhóm $35 + 12 = 47$ hoặc $35 + 13 = 48$ người.

![Doanh thu xe buýt câu 43](../hinh/b05-c43-xe-buyt.png)

*Nhìn vào đâu: đỉnh parabol ở $x = 12.5$ (vạch chấm) không dùng được; hai điểm đỏ $x = 12$ và $x = 13$ cao bằng nhau và cao nhất trong các số nguyên.*

**Lỗi dễ mắc:** trả lời "12.5 người" hoặc "12, 13 người" (quên cộng 35); lấy $R(12.5) = 2256.25$ làm doanh thu tối đa; quên giới hạn $x \le 15$.
:::
::::

:::: cau Câu 142 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Một công ty bán bình nước giữ nhiệt với giá 20 đô la mỗi chiếc và bán được 1.000 chiếc mỗi tháng. Qua khảo sát, công ty ước tính rằng mỗi lần tăng giá thêm 2 đô la, họ sẽ bán ít hơn 100 chiếc mỗi tháng. Chi phí sản xuất mỗi bình là 12 đô la. Hỏi công ty nên bán bình nước với giá bao nhiêu để lợi nhuận hàng tháng lớn nhất?

::: pa
- A. 26 đô la
- B. 24 đô la
- C. 25 đô la
- D. 27 đô la
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Gọi $x$ là số lần tăng giá 2 đô la. Giá bán $20 + 2x$; số bình bán $1000 - 100x$.
2. Lãi mỗi bình $=$ giá bán $-$ chi phí $= (20 + 2x) - 12 = 8 + 2x$.
3. Lợi nhuận tháng:

$$
P(x) = (8 + 2x)(1000 - 100x) = 8000 - 800x + 2000x - 200x^2 = 8000 + 1200x - 200x^2.
$$

4. $P'(x) = 1200 - 400x = 0 \Rightarrow 400x = 1200 \Rightarrow x = 3$. $P''(x) = -400 < 0$: cực đại.
5. Giá bán $= 20 + 2 \cdot 3 = 26$ đô la. Lợi nhuận $P(3) = 14 \times 700 = 9800$ đô la.

![Lợi nhuận bình nước câu 142](../hinh/b05-c142-loi-nhuan.png)

*Nhìn vào đâu: đỉnh tại $x = 3$ (giá 26); các giá 24, 25, 27 nằm thấp hơn trên cùng đường cong.*

**Vì sao các phương án khác sai:**
- B. Giá 24 ứng với $x = 2$: $P = 12 \times 800 = 9600$.
- C. Giá 25 ứng với $x = 2.5$: $P = 13 \times 750 = 9750$.
- D. Giá 27 ứng với $x = 3.5$: $P = 15 \times 650 = 9750$.

Cả ba đều nhỏ hơn $9800$. Nếu quên trừ chi phí 12 đô la (tối đa doanh thu $(20 + 2x)(1000 - 100x)$) sẽ ra $x = 0$, giá 20, không có trong phương án.

**Lỗi dễ mắc:** quên trừ chi phí mỗi bình; trả lời $x = 3$ thay vì giá bán $26$.
:::
::::

:::: cau Câu 261 · Đề mẫu 1 — Từ xa, câu 9 · 📘 ĐỀ MẪU
Một hãng cho thuê tàu du lịch (sức chứa tối đa 60 người) cho nhóm từ 40 người trở lên. Nếu nhóm có đúng 40 người thì mỗi người phải trả 80 đô la. Nếu nhóm có trên 40 người thì giá thuê của mỗi người trong nhóm được giảm đi 1 đô la cho mỗi người vượt quá 40. Xác định quy mô nhóm để doanh thu đạt tối đa.

::: giai
**Kết quả:** nhóm 60 người, mỗi người trả 60 đô la, doanh thu tối đa 3,600 đô la.

**Cách giải từng bước:**

1. Gọi $x$ là số người vượt quá 40. Tàu chứa tối đa 60 người: $40 + x \le 60 \Rightarrow x \le 20$. Miền $0 \le x \le 20$.
2. Số người $40 + x$; giá mỗi người $80 - x$.
3. Doanh thu:

$$
R(x) = (40 + x)(80 - x) = 3200 - 40x + 80x - x^2 = 3200 + 40x - x^2.
$$

4. $R'(x) = 40 - 2x = 0 \Rightarrow x = 20$. $R''(x) = -2 < 0$: cực đại.
5. $x = 20$ nằm trong miền (trùng mút phải). So với mút trái: $R(0) = 40 \times 80 = 3200$; $R(20) = 60 \times 60 = 3600$.
6. Quy mô nhóm $40 + 20 = 60$ người, giá mỗi người $80 - 20 = 60$ đô la.

![Doanh thu thuê tàu câu 261](../hinh/b05-c261-thue-tau.png)

*Nhìn vào đâu: trong miền $0 \le x \le 20$, doanh thu tăng liên tục và cao nhất ở mút phải $x = 20$ (đúng là đỉnh parabol); phần nét đứt vượt sức chứa tàu, không xét.*

Bài giải theo kiểu đi thi: xem PDF2, phần tối ưu một biến.

**Lỗi dễ mắc:** trả lời $x = 20$ mà không đổi về quy mô nhóm 60 người; quên ràng buộc sức chứa (nếu đỉnh nằm ngoài miền thì phải lấy mút).
:::
::::

:::: cau Câu 290 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Hai nhà máy công nghiệp A và B cách nhau 18 dặm và thải ra lần lượt 80 ppm (phần triệu) và 720 ppm một loại vật chất hạt. Nhà máy A được bao quanh bởi một khu vực giới hạn có bán kính 1 dặm, ở đó không cho phép nhà ở, còn khu vực giới hạn bao quanh nhà máy B có bán kính 2 dặm. Nồng độ chất ô nhiễm đến một điểm Q bất kỳ từ mỗi nhà máy giảm tỷ lệ nghịch với khoảng cách từ nhà máy đó đến Q. Hỏi một ngôi nhà nên ở vị trí nào trên con đường nối hai nhà máy để giảm thiểu ô nhiễm đến từ cả hai nhà máy?

::: pa
- A. 13.5 dặm tính từ nhà máy A
- B. 4.5 dặm tính từ nhà máy A
- C. 12.5 dặm tính từ nhà máy A
- D. 10 dặm tính từ nhà máy A
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Gọi $x$ là khoảng cách từ nhà tới A (dặm); tới B là $18 - x$.
2. Miền: $x \ge 1$ (vùng cấm quanh A) và $18 - x \ge 2 \Rightarrow x \le 16$ (vùng cấm quanh B). Vậy $1 \le x \le 16$.
3. Hàm ô nhiễm: $P(x) = \dfrac{80}{x} + \dfrac{720}{18 - x}$.
4. $P'(x) = -\dfrac{80}{x^2} + \dfrac{720}{(18 - x)^2}$.
5. $P'(x) = 0 \Rightarrow 720x^2 = 80(18 - x)^2 \Rightarrow 9x^2 = (18 - x)^2$.
6. Lấy căn (hai vế dương): $3x = 18 - x \Rightarrow 4x = 18 \Rightarrow x = 4.5$, thuộc miền. (Trường hợp $3x = -(18 - x)$ cho $x = -9$, loại.)
7. So với mút: $P(1) = 80 + \dfrac{720}{17} \approx 122.35$; $P(4.5) = \dfrac{80}{4.5} + \dfrac{720}{13.5} \approx 17.78 + 53.33 = 71.11$; $P(16) = 5 + 360 = 365$. Nhỏ nhất tại $x = 4.5$.

![Tổng ô nhiễm câu 290](../hinh/b05-c290-o-nhiem.png)

*Nhìn vào đâu: đáy của đường cong tại $x = 4.5$, gần nhà máy A (thải ít) và xa nhà máy B (thải nhiều); các điểm xám $10$, $12.5$, $13.5$ cao hơn hẳn.*

**Vì sao các phương án khác sai:**
- A. $13.5 = 18 - 4.5$ là khoảng cách tới **B**, không phải tới A; $P(13.5) \approx 165.9$.
- C. $P(12.5) \approx 137.3$, lớn hơn $71.11$.
- D. $P(10) = 8 + 90 = 98$, lớn hơn $71.11$.

**Lỗi dễ mắc:** nhầm khoảng cách tới A với tới B; lấy cùng bán kính 1 dặm cho cả hai vùng cấm; quên lấy căn mà giải $9x^2 = (18-x)^2$ bằng khai triển rồi tính nhầm.
:::
::::

### Lỗi hay gặp

- Không biểu diễn mọi đại lượng qua **một** biến (số người, giá) trước khi đạo hàm.
- Quên miền giá trị (sức chứa tối đa, số người tối thiểu): nếu đỉnh nằm ngoài miền thì giá trị tối ưu ở đầu mút.
- Bài toán giá: lượng bán $=$ lượng hiện tại $-$ (mức giảm) $\cdot \dfrac{\text{giá mới} - \text{giá cũ}}{\text{bước tăng giá}}$; quên chia bước tăng giá.

::: luyen Luyện thêm dạng 5.4 (bài biên soạn)
**Câu L-5.4.1.** Một xe 45 chỗ cho nhóm từ 30 người trở lên thuê. Nhóm 30 người thì mỗi người trả 50 đô la; mỗi người vượt quá 30 làm giá mỗi người giảm 1 đô la. Quy mô nhóm và doanh thu tối đa là:

- A. 45 người, $1575$ đô la
- B. 30 người, $1500$ đô la
- C. 40 người, $1600$ đô la
- D. 40 người, $2000$ đô la

**Đáp án:** C.

1. Nhóm $n$ người ($30 \le n \le 45$): giá mỗi người $50 - (n - 30) = 80 - n$; doanh thu $R(n) = n(80 - n) = 80n - n^2$.
2. $R'(n) = 80 - 2n = 0 \Rightarrow n = 40$, nằm trong $[30;\, 45]$.
3. $R(40) = 40 \cdot 40 = 1600$ đô la (so với $R(30) = 1500$, $R(45) = 1575$).

Nhiễu: A lấy luôn sức chứa tối đa; D giữ giá 50 đô la cho cả nhóm 40 người.

**Câu L-5.4.2.** Một cửa hàng bán giá 30 đô la mỗi chiếc, bán được 600 chiếc mỗi tháng. Cứ tăng giá 5 đô la thì bán ít đi 50 chiếc. Chi phí mỗi chiếc là 20 đô la. Giá bán để lợi nhuận lớn nhất là:

- A. $55$ đô la
- B. $45$ đô la
- C. $30$ đô la
- D. $90$ đô la

**Đáp án:** A.

1. Giá $x$: lượng bán $600 - 50 \cdot \dfrac{x - 30}{5} = 600 - 10(x - 30) = 900 - 10x$.
2. Lợi nhuận $P(x) = (x - 20)(900 - 10x) = -10x^2 + 1100x - 18000$.
3. $P'(x) = -20x + 1100 = 0 \Rightarrow x = 55$ đô la (lợi nhuận $35 \cdot 350 = 12250$ đô la).

Nhiễu: B tối đa doanh thu $x(900 - 10x)$ (quên chi phí 20 đô la); D là giá làm lượng bán bằng 0.
:::
