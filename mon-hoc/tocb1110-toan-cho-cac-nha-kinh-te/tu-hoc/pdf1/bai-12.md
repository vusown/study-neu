# Bài 12 — Cực trị của hàm số nhiều biến (Phần 2)

::: bang Bài này trong bộ tài liệu
Bài 12 là bài cuối của nhóm kiến thức **hàm nhiều biến** (Bài 10, 11, 12). Bài 11 tìm cực trị **tự do**; Bài 12 tìm cực trị khi các biến **bị ràng buộc** (ngân sách, diện tích, thể tích) bằng **phương pháp nhân tử Lagrange**. Đây là dạng tự luận hay ra nhất phần cuối đề: đề thật ngày 12-12-2026 (tự luận câu 3) và đề mẫu 1, đề mẫu 3 đều có một câu Lagrange.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 12.1. Phương pháp nhân tử Lagrange cho hàm hai biến | 12.1 | 9 | 98, 99, 100, 176, 177, 184, 235, 269, 273 | 269 (đề mẫu 3) | |
| 12.2.a. Tối đa hóa lợi ích, phân bổ nguồn lực (Cobb–Douglas) | 12.2 | 6 | 101, 102, 161, 181, 263, 327 | 263 (đề mẫu 1) | 327 (12-12-2026) |
| 12.2.b. Bài toán thực tiễn: lập hàm mục tiêu và ràng buộc | 12.2 | 2 | 103, 276 | | |
| 12.3. Cực trị có điều kiện của hàm ba biến | 12.3 | 1 | 105 | | |
| 12.4. Ý nghĩa của nhân tử Lagrange | 12.4 | 4 | 104, 106, 234, 236 | | |

Tổng cộng **22 câu**. Cần nắm chắc Bài 10 (đạo hàm riêng) trước khi học bài này.
:::

## Dạng 12.1. Phương pháp nhân tử Lagrange cho hàm hai biến

::: kien_thuc
**Bài toán cực trị có điều kiện ràng buộc.** Ở Bài 11, ta tìm điểm cao nhất (thấp nhất) của mặt cong $z = f(x, y)$ khi $x$, $y$ **tự do** chọn bất kỳ. Ở Bài 12, $x$ và $y$ **không được chọn tự do** mà phải thỏa một phương trình gọi là **ràng buộc**, viết dạng

$$
g(x, y) = k
$$

($k$ là một hằng số). Ví dụ: người tiêu dùng có 600 USD, giá hai món hàng là 20 USD và 30 USD, thì số lượng mua $x$, $y$ phải thỏa $20x + 30y = 600$. Ở đây $g(x, y) = 20x + 30y$ và $k = 600$.

**Hình dung.** Ràng buộc $g(x, y) = k$ là một **đường** trên mặt phẳng $Oxy$ (đường thẳng, đường tròn, …). Ta chỉ được đi trên đường đó. Đi dọc đường đó, giá trị $f$ lúc lên lúc xuống. Điểm cao nhất trên hành trình là **cực đại có điều kiện**, điểm thấp nhất là **cực tiểu có điều kiện**. Cực đại có điều kiện thường **khác** đỉnh của cả mặt cong (cực đại không điều kiện).

**Ý tưởng của Lagrange.** Vẽ các **đường mức** $f(x, y) = c$ (các điểm có cùng giá trị $f$, giống đường đồng mức trên bản đồ). Tại điểm tối ưu, đường mức của $f$ **vừa chạm (tiếp xúc)** đường ràng buộc: nếu đường mức còn cắt ngang đường ràng buộc thì ta còn đi tiếp được để tăng (giảm) $f$. Hai đường tiếp xúc nghĩa là chúng có **cùng hướng**, viết thành công thức là $f_x = \lambda g_x$ và $f_y = \lambda g_y$ với một số $\lambda$ nào đó. Số $\lambda$ (đọc "lam-đa") gọi là **nhân tử Lagrange**.

**Nhắc lại đạo hàm riêng (Bài 10).** $f_x$ là đạo hàm của $f$ theo $x$, coi $y$ như một hằng số; $f_y$ là đạo hàm theo $y$, coi $x$ là hằng số. Ví dụ $f = xy^2$: $f_x = y^2$ (vì $y^2$ là hằng số nhân với $x$), $f_y = x \cdot 2y = 2xy$.
:::

::: cong_thuc
**Hệ phương trình Lagrange (hàm hai biến):**

$$
\begin{cases} f_x(x, y) = \lambda \cdot g_x(x, y) \\ f_y(x, y) = \lambda \cdot g_y(x, y) \\ g(x, y) = k \end{cases}
$$

- $f$: hàm mục tiêu (cần tìm lớn nhất / nhỏ nhất).
- $g(x, y) = k$: ràng buộc, đưa về dạng "biểu thức chứa $x$, $y$ = hằng số".
- $\lambda$: ẩn phụ. Hệ có **3 ẩn** $x$, $y$, $\lambda$ và **3 phương trình**. Đừng quên phương trình thứ ba (chính là ràng buộc).

**Ba bước của bài giảng:**
1. Xác định $f$, $g$, $k$. Tính $f_x$, $f_y$, $g_x$, $g_y$.
2. Giải hệ trên, được các nghiệm $(x_0, y_0, \lambda_0)$.
3. Tính $f(x_0, y_0)$ tại **mọi** nghiệm. Giá trị **lớn nhất** là cực đại, giá trị **nhỏ nhất** là cực tiểu (bài giảng chỉ so sánh, không xét điều kiện đủ).

**Hai mẹo giải hệ:**

- Phương trình dạng $2x = \lambda \cdot 2x$ thì chuyển vế rồi đặt nhân tử chung: $2x(1 - \lambda) = 0$, nên **$x = 0$ hoặc $\lambda = 1$**. Không được chia hai vế cho $x$ (sẽ mất nghiệm $x = 0$).
- Khi hai phương trình đầu đều có $\lambda$ ở vế phải, chia vế theo vế để **khử $\lambda$**:

$$
\frac{f_x}{f_y} = \frac{g_x}{g_y}
$$

Ràng buộc là đường thẳng $ax + by = k$ thì còn có cách **thế**: rút $x$ theo $y$ từ ràng buộc, thay vào $f$, được hàm một biến, đạo hàm bằng 0 như Bài 4.
:::

::: nhan_dien
- **Từ khóa:** "với điều kiện", "với điều kiện ràng buộc", "nhân tử Lagrange", "$\lambda$".
- **Đề yêu cầu:** giá trị cực đại / cực tiểu, điểm đạt cực trị, giá trị của $\lambda$, hoặc chọn hệ phương trình đúng.
- **Phương pháp:** hệ Lagrange ba phương trình.
- **Các bước:**
  1. Viết ràng buộc thành $g(x, y) = k$ (giữ hằng số ở vế phải).
  2. Tính bốn đạo hàm riêng $f_x$, $f_y$, $g_x$, $g_y$.
  3. Lập hệ, tách trường hợp nếu có nhân tử chung, hoặc chia hai phương trình để khử $\lambda$.
  4. Thay quan hệ tìm được vào ràng buộc để ra $x$, $y$; tính lại $\lambda$ nếu đề hỏi.
  5. Tính $f$ tại mọi điểm, so sánh. Loại nghiệm không thỏa ràng buộc.
- **Trắc nghiệm tính nhanh:** có thể thử từng phương án: điểm nào **không nằm trên ràng buộc** thì loại ngay; còn lại tính $f$ rồi so sánh.
:::

::: vi_du
**Ví dụ 1 (rất dễ).** Tìm cực đại của $f(x, y) = xy$ với điều kiện $x + y = 10$ (tài liệu biên soạn).

- $f = xy$, $g = x + y$, $k = 10$. Đạo hàm: $f_x = y$, $f_y = x$, $g_x = 1$, $g_y = 1$.
- Hệ: $y = \lambda \cdot 1$, $x = \lambda \cdot 1$, $x + y = 10$.
- Hai phương trình đầu cho $x = \lambda$ và $y = \lambda$, nên $x = y$.
- Thay vào ràng buộc: $x + x = 10 \Rightarrow 2x = 10 \Rightarrow x = 5$, do đó $y = 5$, $\lambda = 5$.
- $f(5, 5) = 5 \cdot 5 = 25$. Thử một điểm khác trên ràng buộc, chẳng hạn $(4, 6)$: $f = 24$, nhỏ hơn. Vậy cực đại bằng 25 tại $(5, 5)$.

**Ví dụ 2 (có tách trường hợp).** Tìm cực trị của $f(x, y) = x^2 + 2y^2$ với điều kiện $x^2 + y^2 = 1$ (tài liệu biên soạn).

- $f_x = 2x$, $f_y = 4y$, $g_x = 2x$, $g_y = 2y$, $k = 1$.
- Hệ: $2x = \lambda \cdot 2x$, $4y = \lambda \cdot 2y$, $x^2 + y^2 = 1$.
- Phương trình 1: $2x - 2\lambda x = 0 \Rightarrow 2x(1 - \lambda) = 0 \Rightarrow x = 0$ hoặc $\lambda = 1$.
  - Nếu $x = 0$: ràng buộc cho $y^2 = 1 \Rightarrow y = \pm 1$. Điểm $(0, \pm 1)$, $f = 0 + 2 \cdot 1 = 2$.
  - Nếu $\lambda = 1$: phương trình 2 thành $4y = 2y \Rightarrow 2y = 0 \Rightarrow y = 0$, ràng buộc cho $x^2 = 1 \Rightarrow x = \pm 1$. Điểm $(\pm 1, 0)$, $f = 1$.
- So sánh: cực đại bằng 2 tại $(0, \pm 1)$; cực tiểu bằng 1 tại $(\pm 1, 0)$.
:::

![Mặt cong và ràng buộc](../hinh/b12-vd1-mat-cong.png)

*Nhìn vào đâu: mặt cong là $z = x^2 - y^2$ (Ví dụ 1 bài giảng, câu 98). Vòng tròn xanh dưới đáy là ràng buộc $x^2 + y^2 = 4$. Đường đen là giá trị của $f$ khi ta đi dọc vòng tròn: nó lên cao nhất bằng 4 (chấm xanh lá, tại $(\pm 2, 0)$) và xuống thấp nhất bằng $-4$ (chấm đỏ, tại $(0, \pm 2)$). Đó là cực đại và cực tiểu có điều kiện, khác hẳn cực trị của cả mặt cong (mặt này là hình yên ngựa, không có cực trị tự do).*

### Giải toàn bộ câu ngân hàng thuộc dạng 12.1 (9 câu)

:::: cau Câu 98 · Ví dụ 1, Bài 12 · 📖 Ví dụ bài giảng
Tìm giá trị cực tiểu của hàm: $f(x, y) = x^2 - y^2$ với điều kiện ràng buộc: $x^2 + y^2 = 4$

::: giai
**Kết quả:** giá trị cực tiểu bằng $-4$, đạt tại $(0, 2)$ và $(0, -2)$ (cực đại bằng 4 tại $(\pm 2, 0)$).

**Cách giải từng bước:**
1. Xác định: $f = x^2 - y^2$, $g = x^2 + y^2$, $k = 4$.
2. Đạo hàm riêng: $f_x = 2x$, $f_y = -2y$, $g_x = 2x$, $g_y = 2y$.
3. Hệ Lagrange:

$$
\begin{cases} 2x = \lambda \cdot 2x \\ -2y = \lambda \cdot 2y \\ x^2 + y^2 = 4 \end{cases}
\Leftrightarrow
\begin{cases} 2x(1 - \lambda) = 0 \\ 2y(1 + \lambda) = 0 \\ x^2 + y^2 = 4 \end{cases}
$$

(phương trình 2: $-2y - 2\lambda y = 0 \Rightarrow -2y(1 + \lambda) = 0$, tức $2y(1 + \lambda) = 0$).

