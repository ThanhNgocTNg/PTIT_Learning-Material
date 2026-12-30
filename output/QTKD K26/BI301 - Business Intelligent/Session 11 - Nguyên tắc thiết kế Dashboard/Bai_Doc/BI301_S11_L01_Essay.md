# Lesson 1: Dashboard và nhu cầu của người sử dụng

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Phân Biệt 3 Nhóm Dashboard Quản Trị theo Stephen Few

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa và đặc điểm của 3 nhóm Dashboard kinh điển theo phân loại của chuyên gia trực quan hóa dữ liệu Stephen Few: Dashboard Chiến lược (Strategic Dashboard), Dashboard Phân tích (Analytical Dashboard) và Dashboard Vận hành (Operational Dashboard). Nêu rõ đối tượng sử dụng chính và tần suất cập nhật dữ liệu của từng loại.

**Tiêu chí đánh giá (Rubric):**
- Định nghĩa đúng và đủ 3 loại Dashboard: 15 Điểm.
- Chỉ rõ đối tượng người dùng, mục tiêu ra quyết định và tần suất cập nhật dữ liệu tương ứng: 10 Điểm.
- Trình bày có cấu trúc, khoa học: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Phân loại 3 nhóm Dashboard quản trị theo Stephen Few:
1. Dashboard Chiến lược (Strategic / Executive Dashboard):
   - Mục tiêu: Cung cấp bức tranh toàn cảnh cấp cao về sức khỏe tổng thể của doanh nghiệp và tiến độ thực hiện các mục tiêu chiến lược dài hạn.
   - Đối tượng người dùng: Ban điều hành cấp cao (HĐQT, CEO, Tổng giám đốc, CFO).
   - Đặc điểm: Thiết kế cực kỳ cô đọng, chỉ tập trung vào các KPI cốt lõi cấp cao nhất (North Star, Doanh thu, Lợi nhuận, Tăng trưởng thị phần), biểu đồ xu hướng lớn, tối giản các bộ lọc phức tạp.
   - Tần suất cập nhật: Hàng tháng, hàng quý hoặc hàng tuần.
2. Dashboard Phân tích (Analytical Dashboard):
   - Mục tiêu: Hỗ trợ người dùng đào sâu dữ liệu, khám phá nguyên nhân của sự biến động, đối chiếu đa chiều và nhận diện các mẫu hình ẩn (Patterns).
   - Đối tượng người dùng: Giám đốc khối nghiệp vụ, Trưởng phòng kinh doanh, Chuyên viên phân tích dữ liệu (Business Analysts).
   - Đặc điểm: Tích hợp nhiều công cụ tương tác mạnh mẽ (bộ lọc cắt lớp, drill-down, so sánh kỳ, phân tích chênh lệch). Dữ liệu có tính lịch sử dài hạn kết hợp chi tiết trung gian.
   - Tần suất cập nhật: Hàng ngày hoặc hàng tuần.
3. Dashboard Vận hành (Operational Dashboard):
   - Mục tiêu: Theo dõi sát sao các hoạt động tác nghiệp tức thời tại hiện trường, nhanh chóng phát hiện các sự cố bất thường để can thiệp trong vài phút hoặc vài giờ.
   - Đối tượng người dùng: Cửa hàng trưởng, Giám sát ca vận hành, Quản lý kho, Trưởng nhóm tổng đài CSKH.
   - Đặc điểm: Hiển thị trạng thái thời gian thực, có các tín hiệu cảnh báo màu sắc nổi bật khi chỉ số vượt ngưỡng cho phép (Alerts).
   - Tần suất cập nhật: Thời gian thực (Real-time), từng phút hoặc từng giờ.

---

### Câu 2: Sai Lầm Khi Thiết Kế 'Một Dashboard Dùng Cho Tất Cả Mọi Người'

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích những hệ lụy tiêu cực khi đội ngũ BI cố gắng nhồi nhét tất cả các chỉ số của toàn bộ công ty vào một Dashboard duy nhất cho tất cả các cấp bậc sử dụng (Bẫy One-size-fits-all). Làm thế nào phương pháp Chân dung Người dùng (User Persona) giúp giải quyết vấn đề này?

**Tiêu chí đánh giá (Rubric):**
- Chỉ ra ít nhất 3 hệ lụy nghiêm trọng của bẫy One-size-fits-all Dashboard (quá tải thông tin, suy giảm hiệu năng, không ai dùng): 15 Điểm.
- Phân tích vai trò và quy trình xây dựng User Persona cho từng nhóm đối tượng stakeholder: 15 Điểm.
- Văn phong mạch lạc, tính thực tiễn cao: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Hệ lụy của bẫy 'Một Dashboard Dùng Cho Tất Cả' (The One-Size-Fits-All Trap):
1. Quá tải nhận thức (Cognitive Information Overload): Khi một màn hình chứa hàng chục biểu đồ, hàng trăm con số của cả phòng Marketing, Bán hàng, Tài chính, Kho vận; người dùng sẽ bị choáng ngợp và mất phương hướng, không biết đâu là thông tin trọng tâm phục vụ quyết định của mình.
2. Không phục vụ tốt bất kỳ ai: Đối với Tổng giám đốc, Dashboard quá thừa thãi các chi tiết vụn vặt tác nghiệp; đối với Nhân viên vận hành, Dashboard lại thiếu các thông tin cụ thể để xử lý đơn hàng hàng ngày. Cuối cùng, không ai muốn sử dụng sản phẩm này.
3. Suy giảm hiệu năng kỹ thuật: Bảng điều khiển chứa quá nhiều truy vấn dữ liệu phức tạp trên cùng một trang sẽ tải cực kỳ chậm chạp, gây ức chế cho người dùng.

