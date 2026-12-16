# Bài 10 — Hàm số nhiều biến và đạo hàm riêng

::: bang Bài này trong bộ tài liệu
Bài 10 mở đầu **nhóm 5: Hàm nhiều biến và tối ưu hóa** (Bài 10, 11, 12). Mọi thứ ở Bài 11 (cực trị) và Bài 12 (Lagrange) đều dựa trên đạo hàm riêng học ở đây. Đề thật 29/11 và 12/12/2026 **mã nào cũng có** một câu tính giá trị hàm lợi ích và một câu tính đạo hàm riêng tại một điểm: đây là hai câu "nhặt điểm" phải làm đúng.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 10.1.a. Giá trị hàm, tập xác định, lập hàm | 10.1 | 6 | 165, 79, 80, 230, 296, 319 |  | 296, 319 |
| 10.1.b. Đường mức | 10.1 | 2 | 81, 191 |  |  |
| 10.2. Cobb-Douglas, bàng quan, đẳng lượng | 10.2 | 5 | 82, 200, 231, 83, 84 |  |  |
| 10.3.a. Đạo hàm riêng cấp 1 | 10.3 | 7 | 85, 215, 291, 251, 298, 308, 321 | 251 | 298, 308, 321 |
| 10.3.b. Đạo hàm riêng cấp 2 | 10.3 | 4 | 193, 88, 259, 168 | 259 |  |
| 10.4.a. Sản lượng cận biên | 10.4 | 3 | 172, 86, 244 | 244 |  |
| 10.4.b. Hàng hóa thay thế, bổ sung | 10.4 | 2 | 87, 189 |  |  |
| 10.5.a. Đạo hàm của hàm hợp | 10.5 | 2 | 89, 169 |  |  |
| 10.5.b. Công thức xấp xỉ số gia | 10.5 | 3 | 90, 266, 91 | 266 |  |
| **Tổng** |  | **34** |  |  |  |
:::

Trước khi học bài này, hãy chắc chắn bạn làm được: lũy thừa và mũ phân số (Bài 0, mục 0.3), thay giá trị vào hàm (Bài 0, mục 0.9), đạo hàm một biến (Bài 2).

## Dạng 10.1.a. Giá trị hàm hai biến, tập xác định, lập hàm doanh thu (thuộc chủ đề 10.1)

::: kien_thuc
**Hàm một biến** như $f(x) = 2x + 1$ là một "cỗ máy" nhận **một** số $x$ và trả ra **một** số. **Hàm hai biến** $z = f(x, y)$ là cỗ máy nhận **một cặp số** $(x, y)$ và trả ra **đúng một** số $z$.

Ví dụ: $f(x, y) = x + 2y$. Đưa vào cặp $(3, 1)$, nghĩa là $x = 3$, $y = 1$:

$$
f(3, 1) = 3 + 2 \cdot 1 = 3 + 2 = 5
$$

Cặp $(x, y)$ là **cặp có thứ tự**: số viết trước luôn là $x$, số viết sau luôn là $y$. Đổi chỗ là ra kết quả khác: $f(1, 3) = 1 + 2 \cdot 3 = 7$.

**Tập xác định** $D$: tất cả các cặp $(x, y)$ làm biểu thức có nghĩa. Ở bài này chỉ cần nhớ: có phân số thì **mẫu phải khác 0**.

**Trong kinh tế**, hàm hai biến xuất hiện khắp nơi:
- Sản lượng $Q(x, y)$ phụ thuộc số lao động lành nghề $x$ và lao động giản đơn $y$.
- Lợi ích $U(x, y)$ khi mua $x$ đơn vị hàng 1 và $y$ đơn vị hàng 2.
- Doanh thu khi bán hai mặt hàng: **doanh thu = giá × lượng bán** của từng mặt hàng rồi cộng lại.

**Ôn nhanh mũ phân số** (Bài 0, mục 0.3), cần cho hàm lợi ích trong đề thật:
- $a^{1/2} = \sqrt{a}$ (căn bậc hai). Ví dụ $36^{1/2} = \sqrt{36} = 6$.
- $a^{1/3} = \sqrt[3]{a}$ (căn bậc ba: số nào lập phương lên bằng $a$). Ví dụ $27^{1/3} = 3$ vì $3 \cdot 3 \cdot 3 = 27$.
- $a^{m/n} = \left(\sqrt[n]{a}\right)^m$: **lấy căn bậc $n$ trước, rồi lũy thừa $m$**. Ví dụ $27^{2/3} = \left(\sqrt[3]{27}\right)^2 = 3^2 = 9$.
:::

::: cong_thuc

$$
z = f(x, y), \qquad f(a, b) = \text{thay } x = a,\ y = b
$$

Thay số **đúng thứ tự**: số thứ nhất vào chỗ $x$, số thứ hai vào chỗ $y$.

$$
R(x, y) = x \cdot D_1 + y \cdot D_2
$$

$R$ là tổng doanh thu; $x$, $y$ là giá của mặt hàng 1, 2; $D_1$, $D_2$ là lượng cầu (lượng bán) của mặt hàng 1, 2. Giá của mặt hàng nào thì nhân với cầu của **chính** mặt hàng đó.

$$
a^{m/n} = \left(\sqrt[n]{a}\right)^m, \qquad a^{1/2} = \sqrt{a}
$$

Dùng khi tính giá trị hàm lợi ích, hàm Cobb-Douglas có số mũ phân số.
:::

::: nhan_dien
- **Từ khóa:** "giá trị của hàm tại", "giá trị lợi ích của giỏ hàng hóa", "sản lượng hiện tại", "tập xác định", "hàm tổng doanh thu".
- **Đề yêu cầu:** một con số (giá trị hàm), một tập hợp (tập xác định), hoặc một biểu thức (hàm doanh thu).
- **Phương pháp:** thay số; hoặc cho mẫu khác 0; hoặc nhân giá với cầu rồi khai triển.
- **Các bước (tính giá trị hàm):**
  1. Viết lại hàm, thay $x$ và $y$ bằng số đề cho (để trong ngoặc).
  2. Tính từng lũy thừa, từng căn **riêng lẻ** trước.
  3. Nhân, cộng, trừ theo thứ tự phép tính.
  4. Đối chiếu phương án.
:::

::: vi_du
**Ví dụ 1 (tài liệu biên soạn).** Cho $f(x, y) = x^2 - 3y$. Tính $f(2, 1)$ và $f(1, 2)$.

$f(2, 1)$: $x = 2$, $y = 1$, nên $f(2, 1) = 2^2 - 3 \cdot 1 = 4 - 3 = 1$.

$f(1, 2)$: $x = 1$, $y = 2$, nên $f(1, 2) = 1^2 - 3 \cdot 2 = 1 - 6 = -5$.

Hai kết quả khác nhau: thứ tự trong cặp rất quan trọng.

**Ví dụ 2 (tài liệu biên soạn).** Cho $U = x^{1/3} y^{1/2}$. Tính $U(8, 25)$.

$8^{1/3} = 2$ (vì $2 \cdot 2 \cdot 2 = 8$). $25^{1/2} = \sqrt{25} = 5$. Vậy $U(8, 25) = 2 \cdot 5 = 10$.

**Ví dụ 3 (tài liệu biên soạn).** Hai mặt hàng giá $x$ và $y$, cầu $D_1 = 10 - x$, $D_2 = 5 + x - y$. Lập hàm tổng doanh thu.

$$
\begin{aligned}
R &= x(10 - x) + y(5 + x - y) \\
&= 10x - x^2 + 5y + xy - y^2 \\
&= -x^2 - y^2 + xy + 10x + 5y
\end{aligned}
$$

:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.1.a (6 câu)

:::: cau Câu 165 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Hàm số hai biến là một quy tắc cho tương ứng:

::: pa
- A. mỗi con số thuộc tập $D \subset \mathbb{R}$ cho trước với một và chỉ một cặp số có thứ tự $(x,y)$.
- B. hai số $x$, $y$ thuộc tập $D \subset \mathbb{R}$ cho trước với một và chỉ một số thực.
- C. mỗi cặp số có thứ tự $(x,y)$ trong tập $D$ đã cho với một và chỉ một số thực.
- D. tất cả cặp số có thứ tự $(x,y)$ trong tập $D$ đã cho với một và chỉ một số thực.
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Nhớ hình ảnh cỗ máy: **đầu vào** là một cặp số có thứ tự $(x, y)$, **đầu ra** là đúng một số thực $z = f(x, y)$.
2. Mỗi cặp đầu vào cho ra một số (cặp khác nhau có thể cho số khác nhau).
3. Phương án C nói đúng như vậy: "mỗi cặp số có thứ tự $(x,y)$ … với một và chỉ một số thực".

**Vì sao các phương án khác sai:**
- A. Đảo chiều: lấy một số rồi cho ra một cặp. Hàm hai biến làm ngược lại (cặp vào, số ra).
- B. Nói "hai số $x$, $y$" mà không nói **cặp có thứ tự**; lại cho $D \subset \mathbb{R}$ (tập số trên một đường thẳng), trong khi $D$ phải là tập các cặp (một vùng của mặt phẳng).
- D. "Tất cả cặp … với một và chỉ một số thực" nghĩa là **mọi** cặp cùng ứng với **một** số duy nhất (hàm hằng). Định nghĩa đúng là **mỗi** cặp ứng với một số.

**Lỗi dễ mắc:** đọc lướt nên không phân biệt "mỗi" (từng cặp một) với "tất cả" (gộp chung). Câu lý thuyết thường bẫy bằng một từ.
:::
::::

:::: cau Câu 79 · Ví dụ 1, Bài 10 · 📖 Ví dụ bài giảng
Cho hàm $f(x, y) = \dfrac{3x^2 + 5y}{x - y}$.
- a) Tìm tập xác định của hàm $f(x, y)$.
- b) Tính giá trị $f(1, 2)$.

::: giai
**Kết quả:** a) $D = \lbrace (x, y) \mid x \ne y \rbrace$; b) $f(1, 2) = -13$.

**Cách giải từng bước:**

a) Tập xác định.
1. Đề không nói gì về $D$, nên $D$ là mọi cặp $(x, y)$ làm biểu thức có nghĩa.
2. $f$ là phân số, nên mẫu phải khác 0: $x - y \ne 0 \Rightarrow x \ne y$.
3. Vậy $D = \lbrace (x, y) \mid x \ne y \rbrace$: cả mặt phẳng $xy$, **trừ** các điểm nằm trên đường thẳng $y = x$.

b) Thay $x = 1$, $y = 2$:

$$
f(1, 2) = \frac{3 \cdot 1^2 + 5 \cdot 2}{1 - 2} = \frac{3 + 10}{-1} = \frac{13}{-1} = -13
$$

**Lỗi dễ mắc:**
- Đảo thứ tự, tính thành $f(2, 1) = \dfrac{3 \cdot 4 + 5}{2 - 1} = 17$.
- Quên mẫu $1 - 2 = -1$ là số âm, ra $13$.
:::
::::

:::: cau Câu 80 · Ví dụ 2, Bài 10 · 📖 Ví dụ bài giảng
Một cửa hàng thể thao bán hai loại vợt tennis, nhãn hiệu Serena Williams và Maria Sharapova. Nếu mỗi vợt nhãn hiệu Williams được bán với giá $x$ đô la và mỗi vợt nhãn hiệu Sharapova được bán với giá $y$ đô la thì cầu tương ứng đối với mỗi loại vợt là $D_1 = 300 - 20x + 30y$ và $D_2 = 200 + 40x - 10y$ vợt mỗi năm. Xác định hàm tổng doanh thu của cửa hàng.

::: giai
**Kết quả:** $R(x, y) = -20x^2 - 10y^2 + 70xy + 300x + 200y$ (đô la mỗi năm).

**Cách giải từng bước:**
1. Doanh thu vợt Williams = giá $x$ × số vợt bán được $D_1$. Doanh thu vợt Sharapova = $y \cdot D_2$.
2. Tổng doanh thu: $R(x, y) = x \cdot D_1 + y \cdot D_2 = x(300 - 20x + 30y) + y(200 + 40x - 10y)$.
3. Khai triển ngoặc thứ nhất (nhân $x$ vào từng số hạng): $x(300 - 20x + 30y) = 300x - 20x^2 + 30xy$.
4. Khai triển ngoặc thứ hai: $y(200 + 40x - 10y) = 200y + 40xy - 10y^2$.
5. Cộng lại và gom số hạng giống nhau ($30xy + 40xy = 70xy$):

$$
R(x, y) = -20x^2 - 10y^2 + 70xy + 300x + 200y
$$

**Lỗi dễ mắc:**
- Nhân nhầm $x$ với $D_2$ và $y$ với $D_1$. Giá Williams $x$ phải đi với cầu Williams $D_1$.
- Quên một trong hai số hạng $xy$, ra $30xy$ hoặc $40xy$ thay vì $70xy$.
:::
::::

:::: cau Câu 230 · Hệ thống — LTTN Bài 10 · 🖥️ Hệ thống
Sản lượng hàng tuần của một nhà máy là $Q(x, y) = 1200x + 450y + x^2y - x^3 - y^2$ đơn vị, trong đó $x$ là số lao động có kỹ năng và $y$ là số lao động giản đơn được sử dụng. Hiện tại, nhà máy đang sử dụng 30 lao động có kỹ năng và 60 lao động giản đơn. Sản lượng hiện tại của nhà máy là bao nhiêu?

::: pa
- A. 86,400 đơn vị
- B. 86,000 đơn vị
- C. 84,600 đơn vị
- D. 85,000 đơn vị
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. "Sản lượng hiện tại" là giá trị hàm tại điểm hiện tại: $x = 30$ (lao động có kỹ năng), $y = 60$ (lao động giản đơn). Không cần đạo hàm.
2. Tính từng số hạng riêng:
   - $1200x = 1200 \cdot 30 = 36{,}000$.
   - $450y = 450 \cdot 60 = 27{,}000$.
   - $x^2y = 30^2 \cdot 60 = 900 \cdot 60 = 54{,}000$.
   - $x^3 = 30^3 = 30 \cdot 30 \cdot 30 = 27{,}000$.
   - $y^2 = 60^2 = 3{,}600$.
3. Ghép theo dấu:

$$
Q(30, 60) = 36{,}000 + 27{,}000 + 54{,}000 - 27{,}000 - 3{,}600 = 86{,}400
$$

**Vì sao các phương án khác sai:**
- B, C, D. Đều là số gần đúng, không ra từ cách thay số đúng. Thường gặp khi tính sai một số hạng: ví dụ C ($84{,}600$) có các chữ số giống đáp án nhưng đảo chỗ, dễ chọn nhầm nếu nhẩm vội.

**Lỗi dễ mắc:**
- Tính $x^2y$ thành $30 \cdot 60$ (quên bình phương $x$).
- Tính $30^3$ thành $2{,}700$ hoặc $90$.
- Quên dấu trừ trước $x^3$ và $y^2$.
:::
::::

:::: cau Câu 296 · Đề thi thật 29/11/2026 — mã 26723 câu 1; mã 26724 câu 1 · ⭐ ĐỀ THẬT
Giả sử hàm lợi ích của người tiêu dùng khi mua $x$ đơn vị hàng hóa thứ nhất và $y$ đơn vị hàng hóa thứ hai là $U = x^{2/3}y^{1/2}$. Giá trị lợi ích của giỏ hàng hóa ($x = 27$, $y = 36$) là:

::: pa
- A. 72
- B. 65
- C. 45
- D. 54
:::

::: giai
**Đáp án: D** (khớp đáp án tham khảo của trung tâm luyện thi, chưa phải đáp án chính thức của trường).

