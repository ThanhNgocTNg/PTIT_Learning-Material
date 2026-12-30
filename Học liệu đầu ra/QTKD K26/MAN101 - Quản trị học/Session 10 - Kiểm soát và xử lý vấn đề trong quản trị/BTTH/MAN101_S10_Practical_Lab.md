# Bài thực hành: Kiểm soát và xử lý vấn đề trong quản trị

## THỰC HÀNH TẠI LỚP: THIẾT LẬP HÀNG RÀO KIỂM SOÁT 3 LỚP, QUY TRÌNH 4 BƯỚC & ĐO LƯỜNG CHI PHÍ CHẤT LƯỢNG (COQ) Học phần: **MAN101 - Quản trị học** | Session 10: **Kiểm soát và xử lý vấn đề trong quản trị** | Thời lượng thực hành: **60 phút** | Hình thức: Làm việc nhóm 3-4 sinh viên hoặc cá nhân độc lập (Bài thực hành trên lớp mức độ Giỏi - Tổng hợp).

---

## 1. Mục tiêu và đầu ra thực hành - **Mục tiêu năng lực (CLO3 & CLO5):** Vận dụng 6 yêu cầu chuẩn mực để thiết kế hệ thống 3 hàng rào kiểm soát (Lường trước, Đồng thời, Phản hồi); áp dụng quy trình kiểm soát 4 bước và công cụ Biểu đồ Xương cá (Ishikawa) để chẩn đoán nguyên nhân gốc rễ của khủng hoảng chất lượng; phân định rạch ròi giữa hành động sửa chữa tức thời và sửa chữa cơ bản; tính toán định lượng mô hình Chi phí Chất lượng (Cost of Quality - COQ) và bảo vệ phương án cải tổ hệ thống kiểm soát trước ban lãnh đạo.

- **Đầu vào (Input):** Hồ sơ khủng hoảng tỷ lệ lỗi pin xe máy điện, dữ liệu chi phí bảo hành và hiện trạng quy trình sản xuất của Nhà máy Xe điện Thông minh E-Motion.

- **Sản phẩm đầu ra bắt buộc (Output):** 1. Bảng thiết kế 3 hàng rào kiểm soát và xác định 3 Điểm kiểm soát trọng yếu (CCPs) trên dây chuyền sản xuất pack pin.

2. Sơ đồ Biểu đồ Xương cá (Ishikawa 5M) và chuỗi phân tích 5 Whys chẩn đoán nguyên nhân gốc rễ của tỷ lệ lỗi pin.

3. Kế hoạch Hành động Quản trị phân định giữa giải pháp sửa chữa tức thời (chữa cháy) và sửa chữa cơ bản tận gốc.

4. Bảng tính toán định lượng 4 thành phần Chi phí Chất lượng (COQ), số tiền ngân sách tiết kiệm ròng và tỷ suất hoàn vốn đầu tư (ROI).

---

## 2. Bối cảnh và dữ liệu tình huống thực hành Nhà máy Xe điện Thông minh E-Motion là đơn vị sản xuất xe máy điện hàng đầu với công suất thiết kế **120.000 xe/năm**, doanh thu đạt **2.400 tỷ VNĐ/năm**. Dây chuyền sản xuất và đóng gói khối Pin Lithium-ion (Battery Pack) – trái tim của chiếc xe – là công đoạn phức tạp và có yêu cầu kiểm soát an toàn nghiêm ngặt nhất. Tuy nhiên, trong 6 tháng vừa qua, nhà máy rơi vào cuộc khủng hoảng chất lượng nghiêm trọng chưa từng có:

- **Tỷ lệ lỗi pack pin tăng vọt:** Từ mức tiêu chuẩn cho phép là **dưới 0.5%**, tỷ lệ lỗi thực tế đã tăng vọt lên mức báo động **4.8%** (tương đương **5.760 pack pin lỗi/năm**). Các hiện tượng nguy hiểm xuất hiện trên xe khách hàng bao gồm: Pin tụt áp đột ngột, mạch điện tử quá nhiệt và nguy cơ cháy nổ cục bộ.

- **Chi phí khắc phục sự cố đắt đỏ:** Doanh nghiệp phải thực hiện chiến dịch triệu hồi bảo hành thay thế pin tại hệ thống đại lý toàn quốc với chi phí tiêu tốn lên tới **45 tỷ VNĐ/năm** (chi phí sai hỏng bên ngoài). Thêm vào đó, chi phí tiêu hủy và tháo dỡ các khối pin phế phẩm tại xưởng ngốn thêm **15 tỷ VNĐ/năm** (chi phí sai hỏng nội bộ). Tổng thiệt hại tài chính do sai hỏng lên tới **60 tỷ VNĐ/năm**.

