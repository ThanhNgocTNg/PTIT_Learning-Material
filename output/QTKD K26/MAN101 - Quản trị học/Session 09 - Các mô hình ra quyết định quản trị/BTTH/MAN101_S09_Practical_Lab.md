# Bài thực hành: Các mô hình ra quyết định quản trị

## THỰC HÀNH TẠI LỚP: THẨM ĐỊNH THÔNG TIN, MA TRẬN QUYẾT ĐỊNH CÓ TRỌNG SỐ & PHÂN TÍCH TÀI CHÍNH ĐẦU TƯ Học phần: **MAN101 - Quản trị học** | Session 09: **Các mô hình ra quyết định quản trị** | Thời lượng thực hành: **60 phút** | Hình thức: Làm việc nhóm 3-4 sinh viên hoặc cá nhân độc lập (Bài thực hành trên lớp mức độ Giỏi - Tổng hợp).

---

## 1. Mục tiêu và đầu ra thực hành - **Mục tiêu năng lực (CLO2 & CLO3):** Vận dụng 5 yêu cầu chất lượng thông tin để sàng lọc dữ liệu đầu vào; thực thi tuần tự Quy trình ra quyết định 5 bước chuẩn mực; xây dựng Ma trận Quyết định Đa tiêu chí có trọng số và tính toán định lượng các chỉ số tài chính (Dòng tiền ròng CF, Thời gian hoàn vốn PBP, Giá trị hiện giá thuần NPV); đối sánh sự khác biệt khi ra quyết định theo Mô hình Duy lý hoàn hảo và Mô hình Thỏa mãn (Satisficing).

- **Đầu vào (Input):** Hồ sơ dự án chuyển đổi số chuỗi bán lẻ, dữ liệu chi phí thất thoát và 3 phương án đầu tư của Chuỗi Siêu thị Thông minh SmartMart.

- **Sản phẩm đầu ra bắt buộc (Output):** 1. Bảng thẩm định chất lượng nguồn thông tin quản trị đầu vào phục vụ dự án.

2. Bảng phân rã bài toán kinh doanh theo đúng Quy trình 5 bước ra quyết định.

3. Bảng Ma trận Quyết định Đa tiêu chí có trọng số chấm điểm đối chiếu 3 phương án công nghệ.

4. Bảng tính toán định lượng dòng tiền, thời gian hoàn vốn PBP, chỉ số NPV và lập luận bảo vệ quyết định cuối cùng.

---

## 2. Bối cảnh và dữ liệu tình huống thực hành Chuỗi Siêu thị Bán lẻ Thông minh SmartMart hiện đang vận hành **150 siêu thị** tiện ích tại các đô thị lớn trên toàn quốc với doanh thu hợp nhất đạt **3.200 tỷ VNĐ/năm**. Tuy nhiên, báo cáo kết quả kinh doanh năm vừa qua cho thấy hai điểm nghẽn nghiêm trọng đe dọa sự sống còn của doanh nghiệp: 1. **Tỷ lệ thất thoát hàng hóa tăng cao:** Do tình trạng mất cắp tại quầy và nhầm lẫn tồn kho trong khâu kiểm đếm thủ công, tỷ lệ thất thoát hàng hóa chạm mức **3.2% doanh thu** (tương đương tổn thất **102.4 tỷ VNĐ/năm**). 2. **Chi phí nhân sự thu ngân cồng kềnh:** Đội ngũ 900 nhân viên thu ngân toàn chuỗi tiêu tốn quỹ lương và phụ cấp vận hành lên tới **108 tỷ VNĐ/năm** (chiếm 18% tổng chi phí vận hành), trong khi giờ cao điểm khách hàng vẫn phải xếp hàng chờ đợi từ 15-20 phút để thanh toán, khiến chỉ số hài lòng khách hàng CSAT sụt giảm xuống còn 68%. Hội đồng Quản trị phê duyệt chủ trương triển khai đề án chuyển đổi số công nghệ thanh toán và quản lý kho với ngân sách đầu tư tối đa là **250 tỷ VNĐ**. Ban Giám đốc xem xét 3 phương án chiến lược:

