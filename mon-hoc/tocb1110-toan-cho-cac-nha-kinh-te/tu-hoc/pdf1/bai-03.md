# Bài 3 — Đạo hàm và vi phân của hàm số (Phần 2)

::: bang Bài này trong bộ tài liệu
Bài 3 thuộc nhóm kiến thức **Đạo hàm của hàm một biến và ứng dụng** (Bài 2 đến Bài 5). Bài 2 dạy cách tính đạo hàm; Bài 3 dùng đạo hàm để trả lời các câu hỏi kinh tế: sản xuất thêm một đơn vị thì chi phí, doanh thu, lợi nhuận đổi bao nhiêu; thay đổi nhỏ của đầu vào làm đầu ra đổi bao nhiêu; giữ sản lượng không đổi thì phải đổi lao động thế nào; các đại lượng cùng thay đổi theo thời gian.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 3.1. Phân tích cận biên | 3.1 | 10 | 20, 21, 127, 128, 129, 197, 238, 246, 300, 310 | Câu 238 (Đề mẫu 1), câu 246 (Đề mẫu 2) | Câu 300 (29/11/2026 mã 26723), câu 310 (29/11/2026 mã 26724; 12/12/2026 mã 26723) |
| 3.2. Xấp xỉ bằng số gia, thay đổi phần trăm, vi phân | 3.2 | 8 | 22, 23, 24, 25, 130, 131, 133, 208 | | |
| 3.3. Đạo hàm của hàm ẩn | 3.3 | 7 | 26, 27, 28, 132, 134, 135, 174 | | |
| 3.4. Các tốc độ liên quan | 3.4 | 5 | 29, 30, 31, 136, 171 | | |

Tổng: 30 câu. Trong đề thi thật đã gặp, câu số 5 của phần trắc nghiệm luôn là dạng 3.1 (sản phẩm hiện vật cận biên của lao động).
:::

## Ôn nhanh trước khi vào bài: các quy tắc đạo hàm sẽ dùng

Toàn bộ Bài 3 chỉ dùng lại các quy tắc của Bài 2. Nếu quên, đọc kỹ bảng dưới đây trước.

::: cong_thuc
**Đạo hàm của hằng số và lũy thừa** ($c$ là một số cố định):

$$
(c)' = 0, \qquad (x)' = 1, \qquad (x^n)' = n \cdot x^{n-1}, \qquad (c \cdot f)' = c \cdot f'
$$

Ví dụ: $(x^3)' = 3x^2$; $(5x^2)' = 5 \cdot 2x = 10x$; $(98)' = 0$; $(25x)' = 25$.

**Căn bậc hai** viết thành lũy thừa: $\sqrt{L} = L^{1/2}$, nên

$$
(\sqrt{L})' = \frac{1}{2} L^{\frac{1}{2} - 1} = \frac{1}{2} L^{-1/2} = \frac{1}{2\sqrt{L}}
$$

**Lũy thừa phân số và mũ âm:** $L^{-2/3} = \dfrac{1}{L^{2/3}}$, và $L^{2/3} = (\sqrt[3]{L})^2$. Ví dụ $1000^{2/3} = (\sqrt[3]{1000})^2 = 10^2 = 100$.

**Tổng, hiệu:** đạo hàm từng số hạng rồi cộng, trừ lại: $(f + g)' = f' + g'$.

**Tích** (dùng khi hai biểu thức chứa biến nhân với nhau):

$$
(u \cdot v)' = u' \cdot v + u \cdot v'
$$

**Thương:**

$$
\left(\frac{N}{D}\right)' = \frac{N' \cdot D - N \cdot D'}{D^2}
$$

**Hàm hợp** (một biểu thức nằm bên trong lũy thừa): đạo hàm "vỏ" rồi nhân đạo hàm "ruột". Ví dụ $\big((x^2 + 2y)^3\big)' = 3(x^2 + 2y)^2 \cdot (x^2 + 2y)'$.
:::

## Dạng 3.1. Phân tích cận biên: chi phí, doanh thu, lợi nhuận cận biên

::: kien_thuc
**"Cận biên" nghĩa là gì?** Trong kinh tế, "cận biên" là phần thay đổi khi làm thêm **một đơn vị nữa**. Ví dụ nhà máy đang sản xuất 36 sản phẩm. Sản xuất thêm sản phẩm thứ 37 thì tổng chi phí tăng thêm bao nhiêu? Con số đó gọi là chi phí của đơn vị thứ 37.

**Có hai cách trả lời:**

- **Cách tính thực tế (chính xác):** lấy tổng chi phí khi làm 37 sản phẩm trừ tổng chi phí khi làm 36 sản phẩm: $C(37) - C(36)$.
- **Cách ước tính bằng đạo hàm:** tính đạo hàm $C'(x)$ rồi thay $x = 36$ (số sản phẩm **đang có**, trước khi làm thêm). Kết quả $C'(36)$ gần bằng $C(37) - C(36)$.

Đạo hàm $C'(x)$ gọi là **chi phí cận biên** (viết tắt MC). Tương tự, $R'(x)$ là **doanh thu cận biên** (MR), $P'(x)$ là **lợi nhuận cận biên** (MP).

**Quy tắc vàng:** muốn biết về **đơn vị thứ $k$** thì thay $x_0 = k - 1$ vào đạo hàm. Đơn vị thứ 37 → $x_0 = 36$; đơn vị thứ 31 → $x_0 = 30$; đơn vị thứ 11 → $x_0 = 10$.

**Vì sao ước tính lại gần đúng?** Đạo hàm là độ dốc của tiếp tuyến. Khi $x$ tăng 1, tiếp tuyến tăng đúng $C'(x_0)$, còn đường cong tăng $C(x_0+1) - C(x_0)$. Gần điểm $x_0$, đường cong và tiếp tuyến gần như trùng nhau nên hai số gần bằng nhau (xem hình dưới).

**Doanh thu.** Nếu bán $x$ đơn vị với giá $p(x)$ mỗi đơn vị thì doanh thu là $R(x) = x \cdot p(x)$ (số lượng nhân giá). Doanh thu cận biên là đạo hàm của $R(x)$, **không phải** đạo hàm của giá $p(x)$.

**Lợi nhuận cận biên dùng để ra quyết định:**

- $P'(x_0) > 0$: làm thêm thì lợi nhuận tăng → nên **tăng** sản xuất.
- $P'(x_0) < 0$: làm thêm thì lợi nhuận giảm → nên **giảm** sản xuất.

Chú ý: chữ $P$ hoa là lợi nhuận, chữ $p$ thường là giá.

**Sản phẩm hiện vật cận biên của lao động** (viết tắt MPL): với hàm sản xuất $Q(L)$ ($L$ là lượng lao động), $MPL = Q'(L)$, là lượng sản phẩm tăng thêm khi dùng thêm 1 đơn vị lao động. Đây là câu số 5 của đề thi thật.

**Đơn vị của giá trị cận biên** = đơn vị của hàm chia đơn vị của biến. Ví dụ $P$ tính bằng nghìn đô la, $x$ tính bằng trăm chiếc thì $P'$ tính bằng nghìn đô la/ trăm chiếc.
:::

::: cong_thuc
**Chi phí cận biên** và ý nghĩa ($x_0$ là số đơn vị đang sản xuất):

$$
MC(x_0) = C'(x_0) \approx C(x_0 + 1) - C(x_0) = \text{chi phí sản xuất đơn vị thứ } (x_0 + 1)
$$

**Doanh thu và lợi nhuận cận biên:**

$$
R(x) = x \cdot p(x), \qquad R'(x_0) \approx R(x_0 + 1) - R(x_0), \qquad P'(x_0) \approx P(x_0 + 1) - P(x_0)
$$

- $C'(x_0)$, $R'(x_0)$, $P'(x_0)$: giá trị **ước tính** (dùng đạo hàm).
- $C(x_0+1) - C(x_0)$: giá trị **thực tế** (dùng chính hàm, không đạo hàm).

**Sản phẩm hiện vật cận biên của lao động** với $Q = a\sqrt{L}$:

$$
MPL = Q'(L) = a \cdot \frac{1}{2\sqrt{L}} = \frac{a}{2\sqrt{L}}
$$
:::

::: nhan_dien
- **Từ khóa:** "chi phí cận biên", "doanh thu cận biên", "lợi nhuận cận biên", "ước tính chi phí sản xuất đơn vị thứ …", "chi phí **thực tế** để sản xuất đơn vị thứ …", "sản phẩm hiện vật cận biên của lao động", "nên tăng hay giảm sản xuất".
- **Đề yêu cầu:** một hàm cận biên (một biểu thức), hoặc một con số (ước tính hay thực tế).
- **Phương pháp:** đạo hàm (ước tính) hoặc trừ hai giá trị hàm (thực tế).
- **Các bước:**
  1. Nếu đề cho giá $p(x)$ mà hỏi doanh thu: lập $R(x) = x \cdot p(x)$ trước.
  2. Đọc kỹ đề hỏi **ước tính** (hoặc "xấp xỉ", "sử dụng chi phí cận biên") hay **thực tế**.
  3. Đơn vị thứ $k$ → $x_0 = k - 1$.
  4. Ước tính: đạo hàm từng số hạng, thay $x_0$. Thực tế: tính $C(k)$ và $C(k-1)$, lấy hiệu.
  5. Hỏi tăng hay giảm sản xuất: xem **dấu** của $P'(x_0)$.
:::

::: vi_du
**Ví dụ 1 (cực dễ).** $C(x) = x^2 + 10$. Ước tính chi phí sản xuất đơn vị thứ 6.

- Đơn vị thứ 6 → $x_0 = 6 - 1 = 5$.
- $C'(x) = 2x + 0 = 2x$.
- $C'(5) = 2 \cdot 5 = 10$.
- Kết quả: khoảng 10. (Thực tế: $C(6) - C(5) = (36 + 10) - (25 + 10) = 46 - 35 = 11$, gần với 10.)

**Ví dụ 2.** Giá bán $p(x) = 50 - 2x$. Tìm doanh thu cận biên.

- $R(x) = x \cdot (50 - 2x) = 50x - 2x^2$.
- $R'(x) = 50 - 4x$.
- Sai thường gặp: đạo hàm giá $p'(x) = -2$ rồi gọi là doanh thu cận biên.

**Ví dụ 3.** $Q = 18\sqrt{L}$. Tính $MPL$ tại $L = 81$.

- $Q'(L) = 18 \cdot \dfrac{1}{2\sqrt{L}} = \dfrac{9}{\sqrt{L}}$.
- $\sqrt{81} = 9$, nên $MPL = \dfrac{9}{9} = 1$.
:::

![Chi phí cận biên và chi phí thực tế của đơn vị thứ 37](../hinh/b03-can-bien-chi-phi.png)

*Nhìn vào đâu: từ điểm (36; 368), đi sang phải 1 đơn vị. Đoạn xanh lá là mức tăng thật của đường cong (12.125), đoạn đỏ là mức tăng theo tiếp tuyến, bằng $C'(36) = 12$. Hai đoạn gần như bằng nhau, nên dùng đạo hàm để ước tính chi phí đơn vị thứ 37 là hợp lý.*

### Giải toàn bộ câu ngân hàng thuộc dạng 3.1 (10 câu)

:::: cau Câu 20 · Ví dụ 1, Bài 3 · 📖 Ví dụ bài giảng
Một nhà sản xuất ước tính tổng chi phí sản xuất $x$ đơn vị một loại hàng hóa là $C(x) = \frac{1}{8}x^2 + 3x + 98$ đô la và tất cả $x$ đơn vị hàng hóa đó được bán với giá $p(x) = \frac{1}{3}(75 - x)$ đô la mỗi đơn vị.

- a) Xác định hàm chi phí cận biên và doanh thu cận biên.
- b) Sử dụng chi phí cận biên để **ước tính** chi phí sản xuất đơn vị hàng hóa thứ 37. Chi phí **thực tế** để sản xuất đơn vị hàng hóa thứ 37 là bao nhiêu?
- c) Sử dụng doanh thu cận biên để **ước tính** doanh thu thu được từ việc bán đơn vị hàng hóa thứ 37. Doanh thu **thực tế** thu được từ việc bán đơn vị hàng hóa thứ 37 là bao nhiêu?

::: giai
**Kết quả:** a) $C'(x) = \frac{1}{4}x + 3$, $R'(x) = 25 - \frac{2}{3}x$. b) Ước tính 12 đô la, thực tế khoảng 12.13 đô la. c) Ước tính 1 đô la, thực tế khoảng 0.67 đô la.

**Cách giải từng bước:**

**a)** Chi phí cận biên: đạo hàm từng số hạng của $C(x)$.

- $\left(\frac{1}{8}x^2\right)' = \frac{1}{8} \cdot 2x = \frac{2}{8}x = \frac{1}{4}x$.
- $(3x)' = 3$; $(98)' = 0$.
- Vậy $C'(x) = \frac{1}{4}x + 3$.

Doanh thu: $R(x) = x \cdot p(x) = x \cdot \frac{1}{3}(75 - x) = \frac{1}{3}(75x - x^2) = 25x - \frac{1}{3}x^2$.

- $(25x)' = 25$; $\left(\frac{1}{3}x^2\right)' = \frac{1}{3} \cdot 2x = \frac{2}{3}x$.
- Vậy $R'(x) = 25 - \frac{2}{3}x$.

**b)** Đơn vị thứ 37 → $x_0 = 37 - 1 = 36$.

- Ước tính: $C'(36) = \frac{1}{4} \cdot 36 + 3 = 9 + 3 = 12$ đô la.
- Thực tế: $C(37) = \frac{1}{8} \cdot 37^2 + 3 \cdot 37 + 98 = \frac{1369}{8} + 111 + 98 = 171.125 + 209 = 380.125$.
- $C(36) = \frac{1}{8} \cdot 36^2 + 3 \cdot 36 + 98 = \frac{1296}{8} + 108 + 98 = 162 + 206 = 368$.
- $C(37) - C(36) = 380.125 - 368 = 12.125 \approx 12.13$ đô la.

