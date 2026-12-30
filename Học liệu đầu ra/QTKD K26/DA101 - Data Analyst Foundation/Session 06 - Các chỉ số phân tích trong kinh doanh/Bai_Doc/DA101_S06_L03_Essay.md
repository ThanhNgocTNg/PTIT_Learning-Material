# Câu hỏi tự luận: Tư duy phân tích dữ liệu kinh doanh

## Danh sách câu hỏi tự luận

### Câu 1: Ba góc nhìn cốt lõi trong tư duy phân tích dữ liệu kinh doanh
**Câu hỏi:** Hãy trình bày ba góc nhìn cốt lõi trong tư duy phân tích dữ liệu kinh doanh gồm So sánh, Phân tích xu hướng và Phân tích cơ cấu.
**Câu trả lời:** Ba góc nhìn cốt lõi gồm: (1) Tư duy so sánh (Comparison): đặt chỉ số bên cạnh một mốc chuẩn như mục tiêu KPI, khu vực khác hoặc kỳ trước để đánh giá mức độ tốt hay kém; (2) Phân tích xu hướng (Trend Analysis): theo dõi biến động của chỉ số liên tục theo trục thời gian (ngày, tuần, tháng, quý) để nhận diện đà tăng trưởng hay tính mùa vụ; (3) Phân tích cơ cấu (Composition Analysis): tính tỷ lệ phần trăm đóng góp của từng phân khúc hoặc nhóm sản phẩm trong tổng thể để xác định nhóm trụ cột.

### Câu 2: Phân biệt hàm COUNT và hàm COUNTA trong nhóm hàm tổng hợp cơ bản
**Câu hỏi:** Nêu chức năng của các hàm `SUM`, `AVERAGE`, `COUNT` và chỉ ra điểm khác biệt giữa hàm `COUNT` và hàm `COUNTA` trên Google Sheets.
**Câu trả lời:** Hàm `SUM` dùng để cộng tổng các giá trị số trong vùng chọn; hàm `AVERAGE` tính giá trị trung bình cộng của các ô chứa số; hàm `COUNT` chỉ đếm các ô chứa kiểu dữ liệu Số (Number hoặc Date). Điểm khác biệt là hàm `COUNTA` đếm tất cả các ô không bị bỏ trống (bao gồm cả văn bản như mã đơn hàng, tên khách hàng và số), còn `COUNT` sẽ trả về 0 nếu áp dụng lên cột chứa văn bản.

### Câu 3: Điểm khác biệt cú pháp giữa hàm SUMIF và hàm SUMIFS
**Câu hỏi:** Hãy nêu sự khác nhau về chức năng và vị trí tham số `sum_range` (vùng tính tổng) giữa hàm `SUMIF` và hàm `SUMIFS` trên Google Sheets.
**Câu trả lời:** Hàm `SUMIF` dùng để tính tổng theo duy nhất 1 điều kiện với cú pháp `=SUMIF(criteria_range, criterion, [sum_range])`, trong đó vùng tính tổng nằm ở vị trí cuối cùng. Hàm `SUMIFS` dùng để tính tổng thỏa mãn đồng thời từ 1 đến nhiều điều kiện với cú pháp `=SUMIFS(sum_range, range1, crit1, range2, crit2, ...)`, trong đó vùng tính tổng bắt buộc đặt ở vị trí đầu tiên và tất cả các vùng tham chiếu phải có kích thước bằng nhau.
