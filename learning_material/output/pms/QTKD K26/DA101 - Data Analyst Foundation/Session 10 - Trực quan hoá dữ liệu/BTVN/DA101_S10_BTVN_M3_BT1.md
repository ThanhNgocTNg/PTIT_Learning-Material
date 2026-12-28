# Bài tập về nhà: Chẩn đoán xu hướng và điểm nghẽn qua biểu đồ tại Sunhouse Mall (Shopee)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S10_BTVN_M3_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Lựa chọn đúng loại biểu đồ cơ bản, loại bỏ yếu tố gây nhiễu và viết tiêu đề hành động trên Google Sheets)
- **Session:** Session 10 - Trực quan hoá dữ liệu
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Sunhouse Mall (Shopee)** (gian hàng chính hãng ngành hàng thiết bị nhà bếp và gia dụng của Sunhouse trên sàn Shopee) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **12 tháng năm 2025 (2025-01 đến 2025-12)** nhằm xử lý bài toán biến động hiệu quả quảng cáo (ROAS) và lợi nhuận ròng giữa hai hình thức chiến dịch Livestream và Ngày đôi/Flash Sale qua 12 tháng. Hệ thống quản trị trích xuất tệp dữ liệu `sunhouse_shopee_campaign_2025.csv` quy mô **480 dòng × 8 cột** kết hợp bảng tham chiếu `sunhouse_campaign_roas_targets.csv` (8 dòng × 7 cột) phản ánh chi tiết dữ liệu theo Tháng (`Month`), Nhóm sản phẩm (`Product_Group`: Bếp từ & Hồng ngoại, Bộ nồi chảo, Máy lọc nước, Nồi chiên không dầu) và Loại chiến dịch (`Campaign_Type`: Livestream Shopee Live, Ngày đôi & Flash Sale). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để chẩn đoán nguyên nhân gốc rễ, phát hiện điểm dị biệt và so sánh chi phí cơ hội giữa các phương án can thiệp.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Kinh doanh (Business Data Analyst)** tại **Sunhouse Mall (Shopee)**, bạn được giao chủ trì xử lý bộ dữ liệu `sunhouse_shopee_campaign_2025.csv` (480 bản ghi) trong phạm vi *Trực quan hoá dữ liệu*. Vấn đề thực tế cần tháo gỡ là biến động hiệu quả quảng cáo (ROAS) và lợi nhuận ròng giữa hai hình thức chiến dịch Livestream và Ngày đôi/Flash Sale qua 12 tháng. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **50 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 10):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1zRPjnDhgclr3IHw0SQk40O7LT-bwWIOV)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`sunhouse_shopee_campaign_2025.csv`** *(480 dòng × 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1FVVgLETccsVHi4rgGYaaCxHP6vtdvoCsQBtu9NLNVRg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1F7c52ESDLn7q9yIz6viotO3nMBbhwjAH/view)
  - **`sunhouse_campaign_roas_targets.csv`** *(8 dòng × 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1pHnigm4ItAvOPHx1TuXp_7XlAbU_TKLIyryKj1mM0Cs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1JsKku7f7DJZYFn-sEv3jgzmqW1X4ahHG/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1vu_SQ3QKpLLYQ6vZnvLFbyeqZ0vtiVk6/view)

#### Bảng trích xuất mẫu `sunhouse_shopee_campaign_2025.csv` (5/480 dòng đầu × 8 cột):
<div class="overflow-x-auto">

| Month | Product_Group | Campaign_Type | Sessions | Orders | Revenue_Million_VND | Ad_Spend_Million_VND | Net_Profit_Million_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2025-01 | Nồi chiên không dầu | Ngày đôi & Flash Sale | 29496 | 277 | 407.8 | 89.4 | 42.6 |
| 2025-01 | Nồi chiên không dầu | Livestream Shopee Live | 32434 | 715 | 1041.6 | 130.5 | 189.3 |
| 2025-01 | Nồi chiên không dầu | Ngày đôi & Flash Sale | 22922 | 272 | 396.2 | 89.1 | 40.8 |
| 2025-01 | Nồi chiên không dầu | Livestream Shopee Live | 13814 | 211 | 302.2 | 35.2 | 60.0 |
| 2025-01 | Nồi chiên không dầu | Ngày đôi & Flash Sale | 34497 | 524 | 752.9 | 151.5 | 96.6 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`sunhouse_shopee_campaign_2025.csv`:** Tổng **480 dòng × 8 cột** (0 dòng trùng lặp, 0 dòng lỗi số lượng).
  - Tổng số đơn hàng (`SUM Orders`): **134,322**.
  - Tổng doanh thu (`SUM Revenue_Million_VND`): **160,648.50 triệu VNĐ**.
  - Tổng chi phí quảng cáo (`SUM Ad_Spend_Million_VND`): **24,156.00 triệu VNĐ**.
  - Tổng lợi nhuận ròng (`SUM Net_Profit_Million_VND`): **25,602.80 triệu VNĐ**.