**Cách giải từng bước:**
1. Thay $x = 27$, $y = 36$: $U(27, 36) = 27^{2/3} \cdot 36^{1/2}$.
2. Tính $27^{2/3}$: lấy căn bậc ba trước, $\sqrt[3]{27} = 3$ (vì $3 \cdot 3 \cdot 3 = 27$); rồi bình phương, $3^2 = 9$. Vậy $27^{2/3} = 9$.
3. Tính $36^{1/2} = \sqrt{36} = 6$.
4. Nhân: $U = 9 \cdot 6 = 54$.

**Vì sao các phương án khác sai:**
- A. $72$ là đáp số của câu cùng dạng ở đề 12/12 (câu 319), không ra từ phép tính đúng với $x = 27$, $y = 36$.
- B, C. $65$ và $45$ không ra từ cách tính đúng nào; nếu bạn ra một trong hai số này, kiểm tra lại từng lũy thừa.

**Lỗi dễ mắc:**
- Hiểu $27^{2/3}$ là $27 \cdot \dfrac{2}{3} = 18$ (nhân với số mũ). Số mũ phân số **không** phải phép nhân.
- Đảo số mũ: tính $27^{1/2} \cdot 36^{2/3}$ (không ra số đẹp).
:::

![Mặt lợi ích và đường bàng quan qua (27, 36)](../hinh/b10-mat-loi-ich.png)

*Nhìn vào đâu: bên trái là mặt cong $U = x^{2/3}y^{1/2}$; mỗi giỏ hàng $(x, y)$ ở đáy có một "độ cao" là lợi ích. Giỏ $(27, 36)$ có độ cao $54$ (chấm đỏ). Bên phải là bản đồ nhìn từ trên xuống: đường đỏ gồm mọi giỏ có cùng lợi ích $54$.*
::::

:::: cau Câu 319 · Đề thi thật 12/12/2026 — mã 26723 câu 1 · ⭐ ĐỀ THẬT
Giả sử hàm lợi ích của người tiêu dùng khi mua $x$ đơn vị hàng hóa thứ nhất và $y$ đơn vị hàng hóa thứ hai là $U = x^{1/2}y^{2/3}$. Giá trị lợi ích của giỏ hàng hóa ($x = 64$, $y = 27$) là:

::: pa
- A. 16
- B. 95
- C. 72
- D. 64
:::

::: giai
**Đáp án: C** (khớp đáp án tham khảo của trung tâm luyện thi, chưa phải đáp án chính thức của trường).

**Cách giải từng bước:**
1. Chú ý số mũ đã đổi chỗ so với đề 29/11: lần này $x$ mũ $\dfrac{1}{2}$, $y$ mũ $\dfrac{2}{3}$.
2. Thay số: $U(64, 27) = 64^{1/2} \cdot 27^{2/3}$.
3. $64^{1/2} = \sqrt{64} = 8$.
4. $27^{2/3} = \left(\sqrt[3]{27}\right)^2 = 3^2 = 9$.
5. Nhân: $U = 8 \cdot 9 = 72$.

**Vì sao các phương án khác sai:**
- A. $16 = 64^{2/3}$ ($\sqrt[3]{64} = 4$, $4^2 = 16$): gắn nhầm số mũ $\dfrac{2}{3}$ cho $x$ và quên nhân phần của $y$.
- B. $95$ không ra từ phép tính đúng nào (gần với $64 + 27 = 91$ nếu cộng thay vì nhân).
- D. $64 = 8 \cdot 8$: tính sai $27^{2/3}$ thành $8$.

**Lỗi dễ mắc:** học thuộc đáp số $54$ của đề cũ rồi chọn theo trí nhớ. Đề đổi số mũ và số liệu, luôn tính lại từ đầu.
:::
::::

### Lỗi hay gặp

- Thay nhầm chỗ: $x$ vào vị trí $y$ và ngược lại, nhất là khi đề cho giỏ hàng ($x = \dots$, $y = \dots$) theo thứ tự khác công thức.
- Thay số âm không đặt trong ngoặc: $-3y$ với $y = -1$ là $-3 \cdot (-1) = 3$.
- Mũ phân số: lấy căn trước rồi lũy thừa ($8^{1/3} = 2$, $27^{2/3} = 3^2 = 9$); không nhân cơ số với số mũ.
- Tập xác định hàm hai biến: mẫu khác 0, biểu thức dưới căn bậc chẵn không âm.

::: luyen Luyện thêm dạng 10.1.a (bài biên soạn)
**Câu L-10.1.a.1.** Hàm lợi ích $U = x^{1/3}y^{1/2}$. Giá trị lợi ích của giỏ hàng ($x = 8$, $y = 49$) là:

- A. $56$
- B. $65{,}3$
- C. $14$
- D. $10{,}4$

**Đáp án:** C.

1. $8^{1/3} = \sqrt[3]{8} = 2$ (vì $2 \cdot 2 \cdot 2 = 8$).
2. $49^{1/2} = \sqrt{49} = 7$.
3. $U = 2 \cdot 7 = 14$.

Nhiễu: A quên mũ ở $x$ ($8 \cdot 7$); B nhân cơ số với số mũ ($\frac{8}{3}\cdot\frac{49}{2}$); D đảo hai số mũ ($8^{1/2} \cdot 49^{1/3}$).

**Câu L-10.1.a.2.** Cho $f(x, y) = \dfrac{2x^2 - 3y}{x + y}$. Giá trị $f(2, -1)$ là:

- A. $11$
- B. $5$
- C. $\dfrac{11}{3}$
- D. $-11$

**Đáp án:** A.

1. Tử: $2 \cdot 2^2 - 3 \cdot (-1) = 8 + 3 = 11$.
2. Mẫu: $2 + (-1) = 1$.
3. $f(2, -1) = \dfrac{11}{1} = 11$.

Nhiễu: B tính $-3 \cdot (-1) = -3$ (sai dấu); C dùng mẫu $x - y = 3$; D sai dấu cả phân số.
:::

## Dạng 10.1.b. Đường mức của hàm hai biến (thuộc chủ đề 10.1)

::: kien_thuc
**Đồ thị** của hàm hai biến $z = f(x, y)$ là một **mặt cong** trong không gian ba chiều: mỗi điểm $(x, y)$ trên mặt đất có một "độ cao" $z = f(x, y)$. Ví dụ điểm $(1, 2, 4)$: đi 1 theo trục $x$, đi 2 theo trục $y$, rồi đi lên 4.

Vẽ mặt cong trên giấy rất khó, nên người ta dùng **đường mức**, giống **bản đồ địa hình** của một ngọn núi: mỗi đường nối những điểm có cùng độ cao.

**Đường mức tại mức $C$** là tập hợp các điểm $(x, y)$ trong mặt phẳng $xy$ thỏa $f(x, y) = C$. Về hình học: lấy mặt phẳng nằm ngang $z = C$ cắt mặt cong, rồi chiếu giao tuyến xuống mặt phẳng $xy$.

Ví dụ: $f(x, y) = x + y$. Đường mức $C = 3$ là $x + y = 3$, tức $y = 3 - x$: một đường thẳng.

**Đường mức đi qua một điểm $(x_0, y_0)$:** mức $C$ chính là giá trị hàm tại điểm đó, $C = f(x_0, y_0)$.
:::

::: cong_thuc

$$
\text{Đường mức tại mức } C: \quad f(x, y) = C
$$

$$
\text{Đường mức qua } (x_0, y_0): \quad f(x, y) = f(x_0, y_0)
$$

Dùng khi đề hỏi "đường mức", "đường đẳng lượng", "đường bàng quan". Muốn so với phương án dạng $y = \ldots$ thì giải phương trình theo $y$ (chuyển vế, chia hệ số).
:::

::: nhan_dien
- **Từ khóa:** "đường mức", "đi qua điểm", "thảo luận về các đường mức".
- **Đề yêu cầu:** phương trình đường mức (thường viết dạng $y = \ldots$), hoặc mô tả hình dạng.
- **Các bước:**
  1. Tính $C = f(x_0, y_0)$ (nếu đề cho điểm).
  2. Viết $f(x, y) = C$.
  3. Chuyển các số hạng không chứa $y$ sang vế phải, rồi chia cho hệ số của $y$.
  4. So với phương án.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Tìm đường mức của $f(x, y) = 2x + 4y$ đi qua điểm $(1, 2)$.

1. $C = f(1, 2) = 2 \cdot 1 + 4 \cdot 2 = 2 + 8 = 10$.
2. Đường mức: $2x + 4y = 10$.
3. Chuyển vế: $4y = 10 - 2x$. Chia hai vế cho 4: $y = \dfrac{10}{4} - \dfrac{2x}{4} = 2.5 - 0.5x$.

Kiểm tra: thay $x = 1$ được $y = 2.5 - 0.5 = 2$, đúng là điểm đã cho.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.1.b (2 câu)

:::: cau Câu 81 · Ví dụ 3, Bài 10 · 📖 Ví dụ bài giảng
Thảo luận về các đường mức của hàm $f(x, y) = x^2 + y^2$.

::: giai
**Kết quả:** các đường mức là các **đường tròn đồng tâm $O$**, mức $C$ có bán kính $\sqrt{C}$ (với $C > 0$).

**Cách giải từng bước:**
1. Đường mức tại mức $C$: $x^2 + y^2 = C$.
2. Phương trình $x^2 + y^2 = r^2$ là đường tròn tâm $O(0, 0)$ bán kính $r$. So sánh: $r^2 = C \Rightarrow r = \sqrt{C}$.
3. Bài giảng vẽ $C = 1, 4, 9$: bán kính lần lượt $\sqrt{1} = 1$, $\sqrt{4} = 2$, $\sqrt{9} = 3$.
4. Đồ thị của $f$ là một mặt hình cái bát (paraboloid). Mặt phẳng $z = C$ cắt cái bát theo một đường tròn; chiếu xuống mặt phẳng $xy$ được $x^2 + y^2 = C$.
5. Kết luận: các đường mức của $f$ là các đường tròn đồng tâm $O$ trong mặt phẳng $xy$.

**Lỗi dễ mắc:**
- Lấy bán kính bằng $C$ (đúng là $\sqrt{C}$: mức $C = 4$ có bán kính 2, không phải 4).
- (bổ sung, ngoài bài giảng) Mức $C = 0$ chỉ là điểm $O$; mức $C$ âm không có đường mức vì $x^2 + y^2$ không thể âm.
:::

![Paraboloid và các đường mức tròn](../hinh/b10-paraboloid-duong-muc.png)

*Nhìn vào đâu: bên trái, các vòng màu nằm trên mặt cái bát ở độ cao $z = 1, 4, 9$; đường nét đứt là bóng của chúng chiếu xuống đáy. Bên phải là các bóng đó nhìn từ trên xuống: ba đường tròn tâm $O$, bán kính 1, 2, 3. Mức càng cao thì vòng càng rộng.*
::::

:::: cau Câu 191 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Đường mức của hàm hai biến $f(x, y) = 0.6x + 0.3y$ đi qua điểm $(4, 7)$ là

::: pa
- A. $y = 15 - 2x$
- B. $y = 4.5 - 0.6x$
- C. $y = 4.5 - 2x$
- D. $y = 15 - x$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. Mức $C$ là giá trị hàm tại $(4, 7)$: $C = 0.6 \cdot 4 + 0.3 \cdot 7 = 2.4 + 2.1 = 4.5$.
2. Đường mức: $0.6x + 0.3y = 4.5$.
3. Chuyển $0.6x$ sang vế phải: $0.3y = 4.5 - 0.6x$.
4. Chia hai vế cho $0.3$: $y = \dfrac{4.5}{0.3} - \dfrac{0.6}{0.3}x = 15 - 2x$.
5. Kiểm tra: $x = 4 \Rightarrow y = 15 - 8 = 7$. Đúng điểm $(4, 7)$.

**Vì sao các phương án khác sai:**
- B. $y = 4.5 - 0.6x$: chuyển vế nhưng **quên chia cho $0.3$** cả hai số hạng.
- C. $y = 4.5 - 2x$: chỉ chia $0.6x$ cho $0.3$ mà quên chia $4.5$. Thử $x = 4$: $y = -3.5$, không qua $(4, 7)$.
- D. $y = 15 - x$: chia $4.5$ đúng nhưng quên hệ số của $x$. Thử $x = 4$: $y = 11$, sai.

**Lỗi dễ mắc:** chia không đều cho mọi số hạng. Mẹo: luôn thay điểm đề cho vào phương án để kiểm tra, phương án đúng phải cho $y = 7$ khi $x = 4$.
:::

![Đường mức của 0.6x + 0.3y](../hinh/b10-duong-muc-tuyen-tinh.png)

*Nhìn vào đâu: hàm bậc nhất có các đường mức là những đường thẳng song song (nét đứt là các mức khác). Đường đỏ là mức $C = 4.5$, đi qua chấm $(4, 7)$, cắt trục $y$ tại 15 và có độ dốc $-2$: đúng là $y = 15 - 2x$.*
::::

### Lỗi hay gặp

- Quên tính mức $c = f(x_0, y_0)$ trước: đường mức qua điểm nào thì $c$ bằng giá trị hàm tại điểm đó.
- Rút $y$ sai: phải chia **cả hai vế** cho hệ số của $y$ (chia cả hằng số $c$).
- Không kiểm tra lại bằng cách thay điểm đã cho vào phương trình vừa tìm.

::: luyen Luyện thêm dạng 10.1.b (bài biên soạn)
**Câu L-10.1.b.1.** Đường mức của $f(x, y) = 0{,}5x + 0{,}2y$ đi qua điểm $(2, 5)$ là:

- A. $y = 2 - 2{,}5x$
- B. $y = 10 - 2{,}5x$
- C. $y = 10 - 0{,}4x$
- D. $y = 2 - 0{,}5x$

**Đáp án:** B.

1. Mức: $c = f(2, 5) = 0{,}5 \cdot 2 + 0{,}2 \cdot 5 = 1 + 1 = 2$.
2. Đường mức: $0{,}5x + 0{,}2y = 2 \Rightarrow 0{,}2y = 2 - 0{,}5x$.
3. Chia hai vế cho $0{,}2$: $y = 10 - 2{,}5x$. Kiểm tra: $10 - 5 = 5$, đúng.

Nhiễu: A chỉ chia số hạng $x$, quên chia $c$; C chia ngược ($\frac{0{,}2}{0{,}5}$); D chưa chia gì.
:::

## Dạng 10.2. Hàm sản xuất Cobb-Douglas, đường bàng quan và đường đẳng lượng

::: kien_thuc
**Hàm sản xuất Cobb-Douglas** mô tả sản lượng $Q$ theo vốn $K$ và lao động $L$:

$$
Q(K, L) = A K^{\alpha} L^{\beta}
$$

trong đó $A$, $\alpha$, $\beta$ là hằng số dương và (theo bài giảng) $\alpha + \beta = 1$.

**Tính chất quan trọng:** khi $\alpha + \beta = 1$, tăng **cả** vốn và lao động lên gấp đôi thì sản lượng **gấp đôi**. Lý do (dùng quy tắc $(2K)^{\alpha} = 2^{\alpha} K^{\alpha}$ và $2^{\alpha} \cdot 2^{\beta} = 2^{\alpha + \beta}$):

$$
Q(2K, 2L) = A (2K)^{\alpha} (2L)^{\beta} = 2^{\alpha + \beta} A K^{\alpha} L^{\beta} = 2^1 \cdot Q(K, L) = 2Q(K, L)
$$

