# Bài tập về nhà: Xây dựng Custom Skill 'market_research' tính toán quy mô thị trường TAM/SAM/SOM

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S04_BTVN_M1_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 04 - Thực hành xây dựng Business Development Research Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
FPT CyberGuard là đơn vị thành viên chuyên trách dịch vụ an ninh mạng và an toàn thông tin thuộc Tập đoàn FPT.

## 3. Tình huống
Ban Giám đốc BizDev yêu cầu bạn xây dựng Custom Skill `market_research` giúp tự động phân tích quy mô thị trường dịch vụ giám sát an toàn thông tin (SOC-as-a-Service) cho khối ngân hàng và tổ chức tài chính tại Việt Nam.

## 4. Dữ liệu / Thông tin đầu vào
Dữ liệu thị trường: Toàn thị trường Việt Nam có 39 ngân hàng và hơn 1.200 tổ chức tài chính/trung gian thanh toán. Chi tiêu an ninh mạng trung bình của một ngân hàng khoảng 15 tỷ VNĐ/năm; trong đó ngân sách dành cho thuê ngoài dịch vụ giám sát chiếm khoảng 25%. Mục tiêu của FPT CyberGuard là chiếm lĩnh 20% thị phần khối ngân hàng vừa và nhỏ trong 2 năm tới.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập cấu trúc Skill:** Soạn thảo tệp SKILL.md với đầy đủ thông tin khai báo kỹ năng và kịch bản thực thi.
- **Nhiệm vụ 2: Thiết lập Kịch bản Prompting Định lượng Quy mô Thị trường:** Viết prompt yêu cầu Agent tính toán chính xác 3 chỉ số TAM, SAM, SOM bằng tiền đồng và USD.
- **Nhiệm vụ 3: Xuất bản tóm tắt phân tích thị trường:** Trình bày bảng phân tích kèm trích dẫn các căn cứ pháp lý theo Thông tư 09/NHNN.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Markdown (.md).
- Dung lượng: 450 - 600 từ.
- Kèm công cụ tính toán tự động và bảng số liệu định lượng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Cấu trúc Custom Skill chuẩn mực trên Google Antigravity (3.0 điểm).
 - Thông tin khai báo kỹ năng chuẩn, từ khóa kích hoạt nhạy bén với từ khóa nghiên cứu thị trường (1.5 điểm).
 - Phân định rõ ràng giữa tài liệu tham chiếu và mã thực thi (1.5 điểm).
- Tiêu chí 2: Công cụ tính toán tự động tính toán số liệu TAM/SAM/SOM chính xác (4.0 điểm).
 - Công thức tính toán chuẩn mực tài chính, số liệu logic (2.0 điểm).
 - Có chú thích giải thích ý nghĩa kinh tế của từng con số (2.0 điểm).
- Tiêu chí 3: Phân tích nghiệp vụ sâu sắc và trích dẫn chuẩn (3.0 điểm).
 - Trích dẫn đúng quy định của Ngân hàng Nhà nước về giám sát thông tin (1.5 điểm).
 - Nhận định thị trường có chiều sâu chiến lược phát triển kinh doanh (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