- **`sunhouse_campaign_roas_targets.csv`:** Bảng danh mục tham chiếu chuẩn gồm **8 dòng × 7 cột** (gồm các trường chính: `Target_ID`, `Product_Group`, `Campaign_Type`, `Target_ROAS`, `Target_Net_Margin_Pct`, `Max_Ad_To_Rev_Pct`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Xây dựng sổ làm việc 3 tab (`01_Raw_Data`, `02_Summary_Tables`, `03_Diagnostic_Charts`) từ `sunhouse_shopee_campaign_2025.csv` (480 dòng), đối soát khớp 100% Control Totals kết hợp đối chiếu bảng chuẩn `sunhouse_campaign_roas_targets.csv` để so sánh chuẩn mục tiêu ROAS (`Target_ROAS`), biên lợi nhuận ròng (`Target_Net_Margin_Pct`) và trần tỷ lệ chi phí quảng cáo (`Max_Ad_To_Rev_Pct`) theo cặp `Product_Group` và `Campaign_Type` từ `sunhouse_campaign_roas_targets.csv`.
2. Tổng hợp dữ liệu theo Tháng (`Month`), Nhóm sản phẩm (`Product_Group`: Bếp từ & Hồng ngoại, Bộ nồi chảo, Máy lọc nước, Nồi chiên không dầu) và Loại chiến dịch (`Campaign_Type`: Livestream Shopee Live, Ngày đôi & Flash Sale) (tính chỉ số tỷ lệ theo trọng số tổng, tránh bẫy trung bình cộng) và dựng **03 biểu đồ cơ bản bổ trợ nhau** (`Column/Bar`, `Line`, `Combo` hoặc `Pie/Donut`) với màu nhấn làm nổi bật nhóm có vấn đề và `Action Title` trực diện.
3. Chẩn đoán **nguyên nhân gốc rễ** và chỉ ra **điểm dị biệt** khiến hiệu suất suy giảm tại **Sunhouse Mall (Shopee)**, định lượng trực tiếp tác động lên doanh thu hoặc lợi nhuận.
4. Đề xuất **02 phương án can thiệp** dựa trên bằng chứng từ biểu đồ và phân tích rõ **chi phí cơ hội** của mỗi phương án.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **350 - 430 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 480 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `sunhouse_shopee_campaign_2025.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức hoặc Pivot Table động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 4 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho Sunhouse Mall (Shopee):** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `sunhouse_shopee_campaign_2025.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 480 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals và đối chiếu đầy đủ bảng chuẩn `sunhouse_campaign_roas_targets.csv`.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 480 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng và đối chiếu đầy đủ bảng chuẩn `sunhouse_campaign_roas_targets.csv` nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `sunhouse_shopee_campaign_2025.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `sunhouse_shopee_campaign_2025.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 3: Phân tích (PT): tổng hợp đúng trọng số tổng và phối hợp 03 biểu đồ cơ bản (`Column/Bar`, `Line`, `Combo`/`Pie`) có màu nhấn, `Action Title` sắc nét, sạch `Chart Junk`; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 480 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức hoặc Pivot Table chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho Sunhouse Mall (Shopee) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 3: Phân tích (PT): chẩn đoán đúng nguyên nhân gốc rễ, chỉ rõ điểm dị biệt, tránh bẫy trung bình cộng và so sánh chi phí cơ hội của 02 phương án can thiệp; mọi lập luận đều dẫn chứng chính xác từ `sunhouse_shopee_campaign_2025.csv` và đối chiếu đầy đủ bảng chuẩn `sunhouse_campaign_roas_targets.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **Sunhouse Mall (Shopee)** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **Sunhouse Mall (Shopee)** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 480 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `sunhouse_shopee_campaign_2025.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **350 - 430 từ**, trình bày mạch lạc đầy đủ 4 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 4 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.
