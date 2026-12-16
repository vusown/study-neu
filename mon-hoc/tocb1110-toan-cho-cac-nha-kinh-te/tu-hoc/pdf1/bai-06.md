# Bài 6 — Phép toán tích phân (Phần 1)

::: bang Bài này trong bộ tài liệu
Bài 6 mở đầu nhóm kiến thức **Tích phân và ứng dụng** (Bài 6, 7, 8, 9). Bài giảng gốc của TS. Đoàn Trọng Tuyến gồm: nguyên hàm và tích phân bất định, các quy tắc tính, phương pháp đổi biến, tích phân xác định và định lý cơ bản của giải tích, diện tích dưới đường cong, thay đổi ròng. Đây là bài có **nhiều câu nhất** trong ngân hàng (53 câu) và mọi bài tích phân phía sau đều dùng lại kỹ năng của bài này.

| Dạng trong tài liệu | Chủ đề ngân hàng | Số câu | Câu số | Đề mẫu | Đề thật |
|---|---|---|---|---|---|
| 6.1. Nguyên hàm, tích phân bất định | 6.1 | 6 | 44, 45, 151, 188, 211, 262 | Đề mẫu 1 (câu 262) | |
| 6.2. Tìm hàm tổng từ hàm cận biên | 6.2 | 6 | 46, 49, 152, 156, 224, 250 | Đề mẫu 2 (câu 250) | |
| 6.3. Phương pháp đổi biến | 6.3 | 11 | 47, 48, 153, 154, 185, 195, 201, 222, 225, 268, 278 | Đề mẫu 3 (câu 268) | |
| 6.4.a. Tính tích phân xác định bằng định lý cơ bản | 6.4 | 6 | 52, 54, 155, 212, 303, 313 | | 29/11/2026: mã 26723 câu 8, mã 26724 câu 8 |
| 6.4.b. Diện tích dưới đường cong | 6.4 | 8 | 50, 51, 157, 162, 223, 226, 254, 282 | Đề mẫu 3 (câu 254) | |
| 6.4.c. Tính chất của tích phân xác định | 6.4 | 6 | 53, 158, 202, 240, 281, 288 | Đề mẫu 1 (câu 240) | |
| 6.4.d. Câu nâng cao: trị tuyệt đối, cận là biến | 6.4 | 2 | 214, 275 | | |
| 6.5. Thay đổi ròng | 6.5 | 8 | 55, 56, 159, 160, 170, 206, 248, 293 | Đề mẫu 2 (câu 248) | |

Tổng: 53 câu, 8 dạng. Đề thật 29/11/2026 cả hai mã đều có câu 8 là dạng 6.4.a (tìm cận $a$ của tích phân).
:::

**Kiến thức nền cần ôn trước khi học bài này** (xem Bài 0): lũy thừa và căn, phân số, đạo hàm của $x^n$, $e^{kx}$, $\ln x$. Nhắc nhanh những gì dùng nhiều nhất:

- Căn viết thành lũy thừa: $\sqrt{x} = x^{1/2}$, $\sqrt[3]{x^2} = x^{2/3}$, $\dfrac{1}{x^2} = x^{-2}$, $\dfrac{1}{\sqrt{x}} = x^{-1/2}$.
- Nhân hai lũy thừa cùng cơ số thì cộng số mũ: $x \cdot \sqrt{x} = x^{1} \cdot x^{1/2} = x^{3/2}$.
- Đạo hàm: $(x^n)' = n x^{n-1}$, $(e^{kx})' = k e^{kx}$, $(\ln x)' = \dfrac{1}{x}$, đạo hàm của hằng số bằng $0$.

## Dạng 6.1. Nguyên hàm và tích phân bất định

::: kien_thuc
**Nguyên hàm là phép ngược của đạo hàm.** Đạo hàm trả lời câu hỏi "biết hàm, tìm tốc độ thay đổi". Nguyên hàm trả lời câu hỏi ngược lại: "biết tốc độ thay đổi, tìm lại hàm ban đầu".

Ví dụ số nhỏ: đạo hàm của $x^2$ là $2x$. Vậy "hàm nào có đạo hàm bằng $2x$?" Trả lời: $x^2$. Ta nói $x^2$ là **một nguyên hàm** của $2x$.

Nhưng $x^2 + 5$ cũng có đạo hàm bằng $2x$ (vì đạo hàm của $5$ bằng $0$), $x^2 - 7$ cũng vậy. Nên một hàm có **vô số nguyên hàm**, chúng chỉ khác nhau một hằng số. Ta gom tất cả lại và viết

$$
\int 2x\,dx = x^2 + C .
$$

Đọc là "tích phân bất định của $2x$ theo $x$ bằng $x^2$ cộng $C$". Các thành phần (đúng tên trong bài giảng):

- $\int$: dấu tích phân;
- $2x$: **hàm lấy tích phân** (hàm đứng sau dấu tích phân);
- $dx$: cho biết **biến lấy tích phân** là $x$;
- $C$: **hằng số tích phân**, một số bất kỳ.

**Cách kiểm tra một nguyên hàm:** lấy đạo hàm kết quả. Nếu ra đúng hàm lấy tích phân thì đúng. Đây là "chìa khóa vạn năng" để loại phương án trong câu trắc nghiệm.

Về hình ảnh: các đường $y = x^3 + C$ là các bản sao của nhau, xê dịch lên xuống. Tại cùng một vị trí $x$, mọi đường đều có cùng độ dốc (cùng đạo hàm $3x^2$).
:::

![Họ nguyên hàm của 3x bình phương](../hinh/b06-ho-nguyen-ham.png)

*Nhìn vào đâu: ba đường cong là ba nguyên hàm khác nhau của cùng hàm $f(x) = 3x^2$. Tại $x = 1$ ba tiếp tuyến nét đứt song song với nhau (cùng độ dốc $3$). Vì vậy kết quả tích phân bất định luôn phải có "$+ C$".*

::: cong_thuc
**Định nghĩa:** $F$ là nguyên hàm của $f$ khi $F'(x) = f(x)$ với mọi $x$. Khi đó

$$
\int f(x)\,dx = F(x) + C .
$$

**Sáu quy tắc tính tích phân bất định** (bài giảng):

$$
\int k\,dx = kx + C \qquad (k \text{ là hằng số})
$$

$$
\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \qquad (n \ne -1)
$$

$$
\int \frac{1}{x}\,dx = \ln \lvert x \rvert + C \qquad (x \ne 0)
$$

$$
\int e^{kx}\,dx = \frac{e^{kx}}{k} + C \qquad (k \ne 0)
$$

$$
\int k f(x)\,dx = k \int f(x)\,dx, \qquad \int \left[f(x) \pm g(x)\right] dx = \int f(x)\,dx \pm \int g(x)\,dx
$$

Ý nghĩa và khi nào dùng:

- Quy tắc lũy thừa: **cộng 1 vào số mũ, rồi chia cho số mũ mới**. Ví dụ $\int x^3\,dx = \dfrac{x^4}{4} + C$. Không dùng khi $n = -1$ (vì sẽ chia cho $0$); khi đó dùng quy tắc logarit.
- Quy tắc mũ: $e^{kx}$ giữ nguyên, **chia cho $k$** (không nhân $k$; nhân $k$ là đạo hàm). Ví dụ $\int e^{-3x}\,dx = \dfrac{e^{-3x}}{-3} + C = -\dfrac{1}{3}e^{-3x} + C$.
- Hằng số nhân đứng ngoài được, tổng và hiệu tách được từng hạng tử.
- **Không có** quy tắc cho tích và thương: $\int \dfrac{x^3 + 2x - 7}{x}\,dx$ phải chia từng hạng tử cho $x$ trước rồi mới lấy tích phân.
:::

::: nhan_dien
- **Từ khóa:** "nguyên hàm", "tích phân bất định", dấu $\int$ không có cận, "chứng tỏ $F$ là một nguyên hàm của $f$", "biết $F(0) = \ldots$, tính $F(1)$".
- **Đề yêu cầu:** tìm biểu thức $F(x) + C$; hoặc kiểm tra một hàm có là nguyên hàm; hoặc tìm $F$ thỏa một điều kiện rồi tính giá trị.
- **Phương pháp:** đổi mọi căn, phân thức thành lũy thừa; tách tổng; áp dụng 6 quy tắc; kiểm tra bằng đạo hàm.
- **Các bước:**
  1. Viết lại hàm lấy tích phân thành tổng các hạng tử dạng $k x^n$, $\dfrac{k}{x}$, $k e^{mx}$ (chia tử cho mẫu đơn thức, đổi căn thành lũy thừa, chia đa thức nếu mẫu là $x - a$).
  2. Lấy tích phân từng hạng tử theo đúng quy tắc.
  3. Cộng lại, thêm $+ C$.
  4. Nếu đề cho điều kiện như $F(0) = 1$: thay vào để tìm $C$, rồi tính giá trị cần tìm.
  5. Trắc nghiệm: có thể lấy đạo hàm từng phương án, phương án nào ra đúng hàm ban đầu thì chọn.
:::

::: vi_du
**Ví dụ 1 (rất dễ).** Tính $\int (6x^2 - 4x + 3)\,dx$.

- $\int 6x^2\,dx = 6 \cdot \dfrac{x^3}{3} = 2x^3$.
- $\int 4x\,dx = 4 \cdot \dfrac{x^2}{2} = 2x^2$.
- $\int 3\,dx = 3x$.
- Kết quả: $2x^3 - 2x^2 + 3x + C$.
- Kiểm tra: $(2x^3 - 2x^2 + 3x)' = 6x^2 - 4x + 3$. Đúng.

**Ví dụ 2 (có căn).** Tính $\int \dfrac{1}{\sqrt{x}}\,dx$.

- Đổi: $\dfrac{1}{\sqrt{x}} = x^{-1/2}$, nên $n = -\dfrac{1}{2}$.
- Số mũ mới: $n + 1 = -\dfrac{1}{2} + 1 = \dfrac{1}{2}$.
- $\int x^{-1/2}\,dx = \dfrac{x^{1/2}}{1/2} + C = 2x^{1/2} + C = 2\sqrt{x} + C$.

**Ví dụ 3 (có điều kiện).** Tìm $F(x)$ là nguyên hàm của $f(x) = 2x$ thỏa $F(1) = 4$.

- $F(x) = x^2 + C$.
- Thay $x = 1$: $F(1) = 1 + C = 4 \Rightarrow C = 4 - 1 \Rightarrow C = 3$.
- Vậy $F(x) = x^2 + 3$.

(tài liệu biên soạn)
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 6.1 (6 câu)

:::: cau Câu 44 · Ví dụ 1, Bài 6 · 📖 Ví dụ bài giảng
Chứng tỏ rằng:

- a) hàm $F(x) = \dfrac{x^3}{3} + \dfrac{x^2}{2} + x + 2025$ là một nguyên hàm của hàm $f(x) = x^2 + x + 1$
- b) nếu $F(x)$ là một nguyên hàm của $f(x)$ thì $F(x) + C$ cũng là một nguyên hàm của $f(x)$, với $C$ là một hằng số nào đó.

::: giai
**Kết quả:** a) $F'(x) = x^2 + x + 1 = f(x)$ nên $F$ là nguyên hàm của $f$. b) $(F(x) + C)' = f(x)$.

**Cách giải từng bước:**

a) Muốn chứng tỏ $F$ là nguyên hàm của $f$, ta tính $F'(x)$ và so với $f(x)$.

1. Đạo hàm từng hạng tử bằng công thức $(x^n)' = n x^{n-1}$:
   - $\left(\dfrac{x^3}{3}\right)' = \dfrac{3x^2}{3} = x^2$;
   - $\left(\dfrac{x^2}{2}\right)' = \dfrac{2x}{2} = x$;
   - $(x)' = 1$;
   - $(2025)' = 0$ (đạo hàm của hằng số bằng $0$).
2. Cộng lại: $F'(x) = x^2 + x + 1 + 0 = x^2 + x + 1$.
3. So sánh: $F'(x) = f(x)$ với mọi $x$. Vậy $F(x)$ là một nguyên hàm của $f(x)$.

b)

1. Vì $F$ là nguyên hàm của $f$ nên $F'(x) = f(x)$.
2. Đạo hàm của tổng bằng tổng các đạo hàm, đạo hàm của hằng số $C$ bằng $0$: $(F(x) + C)' = F'(x) + 0 = f(x)$.
3. Vậy $F(x) + C$ cũng là một nguyên hàm của $f(x)$. Nhờ đó số $2025$ ở ý a) có thể thay bằng số bất kỳ.

**Lỗi dễ mắc:** nghĩ rằng số $2025$ làm $F$ "không còn là nguyên hàm"; lấy tích phân $f$ rồi so sánh mà quên $+ C$ nên tưởng hai kết quả khác nhau.
:::
::::

:::: cau Câu 45 · Ví dụ 2, Bài 6 · 📖 Ví dụ bài giảng
Tính các tích phân sau:

- a) $\int x^{15}\,dx$
- b) $\int \dfrac{2}{3x\sqrt{x}}\,dx$
- c) $\int e^{-5x}\,dx$
- d) $\int (2x^5 + 8x^3 - 3x^2 + 5)\,dx$
- e) $\int \left(\dfrac{x^3 + 2x - 7}{x}\right) dx$
- f) $\int (3e^{-5t} + \sqrt{t})\,dt$

::: giai
**Kết quả:**

- a) $\dfrac{x^{16}}{16} + C$
- b) $-\dfrac{4}{3}x^{-1/2} + C$
- c) $\dfrac{e^{-5x}}{-5} + C$
- d) $\dfrac{x^6}{3} + 2x^4 - x^3 + 5x + C$
- e) $\dfrac{x^3}{3} + 2x - 7\ln \lvert x \rvert + C$
- f) $-\dfrac{3}{5}e^{-5t} + \dfrac{2}{3}t^{3/2} + C$

**Cách giải từng bước:**

a) Quy tắc lũy thừa với $n = 15$: số mũ mới $15 + 1 = 16$, chia cho $16$:

$$
\int x^{15}\,dx = \frac{x^{16}}{16} + C .
$$

b)

1. Đổi về lũy thừa: $x\sqrt{x} = x^{1} \cdot x^{1/2} = x^{1 + 1/2} = x^{3/2}$.
2. Do đó $\dfrac{2}{3x\sqrt{x}} = \dfrac{2}{3} \cdot \dfrac{1}{x^{3/2}} = \dfrac{2}{3}x^{-3/2}$.
3. Số mũ $n = -\dfrac{3}{2}$, số mũ mới $n + 1 = -\dfrac{3}{2} + 1 = -\dfrac{1}{2}$.
4. Tính:

$$
\int \frac{2}{3}x^{-3/2}\,dx = \frac{2}{3} \cdot \frac{x^{-1/2}}{-1/2} + C = \frac{2}{3} \cdot (-2) \cdot x^{-1/2} + C = -\frac{4}{3}x^{-1/2} + C .
$$

   (Chia cho $-\dfrac{1}{2}$ cũng là nhân với $-2$.) Có thể viết $-\dfrac{4}{3\sqrt{x}} + C$.

c) Quy tắc mũ với $k = -5$: giữ $e^{-5x}$, chia cho $-5$:

$$
\int e^{-5x}\,dx = \frac{e^{-5x}}{-5} + C = -\frac{1}{5}e^{-5x} + C .
$$

d) Tách từng hạng tử:

- $\int 2x^5\,dx = 2 \cdot \dfrac{x^6}{6} = \dfrac{x^6}{3}$;
- $\int 8x^3\,dx = 8 \cdot \dfrac{x^4}{4} = 2x^4$;
- $\int 3x^2\,dx = 3 \cdot \dfrac{x^3}{3} = x^3$;
- $\int 5\,dx = 5x$.

Cộng (giữ đúng dấu trừ trước $3x^2$): $\dfrac{x^6}{3} + 2x^4 - x^3 + 5x + C$.

e)

1. Chia từng hạng tử của tử cho $x$: $\dfrac{x^3}{x} = x^2$, $\dfrac{2x}{x} = 2$, $\dfrac{7}{x}$ giữ nguyên. Vậy $\dfrac{x^3 + 2x - 7}{x} = x^2 + 2 - \dfrac{7}{x}$.
2. Tích phân từng hạng tử: $\int x^2\,dx = \dfrac{x^3}{3}$; $\int 2\,dx = 2x$; $\int \dfrac{7}{x}\,dx = 7\ln \lvert x \rvert$ (quy tắc logarit).
3. Kết quả: $\dfrac{x^3}{3} + 2x - 7\ln \lvert x \rvert + C$.

f)

1. $\int 3e^{-5t}\,dt = 3 \cdot \dfrac{e^{-5t}}{-5} = -\dfrac{3}{5}e^{-5t}$.
2. $\sqrt{t} = t^{1/2}$, số mũ mới $\dfrac{1}{2} + 1 = \dfrac{3}{2}$: $\int t^{1/2}\,dt = \dfrac{t^{3/2}}{3/2} = \dfrac{2}{3}t^{3/2}$.
3. Kết quả: $-\dfrac{3}{5}e^{-5t} + \dfrac{2}{3}t^{3/2} + C$.

**Lỗi dễ mắc:** b) trừ 1 vào số mũ (ra $-\dfrac{5}{2}$, đó là đạo hàm) hoặc quên chia cho $-\dfrac{1}{2}$; c) viết $-5e^{-5x}$ (nhân $k$ là đạo hàm, không phải tích phân); e) lấy tích phân tử chia tích phân mẫu, hoặc dùng quy tắc lũy thừa cho $x^{-1}$ (chia cho $0$); quên $+ C$.
:::
::::

:::: cau Câu 151 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Cho $F(x)$ là một nguyên hàm của hàm số $f(x) = 2e^{-3x} + \sqrt[3]{x^2}$. Biết $F(0) = 1$. Giá trị $F(1)$ là:

::: pa
- A. $-\dfrac{2}{3e^3} + \dfrac{34}{15}$
- B. $-\dfrac{2}{3e^3} + \dfrac{3}{5}$
- C. $-6e^3 + \dfrac{34}{15}$
- D. $-6e^3 + \dfrac{3}{5}$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Đổi căn thành lũy thừa: $\sqrt[3]{x^2} = x^{2/3}$ (căn bậc ba của $x^2$: số mũ $2$ chia cho bậc căn $3$). Vậy $f(x) = 2e^{-3x} + x^{2/3}$.
2. Nguyên hàm từng hạng tử:
   - $\int 2e^{-3x}\,dx = 2 \cdot \dfrac{e^{-3x}}{-3} = -\dfrac{2}{3}e^{-3x}$;
   - $\int x^{2/3}\,dx = \dfrac{x^{2/3 + 1}}{2/3 + 1} = \dfrac{x^{5/3}}{5/3} = \dfrac{3}{5}x^{5/3}$.
3. Vậy $F(x) = -\dfrac{2}{3}e^{-3x} + \dfrac{3}{5}x^{5/3} + C$.
4. Dùng $F(0) = 1$. Tại $x = 0$: $e^{0} = 1$ và $0^{5/3} = 0$, nên

$$
F(0) = -\frac{2}{3} \cdot 1 + 0 + C = 1 \Rightarrow C = 1 + \frac{2}{3} = \frac{5}{3} .
$$

5. Tính $F(1)$. Tại $x = 1$: $e^{-3} = \dfrac{1}{e^3}$ và $1^{5/3} = 1$:

$$
F(1) = -\frac{2}{3e^3} + \frac{3}{5} + \frac{5}{3} = -\frac{2}{3e^3} + \frac{9}{15} + \frac{25}{15} = -\frac{2}{3e^3} + \frac{34}{15} .
$$

   (Quy đồng $\dfrac{3}{5} = \dfrac{9}{15}$, $\dfrac{5}{3} = \dfrac{25}{15}$.)

**Vì sao các phương án khác sai:**

