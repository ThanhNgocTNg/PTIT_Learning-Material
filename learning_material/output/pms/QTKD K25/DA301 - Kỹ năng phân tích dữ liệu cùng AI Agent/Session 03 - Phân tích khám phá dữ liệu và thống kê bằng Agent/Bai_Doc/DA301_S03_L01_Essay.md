# Lesson 1: Thiết kế EDA Workflow và lựa chọn phương pháp phân tích.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 4 giai đoạn chuẩn mực trong Quy trình phân tích khám phá dữ liệu (EDA Workflow) trong môi trường Agentic.

**Câu trả lời:**
Bốn giai đoạn trong Quy trình EDA Workflow bao gồm:
1. Giai đoạn 1 - Khảo sát cấu trúc & Kiểu dữ liệu (Data Profiling): Đọc cấu trúc lược đồ, kiểm đếm số dòng, số cột, đo lường tỷ lệ giá trị khuyết và phân loại chính xác từng trường thông tin thành biến định lượng hoặc biến phân loại.
2. Giai đoạn 2 - Phân tích đơn biến (Univariate Analysis): Khảo sát hình dạng phân phối của từng biến riêng lẻ, đo lường độ tập trung (Mean, Median), độ biến thiên (Standard Deviation, IQR) và độ lệch phân phối (Skewness).
3. Giai đoạn 3 - Phân tích đa biến & Mối quan hệ (Bivariate / Multivariate Analysis): Khảo sát mối liên kết giữa các cặp biến thông qua ma trận tương quan, bảng đối chiếu chéo giữa biến định tính và định lượng để nhận diện quy luật kết hợp.
4. Giai đoạn 4 - Tóm tắt phát hiện & Hình thành giả thuyết: Tổng hợp các phát hiện dị biệt và đóng gói thành các giả thuyết kinh doanh có thể kiểm chứng được bằng số liệu thực nghiệm.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu nguyên tắc lựa chọn chỉ số đo lường độ tập trung giữa Trung bình cộng (Mean) và Trung vị (Median) khi phân tích biến định lượng có phân phối lệch.

**Câu trả lời:**
Nguyên tắc lựa chọn:
1. Khi dữ liệu có phân phối chuẩn (đối xứng, hình chuông, không có giá trị ngoại lai cực đoan): Sử dụng Trung bình cộng (Mean) kết hợp với Độ lệch chuẩn (Standard Deviation) vì đại diện tốt cho toàn bộ tập dữ liệu và tận dụng được toàn bộ giá trị số học của các quan sát.
2. Khi dữ liệu có phân phối lệch mạnh (Skewed Distribution) hoặc xuất hiện các giá trị ngoại lai cực đoan (như một số ít khách hàng chi tiêu rất lớn): Bắt buộc sử dụng Trung vị (Median) kết hợp với Khoảng tứ phân vị (IQR). Trung vị là điểm cắt chia đôi tập dữ liệu nên không bị kéo lệch bởi các giá trị quá lớn hoặc quá nhỏ, phản ánh trung thực mức chi tiêu điển hình của đại đa số khách hàng.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân biệt phương pháp phân tích trực quan đối với biến phân loại định danh (Nominal) và biến phân loại thứ bậc (Ordinal).

**Câu trả lời:**
Sự phân biệt giữa hai kiểu biến phân loại:
1. Đối với biến phân loại định danh (Nominal Categorical): Các nhóm không có mối quan hệ thứ tự hơn kém (ví dụ: kênh bán hàng tại quán, mang đi, đặt qua ứng dụng). Phương pháp phân tích tập trung vào đo lường tỷ lệ phần trăm cơ cấu và yếu vị (Mode), biểu diễn bằng biểu đồ cột hoặc biểu đồ tròn không cần sắp xếp thứ tự cố định.
2. Đối với biến phân loại thứ bậc (Ordinal Categorical): Các nhóm có trật tự sắp xếp logic rõ ràng (ví dụ: hạng thành viên Bronze < Silver < Gold < Diamond). Phương pháp phân tích bắt buộc phải duy trì đúng trật tự thứ bậc trên biểu đồ thanh ngang hoặc bảng phân tầng, tính toán tỷ lệ tích lũy phân vị để quan sát sự chuyển dịch từ bậc thấp lên bậc cao.
