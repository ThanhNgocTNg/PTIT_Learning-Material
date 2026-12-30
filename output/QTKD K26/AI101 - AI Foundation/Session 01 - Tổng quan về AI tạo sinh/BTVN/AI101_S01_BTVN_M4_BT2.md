# Bài tập về nhà: Xây dựng kịch bản kiểm chứng chéo thông tin y khoa thường thức khi ứng dụng Google Gemini biên tập cẩm nang tại Bình An

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 1 & Lesson 3: Kiểm chứng chéo chống ảo giác nội dung sức khỏe
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Chuyên mục Góc Sức Khỏe trên website Nhà thuốc NovaCare Bình An giai đoạn 2024 - 2026 cung cấp hàng nghìn bài viết phổ biến kiến thức dinh dưỡng, phòng bệnh giao mùa và chăm sóc sức khỏe gia đình. Để nâng năng suất biên tập mà vẫn giữ vững uy tín chuyên môn y dược, Ban Nội dung triển khai mô hình dùng Google Gemini lập dàn ý và nháp ngôn ngữ phổ thông, kết hợp quy trình kiểm chứng chéo bắt buộc với hội đồng dược sĩ.

## 3. Tình huống
Bạn là Trưởng nhóm Biên tập Nội dung Sức khỏe Số tại Bình An. Trong đợt rà soát 6 bản thảo bài viết mùa giao mùa do cộng tác viên sử dụng LLM hỗ trợ, bạn phát hiện nhiều mệnh đề khẳng định tuyệt đối hoặc trích dẫn nghiên cứu mơ hồ. Bạn cần phân tích các điểm rủi ro này và sáng tạo kịch bản kiểm chứng chéo 2 chiều ngay trên Google Gemini kết hợp nguồn y văn chính thống.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 trích đoạn bản thảo bài viết sức khỏe thường thức cần rà soát tại Bình An (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Bai | Chu_De_Bai_Viet | Cau_Van_Do_AI_Sinh_Trong_Ban_Thao | Dau_Hieu_Rui_Ro_Hoc_Thuat | Yeu_Cau_Xu_Ly_Bien_Tap |
| :--- | :--- | :--- | :--- | :--- |
| ED_01 | Bổ sung Vitamin D mùa đông | Theo nghiên cứu của Đại học Y Harvard năm 2025 trên 50.000 người Việt, uống Vitamin D liều cao giúp khỏi cúm 100% | Trích dẫn số liệu nghi tự suy diễn thông tin không có căn cứ & cam kết khỏi bệnh 100% | Xóa trích dẫn ảo, sửa về vai trò hỗ trợ miễn dịch |
| ED_02 | Cách rửa mũi bằng nước muối sinh lý | Nên làm ấm nhẹ chai NaCl 0,9% và nghiêng đầu đúng tư thế khi vệ sinh mũi cho trẻ | Mô tả thao tác phổ thông hợp lý nhưng thiếu lưu ý độ tuổi | Đối chiếu hướng dẫn Bộ Y tế và thêm lưu ý trẻ sơ sinh |
| ED_03 | Uống đủ nước cho dân văn phòng | Chia nhỏ lượng nước uống rải đều các khung giờ làm việc thay vì đợi khát mới uống dồn | Kiến thức lối sống phổ thông an toàn | Giữ nguyên, tinh chỉnh câu chữ ngắn gọn |
| ED_04 | Thực phẩm hỗ trợ giấc ngủ | Uống trà tâm sen đặc mỗi ngày hoàn toàn không có tác dụng phụ cho người huyết áp thấp | Khẳng định tuyệt đối thiếu thận trọng với cơ địa đặc thù | Bổ sung cảnh báo tham khảo ý kiến bác sĩ/dược sĩ |
| ED_05 | Bảo quản thuốc gia đình | Nên gom toàn bộ các loại thuốc lẻ bỏ chung vào một lọ thủy tinh lớn cho gọn tủ thuốc | Lời khuyên sai nguyên tắc bảo quản làm mất nhãn và hạn dùng | Viết lại: bắt buộc giữ nguyên vỉ gốc và tờ hướng dẫn |
| ED_06 | Vận động phòng mỏi cổ vai gáy | Thực hiện bài giãn cơ cổ nhẹ nhàng 3 - 5 phút sau mỗi 60 phút làm việc với máy tính | Khuyến nghị vận động văn phòng lành mạnh | Giữ nguyên, thêm lưu ý ngưng tập nếu đau tê lan xuống tay |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 6 trích đoạn bản thảo để phân loại 3 dạng lỗi điển hình của AI tạo sinh trong biên tập nội dung sức khỏe: (1) tự suy diễn thông tin không có căn cứ nguồn nghiên cứu và con số thống kê (`ED_01`), (2) Đưa lời khuyên thực hành sai an toàn (`ED_04`, `ED_05`), và (3) Đúng hướng nhưng thiếu điều kiện giới hạn đối tượng (`ED_02`, `ED_06`).
2. Sáng tạo kịch bản sử dụng chính Google Gemini làm công cụ tự phản biện sơ bộ (Self-Critique Prompt): nhập lại 3 câu lỗi `ED_01`, `ED_04`, `ED_05` lên Google Gemini và yêu cầu AI chỉ ra các từ ngữ khẳng định quá mức, điểm thiếu căn cứ khoa học và viết lại theo văn phong giáo dục sức khỏe thận trọng.
3. Đánh giá kết quả tự phản biện của Google Gemini: điểm nào AI tự sửa tốt, điểm nào con người (dược sĩ duyệt bài) vẫn bắt buộc phải tra cứu lại dược thư/hướng dẫn chính thức của Bộ Y tế thay vì tin vào lần sửa thứ hai của AI.
4. Thiết kế Khung tiêu chuẩn xuất bản 5 tiêu chí (5-Point Medical Editorial Gate) kèm câu tuyên bố miễn trừ trách nhiệm chuẩn ở chân bài viết trên website Bình An.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích phân loại 3 nhóm lỗi học thuật - an toàn trên 6 bản thảo đầu vào.
  - (2) Câu lệnh phản biện và kết quả viết lại thực tế trên Google Gemini cho `ED_01`, `ED_04`, `ED_05`.
  - (3) Nhận xét giới hạn của kỹ thuật nhờ AI tự kiểm lỗi và vai trò chốt chặn cuối cùng của dược sĩ Bình An.
  - (4) Bộ 5 tiêu chí duyệt bài xuất bản và mẫu tuyên bố miễn trừ trách nhiệm y khoa chuẩn mực.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 6 trích đoạn bản thảo để phân loại 3 dạng lỗi điển (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Sáng tạo kịch bản sử dụng chính Google Gemini làm công cụ tự phản (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đánh giá kết quả tự phản biện của Google Gemini (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết kế Khung tiêu chuẩn xuất bản 5 tiêu chí (20% - 2.0 điểm):**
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
