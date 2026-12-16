# Bài 4 — Một số ứng dụng của đạo hàm (Phần 1)

::: bang Bài này trong bộ tài liệu
Bài 4 thuộc **nhóm 3: Ứng dụng đạo hàm** (cùng Bài 5). Bài giảng của TS. Lê Thị Anh gồm: hàm tăng và hàm giảm, cực trị tương đối và kiểm tra bằng đạo hàm cấp một, tính lõm và điểm uốn, kiểm tra cực trị bằng đạo hàm cấp hai. Đây là bài **ra đều đặn nhất trong đề thật**: mọi mã đề đã có đều có một câu trắc nghiệm "khoảng giảm của parabol" (câu 7) và một câu tự luận "khảo sát hàm tích lũy thừa" (tự luận câu 1, 2 điểm).

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 4.1.a. Khoảng tăng, giảm của đa thức | 4.1 | 4 | 239, 302, 312, 324 | ĐM1 (câu 239) | 29/11 mã 26723 câu 7 (302); 29/11 mã 26724 câu 7 (312); 12/12 mã 26723 câu 7 (324) |
| 4.1.b. Khoảng tăng, giảm của phân thức, hàm có $e$ | 4.1 | 4 | 32, 147, 167, 178 | | |
| 4.1.c. Từ đồ thị $f$ suy ra đồ thị $f'$ | 4.1 | 1 | 289 | | |
| 4.2.a. Cực trị bằng dấu $f'$, bài toán doanh thu, lợi nhuận | 4.2 | 6 | 33, 34, 137, 139, 149, 175 | | |
| 4.2.b. Hàm tích lũy thừa: đếm cực trị, khảo sát | 4.2 | 7 | 148, 163, 247, 255, 304, 314, 317 | ĐM2 (247), ĐM3 (255) | Tự luận câu 1 của cả 4 mã đề (304, 314, 317) |
| 4.3. Tính lõm và điểm uốn | 4.3 | 8 | 35, 36, 138, 140, 141, 150, 186, 187 | | |
| 4.4. Kiểm tra cực trị bằng đạo hàm cấp hai | 4.4 | 1 | 37 | | |

Tổng: **31 câu**. Kiến thức nền cần có: đạo hàm lũy thừa, tích, thương, hàm hợp (Bài 2, Bài 3); giải phương trình, bất phương trình bậc nhất (Bài 0).
:::

## Dạng 4.1.a. Khoảng tăng, giảm của đa thức (thuộc chủ đề 4.1)

::: kien_thuc
**Hàm tăng, hàm giảm là gì?**

- Hàm $f$ **tăng** trên một khoảng nếu trong khoảng đó, $x$ càng lớn thì $f(x)$ càng lớn. Nhìn đồ thị từ trái sang phải: đường **đi lên**.
  Ví dụ $f(x) = 2x$: $f(1) = 2$, $f(3) = 6$. Ta có $3 > 1$ và $6 > 2$, nên hàm tăng.
- Hàm $f$ **giảm** trên một khoảng nếu $x$ càng lớn thì $f(x)$ càng nhỏ. Đồ thị **đi xuống**.
  Ví dụ $f(x) = -x$: $f(1) = -1$, $f(3) = -3$. Ta có $3 > 1$ nhưng $-3 < -1$, nên hàm giảm.
- Bài giảng định nghĩa: $f$ tăng trên khoảng nếu với mọi $x_1$, $x_2$ trong khoảng, $x_2 > x_1$ thì $f(x_2) > f(x_1)$. Giảm nếu $x_2 > x_1$ thì $f(x_2) < f(x_1)$.
- Đề hay viết "**đơn điệu tăng**" hoặc "**đồng biến**" (nghĩa là tăng), "**đơn điệu giảm**" hoặc "**nghịch biến**" (nghĩa là giảm).

**Vì sao đạo hàm cho biết tăng hay giảm?** Ở Bài 2, $f'(x)$ là **độ dốc của tiếp tuyến** tại điểm có hoành độ $x$.

