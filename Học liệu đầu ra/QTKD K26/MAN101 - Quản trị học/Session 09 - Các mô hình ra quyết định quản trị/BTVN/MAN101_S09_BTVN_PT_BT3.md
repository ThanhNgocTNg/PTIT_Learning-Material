# Bài tập về nhà: Đề xuất hệ thống hỗ trợ ra quyết định DSS dự báo nhập hàng Tết tại Co.opmart

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S09_L03_BTVN_VDNC_BT3

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 09 - Các mô hình ra quyết định quản trị

- **Lesson:** Lesson 3: Các mô hình ra quyết định phổ biến

- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC) - FAIR

- **Thời gian làm bài dự kiến:** 55 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Hệ thống Siêu thị Co.opmart (thuộc Liên hiệp Hợp tác xã Thương mại TP.HCM - Saigon Co.op) với mạng lưới hơn 130 siêu thị và đại siêu thị trên toàn quốc đang chuẩn bị cho chiến dịch phục vụ Tết Giáp Thìn. Đây là giai đoạn doanh số bán lẻ tăng vọt gấp 3 - 5 lần so với ngày thường và đóng góp tới 30% tổng doanh thu cả năm của toàn chuỗi.

Trong các năm trước, việc ra quyết định khối lượng và thời điểm nhập hàng cho từng nhóm ngành hàng (thực phẩm tươi sống, bánh kẹo, đồ uống, hóa mỹ phẩm) chủ yếu phụ thuộc vào kinh nghiệm chủ quan và cảm tính của các Giám đốc Ngành hàng. Hậu quả là chuỗi siêu thị liên tục đối mặt với 2 vấn đề nhức nhối: Một số mặt hàng đắt khách bị đứt hàng cục bộ (Stockout) làm mất doanh thu, trong khi nhiều mặt hàng tươi sống lại bị tồn kho ứ đọng sau Tết, buộc phải bán thanh lý lỗ từ 30% đến 50%.

## 3. Tình huống

Sinh viên trong vai trò Trưởng Ban Chuyển đổi số &amp; Tối ưu hóa Vận hành Chuỗi cung ứng tại Saigon Co.op, nhận chỉ thị từ Tổng Giám đốc: Xây dựng đề án thiết kế một Hệ thống Hỗ trợ Ra Quyết định (Decision Support System - DSS) tích hợp thuật toán Trí tuệ nhân tạo (AI Machine Learning) để chuẩn hóa và tự động hóa quy trình dự báo nhu cầu nhập hàng Tết.

Đề án cần giải quyết mối quan hệ tương tác giữa công nghệ số và con người trong quản trị: Xác định các nguồn dữ liệu đầu vào cốt lõi cho mô hình thuật toán, phân định ranh giới giữa gợi ý của thuật toán và quyền phán quyết cuối cùng của nhà quản trị ngành hàng, đảm bảo tính thích ứng linh hoạt trước biến động thực tế.

## 4. Dữ liệu / Thông tin đầu vào

Bảng phân tích dữ liệu sai lệch dự báo nhập hàng thủ công năm trước và mục tiêu cải thiện bằng hệ thống DSS:

| Nhóm ngành hàng chủ lực | Sai lệch dự báo cũ (Phương pháp thủ công) | Tỷ lệ tổn thất doanh thu / Hủy hàng | Mục tiêu cải thiện với Hệ thống DSS AI |
| --- | --- | --- | --- |
| **Thực phẩm tươi sống (Thịt, cá, rau củ)** | Thừa hàng 28% sau ngày mùng 1 Tết | Tổn thất 4.2 tỷ đồng do hàng cận date | Sai lệch dự báo dưới 8%, giảm hủy hàng 70% |
| **Bánh mứt kẹo quà Tết** | Thiếu hàng 32% trong 5 ngày giáp Tết | Mất doanh thu ước tính 8.5 tỷ đồng | Đảm bảo tỷ lệ đáp ứng hàng hóa đạt 98% |
| **Bia, rượu và nước giải khát** | Sai lệch thời điểm nhập hàng sớm 15 ngày | Tốn chi phí lưu kho tăng thêm 18% | Tối ưu hóa mô hình Just-in-Time (JIT) |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện cấu trúc và đề xuất 4 nguồn dữ liệu đầu vào cho hệ thống DSS

