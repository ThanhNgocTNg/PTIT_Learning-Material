# Bài tập về nhà: Thiết kế ma trận lựa chọn kỹ thuật Zero-shot, Few-shot, Role-based và Prompt Chaining cho các nghiệp vụ siêu thị tại ElectroMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Tổng hợp Session 04: Thiết kế ma trận lựa chọn kỹ thuật Prompting cấp doanh nghiệp
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Khi đào tạo hàng nghìn quản lý siêu thị và nhân viên văn phòng tại Tập đoàn ElectroMart (ElectroMart) giai đoạn 2024 - 2026, Ban Chuyển đổi Số nhận thấy hai thái cực lãng phí: hoặc nhân viên dùng Zero-shot quá đơn giản cho bài toán chính sách phức tạp gây sai sót, hoặc ngược lại, tốn 20 phút dựng chuỗi Prompt Chaining 4 bước cồng kềnh chỉ để sửa lỗi chính tả một email 5 dòng.

## 3. Tình huống
Bạn là `Junior Business Analyst` phụ trách kiểm thử quy trình. Bạn được giao thiết kế Ma trận Quyết định Lựa chọn Kỹ thuật Prompting (Prompting Technique Decision Matrix) giúp nhân sự toàn tập đoàn nhìn vào đặc điểm bài toán là chọn đúng ngay kỹ thuật vừa đủ - hiệu quả - tiết kiệm thời gian nhất.

## 4. Dữ liệu / Thông tin đầu vào
Bảng danh mục 8 bài toán thực tế đại diện các độ phức tạp khác nhau tại hệ thống siêu thị và văn phòng ElectroMart (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Nghiep_Vu | Ten_Bai_Toan_Thuc_Te_Tai_MWG | Do_Phuc_Tap_Logic | Yeu_Cau_Quy_Chuan_Rieng | Rui_Ro_Ao_Giac |
| :--- | :--- | :--- | :--- | :--- |
| MX_01 | Rà soát lỗi chính tả và rút gọn thông báo lịch cúp điện khu vực siêu thị 80 từ | Đơn bước, ngôn ngữ phổ thông | Không có mã nội bộ đặc thù | Thấp |
| MX_02 | Dịch email chào hàng tiếng Anh của nhà cung cấp ốp lưng sang tiếng Việt nội bộ | Đơn bước, dịch sát nghĩa | Giữ nguyên thuật ngữ thương mại cơ bản | Thấp |
| MX_03 | Giải thích công nghệ màn hình OLED vs Mini-LED dễ hiểu cho khách lớn tuổi mua tivi | Đơn bước nhưng cần chiều sâu sư phạm & thái độ tận tâm | Giọng văn chuyên viên ElectroHome thân thiện | Trung bình |
| MX_04 | Gán mã phân luồng 50 phiếu bảo hành theo bộ 6 nhãn nội bộ riêng của ElectroMart | Đơn bước lặp lại, quy tắc gán nhãn nghiêm ngặt | Hệ mã nội bộ riêng chưa từng có trên mạng | Trung bình - Cao |
| MX_05 | Soạn câu trả lời chuẩn đồng nhất bố cục với 3 mẫu phản hồi xuất sắc nhất tháng trước | Đơn bước, đòi hỏi bắt chước chính xác cấu trúc & nhịp điệu mẫu | Chuẩn văn phong riêng của phòng CSKH ElectroMart | Trung bình |
| MX_06 | Xử lý ca thu cũ đổi mới nhiều điều kiện khấu trừ + tính bù tiền + soạn phiếu tư vấn | Đa bước phụ thuộc nhau, có phép tính và rẽ nhánh điều kiện | Chính sách khấu trừ & trợ giá chặt chẽ | Cao |
| MX_07 | Tổng hợp 30 đánh giá người mua + đối chiếu bảng thông số hãng + viết bài tư vấn phân vai | Đa bước tổng hợp từ nhiều nguồn dữ liệu sang nhiều phần đầu ra | Cấm tráo thông số kỹ thuật giữa 2 máy | Cao |
| MX_08 | Thẩm định hồ sơ khiếu nại bảo hành rơi vỡ nhạy cảm trước khi trả lời chính thức | Đa bước kèm bước tự kiểm toán độc lập chống dẫn dụ | Điều khoản loại trừ pháp lý - bảo hiểm khắt khe | Rất cao |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế Cây quyết định / Ma trận lựa chọn kỹ thuật dựa trên 3 câu hỏi chẩn đoán bài toán: (Câu hỏi 1: Bài toán có nhiều bước phụ thuộc nối tiếp hoặc cần kiểm toán trung gian không? -> Có: dùng Task Decomposition + Prompt Chaining; Câu hỏi 2: Đầu ra có bắt buộc tuân theo hệ mã nội bộ hoặc khuôn mẫu định dạng đặc thù khó tả bằng lời không? -> Có: dùng Few-shot; Câu hỏi 3: Bài toán có cần lăng kính chuyên gia và giọng điệu nghề nghiệp chuyên sâu không? -> Có: dùng Role-based; Nếu cả 3 đều Không -> dùng Zero-shot + RCTCO gọn nhẹ), sau đó ánh xạ chính xác cả 8 mã `MX_01..MX_08`.
2. Chứng minh nguyên lý 'Đúng kỹ thuật cho đúng bài toán' bằng thực nghiệm trên Google Gemini: chọn `MX_01` chứng minh Zero-shot giải quyết gọn trong 15 giây đạt chất lượng tốt (không cần bày vẽ Chaining), và chọn `MX_04` hoặc `MX_05` chứng minh kết hợp Role-based + Few-shot tạo sự khác biệt rõ rệt.
3. Thiết lập Bộ nguyên tắc Kết hợp Kỹ thuật (Hybrid Prompting Guidelines) giải thích khi nào nên ghép `Role-based + Few-shot + Prompt Chaining + Verification` trong một luồng công việc lớn tại ElectroMart.
4. Đề xuất bảng quy tắc Phòng tránh 4 sai lầm thường gặp khi áp dụng kỹ thuật nâng cao (ví dụ: đưa ví dụ mẫu bị sai vào Few-shot làm AI học sai hàng loạt; chia nhỏ quá vụn thành 10 bước Chaining cho việc đơn giản; quên kiểm chứng đầu ra giữa các mắt xích).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Ma trận / Cây quyết định 3 câu hỏi chẩn đoán và bảng ánh xạ kỹ thuật tối ưu cho `MX_01..MX_08`.
  - (2) Minh chứng thực nghiệm trên Google Gemini cho cặp bài toán đối lập độ phức tạp (`MX_01` vs `MX_04`/`MX_05`).
  - (3) Hướng dẫn phối hợp kỹ thuật lai (Hybrid Prompting Guidelines) tại ElectroMart.
  - (4) Bảng cảnh báo 4 sai lầm kỹ thuật nâng cao và cách phòng tránh cho nhân sự toàn tập đoàn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế Cây quyết định / Ma trận lựa chọn kỹ thuật dựa trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chứng minh nguyên lý 'Đúng kỹ thuật cho đúng bài toán' bằng thực nghiệm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết lập Bộ nguyên tắc Kết hợp Kỹ thuật (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đề xuất bảng quy tắc Phòng tránh 4 sai lầm thường gặp khi áp (20% - 2.0 điểm):**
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
