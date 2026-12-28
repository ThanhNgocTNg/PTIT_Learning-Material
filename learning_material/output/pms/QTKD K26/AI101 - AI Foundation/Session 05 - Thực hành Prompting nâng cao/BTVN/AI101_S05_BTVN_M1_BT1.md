# Bài tập về nhà: Phân rã bài toán truyền thông ra mắt sữa tươi NutriPure Organic Farm thành bốn tác vụ tuần tự

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Giai đoạn 2024 - 2026, Công ty Dinh dưỡng giả định NutriPure đẩy mạnh dòng sữa tươi sinh thái NutriPure Organic Farm hướng tới nhóm gia đình trẻ và nhân viên văn phòng tại các đô thị lớn. Đội ngũ Marketing Thương hiệu thường phải xử lý các đề bài truyền thông đa kênh trong thời gian ngắn nhưng nếu gộp toàn bộ yêu cầu vào một câu lệnh duy nhất trên Google Gemini thì nội dung sinh ra bị chung chung và bỏ sót điểm nhấn dinh dưỡng.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Marketing Thương hiệu (Brand Marketing Intern) tại NutriPure**. Quản lý nhãn hàng giao bạn chuẩn bị nội dung truyền thông tuần đầu cho dòng `Sua Tuoi Green Farm` từ bảng tóm tắt dữ liệu chiến dịch. Thay vì nhập một câu lệnh dài yêu cầu AI làm mọi thứ cùng lúc, bạn cần áp dụng tư duy phân rã bài toán (Task Decomposition) để tách công việc thành 4 bước nhỏ có đầu vào và đầu ra rõ ràng.

## 4. Dữ liệu / Thông tin đầu vào
Trích xuất 7 bản ghi kế hoạch chiến dịch từ tệp `Datasets/nutripure_product_launch_inputs.csv` phục vụ phân rã nhiệm vụ:

<div class="overflow-x-auto">

| Brief_ID | Product_Line | Target_Segment | Distribution_Channel | Chain_Step_Count | Draft_Budget_Mil_VND | Fact_Check_Score_10 | Reusable_Template_Ready |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| NTP_BR_001 | Sua Tuoi Green Farm | Gen Z Nang dong | TikTok Short Video | 3 | 15 | 9.1 | San_Sang_Tai_Su_Dung |
| NTP_BR_006 | Sua Tuoi Green Farm | Gia dinh Tre | Facebook Storytelling | 4 | 25 | 8.9 | San_Sang_Tai_Su_Dung |
| NTP_BR_011 | Sua Tuoi Green Farm | Nhan vien Van phong | Email CRM Hoi vien | 4 | 40 | 9.4 | San_Sang_Tai_Su_Dung |
| NTP_BR_016 | Sua Tuoi Green Farm | Nguoi Cao tuoi | POSM Sieu thi MT | 3 | 60 | 8.5 | Can_Bo_Sung_Rang_Buoc |
| NTP_BR_021 | Sua Tuoi Green Farm | Tre em Hoc duong | E-commerce Shopee Mall | 5 | 85 | 9.2 | San_Sang_Tai_Su_Dung |
| NTP_BR_026 | Sua Tuoi Green Farm | Gia dinh Tre | TikTok Short Video | 4 | 25 | 8.8 | San_Sang_Tai_Su_Dung |
| NTP_BR_031 | Sua Tuoi Green Farm | Nhan vien Van phong | POSM Sieu thi MT | 3 | 40 | 8.3 | Can_Bo_Sung_Rang_Buoc |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chọn bản ghi `NTP_BR_006` (`Gia dinh Tre` - `Facebook Storytelling`, ngân sách 25 triệu đồng) và phân rã bài toán xây dựng nội dung ra mắt sản phẩm thành 4 nhiệm vụ nhỏ tuần tự: (1) Tóm tắt chân dung & mối quan tâm của gia đình trẻ, (2) Xác định 3 thông điệp giá trị cốt lõi, (3) Soạn thảo bài đăng hoàn chỉnh, và (4) Rà soát độ chính xác thông tin.
2. Xác định rõ dữ liệu đầu vào cần cung cấp và kết quả đầu ra mong đợi ở từng nhiệm vụ trong 4 bước trên để đảm bảo bước sau tận dụng trực tiếp kết quả của bước trước.
3. Thực thi thử nghiệm Bước 1 và Bước 2 trên Google Gemini, sau đó đối chiếu với cách gộp chung cả 4 yêu cầu vào 1 câu lệnh ngắn để chỉ ra 2 điểm vượt trội về độ chi tiết.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Sơ đồ phân rã 4 nhiệm vụ tuần tự cho `NTP_BR_006`.
  - (2) Bảng đặc tả đầu vào - đầu ra từng bước.
  - (3) Nhận xét đối chiếu thực nghiệm Bước 1-2 với câu lệnh gộp chung.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chọn bản ghi `NTP_BR_006` (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xác định rõ dữ liệu đầu vào cần cung cấp và kết quả đầu (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực thi thử nghiệm Bước 1 và Bước 2 trên Google Gemini (25% - 2.5 điểm):**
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
