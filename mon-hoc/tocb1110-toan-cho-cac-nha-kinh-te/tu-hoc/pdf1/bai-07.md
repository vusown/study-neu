# Bài 7 — Phép toán tích phân (Phần 2): các ứng dụng của tích phân

::: bang Bài này trong bộ tài liệu
Bài 7 thuộc **nhóm 4: Nguyên hàm và tích phân** (Bài 6, 7, 8, 9). Bài giảng của TS. Tống Thành Trung không dạy kỹ thuật tính mới: cả 7 ứng dụng (diện tích giữa hai đường, lợi nhuận vượt trội ròng, Lorenz và Gini, giá trị trung bình, giá trị tương lai và hiện tại của dòng thu nhập, mức sẵn lòng chi tiêu, thặng dư) đều là **dựng đúng một tích phân xác định rồi tính** bằng cách đã học ở Bài 6.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 7.1. Diện tích giữa hai đường, lợi nhuận vượt trội ròng | 7.1 | 4 | 57, 58, 216, 217 | — | — |
| 7.2.a. Đường cong Lorenz và chỉ số Gini | 7.2 | 4 | 59, 218, 219, 256 | ĐM3 câu 4 (câu 256) | — |
| 7.2.b. Giá trị trung bình của hàm số | 7.2 | 4 | 60, 164, 204, 241 | ĐM1 câu 5 (câu 241) | — |
| 7.3. Giá trị tương lai, giá trị hiện tại của dòng thu nhập | 7.3 | 5 | 61, 62, 220, 265, 280 | ĐM2 câu 10 tự luận (câu 265) | — |
| 7.4. Mức sẵn lòng chi tiêu, thặng dư tiêu dùng, thặng dư sản xuất | 7.4 | 8 | 63, 64, 190, 196, 207, 221, 249, 257 | ĐM2 câu 5 (câu 249), ĐM3 câu 5 (câu 257) | — |

Tổng cộng **25 câu**. Hai đề thật đã có (ngày 29 tháng 11 và 12 tháng 12 năm 2026) chưa ra câu nào của Bài 7, nhưng cả ba đề mẫu đều có, và đề cương ghi ứng dụng tích phân là nội dung **câu tổng hợp**.
:::

## Ôn nhanh trước khi vào bài: tính một tích phân xác định

::: kien_thuc
Mọi câu trong bài này cuối cùng đều phải tính một **tích phân xác định** $\displaystyle\int_a^b f(x)\,dx$. Cách tính có 2 bước (đã học ở Bài 6):

1. Tìm một **nguyên hàm** $F(x)$, tức là hàm có đạo hàm bằng $f(x)$.
2. Thay cận trên rồi trừ thay cận dưới: $\displaystyle\int_a^b f(x)\,dx = F(b) - F(a)$. Ta viết gọn $\Big[F(x)\Big]_a^b = F(b) - F(a)$.

Ví dụ: $\displaystyle\int_1^3 2x\,dx$. Nguyên hàm của $2x$ là $x^2$ (vì đạo hàm của $x^2$ là $2x$). Thay cận: $3^2 - 1^2 = 9 - 1 = 8$.

**Ý nghĩa hình học:** nếu $f(x) \ge 0$ thì $\displaystyle\int_a^b f(x)\,dx$ là **diện tích** miền nằm dưới đường $y = f(x)$, trên trục hoành, từ $x = a$ đến $x = b$. Cả bài này xoay quanh ý đó: diện tích nào trên hình thì tích phân ấy.
:::

::: cong_thuc
Bảng nguyên hàm dùng trong bài (bỏ $+C$ vì tích phân xác định không cần):

$$
\int x^n\,dx = \frac{x^{n+1}}{n+1}\ (n \ne -1), \qquad \int k\,dx = kx, \qquad \int e^{kt}\,dt = \frac{e^{kt}}{k}
$$

- Lũy thừa: **cộng 1 vào số mũ, rồi chia cho số mũ mới**. Ví dụ $\int x^3\,dx = \dfrac{x^4}{4}$; $\int x^{1.7}\,dx = \dfrac{x^{2.7}}{2.7}$; $\int q\,dq = \dfrac{q^2}{2}$.
- Hằng số $k$: nguyên hàm là $kx$. Ví dụ $\int 90\,dq = 90q$.
- Mũ $e$: chia cho hệ số của $t$. Ví dụ $\int e^{-0.05t}\,dt = \dfrac{e^{-0.05t}}{-0.05}$.
- Hằng số nhân đi theo: $\int 5f(x)\,dx = 5\int f(x)\,dx$. Tổng thì tách: $\int (f + g) = \int f + \int g$.

Mẹo rất hay dùng ở Dạng 7.3 (hệ quả của công thức trên):

$$
\int_0^T e^{-kt}\,dt = \frac{1 - e^{-kT}}{k}
$$
:::

## Dạng 7.1. Diện tích giữa hai đường cong và lợi nhuận vượt trội ròng

::: kien_thuc
**Diện tích giữa hai đường.** Hai đường $y = f(x)$ và $y = g(x)$ cắt nhau, tạo ra một miền kín ở giữa. Diện tích miền đó bằng **diện tích dưới đường trên trừ diện tích dưới đường dưới**. Vì hai diện tích cùng tính từ $a$ đến $b$ nên gộp thành một tích phân của **hiệu** (trên trừ dưới).

Ba việc phải làm:

1. **Tìm chỗ hai đường cắt nhau** (cho $f(x) = g(x)$ rồi giải). Các nghiệm chính là cận $a$, $b$.
2. **Xác định đường nào nằm trên**: chọn một số $x$ nằm giữa $a$ và $b$, thay vào cả hai hàm, hàm nào ra số lớn hơn thì nằm trên.
3. **Tích phân của (trên − dưới)** từ $a$ đến $b$.

Ví dụ số nhỏ: trên đoạn $[0;\, 1]$, thử $x = 0.5$: $x^2 = 0.25$ còn $x^3 = 0.125$. Vậy $y = x^2$ nằm trên $y = x^3$. Đây là điều hay làm người học bất ngờ: với số nằm giữa 0 và 1, **lũy thừa càng cao thì càng nhỏ**.

**Giải phương trình giao điểm** thường gặp (xem Bài 0 nếu quên):
- Đặt nhân tử chung: $x^3 = x^2 \Rightarrow x^3 - x^2 = 0 \Rightarrow x^2(x - 1) = 0 \Rightarrow x = 0$ hoặc $x = 1$.
- Phương trình bậc hai $at^2 + bt + c = 0$: tính $\Delta = b^2 - 4ac$, nghiệm $t = \dfrac{-b \pm \sqrt{\Delta}}{2a}$.

**Lợi nhuận vượt trội ròng.** Hai dự án đầu tư; $P_1(t)$, $P_2(t)$ là lợi nhuận tích lũy sau $t$ năm. Đề **không cho** $P_1$, $P_2$ mà cho **tốc độ sinh lợi** $P_1'(t)$, $P_2'(t)$ (trăm đô la mỗi năm). Phần dự án 2 lời hơn dự án 1 là $E(t) = P_2(t) - P_1(t)$. Trong khoảng thời gian mà dự án 2 sinh lợi nhanh hơn ($P_2'(t) \ge P_1'(t)$), phần lời thêm tích lũy được gọi là **lợi nhuận vượt trội ròng** $NE$. Nó đúng bằng **diện tích giữa hai đường tốc độ** — tức là cùng công thức với diện tích ở trên, chỉ đổi tên biến $x$ thành $t$.
:::

::: cong_thuc
**Diện tích giữa hai đường** ($f(x) \ge g(x)$ trên $[a;\, b]$):

$$
A = \int_a^b \big[f(x) - g(x)\big]\,dx
$$

- $f$: đường **trên**; $g$: đường **dưới**; $a$, $b$: hoành độ hai giao điểm (hoặc cận đề cho).

**Lợi nhuận vượt trội ròng** ($P_2'(t) \ge P_1'(t)$ trên $0 \le t \le N$):

$$
NE = E(N) - E(0) = \int_0^N \big[P_2'(t) - P_1'(t)\big]\,dt
$$

- $N$: lúc hai **tốc độ** bằng nhau, $P_2'(N) = P_1'(N)$ (loại nghiệm âm vì thời gian không âm). Nếu đề cho sẵn khoảng thời gian (ví dụ "3 năm đầu") thì lấy $N$ theo đề.
- Đơn vị của $NE$ = đơn vị của tốc độ × năm (đề cho "trăm đô la mỗi năm" thì $NE$ tính bằng **trăm đô la**).
:::

::: nhan_dien
- **Từ khóa:** "diện tích của miền giới hạn bởi các đường", "miền nằm giữa hai đồ thị"; "hai dự án", "tốc độ sinh lợi", "lợi nhuận vượt trội ròng", "cao hơn trong bao nhiêu năm".
- **Đề hỏi:** một con số diện tích, hoặc số năm $N$ và giá trị $NE$.
- **Phương pháp:** tích phân của (trên − dưới).
- **Các bước:**
  1. Giải $f(x) = g(x)$ (hoặc $P_2'(t) = P_1'(t)$) để lấy cận. Bỏ nghiệm âm nếu là thời gian.
  2. Thử một điểm giữa hai cận để biết đường nào nằm trên.
  3. Rút gọn hiệu (trên − dưới) thành một đa thức gọn.
  4. Tìm nguyên hàm, thay cận trên trừ cận dưới.
  5. Kiểm tra: diện tích phải **dương**. Ra số âm là đã trừ ngược.
:::

::: vi_du
**Ví dụ 1 (tài liệu biên soạn).** Tính diện tích miền giới hạn bởi $y = 4$ và $y = x^2$.

1. Giao điểm: $x^2 = 4 \Rightarrow x = -2$ hoặc $x = 2$.
2. Thử $x = 0$: đường $y = 4$ cho 4, đường $y = x^2$ cho 0. Vậy $y = 4$ nằm trên.
3. $A = \displaystyle\int_{-2}^{2} (4 - x^2)\,dx = \Big[4x - \frac{x^3}{3}\Big]_{-2}^{2}$.
4. Tại $x = 2$: $8 - \dfrac{8}{3} = \dfrac{24}{3} - \dfrac{8}{3} = \dfrac{16}{3}$. Tại $x = -2$: $-8 - \dfrac{-8}{3} = -8 + \dfrac{8}{3} = -\dfrac{16}{3}$.
5. $A = \dfrac{16}{3} - \left(-\dfrac{16}{3}\right) = \dfrac{32}{3}$.

**Ví dụ 2 (tài liệu biên soạn).** Dự án 1 sinh lợi với tốc độ $P_1'(t) = 20 + t$, dự án 2 với tốc độ $P_2'(t) = 50 - 2t$ (trăm đô la mỗi năm). Tìm $N$ và $NE$.

1. $50 - 2t = 20 + t \Rightarrow 50 - 20 = t + 2t \Rightarrow 30 = 3t \Rightarrow t = 10$. Vậy $N = 10$ năm.
2. Thử $t = 0$: $P_2' = 50$, $P_1' = 20$, dự án 2 nằm trên.
3. Hiệu: $(50 - 2t) - (20 + t) = 30 - 3t$.
4. $NE = \displaystyle\int_0^{10} (30 - 3t)\,dt = \Big[30t - \frac{3t^2}{2}\Big]_0^{10} = 300 - \frac{300}{2} - 0 = 300 - 150 = 150$ trăm đô la.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 7.1 (4 câu)

:::: cau Câu 57 · Ví dụ 1, Bài 7 · 📖 Ví dụ bài giảng
Tìm diện tích của miền bị giới hạn bởi các đường cong $y = x^3$ và $y = x^2$.

::: giai
**Kết quả:** $A = \dfrac{1}{12} \approx 0.0833$.

![Miền giữa y = x² và y = x³](../hinh/b07-dien-tich-x2-x3.png)

*Nhìn vào đâu: hai đường gặp nhau tại (0; 0) và (1; 1); vùng tô xanh lá nằm giữa chúng. Đoạn chấm tại $x = 0.5$ cho thấy đường xanh dương ($y = x^2$) cao hơn đường đỏ ($y = x^3$), nên lấy $x^2$ trừ $x^3$.*

**Cách giải từng bước:**
1. Tìm giao điểm: $x^3 = x^2 \Rightarrow x^3 - x^2 = 0 \Rightarrow x^2(x - 1) = 0$. Tích bằng 0 khi một thừa số bằng 0: $x^2 = 0 \Rightarrow x = 0$, hoặc $x - 1 = 0 \Rightarrow x = 1$. Cận là $[0;\, 1]$.
2. Đường nào trên? Thử $x = 0.5$: $x^2 = 0.25$, $x^3 = 0.125$. Vì $0.25 > 0.125$ nên $y = x^2$ nằm trên.
3. Lập tích phân: $A = \displaystyle\int_0^1 (x^2 - x^3)\,dx$.
4. Nguyên hàm: $\displaystyle\int x^2\,dx = \frac{x^3}{3}$, $\displaystyle\int x^3\,dx = \frac{x^4}{4}$. Vậy $A = \Big[\dfrac{x^3}{3} - \dfrac{x^4}{4}\Big]_0^1$.
5. Thay cận: tại $x = 1$: $\dfrac{1}{3} - \dfrac{1}{4}$; tại $x = 0$: $0$.
6. Quy đồng mẫu 12: $\dfrac{1}{3} - \dfrac{1}{4} = \dfrac{4}{12} - \dfrac{3}{12} = \dfrac{1}{12}$.

