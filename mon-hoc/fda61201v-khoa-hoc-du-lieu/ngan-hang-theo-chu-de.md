# Ngân hàng câu hỏi theo chủ đề — Khoa học dữ liệu cơ bản trong kinh tế và kinh doanh

> Gồm đúng 221 câu trong [ngan-hang-cau-hoi.md](ngan-hang-cau-hoi.md), nhưng **gom theo bài và chủ đề** để học các câu giống nhau cùng lúc.
> - Mỗi chủ đề mở đầu bằng 🔑 **Ghi nhớ**: thuộc dòng này là trả lời được cả nhóm câu.
> - _(câu N)_ là số câu trong file ngân hàng gốc. ⚡ là câu có bẫy, ❌ là câu từng làm sai.
> - Cách học và thứ tự ưu tiên: [cach-hoc-thuoc.md](cach-hoc-thuoc.md). Kiến thức nền: [de-cuong.md](de-cuong.md).

## Mục lục

- [Bài 1 — Giới thiệu về khoa học dữ liệu và ứng dụng](#bài-1--giới-thiệu-về-khoa-học-dữ-liệu-và-ứng-dụng) — 23 câu
- [Bài 2 — Ngôn ngữ lập trình Python, phần 1](#bài-2--ngôn-ngữ-lập-trình-python-phần-1) — 23 câu
- [Bài 3 — Ngôn ngữ lập trình Python, phần 2](#bài-3--ngôn-ngữ-lập-trình-python-phần-2) — 27 câu
- [Bài 5 — Thư viện Pandas](#bài-5--thư-viện-pandas) — 30 câu
- [Bài 6 — Nhập và lưu trữ dữ liệu](#bài-6--nhập-và-lưu-trữ-dữ-liệu) — 27 câu
- [Bài 7 — Tiền xử lý dữ liệu](#bài-7--tiền-xử-lý-dữ-liệu) — 24 câu
- [Bài 8 — Chuyển hoá và biến đổi dữ liệu](#bài-8--chuyển-hoá-và-biến-đổi-dữ-liệu) — 24 câu
- [Bài 9 — Trực quan hoá dữ liệu](#bài-9--trực-quan-hoá-dữ-liệu) — 23 câu
- [Ngoài 9 bài chính thức — Học máy có giám sát](#ngoài-9-bài-chính-thức--học-máy-có-giám-sát) — 0 câu

---

## Bài 1 — Giới thiệu về khoa học dữ liệu và ứng dụng

### 1.1. Các loại phân tích dữ liệu (4 câu)

> 🔑 **Ghi nhớ:** 4 loại phân tích theo mức độ phức tạp tăng dần — Descriptive (mô tả quá khứ) → Diagnostic (giải thích nguyên nhân) → Predictive (dự đoán tương lai bằng thống kê/học máy) → Prescriptive (đề xuất hành động tối ưu).

**Câu 1.** _(câu 2)_ Phân tích đề xuất (Prescriptive Analytics) nhằm mục đích gì? _(LTTN 1)_

- **A. Gợi ý hành động tối ưu để đạt mục tiêu mong muốn.** ✅
- B. Tóm lược dữ liệu quá khứ.
- C. Tìm nguyên nhân các sự kiện đã xảy ra trong quá khứ.
- D. Xây dựng chuỗi các bước tự động hóa để thu thập, xử lý và chuyển đổi dữ liệu thô.

> 💡 ✅ Đáp án hệ thống. Prescriptive Analytics là mức cao nhất trong 4 loại phân tích, đề xuất hành động tối ưu; tóm lược quá khứ là Descriptive, tìm nguyên nhân là Diagnostic, tự động hoá thu thập/xử lý là ETL/pipeline.

**Câu 2.** _(câu 6)_ Phân tích dự đoán (Predictive Analytics) sử dụng kỹ thuật nào? _(LTTN 1)_

- **A. Mô hình thống kê và học máy để ước lượng khả năng xảy ra sự kiện trong tương lai.** ✅
- B. Mô hình thống kê và học máy để giải thích lý do xảy ra sự kiện trong quá khứ.
- C. Công cụ giao tiếp và quản lý dự án.
- D. Hệ thống giám sát thời gian thực.

> 💡 ✅ Đáp án hệ thống. Predictive Analytics dùng mô hình thống kê/học máy để ước lượng khả năng xảy ra sự kiện trong tương lai; giải thích nguyên nhân quá khứ là Diagnostic Analytics.

**Câu 3.** _(câu 118)_ Phân tích mô tả (Descriptive Analytics) trả lời cho câu hỏi nào? _(Ôn tập Bài 1-2)_

- **A. Chuyện gì đã xảy ra?** ✅
- B. Tại sao việc đó xảy ra?
- C. Chuyện gì sẽ xảy ra tiếp theo?
- D. Chúng ta nên làm gì?

> 💡 ✅ Đáp án hệ thống. Phân tích mô tả được dùng để mô tả điều đã xảy ra, ví dụ doanh thu tháng này tăng hay giảm.

**Câu 4.** _(câu 119)_ Yếu tố nào sau đây không phải là trụ cột chính của Khoa học dữ liệu? _(Ôn tập Bài 1-2)_

- **A. Quản lý nhân sự.** ✅
- B. Toán học và Thống kê.
- C. Khoa học máy tính.
- D. Kiến thức chuyên môn.

> 💡 ✅ Đáp án hệ thống. Khoa học dữ liệu có ba trụ cột chính: Toán học & Thống kê, Khoa học máy tính và Kiến thức chuyên ngành; quản lý nhân sự không phải trụ cột cấu thành KHDL.

### 1.2. Vai trò của dữ liệu và quy trình khoa học dữ liệu (14 câu)

> 🔑 **Ghi nhớ:** Dữ liệu là nguyên liệu đầu vào để trích xuất tri thức, hỗ trợ ra quyết định — không phải để làm đẹp giao diện hay thay thế tư duy con người. Vòng đời dự án: xác định mục tiêu → thu thập → tiền xử lý (làm sạch, chuẩn hoá, tạo đặc trưng) → xây dựng mô hình (chọn thuật toán theo mục tiêu bài toán và đặc điểm dữ liệu) → trực quan hoá/truyền đạt kết quả.

**Câu 1.** _(câu 1)_ Trong bước xử lý dữ liệu, phân tích dữ liệu đóng vai trò gì? _(LTTN 1)_

- A. Xây dựng các mô hình học máy hiện đại.
- **B. Đánh giá chất lượng dữ liệu và đề xuất phương án xử lý sai sót.** ✅
- C. Thiết kế hệ thống lưu trữ dữ liệu một cách khoa học.
- D. Triển khai mô hình trong thực tế.

> 💡 ✅ Đáp án hệ thống. Phân tích dữ liệu ở bước này nhằm đánh giá chất lượng (lỗi, thiếu, ngoại lai) và đề xuất cách xử lý, chưa phải xây mô hình hay triển khai.

**Câu 2.** _(câu 3)_ Trong quy trình Khoa học dữ liệu, vai trò trung tâm của dữ liệu là gì? _(LTTN 1)_

- A. Làm đẹp giao diện phần mềm.
- **B. Là nguyên liệu đầu vào để trích xuất tri thức, hỗ trợ ra quyết định.** ✅
- C. Lưu trữ thông tin để phục vụ báo cáo khi cần thiết.
- D. Thay thế hoàn toàn tư duy của con người.

> 💡 ✅ Đáp án hệ thống. Dữ liệu là nguyên liệu đầu vào để trích xuất tri thức và hỗ trợ ra quyết định, không chỉ để lưu trữ/báo cáo và không thay thế tư duy con người.

**Câu 3.** _(câu 4)_ Công cụ thống kê cơ bản có thể được dùng để làm gì trong giai đoạn đầu của dự án phân tích kinh doanh? _(LTTN 1)_

- **A. Nhận diện xu hướng, tính thời vụ và mối quan hệ giữa các đại lượng.** ✅
- B. Xử lý dữ liệu thiếu.
- C. Xác định mục tiêu tối ưu hóa của doanh nghiệp.
- D. Kiểm tra khả năng áp dụng các mô hình với dữ liệu.

> 💡 ✅ Đáp án hệ thống. Ở giai đoạn đầu (khám phá dữ liệu), thống kê cơ bản dùng để nhận diện xu hướng, tính thời vụ và mối quan hệ giữa các biến, trước khi đến bước tiền xử lý hay xây mô hình.

**Câu 4.** _(câu 7)_ Bước Tiền xử lý dữ liệu (Data preprocessing) bao gồm những hoạt động nào? _(LTTN 1)_

- **A. Làm sạch dữ liệu, chuẩn hóa, và tạo đặc trưng mới.** ✅
- B. Xác định mục tiêu kinh doanh.
- C. Thu thập dữ liệu từ API.
- D. Nâng cấp hệ điều hành máy chủ.

> 💡 ✅ Đáp án hệ thống. Tiền xử lý dữ liệu gồm làm sạch, chuẩn hoá và tạo đặc trưng mới; xác định mục tiêu và thu thập dữ liệu là các bước trước đó trong vòng đời dự án.

**Câu 5.** _(câu 9)_ Việc lựa chọn thuật toán trong bước Xây dựng mô hình (Modeling) phụ thuộc chủ yếu vào yếu tố nào? _(LTTN 1)_

- A. Yêu cầu của bộ phận thiết kế đồ họa.
- B. Sở thích cá nhân của người xây dựng mô hình.
- **C. Mục tiêu bài toán và đặc điểm dữ liệu.** ✅
- D. Quy định pháp lý.

> 💡 ✅ Đáp án hệ thống. Chọn thuật toán phụ thuộc vào mục tiêu bài toán cần giải và đặc điểm của dữ liệu đang có, không phải sở thích cá nhân hay yếu tố bên ngoài.

**Câu 6.** _(câu 110)_ Mục tiêu chính của Phân tích dữ liệu (Data Analytics) là gì? _(Ôn tập tổng hợp)_

- A. Tự động hóa quy trình thu thập dữ liệu và bảo mật hệ thống mạng.
- **B. Khám phá thông tin hữu ích, kết luận và hỗ trợ ra quyết định từ dữ liệu.** ✅
- C. Tạo ra dữ liệu mới ngẫu nhiên.
- D. Thiết kế hạ tầng lưu trữ dữ liệu

> 💡 ✅ Đáp án hệ thống. Mục tiêu chính của phân tích dữ liệu là khai thác dữ liệu để tìm ra hiểu biết có giá trị, hỗ trợ phân tích, dự báo và ra quyết định — không phải tự động hoá hạ tầng hay tạo dữ liệu ngẫu nhiên.

**Câu 7.** _(câu 111)_ Đặc thù của dữ liệu trong kinh tế và kinh doanh khác biệt với dữ liệu vật lý là gì? _(Ôn tập Bài 1-2)_

- **A. Dữ liệu trong kinh tế và kinh doanh phản ánh hành vi của con người.** ✅
- B. Dữ liệu trong kinh tế và kinh doanh có tính khách quan và ổn định.
- C. Dữ liệu trong kinh tế và kinh doanh chủ yếu được thu nhận từ cảm biến và thiết bị tự động.
- D. Dữ liệu trong kinh tế và kinh doanh luôn tuân theo các định lý vật lý.

> 💡 ✅ Đáp án hệ thống. Dữ liệu trong kinh tế và kinh doanh phản ánh hành vi con người, chịu tác động của thông tin bất cân xứng và yếu tố vĩ mô, nên cần phân tích và giải thích thận trọng.

**Câu 8.** _(câu 113)_ Trong nền kinh tế số hiện đại, dữ liệu đóng vai trò quan trọng như thế nào? _(Ôn tập Bài 1-2)_

- A. Một sản phẩm phụ của quá trình vận hành.
- **B. Một tài sản chiến lược tạo lợi thế cạnh tranh.** ✅
- C. Một yếu tố kỹ thuật chỉ dành cho bộ phận công nghệ thông tin.
- D. Một gánh nặng và phải mất chi phí để lưu trữ.

> 💡 ✅ Đáp án hệ thống. Doanh nghiệp dùng dữ liệu để hiểu khách hàng, dự báo doanh thu, tối ưu tồn kho, đánh giá marketing và hỗ trợ ra quyết định — dữ liệu là nguồn lực chiến lược, không chỉ là sản phẩm phụ hay tài sản kỹ thuật.

**Câu 9.** _(câu 114)_ Bước đầu tiên và quan trọng nhất trong chu trình khai thác dữ liệu là gì? _(Ôn tập Bài 1-2)_

- **A. Hiểu nghiệp vụ và xác định bài toán.** ✅
- B. Mua phần mềm xử lý dữ liệu.
- C. Vẽ biểu đồ trực quan hóa.
- D. Viết mã nguồn cho mô hình.

> 💡 ✅ Đáp án hệ thống. Quy trình CRISP-DM bắt đầu từ Business Understanding: xác định mục tiêu, nhu cầu kinh doanh và chuyển đổi chúng thành bài toán dữ liệu cụ thể.

**Câu 10.** _(câu 115)_ Phạm vi ứng dụng của Khoa học dữ liệu bao trùm các lĩnh vực nào? _(Ôn tập Bài 1-2)_

- A. Chỉ giới hạn trong lĩnh vực kinh doanh.
- B. Chỉ trong lĩnh vực Khoa học máy tính.
- **C. Hầu hết các lĩnh vực: Kinh doanh, y tế, quản trị công, và hoạch định chính sách.** ✅
- D. Chỉ trong lĩnh vực nghiên cứu học thuật.

> 💡 ✅ Đáp án hệ thống. Khoa học dữ liệu là lĩnh vực liên ngành, được ứng dụng rộng rãi để khai thác dữ liệu, tạo tri thức và hỗ trợ ra quyết định ở nhiều lĩnh vực.

**Câu 11.** _(câu 116)_ Hoạt động chính trong bước Xác định bài toán là gì? _(Ôn tập Bài 1-2)_

- A. Cài đặt môi trường lập trình.
- **B. Xác định mục tiêu kinh doanh, tiêu chí thành công và chuyển đổi thành bài toán dữ liệu.** ✅
- C. Thu thập dữ liệu từ API.
- D. Xử lý giá trị bị thiếu (Missing values).

> 💡 ✅ Đáp án hệ thống. Bước đầu tiên của quy trình khai thác dữ liệu (Business Understanding) là xác định mục tiêu, nhu cầu kinh doanh và chuyển đổi chúng thành bài toán dữ liệu cụ thể, không bắt đầu bằng dữ liệu hay lập trình.

**Câu 12.** _(câu 117)_ Phân tích dữ liệu giúp bước xác định bài toán trong dự án Data Science như thế nào? _(Ôn tập Bài 1-2)_

- **A. Cung cấp các thông tin sơ bộ (Insights) để định hình hướng đi đúng đắn cho dự án.** ✅
- B. Xây dựng chuỗi các bước tự động hóa để thu thập, xử lý và chuyển đổi dữ liệu thô.
- C. Huấn luyện mô hình học máy.
- D. Thay thế hoàn toàn việc khảo sát thị trường.

> 💡 ✅ Đáp án hệ thống. Sau khi xác định vấn đề kinh doanh, cần hiểu dữ liệu và khám phá đặc tính của nó; các insight sơ bộ giúp làm rõ câu hỏi phân tích, phạm vi dữ liệu và hướng xử lý tiếp theo.

**Câu 13.** _(câu 120)_ Tại sao đánh giá mô hình cần đánh giá tác động thực tiễn thay vì chỉ đánh giá chỉ số kỹ thuật? _(Ôn tập Bài 1-2)_

- A. Để giảm bớt công việc cho đội ngũ kỹ thuật.
- B. Để tăng độ phức tạp cho mô hình.
- C. Vì chỉ số kỹ thuật không quan trọng, ban giám đốc doanh nghiệp không thể hiểu ý nghĩa của các chỉ số kỹ thuật này.
- **D. Vì mục đích cuối cùng của doanh nghiệp là hiệu quả hoạt động và lợi nhuận.** ✅

> 💡 ✅ Đáp án hệ thống. KHDL trong kinh tế và kinh doanh không chỉ cần mô hình chính xác mà còn phải giúp ra quyết định và tạo giá trị kinh tế; mô hình phải đáp ứng đúng mục tiêu kinh doanh, không chỉ đạt chỉ số kỹ thuật tốt.

**Câu 14.** _(câu 210)_ Bước Làm sạch dữ liệu trong bối cảnh phân tích kinh doanh thường bao gồm việc xử lý vấn đề nào? _(Ôn tập Bài 1/2/3/5)_

- **A. Xử lý dữ liệu bị thiếu hoặc trùng lặp.** ✅
- B. Xóa toàn bộ dữ liệu cũ trên 5 năm.
- C. Định dạng lại font chữ trong các báo cáo.
- D. Đầu tư các máy chủ mới.

> 💡 ✅ Đáp án hệ thống. Làm sạch dữ liệu tập trung xử lý các vấn đề chất lượng dữ liệu như giá trị thiếu hoặc trùng lặp, không liên quan đến font chữ hay hạ tầng máy chủ.

### 1.3. Vai trò nghề nghiệp trong khoa học dữ liệu (5 câu)

> 🔑 **Ghi nhớ:** Mỗi vị trí gắn với một mảng cụ thể — Operations Analyst tối ưu quy trình vận hành/chuỗi cung ứng, Financial Data Analyst dự báo tài chính và phân tích báo cáo; kỹ năng truyền đạt kết quả là "kể chuyện bằng dữ liệu" (data storytelling), không phải kỹ năng kỹ thuật (pipeline, deep learning, hạ tầng).

**Câu 1.** _(câu 5)_ Chuyên gia phân tích dữ liệu cần kỹ năng gì để truyền đạt kết quả? _(LTTN 1)_

- **A. Kể chuyện bằng dữ liệu (data storytelling)** ✅
- B. Thiết kế pipeline dữ liệu
- C. Xây dựng mô hình deep learning
- D. Quản lý hạ tầng đám mây

> 💡 ✅ Đáp án hệ thống. Truyền đạt kết quả phân tích cho người không chuyên môn cần kỹ năng kể chuyện bằng dữ liệu (data storytelling), khác với các kỹ năng kỹ thuật như pipeline, mô hình hay hạ tầng.

**Câu 2.** _(câu 8)_ Operations Analyst tối ưu hóa điều gì? _(LTTN 1)_

- **A. Quy trình vận hành và chuỗi cung ứng** ✅
- B. Mô hình học máy
- C. Hạ tầng dữ liệu
- D. Trải nghiệm nhân viên

> 💡 ✅ Đáp án hệ thống. Operations Analyst tập trung tối ưu quy trình vận hành và chuỗi cung ứng, khác với Financial Data Analyst (tài chính) hay các vai trò kỹ thuật khác.

**Câu 3.** _(câu 10)_ Financial Data Analyst chịu trách nhiệm gì? _(LTTN 1)_

- **A. Dự báo tài chính và phân tích báo cáo** ✅
- B. Xây dựng pipeline dữ liệu
- C. Triển khai mô hình học máy
- D. Trực quan hóa hành vi người dùng

> 💡 ✅ Đáp án hệ thống. Financial Data Analyst chịu trách nhiệm dự báo tài chính và phân tích báo cáo, khác với các vai trò kỹ thuật như xây pipeline hay triển khai mô hình.

**Câu 4.** _(câu 112)_ Marketing Analyst cần kỹ năng nào? _(Ôn tập Bài 1-2)_

- **A. Phân tích hiệu quả chi phí quảng cáo** ✅
- B. Thiết kế hệ thống ETL/ELT
- C. Xây dựng mô hình deep learning
- D. Quản lý hạ tầng đám mây

> 💡 ✅ Đáp án hệ thống. Một số ứng dụng KHDL trong marketing là phân nhóm khách hàng, dự đoán khách hàng tiềm năng và đánh giá hiệu quả quảng cáo, nên Marketing Analyst cần phân tích hiệu quả chi phí quảng cáo.

**Câu 5.** _(câu 209)_ Chuyên gia phân tích dữ liệu tập trung vào nhiệm vụ gì? _(Ôn tập Bài 1/2/3/5)_

- A. Xây dựng pipeline dữ liệu
- **B. Khám phá xu hướng và diễn giải dữ liệu** ✅
- C. Triển khai mô hình học máy
- D. Thiết kế hạ tầng dữ liệu

> 💡 ✅ Đáp án hệ thống. Chuyên gia phân tích dữ liệu (Data Analyst) tập trung vào khám phá xu hướng và diễn giải dữ liệu để hỗ trợ ra quyết định, khác với vai trò xây dựng hạ tầng hay triển khai mô hình.

## Bài 2 — Ngôn ngữ lập trình Python, phần 1

### 2.1. Biến và quy tắc đặt tên (4 câu)

> 🔑 **Ghi nhớ:** Tên biến hợp lệ không được bắt đầu bằng chữ số (vd. `2value` sai, `value2` đúng). Khai báo biến chỉ cần gán trực tiếp `x = 5`, không cần khai kiểu như C/Java. Hàm `type(x)` kiểm tra kiểu dữ liệu của biến.

**Câu 1.** _(câu 15)_ Trong ngôn ngữ Python, tên biến nào sau đây không hợp lệ? _(LTTN 2)_

- A. _count
- B. value2
- **C. 2value** ✅
- D. my_value

> 💡 ✅ Đáp án hệ thống. Tên biến Python không được bắt đầu bằng chữ số; `2value` sai, còn lại (bắt đầu bằng gạch dưới hoặc chữ cái) đều hợp lệ.

**Câu 2.** _(câu 17)_ Lệnh kiểm tra kiểu dữ liệu của biến x trong Python là gì? _(LTTN 2)_

- A. check(x)
- B. getType(x)
- C. inspect(x)
- **D. type(x)** ✅

> 💡 ✅ Đáp án hệ thống. Hàm có sẵn `type(x)` trả về kiểu dữ liệu của biến x; các tên hàm còn lại không tồn tại trong Python chuẩn.

**Câu 3.** _(câu 20)_ Câu lệnh nào sau đây khai báo biến hợp lệ trong Python? _(LTTN 2)_

- **A. x = 5** ✅
- B. int x = 5
- C. var x = 5
- D. declare x = 5

> 💡 ✅ Đáp án hệ thống. Python không cần khai kiểu, chỉ cần gán trực tiếp `x = 5`; cú pháp kiểu C/Java (`int x = 5`) hay JavaScript (`var x = 5`) không hợp lệ.

**Câu 4.** _(câu 211)_ Điều nào sau đây là đúng khi nói về cú pháp Python? _(Ôn tập Bài 1/2/3/5)_

- A. Python không phân biệt chữ hoa–thường
- B. Python chỉ phân biệt chữ hoa–thường ở tên file
- **C. Python phân biệt chữ hoa–thường** ✅
- D. Python chỉ phân biệt chữ hoa–thường trong comment

> 💡 ✅ Đáp án hệ thống. Python là ngôn ngữ phân biệt chữ hoa-thường (case-sensitive): `value` và `Value` là hai biến khác nhau.

### 2.2. List — kiểu tuần tự có thể thay đổi (7 câu)

> 🔑 **Ghi nhớ:** List dùng `[]`, có thể sửa phần tử qua chỉ số (`list[0] = ...`) và truy cập chỉ số âm từ cuối (`list[-1]`). Gán `y = x` chỉ tạo thêm một tên trỏ tới cùng list — sửa qua `x` thì `y` cũng thay đổi theo (không phải sao chép).

**Câu 1.** _(câu 13)_ Cho đoạn mã sau, kết quả in ra là gì?
thuc_don = ["Cà phê đen", "Cà phê sữa", "Trà đào"]
thuc_don[0] = "Cà phê muối"
print(thuc_don[0], "-", thuc_don[-1]) _(LTTN 2)_

- A. Cà phê đen - Trà đào
- **B. Cà phê muối - Trà đào** ✅
- C. Cà phê muối - Cà phê đen
- D. Lỗi vì list bất biến

> 💡 ✅ Đáp án hệ thống. List có thể sửa phần tử qua chỉ số nên `thuc_don[0]` đổi thành "Cà phê muối"; `thuc_don[-1]` lấy phần tử cuối là "Trà đào".

**Câu 2.** _(câu 16)_ Điều gì xảy ra khi thực hiện các phép gán sau:
x = [1, 2, 3]
y = x
x[0] = 5 _(LTTN 2)_

- A. y sẽ giữ nguyên giá trị [1, 2, 3]
- **B. y sẽ thay đổi thành [5, 2, 3]** ✅
- C. Tạo ra lỗi vì danh sách là bất biến
- D. y và x sẽ trở thành hai đối tượng khác nhau

> 💡 ✅ Đáp án hệ thống. `y = x` chỉ gán thêm một tên tham chiếu tới cùng một list; sửa qua `x` thì `y` cũng thấy thay đổi vì cả hai cùng trỏ tới một đối tượng.

**Câu 3.** _(câu 94)_ Kết quả của đoạn mã sau là gì?
x = [1, 2, 3]
print(x[-1]) _(Ôn tập tổng hợp)_

- A. 1
- B. 2
- **C. 3** ✅
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Chỉ số -1 luôn trỏ tới phần tử cuối cùng của list; với x=[1,2,3], phần tử cuối là 3.

**Câu 4.** _(câu 98)_ Trong Python, câu lệnh tạo danh sách (list) rỗng là gì? _(Ôn tập tổng hợp)_

- **A. list()** ✅
- B. [,]
- C. {}
- D. ()

> 💡 ✅ Đáp án hệ thống. `list()` tạo một danh sách rỗng (tương đương `[]`); `{}` tạo dict rỗng, `()` tạo tuple rỗng, `[,]` không hợp lệ.

**Câu 5.** _(câu 121)_ Kết quả của đoạn mã sau là gì?
x = [1, 2, 3]
x.append(4)
print(x) _(Ôn tập Bài 1-2)_

- A. [1, 2, 3]
- B. [4, 1, 2, 3]
- C. [1, 2, 3, 1]
- **D. [1, 2, 3, 4]** ✅

> 💡 ✅ Đáp án hệ thống. `append()` thêm một phần tử vào cuối danh sách và thay đổi trực tiếp list (vì list là kiểu thay đổi được); sau `x.append(4)`, danh sách trở thành [1, 2, 3, 4].

**Câu 6.** _(câu 125)_ Kết quả của đoạn mã sau là gì?
x = [1, 2, 3]
print(2 in x) _(Ôn tập Bài 1-2)_

- **A. True** ✅
- B. False
- C. Không xác định
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Toán tử `in` kiểm tra một phần tử có nằm trong list/chuỗi/tuple/set hay không; số 2 có trong [1,2,3] nên kết quả True.

**Câu 7.** _(câu 126)_ Kết quả của đoạn mã sau là gì?
a = [1, 2, 3]
a[0] = 10
print(a) _(Ôn tập Bài 1-2)_

- A. [1, 2, 3]
- **B. [10, 2, 3]** ✅
- C. [1, 10, 3]
- D. [10, 1, 3]

> 💡 ✅ Đáp án hệ thống. List là kiểu thay đổi được (mutable); `a[0] = 10` thay phần tử ở vị trí 0 thành 10, danh sách trở thành [10, 2, 3].

### 2.3. Tuple — kiểu tuần tự bất biến (4 câu)

> 🔑 **Ghi nhớ:** Tuple dùng `()`, một khi tạo thì **không sửa được phần tử** — gán lại chỉ số (`t[i] = ...`) luôn báo lỗi `TypeError`. Hai tuple có thể nối bằng `+`, giữ nguyên thứ tự từng tuple gốc (không đảo chỗ).

**Câu 1.** _(câu 11)_ Câu lệnh nào sau đây tạo ra một tuple trong Python? _(LTTN 2)_

- A. t = [1, 2, 3]
- **B. t = (1, 2, 3)** ✅
- C. t = {1, 2, 3}
- D. t = <1, 2, 3>

> 💡 ✅ Đáp án hệ thống. Tuple được tạo bằng dấu ngoặc tròn `()`; `[]` là list, `{}` là set/dict, `<>` không phải cú pháp Python hợp lệ.

**Câu 2.** _(câu 12)_ Kết quả của đoạn mã sau là gì?
x = (1, 2, 3)
x[0] = 5
print(x) _(LTTN 2)_

- A. (1, 2, 3)
- B. (5, 2, 3)
- C. [5, 2, 3]
- **D. TypeError** ✅

> 💡 ✅ Đáp án hệ thống. Tuple bất biến nên gán lại phần tử theo chỉ số sẽ báo lỗi `TypeError: 'tuple' object does not support item assignment`.

**Câu 3.** _(câu 14)_ Kết quả của đoạn mã sau là gì?
t = (1, 2, 3)
t[1] = 5
print(t) _(LTTN 2)_

- A. 5
- B. (1, 5, 3)
- C. (1, 2, 3)
- **D. Lỗi** ✅

> 💡 ✅ Đáp án hệ thống. Tuple bất biến, không sửa được phần tử qua chỉ số nên câu lệnh `t[1] = 5` gây lỗi `TypeError`.

**Câu 4.** _(câu 18)_ Kết quả của đoạn mã sau là gì?
t = (1, 2) + (3, 4)
print(t) _(LTTN 2)_

- A. [1, 2, 3, 4]
- B. (3, 4, 1, 2)
- **C. (1, 2, 3, 4)** ✅
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Toán tử `+` nối hai tuple theo đúng thứ tự xuất hiện, kết quả vẫn là tuple: (1, 2, 3, 4).

### 2.4. Chuỗi (string) và slicing (3 câu)

> 🔑 **Ghi nhớ:** Cắt chuỗi bằng chỉ số âm lấy từ cuối lên: `s[-2:]` lấy 2 ký tự cuối cùng.

**Câu 1.** _(câu 19)_ Kết quả của đoạn mã sau là gì?
s = "abcdef"
print(s[-2:]) _(LTTN 2)_

- **A. "ef"** ✅
- B. "de"
- C. "ba"
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Chỉ số âm đếm từ cuối chuỗi; `s[-2:]` lấy từ ký tự thứ 2 từ cuối đến hết, tức "ef".

**Câu 2.** _(câu 123)_ Kết quả của đoạn mã sau là gì?
s = "abcdef"
print(s[1:4]) _(Ôn tập Bài 1-2)_

- A. "abc"
- **B. "bcd"** ✅
- C. "cde"
- D. "bcde"

> 💡 ✅ Đáp án hệ thống. Slicing `s[1:4]` lấy ký tự từ vị trí 1 đến trước vị trí 4 (vị trí 1, 2, 3), với s="abcdef" là "b","c","d" → "bcd".

**Câu 3.** _(câu 127)_ Trong Python, giá trị của biểu thức sau là gì?
"abc"[1] + "xyz"[0] _(Ôn tập Bài 1-2)_

- A. "ay"
- B. "by"
- **C. "bx"** ✅
- D. "az"

> 💡 ✅ Đáp án hệ thống. Chuỗi đánh chỉ số từ 0; "abc"[1]="b", "xyz"[0]="x"; toán tử `+` nối chuỗi nên "b"+"x"="bx".

### 2.5. Kiểu số và toán tử so sánh (4 câu)

> 🔑 **Ghi nhớ:** Toán tử `==` so sánh theo **giá trị**, không phân biệt kiểu int/float: `5 == 5.0` cho `True`.

**Câu 1.** _(câu 96)_ Kết quả của đoạn mã sau là gì?
print(5 == 5.0) _(Ôn tập tổng hợp)_

- **A. True** ✅
- B. False
- C. Lỗi
- D. Không in gì

> 💡 ✅ Đáp án hệ thống. Toán tử `==` so sánh theo giá trị, không phân biệt kiểu int/float; 5 và 5.0 có cùng giá trị nên kết quả là True.

**Câu 2.** _(câu 122)_ Trong Python, kết quả của biểu thức sau là gì?
2 ** 3 * 3 _(Ôn tập Bài 1-2)_

- **A. 24** ✅
- B. 512
- C. 18
- D. 8

> 💡 ✅ Đáp án hệ thống. Phép `**` (lũy thừa) có mức ưu tiên cao hơn `*` (nhân), nên tính trước: 2**3=8, rồi 8*3=24.

**Câu 3.** _(câu 124)_ Trong Python, kết quả của biểu thức sau là gì?
10 % 3 * 2 _(Ôn tập Bài 1-2)_

- A. 1
- **B. 2** ✅
- C. 4
- D. 6

> 💡 ✅ Đáp án hệ thống. `%` và `*` cùng mức ưu tiên, tính trái sang phải: 10%3=1, rồi 1*2=2.

**Câu 4.** _(câu 129)_ Trong Python, hàm nào dùng để chuyển một chuỗi số như "25" thành số nguyên? _(Ôn tập Bài 1-2)_

- A. str("25")
- **B. int("25")** ✅
- C. float("25")
- D. bool("25")

> 💡 ✅ Đáp án hệ thống. `int()` chuyển giá trị sang số nguyên; `int("25")` biến chuỗi "25" thành số nguyên 25, khác với `str()`(giữ chuỗi), `float()`(25.0) hay `bool()`(True).

### 2.6. Tập hợp (set) (1 câu)

> 🔑 **Ghi nhớ:** `set` không cho phần tử trùng lặp — Python tự loại bỏ bản lặp khi khai báo; dùng `len()` để đếm số phần tử thực sự.

**Câu 1.** _(câu 128)_ Cho đoạn mã sau, kết quả in ra là gì?
nhom = {"cà phê", "trà", "cà phê"}
print(len(nhom)) _(Ôn tập Bài 1-2)_

- A. 3
- **B. 2** ✅
- C. 1
- D. Lỗi vì set không cho phần tử trùng

> 💡 ✅ Đáp án hệ thống. Set không cho phần tử trùng lặp, Python tự loại bỏ bản lặp; {"cà phê","trà","cà phê"} chỉ còn 2 phần tử thực sự, nên len(nhom)=2.

## Bài 3 — Ngôn ngữ lập trình Python, phần 2

### 3.1. Cấu trúc điều kiện if / elif / else (2 câu)

> 🔑 **Ghi nhớ:** Python không dùng dấu ngoặc `{}` để gom khối lệnh như C/Java — khối lệnh thuộc if/elif/else được xác định bằng **thụt lề (indentation)**, bắt buộc phải nhất quán. Thiếu/sai thụt lề là lỗi, không phải lỗi cú pháp dấu hai chấm hay thứ tự elif/else. ⚡ Đề hay cho cấu trúc if/elif/else đúng cú pháp dấu `:` nhưng ẩn/xoá phần thụt lề khi hiển thị — hệ thống vẫn chấm là **sai về thụt lề**.

**Câu 1.** _(câu 23)_ Cấu trúc if sau đây có hợp lệ không?
if x > 5:
    print("X is greater than 5")
elif x == 5:
    print("X is equal to 5")
else:
    print("X is less than 5") ❌ _(LTTN 3)_

- A. Hợp lệ
- B. Sai về cú pháp do thừa dấu hai chấm (:)
- **C. Sai về thụt lề (indentation)** ✅
- D. Sai về thứ tự câu lệnh elif và else

> 💡 ✅ Đáp án hệ thống. Cấu trúc if/elif/else đúng cú pháp dấu hai chấm, nhưng thân lệnh của mỗi nhánh phải được thụt lề nhất quán theo quy định của Python — đây là yếu tố quyết định tính hợp lệ.

**Câu 2.** _(câu 202)_ Trong Python, điều gì sẽ xảy ra nếu không có khối else trong cấu trúc if? _(Ôn tập tổng hợp)_

- **A. Không làm gì khi điều kiện không thỏa mãn** ✅
- B. Luôn phát sinh lỗi
- C. Cấu trúc if không hợp lệ
- D. Các câu lệnh khác trong chương trình không được thực thi

> 💡 ✅ Đáp án hệ thống. Khối `else` là tuỳ chọn; nếu điều kiện `if` sai (False) và không có `else`, chương trình bỏ qua và đi tiếp xuống dưới, không gây lỗi.

### 3.2. Vòng lặp for và while (8 câu)

> 🔑 **Ghi nhớ:** `while` kiểm tra điều kiện trước mỗi vòng lặp, dùng khi **không biết trước** số lần lặp; `for` dùng khi **biết trước** số lần lặp (duyệt qua một dãy/range). Lặp qua từng bước tăng/giảm biến đếm để xác định kết quả in ra.

**Câu 1.** _(câu 22)_ Kết quả của đoạn mã sau là gì?
x = 0
while x < 3:
    print(x, end=' ')
    x += 1 _(LTTN 3)_

- **A. 0 1 2** ✅
- B. 1 2 3
- C. 0 1 2 3
- D. Lỗi vòng lặp vô hạn

> 💡 ✅ Đáp án hệ thống. Vòng lặp in x rồi tăng x lên 1, dừng khi x = 3 (không in 3 vì điều kiện `x < 3` đã sai): kết quả 0 1 2.

**Câu 2.** _(câu 25)_ Trong Python, điểm khác biệt chính giữa vòng lặp for và while là gì? _(LTTN 3)_

- **A. Vòng lặp for biết số lần lặp trước, vòng lặp while không biết trước số lần lặp** ✅
- B. Vòng lặp for cần điều kiện dừng, vòng lặp while không cần
- C. Vòng lặp while cần điều kiện trước khi bắt đầu lặp, vòng lặp for thì không
- D. Cả hai đều có thể sử dụng mà không cần điều kiện dừng

> 💡 ✅ Đáp án hệ thống. `for` dùng khi đã biết trước số lần lặp (duyệt một dãy/range), `while` dùng khi chưa biết trước, lặp đến khi điều kiện sai.

**Câu 3.** _(câu 29)_ Kết quả của đoạn mã sau là gì?
x = 7
while x > 0:
    if x % 2 == 0:
        print(x, end=' ')
    x -= 1 _(LTTN 3)_

- A. 7 6 5 4 3 2 1
- **B. 6 4 2** ✅
- C. 5 4 3 2 1
- D. 7 5 3 1

> 💡 ✅ Đáp án hệ thống. Vòng lặp giảm dần x từ 7 về 1, chỉ in các giá trị chẵn gặp phải: 6, 4, 2.

**Câu 4.** _(câu 130)_ Kết quả của đoạn mã sau là gì?
count = 0
while count < 5:
    count += 2
print(count) _(Ôn tập Bài 3/5)_

- A. 4
- B. 5
- **C. 6** ✅
- D. 7

> 💡 ✅ Đáp án hệ thống. count tăng dần 0→2→4→6; ở count=4 vẫn <5 nên cộng tiếp thành 6, lúc đó 6<5 sai nên vòng lặp dừng, in ra 6.

**Câu 5.** _(câu 131)_ Trong Python, vòng lặp for có thể thực hiện trên (các) kiểu dữ liệu nào? _(Ôn tập Bài 3/5)_

- A. Chuỗi
- B. List
- C. Tuple
- **D. Tất cả các phương án đều đúng** ✅

> 💡 ✅ Đáp án hệ thống. Vòng lặp `for` duyệt qua mọi đối tượng có thể lặp (iterable): chuỗi, list, tuple đều hợp lệ.

**Câu 6.** _(câu 132)_ Kết quả của đoạn mã sau là gì?
x = 10
while x >= 5:
    x -= 3
print(x) _(Ôn tập Bài 3/5)_

- A. -2
- B. 1
- C. 2
- **D. 4** ✅

> 💡 ✅ Đáp án hệ thống. x giảm dần 10→7→4; ở x=7 vẫn >=5 nên trừ tiếp thành 4, lúc đó 4>=5 sai nên vòng lặp dừng, in ra 4.

**Câu 7.** _(câu 133)_ Kết quả của đoạn mã sau là gì?
for i in [1, 2, 3]:
    if i % 2 == 0:
        print(i) _(Ôn tập Bài 3/5)_

- A. 1
- **B. 2** ✅
- C. 3
- D. 1 2

> 💡 ✅ Đáp án hệ thống. Chỉ i=2 thoả điều kiện chia hết cho 2 (số chẵn), nên chương trình chỉ in ra 2.

**Câu 8.** _(câu 204)_ Vòng lặp while trong Python sẽ dừng khi nào? _(Ôn tập tổng hợp)_

- A. Khi đã đạt số lần lặp xác định trước
- **B. Khi điều kiện lặp trở thành False** ✅
- C. Khi gặp câu lệnh continue
- D. Sau khi lặp ít nhất một lần

> 💡 ✅ Đáp án hệ thống. `while` chạy chừng nào điều kiện còn True và dừng ngay khi điều kiện trở thành False; khác với `for` vốn dừng khi đã duyệt hết các phần tử.

### 3.3. Hàm số (def, return) (8 câu)

> 🔑 **Ghi nhớ:** Định nghĩa hàm bằng từ khoá `def`. Hàm không có câu lệnh `return` thì vẫn trả về giá trị `None` (không phải lỗi, không phải `0` hay chuỗi rỗng).

**Câu 1.** _(câu 26)_ Trong Python, điều gì xảy ra khi hàm không có câu lệnh return? _(LTTN 3)_

- A. Python báo lỗi
- **B. Hàm trả về None** ✅
- C. Hàm trả về 0
- D. Hàm trả về chuỗi rỗng

> 💡 ✅ Đáp án hệ thống. Hàm không có `return` tường minh sẽ tự động trả về `None`, không gây lỗi và không phải `0` hay chuỗi rỗng.

**Câu 2.** _(câu 27)_ Hàm trong Python được định nghĩa bằng từ khóa nào? _(LTTN 3)_

- A. function
- B. define
- **C. def** ✅
- D. func

> 💡 ✅ Đáp án hệ thống. Python dùng từ khoá `def` để định nghĩa hàm, ví dụ `def ten_ham(...):`.

**Câu 3.** _(câu 93)_ Kết quả của đoạn mã sau là gì?
def func():
    return 5
    print("Hello")
print(func()) _(Ôn tập tổng hợp)_

- A. Hello
- **B. 5** ✅
- C. 5 và Hello
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. `return` kết thúc hàm ngay lập tức; mọi câu lệnh sau `return` trong hàm không bao giờ chạy, nên `print("Hello")` bị bỏ qua và `print(func())` chỉ in ra 5.

**Câu 4.** _(câu 136)_ Kết quả của đoạn mã sau là gì?
def f():
    return 5
print(f() + 3) _(Ôn tập Bài 3/5)_

- A. 5
- **B. 8** ✅
- C. 53
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. `f()` trả về 5, cộng thêm 3 bằng phép `+` số học thông thường cho kết quả 8.

**Câu 5.** _(câu 137)_ Kết quả của đoạn mã sau là gì?
def test(a, b=2):
    print(a + b)
test(3) _(Ôn tập Bài 3/5)_

- A. 2
- B. 3
- **C. 5** ✅
- D. 2 3 5

> 💡 ✅ Đáp án hệ thống. Tham số `b=2` là giá trị mặc định, dùng khi không truyền đối số cho b; `test(3)` nên a=3, b=2, in ra a+b=5.

**Câu 6.** _(câu 138)_ Kết quả của đoạn mã sau là gì?
def add(a, b):
    print(a + b, end=' ')
x = add(2, 3)
print(x) _(Ôn tập Bài 3/5)_

- **A. 5 None** ✅
- B. None 5
- C. 5 5
- D. 2 3

> 💡 ✅ Đáp án hệ thống. Hàm `add` chỉ `print` chứ không `return`, nên giá trị trả về mặc định là `None`; lệnh in bên trong hàm chạy trước cho ra "5 ", sau đó `x` là `None` nên `print(x)` in thêm "None", tổng cộng "5 None".

**Câu 7.** _(câu 203)_ Kết quả của đoạn mã sau là gì?
x = 5
def f():
    x = 10
f()
print(x) _(Ôn tập tổng hợp)_

- A. 10
- **B. 5** ✅
- C. None
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Biến gán bên trong hàm là biến cục bộ, chỉ tồn tại trong phạm vi hàm; `x = 10` trong `f()` không ảnh hưởng tới `x` bên ngoài, nên sau khi gọi hàm, `x` ngoài vẫn là 5.

**Câu 8.** _(câu 212)_ Câu nào sau đây là cú pháp đúng để định nghĩa hàm trong Python? _(Ôn tập Bài 1/2/3/5)_

- A. def myFunc:
- **B. def myFunc():** ✅
- C. create function myFunc():
- D. function myFunc():

> 💡 ✅ Đáp án hệ thống. Khai báo hàm trong Python dùng từ khoá `def`, theo sau là tên hàm và cặp ngoặc đơn `()`, kết thúc bằng dấu `:`.

### 3.4. Từ điển (dict) (8 câu)

> 🔑 **Ghi nhớ:** `d.keys()` lấy danh sách khoá, `d.values()` lấy danh sách giá trị, `d.items()` lấy từng cặp (khoá, giá trị). Gán `d["khoá_mới"] = giá_trị` cho khoá chưa tồn tại sẽ **thêm mới** cặp đó vào dictionary, không báo lỗi.

**Câu 1.** _(câu 21)_ Trong Python, câu lệnh trả về danh sách các key của từ điển d là gì? _(LTTN 3)_

- A. d.values()
- **B. d.keys()** ✅
- C. d.items()
- D. d.get()

> 💡 ✅ Đáp án hệ thống. `d.keys()` trả về danh sách các khoá của dictionary; `d.values()` trả về giá trị, `d.items()` trả về cặp (khoá, giá trị).

**Câu 2.** _(câu 28)_ Trong Python, lệnh trả về danh sách các values của từ điển d là gì? _(LTTN 3)_

- A. d.items()
- B. d.get_values()
- C. d.all()
- **D. d.values()** ✅

> 💡 ✅ Đáp án hệ thống. `d.values()` trả về danh sách các giá trị của dictionary; `d.get_values()` và `d.all()` không phải phương thức có sẵn của dict.

**Câu 3.** _(câu 30)_ Cho từ điển d = {"a": 1, "b": 2}. Lệnh d["c"] = 3 làm gì? _(LTTN 3)_

- A. Gây lỗi
- B. Không thay đổi gì
- **C. Thêm key "c" với giá trị 3** ✅
- D. Xóa toàn bộ dictionary

> 💡 ✅ Đáp án hệ thống. Gán giá trị cho một khoá chưa tồn tại trong dictionary sẽ tự động thêm cặp khoá-giá trị mới, không báo lỗi.

**Câu 4.** _(câu 134)_ Kết quả của đoạn mã sau là gì?
d = {"a": 1, "b": 2}
d["a"] = 5
print(d["a"]) _(Ôn tập Bài 3/5)_

- A. 1
- **B. 5** ✅
- C. True
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Gán `d["a"] = 5` cập nhật giá trị của khoá "a" đã tồn tại trong dict, nên `d["a"]` sau đó là 5.

**Câu 5.** _(câu 196)_ Trong Python, kiểu Dictionary có cho phép trùng key không? _(Ôn tập tổng hợp)_

- A. Có
- **B. Không** ✅
- C. Tùy phiên bản Python
- D. Chỉ khi có cùng value

> 💡 ✅ Đáp án hệ thống. Khoá (key) trong dictionary phải duy nhất; nếu khai báo hai cặp cùng khoá thì cặp sau ghi đè cặp trước, nên từ điển không bao giờ chứa hai khoá giống hệt nhau.

**Câu 6.** _(câu 197)_ Kết quả của đoạn mã sau là gì?
d = {"a": [1,2,3]}
d["a"].append(4)
print(d["a"]) _(Ôn tập tổng hợp)_

- A. [1, 2, 3]
- B. [4]
- **C. [1, 2, 3, 4]** ✅
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Giá trị của khoá có thể là list; `d["a"]` là [1,2,3], gọi `.append(4)` thêm 4 vào cuối, thành [1, 2, 3, 4].

**Câu 7.** _(câu 207)_ Kết quả của đoạn mã sau là gì?
d = {"x": 1, "y": 2}
print("x" in d) _(Ôn tập tổng hợp)_

- **A. True** ✅
- B. False
- C. None
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Toán tử `in` với dictionary kiểm tra theo khoá (key); "x" là một khoá có trong d nên kết quả True.

**Câu 8.** _(câu 213)_ Kết quả của đoạn mã sau là gì?
d = {"a": 1, "a": 2}
print(d["a"]) _(Ôn tập Bài 1/2/3/5)_

- A. 1
- **B. 2** ✅
- C. Không xác định
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. Khoá trong dict phải duy nhất; khi khai báo trùng khoá, giá trị khai báo sau ghi đè giá trị trước, nên `d["a"]` là 2.

### 3.5. Chỉ mục DataFrame — loc vs iloc (1 câu)

> 🔑 **Ghi nhớ:** `.loc` chọn theo **nhãn** (tên cột/index, vd `'A'`), `.iloc` chọn theo **vị trí số nguyên** (vd `0`, `1:3`) — dùng nhãn chuỗi với `.iloc` (`df.iloc[1:3, 'A']`) luôn báo lỗi. ⚠️ Nội dung Pandas, xuất hiện trong LTTN Bài 3 dù theo đề cương chính thức thuộc Bài 5.

**Câu 1.** _(câu 24)_ Với DataFrame df, lệnh nào không hợp lệ? _(LTTN 3)_

- A. df.loc[1:3, 'A']
- **B. df.iloc[1:3, 'A']** ✅
- C. df.loc[:, ['A','B']]
- D. df.iloc[:, :3]

> 💡 ✅ Đáp án hệ thống. `.iloc` chỉ nhận chỉ số vị trí (số nguyên), không nhận nhãn cột dạng chuỗi như `'A'` — `df.iloc[1:3, 'A']` không hợp lệ, phải dùng `.loc` khi chọn theo tên cột.

## Bài 5 — Thư viện Pandas

### 5.1. DataFrame và Series — cấu trúc cơ bản (7 câu)

> 🔑 **Ghi nhớ:** `DataFrame` biểu diễn dữ liệu dạng bảng (hàng × cột); `Series` là một cột/mảng 1 chiều có chỉ số. Cả chỉ số hàng (index) và chỉ số cột (columns) của DataFrame **đều có thể có tên**. Series tạo mặc định (không đặt index riêng) có chỉ số kiểu `RangeIndex(start=0, stop=n, step=1)`.

**Câu 1.** _(câu 34)_ Cấu trúc dữ liệu nào trong Pandas biểu diễn dữ liệu dạng bảng chữ nhật? _(LTTN 5)_

- A. Series
- **B. DataFrame** ✅
- C. Index
- D. Panel

> 💡 ✅ Đáp án hệ thống. DataFrame là cấu trúc bảng 2 chiều (hàng × cột) của Pandas; Series là mảng 1 chiều, Index là chỉ số, Panel không còn được dùng trong Pandas hiện đại.

**Câu 2.** _(câu 35)_ Trong DataFrame, chỉ số hàng và chỉ số cột có thể có tên không? _(LTTN 5)_

- A. Chỉ chỉ số hàng có tên
- B. Chỉ chỉ số cột có tên
- **C. Có, cả hai đều có thể có tên** ✅
- D. Không, cả hai đều không thể có tên

> 💡 ✅ Đáp án hệ thống. Cả index (chỉ số hàng) và columns (chỉ số cột) của DataFrame đều có thuộc tính `.name` và có thể được đặt tên.

**Câu 3.** _(câu 39)_ Kết quả của đoạn code sau là gì?
import pandas as pd
obj = pd.Series([4, 7, -5, 3])
print(obj.index) _(LTTN 5)_

- A. [0, 1, 2, 3]
- **B. RangeIndex(start=0, stop=4, step=1)** ✅
- C. array([0, 1, 2, 3])
- D. Index([0, 1, 2, 3])

> 💡 ✅ Đáp án hệ thống. Series tạo không chỉ định index riêng sẽ mặc định dùng `RangeIndex`, in ra có dạng `RangeIndex(start=0, stop=4, step=1)`.

**Câu 4.** _(câu 139)_ Nếu không chỉ định index khi tạo Series, thư viện Pandas sẽ thực hiện điều gì? _(Ôn tập Bài 5)_

- **A. Sinh index số nguyên liên tục đầu từ 0** ✅
- B. Không có index
- C. Gán giá trị None cho index
- D. Báo lỗi

> 💡 ✅ Đáp án hệ thống. Khi khởi tạo Series hoặc DataFrame mà không truyền tham số index, Pandas tự động sinh chỉ mục là các số nguyên liên tục bắt đầu từ 0.

**Câu 5.** _(câu 142)_ Trong ngôn ngữ Python, với DataFrame df, câu lệnh df.tail() sẽ trả kết quả là gì? _(Ôn tập Bài 5)_

- A. Trả về hàng cuối cùng của DataFrame
- **B. Trả về 5 hàng cuối của DataFrame** ✅
- C. Trả về các cột cuối của DataFrame
- D. Trả về index cuối của DataFrame

> 💡 ✅ Đáp án hệ thống. `df.tail(n)` trả về n dòng cuối cùng của DataFrame; n mặc định là 5 khi không truyền giá trị.

**Câu 6.** _(câu 146)_ Trong thư viện Pandas, ta có thể tạo một Series từ list [1, 2, 3] bằng lệnh nào? _(Ôn tập Bài 5)_

- A. pd.DataFrame([1,2,3])
- **B. pd.Series([1,2,3])** ✅
- C. pd.Series(1,2,3)
- D. pd.Series{[1,2,3]}

> 💡 ✅ Đáp án hệ thống. Khởi tạo Series dùng hàm tạo `pd.Series(data)` với data là một list các phần tử.

**Câu 7.** _(câu 147)_ Trong thư viện Pandas, lệnh tạo DataFrame từ dict {"A":[1,2], "B":[3,4]} là gì? _(Ôn tập Bài 5)_

- A. pd.Series({"A":[1,2], "B":[3,4]})
- B. np.array({"A":[1,2], "B":[3,4]})
- C. pd.table({"A":[1,2], "B":[3,4]})
- **D. pd.DataFrame( {"A":[1,2], "B":[3,4]})** ✅

> 💡 ✅ Đáp án hệ thống. Khởi tạo DataFrame dùng hàm tạo `pd.DataFrame(data)` với data là dict, keys là tên cột và values (list) là dữ liệu từng cột.

### 5.2. Chọn cột, chọn hàng theo vị trí/nhãn — .loc và .iloc (15 câu)

> 🔑 **Ghi nhớ:** Chọn nhiều cột dùng **list lồng trong `[]`**: `df[["A","B"]]` (không phải `df["A","B"]`). `df.columns` trả về danh sách tên cột. `.iloc[i]` lấy theo **vị trí số nguyên, đếm từ 0** — `df.iloc[2]` là hàng thứ 3 thực tế (vị trí 2). Nếu DataFrame có n hàng (vị trí 0..n-1) mà gọi `.iloc[n]` thì **báo lỗi `IndexError`** vì vượt phạm vi. `.loc[nhãn_hàng, nhãn_cột]` chọn theo **tên/nhãn** (vd `df.loc["A","col1"]`), khác với `.iloc` chỉ nhận số nguyên.

**Câu 1.** _(câu 31)_ Để lấy dữ liệu các cột 'A' và 'B' trong DataFrame df, bạn sử dụng cú pháp nào? _(LTTN 5)_

- **A. df[["A","B"]]** ✅
- B. df["A","B"]
- C. df.get(["A","B"])
- D. df("A","B")

> 💡 ✅ Đáp án hệ thống. Chọn nhiều cột cần truyền một list tên cột vào `[]`, tức `df[["A","B"]]`; `df["A","B"]` không hợp lệ vì thiếu list lồng.

**Câu 2.** _(câu 36)_ Trong Python, để lấy danh sách tên cột trong DataFrame df ta sử dụng câu lệnh nào? _(LTTN 5)_

- **A. df.columns** ✅
- B. df.keys()
- C. df.index
- D. df.fields

> 💡 ✅ Đáp án hệ thống. `df.columns` trả về danh sách/Index tên các cột; `df.index` là chỉ số hàng, `df.keys()` và `df.fields` không phải cách chuẩn để lấy tên cột.

**Câu 3.** _(câu 37)_ Với DataFrame df, khi dùng df.iloc[2], Python sẽ thực hiện điều gì? _(LTTN 5)_

- A. Lấy hàng có nhãn 2
- B. Lấy hàng thứ 2 tính từ 1
- **C. Lấy hàng index vị trí 2 (bắt đầu từ 0)** ✅
- D. Lấy cột thứ 2

> 💡 ✅ Đáp án hệ thống. `.iloc` chọn theo vị trí số nguyên, đếm từ 0, nên `df.iloc[2]` lấy hàng ở vị trí thứ 3 thực tế (vị trí 2), không liên quan đến nhãn index.

**Câu 4.** _(câu 40)_ Nếu DataFrame df có 10 hàng, thì kết quả khi thực hiện lệnh df.iloc[10] là gì? _(LTTN 5)_

- **A. Lỗi IndexError** ✅
- B. Lấy hàng cuối
- C. Trả về DataFrame rỗng
- D. Trả về NaN

> 💡 ✅ Đáp án hệ thống. DataFrame 10 hàng có vị trí hợp lệ từ 0 đến 9; gọi `.iloc[10]` vượt phạm vi nên báo lỗi `IndexError`.

**Câu 5.** _(câu 105)_ Với DataFrame df, lệnh chọn hàng thứ 2 đến 6 và cột thứ 1 đến 3 là gì? _(Ôn tập tổng hợp)_

- A. df.loc[2:6, 1:3]
- B. df.iloc[2:6, 1:3]
- C. df.loc[2:6][1:3]
- **D. df.iloc[2:7, 1:4]** ✅

> 💡 ✅ Đáp án hệ thống. `.iloc` dùng vị trí số nguyên, chặn trên không bao gồm; để lấy hàng vị trí 2-6 và cột vị trí 1-3 cần viết `iloc[2:7, 1:4]` (dừng ở 7 và 4 để bao gồm đến vị trí 6 và 3).

**Câu 6.** _(câu 108)_ Với DataFrame df, kết quả của df.iloc[:, 1:3] là gì? _(Ôn tập tổng hợp)_

- **A. Chọn tất cả hàng, cột 1 và 2** ✅
- B. Chọn cột 1, 2 và 3
- C. Chọn cột 1 → 3 (bao gồm 3)
- D. Chọn cột 2 và 3

> 💡 ✅ Đáp án hệ thống. Chỉ mục hàng là `:` nghĩa là tất cả các hàng; chỉ mục cột `1:3` lấy vị trí 1 và 2 (không bao gồm 3, vì `.iloc` chặn trên không bao gồm).

**Câu 7.** _(câu 109)_ Với DataFrame df, lệnh nào truy xuất hàng có nhãn index "A" và cột "col1"? _(Ôn tập tổng hợp)_

- A. df.iloc["A", "col1"]
- **B. df.loc["A","col1"]** ✅
- C. df.loc[0, 1]
- D. df["A"]["col1"]

> 💡 ✅ Đáp án hệ thống. `.loc[nhãn_hàng, nhãn_cột]` truy xuất theo tên/nhãn; `df.loc["A","col1"]` lấy đúng hàng nhãn "A", cột "col1".

**Câu 8.** _(câu 135)_ Giả sử DataFrame df có index từ 0–9. Lệnh nào trả về dòng cuối cùng? _(Ôn tập Bài 3/5)_

- A. df.loc[-1]
- **B. df.iloc[-1]** ✅
- C. df.loc[len(df-1)]
- D. df.iloc[len(df)]

> 💡 ✅ Đáp án hệ thống. `.iloc` dùng vị trí số nguyên và chấp nhận chỉ số âm; `df.iloc[-1]` lấy dòng cuối cùng theo vị trí. `.loc[-1]` tìm theo nhãn -1 (không tồn tại nếu index là 0-9); `df.iloc[len(df)]` vượt phạm vi gây lỗi.

**Câu 9.** _(câu 141)_ Trong Pandas, đâu là sự khác biệt chính giữa loc và iloc? _(Ôn tập Bài 5)_

- A. Không có sự khác biệt
- B. loc dùng cho hàng, iloc dùng cho cột
- **C. loc lựa chọn theo nhãn, iloc lựa chọn theo vị trí số nguyên** ✅
- D. iloc lựa chọn theo nhãn, loc lựa chọn theo vị trí số nguyên

> 💡 ✅ Đáp án hệ thống. `.loc[]` truy xuất dữ liệu dựa trên nhãn chỉ mục (label-based); `.iloc[]` truy xuất theo vị trí số nguyên, đếm từ 0.

**Câu 10.** _(câu 143)_ Trong Python, câu lệnh lấy giá trị hàng 2, cột "B" trong DataFrame df là gì? _(Ôn tập Bài 5)_

- A. df[2,"B"]
- **B. df.loc[2,"B"]** ✅
- C. df.iloc[2,1]
- D. df[2].B

> 💡 ✅ Đáp án hệ thống. Truy xuất theo hàng và cột bằng nhãn dùng cú pháp `df.loc[Nhãn_Hàng, Nhãn_Cột]`; ở đây nhãn hàng là 2 và nhãn cột là "B".

**Câu 11.** _(câu 145)_ Với DataFrame df, lệnh nào chọn các hàng mà chỉ số của chúng ở vị trí chẵn? _(Ôn tập Bài 5)_

- **A. df.iloc[::2]** ✅
- B. df.loc[::2]
- C. df.index % 2 == 0
- D. df.take(even=True)

> 💡 ✅ Đáp án hệ thống. Slicing `start:stop:step`; `::2` có step=2 bắt đầu từ vị trí 0, lấy các vị trí chẵn; dùng với `.iloc` vì đây là slicing theo vị trí.

**Câu 12.** _(câu 199)_ Trong Python, khi thực hiện câu lệnh df.loc[5] với DataFrame df, điều kiện để lệnh hoạt động là gì? _(Ôn tập tổng hợp)_

- A. DataFrame phải có 5 cột
- **B. Index phải chứa nhãn (label) bằng 5** ✅
- C. DataFrame phải sắp xếp theo index
- D. DataFrame không được rỗng

> 💡 ✅ Đáp án hệ thống. `.loc[]` truy xuất theo nhãn chỉ mục; `df.loc[5]` tìm dòng có nhãn index bằng 5, nên index phải chứa nhãn đó mới hoạt động.

**Câu 13.** _(câu 205)_ Với DataFrame df, lệnh nào không thể dùng để truy cập nhiều cột? _(Ôn tập tổng hợp)_

- A. df[['A','B']]
- B. df.loc[:, ['A','B']]
- C. df.iloc[:, [0,1]]
- **D. df.get('A','B')** ✅

> 💡 ✅ Đáp án hệ thống. Truy xuất nhiều cột dùng `df[[...]]`, `df.loc[]` hoặc `df.iloc[]`; không có cách nào dùng hàm `get()` theo kiểu này.

**Câu 14.** _(câu 208)_ Để lấy dữ liệu từ hàng 1 đến 3, cột "A" của DataFrame df, bạn sẽ sử dụng cú pháp nào? _(Ôn tập tổng hợp)_

- A. df.iloc[1:3,"A"]
- **B. df.loc[1:3,"A"]** ✅
- C. df["A",1:3]
- D. df.get("A",1:3)

> 💡 ✅ Đáp án hệ thống. Truy xuất theo hàng và cột bằng nhãn dùng cú pháp `df.loc[Nhãn_Hàng, Nhãn_Cột]`; nhãn hàng ở đây là slice 1:3.

**Câu 15.** _(câu 214)_ Trong Python, thuộc tính nào dùng để truy xuất hàng của DataFrame df theo tên (nhãn)? _(Ôn tập Bài 1/2/3/5)_

- A. df.rows[]
- **B. df.loc[]** ✅
- C. df.iloc[]
- D. df.ix[]

> 💡 ✅ Đáp án hệ thống. `.loc[]` truy xuất dữ liệu theo nhãn chỉ mục (label-based indexing); `.iloc[]` mới là theo vị trí số nguyên, `df.rows[]` không tồn tại.

### 5.3. Thống kê tóm tắt và lọc điều kiện (boolean) (6 câu)

> 🔑 **Ghi nhớ:** `df.describe()` cho thống kê tóm tắt (đếm, trung bình, độ lệch chuẩn, phần tư...) của từng cột số; `df.info()` chỉ cho biết kiểu dữ liệu/số lượng non-null, không phải thống kê. So sánh một cột với số (`df['a'] > 1`) trả về một **Series kiểu bool** (True/False cho từng hàng), có thể gán trực tiếp làm cột mới: `df['flag'] = df['value'] > 10`.

**Câu 1.** _(câu 32)_ Trong ngôn ngữ Python, để xem thông tin thống kê tóm tắt cho mỗi cột của DataFrame df, ta sẽ sử dụng câu lệnh nào? _(LTTN 5)_

- **A. df.describe()** ✅
- B. df.info()
- C. df.shape
- D. df.summary()

> 💡 ✅ Đáp án hệ thống. `df.describe()` cho thống kê tóm tắt (đếm, trung bình, độ lệch chuẩn, min/max, các phần tư) của từng cột số; `df.info()` chỉ cho biết kiểu dữ liệu và số lượng non-null.

**Câu 2.** _(câu 33)_ Với DataFrame df, sử dụng lệnh nào để tạo cột mới flag dựa trên điều kiện df['value'] > 10? _(LTTN 5)_

- A. df.flag = df.(value > 10)
- **B. df['flag'] = df['value'] > 10** ✅
- C. df.flag(df.value > 10)
- D. df.where('flag', df.value > 10)

> 💡 ✅ Đáp án hệ thống. So sánh một cột với giá trị (`df['value'] > 10`) trả về Series bool, có thể gán trực tiếp làm cột mới bằng `df['flag'] = ...`.

**Câu 3.** _(câu 38)_ Kết quả của đoạn code sau trả về gì?
import pandas as pd
df = pd.DataFrame({"a":[1,2,3], "b":[4,5,6]})
print(df["a"] > 1) _(LTTN 5)_

- **A. Series chứa các giá trị True/False** ✅
- B. Chỉ in ra giá trị True
- C. Chỉ in ra giá trị lớn hơn 1
- D. Lỗi

> 💡 ✅ Đáp án hệ thống. So sánh một cột (Series) với số trả về một Series kiểu bool, mỗi phần tử là True/False tương ứng từng hàng.

**Câu 4.** _(câu 144)_ Với DataFrame df, lệnh nào chọn hàng có cột A > 2 và cột B < 5 điều kiện nhiều cột? _(Ôn tập Bài 5)_

- A. df[df.A > 2 and df.B < 5]
- **B. df[(df.A > 2) & (df.B < 5)]** ✅
- C. df.loc[df.A > 2 & df.B < 5]
- D. df.loc[df.A > 2 and df.B < 5]

> 💡 ✅ Đáp án hệ thống. Lọc nhiều điều kiện trong Pandas dùng toán tử `&` (không dùng `and`), mỗi điều kiện phải được bọc trong dấu ngoặc đơn.

**Câu 5.** _(câu 206)_ Phương thức describe() trên một DataFrame số sẽ trả về những thông tin gì? _(Ôn tập tổng hợp)_

- A. Chỉ có trung bình và độ lệch chuẩn
- **B. Số lượng, trung bình, độ lệch chuẩn, min, max, và các phân vị** ✅
- C. Các giá trị duy nhất và tần suất của chúng
- D. Một biểu đồ histogram

> 💡 ✅ Đáp án hệ thống. `df.describe()` tạo bảng tóm tắt thống kê mô tả: count, mean, std, min, các phân vị (25%/50%/75%) và max.

**Câu 6.** _(câu 216)_ Để kiểm tra tổng quan về cấu trúc của một DataFrame bao gồm các thông tin quan trọng như tổng số dòng, danh sách các cột, số lượng giá trị không trống (non-null) và kiểu dữ liệu của từng cột, bạn nên sử dụng phương thức nào trong thư viện Pandas? _(Ôn tập Bài 5/6/7/8)_

- A. df.describe()
- **B. df.info()** ✅
- C. df.summary()
- D. df.structure()

> 💡 ✅ Đáp án hệ thống. `df.info()` cho biết tổng số dòng, danh sách cột, số lượng non-null và kiểu dữ liệu từng cột; `describe()` là thống kê số liệu, không phải cấu trúc.

### 5.4. Thêm/gán cột mới (2 câu)

> 🔑 **Ghi nhớ:** Gán `df['cột_mới'] = giá_trị` tạo cột mới (hoặc ghi đè cột đã có): một giá trị đơn (vd `20`) được lan ra (broadcast) thành một Series có cùng số dòng với df, tất cả bằng giá trị đó.

**Câu 1.** _(câu 99)_ Cách nào sau đây đúng để thêm một cột mới age vào DataFrame df với giá trị mặc định là 20? _(Ôn tập tổng hợp)_

- A. df.add_column('age', 20)
- B. df.insert('age', 20)
- C. df.age.add(20)
- **D. df['age'] = 20** ✅

> 💡 ✅ Đáp án hệ thống. Gán `df['age'] = 20` tạo cột mới 'age', giá trị 20 được lan ra (broadcast) thành Series có cùng số dòng với df.

**Câu 2.** _(câu 140)_ Với DataFrame df, lệnh nào tạo cột "total" bằng tổng hai cột "a" và "b"? _(Ôn tập Bài 5)_

- A. df.total(a + b)
- B. df = df + ["total"](a,b)
- **C. df["total"] = df["a"] + df["b"]** ✅
- D. df.total = a + b

> 💡 ✅ Đáp án hệ thống. `df["a"] + df["b"]` tạo Series mới là tổng theo từng hàng của hai cột; gán Series này vào `df["total"]` tạo cột mới.

## Bài 6 — Nhập và lưu trữ dữ liệu

### 6.1. Đọc CSV: header, names, index_col (9 câu)

> 🔑 **Ghi nhớ:** Mặc định `pd.read_csv` coi **dòng đầu tiên** là tên cột. `header=None` khi file không có dòng tiêu đề (Pandas tự đặt tên cột 0, 1, 2...); kết hợp với `names=[...]` để đặt tên cột theo ý muốn. `index_col="tên_cột"` (hoặc vị trí số) đặt cột đó làm chỉ mục ngay khi đọc.

**Câu 1.** _(câu 41)_ Trong quá trình nạp dữ liệu từ tệp students.csv vào Pandas, bạn muốn thiết lập cột student_id làm chỉ mục (index) cho DataFrame ngay tại bước khởi tạo. Câu lệnh nào dưới đây thực hiện đúng yêu cầu này? _(LTTN 6)_

- A. df = pd.read_csv("students.csv", header=None, index_col=0)
- **B. df = pd.read_csv("students.csv", index_col="student_id")** ✅
- C. df = pd.read_csv("students.csv"); df.index = "student_id"
- D. df = pd.read_table("students.csv", index_col=0, header=None)

> 💡 ✅ Đáp án hệ thống. File có dòng tiêu đề bình thường, nên chỉ cần `index_col="student_id"` để đặt đúng cột đó làm chỉ mục ngay khi đọc; các phương án còn lại giả định sai cấu trúc file (không có header) hoặc gán sai cách.

**Câu 2.** _(câu 43)_ Tệp tin survey.csv không có dòng tiêu đề và dữ liệu bắt đầu ngay từ hàng đầu tiên. Bạn cần nạp tệp này vào Pandas, đồng thời gán tên các cột là ["id", "age", "income"] và thiết lập cột id làm chỉ mục (index) cho DataFrame. Câu lệnh nào sau đây thực hiện đúng các yêu cầu trên? _(LTTN 6)_

- A. pd.read_csv("survey.csv", header=0, index_col=0)
- **B. pd.read_csv("survey.csv", header=None, names=["id","age","income"], index_col="id")** ✅
- C. pd.read_csv("survey.csv", names=None, index_col="id")
- D. pd.read_csv("survey.csv", header=None, index_col=0)

> 💡 ✅ Đáp án hệ thống. File không có header nên cần `header=None`, đặt tên cột bằng `names=[...]`, rồi mới có thể dùng `index_col="id"` theo đúng tên cột đã đặt.

**Câu 3.** _(câu 44)_ Giả sử bạn có file data.csv và dòng đầu tiên trong file không phải là tiêu đề cột (không chứa tên cột), mà chỉ là dữ liệu. Bạn muốn Pandas tự tạo tên cột mặc định (0, 1, 2, ...). Lệnh nào sau đây là đúng? _(LTTN 6)_

- A. pd.read_csv("data.csv", no_header=True)
- **B. pd.read_csv("data.csv", header=None)** ✅
- C. pd.read_csv("data.csv", columns=None)
- D. pd.read_csv("data.csv", ignore_header=True)

> 💡 ✅ Đáp án hệ thống. `header=None` báo cho Pandas biết file không có dòng tiêu đề, khi đó Pandas tự đặt tên cột mặc định là 0, 1, 2...; các tham số còn lại không tồn tại trong Pandas.

**Câu 4.** _(câu 48)_ Trong hàm pd.read_csv, nếu không truyền tham số names, Pandas sẽ mặc định coi hàng nào là tên cột? _(LTTN 6)_

- A. Không coi giá trị của dòng nào là tên cột (bỏ qua tên cột)
- **B. Dòng đầu tiên** ✅
- C. Dòng thứ hai
- D. Dòng cuối cùng

> 💡 ✅ Đáp án hệ thống. Mặc định (`header=0` ngầm định), Pandas coi dòng đầu tiên của file là tên cột nếu không có tham số khác chỉ định ngược lại.

**Câu 5.** _(câu 150)_ Bạn có một tệp nhật ký log.txt với các trường dữ liệu được phân tách bằng ký tự tab. Để nạp tệp này vào DataFrame một cách chính xác và tường minh nhất bằng thư viện Pandas, bạn nên sử dụng cú pháp nào? _(Ôn tập Bài 6-7)_

- **A. df = pd.read_csv("log.txt", sep="\t")** ✅
- B. df = pd.read_txt("log.txt", sep="\t")
- C. df = pd.read_csv("log.txt", sep=";")
- D. df = pd.read_csv("log.txt")

> 💡 ✅ Đáp án hệ thống. Tệp phân tách bằng tab cần thiết lập tham số `sep="\t"` trong `pd.read_csv()`.

**Câu 6.** _(câu 153)_ File "sales.csv" có dòng đầu tiên là tên cột. Lệnh nào hợp lý nhất để đọc nội dung file vào DataFrame df? _(Ôn tập Bài 6-7)_

- A. df = pd.read_table("sales.csv", header=None)
- **B. df = pd.read_csv("sales.csv")** ✅
- C. df = pd.read_csv("sales.csv", header=None, index_col=0)
- D. df = pd.read_csv("sales.csv", names=["A","B","C"])

> 💡 ✅ Đáp án hệ thống. Khi file đã có dòng đầu là tiêu đề, chỉ cần gọi `pd.read_csv()` thông thường vì Pandas mặc định dùng dòng đầu làm header.

**Câu 7.** _(câu 154)_ Trong hàm pd.read_csv(), nếu bạn muốn chủ động thiết lập danh sách tên cho các cột (thay vì sử dụng tên có sẵn trong tệp hoặc khi tệp không có dòng tiêu đề), bạn cần sử dụng tham số nào? _(Ôn tập Bài 6-7)_

- A. rename
- B. set_names
- **C. names** ✅
- D. columns

> 💡 ✅ Đáp án hệ thống. Tham số `names` dùng để gán danh sách tên cột tuỳ chọn cho DataFrame mới tạo khi đọc CSV.

**Câu 8.** _(câu 155)_ Bạn muốn đọc file report.csv nhưng chỉ đọc 100 dòng đầu tiên để xem trước dữ liệu. Lệnh nào nên dùng? _(Ôn tập Bài 6-7)_

- A. pd.read_csv("report.csv", nrow=100)
- B. pd.read_csv("report.csv", read=100)
- **C. pd.read_csv("report.csv", nrows=100)** ✅
- D. pd.read_csv("report.csv", head=100)

> 💡 ✅ Đáp án hệ thống. Tham số `nrows` xác định số dòng tối đa cần đọc từ tệp, hữu ích để xem trước dữ liệu mà không tải toàn bộ file lớn.

**Câu 9.** _(câu 217)_ Khi làm việc với tệp tin data.txt sử dụng dấu chấm phẩy (;) làm ký tự phân tách giữa các trường dữ liệu, bạn cần cấu hình tham số sep như thế nào trong hàm read_csv để Pandas có thể phân tách các cột một cách chính xác? _(Ôn tập Bài 5/6/7/8)_

- A. sep=","
- B. sep="\t"
- **C. sep=";"** ✅
- D. Không cần sep, Pandas luôn tự nhận dạng đúng

> 💡 ✅ Đáp án hệ thống. Tệp phân tách bằng dấu chấm phẩy cần thiết lập `sep=";"` trong `pd.read_csv()`.

### 6.2. Đọc Excel: ExcelFile, sheet_name, openpyxl (5 câu)

> 🔑 **Ghi nhớ:** `pd.read_excel(..., sheet_name=...)` chọn một sheet cụ thể. Đọc nhiều sheet mà không mở lại file nhiều lần: tạo một `pd.ExcelFile("file.xlsx")` rồi gọi `.parse("SheetX")` nhiều lần trên cùng đối tượng đó. Thư viện `openpyxl` thường dùng cùng Pandas để đọc/ghi file `.xlsx`.

**Câu 1.** _(câu 42)_ Bạn cần đọc nhiều sheet từ file Excel lớn. Cách nào tránh phải mở file nhiều lần? _(LTTN 6)_

- A. Lặp lại pd.read_excel với sheet_name khác nhau và lưu mỗi sheet thành CSV.
- **B. xfile = pd.ExcelFile("file.xlsx")
xfile.parse("Sheet1")
xfile.parse("Sheet2")** ✅
- C. Mở Excel và lưu mỗi sheet thành CSV
- D. Dùng pd.read_csv("file.xlsx")

> 💡 ✅ Đáp án hệ thống. Tạo một đối tượng `pd.ExcelFile` để mở file một lần, sau đó gọi `.parse(tên_sheet)` nhiều lần trên cùng đối tượng đó — tránh phải mở lại file cho mỗi sheet.

**Câu 2.** _(câu 46)_ Thư viện nào thường dùng với Pandas để làm việc với file .xlsx? _(LTTN 6)_

- A. matplotlib
- **B. openpyxl** ✅
- C. seaborn
- D. requests

> 💡 ✅ Đáp án hệ thống. `openpyxl` là thư viện Pandas thường dùng làm engine đọc/ghi file Excel định dạng `.xlsx`; các thư viện còn lại dùng cho vẽ biểu đồ (matplotlib, seaborn) hoặc gọi HTTP (requests).

**Câu 3.** _(câu 50)_ Khi đọc dữ liệu từ file excel có nhiều trang tính (sheet), để đọc một trang tính cụ thể ta dùng tham số nào của hàm read_excel()? _(LTTN 6)_

- A. worksheet
- B. sheet
- **C. sheet_name** ✅
- D. tab_name

> 💡 ✅ Đáp án hệ thống. Tham số đúng của `pd.read_excel()` để chọn trang tính cụ thể là `sheet_name`.

**Câu 4.** _(câu 100)_ Khi sử dụng hàm pd.read_excel("file.xlsx") để nạp dữ liệu từ một tệp Excel chứa nhiều trang tính (worksheets) khác nhau mà không chỉ định cụ thể tham số sheet_name, thư viện Pandas sẽ mặc định trích xuất dữ liệu từ trang tính nào? _(Ôn tập tổng hợp)_

- A. Trang tính cuối cùng.
- **B. Trang tính đầu tiên.** ✅
- C. Tất cả trang tính.
- D. Báo lỗi.

> 💡 ✅ Đáp án hệ thống. Không chỉ định `sheet_name`, Pandas mặc định đọc trang tính đầu tiên của file Excel.

**Câu 5.** _(câu 198)_ Hệ thống đọc Excel hằng ngày với 10–20 sheet/lần. Giải pháp nào tối ưu hơn về hiệu năng và bảo trì? _(Ôn tập tổng hợp)_

- A. Mỗi ngày lưu 20 file Excel, mỗi file 1 sheet, sau đó luôn dùng pd.read_excel lặp lại cho từng sheet
- **B. Dùng pd.ExcelFile để mở một lần, parse từng sheet, lâu dài chuyển sang DB nếu tần suất cao** ✅
- C. Luôn dùng pd.read_excel lặp lại cho từng sheet
- D. Chuyển tất cả sang nhiều CSV, không dùng DB

> 💡 ✅ Đáp án hệ thống. `pd.ExcelFile` mở file một lần rồi parse từng sheet, tránh mở/giải nén tệp nhiều lần gây lãng phí I/O; khi tần suất cao nên cân nhắc chuyển sang cơ sở dữ liệu.

### 6.3. Xử lý dữ liệu khi đọc: chuyển kiểu, dòng thừa, lỗi parse (8 câu)

> 🔑 **Ghi nhớ:** Đổi kiểu dữ liệu một cột dùng `df["cột"] = df["cột"].astype(kiểu)`. File có vài dòng mô tả thừa trước dòng tiêu đề thật: dùng `skiprows=[...]` để bỏ các dòng đó rồi `header=0` (tính trên phần còn lại sau khi skip) để nhận đúng dòng tiêu đề. Lỗi "Error tokenizing data... expected N fields, saw M" khi đọc CSV: nên dùng tham số bỏ qua dòng lỗi có kiểm soát (vd `on_bad_lines="skip"`), ghi log lại và kiểm tra/sửa thủ công, không xoá file hay đổi tham số mà không kiểm tra.

**Câu 1.** _(câu 45)_ Giả sử cột "Dân số" được đọc dưới dạng chuỗi (string). Lệnh nào chuyển nó thành số nguyên (int)? _(LTTN 6)_

- A. df["Dân số"] = df["Dân số"].convert(int)
- **B. df["Dân số"] = df["Dân số"].astype(int)** ✅
- C. df["Dân số"].int()
- D. df.astype("Dân số", int)

> 💡 ✅ Đáp án hệ thống. Phương thức chuẩn để đổi kiểu dữ liệu một cột trong Pandas là `.astype(kiểu)`, gán lại cho chính cột đó.

**Câu 2.** _(câu 47)_ Giả sử file data_messy.csv có cấu trúc gồm 2 dòng đầu tiên là thông tin mô tả văn bản, dòng thứ 3 là tiêu đề cột và từ dòng thứ 4 trở đi mới là dữ liệu. Để đọc file này vào Pandas sao cho các dòng mô tả bị loại bỏ và dòng tiêu đề được nhận diện đúng làm tên cột, bạn nên sử dụng kết hợp các tham số skiprows và header như thế nào? _(LTTN 6)_

- **A. pd.read_csv("data_messy.csv", skiprows=[0,1], header=0)** ✅
- B. pd.read_csv("data_messy.csv", skiprows=[0,1,2]) rồi sửa tên cột
- C. pd.read_csv("data_messy.csv", header=None) rồi xoá 3 dòng đầu
- D. pd.read_csv("data_messy.csv", skiprows=[0,1], header=2)

> 💡 ✅ Đáp án hệ thống. `skiprows=[0,1]` bỏ qua 2 dòng mô tả đầu tiên; sau khi bỏ, dòng tiêu đề thật trở thành dòng đầu tiên còn lại nên `header=0` (tính trên phần còn lại) sẽ nhận đúng làm tên cột.

**Câu 3.** _(câu 49)_ Khi đọc CSV, lỗi: "Error tokenizing data. C expected 5 fields, saw 7" xuất hiện ở một số dòng, bạn xử lý như thế nào? _(LTTN 6)_

- A. Tắt cảnh báo, ép đọc sau đó đổi sep thành ";" và thêm thuộc tính loại bỏ các ký tự tab hoặc dấu cách trống.
- **B. Tạm dùng tham số bỏ qua dòng lỗi (vd on_bad_lines="skip"), log lại các dòng đó và xem xét sửa hoặc loại thủ công** ✅
- C. Xoá cả file CSV
- D. Tự đổi sep thành ";" mà không kiểm tra

> 💡 ✅ Đáp án hệ thống. Lỗi tokenizing cho biết một số dòng có số trường không khớp dòng còn lại; cách xử lý an toàn là tạm bỏ qua các dòng lỗi có kiểm soát, ghi log để xem xét/sửa thủ công, không xoá dữ liệu hay đổi tham số tuỳ tiện mà không kiểm tra nguyên nhân.

**Câu 4.** _(câu 149)_ Để đọc một CSV không có header nhưng lại muốn dùng dòng thứ 3 của file làm tên cột, cách làm nào là chính xác và an toàn nhất? _(Ôn tập Bài 6-7)_

- A. df = pd.read_csv(path, header=3)
- **B. df = pd.read_csv(path, header=None); df.columns = df.iloc[2]; df = df.drop(2)** ✅
- C. df = pd.read_csv(path, name_line=2); df.columns = df.iloc[3]; df = df.drop(2)
- D. df = pd.read_csv(path) df.columns = df[3]

> 💡 ✅ Đáp án hệ thống. Đọc file không có tiêu đề bằng `header=None`, gán `df.columns` bằng dòng thứ 3 (`df.iloc[2]`, đánh chỉ số từ 0), rồi loại bỏ dòng đó bằng `drop(2)`.

**Câu 5.** _(câu 151)_ Tệp tin scores.csv có dòng đầu tiên chứa tiêu đề cột, nhưng dòng thứ hai lại chứa một nội dung ghi chú không cần thiết. Để đọc dữ liệu vào DataFrame mà vẫn giữ được tiêu đề nhưng loại bỏ hoàn toàn dòng ghi chú này, bạn nên sử dụng tham số nào trong hàm read_csv? _(Ôn tập Bài 6-7)_

- **A. skiprows=[1]** ✅
- B. skiprows=[0,1,2]
- C. header=None
- D. index_col=1

> 💡 ✅ Đáp án hệ thống. Dòng thứ hai có chỉ số 1 (đánh số từ 0); `skiprows=[1]` bỏ qua đúng dòng ghi chú này mà vẫn giữ dòng tiêu đề (chỉ số 0).

**Câu 6.** _(câu 152)_ File measurements.txt có dòng đầu là ghi chú, dòng thứ hai là tên cột. Bạn muốn dùng dòng thứ hai làm header, lệnh nào dưới đây là hợp lý nhất? _(Ôn tập Bài 6-7)_

- A. pd.read_csv("measurements.txt", header=None)
- B. pd.read_csv("measurements.txt", skiprows=2)
- C. pd.read_csv("measurements.txt", skiprows=[0], header=1)
- **D. pd.read_csv("measurements.txt", skiprows=[0], header=0)** ✅

> 💡 ✅ Đáp án hệ thống. `skiprows=[0]` loại bỏ dòng đầu; sau khi loại bỏ, dòng tên cột cũ (dòng 2) trở thành dòng đầu tiên của dữ liệu còn lại nên khai báo `header=0`.

**Câu 7.** _(câu 156)_ Bạn cần đọc file data.csv có 1 dòng tiêu đề, 2 dòng mô tả, sau đó mới đến dữ liệu. Cách nào để bỏ qua 2 dòng mô tả nhưng vẫn giữ tiêu đề? _(Ôn tập Bài 6-7)_

- A. pd.read_csv("data.csv", skiprows=[0,1,2])
- **B. pd.read_csv("data.csv", skiprows=[1,2])** ✅
- C. pd.read_csv("data.csv", header=None, skiprows=[0,1])
- D. pd.read_csv("data.csv", header=None, skiprows=[1,2,3])

> 💡 ✅ Đáp án hệ thống. Dòng mô tả là dòng thứ hai và ba (chỉ số 1, 2); `skiprows=[1,2]` loại bỏ đúng hai dòng này mà vẫn giữ dòng tiêu đề (chỉ số 0).

**Câu 8.** _(câu 157)_ Khi đọc file CSV, tham số nào của hàm read_csv() dùng để bỏ qua một số dòng đầu tiên trong file? _(Ôn tập Bài 6-7)_

- A. ignore_lines
- B. hide_rows
- C. drop_first
- **D. skiprows** ✅

> 💡 ✅ Đáp án hệ thống. Tham số `skiprows` dùng để bỏ qua các dòng không cần thiết ở đầu file khi đọc bằng `read_csv`.

### 6.4. Xuất dữ liệu: to_csv(), to_excel() (5 câu)

> 🔑 **Ghi nhớ:** `df.to_csv(...)` xuất DataFrame ra file CSV; `df.to_excel(...)` xuất ra file Excel. Ghi nhiều DataFrame vào nhiều sheet của cùng một file Excel: dùng `pd.ExcelWriter`, gọi `df1.to_excel(writer, "Sheet1")`, `df2.to_excel(writer, "Sheet2")` rồi `writer.close()`.

**Câu 1.** _(câu 101)_ Làm thế nào để ghi df1 và df2 (các DataFrame khác nhau) vào các sheet khác nhau trong cùng 1 file Excel? _(Ôn tập tổng hợp)_

- A. Ghi df1.to_excel, rồi df2.to_excel cùng tên file (ghi đè)
- **B. Dùng ExcelWriter rồi df1.to_excel(writer,"Sheet1"), df2.to_excel(writer,"Sheet2") và writer.close()** ✅
- C. Ghi df1, còn df2 copy bằng tay, và writer.close()
- D. Không thể ghi hai sheet bằng Pandas

> 💡 ✅ Đáp án hệ thống. Dùng `pd.ExcelWriter` làm trung gian, gọi `to_excel(writer, tên_sheet)` cho từng DataFrame rồi `writer.close()` để ghi nhiều sheet vào cùng một file Excel.

**Câu 2.** _(câu 103)_ Hàm nào trong pandas được dùng để xuất DataFrame df ra file Excel? _(Ôn tập tổng hợp)_

- A. df.save_excel()
- B. df.write_excel()
- **C. df.to_excel()** ✅
- D. df.export_excel()

> 💡 ✅ Đáp án hệ thống. `df.to_excel()` là phương thức chuẩn để ghi dữ liệu DataFrame ra file Excel.

**Câu 3.** _(câu 104)_ Hàm nào trong thư viện Pandas được dùng để ghi DataFrame df ra file CSV? _(Ôn tập tổng hợp)_

- A. df.save()
- B. df.write_csv()
- **C. df.to_csv()** ✅
- D. df.export_csv()

> 💡 ✅ Đáp án hệ thống. `df.to_csv()` là phương thức chuẩn để xuất dữ liệu DataFrame ra file CSV.

**Câu 4.** _(câu 148)_ Khi xuất dữ liệu từ DataFrame ra file excel, tham số nào của hàm to_excel() cho phép bỏ qua cột chỉ mục khi lưu file? _(Ôn tập Bài 6-7)_

- A. remove_index=True
- B. ignore_index=True
- C. no_index=True
- **D. index=False** ✅

> 💡 ✅ Đáp án hệ thống. Mặc định Pandas lưu cả cột chỉ số khi xuất Excel; thiết lập `index=False` để loại bỏ cột này.

**Câu 5.** _(câu 215)_ Lệnh nào sau đây được dùng để lưu dữ liệu của DataFrame df ra file Excel tên là "report.xlsx"? _(Ôn tập Bài 5/6/7/8)_

- **A. df.to_excel("report.xlsx")** ✅
- B. df.to_csv("report.xlsx")
- C. df.to_excel("reports.xlsx", index=False, header=False)
- D. df.to_excel()

> 💡 ✅ Đáp án hệ thống. `df.to_excel("report.xlsx")` xuất DataFrame ra đúng file Excel yêu cầu; các phương án còn lại sai tên file, sai hàm hoặc thiếu đối số bắt buộc.

## Bài 7 — Tiền xử lý dữ liệu

### 7.1. Giá trị thiếu: biểu diễn và phát hiện (6 câu)

> 🔑 **Ghi nhớ:** Pandas biểu diễn giá trị thiếu kiểu số bằng `NaN` (kiểu thời gian/ngày tháng dùng `NaT`). Kiểm tra tỷ lệ thiếu theo từng cột: `df.isnull().mean()` (trả về tỷ lệ phần trăm thiếu của mỗi cột).

**Câu 1.** _(câu 52)_ Trong thư viện Pandas, giá trị nào được sử dụng để biểu diễn dữ liệu thiếu cho kiểu số? _(LTTN 7)_

- **A. NaN.** ✅
- B. NULL.
- C. MISSING.
- D. EMPTY.

> 💡 ✅ Đáp án hệ thống. Pandas dùng `NaN` (Not a Number) để biểu diễn giá trị thiếu ở kiểu số; các ký hiệu còn lại không phải cách Pandas biểu diễn missing data.

**Câu 2.** _(câu 54)_ Trong Pandas, dữ liệu thiếu kiểu số được biểu diễn bằng ký hiệu nào? _(LTTN 7)_

- **A. NaN** ✅
- B. NoT
- C. NaT
- D. Null

> 💡 ✅ Đáp án hệ thống. `NaN` dùng cho dữ liệu thiếu kiểu số; `NaT` (Not a Time) mới là ký hiệu dành cho dữ liệu thời gian/ngày tháng bị thiếu.

**Câu 3.** _(câu 60)_ Lệnh nào trong thư viện Pandas thích hợp để kiểm tra việc thiếu dữ liệu theo các cột của DataFrame df? _(LTTN 7)_

- **A. df.isnull().mean()** ✅
- B. df.count().null()
- C. df.sum().isna()
- D. df.mean().isnull()

> 💡 ✅ Đáp án hệ thống. `df.isnull()` trả về DataFrame bool đánh dấu ô thiếu, `.mean()` theo cột cho tỷ lệ phần trăm thiếu của mỗi cột — đây là cách chuẩn để kiểm tra mức độ thiếu dữ liệu theo cột.

**Câu 4.** _(câu 106)_ Trong thư viện pandas, giả sử bạn đã có một DataFrame df. Để thống kê chính xác tổng số lượng các giá trị bị thiếu (missing values/NaN) hiện có trong từng cột dữ liệu, bạn nên sử dụng tổ hợp lệnh nào? _(Ôn tập tổng hợp)_

- **A. df.isnull().sum()** ✅
- B. df.count().total()
- C. df.dropna()
- D. df.isnull()

> 💡 ✅ Đáp án hệ thống. `df.isnull()` trả về DataFrame bool đánh dấu ô thiếu; `.sum()` theo cột tính tổng số ô thiếu của mỗi cột.

**Câu 5.** _(câu 159)_ Trong Pandas, kết quả của biểu thức df.isna().sum() biểu thị điều gì? _(Ôn tập Bài 6-7)_

- A. Tổng số dữ liệu thiếu trong toàn DataFrame.
- **B. Số lượng dữ liệu thiếu theo từng cột.** ✅
- C. Danh sách vị trí các ô thiếu dữ liệu.
- D. Boolean Series cho từng hàng có thiếu dữ liệu.

> 💡 ✅ Đáp án hệ thống. `isna()` trả về bảng Boolean (True=1 khi thiếu); gọi tiếp `.sum()` mặc định cộng dọc theo trục hàng, cho số lượng thiếu theo từng cột.

**Câu 6.** _(câu 166)_ Quá trình làm sạch dữ liệu thường bắt đầu bằng bước nào? _(Ôn tập Bài 6-7)_

- A. Xây mô hình học máy và huấn luyện.
- **B. Khám phá và hiểu dữ liệu.** ✅
- C. Loại bỏ toàn bộ dữ liệu bất thường (outlier).
- D. Mã hóa biến phân loại và biến số.

> 💡 ✅ Đáp án hệ thống. Khám phá và hiểu dữ liệu là bước tiên quyết để nắm cấu trúc, chất lượng, phân phối dữ liệu, từ đó mới xác định đúng cách làm sạch.

### 7.2. Chiến lược xử lý giá trị thiếu (12 câu)

> 🔑 **Ghi nhớ:** Cột thiếu quá nhiều (vd ~90%) nên **loại bỏ cột** đó vì không còn đủ thông tin đáng tin cậy. Điền giá trị phổ biến nhất gọi là **Mode imputation** (khác Mean/Median imputation — điền trung bình/trung vị). Nếu dữ liệu thiếu có pattern rõ ràng hoặc nguyên nhân đặc biệt, nên **phân tích nguyên nhân trước** rồi mới chọn phương pháp phù hợp, không vội điền/xoá máy móc. `dropna(axis=0)` xoá theo **hàng** (axis=1 mới là theo cột).

**Câu 1.** _(câu 51)_ Một cột dữ liệu có 90% là giá trị thiếu, hướng xử lý tốt nhất thường là: _(LTTN 7)_

- A. Điền bằng Mean
- B. Điền bằng 0
- C. Thu thập thêm dữ liệu
- **D. Loại bỏ cột đó** ✅

> 💡 ✅ Đáp án hệ thống. Cột thiếu quá nhiều (vd 90%) không còn đủ thông tin đáng tin cậy để điền, nên thường loại bỏ hẳn cột đó thay vì cố điền giá trị.

**Câu 2.** _(câu 55)_ Kỹ thuật điền giá trị thiếu bằng giá trị xuất hiện nhiều nhất gọi là gì? _(LTTN 7)_

- A. Mean imputation
- B. Median imputation
- **C. Mode imputation** ✅
- D. Zero imputation

> 💡 ✅ Đáp án hệ thống. Điền bằng giá trị xuất hiện nhiều nhất (mốt) gọi là Mode imputation; Mean/Median imputation điền bằng trung bình/trung vị.

**Câu 3.** _(câu 57)_ Trong Pandas, tham số axis=0 trong phương thức dropna() cho biết thao tác được thực hiện theo chiều nào của DataFrame? _(LTTN 7)_

- A. Theo cột
- B. Giữ nguyên hàng
- C. Theo cả hàng và cột
- **D. Theo hàng** ✅

> 💡 ✅ Đáp án hệ thống. `axis=0` trong `dropna()` nghĩa là xoá theo hàng (loại bỏ các hàng có giá trị thiếu); `axis=1` mới là theo cột.

**Câu 4.** _(câu 59)_ Trong trường hợp dữ liệu thiếu có pattern rõ ràng hoặc do nguyên nhân đặc biệt, chiến lược phù hợp nhất là gì? _(LTTN 7)_

- A. Thay thế ngay bằng mean
- B. Loại bỏ tất cả dữ liệu thiếu
- **C. Phân tích nguyên nhân và chọn phương pháp phù hợp** ✅
- D. Dự đoán bằng mô hình tối ưu nhất kèm tăng thời gian huấn luyện

> 💡 ✅ Đáp án hệ thống. Khi dữ liệu thiếu có pattern/nguyên nhân rõ ràng, cần phân tích nguyên nhân trước rồi mới chọn phương pháp xử lý phù hợp, không nên điền/xoá máy móc ngay.

**Câu 5.** _(câu 107)_ Trong Pandas, phương thức dropna() mặc định sẽ thực hiện thao tác nào sau đây trên DataFrame? _(Ôn tập tổng hợp)_

- A. Xóa cột có ít nhất một giá trị thiếu.
- **B. Xóa hàng có ít nhất một giá trị thiếu.** ✅
- C. Xóa toàn bộ DataFrame.
- D. Xóa hàng có nhiều giá trị trùng nhau.

> 💡 ✅ Đáp án hệ thống. Cấu hình mặc định của `dropna()` là `axis=0, how='any'`, nên sẽ xoá các hàng có ít nhất một giá trị thiếu.

**Câu 6.** _(câu 160)_ Trong quá trình làm sạch dữ liệu, khi loại bỏ các hàng chứa dữ liệu thiếu, nhược điểm chính là gì? _(Ôn tập Bài 6-7)_

- **A. Giảm kích thước mẫu.** ✅
- B. Tăng độ chính xác.
- C. Không có nhược điểm gì.
- D. Tăng tính ngẫu nhiên.

> 💡 ✅ Đáp án hệ thống. Xoá hoàn toàn các hàng có dữ liệu thiếu làm mất đi các quan sát, dẫn đến giảm kích thước mẫu và có thể mất thông tin quan trọng.

**Câu 7.** _(câu 161)_ Trong tiền xử lý dữ liệu, sự khác biệt chính khi điền giá trị thiếu bằng giá trị mean và median với dữ liệu có phân phối lệch (skewed) với nhiều giá trị ngoại lai (outliers) lớn là gì? _(Ôn tập Bài 6-7)_

- **A. Giá trị mean sẽ bị kéo về phía outlier, trong khi median ít bị ảnh hưởng bởi outlier hơn.** ✅
- B. Giá trị median sẽ bị ảnh hưởng bởi outlier, trong khi mean ổn định và đại diện cho dữ liệu tốt hơn.
- C. Không khác biệt đáng kể, cả hai đều đại diện tốt cho dữ liệu.
- D. Giá trị mean chỉ dùng cho phân phối chuẩn, giá trị median dùng cho mọi loại dữ liệu.

> 💡 ✅ Đáp án hệ thống. Mean cộng tổng tất cả giá trị nên bị kéo lệch mạnh về phía outlier; median phân tách theo thứ bậc nên bền vững hơn trước outlier.

**Câu 8.** _(câu 162)_ Đối với một biến phân loại (như "Giới tính" hoặc "Tỉnh thành") có dữ liệu bị thiếu, phương pháp điền khuyết nào sau đây là phổ biến nhất? _(Ôn tập Bài 6-7)_

- A. Điền bằng giá trị trung bình
- B. Điền bằng giá trị trung vị
- **C. Điền bằng giá trị xuất hiện nhiều nhất** ✅
- D. Điền bằng giá trị 0

> 💡 ✅ Đáp án hệ thống. Biến phân loại không thể tính trung bình/trung vị; cách phổ biến là điền bằng yếu vị (mode) — giá trị xuất hiện nhiều nhất.

**Câu 9.** _(câu 163)_ Trong Pandas, lệnh df.dropna(axis=1) thực hiện thao tác gì trên DataFrame df? _(Ôn tập Bài 6-7)_

- A. Xóa hàng có giá trị thiếu
- B. Xóa giá trị trùng
- **C. Xóa cột có giá trị thiếu** ✅
- D. Xóa hàng đầu

> 💡 ✅ Đáp án hệ thống. `axis=1` trong `dropna()` loại bỏ theo chiều cột, tức xoá các cột có chứa ít nhất một giá trị thiếu.

**Câu 10.** _(câu 164)_ Trong Pandas, lệnh nào được sử dụng để thay thế các giá trị thiếu (NaN) bằng số 0 trong DataFrame df? _(Ôn tập Bài 6-7)_

- A. df.dropna(0)
- B. df.zero()
- C. df.replace(0)
- **D. df.fillna(0)** ✅

> 💡 ✅ Đáp án hệ thống. `df.fillna(value)` là phương thức chuyên dùng để thay thế giá trị thiếu bằng một giá trị cụ thể; `fillna(0)` thay NaN bằng 0.

**Câu 11.** _(câu 167)_ Nhược điểm lớn nhất của phương pháp xóa hàng (dropna) khi xử lý dữ liệu thiếu là gì? _(Ôn tập Bài 6-7)_

- A. Làm sai lệch kiểu dữ liệu.
- B. Gây tốn bộ nhớ.
- **C. Làm giảm kích thước mẫu.** ✅
- D. Làm tăng độ nhiễu.

> 💡 ✅ Đáp án hệ thống. Xoá hàng (dropna) loại bỏ hoàn toàn các bản ghi có ô trống, làm giảm kích thước mẫu và có thể mất thông tin giá trị khác trong cùng hàng.

**Câu 12.** _(câu 219)_ Khi phân tích biến "Số lần mua hàng", nếu dữ liệu xuất hiện một vài khách hàng có số lần mua lớn bất thường (outliers), tại sao nên dùng giá trị Trung vị (Median) để đại diện thay vì giá trị Trung bình (Mean)? _(Ôn tập Bài 5/6/7/8)_

- A. Vì Median luôn lớn hơn Mean
- B. Vì Median là số nguyên
- C. Vì Mean không có nhiều ý nghĩa
- **D. Vì Median không bị nhiễu bởi outliers** ✅

> 💡 ✅ Đáp án hệ thống. Median xếp dữ liệu theo thứ bậc nên không bị kéo lệch bởi các giá trị outliers lớn, trong khi Mean cộng tổng tất cả giá trị nên dễ bị ảnh hưởng.

### 7.3. Chuẩn hoá dữ liệu và biến ít biến thiên (3 câu)

> 🔑 **Ghi nhớ:** Mục tiêu chính của chuẩn hoá (normalization) là **đưa dữ liệu về cùng thang đo**, không phải giảm kích thước hay xử lý thiếu/trùng lặp. `StandardScaler` áp dụng cho dữ liệu phân phối chuẩn thì đa số giá trị sau khi scale rơi vào khoảng **[-3, 3]** (độ lệch chuẩn), không phải khoảng cố định [0,1] hay [-1,1] như Min-Max/một số scaler khác. Một cột gần như không biến thiên (vd 99,9% cùng một giá trị) nên **loại bỏ** vì không giúp mô hình phân biệt được dữ liệu, không nên giữ lại hay nhân bản dòng thiểu số.

**Câu 1.** _(câu 53)_ Mục tiêu chính của chuẩn hóa dữ liệu (normalization) là gì? _(LTTN 7)_

- A. Giảm kích thước dữ liệu.
- **B. Đưa dữ liệu về cùng thang đo.** ✅
- C. Xóa dữ liệu thiếu hoặc trùng lặp.
- D. Phát hiện ngoại lai và loại bỏ.

> 💡 ✅ Đáp án hệ thống. Chuẩn hoá (normalization/scaling) đưa các biến về cùng một thang đo để so sánh/kết hợp công bằng giữa các đặc trưng, không liên quan trực tiếp đến xử lý thiếu, trùng lặp hay ngoại lai.

**Câu 2.** _(câu 56)_ Sau khi làm sạch dữ liệu, bạn phát hiện một cột "Quốc gia" có 99.9% giá trị là "Việt Nam", chỉ có 0.1% là các quốc gia khác. Hành động nào sau đây là chuyên nghiệp nhất khi xây dựng mô hình học máy? _(LTTN 7)_

- A. Giữ nguyên vì 0.1% vẫn là thông tin quý giá không nên bỏ lỡ.
- **B. Loại bỏ cột này vì nó có độ biến thiên (variance) quá thấp, gần như không giúp mô hình phân loại được dữ liệu.** ✅
- C. Thực hiện One-Hot Encoding để nhấn mạnh sự khác biệt của 0.1% đó.
- D. Nhân bản các dòng có quốc gia khác lên để mô hình học được tốt tất cả các quốc gia

> 💡 ✅ Đáp án hệ thống. Một cột gần như không biến thiên (gần như hằng số) không mang nhiều thông tin phân biệt cho mô hình, nên cách xử lý chuyên nghiệp là loại bỏ cột đó thay vì giữ nguyên, mã hoá nhấn mạnh hay nhân bản dữ liệu giả tạo.

**Câu 3.** _(câu 58)_ Khi dữ liệu phân phối chuẩn, StandardScaler đưa dữ liệu về khoảng nào? _(LTTN 7)_

- A. [0, 1]
- B. [0, 100]
- C. [-1, 1]
- **D. Đa số nằm trong khoảng [-3, 3]** ✅

> 💡 ✅ Đáp án hệ thống. `StandardScaler` chuẩn hoá theo độ lệch chuẩn (z-score); với dữ liệu phân phối chuẩn, đa số giá trị sau khi scale rơi vào khoảng [-3, 3], không bị ép cứng về [0,1] hay [-1,1] như Min-Max scaler.

### 7.4. Dữ liệu trùng lặp (duplicate data) (3 câu)

> 🔑 **Ghi nhớ:** `df.drop_duplicates()` loại bỏ hàng trùng lặp. Nguyên nhân phổ biến: lỗi nhập liệu, lỗi hệ thống ghi nhận nhiều lần, gộp dữ liệu từ nhiều nguồn — **không phải** do thu thập thiếu dữ liệu (đó là nguyên nhân của missing data, khác với duplicate data).

**Câu 1.** _(câu 158)_ Trong Pandas, phương thức nào được sử dụng để loại bỏ các hàng trùng lặp trong DataFrame df? _(Ôn tập Bài 6-7)_

- A. df.remove_duplicates()
- **B. df.drop_duplicates()** ✅
- C. df.remove_copy()
- D. df.drop_distinct()

> 💡 ✅ Đáp án hệ thống. `df.drop_duplicates()` là phương thức chuẩn của Pandas để tìm và loại bỏ các hàng trùng lặp trong DataFrame.

**Câu 2.** _(câu 165)_ Nguyên nhân nào sau đây không phải là lý do phổ biến gây ra dữ liệu trùng lặp? _(Ôn tập Bài 6-7)_

- A. Lỗi nhập liệu.
- B. Lỗi hệ thống ghi nhận nhiều lần.
- C. Gộp dữ liệu từ nhiều nguồn.
- **D. Thu thập thiếu dữ liệu.** ✅

> 💡 ✅ Đáp án hệ thống. Thu thập thiếu dữ liệu chỉ gây ra khuyết thiếu (missing data), không phải nguyên nhân tạo ra bản ghi trùng lặp (duplicate data).

**Câu 3.** _(câu 218)_ Trong thư viện pandas, lệnh df.duplicated().sum() trả về kết quả 5, nghĩa là: _(Ôn tập Bài 5/6/7/8)_

- **A. Có 5 hàng bị lặp lại.** ✅
- B. Có 5 cột có tên trùng nhau.
- C. Có 5 hàng giống hệt nhau.
- D. DataFrame có tổng cộng 5 dòng.

> 💡 ✅ Đáp án hệ thống. `df.duplicated()` đánh dấu True cho mỗi hàng là bản sao của hàng trước đó; `.sum()` cộng tổng số hàng bị đánh dấu trùng, ở đây là 5 hàng bị lặp lại.

## Bài 8 — Chuyển hoá và biến đổi dữ liệu

### 8.1. Kết hợp DataFrame: merge() và concat() (10 câu)

> 🔑 **Ghi nhớ:** `merge()` kết hợp hai DataFrame **theo khoá chung** (ghép theo cột, bổ sung thông tin từ bảng khác dựa trên khoá, vd ghép thông tin khách hàng vào bảng giao dịch theo mã khách hàng). `concat()` nối đơn giản **theo trục** (hàng hoặc cột), không cần khoá khớp. `how='right'` trong `merge()`: giữ **toàn bộ hàng của bảng bên phải**, chỉ lấy các hàng khớp từ bảng bên trái.

**Câu 1.** _(câu 61)_ Trong thư viện pandas (Python), hàm merge() dùng để làm gì? _(LTTN 8)_

- A. Sắp xếp dữ liệu.
- **B. Kết hợp hai DataFrame dựa trên khóa chung.** ✅
- C. Nối theo hàng.
- D. Đặt lại index.

> 💡 ✅ Đáp án hệ thống. `merge()` kết hợp hai DataFrame dựa trên một hoặc nhiều cột khoá chung, tương tự phép JOIN trong SQL.

**Câu 2.** _(câu 62)_ Trong thư viện pandas (Python), khi sử dụng tham số how='right' trong hàm pandas.merge(), kết quả sẽ như thế nào? _(LTTN 8)_

- **A. Bảo toàn toàn bộ các hàng từ DataFrame bên phải và chỉ lấy các hàng khớp từ DataFrame bên trái.** ✅
- B. Kết hợp dữ liệu dựa trên việc sắp xếp thứ tự bảng chữ cái của các chỉ số.
- C. Chỉ lấy các hàng xuất hiện ở DataFrame bên phải nhưng KHÔNG xuất hiện ở DataFrame bên trái.
- D. Xóa bỏ những hàng ở DataFrame bên phải nếu khóa của chúng không tồn tại ở DataFrame bên trái.

> 💡 ✅ Đáp án hệ thống. `how='right'` giữ nguyên toàn bộ hàng của DataFrame bên phải, chỉ lấy các hàng khớp khoá từ DataFrame bên trái (tương tự RIGHT JOIN).

**Câu 3.** _(câu 63)_ Khi phân tích dữ liệu sử dụng thư viện pandas, để bổ sung thông tin khách hàng (tên, nhóm, khu vực…) vào bảng giao dịch, thao tác xử lý dữ liệu phù hợp nhất là gì? _(LTTN 8)_

- A. Gộp dữ liệu theo hàng để tăng số quan sát.
- B. Tổ chức lại dữ liệu bằng reshape.
- **C. Ghép dữ liệu theo cột dựa trên khóa khách hàng.** ✅
- D. Chuẩn hóa dữ liệu giao dịch.

> 💡 ✅ Đáp án hệ thống. Bổ sung thông tin từ bảng khách hàng vào bảng giao dịch là bài toán ghép (merge) theo cột dựa trên khoá chung (mã khách hàng), không phải gộp theo hàng, reshape hay chuẩn hoá.

**Câu 4.** _(câu 69)_ Trong thư viện pandas (Python), sự khác nhau chính giữa hàm merge() và hàm concat() là gì? _(LTTN 8)_

- **A. Hàm merge() theo khóa, hàm concat() theo trục.** ✅
- B. Hai hàm giống nhau.
- C. Hàm merge() chỉ cho Series.
- D. Hàm concat() nhanh hơn.

> 💡 ✅ Đáp án hệ thống. `merge()` kết hợp dữ liệu dựa trên khoá chung (như JOIN); `concat()` chỉ đơn giản nối các đối tượng theo một trục (hàng hoặc cột), không cần so khớp khoá.

**Câu 5.** _(câu 97)_ Khi thực hiện phép gộp hai DataFrame bằng phương thức merge trong thư viện Pandas, nếu muốn sử dụng index của DataFrame ở bên phải làm khóa để nối hai bảng, ta cần dùng tham số nào? _(Ôn tập tổng hợp)_

- A. index_right=True
- **B. right_index=True** ✅
- C. on_index=True
- D. use_index=True

> 💡 ✅ Đáp án hệ thống. Tham số `right_index=True` trong `pandas.merge()` cho biết dùng index của DataFrame bên phải làm khoá nối.

**Câu 6.** _(câu 170)_ Khi phân tích dữ liệu sử dụng thư viện pandas, hai bảng dữ liệu (DataFrame) có cùng cấu trúc cột, mỗi bảng ghi nhận doanh thu của một chi nhánh khác nhau.
Mục tiêu là gộp dữ liệu để phân tích tổng doanh thu của toàn hệ thống.
Thao tác xử lý dữ liệu phù hợp nhất là gì? _(Ôn tập Bài 8/9 và học máy)_

- A. Gộp dữ liệu theo cột để bổ sung thuộc tính cho từng chi nhánh.
- B. Gộp dữ liệu theo khóa chung để tạo bảng mới rồi tổng hợp tổng doanh thu.
- **C. Gộp dữ liệu theo hàng rồi tổng hợp tổng doanh thu.** ✅
- D. Tổ chức lại dữ liệu bằng cách chuyển từ wide sang long.

> 💡 ✅ Đáp án hệ thống. Các DataFrame có cùng cấu trúc cột, đại diện cho các chi nhánh khác nhau, nên dùng `pd.concat(axis=0)` xếp chồng các dòng rồi tổng hợp doanh thu toàn hệ thống.

**Câu 7.** _(câu 171)_ Trong thư viện Pandas, khi dùng hàm merge() với tham số how="inner", kết quả gộp dữ liệu sẽ như thế nào? _(Ôn tập Bài 8/9 và học máy)_

- A. Giữ tất cả các dòng từ cả hai DataFrame, điền NaN nếu thiếu.
- B. Giữ tất cả các dòng từ DataFrame bên trái, bỏ dòng không khớp ở bên phải.
- **C. Chỉ giữ các dòng có khóa xuất hiện ở cả hai DataFrame.** ✅
- D. Giữ tất cả các dòng từ DataFrame bên phải, bỏ dòng không khớp ở bên trái.

> 💡 ✅ Đáp án hệ thống. Kiểu nối `inner` (mặc định của `merge()`) chỉ giữ những dòng có key xuất hiện đồng thời ở cả hai bảng.

**Câu 8.** _(câu 174)_ Khi phân tích dữ liệu sử dụng thư viện pandas, sai lầm nghiêm trọng nhất khi thực hiện phép gộp (merge) dữ liệu là gì? _(Ôn tập Bài 8/9 và học máy)_

- A. Merge chậm.
- **B. Sai khóa kết nối.** ✅
- C. Dữ liệu lớn.
- D. Dữ liệu nhiều cột.

> 💡 ✅ Đáp án hệ thống. Nếu chọn sai khóa kết nối, dữ liệu sau khi gộp có thể bị ghép sai đối tượng, mất dòng hoặc nhân bản dòng, dẫn đến kết quả phân tích sai.

**Câu 9.** _(câu 175)_ Trong thư viện pandas (Python), đoạn mã nào sau đây thực hiện việc gộp hai DataFrame df1 và df2 theo chiều dọc (xếp chồng hàng lên nhau)? _(Ôn tập Bài 8/9 và học máy)_

- A. pandas.concat([df1, df2], axis=1)
- B. pandas.merge(df1, df2, on='index')
- C. df1.join(df2, how='vertical')
- **D. pandas.concat([df1, df2], axis=0)** ✅

> 💡 ✅ Đáp án hệ thống. `pd.concat()` với `axis=0` nối dữ liệu theo hàng, ghép nhiều bảng cùng cấu trúc theo chiều dọc.

**Câu 10.** _(câu 177)_ Khi phân tích dữ liệu sử dụng thư viện pandas, thực hiện gộp (merge) dữ liệu kiểu left phù hợp nhất khi nào? _(Ôn tập Bài 8/9 và học máy)_

- A. Để giữ phần dữ liệu giao nhau.
- **B. Để ưu tiên dữ liệu từ bảng chính.** ✅
- C. Để kiểm tra thiếu dữ liệu.
- D. Để gộp toàn bộ dữ liệu từ hai bảng.

> 💡 ✅ Đáp án hệ thống. Left join giữ toàn bộ dữ liệu từ bảng bên trái và chỉ bổ sung thông tin khớp từ bảng bên phải — phù hợp khi bảng trái là bảng chính và không muốn mất quan sát.

### 8.2. MultiIndex và set_index() (7 câu)

> 🔑 **Ghi nhớ:** `MultiIndex` cho phép **nhiều cấp chỉ số** trên một trục, áp dụng được cho **cả trục hàng (index) và trục cột (columns)** của DataFrame. `df.set_index()` biến một cột có sẵn thành chỉ số (index); `reset_index()` làm ngược lại (đưa index thành cột thường).

**Câu 1.** _(câu 64)_ Trong thư viện pandas (Python), MultiIndex có thể áp dụng cho trục nào của DataFrame? _(LTTN 8)_

- A. Không áp dụng cho DataFrame, chỉ dùng cho Series.
- B. Chỉ trục hàng (index).
- C. Chỉ trục cột (columns).
- **D. Cả trục hàng (index) và trục cột (columns).** ✅

> 💡 ✅ Đáp án hệ thống. MultiIndex có thể áp dụng cho cả trục hàng (index) lẫn trục cột (columns) của DataFrame, không giới hạn chỉ một trục hay chỉ Series.

**Câu 2.** _(câu 65)_ Trong thư viện pandas (Python), giả sử bạn có DataFrame df với các cột dữ liệu. Bạn muốn biến một cột có sẵn thành chỉ số (index) của df để quản lý hàng tốt hơn. Hàm nào sau đây thực hiện thao tác trên? _(LTTN 8)_

- A. df.reset_index()
- B. df.reindex()
- **C. df.set_index()** ✅
- D. df.sort_index()

> 💡 ✅ Đáp án hệ thống. `df.set_index()` đặt một cột có sẵn làm chỉ số (index) mới; `reset_index()` làm ngược lại (đưa index về thành cột thường).

**Câu 3.** _(câu 66)_ Trong thư viện pandas (Python), MultiIndex có ý nghĩa gì? _(LTTN 8)_

- A. Chỉ cho phép một cấp chỉ số.
- B. Chỉ dùng cho cột.
- C. Chỉ dùng cho Series.
- **D. Cho phép nhiều cấp chỉ số trên một trục dữ liệu.** ✅

> 💡 ✅ Đáp án hệ thống. MultiIndex cho phép có nhiều cấp (level) chỉ số trên cùng một trục dữ liệu, giúp biểu diễn dữ liệu phân cấp.

**Câu 4.** _(câu 95)_ Phát biểu nào sau đây về chỉ số phân cấp (hierarchical indexing) trong thư viện Pandas là đúng nhất? _(Ôn tập tổng hợp)_

- A. Phương pháp sắp xếp lại dữ liệu theo cột.
- **B. Tính năng cho phép nhiều cấp độ nhãn (chỉ số) trên một trục (hàng hoặc cột).** ✅
- C. Chỉ số phân cấp được dùng chủ yếu để tăng tốc độ tính toán và không ảnh hưởng đến cách tổ chức dữ liệu.
- D. Công cụ để tạo biểu đồ.

> 💡 ✅ Đáp án hệ thống. Chỉ số phân cấp (hierarchical indexing) chính là MultiIndex trong Pandas, cho phép nhiều cấp độ nhãn trên một trục (hàng hoặc cột) để biểu diễn cấu trúc phân cấp.

**Câu 5.** _(câu 168)_ Khi biến đổi dữ liệu sử dụng thư viện Pandas (Python), bạn muốn đặt cột 'ID' làm chỉ số (index) cho DataFrame df.
Câu lệnh nào sau đây thực hiện yêu cầu trên? _(Ôn tập Bài 8/9 và học máy)_

- **A. df.set_index('ID')** ✅
- B. df.sort_index('ID')
- C. df.reindex('ID')
- D. df.reset_index('ID')

> 💡 ✅ Đáp án hệ thống. `set_index()` dùng để đưa một hoặc nhiều cột có sẵn trở thành chỉ số của DataFrame.

**Câu 6.** _(câu 172)_ Trong thư viện pandas (Python), Index được dùng để làm gì? _(Ôn tập Bài 8/9 và học máy)_

- A. Lưu kiểu dữ liệu.
- **B. Định danh và truy cập các hàng dữ liệu.** ✅
- C. Lưu giá trị dữ liệu.
- D. Định dạng bảng.

> 💡 ✅ Đáp án hệ thống. Index là nhãn dùng để xác định và truy cập các hàng dữ liệu; MultiIndex giúp tổ chức dữ liệu theo nhiều cấp độ.

**Câu 7.** _(câu 220)_ Trong thư viện pandas (Python), sau khi dùng hàm reset_index(), index cũ sẽ được xử lý thế nào? _(Ôn tập Bài 5/6/7/8)_

- A. Trở thành index mới.
- B. Giữ nguyên index.
- **C. Trở thành một cột dữ liệu.** ✅
- D. Bị xóa hoàn toàn.

> 💡 ✅ Đáp án hệ thống. `reset_index()` đưa index hiện tại về lại thành một cột dữ liệu thường, đồng thời tạo index mới là số nguyên liên tục từ 0.

### 8.3. Định dạng rộng/dài: pivot() và melt() (6 câu)

> 🔑 **Ghi nhớ:** `pivot(index=, columns=, values=)` chuyển dữ liệu **dài (long) sang rộng (wide)**: giá trị cột `columns` trở thành tên cột mới, `index` thành chỉ mục hàng, ô điền bằng `values`. `melt(id_vars=, value_vars=)` làm ngược lại, chuyển **rộng sang dài**: các cột trong `value_vars` được gộp thành hàng, giữ nguyên cột `id_vars` làm định danh. Dạng **wide** phù hợp khi trình bày báo cáo dạng bảng cho người đọc cuối; dạng **long** phù hợp hơn khi trực quan hoá xu hướng theo thời gian hoặc đưa vào mô hình phân tích nhiều chiều.

**Câu 1.** _(câu 67)_ Câu lệnh sau đây thực hiện thao tác biến đổi nào trên DataFrame df?
df.pivot(index="date", columns="item", values="value") _(LTTN 8)_

- A. Chuyển cột "date" thành các cột mới và cột "item" thành chỉ mục hàng.
- B. Chuyển đổi DataFrame từ dạng rộng (wide) sang dạng dài (long) với các cột "date", "item", "value".
- C. Tính tổng giá trị "value" theo từng nhóm ngày ("date") và mặt hàng ("item").
- **D. Tạo DataFrame mới với các dòng là các ngày ("date"), các cột là tên các mặt hàng ("item"), và điền dữ liệu vào ô bằng cột "value".** ✅

> 💡 ✅ Đáp án hệ thống. `pivot(index=, columns=, values=)` tạo DataFrame mới: `index` thành chỉ mục hàng, giá trị cột `columns` trở thành tên cột mới, ô được điền từ cột `values` — đây là chuyển từ dạng dài sang dạng rộng, không phải tính tổng theo nhóm (đó là groupby).

**Câu 2.** _(câu 68)_ Khi phân tích dữ liệu sử dụng thư viện pandas, khi nào nên giữ dữ liệu ở dạng "wide format"? _(LTTN 8)_

- A. Khi cần xây dựng mô hình phân tích.
- B. Khi cần trực quan hóa xu hướng theo thời gian.
- **C. Khi trình bày báo cáo dưới dạng bảng cho người dùng cuối.** ✅
- D. Khi cần phân tích dữ liệu nhiều chiều.

> 💡 ✅ Đáp án hệ thống. Dạng wide (mỗi biến một cột riêng) dễ đọc khi trình bày báo cáo dạng bảng cho người dùng cuối; xây mô hình, trực quan hoá xu hướng theo thời gian hay phân tích nhiều chiều thường phù hợp hơn với dạng long.

**Câu 3.** _(câu 70)_ Câu lệnh sau đây thực hiện thao tác biến đổi nào trên DataFrame df?
pandas.melt(df, id_vars="key", value_vars=["A", "B"]) _(LTTN 8)_

- A. Chuyển đổi dữ liệu từ dạng dài (long) sang dạng rộng (wide).
- **B. Chuyển các cột "A", "B" thành các hàng, giữ nguyên cột "key" làm cột định danh.** ✅
- C. Gộp hai cột "A" và "B" thành một cột tổng hợp tên là "key".
- D. Xóa cột "A" và "B", chỉ giữ lại cột "key".

> 💡 ✅ Đáp án hệ thống. `melt(id_vars=, value_vars=)` chuyển các cột trong `value_vars` (ở đây "A", "B") thành các hàng (dạng dài), trong khi cột `id_vars` ("key") được giữ nguyên làm cột định danh cho mỗi hàng.

**Câu 4.** _(câu 169)_ Trong thư viện pandas (Python), sau khi dùng hàm stack() trên DataFrame df, hàm nào sau đây được sử dụng để khôi phục lại cấu trúc bảng ban đầu? _(Ôn tập Bài 8/9 và học máy)_

- **A. df.unstack()** ✅
- B. df.melt()
- C. df.pivot()
- D. df.explode()

> 💡 ✅ Đáp án hệ thống. `stack()` chuyển cột thành hàng (rộng sang dài); `unstack()` thực hiện thao tác ngược lại, xoay dữ liệu trở về dạng rộng ban đầu.

**Câu 5.** _(câu 176)_ Đặc điểm nào mô tả đúng nhất về định dạng bảng dài (long format) trong phân tích dữ liệu? _(Ôn tập Bài 8/9 và học máy)_

- A. Bảng có rất nhiều cột và ít hàng.
- **B. Bảng có rất nhiều hàng và ít cột.** ✅
- C. Chỉ chứa các giá trị số và không có chuỗi ký tự.
- D. Mỗi quan sát được biểu diễn bằng một cột riêng.

> 💡 ✅ Đáp án hệ thống. Dữ liệu dạng dài tổ chức theo hướng mỗi hàng là một quan sát duy nhất, nên thường có nhiều hàng hơn và ít cột hơn so với dạng rộng.

**Câu 6.** _(câu 201)_ Trong thư viện Pandas (Python), với DataFrame df, điểm khác biệt chính giữa phương thức df.stack() và hàm pd.melt() là gì? _(Ôn tập tổng hợp)_

- A. df.stack() chuyển bảng từ dạng dài sang dạng rộng, còn pd.melt() chuyển từ dạng rộng sang dạng dài.
- B. df.stack() tự động xóa dữ liệu trùng, pd.melt() giữ nguyên.
- **C. df.stack() chuyển cột vào trục chỉ số (tạo MultiIndex), còn pd.melt() chuyển cột thành các hàng dữ liệu mới.** ✅
- D. df.stack() dùng cho số, pd.melt() dùng cho chuỗi.

> 💡 ✅ Đáp án hệ thống. `stack()` chuyển cột thành hàng và tạo cấu trúc chỉ số nhiều cấp (MultiIndex); `melt()` cũng tạo dữ liệu dạng dài nhưng biểu diễn các cột thành các hàng dữ liệu mới thay vì xoay cấp chỉ số.

### 8.4. Nhóm dữ liệu: groupby() (1 câu)

> 🔑 **Ghi nhớ:** `groupby()` chia dữ liệu thành các nhóm theo một khoá (hoặc cấp chỉ số), sau đó thực hiện thống kê tổng hợp (vd `groupby(level='Channel').sum()`).

**Câu 1.** _(câu 173)_ Trong thư viện pandas (Python), hàm groupby() được dùng để làm gì? _(Ôn tập Bài 8/9 và học máy)_

- **A. Chia dữ liệu thành các nhóm theo khóa.** ✅
- B. Sắp xếp dữ liệu.
- C. Đặt lại index.
- D. Nối dữ liệu.

> 💡 ✅ Đáp án hệ thống. `groupby()` dùng để nhóm dữ liệu theo một khoá hoặc một cấp chỉ số, sau đó thực hiện thống kê tổng hợp (vd `groupby(level='Channel').sum()`).

## Bài 9 — Trực quan hoá dữ liệu

### 9.1. Mục tiêu và nguyên tắc trực quan hoá (10 câu)

> 🔑 **Ghi nhớ:** Trong giai đoạn khám phá (exploration), mục tiêu trực quan hoá là **phát hiện xu hướng, mẫu lặp và điểm bất thường** trong dữ liệu, chưa phải để làm đẹp báo cáo. Khi chọn loại biểu đồ, câu hỏi đầu tiên cần đặt ra là **mục tiêu trình bày** (so sánh, phân bố, mối quan hệ hay thành phần) — không có biểu đồ "tốt nhất" cho mọi tình huống. Nguyên tắc **Trung thực (Truthful)**: không được bóp méo trục/tỷ lệ (vd trục thời gian không đều nhưng vẽ cách đều) để tạo cảm giác sai về xu hướng.

**Câu 1.** _(câu 71)_ Khi trực quan hóa dữ liệu, mục tiêu của trực quan hóa trong giai đoạn khám phá (exploration) là gì? _(LTTN 9)_

- A. Chuẩn bị hình ảnh hoàn chỉnh để báo cáo kết quả
- B. Tối ưu hình thức trình bày và bố cục biểu đồ
- C. Chuẩn hóa dữ liệu trước khi xây dựng mô hình
- **D. Phát hiện xu hướng, mẫu lặp và điểm bất thường trong dữ liệu** ✅

> 💡 ✅ Đáp án hệ thống. Ở giai đoạn khám phá, trực quan hoá dùng để phát hiện xu hướng, mẫu lặp và điểm bất thường trong dữ liệu, chưa phải để hoàn thiện hình ảnh báo cáo hay chuẩn hoá dữ liệu.

**Câu 2.** _(câu 78)_ Khi thiết kế, câu hỏi nào nên được đặt ra đầu tiên khi chọn loại biểu đồ? _(LTTN 9)_

- **A. Mục tiêu trình bày là gì: so sánh, phân bố, mối quan hệ hay thành phần?** ✅
- B. Nên dùng bao nhiêu màu để biểu đồ trông đẹp mắt?
- C. Biểu đồ nào đang được sử dụng nhiều nhất hiện nay?
- D. Nên dùng biểu đồ nào để tiết kiệm không gian hiển thị?

> 💡 ✅ Đáp án hệ thống. Chọn loại biểu đồ cần bắt đầu từ mục tiêu trình bày (so sánh, phân bố, mối quan hệ hay thành phần), không phải từ yếu tố thẩm mỹ hay độ phổ biến.

**Câu 3.** _(câu 80)_ Trong một báo cáo tài chính, để nhấn mạnh lợi nhuận đang tăng trưởng mạnh, người lập báo cáo đã sử dụng biểu đồ đường với các mốc thời gian trên trục hoành không đều nhau nhưng lại được vẽ cách đều nhau. Việc này tạo ra cảm giác tăng trưởng dốc đứng và liên tục, gây hiểu lầm cho người xem. Hành động này vi phạm nguyên tắc nào sau đây trong trực quan hóa dữ liệu? _(LTTN 9)_

- **A. Trung thực (Truthful)** ✅
- B. Có mục tiêu (Goal-oriented)
- C. Rõ ràng (Clarity)
- D. Khả dụng (Usability)

> 💡 ✅ Đáp án hệ thống. Vẽ các mốc thời gian không đều nhưng cách đều nhau để tạo cảm giác xu hướng sai lệch là vi phạm nguyên tắc Trung thực (Truthful) trong trực quan hoá.

**Câu 4.** _(câu 102)_ Phát biểu nào dưới đây phản ánh đúng nhất nguyên tắc lựa chọn biểu đồ trong trực quan hoá dữ liệu? _(Ôn tập tổng hợp)_

- A. Biểu đồ phổ biến nhất thường là lựa chọn tốt nhất
- B. Một loại biểu đồ có thể áp dụng cho mọi dạng dữ liệu
- C. Nên ưu tiên biểu đồ có thiết kế đẹp hơn nội dung
- **D. Không có biểu đồ "tốt nhất" cho mọi tình huống; cần chọn loại biểu đồ phù hợp với mục đích phân tích** ✅

> 💡 ✅ Đáp án hệ thống. Chọn biểu đồ cần dựa trên loại dữ liệu, mục tiêu phân tích và thông điệp muốn truyền đạt; không có biểu đồ nào phù hợp cho mọi tình huống.

**Câu 5.** _(câu 178)_ Thực hành nào sau đây giúp tăng khả năng dẫn dắt và đọc hiểu biểu đồ? _(Ôn tập Bài 8/9 và học máy)_

- A. Đặt legend tách rời hoàn toàn khỏi biểu đồ
- **B. Gắn nhãn trực tiếp lên biểu đồ và sử dụng chú thích để nhấn mạnh điểm quan trọng** ✅
- C. Giảm kích thước chữ để hiển thị được nhiều dữ liệu hơn
- D. Chỉ sử dụng màu sắc để truyền tải toàn bộ thông tin

> 💡 ✅ Đáp án hệ thống. Gắn nhãn và chú thích đúng chỗ giúp dẫn dắt người xem từ quan sát dữ liệu đến ý nghĩa phân tích.

**Câu 6.** _(câu 180)_ Vì sao nên hạn chế sử dụng các viết tắt khó hiểu trong biểu đồ? _(Ôn tập Bài 8/9 và học máy)_

- A. Vì các viết tắt làm biểu đồ kém thẩm mỹ
- B. Vì viết tắt làm tăng dung lượng dữ liệu hiển thị
- **C. Vì người xem có thể không hiểu ý nghĩa, dẫn đến hiểu sai dữ liệu** ✅
- D. Vì các viết tắt không phù hợp với biểu đồ số

> 💡 ✅ Đáp án hệ thống. Nếu dùng viết tắt khó hiểu mà không giải thích, người xem có thể hiểu sai dữ liệu hoặc bỏ sót thông điệp chính.

**Câu 7.** _(câu 184)_ Khi trực quan hóa dữ liệu, một tiêu đề biểu đồ tốt cần có đặc điểm nào? _(Ôn tập Bài 8/9 và học máy)_

- A. Chỉ nêu tên biến sử dụng
- B. Mô tả chi tiết toàn bộ dữ liệu
- C. Càng dài càng đầy đủ
- **D. Truyền đạt thông điệp chính của dữ liệu** ✅

> 💡 ✅ Đáp án hệ thống. Tiêu đề tốt không chỉ nêu tên biến mà còn định hướng người xem đến thông điệp hoặc phát hiện chính của biểu đồ.

**Câu 8.** _(câu 187)_ Khi trực quan hoá dữ liệu, thực hành nào sau đây nên tránh khi sử dụng màu sắc trong biểu đồ? _(Ôn tập Bài 8/9 và học máy)_

- A. Giới hạn số màu để giảm tải nhận thức
- B. Kiểm tra khả năng hiển thị với người khiếm khuyết thị giác màu
- C. Dùng màu sắc để nhấn mạnh thông tin quan trọng
- **D. Sử dụng quá nhiều màu và các cặp màu không thân thiện với người mù màu** ✅

> 💡 ✅ Đáp án hệ thống. Một lỗi thường gặp là dùng quá nhiều màu sắc; màu nên được dùng có chủ đích để làm rõ thông tin, không gây khó đọc hay nhầm lẫn.

**Câu 9.** _(câu 200)_ Theo các nguyên tắc thiết kế trực quan hóa dữ liệu hiệu quả, lý do chính khiến việc sử dụng biểu đồ 3D thường bị hạn chế là gì? _(Ôn tập tổng hợp)_

- A. Tốn nhiều thời gian để vẽ.
- B. Không xuất được file ảnh.
- **C. Làm mất tính chính xác và khó so sánh.** ✅
- D. Không hỗ trợ trên Jupyter.

> 💡 ✅ Đáp án hệ thống. Hiệu ứng 3D có thể bóp méo cảm nhận về chiều cao, diện tích và khoảng cách giữa các giá trị, khiến người xem khó so sánh chính xác.

**Câu 10.** _(câu 221)_ Trong giai đoạn khám phá dữ liệu bằng trực quan hóa, yếu tố nào cần được ưu tiên hàng đầu? _(Ôn tập Bài 5/6/7/8)_

- A. Chuẩn định dạng cho in ấn
- **B. Rõ ràng và nhanh để phát hiện mẫu** ✅
- C. Hình thức đẹp và hiệu ứng cao
- D. Màu sắc theo thương hiệu

> 💡 ✅ Đáp án hệ thống. Ở giai đoạn khám phá, mục tiêu là nhanh chóng phát hiện xu hướng/mẫu/bất thường, nên ưu tiên sự rõ ràng và tốc độ, không phải tính thẩm mỹ hay thương hiệu.

### 9.2. Các loại biểu đồ cơ bản (11 câu)

> 🔑 **Ghi nhớ:** **Histogram**: phân bố của một biến liên tục, chia theo khoảng (bin) — bin quá nhỏ làm biểu đồ nhiễu, khó nhận diện xu hướng. **Scatter plot**: quan hệ giữa hai biến liên tục, mỗi điểm là một quan sát (vd quảng cáo vs doanh thu). **Heatmap**: phù hợp với dữ liệu dạng ma trận hai chiều. **`plt.barh()`** (thanh ngang) thay cho `plt.bar()` khi có nhiều danh mục với tên dài.

**Câu 1.** _(câu 73)_ Trực quan hóa dữ liệu với biểu đồ nhiệt (Heatmap) thường được sử dụng hiệu quả nhất trong trường hợp nào? _(LTTN 9)_

- A. Trình bày dữ liệu dạng văn bản
- B. Phân tích dữ liệu đơn biến
- **C. Phân tích dữ liệu dạng ma trận hai chiều** ✅
- D. So sánh dữ liệu theo chuỗi thời gian

> 💡 ✅ Đáp án hệ thống. Heatmap biểu diễn giá trị bằng màu sắc trên lưới hai chiều, phù hợp nhất cho dữ liệu dạng ma trận (vd ma trận tương quan).

**Câu 2.** _(câu 74)_ Một công ty có dữ liệu về "Số tiền chi cho quảng cáo" (Biến X) và "Doanh thu bán hàng" (Biến Y) của 100 cửa hàng khác nhau. Họ cần xác định xem chi nhiều tiền quảng cáo hơn có thực sự dẫn đến doanh thu cao hơn không (tương quan thuận). Loại biểu đồ nào giúp quan sát mối quan hệ giữa hai biến số này tốt nhất? _(LTTN 9)_

- A. Biểu đồ nhiệt (Heatmap)
- B. Biểu đồ tròn (Pie chart)
- C. Biểu đồ tần suất (Histogram)
- **D. Biểu đồ phân tán (Scatter plot)** ✅

> 💡 ✅ Đáp án hệ thống. Scatter plot thể hiện quan hệ giữa hai biến liên tục, mỗi điểm là một quan sát — phù hợp nhất để quan sát tương quan giữa chi quảng cáo và doanh thu.

**Câu 3.** _(câu 75)_ Khi trực quan hóa dữ liệu bằng biểu đồ tần suất (Histogram), nếu chọn bin width quá nhỏ thường gây ra điều gì? _(LTTN 9)_

- A. Gây lỗi khi vẽ biểu đồ trong Python
- **B. Làm biểu đồ nhiễu và khó nhận diện xu hướng** ✅
- C. Làm mất hoàn toàn thông tin phân bố
- D. Làm thay đổi giá trị dữ liệu gốc

> 💡 ✅ Đáp án hệ thống. Bin quá nhỏ khiến histogram quá chi tiết, nhiều dao động nhỏ, làm người xem khó nhận diện xu hướng phân bố chung.

**Câu 4.** _(câu 76)_ Đâu là cách sử dụng phù hợp của biểu đồ tần suất (Histogram) trong trực quan hoá dữ liệu? _(LTTN 9)_

- A. So sánh giá trị giữa các danh mục rời rạc
- **B. Hiển thị phân bố của dữ liệu liên tục bằng cách chia thành các khoảng (bin)** ✅
- C. Thể hiện mối quan hệ giữa hai biến
- D. Minh hoạ tỷ trọng các thành phần trong tổng thể

> 💡 ✅ Đáp án hệ thống. Histogram dùng để hiển thị phân bố của một biến liên tục bằng cách chia giá trị thành các khoảng (bin); so sánh danh mục rời rạc dùng bar chart, quan hệ hai biến dùng scatter, tỷ trọng thành phần dùng pie chart.

**Câu 5.** _(câu 77)_ Trong trực quan hóa dữ liệu với thư viện Matplotlib, tình huống nào thích hợp nhất để sử dụng biểu đồ thanh ngang plot.barh() thay thế cho biểu đồ thanh đứng plot.bar()? _(LTTN 9)_

- A. Khi dữ liệu có giá trị âm.
- **B. Khi có nhiều danh mục với tên dài.** ✅
- C. Khi muốn vẽ nhanh hơn.
- D. Khi cần xuất file PDF.

> 💡 ✅ Đáp án hệ thống. Biểu đồ thanh ngang (`barh`) giúp hiển thị đầy đủ tên danh mục dài mà không bị chồng chéo/xoay chữ như thanh đứng.

**Câu 6.** _(câu 79)_ Biểu đồ phân tán (Scatter plot) được sử dụng phù hợp nhất trong trường hợp nào? _(LTTN 9)_

- **A. Thể hiện mối quan hệ giữa hai biến liên tục, mỗi điểm là một quan sát** ✅
- B. So sánh giá trị giữa các nhóm rời rạc
- C. Hiển thị phân bố của một biến duy nhất
- D. Minh hoạ tỷ trọng các thành phần trong tổng thể

> 💡 ✅ Đáp án hệ thống. Scatter plot phù hợp nhất để thể hiện mối quan hệ giữa hai biến liên tục, với mỗi điểm biểu diễn một quan sát.

**Câu 7.** _(câu 179)_ Hai biểu đồ tần suất (Histogram) biểu diễn cùng một tập dữ liệu nhưng cho hình dạng phân bố rất khác nhau. Nguyên nhân hợp lý nhất là gì? _(Ôn tập Bài 8/9 và học máy)_

- A. Dữ liệu đầu vào đã bị chuẩn hóa
- B. Thang đo trục Y khác nhau
- **C. Độ rộng bin (bin width) được lựa chọn khác nhau** ✅
- D. Histogram không phù hợp cho dữ liệu liên tục

> 💡 ✅ Đáp án hệ thống. Khi thay đổi độ rộng bin, các giá trị được gom vào các khoảng khác nhau nên hình dạng phân phối hiển thị có thể thay đổi dù dữ liệu gốc không đổi.

**Câu 8.** _(câu 181)_ Một công ty muốn dùng màu sắc để làm nổi bật các khung giờ cao điểm nhất trong tuần nhằm sắp xếp nhân sự hợp lý. Loại biểu đồ nào hiệu quả nhất để hiển thị mô hình này? _(Ôn tập Bài 8/9 và học máy)_

- A. Biểu đồ tròn (Pie chart)
- **B. Biểu đồ nhiệt (Heatmap)** ✅
- C. Biểu đồ phân tán (Scatter plot)
- D. Biểu đồ cột ngang (Bar chart)

> 💡 ✅ Đáp án hệ thống. Heatmap thể hiện giá trị bằng màu sắc, hữu ích để quan sát nhiều giá trị cùng lúc và phát hiện nhanh khung giờ cao điểm.

**Câu 9.** _(câu 182)_ Biểu đồ nào phù hợp trong các biểu đồ dưới đây dùng để hiển thị dữ liệu theo thời gian? _(Ôn tập Bài 8/9 và học máy)_

- A. Biểu đồ hộp (Box plot).
- B. Biểu đồ tròn (Pie chart).
- **C. Biểu đồ đường (Line chart).** ✅
- D. Biểu đồ phân tán (Scatter plot).

> 💡 ✅ Đáp án hệ thống. Line chart dùng để thể hiện sự thay đổi của dữ liệu theo thời gian, quan sát xu hướng tăng/giảm/biến động.

**Câu 10.** _(câu 183)_ Để xác định liệu trong lớp có sự phân hóa rõ rệt thành hai nhóm sinh viên giỏi và yếu hay không (hiện tượng phân phối hai đỉnh - bimodal), đồng thời quan sát mức độ tập trung và dải phân điểm số, nhà phân tích nên sử dụng loại biểu đồ nào sau đây? _(Ôn tập Bài 8/9 và học máy)_

- A. Biểu đồ chấm (Dot plot)
- **B. Biểu đồ tần suất (Histogram)** ✅
- C. Biểu đồ đường (Line chart)
- D. Biểu đồ phân tán (Scatter plot)

> 💡 ✅ Đáp án hệ thống. Histogram quan sát phân bố của một biến định lượng, giúp phát hiện phân phối lệch, bất thường hay tập trung thành các khoảng rõ rệt (bimodal).

**Câu 11.** _(câu 186)_ Khi trực quan hóa dữ liệu, trong trường hợp nào sau đây không nên sử dụng biểu đồ đường (line chart)? _(Ôn tập Bài 8/9 và học máy)_

- A. Khi các điểm có quan hệ liên tục
- B. Khi cần quan sát xu hướng tổng thể
- C. Khi dữ liệu thay đổi theo thời gian
- **D. Khi dữ liệu không có thứ tự hay chuỗi rõ ràng** ✅

> 💡 ✅ Đáp án hệ thống. Nếu dữ liệu không có thứ tự hoặc không tạo thành chuỗi rõ ràng, nối các điểm bằng đường có thể khiến người xem hiểu nhầm có xu hướng liên tục.

### 9.3. Cú pháp Matplotlib cơ bản (2 câu)

> 🔑 **Ghi nhớ:** `plt.title()` đặt tiêu đề biểu đồ (khác với đặt tên trục hay đổi màu).

**Câu 1.** _(câu 72)_ Trong thư viện Matplotlib, hàm plt.title() được dùng để làm gì khi tạo biểu đồ? _(LTTN 9)_

- A. Đặt tên trục x.
- **B. Đặt tiêu đề biểu đồ.** ✅
- C. Đặt màu biểu đồ.
- D. Xoay nhãn trục.

> 💡 ✅ Đáp án hệ thống. `plt.title()` dùng để đặt tiêu đề cho biểu đồ, khác với đặt tên trục (`xlabel`) hay tuỳ chỉnh màu sắc, nhãn.

**Câu 2.** _(câu 185)_ Trong thư viện Matplotlib, giả sử ta quy ước import matplotlib.pyplot as plt thì plt.rcParams được sử dụng để làm gì? _(Ôn tập Bài 8/9 và học máy)_

- **A. Lưu trữ và cấu hình các tham số mặc định** ✅
- B. Tạo subplot tự động
- C. Lưu hình ảnh ra file
- D. Vẽ nhanh các biểu đồ đơn giản

> 💡 ✅ Đáp án hệ thống. `plt.rcParams` dùng để thiết lập các tham số mặc định như kích thước hình, cỡ chữ, tiêu đề và nhãn trục.

## Ngoài 9 bài chính thức — Học máy có giám sát

> ⚠️ Nội dung dưới đây (mô hình học máy có giám sát/không giám sát, ma trận nhầm lẫn, các độ đo đánh giá) xuất hiện trong LTTN và ôn tập hệ thống, lấy từ file bài giảng `bai-9-mo-hinh-hoc-may-co-giam-sat.pdf`, nhưng **không có trong 9 bài của đề cương chi tiết học phần chính thức** (đề cương dừng ở Bài 9 Trực quan hoá). Xem ghi chú mismatch ở [README.md](README.md).

### ML.1. Khái niệm cơ bản học máy (14 câu)

> 🔑 **Ghi nhớ:** **Học có giám sát (Supervised Learning)**: huấn luyện trên dữ liệu đã gán nhãn (có cả đầu vào và nhãn/label đúng). **Học không có giám sát (Unsupervised Learning)**: dữ liệu chưa được gán nhãn. Biến mục tiêu cần dự đoán (vd "Buy" = 0/1) gọi là **Label**; tập dữ liệu dùng để huấn luyện mô hình gọi là **tập huấn luyện**. **Hồi quy tuyến tính (Linear Regression)** dùng để dự báo giá trị thuộc miền **liên tục** (không phải phân cụm hay giảm chiều). Mô hình Logistic dự báo xác suất — so với **ngưỡng phân loại** (thường 0,5): xác suất thấp hơn ngưỡng thì dự báo thuộc lớp 0 (vd "Không mua").

**Câu 1.** _(câu 86)_ Trong một tập dữ liệu dự báo khả năng khách hàng mua sản phẩm, biến "Buy" nhận giá trị 0 hoặc 1. Biến này đóng vai trò: _(LTTN 9 — học máy, ngoài đề cương)_

- **A. Label** ✅
- B. Feature
- C. Validation set
- D. Training set

> 💡 ✅ Đáp án hệ thống. Biến mục tiêu cần dự đoán (ở đây "Buy" 0/1) gọi là Label (nhãn), khác với Feature (biến đầu vào) hay các tập dữ liệu (training/validation set).

**Câu 2.** _(câu 87)_ Học không có giám sát (Unsupervised Learning) là phương pháp học máy sử dụng: _(LTTN 9 — học máy, ngoài đề cương)_

- A. Dữ liệu đã được gán nhãn
- B. Dữ liệu được gán nhãn một phần
- C. Dữ liệu chỉ gồm biến đầu vào và đầu ra
- **D. Dữ liệu chưa được gán nhãn** ✅

> 💡 ✅ Đáp án hệ thống. Học không có giám sát làm việc trên dữ liệu chưa được gán nhãn, khác với học có giám sát (dữ liệu có nhãn) hay bán giám sát (gán nhãn một phần).

**Câu 3.** _(câu 88)_ Mô hình Hồi quy tuyến tính (Linear Regression) thường được sử dụng để: _(LTTN 9 — học máy, ngoài đề cương)_

- A. Phân cụm dữ liệu
- B. Giảm số chiều dữ liệu
- C. Khai phá luật kết hợp
- **D. Dự báo giá trị thuộc miền liên tục** ✅

> 💡 ✅ Đáp án hệ thống. Hồi quy tuyến tính dùng để dự báo một giá trị số thuộc miền liên tục, không phải phân cụm, giảm chiều hay khai phá luật kết hợp.

**Câu 4.** _(câu 89)_ Trong học máy, tập dữ liệu được sử dụng để huấn luyện mô hình được gọi là: _(LTTN 9 — học máy, ngoài đề cương)_

- A. Tập kiểm tra
- B. Tập xác thực
- **C. Tập huấn luyện** ✅
- D. Tập đầu ra

> 💡 ✅ Đáp án hệ thống. Tập dữ liệu dùng để huấn luyện mô hình gọi là tập huấn luyện (training set), khác với tập kiểm tra (test set) hay tập xác thực (validation set).

**Câu 5.** _(câu 90)_ Một mô hình Logistic dự báo xác suất mua hàng của khách hàng là:
P(Buy=1)=0.48
Nếu ngưỡng phân loại là 0,5 thì kết quả dự báo là: _(LTTN 9 — học máy, ngoài đề cương)_

- **A. Không mua sản phẩm** ✅
- B. Mua sản phẩm
- C. Không xác định
- D. Sai số bằng 0

> 💡 ✅ Đáp án hệ thống. Xác suất dự báo (0.48) thấp hơn ngưỡng phân loại (0.5) nên mô hình dự báo thuộc lớp 0, tức "Không mua sản phẩm".

**Câu 6.** _(câu 91)_ Bước đầu tiên trong quy trình xây dựng mô hình học máy là: _(LTTN 9 — học máy, ngoài đề cương)_

- **A. Thu thập dữ liệu** ✅
- B. Đánh giá mô hình
- C. Triển khai mô hình
- D. Huấn luyện mô hình

> 💡 ✅ Đáp án hệ thống. Dữ liệu là nền tảng của mọi mô hình học máy; trước khi tiền xử lý, huấn luyện hay đánh giá, cần thu thập dữ liệu phù hợp với bài toán.

**Câu 7.** _(câu 92)_ Phương pháp học máy nào sử dụng dữ liệu đã được gán nhãn để huấn luyện mô hình? _(LTTN 9 — học máy, ngoài đề cương)_

- **A. Học có giám sát (Supervised Learning)** ✅
- B. Học không có giám sát (Unsupervised Learning)
- C. Học tăng cường (Reinforcement Learning)
- D. Học bán giám sát (Semi-Supervised Learning)

> 💡 ✅ Đáp án hệ thống. Học có giám sát sử dụng tập dữ liệu huấn luyện đã được gán nhãn (mỗi mẫu có đầu vào và nhãn đích), nhằm học mối quan hệ để dự đoán nhãn cho dữ liệu mới.

**Câu 8.** _(câu 188)_ Hồi quy Logistic (Logistic Regression) thường được sử dụng để giải quyết loại bài toán nào? _(Ôn tập Bài 8/9 và học máy)_

- A. Hồi quy
- **B. Phân lớp** ✅
- C. Phân cụm
- D. Giảm chiều dữ liệu

> 💡 ✅ Đáp án hệ thống. Hồi quy Logistic là mô hình phân lớp: đầu ra qua hàm sigmoid, nếu ≥0.5 gán nhãn 1, ngược lại gán nhãn 0.

**Câu 9.** _(câu 189)_ Trong Hồi quy Logistic, hàm sigmoid có nhiệm vụ: _(Ôn tập Bài 8/9 và học máy)_

- A. Chuẩn hóa dữ liệu
- B. Tính đạo hàm
- C. Chia dữ liệu thành các cụm
- **D. Chuyển đầu ra thành xác suất** ✅

> 💡 ✅ Đáp án hệ thống. Hàm sigmoid biến đổi giá trị thực thành xác suất nằm trong khoảng từ 0 đến 1.

**Câu 10.** _(câu 190)_ Học máy (Machine Learning) là một lĩnh vực thuộc: _(Ôn tập Bài 8/9 và học máy)_

- A. Cơ sở dữ liệu
- **B. Trí tuệ nhân tạo** ✅
- C. Mạng máy tính
- D. Hệ điều hành

> 💡 ✅ Đáp án hệ thống. Học máy là một nhánh của Trí tuệ nhân tạo (AI), nghiên cứu các phương pháp cho máy học từ dữ liệu mà không cần lập trình tường minh cho từng trường hợp.

**Câu 11.** _(câu 192)_ Bài toán xây dựng một mô hình để dự báo doanh thu của một cửa hàng dựa trên chi phí quảng cáo, số lượng nhân viên và số lượng khách hàng. Đây là: _(Ôn tập Bài 8/9 và học máy)_

- A. Bài toán phân lớp
- **B. Bài toán hồi quy** ✅
- C. Bài toán phân cụm
- D. Bài toán học tăng cường

> 💡 ✅ Đáp án hệ thống. Miền giá trị của doanh thu là liên tục và vô hạn, nên đây là bài toán Hồi quy, không phải phân lớp/phân cụm.

**Câu 12.** _(câu 193)_ Nếu mô hình Logistic dự báo xác suất là 0,75 và ngưỡng phân loại là 0,5 thì mẫu dữ liệu được gán vào lớp: _(Ôn tập Bài 8/9 và học máy)_

- A. 0
- **B. 1** ✅
- C. -1
- D. Không xác định

> 💡 ✅ Đáp án hệ thống. 0.75 > 0.5 (ngưỡng phân loại) nên mẫu được gán vào lớp 1.

**Câu 13.** _(câu 194)_ Trong mô hình Hồi quy Logistic, hàm nào được sử dụng để chuyển đổi đầu ra của mô hình thành xác suất? _(Ôn tập Bài 8/9 và học máy)_

- A. ReLU
- **B. Sigmoid** ✅
- C. Tanh
- D. Softmax

> 💡 ✅ Đáp án hệ thống. Hàm sigmoid biểu diễn mối quan hệ với đầu ra thuộc khoảng (0,1): đầu vào càng tăng thì đầu ra càng tiến đến 1, đầu vào càng giảm thì đầu ra càng tiến gần 0.

**Câu 14.** _(câu 195)_ Một mô hình Logistic dự báo xác suất khách hàng mua sản phẩm là 0,65.
Nếu doanh nghiệp thay đổi ngưỡng phân loại từ 0,5 lên 0,7 thì kết quả dự báo sẽ thay đổi như thế nào? _(Ôn tập Bài 8/9 và học máy)_

- A. Từ lớp 0 sang lớp 1
- B. Không thay đổi
- **C. Từ lớp 1 sang lớp 0** ✅
- D. Không thể xác định

> 💡 ✅ Đáp án hệ thống. Với ngưỡng 0,5: 0,65 > 0,5 → lớp 1. Với ngưỡng 0,7: 0,65 < 0,7 → lớp 0. Vậy kết quả dự báo chuyển từ lớp 1 sang lớp 0.

### ML.2. Đánh giá mô hình phân loại: ma trận nhầm lẫn, Precision/Recall (3 câu)

> 🔑 **Ghi nhớ:** Ma trận nhầm lẫn: **TP** = thực tế 1, dự đoán đúng là 1. **Precision** = TP/(TP+FP) — trong các mẫu mô hình dự đoán là 1, bao nhiêu % thực sự là 1. **Recall** = TP/(TP+FN) — trong các mẫu thực tế là 1, mô hình bắt được bao nhiêu %. Precision cao nhưng Recall thấp: dự đoán dương tính đáng tin cậy, nhưng bỏ sót nhiều trường hợp dương tính thật.

**Câu 1.** _(câu 81)_ Trong ma trận nhầm lẫn, TP (True Positive) là: _(LTTN 9 — học máy, ngoài đề cương)_

- **A. Mẫu thực tế là 1 và dự đoán là 1** ✅
- B. Mẫu thực tế là 0 và dự đoán là 0
- C. Mẫu thực tế là 1 nhưng dự đoán là 0
- D. Mẫu thực tế là 0 nhưng dự đoán là 1

> 💡 ✅ Đáp án hệ thống. True Positive (TP) là mẫu có nhãn thực tế là 1 và mô hình dự đoán đúng là 1.

**Câu 2.** _(câu 82)_ Một mô hình phân lớp có:
· TP = 40
· FP = 10
Giá trị Precision bằng: _(LTTN 9 — học máy, ngoài đề cương)_

- A. 0.40
- B. 0.50
- **C. 0.80** ✅
- D. 0.90

> 💡 ✅ Đáp án hệ thống. Precision = TP/(TP+FP) = 40/(40+10) = 40/50 = 0.80.

**Câu 3.** _(câu 85)_ Một mô hình phân lớp có:
Precision = 0,95, Recall = 0,50. Nhận xét nào phù hợp nhất? _(LTTN 9 — học máy, ngoài đề cương)_

- **A. Hầu hết các mẫu được mô hình gán nhãn là 1 có nhãn thực tế là 1. Nhưng nhiều mẫu có nhãn thực tế là 1 bị mô hình gán nhãn là 0.** ✅
- B. Mô hình phát hiện được hầu hết các mẫu có nhãn là 1.
- C. Mô hình có Accuracy bằng 95%.
- D. Mô hình hoạt động hoàn hảo.

> 💡 ✅ Đáp án hệ thống. Precision cao (0.95) cho thấy dự đoán nhãn 1 của mô hình đáng tin cậy; Recall thấp (0.50) cho thấy mô hình bỏ sót nhiều mẫu thực sự có nhãn 1.

### ML.3. Đánh giá mô hình hồi quy: R², RMSE (3 câu)

> 🔑 **Ghi nhớ:** **R²** (vd 0,92) cho biết mô hình giải thích được khoảng bấy nhiêu % (92%) sự biến thiên của dữ liệu, không phải tỷ lệ sai số hay accuracy. **RMSE** (sai số bình phương trung bình căn) càng **thấp** thì mô hình càng tốt — RMSE = 5 tốt hơn RMSE = 12.

**Câu 1.** _(câu 83)_ Một mô hình hồi quy có:
R2=0.92
Điều này có nghĩa là: _(LTTN 9 — học máy, ngoài đề cương)_

- A. Mô hình dự báo sai 92%.
- **B. Mô hình giải thích được khoảng 92% sự biến thiên của dữ liệu.** ✅
- C. Sai số trung bình bằng 0,92.
- D. Accuracy bằng 92%.

> 💡 ✅ Đáp án hệ thống. R² đo tỷ lệ phương sai của biến phụ thuộc được mô hình giải thích; R²=0.92 nghĩa là mô hình giải thích được khoảng 92% sự biến thiên của dữ liệu, không phải tỷ lệ sai số hay accuracy.

**Câu 2.** _(câu 84)_ Nếu giá trị RMSE của hai mô hình lần lượt là 5 và 12 thì: _(LTTN 9 — học máy, ngoài đề cương)_

- A. Hai mô hình có chất lượng như nhau
- B. Mô hình có RMSE = 12 tốt hơn
- **C. Mô hình có RMSE = 5 tốt hơn** ✅
- D. Không thể kết luận

> 💡 ✅ Đáp án hệ thống. RMSE càng thấp thì sai số dự báo càng nhỏ, mô hình càng tốt; RMSE = 5 nhỏ hơn 12 nên mô hình đó tốt hơn.

**Câu 3.** _(câu 191)_ Độ đo R² càng gần giá trị nào thì mô hình hồi quy càng tốt? _(Ôn tập Bài 8/9 và học máy)_

- A. -1
- B. 0
- **C. 1** ✅
- D. 10

> 💡 ✅ Đáp án hệ thống. R² đo tỷ lệ phần trăm biến thiên của biến mục tiêu được mô hình giải thích; càng gần 1 thì mô hình càng biểu diễn đúng sự biến thiên của dữ liệu.
