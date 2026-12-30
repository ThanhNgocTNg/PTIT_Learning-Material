# Bài tập về nhà: Áp dụng Role-based Prompting thiết lập vai trò chuyên viên tư vấn kỹ thuật máy lạnh tiết kiệm điện tại ElectroHome

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 1: Role-based Prompting (Kỹ thuật thiết lập vai trò)
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Vào mùa nắng nóng giai đoạn 2024 - 2026, khách hàng gia đình đến hệ thống ElectroHome (thuộc ElectroMart) thường bối rối giữa hàng loạt khái niệm công suất BTU/HP, công nghệ Inverter và diện tích phòng ngủ thực tế. Kỹ thuật Role-based Prompting giúp định hình chiều sâu chuyên môn, cách giải thích đời thường và thái độ tư vấn có trách nhiệm của nhân viên kỹ thuật ElectroHome.

## 3. Tình huống
Bạn là Nhân viên Tư vấn Ngành hàng Điện lạnh tại ElectroHome. Một khách hàng nhắn hỏi muốn lắp máy lạnh 1 HP (9.000 BTU) giá rẻ nhất cho phòng khách rộng 28m2 có cửa kính hướng Tây để tiết kiệm tiền mua máy. Bạn cần thiết lập Role-based Prompting trên Google Gemini để soạn lời tư vấn chuyên môn thuyết phục khách tránh chọn thiếu công suất gây hao điện và giảm tuổi thọ máy nén.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số quy chuẩn chọn công suất máy lạnh theo diện tích và điều kiện nhiệt tại ElectroHome (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Quy_Chuan | Dien_Tich_Phong | Cong_Suat_Khuyen_Nghi_Chuan | Luu_Y_Dieu_Kien_Cong_Them_Tai_Nhiet |
| :--- | :--- | :--- | :--- |
| AC_01 | Dưới 15 m2 (trần cao ~3m) | 1 HP (~ 9.000 BTU) | Phù hợp phòng ngủ kín, ít nắng chiếu trực tiếp |
| AC_02 | Từ 15 m2 đến 20 m2 | 1.5 HP (~ 12.000 BTU) | Nếu phòng có cửa kính lớn hướng Tây nên cân nhắc nhích dư tải nhẹ |
| AC_03 | Từ 20 m2 đến 30 m2 | 2 HP (~ 18.000 BTU) | Phòng khách thông bếp hoặc hướng Tây nắng gắt cần ưu tiên dòng 2 HP Inverter |
| AC_04 | Từ 30 m2 đến 40 m2 | 2.5 HP (~ 24.000 BTU) | Dành cho không gian sinh hoạt lớn hoặc văn phòng nhiều người |
| AC_05 | Hệ quả lắp thiếu công suất | Lắp máy 1 HP cho phòng 28m2 hướng Tây | Máy nén phải chạy tối đa 100% tải liên tục không nghỉ -> phòng không đủ mát, tốn điện hơn và nhanh hỏng lốc máy |
| AC_06 | Chính sách hỗ trợ ElectroHome | Trả góp 0% lãi suất theo chương trình hiện hành & khảo sát vị trí ống đồng trước khi lắp | không tự suy diễn thiếu căn cứ về số tiền miễn phí vật tư ống đồng nếu chưa kiểm tra chương trình tháng |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích sự khác biệt giữa việc gán một vai trò sơ sài (`Bạn là người bán hàng`) với việc thiết lập một Hồ sơ vai trò chuyên sâu (Deep Persona / Role-based Prompting: `Chuyên viên Tư vấn Kỹ thuật Điện lạnh 8 năm kinh nghiệm tại ElectroHome, luôn đặt hiệu quả tiết kiệm điện lâu dài và độ bền thiết bị của gia đình khách lên trên việc chốt đơn nhanh bằng mọi giá`).
2. Viết câu lệnh Role-based Prompting hoàn chỉnh tích hợp bảng quy chuẩn `AC_01..AC_06` để giải thích cho khách hiểu vì sao phòng 28m2 hướng Tây không nên lắp máy 1 HP và đề xuất phương án đúng chuẩn 2 HP Inverter.
3. Chạy thử trên Google Gemini cả phiên bản không gán vai trò lẫn phiên bản Role-based chuyên sâu, sau đó đối chiếu cách dùng ví dụ minh họa đời thường và độ tin cậy kỹ thuật giữa hai kết quả.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích tác động của việc thiết lập vai trò chuyên sâu (Role-based Prompting) tới góc nhìn và giọng văn của LLM.
  - (2) Toàn văn câu lệnh Role-based Prompting tư vấn công suất máy lạnh tại ElectroHome.
  - (3) Minh chứng hai kết quả đối chiếu từ Google Gemini kèm đánh giá tính thuyết phục kỹ thuật.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích sự khác biệt giữa việc gán một vai trò sơ sài (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Viết câu lệnh Role-based Prompting hoàn chỉnh tích hợp bảng quy chuẩn `AC_01..AC_06` để (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy thử trên Google Gemini cả phiên bản không gán vai trò lẫn phiên (25% - 2.5 điểm):**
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