**Lỗi dễ mắc:** lấy $x^3 - x^2$ (tưởng mũ lớn hơn thì nằm trên) nên ra $-\dfrac{1}{12}$; diện tích không bao giờ âm. Bỏ qua bước tìm giao điểm thì không có cận.
:::
::::

:::: cau Câu 58 · Ví dụ 2, Bài 7 · 📖 Ví dụ bài giảng
Giả sử $t$ năm sau kể từ bây giờ, một dự án đầu tư sẽ sinh lợi với tốc độ $P_1'(t) = 50 + t^2$ trăm đô la mỗi năm, trong khi đó, dự án đầu tư thứ hai sẽ sinh lợi với tốc độ $P_2'(t) = 200 + 5t$ trăm đô la mỗi năm.

- a) Tốc độ sinh lợi của dự án thứ hai cao hơn dự án thứ nhất trong bao nhiêu năm?
- b) Tính lợi nhuận vượt trội ròng trong khoảng thời gian được tính ở phần (a). Biểu diễn giá trị của lợi nhuận vượt trội ròng bằng diện tích.

::: giai
**Kết quả:** a) 15 năm. b) $NE = 1{,}687.5$ trăm đô la $= 168{,}750$ đô la; là diện tích miền giữa $y = 200 + 5t$ (trên) và $y = 50 + t^2$ (dưới) trên $0 \le t \le 15$.

**Cách giải từng bước:**

**a)**
1. Điều kiện dự án 2 nhanh hơn: $200 + 5t > 50 + t^2$.
2. Chuyển hết sang vế phải: $0 > t^2 - 5t + 50 - 200 \Rightarrow t^2 - 5t - 150 < 0$.
3. Giải phương trình $t^2 - 5t - 150 = 0$: $a = 1$, $b = -5$, $c = -150$; $\Delta = (-5)^2 - 4 \cdot 1 \cdot (-150) = 25 + 600 = 625$; $\sqrt{625} = 25$.
4. $t = \dfrac{5 + 25}{2} = 15$ hoặc $t = \dfrac{5 - 25}{2} = -10$.
5. Biểu thức bậc hai (hệ số $t^2$ dương) âm ở giữa hai nghiệm: $-10 < t < 15$. Thời gian không âm nên $0 \le t < 15$: dự án 2 sinh lợi nhanh hơn trong **15 năm**.

**b)**
1. Công thức: $NE = \displaystyle\int_0^{15} \big[P_2'(t) - P_1'(t)\big]\,dt$.
2. Rút gọn hiệu: $(200 + 5t) - (50 + t^2) = 200 - 50 + 5t - t^2 = 150 + 5t - t^2$.
3. Nguyên hàm: $\displaystyle\int (150 + 5t - t^2)\,dt = 150t + \frac{5t^2}{2} - \frac{t^3}{3}$.
4. Tại $t = 15$: $150 \cdot 15 = 2{,}250$; $\dfrac{5 \cdot 225}{2} = \dfrac{1{,}125}{2} = 562.5$; $\dfrac{15^3}{3} = \dfrac{3{,}375}{3} = 1{,}125$. Cộng: $2{,}250 + 562.5 - 1{,}125 = 1{,}687.5$.
5. Tại $t = 0$: bằng 0. Vậy $NE = 1{,}687.5$ trăm đô la $= 1{,}687.5 \times 100 = 168{,}750$ đô la.
6. Biểu diễn: $NE$ là diện tích miền tô dưới đây.

![Lợi nhuận vượt trội ròng câu 58](../hinh/b07-ne-cau58.png)

*Nhìn vào đâu: đường xanh dương (dự án 2) nằm trên đường đỏ (dự án 1) cho tới điểm (15; 275), nơi hai tốc độ bằng nhau. Vùng xanh lá giữa hai đường từ t = 0 đến t = 15 chính là lợi nhuận vượt trội ròng. Sau t = 15 đường đỏ vượt lên, dự án 1 lại nhanh hơn.*

**Lỗi dễ mắc:** giữ nghiệm $t = -10$; quên đơn vị "trăm đô la" (ghi 1,687.5 đô la); tìm $N$ bằng cách cho $P_1 = P_2$ thay vì cho hai **tốc độ** bằng nhau.
:::
::::

:::: cau Câu 216 · Hệ thống — LTTN Bài 7 · 🖥️ Hệ thống
Diện tích của miền nằm giữa hai đồ thị của hàm $y = x^2$ và $y = x$ trên đoạn $[0, 1]$ là:

::: pa
- A. $\dfrac{1}{6}$
- B. $\dfrac{1}{2}$
- C. $\dfrac{1}{3}$
- D. $\dfrac{5}{6}$
:::

::: giai
**Đáp án: A.**

![Miền giữa y = x và y = x²](../hinh/b07-dien-tich-x-x2.png)

*Nhìn vào đâu: trên cả đoạn từ 0 đến 1, đường thẳng $y = x$ (xanh dương) nằm trên parabol $y = x^2$ (đỏ). Vùng xanh lá là phần cần tính.*

**Cách giải từng bước:**
1. Cận đã cho: $[0;\, 1]$ (cũng chính là giao điểm vì $x^2 = x \Rightarrow x(x - 1) = 0$).
2. Thử $x = 0.5$: $y = x$ cho $0.5$, $y = x^2$ cho $0.25$. Vậy $y = x$ nằm trên.
3. $A = \displaystyle\int_0^1 (x - x^2)\,dx = \Big[\frac{x^2}{2} - \frac{x^3}{3}\Big]_0^1 = \frac{1}{2} - \frac{1}{3} - 0$.
4. Quy đồng mẫu 6: $\dfrac{3}{6} - \dfrac{2}{6} = \dfrac{1}{6}$.

**Vì sao các phương án khác sai:**
- B. $\dfrac{1}{2} = \displaystyle\int_0^1 x\,dx$: chỉ tính diện tích dưới đường trên, quên trừ đường dưới.
- C. $\dfrac{1}{3} = \displaystyle\int_0^1 x^2\,dx$: chỉ tính diện tích dưới đường dưới.
- D. $\dfrac{5}{6} = \dfrac{1}{2} + \dfrac{1}{3}$: cộng hai diện tích thay vì trừ.

**Lỗi dễ mắc:** trừ ngược ($x^2 - x$) ra $-\dfrac{1}{6}$ rồi bối rối vì không có đáp án âm.
:::
::::

:::: cau Câu 217 · Hệ thống — LTTN Bài 7 · 🖥️ Hệ thống
Giả sử $t$ năm sau kể từ bây giờ, một dự án đầu tư sẽ sinh lợi với tốc độ $P_1'(t) = 20 + t^2$ trăm đô la mỗi năm, trong khi đó dự án đầu tư thứ hai sẽ sinh lợi với tốc độ $P_2'(t) = 100 + t$ trăm đô la mỗi năm. Lợi nhuận vượt trội ròng trong khoảng thời gian 3 năm đầu tiên là:

::: pa
- A. 35.5 trăm đô la
- B. 135.5 trăm đô la
- C. 235.5 trăm đô la
- D. 335.5 trăm đô la
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Đề cho sẵn khoảng thời gian "3 năm đầu" nên cận là $0$ đến $3$. (Kiểm tra: trong 3 năm đầu dự án 2 vẫn nhanh hơn, vì tại $t = 3$: $P_2' = 103$, $P_1' = 29$.)
2. Công thức: $NE = \displaystyle\int_0^3 \big[P_2'(t) - P_1'(t)\big]\,dt$.
3. Rút gọn hiệu: $(100 + t) - (20 + t^2) = 80 + t - t^2$.
4. Nguyên hàm: $80t + \dfrac{t^2}{2} - \dfrac{t^3}{3}$.
5. Tại $t = 3$: $80 \cdot 3 = 240$; $\dfrac{9}{2} = 4.5$; $\dfrac{27}{3} = 9$. Cộng: $240 + 4.5 - 9 = 235.5$.
6. Tại $t = 0$: bằng 0. Vậy $NE = 235.5$ trăm đô la.

![Lợi nhuận vượt trội ròng câu 217](../hinh/b07-ne-cau217.png)

*Nhìn vào đâu: chỉ tô phần từ t = 0 đến đường chấm t = 3. Hai đường còn cắt nhau ở $t \approx 9.46$ nhưng đề hỏi 3 năm đầu nên không lấy tới đó.*

**Vì sao các phương án khác sai:**
- A, B, D lệch đáp án đúng đúng 100 hoặc 200: chỉ cần tính sai phần $80t$ (ví dụ $80 \cdot 3$ ghi thành 140) là trượt sang B. Các phương án này là nhiễu, không có lời giải đúng nào ra chúng.

**Lỗi dễ mắc:** lấy cận tới giao điểm $t \approx 9.46$ thay vì 3 năm; quên bình phương ở $P_1'$; viết nguyên hàm của $t^2$ là $t^3$ (thiếu chia 3).
:::
::::

### Lỗi hay gặp

- **Trừ ngược** (dưới trừ trên) nên ra diện tích âm. Với $x$ giữa 0 và 1, lũy thừa càng cao càng nhỏ: $x \ge x^2 \ge x^3$.
- **Không tìm giao điểm** nên không có cận, hoặc lấy cận tới giao điểm trong khi đề đã cho khoảng thời gian ("3 năm đầu").
- **Giữ nghiệm âm** của thời gian ($t = -10$).
- **Tìm $N$ bằng $P_1 = P_2$** thay vì cho hai **tốc độ** $P_1' = P_2'$ bằng nhau.
- **Quên đơn vị** "trăm đô la" của $NE$.

::: luyen Luyện thêm dạng 7.1 (bài biên soạn)
**L1.** Diện tích miền giới hạn bởi $y = 2x$ và $y = x^2$ là:

- A. $\dfrac{4}{3}$
- B. $\dfrac{8}{3}$
- C. $4$
- D. $-\dfrac{4}{3}$

**L2.** Dự án 1 sinh lợi với tốc độ $P_1'(t) = 30 + t^2$, dự án 2 với tốc độ $P_2'(t) = 66$ (trăm đô la mỗi năm). Lợi nhuận vượt trội ròng của dự án 2 trong thời gian nó sinh lợi nhanh hơn là:

- A. 6 trăm đô la
- B. 72 trăm đô la
- C. 144 trăm đô la
- D. 216 trăm đô la

**Đáp án và lời giải ngắn:**
- L1: **A.** Giao điểm $2x = x^2 \Rightarrow x(x - 2) = 0 \Rightarrow x = 0$ hoặc $x = 2$. Thử $x = 1$: $2 > 1$ nên $y = 2x$ nằm trên. $A = \displaystyle\int_0^2 (2x - x^2)\,dx = \Big[x^2 - \frac{x^3}{3}\Big]_0^2 = 4 - \frac{8}{3} = \frac{4}{3}$. B là $\displaystyle\int_0^2 x^2\,dx$, C là $\displaystyle\int_0^2 2x\,dx$, D là trừ ngược.
- L2: **C.** $66 = 30 + t^2 \Rightarrow t^2 = 36 \Rightarrow t = 6$ (loại $t = -6$). $NE = \displaystyle\int_0^6 (36 - t^2)\,dt = \Big[36t - \frac{t^3}{3}\Big]_0^6 = 216 - 72 = 144$. A là $N$, B là $\dfrac{6^3}{3}$, D là quên trừ $\dfrac{t^3}{3}$.
:::

## Dạng 7.2.a. Đường cong Lorenz và chỉ số Gini (thuộc chủ đề 7.2)

::: kien_thuc
**Đường cong Lorenz** mô tả thu nhập được chia đều hay lệch. Xếp toàn bộ người làm công từ lương thấp nhất đến cao nhất.

- $x$ là **tỷ lệ người** tính từ nhóm lương thấp nhất ($0 \le x \le 1$; $x = 0.3$ nghĩa là 30% người lương thấp nhất).
- $L(x)$ là **tỷ lệ thu nhập** mà nhóm đó nhận được trong tổng thu nhập.

Ví dụ trong bài giảng: 30% người thu nhập thấp nhất nhận 23% tổng thu nhập thì $L(0.3) = 0.23$.

**Bốn tính chất** của một đường cong Lorenz (đồng biến, tức là càng sang phải càng cao):

