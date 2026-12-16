# Bài 1 — Hàm số và giới hạn

::: bang Bài này trong bộ tài liệu
Bài 1 thuộc nhóm kiến thức **hàm số và mô hình kinh tế** (nền cho mọi bài sau): đọc một hàm, thay số vào hàm, ghép hai hàm, lập hàm doanh thu, chi phí, lợi nhuận, tìm điểm cân bằng, điểm hòa vốn, và tính giới hạn (giá trị mà hàm "tiến tới"). Ngân hàng có 28 câu, chia thành 4 chủ đề; tài liệu tách thành 8 dạng vì mỗi chủ đề gồm hai cách làm khác nhau.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 1.1.a. Tập xác định, giá trị của hàm, hàm từng khúc | 1.1 | 3 | 1, 2, 109 | | |
| 1.1.b. Hàm hợp | 1.1 | 6 | 4, 111, 299, 309, 322, 325 | | 299, 309, 322, 325 |
| 1.2.a. Doanh thu, chi phí, lợi nhuận | 1.2 | 5 | 3, 118, 180, 119, 121 | | |
| 1.2.b. Lập mô hình lợi nhuận theo giá bán | 1.2 | 1 | 5 | | |
| 1.3.a. Cân bằng thị trường | 1.3 | 2 | 6, 120 | | |
| 1.3.b. Phân tích hòa vốn | 1.3 | 3 | 7, 117, 237 | 237 | |
| 1.4.a. Giới hạn tại một điểm | 1.4 | 2 | 8, 107 | | |
| 1.4.b. Giới hạn tại vô hạn, giá trị dài hạn | 1.4 | 6 | 9, 108, 173, 110, 294, 270 | | |

Bốn câu đề thật của bài đều là **hàm hợp** dạng "cho $f(x)$ và $g(x)$, tìm $f(g(x))$": đây là dạng phải làm chắc nhất của Bài 1.
:::

## Dạng 1.1.a. Tập xác định, giá trị của hàm, hàm từng khúc

*(thuộc chủ đề 1.1)*

::: kien_thuc
**Hàm là gì.** Hàm $f$ là một "cỗ máy": bỏ vào một số $x$ (đầu vào), máy trả ra **đúng một** số $f(x)$ (đầu ra). Ký hiệu $f(x)$ đọc là "$f$ của $x$", **không phải** $f$ nhân $x$.

Ví dụ: $f(x) = 2x + 3$. Bỏ vào $x = 4$ thì máy làm phép tính $2 \cdot 4 + 3 = 8 + 3 = 11$, nên $f(4) = 11$.

- $x$ gọi là **biến độc lập** (ta tự chọn), $y = f(x)$ là **biến phụ thuộc** (phụ thuộc vào $x$).
- **Tập xác định** là tập mọi số $x$ được phép bỏ vào máy, tức là mọi $x$ làm biểu thức **có nghĩa**. Nếu đề không nói gì thêm thì ta tự tìm (gọi là miền xác định tự nhiên).

**Khi nào biểu thức không có nghĩa?** Ở mức của môn này chỉ có hai trường hợp:

1. **Chia cho 0.** Phân số $\dfrac{1}{x - 2}$ không tính được khi $x = 2$ vì mẫu bằng $0$. Điều kiện: mẫu $\ne 0$.
2. **Căn bậc hai của số âm.** $\sqrt{-4}$ không có trong số thực. Điều kiện: biểu thức dưới căn $\ge 0$. Chú ý $\sqrt{0} = 0$ vẫn tính được, nên dấu "bằng" được nhận.

Nếu mẫu là thứ luôn dương, ví dụ $x^2 + 4$ (vì $x^2 \ge 0$ nên $x^2 + 4 \ge 4$), thì mẫu không bao giờ bằng $0$, không cần đặt điều kiện cho mẫu.

**Giải bất phương trình bậc nhất** (nhắc lại, xem thêm Bài 0): làm như phương trình, chuyển vế thì đổi dấu số hạng. Riêng khi **nhân hoặc chia hai vế cho số âm thì phải đổi chiều** dấu bất đẳng thức. Ví dụ $-2x \le -6 \Rightarrow x \ge 3$ (chia cho $-2$, dấu $\le$ đổi thành $\ge$).

**Viết tập hợp bằng khoảng.** "$x \le \dfrac{3}{2}$" viết là $\left(-\infty;\, \dfrac{3}{2}\right]$. Ngoặc vuông "]" nghĩa là **có lấy** đầu mút $\dfrac{3}{2}$, ngoặc tròn "(" nghĩa là **không lấy** (vô cực luôn dùng ngoặc tròn).

**Tính giá trị của hàm** $f(a)$: thay $x = a$ vào **mọi chỗ** có $x$, đặt $a$ trong ngoặc, rồi tính theo thứ tự: ngoặc → lũy thừa, căn → nhân, chia → cộng, trừ.

**Hàm từng khúc** (hàm cho bởi nhiều công thức): mỗi công thức đi kèm một điều kiện của biến. Muốn tính $S(a)$, trước hết xem $a$ thỏa điều kiện nào, rồi **chỉ** dùng công thức đó.

**Đọc biến thời gian.** "$t$ năm sau kể từ ngày 1 tháng 1 năm 2000": $t = 2$ là ngày 1 tháng 1 năm 2002; $t = 7.5$ là 7 năm rưỡi sau, tức 7 năm 6 tháng, là ngày 1 tháng 7 năm 2007 (nửa năm là 6 tháng, **không** phải tháng 5).
:::

::: cong_thuc
**Điều kiện xác định:**

$$
\frac{A}{B} \ \text{có nghĩa} \iff B \ne 0, \qquad \sqrt{A} \ \text{có nghĩa} \iff A \ge 0
$$

$A$, $B$ là các biểu thức chứa $x$. Dùng khi đề hỏi "tập xác định" hoặc khi cần kiểm tra một số có được thay vào hàm hay không.

**Hàm từng khúc:**

$$
S(t) = \begin{cases} \text{công thức 1} & \text{khi } t \text{ thỏa điều kiện 1} \\ \text{công thức 2} & \text{khi } t \text{ thỏa điều kiện 2} \end{cases}
$$

Thay số vào **đúng một** dòng, dòng có điều kiện đúng với giá trị $t$ đang xét.
:::

::: nhan_dien
- **Từ khóa:** "tập xác định", "miền xác định", "tính $f(a)$", "giá trị của hàm tại", "hàm xác định từng khúc", "khi $t \le 5$ … khi $t > 5$", "giá cổ phiếu vào năm …".
- **Đề yêu cầu:** một tập hợp (khoảng) các giá trị $x$, hoặc một con số $f(a)$.
- **Phương pháp:** điều kiện mẫu $\ne 0$, dưới căn $\ge 0$; thay số cẩn thận.
- **Các bước:**
  1. Tập xác định: viết điều kiện cho từng mẫu và từng căn, bỏ những mẫu luôn dương.
  2. Giải từng điều kiện, kết hợp lại, viết bằng khoảng (chú ý ngoặc vuông hay tròn).
  3. Tính $f(a)$: kiểm tra $a$ thuộc tập xác định (hoặc thuộc nhánh nào), thay $a$ vào mọi chỗ có $x$, tính từng bước.
  4. Nếu đề hỏi ý nghĩa: đổi biến về thời gian, đơn vị thực tế.
:::

::: vi_du
**Ví dụ 1 (cực dễ).** Cho $f(x) = 3x - 5$. Tính $f(2)$ và $f(-1)$.

$f(2) = 3 \cdot 2 - 5 = 6 - 5 = 1$.

$f(-1) = 3 \cdot (-1) - 5 = -3 - 5 = -8$. Chú ý đặt $-1$ trong ngoặc khi thay.

**Ví dụ 2.** Tìm tập xác định của $g(x) = \dfrac{\sqrt{7 - 2x}}{x + 2}$.

- Điều kiện căn: $7 - 2x \ge 0 \Rightarrow -2x \ge -7 \Rightarrow x \le \dfrac{7}{2}$ (chia cho $-2$ nên đổi chiều).
- Điều kiện mẫu: $x + 2 \ne 0 \Rightarrow x \ne -2$.
- Kết hợp: mọi $x \le \dfrac{7}{2}$ trừ $x = -2$, viết là $\left(-\infty;\, -2\right) \cup \left(-2;\, \dfrac{7}{2}\right]$.

**Ví dụ 3.** Cho $h(t) = 2t + 1$ khi $t < 4$ và $h(t) = t^2$ khi $t \ge 4$. Tính $h(3)$ và $h(5)$.

- $t = 3 < 4$ nên dùng dòng 1: $h(3) = 2 \cdot 3 + 1 = 7$.
- $t = 5 \ge 4$ nên dùng dòng 2: $h(5) = 5^2 = 25$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 1.1.a (3 câu)

:::: cau Câu 1 · Ví dụ 1, Bài 1 · 📖 Ví dụ bài giảng
Cho hàm $f(x) = \dfrac{\sqrt{3 - 2x}}{x^2 + 4}$.

- a) Tìm tập xác định của hàm $f$.
- b) Tính giá trị $f(1)$.

::: giai
**Kết quả:** a) $D = \left(-\infty;\, \dfrac{3}{2}\right]$; b) $f(1) = \dfrac{1}{5} = 0.2$.

**Cách giải từng bước:**

**a)** Tập xác định.

1. Hàm có một căn và một mẫu. Ta xét từng thứ.
2. Mẫu $x^2 + 4$: vì $x^2 \ge 0$ với mọi $x$ nên $x^2 + 4 \ge 4$, mẫu luôn dương, không bao giờ bằng $0$. Không cần điều kiện cho mẫu.
3. Căn: cần $3 - 2x \ge 0$.
4. Chuyển $3$ sang phải: $-2x \ge -3$.
5. Chia hai vế cho $-2$ (số âm, đổi chiều): $x \le \dfrac{-3}{-2} \Rightarrow x \le \dfrac{3}{2}$.
6. Có lấy $x = \dfrac{3}{2}$ vì khi đó dưới căn bằng $0$ và $\sqrt{0} = 0$. Vậy $D = \left(-\infty;\, \dfrac{3}{2}\right]$.

**b)** Tính $f(1)$.

1. Kiểm tra: $1 \le \dfrac{3}{2} = 1.5$ nên $x = 1$ thuộc tập xác định.
2. Thay $x = 1$:

$$
f(1) = \frac{\sqrt{3 - 2 \cdot 1}}{1^2 + 4} = \frac{\sqrt{3 - 2}}{1 + 4} = \frac{\sqrt{1}}{5} = \frac{1}{5} = 0.2
$$

**Lỗi dễ mắc:** đặt thêm điều kiện $x^2 + 4 \ne 0$ rồi loại nhầm giá trị nào đó; chia cho $-2$ mà không đổi chiều (ra sai $x \ge \dfrac{3}{2}$); viết ngoặc tròn ở $\dfrac{3}{2}$ (bỏ mất đầu mút).
:::
::::

:::: cau Câu 2 · Ví dụ 2, Bài 1 · 📖 Ví dụ bài giảng
Thương hiệu giầy Ugg của tập đoàn Deckers Outdoor có mặt trên thị trường từ năm 1979, đến năm 2003 doanh số bán hàng tăng nhanh làm cho giá cổ phiếu tăng mạnh. Gọi $S(t)$ là giá cổ phiếu của tập đoàn $t$ năm sau kể từ ngày 1 tháng 1 năm 2000, người ta ước lượng được $S(t) = 8.1 - 1.7t$ nếu $t < 3$ và $S(t) = 6t^2 - 36t + 57$ nếu $t \ge 3$. Tìm và giải thích ý nghĩa của $S(2)$ và $S(7.5)$.

::: giai
**Kết quả:** $S(2) = 4.7$: ngày 1 tháng 1 năm 2002 giá cổ phiếu là 4.7 đô la. $S(7.5) = 124.5$: ngày 1 tháng 7 năm 2007 giá cổ phiếu là 124.5 đô la.

**Cách giải từng bước:**

Viết hàm cho dễ nhìn:

$$
S(t) = \begin{cases} 8.1 - 1.7t & \text{khi } t < 3 \\ 6t^2 - 36t + 57 & \text{khi } t \ge 3 \end{cases}
$$

1. **$S(2)$:** $t = 2$ nhỏ hơn $3$ nên dùng dòng 1.

$$
S(2) = 8.1 - 1.7 \cdot 2 = 8.1 - 3.4 = 4.7
$$

2. Ý nghĩa: $t = 2$ là 2 năm sau ngày 1 tháng 1 năm 2000, tức ngày 1 tháng 1 năm 2002. Khi đó giá cổ phiếu là 4.7 đô la.
3. **$S(7.5)$:** $t = 7.5 \ge 3$ nên dùng dòng 2. Tính từng phần: $7.5^2 = 7.5 \cdot 7.5 = 56.25$.

$$
\begin{aligned}
S(7.5) &= 6 \cdot 56.25 - 36 \cdot 7.5 + 57 \\
&= 337.5 - 270 + 57 \\
&= 67.5 + 57 = 124.5
\end{aligned}
$$

4. Ý nghĩa: $t = 7.5$ năm là 7 năm 6 tháng sau ngày 1 tháng 1 năm 2000, tức ngày 1 tháng 7 năm 2007. Khi đó giá cổ phiếu là 124.5 đô la.

![Đồ thị hàm từng khúc S(t), điểm S(2) và S(7.5)](../hinh/b01-ham-tung-khuc.png)

*Nhìn vào đâu: trước $t = 3$ đồ thị là đường thẳng đi xuống (nhánh 1), từ $t = 3$ trở đi là parabol đi lên (nhánh 2). Điểm $S(2)$ nằm trên nhánh xanh, điểm $S(7.5)$ nằm trên nhánh đỏ. Nếu thay $t = 7.5$ vào nhánh xanh sẽ ra số âm, vô lý với giá cổ phiếu.*

**Lỗi dễ mắc:** thay $t = 7.5$ vào $8.1 - 1.7t$ (ra $-4.65$); quên bình phương trước khi nhân 6; đọc $t = 7.5$ thành "tháng 5 năm 2007".
:::
::::

:::: cau Câu 109 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
HNX là mã cổ phiếu của một công ty được niêm yết trên thị trường chứng khoán. Qua phân tích thị trường, giá cổ phiếu HNX (tính bằng đô-la) có thể biểu diễn được dưới dạng hàm xác định từng khúc: $S(t) = 14.7 + 0.5t$ khi $t \le 5$; $S(t) = 14.2t^2 - 128t - 80$ khi $t > 5$, với $t$ là số năm kể từ năm 2010. Theo hàm số trên, giá cổ phiếu HNX vào năm 2020 ($t = 10$) là bao nhiêu?