- B. Chỉ có $\dfrac{3}{5}$: quên cộng hằng số $C = \dfrac{5}{3}$ (coi như $C = 0$, bỏ qua điều kiện $F(0) = 1$).
- C. $-6e^3$: nhân với $-3$ thay vì chia cho $-3$ (nhầm sang đạo hàm: $(2e^{-3x})' = -6e^{-3x}$), lại viết $e^{3}$ thay cho $e^{-3}$.
- D. Mắc cả hai lỗi của B và C.

**Lỗi dễ mắc:** đổi $\sqrt[3]{x^2}$ thành $x$ (nhầm với $\sqrt{x^2}$) hoặc thành $x^{3/2}$ (đảo ngược phân số mũ).
:::
::::

:::: cau Câu 188 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Tích phân $\displaystyle\int \frac{dx}{\sqrt{x} + \sqrt{x-2}} =$

::: pa
- A. $\frac{1}{3}\left[x^{3/2} - (x-2)^{3/2}\right] + C$
- B. $\frac{2}{3}\left[x^{3/2} - (x-2)^{3/2}\right] + C$
- C. $\frac{1}{3}\left[-x^{3/2} + (x-2)^{3/2}\right] + C$
- D. $\frac{2}{3}\left[-x^{3/2} + (x-2)^{3/2}\right] + C$
:::

::: giai
**Đáp án: A.**

**Kiến thức nền: nhân lượng liên hợp.** Hằng đẳng thức $(a + b)(a - b) = a^2 - b^2$. Với $a = \sqrt{x}$, $b = \sqrt{x-2}$: $(\sqrt{x} + \sqrt{x-2})(\sqrt{x} - \sqrt{x-2}) = x - (x - 2) = 2$. Nhân cả tử và mẫu với $\sqrt{x} - \sqrt{x-2}$ thì căn ở mẫu biến mất.

**Cách giải từng bước:**

1. Nhân tử và mẫu với $\sqrt{x} - \sqrt{x-2}$:

$$
\frac{1}{\sqrt{x} + \sqrt{x-2}} = \frac{\sqrt{x} - \sqrt{x-2}}{x - (x-2)} = \frac{\sqrt{x} - \sqrt{x-2}}{2} .
$$

2. Tích phân trở thành $\dfrac{1}{2}\int \left[x^{1/2} - (x-2)^{1/2}\right] dx$.
3. $\int x^{1/2}\,dx = \dfrac{2}{3}x^{3/2}$. Tương tự $\int (x-2)^{1/2}\,dx = \dfrac{2}{3}(x-2)^{3/2}$ (đặt $u = x - 2$ thì $du = dx$, không phát sinh hệ số).
4. Ghép lại:

$$
\frac{1}{2} \cdot \frac{2}{3}\left[x^{3/2} - (x-2)^{3/2}\right] + C = \frac{1}{3}\left[x^{3/2} - (x-2)^{3/2}\right] + C .
$$

**Vì sao các phương án khác sai:**

- B. Hệ số $\dfrac{2}{3}$: quên chia cho $2$ (mẫu số sau khi nhân liên hợp).
- C. Đảo dấu cả ngoặc: nhân liên hợp nhầm thành $\sqrt{x-2} - \sqrt{x}$ nhưng vẫn coi mẫu bằng $2$ (thực ra mẫu là $-2$). Lấy đạo hàm C sẽ ra số âm, trong khi hàm ban đầu luôn dương.
- D. Mắc cả lỗi B và C.

**Lỗi dễ mắc:** tách $\dfrac{1}{\sqrt{x} + \sqrt{x-2}}$ thành $\dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{x-2}}$ (sai, không có quy tắc chia như vậy).
:::
::::

:::: cau Câu 211 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Cho $F(x)$ là một nguyên hàm của hàm số $f(x) = 2e^{-3x} + \sqrt[3]{x^2}$. Biết $F(0) = 1$. Giá trị $F(1)$ là:

::: pa
- A. $-\dfrac{2}{3e^3} + \dfrac{34}{15}$
- B. $-\dfrac{2}{3e^3} + \dfrac{3}{5}$
- C. $-6e^3 + \dfrac{34}{15}$
- D. $-6e^3 + \dfrac{3}{5}$
:::

::: giai
**Đáp án: A.** (Câu này giống hệt câu 151, xuất hiện lại trong bài luyện tổng hợp.)

**Cách giải từng bước:**

1. $f(x) = 2e^{-3x} + x^{2/3}$.
2. $F(x) = -\dfrac{2}{3}e^{-3x} + \dfrac{3}{5}x^{5/3} + C$ (chia cho $-3$ ở hạng tử mũ; cộng 1 vào số mũ $\dfrac{2}{3} + 1 = \dfrac{5}{3}$ rồi chia cho $\dfrac{5}{3}$ ở hạng tử lũy thừa).
3. $F(0) = -\dfrac{2}{3} + C = 1 \Rightarrow C = \dfrac{5}{3}$.
4. $F(1) = -\dfrac{2}{3e^3} + \dfrac{3}{5} + \dfrac{5}{3} = -\dfrac{2}{3e^3} + \dfrac{34}{15}$.

**Vì sao các phương án khác sai:**

- B. Quên hằng số $C = \dfrac{5}{3}$.
- C. Nhân $-3$ (đạo hàm) thay vì chia $-3$, và đổi dấu số mũ của $e$.
- D. Mắc cả hai lỗi trên.

**Lỗi dễ mắc:** quy đồng sai $\dfrac{3}{5} + \dfrac{5}{3}$ (cộng tử với tử, mẫu với mẫu ra $\dfrac{8}{8} = 1$ là sai; phải quy đồng mẫu $15$).
:::
::::

:::: cau Câu 262 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Tìm tích phân bất định: $\displaystyle\int \frac{x^2 + 1}{x - 1}\,dx$

::: giai
**Kết quả:** $\dfrac{x^2}{2} + x + 2\ln \lvert x - 1 \rvert + C$.

**Kiến thức nền: chia đa thức.** Khi tử có bậc lớn hơn hoặc bằng bậc mẫu, ta tách thành "phần nguyên + phần dư chia mẫu", giống như $\dfrac{7}{3} = 2 + \dfrac{1}{3}$.

**Cách giải từng bước:**

1. Tìm phần nguyên: $(x - 1)(x + 1) = x^2 - 1$. Mà tử là $x^2 + 1 = (x^2 - 1) + 2$. Do đó $x^2 + 1 = (x - 1)(x + 1) + 2$.
2. Chia cả hai vế cho $x - 1$:

$$
\frac{x^2 + 1}{x - 1} = x + 1 + \frac{2}{x - 1} .
$$

3. Lấy tích phân từng hạng tử:
   - $\int x\,dx = \dfrac{x^2}{2}$;
   - $\int 1\,dx = x$;
   - $\int \dfrac{2}{x - 1}\,dx = 2\ln \lvert x - 1 \rvert$ (giống $\int \dfrac{1}{x}\,dx = \ln \lvert x \rvert$, chỉ thay $x$ bởi $x - 1$; đặt $u = x - 1$ thì $du = dx$).
4. Kết quả: $\dfrac{x^2}{2} + x + 2\ln \lvert x - 1 \rvert + C$.
5. Kiểm tra: đạo hàm là $x + 1 + \dfrac{2}{x - 1}$, đúng bằng hàm sau khi chia ở bước 2.

**Lỗi dễ mắc:** cố lấy nguyên hàm trực tiếp tử chia mẫu; quên hệ số $2$ trước $\ln$; viết $\ln(x - 1)$ thiếu dấu giá trị tuyệt đối (bài giảng dùng $\ln \lvert x \rvert$).

Bài giải theo kiểu đi thi: xem PDF2.
:::
::::

### Lỗi hay gặp

- Quên $+ C$ ở tích phân bất định.
- Trừ 1 vào số mũ thay vì cộng 1 (đó là đạo hàm): $\int x^3\,dx = \dfrac{x^4}{4} + C$, không phải $3x^2$.
- Dùng quy tắc lũy thừa cho $\dfrac{1}{x} = x^{-1}$ (ra $\dfrac{x^0}{0}$, vô nghĩa). Phải dùng $\int \dfrac{1}{x}\,dx = \ln \lvert x \rvert + C$.
- Nhân $k$ thay vì chia $k$ ở hàm mũ: $\int e^{-5x}\,dx = -\dfrac{1}{5}e^{-5x} + C$, không phải $-5e^{-5x}$.
- Lấy tích phân tử chia tích phân mẫu. Phải chia từng hạng tử (mẫu đơn thức) hoặc chia đa thức (mẫu dạng $x - a$) trước.
- Đổi căn sai: $\sqrt[3]{x^2} = x^{2/3}$ (không phải $x^{3/2}$, không phải $x$).
- Có điều kiện $F(x_0) = y_0$ mà quên tìm $C$.

::: luyen Luyện thêm dạng 6.1 (bài biên soạn)
**Bài 1.** $\int \left(4x^3 - \dfrac{6}{x} + e^{2x}\right) dx$ bằng

- A. $x^4 - 6\ln \lvert x \rvert + \dfrac{e^{2x}}{2} + C$
- B. $x^4 - 6\ln \lvert x \rvert + 2e^{2x} + C$
- C. $12x^2 + \dfrac{6}{x^2} + 2e^{2x} + C$
- D. $x^4 + \dfrac{6}{x^2} + \dfrac{e^{2x}}{2} + C$

*Đáp án A.* $\int 4x^3\,dx = x^4$; $\int \dfrac{6}{x}\,dx = 6\ln \lvert x \rvert$; $\int e^{2x}\,dx = \dfrac{e^{2x}}{2}$. B nhân 2 thay vì chia 2; C là đạo hàm; D dùng quy tắc lũy thừa sai cho $\dfrac{1}{x}$.

**Bài 2.** $F(x)$ là nguyên hàm của $f(x) = 3\sqrt{x}$ và $F(1) = 5$. Khi đó $F(4)$ bằng

- A. $19$
- B. $16$
- C. $21$
- D. $17$

*Đáp án A.* $F(x) = 3 \cdot \dfrac{2}{3}x^{3/2} + C = 2x^{3/2} + C$. $F(1) = 2 + C = 5 \Rightarrow C = 3$. $F(4) = 2 \cdot 4^{3/2} + 3 = 2 \cdot 8 + 3 = 19$. B là quên $C$.
:::

## Dạng 6.2. Tìm hàm tổng khi biết hàm cận biên hoặc tốc độ thay đổi

::: kien_thuc
Trong kinh tế, "cận biên" là đạo hàm: chi phí cận biên $C'(q)$ là đạo hàm của tổng chi phí $C(q)$, lợi nhuận cận biên $P'(x)$ là đạo hàm của lợi nhuận $P(x)$. "Tốc độ thay đổi giá" $\dfrac{dp}{dx}$ là đạo hàm của hàm giá $p(x)$.

Vì vậy: **biết hàm cận biên, muốn tìm hàm tổng thì lấy tích phân.** Nhưng tích phân luôn có hằng số $C$ chưa biết. Đề bài sẽ cho thêm **một điểm đã biết** (ví dụ "chi phí sản xuất 2 đơn vị đầu tiên là 900 đô la", tức $C(2) = 900$) để tìm hằng số đó.

Ví dụ số nhỏ: chi phí cận biên $C'(q) = 2q$, biết $C(1) = 10$. Lấy tích phân: $C(q) = q^2 + K$. Thay $q = 1$: $1 + K = 10 \Rightarrow K = 9$. Vậy $C(q) = q^2 + 9$, chẳng hạn $C(3) = 9 + 9 = 18$.

Bài giảng ký hiệu hằng số tích phân là $\bar{C}$ (hoặc $K$) để khỏi nhầm với hàm chi phí $C(q)$.

**Chú ý đơn vị:** nhiều đề đo $x$ bằng **trăm** đơn vị. "Cầu 400 đơn vị" nghĩa là $x = 4$; ra $x = 4.09$ nghĩa là $409$ đơn vị.
:::

::: cong_thuc
$$
F(x) = \int F'(x)\,dx = G(x) + K, \qquad K \text{ tìm từ điều kiện } F(x_0) = y_0
$$

- $F'(x)$: hàm cận biên (hoặc tốc độ thay đổi) đề cho.
- $G(x)$: một nguyên hàm tìm bằng 6 quy tắc (hoặc đổi biến, xem Dạng 6.3).
- $K$: hằng số, tìm bằng cách thay điểm đã biết $(x_0;\, y_0)$: $K = y_0 - G(x_0)$.

Hai công thức nguyên hàm hay gặp trong dạng này:

$$
\int \sqrt{x}\,dx = \frac{2}{3}x^{3/2} + K, \qquad \int \frac{x}{\sqrt{a + x^2}}\,dx = \sqrt{a + x^2} + K
$$

(công thức thứ hai chứng minh ở Dạng 6.3 bằng đổi biến $u = a + x^2$; kiểm tra: đạo hàm của $\sqrt{a + x^2}$ là $\dfrac{2x}{2\sqrt{a + x^2}} = \dfrac{x}{\sqrt{a + x^2}}$).
:::

::: nhan_dien
- **Từ khóa:** "chi phí cận biên", "lợi nhuận cận biên", "tốc độ thay đổi giá $\dfrac{dp}{dx}$", kèm một dữ kiện "biết rằng chi phí để sản xuất … là …", "khi giá … thì cầu …", "hoà vốn khi …".
- **Đề yêu cầu:** tìm hàm tổng (chi phí, lợi nhuận, hàm cầu) hoặc giá trị của nó tại một mức khác.
- **Phương pháp:** lấy tích phân hàm cận biên, dùng điểm đã biết tìm hằng số.
- **Các bước:**
  1. Lấy tích phân hàm cận biên, viết $+ K$.
  2. Thay điểm đã biết, giải phương trình bậc nhất tìm $K$.
  3. Viết hàm tổng đầy đủ.
  4. Thay giá trị đề hỏi (nhớ đổi đơn vị trăm nếu có).
  5. Trắc nghiệm hỏi "hàm cầu là": thay ngược điểm đã biết vào từng phương án, phương án nào đúng điểm đó (và đạo hàm đúng) thì chọn.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Chi phí cận biên $C'(q) = 6q + 10$, chi phí sản xuất 2 đơn vị đầu là $50$ đô la. Tính chi phí sản xuất 4 đơn vị đầu.

1. $C(q) = \int (6q + 10)\,dq = 3q^2 + 10q + K$.
2. $C(2) = 3 \cdot 4 + 20 + K = 32 + K = 50 \Rightarrow K = 18$.
3. $C(q) = 3q^2 + 10q + 18$.
4. $C(4) = 3 \cdot 16 + 40 + 18 = 48 + 40 + 18 = 106$ đô la.
:::

![Hàm chi phí Ví dụ 3](../hinh/b06-vd3-chi-phi.png)

*Nhìn vào đâu: đường xanh là hàm chi phí đúng, đi qua điểm điều kiện $(2;\, 900)$ và cho $C(5) = 1587$. Đường xám nét đứt là kết quả khi quên hằng số: cùng hình dạng nhưng thấp hơn đúng $212$, nên ra số sai $1375$.*

### Giải toàn bộ câu ngân hàng thuộc dạng 6.2 (6 câu)

:::: cau Câu 46 · Ví dụ 3, Bài 6 · 📖 Ví dụ bài giảng
Chi phí cận biên của việc sản xuất $q$ đơn vị một loại sản phẩm của một nhà sản xuất là $C'(q) = 3q^2 - 60q + 400$ đô-la mỗi đơn vị. Biết rằng chi phí để sản xuất 2 đơn vị đầu tiên là 900 đô la. Tính chi phí để sản xuất 5 đơn vị đầu tiên?

::: giai
**Kết quả:** $C(5) = 1587$ đô la (bài giảng viết 1,587).

**Cách giải từng bước:**

1. Lấy tích phân từng hạng tử:
   - $\int 3q^2\,dq = 3 \cdot \dfrac{q^3}{3} = q^3$;
   - $\int 60q\,dq = 60 \cdot \dfrac{q^2}{2} = 30q^2$;
   - $\int 400\,dq = 400q$.

   Vậy $C(q) = q^3 - 30q^2 + 400q + \bar{C}$.
2. "Chi phí sản xuất 2 đơn vị đầu tiên là 900" nghĩa là $C(2) = 900$:

$$
C(2) = 2^3 - 30 \cdot 2^2 + 400 \cdot 2 + \bar{C} = 8 - 120 + 800 + \bar{C} = 688 + \bar{C} .
$$

   $688 + \bar{C} = 900 \Rightarrow \bar{C} = 900 - 688 \Rightarrow \bar{C} = 212$.
3. Hàm chi phí: $C(q) = q^3 - 30q^2 + 400q + 212$.
4. Thay $q = 5$:

$$
C(5) = 125 - 30 \cdot 25 + 400 \cdot 5 + 212 = 125 - 750 + 2000 + 212 = 1587 .
$$

**Lỗi dễ mắc:** quên hằng số, ra $125 - 750 + 2000 = 1375$; dùng $C(0) = 900$ (sai, 900 là chi phí của 2 đơn vị); nhầm hằng số $\bar{C}$ với hàm $C(q)$.
:::
::::

:::: cau Câu 49 · Ví dụ 6, Bài 6 · 📖 Ví dụ bài giảng
Người ta ước lượng được tốc độ thay đổi giá $p$ (đô-la) của mỗi đơn vị một loại hàng hóa là $\dfrac{dp}{dx} = \dfrac{-135x}{\sqrt{9 + x^2}}$, trong đó, $x$ là cầu của người tiêu dùng (số lượng hàng hóa được mua ở mức giá $p$), đo bằng (trăm) đơn vị. Giả sử lượng cầu là 400 đơn vị ($x = 4$) khi giá $p = 30$ đô la mỗi đơn vị.

- a) Tìm hàm cầu $p(x)$.
- b) Với mức giá nào thì cầu là 300 đơn vị? Ở mức giá nào thì cầu bị triệt tiêu?
- c) Cầu bằng bao nhiêu khi giá là 20 đô la mỗi đơn vị?

::: giai
**Kết quả:** a) $p(x) = -135\sqrt{9 + x^2} + 705$; b) $p(3) \approx 132.24$ đô la, $p(0) = 300$ đô la; c) $x \approx 4.09$ trăm, tức khoảng $409$ đơn vị.

**Cách giải từng bước:**

a)

1. $p(x) = \displaystyle\int \frac{-135x}{\sqrt{9 + x^2}}\,dx$. Đổi biến (Dạng 6.3): đặt $u = \sqrt{9 + x^2}$, khi đó $du = \dfrac{x}{\sqrt{9 + x^2}}\,dx$ (đạo hàm của $\sqrt{9 + x^2}$ là $\dfrac{2x}{2\sqrt{9 + x^2}}$).
2. Hàm lấy tích phân đúng bằng $-135 \cdot \dfrac{x}{\sqrt{9 + x^2}}\,dx = -135\,du$, nên

$$
p(x) = \int -135\,du = -135u + C = -135\sqrt{9 + x^2} + C .
$$

3. Dùng điều kiện $p(4) = 30$: $\sqrt{9 + 16} = \sqrt{25} = 5$, nên $-135 \cdot 5 + C = 30 \Rightarrow -675 + C = 30 \Rightarrow C = 705$.
4. Hàm cầu: $p(x) = -135\sqrt{9 + x^2} + 705$.

b)

1. Cầu 300 đơn vị nghĩa là $x = 3$ (vì $x$ đo bằng trăm). $\sqrt{9 + 9} = \sqrt{18} \approx 4.2426$:

$$
p(3) = -135 \cdot 4.2426 + 705 \approx -572.76 + 705 = 132.24 .
$$

2. Cầu bị triệt tiêu nghĩa là $x = 0$: $p(0) = -135\sqrt{9} + 705 = -405 + 705 = 300$.
3. Vậy giá khoảng $132.24$ đô la thì cầu là 300 đơn vị; giá $300$ đô la thì không ai mua.

c)

1. Giải $-135\sqrt{9 + x^2} + 705 = 20$.
2. Chuyển vế: $-135\sqrt{9 + x^2} = 20 - 705 = -685 \Rightarrow \sqrt{9 + x^2} = \dfrac{685}{135} \approx 5.0741$.
3. Bình phương hai vế: $9 + x^2 \approx 25.746 \Rightarrow x^2 \approx 16.746 \Rightarrow x \approx 4.09$.
4. Đổi đơn vị: $4.09$ trăm đơn vị $\approx 409$ đơn vị.

**Lỗi dễ mắc:** thay $x = 300$ hoặc $x = 400$ (quên đơn vị trăm); đặt $u = 9 + x^2$ mà quên $du = 2x\,dx$ (sót hệ số $\dfrac{1}{2}$); trả lời câu c) là "4.09 đơn vị".
:::
::::

![Hàm cầu Ví dụ 6](../hinh/b06-vd6-ham-cau.png)

*Nhìn vào đâu: hàm cầu đi xuống (giá càng cao thì cầu càng ít). Điểm điều kiện $(4;\, 30)$ dùng để tìm hằng số $705$. Các điểm đỏ còn lại là đáp số câu b) và c). Trục ngang đo bằng trăm đơn vị.*

:::: cau Câu 152 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Chi phí cận biên của việc sản xuất $q$ đơn vị một loại sản phẩm của một nhà sản xuất là $C'(q) = 3q^2 - 30q + 200$ đô-la mỗi đơn vị. Biết rằng chi phí để sản xuất 3 đơn vị đầu tiên là 1000 đô la. Tính chi phí để sản xuất 6 đơn vị đầu tiên?

::: pa
- A. 1384 đô la
- B. 1500 đô la
- C. 1200 đô la
- D. 1426 đô la
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Lấy tích phân: $\int 3q^2\,dq = q^3$; $\int 30q\,dq = 15q^2$; $\int 200\,dq = 200q$. Vậy $C(q) = q^3 - 15q^2 + 200q + K$.
2. $C(3) = 1000$:

$$
C(3) = 27 - 15 \cdot 9 + 200 \cdot 3 + K = 27 - 135 + 600 + K = 492 + K = 1000 \Rightarrow K = 508 .
$$

3. Thay $q = 6$:

$$
C(6) = 216 - 15 \cdot 36 + 200 \cdot 6 + 508 = 216 - 540 + 1200 + 508 = 1384 .
$$

**Vì sao các phương án khác sai:**

- B, C, D. Không ứng với phép tính đúng nào. Có thể kiểm tra nhanh: chi phí 6 đơn vị đầu bằng chi phí 3 đơn vị đầu cộng phần tăng thêm $C(6) - C(3) = 876 - 492 = 384$ (Dạng 6.5), nên chỉ $1000 + 384 = 1384$ là đúng. Nếu quên hằng số $K$ sẽ ra $876$ (không có trong phương án), nếu nhầm $\int 30q\,dq = 30q^2$ sẽ ra $979$.

**Lỗi dễ mắc:** lấy nguyên hàm $30q$ thành $30q^2$ (quên chia 2); quên cộng $K$.
:::
::::

:::: cau Câu 156 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Người ta ước lượng được tốc độ thay đổi giá $p$ (đô-la) của mỗi đơn vị một loại hàng hóa là $\dfrac{dp}{dx} = \dfrac{-100x}{\sqrt{21 + x^2}}$, trong đó $x$ là cầu của người tiêu dùng (số lượng hàng hóa được mua ở mức giá $p$), đo bằng (trăm) đơn vị. Giả sử lượng cầu là 200 đơn vị ($x = 2$) khi giá $p = 20$ đô la mỗi đơn vị. Hàm cầu $p(x)$ là:

::: pa
- A. $p(x) = -200\sqrt{21 + x^2} + 520$
- B. $p(x) = -100\sqrt{21 + x^2} + 520$
- C. $p(x) = -100\sqrt{21 + x^2} + 460$
- D. $p(x) = -200\sqrt{21 + x^2} + 460$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Nhận xét: đạo hàm của $\sqrt{21 + x^2}$ là $\dfrac{2x}{2\sqrt{21 + x^2}} = \dfrac{x}{\sqrt{21 + x^2}}$. Vậy

$$
\int \frac{-100x}{\sqrt{21 + x^2}}\,dx = -100\sqrt{21 + x^2} + C .
$$

2. Điều kiện $p(2) = 20$: $\sqrt{21 + 4} = \sqrt{25} = 5$, nên $-100 \cdot 5 + C = 20 \Rightarrow -500 + C = 20 \Rightarrow C = 520$.
3. $p(x) = -100\sqrt{21 + x^2} + 520$.

**Vì sao các phương án khác sai** (thử lại điều kiện $p(2) = 20$, với $\sqrt{25} = 5$):

- A. $-200 \cdot 5 + 520 = -480 \ne 20$. Hệ số $-200$ là do quên rằng đổi biến $u = 21 + x^2$ có $x\,dx = \dfrac{du}{2}$.
- C. $-100 \cdot 5 + 460 = -40 \ne 20$. Hằng số tính sai.
- D. $-200 \cdot 5 + 460 = -540 \ne 20$. Sai cả hệ số và hằng số.

**Lỗi dễ mắc:** quên hệ số $\dfrac{1}{2}$ khi đổi biến; tính $\sqrt{21 + 4}$ thành $\sqrt{21} + 2$.
:::
::::

:::: cau Câu 224 · Hệ thống — LTTN Bài 9 · 🖥️ Hệ thống
Hãng hàng không Việt Nam Airlines xác định được lợi nhuận cận biên thu được từ việc bán $x$ chỗ ngồi trên chuyến bay từ Hà Nội đến Thành phố Hồ Chí Minh, tính theo trăm đô-la, được cho bởi hàm $P'(x) = \sqrt{x} - 6$. Tìm lợi nhuận khi bán được 100 ghế trên chuyến bay đó.

::: pa
- A. 66.67
- B. 4
- C. 400
- D. 6.667
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Lấy tích phân: $P(x) = \int (x^{1/2} - 6)\,dx = \dfrac{2}{3}x^{3/2} - 6x + C$.
2. Đề không cho điểm nào, nên hiểu như đáp án hệ thống: bán $0$ ghế thì lợi nhuận bằng $0$, tức $P(0) = 0 \Rightarrow C = 0$.
3. Tính $100^{3/2}$: $100^{3/2} = \left(\sqrt{100}\right)^3 = 10^3 = 1000$.
4. Thay $x = 100$:

$$
P(100) = \frac{2}{3} \cdot 1000 - 6 \cdot 100 = 666.67 - 600 = 66.67 \ \text{(trăm đô-la)} .
$$

**Vì sao các phương án khác sai:**

- B. $4 = \sqrt{100} - 6 = P'(100)$: đó là lợi nhuận cận biên tại ghế thứ 100, không phải lợi nhuận.
- C. $400 = 4 \cdot 100$: nhân lợi nhuận cận biên với số ghế (coi như mọi ghế cùng lợi nhuận cận biên), sai.
- D. $6.667$: đặt sai dấu thập phân (chia nhầm thêm cho 10).

**Lỗi dễ mắc:** tính $100^{3/2} = 100^2 = 10000$ hoặc $100 \cdot 1.5 = 150$.
:::
::::

::: chu_y
Câu 224 không nói rõ $P(0) = 0$. Đáp án hệ thống $66.67$ ứng với giả thiết "bán 0 ghế thì lợi nhuận bằng 0" (tức $P(100) = \int_0^{100} P'(x)\,dx$, Dạng 6.5). Khi đi thi gặp dạng này mà không có điều kiện, dùng giả thiết đó.
:::

:::: cau Câu 250 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Hãng hàng không Pacific Air xác định lợi nhuận cận biên từ việc bán $x$ chỗ ngồi trên chuyến bay từ Đà Nẵng đến Hà Nội, tính theo trăm đô-la, được cho bởi hàm $P'(x) = \sqrt{x} - 8$. Biết rằng khi bán được 64 ghế thì hãng hoà vốn (lợi nhuận bằng 0). Tìm lợi nhuận khi hãng bán được 144 ghế.

::: pa
- A. 154.67
- B. 170.67
- C. 160.00
- D. 180.00
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. $P(x) = \int (x^{1/2} - 8)\,dx = \dfrac{2}{3}x^{3/2} - 8x + C$.
2. Tính lũy thừa: $64^{3/2} = (\sqrt{64})^3 = 8^3 = 512$; $144^{3/2} = (\sqrt{144})^3 = 12^3 = 1728$.
3. Hoà vốn tại 64 ghế: $P(64) = 0$:

$$
\frac{2}{3} \cdot 512 - 8 \cdot 64 + C = 0 \Rightarrow 341.33 - 512 + C = 0 \Rightarrow C = 170.67 .
$$

4. Thay $x = 144$:

$$
P(144) = \frac{2}{3} \cdot 1728 - 8 \cdot 144 + 170.67 = 1152 - 1152 + 170.67 = 170.67 .
$$

**Vì sao các phương án khác sai:**

- A, C, D. Không khớp phép tính đúng. Để ý $P(144) - P(64) = \int_{64}^{144} P'(x)\,dx = 170.67$, và vì $P(64) = 0$ nên $P(144) = 170.67$. Nếu quên hằng số $C$ sẽ ra $0$ (không có trong phương án).

**Lỗi dễ mắc:** tính $64^{3/2} = 64 \cdot 1.5 = 96$; quên cộng $C$ sau khi tìm.
:::
::::

![Lợi nhuận câu 250](../hinh/b06-c250-loi-nhuan.png)

*Nhìn vào đâu: lợi nhuận giảm dần đến đáy $0$ ở $x = 64$ (điểm hoà vốn, chính là chỗ $P'(x) = \sqrt{x} - 8 = 0$), sau đó tăng lại và đạt $170.67$ trăm đô-la khi bán 144 ghế.*

### Lỗi hay gặp

- Quên hằng số tích phân, hoặc tìm hằng số bằng $F(0)$ trong khi đề cho điểm khác (ví dụ $C(2) = 900$).
- Nhầm hàm cận biên với hàm tổng: lấy $P'(100)$ làm lợi nhuận.
- Quên đơn vị **trăm** (cầu 400 đơn vị là $x = 4$; kết quả $x = 4.09$ là 409 đơn vị).
- Tính lũy thừa phân số sai: $64^{3/2} = (\sqrt{64})^3 = 512$, không phải $64 \cdot 1.5$.
- Trắc nghiệm "hàm cầu là": không thử lại điều kiện. Thay điểm đã biết vào từng phương án là cách loại nhanh nhất.

::: luyen Luyện thêm dạng 6.2 (bài biên soạn)
**Bài 1.** Chi phí cận biên $C'(q) = 6q^2 - 20q + 50$ (đô la mỗi đơn vị). Chi phí sản xuất 1 đơn vị đầu tiên là 100 đô la. Chi phí sản xuất 3 đơn vị đầu tiên là

- A. 172 đô la
- B. 114 đô la
- C. 230 đô la
- D. 158 đô la

*Đáp án A.* $C(q) = 2q^3 - 10q^2 + 50q + K$. $C(1) = 2 - 10 + 50 + K = 42 + K = 100 \Rightarrow K = 58$. $C(3) = 54 - 90 + 150 + 58 = 172$. B là quên $K$ ($54 - 90 + 150 = 114$).

**Bài 2.** Lợi nhuận cận biên $P'(x) = \sqrt{x} - 4$ (trăm đô la), bán 0 sản phẩm thì lợi nhuận bằng 0. Lợi nhuận khi bán 64 sản phẩm là

- A. $85.33$
- B. $4$
- C. $256$
- D. $341.33$

*Đáp án A.* $P(x) = \dfrac{2}{3}x^{3/2} - 4x$; $P(64) = \dfrac{2}{3} \cdot 512 - 256 = 341.33 - 256 = 85.33$ (trăm đô la). B là $P'(64)$; D quên trừ $4x$.
:::

## Dạng 6.3. Phương pháp đổi biến

::: kien_thuc
$\int x^7\,dx$ thì dễ: $\dfrac{x^8}{8} + C$. Nhưng $\int (2x + 3)^7\,dx$ thì sao? Khai triển $(2x + 3)^7$ ra 8 hạng tử rất dài. **Đổi biến** giúp ta "gói" phần $2x + 3$ thành một biến mới $u$, đưa về dạng dễ $\int u^7\,du$.

**Ý tưởng:** nếu trong hàm lấy tích phân có một biểu thức $u(x)$ và **đạo hàm của nó** (hoặc một bội của đạo hàm) cũng có mặt, thì đặt $u = u(x)$ sẽ làm mất hết $x$.

**Vi phân $du$:** nếu $u = u(x)$ thì $du = u'(x)\,dx$. Ví dụ:

- $u = 2x + 3 \Rightarrow du = 2\,dx \Rightarrow dx = \dfrac{du}{2}$;
- $u = x^2 + 1 \Rightarrow du = 2x\,dx \Rightarrow x\,dx = \dfrac{du}{2}$;
- $u = \ln x \Rightarrow du = \dfrac{1}{x}\,dx$;
- $u = 2x^3 \Rightarrow du = 6x^2\,dx \Rightarrow x^2\,dx = \dfrac{du}{6}$.

Ví dụ số nhỏ: $\int 2x(x^2 + 1)^4\,dx$. Đặt $u = x^2 + 1$, $du = 2x\,dx$ (đúng bằng phần $2x\,dx$ có sẵn). Tích phân thành $\int u^4\,du = \dfrac{u^5}{5} + C = \dfrac{(x^2 + 1)^5}{5} + C$.
:::

::: cong_thuc
**Bốn bước đổi biến** (bài giảng):

1. Chọn $u = u(x)$.
2. Tính $du = u'(x)\,dx$, viết lại $f(x)\,dx = g(u)\,du$ (không còn $x$).
3. Tính $\int g(u)\,du = G(u) + C$.
4. Thay $u = u(x)$ trở lại: $\int f(x)\,dx = G(u(x)) + C$.

**Gợi ý chọn $u$:** biểu thức **trong ngoặc có lũy thừa**, **dưới dấu căn**, **ở mẫu**, **ở số mũ** của $e$; đạo hàm $u'$ phải có mặt trong hàm lấy tích phân (sai khác một hằng số nhân thì được). Không chọn $u$ là toàn bộ hàm lấy tích phân.

**Công thức nhanh cho $u = ax + b$** (vì $dx = \dfrac{du}{a}$, nhớ **nhân $\dfrac{1}{a}$**):

$$
\int (ax + b)^n\,dx = \frac{1}{a} \cdot \frac{(ax + b)^{n+1}}{n + 1} + C \qquad (n \ne -1)
$$

Hai dạng hay gặp khác ($u'$ là đạo hàm của $u$):

$$
\int \frac{u'(x)}{u(x)}\,dx = \ln \lvert u(x) \rvert + C, \qquad \int u'(x)\,e^{u(x)}\,dx = e^{u(x)} + C
$$
:::

::: nhan_dien
- **Dấu hiệu:** có một "khối" lặp lại (ngoặc lũy thừa, căn, mẫu, số mũ của $e$, $\ln x$) và bên ngoài có đạo hàm của khối đó; hoặc có $(ax + b)^n$ với $a \ne 1$.
- **Đề yêu cầu:** tìm nguyên hàm; tìm hệ số $k$ trong kết quả; chọn một nguyên hàm đúng; tìm hàm cầu từ $\dfrac{dp}{dx}$ có căn ở mẫu.
- **Phương pháp:** 4 bước đổi biến. Trắc nghiệm: **lấy đạo hàm từng phương án** là cách kiểm tra chắc nhất.
- **Các bước:**
  1. Chọn $u$ là "khối bên trong".
  2. Tính $du$, xem phần còn lại của hàm có bằng $du$ nhân một hằng số không.
  3. Viết tích phân theo $u$, tính bằng 6 quy tắc.
  4. Thay $u$ trở lại theo $x$, thêm $+ C$.
  5. Kiểm tra bằng đạo hàm (quy tắc chuỗi: đạo hàm ngoài nhân đạo hàm trong).
:::

::: vi_du
**Ví dụ 1 (dễ).** $\int (3x - 1)^4\,dx$. Đặt $u = 3x - 1$, $du = 3\,dx$, $dx = \dfrac{du}{3}$:

$$
\int u^4 \cdot \frac{du}{3} = \frac{1}{3} \cdot \frac{u^5}{5} + C = \frac{(3x - 1)^5}{15} + C .
$$

Kiểm tra: $\left(\dfrac{(3x - 1)^5}{15}\right)' = \dfrac{5(3x - 1)^4 \cdot 3}{15} = (3x - 1)^4$. Đúng.

**Ví dụ 2 (có mũ).** $\int x e^{x^2}\,dx$. Đặt $u = x^2$, $du = 2x\,dx$, $x\,dx = \dfrac{du}{2}$:

$$
\int e^{u} \cdot \frac{du}{2} = \frac{1}{2}e^{u} + C = \frac{1}{2}e^{x^2} + C .
$$

(tài liệu biên soạn)
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 6.3 (11 câu)

:::: cau Câu 47 · Ví dụ 4, Bài 6 · 📖 Ví dụ bài giảng
Tính tích phân $I = \int (2x + 3)^7\,dx$

::: giai
**Kết quả:** $I = \dfrac{(2x + 3)^8}{16} + C$.

**Cách giải từng bước:**

1. Đặt $u = 2x + 3$.
2. $du = 2\,dx \Rightarrow dx = \dfrac{du}{2}$.
3. Thay vào:

$$
I = \int u^7 \cdot \frac{1}{2}\,du = \frac{1}{2}\int u^7\,du = \frac{1}{2} \cdot \frac{u^8}{8} + C = \frac{u^8}{16} + C .
$$

4. Thay $u$ trở lại: $I = \dfrac{(2x + 3)^8}{16} + C$.

**Lỗi dễ mắc:** quên hệ số $\dfrac{1}{2}$ nên ra $\dfrac{(2x + 3)^8}{8} + C$; khai triển $(2x + 3)^7$ (rất dài, dễ sai).
:::
::::

::: chu_y
Slide bài giảng Ví dụ 4 ghi bước giữa là $\dfrac{1}{2}\int u^8\,du$, đây là lỗi in; đúng là $\dfrac{1}{2}\int u^7\,du$. Kết quả cuối $\dfrac{(2x + 3)^8}{16} + C$ của slide vẫn đúng.
:::

:::: cau Câu 48 · Ví dụ 5, Bài 6 · 📖 Ví dụ bài giảng
Tính các tích phân:

- a) $I_1 = \int \sqrt{2x + 7}\,dx$
- b) $I_2 = \int 8x(4x^2 - 3)^5\,dx$
- c) $I_3 = \int \left(\dfrac{(\ln x)^2}{x}\right) dx$

::: giai
**Kết quả:** a) $I_1 = \dfrac{1}{3}(2x + 7)^{3/2} + C$; b) $I_2 = \dfrac{(4x^2 - 3)^6}{6} + C$; c) $I_3 = \dfrac{(\ln x)^3}{3} + C$.

**Cách giải từng bước:**

a)

1. Đặt $u = 2x + 7 \Rightarrow du = 2\,dx \Rightarrow dx = \dfrac{du}{2}$.
2. $\sqrt{u} = u^{1/2}$:

$$
I_1 = \int u^{1/2} \cdot \frac{du}{2} = \frac{1}{2} \cdot \frac{u^{3/2}}{3/2} + C = \frac{1}{2} \cdot \frac{2}{3}u^{3/2} + C = \frac{1}{3}u^{3/2} + C .
$$

3. Thay lại: $I_1 = \dfrac{1}{3}(2x + 7)^{3/2} + C$.

b)

1. Đặt $u = 4x^2 - 3 \Rightarrow du = 8x\,dx$, đúng bằng phần $8x\,dx$ có sẵn.
2. $I_2 = \int u^5\,du = \dfrac{u^6}{6} + C = \dfrac{(4x^2 - 3)^6}{6} + C$.

c)

1. Đặt $u = \ln x \Rightarrow du = \dfrac{1}{x}\,dx$.
2. $\dfrac{(\ln x)^2}{x}\,dx = (\ln x)^2 \cdot \dfrac{1}{x}\,dx = u^2\,du$.
3. $I_3 = \int u^2\,du = \dfrac{u^3}{3} + C = \dfrac{(\ln x)^3}{3} + C$.

**Lỗi dễ mắc:** a) chọn $\dfrac{2}{3}(2x + 7)^{3/2} + C$ (giống slide in nhầm, quên $\dfrac{1}{2}$); b) đặt $u$ nhưng vẫn để $8x$ trong tích phân; c) quên rằng $\dfrac{1}{x}\,dx$ đã "biến thành" $du$.
:::
::::

::: chu_y
Slide Ví dụ 5a ghi $I_1 = \dfrac{2}{3}(2x + 7)^{3/2} + C$, đây là lỗi in (mất hệ số $\dfrac{1}{2}$). Kiểm tra: đạo hàm của $\dfrac{2}{3}(2x + 7)^{3/2}$ là $\dfrac{2}{3} \cdot \dfrac{3}{2}(2x + 7)^{1/2} \cdot 2 = 2\sqrt{2x + 7}$, gấp đôi hàm lấy tích phân. Đạo hàm của $\dfrac{1}{3}(2x + 7)^{3/2}$ là $\sqrt{2x + 7}$, đúng.
:::

:::: cau Câu 153 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Một nguyên hàm của hàm số $f(x) = \sqrt[3]{(4x + 1)^2}$ là:

::: pa
- A. $\dfrac{2}{3}(4x + 1)^{-1/3}$
- B. $\dfrac{3}{5}(4x + 1)^{5/3}$
- C. $\dfrac{3}{20}(4x + 1)^{5/3}$
- D. $\dfrac{1}{4}(4x + 1)^{-1/3}$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Đổi căn: $\sqrt[3]{(4x + 1)^2} = (4x + 1)^{2/3}$.
2. Đặt $u = 4x + 1 \Rightarrow du = 4\,dx \Rightarrow dx = \dfrac{du}{4}$.
3. Số mũ mới: $\dfrac{2}{3} + 1 = \dfrac{5}{3}$:

$$
\int u^{2/3} \cdot \frac{du}{4} = \frac{1}{4} \cdot \frac{u^{5/3}}{5/3} + C = \frac{1}{4} \cdot \frac{3}{5}u^{5/3} + C = \frac{3}{20}(4x + 1)^{5/3} + C .
$$

4. Kiểm tra: $\left(\dfrac{3}{20}(4x + 1)^{5/3}\right)' = \dfrac{3}{20} \cdot \dfrac{5}{3}(4x + 1)^{2/3} \cdot 4 = (4x + 1)^{2/3}$. Đúng.

**Vì sao các phương án khác sai:**

- A. Số mũ $-\dfrac{1}{3}$ là **trừ** 1 khỏi $\dfrac{2}{3}$: đây là lấy đạo hàm chứ không phải nguyên hàm.
- B. Quên nhân $\dfrac{1}{4}$ do $dx = \dfrac{du}{4}$. Đạo hàm của B là $4(4x + 1)^{2/3}$, gấp 4 lần $f$.
- D. Vừa trừ số mũ (đạo hàm) vừa nhân $\dfrac{1}{4}$, sai.