- **Nguy cơ mất thị trường xuất khẩu:** Đối tác phân phối tại Châu Âu gửi tối hậu thư cảnh báo sẽ hủy bỏ hợp đồng bao tiêu 15.000 xe trị giá 450 tỷ VNĐ nếu E-Motion không đưa tỷ lệ lỗi về dưới mức 0.5% trong vòng 90 ngày tới. **Báo cáo điều tra sơ bộ của Ban Thanh tra Kỹ thuật:** 1. *Ở khâu Kiểm soát Lường trước (Đầu vào):* Nhà cung ứng cell pin tự ý thay đổi nhà máy sản xuất cực âm mà không gửi văn bản báo trước. Nhân viên kiểm tra đầu vào (IQC) chỉ đo điện áp tĩnh ngẫu nhiên mà không kiểm tra thành phần hóa học, để lọt hơn 200.000 cell pin kém phẩm chất vào kho. 2. *Ở khâu Kiểm soát Đồng thời (Quá trình):* Để đạt chỉ tiêu sản lượng ca được giao (chạy theo tiến độ), công nhân tổ hàn siêu âm các cell pin đã tự ý tăng nhiệt độ mối hàn và giảm thời gian giữ ép mối hàn từ 3 giây xuống 1.5 giây, khiến mối nối bị giòn và dễ gãy khi xe rung lắc. Tổ trưởng ca biết nhưng cố tình làm ngơ. 3. *Ở khâu Kiểm soát Phản hồi (Đầu ra):* Bộ phận QA/QC chỉ lấy mẫu ngẫu nhiên 2% sản phẩm hoàn thiện để chạy thử trên băng chuyền; bỏ qua hoàn toàn công đoạn thử nghiệm ngâm nước kiểm tra độ kín khí (IP67) vì thiếu thiết bị chuyên dụng. Tổng Giám đốc bổ nhiệm bạn làm Giám đốc Kiểm soát & Đảm bảo Chất lượng Toàn diện (Chief Quality Officer) nhằm tái thiết lập lại toàn bộ hệ thống kiểm soát cho nhà máy.

---

## 3. Nhiệm vụ thực hành (4 task bắt buộc)

### Task 1 (Mức độ Nhớ & Hiểu - 2.5 Điểm): Thiết lập 3 Hàng rào Kiểm soát & Xác định Điểm Trọng yếu (CCPs) Vận dụng lý thuyết kiểm soát theo tiến trình thời gian và nguyên tắc kiểm soát điểm trọng yếu:

1. Thiết lập bảng phân bổ 3 lớp hàng rào kiểm soát cho dây chuyền sản xuất pack pin:
- Lớp 1 - Kiểm soát Lường trước (Đầu vào): Tiêu chuẩn kiểm định cell pin nhập khẩu và chứng chỉ nhà cung cấp.
- Lớp 2 - Kiểm soát Đồng thời (Quá trình): Tiêu chuẩn kỹ thuật mối hàn siêu âm và thông số lực siết ốc vỏ pin.
- Lớp 3 - Kiểm soát Phản hồi (Đầu ra): Tiêu chuẩn kiểm tra độ kín nước IP67 và thử nghiệm chu kỳ phóng - nạp 100%.

2. Xác định 2 Điểm kiểm soát trọng yếu (Critical Control Points - CCPs) bắt buộc phải gắn cảm biến tự động hóa hoặc quy định hai người kiểm tra chéo (Double-check) độc lập.

### Task 2 (Mức độ Phân tích & So sánh - 2.5 Điểm): Vận dụng Quy trình 4 Bước & Biểu đồ Xương cá (5M) Thực thi tuần tự quy trình kiểm soát để chẩn đoán nguyên nhân gốc rễ:

1. Trình bày bảng đối chiếu Bước 1 (Tiêu chuẩn tỷ lệ lỗi 0.5%), Bước 2 (Đo lường thực tế 4.8%) và Bước 3 (Mức độ sai lệch `Variance = +4.3% vượt xa vùng dung sai ±0.1%`).

