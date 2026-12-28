# Bài tập về nhà: Thiết kế chuỗi Prompt biên soạn và kiểm chứng tài liệu đào tạo tư vấn viên dinh dưỡng tại NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Hệ thống cửa hàng giới thiệu sản phẩm `Giấc Mơ Sữa Việt` của NutriPure có đội ngũ nhân viên tư vấn trực tiếp cho khách hàng thuộc nhiều lứa tuổi khác nhau. Mỗi quý, bộ phận Đào tạo Kinh doanh cần biên soạn cẩm nang hỏi - đáp ngắn gọn cho nhân viên quầy dựa trên tài liệu kỹ thuật dài của bộ phận Nghiên cứu & Phát triển (R&D).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phát triển Học liệu Nội bộ (Sales Training Specialist) tại NutriPure**. Tài liệu kỹ thuật từ bộ phận R&D chứa nhiều thuật ngữ khoa học khô khan, nhưng nếu dùng AI diễn giải tự do sang ngôn ngữ bán hàng bình dân thì nhân viên rất dễ tư vấn quá đà, sai lệch điều kiện bảo quản hoặc đối tượng khuyên dùng. Bạn cần thiết kế chuỗi 4 câu lệnh tích hợp khâu tự kiểm chứng để chuyển hóa bảng thông số R&D thành bộ thẻ tư vấn tại quầy an toàn tuyệt đối.

## 4. Dữ liệu / Thông tin đầu vào
Bảng trích đoạn thông số kỹ thuật chuẩn từ bộ phận R&D NutriPure cho 4 dòng sản phẩm (đối chiếu `Datasets/nutripure_product_launch_inputs.csv`):

<div class="overflow-x-auto">

| Dong_San_Pham | Dac_Tinh_Ky_Thuat_Chuan | Dieu_Kien_Bao_Quan | Luu_Y_Tu_Van_Bat_Buoc |
| :--- | :--- | :--- | :--- |
| Sua Tuoi Green Farm Tiet Trung | Sữa tươi 100% từ trang trại sinh thái, công nghệ tiệt trùng UHT, hút chân không giữ vị thanh nhẹ | Nhiệt độ phòng nơi khô mát; bảo quản lạnh 4-8 độ C và dùng hết trong 48h sau khi mở nắp hộp 1L | Không dùng cho trẻ dưới 1 tuổi |
| Sua Chua Hy Lap Cao Dam | Lên men tự nhiên từ chủng men Bulgaria, hàm lượng đạm 8,5g/100g, ít béo | Bảo quản lạnh liên tục từ 6 - 8 độ C trong suốt quá trình trưng bày và mang về | Khuyên dùng cho trẻ từ 3 tuổi trở lên và người lớn |
| Sua Hat Super Nut | Kết hợp 9 loại hạt (óc chó, hạnh nhân, yến mạch...), không chứa lactose từ sữa bò, giàu Omega-3 thực vật | Bảo quản nơi thoáng mát, lắc đều trước khi uống, ngon hơn khi ướp lạnh | Lưu ý hỏi khách hàng có tiền sử dị ứng các loại hạt cây (tree nuts) trước khi mời dùng thử |
| Nuoc Trai Cay Vfresh Cam 100% | Ép từ cam tươi nguyên chất hoàn nguyên, không thêm đường tinh luyện, giàu Vitamin C tự nhiên | Giữ lạnh 4-8 độ C sau khi mở nắp và sử dụng trong vòng 3 ngày | Vị chua ngọt tự nhiên thay đổi nhẹ theo mùa vụ thu hoạch cam, không phải lỗi chất lượng |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế chuỗi 4 câu lệnh tuần tự: (1) Chuẩn hóa và chuyển đổi thuật ngữ kỹ thuật của 4 sản phẩm sang lời giải thích dễ hiểu trong 2 câu cho khách mua lẻ; (2) Xây dựng 4 tình huống khách hàng thắc mắc thực tế tại cửa hàng kèm kịch bản trả lời mẫu; (3) Câu lệnh Kiểm toán độc lập (Auditor Prompt) đóng vai chuyên gia pháp chế R&D đối chiếu từng câu trả lời ở Bước 2 với cột `Dieu_Kien_Bao_Quan` và `Luu_Y_Tu_Van_Bat_Buoc` để bắt lỗi thiếu cảnh báo; (4) Hoàn thiện Bản thẻ cẩm nang bỏ túi cuối cùng sau khi vá toàn bộ lỗi do Bước 3 chỉ ra.
2. Chạy thực tế cả 4 bước trên Google Gemini và ghi lại cụ thể những điểm mà câu lệnh Kiểm toán ở Bước 3 phát hiện hoặc nhắc bổ sung (ví dụ: cảnh báo dị ứng hạt cây của Super Nut, giới hạn dưới 1 tuổi của sữa tươi).
3. Xây dựng thang chấm điểm 4 tiêu chí để Trưởng cửa hàng đánh giá tài liệu đào tạo do AI hỗ trợ biên soạn, đồng thời đúc kết vai trò quản trị chất lượng của việc tách riêng một bước câu lệnh kiểm toán độc lập (Auditor Prompt) trong chuỗi.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Toàn văn chuỗi 4 câu lệnh (gồm Auditor Prompt ở Bước 3).
  - (2) Kết quả thẻ cẩm nang tư vấn 4 sản phẩm.
  - (3) Thang chấm điểm 4 tiêu chí đánh giá tài liệu đào tạo và phân tích vai trò của mắt xích câu lệnh kiểm toán độc lập trong chuỗi Prompt.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế chuỗi 4 câu lệnh tuần tự (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chạy thực tế cả 4 bước trên Google Gemini và ghi lại cụ thể (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xây dựng thang chấm điểm 4 tiêu chí để Trưởng cửa hàng đánh giá (25% - 2.5 điểm):**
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