Trình bày cấu trúc cơ bản của Hệ thống Hỗ trợ Ra Quyết định (DSS). Xác định và phân tích chi tiết ít nhất 4 nguồn dữ liệu đầu vào trọng yếu mà hệ thống DSS của Co.opmart bắt buộc phải thu thập để thuật toán AI dự báo chính xác nhu cầu nhập hàng Tết.

### Nhiệm vụ 2: Mổ xẻ vai trò con người trong kỷ nguyên ra quyết định bằng AI

Phân tích câu hỏi quản trị cốt lõi: Khi hệ thống DSS tích hợp AI đã tự động đưa ra các con số gợi ý nhập hàng tối ưu, vai trò ra quyết định của các Giám đốc Ngành hàng có trở nên thừa thãi hay không? Tại sao con người vẫn giữ vai trò quyết định tối hậu (Human-in-the-loop)?

### Nhiệm vụ 3: Đánh giá đánh đổi chiến lược giữa chi phí trữ hàng và rủi ro đứt hàng

So sánh đánh đổi chiến lược giữa hai tình huống sai lầm: Nhập thừa hàng (tốn chi phí kho bãi, rủi ro hủy hàng) và Nhập thiếu hàng (mất doanh số, mất khách hàng vào tay WinMart/GO!). Thiết lập hàm mục tiêu tối ưu hóa cho mô hình DSS.

### Nhiệm vụ 4: Thiết lập quy trình phối hợp giữa thuật toán DSS và nhà quản trị

Thiết kế quy trình 4 bước tương tác giữa Giám đốc Ngành hàng và hệ thống DSS: Hệ thống xuất dự báo tự động -&gt; Nhà quản trị rà soát điều chỉnh dựa trên thông tin định tính -&gt; Hệ thống cập nhật kịch bản rủi ro -&gt; Phê duyệt đơn đặt hàng tự động gửi nhà cung cấp.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản đề án thiết kế hệ thống hỗ trợ ra quyết định DSS nhập hàng (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bản đề xuất 4 nguồn dữ liệu đầu vào cho hệ thống DSS.

- Luận giải triết lý Human-in-the-loop trong quản trị hiện đại.

- Phân tích đánh đổi giữa chi phí tồn kho và rủi ro thiếu hụt hàng hóa.

- Quy trình tương tác 4 bước giữa người quản lý và thuật toán AI.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Đề xuất đầy đủ và chính xác 4 nguồn dữ liệu đầu vào cho DSS (3.0 điểm)**

Nêu đúng và phân tích sâu sắc 4 nguồn dữ liệu: Dữ liệu bán lẻ lịch sử quét mã POS 3 mùa Tết gần nhất (0.75 điểm), Dữ liệu khuyến mãi và tồn kho thời gian thực (0.75 điểm), Dữ liệu vĩ mô và chỉ số niềm tin tiêu dùng/thu nhập (0.75 điểm), Dữ liệu ngoại sinh thời tiết, giao thông và động thái đối thủ cạnh tranh (0.75 điểm).

- **Tiêu chí 2: Khẳng định sâu sắc nguyên lý Human-in-the-loop (2.5 điểm)**

Lập luận vững chắc chứng minh con người không thừa thãi: AI xử lý dữ liệu định lượng quá khứ nhưng con người xử lý các biến số định tính bất thường (tin đồn thị trường, khủng hoảng truyền thông của nhà cung ứng, chính sách đột xuất) (1.5 điểm).

- Xác lập vai trò của nhà quản trị là kiểm soát biên đạo đức và chịu trách nhiệm pháp lý cuối cùng (1.0 điểm).

- **Tiêu chí 3: Phân tích đánh đổi chi phí và hàm mục tiêu quản trị (2.5 điểm)**

Phân tích rõ sự khác biệt chi phí biên giữa hàng có hạn sử dụng ngắn (thịt, rau củ) và hàng bảo quản lâu (đồ uống đóng lon) để thiết lập cận an toàn (1.5 điểm).

- Xác lập được công thức cân bằng chi phí cơ hội trong mô hình DSS (1.0 điểm).

- **Tiêu chí 4: Thiết kế quy trình phối hợp vận hành thực tế (2.0 điểm)**

Xây dựng được quy trình 4 bước mạch lạc, phân định rõ quyền hạn điều chỉnh và ngưỡng sai số cho phép (1.25 điểm).

- Không sử dụng từ cấm, định dạng chuẩn Markdown (0.75 điểm).