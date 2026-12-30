# Lesson 3: Quy trình Business Intelligence

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Quy trình BI 4 Giai đoạn Chuẩn Quốc tế

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày 4 giai đoạn chuẩn mực trong một Vòng đời Dự án Business Intelligence (Business Understanding, Data Engineering & ETL, Data Modeling & Analysis, Visualization & Decision Making). Nêu rõ mục tiêu và sản phẩm đầu ra chính của từng giai đoạn.

**Tiêu chí đánh giá (Rubric):**
- Kể tên và trình bày đúng thứ tự 4 giai đoạn: 10 Điểm.
- Nêu rõ mục tiêu và sản phẩm đầu ra (Deliverables) cụ thể của từng giai đoạn: 15 Điểm.
- Trình bày khoa học, chính xác: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Quy trình triển khai một dự án Business Intelligence chuẩn mực bao gồm 4 giai đoạn tuần tự và khép kín:
1. Giai đoạn 1: Thấu hiểu Nhu cầu Kinh doanh (Business Understanding)
   - Mục tiêu: Làm rõ bài toán kinh doanh của ban lãnh đạo, chuyển hóa nỗi đau vận hành thành các câu hỏi phân tích cụ thể, xác định các chỉ số đo lường cốt lõi (KPIs).
   - Sản phẩm đầu ra: Bản yêu cầu phân tích kinh doanh (Business Requirements Document - BRD) và Danh mục chỉ tiêu KPI chuẩn hóa.
2. Giai đoạn 2: Kỹ thuật Dữ liệu & Tích hợp (Data Engineering & ETL)
   - Mục tiêu: Thu thập dữ liệu từ các nguồn tác nghiệp khác nhau, thực hiện làm sạch dữ liệu lỗi, chuyển đổi và nạp vào Kho dữ liệu tập trung.
   - Sản phẩm đầu ra: Quy trình đường ống dữ liệu (ETL / ELT Pipeline) hoạt động tự động và Kho dữ liệu (Data Warehouse / Data Mart) đạt chuẩn chất lượng.
3. Giai đoạn 3: Mô hình hóa & Phân tích Dữ liệu (Data Modeling & Analysis)
   - Mục tiêu: Thiết lập các bảng sự kiện (Fact Table) và bảng chiều (Dimension Table), tạo lập các mối quan hệ (Relationships) và xây dựng các độ đo tính toán nghiệp vụ (DAX / SQL Measures).
   - Sản phẩm đầu ra: Mô hình dữ liệu phân tích (Star Schema / Snowflake Schema) và tập hợp các chỉ số sẵn sàng phục vụ báo cáo.
4. Giai đoạn 4: Trực quan hóa & Ban hành Quyết định (Visualization & Decision Support)
   - Mục tiêu: Thiết kế bảng điều khiển thông tin (Dashboard) trực quan, truyền tải các phát hiện quan trọng (Insights) và đề xuất phương án hành động cụ thể cho người ra quyết định.
   - Sản phẩm đầu ra: Dashboard quản trị tương tác và Bản khuyến nghị hành động kinh doanh (Business Recommendation).

---

### Câu 2: So sánh Quy trình ETL Truyền Thống và ELT Hiện Đại

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân biệt hai phương pháp tích hợp dữ liệu ETL (Extract - Transform - Load) và ELT (Extract - Load - Transform). Sự bùng nổ của công nghệ điện toán đám mây (Cloud Data Warehousing) đã tạo ra sự chuyển dịch từ ETL sang ELT như thế nào?

**Tiêu chí đánh giá (Rubric):**
- Nêu rõ cơ chế và trình tự xử lý của ETL và ELT: 15 Điểm.
- Phân tích nguyên nhân chuyển dịch nhờ sức mạnh của Cloud Data Warehouse (tốc độ nạp dữ liệu, khả năng lưu trữ dữ liệu thô, tính linh hoạt): 15 Điểm.
- Trình bày logic, lập luận rõ ràng: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Sự khác biệt cốt lõi giữa ETL và ELT:
- Quy trình ETL (Extract - Transform - Load): Dữ liệu được trích xuất từ các hệ thống nguồn (Extract), sau đó được đưa vào một máy chủ trung gian (Staging Server) để xử lý, làm sạch, định dạng theo logic kinh doanh (Transform), và cuối cùng mới được nạp vào Kho dữ liệu (Load). Phương pháp này ra đời trong thời kỳ chi phí lưu trữ phần cứng còn đắt đỏ và năng lực tính toán của kho dữ liệu truyền thống có hạn.
- Quy trình ELT (Extract - Load - Transform): Dữ liệu sau khi trích xuất (Extract) sẽ được nạp trực tiếp toàn bộ dữ liệu thô vào Kho dữ liệu đám mây (Load), sau đó quá trình chuyển đổi, làm sạch và tổng hợp dữ liệu (Transform) sẽ được thực hiện trực tiếp bên trong kho dữ liệu bằng sức mạnh tính toán song song phân tán.

