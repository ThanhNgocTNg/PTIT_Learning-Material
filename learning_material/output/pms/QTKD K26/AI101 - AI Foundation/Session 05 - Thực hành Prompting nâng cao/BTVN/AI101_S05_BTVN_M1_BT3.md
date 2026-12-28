# Bài tập về nhà: Kiểm thử và loại bỏ chi tiết thiếu căn cứ trong bản nháp email hội viên Dielac Alpha tại NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Hệ thống chăm sóc khách hàng hội viên của NutriPure định kỳ gửi bản tin email giới thiệu kiến thức dinh dưỡng và ưu đãi dòng sữa bột trẻ em `Sua Bot Dielac Alpha` tới các phụ huynh. Vì đây là ngành hàng dinh dưỡng trẻ nhỏ chịu sự giám sát chặt chẽ về quảng cáo và công bố chất lượng, mọi con số trong email bắt buộc phải khớp tuyệt đối với phiếu thông tin sản phẩm được duyệt.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Kiểm soát Nội dung Số (Digital Content QC Associate) tại phòng CRM NutriPure**. Một nhân viên tập sự vừa dùng câu lệnh sơ sài trên AI để tạo bản nháp email giới thiệu chương trình ưu đãi tháng mới cho dòng `Sua Bot Dielac Alpha`. Trước khi đưa vào bước tối ưu tiêu đề mở thư, bạn cần rà soát bản nháp đối chiếu với bảng thông số gốc để phát hiện các chi tiết ảo giác thông tin (Hallucination) và viết lại câu lệnh chỉnh sửa.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu Thông số chuẩn đã duyệt của NutriPure và Bản nháp email do AI sinh ra (tham chiếu dòng sản phẩm trong `Datasets/nutripure_product_launch_inputs.csv`):

<div class="overflow-x-auto">

| Hang_Muc | Thong_Tin_Goc_Da_Duyet | Noi_Dung_Trong_Ban_Nhap_AI |
| :--- | :--- | :--- |
| Tên sản phẩm | Sữa bột NutriPure Dielac Alpha Gold lon 850g | Sữa bột NutriPure Dielac Alpha Gold lon 900g mẫu mới |
| Đối tượng sử dụng | Trẻ em từ 2 đến 6 tuổi | Dành cho mọi trẻ sơ sinh từ 0 tháng tuổi đến 10 tuổi |
| Thành phần nổi bật | Bổ sung sữa non Colostrum 24h, DHA, Lutein và chất xơ hòa tan FOS | Bổ sung sữa non Colostrum 24h, DHA và cam kết giúp trẻ tăng 5cm chiều cao sau 1 tháng |
| Ưu đãi hội viên CRM | Giảm 8% khi mua từ 2 lon trên website Giấc Mơ Sữa Việt từ 10/05 đến 20/05 | Giảm ngay 25% cho mọi đơn hàng kèm tặng xe đạp trẻ em trên toàn quốc |
| Kênh tư vấn hỗ trợ | Tổng đài Chăm sóc Khách hàng 1900 636979 (giờ hành chính) | Tổng đài tư vấn bác sĩ nhi khoa trực tuyến 24/7 qua số 1800 9999 |
| Ngân sách chiến dịch | 40 triệu đồng (`NTP_BR_014` - kênh Email CRM Hội viên) | Chiến dịch tài trợ miễn phí 10.000 lon sữa dùng thử tận nhà |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Rà soát từng dòng trong bảng đối chiếu, lập danh sách chỉ rõ toàn bộ **6 lỗi sai lệch / ảo giác thông tin** mà AI đã tự suy diễn trong bản nháp và phân loại mức độ nghiêm trọng của từng lỗi (Pháp lý y tế/độ tuổi, Tài chính khuyến mãi, Thông số kỹ thuật).
2. Soạn thảo một câu lệnh hiệu chỉnh (Refinement Prompt) chuẩn 5 thành phần giao cho Google Gemini viết lại bản email 180 - 220 từ chỉ sử dụng duy nhất cột `Thong_Tin_Goc_Da_Duyet`, tuyệt đối không thêm bất kỳ cam kết tăng chiều cao hay quà tặng ngoài danh mục.
3. Thiết lập 3 câu hỏi kiểm tra nhanh (Checklist 3 điểm) để nhân sự CRM NutriPure áp dụng bắt buộc sau bước soạn thảo email bằng AI.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Danh mục phân tích 6 lỗi ảo giác thông tin và rủi ro đi kèm.
  - (2) Câu lệnh hiệu chỉnh chuẩn và bản email sạch sau khi chạy trên Google Gemini.
  - (3) Checklist 3 điểm kiểm duyệt nhanh.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Rà soát từng dòng trong bảng đối chiếu (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo một câu lệnh hiệu chỉnh (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết lập 3 câu hỏi kiểm tra nhanh (25% - 2.5 điểm):**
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