4. Phương trình 1 cho $x = 0$ hoặc $\lambda = 1$.
   - **Trường hợp $x = 0$:** ràng buộc thành $0 + y^2 = 4 \Rightarrow y = 2$ hoặc $y = -2$. Khi đó $y \ne 0$ nên từ phương trình 2 phải có $1 + \lambda = 0 \Rightarrow \lambda = -1$. Nghiệm $(0, 2, -1)$ và $(0, -2, -1)$.
   - **Trường hợp $\lambda = 1$:** phương trình 2 thành $2y \cdot 2 = 0 \Rightarrow y = 0$. Ràng buộc: $x^2 = 4 \Rightarrow x = \pm 2$. Nghiệm $(2, 0, 1)$ và $(-2, 0, 1)$.
   - Điểm $x = y = 0$ không thỏa $x^2 + y^2 = 4$ (vì $0 \ne 4$) nên loại.
5. Tính $f$:

$$
f(0, \pm 2) = 0 - 4 = -4, \qquad f(\pm 2, 0) = 4 - 0 = 4
$$

6. So sánh: nhỏ nhất là $-4$. Vậy cực tiểu bằng $-4$ tại $(0, \pm 2)$.

![Đường mức chạm đường tròn](../hinh/b12-vd1-duong-tron.png)

*Nhìn vào đâu: các đường hypebol là đường mức $x^2 - y^2 = c$. Đường mức đỏ ($f = -4$) chỉ vừa chạm vòng tròn tại $(0, \pm 2)$; đường mức xanh lá ($f = 4$) vừa chạm tại $(\pm 2, 0)$. Các đường mức xám ở giữa cắt ngang vòng tròn nên chưa phải cực trị.*

**Lỗi dễ mắc:**
- Chia $2x = 2\lambda x$ cho $x$ được ngay $\lambda = 1$, bỏ mất trường hợp $x = 0$, và mất luôn điểm cực tiểu.
- Quên dấu $\pm$: $y^2 = 4$ cho **hai** giá trị $y = 2$ và $y = -2$.
- Đề chỉ hỏi cực tiểu, đừng ghi đáp số là 4.
:::
::::

:::: cau Câu 99 · Ví dụ 2, Bài 12 · 📖 Ví dụ bài giảng
Tìm giá trị cực đại của hàm: $f(x, y) = xy^2$ với điều kiện: $x + y^2 = 1$

::: giai
**Kết quả:** giá trị cực đại bằng $\dfrac{1}{4}$, đạt tại $\left(\dfrac{1}{2}, \pm\dfrac{1}{\sqrt{2}}\right)$.

**Cách giải từng bước:**
1. $f = xy^2$, $g = x + y^2$, $k = 1$.
2. $f_x = y^2$; $f_y = x \cdot 2y = 2xy$; $g_x = 1$; $g_y = 2y$.
3. Hệ:

$$
\begin{cases} y^2 = \lambda \\ 2xy = 2\lambda y \\ x + y^2 = 1 \end{cases}
$$

4. Phương trình 2: $2xy - 2\lambda y = 0 \Rightarrow 2y(x - \lambda) = 0 \Rightarrow y = 0$ hoặc $x = \lambda$.
   - **$y = 0$:** phương trình 1 cho $\lambda = 0$; ràng buộc cho $x + 0 = 1 \Rightarrow x = 1$. Nghiệm $(1, 0, 0)$.
   - **$x = \lambda$:** phương trình 1 cho $y^2 = \lambda = x$. Thay $y^2 = x$ vào ràng buộc: $x + x = 1 \Rightarrow 2x = 1 \Rightarrow x = \dfrac{1}{2}$. Khi đó $y^2 = \dfrac{1}{2} \Rightarrow y = \pm\dfrac{1}{\sqrt{2}}$, $\lambda = \dfrac{1}{2}$.
5. Tính $f$:

$$
f(1, 0) = 1 \cdot 0 = 0, \qquad f\left(\frac{1}{2}, \pm\frac{1}{\sqrt{2}}\right) = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}
$$

(chú ý $y^2 = \dfrac{1}{2}$ nên không cần tính căn).

6. Lớn nhất là $\dfrac{1}{4}$. Vậy cực đại bằng $\dfrac{1}{4}$; bài giảng ghi thêm cực tiểu bằng 0 tại $(1, 0)$.

::: chu_y
Bổ sung (bài giảng không nêu): đường ràng buộc $x = 1 - y^2$ kéo dài vô hạn, trên đó $f = (1 - y^2)y^2 = y^2 - y^4$ giảm xuống rất âm khi $y$ lớn. Vì vậy "cực tiểu 0 tại $(1, 0)$" chỉ là cực tiểu địa phương, không phải giá trị nhỏ nhất. Giá trị cực đại $\dfrac{1}{4}$ không bị ảnh hưởng.
:::

**Lỗi dễ mắc:**
- Chia $2xy = 2\lambda y$ cho $y$, mất nghiệm $(1, 0)$.
- Tính $f$ bằng cách thay $y = \dfrac{1}{\sqrt{2}}$ rồi bình phương sai; dùng luôn $y^2 = \dfrac{1}{2}$ cho gọn.
:::
::::

:::: cau Câu 100 · Ví dụ 3, Bài 12 · 📖 Ví dụ bài giảng
Tìm giá trị cực đại và cực tiểu của hàm: $f(x, y) = xy$ với điều kiện ràng buộc: $x^2 + y^2 = 8$

::: giai
**Kết quả:** cực đại bằng 4 tại $(2, 2)$ và $(-2, -2)$; cực tiểu bằng $-4$ tại $(-2, 2)$ và $(2, -2)$.

**Cách giải từng bước:**
1. $f = xy$, $g = x^2 + y^2$, $k = 8$; $f_x = y$, $f_y = x$, $g_x = 2x$, $g_y = 2y$.
2. Hệ:

$$
\begin{cases} y = 2\lambda x \\ x = 2\lambda y \\ x^2 + y^2 = 8 \end{cases}
$$

3. Thay $x = 2\lambda y$ (phương trình 2) vào phương trình 1:

$$
y = 2\lambda \cdot (2\lambda y) = 4\lambda^2 y \Rightarrow y - 4\lambda^2 y = 0 \Rightarrow y(1 - 4\lambda^2) = 0
$$

4. Nếu $y = 0$ thì $x = 2\lambda \cdot 0 = 0$, nhưng $0^2 + 0^2 = 0 \ne 8$, loại. Vậy $1 - 4\lambda^2 = 0 \Rightarrow \lambda^2 = \dfrac{1}{4} \Rightarrow \lambda = \dfrac{1}{2}$ hoặc $\lambda = -\dfrac{1}{2}$.
   - $\lambda = \dfrac{1}{2}$: $y = 2 \cdot \dfrac{1}{2} \cdot x = x$. Ràng buộc: $x^2 + x^2 = 8 \Rightarrow x^2 = 4 \Rightarrow x = \pm 2$. Điểm $(2, 2)$, $(-2, -2)$.
   - $\lambda = -\dfrac{1}{2}$: $y = -x$. Ràng buộc: $2x^2 = 8 \Rightarrow x = \pm 2$. Điểm $(2, -2)$, $(-2, 2)$.
5. Tính $f$: $f(2, 2) = f(-2, -2) = 4$; $f(2, -2) = f(-2, 2) = -4$.
6. Cực đại 4, cực tiểu $-4$.

![Đường mức xy chạm đường tròn](../hinh/b12-vd3-xy.png)

*Nhìn vào đâu: đường mức $xy = 4$ (xanh lá) và $xy = -4$ (đỏ) vừa chạm vòng tròn bán kính $\sqrt{8}$ tại 4 điểm. Đường mức $xy = \pm 2$ (xám) cắt vòng tròn nên chưa phải cực trị.*

**Lỗi dễ mắc:** chỉ lấy điểm $(2, 2)$ mà quên các tổ hợp dấu; quên loại điểm $(0, 0)$ không nằm trên ràng buộc.
:::
::::

:::: cau Câu 176 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Giá trị cực đại của hàm $f(x,y) = -2x^2-y^2$ với điều kiện ràng buộc $x+2y=-6$ là:

::: pa
- A. 10
- B. -8
- C. 8
- D. -10
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước (Lagrange):**
1. $f = -2x^2 - y^2$, $g = x + 2y$, $k = -6$. Đạo hàm: $f_x = -4x$, $f_y = -2y$, $g_x = 1$, $g_y = 2$.
2. Hệ: $-4x = \lambda$, $-2y = 2\lambda$, $x + 2y = -6$.
3. Từ phương trình 1: $x = -\dfrac{\lambda}{4}$. Từ phương trình 2: $y = -\lambda$.
4. Thay vào ràng buộc:

$$
-\frac{\lambda}{4} + 2(-\lambda) = -6 \Rightarrow -\frac{\lambda}{4} - \frac{8\lambda}{4} = -6 \Rightarrow -\frac{9\lambda}{4} = -6 \Rightarrow \lambda = \frac{24}{9} = \frac{8}{3}
$$

5. $x = -\dfrac{8}{3} : 4 = -\dfrac{2}{3}$; $y = -\dfrac{8}{3}$.
6. Tính $f$:

$$
f = -2\left(-\frac{2}{3}\right)^2 - \left(-\frac{8}{3}\right)^2 = -2 \cdot \frac{4}{9} - \frac{64}{9} = -\frac{8}{9} - \frac{64}{9} = -\frac{72}{9} = -8
$$

**Cách khác (thế):** từ ràng buộc $x = -6 - 2y$. Thay vào: $f = -2(-6 - 2y)^2 - y^2 = -2(36 + 24y + 4y^2) - y^2 = -72 - 48y - 9y^2$. Đạo hàm theo $y$: $-48 - 18y = 0 \Rightarrow y = -\dfrac{8}{3}$, cùng kết quả $f = -8$. Hệ số của $y^2$ là $-9$ (âm) nên đây là cực đại.

**Vì sao các phương án khác sai:**
- A. 10 và C. 8: $f = -2x^2 - y^2$ luôn **nhỏ hơn hoặc bằng 0** (tổng hai số không dương), nên không thể ra số dương. Chọn 8 là quên dấu trừ.
- D. $-10$: nhỏ hơn $-8$; trên ràng buộc vẫn có điểm cho $f = -10$ hoặc nhỏ hơn, nhưng đó không phải giá trị lớn nhất.

**Lỗi dễ mắc:** khai triển $(-6 - 2y)^2$ sai (quên số hạng giữa $24y$); quên nhân $-2$ vào cả ngoặc.
:::
::::

:::: cau Câu 177 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Hàm $f(x,y) = x^2+y^2$ với điều kiện ràng buộc $x+y=2$ đạt cực tiểu tại điểm:

::: pa
- A. (1,-1)
- B. (1,1)
- C. (-1,1)
- D. (-1,-1)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $f_x = 2x$, $f_y = 2y$, $g = x + y$, $g_x = 1$, $g_y = 1$, $k = 2$.
2. Hệ: $2x = \lambda$, $2y = \lambda$, $x + y = 2$.
3. Hai phương trình đầu: $2x = 2y \Rightarrow x = y$.
4. Ràng buộc: $x + x = 2 \Rightarrow x = 1$, $y = 1$ ($\lambda = 2$). $f(1, 1) = 1 + 1 = 2$.
5. Kiểm tra bằng cách thế: $f = x^2 + (2 - x)^2 = 2x^2 - 4x + 4$, hệ số $x^2$ dương nên là cực tiểu.

**Cách nhanh cho trắc nghiệm:** thử điểm nào nằm trên $x + y = 2$. A: $1 + (-1) = 0$; C: $-1 + 1 = 0$; D: $-1 + (-1) = -2$. Chỉ B: $1 + 1 = 2$ thỏa ràng buộc.

**Vì sao các phương án khác sai:**
- A, C, D đều **không thỏa ràng buộc** $x + y = 2$, dù $f$ tại đó cũng bằng 2. Đây là nhiễu do nhầm dấu khi thế $x = 2 - y$.

