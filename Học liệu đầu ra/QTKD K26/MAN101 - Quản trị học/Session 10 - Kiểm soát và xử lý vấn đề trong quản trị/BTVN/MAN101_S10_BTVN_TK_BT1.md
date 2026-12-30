# Bài tập về nhà: Thiết kế quy trình kiểm soát ngân quỹ tài chính sự kiện Company Trip VNG

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S10_L03_BTVN_TK_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 10 - Kiểm soát và xử lý vấn đề trong quản trị

- **Lesson:** Lesson 3: Các công cụ kiểm soát phổ biến

- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Bạn được Ban Giám đốc Khối VNG Games (Công ty Cổ phần VNG) bổ nhiệm làm Trưởng Ban Tổ chức chuyến du lịch thường niên (Company Trip) 3 ngày 2 đêm tại Phú Quốc dành cho 50 nhân viên xuất sắc. Tổng ngân sách tài chính (Budget) được Tổng Giám đốc phê duyệt tối đa là 200.000.000 đồng (hai trăm triệu đồng), tương đương định mức bình quân 4.000.000 đồng/người.

Trong 2 năm trước, chuyến đi của công ty luôn rơi vào tình trạng vỡ ngân sách nghiêm trọng: Chi phí thực tế vượt từ 25% đến 35% so với ngân sách được duyệt do Ban tổ chức không kiểm soát được các khoản chi phát sinh tự do trong tiệc tối Gala Dinner, các hóa đơn dịch vụ phụ trội tại resort và việc thanh toán không có hóa đơn chứng từ hợp lệ, dẫn đến tranh cãi gay gắt giữa Phòng Nhân sự và Phòng Tài chính Kế toán trong khâu quyết toán.

## 3. Tình huống

Sinh viên trong vai trò Trưởng Ban Kiểm soát Ngân sách Sự kiện, nhận nhiệm vụ thiết kế một Hệ thống Quy trình Kiểm soát Ngân quỹ Toàn diện (Comprehensive Budgetary Control Process) cho chuyến đi Phú Quốc.

Hệ thống bắt buộc phải tích hợp đầy đủ 3 chốt kiểm soát thời gian: Kiểm soát lường trước (Dự toán chi tiết phân bổ hạn ngạch và đàm phán hợp đồng trọn gói), Kiểm soát đồng thời (Phê duyệt chi tiêu thời gian thực và quản lý quỹ dự phòng rủi ro), và Kiểm soát phản hồi (Kiểm toán chứng từ thanh quyết toán và phân tích biến động chi phí Variance Analysis).

## 4. Dữ liệu / Thông tin đầu vào

Bảng phân bổ ngân sách dự toán định mức cho chuyến đi 50 người (Tổng ngân sách: 200 triệu đồng):

| Nhóm hạng mục chi tiêu | Dự toán ngân sách tối đa | Tỷ trọng ngân sách | Định mức trần cho phép |
| --- | --- | --- | --- |
| **1. Vé máy bay khứ hồi (Vietnam Airlines)** | 85.000.000 đồng | 42.5% | 1.700.000 VNĐ / vé khứ hồi / người |
| **2. Phòng nghỉ resort 4 sao (2 người/phòng)** | 45.000.000 đồng | 22.5% | 900.000 VNĐ / phòng / đêm (2 đêm) |
| **3. Ăn uống (5 bữa chính + 1 tiệc Gala Dinner)** | 40.000.000 đồng | 20.0% | 800.000 VNĐ / người cho toàn bộ chuyến đi |
| **4. Teambuilding &amp; Âm thanh ánh sáng Gala** | 18.000.000 đồng | 9.0% | Chi phí thuê MC, đạo cụ và sân khấu bãi biển |
| **5. Quỹ dự phòng rủi ro phát sinh (Contingency)** | 12.000.000 đồng | 6.0% | Chỉ sử dụng khi có sự cố y tế hoặc thời tiết khẩn cấp |
| **TỔNG CỘNG TOÀN BỘ NGÂN SÁCH** | **200.000.000 đồng** | **100.0%** | **4.000.000 VNĐ / người (Ngưỡng trần tuyệt đối)** |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện hiện trạng và thiết kế Bảng dự toán kiểm soát ngân sách lường trước

Thiết kế Bảng dự toán chi tiết phân bổ cho 50 người: Phân định rõ các khoản định phí (Fixed costs: thuê âm thanh sân khấu, MC teambuilding) và biến phí (Variable costs: vé máy bay, tiền ăn uống, phòng nghỉ). Đề xuất giải pháp hợp đồng trọn gói (Lump-sum contract) với đại lý du lịch để khóa cứng chi phí.