::: pa
- A. 30 (đô-la)
- B. 60 (đô-la)
- C. 40 (đô-la)
- D. 50 (đô-la)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Chọn nhánh: $t = 10 > 5$ nên dùng dòng thứ hai $S(t) = 14.2t^2 - 128t - 80$.
2. Tính lũy thừa trước: $10^2 = 100$.
3. Thay số:

$$
\begin{aligned}
S(10) &= 14.2 \cdot 100 - 128 \cdot 10 - 80 \\
&= 1{,}420 - 1{,}280 - 80 \\
&= 140 - 80 = 60
\end{aligned}
$$

4. Giá cổ phiếu năm 2020 là 60 đô-la.

**Vì sao các phương án khác sai:**

- A. 30: không ứng với cách tính đúng nào; thay $t = 10$ vào công thức thứ hai chỉ ra 60. Đây là số gây nhiễu.
- C. 40: tương tự, là số gây nhiễu (ví dụ quên trừ 80 rồi tính sai thì không ra 40; cách chắc chắn là tính lại từng bước như trên).
- D. 50: số gây nhiễu. Chú ý nếu dùng nhầm nhánh thứ nhất thì được $14.7 + 0.5 \cdot 10 = 19.7$, cũng không có trong phương án, nên thấy kết quả không khớp phương án nào là dấu hiệu đã chọn nhầm nhánh.

**Lỗi dễ mắc:** dùng nhánh thứ nhất vì thấy nó đơn giản; nhân $14.2 \cdot 100$ sai thành $142$.
:::
::::

### Lỗi hay gặp

- Chọn nhầm khúc của hàm từng khúc: phải so giá trị $t$ với điều kiện ($t \le 5$ hay $t \gt 5$) **trước** khi thay số. Điểm biên ($t = 5$) thuộc khúc có dấu "$\le$" hoặc "$\ge$".
- Tính $t$ sai mốc: "năm 2020, $t$ tính từ 2010" thì $t = 2020 - 2010 = 10$, không phải $t = 2020$.
- Tập xác định: chỉ nhớ một điều kiện. Có căn thì biểu thức dưới căn $\ge 0$, có mẫu thì mẫu $\ne 0$, có cả hai thì lấy phần chung.
- Thay số vào $2t^2$: bình phương trước rồi mới nhân hệ số ($2 \cdot 6^2 = 2 \cdot 36$), không tính $(2 \cdot 6)^2$.

::: luyen Luyện thêm dạng 1.1.a (bài biên soạn)
**Câu L-1.1.a.1.** Giá một cổ phiếu (đô la) theo số năm $t$ kể từ năm 2018 là: $S(t) = 12 + 0{,}4t$ khi $t \le 4$; $S(t) = 2t^2 - 10t + 9$ khi $t \gt 4$. Giá cổ phiếu năm 2024 là:

- A. $14{,}4$ đô la
- B. $93$ đô la
- C. $21$ đô la
- D. $81$ đô la

**Đáp án:** C.

1. Năm 2024 ứng với $t = 2024 - 2018 = 6$.
2. Vì $6 \gt 4$ nên dùng khúc thứ hai: $S(6) = 2 \cdot 6^2 - 10 \cdot 6 + 9$.
3. $= 2 \cdot 36 - 60 + 9 = 72 - 60 + 9 = 21$ đô la.

Nhiễu: A là $12 + 0{,}4 \cdot 6$ (dùng nhầm khúc thứ nhất); B là $(2 \cdot 6)^2 - 60 + 9$ (bình phương cả hệ số); D là $72 + 9$ (quên số hạng $-10t$).
:::

## Dạng 1.1.b. Hàm hợp

*(thuộc chủ đề 1.1)*

::: kien_thuc
**Hàm hợp là "hai cỗ máy nối tiếp".** Bỏ $x$ vào máy $g$, được $g(x)$; lấy $g(x)$ bỏ tiếp vào máy $f$, được $f(g(x))$ (còn viết $f[g(x)]$).

Ví dụ: $g(x) = x + 1$ và $f(x) = x^2$. Với $x = 3$: $g(3) = 4$, rồi $f(4) = 16$. Vậy $f(g(3)) = 16$.

**Tìm công thức của $f(g(x))$:** trong công thức của $f$, chỗ nào có biến thì **thay cả cụm $g(x)$ vào đó, đặt trong ngoặc**. Ví dụ $f(x) = x^2 + 3x$, $g(x) = x - 1$:

$$
f(g(x)) = (x - 1)^2 + 3(x - 1)
$$

rồi khai triển và gom các số hạng giống nhau.

**Thứ tự quan trọng:** $f(g(x))$ (làm $g$ trước) thường **khác** $g(f(x))$ (làm $f$ trước).

**Kiến thức nền cần dùng** (xem Bài 0):

- Hằng đẳng thức: $(x + a)^2 = x^2 + 2ax + a^2$ và $(x - a)^2 = x^2 - 2ax + a^2$. Ví dụ $(x - 2)^2 = x^2 - 4x + 4$; không được viết $(x - 2)^2 = x^2 - 4$.
- Nhân số vào ngoặc, chú ý dấu: $-3(x - 1) = -3x + 3$ (âm nhân âm ra dương).
- Gom số hạng: $-2x - 3x = -5x$; $1 + 3 + 2 = 6$.

**Mẹo kiểm tra nhanh bằng cách thay số:** chọn $x = 0$. Tính $g(0)$, rồi $f(g(0))$, được một số. Thay $x = 0$ vào từng phương án, phương án đúng phải cho cùng số đó. Thay $x = 0$ vào một đa thức chỉ còn lại số hạng tự do, nên rất nhanh.
:::

::: cong_thuc
**Hàm hợp:**

$$
y = f(u), \quad u = g(x) \ \Longrightarrow \ y = f\left[g(x)\right]
$$

$u$ là biến trung gian. Thay **toàn bộ** $u$ trong $f(u)$ bằng biểu thức $g(x)$.

**Bình phương một tổng, một hiệu:**

$$
(x + a)^2 = x^2 + 2ax + a^2, \qquad (x - a)^2 = x^2 - 2ax + a^2
$$
:::

::: nhan_dien
- **Từ khóa:** "hàm hợp", "biểu thức của $f(g(x))$", "$f[g(x)]$", hoặc bài thực tế "mức A phụ thuộc B, B phụ thuộc thời gian $t$; tìm A theo $t$".
- **Đề yêu cầu:** một công thức mới (đa thức theo $x$ hoặc theo $t$).
- **Phương pháp:** thay cụm $g(x)$ vào mọi chỗ có biến của $f$.
- **Các bước:**
  1. Xác định hàm nào ở **ngoài** (làm sau) và hàm nào ở **trong** (làm trước). Trong $f(g(x))$: $f$ ở ngoài, $g$ ở trong.
  2. Viết công thức hàm ngoài, thay biến bằng $(g(x))$ có ngoặc.
  3. Khai triển bình phương bằng hằng đẳng thức, nhân số vào ngoặc (chú ý dấu).
  4. Gom: số hạng $x^2$, số hạng $x$, số tự do.
  5. Kiểm tra bằng $x = 0$.
:::

::: vi_du
**Ví dụ 1 (cực dễ).** $f(x) = 2x + 1$, $g(x) = x + 3$. Tìm $f(g(x))$ và $g(f(x))$.

- $f(g(x)) = 2(x + 3) + 1 = 2x + 6 + 1 = 2x + 7$.
- $g(f(x)) = (2x + 1) + 3 = 2x + 4$.
- Hai kết quả khác nhau: thứ tự quan trọng.

**Ví dụ 2 (tài liệu biên soạn).** $f(u) = u^2 + 2u + 3$, $g(x) = x - 2$. Tìm $f(g(x))$.

$$
\begin{aligned}
f(g(x)) &= (x - 2)^2 + 2(x - 2) + 3 \\
&= (x^2 - 4x + 4) + (2x - 4) + 3 \\
&= x^2 + (-4x + 2x) + (4 - 4 + 3) \\
&= x^2 - 2x + 3
\end{aligned}
$$

Kiểm tra $x = 0$: $g(0) = -2$, $f(-2) = 4 - 4 + 3 = 3$; công thức cho $0 - 0 + 3 = 3$. Khớp.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 1.1.b (6 câu)

:::: cau Câu 4 · Ví dụ 4, Bài 1 · 📖 Ví dụ bài giảng
Cho các hàm: $f(u) = u^2 + 3u + 1$; $g(x) = x + 1$. Tìm các hàm hợp $f[g(x)]$ và $g[f(u)]$.

::: giai
**Kết quả:** $f[g(x)] = x^2 + 5x + 5$; $g[f(u)] = u^2 + 3u + 2$.

**Cách giải từng bước:**

**$f[g(x)]$:** hàm ngoài là $f$, thay $u$ bằng $(x + 1)$.

$$
\begin{aligned}
f[g(x)] &= (x + 1)^2 + 3(x + 1) + 1 \\
&= (x^2 + 2x + 1) + (3x + 3) + 1 \\
&= x^2 + (2x + 3x) + (1 + 3 + 1) \\
&= x^2 + 5x + 5
\end{aligned}
$$

**$g[f(u)]$:** hàm ngoài là $g$. Công thức $g$ là "biến cộng 1", thay biến bằng $(u^2 + 3u + 1)$.

$$
g[f(u)] = (u^2 + 3u + 1) + 1 = u^2 + 3u + 2
$$

Kiểm tra $x = 0$: $g(0) = 1$, $f(1) = 1 + 3 + 1 = 5$; công thức $f[g(x)]$ cho $0 + 0 + 5 = 5$. Khớp.

**Lỗi dễ mắc:** khai triển $(x + 1)^2$ thành $x^2 + 1$ (thiếu $2x$); nghĩ hai hàm hợp bằng nhau.
:::
::::

:::: cau Câu 111 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Một nghiên cứu về môi trường của một vùng cho biết mức carbon monoxide trung bình hàng ngày trong không khí là $c(p) = 0.5p + 1$ (ppm) khi dân số là $p$ (nghìn người). Ước tính rằng $t$ năm sau kể từ bây giờ, dân số của vùng sẽ là $p(t) = 10 + 0.1t^2$ nghìn người. Hàm biểu diễn mức carbon monoxide trong không khí theo thời gian là hàm nào trong các hàm dưới đây?

::: pa
- A. $c(t) = 0.05t^2 + 11$
- B. $c(t) = 0.5t^2 + 6$
- C. $c(t) = 0.05t^2 + 6$
- D. $c(t) = 0.01t^2 + 6$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Mức khí $c$ phụ thuộc dân số $p$; dân số $p$ phụ thuộc thời gian $t$. Vậy $c$ theo $t$ là hàm hợp $c(p(t))$: hàm ngoài là $c$, hàm trong là $p(t)$.
2. Thay $p$ bằng $(10 + 0.1t^2)$:

$$
\begin{aligned}
c(p(t)) &= 0.5\,(10 + 0.1t^2) + 1 \\
&= 0.5 \cdot 10 + 0.5 \cdot 0.1t^2 + 1 \\
&= 5 + 0.05t^2 + 1 \\
&= 0.05t^2 + 6
\end{aligned}
$$

3. Kiểm tra với $t = 0$: $p(0) = 10$, $c(10) = 0.5 \cdot 10 + 1 = 6$; công thức C cho $6$. Khớp.

**Vì sao các phương án khác sai:**

- A. $0.05t^2 + 11$: chỉ nhân $0.5$ vào $0.1t^2$ mà quên nhân vào $10$ (lấy $10 + 1 = 11$).
- B. $0.5t^2 + 6$: quên nhân $0.1$, tức là $0.5 \cdot 0.1$ bị tính thành $0.5$.
- D. $0.01t^2 + 6$: nhân nhầm $0.1 \cdot 0.1 = 0.01$ thay vì $0.5 \cdot 0.1 = 0.05$.

**Lỗi dễ mắc:** nhân $0.5$ vào ngoặc không đủ hai số hạng; tính $0.5 \cdot 0.1$ sai (đúng là $0.05$).
:::
::::

:::: cau Câu 299 · Đề thi thật 29-11-2026 — mã 26723 câu 4 · ⭐ ĐỀ THẬT
Cho $f(x) = x^2 + 3x - 2$ và $g(x) = x + 1$. Khi đó, biểu thức của $f(g(x))$ là:

::: pa
- A. $x^2 - 5x + 1$
- B. $x^2 + 5x + 2$
- C. $x^2 + 5x - 1$
- D. $x^2 - 3x + 1$
:::

::: giai
**Đáp án: B** (khớp đáp án tham khảo của trung tâm luyện thi).

**Cách giải từng bước:**

1. Hàm ngoài $f$, hàm trong $g(x) = x + 1$. Thay $x$ trong $f$ bằng $(x + 1)$.
2. Khai triển:

$$
\begin{aligned}
f(g(x)) &= (x + 1)^2 + 3(x + 1) - 2 \\
&= (x^2 + 2x + 1) + (3x + 3) - 2 \\
&= x^2 + (2x + 3x) + (1 + 3 - 2) \\
&= x^2 + 5x + 2
\end{aligned}
$$

3. Kiểm tra $x = 0$: $g(0) = 1$, $f(1) = 1 + 3 - 2 = 2$. Phương án B cho $2$. Khớp.

**Vì sao các phương án khác sai** (thay $x = 0$, đáp số phải bằng $2$):

- A. $x^2 - 5x + 1$: cho $1 \ne 2$. Hệ số của $x$ âm là dấu hiệu sai dấu khi khai triển (đúng phải là $+2x + 3x = +5x$).
- C. $x^2 + 5x - 1$: cho $-1 \ne 2$. Ra từ việc khai triển $3(x + 1)$ thành $3x$ (quên nhân 3 vào số 1): $x^2 + 2x + 1 + 3x - 2 = x^2 + 5x - 1$.
- D. $x^2 - 3x + 1$: cho $1 \ne 2$. Sai cả hệ số $x$ lẫn số tự do, không phải $f(g(x))$.

**Lỗi dễ mắc:** viết $(x + 1)^2 = x^2 + 1$; quên nhân 3 vào cả hai số hạng trong ngoặc.
:::
::::

:::: cau Câu 309 · Đề thi thật 29-11-2026 — mã 26724 câu 4 · ⭐ ĐỀ THẬT
Cho $f(x) = x^2 - 3x + 1$ và $g(x) = x - 1$. Khi đó, biểu thức của $f(g(x))$ là:

::: pa
- A. $x^2 - 3x + 1$
- B. $x^2 + x - 1$
- C. $x^2 - 5x + 5$
- D. $x^2 - x - 1$
:::

::: giai
**Đáp án: C** (khớp đáp án tham khảo của trung tâm luyện thi).

**Cách giải từng bước:**

1. Thay $x$ trong $f$ bằng $(x - 1)$.
2. Khai triển, chú ý $-3(x - 1) = -3x + 3$:

$$
\begin{aligned}
f(g(x)) &= (x - 1)^2 - 3(x - 1) + 1 \\
&= (x^2 - 2x + 1) + (-3x + 3) + 1 \\
&= x^2 + (-2x - 3x) + (1 + 3 + 1) \\
&= x^2 - 5x + 5
\end{aligned}
$$

3. Kiểm tra $x = 0$: $g(0) = -1$, $f(-1) = (-1)^2 - 3 \cdot (-1) + 1 = 1 + 3 + 1 = 5$. Phương án C cho $5$. Khớp.

**Vì sao các phương án khác sai** (thay $x = 0$, đáp số phải bằng $5$):

- A. $x^2 - 3x + 1$: đây chính là $f(x)$, chưa thay $g$ vào. Cho $1 \ne 5$.
- B. $x^2 + x - 1$: cho $-1 \ne 5$; là số gây nhiễu, sai dấu ở cả hệ số $x$ và số tự do.
- D. $x^2 - x - 1$: đây là $f(x + 1) = x^2 + 2x + 1 - 3x - 3 + 1$, tức là nhầm $g(x) = x + 1$. Cho $-1 \ne 5$.

**Lỗi dễ mắc:** viết $-3(x - 1) = -3x - 3$ (sai dấu); khai triển $(x - 1)^2$ thành $x^2 + 2x + 1$.
:::
::::

:::: cau Câu 322 · Đề thi thật 12-12-2026 — mã 26723 câu 4 · ⭐ ĐỀ THẬT
Cho $f(x) = x^2 - 3x + 2$ và $g(x) = x - 1$. Khi đó, biểu thức của $f(g(x))$ là:

::: pa
- A. $x^2 - 3x + 1$
- B. $x^2 + x$
- C. $x^2 - 5x + 6$
- D. $x^2 - 7x + 12$
:::

::: giai
**Đáp án: C** (khớp đáp án tham khảo của trung tâm luyện thi).

**Cách giải từng bước:**

1. Thay $x$ trong $f$ bằng $(x - 1)$:

$$
\begin{aligned}
f(g(x)) &= (x - 1)^2 - 3(x - 1) + 2 \\
&= (x^2 - 2x + 1) + (-3x + 3) + 2 \\
&= x^2 + (-2x - 3x) + (1 + 3 + 2) \\
&= x^2 - 5x + 6
\end{aligned}
$$

2. Kiểm tra $x = 0$: $g(0) = -1$, $f(-1) = 1 + 3 + 2 = 6$. Phương án C cho $6$. Khớp.
3. Cách khác (nhanh): $f(x) = x^2 - 3x + 2 = (x - 1)(x - 2)$. Thay $x$ bằng $x - 1$: $f(x - 1) = (x - 2)(x - 3) = x^2 - 5x + 6$.

**Vì sao các phương án khác sai** (thay $x = 0$, đáp số phải bằng $6$):

- A. $x^2 - 3x + 1$: đây là $g(f(x)) = (x^2 - 3x + 2) - 1$, làm ngược thứ tự. Cho $1 \ne 6$.
- B. $x^2 + x$: đây là $f(x + 2) = x^2 + 4x + 4 - 3x - 6 + 2$, nhầm cả hàm trong. Cho $0 \ne 6$.
- D. $x^2 - 7x + 12$: đây là $f(x - 2)$, đáp án của câu 8 cùng đề (có $g(x) = x - 2$). Cho $12 \ne 6$.

**Lỗi dễ mắc:** lẫn với câu cùng đề có $g(x) = x - 2$; làm $g(f(x))$ thay vì $f(g(x))$.
:::
::::

:::: cau Câu 325 · Đề thi thật 12-12-2026 — mã 26723 câu 8 · ⭐ ĐỀ THẬT
Cho $f(x) = x^2 - 3x + 2$ và $g(x) = x - 2$. Khi đó, biểu thức của $f(g(x))$ là:

::: pa
- A. $x^2 - 5x + 6$
- B. $x^2 + x$
- C. $x^2 - 7x + 12$
- D. $x^2 - 3x + 1$
:::

::: giai
**Đáp án: C** (khớp đáp án tham khảo của trung tâm luyện thi).

**Cách giải từng bước:**

1. Thay $x$ trong $f$ bằng $(x - 2)$. Chú ý $(x - 2)^2 = x^2 - 4x + 4$ và $-3(x - 2) = -3x + 6$.

$$
\begin{aligned}
f(g(x)) &= (x - 2)^2 - 3(x - 2) + 2 \\
&= (x^2 - 4x + 4) + (-3x + 6) + 2 \\
&= x^2 + (-4x - 3x) + (4 + 6 + 2) \\
&= x^2 - 7x + 12
\end{aligned}
$$

2. Kiểm tra $x = 0$: $g(0) = -2$, $f(-2) = 4 + 6 + 2 = 12$. Phương án C cho $12$. Khớp.
3. Cách khác: $f(x) = (x - 1)(x - 2)$ nên $f(x - 2) = (x - 3)(x - 4) = x^2 - 7x + 12$.

**Vì sao các phương án khác sai** (thay $x = 0$, đáp số phải bằng $12$):

- A. $x^2 - 5x + 6$: đây là $f(x - 1)$, đáp án của câu 4 cùng đề. Cho $6 \ne 12$.
- B. $x^2 + x$: đây là $f(x + 2)$, sai dấu của hàm trong. Cho $0 \ne 12$.
- D. $x^2 - 3x + 1$: đây là $f(x) - 1$, tức $g(f(x))$ khi $g(x) = x - 1$ (lấy từ câu 4). Cho $1 \ne 12$.

**Lỗi dễ mắc:** khai triển $(x - 2)^2$ thành $x^2 - 4$; viết $-3(x - 2) = -3x - 6$.
:::
::::

### Lỗi hay gặp

- Nhầm thứ tự: $f(g(x))$ là **lấy $g(x)$ thay vào chỗ $x$ của $f$**. Tính $g(f(x))$ là ngược lại, ra kết quả khác.
- Thay mà quên ngoặc: $f(x - 2)$ phải viết $(x - 2)^2 + 2(x - 2) - 3$. Bỏ ngoặc thành $x - 2^2$ là sai.
- Khai triển $(x - 2)^2$ thành $x^2 + 4$ hoặc $x^2 - 4$: đúng là $x^2 - 4x + 4$ (Bài 0).
- Nhân số âm vào ngoặc sai dấu: $-3(x - 1) = -3x + 3$, không phải $-3x - 3$.

::: luyen Luyện thêm dạng 1.1.b (bài biên soạn)
**Câu L-1.1.b.1.** Cho $f(x) = x^2 + 2x - 3$ và $g(x) = x - 2$. Biểu thức của $f(g(x))$ là:

- A. $x^2 + 2x - 5$
- B. $x^2 + 2x - 3$
- C. $x^2 - 6x + 5$
- D. $x^2 - 2x - 3$

**Đáp án:** D.

1. Thay $x - 2$ vào chỗ $x$ của $f$: $f(x - 2) = (x - 2)^2 + 2(x - 2) - 3$.
2. Khai triển: $(x - 2)^2 = x^2 - 4x + 4$; $2(x - 2) = 2x - 4$.
3. Cộng lại: $x^2 - 4x + 4 + 2x - 4 - 3 = x^2 - 2x - 3$.

Nhiễu: A là $g(f(x)) = (x^2 + 2x - 3) - 2$ (đảo thứ tự); B là khai triển sai $(x - 2)^2 = x^2 + 4$; C là nhân sai dấu $2(x - 2) = -2x + 4$.

**Câu L-1.1.b.2.** Mức khí thải trong không khí là $c(p) = 0{,}4p + 2$ (ppm) khi dân số là $p$ nghìn người. Sau $t$ năm, dân số là $p(t) = 8 + 0{,}5t^2$ nghìn người. Hàm biểu diễn mức khí thải theo thời gian là:

- A. $c(t) = 0{,}2t^2 + 5{,}2$
- B. $c(t) = 0{,}2t^2 + 10$
- C. $c(t) = 0{,}2t^2 + 3{,}2$
- D. $c(t) = 0{,}9t^2 + 10$

**Đáp án:** A.

1. Thay $p = 8 + 0{,}5t^2$ vào $c$: $c(t) = 0{,}4(8 + 0{,}5t^2) + 2$.
2. Nhân $0{,}4$ vào **cả hai** số hạng trong ngoặc: $0{,}4 \cdot 8 = 3{,}2$; $0{,}4 \cdot 0{,}5t^2 = 0{,}2t^2$.
3. $c(t) = 3{,}2 + 0{,}2t^2 + 2 = 0{,}2t^2 + 5{,}2$.

Nhiễu: B là quên nhân $0{,}4$ với $8$ (ra $8 + 2 = 10$); C là quên cộng $2$ ở cuối; D là cộng các hệ số thay vì thay hàm.
:::

## Dạng 1.2.a. Doanh thu, chi phí, lợi nhuận

*(thuộc chủ đề 1.2)*

::: kien_thuc
Gọi $x$ là số đơn vị hàng sản xuất và bán được (sản lượng).

- **Giá bán** $p$: số tiền thu về cho **một** đơn vị. Có khi $p$ cố định (ví dụ 23 đô la), có khi $p$ thay đổi theo $x$: $p = p(x)$ (bán nhiều thì phải hạ giá). Hàm $p = D(x)$ gọi là **hàm cầu**.
- **Doanh thu** $R(x)$: tổng tiền thu về = số đơn vị nhân giá mỗi đơn vị. Ví dụ bán 10 cái, mỗi cái 3 đô la: $R = 10 \cdot 3 = 30$.
- **Chi phí** $C(x)$ = **chi phí cố định** (tiền thuê, máy móc: phải trả dù không sản xuất cái nào) + **chi phí biến đổi** (tiền nguyên liệu: mỗi đơn vị tốn một khoản). Ví dụ cố định 1,200, mỗi đơn vị 14: $C(x) = 1{,}200 + 14x$.
- **Lợi nhuận** $P(x)$ = doanh thu − chi phí. Lợi nhuận âm là **lỗ**.
- **Chi phí bình quân** $AC(x)$: chi phí tính trung bình cho mỗi đơn vị = tổng chi phí chia số đơn vị.

**Đơn vị.** Đề hay cho $x$ tính bằng **nghìn đơn vị** và $C$ tính bằng **nghìn đô la**. Khi đó:

- "4,000 máy" ứng với $x = 4$ (không phải $x = 4{,}000$).
- $C(4) = 134.68$ nghĩa là 134,680 đô la.
- $AC = \dfrac{\text{nghìn đô la}}{\text{nghìn máy}}$ = đô la mỗi máy.

**Trừ một ngoặc** (xem Bài 0): $A - (B + C - D) = A - B - C + D$, đổi dấu **mọi** số hạng trong ngoặc.

**Khi nào có lợi nhuận?** Khi $P(x) > 0$. Nếu $P(x) = ax^2 + bx + c$ với $a < 0$ (parabol úp xuống) và $P(x) = 0$ có hai nghiệm $x_1 < x_2$ thì $P(x) > 0$ khi $x$ nằm **giữa hai nghiệm**: $x_1 < x < x_2$.

**Giải phương trình bậc hai** $ax^2 + bx + c = 0$ (xem Bài 0): tính $\Delta = b^2 - 4ac$. Nếu $\Delta > 0$ thì có hai nghiệm $x = \dfrac{-b \pm \sqrt{\Delta}}{2a}$.
:::

::: cong_thuc
$$
R(x) = x \cdot p(x)
$$

Doanh thu = sản lượng $x$ nhân giá $p(x)$. Nếu giá cố định $p$ thì $R(x) = p \cdot x$.

$$
C(x) = \text{chi phí cố định} + (\text{chi phí mỗi đơn vị}) \cdot x
$$

Dùng khi đề cho "chi phí cố định … và … mỗi đơn vị". Nếu đề cho sẵn công thức $C(x)$ thì dùng luôn.

$$
P(x) = R(x) - C(x)
$$

Lợi nhuận. Dùng khi đề hỏi "lợi nhuận", "lãi hay lỗ".

$$
AC(x) = \frac{C(x)}{x}, \qquad AR(x) = \frac{R(x)}{x}, \qquad AP(x) = \frac{P(x)}{x}
$$

Các hàm bình quân (chi phí, doanh thu, lợi nhuận trên mỗi đơn vị).
:::

::: nhan_dien
- **Từ khóa:** "đơn giá $p(x)$", "chi phí sản xuất $C(x)$", "chi phí cố định", "chi phí mỗi đơn vị", "lợi nhuận", "chi phí bình quân", "tổng chi phí để sản xuất … đơn vị".
- **Đề yêu cầu:** một công thức ($R(x)$, $P(x)$), một con số ($C(10)$, $P(10)$, $AC(4)$), hoặc khoảng $x$ có lợi nhuận.
- **Phương pháp:** ba công thức $R = x \cdot p$, $P = R - C$, $AC = \dfrac{C}{x}$.
- **Các bước:**
  1. Đổi sản lượng về đúng đơn vị của $x$ (nghìn hay đơn vị).
  2. Viết $R(x)$ và $C(x)$.
  3. Lấy $P(x) = R(x) - C(x)$, trừ cả ngoặc, gom số hạng.
  4. Thay số nếu đề hỏi giá trị cụ thể. Nếu hỏi khoảng có lợi nhuận: giải $P(x) = 0$, lấy khoảng giữa hai nghiệm.
  5. Ghi đơn vị kết quả.
:::

::: vi_du
**Ví dụ 1 (cực dễ).** Một quán bán cốc nước giá 2 đô la, chi phí mỗi cốc 0.5 đô la, chi phí cố định mỗi ngày 30 đô la. Viết $R(x)$, $C(x)$, $P(x)$; bán 50 cốc lãi bao nhiêu?

- $R(x) = 2x$; $C(x) = 30 + 0.5x$.
- $P(x) = 2x - (30 + 0.5x) = 2x - 30 - 0.5x = 1.5x - 30$.
- $P(50) = 1.5 \cdot 50 - 30 = 75 - 30 = 45$ đô la.

**Ví dụ 2.** Cho $p(x) = 20 - x$ và $C(x) = x^2 + 4x + 6$. Tìm $P(x)$ và $AC(2)$.

- $R(x) = x(20 - x) = 20x - x^2$.
- $P(x) = (20x - x^2) - (x^2 + 4x + 6) = 20x - x^2 - x^2 - 4x - 6 = -2x^2 + 16x - 6$.
- $C(2) = 4 + 8 + 6 = 18$, nên $AC(2) = \dfrac{18}{2} = 9$.
:::

![Doanh thu, chi phí, lợi nhuận của máy pha cà phê](../hinh/b01-may-pha-ca-phe.png)

