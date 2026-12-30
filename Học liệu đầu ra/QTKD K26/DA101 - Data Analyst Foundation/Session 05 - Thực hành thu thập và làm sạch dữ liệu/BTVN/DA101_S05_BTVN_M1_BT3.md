# Bài tập về nhà: Thực hành làm sạch dữ liệu vận đơn và đánh giá cam kết giao hàng SLA tại TikiNow Logistics

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S05_BTVN_M1_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành tổng hợp quy trình thu thập, kiểm toán và làm sạch dữ liệu nâng cao đầu-cuối sẵn sàng cho phân tích)
- **Session:** Session 05 - Thực hành thu thập và làm sạch dữ liệu
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**TikiNow Logistics** (đơn vị giao vận thương mại điện tử với dịch vụ giao nhanh theo cam kết SLA) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `tiki_express_shipment_raw.csv` quy mô **380 dòng × 15 cột**, phản ánh hoạt động thực tế theo các chiều Kho xuất phát (`Origin_Hub`), Tỉnh đích (`Destination_Province`), Gói dịch vụ (`Service_Tier`) và Trạng thái giao (`Delivery_Status`). Trung tâm Điều phối TikiNow Logistics cần làm sạch `380` vận đơn giao hàng năm 2025 (`tiki_express_shipment_raw.csv`) để đánh giá tỷ lệ giao đúng hạn SLA và tổng cước vận chuyển. Dữ liệu thô có `16` vận đơn trùng lặp, `5` dòng `Parcel_Qty` không hợp lệ (sau khử trùng), hai cột `Pickup_Date_Raw` và `Delivery_Date_Raw` trộn 3 định dạng ngày và cột `Recipient_Name_Raw` chưa chuẩn hóa. Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **TikiNow Logistics**, bạn được giao xử lý trọn bộ dữ liệu `tiki_express_shipment_raw.csv` (380 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (Audit Log, khử trùng lặp, chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách trường ghép bằng `SPLIT/LEFT/MID/RIGHT`, làm sạch chuỗi và đơn vị tiền tệ bằng `TRIM/PROPER/SUBSTITUTE/VALUE`, gắn cờ hợp lệ `Valid_Flag` (hoặc `SLA_Flag`) bằng hàm `IF` cơ bản và đối soát qua Filter/Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của TikiNow Logistics.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1sW4zxfsb-B3-DEg6Ei2Q-afsXLOzF1sj)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`tiki_express_shipment_raw.csv`** *(380 dòng × 15 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/128fEox_6apnOeW_a0Nv94R8ivP0pTvHbneTwfkvt9HU/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1VWmB0LNLtd4GYVp69p7pA3LZPVuUbpRl/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1q6MFK1t-Sunxc0MQF0jfgMeUH5JLq5fE/view)

#### Bảng trích xuất mẫu `tiki_express_shipment_raw.csv` (5/380 dòng đầu — hiển thị 10/15 cột tiêu biểu):
<div class="overflow-x-auto">

| Waybill_ID | Pickup_Date_Raw | Delivery_Date_Raw | Origin_Hub | Destination_Province | Service_Tier | SLA_Target_Hours | Actual_Delivery_Hours | Shipping_Fee_VND | Delivery_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TKWB05-1051 | 03/12/2025 | 2025-12-03 | Kho Tiki Liên Chiểu - DN | Hà Nội | TikiNOW 2H | 2 | 2.2 | 135000 | Giao thành công |
| TKWB05-1007 | 15/04/2025 | 15/04/2025 | Kho Tiki Tân Bình - HCM | Bình Dương | TikiPRO Hẹn giờ | 6 | 7.0 | 32000 | Hoàn hàng |
| TKWB05-1166 | 02/07/2025 | 02/07/2025 | Kho Tiki Liên Chiểu - DN | Hải Phòng | TikiNOW 2H | 2 | 0.0 | 0 | Giao thành công |
| TKWB05-1212 | 2025-01-09 | 11/01/2025 | Kho Tiki Tân Bình - HCM | Đà Nẵng | Giao Tiêu Chuẩn | 48 | 37.0 | 44000 | Hoàn hàng |
| TKWB05-1286 | 19/06/2025 | 2025-06-19 | Kho Tiki Tân Bình - HCM | Đà Nẵng | TikiPRO Hẹn giờ | 6 | 6.2 | 38000 | Hoàn hàng |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`tiki_express_shipment_raw.csv`:** **380 vận đơn × 15 cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **16 vận đơn trùng lặp** còn **364 vận đơn duy nhất**.
  - **Quy ước định dạng ngày (`Pickup_Date_Raw`, `Delivery_Date_Raw`):** trộn 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.
  - Số vận đơn `Parcel_Qty` bất hợp lệ sau khử trùng: **5** dòng; cơ cấu trạng thái sau khử trùng: `Giao thành công` (283), `Đang giao` (43), `Hoàn hàng` (38).
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + loại `5` dòng `Parcel_Qty` lỗi + chỉ tính vận đơn `Giao thành công`)*: **278 vận đơn** | Tổng phí vận chuyển (`Shipping_Fee_VND`): **17.068.000 VNĐ**.
  - **Chỉ số SLA giao vận:** **146 / 278** vận đơn giao đúng hạn (`Actual_Delivery_Hours <= SLA_Target_Hours`), tương ứng tỷ lệ đúng hạn SLA = **52,52%**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `tiki_express_shipment_raw.csv`, giữ nguyên 380 dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ.
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Sao lưu `01_Raw_Data`, chuẩn hóa `Delivery_Status` và chạy Remove Duplicates khử 16 vận đơn trùng về 364 dòng duy nhất; chuẩn hóa `Recipient_Name_Raw` bằng `TRIM/PROPER`.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Tạo cột `Valid_Flag` (kiểm tra `Parcel_Qty > 0` và `Delivery_Status = Giao thành công`) và cột `SLA_Flag` bằng hàm `IF(Actual_Delivery_Hours <= SLA_Target_Hours, "Đúng hạn", "Trễ hạn")`, đối soát Status Bar khớp `278` vận đơn Giao thành công / `17.068.000 VNĐ` phí ship / `146` vận đơn đúng hạn SLA (`52,52%`).