### Nhiệm vụ 2: Thiết kế quy trình kiểm soát chi tiêu đồng thời tại chỗ (Concurrent Control)

Xây dựng quy trình phê duyệt chi tiêu trong 3 ngày diễn ra sự kiện tại Phú Quốc gồm:

- Quy định phân quyền phê duyệt 2 cấp (Trưởng ban tổ chức phê duyệt chuyên môn, Kế toán đi kèm kiểm tra chứng từ).

- Cơ chế kiểm soát đồ uống có cồn trong tiệc Gala: Đặt trần cố định số lượng bia/rượu vang, cấm mở gọi đồ uống cao cấp tự do ngoài thực đơn đã chốt.

- Điều kiện giải ngân Quỹ dự phòng rủi ro 12 triệu đồng (bắt buộc phải có chữ ký của cả Trưởng ban tổ chức và Đại diện Phòng Tài chính Kế toán).

### Nhiệm vụ 3: Thiết kế công thức phân tích biến động chi phí phản hồi (Variance Analysis)

Xây dựng công thức phân tích sai lệch ngân sách: Biến động ngân sách = Chi phí thực tế - Ngân sách dự toán. Giả định sau chuyến đi, chi phí tiệc ăn uống thực tế phát sinh 46.000.000 đồng (vượt 6.000.000 đồng) nhưng chi phí vé máy bay tiết kiệm được nhờ mua vé sớm chỉ hết 81.000.000 đồng (tiết kiệm 4.000.000 đồng). Hãy tính toán biến động tổng thể và đánh giá sai lệch theo nguyên tắc kiểm soát ngoại lệ (Management by Exception).

### Nhiệm vụ 4: Thiết lập quy chuẩn hồ sơ thanh quyết toán kiểm soát phản hồi

Xây dựng danh mục hồ sơ quyết toán bắt buộc để hoàn ứng tài chính trong vòng 5 ngày làm việc sau chuyến đi: Hóa đơn tài chính VAT điện tử hợp lệ, danh sách ký nhận phòng của 50 nhân viên, cuống vé máy bay điện tử và biên bản thanh lý hợp đồng tour du lịch.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản quy chế kiểm soát ngân quỹ tài chính sự kiện (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bảng dự toán phân bổ ngân sách và giải pháp khóa cứng chi phí lường trước.

- Quy trình kiểm soát chi tiêu đồng thời và nguyên tắc xuất quỹ dự phòng.

- Bảng tính toán phân tích biến động ngân sách thực tế kèm công thức.

- Bộ quy chuẩn kiểm soát chứng từ hoàn ứng tài chính sau sự kiện.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Thiết kế bảng dự toán và kiểm soát lường trước chuẩn mực (2.5 điểm)**

Thiết kế bảng dự toán chi tiết, phân định rõ ràng giữa định phí và biến phí theo quy mô 50 người (1.25 điểm).

- Đưa ra giải pháp ký hợp đồng trọn gói (Lump-sum) để chuyển giao rủi ro trượt giá cho nhà cung cấp du lịch (1.25 điểm).

- **Tiêu chí 2: Thiết kế quy trình kiểm soát đồng thời tại chỗ chặt chẽ (3.0 điểm)**

Thiết lập quy trình phân quyền duyệt chi 2 cấp mạch lạc, không để một cá nhân tự duyệt tự chi (1.5 điểm).

- Có cơ chế kiểm soát chi phí tiệc Gala và quy định điều kiện kích hoạt quỹ dự phòng 12 triệu khắt khe (1.5 điểm).

- **Tiêu chí 3: Kỹ năng tính toán phân tích biến động ngân sách (Variance Analysis) (2.5 điểm)**

Áp dụng đúng công thức: Biến động = Thực tế - Dự toán (0.5 điểm).

- Tính đúng biến động ăn uống: 46.000.000 - 40.000.000 = +6.000.000 VNĐ (Bất lợi / Vượt ngân sách 15%) (0.75 điểm).

- Tính đúng biến động vé máy bay: 81.000.000 - 85.000.000 = -4.000.000 VNĐ (Thuận lợi / Tiết kiệm 4.7%) (0.75 điểm).

- Đánh giá tổng hợp: Sai lệch ròng tăng +2.000.000 VNĐ, được bù đắp hoàn toàn bởi Quỹ dự phòng 12 triệu mà không vượt trần tổng 200 triệu (0.5 điểm).

- **Tiêu chí 4: Quy chuẩn kiểm soát chứng từ hoàn ứng tài chính (2.0 điểm)**

Liệt kê đầy đủ 4 loại hồ sơ pháp lý tài chính hợp lệ theo luật kế toán (1.25 điểm).

- Định dạng chuẩn Markdown, không dùng bảng rubric, không có từ cấm (0.75 điểm).