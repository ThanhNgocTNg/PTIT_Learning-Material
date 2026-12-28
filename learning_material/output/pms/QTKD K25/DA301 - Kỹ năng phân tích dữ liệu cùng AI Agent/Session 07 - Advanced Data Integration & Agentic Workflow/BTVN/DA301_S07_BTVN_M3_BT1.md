# Bài tập về nhà: Milestone 3 - Áp dụng kỹ thuật nối bảng và phòng chống nhân bản bản ghi (Anti Fan-out)

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Thiết kế Data Ingestion Workflow và tích hợp dữ liệu đa nguồn vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp Giao Hàng Tiết Kiệm.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp Giao Hàng Tiết Kiệm, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 3 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 07):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1D-vPQhJ-ue2mC1vuzepBtcVOQQehKnbT)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`ghtk_b2b_merchants.csv`** *(40 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1oUqPsdVQ_j7rn_a9rGT8rPMCIPukbEYP_twU6Vph1fE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1OuShiXXuNHhBVMzetqf9LhvVxoponigJ/view)
  - **`ghtk_shipment_orders_batch.csv`** *(350 dòng, 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1ztFrckdOui5ERXI0sXiKxeqrknG2K31NoaC7CM_DQcY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/10XCIPQATK0phjuBUjmZjdOoOej1W744K/view)
  - **`ghtk_cod_reconciliation_batch.csv`** *(334 dòng, 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1P-GmTSQgKVBWH-9wc1K8mEDhcO8AV7J9pAVds9En5y8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/17zP_tkTTjsxcU0S_DWN0UH_kpGA2E-0b/view)
  - **`ghtk_tracking_scan_logs.csv`** *(1,050 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1FQO1_SQ4ufW1TkxEfPEDkBzl2x9J7pI9EpHzZ7w2sIc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Dc22CK_qqF-JTIawtSn0F9wDtKwir8Nx/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1ktMJcNcm_THue6ZyzV5N0HkdjMi4HlBP/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `ghtk_b2b_merchants.csv` (5/40 dòng đầu)
| merchant_id | merchant_name | industry | contract_tier | api_webhook_url | daily_order_quota | discount_rate_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MCH_1001 | Shop Đối Tác 1 Online | Fashion & Apparel | VIP_Diamond | https://api.merchant1.vn/ghtk-webhook | 1,359 | 15 |
| MCH_1002 | Shop Đối Tác 2 Online | Consumer Electronics | VIP_Diamond | https://api.merchant2.vn/ghtk-webhook | 278 | 15 |
| MCH_1003 | Shop Đối Tác 3 Online | Cosmetics & Beauty | VIP_Diamond | https://api.merchant3.vn/ghtk-webhook | 101 | 15 |
| MCH_1004 | Shop Đối Tác 4 Online | Home & Living | VIP_Diamond | https://api.merchant4.vn/ghtk-webhook | 613 | 15 |
| MCH_1005 | Shop Đối Tác 5 Online | FMCG Food | VIP_Diamond | https://api.merchant5.vn/ghtk-webhook | 551 | 15 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `ghtk_shipment_orders_batch.csv` (5/350 dòng đầu)
| waybill_id | merchant_id | creation_date | weight_gram | origin_hub | destination_hub | cod_amount_vnd | shipping_fee_vnd |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GHTK_WB_80001 | MCH_1032 | 2024-10-02 | 2,000 | HUB_HCM_01 | HUB_HN_01 | 250,000 | 45,000 |
| GHTK_WB_80002 | MCH_1013 | 2024-10-14 | 1,200 | HUB_HCM_01 | HUB_HN_02 | 450,000 | 35,000 |
| GHTK_WB_80003 | MCH_1024 | 2024-10-18 | 2,000 | HUB_HCM_02 | HUB_HCM_01 | 250,000 | 37,000 |
| GHTK_WB_80004 | MCH_1040 | 2024-10-12 | 2,000 | HUB_HCM_01 | HUB_HN_01 | 680,000 | 45,000 |
| GHTK_WB_80005 | MCH_1019 | 2024-10-15 | 500 | HUB_HCM_02 | HUB_HCM_01 | 450,000 | 22,000 |

#### Bảng 3.3: Trích xuất mẫu dữ liệu `ghtk_cod_reconciliation_batch.csv` (5/334 dòng đầu)
| waybill_id | reconciliation_date | cod_expected_vnd | cod_collected_vnd | service_fee_vnd | net_transfer_to_merchant_vnd | transfer_status | mismatch_flag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GHTK_WB_80001 | 2024-10-04 | 250,000 | 250,000 | 45,000 | 205,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80002 | 2024-10-16 | 450,000 | 450,000 | 35,000 | 415,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80003 | 2024-10-20 | 250,000 | 250,000 | 37,000 | 213,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80004 | 2024-10-14 | 680,000 | 680,000 | 45,000 | 635,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80005 | 2024-10-17 | 450,000 | 450,000 | 22,000 | 428,000 | TRANSFERRED | MATCHED |

#### Bảng 3.4: Trích xuất mẫu dữ liệu `ghtk_tracking_scan_logs.csv` (5/1,050 dòng đầu)
| scan_id | waybill_id | scan_timestamp | hub_code | scan_event | scanner_device_id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SCN_00001 | GHTK_WB_80001 | 2024-10-02 09:00:00 | HUB_HCM_01 | PICKUP_SCANNED | PDA_124 |
| SCN_00002 | GHTK_WB_80001 | 2024-10-02 17:00:00 | HUB_SORTING_CENTER | TRANSIT_HUB_SCANNED | PDA_143 |
| SCN_00003 | GHTK_WB_80001 | 2024-10-03 06:00:00 | HUB_HN_01 | DELIVERED_POD_SCANNED | PDA_121 |
| SCN_00004 | GHTK_WB_80002 | 2024-10-14 14:00:00 | HUB_HCM_01 | PICKUP_SCANNED | PDA_124 |
| SCN_00005 | GHTK_WB_80002 | 2024-10-14 22:00:00 | HUB_SORTING_CENTER | TRANSIT_HUB_SCANNED | PDA_132 |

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
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 3 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Áp dụng kỹ thuật nối bảng và phòng chống nhân bản bản ghi (Anti Fan-out).
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Giao Hàng Tiết Kiệm, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S07_BTVN_M3_BT1_[MãSinhViên]`.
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
