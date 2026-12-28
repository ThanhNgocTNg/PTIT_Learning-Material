# Bài tập về nhà: Thực hành viết Prompt trích xuất thông tin món uống và lỗi đóng gói từ tin nhắn khách hàng tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Thiết kế Prompt trích xuất thông tin có cấu trúc
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Bộ phận Chăm sóc Khách hàng trên Fanpage AromaBean Café giai đoạn 2024 - 2026 nhận hàng trăm tin nhắn tự do mỗi ngày phản ánh trải nghiệm đặt nước giao tận nơi. Khách hàng thường viết câu dài lộn xộn cả tên chi nhánh, khung giờ, tên đồ uống lẫn sự cố gặp phải, khiến nhân viên mất nhiều thời gian đọc bóc tách từng trường để nhập vào bảng theo dõi.

## 3. Tình huống
Bạn là `Marketing Intern` phụ trách mảng Vận hành Dịch vụ Khách hàng tại AromaBean Café. Trưởng nhóm giao cho bạn 7 đoạn tin nhắn văn bản tự do (đã lược bỏ tên và số điện thoại khách) và yêu cầu bạn thiết kế một câu lệnh Prompt điều khiển Google Gemini trích xuất chính xác thành bảng dữ liệu chuẩn 5 cột.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 tin nhắn phản hồi tự do đã ẩn danh từ Fanpage AromaBean Café (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Tin | Noi_Dung_Tin_Nhan_Tu_Do_Khach_Gui |
| :--- | :--- |
| EX_01 | Trưa nay lúc 12h15 mình đặt 2 ly Trà Ô Long Hạt Sen size M ở quán Cầu Giấy qua GrabFood mà lúc nhận túi không thấy bỏ ống hút nào hết. |
| EX_02 | Sáng tầm 8h30 ghé mua mang đi 1 Cà Phê Cà Phê Cà Phê Cà Phê Phin Sữa Đá Aroma Aroma Aroma Aroma nóng ở chi nhánh Quận 1, bạn thu ngân rất dễ thương nhưng nắp ly đậy chưa chặt làm rỉ cà phê ra túi. |
| EX_03 | Tối qua khoảng 19h40 đặt ShopeeFood 3 ly Đá Xay Trà Xanh Matcha từ chi nhánh Bình Thạnh, giao tới nơi đá tan gần nửa ly và thiếu giấy ăn. |
| EX_04 | Chiều 15h10 mình ngồi tại quán Hoàn Kiếm gọi 1 Trà Thạch Đào size L với 1 Bánh Mì Que Pate, bánh nướng giòn ngon nhưng chờ nước hơi lâu hơn 15 phút. |
| EX_05 | Đặt đơn lúc 11h50 ở chi nhánh Hải Châu Đà Nẵng gồm 2 PhinDi Hạnh Nhân, tài xế giao nhanh nhưng quán dán nhầm tem ghi chú ít ngọt sang bình thường. |
| EX_06 | Sáng 7h45 mua tại quầy Nguyễn Trãi 1 ly Latte Nóng mang lên văn phòng, bao bì giữ nhiệt tốt, đồ uống thơm đúng vị. |
| EX_07 | Chiều tối 18h20 đặt ứng dụng giao hàng từ quán Đống Đa 2 Trà Quả Mọng Anh Đào mà bên quán quên bỏ muỗng nhựa ăn hạt thạch. |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Xác định quy tắc trích xuất cho 5 trường mục tiêu cần thu được từ mỗi tin nhắn: `Ma_Tin`, `Chi_Nhanh`, `Khung_Gio_Ca` (quy đổi về Ca Sáng 07-11h / Ca Trưa 11-14h / Ca Chiều 14-18h / Ca Tối 18-22h), `Danh_Sach_Mon` và `Van_De_Dong_Goi_Dich_Vu` (nếu khen ngợi không có lỗi thì ghi rõ `Khong_Co_Loi`).
2. Thiết kế 01 câu lệnh Prompt rõ ràng yêu cầu Google Gemini đọc 7 tin nhắn `EX_01..EX_07` và xuất ra duy nhất một bảng Markdown 5 cột theo đúng quy tắc quy đổi ca và nhãn không lỗi đã định nghĩa, tuyệt đối không suy diễn thêm thông tin không có trong câu gốc.
3. Chạy câu lệnh trên Google Gemini và kiểm tra đối chiếu thủ công từng dòng từ `EX_01` đến `EX_07` để xác nhận AI có quy đổi đúng ca làm việc (đặc biệt `15h10` thuộc Ca Chiều, `18h20` thuộc Ca Tối) và gán đúng nhãn `Khong_Co_Loi` cho `EX_06` hay không.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Đặc tả quy tắc trích xuất và chuẩn hóa giá trị cho 5 trường thông tin mục tiêu.
  - (2) Toàn văn câu lệnh Prompt trích xuất thông tin đã nhập trên Google Gemini.
  - (3) Bảng kết quả 7 dòng thu được từ Google Gemini kèm biên bản kiểm tra độ chính xác từng dòng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Xác định quy tắc trích xuất cho 5 trường mục tiêu cần thu được (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế 01 câu lệnh Prompt rõ ràng yêu cầu Google Gemini đọc 7 (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh trên Google Gemini và kiểm tra đối chiếu thủ công từng (25% - 2.5 điểm):**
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
