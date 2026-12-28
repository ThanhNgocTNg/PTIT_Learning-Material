# Bài tập về nhà: Phân tích ranh giới trách nhiệm con người và AI trong tuyển dụng và đào tạo tại NovaCare Retail

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Ứng dụng AI trong nhân sự và bảo mật thông tin
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Với mạng lưới hàng nghìn điểm bán NovaTech và Nhà thuốc Bình An mở rộng liên tục giai đoạn 2024 - 2026, Khối Nhân sự Đào tạo NovaCare Retail phải tổ chức hàng trăm lớp hội nhập mỗi quý cho tư vấn viên bán hàng và dược sĩ mới. Bộ phận Nhân sự muốn ứng dụng Google Gemini để tăng tốc biên soạn học liệu và chuẩn bị câu hỏi phỏng vấn, đồng thời phải đảm bảo công bằng tuyển dụng và bảo mật hồ sơ ứng viên.

## 3. Tình huống
Bạn là Chuyên viên Phát triển Nguồn nhân lực (L&D Specialist) tại NovaCare Retail. Một số chuyên viên tuyển dụng đề xuất tải toàn bộ CV gốc của ứng viên lên công cụ AI công cộng để chấm điểm tự động và chọn người trúng tuyển. Trưởng phòng Nhân sự yêu cầu bạn phân tích 7 đề xuất ứng dụng AI của phòng để lọc ra phương án đúng chuẩn đạo đức, bảo mật và hiệu quả.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 đề xuất ứng dụng AI tại Khối Nhân sự Đào tạo NovaCare Retail (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_De_Xuat | Mang_Nghiep_Vu | Noi_Dung_De_Xuat | Du_Lieu_Du_Kien_Dua_Vao_AI | Muc_Tieu_Ky_Vong | De_Xuat_Ban_Dau_Cua_Nhan_Vien |
| :--- | :--- | :--- | :--- | :--- | :--- |
| HR_01 | Tuyển dụng | Soạn bộ 10 câu hỏi phỏng vấn tình huống xử lý khách phàn nàn tại quầy | Bản mô tả công việc (JD) công khai | Chuẩn hóa ngân hàng câu hỏi | AI gợi ý nháp, HR chọn lọc |
| HR_02 | Tuyển dụng | Tải 50 tệp PDF CV ứng viên lên Gemini công cộng để xếp hạng Top 5 | CV gốc có ảnh, SĐT, CCCD, quê quán, mức lương cũ | Tiết kiệm thời gian đọc CV | AI chấm điểm và loại hồ sơ tự động |
| HR_03 | Đào tạo hội nhập | Tóm tắt sổ tay văn hóa phục vụ khách hàng 20 trang thành 1 trang Infographic chữ | Tài liệu đào tạo nội bộ phổ biến | Giúp nhân viên mới dễ nhớ | AI tóm tắt, giảng viên duyệt |
| HR_04 | Đánh giá thử việc | Quyết định chấm dứt thử việc nhân viên bán hàng dựa trên nhận xét AI sinh ra | Bảng doanh số cá nhân và biên bản nhắc nhở | Ra quyết định nhanh | AI kết luận đạt hay loại |
| HR_05 | Đào tạo nghiệp vụ | Tạo 5 kịch bản đóng vai (Role-play) tư vấn gói bảo hành mở rộng tại NovaTech | Quy định gói bảo hành công khai | Thực hành tại lớp học | AI sinh kịch bản, giảng viên hiệu chỉnh |
| HR_06 | Quan hệ lao động | Tính mức thưởng hiệu suất cuối năm và xử lý kỷ luật lao động cá nhân | Bảng lương chi tiết, mã nhân viên, hợp đồng lao động | Giảm việc cho C&B | AI tự tính và xuất quyết định |
| HR_07 | Truyền thông nội bộ | Gợi ý tiêu đề và bố cục bản tin vinh danh cửa hàng xuất sắc tháng | Danh hiệu thi đua công khai nội bộ | Tăng sức hút bản tin | AI tạo 3 phương án tiêu đề |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích từng đề xuất từ `HR_01` đến `HR_07` dựa trên 3 khía cạnh: (1) Rủi ro rò rỉ dữ liệu cá nhân/tiền lương (PII & Confidential Data), (2) Rủi ro thiên kiến hoặc thiếu thấu cảm con người trong quyết định nhân sự, và (3) Kết luận phê duyệt (Chấp thuận triển khai / Yêu cầu sửa đổi quy trình / Từ chối áp dụng tự động).
2. Chọn đề xuất hợp lệ `HR_05`, thực hành trên Google Gemini để tạo 2 tình huống đóng vai ngắn giữa Tư vấn viên NovaTech và khách hàng đang phân vân về lợi ích bảo hành chính hãng, sau đó đánh giá tính sát thực tế của kết quả.
3. Đề xuất quy trình thay thế an toàn cho `HR_02`: làm thế nào để chuyên viên tuyển dụng vẫn tận dụng được Google Gemini xây dựng bảng tiêu chí chấm CV (Scoring Rubric) mà tuyệt đối không cần tải hồ sơ cá nhân ứng viên lên hệ thống bên ngoài.
4. So sánh hiệu quả quản trị rủi ro giữa hai phương án ứng dụng AI trong tuyển dụng tại NovaCare Retail: (Phương án 1) Dùng AI tóm tắt hồ sơ ẩn danh so với (Phương án 2) Chỉ dùng AI thiết kế khung tiêu chí chấm điểm từ bản mô tả công việc công khai rồi do nhân sự trực tiếp đánh giá.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bảng phân tích đánh giá 7 đề xuất ứng dụng AI khối Nhân sự kèm quyết định quản trị rõ ràng cho từng mã.
  - (2) Minh chứng câu lệnh và 2 kịch bản đóng vai đào tạo thu được từ Google Gemini cho tác vụ `HR_05`.
  - (3) Giải pháp thiết kế lại quy trình hỗ trợ sàng lọc ứng viên bảo đảm an toàn PII 100% cho `HR_02`.
  - (4) Báo cáo đối sánh 2 phương án ứng dụng AI trong tuyển dụng xét trên 3 chiều: chi phí thời gian, tuân thủ bảo mật PII và tính công bằng nhân sự.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích từng đề xuất từ `HR_01` đến `HR_07` dựa trên 3 khía cạnh (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chọn đề xuất hợp lệ `HR_05` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đề xuất quy trình thay thế an toàn cho `HR_02` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — So sánh hiệu quả quản trị rủi ro giữa hai phương án ứng dụng (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 600 - 750 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
