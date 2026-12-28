# Bài tập về nhà: Thực hành làm sạch dữ liệu hội viên và đơn hàng thành viên tại Yody

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S03_BTVN_M5_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành trọn vẹn quy trình thu thập, kiểm toán chất lượng và làm sạch dữ liệu kinh doanh đa nguồn ở mức cơ bản)
- **Session:** Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Yody** (thương hiệu thời trang ứng dụng với hệ thống hội viên thân thiết) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `yody_loyalty_members_dirty.csv` quy mô **380 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Hạng hội viên (`Member_Tier`), Tỉnh/Thành (`Province`), Kênh bán (`Sales_Channel`) và Trạng thái đơn (`Order_Status`). Phòng Chăm sóc Khách hàng Yody cần làm sạch dữ liệu giao dịch hội viên thân thiết năm 2025 (`380` dòng thô gồm mã hội viên `Member_ID`, hạng thành viên `Member_Tier`, điểm tích lũy `Points_Earned` và giá trị đơn). Dữ liệu đang bị trùng `16` bản ghi, sai chuẩn trạng thái đơn và có `5` dòng số lượng không hợp lệ (sau khử trùng), làm sai lệch điểm tích lũy và doanh thu theo hạng thành viên. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Yody**, bạn được giao xử lý trọn bộ dữ liệu `yody_loyalty_members_dirty.csv` (380 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu cơ bản*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (quy trình làm sạch 5 bước chuẩn (Sao lưu -> Chuẩn hóa danh mục bằng Find & Replace theo từ điển -> Remove Duplicates -> Xử lý giá trị thiếu/ngoại lai -> Data Validation & Conditional Formatting cơ bản), lọc chéo Filter phát hiện mâu thuẫn logic và đối soát Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Yody.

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
2. **Thực hiện quy trình làm sạch dữ liệu cơ bản:** Thiết kế hoàn chỉnh bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) cho dữ liệu hội viên Yody, đối soát khớp 100% Control Totals (`293` đơn / `279.760.400 VNĐ` / lợi nhuận gộp `142.053.400 VNĐ`).
3. **Đối soát Control Totals và phân tích sau làm sạch:** Tổng hợp đối chiếu theo 2 lát cắt (`Member_Tier` và `Province`) bằng Status Bar kèm 03 khuyến nghị nâng cao chất lượng dữ liệu CRM hội viên.
4. **Thiết lập cơ chế phòng ngừa lỗi tái diễn:** Hoàn thiện các quy tắc Data Validation và Conditional Formatting cơ bản trên tab sạch, trình bày ngắn gọn cách kiểm soát dữ liệu đầu vào cho Yody.

*Lưu ý quan trọng: Ở Session 03, sinh viên hoàn thiện quy trình làm sạch bằng công cụ bảng tính cơ bản và kiểm tra đối soát qua Filter/Status Bar, chưa yêu cầu tự viết các hàm tổng hợp có điều kiện.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Clean_Data` (đã làm sạch đúng trình tự và đã cài đặt `Data Validation`/`Conditional Formatting` cơ bản) và `03_Audit_Log` (nhật ký lỗi theo 6 chiều chất lượng, ghi rõ số lượng trước – sau khử trùng).
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Yody:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu cả năm 2025 (Q1–Q4/2025), nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `yody_loyalty_members_dirty.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `yody_loyalty_members_dirty.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế trọn bộ 3 tab chuẩn mực (4 nguyên tắc Broman & Woo) và kiểm toán dấu vết đầu-cuối (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế chuẩn mực bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) tuân thủ 100% 4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), lưu vết đầy đủ mọi thao tác trước – sau khử trùng, cài hoàn chỉnh `Data Validation`/`CF` và đối soát khớp 100% Control Totals theo các chiều bằng `Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Hoàn thiện đủ 3 tab sạch đẹp, khớp Control Totals và có `Data Validation` nhưng 1–2 mục trong `03_Audit_Log` ghi chú nguyên tắc xử lý chưa thật chi tiết.
  - *Khá (2.25 – < 2.8 điểm):* Có đủ 3 tab nhưng còn vi phạm nhỏ nguyên tắc tổ chức bảng tính (như trộn ô tiêu đề, ghi chú xen kẽ dòng dữ liệu) hoặc thiếu 1 chiều đối soát.
  - *Trung bình (1.75 – < 2.25 điểm):* Tổ chức tab rời rạc, không duy trì được dấu vết kiểm toán giữa dữ liệu thô và dữ liệu sạch.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện cấu trúc 3 tab hoặc sai lệch nghiêm trọng Control Totals.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Yody (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Yody giai đoạn cả năm 2025 (Q1–Q4/2025) trên toàn bộ các lát cắt (Hạng hội viên (`Member_Tier`), Tỉnh/Thành (`Province`), Kênh bán (`Sales_Channel`) và Trạng thái đơn (`Order_Status`)), xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Yody nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `yody_loyalty_members_dirty.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