![Đường tròn chạm đường thẳng](../hinh/b12-cau-177.png)

*Nhìn vào đâu: đường mức của $f = x^2 + y^2$ là các đường tròn tâm gốc tọa độ. Đường tròn nhỏ nhất còn chạm đường thẳng $x + y = 2$ là đường tròn đỏ $x^2 + y^2 = 2$, chạm tại $(1, 1)$. Ba điểm A, C, D cũng nằm trên đường tròn đỏ nhưng không nằm trên đường thẳng xanh.*

**Lỗi dễ mắc:** chỉ thay vào $f$ mà quên kiểm tra ràng buộc (cả 4 phương án đều cho $f = 2$).
:::
::::

:::: cau Câu 184 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Khi sử dụng phương pháp nhân tử Lagrange để tìm giá trị cực đại và cực tiểu của hàm $f(x,y)$ với điều kiện ràng buộc $g(x,y)=k$, ta thiết lập một hệ gồm 3 phương trình Lagrange. Hệ phương trình đó là:

::: pa
- A. $\{ f_x = \lambda g_x;\ f_y = \lambda g_y;\ g(x,y) = k \}$
- B. $\{ g_x = \lambda f_x;\ g_y = \lambda f_y;\ g(x,y) = 0 \}$
- C. $\{ f_x = \lambda g_x;\ f_y = \lambda g_y;\ f(x,y) = k \}$
- D. $\{ f_x g_x = \lambda;\ f_y g_y = \lambda;\ g(x,y) = k \}$
:::

::: giai
**Đáp án: A.**

**Giải thích:** hệ Lagrange gồm hai phương trình "đạo hàm của $f$ bằng $\lambda$ nhân đạo hàm của $g$" và phương trình thứ ba là **chính ràng buộc** $g(x, y) = k$. Đúng như mục B (Công thức) ở trên.

**Vì sao các phương án khác sai:**
- B: đảo vai trò $f$ và $g$, và viết ràng buộc thành $g = 0$ trong khi đề cho $g = k$.
- C: phương trình thứ ba viết $f(x, y) = k$; nhưng $k$ là hằng số của **ràng buộc** $g$, không phải của $f$.
- D: nhân $f_x$ với $g_x$ là sai; đúng phải là $f_x = \lambda g_x$ (bằng $\lambda$ **nhân** $g_x$).

**Lỗi dễ mắc:** nhớ lờ mờ "có $f$, có $g$, có $\lambda$" rồi chọn C. Mẹo nhớ: "$f$ bên trái, $g$ bên phải, dòng cuối là ràng buộc".
:::
::::

:::: cau Câu 235 · Hệ thống — LTTN Bài 12 · 🖥️ Hệ thống
Giá trị cực đại của hàm $f(x, y) = xy^2$ với điều kiện ràng buộc $x + y^2 = 4$ là

::: pa
- A. $\dfrac{1}{4}$
- B. 4
- C. $\dfrac{1}{8}$
- D. $-\dfrac{1}{4}$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước** (giống câu 99, chỉ đổi $k = 1$ thành $k = 4$):
1. $f_x = y^2$, $f_y = 2xy$, $g_x = 1$, $g_y = 2y$.
2. Hệ: $y^2 = \lambda$, $2xy = 2\lambda y$, $x + y^2 = 4$.
3. Phương trình 2: $2y(x - \lambda) = 0 \Rightarrow y = 0$ hoặc $x = \lambda$.
   - $y = 0$: $x = 4$, $f(4, 0) = 0$.
   - $x = \lambda = y^2$: ràng buộc thành $x + x = 4 \Rightarrow x = 2$, $y^2 = 2 \Rightarrow y = \pm\sqrt{2}$.
4. $f(2, \pm\sqrt{2}) = 2 \cdot (\sqrt{2})^2 = 2 \cdot 2 = 4$.
5. So sánh $4$ và $0$: cực đại bằng 4.

**Vì sao các phương án khác sai:**
- A. $\dfrac{1}{4}$: đáp số của câu 99 (ràng buộc $x + y^2 = 1$). Đổi hằng số ràng buộc thì kết quả đổi.
- C. $\dfrac{1}{8}$ và D. $-\dfrac{1}{4}$: không ứng với điểm nào của hệ; $f = xy^2$ tại các nghiệm chỉ bằng 0 hoặc 4.

**Lỗi dễ mắc:** học thuộc đáp số ví dụ bài giảng mà không đọc kỹ số trong đề.
:::
::::

:::: cau Câu 269 · Đề mẫu 3 — Từ xa · 📘 ĐỀ MẪU
Tìm giá trị cực đại của hàm: $f(x, y) = x^2y$ với điều kiện ràng buộc: $x^2 + y = 3$.

::: giai
**Kết quả:** giá trị cực đại bằng $\dfrac{9}{4}$, đạt tại $x = \pm\sqrt{\dfrac{3}{2}}$, $y = \dfrac{3}{2}$.

**Cách giải từng bước:**
1. $f = x^2 y$, $g = x^2 + y$, $k = 3$.
2. $f_x = 2xy$ (coi $y$ là hằng số, đạo hàm $x^2$ là $2x$); $f_y = x^2$; $g_x = 2x$; $g_y = 1$.
3. Hệ:

$$
\begin{cases} 2xy = \lambda \cdot 2x & (1) \\ x^2 = \lambda \cdot 1 & (2) \\ x^2 + y = 3 & (3) \end{cases}
$$

4. (1): $2xy - 2\lambda x = 0 \Rightarrow 2x(y - \lambda) = 0 \Rightarrow x = 0$ hoặc $y = \lambda$.
   - **$x = 0$:** (2) cho $\lambda = 0$; (3) cho $y = 3$. Điểm $(0, 3)$, $f = 0 \cdot 3 = 0$.
   - **$y = \lambda$:** (2) cho $\lambda = x^2$, nên $y = x^2$. Thay vào (3): $x^2 + x^2 = 3 \Rightarrow 2x^2 = 3 \Rightarrow x^2 = \dfrac{3}{2}$, $x = \pm\sqrt{\dfrac{3}{2}}$, $y = \dfrac{3}{2}$.
5. Tính $f$:

$$
f = x^2 \cdot y = \frac{3}{2} \cdot \frac{3}{2} = \frac{9}{4}
$$

6. So sánh $\dfrac{9}{4}$ với $0$: cực đại bằng $\dfrac{9}{4}$ ($= 2.25$).

Bài giải theo kiểu đi thi: xem PDF2, dạng Lagrange.

**Lỗi dễ mắc:** chia (1) cho $x$ mà không xét $x = 0$; tính $f$ bằng cách thay $x = \sqrt{1.5}$ rồi làm tròn (ra số lẻ), trong khi chỉ cần $x^2 = \dfrac{3}{2}$.
:::
::::

:::: cau Câu 273 · Hệ thống — LTTN tổng hợp lần 3 · 🖥️ Hệ thống
Khi giải bài toán "Tìm cực trị của hàm $f(x, y) = x^2 + y^2$ với điều kiện ràng buộc $2x + y = 4$" bằng phương pháp nhân tử Lagrange, ta tìm được giá trị của nhân tử Lagrange $\lambda$ là:

::: pa
- A. $\lambda = \dfrac{4}{5}$
- B. $\lambda = \dfrac{3}{5}$
- C. $\lambda = \dfrac{8}{5}$
- D. $\lambda = \dfrac{3}{4}$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. $f_x = 2x$, $f_y = 2y$; $g = 2x + y$, $g_x = 2$, $g_y = 1$; $k = 4$.
2. Hệ: $2x = 2\lambda$, $2y = \lambda$, $2x + y = 4$.
3. Phương trình 1: $x = \lambda$. Phương trình 2: $y = \dfrac{\lambda}{2}$.
4. Thay vào ràng buộc:

$$
2\lambda + \frac{\lambda}{2} = 4 \Rightarrow \frac{4\lambda}{2} + \frac{\lambda}{2} = 4 \Rightarrow \frac{5\lambda}{2} = 4 \Rightarrow 5\lambda = 8 \Rightarrow \lambda = \frac{8}{5}
$$

(Khi đó $x = \dfrac{8}{5}$, $y = \dfrac{4}{5}$.)

**Vì sao các phương án khác sai:**
- A. $\dfrac{4}{5}$: đó là giá trị của $y$, không phải $\lambda$.
- B. $\dfrac{3}{5}$ và D. $\dfrac{3}{4}$: không ứng với cách tính đúng nào; thường do giải phương trình bậc nhất sai (ví dụ quy đồng $2\lambda + \dfrac{\lambda}{2}$ thành $\dfrac{3\lambda}{2}$).

**Lỗi dễ mắc:** viết $2y = 2\lambda$ (quên rằng $g_y = 1$), ra $y = \lambda$ và $\lambda = \dfrac{4}{3}$.
:::
::::

### Lỗi hay gặp

- Thiếu phương trình ràng buộc: hệ Lagrange gồm $f_x = \lambda g_x$, $f_y = \lambda g_y$ **và** $g(x, y) = k$.
- Khử $\lambda$ sai: chia hai phương trình cho nhau hoặc rút $\lambda$ từ mỗi phương trình rồi cho bằng nhau; cẩn thận khi chia cho biến có thể bằng 0.
- Đề hỏi giá trị cực trị mà trả lời điểm (hoặc $\lambda$), hoặc ngược lại; ràng buộc có bình phương thì nghiệm có thể là $\pm$.

::: luyen Luyện thêm dạng 12.1 (bài biên soạn)
**Câu L-12.1.1.** Giá trị cực đại của $f(x, y) = -x^2 - 2y^2$ với điều kiện $x + y = 3$ là:

- A. $6$
- B. $-6$
- C. $-9$
- D. $-6{,}75$

**Đáp án:** B.

1. Hệ Lagrange: $-2x = \lambda$; $-4y = \lambda$; $x + y = 3$.
2. Từ hai phương trình đầu: $-2x = -4y \Rightarrow x = 2y$. Thay vào ràng buộc: $3y = 3 \Rightarrow y = 1$, $x = 2$.
3. $f(2, 1) = -4 - 2 = -6$.

Nhiễu: A bỏ dấu trừ; C lấy điểm $(3, 0)$ trên ràng buộc nhưng không phải tối ưu; D chia đều $x = y = 1{,}5$.

**Câu L-12.1.2.** Hàm $f(x, y) = x^2 + y^2$ với điều kiện $x + 2y = 10$ đạt cực tiểu tại:

- A. $(4;\, 2)$
- B. $\left(\dfrac{10}{3};\, \dfrac{10}{3}\right)$
- C. $(2;\, 4)$
- D. $(5;\, 2{,}5)$

**Đáp án:** C.

1. Hệ Lagrange: $2x = \lambda$; $2y = 2\lambda$; $x + 2y = 10$.
2. Từ phương trình thứ hai $y = \lambda$, từ phương trình đầu $x = \dfrac{\lambda}{2}$, nên $y = 2x$. Thay: $x + 4x = 10 \Rightarrow x = 2$, $y = 4$.
3. Cực tiểu tại $(2;\, 4)$, $f = 4 + 16 = 20$.

Nhiễu: A đảo tọa độ (không thỏa ràng buộc: $4 + 4 = 8$); B và D thỏa ràng buộc nhưng cho $f$ lớn hơn ($22{,}2$ và $31{,}25$).
:::

## Dạng 12.2.a. Tối đa hóa lợi ích, phân bổ nguồn lực (thuộc chủ đề 12.2)

::: kien_thuc
**Bài toán tối đa hóa lợi ích.** Một người có thu nhập $I$ (USD), mua $x$ đơn vị hàng thứ nhất giá $p_1$ và $y$ đơn vị hàng thứ hai giá $p_2$. Tiền chi ra là $p_1 x + p_2 y$, phải bằng thu nhập: **$p_1 x + p_2 y = I$** (đường ngân sách). Mức hài lòng gọi là **lợi ích** $U(x, y)$. Cần chọn $x$, $y$ để $U$ lớn nhất.