1. $0 \le L(x) \le 1$ (là một tỷ lệ).
2. $L(0) = 0$ (0% người thì nhận 0% thu nhập).
3. $L(1) = 1$ (100% người nhận 100% thu nhập).
4. $L(x) \le x$: **nhóm nghèo nhất không thể nhận nhiều hơn phần "chia đều" của mình**. Ví dụ 40% người lương thấp nhất mà nhận 55% tổng thu nhập thì vô lý, vì khi đó 60% người còn lại (lương cao hơn) chỉ nhận 45%, tức là trung bình mỗi người lương cao lại nhận ít hơn người lương thấp.

**Đường bình đẳng tuyệt đối** $y = x$: ai cũng nhận như nhau. Đường Lorenz luôn nằm **dưới** (hoặc chạm) đường này. Đường Lorenz **càng sát** $y = x$ thì thu nhập **càng công bằng**.

**Chỉ số Gini** đo độ "lõm" của đường Lorenz. Gọi $R_1$ là miền giữa $y = x$ và $y = L(x)$; $R_2$ là cả tam giác dưới $y = x$ (diện tích $\dfrac{1}{2} \cdot 1 \cdot 1 = \dfrac{1}{2}$). Gini là tỷ số $R_1 : R_2$. Vì chia cho $\dfrac{1}{2}$ cũng là nhân 2, ta có công thức ở mục B.

- Gini luôn nằm giữa 0 và 1.
- **Gini càng nhỏ, phân phối càng công bằng.** Gini càng lớn, của cải càng tập trung trong tay một số ít người.
:::

![Khái niệm Gini với L(x) = x³](../hinh/b07-gini-khai-niem.png)

*Nhìn vào đâu: đường nét đứt là $y = x$ (chia đều tuyệt đối), đường đỏ là đường Lorenz $L(x) = x^3$. Vùng cam $R_1$ là "khoảng hụt" so với chia đều. Cả tam giác dưới đường nét đứt là $R_2$ có diện tích $\frac{1}{2}$. Gini = vùng cam chia cho tam giác. Ví dụ điểm (0.5; 0.125): 50% người nghèo nhất chỉ nhận 12.5% thu nhập.*

::: cong_thuc
**Chỉ số Gini:**

$$
GI = \frac{\text{Diện tích } R_1}{\text{Diện tích } R_2} = 2\int_0^1 \big[x - L(x)\big]\,dx
$$

- $L(x)$: hàm Lorenz đề cho; $x - L(x)$: khoảng cách từ đường Lorenz lên đường $y = x$.
- Nhân 2 vì $R_2 = \dfrac{1}{2}$.

**Điều kiện để một hàm là đường Lorenz:** $L(0) = 0$, $L(1) = 1$, đồng biến, và $0 \le L(x) \le x$ với mọi $x$ trong $[0;\, 1]$.
:::

::: nhan_dien
- **Từ khóa:** "đường cong Lorenz", "chỉ số Gini", "chỉ số bất bình đẳng trong phân phối thu nhập", "ngành nào công bằng hơn".
- **Loại 1 — tính Gini:** đề cho $L(x)$, hỏi chỉ số. Các bước:
  1. Viết $x - L(x)$ và rút gọn.
  2. Tính $\displaystyle\int_0^1 \big[x - L(x)\big]\,dx$.
  3. **Nhân 2.**
  4. Nếu so sánh hai ngành: Gini nhỏ hơn thì công bằng hơn.
- **Loại 2 — lý thuyết:** "$L(x)$ không thể nhận giá trị nào tại $x = \ldots$": chọn giá trị **lớn hơn $x$** (vi phạm $L(x) \le x$). Không cần tính gì.
:::

::: vi_du
**Ví dụ 3 (tài liệu biên soạn).** Tính Gini khi $L(x) = x^2$.

1. Kiểm tra đây là đường Lorenz: $L(0) = 0$, $L(1) = 1$, và $x^2 \le x$ khi $0 \le x \le 1$. Đúng.
2. $x - L(x) = x - x^2$.
3. $\displaystyle\int_0^1 (x - x^2)\,dx = \frac{1}{2} - \frac{1}{3} = \frac{1}{6}$ (đã tính ở câu 216).
4. $GI = 2 \cdot \dfrac{1}{6} = \dfrac{1}{3}$.

**Ví dụ 4 (tài liệu biên soạn).** $L(x)$ là đường Lorenz. Giá trị $L(0.7)$ có thể bằng $0.75$ không? Không, vì $0.75 > 0.7$ vi phạm $L(x) \le x$. Có thể bằng $0.7$ (chạm đường chia đều) hoặc $0.5$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 7.2.a (4 câu)

:::: cau Câu 59 · Ví dụ 3, Bài 7 · 📖 Ví dụ bài giảng
Một cơ quan của chính phủ xác định rằng, đường cong Lorenz đối với phân phối thu nhập của nha sỹ và nhà thầu ở một bang được cho bởi các hàm: $L_1(x) = x^{1.7}$, $L_2(x) = 0.8x^2 + 0.2x$. Ngành nghề nào có phân phối thu nhập công bằng hơn?

::: giai
**Kết quả:** $GI_1 \approx 0.2593$ (nha sỹ) nhỏ hơn $GI_2 \approx 0.2667$ (nhà thầu), nên **thu nhập của các nha sỹ được phân phối công bằng hơn**.

**Cách giải từng bước:**
1. Công thức: $GI = 2\displaystyle\int_0^1 \big[x - L(x)\big]\,dx$, tính cho từng ngành rồi so sánh.
2. **Nha sỹ.** Nguyên hàm của $x$ là $\dfrac{x^2}{2}$; nguyên hàm của $x^{1.7}$ là $\dfrac{x^{1.7+1}}{1.7+1} = \dfrac{x^{2.7}}{2.7}$.

$$
GI_1 = 2\Big[\frac{x^2}{2} - \frac{x^{2.7}}{2.7}\Big]_0^1 = 2\left(\frac{1}{2} - \frac{1}{2.7}\right) = 2(0.5 - 0.3704) = 2(0.1296) \approx 0.2593
$$

3. **Nhà thầu.** Rút gọn trước: $x - L_2(x) = x - 0.8x^2 - 0.2x = 0.8x - 0.8x^2$.

$$
GI_2 = 2\int_0^1 (0.8x - 0.8x^2)\,dx = 2\Big[0.4x^2 - \frac{0.8x^3}{3}\Big]_0^1 = 2(0.4 - 0.2667) = 2(0.1333) \approx 0.2667
$$

4. So sánh: $0.2593 < 0.2667$. Gini nhỏ hơn thì công bằng hơn, nên ngành nha sỹ công bằng hơn.

![Hai đường Lorenz câu 59](../hinh/b07-lorenz-cau59.png)

*Nhìn vào đâu: hai đường Lorenz rất sát nhau (Gini chỉ chênh 0.0074). Tại $x = 0.5$, đường xanh (nha sỹ) cho 0.308, nhỉnh hơn đường đỏ (nhà thầu) 0.300, tức là gần đường $y = x$ hơn một chút. Vì chênh lệch nhỏ như vậy, phải tính Gini chứ không đoán bằng mắt.*

**Lỗi dễ mắc:** quên nhân 2 (ra 0.1296 và 0.1333; vẫn đúng thứ tự nhưng sai giá trị Gini); kết luận ngành có Gini **lớn** hơn là công bằng hơn; viết nguyên hàm của $x^{1.7}$ thành $\dfrac{x^{2.7}}{1.7}$ (chia cho số mũ cũ).
:::
::::

:::: cau Câu 218 · Hệ thống — LTTN Bài 7 · 🖥️ Hệ thống
Hàm $L(x)$, với $0 \le x \le 1$ và có đồ thị là đường cong Lorenz, không thể nhận giá trị nào tại $x = 0.5$?

::: pa
- A. 0.3
- B. 0.4
- C. 0.5
- D. 0.6
:::

::: giai
**Đáp án: D.**

![Miền được phép của đường Lorenz](../hinh/b07-lorenz-mien.png)

*Nhìn vào đâu: đường Lorenz chỉ được nằm trong vùng xanh, dưới đường nét đứt $y = x$. Trên đường đứng $x = 0.5$, các chấm xanh 0.3; 0.4; 0.5 đều trong vùng; dấu X đỏ tại 0.6 nằm trên đường $y = x$ nên không thể. Tương tự trên đường $x = 0.4$ (câu 256), dấu X tại 0.55 bị loại.*

**Cách giải từng bước:**
1. Tính chất của đường Lorenz: $L(x) \le x$ với mọi $x$.
2. Tại $x = 0.5$: cần $L(0.5) \le 0.5$.
3. Chỉ có $0.6 > 0.5$ vi phạm. Vậy $L(0.5)$ không thể bằng 0.6.

**Vì sao các phương án khác sai** (tức là các giá trị này **có thể** xảy ra):
- A. $0.3 \le 0.5$: 50% người nghèo nhất nhận 30% thu nhập, hợp lý.
- B. $0.4 \le 0.5$: hợp lý.
- C. $0.5 = 0.5$: được phép (dấu bằng), ứng với chia đều tại điểm đó.

**Lỗi dễ mắc:** nhớ ngược thành $L(x) \ge x$ rồi chọn A; tưởng chỉ cần $0 \le L(x) \le 1$ thì mọi phương án đều được.
:::
::::

:::: cau Câu 219 · Hệ thống — LTTN Bài 7 · 🖥️ Hệ thống
Giả sử đường cong Lorenz đối với một nền kinh tế xã hội được cho bởi hàm $L(x) = x^3$. Chỉ số bất bình đẳng trong phân phối thu nhập của xã hội đó là bao nhiêu?

::: pa
- A. 1
- B. $\dfrac{1}{2}$
- C. $\dfrac{1}{3}$
- D. $\dfrac{1}{4}$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. "Chỉ số bất bình đẳng trong phân phối thu nhập" chính là chỉ số Gini: $GI = 2\displaystyle\int_0^1 \big[x - L(x)\big]\,dx$.
2. $x - L(x) = x - x^3$.
3. Nguyên hàm: $\dfrac{x^2}{2} - \dfrac{x^4}{4}$. Thay cận: $\Big[\dfrac{x^2}{2} - \dfrac{x^4}{4}\Big]_0^1 = \dfrac{1}{2} - \dfrac{1}{4} = \dfrac{2}{4} - \dfrac{1}{4} = \dfrac{1}{4}$.
4. Nhân 2: $GI = 2 \cdot \dfrac{1}{4} = \dfrac{1}{2}$.

Hình vùng $R_1$ của đúng hàm này đã vẽ ở mục A (hình khái niệm Gini).

**Vì sao các phương án khác sai:**
- A. $1 = 2\displaystyle\int_0^1 x\,dx$: quên trừ $L(x)$. Gini bằng 1 nghĩa là một người giữ toàn bộ thu nhập, không thể với $L(x) = x^3$.
- C. $\dfrac{1}{3}$: là Gini của $L(x) = x^2$ (Ví dụ 3), ra số này khi lấy nhầm nguyên hàm của $x^3$ là $\dfrac{x^3}{3}$.
- D. $\dfrac{1}{4}$: mới là diện tích $R_1$, **quên nhân 2**.

**Lỗi dễ mắc:** quên nhân 2 là lỗi phổ biến nhất, và đề cố ý đặt $\dfrac{1}{4}$ làm phương án D để bắt lỗi này.
:::
::::

:::: cau Câu 256 · Đề mẫu 3 — Từ xa, câu 4 · 📘 ĐỀ MẪU
Hàm $L(x)$, với $0 \le x \le 1$, có đồ thị là đường cong Lorenz, không thể nhận giá trị nào tại $x = 0.4$?

::: pa
- A. 0.1
- B. 0.25
- C. 0.4
- D. 0.55
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. Đường Lorenz thỏa $L(0) = 0$, $L(1) = 1$ và $0 \le L(x) \le x$ (nằm dưới hoặc chạm đường $y = x$; xem hình ở câu 218).
2. Tại $x = 0.4$: cần $L(0.4) \le 0.4$.
3. Chỉ có $0.55 > 0.4$. Vậy $L(0.4)$ không thể bằng 0.55.

**Vì sao các phương án khác sai** (các giá trị này có thể xảy ra):
- A. $0.1 \le 0.4$: 40% người nghèo nhất nhận 10% thu nhập, rất bất bình đẳng nhưng vẫn có thể.
- B. $0.25 \le 0.4$: có thể.
- C. $0.4 = 0.4$: được phép (chạm đường chia đều).

**Lỗi dễ mắc:** chỉ kiểm tra $0 \le L(x) \le 1$ (cả 4 giá trị đều thỏa) nên không chọn được.
:::
::::

### Lỗi hay gặp

