# Bài tập về nhà: Chuẩn hóa quy trình tiếp nhận yêu cầu đổi trả thực phẩm tươi sống trong 24 giờ cho trợ lý AI tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Chuẩn hóa quy trình đổi trả thực phẩm tươi sống
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khác với hàng điện máy hay thời trang khô, mặt hàng thực phẩm tươi sống (thịt heo mát BioFresh, cá hồi phi lê, rau ăn lá WinEco, trái cây nhập khẩu, sữa thanh trùng) tại hệ thống siêu thị FreshMart và cửa hàng FreshMart+ có vòng đời chất lượng tính bằng giờ và phụ thuộc chặt chẽ vào điều kiện bảo quản lạnh từ 0 đến 4 độ C.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Chuẩn hóa Quy trình Dịch vụ Khách hàng (Customer Service SOP Associate) tại FreshMart**. Khách hàng mua hàng tươi sống buổi sáng nhưng đến tối hoặc sang ngày hôm sau phát hiện sản phẩm có dấu hiệu bất thường thường nhắn hỏi chatbot thủ tục đổi trả. Nếu tài liệu quy trình chưa chuẩn hóa rõ các mốc thời gian (trong vòng 24 giờ so với quá 24 giờ) và điều kiện hóa đơn/bảo quản, chatbot sẽ hướng dẫn sai gây bức xúc tại quầy dịch vụ khách hàng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 quy định & tình huống đổi trả ngành hàng thực phẩm tại FreshMart trích mở rộng từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Scenario_ID | Store_Format | Nhom_San_Pham_Doi_Tra | Thoi_Gian_Tu_Luc_Mua | Tinh_Trang_San_Pham_Va_Bill | Quy_Dinh_Xu_Ly_Chuan_FreshMart | Human_Handover_Triggered | Rubric_Eval_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_SC_002 | FreshMart+ Khu dân cư | Thit mat BioFresh nguyen hop | 6 gio (cung ngay) | Co hoa don/lich su app WIN, bao quan mat, mùi bất thường | Doi moi san pham cung loai hoac hoan tien 100% tai cua hang mua | 1 | 9.2 |
| WUBM_SC_015 | Siêu thị FreshMart | Trai cay nhap khau (Tao/Le hop kin) | 18 gio (trong 24h) | Bo ra bi thâm nhũn bên trong ruột, co bill mua hang | Ho tro doi trả trong 24h ke tu thoi diem in hoa don | 1 | 9.1 |
| WUBM_SC_023 | FreshMart+ Khu dân cư | Rau sach WinEco | 36 gio (qua 24h) | Rau bi heo ua do khach de ngoai cop xe nong qua ngay | Qua thoi han 24h doi tra hang tuoi song & bao quan sai quy cach -> Tu choi doi tra | 0 | 8.9 |
| WUBM_SC_031 | Siêu thị FreshMart | Sua tuoi thanh trung bao quan lanh | 4 gio | Khach mua nham vi co duong muon doi sang khong duong, đã bóc nắp hộp | Hang lanh da mo nap niem phong khong ap dung doi tra theo y thich | 0 | 9.3 |
| WUBM_SC_040 | Siêu thị FreshMart | Banh keo / Hoa my pham kho | 5 ngay (trong han 7 ngay) | Chua boc tem, con nguyen bao bi, co hoa don chinh chu | Hang kho tieu dung: ho tro doi hang trong 07 ngay neu con nguyen ven | 0 | 9.4 |
| WUBM_SC_049 | FreshMart+ Khu dân cư | Ca hoi phi le tuoi | 3 gio | Khach da che bien nau chin tren chao roi bao ca khong tuoi | Hang da qua nau chin/tam uop gia vi: can Cua hang truong kiem tra thuc te lo hang | 1 | 8.6 |
| WUBM_SC_058 | Siêu thị FreshMart | Do lot / Hang khuyen mai thanh ly can date | 12 gio | Khach doi y muon tra lai hang mua tai quay giam gia can date | Danh muc loai tru doi tra (tru khi co loi an toan chat luong san pham) | 0 | 9.1 |
| WUBM_SC_064 | FreshMart+ Khu dân cư | Trứng gà sạch hộp 10 quả | 2 gio | Mo hop tai nha thay dập vỡ 3 quả, co chup anh ngay va co bill | Tiep nhan anh chup + bill, huong dan ra cua hang doi bu nhanh trong 24h | 0 | 9.2 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chuẩn hóa 8 trường hợp trên thành một tệp **Knowledge Base Quy chế Đổi trả Hàng hóa FreshMart/FreshMart+** (`WUBM_Return_Policy_KB.md`), phân tách rõ sự khác biệt giữa **Hàng tươi sống/Bảo quản lạnh (24 giờ)**, **Hàng khô tiêu dùng đóng gói (07 ngày)** và **Danh mục loại trừ đổi trả theo nhu cầu**.
2. Thiết lập **Instructions 4 khối** cho trợ lý AI trên Gemini Gems, yêu cầu chatbot hỏi đủ 4 dữ kiện trước khi kết luận: (1) Mặt hàng cụ thể, (2) Thời gian mua cách đây bao lâu, (3) Lý do đổi trả (nghi lỗi chất lượng hay đổi ý cá nhân), và (4) Tình trạng bao bì/hóa đơn.
3. Khởi tạo Gem, nạp tệp KB và chạy kiểm thử 3 kịch bản `WUBM_SC_002` (thịt mát nghi lỗi trong 6h), `WUBM_SC_023` (rau để cốp xe quá 36h) và `WUBM_SC_031` (sữa thanh trùng đã mở nắp muốn đổi vị).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Nội dung tệp `WUBM_Return_Policy_KB.md`.
  - (2) Bản Instructions 4 khối nạp vào Gem.
  - (3) Log kiểm thử thực tế 3 kịch bản `002`, `023`, `031`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chuẩn hóa 8 trường hợp trên thành một tệp **Knowledge Base Quy chế Đổi (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết lập **Instructions 4 khối** cho trợ lý AI trên Gemini Gems (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Khởi tạo Gem, nạp tệp KB và chạy kiểm thử 3 kịch bản `WUBM_SC_002` (25% - 2.5 điểm):**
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