**c)** Vẫn $x_0 = 36$.

- Ước tính: $R'(36) = 25 - \frac{2}{3} \cdot 36 = 25 - 24 = 1$ đô la.
- Thực tế: $R(37) = \frac{1}{3}(75 \cdot 37 - 37^2) = \frac{1}{3}(2775 - 1369) = \frac{1406}{3} \approx 468.67$.
- $R(36) = \frac{1}{3}(75 \cdot 36 - 36^2) = \frac{1}{3}(2700 - 1296) = \frac{1404}{3} = 468$.
- $R(37) - R(36) = \frac{1406 - 1404}{3} = \frac{2}{3} \approx 0.67$ đô la.

Nhận xét: giá trị cận biên khá sát giá trị thực tế (12 so với 12.13; 1 so với 0.67).

**Lỗi dễ mắc:** thay $x_0 = 37$ (sai, phải là 36); đạo hàm giá $p(x)$ thay cho doanh thu $R(x)$; chỉ tính ước tính mà quên phần thực tế.
:::
::::

:::: cau Câu 21 · Ví dụ 2, Bài 3 · 📖 Ví dụ bài giảng
Quentin là giám đốc kinh doanh của một công ty sản xuất máy ảnh kỹ thuật số. Anh ước tính rằng, nếu $x$ trăm chiếc máy ảnh được sản xuất thì tổng lợi nhuận sẽ là $P$ nghìn đô la, với: $P(x) = -0.0035x^3 + 0.07x^2 + 25x - 200$. Quentin định sử dụng lợi nhuận cận biên để đưa ra quyết định sản xuất trong tương lai.

- a) Tìm hàm lợi nhuận cận biên.
- b) Mức sản xuất hiện tại là $x = 10$ (tương ứng 1,000 máy ảnh). Dựa vào lợi nhuận cận biên ở mức sản xuất này, Quentin nên tăng hay giảm mức sản xuất để tăng lợi nhuận?
- c) Quentin nên quyết định như thế nào nếu mức sản xuất hiện tại là $x = 80$?

::: giai
**Kết quả:** a) $P'(x) = -0.0105x^2 + 0.14x + 25$. b) $P'(10) = 25.35 > 0$: nên tăng sản xuất. c) $P'(80) = -31 < 0$: nên giảm sản xuất.

**Cách giải từng bước:**

**a)** Đạo hàm từng số hạng:

- $(-0.0035x^3)' = -0.0035 \cdot 3x^2 = -0.0105x^2$.
- $(0.07x^2)' = 0.07 \cdot 2x = 0.14x$.
- $(25x)' = 25$; $(-200)' = 0$.
- $P'(x) = -0.0105x^2 + 0.14x + 25$ (nghìn đô la/ trăm chiếc).

**b)** Thay $x = 10$, $x^2 = 100$:

$$
P'(10) = -0.0105 \cdot 100 + 0.14 \cdot 10 + 25 = -1.05 + 1.4 + 25 = 25.35
$$

$P'(10) > 0$: sản xuất thêm 1 trăm chiếc thì lợi nhuận tăng khoảng 25.35 nghìn đô la. Quentin nên **tăng** sản xuất.

**c)** Thay $x = 80$, $x^2 = 6400$:

$$
P'(80) = -0.0105 \cdot 6400 + 0.14 \cdot 80 + 25 = -67.2 + 11.2 + 25 = -31
$$

$P'(80) < 0$: sản xuất thêm 1 trăm chiếc thì lợi nhuận giảm khoảng 31 nghìn đô la. Quentin nên **giảm** sản xuất.

![Lợi nhuận cận biên tại x = 10 và x = 80](../hinh/b03-loi-nhuan-can-bien.png)

*Nhìn vào đâu: tại $x = 10$ tiếp tuyến (xanh lá) đi lên, đường lợi nhuận còn đang tăng nên làm thêm có lợi. Tại $x = 80$ tiếp tuyến (đỏ) đi xuống, đường lợi nhuận đã qua đỉnh và đang giảm nên phải giảm sản xuất.*

**Lỗi dễ mắc:** nhân sai hệ số khi đạo hàm ($-0.0035 \cdot 3 = -0.0105$, $0.07 \cdot 2 = 0.14$); nhìn dấu của $P(x)$ thay vì dấu của $P'(x)$ để quyết định; quên đơn vị "nghìn đô la/ trăm chiếc".
:::
::::

:::: cau Câu 127 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Tổng chi phí để sản xuất $x$ đơn vị một loại hàng hóa là $C(x) = \dfrac{x^3}{3} + 2x^2 + 10$ (đô-la). Mức chi phí để sản xuất ra đơn vị hàng hoá thứ 31 xấp xỉ là:

::: pa
- A. 1,020 (đô-la/đơn vị)
- B. 1,120 (đô-la /đơn vị)
- C. 1,220 (đô-la /đơn vị)
- D. 1,320 (đô-la /đơn vị)
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Chữ "xấp xỉ" → dùng chi phí cận biên. Đơn vị thứ 31 → $x_0 = 31 - 1 = 30$.
2. Đạo hàm: $\left(\dfrac{x^3}{3}\right)' = \dfrac{3x^2}{3} = x^2$; $(2x^2)' = 4x$; $(10)' = 0$. Vậy $C'(x) = x^2 + 4x$.
3. Thay số: $C'(30) = 30^2 + 4 \cdot 30 = 900 + 120 = 1020$.
4. Chi phí sản xuất đơn vị thứ 31 khoảng 1,020 đô-la.

**Vì sao các phương án khác sai:**

- B, C, D (1,120; 1,220; 1,320) lần lượt lớn hơn đáp án đúng 100, 200, 300, không ứng với cách tính đúng nào. Nếu nhầm $x_0 = 31$ ta được $C'(31) = 961 + 124 = 1085$; nếu tính thực tế $C(31) - C(30) \approx 1052.33$. Cả hai số này đều không có trong phương án, nên gặp số "lạ" là dấu hiệu đã tính nhầm, cần làm lại.

**Lỗi dễ mắc:** thay $x = 31$ thay vì 30; giữ lại hằng số 10 sau khi đạo hàm (đạo hàm của hằng số bằng 0).
:::
::::

:::: cau Câu 128 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Cho hàm cầu đối với một loại hàng hóa là $p(x) = \dfrac{5 + 8x}{4 + x}$ (đô-la). Hàm doanh thu cận biên là:

::: pa
- A. $\dfrac{8x^2 - 63x + 20}{(4 + x)^2}$ (đô-la /đơn vị)
- B. $\dfrac{8x^2 - 64x + 20}{(4 + x)^2}$ (đô-la /đơn vị)
- C. $\dfrac{8x^2 + 63x + 20}{(4 + x)^2}$ (đô-la /đơn vị)
- D. $\dfrac{8x^2 + 64x + 20}{(4 + x)^2}$ (đô-la /đơn vị)
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Hàm cầu cho giá $p(x)$. Doanh thu $R(x) = x \cdot p(x) = \dfrac{x(5 + 8x)}{4 + x} = \dfrac{8x^2 + 5x}{4 + x}$.
2. Dùng quy tắc thương. Tử $N = 8x^2 + 5x$, nên $N' = 16x + 5$. Mẫu $D = 4 + x$, nên $D' = 1$.
3. Công thức:

$$
R'(x) = \frac{N' \cdot D - N \cdot D'}{D^2} = \frac{(16x + 5)(4 + x) - (8x^2 + 5x) \cdot 1}{(4 + x)^2}
$$

4. Khai triển: $(16x + 5)(4 + x) = 16x \cdot 4 + 16x \cdot x + 5 \cdot 4 + 5 \cdot x = 64x + 16x^2 + 20 + 5x = 16x^2 + 69x + 20$.
5. Trừ: $16x^2 + 69x + 20 - 8x^2 - 5x = 8x^2 + 64x + 20$.
6. $R'(x) = \dfrac{8x^2 + 64x + 20}{(4 + x)^2}$.

**Vì sao các phương án khác sai:**

- A ($-63x$): vừa sai dấu vừa sai hệ số, thường do khai triển $(16x+5)(4+x)$ sai thành $69x$ rồi trừ nhầm thành $69x - 5x - \ldots$, hoặc chép sai dấu.
- B ($-64x$): đúng hệ số nhưng sai dấu; số hạng $64x$ là tổng của $64x + 5x - 5x$, đều cùng dấu dương.
- C ($+63x$): sai hệ số một đơn vị, do cộng nhầm $64x + 5x = 69x$ hoặc $69x - 5x$ thành 63.

**Lỗi dễ mắc:** đạo hàm giá $p(x)$ (đó là đạo hàm của giá, chưa phải doanh thu cận biên); quên nhân $x$ trước khi đạo hàm.
:::
::::

:::: cau Câu 197 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Cho hàm cầu đối với một loại hàng hóa là $p(x) = \dfrac{5+8x}{4+x}$ (đô-la). Hàm doanh thu cận biên là:

::: pa
- A. $\dfrac{8x^2-63x+20}{(4+x)^2}$ (đô-la /đơn vị)
- B. $\dfrac{8x^2-64x+20}{(4+x)^2}$ (đô-la /đơn vị)
- C. $\dfrac{8x^2+63x+20}{(4+x)^2}$ (đô-la /đơn vị)
- D. $\dfrac{8x^2+64x+20}{(4+x)^2}$ (đô-la /đơn vị)
:::

::: giai
**Đáp án: D.** (Câu này giống hệt câu 128, xuất hiện lại trong bài luyện tổng hợp.)

**Cách giải từng bước:**

1. $R(x) = x \cdot p(x) = \dfrac{8x^2 + 5x}{4 + x}$.
2. Quy tắc thương: $R'(x) = \dfrac{(16x + 5)(4 + x) - (8x^2 + 5x)}{(4 + x)^2}$.
3. Tử số: $(16x + 5)(4 + x) = 16x^2 + 69x + 20$; trừ $8x^2 + 5x$ được $8x^2 + 64x + 20$.
4. $R'(x) = \dfrac{8x^2 + 64x + 20}{(4 + x)^2}$ (đô-la/đơn vị).

**Vì sao các phương án khác sai:** A, B sai dấu số hạng giữa (phải là dương), A và C sai hệ số (phải là 64, vì $64x + 5x - 5x = 64x$). Xem thêm câu 128.

**Lỗi dễ mắc:** khai triển $(16x + 5)(4 + x)$ thiếu số hạng $5x$ hoặc $64x$.
:::
::::

:::: cau Câu 129 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Tổng chi phí để sản xuất $q$ đơn vị một loại hàng hóa là $C(q) = 0.002q^3 - 0.03q^2 + 30q + 5{,}000$ đô-la. Chi phí thực tế để sản xuất đơn vị hàng hoá thứ 100 là:

::: pa
- A. 84.432 (đô-la)
- B. 83.432 (đô-la)
- C. 85.432 (đô-la)
- D. 86.432 (đô-la)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Chữ "thực tế" → không dùng đạo hàm, tính $C(100) - C(99)$.
2. Lũy thừa: $100^3 = 1{,}000{,}000$; $100^2 = 10{,}000$; $99^2 = 9{,}801$; $99^3 = 9{,}801 \cdot 99 = 970{,}299$.
3. $C(100) = 0.002 \cdot 1{,}000{,}000 - 0.03 \cdot 10{,}000 + 30 \cdot 100 + 5{,}000 = 2{,}000 - 300 + 3{,}000 + 5{,}000 = 9{,}700$.
4. $C(99) = 0.002 \cdot 970{,}299 - 0.03 \cdot 9{,}801 + 30 \cdot 99 + 5{,}000 = 1{,}940.598 - 294.03 + 2{,}970 + 5{,}000 = 9{,}616.568$.
5. $C(100) - C(99) = 9{,}700 - 9{,}616.568 = 83.432$ đô-la.

**Vì sao các phương án khác sai:**

- A (84.432), C (85.432), D (86.432): lệch đáp án đúng 1, 2, 3 đô-la. Không ứng với một phép tính đúng nào; thường do tính sai $99^3$ hoặc $99^2$.
- Nếu dùng đạo hàm: $C'(q) = 0.006q^2 - 0.06q + 30$, $C'(99) \approx 82.866$, $C'(100) = 84$. Đây là giá trị **ước tính**, không phải giá trị thực tế, và cũng không trùng phương án nào.

**Lỗi dễ mắc:** thấy "đơn vị thứ 100" là đạo hàm ngay, không để ý chữ "thực tế"; tính $99^3$ sai.
:::
::::

:::: cau Câu 238 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Chi phí để sản xuất $x$ đơn vị một loại sản phẩm là $C(x) = \dfrac{x^3}{3} + x^2 + 50$ (đô-la). Sử dụng chi phí cận biên để ước tính chi phí sản xuất đơn vị sản phẩm thứ 11 là:

::: pa
- A. 120 đô-la
- B. 140 đô-la
- C. 160 đô-la
- D. 180 đô-la
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. "Sử dụng chi phí cận biên để ước tính" → dùng $C'(x_0)$. Đơn vị thứ 11 → $x_0 = 11 - 1 = 10$.
2. $C'(x) = \dfrac{3x^2}{3} + 2x + 0 = x^2 + 2x$.
3. $C'(10) = 10^2 + 2 \cdot 10 = 100 + 20 = 120$ đô-la.

**Vì sao các phương án khác sai:**

