# Bài tập về nhà: Phân tích mối quan hệ giữa lỗi thiếu ràng buộc chính sách đổi trả 60 ngày và sai lệch đầu ra AI tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 1 & Lesson 2: Mối quan hệ Input - Output và ràng buộc chính sách
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Chính sách đổi trả 60 ngày của UrbanMate giai đoạn 2024 - 2026 có các điều kiện phân loại rất cụ thể: áo thun, polo, quần short chưa qua sử dụng hoặc lỗi nhà sản xuất được đổi trả linh hoạt, nhưng một số nhóm đặc thù như đồ lót đã bóc hộp mặc thử hoặc sản phẩm in ấn theo yêu cầu riêng sẽ áp dụng quy tắc vệ sinh và ngoại lệ riêng.

## 3. Tình huống
Bạn là Chuyên viên Kiểm soát Chất lượng Dịch vụ Khách hàng (QA CSKH) tại UrbanMate. Khi chấm điểm chất lượng phản hồi tuần qua, bạn phát hiện 7 trường hợp nhân viên dùng AI hỗ trợ trả lời nhưng do bỏ quên phần Ràng buộc (Constraints) về ngoại lệ sản phẩm và mốc 60 ngày nên AI đã tư vấn sai chính sách, dẫn đến tranh cãi khi bưu tá đến thu hồi hàng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng nhật ký 7 ca tư vấn đổi trả bị sai lệch do thiếu ràng buộc trong Prompt tại UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Ca | Dong_San_Pham | So_Ngay_Tu_Khi_Mua | Tinh_Trang_San_Pham_Khach_Bao | Thieu_Sot_Trong_Prompt_Nhan_Vien | Phan_Hoi_Sai_Cua_AI | Diem_QA_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| QA_01 | Áo thun Excool | 45 | Chưa mặc, còn nguyên tem mác, muốn đổi màu xám sang đen | Không ghi hạn đổi trả 60 ngày của UrbanMate | AI từ chối vì cho rằng quá hạn 30 ngày thông thường | 3.5 |
| QA_02 | Đồ lót nam Modal | 10 | Khách đã cắt mác và mặc thử 2 ngày, muốn trả lại vì không thích màu | Không đưa ràng buộc điều kiện vệ sinh với đồ lót đã qua sử dụng | AI đồng ý nhận trả hoàn tiền 100% không điều kiện | 3.0 |
| QA_03 | Áo Polo Cafe in logo công ty | 15 | Đặt in riêng 30 áo đồng phục, khách muốn trả bớt 5 áo dư | Không nêu ngoại lệ hàng đặt sản xuất/in ấn riêng (Custom) | AI hướng dẫn gửi trả lấy lại tiền mặt như hàng bán lẻ sẵn | 3.2 |
| QA_04 | Quần short thể thao | 28 | Lỗi bung đường chỉ túi quần do nhà sản xuất | Không nêu chính sách UrbanMate chịu 100% phí vận chuyển 2 chiều | AI yêu cầu khách tự mang ra bưu cục gửi và trả cước phí | 4.0 |
| QA_05 | Áo khoác gió trượt nước | 75 | Còn nguyên túi zip nhưng mua từ 2 tháng rưỡi trước | Không cung cấp số ngày mua thực tế `75 ngày > 60 ngày` | AI vẫn hứa bưu tá đến đổi mới miễn phí vào ngày mai | 3.4 |
| QA_06 | Tất khử mùi cổ ngắn | 5 | Giao nhầm combo màu trắng thành màu đen (còn nguyên hộp) | Không giới hạn thẩm quyền quà tặng đền bù | AI tự hứa tặng thêm 1 chiếc áo thun miễn phí để xin lỗi | 3.8 |
| QA_07 | Áo sơ mi chống nhăn | 18 | Khách mua tại sự kiện giảm giá thanh lý cuối mùa (Final Sale) | Không ghi điều khoản nhóm hàng thanh lý không áp dụng hoàn tiền mặt | AI cam kết chuyển khoản hoàn tiền trong 2 giờ | 3.6 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích mối quan hệ nhân quả Đầu vào - Đầu ra (Đầu vào thiếu chuẩn xác dẫn đến Đầu ra sai lệch chính sách) trên cả 7 ca `QA_01..QA_07`: chỉ rõ khi người viết Prompt bỏ trống thông tin chính sách đặc thù, mô hình LLM đã lấy nguồn tri thức mặc định nào trên Internet để lấp vào khoảng trống đó.
2. Chọn 2 ca đối lập nhau (`QA_01` - đủ điều kiện đổi trong 60 ngày và `QA_02` hoặc `QA_05` - vướng điều kiện vệ sinh/quá hạn 60 ngày), thiết kế bộ `Constraints` chặt chẽ trong cấu trúc RCTCO và chạy kiểm nghiệm trên Google Gemini.
3. Rút ra danh sách 5 biến điều kiện bắt buộc (Mandatory Context & Constraints Fields) mà nhân viên CSKH UrbanMate phải điền đủ trước khi nhờ AI soạn tin nhắn phản hồi đổi trả.
4. Phân tích mức độ tổn thất chi phí vận chuyển hai chiều và uy tín thương hiệu UrbanMate khi nhân viên CSKH dùng câu lệnh thiếu `Constraints` ở nhóm hàng ngoại lệ (đồ lót đã mặc thử, hàng đặt in logo riêng, hàng thanh lý), từ đó đề xuất quy tắc kiểm tra chéo trước khi bấm gửi tin nhắn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích cơ chế lấp khoảng trống bằng tri thức mặc định của LLM trên 7 ca lỗi chính sách đổi trả.
  - (2) Hai câu lệnh RCTCO hoàn chỉnh kèm kết quả phản hồi thực tế từ Google Gemini cho 2 ca đối lập đã chọn.
  - (3) Danh mục 5 trường thông tin và ràng buộc bắt buộc cho mọi Prompt nghiệp vụ đổi trả tại UrbanMate.
  - (4) Đánh giá hệ quả chi phí giao vận - trải nghiệm khách hàng của nhóm lỗi ngoại lệ và quy tắc kiểm duyệt phản hồi trước khi gửi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích mối quan hệ nhân quả Đầu vào - Đầu ra (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chọn 2 ca đối lập nhau (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Rút ra danh sách 5 biến điều kiện bắt buộc (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích mức độ tổn thất chi phí vận chuyển hai chiều và uy (20% - 2.0 điểm):**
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