Giải quyết bằng Phương pháp Chân dung Người dùng (User Persona):
Đội ngũ BI chuyên nghiệp luôn bắt đầu bằng việc phác họa chân dung người dùng trước khi vẽ biểu đồ:
- Xác định rõ vai trò và bối cảnh sử dụng: Họ mở Dashboard vào lúc nào? Trên máy tính bàn màn hình lớn hay trên điện thoại di động khi đang di chuyển ngoài đường?
- Xác định 'Nỗi đau' và Quyết định cốt lõi: Quyết định quan trọng nhất mà họ cần ban hành dựa vào Dashboard này là gì? (Ví dụ: Giám đốc chuỗi nhà thuốc cần quyết định điều chuyển thuốc tồn kho giữa các quận; Cửa hàng trưởng cần biết hôm nay ca nào thiếu nhân sự).
- May đo giao diện phù hợp: Thiết kế các phân hệ Dashboard riêng biệt được cá nhân hóa theo đúng thẩm quyền và nhu cầu của từng nhóm chức danh.

---

### Câu 3: Thiết Kế Hệ Thống 3 Tầng Dashboard cho Chuỗi Dược Phẩm Pharmacity

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Áp dụng cho chuỗi bán lẻ dược phẩm Pharmacity với mạng lưới gần 1.000 nhà thuốc toàn quốc, hãy phác thảo cấu trúc và chỉ số đặc thù cho Hệ thống 3 Tầng Dashboard phục vụ 3 nhóm đối tượng: (1) Tổng Giám Đốc (CEO); (2) Giám Đốc Ngành Hàng Dược Phẩm (Category Manager); (3) Dược Sĩ Trưởng Cửa Hàng (Store Pharmacist Manager).

**Tiêu chí đánh giá (Rubric):**
- Đề xuất đúng bản chất và chỉ số phù hợp cho Dashboard Chiến lược của CEO: 10 Điểm.
- Đề xuất đúng bản chất và chỉ số phù hợp cho Dashboard Phân tích của Category Manager: 10 Điểm.
- Đề xuất đúng bản chất và chỉ số phù hợp cho Dashboard Vận hành của Store Manager: 10 Điểm.
- Thể hiện sự hiểu biết sâu sắc về đặc thù ngành bán lẻ dược phẩm: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Thiết kế Hệ thống 3 Tầng Dashboard tại chuỗi Pharmacity:

1. Tầng 1: Dashboard Chiến lược (Dành cho Tổng Giám Đốc - CEO)
   - Mục tiêu: Giám sát toàn diện doanh thu, lợi nhuận và tốc độ mở rộng mạng lưới nhà thuốc.
   - Các chỉ số cốt lõi:
     - Tăng trưởng Doanh thu Toàn quốc & Tăng trưởng Cửa hàng Tương đương (SSSG).
     - Biên Lợi nhuận Ròng (Net Profit Margin) và EBITDA.
     - Số lượng Nhà thuốc Hoạt động có lãi / Tổng số nhà thuốc hiện hữu.
     - Doanh thu Trung bình trên mỗi Mét vuông sàn bán lẻ (Sales per Sqm).
   - Thiết kế: Tối giản, dạng thẻ KPI lớn kết hợp biểu đồ đường xu hướng năm, cập nhật định kỳ sáng thứ Hai hàng tuần.

2. Tầng 2: Dashboard Phân tích (Dành cho Giám Đốc Ngành Hàng - Category Manager)
   - Mục tiêu: Phân tích hiệu quả kinh doanh của các nhóm thuốc và thực phẩm chức năng, tối ưu hóa cơ cấu sản phẩm (Product Mix).
   - Các chỉ số cốt lõi:
     - Doanh thu và Tỷ suất Lợi nhuận Gộp theo từng Nhóm bệnh (Tim mạch, Hô hấp, Tiêu hóa, Da liễu, Chăm sóc sắc đẹp).
     - Tỷ lệ đóng góp của Thuốc Nhãn riêng (Private Label) so với Thuốc của các hãng Dược phẩm lớn.
     - Phân tích Vòng quay Hàng tồn kho (Inventory Turnover) và Tỷ lệ Hàng sắp hết hạn sử dụng (Near-expiry Stock) theo từng kho vùng.
   - Thiết kế: Đầy đủ các bộ lọc Slicer theo Thương hiệu, Nhà cung cấp, Vùng địa lý, kèm biểu đồ phân tán ma trận BCG để quản lý danh mục sản phẩm.

3. Tầng 3: Dashboard Vận hành (Dành cho Dược Sĩ Trưởng Cửa Hàng - Store Pharmacist)
   - Mục tiêu: Điều hành ca làm việc hàng ngày, đảm bảo không đứt gãy nguồn hàng thuốc kê đơn và nâng cao chất lượng tư vấn của dược sĩ.
   - Các chỉ số cốt lõi:
     - Tiến độ hoàn thành Chỉ tiêu Doanh số ngày của cửa hàng (Actual vs Daily Target).
     - Cảnh báo Danh mục Thuốc thiết yếu bị Đứt hàng (Out-of-Stock Alert) cần đặt hàng gấp từ kho tổng.
     - Số lượng đơn thuốc kê đơn (Prescription Orders) đã phục vụ trong ca.
     - Tỷ lệ khách hàng mua kèm sản phẩm phụ trợ (Attach Rate / Basket Size) theo từng nhân viên bán thuốc.
   - Thiết kế: Giao diện trực quan trên màn hình máy POS thu ngân hoặc máy tính bảng, dữ liệu làm mới mỗi 15 phút, các thuốc hết hàng hiện cảnh báo màu đỏ khẩn cấp.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.
