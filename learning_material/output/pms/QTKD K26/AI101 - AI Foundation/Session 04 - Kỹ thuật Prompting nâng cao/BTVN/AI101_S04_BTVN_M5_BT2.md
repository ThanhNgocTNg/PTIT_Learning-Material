# Bài tập về nhà: Thiết kế khung đánh giá định lượng và tối ưu lặp cho hệ thống câu lệnh phân loại phản hồi khách hàng tại ElectroHome

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Tổng hợp Session 04: Thiết kế khung đánh giá định lượng và tối ưu lặp Prompt
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Phòng Quản lý Chất lượng Dịch vụ ElectroHome giai đoạn 2024 - 2026 đang vận hành nhiều câu lệnh AI phục vụ phân loại đánh giá sau mua hàng của 5 nhóm ngành hàng (Điện thoại, Laptop, Máy lạnh, Gia dụng, Phụ kiện). Tuy nhiên, khi chính sách bảo hành hoặc mùa vụ thay đổi mà câu lệnh không được đánh giá định kỳ và tối ưu lặp (Iterative Prompt Optimization), tỷ lệ phân loại đúng bị trôi giảm dần.

## 3. Tình huống
Bạn là Trưởng nhóm Đảm bảo Chất lượng Hệ thống AI Nghiệp vụ tại ElectroHome. Từ bảng kết quả kiểm toán hiệu suất hiện tại của 5 câu lệnh đang chạy ở 5 ngành hàng, bạn cần thiết kế Khung Đánh giá Định lượng Đa Tiêu chí và trực tiếp thực hiện chu trình tối ưu lặp 2 vòng cho ngành hàng đang có điểm thấp nhất.

## 4. Dữ liệu / Thông tin đầu vào
Bảng kiểm toán hiệu suất 5 câu lệnh phân loại hiện hành theo ngành hàng tại ElectroMart & ElectroHome (tổng hợp từ `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Prompt_Nganh | Nhom_Nganh_Hang | Ky_Thuat_Dang_Dung | Do_Chinh_Xac_Phan_Loai_Pct | So_Ca_Ao_Giac_Tren_30_Mau | Loi_Dien_Hinh_Ghi_Nhan |
| :--- | :--- | :--- | :--- | :--- | :--- |
| PR_PHONE | Điện thoại iPhone/Samsung | Role-based + Few-shot | 95.7% | 0 | Hoạt động ổn định, phân biệt tốt mốc 30 ngày |
| PR_LAPTOP | Laptop Văn phòng | Prompt Chaining (3 bước) | 89.0% | 1 | Đôi khi nhầm lỗi phần mềm Windows với lỗi phần cứng pin |
| PR_AC | Máy lạnh ElectroHome | Role-based + Few-shot | 96.8% | 0 | Hoạt động tốt, tách đúng lỗi trễ hẹn lắp đặt |
| PR_HOME | Nồi chiên & Gia dụng | Zero-shot cũ chưa nâng cấp | 66.5% | 6 | Ảo giác điều kiện bảo hành rơi vỡ khay nhựa & tự sinh mức đền bù |
| PR_ACC | Phụ kiện Tai nghe/Sạc | Zero-shot ngắn 2 dòng | 68.2% | 4 | Nhầm nhu cầu đổi lên dòng cao hơn với lỗi bảo hành 1 đổi 1 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích dữ liệu bảng kiểm toán: chỉ ra mối tương quan rõ rệt giữa kỹ thuật Prompting đang dùng với `Do_Chinh_Xac_Phan_Loai_Pct` và `So_Ca_Ao_Giac_Tren_30_Mau`, xác định 2 mã câu lệnh đang dưới ngưỡng an toàn cần đại tu ngay lập tức (`PR_HOME` và `PR_ACC`).
2. Thiết kế Khung Đánh giá Định lượng 100 điểm cho mọi câu lệnh nghiệp vụ tại ElectroHome gồm 4 trụ cột có trọng số rõ ràng: Độ chính xác phân luồng (40 điểm), Tỷ lệ không ảo giác chính sách - an toàn (35 điểm), Tính tuân thủ định dạng đầu ra chuẩn (15 điểm) và Tính cô đọng/khả năng bảo trì câu lệnh (10 điểm), kèm quy tắc Điểm liệt = 0 nếu phát sinh ảo giác cam kết tài chính/an toàn điện.
3. Chọn mã yếu nhất `PR_HOME` (Nồi chiên & Gia dụng đang chạy Zero-shot đạt 66,5%), tạo một tập 5 ca kiểm thử nhỏ về gia dụng và thực hiện tối ưu lặp thực tế trên Google Gemini: từ Bản gốc Zero-shot -> Bản nâng cấp V1 (thêm Role + Quy định gia dụng) -> Bản nâng cấp V2 (bổ sung thêm Few-shot 3 ví dụ gia dụng + Ràng buộc kiểm chứng).
4. Thiết lập lịch trình Rà soát & Hiệu chỉnh định kỳ hàng tháng (Monthly Prompt Maintenance Cycle) khi ElectroHome cập nhật chính sách hậu mãi mùa cao điểm.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích tương quan kỹ thuật - hiệu suất từ bảng kiểm toán 5 ngành hàng.
  - (2) Khung Đánh giá Định lượng 100 điểm (4 trụ cột + điều kiện điểm liệt chống ảo giác).
  - (3) Hồ sơ thực nghiệm tối ưu lặp `PR_HOME` qua các phiên bản trên Google Gemini với tập 5 ca gia dụng.
  - (4) Quy trình bảo trì và tái kiểm thử câu lệnh định kỳ hàng tháng tại ElectroHome.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích dữ liệu bảng kiểm toán (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Khung Đánh giá Định lượng 100 điểm cho mọi câu lệnh nghiệp (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chọn mã yếu nhất `PR_HOME` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết lập lịch trình Rà soát & Hiệu chỉnh định kỳ hàng tháng (20% - 2.0 điểm):**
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
