# Bài tập về nhà: Thiết kế kiến trúc phân tầng giữa AI Chatbot chuyên biệt và tổng đài viên xử lý khiếu nại công nợ COD tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Tổng hợp Session 06: Thiết kế kiến trúc AI Chatbot & phân tầng vận hành
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Đứng trước mục tiêu phục vụ hơn 300.000 nhà bán hàng hoạt động thường xuyên trong năm 2026 mà không làm tăng chi phí nhân sự tổng đài tuyến tính theo sản lượng đơn, Ban Giám đốc SwiftPost yêu cầu thiết kế lại toàn bộ luồng tiếp nhận hỗ trợ công nợ COD theo kiến trúc lai (Hybrid AI - Human Architecture) gồm 3 tầng: Tầng 0 (Menu tra cứu nhanh), Tầng 1 (AI Chatbot LLM chuyên biệt) và Tầng 2 (Chuyên viên Đối soát & Kế toán).

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng nhóm Thiết kế Giải pháp Trợ lý Số (Lead Conversational AI Architect) tại SwiftPost**. Hiện tại SwiftPost chưa có bản thiết kế tổng thể quy định rõ tỷ lệ phân bổ lưu lượng giữa 3 tầng, quy chuẩn Instructions cho Tầng 1 và giao thức truyền dữ liệu ngữ cảnh sang Tầng 2. Nếu phân bổ sai, Tầng 1 quá tải bởi câu hỏi nút bấm đơn giản hoặc lấn sân sang Tầng 2 gây sai sót tài chính. Bạn cần thiết kế bản kiến trúc toàn diện dựa trên số liệu vận hành thực tế.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu vận hành theo tháng của 8 phân nhóm yêu cầu công nợ COD tổng hợp từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Tier_Code | Phan_Nhom_Yeu_Cau_COD | San_Luong_Phien_Thang | Rule_Success_Pct | LLM_Success_Pct | Escalation_Pct | Chi_Phi_Nhan_Vien_VND_Phien | Thoi_Gian_Xu_Ly_Nhan_Vien_Phut |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| T_COD_01 | Xem lich doi soat co dinh trong tuan | 42000 | 95 | 100 | 0 | 12000 | 3.0 |
| T_COD_02 | Kiem tra trang thai lenh chuyen khoan theo ma | 38000 | 88 | 98 | 2 | 12000 | 3.5 |
| T_COD_03 | Giai thich chi tiet cac khoan khau tru trong ky | 35000 | 15 | 92 | 8 | 18000 | 6.5 |
| T_COD_04 | Tu van dieu kien & bieu phi Ung tien COD nhanh | 24000 | 25 | 95 | 5 | 15000 | 5.0 |
| T_COD_05 | Huong dan xuat bang ke doi soat Excel & hoa don | 19000 | 30 | 96 | 4 | 15000 | 4.5 |
| T_COD_06 | Tra soat lech tien thu ho giua bien lai va app | 11000 | 0 | 85 | 100 | 28000 | 12.0 |
| T_COD_07 | Xu ly lenh chuyen khoan treo/hoan tu ngan hang | 8000 | 0 | 80 | 100 | 30000 | 14.0 |
| T_COD_08 | Dieu chinh han muc giu lai bao lanh don khieu nai | 5000 | 0 | 75 | 100 | 32000 | 15.0 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Tính tổng sản lượng phiên/tháng và thiết kế **Ma trận định tuyến lưu lượng 3 tầng**: phân bổ cụ thể từng phân nhóm `T_COD_01` đến `T_COD_08` vào Tầng 0 (Rule-based/Quick Action), Tầng 1 (AI Chatbot LLM giải quyết dứt điểm) và Tầng 2 (AI thu thập hồ sơ rồi chuyển Chuyên viên), kèm ước tính số phiên nhân viên tiết kiệm được mỗi tháng tại nhóm Tầng 1 dựa trên `LLM_Success_Pct`.
2. Thiết kế **Đặc tả hệ thống (System Blueprint)** cho Tầng 1 gồm: đối tượng mục tiêu, nguồn dữ liệu đầu vào cần kết nối (chỉ đọc - Read-only), định dạng đầu ra chuẩn và cơ chế bảo vệ dữ liệu tài chính nhạy cảm của chủ shop.
3. Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho AI Chatbot Tầng 1 đảm bảo xử lý mượt mà nhóm `T_COD_03`, `04`, `05` và thu thập đủ chứng từ bàn giao cho nhóm `T_COD_06`, `07`, `08`.
4. Xây dựng **Bộ chỉ số đo lường hiệu quả vận hành (KPIs & Guardrail Metrics)** gồm 4 chỉ số định lượng có công thức tính rõ ràng để Ban Giám đốc nghiệm thu kiến trúc sau 1 tháng triển khai.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Định tuyến lưu lượng 3 tầng và tính toán hiệu quả tiết kiệm nguồn lực.
  - (2) System Blueprint & nguyên tắc bảo mật Read-only.
  - (3) Master Instructions 4 khối kèm mẫu thử Gemini.
  - (4) Bộ 4 chỉ số KPIs & Guardrail Metrics.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Tính tổng sản lượng phiên/tháng và thiết kế **Ma trận định tuyến lưu lượng 3 tầng** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Đặc tả hệ thống (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho AI Chatbot Tầng 1 (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Xây dựng **Bộ chỉ số đo lường hiệu quả vận hành (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 650 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
