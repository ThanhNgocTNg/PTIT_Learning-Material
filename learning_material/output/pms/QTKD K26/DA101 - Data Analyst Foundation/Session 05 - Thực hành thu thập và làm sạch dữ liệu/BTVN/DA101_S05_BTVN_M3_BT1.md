# Bài tập về nhà: Thực hành tổng hợp làm sạch dữ liệu xuất thô Quý 1 đầu-cuối tại Biti's Hunter

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S05_BTVN_M3_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành tổng hợp quy trình thu thập, kiểm toán và làm sạch dữ liệu nâng cao đầu-cuối sẵn sàng cho phân tích)
- **Session:** Session 05 - Thực hành thu thập và làm sạch dữ liệu
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Biti's Hunter** (thương hiệu giày thể thao phân phối đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 1/2025 (01/2025 – 03/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bitis_hunter_q1_dirty_export.csv` quy mô **540 dòng × 9 cột**, phản ánh hoạt động thực tế theo các chiều Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`). Đồng thời, bạn có bảng chuẩn SLA & Kênh bán hàng (`bitis_hunter_channel_sla_ref.csv`, 7 dòng × 8 cột) ánh xạ tên kênh viết sai (`Raw_Channel_Alias` -> `Standard_Channel`) kèm chuẩn SLA xác nhận, giao hàng và trần tỷ lệ hủy đơn để làm căn cứ đối chiếu. Tệp xuất thô Quý 1/2025 (`540` dòng) của Biti's Hunter hội tụ đầy đủ lỗi thực tế: `20` bản ghi trùng lặp, `12` dòng số lượng không hợp lệ, cột ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tên kênh viết tắt lộn xộn (`cua hang`, `Website`...), cột `Customer_Full_Info` gộp `Họ tên | Mã tỉnh`, cột `SKU_Spec_Combo` gộp 4 thông tin, đơn giá/chiết khấu dính đơn vị tiền tệ và trạng thái viết hoa/thường lẫn lộn. Tại vòng phân tích chuyên sâu (M3), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`) để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)** tại **Biti's Hunter**, bạn được giao xử lý trọn bộ dữ liệu `bitis_hunter_q1_dirty_export.csv` (540 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu*. Ở mức độ **M3**, yêu cầu đặt ra là đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất bằng đúng nhóm công cụ của buổi học (Audit Log, khử trùng lặp, chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách trường ghép bằng `SPLIT/LEFT/MID/RIGHT`, làm sạch chuỗi và đơn vị tiền tệ bằng `TRIM/PROPER/SUBSTITUTE/VALUE`, gắn cờ hợp lệ `Valid_Flag` (hoặc `SLA_Flag`) bằng hàm `IF` cơ bản và đối soát qua Filter/Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Biti's Hunter.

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
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Lập `03_Audit_Log` ghi đầy đủ dấu vết các lớp lỗi trên 520 dòng sau khử trùng và dùng Filter đa điều kiện đối chiếu doanh thu theo Kênh × Mã tỉnh (tách từ `Customer_Full_Info`) và theo Dòng giày × Size.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Phân tích kênh bán hàng nào có tỷ lệ hủy đơn vượt trần SLA trong `bitis_hunter_channel_sla_ref.csv` và chỉ ra nguyên nhân từ dữ liệu.

*Lưu ý quan trọng: Ở Session 05, sinh viên thực hành trọn vẹn quy trình làm sạch nâng cao đầu-cuối với nhóm hàm chuỗi/ngày/`IF` cơ bản; việc tổng hợp đối soát thực hiện qua Filter và Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 450 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (540 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức chuẩn hóa và cờ kiểm tra `Valid_Flag` (`IF/AND`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 450 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Chẩn đoán nguyên nhân cho Biti's Hunter:** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn Quý 1/2025 (01/2025 – 03/2025) bằng chứng cứ số liệu từ `bitis_hunter_q1_dirty_export.csv`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bitis_hunter_q1_dirty_export.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 540 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 540 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bitis_hunter_q1_dirty_export.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Phối hợp cờ `IF`/`AND`, bộ lọc đa điều kiện và phân tích đối chiếu trên các trường vừa tách (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Xây dựng chính xác cột kiểm tra logic `Valid_Flag` bằng `IF`/`AND` (kèm `03_Audit_Log` đầy đủ nếu tệp có trùng/lỗi) và phối hợp `Filter` đa điều kiện trên các cột vừa tách/chuẩn hóa để đối chiếu chính xác số liệu theo các lát cắt đa chiều.
  - *Giỏi (2.8 – < 3.15 điểm):* Lập đúng cột `Valid_Flag` và đối chiếu đúng các chiều chính nhưng còn thiếu 1 lát cắt phụ hoặc ghi chú lỗi trên `03_Audit_Log` chưa thật đầy đủ.
  - *Khá (2.25 – < 2.8 điểm):* Cờ `Valid_Flag` mới kiểm tra được 1 điều kiện đơn lẻ (chưa kết hợp `AND`) hoặc lọc đối chiếu còn sót vài dòng bất hợp lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Không tách bạch rõ các dòng hợp lệ với dòng hủy/hoàn trả/trễ hạn khi đối chiếu số liệu.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Viết sai logic hàm `IF`/`AND` hoặc dùng hàm vượt phạm vi buổi học.
- **Tiêu chí 3 — Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho Biti's Hunter (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân tích sắc nét theo nhiều chiều dữ liệu thực có (Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`)), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại Biti's Hunter trong giai đoạn Quý 1/2025 (01/2025 – 03/2025), mọi lập luận đều có con số dẫn chứng trực tiếp từ `bitis_hunter_q1_dirty_export.csv` và `bitis_hunter_channel_sla_ref.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `bitis_hunter_q1_dirty_export.csv` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng điểm chênh lệch nổi bật của Biti's Hunter nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `bitis_hunter_q1_dirty_export.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 450 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M3, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