- **Quên nhân 2** trong công thức Gini (đề hay đặt sẵn đáp án bằng một nửa Gini đúng).
- **Kết luận ngược:** Gini **nhỏ** hơn mới là công bằng hơn.
- **Nguyên hàm lũy thừa thập phân sai:** $\int x^{1.7}\,dx = \dfrac{x^{2.7}}{2.7}$, chia cho số mũ **mới**.
- **Câu lý thuyết Lorenz:** nhớ $L(x) \le x$; giá trị bằng đúng $x$ vẫn được phép, chỉ giá trị **lớn hơn** $x$ mới bị loại.

::: luyen Luyện thêm dạng 7.2.a (bài biên soạn)
**L3.** Đường cong Lorenz của một nền kinh tế là $L(x) = x^4$. Chỉ số Gini bằng:

- A. $\dfrac{3}{10}$
- B. $\dfrac{3}{5}$
- C. $\dfrac{2}{5}$
- D. $\dfrac{4}{5}$

**L4.** Ngành X có chỉ số Gini 0.31, ngành Y có chỉ số Gini 0.42. Kết luận nào đúng?

- A. Ngành Y phân phối thu nhập công bằng hơn.
- B. Ngành X phân phối thu nhập công bằng hơn.
- C. Hai ngành công bằng như nhau vì Gini đều nhỏ hơn 1.
- D. Không so sánh được khi chưa biết hàm Lorenz.

**Đáp án và lời giải ngắn:**
- L3: **B.** $GI = 2\displaystyle\int_0^1 (x - x^4)\,dx = 2\left(\frac{1}{2} - \frac{1}{5}\right) = 2 \cdot \frac{3}{10} = \frac{3}{5}$. A là quên nhân 2.
- L4: **B.** Gini nhỏ hơn thì công bằng hơn; $0.31 < 0.42$. Chỉ số Gini đã đủ để so sánh, không cần hàm Lorenz.
:::

## Dạng 7.2.b. Giá trị trung bình của hàm số (thuộc chủ đề 7.2)

::: kien_thuc
**Trung bình của vài con số** thì cộng lại rồi chia cho số lượng: điểm 6, 7, 8 có trung bình $\dfrac{6 + 7 + 8}{3} = 7$.

**Trung bình của một hàm** trên đoạn $[a;\, b]$ (ví dụ doanh số thay đổi liên tục theo từng ngày) làm tương tự, nhưng "cộng lại" bằng **tích phân** và "chia cho số lượng" bằng **chia cho độ dài đoạn** $b - a$.

Hình dung bằng hình: dựng một hình chữ nhật đáy $[a;\, b]$, có cùng diện tích với miền dưới đường cong. Chiều cao của hình chữ nhật đó chính là giá trị trung bình.

**Đổi giờ ra biến $t$:** nếu đề nói "$t$ là số giờ kể từ 6 giờ sáng" thì 8 giờ sáng ứng với $t = 8 - 6 = 2$; 5 giờ chiều là 17 giờ, ứng với $t = 17 - 6 = 11$.
:::

![Giá trị trung bình là chiều cao hình chữ nhật](../hinh/b07-trung-binh-cau241.png)

*Nhìn vào đâu: miền xanh dưới đường $f(x) = 2x + 1$ từ 0 đến 4 có diện tích 20. Hình chữ nhật nét đứt đỏ rộng 4, cao 5 cũng có diện tích $4 \times 5 = 20$. Chiều cao 5 là giá trị trung bình. Phần tam giác của miền xanh nhô lên trên hình chữ nhật bù đúng cho phần hình chữ nhật nhô lên trên miền xanh.*

::: cong_thuc
**Giá trị trung bình** của $f$ trên $[a;\, b]$:

$$
V = \frac{1}{b - a}\int_a^b f(x)\,dx
$$

- $a$, $b$: đầu và cuối khoảng đề hỏi (đọc kỹ, đổi giờ, tháng ra biến).
- $b - a$: độ dài khoảng. **Luôn chia**, kể cả khi $b - a = 1$ (chia cho 1 thì kết quả giữ nguyên).
- Kiểm tra nhanh: $V$ phải nằm giữa giá trị nhỏ nhất và lớn nhất của $f$ trên đoạn.
:::

::: nhan_dien
- **Từ khóa:** "giá trị trung bình của hàm", "doanh số trung bình tháng", "nhiệt độ trung bình", "trung bình trong 6 tháng đầu".
- **Đề hỏi:** một con số $V$.
- **Các bước:**
  1. Xác định $a$, $b$ (đổi mốc thời gian ra biến nếu cần).
  2. Tính $\displaystyle\int_a^b f(x)\,dx$ (có thể cần đổi biến, xem Bài 6).
  3. Chia cho $b - a$.
  4. Kiểm tra kết quả nằm giữa giá trị nhỏ nhất và lớn nhất của $f$.
:::

::: vi_du
**Ví dụ 5 (tài liệu biên soạn).** Giá trị trung bình của $f(x) = 3x^2$ trên $[0;\, 2]$.

1. $a = 0$, $b = 2$, $b - a = 2$.
2. $\displaystyle\int_0^2 3x^2\,dx = \Big[x^3\Big]_0^2 = 8 - 0 = 8$.
3. $V = \dfrac{8}{2} = 4$.
4. Kiểm tra: $f(0) = 0$, $f(2) = 12$; $4$ nằm giữa 0 và 12. Đúng.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 7.2.b (4 câu)

:::: cau Câu 60 · Ví dụ 4, Bài 7 · 📖 Ví dụ bài giảng
Một nhà sản xuất xác định rằng $t$ tháng sau khi giới thiệu một sản phẩm mới, doanh số của công ty là $S(t) = \dfrac{750t}{\sqrt{4t^2 + 25}}$ nghìn đô la. Tìm doanh số trung bình tháng của công ty trong 6 tháng đầu tiên sau khi giới thiệu sản phẩm mới.

::: giai
**Kết quả:** $V = 250$ nghìn đô la mỗi tháng.

**Cách giải từng bước:**
1. Công thức: $V = \dfrac{1}{6 - 0}\displaystyle\int_0^6 S(t)\,dt$.
2. Tích phân cần **đổi biến** (Bài 6): đặt $u = 4t^2 + 25$. Đạo hàm: $\dfrac{du}{dt} = 8t \Rightarrow du = 8t\,dt \Rightarrow t\,dt = \dfrac{du}{8}$.
3. Thay vào: $\displaystyle\int \frac{750t}{\sqrt{4t^2 + 25}}\,dt = \int \frac{750}{\sqrt{u}} \cdot \frac{du}{8} = \frac{750}{8}\int u^{-1/2}\,du$.
4. Nguyên hàm của $u^{-1/2}$: cộng 1 vào mũ được $u^{1/2}$, chia cho $\dfrac{1}{2}$ tức là nhân 2: $2u^{1/2} = 2\sqrt{u}$.
5. Vậy nguyên hàm là $\dfrac{750}{8} \cdot 2\sqrt{u} = 187.5\sqrt{4t^2 + 25}$.
6. Thay cận: $t = 6$: $\sqrt{4 \cdot 36 + 25} = \sqrt{144 + 25} = \sqrt{169} = 13$. $t = 0$: $\sqrt{25} = 5$.
7. $\displaystyle\int_0^6 S(t)\,dt = 187.5(13 - 5) = 187.5 \cdot 8 = 1{,}500$ (nghìn đô la, tổng doanh số 6 tháng).
8. $V = \dfrac{1{,}500}{6} = 250$ nghìn đô la mỗi tháng.

![Doanh số trung bình câu 60](../hinh/b07-trung-binh-cau60.png)

*Nhìn vào đâu: doanh số tăng nhanh rồi chậm lại, đến tháng 6 khoảng 346.2. Đường nét đứt đỏ ở mức 250 là trung bình: hình chữ nhật cao 250, rộng 6 có diện tích 1,500, bằng diện tích miền xanh.*

**Lỗi dễ mắc:** quên chia cho 6 (ra 1,500 là **tổng** doanh số 6 tháng, không phải trung bình tháng); đổi biến quên hệ số $\dfrac{1}{8}$.
:::
::::

:::: cau Câu 164 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Nhiệt độ ở một vùng trong khoảng thời gian từ 6 giờ sáng đến 6 giờ tối được mô hình hóa bởi hàm: $T(t) = 3 - \dfrac{1}{3}(t - 4)^2$ với $0 \le t \le 12$, với $t$ là số giờ kể từ 6 giờ sáng. Nhiệt độ trung bình suốt thời gian làm việc (từ 8 giờ sáng tới 5 giờ chiều) là bao nhiêu?

::: pa
- A. $-\dfrac{4}{3}$
- B. $-\dfrac{5}{3}$
- C. $-2$
- D. $-\dfrac{7}{3}$
:::

::: giai
**Đáp án: A.**

*(Bản chụp gốc của hệ thống bị lỗi hiển thị dấu "nhỏ hơn hoặc bằng" trong điều kiện $0 \le t \le 12$; nội dung đề không đổi.)*

**Cách giải từng bước:**
1. Đổi giờ: 8 giờ sáng là $t = 8 - 6 = 2$; 5 giờ chiều là 17 giờ, $t = 17 - 6 = 11$. Vậy $a = 2$, $b = 11$, $b - a = 9$.
2. Nguyên hàm: $\displaystyle\int 3\,dt = 3t$. Với $\displaystyle\int (t - 4)^2\,dt$: coi $t - 4$ như một biến (đạo hàm của $t - 4$ là 1), nguyên hàm là $\dfrac{(t - 4)^3}{3}$. Nhân với $\dfrac{1}{3}$: $\dfrac{(t - 4)^3}{9}$.
3. Vậy $\displaystyle\int_2^{11} T(t)\,dt = \Big[3t - \frac{(t - 4)^3}{9}\Big]_2^{11}$.
4. Tại $t = 11$: $33 - \dfrac{7^3}{9} = 33 - \dfrac{343}{9} = \dfrac{297}{9} - \dfrac{343}{9} = -\dfrac{46}{9}$.
5. Tại $t = 2$: $6 - \dfrac{(-2)^3}{9} = 6 - \dfrac{-8}{9} = 6 + \dfrac{8}{9} = \dfrac{54}{9} + \dfrac{8}{9} = \dfrac{62}{9}$.
6. Hiệu: $-\dfrac{46}{9} - \dfrac{62}{9} = -\dfrac{108}{9} = -12$.
7. Trung bình: $V = \dfrac{-12}{9} = -\dfrac{4}{3}$.

![Nhiệt độ trung bình câu 164](../hinh/b07-trung-binh-cau164.png)

*Nhìn vào đâu: chỉ xét từ $t = 2$ (8 giờ) đến $t = 11$ (17 giờ). Phần xanh (nhiệt độ dương) nhỏ hơn nhiều so với phần đỏ (nhiệt độ âm, cuối buổi chiều lạnh rất nhanh), nên trung bình âm: đường tím nét đứt ở mức $-\frac{4}{3}$.*

**Vì sao các phương án khác sai:**
- D. $-\dfrac{7}{3}$: là trung bình **cả ngày** từ 6 giờ sáng đến 6 giờ tối ($t$ từ 0 đến 12): $\displaystyle\int_0^{12} T(t)\,dt = -28$, chia 12 ra $-\dfrac{7}{3}$. Sai vì đề chỉ hỏi giờ làm việc.
- C. $-2$: ra khi tính đúng tích phân $-12$ nhưng chia nhầm cho 6 thay vì 9.
- B. $-\dfrac{5}{3}$: nhiễu, không ứng với cách tính đúng nào.

**Lỗi dễ mắc:** dùng $t = 8$ và $t = 17$ (quên đổi mốc từ 6 giờ sáng); quên dấu khi thay $t = 2$: $(2 - 4)^3 = -8$, trừ một số âm thành cộng.
:::
::::

:::: cau Câu 204 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Giá trị trung bình của hàm $f(x) = x^2$ trên đoạn $[1, 2]$ là bao nhiêu?

::: pa
- A. 2
- B. $\dfrac{7}{3}$
- C. $\dfrac{8}{3}$
- D. 3
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $a = 1$, $b = 2$, $b - a = 1$.
2. $\displaystyle\int_1^2 x^2\,dx = \Big[\frac{x^3}{3}\Big]_1^2 = \frac{8}{3} - \frac{1}{3} = \frac{7}{3}$.
3. $V = \dfrac{1}{1} \cdot \dfrac{7}{3} = \dfrac{7}{3} \approx 2.33$.
4. Kiểm tra: $f(1) = 1$, $f(2) = 4$; $2.33$ nằm giữa 1 và 4.

**Vì sao các phương án khác sai:**
- C. $\dfrac{8}{3}$: chỉ thay cận trên $x = 2$, quên trừ giá trị tại cận dưới $\dfrac{1}{3}$.
- D. $3 = f(2) - f(1) = 4 - 1$: lấy hiệu giá trị **hàm** thay cho hiệu giá trị **nguyên hàm**.
- A. 2: nhiễu; nằm giữa 1 và 4 nên không loại được bằng kiểm tra nhanh, phải tính.

**Lỗi dễ mắc:** viết nguyên hàm của $x^2$ là $x^3$ (quên chia 3) ra $8 - 1 = 7$.
:::
::::

