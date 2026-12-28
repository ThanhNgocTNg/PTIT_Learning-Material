# Bài tập về nhà: Xây dựng Subagent 'Lead Scoring Agent' tự động chấm điểm BANT và xếp hạng ưu tiên cơ hội thầu B2B

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S08_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 08 - Tư duy Multi-Agent và tối ưu hệ thống AI Agent
- **Mức độ:** Mức 2: Vận dụng thực tế (VDT) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Không phải hồ sơ mời thầu nào cũng mang lại hiệu quả kinh tế cao; có những dự án ngân sách quá thấp hoặc rủi ro pháp lý phức tạp. Viettel Solutions áp dụng khung tiêu chuẩn BANT (Budget, Authority, Need, Timeline) để đánh giá tính khả thi và xếp hạng ưu tiên các cơ hội thầu.

## 3. Tình huống
Bạn hãy xây dựng Subagent `Lead Scoring Agent` trên Google Antigravity. Agent có nhiệm vụ tiếp nhận thông tin từ Research Agent, áp dụng ma trận chấm điểm BANT định lượng (thang 100 điểm), phát hiện các rủi ro tài chính và xuất bản Báo cáo Thẩm định Cơ hội Thầu.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu hồ sơ thầu `datasets/b2b_rfp_pipeline.csv` và ma trận tiêu chí chấm điểm BANT theo chuẩn Viettel Solutions.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập ma trận chấm điểm BANT định lượng cho Lead Scoring Agent:** Khai báo trọng số điểm: Ngân sách (Budget - 30 điểm), Thẩm quyền (Authority - 25 điểm), Nhu cầu cấp thiết (Need - 25 điểm), Tiến độ (Timeline - 20 điểm).
- **Nhiệm vụ 2: Vận hành Agent chấm điểm và phân loại các cơ hội thầu trong pipeline:** Ra lệnh cho Agent tính toán tổng điểm BANT cho từng dự án, phân loại thành 3 nhóm: Hot (>= 75 điểm), Warm (50 - 74 điểm), Cold (< 50 điểm).
- **Nhiệm vụ 3: Yêu cầu Lead Scoring Agent tự động xuất bản Báo cáo Thẩm định:** Trích xuất bản báo cáo phân loại cơ hội thầu hoàn chỉnh, chỉ rõ các dự án cần ưu tiên dồn nguồn lực.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Thẩm định Cơ hội Thầu & Xếp hạng Tiềm năng B2B (`b2b_opportunity_scoring_report.md`) do Lead Scoring Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tổng quan kết quả thẩm định: Số lượng hồ sơ đã đánh giá, tỷ lệ phân bổ theo 3 nhóm Hot/Warm/Cold.
  2. Bảng ma trận chấm điểm BANT chi tiết cho từng cơ hội thầu (Điểm thành phần B, A, N, T và Tổng điểm).
  3. Danh sách Top 3 cơ hội thầu chiến lược (Nhóm Hot) có khả năng chuyển đổi thành công cao nhất.
  4. Cảnh báo rủi ro hợp đồng: Danh mục các dự án có ngân sách không tương xứng hoặc tiến độ quá gấp rút.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình ma trận chấm điểm của Agent (`bant_scoring_matrix_config.md`).
- **Dung lượng tệp kết quả:** 400 - 550 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết lập ma trận chấm điểm BANT định lượng chính xác (3.0 điểm)
  - Cấu hình trọng số và công thức tính điểm BANT chuẩn xác, logic (1.5 điểm).
  - Phân định rõ ranh giới giữa 3 nhóm cơ hội Hot, Warm, Cold (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Thẩm định do Agent xuất bản (4.5 điểm)
  - Báo cáo có đủ 4 khối cấu trúc chuẩn, trình bày khoa học, chuyên nghiệp (2.5 điểm).
  - Số liệu điểm số BANT tính toán chính xác 100%, phản ánh đúng bản chất hồ sơ thầu (2.0 điểm).
- Tiêu chí 3: Giá trị của các nhận định rủi ro hợp đồng (2.5 điểm)
  - Cảnh báo rủi ro ngân sách và tiến độ sắc bén, giúp bảo vệ biên lợi nhuận của doanh nghiệp (1.5 điểm).
  - Định dạng Markdown chuẩn mực, ngôn từ quản trị kinh doanh chuẩn mực (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
