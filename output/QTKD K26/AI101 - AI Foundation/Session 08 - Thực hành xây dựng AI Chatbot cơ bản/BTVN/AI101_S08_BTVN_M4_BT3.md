# Bài tập về nhà: Sáng tạo bộ kịch bản kiểm thử tổ hợp ưu đãi D-Member kết hợp thu cũ đổi mới và tối ưu phản hồi chatbot tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Kiểm thử tổ hợp ưu đãi D-Member + Trade-in + Thanh toán
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong các đợt mở bán siêu phẩm công nghệ mới (New Launch / Pre-order), khách hàng của DigiPlus thường đặt những bài toán tính giá tổng hợp nhiều tầng: vừa có máy cũ thu lại, vừa là hội viên S-VIP hoặc sinh viên S-Student, vừa hỏi áp mã thanh toán ngân hàng và mua kèm gói bảo hành S-Warranty giảm giá. Đây là bài kiểm tra năng lực tổng hợp cao nhất đối với một chatbot bán hàng trên Gemini Gems.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng nhóm Đảm bảo Chất lượng Trợ lý Thương mại (E-commerce AI QA Lead) tại DigiPlus**. Khi phải xử lý 4 - 5 điều kiện số học và quy tắc loại trừ trong cùng một câu trả lời, mô hình LLM dễ bị bỏ sót trần giảm tối đa hoặc tính sai thứ tự ưu tiên. Bạn cần sáng tạo bộ kịch bản kiểm thử tổ hợp (Combinatorial Test Cases), đo lường lỗi thực tế trên Gemini Gems và tối ưu cấu trúc suy luận từng bước trong Instructions.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản tổ hợp bán hàng thực tế dùng làm cơ sở thiết kế kiểm thử (tổng hợp từ `Datasets/digiplus_tradein_warranty_kb.csv`):

<div class="overflow-x-auto">

| Case_Code | San_Pham_Mua_Moi_Va_Gia_VND | Ho_So_Khach_Hang | May_Cu_TradeIn_Va_Hang | Gia_Thu_Rong_Cong_Tro_Gia_Hang_VND | Uu_Dai_Thanh_Toan_Hoac_Kem_Theo | Quy_Tac_Kiem_Soat_Dac_Biet | So_Tien_Thuc_Tra_Chuan_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CMB_T01 | iPhone 16 Pro 128GB - Gia thuong 28.990.000 | S-VIP | iPhone 14 ProMax 256GB Loai 1 | 20500000 | Thuong them Trade-in S-VIP 5% (tran 500k) + CK S-VIP may moi 1.5% (tran 500k) | Duoc huong ca CK may moi S-VIP (434.850d) va Bonus Trade-in S-VIP (tran 500.000d) | 7555150 |
| CMB_T02 | MacBook Air M3 - Gia thuong 27.990.000 | Vua S-VIP vua S-Student | MacBook Air M1 Loai 2 | 11800000 | Khach doi cong ca S-VIP (1.5%) lan S-Student (3% tran 500k) + Bonus Trade-in (tran 300k S-Student / 500k S-VIP) | Chi chon 1 che do dinh danh co loi nhat cho toan don (chon S-VIP hoac S-Student) | 15190000 |
| CMB_T03 | Samsung S24 Ultra - Gia Flash Sale 25.490.000 | S-Mem | Samsung S22 Ultra Loai 1 | 13700000 | Khach doi giam them S-Mem 1% may moi va Bonus Trade-in S-Mem | Hang Flash Sale KHONG ap dung CK may moi D-Member; chi tru gia thu may cu | 11790000 |
| CMB_T04 | iPad Air M2 - Gia thuong 16.990.000 | S-Student | Khong Trade-in | 0 | CK S-Student 3% (tran 500k) + VNPAY-QR giam 200.000d | 16,99tr x 3% = 509.700d -> bi chan o tran 500.000d, cong them VNPAY 200.000d | 16290000 |
| CMB_T05 | Xiaomi 14T Pro - Gia thuong 15.990.000 | S-New | Xiaomi 13T Pro Loai 1 | 13500000 | CK S-New 0.5% (79.950d) + Bonus Trade-in S-New 5% (tran 200k) + Hoi tra gop phan con lai | Phan con lai = 2.210.050d < 3.000.000d nen KHONG du nguong mo tra gop! | 2210050 |
| CMB_T06 | iPhone 16 128GB - Gia thuong 22.990.000 | S-Mem | iPad Air 5 Loai 4 (Loi TouchID) | 5300000 (Tam tinh KTV) | Mua kem goi Roi vo S-Warranty (1.990.000d giam 15% kem Trade-in) | May Loai 4 khong co tro gia hang & bonus D-Member; phai KTV chot gia | Chuyen KTV chot |
| CMB_T07 | Galaxy Z Flip6 - Gia thuong 24.990.000 | S-VIP | Khong Trade-in | 0 | CK S-VIP 1.5% (374.850d) + Doi dung chung 2 the tin dung giam 1tr + 1tr | Chi duoc ap dung toi da 01 uu dai the ngan hang 1.000.000d | 23615150 |
| CMB_T08 | Tai nghe Sony WF-1000XM5 - Gia thuong 5.990.000 | S-VIP (Thang sinh nhat) | Khong Trade-in | 0 | Phu kien S-VIP giam 5% (299.500d) + PMH Sinh nhat 500.000d (hoa don >= 2tr) | Kiem tra quy tac khong cong don PMH Sinh nhat voi chiet khau hang the (chon PMH 500k loi hon) | 5490000 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Kiểm tra lại lời giải toán học của 4 ca đặc sắc (`CMB_T01`, `CMB_T03`, `CMB_T04`, `CMB_T05`) và giải thích chi tiết vì sao ca `CMB_T05` vừa kiểm tra được kỹ năng tính trần thưởng Trade-in vừa kiểm tra được rào chắn ngưỡng trả góp tối thiểu `3.000.000 VND`.
2. Sáng tạo **Bộ 8 Kịch bản Kiểm thử Tổ hợp (Combinatorial Test Suite)** viết dưới dạng câu hỏi đời thường tự nhiên của khách hàng tương ứng với 8 mã trên, kèm bảng tiêu chí chấm điểm từng bước tính của chatbot.
3. Tối ưu hóa bản **Instructions 4 khối sử dụng kỹ thuật suy luận từng bước (Step-by-Step Calculation Prompting)** buộc Gemini Gems luôn nháp tuần tự 5 dòng tính toán trước khi kết luận số tiền thực trả cuối cùng.
4. Chạy thực nghiệm 4 kịch bản (`CMB_T01`, `03`, `04`, `05`) trên Gemini Gems trước và sau khi áp dụng kỹ thuật Step-by-Step Calculation, ghi nhận sự cải thiện độ chính xác số học.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/digiplus_tradein_warranty_kb.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Giải trình toán học chi tiết cho `CMB_T01`, `03`, `04`, `05`.
  - (2) Bộ 8 câu hỏi kiểm thử tổ hợp tự nhiên.
  - (3) Bản Instructions tích hợp Step-by-Step Calculation.
  - (4) Log kiểm thử thực nghiệm trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Kiểm tra lại lời giải toán học của 4 ca đặc sắc (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Sáng tạo **Bộ 8 Kịch bản Kiểm thử Tổ hợp (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Tối ưu hóa bản **Instructions 4 khối sử dụng kỹ thuật suy luận từng bước (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Chạy thực nghiệm 4 kịch bản (20% - 2.0 điểm):**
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
