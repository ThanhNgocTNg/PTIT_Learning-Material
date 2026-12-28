# Lesson 3: Thiết kế Dashboard Wireframe

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Quy Tắc Đọc F-Pattern và Z-Pattern trên Giao Diện Dashboard

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày nguyên lý quét mắt theo Mẫu hình chữ F (F-Pattern) và Mẫu hình chữ Z (Z-Pattern) của người dùng khi tiếp cận một trang thông tin. Nêu rõ cách bố trí các thành phần thông tin quan trọng nhất tương ứng với các 'Khu vực vàng' trên màn hình Dashboard.

**Tiêu chí đánh giá (Rubric):**
- Định nghĩa đúng cơ chế quét mắt F-pattern và Z-pattern: 15 Điểm.
- Xác định chính xác 'Khu vực vàng' (Top-left / Góc trên bên trái) trên Dashboard: 10 Điểm.
- Văn phong chuẩn xác, rõ ràng: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Các nghiên cứu theo dõi chuyển động mắt (Eye-tracking studies) của tập đoàn Nielsen Norman Group chỉ ra rằng hành vi đọc thông tin trên màn hình kỹ thuật số tuân theo các quy luật thị giác tự nhiên:
1. Mẫu hình quét chữ Z (Z-Pattern):
   - Thường xuất hiện trên các trang giao diện có bố cục trực quan thoáng đạt: Mắt người bắt đầu từ góc trên cùng bên trái, quét ngang sang góc trên cùng bên phải, sau đó quét chéo xuống góc dưới bên trái và cuối cùng quét ngang sang góc dưới bên phải.
2. Mẫu hình quét chữ F (F-Pattern):
   - Thường xuất hiện trên các trang chứa nhiều văn bản hoặc bảng số liệu dày đặc: Người xem đọc dòng đầu tiên trên cùng từ trái sang phải, sau đó quét mắt xuống dòng tiếp theo nhưng chỉ đọc một đoạn ngắn hơn, và cuối cùng quét dọc xuống mép trái màn hình để tìm từ khóa nổi bật.

Cách bố trí các 'Khu vực vàng' trên Dashboard:
- Góc trên cùng bên trái (Top-Left Corner - Vị trí kim cương): Là điểm đầu tiên mắt người chạm vào. Đây là nơi bắt buộc phải đặt các chỉ số cốt lõi tối thượng (North Star Metric, Doanh thu tổng, Lợi nhuận) dưới dạng các thẻ KPI Card lớn, rõ ràng.
- Nửa trên màn hình (Above the Fold): Bố trí các biểu đồ xu hướng lớn thể hiện sự tiến triển theo thời gian (Trend Line Chart) và các cảnh báo nguy cấp.
- Nửa dưới màn hình: Dành cho các phân tích chi tiết, bảng kê danh sách Top/Bottom và các trường dữ liệu sâu phục vụ tra cứu khi người dùng chủ động cuộn trang.
Tuyệt đối không giấu các chỉ số sống còn xuống góc dưới bên phải màn hình.

---

### Câu 2: Quy Tắc 5 Giây (5-Second Rule) và Dòng Chảy Thông Tin Chuẩn Mực

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Giải thích Quy tắc 5 giây (The 5-Second Rule) trong đánh giá hiệu quả thiết kế Dashboard. Phân tích Dòng chảy Thông tin 4 Tầng chuẩn mực: Tổng quan (Overview) -> Vấn đề / Cơ hội (Problem) -> Phân rã cấu trúc (Breakdown) -> Chi tiết tác nghiệp (Detail).

**Tiêu chí đánh giá (Rubric):**
- Giải thích chuẩn xác bản chất của Quy tắc 5 giây: 10 Điểm.
- Phân tích chi tiết dòng chảy logic 4 tầng thông tin: 15 Điểm.
- Trình bày mạch lạc, tính logic chặt chẽ: 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Quy tắc 5 Giây (The 5-Second Rule):
Một Dashboard được xem là thiết kế thành công nếu một người quản lý nhìn vào trang màn hình đó trong vòng đúng 5 giây có thể trả lời ngay lập tức 3 câu hỏi sống còn:
1. Doanh nghiệp hiện đang hoạt động Tốt hay Xấu?
2. Chỉ số nào đang bị lệch chuẩn nghiêm trọng nhất?
3. Cần phải tập trung sự chú ý vào đâu ngay lúc này?
Nếu sau 5 giây mà người dùng vẫn phải loay hoay tìm kiếm hoặc hỏi "Số này nghĩa là gì?", bảng điều khiển đó đã thất bại về mặt thiết kế giao diện.

