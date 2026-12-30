# Đề Kiểm tra Thực hành Giữa môn (Session 08): Làm sạch Dữ liệu & Phân tích Chỉ số Kinh doanh — Hệ thống Nhà thuốc FPT Long Châu

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 08 — Kiểm tra giữa môn (Đánh giá định kỳ bắt buộc)
- **Thời gian làm bài:** 90 phút (Buổi thực hành chuyên sâu / đánh giá tổng hợp theo kế hoạch học phần — Tính giờ làm bài nghiêm túc tại lớp)
- **Hình thức:** **Cá nhân** — Thực hành trực tiếp trên Google Sheets và nộp Phiếu trình bày bài làm (`DA101_S08_Phieu_Trinh_Bay_Bai_Lam.md`)
- **Phạm vi kiến thức đánh giá:** Tổng hợp Session 01 – Session 07 (CLO1, CLO2, CLO3)

---

## 1. Mục tiêu đánh giá Giữa môn
Bài kiểm tra thực hành giữa môn đánh giá toàn diện năng lực cốt lõi nửa đầu học phần của sinh viên:
- Kiểm toán và làm sạch triệt để dữ liệu bán hàng thô kết hợp kỹ thuật cơ bản (Session 02–03) và nâng cao (Session 04–05): loại trùng lặp, chuẩn hóa ngày tháng đa định dạng, tách cột đa trị, chuẩn hóa chuỗi văn bản/danh mục và ép kiểu tiền tệ.
- Tính toán chính xác hệ thống chỉ số kinh doanh (`Revenue`, `COGS`, `Gross Profit`, `Gross Margin`, `Marketing Cost / Order`, `Contribution After Mkt`, `AOV`, `MoM Growth`) bằng các hàm điều kiện (`SUMIFS`, `COUNTIFS`, `IFERROR`) đúng nguyên tắc Tổng tử số / Tổng mẫu số.
- Đọc hiểu số liệu sau phân tích để nhận diện điểm mạnh, điểm nghẽn chi phí và đề xuất hành động quản trị có căn cứ định lượng.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu đề thi

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Dữ liệu Bán lẻ Dược phẩm (Retail Data Analyst)** tại **Hệ thống Nhà thuốc FPT Long Châu**.

### Tình huống kiểm tra
Kết thúc Quý 1/2025 (Tháng 1 – Tháng 3), Ban Điều hành FPT Long Châu cần báo cáo đánh giá hiệu quả hoạt động của 3 kênh (`Nhà thuốc`, `App Long Châu`, `Website`) trên 4 nhóm hàng chiến lược (`ThuocKeDon`, `ThucPhamChucNang`, `DuocMyPham`, `ThietBiYTe`) tại 3 miền. Tuy nhiên, dữ liệu xuất từ hệ thống hợp nhất hiện đang ở dạng thô (525 dòng) với nhiều lỗi trùng lặp, định dạng ngày hỗn hợp, cột SKU ghép 3 thông tin, tên khu vực/kênh không nhất quán, đơn giá dạng văn bản và một số bản ghi lỗi số lượng.

Trong **90 phút**, bạn phải tự mình xử lý sạch hoàn toàn bộ dữ liệu, xây dựng bảng tổng hợp KPI Quý 1 bằng công thức động và viết báo cáo nhận định ngắn gọn trình Ban Điều hành.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 08):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1Rj8ZMWDdTJ0fXsQiNnBl6_etLWquRsE6)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`longchau_midterm_raw_sales.csv`** *(525 dòng × 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1zx4YmGyAg8-SiX_FVqVWUXVeTQCSVj4dCVAZkYeJ6Bk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1XH_jet-s3EDmmOg-klMhgT--MeqcGxPM/view)
  - **`longchau_pharmacy_directory.csv`** *(36 dòng × 8 cột — Bảng danh mục 36 nhà thuốc chuẩn gồm `Pharmacy_Code`, `Pharmacy_Name`, `Standard_City`, `Store_Format`, `Quarterly_Target_Rev_VND`, `Target_Gross_Margin_Pct`, `Max_Cancel_Rate_Pct`, `Directory_Note` dùng đối chiếu mã nhà thuốc và ngưỡng chuẩn)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/12wLrb2xRbkJon1e-GcgLOyeMvDV815R8dLaOaKZ0zMY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ib2ZpqiXwHOtDhRCTDCB3P8W1JCmH_7s/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/189XFWe3ILlnPByCUdaABMXHzEVMI_jmU/view)

