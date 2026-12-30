# Bài tập về nhà: Đánh giá đa phương thức tài liệu hướng dẫn bảo quản vắc-xin và kiểm chứng ảo giác trên Google Gemini tại Bình An

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 1 & Lesson 3: Đa phương thức và kiểm chứng ảo giác trên Google Gemini
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Bên cạnh chuỗi nhà thuốc, NovaCare Bình An mở rộng mạnh hệ thống Trung tâm Tiêm chủng giai đoạn 2024 - 2026, nơi việc tuân thủ quy trình dây chuyền lạnh (Cold Chain từ +2 độ C đến +8 độ C) mang tính bắt buộc tuyệt đối. Bộ phận Đào tạo Tiêm chủng muốn dùng Google Gemini để chuyển các tài liệu quy trình vận hành chuẩn (SOP) dài thành phiếu tóm tắt ôn tập cho điều dưỡng và nhân viên kho.

## 3. Tình huống
Bạn là Chuyên viên Đảm bảo Chất lượng Đào tạo tại Trung tâm Tiêm chủng Bình An. Một cộng tác viên đã nhờ AI tóm tắt quy trình bảo quản và xử lý sự cố tủ lạnh bảo quản vắc-xin nhưng chỉ nhập yêu cầu ngắn gọn không kèm tài liệu gốc, dẫn đến bản tóm tắt chứa nhiều ngưỡng nhiệt độ và thời gian xử lý sai lệch. Bạn cần đối soát lỗi, nạp lại tài liệu chuẩn trên Google Gemini và thiết lập cơ chế kiểm chứng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu 7 hạng mục quy trình dây chuyền lạnh nội bộ với bản tóm tắt lỗi do AI tự sinh khi thiếu tài liệu nguồn (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Hang_Muc | Noi_Dung_Quy_Trinh | Quy_Chuan_SOP_Noi_Bo_Long_Chau | Ban_Tom_Tat_AI_Tu_Sinh_Loi | Phan_Loai_Sai_Lech |
| :--- | :--- | :--- | :--- | :--- |
| VC_01 | Dải nhiệt độ bảo quản chuẩn | Duy trì nghiêm ngặt từ +2 độ C đến +8 độ C | Bảo quản mát thông thường từ 0 độ C đến 12 độ C | Sai ngưỡng nhiệt độ an toàn |
| VC_02 | Tần suất ghi nhật ký nhiệt độ | Kiểm tra thủ công tối thiểu 2 lần/ngày (sáng - chiều) kèm cảm biến tự động 24/7 | Chỉ cần kiểm tra thủ công 1 lần vào cuối tuần nếu có cảm biến | Giảm nhẹ quy trình giám sát |
| VC_03 | Vị trí đặt lọ vắc-xin trong tủ | Cách thành tủ 2 - 3 cm để lưu thông khí lạnh, không để ở cánh cửa tủ | Xếp sát vách tủ và tận dụng khay cánh cửa để tối ưu diện tích | Hướng dẫn ngược quy chuẩn |
| VC_04 | Cảnh báo mất điện nguồn chính | Kích hoạt máy phát dự phòng hoặc thùng lạnh đạt chuẩn, báo ngay quản lý trung tâm | Mở hé cửa tủ để thoát hơi ẩm trong lúc chờ có điện lại | Ảo giác thao tác gây hỏng lô hàng |
| VC_05 | Quyền quyết định hủy hoặc dùng tiếp lô nghi ngờ | Hội đồng chuyên môn dược - y tế lập biên bản đánh giá chỉ thị nhiệt | Nhân viên kho tự quan sát màu sắc lọ bằng mắt thường rồi cho xuất dùng | Vi phạm thẩm quyền chuyên môn |
| VC_06 | Định dạng phiếu nhắc tại kho | Bảng kiểm 1 trang treo cạnh tủ lạnh chuyên dụng | Đoạn văn xuôi dài 600 từ không phân bước | Chưa đạt yêu cầu trực quan |
| VC_07 | Thông tin định danh nhân sự trực | Ghi mã ca trực trên biểu mẫu mẫu đào tạo, không công khai SĐT riêng | Tự điền tên và số điện thoại giả định làm ví dụ gây nhầm số hotline thật | Nguy cơ nhầm số liên hệ khẩn |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích mức độ nghiêm trọng của từng lỗi từ `VC_01` đến `VC_07` và giải thích vì sao LLM có thể tạo ra các hướng dẫn nghe trôi chảy nhưng sai hoàn toàn nguyên tắc dây chuyền lạnh (như xếp ở cánh cửa tủ hay mở hé cửa tủ khi mất điện).
2. Soạn một tệp tài liệu chuẩn ngắn (hoặc văn bản/bảng thông số chuẩn gồm đúng 7 dòng cột `Quy_Chuan_SOP_Noi_Bo_Long_Chau`), đưa vào Google Gemini để tạo Phiếu kiểm tra nhanh đầu ca và cuối ca cho nhân viên kho vắc-xin.
3. Thực hiện đối chiếu ngược từng con số nhiệt độ, khoảng cách và thao tác trên Phiếu kiểm tra do Google Gemini tạo ra với 7 dòng SOP gốc để xác nhận không phát sinh chi tiết tự suy diễn, đồng thời đề xuất quy trình phê duyệt 3 bước trước khi ban hành tài liệu đào tạo nội bộ tại Trung tâm Tiêm chủng Bình An.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích chuyên sâu nguyên nhân ảo giác và tác động nghiệp vụ trên 7 hạng mục dây chuyền lạnh.
  - (2) Minh chứng câu lệnh đính kèm dữ liệu SOP gốc và Phiếu kiểm tra đầu ca - cuối ca do Google Gemini tạo ra.
  - (3) Biên bản kiểm chứng độ khớp 100% giữa đầu ra Google Gemini với 7 dòng SOP gốc kèm quy trình phê duyệt học liệu 3 bước tại Bình An.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích mức độ nghiêm trọng của từng lỗi từ `VC_01` đến `VC_07` và (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn một tệp tài liệu chuẩn ngắn (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hiện đối chiếu ngược từng con số nhiệt độ (25% - 2.5 điểm):**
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