- **Phương án 1 (Nâng cấp Truyền thống):** Lắp đặt hệ thống máy tính tiền POS quét mã vạch 2D đời mới và tăng gấp đôi camera an ninh có nhân viên giám sát.
- Vốn đầu tư ban đầu: `= 80 tỷ VNĐ`.
- Tỷ lệ thất thoát hàng hóa giảm nhẹ từ 3.2% xuống còn `2.4% doanh thu` (tiết kiệm được 25.6 tỷ VNĐ/năm).
- Giữ nguyên 900 nhân sự thu ngân (chi phí nhân sự không giảm).
- Dòng tiền ròng tạo thêm mỗi năm: `CF1 = 25.6 tỷ VNĐ/năm`.

- **Phương án 2 (Đột phá Công nghệ Tự động hóa Toàn diện AI & RFID):** Chuyển đổi toàn diện sang mô hình Siêu thị Tự động hóa Smart-Store (tương tự Amazon Go), gắn thẻ chíp RFID thông minh trên từng món hàng và triển khai hệ thống nhận diện AI Computer Vision cho phép khách hàng tự lấy đồ đi qua cổng tự động thanh toán không tiền mặt.
- Vốn đầu tư ban đầu: `= 240 tỷ VNĐ`.
- Tỷ lệ thất thoát hàng hóa triệt tiêu xuống dưới `0.4% doanh thu` (giảm thất thoát 2.8% doanh thu, tiết kiệm được `3.200 tỷ * 2.8% = 89.6 tỷ VNĐ/năm`).
- Cắt giảm 70% nhân viên thu ngân (cắt giảm 630 người, tiết kiệm `630 người * 10 triệu/tháng * 12 tháng = 75.6 tỷ VNĐ/năm`).
- Chi phí bảo trì phần mềm và bản quyền AI hàng năm: `= 35.2 tỷ VNĐ/năm`.
- Dòng tiền ròng tạo thêm mỗi năm: `CF2 = 89.6 tỷ + 75.6 tỷ - 35.2 tỷ = 130 tỷ VNĐ/năm`.

- **Phương án 3 (Hỗn hợp Bán tự động Self-Checkout Kiosk):** Lắp đặt 4-6 Kiosk tự thanh toán Self-Checkout kết hợp cổng từ an ninh tại 80 siêu thị lớn nhất; giữ lại 2 quầy thu ngân truyền thống cho người cao tuổi.
- Vốn đầu tư ban đầu: `= 140 tỷ VNĐ`.
- Tỷ lệ thất thoát hàng hóa giảm xuống `1.6% doanh thu` (tiết kiệm `3.200 tỷ * 1.6% = 51.2 tỷ VNĐ/năm`).
- Cắt giảm 40% nhân viên thu ngân (tiết kiệm `108 tỷ * 40% = 43.2 tỷ VNĐ/năm`).
- Chi phí vận hành phần mềm hàng năm: `= 14.4 tỷ VNĐ/năm`.
- Dòng tiền ròng tạo thêm mỗi năm: `CF3 = 51.2 tỷ + 43.2 tỷ - 14.4 tỷ = 80 tỷ VNĐ/năm`. Với vai trò Giám đốc Quản trị Chiến lược, bạn được giao chủ trì việc vận dụng các mô hình khoa học ra quyết định để tư vấn phương án tối ưu cho Hội đồng Quản trị.

---

## 3. Nhiệm vụ thực hành (4 task bắt buộc)

### Task 1 (Mức độ Nhớ & Hiểu - 2.5 Điểm): Thẩm định Thông tin Quản trị Đầu vào Phân tích và thẩm định chất lượng nguồn dữ liệu đầu vào của dự án SmartMart:

1. Đánh giá tính thỏa mãn của bộ dữ liệu tình huống dựa trên 5 yêu cầu chất lượng của thông tin quản trị:
- Tính kịp thời (Timeliness).
- Tính chính xác (Accuracy).
- Tính đầy đủ (Completeness).
- Tính phù hợp (Relevance).
- Tính hiệu quả kinh tế (Cost-Effectiveness).

2. Chỉ ra 2 thông tin còn thiếu sót (Data Gaps) mà bạn cần thu thập bổ sung trước khi trình phương án lên Hội đồng Quản trị (ví dụ: phản ứng tâm lý của khách hàng lớn tuổi khi dùng Kiosk tự thanh toán; tỷ lệ lỗi đọc thẻ RFID trong môi trường chất lỏng và kim loại).

