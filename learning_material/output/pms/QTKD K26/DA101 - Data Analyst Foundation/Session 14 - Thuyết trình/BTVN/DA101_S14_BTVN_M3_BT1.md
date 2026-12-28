# Bài tập về nhà: Chẩn đoán hiệu suất và cấu trúc bài thuyết trình tại PNJ (Vàng bạc Đá quý Phú Nhuận)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S14_BTVN_M3_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 - CLO5 (Tổng hợp phân tích dữ liệu, xây dựng bộ biểu đồ minh họa và hoàn thiện kịch bản thuyết trình ra quyết định kinh doanh)
- **Session:** Session 14 - Thuyết trình
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**PNJ (Vàng bạc Đá quý Phú Nhuận)** (doanh nghiệp chế tác và bán lẻ trang sức vàng, bạc, kim cương hàng đầu tại Việt Nam) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **cả năm 2025** nhằm xử lý bài toán sự khác biệt về biên lợi nhuận và mức chiết khấu giữa các bộ sưu tập trang sức vàng 18K, kim cương, bạc PNJSilver và quà tặng trên 3 phân khúc khách hàng trình Ban Giám đốc. Hệ thống quản trị trích xuất tệp dữ liệu `pnj_final_capstone_raw_2025.csv` quy mô **750 dòng × 12 cột** kết hợp bảng tham chiếu `pnj_collection_store_master.csv` (7 dòng × 8 cột) phản ánh chi tiết dữ liệu theo Khu vực (`Region_Raw`), Kênh bán (`Channel_Raw`), Bộ sưu tập (`Collection_SKU_Combo`) và Phân khúc khách hàng (`Customer_Segment`: Gen Z & Millennial, Khách Gia đình & Cưới, Khách VIP & Đầu tư). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để chẩn đoán nguyên nhân gốc rễ, phát hiện điểm dị biệt và so sánh chi phí cơ hội giữa các phương án can thiệp.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Kinh doanh (Business Data Analyst)** tại **PNJ (Vàng bạc Đá quý Phú Nhuận)**, bạn được giao chủ trì xử lý bộ dữ liệu `pnj_final_capstone_raw_2025.csv` (750 bản ghi) trong phạm vi *Thuyết trình*. Vấn đề thực tế cần tháo gỡ là sự khác biệt về biên lợi nhuận và mức chiết khấu giữa các bộ sưu tập trang sức vàng 18K, kim cương, bạc PNJSilver và quà tặng trên 3 phân khúc khách hàng trình Ban Giám đốc. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **50 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 14):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1hDdWJUu_nXGY448SiZ1uDEthcgT2g3WU)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`pnj_final_capstone_raw_2025.csv`** *(750 dòng × 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1kiTosR75EvcSQgkVPHKQRhzLIO0wpHjQrUt371LTpBw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1HMXiQEVnQEYAqQbhrvCZp2V-scs_sw1L/view)
  - **`pnj_collection_store_master.csv`** *(7 dòng × 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1UOfpCiwl3nBalM6dLlErKar4yAxTfBHFjDitTGgiEr0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1EHTti5Pio5nEHs0lwhVHMQbB1jBkbrU9/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1a1K4hprBLIWcmPRzVdzHN9_ylP5-LgiU/view)

#### Bảng trích xuất mẫu `pnj_final_capstone_raw_2025.csv` (5/750 dòng đầu × 12 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Region_Raw | Channel_Raw | Collection_SKU_Combo | Customer_Segment | Quantity | Unit_Price_Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PNJ25-7209 | 03-19-2025 | Miền Tây | cua hang pnj | BacSilver-BS03 | Gen Z & Millennial | 1 | 1.850.000 VNĐ |
| PNJ25-7221 | 18/11/2025 | TP.HCM | TMĐT | BacSilver-BS03 | Gen Z & Millennial | 1 | 1,850,000 VND |
| PNJ25-7270 | 2025-03-03 | TP.HCM | Cửa hàng PNJ | Vang18K-VG01 | Khách Gia đình & Cưới | 2 | 14.200.000 VNĐ |
| PNJ25-7261 | 11-11-2025 | HCM | Cửa hàng PNJ | KimCuong-KC02 | Khách VIP & Đầu tư | 2 | 48.000.000 VNĐ |
| PNJ25-7200 | 2025-12-26 | TP.HCM | Sàn TMĐT Mall | QuaTang-QT04 | Khách Gia đình & Cưới | 2 | 5.800.000đ |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`pnj_final_capstone_raw_2025.csv`:** Tổng **750 dòng thô × 12 cột** (30 dòng trùng lặp chính xác -> còn 720 dòng duy nhất; 16 dòng lỗi số lượng (âm, bằng 0 hoặc trống)).
  - Phân bổ trạng thái sau khi khử trùng: `Hoàn thành`: 627, `Đã hủy`: 93.
  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **613**.
  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **14,452,730,000 VNĐ**.
  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **5,142,960,000 VNĐ**.
  - Tổng lợi nhuận ròng hợp lệ (`Valid Net Profit`): **4,287,310,000 VNĐ**.
