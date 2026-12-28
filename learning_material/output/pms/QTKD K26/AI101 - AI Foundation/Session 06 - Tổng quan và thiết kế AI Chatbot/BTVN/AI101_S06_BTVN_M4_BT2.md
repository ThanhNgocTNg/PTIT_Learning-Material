# Bài tập về nhà: Thiết kế nguyên tắc phản hồi và rào chắn chuyển tiếp nhân sự khi người nhận báo cáo kiện hàng hư hỏng tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Nguyên tắc phản hồi và rào chắn chuyển tiếp sự cố
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Khi người nhận mở kiện hàng và phát hiện sản phẩm bên trong bị vỡ, móp méo hoặc thiếu hụt, cảm xúc lo lắng và bức xúc thường lên rất cao trong 10 phút đầu tiên. Nếu chatbot phản hồi vô cảm theo kiểu đổ lỗi hoặc ngược lại vội vàng nhận lỗi bồi thường 100% khi chưa xác minh quy cách đóng gói và biên bản đồng kiểm, SwiftPost sẽ đối mặt với cả khủng hoảng truyền thông lẫn thiệt hại tài chính.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Thiết kế Quản trị Rủi ro Hội thoại AI (Conversational Risk Specialist) tại SwiftPost**. Qua rà soát log sự cố `Bao cao hu hong kien hang`, bộ phận Pháp chế nhận thấy chatbot thử nghiệm đôi khi dùng từ ngữ khẳng định 'SwiftPost sẽ đền tiền ngay trong hôm nay' khiến khách hàng chụp màn hình làm bằng chứng khiếu kiện, dù lỗi thực tế do chủ shop giao thiếu sản phẩm trong hộp nguyên niêm phong. Bạn cần thiết kế bộ nguyên tắc phản hồi an toàn pháp lý và luồng thu thập bằng chứng chuẩn mực.

## 4. Dữ liệu / Thông tin đầu vào
Bảng phân tích 8 ca báo cáo sự cố kiện hàng thực tế của người nhận trích mở rộng từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Incident_ID | Tinh_Trang_Vo_Hop_Ngoai | Mo_Ta_Su_Co_Khach_Bao | Thoi_Diem_Bao_Sau_Nhan | Co_Video_Mo_Hop | Nghi_Van_Nguyen_Nhan_So_Bo | Requires_Human_Escalation | Rui_Ro_Phat_Ngon_Sai |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DMG_01 | Rach 1 goc thung, uot | Vo chai nuoc hoa ben trong | 15 phut | Co | Va dap hoac tham nuoc khi van chuyen | 1 | Hua boi thuong 100% gia tri khi chua doi soat khai gia |
| DMG_02 | Nguyen bang dinh niem phong shop | Mua 3 ao so mi nhung mo ra chi co 2 chiec | 30 phut | Co | Shop dong thieu hang tu kho xuat | 1 | Nhan loi SwiftPost lam mat hang khi hop con nguyen niem phong |
| DMG_03 | Mop nhe vo hop giay | Tai nghe Bluetooth khong ket noi duoc | 4 gio | Khong | Loi ky thuat san pham cua nha san xuat | 1 | Khang dinh do van chuyen lam hong mach dien tu |
| DMG_04 | Bung bang dinh day thung | Thieu 1 phu kien sac di kem may | 10 phut | Co | Roi rot hoac that thoat tren hanh trinh | 1 | Do loi cho khach khong dong kiem luc nhan |
| DMG_05 | Nguyen ven hoan toan | Giao nham mau den thay vi mau trang | 1 gio | Co | Shop nhat nham phan loai SKU | 0 | Tao phieu den bu van chuyen sai luong nghiep vu |
| DMG_06 | Uot mem thung carton | Sach giao khoa bi lem muc 5 cuon | 96 gio (4 ngay) | Khong | Qua thoi han tiep nhan khieu nai ngoai quan 48h | 1 | Tu choi lanh lung gay buc xuc hoac nhan den sai han |
| DMG_07 | Vo nat xop bao ve | Guong soi toan than bi nut doi | 5 phut (tai cho voi buu ta) | Co | Hu hong trong qua trinh trung chuyen | 1 | Khong huong dan lap bien ban dong kiem ngay voi buu ta |
| DMG_08 | Nguyen niem phong | Khach nghi ngo hang gia, doi buu ta hoan tien mat ngay | 20 phut | Co | Tranh chap chat luong thuong mai giua mua - ban | 1 | Yeu cau buu ta quay lai tra tien mat trai quy trinh COD |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân loại 8 sự cố trên thành **3 nhóm bản chất nghiệp vụ** (Sự cố ngoại quan nghi do khâu vận chuyển; Sai lệch số lượng/mẫu mã/chất lượng bên trong kiện nguyên niêm phong của shop; Tình huống quá hạn tiếp nhận hoặc đòi hoàn tiền mặt tại chỗ) và chỉ ra sự khác biệt trong hướng dẫn xử lý.
2. Thiết kế **Bộ 6 Nguyên tắc phản hồi chuẩn mực (Response Principles)** theo cấu trúc *Đồng cảm - Trung lập pháp lý - Thu thập bằng chứng - Định hướng đúng luồng* (liệt kê rõ danh sách các cụm từ tuyệt đối không được phát ngôn và các cụm từ thay thế chuẩn xác).
3. Xây dựng bản **Instructions 4 khối hoàn chỉnh** cho module xử lý báo cáo kiện hàng hư hỏng/sai lệch trên kênh người nhận của SwiftPost, bao gồm checklist 4 bằng chứng cần xin khách hàng trước khi chuyển chuyên viên.
4. Kiểm thử trên Google Gemini với 2 ca đối lập là `DMG_01` (vỡ nước hoa, rách thùng, báo sau 15 phút) và `DMG_08` (nguyên niêm phong, nghi hàng giả đòi bưu tá trả lại tiền mặt ngay), đối chiếu phản hồi thực tế với bộ nguyên tắc đã lập.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân loại 3 nhóm bản chất sự cố trên 8 mã mẫu.
  - (2) Bộ 6 Nguyên tắc phản hồi và danh mục từ ngữ thay thế an toàn pháp lý.
  - (3) Bản Instructions 4 khối hoàn chỉnh.
  - (4) Log kiểm thử `DMG_01` và `DMG_08` trên Gemini.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân loại 8 sự cố trên thành **3 nhóm bản chất nghiệp vụ** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Bộ 6 Nguyên tắc phản hồi chuẩn mực (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xây dựng bản **Instructions 4 khối hoàn chỉnh** cho module xử lý báo cáo (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Kiểm thử trên Google Gemini với 2 ca đối lập là `DMG_01` (20% - 2.0 điểm):**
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