- B (140), C (160), D (180): không ứng với phép tính đúng. Nếu nhầm thay $x = 11$: $C'(11) = 121 + 22 = 143$, gần 140 nhưng vẫn không trùng. Nếu tính thực tế: $C(11) - C(10) = \frac{1331 - 1000}{3} + 121 - 100 \approx 131.33$, cũng không có trong phương án.

**Lỗi dễ mắc:** dùng $C'(11)$ thay cho $C'(10)$.
:::
::::

:::: cau Câu 246 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Tổng chi phí của một doanh nghiệp là $C(q) = 0.003q^3 - 0.05q^2 + 40q + 8{,}000$ đô-la, trong đó $q$ là số đơn vị hàng hoá được sản xuất. Chi phí thực tế để sản xuất đơn vị hàng hoá thứ 50 là:

::: pa
- A. 56.103 (đô-la)
- B. 58.103 (đô-la)
- C. 57.103 (đô-la)
- D. 60.103 (đô-la)
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. "Thực tế" → tính $C(50) - C(49)$, không đạo hàm.
2. Lũy thừa: $50^2 = 2{,}500$; $50^3 = 125{,}000$; $49^2 = 2{,}401$; $49^3 = 2{,}401 \cdot 49 = 117{,}649$.
3. $C(50) = 0.003 \cdot 125{,}000 - 0.05 \cdot 2{,}500 + 40 \cdot 50 + 8{,}000 = 375 - 125 + 2{,}000 + 8{,}000 = 10{,}250$.
4. $C(49) = 0.003 \cdot 117{,}649 - 0.05 \cdot 2{,}401 + 40 \cdot 49 + 8{,}000 = 352.947 - 120.05 + 1{,}960 + 8{,}000 = 10{,}192.897$.
5. $C(50) - C(49) = 10{,}250 - 10{,}192.897 = 57.103$ đô-la.

**Vì sao các phương án khác sai:**

- A (56.103), B (58.103), D (60.103): lệch đáp án đúng 1, 1, 3 đô-la, thường do tính sai $49^3$ hoặc $49^2$.
- Nếu dùng đạo hàm $C'(q) = 0.009q^2 - 0.1q + 40$: $C'(49) \approx 56.709$, $C'(50) = 57.5$. Đó là **ước tính**, đề hỏi **thực tế**.

**Lỗi dễ mắc:** dùng chi phí cận biên khi đề hỏi rõ "chi phí thực tế".
:::
::::

Hai câu đề thi thật dưới đây hỏi sản phẩm hiện vật cận biên của lao động, tức đạo hàm của hàm sản xuất có căn.

![Sản phẩm hiện vật cận biên của lao động là độ dốc tiếp tuyến](../hinh/b03-mpl.png)

*Nhìn vào đâu: đường $Q = 48\sqrt{L}$ đi lên nhưng thoải dần. Tại $L = 144$, tiếp tuyến đỏ có độ dốc 2: dùng thêm 1 đơn vị lao động thì sản lượng tăng khoảng 2 đơn vị. $L$ càng lớn, độ dốc càng nhỏ (năng suất cận biên giảm dần).*

:::: cau Câu 300 · Đề thi thật 29/11/2026 — mã 26723 câu 5 · ⭐ ĐỀ THẬT
Cho hàm sản xuất ngắn hạn $Q = 20\sqrt{L}$. Giá trị sản phẩm hiện vật cận biên của lao động tại mức sử dụng $L = 100$ (đơn vị lao động) là:

::: pa
- A. 1.5
- B. 2
- C. 0.5
- D. 1
:::

::: giai
**Đáp án: D.** (Theo đáp án tham khảo của trung tâm luyện thi, tự tính khớp.)

**Cách giải từng bước:**

1. Sản phẩm hiện vật cận biên của lao động: $MPL = Q'(L)$.
2. Viết căn thành lũy thừa: $Q = 20L^{1/2}$.
3. Đạo hàm: $Q'(L) = 20 \cdot \frac{1}{2} L^{-1/2} = 10 \cdot \dfrac{1}{\sqrt{L}} = \dfrac{10}{\sqrt{L}}$.
4. Thay $L = 100$: $\sqrt{100} = 10$, nên $MPL = \dfrac{10}{10} = 1$.
5. Ý nghĩa: đang dùng 100 đơn vị lao động, dùng thêm 1 đơn vị thì sản lượng tăng khoảng 1 đơn vị.

**Vì sao các phương án khác sai:**

- A (1.5): không ứng với phép tính đúng nào.
- B (2): quên hệ số $\frac{1}{2}$ khi đạo hàm căn, ra $\dfrac{20}{\sqrt{100}} = 2$.
- C (0.5): chia 2 hai lần, ra $\dfrac{20}{4 \cdot 10} = 0.5$.

**Lỗi dễ mắc:** quên $\frac{1}{2}$ trong $(\sqrt{L})' = \dfrac{1}{2\sqrt{L}}$; tính sản phẩm bình quân $\dfrac{Q}{L} = \dfrac{200}{100} = 2$ (đó không phải cận biên).
:::
::::

:::: cau Câu 310 · Đề thi thật 29/11/2026 — mã 26724 câu 5; đề thi thật 12/12/2026 — mã 26723 câu 5 · ⭐ ĐỀ THẬT
Cho hàm sản xuất ngắn hạn $Q = 48\sqrt{L}$. Giá trị sản phẩm hiện vật cận biên của lao động tại mức sử dụng $L = 144$ (đơn vị lao động) là:

::: pa
- A. 1.5
- B. 2.5
- C. 1
- D. 2
:::

::: giai
**Đáp án: D.** (Theo đáp án tham khảo của trung tâm luyện thi, tự tính khớp.)

**Cách giải từng bước:**

1. $MPL = Q'(L)$, với $Q = 48L^{1/2}$.
2. $Q'(L) = 48 \cdot \frac{1}{2} L^{-1/2} = \dfrac{24}{\sqrt{L}}$.
3. $\sqrt{144} = 12$ (vì $12 \cdot 12 = 144$).
4. $MPL = \dfrac{24}{12} = 2$.

**Vì sao các phương án khác sai:**

- A (1.5), B (2.5): không ứng với phép tính đúng nào.
- C (1): chia 2 hai lần, ra $\dfrac{48}{4 \cdot 12} = 1$.
- Quên hệ số $\frac{1}{2}$ sẽ ra $\dfrac{48}{12} = 4$; tính sản phẩm bình quân $\dfrac{Q}{L} = \dfrac{48 \cdot 12}{144} = 4$. Số 4 không có trong phương án, gặp số này là biết đã sai.

**Lỗi dễ mắc:** quên $\frac{1}{2}$; nhầm $\sqrt{144}$ thành 14 hay 72.
:::
::::

### Lỗi hay gặp