:::: cau Câu 241 · Đề mẫu 1 — Từ xa, câu 5 · 📘 ĐỀ MẪU
Giá trị trung bình của hàm $f(x) = 2x + 1$ trên đoạn $[0;4]$ là bao nhiêu?

::: pa
- A. 3
- B. 4
- C. 5
- D. 6
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. $a = 0$, $b = 4$, $b - a = 4$.
2. Nguyên hàm của $2x + 1$: $\dfrac{2x^2}{2} + x = x^2 + x$.
3. $\displaystyle\int_0^4 (2x + 1)\,dx = \Big[x^2 + x\Big]_0^4 = (16 + 4) - 0 = 20$.
4. $V = \dfrac{20}{4} = 5$.

Hình minh họa câu này nằm ở mục A của dạng (hình chữ nhật cao 5).

**Vì sao các phương án khác sai:**
- A. $3 = f(1)$: giá trị hàm tại một điểm, không phải trung bình.
- B. $4 = \dfrac{20}{5}$: chia nhầm cho 5 (đếm 5 số nguyên 0, 1, 2, 3, 4) thay vì độ dài đoạn là 4.
- D. $6 = \dfrac{24}{4}$: nguyên hàm sai thành $x^2 + 2x$.

**Lỗi dễ mắc:** quên chia cho 4 (ra 20). Mẹo kiểm tra: $f$ là hàm bậc nhất (đường thẳng) thì trung bình bằng giá trị tại **điểm giữa** đoạn, $f(2) = 5$.
:::
::::

### Lỗi hay gặp

- **Quên chia cho $(b - a)$**, ra tổng thay vì trung bình (câu 60 ra 1,500 thay vì 250).
- **Sai cận khi đổi mốc thời gian** ("$t$ là số giờ kể từ 6 giờ sáng" thì 8 giờ là $t = 2$).
- **Chỉ thay cận trên**, quên trừ giá trị nguyên hàm tại cận dưới.
- **Lấy giá trị hàm tại một điểm** thay cho trung bình.

::: luyen Luyện thêm dạng 7.2.b (bài biên soạn)
**L5.** Giá trị trung bình của $f(x) = x^3$ trên đoạn $[0;\, 2]$ là:

- A. 4
- B. 2
- C. 1
- D. 8

**L6.** Giá trị trung bình của $f(t) = 6t$ trên đoạn $[1;\, 3]$ là:

- A. 24
- B. 12
- C. 18
- D. 6

**Đáp án và lời giải ngắn:**
- L5: **B.** $\displaystyle\int_0^2 x^3\,dx = \Big[\frac{x^4}{4}\Big]_0^2 = 4$; chia cho $2 - 0 = 2$ được 2. A là quên chia, C là $f(1)$, D là $f(2)$.
- L6: **B.** $\displaystyle\int_1^3 6t\,dt = \Big[3t^2\Big]_1^3 = 27 - 3 = 24$; chia cho $3 - 1 = 2$ được 12. A là quên chia; kiểm tra: hàm bậc nhất nên trung bình bằng $f(2) = 12$.
:::

## Dạng 7.3. Giá trị tương lai và giá trị hiện tại của dòng thu nhập

::: kien_thuc
**Dòng thu nhập** (income stream): tiền chảy vào **liên tục** theo thời gian, như doanh thu của một hoạt động kinh doanh, và có thể đem đầu tư tiếp để sinh lời. $f(t)$ là **tốc độ** chảy vào (đô la mỗi năm) tại thời điểm $t$.

**Niên kim** (annuity): một loại dòng thu nhập đặc biệt, thanh toán đều đặn trong một thời hạn xác định, như lương hưu, trả góp mua xe, trả nợ thế chấp nhà.

**Lãi gộp liên tục** với lãi suất năm $r$: 1 đô la gửi hôm nay, sau $s$ năm thành $e^{rs}$ đô la. Ngược lại, 1 đô la nhận sau $t$ năm chỉ đáng $e^{-rt}$ đô la hôm nay (gọi là **chiết khấu**). Ví dụ $r = 5\%$: 1 đô la nhận sau 5 năm đáng $e^{-0.25} \approx 0.7788$ đô la hôm nay.

- **Giá trị tương lai** $FV$: đến cuối kỳ $T$, tài khoản có bao nhiêu (tiền đã chuyển vào cộng tiền lãi). Khoản tiền vào lúc $t$ còn $T - t$ năm để sinh lãi, nên được nhân $e^{r(T - t)}$.
- **Giá trị hiện tại** $PV$: toàn bộ dòng tiền đó đáng bao nhiêu **hôm nay**. Khoản vào lúc $t$ được nhân $e^{-rt}$.
- Hai giá trị liên hệ: $FV = PV \cdot e^{rT}$ (nhận xét thêm, không ghi trong bài giảng, suy ra trực tiếp từ hai công thức).

**So sánh hai dự án đầu tư:** mỗi dự án phải bỏ ra chi phí ban đầu $C$. **Giá trị ròng** $= PV - C$. Dự án nào có giá trị ròng lớn hơn thì tốt hơn.

**Kỹ năng cần nhắc lại:**
- Gộp mũ: $e^{a} \cdot e^{b} = e^{a + b}$. Ví dụ $e^{0.03t} \cdot e^{-0.05t} = e^{-0.02t}$. Tách mũ: $e^{0.08(2 - t)} = e^{0.16 - 0.08t} = e^{0.16} \cdot e^{-0.08t}$.
- Tính $e^{x}$ bằng máy tính (phím $e^{x}$), giữ ít nhất 4 chữ số thập phân.
- Dòng thu nhập dạng $a + bt$ cần **tích phân từng phần** cho phần $t e^{-rt}$ (Bài 8, Dạng 8.1). Dòng kéo dài **vô hạn** cần **tích phân suy rộng** (Bài 9, Dạng 9.2): cho cận trên $b$ tiến ra vô cùng, khi đó $e^{-rb}$ tiến về 0.
:::

![Giá trị hiện tại là diện tích dưới đường đã chiết khấu](../hinh/b07-pv-cau220.png)

*Nhìn vào đâu (câu 220): đường nét đứt là 1,000 đô la nhận mỗi năm. Đường xanh $1000e^{-0.05t}$ là giá trị hôm nay của khoản đó, càng về sau càng thấp (đến năm 5 chỉ còn 778.8). Diện tích vùng xanh, khoảng 4,424, là $PV$; nhỏ hơn 5,000 vì tiền nhận về sau đáng ít hơn tiền hôm nay.*

::: cong_thuc
Dòng thu nhập tốc độ $f(t)$, trong $T$ năm, lãi suất năm $r$ gộp liên tục:

$$
FV = \int_0^T f(t)\, e^{r(T - t)}\,dt, \qquad PV = \int_0^T f(t)\, e^{-rt}\,dt
$$

- $f(t)$: tốc độ dòng thu nhập (đô la/năm); $r$: lãi suất viết dạng thập phân ($8\% = 0.08$); $T$: số năm.
- $FV$ dùng mũ $r(T - t)$; $PV$ dùng mũ $-rt$.

Giá trị ròng của dự án và hai tích phân hay dùng:

$$
\text{Giá trị ròng} = PV - C, \qquad \int_0^T e^{-kt}\,dt = \frac{1 - e^{-kT}}{k}, \qquad \int_0^{\infty} t e^{-rt}\,dt = \frac{1}{r^2}
$$

- Với dòng **hằng số** $f(t) = A$: $PV = \dfrac{A(1 - e^{-rT})}{r}$, $FV = \dfrac{A(e^{rT} - 1)}{r}$.
- Dòng vô hạn hằng số: $\displaystyle\int_0^{\infty} A e^{-rt}\,dt = \frac{A}{r}$.
:::

::: nhan_dien
- **Từ khóa:** "dòng thu nhập liên tục", "niên kim", "lãi suất ... được tính gộp liên tục", "giá trị bao nhiêu vào cuối ... năm" (FV), "giá trị hiện tại" (PV), "dự án nào tốt hơn" (giá trị ròng), "khoảng thời gian vô hạn" (tích phân suy rộng).
- **Đề hỏi:** $FV$, $PV$, hoặc chọn dự án.
- **Các bước:**
  1. Đọc ra $f(t)$, $r$ (thập phân), $T$, chi phí $C$ nếu có.
  2. Chọn công thức: hỏi giá trị **cuối kỳ** thì $FV$; hỏi giá trị **hôm nay** thì $PV$.
  3. Gộp hoặc tách mũ $e$ để còn dạng $e^{-kt}$; đưa hằng số ra ngoài dấu tích phân.
  4. Tính tích phân (dùng mẹo $\dfrac{1 - e^{-kT}}{k}$), bấm máy giá trị $e$.
  5. So sánh dự án: tính $PV - C$ cho từng dự án.
:::

::: vi_du
**Ví dụ 6 (tài liệu biên soạn).** Dòng thu nhập hằng $f(t) = 500$ đô la mỗi năm trong 2 năm, lãi suất 10% gộp liên tục. Tính $PV$ và $FV$.

1. $r = 0.1$, $T = 2$.
2. $PV = \displaystyle\int_0^2 500e^{-0.1t}\,dt = 500 \cdot \frac{1 - e^{-0.2}}{0.1} = 5{,}000(1 - e^{-0.2})$.
3. $e^{-0.2} \approx 0.8187$ nên $PV \approx 5{,}000 \times 0.1813 \approx 906.35$ đô la (tính đủ số lẻ: $906.35$).
4. $FV = PV \cdot e^{0.2} \approx 906.35 \times 1.2214 \approx 1{,}107.01$ đô la. Hoặc tính thẳng: $FV = 5{,}000(e^{0.2} - 1) \approx 5{,}000 \times 0.2214 \approx 1{,}107.01$.
5. So sánh: tổng tiền chuyển vào là $500 \times 2 = 1{,}000$. $PV$ nhỏ hơn 1,000 (tiền tương lai bị chiết khấu), $FV$ lớn hơn 1,000 (có thêm lãi). Đúng như mong đợi.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 7.3 (5 câu)

:::: cau Câu 61 · Ví dụ 5, Bài 7 · 📖 Ví dụ bài giảng
Yuanxi có một niên kim trả 1,200 đô la mỗi năm và sinh lợi với lãi suất hàng năm 8%, được tính gộp liên tục. Tài khoản của Yuanxi có giá trị bao nhiêu vào thời điểm cuối 2 năm? Giả sử rằng niên kim được trả liên tục vào tài khoản.

::: giai
**Kết quả:** $FV \approx 2{,}602.66$ đô la.

**Cách giải từng bước:**
1. Hỏi giá trị **cuối 2 năm** nên dùng $FV = \displaystyle\int_0^T f(t)\,e^{r(T - t)}\,dt$.
2. Số liệu: $f(t) = 1{,}200$; $r = 0.08$; $T = 2$.
3. Tách mũ: $e^{0.08(2 - t)} = e^{0.16 - 0.08t} = e^{0.16} \cdot e^{-0.08t}$. Hằng số $1{,}200e^{0.16}$ đưa ra ngoài:

$$
FV = 1{,}200e^{0.16}\int_0^2 e^{-0.08t}\,dt = 1{,}200e^{0.16} \cdot \frac{1 - e^{-0.16}}{0.08}
$$

4. Rút gọn: $\dfrac{1{,}200}{0.08} = 15{,}000$, và $e^{0.16}(1 - e^{-0.16}) = e^{0.16} - 1$. Vậy $FV = 15{,}000(e^{0.16} - 1)$.
5. Bấm máy: $e^{0.16} \approx 1.173511$, nên $FV \approx 15{,}000 \times 0.173511 \approx 2{,}602.66$ đô la.
6. Kiểm tra: tổng tiền chuyển vào $1{,}200 \times 2 = 2{,}400$; $FV$ lớn hơn một chút nhờ tiền lãi. Hợp lý.

**Lỗi dễ mắc:** dùng công thức $PV$ ($e^{-rt}$) ra khoảng 2,217.84; lấy $1{,}200 \times 2 = 2{,}400$ (bỏ qua tiền lãi); viết $e^{0.08(t - 2)}$ (ngược dấu).
:::
::::

:::: cau Câu 62 · Ví dụ 6, Bài 7 · 📖 Ví dụ bài giảng
June đang phải đưa ra quyết định lựa chọn một trong hai dự án đầu tư. Dự án thứ nhất phải chi 9,000 đô la và được kỳ vọng tạo ra dòng thu nhập liên tục với tốc độ $f_1(t) = 3{,}000e^{0.03t}$ đô la mỗi năm. Dự án thứ hai là một niên kim mà cô ấy phải trả 12,000 đô la, dự án này dự kiến tạo ra dòng thu nhập với tốc độ hằng $f_2(t) = 4{,}000$ đô la mỗi năm. Nếu lãi suất hiện hành cố định ở mức 5% mỗi năm và được tính gộp liên tục thì dự án nào tốt hơn trong khoảng thời gian 5 năm?

