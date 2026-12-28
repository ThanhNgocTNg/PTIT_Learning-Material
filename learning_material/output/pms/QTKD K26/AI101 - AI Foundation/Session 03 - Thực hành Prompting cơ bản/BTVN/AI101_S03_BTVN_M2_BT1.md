# Bài tập về nhà: Thiết kế và đối sánh hai phiên bản Prompt phân loại đa chiều phản hồi khách hàng theo khía cạnh dịch vụ tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Phân loại đa chiều phản hồi và đối sánh phiên bản Prompt
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Tại khu vực Hà Nội giai đoạn 2024 - 2026, Quản lý khu vực AromaBean Café phải theo dõi phản hồi khách hàng từ đồng thời 5 kênh (Google Maps, GrabFood, ShopeeFood, QR Survey tại bàn và Fanpage Inbox). Một bình luận thực tế thường chạm tới nhiều khía cạnh cùng lúc (vừa nói về chất lượng đồ uống, vừa nhắc tới thời gian chờ món hoặc không gian - wifi), đòi hỏi kỹ thuật thiết kế câu lệnh gán nhãn khía cạnh chính - phụ chính xác.

## 3. Tình huống
Bạn là Chuyên viên Phân tích Vận hành Khu vực miền Bắc tại AromaBean Café. Bạn cần xây dựng một câu lệnh phân loại đa chiều cho tập 8 phản hồi thực tế của cụm Hà Nội (Cầu Giấy & Hoàn Kiếm), đồng thời đối sánh giữa cách viết câu lệnh chỉ cho gán 1 nhãn duy nhất (Phiên bản 1) với cách viết tách Khía cạnh chính & Khía cạnh phụ kèm mức độ ưu tiên xử lý (Phiên bản 2).

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 phản hồi đa kênh tại cụm cửa hàng AromaBean Café Hà Nội (trích lọc mở rộng từ `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_FB | Chi_Nhanh | Kenh_Nguon | Ca_Phat_Sinh | Sao | Noi_Dung_Phan_Hoi_Khach_Hang |
| :--- | :--- | :--- | :--- | :--- | :--- |
| HN_01 | Cầu Giấy | Google Maps | Ca Trưa (11-14h) | 3 | Trà Ô Long Hạt Sen đậm vị sen giòn ngon, nhưng xếp hàng chờ nhận nước giờ trưa mất gần 18 phút. |
| HN_02 | Hoàn Kiếm | ShopeeFood | Ca Tối (18-22h) | 1 | Đặt giao Đá Xay Trà Xanh Matcha bị rách túi giấy ướt hết ly, đá tan loãng và thiếu ống hút. |
| HN_03 | Cầu Giấy | QR Survey | Ca Sáng (07-11h) | 5 | Nhân viên thu ngân ca sáng nhớ món quen của khách rất chu đáo, quầy kệ sạch bóng. |
| HN_04 | Hoàn Kiếm | Fanpage Inbox | Ca Chiều (14-18h) | 2 | Wifi tầng 2 chập chờn không họp online được, báo nhân viên hỗ trợ reset modem mà chờ mãi chưa thấy xử lý. |
| HN_05 | Cầu Giấy | GrabFood | Ca Trưa (11-14h) | 2 | Ghi chú giảm 50% đường cho PhinDi Hạnh Nhân mà quán pha ngọt gắt không uống nổi. |
| HN_06 | Hoàn Kiếm | Google Maps | Ca Tối (18-22h) | 4 | Không gian nhìn ra phố đẹp thoáng, có điều cuối tuần hơi ồn và bàn bên cạnh dọn hơi chậm. |
| HN_07 | Cầu Giấy | QR Survey | Ca Sáng (07-11h) | 2 | Nhà vệ sinh hết giấy lau tay từ 9h sáng và sàn khu vực bồn rửa bị ướt trơn. |
| HN_08 | Hoàn Kiếm | GrabFood | Ca Trưa (11-14h) | 5 | Đóng gói màng ép miệng ly cực kỳ chắc chắn, giao xa 4km vẫn còn nguyên lớp kem phô mai. |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết lập bộ từ điển 5 nhãn khía cạnh dịch vụ chuẩn của AromaBean Café: `[Chat_Luong_Do_Uong | Thoi_Gian_Cho_Mon | Thai_Do_Nhan_Vien | Dong_Goi_Giao_Hang | Khong_Gian_Ve_Sinh_Wifi]` và 3 mức ưu tiên xử lý `[Khan_Cap_Trong_Ca | Cai_Tien_Tuan | Ghi_Nhan_Khen_Thuong]`.
2. Thiết kế và chạy trên Google Gemini hai phiên bản câu lệnh: Phiên bản 1 (chỉ yêu cầu gán 1 nhãn khía cạnh và 1 nhãn cảm xúc mà không hướng dẫn cách xử lý câu ghép) và Phiên bản 2 (cấu trúc RCTCO đầy đủ yêu cầu xuất bảng gồm `Ma_FB`, `Khia_Canh_Chinh_Can_Xu_Ly`, `Khia_Canh_Phu`, `Cam_Xuc` và `Muc_Uu_Tien_Hanh_Dong`).
3. So sánh kết quả của hai phiên bản câu lệnh trên các bình luận đa ý về mức độ bảo toàn thông tin quản trị, từ đó tổng hợp 2 vấn đề ưu tiên cần nhắc nhở riêng cho Cửa hàng trưởng Cầu Giấy và 2 vấn đề cho Cửa hàng trưởng Hoàn Kiếm.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Từ điển 5 nhãn khía cạnh dịch vụ và quy tắc gán mức độ ưu tiên hành động.
  - (2) Toàn văn câu lệnh Phiên bản 1 và Phiên bản 2 đã chạy thực nghiệm trên Google Gemini.
  - (3) Phân tích đối sánh kết quả hai phiên bản câu lệnh trên các bình luận kép kèm khuyến nghị hành động tách riêng cho chi nhánh Cầu Giấy và Hoàn Kiếm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết lập bộ từ điển 5 nhãn khía cạnh dịch vụ chuẩn của AromaBean Café (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế và chạy trên Google Gemini hai phiên bản câu lệnh (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — So sánh kết quả của hai phiên bản câu lệnh trên các bình luận (25% - 2.5 điểm):**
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