- Đơn vị thứ $k$: "ước tính bằng cận biên" thì thay $x = k - 1$ vào $C'(x)$; thay $x = k$ là sai.
- Nhầm "ước tính" (dùng $C'(k - 1)$) với "thực tế" (tính $C(k) - C(k - 1)$).
- Doanh thu cận biên là đạo hàm của $R(x) = x \cdot p(x)$, không phải đạo hàm của $p(x)$.
- Đạo hàm $a\sqrt{L}$ là $\dfrac{a}{2\sqrt{L}}$: hay quên chia 2.

::: luyen Luyện thêm dạng 3.1 (bài biên soạn)
**Câu L-3.1.1.** Chi phí sản xuất $x$ đơn vị là $C(x) = \dfrac{x^3}{3} + 3x^2 + 20$ (đô la). Dùng chi phí cận biên, ước tính chi phí sản xuất đơn vị thứ 21 là:

- A. $520$ đô la
- B. $567$ đô la
- C. $543{,}33$ đô la
- D. $194{,}33$ đô la

**Đáp án:** A.

1. $C'(x) = x^2 + 6x$.
2. Đơn vị thứ 21 ứng với $x = 21 - 1 = 20$.
3. $C'(20) = 400 + 120 = 520$ đô la.

Nhiễu: B thay $x = 21$; C là chi phí thực tế $C(21) - C(20)$ (đề hỏi ước tính); D là chi phí bình quân $\frac{C(20)}{20}$.

**Câu L-3.1.2.** Cho hàm sản xuất ngắn hạn $Q = 30\sqrt{L}$. Sản phẩm hiện vật cận biên của lao động tại $L = 36$ là:

- A. $5$
- B. $180$
- C. $2{,}5$
- D. $1{,}25$

**Đáp án:** C.

1. $Q = 30L^{1/2} \Rightarrow Q'(L) = 30 \cdot \dfrac{1}{2}L^{-1/2} = \dfrac{15}{\sqrt{L}}$.
2. $\sqrt{36} = 6$.
3. $Q'(36) = \dfrac{15}{6} = 2{,}5$.

Nhiễu: A quên chia 2 ($\frac{30}{6}$); B là sản lượng $Q(36)$; D chia 2 hai lần.
:::

## Dạng 3.2. Xấp xỉ bằng số gia, thay đổi phần trăm và vi phân

::: kien_thuc
**Số gia là gì?** "Số gia" là lượng thay đổi. Ký hiệu $\Delta$ (đọc là "đen-ta") nghĩa là "mức thay đổi của". Nếu $x$ đổi từ 40 lên 40.5 thì $\Delta x = 40.5 - 40 = 0.5$. Nếu chi phí đổi từ 5,010 lên 5,133.25 thì $\Delta C = 123.25$.

**Ý tưởng chính.** Đạo hàm $f'(x_0)$ cho biết: khi $x$ tăng 1 đơn vị thì $f$ tăng khoảng $f'(x_0)$ đơn vị. Vậy khi $x$ tăng $\Delta x$ đơn vị (một lượng nhỏ) thì $f$ tăng khoảng $f'(x_0) \cdot \Delta x$. Đây là phần mở rộng của Dạng 3.1 (ở đó $\Delta x = 1$).

Ví dụ nhỏ: $f(x) = x^2$, $x_0 = 10$, $\Delta x = 0.1$. Ta có $f'(x) = 2x$, $f'(10) = 20$, nên $\Delta f \approx 20 \cdot 0.1 = 2$. Tính thật: $f(10.1) - f(10) = 102.01 - 100 = 2.01$. Rất gần.

**Dùng hai chiều:**

- Biết $\Delta x$, tìm $\Delta f$: nhân.
- Biết $\Delta f$ (muốn đầu ra tăng bao nhiêu), tìm $\Delta x$ (đầu vào cần tăng bao nhiêu): chia, $\Delta x \approx \dfrac{\Delta f}{f'(x_0)}$.

**Đổi đơn vị trước khi thay số.** Đây là chỗ đề hay gài bẫy nhất:

- "$q$ trăm đơn vị", sản lượng 4,000 đơn vị → $q_0 = 40$; tăng 50 đơn vị → $\Delta q = 0.5$; giảm 73 đơn vị → $\Delta q = -0.73$.
- "$t$ năm kể từ năm 2005", năm 2013 → $t_0 = 2013 - 2005 = 8$. Quý 1 = 3 tháng = $\frac{3}{12} = 0.25$ năm. Nửa năm = 0.5 năm. Một tháng = $\frac{1}{12}$ năm.
- "Năm thứ ba" bắt đầu khi đã hết 2 năm → $t_0 = 2$.

**Thay đổi phần trăm.** Thay đổi 5 đơn vị là nhiều hay ít? Tùy giá trị ban đầu. Vì vậy người ta chia cho giá trị ban đầu rồi nhân 100 để ra phần trăm. Ví dụ GDP 304 tỷ tăng 5.25 tỷ thì tăng $\frac{5.25}{304} \cdot 100 \approx 1.73$ phần trăm.

**Vi phân.** Đặt $dx = \Delta x$ và $dy = f'(x) \cdot dx$. Biểu thức $dy$ gọi là **vi phân** của $y$. Đề hỏi "viết biểu thức vi phân" thì chỉ cần tính đạo hàm rồi nhân thêm $dx$.

**Đạo hàm của đạo hàm.** Đề có thể hỏi "tốc độ thay đổi của dân số thay đổi bao nhiêu". "Tốc độ thay đổi của dân số" là $P'(t)$. Mức thay đổi của $P'(t)$ thì ước tính bằng đạo hàm của nó, tức đạo hàm cấp hai $P''(t)$: $\Delta P' \approx P''(t_0) \cdot \Delta t$.
:::

::: cong_thuc
**Công thức xấp xỉ bằng số gia** ($\Delta x$ nhỏ):

$$
\Delta f = f(x_0 + \Delta x) - f(x_0) \approx f'(x_0) \cdot \Delta x
$$

- $x_0$: giá trị hiện tại của biến; $\Delta x$: mức thay đổi của biến (âm nếu giảm).
- Chiều ngược: $\Delta x \approx \dfrac{\Delta f}{f'(x_0)}$.

**Thay đổi phần trăm:**

$$
\text{Phần trăm thay đổi của } Q \approx 100 \cdot \frac{Q'(x_0) \cdot \Delta x}{Q(x_0)}
$$

- Tử: mức thay đổi ước tính. Mẫu: giá trị của hàm **tại điểm ban đầu** $x_0$.

**Vi phân:**

$$
dx = \Delta x, \qquad dy = f'(x)\, dx \approx \Delta y
$$
:::

::: nhan_dien
- **Từ khóa:** "tăng thêm bao nhiêu nếu …", "ước lượng", "sử dụng giải tích", "công thức xấp xỉ số gia", "phần trăm thay đổi", "biểu thức vi phân", "cần bổ sung bao nhiêu để … tăng thêm …".
- **Đề yêu cầu:** mức thay đổi tuyệt đối ($\Delta f$), lượng đầu vào cần thay đổi ($\Delta x$), phần trăm thay đổi, hoặc biểu thức $df$.
- **Các bước:**
  1. Đổi đơn vị, xác định $x_0$ và $\Delta x$ (hoặc $\Delta f$).
  2. Tính đạo hàm $f'(x)$.
  3. Thay $x_0$ được $f'(x_0)$. Nếu hỏi phần trăm, tính thêm $f(x_0)$.
  4. Nhân $f'(x_0) \cdot \Delta x$ (hoặc chia nếu tìm $\Delta x$; nhân 100 rồi chia $f(x_0)$ nếu hỏi phần trăm).
  5. Kết luận tăng hay giảm theo dấu.
:::

::: vi_du
**Ví dụ 1 (dễ).** $C(q) = q^2 + 4q$. Đang ở $q_0 = 10$, tăng lên 10.2. Ước tính $\Delta C$.

- $\Delta q = 10.2 - 10 = 0.2$.
- $C'(q) = 2q + 4$, $C'(10) = 24$.
- $\Delta C \approx 24 \cdot 0.2 = 4.8$.

**Ví dụ 2 (chiều ngược).** $Q(L) = 10\sqrt{L}$, đang dùng $L_0 = 25$. Cần tăng sản lượng 2 đơn vị thì phải thêm bao nhiêu lao động?

- $Q'(L) = \dfrac{10}{2\sqrt{L}} = \dfrac{5}{\sqrt{L}}$, $Q'(25) = \dfrac{5}{5} = 1$.
- $\Delta L \approx \dfrac{\Delta Q}{Q'(25)} = \dfrac{2}{1} = 2$ đơn vị lao động.

**Ví dụ 3 (phần trăm).** $N(t) = 2t + 100$, $t_0 = 5$, $\Delta t = 0.5$.

- $N'(t) = 2$; $N(5) = 110$.
- Phần trăm thay đổi $\approx 100 \cdot \dfrac{2 \cdot 0.5}{110} = \dfrac{100}{110} \approx 0.91$ phần trăm.
:::

![Vi phân dy và số gia Δy](../hinh/b03-vi-phan.png)

*Nhìn vào đâu: với $f(x) = x^3 - 7x^2 + 2$, từ $x = 6$ đi sang phải $dx = 1$. Mũi tên đỏ là $dy = f'(6) \cdot dx = 24$ (đi theo tiếp tuyến), mũi tên xanh lá là $\Delta y = 36$ (đi theo đường cong). $dx$ càng nhỏ thì hai mũi tên càng gần nhau; trong bài tập kinh tế $\Delta x$ thường nhỏ (0.25, 0.5) nên $dy \approx \Delta y$ rất sát. Ở đây cố ý lấy $dx = 1$ cho dễ nhìn thấy hai mũi tên.*

### Giải toàn bộ câu ngân hàng thuộc dạng 3.2 (8 câu)

:::: cau Câu 22 · Ví dụ 3, Bài 3 · 📖 Ví dụ bài giảng
Giả sử tổng chi phí để sản xuất $q$ trăm đơn vị một loại hàng hóa là $C$ nghìn đô la, với: $C(q) = 3q^2 + 5q + 10$. Nếu mức sản xuất hiện tại là 4,000 đơn vị hàng hóa thì tổng chi phí sẽ tăng thêm bao nhiêu nếu 4,050 đơn vị hàng hóa được sản xuất?

::: giai
**Kết quả:** tổng chi phí tăng thêm khoảng 122.5 nghìn đô la.

**Cách giải từng bước:**

1. Công thức: $\Delta C \approx C'(q_0) \cdot \Delta q$.
2. Đổi đơn vị ($q$ tính bằng trăm đơn vị): $q_0 = \dfrac{4000}{100} = 40$; $q_1 = \dfrac{4050}{100} = 40.5$; $\Delta q = 40.5 - 40 = 0.5$.
3. Đạo hàm: $C'(q) = 3 \cdot 2q + 5 + 0 = 6q + 5$.
4. Thay số: $C'(40) = 6 \cdot 40 + 5 = 240 + 5 = 245$.
5. $\Delta C \approx 245 \cdot 0.5 = 122.5$ nghìn đô la.

Kiểm tra (không bắt buộc): $C(40.5) = 3 \cdot 1640.25 + 202.5 + 10 = 5133.25$; $C(40) = 4800 + 200 + 10 = 5010$; hiệu thật $= 123.25$, rất gần 122.5.

**Lỗi dễ mắc:** lấy $\Delta q = 50$ (quên đổi sang trăm đơn vị) ra 12,250; thay $q = 4000$ vào $C'(q)$.
:::
::::

:::: cau Câu 23 · Ví dụ 4, Bài 3 · 📖 Ví dụ bài giảng
Sản lượng hàng ngày của một nhà máy là $Q(L) = 900L^{1/3}$ đơn vị, trong đó $L$ là quy mô lao động, được đo bằng số giờ làm việc của công nhân. Hiện tại, nhà máy đang sử dụng 1,000 giờ làm việc của công nhân mỗi ngày. Sử dụng giải tích toán học để ước lượng số giờ làm việc cần bổ sung để sản lượng hàng ngày tăng thêm 15 đơn vị.

::: giai
**Kết quả:** cần bổ sung khoảng 5 giờ làm việc mỗi ngày.

**Cách giải từng bước:**

1. Đây là chiều ngược: biết $\Delta Q = 15$, tìm $\Delta L$. Từ $\Delta Q \approx Q'(L_0) \cdot \Delta L$ suy ra $\Delta L \approx \dfrac{\Delta Q}{Q'(L_0)}$.
2. $L_0 = 1000$.
3. Đạo hàm: $Q'(L) = 900 \cdot \frac{1}{3} L^{\frac{1}{3} - 1} = 300 L^{-2/3} = \dfrac{300}{L^{2/3}}$.
4. Tính $1000^{2/3} = (\sqrt[3]{1000})^2 = 10^2 = 100$ (vì $10 \cdot 10 \cdot 10 = 1000$).
5. $Q'(1000) = \dfrac{300}{100} = 3$.
6. $15 \approx 3 \cdot \Delta L \Rightarrow \Delta L \approx \dfrac{15}{3} = 5$ giờ.

**Lỗi dễ mắc:** nhân thay vì chia ($15 \cdot 3 = 45$); tính $1000^{-2/3}$ thành $\frac{1}{10}$ (đúng là $\frac{1}{100}$); quên hệ số $\frac{1}{3}$ khi đạo hàm.
:::
::::

:::: cau Câu 24 · Ví dụ 5, Bài 3 · 📖 Ví dụ bài giảng
Giả sử $t$ năm sau kể từ năm 2005, GDP của một quốc gia là: $N(t) = t^2 + 5t + 200$ tỷ đô la. Sử dụng giải tích toán học để ước lượng phần trăm thay đổi của GDP trong quý 1 năm 2013.

::: giai
**Kết quả:** GDP tăng khoảng 1.73 phần trăm.

**Cách giải từng bước:**

1. Công thức: phần trăm thay đổi $\approx 100 \cdot \dfrac{N'(t_0) \cdot \Delta t}{N(t_0)}$.
2. Mốc thời gian: đầu năm 2013 cách năm 2005 là $2013 - 2005 = 8$ năm → $t_0 = 8$. Quý 1 là 3 tháng → $\Delta t = \frac{3}{12} = 0.25$ năm.
3. Đạo hàm: $N'(t) = 2t + 5$. Thay số: $N'(8) = 16 + 5 = 21$ (tỷ đô la/ năm).
4. Giá trị gốc: $N(8) = 8^2 + 5 \cdot 8 + 200 = 64 + 40 + 200 = 304$.
5. Phần trăm thay đổi:

$$
100 \cdot \frac{21 \cdot 0.25}{304} = \frac{525}{304} \approx 1.73
$$

**Lỗi dễ mắc:** lấy $t_0 = 2013$ hoặc $t_0 = 9$; lấy $\Delta t = 1$ hoặc $\Delta t = 3$ (tháng) thay vì 0.25 năm; quên chia cho $N(8)$ (ra 5.25 tỷ đô la là thay đổi tuyệt đối, chưa phải phần trăm).
:::
::::

:::: cau Câu 25 · Ví dụ 6, Bài 3 · 📖 Ví dụ bài giảng
Viết biểu thức vi phân của hàm: $f(x) = x^3 - 7x^2 + 2$

::: giai
**Kết quả:** $df = (3x^2 - 14x)\,dx$.

**Cách giải từng bước:**

1. Công thức: $df = f'(x)\, dx$.
2. Đạo hàm từng số hạng: $(x^3)' = 3x^2$; $(-7x^2)' = -7 \cdot 2x = -14x$; $(2)' = 0$.
3. $f'(x) = 3x^2 - 14x$.
4. Nhân thêm $dx$: $df = (3x^2 - 14x)\,dx$.

Hình minh họa vi phân ở đầu dạng 3.2 vẽ đúng hàm này tại $x = 6$.

**Lỗi dễ mắc:** chỉ viết $f'(x) = 3x^2 - 14x$ mà quên nhân $dx$ (đó mới là đạo hàm, chưa phải vi phân).
:::
::::

:::: cau Câu 130 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Một doanh nghiệp sản xuất có tổng doanh thu hàng tháng là $R(q) = 350q - 0.04q^2$ (đô-la) khi $q$ trăm đơn vị hàng hoá được sản xuất mỗi tháng. Hiện tại, doanh nghiệp đang sản xuất 7,000 đơn vị hàng hoá mỗi tháng và có kế hoạch giảm mức sản xuất hàng tháng đi 73 đơn vị. Sử dụng công thức xấp xỉ số gia, mức thay đổi của tổng doanh thu hàng tháng được ước tính sẽ:

::: pa
- A. giảm 253.412 (đô-la)
- B. giảm 252.412 (đô-la)
- C. giảm 251.412 (đô-la)
- D. giảm 254.412 (đô-la)
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Công thức: $\Delta R \approx R'(q_0) \cdot \Delta q$.
2. Đổi đơn vị ($q$ là trăm đơn vị): $q_0 = \dfrac{7000}{100} = 70$. Giảm 73 đơn vị → $\Delta q = -\dfrac{73}{100} = -0.73$ (dấu âm vì giảm).
3. Đạo hàm: $R'(q) = 350 - 0.04 \cdot 2q = 350 - 0.08q$.
4. $R'(70) = 350 - 0.08 \cdot 70 = 350 - 5.6 = 344.4$.
5. $\Delta R \approx 344.4 \cdot (-0.73) = -251.412$, tức doanh thu giảm khoảng 251.412 đô-la.

**Vì sao các phương án khác sai:**

- A (253.412), B (252.412), D (254.412): lệch 1 đến 3 đô-la so với đáp án đúng, thường do tính sai $R'(70)$ (ví dụ $0.08 \cdot 70$) hoặc nhân sai. Không phương án nào ứng với một cách hiểu khác của đề.
- Nếu quên đổi đơn vị ($\Delta q = -73$) sẽ ra giảm khoảng 25,141.2, quá xa các phương án: dấu hiệu đã quên đổi.

**Lỗi dễ mắc:** quên đổi 7,000 thành 70 và 73 thành 0.73; quên dấu âm rồi kết luận "tăng".
:::
::::

:::: cau Câu 131 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Mức thuế tài sản trung bình đối với một căn hộ ba phòng ngủ ở một khu vực là $T(x) = 40x^{3/2} + 60x + 2{,}400$ (đô-la), trong đó $x$ là số năm kể từ năm 2010. Phần trăm thay đổi của thuế tài sản trong nửa đầu năm 2023 ước tính là:

::: pa
- A. 7.32%
- B. 2.17%
- C. 2.73%
- D. 7.23%
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Công thức: phần trăm thay đổi $\approx 100 \cdot \dfrac{T'(x_0) \cdot \Delta x}{T(x_0)}$.
2. Mốc: đầu năm 2023 → $x_0 = 2023 - 2010 = 13$. Nửa đầu năm → $\Delta x = 0.5$.
3. Đạo hàm: $(40x^{3/2})' = 40 \cdot \frac{3}{2} x^{\frac{3}{2} - 1} = 60x^{1/2} = 60\sqrt{x}$; $(60x)' = 60$; $(2400)' = 0$. Vậy $T'(x) = 60\sqrt{x} + 60$.
4. $\sqrt{13} \approx 3.6056$, nên $T'(13) \approx 60 \cdot 3.6056 + 60 \approx 216.33 + 60 = 276.33$.
5. $13^{3/2} = 13 \cdot \sqrt{13} \approx 13 \cdot 3.6056 \approx 46.872$, nên $T(13) \approx 40 \cdot 46.872 + 60 \cdot 13 + 2400 \approx 1874.88 + 780 + 2400 = 5054.88$.
6. Phần trăm thay đổi:

$$
100 \cdot \frac{276.33 \cdot 0.5}{5054.88} \approx \frac{13816.5}{5054.88} \approx 2.73
$$

**Vì sao các phương án khác sai:**

- A (7.32%), D (7.23%): không ứng với phép tính đúng nào; là số đảo chữ số của 2.73 và 2.37 để gây nhiễu.
- B (2.17%): không ứng với phép tính đúng nào.
- Nếu quên nhân $\Delta x = 0.5$ sẽ ra khoảng 5.47 (tốc độ phần trăm của cả năm), cũng không có trong phương án.

**Lỗi dễ mắc:** lấy $x_0 = 2023$ hoặc $x_0 = 14$; quên nhân 0.5; tính $13^{3/2}$ sai (nhớ $x^{3/2} = x \cdot \sqrt{x}$).
:::
::::

:::: cau Câu 208 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Mức thuế tài sản trung bình đối với một căn hộ ba phòng ngủ ở một khu vực là $T(x) = 40x^{3/2} + 60x + 2{,}400$ (đô-la), trong đó $x$ là số năm kể từ năm 2010. Phần trăm thay đổi của thuế tài sản trong nửa đầu năm 2023 ước tính là:

::: pa
- A. 7.32%
- B. 2.17%
- C. 2.73%
- D. 7.23%
:::

::: giai
**Đáp án: C.** (Câu này giống hệt câu 131.)

**Cách giải từng bước:**

1. $x_0 = 2023 - 2010 = 13$; $\Delta x = 0.5$.
2. $T'(x) = 60\sqrt{x} + 60$, nên $T'(13) \approx 60 \cdot 3.6056 + 60 \approx 276.33$.
3. $T(13) = 40 \cdot 13\sqrt{13} + 780 + 2400 \approx 1874.88 + 780 + 2400 = 5054.88$.
4. Tốc độ thay đổi phần trăm mỗi năm: $100 \cdot \dfrac{276.33}{5054.88} \approx 5.467$.
5. Cho nửa năm: $5.467 \cdot 0.5 \approx 2.73$ phần trăm.

**Vì sao các phương án khác sai:** A, B, D không ứng với phép tính đúng nào (xem câu 131). Quên nhân 0.5 ra khoảng 5.47, không có trong phương án.

**Lỗi dễ mắc:** quên nhân $\Delta x = 0.5$; đạo hàm $x^{3/2}$ sai.
:::
::::

:::: cau Câu 133 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Một dự án về dân số ước lượng được rằng, $t$ năm sau kể từ thời điểm hiện tại, dân số của một khu vực là $P(t) = -t^3 + 8t^2 + 52t + 300$ (nghìn người). Tốc độ thay đổi của dân số thay đổi xấp xỉ bao nhiêu trong tháng đầu tiên của năm thứ ba?

::: pa
- A. Tăng 0.33 (nghìn người/ năm$^2$)
- B. Tăng 0.43 (nghìn người/ năm$^2$)
- C. Tăng 0.53 (nghìn người/ năm$^2$)
- D. Tăng 0.23 (nghìn người/ năm$^2$)
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Đọc kỹ: đề hỏi mức thay đổi của **tốc độ thay đổi** dân số. Tốc độ thay đổi dân số là $P'(t)$. Mức thay đổi của $P'(t)$ ước tính bằng $\Delta P' \approx P''(t_0) \cdot \Delta t$.
2. Đạo hàm cấp một: $P'(t) = -3t^2 + 16t + 52$.
3. Đạo hàm cấp hai (đạo hàm tiếp $P'$): $P''(t) = -6t + 16$.
4. Mốc: năm thứ ba bắt đầu khi đã qua năm thứ nhất và năm thứ hai → $t_0 = 2$. Tháng đầu tiên → $\Delta t = \frac{1}{12}$ năm.
5. $P''(2) = -6 \cdot 2 + 16 = -12 + 16 = 4$.
6. $\Delta P' \approx 4 \cdot \frac{1}{12} = \frac{1}{3} \approx 0.33$, dương nên tăng 0.33 nghìn người/ năm$^2$.

**Vì sao các phương án khác sai:**

- B (0.43), C (0.53), D (0.23): không ứng với phép tính đúng nào.
- Lấy nhầm $t_0 = 3$: $P''(3) = -2$, ra giảm khoảng 0.17. Quên chia 12: ra 4. Các số này không có trong phương án.

**Lỗi dễ mắc:** dùng $P'(t)$ thay cho $P''(t)$; hiểu "năm thứ ba" là $t = 3$; quên đổi 1 tháng thành $\frac{1}{12}$ năm.
:::
::::

### Lỗi hay gặp

- Không đổi đơn vị: $q$ tính bằng trăm đơn vị mà giảm 50 đơn vị thì $\Delta q = -0{,}5$, không phải $-50$.
- Quên dấu của $\Delta$: giảm sản lượng thì $\Delta q$ âm.
- Phần trăm thay đổi là $100 \cdot \dfrac{f'(x_0)\,\Delta x}{f(x_0)}$: hay quên nhân $\Delta x$ (quý $= 0{,}25$ năm, nửa năm $= 0{,}5$, tháng $= \frac{1}{12}$).

::: luyen Luyện thêm dạng 3.2 (bài biên soạn)
**Câu L-3.2.1.** Doanh thu hàng tháng là $R(q) = 200q - 0{,}05q^2$ (đô la) khi sản xuất $q$ trăm đơn vị. Hiện sản xuất 4000 đơn vị và dự định giảm 50 đơn vị. Ước tính thay đổi doanh thu là:

- A. Tăng $98$ đô la
- B. Giảm $98$ đô la
- C. Giảm $9800$ đô la
- D. Tăng $196$ đô la

**Đáp án:** B.

1. Đổi đơn vị: $q_0 = 40$ (trăm đơn vị), $\Delta q = -0{,}5$.
2. $R'(q) = 200 - 0{,}1q$, nên $R'(40) = 200 - 4 = 196$.
3. $\Delta R \approx R'(40) \cdot \Delta q = 196 \cdot (-0{,}5) = -98$: doanh thu giảm khoảng 98 đô la.

Nhiễu: A quên dấu âm của $\Delta q$; C dùng $\Delta q = -50$ (không đổi đơn vị); D chỉ là $R'(40)$.

**Câu L-3.2.2.** GDP $t$ năm sau năm 2015 là $N(t) = t^2 + 4t + 100$ (tỷ đô la). Ước tính phần trăm thay đổi GDP trong quý 1 năm 2021 là:

- A. $10$%
- B. $0{,}83$%
- C. $2{,}41$%
- D. $2{,}5$%

**Đáp án:** D.

1. Đầu năm 2021 ứng với $t = 6$; một quý là $\Delta t = 0{,}25$.
2. $N'(t) = 2t + 4 \Rightarrow N'(6) = 16$; $N(6) = 36 + 24 + 100 = 160$.
3. Phần trăm: $100 \cdot \dfrac{16 \cdot 0{,}25}{160} = 100 \cdot \dfrac{4}{160} = 2{,}5$%.

Nhiễu: A quên nhân $\Delta t$; B dùng $\Delta t = \frac{1}{12}$ (một tháng); C thay $t = 5$.
:::

## Dạng 3.3. Đạo hàm của hàm ẩn và ứng dụng

::: kien_thuc
**Hàm ẩn là gì?** Thường ta gặp hàm viết sẵn dạng $y = \ldots$, ví dụ $y = x^2 + 1$ (gọi là hàm hiện). Nhưng có khi $x$ và $y$ chỉ được cho chung trong một phương trình, ví dụ $x^2 + y^2 = 25$ hay $y^2 + 3xy - 4x^2 = 9$. Mỗi giá trị $x$ vẫn cho ra giá trị $y$ tương ứng, nên $y$ vẫn là một hàm của $x$, chỉ là "ẩn" bên trong phương trình. Ta gọi đó là **hàm ẩn** $y = y(x)$.

**Tính $\dfrac{dy}{dx}$ mà không cần giải ra $y$.** Ta đạo hàm cả hai vế của phương trình theo $x$, và **luôn nhớ $y$ là hàm của $x$**. Vì thế mỗi khi đạo hàm một biểu thức chứa $y$, phải nhân thêm $y'$ (quy tắc hàm hợp):

- $(x^2)' = 2x$ (không có $y$, đạo hàm bình thường).
- $(y^2)' = 2y \cdot y'$ (có $y$, nhân thêm $y'$).
- $(y^3)' = 3y^2 \cdot y'$.
- $(3xy)' = 3 \cdot (x)' \cdot y + 3x \cdot (y)' = 3y + 3x \cdot y'$ (quy tắc tích).
- $(x^2 y)' = 2x \cdot y + x^2 \cdot y'$ (quy tắc tích).
- Hằng số: đạo hàm bằng 0.

Sau đó chuyển mọi số hạng có $y'$ sang một vế, các số hạng còn lại sang vế kia, đặt $y'$ làm nhân tử chung, rồi chia.

Ví dụ nhỏ: $xy = 6$. Đạo hàm hai vế: $y + x \cdot y' = 0 \Rightarrow x \cdot y' = -y \Rightarrow y' = -\dfrac{y}{x}$. Tại điểm $(2; 3)$: $y' = -\frac{3}{2}$.

**Ý nghĩa hình học.** $\dfrac{dy}{dx}$ tại một điểm là **độ dốc tiếp tuyến** của đường cong tại điểm đó.

**Ý nghĩa kinh tế.** Sản lượng $Q(x, y)$ phụ thuộc hai loại lao động $x$ và $y$. Muốn giữ sản lượng không đổi bằng mức hiện tại $Q_0$ thì $Q(x, y) = Q_0$ là một phương trình, xác định hàm ẩn $y = y(x)$. Khi tăng $x$ thêm 1 đơn vị, $y$ phải thay đổi khoảng $\Delta y \approx \dfrac{dy}{dx}$ (thường âm: tăng loại này thì giảm loại kia).

**Cách nhanh với đạo hàm riêng** (sẽ học kỹ ở Bài 10): nếu đã biết đạo hàm riêng $Q_x$ (đạo hàm theo $x$, coi $y$ là hằng số) và $Q_y$ (đạo hàm theo $y$, coi $x$ là hằng số) thì $\dfrac{dy}{dx} = -\dfrac{Q_x}{Q_y}$. Cách này cho cùng kết quả với cách đạo hàm hai vế.
:::

::: cong_thuc
**Quy tắc đạo hàm khi $y$ là hàm của $x$:**

$$
(y^n)' = n \cdot y^{n-1} \cdot y', \qquad (x^m y)' = m x^{m-1} \cdot y + x^m \cdot y'
$$

**Kết quả dạng tổng quát** (cho phương trình $F(x, y) = c$):

$$
\frac{dy}{dx} = -\frac{F_x}{F_y}
$$

- $F_x$: đạo hàm của vế trái theo $x$, coi $y$ là hằng số. $F_y$: đạo hàm theo $y$, coi $x$ là hằng số.

**Ứng dụng giữ sản lượng không đổi** ($Q(x, y) = Q_0$, tăng $x$ thêm $\Delta x = 1$):

$$
\Delta y \approx \frac{dy}{dx} = -\frac{Q_x}{Q_y}
$$
:::

::: nhan_dien
- **Từ khóa:** "hàm ẩn", "hàm $y = f(x)$ được xác định bởi phương trình …", "đạo hàm của $y$ theo $x$", "độ dốc của tiếp tuyến … tại điểm …", "tăng thêm 1 giờ … mà không làm thay đổi sản lượng (vẫn duy trì sản lượng)".
- **Đề yêu cầu:** biểu thức $y'$ theo $x$ và $y$, hoặc một số (độ dốc, số giờ thay đổi).
- **Các bước:**
  1. Đạo hàm hai vế theo $x$. Số hạng có $y$ thì nhân $y'$; tích của $x$ và $y$ dùng quy tắc tích.
  2. Gom các số hạng có $y'$ về một vế, đặt $y'$ ra ngoài.
  3. Chia để được $y'$.
  4. Nếu đề cho điểm: thay tọa độ điểm vào (có thể thay ngay sau bước 1 để đỡ tính).
  5. Bài kinh tế: tính $Q_0$ (nếu cần), $\Delta y \approx y'$, kết luận tăng/giảm theo dấu.
:::

::: vi_du
**Ví dụ 1 (dễ).** $x^2 + y^2 = 10$. Tính $y'$ tại $(1; 3)$.

- Đạo hàm: $2x + 2y \cdot y' = 0$.
- Tại $(1; 3)$: $2 + 6y' = 0 \Rightarrow 6y' = -2 \Rightarrow y' = -\frac{1}{3}$.

**Ví dụ 2 (tài liệu biên soạn).** $x^2 + xy + y^2 = 19$. Tính $\dfrac{dy}{dx}$ tại $(2; 3)$.

- Kiểm tra điểm: $4 + 6 + 9 = 19$, đúng.
- Đạo hàm: $2x + (y + x \cdot y') + 2y \cdot y' = 0$.
- Gom: $(x + 2y) \cdot y' = -(2x + y) \Rightarrow y' = -\dfrac{2x + y}{x + 2y}$.
- Tại $(2; 3)$: $y' = -\dfrac{4 + 3}{2 + 6} = -\dfrac{7}{8}$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 3.3 (7 câu)

:::: cau Câu 26 · Ví dụ 7, Bài 3 · 📖 Ví dụ bài giảng
Giả sử $y = y(x)$ là một hàm ẩn khả vi theo $x$ được xác định từ phương trình: $x^2 y + y^2 = x^3$. Tính đạo hàm $\dfrac{dy}{dx}$.

::: giai
**Kết quả:** $\dfrac{dy}{dx} = \dfrac{3x^2 - 2xy}{x^2 + 2y}$.

**Cách giải từng bước:**

1. Đạo hàm từng số hạng theo $x$ ($y$ là hàm của $x$):
   - $(x^2 y)' = 2x \cdot y + x^2 \cdot \dfrac{dy}{dx}$ (quy tắc tích).
   - $(y^2)' = 2y \cdot \dfrac{dy}{dx}$ (hàm hợp).
   - $(x^3)' = 3x^2$.
2. Phương trình sau khi đạo hàm: $2xy + x^2 \cdot \dfrac{dy}{dx} + 2y \cdot \dfrac{dy}{dx} = 3x^2$.
3. Chuyển $2xy$ sang phải: $x^2 \cdot \dfrac{dy}{dx} + 2y \cdot \dfrac{dy}{dx} = 3x^2 - 2xy$.
4. Đặt nhân tử chung: $(x^2 + 2y) \cdot \dfrac{dy}{dx} = 3x^2 - 2xy$.
5. Chia: $\dfrac{dy}{dx} = \dfrac{3x^2 - 2xy}{x^2 + 2y}$.

**Lỗi dễ mắc:** viết $(x^2 y)' = 2xy$ (thiếu $x^2 \cdot y'$); viết $(y^2)' = 2y$ (thiếu $y'$).
:::
::::

:::: cau Câu 27 · Ví dụ 8, Bài 3 · 📖 Ví dụ bài giảng
Tìm độ dốc của tiếp tuyến với đường tròn $x^2 + y^2 = 25$ tại các điểm $(3, 4)$ và $(3, -4)$.

::: giai
**Kết quả:** độ dốc tại $(3, 4)$ là $-\frac{3}{4}$; tại $(3, -4)$ là $\frac{3}{4}$.

**Cách giải từng bước:**

1. Độ dốc tiếp tuyến $= \dfrac{dy}{dx}$ tại điểm đó.
2. Đạo hàm hai vế theo $x$: $2x + 2y \cdot \dfrac{dy}{dx} = 0$ (vế phải 25 là hằng số nên đạo hàm bằng 0).
3. Giải: $2y \cdot \dfrac{dy}{dx} = -2x \Rightarrow \dfrac{dy}{dx} = -\dfrac{x}{y}$.
4. Tại $(3, 4)$: $\dfrac{dy}{dx} = -\dfrac{3}{4}$.
5. Tại $(3, -4)$: $\dfrac{dy}{dx} = -\dfrac{3}{-4} = \dfrac{3}{4}$.

![Tiếp tuyến của đường tròn tại (3; 4) và (3; −4)](../hinh/b03-duong-tron.png)

*Nhìn vào đâu: ở nửa trên, tại (3; 4) tiếp tuyến đỏ đi xuống (độ dốc âm $-\frac{3}{4}$). Ở nửa dưới, tại (3; −4) tiếp tuyến xanh lá đi lên (độ dốc dương $\frac{3}{4}$). Cùng hoành độ $x = 3$ nhưng hai điểm có độ dốc trái dấu, vì vậy công thức $y'$ phải chứa cả $y$.*

**Lỗi dễ mắc:** sai dấu khi thay $y = -4$; giải ra $y = \sqrt{25 - x^2}$ rồi đạo hàm sẽ chỉ được nửa trên đường tròn, mất điểm $(3, -4)$.
:::
::::

:::: cau Câu 28 · Ví dụ 9, Bài 3 · 📖 Ví dụ bài giảng
Daiyu quản lý một nhà máy có sản lượng hàng ngày: $Q = 2x^3 + x^2 y + y^3$ đơn vị, trong đó $x$ là số giờ lao động có kỹ năng và $y$ là số giờ lao động giản đơn được sử dụng. Lực lượng lao động hiện sử dụng gồm 30 giờ lao động có kỹ năng và 20 giờ lao động giản đơn. Daiyu muốn tăng thêm 1 giờ lao động có kỹ năng và giảm bớt một số giờ lao động giản đơn mà không làm thay đổi sản lượng, hỏi số giờ lao động giản đơn cần thay đổi là bao nhiêu?

::: giai
**Kết quả:** cần giảm khoảng 3.14 giờ lao động giản đơn.

**Cách giải từng bước:**

1. Sản lượng hiện tại: $Q(30, 20) = 2 \cdot 30^3 + 30^2 \cdot 20 + 20^3 = 2 \cdot 27000 + 900 \cdot 20 + 8000 = 54000 + 18000 + 8000 = 80000$.
2. Giữ sản lượng không đổi: $2x^3 + x^2 y + y^3 = 80000$. Phương trình này xác định hàm ẩn $y = y(x)$ quanh điểm $(30, 20)$. Tăng $x$ thêm 1 giờ ($\Delta x = 1$) thì $\Delta y \approx \dfrac{dy}{dx}$.
3. Đạo hàm hai vế theo $x$:
   - $(2x^3)' = 6x^2$.
   - $(x^2 y)' = 2xy + x^2 \cdot \dfrac{dy}{dx}$.
   - $(y^3)' = 3y^2 \cdot \dfrac{dy}{dx}$.
   - $(80000)' = 0$.
4. Được: $6x^2 + 2xy + x^2 \cdot \dfrac{dy}{dx} + 3y^2 \cdot \dfrac{dy}{dx} = 0 \Rightarrow (x^2 + 3y^2) \cdot \dfrac{dy}{dx} = -(6x^2 + 2xy)$.

$$
\frac{dy}{dx} = -\frac{6x^2 + 2xy}{x^2 + 3y^2}
$$

5. Thay $(30, 20)$: tử $6 \cdot 900 + 2 \cdot 30 \cdot 20 = 5400 + 1200 = 6600$; mẫu $900 + 3 \cdot 400 = 900 + 1200 = 2100$.
6. $\dfrac{dy}{dx} = -\dfrac{6600}{2100} = -\dfrac{22}{7} \approx -3.14$. Dấu âm: $y$ giảm khoảng 3.14 giờ.

**Lỗi dễ mắc:** quên $Q_0$ là hằng số (đạo hàm bằng 0); bỏ sót $x^2 \cdot y'$ trong $(x^2 y)'$; trả lời "tăng 3.14 giờ" (dấu âm nghĩa là giảm).
:::
::::

:::: cau Câu 132 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Cho hàm $y = f(x)$ được xác định bởi phương trình $y^2 + 3xy - 4x^2 = 9$. Đạo hàm của $y$ theo biến $x$ là:

::: pa
- A. $y' = \dfrac{8x - 3y}{3x + 2y}$
- B. $y' = \dfrac{8x + 3y}{3x + 2y}$
- C. $y' = \dfrac{-8x + 3y}{3x + 2y}$
- D. $y' = \dfrac{-8x - 3y}{3x + 2y}$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Đạo hàm từng số hạng theo $x$:
   - $(y^2)' = 2y \cdot y'$.
   - $(3xy)' = 3y + 3x \cdot y'$ (quy tắc tích).
   - $(-4x^2)' = -8x$.
   - $(9)' = 0$.
2. Phương trình: $2y \cdot y' + 3y + 3x \cdot y' - 8x = 0$.
3. Giữ các số hạng có $y'$ bên trái, chuyển $3y$ và $-8x$ sang phải (đổi dấu): $2y \cdot y' + 3x \cdot y' = 8x - 3y$.
4. Đặt nhân tử chung: $(3x + 2y) \cdot y' = 8x - 3y$.
5. $y' = \dfrac{8x - 3y}{3x + 2y}$.

**Vì sao các phương án khác sai:**

- B: sai dấu số hạng $3y$ (khi chuyển $+3y$ sang vế phải phải đổi thành $-3y$).
- C: đổi dấu cả tử, tức là không đổi dấu khi chuyển vế (chuyển nhầm thành $-8x + 3y$).
- D: sai dấu số hạng $8x$ (khi chuyển $-8x$ sang phải phải thành $+8x$).

**Lỗi dễ mắc:** quên số hạng $3y$ trong $(3xy)'$; quên đổi dấu khi chuyển vế.
:::
::::

:::: cau Câu 174 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Cho hàm $y=f(x)$ được xác định bởi phương trình $y^2+3xy-4x^2=9$. Đạo hàm của $y$ theo biến $x$ là:

::: pa
- A. $y' = \dfrac{8x-3y}{3x+2y}$
- B. $y' = \dfrac{8x+3y}{3x+2y}$
- C. $y' = \dfrac{-8x+3y}{3x+2y}$
- D. $y' = \dfrac{-8x-3y}{3x+2y}$
:::

::: giai
**Đáp án: A.** (Câu này giống hệt câu 132.)

**Cách giải từng bước:**

1. Đạo hàm hai vế: $2y \cdot y' + 3y + 3x \cdot y' - 8x = 0$.
2. Chuyển vế: $(2y + 3x) \cdot y' = 8x - 3y$.
3. $y' = \dfrac{8x - 3y}{3x + 2y}$.

Kiểm tra nhanh bằng công thức $y' = -\dfrac{F_x}{F_y}$: $F_x = 3y - 8x$, $F_y = 2y + 3x$, nên $y' = -\dfrac{3y - 8x}{2y + 3x} = \dfrac{8x - 3y}{3x + 2y}$. Khớp.

**Vì sao các phương án khác sai:** B và D sai dấu một số hạng ở tử, C sai dấu cả hai số hạng (xem câu 132).

**Lỗi dễ mắc:** quên quy tắc tích cho $3xy$ (bỏ sót $3y$ hoặc $3x \cdot y'$).
:::
::::

:::: cau Câu 134 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Độ dốc của tiếp tuyến với đồ thị hàm số $y = f(x)$ được xác định bởi phương trình $(x^2 + 2y)^3 = 2xy^2 + 64$ tại điểm $(0, 2)$ là:

::: pa
- A. $\frac{1}{15}$
- B. $\frac{1}{13}$
- C. $\frac{1}{14}$
- D. $\frac{1}{12}$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Kiểm tra điểm nằm trên đường cong: vế trái $(0 + 4)^3 = 64$; vế phải $0 + 64 = 64$. Đúng.
2. Đạo hàm vế trái (hàm hợp: vỏ là lũy thừa 3, ruột là $x^2 + 2y$):

$$
\big((x^2 + 2y)^3\big)' = 3(x^2 + 2y)^2 \cdot (2x + 2y')
$$

3. Đạo hàm vế phải (quy tắc tích cho $2x \cdot y^2$): $(2xy^2)' = 2 \cdot y^2 + 2x \cdot 2y \cdot y' = 2y^2 + 4xy \cdot y'$; $(64)' = 0$.
4. Phương trình: $3(x^2 + 2y)^2 (2x + 2y') = 2y^2 + 4xy \cdot y'$.
5. Thay $x = 0$, $y = 2$: $x^2 + 2y = 4$, $(x^2 + 2y)^2 = 16$.
   - Vế trái: $3 \cdot 16 \cdot (0 + 2y') = 96y'$.
   - Vế phải: $2 \cdot 4 + 4 \cdot 0 \cdot 2 \cdot y' = 8$.
6. $96y' = 8 \Rightarrow y' = \dfrac{8}{96} = \dfrac{1}{12}$.

![Đường cong ẩn và tiếp tuyến tại (0; 2)](../hinh/b03-c134-tiep-tuyen.png)

*Nhìn vào đâu: đường cong xanh đi qua (0; 2). Tiếp tuyến đỏ tại điểm này hơi dốc lên với độ dốc $\frac{1}{12}$ (đi sang phải 12 đơn vị thì lên 1 đơn vị).*

**Vì sao các phương án khác sai:**

- A ($\frac{1}{15}$), B ($\frac{1}{13}$), C ($\frac{1}{14}$): không ứng với phép tính đúng nào. Lỗi thật thường gặp cho ra số khác: quên hệ số 3 của lũy thừa ra $32y' = 8$, $y' = \frac{1}{4}$; quên hệ số 2 trong $2y'$ ra $y' = \frac{1}{6}$. Nếu ra số không có trong phương án thì kiểm tra lại hai chỗ này.

**Lỗi dễ mắc:** quên nhân đạo hàm của ruột $(2x + 2y')$; quên số hạng $4xy \cdot y'$ ở vế phải (ở điểm này nó bằng 0 vì $x = 0$, nhưng ở điểm khác thì không).
:::
::::

:::: cau Câu 135 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Sản lượng của một nhà máy là $Q = 0.05x^2 + 0.16xy + 0.03y^2$ đơn vị mỗi ngày, trong đó $x$ là số giờ lao động có kỹ năng, $y$ là số giờ lao động giản đơn được sử dụng. Hiện tại nhà máy sử dụng 50 giờ lao động có kỹ năng và 100 giờ lao động giản đơn mỗi ngày. Mức thay đổi lao động giản đơn ước tính là bao nhiêu khi nhà máy tăng thêm 1 giờ lao động có kỹ năng mà vẫn duy trì mức sản lượng hiện tại?

::: pa
- A. Giảm 0.5 giờ
- B. Giảm 2.5 giờ
- C. Giảm 1.5 giờ
- D. Giảm 1.0 giờ
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Giữ sản lượng: $0.05x^2 + 0.16xy + 0.03y^2 = Q_0$ (hằng số), xác định hàm ẩn $y = y(x)$. Tăng $x$ thêm 1 thì $\Delta y \approx \dfrac{dy}{dx}$.
2. Đạo hàm hai vế theo $x$:
   - $(0.05x^2)' = 0.1x$.
   - $(0.16xy)' = 0.16y + 0.16x \cdot y'$.
   - $(0.03y^2)' = 0.06y \cdot y'$.
   - $(Q_0)' = 0$.
3. $0.1x + 0.16y + (0.16x + 0.06y) \cdot y' = 0 \Rightarrow y' = -\dfrac{0.1x + 0.16y}{0.16x + 0.06y}$.
4. Thay $(50, 100)$: tử $0.1 \cdot 50 + 0.16 \cdot 100 = 5 + 16 = 21$; mẫu $0.16 \cdot 50 + 0.06 \cdot 100 = 8 + 6 = 14$.
5. $y' = -\dfrac{21}{14} = -1.5$. Tăng 1 giờ lao động có kỹ năng thì $\Delta y \approx -1.5$: giảm 1.5 giờ lao động giản đơn.

(Tử số chính là $Q_x$, mẫu số là $Q_y$, đúng với công thức $\dfrac{dy}{dx} = -\dfrac{Q_x}{Q_y}$.)

![Đường mức sản lượng qua (50; 100)](../hinh/b03-c135-duong-muc.png)

*Nhìn vào đâu: đường xanh gồm mọi cặp $(x; y)$ cho cùng sản lượng 1225 đơn vị ($Q(50, 100) = 125 + 800 + 300 = 1225$). Tiếp tuyến tại (50; 100) có độ dốc $-1.5$. Điểm vuông xanh lá (51; 98.51) cũng nằm trên đường này: tăng $x$ lên 51 thì $y$ phải giảm khoảng 1.5 giờ.*

**Vì sao các phương án khác sai:**

- A (0.5), B (2.5), D (1.0): không ứng với phép tính đúng nào. Nếu lấy tỉ số ngược $\frac{Q_y}{Q_x} = \frac{14}{21} \approx 0.67$; nếu quên số hạng $0.16y$ ở tử ra $\frac{5}{14} \approx 0.36$. Các số này đều không có trong phương án.

**Lỗi dễ mắc:** quên quy tắc tích cho $0.16xy$ (thiếu một trong hai số hạng); lấy tỉ số ngược $Q_y / Q_x$; quên dấu âm.
:::
::::

### Lỗi hay gặp

- Đạo hàm $y^2$ quên nhân $y'$: đúng là $2y\,y'$.
- Số hạng $xy$ là **tích**: đạo hàm là $y + x\,y'$, không phải $y$ hay $y'$.
- Hằng số ở vế phải (như 9, 25) có đạo hàm bằng 0. Gom các số hạng có $y'$ về một vế rồi mới chia.
- Tìm độ dốc tại điểm: thay tọa độ **sau** khi đã có công thức $y'$, và kiểm tra điểm có nằm trên đường cong.

::: luyen Luyện thêm dạng 3.3 (bài biên soạn)
**Câu L-3.3.1.** Hàm $y = f(x)$ xác định bởi $y^2 + 2xy - 3x^2 = 5$. Đạo hàm $y'$ là:

- A. $\dfrac{3x + y}{x + y}$
- B. $\dfrac{y - 3x}{x + y}$
- C. $\dfrac{3x - y}{x + y}$
- D. $\dfrac{3x - y}{y}$

**Đáp án:** C.

1. Đạo hàm hai vế theo $x$: $2y\,y' + (2y + 2x\,y') - 6x = 0$.
2. Gom $y'$: $y'(2y + 2x) = 6x - 2y$.
3. $y' = \dfrac{6x - 2y}{2x + 2y} = \dfrac{3x - y}{x + y}$.

Nhiễu: B sai dấu khi chuyển vế; D quên số hạng $2x\,y'$ khi đạo hàm tích $2xy$; A sai dấu của $2y$.

**Câu L-3.3.2.** Độ dốc tiếp tuyến của đường $x^2 + xy + y^2 = 7$ tại điểm $(1, 2)$ là:

- A. $\dfrac{4}{5}$
- B. $-\dfrac{5}{4}$
- C. $-\dfrac{1}{2}$
- D. $-\dfrac{4}{5}$

**Đáp án:** D.

1. Kiểm tra điểm: $1 + 2 + 4 = 7$. Đạo hàm hai vế: $2x + (y + x\,y') + 2y\,y' = 0$.
2. Gom $y'$: $y'(x + 2y) = -(2x + y) \Rightarrow y' = -\dfrac{2x + y}{x + 2y}$.
3. Tại $(1, 2)$: $y' = -\dfrac{2 + 2}{1 + 4} = -\dfrac{4}{5}$.

Nhiễu: A quên dấu trừ; B đảo tử và mẫu; C bỏ quên số hạng $xy$ ($-\frac{2x}{2y}$).
:::

## Dạng 3.4. Các tốc độ liên quan

::: kien_thuc
**Bài toán.** Hai (hoặc nhiều) đại lượng cùng thay đổi theo thời gian $t$ và liên hệ với nhau bởi một phương trình. Biết một đại lượng thay đổi nhanh thế nào, hỏi đại lượng kia thay đổi nhanh thế nào.

Ví dụ đời thường: giá tăng thì lượng cầu giảm. Nếu giá đang tăng 0.4 đô la mỗi tháng thì lượng cầu đang giảm bao nhiêu mỗi tháng?

**"Tốc độ thay đổi theo thời gian"** của $x$ là đạo hàm $\dfrac{dx}{dt}$ (viết gọn $x'$). Ví dụ "sản lượng tăng 20 đơn vị mỗi tuần" nghĩa là $\dfrac{dq}{dt} = 20$ đơn vị/tuần; "giá giảm 2 đô la mỗi tháng" nghĩa là $\dfrac{dp}{dt} = -2$.

**Cách làm.** Đạo hàm hai vế của phương trình liên hệ **theo $t$**. Giống hệt hàm ẩn, nhưng bây giờ **mọi biến** đều là hàm của $t$, nên biến nào cũng phải nhân thêm đạo hàm theo $t$ của nó:

- $(C^2)' = 2C \cdot \dfrac{dC}{dt}$; $(q^3)' = 3q^2 \cdot \dfrac{dq}{dt}$.
- $(xp)' = \dfrac{dx}{dt} \cdot p + x \cdot \dfrac{dp}{dt}$ (quy tắc tích).
- $(\sqrt{p})' = \dfrac{1}{2\sqrt{p}} \cdot \dfrac{dp}{dt}$.

**Trường hợp đơn giản (quy tắc chuỗi).** Nếu $C$ là hàm của $q$ và $q$ là hàm của $t$ thì

$$
\frac{dC}{dt} = \frac{dC}{dq} \cdot \frac{dq}{dt}
$$

Ví dụ nhỏ: $C = 2q$, $q$ tăng 5 đơn vị/giờ thì $C$ tăng $2 \cdot 5 = 10$ mỗi giờ.

**Hai điều rất quan trọng:**

- **Đạo hàm trước, thay số sau.** Nếu thay số trước thì các biến thành hằng số, đạo hàm bằng 0, mất hết thông tin.
- **Tìm đủ giá trị các biến tại thời điểm đang xét** (thường phải giải phương trình gốc để tìm biến còn thiếu; loại nghiệm âm vì số lượng, chi phí không âm) và **đổi đơn vị tốc độ** cho khớp đơn vị của biến (20 đơn vị/tuần = 0.2 trăm đơn vị/tuần; 20 cents = 0.2 đô la).
:::

::: cong_thuc
**Quy trình 4 bước** (theo bài giảng):

1. Vẽ hình (nếu có thể), đặt tên các biến; $t$ là thời gian.
2. Viết phương trình liên hệ giữa các biến.
3. Đạo hàm hai vế theo $t$ để có liên hệ giữa các tốc độ.
4. Thay các giá trị đã biết (tìm biến còn thiếu từ phương trình gốc), giải ra tốc độ cần tìm.

**Quy tắc chuỗi:**

$$
\frac{dC}{dt} = \frac{dC}{dq} \cdot \frac{dq}{dt}
$$

**Thể tích hình cầu bán kính $R$** (Ví dụ 12):

$$
V = \frac{4}{3}\pi R^3 \quad\Rightarrow\quad \frac{dV}{dt} = 4\pi R^2 \cdot \frac{dR}{dt}
$$
:::

::: nhan_dien
- **Từ khóa:** "đang tăng (giảm) với tốc độ … mỗi tuần/tháng/giờ", "tốc độ thay đổi của … theo thời gian", "… thay đổi nhanh như thế nào", "$t$ giờ sau khi bắt đầu".
- **Đề yêu cầu:** một tốc độ $\dfrac{d(\ldots)}{dt}$, có thể kèm giá trị của biến.
- **Các bước:**
  1. Ghi các giá trị đã biết, đổi đơn vị (trăm, nghìn, cents).
  2. Thay giá trị đã biết vào phương trình gốc để tìm biến còn thiếu (loại nghiệm âm).
  3. Đạo hàm hai vế theo $t$.
  4. Thay số, giải ra tốc độ cần tìm. Dấu âm nghĩa là đang giảm.
  5. Nếu đề cho sẵn $C(q)$ và $q(t)$: dùng quy tắc chuỗi, nhớ tính $q$ tại thời điểm đó trước.
:::

::: vi_du
**Ví dụ 1 (quy tắc chuỗi).** $C(q) = q^2 + 10$, $q(t) = 3t$. Tính $\dfrac{dC}{dt}$ tại $t = 2$.

- $q(2) = 6$. $\dfrac{dC}{dq} = 2q = 12$. $\dfrac{dq}{dt} = 3$.
- $\dfrac{dC}{dt} = 12 \cdot 3 = 36$.

**Ví dụ 2 (phương trình liên hệ).** $x \cdot p = 100$, giá $p = 5$ đang tăng 0.5 mỗi tháng. Tìm $\dfrac{dx}{dt}$.

- Tìm $x$: $5x = 100 \Rightarrow x = 20$.
- Đạo hàm theo $t$: $\dfrac{dx}{dt} \cdot p + x \cdot \dfrac{dp}{dt} = 0$.
- Thay số: $5 \cdot \dfrac{dx}{dt} + 20 \cdot 0.5 = 0 \Rightarrow 5 \cdot \dfrac{dx}{dt} = -10 \Rightarrow \dfrac{dx}{dt} = -2$: lượng giảm 2 đơn vị mỗi tháng.
:::

![Tốc độ liên quan: chi phí theo sản lượng và thời gian](../hinh/b03-toc-do-lien-quan.png)

*Nhìn vào đâu: đường cong là chi phí $C$ theo sản lượng $q$ (từ $C^2 - 3q^3 = 4275$). Tại $q = 15$, tiếp tuyến có độ dốc $\frac{dC}{dq} = 8.4375$: mỗi trăm đơn vị thêm làm chi phí tăng khoảng 8.44 nghìn đô la. Sản lượng tăng 0.2 trăm đơn vị mỗi tuần, nên chi phí tăng khoảng $8.4375 \cdot 0.2 \approx 1.69$ nghìn đô la mỗi tuần (câu 29).*

### Giải toàn bộ câu ngân hàng thuộc dạng 3.4 (5 câu)

:::: cau Câu 29 · Ví dụ 10, Bài 3 · 📖 Ví dụ bài giảng
Quản lý của một nhà máy xác định rằng khi $q$ trăm đơn vị một loại hàng hóa được sản xuất thì tổng chi phí sản xuất là $C$ nghìn đô la, với: $C^2 - 3q^3 = 4{,}275$. Khi 1,500 đơn vị hàng hóa được sản xuất, mức sản xuất đang tăng với tốc độ 20 đơn vị mỗi tuần. Tổng chi phí và tốc độ thay đổi của chi phí theo thời gian tại thời điểm đó là bao nhiêu?

::: giai
**Kết quả:** tổng chi phí $C = 120$ nghìn đô la; chi phí đang tăng khoảng 1.69 nghìn đô la/ tuần.

**Cách giải từng bước:**

1. Đặt $t$ là thời gian (tuần); $q$ và $C$ đều là hàm của $t$. Cần tìm $C$ và $\dfrac{dC}{dt}$.
2. Đổi đơn vị: 1,500 đơn vị → $q = 15$ (trăm đơn vị); 20 đơn vị/tuần → $\dfrac{dq}{dt} = 0.2$ (trăm đơn vị/tuần).
3. Tìm $C$: thay $q = 15$ vào phương trình gốc. $15^3 = 3375$.

$$
C^2 = 4275 + 3 \cdot 3375 = 4275 + 10125 = 14400 \Rightarrow C = 120 \quad (C > 0)
$$

4. Đạo hàm hai vế theo $t$: $(C^2)' = 2C \cdot \dfrac{dC}{dt}$; $(3q^3)' = 9q^2 \cdot \dfrac{dq}{dt}$; $(4275)' = 0$.

$$
2C \cdot \frac{dC}{dt} - 9q^2 \cdot \frac{dq}{dt} = 0 \Rightarrow \frac{dC}{dt} = \frac{9q^2 \cdot \frac{dq}{dt}}{2C}
$$

5. Thay $q = 15$, $C = 120$, $\dfrac{dq}{dt} = 0.2$: $\dfrac{dC}{dt} = \dfrac{9 \cdot 225 \cdot 0.2}{2 \cdot 120} = \dfrac{405}{240} = 1.6875 \approx 1.69$.

**Lỗi dễ mắc:** thay $q = 1500$ hoặc $\dfrac{dq}{dt} = 20$ (quên đổi sang trăm đơn vị); thay $q = 15$ vào phương trình rồi mới đạo hàm; quên tìm $C$.
:::
::::

:::: cau Câu 30 · Ví dụ 11, Bài 3 · 📖 Ví dụ bài giảng
Khi giá của một loại hàng hóa là $p$ đô la mỗi đơn vị, nhà sản xuất sẽ cung cấp ra thị trường $x$ nghìn đơn vị hàng hóa với: $x^2 - 2x\sqrt{p} - p^2 = 31$. Cung sẽ tăng nhanh như thế nào khi giá mỗi đơn vị hàng hóa là 9 đô la và đang tăng với tốc độ 20 cents mỗi tuần?

::: giai
**Kết quả:** cung đang tăng khoảng 0.21 nghìn đơn vị (khoảng 210 đơn vị) mỗi tuần.

**Cách giải từng bước:**

1. Đặt $t$ là thời gian (tuần); $x$, $p$ là hàm của $t$. Cần tìm $\dfrac{dx}{dt}$.
2. Đổi đơn vị: 20 cents = 0.2 đô la → $\dfrac{dp}{dt} = 0.2$.
3. Tìm $x$: thay $p = 9$, $\sqrt{9} = 3$: $x^2 - 6x - 81 = 31 \Rightarrow x^2 - 6x - 112 = 0$.
   - Phân tích: $(x - 14)(x + 8) = 0$ (kiểm tra: $-14 \cdot 8 = -112$, $-14 + 8 = -6$).
   - $x = 14$ hoặc $x = -8$; lượng cung không âm nên $x = 14$.
4. Đạo hàm hai vế theo $t$:
   - $(x^2)' = 2x \cdot \dfrac{dx}{dt}$.
   - $(2x\sqrt{p})' = 2\left[\dfrac{dx}{dt} \cdot \sqrt{p} + x \cdot \dfrac{1}{2\sqrt{p}} \cdot \dfrac{dp}{dt}\right]$ (quy tắc tích).
   - $(p^2)' = 2p \cdot \dfrac{dp}{dt}$; $(31)' = 0$.
5. Thay $x = 14$, $p = 9$, $\sqrt{p} = 3$, $\dfrac{dp}{dt} = 0.2$ (viết $x'$ cho $\dfrac{dx}{dt}$):

$$
28x' - 2\left[3x' + 14 \cdot \frac{1}{6} \cdot 0.2\right] - 18 \cdot 0.2 = 0
$$

6. Tính: $14 \cdot \frac{1}{6} \cdot 0.2 \approx 0.4667$, nhân 2 được $0.9333$; $18 \cdot 0.2 = 3.6$.

$$
28x' - 6x' - 0.9333 - 3.6 = 0 \Rightarrow 22x' = 4.5333 \Rightarrow x' \approx 0.206
$$

7. $\dfrac{dx}{dt} \approx 0.21$ nghìn đơn vị/ tuần.

**Lỗi dễ mắc:** lấy $\dfrac{dp}{dt} = 20$; quên số hạng $x \cdot \dfrac{1}{2\sqrt{p}} \cdot \dfrac{dp}{dt}$ khi đạo hàm tích $x\sqrt{p}$; giữ nghiệm $x = -8$.
:::
::::

:::: cau Câu 31 · Ví dụ 12, Bài 3 · 📖 Ví dụ bài giảng
Một quả bóng nhỏ hình cầu được đưa vào một động mạch bị tắc và được thổi phồng với tốc độ $0.002\pi$ $\text{mm}^3$/phút. Tính tốc độ tăng bán kính của quả bóng theo thời gian khi bán kính $R = 0.005$ mm?

::: giai
**Kết quả:** $\dfrac{dR}{dt} = 20$ mm/phút.

**Cách giải từng bước:**

1. Gọi $t$ là thời gian (phút), $V$ là thể tích quả bóng: $V = \dfrac{4}{3}\pi R^3$. Biết $\dfrac{dV}{dt} = 0.002\pi$, cần tìm $\dfrac{dR}{dt}$.
2. Đạo hàm hai vế theo $t$: $\dfrac{dV}{dt} = \dfrac{4}{3}\pi \cdot 3R^2 \cdot \dfrac{dR}{dt} = 4\pi R^2 \cdot \dfrac{dR}{dt}$.
3. $R = 0.005$ nên $R^2 = 0.005 \cdot 0.005 = 0.000025$; $4\pi R^2 = 4 \cdot 0.000025 \cdot \pi = 0.0001\pi$.
4. Thay số: $0.002\pi = 0.0001\pi \cdot \dfrac{dR}{dt}$.
5. Chia hai vế cho $0.0001\pi$: $\dfrac{dR}{dt} = \dfrac{0.002}{0.0001} = 20$ mm/phút.

**Lỗi dễ mắc:** quên hệ số 3 khi đạo hàm $R^3$; tính sai $0.005^2$ (đúng là $0.000025$); không triệt tiêu $\pi$ ở hai vế.
:::
::::

:::: cau Câu 136 · Hệ thống — LTTN Bài 3 · 🖥️ Hệ thống
Khi giá của một loại hàng hoá là $p$ đô-la mỗi đơn vị thì cầu của người tiêu dùng là $x$ trăm đơn vị hàng hoá, với $x^2 + 4xp + p^2 = 214$. Tốc độ thay đổi của lượng cầu $x$ theo thời gian là bao nhiêu khi giá của hàng hoá là 5 đô la mỗi đơn vị và đang tăng với tốc độ 40 cents mỗi tháng?

::: pa
- A. giảm 43.71 (đô-la / tháng)
- B. giảm 44.71 (đô-la / tháng)
- C. giảm 42.71 (đô-la / tháng)
- D. giảm 45.71 (đô-la / tháng)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Đổi đơn vị: 40 cents/tháng = 0.4 đô-la/tháng → $\dfrac{dp}{dt} = 0.4$.
2. Tìm $x$ khi $p = 5$: $x^2 + 20x + 25 = 214 \Rightarrow x^2 + 20x - 189 = 0$.
   - $\Delta = 20^2 + 4 \cdot 189 = 400 + 756 = 1156 = 34^2$.
   - $x = \dfrac{-20 + 34}{2} = 7$ (nghiệm kia $\dfrac{-20 - 34}{2} = -27$ âm, loại).
3. Đạo hàm hai vế theo $t$ (viết $x'$, $p'$ cho các tốc độ):
   - $(x^2)' = 2x \cdot x'$.
   - $(4xp)' = 4(x' \cdot p + x \cdot p')$ (quy tắc tích).
   - $(p^2)' = 2p \cdot p'$; $(214)' = 0$.

$$
2x \cdot x' + 4x' \cdot p + 4x \cdot p' + 2p \cdot p' = 0 \Rightarrow x'(2x + 4p) = -4x \cdot p' - 2p \cdot p'
$$

4. Thay $x = 7$, $p = 5$, $p' = 0.4$: vế phải $= -(4 \cdot 7 \cdot 0.4 + 2 \cdot 5 \cdot 0.4) = -(11.2 + 4) = -15.2$; hệ số $2 \cdot 7 + 4 \cdot 5 = 14 + 20 = 34$.
5. $x' = -\dfrac{15.2}{34} \approx -0.4471$ trăm đơn vị/tháng, tức lượng cầu giảm khoảng 44.71 đơn vị mỗi tháng.

::: chu_y
Đáp án hệ thống ghi đơn vị "đô-la / tháng", nhưng $x$ là lượng cầu (trăm đơn vị hàng hoá), nên đơn vị đúng phải là "đơn vị hàng hoá/tháng" (0.4471 trăm đơn vị = 44.71 đơn vị). Con số 44.71 và đáp án B vẫn đúng; chỉ có chữ đơn vị trong phương án là sai, có thể là lỗi đề.
:::

**Vì sao các phương án khác sai:**

- A (43.71), C (42.71), D (45.71): lệch 1 đến 2 so với 44.71, không ứng với phép tính đúng nào. Nếu quên số hạng $2p \cdot p'$ thì $x' = -\frac{11.2}{34} \approx -0.33$ (giảm 33 đơn vị); nếu quên đổi cents ($p' = 40$) thì ra số rất lớn. Các số này không có trong phương án.

**Lỗi dễ mắc:** quên đổi 40 cents thành 0.4 đô-la; bỏ sót số hạng $2p \cdot p'$ hoặc một nửa của quy tắc tích $4xp$; giữ nghiệm âm.
:::
::::

:::: cau Câu 171 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Tổng chi phí để sản xuất $q$ đơn vị một loại hàng hóa tại một nhà máy là $C(q) = 0.25q^2+2q+500$ đô-la. Người ta xác định được rằng $t$ giờ sau khi bắt đầu quá trình vận hành sản xuất, số lượng hàng hóa được sản xuất là $q(t) = t^2+50t$ đơn vị. Tốc độ thay đổi của chi phí sản xuất theo thời gian ở thời điểm 1 giờ sau khi bắt đầu sản xuất là:

::: pa
- A. 1,430 đô-la mỗi giờ
- B. 1,230 đô-la mỗi giờ
- C. 430 đô-la mỗi giờ
- D. 143 đô-la mỗi giờ
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. $C$ là hàm của $q$, $q$ là hàm của $t$ → quy tắc chuỗi: $\dfrac{dC}{dt} = \dfrac{dC}{dq} \cdot \dfrac{dq}{dt}$.
2. Đạo hàm: $\dfrac{dC}{dq} = 0.25 \cdot 2q + 2 = 0.5q + 2$; $\dfrac{dq}{dt} = 2t + 50$.
3. Tại $t = 1$: sản lượng $q(1) = 1^2 + 50 \cdot 1 = 51$.
4. $\dfrac{dC}{dq}$ tại $q = 51$: $0.5 \cdot 51 + 2 = 25.5 + 2 = 27.5$.
5. $\dfrac{dq}{dt}$ tại $t = 1$: $2 \cdot 1 + 50 = 52$.
6. $\dfrac{dC}{dt} = 27.5 \cdot 52 = 1430$ đô-la mỗi giờ.

**Vì sao các phương án khác sai:**

- B (1,230): không ứng với phép tính đúng nào.
- C (430): không ứng với phép tính đúng nào (bỏ chữ số 1 của 1,430).
- D (143): đặt nhầm dấu thập phân, bằng $\frac{1}{10}$ đáp án đúng.
- Nếu thay nhầm $q = 1$ (thay vì $q = 51$): $\dfrac{dC}{dq} = 2.5$, $2.5 \cdot 52 = 130$, không có trong phương án.

**Lỗi dễ mắc:** thay $t = 1$ vào chỗ của $q$ trong $\dfrac{dC}{dq}$ (phải tính $q(1) = 51$ trước); chỉ tính $\dfrac{dC}{dq}$ mà quên nhân $\dfrac{dq}{dt}$.
:::
::::

### Lỗi hay gặp

- Chưa tìm giá trị còn thiếu (chi phí $C$ hay lượng $x$) từ phương trình gốc trước khi thay vào công thức đạo hàm.
- Đạo hàm theo $t$ quên nhân tốc độ của từng biến: $(q^3)' = 3q^2 \cdot \dfrac{dq}{dt}$.
- Không đổi đơn vị: cents sang đô la (40 cents $= 0{,}4$ đô la), đơn vị sang trăm đơn vị.
- Tích $xp$ có hai số hạng khi đạo hàm theo $t$: $\dfrac{dx}{dt}p + x\dfrac{dp}{dt}$.

::: luyen Luyện thêm dạng 3.4 (bài biên soạn)
**Câu L-3.4.1.** Chi phí $C$ (nghìn đô la) và sản lượng $q$ (trăm đơn vị) thỏa $C^2 - 3q^3 = 208$. Khi sản xuất 400 đơn vị, sản lượng đang tăng 50 đơn vị mỗi tuần. Chi phí đang thay đổi với tốc độ:

- A. $3{,}6$ nghìn đô la/tuần
- B. $1{,}8$ nghìn đô la/tuần
- C. $72$ nghìn đô la/tuần
- D. $0{,}6$ nghìn đô la/tuần

**Đáp án:** B.

1. Đổi đơn vị: $q = 4$, $\dfrac{dq}{dt} = 0{,}5$. Tìm $C$: $C^2 = 208 + 3 \cdot 64 = 400 \Rightarrow C = 20$.
2. Đạo hàm theo $t$: $2C\dfrac{dC}{dt} - 9q^2\dfrac{dq}{dt} = 0 \Rightarrow \dfrac{dC}{dt} = \dfrac{9q^2}{2C}\cdot\dfrac{dq}{dt}$.
3. Thay số: $\dfrac{dC}{dt} = \dfrac{9 \cdot 16}{2 \cdot 20} \cdot 0{,}5 = \dfrac{144}{40} \cdot 0{,}5 = 1{,}8$.

Nhiễu: A quên số 2 trong $2C$; C quên chia cho $2C$; D đạo hàm $q^3$ thành $q^2$ (quên nhân 3).

**Câu L-3.4.2.** Lượng cầu $x$ (trăm đơn vị) và giá $p$ (đô la) thỏa $x^2 + 3xp + p^2 = 79$. Khi giá là 3 đô la và đang tăng 50 cents mỗi tháng, lượng cầu thay đổi với tốc độ khoảng:

- A. $0{,}55$ trăm đơn vị/tháng
- B. $-1{,}11$ trăm đơn vị/tháng
- C. $-0{,}55$ trăm đơn vị/tháng
- D. $-0{,}16$ trăm đơn vị/tháng

**Đáp án:** C.

1. Tìm $x$ khi $p = 3$: $x^2 + 9x + 9 = 79 \Rightarrow x^2 + 9x - 70 = 0 \Rightarrow (x + 14)(x - 5) = 0 \Rightarrow x = 5$. Đổi $\dfrac{dp}{dt} = 0{,}5$.
2. Đạo hàm theo $t$: $2x\,x' + 3(x'p + x\,p') + 2p\,p' = 0 \Rightarrow x'(2x + 3p) = -(3x + 2p)p'$.
3. Thay số: $x' = -\dfrac{(15 + 6) \cdot 0{,}5}{10 + 9} = -\dfrac{10{,}5}{19} \approx -0{,}55$.

Nhiễu: A quên dấu trừ; B quên nhân $p' = 0{,}5$; D đạo hàm tích $3xp$ thiếu số hạng $3x\,p'$.
:::

## Tóm tắt Bài 3 (học thuộc trước khi thi)

::: meo
- Đơn vị thứ $k$ → thay $x_0 = k - 1$ vào đạo hàm. "Ước tính", "xấp xỉ" → đạo hàm; "thực tế" → $C(k) - C(k-1)$.
- Doanh thu $R = x \cdot p(x)$, đạo hàm $R$ chứ không đạo hàm $p$.
- $MPL$ của $Q = a\sqrt{L}$ là $\dfrac{a}{2\sqrt{L}}$ (nhớ chia 2 đúng **một** lần).
- Xấp xỉ: $\Delta f \approx f'(x_0) \cdot \Delta x$. Phần trăm: nhân 100, chia $f(x_0)$. Đổi đơn vị (trăm, quý = 0.25 năm, nửa năm = 0.5, tháng = $\frac{1}{12}$) **trước** khi thay số.
- Hàm ẩn: đạo hàm hai vế theo $x$, số hạng có $y$ nhân $y'$, tích $xy$ dùng quy tắc tích, chuyển vế nhớ đổi dấu.
- Giữ sản lượng không đổi: $\Delta y \approx -\dfrac{Q_x}{Q_y}$, dấu âm là giảm.
- Tốc độ liên quan: tìm đủ các biến tại thời điểm xét, đổi đơn vị tốc độ, **đạo hàm theo $t$ trước rồi mới thay số**.
:::
