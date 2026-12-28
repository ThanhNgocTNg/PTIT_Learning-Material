# Bài tập về nhà: Đối soát đa chiều và kiểm tra chất lượng dữ liệu tại FPT Long Châu

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S08_BTVN_M2_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1, CLO2, CLO3 (Tổng hợp quy trình làm sạch dữ liệu thô đa lỗi và tính toán bộ KPI kinh doanh bằng hàm điều kiện)
- **Session:** Session 08 - Kiểm tra giữa môn
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**FPT Long Châu** (chuỗi nhà thuốc bán lẻ trực thuộc FPT Retail với mạng lưới phủ rộng toàn quốc) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **Quý 1/2025 (tháng 01–03/2025)** nhằm xử lý bài toán tỷ lệ đơn hủy và sai lệch doanh thu giữa ứng dụng di động, website và nhà thuốc trực tiếp khi đối chiếu với chỉ tiêu quý của 36 nhà thuốc. Hệ thống quản trị trích xuất tệp dữ liệu `longchau_midterm_raw_sales.csv` quy mô **525 dòng × 12 cột** kết hợp bảng tham chiếu `longchau_pharmacy_directory.csv` (36 dòng × 8 cột) phản ánh chi tiết dữ liệu theo Khu vực (`Region_Raw`), Kênh bán (`Channel_Raw`), Mã nhà thuốc (`Pharmacy_Code`) và Nhóm hàng (`SKU_Group_Combo`). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để đối soát dữ liệu đa chiều và phát hiện các khoảng cách hiệu suất trọng yếu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu (Junior Data Analyst)** tại **FPT Long Châu**, bạn được giao chủ trì xử lý bộ dữ liệu `longchau_midterm_raw_sales.csv` (525 bản ghi) trong phạm vi *Kiểm tra giữa môn*. Vấn đề thực tế cần tháo gỡ là tỷ lệ đơn hủy và sai lệch doanh thu giữa ứng dụng di động, website và nhà thuốc trực tiếp khi đối chiếu với chỉ tiêu quý của 36 nhà thuốc. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **45 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 08):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1Rj8ZMWDdTJ0fXsQiNnBl6_etLWquRsE6)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`longchau_midterm_raw_sales.csv`** *(525 dòng × 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1zx4YmGyAg8-SiX_FVqVWUXVeTQCSVj4dCVAZkYeJ6Bk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1XH_jet-s3EDmmOg-klMhgT--MeqcGxPM/view)
  - **`longchau_pharmacy_directory.csv`** *(36 dòng × 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/12wLrb2xRbkJon1e-GcgLOyeMvDV815R8dLaOaKZ0zMY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ib2ZpqiXwHOtDhRCTDCB3P8W1JCmH_7s/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/189XFWe3ILlnPByCUdaABMXHzEVMI_jmU/view)

#### Bảng trích xuất mẫu `longchau_midterm_raw_sales.csv` (5/525 dòng đầu × 12 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Region_Raw | Pharmacy_Code | Channel_Raw | SKU_Group_Combo | Customer_Name_Raw | Quantity |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| LCQ1-5380 | 21/03/2025 | HN | NT-HN-08 | App Long Châu | LC04-ThietBiYTe-Cai | lê   quốc  GIANG | 2 |
| LCQ1-5229 | 2025-03-28 | Đà Nẵng | NT-DN-04 | App Long Châu | LC03-DuocMyPham-Tuyp | HOÀNG  hải   hà | 0 |
| LCQ1-5048 | 03-09-2025 | TP.HCM | NT-HCM-03 | app long chau | LC04-ThietBiYTe-Cai | vũ   hải  GIANG | 3 |
| LCQ1-5422 | 01-08-2025 | Hà Nội | NT-HN-04 | App Long Châu | LC02-ThucPhamChucNang-Lo | TRỊNH THỊ   AN | 3 |
| LCQ1-5359 | 2025-01-20 | Hà Nội | NT-HN-04 | App Long Châu | LC01-ThuocKeDon-Hop | Dương   THANH  Quân | 1 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`longchau_midterm_raw_sales.csv`:** Tổng **525 dòng thô × 12 cột** (25 dòng trùng lặp chính xác -> còn 500 dòng duy nhất; 15 dòng lỗi số lượng (âm, bằng 0 hoặc trống)).
  - Phân bổ trạng thái sau khi khử trùng: `Hoàn thành`: 420, `Đã hủy`: 80.
  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **407**.
  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **307,230,000 VNĐ**.
  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **100,962,000 VNĐ**.
  - Tổng lợi nhuận ròng hợp lệ (`Valid Net Profit`): **92,861,000 VNĐ**.
