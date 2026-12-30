# Bài tập về nhà: Thực hành làm sạch và đối soát dữ liệu đơn hàng thời trang tại Shopee Việt Nam (Ngành hàng Thời trang)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S05_BTVN_M4_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành tổng hợp quy trình thu thập, kiểm toán và làm sạch dữ liệu nâng cao đầu-cuối sẵn sàng cho phân tích)
- **Session:** Session 05 - Thực hành thu thập và làm sạch dữ liệu
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Shopee Việt Nam (Ngành hàng Thời trang)** (sàn thương mại điện tử với hoạt động đối soát đơn hàng thời trang đa vùng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `shopee_fashion_reconciliation_raw.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Quý (`Quarter`), Khu vực (`Region`), Kênh bán (`Sales_Channel`), Nhóm sản phẩm (tách từ `Product_Combo`) và Trạng thái (`Order_Status`). Đội ngũ đối soát ngành hàng Thời trang Shopee Việt Nam nhận tệp xuất thô năm 2025 (`400` dòng) chứa `16` dòng trùng lặp, `6` dòng số lượng lỗi (sau khử trùng), cột `Order_Date` trộn 3 định dạng và thừa khoảng trắng, cột `Region` có mã viết tắt (`DN` thay vì `Đà Nẵng`), cột `Customer_Name` lộn xộn chữ hoa/thường và `Unit_Price_VND` dính chữ (`190.000 đ`, `520,000 VND`). Nhằm phục vụ cuộc họp điều hành định kỳ (M4), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Cao cấp (Senior Data Analyst)** tại **Shopee Việt Nam (Ngành hàng Thời trang)**, bạn được giao xử lý trọn bộ dữ liệu `shopee_fashion_reconciliation_raw.csv` (400 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu*. Ở mức độ **M4**, yêu cầu đặt ra là xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực bằng đúng nhóm công cụ của buổi học (Audit Log, khử trùng lặp, chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách trường ghép bằng `SPLIT/LEFT/MID/RIGHT`, làm sạch chuỗi và đơn vị tiền tệ bằng `TRIM/PROPER/SUBSTITUTE/VALUE`, gắn cờ hợp lệ `Valid_Flag` (hoặc `SLA_Flag`) bằng hàm `IF` cơ bản và đối soát qua Filter/Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Shopee Việt Nam (Ngành hàng Thời trang).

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
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Xây dựng lớp kiểm tra hợp lệ bằng hàm `IF` kết hợp `ISNUMBER` cho cột ngày và đơn giá sạch, đảm bảo 0 lỗi `#VALUE!` trên toàn bộ 384 dòng.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Đề xuất 02 biện pháp chuẩn hóa định dạng tệp xuất giữa các gian hàng để giảm sai lệch khi đối soát định kỳ.
4. **Kiểm định toàn vẹn sau chuẩn hóa:** Kiểm tra không còn lỗi `#VALUE!`, khoảng trắng thừa hay ngày nằm ngoài phạm vi cả năm 2025 (Q1–Q4/2025), đồng thời hoàn thiện đề xuất cải thiện cho Shopee Việt Nam (Ngành hàng Thời trang).

*Lưu ý quan trọng: Ở Session 05, sinh viên thực hành trọn vẹn quy trình làm sạch nâng cao đầu-cuối với nhóm hàm chuỗi/ngày/`IF` cơ bản; việc tổng hợp đối soát thực hiện qua Filter và Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (400 dòng gốc) và tab `02_Clean_Data` chứa toàn bộ cột công thức chuẩn hóa kèm kiểm định toàn vẹn `IF/ISNUMBER` chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 giải pháp cải thiện cho Shopee Việt Nam (Ngành hàng Thời trang):** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu cả năm 2025 (Q1–Q4/2025), chỉ rõ đối tượng áp dụng và tiêu chí đo lường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `shopee_fashion_reconciliation_raw.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `shopee_fashion_reconciliation_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kiểm định toàn vẹn công thức bằng `IF`/`ISNUMBER` và xử lý triệt để lỗi `#VALUE!`/khoảng trắng/số 0 đầu (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết lập hoàn chỉnh lớp kiểm định tính toàn vẹn bằng `IF` và `ISNUMBER` cho cột ngày, cột số/tiền tệ sau chuyển đổi, kiểm soát dứt điểm khoảng trắng thừa, số 0 đầu và bảo đảm 0 lỗi `#VALUE!` trên toàn bộ bản ghi sau khử trùng của `shopee_fashion_reconciliation_raw.csv`.
  - *Giỏi (2.8 – < 3.15 điểm):* Kiểm tra đúng bằng `ISNUMBER` và đạt 0 lỗi `#VALUE!` trên các cột chính nhưng chưa kiểm soát chặt khoảng trắng thừa ở 1 cột phụ sau `SPLIT`.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được `ISNUMBER` cho 1 cột nhưng chưa kiểm tra đồng thời tính hợp lệ của ngày tháng và số liệu tiền tệ/số lượng.
  - *Trung bình (1.75 – < 2.25 điểm):* Bỏ qua bước kiểm định bằng `ISNUMBER`, vẫn còn sót các ô chuỗi Text lẫn trong cột số hoặc lỗi `#VALUE!`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không thực hiện kiểm định toàn vẹn công thức sau chuẩn hóa.
- **Tiêu chí 3 — Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho Shopee Việt Nam (Ngành hàng Thời trang) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `shopee_fashion_reconciliation_raw.csv` và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho Shopee Việt Nam (Ngành hàng Thời trang) nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.
  - *Trung bình (1.5 – < 1.95 điểm):* Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `shopee_fashion_reconciliation_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M4, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
