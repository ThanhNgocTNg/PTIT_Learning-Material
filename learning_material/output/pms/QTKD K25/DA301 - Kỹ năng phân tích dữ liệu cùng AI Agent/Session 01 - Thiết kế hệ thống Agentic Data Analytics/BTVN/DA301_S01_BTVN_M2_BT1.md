# Bài tập về nhà: Milestone 2 - Mô hình hóa luồng trao đổi dữ liệu và phân tách nhiệm vụ Agent

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Thiết kế kiến trúc hệ thống Agentic Data Analytics và luồng phân tích dữ liệu vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp Thế Giới Di Động.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp Thế Giới Di Động, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 2 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 01):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1-dbLwP4hvM1S85FBWpUQfJdtpfHJ6C28)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`mwg_retail_transactions.csv`** *(150 dòng, 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1cH_lqoe17dmLpntQ9-Eo0jE7jf3bk2QqMaxDof29Glc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1lt7Mdp-ca-UfGoZjMZJYrI4hSRGZJF3R/view)
  - **`mwg_store_master.csv`** *(40 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1GRT5MO0C0ZkDT0SMuHqKqfT9GZrTHkWDOsW9QJJOwBM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/11FS-Cx-Tb1-GVSHUy14Adbgg1avRERAq/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1xobGWB0ZsMlssohHjwbMfSZAQG8yXLRc/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu giao dịch bán lẻ (`mwg_retail_transactions.csv`)
| transaction_id | store_id | transaction_date | category | channel | units_sold | net_revenue_vnd | cogs_vnd | gross_margin_pct |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| TX_1001 | ST_001 | 2024-10-14 | Dien thoai | Online_Web | 1 | 18,680,000 | 16,700,000 | 10.60% |
| TX_1002 | ST_002 | 2024-10-15 | Laptop | POS_Store | 1 | 14,530,000 | 12,490,000 | 14.04% |
| TX_1003 | ST_003 | 2024-10-16 | Dien thoai | POS_Store | 1 | 29,380,000 | 26,330,000 | 10.38% |
| TX_1004 | ST_004 | 2024-10-17 | Phu kien | App_Mobile | 4 | 1,920,000 | 1,350,000 | 29.69% |
| TX_1005 | ST_005 | 2024-10-18 | Dien thoai | App_Mobile | 1 | 15,110,000 | 13,490,000 | 10.72% |

#### Bảng 3.2: Trích xuất mẫu danh mục cửa hàng (`mwg_store_master.csv`)
| store_id | store_name | region | province | store_format | store_size_m2 | open_year |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| ST_001 | MWG Chi nhanh 1 | Mien Trung | Da Nang | The Gioi Di Dong | 150 | 2018 |
| ST_002 | MWG Chi nhanh 2 | Mien Nam | Binh Duong | Dien May Xanh | 250 | 2019 |
| ST_003 | MWG Chi nhanh 3 | Tay Nguyen | Lam Dong | TopZone | 350 | 2020 |
| ST_004 | MWG Chi nhanh 4 | Mien Tay | Tien Giang | Superstore | 500 | 2021 |

#### Bảng tổng hợp đối soát dữ liệu chuẩn (Control Totals):
- **Tổng số giao dịch:** 150 đơn hàng (gồm 5 ngành hàng: Điện thoại, Laptop, Phụ kiện, Điện gia dụng, Đồng hồ).
- **Tổng doanh thu thuần:** 2,194,790,000 VNĐ.
- **Tổng giá vốn hàng bán (COGS):** 1,896,070,000 VNĐ.
- **Tổng lợi nhuận gộp:** 298,720,000 VNĐ.
- **Tỷ suất biên lợi nhuận gộp toàn chuỗi:** 13.61%.
- **Cảnh báo đỏ (Red Alert):** Các chi nhánh `ST_001`, `ST_006`, `ST_011`, `ST_016` có biên lợi nhuận gộp dưới 12.0% (thấp hơn ngưỡng tiêu chuẩn ngành 18.0%), cần Agent phân tích nguyên nhân gốc rễ.

*Quy tắc bắt buộc: Toàn bộ chỉ số định lượng phải được tính toán trực tiếp thông qua Python Sandbox trong Google Antigravity, tuyệt đối không tự suy diễn nhẩm.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 2 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Mô hình hóa luồng trao đổi dữ liệu và phân tách nhiệm vụ Agent.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Thế Giới Di Động, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S01_BTVN_M2_BT1_[MãSinhViên]`.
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
