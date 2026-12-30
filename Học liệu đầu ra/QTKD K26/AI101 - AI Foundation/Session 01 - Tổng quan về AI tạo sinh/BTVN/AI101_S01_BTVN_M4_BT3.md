# Bài tập về nhà: Tái cấu trúc phân bổ thời gian làm việc của cửa hàng trưởng thông qua danh mục ứng dụng AI tạo sinh tại NovaTech

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 2: Ứng dụng AI nâng cao hiệu suất vận hành doanh nghiệp
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Tại hệ thống NovaTech giai đoạn 2024 - 2026, cửa hàng trưởng (Store Manager) được kỳ vọng dành phần lớn thời gian hiện diện tại sàn bán hàng để kèm cặp tư vấn viên và hỗ trợ khách hàng trực tiếp. Tuy nhiên, khảo sát nội bộ cho thấy các cửa hàng trưởng đang mất trung bình hơn 3,5 giờ mỗi ngày ngồi trước máy tính văn phòng để làm báo cáo chữ, soạn thông báo ca và tổng hợp ghi chú họp tuần.

## 3. Tình huống
Bạn là Chuyên viên Tối ưu Hiệu suất Bán lẻ (Retail Productivity Specialist) tại NovaCare Retail. Giám đốc Vận hành Toàn quốc giao bạn phân tích bảng nhật ký công việc 1 ngày điển hình của Cửa hàng trưởng để tái cấu trúc lại quỹ thời gian bằng Google Gemini, giúp giải phóng ít nhất 75 phút/ngày chuyển sang hoạt động huấn luyện bán hàng trực tiếp tại quầy.

## 4. Dữ liệu / Thông tin đầu vào
Bảng nhật ký phân bổ thời gian các đầu việc hành chính - quản lý trong ngày của Cửa hàng trưởng NovaTech (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Viec | Ten_Dau_Viec_Hang_Ngay | Khung_Gio | Ban_Chat_Cong_Viec | TG_Hien_Tai_Phut | Rui_Ro_Bao_Mat_Va_Tham_Quyen |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SM_01 | Soạn bản tin nhắn khích lệ đầu ngày và nhắc trọng tâm ngành hàng cho 2 ca | 07:45 - 08:15 | Soạn thảo văn bản từ mục tiêu tuần | 30 | Không có PII nếu chỉ nêu tên dòng sản phẩm trọng tâm |
| SM_02 | Đọc và tóm tắt 5 văn bản hướng dẫn chương trình khuyến mãi mới từ Hội sở | 08:30 - 09:20 | Đọc hiểu và rút ý chính từ PDF nội bộ | 50 | Cần đối chiếu kỹ ngày áp dụng và điều kiện áp dụng |
| SM_03 | Trực tiếp giải quyết khiếu nại khách hàng căng thẳng ngay tại quầy thu ngân | 10:30 - 11:05 | Giao tiếp trực tiếp, thấu cảm và ra quyết định | 35 | Con người thực hiện trực tiếp 100% |
| SM_04 | Tổng hợp nguyên nhân khách rời cửa hàng chưa mua từ 25 dòng ghi chú nháp của nhân viên | 13:30 - 14:15 | Phân nhóm văn bản phi cấu trúc | 45 | Ghi chú không chứa tên khách, chỉ ghi lý do giá/màu/tồn kho |
| SM_05 | Kiểm đếm đối chiếu niêm phong tủ trưng bày điện thoại cao cấp khi giao ca | 14:15 - 14:40 | Kiểm tra vật lý tài sản cửa hàng | 25 | Thao tác vật lý & ký biên bản tài sản 100% bởi con người |
| SM_06 | Đánh giá năng lực và trò chuyện định hướng nghề nghiệp 1-1 với nhân viên thử việc | 16:00 - 16:30 | Huấn luyện con người và đánh giá nhân sự | 30 | Con người thực hiện 100%, không đưa hồ sơ cá nhân lên AI |
| SM_07 | Viết email báo cáo tổng kết cuối ngày gửi Giám đốc Khu vực từ các gạch đầu dòng số liệu | 20:30 - 21:05 | Chuyển gạch đầu dòng thành báo cáo mạch lạc | 35 | Cần ẩn thông tin định danh nhân viên và tự kiểm tra lại con số doanh thu |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân loại 7 đầu việc của Cửa hàng trưởng thành nhóm Tác vụ hành chính ngôn ngữ có thể tăng tốc bằng Google Gemini và nhóm Tác vụ hiện trường/lãnh đạo con người bất khả thay thế, giải thích cơ sở phân loại.
2. Xây dựng phương án tái cấu trúc thời gian cụ thể cho các đầu việc được AI hỗ trợ (ước tính thời gian mới gồm thời gian nhập câu lệnh + thời gian cửa hàng trưởng đọc duyệt lại), chứng minh tổng quỹ thời gian giải phóng đạt tối thiểu 75 phút/ngày.
3. Thực hành ngay trên Google Gemini cho đầu việc `SM_04`: tự tạo 8 dòng ghi chú giả định lý do khách vào xem điện thoại nhưng chưa mua (ví dụ hết màu titan, chờ lương, so sánh trả góp...), yêu cầu Gemini gom nhóm nguyên nhân và gợi ý 2 hành động khắc phục cho ca chiều.
4. Đề xuất kế hoạch tái đầu tư quỹ thời gian tiết kiệm được vào các hoạt động tạo giá trị gia tăng tại sàn bán hàng NovaTech kèm nguyên tắc kiểm soát sai số con số trong báo cáo `SM_07`.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bảng phân loại 7 đầu việc của Cửa hàng trưởng và lập luận phân tách công việc hành chính ngôn ngữ vs lãnh đạo hiện trường.
  - (2) Phương án phân bổ lại quỹ thời gian trước và sau khi ứng dụng Google Gemini (định lượng từng mục và tổng số phút giải phóng).
  - (3) Minh chứng thực nghiệm trên Google Gemini cho bài toán gom nhóm lý do khách chưa mua (`SM_04`).
  - (4) Kế hoạch sử dụng thời gian dôi dư tại sàn bán hàng và quy tắc kiểm tra số liệu trước khi gửi báo cáo ngày (`SM_07`).

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân loại 7 đầu việc của Cửa hàng trưởng thành nhóm Tác vụ hành (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xây dựng phương án tái cấu trúc thời gian cụ thể cho các đầu (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hành ngay trên Google Gemini cho đầu việc `SM_04` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đề xuất kế hoạch tái đầu tư quỹ thời gian tiết kiệm được vào (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 600 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
