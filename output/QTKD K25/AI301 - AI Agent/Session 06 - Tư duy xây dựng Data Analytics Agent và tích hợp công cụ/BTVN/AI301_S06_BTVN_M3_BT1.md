# Bài tập về nhà: Xây dựng AI Agent tự động làm sạch và kiểm chứng chéo số liệu bán hàng chuỗi WinMart

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S06_BTVN_M3_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 06 - Tư duy xây dựng Data Analytics Agent và tích hợp công cụ
- **Mức độ:** Mức 3: Vận dụng cao (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Trong thực tế vận hành chuỗi bán lẻ, dữ liệu đẩy về từ hệ thống POS các điểm bán có thể phát sinh lỗi ngoại lai như doanh thu bị âm, giá vốn lớn hơn giá bán, hoặc khuyết thiếu mã cửa hàng. Nếu nạp thẳng dữ liệu rác vào mô hình phân tích sẽ dẫn đến quyết định sai lầm.

## 3. Tình huống
Bạn được yêu cầu xây dựng một Data Cleaning & Reconciliation Agent trên Google Antigravity. Agent có nhiệm vụ tự động quét dữ liệu thô, loại bỏ các dòng lỗi, thực hiện đối soát chéo số học (Doanh thu thô - Giá vốn - Chi phí vận hành - Hao hụt = Lợi nhuận ròng), và xuất bản Báo cáo Kiểm chứng Chất lượng Dữ liệu.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu `datasets/winmart_weekly_sales.csv` và quy tắc kiểm chứng số học theo chuẩn kế toán quản trị WinCommerce.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập bộ lọc làm sạch dữ liệu và các điều kiện khẳng định (Assertions):** Khai báo quy tắc cho Agent: Loại bỏ bản ghi có giá trị âm bất hợp lý; kiểm tra điều kiện net_profit_vnd phải khớp với công thức kế toán.
- **Nhiệm vụ 2: Vận hành chu trình làm sạch tự động trên Google Antigravity:** Ra lệnh cho Agent quét toàn bộ tệp dữ liệu, cách ly các bản ghi bất thường và lập bảng đối soát chéo.
- **Nhiệm vụ 3: Yêu cầu Agent xuất bản Báo cáo Kiểm chứng Chất lượng Dữ liệu:** Tự động trích xuất kết quả thành tệp báo cáo chuyên sâu chỉ ra độ tin cậy của tập dữ liệu trước khi đưa vào phân tích kinh doanh.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Kiểm chứng Chất lượng Dữ liệu & Đối soát Doanh số (`data_cleaning_reconciliation_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Bảng tổng kết trạng thái dữ liệu (Tổng số dòng quét, số dòng hợp lệ 100%, số lỗi phát hiện).
  2. Bảng đối soát chéo số học: Doanh thu thô - Giá vốn - Chi phí - Hao hụt so với Lợi nhuận ròng công bố.
  3. Phân tích tác động tài chính của hao hụt hàng hóa đối với từng điểm bán.
  4. Khuyến nghị chuẩn hóa quy trình nhập liệu POS và cài đặt bẫy lỗi tự động tại nguồn.
- **Tệp cấu hình đính kèm:** 01 Tệp quy tắc làm sạch dữ liệu (`cleaning_rules_config.md`).
- **Dung lượng tệp kết quả:** 450 - 600 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết lập bộ lọc dữ liệu và lệnh khẳng định Assertions chặt chẽ (3.0 điểm)
  - Xác định đúng các trường dữ liệu bắt buộc và quy tắc kiểm tra tính toàn vẹn (1.5 điểm).
  - Thiết lập công thức đối soát chéo số học chuẩn xác từng đồng (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Kiểm chứng do AI Agent xuất bản (4.0 điểm)
  - Báo cáo trình bày đầy đủ 4 phần cấu trúc, số liệu đối soát chính xác tuyệt đối (2.0 điểm).
  - Bóc tách rõ ràng tỷ trọng hao hụt và tác động làm xói mòn lợi nhuận ròng (2.0 điểm).
- Tiêu chí 3: Giá trị của các giải pháp chuẩn hóa dữ liệu POS (3.0 điểm)
  - Khuyến nghị bẫy lỗi tại nguồn có tính khả thi cao trong môi trường bán lẻ thực tế (1.5 điểm).
  - Trình bày logic, không có lỗi diễn đạt, định dạng Markdown sạch đẹp (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