Tổng quát: gấp $k$ lần cả hai đầu vào thì sản lượng gấp $k$ lần.

**Đường đẳng lượng:** đường mức $Q(x, y) = C$ của hàm sản lượng. Mọi cách kết hợp hai đầu vào trên đường này cho **cùng một sản lượng**.

**Đường bàng quan:** đường mức $U(x, y) = C$ của hàm lợi ích. Mọi giỏ hàng trên đường này cho **cùng một mức hài lòng**; người tiêu dùng "bàng quan" (không thích giỏ nào hơn).

**Chú ý đơn vị:** đề thường cho "$K$ tính theo đơn vị 1,000 đô la". Khi đó vốn 512,000 đô la nghĩa là $K = \dfrac{512{,}000}{1{,}000} = 512$.
:::

::: cong_thuc

$$
Q(K, L) = A K^{\alpha} L^{\beta}, \quad \alpha + \beta = 1 \;\Rightarrow\; Q(2K, 2L) = 2Q(K, L)
$$

$A$: hệ số; $\alpha$: số mũ của vốn; $\beta$: số mũ của lao động. Dùng khi đề hỏi "tăng gấp đôi các yếu tố".

$$
\text{Đẳng lượng: } Q(x, y) = Q(x_0, y_0), \qquad \text{Bàng quan: } U(x, y) = U(x_0, y_0)
$$

$(x_0, y_0)$ là điểm hiện tại. Dùng khi đề hỏi "phương trình liên hệ giữa $x$ và $y$ để giữ nguyên sản lượng / lợi ích".
:::

::: nhan_dien
- **Từ khóa:** "Cobb-Douglas", "tăng gấp đôi", "đường bàng quan", "đường đẳng lượng", "duy trì sản lượng ở mức hiện tại".
- **Tăng gấp đôi:** cộng các số mũ. Tổng bằng 1 thì sản lượng gấp đôi.
- **Giữ sản lượng không đổi khi một đầu vào thay đổi:**
  1. Tính mức hiện tại $C = Q(x_0, y_0)$.
  2. Viết phương trình đẳng lượng $Q(x, y) = C$.
  3. Thay giá trị mới của đầu vào đã biết, giải đầu vào còn lại.
  4. Lấy giá trị mới trừ giá trị cũ để biết tăng hay giảm bao nhiêu.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** $Q = 10K^{0.5}L^{0.5}$. Tính $Q(4, 9)$ và $Q(8, 18)$.

$Q(4, 9) = 10 \cdot \sqrt{4} \cdot \sqrt{9} = 10 \cdot 2 \cdot 3 = 60$.

Tổng số mũ $0.5 + 0.5 = 1$, nên gấp đôi cả hai đầu vào thì $Q(8, 18) = 2 \cdot 60 = 120$. Kiểm tra trực tiếp: $10\sqrt{8 \cdot 18} = 10\sqrt{144} = 10 \cdot 12 = 120$. Khớp.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.2 (5 câu)

:::: cau Câu 82 · Ví dụ 4, Bài 10 · 📖 Ví dụ bài giảng
Giả sử sản lượng của một nhà máy được cho bởi hàm sản xuất Cobb-Douglas $Q(K, L) = 60K^{1/3}L^{2/3}$, trong đó $K$ là đầu tư vốn được đo bằng đơn vị 1,000 đô la và $L$ lượng lao động được đo bằng số giờ làm việc.
- a) Tính sản lượng của nhà máy khi đầu tư vốn là 512,000 đô la và 1,000 giờ lao động được sử dụng.
- b) Chứng tỏ sản lượng ở phần (a) sẽ tăng gấp đôi nếu cả đầu tư vốn và quy mô lao động đều tăng gấp đôi.

::: giai
**Kết quả:** a) $Q = 48{,}000$; b) $Q(1{,}024;\ 2{,}000) = 96{,}000 = 2 \cdot 48{,}000$.

**Cách giải từng bước:**

a)
1. Đổi đơn vị: $K = \dfrac{512{,}000}{1{,}000} = 512$; $L = 1{,}000$.
2. $512^{1/3} = 8$ vì $8 \cdot 8 \cdot 8 = 512$.
3. $1{,}000^{2/3} = \left(\sqrt[3]{1{,}000}\right)^2 = 10^2 = 100$.
4. $Q(512;\ 1{,}000) = 60 \cdot 8 \cdot 100 = 48{,}000$.

b)
1. Gấp đôi: $K = 1{,}024$, $L = 2{,}000$.
2. Tách thừa số 2 cho dễ tính:

$$
\begin{aligned}
Q(1{,}024;\ 2{,}000) &= 60 \cdot (2 \cdot 512)^{1/3} \cdot (2 \cdot 1{,}000)^{2/3} \\
&= 60 \cdot 2^{1/3} \cdot 512^{1/3} \cdot 2^{2/3} \cdot 1{,}000^{2/3} \\
&= 2^{1/3 + 2/3} \cdot \left(60 \cdot 8 \cdot 100\right) = 2^1 \cdot 48{,}000 = 96{,}000
\end{aligned}
$$

3. $96{,}000 = 2 \cdot 48{,}000$: sản lượng tăng gấp đôi, vì tổng số mũ $\dfrac{1}{3} + \dfrac{2}{3} = 1$.

**Lỗi dễ mắc:**
- Thay $K = 512{,}000$ (quên đơn vị 1,000 đô la).
- Bấm máy $1{,}024^{1/3} \approx 10.08$ rồi làm tròn sớm, ra số lẻ. Nên tách thừa số 2 như trên.
:::
::::

:::: cau Câu 200 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Một nghiên cứu cho thấy, nếu người lao động làm việc $100x$ giờ trên $y$ mẫu đất thì sẽ sản xuất được $f(x, y) = Ax^{0.3} y^{0.7}$ giạ lúa mì, trong đó $A$ là một hằng số dương. Giả sử các yếu tố sản xuất $x$ và $y$ được tăng gấp đôi. Khi đó sản lượng lúa mỳ sẽ:

::: pa
- A. Tăng lên gấp đôi
- B. Không đổi
- C. Giảm 1 nửa
- D. Tăng lên 1.5 lần
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. Đây là hàm dạng Cobb-Douglas, tổng số mũ $0.3 + 0.7 = 1$.
2. Thay $x \to 2x$, $y \to 2y$:

$$
f(2x, 2y) = A(2x)^{0.3}(2y)^{0.7} = A \cdot 2^{0.3} x^{0.3} \cdot 2^{0.7} y^{0.7} = 2^{0.3 + 0.7} \cdot Ax^{0.3}y^{0.7} = 2f(x, y)
$$

3. Sản lượng tăng lên gấp đôi.

**Vì sao các phương án khác sai:**
- B. Không đổi chỉ xảy ra nếu tổng số mũ bằng 0.
- C. Tăng đầu vào mà sản lượng giảm là trái với hàm có số mũ dương.
- D. $1.5$ lần: có thể do cộng nhầm $1 + 0.5$; với tổng số mũ bằng 1 thì hệ số tăng là $2^1 = 2$.

**Lỗi dễ mắc:** để ý con số "$100x$ giờ" rồi nghĩ phải nhân 100. Đề chỉ hỏi khi **$x$ và $y$** gấp đôi; con số 100 chỉ là cách đo giờ, không ảnh hưởng tỉ lệ.
:::
::::

:::: cau Câu 231 · Hệ thống — LTTN Bài 10 · 🖥️ Hệ thống
Một nghiên cứu cho thấy, nếu người lao động làm việc $100x$ giờ trên $y$ mẫu đất thì sẽ sản xuất được $f(x, y) = Ax^{0.3}y^{0.7}$ giạ lúa mì, trong đó $A$ là một hằng số dương. Giả sử các yếu tố sản xuất $x$ và $y$ được tăng gấp đôi. Khi đó sản lượng lúa mỳ sẽ:

::: pa
- A. Tăng lên gấp đôi
- B. Không đổi
- C. Giảm 1 nửa
- D. Tăng lên 1.5 lần
:::

::: giai
**Đáp án: A.**

Câu này giống hệt câu 200 nhưng xuất hiện ở một lần làm bài khác (LTTN Bài 10), nên ngân hàng giữ cả hai.

**Cách giải từng bước:**
1. Tổng số mũ $0.3 + 0.7 = 1$ (hàm thuần nhất bậc 1).
2. $f(2x, 2y) = A \cdot 2^{0.3} \cdot 2^{0.7} \cdot x^{0.3}y^{0.7} = 2^{1} \cdot f(x, y) = 2f(x, y)$.
3. Sản lượng tăng lên gấp đôi.

**Vì sao các phương án khác sai:** như câu 200: B cần tổng số mũ bằng 0; C trái với số mũ dương; D không khớp $2^1 = 2$.

**Lỗi dễ mắc:** nhầm sang trường hợp tổng số mũ khác 1 (lớn hơn 1 thì sản lượng tăng hơn gấp đôi, nhỏ hơn 1 thì tăng chưa tới gấp đôi).
:::
::::

:::: cau Câu 83 · Ví dụ 5, Bài 10 · 📖 Ví dụ bài giảng
Giả sử lợi ích của một người tiêu dùng khi có $x$ đơn vị hàng hóa thứ nhất và $y$ đơn vị của hàng hóa thứ hai là $U(x, y) = x^{3/2}y$. Khi người tiêu dùng mua 16 đơn vị hàng hóa thứ nhất và 20 đơn vị hàng hóa thứ hai, xác định lợi ích của người tiêu dùng và vẽ đường bàng quan tương ứng với mức lợi ích đó.

::: giai
**Kết quả:** $U(16, 20) = 1{,}280$; đường bàng quan $x^{3/2}y = 1{,}280$, tức $y = 1{,}280x^{-3/2}$.

**Cách giải từng bước:**
1. $16^{3/2} = \left(\sqrt{16}\right)^3 = 4^3 = 4 \cdot 4 \cdot 4 = 64$.
2. $U(16, 20) = 64 \cdot 20 = 1{,}280$.
3. Đường bàng quan là đường mức $U(x, y) = 1{,}280$: $x^{3/2}y = 1{,}280$.
4. Chia hai vế cho $x^{3/2}$: $y = \dfrac{1{,}280}{x^{3/2}} = 1{,}280x^{-3/2}$ (với $x > 0$).
5. Đây là đường cong giảm dần (càng nhiều hàng 1 thì cần càng ít hàng 2 để giữ nguyên mức hài lòng), đi qua $(16, 20)$.

**Lỗi dễ mắc:**
- Tính $16^{3/2} = 16 \cdot 1.5 = 24$ (sai; đúng là 64).
- Viết $y = 1{,}280x^{3/2}$ (quên đổi dấu số mũ khi chuyển $x^{3/2}$ xuống mẫu).
:::

![Đường bàng quan qua (16, 20)](../hinh/b10-bang-quan.png)

*Nhìn vào đâu: đường xanh là mọi giỏ hàng có lợi ích bằng $1{,}280$, đi qua chấm $(16, 20)$. Các đường nét đứt là mức lợi ích khác: càng xa gốc tọa độ, lợi ích càng cao.*
::::

:::: cau Câu 84 · Ví dụ 6, Bài 10 · 📖 Ví dụ bài giảng
Khi sử dụng $x$ lao động lành nghề và $y$ lao động giản đơn, một nhà máy sản xuất được $Q(x, y) = 3x + 2y$ đơn vị sản phẩm mỗi ngày. Hiện tại, nhà máy sử dụng 10 lao động lành nghề và 20 lao động giản đơn.
- a) Xác định mức sản lượng hàng ngày hiện tại của nhà máy.
- b) Tìm một phương trình thể hiện mối liên hệ giữa $x$ và $y$ khi nhà máy duy trì sản lượng hàng ngày ở mức hiện tại.
- c) Ta nên thay đổi lượng lao động giản đơn $y$ như thế nào để duy trì mức sản lượng hiện tại khi số lao động lành nghề $x$ tăng thêm 2 lao động?

::: giai
**Kết quả:** a) 70 đơn vị; b) $3x + 2y = 70$; c) giảm 3 lao động giản đơn.

**Cách giải từng bước:**

a) $Q(10, 20) = 3 \cdot 10 + 2 \cdot 20 = 30 + 40 = 70$ đơn vị sản phẩm mỗi ngày.

b) Giữ sản lượng bằng 70 nghĩa là $(x, y)$ nằm trên đường đẳng lượng $Q(x, y) = 70$: $3x + 2y = 70$.

c)
1. $x$ mới $= 10 + 2 = 12$.
2. Thay vào đường đẳng lượng: $3 \cdot 12 + 2y = 70 \Rightarrow 36 + 2y = 70$.
3. Chuyển vế: $2y = 70 - 36 = 34 \Rightarrow y = 17$.
4. Thay đổi của $y$: $17 - 20 = -3$.
5. Kết luận: nhà máy cần **giảm 3 lao động giản đơn**.

**Lỗi dễ mắc:**
- Trả lời "$y = 17$". Đề hỏi **thay đổi** như thế nào, phải nói "giảm 3".
- Thay $x = 2$ thay vì $x = 10 + 2 = 12$.
:::

![Đường đẳng lượng 3x + 2y = 70](../hinh/b10-dang-luong.png)

*Nhìn vào đâu: đường xanh gồm mọi cách thuê lao động cho đúng 70 sản phẩm. Từ điểm hiện tại $(10, 20)$, đi sang phải 2 (thêm lao động lành nghề) thì phải đi xuống 3 (bớt lao động giản đơn) để vẫn ở trên đường xanh, tới $(12, 17)$.*
::::

### Lỗi hay gặp

- Nghĩ rằng tăng gấp đôi mọi đầu vào thì sản lượng luôn gấp đôi: chỉ đúng khi **tổng các số mũ bằng 1**. Tổng số mũ là $s$ thì sản lượng gấp $2^{s}$ lần.
- Đảo số mũ giữa $K$ và $L$ khi thay số.
- Đường bàng quan (đường đẳng lượng) qua giỏ hiện tại: tính $U_0$ (hay $Q_0$) tại giỏ đó rồi đặt $U(x, y) = U_0$; hàm tuyến tính thì đổi 1 đơn vị $x$ phải bù theo tỉ lệ hệ số.

::: luyen Luyện thêm dạng 10.2 (bài biên soạn)
**Câu L-10.2.1.** Hàm sản xuất $Q = 40K^{1/3}L^{2/3}$. Sản lượng khi $K = 27$, $L = 64$ là:

- A. $1440$
- B. $1920$
- C. $5120$
- D. $3840$

**Đáp án:** B.

1. $27^{1/3} = 3$.
2. $64^{2/3} = \left(\sqrt[3]{64}\right)^2 = 4^2 = 16$.
3. $Q = 40 \cdot 3 \cdot 16 = 1920$.

Nhiễu: A đảo số mũ ($27^{2/3} \cdot 64^{1/3} = 9 \cdot 4$); C coi $64^{2/3} = 64 \cdot \frac{2}{3}$; D là sản lượng khi gấp đôi cả $K$ và $L$.

**Câu L-10.2.2.** Sản lượng $Q = 5K^{0{,}5}L^{0{,}7}$. Nếu cả $K$ và $L$ đều tăng gấp đôi thì sản lượng:

- A. tăng gấp đôi
- B. tăng gấp 4 lần
- C. tăng khoảng $1{,}27$ lần
- D. tăng khoảng $2{,}30$ lần

**Đáp án:** D.

