# Bài tập về nhà: Phân rã bài toán xử lý sự cố pin laptop tụt nhanh sau cập nhật bằng tư duy Task Decomposition tại ElectroMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 2: Tư duy Task Decomposition (Phân rã bài toán phức tạp)
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Tại quầy Hỗ trợ Kỹ thuật của ElectroMart giai đoạn 2024 - 2026, rất nhiều sinh viên và nhân viên văn phòng mang laptop mới mua đến phản ánh hiện tượng pin tụt nhanh bất thường ngay sau đợt cập nhật Windows lớn (`ELM_CS_002`, `ELM_CS_007`, `ELM_CS_012`). Nếu dồn tất cả yêu cầu 'vừa chẩn đoán kỹ thuật, vừa đối chiếu điều kiện đổi trả theo số ngày mua, vừa viết hướng dẫn tự kiểm tra tại nhà, vừa soạn phiếu hẹn trung tâm bảo hành' vào một câu lệnh khổng lồ duy nhất, AI thường trả lời thiếu bước hoặc lẫn lộn trường hợp máy mua 7 ngày với máy mua 380 ngày.

## 3. Tình huống
Bạn là Chuyên viên Hỗ trợ Kỹ thuật & Quy trình Hậu mãi tại ElectroMart. Trưởng bộ phận yêu cầu bạn áp dụng tư duy Phân rã bài toán (Task Decomposition) để tách bài toán phức hợp trên thành các nhiệm vụ nhỏ độc lập, rõ đầu vào - đầu ra nối tiếp nhau và chạy kiểm nghiệm thực tế trên Google Gemini.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu 2 ca phản ánh pin laptop tụt nhanh và quy trình xử lý chuẩn tại ElectroMart (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Thong_Tin | Hang_Muc | Chi_Tiet_Du_Lieu_Dau_Vao |
| :--- | :--- | :--- |
| TD_01 | Ca khách hàng số 1 (`ELM_CS_002`) | Laptop văn phòng mới mua được 07 ngày; sau khi cập nhật Windows tối qua thì quạt quay mạnh, máy ấm và pin tụt từ 100% xuống 55% sau 1 giờ lướt web |
| TD_02 | Ca khách hàng số 2 (`ELM_CS_007`) | Laptop cùng dòng nhưng đã mua và sử dụng 380 ngày (hơn 1 năm); độ chai pin kiểm tra Battery Report đã giảm còn 68% dung lượng thiết kế |
| TD_03 | Kiến thức kỹ thuật chuẩn | Trong 24 - 48 giờ đầu sau cập nhật Windows lớn, tiến trình lập chỉ mục (Search Indexing) và Windows Update chạy ngầm thường gây hao pin tạm thời; nếu độ chai pin thực tế > 25% sau hơn 1 năm là hao mòn vật lý cell pin |
| TD_04 | Chính sách hậu mãi tương ứng | Máy <= 30 ngày: kỹ thuật viên kiểm tra phần mềm trước, nếu xác định lỗi phần cứng pin từ NSX thì thuộc diện đổi mới tháng đầu; Máy > 365 ngày hết bảo hành pin 12 tháng: tư vấn báo giá thay pin chính hãng có tính phí |
| TD_05 | Lỗi khi gộp 1 Prompt duy nhất | AI thường khuyên cả 2 khách đi đổi máy mới miễn phí hoặc hướng dẫn thao tác can thiệp sâu Registry gây rủi ro mất dữ liệu khách |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Áp dụng tư duy Task Decomposition: vẽ sơ đồ phân rã bài toán xử lý phản ánh pin laptop thành 3 nhiệm vụ con tuần tự (Nhiệm vụ con 1: Chẩn đoán phân biệt nguyên nhân phần mềm chạy ngầm vs chai cell pin vật lý; Nhiệm vụ con 2: Đối chiếu mốc ngày mua `7 ngày` vs `380 ngày` với chính sách hậu mãi để chốt phương án xử lý; Nhiệm vụ con 3: Soạn tin nhắn hướng dẫn riêng cho từng khách với ngôn ngữ thân thiện, dễ làm theo).
2. Thiết kế chuỗi 3 câu lệnh ngắn gọn tương ứng với 3 nhiệm vụ con trên, trong đó kết quả đầu ra của câu lệnh trước được kiểm tra rồi chuyển làm đầu vào cho câu lệnh kế tiếp (Prompt Chaining cơ bản).
3. Thực thi chuỗi 3 bước trên Google Gemini cho cả hai ca `ELM_CS_002` (7 ngày) và `ELM_CS_007` (380 ngày), chứng minh kết quả cuối cùng tách bạch hoàn toàn hướng xử lý của hai ca mà không khuyên thao tác nguy hiểm.
4. Phân tích rủi ro sai lệch hướng xử lý nếu nhân viên gộp toàn bộ cả 3 bước (chẩn đoán kỹ thuật, tra cứu mốc 30 ngày/365 ngày và soạn tin nhắn) vào một câu lệnh `Zero-shot` duy nhất thay vì phân rã thành chuỗi `Prompt Chaining` có kiểm tra trung gian.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Sơ đồ phân rã bài toán (Task Decomposition) thành 3 nhiệm vụ con kèm mô tả Input -> Output của từng bước.
  - (2) Nội dung 3 câu lệnh nối tiếp đã thiết kế.
  - (3) Minh chứng kết quả chạy từng bước trên Google Gemini cho cả hai ca 7 ngày và 380 ngày kèm nhận xét ưu điểm so với gộp 1 câu lệnh khổng lồ.
  - (4) Phân tích đối chứng rủi ro trộn lẫn điều kiện bảo hành giữa câu lệnh gộp đơn bước và chuỗi `Prompt Chaining` 3 nhiệm vụ con.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Áp dụng tư duy Task Decomposition (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế chuỗi 3 câu lệnh ngắn gọn tương ứng với 3 nhiệm vụ con trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực thi chuỗi 3 bước trên Google Gemini cho cả hai ca `ELM_CS_002` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích rủi ro sai lệch hướng xử lý nếu nhân viên gộp toàn (20% - 2.0 điểm):**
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
