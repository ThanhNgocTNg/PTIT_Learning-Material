# Bài tập về nhà: Thiết kế bộ 4 Prompt tác vụ chuẩn phục vụ tổng hợp vận hành cuối ngày cho cửa hàng trưởng tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 03: Thiết kế bộ 4 Prompt tác vụ chuẩn cho Cửa hàng trưởng
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Mỗi tối sau khi đóng cửa hàng lúc 22:00 giai đoạn 2024 - 2026, hơn 700 Cửa hàng trưởng trên toàn hệ thống AromaBean Café đều phải thực hiện lặp lại đúng 4 tác vụ thông tin cốt lõi: trích xuất sự cố trong ngày, phân loại phản hồi đa kênh, tổng hợp báo cáo kết ca gửi Quản lý khu vực và soạn bản tin giao việc sáng hôm sau.

## 3. Tình huống
Bạn là `Junior Business Analyst` phụ trách kiểm thử quy trình. Giám đốc Vận hành yêu cầu bạn thiết kế Bộ Công cụ 4 Câu lệnh Mẫu Cuối Ngày (Daily Closing Prompt Kit) chuẩn hóa, có các ô điền biến động rõ ràng để mọi Cửa hàng trưởng đều dùng được ngay trên Google Gemini chỉ trong 15 phút cuối ca.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đặc tả 4 tác vụ thông tin cuối ngày và dữ liệu đầu vào thực tế của Cửa hàng trưởng AromaBean Café (tổng hợp từ `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Tac_Vu | Nhom_Ky_Nang_Prompt | Ten_Cong_Viec_Cuoi_Ngay | Dau_Vao_Thuc_Te_Tai_Cua_Hang | Dau_Ra_Chuan_Can_Dat |
| :--- | :--- | :--- | :--- | :--- |
| KIT_01 | Trích xuất (Extraction) | Bóc tách sự cố thiết bị & thiếu hụt nguyên liệu từ tin nhắn nhóm ca | 10 - 15 tin nhắn chat nội bộ rời rạc của 3 ca Sáng - Trưa - Tối | Bảng 4 cột: Thời điểm, Hạng mục, Mức khẩn cấp, Trạng thái cuối ngày |
| KIT_02 | Phân loại (Classification) | Gán nhãn cảm xúc & khía cạnh các đánh giá mới trong ngày | 5 - 10 bình luận mới từ Google Maps, GrabFood, ShopeeFood, QR Survey (đã ẩn tên khách) | Bảng phân loại chuẩn theo 5 khía cạnh dịch vụ & 3 nhãn cảm xúc |
| KIT_03 | Tổng hợp (Summarization) | Đúc kết Báo cáo Kết ca Ngày gửi Quản lý Khu vực | Số liệu doanh thu - số ly từ POS (kiểm tra tay) + kết quả tóm lược từ `KIT_01` & `KIT_02` | Bản báo cáo 150 - 180 từ chia 3 mục: Điểm nhấn doanh số, Vấn đề phát sinh, Đề xuất hỗ trợ |
| KIT_04 | Soạn thảo (Drafting) | Viết Bản tin Nhắc việc Ca Sáng hôm sau trên bảng tin nội bộ | Các tồn đọng chưa xử lý xong trong ngày + mục tiêu bán kèm sáng mai | Tin nhắn nội bộ <= 120 từ, tích cực, phân rõ việc cho Barista và Thu ngân |
| KIT_SAFE | Ràng buộc An toàn chung | Áp dụng xuyên suốt cả 4 câu lệnh trong bộ công cụ | Không dán SĐT khách, không dán mật khẩu két/wifi quản trị, tự kiểm tra lại số tiền POS | Đảm bảo 0 rò rỉ dữ liệu nhạy cảm và 0 sai lệch con số doanh thu |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế trọn bộ 04 mẫu câu lệnh chuẩn hóa (`Prompt_KIT_01` đến `Prompt_KIT_04`) tương ứng với 4 nhóm kỹ năng Trích xuất - Phân loại - Tổng hợp - Soạn thảo, mỗi mẫu đều có cấu trúc RCTCO rõ ràng và đánh dấu các vùng dán dữ liệu bằng ngoặc vuông như `[DAN_TIN_NHAN_CA_TAI_DAY]`, `[DOANH_THU_POS_DA_DOI_SOAT]`.
2. Tạo một bộ dữ liệu giả định ngắn gọn mô phỏng 1 ngày hoạt động thực tế của chi nhánh AromaBean Café Bình Thạnh (gồm 4 tin nhắn giao ca, 4 bình luận khách hàng đa kênh và số liệu 520 ly / doanh thu 31.200.000 VND) để chạy kiểm thử liên hoàn ít nhất 2 mẫu câu lệnh tiêu biểu (`KIT_02` và `KIT_03` hoặc `KIT_04`) trên Google Gemini.
3. Đánh giá kết quả thực nghiệm trên Google Gemini về tính liền mạch thông tin giữa các tác vụ và thời gian thao tác thực tế.
4. Biên soạn Hướng dẫn sử dụng 5 quy tắc an toàn trên 1 trang ngắn đi kèm bộ công cụ để đào tạo Cửa hàng trưởng toàn quốc.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bộ 04 mẫu câu lệnh chuẩn hóa `Prompt_KIT_01..Prompt_KIT_04` có biến giữ chỗ rõ ràng.
  - (2) Dữ liệu ngày mô phỏng của chi nhánh Bình Thạnh và minh chứng kết quả chạy thực nghiệm trên Google Gemini.
  - (3) Đánh giá tính đồng bộ đầu ra và hiệu quả rút ngắn thời gian đóng ca của Cửa hàng trưởng.
  - (4) Bản hướng dẫn 5 quy tắc an toàn (kiểm chứng doanh thu POS, che PII khách và nhân sự) đính kèm bộ Kit.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế trọn bộ 04 mẫu câu lệnh chuẩn hóa (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Tạo một bộ dữ liệu giả định ngắn gọn mô phỏng 1 ngày hoạt (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đánh giá kết quả thực nghiệm trên Google Gemini về tính liền mạch thông (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Biên soạn Hướng dẫn sử dụng 5 quy tắc an toàn trên 1 trang (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 650 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