1. $Q(2K, 2L) = 5(2K)^{0{,}5}(2L)^{0{,}7} = 5 \cdot 2^{0{,}5}K^{0{,}5} \cdot 2^{0{,}7}L^{0{,}7}$.
2. Gom: $= 2^{0{,}5 + 0{,}7} \cdot 5K^{0{,}5}L^{0{,}7} = 2^{1{,}2} \cdot Q(K, L)$.
3. $2^{1{,}2} \approx 2{,}30$: sản lượng tăng khoảng $2{,}30$ lần.

Nhiễu: A chỉ đúng khi tổng số mũ bằng 1; C nhân hai số mũ ($2^{0{,}5 \cdot 0{,}7} = 2^{0{,}35}$); B coi mỗi đầu vào đóng góp gấp đôi rồi nhân lại.
:::

## Dạng 10.3.a. Đạo hàm riêng cấp 1 (thuộc chủ đề 10.3)

::: kien_thuc
**Ý tưởng:** hàm $f(x, y)$ có hai biến. Muốn biết $f$ thay đổi thế nào khi **chỉ** $x$ thay đổi, ta **giữ $y$ đứng yên** (coi $y$ như một con số cố định, ví dụ như số 5), rồi đạo hàm theo $x$ như hàm một biến. Kết quả gọi là **đạo hàm riêng theo $x$**, ký hiệu $f'_x$, $f_x$ hoặc $\dfrac{\partial f}{\partial x}$ (chữ $\partial$ đọc là "đạo hàm riêng").

Tương tự, **đạo hàm riêng theo $y$** ($f'_y$): giữ $x$ cố định, đạo hàm theo $y$.

**Ôn quy tắc đạo hàm một biến (Bài 2) cần dùng:**
- Hằng số có đạo hàm bằng 0: $(7)' = 0$.
- Lũy thừa: $(x^n)' = n x^{n-1}$ (hạ số mũ xuống làm hệ số, rồi bớt số mũ đi 1). Ví dụ $(x^2)' = 2x$, $(x^{0.8})' = 0.8x^{0.8 - 1} = 0.8x^{-0.2}$.
- Hệ số đứng trước giữ nguyên: $(5x^2)' = 5 \cdot 2x = 10x$.
- Đạo hàm của $x$ là 1: $(x)' = 1$, $(-2x)' = -2$.

**Ví dụ nhỏ:** $f(x, y) = x^2 y$.
- Theo $x$ ($y$ là hằng số, như hệ số đứng trước): $f'_x = y \cdot 2x = 2xy$.
- Theo $y$ ($x^2$ là hằng số, đứng trước $y$): $f'_y = x^2 \cdot 1 = x^2$.

**Số hạng chỉ chứa biến kia có đạo hàm bằng 0.** Ví dụ khi tính $f'_y$ của $x^3 + y$: $x^3$ là hằng số nên đạo hàm bằng 0, chỉ còn $(y)' = 1$.

**Mẹo thay số với mũ thập phân (đề thật):** tại điểm $(2, 2)$ thì $x = y$, nên $x^{a} y^{-a} = \left(\dfrac{x}{y}\right)^{a} = 1^{a} = 1$. Ví dụ $2^{0.8} \cdot 2^{-0.8} = 2^{0.8 - 0.8} = 2^0 = 1$.
:::

::: cong_thuc

$$
f'_x = \frac{\partial f}{\partial x}: \ \text{đạo hàm theo } x, \text{ coi } y \text{ là hằng số}
$$

$$
f'_y = \frac{\partial f}{\partial y}: \ \text{đạo hàm theo } y, \text{ coi } x \text{ là hằng số}
$$

$$
\frac{\partial}{\partial x}\left(A x^{\alpha} y^{\beta}\right) = \alpha A x^{\alpha - 1} y^{\beta}, \qquad \frac{\partial}{\partial y}\left(A x^{\alpha} y^{\beta}\right) = \beta A x^{\alpha} y^{\beta - 1}
$$

Dạng Cobb-Douglas: hạ số mũ của biến đang đạo hàm xuống nhân với hệ số, bớt số mũ đó đi 1, biến kia giữ nguyên.

$$
\left(a^x\right)' = a^x \ln a, \qquad \left(\frac{c}{x}\right)' = -\frac{c}{x^2}
$$

Hàm mũ (biến nằm ở số mũ) và hàm $\dfrac{1}{x}$, dùng trong Ví dụ 7.
:::

::: nhan_dien
- **Từ khóa:** "đạo hàm riêng", $f'_x$, $f'_y$, $f_x$, $f_y$, $\dfrac{\partial f}{\partial x}$, "tại điểm".
- **Đề yêu cầu:** một con số (giá trị đạo hàm riêng tại điểm) hoặc công thức.
- **Các bước:**
  1. Xác định đạo hàm theo biến nào. Biến còn lại coi như một con số.
  2. Đạo hàm **từng số hạng** một. Số hạng không chứa biến đang đạo hàm thì bằng 0.
  3. Viết công thức đạo hàm riêng đầy đủ.
  4. Thay điểm $(x_0, y_0)$, đúng thứ tự.
  5. Kiểm tra lại các số hạng đơn lẻ như $+y$, $-2x$ (đạo hàm là $+1$, $-2$): đề thật luôn gài bẫy ở đây.
:::

::: vi_du
**Ví dụ 1 (tài liệu biên soạn).** $f(x, y) = 3x^2 + 5xy - y^3$. Tính $f'_x$ và $f'_y$ tại $(1, 2)$.

Theo $x$ ($y$ là hằng số): $(3x^2)' = 6x$; $(5xy)' = 5y$; $(-y^3)' = 0$. Vậy $f'_x = 6x + 5y$, và $f'_x(1, 2) = 6 + 10 = 16$.

Theo $y$ ($x$ là hằng số): $(3x^2)' = 0$; $(5xy)' = 5x$; $(-y^3)' = -3y^2$. Vậy $f'_y = 5x - 3y^2$, và $f'_y(1, 2) = 5 - 12 = -7$.

**Ví dụ 2 (tài liệu biên soạn, giống đề thật).** $f(x, y) = 4x^{0.5}y^{0.5} + 3y$. Tính $f'_y(1, 1)$.

$x$ là hằng số: $4x^{0.5}$ là hệ số; $(y^{0.5})' = 0.5y^{-0.5}$; $(3y)' = 3$.

$f'_y = 4x^{0.5} \cdot 0.5y^{-0.5} + 3 = 2x^{0.5}y^{-0.5} + 3$. Tại $(1, 1)$: $f'_y = 2 \cdot 1 \cdot 1 + 3 = 5$.
:::

![Đạo hàm riêng là độ dốc của lát cắt](../hinh/b10-lat-cat-dao-ham-rieng.png)

*Nhìn vào đâu: hình vẽ cho hàm của câu 298 bên dưới, $f = 2x^{0.8}y^{0.2} + y$. Cắt mặt cong bằng mặt phẳng $x = 2$ được đường đỏ (chỉ $y$ thay đổi); độ dốc của nó tại điểm $(2, 2)$ là $f'_y(2, 2) = 1.4$. Cắt bằng mặt phẳng $y = 2$ được đường xanh lá; độ dốc là $f'_x(2, 2) = 1.6$. Đạo hàm riêng chính là độ dốc theo từng hướng.*

### Giải toàn bộ câu ngân hàng thuộc dạng 10.3.a (7 câu)

:::: cau Câu 85 · Ví dụ 7, Bài 10 · 📖 Ví dụ bài giảng
Tính các đạo hàm riêng của hàm $z = f(x, y)$.
- a) $f(x, y) = x^2 + 2xy^2 + \dfrac{2y}{3x}$
- b) $f(x, y) = y^x$

::: giai
**Kết quả:** a) $f_x = 2x + 2y^2 - \dfrac{2y}{3x^2}$, $f_y = 4xy + \dfrac{2}{3x}$; b) $\dfrac{\partial z}{\partial x} = y^x \ln y$, $\dfrac{\partial z}{\partial y} = x y^{x-1}$.

**Cách giải từng bước:**

a) Theo $x$ ($y$ là hằng số), từng số hạng:
1. $(x^2)'_x = 2x$.
2. $(2xy^2)'_x$: $2y^2$ là hệ số, $(x)' = 1$, nên bằng $2y^2$.
3. $\left(\dfrac{2y}{3x}\right)'_x$: viết thành $\dfrac{2y}{3} \cdot x^{-1}$. Đạo hàm $x^{-1}$ là $-1 \cdot x^{-2} = -\dfrac{1}{x^2}$. Nên bằng $\dfrac{2y}{3} \cdot \left(-\dfrac{1}{x^2}\right) = -\dfrac{2y}{3x^2}$.
4. Cộng lại: $f_x = 2x + 2y^2 - \dfrac{2y}{3x^2}$.

Theo $y$ ($x$ là hằng số):
1. $(x^2)'_y = 0$ (không chứa $y$).
2. $(2xy^2)'_y$: $2x$ là hệ số, $(y^2)' = 2y$, nên bằng $2x \cdot 2y = 4xy$.
3. $\left(\dfrac{2y}{3x}\right)'_y$: viết thành $\dfrac{2}{3x} \cdot y$, đạo hàm bằng $\dfrac{2}{3x}$.
4. Cộng lại: $f_y = 4xy + \dfrac{2}{3x}$.

b) $z = y^x$.
1. Theo $x$ ($y$ là hằng số): biến $x$ nằm ở **số mũ**, đây là hàm mũ cơ số $y$. Dùng $(a^x)' = a^x \ln a$: $\dfrac{\partial z}{\partial x} = y^x \ln y$.
2. Theo $y$ ($x$ là hằng số): biến $y$ nằm ở **cơ số**, đây là hàm lũy thừa số mũ $x$. Dùng $(y^n)' = n y^{n-1}$: $\dfrac{\partial z}{\partial y} = x y^{x - 1}$.

**Lỗi dễ mắc:**
- Quên $x^2$ có đạo hàm theo $y$ bằng 0.
- Đảo hai công thức ở câu b.
- Viết $\left(\dfrac{2y}{3x}\right)'_x = \dfrac{2y}{3}$ (quên $x$ nằm dưới mẫu).
:::
::::

:::: cau Câu 215 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Cho hàm số $f(x, y) = x^2 + 4xy + y^2 - y$. Khi đó $f_y(-1, 1)$ bằng:

::: pa
- A. $-5$
- B. $-3$
- C. $2$
- D. $1$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Đạo hàm theo $y$, coi $x$ là hằng số, từng số hạng:
   - $(x^2)'_y = 0$.
   - $(4xy)'_y = 4x$ ($4x$ là hệ số của $y$).
   - $(y^2)'_y = 2y$.
   - $(-y)'_y = -1$.
2. $f_y = 4x + 2y - 1$.
3. Thay $x = -1$, $y = 1$: $f_y(-1, 1) = 4 \cdot (-1) + 2 \cdot 1 - 1 = -4 + 2 - 1 = -3$.

**Vì sao các phương án khác sai:**
- A. $-5 = 4 \cdot (-1) - 1$: quên số hạng $2y$.
- C. $2$ là $f_x(-1, 1)$: $f_x = 2x + 4y = -2 + 4 = 2$. Đạo hàm nhầm biến.
- D. $1 = 2 \cdot 1 - 1$: quên số hạng $4x$ (coi $4xy$ có đạo hàm theo $y$ bằng 0).

**Lỗi dễ mắc:** quên đạo hàm của $-y$ là $-1$; thay nhầm $x = 1$, $y = -1$.
:::
::::

:::: cau Câu 291 · Hệ thống — LTTN tổng hợp lần 5 · 🖥️ Hệ thống
Cho hàm số $f(x, y) = x^3 + 4xy + y^2 - y$. Khi đó $f_y(-1, 1)$ bằng:

::: pa
- A. $-5$
- B. $-3$
- C. $2$
- D. $1$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Hàm này khác câu 215 ở số hạng $x^3$ (thay cho $x^2$). Khi đạo hàm theo $y$, $x^3$ là hằng số nên đạo hàm bằng 0: kết quả không đổi.
2. $f_y = 0 + 4x + 2y - 1 = 4x + 2y - 1$.
3. $f_y(-1, 1) = 4 \cdot (-1) + 2 \cdot 1 - 1 = -4 + 2 - 1 = -3$.

**Vì sao các phương án khác sai:**
- A. $-5$: quên số hạng $2y$.
- C. $2$: không ra từ $f_y$. (Với hàm này $f_x = 3x^2 + 4y$, $f_x(-1, 1) = 3 + 4 = 7$, cũng không phải 2; phương án này được chép từ câu 215.)
- D. $1$: quên số hạng $4x$.

**Lỗi dễ mắc:** thấy $x^3$ thì tưởng phải đạo hàm thành $3x^2$. Đang tính $f_y$ thì mọi số hạng chỉ chứa $x$ đều bằng 0.
:::
::::

:::: cau Câu 251 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Cho hàm $f(x, y) = x^2 + 3xy + 2y^2 - x$. Khi đó $f_y(1, -1)$ bằng:

::: pa
- A. $-1$
- B. $3$
- C. $-5$
- D. $1$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. Theo $y$ ($x$ là hằng số): $(x^2)'_y = 0$; $(3xy)'_y = 3x$; $(2y^2)'_y = 2 \cdot 2y = 4y$; $(-x)'_y = 0$.
2. $f_y = 3x + 4y$.
3. Thay $x = 1$, $y = -1$: $f_y(1, -1) = 3 \cdot 1 + 4 \cdot (-1) = 3 - 4 = -1$.

**Vì sao các phương án khác sai:**
- B. $3 = 3 \cdot 1$: quên số hạng $4y$.
- C. $-5 = 3 - 8$: nhân hệ số hai lần, viết $(2y^2)' = 8y$.
- D. $1 = 3 - 2$: viết $(2y^2)' = 2y$ (quên nhân số mũ 2).

**Lỗi dễ mắc:** nhầm sang $f_x = 2x + 3y - 1$ (tại $(1, -1)$ được $-2$); quên dấu âm của $y = -1$.
:::
::::

:::: cau Câu 298 · Đề thi thật 29/11/2026 — mã 26723 câu 3 · ⭐ ĐỀ THẬT
Cho hàm số $f(x,y) = 2x^{0.8} \cdot y^{0.2} + y$. Giá trị đạo hàm riêng $f'_y(2, 2)$ bằng:

::: pa
- A. 0.8
- B. 1.2
- C. 1.4
- D. 1.6
:::

::: giai
**Đáp án: C** (khớp đáp án tham khảo của trung tâm luyện thi, chưa phải đáp án chính thức của trường).

**Cách giải từng bước:**
1. Đạo hàm theo $y$, coi $x$ là hằng số. Số hạng thứ nhất $2x^{0.8} \cdot y^{0.2}$: phần $2x^{0.8}$ là hệ số.
2. $(y^{0.2})' = 0.2y^{0.2 - 1} = 0.2y^{-0.8}$.
3. Nên $\left(2x^{0.8}y^{0.2}\right)'_y = 2x^{0.8} \cdot 0.2y^{-0.8} = 0.4x^{0.8}y^{-0.8}$.
4. Số hạng thứ hai: $(y)'_y = 1$.
5. $f'_y = 0.4x^{0.8}y^{-0.8} + 1$.
6. Thay $x = 2$, $y = 2$: $2^{0.8} \cdot 2^{-0.8} = 2^{0} = 1$. Nên $f'_y(2, 2) = 0.4 \cdot 1 + 1 = 1.4$.

