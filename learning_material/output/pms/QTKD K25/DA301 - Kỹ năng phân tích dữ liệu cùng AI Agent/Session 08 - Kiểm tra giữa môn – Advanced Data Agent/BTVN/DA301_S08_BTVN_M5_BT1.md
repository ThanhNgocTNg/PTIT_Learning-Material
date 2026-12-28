# Bài tập về nhà: Milestone 5 - Đóng gói báo cáo phân tích toàn diện hiệu quả kinh doanh chuỗi nhà thuốc

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Milestone 5 - Đóng gói báo cáo phân tích toàn diện hiệu quả kinh doanh chuỗi nhà thuốc vào giải quyết bài toán kinh doanh cụ thể tại Chuỗi Nhà thuốc FPT Long Châu.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại Chuỗi Nhà thuốc FPT Long Châu, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 08):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1EjAEwLsu1KFEo-3yky0Nhn1HVfpTZJNY)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`longchau_prescriptions_sales.csv`** *(420 dòng, 18 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1t9lXZDohRR8Kl_OwbtYNGBxguSxgUO904RH2nDNTIpg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/15I2jUWqDEyJiKI6y8coLL2sY2MHakhAi/view)
  - **`longchau_pharmacy_master.csv`** *(35 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1JOgoVCOYQvorz3gF4EQxmEA2IXgjeawBLBCopy0Ytio/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1R46O6EAUm4XIc8gJFi-ZD82inHvVO54U/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1MDKjTZpz-a2E_XhBHrKT-mIpx2rmURZG/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `longchau_prescriptions_sales.csv` (5/420 dòng đầu)
| Prescription_ID | Store_ID | Order_Date | Shift_Time | Province | Medicine_Category | Is_Prescription_Required | Doctor_Prescription_No |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| LC_RX_10001 | LC_STR_032 | 2024-10-14 | Ca sang (07h-11h) | Thua Thien Hue | Thiet bi y te gia dinh | 0 | NON_RX |
| LC_RX_10002 | LC_STR_033 | 2024-10-30 | Ca sang (07h-11h) | Ha Noi | Duoc my pham cham soc da | 0 | NON_RX |
| LC_RX_10003 | LC_STR_009 | 2024-10-21 | Ca sang (07h-11h) | Ha Noi | Thiet bi y te gia dinh | 0 | NON_RX |
| LC_RX_10004 | LC_STR_013 | 2024-10-19 | Ca toi (18h-22h) | Can Tho | Thiet bi y te gia dinh | 0 | NON_RX |
| LC_RX_10005 | LC_STR_027 | 2024-10-02 | Ca toi (18h-22h) | Da Nang | Thuc pham chuc nang & Vitamin | 0 | NON_RX |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `longchau_pharmacy_master.csv` (5/35 dòng đầu)
| Store_ID | Store_Name | Store_Address | Province | Pharmacy_Tier | Pharmacist_In_Charge | GPP_Certificate_No | Open_Year |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| LC_STR_001 | Nha thuoc FPT Long Chau Ha Noi 1 | So 12 Duong Tran Phu, Ha Noi | Ha Noi | Tier_1_Hospital_Gate | Duoc si CK1 B | GPP_2024_101 | 2,020 |
| LC_STR_002 | Nha thuoc FPT Long Chau TP Ho Chi Minh 2 | So 24 Duong Tran Phu, TP Ho Chi Minh | TP Ho Chi Minh | Tier_1_Hospital_Gate | Duoc si CK1 C | GPP_2024_102 | 2,021 |
| LC_STR_003 | Nha thuoc FPT Long Chau Da Nang 3 | So 36 Duong Tran Phu, Da Nang | Da Nang | Tier_1_Hospital_Gate | Duoc si CK1 D | GPP_2024_103 | 2,022 |
| LC_STR_004 | Nha thuoc FPT Long Chau Hai Phong 4 | So 48 Duong Tran Phu, Hai Phong | Hai Phong | Tier_1_Hospital_Gate | Duoc si CK1 E | GPP_2024_104 | 2,023 |
| LC_STR_005 | Nha thuoc FPT Long Chau Can Tho 5 | So 60 Duong Tran Phu, Can Tho | Can Tho | Tier_1_Hospital_Gate | Duoc si CK1 F | GPP_2024_105 | 2,019 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `longchau_prescriptions_sales.csv` (420 bản ghi thô):**
  - Tổng số bản ghi đầu vào: **420 dòng**
  - Tổng số bản ghi vi phạm quy tắc chất lượng cần đưa vào vùng cách ly (`longchau_quarantine.csv`): **25 dòng** *(gồm 6 dòng trùng `Prescription_ID`, 8 dòng khuyết `Customer_Age`/`Pharmacist_ID`, 6 dòng `Quantity <= 0`, và các đơn thuốc kê đơn thiếu `Doctor_Prescription_No`)*
  - Tổng số bản ghi sạch hợp lệ (`longchau_clean_sales.csv`): **395 dòng**
  - Tổng doanh thu thực thu trên tập sạch (`SUM(Total_Amount)` của tập sạch): **206,148,000 VNĐ**
  - Giá trị đơn thuốc trung bình tập sạch (`MEAN(Total_Amount)`): **521,894 VNĐ**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (10 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone (40 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Đóng gói toàn bộ kết quả phân tích chất lượng, cơ cấu giỏ hàng và năng suất bán hàng thành báo cáo đánh giá năng lực giữa kỳ hoàn chỉnh.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (10 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Chuỗi Nhà thuốc FPT Long Châu, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Hồ sơ báo cáo phân tích kinh doanh chuỗi nhà thuốc FPT Long Châu đạt chuẩn bàn giao ban điều hành.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S08_BTVN_M5_BT1_[MãSinhViên]`.
- Nén thư mục thành tệp định dạng `.zip` và tải lên đúng vị trí quy định trên cổng hệ thống học tập LMS trước hạn chót được thông báo.
- Đảm bảo quyền truy cập tệp ở chế độ công khai để giảng viên và trợ giảng có thể tải về chấm điểm thuận tiện.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1 - Mức độ hoàn thành quy trình kỹ thuật và độ chính xác số liệu (Đánh giá tối đa 4.0 điểm):
  - Tiếp nhận và xử lý đầy đủ các trường dữ liệu theo đúng yêu cầu đề bài (1.0 điểm).
  - Kết quả tính toán các chỉ số thống kê, bảng số liệu và biểu đồ hoàn toàn chính xác, không có sai số số học (2.0 điểm).
  - Thao tác công cụ mượt mà, lưu vết đầy đủ các bước thực hiện trong báo cáo (1.0 điểm).
- Tiêu chí 2 - Độ sâu sắc của nhận định kinh doanh và chất lượng khuyến nghị (Đánh giá tối đa 4.0 điểm):
  - Nhận định chỉ ra đúng bản chất nguyên nhân, dựa trên bằng chứng dữ liệu xác thực, không suy diễn cảm tính (2.0 điểm).
  - Đề xuất được giải pháp hành động khả thi, phù hợp với bối cảnh kinh doanh thực tế của doanh nghiệp (2.0 điểm).
- Tiêu chí 3 - Kỹ năng trình bày và tính chuyên nghiệp của hồ sơ nộp bài (Đánh giá tối đa 2.0 điểm):
  - Báo cáo có bố cục mạch lạc, văn phong chuẩn mực kinh doanh, không lỗi chính tả (1.0 điểm).
  - Đặt tên tệp đúng quy cách, đóng gói sản phẩm ngăn nắp và nộp bài đúng hạn quy định (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*