**Bài toán phân bổ nguồn lực.** Nhà sản xuất dùng $x$ đơn vị vốn (giá $p_1$) và $y$ đơn vị lao động (giá $p_2$), sản lượng $f(x, y)$, tổng chi phí cố định là $I$. Cùng dạng toán: lớn nhất $f$ với $p_1 x + p_2 y = I$.

**Hàm Cobb–Douglas** là hàm dạng $A x^a y^b$ ($A$, $a$, $b$ là số dương), ví dụ $U = 10x^{0.6}y^{0.4}$. Hầu hết câu trong đề dùng hàm này.

**Nhắc lại lũy thừa (Bài 0):** $(x^a)' = a x^{a-1}$ với mọi số mũ $a$, kể cả số thập phân: $(x^{0.6})' = 0.6x^{0.6 - 1} = 0.6x^{-0.4}$. Số mũ âm nghĩa là nghịch đảo: $x^{-0.4} = \dfrac{1}{x^{0.4}}$. Khi chia: $\dfrac{x^m}{x^n} = x^{m-n}$.

**Đường bàng quan** là đường mức của $U$: các giỏ hàng $(x, y)$ cho **cùng mức lợi ích**. Điểm tối ưu là nơi đường ngân sách **tiếp xúc** đường bàng quan cao nhất mà ngân sách còn với tới.
:::

::: cong_thuc
**Hệ Lagrange cho bài ngân sách** ($g = p_1 x + p_2 y$, nên $g_x = p_1$, $g_y = p_2$):

$$
\begin{cases} U_x = \lambda p_1 \\ U_y = \lambda p_2 \\ p_1 x + p_2 y = I \end{cases}
\qquad \Rightarrow \qquad \frac{U_x}{U_y} = \frac{p_1}{p_2}
$$

Chia phương trình 1 cho phương trình 2 thì $\lambda$ mất đi; vế phải là **tỉ số giá**.

**Với Cobb–Douglas** $U = A x^a y^b$:

$$
U_x = A a x^{a-1} y^b, \qquad U_y = A b x^a y^{b-1}, \qquad \frac{U_x}{U_y} = \frac{a}{b} \cdot \frac{y}{x}
$$

**Công thức kiểm tra nhanh** (hệ quả của cách giải trên, dùng để dò đáp án trắc nghiệm):

$$
x^{*} = \frac{a}{a+b} \cdot \frac{I}{p_1}, \qquad y^{*} = \frac{b}{a+b} \cdot \frac{I}{p_2}
$$

Nghĩa là: phần tiền chi cho mỗi hàng **tỉ lệ với số mũ** của hàng đó. Ví dụ $a = 0.6$, $b = 0.4$ thì 60% thu nhập mua hàng thứ nhất, 40% mua hàng thứ hai.

**Nhân tử** $\lambda = \dfrac{U_x}{p_1}$ (tính tại điểm tối ưu).
:::

::: nhan_dien
- **Từ khóa:** "chi … USD để mua", "giá … mỗi đơn vị", "lợi ích", "sản lượng", "vốn", "lao động", "phân bổ", "tối đa".
- **Đề yêu cầu:** số đơn vị mỗi loại ($x$, $y$), đôi khi thêm lợi ích tối đa hoặc $\lambda$.
- **Các bước:**
  1. Gọi tên biến, viết ràng buộc $p_1 x + p_2 y = I$ (đơn vị tiền phải thống nhất).
  2. Tính $U_x$, $U_y$ (hạ số mũ xuống, trừ số mũ đi 1).
  3. Lập hệ Lagrange, chia hai phương trình đầu, rút gọn được quan hệ dạng $y = (\text{số}) \cdot x$.
  4. Thay vào ràng buộc tìm $x$, rồi $y$.
  5. Nếu đề hỏi lợi ích tối đa: thay $x$, $y$ vào $U$. Nếu hỏi $\lambda$: $\lambda = \dfrac{U_x}{p_1}$.
  6. Kiểm tra: $p_1 x + p_2 y$ có đúng bằng $I$ không; dùng công thức kiểm tra nhanh.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Người tiêu dùng có 100 USD, giá hai hàng là 2 USD và 4 USD, lợi ích $U = x^{0.5}y^{0.5}$. Tìm $x$, $y$.

- Ràng buộc: $2x + 4y = 100$.
- $U_x = 0.5x^{-0.5}y^{0.5}$, $U_y = 0.5x^{0.5}y^{-0.5}$.
- Chia: $\dfrac{U_x}{U_y} = \dfrac{0.5}{0.5} \cdot \dfrac{y}{x} = \dfrac{y}{x}$. Tỉ số giá: $\dfrac{2}{4} = \dfrac{1}{2}$. Vậy $\dfrac{y}{x} = \dfrac{1}{2} \Rightarrow x = 2y$.
- Thay vào ràng buộc: $2(2y) + 4y = 100 \Rightarrow 8y = 100 \Rightarrow y = 12.5$, $x = 25$.
- Kiểm tra nhanh: $x^{*} = \dfrac{0.5}{1} \cdot \dfrac{100}{2} = 25$, $y^{*} = \dfrac{0.5}{1} \cdot \dfrac{100}{4} = 12.5$. Khớp.

**Vì sao $\dfrac{U_x}{U_y} = \dfrac{a}{b} \cdot \dfrac{y}{x}$:** ví dụ $U = 10x^{0.6}y^{0.4}$:

$$
\frac{U_x}{U_y} = \frac{6x^{-0.4}y^{0.4}}{4x^{0.6}y^{-0.6}} = \frac{6}{4} \cdot x^{-0.4-0.6} \cdot y^{0.4-(-0.6)} = \frac{3}{2} \cdot x^{-1} \cdot y^{1} = \frac{3y}{2x}
$$
:::

![Đường ngân sách tiếp xúc đường bàng quan, Ví dụ 4](../hinh/b12-vd4-loi-ich.png)

*Nhìn vào đâu: đường thẳng xanh là mọi giỏ hàng tiêu vừa hết 600 USD. Đường bàng quan chấm (thấp) cắt đường ngân sách hai lần: mua được nhưng chưa tối ưu. Đường bàng quan nét đứt (cao) nằm hẳn trên đường ngân sách: không đủ tiền. Đường bàng quan đỏ vừa chạm đường ngân sách tại $(18;\ 8)$: đó là lợi ích lớn nhất có thể đạt.*

### Giải toàn bộ câu ngân hàng thuộc dạng 12.2.a (6 câu)

:::: cau Câu 101 · Ví dụ 4, Bài 12 · 📖 Ví dụ bài giảng
Một người tiêu dùng chi 600 USD để mua sắm hai loại hàng hoá, trong đó hàng hoá thứ nhất có giá 20 USD mỗi đơn vị và hàng hoá thứ hai có giá 30 USD mỗi đơn vị. Giả sử lợi ích người tiêu dùng thu được khi có $x$ đơn vị hàng hoá thứ nhất và $y$ đơn vị hàng hoá thứ hai là $U(x, y) = 10x^{0.6} \cdot y^{0.4}$. Người đó nên mua bao nhiêu đơn vị mỗi loại để thu được lợi ích tối đa?

::: giai
**Kết quả:** mua $x = 18$ đơn vị hàng thứ nhất và $y = 8$ đơn vị hàng thứ hai.

**Cách giải từng bước:**
1. Ràng buộc: $20x + 30y = 600$ ($g_x = 20$, $g_y = 30$).
2. Đạo hàm:

$$
U_x = 10 \cdot 0.6 \cdot x^{-0.4}y^{0.4} = 6x^{-0.4}y^{0.4}, \qquad U_y = 10 \cdot 0.4 \cdot x^{0.6}y^{-0.6} = 4x^{0.6}y^{-0.6}
$$

3. Hệ:

$$
\begin{cases} 6x^{-0.4}y^{0.4} = 20\lambda \\ 4x^{0.6}y^{-0.6} = 30\lambda \\ 20x + 30y = 600 \end{cases}
$$

4. Chia phương trình 1 cho phương trình 2 (xem cách rút gọn ở mục D):

$$
\frac{3y}{2x} = \frac{20}{30} = \frac{2}{3} \Rightarrow 3y \cdot 3 = 2x \cdot 2 \Rightarrow 9y = 4x \Rightarrow x = \frac{9y}{4}
$$

5. Thay vào ràng buộc:

$$
20 \cdot \frac{9y}{4} + 30y = 600 \Rightarrow 45y + 30y = 600 \Rightarrow 75y = 600 \Rightarrow y = 8
$$

6. $x = \dfrac{9 \cdot 8}{4} = 18$. Kiểm tra: $20 \cdot 18 + 30 \cdot 8 = 360 + 240 = 600$. Đúng.
7. Bài giảng ghi $\lambda = 0.3 \cdot 18^{-0.4} \cdot 8^{0.4}$ (từ phương trình 1: $\lambda = \dfrac{6x^{-0.4}y^{0.4}}{20}$). Bổ sung: $\lambda \approx 0.2169$, lợi ích tối đa $U(18, 8) \approx 130.14$.

Kiểm tra nhanh: $x^{*} = 0.6 \cdot \dfrac{600}{20} = 18$, $y^{*} = 0.4 \cdot \dfrac{600}{30} = 8$.

**Lỗi dễ mắc:** đạo hàm $x^{0.6}$ thành $0.6x^{1.6}$; viết tỉ số giá ngược thành $\dfrac{30}{20}$, ra $9x = 4y$ (sai).
:::
::::

:::: cau Câu 102 · Ví dụ 5, Bài 12 · 📖 Ví dụ bài giảng
Một nhà sản xuất dành 600,000 USD cho việc sản xuất một loại sản phẩm và xác định được rằng nếu $x$ đơn vị vốn và $y$ đơn vị lao động được phân bổ cho sản xuất thì sản lượng thu được là $f(x, y) = 120x^{4/5} \cdot y^{1/5}$ đơn vị. Giả sử rằng chi phí cho mỗi đơn vị vốn là 3,000 USD và chi phí cho mỗi đơn vị lao động là 5,000 USD. Xác định số đơn vị vốn và lao động được phân bổ cho sản xuất để nhà sản xuất thu được sản lượng tối đa.

::: giai
**Kết quả:** 160 đơn vị vốn và 24 đơn vị lao động; $\lambda \approx 0.0219$.

**Cách giải từng bước:**
1. Ràng buộc: $3{,}000x + 5{,}000y = 600{,}000$.
2. Đạo hàm ($\dfrac{4}{5} - 1 = -\dfrac{1}{5}$, $\dfrac{1}{5} - 1 = -\dfrac{4}{5}$):

$$
f_x = 120 \cdot \frac{4}{5} x^{-1/5}y^{1/5} = 96x^{-1/5}y^{1/5}, \qquad f_y = 120 \cdot \frac{1}{5} x^{4/5}y^{-4/5} = 24x^{4/5}y^{-4/5}
$$

3. Hệ: $96x^{-1/5}y^{1/5} = 3{,}000\lambda$; $24x^{4/5}y^{-4/5} = 5{,}000\lambda$; $3{,}000x + 5{,}000y = 600{,}000$.
4. Chia phương trình 1 cho 2:

$$
\frac{96}{24} \cdot \frac{y}{x} = \frac{3{,}000}{5{,}000} \Rightarrow \frac{4y}{x} = \frac{3}{5} \Rightarrow 20y = 3x \Rightarrow x = \frac{20y}{3}
$$

(bài giảng viết dạng tương đương $\dfrac{4y}{3x} = \dfrac{1}{5}$).

5. Thay vào ràng buộc:

$$
3{,}000 \cdot \frac{20y}{3} + 5{,}000y = 600{,}000 \Rightarrow 20{,}000y + 5{,}000y = 600{,}000 \Rightarrow 25{,}000y = 600{,}000 \Rightarrow y = 24
$$

