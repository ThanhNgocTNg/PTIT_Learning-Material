# Bài tập về nhà: Thiết lập Instructions và nạp tài liệu quy định đổi mới 30 ngày lỗi nhà sản xuất lên Gemini Gems tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Thiết lập Instructions và nạp Knowledge Base bảo hành 30 ngày
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Chính sách '1 đổi 1 trong 30 ngày đầu nếu có lỗi phần cứng từ nhà sản xuất' là một trong những cam kết hậu mãi quan trọng nhất tại DigiPlus. Tuy nhiên, khách hàng thường hiểu nhầm rằng cứ không thích màu sắc, máy hơi ấm khi tải game nặng hoặc lỡ tay làm trầy cạnh viền trong 30 ngày đầu cũng được đổi sang máy nguyên hộp mới 100% miễn phí.

## 3. Tình huống
Bạn đảm nhận vai trò **Nhân viên Hỗ trợ Cấu hình Chatbot CSKH (Customer Care AI Associate) tại DigiPlus**. Đội tổng đài cần một trợ lý Gemini Gems giúp giải đáp nhanh điều kiện được đổi mới 30 ngày miễn phí so với trường hợp thu phí đổi trả theo nhu cầu cá nhân hoặc từ chối đổi mới do tác động ngoại lực. Bạn cần chuẩn bị tài liệu Knowledge Base, viết Instructions 4 khối cơ bản và kiểm thử trên Gemini Gems.

## 4. Dữ liệu / Thông tin đầu vào
Bảng quy định đổi mới 30 ngày đầu theo 8 nhóm sản phẩm/tình huống trích mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Rule_Code | Nhom_Thiet_Bi | Tinh_Trang_Phat_Sinh_Trong_30_Ngay | Ket_Luan_Loi_NSX | Quyen_Loi_Ap_Dung_Tai_DigiPlus | Phi_Khau_Tru_Neu_Co | Yeu_Cau_Hop_Phu_Kien | Escalation_Required |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DGP_30D_01 | Dien thoai / Tablet moi | Loi soc man hinh tu nhien, khong can mop/vao nuoc | Co (Xac nhan TTBH Hang) | Doi may tuong duong cung model mien phi | 0% | Du hop + phu kien nguyen ban (mat hop thu phi vo hop 2%) | Chuyển kỹ thuật viên kiểm định |
| DGP_30D_02 | Laptop Windows / MacBook moi | Loi ban phim liet phim hoac loi mainboard NSX | Co (Bien ban TTBH Hang) | Doi may moi cung thong so trong 30 ngay | 0% | Du thung hop, sac zin, khong tray mop vo | Chuyển kỹ thuật viên kiểm định |
| DGP_30D_03 | Dien thoai moi nguyen seal | Khach khong ung mau, muon doi mau khac (may khong loi) | Khong (Nhu cau ca nhan) | Thu lai may theo chinh sach doi tra nhu cau | Tru 20% gia hoa don | May dep 100% Loai 1, du hop phu kien | Gem tư vấn sơ bộ |
| DGP_30D_04 | Tai nghe khong day cao cap | Loi mat ket noi 1 ben tai nghe do NSX | Co | 1 doi 1 trong 30 ngay dau | 0% | Khong tray vo dock sac, khong dinh nuoc/ray tai | Chuyển kỹ thuật viên kiểm định |
| DGP_30D_05 | Dien thoai moi mua 10 ngay | Loi camera nhung vien may bi can mop do roi | Vi pham ngoai quan | Tu choi 1 doi 1 mien phi; ho tro gui TTBH sua chua co phi/S-Warranty | Theo bao gia TTBH | Kiem tra ngoai quan tai cua hang | Chuyển kỹ thuật viên kiểm định |
| DGP_30D_06 | Phu kien cu sac / cap sac | Khong vao dien do loi mach ben trong | Co | Doi moi 1 doi 1 lên tới 12 thang (tuy hang) | 0% | Con tem/ma don hang tren he thong, khong dut day | Gem tư vấn sơ bộ |
| DGP_30D_07 | May cu (Hang Da Su Dung 99%) | Loi nguon hoac loa re trong 30 ngay dau | Co | Doi sang may cu tuong duong hoac hoan tien neu het hang | 0% | Con nguyen tem bao hanh DigiPlus, khong roi nuoc | Chuyển kỹ thuật viên kiểm định |
| DGP_30D_08 | Mieng dan man hinh / Op lung | Khach dung 5 ngay bi xuoc muon doi moi | Khong (Hao mon su dung) | Khong ap dung doi tra (tru goi dan lai giam 30% lan 2) | Khong thu lai | Xac thuc SDT mua hang tren he thong | Gem tư vấn sơ bộ |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chuẩn hóa 8 quy tắc trên thành một tệp **Knowledge Base ngắn gọn, súc tích** (`DGP_30Days_Exchange_Policy.md`), phân tách rõ 3 trường hợp: Đổi mới miễn phí `0%` do lỗi phần cứng nhà sản xuất; Đổi trả theo nhu cầu cá nhân (trừ phí `20%`); và Từ chối đổi mới miễn phí do cấn móp/ngoại lực.
2. Thiết lập **Instructions 4 khối** cho Gem `DigiPlus 30-Day Care` trên Gemini Gems: yêu cầu Gem luôn hỏi rõ (1) loại thiết bị, (2) biểu hiện lỗi thực tế hay nhu cầu đổi ý, và (3) tình trạng ngoại quan cấn móp/vỏ hộp trước khi đưa ra hướng dẫn.
3. Đính kèm tệp KB lên Gemini Gems và chạy kiểm thử 3 tình huống khách hàng thực tế tương ứng `DGP_30D_01`, `DGP_30D_03` và `DGP_30D_05`, ghi nhận kết quả phản hồi.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Nội dung tệp `DGP_30Days_Exchange_Policy.md`.
  - (2) Bản Instructions 4 khối nạp trên Gemini Gems.
  - (3) Log kiểm thử 3 tình huống `01`, `03`, `05` kèm nhận xét.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chuẩn hóa 8 quy tắc trên thành một tệp **Knowledge Base ngắn gọn, súc tích** (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết lập **Instructions 4 khối** cho Gem `DigiPlus 30-Day Care` trên Gemini Gems (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đính kèm tệp KB lên Gemini Gems và chạy kiểm thử 3 tình huống (25% - 2.5 điểm):**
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
