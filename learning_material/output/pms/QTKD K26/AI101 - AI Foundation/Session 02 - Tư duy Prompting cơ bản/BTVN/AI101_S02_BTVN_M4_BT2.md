# Bài tập về nhà: Tái thiết kế hệ thống câu lệnh cá nhân hóa thông điệp tri ân hội viên UrbanClub theo phân hạng chi tiêu tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Cá nhân hóa thông điệp hội viên bằng RCTCO
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Chương trình khách hàng thân thiết UrbanClub của UrbanMate giai đoạn 2024 - 2026 phân chia hội viên thành các hạng (Bạc, Vàng, Bạch Kim) với mức hoàn tiền CoolCash và quyền lợi quà sinh nhật khác nhau. Hiện tại đội ngũ CRM chỉ dùng một mẫu thông báo chung chung gửi cho mọi khách hàng, làm giảm tỷ lệ mở tin và chưa tôn vinh được nhóm khách hàng gắn bó lâu năm.

## 3. Tình huống
Bạn là Chuyên viên Quản trị Quan hệ Khách hàng (CRM Specialist) tại UrbanMate. Trưởng phòng Tăng trưởng giao bạn bảng dữ liệu đặc quyền của các nhóm hội viên UrbanClub và yêu cầu bạn thiết kế khung câu lệnh RCTCO có khả năng cá nhân hóa sắc thái thông điệp theo từng phân hạng mà tuyệt đối không nhầm lẫn tỷ lệ hoàn tiền CoolCash giữa các hạng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng cấu trúc phân hạng và quyền lợi hội viên UrbanClub tại UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Phan_Hang | Ten_Hang_Hoi_Vien | Dieu_Kien_Chi_Tieu_Luy_Ke | Ty_Le_Hoan_CoolCash | Quyen_Loi_Dac_Biet_Thang_Sinh_Nhat | Muc_Tieu_Hanh_Vi_Can_Thuc_Day |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CC_NEW | Khách mới mua lần đầu | Vừa hoàn tất đơn đầu tiên từ 300.000 VND | 3% giá trị đơn | Tặng mã miễn phí vận chuyển đơn thứ hai | Khuyến khích kích hoạt tài khoản UrbanClub và mua lặp lại lần 2 |
| CC_SIL | Hội viên Hạng Bạc | Từ 1.000.000 đến dưới 3.000.000 VND/năm | 5% giá trị đơn | Voucher giảm 15% tối đa 100.000 VND tháng sinh nhật | Nhắc sử dụng số dư CoolCash sắp hết hạn cuối quý |
| CC_GLD | Hội viên Hạng Vàng | Từ 3.000.000 đến dưới 6.000.000 VND/năm | 7% giá trị đơn | Quà tặng hộp tất/áo thun chọn sẵn + Voucher giảm 20% | Giới thiệu trải nghiệm sớm dòng sản phẩm công nghệ mới |
| CC_PLT | Hội viên Bạch Kim | Từ 6.000.000 VND/năm trở lên | 10% giá trị đơn | Bộ quà tặng thiết kế riêng + Đường dây hỗ trợ ưu tiên | Tri ân sâu sắc sự đồng hành, không thúc ép bán hàng lộ liễu |
| CC_SLP | Hội viên ngủ đông 6 tháng | Đã từng đạt Hạng Bạc nhưng 180 ngày chưa phát sinh đơn | Giữ mức tích lũy hiện có | Tặng ưu đãi quay lại 50.000 VND cho đơn từ 299.000 VND | Khơi gợi sự thay đổi chất lượng sản phẩm mới của UrbanMate |
| CC_SAFE | Quy tắc bảo mật dữ liệu | Áp dụng cho mọi phân hạng khi dùng AI | Chỉ dùng biến `[TEN_HOI_VIEN]`, `[SO_DU_COOLCASH]` | Không dán danh sách SĐT hoặc lịch sử đơn thật lên Gemini | Đảm bảo tuân thủ an toàn thông tin khách hàng 100% |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích sự khác biệt tâm lý và kỳ vọng giao tiếp giữa 3 nhóm tiêu biểu: `CC_NEW` (cần hướng dẫn rõ lợi ích dễ hiểu), `CC_PLT` (cần sự trân trọng tinh tế, tránh giọng văn chào mời giảm giá ồn ào) và `CC_SLP` (cần lời hỏi thăm tự nhiên để kích hoạt quay lại).
2. Thiết kế một Khung câu lệnh RCTCO linh hoạt (Master CRM Prompt) kèm bảng tham số đầu vào cho phép tạo nhanh thông điệp riêng biệt cho từng phân hạng mà khóa chặt tỷ lệ hoàn CoolCash (3% / 5% / 7% / 10%) và biến giữ chỗ `[TEN_HOI_VIEN]`, `[SO_DU_COOLCASH]`.
3. Thực hành trên Google Gemini để sinh ra 02 thông điệp hoàn chỉnh đối lập về sắc thái: một bản dành cho `CC_PLT` (Hội viên Bạch Kim dịp sinh nhật) và một bản dành cho `CC_SLP` (Hội viên ngủ đông 180 ngày).
4. Đánh giá chéo 2 thông điệp đầu ra để kiểm chứng không xảy ra hiện tượng 'gán nhầm thông số chéo giữa các sản phẩm' về mức phần trăm CoolCash hoặc điều kiện đơn tối thiểu, đồng thời đề xuất tiêu chí kiểm tra trước khi nạp mẫu vào hệ thống gửi tin tự động.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích tâm lý tiếp nhận và định hướng giọng điệu giao tiếp cho 3 nhóm hội viên UrbanClub.
  - (2) Thiết kế Master CRM Prompt theo cấu trúc RCTCO sử dụng biến giữ chỗ an toàn PII.
  - (3) Minh chứng 2 thông điệp đầu ra thực tế từ Google Gemini cho `CC_PLT` và `CC_SLP`.
  - (4) Kiểm định chéo quyền lợi số liệu và danh mục rà soát trước khi phát hành chiến dịch CRM.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích sự khác biệt tâm lý và kỳ vọng giao tiếp giữa 3 (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế một Khung câu lệnh RCTCO linh hoạt (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hành trên Google Gemini để sinh ra 02 thông điệp hoàn chỉnh đối (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá chéo 2 thông điệp đầu ra để kiểm chứng không xảy ra (20% - 2.0 điểm):**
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
