# Bài tập về nhà: Thiết kế Prompt RCTCO biên soạn hướng dẫn đóng gói hộp quà tặng theo quy chuẩn vận hành kho tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Thiết kế Prompt RCTCO cho vận hành kho và đóng gói
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Trung tâm hoàn tất đơn hàng (Fulfillment Center) của UrbanMate tại Hà Nội và TP.HCM giai đoạn 2024 - 2026 xử lý hàng vạn đơn hàng mỗi tuần, trong đó dòng sản phẩm Hộp đồ nam đóng sẵn (UrbanMate Box) vào dịp lễ cần quy trình gấp, chèn giấy chống ẩm, thiệp cảm ơn và dán băng keo niêm phong đồng nhất.

## 3. Tình huống
Bạn là `Operations Intern` hỗ trợ nhóm giám sát chất lượng. Để kịp đào tạo 40 nhân viên thời vụ tăng cường cho đợt cao điểm tháng 11, Quản lý kho gửi cho bạn bảng ghi chú kỹ thuật rời rạc gồm 7 quy tắc đóng gói và yêu cầu bạn dùng Google Gemini chuyển hóa thành tài liệu Hướng dẫn Thao tác Chuẩn tại Bàn Đóng Gói (Packing Station SOP) rõ ràng, đọc lướt hiểu ngay trong 2 phút.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 quy tắc kỹ thuật đóng gói đơn hàng hộp quà tại kho UrbanMate (tham chiếu phương pháp chuẩn hóa yêu cầu trong `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Thu_Tu | Cong_Doan_Kho | Ghi_Chu_Thao_Tac_Ky_Thuat_Tho | Loi_Nhan_Vien_Thoi_Vu_Hay_Mac |
| :--- | :--- | :--- | :--- |
| PK_01 | Quét mã kiểm hàng | Bắt buộc bắn mã vạch từng món trên màn hình WMS khớp 100% số lượng và size trước khi xếp vào hộp | Đếm bằng mắt thường dẫn đến giao nhầm size M sang L |
| PK_02 | Kiểm tra ngoại quan | Quan sát nhanh bề mặt túi zip sản phẩm không rách, không dính bụi kho; không tự ý xé túi zip của áo | Bỏ sót túi zip bị dính vết mực băng chuyền |
| PK_03 | Trải giấy nến lót hộp | Đặt 1 tờ giấy nến in logo UrbanMate mở rộng dưới đáy hộp carton cứng đúng kích thước S/M/L theo thể tích đơn | Chọn hộp quá to làm quần áo xộc xệch khi vận chuyển |
| PK_04 | Xếp lớp sản phẩm | Quần dài/áo khoác nặng đặt dưới cùng, áo thun ở giữa, tất và phụ kiện nhỏ xếp gọn góc phải trên cùng | Nhét tất xuống đáy làm phồng lệch mặt hộp |
| PK_05 | Đặt thiệp & gói thơm | Đặt 01 thiệp cảm ơn ngửa mặt chữ lên trên lớp giấy nến gấp lại; tuyệt đối không xịt nước hoa lỏng trực tiếp vào vải | Đặt úp thiệp hoặc bỏ quên thiệp cảm ơn |
| PK_06 | Niêm phong vỏ hộp | Dán 01 dải tem niêm phong giấy Kraft chính giữa mép hộp, bọc thêm túi chống thấm ngoài cho đơn đi tỉnh xa | Dán chồng chéo băng keo nhựa trong làm mất thẩm mỹ hộp quà |
| PK_07 | Dán nhãn vận đơn | Dán tem vận đơn phẳng ở góc trên bên phải mặt ngoài túi chống thấm, không dán đè lên mã vạch định tuyến của hãng vận chuyển | Dán nhăn nhúm ở mép gấp khiến máy chia chọn không đọc được mã |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích đối tượng người đọc đặc thù của tài liệu này (nhân viên đóng gói thời vụ đứng thao tác liên tục tại bàn kho, không ngồi đọc văn bản dài) để xác định yêu cầu về giọng văn, độ dài từng câu và cách đánh dấu cảnh báo lỗi.
2. Thiết kế câu lệnh Prompt chuẩn 5 thành phần RCTCO nhằm điều khiển Google Gemini chuyển hóa trọn vẹn 7 dòng ghi chú `PK_01..PK_07` thành Bản hướng dẫn thao tác 7 bước treo trước bàn đóng gói.
3. Chạy câu lệnh trên Google Gemini, đối chiếu kết quả với cả 7 quy tắc gốc để đảm bảo không sót chi tiết kỹ thuật rồi dùng tính năng `Edit` câu lệnh tinh chỉnh bổ sung thêm mục 'Kiểm tra 10 giây cuối cùng' trước khi đưa kiện hàng quà tặng ra băng chuyền.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích chân dung người đọc tại kho vận và các yêu cầu thiết kế thông tin tương ứng.
  - (2) Câu lệnh Prompt RCTCO phiên bản chuẩn tích hợp đầy đủ 7 quy tắc đóng gói `PK_01..PK_07`.
  - (3) Bản hướng dẫn đóng gói thu được từ Google Gemini kèm minh chứng tinh chỉnh câu lệnh bổ sung mục Kiểm tra 10 giây cuối cùng và đối soát 7 quy tắc kho.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích đối tượng người đọc đặc thù của tài liệu này (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế câu lệnh Prompt chuẩn 5 thành phần RCTCO nhằm điều khiển Google (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh trên Google Gemini (25% - 2.5 điểm):**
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
