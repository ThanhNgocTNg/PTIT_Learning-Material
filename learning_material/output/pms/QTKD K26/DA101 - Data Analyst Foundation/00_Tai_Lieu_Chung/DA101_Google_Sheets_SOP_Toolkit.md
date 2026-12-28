# DA101 — Cẩm nang Thao tác Chuẩn trên Google Sheets (Google Sheets SOP Toolkit)

Tài liệu này cung cấp hướng dẫn thao tác từng bước (Standard Operating Procedure — SOP) trên giao diện **Google Sheets** cho toàn bộ các kỹ thuật học và thực hành trong học phần **DA101 - Data Analyst Foundation**.

---

## SOP 01: Nhập tệp CSV và Tổ chức Bảng dữ liệu Chuẩn (Session 02 – 03)
1. Mở Google Sheets mới tại `sheets.new`, đặt tên tệp theo quy chuẩn: `DA101_S[XX]_[HoTen]_[MaSV]`.
2. Chọn **File (Tệp) → Import (Nhập) → Upload (Tải lên)**, chọn tệp `.csv` từ thư mục `Datasets/`.
3. Trong hộp thoại thiết lập nhập:
   - *Import location:* Chọn **Replace current sheet** (Thay thế trang tính hiện tại).
   - *Separator type:* Chọn **Detect automatically** (hoặc **Comma**).
   - *Convert text to numbers, dates, and formulas:* Chọn **No** nếu bài yêu cầu giữ nguyên dữ liệu thô để tự nhận diện và làm sạch lỗi định dạng; chọn **Yes** nếu dữ liệu đã chuẩn hóa.
4. Đổi tên tab gốc thành `01_Raw_Data` và **nhân bản** (`Duplicate`) thành `02_Clean_Data` để thao tác làm sạch (tuyệt đối không sửa đè trực tiếp lên dữ liệu gốc).
5. **Nguyên tắc cố định tiêu đề & định dạng bảng chuẩn:**
   - Dòng 1 là duy nhất 1 dòng tiêu đề (`Header`), không gộp ô (`Merge cells`), không chèn dòng trống giữa bảng.
   - Chọn **View (Xem) → Freeze (Cố định) → 1 row** để giữ tiêu đề khi cuộn trang.

---

## SOP 02: Làm sạch Dữ liệu Cơ bản (Session 02 – 03)
*Thứ tự làm sạch chuẩn: Sao lưu Raw Data → TRIM & Chuẩn hóa danh mục (Ctrl + H) → Remove Duplicates → Lọc & Xử lý ô trống/ngoại lai → Conditional Formatting & Data Validation.*
1. **Xóa khoảng trắng & Đồng bộ danh mục (Trim whitespace & Find and Replace):**
   - Chọn cột văn bản → **Data → Data cleanup → Trim whitespace** để xóa khoảng trắng thừa đầu/cuối.
   - Nhấn `Ctrl + H` (giới hạn `Specific range`, bật **Match entire cell contents** khi thay mã viết tắt) để đồng bộ tên danh mục (ví dụ `"HN"`, `"Ha Noi"` → `"Hà Nội"`) trước khi xóa trùng lặp.
2. **Xóa dòng trùng lặp (Remove Duplicates):**
   - Chọn vùng dữ liệu → **Data → Data cleanup → Remove duplicates**.
   - Tích **Data has header row**, chọn đúng cột khóa định danh (ví dụ `Order_ID` hoặc khóa ghép `Order_ID + SKU_ID`) → nhấn **Remove duplicates**.
3. **Sắp xếp & Lọc xử lý ô trống, ngoại lai (Sort & Filter):**
   - Chọn toàn bộ bảng (`Ctrl + A`) → **Data → Create a filter** (hoặc dùng **Filter views** khi làm việc nhóm).
   - Nhấn biểu tượng phễu để sắp xếp toàn bảng (`Sort range`), lọc `(Blanks)` hoặc giá trị âm/bất hợp lệ.
4. **Đánh dấu lỗi tự động bằng quy tắc có sẵn (Conditional Formatting):**
   - Chọn cột cần kiểm tra → **Format → Conditional formatting**.
   - Dùng các quy tắc có sẵn trong *Format rules*: **Is empty** (tô màu ô trống) hoặc **Less than or equal to `0`** (tô màu số lượng/đơn giá âm hoặc bằng 0) — không yêu cầu viết công thức tùy chỉnh trước Session 06.
5. **Kiểm soát nhập liệu chuẩn (Data Validation):**
   - Chọn cột danh mục → **Data → Data validation → Add rule**.
   - Chọn **Dropdown** (từ danh mục chuẩn) hoặc **Is valid date** / **Greater than 0**, bật **Reject the input** để chặn nhập sai.

