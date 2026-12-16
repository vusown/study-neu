# Bài 11 — Cực trị của hàm số nhiều biến (Phần 1)

::: bang Bài này trong bộ tài liệu
Bài 11 thuộc nhóm kiến thức **hàm hai biến** (cùng Bài 10 đạo hàm riêng và Bài 12 nhân tử Lagrange). Đây là phần "Vận dụng" của đề: đề thật nào cũng có **một câu trắc nghiệm tìm tham số để có điểm dừng** và **một câu tự luận tìm cực trị của hàm bậc hai hai biến** (2 điểm). Học kỹ Dạng 11.1.c và 11.1.d trước tiên.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 11.1.a. Định nghĩa cực trị, tiêu chuẩn $D$ (lý thuyết) | 11.1 | 2 | 198, 233 | | |
| 11.1.b. Tìm điểm tới hạn | 11.1 | 6 | 92, 192, 213, 243, 252, 277 | 243, 252 | |
| 11.1.c. Tìm tham số để một điểm là điểm dừng | 11.1 | 4 | 199, 297, 307, 320 | | 297, 307, 320 |
| 11.1.d. Phân loại điểm tới hạn, tìm cực trị | 11.1 | 5 | 93, 94, 232, 306, 316 | | 306, 316 |
| 11.1.e. Tìm tham số để có cực tiểu tại điểm tới hạn duy nhất | 11.1 | 2 | 179, 258 | 258 | |
| 11.2. Bài toán tối ưu ứng dụng | 11.2 | 4 | 95, 96, 203, 205 | | |
| 11.3. Cực trị tuyệt đối trên miền đóng, bị chặn | 11.3 | 1 | 97 | | |

Tổng cộng **24 câu**. Kiến thức nền cần có: đạo hàm riêng $f_x$, $f_y$ (Bài 10), giải hệ hai phương trình bậc nhất hai ẩn (nhắc lại ở Dạng 11.1.b).
:::

## Dạng 11.1.a. Định nghĩa cực trị tương đối và tiêu chuẩn $D$ (thuộc chủ đề 11.1)

::: kien_thuc
**Hàm hai biến là một mặt cong.** Với hàm một biến $y = f(x)$ ta vẽ được một đường cong trên mặt phẳng. Với hàm hai biến $z = f(x, y)$, mỗi cặp số $(x, y)$ cho một độ cao $z$, nên đồ thị là một **mặt cong** trong không gian, giống như mặt đất có đồi và thung lũng.

- **Cực đại tương đối** tại $(a, b)$: điểm $(a, b)$ là một **đỉnh đồi**. Đứng ở đó, đi một bước nhỏ theo bất kỳ hướng nào cũng chỉ thấp đi (hoặc bằng). Nói chính xác (theo bài giảng): **tồn tại một hình tròn có tâm $(a, b)$** sao cho $f(x, y) \le f(a, b)$ với mọi điểm $(x, y)$ trong hình tròn đó.
- **Cực tiểu tương đối** tại $(a, b)$: điểm $(a, b)$ là **đáy thung lũng**: tồn tại một hình tròn tâm $(a, b)$ sao cho $f(x, y) \ge f(a, b)$ với mọi $(x, y)$ trong hình tròn.
- Chữ "tương đối" nghĩa là chỉ so với **các điểm ở gần** (trong một hình tròn nhỏ), không phải so với cả mặt phẳng. Một đỉnh đồi nhỏ vẫn là cực đại tương đối dù xa xa có núi cao hơn.

Vì sao định nghĩa nói "**tồn tại** một hình tròn" mà không nói "**mọi** hình tròn"? Vì hình tròn lớn có thể chạm tới một ngọn núi khác cao hơn. Ta chỉ cần **một** hình tròn đủ nhỏ quanh đỉnh là được. Vì sao phải "**có tâm** $(a, b)$"? Vì nếu chỉ cần hình tròn "chứa" $(a, b)$ thì $(a, b)$ có thể nằm sát mép hình tròn, khi đó ta không kiểm tra được phía bên kia của điểm.

**Điểm tới hạn** (còn gọi là **điểm dừng**): điểm $(a, b)$ mà cả hai đạo hàm riêng đều bằng 0: $f_x(a, b) = 0$ và $f_y(a, b) = 0$. Tại đỉnh đồi hay đáy thung lũng, mặt cong "nằm ngang" theo cả hướng $x$ lẫn hướng $y$, nên độ dốc theo hai hướng đều bằng 0.

**Điều kiện cần** (bài giảng): nếu $f_x$, $f_y$ tồn tại thì cực trị tương đối **chỉ có thể** xảy ra tại điểm tới hạn. Nhưng điểm tới hạn **chưa chắc** là cực trị: có thể là **điểm yên ngựa**, nơi mặt cong đi lên theo một hướng và đi xuống theo hướng khác (giống yên ngựa: dọc lưng ngựa thì võng xuống, ngang hông thì cong lên).

**Điều kiện đủ**: để biết điểm tới hạn là loại nào, ta dùng các đạo hàm riêng cấp hai, ghép thành một số $D$ (công thức ở mục B).
:::

![Ba loại điểm tới hạn trên mặt cong](../hinh/b11-ba-loai-mat-cong.png)

*Nhìn vào đâu: chấm đen là điểm tới hạn $(0, 0)$ trong cả ba hình. Hình trái là cái bát, chấm nằm ở đáy (cực tiểu). Hình giữa là đỉnh đồi, chấm nằm trên đỉnh (cực đại). Hình phải là yên ngựa: đi dọc trục $y$ thì chấm là chỗ thấp nhất, đi dọc trục $x$ thì chấm là chỗ cao nhất, nên nó không phải cực trị.*

::: cong_thuc
**Điểm tới hạn** là nghiệm của hệ:

$$
\begin{cases} f_x(x, y) = 0 \\ f_y(x, y) = 0 \end{cases}
$$

**Hàm phân loại** (tính sau khi đã có điểm tới hạn):

$$
D(x, y) = f_{xx}(x, y)\cdot f_{yy}(x, y) - \left[f_{xy}(x, y)\right]^2
$$

- $f_{xx}$: lấy $f_x$ rồi đạo hàm tiếp theo $x$.
- $f_{yy}$: lấy $f_y$ rồi đạo hàm tiếp theo $y$.
- $f_{xy}$: lấy $f_x$ rồi đạo hàm theo $y$ (bằng $f_{yx}$ với các hàm trong môn này).

**Bảng phân loại tại điểm tới hạn $(a, b)$:**

| $D(a, b)$ | $f_{xx}(a, b)$ | Kết luận |
|---|---|---|
| âm ($D \lt 0$) | không cần xét | **điểm yên ngựa** |
| dương ($D \gt 0$) | dương | **cực tiểu** tương đối |
| dương ($D \gt 0$) | âm | **cực đại** tương đối |
| bằng 0 | | **không kết luận được** |

Cách nhớ: "$D$ dương thì có cực trị; $f_{xx}$ dương là cái bát (cực tiểu), $f_{xx}$ âm là đỉnh đồi (cực đại)". Giống hàm một biến: $y = x^2$ có $y'' = 2 \gt 0$ và có cực tiểu.
:::

::: nhan_dien
- Từ khóa: "cực đại tương đối", "cực tiểu tương đối", "đường tròn có tâm", "$D(a, b)$", "$f_{xx}(a, b)$".
- Đề hỏi định nghĩa hoặc điều kiện, không có số cụ thể.
- Cách làm:
  1. Định nghĩa cực trị: tìm phương án có đủ hai ý "**tồn tại** một đường tròn" và "**có tâm** $(a, b)$".
  2. Điều kiện cực tiểu: $D \gt 0$ **và** $f_{xx} \gt 0$. Cực đại: $D \gt 0$ **và** $f_{xx} \lt 0$. Yên ngựa: $D \lt 0$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 11.1.a (2 câu)

:::: cau Câu 198 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Cho hàm $f(x, y)$ có các đạo hàm riêng cấp 1 và cấp 2 liên tục và $(a, b)$ là một điểm tới hạn của $f(x, y)$. Đặt $D(x, y) = f_{xx}(x, y)\, f_{yy}(x, y) - f^2_{xy}(x, y)$, khi đó $f(x, y)$ đạt cực tiểu tương đối tại $(a, b)$ nếu

::: pa
- A. $D(a,b) \lt 0,\ f_{xx}(a,b) \gt 0.$
- B. $D(a,b) \gt 0,\ f_{xx}(a,b) \gt 0.$
- C. $D(a,b) \lt 0,\ f_{xx}(a,b) \lt 0.$
- D. $D(a,b) \gt 0,\ f_{xx}(a,b) \lt 0.$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Ký hiệu $f^2_{xy}$ trong đề nghĩa là $\left[f_{xy}\right]^2$, nên $D$ chính là hàm phân loại ở mục B.
2. Muốn có cực trị (cực đại hoặc cực tiểu) thì trước hết phải có $D(a, b) \gt 0$.
3. Trong trường hợp $D \gt 0$: $f_{xx} \gt 0$ thì mặt cong cong lên như cái bát, nên đó là **cực tiểu**.
4. Vậy điều kiện cực tiểu là $D(a,b) \gt 0$ và $f_{xx}(a,b) \gt 0$, đúng phương án B.

**Vì sao các phương án khác sai:**
- A. $D \lt 0$ thì $(a, b)$ là điểm yên ngựa, dù $f_{xx}$ dương hay âm.
- C. $D \lt 0$ nên cũng là điểm yên ngựa.
- D. $D \gt 0$ và $f_{xx} \lt 0$ là điều kiện **cực đại**, không phải cực tiểu.

**Lỗi dễ mắc:** nhớ ngược dấu $f_{xx}$ (tưởng $f_{xx}$ âm là cực tiểu). Hãy nghĩ tới $y = x^2$: $y'' = 2$ dương và có cực tiểu.
:::
::::

:::: cau Câu 233 · Hệ thống — LTTN Bài 12 · 🖥️ Hệ thống
Hàm $f(x, y)$ đạt cực đại tương đối tại điểm $(a, b)$ trong miền xác định của $f$ nếu thỏa mãn

::: pa
- A. tồn tại một đường tròn trong hệ trục tọa độ $xy$ chứa điểm $(a, b)$ và $f(x, y) \le f(a, b)$ với mọi điểm $(x, y)$ nằm trong đường tròn này.
- B. với bất kỳ đường tròn nào trong hệ trục tọa độ $xy$ có tâm $(a, b)$ thì $f(x, y) \le f(a, b)$ với mọi điểm $(x, y)$ nằm trong đường tròn này.
- C. tồn tại một đường tròn trong hệ trục tọa độ $xy$ có tâm $(a, b)$ và $f(x, y) \le f(a, b)$ với mọi điểm $(x, y)$ nằm trong đường tròn này.
- D. $f(x, y) \le f(a, b)$ với mọi điểm $(x, y)$ nằm trong mọi miền trong hệ trục tọa độ $xy$ chứa điểm $(a, b)$.
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Nhắc lại định nghĩa trong bài giảng: $f$ đạt cực đại tương đối tại $(a, b)$ nếu $f(a, b) \ge f(x, y)$ với mọi $(x, y)$ trong **một** hình tròn nào đó **có tâm** $(a, b)$.
2. So từng phương án với hai ý then chốt "tồn tại một" và "có tâm $(a, b)$". Chỉ phương án C có đủ cả hai ý.

**Vì sao các phương án khác sai:**
- A. Chỉ nói đường tròn "chứa điểm $(a, b)$". Khi đó $(a, b)$ có thể nằm sát mép đường tròn, ta không biết gì về các điểm ở phía ngoài mép, nên không đủ để gọi là đỉnh.
- B. Đòi "bất kỳ đường tròn nào" có tâm $(a, b)$, kể cả đường tròn rất lớn. Đó gần như là cực đại trên cả mặt phẳng (cực đại tuyệt đối), chặt hơn định nghĩa cực đại tương đối.
- D. Đòi đúng với "mọi miền chứa $(a, b)$", lại càng chặt hơn, cũng là kiểu cực đại trên toàn bộ.

**Lỗi dễ mắc:** lẫn "tồn tại" với "với mọi". Cực trị tương đối chỉ cần **một** lân cận nhỏ quanh điểm.
:::
::::

### Lỗi hay gặp

- Viết $D = f_{xx}f_{yy} + (f_{xy})^2$: đúng là **trừ** $(f_{xy})^2$.
- $D \gt 0$ chưa đủ: phải xem thêm dấu $f_{xx}$ ($f_{xx} \gt 0$ cực tiểu, $f_{xx} \lt 0$ cực đại).
- $D \lt 0$ là điểm yên ngựa; $D = 0$ thì tiêu chuẩn không kết luận được.

::: luyen Luyện thêm dạng 11.1.a (bài biên soạn)
**Câu L-11.1.a.1.** Tại điểm tới hạn $(a, b)$ của $f(x, y)$ có $f_{xx} = -3$, $f_{yy} = -2$, $f_{xy} = 1$. Khi đó $(a, b)$ là:

- A. điểm cực tiểu tương đối
- B. điểm cực đại tương đối
- C. điểm yên ngựa
- D. chưa kết luận được

**Đáp án:** B.

1. $D = f_{xx}f_{yy} - (f_{xy})^2 = (-3)(-2) - 1^2 = 6 - 1 = 5$.
2. $D \gt 0$, xét tiếp $f_{xx} = -3 \lt 0$.
3. Vậy $(a, b)$ là điểm cực đại tương đối.

Nhiễu: A thấy $D \gt 0$ là kết luận cực tiểu mà không xét dấu $f_{xx}$; C dành cho $D \lt 0$.
:::

## Dạng 11.1.b. Tìm điểm tới hạn (thuộc chủ đề 11.1)

::: kien_thuc
**Nhắc lại đạo hàm riêng (Bài 10).** Muốn tính $f_x$: coi $y$ là **một hằng số** (như số 5) rồi đạo hàm theo $x$ như hàm một biến. Muốn tính $f_y$: coi $x$ là hằng số rồi đạo hàm theo $y$.

Ví dụ với $f(x, y) = x^2 + 3xy + 5y^2$:

- Tính $f_x$: $x^2$ cho $2x$; $3xy$ coi $3y$ là hệ số nên cho $3y$; $5y^2$ không chứa $x$ nên cho $0$. Vậy $f_x = 2x + 3y$.
- Tính $f_y$: $x^2$ không chứa $y$ cho $0$; $3xy$ coi $3x$ là hệ số nên cho $3x$; $5y^2$ cho $10y$. Vậy $f_y = 3x + 10y$.

Quy tắc hay dùng: $(x^n)' = n\,x^{n-1}$, hằng số có đạo hàm bằng 0, $(c\cdot x)' = c$.

**Nhắc lại cách giải hệ hai phương trình bậc nhất (phương pháp thế).**

1. Từ một phương trình, rút một ẩn theo ẩn kia (chọn ẩn có hệ số 1 cho dễ).
2. Thay vào phương trình còn lại, được phương trình một ẩn, giải ra.
3. Thay ngược lại để tìm ẩn thứ hai.

Ví dụ: $\begin{cases} x + 2y = 6 \\ 2x + 6y = 16 \end{cases}$. Từ phương trình đầu: $x = 6 - 2y$. Thay vào phương trình sau: $2(6 - 2y) + 6y = 16 \Rightarrow 12 - 4y + 6y = 16 \Rightarrow 2y = 4 \Rightarrow y = 2$. Suy ra $x = 6 - 2\cdot 2 = 2$.

**Khi hệ không phải bậc nhất** (có $x^2$, $y^2$, $x^3$…), dùng cách **đặt nhân tử chung**: nếu $A\cdot B = 0$ thì $A = 0$ hoặc $B = 0$. Xét **từng trường hợp**. Tuyệt đối **không chia hai vế cho $x$** vì sẽ mất nghiệm $x = 0$.

**Hàm bậc hai** (chỉ có $x^2$, $xy$, $y^2$, $x$, $y$, hằng số) cho hệ bậc nhất, thường có **đúng một** điểm tới hạn. Hàm bậc ba có thể có nhiều điểm tới hạn.
:::

::: cong_thuc
$$
\text{Điểm tới hạn: } \begin{cases} f_x(x, y) = 0 \\ f_y(x, y) = 0 \end{cases}
$$

- Phải thỏa **cả hai** phương trình cùng lúc.
- Số điểm tới hạn bằng số nghiệm $(x, y)$ của hệ.

Mẹo kiểm tra phương án: thay tọa độ điểm vào $f_x$ và $f_y$. Điểm nào làm **cả hai** bằng 0 thì đó là điểm tới hạn.
:::

::: nhan_dien
- Từ khóa: "điểm tới hạn", "điểm dừng", "có bao nhiêu điểm tới hạn", "thỏa mãn phương trình nào".
- Các bước:
  1. Tính $f_x$ và $f_y$.
  2. Cho $f_x = 0$, $f_y = 0$, giải hệ (thế, hoặc đặt nhân tử chung).
  3. Đếm nghiệm hoặc so với phương án. Trắc nghiệm có thể thay ngược từng phương án vào $f_x$, $f_y$ để kiểm tra.
:::

::: vi_du
**Ví dụ 1 (tài liệu biên soạn).** Tìm điểm tới hạn của $f(x, y) = x^2 + y^2 - 4x + 6y$.

- $f_x = 2x - 4$, $f_y = 2y + 6$.
- $2x - 4 = 0 \Rightarrow 2x = 4 \Rightarrow x = 2$.
- $2y + 6 = 0 \Rightarrow 2y = -6 \Rightarrow y = -3$.
- Điểm tới hạn duy nhất: $(2, -3)$.

**Ví dụ 2 (tài liệu biên soạn).** Tìm điểm tới hạn của $f(x, y) = x^2 + xy + y^2 - 6x - 6y$.

- $f_x = 2x + y - 6$, $f_y = x + 2y - 6$.
- Hệ $\begin{cases} 2x + y = 6 \\ x + 2y = 6 \end{cases}$. Từ phương trình sau: $x = 6 - 2y$. Thay vào phương trình đầu: $2(6 - 2y) + y = 6 \Rightarrow 12 - 4y + y = 6 \Rightarrow -3y = -6 \Rightarrow y = 2$.
- $x = 6 - 2\cdot 2 = 2$. Điểm tới hạn: $(2, 2)$.

**Ví dụ 3 (tài liệu biên soạn).** Tìm điểm tới hạn của $f(x, y) = x^3 - 3x + y^2$.

- $f_x = 3x^2 - 3$, $f_y = 2y$.
- $2y = 0 \Rightarrow y = 0$.
- $3x^2 - 3 = 0 \Rightarrow x^2 = 1 \Rightarrow x = 1$ hoặc $x = -1$.
- Hai điểm tới hạn: $(1, 0)$ và $(-1, 0)$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 11.1.b (6 câu)

:::: cau Câu 92 · Ví dụ 1, Bài 11 · 📖 Ví dụ bài giảng
Tìm các điểm tới hạn của hàm $f(x, y) = y^2 - x^2$

::: giai
**Kết quả:** điểm tới hạn duy nhất là $(0, 0)$, nhưng đó là **điểm yên ngựa**, không phải cực trị.

**Cách giải từng bước:**
1. Tính $f_x$: coi $y$ là hằng số, $y^2$ có đạo hàm $0$, $-x^2$ có đạo hàm $-2x$. Vậy $f_x = -2x$.
2. Tính $f_y$: coi $x$ là hằng số, $y^2$ cho $2y$, $-x^2$ cho $0$. Vậy $f_y = 2y$.
3. Giải hệ: $-2x = 0 \Rightarrow x = 0$; $2y = 0 \Rightarrow y = 0$.
4. Điểm tới hạn duy nhất là $(0, 0)$.
5. Xem điểm này là gì: đi dọc trục $x$ (cho $y = 0$) ta có $f = -x^2$, lớn nhất tại $x = 0$; đi dọc trục $y$ (cho $x = 0$) ta có $f = y^2$, nhỏ nhất tại $y = 0$. Cực đại theo một hướng, cực tiểu theo hướng kia nên $(0, 0)$ là điểm yên ngựa (Câu 93 sẽ xác nhận bằng $D$).

![Mặt yên ngựa z = y² − x²](../hinh/b11-yen-ngua.png)

*Nhìn vào đâu: ở hình 3D, đường đỏ (cắt dọc trục $x$) có đỉnh tại gốc, đường xanh (cắt dọc trục $y$) có đáy tại gốc. Ở hình đường mức bên phải, các đường mức quanh $(0, 0)$ không phải vòng kín mà là các hyperbol, dấu hiệu của điểm yên ngựa.*

**Lỗi dễ mắc:** kết luận "$(0, 0)$ là cực trị" chỉ vì hai đạo hàm riêng bằng 0. Điểm tới hạn chỉ là **ứng viên**.
:::
::::

:::: cau Câu 192 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Hàm số $f(x, y) = \dfrac{1}{2}x^2 + 2xy + 3y^2 - 6x - 16y$ có một điểm tới hạn là:

::: pa
- A. $(2, 1)$
- B. $(2, 2)$
- C. $(2, 1/2)$
- D. $(3, 1)$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. Tính $f_x$ (coi $y$ là hằng số): $\dfrac{1}{2}x^2$ cho $\dfrac{1}{2}\cdot 2x = x$; $2xy$ cho $2y$; $3y^2$ cho $0$; $-6x$ cho $-6$; $-16y$ cho $0$. Vậy $f_x = x + 2y - 6$.
2. Tính $f_y$ (coi $x$ là hằng số): $\dfrac{1}{2}x^2$ cho $0$; $2xy$ cho $2x$; $3y^2$ cho $6y$; $-6x$ cho $0$; $-16y$ cho $-16$. Vậy $f_y = 2x + 6y - 16$.
3. Hệ: $\begin{cases} x + 2y - 6 = 0 \\ 2x + 6y - 16 = 0 \end{cases}$.
4. Từ phương trình đầu: $x = 6 - 2y$.
5. Thay vào phương trình sau: $2(6 - 2y) + 6y - 16 = 0 \Rightarrow 12 - 4y + 6y - 16 = 0 \Rightarrow 2y - 4 = 0 \Rightarrow y = 2$.
6. $x = 6 - 2\cdot 2 = 2$. Điểm tới hạn là $(2, 2)$.
7. Kiểm tra: $f_x(2, 2) = 2 + 4 - 6 = 0$, $f_y(2, 2) = 4 + 12 - 16 = 0$. Đúng.

**Vì sao các phương án khác sai:** thay vào $f_x = x + 2y - 6$:
- A. $f_x(2, 1) = 2 + 2 - 6 = -2 \ne 0$.
- C. $f_x(2, \tfrac{1}{2}) = 2 + 1 - 6 = -3 \ne 0$.
- D. $f_x(3, 1) = 3 + 2 - 6 = -1 \ne 0$.

**Lỗi dễ mắc:** đạo hàm $\dfrac{1}{2}x^2$ thành $2x$ hoặc $\dfrac{1}{2}x$ (đúng là $x$); quên số hạng $2y$ trong $f_x$ do $2xy$ sinh ra.
:::
::::

:::: cau Câu 243 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Hàm số $f(x, y) = x^2 + y^2 - 2x - 4y + 10$ có bao nhiêu điểm tới hạn?

::: pa
- A. 0
- B. 1
- C. 2
- D. 3
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $f_x = 2x - 2$ (các số hạng chứa $y$ và hằng số 10 cho đạo hàm 0).
2. $f_y = 2y - 4$.
3. $2x - 2 = 0 \Rightarrow 2x = 2 \Rightarrow x = 1$.
4. $2y - 4 = 0 \Rightarrow 2y = 4 \Rightarrow y = 2$.
5. Mỗi phương trình cho đúng một giá trị, nên hệ có đúng một nghiệm $(1, 2)$. Có **1** điểm tới hạn.

**Vì sao các phương án khác sai:**
- A. Hệ có nghiệm $(1, 2)$ nên không thể là 0.
- C, D. Mỗi phương trình là bậc nhất, chỉ cho một giá trị của $x$ và một giá trị của $y$, nên không có 2 hay 3 điểm.

**Lỗi dễ mắc:** nghĩ "hàm bậc hai có hai nghiệm" như phương trình bậc hai một ẩn. Ở đây ta giải hệ của **đạo hàm**, mà đạo hàm của hàm bậc hai là bậc nhất.
:::
::::

:::: cau Câu 252 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Hàm số $f(x, y) = \dfrac{1}{2}x^2 + 3xy + 5y^2 - 8x - 10$ có một điểm tới hạn là:

::: pa
- A. $(80, -24)$
- B. $(40, -24)$
- C. $(56, -13)$
- D. $(34, -10)$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. $f_x = x + 3y - 8$ (vì $\dfrac{1}{2}x^2$ cho $x$, $3xy$ cho $3y$, $-8x$ cho $-8$).
2. $f_y = 3x + 10y$ (vì $3xy$ cho $3x$, $5y^2$ cho $10y$, các số hạng còn lại cho 0).
3. Từ $f_x = 0$: $x = 8 - 3y$.
4. Thay vào $f_y = 0$: $3(8 - 3y) + 10y = 0 \Rightarrow 24 - 9y + 10y = 0 \Rightarrow 24 + y = 0 \Rightarrow y = -24$.
5. $x = 8 - 3\cdot(-24) = 8 + 72 = 80$. Điểm tới hạn là $(80, -24)$.