**Vì sao các phương án khác sai:**
- A. $0.8$: lấy nhầm số mũ $0.8$ của $x$ (hoặc nhân $0.4$ thêm một lần 2).
- B. $1.2 = 0.2 + 1$: quên nhân hệ số 2 phía trước.
- D. $1.6$ là $f'_x(2, 2)$: $f'_x = 2 \cdot 0.8x^{-0.2}y^{0.2} = 1.6$ tại $(2, 2)$. Đạo hàm nhầm biến.

**Lỗi dễ mắc:** quên đạo hàm của số hạng $+y$ là 1 (ra $0.4$, không có trong phương án: dấu hiệu bạn đã sót).
:::
::::

:::: cau Câu 308 · Đề thi thật 29/11/2026 — mã 26724 câu 3 · ⭐ ĐỀ THẬT
Cho hàm số $f(x,y) = 3x^{0.6} \cdot y^{0.4} - y$. Giá trị đạo hàm riêng $f'_y(2, 2)$ bằng:

::: pa
- A. 0.6
- B. 1.4
- C. 0.2
- D. 1.2
:::

::: giai
**Đáp án: C** (khớp đáp án tham khảo của trung tâm luyện thi, chưa phải đáp án chính thức của trường).

**Cách giải từng bước:**
1. Theo $y$, $x$ là hằng số: $3x^{0.6}$ là hệ số; $(y^{0.4})' = 0.4y^{-0.6}$.
2. $\left(3x^{0.6}y^{0.4}\right)'_y = 3 \cdot 0.4 \cdot x^{0.6}y^{-0.6} = 1.2x^{0.6}y^{-0.6}$.
3. $(-y)'_y = -1$.
4. $f'_y = 1.2x^{0.6}y^{-0.6} - 1$.
5. Tại $(2, 2)$: $2^{0.6} \cdot 2^{-0.6} = 1$, nên $f'_y(2, 2) = 1.2 - 1 = 0.2$.

**Vì sao các phương án khác sai:**
- A. $0.6$: lấy nhầm số mũ của $x$, không ra từ phép tính đúng.
- B. $1.4 = 0.4 + 1$: quên hệ số 3 và lại cộng 1 thay vì trừ 1.
- D. $1.2$: quên đạo hàm của $-y$ là $-1$.

**Lỗi dễ mắc:** bỏ sót số hạng $-y$. Đây là bẫy chính của câu này, D là phương án dành cho người quên.
:::
::::

:::: cau Câu 321 · Đề thi thật 12/12/2026 — mã 26723 câu 3 · ⭐ ĐỀ THẬT
Cho hàm số $f(x,y) = 2x^{0.6} \cdot y^{0.4} - 2x$. Giá trị đạo hàm riêng $f'_x(2, 2)$ bằng:

::: pa
- A. $-0.8$
- B. 1.6
- C. $-0.4$
- D. 1.2
:::

::: giai
**Đáp án: A** (khớp đáp án tham khảo của trung tâm luyện thi, chưa phải đáp án chính thức của trường).

**Cách giải từng bước:**
1. Lần này đạo hàm theo **$x$**, coi $y$ là hằng số: $2y^{0.4}$ là hệ số; $(x^{0.6})' = 0.6x^{-0.4}$.
2. $\left(2x^{0.6}y^{0.4}\right)'_x = 2 \cdot 0.6 \cdot x^{-0.4}y^{0.4} = 1.2x^{-0.4}y^{0.4}$.
3. $(-2x)'_x = -2$.
4. $f'_x = 1.2x^{-0.4}y^{0.4} - 2$.
5. Tại $(2, 2)$: $2^{-0.4} \cdot 2^{0.4} = 1$, nên $f'_x(2, 2) = 1.2 - 2 = -0.8$.

**Vì sao các phương án khác sai:**
- B. $1.6$: không ra từ phép tính đúng (dương, tức là đã bỏ sót số hạng $-2$ và nhân sai hệ số).
- C. $-0.4$: không ra từ phép tính đúng; có thể do dùng nhầm hệ số $0.8 = 2 \cdot 0.4$ của $f'_y$ rồi trừ thêm.
- D. $1.2$: quên đạo hàm của $-2x$ là $-2$.

**Lỗi dễ mắc:** đề 29/11 hỏi $f'_y$, đề 12/12 hỏi $f'_x$. Đọc kỹ biến được hỏi trước khi đạo hàm.
:::
::::

### Lỗi hay gặp

- Không coi biến còn lại là hằng số: khi tính $f_y$, mọi số hạng chỉ chứa $x$ có đạo hàm bằng 0, còn $3xy$ cho $3x$.
- Đọc nhầm đề hỏi $f_x$ hay $f_y$ (đề thật ngày 29 tháng 11 hỏi $f'_y$, ngày 12 tháng 12 hỏi $f'_x$).
- Mũ thập phân: hạ số mũ xuống nhân với hệ số rồi trừ 1 ($x^{0{,}5} \to 0{,}5x^{-0{,}5}$); quên số hạng bậc nhất như $-x$ (đạo hàm là $-1$).

::: luyen Luyện thêm dạng 10.3.a (bài biên soạn)
**Câu L-10.3.a.1.** Cho $f(x, y) = x^2 + 3xy - 2y^2 + y$. Giá trị $f_y(2, 1)$ là:

- A. $7$
- B. $2$
- C. $5$
- D. $3$

**Đáp án:** D.

1. Coi $x$ là hằng số: $f_y = 0 + 3x - 4y + 1$.
2. Thay $x = 2$, $y = 1$: $f_y(2, 1) = 6 - 4 + 1$.
3. $f_y(2, 1) = 3$.

Nhiễu: A là $f_x(2, 1) = 2x + 3y = 7$ (đạo hàm nhầm biến); B quên đạo hàm của $+y$ là 1; C đạo hàm $-2y^2$ thành $-2y$.

**Câu L-10.3.a.2.** Cho $f(x, y) = 4x^{0{,}5}y^{0{,}5} - x$. Giá trị $f_x(4, 9)$ là:

- A. $3$
- B. $2$
- C. $1{,}33$
- D. $5$

**Đáp án:** B.

1. $f_x = 4 \cdot 0{,}5\,x^{-0{,}5}y^{0{,}5} - 1 = 2x^{-0{,}5}y^{0{,}5} - 1 = \dfrac{2\sqrt{y}}{\sqrt{x}} - 1$.
2. Thay $x = 4$, $y = 9$: $\dfrac{2 \cdot 3}{2} - 1 = 3 - 1$.
3. $f_x(4, 9) = 2$.

Nhiễu: A quên số hạng $-1$; C là $f_y(4, 9) = \frac{2\sqrt{x}}{\sqrt{y}} = \frac{4}{3}$; D quên nhân $0{,}5$ ($6 - 1$).
:::

## Dạng 10.3.b. Đạo hàm riêng cấp 2 (thuộc chủ đề 10.3)

::: kien_thuc
Sau khi có $f_x$ và $f_y$ (hai hàm hai biến mới), ta lại đạo hàm riêng mỗi hàm theo $x$ và theo $y$. Được **bốn** đạo hàm riêng cấp hai:

- $f_{xx}$: lấy $f_x$ đạo hàm tiếp theo $x$.
- $f_{xy}$: lấy $f_x$ đạo hàm tiếp theo $y$.
- $f_{yx}$: lấy $f_y$ đạo hàm tiếp theo $x$.
- $f_{yy}$: lấy $f_y$ đạo hàm tiếp theo $y$.

**Cách đọc chỉ số:** đọc từ trái sang phải. Chữ đầu là biến đạo hàm **trước**, chữ sau là biến đạo hàm **sau**. Ví dụ $f_{yx}$: đạo hàm theo $y$ trước (được $f_y$), rồi theo $x$.

Ví dụ nhỏ: $f = x^2 y^3$. $f_x = 2xy^3$, $f_y = 3x^2y^2$. Rồi $f_{xx} = 2y^3$, $f_{xy} = 6xy^2$, $f_{yx} = 6xy^2$, $f_{yy} = 6x^2 y$.

Với các hàm thường gặp, **hai đạo hàm hỗn hợp bằng nhau** ($f_{xy} = f_{yx}$). Dùng điều này để tự kiểm tra (bổ sung, bài giảng không nêu định lý).
:::

::: cong_thuc

$$
f_{xx} = \left(f_{x}\right)_{x}, \qquad f_{xy} = \left(f_{x}\right)_{y}, \qquad f_{yx} = \left(f_{y}\right)_{x}, \qquad f_{yy} = \left(f_{y}\right)_{y}
$$

Luôn tính cấp 1 trước, rồi mới tính cấp 2. Đạo hàm cấp hai của $x^{n}$: $(x^n)'' = n(n - 1)x^{n-2}$.
:::

::: nhan_dien
- **Từ khóa:** "đạo hàm riêng cấp hai", $f_{xx}$, $f_{xy}$, $f_{yx}$, $f_{yy}$, "hỗn hợp".
- **Các bước:**
  1. Tính $f_x$ (hoặc $f_y$) tùy chữ đầu của chỉ số.
  2. Đạo hàm tiếp theo chữ thứ hai của chỉ số.
  3. Thay điểm, tính số.
  4. Nếu đề hỏi tổng (ví dụ $f_{xx} + f_{yy}$) thì tính riêng từng cái rồi cộng.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** $f(x, y) = x^2y + 3y^2$. Tính $f_{xy}(1, 2)$ và $f_{yy}(1, 2)$.

$f_x = 2xy$ (vì $3y^2$ là hằng số theo $x$). $f_{xy} = (2xy)'_y = 2x$. Tại $(1, 2)$: $f_{xy} = 2$.

$f_y = x^2 + 6y$. $f_{yy} = (x^2 + 6y)'_y = 6$. Tại $(1, 2)$: $f_{yy} = 6$.

Kiểm tra: $f_{yx} = (x^2 + 6y)'_x = 2x$, bằng $f_{xy}$. Đúng.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.3.b (4 câu)

:::: cau Câu 193 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Đạo hàm riêng cấp hai hỗn hợp $f_{yx}(x, y)$ của hàm hai biến $f(x, y)$ là:

::: pa
- A. đạo hàm riêng theo $x$ của $f_x$.
- B. đạo hàm riêng theo $y$ của $f_x$.
- C. đạo hàm riêng theo $x$ của $f_y$.
- D. đạo hàm riêng theo $y$ của $f_y$.
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. $f_{yx} = \left(f_y\right)_x$: chữ đầu $y$ là đạo hàm trước, được $f_y$.
2. Chữ sau $x$: lấy $f_y$ đạo hàm tiếp theo $x$.
3. Vậy $f_{yx}$ là đạo hàm riêng theo $x$ của $f_y$.

**Vì sao các phương án khác sai:**
- A. Đạo hàm theo $x$ của $f_x$ là $f_{xx}$.
- B. Đạo hàm theo $y$ của $f_x$ là $f_{xy}$ (thứ tự ngược).
- D. Đạo hàm theo $y$ của $f_y$ là $f_{yy}$.

**Lỗi dễ mắc:** nhầm thứ tự, chọn B. Với chỉ số dưới, đọc từ trái sang phải: chữ nằm sát $f$ là đạo hàm trước.
:::
::::

:::: cau Câu 88 · Ví dụ 10, Bài 10 · 📖 Ví dụ bài giảng
Tính các đạo hàm riêng cấp hai của hàm: $f(x, y) = x^3 - 4xy^2 + 2y^3$

::: giai
**Kết quả:** $f_{xx} = 6x$, $f_{xy} = -8y$, $f_{yx} = -8y$, $f_{yy} = -8x + 12y$.

**Cách giải từng bước:**
1. Cấp 1 theo $x$ ($y$ là hằng số): $(x^3)' = 3x^2$; $(-4xy^2)' = -4y^2$; $(2y^3)' = 0$. Vậy $f_x = 3x^2 - 4y^2$.
2. Cấp 1 theo $y$ ($x$ là hằng số): $(x^3)' = 0$; $(-4xy^2)' = -4x \cdot 2y = -8xy$; $(2y^3)' = 2 \cdot 3y^2 = 6y^2$. Vậy $f_y = -8xy + 6y^2$.
3. $f_{xx} = (3x^2 - 4y^2)'_x = 6x$.
4. $f_{xy} = (3x^2 - 4y^2)'_y = -8y$.
5. $f_{yx} = (-8xy + 6y^2)'_x = -8y$.
6. $f_{yy} = (-8xy + 6y^2)'_y = -8x + 12y$.
7. Kiểm tra: $f_{xy} = f_{yx} = -8y$. Khớp.

**Lỗi dễ mắc:**
- Đạo hàm $-4xy^2$ theo $y$ ra $-4y^2$ (sai; đúng là $-8xy$).
- Tính $f_{yy}$ quên số hạng $-8x$.
:::
::::

:::: cau Câu 259 · Đề mẫu 3 — Từ xa · 📘 ĐỀ MẪU
Cho hàm hai biến $f(x, y) = x^2y - 5xy + 3y^2 - 2x$. Khi đó $f_{xy}(2, 1)$ bằng:

::: pa
- A. 9
- B. $-1$
- C. 4
- D. 0
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $f_x$ ($y$ là hằng số): $(x^2y)' = 2xy$; $(-5xy)' = -5y$; $(3y^2)' = 0$; $(-2x)' = -2$. Vậy $f_x = 2xy - 5y - 2$.
2. $f_{xy} = (2xy - 5y - 2)'_y = 2x - 5$.
3. Thay $x = 2$ ($f_{xy}$ không còn $y$): $f_{xy}(2, 1) = 2 \cdot 2 - 5 = 4 - 5 = -1$.

**Vì sao các phương án khác sai:**
- A. $9 = 2 \cdot 2 + 5$: sai dấu của số hạng $-5xy$.
- C. $4 = 2 \cdot 2$: quên số hạng $-5$.
- D. $0$: không ra từ phép tính đúng (có thể do nghĩ "đạo hàm hai lần thì mất hết").

**Lỗi dễ mắc:** thấy $f_{xy}$ không chứa $y$ thì lúng túng. Không sao, chỉ cần thay $x = 2$.
:::
::::

:::: cau Câu 168 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Cho hàm số $f(x,y) = 72x^{2/3}y^{1/2}$. Khi đó $f_{xx}(8,4) + f_{yy}(8,4) =$

::: pa
- A. $-2$
- B. $-11$
- C. $-9$
- D. 12
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

Tính $f_{xx}$:
1. $f_x = 72 \cdot \dfrac{2}{3}x^{2/3 - 1}y^{1/2} = 48x^{-1/3}y^{1/2}$.
2. $f_{xx} = 48 \cdot \left(-\dfrac{1}{3}\right)x^{-1/3 - 1}y^{1/2} = -16x^{-4/3}y^{1/2}$.
3. Tại $(8, 4)$: $8^{1/3} = 2$ nên $8^{-4/3} = \dfrac{1}{2^4} = \dfrac{1}{16}$; $4^{1/2} = 2$.
4. $f_{xx}(8, 4) = -16 \cdot \dfrac{1}{16} \cdot 2 = -2$.

Tính $f_{yy}$:
1. $f_y = 72 \cdot \dfrac{1}{2}x^{2/3}y^{-1/2} = 36x^{2/3}y^{-1/2}$.
2. $f_{yy} = 36 \cdot \left(-\dfrac{1}{2}\right)x^{2/3}y^{-3/2} = -18x^{2/3}y^{-3/2}$.
3. Tại $(8, 4)$: $8^{2/3} = 2^2 = 4$; $4^{-3/2} = \dfrac{1}{\left(\sqrt{4}\right)^3} = \dfrac{1}{8}$.
4. $f_{yy}(8, 4) = -18 \cdot 4 \cdot \dfrac{1}{8} = -9$.

