# Lesson 1: Thiết kế Automated BI Reporting Workflow.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày chi tiết đặc điểm, đối tượng sử dụng và mục tiêu của Hệ thống Báo cáo Quản trị 3 cấp độ (3-Tier Management Reporting Architecture).

**Câu trả lời:**
Hệ thống Báo cáo Quản trị 3 cấp độ bao gồm:
1. Báo cáo Vận hành (Operational Reporting):
   - Đối tượng phục vụ: Cửa hàng trưởng, Trưởng ca, Nhân viên giám sát kho quầy.
   - Đặc điểm: Tần suất cập nhật liên tục (theo giờ hoặc cuối mỗi ca làm việc); chi tiết đến từng giao dịch và từng mã sản phẩm cụ thể.
   - Mục tiêu: Phục vụ trực tiếp việc kiểm soát công việc tác nghiệp hàng ngày: Quản lý hàng tồn trên tủ quầy, xử lý các giao dịch chậm trễ và phát hiện các đơn hàng lỗi để điều chỉnh kịp thời.
2. Báo cáo Chiến thuật (Tactical Reporting):
   - Đối tượng phục vụ: Giám đốc Khu vực, Giám đốc Chi nhánh, Trưởng phòng Ngành hàng.
   - Đặc điểm: Cập nhật định kỳ theo tuần hoặc theo tháng; tập trung vào so sánh mức độ hoàn thành chỉ tiêu kế hoạch (phân tích chênh lệch Variance).
   - Mục tiêu: Đánh giá hiệu suất nhân viên tư vấn, giám sát tiến độ thực hiện mục tiêu doanh thu toàn vùng và điều phối phân bổ nguồn lực giữa các đơn vị cấp dưới.
3. Báo cáo Chiến lược (Strategic / Executive Reporting):
   - Đối tượng phục vụ: Chủ tịch Hội đồng Quản trị, Ban Tổng Giám đốc, Giám đốc Tài chính.
   - Đặc điểm: Cập nhật theo tháng, theo quý hoặc thường niên; định dạng bảng chỉ số tinh gọn kèm tóm tắt kết luận và đề xuất định hướng.
   - Mục tiêu: Đánh giá sức khỏe tài chính tổng thể của doanh nghiệp, tỷ suất sinh lời, vị thế cạnh tranh trên thị trường và làm căn cứ phê duyệt các chiến lược đầu tư dài hạn.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu 4 bước trong Quy trình Tự động hóa Báo cáo BI (Automated BI Reporting Workflow) và ý nghĩa của bước Kiểm chứng chéo trước khi phát hành.

**Câu trả lời:**
Bốn bước trong Quy trình Tự động hóa Báo cáo BI bao gồm:
1. Bước 1 - Đồng bộ hóa và kiểm định chất lượng dữ liệu nguồn: Kết nối với các hệ thống nguồn (ERP, POS), kiểm tra tính hợp lệ và loại bỏ các bản ghi không đạt chuẩn ngay từ đầu vào.
2. Bước 2 - Tính toán và chuẩn hóa bảng chỉ số đo lường: Gom nhóm dữ liệu theo các chiều phân tích (thời gian, địa lý, ngành hàng) và tính toán các chỉ số KPI theo công thức thống nhất.
3. Bước 3 - Bố cục trực quan hóa và tổng hợp nhận định tự động: Thiết kế các biểu đồ trực quan chuẩn mực theo thứ tự ưu tiên thị giác và tự động sinh các nhận định giải thích diễn biến số liệu.
4. Bước 4 - Kiểm chứng chéo và phát hành theo phân quyền: Đối soát tổng số liệu với các báo cáo tài chính chính thức và phân phối báo cáo đến đúng người dùng theo quyền hạn bảo mật.
Ý nghĩa của bước Kiểm chứng chéo trước khi phát hành: Đảm bảo tính toán vẹn và nhất quán tuyệt đối của dữ liệu. Việc đối chiếu tổng kiểm tra (Control Totals) giúp loại trừ hoàn toàn các lỗi kỹ thuật phát sinh trong quá trình nối bảng hoặc tổng hợp, ngăn ngừa rủi ro ban hành báo cáo chứa số liệu sai lệch đến ban điều hành.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích sự cố "Doanh thu vượt kế hoạch nhưng Lợi nhuận gộp suy giảm" tại một chuỗi bán lẻ trang sức và giải thích tại sao bảng báo cáo chiến thuật cần có công cụ phân tích cơ cấu sản phẩm (Product Mix Variance).

**Câu trả lời:**
Phân tích sự cố kinh doanh:
1. Hiện tượng "Doanh thu tăng nhưng Lợi nhuận giảm" thường bắt nguồn từ sự dịch chuyển cơ cấu sản phẩm (Product Mix Shift):
   - Doanh nghiệp bán được sản lượng rất lớn ở những nhóm sản phẩm có biên lợi nhuận gộp rất mỏng (ví dụ: vàng miếng tích lũy chỉ lãi 1% - 2%).
   - Trong khi đó, doanh số của các nhóm sản phẩm có biên lợi nhuận cao (như trang sức vàng tây, trang sức đính kim cương và đá quý có biên lãi 25% - 35%) lại sụt giảm mạnh.
   - Kết quả tổng thể là doanh thu thuần bằng tiền tăng vọt nhờ doanh số vàng miếng, nhưng số tiền lợi nhuận gộp tuyệt đối thu về không đủ bù đắp chi phí vận hành.
2. Tại sao báo cáo chiến thuật cần công cụ phân tích cơ cấu sản phẩm:
   - Nếu chỉ báo cáo tổng doanh số duy nhất, nhà quản lý sẽ bị ru ngủ bởi con số tăng trưởng bề nổi và hoàn toàn bỏ lỡ nguy cơ sụt giảm biên lợi nhuận.
   - Công cụ phân tích cơ cấu sản phẩm (như biểu đồ thác nước Waterfall Chart hoặc bảng phân rã PVM) giúp tách bạch rạch ròi: Bao nhiêu phần tăng giảm đến từ quy mô bán hàng thuần túy (Volume), bao nhiêu phần đến từ chính sách giá (Price), và bao nhiêu phần đến từ sự thay đổi tỷ trọng giữa các dòng sản phẩm (Mix).
   - Nhờ đó, người quản lý vùng có thể can thiệp ngay lập tức: Điều chỉnh lại trọng số hoa hồng cho nhân viên tư vấn, tập trung quảng bá sản phẩm lãi cao để cân bằng lại cơ cấu danh mục.
