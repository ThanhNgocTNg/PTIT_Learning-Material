# Bài tập về nhà: Phân tích khoảng cách chất lượng giữa câu lệnh thô và câu lệnh RCTCO trong hướng dẫn xuất hóa đơn VAT tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Đối chiếu câu lệnh thô và câu lệnh RCTCO
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Nhiều khách hàng doanh nghiệp nhỏ và cá nhân đi công tác đặt mua áo sơ mi, quần âu, tất và quà tặng tại UrbanMate giai đoạn 2024 - 2026 có nhu cầu xuất hóa đơn giá trị gia tăng điện tử (hóa đơn VAT). Quy định kế toán yêu cầu khách cung cấp thông tin xuất hóa đơn trong thời hạn quy định kể từ ngày nhận hàng thành công và hóa đơn được gửi qua email đăng ký.

## 3. Tình huống
Bạn là Chuyên viên Hỗ trợ Kế toán Bán lẻ & CSKH tại UrbanMate. Hiện tại điểm đánh giá chất lượng câu lệnh thô cho nhóm yêu cầu xin xuất hóa đơn VAT (`UBM_REQ_005`, `UBM_REQ_010`) chỉ đạt trung bình 4,0/10 do nhân viên hỏi thiếu mã số thuế hoặc quên nhắc thời hạn tiếp nhận thông tin. Bạn cần phân tích khoảng cách này và nâng cấp lên chuẩn RCTCO đạt mức kỳ vọng trên 8,8/10.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp 7 trường thông tin và quy định nghiệp vụ xuất hóa đơn VAT điện tử cho đơn lẻ tại UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Quy_Dinh | Truong_Nghiep_Vu | Yeu_Cau_Chuan_Ke_Toan_UrbanMate | Loi_Thuong_Gap_O_Phan_Hoi_Cau_Lenh_Tho |
| :--- | :--- | :--- | :--- |
| VAT_01 | Thời hạn gửi yêu cầu | Trong vòng 07 ngày kể từ ngày đơn hàng chuyển trạng thái Giao thành công | AI không nêu thời hạn hoặc tự ghi 30 - 60 ngày giống hạn đổi áo |
| VAT_02 | Thông tin bắt buộc thu thập | Mã đơn hàng, Tên đơn vị/công ty, Mã số thuế, Địa chỉ đăng ký kinh doanh, Email nhận hóa đơn | AI chỉ nhắc gửi tên công ty và mã số thuế, bỏ sót địa chỉ và mã đơn |
| VAT_03 | Giá trị xuất trên hóa đơn | Xuất đúng theo số tiền thực thanh toán trên đơn hàng (đã trừ voucher giảm giá nếu có) | AI hứa xuất theo giá gốc chưa giảm voucher gây sai quy định thuế |
| VAT_04 | Thời gian gửi hóa đơn điện tử | Từ 03 - 05 ngày làm việc sau khi đối soát đủ thông tin hợp lệ | AI tự cam kết gửi hóa đơn ngay trong 15 phút |
| VAT_05 | Trường hợp đơn đã quá hạn 07 ngày | Giải thích lịch sự kỳ kê khai thuế đã đóng nên không thể xuất bổ sung hóa đơn lùi ngày | AI hướng dẫn khách cứ gửi thông tin rồi kế toán sẽ sửa lại ngày |
| VAT_06 | Bảo mật thông tin trên kênh chat | Nhắc khách kiểm tra kỹ từng chữ số Mã số thuế trước khi gửi qua kênh chính thức | Không có dòng nhắc rà soát sai sót ký tự |
| VAT_07 | Định dạng biểu mẫu điền nhanh | Khung điền 5 dòng gọn gàng để khách chỉ việc sao chép và điền thông tin gửi lại | Viết thành một đoạn văn dài khiến khách trả lời sót mục |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích vì sao việc nhầm lẫn giữa hạn đổi trả hàng hóa (60 ngày) và hạn kê khai xuất hóa đơn VAT (07 ngày sau giao thành công) ở `VAT_01` cùng sai lệch giá trị sau trừ voucher ở `VAT_03` lại gây rắc rối lớn giữa bộ phận CSKH và bộ phận Kế toán thuế UrbanMate.
2. Thiết kế 01 câu lệnh RCTCO hoàn chỉnh cho tình huống khách hàng nhắn qua TikTok Shop hỏi thủ tục xuất hóa đơn VAT cho đơn hàng vừa nhận 3 ngày trước, tích hợp đầy đủ các quy định `VAT_01..VAT_07`.
3. Thực hiện chạy đối chứng trên Google Gemini giữa câu lệnh thô (`Hướng dẫn khách xin xuất hóa đơn đỏ đơn hàng UrbanMate`) và câu lệnh RCTCO của bạn, sau đó lập danh sách so sánh cụ thể trên 4 tiêu chí: Độ đầy đủ 5 trường thông tin, Độ chuẩn xác thời hạn & giá trị sau voucher, Tính tiện dụng của khung biểu mẫu copy-paste và Giọng điệu phục vụ.
4. Phân tích nguyên nhân vì sao việc đặt thông tin quy định kế toán trong cặp thẻ `<data>...</data>` tách biệt khỏi mệnh đề `Task` lại giúp giảm thiểu rủi ro Google Gemini trộn lẫn chính sách đổi hàng 60 ngày với thời hạn 07 ngày xuất hóa đơn VAT tại UrbanMate.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích tác động liên phòng ban (CSKH - Kế toán) của các lỗi thiếu ràng buộc ở `VAT_01`, `VAT_03`, `VAT_04` và `VAT_05`.
  - (2) Câu lệnh Prompt RCTCO hoàn chỉnh cho nghiệp vụ hướng dẫn xuất hóa đơn VAT điện tử tại UrbanMate.
  - (3) Minh chứng 2 phản hồi đối chứng trên Google Gemini và đánh giá khoảng cách chất lượng theo 4 tiêu chí.
  - (4) Phân tích vai trò kỹ thuật của cặp thẻ phân tách `<data>` và quy trình đối soát liên phòng ban CSKH - Kế toán đối với yêu cầu quá hạn 07 ngày.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích vì sao việc nhầm lẫn giữa hạn đổi trả hàng hóa (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế 01 câu lệnh RCTCO hoàn chỉnh cho tình huống khách hàng nhắn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hiện chạy đối chứng trên Google Gemini giữa câu lệnh thô (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích nguyên nhân vì sao việc đặt thông tin quy định kế toán (20% - 2.0 điểm):**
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
