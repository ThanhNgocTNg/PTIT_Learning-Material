# Bài tập về nhà: Thiết kế kiến trúc vận hành sự kiện mở bán sản phẩm công nghệ cao cấp

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S01_L01_BTVN_TK_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 01 - Tổng quan về quản trị và nhà quản trị trong doanh nghiệp

- **Lesson:** Lesson 1: Bản chất và vai trò của quản trị

- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Hệ thống Bán lẻ Công nghệ FPT Shop chuẩn bị tổ chức sự kiện mở bán thế hệ điện thoại thông minh cao cấp mới nhất (iPhone thế hệ mới) tại Cửa hàng Trọng điểm Flagship Store (đường Hai Bà Trưng, Quận 1, TP. Hồ Chí Minh). Sự kiện mở bán chính thức bắt đầu vào lúc 0h00 đêm ngày ra mắt. Đây là sự kiện thương mại có tính chiến lược cao, thu hút sự chú ý của giới truyền thông, các cơ quan thông tấn và cộng đồng người tiêu dùng đam mê công nghệ.

## 3. Tình huống

Sinh viên trong vai trò Giám đốc Vận hành Sự kiện (Event Operations Director) được giao nhiệm vụ thiết kế toàn bộ phương án tổ chức vận hành đêm mở bán. Cửa hàng phải bàn giao máy cho 500 khách hàng đã đặt cọc trước trong khoảng thời gian từ 0h00 đến 3h00 sáng. Thách thức cốt tử nằm ở mặt bằng diện tích sàn giới hạn chỉ có 150m², với sức chứa an toàn tối đa cùng một thời điểm không quá 60 khách. Nếu không có phương án phân luồng khoa học, nút thắt cổ chai (bottleneck) sẽ bùng phát dữ dội tại khâu bóc seal, kiểm tra kích hoạt kỹ thuật và quầy thanh toán trả góp. Khách hàng chờ đợi kéo dài trong đêm sẽ gây ra tình trạng chen lấn, mất an ninh trật tự, nghẽn mạng thanh toán cục bộ và làm tổn hại nghiêm trọng đến hình ảnh thương hiệu cao cấp của hệ thống bán lẻ.

## 4. Dữ liệu / Thông tin đầu vào

Bảng thông số kỹ thuật mặt bằng, phân khúc khách hàng và cơ cấu 20 nhân sự trực chiến:

| Nhóm thông số | Thông số vận hành chi tiết | Ràng buộc kỹ thuật &amp; Tiêu chuẩn dịch vụ |
| --- | --- | --- |
| **Mặt bằng &amp; Công suất** | - Diện tích mặt sàn phục vụ: 150m².- Số quầy thanh toán tiêu chuẩn: 2 quầy POS.- Bàn trải nghiệm &amp; kỹ thuật: 3 bàn dài (mỗi bàn tối đa 4 vị trí ngồi). | Sức chứa tối đa cùng một thời điểm: 60 khách. Vượt ngưỡng này sẽ gây nghẽn lối thoát hiểm và nguy cơ mất an toàn trật tự. |
| **Đặc tính 500 khách hàng** | - Đợt 1 (0h00 - 1h00): 200 khách VIP (ưu tiên nhận máy đầu tiên).- Đợt 2 (1h00 - 2h00): 180 khách hàng thanh toán chuyển khoản/thẻ.- Đợt 3 (2h00 - 3h00): 120 khách hàng thanh toán trả góp/tiền mặt. | Thời gian phục vụ kỹ thuật (bóc seal, kích hoạt iCloud, dán kính cường lực): Trung bình 15 phút/khách nếu thao tác tuần tự thông thường. |
| **Cơ cấu 20 nhân sự trực ca** | - 03 Quản lý &amp; Giám sát ca trực.- 08 Chuyên viên tư vấn bán hàng &amp; chăm sóc khách hàng.- 03 Thu ngân thanh toán POS.- 04 Chuyên viên kỹ thuật phần mềm &amp; hỗ trợ thiết bị.- 02 Nhân viên an ninh &amp; điều phối luồng khách ngoại cảnh. | Đêm mở bán kéo dài liên tục, yêu cầu tính kỷ luật tuyệt đối và sự phối hợp nhịp nhàng giữa các trạm chức năng. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ thiết kế cấp độ chuyên gia sau:

### Nhiệm vụ 1: Thiết kế kiến trúc phân luồng không gian và luồng khách hàng (Customer Journey Flow)

Thiết kế sơ đồ quy hoạch mặt bằng chức năng (Zoning Layout) cho sàn 150m² và sơ đồ luồng di chuyển một chiều khép kín, triệt tiêu mọi điểm giao cắt ngược chiều, đi qua tuần tự 5 trạm:

- Trạm 1: Tiếp đón, kiểm tra mã QR đặt cọc (Check-in Zone).

- Trạm 2: Khu vực chờ trải nghiệm công nghệ &amp; dùng đồ uống nhẹ (Lounge &amp; Showcase Zone).

- Trạm 3: Đối chiếu đơn hàng, xuất kho máy &amp; Thanh toán (Cashier &amp; Fulfillment Zone).

- Trạm 4: Hỗ trợ bóc seal, kích hoạt phần mềm &amp; dán phụ kiện (Unboxing &amp; Setup Zone).

- Trạm 5: Check-in chụp hình lưu niệm, nhận quà tri ân &amp; Ra về (Photo-booth &amp; Check-out Zone).

