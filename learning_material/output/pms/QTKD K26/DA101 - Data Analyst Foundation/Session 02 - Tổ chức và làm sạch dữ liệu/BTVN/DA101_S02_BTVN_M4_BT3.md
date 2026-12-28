# Bài tập về nhà: Thực hành kiểm toán và làm sạch dữ liệu tồn kho – bán hàng nhà thuốc tại Pharmacity

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S02_BTVN_M4_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Nhận diện các lỗi tổ chức dữ liệu theo 6 chiều chất lượng, lập Nhật ký lỗi Audit Log và xử lý lỗi dữ liệu cơ bản trên Google Sheets)
- **Session:** Session 02 - Tổ chức và làm sạch dữ liệu
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Pharmacity** (hệ thống nhà thuốc bán lẻ hiện đại) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `pharmacity_inventory_raw_check.csv` quy mô **380 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm dược phẩm (`Product_Category`) và Trạng thái đơn (`Order_Status`). Hệ thống quản lý bán hàng và tồn kho nhà thuốc Pharmacity xuất ra `380` bản ghi thô năm 2025 (`pharmacity_inventory_raw_check.csv`) kèm cột `Stock_On_Hand_Units` và ghi chú dược sĩ (`Pharmacist_Note`). Dữ liệu có `16` dòng trùng lặp, `5` dòng số lượng bán không hợp lệ và sai lệch viết hoa/thường ở trạng thái đơn. Nhằm phục vụ cuộc họp điều hành định kỳ (M4), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Cao cấp (Senior Data Analyst)** tại **Pharmacity**, bạn được giao xử lý trọn bộ dữ liệu `pharmacity_inventory_raw_check.csv` (380 bản ghi) trong phạm vi kiến thức *Tổ chức và làm sạch dữ liệu*. Ở mức độ **M4**, yêu cầu đặt ra là xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực bằng đúng nhóm công cụ của buổi học (4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), nhận diện 6 chiều chất lượng dữ liệu, lập Audit Log, Find & Replace chuẩn hóa danh mục, Remove Duplicates, Filter, Data Validation và Conditional Formatting cơ bản (Is empty, Less than or equal to 0)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Pharmacity.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 02):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1r-elwpBD6dxgS1nY9extOMB3-5hJ3gHC)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`pharmacity_inventory_raw_check.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1zuYYcJaznJRA6AHuyqUBi1x5Bq5oLtKsDHbcp2cRpfs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1NsilOpXZt9YsMDunnj6DWa8P90BhA0Vp/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19U6ieKK7AVhnxCRawzdMQbRBlc91KnaZ/view)

#### Bảng trích xuất mẫu `pharmacity_inventory_raw_check.csv` (5/380 dòng đầu — hiển thị 9/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Region | Sales_Channel | Product_Category | Stock_On_Hand_Units | Quantity | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PHAR02-1191 | 2025-09-09 | Cần Thơ | Nhà thuốc trực tiếp | Thực phẩm chức năng | 126 | 2 | 680000 | Hoàn thành |
| PHAR02-1188 | 2025-04-08 | Hải Phòng | Nhà thuốc trực tiếp | Thuốc không kê đơn OTC | 232 | 1 | 55250 | hoàn thành |
| PHAR02-1072 | 2025-07-03 | Đà Nẵng | Website Pharmacity | Vitamin & Tăng đề kháng | 75 | 1 | 185000 | Hoàn thành |
| PHAR02-1241 | 2025-03-11 | Hải Phòng | Hotline Giao nhanh | Thực phẩm chức năng | 152 | 1 | 325000 | hoàn thành |
| PHAR02-1152 | 2025-10-07 | Hải Phòng | Website Pharmacity | Vitamin & Tăng đề kháng | 226 | 3 | 555000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`pharmacity_inventory_raw_check.csv`:** **380 dòng × 17 cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **16 bản ghi trùng lặp** còn **364 dòng duy nhất**.
  - Số dòng `Quantity` bất hợp lệ (`<= 0` hoặc rỗng) tính trên **364 dòng sau khử trùng**: **5** dòng.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa `Order_Status` + loại `5` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **301 đơn** | Doanh thu thuần: **192.705.500 VNĐ** | Lợi nhuận gộp: **78.218.500 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Sao lưu và kiểm toán lỗi ban đầu:** Mở tệp `pharmacity_inventory_raw_check.csv`, giữ nguyên toàn bộ 380 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` và lập tab `03_Audit_Log` ghi nhận các nhóm lỗi theo 6 chiều chất lượng dữ liệu.
2. **Thực hiện quy trình làm sạch dữ liệu cơ bản:** Thiết lập bộ Data Validation chuẩn cho `Sales_Channel`, `Product_Category`, `Order_Status` và giới hạn số nguyên dương cho `Quantity`, `Stock_On_Hand_Units`.
3. **Đối soát Control Totals và phân tích sau làm sạch:** Đề xuất 02 giải pháp cải thiện độ chính xác dữ liệu xuất – tồn giữa kênh Nhà thuốc trực tiếp và Website/Hotline giao nhanh.
4. **Thiết lập cơ chế phòng ngừa lỗi tái diễn:** Hoàn thiện các quy tắc Data Validation và Conditional Formatting cơ bản trên tab sạch, trình bày ngắn gọn cách kiểm soát dữ liệu đầu vào cho Pharmacity.

*Lưu ý quan trọng: Ở Session 02, sinh viên thực hiện làm sạch bằng các công cụ giao diện và đối soát kết quả bằng Filter kết hợp thanh trạng thái Status Bar; chưa yêu cầu tự viết hàm điều kiện nâng cao.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Clean_Data` (đã làm sạch đúng trình tự và đã cài đặt `Data Validation`/`Conditional Formatting` cơ bản) và `03_Audit_Log` (nhật ký lỗi theo 6 chiều chất lượng, ghi rõ số lượng trước – sau khử trùng).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 giải pháp cải thiện cho Pharmacity:** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu cả năm 2025 (Q1–Q4/2025), chỉ rõ đối tượng áp dụng và tiêu chí đo lường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `pharmacity_inventory_raw_check.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `pharmacity_inventory_raw_check.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết lập bộ quy tắc Conditional Formatting cơ bản và Data Validation phòng ngừa lỗi tái diễn (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết lập đầy đủ và chính xác cả `Conditional Formatting` cơ bản (cảnh báo ô trống, `Quantity <= 0`, giá trị âm) lẫn `Data Validation` khóa danh mục chuẩn và miền giá trị số nguyên dương trên tab `02_Clean_Data`, bảo đảm ngăn chặn lỗi ngay khi nhập thử.
  - *Giỏi (2.8 – < 3.15 điểm):* Cài đúng `Data Validation` và `Conditional Formatting` cho các cột chính nhưng còn sót 1 cột danh mục hoặc chưa kiểm thử nhập sai.
  - *Khá (2.25 – < 2.8 điểm):* Cài được một trong hai công cụ (`Data Validation` hoặc `Conditional Formatting`) nhưng thiếu công cụ còn lại.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ mô tả quy tắc kiểm soát trên báo cáo Markdown mà không cài đặt trực tiếp trên tab `02_Clean_Data`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không thiết lập công cụ phòng ngừa lỗi hoặc làm hỏng cấu trúc dữ liệu sạch.
- **Tiêu chí 3 — Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho Pharmacity (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `pharmacity_inventory_raw_check.csv` và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho Pharmacity nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.
  - *Trung bình (1.5 – < 1.95 điểm):* Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `pharmacity_inventory_raw_check.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M4, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
