# Bài tập về nhà: Thiết kế chiến lược chống quá tải bộ nhớ thông tin (Context Offloading) trong mô hình 3 lớp MCP - Tools - Skills

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S07_BTVN_M2_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 07 - Advanced Data Integration & Agentic Workflow
- **Mức độ:** Mức 2: Phân tích (PT - Trung bình)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Giao Hàng Tiết Kiệm (GHTK), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Thiết kế Luồng Dữ liệu (Agentic Workflow Analyst) tại Giao Hàng Tiết Kiệm (GHTK).
- **Tình huống phát sinh:** Khi số lượng vận đơn GHTK mở rộng từ 380 dòng mẫu lên 500.000 dòng/ngày, việc nạp trực tiếp tệp CSV vào cửa sổ hội thoại AI Agent sẽ gây tràn ngữ cảnh và tính sai tổng tiền COD.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 07):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1D-vPQhJ-ue2mC1vuzepBtcVOQQehKnbT)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`ghtk_multi_source_schema_sample.csv`** *(380 dòng, 13 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1qyYp_lXwuNqvwRgJo2Pe4-y9YEENY0emYS71X1XW7jY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1QR2D6lFb112YF8pAGXTvr_OQPPtiyiGN/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1ktMJcNcm_THue6ZyzV5N0HkdjMi4HlBP/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `ghtk_multi_source_schema_sample.csv` (5/380 dòng đầu)
| order_ref | partner_system_id | sender_province | receiver_province | package_weight_gram | declared_cod_vnd | shipping_fee_vnd | sync_status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GHTK_REF_20001 | SHOPEE_OPENAPI | TP Ho Chi Minh | Nghe An | 250 | 280,000 | 36,250 | SYNC_OK |
| GHTK_REF_20002 | SHOPEE_OPENAPI | Nghe An | TP Ho Chi Minh | 4,800 | 450,000 | 77,200 | SCHEMA_ERROR |
| GHTK_REF_20003 | LAZADA_CONNECTOR | Hai Phong | TP Ho Chi Minh | 250 | 150,000 | 36,250 | SYNC_OK |
| GHTK_REF_20004 | TIKTOK_SHOP_SYNC | TP Ho Chi Minh | Nghe An | 250 | 1,500,000 | 36,250 | SYNC_OK |
| GHTK_REF_20005 | LAZADA_CONNECTOR | Hai Phong | Binh Duong | 1,200 | 1,500,000 | 44,800 | SYNC_OK |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `ghtk_shipment_orders_batch.csv` (350 vận đơn):**
  - Tổng cước vận chuyển chuẩn (`SUM(shipping_fee_vnd)`): **13,447,000 VNĐ** *(Nếu nối trực tiếp không khử trùng lặp với `ghtk_tracking_scan_logs.csv` 1,050 dòng sẽ bị nhân gấp 3 lần thành 40,341,000 VNĐ!)*
  - Tổng tiền thu hộ COD kỳ vọng (`SUM(cod_amount_vnd)`): **110,840,000 VNĐ**
  - Tỷ lệ vận đơn khuyết thông tin đối soát trong `ghtk_cod_reconciliation_batch.csv`: **16 / 350 đơn (4.57% > ngưỡng 3.0%)**
- **Tệp `ghtk_multi_source_schema_sample.csv` (380 dòng):**
  - Tổng giá trị COD khai báo (`SUM(declared_cod_vnd)`): **217,010,000 VNĐ**
  - Tổng phí vận chuyển (`SUM(shipping_fee_vnd)`): **15,566,000 VNĐ**
  - Tỷ lệ đồng bộ thành công (`sync_status == 'SYNC_OK'`): **82.37%**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `ghtk_multi_source_schema_sample.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`order_ref, partner_system_id, sender_province, receiver_province, package_weight_gram, declared_cod_vnd, shipping_fee_vnd, sync_status`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Thiết kế kiến trúc phối hợp 3 lớp `MCP Connectors - Deterministic Tools - Analytics Skills` cho bài toán GHTK; chứng minh cách áp dụng Context Offloading trên `ghtk_multi_source_schema_sample.csv` (Agent chỉ đọc Schema + 5 dòng mẫu + bảng tổng hợp từ Sandbox theo `partner_system_id` và `sender_province`) thay vì nạp toàn bộ bảng thô.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Giao Hàng Tiết Kiệm (GHTK).

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 500 - 650 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Giao Hàng Tiết Kiệm (GHTK).
- **Sản phẩm kỹ thuật đặc thù của bài:** Tài liệu thiết kế mô hình 3 lớp MCP - Tools - Skills kèm kết quả tóm tắt dữ liệu cô đọng đã trích xuất qua Sandbox.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S07_BTVN_M2_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `ghtk_multi_source_schema_sample.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Tài liệu thiết kế mô hình 3 lớp MCP - Tools - Skills kèm kết quả tóm tắt dữ liệu cô đọng đã trích xuất qua Sandbox. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Giao Hàng Tiết Kiệm (GHTK), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (500 - 650 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S07_BTVN_M2_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*