- **`pnj_collection_store_master.csv`:** Bảng danh mục tham chiếu chuẩn gồm **7 dòng × 8 cột** (gồm các trường chính: `Master_ID`, `Collection_SKU_Combo`, `Collection_Code`, `Collection_Name`, `Primary_Segment`, `Target_Gross_Margin_Pct`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Xây dựng sổ làm việc 3 tab (`01_Raw_Data`, `02_Processing`, `03_Presentation_Summary`) từ `pnj_final_capstone_raw_2025.csv` (750 dòng), chuẩn hóa dữ liệu (30 dòng trùng `Order_ID`, 16 dòng `Quantity` lỗi, định dạng ngày hỗn hợp ở `Order_Date_Raw`, đơn giá lẫn ký tự tiền tệ ở `Unit_Price_Raw`, tên vùng/kênh chưa chuẩn ở `Region_Raw`, `Channel_Raw` và chữ hoa/thường ở `Order_Status_Raw`) và đối soát khớp 100% Control Totals kết hợp đối chiếu bảng chuẩn `pnj_collection_store_master.csv` để so sánh biên lợi nhuận gộp mục tiêu (`Target_Gross_Margin_Pct`), biên đóng góp mục tiêu (`Target_Contribution_Margin_Pct`) và trần chiết khấu (`Max_Discount_Rate_Pct`) của 7 mã bộ sưu tập từ `pnj_collection_store_master.csv`.
2. Phân tích đa chiều theo Khu vực (`Region_Raw`), Kênh bán (`Channel_Raw`), Bộ sưu tập (`Collection_SKU_Combo`) và Phân khúc khách hàng (`Customer_Segment`: Gen Z & Millennial, Khách Gia đình & Cưới, Khách VIP & Đầu tư) (dùng Pivot Table + `Slicer` + công thức tính tỷ lệ theo trọng số tổng tránh bẫy trung bình cộng) và thiết kế **02–03 biểu đồ Highlight** kèm `Action Title` rõ thông điệp cho từng luận điểm.
3. Chẩn đoán **nguyên nhân gốc rễ** của chênh lệch biên lợi nhuận giữa các dòng trang sức/vàng hoặc phân khúc khách hàng tại **PNJ (Vàng bạc Đá quý Phú Nhuận)**, định lượng tác động tài chính.
4. Hoàn thiện **kịch bản thuyết trình 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`), so sánh **chi phí cơ hội của 02 phương án** và chuẩn bị câu trả lời cho **02 câu hỏi phản biện khó**.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **350 - 430 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 750 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `pnj_final_capstone_raw_2025.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức hoặc Pivot Table động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 4 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho PNJ (Vàng bạc Đá quý Phú Nhuận):** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `pnj_final_capstone_raw_2025.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 750 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals và đối chiếu đầy đủ bảng chuẩn `pnj_collection_store_master.csv`.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 750 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng và đối chiếu đầy đủ bảng chuẩn `pnj_collection_store_master.csv` nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `pnj_final_capstone_raw_2025.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `pnj_final_capstone_raw_2025.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 3: Phân tích (PT): chuẩn hóa dữ liệu, phân tích đa chiều đúng trọng số tổng bằng Pivot Table/`Slicer` và thiết kế 2–3 biểu đồ Highlight + `Action Title` cho thuyết trình; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 750 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức hoặc Pivot Table chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho PNJ (Vàng bạc Đá quý Phú Nhuận) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 3: Phân tích (PT): chẩn đoán chính xác nguyên nhân gốc rễ, so sánh chi phí cơ hội của 02 phương án và hoàn thiện kịch bản thuyết trình 4 phần kèm trả lời 02 câu hỏi phản biện; mọi lập luận đều dẫn chứng chính xác từ `pnj_final_capstone_raw_2025.csv` và đối chiếu đầy đủ bảng chuẩn `pnj_collection_store_master.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **PNJ (Vàng bạc Đá quý Phú Nhuận)** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **PNJ (Vàng bạc Đá quý Phú Nhuận)** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 750 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `pnj_final_capstone_raw_2025.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **350 - 430 từ**, trình bày mạch lạc đầy đủ 4 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 4 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