**Lỗi dễ mắc:** đổi $\sqrt[3]{(4x + 1)^2}$ thành $(4x + 1)^{3/2}$.
:::
::::

:::: cau Câu 154 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Biết $\int x^2 e^{2x^3}\,dx = k e^{2x^3} + C$. Giá trị của $k$ là:

::: pa
- A. $\dfrac{2}{3}$
- B. $\dfrac{1}{2}$
- C. $\dfrac{1}{6}$
- D. $\dfrac{3}{4}$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Chọn $u$ là số mũ của $e$: $u = 2x^3$.
2. $du = 2 \cdot 3x^2\,dx = 6x^2\,dx \Rightarrow x^2\,dx = \dfrac{du}{6}$.
3. $\int x^2 e^{2x^3}\,dx = \int e^{u} \cdot \dfrac{du}{6} = \dfrac{1}{6}e^{u} + C = \dfrac{1}{6}e^{2x^3} + C$.
4. So với $k e^{2x^3} + C$: $k = \dfrac{1}{6}$.

**Cách kiểm tra nhanh bằng đạo hàm:** $\left(k e^{2x^3}\right)' = k \cdot 6x^2 \cdot e^{2x^3}$. Muốn bằng $x^2 e^{2x^3}$ thì $6k = 1 \Rightarrow k = \dfrac{1}{6}$.

**Vì sao các phương án khác sai** ($6k$ phải bằng $1$):

- A. $6 \cdot \dfrac{2}{3} = 4 \ne 1$.
- B. $6 \cdot \dfrac{1}{2} = 3 \ne 1$ (chỉ chia cho hệ số $2$ của số mũ, quên đạo hàm của $x^3$ là $3x^2$).
- D. $6 \cdot \dfrac{3}{4} = 4.5 \ne 1$.

**Lỗi dễ mắc:** tính $du = 2x^2\,dx$ hoặc $du = 3x^2\,dx$ (thiếu một trong hai hệ số $2$ và $3$).
:::
::::

:::: cau Câu 185 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Cho hàm số $f(x)$ có đạo hàm liên tục trên $\mathbb{R}$ và một số giá trị của $f(x)$ được cho trong bảng sau: [bảng số liệu — bản chụp gốc của hệ thống bị lỗi hiển thị, chỉ thấy rõ hai ô ở hàng trên ghi số "2" và "3", các ô còn lại (kể cả toàn bộ hàng dưới, nhiều khả năng là hàng giá trị $f(x)$) không hiển thị số liệu]. Tích phân $\displaystyle\int_1^9 \frac{f'(\sqrt{x})}{\sqrt{x}}\,dx$ bằng

::: pa
- A. $2$
- B. $-1$
- C. $-\dfrac{1}{2}$
- D. $-2$
:::

::: giai
**Đáp án: D** (theo đáp án hệ thống).

Câu này có cận (tích phân xác định, cách tính xem Dạng 6.4.a). Xếp ở đây vì mấu chốt là **đổi biến $u = \sqrt{x}$**.

**Cách giải từng bước:**

1. Đặt $u = \sqrt{x} = x^{1/2}$. Đạo hàm: $du = \dfrac{1}{2}x^{-1/2}\,dx = \dfrac{1}{2\sqrt{x}}\,dx$. Nhân hai vế với 2: $\dfrac{dx}{\sqrt{x}} = 2\,du$.
2. Đổi cận: $x = 1 \Rightarrow u = \sqrt{1} = 1$; $x = 9 \Rightarrow u = \sqrt{9} = 3$.
3. Viết lại (nguyên hàm của $f'(u)$ là $f(u)$):

$$
\int_1^9 \frac{f'(\sqrt{x})}{\sqrt{x}}\,dx = \int_1^3 f'(u) \cdot 2\,du = 2\left[f(u)\right]_1^3 = 2\left[f(3) - f(1)\right] .
$$

4. Thay giá trị trong bảng. Đáp án hệ thống $-2$ ứng với $f(3) - f(1) = -1$, tức $2 \cdot (-1) = -2$.

**Vì sao các phương án khác sai** (với $f(3) - f(1) = -1$):

- A. $2$: lấy $f(1) - f(3)$ (đảo thứ tự cận) nên sai dấu.
- B. $-1$: quên nhân $2$ ở bước 1.
- C. $-\dfrac{1}{2}$: chia cho 2 thay vì nhân 2 (viết nhầm $\dfrac{dx}{\sqrt{x}} = \dfrac{du}{2}$).

**Lỗi dễ mắc:** quên đổi cận, vẫn thay $1$ và $9$ vào $f$ (ra $f(9) - f(1)$, không có trong bảng).
:::
::::

::: chu_y
Bảng số liệu của câu 185 (và câu 222 cùng dạng) bị lỗi hiển thị trong bản chụp hệ thống, chỉ đọc được hai ô "2" và "3". Không tính lại được bằng số từ bảng; đáp án D $= -2$ lấy theo **đáp án hệ thống** (suy ra $f(3) - f(1) = -1$). Phương pháp $2\left[f(3) - f(1)\right]$ thì chắc chắn đúng. Cần xác minh lại khi có ảnh gốc.
:::

:::: cau Câu 195 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Biết $\int x^2 e^{2x^3}\,dx = k e^{2x^3} + C$. Giá trị của $k$ là:

::: pa
- A. $\dfrac{2}{3}$
- B. $\dfrac{1}{2}$
- C. $\dfrac{1}{6}$
- D. $\dfrac{3}{4}$
:::

::: giai
**Đáp án: C.** (Giống hệt câu 154.)

**Cách giải từng bước:**

1. Đặt $u = 2x^3 \Rightarrow du = 6x^2\,dx \Rightarrow x^2\,dx = \dfrac{du}{6}$.
2. $\int e^{u} \cdot \dfrac{du}{6} = \dfrac{1}{6}e^{u} + C = \dfrac{1}{6}e^{2x^3} + C$.
3. Vậy $k = \dfrac{1}{6}$.
4. Kiểm tra ngược: $\left(\dfrac{1}{6}e^{2x^3}\right)' = \dfrac{1}{6} \cdot 6x^2 \cdot e^{2x^3} = x^2 e^{2x^3}$. Đúng.

**Vì sao các phương án khác sai:** đạo hàm của $k e^{2x^3}$ là $6k x^2 e^{2x^3}$; với A được $4x^2 e^{2x^3}$, với B được $3x^2 e^{2x^3}$, với D được $4.5x^2 e^{2x^3}$, đều khác hàm ban đầu.

**Lỗi dễ mắc:** quên chia cho đạo hàm của số mũ, chọn $k = 1$ (không có trong phương án nên dễ hoang mang).
:::
::::

:::: cau Câu 201 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Tích phân $\displaystyle\int \frac{dx}{e^x - 1}$ bằng

::: pa
- A. $\ln(1 - e^x) + C$
- B. $-\ln(1 - e^x) + C$
- C. $\ln(e^x - 1) + C$
- D. Cả ba đáp án trên đều sai.
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Đặt $u = e^x \Rightarrow du = e^x\,dx = u\,dx \Rightarrow dx = \dfrac{du}{u}$.
2. Tích phân thành $\displaystyle\int \frac{du}{u(u - 1)}$.
3. Tách phân thức: $\dfrac{1}{u(u - 1)} = \dfrac{1}{u - 1} - \dfrac{1}{u}$. (Kiểm tra: quy đồng $\dfrac{u - (u - 1)}{u(u - 1)} = \dfrac{1}{u(u - 1)}$.)
4. $\int \left(\dfrac{1}{u - 1} - \dfrac{1}{u}\right) du = \ln \lvert u - 1 \rvert - \ln \lvert u \rvert + C$.
5. Thay $u = e^x$ (và $\ln e^x = x$): kết quả là $\ln \lvert e^x - 1 \rvert - x + C$.
6. Không phương án A, B, C nào có số hạng $-x$, nên chọn D.

**Vì sao các phương án khác sai** (lấy đạo hàm, so với $\dfrac{1}{e^x - 1}$):

- A. $\left(\ln(1 - e^x)\right)' = \dfrac{-e^x}{1 - e^x} = \dfrac{e^x}{e^x - 1}$, thừa thừa số $e^x$ ở tử.
- B. Đạo hàm là $\dfrac{-e^x}{e^x - 1}$, sai cả dấu.
- C. $\left(\ln(e^x - 1)\right)' = \dfrac{e^x}{e^x - 1}$, cũng thừa $e^x$ ở tử. Đây là bẫy: công thức $\int \dfrac{u'}{u}\,dx = \ln \lvert u \rvert$ đòi hỏi tử phải là đạo hàm của mẫu ($e^x$), ở đây tử là $1$.

**Lỗi dễ mắc:** quên đổi $dx = \dfrac{du}{u}$, chỉ viết $\int \dfrac{du}{u - 1}$.
:::
::::

:::: cau Câu 222 · Hệ thống — LTTN Bài 9 · 🖥️ Hệ thống
Cho hàm số $f(x)$ có đạo hàm liên tục trên $\mathbb{R}$ và một số giá trị của $f(x)$ được cho trong bảng sau [bản chụp gốc của hệ thống bị lỗi hiển thị, chỉ thấy rõ hai ô ghi "2" và "3" ở hàng trên (nhiều khả năng là hàng $x = 1, 2, 3$), hàng giá trị $f(x)$ không hiển thị]. Tích phân $\displaystyle\int_1^9 \frac{f'(\sqrt{x})}{\sqrt{x}}\,dx$ bằng

::: pa
- A. $2$
- B. $-1$
- C. $-\dfrac{1}{3}$
- D. $-2$
:::

::: giai
**Đáp án: D** (theo đáp án hệ thống, cùng dạng câu 185, chỉ khác phương án C).

**Cách giải từng bước:**

1. Đặt $u = \sqrt{x} \Rightarrow du = \dfrac{1}{2\sqrt{x}}\,dx \Rightarrow \dfrac{dx}{\sqrt{x}} = 2\,du$.
2. Đổi cận: $x = 1 \Rightarrow u = 1$; $x = 9 \Rightarrow u = 3$.
3. $\displaystyle\int_1^9 \frac{f'(\sqrt{x})}{\sqrt{x}}\,dx = 2\int_1^3 f'(u)\,du = 2\left[f(3) - f(1)\right]$.
4. Theo đáp án hệ thống, kết quả $-2$, ứng với $f(3) - f(1) = -1$.

**Vì sao các phương án khác sai** (với $f(3) - f(1) = -1$):

- A. $2$: sai dấu (lấy $f(1) - f(3)$).
- B. $-1$: quên hệ số $2$.
- C. $-\dfrac{1}{3}$: không ứng với cách tính nào từ $2\left[f(3) - f(1)\right]$; có thể do chia nhầm cho cận trên $3$.

**Lỗi dễ mắc:** quên nhân $2$ khi đổi $\dfrac{dx}{\sqrt{x}} = 2\,du$. (Xem hộp chú ý sau câu 185 về bảng số liệu bị lỗi.)
:::
::::

:::: cau Câu 225 · Hệ thống — LTTN Bài 9 · 🖥️ Hệ thống
Tích phân $\displaystyle\int \frac{dx}{\sqrt{x} + \sqrt{x - 2}} =$

::: pa
- A. $\frac{1}{3}\left[x^{3/2} - (x-2)^{3/2}\right] + C$
- B. $\frac{2}{3}\left[x^{3/2} - (x-2)^{3/2}\right] + C$
- C. $\frac{1}{3}\left[-x^{3/2} + (x-2)^{3/2}\right] + C$
- D. $\frac{2}{3}\left[-x^{3/2} + (x-2)^{3/2}\right] + C$
:::

::: giai
**Đáp án: A.** (Giống câu 188.)

**Cách giải từng bước:**

1. Nhân tử và mẫu với lượng liên hợp $\sqrt{x} - \sqrt{x - 2}$. Mẫu: $(\sqrt{x})^2 - (\sqrt{x - 2})^2 = x - (x - 2) = 2$.
2. Tích phân thành $\displaystyle\int \frac{\sqrt{x} - \sqrt{x - 2}}{2}\,dx = \frac{1}{2}\int \left[x^{1/2} - (x - 2)^{1/2}\right] dx$.
3. Mỗi hạng tử: số mũ $\dfrac{1}{2} + 1 = \dfrac{3}{2}$, chia cho $\dfrac{3}{2}$ tức nhân $\dfrac{2}{3}$:

$$
\frac{1}{2} \cdot \frac{2}{3}\left[x^{3/2} - (x - 2)^{3/2}\right] + C = \frac{1}{3}\left[x^{3/2} - (x - 2)^{3/2}\right] + C .
$$

**Vì sao các phương án khác sai:**

- B. Quên chia cho mẫu $2$.
- C. Sai dấu: hàm lấy tích phân luôn dương nên nguyên hàm phải là hàm tăng; lấy đạo hàm C ra một số âm.
- D. Mắc cả hai lỗi.

**Lỗi dễ mắc:** nhân liên hợp nhưng tính mẫu thành $x + (x - 2) = 2x - 2$.
:::
::::

:::: cau Câu 268 · Đề mẫu 3 — Từ xa · 📘 ĐỀ MẪU
Người ta ước lượng được tốc độ thay đổi giá $p$ (đô-la) của một loại hàng hóa là $\dfrac{dp}{dx} = \dfrac{-120x}{\sqrt{4 + x^2}}$, trong đó $x$ là cầu của người tiêu dùng, đo bằng trăm đơn vị. Giả sử lượng cầu là 300 đơn vị ($x = 3$) khi giá $p = 50$ đô la mỗi đơn vị. Tìm hàm cầu $p(x)$.

::: giai
**Kết quả:** $p(x) = -120\sqrt{4 + x^2} + 50 + 120\sqrt{13}$ (xấp xỉ $-120\sqrt{4 + x^2} + 482.67$).

**Cách giải từng bước:**

1. $p(x) = \displaystyle\int \frac{-120x}{\sqrt{4 + x^2}}\,dx$.
2. Đặt $u = 4 + x^2 \Rightarrow du = 2x\,dx \Rightarrow x\,dx = \dfrac{du}{2}$.
3. Thay vào:

$$
p(x) = \int \frac{-120}{\sqrt{u}} \cdot \frac{du}{2} = -60\int u^{-1/2}\,du = -60 \cdot \frac{u^{1/2}}{1/2} + C = -120\sqrt{u} + C .
$$

4. Thay lại: $p(x) = -120\sqrt{4 + x^2} + C$.
5. Điều kiện $p(3) = 50$: $\sqrt{4 + 9} = \sqrt{13}$, nên $-120\sqrt{13} + C = 50 \Rightarrow C = 50 + 120\sqrt{13}$.
6. Tính gần đúng: $\sqrt{13} \approx 3.6056$, $120 \cdot 3.6056 \approx 432.67$, nên $C \approx 482.67$.
7. Hàm cầu: $p(x) = -120\sqrt{4 + x^2} + 50 + 120\sqrt{13} \approx -120\sqrt{4 + x^2} + 482.67$.

**Lỗi dễ mắc:** quên $x\,dx = \dfrac{du}{2}$ nên ra hệ số $-240$; quên thêm $C$ trước khi thay điều kiện; thay $x = 300$ thay vì $x = 3$.

Bài giải theo kiểu đi thi: xem PDF2.
:::
::::

:::: cau Câu 278 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Người ta ước lượng được tốc độ thay đổi giá $p$ (đô-la) của một loại hàng hóa là $\dfrac{dp}{dx} = \dfrac{-100x}{\sqrt{21 + x^2}}$, trong đó $x$ là cầu của người tiêu dùng (số lượng hàng hóa được mua ở mức giá $p$), đo bằng (trăm) đơn vị. Giả sử lượng cầu là 200 đơn vị ($x = 2$) khi giá $p = 20$ đô la mỗi đơn vị. Hàm cầu $p(x)$ là:

::: pa
- A. $p(x) = -200\sqrt{21 + x^2} + 520$
- B. $p(x) = -100\sqrt{21 + x^2} + 520$
- C. $p(x) = -100\sqrt{21 + x^2} + 460$
- D. $p(x) = -200\sqrt{21 + x^2} + 460$
:::

::: giai
**Đáp án: B.** (Giống câu 156, ở đây giải bằng đổi biến đầy đủ.)

**Cách giải từng bước:**

1. Đặt $u = 21 + x^2 \Rightarrow du = 2x\,dx \Rightarrow x\,dx = \dfrac{du}{2}$.
2. $p(x) = \displaystyle\int \frac{-100}{\sqrt{u}} \cdot \frac{du}{2} = -50\int u^{-1/2}\,du = -50 \cdot 2u^{1/2} + C = -100\sqrt{21 + x^2} + C$.
3. $p(2) = 20$: $-100\sqrt{25} + C = 20 \Rightarrow -500 + C = 20 \Rightarrow C = 520$.
4. $p(x) = -100\sqrt{21 + x^2} + 520$.

**Vì sao các phương án khác sai** (thay $x = 2$, phải ra $20$):

- A. $-1000 + 520 = -480$: hệ số $-200$ do quên chia 2 khi $x\,dx = \dfrac{du}{2}$.
- C. $-500 + 460 = -40$: hằng số sai.
- D. $-1000 + 460 = -540$: sai cả hai.

**Lỗi dễ mắc:** tính $\int u^{-1/2}\,du = \dfrac{u^{1/2}}{2}$ (nhân thay vì chia cho $\dfrac{1}{2}$).
:::
::::

### Lỗi hay gặp

- Quên hệ số khi đổi biến: $u = ax + b$ thì $dx = \dfrac{du}{a}$, phải nhân $\dfrac{1}{a}$ (câu 47, 48a, 153).
- Tính $du$ thiếu hệ số: $u = 2x^3$ thì $du = 6x^2\,dx$, không phải $2x^2\,dx$ (câu 154, 195).
- Đặt $u$ xong nhưng vẫn để lại $x$ trong tích phân; quên thay $u$ trở lại theo $x$ ở cuối.
- Tưởng $\int \dfrac{1}{u}\,dx = \ln \lvert u \rvert$ với mọi $u$: chỉ đúng khi tử là đạo hàm của mẫu (bẫy câu 201).
- Đổi biến trong tích phân có cận mà quên đổi cận (câu 185, 222).
- Nhầm lấy đạo hàm (trừ số mũ) thay vì nguyên hàm (cộng số mũ), như phương án A, D câu 153.

::: luyen Luyện thêm dạng 6.3 (bài biên soạn)
**Bài 1.** $\int (5x + 2)^4\,dx$ bằng

- A. $\dfrac{(5x + 2)^5}{25} + C$
- B. $\dfrac{(5x + 2)^5}{5} + C$
- C. $20(5x + 2)^3 + C$
- D. $\dfrac{(5x + 2)^5}{20} + C$

*Đáp án A.* $u = 5x + 2$, $dx = \dfrac{du}{5}$: $\dfrac{1}{5} \cdot \dfrac{u^5}{5} = \dfrac{(5x + 2)^5}{25}$. B quên $\dfrac{1}{5}$; C là đạo hàm; D chia nhầm $5 \cdot 4$.

**Bài 2.** $\displaystyle\int \frac{x}{x^2 + 3}\,dx$ bằng

- A. $\dfrac{1}{2}\ln(x^2 + 3) + C$
- B. $\ln(x^2 + 3) + C$
- C. $2\ln(x^2 + 3) + C$
- D. $\dfrac{x^2}{2}\ln(x^2 + 3) + C$

*Đáp án A.* $u = x^2 + 3$, $du = 2x\,dx$, $x\,dx = \dfrac{du}{2}$: $\dfrac{1}{2}\int \dfrac{du}{u} = \dfrac{1}{2}\ln \lvert u \rvert$ (và $x^2 + 3$ luôn dương). B quên $\dfrac{1}{2}$, C nhân 2 thay vì chia 2.
:::

## Dạng 6.4.a. Tính tích phân xác định bằng định lý cơ bản (thuộc chủ đề 6.4)

Chủ đề 6.4 của ngân hàng (22 câu) gồm bốn kiểu câu khác nhau nên tách thành bốn dạng nhỏ: 6.4.a tính tích phân có cận, 6.4.b diện tích dưới đường cong, 6.4.c dùng tính chất khi đề cho sẵn giá trị tích phân, 6.4.d hai câu nâng cao.

::: kien_thuc
**Tích phân xác định** $\int_a^b f(x)\,dx$ (có hai **cận**: $a$ là cận dưới, $b$ là cận trên) là **một con số**, không phải một hàm, không có $+ C$.

**Ý nghĩa hình học:** khi $f(x) \ge 0$ trên đoạn $[a;\, b]$, tích phân bằng **diện tích** miền nằm dưới đồ thị $y = f(x)$, trên trục hoành, giữa hai đường thẳng đứng $x = a$ và $x = b$. Bài giảng xây dựng nó bằng cách chia đoạn $[a;\, b]$ thành $n$ đoạn nhỏ, dựng các hình chữ nhật rồi cộng diện tích (tổng Riemann). Càng nhiều hình chữ nhật thì tổng càng gần diện tích thật; khi $n \to +\infty$ thì tổng tiến tới đúng tích phân.

**Cách tính trong thực tế (định lý cơ bản của giải tích):** không cần cộng hình chữ nhật. Chỉ cần tìm một nguyên hàm $F$ (như Dạng 6.1, bỏ $C$), rồi lấy **giá trị tại cận trên trừ giá trị tại cận dưới**.

Ví dụ số nhỏ: $\int_1^3 2x\,dx$. Nguyên hàm $F(x) = x^2$. $F(3) = 9$, $F(1) = 1$. Kết quả $9 - 1 = 8$.

**Tích phân xác định có thể âm** khi đồ thị nằm dưới trục hoành (xem Ví dụ 9b). Khi đó nó không phải là diện tích.
:::

![Tổng Riemann](../hinh/b06-riemann.png)

*Nhìn vào đâu: các cột cam là hình chữ nhật xấp xỉ diện tích dưới đường cong. Với 6 cột tổng là $5.370$, với 24 cột tổng là $4.836$, càng gần diện tích thật $\frac{14}{3} \approx 4.667$. Tích phân xác định chính là giới hạn của tổng này.*

::: cong_thuc
**Định lý cơ bản của giải tích:** $f$ liên tục trên $[a;\, b]$, $F$ là một nguyên hàm của $f$ thì

$$
\int_a^b f(x)\,dx = F(x)\Big|_a^b = F(b) - F(a)
$$

- $F(x)\Big|_a^b$ đọc là "$F(x)$ lấy từ $a$ đến $b$", chỉ là cách viết gọn của $F(b) - F(a)$.
- Luôn là **cận trên trừ cận dưới**.

**Đổi biến trong tích phân xác định** (bài giảng, hai cách):

- Cách 1: tìm nguyên hàm theo $x$ (đổi biến xong thay $u$ lại theo $x$), rồi thay cận $a$, $b$.
- Cách 2: đặt $u = g(x)$ và **đổi cận**: $x = a \Rightarrow u = g(a)$, $x = b \Rightarrow u = g(b)$, rồi tính luôn theo $u$:

$$
\int_a^b f(g(x))\,g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du
$$

**Các giá trị hay dùng:** $e^0 = 1$, $\ln 1 = 0$, $\ln\dfrac{1}{4} = -\ln 4 = -2\ln 2$, $\sqrt{1} = 1$.
:::

::: nhan_dien
- **Từ khóa:** dấu $\int$ có hai cận; "tính tích phân xác định"; "biết tích phân bằng … tìm $a$"; "biết tích phân $= a e^{-3} + b e^{-6} + \ldots$, tính $a + b$".
- **Đề yêu cầu:** một con số; hoặc tìm cận; hoặc tìm hệ số.
- **Phương pháp:** nguyên hàm rồi thay cận; nếu hàm phức tạp thì đổi biến và đổi cận.
- **Các bước:**
  1. Tìm một nguyên hàm $F(x)$ (không cần $+ C$).
  2. Tính $F(b)$ (thay cận trên).
  3. Tính $F(a)$ (thay cận dưới), cẩn thận $e^0 = 1$, $\ln 1 = 0$.
  4. Lấy $F(b) - F(a)$, chú ý dấu trừ đứng trước cả ngoặc.
  5. Nếu đề hỏi cận $a$: viết kết quả theo $a$, cho bằng số đã biết, giải phương trình.
:::

::: vi_du
**Ví dụ 1 (dễ).** $\int_0^2 (3x^2 + 2)\,dx$. Nguyên hàm $F(x) = x^3 + 2x$. $F(2) = 8 + 4 = 12$, $F(0) = 0$. Kết quả $12 - 0 = 12$.

**Ví dụ 2 (có $e$).** $\int_0^1 e^{2x}\,dx$. Nguyên hàm $\dfrac{e^{2x}}{2}$. Kết quả $\dfrac{e^2}{2} - \dfrac{e^0}{2} = \dfrac{e^2}{2} - \dfrac{1}{2} = \dfrac{e^2 - 1}{2} \approx 3.19$.

**Ví dụ 3 (tìm cận).** Tìm $b \ge 0$ để $\int_0^b 2x\,dx = 9$. Ta có $\int_0^b 2x\,dx = b^2 - 0 = b^2$. Giải $b^2 = 9 \Rightarrow b = 3$ (lấy $b \ge 0$).

(tài liệu biên soạn)
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 6.4.a (6 câu)

:::: cau Câu 52 · Ví dụ 9, Bài 6 · 📖 Ví dụ bài giảng
Tính các tích phân xác định:

- a) $I_1 = \int_0^1 (e^{-x} + \sqrt{x})\,dx$
- b) $I_2 = \int_1^4 \left(\dfrac{1}{x} - x^2\right) dx$

::: giai
**Kết quả:** a) $I_1 = \dfrac{5}{3} - \dfrac{1}{e} \approx 1.2988$; b) $I_2 = \ln 4 - 21 \approx -19.6137$.

