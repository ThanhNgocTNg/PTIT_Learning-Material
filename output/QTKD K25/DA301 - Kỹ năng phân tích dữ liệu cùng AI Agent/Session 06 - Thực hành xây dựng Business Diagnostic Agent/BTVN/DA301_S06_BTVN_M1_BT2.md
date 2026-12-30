# Bài tập về nhà: Khảo sát biến động doanh thu và sản lượng giữa hai kỳ theo khu vực địa lý tại TH True Milk

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S06_BTVN_M1_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 06 - Thực hành xây dựng Business Diagnostic Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB - Dễ)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Tập đoàn TH (TH True Milk), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Phân tích Kinh doanh (Junior Business Analyst) tại Tập đoàn TH (TH True Milk).
- **Tình huống phát sinh:** Phòng Kế hoạch Kinh doanh TH True Milk tiếp nhận tệp `thtruemilk_regional_sales.csv` (360 bản ghi) và cần nhanh chóng thống kê khu vực nào tăng trưởng mạnh và khu vực nào sụt giảm doanh thu so với kỳ trước.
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
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `thtruemilk_regional_sales.csv, thtruemilk_product_master.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`Record_ID, Region, Sales_Channel, Product_SKU, Product_Name, Category, Prior_Volume, Current_Volume, Prior_Price, Current_Price, Prior_Revenue, Current_Revenue, Revenue_Variance | SKU, Product_Name, Category, Std_Cost, Base_Price, Margin`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Sử dụng Python Sandbox tổng hợp `Prior_Revenue`, `Current_Revenue`, `Revenue_Variance`, `Prior_Volume`, `Current_Volume` theo từng `Region`; tính phần trăm tăng trưởng `Rev_Growth_% = (Revenue_Variance / Prior_Revenue) * 100%` và `Vol_Growth_% = ((Current_Volume - Prior_Volume) / Prior_Volume) * 100%` cho từng vùng.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Tập đoàn TH (TH True Milk).

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 450 - 600 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Tập đoàn TH (TH True Milk).
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng tổng hợp tăng trưởng Doanh thu và Sản lượng theo từng `Region` kèm nhận diện Top 2 vùng suy giảm mạnh nhất.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S06_BTVN_M1_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `thtruemilk_regional_sales.csv, thtruemilk_product_master.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng tổng hợp tăng trưởng Doanh thu và Sản lượng theo từng `Region` kèm nhận diện Top 2 vùng suy giảm mạnh nhất. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Tập đoàn TH (TH True Milk), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (450 - 600 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S06_BTVN_M1_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*