Dòng chảy thông tin 4 Tầng chuẩn mực (Information Architecture Flow):
Để đạt được Quy tắc 5 giây, Dashboard cần tổ chức theo dòng chảy từ trừu tượng đến cụ thể từ trên xuống dưới:
- Tầng 1: Tổng quan (Overview): Đặt ở hàng trên cùng. Bao gồm từ 3 đến 5 thẻ KPI cô đọng hiển thị giá trị hiện tại, độ lệch so với mục tiêu và tỷ lệ tăng trưởng.
- Tầng 2: Vấn đề & Cơ hội (Problem / Exception Identification): Đặt ở vị trí trung tâm. Sử dụng biểu đồ đường hoặc biểu đồ chênh lệch để chỉ ra ngay lập tức xu hướng suy giảm hoặc đột phá bất thường theo thời gian.
- Tầng 3: Phân rã Cấu trúc (Breakdown): Đặt ở phần giữa dưới. Bóc tách chỉ số tổng quan theo các chiều nghiệp vụ cốt lõi (theo Dòng sản phẩm, theo Khu vực địa lý, theo Kênh bán hàng) để xác định driver tạo ra biến động.
- Tầng 4: Chi tiết Tác nghiệp (Granular Detail): Đặt ở góc đáy. Bảng dữ liệu chi tiết danh sách từng chi nhánh, từng mã giao dịch cá biệt, hỗ trợ tính năng click chọn để xuất dữ liệu khi cần điều tra sâu.

---

### Câu 3: Phác Thảo Wireframe Dashboard Giám Sát Cung Ứng Thuốc tại Pharmacity

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Hãy thiết kế một bản phác thảo cấu trúc khung xương (Wireframe Layout) chi tiết cho Màn hình Giám sát Cung ứng và Tồn kho Thuốc thiết yếu tại Pharmacity. Mô tả cụ thể bố cục chia khối (Grid Layout), loại biểu đồ và tương tác của từng khối để phục vụ Giám đốc Chuỗi Cung ứng.

**Tiêu chí đánh giá (Rubric):**
- Thiết kế bố cục chuẩn lưới (Grid System) rõ ràng, khoa học: 10 Điểm.
- Phân bổ đầy đủ 4 tầng thông tin (KPI cards, biểu đồ xu hướng, biểu đồ phân rã, bảng chi tiết): 15 Điểm.
- Các chỉ số và tương tác phù hợp tuyệt đối với bài toán chuỗi cung ứng dược phẩm: 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Phác thảo cấu trúc Wireframe Màn hình Giám sát Cung ứng Thuốc Pharmacity:

Bố cục tổng thể: Chia theo hệ thống lưới tiêu chuẩn 12 cột (12-column Grid) gồm 3 hàng chính:

- Khối Thanh điều hướng & Bộ lọc trên cùng (Top Filter Bar - Toàn chiều ngang):
  - Chứa Bộ lọc Ngày, Bộ lọc Kho Tổng (Miền Bắc, Miền Nam), Bộ lọc Nhóm Bệnh và Bộ lọc Nhà Cung Cấp.

- Hàng 1 (Tầng Tổng quan - Chiều cao 15% màn hình):
  - 4 Thẻ KPI Card chuẩn mực (mỗi thẻ chiếm 3 cột lưới):
    - Thẻ 1: Tỷ lệ Sẵn có Hàng tại Nhà thuốc (In-Stock Rate): Đạt 96.8% (Mục tiêu: 98.0%, màu vàng cảnh báo).
    - Thẻ 2: Số Lượng Mã Thuốc Thiết yếu Đang Hết Hàng (Critical Stock-outs): 18 SKU (Tăng 4 SKU so với hôm qua, màu đỏ).
    - Thẻ 3: Giá trị Tồn kho Toàn hệ thống (Total Inventory Value): 420 tỷ VNĐ (Thời gian quay vòng tồn kho: 38 ngày).
    - Thẻ 4: Giá trị Hàng Cận Date dưới 6 tháng (Near-expiry Value): 8.2 tỷ VNĐ (Giảm 12% MoM, màu xanh).

- Hàng 2 (Tầng Nhận diện Vấn đề & Phân rã - Chiều cao 50% màn hình):
  - Khối Trái (Chiếm 7 cột lưới): Biểu đồ Kết hợp Cột & Đường (Combo Chart): Thể hiện biến động Tỷ lệ Đứt hàng (Stock-out Rate) theo 12 tuần gần nhất đối chiếu với Đường ngưỡng an toàn 2%. Giúp giám đốc phát hiện xu hướng đứt hàng đang gia tăng trong 3 tuần qua.
  - Khối Phải (Chiếm 5 cột lưới): Biểu đồ Thanh Nằm Ngang (Horizontal Bar Chart): Top 5 Nhóm Dược phẩm có tỷ lệ hết hàng cao nhất (Đứng đầu: Thuốc kháng sinh đường hô hấp trẻ em, chiếm 42% tổng lượng đơn thiếu hàng).

- Hàng 3 (Tầng Chi tiết & Hành động - Chiều cao 35% màn hình):
  - Khối Toàn chiều ngang (Chiếm 12 cột lưới): Bảng dữ liệu tra cứu tương tác (Interactive Data Table) liệt kê chi tiết 18 SKU đang đứt hàng: Cột gồm `Mã thuốc, Tên hoạt chất, Nhà sản xuất, Tồn kho kho tổng, Số nhà thuốc đang thiếu hàng, Thời gian hàng nhập cảng dự kiến`. Bảng có tính năng nhấp vào dòng để kích hoạt lệnh điều chuyển hàng khẩn cấp giữa các kho.

Bản phác thảo Wireframe này đảm bảo người lãnh đạo chuỗi cung ứng nắm bắt được nguy cơ thiếu thuốc trong 5 giây đầu tiên và có đầy đủ công cụ điều tra chi tiết để ban hành quyết định xử lý ngay trên một màn hình duy nhất.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.