### Nhiệm vụ 2: Thiết kế cơ cấu tổ chức chiến dịch và ma trận phân công trách nhiệm RACI

Thiết kế sơ đồ cơ cấu tổ chức bộ máy vận hành đêm mở bán; phân bổ chính xác 20 nhân sự vào 5 trạm chức năng và 1 đội cơ động phản ứng nhanh. Xây dựng bảng ma trận phân công trách nhiệm RACI hoàn chỉnh (R: Responsible - Thực hiện; A: Accountable - Chịu trách nhiệm chính; C: Consulted - Tham vấn; I: Informed - Nhận thông tin) cho từng công đoạn then chốt trong đêm mở bán.

### Nhiệm vụ 3: Thiết kế hệ thống chỉ số đo lường Hiệu quả &amp; Hiệu suất (Effectiveness &amp; Efficiency Metrics)

Xây dựng một hệ thống chỉ số đo lường toàn diện theo lý thuyết quản trị hiện đại, bao gồm:

- **Nhóm chỉ số Hiệu quả (Effectiveness):**

Chỉ số Tỷ lệ bàn giao máy thành công: = (Số lượng máy giao thành công / 500 máy) * 100% (Mục tiêu: Đạt 100%).

- Chỉ số Hài lòng khách hàng (CSAT): = (Số đánh giá hài lòng từ 4-5 sao / Tổng số lượt đánh giá) * 100% (Mục tiêu: &gt;= 92%).

- **Nhóm chỉ số Hiệu suất (Efficiency):**

Chỉ số Thời gian chu kỳ phục vụ trung bình (Average Cycle Time): Mục tiêu rút ngắn từ 15 phút xuống dưới 10 phút/khách thông qua chia tách công đoạn kỹ thuật.

- Chỉ số Năng suất phục vụ bình quân trên mỗi nhân sự: = Tổng số máy giao / 20 nhân sự (Mục tiêu: 25 máy/nhân sự/đêm).

- Tỷ lệ chi phí nhân sự ngoài giờ phát sinh thực tế so với ngân sách dự toán (Mục tiêu: Sai số &lt;= 5%).

### Nhiệm vụ 4: Thiết kế kịch bản dự phòng nút thắt vận hành và xử lý rủi ro an ninh

Thiết kế phương án dự phòng và kịch bản can thiệp xử lý tình huống khẩn cấp cho 02 sự cố điển hình:

- Sự cố A: Hệ thống đường truyền Internet nội bộ và cổng thanh toán thẻ/hóa đơn điện tử bị nghẽn mạng trong 30 phút vào lúc 1h00 sáng.

- Sự cố B: Một nhóm gồm hơn 50 khách hàng chưa đặt cọc trước kéo đến cửa hàng vào lúc 0h30, yêu cầu được mua máy trực tiếp và gây áp lực chen hàng với nhóm khách đã đặt trước.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản Hồ sơ Thiết kế Kế hoạch Vận hành Đêm Mở bán (Operations Blueprint) hoàn chỉnh (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bản mô tả sơ đồ mặt bằng chức năng Zoning Layout và sơ đồ luồng khách hàng khép kín.

- Bảng cơ cấu phân bổ nhân sự và Ma trận trách nhiệm RACI 20 nhân sự.

- Hệ thống công thức tính toán và mục tiêu cụ thể của bộ chỉ số Hiệu quả - Hiệu suất.

- Kịch bản chi tiết xử lý 2 sự cố rủi ro vận hành và an ninh.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Tính khoa học và tối ưu của kiến trúc phân luồng không gian (25% - 2.5 điểm)**

Thiết kế kiến trúc mặt bằng 150m² khoa học; phân tách 5 trạm rõ ràng, bảo đảm nguyên tắc dòng di chuyển một chiều (One-way Flow) không có xung đột giao cắt ngược chiều, kiểm soát mật độ không vượt quá 60 người tại mọi thời điểm (2.5 điểm).

- **Tiêu chí 2: Mức độ đồng bộ và khả thi của cơ cấu tổ chức và ma trận RACI (25% - 2.5 điểm)**

Phân bổ 20 nhân sự chính xác theo thế mạnh chuyên môn; ma trận RACI xác định tường minh vai trò của từng vị trí ở từng khâu vận hành, không bị chồng chéo quyền hạn hoặc bỏ trống trách nhiệm (2.5 điểm).

- **Tiêu chí 3: Tính chính xác và chặt chẽ của hệ thống chỉ số Hiệu quả - Hiệu suất (25% - 2.5 điểm)**

Phân biệt chuẩn xác giữa Hiệu quả (làm đúng việc, đạt mục tiêu đầu ra) và Hiệu suất (làm việc đúng cách, tối ưu hóa thời gian và chi phí); thiết lập đầy đủ công thức tính toán tường minh và chỉ tiêu kỳ vọng định lượng (2.5 điểm).

- **Tiêu chí 4: Độ sâu và tính linh hoạt của các kịch bản dự phòng rủi ro (25% - 2.5 điểm)**

Kịch bản xử lý nghẽn mạng thanh toán chuyên nghiệp (sử dụng phiếu giao nhận giấy dự phòng, chuyển sang quét mã QR ngân hàng offline); kịch bản giải tỏa nhóm 50 khách hàng chưa cọc khéo léo, phân luồng sang khu vực tư vấn riêng nhằm bảo vệ trật tự và trải nghiệm khách VIP (2.5 điểm).