# Bài tập về nhà: Xây dựng AI Agent kiểm toán an toàn dữ liệu và phân tích tỷ suất lợi nhuận gộp tại WinCommerce

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S06_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 06 - Tư duy xây dựng Data Analytics Agent và tích hợp công cụ
- **Mức độ:** Mức 2: Vận dụng thực tế (VDT) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Tại WinCommerce, dữ liệu tài chính và giá vốn hàng bán (COGS) là thông tin nội bộ nhạy cảm. Khi triển khai AI Agent hỗ trợ phân tích, Phòng Tài chính yêu cầu Agent chỉ được cấp quyền truy cập chỉ đọc (Read-only) và phải tự động phát hiện các điểm bán có tỷ lệ hao hụt hàng hóa vượt ngưỡng an toàn.

## 3. Tình huống
Bạn hãy cấu hình một AI Agent kiểm toán dữ liệu tài chính trên Google Antigravity với quyền chỉ đọc, nạp công thức tính tỷ suất lợi nhuận gộp (Gross Margin Rate) và tỷ lệ hao hụt hàng hóa (Shrinkage Rate), sau đó yêu cầu Agent xuất bản Báo cáo Kiểm toán Lợi nhuận và Cảnh báo Rủi ro.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu `datasets/winmart_weekly_sales.csv` và ngưỡng an toàn tài chính: Tỷ lệ hao hụt hàng hóa tối đa cho phép là 2.0% trên tổng doanh thu.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập cơ chế bảo mật và phân quyền chỉ đọc cho Agent:** Định nghĩa nguyên tắc bảo mật trong System Prompt: Agent chỉ đọc dữ liệu, tuyệt đối không ghi đè hoặc chỉnh sửa tệp gốc.
- **Nhiệm vụ 2: Tích hợp công thức tính toán tài chính và ngưỡng cảnh báo an toàn:** Cung cấp công thức tính Gross Margin Rate = (gross_sales - cogs) / gross_sales và quy tắc giương cờ cảnh báo khi shrinkage_loss vượt 2.0%.
- **Nhiệm vụ 3: Yêu cầu Agent thực thi kiểm toán và xuất bản báo cáo:** Chạy Agent trên toàn bộ 9 điểm bán mẫu trong tệp dữ liệu và trích xuất Báo cáo Kiểm toán Lợi nhuận hoàn chỉnh.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Kiểm toán Lợi nhuận & Biên An toàn Vận hành (`winmart_margin_audit_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt kiểm toán bảo mật (Xác nhận quyền chỉ đọc và phạm vi kiểm tra dữ liệu).
  2. Bảng so sánh tỷ suất lợi nhuận gộp giữa mô hình Siêu thị (Supermarket) và Cửa hàng tiện lợi (Convenience).
  3. Danh mục cảnh báo rủi ro: Danh sách các cửa hàng có tỷ lệ hao hụt vượt trần 2.0%.
  4. Đề xuất của Agent: 03 khuyến nghị kiểm soát thất thoát hàng tươi sống và tối ưu chi phí vận hành.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình an toàn của Agent (`security_guardrails_config.md`).
- **Dung lượng tệp kết quả:** 400 - 550 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết lập cơ chế an toàn và phân quyền chỉ đọc nghiêm ngặt (3.0 điểm)
  - Cấu hình Agent thể hiện rõ nguyên tắc bảo vệ dữ liệu gốc và phân quyền chỉ đọc (1.5 điểm).
  - Đặc tả đầy đủ công thức tính toán và ngưỡng cảnh báo an toàn tài chính (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Kiểm toán do AI Agent xuất bản (4.5 điểm)
  - Báo cáo có đủ 4 phần cấu trúc chuẩn, chỉ rõ sự khác biệt giữa 2 mô hình bán lẻ (2.5 điểm).
  - Xác định chính xác các cửa hàng vi phạm ngưỡng hao hụt 2.0% mà không bỏ sót (2.0 điểm).
- Tiêu chí 3: Giá trị thực tiễn của đề xuất kiểm soát hao hụt (2.5 điểm)
  - Đề xuất có tính khả thi cao đối với ngành bán lẻ thực phẩm và hàng tiêu dùng nhanh (1.5 điểm).
  - Trình bày báo cáo rõ ràng, văn phong mạch lạc và chuyên nghiệp (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
