# Bài tập về nhà: Phát triển Custom Skill 'competitor_analysis' lập ma trận so sánh SWOT đối thủ

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S04_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 04 - Thực hành xây dựng Business Development Research Agent
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Bloom Level 3-4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
FPT CyberGuard cạnh tranh trực tiếp với 2 đối thủ sừng sỏ là Viettel Cyber Security và VNPT Cyber Immunity trong phân khúc khách hàng tài chính.

## 3. Tình huống
Bạn được yêu cầu phát triển Custom Skill `competitor_analysis` có khả năng tự động nạp hồ sơ dữ liệu đối thủ và sinh ma trận so sánh điểm mạnh/yếu (SWOT) đa chiều, chỉ ra các khoảng trống dịch vụ chưa được đáp ứng.

## 4. Dữ liệu / Thông tin đầu vào
Dữ liệu đối thủ: Viettel có hạ tầng mạng viễn thông mạnh nhất nhưng chi phí dịch vụ rất cao; VNPT có thế mạnh khối cơ quan nhà nước nhưng độ linh hoạt trong tích hợp phần mềm chưa cao; FPT có thế mạnh về công nghệ AI và đội ngũ kỹ sư phần mềm linh hoạt.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Xây dựng tệp dữ liệu đối thủ:** Đóng gói thông tin năng lực, chứng chỉ quốc tế và chính sách giá của các đối thủ vào thư mục `references/`.
- **Nhiệm vụ 2: Thiết lập Kịch bản Prompting Tổng hợp Ma trận Đối thủ:** Viết prompt yêu cầu Agent tổng hợp ma trận so sánh 4 chiều: Chi phí, Tính năng AI, Khả năng tùy biến, và Thời gian triển khai.
- **Nhiệm vụ 3: Phân tích khoảng trống thị trường (Market Gaps):** Chỉ ra ít nhất 02 điểm khác biệt độc quyền mà FPT CyberGuard có thể khai thác để giành ưu thế.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Phân tích Cạnh tranh Markdown (.md).
- Dung lượng: 350 - 500 từ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Dữ liệu tham chiếu đối thủ chuẩn hóa và khách quan (3.0 điểm).
 - Cấu trúc bảng thông tin đầy đủ thông tin kỹ thuật và chính sách (1.5 điểm).
 - Thông tin đánh giá công tâm, không bôi nhọ đối thủ (1.5 điểm).
- Tiêu chí 2: Quy trình tạo ma trận so sánh đa chiều chuẩn xác (3.5 điểm).
 - Kịch bản câu lệnh điều phối xử lý dữ liệu và xuất bảng đối chiếu Markdown trực quan (2.0 điểm).
 - Thang đo định lượng rõ ràng cho từng tiêu chí cạnh tranh (1.5 điểm).
- Tiêu chí 3: Khám phá khoảng trống thị trường và đề xuất sắc bén (3.5 điểm).
 - Nhận diện đúng điểm yếu về tính linh hoạt của đối thủ (2.0 điểm).
 - Định vị được lợi thế công nghệ AI độc quyền của FPT CyberGuard (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
