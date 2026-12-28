# Bài tập về nhà: Thực hành kiểm toán chất lượng dữ liệu và làm sạch đơn hàng cơ bản tại Coolmate

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S02_BTVN_M5_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Nhận diện các lỗi tổ chức dữ liệu theo 6 chiều chất lượng, lập Nhật ký lỗi Audit Log và xử lý lỗi dữ liệu cơ bản trên Google Sheets)
- **Session:** Session 02 - Tổ chức và làm sạch dữ liệu
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Coolmate** (thương hiệu thời trang nam D2C đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **tháng 03/2025**. Hệ thống nội bộ xuất ra tệp dữ liệu `coolmate_raw_orders_basic.csv` quy mô **450 dòng × 9 cột**, phản ánh hoạt động thực tế theo các chiều Thành phố (`City`), Kênh bán hàng (`Channel`), Danh mục sản phẩm (`Product_Category`) và Trạng thái đơn (`Order_Status`). Đồng thời, bạn có bảng giá niêm yết chuẩn 5 dòng sản phẩm (`coolmate_product_price_list.csv`, 5 dòng × 8 cột) quy định đơn giá chuẩn và khoảng số lượng hợp lệ (`Min_Valid_Qty = 1`, `Max_Normal_Qty = 10`) để làm căn cứ đối chiếu. Tệp xuất đơn hàng thô tháng 03/2025 (`450` dòng) của Coolmate chứa đồng thời bản ghi trùng lặp, tên thành phố và trạng thái viết không đồng nhất (`Da Nang`/`Đà Nẵng`, `hoàn thành`/`Hoàn thành`), ô trống, số lượng âm/bằng 0, ngoại lai số lượng và đơn giá sai lệch so với bảng giá niêm yết. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Coolmate**, bạn được giao xử lý trọn bộ dữ liệu `coolmate_raw_orders_basic.csv` (450 bản ghi) trong phạm vi kiến thức *Tổ chức và làm sạch dữ liệu*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), nhận diện 6 chiều chất lượng dữ liệu, lập Audit Log, Find & Replace chuẩn hóa danh mục, Remove Duplicates, Filter, Data Validation và Conditional Formatting cơ bản (Is empty, Less than or equal to 0)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Coolmate.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 02):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1r-elwpBD6dxgS1nY9extOMB3-5hJ3gHC)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`coolmate_raw_orders_basic.csv`** *(450 dòng × 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1LDbR6PD-s9ndArBhnUcKOIc-J6S-ChfGC_PML-za1pY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1z2c7piyHLGUq3hYiOZBb4-7MDfc-BtcJ/view)
  - **`coolmate_product_price_list.csv`** *(5 dòng × 8 cột — Coolmate — Bảng giá niêm yết 5 dòng sản phẩm)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/18Ju2vyO-17dh41UpM9VjliPVei8ea0xsi1RTExn93U8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1GAaLk8c9jF0qN8n5lc-udijuK5X7U_mN/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19U6ieKK7AVhnxCRawzdMQbRBlc91KnaZ/view)

#### Bảng trích xuất mẫu `coolmate_raw_orders_basic.csv` (5/450 dòng đầu — hiển thị 9/9 cột tiêu biểu):
<div class="overflow-x-auto">

| Order_ID | Order_Date | Customer_Name | City | Channel | Product_Category | Quantity | Unit_Price_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CM25-1263 | 2025-03-15 | Nguyễn Bảo Đạt | Da Nang | TikTok Shop | Combo 3 Quần lót nam | 1 | 299000 | Hoàn thành |
| CM25-1380 | 2025-03-08 | Trịnh Mai Kiệt | Đà Nẵng | Shopee Mall | Áo khoác gió | 1 | 449000 | Hoàn thành |
| CM25-1023 | 2025-03-23 | Trịnh Anh Giang | TP.HCM | Shopee Mall | Combo 3 Quần lót nam | 1 | 299000 | hoàn thành |
| CM25-1418 | 2025-03-15 | Đinh Hải Sơn | Hà Nội | Website Coolmate | Combo 3 Quần lót nam | 3 | 299000 | Hoàn thành |
| CM25-1435 | 2025-03-01 | Bùi Quốc Giang | Da Nang | Shopee Mall | Áo khoác gió | 3 | 449000 | hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`coolmate_raw_orders_basic.csv`:** **450 dòng × 9 cột** thô tháng 03/2025; sau khi khử **15 bản ghi trùng lặp hoàn toàn** còn **435 dòng duy nhất**.
  - Các lỗi phát hiện trên **435 dòng sau khử trùng**: **5** ô trống `City` (bản thô có 7), **3** ô trống `Order_Status`, **4** dòng `Quantity <= 0`, **5** dòng sai đơn giá so với bảng niêm yết và **2** dòng ngoại lai `Quantity`.
  - Cơ cấu trạng thái sau khử trùng và chuẩn hóa chữ hoa/thường: `Hoàn thành` (305), `Đang giao` (83), `Đã hủy` (44), `(Trống)` (3).
  - **Quy tắc đối soát Doanh thu thuần chuẩn** *(sau khử trùng + chuẩn hóa trạng thái + loại `Quantity <= 0` + chỉ tính đơn `Hoàn thành`)*: **301 đơn** | Doanh thu thuần: **176.492.000 VNĐ**.
  - *Tham chiếu bổ sung (GMV mọi trạng thái có `Quantity` hợp lệ, gồm cả Đang giao và Đã hủy):* 429 đơn / 246.721.000 VNĐ *(không dùng làm Doanh thu thuần)*.