Cộng: $f_{xx} + f_{yy} = -2 + (-9) = -11$.

**Vì sao các phương án khác sai:**
- A. $-2$ chỉ là $f_{xx}(8, 4)$, quên cộng $f_{yy}$.
- C. $-9$ chỉ là $f_{yy}(8, 4)$, quên cộng $f_{xx}$.
- D. $12$: số dương, sai dấu. Đạo hàm cấp hai của $x^{2/3}$ và $y^{1/2}$ đều âm vì số mũ mới $\dfrac{2}{3} - 1$ và $\dfrac{1}{2} - 1$ là số âm.

**Lỗi dễ mắc:** trừ số mũ sai ($-\dfrac{1}{3} - 1 = -\dfrac{4}{3}$, không phải $-\dfrac{2}{3}$); tính $8^{-4/3}$ thành $-\dfrac{4}{3} \cdot 8$.
:::
::::

### Lỗi hay gặp

- Nhầm thứ tự: $f_{xy}$ là đạo hàm của $f_x$ theo $y$. Với các hàm trong bài, $f_{xy} = f_{yx}$ nên tính theo hai đường để tự kiểm tra.
- Thay số vào $f_x$ trước rồi mới đạo hàm tiếp: luôn ra 0, sai. Phải đạo hàm xong mới thay số.
- Đạo hàm lần hai quên nhân số mũ ($-4xy^2 \to -8xy$ theo $y$).

::: luyen Luyện thêm dạng 10.3.b (bài biên soạn)
**Câu L-10.3.b.1.** Cho $f(x, y) = x^3y - 4xy^2 + 2y$. Giá trị $f_{xy}(1, 2)$ là:

- A. $12$
- B. $-8$
- C. $-13$
- D. $-5$

**Đáp án:** C.

1. $f_x = 3x^2y - 4y^2$ (số hạng $2y$ không chứa $x$ nên mất).
2. Đạo hàm $f_x$ theo $y$: $f_{xy} = 3x^2 - 8y$.
3. $f_{xy}(1, 2) = 3 - 16 = -13$.

Nhiễu: A là $f_{xx}(1, 2) = 6xy$; B là $f_{yy}(1, 2) = -8x$; D đạo hàm $-4y^2$ thành $-4y$.
:::

## Dạng 10.4.a. Sản lượng cận biên (thuộc chủ đề 10.4)

::: kien_thuc
Ở Bài 3 bạn đã gặp "chi phí cận biên": đạo hàm cho biết **tăng thêm 1 đơn vị** đầu vào thì đầu ra tăng xấp xỉ bao nhiêu. Với hàm hai biến cũng vậy, nhưng chỉ cho **một** biến tăng, biến kia giữ nguyên.

Với hàm sản xuất $Q(K, L)$:
- $Q_K = \dfrac{\partial Q}{\partial K}$: **sản lượng cận biên của vốn** (viết tắt MPK). Xấp xỉ số sản phẩm tăng thêm khi vốn tăng 1 đơn vị, lao động giữ nguyên.
- $Q_L = \dfrac{\partial Q}{\partial L}$: **sản lượng cận biên của lao động** (MPL). Xấp xỉ số sản phẩm tăng thêm khi lao động tăng 1 đơn vị, vốn giữ nguyên.

**Ra quyết định:** muốn tăng sản lượng nhiều hơn thì tăng đầu vào có sản lượng cận biên **lớn hơn**.
:::

::: cong_thuc

$$
Q_K = \frac{\partial Q}{\partial K} \approx Q(K + 1, L) - Q(K, L), \qquad Q_L = \frac{\partial Q}{\partial L} \approx Q(K, L + 1) - Q(K, L)
$$

Với Cobb-Douglas $Q = AK^{\alpha}L^{\beta}$:

$$
Q_K = \alpha A K^{\alpha - 1}L^{\beta}, \qquad Q_L = \beta A K^{\alpha}L^{\beta - 1}
$$

Khi thay số, gom $K^{\alpha - 1}L^{\beta}$ với $\beta = 1 - \alpha$ thành $\left(\dfrac{L}{K}\right)^{1 - \alpha}$ cho dễ bấm máy.
:::

::: nhan_dien
- **Từ khóa:** "sản lượng cận biên của vốn / lao động", MPK, MPL, "nên tăng vốn hay lao động".
- **Các bước:**
  1. Tính $Q_K$, $Q_L$ dưới dạng công thức.
  2. Đổi đơn vị (vốn theo 1,000 đô la).
  3. Thay $K$, $L$ hiện tại, đúng vị trí (số của vốn vào $K$, số của lao động vào $L$).
  4. So sánh, kết luận.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** $Q = 10K^{0.5}L^{0.5}$, $K = 4$, $L = 16$. Tính $Q_K$, $Q_L$.

$Q_K = 10 \cdot 0.5 K^{-0.5}L^{0.5} = 5\sqrt{\dfrac{L}{K}} = 5\sqrt{\dfrac{16}{4}} = 5 \cdot 2 = 10$.

$Q_L = 10 \cdot 0.5 K^{0.5}L^{-0.5} = 5\sqrt{\dfrac{K}{L}} = 5\sqrt{\dfrac{4}{16}} = 5 \cdot 0.5 = 2.5$.

$Q_K$ lớn hơn, nên tăng vốn làm sản lượng tăng nhiều hơn.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.4.a (3 câu)

:::: cau Câu 172 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Giả sử sản lượng $Q$ của một nhà máy phụ thuộc vào lượng vốn đầu tư $K$ và quy mô của lực lượng lao động $L$. Khi đó sản lượng cận biên của lao động $Q_L(K,L)$ xấp xỉ bằng

::: pa
- A. sản lượng tăng thêm khi $K$ tăng 1 đơn vị còn $L$ giữ nguyên.
- B. sản lượng tăng thêm khi $K$ và $L$ cùng tăng 1 đơn vị.
- C. sản lượng giảm đi khi $K$ tăng 1 đơn vị còn $L$ giữ nguyên.
- D. sản lượng tăng thêm khi $L$ tăng 1 đơn vị còn $K$ giữ nguyên.
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. $Q_L = \dfrac{\partial Q}{\partial L}$: đạo hàm theo $L$, giữ $K$ cố định.
2. Ý nghĩa cận biên: xấp xỉ phần sản lượng tăng thêm khi $L$ tăng 1 đơn vị.
3. Phương án D nói đúng: $L$ tăng 1, $K$ giữ nguyên.

**Vì sao các phương án khác sai:**
- A. Đó là ý nghĩa của $Q_K$ (sản lượng cận biên của vốn).
- B. Cho cả hai biến cùng tăng: không còn là đạo hàm **riêng**.
- C. Vừa nói về $K$ (sai biến), vừa nói "giảm đi".

**Lỗi dễ mắc:** nhầm chỉ số $L$ với $K$. Nhớ: chỉ số dưới cho biết biến nào thay đổi.
:::
::::

:::: cau Câu 86 · Ví dụ 8, Bài 10 · 📖 Ví dụ bài giảng
Sản lượng hàng tháng tại một nhà máy được cho bởi hàm Cobb-Douglas $Q(K, L) = 50K^{0.4}L^{0.6}$, trong đó, $K$ là đầu tư vốn tính theo đơn vị 1,000 đô la và $L$ là quy mô lao động, tính theo số giờ lao động.
- a) Tìm sản lượng cận biên của vốn và sản lượng cận biên của lao động khi đầu tư vốn là 750,000 đô la và quy mô lao động sử dụng là 991 giờ.
- b) Nhà sản xuất nên tăng vốn hay lao động để sản lượng tăng nhiều hơn?

::: giai
**Kết quả:** a) $Q_K \approx 23.64$, $Q_L \approx 26.84$; b) nên tăng lao động.

**Cách giải từng bước:**

a)
1. $Q_K = 50 \cdot 0.4 K^{0.4 - 1}L^{0.6} = 20K^{-0.6}L^{0.6} = 20\left(\dfrac{L}{K}\right)^{0.6}$.
2. $Q_L = 50 \cdot 0.6 K^{0.4}L^{0.6 - 1} = 30K^{0.4}L^{-0.4} = 30\left(\dfrac{K}{L}\right)^{0.4}$.
3. Đổi đơn vị: $K = \dfrac{750{,}000}{1{,}000} = 750$; $L = 991$.
4. Bấm máy: $\left(\dfrac{991}{750}\right)^{0.6} \approx 1.18197$, nên $Q_K \approx 20 \cdot 1.18197 \approx 23.64$.
5. $\left(\dfrac{750}{991}\right)^{0.4} \approx 0.89453$, nên $Q_L \approx 30 \cdot 0.89453 \approx 26.84$.

b) $Q_L \approx 26.84$ lớn hơn $Q_K \approx 23.64$: thêm 1 giờ lao động cho thêm khoảng $26.84$ sản phẩm, thêm 1,000 đô la vốn chỉ cho thêm khoảng $23.64$. Vậy **tăng lao động** làm sản lượng tăng nhiều hơn.

**Lỗi dễ mắc:**
- Thay $K = 750{,}000$.
- Viết số mũ của $K$ trong $Q_K$ là $0.6$ thay vì $-0.6$.
- Gộp $K^{-0.6}L^{0.6}$ thành $\left(\dfrac{K}{L}\right)^{0.6}$ (đúng là $\left(\dfrac{L}{K}\right)^{0.6}$: số mũ âm thì xuống mẫu).
:::

![Lát cắt theo vốn và theo lao động](../hinh/b10-san-luong-can-bien.png)

*Nhìn vào đâu: bên trái giữ $L = 991$, cho $K$ thay đổi; bên phải giữ $K = 750$, cho $L$ thay đổi. Đường nét đứt đỏ là tiếp tuyến tại điểm hiện tại, độ dốc chính là sản lượng cận biên. Đường bên phải dốc hơn một chút ($26.84$ so với $23.64$).*
::::

:::: cau Câu 244 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Sản lượng hàng ngày của một nhà máy là $Q(K, L) = 5K^{0.4} \cdot L^{0.6}$ đơn vị sản phẩm, trong đó $K$ là số đơn vị vốn và $L$ là số đơn vị lao động được sử dụng mỗi ngày. Hiện tại, nhà máy sử dụng 16 đơn vị vốn và 81 đơn vị lao động. Khi đó, sản lượng cận biên của vốn (MPK) là:

::: pa
- A. 1.5
- B. 2.0
- C. 2.5
- D. 3.0
:::

::: giai
**Đáp án: A** (theo đáp án đề mẫu; xem hộp Chú ý bên dưới).

**Cách giải từng bước (cách làm đúng):**
1. $\text{MPK} = Q_K = 5 \cdot 0.4 K^{0.4 - 1}L^{0.6} = 2K^{-0.6}L^{0.6} = 2\left(\dfrac{L}{K}\right)^{0.6}$.
2. Thay $K = 16$, $L = 81$: $\dfrac{L}{K} = \dfrac{81}{16} = 5.0625$.
3. Bấm máy $5.0625^{0.6} \approx 2.646$, nên $\text{MPK} \approx 2 \cdot 2.646 \approx 5.29$.
4. Kết quả này không trùng phương án nào. Đáp án đề mẫu ghi A ($1.5$).

**Vì sao các phương án khác sai (theo đáp án đề mẫu):**
- B. $2.0$ đúng bằng hệ số $5 \cdot 0.4 = 2$: tính $Q_K$ xong nhưng quên nhân phần $\left(\dfrac{L}{K}\right)^{0.6}$.
- C, D. $2.5$ và $3.0$ không ra từ cách tính nào hợp lý.

**Lỗi dễ mắc:** đổi chỗ $K$ và $L$ khi thay số (16 là vốn, 81 là lao động). Đi thi gặp đúng câu này thì chọn theo đáp án đề mẫu A.
:::

::: chu_y
**Đáp án nguồn khác kết quả tự tính.** Đáp án đề mẫu: **A. 1.5**. Tự tính theo đúng hàm và số liệu đề cho: $\text{MPK} = 2 \cdot (81/16)^{0.6}$ hay $2\left(\dfrac{81}{16}\right)^{0.6} \approx 5.29$ (không có trong phương án). Nếu đổi vai trò ($K = 81$, $L = 16$) thì được $2\left(\dfrac{16}{81}\right)^{0.6} \approx 0.76$, cũng không ra $1.5$. Đáng chú ý $\left(\dfrac{81}{16}\right)^{1/4} = \dfrac{3}{2} = 1.5$, nên có thể đề gốc dùng số mũ khác khi soạn đáp án (phỏng đoán, chưa xác minh). Tài liệu giữ đáp án đề mẫu A.
:::
::::

### Lỗi hay gặp

- Nhầm $Q_K$ với $Q_L$: sản lượng cận biên của lao động là đạo hàm riêng theo $L$, giữ $K$ cố định.
- Quên nhân số mũ (0,5; 0,4…) khi đạo hàm hàm Cobb-Douglas.
- Hiểu sai ý nghĩa: $Q_L$ xấp xỉ sản lượng **tăng thêm** khi tăng 1 đơn vị lao động, không phải tổng sản lượng.

::: luyen Luyện thêm dạng 10.4.a (bài biên soạn)
**Câu L-10.4.a.1.** Sản lượng $Q = 10K^{0{,}5}L^{0{,}5}$. Tại $K = 16$, $L = 25$, sản lượng cận biên của lao động là:

- A. $4$
- B. $6{,}25$
- C. $200$
- D. $8$

**Đáp án:** A.

1. $Q_L = 10 \cdot 0{,}5\,K^{0{,}5}L^{-0{,}5} = \dfrac{5\sqrt{K}}{\sqrt{L}}$.
2. $\sqrt{16} = 4$, $\sqrt{25} = 5$.
3. $Q_L = \dfrac{5 \cdot 4}{5} = 4$: thêm 1 đơn vị lao động, sản lượng tăng khoảng 4 đơn vị.

Nhiễu: B là $Q_K = \frac{5\sqrt{L}}{\sqrt{K}}$; C là sản lượng $Q(16, 25)$; D quên nhân $0{,}5$.
:::

## Dạng 10.4.b. Hàng hóa thay thế và hàng hóa bổ sung (thuộc chủ đề 10.4)

::: kien_thuc
Hai mặt hàng có giá $p_1$, $p_2$; cầu (lượng người mua) của chúng là $D_1(p_1, p_2)$ và $D_2(p_1, p_2)$.

- **Hàng thay thế** (dùng cái này thì thôi dùng cái kia, như trà và cà phê): giá cà phê tăng thì người ta chuyển sang uống trà, cầu trà **tăng**. Tức là cầu hàng này tăng khi giá hàng kia tăng.
- **Hàng bổ sung** (phải dùng cùng nhau, như bột mì và bánh mì, xe và xăng): giá xăng tăng thì người ta mua ít xe đi, cầu xe **giảm**.

Đo "cầu hàng 1 phản ứng với giá hàng 2" bằng **đạo hàm chéo** $\dfrac{\partial D_1}{\partial p_2}$; tương tự $\dfrac{\partial D_2}{\partial p_1}$.

Chú ý: bài giảng ghi lời định nghĩa hàng thay thế hơi lệch với tiêu chí toán học. Khi làm bài **luôn dùng dấu của đạo hàm chéo**.
:::

::: cong_thuc

$$
\text{Thay thế: } \frac{\partial D_1}{\partial p_2} > 0 \ \text{và} \ \frac{\partial D_2}{\partial p_1} > 0
$$

$$
\text{Bổ sung: } \frac{\partial D_1}{\partial p_2} < 0 \ \text{và} \ \frac{\partial D_2}{\partial p_1} < 0
$$

