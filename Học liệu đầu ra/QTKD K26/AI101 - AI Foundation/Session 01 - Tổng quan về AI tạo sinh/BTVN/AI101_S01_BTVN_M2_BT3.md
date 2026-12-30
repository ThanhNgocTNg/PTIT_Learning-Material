# Bài tập về nhà: Thiết lập quy trình phối hợp AI hỗ trợ và con người phê duyệt hồ sơ chào giá B2B tại NovaCare Retail

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Phối hợp con người - AI và bảo mật dữ liệu B2B
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Khối Khách hàng Doanh nghiệp (B2B) của NovaCare Retail cung cấp trọn gói máy tính xách tay, máy tính bảng và thiết bị văn phòng theo lô lớn cho các ngân hàng, trường học và doanh nghiệp sản xuất giai đoạn 2024 - 2026. Mỗi bộ hồ sơ chào giá B2B đòi hỏi tốc độ phản hồi nhanh nhưng chứa nhiều thông tin thương mại nhạy cảm như mức chiết khấu bậc thang, hạn mức công nợ và điều khoản phạt hợp đồng.

## 3. Tình huống
Bạn là Chuyên viên Hỗ trợ Kinh doanh B2B (Sales Operations Executive) tại NovaCare Retail. Giám đốc Khối B2B muốn rút ngắn thời gian chuẩn bị một bộ hồ sơ đề xuất giải pháp (Proposal) từ 3 giờ xuống dưới 1,5 giờ bằng Google Gemini, song nghiêm cấm để lộ biểu chiết khấu đại lý hoặc gửi báo giá sai cấu hình cho đối tác. Bạn cần phân tách quy trình 8 công đoạn thành luồng cộng tác an toàn giữa nhân sự B2B và AI.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 công đoạn lập hồ sơ chào giá dự án cung cấp 120 laptop văn phòng tại Khối B2B NovaCare Retail (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Cong_Doan | Ten_Buoc_Nghiep_Vu | Dau_Vao_Thong_Tin | Do_Nhay_Cam_Bao_Mat | Rui_Ro_Neu_AI_Lam_Tu_Dong | TG_Hien_Tai_Phut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| B2B_01 | Đọc thư mời chào giá (RFP) của khách hàng để liệt kê yêu cầu cấu hình | Tệp PDF yêu cầu kỹ thuật đã che tên đối tác | Trung bình (cần che tên khách) | Bỏ sót chi tiết thời hạn bảo hành tận nơi | 30 |
| B2B_02 | Đối chiếu tồn kho thực tế trên hệ thống ERP nội bộ | Cơ sở dữ liệu kho ERP thời gian thực | Nội bộ | LLM không có kết nối kho thật nên sẽ tự ước đoán tồn kho | 15 |
| B2B_03 | Tính biên lợi nhuận gộp và phê duyệt tỷ lệ chiết khấu lô 120 máy | Bảng giá vốn nhập hàng & khung chiết khấu mật | Mật thương mại cao | Lộ giá vốn và tính sai thẩm quyền giảm giá | 25 |
| B2B_04 | Soạn phần giới thiệu năng lực hệ thống bảo hành toàn quốc NovaTech | Hồ sơ năng lực công khai của NovaCare Retail | Công khai | Ít rủi ro, chỉ cần kiểm tra số lượng điểm bán mới nhất | 25 |
| B2B_05 | Trình bày bảng so sánh 2 phương án cấu hình máy theo yêu cầu kỹ thuật | Thông số kỹ thuật công bố của hãng | Công khai | Có thể nhầm cổng kết nối nếu không đưa thông số gốc | 30 |
| B2B_06 | Xác định hạn mức tín dụng trả chậm 30 ngày cho doanh nghiệp mua | Báo cáo tài chính của đối tác & quy chế tín dụng | Mật tài chính cao | Vi phạm bảo mật đối tác và vượt thẩm quyền rủi ro | 20 |
| B2B_07 | Biên tập thư ngỏ đính kèm hồ sơ chào giá theo phong cách trang trọng | Khung ý chính do chuyên viên kinh doanh gạch đầu dòng | Thấp (dùng mã giả tên công ty) | Văn phong hơi khuôn mẫu nếu không chỉnh sửa | 20 |
| B2B_08 | Rà soát pháp lý lần cuối và ký số phát hành báo giá chính thức | Toàn bộ bộ hồ sơ hoàn chỉnh | Cam kết pháp lý | AI không có tư cách pháp nhân chịu trách nhiệm hợp đồng | 15 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Đánh giá từng công đoạn từ `B2B_01` đến `B2B_08` để thiết lập bảng phân vai Human-in-the-Loop: chỉ rõ công đoạn nào dùng Google Gemini xử lý sau khi ẩn danh, công đoạn nào dùng Gemini với dữ liệu công khai, và công đoạn nào bắt buộc thực hiện hoàn toàn trên hệ thống nội bộ bởi con người.
2. Thực hành trên Google Gemini cho tổ hợp công đoạn an toàn (`B2B_05` kết hợp `B2B_07`): nhập thông số công khai của 2 dòng laptop doanh nhân (14 inch, RAM 16GB, SSD 512GB) để tạo bảng so sánh tư vấn cho phòng mua hàng và bản nháp thư ngỏ gửi `[DOI_TAC_DOANH_NGHIEP_A]`.
3. Ước tính tổng thời gian mới của toàn quy trình 8 công đoạn khi áp dụng phân luồng AI hỗ trợ để đánh giá khả năng đạt mục tiêu rút ngắn thời gian chuẩn bị hồ sơ, đồng thời xác lập 4 quy tắc bảo mật thương mại bắt buộc cho đội ngũ kinh doanh B2B NovaCare Retail khi sử dụng Google Gemini.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng phân vai chi tiết Human-in-the-Loop cho 8 công đoạn chào giá B2B tại NovaCare Retail.
  - (2) Minh chứng câu lệnh và sản phẩm đầu ra từ Google Gemini gồm bảng đối chiếu 2 mẫu laptop và thư ngỏ đã ẩn danh tên đối tác.
  - (3) Bảng ước tính thời gian quy trình mới của 8 công đoạn chào giá và 4 quy tắc bảo mật dữ liệu thương mại B2B khi làm việc với Google Gemini.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Đánh giá từng công đoạn từ `B2B_01` đến `B2B_08` để thiết lập bảng phân vai Human-in-the-Loop (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thực hành trên Google Gemini cho tổ hợp công đoạn an toàn (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Ước tính tổng thời gian mới của toàn quy trình 8 công đoạn khi (25% - 2.5 điểm):**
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
