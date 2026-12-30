# Bài tập về nhà: Thực hành chuẩn hóa dữ liệu xuất kho vận hành và tách mã quy cách SKU tại Juno

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S04_BTVN_M3_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)
- **Session:** Session 04 - Làm sạch dữ liệu nâng cao
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Juno** (thương hiệu giày dép và túi xách nữ với mạng lưới kho vận đa vùng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `juno_warehouse_dispatch_raw.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Kho xuất (`Warehouse_Hub`), Kênh đích (`Destination_Channel`), Dòng sản phẩm/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái (`Order_Status`). Nhật ký xuất kho vận hành năm 2025 của Juno (`400` dòng thô) gồm `16` bản ghi trùng lặp, `5` dòng số lượng lỗi, cột `Dispatch_Date_Raw` lẫn 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), cột `SKU_Spec_Combo` gộp 4 trường (`JN02-GiayBupBe-Kem-36`) và cột `Recipient_Name_Raw` nhiều khoảng trắng thừa. Tại vòng phân tích chuyên sâu (M3), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều Kho xuất (`Warehouse_Hub`), Kênh đích (`Destination_Channel`), Dòng sản phẩm/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái (`Order_Status`) để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)** tại **Juno**, bạn được giao xử lý trọn bộ dữ liệu `juno_warehouse_dispatch_raw.csv` (400 bản ghi) trong phạm vi kiến thức *Làm sạch dữ liệu nâng cao*. Ở mức độ **M3**, yêu cầu đặt ra là đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất bằng đúng nhóm công cụ của buổi học (nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Juno.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 04):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1ASTsuHxFWI-o-SwB-NAGzo4juloMpaCp)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`juno_warehouse_dispatch_raw.csv`** *(400 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1c60B06kzcSiGJYvkDXhLSWSo-bovDeoU0f3sb7syeMA/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1hOyk9OC_2aHFipGzML8VYME180DvbHMO/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1Uk7gS53JrGbxB9MC7nPX_1X7FEUqJjAg/view)

#### Bảng trích xuất mẫu `juno_warehouse_dispatch_raw.csv` (5/400 dòng đầu — hiển thị 9/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Dispatch_ID | Dispatch_Date_Raw | Warehouse_Hub | Destination_Channel | SKU_Spec_Combo | Recipient_Name_Raw | Quantity | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| JUNO04-1273 | 02-21-2025 | Kho Miền Bắc - HN | TikTok Shop | JN02-GiayBupBe-Kem-36 | Võ   Thị  TRANG | 2 | 760000 | Hoàn trả |
| JUNO04-1128 | 04/08/2025 | Kho Tổng TP.HCM | Website Juno.vn | JN01-GiayCaoGot-Den-37 | LÝ HẢI   HUYỀN | 1 | 445000 | Hoàn thành |
| JUNO04-1169 | 11-14-2025 | Kho Cần Thơ | TikTok Shop | JN01-GiayCaoGot-Den-37 | NGUYỄN NGỌC   BÌNH | 4 | 1980000 | Hoàn thành |
| JUNO04-1205 | 26/03/2025 | Kho Cần Thơ | Cửa hàng Juno | JN05-ViCamTay-Do-S | DƯƠNG NGỌC   LAN | 2 | 560000 | hoàn thành |
| JUNO04-1114 | 27/04/2025 | Kho Miền Trung - DN | Shopee Mall | JN05-ViCamTay-Do-S | Lê   Bảo  GIANG | 4 | 1150000 | Hoàn trả |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`juno_warehouse_dispatch_raw.csv`:** **400 dòng × 17 cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **16 bản ghi trùng lặp** còn **384 dòng duy nhất**.
  - **Quy ước định dạng ngày:** cột ngày thô trộn 3 định dạng gồm `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.
  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **5** dòng.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `5` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **300 đơn** | Doanh thu thuần: **341.675.000 VNĐ** | Lợi nhuận gộp: **178.282.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `juno_warehouse_dispatch_raw.csv`, giữ nguyên 400 dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ.
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Kết hợp `Valid_Flag` và Filter đa điều kiện để đối chiếu điểm SLA xuất kho (`Dispatch_SLA_Score`) và chi phí logistics (`Logistics_Cost_VND`) theo từng Kho xuất (`Warehouse_Hub`) và Trạng thái (`Order_Status`).
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Phân tích nguyên nhân phát sinh đơn hoàn trả (`41` đơn) hoặc hủy (`38` đơn) dựa trên cột `Dispatch_Note` và nhóm sản phẩm tách từ `SKU_Spec_Combo`.

*Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 450 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (400 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức chuẩn hóa và cờ kiểm tra `Valid_Flag` (`IF/AND`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 450 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Chẩn đoán nguyên nhân cho Juno:** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn cả năm 2025 (Q1–Q4/2025) bằng chứng cứ số liệu từ `juno_warehouse_dispatch_raw.csv`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `juno_warehouse_dispatch_raw.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `juno_warehouse_dispatch_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Phối hợp cờ `IF`/`AND`, bộ lọc đa điều kiện và phân tích đối chiếu trên các trường vừa tách (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Xây dựng chính xác cột kiểm tra logic `Valid_Flag` bằng `IF`/`AND` (kèm `03_Audit_Log` đầy đủ nếu tệp có trùng/lỗi) và phối hợp `Filter` đa điều kiện trên các cột vừa tách/chuẩn hóa để đối chiếu chính xác số liệu theo các lát cắt đa chiều.
  - *Giỏi (2.8 – < 3.15 điểm):* Lập đúng cột `Valid_Flag` và đối chiếu đúng các chiều chính nhưng còn thiếu 1 lát cắt phụ hoặc ghi chú lỗi trên `03_Audit_Log` chưa thật đầy đủ.
  - *Khá (2.25 – < 2.8 điểm):* Cờ `Valid_Flag` mới kiểm tra được 1 điều kiện đơn lẻ (chưa kết hợp `AND`) hoặc lọc đối chiếu còn sót vài dòng bất hợp lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Không tách bạch rõ các dòng hợp lệ với dòng hủy/hoàn trả/trễ hạn khi đối chiếu số liệu.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Viết sai logic hàm `IF`/`AND` hoặc dùng hàm vượt phạm vi buổi học.
- **Tiêu chí 3 — Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho Juno (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân tích sắc nét theo nhiều chiều dữ liệu thực có (Kho xuất (`Warehouse_Hub`), Kênh đích (`Destination_Channel`), Dòng sản phẩm/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái (`Order_Status`)), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại Juno trong giai đoạn cả năm 2025 (Q1–Q4/2025), mọi lập luận đều có con số dẫn chứng trực tiếp từ `juno_warehouse_dispatch_raw.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `juno_warehouse_dispatch_raw.csv` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng điểm chênh lệch nổi bật của Juno nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `juno_warehouse_dispatch_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 450 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M3, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