---

## SOP 03: Làm sạch Dữ liệu Nâng cao — Ngày tháng, Tách cột, Chuẩn hóa & Gắn cờ (Session 04 – 05)
1. **Nhận diện định dạng ngày & Kiểm tra Locale:**
   - Kiểm tra **File → Settings → Locale** (`Vietnam` đọc `DD/MM/YYYY`, `United States` đọc `MM/DD/YYYY`).
   - Trước khi viết công thức, nhận diện đúng định dạng nguồn qua 3 bước: (a) ký tự phân cách (`-`, `/`, `.`), (b) tìm giá trị `> 12` để phân biệt `DD-MM-YYYY` (`"25-08-2024"`) với `MM-DD-YYYY` (`"02-21-2025"`), và (c) kiểm tra `=MIN()` / `=MAX()` sau chuyển đổi.
2. **Các hàm xử lý ngày tháng cốt lõi:**
   - Trích xuất thành phần: `=DAY(A2)`, `=MONTH(A2)`, `=YEAR(A2)`.
   - Chuyển chuỗi ngày sang chuẩn Date: `=DATEVALUE("2025-03-15")`, `=DATE(RIGHT(A2,4), MID(A2,4,2), LEFT(A2,2))` (cho `DD-MM-YYYY`), hoặc `=DATE(RIGHT(A2,4), LEFT(A2,2), MID(A2,4,2))` (cho `MM-DD-YYYY`).
   - Định dạng hiển thị thống nhất: **Format → Number → Custom date and time** → `yyyy-mm-dd`.
3. **Tách và ghép cột dữ liệu:**
   - Tách tĩnh 1 lần: Chèn đủ cột trống bên phải → **Data → Split text to columns**.
   - Tách động bằng hàm: `=SPLIT(A2, "-")`. **2 lưu ý quan trọng của `SPLIT`:** (1) tự chuyển phần thuần số sang Number làm mất số `0` đầu (dùng `LEFT`/`MID`/`RIGHT` để giữ số `0` đầu); (2) tách theo dấu phẩy giữ khoảng trắng đầu ở các cột sau → dùng `TRIM` cho từng cột kết quả (hoặc bọc `=ARRAYFORMULA(TRIM(SPLIT(A2, ",")))` — *tham khảo mở rộng*).
   - Trích theo vị trí & Ghép cột: `=LEFT(A2, 3)`, `=RIGHT(A2, 4)`, `=MID(A2, 5, 3)`, `=A2 & "-" & B2`, `=CONCATENATE(A2, "-", B2)` (tham khảo mở rộng: `=TEXTJOIN("-", TRUE, A2, B2)`).
4. **Chuẩn hóa văn bản, chuyển kiểu số & Gắn cờ `Valid_Flag`:**
   - Chuẩn hóa chữ: `=TRIM(A2)`, `=PROPER(TRIM(A2))`, `=UPPER(TRIM(A2))`, `=LOWER(TRIM(A2))`. *(Lưu ý: gộp trùng khách hàng theo SĐT/Mã KH, tuyệt đối không dùng họ tên làm khóa).*
   - Xóa ký tự rác (kể cả dấu `.` và `,` phân cách nghìn) và ép kiểu số: `=VALUE(TRIM(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(LOWER(TRIM(B2)), "vnđ", ""), ".", ""), ",", "")))`.
   - Kiểm tra lỗi chuyển đổi bằng cột `=ISNUMBER(C2)` (lọc các dòng `FALSE`) và gắn cờ kiểm soát bằng hàm `IF` cơ bản: `=IF(AND(ISDATE(A2), ISNUMBER(C2), C2>0), "Valid", "Invalid")`.
   - **Dán giá trị sạch (`Ctrl + Shift + V`):** Cố định giá trị sau khi kiểm chứng 100% đúng.

---

## SOP 04: Tính toán Chỉ số Kinh doanh & Hàm Điều kiện (Session 06 – 07)

<div class="overflow-x-auto">

