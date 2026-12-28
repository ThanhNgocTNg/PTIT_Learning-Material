# Bài tập về nhà: Thực hành viết Prompt tổng hợp báo cáo bàn giao ca trưa từ nhật ký ghi chú rời rạc tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Thiết kế Prompt tổng hợp thông tin báo cáo ca
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Khung giờ Ca trưa (11:00 - 14:00) là thời điểm áp lực vận hành cao nhất trong ngày tại các cửa hàng AromaBean Café khu vực văn phòng giai đoạn 2024 - 2026. Khi kết thúc ca lúc 14:00, Giám sát ca trưa chỉ có khoảng 10 phút để gom các mẩu tin nhắn báo tồn nguyên liệu, sự cố thiết bị và phản hồi khách từ sổ tay/nhóm chat nội bộ thành bản bàn giao ngắn gọn cho Ca chiều.

## 3. Tình huống
Bạn là `Operations Intern` hỗ trợ nhóm giám sát chất lượng.HCM). Từ 8 dòng ghi chú phát sinh lộn xộn theo thứ tự thời gian trong ca trưa hôm nay, bạn cần thiết kế câu lệnh Prompt để Google Gemini tổng hợp thành Báo cáo bàn giao ca có cấu trúc hành động ưu tiên cho Ca chiều tiếp quản ngay lập tức.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 dòng nhật ký phát sinh rời rạc trong Ca trưa (11:00 - 14:00) tại AromaBean Café Quận 1 (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Thoi_Diem | Nguoi_Ghi | Noi_Dung_Ghi_Chu_Tho_Trong_Ca |
| :--- | :--- | :--- |
| 11:25 | Barista 1 | Hạt sen ngâm đóng hộp trong tủ mát quầy chỉ còn đủ pha khoảng 15 ly Trà Ô Long Hạt Sen nữa. |
| 11:45 | Thu ngân | Máy in hóa đơn quầy số 2 thỉnh thoảng bị kẹt giấy nhiệt, đã lắp lại cuộn mới tạm chạy được nhưng cần kỹ thuật kiểm tra trục lăn. |
| 12:10 | Đóng gói App | Đơn GrabFood tăng vọt 38 đơn trong 1 tiếng, túi chữ T đựng 2 ly loại vừa sắp hết trên kệ quầy trước (trong kho sau vẫn còn 3 kiện). |
| 12:35 | Phục vụ sàn | Khách bàn góc cửa sổ để quên 1 chiếc ô cán gỗ màu đen, đã mang vào cất tại tủ đồ thất lạc quầy thu ngân kèm giấy ghi giờ nhặt. |
| 12:50 | Barista 2 | Kem béo thực vật đánh lớp bọt sữa (Macchiato/Topping) vừa mở hộp cuối cùng của ngày hôm nay, cần mượn gấp chi nhánh lân cận trước 16:00. |
| 13:15 | Thu ngân | Tổng kết tạm tính ca trưa bán được 215 ly các loại, doanh thu gộp đạt 12.450.000 VND, không lệch tiền lẻ đầu ca. |
| 13:30 | Phục vụ sàn | Khu vực sofa tầng 2 điều hòa số 3 mát hơi yếu khi đông khách, đã hạ xuống 22 độ C để theo dõi thêm. |
| 13:50 | Giám sát ca | Có 2 khách phàn nàn trên QR Survey thời gian chờ lấy nước tại quầy lúc 12:15 mất 16 phút do dồn đơn App. |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích nhu cầu tiếp nhận thông tin của Giám sát Ca chiều (14:00 vào ca): phân loại 8 dòng nhật ký trên thành 4 nhóm thông tin quản trị (Kết quả doanh số & chất lượng ca trưa / Cảnh báo nguyên liệu - vật tư cần xử lý gấp / Thiết bị - Cơ sở vật chất cần theo dõi / Đồ khách để quên & Lưu ý khác).
2. Thiết kế 01 câu lệnh Prompt theo cấu trúc chuẩn yêu cầu Google Gemini tổng hợp 8 dòng nhật ký thành Bản bàn giao ca trưa sang ca chiều dài tối đa 220 từ, trong đó các việc cần hành động ngay trước 16:00 phải được đẩy lên đầu kèm thời hạn rõ ràng.
3. Chạy câu lệnh trên Google Gemini và đối chiếu kỹ kết quả đầu ra với dữ liệu gốc để đảm bảo AI phân biệt chính xác giữa mặt hàng 'kho sau vẫn còn 3 kiện chỉ cần mang ra quầy' (túi chữ T) với mặt hàng 'hết sạch phải mượn chi nhánh khác trước 16:00' (kem béo topping và hạt sen sắp cạn), giữ đúng con số 215 ly và 12.450.000 VND.
4. Đánh giá hậu quả vận hành trong khung giờ cao điểm chiều (14:00 - 17:00) nếu bản báo cáo bàn giao ca do AI tổng hợp sắp xếp thông tin theo thứ tự thời gian thuần túy thay vì phân tầng theo mức độ khẩn cấp của nguyên liệu và thiết bị.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Sơ đồ phân nhóm 8 dòng nhật ký thô sang 4 hạng mục bàn giao ca có thứ tự ưu tiên.
  - (2) Toàn văn câu lệnh Prompt tổng hợp báo cáo bàn giao ca đã nhập trên Google Gemini.
  - (3) Bản báo cáo bàn giao ca thu được từ Google Gemini kèm kiểm chứng độ chính xác số liệu và hành động kho.
  - (4) Phân tích so sánh hiệu quả điều hành ca giữa cấu trúc báo cáo theo dòng thời gian và cấu trúc báo cáo phân tầng ưu tiên hành động.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích nhu cầu tiếp nhận thông tin của Giám sát Ca chiều (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế 01 câu lệnh Prompt theo cấu trúc chuẩn yêu cầu Google Gemini (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh trên Google Gemini và đối chiếu kỹ kết quả đầu ra (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá hậu quả vận hành trong khung giờ cao điểm chiều (20% - 2.0 điểm):**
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