- Độ dốc dương ($f'(x) > 0$): tiếp tuyến chếch lên, đồ thị đang đi lên, hàm **tăng**.
- Độ dốc âm ($f'(x) < 0$): tiếp tuyến chếch xuống, đồ thị đang đi xuống, hàm **giảm**.
- Tại đỉnh hoặc đáy, tiếp tuyến nằm ngang: $f'(x) = 0$.

**Khoảng viết thế nào?**

- $(a;\, b)$ là tất cả các số $x$ nằm giữa $a$ và $b$: $a < x < b$ (không lấy hai đầu). Ngân hàng có câu viết $(a,\, b)$ với dấu phẩy, nghĩa giống hệt.
- $(-\infty;\, 2)$ là mọi số nhỏ hơn 2. $(2;\, +\infty)$ là mọi số lớn hơn 2. Ký hiệu $\infty$ đọc là "vô cùng".

**Câu trắc nghiệm hỏi "hàm giảm trên khoảng nào"** thì phương án đúng là khoảng **nằm trọn bên trong** vùng giảm. Ví dụ hàm giảm trên $(-\infty;\, 2)$:

- $(-2;\, -1)$ nằm trọn trong $(-\infty;\, 2)$ (mọi số giữa $-2$ và $-1$ đều nhỏ hơn 2), nên hàm giảm trên $(-2;\, -1)$. Đúng.
- $(1;\, 3)$ chứa số $2.5$, mà $2.5 > 2$, nên hàm không giảm trên cả khoảng này. Sai.

**Ôn: giải bất phương trình bậc nhất** (giống phương trình, xem Bài 0):

- $6x - 8 < 0 \Rightarrow 6x < 8 \Rightarrow x < \dfrac{8}{6} \Rightarrow x < \dfrac{4}{3}$.
- **Nhân hoặc chia hai vế cho số âm thì đổi chiều dấu**: $-4x < -8 \Rightarrow x > 2$ (chia cho $-4$, dấu "nhỏ hơn" đổi thành "lớn hơn").

**Ôn: phân tích $x^2 - 1$**: dùng hằng đẳng thức $a^2 - b^2 = (a - b)(a + b)$, nên $x^2 - 1 = (x - 1)(x + 1)$.
:::

::: cong_thuc

$$
f'(x) > 0 \ \text{với mọi } x \in (a;\, b) \ \Rightarrow\ f \ \text{tăng trên } (a;\, b)
$$

$$
f'(x) < 0 \ \text{với mọi } x \in (a;\, b) \ \Rightarrow\ f \ \text{giảm trên } (a;\, b)
$$

Ký hiệu $x \in (a;\, b)$ đọc là "$x$ thuộc khoảng $(a;\, b)$".

Đạo hàm cần dùng (Bài 2):

$$
(x^n)' = n x^{n-1}, \qquad (kx)' = k, \qquad (c)' = 0
$$

Ví dụ $(3x^2)' = 3 \cdot 2x = 6x$; $(-8x)' = -8$; $(4)' = 0$.

**Parabol** $f(x) = ax^2 + bx + c$ (với $a \neq 0$):

$$
f'(x) = 2ax + b, \qquad \text{đỉnh tại } x_0 = -\frac{b}{2a}
$$

- $a > 0$ (parabol "mở lên", hình chữ U): **giảm** trên $(-\infty;\, x_0)$, **tăng** trên $(x_0;\, +\infty)$.
- $a < 0$ (parabol "úp xuống"): tăng trên $(-\infty;\, x_0)$, giảm trên $(x_0;\, +\infty)$.
:::

::: nhan_dien
- **Từ khóa:** "khoảng tăng", "khoảng giảm", "đơn điệu tăng/giảm", "đồng biến/nghịch biến"; hàm là đa thức ($x^2$, $x^3$…).
- **Đề yêu cầu:** chọn một khoảng trong 4 phương án mà trên đó hàm tăng (hoặc giảm).
- **Phương pháp:** xét dấu $f'(x)$.
- **Các bước:**
  1. Tính $f'(x)$.
  2. Giải $f'(x) = 0$ để tìm các điểm chia.
  3. Xác định vùng $f'(x) < 0$ (giảm) hoặc $f'(x) > 0$ (tăng). Với $f'$ bậc nhất: giải bất phương trình. Với $f'$ bậc hai: thử dấu một số trong mỗi khoảng.
  4. Chọn phương án **nằm trọn** trong vùng tìm được. Kiểm tra nhanh: lấy một số trong phương án, thay vào $f'$, xem dấu có đúng không.
:::

::: vi_du
**Ví dụ 1 (rất dễ).** Hàm $f(x) = x^2 - 4x + 1$ giảm trên khoảng nào?

- Đạo hàm: $f'(x) = 2x - 4$.
- Giảm khi $f'(x) < 0$: $2x - 4 < 0 \Rightarrow 2x < 4 \Rightarrow x < 2$.
- Kết luận: $f$ giảm trên $(-\infty;\, 2)$, tăng trên $(2;\, +\infty)$.

**Ví dụ 2 (hệ số âm).** Hàm $f(x) = -2x^2 + 8x$ giảm trên khoảng nào?

- $f'(x) = -4x + 8$.
- $f'(x) < 0$: $-4x + 8 < 0 \Rightarrow -4x < -8 \Rightarrow x > 2$ (chia cho $-4$ nên đổi chiều).
- Kết luận: $f$ giảm trên $(2;\, +\infty)$.

**Ví dụ 3 (bậc ba).** Tìm khoảng tăng, giảm của $y = x^3 - 12x$.

- $y' = 3x^2 - 12 = 3(x^2 - 4) = 3(x - 2)(x + 2)$.
- $y' = 0 \Leftrightarrow x = -2$ hoặc $x = 2$. Hai điểm chia cắt trục số thành 3 khoảng.
- Thử dấu: $y'(-3) = 3 \cdot 9 - 12 = 15 > 0$; $y'(0) = -12 < 0$; $y'(3) = 27 - 12 = 15 > 0$.

| Khoảng | $(-\infty;\, -2)$ | $(-2;\, 2)$ | $(2;\, +\infty)$ |
|---|---|---|---|
| Số thử | $-3$ | $0$ | $3$ |
| Dấu $y'$ | $+$ | $-$ | $+$ |
| $y$ | tăng ↗ | giảm ↘ | tăng ↗ |

Kết luận: tăng trên $(-\infty;\, -2)$ và $(2;\, +\infty)$, giảm trên $(-2;\, 2)$.
:::

![Ba parabol đề thật, vùng giảm và phương án đúng](../hinh/b04-parabol-de-that.png)

*Nhìn vào đâu: phần đỏ của mỗi parabol là vùng hàm giảm, kết thúc đúng ở đỉnh (nơi $f'(x) = 0$). Dải tô hồng là phương án đúng: nó nằm hoàn toàn bên trái đỉnh. Phương án nào "vượt qua" đỉnh sang phần xanh thì sai.*

### Giải toàn bộ câu ngân hàng thuộc dạng 4.1.a (4 câu)

:::: cau Câu 239 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Khoảng đơn điệu giảm của hàm số $y = x^3 - 3x + 2$ là:

::: pa
- A. $(-\infty;\, -1)$
- B. $(-1;\, 1)$
- C. $(1;\, +\infty)$
- D. $(-\infty;\, 0)$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Đạo hàm từng hạng tử: $(x^3)' = 3x^2$; $(-3x)' = -3$; $(2)' = 0$. Vậy $y' = 3x^2 - 3$.
2. Phân tích: $y' = 3(x^2 - 1) = 3(x - 1)(x + 1)$.
3. $y' = 0 \Leftrightarrow x = 1$ hoặc $x = -1$.
4. Thử dấu trên 3 khoảng:
   - $x = -2$: $y' = 3 \cdot 4 - 3 = 9 > 0$.
   - $x = 0$: $y' = 0 - 3 = -3 < 0$.
   - $x = 2$: $y' = 3 \cdot 4 - 3 = 9 > 0$.

| Khoảng | $(-\infty;\, -1)$ | $(-1;\, 1)$ | $(1;\, +\infty)$ |
|---|---|---|---|
| Dấu $y'$ | $+$ | $-$ | $+$ |
| $y$ | tăng | giảm | tăng |

5. Hàm giảm trên $(-1;\, 1)$.

![Đồ thị y = x^3 - 3x + 2](../hinh/b04-bac-ba-239.png)

*Nhìn vào đâu: đồ thị đi lên đến cực đại $(-1;\, 4)$, đi xuống (phần đỏ, vùng tô) đến cực tiểu $(1;\, 0)$ rồi đi lên lại. Vùng giảm đúng là $(-1;\, 1)$.*

**Vì sao các phương án khác sai:**
- A. $(-\infty;\, -1)$: ở đây $y' > 0$ (thử $x = -2$ được 9), hàm **tăng**. Đây là khoảng tăng.
- C. $(1;\, +\infty)$: cũng là khoảng **tăng** ($y'(2) = 9 > 0$).
- D. $(-\infty;\, 0)$: chứa $x = -2$ là chỗ hàm tăng, nên không giảm trên cả khoảng.

**Lỗi dễ mắc:** xét dấu tam thức bậc hai sai (nghĩ $y' < 0$ ở "ngoài hai nghiệm"). Nhớ: với hệ số $x^2$ dương, tam thức **âm ở giữa** hai nghiệm, dương ở ngoài. Không chắc thì thay số thử.
:::
::::

:::: cau Câu 302 · Đề thi thật 29/11/2026 — mã 26723 câu 7 · ⭐ ĐỀ THẬT
Hàm số $f(x) = 4x^2 + 12x - 5$ đơn điệu giảm miền:

::: pa
- A. $(-3,\, 1)$
- B. $(-2,\, 3)$
- C. $(1,\, +\infty)$
- D. $\left(-\infty,\, -\frac{3}{2}\right)$
:::

::: giai
**Đáp án: D** (khớp đáp án tham khảo của trung tâm luyện thi).

**Cách giải từng bước:**
1. Đạo hàm: $(4x^2)' = 8x$; $(12x)' = 12$; $(-5)' = 0$. Vậy $f'(x) = 8x + 12$.
2. Hàm giảm khi $f'(x) < 0$:

$$
8x + 12 < 0 \Rightarrow 8x < -12 \Rightarrow x < \frac{-12}{8} \Rightarrow x < -\frac{3}{2}
$$

3. Vậy $f$ giảm trên $\left(-\infty,\, -\frac{3}{2}\right)$, tăng trên $\left(-\frac{3}{2},\, +\infty\right)$. Đúng phương án D.

Kiểm tra bằng công thức đỉnh: $x_0 = -\dfrac{b}{2a} = -\dfrac{12}{2 \cdot 4} = -\dfrac{12}{8} = -\dfrac{3}{2}$, hệ số $a = 4 > 0$ nên giảm bên trái đỉnh.

**Vì sao các phương án khác sai:**
- A. $(-3,\, 1)$: chứa $x = 0$, mà $f'(0) = 12 > 0$ (hàm đang tăng). Khoảng này vắt qua đỉnh $-1.5$.
- B. $(-2,\, 3)$: cũng chứa $x = 0$ với $f'(0) = 12 > 0$. Sai vì cùng lý do.
- C. $(1,\, +\infty)$: ở đây $f'(2) = 28 > 0$, hàm **tăng** trên cả khoảng. Đây là bẫy cho người giải nhầm $f'(x) > 0$.

**Lỗi dễ mắc:** giải $f'(x) > 0$ (khoảng tăng) thay vì $f'(x) < 0$; chia $-12$ cho $8$ quên dấu trừ.
:::
::::

:::: cau Câu 312 · Đề thi thật 29/11/2026 — mã 26724 câu 7 · ⭐ ĐỀ THẬT
Hàm số $f(x) = 2x^2 - 8x + 5$ đơn điệu giảm trên khoảng:

::: pa
- A. $(0,\, 4)$
- B. $(1,\, 3)$
- C. $(-2,\, -1)$
- D. $(3,\, 5)$
:::

::: giai
**Đáp án: C** (khớp đáp án tham khảo của trung tâm luyện thi).

**Cách giải từng bước:**
1. $f'(x) = 4x - 8$.
2. $f'(x) < 0 \Rightarrow 4x - 8 < 0 \Rightarrow 4x < 8 \Rightarrow x < 2$.
3. Hàm giảm trên $(-\infty,\, 2)$.
4. Xem phương án nào nằm trọn trong $(-\infty,\, 2)$: chỉ có $(-2,\, -1)$, vì mọi số giữa $-2$ và $-1$ đều nhỏ hơn 2.

**Vì sao các phương án khác sai:**
- A. $(0,\, 4)$: chứa $x = 3$, $f'(3) = 12 - 8 = 4 > 0$, hàm đang tăng.
- B. $(1,\, 3)$: chứa đỉnh $x = 2$ và phần bên phải đỉnh ($f'(2.5) = 2 > 0$). Bẫy "gần đỉnh".
- D. $(3,\, 5)$: nằm trọn bên phải đỉnh, $f'(4) = 8 > 0$, hàm **tăng** trên cả khoảng.

**Lỗi dễ mắc:** tưởng đáp án phải là đúng $(-\infty,\, 2)$ nên không thấy phương án nào khớp. Đề chỉ hỏi "giảm trên khoảng" nào, khoảng con của $(-\infty,\, 2)$ là đủ.
:::
::::

:::: cau Câu 324 · Đề thi thật 12/12/2026 — mã 26723 câu 7 · ⭐ ĐỀ THẬT
Hàm số $f(x) = 3x^2 - 8x + 4$ đơn điệu giảm trên khoảng:

::: pa
- A. $(-\infty,\, 4)$
- B. $(1,\, 3)$
- C. $(-1,\, 3)$
- D. $(-5,\, -2)$
:::

::: giai
**Đáp án: D** (khớp đáp án tham khảo của trung tâm luyện thi).

**Cách giải từng bước:**
1. Đạo hàm: $(3x^2)' = 3 \cdot 2x = 6x$; $(-8x)' = -8$; $(4)' = 0$. Vậy $f'(x) = 6x - 8$.
2. $f'(x) < 0$:

$$
6x - 8 < 0 \Rightarrow 6x < 8 \Rightarrow x < \frac{8}{6} = \frac{4}{3} \approx 1.33
$$

3. Hàm giảm trên $\left(-\infty,\, \frac{4}{3}\right)$.
4. Chỉ $(-5,\, -2)$ nằm trọn trong vùng này (mọi số từ $-5$ đến $-2$ đều nhỏ hơn $1.33$).

**Vì sao các phương án khác sai:**
- A. $(-\infty,\, 4)$: chứa $x = 2$, $f'(2) = 12 - 8 = 4 > 0$. Số 4 xuất hiện nếu đạo hàm nhầm $3x^2$ thành $2x$ (quên nhân hệ số 3): $2x - 8 < 0 \Rightarrow x < 4$.
- B. $(1,\, 3)$: vắt qua đỉnh $\frac{4}{3}$; $f'(2) = 4 > 0$.
- C. $(-1,\, 3)$: cũng vắt qua đỉnh; $f'(2) = 4 > 0$.

**Lỗi dễ mắc:** quên nhân hệ số khi đạo hàm $3x^2$; chọn khoảng "gần đỉnh" mà không kiểm tra có vượt đỉnh không.
:::
::::

### Lỗi hay gặp

- Giải nhầm chiều: giảm là $f'(x) \lt 0$, tăng là $f'(x) \gt 0$.
- Chọn khoảng **chứa** điểm tới hạn bên trong (như $(1;\, 3)$ chứa $x = 2$): sai, vì trên đó hàm vừa giảm vừa tăng. Phương án đúng phải nằm trọn trong miền giảm.
- Quên rằng hệ số $a$ của $x^2$ âm thì chiều đảo lại (giảm bên phải đỉnh).

::: luyen Luyện thêm dạng 4.1.a (bài biên soạn)
**Câu L-4.1.a.1.** Hàm số $f(x) = 3x^2 - 12x + 7$ đơn điệu giảm trên khoảng:

- A. $(1;\, 3)$
- B. $(2;\, +\infty)$
- C. $(-1;\, 1)$
- D. $(0;\, 4)$

**Đáp án:** C.

1. $f'(x) = 6x - 12$.
2. Giảm khi $6x - 12 \lt 0 \Rightarrow 6x \lt 12 \Rightarrow x \lt 2$: hàm giảm trên $(-\infty;\, 2)$.
3. Chỉ $(-1;\, 1)$ nằm trọn trong $(-\infty;\, 2)$.

Nhiễu: B là khoảng tăng; A và D chứa $x = 2$ bên trong nên có đoạn hàm tăng.
:::

## Dạng 4.1.b. Khoảng tăng, giảm của phân thức, hàm có $e$ (thuộc chủ đề 4.1)

::: kien_thuc
Khi hàm là **phân thức** (có mẫu số chứa $x$) hoặc có **lũy thừa của $e$**, cách làm vẫn là xét dấu $f'$, nhưng có thêm ba việc.

**1. Tìm tập xác định trước.** Mẫu số không được bằng 0.
Ví dụ $f(x) = \dfrac{x^2}{x - 3}$: cần $x - 3 \neq 0$, tức $x \neq 3$. Tập xác định $D = \mathbb{R} \setminus \{3\}$ (mọi số thực trừ số 3).

**2. Điểm chia gồm hai loại:**
- Chỗ $f'(x) = 0$.
- Chỗ $f'(x)$ không xác định (mẫu bằng 0), kể cả điểm **nằm ngoài** tập xác định như $x = 3$ ở trên. Điểm ngoài tập xác định chỉ dùng để chia khoảng, **không** gộp hai khoảng hai bên nó làm một.

**3. Bỏ những thừa số luôn dương khi xét dấu.**
- $e^{(\text{bất kỳ})} > 0$ với mọi $x$. Ví dụ $e^{-2x} > 0$.
- Bình phương $(x - 5)^2 > 0$ khi $x \neq 5$.
- Vậy dấu của $\dfrac{e^{-2x}(9 - 2x)}{(x - 5)^2}$ chính là dấu của $(9 - 2x)$.

**Số tới hạn** (sẽ dùng nhiều ở Dạng 4.2): số $c$ **thuộc tập xác định** mà $f'(c) = 0$ hoặc $f'(c)$ không tồn tại. Điểm hàm không xác định (như $x = 3$, $x = 4$) **không phải** số tới hạn.

**Ôn: đạo hàm hàm mũ** (Bài 3, quy tắc hàm hợp): $(e^{kx})' = k e^{kx}$. Ví dụ $(e^{-2x})' = -2e^{-2x}$, $(e^{-3x})' = -3e^{-3x}$.
:::

::: cong_thuc
**Quy tắc thương** (Bài 2), với $u$ là tử, $v$ là mẫu:

$$
\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}
$$

Nhớ thứ tự: "đạo hàm tử nhân mẫu, **trừ** tử nhân đạo hàm mẫu, chia mẫu bình phương". Đổi thứ tự hai số hạng ở tử là sai dấu cả bài.

**Đạo hàm hàm mũ:**

$$
\left(e^{u}\right)' = u' e^{u}, \qquad \left(e^{kx}\right)' = k e^{kx}
$$
:::

::: nhan_dien
- **Từ khóa:** "khoảng tăng/giảm", "đơn điệu", "số tới hạn"; hàm có dạng phân số $\dfrac{\ldots}{\ldots}$ hoặc có $e^{\ldots}$.
- **Đề yêu cầu:** khoảng tăng/giảm, hoặc giá trị số tới hạn.
- **Phương pháp:** quy tắc thương, rút nhân tử chung, xét dấu phần còn lại.
- **Các bước:**
  1. Tập xác định (mẫu khác 0).
  2. Đặt $u$, $v$, tính $u'$, $v'$, áp dụng quy tắc thương.
  3. Rút gọn tử: đặt nhân tử chung (ví dụ $e^{-2x}$), thu gọn phần trong ngoặc.
  4. Tìm điểm chia: tử bằng 0 và mẫu bằng 0.
  5. Bỏ thừa số luôn dương, xét dấu phần còn lại trên từng khoảng.
  6. Kết luận; với câu trắc nghiệm chọn khoảng nằm trọn trong vùng đúng.
:::

::: vi_du
**Ví dụ 1.** Xét tăng, giảm của $f(x) = \dfrac{1}{x - 2}$.

- Tập xác định: $x \neq 2$.
- $u = 1$, $u' = 0$; $v = x - 2$, $v' = 1$.
- $f'(x) = \dfrac{0 \cdot (x - 2) - 1 \cdot 1}{(x - 2)^2} = \dfrac{-1}{(x - 2)^2}$.
- Tử là $-1 < 0$, mẫu là bình phương nên dương: $f'(x) < 0$ ở mọi nơi trong tập xác định.
- Kết luận: $f$ giảm trên $(-\infty;\, 2)$ và giảm trên $(2;\, +\infty)$. **Không** viết "giảm trên $\mathbb{R}$" vì $x = 2$ không thuộc tập xác định.

**Ví dụ 2 (có $e$).** Xét tăng, giảm của $y = \dfrac{e^{x}}{x}$.

- Tập xác định: $x \neq 0$.
- $u = e^x$, $u' = e^x$; $v = x$, $v' = 1$.
- $y' = \dfrac{e^x \cdot x - e^x \cdot 1}{x^2} = \dfrac{e^x(x - 1)}{x^2}$.
- $e^x > 0$, $x^2 > 0$, nên dấu $y'$ là dấu của $(x - 1)$: âm khi $x < 1$, dương khi $x > 1$.
- Kết luận: giảm trên $(-\infty;\, 0)$ và $(0;\, 1)$; tăng trên $(1;\, +\infty)$. Số tới hạn là $x = 1$ (không lấy $x = 0$ vì hàm không xác định tại đó).
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 4.1.b (4 câu)

:::: cau Câu 32 · Ví dụ 1, Bài 4 · 📖 Ví dụ bài giảng
Xác định các khoảng tăng, giảm của hàm: $f(x) = \dfrac{x^2}{x - 3}$

::: giai
**Kết quả:** $f$ **tăng** trên $(-\infty;\, 0)$ và $(6;\, +\infty)$; **giảm** trên $(0;\, 3)$ và $(3;\, 6)$.

**Cách giải từng bước:**
1. **Tập xác định:** $x - 3 \neq 0 \Rightarrow x \neq 3$. Vậy $D = \mathbb{R} \setminus \{3\}$.
2. **Quy tắc thương** với $u = x^2$, $u' = 2x$; $v = x - 3$, $v' = 1$:

$$
f'(x) = \frac{2x \cdot (x - 3) - x^2 \cdot 1}{(x - 3)^2}
$$

3. **Khai triển tử:** $2x(x - 3) = 2x^2 - 6x$. Trừ $x^2$: $2x^2 - 6x - x^2 = x^2 - 6x = x(x - 6)$. Vậy

$$
f'(x) = \frac{x(x - 6)}{(x - 3)^2}
$$

4. **Điểm chia:** $f'(x) = 0 \Leftrightarrow x(x - 6) = 0 \Leftrightarrow x = 0$ hoặc $x = 6$. Thêm $x = 3$ (mẫu bằng 0, ngoài tập xác định). Bốn khoảng: $(-\infty;\, 0)$, $(0;\, 3)$, $(3;\, 6)$, $(6;\, +\infty)$.
5. **Thay số lấy dấu** (như bài giảng):
   - $f'(-1) = \dfrac{(-1)(-1 - 6)}{(-1 - 3)^2} = \dfrac{(-1)(-7)}{16} = \dfrac{7}{16} = 0.4375 > 0$.
   - $f'(1) = \dfrac{1 \cdot (1 - 6)}{(1 - 3)^2} = \dfrac{-5}{4} = -1.25 < 0$.
   - $f'(4) = \dfrac{4 \cdot (4 - 6)}{(4 - 3)^2} = \dfrac{-8}{1} = -8 < 0$.
   - $f'(7) = \dfrac{7 \cdot 1}{4^2} = \dfrac{7}{16} = 0.4375 > 0$.

| Khoảng | $(-\infty;\, 0)$ | $(0;\, 3)$ | $(3;\, 6)$ | $(6;\, +\infty)$ |
|---|---|---|---|---|
| Số thử | $-1$ | $1$ | $4$ | $7$ |
| Dấu $f'$ | $+$ | $-$ | $-$ | $+$ |
| $f$ | tăng | giảm | giảm | tăng |

6. **Kết luận** như trên.

![Đồ thị f(x) = x^2/(x - 3)](../hinh/b04-vd1-phan-thuc.png)

*Nhìn vào đâu: đường nét đứt $x = 3$ là chỗ hàm không xác định, đồ thị bị đứt làm hai nhánh. Nhánh trái tăng đến $(0;\, 0)$ rồi giảm; nhánh phải giảm đến $(6;\, 12)$ rồi tăng. Hai đoạn đỏ nằm ở hai nhánh khác nhau, nên phải viết hai khoảng giảm riêng.*

**Lỗi dễ mắc:**
- Quên điểm chia $x = 3$, hoặc gộp thành "giảm trên $(0;\, 6)$": sai vì $x = 3$ không thuộc tập xác định.
- Viết tử là $uv' - u'v$ (ngược thứ tự) làm sai dấu toàn bộ.
:::
::::

:::: cau Câu 147 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Khoảng đơn điệu tăng của hàm số $y = \dfrac{e^{-2x}}{x - 5}$ là:

::: pa
- A. $\left(\frac{9}{2};\, 5\right)$
- B. $(1;\, 5)$
- C. $\left(1;\, \frac{9}{2}\right)$
- D. $(5;\, +\infty)$
:::

::: giai
**Đáp án: C** (đáp án hệ thống).

**Cách giải từng bước:**
1. **Tập xác định:** $x \neq 5$.
2. **Đặt** $u = e^{-2x}$, $u' = -2e^{-2x}$; $v = x - 5$, $v' = 1$.
3. **Quy tắc thương:**

$$
y' = \frac{-2e^{-2x}(x - 5) - e^{-2x} \cdot 1}{(x - 5)^2}
$$

4. **Đặt $e^{-2x}$ làm nhân tử chung ở tử:**

$$
y' = \frac{e^{-2x}\,[-2(x - 5) - 1]}{(x - 5)^2} = \frac{e^{-2x}\,(-2x + 10 - 1)}{(x - 5)^2} = \frac{e^{-2x}\,(9 - 2x)}{(x - 5)^2}
$$

5. **Xét dấu:** $e^{-2x} > 0$ và $(x - 5)^2 > 0$, nên dấu $y'$ là dấu của $9 - 2x$.
   - $y' > 0 \Leftrightarrow 9 - 2x > 0 \Leftrightarrow -2x > -9 \Leftrightarrow x < \dfrac{9}{2}$ (chia cho $-2$, đổi chiều).
   - Vậy hàm tăng trên $\left(-\infty;\, \frac{9}{2}\right)$; giảm trên $\left(\frac{9}{2};\, 5\right)$ và $(5;\, +\infty)$.
6. **Chọn phương án:** $\left(1;\, \frac{9}{2}\right)$ nằm trọn trong $\left(-\infty;\, \frac{9}{2}\right)$, nên hàm tăng trên đó. Chọn C.

::: chu_y
Ngân hàng từng ghi nghi vấn "vì sao cận dưới là 1". Thực ra không mâu thuẫn: hàm tăng trên cả $\left(-\infty;\, \frac{9}{2}\right)$, và đề chỉ hỏi phương án nào là một khoảng hàm tăng. Trong 4 phương án chỉ C nằm trọn trong vùng tăng. Đáp án hệ thống C khớp với tính toán.
:::

**Vì sao các phương án khác sai:**
- A. $\left(\frac{9}{2};\, 5\right)$: ở đây $9 - 2x < 0$ (thử $x = 4.8$: $9 - 9.6 = -0.6$), hàm **giảm**.
- B. $(1;\, 5)$: chứa cả đoạn $\left(\frac{9}{2};\, 5\right)$ nơi hàm giảm, nên không tăng trên cả khoảng.
- D. $(5;\, +\infty)$: thử $x = 6$: $9 - 12 = -3 < 0$, hàm giảm.

**Lỗi dễ mắc:** quên hệ số $-2$ khi đạo hàm $e^{-2x}$ (viết $(e^{-2x})' = e^{-2x}$), khi đó tử thành $e^{-2x}(x - 6)$, ra sai hoàn toàn; quên đổi chiều khi chia cho $-2$.
:::
::::

:::: cau Câu 178 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Khoảng đơn điệu tăng của hàm số $y = \dfrac{e^{-2x}}{x - 5}$ là

::: pa
- A. $\left(\frac{9}{2};\, 5\right)$
- B. $(1;\, 5)$
- C. $\left(1;\, \frac{9}{2}\right)$
- D. $(5;\, +\infty)$
:::

::: giai
**Đáp án: C** (đáp án hệ thống). Đề giống hệt câu 147, đề lặp lại ở lần luyện tập tổng hợp.

**Cách giải từng bước:**
1. Tập xác định $x \neq 5$.
2. $u = e^{-2x}$, $u' = -2e^{-2x}$; $v = x - 5$, $v' = 1$.
3. $y' = \dfrac{-2e^{-2x}(x - 5) - e^{-2x}}{(x - 5)^2} = \dfrac{e^{-2x}(-2x + 10 - 1)}{(x - 5)^2} = \dfrac{e^{-2x}(9 - 2x)}{(x - 5)^2}$.
4. $e^{-2x} > 0$, $(x - 5)^2 > 0$: dấu $y'$ là dấu $9 - 2x$. Dương khi $x < \frac{9}{2}$, âm khi $x > \frac{9}{2}$ ($x \neq 5$).
5. Hàm tăng trên $\left(-\infty;\, \frac{9}{2}\right)$. Phương án nằm trọn trong đó: $\left(1;\, \frac{9}{2}\right)$.

**Vì sao các phương án khác sai:**
- A. $\left(\frac{9}{2};\, 5\right)$: vùng giảm.
- B. $(1;\, 5)$: vắt qua $x = \frac{9}{2}$, phần từ $\frac{9}{2}$ đến 5 hàm giảm.
- D. $(5;\, +\infty)$: vùng giảm.

**Lỗi dễ mắc:** chọn $(1;\, 5)$ vì quên rằng hàm đã chuyển sang giảm từ $x = 4.5$, trước khi gặp điểm gián đoạn $x = 5$.
:::
::::

:::: cau Câu 167 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Số tới hạn của hàm $y = \dfrac{e^{-3x}}{4 - x}$ là

::: pa
- A. $x = \frac{21}{3}$
- B. $x = \frac{3}{11}$
- C. $x = 4$
- D. $x = \frac{11}{3}$
:::

::: giai
**Đáp án: D** (đáp án hệ thống).

**Cách giải từng bước:**
1. **Tập xác định:** $4 - x \neq 0 \Rightarrow x \neq 4$.
2. **Đặt** $u = e^{-3x}$, $u' = -3e^{-3x}$; $v = 4 - x$, $v' = -1$.
3. **Quy tắc thương:**

$$
y' = \frac{-3e^{-3x}(4 - x) - e^{-3x} \cdot (-1)}{(4 - x)^2} = \frac{e^{-3x}\,[-3(4 - x) + 1]}{(4 - x)^2}
$$

4. **Thu gọn ngoặc:** $-3(4 - x) + 1 = -12 + 3x + 1 = 3x - 11$. Vậy $y' = \dfrac{e^{-3x}(3x - 11)}{(4 - x)^2}$.
5. **Số tới hạn:** $e^{-3x} > 0$ nên $y' = 0 \Leftrightarrow 3x - 11 = 0 \Rightarrow 3x = 11 \Rightarrow x = \dfrac{11}{3}$.
6. $\dfrac{11}{3} \approx 3.67 \neq 4$, thuộc tập xác định. Số tới hạn là $x = \dfrac{11}{3}$.

**Vì sao các phương án khác sai:**
- A. $\frac{21}{3} = 7$: thay vào $3x - 11$ được $10 \neq 0$, không làm $y' = 0$. Đây là kết quả của một phép cộng trừ sai.
- B. $\frac{3}{11}$: đảo ngược phân số (giải nhầm $11x = 3$).
- C. $x = 4$: tại đó mẫu bằng 0, **hàm không xác định**, nên không phải số tới hạn (số tới hạn phải thuộc tập xác định).

**Lỗi dễ mắc:** quên $v' = -1$ (đạo hàm của $4 - x$ là $-1$, không phải $1$); khi đó trong ngoặc thành $-3(4 - x) - 1 = 3x - 13$, ra $x = \frac{13}{3}$, không có trong phương án.
:::
::::

### Lỗi hay gặp

- Quên điểm làm mẫu bằng 0: không thuộc tập xác định nhưng vẫn là mốc chia khoảng.
- Xét dấu cả $e^{kx}$ và $(x - a)^2$ ở mẫu: hai đại lượng này luôn dương, chỉ cần xét dấu phần còn lại trên tử.
- Đạo hàm $e^{-2x}$ quên dấu trừ, làm đảo khoảng tăng và giảm.

::: luyen Luyện thêm dạng 4.1.b (bài biên soạn)
**Câu L-4.1.b.1.** Khoảng đơn điệu tăng của hàm $y = \dfrac{e^{-x}}{x - 3}$ là:

- A. $(2;\, 3)$
- B. $(0;\, 2)$
- C. $(3;\, +\infty)$
- D. $(2;\, +\infty)$

**Đáp án:** B.

1. Quy tắc thương: $y' = \dfrac{-e^{-x}(x - 3) - e^{-x} \cdot 1}{(x - 3)^2} = \dfrac{e^{-x}(2 - x)}{(x - 3)^2}$.
2. $e^{-x} \gt 0$ và $(x - 3)^2 \gt 0$ nên dấu $y'$ là dấu của $2 - x$: dương khi $x \lt 2$.
3. Hàm tăng trên $(-\infty;\, 2)$; trong các phương án chỉ $(0;\, 2)$ nằm trọn trong đó.

Nhiễu: A, C, D đều nằm trong miền $x \gt 2$ là nơi hàm giảm (C và D còn có thể do quên dấu trừ của $e^{-x}$).
:::

## Dạng 4.1.c. Từ đồ thị $f$ suy ra đồ thị $f'$ (thuộc chủ đề 4.1)

::: kien_thuc
Dạng này không cần tính, chỉ cần **đọc đồ thị** bằng quy tắc của Dạng 4.1.a, theo chiều ngược lại.

- Chỗ đồ thị $f$ **đi lên** thì $f' > 0$: đồ thị của $f'$ nằm **trên** trục hoành.
- Chỗ đồ thị $f$ **đi xuống** thì $f' < 0$: đồ thị của $f'$ nằm **dưới** trục hoành.
- Tại đỉnh, đáy của $f$ (cực đại, cực tiểu) thì $f' = 0$: đồ thị của $f'$ **cắt** trục hoành.

Ví dụ: $f(x) = x^2$ đi xuống khi $x < 0$, đi lên khi $x > 0$. Đạo hàm $f'(x) = 2x$ là đường thẳng: âm khi $x < 0$, dương khi $x > 0$, cắt trục hoành tại $x = 0$ (đúng chỗ đáy của parabol).
:::

::: cong_thuc

$$
f \ \text{đi lên} \Leftrightarrow f' > 0, \qquad f \ \text{đi xuống} \Leftrightarrow f' < 0, \qquad f \ \text{có đỉnh/đáy} \Rightarrow f' = 0
$$

Số lần $f$ đổi từ lên sang xuống (hoặc ngược lại) bằng số lần đồ thị $f'$ đổi dấu (cắt qua trục hoành).
:::

::: nhan_dien
- **Từ khóa:** "đồ thị của đạo hàm $f'(x)$ có thể là hình nào", cho hình của $f$.
- **Các bước:**
  1. Chia đồ thị $f$ thành các đoạn lên, xuống.
  2. Viết dãy dấu của $f'$ theo thứ tự từ trái sang phải (ví dụ "âm, dương, âm").
  3. Chọn hình $f'$ có đúng dãy dấu đó (nằm dưới, trên, dưới trục hoành), cắt trục tại đúng các hoành độ đỉnh, đáy.
:::

::: vi_du
Hàm $f$ đi lên, đến đỉnh tại $x = 2$, rồi đi xuống mãi (ví dụ $f(x) = -(x - 2)^2$). Dãy dấu của $f'$: dương rồi âm. Đồ thị $f'$ phải nằm trên trục hoành khi $x < 2$, cắt trục tại $x = 2$, nằm dưới trục khi $x > 2$. Thật vậy $f'(x) = -2(x - 2)$ là đường thẳng đi xuống, cắt trục tại $x = 2$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 4.1.c (1 câu)

:::: cau Câu 289 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Cho hàm $f(x)$ có đồ thị dạng giảm xuống một cực tiểu rồi tăng lên một cực đại rồi giảm xuống (đồ thị đi qua gần gốc tọa độ, ví dụ $f(x) = -x^3 + 3x$ có cực tiểu tại $x = -1$ và cực đại tại $x = 1$). Đồ thị của đạo hàm $f'(x)$ có thể là hình nào trong các hình vẽ sau đây (so với các hình chỉ có một đỉnh lồi duy nhất, luôn không âm)?

::: pa
- A. Hình dạng parabol úp xuống, âm ở hai đầu và dương ở giữa (đổi dấu hai lần).
- B. Hình dạng parabol úp xuống, không âm trên toàn miền (chỉ một đỉnh dương).
- C. Hình dạng parabol úp xuống, không âm trên toàn miền, đỉnh thấp hơn.
- D. Hình dạng parabol úp xuống, không âm trên toàn miền, đỉnh nằm trên trục tung.
:::

::: giai
**Đáp án: A** (đáp án hệ thống).

**Cách giải từng bước:**
1. Đọc đồ thị $f$ từ trái sang phải: **giảm** (đến cực tiểu), **tăng** (đến cực đại), **giảm**.
2. Dãy dấu của $f'$: **âm, dương, âm**. Tức $f'$ đổi dấu hai lần, cắt trục hoành tại hai điểm (hoành độ cực tiểu và cực đại).
3. Kiểm tra bằng ví dụ trong đề: $f(x) = -x^3 + 3x$ có $f'(x) = -3x^2 + 3 = 3(1 - x^2) = 3(1 - x)(1 + x)$.
   - $f'(-2) = -12 + 3 = -9 < 0$; $f'(0) = 3 > 0$; $f'(2) = -9 < 0$.
   - Đây là parabol úp xuống, âm ở hai đầu, dương ở giữa, cắt trục tại $x = -1$ và $x = 1$.
4. Khớp phương án A.

![f(x) = -x^3 + 3x và đạo hàm](../hinh/b04-f-va-dao-ham-289.png)

*Nhìn vào đâu: hình trái, đoạn đỏ là chỗ $f$ đi xuống, đoạn xanh là chỗ đi lên. Hình phải, vùng tô đỏ (dưới trục) đúng bằng hai đoạn đỏ của $f$, vùng tô xanh (trên trục) đúng bằng đoạn xanh. Đồ thị $f'$ cắt trục đúng tại $x = -1$ (cực tiểu) và $x = 1$ (cực đại).*

**Vì sao các phương án khác sai:**
- B, C, D đều là đồ thị **không âm** trên toàn miền, tức $f' \geq 0$ ở mọi nơi. Khi đó $f$ không bao giờ đi xuống, không thể có đoạn giảm ở hai đầu, cũng không thể có cả cực tiểu lẫn cực đại. Ba hình này chỉ khác nhau độ cao đỉnh, đều sai vì cùng một lý do.

**Lỗi dễ mắc:** thấy $f'$ của hàm bậc ba là parabol úp xuống liền chọn bất kỳ parabol úp nào, quên kiểm tra phần **âm** ở hai đầu.
:::
::::

### Lỗi hay gặp

- Nhầm "đồ thị $f$ cao" với "$f'$ dương". Dấu của $f'$ chỉ phụ thuộc $f$ đang **đi lên hay đi xuống**.
- Nghĩ cực trị của $f$ ứng với cực trị của $f'$: đúng là ứng với chỗ $f'$ **cắt trục hoành**.
- $f$ đi lên thì đồ thị $f'$ nằm trên trục hoành; $f$ đi xuống thì $f'$ nằm dưới.

::: luyen Luyện thêm dạng 4.1.c (bài biên soạn)
**Câu L-4.1.c.1.** Hàm $f$ tăng trên $(-\infty;\, -2)$, giảm trên $(-2;\, 3)$, tăng trên $(3;\, +\infty)$. Phát biểu nào đúng về đồ thị $f'$?

- A. Là parabol bề lõm hướng xuống, cắt trục hoành tại $x = -2$ và $x = 3$.
- B. Nằm trên trục hoành khi $-2 \lt x \lt 3$.
- C. Nằm dưới trục hoành khi $-2 \lt x \lt 3$, cắt trục hoành tại $x = -2$ và $x = 3$.
- D. Đạt cực đại tại $x = -2$ và cực tiểu tại $x = 3$.

**Đáp án:** C.

1. Trên $(-2;\, 3)$ hàm $f$ giảm nên $f' \lt 0$: đồ thị $f'$ nằm dưới trục hoành.
2. Tại $x = -2$ và $x = 3$, $f$ đổi chiều nên $f' = 0$: đồ thị $f'$ cắt trục hoành ở hai điểm này.
3. Ngoài hai điểm đó $f$ tăng nên $f'$ nằm trên trục hoành.

Nhiễu: A và B cho $f'$ dương ở giữa (đảo dấu); D gán cực trị của $f$ cho $f'$.
:::

## Dạng 4.2.a. Cực trị bằng dấu $f'$, bài toán doanh thu, lợi nhuận (thuộc chủ đề 4.2)

::: kien_thuc
**Cực trị tương đối** là đỉnh đồi và đáy thung lũng của đồ thị.

- **Cực đại tương đối** tại $c$: $f(c)$ lớn hơn hoặc bằng mọi giá trị $f(x)$ với $x$ **gần** $c$ (đỉnh đồi). Bài giảng: $f(x) \leq f(c)$ với mọi $x$ thuộc một khoảng chứa $c$.
- **Cực tiểu tương đối** tại $c$: $f(x) \geq f(c)$ với mọi $x$ gần $c$ (đáy thung lũng).
- Chữ "tương đối" nghĩa là chỉ so với **các điểm lân cận**, không phải so với toàn bộ đồ thị. Một đồ thị có thể có nhiều cực đại.

**Số tới hạn và điểm tới hạn** (bài giảng phân biệt rõ):
- **Số tới hạn** $c$: một **số** thuộc tập xác định với $f'(c) = 0$ hoặc $f'(c)$ không tồn tại.
- **Điểm tới hạn**: **cặp tọa độ** $(c;\, f(c))$ trên đồ thị.
- Cực trị **chỉ** có thể xảy ra tại điểm tới hạn. Nhưng điểm tới hạn **chưa chắc** là cực trị.

**Kiểm tra bằng đạo hàm cấp một** (đọc dấu $f'$ hai bên $c$):
- Bên trái $f' > 0$ (đang lên), bên phải $f' < 0$ (đang xuống): lên rồi xuống, $c$ là **đỉnh**, **cực đại**.
- Bên trái $f' < 0$, bên phải $f' > 0$: xuống rồi lên, **đáy**, **cực tiểu**.
- Hai bên cùng dấu: không đổi hướng, **không phải cực trị**.

Ví dụ: $f(x) = x^2$ có $f'(x) = 2x$; $f'(-1) = -2 < 0$, $f'(1) = 2 > 0$: đổi dấu từ âm sang dương tại 0, nên $(0;\, 0)$ là cực tiểu. Còn $f(x) = x^3$ có $f'(x) = 3x^2$; $f'(-1) = 3 > 0$, $f'(1) = 3 > 0$: không đổi dấu, nên $x = 0$ là số tới hạn nhưng **không** phải cực trị.

**Bài toán ứng dụng:** "sau bao nhiêu tuần doanh thu lớn nhất", "lợi nhuận cao nhất là bao nhiêu". Làm như trên, rồi **thay $c$ vào hàm** để tính giá trị lớn nhất. Nếu hàm chỉ tăng rồi giảm (một cực đại duy nhất trong miền) thì cực đại đó cũng là giá trị lớn nhất.
:::

::: cong_thuc

| Dấu $f'$ bên trái $c$ | Dấu $f'$ bên phải $c$ | Kết luận tại $c$ |
|---|---|---|
| $+$ | $-$ | cực đại tương đối |
| $-$ | $+$ | cực tiểu tương đối |
| cùng dấu | cùng dấu | không có cực trị |

Nhớ: "**lên rồi xuống là đỉnh**, **xuống rồi lên là đáy**".

Quy tắc thương (dùng cho hàm phân thức):

$$
\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}
$$
:::

::: nhan_dien
- **Từ khóa:** "số tới hạn", "điểm tới hạn", "cực đại/cực tiểu tương đối", "phân loại", "đạt tối đa", "cao nhất", "sau bao nhiêu tháng/tuần".
- **Đề yêu cầu:** vị trí cực trị, loại cực trị, giá trị lớn nhất; hoặc câu lý thuyết về chiều đổi dấu.
- **Các bước:**
  1. Tập xác định (bài kinh tế: thời gian, số lượng không âm).
  2. Tính $f'(x)$, phân tích thành nhân tử.
  3. Giải $f'(x) = 0$, loại nghiệm ngoài tập xác định.
  4. Tính $f(c)$ để có tọa độ điểm tới hạn.
  5. Thay số thử vào $f'$ trên từng khoảng để lấy dấu.
  6. Kết luận theo bảng trên; bài kinh tế trả lời đủ hai ý: **khi nào** và **bằng bao nhiêu** (có đơn vị).
:::

::: vi_du
**Ví dụ 1.** Tìm cực trị của $f(x) = x^3 - 3x$.

- $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$; $f'(x) = 0 \Leftrightarrow x = -1$ hoặc $x = 1$.
- $f(-1) = (-1)^3 - 3 \cdot (-1) = -1 + 3 = 2$; $f(1) = 1 - 3 = -2$.
- Dấu: $f'(-2) = 9 > 0$; $f'(0) = -3 < 0$; $f'(2) = 9 > 0$.
- Tại $x = -1$: dấu từ $+$ sang $-$, **cực đại** $(-1;\, 2)$. Tại $x = 1$: từ $-$ sang $+$, **cực tiểu** $(1;\, -2)$.

**Ví dụ 2 (kinh tế).** Doanh thu $R(x) = 20x - x^2$ (triệu đồng), $x$ là số sản phẩm. Bán bao nhiêu thì doanh thu lớn nhất?

- $R'(x) = 20 - 2x = 0 \Rightarrow 2x = 20 \Rightarrow x = 10$.
- $R'(5) = 10 > 0$, $R'(15) = -10 < 0$: dấu $+$ sang $-$, cực đại.
- $R(10) = 200 - 100 = 100$. Bán 10 sản phẩm, doanh thu lớn nhất 100 triệu đồng.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 4.2.a (6 câu)

:::: cau Câu 137 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Cho hàm số $y = f(x)$ xác định, liên tục và khả vi trên khoảng $(a,\, b)$. Nếu tại số tới hạn $x_0 \in (a,\, b)$, đạo hàm $f'(x)$ đổi dấu từ dương sang âm khi $x$ đi qua $x_0$, thì:

::: pa
- A. $f(x)$ đạt cực tiểu tương đối tại $x_0$
- B. $f(x)$ đạt cực đại tương đối tại $x_0$
- C. $x_0$ là điểm uốn của đồ thị hàm số $f(x)$
- D. $f(x)$ không đạt cực trị tại $x_0$
:::

::: giai
**Đáp án: B** (đáp án hệ thống).

**Cách giải từng bước:**
1. $f' > 0$ bên trái $x_0$: hàm đang **tăng** (đi lên).
2. $f' < 0$ bên phải $x_0$: hàm đang **giảm** (đi xuống).
3. Lên rồi xuống thì $x_0$ là đỉnh: **cực đại tương đối**.

**Vì sao các phương án khác sai:**
- A. Cực tiểu ứng với đổi dấu ngược lại, từ âm sang dương.
- C. Điểm uốn liên quan tới đổi dấu của $f''$ (đạo hàm cấp hai, Dạng 4.3), không phải của $f'$.
- D. "Không cực trị" khi $f'$ **không** đổi dấu; ở đây có đổi dấu.

**Lỗi dễ mắc:** nhớ ngược chiều. Mẹo: vẽ nhanh mũi tên ↗ rồi ↘, thấy ngay hình mái nhà, đỉnh là cực đại.
:::
::::

:::: cau Câu 175 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Cho hàm số $y = f(x)$ xác định, liên tục và khả vi trên khoảng $(a,\, b)$. Nếu tại số tới hạn $x_0 \in (a,\, b)$, đạo hàm $f'(x)$ đổi dấu từ dương sang âm khi $x$ đi qua $x_0$, thì:

::: pa
- A. $f(x)$ đạt cực tiểu tương đối tại $x_0$.
- B. $f(x)$ đạt cực đại tương đối tại $x_0$.
- C. $x_0$ là điểm uốn của đồ thị hàm số $f(x)$.
- D. $f(x)$ không đạt cực trị tại $x_0$.
:::

::: giai
**Đáp án: B** (đáp án hệ thống). Đề giống hệt câu 137.

**Cách giải từng bước:**
1. Dấu $f'$: dương (hàm tăng) rồi âm (hàm giảm) khi $x$ đi qua $x_0$.
2. Tăng rồi giảm: $x_0$ là đỉnh, **cực đại tương đối**.

**Vì sao các phương án khác sai:**
- A. Cực tiểu cần đổi dấu từ âm sang dương.
- C. Điểm uốn xét bằng dấu $f''$, không phải $f'$.
- D. Đã có đổi dấu thì có cực trị.

**Lỗi dễ mắc:** lẫn với điều kiện bằng đạo hàm cấp hai ($f''(x_0) < 0$ là cực đại) rồi nhầm chiều.
:::
::::

:::: cau Câu 33 · Ví dụ 2, Bài 4 · 📖 Ví dụ bài giảng
Tìm các số tới hạn của hàm $f(x) = 2x^4 - 4x^2 + 3$ và phân loại các điểm tới hạn là cực đại, cực tiểu hay không phải cực trị tương đối.

::: giai
**Kết quả:** số tới hạn $x = -1$, $x = 0$, $x = 1$. $A(-1;\, 1)$ và $C(1;\, 1)$ là **cực tiểu** tương đối; $B(0;\, 3)$ là **cực đại** tương đối.

**Cách giải từng bước:**
1. **Tập xác định:** $D = \mathbb{R}$ (đa thức xác định với mọi $x$).
2. **Đạo hàm từng hạng tử:** $(2x^4)' = 8x^3$; $(-4x^2)' = -8x$; $(3)' = 0$. Vậy

$$
f'(x) = 8x^3 - 8x = 8x(x^2 - 1) = 8x(x - 1)(x + 1)
$$

3. **Số tới hạn:** $f'(x) = 0 \Leftrightarrow x = 0$ hoặc $x = 1$ hoặc $x = -1$.
4. **Điểm tới hạn** (thay vào $f$):
   - $f(-1) = 2 \cdot 1 - 4 \cdot 1 + 3 = 1$, được $A(-1;\, 1)$.
   - $f(0) = 3$, được $B(0;\, 3)$.
   - $f(1) = 2 - 4 + 3 = 1$, được $C(1;\, 1)$.
5. **Xét dấu $f'$** trên $(-\infty;\, -1)$, $(-1;\, 0)$, $(0;\, 1)$, $(1;\, +\infty)$:
   - $f'(-2) = 8 \cdot (-2) \cdot (4 - 1) = -48 < 0$.
   - $f'\left(-\frac{1}{2}\right) = 8 \cdot \left(-\frac{1}{2}\right) \cdot \left(\frac{1}{4} - 1\right) = (-4) \cdot \left(-\frac{3}{4}\right) = 3 > 0$.
   - $f'\left(\frac{1}{4}\right) = 8 \cdot \frac{1}{4} \cdot \left(\frac{1}{16} - 1\right) = 2 \cdot \left(-\frac{15}{16}\right) = -\frac{15}{8} < 0$.
   - $f'(2) = 8 \cdot 2 \cdot (4 - 1) = 48 > 0$.

| Khoảng | $(-\infty;\, -1)$ | $(-1;\, 0)$ | $(0;\, 1)$ | $(1;\, +\infty)$ |
|---|---|---|---|---|
| Dấu $f'$ | $-$ | $+$ | $-$ | $+$ |
| $f$ | giảm | tăng | giảm | tăng |

6. **Phân loại:** tại $x = \pm 1$ dấu đổi từ $-$ sang $+$: cực tiểu. Tại $x = 0$ dấu đổi từ $+$ sang $-$: cực đại.

![Đồ thị f(x) = 2x^4 - 4x^2 + 3](../hinh/b04-vd2-cuc-tri.png)

*Nhìn vào đâu: đồ thị hình chữ W. Hai đáy $A$, $C$ cùng cao 1 là hai cực tiểu; đỉnh giữa $B$ cao 3 là cực đại. Màu đỏ (giảm) và xanh (tăng) xen kẽ đúng như bảng dấu.*

::: chu_y
Slide bài giảng ghi $f'(-2) = -64$: in nhầm, đúng là $-48$. Dấu vẫn âm nên kết luận không đổi.
:::

**Lỗi dễ mắc:** chia hai vế $8x^3 = 8x$ cho $x$ làm mất nghiệm $x = 0$; chỉ trả lời số tới hạn mà quên phân loại; quên tính tung độ $f(c)$.
:::
::::

:::: cau Câu 34 · Ví dụ 3, Bài 4 · 📖 Ví dụ bài giảng
Doanh thu thu được từ việc bán một loại ván trượt mới có gắn động cơ ở thời điểm $t$ tuần sau khi đưa ra thị trường được cho bởi: $R(t) = \dfrac{63t - t^2}{t^2 + 63}$ triệu đô-la. Thời điểm nào doanh thu đạt tối đa? Doanh thu tối đa bằng bao nhiêu?

::: giai
**Kết quả:** doanh thu tối đa sau **7 tuần**, bằng $R(7) = 3.5$ **triệu đô la**.

**Cách giải từng bước:**
1. **Tập xác định:** bài giảng lấy $D = [0;\, 63]$. Lý do: thời gian $t \geq 0$, và doanh thu không âm nên tử $63t - t^2 = t(63 - t) \geq 0$, tức $0 \leq t \leq 63$.
2. **Quy tắc thương** với $u = 63t - t^2$, $u' = 63 - 2t$; $v = t^2 + 63$, $v' = 2t$:

$$
R'(t) = \frac{(63 - 2t)(t^2 + 63) - (63t - t^2) \cdot 2t}{(t^2 + 63)^2}
$$

3. **Khai triển tử từng phần:**
   - $(63 - 2t)(t^2 + 63) = 63t^2 + 3{,}969 - 2t^3 - 126t$.
   - $(63t - t^2) \cdot 2t = 126t^2 - 2t^3$.
   - Trừ: $63t^2 + 3{,}969 - 2t^3 - 126t - 126t^2 + 2t^3 = -63t^2 - 126t + 3{,}969$.
4. **Phân tích:** $-63t^2 - 126t + 3{,}969 = -63(t^2 + 2t - 63) = -63(t - 7)(t + 9)$. (Kiểm tra: $(t - 7)(t + 9) = t^2 + 9t - 7t - 63 = t^2 + 2t - 63$.) Vậy

$$
R'(t) = \frac{-63(t - 7)(t + 9)}{(t^2 + 63)^2}
$$

5. **Số tới hạn:** $R'(t) = 0 \Leftrightarrow t = 7$ hoặc $t = -9$. Loại $t = -9$ vì ngoài $[0;\, 63]$. Còn một số tới hạn $t = 7$.
6. **Xét dấu** trên $(0;\, 7)$ và $(7;\, 63)$:
   - $R'(1) = \dfrac{-63 \cdot (-6) \cdot 10}{64^2} = \dfrac{3{,}780}{4{,}096} \approx 0.923 > 0$.
   - $R'(8) = \dfrac{-63 \cdot 1 \cdot 17}{127^2} = \dfrac{-1{,}071}{16{,}129} \approx -0.066 < 0$.
7. $R$ tăng trên $(0;\, 7)$, giảm trên $(7;\, 63)$: cực đại tương đối tại $t = 7$. Vì chỉ tăng rồi giảm, đây cũng là giá trị lớn nhất trên $[0;\, 63]$.
8. **Giá trị:** $R(7) = \dfrac{63 \cdot 7 - 7^2}{7^2 + 63} = \dfrac{441 - 49}{49 + 63} = \dfrac{392}{112} = 3.5$.

![Doanh thu R(t) đạt cực đại tại t = 7](../hinh/b04-vd3-doanh-thu.png)

*Nhìn vào đâu: doanh thu tăng nhanh trong 7 tuần đầu (xanh), đạt đỉnh $(7;\, 3.5)$, rồi giảm dần về 0 ở tuần 63 (đỏ). Đỉnh duy nhất này là câu trả lời.*

**Lỗi dễ mắc:** sai dấu khi khai triển $-(63t - t^2) \cdot 2t$; giữ nghiệm $t = -9$; trả lời "7 tuần" mà quên tính doanh thu $R(7)$, hoặc quên đơn vị triệu đô la.
:::
::::

:::: cau Câu 139 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Lợi nhuận (đơn vị: nghìn đô la) mà một công ty thu được từ việc bán một mẫu điện thoại thông minh mới ở thời điểm $x$ tháng sau khi ra mắt thị trường được mô hình hóa bởi công thức: $P(x) = \dfrac{100x}{x^2 + 25}$. Sau bao nhiêu tháng, lợi nhuận của công ty đạt mức cao nhất? Mức lợi nhuận cao nhất đó là bao nhiêu?

::: pa
- A. Sau 10 tháng và $P_{\max} = 20$ (nghìn USD)
- B. Sau 25 tháng và $P_{\max} = 25$ (nghìn USD)
- C. Sau 3 tháng và $P_{\max} = 5$ (nghìn USD)
- D. Sau 5 tháng và $P_{\max} = 10$ (nghìn USD)
:::

::: giai
**Đáp án: D** (đáp án hệ thống).

**Cách giải từng bước:**
1. **Miền:** $x \geq 0$ (số tháng). Mẫu $x^2 + 25 > 0$ luôn.
2. **Quy tắc thương** với $u = 100x$, $u' = 100$; $v = x^2 + 25$, $v' = 2x$:

$$
P'(x) = \frac{100(x^2 + 25) - 100x \cdot 2x}{(x^2 + 25)^2} = \frac{100x^2 + 2{,}500 - 200x^2}{(x^2 + 25)^2} = \frac{2{,}500 - 100x^2}{(x^2 + 25)^2}
$$

3. **Số tới hạn:** $2{,}500 - 100x^2 = 0 \Rightarrow 100x^2 = 2{,}500 \Rightarrow x^2 = 25 \Rightarrow x = 5$ (loại $x = -5$ vì số tháng không âm).
4. **Xét dấu:** $P'(1) = \dfrac{2{,}500 - 100}{26^2} > 0$; $P'(6) = \dfrac{2{,}500 - 3{,}600}{61^2} < 0$. Dấu đổi từ $+$ sang $-$: cực đại tại $x = 5$, cũng là lớn nhất vì $P$ chỉ tăng rồi giảm.
5. **Giá trị:** $P(5) = \dfrac{100 \cdot 5}{25 + 25} = \dfrac{500}{50} = 10$ (nghìn USD).

![Lợi nhuận P(x) đạt cao nhất tại x = 5](../hinh/b04-loi-nhuan-139.png)

*Nhìn vào đâu: đỉnh của đường cong nằm ở $(5;\, 10)$. Ba điểm vuông xám là giá trị thật của $P$ tại 3, 10, 25 tháng: đều thấp hơn 10 và không khớp số ghi trong phương án.*

**Vì sao các phương án khác sai:**
- A. Tại $x = 10$: $P'(10) = \dfrac{2{,}500 - 10{,}000}{125^2} < 0$, không phải số tới hạn; và $P(10) = \dfrac{1{,}000}{125} = 8$, không phải 20.
- B. Tại $x = 25$: $P(25) = \dfrac{2{,}500}{650} \approx 3.85$, không phải 25. Số 25 lấy nhầm từ hằng số ở mẫu.
- C. Tại $x = 3$: $P(3) = \dfrac{300}{34} \approx 8.82$, không phải 5; và $P'(3) > 0$, hàm còn đang tăng.

**Lỗi dễ mắc:** giải $x^2 = 25$ rồi trả lời $x = 25$ (quên khai căn); tìm được $x = 5$ nhưng thay nhầm vào $P'$ thay vì $P$.
:::
::::

:::: cau Câu 149 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Số tới hạn của hàm $y = \dfrac{e^{-3x}}{4 - x}$ là

::: pa
- A. $x = \frac{21}{3}$
- B. $x = \frac{3}{11}$
- C. $x = 4$
- D. $x = \frac{11}{3}$
:::

::: giai
**Đáp án: D** (đáp án hệ thống). Đề giống hệt câu 167 (Dạng 4.1.b).

**Cách giải từng bước:**
1. Tập xác định: $x \neq 4$.
2. $u = e^{-3x}$, $u' = -3e^{-3x}$; $v = 4 - x$, $v' = -1$.
3. $y' = \dfrac{-3e^{-3x}(4 - x) - e^{-3x}(-1)}{(4 - x)^2} = \dfrac{e^{-3x}[-3(4 - x) + 1]}{(4 - x)^2}$.
4. Trong ngoặc: $-12 + 3x + 1 = 3x - 11$. Vậy $y' = \dfrac{e^{-3x}(3x - 11)}{(4 - x)^2}$.
5. $e^{-3x} > 0$, nên $y' = 0 \Leftrightarrow 3x - 11 = 0 \Leftrightarrow x = \dfrac{11}{3} \approx 3.67$, thuộc tập xác định.

**Vì sao các phương án khác sai:**
- A. $\frac{21}{3} = 7$: $3 \cdot 7 - 11 = 10 \neq 0$.
- B. $\frac{3}{11}$: lật ngược phân số.
- C. $x = 4$: hàm không xác định tại đó, không phải số tới hạn.

**Lỗi dễ mắc:** coi "chỗ mẫu bằng 0" là số tới hạn. Nhớ: số tới hạn phải **thuộc tập xác định** của hàm.
:::
::::

### Lỗi hay gặp

- Đảo hai quy tắc: $f'$ đổi dấu từ $+$ sang $-$ là **cực đại**; từ $-$ sang $+$ là **cực tiểu**.
- $f'(x_0) = 0$ nhưng $f'$ không đổi dấu thì $x_0$ không phải cực trị.
- Hỏi giá trị cực đại mà thay $x_0$ vào $f'$ (luôn ra 0): phải thay vào $f$. Bài toán thời gian ($t \ge 0$) thì loại nghiệm âm.

::: luyen Luyện thêm dạng 4.2.a (bài biên soạn)
**Câu L-4.2.a.1.** Hàm $f$ khả vi trên $(a,\, b)$. Nếu tại số tới hạn $x_0 \in (a,\, b)$, $f'(x)$ đổi dấu từ âm sang dương khi $x$ đi qua $x_0$ thì:

- A. $f$ đạt cực đại tương đối tại $x_0$
- B. $x_0$ không phải điểm cực trị
- C. $x_0$ là điểm uốn của $f$
- D. $f$ đạt cực tiểu tương đối tại $x_0$

**Đáp án:** D.

1. Bên trái $x_0$: $f' \lt 0$, hàm đi xuống.
2. Bên phải $x_0$: $f' \gt 0$, hàm đi lên.
3. Xuống rồi lên: $x_0$ là đáy, tức cực tiểu tương đối.

Nhiễu: A là trường hợp đổi dấu từ dương sang âm; C nói về đổi dấu của $f''$, không phải $f'$.

**Câu L-4.2.a.2.** Lợi nhuận (nghìn đô la) $x$ tháng sau khi ra mắt sản phẩm là $P(x) = \dfrac{120x}{x^2 + 36}$. Lợi nhuận cao nhất đạt được sau bao lâu và bằng bao nhiêu?

- A. Sau 12 tháng, $8$ nghìn đô la
- B. Sau 6 tháng, $10$ nghìn đô la
- C. Sau 6 tháng, $20$ nghìn đô la
- D. Sau 36 tháng, $3{,}24$ nghìn đô la

**Đáp án:** B.

1. $P'(x) = \dfrac{120(x^2 + 36) - 120x \cdot 2x}{(x^2 + 36)^2} = \dfrac{120(36 - x^2)}{(x^2 + 36)^2}$.
2. $P' = 0 \Rightarrow x^2 = 36 \Rightarrow x = 6$ (loại $x = -6$). $P'$ dương khi $x \lt 6$, âm khi $x \gt 6$: cực đại tại $x = 6$.
3. $P(6) = \dfrac{720}{36 + 36} = \dfrac{720}{72} = 10$ nghìn đô la.

Nhiễu: C quên $x^2$ ở mẫu ($\frac{720}{36}$); A và D thay $x = 12$, $x = 36$ (không phải nghiệm của $P' = 0$).
:::

## Dạng 4.2.b. Hàm tích lũy thừa: đếm cực trị, khảo sát (thuộc chủ đề 4.2)

::: kien_thuc
Đây là dạng **tự luận câu 1 của mọi mã đề thật** (2 điểm) và hai câu đề mẫu. Hàm có dạng tích các lũy thừa, ví dụ $y = (2x - 1)^2(1 - 3x)^3$.

**1. Đạo hàm lũy thừa của biểu thức bậc nhất** (quy tắc hàm hợp, Bài 2):

$$
\left[(ax + b)^n\right]' = n(ax + b)^{n-1} \cdot a
$$

Đừng quên nhân thêm $a$ (hệ số của $x$ trong ngoặc). Ví dụ:
- $\left[(2x - 1)^3\right]' = 3(2x - 1)^2 \cdot 2 = 6(2x - 1)^2$.
- $\left[(1 - 3x)^3\right]' = 3(1 - 3x)^2 \cdot (-3) = -9(1 - 3x)^2$.

**2. Quy tắc tích:** $(uv)' = u'v + uv'$.

**3. Đặt nhân tử chung** thay vì khai triển: với mỗi ngoặc, lấy **số mũ nhỏ nhất** xuất hiện ở hai số hạng.
Ví dụ $6(2x - 1)^2(x + 2)^2 + 2(2x - 1)^3(x + 2)$: ngoặc $(2x - 1)$ có mũ 2 và 3, lấy mũ 2; ngoặc $(x + 2)$ có mũ 2 và 1, lấy mũ 1; hệ số 6 và 2, lấy 2. Nhân tử chung là $2(2x - 1)^2(x + 2)$. Phần còn lại: $3(x + 2) + (2x - 1) = 5x + 5$.

**4. Nghiệm bội chẵn, bội lẻ** (chìa khóa của dạng):
- Thừa số $(x - c)^k$ với $k$ **chẵn** (2, 4…) luôn $\geq 0$: hai bên $c$ cùng dấu dương, **không đổi dấu**. Ví dụ $(x - 1)^2$: tại $x = 0$ bằng 1, tại $x = 2$ bằng 1.
- Với $k$ **lẻ** (1, 3…): **đổi dấu** qua $c$. Ví dụ $(x - 1)^3$: tại $x = 0$ bằng $-1$, tại $x = 2$ bằng $1$.
- Vậy: nghiệm của $y'$ có **số mũ chẵn không phải cực trị**; chỉ nghiệm số mũ lẻ mới là cực trị.

**5. Xét dấu nhanh:** bỏ các thừa số luôn dương (lũy thừa chẵn, $e^{\ldots}$), chỉ xét dấu tích các thừa số bậc nhất còn lại.
:::

::: cong_thuc

$$
\left[(ax + b)^n\right]' = n a (ax + b)^{n-1}, \qquad (uv)' = u'v + uv'
$$

$$
y = (ax + b)^m (cx + d)^n \ \Rightarrow\ y' = (ax + b)^{m-1}(cx + d)^{n-1}\,\big[ma(cx + d) + nc(ax + b)\big]
$$

Công thức thứ hai là kết quả của quy tắc tích sau khi đặt nhân tử chung; dùng để kiểm tra nhanh phần trong ngoặc vuông.

**Quy tắc đếm cực trị:** số cực trị bằng số nghiệm **khác nhau** của $y' = 0$ có **số mũ lẻ** (sau khi đã phân tích $y'$ thành tích, các thừa số còn lại luôn dương).
:::

::: nhan_dien
- **Từ khóa:** "có bao nhiêu điểm cực trị (cực tiểu)", "xác định khoảng tăng, giảm và tìm cực trị"; hàm là tích các lũy thừa $(\ldots)^m(\ldots)^n$, hoặc đề cho sẵn $y'$ dạng tích.
- **Các bước:**
  1. Tập xác định: $\mathbb{R}$.
  2. Đạo hàm bằng quy tắc tích và hàm hợp (nhớ nhân hệ số $a$).
  3. Đặt nhân tử chung, thu gọn phần trong ngoặc thành một biểu thức bậc nhất.
  4. Giải $y' = 0$; ghi số mũ của từng nghiệm.
  5. Bỏ thừa số mũ chẵn; xét dấu tích các thừa số bậc nhất còn lại trên từng khoảng.
  6. Kết luận khoảng tăng, giảm; cực đại, cực tiểu (thay vào $y$ để có giá trị); nghiệm mũ chẵn ghi rõ "không phải cực trị".
- Câu trắc nghiệm chỉ đếm: làm bước 2–4, đếm nghiệm mũ lẻ là xong.
:::

::: trinh_bay
Tự luận 2 điểm nên trình bày đủ 5 phần, mỗi phần một dòng:
1. Tập xác định $D = \mathbb{R}$.
2. $y' = \ldots$ (viết dòng quy tắc tích, rồi dòng đã đặt nhân tử chung).
3. $y' = 0 \Leftrightarrow x = \ldots$ (ba nghiệm).
4. Bảng xét dấu $y'$ (hàng $x$, hàng $y'$, hàng chiều biến thiên $y$).
5. Kết luận: hàm tăng trên…, giảm trên…; cực đại tại…, $y_{CĐ} = \ldots$; cực tiểu tại…, $y_{CT} = \ldots$; $x = \ldots$ không phải cực trị.

Bài giải theo kiểu đi thi: xem PDF2.
:::

::: vi_du
**Ví dụ 1.** Khảo sát $y = (x - 2)^2(x + 1)^3$ (tài liệu biên soạn).

- $y' = 2(x - 2)(x + 1)^3 + (x - 2)^2 \cdot 3(x + 1)^2$.
- Nhân tử chung $(x - 2)(x + 1)^2$: $y' = (x - 2)(x + 1)^2\,[2(x + 1) + 3(x - 2)] = (x - 2)(x + 1)^2(5x - 4)$.
- Nghiệm: $x = -1$ (mũ 2, chẵn), $x = \frac{4}{5}$ (mũ 1), $x = 2$ (mũ 1).
- Bỏ $(x + 1)^2$, xét dấu $(x - 2)(5x - 4)$:
  - $x < \frac{4}{5}$: thử $x = 0$: $(-2)(-4) = 8 > 0$.
  - $\frac{4}{5} < x < 2$: thử $x = 1$: $(-1)(1) = -1 < 0$.
  - $x > 2$: thử $x = 3$: $(1)(11) = 11 > 0$.
- Kết luận: tăng trên $\left(-\infty;\, \frac{4}{5}\right)$ và $(2;\, +\infty)$, giảm trên $\left(\frac{4}{5};\, 2\right)$.
- Cực đại tại $x = \frac{4}{5}$: $y = \left(-\frac{6}{5}\right)^2\left(\frac{9}{5}\right)^3 = \frac{36}{25} \cdot \frac{729}{125} = \frac{26{,}244}{3{,}125} \approx 8.40$. Cực tiểu tại $x = 2$: $y = 0$. $x = -1$ không phải cực trị.

**Ví dụ 2 (đề cho sẵn $y'$).** $y' = (x - 1)^2(x + 4)^3 e^{x}$. Hàm có bao nhiêu cực tiểu?

- Nghiệm: $x = 1$ (mũ 2, chẵn, loại), $x = -4$ (mũ 3, lẻ). $e^x > 0$.
- Dấu $y'$ là dấu $(x + 4)^3$: âm khi $x < -4$, dương khi $x > -4$: đổi từ $-$ sang $+$, cực tiểu.
- Đáp số: **1 cực tiểu**, không có cực đại.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 4.2.b (7 câu)

:::: cau Câu 148 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Hàm số $y = (2x - 1)^3(x + 2)^2$ có bao nhiêu điểm cực trị tương đối?

::: pa
- A. 2
- B. 3
- C. 4
- D. 0
:::

::: giai
**Đáp án: A** (đáp án hệ thống).

**Cách giải từng bước:**
1. Đặt $u = (2x - 1)^3$, $u' = 3(2x - 1)^2 \cdot 2 = 6(2x - 1)^2$; $v = (x + 2)^2$, $v' = 2(x + 2)$.
2. Quy tắc tích: $y' = 6(2x - 1)^2(x + 2)^2 + (2x - 1)^3 \cdot 2(x + 2)$.
3. Nhân tử chung $2(2x - 1)^2(x + 2)$:

$$
y' = 2(2x - 1)^2(x + 2)\,[3(x + 2) + (2x - 1)] = 2(2x - 1)^2(x + 2)(5x + 5) = 10(2x - 1)^2(x + 2)(x + 1)
$$

4. Nghiệm của $y' = 0$: $x = \frac{1}{2}$ (mũ 2, chẵn), $x = -2$ (mũ 1), $x = -1$ (mũ 1).
5. Bỏ $(2x - 1)^2$, xét dấu $(x + 2)(x + 1)$:
   - $x < -2$: thử $x = -3$: $(-1)(-2) = 2 > 0$.
   - $-2 < x < -1$: thử $x = -1.5$: $(0.5)(-0.5) = -0.25 < 0$.
   - $x > -1$: thử $x = 0$: $(2)(1) = 2 > 0$ (qua $x = \frac{1}{2}$ vẫn dương).
6. Tại $x = -2$: $+$ sang $-$, cực đại. Tại $x = -1$: $-$ sang $+$, cực tiểu. Tại $x = \frac{1}{2}$: không đổi dấu, không cực trị.
7. Có **2** điểm cực trị.

![Đồ thị y = (2x - 1)^3 (x + 2)^2](../hinh/b04-tich-luy-thua-148.png)

*Nhìn vào đâu: đồ thị có một đỉnh $(-2;\, 0)$ và một đáy $(-1;\, -27)$. Tại $x = \frac{1}{2}$ (chấm xám) đồ thị chỉ "nằm ngang một chút" rồi tiếp tục đi lên: tiếp tuyến nằm ngang nhưng không phải đỉnh hay đáy.*

**Vì sao các phương án khác sai:**
- B. 3: đếm cả $x = \frac{1}{2}$, chỉ vì $y'(\frac{1}{2}) = 0$, không kiểm tra đổi dấu.
- C. 4: đếm nghiệm theo bội ($x = \frac{1}{2}$ tính hai lần) cộng hai nghiệm kia.
- D. 0: sai, vì $y'$ có đổi dấu tại $-2$ và $-1$.

**Lỗi dễ mắc:** quên nhân hệ số 2 khi đạo hàm $(2x - 1)^3$; thấy nghiệm là đếm ngay.
:::
::::

:::: cau Câu 163 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Hàm số $y = (2x - 1)^3(x + 2)^2$ có bao nhiêu điểm cực trị tương đối?

::: pa
- A. 2
- B. 3
- C. 4
- D. 0
:::

::: giai
**Đáp án: A** (đáp án hệ thống). Đề giống hệt câu 148.

**Cách giải từng bước:**
1. $y' = 3(2x - 1)^2 \cdot 2 \cdot (x + 2)^2 + (2x - 1)^3 \cdot 2(x + 2)$.
2. Đặt nhân tử chung: $y' = 2(2x - 1)^2(x + 2)[3(x + 2) + (2x - 1)] = 10(2x - 1)^2(x + 2)(x + 1)$.
3. Nghiệm: $x = \frac{1}{2}$ (bội 2), $x = -2$ (bội 1), $x = -1$ (bội 1).
4. Chỉ nghiệm bội lẻ làm $y'$ đổi dấu: $x = -2$ (cực đại) và $x = -1$ (cực tiểu).
5. Có 2 điểm cực trị.

**Vì sao các phương án khác sai:**
- B. 3: tính cả nghiệm bội chẵn $x = \frac{1}{2}$.
- C. 4: đếm theo bội.
- D. 0: $y'$ có đổi dấu nên phải có cực trị.

**Lỗi dễ mắc:** khai triển cả đa thức bậc 5 rồi không giải được; hãy luôn đặt nhân tử chung.
:::
::::

:::: cau Câu 247 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Hàm $y = (3x - 2)^4(x + 1)^3$ có bao nhiêu điểm cực trị tương đối?

::: pa
- A. 0
- B. 2
- C. 3
- D. 4
:::

::: giai
**Đáp án: B** (đáp án đề mẫu).

**Cách giải từng bước:**
1. $u = (3x - 2)^4$, $u' = 4(3x - 2)^3 \cdot 3 = 12(3x - 2)^3$; $v = (x + 1)^3$, $v' = 3(x + 1)^2$.
2. $y' = 12(3x - 2)^3(x + 1)^3 + (3x - 2)^4 \cdot 3(x + 1)^2$.
3. Nhân tử chung $3(3x - 2)^3(x + 1)^2$:

$$
y' = 3(3x - 2)^3(x + 1)^2\,[4(x + 1) + (3x - 2)] = 3(3x - 2)^3(x + 1)^2(7x + 2)
$$

4. Nghiệm: $x = \frac{2}{3}$ (mũ 3, lẻ), $x = -1$ (mũ 2, chẵn), $x = -\frac{2}{7}$ (mũ 1, lẻ).
5. Bỏ $(x + 1)^2$; dấu $(3x - 2)^3$ giống dấu $(3x - 2)$. Xét dấu $(3x - 2)(7x + 2)$:
   - $x < -\frac{2}{7}$: thử $x = -1$... đây là nghiệm, chọn $x = -2$: $(-8)(-12) = 96 > 0$.
   - $-\frac{2}{7} < x < \frac{2}{3}$: thử $x = 0$: $(-2)(2) = -4 < 0$.
   - $x > \frac{2}{3}$: thử $x = 1$: $(1)(9) = 9 > 0$.
6. Cực đại tại $x = -\frac{2}{7}$, cực tiểu tại $x = \frac{2}{3}$; $x = -1$ không phải cực trị.
7. Có **2** điểm cực trị.

**Vì sao các phương án khác sai:**
- A. 0: $y'$ có đổi dấu tại hai điểm.
- C. 3: đếm cả $x = -1$ (mũ chẵn).
- D. 4: không có cách đếm đúng nào ra 4 (ví dụ đếm nghiệm $x = \frac{2}{3}$ hai lần).

**Lỗi dễ mắc:** quên hệ số 3 khi đạo hàm $(3x - 2)^4$, làm ngoặc vuông sai, ra nghiệm thứ ba sai; nhưng số cực trị vẫn có thể đúng là 2 nếu đếm đúng số mũ, nên với câu đếm hãy để ý số mũ trước.
:::
::::

:::: cau Câu 255 · Đề mẫu 3 — Từ xa · 📘 ĐỀ MẪU
Hàm $y = f(x)$ có đạo hàm $y' = (2x - 1)^3(x + 3)^2(x - 2)^4 \cdot e^{x+1}$ có bao nhiêu điểm cực tiểu tương đối?

::: pa
- A. 0
- B. 1
- C. 2
- D. 3
:::

::: giai
**Đáp án: B** (đáp án đề mẫu).

**Cách giải từng bước:**
1. Đề cho sẵn $y'$, không cần đạo hàm.
2. Nghiệm: $x = \frac{1}{2}$ (mũ 3, lẻ), $x = -3$ (mũ 2, chẵn), $x = 2$ (mũ 4, chẵn). $e^{x+1} > 0$ không bao giờ bằng 0.
3. Các thừa số $(x + 3)^2 \geq 0$, $(x - 2)^4 \geq 0$, $e^{x+1} > 0$: bỏ đi. Dấu $y'$ là dấu của $(2x - 1)^3$, cũng là dấu của $(2x - 1)$.
4. $x < \frac{1}{2}$: $2x - 1 < 0$, $y' < 0$. $x > \frac{1}{2}$: $y' > 0$. Đổi từ $-$ sang $+$ tại $\frac{1}{2}$: **cực tiểu**.
5. $x = -3$ và $x = 2$: không đổi dấu, không cực trị.
6. Có **1** điểm cực tiểu (và không có cực đại).

**Vì sao các phương án khác sai:**
- A. 0: bỏ sót cực tiểu tại $x = \frac{1}{2}$.
- C. 2: đếm thêm một nghiệm mũ chẵn.
- D. 3: đếm cả ba nghiệm.

**Lỗi dễ mắc:** đếm "cực trị" thay vì "cực tiểu" (ở đây cùng ra 1, nhưng đề khác có thể khác); tưởng $e^{x+1}$ có thể bằng 0.
:::
::::

:::: cau Câu 304 · Đề thi thật 29/11/2026 — mã 26723 tự luận câu 1 · ⭐ ĐỀ THẬT
Xác định khoảng tăng, giảm và tìm cực trị của hàm số: $y = (-5x + 2)^3(2x - 5)^2$

::: giai
**Kết quả** (khớp đáp án tham khảo của trung tâm luyện thi): hàm **giảm** trên $\left(-\infty;\, \frac{83}{50}\right)$ và $\left(\frac{5}{2};\, +\infty\right)$, **tăng** trên $\left(\frac{83}{50};\, \frac{5}{2}\right)$. Cực tiểu tại $x = \frac{83}{50} = 1.66$, $y_{CT} \approx -705.73$; cực đại tại $x = \frac{5}{2}$, $y_{CĐ} = 0$; $x = \frac{2}{5}$ không phải cực trị.

**Cách giải từng bước:**
1. **Tập xác định:** $D = \mathbb{R}$.
2. **Đạo hàm từng thừa số:**
   - $\left[(-5x + 2)^3\right]' = 3(-5x + 2)^2 \cdot (-5) = -15(-5x + 2)^2$.
   - $\left[(2x - 5)^2\right]' = 2(2x - 5) \cdot 2 = 4(2x - 5)$.
3. **Quy tắc tích:** $y' = -15(-5x + 2)^2(2x - 5)^2 + (-5x + 2)^3 \cdot 4(2x - 5)$.
4. **Nhân tử chung** $(-5x + 2)^2(2x - 5)$:

$$
\begin{aligned}
y' &= (-5x + 2)^2(2x - 5)\,\big[-15(2x - 5) + 4(-5x + 2)\big] \\
&= (-5x + 2)^2(2x - 5)\,(-30x + 75 - 20x + 8) \\
&= (-5x + 2)^2(2x - 5)(83 - 50x)
\end{aligned}
$$

5. **Nghiệm:** $-5x + 2 = 0 \Rightarrow x = \frac{2}{5} = 0.4$ (mũ 2); $2x - 5 = 0 \Rightarrow x = \frac{5}{2} = 2.5$; $83 - 50x = 0 \Rightarrow x = \frac{83}{50} = 1.66$. Thứ tự: $0.4 < 1.66 < 2.5$.
6. **Xét dấu:** $(-5x + 2)^2 \geq 0$, bỏ đi; xét $(2x - 5)(83 - 50x)$:
   - $x < 1.66$ (thử $x = 0$): $(-5)(83) < 0$, $y' < 0$. Qua $x = 0.4$ không đổi dấu.
   - $1.66 < x < 2.5$ (thử $x = 2$): $(-1)(-17) = 17 > 0$, $y' > 0$.
   - $x > 2.5$ (thử $x = 3$): $(1)(-67) < 0$, $y' < 0$.

| $x$ | $(-\infty;\, 0.4)$ | $(0.4;\, 1.66)$ | $(1.66;\, 2.5)$ | $(2.5;\, +\infty)$ |
|---|---|---|---|---|
| Dấu $y'$ | $-$ | $-$ | $+$ | $-$ |
| $y$ | giảm | giảm | tăng | giảm |

7. **Giá trị cực trị:**
   - Tại $x = \frac{83}{50}$: $-5x + 2 = -\frac{83}{10} + \frac{20}{10} = -\frac{63}{10} = -6.3$; $2x - 5 = \frac{166}{50} - \frac{250}{50} = -\frac{84}{50} = -1.68$.

$$
y_{CT} = (-6.3)^3 \cdot (-1.68)^2 = (-250.047) \cdot 2.8224 \approx -705.73
$$

   - Tại $x = \frac{5}{2}$: $2x - 5 = 0$ nên $y_{CĐ} = 0$.

![Đồ thị y = (-5x + 2)^3 (2x - 5)^2](../hinh/b04-tu-luan-304.png)

*Nhìn vào đâu: đồ thị đi xuống từ trái, "khựng lại" nằm ngang ở $x = 0.4$ (chấm xám, không phải cực trị) rồi tiếp tục xuống tới đáy sâu $(1.66;\, -705.73)$, lên lại đến đỉnh $(2.5;\, 0)$ rồi giảm mãi.*

**Lỗi dễ mắc:**
- Quên nhân $-5$ khi đạo hàm $(-5x + 2)^3$, hoặc quên nhân 2 khi đạo hàm $(2x - 5)^2$.
- Kết luận $x = 0.4$ là cực trị chỉ vì $y'(0.4) = 0$.
- Khai triển cả đa thức bậc 5 thay vì đặt nhân tử chung (mất thời gian, dễ sai).
- Tính sai dấu $(-6.3)^3$: lũy thừa lẻ của số âm là số âm.
:::
::::

:::: cau Câu 314 · Đề thi thật 29/11/2026 — mã 26724 tự luận câu 1; đề thi 12/12/2026 — mã 26723 tự luận câu 1 · ⭐ ĐỀ THẬT
Xác định khoảng tăng, giảm và tìm cực trị của hàm số: $y = (2x - 1)^2(1 - 3x)^3$

::: giai
**Kết quả** (khớp đáp án tham khảo của trung tâm luyện thi): hàm **giảm** trên $\left(-\infty;\, \frac{13}{30}\right)$ và $\left(\frac{1}{2};\, +\infty\right)$, **tăng** trên $\left(\frac{13}{30};\, \frac{1}{2}\right)$. Cực tiểu tại $x = \frac{13}{30}$, $y_{CT} = -\frac{3}{6250} = -0.00048$; cực đại tại $x = \frac{1}{2}$, $y_{CĐ} = 0$; $x = \frac{1}{3}$ không phải cực trị.

Câu này ra **hai lần** (ngày 29/11 và 12/12), cần thuộc cách làm.

**Cách giải từng bước:**
1. **Tập xác định:** $D = \mathbb{R}$.
2. **Đạo hàm từng thừa số:**
   - $\left[(2x - 1)^2\right]' = 2(2x - 1) \cdot 2 = 4(2x - 1)$.
   - $\left[(1 - 3x)^3\right]' = 3(1 - 3x)^2 \cdot (-3) = -9(1 - 3x)^2$.
3. **Quy tắc tích:** $y' = 4(2x - 1)(1 - 3x)^3 + (2x - 1)^2 \cdot \left(-9(1 - 3x)^2\right)$.
4. **Nhân tử chung** $(2x - 1)(1 - 3x)^2$:

$$
\begin{aligned}
y' &= (2x - 1)(1 - 3x)^2\,\big[4(1 - 3x) - 9(2x - 1)\big] \\
&= (2x - 1)(1 - 3x)^2\,(4 - 12x - 18x + 9) \\
&= (2x - 1)(1 - 3x)^2(13 - 30x)
\end{aligned}
$$

5. **Nghiệm:** $x = \frac{1}{2}$; $x = \frac{1}{3}$ (mũ 2); $x = \frac{13}{30}$. So sánh bằng cách đưa về mẫu 30: $\frac{1}{3} = \frac{10}{30}$, $\frac{13}{30}$, $\frac{1}{2} = \frac{15}{30}$. Thứ tự $\frac{1}{3} < \frac{13}{30} < \frac{1}{2}$.
6. **Xét dấu:** bỏ $(1 - 3x)^2 \geq 0$; xét $(2x - 1)(13 - 30x)$:
   - $x < \frac{13}{30}$ (thử $x = 0$): $(-1)(13) < 0$, $y' < 0$. Qua $x = \frac{1}{3}$ không đổi dấu.
   - $\frac{13}{30} < x < \frac{1}{2}$ (thử $x = 0.45$): $(-0.1)(-0.5) = 0.05 > 0$, $y' > 0$.
   - $x > \frac{1}{2}$ (thử $x = 1$): $(1)(-17) < 0$, $y' < 0$.

| $x$ | $\left(-\infty;\, \frac{1}{3}\right)$ | $\left(\frac{1}{3};\, \frac{13}{30}\right)$ | $\left(\frac{13}{30};\, \frac{1}{2}\right)$ | $\left(\frac{1}{2};\, +\infty\right)$ |
|---|---|---|---|---|
| Dấu $y'$ | $-$ | $-$ | $+$ | $-$ |
| $y$ | giảm | giảm | tăng | giảm |

7. **Giá trị cực trị:**
   - Tại $x = \frac{13}{30}$: $2x - 1 = \frac{26}{30} - \frac{30}{30} = -\frac{4}{30} = -\frac{2}{15}$; $1 - 3x = \frac{30}{30} - \frac{39}{30} = -\frac{9}{30} = -\frac{3}{10}$.

$$
y_{CT} = \left(-\frac{2}{15}\right)^2 \cdot \left(-\frac{3}{10}\right)^3 = \frac{4}{225} \cdot \left(-\frac{27}{1000}\right) = -\frac{108}{225000} = -\frac{3}{6250} = -0.00048
$$

   - Tại $x = \frac{1}{2}$: $2x - 1 = 0$ nên $y_{CĐ} = 0$.

![Đồ thị y = (2x - 1)^2 (1 - 3x)^3, trục tung phóng to](../hinh/b04-tu-luan-314.png)

*Nhìn vào đâu: giá trị $y$ rất nhỏ nên trục tung được nhân 10 000 lần. Đáy tại $x = \frac{13}{30}$ có $y \times 10\,000 = -4.8$, tức $y = -0.00048$. Đỉnh tại $x = \frac{1}{2}$ chạm đúng 0. Chấm xám $x = \frac{1}{3}$ chỉ là chỗ nằm ngang, đồ thị vẫn đi xuống.*

**Lỗi dễ mắc:**
- Quên hệ số $-3$ khi đạo hàm $(1 - 3x)^3$ (đây là lỗi phổ biến nhất của câu này).
- Coi $x = \frac{1}{3}$ là cực trị.
- Sai thứ tự ba nghiệm khi lập bảng: luôn quy đồng để so sánh.
- Rút gọn $\frac{108}{225000}$: chia cả tử và mẫu cho 36 được $\frac{3}{6250}$.
:::
::::

:::: cau Câu 317 · Đề thi thật 29/11/2026 — mã 26725 tự luận câu 1 · ⭐ ĐỀ THẬT
Xác định khoảng tăng, giảm và tìm cực trị của hàm số: $y = (1 - 2x)^2(1 + 3x)^3$

::: giai
**Kết quả** (khớp đáp án tham khảo của trung tâm luyện thi): hàm **tăng** trên $\left(-\infty;\, \frac{1}{6}\right)$ và $\left(\frac{1}{2};\, +\infty\right)$, **giảm** trên $\left(\frac{1}{6};\, \frac{1}{2}\right)$. Cực đại tại $x = \frac{1}{6}$, $y_{CĐ} = \frac{3}{2}$; cực tiểu tại $x = \frac{1}{2}$, $y_{CT} = 0$; $x = -\frac{1}{3}$ không phải cực trị.

**Cách giải từng bước:**
1. **Tập xác định:** $D = \mathbb{R}$.
2. **Đạo hàm từng thừa số:**
   - $\left[(1 - 2x)^2\right]' = 2(1 - 2x) \cdot (-2) = -4(1 - 2x)$.
   - $\left[(1 + 3x)^3\right]' = 3(1 + 3x)^2 \cdot 3 = 9(1 + 3x)^2$.
3. **Quy tắc tích:** $y' = -4(1 - 2x)(1 + 3x)^3 + (1 - 2x)^2 \cdot 9(1 + 3x)^2$.
4. **Nhân tử chung** $(1 - 2x)(1 + 3x)^2$:

$$
\begin{aligned}
y' &= (1 - 2x)(1 + 3x)^2\,\big[-4(1 + 3x) + 9(1 - 2x)\big] \\
&= (1 - 2x)(1 + 3x)^2\,(-4 - 12x + 9 - 18x) \\
&= (1 - 2x)(1 + 3x)^2(5 - 30x)
\end{aligned}
$$

5. **Nghiệm:** $x = \frac{1}{2}$; $x = -\frac{1}{3}$ (mũ 2); $5 - 30x = 0 \Rightarrow x = \frac{5}{30} = \frac{1}{6}$. Thứ tự $-\frac{1}{3} < \frac{1}{6} < \frac{1}{2}$.
6. **Xét dấu:** bỏ $(1 + 3x)^2$; xét $(1 - 2x)(5 - 30x)$:
   - $x < \frac{1}{6}$ (thử $x = 0$): $(1)(5) = 5 > 0$, $y' > 0$. Qua $x = -\frac{1}{3}$ không đổi dấu.
   - $\frac{1}{6} < x < \frac{1}{2}$ (thử $x = 0.3$): $(0.4)(-4) = -1.6 < 0$, $y' < 0$.
   - $x > \frac{1}{2}$ (thử $x = 1$): $(-1)(-25) = 25 > 0$, $y' > 0$.

| $x$ | $\left(-\infty;\, -\frac{1}{3}\right)$ | $\left(-\frac{1}{3};\, \frac{1}{6}\right)$ | $\left(\frac{1}{6};\, \frac{1}{2}\right)$ | $\left(\frac{1}{2};\, +\infty\right)$ |
|---|---|---|---|---|
| Dấu $y'$ | $+$ | $+$ | $-$ | $+$ |
| $y$ | tăng | tăng | giảm | tăng |

7. **Giá trị cực trị:**
   - Tại $x = \frac{1}{6}$: $1 - 2x = 1 - \frac{1}{3} = \frac{2}{3}$; $1 + 3x = 1 + \frac{1}{2} = \frac{3}{2}$.

$$
y_{CĐ} = \left(\frac{2}{3}\right)^2 \cdot \left(\frac{3}{2}\right)^3 = \frac{4}{9} \cdot \frac{27}{8} = \frac{108}{72} = \frac{3}{2}
$$

   - Tại $x = \frac{1}{2}$: $1 - 2x = 0$ nên $y_{CT} = 0$.

![Đồ thị y = (1 - 2x)^2 (1 + 3x)^3](../hinh/b04-tu-luan-317.png)

*Nhìn vào đâu: so với câu 304 và 314, đồ thị này "lật ngược": đi lên trước (qua chỗ nằm ngang $x = -\frac{1}{3}$), đạt đỉnh $\left(\frac{1}{6};\, \frac{3}{2}\right)$, xuống đáy $\left(\frac{1}{2};\, 0\right)$ rồi lên mãi.*

**Lỗi dễ mắc:**
- Quên hệ số $-2$ khi đạo hàm $(1 - 2x)^2$.
- Chép thứ tự cực đại, cực tiểu theo mã đề khác: ở mã này hệ số của $x^5$ dương ($(-2)^2 \cdot 3^3 = 108 > 0$) nên đồ thị đi lên ở cuối, thứ tự ngược với câu 304, 314.
:::
::::

### Lỗi hay gặp

- Đếm cả nghiệm bội chẵn của $y'$ là cực trị: nhân tử mũ chẵn không làm $y'$ đổi dấu nên **không** cho cực trị.
- Đạo hàm tích hai lũy thừa mà không đặt nhân tử chung (lũy thừa giảm một bậc), dẫn tới khó xét dấu.
- Quên rằng $e^{x+1} \gt 0$ không ảnh hưởng dấu; hoặc xét dấu sai khi có nhân tử hệ số âm như $(1 - 3x)$.

::: luyen Luyện thêm dạng 4.2.b (bài biên soạn)
**Câu L-4.2.b.1.** Hàm $y = (x - 1)^4(x + 3)^3$ có bao nhiêu điểm cực trị tương đối?

- A. $3$
- B. $1$
- C. $0$
- D. $2$

**Đáp án:** D.

1. $y' = 4(x - 1)^3(x + 3)^3 + 3(x - 1)^4(x + 3)^2 = (x - 1)^3(x + 3)^2\left[4(x + 3) + 3(x - 1)\right]$.
2. Ngoặc vuông: $4x + 12 + 3x - 3 = 7x + 9$. Vậy $y' = (x - 1)^3(x + 3)^2(7x + 9)$, nghiệm $x = 1$, $x = -3$, $x = -\frac{9}{7}$.
3. $(x + 3)^2$ mũ chẵn nên $y'$ không đổi dấu tại $x = -3$; $y'$ đổi dấu tại $x = 1$ và $x = -\frac{9}{7}$ (mũ lẻ). Có 2 cực trị.

Nhiễu: A đếm cả $x = -3$ (bội chẵn).

**Câu L-4.2.b.2.** Hàm $y = f(x)$ có đạo hàm $y' = (x + 1)^2(x - 2)^3(x - 4)e^{x}$. Số điểm cực đại tương đối là:

- A. $0$
- B. $1$
- C. $2$
- D. $3$

**Đáp án:** B.

1. $e^x \gt 0$, $(x + 1)^2 \ge 0$ không làm đổi dấu. Dấu $y'$ là dấu của $(x - 2)^3(x - 4)$.
2. Khi $x \lt 2$: $(-)(-) = +$; khi $2 \lt x \lt 4$: $(+)(-) = -$; khi $x \gt 4$: $(+)(+) = +$.
3. Tại $x = 2$: $+$ sang $-$, cực đại; tại $x = 4$: $-$ sang $+$, cực tiểu. Có 1 cực đại.

Nhiễu: C đếm cả $x = -1$ (bội chẵn, không đổi dấu) là cực đại; D đếm mọi nghiệm của $y'$.
:::

## Dạng 4.3. Tính lõm và điểm uốn

::: kien_thuc
**Đạo hàm cấp hai** $f''(x)$ là đạo hàm của $f'(x)$ (Bài 2). Ví dụ $f(x) = x^3$: $f'(x) = 3x^2$, $f''(x) = 6x$.

**Tính lõm** cho biết đồ thị cong theo hướng nào:

- **Bề lõm hướng lên** (hình cái chén, "hứng nước"): độ dốc tiếp tuyến **tăng dần** khi đi từ trái sang phải, đồ thị nằm **trên** các tiếp tuyến. Xảy ra khi $f''(x) > 0$.
- **Bề lõm hướng xuống** (hình mái vòm, "đổ nước"): độ dốc **giảm dần**, đồ thị nằm **dưới** tiếp tuyến. Xảy ra khi $f''(x) < 0$.
- Chú ý: lõm lên **không** có nghĩa là hàm tăng. Ví dụ $f(x) = x^2$ lõm lên ở mọi nơi nhưng giảm khi $x < 0$. Dấu $f'$ quyết định tăng/giảm; dấu $f''$ quyết định lõm.

**Điểm uốn** là điểm $(c;\, f(c))$ trên đồ thị mà tại đó hàm **liên tục** và **bề lõm đổi hướng** (từ lên sang xuống hoặc ngược lại).

- Tìm ứng viên: chỗ $f''(c) = 0$ hoặc $f''(c)$ không tồn tại.
- Kiểm tra: $f''$ **đổi dấu** qua $c$ thì mới là điểm uốn.
- $f''(c) = 0$ **chưa đủ**: ví dụ $f(x) = x^4$ có $f''(x) = 12x^2$, $f''(0) = 0$ nhưng $f'' \geq 0$ hai bên, không đổi dấu, nên không có điểm uốn.
- Điểm uốn ghi **đủ tọa độ** $(c;\, f(c))$; khoảng lõm ghi theo $x$.

**Ôn lũy thừa mũ phân số** (cho Ví dụ 5b): $x^{1/3} = \sqrt[3]{x}$; quy tắc $(x^n)' = nx^{n-1}$ vẫn đúng khi $n$ là phân số: $\left(x^{1/3}\right)' = \frac{1}{3}x^{\frac{1}{3} - 1} = \frac{1}{3}x^{-2/3}$. Mũ âm nghĩa là nghịch đảo: $x^{-5/3} = \dfrac{1}{x^{5/3}}$, không xác định tại $x = 0$.
:::

![Lõm lên và lõm xuống, độ dốc tiếp tuyến](../hinh/b04-lom-tiep-tuyen.png)

*Nhìn vào đâu: hình trái, ba tiếp tuyến (nét đứt) có độ dốc tăng dần $-2.4$, $0$, $2.4$; đường cong nằm trên chúng: lõm lên. Hình phải, độ dốc giảm dần $2.4$, $0$, $-2.4$; đường cong nằm dưới: lõm xuống.*

::: cong_thuc

$$
f''(x) > 0 \ \text{trên } (a;\, b) \Rightarrow \text{bề lõm hướng lên}, \qquad f''(x) < 0 \ \text{trên } (a;\, b) \Rightarrow \text{bề lõm hướng xuống}
$$

$$
(c;\, f(c)) \ \text{là điểm uốn} \Leftrightarrow f \ \text{liên tục tại } c \ \text{và} \ f'' \ \text{đổi dấu khi } x \ \text{đi qua } c
$$

Tam thức bậc hai $A(x - x_1)(x - x_2)$ với $A > 0$, $x_1 < x_2$: **dương ngoài** hai nghiệm, **âm giữa** hai nghiệm.
:::

::: nhan_dien
- **Từ khóa:** "bề lõm hướng lên/xuống", "khoảng lõm", "điểm uốn", "$f''(x)$ dương/âm"; câu cho đồ thị hỏi khoảng $f'' > 0$.
- **Các bước (có công thức):**
  1. Tính $f'(x)$ rồi $f''(x)$.
  2. Phân tích $f''$ thành nhân tử, tìm chỗ $f'' = 0$ hoặc không tồn tại.
  3. Thử số trên từng khoảng để lấy dấu $f''$.
  4. Kết luận khoảng lõm; điểm uốn ở chỗ $f''$ đổi dấu, tính $f(c)$.
- **Các bước (đọc đồ thị):** tìm chỗ đường cong đổi từ "chén" sang "mái vòm"; giữa các chỗ đó, phần hình chén là $f'' > 0$.
- **Câu lý thuyết:** lõm xuống $\Leftrightarrow f'' < 0$; đừng chọn phương án nói về $f'$.
:::

::: vi_du
**Ví dụ 1.** $f(x) = x^3$: $f''(x) = 6x$. Âm khi $x < 0$ (lõm xuống), dương khi $x > 0$ (lõm lên). Đổi dấu tại 0, $f(0) = 0$: điểm uốn $(0;\, 0)$.

**Ví dụ 2.** $f(x) = x^3 - 6x^2 + 1$.

- $f'(x) = 3x^2 - 12x$; $f''(x) = 6x - 12$.
- $f''(x) = 0 \Rightarrow 6x = 12 \Rightarrow x = 2$.
- $f''(0) = -12 < 0$: lõm xuống trên $(-\infty;\, 2)$. $f''(3) = 6 > 0$: lõm lên trên $(2;\, +\infty)$.
- $f(2) = 8 - 24 + 1 = -15$. Điểm uốn $(2;\, -15)$.

**Ví dụ 3 (không có điểm uốn).** $f(x) = x^4$: $f''(x) = 12x^2 \geq 0$, bằng 0 tại $x = 0$ nhưng không đổi dấu. Đồ thị lõm lên ở mọi nơi, **không có** điểm uốn.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 4.3 (8 câu)

:::: cau Câu 138 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Cho hàm số $y = f(x)$ có đạo hàm cấp hai $f''(x)$ trên khoảng $(c,\, d)$. Đồ thị hàm số $y = f(x)$ có bề lõm hướng xuống trên khoảng $(c,\, d)$ khi:

::: pa
- A. $f''(x) > 0$ với mọi $x \in (c,\, d)$
- B. $f''(x) < 0$ với mọi $x \in (c,\, d)$
- C. $f'(x) < 0$ với mọi $x \in (c,\, d)$
- D. $f'(x) > 0$ với mọi $x \in (c,\, d)$
:::

::: giai
**Đáp án: B** (đáp án hệ thống).

**Cách giải từng bước:**
1. Bề lõm do dấu của **đạo hàm cấp hai** quyết định.
2. $f'' < 0$: độ dốc $f'$ giảm dần, đồ thị cong như mái vòm, **lõm xuống**.

**Vì sao các phương án khác sai:**
- A. $f'' > 0$ là lõm **lên**.
- C. $f' < 0$ chỉ nói hàm **giảm**, không nói gì về lõm (ví dụ $f(x) = -x$ giảm nhưng là đường thẳng, không lõm; $f(x) = e^{-x}$ giảm nhưng lõm lên).
- D. $f' > 0$ chỉ nói hàm **tăng**.

**Lỗi dễ mắc:** lẫn $f'$ với $f''$; nhầm "lõm xuống" thành $f'' > 0$. Mẹo: lõm lên giống chữ U, như $x^2$ có $f'' = 2 > 0$.
:::
::::

:::: cau Câu 186 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Cho hàm số $y = f(x)$ có đạo hàm cấp hai $f''(x)$ trên khoảng $(c,\, d)$. Đồ thị hàm số $y = f(x)$ có bề lõm hướng xuống trên khoảng $(c,\, d)$ khi:

::: pa
- A. $f''(x) > 0$ với mọi $x \in (c,\, d)$
- B. $f''(x) < 0$ với mọi $x \in (c,\, d)$
- C. $f'(x) < 0$ với mọi $x \in (c,\, d)$
- D. $f'(x) > 0$ với mọi $x \in (c,\, d)$
:::

::: giai
**Đáp án: B** (đáp án hệ thống). Đề giống hệt câu 138.

**Cách giải từng bước:**
1. Định lý về tính lõm: $f'' < 0$ trên khoảng thì đồ thị lõm xuống trên khoảng đó.
2. Chọn B.

**Vì sao các phương án khác sai:**
- A. Điều kiện lõm lên.
- C, D. Điều kiện giảm, tăng (dấu $f'$), không phải điều kiện lõm.

**Lỗi dễ mắc:** dùng dấu $f'$ thay cho $f''$.
:::
::::

:::: cau Câu 35 · Ví dụ 4, Bài 4 · 📖 Ví dụ bài giảng
Tìm các khoảng lõm của hàm: $f(x) = 2x^6 - 5x^4 + 7x - 3$

::: giai
**Kết quả:** bề lõm **hướng lên** khi $x < -1$ hoặc $x > 1$; bề lõm **hướng xuống** khi $-1 < x < 0$ hoặc $0 < x < 1$.

**Cách giải từng bước:**
1. **Tập xác định:** $D = \mathbb{R}$.
2. **Đạo hàm cấp một:** $(2x^6)' = 12x^5$; $(-5x^4)' = -20x^3$; $(7x)' = 7$; $(-3)' = 0$. Vậy $f'(x) = 12x^5 - 20x^3 + 7$.
3. **Đạo hàm cấp hai:** $(12x^5)' = 60x^4$; $(-20x^3)' = -60x^2$; $(7)' = 0$. Vậy

$$
f''(x) = 60x^4 - 60x^2 = 60x^2(x^2 - 1) = 60x^2(x - 1)(x + 1)
$$

4. **Điểm chia:** $f''(x) = 0$ khi $x = 0$, $x = 1$, $x = -1$. Bốn khoảng: $(-\infty;\, -1)$, $(-1;\, 0)$, $(0;\, 1)$, $(1;\, +\infty)$.
5. **Thay số lấy dấu:**
   - $f''(-2) = 60 \cdot 4 \cdot (4 - 1) = 720 > 0$.
   - $f''\left(-\frac{1}{2}\right) = 60 \cdot \frac{1}{4} \cdot \left(\frac{1}{4} - 1\right) = 15 \cdot \left(-\frac{3}{4}\right) = -\frac{45}{4} < 0$.
   - $f''\left(\frac{1}{2}\right) = -\frac{45}{4} < 0$ (giống trên vì $f''$ chỉ có $x^2$, $x^4$).
   - $f''(5) = 60 \cdot 25 \cdot (25 - 1) = 36{,}000 > 0$.

| Khoảng | $(-\infty;\, -1)$ | $(-1;\, 0)$ | $(0;\, 1)$ | $(1;\, +\infty)$ |
|---|---|---|---|---|
| Dấu $f''$ | $+$ | $-$ | $-$ | $+$ |
| Bề lõm | lên | xuống | xuống | lên |

6. Kết luận như trên. (Thêm: $f''$ đổi dấu tại $x = \pm 1$ nên có hai điểm uốn; tại $x = 0$ không đổi dấu, không phải điểm uốn.)

![f(x) = 2x^6 - 5x^4 + 7x - 3 và f''(x)](../hinh/b04-vd4-lom.png)

*Nhìn vào đâu: hình phải là đồ thị $f''$; vùng tô xanh (trên trục) ứng với đoạn xanh "hình chén" ở hình trái, vùng tô cam (dưới trục) ứng với đoạn cam "mái vòm". Tại $x = 0$, $f''$ chạm trục rồi quay xuống lại, không đổi dấu.*

**Lỗi dễ mắc:** xét dấu $f'$ thay vì $f''$; quên nghiệm $x = 0$ của $60x^2$; quên rằng $(7x)'' = 0$.
:::
::::

:::: cau Câu 141 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Các khoảng mà đồ thị của hàm $f(x) = 3x^4 - 8x^3 + 6x^2 - 5x + 1$ có bề lõm hướng lên là:

::: pa
- A. $\left(\frac{1}{3};\, 2\right)$
- B. $\left(\frac{1}{3};\, 1\right)$
- C. $\left(-\infty;\, \frac{7}{12}\right)$ và $\left(\frac{2}{3},\, +\infty\right)$
- D. $\left(-\infty;\, \frac{1}{3}\right)$ và $(1,\, +\infty)$
:::

::: giai
**Đáp án: D** (đáp án hệ thống).

**Cách giải từng bước:**
1. $f'(x) = 12x^3 - 24x^2 + 12x - 5$.
2. $f''(x) = 36x^2 - 48x + 12 = 12(3x^2 - 4x + 1)$.
3. Phân tích $3x^2 - 4x + 1 = (3x - 1)(x - 1)$. (Kiểm tra: $3x \cdot x = 3x^2$; $3x \cdot (-1) + (-1) \cdot x = -4x$; $(-1)(-1) = 1$.) Vậy $f''(x) = 12(3x - 1)(x - 1)$.
4. $f''(x) = 0 \Leftrightarrow x = \frac{1}{3}$ hoặc $x = 1$.
5. Thử dấu:
   - $f''(0) = 12 \cdot (-1) \cdot (-1) = 12 > 0$.
   - $f''(0.5) = 12 \cdot (0.5) \cdot (-0.5) = -3 < 0$.
   - $f''(2) = 12 \cdot 5 \cdot 1 = 60 > 0$.
6. Lõm lên trên $\left(-\infty;\, \frac{1}{3}\right)$ và $(1;\, +\infty)$; lõm xuống trên $\left(\frac{1}{3};\, 1\right)$.

![f(x) = 3x^4 - 8x^3 + 6x^2 - 5x + 1](../hinh/b04-lom-141.png)

*Nhìn vào đâu: đoạn cam ở giữa (từ $x = \frac{1}{3}$ đến $x = 1$) cong như mái vòm; hai đoạn xanh hai bên cong như chén. Hai chấm đen là hai điểm uốn.*

**Vì sao các phương án khác sai:**
- A. $\left(\frac{1}{3};\, 2\right)$: chứa đoạn $\left(\frac{1}{3};\, 1\right)$ lõm xuống.
- B. $\left(\frac{1}{3};\, 1\right)$: đây đúng là khoảng **lõm xuống** (bẫy lấy ngược dấu).
- C. $\frac{7}{12}$ và $\frac{2}{3}$ không phải nghiệm của $f''$: $f''\left(\frac{2}{3}\right) = 12 \cdot 1 \cdot \left(-\frac{1}{3}\right) = -4 \neq 0$. Kết quả của việc tính $f''$ sai.

**Lỗi dễ mắc:** đạo hàm $6x^2$ hai lần ra $6$ thay vì $12$; lấy khoảng giữa hai nghiệm làm khoảng lõm lên.
:::
::::

:::: cau Câu 187 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Các khoảng mà đồ thị của hàm $f(x) = 3x^4 - 8x^3 + 6x^2 - 5x + 1$ có bề lõm hướng lên là

::: pa
- A. $\left(\frac{1}{3};\, 2\right)$
- B. $\left(\frac{1}{3};\, 1\right)$
- C. $\left(-\infty;\, \frac{7}{12}\right)$ và $\left(\frac{2}{3};\, +\infty\right)$
- D. $\left(-\infty;\, \frac{1}{3}\right)$ và $(1;\, +\infty)$
:::

::: giai
**Đáp án: D** (đáp án hệ thống). Đề giống hệt câu 141.

**Cách giải từng bước:**
1. $f'(x) = 12x^3 - 24x^2 + 12x - 5$.
2. $f''(x) = 36x^2 - 48x + 12 = 12(3x - 1)(x - 1)$.
3. Hệ số $x^2$ của $f''$ là $36 > 0$: $f'' > 0$ **ngoài** hai nghiệm $\frac{1}{3}$ và $1$, tức $x < \frac{1}{3}$ hoặc $x > 1$.
4. Lõm lên trên $\left(-\infty;\, \frac{1}{3}\right)$ và $(1;\, +\infty)$.

**Vì sao các phương án khác sai:**
- A. Chứa phần lõm xuống $\left(\frac{1}{3};\, 1\right)$.
- B. Là khoảng lõm xuống.
- C. Dùng nghiệm sai ($\frac{7}{12}$, $\frac{2}{3}$ không làm $f'' = 0$).

**Lỗi dễ mắc:** giải sai bất phương trình bậc hai, lấy nhầm khoảng giữa hai nghiệm.
:::
::::

:::: cau Câu 36 · Ví dụ 5, Bài 4 · 📖 Ví dụ bài giảng
Trong mỗi trường hợp, hãy tìm tất cả các điểm uốn của hàm số.

- a) $f(x) = 3x^5 - 5x^4 - 1$
- b) $g(x) = x^{1/3}$

::: giai
**Kết quả:** a) một điểm uốn $(1;\, -3)$. b) một điểm uốn $(0;\, 0)$.

**Cách giải ý a:**
1. Tập xác định $D = \mathbb{R}$.
2. $f'(x) = 15x^4 - 20x^3$; $f''(x) = 60x^3 - 60x^2 = 60x^2(x - 1)$.
3. $f''$ liên tục trên $\mathbb{R}$, $f''(x) = 0$ tại $x = 0$ và $x = 1$. Ba khoảng: $(-\infty;\, 0)$, $(0;\, 1)$, $(1;\, +\infty)$.
4. Thay số:
   - $f''(-1) = 60 \cdot 1 \cdot (-2) = -120 < 0$.
   - $f''(0.5) = 60 \cdot 0.25 \cdot (-0.5) = -7.5 < 0$.
   - $f''(2) = 60 \cdot 4 \cdot 1 = 240 > 0$.
5. $f''$ **không đổi dấu** qua $x = 0$ (âm cả hai bên), chỉ đổi dấu qua $x = 1$.
6. Tọa độ: $f(1) = 3 - 5 - 1 = -3$. Điểm uốn duy nhất $(1;\, -3)$.

**Cách giải ý b:**
1. Tập xác định $D = \mathbb{R}$ (căn bậc ba lấy được cả số âm).
2. $g'(x) = \frac{1}{3}x^{-2/3}$.
3. $g''(x) = \frac{1}{3} \cdot \left(-\frac{2}{3}\right)x^{-\frac{2}{3} - 1} = -\frac{2}{9}x^{-5/3} = -\dfrac{2}{9\left(\sqrt[3]{x}\right)^5}$.
4. $g''(x)$ không bao giờ bằng 0 (tử là $-2$), nhưng **không tồn tại** tại $x = 0$ (mẫu bằng 0). Hai khoảng: $(-\infty;\, 0)$, $(0;\, +\infty)$.
5. Thay số:
   - $g''(-1) = -\dfrac{2}{9 \cdot (-1)^5} = -\dfrac{2}{-9} = \dfrac{2}{9} > 0$ (lõm lên khi $x < 0$).
   - $g''(1) = -\dfrac{2}{9} < 0$ (lõm xuống khi $x > 0$).
6. $g(0) = 0$, $g$ liên tục tại 0, bề lõm đổi hướng: điểm uốn $(0;\, 0)$.

![Ví dụ 5: điểm uốn của f và g](../hinh/b04-vd5-diem-uon.png)

*Nhìn vào đâu: hình a, tại $(0;\, -1)$ đồ thị nằm ngang nhưng vẫn cong như mái vòm cả hai bên (màu cam liền), chỉ đổi sang hình chén (xanh) tại $(1;\, -3)$. Hình b, đồ thị dựng đứng tại gốc tọa độ và đổi từ chén (xanh) sang mái vòm (cam): điểm uốn ở đúng chỗ $g''$ không tồn tại.*

::: chu_y
Slide bài giảng ghi $g''(-1) = -\frac{2}{9} < 0$ và $g''(1) = \frac{1}{3} > 0$: in nhầm. Đúng là $g''(-1) = \frac{2}{9} > 0$ và $g''(1) = -\frac{2}{9} < 0$. Kết luận điểm uốn $(0;\, 0)$ không đổi.
:::

**Lỗi dễ mắc:** ý a coi $x = 0$ là điểm uốn vì $f''(0) = 0$; ý b bỏ sót $x = 0$ vì $g''$ không bằng 0 ở đâu cả; ghi điểm uốn chỉ bằng $x$ mà không ghi tung độ.
:::
::::

:::: cau Câu 140 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Đồ thị của hàm $f(x) = 2x^4 - 8x^3 + 12x^2 - 7x + 5$ có bao nhiêu điểm uốn?

::: pa
- A. 3
- B. 0
- C. 2
- D. 1
:::

::: giai
**Đáp án: B** (đáp án hệ thống).

**Cách giải từng bước:**
1. $f'(x) = 8x^3 - 24x^2 + 24x - 7$.
2. $f''(x) = 24x^2 - 48x + 24 = 24(x^2 - 2x + 1) = 24(x - 1)^2$ (hằng đẳng thức $(a - b)^2 = a^2 - 2ab + b^2$).
3. $f''(x) = 0$ chỉ tại $x = 1$ (nghiệm kép, mũ 2).
4. $(x - 1)^2 \geq 0$ với mọi $x$: $f''(0) = 24 > 0$, $f''(2) = 24 > 0$. $f''$ **không đổi dấu** qua $x = 1$.
5. Không có chỗ nào $f''$ đổi dấu: **0 điểm uốn**. Đồ thị lõm lên ở mọi nơi.

![f(x) và f''(x) = 24(x - 1)^2](../hinh/b04-khong-diem-uon-140.png)

*Nhìn vào đâu: đồ thị $f''$ (hình phải) chạm trục hoành tại $x = 1$ nhưng nằm hoàn toàn phía trên, không cắt qua. Vì vậy $f$ (hình trái) luôn hình chén, không có chỗ đổi hướng cong.*

**Vì sao các phương án khác sai:**
- A. 3: không có cách tính đúng nào cho 3 nghiệm của $f''$ ($f''$ chỉ bậc hai).
- C. 2: tưởng $f'' = 0$ có hai nghiệm phân biệt (thực ra là nghiệm kép).
- D. 1: thấy $f''(1) = 0$ liền kết luận có điểm uốn, không kiểm tra đổi dấu.

**Lỗi dễ mắc:** đồng nhất "$f'' = 0$" với "điểm uốn". Luôn kiểm tra đổi dấu.
:::
::::

:::: cau Câu 150 · Hệ thống — LTTN Bài 5 · 🖥️ Hệ thống
Cho hàm $f(x)$ có đồ thị như hình vẽ dưới đây (các điểm đánh dấu tại $x = -4$, $-2$, $1$, $2$). Các khoảng mà $f''(x)$ có giá trị dương là

![Đồ thị f(x) với các điểm đánh dấu tại x = -4, -2, 1, 2 (ảnh gốc từ đề hệ thống)](../../tai-lieu/hinh/bai4-cau5-tinh-loi-f2.png)

::: pa
- A. $(-\infty,\, -4) \cup (-2,\, 1)$
- B. $(-\infty,\, -2) \cup (0,\, +\infty)$
- C. $(-4,\, -2) \cup (1,\, +\infty)$
- D. $(-4,\, 1)$
:::

::: giai
**Đáp án: C** (đáp án hệ thống).

**Cách giải từng bước:**
1. $f''(x) > 0$ đúng ở những đoạn đồ thị **lõm lên** (hình chén). Ký hiệu $\cup$ đọc là "hợp", nghĩa là gộp hai khoảng.
2. Đọc đồ thị từ trái sang phải:
   - Trước $x = -4$: đồ thị đi lên nhưng cong như mái vòm (độ dốc giảm dần): lõm xuống.
   - Từ $-4$ đến $-2$: đồ thị gần như nằm ngang tại $-4$ rồi dốc lên dần (độ dốc tăng): lõm lên.
   - Từ $-2$ đến $1$: đi qua đỉnh tại $x = 0$, cong như mái vòm: lõm xuống.
   - Sau $1$: đi xuống đến đáy tại $x = 2$ rồi lên, cong như chén: lõm lên.
3. Các điểm $x = -4$, $-2$, $1$ là **điểm uốn** (bề lõm đổi hướng). Điểm $x = 2$ là **cực tiểu**, không phải điểm uốn (hai bên đều lõm lên).
4. $f'' > 0$ trên $(-4,\, -2) \cup (1,\, +\infty)$.

**Vì sao các phương án khác sai:**
- A. $(-\infty,\, -4) \cup (-2,\, 1)$: đây là các khoảng **lõm xuống** ($f'' < 0$), lấy ngược.
- B. $(-\infty,\, -2) \cup (0,\, +\infty)$: dùng nhầm điểm $x = 0$ (là cực đại, liên quan tới $f'$, không phải điểm uốn); cũng gộp sai đoạn lõm xuống trước $-4$.
- D. $(-4,\, 1)$: chứa đoạn $(-2,\, 1)$ có đỉnh, lõm xuống.

**Lỗi dễ mắc:** nhầm "đồ thị đi lên" với "lõm lên". Đi lên là $f' > 0$; lõm lên là $f'' > 0$. Đoạn trước $x = -4$ đi lên nhưng lõm xuống.
:::
::::

### Lỗi hay gặp

- Dùng dấu $f'$ để xét tính lõm: phải dùng $f''$ ($f'' \gt 0$ lõm lên, $f'' \lt 0$ lõm xuống).
- Coi mọi nghiệm của $f'' = 0$ là điểm uốn: cần $f''$ **đổi dấu**; nghiệm kép như $12(x - 1)^2$ không đổi dấu nên không phải điểm uốn.
- Đạo hàm hai lần sai hệ số; đặt nhân tử chung (như 12) trước khi xét dấu cho gọn.

::: luyen Luyện thêm dạng 4.3 (bài biên soạn)
**Câu L-4.3.1.** Đồ thị $f(x) = x^4 - 6x^3 + 12x^2 - 5x + 2$ có bề lõm hướng lên trên:

- A. $(1;\, 2)$
- B. $(-\infty;\, 1)$ và $(2;\, +\infty)$
- C. $(-\infty;\, 2)$
- D. $(1;\, +\infty)$

**Đáp án:** B.

1. $f'(x) = 4x^3 - 18x^2 + 24x - 5$; $f''(x) = 12x^2 - 36x + 24 = 12(x^2 - 3x + 2) = 12(x - 1)(x - 2)$.
2. $f'' \gt 0$ khi $x \lt 1$ hoặc $x \gt 2$ (ngoài hai nghiệm, cùng dấu hệ số 12).
3. Lõm lên trên $(-\infty;\, 1)$ và $(2;\, +\infty)$.

Nhiễu: A là khoảng lõm xuống ($f'' \lt 0$); C và D chứa cả đoạn $(1;\, 2)$ là nơi lõm xuống.

**Câu L-4.3.2.** Đồ thị $f(x) = x^4 - 4x^3 + 6x^2 + 3x$ có bao nhiêu điểm uốn?

- A. $1$
- B. $2$
- C. $0$
- D. $3$

**Đáp án:** C.

1. $f'(x) = 4x^3 - 12x^2 + 12x + 3$; $f''(x) = 12x^2 - 24x + 12 = 12(x - 1)^2$.
2. $f''(x) = 0$ chỉ tại $x = 1$, nhưng $12(x - 1)^2 \ge 0$ ở cả hai phía nên $f''$ không đổi dấu.
3. Không có điểm uốn.

Nhiễu: A coi nghiệm $x = 1$ của $f'' = 0$ là điểm uốn mà không kiểm tra đổi dấu.
:::

## Dạng 4.4. Kiểm tra cực trị bằng đạo hàm cấp hai

::: kien_thuc
Ở Dạng 4.2 ta phân loại cực trị bằng **dấu $f'$ hai bên**. Cách thứ hai: nhìn **bề lõm tại chính điểm đó**.

- Tại $c$ có $f'(c) = 0$ (tiếp tuyến nằm ngang).
- Nếu ở đó đồ thị **lõm lên** ($f''(c) > 0$, hình chén) thì $c$ là **đáy chén**: **cực tiểu**.
- Nếu **lõm xuống** ($f''(c) < 0$, mái vòm) thì $c$ là **nóc vòm**: **cực đại**.
- Nếu $f''(c) = 0$ hoặc không tồn tại: **chưa kết luận được** (có thể cực đại, cực tiểu hoặc không cực trị). Khi đó quay lại xét dấu $f'$ như Dạng 4.2.

Cách này nhanh khi $f''$ dễ tính (đa thức). Mẹo nhớ: "**chén hứng nước, nước đọng ở đáy**", $f'' > 0$ là cực **tiểu**. Rất hay nhớ ngược.
:::

::: cong_thuc
Với $f'(c) = 0$ và $f''$ tồn tại quanh $c$:

$$
f''(c) > 0 \Rightarrow \text{cực tiểu tại } c, \qquad f''(c) < 0 \Rightarrow \text{cực đại tại } c
$$

$$
f''(c) = 0 \ \text{hoặc không tồn tại} \Rightarrow \text{chưa kết luận, dùng dấu } f'
$$
:::

::: nhan_dien
- **Từ khóa:** "sử dụng đạo hàm cấp hai để phân loại", "kiểm tra bằng đạo hàm cấp hai".
- **Các bước:**
  1. Tính $f'(x)$, giải $f'(x) = 0$ được các số tới hạn $c$.
  2. Tính $f(c)$ để có điểm tới hạn.
  3. Tính $f''(x)$, thay từng $c$ vào **$f''$** (không phải $f'$, vì $f'(c)$ luôn bằng 0).
  4. Kết luận theo dấu $f''(c)$.
:::

::: vi_du
**Ví dụ 1.** $f(x) = x^2 - 4x + 1$: $f'(x) = 2x - 4 = 0 \Rightarrow x = 2$. $f''(x) = 2 > 0$: cực tiểu. $f(2) = 4 - 8 + 1 = -3$. Điểm cực tiểu $(2;\, -3)$.

**Ví dụ 2.** $f(x) = -x^2 + 6x$: $f'(x) = -2x + 6 = 0 \Rightarrow x = 3$. $f''(x) = -2 < 0$: cực đại. $f(3) = -9 + 18 = 9$. Điểm cực đại $(3;\, 9)$.

**Ví dụ 3 (không kết luận được).** $f(x) = x^4$: $f'(x) = 4x^3 = 0 \Rightarrow x = 0$; $f''(x) = 12x^2$, $f''(0) = 0$: chưa kết luận. Xét dấu $f'$: $f'(-1) = -4 < 0$, $f'(1) = 4 > 0$, đổi từ âm sang dương: cực tiểu $(0;\, 0)$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 4.4 (1 câu)

:::: cau Câu 37 · Ví dụ 6, Bài 4 · 📖 Ví dụ bài giảng
Tìm các điểm tới hạn của hàm $f(x) = 2x^3 + 3x^2 - 12x - 7$ và sử dụng đạo hàm cấp hai để phân loại các điểm tới hạn là cực đại tương đối hay cực tiểu tương đối.

::: giai
**Kết quả:** điểm tới hạn $(-2;\, 13)$ là **cực đại** tương đối; $(1;\, -14)$ là **cực tiểu** tương đối.

**Cách giải từng bước:**
1. **Tập xác định:** $D = \mathbb{R}$.
2. **Đạo hàm cấp một:** $(2x^3)' = 6x^2$; $(3x^2)' = 6x$; $(-12x)' = -12$; $(-7)' = 0$. Vậy

$$
f'(x) = 6x^2 + 6x - 12 = 6(x^2 + x - 2) = 6(x + 2)(x - 1)
$$

   (Kiểm tra: $(x + 2)(x - 1) = x^2 - x + 2x - 2 = x^2 + x - 2$.)
3. **Số tới hạn:** $f'(x) = 0 \Leftrightarrow x = -2$ hoặc $x = 1$.
4. **Điểm tới hạn:**
   - $f(-2) = 2 \cdot (-8) + 3 \cdot 4 - 12 \cdot (-2) - 7 = -16 + 12 + 24 - 7 = 13$, được $(-2;\, 13)$.
   - $f(1) = 2 + 3 - 12 - 7 = -14$, được $(1;\, -14)$.
5. **Đạo hàm cấp hai:** $f''(x) = 12x + 6$.
6. **Thay số:**
   - $f''(-2) = -24 + 6 = -18 < 0$: **cực đại** tại $(-2;\, 13)$.
   - $f''(1) = 12 + 6 = 18 > 0$: **cực tiểu** tại $(1;\, -14)$.

![f(x) = 2x^3 + 3x^2 - 12x - 7](../hinh/b04-vd6-cap-hai.png)

*Nhìn vào đâu: cực đại $(-2;\, 13)$ nằm trên đoạn cam (mái vòm, $f'' < 0$), cực tiểu $(1;\, -14)$ nằm trên đoạn xanh (hình chén, $f'' > 0$). Đúng quy tắc "chén thì đáy là cực tiểu".*

**Lỗi dễ mắc:**
- Nhầm $f'' < 0$ là cực tiểu.
- Thay $c$ vào $f'$ (luôn được 0) thay vì $f''$.
- Tính sai $f(-2)$ vì dấu: $(-2)^3 = -8$, $-12 \cdot (-2) = +24$.
:::
::::

### Lỗi hay gặp

- Đảo kết luận: $f''(x_0) \lt 0$ là **cực đại** (đồ thị lõm xuống như cái mũ), $f''(x_0) \gt 0$ là cực tiểu.
- $f''(x_0) = 0$ thì đạo hàm cấp hai không kết luận được; quay lại xét dấu $f'$.
- Ghi tọa độ cực trị mà quên thay $x_0$ vào $f$ để lấy tung độ.

::: luyen Luyện thêm dạng 4.4 (bài biên soạn)
**Câu L-4.4.1.** Dùng đạo hàm cấp hai, các cực trị tương đối của $f(x) = x^3 - 3x^2 - 9x + 4$ là:

- A. Cực đại tại $(3;\, -23)$, cực tiểu tại $(-1;\, 9)$
- B. Cực đại tại $(1;\, -7)$, cực tiểu tại $(3;\, -23)$
- C. Chỉ có cực tiểu tại $(3;\, -23)$
- D. Cực đại tại $(-1;\, 9)$, cực tiểu tại $(3;\, -23)$

**Đáp án:** D.

1. $f'(x) = 3x^2 - 6x - 9 = 3(x^2 - 2x - 3) = 3(x - 3)(x + 1)$: điểm tới hạn $x = -1$, $x = 3$.
2. $f''(x) = 6x - 6$: $f''(-1) = -12 \lt 0$ (cực đại); $f''(3) = 12 \gt 0$ (cực tiểu).
3. $f(-1) = -1 - 3 + 9 + 4 = 9$; $f(3) = 27 - 27 - 27 + 4 = -23$.

Nhiễu: A đảo quy tắc dấu của $f''$; B lấy $x = 1$ (nghiệm sai dấu của $x + 1$); C bỏ sót cực đại.
:::