6. $x = \dfrac{20 \cdot 24}{3} = 160$.
7. $\lambda = \dfrac{96}{3{,}000}x^{-1/5}y^{1/5} = 0.032 \cdot \left(\dfrac{24}{160}\right)^{1/5} = 0.032 \cdot 0.15^{1/5} \approx 0.032 \cdot 0.6843 \approx 0.0219$.

Kiểm tra nhanh: $x^{*} = \dfrac{4}{5} \cdot \dfrac{600{,}000}{3{,}000} = 160$, $y^{*} = \dfrac{1}{5} \cdot \dfrac{600{,}000}{5{,}000} = 24$. Bổ sung: sản lượng tối đa $f(160, 24) \approx 13{,}138$ đơn vị.

**Lỗi dễ mắc:** nhầm $x$ là lao động; đạo hàm $x^{4/5}$ thành $\dfrac{4}{5}x^{1/5}$ (phải là $x^{-1/5}$).
:::
::::

:::: cau Câu 161 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Một người tiêu dùng chi 280 USD để mua sắm hai loại hàng hóa, hàng hóa thứ nhất có giá 2 USD mỗi đơn vị và hàng hóa thứ hai có giá 5 USD mỗi đơn vị. Giả sử rằng lợi ích mà người đó thu được từ việc có $x$ đơn vị hàng hóa thứ nhất và $y$ đơn vị hàng hóa thứ hai là $U(x,y) = 100x^{0.25}y^{0.75}$. Người đó nên mua bao nhiêu đơn vị hàng hóa mỗi loại để thu được lợi ích tối đa?

::: pa
- A. $x = 45;\ y = 38$
- B. $x = 30;\ y = 44$
- C. $x = 50;\ y = 36$
- D. $x = 35;\ y = 42$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. Ràng buộc: $2x + 5y = 280$.
2. $U_x = 100 \cdot 0.25 x^{-0.75}y^{0.75} = 25x^{-0.75}y^{0.75}$; $U_y = 100 \cdot 0.75 x^{0.25}y^{-0.25} = 75x^{0.25}y^{-0.25}$.
3. Chia: $\dfrac{U_x}{U_y} = \dfrac{25}{75} \cdot \dfrac{y}{x} = \dfrac{y}{3x}$. Bằng tỉ số giá $\dfrac{2}{5}$:

$$
\frac{y}{3x} = \frac{2}{5} \Rightarrow 5y = 6x \Rightarrow y = \frac{6x}{5}
$$

4. Thay vào ràng buộc: $2x + 5 \cdot \dfrac{6x}{5} = 280 \Rightarrow 2x + 6x = 280 \Rightarrow 8x = 280 \Rightarrow x = 35$; $y = \dfrac{6 \cdot 35}{5} = 42$.

Kiểm tra nhanh: $x^{*} = 0.25 \cdot \dfrac{280}{2} = 35$, $y^{*} = 0.75 \cdot \dfrac{280}{5} = 42$.

**Vì sao các phương án khác sai:** cả bốn phương án đều tiêu vừa hết 280 USD ($2 \cdot 45 + 5 \cdot 38 = 280$, $2 \cdot 30 + 5 \cdot 44 = 280$, $2 \cdot 50 + 5 \cdot 36 = 280$), nên **không loại được bằng ngân sách**. Phải tính lợi ích:
- A. $U(45, 38) \approx 3{,}964$; B. $U(30, 44) \approx 3{,}998$; C. $U(50, 36) \approx 3{,}908$; đều nhỏ hơn D. $U(35, 42) \approx 4{,}013$.
- Đây là những giỏ hàng nằm trên đường ngân sách nhưng không thỏa $y = \dfrac{6x}{5}$.

![Bốn phương án trên đường ngân sách](../hinh/b12-cau-161.png)

*Nhìn vào đâu: các ô vuông xanh lá A, B, C đều nằm trên đường ngân sách nhưng nằm **dưới** đường bàng quan đỏ, tức lợi ích thấp hơn. Chỉ điểm D $(35;\ 42)$ là chỗ đường ngân sách chạm đường bàng quan đỏ.*

**Lỗi dễ mắc:** đảo số mũ của $x$ và $y$ (lấy 0.75 cho $x$) sẽ ra $x = 105$, $y = 14$; thấy không có phương án thì đoán bừa.
:::
::::

:::: cau Câu 181 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Một nhà đầu tư có 100,000 USD để đầu tư vào hai loại cổ phiếu A và B. Anh ta ước tính rằng nếu đầu tư $x$ nghìn đô-la vào cổ phiếu A và $y$ nghìn đô-la vào cổ phiếu B, thì tổng lợi nhuận thu được sẽ là $L(x,y) = 15x^{1/2}y^{1/2}$ nghìn đô-la. Nhà đầu tư nên phân bổ số tiền đầu tư vào cổ phiếu A và B như thế nào để thu được lợi nhuận tối đa?

::: pa
- A. $x = 60;\ y = 40$ (nghìn đô la)
- B. $x = 50;\ y = 50$ (nghìn đô la)
- C. $x = 40;\ y = 60$ (nghìn đô la)
- D. $x = 30;\ y = 70$ (nghìn đô la)
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Đổi đơn vị: 100,000 USD $= 100$ nghìn đô-la. Ràng buộc: $x + y = 100$ ($g_x = g_y = 1$).
2. $L_x = 15 \cdot \dfrac{1}{2} x^{-1/2}y^{1/2} = 7.5\sqrt{\dfrac{y}{x}}$; $L_y = 7.5\sqrt{\dfrac{x}{y}}$.
3. Hệ: $L_x = \lambda$, $L_y = \lambda$, nên $L_x = L_y$. Chia: $\dfrac{L_x}{L_y} = \dfrac{y}{x} = \dfrac{1}{1} \Rightarrow y = x$.
4. Ràng buộc: $x + x = 100 \Rightarrow x = 50$, $y = 50$.

Kiểm tra nhanh: hai số mũ bằng nhau ($\dfrac{1}{2}$ và $\dfrac{1}{2}$) và hai "giá" bằng nhau (cùng là 1), nên chia đôi số tiền.

**Vì sao các phương án khác sai:** cả bốn đều có $x + y = 100$, phải so lợi nhuận: A và C cho $L = 15\sqrt{2{,}400} \approx 734.8$; D cho $15\sqrt{2{,}100} \approx 687.4$; B cho $15\sqrt{2{,}500} = 15 \cdot 50 = 750$, lớn nhất.

**Lỗi dễ mắc:** viết ràng buộc $x + y = 100{,}000$ trong khi $x$, $y$ tính bằng nghìn đô-la.
:::
::::

:::: cau Câu 263 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Một người tiêu dùng có 400 USD để mua hai loại hàng hóa, trong đó hàng hóa thứ nhất có giá 8 USD/đơn vị và hàng hóa thứ hai có giá 10 USD/đơn vị. Hàm lợi ích của người tiêu dùng là $U(x,y) = 5x^{0.4} \cdot y^{0.6}$. Tìm số đơn vị hàng hóa mỗi loại để người tiêu dùng đạt lợi ích tối đa.

::: giai
**Kết quả:** mua 20 đơn vị hàng thứ nhất và 24 đơn vị hàng thứ hai.

**Cách giải từng bước:**
1. Gọi $x$, $y$ là số đơn vị hai hàng ($x, y$ dương). Ràng buộc ngân sách: $8x + 10y = 400$.
2. Đạo hàm:

$$
U_x = 5 \cdot 0.4 \cdot x^{-0.6}y^{0.6} = 2x^{-0.6}y^{0.6}, \qquad U_y = 5 \cdot 0.6 \cdot x^{0.4}y^{-0.4} = 3x^{0.4}y^{-0.4}
$$

3. Hệ Lagrange: $2x^{-0.6}y^{0.6} = 8\lambda$; $3x^{0.4}y^{-0.4} = 10\lambda$; $8x + 10y = 400$.
4. Chia phương trình 1 cho 2:

$$
\frac{2x^{-0.6}y^{0.6}}{3x^{0.4}y^{-0.4}} = \frac{8}{10} \Rightarrow \frac{2}{3} \cdot \frac{y}{x} = \frac{4}{5} \Rightarrow \frac{y}{x} = \frac{4}{5} \cdot \frac{3}{2} = \frac{6}{5} \Rightarrow y = \frac{6x}{5}
$$

5. Thay vào ràng buộc:

$$
8x + 10 \cdot \frac{6x}{5} = 400 \Rightarrow 8x + 12x = 400 \Rightarrow 20x = 400 \Rightarrow x = 20
$$

6. $y = \dfrac{6 \cdot 20}{5} = 24$. Kiểm tra: $8 \cdot 20 + 10 \cdot 24 = 160 + 240 = 400$.

Kiểm tra nhanh: $x^{*} = 0.4 \cdot \dfrac{400}{8} = 20$, $y^{*} = 0.6 \cdot \dfrac{400}{10} = 24$. Bổ sung: $\lambda = \dfrac{U_x}{8} \approx 0.279$, $U(20, 24) \approx 111.56$.

Bài giải theo kiểu đi thi: xem PDF2, dạng Lagrange.

**Lỗi dễ mắc:** gán số mũ 0.6 cho $x$; quên kiểm tra lại ngân sách.
:::
::::

:::: cau Câu 327 · Đề thi thật 12-12-2026 — mã 26723, tự luận câu 3 · ⭐ ĐỀ THẬT
Một người tiêu dùng chi 320 USD cho hai loại hàng hóa, hàng hóa thứ nhất có giá 2 USD mỗi đơn vị và hàng hóa thứ hai có giá 5 USD mỗi đơn vị. Giả sử rằng, lợi ích mà người đó thu được từ việc có $x$ đơn vị hàng hóa thứ nhất và $y$ đơn vị hàng hóa thứ hai là $U(x, y) = 80x^{0.25} \cdot y^{0.75}$. Người đó nên mua bao nhiêu đơn vị mỗi loại hàng hóa để thu được lợi ích tối đa? Lợi ích tối đa khi đó là bao nhiêu?

::: giai
**Kết quả** (khớp đáp án tham khảo của trung tâm luyện thi, chưa có đáp án chính thức của trường): mua $x = 40$ đơn vị hàng thứ nhất, $y = 48$ đơn vị hàng thứ hai; lợi ích tối đa $U \approx 3{,}668.9$.

**Cách giải từng bước:**
1. Gọi $x, y$ dương là số đơn vị hai hàng. Bài toán: tìm cực đại của $U = 80x^{0.25}y^{0.75}$ với ràng buộc $2x + 5y = 320$.
2. Đạo hàm riêng:

$$
U_x = 80 \cdot 0.25 \cdot x^{-0.75}y^{0.75} = 20x^{-0.75}y^{0.75}, \qquad U_y = 80 \cdot 0.75 \cdot x^{0.25}y^{-0.25} = 60x^{0.25}y^{-0.25}
$$

3. Hệ Lagrange:

$$
\begin{cases} 20x^{-0.75}y^{0.75} = 2\lambda & (1) \\ 60x^{0.25}y^{-0.25} = 5\lambda & (2) \\ 2x + 5y = 320 & (3) \end{cases}
$$

4. Chia (1) cho (2):

$$
\frac{20x^{-0.75}y^{0.75}}{60x^{0.25}y^{-0.25}} = \frac{2}{5} \Rightarrow \frac{1}{3} \cdot x^{-1} y^{1} = \frac{2}{5} \Rightarrow \frac{y}{3x} = \frac{2}{5} \Rightarrow 5y = 6x \Rightarrow y = \frac{6x}{5}
$$

5. Thay vào (3): $2x + 5 \cdot \dfrac{6x}{5} = 320 \Rightarrow 2x + 6x = 320 \Rightarrow 8x = 320 \Rightarrow x = 40$; $y = \dfrac{6 \cdot 40}{5} = 48$.
6. Nhân tử: $\lambda = \dfrac{U_x}{2} = 10 \cdot \left(\dfrac{48}{40}\right)^{0.75} = 10 \cdot 1.2^{0.75} \approx 11.465$.
7. Lợi ích tối đa. Mẹo tính tay: $x^{0.25}y^{0.75} = x \cdot \left(\dfrac{y}{x}\right)^{0.75}$, nên

