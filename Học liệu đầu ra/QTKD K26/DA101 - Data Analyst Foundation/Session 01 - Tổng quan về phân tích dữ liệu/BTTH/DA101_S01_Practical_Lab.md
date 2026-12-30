# Bài thực hành Session 01: Tổng quan về Phân tích Dữ liệu — Chuyển hóa Dữ liệu Bán hàng tại Highlands Coffee

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 01 — Tổng quan về phân tích dữ liệu (Buổi Lý thuyết)
- **Chuẩn đầu ra liên kết:** `CLO1`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S01_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Nhập tệp dữ liệu bán hàng `.csv` vào Google Sheets đúng quy chuẩn (tách biệt tab gốc, cố định dòng tiêu đề `Freeze`, nhận diện 4 kiểu dữ liệu cơ bản và đọc thanh trạng thái `Status Bar` để đối chiếu Control Totals mà chưa cần dùng bộ lọc hay công thức).
- Phân loại chính xác các biến định tính, biến định lượng, 4 kiểu dữ liệu cơ bản (*Text, Number, Date, Category*) và khóa định danh (`Primary Key`) của bảng giao dịch bán lẻ.
- Xác định mục tiêu phân tích theo chuẩn **SMART**, phát hiện khoảng trống dữ liệu và lập phương án thu thập dữ liệu bổ sung gắn với bài toán kinh doanh.
- Phân biệt rõ ba tầng giá trị dữ liệu: **Dữ liệu thô (Data) → Thông tin (Information) → Phát hiện có giá trị hành động (Insight)** và vận dụng **Quy trình phân tích dữ liệu 5 bước** để phác thảo hướng giải quyết bài toán vận hành cụ thể.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Dữ liệu Tập sự (Junior Business Data Analyst)** tại văn phòng khu vực Hà Nội của **Highlands Coffee**.

### Tình huống kinh doanh
Trong tháng 3/2025, Ban quản lý khu vực Hà Nội nhận thấy doanh thu giữa **6 cửa hàng** (`HN - Phạm Ngọc Thạch`, `HN - Cầu Giấy`, `HN - Nguyễn Chí Thanh`, `HN - Hồ Gươm`, `HN - Times City`, `HN - Mỹ Đình`) có sự chênh lệch rõ rệt theo từng ca bán hàng, đồng thời chi phí nguyên liệu pha chế và phân bổ nhân sự theo ca chưa tối ưu. Giám đốc Vận hành yêu cầu bạn khảo sát nhanh cấu trúc mẫu 480 hóa đơn sạch cùng bảng danh mục 6 cửa hàng trong **60 phút** để kiểm tra dữ liệu đầu vào, xây dựng mục tiêu SMART kèm phương án thu thập dữ liệu bổ sung, đối chiếu chuỗi giá trị Data – Information – Insight và phác thảo quy trình phân tích 5 bước cho kỳ báo cáo tháng.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 01):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1e-Jrx4PMPvPcqle06f3IO2EBRBq8fmtP)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`highlands_store_orders_sample.csv`** *(480 dòng × 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1weS9TBaKsqRBEKjBYqwOB9vWtPRD7tYoLlNBLhDXF8o/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/13dsFnUfmxx0geELW-jx5BmSDaDQZxido/view)
  - **`highlands_store_master.csv`** *(6 dòng × 8 cột — Bảng danh mục 6 cửa hàng chuẩn gồm `Store_Code`, `Store_Branch`, `District`, `Store_Format`, `Seating_Capacity`, `Monthly_Target_Revenue_VND`, `Open_Year`, `Area_Manager_Zone`)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1rUoPIcIPFll_7WTjfR6iHEJ4ZrVnK4ynmRjdkzHeZM4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1G2LqF02OL7NtPAQMwNdSCRXe08hFGrgY/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19E8jxSxI8gcNpPqsJfdgTcFbug4hOf1A/view)

