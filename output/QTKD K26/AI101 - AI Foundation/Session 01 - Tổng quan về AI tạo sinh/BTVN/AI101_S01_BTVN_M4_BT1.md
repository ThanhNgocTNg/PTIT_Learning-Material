# Bài tập về nhà: Đề xuất giải pháp cải tiến luồng xử lý khiếu nại đa phương thức kết hợp bộ lọc bảo mật PII tại NovaCare Retail

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Thiết kế luồng xử lý đa phương thức có lớp chắn PII
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Khách hàng mua sắm trực tuyến trên website fptshop.com.vn và nhathuoclongchau.com.vn giai đoạn 2024 - 2026 thường gửi yêu cầu hỗ trợ kèm đồng thời nhiều định dạng: đoạn tin nhắn mô tả lỗi, ảnh chụp hóa đơn bán lẻ và ảnh chụp tình trạng vỏ hộp sản phẩm khi nhận hàng. Việc nhân viên phải mở từng tệp đọc thủ công làm kéo dài thời gian phân loại ban đầu (Triage), nhưng nếu chuyển thẳng cả gói tệp lên AI công cộng sẽ vi phạm quy định bảo vệ thông tin cá nhân in trên hóa đơn.

## 3. Tình huống
Bạn là Chuyên viên Thiết kế Quy trình Dịch vụ Số (Digital Service Designer) tại NovaCare Retail. Ban Giám đốc Dịch vụ Khách hàng giao cho bạn nhiệm vụ thiết kế luồng xử lý mới kết hợp sức mạnh đa phương thức của Google Gemini với bước làm sạch dữ liệu cá nhân trước khi phân tích, thử nghiệm trên bộ 7 ca khiếu nại mẫu.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 ca khiếu nại đa phương thức tiếp nhận qua cổng trực tuyến NovaCare Retail (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Ca | Chuoi_Ban_Le | Tap_Dinh_Kem_Khach_Gui | Vi_Tri_Chua_PII_Tren_Tep | Van_De_Khach_Phan_Anh | Huong_Xu_Ly_Nghiep_Vu_Chuan |
| :--- | :--- | :--- | :--- | :--- | :--- |
| MC_01 | NovaTech | Ảnh chụp hộp tai nghe bị móp góc + tin nhắn chat | Nhãn vận đơn dán trên hộp có tên, SĐT, địa chỉ nhà | Sợ ảnh hưởng linh kiện bên trong dù chưa bóc seal | Hướng dẫn đồng kiểm/đổi hộp tại shop gần nhất |
| MC_02 | Bình An | Ảnh chụp vỉ thực phẩm chức năng + hóa đơn nhiệt | Nửa trên hóa đơn in tên khách và SĐT tích điểm | Thắc mắc màu viên nang đậm hơn lô mua tháng trước | Chuyển dược sĩ đối chiếu số lô nhà sản xuất |
| MC_03 | NovaTech | Ảnh chụp màn hình báo lỗi kích hoạt Office + mô tả chữ | Góc phải màn hình hiện địa chỉ email cá nhân của khách | Nhập mã khóa sản phẩm báo đã sử dụng khu vực khác | Chuyển kỹ thuật phần mềm kiểm tra mã kích hoạt |
| MC_04 | Bình An | Ảnh chụp đơn thuốc bệnh viện có dấu đỏ + câu hỏi giá | Toàn bộ họ tên, tuổi, chẩn đoán bệnh, chữ ký bác sĩ | Hỏi tổng chi phí đơn thuốc và có giao tận nhà không | Cấm đưa lên AI công cộng - Dược sĩ tư vấn trực tiếp |
| MC_05 | NovaTech | Tệp PDF thông số màn hình đồ họa + câu hỏi cáp đi kèm | Không chứa PII (tài liệu hãng công bố) | Hỏi trong hộp có sẵn cáp DisplayPort hay chỉ có HDMI | Dùng Gemini tra nhanh mục Phụ kiện trong hộp trên PDF |
| MC_06 | NovaTech | Ảnh chụp biên nhận cọc máy mới + yêu cầu hủy cọc | Họ tên, CCCD, 4 số cuối thẻ ngân hàng trên biên nhận | Đổi ý muốn chuyển cọc sang mua máy tính bảng khác | Nhân viên tra quy chế cọc nội bộ và xác nhận thủ công |
| MC_07 | Bình An | Tờ rơi chương trình tích điểm công khai + tin nhắn hỏi | Không chứa PII | Chưa hiểu cách quy đổi điểm thưởng sang phiếu giảm giá | Dùng Gemini tóm tắt thể lệ dễ hiểu cho khách |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 7 ca khiếu nại để phân tách rõ: nhóm ca xử lý đa phương thức ngay (`MC_05`, `MC_07`), nhóm ca cần che mờ vùng ảnh (Image Redaction/Cropping) và xóa tên trong văn bản trước khi đưa lên Gemini (`MC_01`, `MC_02`, `MC_03`), và nhóm ca nhạy cảm cao phải chặn hoàn toàn khỏi công cụ AI bên ngoài (`MC_04`, `MC_06`).
2. Đề xuất lưu đồ quy trình 4 bước (Tiếp nhận đa kênh -> Sàng lọc & Che vùng PII trên ảnh/văn bản -> Đưa vào Google Gemini tóm tắt vấn đề & gợi ý hướng phản hồi -> Nhân sự chuyên môn duyệt và thực thi trên CRM) bằng sơ đồ khối dạng chữ hoặc danh sách bước tuần tự.
3. Thực hành mô phỏng trên Google Gemini với 1 ca thuộc nhóm an toàn/đã che PII (ví dụ tạo văn bản mô phỏng thông số hộp sản phẩm `MC_05` hoặc thể lệ tích điểm `MC_07` kết hợp câu hỏi khách hàng) để kiểm nghiệm chất lượng tóm tắt và nháp câu trả lời.
4. Thiết lập bộ chỉ số đo lường hiệu quả cải tiến (KPIs) gồm mục tiêu giảm thời gian phân loại ban đầu, tỷ lệ tuân thủ che PII đạt 100% và tỷ lệ chuyển đúng bộ phận chuyên môn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bảng phân tích rủi ro PII trên ảnh/tài liệu và phương án xử lý cho từng ca từ `MC_01` đến `MC_07`.
  - (2) Thiết kế luồng quy trình 4 bước xử lý khiếu nại đa phương thức an toàn tại NovaCare Retail.
  - (3) Minh chứng thực nghiệm trên Google Gemini cho tình huống đã làm sạch thông tin cá nhân.
  - (4) Bộ 3 chỉ số KPIs đo lường hiệu quả vận hành và tuân thủ bảo mật của giải pháp.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 7 ca khiếu nại để phân tách rõ (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Đề xuất lưu đồ quy trình 4 bước (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hành mô phỏng trên Google Gemini với 1 ca thuộc nhóm an toàn/đã che PII (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết lập bộ chỉ số đo lường hiệu quả cải tiến (20% - 2.0 điểm):**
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