::: giai
**Kết quả:** giá trị ròng dự án 1 khoảng 5,274.39 đô la, dự án 2 khoảng 5,695.94 đô la, nên **dự án thứ hai tốt hơn**.

**Cách giải từng bước:**
1. So sánh dự án thì dùng giá trị ròng $= PV - C$, với $PV = \displaystyle\int_0^T f(t)\,e^{-rt}\,dt$.
2. Số liệu: $r = 0.05$; $T = 5$; $C_1 = 9{,}000$; $C_2 = 12{,}000$.
3. **Dự án 1.** Gộp mũ: $3{,}000e^{0.03t} \cdot e^{-0.05t} = 3{,}000e^{0.03t - 0.05t} = 3{,}000e^{-0.02t}$.

$$
PV_1 = \int_0^5 3{,}000e^{-0.02t}\,dt = 3{,}000 \cdot \frac{1 - e^{-0.1}}{0.02} = 150{,}000(1 - e^{-0.1})
$$

4. $e^{-0.1} \approx 0.9048374$, nên $1 - e^{-0.1} \approx 0.0951626$ và $PV_1 \approx 14{,}274.39$. Giá trị ròng: $14{,}274.39 - 9{,}000 = 5{,}274.39$ đô la.
5. **Dự án 2.**

$$
PV_2 = \int_0^5 4{,}000e^{-0.05t}\,dt = 4{,}000 \cdot \frac{1 - e^{-0.25}}{0.05} = 80{,}000(1 - e^{-0.25})
$$

6. $e^{-0.25} \approx 0.7788008$, nên $1 - e^{-0.25} \approx 0.2211992$ và $PV_2 \approx 17{,}695.94$. Giá trị ròng: $17{,}695.94 - 12{,}000 = 5{,}695.94$ đô la.
7. So sánh: $5{,}695.94 > 5{,}274.39$, chọn dự án 2.

**Lỗi dễ mắc:** gộp mũ sai thành $e^{0.08t}$ hoặc $e^{-0.08t}$ (cộng 0.03 với 0.05); dùng $FV$ thay cho $PV$; chỉ so $PV$ mà quên trừ chi phí ban đầu (nếu chỉ so $PV$ vẫn chọn dự án 2, nhưng lập luận sai và dễ sai ở bài khác).
:::
::::

:::: cau Câu 220 · Hệ thống — LTTN Bài 7 · 🖥️ Hệ thống
Một người thực hiện một hoạt động kinh doanh, dự kiến tạo ra dòng thu nhập với tốc độ hằng $f(t) = 1{,}000$ đô la mỗi năm. Nếu lãi suất hiện hành cố định ở mức 5% mỗi năm và được tính gộp liên tục thì giá trị hiện tại của dòng thu nhập này trong 5 năm là bao nhiêu?

::: pa
- A. 4,404 đô la
- B. 4,414 đô la
- C. 4,424 đô la
- D. 4,434 đô la
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Hỏi giá trị hiện tại: $PV = \displaystyle\int_0^T f(t)\,e^{-rt}\,dt$ với $f(t) = 1{,}000$, $r = 0.05$, $T = 5$.
2. $PV = 1{,}000\displaystyle\int_0^5 e^{-0.05t}\,dt = 1{,}000 \cdot \frac{1 - e^{-0.25}}{0.05} = 20{,}000(1 - e^{-0.25})$.
3. $e^{-0.25} \approx 0.7788$, nên $1 - e^{-0.25} \approx 0.2212$.
4. $PV \approx 20{,}000 \times 0.2212 \approx 4{,}423.98 \approx 4{,}424$ đô la.

Hình của câu này nằm ở mục A của dạng.

**Vì sao các phương án khác sai:**
- A, B, D chỉ lệch đáp án đúng 10 đến 20 đô la: đây là nhiễu để bắt lỗi **làm tròn quá sớm**. Ví dụ lấy $e^{-0.25} \approx 0.78$ ra $20{,}000 \times 0.22 = 4{,}400$, gần A nhất. Phải giữ ít nhất 4 chữ số thập phân.
- Nếu nhầm sang $FV$: $20{,}000(e^{0.25} - 1) \approx 5{,}680.51$, không có trong phương án.

**Lỗi dễ mắc:** dùng công thức $FV$; quên nhân 1,000; lấy $1{,}000 \times 5 = 5{,}000$ (bỏ qua chiết khấu).
:::
::::

:::: cau Câu 265 · Đề mẫu 2 — Từ xa, câu 10 (tự luận) · 📘 ĐỀ MẪU
Minh đang xem xét một khoản đầu tư trong 4 năm. Anh ấy ước tính rằng $t$ năm sau kể từ bây giờ, khoản đầu tư sẽ tạo ra một dòng thu nhập liên tục với tốc độ $5{,}000 + 80t$ đô-la mỗi năm. Nếu lãi suất hiện hành giữ ổn định ở mức 6% mỗi năm, được tính gộp liên tục trong suốt khoảng thời gian 4 năm thì khoản đầu tư của anh ấy có giá trị bao nhiêu ở thời điểm 4 năm sau kể từ bây giờ?

::: giai
**Kết quả (theo đáp án đề mẫu):** khoảng **23,304 đô la**. Tự tính lại chính xác: khoảng 23,298.5 đô la (xem hộp chú ý).

**Cách giải từng bước:**
1. Hỏi giá trị **4 năm sau** nên dùng $FV$. Tách $e^{r(T - t)} = e^{rT} \cdot e^{-rt}$:

$$
FV = e^{rT}\int_0^T f(t)\,e^{-rt}\,dt = e^{0.24}\int_0^4 (5{,}000 + 80t)\,e^{-0.06t}\,dt
$$

2. Gọi $I = \displaystyle\int_0^4 (5{,}000 + 80t)\,e^{-0.06t}\,dt$. Tách thành hai phần: $I = 5{,}000\displaystyle\int_0^4 e^{-0.06t}\,dt + 80\displaystyle\int_0^4 t\,e^{-0.06t}\,dt$.
3. **Phần 1:** $\displaystyle\int_0^4 e^{-0.06t}\,dt = \frac{1 - e^{-0.24}}{0.06}$. Bấm máy $e^{-0.24} \approx 0.786628$, nên $\dfrac{0.213372}{0.06} \approx 3.556202$. Nhân 5,000: khoảng $17{,}781.01$.
4. **Phần 2** dùng tích phân từng phần $\int u\,dv = uv - \int v\,du$ (Bài 8, Dạng 8.1): chọn $u = t$ thì $du = dt$; $dv = e^{-0.06t}\,dt$ thì $v = \dfrac{e^{-0.06t}}{-0.06}$.

$$
\int_0^4 t\,e^{-0.06t}\,dt = \Big[\frac{-t\,e^{-0.06t}}{0.06}\Big]_0^4 + \frac{1}{0.06}\int_0^4 e^{-0.06t}\,dt
$$

5. Số hạng đầu: $\dfrac{-4 \times 0.786628}{0.06} - 0 \approx -52.4419$. Số hạng sau: $\dfrac{3.556202}{0.06} \approx 59.2700$. Cộng: $\approx 6.8282$. Nhân 80: khoảng $546.25$.
6. $I \approx 17{,}781.01 + 546.25 = 18{,}327.26$.
7. $e^{0.24} \approx 1.271249$, nên $FV \approx 1.271249 \times 18{,}327.26 \approx 23{,}298.5$ đô la.

::: chu_y
**Đáp án đề mẫu ghi khoảng 23,304 đô la; tự tính ra khoảng 23,298.5 đô la.** Các bước trung gian của đề mẫu đều khớp ($I \approx 18{,}327.24$, $e^{0.24} \approx 1.27125$), nhưng phép nhân cuối $1.27125 \times 18{,}327.24$ thực ra bằng khoảng 23,298.6, không phải 23,304. Chênh khoảng 5.5 đô la là do **lỗi nhân ở bước cuối** của đáp án, không phải do cách làm. Khi đi thi, cứ trình bày đúng các bước như trên; kết quả 23,298.5 (hoặc làm tròn 23,299) là đúng.
:::

**Lỗi dễ mắc:** tính xong $I$ rồi dừng (đó mới gần là giá trị hiện tại, quên nhân $e^{rT}$); sai dấu mũ $e^{-rt}$; trong tích phân từng phần quên số hạng $\dfrac{1}{0.06}\displaystyle\int e^{-0.06t}\,dt$.

Bài giải theo kiểu đi thi: xem PDF2, phần dòng thu nhập.
:::
::::

:::: cau Câu 280 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Người ta xác định được rằng $t$ năm sau kể từ bây giờ, một khu căn hộ phức hợp sẽ sinh ra lợi nhuận cho chủ sở hữu với tốc độ $f(t) = 100{,}000 + 900t$ đô-la mỗi năm. Nếu lợi nhuận được sinh ra trong khoảng thời gian vô hạn và lãi suất hiện hành hằng năm ổn định ở mức 5%, được tính gộp liên tục thì giá trị hiện tại của khu căn hộ phức hợp là bao nhiêu?

::: pa
- A. 3,100,000 đô la
- B. 2,580,000 đô la
- C. 2,360,000 đô la
- D. 4,210,000 đô la
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. "Khoảng thời gian vô hạn" nên $PV = \displaystyle\int_0^{\infty} f(t)\,e^{-rt}\,dt$ với $r = 0.05$ (tích phân suy rộng, Bài 9).
2. Tách: $PV = 100{,}000\displaystyle\int_0^{\infty} e^{-0.05t}\,dt + 900\int_0^{\infty} t\,e^{-0.05t}\,dt$.
3. **Phần 1:** $\displaystyle\int_0^{b} e^{-0.05t}\,dt = \frac{1 - e^{-0.05b}}{0.05}$. Khi $b$ tiến ra vô cùng, $e^{-0.05b}$ tiến về 0, nên tích phân bằng $\dfrac{1}{0.05} = 20$. Nhân $100{,}000$: $2{,}000{,}000$.
4. **Phần 2:** dùng công thức $\displaystyle\int_0^{\infty} t\,e^{-rt}\,dt = \frac{1}{r^2}$ (có được bằng tích phân từng phần như câu 265 rồi cho cận ra vô cùng). Với $r = 0.05$: $r^2 = 0.0025$, $\dfrac{1}{0.0025} = 400$. Nhân 900: $360{,}000$.
5. $PV = 2{,}000{,}000 + 360{,}000 = 2{,}360{,}000$ đô la.

**Vì sao các phương án khác sai:**
- Riêng phần 1 đã là 2,000,000 và phần 2 dương, nên đáp án phải lớn hơn 2,000,000 một chút. Phần 2 bằng $900 \times 400 = 360{,}000$ chứ không thể tới 580,000 (B), 1,100,000 (A) hay 2,210,000 (D).
- Nếu nhầm $\dfrac{1}{r}$ thay cho $\dfrac{1}{r^2}$ ở phần 2 thì ra $2{,}000{,}000 + 18{,}000 = 2{,}018{,}000$, cũng không có trong phương án. A, B, D là nhiễu.

**Lỗi dễ mắc:** quên công thức $\dfrac{1}{r^2}$; nhầm $r^2 = 0.025$ (đúng là $0.0025$).
:::
::::

### Lỗi hay gặp

- **Lẫn $FV$ và $PV$:** $FV$ dùng $e^{r(T - t)}$, $PV$ dùng $e^{-rt}$. Hỏi "giá trị vào cuối ... năm" là $FV$.
- **Gộp mũ sai:** $e^{0.03t} \cdot e^{-0.05t} = e^{-0.02t}$ (cộng số mũ có dấu), không phải $e^{0.08t}$.
- **Quên trừ chi phí ban đầu** khi so sánh dự án.
- **Làm tròn $e^{x}$ quá sớm**, các phương án chỉ chênh vài chục đô la.
- **Dòng $a + bt$:** quên phần tích phân từng phần, hoặc quên nhân $e^{rT}$ khi tính $FV$.

::: luyen Luyện thêm dạng 7.3 (bài biên soạn)
**L7.** Dòng thu nhập hằng 2,000 đô la mỗi năm trong 3 năm, lãi suất 10% mỗi năm gộp liên tục. Giá trị hiện tại của dòng thu nhập là khoảng:

- A. 5,184 đô la
- B. 6,000 đô la
- C. 6,997 đô la
- D. 4,445 đô la

**L8.** Với dòng thu nhập ở câu L7, giá trị tương lai vào cuối năm thứ 3 là khoảng:

- A. 5,184 đô la
- B. 6,000 đô la
- C. 6,997 đô la
- D. 8,100 đô la