2. Xây dựng Biểu đồ Xương cá Ishikawa phân tích nguyên nhân gốc rễ theo mô hình 5M:
- Man (Con người): Công nhân làm ẩu, tổ trưởng chạy theo sản lượng ca, thiếu đào tạo.
- Machine (Máy móc thiết bị): Máy hàn siêu âm cài đặt sai thông số, thiếu máy kiểm tra rò rỉ khí tự động.
- Material (Nguyên vật liệu): Cell pin bị nhà cung ứng thay đổi vật liệu cực âm mà không kiểm soát.
- Method (Quy trình phương pháp): Bỏ qua quy trình SOP, thiếu nhật ký tháo lắp, bỏ qua thử nghiệm IP67.
- Measurement (Đo lường kiểm tra): Chỉ đo mẫu 2% ngẫu nhiên, dụng cụ đo thiếu kiểm định chuẩn.

3. Áp dụng kỹ thuật "5 Câu hỏi Vì sao" (5 Whys) truy tìm nguyên nhân cốt tử vì sao công nhân lại rút ngắn thời gian ép mối hàn từ 3 giây xuống 1.5 giây.

### Task 3 (Mức độ Vận dụng & Ra quyết định - 2.5 Điểm): Cây Quyết định Hành động Quản trị & Phương án Xử lý Dựa trên Cây Quyết định Hành động Quản trị (Bước 4 của quy trình kiểm soát):

1. Đưa ra phán quyết dứt khoát: Vì sao trong trường hợp này bắt buộc phải chọn "Kịch bản B: Hành động Sửa chữa" mà tuyệt đối KHÔNG được chọn "Kịch bản C: Điều chỉnh tiêu chuẩn" (nâng tỷ lệ lỗi cho phép lên 4.8%)? 2. Xây dựng kế hoạch hành động cụ thể gồm 2 cấp độ:
- Cấp độ 1 - Sửa chữa tức thời (Immediate Action): Phương án cách ly, thu hồi và kiểm tra toàn bộ 10.000 pack pin đang nằm tại kho trung chuyển và các đại lý trong vòng 72 giờ.
- Cấp độ 2 - Sửa chữa cơ bản tận gốc (Basic Corrective Action): 3 giải pháp cải tiến hệ thống (công nghệ Poka-Yoke khóa máy hàn nếu chưa đủ 3 giây, cơ chế phạt nặng nhà cung cấp cell pin, và tái cấu trúc KPI của xưởng sản xuất gắn liền với chất lượng thay vì chỉ chạy theo sản lượng).

### Task 4 (Mức độ Đo lường & Đánh giá Tác động - 2.5 Điểm): Tính toán Định lượng Chi phí Chất lượng (COQ) & Tỷ suất ROI Sử dụng mô hình Chi phí Chất lượng (Cost of Quality - COQ) để thẩm định hiệu quả tài chính của dự án cải tổ:

1. Xác nhận dữ liệu hiện trạng (trước cải tổ):
- Chi phí phòng ngừa (Prevention Cost): `= 1.0 tỷ VNĐ/năm`.
- Chi phí thẩm định (Appraisal Cost): `= 2.0 tỷ VNĐ/năm`.
- Chi phí sai hỏng nội bộ (Internal Failure Cost): `= 15.0 tỷ VNĐ/năm`.
- Chi phí sai hỏng bên ngoài (External Failure Cost): `= 45.0 tỷ VNĐ/năm`.
- Tính Tổng Chi phí Chất lượng hiện tại: `Tổng COQ_cũ = Prevention + Appraisal + Internal Failure + External Failure`.

2. Dự phóng sau khi đầu tư nâng cấp hệ thống kiểm soát:
- Doanh nghiệp phê duyệt gói đầu tư thêm **8.0 tỷ VNĐ/năm** (nâng Chi phí phòng ngừa lên 5.0 tỷ để mua thiết bị Poka-Yoke và đào tạo nhân sự; nâng Chi phí thẩm định lên 6.0 tỷ để đầu tư máy quét tia X và kiểm tra 100% độ kín khí).
- Tỷ lệ lỗi cam kết giảm từ 4.8% xuống còn **0.4%/năm** (giảm 91.67% chi phí sai hỏng). Nhờ đó, Chi phí sai hỏng nội bộ giảm xuống còn **1.5 tỷ VNĐ/năm** và Chi phí sai hỏng bên ngoài giảm xuống còn **3.5 tỷ VNĐ/năm**.
- Tính Tổng Chi phí Chất lượng mới: `Tổng COQ_mới`.
- Tính số tiền ngân sách tiết kiệm ròng mỗi năm cho doanh nghiệp: `= Tổng COQ_cũ - Tổng COQ_mới`.
- Tính Tỷ suất Sinh lời Hoàn vốn Đầu tư (ROI) của gói ngân sách đầu tư thêm 8 tỷ VNĐ. ---