Hai đạo hàm chéo trái dấu thì **không phải loại nào**. Không xét $\dfrac{\partial D_1}{\partial p_1}$ hay $\dfrac{\partial D_2}{\partial p_2}$ (cầu theo giá chính nó, thường âm).
:::

::: nhan_dien
- **Từ khóa:** "thay thế", "bổ sung", "không phải loại nào", "dạng hàm cầu nào không phù hợp".
- **Các bước:**
  1. Lấy $D_1$, đạo hàm theo $p_2$ (coi $p_1$ là hằng số). Chỉ cần nhìn số hạng chứa $p_2$.
  2. Lấy $D_2$, đạo hàm theo $p_1$.
  3. Xét dấu hai kết quả, đối chiếu tiêu chí.
- **Mẹo nhìn nhanh:** số hạng $+a p_2$ hay $+a\sqrt{p_2}$ cho đạo hàm dương; $-a p_2$, $-a\sqrt{p_2}$ cho âm; $+\dfrac{a}{p_2}$ cho âm, $-\dfrac{a}{p_2}$ cho dương (vì $\left(\dfrac{1}{p}\right)' = -\dfrac{1}{p^2}$).
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** $D_1 = 100 - 2p_1 + 3p_2$, $D_2 = 80 + p_1 - 4p_2$. Hai hàng thuộc loại nào?

$\dfrac{\partial D_1}{\partial p_2} = 3$, dương. $\dfrac{\partial D_2}{\partial p_1} = 1$, dương. Cả hai dương nên đây là **hàng thay thế**.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.4.b (2 câu)

:::: cau Câu 87 · Ví dụ 9, Bài 10 · 📖 Ví dụ bài giảng
Giả sử hàm cầu đối với bột mì trong một cộng đồng dân cư được cho bởi $D_1(p_1, p_2) = 500 + \dfrac{10}{p_1 + 2} - 5p_2$ trong khi đó lượng cầu tương ứng đối với bánh mì là $D_2(p_1, p_2) = 400 - 2p_1 + \dfrac{7}{p_2 + 3}$, trong đó, $p_1$ là giá của một pound bột mì và $p_2$ là giá của một ổ bánh mì, đều tính theo đô-la. Xác định hai hàng hóa bột mì và bánh mì là thay thế, bổ sung hay không phải loại nào.

::: giai
**Kết quả:** bột mì và bánh mì là **hàng hóa bổ sung**.

**Cách giải từng bước:**
1. $\dfrac{\partial D_1}{\partial p_2}$: coi $p_1$ là hằng số. $500$ và $\dfrac{10}{p_1 + 2}$ không chứa $p_2$, đạo hàm bằng 0. $(-5p_2)' = -5$. Vậy $\dfrac{\partial D_1}{\partial p_2} = -5$.
2. $\dfrac{\partial D_2}{\partial p_1}$: coi $p_2$ là hằng số. $400$ và $\dfrac{7}{p_2 + 3}$ không chứa $p_1$. $(-2p_1)' = -2$. Vậy $\dfrac{\partial D_2}{\partial p_1} = -2$.
3. Cả hai đạo hàm chéo đều âm ($-5$ và $-2$).
4. Kết luận: hai hàng hóa **bổ sung** (hợp lý: bánh mì làm từ bột mì).

**Lỗi dễ mắc:**
- Tính đạo hàm theo giá của chính nó ($\dfrac{\partial D_1}{\partial p_1} = -\dfrac{10}{(p_1 + 2)^2}$) rồi kết luận. Phải dùng đạo hàm **chéo**.
- Chỉ xét một đạo hàm chéo. Cần cả hai cùng dấu.
:::
::::

:::: cau Câu 189 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Giả sử trên thị trường hai loại hàng hóa liên quan, giá của các hàng hóa là $p_1$ và $p_2$ và hàm cầu đối với mỗi loại hàng hóa lần lượt là $D_1(p_1,p_2)$ và $D_2(p_1,p_2)$. Dạng hàm cầu nào dưới đây sẽ không phù hợp nếu hai hàng hóa này là cặp hàng hóa thay thế?

::: pa
- A. $D_1(p_1,p_2) = 2100 - 30p_1 - \dfrac{40}{p_2}$
- B. $D_2(p_1,p_2) = 2100 + 30p_1 + \dfrac{450}{p_2}$
- C. $D_2(p_1,p_2) = 2100 + 30\sqrt{p_1} - 45p_2$
- D. $D_1(p_1,p_2) = 2100 - 35p_1 - 30\sqrt{p_2}$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. Hàng thay thế cần: $D_1$ tăng theo $p_2$ ($\dfrac{\partial D_1}{\partial p_2} > 0$) và $D_2$ tăng theo $p_1$ ($\dfrac{\partial D_2}{\partial p_1} > 0$). Với mỗi phương án chỉ cần xét đạo hàm theo giá **hàng kia**.
2. A: $D_1$ theo $p_2$. $\left(-\dfrac{40}{p_2}\right)' = -40 \cdot \left(-\dfrac{1}{p_2^2}\right) = \dfrac{40}{p_2^2}$, dương. Phù hợp.
3. B: $D_2$ theo $p_1$. $(30p_1)' = 30$, dương. Phù hợp.
4. C: $D_2$ theo $p_1$. $(30\sqrt{p_1})' = 30 \cdot \dfrac{1}{2\sqrt{p_1}} = \dfrac{15}{\sqrt{p_1}}$, dương. Phù hợp.
5. D: $D_1$ theo $p_2$. $(-30\sqrt{p_2})' = -\dfrac{15}{\sqrt{p_2}}$, **âm**. Cầu hàng 1 giảm khi giá hàng 2 tăng: trái với hàng thay thế. Không phù hợp.

**Vì sao các phương án khác sai:** A, B, C đều có đạo hàm chéo dương, phù hợp với hàng thay thế, nên không phải đáp án của câu hỏi "không phù hợp".

**Lỗi dễ mắc:**
- Nhìn dấu trừ trong $-\dfrac{40}{p_2}$ ở A rồi tưởng đạo hàm âm. Phân số $\dfrac{1}{p_2}$ đổi dấu khi đạo hàm, nên $-\dfrac{40}{p_2}$ có đạo hàm dương.
- Xét dấu theo giá chính nó ($-30p_1$, $-35p_1$): hai số hạng này âm là bình thường với mọi hàng hóa.
:::
::::

### Lỗi hay gặp

- Xét đạo hàm theo giá của chính mặt hàng ($\dfrac{\partial D_1}{\partial p_1}$): luôn âm, không nói gì về quan hệ hai hàng. Phải xét **đạo hàm chéo** $\dfrac{\partial D_1}{\partial p_2}$ và $\dfrac{\partial D_2}{\partial p_1}$.
- Đảo kết luận: cả hai đạo hàm chéo dương là **thay thế**; cả hai âm là **bổ sung**.
- Hai đạo hàm chéo khác dấu thì không kết luận được.

::: luyen Luyện thêm dạng 10.4.b (bài biên soạn)
**Câu L-10.4.b.1.** Hàm cầu của hai mặt hàng: $D_1 = 200 - 4p_1 + 3p_2$, $D_2 = 150 + 2p_1 - 5p_2$. Hai mặt hàng này là:

- A. hàng hóa bổ sung
- B. không kết luận được
- C. hàng hóa thay thế
- D. hai hàng hóa độc lập, không liên quan

**Đáp án:** C.

1. $\dfrac{\partial D_1}{\partial p_2} = 3 \gt 0$: giá hàng 2 tăng thì cầu hàng 1 tăng.
2. $\dfrac{\partial D_2}{\partial p_1} = 2 \gt 0$: giá hàng 1 tăng thì cầu hàng 2 tăng.
3. Cả hai đạo hàm chéo dương: hai hàng thay thế nhau.

Nhiễu: A xét nhầm $\frac{\partial D_1}{\partial p_1} = -4$ và $\frac{\partial D_2}{\partial p_2} = -5$ (đều âm) rồi kết luận bổ sung.
:::

## Dạng 10.5.a. Đạo hàm của hàm hợp (thuộc chủ đề 10.5)

::: kien_thuc
Tình huống: $z = f(x, y)$, nhưng chính $x$ và $y$ lại thay đổi theo thời gian $t$: $x = x(t)$, $y = y(t)$. Hỏi $z$ thay đổi theo thời gian nhanh cỡ nào?

Sự thay đổi của $z$ có **hai nguồn**:
- Do $x$ thay đổi: tốc độ $z$ theo $x$ nhân tốc độ $x$ theo $t$, tức $\dfrac{\partial z}{\partial x} \cdot \dfrac{dx}{dt}$.
- Do $y$ thay đổi: $\dfrac{\partial z}{\partial y} \cdot \dfrac{dy}{dt}$.

Cộng hai phần lại. Ký hiệu $z'(t)$ hay $\dfrac{dz}{dt}$ đều là tốc độ thay đổi của $z$ theo $t$. Kết quả âm nghĩa là $z$ đang **giảm**.

**Ôn:** $\left(\sqrt{t}\right)' = \dfrac{1}{2\sqrt{t}}$ (Bài 2).
:::

::: cong_thuc

$$
\frac{dz}{dt} = \frac{\partial z}{\partial x} \cdot \frac{dx}{dt} + \frac{\partial z}{\partial y} \cdot \frac{dy}{dt}
$$

$\dfrac{\partial z}{\partial x}$, $\dfrac{\partial z}{\partial y}$: đạo hàm riêng, tính tại giá trị $x$, $y$ ở thời điểm $t$ đề hỏi. $\dfrac{dx}{dt}$, $\dfrac{dy}{dt}$ (hay $x'(t)$, $y'(t)$): tốc độ thay đổi của $x$, $y$ theo thời gian.
:::

::: nhan_dien
- **Từ khóa:** "$x = x(t)$, $y = y(t)$", "thay đổi với tốc độ như thế nào theo thời gian", "$z'(t)$ tại $t = \ldots$".
- **Các bước:**
  1. Tính $\dfrac{\partial z}{\partial x}$, $\dfrac{\partial z}{\partial y}$ (công thức).
  2. Tính $\dfrac{dx}{dt}$, $\dfrac{dy}{dt}$ (nếu đề chưa cho).
  3. Tại $t$ đề hỏi: tính $x$, $y$ (nếu đề chưa cho), rồi thay vào tất cả.
  4. Ghép công thức, kết luận tăng hay giảm.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** $z = x^2 + 3y$, $x = 1 + t$, $y = 2t$. Tính $\dfrac{dz}{dt}$ tại $t = 1$.

$\dfrac{\partial z}{\partial x} = 2x$, $\dfrac{\partial z}{\partial y} = 3$, $\dfrac{dx}{dt} = 1$, $\dfrac{dy}{dt} = 2$.

Tại $t = 1$: $x = 2$. $\dfrac{dz}{dt} = 2 \cdot 2 \cdot 1 + 3 \cdot 2 = 4 + 6 = 10$.

Kiểm tra: $z(t) = (1 + t)^2 + 6t$, $z'(t) = 2(1 + t) + 6$, $z'(1) = 4 + 6 = 10$. Khớp.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.5.a (2 câu)

:::: cau Câu 89 · Ví dụ 11, Bài 10 · 📖 Ví dụ bài giảng
Một cửa hàng y tế bán hai loại vitamin A và B với giá bán lần lượt là $x$ và $y$ đô la mỗi chai. Biết rằng cầu đối với vitamin A là $Q(x, y) = 300 - 20x^2 + 30y$ chai mỗi tháng. Ước tính rằng $t$ tháng sau, giá của 2 loại vitamin A và B tương ứng là: $x = 2 + 0.05t$ và $y = 2 + 0.1\sqrt{t}$. Cầu đối với vitamin A sẽ thay đổi với tốc độ như thế nào theo thời gian ở thời điểm 4 tháng sau, kể từ bây giờ?

::: giai
**Kết quả:** $\dfrac{dQ}{dt} = -3.65$: cầu vitamin A **giảm** với tốc độ $3.65$ chai mỗi tháng.

**Cách giải từng bước:**
1. Công thức: $\dfrac{dQ}{dt} = \dfrac{\partial Q}{\partial x} \cdot \dfrac{dx}{dt} + \dfrac{\partial Q}{\partial y} \cdot \dfrac{dy}{dt}$.
2. Đạo hàm riêng: $\dfrac{\partial Q}{\partial x} = -40x$; $\dfrac{\partial Q}{\partial y} = 30$.
3. Đạo hàm theo $t$: $\dfrac{dx}{dt} = 0.05$; $\dfrac{dy}{dt} = 0.1 \cdot \dfrac{1}{2\sqrt{t}} = \dfrac{0.05}{\sqrt{t}}$.
4. Tại $t = 4$: $x = 2 + 0.05 \cdot 4 = 2.2$; $\sqrt{4} = 2$. ($y = 2.2$ nhưng không cần dùng vì $\dfrac{\partial Q}{\partial y} = 30$ là hằng số.)
5. Thay số:

$$
\frac{dQ}{dt} = -40 \cdot 2.2 \cdot 0.05 + 30 \cdot \frac{0.05}{2} = -4.4 + 0.75 = -3.65
$$

6. Kết luận: 4 tháng sau, cầu vitamin A giảm khoảng $3.65$ chai mỗi tháng.

**Lỗi dễ mắc:**
- Quên chia 2 khi đạo hàm $\sqrt{t}$, ra $\dfrac{dy}{dt} = \dfrac{0.1}{\sqrt{t}}$ và kết quả $-2.9$.
- Thay $x = 2$ (giá hiện tại) thay vì $x = 2.2$ (giá sau 4 tháng).
- (Slide in nhầm $\dfrac{dy}{\partial t}$; đúng là $\dfrac{dy}{dt}$, kết quả không đổi.)
:::
::::

:::: cau Câu 169 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Cho hàm số $z = f(x,y) = \dfrac{6x}{y}$ với $x = x(t)$ và $y = y(t)$. Biết rằng $x'(t) = \dfrac{t}{t+3}$ và $y'(t) = \dfrac{2t+9}{t+2}$. Khi $t = 3$ thì $x = 10$ và $y = 3$. Giá trị $z'(t)$ tại $t = 3$ bằng

::: pa
- A. $-19$
- B. $-1$
- C. $\dfrac{8}{3}$
- D. 3.5
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. $\dfrac{\partial z}{\partial x}$: $y$ là hằng số, $\dfrac{6x}{y} = \dfrac{6}{y} \cdot x$, nên $\dfrac{\partial z}{\partial x} = \dfrac{6}{y}$.
2. $\dfrac{\partial z}{\partial y}$: $x$ là hằng số, $\dfrac{6x}{y} = 6x \cdot y^{-1}$, nên $\dfrac{\partial z}{\partial y} = 6x \cdot \left(-y^{-2}\right) = -\dfrac{6x}{y^2}$.
3. Tại $t = 3$ ($x = 10$, $y = 3$): $\dfrac{\partial z}{\partial x} = \dfrac{6}{3} = 2$; $\dfrac{\partial z}{\partial y} = -\dfrac{60}{9} = -\dfrac{20}{3}$.
4. $x'(3) = \dfrac{3}{3 + 3} = \dfrac{3}{6} = 0.5$; $y'(3) = \dfrac{2 \cdot 3 + 9}{3 + 2} = \dfrac{15}{5} = 3$.
5. Ghép:

$$
z'(3) = 2 \cdot 0.5 + \left(-\frac{20}{3}\right) \cdot 3 = 1 - 20 = -19
$$

**Vì sao các phương án khác sai:**
- B. $-1 = 1 - 2$: tính $\dfrac{\partial z}{\partial y} = -\dfrac{6}{y^2} = -\dfrac{2}{3}$ (quên nhân $x$), được $-\dfrac{2}{3} \cdot 3 = -2$.
- C. $\dfrac{8}{3}$ và D. $3.5$: không ra từ quy tắc hàm hợp; thường do quên dấu âm của $\dfrac{\partial z}{\partial y}$ hoặc thay nhầm $t$ vào chỗ $x$, $y$.

**Lỗi dễ mắc:** thay $t = 3$ vào đạo hàm riêng thay cho $x = 10$, $y = 3$. Đạo hàm riêng phải tính tại $x$, $y$; còn $x'(t)$, $y'(t)$ mới thay $t$.
:::
::::

### Lỗi hay gặp

- Chỉ lấy một số hạng: $\dfrac{dz}{dt} = z_x\dfrac{dx}{dt} + z_y\dfrac{dy}{dt}$ luôn có **hai** số hạng.
- Đạo hàm $\dfrac{x}{y}$ theo $y$ sai: đúng là $-\dfrac{x}{y^2}$ (có dấu trừ, mẫu bình phương).
- Thay $t$ vào $z_x$, $z_y$: phải thay giá trị $x(t_0)$, $y(t_0)$ mà đề cho.

::: luyen Luyện thêm dạng 10.5.a (bài biên soạn)
**Câu L-10.5.a.1.** Cho $z = \dfrac{4x}{y}$ với $x = x(t)$, $y = y(t)$. Tại thời điểm $t_0$: $x = 6$, $y = 2$, $x'(t_0) = 1$, $y'(t_0) = 0{,}5$. Giá trị $z'(t_0)$ là:

- A. $5$
- B. $2$
- C. $-3$
- D. $-1$

**Đáp án:** D.

1. $z_x = \dfrac{4}{y} = \dfrac{4}{2} = 2$; $z_y = -\dfrac{4x}{y^2} = -\dfrac{24}{4} = -6$.
2. $z'(t_0) = z_x \cdot x' + z_y \cdot y' = 2 \cdot 1 + (-6) \cdot 0{,}5$.
3. $z'(t_0) = 2 - 3 = -1$.

Nhiễu: A quên dấu trừ của $z_y$; B thiếu số hạng theo $y$; C thiếu số hạng theo $x$.
:::

## Dạng 10.5.b. Công thức xấp xỉ số gia (thuộc chủ đề 10.5)

::: kien_thuc
Đạo hàm riêng $\dfrac{\partial z}{\partial x}$ cho biết $z$ tăng xấp xỉ bao nhiêu khi $x$ tăng **1** đơn vị. Nếu $x$ tăng $\Delta x$ đơn vị thì $z$ tăng xấp xỉ $\dfrac{\partial z}{\partial x} \cdot \Delta x$. Khi **cả hai** biến cùng thay đổi, cộng hai phần lại.

Ký hiệu $\Delta$ (đọc "đen-ta") nghĩa là "lượng thay đổi". $\Delta x$, $\Delta y$ **mang dấu**: tăng thì dương, giảm thì âm (giảm 2 giờ lao động là $\Delta L = -2$).

Đây là **ước lượng**, không phải thay đổi chính xác. Đề hỏi "tính gần đúng", "ước tính" thì dùng công thức, không tính hiệu trực tiếp.
:::

::: cong_thuc

$$
\Delta z \approx \frac{\partial z}{\partial x} \cdot \Delta x + \frac{\partial z}{\partial y} \cdot \Delta y
$$

Đạo hàm riêng tính tại điểm **hiện tại** $(x_0, y_0)$. $\Delta x$, $\Delta y$ có dấu. Thay đổi thực là $\Delta z = f(x_0 + \Delta x, y_0 + \Delta y) - f(x_0, y_0)$.
:::

::: nhan_dien
- **Từ khóa:** "tính gần đúng mức thay đổi", "ước tính mức thay đổi", "tăng thêm … và giảm đi …".
- **Các bước:**
  1. Tính các đạo hàm riêng dưới dạng công thức.
  2. Đổi đơn vị: vốn theo 1,000 đô la (cả $K$ lẫn $\Delta K$).
  3. Xác định điểm hiện tại và $\Delta x$, $\Delta y$ có dấu.
  4. Thay số vào đạo hàm riêng tại điểm hiện tại.
  5. Ghép công thức, kết luận tăng hay giảm khoảng bao nhiêu.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** $z = x^2 y$, hiện tại $(x, y) = (3, 2)$. Ước tính thay đổi của $z$ khi $x$ tăng $0.1$ và $y$ giảm $0.2$.

$\dfrac{\partial z}{\partial x} = 2xy = 2 \cdot 3 \cdot 2 = 12$; $\dfrac{\partial z}{\partial y} = x^2 = 9$. $\Delta x = 0.1$, $\Delta y = -0.2$.

$\Delta z \approx 12 \cdot 0.1 + 9 \cdot (-0.2) = 1.2 - 1.8 = -0.6$. Vậy $z$ giảm khoảng $0.6$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 10.5.b (3 câu)

:::: cau Câu 90 · Ví dụ 12, Bài 10 · 📖 Ví dụ bài giảng
Sản lượng hàng ngày của một nhà máy là $Q = 60K^{1/2}L^{1/3}$ đơn vị, trong đó $K$ là đầu tư vốn (tính theo đơn vị 1,000 đô la) và $L$ là quy mô lao động (tính theo giờ lao động). Hiện tại, đầu tư vốn của nhà máy là 900,000 đô la và 1,000 giờ lao động được sử dụng mỗi ngày. Tính gần đúng mức thay đổi của sản lượng khi nhà máy tăng đầu tư vốn thêm 1,000 đô la và giảm đi 2 giờ lao động.

::: giai
**Kết quả:** $\Delta Q \approx -2$: sản lượng giảm khoảng 2 đơn vị.

**Cách giải từng bước:**
1. Đạo hàm riêng:
   - $Q_K = 60 \cdot \dfrac{1}{2}K^{-1/2}L^{1/3} = 30K^{-1/2}L^{1/3}$.
   - $Q_L = 60 \cdot \dfrac{1}{3}K^{1/2}L^{-2/3} = 20K^{1/2}L^{-2/3}$.
2. Đổi đơn vị: $K = 900$; $L = 1{,}000$; tăng 1,000 đô la nên $\Delta K = 1$; giảm 2 giờ nên $\Delta L = -2$.
3. Các lũy thừa: $900^{1/2} = 30$, nên $900^{-1/2} = \dfrac{1}{30}$; $1{,}000^{1/3} = 10$; $1{,}000^{-2/3} = \dfrac{1}{10^2} = \dfrac{1}{100}$.
4. $Q_K = 30 \cdot \dfrac{1}{30} \cdot 10 = 10$; $Q_L = 20 \cdot 30 \cdot \dfrac{1}{100} = 6$.
5. $\Delta Q \approx 10 \cdot 1 + 6 \cdot (-2) = 10 - 12 = -2$.

**Lỗi dễ mắc:**
- Lấy $\Delta K = 1{,}000$ hoặc $K = 900{,}000$ (quên đơn vị).
- Quên dấu âm của $\Delta L$, ra $10 + 12 = 22$.
- (Bổ sung) Thay đổi thực $Q(901;\ 998) - Q(900;\ 1{,}000) \approx -2.017$, rất gần ước lượng.
:::
::::

:::: cau Câu 266 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Sản lượng hàng ngày của một doanh nghiệp là $Q = 80K^{1/3} \cdot L^{1/2}$ đơn vị, trong đó $K$ là đầu tư vốn (tính theo đơn vị 1,000 đô la) và $L$ là quy mô lao động (tính theo giờ lao động) được sử dụng mỗi ngày. Hiện tại, đầu tư vốn của doanh nghiệp là 8,000,000 đô la và 900 giờ lao động được sử dụng mỗi ngày. Tính gần đúng mức thay đổi của sản lượng khi doanh nghiệp tăng đầu tư vốn thêm 2,000 đô la và giảm đi 3 giờ lao động.

::: giai
**Kết quả:** $\Delta Q \approx -76$: sản lượng giảm khoảng 76 đơn vị (khớp đáp án đề mẫu). Bài giải theo kiểu đi thi: xem PDF2, dạng xấp xỉ số gia.

**Cách giải từng bước:**
1. Đổi đơn vị: $K_0 = \dfrac{8{,}000{,}000}{1{,}000} = 8{,}000$; $L_0 = 900$; $\Delta K = \dfrac{2{,}000}{1{,}000} = 2$; $\Delta L = -3$.
2. Đạo hàm riêng:
   - $Q_K = 80 \cdot \dfrac{1}{3}K^{-2/3}L^{1/2} = \dfrac{80}{3}K^{-2/3}L^{1/2}$.
   - $Q_L = 80 \cdot \dfrac{1}{2}K^{1/3}L^{-1/2} = 40K^{1/3}L^{-1/2}$.
3. Các lũy thừa: $8{,}000^{1/3} = 20$ (vì $20 \cdot 20 \cdot 20 = 8{,}000$), nên $8{,}000^{-2/3} = \dfrac{1}{20^2} = \dfrac{1}{400}$; $900^{1/2} = 30$, $900^{-1/2} = \dfrac{1}{30}$.
4. $Q_K = \dfrac{80}{3} \cdot \dfrac{1}{400} \cdot 30 = \dfrac{2{,}400}{1{,}200} = 2$.
5. $Q_L = 40 \cdot 20 \cdot \dfrac{1}{30} = \dfrac{800}{30} = \dfrac{80}{3} \approx 26.667$.
6. Ghép:

$$
\Delta Q \approx 2 \cdot 2 + \frac{80}{3} \cdot (-3) = 4 - 80 = -76
$$

7. Kết luận: sản lượng giảm khoảng 76 đơn vị.

**Lỗi dễ mắc:**
- Lấy $\Delta K = 2{,}000$ (quên đổi về đơn vị 1,000 đô la), ra kết quả khổng lồ.
- Quên dấu âm của $\Delta L$.
- Làm tròn $Q_L$ thành $26.67$ rồi nhân 3 ra $80.01$: nên giữ phân số $\dfrac{80}{3}$ để ra đúng $80$.
:::
::::

:::: cau Câu 91 · Ví dụ 13, Bài 10 · 📖 Ví dụ bài giảng
Nhà đầu tư Ethan sẽ nhận được $U(x, y)$ đơn vị lợi ích khi sở hữu $x$ đơn vị cổ phiếu và $y$ đơn vị trái phiếu, trong đó: $U(x, y) = (2x + 3)(y + 5)$. Hiện tại, Ethan đang sở hữu 27 đơn vị cổ phiếu và 12 đơn vị trái phiếu.
- a) Tìm các hàm lợi ích cận biên $U_x$ và $U_y$.
- b) Tính $U_x$ và $U_y$ tại các giá trị hiện tại của $x$ và $y$.
- c) Ước tính mức thay đổi lợi ích của Ethan nếu anh ấy có thêm 3 đơn vị cổ phiếu và bớt 2 đơn vị trái phiếu từ danh mục đầu tư của mình.

