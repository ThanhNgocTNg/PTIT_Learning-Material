# Bài tập về nhà: Phân loại kịch bản xử lý đơn giao hàng FreshMart Online trễ hẹn và thiếu sản phẩm thay thế trên chatbot tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Phân loại kịch bản đơn giao hàng FreshMart Online
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Dịch vụ đi chợ hộ và giao hàng nhanh trong 2 giờ của `FreshMart Online` (đặt qua website freshmart.vn và ứng dụng WIN) lấy hàng trực tiếp từ siêu thị FreshMart hoặc cửa hàng FreshMart+ gần địa chỉ khách nhất. Đặc thù lớn của đi chợ thực phẩm tươi sống online là sản phẩm cân ký thực tế có thể chênh lệch nhẹ so với trọng lượng tạm tính lúc đặt, hoặc hết đột xuất một bó rau cần gọi xác nhận món thay thế.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Vận hành Kênh Thương mại Điện tử O2O (FreshMart Online Ops Intern) tại FreshMart**. Khách đặt đơn FreshMart Online cho bữa cơm chiều thường rất sốt ruột khi quá khung giờ hẹn 15 - 20 phút hoặc thấy số tiền thanh toán cuối cùng chênh vài nghìn đồng do cân thực tế khay thịt. Bạn cần phân loại 8 kịch bản phổ biến trên kênh FreshMart Online và thiết kế cấu hình Gemini Gems giải đáp chính xác cơ chế vận hành đi chợ hộ.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản hỗ trợ đơn hàng FreshMart Online trích mở rộng từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Scenario_ID | Store_Format | Tinh_Huong_Don_FreshMart_Online | Invoice_Value_VND | Quy_Dinh_Van_Hanh_Chuan | Policy_Lookup_Accuracy_Pct | Human_Handover_Triggered | Rubric_Eval_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_SC_005 | Siêu thị FreshMart | Hoi khung gio giao hang tieu chuan va phi giao mien phi | 350000 | Giao trong khung 2h da chon; mien phi ship cho don tu 300.000d (ban kinh <= 5km) | 96.5 | 0 | 9.3 |
| WUBM_SC_017 | Siêu thị FreshMart | Thac mac sao khay ca hoi dat 0.5kg tam tinh 250k ma bill thuc thu 265k | 265000 | Hang tuoi song can ky tinh tien theo trong luong thuc te tren tem can dien tu (+/- 10%) | 95.0 | 0 | 9.1 |
| WUBM_SC_026 | FreshMart+ Khu dân cư | Sieu thi het hang 1 loai rau, hoi quy tac doi sang loai rau tuong duong | 190000 | Nhan vien nhat hang (Picker) bat buoc goi xin y kien khach truoc khi thay the hoac bo mon | 94.8 | 0 | 9.0 |
| WUBM_SC_039 | Siêu thị FreshMart | Don hang da qua khung gio hen 35 phut chua thay shipper giao | 520000 | Thu thap ma don WMO + SDT, chuyen Dieu phoi vien sieu thi kiem tra shipper ngay | 96.2 | 1 | 8.9 |
| WUBM_SC_047 | FreshMart+ Khu dân cư | Nhan tui hang online phat hien thieu 1 chai dau an da tinh tien tren bill | 430000 | Ghi nhan ma don + anh bill/tui hang, chuyen cua hang xuat kho giao bu hoac hoan tien | 95.5 | 1 | 9.1 |
| WUBM_SC_055 | Siêu thị FreshMart | Muon huy don online khi trang thai don dang la 'Cho sieu thi xac nhan' | 280000 | Cho phep khach tu bam Huy don truc tiep tren app WIN / website mien phi | 97.8 | 0 | 9.4 |
| WUBM_SC_063 | Siêu thị FreshMart | Muon huy don khi shipper da lay hang tren duong di giao (co do dong lanh) | 610000 | Don hang lanh da xuat kho khong the tu huy tren app; chuyen CSKH dieu phoi thu hoi | 93.4 | 1 | 8.7 |
| WUBM_SC_071 | FreshMart+ Khu dân cư | Hoi cach nhan hoa don GTGT dien tu cho don dat hang FreshMart Online | 950000 | Tick chon Xuat hoa don VAT va dien MST ngay buoc Thanh toan (gui qua email sau khi hoan tat) | 96.9 | 0 | 9.2 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân loại 8 kịch bản trên thành **2 nhóm xử lý**: Nhóm chatbot tự hướng dẫn/giải thích dứt điểm (`Human_Handover_Triggered = 0`) và Nhóm chatbot phải thu thập mã đơn `WMO` để chuyển Điều phối siêu thị xử lý khẩn (`Human_Handover_Triggered = 1`), tính giá trị hóa đơn trung bình của cả 8 kịch bản.
2. Chuẩn hóa tệp **Knowledge Base Vận hành Đơn hàng FreshMart Online** (`WUBM_Online_Order_KB.md`), đặc biệt diễn giải thật dễ hiểu quy tắc *Tính tiền theo trọng lượng cân điện tử thực tế (+/- 10%)* để khách hàng không hiểu nhầm siêu thị tự ý tăng giá.
3. Thiết lập **Instructions 4 khối** trên Gemini Gems cho trợ lý `FreshMart Online Support` và chạy kiểm thử 2 kịch bản `WUBM_SC_017` (chênh tiền cân cá hồi thực tế) và `WUBM_SC_039` (đơn trễ hẹn 35 phút cho bữa tối).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân loại 2 nhóm kịch bản và thống kê giá trị đơn trung bình.
  - (2) Nội dung tệp `WUBM_Online_Order_KB.md`.
  - (3) Bản Instructions 4 khối và log kiểm thử `017`, `039` trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân loại 8 kịch bản trên thành **2 nhóm xử lý** (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chuẩn hóa tệp **Knowledge Base Vận hành Đơn hàng FreshMart Online** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết lập **Instructions 4 khối** trên Gemini Gems cho trợ lý `FreshMart Online Support` (25% - 2.5 điểm):**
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
