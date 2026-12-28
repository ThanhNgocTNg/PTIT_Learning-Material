# Bài tập về nhà: Chuẩn hóa bảng quyền lợi chiết khấu D-Member và S-Student làm Knowledge Base cho chatbot tư vấn bán hàng tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Chuẩn hóa Knowledge Base ưu đãi D-Member và S-Student
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Chương trình khách hàng thân thiết `D-Member` (gồm các hạng S-Null, S-New, S-Mem, S-VIP) kết hợp với đặc quyền `S-Student / S-Teacher` dành cho học sinh, sinh viên và giảng viên là lợi thế cạnh tranh lớn của DigiPlus giai đoạn 2024 - 2026. Khách hàng thường nhắn chatbot hỏi mức giảm thêm khi mua máy mới, trợ giá thu cũ lên đời và ưu đãi mua phụ kiện.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Vận hành Thương mại Điện tử & Chatbot (E-commerce AI Intern) tại DigiPlus**. Tài liệu giới thiệu D-Member trên các banner quảng cáo chỉ ghi khẩu hiệu ngắn như 'Giảm tới 5% cho S-VIP, giảm thêm S-Student tới 500K' mà không ghi rõ trần giảm tối đa theo từng ngành hàng (máy chính khác phụ kiện). Nếu không chuẩn hóa thành bảng tham số chi tiết trong Knowledge Base, Gemini Gems sẽ tự nhân 5% vào chiếc laptop 40 triệu (báo giảm sai 2 triệu đồng vượt trần quy định).

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số quyền lợi hạng thành viên D-Member & S-Student chuẩn hóa mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Tier_ID | Hang_Thanh_Vien | Dieu_Kien_Doanh_So_Tich_Luy | Chiet_Khau_May_Moi_Pct | Tran_Giam_May_Moi_Toi_Da_VND | Chiet_Khau_Phu_Kien_Chinh_Hang_Pct | Tro_Gia_Them_TradeIn_Pct | Tran_Tro_Gia_Them_TradeIn_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SMB_01 | S-Null | 0 - duoi 3.000.000d | 0.0 | 0 | 0 | 0 | 0 |
| SMB_02 | S-New | Tu 3.000.000d den duoi 15.000.000d | 0.5 | 150000 | 2 | 5 | 200000 |
| SMB_03 | S-Mem | Tu 15.000.000d den duoi 50.000.000d | 1.0 | 300000 | 3 | 5 | 300000 |
| SMB_04 | S-VIP | Tu 50.000.000d tro len | 1.5 | 500000 | 5 | 5 | 500000 |
| SMB_05 | S-Student (Xac thuc the SV/email .edu) | Khong yeu cau doanh so toi thieu | 3.0 (Laptop/Tablet hoc tap) | 500000 | 5 | 5 | 300000 |
| SMB_06 | S-Teacher (Giang vien / Giao vien) | Xac thuc giay xac nhan cong tac | 3.0 (Laptop/Tablet giang day) | 500000 | 5 | 5 | 300000 |
| SMB_07 | Uu dai Sinh nhat S-Mem | Phat sinh 01 don trong thang sinh nhat | Tang Phieu mua hang | 200000 | Ap dung hoa don >= 1tr | Khong cong don | 0 |
| SMB_08 | Uu dai Sinh nhat S-VIP | Phat sinh 01 don trong thang sinh nhat | Tang Phieu mua hang | 500000 | Ap dung hoa don >= 2tr | Khong cong don | 0 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Giải thích quy tắc tính **Mức giảm thực tế có trần khống chế** (`Mức giảm = MIN(Giá sản phẩm x % Chiết khấu, Trần giảm tối đa)`) thông qua 2 ví dụ tính tay: (a) Khách `S-VIP` mua MacBook mới giá `40.000.000 VND`; (b) Sinh viên `S-Student` mua iPad học tập giá `12.000.000 VND`.
2. Soạn thảo tệp **Knowledge Base chuẩn hóa** (`DGP_D-Member_Benefits_KB.md`) trình bày rõ ràng điều kiện lên hạng, tỷ lệ %, mức trần VND tuyệt đối và điều kiện xác thực tài khoản S-Student/S-Teacher để đính kèm vào Gemini Gems.
3. Cấu hình Instructions cho Gem `DigiPlus D-Member Advisor` (nhấn mạnh quy tắc luôn kiểm tra trần giảm tối đa trước khi đọc số tiền ưu đãi) và kiểm thử trực tiếp 2 ví dụ ở Nhiệm vụ 1 trên Gemini Gems.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Lời giải tính tay 2 bài toán có trần khống chế.
  - (2) Nội dung tệp `DGP_D-Member_Benefits_KB.md`.
  - (3) Bản Instructions và log kiểm thử 2 tình huống trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Giải thích quy tắc tính **Mức giảm thực tế có trần khống chế** (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo tệp **Knowledge Base chuẩn hóa** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Cấu hình Instructions cho Gem `DigiPlus D-Member Advisor` (25% - 2.5 điểm):**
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
