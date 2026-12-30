# Bài tập về nhà: Thực hành chuẩn hóa dữ liệu xuất kho vận hành và tách mã quy cách SKU tại Juno

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S04_BTVN_M2_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)
- **Session:** Session 04 - Làm sạch dữ liệu nâng cao
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Juno** (thương hiệu giày dép và túi xách nữ với mạng lưới kho vận đa vùng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `juno_warehouse_dispatch_raw.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Kho xuất (`Warehouse_Hub`), Kênh đích (`Destination_Channel`), Dòng sản phẩm/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái (`Order_Status`). Nhật ký xuất kho vận hành năm 2025 của Juno (`400` dòng thô) gồm `16` bản ghi trùng lặp, `5` dòng số lượng lỗi, cột `Dispatch_Date_Raw` lẫn 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), cột `SKU_Spec_Combo` gộp 4 trường (`JN02-GiayBupBe-Kem-36`) và cột `Recipient_Name_Raw` nhiều khoảng trắng thừa. Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `juno_warehouse_dispatch_raw.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **Juno**, bạn được giao xử lý trọn bộ dữ liệu `juno_warehouse_dispatch_raw.csv` (400 bản ghi) trong phạm vi kiến thức *Làm sạch dữ liệu nâng cao*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Juno.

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
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Chuẩn hóa cột `Dispatch_Date_Raw` từ 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) về ngày chuẩn, kiểm tra MIN/MAX trong năm 2025.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Dùng Filter + Status Bar tổng hợp số phiếu hoàn thành, tổng `Cartons_Count` và doanh thu thuần theo từng Kho xuất (`Warehouse_Hub`) và Kênh đích (`Destination_Channel`).

*Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (400 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức chuẩn hóa ngày 3 định dạng (`DATE/LEFT/MID/RIGHT`), làm sạch chuỗi/số chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho Juno:** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `juno_warehouse_dispatch_raw.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `juno_warehouse_dispatch_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật chuẩn hóa cột ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`) và đối soát 2 chiều (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Chuẩn hóa chính xác 100% cột ngày trộn 3 định dạng (xử lý đúng quy ước gạch ngang `MM-DD-YYYY`) bằng `IF` kết hợp `DATE/LEFT/MID/RIGHT`, kiểm tra `MIN/MAX` nằm gọn trong giai đoạn cả năm 2025 (Q1–Q4/2025) và tổng hợp chính xác theo 2 chiều yêu cầu bằng `Filter + Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Chuẩn hóa đúng ngày về định dạng thống nhất và đối soát đúng 2 chiều nhưng chưa kiểm chứng `MIN/MAX` hoặc còn thiếu bước bọc `TRIM` trước khi tách ngày.
  - *Khá (2.25 – < 2.8 điểm):* Xử lý được 2/3 định dạng ngày nhưng còn nhầm lẫn ngày/tháng ở định dạng gạch ngang `MM-DD-YYYY` hoặc thiếu 1 chiều đối soát.
  - *Trung bình (1.75 – < 2.25 điểm):* Sửa ngày thủ công bằng tay thay vì dùng công thức `DATE/LEFT/MID/RIGHT`, hoặc để sót nhiều ô ngày dạng chuỗi Text.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không chuẩn hóa được cột ngày đa định dạng hoặc cho ra ngày sai lệch khỏi kỳ dữ liệu.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho Juno (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Kho xuất (`Warehouse_Hub`), Kênh đích (`Destination_Channel`), Dòng sản phẩm/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái (`Order_Status`)) và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `juno_warehouse_dispatch_raw.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của Juno và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `juno_warehouse_dispatch_raw.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
