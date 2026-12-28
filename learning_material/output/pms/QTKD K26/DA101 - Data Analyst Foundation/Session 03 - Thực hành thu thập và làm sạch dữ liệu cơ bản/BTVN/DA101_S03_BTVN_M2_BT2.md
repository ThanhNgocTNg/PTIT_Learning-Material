# Bài tập về nhà: Thực hành làm sạch dữ liệu bán hàng đa kênh tại Canifa

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S03_BTVN_M2_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành trọn vẹn quy trình thu thập, kiểm toán chất lượng và làm sạch dữ liệu kinh doanh đa nguồn ở mức cơ bản)
- **Session:** Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Canifa** (thương hiệu thời trang gia đình bán lẻ đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `canifa_omnichannel_dirty_sales.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Trạng thái đơn (`Order_Status`). Báo cáo giao dịch đa kênh năm 2025 của Canifa (`400` dòng thô) gặp tình trạng trùng lặp bản ghi (`16` dòng), tên khu vực/trạng thái chưa đồng nhất và tồn tại `6` dòng số lượng không hợp lệ (sau khử trùng), khiến bộ phận kinh doanh không thể chốt doanh thu thuần chính xác theo từng quý. Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `canifa_omnichannel_dirty_sales.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **Canifa**, bạn được giao xử lý trọn bộ dữ liệu `canifa_omnichannel_dirty_sales.csv` (400 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu cơ bản*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (quy trình làm sạch 5 bước chuẩn (Sao lưu -> Chuẩn hóa danh mục bằng Find & Replace theo từ điển -> Remove Duplicates -> Xử lý giá trị thiếu/ngoại lai -> Data Validation & Conditional Formatting cơ bản), lọc chéo Filter phát hiện mâu thuẫn logic và đối soát Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Canifa.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 03):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1nQBy9FIPNUG2f-zCjCKbWfX4hNyTwleq)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`canifa_omnichannel_dirty_sales.csv`** *(400 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1iX6nWP-cXfAdgYEgbLBVPPrl6ALPsbi38370IqmiRyk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1G5qBAJmMIDz3dUwrSDXzeHTFsY9QXkf7/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1j5nMxknVV-H7LiY8ce8IzX67R6zhyJt2/view)

#### Bảng trích xuất mẫu `canifa_omnichannel_dirty_sales.csv` (5/400 dòng đầu — hiển thị 9/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Quantity | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CANI03-1246 | 2025-06-06 | Q2-2025 | Hà Nội | Shopee Mall | Dòng Phổ thông Bán chạy | 3 | 1050000 | Hoàn thành |
| CANI03-1038 | 2025-02-19 | Q1-2025 | Hà Nội | TikTok Shop | Dòng Phổ thông Bán chạy | 1 | 350000 | Hoàn thành |
| CANI03-1237 | 2025-09-26 | Q3-2025 | Đà Nẵng | Shopee | Dòng Chủ lực Cao cấp | 2 | 1360000 | Đã hủy |
| CANI03-1047 | 2025-11-10 | Q4-2025 | Hà Nội | Shopee Mall | Dòng Mới Ra mắt 2025 | 3 | 1540000 | Hoàn thành |
| CANI03-1107 | 2025-11-24 | Q4-2025 | TP.HCM | TikTok Shop | Dòng Mới Ra mắt 2025 | 5 | 2580000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`canifa_omnichannel_dirty_sales.csv`:** **400 dòng × 17 cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **16 bản ghi trùng lặp** còn **384 dòng duy nhất**.
  - Số dòng `Quantity` bất hợp lệ tính trên **384 dòng sau khử trùng**: **6** dòng.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa `Order_Status` + loại `6` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **311 đơn** | Doanh thu thuần: **294.350.000 VNĐ** | Lợi nhuận gộp: **124.241.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Sao lưu và kiểm toán lỗi ban đầu:** Mở tệp `canifa_omnichannel_dirty_sales.csv`, giữ nguyên toàn bộ 400 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` và lập tab `03_Audit_Log` ghi nhận các nhóm lỗi theo 6 chiều chất lượng dữ liệu.
2. **Thực hiện quy trình làm sạch dữ liệu cơ bản:** Hoàn thiện làm sạch 384 dòng dữ liệu theo quy trình 5 bước, áp dụng Data Validation khóa danh mục chuẩn và dùng Filter + Status Bar tổng hợp doanh thu thuần theo `Quarter` và `Sales_Channel`.
3. **Đối soát Control Totals và phân tích sau làm sạch:** Chỉ ra 02 nhận định định lượng về biến động doanh thu theo quý và đóng góp của từng kênh phân phối.

*Lưu ý quan trọng: Ở Session 03, sinh viên hoàn thiện quy trình làm sạch bằng công cụ bảng tính cơ bản và kiểm tra đối soát qua Filter/Status Bar, chưa yêu cầu tự viết các hàm tổng hợp có điều kiện.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (400 dòng gốc), `02_Clean_Data` (đã làm sạch đúng trình tự và đã cài đặt `Data Validation`/`Conditional Formatting` cơ bản) và `03_Audit_Log` (nhật ký lỗi theo 6 chiều chất lượng, ghi rõ số lượng trước – sau khử trùng).
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho Canifa:** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `canifa_omnichannel_dirty_sales.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `canifa_omnichannel_dirty_sales.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Quy trình làm sạch 5 bước, khóa Data Validation/CF cơ bản và tổng hợp theo chiều qua Filter + Status Bar (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Hoàn thiện đủ 5 bước làm sạch đúng thứ tự trên `canifa_omnichannel_dirty_sales.csv`, cài đúng `Data Validation` (hoặc `Conditional Formatting` cơ bản theo đề bài) và dùng `Filter + Status Bar` tổng hợp chính xác số đơn, doanh thu sạch theo đúng 2 chiều yêu cầu.
  - *Giỏi (2.8 – < 3.15 điểm):* Làm sạch khớp Control Totals và tổng hợp đúng 2 chiều qua `Status Bar` nhưng `Data Validation`/`Conditional Formatting` mới cài cho một phần cột.
  - *Khá (2.25 – < 2.8 điểm):* Hoàn thành bước làm sạch chính nhưng bảng tổng hợp từ `Status Bar` còn thiếu 1 chiều hoặc sai sót nhỏ ở bước xử lý ngoại lai/thiếu.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ làm sạch bề mặt, chưa áp dụng `Data Validation`/`Conditional Formatting` hoặc chưa tổng hợp được số liệu theo chiều.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thành quy trình làm sạch hoặc không đối chiếu được số liệu trên tập sạch.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho Canifa (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Trạng thái đơn (`Order_Status`)) và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `canifa_omnichannel_dirty_sales.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của Canifa và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `canifa_omnichannel_dirty_sales.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
