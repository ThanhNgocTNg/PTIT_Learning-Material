# Bài tập về nhà: Thiết kế quy trình Prompt Chaining 4 bước kết hợp cổng kiểm chứng chống ảo giác cho trung tâm bảo hành ElectroMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Tổng hợp Session 04: Thiết kế quy trình Prompt Chaining 4 bước kèm cổng chống ảo giác
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Trung tâm Bảo hành và Chăm sóc Sau bán của ElectroMart (ElectroMart) giai đoạn 2024 - 2026 xử lý hàng nghìn hồ sơ phức tạp mỗi tuần liên quan đến điện thoại, laptop, máy lạnh và gia dụng. Thống kê trên 140 ca kiểm thử (`Datasets/electromart_warranty_reviews_cases.csv`) cho thấy khi áp dụng rời rạc câu lệnh đơn giản, vẫn còn gần 8% số ca phát sinh ảo giác chính sách cần phải chỉnh sửa lại.

## 3. Tình huống
Bạn là `Junior Business Analyst` phối hợp cùng nhóm vận hành. Ban Giám đốc giao bạn thiết kế Quy trình Chuỗi Câu lệnh 4 Bước Chuẩn hóa (4-Stage Warranty Prompt Chain) tích hợp sẵn một mắt xích Kiểm toán chống ảo giác độc lập trước khi xuất phương án cuối cùng gửi siêu thị và khách hàng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đặc tả hiệu suất các kỹ thuật Prompting và kiến trúc 4 bước mục tiêu tại Trung tâm Bảo hành ElectroMart (tổng hợp từ `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Buoc | Ten_Mat_Xich_Trong_Chuoi | Ky_Thuat_Prompt_Ap_Dung | Dau_Vao_Cua_Buoc | Dau_Ra_Bat_Buoc_Cua_Buoc |
| :--- | :--- | :--- | :--- | :--- |
| CH_01 | Bước 1: Bóc tách hồ sơ sự cố (Intake Extraction) | Role-based + Structured Extraction | Mô tả thô của khách + Ngày mua trên hóa đơn (đã ẩn PII) | Hồ sơ chuẩn 5 trường: Nhóm hàng, Số ngày đã mua, Triệu chứng, Dấu hiệu ngoại lực, Yêu cầu của khách |
| CH_02 | Bước 2: Phân luồng chính sách (Policy Routing) | Few-shot (3 - 4 ví dụ chuẩn ElectroMart) | Hồ sơ chuẩn 5 trường từ Bước 1 + Bảng quy tắc hậu mãi gốc | Mã phân luồng chuẩn + Điều khoản áp dụng + Danh mục kiểm tra kỹ thuật cần làm tại quầy |
| CH_03 | Bước 3: Cổng kiểm chứng chống ảo giác (Self-Audit Gate) | Criteria-based Verification Prompt | Đầu ra Bước 2 đối chiếu ngược với Hồ sơ Bước 1 & Bảng quy tắc gốc | Biên bản kiểm tra 4 tiêu chí (`PASS` hoặc `FAIL` kèm chỉ rõ dòng sai mốc 30 ngày / 365 ngày / phí đổi trả) |
| CH_04 | Bước 4: Biên tập phản hồi siêu thị & khách hàng | Role-based + Output Formatting | Chỉ nhận kết quả đã đạt `PASS` từ Bước 3 (kèm xác nhận của nhân viên) | 01 Ghi chú tác nghiệp nội bộ cho thu ngân + 01 Tin nhắn lịch sự gửi khách hàng |
| CH_BENCH | Chỉ số tham chiếu thực nghiệm tại ElectroMart | Zero-shot (độ chính xác ~65,7%, dễ ảo giác) -> Role + Few-shot + Chaining (mục tiêu >= 96%, 0 ảo giác lọt lưới) | Áp dụng trên cả Điện thoại, Laptop, Máy lạnh, Gia dụng, Phụ kiện | Con người phê duyệt cuối cùng trước khi cam kết hoàn tiền/đổi máy |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế chi tiết đặc tả kỹ thuật và toàn văn bộ 04 mẫu câu lệnh (`Prompt_CH_01` đến `Prompt_CH_04`) theo đúng sơ đồ kiến trúc trong bảng, đặc biệt thiết kế thật chặt `Prompt_CH_03` (Cổng kiểm chứng chống ảo giác 4 tiêu chí: khớp số ngày mua, không bịa quyền lợi rơi vỡ miễn phí, không tự sinh số hotline/mức đền bù ngoài bảng, không kết luận thay biên bản đo kiểm phần cứng).
2. Tạo 01 ca kiểm thử phức hợp thực tế (ví dụ: Khách mua Laptop văn phòng được `34 ngày` - tức vừa lố mốc 30 ngày đổi mới đầu tiên 4 ngày, phản ánh bản lề màn hình kêu kẹt và đòi đổi máy mới nguyên seal ngay tại quầy) để chạy thử nghiệm xuyên suốt cả 4 bước `CH_01 -> CH_02 -> CH_03 -> CH_04` trên Google Gemini.
3. Phân tích cách `Bước 3 (Self-Audit Gate)` giúp chặn đứng nguy cơ nhầm lẫn mốc `34 ngày > 30 ngày` và hướng dẫn nhân viên chuyển đúng sang quy trình gửi Trung tâm bảo hành chính hãng kiểm tra bản lề kèm mượn máy/hỗ trợ theo quy định thực tế.
4. Xây dựng quy định Vận hành An toàn cho toàn trung tâm bảo hành ElectroMart: khi nào quy trình chuỗi được phép đi thẳng từ Bước 3 sang Bước 4, và khi nào bắt buộc dừng chuỗi chuyển Trưởng ca con người xử lý ngoại lệ.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Toàn văn thiết kế bộ 04 mẫu câu lệnh nối tiếp `Prompt_CH_01..Prompt_CH_04`.
  - (2) Hồ sơ ca kiểm thử phức hợp (Laptop 34 ngày) và minh chứng kết quả chạy đủ 4 bước trên Google Gemini.
  - (3) Phân tích vai trò chốt chặn của Bước 3 (Self-Audit Gate) trong việc phát hiện bẫy sát nút mốc 30 ngày.
  - (4) Quy định điểm dừng chuyển cấp con người (Escalation Protocol) cho Trung tâm Bảo hành ElectroMart.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế chi tiết đặc tả kỹ thuật và toàn văn bộ 04 mẫu câu lệnh (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Tạo 01 ca kiểm thử phức hợp thực tế (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Phân tích cách `Bước 3 (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Xây dựng quy định Vận hành An toàn cho toàn trung tâm bảo hành ElectroMart (20% - 2.0 điểm):**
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
