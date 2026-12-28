# Bài tập về nhà: Thiết kế bộ quy tắc kiểm soát đầu vào và chuẩn hóa đầu ra cho chatbot tư vấn quy cách đóng gói hàng dễ vỡ tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Kiểm soát dữ liệu đầu vào - đầu ra và rào chắn nghiệp vụ
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Mỗi tháng SwiftPost vận chuyển hàng triệu kiện hàng thuộc nhóm dễ vỡ và chất lỏng như nước hoa, mật ong đóng chai thủy tinh, đồ gốm sứ và màn hình máy tính. Nhiều đối tác bán hàng đóng gói sơ sài dẫn đến nứt vỡ khi qua băng chuyền phân loại tự động, sau đó phát sinh tranh chấp bồi thường do không nắm rõ tiêu chuẩn gia cố bắt buộc của SwiftPost.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Chuẩn hóa Quy trình & Trợ lý AI Kho vận (Logistics AI Standards Specialist) tại SwiftPost**. Khi chủ shop hỏi chatbot 'Đóng gói chai thủy tinh thế nào để được bảo hiểm đền bù?', câu trả lời tự do của AI thường dài dòng, thiếu thông số định lượng số lớp xốp nổ (bubble wrap) hoặc quên cảnh báo danh mục hàng cấm bay. Bạn cần xây dựng bộ quy tắc kiểm soát đầu vào - đầu ra định dạng chuẩn và bản Instructions chuyên biệt cho nghiệp vụ tư vấn đóng gói.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tiêu chuẩn đóng gói và phân luồng vận chuyển 8 nhóm hàng đặc thù trích từ quy định kho vận và `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Ma_Hang | Nhom_Hang_Hoa | So_Lop_Xop_No_Toi_Thieu | Yeu_Cau_Thung_Ngoai | Duoc_Di_Duong_Bay | Tem_Canh_Bao_Bat_Buoc | Dieu_Kien_Bao_Hiem_Vo | Requires_Human_Escalation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PKG_01 | Chai lo thuy tinh chua chat long <= 500ml | 3 lop kin tung chai | Thung carton 5 lop + vach ngan | Khong | Hang De Vo + Huong Len Tren | Co video dong goi & hoa don | 0 |
| PKG_02 | Do gom su trang tri kich thuoc nho | 4 lop + chen mut xop kin goc | Thung carton 5 lop cung | Co | Hang De Vo | Co video dong goi & ke khai gia tri | 0 |
| PKG_03 | Man hinh may tinh / Tivi <= 32 inch | 2 lop ngoai hop zin cua hang | Op xop EPS 4 goc + khung go neu lien mien | Khong | Hang Dien Tu De Vo | Bat buoc mua goi khai gia | 1 |
| PKG_04 | My pham dang voi xit co ap suat (Aerosol) | 2 lop + co dinh nap voi | Thung carton 3 lop | Cam tuyet doi | Hang Cam Bay - Duong Bo | Chi boi thuong that lac, khong boi thuong ri | 0 |
| PKG_05 | Thuc pham kho dong hu nhua cung | 2 lop quanh than hu | Thung carton 3 lop + bang dinh niem phong | Co | Hang Thuc Pham | Theo quy che tieu chuan | 0 |
| PKG_06 | Pin du phong / Thiet bi chua pin Lithium | 2 lop chong soc + boc cach dien | Thung carton 3 lop cung | Cam tuyet doi | Hang Co Pin - Duong Bo | Khong nhan pin phong/hu hong | 0 |
| PKG_07 | Ruou vang / Do uong co con chai thuy tinh | 4 lop + khuon xop dinh hinh | Thung carton 5 lop | Khong | Hang De Vo + Co Hoa Don Chung Tu | Bat buoc kem chung tu nguon goc | 1 |
| PKG_08 | Hoa chat tay rua an mon manh / Hang nguy hiem | Khong ap dung | Tu choi van chuyen toan mang luoi | Cam tuyet doi | Hang Cam Van Chuyen | Tu choi nhan don ngay tu dau | 1 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích bảng quy chuẩn để phân loại 8 nhóm hàng theo **cấp độ rủi ro vận chuyển** (Được đi bay tiêu chuẩn; Chỉ đi đường bộ tiêu chuẩn; Chỉ đi đường bộ kèm điều kiện thẩm định/khai giá nhân sự; Cấm vận chuyển toàn mạng lưới).
2. Thiết kế **Khuôn mẫu kết quả đầu ra cố định (Structured Output Template)** gồm 5 mục ngắn gọn để mỗi khi chủ shop hỏi bất kỳ mặt hàng nào, chatbot đều trả về đồng nhất theo một cấu trúc dễ đọc trên điện thoại di động.
3. Soạn thảo bản `Instructions 4 khối` hoàn chỉnh tích hợp khuôn mẫu đầu ra 5 mục và danh mục từ chối hàng cấm bay trên Google Docs, sau đó giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn với 2 tình huống (kiện hàng pin sạc dự phòng đòi gửi đường bay và kiện hàng gốm sứ dễ vỡ đi liên tỉnh).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân loại 4 cấp độ rủi ro vận chuyển cho 8 mã hàng.
  - (2) Khuôn mẫu Structured Output 5 mục.
  - (3) Toàn văn bản `Instructions 4 khối` kèm kết quả đóng vai thử nghiệm 2 tình huống hàng cấm bay và hàng dễ vỡ trên cửa sổ chat Google Gemini tiêu chuẩn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích bảng quy chuẩn để phân loại 8 nhóm hàng theo **cấp độ (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Khuôn mẫu kết quả đầu ra cố định (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo bản `Instructions 4 khối` hoàn chỉnh tích hợp khuôn mẫu đầu ra (25% - 2.5 điểm):**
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
