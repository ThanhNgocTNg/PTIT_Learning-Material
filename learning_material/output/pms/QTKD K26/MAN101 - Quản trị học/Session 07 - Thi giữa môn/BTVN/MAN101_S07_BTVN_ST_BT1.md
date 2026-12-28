# Bài tập về nhà: Sáng tạo mô hình quản trị chuỗi cung ứng linh hoạt và giải pháp kiểm soát rủi ro gián đoạn linh kiện cho VinFast

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S07_L01_BTVN_ST_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 07 - Thi giữa môn

- **Lesson:** Lesson 1: Ôn tập và kiểm tra giữa môn

- **Mức độ:** Mức 4: Sáng tạo (ST) - Giỏi

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân / Nhóm

## 2. Bối cảnh

Ngành công nghiệp ô tô điện toàn cầu phụ thuộc chặt chẽ vào mạng lưới chuỗi cung ứng phức tạp với hàng nghìn linh kiện tinh vi, đặc biệt là các mô-đun vi mạch bán dẫn (Semiconductors), tế bào pin (Battery Cells), và nguyên liệu đất hiếm. Những biến động địa chính trị, xung đột thương mại và chính sách kiểm soát xuất khẩu khoáng sản có thể gây gián đoạn chuỗi cung ứng bất cứ lúc nào. VinFast đặt mục tiêu nội địa hóa trên 60% linh kiện và chủ động hoàn toàn công nghệ đóng gói pack pin để bảo vệ kế hoạch sản xuất.

## 3. Tình huống

Trong vai trò Giám đốc Sáng tạo Chuỗi cung ứng (Supply Chain Innovation Director), bạn được Ban Điều hành giao nhiệm vụ thiết kế một mô hình chuỗi cung ứng linh hoạt (Resilient Supply Chain Model) thế hệ mới cho VinFast, thoát khỏi sự phụ thuộc vào phương pháp Just-In-Time (JIT) truyền thống vốn rất dễ tổn thương trước các cú sốc bên ngoài.

## 4. Dữ liệu / Thông tin đầu vào

Bảng phân tích rủi ro các nhóm linh kiện trọng yếu trong xe điện VinFast:

| Nhóm linh kiện cốt lõi | Nguồn cung hiện tại | Thời gian giao hàng (Lead Time) | Mức độ phụ thuộc nhà cung cấp | Rủi ro gián đoạn tiềm ẩn |
| --- | --- | --- | --- | --- |
| **Tế bào pin LFP và NMC** | Liên doanh Gotion High-Tech và CATL (sản xuất tại Hà Tĩnh và nhập khẩu) | 8 - 12 tuần | Cao (Pin chiếm 35% - 40% giá trị chiếc xe) | Rủi ro biến động giá lithium và hạn chế xuất khẩu khoáng sản thô. |
| **Chip bán dẫn điều khiển ECU / MCU** | Các tập đoàn vi mạch hàng đầu (Nvidia, Qualcomm, Renesas, NXP) | 26 - 36 tuần | Rất cao (Không có nhiều nhà sản xuất bán dẫn đạt chuẩn ô tô) | Nguy cơ thiếu hụt chip toàn cầu khi công nghệ AI và thiết bị di động bùng nổ. |
| **Linh kiện dập thân vỏ và khung gầm** | Tự sản xuất tại Tổ hợp Cát Hải (Hải Phòng) với tỷ lệ nội địa hóa cao | 1 - 2 tuần | Thấp (Chủ động dây chuyền dập tự động) | Rủi ro giá thép và nhôm tấm nhập khẩu biến động. |
| **Hệ thống phần mềm tự hành ADAS và Smart Services** | VinAI, VinBigdata và các đối tác công nghệ quốc tế | Cập nhật liên tục qua OTA (Over-The-Air) | Trung bình (Tự chủ thuật toán lõi nhưng phụ thuộc cảm biến LiDAR/Radar) | Rủi ro lỗi bảo mật và độ trễ tương thích phần cứng mới. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên sâu sau:

### Nhiệm vụ 1: Phân tích sự chuyển dịch từ mô hình Just-In-Time sang Just-In-Case

So sánh sự khác biệt căn bản giữa tư duy quản trị truyền thống Just-In-Time (Tối ưu hóa chi phí lưu kho bằng 0) và tư duy chuỗi cung ứng hiện đại Just-In-Case / Resilient (Dự phòng chiến lược và đa dạng hóa nguồn cung); làm rõ vì sao ngành xe điện bắt buộc phải chấp nhận chuyển dịch.

