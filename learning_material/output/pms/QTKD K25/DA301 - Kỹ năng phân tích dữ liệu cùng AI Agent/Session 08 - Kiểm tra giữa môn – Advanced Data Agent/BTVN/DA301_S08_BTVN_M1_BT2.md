# Bài tập về nhà: Kiểm định tính nhất quán công thức số học trên từng hóa đơn bán lẻ dược phẩm FPT Long Châu

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S08_BTVN_M1_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 08 - Kiểm tra giữa môn – Advanced Data Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB - Dễ)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Chuỗi Nhà thuốc FPT Long Châu, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Kiểm định Dữ liệu (Junior Data Quality Analyst) tại Chuỗi Nhà thuốc FPT Long Châu.
- **Tình huống phát sinh:** Trước khi tổng hợp báo cáo giữa kỳ của chuỗi FPT Long Châu, kiểm toán nội bộ yêu cầu xác minh 100% các dòng trong `longchau_prescriptions_sales.csv` (420 bản ghi đơn thuốc) có khớp đẳng thức `Gross_Amount = Unit_Price * Quantity` và `Total_Amount = Gross_Amount - Discount_Amount` hay không.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 08):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1EjAEwLsu1KFEo-3yky0Nhn1HVfpTZJNY)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`longchau_prescriptions_sales.csv`** *(420 dòng, 18 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1t9lXZDohRR8Kl_OwbtYNGBxguSxgUO904RH2nDNTIpg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/15I2jUWqDEyJiKI6y8coLL2sY2MHakhAi/view)
  - **`longchau_pharmacy_master.csv`** *(35 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1JOgoVCOYQvorz3gF4EQxmEA2IXgjeawBLBCopy0Ytio/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1R46O6EAUm4XIc8gJFi-ZD82inHvVO54U/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1MDKjTZpz-a2E_XhBHrKT-mIpx2rmURZG/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `longchau_prescriptions_sales.csv` (5/420 dòng đầu)
| Prescription_ID | Store_ID | Province | Medicine_Category | Is_Prescription_Required | Unit_Price | Quantity | Gross_Amount |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| LC_RX_10001 | LC_STR_032 | Thua Thien Hue | Thiet bi y te gia dinh | 0 | 279,000 | 1 | 279,000 |
| LC_RX_10002 | LC_STR_033 | Ha Noi | Duoc my pham cham soc da | 0 | 261,000 | 2 | 522,000 |
| LC_RX_10003 | LC_STR_009 | Ha Noi | Thiet bi y te gia dinh | 0 | 273,000 | 1 | 273,000 |
| LC_RX_10004 | LC_STR_013 | Can Tho | Thiet bi y te gia dinh | 0 | 278,000 | 2 | 556,000 |
| LC_RX_10005 | LC_STR_027 | Da Nang | Thuc pham chuc nang & Vitamin | 0 | 332,000 | 2 | 664,000 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `longchau_pharmacy_master.csv` (5/35 dòng đầu)
| Store_ID | Province | Store_Address | Tier | Store_Name | Pharmacy_Tier | Pharmacist_In_Charge | GPP_Certificate_No |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| LC_STR_001 | Ha Noi | So 12 Duong Tran Phu, Ha Noi | Tier_1_Hospital_Gate | Nha thuoc FPT Long Chau Ha Noi 1 | Tier_1_Hospital_Gate | Duoc si CK1 B | GPP_2024_101 |
| LC_STR_002 | TP Ho Chi Minh | So 24 Duong Tran Phu, TP Ho Chi Minh | Tier_1_Hospital_Gate | Nha thuoc FPT Long Chau TP Ho Chi Minh 2 | Tier_1_Hospital_Gate | Duoc si CK1 C | GPP_2024_102 |
| LC_STR_003 | Da Nang | So 36 Duong Tran Phu, Da Nang | Tier_1_Hospital_Gate | Nha thuoc FPT Long Chau Da Nang 3 | Tier_1_Hospital_Gate | Duoc si CK1 D | GPP_2024_103 |
| LC_STR_004 | Hai Phong | So 48 Duong Tran Phu, Hai Phong | Tier_1_Hospital_Gate | Nha thuoc FPT Long Chau Hai Phong 4 | Tier_1_Hospital_Gate | Duoc si CK1 E | GPP_2024_104 |
| LC_STR_005 | Can Tho | So 60 Duong Tran Phu, Can Tho | Tier_1_Hospital_Gate | Nha thuoc FPT Long Chau Can Tho 5 | Tier_1_Hospital_Gate | Duoc si CK1 F | GPP_2024_105 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `longchau_prescriptions_sales.csv` (420 bản ghi thô):**
  - Tổng số bản ghi đầu vào: **420 dòng**
  - Tổng số bản ghi vi phạm quy tắc chất lượng cần đưa vào vùng cách ly (`longchau_quarantine.csv`): **25 dòng** *(gồm 6 dòng trùng `Prescription_ID`, 8 dòng khuyết `Customer_Age`/`Pharmacist_ID`, 6 dòng `Quantity <= 0`, và các đơn thuốc kê đơn thiếu `Doctor_Prescription_No`)*
  - Tổng số bản ghi sạch hợp lệ (`longchau_clean_sales.csv`): **395 dòng**
  - Tổng doanh thu thực thu trên tập sạch (`SUM(Total_Amount)` của tập sạch): **206,148,000 VNĐ**
  - Giá trị đơn thuốc trung bình tập sạch (`MEAN(Total_Amount)`): **521,894 VNĐ**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `longchau_prescriptions_sales.csv, longchau_pharmacy_master.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`Prescription_ID, Store_ID, Province, Medicine_Category, Is_Prescription_Required, Unit_Price, Quantity, Gross_Amount, Discount_Amount, Total_Amount, Customer_Age, Pharmacist_ID | Store_ID, Store_Address, Province, Tier`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Chạy kiểm định số học từng dòng trong Python Sandbox trên `longchau_prescriptions_sales.csv`; kiểm tra miền giá trị hợp lệ cho `Customer_Age`, `Quantity`, `Unit_Price` và đối soát khóa `Store_ID` với `longchau_pharmacy_master.csv`; thống kê tổng số bản ghi đạt chuẩn và bản ghi sai lệch (nếu có).
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Chuỗi Nhà thuốc FPT Long Châu.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 450 - 600 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Chuỗi Nhà thuốc FPT Long Châu.
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng báo cáo kiểm định đẳng thức hóa đơn và bảng kiểm tra toàn vẹn tham chiếu `Store_ID` cho 420 bản ghi đơn thuốc Long Châu.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S08_BTVN_M1_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `longchau_prescriptions_sales.csv, longchau_pharmacy_master.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng báo cáo kiểm định đẳng thức hóa đơn và bảng kiểm tra toàn vẹn tham chiếu `Store_ID` cho 420 bản ghi đơn thuốc Long Châu. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Chuỗi Nhà thuốc FPT Long Châu, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (450 - 600 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S08_BTVN_M1_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*
