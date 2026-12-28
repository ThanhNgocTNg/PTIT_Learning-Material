# Bài tập về nhà: Thực hành tổng hợp làm sạch dữ liệu xuất thô Quý 1 đầu-cuối tại Biti's Hunter

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S05_BTVN_M2_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành tổng hợp quy trình thu thập, kiểm toán và làm sạch dữ liệu nâng cao đầu-cuối sẵn sàng cho phân tích)
- **Session:** Session 05 - Thực hành thu thập và làm sạch dữ liệu
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Biti's Hunter** (thương hiệu giày thể thao phân phối đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 1/2025 (01/2025 – 03/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bitis_hunter_q1_dirty_export.csv` quy mô **540 dòng × 9 cột**, phản ánh hoạt động thực tế theo các chiều Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`). Đồng thời, bạn có bảng chuẩn SLA & Kênh bán hàng (`bitis_hunter_channel_sla_ref.csv`, 7 dòng × 8 cột) ánh xạ tên kênh viết sai (`Raw_Channel_Alias` -> `Standard_Channel`) kèm chuẩn SLA xác nhận, giao hàng và trần tỷ lệ hủy đơn để làm căn cứ đối chiếu. Tệp xuất thô Quý 1/2025 (`540` dòng) của Biti's Hunter hội tụ đầy đủ lỗi thực tế: `20` bản ghi trùng lặp, `12` dòng số lượng không hợp lệ, cột ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tên kênh viết tắt lộn xộn (`cua hang`, `Website`...), cột `Customer_Full_Info` gộp `Họ tên | Mã tỉnh`, cột `SKU_Spec_Combo` gộp 4 thông tin, đơn giá/chiết khấu dính đơn vị tiền tệ và trạng thái viết hoa/thường lẫn lộn. Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `bitis_hunter_q1_dirty_export.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **Biti's Hunter**, bạn được giao xử lý trọn bộ dữ liệu `bitis_hunter_q1_dirty_export.csv` (540 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (Audit Log, khử trùng lặp, chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách trường ghép bằng `SPLIT/LEFT/MID/RIGHT`, làm sạch chuỗi và đơn vị tiền tệ bằng `TRIM/PROPER/SUBSTITUTE/VALUE`, gắn cờ hợp lệ `Valid_Flag` (hoặc `SLA_Flag`) bằng hàm `IF` cơ bản và đối soát qua Filter/Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Biti's Hunter.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1sW4zxfsb-B3-DEg6Ei2Q-afsXLOzF1sj)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`bitis_hunter_q1_dirty_export.csv`** *(540 dòng × 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1GW2Cai1rFfo_pY2iGCHleBc8YiCQ-TW1SFjIOiBpNu8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1yqiz1vJuB5qmA__-rQAAYMNjxFbLMs4Z/view)
  - **`bitis_hunter_channel_sla_ref.csv`** *(7 dòng × 8 cột — Biti's Hunter — Chuẩn SLA & Kênh bán hàng)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1IMo91kcIJejS4pRrY8uxTLyp2tSnsUUCviXHtI1EMS0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ustTOu0znnlf6rrycm05g6iL1rSZ9QHe/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1q6MFK1t-Sunxc0MQF0jfgMeUH5JLq5fE/view)

#### Bảng trích xuất mẫu `bitis_hunter_q1_dirty_export.csv` (5/540 dòng đầu — hiển thị 9/9 cột tiêu biểu):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Channel_Raw | Customer_Full_Info | SKU_Spec_Combo | Quantity | Unit_Price_Raw | Promo_Discount_Raw | Order_Status_Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| BHQ1-4087 | 21/01/2025 | Website | LÝ  thu   huyền   \| HP | HSW25-Street-Trang-43 | 3 | 999.000 VNĐ | 50.000 đ | hoàn thành |
| BHQ1-4086 | 01-13-2025 | cua hang | Trịnh   BẢO  Tuấn  \| DN | HSM25-HunterX-Xam-43 | 2 | 1390000 | 50000 | Hoàn thành |
| BHQ1-4325 | 2025-03-27 | Shopee | Hoàng   THỊ  Long  \| HP | HSM25-HunterX-Den-38 | 1 | 1,390,000 VND | 0đ | Đã hủy |
| BHQ1-4375 | 02-26-2025 | web | Võ   PHƯƠNG  Chi  \| HN | HSW25-Street-Trang-42 | 1 | 999.000 VNĐ | 50,000 VND | Hoàn thành |
| BHQ1-4398 | 2025-03-04 | Store | HỒ  đức   nam   \| HP | HSM25-HunterX-Xam-43 | 1 | 1390000 | 100,000 VND | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`bitis_hunter_q1_dirty_export.csv`:** **540 dòng × 9 cột** thô Quý 1/2025; sau khi khử **20 bản ghi trùng lặp** còn **520 dòng duy nhất**.
  - **Quy ước định dạng ngày trong `Order_Date_Raw`:** trộn 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.
  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **12** dòng; số đơn `Đã hủy` sau khử trùng: **89** đơn.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `12` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **421 đơn** | Tổng số lượng: **648 đôi** | Doanh thu thuần: **790.277.000 VNĐ**.
- **`bitis_hunter_channel_sla_ref.csv`:** Bảng tham chiếu chuẩn gồm **7 dòng × 8 cột** — Biti's Hunter — Chuẩn SLA & Kênh bán hàng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `bitis_hunter_q1_dirty_export.csv`, giữ nguyên 540 dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ kết hợp đối chiếu bảng chuẩn `bitis_hunter_channel_sla_ref.csv`.
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Bổ sung chuẩn hóa `Order_Date_Raw` về ngày chuẩn `YYYY-MM-DD` (xử lý đúng quy ước gạch ngang `MM-DD-YYYY`), kiểm tra MIN/MAX trong Quý 1/2025 và chuẩn hóa họ tên bằng `TRIM/PROPER`.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Dùng Filter + Status Bar tổng hợp số đơn Hoàn thành, số đơn `Đã hủy` (`89` đơn) và doanh thu thuần theo từng Kênh chuẩn (`Standard_Channel`), đối chiếu với ngưỡng `Max_Cancel_Rate_Pct` trong bảng SLA.

*Lưu ý quan trọng: Ở Session 05, sinh viên thực hành trọn vẹn quy trình làm sạch nâng cao đầu-cuối với nhóm hàm chuỗi/ngày/`IF` cơ bản; việc tổng hợp đối soát thực hiện qua Filter và Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (540 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức chuẩn hóa ngày 3 định dạng (`DATE/LEFT/MID/RIGHT`), làm sạch chuỗi/số chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho Biti's Hunter:** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bitis_hunter_q1_dirty_export.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 540 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 540 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bitis_hunter_q1_dirty_export.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật chuẩn hóa cột ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`) và đối soát 2 chiều (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Chuẩn hóa chính xác 100% cột ngày trộn 3 định dạng (xử lý đúng quy ước gạch ngang `MM-DD-YYYY`) bằng `IF` kết hợp `DATE/LEFT/MID/RIGHT`, kiểm tra `MIN/MAX` nằm gọn trong giai đoạn Quý 1/2025 (01/2025 – 03/2025) và tổng hợp chính xác theo 2 chiều yêu cầu bằng `Filter + Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Chuẩn hóa đúng ngày về định dạng thống nhất và đối soát đúng 2 chiều nhưng chưa kiểm chứng `MIN/MAX` hoặc còn thiếu bước bọc `TRIM` trước khi tách ngày.
  - *Khá (2.25 – < 2.8 điểm):* Xử lý được 2/3 định dạng ngày nhưng còn nhầm lẫn ngày/tháng ở định dạng gạch ngang `MM-DD-YYYY` hoặc thiếu 1 chiều đối soát.
  - *Trung bình (1.75 – < 2.25 điểm):* Sửa ngày thủ công bằng tay thay vì dùng công thức `DATE/LEFT/MID/RIGHT`, hoặc để sót nhiều ô ngày dạng chuỗi Text.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không chuẩn hóa được cột ngày đa định dạng hoặc cho ra ngày sai lệch khỏi kỳ dữ liệu.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho Biti's Hunter (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`)) kết hợp đối chiếu chuẩn `bitis_hunter_channel_sla_ref.csv` và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `bitis_hunter_q1_dirty_export.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của Biti's Hunter và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `bitis_hunter_q1_dirty_export.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
