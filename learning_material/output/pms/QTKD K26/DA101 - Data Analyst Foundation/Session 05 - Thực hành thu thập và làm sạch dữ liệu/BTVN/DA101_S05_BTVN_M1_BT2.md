# Bài tập về nhà: Thực hành làm sạch và đối soát dữ liệu đơn hàng thời trang tại Shopee Việt Nam (Ngành hàng Thời trang)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S05_BTVN_M1_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành tổng hợp quy trình thu thập, kiểm toán và làm sạch dữ liệu nâng cao đầu-cuối sẵn sàng cho phân tích)
- **Session:** Session 05 - Thực hành thu thập và làm sạch dữ liệu
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Shopee Việt Nam (Ngành hàng Thời trang)** (sàn thương mại điện tử với hoạt động đối soát đơn hàng thời trang đa vùng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `shopee_fashion_reconciliation_raw.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Quý (`Quarter`), Khu vực (`Region`), Kênh bán (`Sales_Channel`), Nhóm sản phẩm (tách từ `Product_Combo`) và Trạng thái (`Order_Status`). Đội ngũ đối soát ngành hàng Thời trang Shopee Việt Nam nhận tệp xuất thô năm 2025 (`400` dòng) chứa `16` dòng trùng lặp, `6` dòng số lượng lỗi (sau khử trùng), cột `Order_Date` trộn 3 định dạng và thừa khoảng trắng, cột `Region` có mã viết tắt (`DN` thay vì `Đà Nẵng`), cột `Customer_Name` lộn xộn chữ hoa/thường và `Unit_Price_VND` dính chữ (`190.000 đ`, `520,000 VND`). Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **Shopee Việt Nam (Ngành hàng Thời trang)**, bạn được giao xử lý trọn bộ dữ liệu `shopee_fashion_reconciliation_raw.csv` (400 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (Audit Log, khử trùng lặp, chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách trường ghép bằng `SPLIT/LEFT/MID/RIGHT`, làm sạch chuỗi và đơn vị tiền tệ bằng `TRIM/PROPER/SUBSTITUTE/VALUE`, gắn cờ hợp lệ `Valid_Flag` (hoặc `SLA_Flag`) bằng hàm `IF` cơ bản và đối soát qua Filter/Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Shopee Việt Nam (Ngành hàng Thời trang).

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1sW4zxfsb-B3-DEg6Ei2Q-afsXLOzF1sj)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`shopee_fashion_reconciliation_raw.csv`** *(400 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1oWpw_ivBzmEDVcdEkSQsttEqG-D05uChzKVKnxlR1jk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Pt-DYZTE4oFMh8CN3_HikKqotBeXmA9C/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1q6MFK1t-Sunxc0MQF0jfgMeUH5JLq5fE/view)

#### Bảng trích xuất mẫu `shopee_fashion_reconciliation_raw.csv` (5/400 dòng đầu — hiển thị 10/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Customer_Name | Unit_Price_VND | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SHOP05-1308 | 08-08-2025 | Q3-2025 | Hải Phòng | Cửa hàng Flagship | SP04-PhuKienCombo-TieuChuan | đinh   khánh  CHÂU | 190.000 đ | 190000 | Hoàn thành |
| SHOP05-1335 | 2025-11-09 | Q4-2025 | DN | TikTok Shop | SP03-MoiRaMat-TieuChuan | LÝ  minh   kiệt | 520,000 VND | 2600000 | Hoàn thành |
| SHOP05-1295 | 07-16-2025 | Q3-2025 | Hà Nội | Cửa hàng Flagship | SP03-MoiRaMat-SizeL | LÝ  đức   thảo | 520.000đ | 1560000 | Hoàn trả |
| SHOP05-1270 | 2025-06-01 | Q2-2025 | Hải Phòng | Shopee Mall | SP02-PhoThong-SizeM | đặng   gia  KIỆT | 350.000 VNĐ | 680000 | Hoàn thành |
| SHOP05-1097 | 2025-01-23 | Q1-2025 | DN | Website Chính thức | SP01-ChuLuc-SizeL | Bùi   QUỐC  Linh | 680.000 VNĐ | 2040000 | Hoàn trả |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`shopee_fashion_reconciliation_raw.csv`:** **400 dòng × 17 cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **16 bản ghi trùng lặp** còn **384 dòng duy nhất**.
  - **Quy ước định dạng ngày trong `Order_Date`:** trộn 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`** (kèm khoảng trắng thừa cần bọc `TRIM`).
  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **6** dòng.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `6` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **305 đơn** | Doanh thu thuần: **278.270.000 VNĐ** | Lợi nhuận gộp: **118.057.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `shopee_fashion_reconciliation_raw.csv`, giữ nguyên 400 dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ.
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Chuẩn hóa mã khu vực viết tắt và `Order_Status`, khử 16 bản ghi trùng về 384 dòng, làm sạch `Customer_Name` bằng `TRIM/PROPER` và chuyển `Unit_Price_VND` sang số bằng `SUBSTITUTE/VALUE` (xóa cả dấu chấm, dấu phẩy, `đ`, `VND`).
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Gắn cờ `Valid_Flag` bằng `IF` lọc bỏ 6 dòng `Quantity` lỗi và chỉ giữ đơn `Hoàn thành`, đối soát Status Bar khớp `305` đơn Hoàn thành / `278.270.000 VNĐ`.

*Lưu ý quan trọng: Ở Session 05, sinh viên thực hành trọn vẹn quy trình làm sạch nâng cao đầu-cuối với nhóm hàm chuỗi/ngày/`IF` cơ bản; việc tổng hợp đối soát thực hiện qua Filter và Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (400 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức `TRIM/PROPER`, `SPLIT`, `SUBSTITUTE/VALUE` và cờ `Valid_Flag` (`IF`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho Shopee Việt Nam (Ngành hàng Thời trang):** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn cả năm 2025 (Q1–Q4/2025) đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `shopee_fashion_reconciliation_raw.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `shopee_fashion_reconciliation_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật hàm chuỗi (`TRIM/PROPER`), tách cột (`SPLIT`), chuyển số (`SUBSTITUTE/VALUE`) và cờ `IF` cơ bản (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Áp dụng chính xác 100% các hàm yêu cầu ở M1 (`TRIM/PROPER`, `SPLIT` bọc `TRIM`, `SUBSTITUTE/VALUE` và hàm `IF` cơ bản gắn `Valid_Flag`/`SLA_Flag`, cùng khử trùng nếu tệp có trùng), sạch lỗi `#VALUE!` và đối soát khớp 100% Control Totals qua `Filter + Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Công thức chuẩn hóa và `Valid_Flag` cho kết quả khớp Control Totals nhưng còn thiếu `TRIM` ở 1 cột tách phụ hoặc định dạng hiển thị tiền chưa đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Viết đúng hướng các hàm chuỗi/số và `IF` cơ bản nhưng còn sót vài ô lỗi `#VALUE!` hoặc lỗi khoảng trắng thừa làm lệch nhẹ kết quả lọc.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉnh sửa thủ công phần lớn dữ liệu thay vì viết công thức, hoặc công thức `SPLIT`/`SUBSTITUTE` lỗi ở nhiều dòng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không sử dụng nhóm hàm làm sạch cơ bản của buổi học hoặc làm sai lệch hoàn toàn dữ liệu.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho Shopee Việt Nam (Ngành hàng Thời trang) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `shopee_fashion_reconciliation_raw.csv` trong giai đoạn cả năm 2025 (Q1–Q4/2025), diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của Shopee Việt Nam (Ngành hàng Thời trang) và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `shopee_fashion_reconciliation_raw.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `shopee_fashion_reconciliation_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `shopee_fashion_reconciliation_raw.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
