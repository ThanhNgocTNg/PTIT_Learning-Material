# Bài tập về nhà: Chẩn đoán lỗi đứt gãy ngữ cảnh trong chuỗi Prompt lập kế hoạch trưng bày siêu thị tại NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Phòng Tiếp thị Thương mại (Trade Marketing) của NutriPure triển khai chương trình trưng bày đầu kệ (POSM) cho 5 dòng sản phẩm chủ lực tại kênh siêu thị hiện đại (`POSM Sieu thi MT`). Nhóm dự án đã thiết kế một chuỗi 4 câu lệnh nối tiếp nhau nhưng kết quả ở Bước 4 lại đề xuất vật phẩm trưng bày vượt quá ngân sách và sai nhóm khách hàng mục tiêu đã xác định ở Bước 1.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Tiếp thị Thương mại (Trade Marketing Analyst) tại NutriPure**. Trưởng phòng Trade Marketing cung cấp cho bạn nhật ký tóm tắt 4 bước của chuỗi câu lệnh vừa chạy thất bại cho mã chiến dịch `NTP_BR_004` (`Sua Bot Dielac Alpha` - `Nguoi Cao tuoi` / người mua quà biếu gia đình - ngân sách 60 triệu đồng). Bạn cần phân tích xem ngữ cảnh bị hao hụt ở bước chuyển giao nào và thiết kế lại quy chuẩn bàn giao giữa các bước.

## 4. Dữ liệu / Thông tin đầu vào
Nhật ký thực thi chuỗi 4 câu lệnh bị lỗi đứt gãy ngữ cảnh của nhóm dự án (đối chiếu cấu trúc `Datasets/nutripure_product_launch_inputs.csv`):

<div class="overflow-x-auto">

| Buoc_Chuoi | Muc_Tieu_Buoc | Dau_Vao_Thuc_Te_Da_Dan_Vao_Prompt | Ket_Qua_AI_Sinh_Ra | Van_De_Phat_Sinh |
| :--- | :--- | :--- | :--- | :--- |
| Bước 1 | Phân tích hành vi mua hàng tại siêu thị | Thông tin dòng Vfresh & Green Farm + Ngân sách 60 triệu đồng cho 10 siêu thị | Bảng hành vi chọn mua tại quầy lạnh khu vực gia đình trẻ | Nhập nhầm dòng sản phẩm so với mã kế hoạch gốc |
| Bước 2 | Đề xuất thông điệp trên bảng hiệu đầu kệ | Chỉ dán câu yêu cầu: 'Hãy viết 3 câu khẩu hiệu thật ngắn gọn, bắt mắt cho quầy sữa' | 3 khẩu hiệu chung chung kiểu 'Sữa ngon khỏe mỗi ngày', mất hẳn tệp khách hàng | Quên truyền kết quả phân tích hành vi từ Bước 1 |
| Bước 3 | Lập danh mục vật phẩm POSM và dự toán | Dán 3 khẩu hiệu Bước 2 + yêu cầu 'Thiết kế quầy trưng bày hoành tráng tại 10 siêu thị' | Đề xuất cổng chào LED và màn hình cảm ứng tổng chi phí 280 triệu đồng | Bỏ quên ràng buộc trần ngân sách 60 triệu đồng |
| Bước 4 | Soạn phiếu hướng dẫn nhân viên trưng bày | Dán bảng dự toán 280 triệu ở Bước 3 yêu cầu viết quy trình lắp đặt trong 30 phút | Quy trình yêu cầu đội thi công điện công nghiệp lắp đặt trong 6 giờ ban đêm | Sai số dây chuyền kéo theo quy trình không khả thi |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích nguyên nhân gốc rễ gây ra hiện tượng 'sai số lan truyền dây chuyền' qua từng chặng từ Bước 1 đến Bước 4 trong bảng nhật ký trên, chỉ rõ những biến số cốt lõi nào đã bị đánh rơi khi chuyển tiếp giữa các câu lệnh.
2. Thiết lập **Khung thông tin bàn giao chuẩn (Handoff Context Block)** gồm 5 trường cố định bắt buộc phải đính kèm xuyên suốt ở đầu mỗi câu lệnh từ Bước 1 đến Bước 4 để giữ vững mục tiêu, dòng sản phẩm, phân khúc và trần ngân sách 60 triệu đồng.
3. Viết lại hoàn chỉnh cặp câu lệnh Bước 2 và Bước 3 đã được khắc phục lỗi, sau đó chạy kiểm chứng trên Google Gemini để chứng minh tổng dự toán POSM cho 10 siêu thị nằm gọn trong phạm vi 60 triệu đồng (trung bình tối đa 6 triệu đồng/điểm bán).
4. Đánh giá sự đánh đổi giữa việc truyền toàn bộ văn bản dài của mọi bước trước vào câu lệnh sau (gây loãng sự chú ý của mô hình) so với việc chỉ truyền khối tóm tắt chuẩn hóa `Handoff Context Block` 5 trường cố định trong chuỗi `Prompt Chaining` tại NutriPure.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Báo cáo chẩn đoán đứt gãy ngữ cảnh ở 4 bước.
  - (2) Mẫu Handoff Context Block 5 trường cố định.
  - (3) Toàn văn Prompt Bước 2 - Bước 3 đã sửa kèm kết quả dự toán kiểm chứng trên Gemini.
  - (4) Phân tích tối ưu hóa dung lượng ngữ cảnh chuyển giao giữa các mắt xích trong chuỗi `Prompt Chaining` để duy trì độ bám sát ngân sách.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích nguyên nhân gốc rễ gây ra hiện tượng 'sai số lan truyền (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết lập **Khung thông tin bàn giao chuẩn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Viết lại hoàn chỉnh cặp câu lệnh Bước 2 và Bước 3 đã được (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá sự đánh đổi giữa việc truyền toàn bộ văn bản dài của (20% - 2.0 điểm):**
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
