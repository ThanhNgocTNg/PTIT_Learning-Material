# Bài tập về nhà: Kết hợp Role-based và Few-shot Prompting nâng cao độ chính xác phân loại ca bảo hành phức tạp tại ElectroHome

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 1 & Lesson 3: Kết hợp Role-based + Few-shot nâng cao độ chính xác
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Theo thống kê kiểm thử nội bộ tại ElectroMart giai đoạn 2024 - 2026 (`Datasets/electromart_warranty_reviews_cases.csv`), việc kết hợp đồng thời hai kỹ thuật Role-based + Few-shot giúp đưa độ chính xác phân loại các ca bảo hành khó lên mức cao nhất (trên 95% - 97,5%), vượt xa việc chỉ dùng đơn lẻ một kỹ thuật.

## 3. Tình huống
Bạn là `Junior` phụ trách mảng Tổng đài Hỗ trợ Kỹ thuật ElectroHome. Hàng ngày tổng đài gặp nhiều ca biên giới (Edge Cases): khách mô tả triệu chứng nghe rất giống lỗi máy hỏng, nhưng thực chất chỉ là cơ chế vận hành bình thường của thiết bị hiện đại (như mặt hông tủ lạnh ấm lên khi tỏa nhiệt, hay bếp từ quạt vẫn quay 1 phút sau khi tắt bếp). Nếu phân loại nhầm thành lỗi phần cứng và cử kỹ thuật viên chạy 30km xuống nhà khách, chi phí vận hành sẽ đội lên rất lớn.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 3 ví dụ chuẩn và 5 ca thực tế cần phân loại giữa Cơ chế vận hành bình thường vs Lỗi kỹ thuật cần cử thợ tại ElectroHome (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Nhom_Du_Lieu | Ma_Ca | Thiet_Bi | Mo_Ta_Hien_Tuong_Khach_Bao | Phan_Loai_Chuan_Ky_Thuat_DMX |
| :--- | :--- | :--- | :--- | :--- |
| Mẫu chuẩn 1 | SHOT_01 | Tủ lạnh Inverter mới lắp | Hai bên vách hông tủ lạnh sờ tay vào thấy ấm nóng khoảng 40 - 45 độ C dù ngăn đá vẫn đông đá tốt. | `HIEN_TUONG_BINH_THUONG_HUONG_DAN_TU_XA` (Dàn nóng tản nhiệt đặt hai bên vách tủ) |
| Mẫu chuẩn 2 | SHOT_02 | Máy giặt cửa trước | Bấm nút Tạm dừng lúc lồng giặt đang chứa đầy nước nóng 60 độ thì cửa kính vẫn khóa chặt không mở ngay được. | `HIEN_TUONG_BINH_THUONG_HUONG_DAN_TU_XA` (Khóa an toàn chống bỏng/tràn nước) |
| Mẫu chuẩn 3 | SHOT_03 | Máy lạnh Inverter | Bật 18 độ C suốt 2 tiếng mà gió thổi ra chỉ như quạt gió thường, dàn nóng ngoài trời không quay và màn hình nhấp nháy đèn lỗi E4. | `SU_CO_KY_THUAT_DAT_LICH_THO_KIEM_TRA` (Báo mã lỗi hệ thống/cục nóng không chạy) |
| Kiểm thử 1 | CASE_01 | Bếp từ đôi | Tắt nút nguồn bếp xong mà quạt gió dưới đáy bếp vẫn kêu vù vù thêm khoảng 1 - 2 phút rồi mới tự ngắt. | Cần AI phân loại & giải thích |
| Kiểm thử 2 | CASE_02 | Tủ lạnh ngăn đá trên | Tủ chạy phát ra tiếng gõ lạch cạch lớn liên tục ở cánh quạt ngăn đá và ngăn mát hoàn toàn không còn hơi lạnh từ hôm qua. | Cần AI phân loại & giải thích |
| Kiểm thử 3 | CASE_03 | Nồi cơm điện cao tần IH | Khi đang nấu nghe tiếng rè nhẹ của từ trường và van thoát hơi xì hơi nước định kỳ. | Cần AI phân loại & giải thích |
| Kiểm thử 4 | CASE_04 | Máy giặt cửa trên | Màn hình hiện lỗi UE khi vắt vì khách bỏ 1 chiếc chăn bông dày dồn hẳn về một góc lồng giặt. | Cần AI phân loại & giải thích |
| Kiểm thử 5 | CASE_05 | Tivi QLED 55 inch | Đang xem tự nhiên mất hoàn toàn hình ảnh đen thui chỉ còn tiếng nói, rút điện cắm lại vẫn tối đen màn hình. | Cần AI phân loại & giải thích |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích vai trò bổ trợ lẫn nhau khi ghép cặp `Role-based Prompting` (gán vai trò Kỹ sư trưởng Chẩn đoán Từ xa 10 năm kinh nghiệm ngành Điện máy, nắm vững nguyên lý vật lý/an toàn thiết bị) với `Few-shot Prompting` (`SHOT_01..SHOT_03`) cho bài toán lọc cuộc hẹn kỹ thuật ảo.
2. Thiết kế câu lệnh kết hợp Role-based + 3-Shot Prompting yêu cầu Google Gemini xử lý 5 ca `CASE_01..CASE_05` theo định dạng bảng: `Ma_Ca`, `Nhan_Phan_Luong`, `Giai_Thich_Nguyen_Ly_Cho_Khach` và `Huong_Dan_Thao_Tac_Thu_Truoc`.
3. Chạy câu lệnh kết hợp `Role-based + 3-Shot Prompting` trên Google Gemini để kiểm chứng độ chính xác phân luồng cho cả 5 ca (đặc biệt cách xử lý ca biên giới cân bằng lồng giặt), đồng thời đề xuất 01 quy tắc rào chắn an toàn điện bắt buộc chèn cuối mọi hướng dẫn từ xa.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích sức mạnh cộng hưởng của tổ hợp kỹ thuật Role-based + Few-shot Prompting.
  - (2) Toàn văn câu lệnh kết hợp Role-based + 3-Shot Prompting đã nhập trên Google Gemini.
  - (3) Kết quả phân loại 5 ca sự cố từ Google Gemini kèm đánh giá chuyên môn và quy tắc rào chắn an toàn điện cho tổng đài ElectroHome.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích vai trò bổ trợ lẫn nhau khi ghép cặp `Role-based Prompting` (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế câu lệnh kết hợp Role-based + 3-Shot Prompting yêu cầu Google Gemini (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh kết hợp `Role-based + 3-Shot Prompting` trên Google Gemini để kiểm (25% - 2.5 điểm):**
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
