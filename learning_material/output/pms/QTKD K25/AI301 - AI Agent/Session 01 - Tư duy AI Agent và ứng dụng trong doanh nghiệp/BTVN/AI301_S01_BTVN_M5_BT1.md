# Bài tập về nhà: Lập đề xuất tổng thể ứng dụng AI Agent cho quy trình tư vấn bán hàng tại FPT Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S01_BTVN_M5_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 01 - Tư duy AI Agent và ứng dụng trong doanh nghiệp
- **Mức độ:** Mức 5: Tổng hợp & Đề xuất giải pháp - Bloom Level 5
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm 2 sinh viên

## 2. Bối cảnh
Khối Kinh doanh của FPT Telecom đang quản lý hàng nghìn yêu cầu đăng ký dịch vụ mỗi tuần từ cả khách hàng cá nhân và khách hàng doanh nghiệp B2B.

## 3. Tình huống
Tổng hợp toàn bộ kiến thức của Session 01 (Nguyên lý hoạt động của AI Agent, Quy trình chung 5 bước, Khung phân tích GIWO và 4 thành phần cốt lõi), bạn hãy lập một Bản đề xuất triển khai AI Agent hỗ trợ phân loại khách hàng và tư vấn gói cước tự động trên nền tảng Google Antigravity.

## 4. Dữ liệu / Thông tin đầu vào
Hiện trạng: 5 chuyên viên tư vấn phải xử lý 150 hồ sơ khách hàng B2B/tuần, mất trung bình 18 giờ mới phản hồi được cho khách hàng. Mục tiêu: Tự động phân loại khách hàng tiềm năng (Hot / Warm / Không phù hợp) và rút ngắn thời gian phản hồi xuống dưới 15 phút.
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập Bản thiết kế GIWO cho bài toán:** Xác định rõ Mục tiêu định lượng, Dữ liệu đầu vào (`fpt_telecom_leads.csv`), Quy trình 4 bước chia nhỏ công việc và Kết quả đầu ra.
- **Nhiệm vụ 2: Mô tả quy trình vận hành theo chu trình ReAct trên Google Antigravity:** Trình bày 4 bước AI Agent thực hiện trên không gian làm việc (Phân tích yêu cầu -> Gọi công cụ đọc dữ liệu & chấm điểm -> Kiểm tra kết quả -> Xuất bảng phân loại khách hàng).
- **Nhiệm vụ 3: Đánh giá lợi ích kinh doanh và thiết lập giới hạn an toàn:** Ước tính thời gian tiết kiệm được cho đội ngũ kinh doanh và nêu các quy tắc bảo vệ dữ liệu khách hàng.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo định dạng Markdown (`.md`).
- Dung lượng: Khoảng 500 - 650 từ.
- Nội dung trình bày rõ ràng, ngôn ngữ tự nhiên, bám sát quy trình nghiệp vụ và lý thuyết bài học.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Bản thiết kế GIWO đầy đủ, logic và bám sát bài toán FPT Telecom (3.5 điểm).
 - Xác định chuẩn xác mục tiêu, dữ liệu đầu vào, các bước xử lý và bảng kết quả (3.5 điểm).
- Tiêu chí 2: Mô tả đúng quy trình vận hành 4 bước ReAct trên Google Antigravity (3.5 điểm).
 - Trình bày mạch lạc cách AI Agent đọc dữ liệu, chấm điểm và xuất báo cáo (3.5 điểm).
- Tiêu chí 3: Đánh giá rõ hiệu quả kinh doanh và các giới hạn an toàn (3.0 điểm).
 - Chứng minh được lợi ích tiết kiệm thời gian và nêu đủ các chốt chặn kiểm soát (3.0 điểm).