::: giai
**Kết quả:** a) $U_x = 2(y + 5)$, $U_y = 2x + 3$; b) $U_x = 34$, $U_y = 57$; c) $\Delta U \approx -12$.

**Cách giải từng bước:**

a)
1. Theo $x$: $(y + 5)$ là hằng số (hệ số), $(2x + 3)' = 2$. Vậy $U_x = 2(y + 5)$.
2. Theo $y$: $(2x + 3)$ là hằng số, $(y + 5)' = 1$. Vậy $U_y = 2x + 3$.

b) Thay $x = 27$, $y = 12$:
1. $U_x = 2(12 + 5) = 2 \cdot 17 = 34$.
2. $U_y = 2 \cdot 27 + 3 = 54 + 3 = 57$.

c)
1. $\Delta x = +3$ (thêm 3 cổ phiếu); $\Delta y = -2$ (bớt 2 trái phiếu).
2. $\Delta U \approx U_x \cdot \Delta x + U_y \cdot \Delta y = 34 \cdot 3 + 57 \cdot (-2) = 102 - 114 = -12$.
3. Kết luận: lợi ích của Ethan giảm khoảng 12 đơn vị.

**Lỗi dễ mắc:**
- Lấy $\Delta y = +2$, ra $102 + 114 = 216$.
- Tính hiệu trực tiếp $U(30, 10) - U(27, 12) = 63 \cdot 15 - 57 \cdot 17 = 945 - 969 = -24$. Đó là thay đổi thực; đề hỏi "ước tính" theo công thức số gia nên đáp số là $-12$.
:::

![Xấp xỉ số gia câu 91](../hinh/b10-xap-xi-so-gia.png)

*Nhìn vào đâu: cột xanh lá là phần lợi ích tăng nhờ thêm cổ phiếu ($+102$), cột đỏ là phần mất do bớt trái phiếu ($-114$); cộng lại được cột xanh dương $-12$ (ước lượng). Cột xám là thay đổi thực $-24$: hai biến thay đổi khá nhiều nên ước lượng lệch, nhưng đề hỏi "ước tính" thì ghi $-12$.*
::::

::: meo
**Tóm tắt Bài 10 trong 5 dòng:**
- Giá trị hàm: thay đúng thứ tự $(x, y)$; $a^{m/n}$ là căn bậc $n$ rồi mũ $m$.
- Đường mức: $f(x, y) = f(x_0, y_0)$; Cobb-Douglas tổng số mũ bằng 1 thì gấp đôi đầu vào, gấp đôi sản lượng.
- Đạo hàm riêng: giữ biến kia như con số; đừng quên số hạng lẻ $+y$, $-2x$.
- Thay thế: hai đạo hàm chéo dương; bổ sung: cùng âm.
- Hàm hợp và số gia: cộng hai phần "đạo hàm riêng × thay đổi"; $\Delta$ có dấu, vốn đổi theo 1,000 đô la.
:::

### Lỗi hay gặp

- Quên dấu của số gia: giảm là âm ($\Delta K = -1$), tăng là dương.
- Tính đạo hàm riêng tại điểm mới thay vì tại điểm hiện tại.
- Cộng $Q_K + Q_L$ mà quên nhân với $\Delta K$, $\Delta L$; quên đổi đơn vị (vốn tính bằng nghìn đô la).

::: luyen Luyện thêm dạng 10.5.b (bài biên soạn)
**Câu L-10.5.b.1.** Sản lượng $Q = 30K^{1/2}L^{1/3}$, hiện tại $K = 9$, $L = 8$. Nếu vốn giảm 1 đơn vị và lao động tăng 2 đơn vị thì sản lượng thay đổi khoảng:

- A. $25$
- B. $17{,}5$
- C. $5$
- D. $-5$

**Đáp án:** C.

1. $Q_K = 15K^{-1/2}L^{1/3} = \dfrac{15 \cdot \sqrt[3]{L}}{\sqrt{K}} = \dfrac{15 \cdot 2}{3} = 10$.
2. $Q_L = 10K^{1/2}L^{-2/3} = \dfrac{10\sqrt{K}}{\sqrt[3]{L^2}} = \dfrac{10 \cdot 3}{4} = 7{,}5$.
3. $\Delta Q \approx Q_K\,\Delta K + Q_L\,\Delta L = 10 \cdot (-1) + 7{,}5 \cdot 2 = -10 + 15 = 5$.

Nhiễu: A quên dấu âm của $\Delta K$; B cộng $Q_K + Q_L$ không nhân số gia; D đảo số gia ($\Delta K = +1$, $\Delta L = -2$).
:::
