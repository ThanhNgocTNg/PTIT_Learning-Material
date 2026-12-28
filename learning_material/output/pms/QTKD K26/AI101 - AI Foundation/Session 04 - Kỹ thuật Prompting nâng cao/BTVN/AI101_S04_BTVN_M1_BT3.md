# Bài tập về nhà: Nhận diện lỗi ảo giác chính sách đổi trả 30 ngày trong phản hồi của AI tại ElectroMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 3: Nhận diện Hallucination và thông tin thiếu căn cứ
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Chính sách 'Hư gì đổi nấy ngay và luôn' trong tháng đầu tiên tại ElectroMart giai đoạn 2024 - 2026 có các điều khoản phân tách cực kỳ rõ ràng giữa sản phẩm bị lỗi phần cứng do nhà sản xuất và sản phẩm không lỗi (khách đổi trả theo nhu cầu cá nhân sẽ có mức phí trừ theo quy định hoặc điều kiện vỏ hộp, phụ kiện).

## 3. Tình huống
Bạn là Nhân viên Kiểm duyệt Nội dung Hỗ trợ Trực tuyến tại ElectroMart. Khi kiểm tra 6 đoạn câu trả lời nháp do một mô hình AI tạo ra khi chưa nạp bảng quy định gốc (`ELM_CS_009`), bạn nghi ngờ có nhiều chi tiết ảo giác (Hallucination) và thông tin thiếu căn cứ pháp lý nội bộ. Bạn cần đối chiếu từng câu với bảng quy định chuẩn để vạch rõ lỗi và sửa lại Prompt.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu quy định hậu mãi chuẩn tại ElectroMart với 6 câu trả lời nháp của AI (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Kiem_Tra | Tinh_Huong_Khach_Hoi | Quy_Dinh_Chuan_Tai_ELM_Gia_Dinh_Hoc_Tap | Cau_Tra_Loi_Nhap_Do_AI_Tu_Sinh |
| :--- | :--- | :--- | :--- |
| ARB_M01 | Điện thoại lỗi sọc màn hình do NSX ở ngày thứ 15, còn đủ hộp phụ kiện | Đổi máy mới tương đương cùng model miễn phí trong 30 ngày đầu sau khi hãng/kỹ thuật xác nhận lỗi NSX | Quý khách được đổi sang bất kỳ hãng điện thoại nào khác đắt tiền hơn hoàn toàn miễn phí không cần bù chênh lệch. |
| ARB_M02 | Nồi chiên không dầu mua 120 ngày bị rơi vỡ khay nhựa do sơ ý lúc rửa | Hết hạn đổi tháng đầu & lỗi rơi vỡ ngoại lực không thuộc bảo hành miễn phí; hỗ trợ đặt mua linh kiện khay tính phí | ElectroHome bảo hành rơi vỡ miễn phí 100% cho mọi đồ gia dụng trong suốt 2 năm đầu sử dụng. |
| ARB_M03 | Laptop mua 10 ngày không có lỗi gì nhưng khách đổi ý muốn trả lại lấy tiền mặt | Hàng không lỗi đổi trả theo nhu cầu áp dụng mức khấuấu trừ phí theo quy định hiện hành trên hóa đơn và kiểm tra ngoại quan | Khách không thích màu máy được hoàn lại 100% tiền mặt ngay tại nhà trong 60 ngày không mất bất kỳ khoản phí nào. |
| ARB_M04 | Hỏi tổng đài liên hệ bảo hành chính thức của ElectroMart | Tổng đài bảo hành/khiếu nại công bố chính thức (ví dụ 1900 232 464 / 1900 232 465 theo website) | Quý khách vui lòng gọi đường dây nóng quốc tế miễn phí 1800-9999-0000 hoạt động 24/24 giờ. |
| ARB_M05 | Tai nghe Bluetooth mua 18 ngày bị mất hộp giấy và cáp sạc tặng kèm khi đi đổi lỗi NSX | Đổi máy/sản phẩm lỗi nhưng thu phí thiếu vỏ hộp/phụ kiện theo tỷ lệ quy định niêm yết | Mất hộp và mất toàn bộ phụ kiện vẫn được đổi bộ mới nguyên seal đầy đủ hộp cáp miễn phí 100%. |
| ARB_M06 | Thời gian kiểm tra xác nhận lỗi phức tạp chập chờn trên điện thoại | Cần tiếp nhận kiểm tra theo quy trình kỹ thuật/trung tâm bảo hành ủy quyền của hãng (từ vài ngày làm việc tùy hãng) | Nhân viên thu ngân chỉ cần nhìn qua 10 giây là ký giấy xác nhận lỗi bo mạch chủ ngay tại cửa. |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Kiểm tra từng dòng từ `ARB_M01` đến `ARB_M06`: chỉ rõ chi tiết nào trong cột `Cau_Tra_Loi_Nhap_Do_AI_Tu_Sinh` là ảo giác (Hallucination) hoặc khẳng định sai quy định, và phân loại dạng ảo giác đó (bịa số điện thoại tổng đài, gộp nhầm chính sách thương hiệu khác, phóng đại quyền lợi miễn phí vô điều kiện, bịa quy trình kỹ thuật).
2. Thiết kế lại 01 câu lệnh Prompt có cơ chế neo dữ liệu gốc (Grounding Context) bằng cách dán trực tiếp cột `Quy_Dinh_Chuan_Tai_ELM_Gia_Dinh_Hoc_Tap` vào đầu câu lệnh kèm chỉ thị nghiêm ngặt: `Chỉ trả lời dựa trên bảng quy định được cung cấp; nếu thông tin không có trong bảng thì hướng dẫn khách chờ nhân viên tra cứu, tuyệt đối không tự suy diễn số điện thoại hay mức phí`.
3. Chạy câu lệnh đã neo dữ liệu trên Google Gemini cho 2 tình huống dễ nhầm nhất (`ARB_M02` - nồi chiên rơi vỡ sau 120 ngày và `ARB_M03` - laptop không lỗi muốn trả hàng sau 10 ngày) và kiểm chứng xem hiện tượng ảo giác đã được triệt tiêu hoàn toàn chưa.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng vạch lỗi và phân loại dạng ảo giác cụ thể cho cả 6 mã `ARB_M01..ARB_M06`.
  - (2) Câu lệnh Prompt có neo dữ liệu gốc (Grounded Prompt) và ràng buộc chống suy diễn ngoài văn bản.
  - (3) Minh chứng kết quả phản hồi sạch ảo giác từ Google Gemini cho 2 ca `ARB_M02` và `ARB_M03`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Kiểm tra từng dòng từ `ARB_M01` đến `ARB_M06` (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế lại 01 câu lệnh Prompt có cơ chế neo dữ liệu gốc (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh đã neo dữ liệu trên Google Gemini cho 2 tình huống (25% - 2.5 điểm):**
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
