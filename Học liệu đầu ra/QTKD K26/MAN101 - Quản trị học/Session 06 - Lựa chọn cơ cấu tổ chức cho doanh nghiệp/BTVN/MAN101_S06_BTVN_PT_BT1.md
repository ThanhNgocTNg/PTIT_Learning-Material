# Bài tập về nhà: Vận dụng ma trận quyết định có trọng số so sánh 3 phương án cơ cấu tại MediCare Pharma

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S06_L01_BTVN_VDNC_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 06 - Lựa chọn cơ cấu tổ chức cho doanh nghiệp

- **Lesson:** Lesson 1: Thực hành thiết kế và lựa chọn cơ cấu tổ chức

- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC) - Khá

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Hội đồng Quản trị MediCare Pharma yêu cầu Tổ chuyên trách tái cấu trúc xây dựng Ma trận Quyết định Đa tiêu chí có trọng số (Weighted Decision Matrix) để chấm điểm và lựa chọn phương án tối ưu giữa 3 mô hình cơ cấu tổ chức đề xuất.

## 3. Tình huống

Trong vai trò Trưởng nhóm Phân tích Chiến lược, bạn cần xây dựng ma trận đánh giá, phân bổ trọng số cho 5 tiêu chí và tính toán tổng điểm có trọng số của 3 phương án: (1) Cơ cấu Chức năng tinh chỉnh, (2) Cơ cấu Khối sản phẩm tự chủ hoàn toàn, và (3) Cơ cấu Hỗn hợp SBU kết hợp Dịch vụ Chia sẻ.

## 4. Dữ liệu / Thông tin đầu vào

Bảng tiêu chí đánh giá và điểm số chuyên gia chấm cho 3 phương án (thang điểm 1 - 10):

| Tiêu chí đánh giá cốt lõi | Trọng số (W_i) | Phương án 1: Chức năng tinh chỉnh | Phương án 2: SBU Tự chủ hoàn toàn | Phương án 3: Hỗn hợp có Shared Services |
| --- | --- | --- | --- | --- |
| **TC1: Tốc độ thích ứng thị trường** | 0.25 (25%) | 4.0 | 9.0 | 8.0 |
| **TC2: Tối ưu hóa chi phí vận hành** | 0.25 (25%) | 8.0 | 4.0 | 7.5 |
| **TC3: Mức độ tập trung khách hàng** | 0.20 (20%) | 5.0 | 9.0 | 8.5 |
| **TC4: Tính khả thi khi triển khai** | 0.15 (15%) | 8.0 | 5.0 | 7.0 |
| **TC5: Năng lực kiểm soát rủi ro y tế** | 0.15 (15%) | 9.0 | 6.0 | 8.5 |
| **TỔNG CỘNG** | **1.00 (100%)** | **?** | **?** | **?** |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

### Nhiệm vụ 1: Tính toán tổng điểm có trọng số cho 3 phương án

Sử dụng công thức tính tổng điểm có trọng số: Tổng điểm = SUM(Điểm_i * Trọng_số_i). Tính toán chi tiết điểm số cho từng phương án theo từng tiêu chí và tổng điểm cuối cùng.

### Nhiệm vụ 2: Phân tích so sánh kết quả định lượng

Đối chiếu kết quả tổng điểm của 3 phương án; phân tích vì sao Phương án 3 lại đạt điểm số cân bằng cao nhất, giải quyết được cả bài toán chi phí và bài toán tốc độ.

### Nhiệm vụ 3: Phân tích độ nhạy (Sensitivity Analysis)

Nếu Hội đồng Quản trị thay đổi mức độ ưu tiên: Tăng trọng số của "Tối ưu hóa chi phí vận hành" lên 0.40 và giảm trọng số của "Tốc độ thích ứng thị trường" xuống 0.10, thứ hạng của 3 phương án sẽ thay đổi như thế nào? Tính toán lại điểm số tương ứng.

### Nhiệm vụ 4: Kết luận và khuyến nghị hành động

Đưa ra kết luận bảo vệ phương án lựa chọn tối ưu gửi Chủ tịch Hội đồng Quản trị kèm theo 03 điều kiện tiên quyết để triển khai thành công.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích ma trận quyết định (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bảng ma trận tính điểm chi tiết cho 3 phương án.

- Phân tích đối chiếu ưu thế vượt trội của phương án chiến thắng.

- Bảng tính toán kiểm tra độ nhạy khi thay đổi trọng số.

- Kết luận và khuyến nghị điều hành gửi HĐQT.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Tính toán chính xác tổng điểm có trọng số (30% - 3.0 điểm)**

Phương án 1: = 4*0.25 + 8*0.25 + 5*0.20 + 8*0.15 + 9*0.15 = 1.0 + 2.0 + 1.0 + 1.2 + 1.35 = 6.55 điểm (1.0 điểm).

- Phương án 2: = 9*0.25 + 4*0.25 + 9*0.20 + 5*0.15 + 6*0.15 = 2.25 + 1.0 + 1.8 + 0.75 + 0.9 = 6.70 điểm (1.0 điểm).

- Phương án 3: = 8*0.25 + 7.5*0.25 + 8.5*0.20 + 7*0.15 + 8.5*0.15 = 2.0 + 1.875 + 1.7 + 1.05 + 1.275 = 7.90 điểm (1.0 điểm).

- **Tiêu chí 2: Phân tích lập luận lựa chọn phương án tối ưu (25% - 2.5 điểm)**

Lý giải thuyết phục vì sao PA3 vượt trội (+1.20 điểm so với PA2 và +1.35 điểm so với PA1) (2.5 điểm).

- **Tiêu chí 3: Phân tích độ nhạy chuẩn xác (25% - 2.5 điểm)**

Tính toán đúng điểm số mới khi thay đổi trọng số và rút ra kết luận về tính bền vững của mô hình (2.5 điểm).

- **Tiêu chí 4: Khuyến nghị điều hành và tính khả thi (20% - 2.0 điểm)**

Đưa ra 3 điều kiện tiên quyết mang tính thực tiễn cao (2.0 điểm).