- **`coolmate_product_price_list.csv`:** Bảng tham chiếu chuẩn gồm **5 dòng × 8 cột** — Coolmate — Bảng giá niêm yết 5 dòng sản phẩm.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Sao lưu và kiểm toán lỗi ban đầu:** Mở tệp `coolmate_raw_orders_basic.csv`, giữ nguyên toàn bộ 450 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` và lập tab `03_Audit_Log` ghi nhận các nhóm lỗi theo 6 chiều chất lượng dữ liệu kết hợp đối chiếu bảng chuẩn `coolmate_product_price_list.csv`.
2. **Thực hiện quy trình làm sạch dữ liệu cơ bản:** Thiết kế hoàn chỉnh bộ 3 tab chuẩn mực (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) tuân thủ 4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), kèm quy tắc chuẩn hóa đối chiếu `coolmate_product_price_list.csv` và bộ Data Validation ngăn lỗi tái diễn.
3. **Đối soát Control Totals và phân tích sau làm sạch:** Trình bày báo cáo kiểm toán dữ liệu nêu rõ số liệu trước – sau làm sạch, lý giải vì sao thứ tự chuẩn hóa danh mục phải đặt trước Remove Duplicates và đề xuất quy trình nghiệm thu dữ liệu đầu vào hàng tuần.
4. **Thiết lập cơ chế phòng ngừa lỗi tái diễn:** Hoàn thiện các quy tắc Data Validation và Conditional Formatting cơ bản trên tab sạch, trình bày ngắn gọn cách kiểm soát dữ liệu đầu vào cho Coolmate.

*Lưu ý quan trọng: Ở Session 02, sinh viên thực hiện làm sạch bằng các công cụ giao diện và đối soát kết quả bằng Filter kết hợp thanh trạng thái Status Bar; chưa yêu cầu tự viết hàm điều kiện nâng cao.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (450 dòng gốc), `02_Clean_Data` (đã làm sạch đúng trình tự và đã cài đặt `Data Validation`/`Conditional Formatting` cơ bản) và `03_Audit_Log` (nhật ký lỗi theo 6 chiều chất lượng, ghi rõ số lượng trước – sau khử trùng).
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Coolmate:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu tháng 03/2025, nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `coolmate_raw_orders_basic.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 450 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 450 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `coolmate_raw_orders_basic.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế trọn bộ 3 tab chuẩn mực (4 nguyên tắc Broman & Woo) và kiểm toán dấu vết đầu-cuối (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế chuẩn mực bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) tuân thủ 100% 4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), lưu vết đầy đủ mọi thao tác trước – sau khử trùng, cài hoàn chỉnh `Data Validation`/`CF` và đối soát khớp 100% Control Totals theo các chiều bằng `Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Hoàn thiện đủ 3 tab sạch đẹp, khớp Control Totals và có `Data Validation` nhưng 1–2 mục trong `03_Audit_Log` ghi chú nguyên tắc xử lý chưa thật chi tiết.
  - *Khá (2.25 – < 2.8 điểm):* Có đủ 3 tab nhưng còn vi phạm nhỏ nguyên tắc tổ chức bảng tính (như trộn ô tiêu đề, ghi chú xen kẽ dòng dữ liệu) hoặc thiếu 1 chiều đối soát.
  - *Trung bình (1.75 – < 2.25 điểm):* Tổ chức tab rời rạc, không duy trì được dấu vết kiểm toán giữa dữ liệu thô và dữ liệu sạch.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện cấu trúc 3 tab hoặc sai lệch nghiêm trọng Control Totals.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Coolmate (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Coolmate giai đoạn tháng 03/2025 trên toàn bộ các lát cắt (Thành phố (`City`), Kênh bán hàng (`Channel`), Danh mục sản phẩm (`Product_Category`) và Trạng thái đơn (`Order_Status`)) đối chiếu đầy đủ `coolmate_product_price_list.csv`, xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Coolmate nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `coolmate_raw_orders_basic.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