#### Bảng trích xuất mẫu `highlands_store_orders_sample.csv` (5/480 dòng đầu × 11 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date | Store_Branch | Shift | Product_Category | Product_Name | Quantity | Unit_Price_VND | Revenue_VND | Payment_Method | Customer_Type |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| HL25-0001 | 2025-03-01 | HN - Phạm Ngọc Thạch | Ca Sáng (07:00-11:30) | Freeze | Cookies & Cream (M) | 1 | 65000 | 65000 | Chuyển khoản QR | Khách văn phòng |
| HL25-0002 | 2025-03-02 | HN - Cầu Giấy | Ca Trưa (11:30-16:00) | Trà | Trà Thanh Đào (M) | 2 | 55000 | 110000 | Chuyển khoản QR | Khách văn phòng |
| HL25-0003 | 2025-03-03 | HN - Nguyễn Chí Thanh | Ca Tối (16:00-22:00) | Trà | Trà Thạch Đào (M) | 1 | 55000 | 55000 | Chuyển khoản QR | Khách vãng lai |
| HL25-0004 | 2025-03-04 | HN - Hồ Gươm | Ca Trưa (11:30-16:00) | Cà phê Phin & Phindi | Bạc Xỉu Đá (M) | 1 | 39000 | 39000 | Thẻ ngân hàng | Sinh viên |
| HL25-0005 | 2025-03-05 | HN - Times City | Ca Sáng (07:00-11:30) | Trà | Trà Thanh Đào (M) | 1 | 55000 | 55000 | Chuyển khoản QR | Khách văn phòng |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`highlands_store_orders_sample.csv`:** 480 dòng giao dịch sạch (0 trùng lặp, 0 ô trống) tại **6 cửa hàng** Highlands Coffee Hà Nội trong tháng 03/2025 (`HN - Cầu Giấy`, `HN - Hồ Gươm`, `HN - Mỹ Đình`, `HN - Nguyễn Chí Thanh`, `HN - Phạm Ngọc Thạch`, `HN - Times City`).
  - Tổng số lượng (`SUM Quantity` trên thanh trạng thái): **803** sản phẩm.
  - Tổng doanh thu (`SUM Revenue_VND` trên thanh trạng thái): **40,009,000 VNĐ**.
- **`highlands_store_master.csv`:** Bảng danh mục chuẩn gồm **6 dòng** tương ứng 6 cửa hàng (`HL-HN-01` đến `HL-HN-06`) dùng để đối chiếu mô hình cửa hàng (`Store_Format`) và chỉ tiêu doanh thu tháng (`Monthly_Target_Revenue_VND`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 60 phút)

> **Lưu ý phạm vi kiến thức Session 01:** Trong buổi học này, sinh viên **CHỈ sử dụng** thao tác mở tệp CSV trên Google Sheets, đóng băng dòng tiêu đề (`View → Freeze → 1 row`), nhận diện 4 kiểu dữ liệu cơ bản và đọc **thanh trạng thái (`Status Bar`: `SUM`, `COUNT`, `AVERAGE` ở góc dưới bên phải)** trên toàn cột — **KHÔNG yêu cầu dùng công cụ lọc/sắp xếp (`Filter`/`Sort`) hay viết bất kỳ hàm công thức nào** (các thao tác này sẽ được học chính thức từ Session 02 và Session 04–06).

### Nhiệm vụ 1: Khởi tạo không gian làm việc, nhận diện 4 kiểu dữ liệu và đối chiếu Control Totals (10 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets mới đặt tên theo quy chuẩn `DA101_S01_[HoTen]_[MaSV]`.
2. Nhập tệp `highlands_store_orders_sample.csv` vào tab `01_Raw_Data` (**File → Import → Upload**, bật chuyển đổi số và ngày) và nhập `highlands_store_master.csv` vào tab `02_Store_Master`.
3. Đóng băng dòng tiêu đề (`View → Freeze → 1 row`) trên cả hai tab để bảo toàn cấu trúc bảng gốc.
4. Nhận diện và phân loại đủ **11 cột dữ liệu** của `01_Raw_Data` theo **4 kiểu dữ liệu cơ bản** (*Văn bản / Text, Số / Number, Ngày tháng / Date, Danh mục / Category*), phân nhóm biến định tính / biến định lượng và xác định khóa định danh (`Primary Key`).
5. Bôi đen toàn bộ dữ liệu cột `Order_ID`, `Quantity` và `Revenue_VND` (từ dòng 2 đến dòng 481) để đọc kết quả trên **Status Bar** và đối chiếu khớp **Control Totals** (`480` đơn, `803` sản phẩm, `40,009,000 VNĐ`, giá trị trung bình/hóa đơn).

### Nhiệm vụ 2: Xác định mục tiêu SMART, nguồn dữ liệu và phương án thu thập dữ liệu kinh doanh (15 phút — Vận dụng nâng cao — 30%)
Gắn với bài toán tối ưu doanh thu theo ca và hiệu quả vận hành tại 6 cửa hàng Highlands Coffee Hà Nội:
1. Phát biểu **01 mục tiêu phân tích kinh doanh theo chuẩn SMART** (*Specific, Measurable, Achievable, Relevant, Time-bound*) cho Ban quản lý khu vực Hà Nội trong Quý 2/2025.
2. Rà soát cấu trúc 2 bảng hiện có (`01_Raw_Data` gồm 11 cột giao dịch và `02_Store_Master` gồm 8 cột danh mục cửa hàng) để xác định:
   - **02 câu hỏi nghiệp vụ** có thể trả lời được từ dữ liệu hiện có.
   - **03 khoảng trống dữ liệu (Data Gaps)** chưa có trong 2 bảng hiện tại nhưng cần thiết để trả lời bài toán chi phí nguyên liệu và phân bổ nhân sự theo ca (ví dụ: giá vốn nguyên liệu từng món, định biên/giờ công nhân sự theo ca, tần suất khách quay lại theo hội viên, thời gian chờ phục vụ giờ cao điểm).