$$
U = 80 \cdot 40 \cdot \left(\frac{48}{40}\right)^{0.75} = 3{,}200 \cdot 1.2^{0.75} \approx 3{,}200 \cdot 1.14653 \approx 3{,}668.9
$$

(bấm máy trực tiếp $80 \cdot 40^{0.25} \cdot 48^{0.75}$ cũng ra $\approx 3{,}668.9$).

8. Kiểm tra: $2 \cdot 40 + 5 \cdot 48 = 80 + 240 = 320$. Kiểm tra nhanh: $x^{*} = 0.25 \cdot \dfrac{320}{2} = 40$, $y^{*} = 0.75 \cdot \dfrac{320}{5} = 48$.

**Điều kiện đủ** (đáp án tham khảo có trình bày; bài giảng chỉ so sánh giá trị): với hàm Lagrange $L = 80x^{0.25}y^{0.75} + \lambda(320 - 2x - 5y)$, tại $(40, 48)$: $L_{xx} \approx -0.4299$, $L_{xy} \approx 0.3583$, $L_{yy} \approx -0.2986$. Định thức Hessian viền

$$
\left| \bar{H} \right| = \begin{vmatrix} 0 & 2 & 5 \\ 2 & L_{xx} & L_{xy} \\ 5 & L_{xy} & L_{yy} \end{vmatrix} = -4L_{yy} + 20L_{xy} - 25L_{xx} \approx 19.11
$$

dương, nên $(40, 48)$ là điểm cực đại có điều kiện. Nếu không nhớ công thức này, có thể lập luận như bài giảng: đây là nghiệm duy nhất có $x, y$ dương, và ở hai đầu đường ngân sách ($x = 0$ hoặc $y = 0$) thì $U = 0$, nên điểm này cho lợi ích lớn nhất.

![Đề thật: đường ngân sách tiếp xúc đường bàng quan](../hinh/b12-de-that-327.png)

*Nhìn vào đâu: đường ngân sách $2x + 5y = 320$ (xanh) cắt trục hoành tại 160 và trục tung tại 64. Đường bàng quan đỏ $U \approx 3{,}668.9$ chỉ chạm đường ngân sách tại đúng một điểm $(40;\ 48)$; tại đó độ dốc hai đường bằng nhau (bằng $-\dfrac{2}{5}$). Đường bàng quan chấm cắt đường ngân sách (chưa tối ưu), đường nét đứt nằm ngoài tầm ngân sách.*

Bài giải theo kiểu đi thi: xem PDF2, dạng Lagrange.

**Lỗi dễ mắc:**
- Chia nhầm (2) cho (1) mà vẫn để vế phải $\dfrac{2}{5}$, ra $y = \dfrac{2x}{15}$.
- Đạo hàm $x^{0.25}$ thành $0.25x^{1.25}$.
- Quên trả lời ý thứ hai (lợi ích tối đa), mất điểm.
:::
::::

### Lỗi hay gặp

- Viết ràng buộc thành $x + y = M$: đúng là $p_x x + p_y y = M$ (giá nhân số lượng).
- Chia đều ngân sách cho hai hàng: tỉ lệ chi tiêu phụ thuộc số mũ (với Cobb-Douglas, phần chi cho hàng 1 bằng số mũ của nó chia tổng số mũ).
- Mũ phân số: chia hai phương trình Lagrange cho nhau để triệt tiêu lũy thừa, ra quan hệ đơn giản giữa $x$ và $y$. Cuối cùng kiểm tra chi tiêu đúng bằng ngân sách.

::: luyen Luyện thêm dạng 12.2.a (bài biên soạn)
**Câu L-12.2.a.1.** Một người có 500 USD mua hai hàng hóa giá 5 USD và 10 USD mỗi đơn vị, lợi ích $U = 10x^{0{,}4}y^{0{,}6}$. Để lợi ích lớn nhất cần mua:

- A. $x = 60$, $y = 20$
- B. $x = 40$, $y = 30$
- C. $x = 50$, $y = 25$
- D. $x = 30$, $y = 40$

**Đáp án:** B.

1. Hệ Lagrange: $4x^{-0{,}6}y^{0{,}6} = 5\lambda$; $6x^{0{,}4}y^{-0{,}4} = 10\lambda$; $5x + 10y = 500$.
2. Chia phương trình đầu cho phương trình hai: $\dfrac{4y}{6x} = \dfrac{5}{10} \Rightarrow 8y = 6x \Rightarrow y = 0{,}75x$.
3. Thay vào ngân sách: $5x + 7{,}5x = 500 \Rightarrow 12{,}5x = 500 \Rightarrow x = 40$, $y = 30$ (chi $200 + 300 = 500$).

Nhiễu: A đảo tỉ lệ chi tiêu ($0{,}6$ cho hàng 1); C chia đôi ngân sách; D vượt ngân sách ($150 + 400 = 550$).

**Câu L-12.2.a.2.** Doanh nghiệp có 120 nghìn USD, mỗi đơn vị vốn giá 2, mỗi đơn vị lao động giá 4 (nghìn USD), sản lượng $Q = 20x^{2/3}y^{1/3}$ ($x$ vốn, $y$ lao động). Phân bổ tối ưu là:

- A. $x = 30$, $y = 15$
- B. $x = 20$, $y = 20$
- C. $x = 40$, $y = 10$
- D. $x = 40$, $y = 20$

**Đáp án:** C.

1. Hệ Lagrange: $\dfrac{40}{3}x^{-1/3}y^{1/3} = 2\lambda$; $\dfrac{20}{3}x^{2/3}y^{-2/3} = 4\lambda$; $2x + 4y = 120$.
2. Chia phương trình đầu cho phương trình hai: $\dfrac{2y}{x} = \dfrac{2}{4} \Rightarrow x = 4y$.
3. Thay vào ngân sách: $8y + 4y = 120 \Rightarrow y = 10$, $x = 40$ (chi $80 + 40 = 120$).

Nhiễu: A chia đôi ngân sách; B đảo tỉ lệ số mũ; D vượt ngân sách ($80 + 80 = 160$).
:::

## Dạng 12.2.b. Bài toán thực tiễn: lập hàm mục tiêu và ràng buộc (thuộc chủ đề 12.2)

::: kien_thuc
Bài toán bằng lời (rào đất, làm hộp, chi tiền quảng cáo) khó ở bước **chuyển lời thành công thức**, còn giải hệ thì như Dạng 12.1.

- **Hàm mục tiêu** $f$: đại lượng cần **lớn nhất** (doanh số, lợi nhuận, sản lượng) hoặc **nhỏ nhất** (chiều dài rào, chi phí).
- **Ràng buộc** $g = k$: đại lượng **bị cố định** (diện tích cho trước, ngân sách cho trước).
- **Đơn vị:** nếu $x$, $y$ tính bằng nghìn đô-la thì ngân sách cũng phải viết bằng nghìn đô-la: 60,000 USD $= 60$ nghìn, ràng buộc là $x + y = 60$.
:::

::: cong_thuc
Mẫu chung:

$$
\text{Tìm cực đại (hoặc cực tiểu) của } f(x, y) \text{ với điều kiện } g(x, y) = k
$$

- Hình chữ nhật cạnh $x$, $y$: diện tích $xy$; rào 4 mặt dài $2x + 2y$; rào 3 mặt (bỏ một cạnh $x$) dài $x + 2y$.
- Ngân sách chia cho hai khoản: $x + y = \text{tổng tiền}$ (cùng đơn vị với $x$, $y$).
:::

::: nhan_dien
- **Từ khóa:** "rào", "diện tích", "chi … cho …", "bản chất của bài toán này là".
- **Các bước:**
  1. Đặt tên biến, ghi đơn vị.
  2. Viết hàm mục tiêu và xác định cần cực đại hay cực tiểu (bán nhiều nhất là cực đại; tốn ít nhất là cực tiểu).
  3. Viết ràng buộc, đổi đơn vị cho khớp.
  4. Giải hệ Lagrange, loại nghiệm âm (độ dài, số tiền phải dương).
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Rào một mảnh vườn hình chữ nhật diện tích 200 m$^2$, rào cả 4 mặt. Tìm chiều dài rào nhỏ nhất.

- $f = 2x + 2y$, ràng buộc $xy = 200$; $f_x = 2$, $f_y = 2$, $g_x = y$, $g_y = x$.
- Hệ: $2 = \lambda y$, $2 = \lambda x$. Chia: $\dfrac{2}{2} = \dfrac{y}{x} \Rightarrow x = y$.
- $x \cdot x = 200 \Rightarrow x = \sqrt{200} \approx 14.14$ m. Rào nhỏ nhất $4 \cdot 14.14 \approx 56.6$ m (mảnh vườn hình vuông).
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 12.2.b (2 câu)

:::: cau Câu 103 · Ví dụ 6, Bài 12 · 📖 Ví dụ bài giảng
Bộ phận quản lý đường cao tốc dự định quây rào một khu vực dừng nghỉ cho những người lái xe ô tô dọc theo một con đường cao tốc lớn. Khu vực dừng nghỉ có dạng hình chữ nhật, với diện tích 5,000 m$^2$ và ba mặt không kề với đường cao tốc sẽ được rào lại. Hỏi tổng chiều dài cần rào lại có giá trị nhỏ nhất là bao nhiêu? (Hình: cạnh $x$ dọc theo đường cao tốc, hai cạnh $y$ vuông góc với đường; cạnh dọc đường cao tốc không rào.)

::: giai
**Kết quả:** tổng chiều dài rào nhỏ nhất là 200 m (khu đất dài 100 m dọc đường cao tốc, rộng 50 m).

**Cách giải từng bước:**
1. Rào ba mặt: một cạnh $x$ (đối diện đường cao tốc) và hai cạnh $y$. Hàm mục tiêu: $f(x, y) = x + 2y$ (cần nhỏ nhất).
2. Ràng buộc diện tích: $xy = 5{,}000$, tức $g = xy$, $k = 5{,}000$.
3. Đạo hàm: $f_x = 1$, $f_y = 2$, $g_x = y$, $g_y = x$.
4. Hệ:

$$
\begin{cases} 1 = \lambda y \\ 2 = \lambda x \\ xy = 5{,}000 \end{cases}
$$

5. Chia phương trình 2 cho 1: $\dfrac{2}{1} = \dfrac{\lambda x}{\lambda y} = \dfrac{x}{y} \Rightarrow x = 2y$.
6. Thay vào ràng buộc: $2y \cdot y = 5{,}000 \Rightarrow y^2 = 2{,}500 \Rightarrow y = 50$ (độ dài phải dương, bỏ $y = -50$).
7. $x = 2 \cdot 50 = 100$, $\lambda = \dfrac{1}{y} = \dfrac{1}{50}$.
8. Chiều dài rào: $f(100, 50) = 100 + 2 \cdot 50 = 200$ m.

![Rào ba mặt](../hinh/b12-vd6-rao.png)

*Nhìn vào đâu: đường cong xanh là mọi kích thước có diện tích 5,000 m$^2$. Các đường thẳng là các mức rào $x + 2y = c$. Đường 160 m không chạm đường cong (không đủ rào); đường 240 m cắt đường cong (thừa rào). Đường 200 m vừa chạm tại $(100;\ 50)$: đó là mức rào nhỏ nhất.*

**Lỗi dễ mắc:** dùng chu vi $2x + 2y$ (rào cả 4 mặt) sẽ ra khu đất vuông và kết quả khác; lấy cả nghiệm âm.
:::
::::

:::: cau Câu 276 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Rajit dự định chi 60,000 USD cho phát triển và quảng bá cho một cuốn sách mới. Anh ấy ước tính rằng nếu chi $x$ nghìn đô-la cho phát triển và $y$ nghìn đô-la cho quảng bá thì sẽ bán được $S(x,y) = 20x^{3/2}y$ bản của cuốn sách đó. Rajit nên phân bổ nguồn tiền trên vào việc phát triển và quảng bá như thế nào để thu được doanh số tối đa? Bản chất của bài toán này là:

::: pa
- A. Tìm $(x, y)$ để hàm hai biến $S(x,y)$ đạt cực đại, với điều kiện $x+y=60$.
- B. Tìm $(x, y)$ để hàm hai biến $S(x,y)$ đạt cực đại, với điều kiện $x+y=60{,}000$.
- C. Tìm $(x, y)$ để hàm hai biến $S(x,y)$ đạt cực tiểu, với điều kiện $x+y=60$.
- D. Tìm $(x, y)$ để hàm hai biến $S(x,y)$ đạt cực tiểu, với điều kiện $x+y=60{,}000$.
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. Mục tiêu: "doanh số tối đa", nên tìm **cực đại** của $S$. Loại C và D.
2. Ràng buộc: tổng tiền chi cho hai khoản là $x + y$, nhưng $x$, $y$ tính bằng **nghìn** đô-la. 60,000 USD $= 60$ nghìn đô-la, nên $x + y = 60$. Loại B.

**Vì sao các phương án khác sai:**
- B: dùng 60,000 trong khi $x$, $y$ đã tính bằng nghìn đô-la (không thống nhất đơn vị).
- C, D: tìm cực tiểu, ngược mục tiêu "tối đa". D còn sai cả đơn vị.

Bổ sung (đề không hỏi): giải tiếp bằng Lagrange, $\dfrac{S_x}{S_y} = \dfrac{30x^{1/2}y}{20x^{3/2}} = \dfrac{3y}{2x} = 1 \Rightarrow x = \dfrac{3y}{2}$, thay vào $x + y = 60$ được $x = 36$, $y = 24$ (nghìn đô-la).

**Lỗi dễ mắc:** quên đổi đơn vị, chọn B.
:::
::::

### Lỗi hay gặp

- Đếm sai số cạnh cần rào (cạnh giáp đường, giáp tường không rào): hàm mục tiêu là $x + 2y$, không phải $2x + 2y$.
- Không viết rõ hàm mục tiêu và ràng buộc trước khi lập hệ Lagrange.
- Đề hỏi tổng chiều dài rào mà chỉ trả lời một cạnh.

::: luyen Luyện thêm dạng 12.2.b (bài biên soạn)
**Câu L-12.2.b.1.** Rào một khu đất hình chữ nhật diện tích 800 m$^2$, một cạnh dài $x$ giáp tường không cần rào, ba cạnh còn lại ($x$, $y$, $y$) phải rào. Tổng chiều dài rào nhỏ nhất là:

- A. $113{,}1$ m
- B. $84{,}85$ m
- C. $40$ m
- D. $80$ m

**Đáp án:** D.

1. Tìm cực tiểu $L = x + 2y$ với ràng buộc $xy = 800$. Hệ Lagrange: $1 = \lambda y$; $2 = \lambda x$; $xy = 800$.
2. Chia: $\dfrac{1}{2} = \dfrac{y}{x} \Rightarrow x = 2y$. Thay: $2y^2 = 800 \Rightarrow y^2 = 400 \Rightarrow y = 20$, $x = 40$.
3. $L = 40 + 2 \cdot 20 = 80$ m.

Nhiễu: A rào cả 4 cạnh của hình vuông ($4\sqrt{800}$); B chọn hình vuông rồi rào 3 cạnh ($3\sqrt{800}$); C chỉ là cạnh $x$.
:::

## Dạng 12.3. Cực trị có điều kiện của hàm ba biến

::: kien_thuc
Khi hàm có ba biến $f(x, y, z)$ với một ràng buộc $g(x, y, z) = k$, cách làm giống hệt hàm hai biến, chỉ thêm một phương trình cho biến $z$. Hệ có **4 ẩn** ($x$, $y$, $z$, $\lambda$) và **4 phương trình**.

**Hộp chữ nhật** cao $x$, dài $y$, rộng $z$:
- Thể tích: $xyz$.
- Đáy và nắp: mỗi mặt diện tích $yz$.
- Mặt bên: hai mặt $xy$ và hai mặt $xz$, tổng $2xy + 2xz$.
- Chi phí = (giá mỗi inch vuông) nhân (diện tích), cộng tất cả các mặt.
:::

::: cong_thuc
$$
\begin{cases} f_x = \lambda g_x \\ f_y = \lambda g_y \\ f_z = \lambda g_z \\ g(x, y, z) = k \end{cases}
$$

Mẹo: so hai phương trình có dạng giống nhau (đối xứng) để được quan hệ như $y = z$, rồi biểu diễn biến còn lại theo $y$, thay vào ràng buộc.
:::

::: nhan_dien
- **Từ khóa:** ba kích thước, hộp, thể tích cho trước, chi phí vật liệu khác nhau cho từng mặt.
- **Các bước:**
  1. Lập hàm chi phí theo từng mặt, cộng lại, rút gọn.
  2. Ràng buộc thể tích $xyz = V$.
  3. Lập hệ 4 phương trình, rút $\lambda$ từ hai phương trình để so sánh, tìm quan hệ giữa các biến.
  4. Thay vào ràng buộc, tính chi phí.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Tìm cực đại của $f = xyz$ với $x + y + z = 6$ ($x, y, z$ dương).

- $f_x = yz$, $f_y = xz$, $f_z = xy$; $g_x = g_y = g_z = 1$.
- Hệ: $yz = \lambda$, $xz = \lambda$, $xy = \lambda$. Từ $yz = xz$ (chia hai vế cho $z$ dương) được $y = x$; từ $xz = xy$ được $z = y$.
- $x = y = z$; ràng buộc $3x = 6 \Rightarrow x = 2$. Cực đại $f = 2 \cdot 2 \cdot 2 = 8$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 12.3 (1 câu)

:::: cau Câu 105 · Ví dụ 8, Bài 12 · 📖 Ví dụ bài giảng
Mike đang làm một chiếc hộp được trang trí công phu từ vật liệu có giá 1 USD mỗi inch vuông cho mặt đáy, 2 USD mỗi inch vuông cho các mặt bên và 5 USD mỗi inch vuông cho nắp hộp. Nếu thể tích của chiếc hộp là 96 inches khối thì Mike nên chọn các kích thước của chiếc hộp như thế nào để tối thiểu hóa tổng chi phí làm hộp? Tổng chi phí tối thiểu đó bằng bao nhiêu? (Hình: hộp chữ nhật có chiều cao $x$, chiều dài $y$, chiều rộng $z$.)

::: giai
**Kết quả:** hộp cao 6 inches, đáy vuông cạnh 4 inches ($x = 6$, $y = z = 4$, $\lambda = 2$); chi phí tối thiểu 288 USD.

**Cách giải từng bước:**
1. Chi phí từng phần:
   - Đáy: $1 \cdot yz$.
   - Mặt bên: $2 \cdot (2xy + 2xz) = 4xy + 4xz$.
   - Nắp: $5 \cdot yz$.
   - Tổng: $C(x, y, z) = yz + 4xy + 4xz + 5yz = 6yz + 4xy + 4xz$.
2. Ràng buộc: $xyz = 96$.
3. Đạo hàm: $C_x = 4y + 4z$, $C_y = 6z + 4x$, $C_z = 6y + 4x$; $g_x = yz$, $g_y = xz$, $g_z = xy$.
4. Hệ:

$$
\begin{cases} 4y + 4z = \lambda yz & (1) \\ 6z + 4x = \lambda xz & (2) \\ 6y + 4x = \lambda xy & (3) \\ xyz = 96 & (4) \end{cases}
$$

5. So (2) và (3): $\lambda = \dfrac{6z + 4x}{xz} = \dfrac{6y + 4x}{xy}$. Nhân chéo: $y(6z + 4x) = z(6y + 4x) \Rightarrow 6yz + 4xy = 6yz + 4xz \Rightarrow 4xy = 4xz \Rightarrow y = z$ (chia cho $4x$ dương).
6. Thay $z = y$ vào (1): $8y = \lambda y^2 \Rightarrow \lambda = \dfrac{8}{y}$.
7. Thay vào (2): $6y + 4x = \dfrac{8}{y} \cdot x \cdot y = 8x \Rightarrow 6y = 4x \Rightarrow x = \dfrac{3y}{2}$.
8. Thay vào (4): $\dfrac{3y}{2} \cdot y \cdot y = 96 \Rightarrow y^3 = 64 \Rightarrow y = 4$. Suy ra $z = 4$, $x = 6$, $\lambda = \dfrac{8}{4} = 2$.
9. Chi phí: $C(6, 4, 4) = 6 \cdot 16 + 4 \cdot 24 + 4 \cdot 24 = 96 + 96 + 96 = 288$ USD (tính theo từng mặt: $16 + 192 + 80 = 288$).

::: chu_y
Slide bài giảng in "Chi phí tối thiểu là $C(6, 4, 4) = 228$ USD". Đây là lỗi in: $16 + 192 + 80 = 288$. Kích thước tối ưu không đổi. Ghi 288 USD.
:::

**Lỗi dễ mắc:** chỉ tính 2 mặt bên ($2xy$); quên nhân giá 2 USD cho mặt bên; cộng đáy và nắp sai (đáy 1 USD + nắp 5 USD nên là $6yz$).
:::
::::

### Lỗi hay gặp

- Hệ có **bốn** phương trình (ba đạo hàm riêng và ràng buộc), bốn ẩn $x, y, z, \lambda$; thiếu ràng buộc thì không giải được.
- Chia hai phương trình cho nhau để ra quan hệ giữa các biến (thường là đối xứng $x = y = z$, hoặc theo tỉ lệ); nhớ đề cho biến dương để loại nghiệm 0.
- Tìm xong $x, y, z$ mà quên thay vào hàm mục tiêu khi đề hỏi giá trị.

::: luyen Luyện thêm dạng 12.3 (bài biên soạn)
**Câu L-12.3.1.** Giá trị lớn nhất của $f(x, y, z) = xyz$ với $x, y, z \gt 0$ và $x + y + z = 12$ là:

- A. $16$
- B. $64$
- C. $1728$
- D. $4$

**Đáp án:** B.

1. Hệ Lagrange: $yz = \lambda$; $xz = \lambda$; $xy = \lambda$; $x + y + z = 12$.
2. Từ $yz = xz$ và $z \gt 0$ được $y = x$; từ $xz = xy$ và $x \gt 0$ được $z = y$. Vậy $x = y = z$.
3. $3x = 12 \Rightarrow x = 4$; $f = 4 \cdot 4 \cdot 4 = 64$.

Nhiễu: A là $\lambda = yz = 16$; D là giá trị của $x$, chưa thay vào $f$; C là $12^3$ (quên chia đều tổng).
:::

## Dạng 12.4. Ý nghĩa của nhân tử Lagrange

::: kien_thuc
Sau khi giải xong hệ, ta còn có $\lambda$. Bài giảng phát biểu: gọi $M$ là giá trị cực đại (hoặc cực tiểu) của $f$ với ràng buộc $g = k$. Khi $k$ thay đổi thì $M$ cũng thay đổi, và

$$
\lambda = \frac{dM}{dk}
$$

Nói dễ hiểu: **$\lambda$ là lượng $M$ tăng thêm khi $k$ tăng thêm 1 đơn vị** (xấp xỉ).

- Bài ngân sách: $k$ là số tiền, $M$ là lợi ích (sản lượng, lợi nhuận) tối đa. $\lambda$ là phần lợi ích thêm được từ 1 USD chi thêm.
- Bài hộp: $k$ là thể tích, $M$ là chi phí tối thiểu. $\lambda$ là chi phí thêm khi tăng thể tích 1 inch khối.

**Chú ý đơn vị:** nếu ngân sách tính bằng nghìn đô-la thì "tăng 1 đơn vị" là tăng 1,000 USD.
:::

