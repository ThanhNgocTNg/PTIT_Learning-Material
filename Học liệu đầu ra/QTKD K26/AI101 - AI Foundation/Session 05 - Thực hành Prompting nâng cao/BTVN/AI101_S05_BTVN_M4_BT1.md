# Bài tập về nhà: Sáng tạo chuỗi Prompt đa góc nhìn chuyển đổi thông điệp NutriPure Organic Farm cho ba phân khúc khách hàng

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Cùng một sản phẩm `Sua Tuoi Green Farm`, nhưng ba nhóm khách hàng chủ lực của NutriPure lại có động cơ mua hàng hoàn toàn khác biệt: `Gen Z Nang dong` quan tâm lối sống xanh bền vững và trải nghiệm mới mẻ; `Gia dinh Tre` đặt tiêu chuẩn an toàn thuần khiết cho con nhỏ lên hàng đầu; trong khi `Nhan vien Van phong` tìm kiếm nguồn năng lượng lành mạnh, vị thanh nhẹ giải tỏa căng thẳng giờ nghỉ chiều.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Chiến lược Truyền thông Đa phân khúc (Integrated Marketing Communications Specialist) tại NutriPure**. Nếu dùng một câu lệnh thông thường yêu cầu AI 'viết 3 bài quảng cáo cho 3 nhóm khách hàng', AI thường chỉ thay đổi vài từ xưng hô bề mặt còn lập luận bên trong giống hệt nhau. Bạn cần thiết kế chuỗi câu lệnh kết hợp kỹ thuật đóng vai đa góc nhìn (Multi-Persona Role-based Chaining) để tạo ra 3 thông điệp khác biệt sâu sắc nhưng vẫn neo chặt trên cùng một nền tảng sự thật sản phẩm.

## 4. Dữ liệu / Thông tin đầu vào
Ma trận dữ liệu đầu vào về Nền tảng sản phẩm cố định và Đặc điểm 3 phân khúc mục tiêu tại NutriPure:

<div class="overflow-x-auto">

| Chieu_Thong_Tin | Noi_Dung_Chi_Tiet_Cung_Cap_Cho_He_Thong_Prompt |
| :--- | :--- |
| Sự thật sản phẩm cốt lõi (Product Truth) | Hệ thống trang trại sinh thái NutriPure Organic Farm: thực hành nông nghiệp tái tạo, đàn bò ăn cỏ hữu cơ tự nhiên không thuốc trừ sâu, công nghệ hút chân không khóa trọn hương vị sữa tươi thanh nhẹ |
| Phân khúc 1 - Gen Z Năng động | Kênh tiếp cận: TikTok Short Video (`NTP_BR_001`, 15 triệu đồng) | Mối quan tâm: Bảo vệ môi trường thực chất, ghét quảng cáo sáo rỗng, thích hình ảnh trẻ trung |
| Phân khúc 2 - Gia đình Trẻ | Kênh tiếp cận: Facebook Storytelling (`NTP_BR_006`, 25 triệu đồng) | Mối quan tâm: Nguồn gốc sữa sạch minh bạch cho con, vị ngon dễ uống mỗi sáng |
| Phân khúc 3 - Nhân viên Văn phòng | Kênh tiếp cận: Email CRM Hội viên (`NTP_BR_011`, 40 triệu đồng) | Mối quan tâm: Giờ nghỉ 15h chiều cần thức uống thanh nhẹ nạp năng lượng thay trà sữa nhiều đường |
| Rào chắn thương hiệu chung | Giọng văn tin cậy, ấm áp, hiện đại; tuyệt đối không tự suy diễn thiếu căn cứ chứng nhận quốc tế ngoài thông tin đã cung cấp |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế chuỗi 4 câu lệnh nâng cao: Bước 1 trích xuất 'Bộ hạt nhân sự thật sản phẩm' (3 trụ cột không đổi); Bước 2 đặt AI lần lượt nhập vai đại diện của 3 phân khúc để phản biện xem thông điệp sữa thông thường đang khiến họ nhàm chán ở điểm nào; Bước 3 chuyển hóa từng góc nhìn thành 3 bản nội dung đúng đặc thù từng kênh (`TikTok`, `Facebook`, `Email CRM`); Bước 4 đối chiếu chéo cả 3 bản để đảm bảo không trùng lặp lối diễn đạt và không vượt rào chắn thương hiệu.
2. Thực thi chuỗi 4 câu lệnh trên Google Gemini và thu thập trọn vẹn kết quả.
3. Đánh giá mức độ cá nhân hóa thực chất giữa 3 sản phẩm đầu ra ở Bước 3 thông qua việc chỉ rõ sự khác biệt về: Câu mở đầu, Luận điểm thuyết phục chính và Lời kêu gọi hành động (CTA).
4. Đóng gói quy trình thành khung mẫu '1 Sản phẩm - N Phân khúc' để các nhãn hàng khác của NutriPure tái sử dụng.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Thiết kế chuỗi 4 câu lệnh Multi-Persona Chaining.
  - (2) 3 bản nội dung đầu ra cho Gen Z, Gia đình trẻ và Dân văn phòng.
  - (3) Phân tích sự khác biệt thực chất ở 3 chiều (Mở đầu, Luận điểm, CTA).
  - (4) Khung mẫu tái sử dụng '1 Sản phẩm - N Phân khúc'.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế chuỗi 4 câu lệnh nâng cao (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thực thi chuỗi 4 câu lệnh trên Google Gemini và thu thập trọn vẹn kết quả (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đánh giá mức độ cá nhân hóa thực chất giữa 3 sản phẩm đầu (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đóng gói quy trình thành khung mẫu '1 Sản phẩm - N Phân khúc' (20% - 2.0 điểm):**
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
