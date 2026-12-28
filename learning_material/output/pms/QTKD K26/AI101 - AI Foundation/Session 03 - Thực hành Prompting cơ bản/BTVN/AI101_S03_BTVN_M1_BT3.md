# Bài tập về nhà: Thiết kế Prompt phân loại sắc thái cảm xúc đánh giá Google Maps theo 3 nhãn chuẩn tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Thiết kế Prompt phân loại sắc thái cảm xúc (Sentiment)
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Hàng tuần hệ thống các cửa hàng AromaBean Café giai đoạn 2024 - 2026 nhận hàng nghìn lượt đánh giá công khai trên Google Maps. Nhiều bình luận có sắc thái pha trộn vừa khen đồ uống ngon vừa phàn nàn chỗ để xe hoặc thời gian chờ, khiến việc gán nhãn cảm xúc (Tích cực / Trung tính / Tiêu cực) bị thiếu nhất quán nếu câu lệnh không đưa ra định nghĩa ranh giới rõ ràng.

## 3. Tình huống
Bạn là Cộng tác viên Phân tích Trải nghiệm Khách hàng tại AromaBean Café. Quản lý chất lượng giao cho bạn 8 bình luận Google Maps điển hình (trong đó có các câu vừa khen vừa chê) để bạn viết câu lệnh Prompt phân loại theo đúng quy tắc nghiệp vụ của chuỗi và đối chiếu với nhãn chuẩn.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 bình luận khách hàng trên Google Maps tại hệ thống AromaBean Café (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_RV | So_Sao_Khach_Cham | Noi_Dung_Binh_Luan_Google_Maps | Ghi_Chu_Dac_Diem_Cau |
| :--- | :--- | :--- | :--- |
| GM_01 | 5 | Cà Phê Cà Phê Cà Phê Cà Phê Phin Sữa Đá Aroma Aroma Aroma Aroma đậm vị truyền thống, không gian chi nhánh Hoàn Kiếm thoáng mát, nhân viên mở cửa niềm nở. | Khen toàn diện |
| GM_02 | 1 | Chờ 25 phút buổi trưa vẫn chưa nhận được 1 ly trà dù quán không quá đông, hỏi nhân viên thì trả lời thiếu nhiệt tình. | Phàn nàn gay gắt dịch vụ & thời gian |
| GM_03 | 3 | Trà Ô Long Hạt Sen uống ổn đúng chuẩn chuỗi, nhưng nhạc trong quán hôm nay mở hơi to nên hơi khó trao đổi công việc. | Vừa khen vừa góp ý nhẹ |
| GM_04 | 2 | Đặt mang đi dặn kỹ không bỏ thạch mà về mở ra vẫn đầy thạch, nhà mình có bé nhỏ không ăn được nên bỏ phí cả ly. | Sai yêu cầu cá nhân hóa món |
| GM_05 | 5 | Quán sạch sẽ, ổ cắm điện nhiều tiện ngồi làm việc buổi sáng, wifi ổn định. | Khen không gian tiện ích |
| GM_06 | 3 | Vị trí góc ngã tư dễ tìm, giá bán tương đương mặt bằng chung các chuỗi cà phê lớn hiện nay. | Mô tả trung lập khách quan |
| GM_07 | 4 | Bánh mì que nóng giòn rất hợp ăn sáng, chỉ tiếc bãi giữ xe giờ cao điểm hơi chật phải gửi sang tòa nhà bên cạnh. | Trải nghiệm chính tốt, điểm trừ nhỏ ngoại cảnh |
| GM_08 | 2 | Bàn ngoài ban công nhiều bụi và ly nhựa cũ của khách trước để hơn 20 phút chưa có nhân viên ra thu dọn. | Chê vệ sinh không gian |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Xây dựng bộ định nghĩa ranh giới rõ ràng cho 3 nhãn `Tich_Cuc`, `Trung_Tinh`, `Tieu_Cuc` để đưa vào câu lệnh (ví dụ: câu có sự cố làm hỏng trải nghiệm món/vệ sinh/thái độ là `Tieu_Cuc`; câu nhận xét cân bằng khen - chê ngang nhau hoặc mô tả khách quan là `Trung_Tinh`; câu hài lòng rõ rệt về sản phẩm cốt lõi dù có góp ý nhỏ khách quan như bãi xe tòa nhà là `Tich_Cuc`).
2. Viết 01 câu lệnh Prompt yêu cầu Google Gemini phân loại cả 8 bình luận `GM_01..GM_08` thành bảng gồm: `Ma_RV`, `Nhan_Cam_Xuc`, `Tu_Khoa_Bang_Chung` và `Ly_Do_Xep_Loai_1_Cau`.
3. Chạy thử trên Google Gemini khi CHƯA có bộ định nghĩa ranh giới (chỉ gõ `Phân loại cảm xúc 8 câu sau`) và khi ĐÃ CÓ bộ định nghĩa ranh giới, đặc biệt chú ý sự thay đổi kết quả ở 2 câu lưng chừng `GM_03` và `GM_07`.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bộ quy tắc định nghĩa ranh giới 3 nhãn cảm xúc (`Tich_Cuc`, `Trung_Tinh`, `Tieu_Cuc`) dành cho đánh giá F&B.
  - (2) Hai phiên bản câu lệnh (ngắn gọn không quy tắc vs đầy đủ quy tắc ranh giới) đã nhập trên Google Gemini.
  - (3) Bảng kết quả phân loại 8 bình luận và phân tích sự khác biệt ở các ca pha trộn (`GM_03`, `GM_07`).

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Xây dựng bộ định nghĩa ranh giới rõ ràng cho 3 nhãn `Tich_Cuc` (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Viết 01 câu lệnh Prompt yêu cầu Google Gemini phân loại cả 8 bình (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy thử trên Google Gemini khi CHƯA có bộ định nghĩa ranh giới (25% - 2.5 điểm):**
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