**Vì sao các phương án khác sai:**
- B. $f_x(40, -24) = 40 - 72 - 8 = -40 \ne 0$. Số 40 xuất hiện khi đạo hàm $\dfrac{1}{2}x^2$ nhầm thành $2x$: khi đó $2x = 8 + 72 = 80 \Rightarrow x = 40$.
- C. $f_x(56, -13) = 56 - 39 - 8 = 9 \ne 0$.
- D. $f_x(34, -10) = 34 - 30 - 8 = -4 \ne 0$.

**Lỗi dễ mắc:** sai hệ số khi đạo hàm $\dfrac{1}{2}x^2$; nhầm dấu khi tính $8 - 3\cdot(-24)$ (trừ một số âm là cộng).
:::
::::

:::: cau Câu 213 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Biết rằng $(x_0, y_0)$ là một điểm tới hạn của hàm $f(x, y) = x^3 + 3xy + y^3$. Khi đó, $x_0, y_0$ không thỏa mãn phương trình nào dưới đây?

::: pa
- A. $x^2 + y = 0$
- B. $x^2 + y^2 = 3$
- C. $x - y = 0$
- D. $y^2 + x = 0$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $f_x = 3x^2 + 3y$, $f_y = 3x + 3y^2$.
2. $f_x = 0 \Rightarrow 3x^2 + 3y = 0 \Rightarrow y = -x^2$.
3. $f_y = 0 \Rightarrow 3x + 3y^2 = 0 \Rightarrow x = -y^2$.
4. Thay $y = -x^2$ vào $x = -y^2$: $x = -(-x^2)^2 = -x^4 \Rightarrow x^4 + x = 0 \Rightarrow x(x^3 + 1) = 0$.
5. Tích bằng 0 nên $x = 0$ hoặc $x^3 + 1 = 0$. Phương trình sau cho $x^3 = -1 \Rightarrow x = -1$.
6. $x = 0 \Rightarrow y = -0^2 = 0$: điểm $(0, 0)$. $x = -1 \Rightarrow y = -(-1)^2 = -1$: điểm $(-1, -1)$.
7. Kiểm tra từng phương án tại cả hai điểm:
   - A. $x^2 + y$: tại $(0, 0)$ bằng $0$; tại $(-1, -1)$ bằng $1 - 1 = 0$. Thỏa.
   - B. $x^2 + y^2$: tại $(0, 0)$ bằng $0 \ne 3$; tại $(-1, -1)$ bằng $1 + 1 = 2 \ne 3$. **Không thỏa.**
   - C. $x - y$: tại $(0, 0)$ bằng 0; tại $(-1, -1)$ bằng $-1 - (-1) = 0$. Thỏa.
   - D. $y^2 + x$: tại $(0, 0)$ bằng 0; tại $(-1, -1)$ bằng $1 - 1 = 0$. Thỏa.

![Câu 213: hai điểm tới hạn và đường tròn](../hinh/b11-cau213.png)

*Nhìn vào đâu: hai chấm đen là hai điểm tới hạn $(0, 0)$ và $(-1, -1)$. Đường tròn đỏ nét đứt là $x^2 + y^2 = 3$; cả hai chấm đều nằm trong đường tròn, không chấm nào nằm trên nó.*

**Vì sao các phương án khác sai:** A và D chính là hai phương trình $f_x = 0$ và $f_y = 0$ (đã chia cho 3), nên điểm tới hạn nào cũng thỏa. C đúng vì cả hai điểm đều có $x = y$. Đề hỏi phương trình **không** thỏa, nên A, C, D đều bị loại.

**Lỗi dễ mắc:** chia $x^4 + x = 0$ cho $x$ làm mất điểm $(0, 0)$; quên đọc chữ "**không** thỏa mãn".
:::
::::

:::: cau Câu 277 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Hàm $f(x, y) = x^3 - x^2y + 3y^3$ có

::: pa
- A. 4 điểm tới hạn.
- B. 3 điểm tới hạn.
- C. 2 điểm tới hạn.
- D. 1 điểm tới hạn.
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. $f_x = 3x^2 - 2xy$ (vì $-x^2y$ coi $y$ là hằng số, đạo hàm $x^2$ là $2x$, nên được $-2xy$).
2. $f_y = -x^2 + 9y^2$ (vì $-x^2y$ cho $-x^2$; $3y^3$ cho $9y^2$).
3. Đặt nhân tử chung: $f_x = x(3x - 2y) = 0 \Rightarrow x = 0$ hoặc $3x - 2y = 0$.
4. **Trường hợp 1:** $x = 0$. Thay vào $f_y = 0$: $-0 + 9y^2 = 0 \Rightarrow y = 0$. Được $(0, 0)$.
5. **Trường hợp 2:** $3x = 2y \Rightarrow x = \dfrac{2y}{3}$. Thay vào $f_y = 0$:

$$
-\left(\frac{2y}{3}\right)^2 + 9y^2 = -\frac{4y^2}{9} + \frac{81y^2}{9} = \frac{77y^2}{9} = 0 \Rightarrow y = 0 \Rightarrow x = 0.
$$

6. Trường hợp 2 lại cho đúng điểm $(0, 0)$. Vậy chỉ có **1** điểm tới hạn.

**Vì sao các phương án khác sai:**
- A, B, C. Hai trường hợp đều dẫn về cùng một điểm $(0, 0)$, không có điểm thứ hai. Đếm "mỗi trường hợp một điểm" ra 2 (phương án C) là đếm trùng.

**Lỗi dễ mắc:** thấy hệ có $x^2$, $y^2$ liền đoán có nhiều nghiệm; đếm trường hợp thay vì đếm điểm khác nhau.
:::
::::

### Lỗi hay gặp

- Giải từng phương trình riêng lẻ (bỏ số hạng chứa biến kia): phải giải **đồng thời** hệ $f_x = 0$, $f_y = 0$.
- $x^2 = 1$ có **hai** nghiệm $x = \pm 1$; quên nghiệm âm làm đếm thiếu điểm tới hạn.
- Chia hai vế cho một biến có thể bằng 0 (như chia cho $x$): mất nghiệm $x = 0$; hãy đặt nhân tử chung.

::: luyen Luyện thêm dạng 11.1.b (bài biên soạn)
**Câu L-11.1.b.1.** Điểm tới hạn của $f(x, y) = x^2 + xy + y^2 - 3x - 6y$ là:

- A. $(3;\, 0)$
- B. $(1{,}5;\, 3)$
- C. $(0;\, 3)$
- D. $(0;\, -3)$

**Đáp án:** C.

1. $f_x = 2x + y - 3 = 0$; $f_y = x + 2y - 6 = 0$.
2. Từ phương trình đầu: $y = 3 - 2x$. Thay vào phương trình sau: $x + 2(3 - 2x) - 6 = 0 \Rightarrow x + 6 - 4x - 6 = 0 \Rightarrow -3x = 0 \Rightarrow x = 0$.
3. $y = 3 - 0 = 3$. Điểm tới hạn $(0;\, 3)$.

Nhiễu: B giải riêng từng phương trình bỏ số hạng $xy$ ($2x = 3$, $2y = 6$); A đảo tọa độ; D sai dấu khi chuyển vế.

**Câu L-11.1.b.2.** Hàm $f(x, y) = x^3 - 3x + y^2 - 4y$ có bao nhiêu điểm tới hạn?

- A. $4$
- B. $1$
- C. $3$
- D. $2$

**Đáp án:** D.

1. $f_x = 3x^2 - 3 = 0 \Rightarrow x^2 = 1 \Rightarrow x = 1$ hoặc $x = -1$.
2. $f_y = 2y - 4 = 0 \Rightarrow y = 2$.
3. Ghép lại: $(1;\, 2)$ và $(-1;\, 2)$, tức 2 điểm tới hạn.

Nhiễu: B quên nghiệm $x = -1$; A nhân nhầm số nghiệm ($2 \cdot 2$) như thể $y$ cũng có hai nghiệm.
:::

## Dạng 11.1.c. Tìm tham số để một điểm cho trước là điểm dừng (thuộc chủ đề 11.1)

::: kien_thuc
Đây là câu trắc nghiệm **có trong mọi đề thật** đã gặp (câu 2 của đề). Đề cho hàm có một chữ $a$ chưa biết và cho sẵn điểm $M(x_0, y_0)$, hỏi $a$ bằng bao nhiêu để $M$ là điểm dừng.

Ý tưởng: "$M$ là điểm dừng" nghĩa là $f_x(M) = 0$ và $f_y(M) = 0$. Ta tính $f_x$, $f_y$ (vẫn giữ chữ $a$), **thay tọa độ của $M$ vào**, được phương trình một ẩn $a$, giải ra.

Thường chữ $a$ chỉ nằm trong **một** đạo hàm riêng (ví dụ số hạng $-ax$ chỉ cho $-a$ trong $f_x$). Đạo hàm riêng còn lại không chứa $a$: thay $M$ vào nó phải ra 0, dùng để **tự kiểm tra** mình đạo hàm đúng chưa.

**Nhắc lại thay số có dấu âm:** khi thay $y = -1$ vào $-2y$ ta được $-2\cdot(-1) = +2$. Luôn đặt số âm trong ngoặc khi thay.
:::

::: cong_thuc
$$
M(x_0, y_0) \text{ là điểm dừng} \iff \begin{cases} f_x(x_0, y_0) = 0 \\ f_y(x_0, y_0) = 0 \end{cases}
$$

- Số hạng $-ax$ có đạo hàm theo $x$ là $-a$, theo $y$ là $0$.
- Số hạng $ax^2$ có đạo hàm theo $x$ là $2ax$.
:::

::: nhan_dien
- Từ khóa: "có điểm dừng $M(\dots)$ khi $a$ có giá trị là", "có một điểm tới hạn $M(\dots)$ thì giá trị $a$".
- Các bước:
  1. Tính $f_x$, $f_y$, giữ nguyên chữ $a$.
  2. Thay tọa độ $M$ vào đạo hàm riêng có chứa $a$, cho bằng 0, giải $a$.
  3. Thay $M$ vào đạo hàm riêng còn lại, phải được 0 (kiểm tra).
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Tìm $a$ để $f(x, y) = x^2 + y^2 + xy - ax + 3y$ có điểm dừng $M(3, -3)$.

- $f_x = 2x + y - a$. Thay $M$: $2\cdot 3 + (-3) - a = 0 \Rightarrow 6 - 3 - a = 0 \Rightarrow 3 - a = 0 \Rightarrow a = 3$.
- Kiểm tra $f_y = 2y + x + 3$: $2\cdot(-3) + 3 + 3 = -6 + 6 = 0$. Đúng.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 11.1.c (4 câu)

:::: cau Câu 297 · Đề thi thật 29/11/2026 — mã 26723 câu 2 · ⭐ ĐỀ THẬT
Hàm số $f(x,y) = x^2 + 3y^2 + xy - ax + 4y + 3$ có điểm dừng $M(2, -1)$ khi $a$ có giá trị là:

::: pa
- A. $-3$
- B. $2$
- C. $3$
- D. $-2$
:::

::: giai
**Đáp án: C** (đáp án tham khảo của trung tâm luyện thi, tự tính khớp).

**Cách giải từng bước:**
1. Tính $f_x$ (coi $y$ là hằng số): $x^2 \to 2x$; $3y^2 \to 0$; $xy \to y$; $-ax \to -a$; $4y \to 0$; $3 \to 0$. Vậy $f_x = 2x + y - a$.
2. Tính $f_y$ (coi $x$ là hằng số): $x^2 \to 0$; $3y^2 \to 6y$; $xy \to x$; $-ax \to 0$; $4y \to 4$. Vậy $f_y = 6y + x + 4$.
3. Thay $M(2, -1)$ vào $f_x = 0$: $2\cdot 2 + (-1) - a = 0 \Rightarrow 4 - 1 - a = 0 \Rightarrow 3 - a = 0 \Rightarrow a = 3$.
4. Kiểm tra $f_y(2, -1) = 6\cdot(-1) + 2 + 4 = -6 + 6 = 0$. Đúng, $M$ thỏa cả hai phương trình.

![Câu 297: M là tâm các đường mức](../hinh/b11-cau297.png)

*Nhìn vào đâu: với $a = 3$, các đường mức của $f$ là các elip lồng nhau có chung tâm $M(2, -1)$. Tâm đó là điểm dừng (ở đây còn là cực tiểu, giá trị $f(2, -1) = -2$).*

**Vì sao các phương án khác sai:** thay vào $f_x(2, -1) = 3 - a$:
- A. $a = -3$: $3 - (-3) = 6 \ne 0$. Đây là lỗi đạo hàm $-ax$ thành $+a$.
- B. $a = 2$: $3 - 2 = 1 \ne 0$.
- D. $a = -2$: $3 - (-2) = 5 \ne 0$.

**Lỗi dễ mắc:** quên số hạng $y$ do $xy$ sinh ra trong $f_x$ (khi đó được $4 - a = 0$, $a = 4$, không có trong phương án); sai dấu của $-ax$.
:::
::::

