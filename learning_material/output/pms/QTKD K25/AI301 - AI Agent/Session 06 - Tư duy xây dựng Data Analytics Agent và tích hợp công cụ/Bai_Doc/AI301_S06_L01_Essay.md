# Lesson 1: Quy trình xây dựng Data Analytics Agent: Data Input – Cleaning – Analysis – Insight – Report.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày chi tiết 5 giai đoạn cốt lõi trong quy trình xây dựng Data Analytics Agent và nêu rõ sản phẩm đầu ra của từng giai đoạn.

**Câu trả lời:**
Năm giai đoạn cốt lõi trong quy trình xây dựng Data Analytics Agent bao gồm:
1. Data Input (Tiếp nhận & Xác thực Dữ liệu): Nạp dữ liệu thô từ nhiều nguồn khác nhau (CSV, Excel, API cơ sở dữ liệu), đối chiếu với lược đồ dữ liệu chuẩn (Schema Validation). Sản phẩm đầu ra là tập dữ liệu ban đầu đã được kiểm tra tính toàn vẹn kỹ thuật.
2. Data Cleaning (Làm sạch & Chuẩn hóa): Thực thi code lập trình để xử lý dữ liệu khuyết thiếu, loại bỏ các bản ghi trùng lặp, chuẩn hóa định dạng thời gian và số học. Sản phẩm đầu ra là tập dữ liệu sạch (Cleaned Dataset) kèm tệp nhật ký ghi vết làm sạch.
3. Data Analysis (Phân tích & Tính toán KPI): Sử dụng các script Python để tính toán chính xác các chỉ số tài chính, doanh thu, lợi nhuận và phân tích xu hướng tăng trưởng. Sản phẩm đầu ra là bảng tổng hợp các chỉ số KPI định lượng chuẩn xác.
4. Insight Generation (Trích xuất Tri thức & Nguyên nhân): Bộ não Agent phân tích các tương quan thống kê để giải thích nguyên nhân đằng sau sự biến động số liệu và nhận diện các cơ hội, rủi ro. Sản phẩm đầu ra là danh mục các tri thức sâu sắc và phát hiện nghiệp vụ then chốt.
5. Xuất bản Báo cáo Quản trị (Report Generation): Đóng gói toàn bộ kết quả thành báo cáo chuẩn hóa (thường là định dạng Markdown) gồm Tóm tắt điều hành, bảng số liệu, biểu đồ trực quan và kiến nghị hành động cụ thể. Sản phẩm đầu ra là file báo cáo quản trị hoàn chỉnh bàn giao cho ban lãnh đạo.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích sự khác biệt bản chất giữa Báo cáo Quản trị Động thông qua Dashboard tĩnh (như Power BI, Tableau) và Hệ thống Phân tích Dữ liệu Tự chủ (Data Analytics Agent).

**Câu trả lời:**
Sự khác biệt bản chất thể hiện ở 3 khía cạnh:
1. Tính tự chủ trong suy luận: Dashboard tĩnh chỉ đóng vai trò hiển thị trực quan các con số và biểu đồ theo các trục cố định được lập trình sẵn; người quản lý phải tự nhìn vào biểu đồ để suy đoán ý nghĩa. Ngược lại, Data Analytics Agent có năng lực nhận thức và suy luận, tự động đào sâu tìm kiếm nguyên nhân gốc rễ và diễn giải thành lời văn tự nhiên dễ hiểu.
2. Năng lực xử lý dữ liệu bất thường: Khi dữ liệu đầu vào xuất hiện lỗi hoặc cấu trúc thay đổi, Dashboard tĩnh thường bị lỗi hiển thị hoặc đưa ra con số sai mà không cảnh báo. Data Analytics Agent có bước Data Cleaning tự động phát hiện, cách ly bản ghi lỗi và ghi log cảnh báo minh bạch.
3. Đề xuất hành động kinh doanh: Dashboard tĩnh dừng lại ở việc phản ánh quá khứ và hiện tại; trong khi Data Analytics Agent có thể đưa ra các kiến nghị hành động cụ thể, dự báo kịch bản và thậm chí tự động kích hoạt các luồng công việc tiếp theo (như tạo đơn điều chuyển hàng tồn kho).

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Tại sao trong quy trình phân tích dữ liệu, việc giao toàn quyền tính toán số liệu cho mô hình ngôn ngữ lớn (tính nhẩm bằng prompt) lại là một sai lầm nghiêm trọng, và giải pháp kỹ thuật chuẩn mực là gì?

**Câu trả lời:**
Việc giao toàn quyền tính toán số học cho mô hình ngôn ngữ lớn (LLM) là một sai lầm nghiêm trọng vì: Bản chất của LLM là mô hình thống kê dự đoán từ ngữ tiếp theo dựa trên xác suất chuỗi văn bản, hoàn toàn không có bộ vi xử lý logic toán học nội tại. Khi tính toán các phép tính phức tạp (như tổng doanh thu hàng triệu dòng hoặc tỷ lệ tăng trưởng kép), LLM rất dễ sinh ra ảo giác số học (Hallucination), đưa ra các con số có vẻ hợp lý nhưng sai lệch hoàn toàn so với thực tế, gây nguy hiểm cho các quyết định kinh doanh.
Giải pháp kỹ thuật chuẩn mực là: Áp dụng nguyên tắc tách biệt giữa Lập luận (Reasoning) và Tính toán (Calculation). LLM đóng vai trò lên kế hoạch phân tích và sinh ra các đoạn mã lập trình (Python Scripts sử dụng thư viện Pandas/NumPy), sau đó môi trường runtime sẽ thực thi đoạn code này trực tiếp trên dữ liệu thật để thu về kết quả số học chính xác 100%. LLM chỉ tiếp nhận kết quả cuối cùng này để viết nhận xét và báo cáo.
