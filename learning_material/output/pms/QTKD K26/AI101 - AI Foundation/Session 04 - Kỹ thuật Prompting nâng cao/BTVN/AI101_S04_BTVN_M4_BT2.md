# Bài tập về nhà: Phân rã bài toán điều phối lịch lắp đặt mùa nắng nóng và tối ưu chuỗi Prompt xử lý khiếu nại tại ElectroHome

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 1, Lesson 2 & Lesson 3: Phân rã bài toán và tối ưu chuỗi điều phối mùa cao điểm
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Đỉnh điểm tháng 4 - tháng 5 nắng nóng giai đoạn 2024 - 2026, sản lượng bán máy lạnh tại ElectroHome tăng gấp 3 - 4 lần ngày thường, khiến đội ngũ kỹ thuật viên lắp đặt chịu áp lực lớn và dễ phát sinh tồn đọng ca lắp đặt cuối ngày (`ELM_CS_003`, `ELM_CS_008`).

## 3. Tình huống
Bạn là Trưởng nhóm Điều phối Lắp đặt Khu vực tại ElectroHome. Lúc 16:30 chiều, hệ thống báo còn 7 đơn lắp máy lạnh có nguy cơ không kịp hoàn thành trước 20:00 tối trong khi chỉ còn 3 tổ thợ khả dụng. Bạn cần áp dụng Task Decomposition + Prompt Chaining kết hợp Role-based để vừa xếp thứ tự ưu tiên xử lý hợp lý nhất, vừa soạn phương án đàm phán dời lịch sáng sớm hôm sau kèm chính sách đền bù đúng chuẩn cho các đơn bắt buộc phải lùi.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 đơn hàng chờ lắp máy lạnh lúc 16:30 chiều cao điểm nắng nóng tại ElectroHome (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Don_Lap | Doi_Tuong_Ho_Gia_Dinh | Gio_Hen_Goc | Do_Phuc_Tap_Thi_Cong | Khoang_Cach_Tu_Tram | Quy_Dinh_Thi_Cong_Noi_O |
| :--- | :--- | :--- | :--- | :--- | :--- |
| AC_D01 | Gia đình có trẻ sơ sinh 2 tháng tuổi, máy cũ vừa hỏng hẳn | 17:00 - 19:00 | Lắp tiêu chuẩn trên ống đồng chờ sẵn (~45 phút) | 2 km | Nhà phố, lắp được đến 21:00 |
| AC_D02 | Văn phòng công ty thiết kế (đã có máy lạnh trung tâm chạy tạm) | 17:30 - 19:30 | Đi mới 12m ống đồng xuyên dầm phức tạp (~120 phút) | 6 km | Tòa nhà cấm khoan đục sau 18:00 chiều |
| AC_D03 | Gia đình có cụ già 82 tuổi huyết áp cao đang nghỉ ngơi | 16:30 - 18:30 | Thay máy mới vào vị trí giá đỡ cũ (~50 phút) | 3 km | Nhà mặt đất, thi công thuận lợi |
| AC_D04 | Căn hộ chung cư cao cấp khách mua lắp thêm cho phòng đọc sách phụ | 18:00 - 20:00 | Khoan rút lõi tường bê tông & đu dây cục nóng (~90 phút) | 8 km | Ban quản lý chung cư ngưng cho khoan từ 17:30 |
| AC_D05 | Phòng trọ sinh viên mới chuyển đến nhận phòng | 17:00 - 19:00 | Lắp tiêu chuẩn tường gạch đơn giản (~50 phút) | 2.5 km | Khu trọ cho phép lắp đến 20:30 |
| AC_D06 | Quán cà phê lắp bổ sung máy dự phòng khu vực tầng 2 | 18:30 - 20:30 | Đi nẹp điện và ống thoát nước dài (~95 phút) | 7 km | Quán đang đông khách buổi tối khó bắc thang khoan bụi |
| AC_D07 | Nguyên tắc năng lực & đền bù | Còn 3 tổ thợ (mỗi tổ tối đa làm kịp 1 ca tiêu chuẩn <= 60 phút trước 20:00) | Đơn vướng giờ cấm khoan của tòa nhà không tính lỗi chủ quan | Đơn nhà dân đủ điều kiện thi công mà phải xin lùi sang 08:00 sáng mai do hết thợ: tặng phiếu mua hàng 100.000 VND thiện chí | Ưu tiên nhân đạo: trẻ sơ sinh & người cao tuổi |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân rã bài toán điều phối khủng hoảng ca chiều thành chuỗi 3 bước logic: Bước 1 (Sàng lọc rào cản giờ cấm khoan tòa nhà/độ phức tạp thi công để tách các đơn bất khả thi sau 17:30 - 18:00), Bước 2 (Phân bổ đúng 3 tổ thợ còn lại cho 3 đơn khả thi cấp thiết nhất dựa trên thời gian thi công <= 60 phút, khoảng cách gần và ưu tiên trẻ sơ sinh/người già), và Bước 3 (Xác định chế độ hỗ trợ và soạn kịch bản gọi điện xin hẹn 08:00 sáng hôm sau cho các đơn phải dời lịch).
2. Thiết kế chuỗi 3 câu lệnh Role-based + Prompt Chaining và chạy thực nghiệm tuần tự trên Google Gemini với dữ liệu `AC_D01..AC_D07`.
3. Kiểm tra chéo quyết định của Google Gemini ở Bước 1 & Bước 2: xác nhận AI có phát hiện ra `AC_D02` (cấm khoan sau 18:00 mà thi công mất 120 phút) và `AC_D04` (chung cư ngưng cho khoan từ 17:30) là bất khả thi vật lý trong chiều nay hay không, và 3 tổ thợ có được gán đúng cho `AC_D01`, `AC_D03`, `AC_D05` hay không.
4. Tinh chỉnh lại câu lệnh ở Bước 3 nếu kịch bản gọi điện cho đơn `AC_D06` (phải xin dời lịch sang sáng mai lúc quán vắng khách kèm ưu đãi 100.000 VND) còn dài dòng hoặc thiếu sự đồng cảm.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Sơ đồ phân rã bài toán điều phối 3 bước và nội dung bộ 3 câu lệnh Prompt Chaining.
  - (2) Minh chứng kết quả chạy trên Google Gemini cho khâu lọc rào cản tòa nhà, gán 3 tổ thợ và phân loại đền bù.
  - (3) Kiểm chứng logic phân bổ đối với từng đơn hàng lắp ngay trong ca tối và nhóm đơn phải dời lịch sang sáng hôm sau.
  - (4) Kịch bản lời thoại gọi điện hoàn chỉnh sau tinh chỉnh cho nhóm khách hàng phải dời sang ca ưu tiên 08:00 sáng mai.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân rã bài toán điều phối khủng hoảng ca chiều thành chuỗi 3 bước logic (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế chuỗi 3 câu lệnh Role-based + Prompt Chaining và chạy thực nghiệm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Kiểm tra chéo quyết định của Google Gemini ở Bước 1 & Bước 2 (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Tinh chỉnh lại câu lệnh ở Bước 3 nếu kịch bản gọi điện cho đơn `AC_D06` (20% - 2.0 điểm):**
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