*Nhìn vào đâu: đường xanh lá $P(x)$ là khoảng cách giữa đường doanh thu (xanh dương) và đường chi phí (đỏ). $P(x)$ nằm trên trục hoành (vùng tô) khi $2 < x < 17$: đó là khoảng có lợi nhuận, cũng là khoảng doanh thu cao hơn chi phí. Điểm $P(10) = 140$ là đáp án câu 121.*

### Giải toàn bộ câu ngân hàng thuộc dạng 1.2.a (5 câu)

:::: cau Câu 3 · Ví dụ 3, Bài 1 · 📖 Ví dụ bài giảng
Nghiên cứu cho thấy người tiêu dùng sẽ mua $x$ nghìn đơn vị một loại máy pha cà phê khi đơn giá là: $p(x) = -0.27x + 51$ (đô la). Chi phí sản xuất $x$ nghìn đơn vị đó là: $C(x) = 2.23x^2 + 3.5x + 85$ (nghìn đô la).

- a) Chi phí bình quân để sản xuất 4,000 máy pha cà phê ($x = 4$) là bao nhiêu?
- b) Tìm doanh thu và lợi nhuận từ việc bán $x$ nghìn đơn vị máy pha cà phê.
- c) Tìm $x$ để việc sản xuất máy pha cà phê là có lợi nhuận?

::: giai
**Kết quả:** a) $AC(4) = 33.67$ đô la mỗi máy; b) $R(x) = -0.27x^2 + 51x$, $P(x) = -2.5x^2 + 47.5x - 85$; c) $2 < x < 17$.

**Cách giải từng bước:**

**a)** 4,000 máy ứng với $x = 4$ (vì $x$ tính bằng nghìn).

1. Tính $C(4)$, lũy thừa trước: $4^2 = 16$.

$$
C(4) = 2.23 \cdot 16 + 3.5 \cdot 4 + 85 = 35.68 + 14 + 85 = 134.68 \ (\text{nghìn đô la})
$$

2. Chia cho $x = 4$:

$$
AC(4) = \frac{C(4)}{4} = \frac{134.68}{4} = 33.67
$$

3. Đơn vị: nghìn đô la chia nghìn máy = **đô la mỗi máy**.

**b)** Doanh thu và lợi nhuận.

1. $R(x) = x \cdot p(x) = x(-0.27x + 51) = -0.27x^2 + 51x$.
2. Trừ chi phí, đổi dấu cả ba số hạng của $C(x)$:

$$
\begin{aligned}
P(x) &= (-0.27x^2 + 51x) - (2.23x^2 + 3.5x + 85) \\
&= -0.27x^2 + 51x - 2.23x^2 - 3.5x - 85 \\
&= (-0.27 - 2.23)x^2 + (51 - 3.5)x - 85 \\
&= -2.5x^2 + 47.5x - 85
\end{aligned}
$$

**c)** Có lợi nhuận khi $P(x) > 0$.

1. Giải $P(x) = 0$: $-2.5x^2 + 47.5x - 85 = 0$. Chia cả hai vế cho $-2.5$ cho số gọn: $x^2 - 19x + 34 = 0$.
2. $\Delta = (-19)^2 - 4 \cdot 1 \cdot 34 = 361 - 136 = 225$, $\sqrt{225} = 15$.
3. Hai nghiệm: $x_1 = \dfrac{19 - 15}{2} = 2$ và $x_2 = \dfrac{19 + 15}{2} = 17$.
4. Hệ số của $x^2$ trong $P$ là $-2.5 < 0$ (parabol úp xuống) nên $P(x) > 0$ ở giữa hai nghiệm: $2 < x < 17$.
5. Kiểm tra một điểm ở giữa: $P(10) = -250 + 475 - 85 = 140 > 0$. Đúng.
6. Ý nghĩa: sản xuất có lợi nhuận khi bán trên 2,000 máy và dưới 17,000 máy.

**Lỗi dễ mắc:** lấy $x = 4{,}000$; chỉ tính $C(4)$ mà quên chia 4; ghi $AC$ là "nghìn đô la"; trừ $C(x)$ mà chỉ đổi dấu số hạng đầu; chia bất phương trình cho số âm mà không đổi chiều.
:::
::::

:::: cau Câu 118 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Giả sử tổng chi phí để sản xuất $q$ đơn vị một loại sản phẩm là $C(q)$ (nghìn đô-la), với $C(q) = 0.01q^2 + 0.9q + 5$. Tổng chi phí để sản xuất 10 đơn vị sản phẩm đó bằng bao nhiêu?

::: pa
- A. 15 (nghìn đô-la)
- B. 12 (nghìn đô-la)
- C. 20 (nghìn đô-la)
- D. 250 (nghìn đô-la)
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. "Tổng chi phí để sản xuất 10 đơn vị" là $C(10)$: thay $q = 10$ vào công thức.
2. Lũy thừa trước: $10^2 = 100$.

$$
C(10) = 0.01 \cdot 100 + 0.9 \cdot 10 + 5 = 1 + 9 + 5 = 15
$$

**Vì sao các phương án khác sai:**

- B. 12: số gây nhiễu, không ứng với phép tính đúng.
- C. 20: số gây nhiễu (ví dụ tính $0.01 \cdot 100$ thành $10$ thì ra $10 + 9 + 5 = 24$, cũng không phải 20; tính lại từng bước để chắc chắn).
- D. 250: số gây nhiễu, quá lớn so với các số hạng (mỗi số hạng chỉ vài đơn vị).

**Lỗi dễ mắc:** tính $0.01 \cdot 100 = 10$ (đúng là $1$); quên số hạng hằng số 5; nhầm "tổng chi phí" với "chi phí cận biên" (Bài 3).
:::
::::

:::: cau Câu 180 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Giả sử tổng chi phí để sản xuất $q$ đơn vị một loại sản phẩm là $C(q)$ (nghìn đô-la), với: $C(q) = 0.01q^2+0.9q+5$. Tổng chi phí để sản xuất 10 đơn vị sản phẩm đó bằng bao nhiêu?

::: pa
- A. 15 (nghìn đô-la)
- B. 12 (nghìn đô-la)
- C. 20 (nghìn đô-la)
- D. 250 (nghìn đô-la)
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:** câu này lặp nguyên văn câu 118 (đề hệ thống ra lại ở lượt tổng hợp).

$$
C(10) = 0.01 \cdot 10^2 + 0.9 \cdot 10 + 5 = 1 + 9 + 5 = 15 \ (\text{nghìn đô-la})
$$

**Vì sao các phương án khác sai:** B (12), C (20), D (250) đều là số gây nhiễu, không ứng với phép thay số đúng (xem câu 118).

**Lỗi dễ mắc:** như câu 118: tính $0.01 \cdot 100$ thành $10$, bỏ sót hằng số 5.
:::
::::

:::: cau Câu 119 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Một nhà sản xuất ước tính rằng chi phí để sản xuất mỗi đơn vị một loại hàng hóa là 14 đô la và hàng hóa đó được bán với giá 23 đô la mỗi đơn vị. Chi phí cố định để sản xuất loại hàng hóa đó là 1,200 đô la. Hàm số biểu diễn sự phụ thuộc của lợi nhuận $P$ vào số đơn vị hàng hóa bán được $x$ là hàm nào sau đây?

::: pa
- A. $P(x) = 9x - 1{,}200$
- B. $P(x) = 9x + 1{,}200$
- C. $P(x) = 23x - 1{,}200$
- D. $P(x) = 14x - 1{,}200$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Doanh thu: mỗi đơn vị bán giá 23, bán $x$ đơn vị: $R(x) = 23x$.
2. Chi phí: cố định 1,200 cộng 14 cho mỗi đơn vị: $C(x) = 1{,}200 + 14x$.
3. Lợi nhuận, trừ cả ngoặc:

$$
P(x) = 23x - (1{,}200 + 14x) = 23x - 1{,}200 - 14x = 9x - 1{,}200
$$

4. Kiểm tra ý nghĩa: mỗi đơn vị lãi $23 - 14 = 9$, phải bán đủ để bù 1,200 tiền cố định. Hợp lý.

**Vì sao các phương án khác sai:**

- B. $9x + 1{,}200$: quên đổi dấu chi phí cố định khi trừ ngoặc. Chi phí cố định làm giảm lợi nhuận nên phải là $-1{,}200$.
- C. $23x - 1{,}200$: quên trừ chi phí biến đổi $14x$ (chỉ lấy doanh thu trừ chi phí cố định).
- D. $14x - 1{,}200$: lấy nhầm chi phí mỗi đơn vị làm giá bán.

**Lỗi dễ mắc:** cộng thay vì trừ chi phí cố định; quên một trong hai loại chi phí.
:::
::::

:::: cau Câu 121 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Một nghiên cứu thị trường chỉ ra rằng người tiêu dùng sẽ mua $x$ nghìn đơn vị một loại máy pha cà phê khi đơn giá là $p(x) = -0.27x + 51$ (đô-la). Chi phí để sản xuất $x$ nghìn đơn vị đó là $C(x) = 2.23x^2 + 3.5x + 85$ (nghìn đô-la). Lợi nhuận thu được từ việc bán 10 nghìn đơn vị máy pha cà phê là giá trị nào trong các giá trị sau đây?

::: pa
- A. 30 (nghìn đô-la)
- B. 140 (nghìn đô-la)
- C. 40 (nghìn đô-la)
- D. 50 (nghìn đô-la)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. 10 nghìn đơn vị ứng với $x = 10$.
2. Doanh thu: $R(x) = x \cdot p(x) = -0.27x^2 + 51x$, nên

$$
R(10) = -0.27 \cdot 100 + 51 \cdot 10 = -27 + 510 = 483 \ (\text{nghìn đô-la})
$$

3. Chi phí:

$$
C(10) = 2.23 \cdot 100 + 3.5 \cdot 10 + 85 = 223 + 35 + 85 = 343 \ (\text{nghìn đô-la})
$$

4. Lợi nhuận: $P(10) = R(10) - C(10) = 483 - 343 = 140$ (nghìn đô-la).
5. Cách khác: dùng $P(x) = -2.5x^2 + 47.5x - 85$ của câu 3: $P(10) = -250 + 475 - 85 = 140$.

**Vì sao các phương án khác sai:**

- A. 30, C. 40, D. 50: đều là số gây nhiễu, không ứng với phép tính đúng. Nếu ra một trong các số này, kiểm tra lại: có quên bình phương $x$ ở $R$ hoặc $C$ không, có quên nhân $x$ vào $p(x)$ để ra doanh thu không.

**Lỗi dễ mắc:** lấy doanh thu bằng $p(10) = 48.3$ (quên nhân $x$); thay $x = 10{,}000$; quên chi phí cố định 85.
:::
::::

### Lỗi hay gặp

- Doanh thu là $R(x) = x \cdot p(x)$ (số lượng nhân giá), không phải $p(x)$.
- $P = R - C$: dấu trừ áp cho **cả** ngoặc $C(x)$, mọi số hạng của $C$ đều đổi dấu.
- Quên chi phí cố định (số hạng không có $x$) khi tính $C$ tại một mức sản lượng.
- Chi phí bình quân $AC(x) = \dfrac{C(x)}{x}$: chia cả chi phí cố định cho $x$. Đọc kỹ đơn vị (nghìn đơn vị, nghìn đô la).

::: luyen Luyện thêm dạng 1.2.a (bài biên soạn)
**Câu L-1.2.a.1.** Tổng chi phí sản xuất $q$ đơn vị hàng hóa là $C(q) = 0{,}02q^2 + 1{,}5q + 40$ (nghìn đô la). Tổng chi phí sản xuất 20 đơn vị là:

- A. $70{,}4$ nghìn đô la
- B. $78$ nghìn đô la
- C. $38$ nghìn đô la
- D. $48$ nghìn đô la

**Đáp án:** B.

1. Thay $q = 20$: $C(20) = 0{,}02 \cdot 20^2 + 1{,}5 \cdot 20 + 40$.
2. $20^2 = 400$, nên $0{,}02 \cdot 400 = 8$; $1{,}5 \cdot 20 = 30$.
3. $C(20) = 8 + 30 + 40 = 78$ nghìn đô la.

Nhiễu: A là quên bình phương ($0{,}02 \cdot 20 = 0{,}4$); C là quên chi phí cố định $40$; D là quên số hạng $1{,}5q$.

**Câu L-1.2.a.2.** Bán $x$ nghìn sản phẩm với giá $p(x) = -0{,}5x + 40$ (đô la mỗi sản phẩm). Chi phí sản xuất $x$ nghìn sản phẩm là $C(x) = x^2 + 4x + 60$ (nghìn đô la). Lợi nhuận khi bán 6 nghìn sản phẩm là:

- A. $222$ nghìn đô la
- B. $342$ nghìn đô la
- C. $120$ nghìn đô la
- D. $102$ nghìn đô la

**Đáp án:** D.

1. Giá tại $x = 6$: $p(6) = -0{,}5 \cdot 6 + 40 = -3 + 40 = 37$. Doanh thu $R(6) = 6 \cdot 37 = 222$.
2. Chi phí: $C(6) = 36 + 24 + 60 = 120$.
3. Lợi nhuận: $P(6) = R(6) - C(6) = 222 - 120 = 102$ nghìn đô la.

Nhiễu: A là doanh thu (quên trừ chi phí); B là $R + C$ (cộng nhầm); C là chi phí.
:::

## Dạng 1.2.b. Lập mô hình lợi nhuận theo giá bán

*(thuộc chủ đề 1.2)*

::: kien_thuc
**Lập mô hình toán học** là chuyển một bài toán thực tế thành công thức, giải công thức đó, rồi diễn giải kết quả về thực tế. Bài giảng tóm tắt quy trình: bài toán thực tế → (hình thành mô hình) → mô hình toán học → (phân tích) → diễn giải → (dự đoán) → kiểm nghiệm → (điều chỉnh) → quay lại bài toán thực tế.

**Bài toán điển hình:** đang bán với giá cũ, bán được một lượng; cứ tăng giá thêm 1 đô la thì bán ít đi một lượng cố định. Hỏi giá bao nhiêu để lợi nhuận lớn nhất?

- Gọi giá mới là $x$. Số lần tăng giá 1 đô la là $x - \text{giá cũ}$.
- Lượng bán = lượng cũ − (mức giảm mỗi lần) · (số lần tăng).
- Lãi mỗi đơn vị = $x - \text{chi phí mỗi đơn vị}$.
- Lợi nhuận = lượng bán · lãi mỗi đơn vị. Khai triển ra dạng $ax^2 + bx + c$ với $a < 0$.

**Đỉnh parabol.** Hàm $y = ax^2 + bx + c$ với $a < 0$ có đồ thị úp xuống như cái mũ; điểm cao nhất (đỉnh) nằm tại $x = -\dfrac{b}{2a}$. Ví dụ $y = -x^2 + 6x$: $a = -1$, $b = 6$, đỉnh tại $x = -\dfrac{6}{2 \cdot (-1)} = -\dfrac{6}{-2} = 3$, giá trị lớn nhất $y(3) = -9 + 18 = 9$. (Từ Bài 4–5 sẽ tìm đỉnh bằng đạo hàm, cùng kết quả.)
:::