**Cách giải từng bước:**

a)

1. Nguyên hàm: $\int e^{-x}\,dx = \dfrac{e^{-x}}{-1} = -e^{-x}$; $\int x^{1/2}\,dx = \dfrac{2}{3}x^{3/2}$. Vậy $F(x) = -e^{-x} + \dfrac{2}{3}x^{3/2}$.
2. Cận trên: $F(1) = -e^{-1} + \dfrac{2}{3} = -\dfrac{1}{e} + \dfrac{2}{3}$.
3. Cận dưới: $F(0) = -e^{0} + 0 = -1$.
4. Trừ:

$$
I_1 = \left(-\frac{1}{e} + \frac{2}{3}\right) - (-1) = \frac{2}{3} + 1 - \frac{1}{e} = \frac{5}{3} - \frac{1}{e} \approx 1.6667 - 0.3679 = 1.2988 .
$$

b)

1. Nguyên hàm: $\int \dfrac{1}{x}\,dx = \ln \lvert x \rvert$; $\int x^2\,dx = \dfrac{x^3}{3}$. Vậy $F(x) = \ln \lvert x \rvert - \dfrac{x^3}{3}$.
2. $F(4) = \ln 4 - \dfrac{64}{3}$.
3. $F(1) = \ln 1 - \dfrac{1}{3} = 0 - \dfrac{1}{3} = -\dfrac{1}{3}$.
4. Trừ:

$$
I_2 = \left(\ln 4 - \frac{64}{3}\right) - \left(-\frac{1}{3}\right) = \ln 4 - \frac{63}{3} = \ln 4 - 21 \approx 1.3863 - 21 = -19.6137 .
$$

5. Kết quả âm vì trên $[1;\, 4]$ hàm $\dfrac{1}{x} - x^2$ âm (xem hình).

**Lỗi dễ mắc:** a) cho $e^0 = 0$ nên $F(0) = 0$, ra $\dfrac{2}{3} - \dfrac{1}{e}$; b) quên $\ln 1 = 0$ hoặc trừ $-\dfrac{1}{3}$ thành trừ $\dfrac{1}{3}$.
:::
::::

![Ví dụ 9b tích phân âm](../hinh/b06-vd9b-tich-phan-am.png)

*Nhìn vào đâu: trên đoạn từ 1 đến 4, đường cong nằm hoàn toàn dưới trục hoành (vùng đỏ), nên tích phân âm. Tích phân xác định là "diện tích có dấu": phần dưới trục mang dấu trừ.*

:::: cau Câu 54 · Ví dụ 11, Bài 6 · 📖 Ví dụ bài giảng
Tính các tích phân:

- a) $\int_0^1 8x(x^2 + 1)^3\,dx$
- b) $\displaystyle\int_{1/4}^{2} \frac{\ln x}{x}\,dx$

::: giai
**Kết quả:** a) $15$; b) $\approx -0.721$ (đúng bằng $-\dfrac{3}{2}(\ln 2)^2$).

**Cách giải từng bước:**

a) (cách 1: tìm nguyên hàm theo $x$ rồi thay cận)

1. Đặt $u = x^2 + 1 \Rightarrow du = 2x\,dx \Rightarrow 8x\,dx = 4\,du$.
2. Nguyên hàm: $\int 8x(x^2 + 1)^3\,dx = \int 4u^3\,du = u^4 + C = (x^2 + 1)^4 + C$.
3. Thay cận theo $x$:

$$
(x^2 + 1)^4\Big|_0^1 = (1 + 1)^4 - (0 + 1)^4 = 16 - 1 = 15 .
$$

b) (cách 2: đổi cận)

1. Đặt $u = \ln x \Rightarrow du = \dfrac{1}{x}\,dx$.
2. Đổi cận: $x = \dfrac{1}{4} \Rightarrow u = \ln\dfrac{1}{4}$; $x = 2 \Rightarrow u = \ln 2$.
3. Tích phân thành:

$$
\int_{\ln(1/4)}^{\ln 2} u\,du = \frac{u^2}{2}\Big|_{\ln(1/4)}^{\ln 2} = \frac{1}{2}(\ln 2)^2 - \frac{1}{2}\left(\ln\frac{1}{4}\right)^2 .
$$

4. Thay số: $\ln 2 \approx 0.6931$, $(\ln 2)^2 \approx 0.4805$; $\ln\dfrac{1}{4} \approx -1.3863$, bình phương $\approx 1.9218$.
5. Kết quả: $\dfrac{1}{2} \cdot 0.4805 - \dfrac{1}{2} \cdot 1.9218 \approx 0.2402 - 0.9609 = -0.7207 \approx -0.721$.
6. Cách gọn hơn: $\ln\dfrac{1}{4} = -2\ln 2$ nên $\left(\ln\dfrac{1}{4}\right)^2 = 4(\ln 2)^2$, kết quả $= \dfrac{1}{2}(\ln 2)^2 (1 - 4) = -\dfrac{3}{2}(\ln 2)^2$.

**Lỗi dễ mắc:** a) quên hệ số 4 ($8x\,dx = 4\,du$) nên ra $\dfrac{15}{4}$; quên trừ $(0 + 1)^4 = 1$ nên ra $16$. b) Đổi sang $u$ nhưng vẫn dùng cận $\dfrac{1}{4}$ và $2$.
:::
::::

:::: cau Câu 155 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Biết $\displaystyle\int_1^2 \left(e^{-3x} + \frac{1}{\sqrt{x}}\right) dx = a e^{-3} + b e^{-6} + 2\sqrt{2} - 2$. Giá trị $a + b$ là:

::: pa
- A. $\dfrac{1}{2}$
- B. $0$
- C. $2$
- D. $\dfrac{3}{4}$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Phần mũ: nguyên hàm của $e^{-3x}$ là $-\dfrac{1}{3}e^{-3x}$.

$$
\left[-\frac{1}{3}e^{-3x}\right]_1^2 = -\frac{1}{3}e^{-6} - \left(-\frac{1}{3}e^{-3}\right) = \frac{1}{3}e^{-3} - \frac{1}{3}e^{-6} .
$$

2. Phần căn: $\dfrac{1}{\sqrt{x}} = x^{-1/2}$, nguyên hàm $2x^{1/2} = 2\sqrt{x}$. $\left[2\sqrt{x}\right]_1^2 = 2\sqrt{2} - 2$ (khớp với phần còn lại của đề).
3. So sánh hệ số: $a = \dfrac{1}{3}$ (đi với $e^{-3}$), $b = -\dfrac{1}{3}$ (đi với $e^{-6}$).
4. $a + b = \dfrac{1}{3} - \dfrac{1}{3} = 0$.

**Vì sao các phương án khác sai:** A, C, D không ra từ phép tính đúng. Để ý: nếu nhầm hệ số (ví dụ nhân $-3$ thay vì chia $-3$) thì $a$ và $b$ vẫn bằng nhau, ngược dấu, tổng vẫn $0$; chỉ khi nhầm dấu riêng một hạng tử mới ra số khác, như $\dfrac{2}{3}$ (không có trong phương án).

**Lỗi dễ mắc:** trừ ngược ($F(1) - F(2)$) nên ra $a = -\dfrac{1}{3}$, $b = \dfrac{1}{3}$; ghép nhầm $a$ với $e^{-6}$.
:::
::::

:::: cau Câu 212 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Biết $\displaystyle\int_1^2 \left(e^{-3x} + \frac{1}{\sqrt{x}}\right) dx = a e^{-3} + b e^{-6} + 2\sqrt{2} - 2$. Giá trị $a + b$ là:

::: pa
- A. $\dfrac{1}{2}$
- B. $0$
- C. $2$
- D. $\dfrac{3}{4}$
:::

::: giai
**Đáp án: B.** (Giống hệt câu 155.)

**Cách giải từng bước:**

1. $\int e^{-3x}\,dx = -\dfrac{1}{3}e^{-3x}$, nên $\left[-\dfrac{1}{3}e^{-3x}\right]_1^2 = -\dfrac{1}{3}e^{-6} + \dfrac{1}{3}e^{-3}$.
2. $\int \dfrac{1}{\sqrt{x}}\,dx = 2\sqrt{x}$, nên $\left[2\sqrt{x}\right]_1^2 = 2\sqrt{2} - 2$.
3. Tổng: $\dfrac{1}{3}e^{-3} - \dfrac{1}{3}e^{-6} + 2\sqrt{2} - 2$, nên $a = \dfrac{1}{3}$, $b = -\dfrac{1}{3}$.
4. $a + b = 0$.

**Vì sao các phương án khác sai:** $\dfrac{1}{2}$, $2$, $\dfrac{3}{4}$ không ứng với cách tính nào đúng; $a$ và $b$ luôn đối nhau vì cùng đến từ một hạng tử $-\dfrac{1}{3}e^{-3x}$ thay hai cận.

**Lỗi dễ mắc:** viết $b = +\dfrac{1}{3}$ do quên dấu trừ khi thay cận trên.
:::
::::

:::: cau Câu 303 · Đề thi thật 29/11/2026 — mã 26723 câu 8 · ⭐ ĐỀ THẬT
Biết rằng tích phân $\displaystyle\int_1^a \left(-\frac{3}{x^2}\right) dx = 3$ với $a$ là một giá trị dương. Khi đó, $a$ có giá trị là:

::: pa
- A. $\dfrac{2}{3}$
- B. $\dfrac{2}{5}$
- C. $\dfrac{1}{2}$
- D. $\dfrac{3}{4}$
:::

::: giai
**Đáp án: C.** (Khớp đáp án tham khảo của trung tâm luyện thi.)

**Cách giải từng bước:**

1. Viết $-\dfrac{3}{x^2} = -3x^{-2}$. Số mũ mới $-2 + 1 = -1$:

$$
\int -3x^{-2}\,dx = -3 \cdot \frac{x^{-1}}{-1} = 3x^{-1} = \frac{3}{x} .
$$

   Kiểm tra: $\left(\dfrac{3}{x}\right)' = -\dfrac{3}{x^2}$. Đúng.
2. Thay cận: $\left[\dfrac{3}{x}\right]_1^a = \dfrac{3}{a} - \dfrac{3}{1} = \dfrac{3}{a} - 3$.
3. Giải $\dfrac{3}{a} - 3 = 3 \Rightarrow \dfrac{3}{a} = 6 \Rightarrow a = \dfrac{3}{6} = \dfrac{1}{2}$.

**Vì sao các phương án khác sai** (thay vào $\dfrac{3}{a} - 3$, phải bằng $3$):

- A. $\dfrac{3}{2/3} - 3 = 4.5 - 3 = 1.5$.
- B. $\dfrac{3}{2/5} - 3 = 7.5 - 3 = 4.5$.
- D. $\dfrac{3}{3/4} - 3 = 4 - 3 = 1$.

**Lỗi dễ mắc:** lấy nguyên hàm sai dấu thành $-\dfrac{3}{x}$, ra phương trình $3 - \dfrac{3}{a} = 3$ vô nghiệm; thấy $a$ nhỏ hơn 1 (cận trên nhỏ hơn cận dưới) thì hoang mang, nhưng định lý cơ bản vẫn áp dụng bình thường.
:::
::::

:::: cau Câu 313 · Đề thi thật 29/11/2026 — mã 26724 câu 8 · ⭐ ĐỀ THẬT
Biết rằng tích phân $\displaystyle\int_1^a \left(-\frac{3}{x^2}\right) dx = 2$ với $a$ là một giá trị dương. Khi đó, $a$ có giá trị là:

::: pa
- A. $\dfrac{2}{5}$
- B. $\dfrac{1}{2}$
- C. $\dfrac{3}{5}$
- D. $\dfrac{3}{4}$
:::

::: giai
**Đáp án: C.** (Khớp đáp án tham khảo của trung tâm luyện thi; cùng dạng câu 303, chỉ đổi vế phải.)

**Cách giải từng bước:**

1. Nguyên hàm của $-\dfrac{3}{x^2}$ là $\dfrac{3}{x}$ (như câu 303).
2. $\left[\dfrac{3}{x}\right]_1^a = \dfrac{3}{a} - 3$.
3. Giải $\dfrac{3}{a} - 3 = 2 \Rightarrow \dfrac{3}{a} = 5 \Rightarrow a = \dfrac{3}{5}$.

**Vì sao các phương án khác sai** (thay vào $\dfrac{3}{a} - 3$, phải bằng $2$):

- A. $7.5 - 3 = 4.5$.
- B. $6 - 3 = 3$ (đây là đáp án của mã 26723, vế phải bằng 3).
- D. $4 - 3 = 1$.

**Lỗi dễ mắc:** nhớ máy móc đáp án $\dfrac{1}{2}$ của mã đề kia; giải $\dfrac{3}{a} = 5$ thành $a = \dfrac{5}{3}$ (đảo ngược phân số).
:::
::::

### Lỗi hay gặp

- Trừ ngược: lấy $F(a) - F(b)$ thay vì $F(b) - F(a)$.
- Cho $e^0 = 0$ hoặc $\ln 1 = 1$ (đúng là $e^0 = 1$, $\ln 1 = 0$).
- Thay cận vào hàm $f$ thay vì vào nguyên hàm $F$.
- Đổi biến theo cách 2 mà không đổi cận.
- Trừ một ngoặc có dấu âm: $\left(\ldots\right) - \left(-\dfrac{1}{3}\right) = \ldots + \dfrac{1}{3}$.
- Câu tìm cận: lấy nguyên hàm sai dấu (đề thật 29/11/2026 cài đúng bẫy này).

::: luyen Luyện thêm dạng 6.4.a (bài biên soạn)
**Bài 1.** $\int_0^2 (3x^2 - 2x + 1)\,dx$ bằng

- A. $6$
- B. $8$
- C. $14$
- D. $4$

*Đáp án A.* $F(x) = x^3 - x^2 + x$; $F(2) = 8 - 4 + 2 = 6$; $F(0) = 0$. B là thay cận vào $f$: $f(2) - f(0) = 9 - 1 = 8$; C là sai dấu $x^2$: $8 + 4 + 2 = 14$.

**Bài 2.** Biết $\int_1^a 2x\,dx = 8$ với $a$ dương. Khi đó $a$ bằng

- A. $3$
- B. $2$
- C. $\sqrt{8}$
- D. $4$

*Đáp án A.* $\left[x^2\right]_1^a = a^2 - 1 = 8 \Rightarrow a^2 = 9 \Rightarrow a = 3$. C là quên trừ $F(1) = 1$.
:::

## Dạng 6.4.b. Diện tích dưới đường cong (thuộc chủ đề 6.4)

::: kien_thuc
Nếu $f(x) \ge 0$ (đồ thị nằm trên trục hoành) trên đoạn $[a;\, b]$ thì diện tích miền dưới đồ thị bằng $\int_a^b f(x)\,dx$.

Ví dụ số nhỏ: miền dưới đường thẳng $y = 2$ từ $x = 0$ đến $x = 3$ là hình chữ nhật $3 \times 2 = 6$. Tích phân cho cùng kết quả: $\int_0^3 2\,dx = 2 \cdot 3 - 0 = 6$.

**Ba điều cần chú ý:**

- **Đơn vị:** nếu $x$ và $y$ đều đo bằng trăm feet thì một ô đơn vị là $100 \times 100 = 10\,000$ feet vuông.
- **Dùng hình học khi được:** $y = \sqrt{4 - x^2}$ là nửa trên đường tròn bán kính 2 (vì $y^2 = 4 - x^2 \Rightarrow x^2 + y^2 = 4$). Diện tích hình tròn bán kính $R$ là $\pi R^2$.
- **Phần nằm dưới trục hoành:** tích phân của phần đó âm, nhưng **diện tích luôn dương**. Khi đồ thị có phần trên, phần dưới trục, phải tách ra và lấy giá trị dương của từng phần rồi cộng.
:::

::: cong_thuc
$$
S = \int_a^b f(x)\,dx \qquad (f(x) \ge 0 \text{ trên } [a;\, b])
$$

$$
S = \int_a^b \lvert f(x) \rvert\,dx \qquad (\text{trường hợp tổng quát})
$$

