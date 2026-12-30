# Bài tập về nhà: Xây dựng AI Agent với Custom Skill 'data_cleaning' lọc sạch dữ liệu POS 100 cửa hàng WinMart+ TP.HCM

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S07_BTVN_M1_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 07 - Thực hành xây dựng Sales Data Analytics Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Tại khu vực TP. Hồ Chí Minh, chuỗi 100 cửa hàng WinMart+ phát sinh hàng chục nghìn giao dịch POS mỗi ngày. Dữ liệu thô thu thập được thường xuyên xuất hiện các bản ghi lỗi: giá trị đơn hàng âm do trả hàng, khuyết mã nhân viên thu ngân hoặc sai lệch mã cửa hàng.

## 3. Tình huống
Bạn hãy xây dựng một AI Agent trên Google Antigravity tích hợp Custom Skill `data_cleaning`. Agent có nhiệm vụ đọc tập dữ liệu giao dịch POS, tự động phát hiện và cách ly các dòng dữ liệu lỗi, làm sạch dữ liệu và xuất bản Báo cáo Dữ liệu Sạch kèm biên bản lọc ngoại lai.

## 4. Dữ liệu / Thông tin đầu vào
Tệp giao dịch POS mẫu `datasets/winmart_hcm_sales_sample.csv` và danh mục thông tin cửa hàng `datasets/winmart_hcm_stores.csv`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Đóng gói Custom Skill 'data_cleaning':** Khai báo tệp `SKILL.md` và hướng dẫn nghiệp vụ chuẩn (SOP) quy định các điều kiện lọc bỏ bản ghi lỗi.
- **Nhiệm vụ 2: Vận hành Agent thực thi làm sạch dữ liệu giao dịch POS:** Ra lệnh cho Agent nạp tệp dữ liệu POS, chạy quy trình làm sạch tự động và thống kê các loại lỗi phát hiện.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Báo cáo Dữ liệu Sạch:** Trích xuất bản báo cáo hoàn chỉnh do Agent tạo ra chứng minh tỷ lệ dữ liệu sạch đạt chuẩn sẵn sàng đưa vào phân tích.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Dữ liệu POS Đã Làm Sạch & Biên bản Lọc Ngoại lai (`pos_clean_audit_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt kết quả làm sạch: Tổng số giao dịch quét, số dòng dữ liệu chuẩn xác, tỷ lệ bản ghi sạch (%).
  2. Phân loại danh mục lỗi ngoại lai phát hiện (Giao dịch âm tiền, khuyết mã cửa hàng, sai lệch múi giờ).
  3. Bảng đối soát số liệu tổng giá trị đơn hàng trước và sau khi làm sạch.
  4. Xác nhận chất lượng: Đảm bảo tập dữ liệu sau làm sạch không còn bất kỳ giá trị ngoại lai nào.
- **Tệp cấu hình đính kèm:** 01 Thư mục Custom Skill `skills/data_cleaning/` chứa `SKILL.md` và hướng dẫn quy trình.
- **Dung lượng tệp kết quả:** 450 - 600 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Đóng gói Custom Skill 'data_cleaning' chuẩn mực trên Google Antigravity (3.5 điểm)
  - Cấu trúc thư mục Skill đúng quy chuẩn, tệp `SKILL.md` khai báo metadata đầy đủ (2.0 điểm).
  - Quy tắc lọc dữ liệu logic, bao quát được các lỗi phổ biến trong bán lẻ thực phẩm (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo do AI Agent xuất bản (4.0 điểm)
  - Báo cáo có đủ 4 phần cấu trúc chuẩn, trình bày mạch lạc và số liệu chính xác 100% (2.0 điểm).
  - Bảng phân loại lỗi chi tiết và bảng đối soát số liệu trước - sau làm sạch minh bạch (2.0 điểm).
- Tiêu chí 3: Tính chính xác và không phát sinh lỗi dữ liệu ảo (2.5 điểm)
  - Không bịa đặt số liệu, đối chiếu số liệu khớp hoàn toàn với tệp CSV gốc (1.5 điểm).
  - Định dạng Markdown sạch đẹp, đáp ứng hoàn hảo tiêu chuẩn nghiệp vụ (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