- **`longchau_pharmacy_directory.csv`:** Bảng danh mục tham chiếu chuẩn gồm **36 dòng × 8 cột** (gồm các trường chính: `Pharmacy_Code`, `Pharmacy_Name`, `Standard_City`, `Store_Format`, `Quarterly_Target_Rev_VND`, `Target_Gross_Margin_Pct`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Tổ chức 2 tab `01_Raw_Data` và `02_Cleaned_Data` từ `longchau_midterm_raw_sales.csv` (525 dòng), làm sạch triệt để các lỗi (25 dòng trùng `Order_ID`, 15 dòng `Quantity` lỗi (âm, bằng 0 hoặc trống), định dạng ngày hỗn hợp ở `Order_Date_Raw`, đơn giá lẫn ký tự tiền tệ ở `Unit_Price_Raw`, viết tắt/lệch chính tả ở `Region_Raw`, `Channel_Raw`, `Order_Status_Raw` và khoảng trắng thừa ở `Customer_Name_Raw`), gắn cờ đơn hợp lệ bằng hàm `IF`/`AND` và đối soát khớp 100% Control Totals kết hợp đối chiếu bảng chuẩn `longchau_pharmacy_directory.csv` để so sánh chỉ tiêu doanh thu quý (`Quarterly_Target_Rev_VND`), biên lợi nhuận gộp mục tiêu (`Target_Gross_Margin_Pct`) và trần tỷ lệ hủy (`Max_Cancel_Rate_Pct`) theo `Pharmacy_Code` từ `longchau_pharmacy_directory.csv`.
2. Tại tab `03_KPI_Summary`, xây dựng bảng đối soát đa chiều theo Khu vực (`Region_Raw`), Kênh bán (`Channel_Raw`), Mã nhà thuốc (`Pharmacy_Code`) và Nhóm hàng (`SKU_Group_Combo`) sử dụng `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` có **khóa tham chiếu tuyệt đối `$` và bọc `IFERROR`** để tính doanh thu thuần, lợi nhuận gộp, biên lợi nhuận gộp và tỷ lệ đơn hủy/hoàn trả.
3. Xác định **02 khoảng cách hiệu suất lớn nhất** tại **FPT Long Châu** (nêu rõ cơ chế phát sinh chênh lệch từ số liệu) và đề xuất **02 giải pháp điều chỉnh có chỉ tiêu đo lường cụ thể**.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **300 - 380 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 525 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `longchau_midterm_raw_sales.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 3 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho FPT Long Châu:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `longchau_midterm_raw_sales.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 525 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals và đối chiếu đầy đủ bảng chuẩn `longchau_pharmacy_directory.csv`.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 525 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng và đối chiếu đầy đủ bảng chuẩn `longchau_pharmacy_directory.csv` nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `longchau_midterm_raw_sales.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `longchau_midterm_raw_sales.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 2: Vận dụng nâng cao (VDNC): làm sạch dữ liệu đa lỗi, gắn cờ hợp lệ bằng `IF`/`AND` và lập bảng đối soát đa chiều bằng `SUMIFS`/`COUNTIFS`/`AVERAGEIFS` có khóa `$` và bọc `IFERROR`; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 525 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho FPT Long Châu (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 2: Vận dụng nâng cao (VDNC): chỉ ra chính xác 02 khoảng cách hiệu suất lớn nhất, giải thích cơ chế phát sinh từ dữ liệu và đề xuất 02 giải pháp có chỉ tiêu đo lường cụ thể; mọi lập luận đều dẫn chứng chính xác từ `longchau_midterm_raw_sales.csv` và đối chiếu đầy đủ bảng chuẩn `longchau_pharmacy_directory.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **FPT Long Châu** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **FPT Long Châu** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 525 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `longchau_midterm_raw_sales.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **300 - 380 từ**, trình bày mạch lạc đầy đủ 3 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 3 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