**Đáp án và lời giải ngắn:**
- L7: **A.** $PV = 2{,}000 \cdot \dfrac{1 - e^{-0.3}}{0.1} = 20{,}000(1 - 0.740818) \approx 5{,}183.64$. B là không chiết khấu ($2{,}000 \times 3$), C là $FV$, D là chiết khấu cả 6,000 về như nhận hết vào cuối năm 3 ($6{,}000e^{-0.3}$).
- L8: **C.** $FV = 20{,}000(e^{0.3} - 1) = 20{,}000 \times 0.349859 \approx 6{,}997.18$. Kiểm tra: $PV \cdot e^{0.3} \approx 5{,}183.64 \times 1.349859 \approx 6{,}997.18$.
:::

## Dạng 7.4. Mức sẵn lòng chi tiêu, thặng dư tiêu dùng và thặng dư sản xuất

::: kien_thuc
**Đường cầu** $p = D(q)$: muốn người mua mua $q$ đơn vị thì giá phải là $D(q)$. Đọc theo hướng khác: chiếc thứ nhất có người sẵn lòng trả giá rất cao, chiếc càng về sau người mua càng chỉ chịu trả thấp. Vì vậy đường cầu **đi xuống**.

**Mức sẵn lòng chi tiêu** $WS$ cho $q_0$ đơn vị: cộng mức giá cao nhất người mua chịu trả cho từng đơn vị, từ đơn vị đầu đến đơn vị thứ $q_0$. "Cộng liên tục" là tích phân, tức **toàn bộ diện tích dưới đường cầu** từ 0 đến $q_0$.

**Thặng dư tiêu dùng** $CS$: trên thị trường, **mọi** đơn vị đều bán cùng một giá $p_0 = D(q_0)$, nên người mua thực trả $p_0 q_0$ (diện tích hình chữ nhật). Phần sẵn lòng trả mà không phải trả chính là "lời" của người mua: $CS = WS - p_0 q_0$, là miền **giữa đường cầu và đường ngang** $p = p_0$.

Ví dụ số nhỏ: người thứ nhất sẵn lòng trả 10, người thứ hai 8, người thứ ba 6; giá bán là 6. Ba người sẵn lòng trả tổng $10 + 8 + 6 = 24$, thực trả $3 \times 6 = 18$, thặng dư $24 - 18 = 6$.

**Đường cung** $p = S(q)$: nhà sản xuất chịu bán $q$ đơn vị khi giá là $S(q)$; đường **đi lên**. Diện tích dưới đường cung là số tiền tối thiểu nhà sản xuất chịu nhận. **Thặng dư sản xuất** $PS$ = tiền thực nhận $p_0 q_0$ trừ diện tích dưới đường cung; là miền **giữa đường ngang** $p = p_0$ **và đường cung**.

**Điểm cân bằng** $(q_0;\, p_0)$: nơi đường cung cắt đường cầu, $S(q_0) = D(q_0) = p_0$.

**Khi đề chỉ cho bảng số liệu** (không cho công thức), diện tích dưới đường cung được ước tính bằng **quy tắc hình thang** (Bài 9, Dạng 9.1): nối các điểm bằng đoạn thẳng, cộng diện tích các hình thang. Một hình thang có hai đáy $p_i$, $p_{i+1}$, chiều cao $h$ có diện tích $\dfrac{(p_i + p_{i+1})h}{2}$.
:::

![Thặng dư tiêu dùng và thặng dư sản xuất câu 64](../hinh/b07-cs-ps-cau64.png)

*Nhìn vào đâu: đường cầu xanh đi xuống, đường cung đỏ đi lên, cắt nhau tại cân bằng (10; 80). Vùng xanh (trên giá 80, dưới đường cầu) là $CS$; vùng đỏ (dưới giá 80, trên đường cung) là $PS$. Lưu ý trục $p$ bắt đầu từ 40 để thấy rõ hai vùng.*

::: cong_thuc
$$
\begin{aligned}
WS &= \int_0^{q_0} D(q)\,dq \\
CS &= \int_0^{q_0} D(q)\,dq - p_0 q_0 = \big[\text{sẵn lòng chi}\big] - \big[\text{chi thực tế}\big] \\
PS &= p_0 q_0 - \int_0^{q_0} S(q)\,dq = \big[\text{nhận thực tế}\big] - \big[\text{sẵn lòng chấp nhận}\big]
\end{aligned}
$$

- $D(q)$: hàm cầu; $S(q)$: hàm cung; $q_0$: lượng mua bán; $p_0$: giá tại $q_0$.
- $CS$: tích phân **trừ** $p_0 q_0$. $PS$: $p_0 q_0$ **trừ** tích phân. Cả hai luôn dương.
- Đơn vị = đơn vị của $q$ × đơn vị của $p$ (ví dụ $q$ nghìn chiếc, $p$ đô la/chiếc thì kết quả là nghìn đô la).
- Hàm bậc nhất thì $CS$, $PS$ là **tam giác**: diện tích $= \dfrac{1}{2} \times \text{đáy} \times \text{cao}$, dùng để kiểm tra nhanh.
:::

::: nhan_dien
- **Từ khóa:**
  - "sẵn lòng chi bao nhiêu để mua đến $q_0$ đơn vị", "tổng số tiền người mua sẵn lòng chi trả": $WS$, **không trừ** gì.
  - "thặng dư của người tiêu dùng": $CS$, phải trừ $p_0 q_0$.
  - "thặng dư của nhà sản xuất", hàm cung, bảng cung: $PS$.
  - "mức giá cân bằng": giải $S(q) = D(q)$ trước.
- **Các bước:**
  1. Tìm $q_0$: đề cho sẵn, hoặc giải $S(q) = D(q)$ (bỏ nghiệm âm).
  2. Tìm $p_0$: thay $q_0$ vào hàm (cân bằng thì thay vào cả hai hàm để kiểm tra).
  3. Tính tích phân dưới đường cầu hoặc đường cung từ 0 đến $q_0$ (bảng số liệu thì dùng hình thang).
  4. Áp công thức $WS$, $CS$ hoặc $PS$; ghi đơn vị.
:::

::: vi_du
**Ví dụ 7 (tài liệu biên soạn).** Cầu $p = 12 - q$. Tính $WS$ và $CS$ khi mua 4 đơn vị.

1. $q_0 = 4$, $p_0 = 12 - 4 = 8$.
2. $WS = \displaystyle\int_0^4 (12 - q)\,dq = \Big[12q - \frac{q^2}{2}\Big]_0^4 = 48 - 8 = 40$.
3. $CS = 40 - 8 \times 4 = 40 - 32 = 8$.
4. Kiểm tra bằng tam giác: đáy 4, cao $12 - 8 = 4$, diện tích $\dfrac{1}{2} \times 4 \times 4 = 8$. Khớp.

**Ví dụ 8 (tài liệu biên soạn).** Cung $p = 2 + q$. Tính $PS$ khi cung 4 đơn vị.

1. $p_0 = 2 + 4 = 6$; $p_0 q_0 = 24$.
2. $\displaystyle\int_0^4 (2 + q)\,dq = \Big[2q + \frac{q^2}{2}\Big]_0^4 = 8 + 8 = 16$.
3. $PS = 24 - 16 = 8$. Tam giác: đáy 4, cao $6 - 2 = 4$, diện tích 8. Khớp.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 7.4 (8 câu)

:::: cau Câu 63 · Ví dụ 7, Bài 7 · 📖 Ví dụ bài giảng
Rashid là quản lý một trang trại. Anh ấy xác định rằng $q$ tấn ngũ cốc sẽ được bán khi giá là $p = 10(25 - q^2)$ đô la mỗi tấn. Tìm tổng số tiền người mua sẵn lòng chi trả cho 3 tấn ngũ cốc.

::: giai
**Kết quả:** $WS = 660$ đô la.

**Cách giải từng bước:**
1. "Tổng số tiền người mua sẵn lòng chi trả" là $WS = \displaystyle\int_0^{q_0} D(q)\,dq$ với $D(q) = 10(25 - q^2)$, $q_0 = 3$.
2. Nhân phá ngoặc cho dễ: $10(25 - q^2) = 250 - 10q^2$.
3. Nguyên hàm: $250q - \dfrac{10q^3}{3}$.
4. Tại $q = 3$: $250 \times 3 - \dfrac{10 \times 27}{3} = 750 - 90 = 660$. Tại $q = 0$: 0.
5. $WS = 660$ đô la.

![Mức sẵn lòng chi câu 63](../hinh/b07-ws-cau63.png)

*Nhìn vào đâu: toàn bộ vùng xanh dưới đường cầu từ 0 đến 3 tấn là 660. Hình chữ nhật nét đứt đỏ (3 tấn × giá 160) chỉ là 480, tức là số tiền thực trả nếu bán cùng giá 160; phần chênh 180 là thặng dư tiêu dùng, đề không hỏi.*

**Lỗi dễ mắc:** trừ thêm $p_0 q_0$ (nhầm sang thặng dư tiêu dùng, ra 180); tính giá $p(3) = 160$ rồi nhân 3 ra 480 (nhầm chi thực tế với mức sẵn lòng chi).
:::
::::

:::: cau Câu 64 · Ví dụ 8, Bài 7 · 📖 Ví dụ bài giảng
Một nhà sản xuất lốp xe ước tính rằng $q$ (nghìn) lốp sẽ được các nhà bán buôn mua khi giá là $p = D(q) = -0.1q^2 + 90$ đô la mỗi chiếc. Mặt khác, cùng số lượng lốp như thế sẽ được nhà sản xuất cung cấp khi giá là $p = S(q) = 0.2q^2 + q + 50$ đô la mỗi chiếc.

- a) Tìm mức giá cân bằng và lượng cung, lượng cầu ở mức giá đó.
- b) Xác định thặng dư của người tiêu dùng và thặng dư của nhà sản xuất tại mức giá cân bằng.

::: giai
**Kết quả:** a) $q_0 = 10$ nghìn lốp, $p_0 = 80$ đô la mỗi chiếc. b) $CS \approx 66.67$ nghìn đô la, $PS \approx 183.33$ nghìn đô la.

**Cách giải từng bước:**

**a)**
1. Cân bằng: $S(q) = D(q) \Rightarrow 0.2q^2 + q + 50 = -0.1q^2 + 90$.
2. Chuyển hết sang vế trái: $0.2q^2 + 0.1q^2 + q + 50 - 90 = 0 \Rightarrow 0.3q^2 + q - 40 = 0$.
3. $\Delta = 1^2 - 4 \times 0.3 \times (-40) = 1 + 48 = 49$; $\sqrt{49} = 7$.
4. $q = \dfrac{-1 + 7}{2 \times 0.3} = \dfrac{6}{0.6} = 10$ hoặc $q = \dfrac{-1 - 7}{0.6} \approx -13.33$ (loại vì lượng không âm).
5. $p_0 = D(10) = -0.1 \times 100 + 90 = 80$. Kiểm tra: $S(10) = 0.2 \times 100 + 10 + 50 = 80$. Khớp.
6. Lượng cung = lượng cầu = 10 nghìn lốp, giá cân bằng 80 đô la mỗi chiếc.

**b)**
1. $p_0 q_0 = 80 \times 10 = 800$.
2. Dưới đường cầu: $\displaystyle\int_0^{10} (-0.1q^2 + 90)\,dq = \Big[-\frac{0.1q^3}{3} + 90q\Big]_0^{10} = -\frac{100}{3} + 900 \approx 866.67$.
3. $CS \approx 866.67 - 800 = 66.67$ nghìn đô la.
4. Dưới đường cung: $\displaystyle\int_0^{10} (0.2q^2 + q + 50)\,dq = \Big[\frac{0.2q^3}{3} + \frac{q^2}{2} + 50q\Big]_0^{10} = \frac{200}{3} + 50 + 500 \approx 616.67$.
5. $PS \approx 800 - 616.67 = 183.33$ nghìn đô la.
6. Đơn vị: $q$ tính bằng nghìn lốp, $p$ bằng đô la/chiếc, nên $CS$, $PS$ tính bằng nghìn đô la (khoảng 66,670 và 183,330 đô la).

Hình của câu này nằm ở mục A của dạng.

**Lỗi dễ mắc:** giữ nghiệm âm; tính $PS = \displaystyle\int S - p_0 q_0$ (ngược dấu, ra số âm); quên đơn vị nghìn đô la; chỉ tính $p_0$ từ một hàm mà không kiểm tra hàm kia.

Bài giải theo kiểu đi thi: xem PDF2, phần thặng dư.
:::
::::

:::: cau Câu 190 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Nhà sản xuất sẽ cung cấp $q$ đơn vị một loại hàng hóa khi giá hàng hoá đó là $p = 8 + 2q$ đô la mỗi đơn vị. Thặng dư của nhà sản xuất khi cung cấp 4 đơn vị hàng hóa đó là bao nhiêu?