- $S$: diện tích; $a$, $b$: hai cận theo trục hoành.
- Với $\sqrt{x}$ nhân một ngoặc: **khai triển trước**, $\sqrt{x}(x + 2) = x^{3/2} + 2x^{1/2}$.
- Lũy thừa hay gặp: $4^{3/2} = (\sqrt{4})^3 = 8$; $4^{5/2} = (\sqrt{4})^5 = 32$; $1^{\text{bất kỳ}} = 1$.
:::

::: nhan_dien
- **Từ khóa:** "diện tích của miền phẳng nằm bên dưới đường cong", "diện tích hình phẳng giới hạn bởi … và $y = 0$", "diện tích thửa đất".
- **Đề yêu cầu:** một số dương (có thể kèm đổi đơn vị).
- **Phương pháp:** tích phân xác định (Dạng 6.4.a), hoặc công thức hình học (hình thang, hình tròn).
- **Các bước:**
  1. Xác định hàm $f$ và hai cận (nếu đề chỉ cho "giới hạn bởi đường cong và $y = 0$" thì cận là các giao điểm với trục hoành, có thể là vô cùng).
  2. Kiểm tra dấu của $f$ trên đoạn; nếu có phần âm thì tách.
  3. Khai triển, đổi căn về lũy thừa, tìm nguyên hàm.
  4. Thay cận, trừ.
  5. Đổi đơn vị nếu cần.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Diện tích dưới $y = x^2 + 1$ trên $[0;\, 3]$.

1. $f(x) = x^2 + 1 > 0$ trên cả đoạn.
2. Nguyên hàm $F(x) = \dfrac{x^3}{3} + x$.
3. $F(3) = 9 + 3 = 12$; $F(0) = 0$.
4. $S = 12$.
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 6.4.b (8 câu)

:::: cau Câu 50 · Ví dụ 7, Bài 6 · 📖 Ví dụ bài giảng
Giả sử một đại lý bất động sản muốn tính diện tích một thửa đất có chiều rộng 100 feet, thửa đất bị bao bởi đường phố ở 3 mặt, mặt thứ tư tiếp giáp với một con sông. Đại lý xác định rằng, nếu hệ trục tọa độ được thiết lập như trong Hình 4.4 thì con sông có thể mô tả bởi đường cong $y = x^3 + 1$, với $x$ và $y$ được đo theo đơn vị trăm feet. (Hình 4.4: miền dưới đường cong $y = x^3 + 1$ từ $x = 0$ đến $x = 1$.)

::: giai
**Kết quả:** diện tích thửa đất là $12\,500$ feet vuông (bài giảng viết 12,500 ft vuông).

**Cách giải từng bước:**

1. Chiều rộng 100 feet $= 1$ trăm feet, nên $x$ chạy từ $0$ đến $1$. Hàm $f(x) = x^3 + 1 > 0$.
2. Diện tích (theo đơn vị trăm feet nhân trăm feet):

$$
S = \int_0^1 (x^3 + 1)\,dx = \left(\frac{x^4}{4} + x\right)\Big|_0^1 = \left(\frac{1}{4} + 1\right) - 0 = \frac{5}{4} = 1.25 .
$$

3. Đổi đơn vị: một đơn vị diện tích là $100 \times 100 = 10\,000$ feet vuông. $1.25 \times 10\,000 = 12\,500$.

**Lỗi dễ mắc:** trả lời $1.25$ feet vuông (quên đổi đơn vị), hoặc $125$ feet vuông (chỉ nhân 100 một lần).
:::
::::

![Ví dụ 7 thửa đất](../hinh/b06-vd7-thua-dat.png)

*Nhìn vào đâu: vùng cam là thửa đất, phía trên là bờ sông $y = x^3 + 1$, hai bên là $x = 0$ và $x = 1$, dưới là trục hoành. Hai trục đều đo bằng trăm feet nên diện tích $1.25$ phải nhân $10\,000$.*

:::: cau Câu 51 · Ví dụ 8, Bài 6 · 📖 Ví dụ bài giảng
Sử dụng định lý cơ bản của giải tích để tìm diện tích của miền nằm dưới đường thẳng $y = 2x + 1$ trên đoạn $1 \le x \le 3$.

::: giai
**Kết quả:** $S = 10$ (đơn vị diện tích).

**Cách giải từng bước:**

1. Trên $[1;\, 3]$, $f(x) = 2x + 1 > 0$ và liên tục, nên $S = \int_1^3 (2x + 1)\,dx$.
2. Nguyên hàm: $F(x) = x^2 + x$.
3. $F(3) = 9 + 3 = 12$; $F(1) = 1 + 1 = 2$.
4. $S = 12 - 2 = 10$.
5. Kiểm tra bằng hình học: miền là hình thang có hai đáy $f(1) = 3$, $f(3) = 7$, chiều cao $3 - 1 = 2$: $\dfrac{(3 + 7) \cdot 2}{2} = 10$. Khớp.

**Lỗi dễ mắc:** tính $F(3)$ rồi quên trừ $F(1)$ (ra 12).
:::
::::

![Ví dụ 8 hình thang](../hinh/b06-vd8-hinh-thang.png)

*Nhìn vào đâu: miền dưới đường thẳng là một hình thang với hai cạnh đứng dài $3$ và $7$. Công thức hình thang và tích phân cho cùng kết quả $10$.*

:::: cau Câu 157 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Diện tích của miền phẳng nằm bên dưới đường cong $f(x) = \sqrt{x}(x + 2)$ trên đoạn $0 \le x \le 1$ là:

::: pa
- A. $\dfrac{26}{15}$
- B. $\dfrac{13}{5}$
- C. $2$
- D. $\dfrac{30}{9}$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Khai triển: $\sqrt{x}(x + 2) = x^{1/2} \cdot x + 2x^{1/2} = x^{3/2} + 2x^{1/2}$.
2. Nguyên hàm từng hạng tử:
   - $\int x^{3/2}\,dx = \dfrac{x^{5/2}}{5/2} = \dfrac{2}{5}x^{5/2}$;
   - $\int 2x^{1/2}\,dx = 2 \cdot \dfrac{2}{3}x^{3/2} = \dfrac{4}{3}x^{3/2}$.
3. Thay cận: tại $x = 1$ được $\dfrac{2}{5} + \dfrac{4}{3}$; tại $x = 0$ được $0$.
4. Quy đồng mẫu 15: $\dfrac{2}{5} + \dfrac{4}{3} = \dfrac{6}{15} + \dfrac{20}{15} = \dfrac{26}{15} \approx 1.733$.

**Vì sao các phương án khác sai:**

- B. $\dfrac{13}{5} = 2.6$: không ứng với phép tính đúng (lớn hơn kết quả đúng, thường do quy đồng hoặc khai triển sai).
- C. $2$: lấy nguyên hàm của $\sqrt{x}$ là $\dfrac{2}{3}x^{3/2}$ rồi nhân nguyên ngoặc $(x + 2)$, tại $x = 1$ được $\dfrac{2}{3} \cdot 3 = 2$. Sai vì không được lấy tích phân từng thừa số của một tích.
- D. $\dfrac{30}{9} = \dfrac{10}{3}$: không ứng với phép tính đúng (có thể do quy đồng sai).

**Lỗi dễ mắc:** không khai triển mà nhân hai nguyên hàm; quên hệ số 2 khi khai triển.
:::
::::

![Câu 157 và 282](../hinh/b06-c157-can-x.png)

*Nhìn vào đâu: vùng cam nằm trong hình chữ nhật rộng 1, cao 3 (đỉnh đường cong tại $(1;\, 3)$), và chiếm khoảng hơn một nửa hình chữ nhật đó, nên đáp số khoảng $1.7$ là hợp lý.*

:::: cau Câu 162 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Giá trị của tích phân $\int_0^2 \sqrt{4 - x^2}\,dx$ là

::: pa
- A. $4\pi$
- B. $\pi$
- C. $8\pi$
- D. $\dfrac{\pi}{2}$
:::

::: giai
**Đáp án: B.**

**Cách giải từng bước:**

1. Đặt $y = \sqrt{4 - x^2}$ ($y \ge 0$). Bình phương: $y^2 = 4 - x^2 \Rightarrow x^2 + y^2 = 4$. Đây là đường tròn tâm gốc tọa độ, bán kính $R = 2$; vì $y \ge 0$ nên chỉ lấy nửa trên.
2. Cận từ $x = 0$ đến $x = 2$ cắt nửa hình tròn đó thành một phần tư hình tròn (góc phần tư thứ nhất).
3. Diện tích cả hình tròn: $\pi R^2 = \pi \cdot 4 = 4\pi$.
4. Một phần tư: $\dfrac{4\pi}{4} = \pi$.

**Vì sao các phương án khác sai:**

- A. $4\pi$: diện tích cả hình tròn.
- C. $8\pi$: nhầm bán kính hoặc nhân đôi hình tròn.
- D. $\dfrac{\pi}{2}$: dùng $\pi R$ thay vì $\pi R^2$ rồi chia 4 ($\dfrac{2\pi}{4}$).

**Lỗi dễ mắc:** cố tìm nguyên hàm của $\sqrt{4 - x^2}$ (không làm được bằng các quy tắc của bài này); lấy nửa hình tròn ($2\pi$).
:::
::::

![Một phần tư hình tròn](../hinh/b06-c162-phan-tu-tron.png)

*Nhìn vào đâu: đường cong là nửa trên đường tròn bán kính 2; vùng cam từ $x = 0$ đến $x = 2$ đúng là một phần tư hình tròn, diện tích $\frac{4\pi}{4} = \pi$.*

:::: cau Câu 223 · Hệ thống — LTTN Bài 9 · 🖥️ Hệ thống
Giá trị của tích phân $\int_0^2 \sqrt{4 - x^2}\,dx$ là

::: pa
- A. $4\pi$
- B. $\pi$
- C. $8\pi$
- D. $\dfrac{\pi}{2}$
:::

::: giai
**Đáp án: B.** (Giống hệt câu 162.)

**Cách giải từng bước:**

1. $y = \sqrt{4 - x^2}$ là nửa trên đường tròn $x^2 + y^2 = 4$, bán kính $R = 2$.
2. Lấy $x$ từ $0$ đến $2$ là một phần tư hình tròn.
3. Diện tích: $\dfrac{1}{4} \cdot \pi \cdot 2^2 = \dfrac{4\pi}{4} = \pi$.

**Vì sao các phương án khác sai:** A là cả hình tròn; C gấp đôi cả hình tròn; D dùng $\pi R$ thay $\pi R^2$.

**Lỗi dễ mắc:** cho $R = 4$ (nhầm $R^2 = 4$ thành $R = 4$), ra $4\pi$.
:::
::::

:::: cau Câu 226 · Hệ thống — LTTN Bài 9 · 🖥️ Hệ thống
Diện tích của hình phẳng giới hạn bởi đường cong $y = x e^{-x^2}$ và đường thẳng $y = 0$ là:

::: pa
- A. $2$
- B. $0$
- C. $-1$
- D. $1$
:::

::: giai
**Đáp án: D.**

Câu này dùng tích phân có cận vô cùng (tích phân suy rộng, học kỹ ở Bài 9). Ở đây chỉ cần hiểu: $\int_0^{+\infty}$ là giới hạn của $\int_0^{t}$ khi $t$ rất lớn.

**Cách giải từng bước:**

1. Đường cong cắt trục hoành ($y = 0$) chỉ tại $x = 0$ (vì $e^{-x^2}$ luôn dương). Với $x > 0$ thì $y > 0$; với $x < 0$ thì $y < 0$. Hai mảnh đối xứng nhau qua gốc tọa độ, kéo dài ra vô cùng nhưng sát dần trục hoành.
2. Diện tích = 2 lần diện tích mảnh bên phải: $S = 2\int_0^{+\infty} x e^{-x^2}\,dx$.
3. Đặt $u = x^2 \Rightarrow du = 2x\,dx \Rightarrow x\,dx = \dfrac{du}{2}$. Đổi cận: $x = 0 \Rightarrow u = 0$; $x \to +\infty \Rightarrow u \to +\infty$.

$$
\int_0^{+\infty} x e^{-x^2}\,dx = \frac{1}{2}\int_0^{+\infty} e^{-u}\,du = \frac{1}{2}\left[-e^{-u}\right]_0^{+\infty} = \frac{1}{2}\left(0 - (-1)\right) = \frac{1}{2} .
$$

   (Khi $u$ rất lớn, $e^{-u}$ gần bằng $0$; tại $u = 0$, $e^0 = 1$.)
4. $S = 2 \cdot \dfrac{1}{2} = 1$.

**Vì sao các phương án khác sai:**

- A. $2$: nhân đôi hai lần (lấy $2 \cdot 1$).
- B. $0$: tính tích phân có dấu từ $-\infty$ đến $+\infty$, mảnh âm triệt tiêu mảnh dương. Đó là tích phân, không phải diện tích.
- C. $-1$: diện tích không bao giờ âm.

**Lỗi dễ mắc:** quên rằng diện tích phải lấy phần dưới trục với dấu dương.
:::
::::

![Câu 226 hai mảnh](../hinh/b06-c226-hai-manh.png)

*Nhìn vào đâu: mảnh cam bên phải nằm trên trục, mảnh đỏ bên trái nằm dưới trục, giống hệt nhau. Mỗi mảnh có diện tích $\frac{1}{2}$. Tích phân có dấu thì hai mảnh triệt tiêu (ra 0), còn diện tích thì cộng lại (ra 1).*

:::: cau Câu 254 · Đề mẫu 3 — Từ xa · 📘 ĐỀ MẪU
Diện tích của miền phẳng nằm bên dưới đường cong $f(x) = \sqrt{x} \cdot (x + 3)$ trên đoạn $0 \le x \le 4$ là:

::: pa
- A. $\dfrac{144}{5}$
- B. $28.8$
- C. $30$
- D. $32$
:::

::: giai
**Đáp án: B** (theo đáp án hệ thống).

**Cách giải từng bước:**

1. Khai triển: $\sqrt{x}(x + 3) = x^{3/2} + 3x^{1/2}$.
2. Nguyên hàm: $\int x^{3/2}\,dx = \dfrac{2}{5}x^{5/2}$; $\int 3x^{1/2}\,dx = 3 \cdot \dfrac{2}{3}x^{3/2} = 2x^{3/2}$.
3. Tại $x = 4$: $4^{5/2} = (\sqrt{4})^5 = 2^5 = 32$; $4^{3/2} = 2^3 = 8$. Vậy $\dfrac{2}{5} \cdot 32 + 2 \cdot 8 = 12.8 + 16 = 28.8$.
4. Tại $x = 0$: $0$. Diện tích $S = 28.8$ (bằng $\dfrac{144}{5}$).

**Vì sao các phương án khác sai:**

- A. $\dfrac{144}{5} = 28.8$: cùng giá trị với B, chỉ khác cách viết (xem chú ý bên dưới).
- C. $30$: không ứng với phép tính đúng.
- D. $32$: chỉ tính $4^{5/2} = 32$, quên nhân $\dfrac{2}{5}$ và quên hạng tử thứ hai.

**Lỗi dễ mắc:** tính $4^{5/2}$ thành $4 \cdot 2.5 = 10$.
:::
::::

::: chu_y
Câu 254: phương án A ($\frac{144}{5}$) và B ($28.8$) **bằng nhau**. Tự tính ra $28.8 = \frac{144}{5}$, nên cả A và B đều đúng về giá trị. Đáp án nguồn (đề mẫu) ghi **B**, tài liệu giữ B. Đi thi gặp lại thì chọn phương án viết dạng thập phân như đáp án nguồn.
:::

![Câu 254](../hinh/b06-c254-can-x.png)

*Nhìn vào đâu: vùng cam dưới đường cong từ 0 đến 4, đỉnh phải tại $(4;\, 14)$. Diện tích $28.8$ nhỏ hơn một nửa hình chữ nhật $4 \times 14 = 56$ một chút, hợp lý vì đường cong cong lõm lên ở đầu.*

:::: cau Câu 282 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Diện tích của miền phẳng nằm bên dưới đường cong $f(x) = \sqrt{x}(x + 2)$ trên đoạn $0 \le x \le 1$ là:

::: pa
- A. $\dfrac{26}{15}$
- B. $\dfrac{13}{5}$
- C. $2$
- D. $\dfrac{37}{9}$
:::

::: giai
**Đáp án: A.** (Như câu 157, chỉ khác phương án D.)

**Cách giải từng bước:**

1. $\sqrt{x}(x + 2) = x^{3/2} + 2x^{1/2}$.
2. Nguyên hàm: $\dfrac{2}{5}x^{5/2} + \dfrac{4}{3}x^{3/2}$.
3. Thay cận $1$ và $0$: $\dfrac{2}{5} + \dfrac{4}{3} - 0 = \dfrac{6}{15} + \dfrac{20}{15} = \dfrac{26}{15}$.

**Vì sao các phương án khác sai:**

- B. $\dfrac{13}{5}$: không ứng với phép tính đúng.
- C. $2$: nhân nguyên hàm của $\sqrt{x}$ với ngoặc $(x + 2)$, sai quy tắc.
- D. $\dfrac{37}{9} \approx 4.1$: lớn hơn cả hình chữ nhật $1 \times 3 = 3$ bao quanh miền, chắc chắn sai.

**Lỗi dễ mắc:** quên nhân 2 vào $\sqrt{x}$ khi khai triển (ra $\dfrac{2}{5} + \dfrac{2}{3} = \dfrac{16}{15}$).
:::
::::

### Lỗi hay gặp

- Quên đổi đơn vị (trăm feet nhân trăm feet $= 10\,000$ feet vuông).
- Không khai triển $\sqrt{x}(x + a)$, lấy tích phân từng thừa số rồi nhân.
- Có phần đồ thị dưới trục mà vẫn lấy tích phân có dấu: các mảnh triệt tiêu nhau, ra diện tích $0$ hoặc âm.
- Không nhận ra $\sqrt{R^2 - x^2}$ là đường tròn; dùng $\pi R$ thay $\pi R^2$.
- Mẹo loại phương án: diện tích phải dương và nhỏ hơn hình chữ nhật bao quanh (rộng $b - a$, cao bằng giá trị lớn nhất của $f$).

::: luyen Luyện thêm dạng 6.4.b (bài biên soạn)
**Bài 1.** Diện tích miền dưới đường cong $y = x^2 + 1$ trên đoạn $0 \le x \le 3$ là

- A. $12$
- B. $10$
- C. $9$
- D. $6$

*Đáp án A.* $\left[\dfrac{x^3}{3} + x\right]_0^3 = 9 + 3 = 12$. C quên hạng tử $x$; B là $f(3)$.

**Bài 2.** $\int_0^3 \sqrt{9 - x^2}\,dx$ bằng

- A. $\dfrac{9\pi}{4}$
- B. $9\pi$
- C. $\dfrac{3\pi}{4}$
- D. $\dfrac{9\pi}{2}$

*Đáp án A.* Một phần tư hình tròn bán kính 3: $\dfrac{\pi \cdot 9}{4}$. B là cả hình tròn, C dùng $\pi R$, D là nửa hình tròn.
:::

## Dạng 6.4.c. Tính chất của tích phân xác định (thuộc chủ đề 6.4)

::: kien_thuc
Có những câu **không cho hàm $f$ cụ thể**, chỉ cho sẵn giá trị một vài tích phân, rồi hỏi một tích phân khác. Khi đó không tính nguyên hàm được, mà dùng **tính chất**.

Hình dung tích phân như "tổng tích lũy trên một quãng đường": đi từ $-1$ đến $6$ bằng đi từ $-1$ đến $3$ rồi đi tiếp từ $3$ đến $6$. Nên

$$
\int_{-1}^{6} f = \int_{-1}^{3} f + \int_{3}^{6} f .
$$

Ví dụ số nhỏ: biết $\int_0^{10} f = 7$ và $\int_0^{4} f = 2$ thì $\int_4^{10} f = 7 - 2 = 5$ (phải **trừ**, vì đoạn $[0;\, 10]$ gồm $[0;\, 4]$ và $[4;\, 10]$).
:::

::: cong_thuc
$$
\int_a^b k f(x)\,dx = k\int_a^b f(x)\,dx, \qquad \int_a^b \left[f(x) \pm g(x)\right] dx = \int_a^b f(x)\,dx \pm \int_a^b g(x)\,dx
$$

$$
\int_a^a f(x)\,dx = 0, \qquad \int_b^a f(x)\,dx = -\int_a^b f(x)\,dx
$$

$$
\int_a^b f(x)\,dx = \int_a^c f(x)\,dx + \int_c^b f(x)\,dx \qquad (\text{quy tắc phân đoạn})
$$

- Hằng số nhân đưa ra ngoài được; tổng, hiệu tách được.
- Cận trùng nhau thì bằng $0$; đổi chỗ hai cận thì đổi dấu.
- **Không có** tính chất cho tích, thương: $\int f g \ne \int f \cdot \int g$, $\int \dfrac{f}{g} \ne \dfrac{\int f}{\int g}$.
:::