3. Lập **Phương án thu thập dữ liệu bổ sung** cho tối thiểu **03 nguồn dữ liệu** cần thêm, chỉ rõ: tên nguồn dữ liệu, phân loại (**Sơ cấp / Thứ cấp** và **Nội bộ / Bên ngoài**), phương thức thu thập (trích xuất POS/ERP, nhật ký chấm công, khảo sát nhanh tại quầy) và tần suất cập nhật.

### Nhiệm vụ 3: Phân tích chuỗi giá trị Data → Information → Insight từ hồ sơ cửa hàng (20 phút — Phân tích — 30%)
Kết hợp kết quả đối chiếu Control Totals ở Nhiệm vụ 1 với bảng danh mục 6 cửa hàng trên tab `02_Store_Master` (`Store_Format`, `Seating_Capacity`, `Monthly_Target_Revenue_VND`, `Area_Manager_Zone`) và quan sát mẫu giao dịch trên `01_Raw_Data`:
1. Giải thích ngắn gọn bản chất chuyển hóa từ **Dữ liệu thô (Data)** sang **Thông tin (Information)** bằng chính các con số từ bộ dữ liệu (ví dụ: từ 480 bản ghi giao dịch rời rạc sang tổng doanh thu `40,009,000 VNĐ`, doanh thu trung bình `~83,352 VNĐ`/đơn và quy mô `Seating_Capacity` / `Monthly_Target_Revenue_VND` của 6 cửa hàng).
2. Xây dựng **03 cặp đối chiếu Data → Information → Insight** gắn với bối cảnh vận hành Highlands Coffee Hà Nội (chỉ rõ bằng chứng từ cột dữ liệu và giải mã nguyên nhân hành vi theo mô hình cửa hàng, ca bán hàng hoặc nhóm sản phẩm).
3. Phân tích **02 rủi ro ra quyết định cảm tính** nếu Ban quản lý chỉ dựa vào con số doanh thu bề mặt (Information) mà bỏ qua bối cảnh mô hình cửa hàng (`Store_Format`), sức chứa (`Seating_Capacity`) hoặc chỉ tiêu tháng (`Monthly_Target_Revenue_VND`).

### Nhiệm vụ 4: Phác thảo Quy trình phân tích 5 bước và Đề xuất hành động vận hành (15 phút — Sáng tạo — 20%)
Đặt mình vào vai trò trình bày ngắn với Giám đốc Vận hành khu vực Hà Nội:
1. Thiết kế hoàn chỉnh **Quy trình phân tích dữ liệu 5 bước** (*1. Xác định vấn đề kinh doanh → 2. Thu thập dữ liệu → 3. Làm sạch & Chuẩn hóa → 4. Phân tích khám phá → 5. Trực quan hóa & Đề xuất hành động*) cho bài toán *"Tối ưu doanh thu và cơ cấu combo theo ca tại 6 cửa hàng Highlands Coffee Hà Nội"*, tích hợp trực tiếp mục tiêu SMART và nguồn dữ liệu bổ sung đã xác định ở Nhiệm vụ 2.
2. Đề xuất **02 hành động vận hành khả thi** (ví dụ: thiết kế combo theo ca phù hợp mô hình cửa hàng, bố trí làn thanh toán QR giờ cao điểm, hoặc điều chỉnh lịch phân ca linh hoạt) đáp ứng ràng buộc **không tăng thêm tổng chi phí nhân sự hiện tại**, nêu rõ cửa hàng/ca áp dụng và chỉ số đo lường hiệu quả.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S01_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Giữ nguyên trạng 480 dòng dữ liệu gốc (`highlands_store_orders_sample.csv`), đã đóng băng dòng 1 (`Freeze 1 row`).
   - Tab `02_Store_Master`: Giữ nguyên trạng 6 dòng danh mục cửa hàng (`highlands_store_master.csv`), đã đóng băng dòng 1 (`Freeze 1 row`).
2. **Phiếu trình bày bài làm:** Điền đầy đủ kết quả vào tệp `BTTH/DA101_S01_Phieu_Trinh_Bay_Bai_Lam.md` kèm đường dẫn Google Sheets đã mở quyền xem (`Anyone with the link — Viewer`).

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm** (tương ứng 4 tiêu chí đánh giá định lượng):

