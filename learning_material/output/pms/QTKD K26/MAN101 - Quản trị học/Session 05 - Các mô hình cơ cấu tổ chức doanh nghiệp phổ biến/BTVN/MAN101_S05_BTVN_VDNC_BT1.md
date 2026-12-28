# Bài tập về nhà: Phân tích ưu và nhược điểm của cơ cấu trực tuyến - chức năng tại Bệnh viện Đa khoa Tâm Anh

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S05_L01_BTVN_PT_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 05 - Các mô hình cơ cấu tổ chức doanh nghiệp phổ biến

- **Lesson:** Lesson 2: Các mô hình cơ cấu tổ chức phổ biến

- **Mức độ:** Mức 2: Phân tích (PT) - Trung bình

- **Thời gian làm bài dự kiến:** 45 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Bệnh viện Đa khoa Tâm Anh là hệ thống bệnh viện đa khoa tư nhân hàng đầu tại Việt Nam với quy mô hàng nghìn y bác sĩ và hàng chục chuyên khoa kỹ thuật cao. Một bệnh viện lớn là một tổ chức vô cùng phức tạp, nơi tính chuyên môn hóa y khoa đòi hỏi độ chính xác tuyệt đối, nhưng đồng thời tính chuẩn hóa về hành chính, kiểm soát nhiễm khuẩn, quản lý dược phẩm và tài chính bắt buộc phải tuân thủ nghiêm ngặt. Để vận hành hệ thống này, bệnh viện áp dụng mô hình **Cơ cấu tổ chức Trực tuyến - Chức năng (Line-and-Staff / Functional Structure)**.

## 3. Tình huống

Trong vai trò Chuyên viên Quản trị Hiệu quả Tổ chức Y tế, bạn tiến hành khảo sát hoạt động của Khoa Cấp cứu và Khoa Phẫu thuật Tim mạch. Trong mô hình hiện tại:

- Tuyến chỉ huy trực tuyến (Line): Bác sĩ điều trị chịu sự quản lý trực tiếp của Trưởng Khoa về phác đồ điều trị, ca mổ và y đức.

- Tuyến quản lý chức năng (Staff/Functional): Đồng thời, bác sĩ phải tuân thủ tuyệt đối các quy định kiểm toán hồ sơ bệnh án của Phòng Kế hoạch Tổng hợp, quy trình cấp phát thuốc của Khoa Dược, quy định chấm công ca trực của Phòng Nhân sự, và tiêu chuẩn thanh toán BHYT của Phòng Tài chính Kế toán.
Gần đây, các bác sĩ phàn nàn rằng họ bị "bao vây" bởi quá nhiều quy định hành chính chức năng, gây chậm trễ trong các ca cấp cứu khẩn cấp.

## 4. Dữ liệu / Thông tin đầu vào

Sơ đồ quan hệ chỉ huy và phản ánh của đội ngũ y bác sĩ tại Bệnh viện Tâm Anh:

| Bộ phận quản lý | Bản chất quyền hành | Nội dung điều hành tác động lên Bác sĩ | Phản ánh thực tế từ đội ngũ Bác sĩ |
| --- | --- | --- | --- |
| **Trưởng Khoa Lâm sàng** | Quyền hành trực tuyến (Line) | Phân công ca trực, chỉ định phác đồ điều trị, duyệt lịch mổ, đánh giá tay nghề chuyên môn y khoa. | Rất rõ ràng, mang tính quyết định sinh tử cho bệnh nhân; bác sĩ tuân thủ tuyệt đối mệnh lệnh chuyên môn. |
| **Phòng Kế hoạch Tổng hợp** | Quyền hành chức năng (Functional Staff) | Kiểm tra tính chuẩn xác của bệnh án, quy trình báo cáo tai biến y khoa, thống kê chỉ số điều trị. | Thủ tục giấy tờ hành chính quá rườm rà; bác sĩ mất 30% thời gian trong ca trực để ghi chép hồ sơ bệnh án. |
| **Khoa Dược &amp; Vật tư Y tế** | Quyền hành chức năng (Functional Staff) | Quy định danh mục thuốc được duyệt, định mức vật tư tiêu hao, quy trình duyệt thuốc đặc trị khẩn cấp. | Quy trình xin phê duyệt thuốc ngoài danh mục mất 45 phút, gây nguy cơ chậm trễ cơ hội vàng cứu sống bệnh nhân cấp cứu. |
| **Phòng Tài chính &amp; BHYT** | Quyền hành chức năng (Functional Staff) | Rà soát chỉ định cận lâm sàng để tránh vượt trần BHYT; xuất hóa đơn viện phí cho bệnh nhân. | Áp lực xuất toán bảo hiểm khiến bác sĩ lo lắng bị trừ lương nếu chỉ định xét nghiệm quá mức cho phép. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ phân tích chuyên sâu sau:

### Nhiệm vụ 1: Mô tả sơ đồ cơ cấu Trực tuyến - Chức năng của Bệnh viện

Vẽ sơ đồ hoặc mô tả dòng quyền lực: Thể hiện vị trí của Ban Giám đốc, các Trưởng Khoa Lâm sàng (Tuyến trực tuyến) và các Phòng chức năng (Kế hoạch tổng hợp, Dược, Tài chính, Nhân sự) tác động lên Bác sĩ điều trị.

### Nhiệm vụ 2: Phân tích 03 ưu điểm vượt trội của cơ cấu Trực tuyến - Chức năng trong ngành y tế

Giải thích tại sao cơ cấu này lại là mô hình chuẩn mực và phổ biến nhất trong hệ thống y tế toàn cầu: Làm rõ vai trò của sự chuyên môn hóa sâu, tính tuân thủ pháp lý và sự an toàn kiểm soát chất lượng khám chữa bệnh.

### Nhiệm vụ 3: Mổ xẻ 03 nhược điểm và mâu thuẫn "Văn hóa ốc đảo" (Silo Effect)

Phân tích các hạn chế cố hữu:

- Hiện tượng các phòng chức năng chỉ chăm chú vào quy chế nội bộ của mình (Khoa Dược giữ quy trình thuốc, Phòng Tài chính giữ trần BHYT) mà làm chậm mục tiêu tối thượng là cứu sống bệnh nhân.

- Tình trạng vi phạm nguyên tắc "Thống nhất chỉ huy" khi bác sĩ phải chịu sự ràng buộc của nhiều phòng ban chức năng cùng một lúc.

### Nhiệm vụ 4: Đề xuất giải pháp tái cơ cấu "Đội phản ứng nhanh lâm sàng" (Clinical Rapid Response Units)

Đề xuất mô hình trao quyền linh hoạt: Thiết lập cơ chế "Thẻ xanh khẩn cấp" cho phép Trưởng ca Cấp cứu có toàn quyền quyết định sử dụng thuốc và vật tư y tế mà không cần chờ phòng ban chức năng phê duyệt, các thủ tục giấy tờ được hậu kiểm sau ca phẫu thuật.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích cơ cấu tổ chức y tế (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Sơ đồ mô tả cơ cấu Trực tuyến - Chức năng tại bệnh viện.

- Phân tích 3 ưu thế vượt trội về an toàn và chuyên môn hóa y khoa.

- Mổ xẻ 3 điểm nghẽn của hiệu ứng ốc đảo (Silo Effect) và gánh nặng hành chính.

- Đề án quy chế trao quyền lâm sàng khẩn cấp và quy trình hậu kiểm số hóa.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Nắm vững bản chất cơ cấu Trực tuyến - Chức năng (2.5 điểm)**

Phân định rõ ràng: Tuyến trực tuyến duy trì dòng chỉ huy thông suốt, tuyến chức năng cung cấp chuyên môn sâu và kiểm soát rủi ro tuân thủ (1.25 điểm).

- Nhận diện đúng đặc thù ngành y là ngành không được phép để xảy ra sai sót (Zero Tolerance for Error) (1.25 điểm).

- **Tiêu chí 2: Chiều sâu phân tích hiện tượng Silo và xung đột tổ chức (2.5 điểm)**

Mổ xẻ sắc bén mâu thuẫn giữa tư duy hành chính bàn giấy và thực tế cấp cứu sinh tử (1.25 điểm).

- Phân tích áp lực tâm lý của nhân sự y tế khi bị kẹt giữa mệnh lệnh chuyên môn và rào cản tài chính (1.25 điểm).

- **Tiêu chí 3: Tính đột phá của giải pháp trao quyền lâm sàng (2.5 điểm)**

Thiết kế thành công cơ chế "Phê duyệt sau" (Post-audit Approval) cho trường hợp khẩn cấp, đặt tính mạng bệnh nhân lên ưu tiên cao nhất (1.5 điểm).

- Số hóa hồ sơ bệnh án qua hệ thống HIS/EMR để giảm thời gian ghi chép giấy tờ của bác sĩ xuống dưới 10% (1.0 điểm).

- **Tiêu chí 4: Tính cân đối và bền vững trong quản trị y tế (2.5 điểm)**

Đảm bảo cơ chế hậu kiểm chặt chẽ để không xảy ra thất thoát dược phẩm hoặc lạm dụng chỉ định bảo hiểm (1.5 điểm).

- Thiết lập chỉ số hài lòng của nhân viên y tế và bệnh nhân định kỳ (1.0 điểm).