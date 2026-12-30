# Bài tập về nhà: Phân biệt và lựa chọn kỹ thuật Zero-shot với Few-shot khi phân loại yêu cầu bảo hành điện thoại tại ElectroMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 1: Các kỹ thuật Prompting (Zero-shot vs Few-shot)
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Hệ thống ElectroMobile và ElectroHome (ElectroMart) giai đoạn 2024 - 2026 tiếp nhận hàng nghìn yêu cầu kiểm tra đổi trả - bảo hành mỗi ngày. Dữ liệu nội bộ cho thấy khi phân loại các ca bảo hành có quy tắc riêng của ElectroMart bằng kỹ thuật Zero-shot (không kèm ví dụ mẫu), độ chính xác chỉ đạt khoảng 62% - 69%, trong khi bổ sung Few-shot (kèm 3 ví dụ mẫu chuẩn) nâng độ chính xác lên trên 89% - 96%.

## 3. Tình huống
Bạn là `QA Intern` phụ trách mảng Nghiệp vụ Hậu mãi tại ElectroMart. Trưởng nhóm giao cho bạn 7 yêu cầu khách hàng gửi qua website để bạn phân biệt rõ tác vụ nào chỉ cần dùng Zero-shot cho nhanh, tác vụ nào bắt buộc phải dùng Few-shot kèm ví dụ mẫu theo quy định nội bộ ElectroMart, sau đó thực hành kiểm chứng trên Google Gemini.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 tác vụ và tình huống bảo hành mẫu tại ElectroMart (tham chiếu trực tiếp `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Ca | Nhom_San_Pham | Mo_Ta_Tinh_Huong_Khach_Gui | So_Ngay_Da_Mua | Ma_Phan_Luong_Noi_Bo_ELM_Mong_Muon |
| :--- | :--- | :--- | :--- | :--- |
| MW_Z01 | Điện thoại iPhone | Dịch giúp câu thông báo lỗi tiếng Anh trên màn hình sang tiếng Việt dễ hiểu | 10 | Tác vụ ngôn ngữ phổ thông (không cần mã nội bộ) |
| MW_Z02 | Laptop văn phòng | Rút gọn đoạn mô tả triệu chứng quạt kêu to dài 200 từ thành 2 gạch đầu dòng | 25 | Tác vụ tóm tắt phổ thông (không cần mã nội bộ) |
| MW_F01 | Điện thoại Samsung | Màn hình tự nhiên xuất hiện 1 sọc xanh dọc, máy không rơi móp | 18 | `LUONG_A1_DOI_MOI_30_NGAY` (Lỗi NSX <= 30 ngày) |
| MW_F02 | Điện thoại iPhone | Khách làm trượt tay rơi xuống nền gạch bị nứt mặt kính lưng, chưa mua gói rơi vỡ | 12 | `LUONG_C2_SUA_DICH_VU_TINH_PHI` (Lỗi người dùng) |
| MW_F03 | Tai nghe không dây | Nghe 1 bên tai trái bị nhỏ tiếng hẳn dù đã vệ sinh lưới loa | 45 | `LUONG_B1_GUI_HANG_BAO_HANH` (Lỗi NSX > 30 ngày) |
| MW_F04 | Điện thoại Xiaomi | Máy hoàn toàn bình thường nhưng khách muốn bù tiền lên đời dòng dung lượng cao hơn | 20 | `LUONG_D1_THU_CU_DOI_MOI` (Nhu cầu đổi dòng máy) |
| MW_F05 | Laptop văn phòng | Cập nhật phần mềm xong pin tụt nhanh từ 100% còn 40% sau 1 giờ gõ văn bản | 7 | `LUONG_A2_KIEM_TRA_KY_THUAT_30_NGAY` (Cần đo kiểm lỗi NSX) |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Giải thích sự khác biệt cốt lõi giữa Zero-shot Prompting và Few-shot Prompting, từ đó phân loại vì sao `MW_Z01`, `MW_Z02` dùng Zero-shot là tối ưu nhưng nhóm `MW_F01..MW_F05` bắt buộc phải dùng Few-shot nếu muốn AI xuất đúng hệ mã phân luồng riêng của ElectroMart (`LUONG_A1...`, `LUONG_B1...`, `LUONG_C2...`, `LUONG_D1...`).
2. Sử dụng 3 dòng `MW_F01`, `MW_F02`, `MW_F03` làm 3 ví dụ mẫu (3-shot examples) trong câu lệnh Few-shot Prompting, sau đó đưa 2 ca kiểm thử mới tương tự `MW_F04`, `MW_F05` (cùng 1 ca mới tự đặt: điện thoại mua 65 ngày bị liệt phím nguồn không trầy xước) vào Google Gemini để AI tự gán mã phân luồng.
3. So sánh kết quả gán mã của Google Gemini khi dùng Few-shot so với khi dùng Zero-shot (không cho 3 ví dụ mẫu) để chứng minh vai trò định hình quy luật nghiệp vụ của các ví dụ đầu vào.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích tiêu chí lựa chọn giữa Zero-shot và Few-shot gắn với 7 trường hợp `MW_Z01..MW_F05`.
  - (2) Toàn văn câu lệnh Few-shot Prompting (gồm 3 ví dụ mẫu chuẩn và 3 ca cần phân loại) đã chạy trên Google Gemini.
  - (3) Kết quả đối chiếu giữa lần chạy Zero-shot và lần chạy Few-shot trên Google Gemini.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Giải thích sự khác biệt cốt lõi giữa Zero-shot Prompting và Few-shot Prompting (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Sử dụng 3 dòng `MW_F01`, `MW_F02`, `MW_F03` làm 3 ví dụ mẫu (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — So sánh kết quả gán mã của Google Gemini khi dùng Few-shot so với (25% - 2.5 điểm):**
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
