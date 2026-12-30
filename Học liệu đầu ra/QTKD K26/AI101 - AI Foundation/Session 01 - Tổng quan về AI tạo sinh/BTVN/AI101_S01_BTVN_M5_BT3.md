# Bài tập về nhà: Thiết kế cẩm nang hướng dẫn tương tác đa phương thức an toàn trên Google Gemini cho nhân viên mới gia nhập NovaCare Retail

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Tổng hợp Session 01: Cẩm nang tương tác đa phương thức an toàn trên Google Gemini
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Mỗi quý NovaCare Retail tuyển mới hàng trăm tư vấn viên bán lẻ, dược sĩ và nhân viên văn phòng có nền tảng kỹ năng số rất khác nhau. Trung tâm Đào tạo Nội bộ muốn ban hành một cuốn Cẩm nang Khởi đầu Nhanh (Quick-Start Onboarding Playbook) giúp nhân sự mới nắm vững ngay trong tuần đầu tiên: LLM là gì, Google Gemini làm được những phương thức nào, việc gì nên dùng và nguyên tắc bảo mật cốt lõi.

## 3. Tình huống
Bạn là `Junior Business Analyst` phối hợp cùng nhóm vận hành. Từ kết quả khảo sát 7 sai lầm phổ biến nhất của nhân viên thử việc trong quý vừa qua, Giám đốc Đào tạo yêu cầu bạn thiết kế Bản cẩm nang hướng dẫn chuẩn hóa kèm bài thực hành mẫu trên Google Gemini.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thống kê 7 sai lầm phổ biến của nhân viên thử việc khi mới sử dụng Google Gemini tại NovaCare Retail (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Loi | Mo_Ta_Hanh_Vi_Sai_Lam_Thuc_Te | Ty_Le_Gap_Phai_Pct | Bo_Phan_Thuong_Gap | Lo_Hong_Nhan_Thuc_Can_Khac_Phuc |
| :--- | :--- | :--- | :--- | :--- |
| OB_01 | Tin rằng Google Gemini kết nối trực tiếp với phần mềm kho nội bộ NovaTech | 42% | Tư vấn viên mới | Chưa hiểu ranh giới giữa LLM công cộng và hệ thống ERP nội bộ |
| OB_02 | Chụp nguyên màn hình CRM có họ tên và SĐT khách hàng tải lên Gemini nhờ dịch/tóm tắt | 38% | CSKH thử việc | Thiếu kỹ năng che vùng PII trên dữ liệu hình ảnh |
| OB_03 | Sao chép nguyên văn câu trả lời của AI gửi khách mà không đọc kiểm tra lại con số | 46% | Bán hàng & Marketing | Chưa nhận thức rủi ro ảo giác (Hallucination) của AI tạo sinh |
| OB_04 | Chỉ gõ văn bản thủ công từng dòng mà không biết tải tệp PDF công khai để hỏi | 55% | Hành chính & Mua hàng | Chưa biết khai thác tính năng đa phương thức tài liệu của Gemini |
| OB_05 | Hỏi Gemini liều phối hợp thuốc đặc trị thay vì tra cứu tài liệu chuyên môn và hỏi dược sĩ chính | 19% | Nhân viên học việc nhà thuốc | Nhầm lẫn công cụ ngôn ngữ với hệ thống hỗ trợ lâm sàng được cấp phép |
| OB_06 | Dán bảng tính thưởng doanh số nội bộ của cửa hàng lên AI nhờ viết nhận xét | 24% | Trợ lý cửa hàng | Chưa phân biệt dữ liệu nội bộ mật với dữ liệu công khai |
| OB_07 | Đổ lỗi cho AI khi bản báo cáo gửi quản lý có số liệu cộng tổng sai lệch | 31% | Nhân viên văn phòng mới | Chưa nắm nguyên tắc con người chịu trách nhiệm giải trình cuối cùng |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Từ 7 sai lầm thực tế trong bảng, cấu trúc lại thành 3 trụ cột kiến thức cốt lõi cần trang bị trong cẩm nang hội nhập: (Trụ cột 1) Hiểu đúng bản chất và giới hạn của LLM/Google Gemini, (Trụ cột 2) Khai thác đúng 3 phương thức đầu vào Văn bản - Hình ảnh - Tài liệu, và (Trụ cột 3) Kỷ luật bảo mật PII & Trách nhiệm giải trình của con người.
2. Thiết kế Quy tắc bàn tay 5 ngón (5 Golden Rules) ngắn gọn, dễ thuộc lòng cho nhân viên mới NovaCare Retail trước mỗi lần sử dụng Google Gemini, giải quyết trực tiếp các lỗi có tỷ lệ cao nhất (`OB_01` đến `OB_07`).
3. Sử dụng Google Gemini để thiết kế và chạy thử 01 Bài tập thực hành mẫu 10 phút dành cho buổi học hội nhập (sử dụng tài liệu công khai hoặc dữ liệu giả định sạch PII), ghi lại cả câu lệnh mẫu lẫn kết quả minh họa chuẩn để đưa vào cẩm nang.
4. Xây dựng phiếu tự đánh giá cam kết tuân thủ gồm 5 câu hỏi tình huống Đúng/Sai kèm giải thích ngắn để nhân viên mới ký xác nhận hoàn thành đào tạo.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Đề cương chi tiết 3 trụ cột kiến thức hội nhập ánh xạ khắc phục trọn vẹn 7 mã lỗi `OB_01..OB_07`.
  - (2) Bộ 5 Quy tắc vàng (5 Golden Rules) dành cho nhân sự NovaTech và Bình An.
  - (3) Minh chứng Bài tập thực hành mẫu 10 phút (câu lệnh và kết quả thực tế trên Google Gemini).
  - (4) Bộ 5 câu hỏi tình huống Đúng/Sai kèm đáp án giải thích chuẩn cho bài kiểm tra cam kết đầu vào.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Từ 7 sai lầm thực tế trong bảng (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Quy tắc bàn tay 5 ngón (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Sử dụng Google Gemini để thiết kế và chạy thử 01 Bài tập thực (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Xây dựng phiếu tự đánh giá cam kết tuân thủ gồm 5 câu hỏi (20% - 2.0 điểm):**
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
