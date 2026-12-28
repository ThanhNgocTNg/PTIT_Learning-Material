# Bài tập về nhà: Thực hành khám phá dữ liệu giao dịch theo ca và chi nhánh tại Highlands Coffee

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S01_BTVN_M5_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data – Information – Insight, phân loại kiểu dữ liệu và vận dụng quy trình phân tích 5 bước)
- **Session:** Session 01 - Tổng quan về phân tích dữ liệu
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Highlands Coffee** (chuỗi cà phê và đồ uống hiện đại tại thị trường Việt Nam) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **tháng 03/2025**. Hệ thống nội bộ xuất ra tệp dữ liệu `highlands_store_orders_sample.csv` quy mô **480 dòng × 11 cột**, phản ánh hoạt động thực tế theo các chiều Chi nhánh (`Store_Branch`), Ca bán hàng (`Shift`), Nhóm sản phẩm (`Product_Category`) và Nhóm khách hàng (`Customer_Type`). Đồng thời, bạn có bảng chuẩn 6 cửa hàng Hà Nội (`highlands_store_master.csv`, 6 dòng × 8 cột) ghi rõ mã cửa hàng, quận, mô hình điểm bán, sức chứa và chỉ tiêu doanh thu tháng để làm căn cứ đối chiếu. Ban vận hành khu vực Hà Nội nhận thấy doanh thu giữa 6 cửa hàng và 3 ca (Sáng, Trưa, Tối) có sự chênh lệch rõ rệt nhưng báo cáo hiện tại chỉ dừng ở tổng số cả tháng, chưa phân tách được ca bán hàng nào đóng góp chủ lực và nhóm sản phẩm nào bán chạy theo từng tệp khách hàng. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Highlands Coffee**, bạn được giao xử lý trọn bộ dữ liệu `highlands_store_orders_sample.csv` (480 bản ghi) trong phạm vi kiến thức *Tổng quan về phân tích dữ liệu*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (mở tệp CSV trên Google Sheets, đóng băng dòng tiêu đề (Freeze), đọc nhanh thanh trạng thái Status Bar (SUM/COUNT/AVERAGE góc phải dưới), phân loại 4 kiểu dữ liệu (Text, Number, Date/Time, Boolean), phân biệt dữ liệu có cấu trúc/phi cấu trúc, xác định cách thức thu thập dữ liệu theo mục tiêu đầu ra và vận dụng quy trình phân tích 5 bước), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Highlands Coffee.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 01):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1e-Jrx4PMPvPcqle06f3IO2EBRBq8fmtP)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`highlands_store_orders_sample.csv`** *(480 dòng × 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1weS9TBaKsqRBEKjBYqwOB9vWtPRD7tYoLlNBLhDXF8o/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/13dsFnUfmxx0geELW-jx5BmSDaDQZxido/view)
  - **`highlands_store_master.csv`** *(6 dòng × 8 cột — Highlands Coffee — Bảng chuẩn 6 cửa hàng)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1rUoPIcIPFll_7WTjfR6iHEJ4ZrVnK4ynmRjdkzHeZM4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1G2LqF02OL7NtPAQMwNdSCRXe08hFGrgY/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19E8jxSxI8gcNpPqsJfdgTcFbug4hOf1A/view)

#### Bảng trích xuất mẫu `highlands_store_orders_sample.csv` (5/480 dòng đầu — hiển thị 9/11 cột tiêu biểu):
<div class="overflow-x-auto">

| Order_ID | Order_Date | Store_Branch | Shift | Product_Category | Quantity | Unit_Price_VND | Revenue_VND | Customer_Type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| HL25-0001 | 2025-03-01 | HN - Phạm Ngọc Thạch | Ca Sáng (07:00-11:30) | Freeze | 1 | 65000 | 65000 | Khách văn phòng |
| HL25-0002 | 2025-03-02 | HN - Cầu Giấy | Ca Trưa (11:30-16:00) | Trà | 2 | 55000 | 110000 | Khách văn phòng |
| HL25-0003 | 2025-03-03 | HN - Nguyễn Chí Thanh | Ca Tối (16:00-22:00) | Trà | 1 | 55000 | 55000 | Khách vãng lai |
| HL25-0004 | 2025-03-04 | HN - Hồ Gươm | Ca Trưa (11:30-16:00) | Cà phê Phin & Phindi | 1 | 39000 | 39000 | Sinh viên |
| HL25-0005 | 2025-03-05 | HN - Times City | Ca Sáng (07:00-11:30) | Trà | 1 | 55000 | 55000 | Khách văn phòng |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`highlands_store_orders_sample.csv`:** **480 dòng × 11 cột** giao dịch sạch (`0` trùng lặp, `0` ô trống) tại **6 cửa hàng Highlands Coffee Hà Nội** trong tháng 03/2025.
  - Tổng số lượng bán ra (`Quantity`): **803** sản phẩm.
  - Tổng doanh thu (`Revenue_VND`): **40.009.000 VNĐ**.