::: nhan_dien
- **Dấu hiệu:** đề cho "$\int \ldots = 3$, $\int \ldots = 7$" mà không cho công thức $f$; hoặc hỏi đẳng thức nào đúng.
- **Phương pháp:** tách cận (phân đoạn) hoặc tách tổng, nhân hằng số.
- **Các bước:**
  1. Vẽ trục số, đánh dấu các cận đề cho và cận đề hỏi.
  2. Viết đẳng thức phân đoạn: đoạn lớn = đoạn nhỏ + đoạn còn lại.
  3. Thay số, chuyển vế tìm tích phân cần tính.
  4. Với biểu thức $\int (k f - m g)$: tách thành $k\int f - m\int g$, thay số, chú ý trừ số âm.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Biết $\int_0^4 f = 5$, $\int_0^4 g = 2$. Tính $\int_0^4 (3f - 2g)$ và $\int_4^0 f$.

- $\int_0^4 (3f - 2g) = 3 \cdot 5 - 2 \cdot 2 = 15 - 4 = 11$.
- $\int_4^0 f = -\int_0^4 f = -5$ (đổi chỗ cận thì đổi dấu).
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 6.4.c (6 câu)

:::: cau Câu 53 · Ví dụ 10, Bài 6 · 📖 Ví dụ bài giảng
Cho các hàm $f(x)$ và $g(x)$ liên tục trên đoạn $-2 \le x \le 5$ và thỏa mãn các điều kiện: $\int_{-2}^{5} f(x)\,dx = 3$; $\int_{-2}^{5} g(x)\,dx = -4$; $\int_{3}^{5} f(x)\,dx = 7$. Sử dụng các thông tin này để tính các tích phân sau:

- a) $\int_{-2}^{5} \left[2f(x) - 3g(x)\right] dx$
- b) $\int_{-2}^{3} f(x)\,dx$.

::: giai
**Kết quả:** a) $18$; b) $-4$.

**Cách giải từng bước:**

a)

1. Quy tắc hiệu và nhân hằng số: $\int_{-2}^{5} \left[2f - 3g\right] = 2\int_{-2}^{5} f - 3\int_{-2}^{5} g$.
2. Thay số: $2 \cdot 3 - 3 \cdot (-4) = 6 - (-12) = 6 + 12 = 18$.

b)

1. Phân đoạn tại $3$: $\int_{-2}^{5} f = \int_{-2}^{3} f + \int_{3}^{5} f$.
2. Thay số: $3 = \int_{-2}^{3} f + 7$.
3. Chuyển vế: $\int_{-2}^{3} f = 3 - 7 = -4$.

**Lỗi dễ mắc:** a) $-3 \cdot (-4)$ tính thành $-12$ nên ra $6 - 12 = -6$; b) cộng $3 + 7 = 10$ thay vì trừ.
:::
::::

:::: cau Câu 158 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Cho hàm $f(x)$ liên tục trên đoạn $-1 \le x \le 6$, biết $\int_{-1}^{6} f(x)\,dx = 3$ và $\int_{3}^{6} f(x)\,dx = 7$. Giá trị của $\int_{-1}^{3} f(x)\,dx$ là

::: pa
- A. $20$
- B. $10$
- C. $-6$
- D. $-4$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Đoạn $[-1;\, 6]$ gồm $[-1;\, 3]$ và $[3;\, 6]$: $\int_{-1}^{6} f = \int_{-1}^{3} f + \int_{3}^{6} f$.
2. Thay số: $3 = \int_{-1}^{3} f + 7$.
3. $\int_{-1}^{3} f = 3 - 7 = -4$.

**Vì sao các phương án khác sai:**

- A. $20$: không ứng với tính chất nào (có thể nhân $(3 + 7) \cdot 2$).
- B. $10$: cộng $3 + 7$ thay vì trừ.
- C. $-6$: nhầm phép tính khi chuyển vế.

**Lỗi dễ mắc:** nghĩ tích phân không thể âm. Tích phân xác định âm được (khi $f$ có phần âm).
:::
::::

:::: cau Câu 202 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Nếu với mọi số nguyên $n$, ta luôn có $\int_n^{n+1} f(x)\,dx = n^2$ thì giá trị của tích phân $\int_{-2}^{4} f(x)\,dx$ bằng

::: pa
- A. $16$
- B. $14$
- C. $19$
- D. Không là giá trị nào trong 3 giá trị trên.
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Chia đoạn $[-2;\, 4]$ thành các đoạn dài 1: $[-2;\, -1]$, $[-1;\, 0]$, $[0;\, 1]$, $[1;\, 2]$, $[2;\, 3]$, $[3;\, 4]$. Đoạn $[n;\, n + 1]$ ứng với $n = -2, -1, 0, 1, 2, 3$ (6 đoạn; $n$ dừng ở $3$ vì $3 + 1 = 4$).
2. Quy tắc phân đoạn: $\int_{-2}^{4} f = \int_{-2}^{-1} f + \int_{-1}^{0} f + \int_0^1 f + \int_1^2 f + \int_2^3 f + \int_3^4 f$.
3. Mỗi đoạn bằng $n^2$: $(-2)^2 = 4$, $(-1)^2 = 1$, $0^2 = 0$, $1^2 = 1$, $2^2 = 4$, $3^2 = 9$.
4. Cộng: $4 + 1 + 0 + 1 + 4 + 9 = 19$.

**Vì sao các phương án khác sai:**

- A. $16$: cộng thiếu hoặc thừa một số hạng.
- B. $14$: chỉ cộng các $n$ không âm ($0 + 1 + 4 + 9$), bỏ hai đoạn bên trái số 0.
- D. Sai vì C đúng.

**Lỗi dễ mắc:** tính $(-2)^2 = -4$ (bình phương số âm luôn dương); cho $n$ chạy đến $4$ (thừa đoạn $[4;\, 5]$).
:::
::::

:::: cau Câu 240 · Đề mẫu 1 — Từ xa · 📘 ĐỀ MẪU
Cho hàm $f(x)$ liên tục trên $[0;\, 8]$ thỏa mãn $\int_0^8 f(x)\,dx = 10$ và $\int_0^5 f(x)\,dx = 6$. Giá trị của $\int_5^8 f(x)\,dx$ là:

::: pa
- A. $16$
- B. $6$
- C. $4$
- D. $-4$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. $\int_0^8 f = \int_0^5 f + \int_5^8 f$.
2. $10 = 6 + \int_5^8 f$.
3. $\int_5^8 f = 10 - 6 = 4$.

**Vì sao các phương án khác sai:**

- A. $16$: cộng $10 + 6$.
- B. $6$: chép lại tích phân đã cho.
- D. $-4$: trừ ngược $6 - 10$.

**Lỗi dễ mắc:** không vẽ trục số nên không biết đoạn nào nằm trong đoạn nào.
:::
::::

:::: cau Câu 281 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Cho hàm $f(x)$ liên tục trên đoạn $-1 \le x \le 6$, biết $\int_{-1}^{6} f(x)\,dx = 3$ và $\int_{3}^{6} f(x)\,dx = 7$. Giá trị của $\int_{-1}^{3} f(x)\,dx$ là

::: pa
- A. $20$
- B. $10$
- C. $-6$
- D. $-4$
:::

::: giai
**Đáp án: D.** (Giống hệt câu 158.)

**Cách giải từng bước:**

1. $\int_{-1}^{6} f = \int_{-1}^{3} f + \int_{3}^{6} f \Rightarrow 3 = \int_{-1}^{3} f + 7$.
2. $\int_{-1}^{3} f = 3 - 7 = -4$.

**Vì sao các phương án khác sai:** B cộng $3 + 7$; A và C là các phép tính nhầm khác, không ứng với tính chất phân đoạn.

**Lỗi dễ mắc:** cộng hai giá trị đã cho thay vì trừ.
:::
::::

:::: cau Câu 288 · Hệ thống — LTTN tổng hợp lần 4 · 🖥️ Hệ thống
Nếu $\int_0^1 f(x)\,dx = M$ và $\int_0^1 g(x)\,dx = N$ thì đẳng thức nào trong các đẳng thức sau là đúng?

::: pa
- A. $\int_0^1 (f(x) + g(x))\,dx = M + N$
- B. $\int_0^1 f(x)g(x)\,dx = M \cdot N$
- C. $\int_0^1 \dfrac{1}{f(x)}\,dx = \dfrac{1}{M}$
- D. $\int_0^1 \dfrac{f(x)}{g(x)}\,dx = \dfrac{M}{N}$
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Quy tắc tổng: tích phân của tổng bằng tổng các tích phân, nên $\int_0^1 (f + g) = M + N$, đúng với mọi $f$, $g$.
2. Tích, nghịch đảo, thương **không** có quy tắc tương tự.

**Vì sao các phương án khác sai** (phản ví dụ với $f(x) = g(x) = x$, khi đó $M = N = \int_0^1 x\,dx = \dfrac{1}{2}$):

- B. $\int_0^1 x \cdot x\,dx = \int_0^1 x^2\,dx = \dfrac{1}{3}$, nhưng $M \cdot N = \dfrac{1}{4}$. Khác nhau.
- C. Lấy $f(x) = x + 1$: $M = \dfrac{1}{2} + 1 = \dfrac{3}{2}$, $\dfrac{1}{M} = \dfrac{2}{3} \approx 0.667$; còn $\int_0^1 \dfrac{1}{x + 1}\,dx = \ln 2 \approx 0.693$. Khác nhau.
- D. Lấy $f(x) = x$, $g(x) = 1$: $\dfrac{M}{N} = \dfrac{1/2}{1} = \dfrac{1}{2}$ thì trùng, nhưng lấy $f(x) = 1$, $g(x) = x + 1$: $\int_0^1 \dfrac{1}{x + 1}\,dx = \ln 2 \approx 0.693$, còn $\dfrac{M}{N} = \dfrac{1}{3/2} \approx 0.667$. Không đúng với mọi hàm.

**Lỗi dễ mắc:** tưởng tích phân "phân phối" qua phép nhân, chia như qua phép cộng.
:::
::::

### Lỗi hay gặp

- Cộng thay vì trừ khi tách cận: đoạn lớn = đoạn nhỏ + đoạn còn lại, nên đoạn còn lại = đoạn lớn $-$ đoạn nhỏ.
- Trừ số âm: $-3 \cdot (-4) = +12$.
- Đổi chỗ hai cận mà quên đổi dấu.
- Nghĩ tích phân của tích bằng tích các tích phân.
- Đếm sai số đoạn con khi chia $[-2;\, 4]$ thành các đoạn dài 1.

::: luyen Luyện thêm dạng 6.4.c (bài biên soạn)
**Bài 1.** Biết $\int_0^4 f(x)\,dx = 5$ và $\int_0^4 g(x)\,dx = 2$. Giá trị $\int_0^4 \left[3f(x) - 2g(x)\right] dx$ là

- A. $11$
- B. $19$
- C. $13$
- D. $3$

*Đáp án A.* $3 \cdot 5 - 2 \cdot 2 = 15 - 4 = 11$. B cộng thay vì trừ; D quên nhân hệ số ($5 - 2$).

**Bài 2.** Biết $\int_1^9 f(x)\,dx = 12$ và $\int_4^9 f(x)\,dx = 20$. Giá trị $\int_1^4 f(x)\,dx$ là

- A. $-8$
- B. $32$
- C. $8$
- D. $-32$

*Đáp án A.* $12 = \int_1^4 f + 20 \Rightarrow \int_1^4 f = -8$. C trừ ngược, B cộng.
:::

## Dạng 6.4.d. Câu nâng cao: hàm có trị tuyệt đối, tích phân có cận là biến (thuộc chủ đề 6.4)

::: kien_thuc
Hai câu trong ngân hàng đòi hỏi thêm một bước suy luận. Ít gặp, nhưng làm được thì chắc điểm.

**1. Hàm có giá trị tuyệt đối.** $\lvert x \rvert$ bằng $x$ khi $x \ge 0$ và bằng $-x$ khi $x < 0$ (ví dụ $\lvert -3 \rvert = 3 = -(-3)$). Vì công thức đổi tại $x = 0$, ta **tách tích phân tại 0** (quy tắc phân đoạn) rồi tính từng phần với công thức không còn trị tuyệt đối.

**2. Tích phân có cận trên là biến.** $G(x) = \int_a^x h(t)\,dt$ là một **hàm của $x$** (biến $t$ chỉ là biến tạm bên trong). Hai điều cần biết:

- $G(a) = \int_a^a h(t)\,dt = 0$ (cận trùng nhau);
- $G'(x) = h(x)$ (đạo hàm của tích phân theo cận trên bằng hàm dưới dấu tích phân, thay $t$ bằng $x$). Lý do: nếu $H$ là nguyên hàm của $h$ thì $G(x) = H(x) - H(a)$, đạo hàm là $H'(x) = h(x)$.

Ví dụ số nhỏ: $G(x) = \int_0^x 2t\,dt = x^2$, và đúng là $G'(x) = 2x$.
:::

::: cong_thuc
$$
\int_\alpha^\beta f(x)\,dx = \int_\alpha^0 f(x)\,dx + \int_0^\beta f(x)\,dx \qquad (\alpha < 0 < \beta)
$$

$$
G(x) = \int_a^x h(t)\,dt \ \Rightarrow \ G(a) = 0, \quad G'(x) = h(x)
$$

Đạo hàm của thương dạng $\dfrac{G(x)}{x^2} = G(x) \cdot x^{-2}$ (quy tắc tích, xem Bài 2):