:::: cau Câu 307 · Đề thi thật 29/11/2026 — mã 26724 câu 2 · ⭐ ĐỀ THẬT
Hàm số $f(x,y) = x^2 - 3y^2 - 2xy - ax - 2y + 1$ có điểm dừng $M(2, -1)$ khi $a$ có giá trị là:

::: pa
- A. $2$
- B. $6$
- C. $-2$
- D. $4$
:::

::: giai
**Đáp án: B** (đáp án tham khảo của trung tâm luyện thi, tự tính khớp).

**Cách giải từng bước:**
1. $f_x$: $x^2 \to 2x$; $-3y^2 \to 0$; $-2xy \to -2y$; $-ax \to -a$; $-2y \to 0$; $1 \to 0$. Vậy $f_x = 2x - 2y - a$.
2. $f_y$: $x^2 \to 0$; $-3y^2 \to -6y$; $-2xy \to -2x$; $-ax \to 0$; $-2y \to -2$. Vậy $f_y = -6y - 2x - 2$.
3. Thay $M(2, -1)$ vào $f_x = 0$: $2\cdot 2 - 2\cdot(-1) - a = 0 \Rightarrow 4 + 2 - a = 0 \Rightarrow 6 - a = 0 \Rightarrow a = 6$.
4. Kiểm tra $f_y(2, -1) = -6\cdot(-1) - 2\cdot 2 - 2 = 6 - 4 - 2 = 0$. Đúng.

**Vì sao các phương án khác sai:** $f_x(2, -1) = 6 - a$.
- A. $a = 2$: ra khi thay $y = -1$ vào $-2y$ mà quên dấu ($4 - 2 - a = 0$). Thực tế $6 - 2 = 4 \ne 0$.
- C. $a = -2$: $6 + 2 = 8 \ne 0$ (vừa sai dấu $y$ vừa sai dấu $a$).
- D. $a = 4$: ra khi quên hẳn số hạng $-2y$ do $-2xy$ sinh ra ($4 - a = 0$). Thực tế $6 - 4 = 2 \ne 0$.

**Lỗi dễ mắc:** $-2\cdot(-1)$ là $+2$, không phải $-2$.
:::
::::

:::: cau Câu 320 · Đề thi thật 12/12/2026 — mã 26723 câu 2 · ⭐ ĐỀ THẬT
Hàm số $f(x,y) = x^2 + 3y^2 + 2xy + ax - 2y + 6$ có điểm dừng $M(-2, 1)$ khi $a$ có giá trị là:

::: pa
- A. $-2$
- B. $-5$
- C. $5$
- D. $2$
:::

::: giai
**Đáp án: D** (đáp án tham khảo của trung tâm luyện thi, tự tính khớp).

**Cách giải từng bước:**
1. $f_x$: $x^2 \to 2x$; $3y^2 \to 0$; $2xy \to 2y$; $ax \to a$; $-2y \to 0$; $6 \to 0$. Vậy $f_x = 2x + 2y + a$.
2. $f_y$: $3y^2 \to 6y$; $2xy \to 2x$; $-2y \to -2$; các số hạng còn lại cho 0. Vậy $f_y = 6y + 2x - 2$.
3. Thay $M(-2, 1)$ vào $f_x = 0$: $2\cdot(-2) + 2\cdot 1 + a = 0 \Rightarrow -4 + 2 + a = 0 \Rightarrow -2 + a = 0 \Rightarrow a = 2$.
4. Kiểm tra $f_y(-2, 1) = 6\cdot 1 + 2\cdot(-2) - 2 = 6 - 4 - 2 = 0$. Đúng.

**Vì sao các phương án khác sai:** $f_x(-2, 1) = -2 + a$.
- A. $a = -2$: $-2 - 2 = -4 \ne 0$. Đây là lỗi chuyển vế sai dấu ($a = -2$ thay vì $a = 2$).
- B. $a = -5$: $-2 - 5 = -7 \ne 0$.
- C. $a = 5$: $-2 + 5 = 3 \ne 0$.

**Lỗi dễ mắc:** ở câu này số hạng là $+ax$ (không phải $-ax$ như Câu 297, 307), nên $f_x$ có $+a$. Đọc kỹ dấu trước khi đạo hàm.
:::
::::

:::: cau Câu 199 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Nếu hàm $f(x, y) = ax^2 + 4xy + \dfrac{1}{2}y^2 + 5x - 10$ có một điểm tới hạn $M(1, -4)$ thì giá trị $a$ bằng bao nhiêu?

::: pa
- A. $a = 1$
- B. $a = \dfrac{11}{2}$
- C. $a = -\dfrac{11}{2}$
- D. $a = 2$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $f_x$: $ax^2 \to 2ax$ (chữ $a$ là hằng số); $4xy \to 4y$; $\dfrac{1}{2}y^2 \to 0$; $5x \to 5$; $-10 \to 0$. Vậy $f_x = 2ax + 4y + 5$.
2. $f_y$: $4xy \to 4x$; $\dfrac{1}{2}y^2 \to y$; các số hạng còn lại cho 0. Vậy $f_y = 4x + y$.
3. Kiểm tra $f_y(1, -4) = 4\cdot 1 + (-4) = 0$. Đúng với mọi $a$, nên $a$ được quyết định bởi $f_x$.
4. Thay $M(1, -4)$ vào $f_x = 0$: $2a\cdot 1 + 4\cdot(-4) + 5 = 0 \Rightarrow 2a - 16 + 5 = 0 \Rightarrow 2a - 11 = 0 \Rightarrow 2a = 11 \Rightarrow a = \dfrac{11}{2}$.

**Vì sao các phương án khác sai:** $f_x(1, -4) = 2a - 11$.
- A. $a = 1$: $2 - 11 = -9 \ne 0$.
- C. $a = -\dfrac{11}{2}$: $-11 - 11 = -22 \ne 0$. Đây là lỗi chuyển vế sai dấu.
- D. $a = 2$: $4 - 11 = -7 \ne 0$.

**Lỗi dễ mắc:** đạo hàm $ax^2$ thành $ax$ (quên nhân 2); tính $-16 + 5$ sai thành $-21$.
:::
::::

### Lỗi hay gặp

- Thay tọa độ $M$ vào $f$ rồi cho bằng 0: sai. Điểm dừng là nơi $f_x = 0$ và $f_y = 0$, nên thay $M$ vào **đạo hàm riêng** chứa tham số.
- Đạo hàm $-ax$ theo $x$ là $-a$ (giữ dấu); đạo hàm $2xy$ theo $x$ là $2y$, không phải 2.
- Nên thay $M$ vào đạo hàm riêng còn lại để kiểm tra nó bằng 0 (đề cho đúng thì luôn bằng 0).

::: luyen Luyện thêm dạng 11.1.c (bài biên soạn)
**Câu L-11.1.c.1.** Hàm $f(x, y) = x^2 + y^2 + 2xy - ax - 6y + 5$ có điểm dừng $M(1, 2)$ khi $a$ bằng:

- A. $6$
- B. $-6$
- C. $4$
- D. $2$

**Đáp án:** A.

1. Kiểm tra $f_y = 2y + 2x - 6$: tại $M(1, 2)$ bằng $4 + 2 - 6 = 0$, đúng.
2. $f_x = 2x + 2y - a$. Tại $M$: $2 \cdot 1 + 2 \cdot 2 - a = 0 \Rightarrow 6 - a = 0$.
3. $a = 6$.

Nhiễu: B sai dấu khi chuyển vế; C đạo hàm $2xy$ theo $x$ thành 2 ($2 + 2 - a$); D bỏ quên số hạng $2y$.
:::

## Dạng 11.1.d. Phân loại điểm tới hạn và tìm cực trị (thuộc chủ đề 11.1)

::: kien_thuc
Đây là dạng **tự luận câu 3** của đề thật 29/11/2026 ("Tìm cực trị của hàm số $w = \dots$"). Quy trình gồm hai bước lớn:

- **Điều kiện cần:** tìm điểm dừng (Dạng 11.1.b).
- **Điều kiện đủ:** tính đạo hàm riêng cấp hai, lập $D$, xét dấu $D$ và $f_{xx}$ tại từng điểm dừng.

**Cách tính đạo hàm riêng cấp hai.** Lấy kết quả $f_x$ và đạo hàm tiếp:

- $f_{xx}$ = đạo hàm của $f_x$ theo $x$;
- $f_{yy}$ = đạo hàm của $f_y$ theo $y$;
- $f_{xy}$ = đạo hàm của $f_x$ theo $y$.

Ví dụ $f = x^2 + 3xy + 5y^2$: $f_x = 2x + 3y$, $f_y = 3x + 10y$. Suy ra $f_{xx} = 2$, $f_{yy} = 10$, $f_{xy} = 3$. Khi đó $D = 2\cdot 10 - 3^2 = 20 - 9 = 11$.

**Hàm bậc hai** có $f_{xx}$, $f_{yy}$, $f_{xy}$ là các **hằng số**, nên $D$ là một số, tính một lần là xong. **Hàm bậc ba** có $D$ chứa $x$, $y$: phải **thay từng điểm** vào.

**Mẹo nhanh cho hàm bậc hai** $f = Ax^2 + Bxy + Cy^2 + \dots$: $f_{xx} = 2A$, $f_{yy} = 2C$, $f_{xy} = B$, nên $D = 4AC - B^2$.

**Tính giá trị cực trị:** thay tọa độ điểm cực trị vào chính hàm $f$ (không phải vào đạo hàm). Với phân số, nên quy đồng về cùng mẫu rồi cộng tử số.
:::

::: cong_thuc
$$
D = f_{xx}\cdot f_{yy} - \left(f_{xy}\right)^2
$$

$$
\begin{aligned}
D \lt 0 &\Rightarrow \text{điểm yên ngựa (không có cực trị)} \\
D \gt 0,\ f_{xx} \gt 0 &\Rightarrow \text{cực tiểu} \\
D \gt 0,\ f_{xx} \lt 0 &\Rightarrow \text{cực đại} \\
D = 0 &\Rightarrow \text{không kết luận được}
\end{aligned}
$$

- Luôn xét $D$ **trước**. Chỉ khi $D \gt 0$ mới nhìn dấu $f_{xx}$.
- $\left(f_{xy}\right)^2$ luôn không âm: $f_{xy} = -3$ thì $\left(f_{xy}\right)^2 = 9$.
:::

::: nhan_dien
- Từ khóa: "phân loại điểm tới hạn", "tìm cực trị", "là điểm yên ngựa / cực đại / cực tiểu".
- Các bước (dùng cho cả tự luận):
  1. Tính $f_x$, $f_y$; giải hệ $f_x = 0$, $f_y = 0$ để có các điểm dừng.
  2. Tính $f_{xx}$, $f_{yy}$, $f_{xy}$; lập $D$.
  3. Tại từng điểm dừng: tính $D$, nếu $D \gt 0$ xét dấu $f_{xx}$, kết luận theo bảng.
  4. Tính giá trị hàm tại điểm cực trị (nếu đề hỏi "tìm cực trị").
:::

::: vi_du
**Ví dụ 1 (tài liệu biên soạn).** Phân loại điểm tới hạn của $f(x, y) = x^2 + xy + y^2 - 6x - 6y$.

- Ở Dạng 11.1.b, Ví dụ 2 ta đã có điểm tới hạn $(2, 2)$.
- $f_x = 2x + y - 6 \Rightarrow f_{xx} = 2$, $f_{xy} = 1$. $f_y = x + 2y - 6 \Rightarrow f_{yy} = 2$.
- $D = 2\cdot 2 - 1^2 = 4 - 1 = 3 \gt 0$ và $f_{xx} = 2 \gt 0$, nên $(2, 2)$ là **cực tiểu**.
- Giá trị cực tiểu: $f(2, 2) = 4 + 4 + 4 - 12 - 12 = -12$.

**Ví dụ 2 (tài liệu biên soạn).** Phân loại điểm tới hạn của $f(x, y) = x^3 - 3x + y^2$ (Dạng 11.1.b, Ví dụ 3: hai điểm $(1, 0)$ và $(-1, 0)$).

- $f_x = 3x^2 - 3 \Rightarrow f_{xx} = 6x$, $f_{xy} = 0$. $f_y = 2y \Rightarrow f_{yy} = 2$.
- $D(x, y) = 6x\cdot 2 - 0^2 = 12x$ (chứa $x$, phải thay từng điểm).
- Tại $(1, 0)$: $D = 12 \gt 0$, $f_{xx} = 6 \gt 0$, **cực tiểu**, $f(1, 0) = 1 - 3 + 0 = -2$.
- Tại $(-1, 0)$: $D = -12 \lt 0$, **điểm yên ngựa**.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 11.1.d (5 câu)

:::: cau Câu 93 · Ví dụ 2, Bài 11 · 📖 Ví dụ bài giảng
Phân loại các điểm tới hạn của hàm: $f(x, y) = y^2 - x^2$