### Nhiệm vụ 2: Thiết kế mô hình nguồn cung kép (Dual-Sourcing &amp; Multi-Sourcing Model)

Sáng tạo cơ chế phân bổ tỷ lệ đặt hàng linh kiện bán dẫn và pin: Xây dựng chính sách phân chia đơn hàng theo nguyên tắc 70-30 hoặc 60-30-10 giữa nhà cung cấp chính và các đối tác dự phòng chiến lược để duy trì tính cạnh tranh về giá mà không bị phụ thuộc độc quyền.

### Nhiệm vụ 3: Sáng tạo mô hình "Khu công nghiệp phụ trợ tại chỗ" (Local Supplier Ecosystem)

Đề xuất giải pháp khuyến khích và liên doanh thu hút các đối tác sản xuất linh kiện toàn cầu xây dựng nhà máy ngay trong khuôn viên Tổ hợp phụ trợ Cát Hải hoặc Hà Tĩnh, giảm thiểu quãng đường vận chuyển và rủi ro logistics đường biển.

### Nhiệm vụ 4: Xây dựng hệ thống cảnh báo sớm rủi ro chuỗi cung ứng dựa trên AI

Thiết kế sơ đồ quy trình giám sát chuỗi cung ứng thời gian thực (Digital Supply Chain Control Tower) tích hợp trí tuệ nhân tạo để phát hiện sớm các dấu hiệu đứt gãy nguồn cung tối thiểu 60 ngày trước khi ảnh hưởng đến dây chuyền lắp ráp.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Đề án đổi mới mô hình chuỗi cung ứng (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Luận cứ so sánh JIT và JIC trong bối cảnh địa chính trị mới.

- Sơ đồ cấu trúc mô hình Nguồn cung kép và Hệ sinh thái công nghiệp phụ trợ tại chỗ.

- Cơ chế chia sẻ rủi ro và cam kết sản lượng dài hạn với nhà cung ứng.

- Kiến trúc hệ thống tháp điều hành số (Control Tower) cảnh báo sớm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Chiều sâu tư duy chuyển đổi mô hình chuỗi cung ứng (2.5 điểm)**

Phân tích sắc sảo hạn chế cốt tử của mô hình JIT khi đối mặt với các sự kiện "Thiên nga đen" (Black Swan events) (1.25 điểm).

- Chứng minh được rằng: Chi phí lưu kho dự phòng an toàn luôn thấp hơn tổn thất kinh tế khi phải dừng dây chuyền nhà máy hàng nghìn công nhân (1.25 điểm).

- **Tiêu chí 2: Tính sáng tạo của giải pháp cấu trúc nguồn cung đa tầng (2.5 điểm)**

Thiết kế chính sách đa nguồn cung có cơ chế linh hoạt phân bổ hạn ngạch dựa trên điểm đánh giá chất lượng giao hàng định kỳ (1.25 điểm).

- Đề xuất các điều khoản hợp đồng thông minh ràng buộc trách nhiệm dự trữ tồn kho đệm (Buffer Stock) của đối tác (1.25 điểm).

- **Tiêu chí 3: Đề án khả thi phát triển tổ hợp phụ trợ nội địa (2.5 điểm)**

Đề xuất các gói ưu đãi thực tế thu hút nhà cung ứng phụ trợ: Miễn tiền thuê đất, cam kết bao tiêu sản lượng tối thiểu 5 năm (1.5 điểm).

- Phân tích lợi ích giảm lượng phát thải carbon (Scope 3) từ việc cắt giảm logistics xuyên biên giới (1.0 điểm).

- **Tiêu chí 4: Thiết kế kiến trúc giải pháp công nghệ cảnh báo sớm (2.5 điểm)**

Mô tả đầy đủ 4 lớp của hệ thống Tháp điều hành số: Dữ liệu cảm biến/ERP, Phân tích AI dự báo, Bảng điều khiển trực quan Dashboard, và Quy trình kích hoạt phương án dự phòng tự động (1.5 điểm).

- Thiết lập bộ chỉ số đo lường độ dẻo dai chuỗi cung ứng: Thời gian phục hồi (Time-to-Recover - TTR) và Thời gian chịu đựng (Time-to-Survive - TTS) (1.0 điểm).