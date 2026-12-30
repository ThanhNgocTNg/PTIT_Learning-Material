# Bài tập về nhà: Xây dựng AI Agent với Custom Skill 'insight_generation' chẩn đoán nguyên nhân sụt giảm doanh số

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S07_BTVN_M3_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 07 - Thực hành xây dựng Sales Data Analytics Agent
- **Mức độ:** Mức 3: Vận dụng cao (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Qua số liệu tính toán KPI, Giám đốc Vận hành nhận thấy có 10 cửa hàng WinMart+ tại khu vực TP.HCM liên tục đạt doanh thu/m2 sàn thấp hơn 40% so với mức trung bình của chuỗi. Cần một công cụ AI tự động đào sâu tìm hiểu nguyên nhân cốt lõi.

## 3. Tình huống
Bạn hãy xây dựng một AI Agent trên Google Antigravity tích hợp Custom Skill `insight_generation`. Agent có nhiệm vụ bóc tách dữ liệu của nhóm 10 cửa hàng kém hiệu quả, phân tích tương quan giữa diện tích cửa hàng, lượng giao dịch trong ngày và danh mục hàng hóa, sau đó xuất bản Bản Chẩn đoán Điểm nghẽn Kinh doanh.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu KPI đã tính toán và tệp đặc tính cửa hàng `datasets/winmart_hcm_stores.csv`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập Custom Skill 'insight_generation' với khung phân tích 5 Tại sao (5 Whys):** Khai báo quy trình phân tích nguyên nhân gốc rễ, đối chiếu chéo các chiều thông tin: vị trí mặt tiền, lưu lượng khách và cơ cấu giỏ hàng.
- **Nhiệm vụ 2: Vận hành Agent bóc tách tri thức từ nhóm cửa hàng kém hiệu quả:** Ra lệnh cho Agent truy vấn sâu vào 10 cửa hàng đội sổ, so sánh với nhóm 10 cửa hàng dẫn đầu để tìm ra khoảng cách năng lực.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Bản Chẩn đoán Điểm nghẽn:** Trích xuất bản báo cáo chuyên sâu chỉ ra 3 nguyên nhân cốt lõi và đề xuất giải pháp can thiệp cho từng nhóm cửa hàng.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Bản Phân tích Tri thức & Chẩn đoán Điểm nghẽn Kinh doanh (`sales_bottleneck_diagnosis_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt chẩn đoán: Tỷ trọng thất thoát doanh thu từ nhóm 10 cửa hàng hoạt động dưới tiềm năng.
  2. Bảng đối chiếu đa chiều giữa Top 10 cửa hàng xuất sắc và Top 10 cửa hàng đội sổ (Diện tích, AOV, Lượng khách/giờ).
  3. Bóc tách 3 nguyên nhân gốc rễ: 1. Mặt bằng khuất tầm nhìn, 2. Thiếu hụt nhóm hàng thực phẩm tươi sống thu hút khách, 3. Tỷ lệ quay lại của khách hàng thấp.
  4. Đề xuất can thiệp cụ thể: Lộ trình 30 ngày cải tổ danh mục hàng hóa và chương trình kích cầu cục bộ.
- **Tệp cấu hình đính kèm:** 01 Thư mục Custom Skill `skills/insight_generation/`.
- **Dung lượng tệp kết quả:** 450 - 600 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Đóng gói Custom Skill 'insight_generation' logic và khoa học (3.0 điểm)
  - Áp dụng phương pháp phân tích nguyên nhân gốc rễ có căn cứ số liệu rõ ràng (1.5 điểm).
  - Khai báo quy trình phân tích đa chiều logic trong tệp `SKILL.md` (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Chẩn đoán do AI Agent xuất bản (4.5 điểm)
  - Báo cáo có đủ 4 phần cấu trúc, phân tích sắc bén, chỉ đúng 'bệnh' của các cửa hàng yếu kém (2.5 điểm).
  - Số liệu đối chiếu đa biến chuẩn xác 100%, không suy diễn cảm tính (2.0 điểm).
- Tiêu chí 3: Giá trị thực tiễn của đề xuất cải tổ mạng lưới (2.5 điểm)
  - Lộ trình can thiệp 30 ngày có tính khả thi cao đối với quản lý vùng bán lẻ (1.5 điểm).
  - Định dạng Markdown chuyên nghiệp, văn phong quản trị rõ ràng (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
