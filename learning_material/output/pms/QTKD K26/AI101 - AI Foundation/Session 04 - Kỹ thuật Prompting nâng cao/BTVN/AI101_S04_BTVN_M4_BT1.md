# Bài tập về nhà: Thiết kế chuỗi Prompt nối tiếp tổng hợp đánh giá người dùng và biên tập bảng so sánh thông số điện thoại tại ElectroMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Chuỗi Prompt nối tiếp và kiểm chứng thông số sản phẩm
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Trên trang thương mại điện tử `thegioididong.com` giai đoạn 2024 - 2026, chuyên mục Tư vấn chọn mua thu hút lượng truy cập lớn nhờ kết hợp hai nguồn thông tin: bảng so sánh thông số phần cứng chính xác và phần đúc kết ưu - nhược điểm thực tế từ bình luận của những người mua đã xác thực (Đã mua tại TGDD).

## 3. Tình huống
Bạn là Chuyên viên Nội dung Tư vấn Công nghệ tại ElectroMart. Bạn cần thực hiện bài viết so sánh hai mẫu điện thoại tầm trung giả định (`Model Alpha 5G` và `Model Beta 5G` cùng tầm giá 9,99 triệu VND) dành cho khách hàng là tài xế công nghệ và sinh viên. Bạn phải phân rã công việc và thiết kế chuỗi Prompt Chaining 3 bước trên Google Gemini kết hợp cơ chế chống trộn lẫn thông số giữa hai máy.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số kỹ thuật chuẩn và trích lục nhận xét người mua thực tế của 2 mẫu máy tại ElectroMart (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Hang_Muc | Model_Alpha_5G_Gia_9_990_000_VND | Model_Beta_5G_Gia_9_990_000_VND |
| :--- | :--- | :--- |
| Màn hình & Độ sáng | AMOLED 6.67 inch, 120Hz, độ sáng tối đa `2.100 nits` nhìn rõ ngoài nắng gắt | OLED 6.6 inch, 120Hz, độ sáng tối đa `1.200 nits`, màu sắc rực rỡ xem phim |
| Pin & Công suất sạc | Pin lớn `6.000 mAh`, sạc nhanh `45W` (đầy trong ~68 phút) | Pin `5.000 mAh`, sạc siêu tốc `80W` (đầy trong ~36 phút) |
| Kháng nước & Độ bền | Chuẩn kháng nước bụi `IP67`, kính cường lực thế hệ mới | Chuẩn kháng tia nước nhẹ `IP54`, mặt lưng kính mờ thời trang mỏng 7.5mm |
| Camera chính | Camera `50MP` chống rung quang học OIS cơ bản, chụp tài liệu nét | Camera `50MP` cảm biến chân dung chuyên dụng + ống kính góc rộng `8MP` chụp đêm đẹp |
| Nhận xét người mua 1 | 'Mình chạy xe ngoài đường cả ngày từ 7h sáng đến 8h tối về vẫn còn 25% pin, nắng 12h trưa nhìn bản đồ rất rõ, hơi đầm tay một chút.' | 'Máy mỏng nhẹ cầm chụp ảnh đi chơi cực thích, lúc vội cắm sạc 15 phút là đủ dùng buổi tối, nhưng ra nắng gắt nhìn màn hình hơi tối hơn máy cũ.' |
| Nhận xét người mua 2 | 'Đi mưa phùn gắn giá đỡ xe yên tâm hẳn nhờ IP67, chỉ tiếc sạc 45W không nhanh bằng mấy dòng 80W.' | 'Chụp chân dung xóa phông rất nịnh mắt, loa kép hay, nhưng ai chơi game cường độ cao hay bật 5G liên tục cả ngày thì tầm chiều muộn phải cắm sạc.' |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân rã bài toán biên tập nội dung tư vấn thành 3 bước tuần tự (Task Decomposition): Bước 1 (Trích xuất & Đối조 đặc trưng trải nghiệm thực tế từ các nhận xét người mua cho từng máy), Bước 2 (Kết hợp bảng thông số gốc với kết quả Bước 1 để lập Bảng ma trận đối chiếu 5 tiêu chí và phân tích sự đánh đổi Pin `6.000mAh/45W/2.100 nits/IP67` vs Thiết kế mỏng `5.000mAh/80W/Camera chân dung`), và Bước 3 (Viết đoạn chốt tư vấn chọn mua phân vai rõ cho 2 chân dung: Tài xế công nghệ/Shipper ngoài trời vs Sinh viên thích quay chụp mỏng nhẹ).
2. Thiết kế trọn bộ chuỗi 3 câu lệnh Prompt Chaining có cài đặt quy tắc khóa thông số theo mã máy (ngăn chặn lỗi thường gặp của LLM là gán nhầm sạc `80W` của Beta sang cho pin `6.000 mAh` của Alpha).
3. Chạy tuần tự 3 câu lệnh trên Google Gemini và thu thập sản phẩm hoàn chỉnh ở từng mắt xích.
4. Thực hiện bước Kiểm định chéo thông số (Cross-Spec Audit): rà từng con số (`2.100 nits`, `1.200 nits`, `6.000 mAh`, `5.000 mAh`, `45W`, `80W`, `IP67`, `IP54`, `9.990.000 VND`) trên bài viết cuối cùng đối chiếu ngược với bảng đầu vào.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Sơ đồ phân rã 3 bước và bộ 3 câu lệnh Prompt Chaining có ràng buộc chống gán chéo thông số.
  - (2) Minh chứng kết quả chạy nối tiếp cả 3 bước trên Google Gemini.
  - (3) Bài tư vấn hoàn chỉnh gồm bảng đối chiếu và lời khuyên phân tách rõ cho Tài xế công nghệ vs Sinh viên.
  - (4) Biên bản Cross-Spec Audit xác nhận 100% con số kỹ thuật không bị tráo đổi giữa `Model Alpha 5G` và `Model Beta 5G`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân rã bài toán biên tập nội dung tư vấn thành 3 bước tuần tự (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế trọn bộ chuỗi 3 câu lệnh Prompt Chaining có cài đặt quy (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy tuần tự 3 câu lệnh trên Google Gemini và thu thập sản phẩm (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực hiện bước Kiểm định chéo thông số (20% - 2.0 điểm):**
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