::: cong_thuc
$$
P(x) = \left[\text{lượng cũ} - k\,(x - \text{giá cũ})\right] \cdot (x - \text{chi phí mỗi đơn vị})
$$

$k$ là lượng bán giảm đi khi giá tăng 1 đô la.

$$
P(x) = ax^2 + bx + c \ (a < 0) \ \text{ lớn nhất tại } \ x = -\frac{b}{2a}
$$

Lợi nhuận lớn nhất là $P\left(-\dfrac{b}{2a}\right)$: phải thay $x$ vào $P$, không trả lời bằng $x$.
:::

::: nhan_dien
- **Từ khóa:** "mỗi lần tăng giá thêm 1 đô la thì số bán giảm …", "xác định giá bán để lợi nhuận tối đa", "lợi nhuận tối đa bằng bao nhiêu".
- **Đề yêu cầu:** hai con số: giá tối ưu và lợi nhuận lớn nhất.
- **Phương pháp:** lập $P(x)$ dạng tích, khai triển, lấy đỉnh parabol.
- **Các bước:**
  1. Đặt ẩn $x$ = giá bán.
  2. Viết số lần tăng giá: $x - \text{giá cũ}$.
  3. Viết lượng bán theo $x$.
  4. Viết lãi mỗi đơn vị: $x - \text{chi phí}$.
  5. $P(x)$ = tích hai biểu thức, khai triển.
  6. Đỉnh $x = -\dfrac{b}{2a}$, rồi tính $P$ tại đỉnh.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Một cửa hàng mua bánh giá 1 đô la, bán giá 3 đô la thì bán được 100 cái mỗi ngày; cứ tăng giá 1 đô la thì bán ít đi 20 cái. Tìm giá có lợi nhuận lớn nhất.

1. Giá $x$; số lần tăng $x - 3$; lượng bán $100 - 20(x - 3) = 100 - 20x + 60 = 160 - 20x$.
2. Lãi mỗi cái $x - 1$.
3. $P(x) = (160 - 20x)(x - 1) = 160x - 160 - 20x^2 + 20x = -20x^2 + 180x - 160$.
4. Đỉnh: $x = -\dfrac{180}{2 \cdot (-20)} = -\dfrac{180}{-40} = 4.5$.
5. $P(4.5) = (160 - 90)(4.5 - 1) = 70 \cdot 3.5 = 245$ đô la.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 1.2.b (1 câu)

:::: cau Câu 5 · Ví dụ 5, Bài 1 · 📖 Ví dụ bài giảng
Một nhà máy có thể sản xuất giấy in với chi phí 2 đô la mỗi ream giấy. Giá bán hiện tại là 5 đô la mỗi ream giấy, và với mức giá đó thì người tiêu dùng mua 4,000 reams giấy mỗi tháng. Nhà sản xuất dự định nâng mức giá bán lên và ước tính rằng với mỗi lần tăng giá thêm 1 đô la thì số giấy bán được mỗi tháng sẽ giảm đi 400 reams. Xác định giá bán để nhà máy thu lợi nhuận tối đa. Lợi nhuận tối đa bằng bao nhiêu?

::: giai
**Kết quả:** giá bán 8.5 đô la mỗi ream; lợi nhuận tối đa 16,900 đô la mỗi tháng.

**Cách giải từng bước:**

1. Gọi $x$ là giá bán mỗi ream (đô la).
2. Số lần tăng giá thêm 1 đô la: $x - 5$.
3. Số ream bán được: $4{,}000 - 400(x - 5) = 4{,}000 - 400x + 2{,}000 = 6{,}000 - 400x$.
4. Lãi mỗi ream: $x - 2$.
5. Lợi nhuận mỗi tháng, nhân từng số hạng:

$$
\begin{aligned}
P(x) &= (6{,}000 - 400x)(x - 2) \\
&= 6{,}000x - 12{,}000 - 400x^2 + 800x \\
&= -400x^2 + 6{,}800x - 12{,}000
\end{aligned}
$$

6. $a = -400 < 0$ nên parabol úp xuống, lớn nhất tại đỉnh:

$$
x = -\frac{b}{2a} = -\frac{6{,}800}{2 \cdot (-400)} = -\frac{6{,}800}{-800} = 8.5
$$

7. Lợi nhuận lớn nhất:

$$
P(8.5) = (6{,}000 - 400 \cdot 8.5)(8.5 - 2) = (6{,}000 - 3{,}400) \cdot 6.5 = 2{,}600 \cdot 6.5 = 16{,}900
$$

![Lợi nhuận theo giá bán giấy in, đỉnh tại x = 8.5](../hinh/b01-giay-in-dinh-parabol.png)

*Nhìn vào đâu: đường lợi nhuận là parabol úp xuống, cắt trục hoành tại $x = 2$ (giá bằng chi phí, không lãi) và $x = 15$ (giá quá cao, không ai mua). Đỉnh nằm chính giữa hai điểm đó: $x = \dfrac{2 + 15}{2} = 8.5$, cao 16,900. Ở giá cũ $x = 5$ lợi nhuận chỉ là 12,000.*

::: chu_y
Slide bài giảng ghi $x = \dfrac{6{,}800}{2(-400)}$, thiếu dấu trừ ở phía trước (nếu tính đúng như chữ viết sẽ ra $-8.5$). Công thức đúng là $x = -\dfrac{b}{2a}$, kết luận $x = 8.5$ không đổi.
:::

**Lỗi dễ mắc:** viết lượng bán là $4{,}000 - 400x$ (quên "$x - 5$"); lấy lãi mỗi ream là $x$ (quên trừ chi phí 2); trả lời "lợi nhuận tối đa là 8.5" (đó là giá, chưa thay vào $P$).
:::
::::

### Lỗi hay gặp

- Lập sai lượng bán: lượng $=$ lượng hiện tại $-$ (mức giảm mỗi lần tăng 1 đô la) $\times$ (giá mới $-$ giá hiện tại). Quên trừ giá hiện tại là sai.
- Lãi mỗi sản phẩm là (giá $-$ chi phí mỗi sản phẩm), không phải giá.
- Đỉnh parabol $x = -\dfrac{b}{2a}$: quên dấu trừ hoặc quên nhân 2 ở mẫu.
- Đề hỏi lợi nhuận tối đa mà chỉ trả lời giá tối ưu: phải thay giá đó lại vào $P(x)$.

::: luyen Luyện thêm dạng 1.2.b (bài biên soạn)
**Câu L-1.2.b.1.** Một sản phẩm có chi phí 3 đô la mỗi chiếc, đang bán giá 8 đô la và bán được 1000 chiếc mỗi tháng. Cứ tăng giá thêm 1 đô la thì bán ít đi 50 chiếc. Giá bán để lợi nhuận lớn nhất là:

- A. $14$ đô la
- B. $28$ đô la
- C. $15{,}5$ đô la
- D. $12{,}5$ đô la

**Đáp án:** C.

1. Gọi giá là $x$. Lượng bán: $1000 - 50(x - 8) = 1000 - 50x + 400 = 1400 - 50x$.
2. Lợi nhuận: $P(x) = (x - 3)(1400 - 50x) = 1400x - 50x^2 - 4200 + 150x = -50x^2 + 1550x - 4200$.
3. Đỉnh: $x = -\dfrac{1550}{2 \cdot (-50)} = \dfrac{1550}{100} = 15{,}5$ đô la (lợi nhuận khi đó $12{,}5 \cdot 625 = 7812{,}5$ đô la).

Nhiễu: A là đỉnh của doanh thu $x(1400 - 50x)$ (quên chi phí 3 đô la); B là giá làm lượng bán bằng 0; D là lãi mỗi chiếc $15{,}5 - 3$, không phải giá.
:::

## Dạng 1.3.a. Cân bằng thị trường

*(thuộc chủ đề 1.3)*

::: kien_thuc
- **Hàm cung** $p = S(x)$: giá mà nhà sản xuất cần để sẵn sàng bán $x$ đơn vị. Giá càng cao, họ càng muốn bán nhiều, nên đường cung **đi lên**.
- **Hàm cầu** $p = D(x)$: giá mà người mua chấp nhận trả khi mua $x$ đơn vị. Muốn bán nhiều thì phải rẻ, nên đường cầu **đi xuống**.
- **Cân bằng thị trường:** tại sản lượng $x_e$ mà giá người bán cần bằng giá người mua chịu trả: $S(x_e) = D(x_e)$. Giá chung đó là **giá cân bằng** $p_e$.
- Trên đồ thị: điểm cân bằng là **giao điểm** của hai đường.
- Phía trên điểm cân bằng, $S(x) > D(x)$: hàng làm ra nhiều hơn người mua cần, thị trường **dư thừa**. Phía dưới, $S(x) < D(x)$: **thiếu hụt**.
- Sản lượng không thể âm: khi giải phương trình bậc hai ra một nghiệm âm thì **loại**.

**Phương trình bậc hai** (xem Bài 0): đưa về $ax^2 + bx + c = 0$, tính $\Delta = b^2 - 4ac$, nghiệm $x = \dfrac{-b \pm \sqrt{\Delta}}{2a}$. Hoặc phân tích thành tích: $x^2 + 5x - 14 = (x + 7)(x - 2)$ (tìm hai số có tích $-14$, tổng $5$: đó là $7$ và $-2$).
:::

::: cong_thuc
$$
S(x_e) = D(x_e), \qquad p_e = S(x_e) = D(x_e)
$$

$x_e$: sản lượng cân bằng (chỉ lấy nghiệm $x_e \ge 0$); $p_e$: giá cân bằng. Thay $x_e$ vào cả hai hàm để kiểm tra.

$$
S(x) > D(x) \ \Rightarrow \ \text{dư thừa}, \qquad S(x) < D(x) \ \Rightarrow \ \text{thiếu hụt}
$$
:::

::: nhan_dien
- **Từ khóa:** "hàm cung", "hàm cầu", "nhà sản xuất sẽ cung cấp … khi giá …", "người tiêu dùng sẽ mua … khi giá …", "trạng thái cân bằng", "mức sản xuất cân bằng", "giá cân bằng".
- **Đề yêu cầu:** $x_e$, thường kèm $p_e$; có thể yêu cầu vẽ phác hai đường.
- **Phương pháp:** cho hai biểu thức giá bằng nhau.
- **Các bước:**
  1. Viết $S(x) = D(x)$.
  2. Chuyển hết sang một vế, đưa về $ax^2 + bx + c = 0$.
  3. Giải, loại nghiệm âm.
  4. Thay $x_e$ vào $S$ (hoặc $D$) để có $p_e$. Đề hỏi "mức giá" thì bắt buộc tính bước này.
:::

::: vi_du
**Ví dụ (cực dễ).** Cung $p = 2x + 1$, cầu $p = 13 - x$. Tìm điểm cân bằng.

$2x + 1 = 13 - x \Rightarrow 2x + x = 13 - 1 \Rightarrow 3x = 12 \Rightarrow x = 4$. Giá: $p = 2 \cdot 4 + 1 = 9$ (kiểm tra: $13 - 4 = 9$). Cân bằng tại $(4;\, 9)$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 1.3.a (2 câu)

:::: cau Câu 6 · Ví dụ 6, Bài 1 · 📖 Ví dụ bài giảng
Cho hàm cung và hàm cầu đối với một loại hàng hóa lần lượt là: $p = S(x) = x^2 + 14$; $p = D(x) = 174 - 6x$.

- a) Xác định mức sản xuất $x$ và mức giá $p$ khi thị trường ở trạng thái cân bằng.
- b) Phác họa đường cung $p = S(x)$ và đường cầu $p = D(x)$ trên cùng một hệ trục tọa độ và giải thích.

::: giai
**Kết quả:** a) $x_e = 10$ đơn vị, $p_e = 114$ đô la. b) Xem hình.

**Cách giải từng bước:**

**a)**

1. Cân bằng: $S(x) = D(x)$, tức $x^2 + 14 = 174 - 6x$.
2. Chuyển hết sang vế trái: $x^2 + 6x + 14 - 174 = 0 \Rightarrow x^2 + 6x - 160 = 0$.
3. $\Delta = 6^2 - 4 \cdot 1 \cdot (-160) = 36 + 640 = 676$, $\sqrt{676} = 26$.
4. Nghiệm: $x = \dfrac{-6 + 26}{2} = 10$ hoặc $x = \dfrac{-6 - 26}{2} = -16$.
5. Loại $x = -16$ vì sản lượng không âm. Vậy $x_e = 10$.
6. Giá: $p_e = S(10) = 10^2 + 14 = 114$. Kiểm tra $D(10) = 174 - 60 = 114$. Khớp.

**b)** Phác họa.

- Trục hoành $x$ (đơn vị hàng), trục tung $p$ (đô la).
- Đường cung $p = x^2 + 14$: nửa parabol đi lên, xuất phát từ $p = 14$ trên trục tung.
- Đường cầu $p = 174 - 6x$: đường thẳng đi xuống, xuất phát từ $p = 174$, cắt trục hoành khi $174 - 6x = 0$, tức $x = 29$.
- Hai đường cắt nhau tại điểm cân bằng $(10;\, 114)$.

![Cung cầu cắt nhau tại (10; 114), vùng dư thừa và thiếu hụt](../hinh/b01-can-bang-vd6.png)

*Nhìn vào đâu: điểm đen là điểm cân bằng $(10;\, 114)$. Vùng cam phía trên (giá cao hơn 114): ở mỗi mức giá, lượng nhà sản xuất muốn bán (đường đỏ) lớn hơn lượng người mua muốn mua (đường xanh), nên dư thừa. Vùng xanh phía dưới (giá thấp hơn 114): ngược lại, thiếu hụt.*

**Giải thích:** phía trên điểm cân bằng $S(x) > D(x)$, thị trường dư thừa; phía dưới $S(x) < D(x)$, thị trường thiếu hụt.

::: chu_y
Lời giải phần a) trên slide chỉ ghi $x = 10$, giá $p_e = 114$ chỉ có trên hình. Đề hỏi cả "mức giá" nên đi thi phải ghi rõ $p_e = 114$, và ghi bước loại nghiệm $x = -16$.
:::

**Lỗi dễ mắc:** chỉ tìm $x$ mà quên $p$; không loại nghiệm âm; đảo "dư thừa" và "thiếu hụt".
:::
::::

:::: cau Câu 120 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Nghiên cứu thị trường chỉ ra rằng các nhà sản xuất sẽ cung cấp $x$ (nghìn) đơn vị một loại hàng hóa ra thị trường khi giá của loại hàng hóa đó là $p = x^2 + 10x + 3$ đô-la mỗi đơn vị và người tiêu dùng sẽ mua $x$ đơn vị hàng hoá đó khi giá là $p = 31 - x^2$ đô-la mỗi đơn vị. Mức sản xuất để thị trường đạt được trạng thái cân bằng là mức nào sau đây?

