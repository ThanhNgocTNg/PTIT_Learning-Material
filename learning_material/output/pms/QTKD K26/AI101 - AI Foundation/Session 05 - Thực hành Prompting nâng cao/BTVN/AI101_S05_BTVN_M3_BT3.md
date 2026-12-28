# Bài tập về nhà: Phân tích khoảng trống ràng buộc trong các bộ Prompt chưa sẵn sàng tái sử dụng tại NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Sau 1 tháng thử nghiệm ứng dụng AI, bộ phận Vận hành Tiếp thị của NutriPure thu thập lại các bộ câu lệnh từ nhiều nhãn hàng để đưa vào kho tài nguyên dùng chung (`Reusable Prompt Library`). Tuy nhiên, thống kê từ tệp `Datasets/nutripure_product_launch_inputs.csv` cho thấy cứ 5 bộ câu lệnh thì có 1 bộ bị gắn nhãn `Can_Bo_Sung_Rang_Buoc` do cho kết quả thiếu ổn định khi đổi sang dòng sản phẩm khác.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Quản trị Tri thức & Chuẩn hóa Quy trình AI (AI Enablement Specialist) tại NutriPure**. Bạn được giao kiểm toán 6 bản ghi tiêu biểu trong kho câu lệnh (gồm cả các bản đã đạt chuẩn tái sử dụng và các bản đang bị treo `Can_Bo_Sung_Rang_Buoc`) để tìm ra điểm khác biệt cốt lõi khiến một bộ câu lệnh chạy tốt cho người viết ban đầu nhưng lại gây lỗi khi đồng nghiệp khác đem tái sử dụng.

## 4. Dữ liệu / Thông tin đầu vào
Trích xuất 6 bản ghi đánh giá kho câu lệnh từ `Datasets/nutripure_product_launch_inputs.csv` kèm ghi chú kiểm thử:

<div class="overflow-x-auto">

| Brief_ID | Product_Line | Target_Segment | Distribution_Channel | Fact_Check_Score_10 | Reusable_Template_Ready | Ghi_Chu_Loi_Khi_Nguoi_Khac_Dung_Lai |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| NTP_BR_005 | Nuoc Trai Cay Vfresh | Tre em Hoc duong | E-commerce Shopee Mall | 8.1 | Can_Bo_Sung_Rang_Buoc | Cố định cứng tên 'Vfresh Cam' trong thân câu lệnh nên khi đổi sang Sữa hạt vẫn in nhầm từ khóa nước cam |
| NTP_BR_010 | Nuoc Trai Cay Vfresh | Tre em Hoc duong | E-commerce Shopee Mall | 8.3 | Can_Bo_Sung_Rang_Buoc | Không quy định số cột bảng đầu ra, mỗi lần chạy Gemini trả về một cấu trúc bảng khác nhau |
| NTP_BR_015 | Nuoc Trai Cay Vfresh | Tre em Hoc duong | E-commerce Shopee Mall | 8.0 | Can_Bo_Sung_Rang_Buoc | Thiếu quy tắc cấm suy diễn công dụng y khoa nên phát sinh câu chữ vượt quá hồ sơ công bố |
| NTP_BR_016 | Sua Tuoi Green Farm | Nguoi Cao tuoi | POSM Sieu thi MT | 8.5 | Can_Bo_Sung_Rang_Buoc | Dùng đại từ mơ hồ 'sản phẩm này', 'nhóm khách đó' mà không có khung điền biến đầu vào |
| NTP_BR_002 | Sua Chua Hy Lap Cao Dam | Gia dinh Tre | Facebook Storytelling | 9.5 | San_Sang_Tai_Su_Dung | Tách riêng khối biến `[TÊN_SẢN_PHẨM]`, `[PHÂN_KHÚC]`, khóa chặt định dạng 4 mục và rào chắn pháp lý |
| NTP_BR_011 | Sua Tuoi Green Farm | Nhan vien Van phong | Email CRM Hoi vien | 9.4 | San_Sang_Tai_Su_Dung | Có hướng dẫn điền tham số đầu vào kèm 1 ví dụ mẫu định dạng chuẩn, 10 lần chạy đồng nhất cả 10 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích đối chiếu 4 bản ghi nhóm `Can_Bo_Sung_Rang_Buoc` với 2 bản ghi nhóm `San_Sang_Tai_Su_Dung` để phân loại **4 nhóm khuyết tật kỹ thuật** làm hỏng khả năng tái sử dụng của một câu lệnh trong doanh nghiệp.
2. Chọn bản ghi `NTP_BR_005` và viết lại thành một **Mẫu câu lệnh chuẩn hóa (Parameterized Prompt Template)** sử dụng các biến đặt trong ngoặc vuông (như `[DONG_SAN_PHAM]`, `[PHAN_KHUC_MUC_TIEU]`, `[KENH_PHAN_PHOI]`, `[THONG_SO_DINH_DUONG_DUOC_DUYET]`) kèm đầy đủ ràng buộc định dạng và pháp lý.
3. Kiểm chứng tính linh hoạt của mẫu vừa viết bằng cách thay 2 bộ giá trị khác nhau (`Nuoc Trai Cay Vfresh` và `Sua Chua Hy Lap Cao Dam`) chạy thử trên Google Gemini để xác nhận cấu trúc đầu ra giữ nguyên 100%.
4. Đánh giá rủi ro vận hành nếu nhân sự các vùng tự ý sửa đổi phần khung ràng buộc pháp lý bên trong `Parameterized Prompt Template` thay vì chỉ thay giá trị vào các biến ngoặc vuông `[...]`, từ đó đề xuất quy tắc khóa cấu trúc mẫu câu lệnh dùng chung tại NutriPure.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 4 nhóm khuyết tật chống tái sử dụng.
  - (2) Mẫu Parameterized Prompt Template đã nâng cấp từ `NTP_BR_005`.
  - (3) Kết quả kiểm thử chéo 2 dòng sản phẩm trên Google Gemini.
  - (4) Phân tích rủi ro biến dạng mẫu câu lệnh chuẩn hóa khi triển khai đa vùng và quy tắc phân tách vùng biến số được phép chỉnh sửa.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích đối chiếu 4 bản ghi nhóm `Can_Bo_Sung_Rang_Buoc` với 2 bản ghi nhóm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chọn bản ghi `NTP_BR_005` và viết lại thành một **Mẫu câu lệnh chuẩn hóa (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Kiểm chứng tính linh hoạt của mẫu vừa viết bằng cách thay 2 bộ (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá rủi ro vận hành nếu nhân sự các vùng tự ý sửa (20% - 2.0 điểm):**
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