### Task 2 (Mức độ Phân tích & So sánh - 2.5 Điểm): Vận dụng Quy trình Ra quyết định 5 Bước Phân rã toàn bộ bài toán của SmartMart qua 5 bước của quy trình ra quyết định chuẩn mực:
- Bước 1 (Xác định vấn đề): Định lượng khoảng cách giữa hiện trạng (chi phí thất thoát 102.4 tỷ, lương thu ngân 108 tỷ) và mục tiêu tái cấu trúc.
- Bước 2 (Phương án): Tóm lược cấu trúc 3 phương án (Nâng cấp truyền thống, Đột phá AI/RFID, Hỗn hợp Self-Checkout).
- Bước 3 (Tiêu chuẩn): Thiết lập 4 tiêu chí đánh giá cốt lõi kèm trọng số:
- Hiệu quả tài chính và khả năng hoàn vốn (Trọng số 35%).
- Mức độ cải thiện trải nghiệm khách hàng và giải tỏa ùn tắc (Trọng số 25%).
- Tính ổn định và khả năng làm chủ công nghệ (Trọng số 20%).
- Mức độ rủi ro chuyển đổi và an ninh dữ liệu (Trọng số 20%).
- Bước 4 (Đánh giá): Đánh giá ưu và nhược điểm nổi bật của từng phương án theo 4 tiêu chí.
- Bước 5 (Lựa chọn & Thực thi): Khuyến nghị phương án và thiết lập 3 mốc kiểm soát tiến độ.

### Task 3 (Mức độ Vận dụng & Ra quyết định - 2.5 Điểm): Thiết lập Ma trận Quyết định Có Trọng số Xây dựng bảng tính Ma trận Quyết định Đa tiêu chí:

1. Cho điểm đánh giá từng phương án theo thang điểm từ 1 đến 10 cho 4 tiêu chí trên:
- Tiêu chí 1: Hiệu quả tài chính (Trọng số 35%).
- Tiêu chí 2: Trải nghiệm khách hàng (Trọng số 25%).
- Tiêu chí 3: Tính ổn định công nghệ (Trọng số 20%).
- Tiêu chí 4: An toàn rủi ro chuyển đổi (Trọng số 20%).

2. Áp dụng công thức tính điểm tổng hợp có trọng số: `Điểm tổng = SUM(Điểm_i * Trọng_số_i)`. Xác định phương án đạt điểm cao nhất và giải thích ý nghĩa kết quả.

### Task 4 (Mức độ Đo lường & Thẩm định Tài chính - 2.5 Điểm): Tính toán Định lượng PBP, NPV & So sánh Mô hình Sử dụng dữ liệu tài chính của 3 phương án để thực hiện thẩm định định lượng:

1. Tính Thời gian hoàn vốn giản đơn (Payback Period - PBP):
- Công thức: `PBP = Vốn đầu tư ban đầu / Dòng tiền ròng hàng năm (CF)`.
- Tính PBP cho Phương án 1, Phương án 2 và Phương án 3 (làm tròn 1 chữ số thập phân).

2. Tính Giá trị Hiện giá Thuần (Net Present Value - NPV) của dự án trong vòng đời 3 năm với tỷ suất chiết khấu kỳ vọng `r = 10%/năm`:
- Công thức: `NPV = [CF_1 / (1+r)^1] + [CF_2 / (1+r)^2] + [CF_3 / (1+r)^3] - Vốn đầu tư ban đầu`.
- Giả định dòng tiền ròng CF đều đặn trong cả 3 năm. Hãy tính NPV cho Phương án 2 và Phương án 3.

3. So sánh quyết định lựa chọn theo hai mô hình:
- Nếu áp dụng **Mô hình Duy lý hoàn hảo (Maximizing)**, nhà quản trị sẽ chọn phương án nào? Vì sao? - Nếu áp dụng **Mô hình Hợp lý Giới hạn (Satisficing)** của Herbert Simon, nhà quản trị có thể sẽ chọn phương án nào để cân bằng giữa chi phí, rủi ro công nghệ và tiến độ vận hành? ---