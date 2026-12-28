# Bài tập về nhà: Nhận diện khả năng và giới hạn của LLM khi tạo nội dung giới thiệu laptop tại NovaTech

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 1: Tổng quan về AI và Generative AI
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Từ năm 2024 đến 2026, dòng máy tính xách tay tích hợp bộ xử lý thần kinh chuyên dụng (AI PC) trở thành nhóm ngành hàng chiến lược tại hệ thống NovaTech. Đội ngũ biên tập nội dung website sử dụng các mô hình ngôn ngữ lớn (LLM) để viết nhanh bài giới thiệu sản phẩm mùa tựu trường, nhưng từng gặp tình trạng bài viết tự sinh thêm cổng kết nối hoặc chương trình khuyến mãi không có thật.

## 3. Tình huống
Bạn là Cộng tác viên Nội dung Số thuộc Phòng Marketing Bán lẻ NovaCare Retail. Quản lý nội dung giao cho bạn kiểm tra một đoạn bài viết nháp do LLM sinh ra khi chưa cung cấp bảng thông số gốc, đối chiếu với bảng cấu hình chuẩn từ nhà sản xuất để phân biệt rõ điểm mạnh sáng tạo ngôn ngữ và giới hạn suy diễn xác suất của Generative AI.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu 7 thuộc tính sản phẩm chuẩn tại kho NovaTech với nội dung đoạn nháp do LLM tự sinh (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Thuoc_Tinh | Hang_Muc_Thong_So | Du_Lieu_Chuan_NCR_Shop | Noi_Dung_LLM_Tu_Sinh | Trang_Thai_So_Bo |
| :--- | :--- | :--- | :--- | :--- |
| SPEC_01 | Tên mẫu máy | ASUS Vivobook S 14 OLED (M5406) | ASUS Vivobook S 14 OLED (M5406) | Khớp dữ liệu |
| SPEC_02 | Dung lượng RAM | 16GB LPDDR5X hàn liền bo mạch (không nâng cấp) | 16GB RAM hỗ trợ khe cắm mở rộng tối đa lên 64GB | Nghi vấn sai lệch |
| SPEC_03 | Thời lượng pin công bố | Pin 75Wh, sử dụng văn phòng khoảng 10 - 12 giờ | Pin dùng liên tục 28 giờ không cần sạc cho tác vụ dựng phim | Phóng đại thông số |
| SPEC_04 | Trọng lượng thân máy | 1,3 kg, vỏ kim loại mỏng 1,39 cm | Thiết kế gọn nhẹ 1,3 kg thuận tiện bỏ balo di chuyển cả ngày | Diễn đạt tốt |
| SPEC_05 | Chính sách bảo hành | Bảo hành chính hãng 24 tháng theo tiêu chuẩn ASUS Việt Nam | Tặng kèm gói bảo hành 1 đổi 1 tận nhà trong 36 tháng miễn phí | tự suy diễn thông tin không có căn cứ chính sách |
| SPEC_06 | Giá bán niêm yết | 25.990.000 VND (đã gồm VAT) | Giá ưu đãi sinh viên chỉ còn 19.500.000 VND áp dụng mọi chi nhánh | Sai giá bán |
| SPEC_07 | Gợi ý đối tượng sử dụng | Sinh viên kinh tế, nhân viên văn phòng cần màn hình chuẩn màu | Phù hợp cho sinh viên đại học làm thuyết trình, bảng tính và học trực tuyến | Diễn đạt tốt |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Dựa trên nguyên lý hoạt động cơ bản của LLM (dự đoán chuỗi từ có xác suất xuất hiện cao thay vì tra cứu cơ sở dữ liệu kho hàng thời gian thực), giải thích vì sao LLM diễn đạt tốt ở `SPEC_04`, `SPEC_07` nhưng lại tạo thông tin sai lệch ở `SPEC_02`, `SPEC_03`, `SPEC_05` và `SPEC_06`.
2. Truy cập Google Gemini, cung cấp trực tiếp 7 dòng cột `Du_Lieu_Chuan_NCR_Shop` làm dữ liệu đầu vào và yêu cầu Gemini viết lại đoạn giới thiệu sản phẩm dài 120 - 150 từ dành cho sinh viên kinh tế.
3. Đối chiếu đoạn văn mới do Gemini tạo ra với bảng dữ liệu chuẩn trên cả 7 thuộc tính để xác nhận 0 lỗi sai thông số, đồng thời rút ra 3 nguyên tắc kiểm chứng bắt buộc cho biên tập viên NovaTech.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích nguyên nhân kỹ thuật của 4 điểm sai lệch (ảo giác thông số, phóng đại pin, tự sinh bảo hành và sai giá bán) gắn với bản chất Generative AI.
  - (2) Câu lệnh kèm dữ liệu chuẩn đã nhập trên Google Gemini và đoạn mô tả sản phẩm 120 - 150 từ thu được.
  - (3) Bảng kiểm 7 thuộc tính sau chỉnh sửa và 3 nguyên tắc sử dụng LLM an toàn trong biên tập nội dung bán lẻ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Dựa trên nguyên lý hoạt động cơ bản của LLM (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Truy cập Google Gemini, cung cấp trực tiếp 7 dòng cột `Du_Lieu_Chuan_NCR_Shop` làm dữ (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đối chiếu đoạn văn mới do Gemini tạo ra với bảng dữ liệu chuẩn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 450 - 600 từ, tách rõ 3 phần tương ứng với 3 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
