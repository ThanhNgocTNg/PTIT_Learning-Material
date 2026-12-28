# Lesson 3: KPI Tree và hệ thống đo lường

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Cấu Trúc Cây KPI (KPI Tree) và Nguyên Tắc Phân Rã MECE

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa Cây chỉ số KPI (KPI Tree). Giải thích nguyên tắc MECE (Mutually Exclusive, Collectively Exhaustive) và vai trò của nguyên tắc này khi phân rã một chỉ số tài chính cấp cao thành các nhánh vận hành cấp dưới.

**Tiêu chí đánh giá (Rubric):**
- Định nghĩa đúng KPI Tree và cấu trúc phân tầng: 10 Điểm.
- Giải thích chuẩn xác bản chất của MECE (Không trùng lặp, Không bỏ sót): 15 Điểm.
- Trình bày vai trò của MECE trong mô hình hóa dữ liệu: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
- Cây chỉ số KPI (KPI Tree) là sơ đồ phân cấp trực quan mô tả mối quan hệ toán học và nhân quả giữa chỉ tiêu kinh doanh chiến lược cấp cao nhất (North Star Metric hoặc Lợi nhuận / Doanh thu) với các chỉ số đo lường hiệu suất vận hành ở các tầng nấc thấp hơn.
- Nguyên tắc MECE (Mutually Exclusive, Collectively Exhaustive):
  - Mutually Exclusive (Tương hỗ loại trừ - Không trùng lặp): Các nhánh chỉ số ở cùng một cấp độ phân tích không được chồng lấn lên nhau, đảm bảo mỗi biến số phản ánh một khía cạnh riêng biệt và không tính trùng kết quả.
  - Collectively Exhaustive (Tổng thể toàn diện - Không bỏ sót): Khi gộp tất cả các nhánh chỉ số ở cùng một cấp độ lại, chúng phải hợp thành 100% giá trị của chỉ số mẹ ở cấp trên, không để sót bất kỳ nhân tố tác động nào.

Vai trò của MECE trong xây dựng KPI Tree:
Nguyên tắc MECE biến một chỉ số trừu tượng thành một phương trình toán học chặt chẽ. Khi một chỉ số cấp cao biến động, người quản lý có thể đối chiếu ngay lập tức xem nhánh thành phần nào đang gây ra sự chênh lệch mà không sợ bị nhìn nhận phiến diện hoặc trùng lặp dữ liệu giữa các phòng ban.

---

### Câu 2: So Sánh Mô Hình Phân Rã DuPont và Phân Rã Theo Động Lực (Driver-based)

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích sự khác biệt giữa Mô hình phân rã tài chính DuPont (dựa trên Tỷ suất sinh lời trên vốn chủ sở hữu - ROE) và Phương pháp phân rã theo động lực kinh doanh (Driver-based KPI Tree). Khi nào doanh nghiệp nên ưu tiên sử dụng phương pháp nào?

**Tiêu chí đánh giá (Rubric):**
- Trình bày công thức và bản chất của mô hình DuPont: 10 Điểm.
- Trình bày cơ chế và bản chất của Driver-based KPI Tree: 10 Điểm.
- So sánh ưu nhược điểm và bối cảnh ứng dụng phù hợp của từng mô hình: 15 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Sự khác biệt giữa hai mô hình phân rã:
1. Mô hình Phân rã Tài chính DuPont:
   - Bản chất: Phân rã chỉ số tài chính tối thượng ROE thành tích số của 3 nhân tố: `ROE = Tỷ suất Lợi nhuận ròng (Net Profit Margin) x Vòng quay Tổng tài sản (Asset Turnover) x Đòn bẩy Tài chính (Financial Leverage)`.
   - Đặc điểm: Tiếp cận thuần túy từ góc độ kế toán tài chính, dựa trên các báo cáo tài chính định kỳ (Bảng cân đối kế toán, Báo cáo kết quả kinh doanh).
   - Ứng dụng: Rất phù hợp cho Ban điều hành cấp cao (HĐQT, CFO) và các nhà đầu tư để đánh giá hiệu quả sử dụng vốn tổng thể của doanh nghiệp. Tuy nhiên, mô hình này không chỉ ra được các hành động tác nghiệp cụ thể cho đội ngũ bán hàng hay vận hành cơ sở.