::: pa
- A. $x = 4$ (nghìn đơn vị)
- B. $x = 3$ (nghìn đơn vị)
- C. $x = 7$ (nghìn đơn vị)
- D. $x = 2$ (nghìn đơn vị)
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Giá cung = giá cầu: $x^2 + 10x + 3 = 31 - x^2$.
2. Chuyển hết sang trái: $x^2 + x^2 + 10x + 3 - 31 = 0 \Rightarrow 2x^2 + 10x - 28 = 0$.
3. Chia hai vế cho 2: $x^2 + 5x - 14 = 0$.
4. Phân tích: tìm hai số có tích $-14$ và tổng $5$: đó là $7$ và $-2$. Nên $(x + 7)(x - 2) = 0$.
5. $x = -7$ (loại, âm) hoặc $x = 2$.
6. Kiểm tra: cung $4 + 20 + 3 = 27$; cầu $31 - 4 = 27$. Bằng nhau, giá cân bằng 27 đô-la.

![Cân bằng câu 120 tại (2; 27)](../hinh/b01-can-bang-cau120.png)

*Nhìn vào đâu: chỉ có một giao điểm với $x \ge 0$, tại $(2;\, 27)$. Nghiệm $x = -7$ nằm ngoài vùng có nghĩa kinh tế nên không vẽ.*

**Vì sao các phương án khác sai:**

- A. $x = 4$: cung $16 + 40 + 3 = 59$, cầu $31 - 16 = 15$, không bằng nhau.
- B. $x = 3$: cung $9 + 30 + 3 = 42$, cầu $31 - 9 = 22$, không bằng nhau.
- C. $x = 7$: lấy nghiệm $-7$ rồi bỏ dấu trừ. Thử lại: cung $49 + 70 + 3 = 122$, cầu $31 - 49 = -18$, vô lý.

**Lỗi dễ mắc:** chuyển vế $-x^2$ sang trái mà không đổi dấu (ra $10x + 3 = 31$); bỏ dấu trừ của nghiệm âm.
:::
::::

### Lỗi hay gặp

- Cân bằng là **giá cung bằng giá cầu**: $S(x) = D(x)$. Chuyển hết về một vế rồi mới giải.
- Phương trình bậc hai có hai nghiệm: loại nghiệm âm (sản lượng không âm), không bỏ dấu trừ để "biến" nghiệm âm thành dương.
- Đề hỏi cả giá mà quên thay $x$ vào $S$ hoặc $D$ để ra $p$. Thay vào cả hai để kiểm tra.

::: luyen Luyện thêm dạng 1.3.a (bài biên soạn)
**Câu L-1.3.a.1.** Hàm cung $p = x^2 + 4x + 2$, hàm cầu $p = 50 - x^2$ ($x$ nghìn đơn vị, $p$ đô la). Trạng thái cân bằng thị trường là:

- A. $x = 4$, $p = 34$
- B. $x = 6$, $p = 14$
- C. $x = 4$, $p = 16$
- D. $x = -6$, $p = 14$

**Đáp án:** A.

1. Cho cung bằng cầu: $x^2 + 4x + 2 = 50 - x^2 \Rightarrow 2x^2 + 4x - 48 = 0 \Rightarrow x^2 + 2x - 24 = 0$.
2. Phân tích: $(x + 6)(x - 4) = 0 \Rightarrow x = -6$ (loại vì âm) hoặc $x = 4$.
3. Giá: $p = 50 - 4^2 = 34$; kiểm tra bằng hàm cung: $16 + 16 + 2 = 34$. Khớp.

Nhiễu: D giữ nghiệm âm; B bỏ dấu của nghiệm $-6$ rồi tính $50 - 36 = 14$; C chỉ tính $x^2 = 16$ làm giá.
:::

## Dạng 1.3.b. Phân tích hòa vốn

*(thuộc chủ đề 1.3)*

::: kien_thuc
**Hòa vốn** là khi doanh thu vừa đủ bù chi phí: không lãi, không lỗ, $P(x) = 0$, tức $R(x) = C(x)$.

- Đường doanh thu bắt đầu từ $0$ (không bán thì không thu); đường chi phí bắt đầu từ **chi phí cố định** (lớn hơn 0).
- Điểm hòa vốn là **giao điểm** của hai đường. Bên trái điểm hòa vốn: chi phí lớn hơn doanh thu, **thua lỗ**. Bên phải: doanh thu lớn hơn chi phí, **có lãi**.
- **Giá cố định** $p$: $R(x) = px$, $C(x) = F + vx$ ($F$ cố định, $v$ mỗi đơn vị). Phương trình $px = F + vx$ là bậc nhất: $x = \dfrac{F}{p - v}$. Phần $p - v$ là tiền lãi của mỗi đơn vị dùng để "trả dần" chi phí cố định.
- **Giá thay đổi** $p = p(x)$: $R(x) = x \cdot p(x)$ là bậc hai, phương trình hòa vốn có thể có hai nghiệm; loại nghiệm âm hoặc vượt **công suất tối đa**.
- **Lãi hay lỗ tại một mức** $x_0$: tính $P(x_0) = R(x_0) - C(x_0)$. Dương là lãi, âm là lỗ.
:::

::: cong_thuc
$$
R(x) = C(x) \iff P(x) = 0
$$

Điều kiện hòa vốn.

$$
\text{Giá cố định: } \ px = F + vx \ \Rightarrow \ x = \frac{F}{p - v}
$$

$p$: giá bán, $F$: chi phí cố định, $v$: chi phí mỗi đơn vị.

$$
P(x_0) = R(x_0) - C(x_0)
$$

Âm là lỗ, dương là lãi.
:::

::: nhan_dien
- **Từ khóa:** "hòa vốn", "bán bao nhiêu để không lỗ", "chi phí cố định", "công suất tối đa", "lãi hay thua lỗ".
- **Đề yêu cầu:** số đơn vị hòa vốn (có thể kèm giá), hoặc mức lãi/lỗ.
- **Phương pháp:** giải $R(x) = C(x)$.
- **Các bước:**
  1. Viết $R(x)$ (giá nhân số lượng) và $C(x)$ (cố định + mỗi đơn vị nhân số lượng).
  2. Cho $R(x) = C(x)$, chuyển vế, giải.
  3. Loại nghiệm âm, nghiệm vượt công suất.
  4. Nếu hỏi giá: thay vào $p(x)$. Nếu hỏi lãi/lỗ: tính $P(x_0)$.
  5. Thử lại: $R$ và $C$ tại nghiệm phải bằng nhau.
:::

::: vi_du
**Ví dụ (cực dễ).** Bán vé giá 8 đô la, chi phí cố định 600 đô la, mỗi vé tốn 2 đô la. Hòa vốn khi bán bao nhiêu vé?

$8x = 600 + 2x \Rightarrow 8x - 2x = 600 \Rightarrow 6x = 600 \Rightarrow x = 100$ vé. Thử lại: $R = 800$, $C = 600 + 200 = 800$.
:::

![Hòa vốn tuyến tính của câu 117 và câu 237](../hinh/b01-hoa-von-tuyen-tinh.png)

*Nhìn vào đâu: đường chi phí (đỏ) bắt đầu từ chi phí cố định (đường chấm), đường doanh thu (xanh) bắt đầu từ 0 và dốc hơn. Giao điểm là điểm hòa vốn: $x = 150$ (câu 117) và $x = 200$ (câu 237). Bên trái giao điểm đường đỏ cao hơn: lỗ.*

### Giải toàn bộ câu ngân hàng thuộc dạng 1.3.b (3 câu)

:::: cau Câu 7 · Ví dụ 7, Bài 1 · 📖 Ví dụ bài giảng
Công ty nội thất của Emory bán một loại ghế tựa với giá $p = 1{,}500 - 3x$ đô la mỗi chiếc khi sản xuất và bán được $x$ chiếc. Tổng chi phí sản xuất bao gồm chi phí cố định 66,500 đô la và 20 đô la cho mỗi chiếc ghế được sản xuất. Công suất tối đa của công ty là 300 chiếc ghế.

- a) Emory phải sản xuất và bán được bao nhiêu chiếc ghế để hòa vốn? Khi đó, giá mỗi chiếc ghế là bao nhiêu?
- b) Nếu Emory sản xuất và bán được 35 chiếc ghế thì Emory có lãi hay thua lỗ? Mức lỗ/lãi cụ thể là bao nhiêu?

::: giai
**Kết quả:** a) hòa vốn tại $x = 50$ chiếc, giá 1,350 đô la mỗi chiếc; b) lỗ 18,375 đô la.

**Cách giải từng bước:**

**a)**

1. Doanh thu: $R(x) = x \cdot p = x(1{,}500 - 3x) = 1{,}500x - 3x^2$.
2. Chi phí: $C(x) = 66{,}500 + 20x$.
3. Hòa vốn: $1{,}500x - 3x^2 = 66{,}500 + 20x$. Chuyển hết sang phải (để hệ số $x^2$ dương):

$$
0 = 3x^2 + 20x - 1{,}500x + 66{,}500 \ \Rightarrow \ 3x^2 - 1{,}480x + 66{,}500 = 0
$$

4. $\Delta = 1{,}480^2 - 4 \cdot 3 \cdot 66{,}500 = 2{,}190{,}400 - 798{,}000 = 1{,}392{,}400$, $\sqrt{\Delta} = 1{,}180$.
5. Nghiệm:

$$
x_1 = \frac{1{,}480 - 1{,}180}{2 \cdot 3} = \frac{300}{6} = 50, \qquad x_2 = \frac{1{,}480 + 1{,}180}{6} = \frac{2{,}660}{6} \approx 443.33
$$

6. Loại $x_2 \approx 443.33$ vì vượt công suất tối đa 300 chiếc. Vậy hòa vốn tại $x = 50$.
7. Giá: $p(50) = 1{,}500 - 3 \cdot 50 = 1{,}500 - 150 = 1{,}350$ đô la.

**b)** Tính $P(35) = R(35) - C(35)$.

1. $35^2 = 1{,}225$, nên $R(35) = 1{,}500 \cdot 35 - 3 \cdot 1{,}225 = 52{,}500 - 3{,}675 = 48{,}825$.
2. $C(35) = 66{,}500 + 20 \cdot 35 = 66{,}500 + 700 = 67{,}200$.
3. $P(35) = 48{,}825 - 67{,}200 = -18{,}375$. Âm nên **lỗ** 18,375 đô la. Hợp lý vì 35 nhỏ hơn mức hòa vốn 50.

![Doanh thu và chi phí của Emory, hòa vốn tại x = 50](../hinh/b01-hoa-von-emory.png)

*Nhìn vào đâu: trước $x = 50$ đường chi phí (đỏ) nằm trên đường doanh thu (xanh): vùng đỏ là lỗ; đoạn thẳng đen tại $x = 35$ dài đúng 18,375 đô la. Sau $x = 50$ doanh thu vượt chi phí: vùng có lãi. Giao điểm thứ hai (khoảng 443) nằm ngoài công suất 300 nên không xét.*

**Lỗi dễ mắc:** viết $R(x) = 1{,}500 - 3x$ (quên nhân $x$); quên chi phí cố định; không loại nghiệm 443.33 (slide cũng không ghi bước loại, nhưng đề cho công suất 300 chính là để loại).
:::
::::

:::: cau Câu 117 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Một nhà sản xuất bán một loại sản phẩm với giá 110 đô la mỗi đơn vị. Tổng chi phí bao gồm chi phí cố định 7,500 đô la cộng với chi phí sản xuất 60 đô la mỗi đơn vị. Để hòa vốn, nhà sản xuất cần phải bán được bao nhiêu đơn vị sản phẩm?

::: pa
- A. 150 (đơn vị)
- B. 120 (đơn vị)
- C. 140 (đơn vị)
- D. 100 (đơn vị)
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. $R(x) = 110x$; $C(x) = 7{,}500 + 60x$.
2. Hòa vốn: $110x = 7{,}500 + 60x$.
3. Chuyển vế: $110x - 60x = 7{,}500 \Rightarrow 50x = 7{,}500 \Rightarrow x = \dfrac{7{,}500}{50} = 150$.
4. Thử lại: $R(150) = 16{,}500$; $C(150) = 7{,}500 + 9{,}000 = 16{,}500$. Bằng nhau.

**Vì sao các phương án khác sai** (thử lại bằng $R$ và $C$):

- B. 120: $R = 13{,}200$, $C = 7{,}500 + 7{,}200 = 14{,}700$, vẫn lỗ.
- C. 140: $R = 15{,}400$, $C = 7{,}500 + 8{,}400 = 15{,}900$, vẫn lỗ.
- D. 100: $R = 11{,}000$, $C = 13{,}500$, lỗ.

**Lỗi dễ mắc:** chia $7{,}500$ cho giá 110 (quên chi phí mỗi đơn vị, ra khoảng 68); chia cho 60.
:::
::::

:::: cau Câu 237 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Một công ty dệt may sản xuất và bán một loại áo thun với giá 25 đô la mỗi chiếc. Quản lý của công ty xác định được chi phí cố định của sản xuất là 3,000 đô la và chi phí sản xuất mỗi chiếc áo thun là 10 đô la. Số lượng áo cần bán để công ty hòa vốn là:

::: pa
- A. 100 chiếc
- B. 150 chiếc
- C. 200 chiếc
- D. 250 chiếc
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. $R(x) = 25x$; $C(x) = 3{,}000 + 10x$.
2. Hòa vốn: $25x = 3{,}000 + 10x \Rightarrow 25x - 10x = 3{,}000 \Rightarrow 15x = 3{,}000 \Rightarrow x = 200$.
3. Thử lại: $R(200) = 5{,}000$; $C(200) = 3{,}000 + 2{,}000 = 5{,}000$.

**Vì sao các phương án khác sai:**

- A. 100: $R = 2{,}500$, $C = 4{,}000$: lỗ 1,500.
- B. 150: $R = 3{,}750$, $C = 4{,}500$: lỗ 750.
- D. 250: $R = 6{,}250$, $C = 5{,}500$: đã lãi 750, đã vượt điểm hòa vốn.

**Lỗi dễ mắc:** lấy $\dfrac{3{,}000}{25} = 120$ (quên chi phí mỗi chiếc); lấy $\dfrac{3{,}000}{10} = 300$.
:::
::::

### Lỗi hay gặp

- Hòa vốn là doanh thu bằng chi phí ($R = C$, hay lợi nhuận bằng 0), không phải doanh thu bằng chi phí cố định.
- Chia chi phí cố định cho giá bán (hoặc cho chi phí mỗi đơn vị). Đúng là chia cho **lãi mỗi đơn vị** $=$ giá $-$ chi phí mỗi đơn vị.
- Giá phụ thuộc $x$ (như $p = 1500 - 3x$) thì ra phương trình bậc hai: chọn nghiệm nằm trong công suất cho phép.