- **Tiêu chí 1 — Khởi tạo không gian làm việc, nhận diện 4 kiểu dữ liệu và Control Totals (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Nhập đúng 2 tab (`01_Raw_Data`, `02_Store_Master`), đóng băng dòng 1, phân loại chính xác 100% cả 11 cột theo 4 kiểu dữ liệu cơ bản + biến định tính/định lượng, xác định đúng `Order_ID` là khóa chính và khớp 100% Control Totals (`480` đơn, `803` sản phẩm, `40,009,000 VNĐ`).
  - *Khá (1.4 – 1.7):* Đúng cấu trúc bảng và Control Totals nhưng nhầm lẫn 1–2 cột khi phân loại kiểu dữ liệu.
  - *Trung bình (1.0 – 1.3):* Nhập thiếu tab `02_Store_Master`, chưa đóng băng dòng tiêu đề hoặc ghi thiếu chỉ số Status Bar.
  - *Chưa đạt (< 1.0):* Nhập sai định dạng CSV, không khớp Control Totals hoặc thiếu cấu trúc bảng chuẩn.
- **Tiêu chí 2 — Xác định mục tiêu SMART và phương án thu thập dữ liệu bổ sung (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Phát biểu mục tiêu SMART đầy đủ 5 yếu tố gắn sát bài toán Highlands Coffee; chỉ rõ đủ 2 câu hỏi trả lời được, 3 khoảng trống dữ liệu thực tế và lập phương án thu thập đủ 3 nguồn dữ liệu phân loại đúng sơ cấp/thứ cấp, nội bộ/bên ngoài, phương thức và tần suất.
  - *Khá (2.1 – 2.6):* Đủ mục tiêu SMART và phương án thu thập nhưng còn thiếu chi tiết tần suất cập nhật hoặc phân loại nguồn chưa thật sắc nét.
  - *Trung bình (1.5 – 2.0):* Mục tiêu còn chung chung (thiếu yếu tố đo lường hoặc thời hạn), chỉ nêu được 1–2 nguồn dữ liệu bổ sung.
  - *Chưa đạt (< 1.5):* Không có mục tiêu SMART hoặc không lập bảng phương án thu thập dữ liệu.
- **Tiêu chí 3 — Phân tích chuỗi giá trị Data → Information → Insight (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Phân biệt rõ ràng Data, Information và Insight; xây dựng đủ 3 cặp đối chiếu có dẫn chứng cụ thể từ `01_Raw_Data` và `02_Store_Master`; chỉ ra sắc nét 2 rủi ro ra quyết định cảm tính.
  - *Khá (2.1 – 2.6):* Nêu được quy luật chính và đủ 2–3 cặp đối chiếu nhưng Insight còn hơi chung chung hoặc lập luận rủi ro chưa gắn chặt với dữ liệu cửa hàng.
  - *Trung bình (1.5 – 2.0):* Chủ yếu lặp lại số liệu mô tả bề mặt, chưa lý giải được ý nghĩa hành động của Insight.
  - *Chưa đạt (< 1.5):* Nhầm lẫn giữa Data, Information và Insight, không có dẫn chứng từ bộ dữ liệu.
- **Tiêu chí 4 — Thiết kế Quy trình phân tích 5 bước và đề xuất hành động vận hành (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đủ 5 bước mạch lạc, liên kết chặt với mục tiêu SMART và nguồn thu thập ở Nhiệm vụ 2; 2 đề xuất vận hành thực tế gắn Insight, tuân thủ ràng buộc không tăng tổng chi phí nhân sự và có chỉ số đo lường đầu ra.
  - *Khá (1.4 – 1.7):* Đủ 5 bước và 2 đề xuất nhưng còn thiếu chỉ số đo lường hiệu quả hoặc chưa bám sát ràng buộc nguồn lực.
  - *Trung bình (1.0 – 1.3):* Quy trình sơ sài, thiếu bước hoặc đề xuất mang tính cảm tính chung chung.
  - *Chưa đạt (< 1.0):* Thiếu quy trình 5 bước hoặc không có đề xuất hành động.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Kiểm tra lại quyền chia sẻ Google Sheets ở chế độ **Người xem (Viewer)** trước khi nộp lên hệ thống LMS.
- Tuyệt đối không chỉnh sửa giá trị gốc trong tab `01_Raw_Data` và `02_Store_Master`.
- Giảng viên nghiệm thu nhanh tại lớp qua Phiếu trình bày của 2–3 nhóm đại diện để đối chiếu phương án thu thập dữ liệu theo mục tiêu SMART và sự khác biệt giữa Information với Insight.