- **`highlands_store_master.csv`:** Bảng tham chiếu chuẩn gồm **6 dòng × 8 cột** — Highlands Coffee — Bảng chuẩn 6 cửa hàng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo bảng tính và đối soát đầu vào:** Mở tệp `highlands_store_orders_sample.csv` trên Google Sheets từ liên kết ở Mục 4 (tạo bản sao cá nhân), đặt tab dữ liệu gốc là `01_Raw_Data` (480 dòng), đóng băng dòng tiêu đề (`Freeze`) và nhân bản sang tab `02_Working` để thao tác kết hợp đối chiếu bảng chuẩn `highlands_store_master.csv`.
2. **Thực hành phân loại dữ liệu và khám phá cấu trúc (không dùng công thức hàm):** Thiết kế trọn bộ đề cương phân tích theo quy trình 5 bước (Xác định vấn đề – Thu thập dữ liệu theo mục tiêu đầu ra – Làm sạch – Phân tích – Trình bày & Đề xuất) cho cụm 6 cửa hàng Highlands Coffee Hà Nội, kèm bảng phân loại 11 trường dữ liệu chuẩn (kiểu dữ liệu, biến định tính/định lượng) và ma trận câu hỏi phân tích theo Chi nhánh × Ca × Nhóm sản phẩm × Phương thức thanh toán.
3. **Vận dụng quy trình 5 bước và chuyển hóa nhận định quản trị:** Tổng hợp các con số đối soát nền tảng từ `Status Bar` và bảng chuẩn `highlands_store_master.csv`, từ đó xây dựng 03 khuyến nghị quản trị ưu tiên cho Quản lý khu vực.
4. **Kiểm tra chéo và hoàn thiện đề xuất:** Đối chiếu lại toàn bộ số liệu trích từ `Status Bar` với Control Totals ở Mục 4, bảo đảm mọi khuyến nghị về thu thập dữ liệu và vận hành cho Highlands Coffee đều có căn cứ rõ ràng và khả thi trong thực tế.

*Lưu ý quan trọng: Ở Session 01, sinh viên chỉ sử dụng thao tác giao diện nền tảng (mở CSV, đóng băng tiêu đề Freeze, chọn cột đọc thanh trạng thái Status Bar), tuyệt đối chưa cần viết công thức hàm trên Google Sheets.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` bảo toàn 480 dòng gốc của `highlands_store_orders_sample.csv` và tab `02_Working` đã đóng băng dòng tiêu đề (`Freeze`), lập bảng phân loại 4 kiểu dữ liệu/nguồn dữ liệu và ghi lại bảng số liệu đọc từ `Status Bar` (không dùng công thức hàm).
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Highlands Coffee:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu tháng 03/2025, nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `highlands_store_orders_sample.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 480 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 480 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `highlands_store_orders_sample.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế đề cương phân tích 5 bước, bản đồ nguồn dữ liệu và ma trận câu hỏi đa chiều (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế hoàn chỉnh đề cương phân tích theo quy trình 5 bước cho Highlands Coffee, bao gồm bản đồ nguồn dữ liệu, danh mục đầy đủ các trường dữ liệu chuẩn (4 kiểu dữ liệu, định tính/định lượng, có cấu trúc/phi cấu trúc), ma trận câu hỏi theo các chiều (Chi nhánh (`Store_Branch`), Ca bán hàng (`Shift`), Nhóm sản phẩm (`Product_Category`) và Nhóm khách hàng (`Customer_Type`)) và bảng đối soát số liệu nền tảng từ `Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Đề cương đủ các thành phần chính và đúng phạm vi S01 nhưng ma trận câu hỏi hoặc bảng phân loại biến còn thiếu 1–2 chi tiết nhỏ.
  - *Khá (2.25 – < 2.8 điểm):* Xây dựng được đề cương 5 bước và bảng phân loại cột cơ bản nhưng thiếu liên kết giữa ma trận câu hỏi với các chỉ số đối soát từ `Status Bar`.
  - *Trung bình (1.75 – < 2.25 điểm):* Đề cương còn sơ lược, thiếu bản đồ nguồn dữ liệu hoặc chưa phân loại đủ các cột của `highlands_store_orders_sample.csv`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện được đề cương phân tích trên Google Sheets và báo cáo.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Highlands Coffee (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Highlands Coffee giai đoạn tháng 03/2025 trên toàn bộ các lát cắt (Chi nhánh (`Store_Branch`), Ca bán hàng (`Shift`), Nhóm sản phẩm (`Product_Category`) và Nhóm khách hàng (`Customer_Type`)) đối chiếu đầy đủ `highlands_store_master.csv`, xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Highlands Coffee nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `highlands_store_orders_sample.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
