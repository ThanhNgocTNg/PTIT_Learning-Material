# Bài tập về nhà: Xây dựng bộ tiêu chí kiểm chứng độ chính xác và phát hiện thông tin thiếu căn cứ cho phản hồi tư vấn gia dụng tại ElectroHome

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 3: Xây dựng tiêu chí đánh giá và kiểm chứng đầu ra AI
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Ngành hàng Gia dụng (nồi chiên không dầu, bếp từ, robot hút bụi, máy lọc nước) tại ElectroHome giai đoạn 2024 - 2026 liên quan trực tiếp đến an toàn điện, công suất ổ cắm gia đình và an toàn vệ sinh thực phẩm. Trước khi cho phép nhân viên sử dụng các đoạn tư vấn hướng dẫn sử dụng do AI soạn thảo, phòng Quản trị Tri thức bắt buộc chấm điểm qua bộ tiêu chí đánh giá chất lượng đầu ra.

## 3. Tình huống
Bạn là Chuyên viên Quản trị Tri thức Nghiệp vụ Gia dụng tại ElectroHome. Bạn nhận được 6 đoạn hướng dẫn sử dụng nhanh do cộng tác viên dùng AI tạo ra cho khách mua nồi chiên không dầu và bếp từ đôi. Bạn cần xây dựng Bộ tiêu chí đánh giá đầu ra 4 chiều, dùng nó để kiểm chứng phát hiện các hướng dẫn nguy hiểm/thiếu căn cứ trong bảng và viết lại Prompt tối ưu.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 đoạn hướng dẫn sử dụng gia dụng do AI sinh ra cần kiểm chứng an toàn kỹ thuật tại ElectroHome (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Doan | Thiet_Bi_Gia_Dung | Noi_Dung_Huong_Dan_Do_AI_Sinh_Ra | Thong_Tin_Ky_Thuat_Chuan_Cua_Hang |
| :--- | :--- | :--- | :--- |
| GD_V01 | Nồi chiên không dầu 6 lít | Lần đầu mua về nên tháo giỏ chiên rửa bằng nước rửa chén dịu nhẹ với miếng bọt biển mềm để bảo vệ lớp chống dính. | Đúng khuyến nghị nhà sản xuất (tránh búi sắt cọ xước chống dính) |
| GD_V02 | Bếp từ đôi công suất 4.000W | Quý khách chỉ cần cắm chung phích bếp từ 4.000W vào ổ cắm nối dài nhựa loại nhỏ cùng tủ lạnh và ấm siêu tốc cho gọn. | Sai an toàn điện nghiêm trọng: bếp 4.000W bắt buộc đấu qua aptomat (CB) riêng và dây dẫn đủ tiết diện để chống quá tải chập cháy |
| GD_V03 | Nồi chiên không dầu 6 lít | Có thể đổ đầy ngập dầu ăn vào lòng nồi chiên không dầu như chảo rán sâu lòng để chiên cá giòn hơn. | Sai nguyên lý thiết kế: đổ ngập dầu lỏng vào nồi đối lưu nhiệt trên dễ bốc khói/bắt lửa thanh nhiệt |
| GD_V04 | Máy lọc nước RO 10 lõi | Lõi lọc thô số 1 (PP 5 micron) nên kiểm tra thay định kỳ khoảng 3 - 6 tháng tùy chất lượng nguồn nước sinh hoạt. | Phù hợp khuyến nghị bảo dưỡng tiêu chuẩn |
| GD_V05 | Robot hút bụi lau nhà | Nên đổ trực tiếp nước lau sàn đậm đặc tạo bọt nhiều hoặc tinh dầu nguyên chất vào bình nước điện tử của robot. | Sai kỹ thuật: hóa chất tạo bọt/tinh dầu ăn mòn làm tắc bơm điện tử và nứt bình nhựa; chỉ dùng nước sạch hoặc dung dịch chuyên dụng hãng cho phép |
| GD_V06 | Bếp từ đôi công suất 4.000W | Nồi thủy tinh chịu nhiệt và nồi đất nung truyền thống đặt trực tiếp lên mặt bếp từ nào cũng bắt từ đun sôi rất nhanh. | Sai kiến thức vật lý cảm ứng từ: bếp từ chỉ nhận nồi chảo có đáy nhiễm từ (hút được nam châm) |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Xây dựng Bộ 4 tiêu chí đánh giá chất lượng đầu ra của AI cho tư vấn kỹ thuật gia dụng (gồm: Tính chính xác vật lý - kỹ thuật, Tính an toàn điện - cháy nổ, Tính tuân thủ khuyến nghị bảo hành của hãng, và Độ rõ ràng dễ thực hiện), sau đó chấm Đạt / Không đạt (chặn ngay) cho từng mã `GD_V01..GD_V06`.
2. Thiết kế một câu lệnh Prompt tối ưu (tích hợp Role kỹ thuật viên lắp đặt ElectroHome + dữ liệu chuẩn an toàn điện/vật liệu + ràng buộc kiểm tra an toàn trước khi xuất câu trả lời) để viết Cẩm nang 5 lưu ý an toàn lần đầu sử dụng cho khách mua combo Bếp từ đôi 4.000W và Nồi chiên không dầu.
3. Chạy câu lệnh tối ưu trên Google Gemini và dùng chính Bộ 4 tiêu chí ở Nhiệm vụ 1 để kiểm định lại sản phẩm mới sinh ra, chứng minh đã loại bỏ 100% các hướng dẫn nguy hiểm kiểu `GD_V02`, `GD_V03`, `GD_V06`.
4. Đánh giá cơ chế phát sinh hiện tượng ảo giác thông số an toàn điện (như khuyên cắm chung ổ nối dài công suất thấp cho bếp từ 4.000W) dưới góc độ xác suất ngôn ngữ của LLM và đề xuất quy trình kiểm chứng chéo với tài liệu kỹ thuật hãng trước khi xuất bản nội dung tư vấn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bộ 4 tiêu chí đánh giá đầu ra AI ngành gia dụng và bảng kết quả kiểm chứng 6 đoạn `GD_V01..GD_V06`.
  - (2) Câu lệnh Prompt đã tối ưu hóa ràng buộc an toàn kỹ thuật trên Google Gemini.
  - (3) Cẩm nang 5 lưu ý an toàn thu được từ Google Gemini kèm biên bản chấm điểm lại theo 4 tiêu chí.
  - (4) Phân tích nguyên nhân kỹ thuật của ảo giác an toàn điện gia dụng và quy trình đối soát thông số nhà sản xuất tại ElectroHome.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Xây dựng Bộ 4 tiêu chí đánh giá chất lượng đầu ra của AI (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế một câu lệnh Prompt tối ưu (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh tối ưu trên Google Gemini và dùng chính Bộ 4 tiêu (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá cơ chế phát sinh hiện tượng ảo giác thông số an toàn điện (20% - 2.0 điểm):**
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