| Mục tiêu tính toán | Cú pháp Google Sheets chuẩn | Lưu ý quan trọng |
| :--- | :--- | :--- |
| Tổng / Đếm / Trung bình | `=SUM(E2:E500)` · `=COUNTA(A2:A500)` · `=AVERAGE(E2:E500)` | Dùng `COUNT` cho cột số, `COUNTA` cho cột mã đơn dạng văn bản (tham khảo mở rộng: `COUNTUNIQUE` để đếm mã đơn duy nhất) |
| Tổng 1 điều kiện | `=SUMIF(C2:C500, "Shopee", E2:E500)` | Vùng điều kiện và vùng tính tổng phải cùng số dòng |
| Tổng nhiều điều kiện | `=SUMIFS(E2:E500, C2:C500, "Shopee", G2:G500, "Hoàn thành")` | **Chú ý thứ tự ngược với `SUMIF`**: `sum_range` đặt ở **vị trí đầu tiên** |
| Đếm nhiều điều kiện | `=COUNTIFS(C2:C500, "Shopee", G2:G500, "Hoàn thành")` | Dùng khóa cố định `$` (`$E$2:$E$500`) trước khi kéo công thức |
| Trung bình nhiều điều kiện | `=AVERAGEIFS(E2:E500, C2:C500, "Shopee", G2:G500, "Hoàn thành")` | Tính trung bình cộng các bản ghi thỏa mãn đồng thời nhiều điều kiện |
| Chống lỗi chia cho 0 | `=IFERROR(Loi_Nhuan / Doanh_Thu, 0)` | Bắt buộc bọc `IFERROR` cho các chỉ số tỷ lệ (Margin, CVR, CPA, AOV, Tăng trưởng) để tránh `#DIV/0!` |

</div>

---

## SOP 05: Xây dựng Bảng tổng hợp Pivot Table & Slicer (Session 09)
1. Đặt con trỏ vào bên trong bảng dữ liệu sạch (`02_Clean_Data`), không có cột/dòng trống cắt ngang.
2. Chọn **Insert (Chèn) → Pivot table → New sheet** → đổi tên tab thành `03_Analysis_Pivot`.
3. Trong bảng **Pivot table editor** bên phải:
   - **Rows (Hàng):** Kéo các chiều phân loại chính (khuyến nghị đặt trường nhiều nhóm vào Rows).
   - **Columns (Cột):** Kéo chiều đối chiếu thứ hai (khuyến nghị 2–5 nhóm để bảng dễ đọc).
   - **Values (Giá trị):** Phân biệt rõ **`Summarize by`** (phép tính: `SUM`, `COUNTA`, `COUNTUNIQUE`, `AVERAGE`) với **`Show as`** (hiển thị tỷ trọng: `% of row`, `% of column`, `% of grand total`).
   - **Filters (Bộ lọc trong Pivot Editor):** Duy trì điều kiện lọc nền ổn định (như `Order_Status = Hoàn thành`).
4. Thêm **Slicer** (**Data → Add a slicer**) cho các chiều cần lọc tương tác (bảo đảm dùng chung phạm vi dữ liệu nguồn với các bảng Pivot/biểu đồ), thiết lập `Sort by Values` (`Descending`) và **đối chiếu `Grand Total`** khớp 100% với bảng nguồn.

---

## SOP 06: Trực quan hóa với Chart Editor & Bố cục Báo cáo (Session 10 – 14)
1. **Loại dòng `Grand Total` theo 1 trong 2 phương án:** (1) Chọn `Data range` dừng ngay trước dòng `Grand Total` (ưu tiên khi Pivot Table dùng chung); hoặc (2) bỏ tích `Show totals` nếu bảng Pivot lập riêng chuyên nuôi biểu đồ. Sau đó chọn **Insert → Chart**.
2. Trong tab **Setup (Thiết lập)**:
   - Chọn đúng loại biểu đồ theo mục tiêu: **Column** (tối đa 5 nhóm, nhãn ngắn), **Bar** (> 5 nhóm hoặc nhãn dài, xếp hạng), **Line** (xu hướng thời gian liên tục), **Pie/Donut** (cơ cấu 2–5 nhóm), **Combo Chart** (kết hợp 2 đơn vị đo khác nhau).
3. Trong tab **Customize (Tùy chỉnh)**:
   - **Chart & axis titles:** Viết **tiêu đề hành động (Action Title)** nêu thẳng phát hiện chính kèm số liệu chính xác.
   - **Series:** Phối xám nền (`#CBD5E1`) + 1 màu nhấn; bật **Data labels**; với Combo Chart, chọn chuỗi tỷ lệ (%) và gán **`Axis: Right axis`**.
   - **Vertical / Horizontal axis:** Đặt `Min = 0` trên **trục giá trị (Value axis)** của biểu đồ cột/thanh.
   - **Gridlines and ticks:** Giảm mờ đường lưới ngang để loại bỏ Chart Junk.
4. **Bố cục Dashboard & Kiểm thử trên tab `04_Dashboard_Report`:**
   - Tầng trên cùng: 3–4 thẻ KPI Scorecard.
   - Tầng giữa: 2–3 biểu đồ chính kèm kiểm thử **Slicer** cập nhật động và đối chiếu lại với Pivot Table.
   - Tầng dưới: Khung tóm tắt **Data Storytelling 4 phần: Bối cảnh/Câu hỏi kinh doanh → Observation → Insight → Recommendation**.
