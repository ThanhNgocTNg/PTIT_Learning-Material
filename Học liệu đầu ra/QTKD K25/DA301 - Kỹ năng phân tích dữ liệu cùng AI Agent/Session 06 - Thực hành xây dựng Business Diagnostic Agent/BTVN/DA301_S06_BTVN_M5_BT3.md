# Bài tập về nhà: Thiết kế khung ra quyết định giá bán và khuyến mãi có giới hạn biên lãi tối thiểu cho Tập đoàn TH

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S06_BTVN_M5_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 06 - Thực hành xây dựng Business Diagnostic Agent
- **Mức độ:** Mức 5: Thiết kế (TK - Xuất sắc)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Tập đoàn TH (TH True Milk), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Kiến trúc sư Chiến lược Thương mại Dữ liệu (Commercial Decision Architect) tại Tập đoàn TH (TH True Milk).
- **Tình huống phát sinh:** Nhằm chấm dứt tình trạng các giám đốc vùng tự ý phê duyệt chiết khấu quá sâu tại siêu thị gây suy giảm lợi nhuận gộp, Tập đoàn TH cần một khung chính sách giá động dựa trên dữ liệu PVM và biên lãi thực.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 06):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1L-6rKakA6_MvSLDeKOcDPV1mslyGI4Wu)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`thtruemilk_regional_sales.csv`** *(360 dòng, 23 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1z7P80N9ki7es8M3DMGleBuU85Z2K-acYvEwCJvLt7-o/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1v3NV4BC13GQ0bJwRXkqFD5RT2Z8G96OF/view)
  - **`thtruemilk_product_master.csv`** *(25 dòng, 10 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1URcOiNQPti_wtGd0WEuya8YRker4NioGn5n_p1mNoQE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1FVTAalqc4_PHjMZPpzA-hReFO_mE6IKX/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1z3UfdxQT7CkFN9g1YuWZY0bB9CXjF_bC/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `thtruemilk_regional_sales.csv` (5/360 dòng đầu)
| Record_ID | Region | Sales_Channel | Product_SKU | Product_Name | Category | Prior_Volume | Current_Volume |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TH_REC_0001 | Mien Bac | General Trade (GT) | TH_SKU_01 | Sua tuoi tiet trung TH 180ml | Sua tuoi tiet trung | 576 | 530 |
| TH_REC_0002 | Mien Bac | General Trade (GT) | TH_SKU_02 | Sua tuoi thanh trung TH 1L | Sua tuoi thanh trung | 839 | 802 |
| TH_REC_0003 | Mien Bac | General Trade (GT) | TH_SKU_03 | Sua chua an TH TopKid | Sua chua an | 517 | 474 |
| TH_REC_0004 | Mien Bac | General Trade (GT) | TH_SKU_04 | Sua hat cao cap TH Macca Oc Cho | Sua hat cao cap | 953 | 904 |
| TH_REC_0005 | Mien Bac | General Trade (GT) | TH_SKU_05 | Sua tuoi tiet trung It Duong 110ml | Sua tuoi tiet trung | 448 | 438 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `thtruemilk_product_master.csv` (5/25 dòng đầu)
| SKU | Product_Name | Category | Std_Cost | Base_Price | Margin | Actual_Avg_Price | Target_Margin_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TH_SKU_01 | Sua tuoi tiet trung TH 180ml | Sua tuoi tiet trung | 225,000 | 340,000 | 33.82 | 334,000 | 35.32 |
| TH_SKU_02 | Sua tuoi thanh trung TH 1L | Sua tuoi thanh trung | 265,000 | 420,000 | 36.9 | 410,000 | 38.4 |
| TH_SKU_03 | Sua chua an TH TopKid | Sua chua an | 175,000 | 285,000 | 38.6 | 277,000 | 40.1 |
| TH_SKU_04 | Sua hat cao cap TH Macca Oc Cho | Sua hat cao cap | 310,000 | 520,000 | 40.38 | 514,000 | 41.88 |
| TH_SKU_05 | Sua tuoi tiet trung It Duong 110ml | Sua tuoi tiet trung | 165,000 | 250,000 | 34 | 250,000 | 35.5 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `thtruemilk_regional_sales.csv` (360 dòng):**
  - Tổng Doanh thu kế hoạch / kỳ gốc (`SUM(Prior_Revenue)`): **100,000.00 triệu VNĐ**
  - Tổng Doanh thu thực tế (`SUM(Current_Revenue)`): **91,500.00 triệu VNĐ**
  - Tổng Chênh lệch doanh thu (`SUM(Revenue_Variance)`): **-8,500.00 triệu VNĐ**
  - Tổng Sản lượng thực tế (`SUM(Current_Volume)`): **255,741 thùng**
  - Tỷ lệ đứt hàng bình quân toàn mạng lưới (`MEAN(OOS_Rate_Pct)`): **6.83%**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `thtruemilk_regional_sales.csv, thtruemilk_product_master.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`Record_ID, Region, Sales_Channel, Product_SKU, Product_Name, Category, Prior_Volume, Current_Volume, Prior_Price, Current_Price, Prior_Revenue, Current_Revenue, Revenue_Variance | SKU, Product_Name, Category, Std_Cost, Base_Price, Margin`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ thiết kế: (1) Xác định ngưỡng biên lợi nhuận gộp tối thiểu (Margin Floor %) cho từng `Category` dựa trên `thtruemilk_product_master.csv` và thực tế giao dịch trong `thtruemilk_regional_sales.csv`; (2) Mô phỏng ma trận đánh đổi (Price-Volume Break-even Table): khi giảm giá 5% hoặc 10%, sản lượng phải tăng tối thiểu bao nhiêu % để giữ nguyên lợi nhuận gộp; (3) Thiết kế cổng kiểm duyệt Human-in-the-loop tự động chặn mọi đề xuất chiết khấu vi phạm ngưỡng; (4) Hoàn thiện bản đề xuất chính sách quản trị giá toàn quốc.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Tập đoàn TH (TH True Milk) (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Tập đoàn TH (TH True Milk), nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 700 - 850 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Tập đoàn TH (TH True Milk).
- **Sản phẩm kỹ thuật đặc thù của bài:** Ma trận hòa vốn Giá - Sản lượng (Price-Volume Break-even Matrix) và Khung quản trị chính sách chiết khấu cho Tập đoàn TH.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S06_BTVN_M5_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `thtruemilk_regional_sales.csv, thtruemilk_product_master.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Ma trận hòa vốn Giá - Sản lượng (Price-Volume Break-even Matrix) và Khung quản trị chính sách chiết khấu cho Tập đoàn TH. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Tập đoàn TH (TH True Milk), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (700 - 850 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S06_BTVN_M5_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*