*Lưu ý quan trọng: Ở Session 05, sinh viên thực hành trọn vẹn quy trình làm sạch nâng cao đầu-cuối với nhóm hàm chuỗi/ngày/`IF` cơ bản; việc tổng hợp đối soát thực hiện qua Filter và Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (380 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức `TRIM/PROPER`, `SPLIT`, `SUBSTITUTE/VALUE` và cờ `Valid_Flag` (`IF`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho TikiNow Logistics:** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn cả năm 2025 (Q1–Q4/2025) đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `tiki_express_shipment_raw.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `tiki_express_shipment_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật hàm chuỗi (`TRIM/PROPER`), tách cột (`SPLIT`), chuyển số (`SUBSTITUTE/VALUE`) và cờ `IF` cơ bản (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Áp dụng chính xác 100% các hàm yêu cầu ở M1 (`TRIM/PROPER`, `SPLIT` bọc `TRIM`, `SUBSTITUTE/VALUE` và hàm `IF` cơ bản gắn `Valid_Flag`/`SLA_Flag`, cùng khử trùng nếu tệp có trùng), sạch lỗi `#VALUE!` và đối soát khớp 100% Control Totals qua `Filter + Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Công thức chuẩn hóa và `Valid_Flag` cho kết quả khớp Control Totals nhưng còn thiếu `TRIM` ở 1 cột tách phụ hoặc định dạng hiển thị tiền chưa đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Viết đúng hướng các hàm chuỗi/số và `IF` cơ bản nhưng còn sót vài ô lỗi `#VALUE!` hoặc lỗi khoảng trắng thừa làm lệch nhẹ kết quả lọc.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉnh sửa thủ công phần lớn dữ liệu thay vì viết công thức, hoặc công thức `SPLIT`/`SUBSTITUTE` lỗi ở nhiều dòng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không sử dụng nhóm hàm làm sạch cơ bản của buổi học hoặc làm sai lệch hoàn toàn dữ liệu.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho TikiNow Logistics (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `tiki_express_shipment_raw.csv` trong giai đoạn cả năm 2025 (Q1–Q4/2025), diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của TikiNow Logistics và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `tiki_express_shipment_raw.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `tiki_express_shipment_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `tiki_express_shipment_raw.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