#### Bảng trích xuất mẫu `longchau_midterm_raw_sales.csv` (5/525 dòng đầu × 12 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Region_Raw | Pharmacy_Code | Channel_Raw | SKU_Group_Combo | Customer_Name_Raw | Quantity | Unit_Price_Raw | COGS_Per_Unit_VND | Marketing_Cost_VND | Order_Status_Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| LCQ1-5380 | 21/03/2025 | HN | NT-HN-08 | App Long Châu | LC04-ThietBiYTe-Cai | lê quốc GIANG | 2 | 620,000 VND | 445000 | 40000 | Hoàn thành |
| LCQ1-5229 | 2025-03-28 | Đà Nẵng | NT-DN-04 | App Long Châu | LC03-DuocMyPham-Tuyp | HOÀNG hải hà | 0 | 390.000 đ | 230000 | 12000 | Hoàn thành |
| LCQ1-5048 | 03-09-2025 | TP.HCM | NT-HCM-03 | app long chau | LC04-ThietBiYTe-Cai | vũ hải GIANG | 3 | 620.000 đ | 445000 | 40000 | hoàn thành |
| LCQ1-5422 | 01-08-2025 | Hà Nội | NT-HN-04 | App Long Châu | LC02-ThucPhamChucNang-Lo | TRỊNH THỊ AN | 3 | 480,000 VND | 290000 | 12000 | Hoàn thành |
| LCQ1-5359 | 2025-01-20 | Hà Nội | NT-HN-04 | App Long Châu | LC01-ThuocKeDon-Hop | Dương THANH Quân | 1 | 240.000đ | 196000 | 40000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`longchau_midterm_raw_sales.csv`:** **525 dòng thô** Quý 1/2025 → sau khi loại **25 dòng trùng `Order_ID`** còn **500 đơn duy nhất**.
- **Phân bổ trạng thái & lỗi sau khử trùng (500 đơn):** `Hoàn thành` (**420** đơn), `Đã hủy` (**80** đơn); **15 dòng `Quantity` lỗi** (`-1`, `-2`, `0`, rỗng).
- **Tập đơn Hoàn thành hợp lệ (`Valid & Completed`):** **407 đơn**.
  - Tổng doanh thu hợp lệ (`Valid Revenue`): **307,230,000 VNĐ**.
  - Tổng lợi nhuận gộp (`Gross Profit`): **100,962,000 VNĐ**.
  - Tổng lợi nhuận đóng góp sau Marketing (`Contribution After Mkt`): **92,861,000 VNĐ**.
