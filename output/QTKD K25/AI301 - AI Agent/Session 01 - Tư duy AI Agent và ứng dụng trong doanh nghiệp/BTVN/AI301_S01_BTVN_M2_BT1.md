# Bài tập về nhà: Vận dụng quy trình 5 bước của AI Agent xử lý bài toán báo giá kênh truyền tại FPT Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S01_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 01 - Tư duy AI Agent và ứng dụng trong doanh nghiệp
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Bloom Level 3-4
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Bộ phận Kinh doanh Khách hàng Doanh nghiệp (B2B) của FPT Telecom thường xuyên nhận được các email yêu cầu báo giá dịch vụ đường truyền Internet Leased Line và dịch vụ lưu trữ đám mây (Cloud Backup) với mức ngân sách giới hạn.

## 3. Tình huống
Một doanh nghiệp sản xuất (600 nhân sự) gửi email yêu cầu báo giá gói Leased Line 500Mbps kèm Cloud Backup với ngân sách tối đa 120 triệu VNĐ/năm, trong khi tổng giá niêm yết tiêu chuẩn là 150 triệu VNĐ/năm. Bạn cần thiết kế luồng xử lý 5 bước để AI Agent tự động tìm phương án ưu đãi phù hợp thay vì từ chối khách hàng.

## 4. Dữ liệu / Thông tin đầu vào
Giá niêm yết Leased Line 500Mbps: 135 triệu VNĐ/năm; Cloud Backup: 15 triệu VNĐ/năm. Chính sách công ty cho phép giảm 10% khi thanh toán trước 12 tháng và hỗ trợ thêm gói ưu đãi chuyển đổi số để đưa chi phí về 121.5 triệu VNĐ/năm.
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết kế chi tiết quy trình 5 bước của AI Agent:** Trình bày rõ hoạt động của AI Agent qua 5 bước: Tiếp nhận yêu cầu, Lập kế hoạch, Gọi công cụ tra cứu, Kiểm tra kết quả và Tự rà soát điều chỉnh phương án giá.
- **Nhiệm vụ 2: Phân tích vai trò của bước Tự rà soát và điều chỉnh (Reflection):** Giải thích cách AI Agent nhận diện khoản chênh lệch ngân sách 30 triệu VNĐ và tự động đề xuất gói thanh toán 12 tháng thay vì báo giá vượt ngân sách.
- **Nhiệm vụ 3: Xác định bước kiểm duyệt của con người:** Chỉ rõ nội dung nào AI Agent tự động chuẩn bị và bước nào chuyên viên kinh doanh cần kiểm tra trước khi gửi báo giá chính thức.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo định dạng Markdown (`.md`).
- Dung lượng: Khoảng 400 - 550 từ.
- Nội dung trình bày rõ ràng, ngôn ngữ tự nhiên, bám sát quy trình nghiệp vụ và lý thuyết bài học.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế đúng quy trình 5 bước của AI Agent cho bài toán báo giá (4.0 điểm).
 - Mô tả rõ ràng, sát thực tế hoạt động của cả 5 bước (2.5 điểm).
 - Xác định đúng các bảng dữ liệu và công cụ tính toán cần dùng (1.5 điểm).
- Tiêu chí 2: Làm rõ cơ chế Tự rà soát và điều chỉnh phương án thương mại (3.5 điểm).
 - Giải thích hợp lý cách xử lý chênh lệch giữa giá niêm yết và ngân sách (2.0 điểm).
 - Đề xuất phương án ưu đãi đúng quy định của doanh nghiệp (1.5 điểm).
- Tiêu chí 3: Thiết lập đúng chốt chặn kiểm duyệt của chuyên viên (2.5 điểm).
 - Phân định rõ trách nhiệm giữa AI Agent và chuyên viên kinh doanh (1.5 điểm).
 - Đảm bảo tính chính xác và an toàn trước khi gửi khách hàng (1.0 điểm).