Sự chuyển dịch từ ETL sang ELT trong kỷ nguyên Cloud Data Warehouse (Snowflake, BigQuery, AWS Redshift) diễn ra vì các lợi thế vượt trội:
Thứ nhất, Tốc độ nạp dữ liệu cực nhanh: ELT không bị nghẽn cổ chai tại máy chủ trung gian vì dữ liệu thô được đổ thẳng vào hồ lưu trữ đám mây với dung lượng gần như vô hạn.
Thứ hai, Bảo toàn nguyên vẹn dữ liệu gốc (Raw Data Preservation): Trong ETL truyền thống, nếu logic chuyển đổi bị sai thì dữ liệu gốc có nguy cơ bị biến dạng hoặc mất mát. Trong ELT, dữ liệu thô luôn được lưu giữ nguyên bản, cho phép đội ngũ phân tích chạy lại hoặc thay đổi logic nghiệp vụ bất cứ lúc nào.
Thứ ba, Tận dụng sức mạnh xử lý phân tán: Các nền tảng đám mây hiện đại cho phép mở rộng quy mô tính toán (Auto-scaling) trong vài giây để xử lý hàng tỷ dòng dữ liệu với chi phí tối ưu.

---

### Câu 3: Khắc Phục Sai Lầm Bỏ Qua Bước Business Understanding trong Dự Án BI

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Một sai lầm phổ biến của các kỹ sư phân tích là vội vã kết nối dữ liệu và vẽ biểu đồ thật đẹp mắt trước khi tìm hiểu kỹ bài toán của Ban Giám đốc. Dựa trên quy trình BI chuẩn mực và thực tiễn triển khai tại các doanh nghiệp công nghệ như Grab, hãy làm rõ những tổn thất nghiêm trọng khi bỏ qua bước Business Understanding và đề xuất giải pháp kiểm soát.

**Tiêu chí đánh giá (Rubric):**
- Chỉ ra các tổn thất khi bỏ qua Business Understanding (Dashboard bị bỏ rơi, không gắn với quyết định, tốn kém công sức): 15 Điểm.
- Phân tích quy trình phỏng vấn stakeholder và chuẩn hóa BRD trước khi động vào dữ liệu: 15 Điểm.
- Đúc kết nguyên lý hành động: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Hệ quả nghiêm trọng khi bỏ qua bước Thấu hiểu Kinh doanh (Business Understanding):
1. Bảng điều khiển bị bỏ xơ xác (Dashboard Abandonment): Đội ngũ kỹ thuật tốn hàng trăm giờ phát triển các biểu đồ phức tạp nhưng không người quản lý nào sử dụng, vì các chỉ số được vẽ ra không trả lời các câu hỏi thực tế mà ban giám đốc quan tâm.
2. Đo lường nhầm chỉ số bề nổi (Vanity Metrics): Thay vì tập trung vào các chỉ số thúc đẩy lợi nhuận hay chất lượng dịch vụ (như Tỷ lệ hoàn thành đơn, Tỷ lệ tài xế hoạt động), báo cáo lại chỉ trình bày lượt tải ứng dụng hay số lượt xem trang, tạo ra cảm giác thành công ảo.
3. Tổn thất chi phí và thời gian làm lại: Khi trình diễn sản phẩm cuối cùng, lãnh đạo phản hồi "Đây không phải điều tôi cần", buộc toàn bộ quy trình ETL, mô hình hóa dữ liệu phải đập đi xây lại từ đầu.

Giải pháp kiểm soát và chuẩn hóa:
- Luôn khởi động dự án bằng buổi phỏng vấn nhu cầu chuyên sâu (Stakeholder Interview) để làm rõ: Quyết định quan trọng nhất mà anh/chị cần đưa ra vào sáng thứ Hai hàng tuần là gì? Chỉ số nào nếu biến động vượt ngưỡng sẽ khiến anh/chị phải triệu tập cuộc họp khẩn cấp?
- Văn bản hóa bằng Bản yêu cầu phân tích kinh doanh (BRD) với các tiêu chí thành công đo lường được trước khi viết bất kỳ dòng mã truy vấn dữ liệu nào.
- Phối hợp chặt chẽ giữa Chuyên viên Phân tích Nghiệp vụ (BA) và Kỹ sư Dữ liệu (DE) để đảm bảo mô hình kỹ thuật phục vụ tuyệt đối cho chiến lược vận hành của tổ chức.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.