::: luyen Luyện thêm dạng 1.3.b (bài biên soạn)
**Câu L-1.3.b.1.** Một sản phẩm bán giá 45 đô la, chi phí cố định 6000 đô la, chi phí sản xuất 30 đô la mỗi đơn vị. Số đơn vị cần bán để hòa vốn là:

- A. $200$
- B. $400$
- C. $80$
- D. $133$

**Đáp án:** B.

1. Doanh thu $R = 45x$; chi phí $C = 6000 + 30x$.
2. Hòa vốn: $45x = 6000 + 30x \Rightarrow 45x - 30x = 6000 \Rightarrow 15x = 6000$.
3. $x = 6000 : 15 = 400$ đơn vị.

Nhiễu: A là $6000 : 30$ (chia cho chi phí mỗi đơn vị); C là $6000 : (45 + 30)$; D là $6000 : 45 \approx 133$ (chia cho giá bán).
:::

## Dạng 1.4.a. Giới hạn tại một điểm

*(thuộc chủ đề 1.4)*

::: kien_thuc
**Giới hạn là gì.** Viết $\lim\limits_{x \to c} f(x) = L$, đọc là "giới hạn của $f(x)$ khi $x$ tiến tới $c$ bằng $L$", nghĩa là: khi $x$ đến **rất gần** $c$ (từ cả bên trái lẫn bên phải), giá trị $f(x)$ đến **rất gần** $L$.

Ví dụ $f(x) = 2x + 1$, $x \to 3$: $f(2.9) = 6.8$, $f(2.99) = 6.98$, $f(3.01) = 7.02$. Các giá trị dồn về 7, nên $\lim\limits_{x \to 3} (2x + 1) = 7$.

**Giới hạn nói về "gần" $c$, không phải "tại" $c$.** Hàm có thể không xác định tại $c$ (bị "thủng" một điểm) mà giới hạn vẫn tồn tại. Giới hạn **không tồn tại** khi hai phía dồn về hai số khác nhau, hoặc hàm tăng vọt lên vô hạn.

**Cách tính trong đề thi:**

1. **Đa thức:** thay thẳng $x = c$. Ví dụ $\lim\limits_{x \to 2} (x^2 + 1) = 4 + 1 = 5$.
2. **Phân thức** $\dfrac{\text{tử}}{\text{mẫu}}$: thay $x = c$ vào **mẫu** trước.
   - Mẫu khác $0$: thay thẳng vào cả tử và mẫu.
   - Tử và mẫu **cùng bằng $0$** (dạng $\dfrac{0}{0}$): chưa kết luận được. Phân tích tử và mẫu thành nhân tử, cả hai đều có thừa số $(x - c)$, rút gọn thừa số đó, rồi mới thay số.

**Phân tích tam thức bậc hai thành nhân tử:** nếu $x^2 + bx + c = 0$ có nghiệm $x_1$, $x_2$ thì $x^2 + bx + c = (x - x_1)(x - x_2)$. Mẹo: nếu thay $x = 1$ vào thấy bằng $0$ thì $x = 1$ là một nghiệm, nghiệm còn lại bằng số hạng tự do chia 1. Ví dụ $x^2 - 4x + 3$: $1 - 4 + 3 = 0$ nên có nghiệm 1, nghiệm kia 3: $(x - 1)(x - 3)$.
:::

::: cong_thuc
**Các tính chất** (khi các giới hạn bên phải tồn tại):

$$
\lim \left[f \pm g\right] = \lim f \pm \lim g, \qquad \lim \left[k \cdot f\right] = k \cdot \lim f, \qquad \lim \left[f \cdot g\right] = \lim f \cdot \lim g
$$

$$
\lim \frac{f}{g} = \frac{\lim f}{\lim g} \quad \text{chỉ khi } \lim g \ne 0
$$

**Đa thức và phân thức** ($P$, $Q$ là đa thức):

$$
\lim_{x \to c} P(x) = P(c), \qquad \lim_{x \to c} \frac{P(x)}{Q(x)} = \frac{P(c)}{Q(c)} \ \text{ nếu } Q(c) \ne 0
$$

**Dạng $\dfrac{0}{0}$:** rút gọn thừa số chung $(x - c)$ rồi thay $x = c$.
:::

::: nhan_dien
- **Từ khóa:** "$\lim\limits_{x \to c}$", "tính giới hạn", $c$ là một số cụ thể.
- **Đề yêu cầu:** một con số.
- **Phương pháp:** thay số; nếu ra $\dfrac{0}{0}$ thì phân tích nhân tử, rút gọn.
- **Các bước:**
  1. Thay $x = c$ vào mẫu.
  2. Mẫu khác $0$: thay vào tử, chia, xong (ghi lý do "vì giới hạn của mẫu khác 0").
  3. Mẫu bằng $0$ và tử bằng $0$: phân tích tử, mẫu thành nhân tử, gạch thừa số $(x - c)$, thay $x = c$ vào biểu thức còn lại.
  4. Cẩn thận dấu khi chia hai số âm (âm chia âm ra dương).
:::

::: vi_du
**Ví dụ 1 (cực dễ).** $\lim\limits_{x \to 2} \dfrac{x + 4}{x + 1}$. Mẫu: $2 + 1 = 3 \ne 0$. Thay thẳng: $\dfrac{2 + 4}{3} = \dfrac{6}{3} = 2$.

**Ví dụ 2 (dạng $\dfrac{0}{0}$).** $\lim\limits_{x \to 3} \dfrac{x^2 - 9}{x - 3}$. Thay $x = 3$: tử $9 - 9 = 0$, mẫu $0$. Phân tích $x^2 - 9 = (x - 3)(x + 3)$, rút gọn:

$$
\lim_{x \to 3} \frac{(x - 3)(x + 3)}{x - 3} = \lim_{x \to 3} (x + 3) = 3 + 3 = 6
$$
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 1.4.a (2 câu)

:::: cau Câu 8 · Ví dụ 8, Bài 1 · 📖 Ví dụ bài giảng
Tính giới hạn $\lim\limits_{x \to 1} \dfrac{3x^3 - 8}{x - 2}$.

::: giai
**Kết quả:** $5$.

**Cách giải từng bước:**

1. Kiểm tra mẫu: $\lim\limits_{x \to 1} (x - 2) = 1 - 2 = -1 \ne 0$. Mẫu khác 0 nên được dùng quy tắc thương (thay thẳng).
2. Tử: $\lim\limits_{x \to 1} (3x^3 - 8) = 3 \cdot 1^3 - 8 = 3 - 8 = -5$.
3. Chia:

$$
\lim_{x \to 1} \frac{3x^3 - 8}{x - 2} = \frac{-5}{-1} = 5
$$

**Lỗi dễ mắc:** sai dấu, ra $-5$ (âm chia âm phải ra dương); tính $1^3 = 3$; không ghi lý do "giới hạn của mẫu khác 0".
:::
::::

:::: cau Câu 107 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Kết quả của giới hạn $\lim\limits_{x \to 1} \dfrac{x^2 - 4x + 3}{x^2 - 3x + 2}$ là giá trị nào trong số các giá trị sau?

::: pa
- A. $-2$
- B. $3$
- C. $2$
- D. $-3$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Thay $x = 1$: tử $1 - 4 + 3 = 0$, mẫu $1 - 3 + 2 = 0$. Dạng $\dfrac{0}{0}$, phải rút gọn.
2. Tử: $x^2 - 4x + 3$ có nghiệm $1$ và $3$ nên bằng $(x - 1)(x - 3)$. Kiểm tra: $(x - 1)(x - 3) = x^2 - 3x - x + 3 = x^2 - 4x + 3$.
3. Mẫu: $x^2 - 3x + 2$ có nghiệm $1$ và $2$ nên bằng $(x - 1)(x - 2)$.
4. Rút gọn thừa số $(x - 1)$ rồi thay $x = 1$:

$$
\lim_{x \to 1} \frac{(x - 1)(x - 3)}{(x - 1)(x - 2)} = \lim_{x \to 1} \frac{x - 3}{x - 2} = \frac{1 - 3}{1 - 2} = \frac{-2}{-1} = 2
$$

![Đồ thị hàm có lỗ hổng tại x = 1, giới hạn bằng 2](../hinh/b01-gioi-han-0-0.png)

*Nhìn vào đâu: tại $x = 1$ đồ thị có một chấm rỗng: hàm không xác định ở đó (mẫu bằng 0), nhưng hai phía của đường cong đều dồn về độ cao $y = 2$. Đó là giới hạn. Tại $x = 2$ thì khác: mẫu bằng 0 mà tử khác 0, đồ thị vọt lên vô hạn.*

**Vì sao các phương án khác sai:**

- A. $-2$: quên quy tắc dấu, $\dfrac{-2}{-1}$ tính thành $-2$.
- B. $3$: lấy nhầm nghiệm còn lại của tử ($x = 3$) làm kết quả.
- D. $-3$: nhầm tương tự B kèm sai dấu (lấy hệ số trong thừa số $x - 3$).

**Lỗi dễ mắc:** thấy mẫu bằng 0 rồi kết luận "không tồn tại giới hạn"; rút gọn sai (gạch $x^2$ ở tử và mẫu, cách này sai vì chỉ được gạch **thừa số chung** của tích).
:::
::::

### Lỗi hay gặp

- Không thử thay số trước: nếu thay $x = a$ vào mẫu khác 0 thì kết quả chính là giới hạn, không cần biến đổi.
- Gặp dạng $\dfrac{0}{0}$ rồi kết luận "bằng 0" hoặc "không tồn tại". Phải phân tích tử và mẫu thành nhân tử, rút gọn nhân tử chung rồi thay lại.
- Phân tích tam thức sai dấu: kiểm tra bằng cách nhân ngược lại.

::: luyen Luyện thêm dạng 1.4.a (bài biên soạn)
**Câu L-1.4.a.1.** Giới hạn $\lim\limits_{x \to 2} \dfrac{x^2 - 5x + 6}{x^2 - 4}$ bằng:

- A. $0$
- B. $\dfrac{1}{4}$
- C. $-\dfrac{1}{4}$
- D. Không tồn tại

**Đáp án:** C.

1. Thay $x = 2$: tử $4 - 10 + 6 = 0$, mẫu $4 - 4 = 0$, dạng $\dfrac{0}{0}$, phải rút gọn.
2. Phân tích: $x^2 - 5x + 6 = (x - 2)(x - 3)$; $x^2 - 4 = (x - 2)(x + 2)$. Rút gọn $(x - 2)$: còn $\dfrac{x - 3}{x + 2}$.
3. Thay $x = 2$: $\dfrac{2 - 3}{2 + 2} = -\dfrac{1}{4}$.

Nhiễu: A và D là kết luận vội khi gặp $\dfrac{0}{0}$; B là sai dấu ở $2 - 3$.
:::

## Dạng 1.4.b. Giới hạn tại vô hạn, giá trị dài hạn

*(thuộc chủ đề 1.4)*

::: kien_thuc
**Giới hạn tại vô hạn** $\lim\limits_{t \to +\infty} f(t)$: giá trị mà $f(t)$ dồn về khi $t$ tăng mãi (rất lớn). Trong bài toán thực tế, $t$ là thời gian, nên đây là **giá trị trong dài hạn** (nồng độ "tồn dư", dân số "trong dài hạn").

**Quy tắc then chốt:** chia một số cố định cho một số càng ngày càng lớn thì kết quả càng ngày càng gần 0.

Ví dụ: $\dfrac{1}{10} = 0.1$, $\dfrac{1}{1{,}000} = 0.001$, $\dfrac{1}{1{,}000{,}000} = 0.000001$. Vậy $\dfrac{A}{t^k} \to 0$ khi $t \to +\infty$ (với $k > 0$).

**Hệ quả hay dùng:**

- $\dfrac{0.4}{t^{1.2} + 1} \to 0$, $\dfrac{60}{2t + 1} \to 0$: mẫu lớn dần vô hạn, tử cố định.
- $\dfrac{20t}{t^2 + 10t + 5} \to 0$: tử bậc 1, mẫu bậc 2. Khi **bậc của mẫu lớn hơn bậc của tử**, phân thức vẫn về 0 (mẫu lớn nhanh hơn nhiều). Ví dụ $t = 1{,}000$: $\dfrac{20{,}000}{1{,}010{,}005} \approx 0.02$.
- Hằng số cộng thêm (như $+0.013$, $+100$) **giữ nguyên**.

Vậy: **giá trị dài hạn = hằng số còn lại** sau khi mọi phân thức như trên về 0.

**Đọc đề bài thực tế:**

- "Ngay sau khi tiêm", "ban đầu", "hiện tại" là $t = 0$.
- "Trong giờ thứ 5" là từ hết giờ thứ 4 ($t = 4$) đến hết giờ thứ 5 ($t = 5$). Lượng thay đổi là $C(5) - C(4)$: âm là giảm, dương là tăng.
- "Tồn dư", "trong dài hạn" là $\lim\limits_{t \to +\infty}$.

**Lũy thừa số thập phân** như $5^{1.2}$: bấm máy tính (phím $x^y$ hoặc ^): $5^{1.2} \approx 6.8986$.
:::

::: cong_thuc
$$
\lim_{t \to +\infty} \frac{A}{t^k} = 0, \qquad \lim_{t \to -\infty} \frac{A}{t^k} = 0 \qquad (A, k \text{ là hằng số}, k > 0)
$$

$$
\lim_{t \to +\infty} \left[\frac{A}{\text{mẫu} \to +\infty} + B\right] = 0 + B = B
$$

$B$ là hằng số cộng thêm: chính là giá trị dài hạn.

$$
\text{Thay đổi trong khoảng thứ } n = f(n) - f(n - 1)
$$
:::

::: nhan_dien
- **Từ khóa:** "trong dài hạn", "tồn dư", "vẫn còn trong cơ thể", "$t \to +\infty$", "ngay sau khi tiêm", "trong giờ thứ …".
- **Đề yêu cầu:** một con số (giá trị dài hạn, giá trị ban đầu, lượng thay đổi).
- **Phương pháp:** phân thức có mẫu lớn dần thì về 0; giữ hằng số.
- **Các bước:**
  1. Tách hàm thành từng số hạng.
  2. Với mỗi phân thức: mẫu có tăng vô hạn không? Bậc mẫu lớn hơn bậc tử không? Nếu có, số hạng đó về $0$.
  3. Cộng các giới hạn: chỉ còn hằng số.
  4. Ghi đơn vị (mg/ml, nghìn người).
:::

::: vi_du
**Ví dụ (cực dễ).** Doanh số một sản phẩm mới sau $t$ tháng: $S(t) = 50 - \dfrac{40}{t + 1}$ (nghìn chiếc). Ban đầu và trong dài hạn là bao nhiêu?