- **`longchau_pharmacy_directory.csv`:** Bảng danh mục chuẩn gồm **36 nhà thuốc** (`NT-DN-01`.., `NT-HN-01`.., `NT-HCM-01`..), liên kết qua khóa `Pharmacy_Code` (đối chiếu trực tiếp theo mã nhà thuốc để kiểm tra `Standard_City` và `Target_Gross_Margin_Pct`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Nội dung yêu cầu bài kiểm tra (4 Nhiệm vụ nối tiếp — Tổng thời lượng: 90 phút)

### Nhiệm vụ 1: Thiết lập tệp bài thi và làm sạch dữ liệu cơ bản – nâng cao (30 phút — Vận dụng cơ bản — 30%)
1. Tạo tệp Google Sheets đặt tên đúng chuẩn: `DA101_Midterm_[HoTen]_[MaSV]` gồm 4 tab: `01_Raw_Data`, `02_Cleaning_Work`, `03_Clean_Data`, `04_KPI_Report`.
2. Nhập `longchau_midterm_raw_sales.csv` vào `01_Raw_Data` với `Convert text to numbers, dates, and formulas = No` (tuyệt đối không sửa đè lên tab gốc).
3. Trên `02_Cleaning_Work`, thực hiện đầy đủ các bước làm sạch:
   - Loại bỏ **25 dòng trùng** theo `Order_ID` (xác nhận còn đúng **500 đơn duy nhất**).
   - Chuẩn hóa `Order_Date_Raw` (3 định dạng: dấu `/` là `DD/MM/YYYY`, bắt đầu `2025` là `YYYY-MM-DD`, dấu `-` còn lại là `MM-DD-YYYY`) về kiểu `Date` chuẩn `yyyy-mm-dd` và trích xuất `Month` (`1`, `2`, `3`).
   - Chuẩn hóa đồng nhất `Region_Raw` (`Hà Nội`, `TP.HCM`, `Đà Nẵng` — đối chiếu `Pharmacy_Code` với `longchau_pharmacy_directory.csv`), `Channel_Raw` (`Nhà thuốc`, `App Long Châu`, `Website`) và `Order_Status_Raw` (`Hoàn thành`, `Đã hủy`).
   - Tách `SKU_Group_Combo` thành 3 cột: `SKU_ID`, `Category`, `Unit`.
   - Chuẩn hóa `Customer_Name_Raw` bằng `PROPER(TRIM(...))` và chuyển đổi `Unit_Price_Raw` sang số nguyên VNĐ (`Unit_Price_VND`).
   - Gắn cột `Valid_Flag` phân tách rõ đơn hợp lệ (`Order_Status = "Hoàn thành"` và `Quantity > 0`, gồm **407 đơn**) với đơn `Đã hủy` hoặc **15 dòng `Quantity` lỗi**.

### Nhiệm vụ 2: Cố định bảng sạch và tính các chỉ số tài chính cấp đơn hàng (15 phút — Vận dụng nâng cao — 20%)
1. Sao chép các cột sạch sang tab `03_Clean_Data` bằng **Paste Values Only (`Ctrl + Shift + V`)**, định dạng bảng chuẩn và đóng băng dòng 1.
2. Bổ sung 4 cột tính toán cấp đơn hàng (chỉ ghi nhận giá trị tài chính cho đơn có `Valid_Flag = "Hợp lệ"`, các đơn hủy/lỗi trả về `0`):
   - `Total_Revenue_VND = IF(Valid_Flag="Hợp lệ", Quantity * Unit_Price_VND, 0)`
   - `Total_COGS_VND = IF(Valid_Flag="Hợp lệ", Quantity * COGS_Per_Unit_VND, 0)` *(Lưu ý: `COGS_Per_Unit_VND` là giá vốn trên 1 đơn vị sản phẩm)*
   - `Gross_Profit_VND = Total_Revenue_VND - Total_COGS_VND`
   - `Contribution_After_Mkt_VND = IF(Valid_Flag="Hợp lệ", Gross_Profit_VND - Marketing_Cost_VND, 0)`

### Nhiệm vụ 3: Xây dựng hệ thống 3 Bảng KPI Quý 1 bằng `SUMIFS`/`COUNTIFS` (25 phút — Phân tích — 30%)
Trên tab `04_KPI_Report`, xây dựng 3 bảng tổng hợp 100% công thức động (chỉ tính trên tập đơn `Valid_Flag = "Hợp lệ"`, bọc `IFERROR`, tính tỷ lệ bằng **Tổng tử số / Tổng mẫu số**):
1. **Bảng 1 — Hiệu quả theo 4 Nhóm hàng (`Category`):** Số đơn hợp lệ, Tổng sản lượng (`Quantity`), Tổng Doanh thu, % Tỷ trọng Doanh thu, Tổng Lợi nhuận gộp, `Gross Margin %` (`SUM Gross_Profit / SUM Revenue`) và `AOV` (`SUM Revenue / Số đơn hợp lệ`).
2. **Bảng 2 — Hiệu quả theo 3 Kênh bán hàng (`Channel`):** Số đơn hợp lệ, Tổng Doanh thu, Tổng Lợi nhuận gộp, Tổng Chi phí Marketing, Chi phí Marketing bình quân/đơn (`SUM Marketing_Cost / Số đơn hợp lệ`), Lợi nhuận đóng góp sau Marketing (`Contribution After Mkt`) và Biên đóng góp sau Marketing (`Contribution Margin % = SUM Contribution / SUM Revenue`).
3. **Bảng 3 — Diễn biến theo Tháng (`Month` 1, 2, 3) & Tăng trưởng:** Tổng Doanh thu, Số đơn hợp lệ, `MoM Growth %` của toàn hệ thống và riêng kênh `App Long Châu` qua 3 tháng Quý 1.

### Nhiệm vụ 4: Viết nhận định kinh doanh và đề xuất cho Ban Điều hành (20 phút — Sáng tạo — 20%)
Từ số liệu tại `04_KPI_Report` (điền trực tiếp vào Phiếu trình bày bài làm):
1. Rút ra **03 phát hiện cốt lõi có số liệu chứng minh**:
   - Sự khác biệt về vai trò tạo doanh số và biên lợi nhuận giữa `ThuocKeDon` so với `ThucPhamChucNang` và `DuocMyPham`.
   - Hiệu quả sinh lời và bất thường chi phí Marketing giữa `App Long Châu`, `Nhà thuốc` và `Website`.
   - Xu hướng tăng trưởng Quý 1 qua các tháng.
2. Đề xuất **02 quyết định quản trị ưu tiên cho Quý 2/2025** kèm lý do kinh tế dựa trên dữ liệu (nêu rõ kênh/nhóm hàng cần tập trung đầu tư và khoản chi cần siết chặt).

---

## 4. Yêu cầu sản phẩm bàn giao bài kiểm tra
1. **Tệp Google Sheets (`DA101_Midterm_[HoTen]_[MaSV]`):** Đủ 4 tab (`01_Raw_Data`, `02_Cleaning_Work`, `03_Clean_Data`, `04_KPI_Report`), bật chế độ **Anyone with the link — Viewer**, không có lỗi công thức.
2. **Phiếu trình bày bài kiểm tra:** Điền đầy đủ bảng kiểm toán làm sạch, số liệu 3 bảng KPI và phần nhận định – đề xuất vào `BTTH/DA101_S08_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric Chấm thi Giữa môn — Thang 10 điểm)
Tổng điểm: **10.0 điểm** (quy đổi điểm kiểm tra giữa kỳ học phần):

- **Tiêu chí 1 — Làm sạch dữ liệu cơ bản & nâng cao (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Giữ nguyên bản thô (`Convert = No`), xóa đúng **25 dòng trùng** (còn **500 đơn duy nhất**), chuẩn hóa chính xác 100% ngày tháng, tách đúng 3 cột `SKU_Group_Combo`, chuẩn hóa đồng nhất 100% `Region`, `Channel`, `Order_Status`, `Customer_Name` và `Unit_Price_VND`; phân loại rõ **15 dòng `Quantity` lỗi**.
  - *Khá (2.1 – 2.6):* Xử lý sạch từ 85–95% yêu cầu, còn sót nhỏ ở 1 cột danh mục hoặc vài ô khoảng trắng.
  - *Trung bình (1.5 – 2.0):* Xử lý đúng phần cơ bản nhưng sai định dạng ngày hoặc chưa chuyển được tiền tệ bằng công thức.
  - *Chưa đạt (< 1.5):* Không loại trùng, lỗi công thức diện rộng hoặc sửa đè trực tiếp lên `01_Raw_Data`.
- **Tiêu chí 2 — Cố định bảng sạch và tính toán tài chính cấp đơn hàng (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Tab `03_Clean_Data` đã `Paste Values Only` gọn đẹp; tính chính xác 4 cột tài chính (nhân đúng `Quantity * COGS_Per_Unit_VND`), khớp Control Totals (**407 đơn**, **307,230,000 VNĐ** doanh thu, **100,962,000 VNĐ** lợi nhuận gộp, **92,861,000 VNĐ** lợi nhuận sau Marketing).
  - *Khá (1.4 – 1.7):* Đúng công thức tài chính nhưng quên `Paste Values Only` hoặc còn cộng cả đơn `Đã hủy`.
  - *Trung bình (1.0 – 1.3):* Quên nhân `Quantity` vào `COGS_Per_Unit_VND` dẫn đến sai lệch lợi nhuận gộp.
  - *Chưa đạt (< 1.0):* Thiếu cột tính toán hoặc công thức lỗi `#VALUE!`.
- **Tiêu chí 3 — Hệ thống 3 Bảng KPI `SUMIFS`/`COUNTIFS` trên `04_KPI_Report` (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Đủ 3 bảng dùng công thức động khóa `$`, tính tỷ lệ đúng nguyên tắc Tổng tử số / Tổng mẫu số, đối chiếu tổng doanh thu giữa 3 bảng khớp 100%, không lỗi chia cho 0.
  - *Khá (2.1 – 2.6):* Đúng 2/3 bảng hoặc còn sai sót nhỏ ở công thức `MoM Growth` / `Marketing Cost per Order`.
  - *Trung bình (1.5 – 2.0):* Chỉ lập được 1 bảng tổng hợp hoàn chỉnh hoặc tính tay nhiều giá trị.
  - *Chưa đạt (< 1.5):* Không xây dựng được bảng KPI tổng hợp bằng công thức điều kiện.
- **Tiêu chí 4 — Chất lượng nhận định kinh doanh và đề xuất quản trị Quý 2 (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đủ 3 phát hiện sắc bén kèm dẫn chứng số liệu khớp 100% bảng tính; 2 đề xuất có lập luận kinh tế thuyết phục, khả thi.
  - *Khá (1.4 – 1.7):* Nhận định đúng hướng nhưng thiếu số liệu đối chiếu cụ thể hoặc đề xuất còn chung chung.
  - *Trung bình (1.0 – 1.3):* Chỉ liệt kê lại số liệu bề mặt, chưa phân tích nguyên nhân.
  - *Chưa đạt (< 1.0):* Không có nhận định hoặc số liệu trích dẫn sai lệch với bảng tính.

---

## 6. Quy chế phòng thi và hướng dẫn nộp bài
- Bài kiểm tra làm độc lập, nghiêm cấm sao chép tệp Google Sheets giữa các sinh viên (hệ thống kiểm tra lịch sử chỉnh sửa `Version History`).
- Kiểm tra lịch sử chỉnh sửa và quyền truy cập `Viewer` trước khi nhấn nộp bài đúng thời hạn 90 phút trên LMS.