::: giai
**Kết quả:** $D(0, 0) = -4 \lt 0$, điểm tới hạn $(0, 0)$ là **điểm yên ngựa**.

**Cách giải từng bước:**
1. Từ Câu 92: $f_x = -2x$, $f_y = 2y$, điểm tới hạn duy nhất là $(0, 0)$.
2. Đạo hàm cấp hai: $f_{xx} = (-2x)'_x = -2$; $f_{yy} = (2y)'_y = 2$; $f_{xy} = (-2x)'_y = 0$ (vì $-2x$ không chứa $y$).
3. $D(x, y) = (-2)\cdot 2 - 0^2 = -4$, nên $D(0, 0) = -4$.
4. $D \lt 0$ nên $(0, 0)$ là điểm yên ngựa. Hình minh họa: xem Câu 92.

**Lỗi dễ mắc:** thấy $f_{xx} = -2 \lt 0$ liền kết luận cực đại. Phải xét $D$ trước: $D \lt 0$ thì là yên ngựa, không cần nhìn $f_{xx}$.
:::
::::

:::: cau Câu 232 · Hệ thống — LTTN Bài 12 · 🖥️ Hệ thống
Cho hàm $f(x, y) = -2x^2 + y^2$. Khi đó điểm $(0, 0)$ là

::: pa
- A. điểm yên ngựa của hàm $f(x, y)$.
- B. điểm cực đại của hàm $f(x, y)$.
- C. điểm cực tiểu của hàm $f(x, y)$.
- D. không phải là điểm tới hạn của hàm $f(x, y)$.
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**
1. $f_x = -4x$, $f_y = 2y$. Tại $(0, 0)$: $f_x = 0$, $f_y = 0$, nên $(0, 0)$ là điểm tới hạn.
2. $f_{xx} = -4$, $f_{yy} = 2$, $f_{xy} = 0$.
3. $D(0, 0) = (-4)\cdot 2 - 0^2 = -8 \lt 0$.
4. $D \lt 0$ nên $(0, 0)$ là điểm yên ngựa. (Hàm này giống hệt $y^2 - x^2$ ở Câu 93, chỉ khác hệ số.)

**Vì sao các phương án khác sai:**
- B. Cực đại cần $D \gt 0$ và $f_{xx} \lt 0$. Ở đây $f_{xx} = -4 \lt 0$ nhưng $D = -8 \lt 0$, nên không phải cực đại.
- C. Cực tiểu cần $D \gt 0$, không thỏa.
- D. Sai vì $f_x(0, 0) = 0$ và $f_y(0, 0) = 0$, nên $(0, 0)$ đúng là điểm tới hạn.

**Lỗi dễ mắc:** chọn B vì chỉ nhìn $f_{xx} \lt 0$.
:::
::::

:::: cau Câu 94 · Ví dụ 3, Bài 11 · 📖 Ví dụ bài giảng
Tìm tất cả điểm tới hạn của hàm: $f(x, y) = x^3 - y^3 - 3xy$ và phân loại mỗi điểm tương ứng với cực đại tương đối, cực tiểu tương đối hay điểm yên ngựa.

::: giai
**Kết quả:** $(0, 0)$ là điểm yên ngựa; $f$ đạt **cực đại tương đối** tại $(-1, 1)$, giá trị cực đại $f(-1, 1) = 1$.

**Cách giải từng bước:**

*Bước 1, điểm tới hạn.*
1. $f_x = 3x^2 - 3y$ (vì $-y^3$ cho 0, $-3xy$ cho $-3y$).
2. $f_y = -3y^2 - 3x$ (vì $x^3$ cho 0, $-3xy$ cho $-3x$).
3. $3x^2 - 3y = 0 \Rightarrow y = x^2$. $-3y^2 - 3x = 0 \Rightarrow x = -y^2$.
4. Thay $y = x^2$ vào $x = -y^2$: $x = -(x^2)^2 = -x^4 \Rightarrow x^4 + x = 0 \Rightarrow x(x^3 + 1) = 0$.
5. $x = 0$ hoặc $x^3 = -1 \Rightarrow x = -1$.
6. $x = 0 \Rightarrow y = 0^2 = 0$: điểm $(0, 0)$. $x = -1 \Rightarrow y = (-1)^2 = 1$: điểm $(-1, 1)$.

*Bước 2, đạo hàm cấp hai và $D$.*

7. $f_{xx} = (3x^2 - 3y)'_x = 6x$; $f_{yy} = (-3y^2 - 3x)'_y = -6y$; $f_{xy} = (3x^2 - 3y)'_y = -3$.
8. $D(x, y) = 6x\cdot(-6y) - (-3)^2 = -36xy - 9$. $D$ chứa $x$, $y$ nên phải thay từng điểm.

*Bước 3, phân loại.*

9. Tại $(0, 0)$: $D = -36\cdot 0\cdot 0 - 9 = -9 \lt 0$, **điểm yên ngựa**.
10. Tại $(-1, 1)$: $D = -36\cdot(-1)\cdot 1 - 9 = 36 - 9 = 27 \gt 0$; $f_{xx}(-1, 1) = 6\cdot(-1) = -6 \lt 0$, **cực đại tương đối**.
11. Giá trị cực đại (bổ sung, slide không tính): $f(-1, 1) = (-1)^3 - 1^3 - 3\cdot(-1)\cdot 1 = -1 - 1 + 3 = 1$.

![Đường mức của f = x³ − y³ − 3xy](../hinh/b11-vd3-duong-muc.png)

*Nhìn vào đâu: quanh $(-1, 1)$ (tam giác đỏ) các đường mức là những vòng kín lồng nhau với giá trị tăng dần vào trong (0,5; 0,8; 0,95), nên đó là đỉnh đồi cao 1. Tại $(0, 0)$ (ô vuông) đường mức $0$ tự cắt chính nó, dấu hiệu của điểm yên ngựa.*

**Lỗi dễ mắc:** chia $x^4 + x = 0$ cho $x$ làm mất điểm $(0, 0)$; viết $(-3)^2 = -9$ (đúng là $9$); quên thay từng điểm vì $D$ chứa $x$, $y$.
:::
::::

:::: cau Câu 306 · Đề thi thật 29/11/2026 — mã 26723 tự luận câu 3 · ⭐ ĐỀ THẬT
Tìm cực trị của hàm số: $w = 5x^2 + 2xy + 3y^2 - x + 3y + 1$

::: giai
**Kết quả:** hàm đạt **cực tiểu** tại $M\left(\dfrac{3}{14};\, -\dfrac{4}{7}\right)$, giá trị cực tiểu $w_{CT} = \dfrac{1}{28}$. (Khớp đáp án tham khảo của trung tâm luyện thi; bài giải kiểu đi thi: xem PDF2, phần Bài 11.)

**Cách giải từng bước:**

*Bước 1, điểm dừng.*
1. $w_x = 10x + 2y - 1$ (vì $5x^2 \to 10x$, $2xy \to 2y$, $3y^2 \to 0$, $-x \to -1$, $3y \to 0$).
2. $w_y = 2x + 6y + 3$ (vì $2xy \to 2x$, $3y^2 \to 6y$, $3y \to 3$).
3. Hệ $\begin{cases} 10x + 2y - 1 = 0 \\ 2x + 6y + 3 = 0 \end{cases}$.
4. Từ phương trình sau: $2x = -6y - 3 \Rightarrow x = \dfrac{-6y - 3}{2}$.
5. Thay vào phương trình đầu: $10\cdot\dfrac{-6y - 3}{2} + 2y - 1 = 0 \Rightarrow 5(-6y - 3) + 2y - 1 = 0 \Rightarrow -30y - 15 + 2y - 1 = 0 \Rightarrow -28y - 16 = 0$.
6. $-28y = 16 \Rightarrow y = -\dfrac{16}{28} = -\dfrac{4}{7}$.
7. $x = \dfrac{-6\cdot\left(-\frac{4}{7}\right) - 3}{2} = \dfrac{\frac{24}{7} - \frac{21}{7}}{2} = \dfrac{\frac{3}{7}}{2} = \dfrac{3}{14}$.
8. Điểm dừng $M\left(\dfrac{3}{14};\, -\dfrac{4}{7}\right)$.

*Bước 2, điều kiện đủ.*

9. $w_{xx} = 10$, $w_{yy} = 6$, $w_{xy} = 2$.
10. $D = 10\cdot 6 - 2^2 = 60 - 4 = 56 \gt 0$ và $w_{xx} = 10 \gt 0$, nên $M$ là điểm **cực tiểu**.

*Bước 3, giá trị cực tiểu.* Quy đồng mẫu 196 ($196 = 14^2$):

$$
\begin{aligned}
5x^2 &= 5\cdot\frac{9}{196} = \frac{45}{196}, & 2xy &= 2\cdot\frac{3}{14}\cdot\left(-\frac{4}{7}\right) = -\frac{24}{98} = -\frac{48}{196}, \\
3y^2 &= 3\cdot\frac{16}{49} = \frac{192}{196}, & -x &= -\frac{3}{14} = -\frac{42}{196}, \\
3y &= -\frac{12}{7} = -\frac{336}{196}, & 1 &= \frac{196}{196}.
\end{aligned}
$$

$$
w_{CT} = \frac{45 - 48 + 192 - 42 - 336 + 196}{196} = \frac{7}{196} = \frac{1}{28} \approx 0.0357.
$$

![Câu 306 và 316: mặt cái bát và đường mức elip](../hinh/b11-cau306-316.png)

*Nhìn vào đâu: hình trái là mặt $w$ của Câu 306, có dạng cái bát, chấm đỏ ở đáy là điểm cực tiểu. Hình phải là đường mức của Câu 316: các elip lồng nhau, giá trị nhỏ dần vào tâm, tâm $M$ là cực tiểu. Hàm bậc hai có $D \gt 0$ luôn có hình dạng như vậy.*

**Lỗi dễ mắc:** quên hệ số 2 của $2xy$ (khi đó $w_x$ có $y$ thay vì $2y$); kết luận cực đại hay cực tiểu mà không xét dấu $w_{xx}$; tính giá trị cực tiểu bằng cách thay vào đạo hàm thay vì vào $w$.
:::
::::

:::: cau Câu 316 · Đề thi thật 29/11/2026 — mã 26724 tự luận câu 3; mã 26725 tự luận câu 3 · ⭐ ĐỀ THẬT
Tìm cực trị của hàm số: $w = x^2 - 2xy + 5y^2 + x + 2y + 5$

::: giai
**Kết quả:** hàm đạt **cực tiểu** tại $M\left(-\dfrac{7}{8};\, -\dfrac{3}{8}\right)$, giá trị cực tiểu $w_{CT} = \dfrac{67}{16} = 4.1875$. (Khớp đáp án tham khảo của trung tâm luyện thi.)

**Cách giải từng bước:**

*Bước 1, điểm dừng.*
1. $w_x = 2x - 2y + 1$ (vì $x^2 \to 2x$, $-2xy \to -2y$, $x \to 1$).
2. $w_y = -2x + 10y + 2$ (vì $-2xy \to -2x$, $5y^2 \to 10y$, $2y \to 2$).
3. Hệ $\begin{cases} 2x - 2y + 1 = 0 \\ -2x + 10y + 2 = 0 \end{cases}$.
4. Cộng hai phương trình vế theo vế ($2x$ và $-2x$ triệt tiêu): $(-2y + 10y) + (1 + 2) = 0 \Rightarrow 8y + 3 = 0 \Rightarrow y = -\dfrac{3}{8}$.
5. Từ phương trình đầu: $2x = 2y - 1 \Rightarrow x = y - \dfrac{1}{2} = -\dfrac{3}{8} - \dfrac{4}{8} = -\dfrac{7}{8}$.
6. Điểm dừng $M\left(-\dfrac{7}{8};\, -\dfrac{3}{8}\right)$.

*Bước 2, điều kiện đủ.*

7. $w_{xx} = 2$, $w_{yy} = 10$, $w_{xy} = -2$.
8. $D = 2\cdot 10 - (-2)^2 = 20 - 4 = 16 \gt 0$ và $w_{xx} = 2 \gt 0$, nên $M$ là điểm **cực tiểu**.

*Bước 3, giá trị cực tiểu.* Quy đồng mẫu 64:

$$
\begin{aligned}
x^2 &= \frac{49}{64}, & -2xy &= -2\cdot\left(-\frac{7}{8}\right)\cdot\left(-\frac{3}{8}\right) = -\frac{42}{64}, & 5y^2 &= 5\cdot\frac{9}{64} = \frac{45}{64}, \\
x &= -\frac{56}{64}, & 2y &= -\frac{6}{8} = -\frac{48}{64}, & 5 &= \frac{320}{64}.
\end{aligned}
$$

$$
w_{CT} = \frac{49 - 42 + 45 - 56 - 48 + 320}{64} = \frac{268}{64} = \frac{67}{16}.
$$

Hình đường mức của câu này: xem hình ở Câu 306 (bên phải).

