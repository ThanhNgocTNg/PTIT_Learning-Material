# Bài tập về nhà: Thiết kế Few-shot Prompting với 3 ví dụ mẫu để chuẩn hóa phân loại khiếu nại lắp đặt trễ hẹn tại ElectroHome

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 1: Thiết kế Few-shot Prompting chuẩn hóa phân loại nghiệp vụ
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Đội ngũ giao lắp máy lạnh, máy giặt và tivi của ElectroHome giai đoạn 2024 - 2026 cam kết khung giờ lắp đặt cụ thể với khách hàng. Khi phát sinh trễ hẹn, bộ phận điều phối hậu mãi phải phân loại chính xác nguyên nhân và mức đền bù phiếu mua hàng theo quy chế nội bộ, điều mà câu lệnh không ví dụ (Zero-shot) thường xuyên gán nhầm.

## 3. Tình huống
Bạn là Chuyên viên Điều phối Giao lắp tại ElectroHome. Từ bộ quy chế xử lý trễ hẹn và 3 ca mẫu lịch sử đã được Giám đốc Hậu mãi phê duyệt chuẩn, bạn cần xây dựng một câu lệnh Few-shot Prompting có cấu trúc mẫu đồng nhất để Google Gemini phân loại chính xác 4 ca khiếu nại mới phát sinh trong ngày.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 3 ví dụ mẫu chuẩn (Shots 1 - 3) và 4 ca mới cần phân loại (Test 1 - 4) tại ElectroHome (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Vai_Tro_Dong | Ma_Ho_So | Noi_Dung_Su_Viec_Ghi_Nhan | Nhan_Nguyen_Nhan_Chuan | Quyet_Dinh_Voucher_Den_Bu_Chuan |
| :--- | :--- | :--- | :--- | :--- |
| Ví dụ mẫu 1 (Shot 1) | EX_DMX_01 | Hẹn lắp máy lạnh 09:00 - 11:00, xe kỹ thuật kẹt ca trước đến 13:30 mới tới mà không gọi báo trước cho khách. | `LOI_DIEU_PHOI_NOI_BO` | `CAP_VOUCHER_100K` (Trễ > 2 giờ do lỗi chủ quan) |
| Ví dụ mẫu 2 (Shot 2) | EX_DMX_02 | Hẹn giao tivi 15:00, nhân viên tới đúng 14:50 gọi 5 cuộc khách họp không nghe máy nên phải dời sang sáng hôm sau. | `KHACH_DOI_LICH_KHONG_LIEN_LAC_DUOC` | `KHONG_CAP_VOUCHER` (Hẹn lại miễn phí theo giờ khách chọn) |
| Ví dụ mẫu 3 (Shot 3) | EX_DMX_03 | Hẹn lắp máy nước nóng 10:00, tới nơi ban quản lý chung cư chưa cấp giấy phép khoan tường ngày cuối tuần nên phải tạm hoãn. | `VUONG_QUY_DINH_TOA_NHA_NGOAI_CANH` | `KHONG_CAP_VOUCHER` (Hỗ trợ dời lịch ngay khi có giấy phép) |
| Ca kiểm thử 1 | TEST_01 | Hẹn giao máy giặt 14:00 - 16:00, kho xuất nhầm mã màu nên xe phải quay về kho lấy lại, 19:15 tối mới giao tới nhà khách. | Cần AI phân loại qua Few-shot | Cần AI xác định theo mẫu |
| Ca kiểm thử 2 | TEST_02 | Hẹn lắp máy lọc nước 08:30, kỹ thuật tới lúc 08:25 nhưng khách nhắn đang đi công việc đột xuất nhờ chuyển sang 16:00 chiều. | Cần AI phân loại qua Few-shot | Cần AI xác định theo mẫu |
| Ca kiểm thử 3 | TEST_03 | Hẹn lắp máy lạnh 13:00, khu phố khách ở bị điện lực cắt điện bảo trì trạm biến áp đến 17:30 không thử máy được. | Cần AI phân loại qua Few-shot | Cần AI xác định theo mẫu |
| Ca kiểm thử 4 | TEST_04 | Hẹn giao tủ lạnh 09:00 - 11:00, tổ điều phối quên gán đơn trên app cho tài xế nên 14:30 khách gọi tổng đài mới phát hiện chưa xuất kho. | Cần AI phân loại qua Few-shot | Cần AI xác định theo mẫu |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích vì sao bộ 3 ví dụ mẫu (`Shot 1`, `Shot 2`, `Shot 3`) trong bảng lại tạo thành một tập mẫu Few-shot tốt (bao phủ đủ 3 nhánh logic loại trừ lẫn nhau: lỗi chủ quan nội bộ trễ > 2 giờ, lý do từ phía khách hàng và lý do khách quan từ bên thứ ba/hạ tầng).
2. Thiết kế câu lệnh Role-based kết hợp 3-Shot Prompting hoàn chỉnh trên Google Gemini (trình bày đồng nhất định dạng `Input: ... -> Output: Nhãn nguyên nhân | Mức hỗ trợ | Lý do ngắn 1 câu` ở cả 3 ví dụ mẫu) để phân loại 4 ca `TEST_01..TEST_04`.
3. Kiểm tra kết quả đầu ra từ Google Gemini trên cả 4 ca kiểm thử và chỉ ra rủi ro nếu người thiết kế Few-shot chọn cả 3 ví dụ mẫu đều thuộc cùng một nhãn `CAP_VOUCHER_100K` (thiên kiến mẫu - Majority Label Bias).
4. So sánh ưu điểm, hạn chế và chi phí thời gian chuẩn bị câu lệnh giữa kỹ thuật `Zero-shot` có mô tả quy tắc dài với kỹ thuật `Few-shot` (3 ví dụ mẫu cân bằng) khi triển khai phân loại khiếu nại lắp đặt cho nhân viên điều phối mới tại ElectroHome.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích tiêu chuẩn chọn tập ví dụ mẫu cân bằng, đại diện trong kỹ thuật Few-shot Prompting.
  - (2) Toàn văn câu lệnh Role-based + 3-Shot Prompting đã nhập trên Google Gemini.
  - (3) Kết quả phân loại 4 ca `TEST_01..TEST_04` từ Google Gemini kèm phân tích rủi ro thiên kiến nhãn mẫu.
  - (4) Bảng đối sánh hiệu năng - chi phí thiết kế giữa `Zero-shot` mô tả quy tắc và `Few-shot` 3 ví dụ mẫu trong nghiệp vụ phân loại khiếu nại.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích vì sao bộ 3 ví dụ mẫu (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế câu lệnh Role-based kết hợp 3-Shot Prompting hoàn chỉnh trên Google Gemini (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Kiểm tra kết quả đầu ra từ Google Gemini trên cả 4 ca kiểm (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — So sánh ưu điểm, hạn chế và chi phí thời gian chuẩn bị câu (20% - 2.0 điểm):**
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
