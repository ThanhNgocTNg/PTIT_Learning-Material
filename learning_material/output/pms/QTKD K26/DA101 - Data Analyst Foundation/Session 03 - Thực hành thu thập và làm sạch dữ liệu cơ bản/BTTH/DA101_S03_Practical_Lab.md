# Bài thực hành Session 03: Thực hành Thu thập và Làm sạch Dữ liệu Cơ bản — Kiểm toán Đơn hàng Đa kênh Coolmate

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 03 — Thực hành thu thập và làm sạch dữ liệu cơ bản (Buổi Thực hành chuyên sâu)
- **Chuẩn đầu ra liên kết:** `CLO2`
- **Thời lượng thực hành tại lớp:** 90 phút (Buổi thực hành chuyên sâu / đánh giá tổng hợp theo kế hoạch học phần)
- **Hình thức:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ:** Google Sheets, Google Forms (phác thảo biểu mẫu) và Phiếu trình bày bài làm (`DA101_S03_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành chuyên sâu 90 phút này, sinh viên có khả năng:
- Thiết kế cấu trúc biểu mẫu thu thập dữ liệu đầu vào chuẩn hóa (Google Forms) nhằm ngăn lỗi ngay từ khâu ghi nhận.
- Thực hiện trọn vẹn quy trình **Kiểm toán chất lượng dữ liệu (Data Quality Audit)** trước và sau khi làm sạch trên bộ dữ liệu đa kênh quy mô 520 bản ghi bằng thao tác lọc (`Filter`), `Status Bar` và khung công thức kiểm đếm cung cấp sẵn.
- Xử lý triệt để **5 nhóm lỗi cơ bản**: trùng lặp, dữ liệu thiếu, sai nhất quán danh mục, ngoại lai/sai miền giá trị và mâu thuẫn logic giữa các trường, đồng thời phân biệt rõ **ô trống hợp lệ theo nghiệp vụ** với **ô trống là lỗi dữ liệu**.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Kiểm soát Chất lượng Dữ liệu (Data Quality Analyst)** tại trung tâm Thương mại Điện tử của **Coolmate**.

### Tình huống kinh doanh
Trong tháng 3/2025, Coolmate triển khai đồng thời chiến dịch bán hàng trên `Website`, `Shopee Mall` và `TikTok Shop`. Do dữ liệu đơn hàng được hợp nhất thủ công từ 3 hệ thống khác nhau, báo cáo sơ bộ đang cho kết quả sai lệch nghiêm trọng về sản lượng, phí vận chuyển và tỷ lệ hoàn trả. Giám đốc Thương mại Điện tử giao cho bạn chuẩn hóa khâu thu thập đầu vào, xử lý sạch bộ dữ liệu 520 dòng thô trong 90 phút, lập Nhật ký kiểm toán lỗi minh bạch và chỉ ra kênh bán hàng có tỷ lệ hoàn trả cao nhất sau khi dữ liệu đã sạch.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 03):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1nQBy9FIPNUG2f-zCjCKbWfX4hNyTwleq)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`coolmate_multichannel_orders_dirty.csv`** *(520 dòng × 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1alglWkabeNDF2TPQ7fF-WSnQLZLWy6TnOeYHRUyZuXk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ZQ8pvoJlu-G0c-gSk-TV1cuk-wBT4lLC/view)
  - **`coolmate_province_channel_dict.csv`** *(16 dòng × 8 cột — Từ điển ánh xạ chuẩn hóa `Province` và `Sales_Channel` gồm `Dict_Code`, `Field_Type`, `Raw_Value`, `Standard_Value`, `Region_Group`, `Standard_Shipping_Fee_VND`, `Active_Flag`, `Mapping_Note`)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1fuKiKKlF1V6hb47ISlNWONwI3RP8yHoLnnd95U2hhvo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1KrHHSg1EdZbmQA9cx_-NtSlZtIATFzif/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1j5nMxknVV-H7LiY8ce8IzX67R6zhyJt2/view)

#### Bảng trích xuất mẫu `coolmate_multichannel_orders_dirty.csv` (5/520 dòng đầu × 12 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date | Customer_ID | Customer_Name | Province | Sales_Channel | Product_Line | Quantity | Unit_Price_VND | Shipping_Fee_VND | Order_Status | Return_Reason |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| CMQ1-2046 | 2025-03-15 | KH3322 | Vũ Quốc Tùng | HCM | Shopee Mall | Áo thun thể thao | 3 | 199000 | 32000 | Hoàn thành | |
| CMQ1-2297 | 2025-03-18 | KH3179 | Trần Gia Mai | BD | Shopee Mall | Quần Short thể thao | 2 | 249000 | 0 | Hoàn thành | |
| CMQ1-2425 | 2025-03-22 | KH3315 | Lý Quốc Bình | BD | TikTok Shop | Áo khoác gió | 1 | 449000 | 32000 | Hoàn thành | |
| CMQ1-2195 | 2025-03-09 | KH3225 | Phan Ngọc Nam | TP.HCM | Shopee Mall | Áo khoác gió | 1 | 449000 | 28000 | Hoàn thành | |
| CMQ1-2391 | 2025-03-19 | KH3077 | Dương Mai Vy | HCM | Shopee Mall | Áo thun thể thao | 3 | 199000 | 28000 | Đã hủy | Lỗi đường may |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`coolmate_multichannel_orders_dirty.csv`:** **520 dòng thô** → sau khi loại **20 dòng trùng `Order_ID`** còn **500 đơn duy nhất**.
- **Thống kê lỗi (tính sau khử trùng trên 500 đơn duy nhất):**
  - **8 ô rỗng bất hợp lệ** trên các cột bắt buộc (`Province`, `Sales_Channel`, `Quantity`, `Order_Status`).
  - **6 dòng lỗi `Quantity`** (gồm 4 dòng `<= 0`/rỗng và 2 dòng ngoại lai `>= 100`).
  - **5 dòng `Shipping_Fee_VND < 0`**.
  - **6 dòng mâu thuẫn logic** (`Order_Status = "Hoàn thành"` nhưng vẫn có dữ liệu tại `Return_Reason`).
- **Phân bổ trạng thái sau khử trùng (500 đơn):** `Hoàn thành` (**382** đơn), `Đã hủy` (**60** đơn), `Hoàn trả` (**56** đơn), `(Trống)` (**2** đơn).
- **Doanh thu thuần hợp lệ (chỉ tính đơn `Hoàn thành` đạt chuẩn `Record_Quality_Flag = "Hợp lệ"`):** **376 đơn** — Tổng doanh thu thuần: **207,472,000 VNĐ**.
- **`coolmate_province_channel_dict.csv`:** Bảng từ điển chuẩn gồm **16 dòng** (`PRV-01`..`PRV-10`, `CHN-01`..`CHN-06`) làm căn cứ ánh xạ `Raw_Value` → `Standard_Value`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 90 phút)

> **Lưu ý phạm vi kiến thức Session 03:** Trọng tâm buổi học là tổng hợp thao tác thu thập và làm sạch cơ bản của Session 01–02 (`Filter`, `Status Bar`, `Remove Duplicates`, `Find & Replace`, `Conditional Formatting`, `Data Validation`). Toàn bộ các hàm hỗ trợ kiểm đếm và kiểm tra điều kiện (`COUNTA`, `COUNTBLANK`, `COUNTIF`, `COUNTIFS`, `AND`) trong bài đều là **công thức mẫu dán sẵn** để sinh viên áp dụng trực tiếp trên tab `02_Audit_Log` và Conditional Formatting (hoặc sinh viên có thể thay thế bằng thao tác lọc `Filter (Blanks)` kết hợp đếm `COUNT` trên `Status Bar` mà không cần dùng hàm). Các hàm này sẽ được học chính thức ở Session 04 và Session 06.

### Nhiệm vụ 1: Thiết kế cấu trúc thu thập chuẩn và Kiểm toán 5 nhóm lỗi trước khi sửa (15 phút — Vận dụng cơ bản — 20%)
1. **Thu thập dữ liệu chuẩn (5 phút):** Phác thảo cấu trúc một biểu mẫu **Google Form** nội bộ cho đội CSKH/Vận hành ghi nhận đơn hoàn trả (gồm ít nhất 6 trường bắt buộc: `Order_ID`, `Province` dạng Dropdown, `Sales_Channel` dạng Dropdown, `Quantity` ràng buộc số nguyên > 0, `Order_Status` dạng Dropdown, `Return_Reason` chỉ mở khi hoàn trả/hủy) vào Phiếu trình bày.
2. **Khởi tạo & Kiểm toán trước làm sạch (10 phút):** Tạo tệp Google Sheets `DA101_S03_[HoTen]_[MaSV]`, nhập `coolmate_multichannel_orders_dirty.csv` vào tab `01_Raw_Data` (đóng băng dòng 1). Tạo tab `02_Audit_Log` và dùng `Filter` kết hợp `Status Bar` (hoặc dán khung công thức kiểm đếm sẵn bên dưới) để thống kê đủ 5 nhóm lỗi:
   - Tổng số dòng thô: `=COUNTA('01_Raw_Data'!A2:A521)`
   - Số ô trống trên cột `Province`: `=COUNTBLANK('01_Raw_Data'!E2:E521)` *(tương tự cho `F`, `H`, `K`)* — giải thích vì sao ô trống ở cột `Return_Reason` của đơn `Hoàn thành` **không** phải lỗi dữ liệu.
   - Số dòng `Quantity <= 0`: `=COUNTIF('01_Raw_Data'!H2:H521, "<=0")`; số dòng `Quantity >= 100`: `=COUNTIF('01_Raw_Data'!H2:H521, ">=100")`; số dòng `Shipping_Fee_VND < 0`: `=COUNTIF('01_Raw_Data'!J2:J521, "<0")`.
   - Số dòng mâu thuẫn logic (`Hoàn thành` nhưng có `Return_Reason`): dùng `Filter` chọn `Order_Status = "Hoàn thành"` và `Return_Reason` bỏ chọn `(Blanks)` rồi đọc `COUNT` trên `Status Bar` (hoặc dán `=COUNTIFS('01_Raw_Data'!K2:K521, "Hoàn thành", '01_Raw_Data'!L2:L521, "<>")`).

### Nhiệm vụ 2: Thực thi quy trình làm sạch chuẩn trên tab riêng biệt (30 phút — Vận dụng nâng cao — 30%)
Nhân bản `01_Raw_Data` sang tab `03_Clean_Data` và xử lý tuần tự theo từ điển `coolmate_province_channel_dict.csv`:
1. **Loại bỏ trùng lặp:** Sử dụng **Data → Data cleanup → Remove duplicates** theo cột `Order_ID` để loại bỏ đúng **20 dòng trùng** (còn **500 đơn duy nhất**).
2. **Chuẩn hóa danh mục bằng `Find & Replace` (`Ctrl + H`, bật *Match entire cell contents*):**
   - `Province`: chuẩn hóa theo bảng `coolmate_province_channel_dict.csv` (`HCM`/`SG` → `TP.HCM`, `HN`/`Ha Noi` → `Hà Nội`, `DN`/`Da Nang` → `Đà Nẵng`, `BD` → `Bình Dương`, `HP` → `Hải Phòng`).
   - `Sales_Channel`: chuẩn hóa về đúng 3 kênh (`Website`, `Shopee Mall`, `TikTok Shop`).
   - `Order_Status`: chuẩn hóa về đúng 3 trạng thái (`Hoàn thành`, `Hoàn trả`, `Đã hủy`).
3. **Xử lý ô trống, miền giá trị và mâu thuẫn logic:**
   - Lọc các ô rỗng tại `Province`, `Sales_Channel`, `Order_Status` và điền `"Chưa xác định"` (không tự ý suy đoán).
   - Tạo cột `Record_Quality_Flag` ở cột `M`: lọc lần lượt từng nhóm lỗi (`Quantity <= 0` hoặc rỗng, `Quantity >= 100`, `Shipping_Fee_VND < 0`, và 6 dòng mâu thuẫn `Hoàn thành` + có `Return_Reason`) để gắn nhãn mô tả loại lỗi cần đối soát (ví dụ `"Lỗi số lượng"`, `"Lỗi phí ship âm"`, `"Lỗi mâu thuẫn trạng thái"`); các dòng sạch còn lại điền `"Hợp lệ"`.

### Nhiệm vụ 3: Đánh giá tác động sai lệch Trước – Sau làm sạch và phân tích kênh hoàn trả (25 phút — Phân tích — 30%)
Trên tab `02_Audit_Log` (Phần 2 — Đối chiếu Sau làm sạch):
1. Thêm cột `Order_Value_VND` (`=H2*I2`) trên tab `03_Clean_Data` (hoặc dùng `Filter` kết hợp `Status Bar`) để so sánh **Tổng sản lượng** và **Tổng doanh thu ước tính** giữa dữ liệu thô chưa làm sạch và tập dữ liệu sạch hợp lệ (`Record_Quality_Flag = "Hợp lệ"` và `Order_Status = "Hoàn thành"`, đối chiếu chuẩn **376 đơn — 207,472,000 VNĐ**). Tính chênh lệch tuyệt đối và phần trăm để chứng minh rủi ro báo cáo trên dữ liệu bẩn.
2. Trên tab `03_Clean_Data`, lọc `Record_Quality_Flag = "Hợp lệ"`, lần lượt lọc theo từng kênh (`Website`, `Shopee Mall`, `TikTok Shop`) kết hợp `Order_Status` (hoặc dùng khung mẫu `=COUNTIFS('03_Clean_Data'!$M$2:$M$501, "Hợp lệ", '03_Clean_Data'!$F$2:$F$501, "Shopee Mall", '03_Clean_Data'!$K$2:$K$501, "Hoàn trả")`) để lập bảng thống kê số đơn `Hoàn thành`, `Hoàn trả`, `Đã hủy` theo 3 kênh. Xác định **kênh có tỷ lệ hoàn trả cao nhất** và lọc cột `Return_Reason` để chỉ ra **lý do hoàn trả phổ biến nhất**.

### Nhiệm vụ 4: Thiết lập hàng rào phòng ngừa lỗi và Đề xuất 03 quy tắc Data Validation / nhập liệu (20 phút — Sáng tạo — 20%)
1. Trên tab `03_Clean_Data`, cài đặt **Data Validation** (`Reject the input`) cho `Province`, `Sales_Channel`, `Order_Status` (Dropdown), `Quantity` (`Between 1 and 50`) và `Shipping_Fee_VND` (`Greater than or equal to 0`).
2. Thiết lập quy tắc **Conditional Formatting** cảnh báo màu đỏ cho lỗi mâu thuẫn chéo trường trên cột `L2:L501` bằng **công thức mẫu dán sẵn**: `=AND($K2="Hoàn thành", $L2<>"")`.
3. Đề xuất **03 quy tắc Data Validation / nhập liệu** gắn trực tiếp với công cụ Google Sheets/Google Forms vừa cài đặt gửi cho đội vận hành 3 kênh nhằm chấm dứt triệt để 5 nhóm lỗi vừa kiểm toán mà không cần đầu tư phần mềm mới.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S03_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Nguyên trạng 520 dòng thô.
   - Tab `02_Audit_Log`: Bảng kiểm toán 5 nhóm lỗi (Trước/Sau), bảng định lượng mức độ sai lệch doanh thu/sản lượng và bảng tỷ lệ hoàn trả theo 3 kênh.
   - Tab `03_Clean_Data`: Bảng 500 đơn duy nhất đã chuẩn hóa theo từ điển, gắn cờ `Record_Quality_Flag`, thiết lập đủ Data Validation và Conditional Formatting cảnh báo logic.
2. **Phiếu trình bày bài làm:** Điền đầy đủ kết quả (kèm cấu trúc Google Form và 03 quy tắc Data Validation / nhập liệu) vào `BTTH/DA101_S03_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Thiết kế biểu mẫu thu thập & Kiểm toán đủ 5 nhóm lỗi trước làm sạch (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Phác thảo đủ 6 trường biểu mẫu Google Form có ràng buộc đầu vào; kiểm đếm chính xác 100% đủ 5 nhóm lỗi trên `02_Audit_Log` và giải thích đúng bản chất ô trống hợp lệ tại `Return_Reason`.
  - *Khá (1.4 – 1.7):* Phát hiện 4/5 nhóm lỗi hoặc cấu trúc biểu mẫu thu thập còn thiếu ràng buộc kiểu dữ liệu.
  - *Trung bình (1.0 – 1.3):* Chỉ kiểm kê được 2–3 nhóm lỗi cơ bản, bỏ sót lỗi mâu thuẫn logic.
  - *Chưa đạt (< 1.0):* Không có bảng Audit Log trước khi làm sạch.
- **Tiêu chí 2 — Chất lượng thực thi làm sạch trên tab `03_Clean_Data` (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Loại bỏ đúng 20 dòng trùng (còn 500 đơn), chuẩn hóa 100% `Province`, `Sales_Channel`, `Order_Status` khớp `coolmate_province_channel_dict.csv`; phân loại minh bạch toàn bộ dòng ngoại lai/âm/mâu thuẫn bằng `Record_Quality_Flag`, tuyệt đối không tự ý điền số liệu thiếu căn cứ.
  - *Khá (2.1 – 2.6):* Làm sạch tốt đa số cột nhưng còn sót 1–2 biến thể hoặc chưa gắn cờ rõ cho 1 nhóm ngoại lai.
  - *Trung bình (1.5 – 2.0):* Xóa tùy tiện các dòng lỗi khiến mất dấu vết đối soát hoặc còn sót nhiều nhãn sai.
  - *Chưa đạt (< 1.5):* Dữ liệu sau làm sạch vẫn còn trùng lặp và sai lệch danh mục.
- **Tiêu chí 3 — Phân tích chênh lệch Trước/Sau và phát hiện kênh hoàn trả (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Tính chính xác độ lệch sản lượng và doanh thu (khớp Control Total **376 đơn — 207,472,000 VNĐ**); chỉ ra đúng kênh có tỷ lệ hoàn trả cao nhất và lý do phổ biến nhất từ dữ liệu.
  - *Khá (2.1 – 2.6):* Tính đúng chỉ số theo kênh nhưng lập luận về tác động sai lệch dữ liệu chưa sâu.
  - *Trung bình (1.5 – 2.0):* Tính toán còn sai sót hoặc chưa lọc theo `Record_Quality_Flag = "Hợp lệ"`.
  - *Chưa đạt (< 1.5):* Không có bảng đối chiếu Trước/Sau và phân tích kênh.
- **Tiêu chí 4 — Hàng rào Data Validation, cảnh báo logic và đề xuất 03 quy tắc nhập liệu (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Cài đủ Data Validation + Conditional Formatting bắt lỗi chéo trường hoạt động đúng; đề xuất 03 quy tắc Data Validation / nhập liệu thực tế, gắn với công cụ đã cài và áp dụng ngay được cho 3 kênh.
  - *Khá (1.4 – 1.7):* Có Data Validation đầy đủ nhưng thiếu cảnh báo lỗi chéo trường hoặc 03 quy tắc nhập liệu còn chung chung.
  - *Trung bình (1.0 – 1.3):* Chỉ làm một trong hai phần (cài Validation hoặc đề xuất quy tắc nhập liệu).
  - *Chưa đạt (< 1.0):* Thiếu cả cấu hình phòng ngừa và đề xuất quy tắc nhập liệu.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Sinh viên hoàn thiện trực tiếp trên Google Sheets trong 90 phút tại lớp và nộp đường dẫn (chế độ `Viewer`) kèm Phiếu trình bày trước khi kết thúc buổi học.
- Kiểm tra kỹ không để công thức lỗi (`#REF!`, `#NAME?`, `#VALUE!`) trên tab `02_Audit_Log` và `03_Clean_Data`.
