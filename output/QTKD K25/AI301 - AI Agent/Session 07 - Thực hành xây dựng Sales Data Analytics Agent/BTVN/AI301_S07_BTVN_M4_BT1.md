# Bài tập về nhà: Xây dựng AI Agent tích hợp cơ chế Kiểm chứng kép (Dual Verification) và đối chiếu chéo số liệu tài chính

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S07_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 07 - Thực hành xây dựng Sales Data Analytics Agent
- **Mức độ:** Mức 4: Vận dụng cao chuyên sâu (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Để báo cáo phân tích bán hàng có thể sử dụng chính thức trong các quyết định tái cơ cấu tài chính, Ban Kiểm toán Masan yêu cầu báo cáo do AI Agent xuất bản phải có cơ chế Kiểm chứng kép (Dual Verification): Mọi chỉ số tính toán phải được kiểm tra chéo độc lập bằng 2 cách tính khác nhau và sai lệch phải bằng 0.

## 3. Tình huống
Bạn hãy xây dựng một AI Agent trên Google Antigravity tích hợp cơ chế Dual Verification. Agent thực hiện tính GMV và Gross Margin bằng cách tổng hợp từ giao dịch đơn lẻ, sau đó đối chiếu chéo với số liệu tổng hợp theo danh mục hàng hóa; phát hiện mọi điểm chênh lệch và xuất bản Báo cáo Thẩm định Độ Tin cậy Số liệu.

## 4. Dữ liệu / Thông tin đầu vào
Tệp giao dịch bán lẻ `datasets/winmart_hcm_sales_sample.csv` và các công thức đối soát chéo độc lập.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập cơ chế Kiểm chứng kép (Dual Verification) cho Agent:** Định nghĩa quy trình đối soát song song: Tính GMV theo tổng đơn hàng vs Tính GMV theo tổng ngành hàng.
- **Nhiệm vụ 2: Vận hành Agent thực thi đối chiếu chéo tự động trên 100 cửa hàng:** Ra lệnh cho Agent quét toàn bộ dữ liệu, so sánh sai lệch giữa 2 phương pháp và giương cờ cảnh báo nếu có chênh lệch.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Báo cáo Thẩm định Độ Tin cậy:** Trích xuất bản báo cáo kiểm toán số liệu với biên bản đối soát chứng minh độ chính xác 100%.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Thẩm định Độ Tin cậy Số liệu & Đối soát Độc lập (`dual_verification_audit_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tổng quan phương pháp Kiểm chứng kép (Mô tả 2 nhánh tính toán độc lập của Agent).
  2. Bảng đối soát chéo số liệu GMV và Gross Margin giữa 2 phương thức tính trên toàn bộ 100 cửa hàng.
  3. Báo cáo mức độ sai lệch (Chứng minh sai lệch số học bằng 0 đồng sau khi làm sạch dữ liệu).
  4. Kết luận kiểm toán và Cam kết độ tin cậy: Xác nhận tập dữ liệu đạt chuẩn cấp quản trị.
- **Tệp cấu hình đính kèm:** 01 Tệp quy tắc kiểm chứng kép (`dual_verification_protocol.md`).
- **Dung lượng tệp kết quả:** 450 - 650 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết lập quy trình Kiểm chứng kép chặt chẽ và không kẽ hở (3.0 điểm)
  - Xác định đúng 2 phương pháp tính toán độc lập có khả năng kiểm tra chéo lẫn nhau (1.5 điểm).
  - Cấu hình bẫy lỗi tự động chặn đứng tình trạng làm tròn sai số học (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Thẩm định do AI Agent xuất bản (4.5 điểm)
  - Báo cáo trình bày đầy đủ 4 phần cấu trúc, minh chứng đối soát rõ ràng từng dòng dữ liệu (2.5 điểm).
  - Bảng số liệu đối soát chính xác 100%, không bịa đặt số liệu (2.0 điểm).
- Tiêu chí 3: Giá trị bảo đảm của chứng chỉ kiểm toán dữ liệu (2.5 điểm)
  - Kết luận kiểm toán có sức thuyết phục cao đối với Ban Lãnh đạo và Kiểm toán nội bộ (1.5 điểm).
  - Định dạng Markdown chuyên nghiệp, trình bày chuẩn mực tài chính (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