**Lỗi dễ mắc:** tính $D = w_{xx}w_{yy} + (w_{xy})^2$ (sai dấu, đúng là trừ); thay số sai dấu ở $-2xy$: tích của hai số âm là dương, nhân tiếp với $-2$ thành âm.
:::
::::

::: trinh_bay
Mẫu trình bày tự luận "Tìm cực trị của hàm số $w = \dots$" (theo Câu 316):

– Điều kiện cần: $w_x = 2x - 2y + 1 = 0$, $w_y = -2x + 10y + 2 = 0$. Giải hệ được điểm dừng $M\left(-\dfrac{7}{8};\, -\dfrac{3}{8}\right)$.

– Điều kiện đủ: $w_{xx} = 2$, $w_{xy} = -2$, $w_{yy} = 10$, $D = 2\cdot 10 - (-2)^2 = 16 \gt 0$, $w_{xx} = 2 \gt 0$.

– Kết luận: hàm số đạt cực tiểu tại $M\left(-\dfrac{7}{8};\, -\dfrac{3}{8}\right)$, $w_{CT} = \dfrac{67}{16}$.
:::

::: luyen
(tài liệu biên soạn) Tìm cực trị của: a) $w = x^2 + xy + y^2 - 3x$; b) $w = -x^2 + 2xy - 3y^2 + 4y$.

Đáp số: a) $w_x = 2x + y - 3$, $w_y = x + 2y$, điểm dừng $(2, -1)$, $D = 3 \gt 0$, $w_{xx} = 2 \gt 0$, cực tiểu $w(2, -1) = -3$. b) $w_x = -2x + 2y$, $w_y = 2x - 6y + 4$, điểm dừng $(1, 1)$, $D = (-2)(-6) - 2^2 = 8 \gt 0$, $w_{xx} = -2 \lt 0$, cực đại $w(1, 1) = 2$.
:::

### Lỗi hay gặp

- Với hàm bậc ba, $f_{xx}$, $f_{xy}$, $f_{yy}$ phụ thuộc điểm: phải tính $D$ **riêng tại từng** điểm tới hạn.
- Giá trị cực trị phải thay điểm vào $f$, không thay vào $D$ hay $f_x$.
- Đảo tọa độ $(x;\, y)$ khi ghi kết quả.

::: luyen Luyện thêm dạng 11.1.d (bài biên soạn)
**Câu L-11.1.d.1.** Cho $f(x, y) = x^2 - 3y^2 + 4x + 6y$. Điểm $(-2;\, 1)$ là:

- A. điểm cực tiểu của $f$
- B. điểm yên ngựa của $f$
- C. điểm cực đại của $f$
- D. không phải điểm tới hạn của $f$

**Đáp án:** B.

1. $f_x = 2x + 4 = 0 \Rightarrow x = -2$; $f_y = -6y + 6 = 0 \Rightarrow y = 1$: $(-2;\, 1)$ là điểm tới hạn.
2. $f_{xx} = 2$, $f_{yy} = -6$, $f_{xy} = 0$: $D = 2 \cdot (-6) - 0 = -12$.
3. $D \lt 0$ nên $(-2;\, 1)$ là điểm yên ngựa.

Nhiễu: A chỉ nhìn $f_{xx} = 2 \gt 0$ mà không tính $D$; D là sai vì cả hai đạo hàm riêng đều bằng 0 tại đó.

**Câu L-11.1.d.2.** Cực trị của $f(x, y) = -x^2 + xy - y^2 + 3x$ là:

- A. cực tiểu tại $(2;\, 1)$, giá trị cực tiểu $3$
- B. điểm $(2;\, 1)$ là điểm yên ngựa
- C. cực đại tại $(1;\, 2)$
- D. cực đại tại $(2;\, 1)$, giá trị cực đại $3$

**Đáp án:** D.

1. $f_x = -2x + y + 3 = 0$; $f_y = x - 2y = 0 \Rightarrow x = 2y$. Thay: $-4y + y + 3 = 0 \Rightarrow y = 1$, $x = 2$.
2. $f_{xx} = -2$, $f_{yy} = -2$, $f_{xy} = 1$: $D = 4 - 1 = 3 \gt 0$ và $f_{xx} \lt 0$, nên là cực đại.
3. $f(2, 1) = -4 + 2 - 1 + 6 = 3$.

Nhiễu: A nhầm dấu $f_{xx}$; B tính đảo $D = (f_{xy})^2 - f_{xx}f_{yy} = -3$ nên tưởng là yên ngựa; C đảo tọa độ.
:::

## Dạng 11.1.e. Tìm tham số để hàm có cực tiểu tại điểm tới hạn duy nhất (thuộc chủ đề 11.1)

::: kien_thuc
Đề cho hàm bậc hai có tham số $a$ ở hệ số của $y^2$, hỏi $a$ bằng bao nhiêu để hàm "đạt cực tiểu tại điểm tới hạn duy nhất". Cần hai điều:

1. **Có đúng một điểm tới hạn**: hệ $f_x = 0$, $f_y = 0$ phải có nghiệm duy nhất. Với hàm bậc hai, điều này xảy ra khi $D \ne 0$. Nếu $D = 0$ thì hệ hoặc vô nghiệm, hoặc vô số nghiệm.
2. **Điểm đó là cực tiểu**: $D \gt 0$ và $f_{xx} \gt 0$.

Điều kiện 2 ($D \gt 0$) đã bao hàm điều kiện 1 ($D \ne 0$). Nên chỉ cần giải $D \gt 0$ (với $f_{xx} \gt 0$), rồi chọn phương án thỏa.

Với $f = x^2 + Bxy + ay^2 + \dots$: $f_{xx} = 2 \gt 0$ luôn đúng; $D = 2\cdot 2a - B^2 = 4a - B^2$.
:::

::: cong_thuc
$$
\text{Cực tiểu tại điểm tới hạn duy nhất} \iff D = f_{xx}f_{yy} - f_{xy}^2 \gt 0 \ \text{ và } \ f_{xx} \gt 0
$$

- $D = 0$: không có điểm tới hạn duy nhất (loại).
- $D \lt 0$: có điểm tới hạn nhưng là yên ngựa (loại).
:::

::: nhan_dien
- Từ khóa: "đạt cực tiểu tại điểm tới hạn duy nhất nếu", có chữ $a$ trong hàm.
- Các bước:
  1. Tính $f_{xx}$, $f_{yy}$ (chứa $a$), $f_{xy}$.
  2. Lập $D$ theo $a$, giải $D \gt 0$. Kiểm tra $f_{xx} \gt 0$.
  3. Chọn phương án thỏa bất phương trình (phương án làm $D = 0$ là bẫy).
:::

![Câu 179: ba trường hợp a = 5, 4, 3](../hinh/b11-cau179.png)

*Nhìn vào đâu: đây là đường mức của hàm Câu 179 ứng với ba giá trị của $a$. Với $a = 5$ ($D = 4$) các đường mức là elip có tâm $(4, -2)$: cực tiểu. Với $a = 4$ ($D = 0$) đường mức là các parabol, không có tâm nào, không có điểm tới hạn. Với $a = 3$ ($D = -4$) đường mức là hyperbol cắt nhau tại $(-4, 2)$: điểm yên ngựa.*

### Giải toàn bộ câu ngân hàng thuộc dạng 11.1.e (2 câu)

:::: cau Câu 179 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Hàm $f(x,y) = x^2 + 4xy + ay^2 + 4y$ đạt cực tiểu tại điểm tới hạn duy nhất nếu

::: pa
- A. $a = 2$
- B. $a = 3$
- C. $a = 4$
- D. $a = 5$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**
1. $f_x = 2x + 4y$, $f_y = 4x + 2ay + 4$.
2. $f_{xx} = 2$, $f_{yy} = 2a$, $f_{xy} = 4$.
3. $D = 2\cdot 2a - 4^2 = 4a - 16$.
4. Cực tiểu cần $D \gt 0$: $4a - 16 \gt 0 \Rightarrow 4a \gt 16 \Rightarrow a \gt 4$. Và $f_{xx} = 2 \gt 0$ luôn đúng.
5. Trong các phương án chỉ $a = 5$ lớn hơn 4. Khi đó điểm tới hạn: $x = -2y$, $4(-2y) + 10y + 4 = 0 \Rightarrow 2y = -4 \Rightarrow y = -2$, $x = 4$; điểm $(4, -2)$ là cực tiểu.

**Vì sao các phương án khác sai:**
- A. $a = 2$: $D = 8 - 16 = -8 \lt 0$. Có điểm tới hạn $(-2, 1)$ nhưng là yên ngựa.
- B. $a = 3$: $D = 12 - 16 = -4 \lt 0$. Điểm tới hạn $(-4, 2)$ là yên ngựa.
- C. $a = 4$: $D = 0$. Hệ thành $x = -2y$ và $4(-2y) + 8y + 4 = 0 \Rightarrow 4 = 0$, vô lý: không có điểm tới hạn nào.

**Lỗi dễ mắc:** chọn $a = 4$ vì giải nhầm $D \ge 0$; quên bình phương $f_{xy}$ ($4^2 = 16$).
:::
::::

:::: cau Câu 258 · Đề mẫu 3 — Từ xa · 📘 ĐỀ MẪU
Hàm $f(x, y) = x^2 + 6xy + ay^2 + 2y$ đạt cực tiểu tại điểm tới hạn duy nhất nếu

::: pa
- A. $a = 9$
- B. $a = 10$
- C. $a = 8$
- D. $a = 7$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $f_x = 2x + 6y$, $f_y = 6x + 2ay + 2$.
2. $f_{xx} = 2$, $f_{yy} = 2a$, $f_{xy} = 6$.
3. $D = 2\cdot 2a - 6^2 = 4a - 36$.
4. Cực tiểu cần $4a - 36 \gt 0 \Rightarrow 4a \gt 36 \Rightarrow a \gt 9$; $f_{xx} = 2 \gt 0$ đúng.
5. Chỉ có $a = 10$ thỏa $a \gt 9$.

**Vì sao các phương án khác sai:**
- A. $a = 9$: $D = 0$. Hệ: $x = -3y$, $6(-3y) + 18y + 2 = 0 \Rightarrow 2 = 0$, vô lý, không có điểm tới hạn.
- C. $a = 8$: $D = 32 - 36 = -4 \lt 0$, điểm tới hạn là yên ngựa.
- D. $a = 7$: $D = 28 - 36 = -8 \lt 0$, yên ngựa.

**Lỗi dễ mắc:** lấy $f_{xy}^2 = 6$ thay vì $36$; chọn $a = 9$ (biên của bất phương trình).
:::
::::

### Lỗi hay gặp

- Lấy dấu "$\ge$": $D = 0$ thì tiêu chuẩn không kết luận được, nên điều kiện cực tiểu là $D \gt 0$ **nghiêm ngặt** (giá trị làm $D = 0$ bị loại).
- Tính sai $f_{xy}$: là hệ số của $xy$ (với $2xy$ thì $f_{xy} = 2$), không nhân đôi thêm.
- $f_{yy}$ của $ay^2$ là $2a$, không phải $a$.

::: luyen Luyện thêm dạng 11.1.e (bài biên soạn)
**Câu L-11.1.e.1.** Hàm $f(x, y) = x^2 + 2xy + ay^2 + 6y$ đạt cực tiểu tại điểm tới hạn duy nhất nếu:

- A. $a = 1$
- B. $a = 0$
- C. $a = 2$
- D. $a = -1$

**Đáp án:** C.

1. $f_{xx} = 2$, $f_{xy} = 2$, $f_{yy} = 2a$.
2. $D = 2 \cdot 2a - 2^2 = 4a - 4$. Cần $D \gt 0 \Rightarrow 4a \gt 4 \Rightarrow a \gt 1$; khi đó $f_{xx} = 2 \gt 0$ nên là cực tiểu.
3. Trong các phương án chỉ $a = 2$ thỏa $a \gt 1$.

Nhiễu: A làm $D = 0$ (không kết luận được); B và D làm $D \lt 0$ (điểm yên ngựa).
:::

## Dạng 11.2. Bài toán tối ưu ứng dụng của hàm hai biến

::: kien_thuc
Trong kinh tế, ta hay cần chọn **hai con số** (hai mức giá, hai mức sản lượng, tọa độ một vị trí) để một đại lượng (lợi nhuận, điểm số, chi phí, khoảng cách) tốt nhất. Cách làm là đưa về Dạng 11.1.d:

1. **Đặt biến** $x$, $y$ là hai thứ cần chọn.
2. **Lập hàm mục tiêu** $f(x, y)$ theo đề. Hai công thức hay gặp:
   - Lợi nhuận = (số lượng bán) $\times$ (giá bán $-$ chi phí một đơn vị), cộng cho từng mặt hàng. Hoặc: Lợi nhuận = Doanh thu $-$ Chi phí, với Doanh thu = giá $\times$ lượng.
   - Bình phương khoảng cách từ $W(x, y)$ đến điểm $(a, b)$ là $(x - a)^2 + (y - b)^2$.
