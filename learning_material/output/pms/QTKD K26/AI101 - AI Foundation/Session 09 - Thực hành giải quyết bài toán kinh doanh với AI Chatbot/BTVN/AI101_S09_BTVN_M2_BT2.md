# Bài tập về nhà: Thiết kế và kiểm thử chatbot xử lý liên hoàn điều kiện hóa đơn, thời hạn bảo quản và quy định đổi trả hàng tươi sống tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Thiết kế & kiểm thử chatbot đổi trả hàng tươi sống
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Tại hệ thống siêu thị FreshMart và cửa hàng FreshMart+, một yêu cầu đổi trả hàng thực tế của khách hàng thường vướng nhiều biến số đan xen: khách mua kết hợp cả thực phẩm đông lạnh lẫn gia vị khô trên cùng một hóa đơn, mất hóa đơn giấy nhưng có tích điểm trên ứng dụng WIN, hoặc mang sản phẩm từ cửa hàng FreshMart+ Quận 1 sang siêu thị FreshMart Quận 7 đòi đổi.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Thiết kế Trợ lý AI Vận hành Điểm bán (Store Service AI Designer) tại FreshMart**. Bạn cần xây dựng một trợ lý Gemini Gems có khả năng kiểm tra liên hoàn 4 điều kiện (Điểm bán tiếp nhận đổi trả, Tra cứu hóa đơn qua app WIN, Mốc thời hạn theo nhóm ngành hàng, và Dấu hiệu an toàn thực phẩm) để hướng dẫn khách hàng chính xác ngay từ nhà, tránh việc khách đi nhầm siêu thị không có thẩm quyền hoàn quỹ hoặc thiếu mẫu sản phẩm cần đối chứng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản liên hoàn điều kiện đổi trả tại FreshMart trích mở rộng từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Case_ID | Kenh_Mua_Ban_Dau | Mat_Hang_Can_Doi_Tra | Thoi_Gian_Da_Qua | Chung_Tu_Khach_Con_Giu | Dia_Diem_Khach_Muon_Ra_Doi | Quy_Dinh_Xu_Ly_Lien_Hoan | Human_Handover_Triggered |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_RT_01 | FreshMart+ Nguyen Thi Minh Khai | Khay ca basa tuoi co mui la | 5 gio | Mat bill giay nhung co tich diem app WIN | Quay lai dung FreshMart+ Nguyen Thi Minh Khai | Chap nhan lich su hoa don dien tu tren app WIN; doi/hoan 100% & kiem tra tu mat | 1 |
| WUBM_RT_02 | FreshMart+ Cau Giay | Hop nho My bi dap nhun ben duoi day hop | 8 gio | Co bill giay day du | Muon mang vao Siêu thị FreshMart Royal City doi cho tien duong | Hang tuoi song khuyen khich doi tai diem mua goc de kiem tra lo ke; neu khac diem can CSKH dieu phoi xac nhan | 1 |
| WUBM_RT_03 | Siêu thị FreshMart Landmark | Chai dau oliu nhap khau chua mo nap (mua nham loai) | 4 ngay | Co bill giay + thanh toan the tin dung | Tai Siêu thị FreshMart Landmark | Hang kho trong han 07 ngay: ho tro doi sang san pham gia tri >= gia cu (neu hoan tien the mat 5-10 ngay ngan hang) | 0 |
| WUBM_RT_04 | FreshMart+ Khu dân cư | Thit bo dong lanh nhap khau | 20 gio | Co bill giay, khach da ra dong de ngoai nhiet do phong 8 tieng roi mang ra tra vi doi y khong nau nua | Tai FreshMart+ da mua | Tu choi doi tra: hang dong lanh da ra dong pha vo chuoi lanh vi ly do doi y ca nhan | 0 |
| WUBM_RT_05 | Don giao FreshMart Online | Giao nham sua tuoi it duong thay vi khong duong (chua khui thung) | 2 gio sau nhan | Hoa don dien tu tren app WIN | Khach yeu cau shipper mang thung dung den doi tai nha | Loi nhat hang cua sieu thi: ghi nhan ma don WMO & dieu shipper doi tan nha mien phi | 1 |
| WUBM_RT_06 | FreshMart+ Khu dân cư | Rau cai ngot WinEco | 10 gio | Khach vang lai mua tien mat, vứt mất bill giấy, không có app WIN | Tai FreshMart+ da mua | Thieu chung tu mua hang: huong dan cung cap khung gio mua + quay thanh toan de Cua hang truong tra log POS ho tro | 1 |
| WUBM_RT_07 | Siêu thị FreshMart | Noi com dien gia dung mua tai khu phi thuc pham | 6 ngay | Co bill + du thung xop, loi khong vao dien do NSX | Tai Siêu thị FreshMart da mua | Hang dien gia dung loi NSX trong 07 ngay dau: doi moi cung ma tai quay DVKH | 0 |
| WUBM_RT_08 | Siêu thị FreshMart | Mua combo 2 chai dau goi tang 1 khan tam, muon tra 2 chai dau goi nhung giu lai khan tang | 2 ngay | Co bill giay, hang chua dung | Tai Siêu thị FreshMart da mua | Hang mua kem qua tang khuyen mai: bat buoc hoan tra day du ca san pham chinh lan qua tang nguyen ven | 0 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Bóc tách **4 quy tắc vận hành liên hoàn** ẩn trong bảng dữ liệu trên mà tư vấn viên thường quên nhắc khách: (1) Giá trị pháp lý thay thế của hóa đơn điện tử trên app WIN khi mất bill giấy (`WUBM_RT_01` so với `06`); (2) Quy định địa điểm đổi trả đúng điểm bán gốc để kiểm soát tồn kho & lô hàng (`02`); (3) Quy định trả hàng giao nhầm kênh Online tại nhà miễn phí (`05`); và (4) Quy định thu hồi đủ quà tặng đi kèm combo khuyến mãi (`08`).
2. Biên soạn tệp **Knowledge Base Xử lý Liên hoàn Đổi trả Đa kênh** (`WUBM_MultiCondition_Return_KB.md`) bao phủ trọn vẹn 8 kịch bản và thời hạn hoàn tiền thẻ ngân hàng.
3. Thiết kế bản `Instructions 4 khối` kiểm tra điều kiện tuần tự (hóa đơn, thời hạn, tình trạng bảo quản, quà tặng đi kèm), sau đó khởi tạo Gem nạp `Knowledge Base` trên `Gem manager` và kiểm thử 3 kịch bản phức tạp (mất biên lai giấy nhưng có lịch sử app, thịt rã đông 8 giờ đổi ý và trả hàng chính giữ quà tặng).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích 4 quy tắc vận hành liên hoàn.
  - (2) Nội dung tệp `WUBM_MultiCondition_Return_KB.md`.
  - (3) Bản `Instructions 4 khối` kiểm tra điều kiện liên hoàn và nhật ký kiểm thử 3 kịch bản đổi trả thực phẩm trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Bóc tách **4 quy tắc vận hành liên hoàn** ẩn trong bảng dữ liệu (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn tệp **Knowledge Base Xử lý Liên hoàn Đổi trả Đa kênh** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế bản `Instructions 4 khối` kiểm tra điều kiện tuần tự (25% - 2.5 điểm):**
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
