# Bài tập về nhà: Chuẩn hóa bộ Prompt tái sử dụng phân tích hiệu quả chiến dịch theo kênh phân phối tại NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Mỗi cuối tháng, đội ngũ Phân tích Kinh doanh (Commercial Analytics) của NutriPure tại 5 vùng miền đều phải tổng hợp báo cáo đánh giá các đề xuất chiến dịch từ 5 kênh phân phối (`TikTok Short Video`, `Facebook Storytelling`, `Email CRM Hoi vien`, `POSM Sieu thi MT`, `E-commerce Shopee Mall`). Hiện tại mỗi vùng tự viết câu lệnh theo thói quen riêng nên định dạng báo cáo gửi về trụ sở chính không đồng nhất.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Hỗ trợ Kinh doanh Toàn quốc (Sales Operations Specialist) tại trụ sở chính NutriPure**. Giám đốc Kinh doanh yêu cầu bạn thiết kế một **Bộ chuỗi 3 Prompt chuẩn hóa có tham số đầu vào (Reusable Prompt Pack)** để bất kỳ chuyên viên vùng nào cũng chỉ cần thay bảng số liệu của vùng mình vào là thu được báo cáo phân tích cùng một chuẩn mực định dạng và tiêu chí đánh giá.

## 4. Dữ liệu / Thông tin đầu vào
Trích xuất 8 bản ghi dữ liệu chiến dịch đa kênh từ `Datasets/nutripure_product_launch_inputs.csv` làm tập kiểm thử mẫu:

<div class="overflow-x-auto">

| Brief_ID | Product_Line | Target_Segment | Distribution_Channel | Draft_Budget_Mil_VND | Fact_Check_Score_10 | Reusable_Template_Ready | Estimated_Conversion_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| NTP_BR_001 | Sua Tuoi Green Farm | Gen Z Nang dong | TikTok Short Video | 15 | 9.1 | San_Sang_Tai_Su_Dung | 4.85 |
| NTP_BR_002 | Sua Chua Hy Lap Cao Dam | Gia dinh Tre | Facebook Storytelling | 25 | 9.5 | San_Sang_Tai_Su_Dung | 5.20 |
| NTP_BR_003 | Sua Hat Super Nut | Nhan vien Van phong | Email CRM Hoi vien | 40 | 8.7 | San_Sang_Tai_Su_Dung | 6.15 |
| NTP_BR_004 | Sua Bot Dielac Alpha | Nguoi Cao tuoi | POSM Sieu thi MT | 60 | 8.4 | San_Sang_Tai_Su_Dung | 3.10 |
| NTP_BR_005 | Nuoc Trai Cay Vfresh | Tre em Hoc duong | E-commerce Shopee Mall | 85 | 8.1 | Can_Bo_Sung_Rang_Buoc | 2.65 |
| NTP_BR_007 | Sua Chua Hy Lap Cao Dam | Nhan vien Van phong | TikTok Short Video | 40 | 9.3 | San_Sang_Tai_Su_Dung | 5.60 |
| NTP_BR_008 | Sua Hat Super Nut | Nguoi Cao tuoi | Facebook Storytelling | 60 | 8.6 | San_Sang_Tai_Su_Dung | 2.95 |
| NTP_BR_010 | Nuoc Trai Cay Vfresh | Tre em Hoc duong | E-commerce Shopee Mall | 85 | 8.3 | Can_Bo_Sung_Rang_Buoc | 2.70 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế bộ 3 Prompt mẫu tái sử dụng có đặt biến tham số rõ ràng (`[TEN_VUNG]`, `[KY_BAO_CAO]`, `[BANG_DU_LIEU_CSV]`, `[NGUONG_CHUYEN_DOI_TOI_THIEU]`): Prompt 1 tổng hợp ngân sách, điểm `Fact_Check_Score_10` trung bình và lọc ra các chiến dịch có tỷ lệ chuyển đổi dự kiến dưới ngưỡng; Prompt 2 chẩn đoán sự lệch pha giữa cặp `Product_Line - Target_Segment - Distribution_Channel` ở các chiến dịch hiệu suất thấp; Prompt 3 xuất bản tóm tắt điều hành 1 trang cho Giám đốc vùng.
2. Chạy kiểm thử trọn bộ 3 Prompt trên Google Gemini với bảng 8 bản ghi mẫu ở trên (đặt ngưỡng chuyển đổi tối thiểu là `3,50%`).
3. Kiểm tra đối chiếu kết quả tính tổng ngân sách và danh sách chiến dịch dưới ngưỡng chuyển đổi của Google Gemini bằng phép tính độc lập trên Google Sheets, sau đó viết mục 'Hướng dẫn sử dụng nhanh 4 gạch đầu dòng' đi kèm bộ Prompt tái sử dụng cho 5 vùng.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bộ 3 Parameterized Prompts hoàn chỉnh.
  - (2) Kết quả chạy thử nghiệm với 8 bản ghi mẫu.
  - (3) Bảng đối soát số học độc lập đối với kết quả tính tổng ngân sách và lọc chiến dịch dưới ngưỡng của Google Gemini kèm hướng dẫn sử dụng nhanh cho 5 vùng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế bộ 3 Prompt mẫu tái sử dụng có đặt biến tham số rõ ràng (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chạy kiểm thử trọn bộ 3 Prompt trên Google Gemini với bảng 8 bản (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Kiểm tra đối chiếu kết quả tính tổng ngân sách và danh sách chiến (25% - 2.5 điểm):**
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
