# Bài tập về nhà: Phân tích và gỡ bỏ các yêu cầu mâu thuẫn trong câu lệnh tạo mô tả sản phẩm đồ lót nam Modal tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 1 & Lesson 2: Xử lý yêu cầu mâu thuẫn trong Prompt
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Trên các sàn thương mại điện tử Shopee Mall và TikTok Shop giai đoạn 2024 - 2026, đội ngũ vận hành gian hàng UrbanMate phải tối ưu nội dung mô tả sản phẩm dòng Đồ lót nam sợi gỗ sồi (Modal) sao cho vừa chuẩn quy định kiểm duyệt từ khóa của sàn, vừa truyền tải rõ trải nghiệm thoáng nhẹ cho người mua.

## 3. Tình huống
Bạn là Chuyên viên Nội dung Thương mại Điện tử (E-commerce Content Executive) tại UrbanMate. Một nhân viên mới đã ghép yêu cầu của 3 bộ phận khác nhau vào cùng một câu lệnh dài gửi cho Google Gemini, khiến câu lệnh chứa đầy mệnh đề tự mâu thuẫn nhau và kết quả AI trả về bị rối loạn bố cục. Bạn cần phân tích các cặp xung đột đó và tái cấu trúc lại thành Prompt chuẩn.

## 4. Dữ liệu / Thông tin đầu vào
Bảng bóc tách 7 mệnh đề đang nằm lẫn lộn và mâu thuẫn trong câu lệnh gốc của nhân viên tại UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Menh_De | Trich_Doan_Trong_Cau_Lenh_Loi | Bo_Phan_De_Xuat_Goc | Xung_Dot_Phat_Sinh_Voi_Menh_De_Khac |
| :--- | :--- | :--- | :--- |
| CF_01 | Hãy viết toàn bộ mô tả sản phẩm thật tối giản trong đúng 2 câu ngắn gọn dưới 40 từ | Thiết kế hình ảnh Banner | Mâu thuẫn trực tiếp với yêu cầu độ dài và chi tiết ở `CF_02` và `CF_05` |
| CF_02 | Trình bày chi tiết tối thiểu 500 từ phân tích sâu cấu trúc dệt sợi gỗ sồi Modal, đai lưng và hướng dẫn bảo quản | Phát triển sản phẩm | Xung đột hoàn toàn với giới hạn dưới 40 từ của `CF_01` |
| CF_03 | Dùng giọng văn nghiêm túc, hàn lâm như báo cáo kiểm định dệt may phòng thí nghiệm | Kiểm định chất lượng | Đối chọi trực tiếp với phong cách trẻ trung ở `CF_04` |
| CF_04 | Viết thật hài hước, dùng nhiều tiếng lóng Gen Z bắt xu hướng mạng xã hội | Cộng tác viên TikTok | Đối chọi với `CF_03` và dễ vi phạm chuẩn mực thương hiệu UrbanMate |
| CF_05 | Liệt kê đầy đủ bảng quy đổi 4 size (M, L, XL, 2XL) theo chiều cao và cân nặng nam giới Việt | CSKH Gian hàng | Không thể nhét bảng 4 size vào giới hạn 2 câu của `CF_01` |
| CF_06 | Cam kết mặc vào giảm ngay 5 độ C cơ thể và kháng khuẩn vĩnh viễn trọn đời | Ý tưởng quảng cáo tự phát | Vi phạm chính sách cấm tuyên bố sai sự thật của Shopee/TikTok Shop |
| CF_07 | Chỉ trình bày văn xuôi liền một mạch không xuống dòng, đồng thời phải chia thành 5 gạch đầu dòng rõ ràng | Người gõ câu lệnh ghép nhầm | Mâu thuẫn trực diện về định dạng đầu ra (Output Format) |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chỉ ra chính xác 3 cặp mâu thuẫn logic trực tiếp và 1 mệnh đề vi phạm chính sách quảng cáo sàn TMĐT trong bảng `CF_01..CF_07`, đồng thời giải thích hiện tượng suy giảm chất lượng đầu ra của LLM khi nhận các chỉ dẫn triệt tiêu lẫn nhau.
2. Xác định lại mục tiêu ưu tiên cho trang chi tiết sản phẩm trên Shopee Mall UrbanMate và thiết kế lại 01 câu lệnh RCTCO thống nhất, loại bỏ toàn bộ xung đột (chọn độ dài hợp lý 180 - 220 từ, giọng điệu nam tính - tinh tế - thực tế, thông tin trung thực về vải 92% Modal + 8% Spandex mềm mịn thoáng khí, kèm bảng gợi ý 4 size M - 2XL).
3. Chạy câu lệnh RCTCO đã làm sạch xung đột trên Google Gemini và kiểm tra xem bài mô tả thu được có đồng thời đáp ứng nhu cầu thông tin kỹ thuật, bảng chọn size và an toàn kiểm duyệt sàn TMĐT hay không.
4. Sử dụng tính năng `Edit` trên Google Gemini để thử nghiệm thay đổi riêng thành phần `Output Format` của câu lệnh vừa chuẩn hóa sang định dạng kịch bản giới thiệu ngắn 60 giây trên TikTok Shop, qua đó phân tích cách cấu trúc `RCTCO` giúp tái sử dụng cùng một nền dữ liệu sản phẩm cho hai kênh khác nhau.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 3 cặp xung đột câu lệnh và 1 lỗi vi phạm chính sách sàn kèm giải thích tác động lên quá trình sinh văn bản của LLM.
  - (2) Câu lệnh RCTCO mới đã được chuẩn hóa, nhất quán hoàn toàn từ Role đến Output Format.
  - (3) Nội dung mô tả sản phẩm Đồ lót nam Modal thu được từ Google Gemini kèm đánh giá mức độ tuân thủ.
  - (4) Minh chứng thử nghiệm biến thể `Output Format` bằng nút `Edit` trên Google Gemini và phân tích tính linh hoạt đa kênh của cấu trúc `RCTCO`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chỉ ra chính xác 3 cặp mâu thuẫn logic trực tiếp và 1 mệnh (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xác định lại mục tiêu ưu tiên cho trang chi tiết sản phẩm trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh RCTCO đã làm sạch xung đột trên Google Gemini và kiểm (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Sử dụng tính năng `Edit` trên Google Gemini để thử nghiệm thay đổi riêng (20% - 2.0 điểm):**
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