- Ban đầu $t = 0$: $S(0) = 50 - \dfrac{40}{1} = 10$.
- Dài hạn: $\dfrac{40}{t + 1} \to 0$, nên $S(t) \to 50 - 0 = 50$ (nghìn chiếc).
:::

![Dân số dài hạn câu 110, 294, 270 đều tiến tới 100](../hinh/b01-dan-so-dai-han.png)

*Nhìn vào đâu: dù xuất phát khác nhau (40 và 60 nghìn người tại $t = 0$), cả hai đường đều tiến sát đường đỏ $y = 100$ khi $t$ lớn. Các phân thức nhỏ dần về 0, chỉ còn hằng số 100.*

### Giải toàn bộ câu ngân hàng thuộc dạng 1.4.b (6 câu)

:::: cau Câu 9 · Ví dụ 9, Bài 1 · 📖 Ví dụ bài giảng
Nồng độ thuốc trong máu của một bệnh nhân $t$ giờ sau khi tiêm là $C(t) = \dfrac{0.4}{t^{1.2} + 1} + 0.013$ (mg/ml).

- a) Nồng độ thuốc ngay sau khi tiêm bằng bao nhiêu?
- b) Nồng độ thuốc thay đổi một lượng bằng bao nhiêu trong giờ thứ 5? Nồng độ thuốc tăng hay giảm tại thời điểm này?
- c) Xác định nồng độ thuốc tồn dư, tức là nồng độ thuốc vẫn còn trong cơ thể bệnh nhân trong dài hạn.

::: giai
**Kết quả:** a) $0.413$ mg/ml; b) khoảng $-0.0131$ mg/ml, nồng độ đang giảm; c) $0.013$ mg/ml.

**Cách giải từng bước:**

**a)** "Ngay sau khi tiêm" là $t = 0$. Vì $0^{1.2} = 0$:

$$
C(0) = \frac{0.4}{0 + 1} + 0.013 = 0.4 + 0.013 = 0.413 \ (\text{mg/ml})
$$

**b)** Giờ thứ 5 là từ $t = 4$ đến $t = 5$, lượng thay đổi là $C(5) - C(4)$.

1. Bấm máy: $5^{1.2} \approx 6.8986$, nên $C(5) = \dfrac{0.4}{7.8986} + 0.013 \approx 0.0506 + 0.013 = 0.0636$.
2. Bấm máy: $4^{1.2} \approx 5.2780$, nên $C(4) = \dfrac{0.4}{6.2780} + 0.013 \approx 0.0637 + 0.013 = 0.0767$.
3. $C(5) - C(4) \approx 0.0636 - 0.0767 = -0.0131$ (mg/ml).
4. Kết quả âm: trong giờ thứ 5 nồng độ thuốc **giảm** khoảng $0.0131$ mg/ml.

**c)** Dài hạn: $t \to +\infty$. Khi đó $t^{1.2} + 1 \to +\infty$ nên $\dfrac{0.4}{t^{1.2} + 1} \to 0$.

$$
\lim_{t \to +\infty} C(t) = 0 + 0.013 = 0.013 \ (\text{mg/ml})
$$

![Nồng độ thuốc giảm từ 0.413 và tiến tới 0.013](../hinh/b01-nong-do-thuoc.png)

*Nhìn vào đâu: đường cong bắt đầu tại $C(0) = 0.413$, giảm nhanh lúc đầu rồi chậm dần, tiến sát đường đứt nét đỏ $y = 0.013$ nhưng không xuống dưới. Hai chấm xanh $C(4)$ và $C(5)$ cho thấy trong giờ thứ 5 nồng độ vẫn đi xuống.*

::: chu_y
Slide ghi $C(5) - C(4) = 0.0506 - 0.0637$: đó chỉ là phần phân thức, quên cộng $0.013$. Đúng là $C(5) \approx 0.0636$, $C(4) \approx 0.0767$. Hiệu $-0.0131$ vẫn đúng vì $0.013$ bị trừ đi ở cả hai. Slide còn ghi "$\lim\limits_{N \to +\infty}$" ở bước giữa, đúng là $\lim\limits_{t \to +\infty}$.
:::

**Lỗi dễ mắc:** lấy $C(5) - C(0)$ hoặc $C(6) - C(5)$ cho "giờ thứ 5"; nghĩ nồng độ tồn dư bằng 0 (quên hằng số $0.013$).
:::
::::

:::: cau Câu 108 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Nồng độ thuốc trong máu của một bệnh nhân $t$ giờ sau khi tiêm là $C(t) = \dfrac{0.5}{t^{1.3} + 1} + 0.015$ (mg/ml). Nồng độ thuốc tồn dư, tức là nồng độ thuốc vẫn còn trong cơ thể bệnh nhân trong dài hạn sẽ là:

::: pa
- A. 0.012 (mg/ml)
- B. 0.05 (mg/ml)
- C. 0.01 (mg/ml)
- D. 0.015 (mg/ml)
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. "Tồn dư, trong dài hạn" là $\lim\limits_{t \to +\infty} C(t)$.
2. Khi $t \to +\infty$: $t^{1.3} + 1 \to +\infty$, nên $\dfrac{0.5}{t^{1.3} + 1} \to 0$.
3. Hằng số $0.015$ giữ nguyên:

$$
\lim_{t \to +\infty} C(t) = 0 + 0.015 = 0.015 \ (\text{mg/ml})
$$

**Vì sao các phương án khác sai:**

- A. 0.012: số gây nhiễu, gần $0.015$ để thử sự cẩn thận khi đọc hằng số.
- B. 0.05: số gây nhiễu, có thể do đọc nhầm hệ số $0.5$ của phân thức (phân thức đó về 0, không để lại gì).
- C. 0.01: số gây nhiễu, làm tròn sai $0.015$.

**Lỗi dễ mắc:** nghĩ phân thức để lại một giá trị nào đó; chọn $0.5 + 0.015$ (đó là $C(0) = 0.515$, nồng độ ngay sau khi tiêm, không phải dài hạn).
:::
::::

:::: cau Câu 173 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Nồng độ thuốc trong máu của một bệnh nhân $t$ giờ sau khi tiêm là $C(t) = \dfrac{0.5}{t^{1.3}+1} + 0.015$ (mg/ml). Nồng độ thuốc tồn dư, tức là nồng độ thuốc vẫn còn trong cơ thể bệnh nhân trong dài hạn sẽ là:

::: pa
- A. 0.012 (mg/ml)
- B. 0.05 (mg/ml)
- C. 0.01 (mg/ml)
- D. 0.015 (mg/ml)
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:** câu này lặp nguyên văn câu 108.

$$
\lim_{t \to +\infty} \left[\frac{0.5}{t^{1.3} + 1} + 0.015\right] = 0 + 0.015 = 0.015 \ (\text{mg/ml})
$$

vì mẫu $t^{1.3} + 1$ tăng vô hạn nên phân thức về 0.

**Vì sao các phương án khác sai:** A (0.012), B (0.05), C (0.01) là các số gây nhiễu; phân thức về 0 nên kết quả đúng bằng hằng số $0.015$ (xem câu 108).

**Lỗi dễ mắc:** không nhận ra phân thức về 0; nhầm "tồn dư" với "ngay sau khi tiêm".
:::
::::

:::: cau Câu 110 · Hệ thống — LTTN Bài 2 · 🖥️ Hệ thống
Dân số của một vùng được mô hình hóa bởi hàm $P(t) = \dfrac{20t}{t^2 + 10t + 5} - \dfrac{60}{2t + 1} + 100$ (nghìn người) trong đó $t$ là số năm kể từ thời điểm hiện tại. Dân số trong dài hạn của vùng đó là:

::: pa
- A. 20 (nghìn người)
- B. 100 (nghìn người)
- C. 30 (nghìn người)
- D. 50 (nghìn người)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. "Dài hạn" là $\lim\limits_{t \to +\infty} P(t)$. Xét từng số hạng.
2. $\dfrac{20t}{t^2 + 10t + 5}$: tử bậc 1, mẫu bậc 2 (bậc mẫu lớn hơn) nên về $0$. Thấy rõ hơn bằng cách chia cả tử và mẫu cho $t^2$:

$$
\frac{20t}{t^2 + 10t + 5} = \frac{\frac{20}{t}}{1 + \frac{10}{t} + \frac{5}{t^2}} \ \to \ \frac{0}{1 + 0 + 0} = 0
$$

3. $\dfrac{60}{2t + 1}$: tử cố định, mẫu tăng vô hạn nên về $0$.
4. Cộng lại:

$$
\lim_{t \to +\infty} P(t) = 0 - 0 + 100 = 100 \ (\text{nghìn người})
$$

**Vì sao các phương án khác sai:**

- A. 20: lấy nhầm hệ số 20 ở tử của phân thức thứ nhất, tưởng $\dfrac{20t}{t^2 + 10t + 5}$ để lại 20. Phân thức này về 0 vì mẫu bậc cao hơn.
- C. 30: lấy nhầm $\dfrac{60}{2} = 30$ (chia các hệ số của phân thức thứ hai), trong khi phân thức này về 0.
- D. 50: số gây nhiễu, không ứng với giới hạn đúng.

**Lỗi dễ mắc:** thấy có $t$ ở tử rồi nghĩ phân thức không về 0; quên so sánh bậc tử và bậc mẫu; nhầm dài hạn với hiện tại ($P(0) = 0 - 60 + 100 = 40$).
:::
::::

:::: cau Câu 294 · Hệ thống — LTTN tổng hợp lần 6 · 🖥️ Hệ thống
Dân số của một vùng được mô hình hóa bởi hàm $P(t) = \dfrac{20t}{t^2+10t+5} - \dfrac{60}{2t+1} + 100$ (nghìn người), trong đó $t$ là số năm kể từ thời điểm hiện tại. Dân số trong dài hạn của vùng đó là:

::: pa
- A. 20 (nghìn người)
- B. 100 (nghìn người)
- C. 30 (nghìn người)
- D. 50 (nghìn người)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:** câu này lặp lại câu 110.

1. $\dfrac{20t}{t^2 + 10t + 5} \to 0$ vì bậc mẫu (2) lớn hơn bậc tử (1).
2. $\dfrac{60}{2t + 1} \to 0$ vì mẫu tăng vô hạn.
3. $\lim\limits_{t \to +\infty} P(t) = 0 - 0 + 100 = 100$ (nghìn người).

**Vì sao các phương án khác sai:**

- A. 20: tưởng phân thức thứ nhất để lại hệ số 20.
- C. 30: tưởng phân thức thứ hai để lại $\dfrac{60}{2} = 30$.
- D. 50: số gây nhiễu.

**Lỗi dễ mắc:** như câu 110.
:::
::::

:::: cau Câu 270 · Hệ thống — LTTN tổng hợp lần 3 · 🖥️ Hệ thống
Dân số của một vùng được mô hình hóa bởi hàm $P(t) = \dfrac{200}{t^2+10t+5} - \dfrac{80}{3t+1} + 100$ (nghìn người), trong đó $t$ là số năm kể từ thời điểm hiện tại. Dân số trong dài hạn của vùng đó là:

::: pa
- A. 20 (nghìn người)
- B. 100 (nghìn người)
- C. 30 (nghìn người)
- D. 50 (nghìn người)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Đây là biến thể của câu 110: tử của phân thức thứ nhất là số $200$ (không có $t$), phân thức thứ hai là $\dfrac{80}{3t + 1}$.
2. $\dfrac{200}{t^2 + 10t + 5} \to 0$: tử cố định, mẫu tăng vô hạn.
3. $\dfrac{80}{3t + 1} \to 0$: tử cố định, mẫu tăng vô hạn.
4. Cộng lại:

$$
\lim_{t \to +\infty} P(t) = 0 - 0 + 100 = 100 \ (\text{nghìn người})
$$

**Vì sao các phương án khác sai:**

- A. 20, C. 30, D. 50: các số gây nhiễu (giữ nguyên từ câu 110), không ứng với giới hạn đúng. Hai phân thức đều về 0 nên chỉ còn hằng số 100.

**Lỗi dễ mắc:** tưởng phân thức có tử lớn (200) thì không về 0; tính dân số hiện tại $P(0) = 40 - 80 + 100 = 60$ thay cho dài hạn.
:::
::::

### Lỗi hay gặp

- "Dài hạn", "tồn dư" là $t \to +\infty$; thay $t = 0$ là giá trị **ban đầu**, không phải dài hạn.
- Phân thức bậc tử nhỏ hơn bậc mẫu thì tiến tới 0; bậc bằng nhau thì tiến tới **tỉ số hai hệ số bậc cao nhất**, không phải 0.
- Quên cộng hằng số đứng ngoài phân thức (như $+0{,}015$ hay $+100$).

::: luyen Luyện thêm dạng 1.4.b (bài biên soạn)
**Câu L-1.4.b.1.** Nồng độ thuốc trong máu $t$ giờ sau khi tiêm là $C(t) = \dfrac{0{,}6}{t^{1{,}5} + 2} + 0{,}02$ (mg/ml). Nồng độ thuốc tồn dư trong dài hạn là:

- A. $0$ mg/ml
- B. $0{,}02$ mg/ml
- C. $0{,}32$ mg/ml
- D. $0{,}62$ mg/ml

**Đáp án:** B.

1. Dài hạn: cho $t \to +\infty$, khi đó $t^{1{,}5} + 2 \to +\infty$.
2. Tử là hằng số $0{,}6$ chia cho số rất lớn nên $\dfrac{0{,}6}{t^{1{,}5} + 2} \to 0$.
3. $C(t) \to 0 + 0{,}02 = 0{,}02$ mg/ml.

Nhiễu: A quên hằng số $0{,}02$; C là $C(0) = 0{,}3 + 0{,}02$ (nồng độ ngay sau khi tiêm); D cộng nhầm $0{,}6 + 0{,}02$.

**Câu L-1.4.b.2.** Dân số một vùng là $P(t) = \dfrac{60t^2 + 5}{2t^2 + t + 1} + 10$ (nghìn người), $t$ là số năm kể từ hiện tại. Dân số trong dài hạn là:

- A. $70$ nghìn người
- B. $10$ nghìn người
- C. $15$ nghìn người
- D. $40$ nghìn người

**Đáp án:** D.

1. Phân thức có bậc tử bằng bậc mẫu (cùng bậc 2).
2. Giới hạn của phân thức là tỉ số hệ số của $t^2$: $\dfrac{60}{2} = 30$.
3. Dân số dài hạn: $30 + 10 = 40$ nghìn người.

Nhiễu: B coi phân thức tiến tới 0 (chỉ đúng khi bậc tử nhỏ hơn); C là $P(0) = 5 + 10$; A lấy $60 + 10$ (quên chia hệ số của mẫu).
:::