::: cong_thuc
$$
\Delta M \approx \lambda \cdot \Delta k, \qquad M_{\text{mới}} \approx M + \lambda \cdot \Delta k
$$

- $\Delta k$: lượng tăng của hằng số ràng buộc (tính theo đúng đơn vị của $k$ trong đề).
- $\Delta M$: lượng thay đổi của giá trị tối ưu.
- $\lambda$ tính từ một phương trình của hệ tại điểm tối ưu, ví dụ $\lambda = \dfrac{U_x}{p_1}$.

Bổ sung (kiểm tra nhanh): với Cobb–Douglas có $a + b = 1$ và ràng buộc ngân sách thì $\lambda = \dfrac{U_{\max}}{I}$.
:::

::: nhan_dien
- **Từ khóa:** "có thêm … USD", "tăng thêm 1 …", "ước tính tác động", "dựa vào ý nghĩa nhân tử Lagrange".
- **Các bước:**
  1. Giải (hoặc lấy lại) điểm tối ưu và $\lambda$ của bài gốc.
  2. Tính $\Delta k$ theo đơn vị của ràng buộc.
  3. $\Delta M \approx \lambda \cdot \Delta k$. Nếu đề hỏi giá trị mới thì cộng vào $M$ cũ.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Tiếp ví dụ ở Dạng 12.1 mục D: cực đại của $xy$ với $x + y = 10$ là $M = 25$, $\lambda = 5$. Nếu ràng buộc thành $x + y = 11$ thì $M$ mới $\approx 25 + 5 \cdot 1 = 30$. Tính đúng: $5.5 \cdot 5.5 = 30.25$. Ước tính khá sát.
:::

![Ý nghĩa lambda](../hinh/b12-y-nghia-lambda.png)

*Nhìn vào đâu: đường xanh là chi phí tối thiểu $M$ của hộp (Ví dụ 8) khi thể tích $k$ thay đổi. Tại $k = 96$, $M = 288$ và độ dốc của đường (tiếp tuyến đỏ) bằng $\lambda = 2$. Đi sang phải 1 đơn vị ($k = 97$) thì $M$ tăng khoảng 2, thành khoảng 290. Đó là ý nghĩa $\lambda = \dfrac{dM}{dk}$.*

### Giải toàn bộ câu ngân hàng thuộc dạng 12.4 (4 câu)

:::: cau Câu 104 · Ví dụ 7, Bài 12 · 📖 Ví dụ bài giảng
Giả sử nhà sản xuất trong Ví dụ 5 về phân bổ tối ưu các nguồn lực có thêm 1,000 USD chi tiêu cho vốn và lao động để sản xuất loại sản phẩm trên, tức là tổng ngân sách sản xuất bằng 601,000 USD. Hãy ước tính tác động của việc tăng ngân sách đến mức sản lượng tối đa.

::: giai
**Kết quả:** sản lượng tối đa tăng khoảng 21.9 đơn vị.

**Cách giải từng bước:**
1. Ví dụ 5 là câu 102: $x = 160$, $y = 24$, $\lambda = 0.032 \cdot \left(\dfrac{24}{160}\right)^{1/5} \approx 0.0219$.
2. Ý nghĩa: ngân sách tăng 1 USD thì sản lượng tối đa tăng khoảng 0.0219 đơn vị.
3. $\Delta k = 601{,}000 - 600{,}000 = 1{,}000$ USD.
4. $\Delta M \approx \lambda \cdot \Delta k = 0.0219 \cdot 1{,}000 = 21.9$ đơn vị.

Bổ sung: giải lại chính xác với 601,000 USD, sản lượng tối đa tăng $\approx 21.896$, khớp ước tính.

**Lỗi dễ mắc:** ghi đáp số 0.0219 (quên nhân 1,000); hiểu $\lambda$ là số vốn hay lao động tăng thêm.
:::
::::

:::: cau Câu 106 · Ví dụ 9, Bài 12 · 📖 Ví dụ bài giảng
Giả sử Mike trong Ví dụ 8 muốn tăng thể tích chiếc hộp được thiết kế thêm 1 inch khối, tức là thể tích chiếc hộp bằng 97 inches khối. Hãy ước tính tác động của việc tăng thể tích đến chi phí tối thiểu để làm chiếc hộp.

::: giai
**Kết quả:** chi phí tối thiểu tăng khoảng 2 USD, tức hộp 97 inches khối tốn khoảng 290 USD.

**Cách giải từng bước:**
1. Ví dụ 8 là câu 105: $\lambda = 2$, chi phí tối thiểu $M = 288$ USD.
2. $\Delta k = 97 - 96 = 1$ inch khối.
3. $\Delta M \approx \lambda \cdot \Delta k = 2 \cdot 1 = 2$ USD.
4. $M_{\text{mới}} \approx 288 + 2 = 290$ USD.

::: chu_y
Slide ghi "$C(6, 4, 4) = 228$ USD" và "xấp xỉ bằng 230 USD" do lỗi in ở Ví dụ 8. Đúng là 288 USD và khoảng 290 USD. Kết luận "chi phí tăng xấp xỉ $\lambda = 2$ USD" không đổi. Bổ sung: giải lại chính xác với thể tích 97, chi phí tối thiểu $\approx 289.9965$ USD.
:::

**Lỗi dễ mắc:** ghi chi phí mới là 2 USD (nhầm lượng tăng với giá trị mới).
:::
::::

:::: cau Câu 234 · Hệ thống — LTTN Bài 12 · 🖥️ Hệ thống
Trong Câu 8 (bài toán người tiêu dùng chi 280 USD mua hai loại hàng hóa với $U(x,y) = 100x^{0.25}y^{0.75}$, giá 2 USD và 5 USD mỗi đơn vị), nếu người tiêu dùng chi tiêu dành thêm 1 USD cho mua sắm hai loại hàng hóa thì lợi ích tối đa sẽ thay đổi bao nhiêu? (trả lời câu hỏi này dựa vào ý nghĩa nhân tử Lagrange)

::: pa
- A. 11.341
- B. 15.312
- C. 12.301
- D. 14.332
:::

::: giai
**Đáp án: D.**

"Câu 8" là số thứ tự trong bài luyện tập của hệ thống; trong tài liệu này đó là **câu 161** (Dạng 12.2.a).

**Cách giải từng bước:**
1. Từ câu 161: $x = 35$, $y = 42$.
2. Phương trình 1 của hệ: $U_x = \lambda \cdot 2$, nên $\lambda = \dfrac{U_x}{2} = \dfrac{25x^{-0.75}y^{0.75}}{2} = 12.5 \cdot \left(\dfrac{y}{x}\right)^{0.75}$.
3. Thay số: $\dfrac{y}{x} = \dfrac{42}{35} = 1.2$, nên $\lambda = 12.5 \cdot 1.2^{0.75} \approx 12.5 \cdot 1.1465 \approx 14.332$.
4. Thêm 1 USD ($\Delta k = 1$): lợi ích tối đa tăng $\approx \lambda \cdot 1 \approx 14.332$.

Kiểm tra bằng phương trình 2: $\lambda = \dfrac{U_y}{5} = 15 \cdot \left(\dfrac{x}{y}\right)^{0.25} = 15 \cdot \left(\dfrac{5}{6}\right)^{0.25} \approx 14.332$. Hoặc $\lambda = \dfrac{U_{\max}}{I} \approx \dfrac{4{,}012.86}{280} \approx 14.332$.

**Vì sao các phương án khác sai:** A. 11.341, B. 15.312, C. 12.301 không ứng với cách tính đúng nào; thường do lấy sai số mũ (ví dụ dùng $1.2^{0.25}$ thay cho $1.2^{0.75}$ ra $\approx 13.08$) hoặc tính $\left(\dfrac{x}{y}\right)$ ngược. Chỉ D khớp với cả hai cách tính $\lambda$.

**Lỗi dễ mắc:** dùng $U_y$ mà chia cho giá $p_1 = 2$ (ghép sai đạo hàm với giá); nhầm tỉ số $\dfrac{y}{x}$ thành $\dfrac{x}{y}$.
:::
::::

:::: cau Câu 236 · Hệ thống — LTTN Bài 12 · 🖥️ Hệ thống
Trong Câu 7 (bài toán nhà đầu tư với 100,000 USD đầu tư vào hai loại cổ phiếu A và B, lợi nhuận $L(x,y) = 15x^{0.5}y^{0.5}$ nghìn đô-la, ràng buộc $x + y = 100$), nếu nhà đầu tư dành thêm 1,000 USD để đầu tư vào hai loại cổ phiếu A và B thì mức lợi nhuận tối đa sẽ thay đổi bao nhiêu? (trả lời câu hỏi này dựa vào ý nghĩa nhân tử Lagrange)

::: pa
- A. 3,500 USD
- B. 5,500 USD
- C. 7,500 USD
- D. 1,500 USD
:::

::: giai
**Đáp án: C.**

"Câu 7" là số thứ tự trong bài luyện tập của hệ thống; trong tài liệu này đó là **câu 181** (Dạng 12.2.a).

**Cách giải từng bước:**
1. Từ câu 181: $x = 50$, $y = 50$ (nghìn đô-la).
2. Ràng buộc $x + y = 100$ có $g_x = 1$, nên $\lambda = L_x = 7.5 \cdot \left(\dfrac{y}{x}\right)^{0.5} = 7.5 \cdot 1 = 7.5$.
3. Đơn vị: $L$ tính bằng nghìn đô-la, $k$ cũng tính bằng nghìn đô-la. Vậy thêm 1 nghìn đô-la vốn thì lợi nhuận tối đa tăng 7.5 nghìn đô-la.
4. Thêm 1,000 USD $= 1$ nghìn ($\Delta k = 1$): $\Delta M \approx 7.5 \cdot 1 = 7.5$ nghìn đô-la $= 7{,}500$ USD.

Kiểm tra: $L_{\max} = 15 \cdot 50 = 750$; $\dfrac{750}{100} = 7.5$.

**Vì sao các phương án khác sai:**
- D. 1,500 USD: có thể do lấy $15 \cdot 0.1$ hoặc nhầm hệ số; không phải $\lambda$.
- A. 3,500 USD và B. 5,500 USD: không ứng với cách tính đúng nào.

**Lỗi dễ mắc:** quên đổi đơn vị, ghi 7.5 USD; hoặc nhân $\lambda$ với 1,000 lần nữa, ra 7,500 nghìn đô-la.
:::
::::

### Lỗi hay gặp

- Dùng sai công thức: giá trị tối ưu thay đổi khoảng $\lambda \cdot \Delta k$ ($\Delta k$ là phần ràng buộc tăng thêm), không phải $\dfrac{\Delta k}{\lambda}$ hay $\lambda \cdot k$.
- Sai đơn vị $\Delta k$: ngân sách tính bằng nghìn USD mà tăng 1000 USD thì $\Delta k = 1$.
- Lấy $\lambda$ chưa tính tại điểm tối ưu.

::: luyen Luyện thêm dạng 12.4 (bài biên soạn)
**Câu L-12.4.1.** Bài toán tối đa hóa lợi ích với ngân sách 300 USD có nhân tử Lagrange tại điểm tối ưu là $\lambda = 0{,}8$. Nếu ngân sách tăng thêm 5 USD thì lợi ích tối đa thay đổi khoảng:

- A. tăng $0{,}8$
- B. tăng $240$
- C. tăng $6{,}25$
- D. tăng $4$

**Đáp án:** D.

1. $\lambda$ là lượng lợi ích tối đa tăng thêm khi ngân sách tăng 1 USD.
2. $\Delta U \approx \lambda \cdot \Delta k = 0{,}8 \cdot 5$.
3. $\Delta U \approx 4$ đơn vị lợi ích.

Nhiễu: A chỉ đúng khi tăng 1 USD; B nhân $\lambda$ với cả ngân sách ($0{,}8 \cdot 300$); C chia $\frac{5}{0{,}8}$.
:::