::: pa
- A. 15 đô la
- B. 16 đô la
- C. 17 đô la
- D. 18 đô la
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $q_0 = 4$; $p_0 = 8 + 2 \times 4 = 16$; tiền thực nhận $p_0 q_0 = 16 \times 4 = 64$.
2. Dưới đường cung: $\displaystyle\int_0^4 (8 + 2q)\,dq = \Big[8q + q^2\Big]_0^4 = 32 + 16 = 48$.
3. $PS = 64 - 48 = 16$ đô la.
4. Kiểm tra bằng tam giác: đáy 4, cao $16 - 8 = 8$, diện tích $\dfrac{1}{2} \times 4 \times 8 = 16$. Khớp.

![Thặng dư sản xuất câu 190](../hinh/b07-ps-cau190.png)

*Nhìn vào đâu: vùng đỏ là tam giác giữa đường ngang giá 16 và đường cung, từ $q = 0$ đến $q = 4$; diện tích 16. Vùng xám bên dưới (48) là số tiền tối thiểu nhà sản xuất chịu nhận.*

**Vì sao các phương án khác sai:**
- A, C, D lệch 1 đến 2 đô la so với đáp án đúng, là nhiễu để bắt lỗi cộng trừ. Kiểm tra bằng tam giác thấy ngay 16.

**Lỗi dễ mắc:** dùng công thức $CS$ (tích phân trừ $p_0 q_0$) ra $-16$; nguyên hàm của $2q$ viết thành $2q^2$.
:::
::::

:::: cau Câu 196 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Dữ liệu về cung đối với một loại hàng hóa được thể hiện trong bảng dưới đây, trong đó $q$ là lượng hàng hóa được các nhà sản xuất cung cấp ra thị trường (đo bằng nghìn đơn vị) với giá $p$ đô la mỗi đơn vị. Sử dụng dữ liệu trong bảng để ước tính thặng dư của nhà sản xuất khi 7,000 đơn vị hàng hóa đó được cung ứng ra thị trường.

| $q$ (nghìn đơn vị) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $p$ (đô la/đơn vị) | 1.21 | 3.19 | 3.97 | 5.31 | 6.72 | 8.16 | 9.54 | 11.03 |

::: pa
- A. 43,200 đô la
- B. 52,300 đô la
- C. 45,900 đô la
- D. 34,200 đô la
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. 7,000 đơn vị là $q_0 = 7$ (nghìn đơn vị); giá tại đó $p_0 = 11.03$.
2. Tiền thực nhận: $p_0 q_0 = 7 \times 11.03 = 77.21$ (nghìn đô la).
3. Diện tích dưới đường cung ước tính bằng hình thang, bước $h = 1$:

$$
\frac{h}{2}\big[p_0 + 2(p_1 + p_2 + \dots + p_6) + p_7\big]
$$

4. Tổng giữa: $3.19 + 3.97 + 5.31 + 6.72 + 8.16 + 9.54 = 36.89$; nhân 2: $73.78$.
5. Hai đầu: $1.21 + 11.03 = 12.24$. Cộng: $12.24 + 73.78 = 86.02$. Nhân $\dfrac{1}{2}$: $43.01$ (nghìn đô la).
6. $PS \approx 77.21 - 43.01 = 34.2$ nghìn đô la $= 34{,}200$ đô la.

![Thặng dư sản xuất từ bảng câu 196](../hinh/b07-ps-bang-cau196.png)

*Nhìn vào đâu: 7 hình thang xám (tổng 43.01) là diện tích dưới đường cung ước tính. Vùng đỏ phía trên, dưới đường ngang giá 11.03, là thặng dư sản xuất 34.2 nghìn đô la.*

**Vì sao các phương án khác sai:**
- A. 43,200 gần với 43,010 = diện tích **dưới đường cung**: nhầm diện tích này là thặng dư.
- B, C: nhiễu, không ứng với cách tính đúng nào.

**Lỗi dễ mắc:** quên đổi nghìn đơn vị ra đô la (ghi 34.2 đô la); trong hình thang nhân 2 cả hai giá trị đầu $p_0$, $p_7$ hoặc cộng thiếu một giá trị.
:::
::::

:::: cau Câu 207 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Người tiêu dùng sẽ mua $q$ đơn vị một loại hàng hóa khi giá hàng hoá đó là $p = 10 - q$ đô la mỗi đơn vị. Người tiêu dùng sẵn lòng chi bao nhiêu để mua đến 4 đơn vị hàng hóa đó?

::: pa
- A. 30
- B. 31
- C. 32
- D. 33
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. "Sẵn lòng chi để mua đến 4 đơn vị" là $WS = \displaystyle\int_0^4 (10 - q)\,dq$ (không trừ gì).
2. Nguyên hàm: $10q - \dfrac{q^2}{2}$.
3. Tại $q = 4$: $40 - \dfrac{16}{2} = 40 - 8 = 32$. Tại $q = 0$: 0. Vậy $WS = 32$ đô la.
4. Kiểm tra bằng hình thang: hai cạnh song song $D(0) = 10$ và $D(4) = 6$, chiều rộng 4: $\dfrac{(10 + 6) \times 4}{2} = 32$.

![Sẵn lòng chi và thặng dư câu 207, 221](../hinh/b07-cs-cau207-221.png)

*Nhìn vào đâu: diện tích dưới đường cầu từ 0 đến 4 gồm tam giác xanh (8, thặng dư tiêu dùng của câu 221) và hình chữ nhật cam (24, chi thực tế ở giá 6). Câu 207 hỏi cả hai phần: 32.*

**Vì sao các phương án khác sai:**
- A, B, D sát 32, là nhiễu bắt lỗi tính nguyên hàm, ví dụ viết nguyên hàm của $q$ thành $q^2$ thì ra $40 - 16 = 24$ (không có trong phương án, nhưng dễ làm hoang mang rồi chọn bừa).

**Lỗi dễ mắc:** lấy $p(4) \times 4 = 6 \times 4 = 24$ (chi thực tế) thay vì tích phân; trừ thêm $p_0 q_0$ (ra 8, là thặng dư).
:::
::::

:::: cau Câu 221 · Hệ thống — LTTN Bài 7 · 🖥️ Hệ thống
Người tiêu dùng sẽ mua $q$ đơn vị một loại hàng hóa khi giá hàng hoá đó $p = 10 - q$ đô la mỗi đơn vị. Thặng dư của người tiêu dùng khi mua 4 đơn vị hàng hóa đó là bao nhiêu?

::: pa
- A. 5 đô la
- B. 6 đô la
- C. 7 đô la
- D. 8 đô la
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. $q_0 = 4$; $p_0 = 10 - 4 = 6$; chi thực tế $p_0 q_0 = 24$.
2. $\displaystyle\int_0^4 (10 - q)\,dq = 32$ (đã tính ở câu 207).
3. $CS = 32 - 24 = 8$ đô la.
4. Kiểm tra bằng tam giác xanh trong hình ở câu 207: đáy 4, cao $10 - 6 = 4$, diện tích $\dfrac{1}{2} \times 4 \times 4 = 8$.

**Vì sao các phương án khác sai:**
- B. 6 là **giá** $p_0$, không phải thặng dư.
- A, C: nhiễu, không ứng với cách tính đúng nào.

**Lỗi dễ mắc:** dùng công thức $PS$ ($p_0 q_0$ trừ tích phân) ra $-8$; quên trừ $p_0 q_0$ (ra 32).
:::
::::

:::: cau Câu 249 · Đề mẫu 2 — Từ xa, câu 5 · 📘 ĐỀ MẪU
Người tiêu dùng sẽ mua $q$ đơn vị một loại hàng hóa khi giá hàng hoá đó $p = 20 - 2q$ đô-la mỗi đơn vị. Thặng dư của người tiêu dùng khi mua 5 đơn vị hàng hóa đó là bao nhiêu?

::: pa
- A. 20 đô-la
- B. 22 đô-la
- C. 25 đô-la
- D. 18 đô-la
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. $q_0 = 5$; $p_0 = 20 - 2 \times 5 = 10$; chi thực tế $p_0 q_0 = 10 \times 5 = 50$.
2. $\displaystyle\int_0^5 (20 - 2q)\,dq = \Big[20q - q^2\Big]_0^5 = 100 - 25 = 75$.
3. $CS = 75 - 50 = 25$ đô la.
4. Kiểm tra bằng tam giác: đáy 5, cao $20 - 10 = 10$, diện tích $\dfrac{1}{2} \times 5 \times 10 = 25$.

![Thặng dư và sẵn lòng chi câu 249, 257](../hinh/b07-cs-ws-cau249-257.png)

*Nhìn vào đâu: hình trái (câu 249) chỉ lấy tam giác xanh nằm trên giá 10, diện tích 25; phần cam 50 là tiền thực trả nên bị trừ. Hình phải (câu 257) lấy cả vùng xanh lá dưới đường cầu từ 0 đến 6, diện tích 84, không trừ gì.*

**Vì sao các phương án khác sai:**
- A, B, D: nhiễu gần 25. Lỗi thường gặp thật sự là quên trừ (ra 75) hoặc trả lời chi thực tế (50); cả hai không có trong phương án.

**Lỗi dễ mắc:** quên trừ $p_0 q_0$, nhầm $CS$ với mức sẵn lòng chi 75.
:::
::::

:::: cau Câu 257 · Đề mẫu 3 — Từ xa, câu 5 · 📘 ĐỀ MẪU
Người tiêu dùng sẽ mua $q$ đơn vị một loại hàng hóa khi giá hàng hoá đó là $p = 20 - 2q$ đô-la mỗi đơn vị. Người tiêu dùng sẵn lòng chi bao nhiêu để mua đến 6 đơn vị hàng hóa đó?

::: pa
- A. 84
- B. 88
- C. 96
- D. 72
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. "Sẵn lòng chi để mua đến 6 đơn vị" là $WS = \displaystyle\int_0^6 (20 - 2q)\,dq$, **không trừ** chi thực tế.
2. Nguyên hàm: $20q - q^2$.
3. Tại $q = 6$: $120 - 36 = 84$. Tại $q = 0$: 0. Vậy $WS = 84$ đô la.
4. Kiểm tra bằng hình thang (hình phải ở câu 249): hai cạnh $D(0) = 20$, $D(6) = 8$, rộng 6: $\dfrac{(20 + 8) \times 6}{2} = 84$.

**Vì sao các phương án khác sai:**
- B, C, D: không ứng với cách tính đúng nào. Nếu nhầm sang thặng dư thì ra $84 - 8 \times 6 = 84 - 48 = 36$; nếu lấy chi thực tế thì ra 48; cả hai không có trong phương án.

**Lỗi dễ mắc:** trừ thêm $p_0 q_0$ (nhầm với thặng dư tiêu dùng); thay nhầm cận $q = 5$ của câu 249.
:::
::::

### Lỗi hay gặp

- **Lẫn $WS$ và $CS$:** "sẵn lòng chi" thì **không trừ**; "thặng dư tiêu dùng" thì trừ $p_0 q_0$.
- **$CS$ và $PS$ ngược dấu:** $CS$ = tích phân trừ $p_0 q_0$; $PS$ = $p_0 q_0$ trừ tích phân. Ra số âm là trừ ngược.
- **Lấy $p_0 q_0$ làm sẵn lòng chi** (chỉ nhân giá cuối với lượng).
- **Giữ nghiệm âm** khi giải cân bằng, hoặc không kiểm tra $p_0$ bằng cả hai hàm.
- **Quên đơn vị nghìn** khi $q$ tính bằng nghìn đơn vị.
- Với hàm bậc nhất, luôn kiểm tra lại bằng **tam giác** hoặc **hình thang**.

::: luyen Luyện thêm dạng 7.4 (bài biên soạn)
**L9.** Người tiêu dùng mua $q$ đơn vị khi giá là $p = 30 - 3q$ đô la. Thặng dư của người tiêu dùng khi mua 4 đơn vị là:

- A. 96 đô la
- B. 24 đô la
- C. 72 đô la
- D. 48 đô la

**L10.** Nhà sản xuất cung $q$ đơn vị khi giá là $p = 5 + q^2$ đô la. Thặng dư của nhà sản xuất khi cung 3 đơn vị là:

- A. 24 đô la
- B. 42 đô la
- C. 18 đô la
- D. 9 đô la

**Đáp án và lời giải ngắn:**
- L9: **B.** $p_0 = 30 - 12 = 18$, $p_0 q_0 = 72$. $\displaystyle\int_0^4 (30 - 3q)\,dq = \Big[30q - \frac{3q^2}{2}\Big]_0^4 = 120 - 24 = 96$. $CS = 96 - 72 = 24$ (tam giác: $\frac{1}{2} \times 4 \times 12 = 24$). A là $WS$, C là chi thực tế, D là quên nhân $\frac{1}{2}$ khi tính tam giác.
- L10: **C.** $p_0 = 5 + 9 = 14$, $p_0 q_0 = 42$. $\displaystyle\int_0^3 (5 + q^2)\,dq = \Big[5q + \frac{q^3}{3}\Big]_0^3 = 15 + 9 = 24$. $PS = 42 - 24 = 18$. A là diện tích dưới đường cung, B là tiền thực nhận.
:::
