# Bài tập về nhà: Thiết kế khung kiểm định chất lượng câu lệnh đầu vào trước khi sản xuất nội dung đa kênh tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 02: Thiết kế khung kiểm định chất lượng câu lệnh Marketing
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Phòng Marketing Tăng trưởng của UrbanMate giai đoạn 2024 - 2026 cộng tác cùng lúc với nhiều nhân sự nội bộ và cộng tác viên viết bài bên ngoài (Freelance Copywriters) để sản xuất hàng trăm nội dung quảng cáo, bài blog phối đồ và mô tả gian hàng mỗi tháng. Khi các cộng tác viên dùng câu lệnh sơ sài trên LLM, bản thảo nộp về thường sai thông số chất liệu, lệch tông giọng thương hiệu và tốn rất nhiều thời gian biên tập lại.

## 3. Tình huống
Bạn là `Operations Intern` phụ trách tổng hợp dữ liệu hỗ trợ nhóm. Giám đốc Marketing yêu cầu bạn thiết kế Khung Kiểm định Chất lượng Câu lệnh Đầu vào (Pre-Generation Prompt Quality Gate) bắt buộc mọi nhân sự và cộng tác viên phải đối chiếu trước khi dùng Google Gemini sinh bản thảo.

## 4. Dữ liệu / Thông tin đầu vào
Bảng kiểm toán 6 lỗi bản thảo nội dung bắt nguồn từ câu lệnh đầu vào yếu của cộng tác viên tại UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Kiem_Toan | Hang_Muc_Noi_Dung | Loi_Phat_Hien_Tren_Ban_Thao_Nop_Ve | Nguyen_Nhan_Goc_O_Cau_Lenh_Prompt | Thoi_Gian_Sua_Lai_Phut |
| :--- | :--- | :--- | :--- | :--- |
| MK_01 | Bài Facebook Ads áo thun chạy bộ | Ghi chất liệu 100% Cotton thấm mồ hôi (thực tế dòng chạy bộ là 100% Polyester tính năng Quick-Dry) | Không cung cấp thành phần vải chuẩn vào mục Context | 35 |
| MK_02 | Bài Blog hướng dẫn chọn đồ công sở nam | Văn phong dịch thuật ngô nghê kiểu phương Tây (khuyên mặc vest dạ 3 lớp giữa mùa hè TP.HCM) | Thiếu Context khí hậu nhiệt đới Việt Nam và gu ăn mặc tối giản | 45 |
| MK_03 | Tiêu đề quảng cáo TikTok Shop | Dùng từ ngữ giật gân cam kết 'mặc không bao giờ nhăn rách suốt 10 năm' bị sàn từ chối duyệt | Thiếu Constraints cấm tuyên bố tuyệt đối vi phạm chính sách sàn | 30 |
| MK_04 | Mô tả combo quà tặng doanh nghiệp | Đưa thẳng tên một ngân hàng đối tác cũ chưa xin phép công bố vào bài viết mẫu | Vi phạm ràng buộc bảo mật thông tin đối tác B2B trong đầu vào | 25 |
| MK_05 | Kịch bản livestream giới thiệu kho | Viết liền một khối chữ 800 từ không có mốc thời gian hay phân đoạn cho MC đọc | Bỏ trống hoàn toàn thành phần Output Format cho kịch bản nói | 40 |
| MK_06 | Tin nhắn SMS Flash Sale cuối tháng | Dài 320 ký tự có dấu làm đội gấp 3 lần chi phí tin nhắn SMS dự kiến | Không khóa giới hạn cứng 160 ký tự không dấu trong Constraints | 20 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Từ bảng kiểm toán 6 mã lỗi `MK_01..MK_06`, tính tổng thời gian lãng phí cho việc biên tập sửa lỗi và phân tích quy luật: thành phần nào trong cấu trúc 5 phần RCTCO bị bỏ sót nhiều nhất và gây thiệt hại trực tiếp về chi phí/kiểm duyệt.
2. Thiết kế Thang chấm điểm chất lượng câu lệnh đầu vào 10 điểm (Prompt Readiness Scorecard) chia làm 5 tiêu chí tương ứng 5 chữ cái R - C - T - C - O, quy định rõ câu lệnh đạt tối thiểu bao nhiêu điểm mới được phép dùng để sản xuất nội dung cho UrbanMate.
3. Chọn lỗi `MK_01` hoặc `MK_06`, thiết kế một câu lệnh mẫu đạt chuẩn 10/10 theo thang điểm bạn vừa tạo và chạy thực tế trên Google Gemini để làm ví dụ minh họa chuẩn trong tài liệu hướng dẫn cộng tác viên.
4. Xây dựng bộ Thẻ dữ liệu thương hiệu cố định (UrbanMate Brand Context Block - dưới 100 từ) chứa tinh thần thương hiệu, đặc điểm khí hậu/form dáng nam giới Việt và danh sách từ ngữ cấm dùng để cộng tác viên luôn dán kèm vào đầu mọi Prompt.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích định lượng thời gian sửa lỗi lãng phí và chẩn đoán thành phần RCTCO khuyết thiếu trọng yếu từ `MK_01..MK_06`.
  - (2) Thang chấm điểm Prompt Readiness Scorecard thang 10 điểm kèm ngưỡng đạt chuẩn.
  - (3) Câu lệnh mẫu đạt chuẩn và kết quả đầu ra thực tế trên Google Gemini cho `MK_01` hoặc `MK_06`.
  - (4) Khối văn bản chuẩn UrbanMate Brand Context Block (< 100 từ) tái sử dụng cho toàn bộ cộng tác viên.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Từ bảng kiểm toán 6 mã lỗi `MK_01..MK_06` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Thang chấm điểm chất lượng câu lệnh đầu vào 10 điểm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chọn lỗi `MK_01` hoặc `MK_06`, thiết kế một câu lệnh mẫu đạt chuẩn 10/10 (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Xây dựng bộ Thẻ dữ liệu thương hiệu cố định (20% - 2.0 điểm):**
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