2. Mô hình Phân rã theo Động lực (Driver-based KPI Tree):
   - Bản chất: Phân rã doanh thu và chi phí thành các biến số vận hành thực tế tại hiện trường theo công thức: `Doanh thu = Lượng truy cập (Traffic) x Tỷ lệ chuyển đổi (CR) x Giá trị đơn hàng (AOV)`.
   - Đặc điểm: Tiếp cận từ hành vi khách hàng và quy trình công việc hàng ngày của từng nhân viên.
   - Ứng dụng: Phù hợp cho cấp quản lý vận hành, marketing, kinh doanh và đội ngũ BI vì nó gắn liền trực tiếp với các đòn bẩy hành động (ví dụ: muốn tăng doanh thu thì phải tăng traffic hay tăng AOV).

Doanh nghiệp kết hợp hiệu quả cả hai phương pháp bằng cách sử dụng DuPont ở cấp chiến lược tài chính của tập đoàn, sau đó chuyển giao các nhánh thành phần của DuPont thành các Driver-based KPI Tree cho từng khối ngành vận hành cụ thể.

---

### Câu 3: Thiết Lập Cây KPI Doanh Thu Chi Tiết cho Chuỗi Cửa Hàng Phúc Long

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Hãy xây dựng một Cây KPI Doanh thu hoàn chỉnh 3 cấp độ (Level 1, Level 2, Level 3) cho một cửa hàng trà và cà phê Phúc Long theo công thức nhân quả chuẩn xác. Chỉ rõ chủ thể chịu trách nhiệm (Metric Owner) cho các nhánh chỉ số ở Level 3.

**Tiêu chí đánh giá (Rubric):**
- Xây dựng chuẩn xác công thức toán học phân rã Doanh thu qua 3 cấp: 15 Điểm.
- Đảm bảo tính MECE và logic thực tế của ngành F&B: 10 Điểm.
- Xác định đúng Metric Owner và hành động cải thiện tương ứng: 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Cây KPI Doanh thu 3 Cấp độ chuẩn MECE cho Cửa hàng Phúc Long:

Level 1 (North Star Revenue):
`Tổng Doanh Thu = Tổng Số Lượng Đơn Hàng (Total Transactions) x Giá Trị Trung Bình Mỗi Đơn Hàng (Average Order Value - AOV)`

Level 2 (Phân rã Động lực Vận hành):
- Nhánh 1: `Tổng Số Lượng Đơn Hàng = Tổng Lượng Khách Tiếp Cận Cửa Hàng (Store Foot-traffic) x Tỷ Lệ Khách Quyết Định Mua Hàng (Conversion Rate)`
- Nhánh 2: `Giá Trị Trung Bình Mỗi Đơn Hàng (AOV) = Số Lượng Món Trung Bình Trên Đơn (Items Per Order - UPT) x Giá Bán Trung Bình Mỗi Món (Average Item Price - AIP)`

Level 3 (Chỉ số Tác nghiệp Chi tiết & Chủ thể Phụ trách):
- Nhánh 1.1: Store Foot-traffic phân rã thành Lượng khách vãng lai và Lượng khách hội viên trung thành.
  - Metric Owner: Trưởng bộ phận Marketing địa phương (Local Store Marketing Specialist).
- Nhánh 1.2: Conversion Rate phụ thuộc vào Tốc độ giải tỏa hàng đợi và Thời gian chờ order tại quầy.
  - Metric Owner: Cửa hàng trưởng (Store Manager).
- Nhánh 2.1: Items Per Order (UPT) phụ thuộc vào Tỷ lệ bán hàng gia tăng kèm bánh ngọt/đồ ăn nhẹ (Cross-selling Rate) và Tỷ lệ mời thêm topping/size lớn (Up-selling Rate).
  - Metric Owner: Trưởng ca thu ngân (Shift Supervisor).
- Nhánh 2.2: Average Item Price (AIP) phụ thuộc vào Cơ cấu món trong menu bán ra và Mức độ áp dụng voucher giảm giá trên mỗi ly.
  - Metric Owner: Chuyên viên Định giá & Phát triển Sản phẩm F&B (Product Manager).

Khi cửa hàng không đạt chỉ tiêu doanh số, Cửa hàng trưởng có thể nhìn ngay vào Cây KPI: Nếu Foot-traffic vẫn cao nhưng Conversion Rate giảm, vấn đề là do hàng đợi quá dài khiến khách bỏ đi; nếu UPT giảm, vấn đề là do nhân viên thu ngân quên không chào bán thêm bánh ngọt và upsize. Nhờ đó, việc điều hành trở nên cực kỳ chính xác và kịp thời.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.
