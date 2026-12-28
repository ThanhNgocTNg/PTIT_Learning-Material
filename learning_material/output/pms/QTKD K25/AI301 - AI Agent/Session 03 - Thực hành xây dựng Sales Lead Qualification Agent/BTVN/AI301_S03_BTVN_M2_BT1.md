# Bài tập về nhà: Phân tích nhật ký thực thi và tối ưu hóa logic phân loại Customer Segmentation

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S03_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 03 - Thực hành xây dựng Sales Lead Qualification Agent
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Bloom Level 3-4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
FPT SmartBiz tiếp nhận dữ liệu Lead đa kênh (Facebook Ads, Google Search, Hội thảo chuyển đổi số, Giới thiệu đối tác).

## 3. Tình huống
Trong tuần đầu chạy thử nghiệm, AI Agent phân loại nhầm một số Lead có ngân sách lớn nhưng là cá nhân thành 'Hot Lead'. Bạn phải đọc nhật ký thực thi (Execution Trace), phát hiện nguyên nhân gốc rễ và tinh chỉnh lại logic phân khúc khách hàng của Skill `customer_segmentation`.

## 4. Dữ liệu / Thông tin đầu vào
Log lỗi thực thi: Lead LD-8812 ghi nhận ngân sách 500 triệu nhưng mã số thuế là cá nhân kinh doanh tự do, quy mô 1 nhân sự, Agent chấm 80 điểm và phân loại Hot Lead.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Bóc tách lỗi logic trong nhật ký:** Phân tích tại sao Agent bị nhầm lẫn giữa khách hàng doanh nghiệp và cá nhân.
- **Nhiệm vụ 2: Tinh chỉnh điều kiện tiên quyết (Prerequisite Conditions):** Bổ sung điều kiện lọc bắt buộc: Nếu không phải pháp nhân doanh nghiệp (không có mã số thuế công ty), điểm số tối đa không vượt quá 45 điểm.
- **Nhiệm vụ 3: Kiểm thử hồi quy (Regression Testing):** Chạy lại bộ 10 Leads kiểm thử để đảm bảo lỗi không tái diễn và không làm ảnh hưởng đến các Lead doanh nghiệp thật.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Phân tích Lỗi & Tối ưu Markdown (.md).
- Dung lượng: 350 - 500 từ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Nhận diện chính xác nguyên nhân gốc rễ của lỗi logic (3.5 điểm).
 - Phân tích sâu sắc nhật ký thực thi và chỉ ra điểm hổng trong tiêu chí (2.0 điểm).
 - Đánh giá được rủi ro vận hành khi phân loại sai cho đội bán hàng (1.5 điểm).
- Tiêu chí 2: Thiết kế giải pháp tinh chỉnh điều kiện rào chắn (3.5 điểm).
 - Bổ sung quy tắc sàng lọc tiên quyết chặt chẽ, an toàn (2.0 điểm).
 - Cập nhật bảng quy tắc phân loại rõ ràng và minh bạch (1.5 điểm).
- Tiêu chí 3: Kết quả kiểm thử hồi quy đạt chuẩn 100% (3.0 điểm).
 - Bộ 10 Leads được phân loại chính xác tuyệt đối (1.5 điểm).
 - Không phát sinh lỗi thao tác cập nhật dữ liệu sang các phân khúc khác (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