3. **Khai triển gọn** về dạng $Ax^2 + Bxy + Cy^2 + Ex + Fy + G$.
4. Giải $f_x = 0$, $f_y = 0$; tính $D$ và $f_{xx}$.
5. **Kết luận theo ngữ cảnh**: lợi nhuận, điểm số cần **cực đại** ($f_{xx} \lt 0$); chi phí, khoảng cách cần **cực tiểu** ($f_{xx} \gt 0$). Ghi đơn vị.

**Nhắc lại khai triển:** $(a + b)(c + d) = ac + ad + bc + bd$; $(x - a)^2 = x^2 - 2ax + a^2$. Ví dụ $(x - 3)^2 = x^2 - 6x + 9$.
:::

::: cong_thuc
$$
\text{Lợi nhuận} = \sum (\text{số lượng bán}) \times (\text{giá bán} - \text{chi phí}), \qquad \pi = R - C, \quad R = p\cdot x
$$

$$
d^2 = (x - a)^2 + (y - b)^2
$$

- Sau khi lập hàm, quy trình giống hệt Dạng 11.1.d.
- Trắc nghiệm có phương án: có thể thay từng phương án vào $f_x$, $f_y$ để loại nhanh.
:::

::: nhan_dien
- Từ khóa: "tối đa hóa lợi nhuận", "điểm cao nhất", "tối thiểu hóa tổng bình phương khoảng cách", "mức sản lượng mang lại lợi nhuận tối đa", "nên định giá".
- Các bước: đặt biến → lập hàm → khai triển → hệ $f_x = 0$, $f_y = 0$ → kiểm tra $D \gt 0$ và dấu $f_{xx}$ → trả lời đúng câu hỏi (giá bao nhiêu, đặt ở đâu).
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Doanh nghiệp bán hai sản phẩm với lợi nhuận $\pi(x, y) = 20x + 30y - x^2 - y^2$ (triệu đồng), $x$, $y$ là sản lượng. Tìm sản lượng cho lợi nhuận lớn nhất.

- $\pi_x = 20 - 2x = 0 \Rightarrow x = 10$. $\pi_y = 30 - 2y = 0 \Rightarrow y = 15$.
- $\pi_{xx} = -2$, $\pi_{yy} = -2$, $\pi_{xy} = 0$, $D = 4 \gt 0$, $\pi_{xx} \lt 0$: cực đại.
- Lợi nhuận lớn nhất $\pi(10, 15) = 200 + 450 - 100 - 225 = 325$ triệu đồng.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 11.2 (4 câu)

:::: cau Câu 95 · Ví dụ 4, Bài 11 · 📖 Ví dụ bài giảng
Kevin quản lý một cửa hàng tạp hóa bán hai loại thức ăn cho mèo, loại nội địa có chi phí 30 cents mỗi hộp và loại nhập khẩu có chi phí 40 cents mỗi hộp. Nếu Kevin bán loại nội địa với giá $x$ cents mỗi hộp và loại nhập khẩu với giá $y$ cents mỗi hộp thì mỗi ngày, cửa hàng sẽ bán được $70 - 5x + 4y$ hộp loại nội địa và $80 + 6x - 7y$ hộp loại nhập khẩu. Kevin nên định giá bán mỗi loại như thế nào để tối đa hóa tổng lợi nhuận từ việc bán thức ăn cho mèo hàng ngày? (Giả sử rằng lợi nhuận hàng ngày lớn nhất xảy ra ở điểm cực đại tương đối.)

::: giai
**Kết quả:** đặt giá **53 cents** mỗi hộp loại nội địa và **55 cents** mỗi hộp loại nhập khẩu.

**Cách giải từng bước:**

*Bước 1, lập hàm lợi nhuận.* Lợi nhuận mỗi hộp nội địa là $x - 30$, mỗi hộp nhập khẩu là $y - 40$.

$$
f(x, y) = (70 - 5x + 4y)(x - 30) + (80 + 6x - 7y)(y - 40)
$$

1. Khai triển phần đầu: $70x - 2100 - 5x^2 + 150x + 4xy - 120y = -5x^2 + 4xy + 220x - 120y - 2100$.
2. Khai triển phần sau: $80y - 3200 + 6xy - 240x - 7y^2 + 280y = -7y^2 + 6xy - 240x + 360y - 3200$.
3. Cộng lại (gom $x^2$, $xy$, $y^2$, $x$, $y$, hằng số):

$$
f(x, y) = -5x^2 + 10xy - 7y^2 - 20x + 240y - 5300
$$

*Bước 2, điểm tới hạn.*

4. $f_x = -10x + 10y - 20$, $f_y = 10x - 14y + 240$.
5. $f_x = 0 \Rightarrow 10y = 10x + 20 \Rightarrow y = x + 2$.
6. Thay vào $f_y = 0$: $10x - 14(x + 2) + 240 = 0 \Rightarrow 10x - 14x - 28 + 240 = 0 \Rightarrow -4x + 212 = 0 \Rightarrow x = 53$.
7. $y = 53 + 2 = 55$. Điểm tới hạn duy nhất $(53, 55)$.

*Bước 3, kiểm tra cực đại.*

8. $f_{xx} = -10$, $f_{yy} = -14$, $f_{xy} = 10$.
9. $D = (-10)(-14) - 10^2 = 140 - 100 = 40 \gt 0$ và $f_{xx} = -10 \lt 0$: **cực đại tương đối** tại $(53, 55)$.
10. Bổ sung (slide không tính): bán $70 - 265 + 220 = 25$ hộp nội địa và $80 + 318 - 385 = 13$ hộp nhập khẩu; lợi nhuận $25\cdot 23 + 13\cdot 15 = 575 + 195 = 770$ cents, tức 7,70 USD mỗi ngày.

![Ví dụ 4: đường mức lợi nhuận](../hinh/b11-vd4-loi-nhuan.png)

*Nhìn vào đâu: mỗi elip là tập các cặp giá cho cùng một mức lợi nhuận. Đi vào trong, lợi nhuận tăng (500, 650, 730, 760). Ngôi sao $(53, 55)$ ở tâm là đỉnh, lợi nhuận 770 cents.*

::: chu_y
Slide bài giảng ghi kết luận "đặt giá bán 53 USD mỗi hộp loại nội địa và 53 USD mỗi hộp loại nhập khẩu". Đây là lỗi in: đơn vị là **cents** và giá loại nhập khẩu là **55** (vì $y = x + 2$). Kết luận "cực đại tại $(53, 55)$" của slide không đổi.
:::

**Lỗi dễ mắc:** quên trừ chi phí (nhân số hộp với giá bán là doanh thu, chưa phải lợi nhuận); sai dấu khi khai triển $(-5x)(-30) = +150x$; đọc hằng số $-5300$ nhầm.
:::
::::

:::: cau Câu 96 · Ví dụ 5, Bài 11 · 📖 Ví dụ bài giảng
Giám đốc kinh doanh của một công ty xác định được ba điểm phục vụ khách hàng quan trọng nhất của công ty đặt tại các điểm $A$, $B$ và $C$ với các toạ độ tương ứng là $(1, 5)$, $(0, 0)$ và $(8, 0)$ theo đơn vị đo trên mỗi trục là mile. Công ty nên đặt kho hàng tại điểm $W$ có toạ độ $(x, y)$ là bao nhiêu để tối thiểu hoá tổng bình phương các khoảng cách từ $W$ đến các điểm $A$, $B$ và $C$?

::: giai
**Kết quả:** đặt kho hàng tại $W\left(3, \dfrac{5}{3}\right)$.

**Cách giải từng bước:**

*Bước 1, lập hàm.* Bình phương khoảng cách từ $W(x, y)$ đến $(a, b)$ là $(x - a)^2 + (y - b)^2$.

$$
f(x, y) = \left[(x - 1)^2 + (y - 5)^2\right] + \left[x^2 + y^2\right] + \left[(x - 8)^2 + y^2\right]
$$

1. $(x - 1)^2 + (y - 5)^2 = x^2 - 2x + 1 + y^2 - 10y + 25$.
2. $(x - 8)^2 + y^2 = x^2 - 16x + 64 + y^2$.
3. Cộng cả ba: $x^2$ xuất hiện 3 lần, $y^2$ xuất hiện 3 lần; $x$: $-2x - 16x = -18x$; $y$: $-10y$; hằng số $1 + 25 + 64 = 90$.

$$
f(x, y) = 3x^2 + 3y^2 - 18x - 10y + 90
$$

*Bước 2, điểm tới hạn.*

4. $f_x = 6x - 18 = 0 \Rightarrow x = 3$.
5. $f_y = 6y - 10 = 0 \Rightarrow y = \dfrac{10}{6} = \dfrac{5}{3}$.

*Bước 3, kiểm tra cực tiểu.*

6. $f_{xx} = 6$, $f_{yy} = 6$, $f_{xy} = 0$, $D = 36 \gt 0$, $f_{xx} = 6 \gt 0$: **cực tiểu** tại $\left(3, \dfrac{5}{3}\right)$.
7. Bổ sung: $W$ chính là trọng tâm tam giác $ABC$: $\left(\dfrac{1 + 0 + 8}{3}, \dfrac{5 + 0 + 0}{3}\right) = \left(3, \dfrac{5}{3}\right)$. Tổng bình phương nhỏ nhất $f\left(3, \dfrac{5}{3}\right) = \dfrac{164}{3} \approx 54.67$ mile vuông.

![Ví dụ 5: vị trí kho hàng W](../hinh/b11-vd5-kho-hang.png)

*Nhìn vào đâu: ba ô vuông xanh là ba điểm khách hàng. Các vòng tròn là đường mức của tổng bình phương khoảng cách, nhỏ dần về tâm. Ngôi sao đỏ $W$ ở tâm các vòng tròn là vị trí tốt nhất.*

**Lỗi dễ mắc:** dùng khoảng cách có căn thay vì bình phương khoảng cách; quên $y^2$ của điểm $C(8, 0)$ (khai triển ra $2y^2$ thay vì $3y^2$).
:::
::::

:::: cau Câu 203 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Trong một thí nghiệm về quá trình học tập, một người tham gia dành $x$ giờ để học lý thuyết và $y$ giờ để làm bài luyện tập mỗi tuần. Khi đó, số điểm đạt được là:

$$
S = -x^2 + xy + 10x - y^2 + y + 15
$$

Thời gian học lý thuyết và làm bài luyện tập tối ưu để người tham gia đạt được điểm cao nhất là phương án nào dưới đây?

::: pa
- A. $x = 15,\ y = 10$
- B. $x = 7,\ y = 4$
- C. $x = 4,\ y = 7$
- D. $x = 5,\ y = 7$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**
1. $S_x = -2x + y + 10$, $S_y = x - 2y + 1$.
2. Từ $S_y = 0$: $x = 2y - 1$.
3. Thay vào $S_x = 0$: $-2(2y - 1) + y + 10 = 0 \Rightarrow -4y + 2 + y + 10 = 0 \Rightarrow -3y + 12 = 0 \Rightarrow y = 4$.
4. $x = 2\cdot 4 - 1 = 7$.
5. $S_{xx} = -2$, $S_{yy} = -2$, $S_{xy} = 1$; $D = (-2)(-2) - 1^2 = 3 \gt 0$, $S_{xx} \lt 0$: **cực đại**. Điểm cao nhất $S(7, 4) = -49 + 28 + 70 - 16 + 4 + 15 = 52$.

**Vì sao các phương án khác sai:** thay vào $S_x = -2x + y + 10$:
- A. $(15, 10)$: $-30 + 10 + 10 = -10 \ne 0$.
- C. $(4, 7)$: $-8 + 7 + 10 = 9 \ne 0$. Đây là đáp án đúng bị đảo thứ tự $x$, $y$.
- D. $(5, 7)$: $-10 + 7 + 10 = 7 \ne 0$.

![Câu 203 và 205: đường mức](../hinh/b11-cau203-205.png)

*Nhìn vào đâu: hình trái là đường mức điểm số $S$ (Câu 203), ngôi sao $(7, 4)$ là đỉnh với $S = 52$; các dấu × là các phương án sai, đều nằm ở vòng ngoài (điểm thấp hơn). Hình phải dành cho Câu 205.*

**Lỗi dễ mắc:** đảo $x$ và $y$ khi ghi đáp án; sai dấu khi khai triển $-2(2y - 1) = -4y + 2$.
:::
::::

:::: cau Câu 205 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Chi phí sản xuất $x$ trăm đơn vị hàng hóa A và $y$ trăm đơn vị hàng hóa B của một công ty là $C(x, y) = x^2 + 2xy + y^2$ trăm đô-la. Giá bán hàng hóa A là $p = 100 - 2x$ đô-la và giá bán hàng hóa B là $q = 80 - y$ đô-la. Mức sản lượng mang lại lợi nhuận tối đa cho công ty là:

::: pa
- A. $x = 16,\ y = 10.$
- B. $x = 10,\ y = 16.$
- C. $x = 12,\ y = 14.$
- D. $x = 14,\ y = 16$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**
1. Doanh thu = giá $\times$ lượng. Hàng A: $x(100 - 2x) = 100x - 2x^2$. Hàng B: $y(80 - y) = 80y - y^2$.
2. Lợi nhuận = Doanh thu $-$ Chi phí (lập theo cách của đáp án hệ thống, coi các đơn vị cùng thang):

$$
\pi(x, y) = 100x - 2x^2 + 80y - y^2 - (x^2 + 2xy + y^2) = 100x + 80y - 3x^2 - 2xy - 2y^2
$$

3. $\pi_x = 100 - 6x - 2y = 0 \Rightarrow 3x + y = 50$.
4. $\pi_y = 80 - 2x - 4y = 0 \Rightarrow x + 2y = 40$.
5. Từ phương trình đầu: $y = 50 - 3x$. Thay vào: $x + 2(50 - 3x) = 40 \Rightarrow x + 100 - 6x = 40 \Rightarrow -5x = -60 \Rightarrow x = 12$.
6. $y = 50 - 3\cdot 12 = 50 - 36 = 14$.
7. $\pi_{xx} = -6$, $\pi_{yy} = -4$, $\pi_{xy} = -2$; $D = (-6)(-4) - (-2)^2 = 24 - 4 = 20 \gt 0$, $\pi_{xx} \lt 0$: **cực đại**.

**Vì sao các phương án khác sai:** thay vào $\pi_x = 100 - 6x - 2y$:
- A. $(16, 10)$: $100 - 96 - 20 = -16 \ne 0$.
- B. $(10, 16)$: $100 - 60 - 32 = 8 \ne 0$.
- D. $(14, 16)$: $100 - 84 - 32 = -16 \ne 0$.

*Hình: xem hình ở Câu 203 (bên phải): ngôi sao $(12, 14)$ ở tâm các elip lợi nhuận, các dấu × là phương án sai.*

**Lỗi dễ mắc:** quên đổi dấu khi trừ cả biểu thức chi phí ($-(x^2 + 2xy + y^2) = -x^2 - 2xy - y^2$); dùng giá $p$ làm doanh thu mà quên nhân với lượng $x$.
:::
::::

### Lỗi hay gặp

- Lập sai hàm mục tiêu: lợi nhuận hai mặt hàng là (doanh thu hàng A $+$ doanh thu hàng B) $-$ tổng chi phí, đổi dấu cả ngoặc chi phí.
- Giải $f_x = 0$, $f_y = 0$ riêng lẻ, bỏ số hạng $xy$: phải giải hệ.
- Không kiểm tra $D \gt 0$, $f_{xx} \lt 0$ để chắc điểm tìm được là cực đại; nhầm đơn vị (cents, trăm đơn vị).

::: luyen Luyện thêm dạng 11.2 (bài biên soạn)
**Câu L-11.2.1.** Một người học dành $x$ giờ học lý thuyết và $y$ giờ làm bài tập mỗi tuần, đạt điểm $S = -x^2 + xy - y^2 + 8x + 2y$. Để điểm cao nhất, cần:

- A. $x = 6$, $y = 4$
- B. $x = 4$, $y = 6$
- C. $x = 4$, $y = 1$
- D. $x = 8$, $y = 2$

**Đáp án:** A.

1. $S_x = -2x + y + 8 = 0$; $S_y = x - 2y + 2 = 0 \Rightarrow x = 2y - 2$.
2. Thay: $-2(2y - 2) + y + 8 = 0 \Rightarrow -4y + 4 + y + 8 = 0 \Rightarrow -3y = -12 \Rightarrow y = 4$; $x = 8 - 2 = 6$.
3. $D = (-2)(-2) - 1^2 = 3 \gt 0$, $S_{xx} = -2 \lt 0$: cực đại, $S(6, 4) = 28$ điểm.

Nhiễu: B đảo $x$ và $y$; C giải riêng từng phương trình bỏ số hạng $xy$; D lấy luôn hệ số bậc nhất.
:::

## Dạng 11.3. Cực trị tuyệt đối trên miền đóng và bị chặn

::: kien_thuc
**Miền đóng, bị chặn** (bài giảng): miền $R$ **chứa cả biên** của nó (ví dụ tam giác tính cả ba cạnh) và **nằm gọn trong một hình tròn bán kính hữu hạn** (không kéo dài ra vô tận).

**Tính chất giá trị cực biên:** nếu $f$ liên tục trên miền đóng, bị chặn $R$ thì $f$ **luôn có** giá trị lớn nhất (cực đại tuyệt đối) và giá trị nhỏ nhất (cực tiểu tuyệt đối) trên $R$. Các giá trị này đạt được hoặc **trên biên**, hoặc **tại điểm tới hạn bên trong** $R$.

Khác với cực trị tương đối: ở đây **không cần $D$**, chỉ việc liệt kê các điểm ứng viên, tính $f$ tại từng điểm và so sánh.

Giống với hàm một biến trên đoạn $[a; b]$: ta so giá trị tại điểm có đạo hàm bằng 0 và tại hai đầu mút.
:::

::: cong_thuc
Quy trình 3 bước tìm cực trị tuyệt đối của $f$ trên miền đóng, bị chặn $R$:

1. Tìm các điểm tới hạn ($f_x = 0$, $f_y = 0$) **nằm trong $R$** (điểm nằm ngoài thì bỏ).
2. Trên **từng đoạn biên**: viết phương trình đoạn, thay vào $f$ được **hàm một biến**; lấy điểm đạo hàm bằng 0 nằm trong đoạn **và hai đầu mút**.
3. Tính $f$ tại mọi điểm ở bước 1 và 2.

$$
\text{Cực đại tuyệt đối} = \text{giá trị lớn nhất}, \qquad \text{Cực tiểu tuyệt đối} = \text{giá trị nhỏ nhất}
$$

Phương trình đường thẳng qua $(x_1, 0)$ và $(0, y_1)$: $\dfrac{x}{x_1} + \dfrac{y}{y_1} = 1$.
:::

::: nhan_dien
- Từ khóa: "cực đại và cực tiểu tuyệt đối", "trên miền", "hình tam giác có các đỉnh", "miền đóng".
- Các bước: điểm tới hạn trong miền → từng cạnh (hàm một biến, đạo hàm bằng 0, đầu mút) → lập bảng giá trị → chọn lớn nhất, nhỏ nhất.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 11.3 (1 câu)

:::: cau Câu 97 · Ví dụ 6, Bài 11 · 📖 Ví dụ bài giảng
Tìm cực đại và cực tiểu tuyệt đối của hàm $f(x, y) = 4xy - x^2 - 4y + 9$ trên miền hình tam giác $R$ có các đỉnh $A(0, 0)$, $B(8, 0)$ và $C(0, 16)$.

::: giai
**Kết quả:** cực đại tuyệt đối bằng **89 tại $(4, 8)$**; cực tiểu tuyệt đối bằng **$-55$ tại $(8, 0)$ và $(0, 16)$**.

**Cách giải từng bước:**

*Bước 1, điểm tới hạn trong $R$.*
1. $f_x = 4y - 2x$, $f_y = 4x - 4$.
2. $4x - 4 = 0 \Rightarrow x = 1$. Thay vào $4y - 2x = 0$: $4y = 2 \Rightarrow y = \dfrac{1}{2}$.
3. Điểm $\left(1, \dfrac{1}{2}\right)$ nằm trong tam giác (vì $x \ge 0$, $y \ge 0$ và $y = \dfrac{1}{2} \le -2\cdot 1 + 16 = 14$). Giữ lại.

*Bước 2, biên gồm ba cạnh.*

4. **Cạnh $AB$**: $y = 0$, $0 \le x \le 8$. $u(x) = f(x, 0) = -x^2 + 9$; $u'(x) = -2x = 0$ tại $x = 0$ (là đầu mút). Ứng viên: $(0, 0)$, $(8, 0)$.
5. **Cạnh $AC$**: $x = 0$, $0 \le y \le 16$. $v(y) = f(0, y) = -4y + 9$; $v'(y) = -4 \ne 0$. Ứng viên chỉ là hai đầu mút $(0, 0)$, $(0, 16)$.
6. **Cạnh $BC$**: đường qua $(8, 0)$ và $(0, 16)$: $\dfrac{x}{8} + \dfrac{y}{16} = 1 \Rightarrow y = 16 - 2x$, với $0 \le x \le 8$. Thay vào $f$:

$$
\begin{aligned}
w(x) &= 4x(16 - 2x) - x^2 - 4(16 - 2x) + 9 \\
&= 64x - 8x^2 - x^2 - 64 + 8x + 9 \\
&= -9x^2 + 72x - 55
\end{aligned}
$$

7. $w'(x) = -18x + 72 = 0 \Rightarrow x = 4 \Rightarrow y = 16 - 8 = 8$. Ứng viên: $(4, 8)$ cùng hai đầu mút $(8, 0)$, $(0, 16)$.

*Bước 3, bảng giá trị.*

| Điểm | Phép tính | $f$ |
|---|---|---|
| $\left(1, \frac{1}{2}\right)$ | $4\cdot 1\cdot\frac{1}{2} - 1 - 2 + 9$ | $8$ |
| $(0, 0)$ | $0 - 0 - 0 + 9$ | $9$ |
| $(8, 0)$ | $0 - 64 - 0 + 9$ | $-55$ |
| $(0, 16)$ | $0 - 0 - 64 + 9$ | $-55$ |
| $(4, 8)$ | $128 - 16 - 32 + 9$ | $89$ |

8. Lớn nhất là 89 tại $(4, 8)$; nhỏ nhất là $-55$ tại $(8, 0)$ và $(0, 16)$. Cả hai đều nằm trên biên; điểm tới hạn bên trong chỉ cho giá trị 8.

![Ví dụ 6: miền tam giác và các điểm ứng viên](../hinh/b11-vd6-mien-tam-giac.png)

*Nhìn vào đâu: màu càng xanh $f$ càng lớn, càng đỏ $f$ càng nhỏ. Vùng xanh đậm nhất chạm cạnh huyền tại $(4, 8)$; hai góc đỏ là $(8, 0)$ và $(0, 16)$. Điểm tới hạn $\left(1, \frac{1}{2}\right)$ nằm ở vùng vàng nhạt, giá trị trung bình.*

::: chu_y
Slide bài giảng ghi trên cạnh $BC$ "cực trị chỉ có thể xảy ra tại $(4, 8)$, $(0, 0)$ và $(8, 0)$". Đây là lỗi in: đầu mút của $BC$ là $(8, 0)$ và $(0, 16)$. Kết luận không đổi vì $(0, 16)$ đã có từ cạnh $AC$.
:::

**Lỗi dễ mắc:** chỉ lấy điểm có đạo hàm bằng 0 mà quên đầu mút; viết sai phương trình cạnh $BC$; dùng $D$ để kết luận cực trị tuyệt đối (không cần, chỉ so giá trị).
:::
::::

### Lỗi hay gặp

- Chỉ xét điểm tới hạn bên trong mà quên biên: cực trị tuyệt đối thường nằm ở đỉnh hoặc trên cạnh của miền.
- Giữ điểm tới hạn nằm ngoài miền.
- Trên mỗi cạnh, thay phương trình cạnh vào $f$ để được hàm một biến rồi tìm cực trị trên đoạn; cuối cùng so sánh **giá trị $f$** của mọi điểm ứng viên.

::: luyen Luyện thêm dạng 11.3 (bài biên soạn)
**Câu L-11.3.1.** Giá trị lớn nhất (cực đại tuyệt đối) của $f(x, y) = x^2 + y^2 - 2x - 2y$ trên hình vuông $0 \le x \le 3$, $0 \le y \le 3$ là:

- A. $-2$
- B. $3$
- C. $0$
- D. $6$

**Đáp án:** D.

1. Bên trong: $f_x = 2x - 2 = 0$, $f_y = 2y - 2 = 0 \Rightarrow (1, 1)$, $f(1, 1) = -2$.
2. Trên biên: ví dụ cạnh $y = 0$ cho $g(x) = x^2 - 2x$, nhỏ nhất $-1$ tại $x = 1$; tương tự các cạnh khác. Các đỉnh: $f(0, 0) = 0$, $f(3, 0) = 3$, $f(0, 3) = 3$, $f(3, 3) = 9 + 9 - 6 - 6 = 6$.
3. So sánh mọi giá trị: lớn nhất là $6$ tại $(3, 3)$ (nhỏ nhất là $-2$ tại $(1, 1)$).

Nhiễu: A là giá trị nhỏ nhất (tại điểm tới hạn bên trong); B và C là giá trị tại các đỉnh khác, chưa phải lớn nhất.
:::
