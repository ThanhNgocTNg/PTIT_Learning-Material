# Bài tập về nhà: Thực hành làm sạch dữ liệu hội viên và đơn hàng thành viên tại Yody

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S03_BTVN_M2_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành trọn vẹn quy trình thu thập, kiểm toán chất lượng và làm sạch dữ liệu kinh doanh đa nguồn ở mức cơ bản)
- **Session:** Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Yody** (thương hiệu thời trang ứng dụng với hệ thống hội viên thân thiết) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `yody_loyalty_members_dirty.csv` quy mô **380 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Hạng hội viên (`Member_Tier`), Tỉnh/Thành (`Province`), Kênh bán (`Sales_Channel`) và Trạng thái đơn (`Order_Status`). Phòng Chăm sóc Khách hàng Yody cần làm sạch dữ liệu giao dịch hội viên thân thiết năm 2025 (`380` dòng thô gồm mã hội viên `Member_ID`, hạng thành viên `Member_Tier`, điểm tích lũy `Points_Earned` và giá trị đơn). Dữ liệu đang bị trùng `16` bản ghi, sai chuẩn trạng thái đơn và có `5` dòng số lượng không hợp lệ (sau khử trùng), làm sai lệch điểm tích lũy và doanh thu theo hạng thành viên. Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `yody_loyalty_members_dirty.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **Yody**, bạn được giao xử lý trọn bộ dữ liệu `yody_loyalty_members_dirty.csv` (380 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu cơ bản*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (quy trình làm sạch 5 bước chuẩn (Sao lưu -> Chuẩn hóa danh mục bằng Find & Replace theo từ điển -> Remove Duplicates -> Xử lý giá trị thiếu/ngoại lai -> Data Validation & Conditional Formatting cơ bản), lọc chéo Filter phát hiện mâu thuẫn logic và đối soát Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Yody.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 03):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1nQBy9FIPNUG2f-zCjCKbWfX4hNyTwleq)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`yody_loyalty_members_dirty.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Lqrmm1mQ8Kc1D0uQlQtFwsDaWQpe4XpFaPUcD3MnLwA/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Jk6E7pCi5QPHgs_2vKBeiKGu8RPbLQ15/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1j5nMxknVV-H7LiY8ce8IzX67R6zhyJt2/view)

#### Bảng trích xuất mẫu `yody_loyalty_members_dirty.csv` (5/380 dòng đầu — hiển thị 10/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Member_Order_ID | Member_ID | Order_Date | Province | Member_Tier | Sales_Channel | Points_Earned | Quantity | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| YODY03-1268 | MEM-15229 | 2025-07-24 | Đà Nẵng | Hạng Bạc | Website Yody.vn | 149 | 3 | 1497000 | Đã hủy |
| YODY03-1039 | MEM-14503 | 2025-10-04 | Đà Nẵng | Hạng Kim Cương | Shopee Mall | 234 | 4 | 2346000 | Hoàn thành |
| YODY03-1262 | MEM-12023 | 2025-07-10 | Hải Dương | Hạng Bạc | Cửa hàng Yody | 59 | 3 | 597000 | hoàn thành |
| YODY03-1018 | MEM-19318 | 2025-10-18 | Hải Dương | Hạng Kim Cương | Website Yody.vn | 29 | 1 | 299000 | hoàn thành |
| YODY03-1357 | MEM-10728 | 2025-06-27 | TP.HCM | Hạng Vàng | TikTok Shop | 19 | 1 | 199000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`yody_loyalty_members_dirty.csv`:** **380 dòng × 17 cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **16 bản ghi trùng lặp** còn **364 dòng duy nhất**.
  - Số dòng `Quantity` bất hợp lệ tính trên **364 dòng sau khử trùng**: **5** dòng.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa `Order_Status` + loại `5` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **293 đơn** | Doanh thu thuần: **279.760.400 VNĐ** | Lợi nhuận gộp: **142.053.400 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Sao lưu và kiểm toán lỗi ban đầu:** Mở tệp `yody_loyalty_members_dirty.csv`, giữ nguyên toàn bộ 380 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` và lập tab `03_Audit_Log` ghi nhận các nhóm lỗi theo 6 chiều chất lượng dữ liệu.
2. **Thực hiện quy trình làm sạch dữ liệu cơ bản:** Hoàn thiện quy trình làm sạch 5 bước, dùng Filter + Status Bar tổng hợp số đơn Hoàn thành, tổng doanh thu thuần và tổng điểm tích lũy (`Points_Earned`) theo từng Hạng hội viên (`Member_Tier`).
3. **Đối soát Control Totals và phân tích sau làm sạch:** Rút ra 02 nhận định về đóng góp doanh thu của các hạng hội viên và mức độ hợp lý của điểm tích lũy.

*Lưu ý quan trọng: Ở Session 03, sinh viên hoàn thiện quy trình làm sạch bằng công cụ bảng tính cơ bản và kiểm tra đối soát qua Filter/Status Bar, chưa yêu cầu tự viết các hàm tổng hợp có điều kiện.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Clean_Data` (đã làm sạch đúng trình tự và đã cài đặt `Data Validation`/`Conditional Formatting` cơ bản) và `03_Audit_Log` (nhật ký lỗi theo 6 chiều chất lượng, ghi rõ số lượng trước – sau khử trùng).
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho Yody:** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `yody_loyalty_members_dirty.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `yody_loyalty_members_dirty.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Quy trình làm sạch 5 bước, khóa Data Validation/CF cơ bản và tổng hợp theo chiều qua Filter + Status Bar (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Hoàn thiện đủ 5 bước làm sạch đúng thứ tự trên `yody_loyalty_members_dirty.csv`, cài đúng `Data Validation` (hoặc `Conditional Formatting` cơ bản theo đề bài) và dùng `Filter + Status Bar` tổng hợp chính xác số đơn, doanh thu sạch theo đúng 2 chiều yêu cầu.
  - *Giỏi (2.8 – < 3.15 điểm):* Làm sạch khớp Control Totals và tổng hợp đúng 2 chiều qua `Status Bar` nhưng `Data Validation`/`Conditional Formatting` mới cài cho một phần cột.
  - *Khá (2.25 – < 2.8 điểm):* Hoàn thành bước làm sạch chính nhưng bảng tổng hợp từ `Status Bar` còn thiếu 1 chiều hoặc sai sót nhỏ ở bước xử lý ngoại lai/thiếu.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ làm sạch bề mặt, chưa áp dụng `Data Validation`/`Conditional Formatting` hoặc chưa tổng hợp được số liệu theo chiều.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thành quy trình làm sạch hoặc không đối chiếu được số liệu trên tập sạch.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho Yody (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Hạng hội viên (`Member_Tier`), Tỉnh/Thành (`Province`), Kênh bán (`Sales_Channel`) và Trạng thái đơn (`Order_Status`)) và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `yody_loyalty_members_dirty.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của Yody và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `yody_loyalty_members_dirty.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