$$
\left(G(x) \cdot x^{-2}\right)' = G'(x) \cdot x^{-2} + G(x) \cdot (-2x^{-3}) = \frac{G'(x)}{x^2} - \frac{2G(x)}{x^3}
$$
:::

::: nhan_dien
- **Dấu hiệu 1:** hàm có $\lvert x \rvert$, cận một âm một dương, kết quả biểu diễn theo chữ $\alpha$, $\beta$. Cách làm: tách tại 0, bỏ trị tuyệt đối theo dấu.
- **Dấu hiệu 2:** $F(x)$ được định nghĩa bằng một tích phân có cận $x$, đề hỏi $F'$ tại một điểm. Cách làm: đặt $G(x)$ là tích phân, dùng $G(a) = 0$ và $G'(x) = h(x)$, rồi đạo hàm cả biểu thức và giải phương trình.
- **Mẹo trắc nghiệm cho dấu hiệu 1:** chọn số cụ thể (ví dụ $\alpha = -1$, $\beta = 2$), tính tích phân thật, rồi thay vào từng phương án.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** $\int_{-1}^{2} \lvert x \rvert\,dx$.

1. Tách tại 0: $\int_{-1}^{0} (-x)\,dx + \int_0^2 x\,dx$.
2. $\int_{-1}^{0} (-x)\,dx = \left[-\dfrac{x^2}{2}\right]_{-1}^{0} = 0 - \left(-\dfrac{1}{2}\right) = \dfrac{1}{2}$.
3. $\int_0^2 x\,dx = \left[\dfrac{x^2}{2}\right]_0^2 = 2$.
4. Tổng $\dfrac{1}{2} + 2 = \dfrac{5}{2}$ (đúng bằng diện tích hai tam giác).
:::

### Giải toàn bộ câu ngân hàng thuộc dạng 6.4.d (2 câu)

:::: cau Câu 214 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Nếu $F(x) = \dfrac{1}{x^2}\displaystyle\int_4^x \left[4t^2 - 2F'(t)\right] dt$ thì $F'(4)$ bằng

::: pa
- A. $32$
- B. $\dfrac{32}{3}$
- C. $\dfrac{32}{9}$
- D. Không là giá trị nào trong 3 giá trị trên.
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Đặt $G(x) = \int_4^x \left[4t^2 - 2F'(t)\right] dt$. Khi đó $F(x) = \dfrac{G(x)}{x^2}$.
2. Hai tính chất: $G(4) = 0$ (hai cận đều là 4); $G'(x) = 4x^2 - 2F'(x)$ (thay $t$ bằng $x$ trong hàm dưới dấu tích phân).
3. Đạo hàm $F(x) = G(x) \cdot x^{-2}$:

$$
F'(x) = \frac{G'(x)}{x^2} - \frac{2G(x)}{x^3} .
$$

4. Thay $x = 4$, dùng $G(4) = 0$: $F'(4) = \dfrac{G'(4)}{16} - 0 = \dfrac{G'(4)}{16}$.
5. Mà $G'(4) = 4 \cdot 16 - 2F'(4) = 64 - 2F'(4)$. Thay vào:

$$
F'(4) = \frac{64 - 2F'(4)}{16} \Rightarrow 16F'(4) = 64 - 2F'(4) \Rightarrow 18F'(4) = 64 \Rightarrow F'(4) = \frac{64}{18} = \frac{32}{9} .
$$

**Vì sao các phương án khác sai:**

- A. $32$ và B. $\dfrac{32}{3}$: không ra từ cách tính đúng. Ví dụ nếu bỏ qua số hạng $-2F'(t)$ thì được $F'(4) = \dfrac{64}{16} = 4$, cũng không có trong phương án; chỉ khi giữ đủ và giải phương trình mới ra $\dfrac{32}{9}$.
- D. Sai vì C đúng.

**Lỗi dễ mắc:** quên $F'(4)$ xuất hiện ở cả hai vế (phải chuyển vế gom lại); quên $G(4) = 0$ nên tưởng còn thiếu dữ kiện.
:::
::::

:::: cau Câu 275 · Hệ thống — LTTN tổng hợp lần 3 · 🖥️ Hệ thống
Cho $\alpha < 0 < \beta$, khi đó giá trị của tích phân $\int_\alpha^\beta x\lvert x \rvert\,dx$ là

::: pa
- A. $\dfrac{1}{3}(\alpha^2 + \beta^2)$
- B. $\dfrac{1}{3}(\beta^2 - \alpha^2)$
- C. $\dfrac{1}{3}(\alpha^3 + \beta^3)$
- D. Không là giá trị nào trong 3 giá trị trên.
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Bỏ trị tuyệt đối: khi $x < 0$, $\lvert x \rvert = -x$ nên $x\lvert x \rvert = -x^2$; khi $x \ge 0$, $x\lvert x \rvert = x^2$.
2. Tách tại 0: $\int_\alpha^\beta x\lvert x \rvert\,dx = \int_\alpha^0 (-x^2)\,dx + \int_0^\beta x^2\,dx$.
3. Phần trái:

$$
\int_\alpha^0 (-x^2)\,dx = \left[-\frac{x^3}{3}\right]_\alpha^0 = 0 - \left(-\frac{\alpha^3}{3}\right) = \frac{\alpha^3}{3} .
$$

   (Vì $\alpha$ âm nên $\alpha^3$ âm, phần này âm, đúng với đồ thị nằm dưới trục.)
4. Phần phải: $\int_0^\beta x^2\,dx = \left[\dfrac{x^3}{3}\right]_0^\beta = \dfrac{\beta^3}{3}$.
5. Cộng: $\dfrac{\alpha^3}{3} + \dfrac{\beta^3}{3} = \dfrac{1}{3}(\alpha^3 + \beta^3)$.

**Kiểm tra bằng số** ($\alpha = -1$, $\beta = 2$): tích phân thật $= -\dfrac{1}{3} + \dfrac{8}{3} = \dfrac{7}{3}$.

**Vì sao các phương án khác sai** (với $\alpha = -1$, $\beta = 2$):

- A. $\dfrac{1}{3}(1 + 4) = \dfrac{5}{3} \ne \dfrac{7}{3}$: dùng lũy thừa bậc 2 (nhầm nguyên hàm của $x^2$ là $\dfrac{x^2}{3}$).
- B. $\dfrac{1}{3}(4 - 1) = 1 \ne \dfrac{7}{3}$: vừa sai bậc vừa bỏ qua trị tuyệt đối.
- D. Sai vì C đúng.

**Lỗi dễ mắc:** coi $x\lvert x \rvert = x^2$ trên cả đoạn (ra $\dfrac{1}{3}(\beta^3 - \alpha^3)$, không có trong phương án).
:::
::::

![Câu 275](../hinh/b06-c275-x-tri-tuyet-doi.png)

*Nhìn vào đâu: bên trái 0 đồ thị là $-x^2$ (nằm dưới trục, phần đỏ, tích phân âm $\frac{\alpha^3}{3}$), bên phải là $x^2$ (phần cam, $\frac{\beta^3}{3}$). Tích phân là tổng có dấu của hai phần.*

### Lỗi hay gặp

- Không tách tích phân tại điểm mà công thức đổi (điểm 0 của $\lvert x \rvert$).
- Bỏ dấu trừ khi $x < 0$: $\lvert x \rvert = -x$.
- Quên $G(a) = \int_a^a = 0$.
- Đạo hàm của $\dfrac{G(x)}{x^2}$ quên số hạng $-\dfrac{2G(x)}{x^3}$ (tuy tại $x = 4$ nó bằng 0).
- Chưa gom $F'(4)$ ở hai vế về một bên.

::: luyen Luyện thêm dạng 6.4.d (bài biên soạn)
**Bài 1.** $\int_{-1}^{2} \lvert x \rvert\,dx$ bằng

- A. $\dfrac{5}{2}$
- B. $\dfrac{3}{2}$
- C. $3$
- D. $\dfrac{1}{2}$

*Đáp án A.* $\int_{-1}^{0} (-x)\,dx + \int_0^2 x\,dx = \dfrac{1}{2} + 2 = \dfrac{5}{2}$. B là $\int_{-1}^2 x\,dx$ (bỏ trị tuyệt đối): $2 - \dfrac{1}{2} = \dfrac{3}{2}$.

**Bài 2.** Cho $G(x) = \int_1^x (3t^2 + 1)\,dt$. Giá trị $G'(2)$ là

- A. $13$
- B. $8$
- C. $10$
- D. $12$

*Đáp án A.* $G'(x) = 3x^2 + 1$, nên $G'(2) = 12 + 1 = 13$. B là $G(2) = (8 + 2) - (1 + 1) = 8$ (nhầm $G$ với $G'$); C là $G(2)$ quên trừ cận dưới.
:::

## Dạng 6.5. Thay đổi ròng

::: kien_thuc
"Thay đổi ròng" là **lượng tăng (hoặc giảm) tổng cộng** của một đại lượng khi biến số đi từ $a$ đến $b$: chi phí tăng bao nhiêu khi sản lượng tăng từ 6 lên 10, khối lượng thay đổi bao nhiêu trong 2 giờ đầu…

Nếu biết **tốc độ thay đổi** $Q'(x)$ (chi phí cận biên, tốc độ phân hủy…) thì

$$
Q(b) - Q(a) = \int_a^b Q'(x)\,dx .
$$

Đây chính là định lý cơ bản của giải tích, vì $Q$ là một nguyên hàm của $Q'$.

**Điểm lợi:** không cần biết hằng số $C$ (chi phí cố định, khối lượng ban đầu), vì khi lấy $Q(b) - Q(a)$ hằng số tự triệt tiêu.

Ví dụ số nhỏ: một bể nước được bơm vào với tốc độ $Q'(t) = 2t$ (lít/phút). Từ phút thứ 1 đến phút thứ 3, lượng nước tăng $\int_1^3 2t\,dt = 9 - 1 = 8$ lít, dù không biết ban đầu bể có bao nhiêu nước.

**Kết quả âm nghĩa là giảm.** Nếu tốc độ âm (khối lượng phân hủy) thì thay đổi ròng âm.

So sánh với Dạng 6.2: ở Dạng 6.2 đề hỏi **giá trị** $Q(b)$ (phải tìm hằng số); ở dạng này đề hỏi **lượng tăng** $Q(b) - Q(a)$ (không cần hằng số). Nếu đề cho $Q(a)$ và hỏi $Q(b)$ thì làm được cả hai cách: $Q(b) = Q(a) + \int_a^b Q'(x)\,dx$.
:::

::: cong_thuc
$$
Q(b) - Q(a) = \int_a^b Q'(x)\,dx
$$

$$
Q(b) = Q(a) + \int_a^b Q'(x)\,dx
$$

- $Q'(x)$: tốc độ thay đổi (hàm cận biên) đề cho.
- $a$: mức ban đầu (sản lượng cũ, thời điểm đầu; "trong 2 giờ đầu" thì $a = 0$, $b = 2$).
- $b$: mức sau.
- Hai nguyên hàm hay dùng:

$$
\int 3(q - 4)^2\,dq = (q - 4)^3 + C, \qquad \int \frac{-k}{(t + c)^2}\,dt = \frac{k}{t + c} + C
$$

(kiểm tra công thức thứ hai: $\left(\dfrac{k}{t + c}\right)' = \left(k(t + c)^{-1}\right)' = -k(t + c)^{-2} = \dfrac{-k}{(t + c)^2}$).
:::

::: nhan_dien
- **Từ khóa:** "tăng bao nhiêu", "thay đổi ròng", "mức thay đổi … trong … giờ đầu", "nếu sản lượng tăng từ … lên …".
- **Đề yêu cầu:** một con số (có thể âm, hoặc đề hỏi độ lớn "giảm bao nhiêu gram").
- **Phương pháp:** tích phân xác định của hàm tốc độ.
- **Các bước:**
  1. Xác định hàm tốc độ $Q'$ và hai mốc $a$, $b$.
  2. Khai triển nếu cần ($5q(q - 4) = 5q^2 - 20q$).
  3. Tìm nguyên hàm (đổi biến $u = q - 4$ hay $u = t + 3$ nếu có ngoặc).
  4. Thay $b$, thay $a$, trừ.
  5. Đọc dấu: dương là tăng, âm là giảm. Nếu đề cho giá trị ban đầu và hỏi giá trị sau thì cộng thêm.
:::

::: vi_du
**Ví dụ (tài liệu biên soạn).** Chi phí cận biên $C'(q) = 2q + 10$. Sản lượng tăng từ 5 lên 10 thì tổng chi phí tăng bao nhiêu?

1. Nguyên hàm: $q^2 + 10q$.
2. Tại $q = 10$: $100 + 100 = 200$. Tại $q = 5$: $25 + 50 = 75$.
3. Thay đổi ròng: $200 - 75 = 125$ đô la.
:::

![Ví dụ 12 thay đổi ròng](../hinh/b06-vd12-thay-doi-rong.png)

*Nhìn vào đâu: đường cong là chi phí cận biên. Phần tô cam giữa $q = 6$ và $q = 10$ có diện tích đúng bằng lượng chi phí tăng thêm, $208$ đô la. Không cần biết chi phí cố định.*

### Giải toàn bộ câu ngân hàng thuộc dạng 6.5 (8 câu)

:::: cau Câu 55 · Ví dụ 12, Bài 6 · 📖 Ví dụ bài giảng
Chi phí cận biên của một nhà máy là $C'(q) = 3(q - 4)^2$ đô la mỗi đơn vị khi mức sản xuất là $q$ đơn vị. Nếu mức sản xuất tăng từ 6 đơn vị lên 10 đơn vị thì tổng chi phí sản xuất tăng bao nhiêu đô la?

::: giai
**Kết quả:** tổng chi phí tăng $208$ đô la.

**Cách giải từng bước:**

1. Thay đổi ròng: $C(10) - C(6) = \int_6^{10} 3(q - 4)^2\,dq$.
2. Nguyên hàm: đặt $u = q - 4$, $du = dq$; $\int 3u^2\,du = u^3$. Vậy nguyên hàm là $(q - 4)^3$.
3. Thay cận:

$$
(q - 4)^3\Big|_6^{10} = (10 - 4)^3 - (6 - 4)^3 = 6^3 - 2^3 = 216 - 8 = 208 .
$$

**Lỗi dễ mắc:** lấy $C'(10) - C'(6) = 108 - 12 = 96$ (hiệu chi phí cận biên, không phải thay đổi tổng chi phí); chỉ tính $6^3 = 216$, quên trừ cận dưới.
:::
::::

:::: cau Câu 56 · Ví dụ 13, Bài 6 · 📖 Ví dụ bài giảng
Một khối protein có khối lượng $m$ (g) phân hủy thành các axít amin với tốc độ: $\dfrac{dm}{dt} = \dfrac{-30}{(t + 3)^2}$ (g/giờ). Mức thay đổi khối lượng ròng của khối protein này trong 2 giờ đầu là bao nhiêu?

::: giai
**Kết quả:** $-4$ g (khối lượng giảm 4 gam).

**Cách giải từng bước:**

1. "Trong 2 giờ đầu" là từ $t = 0$ đến $t = 2$: $m(2) - m(0) = \displaystyle\int_0^2 \frac{-30}{(t + 3)^2}\,dt$.
2. Đặt $u = t + 3 \Rightarrow du = dt$. Đổi cận: $t = 0 \Rightarrow u = 3$; $t = 2 \Rightarrow u = 5$.
3. Nguyên hàm: $\int -30u^{-2}\,du = -30 \cdot \dfrac{u^{-1}}{-1} = 30u^{-1} = \dfrac{30}{u}$.
4. Thay cận:

$$
\int_3^5 -30u^{-2}\,du = \frac{30}{u}\Big|_3^5 = \frac{30}{5} - \frac{30}{3} = 6 - 10 = -4 .
$$

5. Kết quả âm: trong 2 giờ đầu khối protein giảm 4 g.

**Lỗi dễ mắc:** nguyên hàm sai dấu ($-\dfrac{30}{u}$) nên ra $+4$; đổi biến mà quên đổi cận (thay $u = 0$ vào $\dfrac{30}{u}$, chia cho 0); trả lời "4 g" mà không nói là giảm.
:::
::::

:::: cau Câu 159 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Chi phí cận biên của một nhà máy là $C'(q) = 5q(q - 4)$ đô-la mỗi đơn vị khi mức sản xuất là $q$ đơn vị. Nếu mức sản xuất tăng từ 6 đơn vị lên 12 đơn vị thì tổng chi phí sản xuất tăng bao nhiêu đô-la?

::: pa
- A. $2060$
- B. $1260$
- C. $2100$
- D. $1440$
:::

::: giai
**Đáp án: D.**

**Cách giải từng bước:**

1. Khai triển: $5q(q - 4) = 5q^2 - 20q$.
2. Nguyên hàm: $\int (5q^2 - 20q)\,dq = \dfrac{5}{3}q^3 - 10q^2$.
3. Tại $q = 12$: $12^3 = 1728$, $\dfrac{5}{3} \cdot 1728 = 2880$; $10 \cdot 144 = 1440$. Giá trị $2880 - 1440 = 1440$.
4. Tại $q = 6$: $6^3 = 216$, $\dfrac{5}{3} \cdot 216 = 360$; $10 \cdot 36 = 360$. Giá trị $360 - 360 = 0$.
5. Thay đổi ròng: $1440 - 0 = 1440$ đô-la.

**Vì sao các phương án khác sai:** A ($2060$), B ($1260$), C ($2100$) không ứng với phép tính đúng; thường do khai triển sai ($5q(q - 4) = 5q^2 - 4$) hoặc lấy nguyên hàm $20q$ thành $20q^2$. Ví dụ hiệu chi phí cận biên $C'(12) - C'(6) = 480 - 60 = 420$ cũng không có trong phương án.

**Lỗi dễ mắc:** thấy giá trị tại $q = 6$ bằng $0$ thì tưởng mình tính sai. Đây chỉ là trùng hợp.
:::
::::

![Câu 159 và 248](../hinh/b06-c159-c248-chi-phi.png)

*Nhìn vào đâu: mỗi hình tô phần diện tích dưới chi phí cận biên giữa hai mức sản lượng. Diện tích đó là lượng chi phí tăng thêm: $1440$ (câu 159) và $716.67$ (câu 248).*

:::: cau Câu 160 · Hệ thống — LTTN Bài 6 · 🖥️ Hệ thống
Một khối protein có khối lượng $m$ (gram) phân hủy thành các axit amin với tốc độ: $\dfrac{dm}{dt} = \dfrac{-20}{(t + 5)^2}$ (g/giờ). Mức thay đổi ròng của khối protein này trong 3 giờ đầu là: ĐÁP ÁN:

::: pa
- A. 1.5 gram
- B. 2 gram
- C. 1 gram
- D. 2.5 gram
:::

::: giai
**Đáp án: A.**

**Cách giải từng bước:**

1. Thay đổi ròng trong 3 giờ đầu: $\displaystyle\int_0^3 \frac{-20}{(t + 5)^2}\,dt$.
2. Nguyên hàm: $\dfrac{20}{t + 5}$ (đặt $u = t + 5$, $\int -20u^{-2}\,du = \dfrac{20}{u}$).
3. Thay cận: $\dfrac{20}{3 + 5} - \dfrac{20}{0 + 5} = \dfrac{20}{8} - \dfrac{20}{5} = 2.5 - 4 = -1.5$.
4. Khối lượng **giảm 1.5 gram**. Phương án ghi độ lớn $1.5$ gram, nên chọn A.

**Vì sao các phương án khác sai:**

- B. $2$ gram và C. $1$ gram: không ứng với phép tính đúng.
- D. $2.5$ gram: chỉ thay cận trên $\dfrac{20}{8} = 2.5$, quên trừ giá trị tại $t = 0$.

**Lỗi dễ mắc:** nguyên hàm sai dấu ($-\dfrac{20}{t + 5}$); hiểu "3 giờ đầu" là từ $t = 1$ đến $t = 3$.
:::
::::

::: chu_y
Câu 160, 170, 293: tính đúng ra $-1.5$ gram (dấu âm nghĩa là giảm), còn phương án đáp án ghi "1.5 gram". Đáp án hệ thống là A, tức hệ thống ghi độ lớn của lượng giảm. Khi làm tự luận, viết rõ "khối lượng giảm 1.5 gram" (hoặc thay đổi ròng bằng $-1.5$ gram).
:::

![Protein phân hủy](../hinh/b06-protein.png)

*Nhìn vào đâu: tốc độ thay đổi luôn âm (đường cong dưới trục hoành), nên vùng tô đỏ nằm dưới trục và tích phân âm: giảm 4 g trong 2 giờ đầu (Ví dụ 13) và giảm 1.5 g trong 3 giờ đầu (câu 160, 170, 293).*

:::: cau Câu 170 · Hệ thống — LTTN tổng hợp lần 1 · 🖥️ Hệ thống
Một khối protein có khối lượng $m$ (gram) phân hủy thành các axit amin với tốc độ: $\dfrac{dm}{dt} = \dfrac{-20}{(t + 5)^2}$ (g/giờ). Mức thay đổi khối lượng ròng của khối protein này trong 3 giờ đầu là:
ĐÁP ÁN:

::: pa
- A. 1.5 gram
- B. 2 gram
- C. 1 gram
- D. 2.5 gram
:::

::: giai
**Đáp án: A.** (Giống câu 160.)

**Cách giải từng bước:**

1. $\displaystyle\int_0^3 \frac{-20}{(t + 5)^2}\,dt = \left[\frac{20}{t + 5}\right]_0^3$.
2. $= \dfrac{20}{8} - \dfrac{20}{5} = 2.5 - 4 = -1.5$.
3. Khối lượng giảm $1.5$ gram, chọn A.

**Vì sao các phương án khác sai:** D chỉ lấy giá trị tại cận trên ($2.5$); B, C không khớp phép tính đúng.

**Lỗi dễ mắc:** quên dấu trừ khi lấy nguyên hàm của $(t + 5)^{-2}$: số mũ mới là $-1$, chia cho $-1$ làm đổi dấu.
:::
::::

:::: cau Câu 206 · Hệ thống — LTTN tổng hợp lần 2 · 🖥️ Hệ thống
Chi phí cận biên của việc sản xuất $q$ đơn vị một loại sản phẩm của một nhà sản xuất là $C'(q) = 3q^2 - 30q + 200$ đô-la mỗi đơn vị. Biết rằng chi phí để sản xuất 3 đơn vị đầu tiên là 1000 đô la. Tính chi phí để sản xuất 6 đơn vị đầu tiên.

::: pa
- A. 1384 đô la
- B. 1500 đô la
- C. 1200 đô la
- D. 1426 đô la
:::

::: giai
**Đáp án: A.** (Cùng đề câu 152; ở đây giải bằng thay đổi ròng, không cần tìm hằng số.)

**Cách giải từng bước:**

1. $C(6) = C(3) + \int_3^6 C'(q)\,dq = 1000 + \int_3^6 (3q^2 - 30q + 200)\,dq$.
2. Nguyên hàm: $q^3 - 15q^2 + 200q$.
3. Tại $q = 6$: $216 - 540 + 1200 = 876$. Tại $q = 3$: $27 - 135 + 600 = 492$.
4. Thay đổi ròng: $876 - 492 = 384$.
5. $C(6) = 1000 + 384 = 1384$ đô la.

**Vì sao các phương án khác sai:** B, C, D không khớp phép tính đúng. Nếu quên cộng $1000$ sẽ ra $384$; nếu lấy nguyên hàm $30q$ thành $30q^2$ sẽ ra $979$; cả hai đều không có trong phương án.

**Lỗi dễ mắc:** quên cộng chi phí 3 đơn vị đầu ($1000$); viết sai dấu $-15q^2$.
:::
::::

:::: cau Câu 248 · Đề mẫu 2 — Từ xa · 📘 ĐỀ MẪU
Chi phí cận biên của một xưởng sản xuất là $C'(q) = 4q(q - 3)$ đô-la mỗi đơn vị khi mức sản xuất là $q$ đơn vị. Nếu mức sản xuất tăng từ 5 đơn vị lên 10 đơn vị thì tổng chi phí sản xuất tăng bao nhiêu đô-la?

::: pa
- A. $802.03$
- B. $945.23$
- C. $716.67$
- D. $1102.45$
:::

::: giai
**Đáp án: C.**

**Cách giải từng bước:**

1. Khai triển: $4q(q - 3) = 4q^2 - 12q$.
2. Nguyên hàm: $\int (4q^2 - 12q)\,dq = \dfrac{4}{3}q^3 - 6q^2$.
3. Tại $q = 10$: $\dfrac{4}{3} \cdot 1000 - 6 \cdot 100 = 1333.33 - 600 = 733.33$.
4. Tại $q = 5$: $\dfrac{4}{3} \cdot 125 - 6 \cdot 25 = 166.67 - 150 = 16.67$.
5. Thay đổi ròng: $733.33 - 16.67 = 716.67$ đô-la (chính xác là $\dfrac{2150}{3}$).

**Vì sao các phương án khác sai:** A, B, D không ứng với phép tính đúng. Nếu quên trừ giá trị tại $q = 5$ sẽ ra $733.33$; nếu quên chia 3 ở $\dfrac{4}{3}q^3$ thì ra số rất lớn ($3400 - 350 = 3050$). Không số nào trùng A, B, D.

**Lỗi dễ mắc:** không khai triển mà lấy nguyên hàm từng thừa số $4q$ và $(q - 3)$ rồi nhân.
:::
::::

:::: cau Câu 293 · Hệ thống — LTTN tổng hợp lần 6 · 🖥️ Hệ thống
Một khối protein có khối lượng $m$ (gram) phân hủy thành các axít amin với tốc độ: $\dfrac{dm}{dt} = \dfrac{-20}{(t + 5)^2}$ (g/giờ). Mức thay đổi khối lượng ròng của khối protein này trong 3 giờ đầu là:

::: pa
- A. 1.5 gram
- B. 2 gram
- C. 1 gram
- D. 2.5 gram
:::

::: giai
**Đáp án: A.** (Giống câu 160 và 170.)

**Cách giải từng bước:**

1. $\displaystyle\int_0^3 \frac{-20}{(t + 5)^2}\,dt = \left[\frac{20}{t + 5}\right]_0^3 = \frac{20}{8} - \frac{20}{5}$.
2. $= 2.5 - 4 = -1.5$: khối lượng giảm $1.5$ gram.

**Vì sao các phương án khác sai:** D ($2.5$) là chỉ thay cận trên; B, C không khớp phép tính đúng.

**Lỗi dễ mắc:** nguyên hàm của $-20(t + 5)^{-2}$ viết thành $-\dfrac{20}{t + 5}$ (sai dấu), ra $+1.5$ rồi kết luận khối lượng tăng.
:::
::::

### Lỗi hay gặp

- Lấy hiệu hàm cận biên $Q'(b) - Q'(a)$ thay vì tích phân của nó.
- Chỉ thay cận trên, quên trừ giá trị tại cận dưới.
- Nguyên hàm của $\dfrac{-k}{(t + c)^2}$ sai dấu (đúng là $+\dfrac{k}{t + c}$).
- Đổi biến $u = t + c$ mà không đổi cận.
- Kết quả âm mà không nói "giảm"; hoặc đề cho $Q(a)$, hỏi $Q(b)$ mà quên cộng $Q(a)$.
- Không khai triển tích $5q(q - 4)$ trước khi lấy nguyên hàm.

::: luyen Luyện thêm dạng 6.5 (bài biên soạn)
**Bài 1.** Chi phí cận biên $C'(q) = 2q + 10$ (đô la mỗi đơn vị). Sản lượng tăng từ 5 lên 10 đơn vị thì tổng chi phí tăng

- A. 125 đô la
- B. 200 đô la
- C. 10 đô la
- D. 75 đô la

*Đáp án A.* $\left[q^2 + 10q\right]_5^{10} = 200 - 75 = 125$. B chỉ thay cận trên; C là $C'(10) - C'(5) = 30 - 20$; D chỉ thay cận dưới.

**Bài 2.** Tốc độ thay đổi khối lượng $\dfrac{dm}{dt} = \dfrac{-12}{(t + 1)^2}$ (g/giờ). Thay đổi ròng trong 2 giờ đầu là

- A. $-8$ g
- B. $8$ g
- C. $-4$ g
- D. $-12$ g

*Đáp án A.* $\left[\dfrac{12}{t + 1}\right]_0^2 = \dfrac{12}{3} - \dfrac{12}{1} = 4 - 12 = -8$ (giảm 8 g). B sai dấu nguyên hàm; C chỉ lấy giá trị tại $t = 2$ với dấu trừ.
:::
