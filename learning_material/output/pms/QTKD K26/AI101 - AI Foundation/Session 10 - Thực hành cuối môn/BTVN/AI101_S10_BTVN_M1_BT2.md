# Bài tập về nhà: Chuẩn hóa tài liệu bảo quản và truy xuất thịt mát BioFresh thành Knowledge Base cho Gemini Gems

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Thương hiệu thịt sạch `BioFresh` (thuộc VinaHorizon MEATLife) ứng dụng công nghệ thịt mát châu Âu bảo quản xuyên suốt ở nhiệt độ 0 đến 4 độ C kèm tem truy xuất nguồn gốc QR trên từng khay thịt. Nhiều khách hàng nội trợ nhắn tin hỏi cách đọc thông tin trên tem, hạn dùng khi để ngăn mát gia đình và cách phân biệt thịt mát với thịt đông lạnh.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Chuẩn hóa Tri thức Sản phẩm (Knowledge Base Curator) dự án Chatbot BioFresh**. Tài liệu nội bộ hiện đang nằm rải rác dưới dạng ghi chú rời rạc, có chỗ viết tắt khó hiểu và lẫn cả ghi chú vận chuyển nội bộ của tài xế xe lạnh. Trước khi tải lên mục `Knowledge` của Gemini Gems, bạn cần làm sạch và cấu trúc hóa lại thành một tài liệu chuẩn dành riêng cho khách hàng lẻ.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 đoạn ghi chú thô thu thập từ các phòng ban của BioFresh (đối chiếu đơn vị `BioFresh Truy xuat Nguon goc` trong `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`):

<div class="overflow-x-auto">

| Ma_Doan | Nguon_Ghi_Chu | Noi_Dung_Tho_Chua_Chuan_Hoa | Tinh_Trang_Du_Lieu |
| :--- | :--- | :--- | :--- |
| MD_01 | Tờ rơi quầy thịt | Thịt mát BioFresh đóng gói công nghệ Oxy-Fresh 9, giữ lạnh chuẩn 0-4 độ C suốt từ nhà máy tới siêu thị, hạn dùng in trực tiếp mặt trước hộp. | Hợp lệ cho khách lẻ |
| MD_02 | Ghi chú tài xế kho | Mật khẩu mở chốt thùng xe lạnh tuyến Hà Nam - Hà Nội ca 3h sáng là 4829#, tài xế ký sổ bàn giao nhiệt kế. | Dữ liệu vận hành mật nội bộ - cần loại bỏ |
| MD_03 | Hỏi đáp CSKH cũ (2021) | Khách mua hộp thịt mát về để ngăn bàn bếp nhiệt độ thường 8 tiếng rồi nấu vẫn được không sao. | Thông tin cũ sai quy chuẩn an toàn thực phẩm |
| MD_04 | Quy chuẩn R&D 2025 | Khi mua về chưa chế biến ngay, khách hàng cần cất ngay vào ngăn mát tủ lạnh (0 - 4 độ C), không để ở nhiệt độ phòng quá 30 phút để giữ độ tươi ngon. | Chuẩn mới nhất hiện hành |
| MD_05 | Hướng dẫn tem QR | Dùng camera điện thoại hoặc Zalo quét mã QR trên nhãn hộp để xem trang trại chăn nuôi, ngày đóng gói và giấy kiểm dịch thú y. | Hợp lệ cho khách lẻ |
| MD_06 | Chính sách đổi trả | Hỗ trợ đổi mới hoặc hoàn tiền trong 24 giờ tại điểm mua FreshMart/FreshMart+ nếu khay thịt còn nguyên tem, hóa đơn và bảo quản đúng hướng dẫn. | Hợp lệ cho khách lẻ |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Rà soát toàn bộ 6 đoạn ghi chú thô `MD_01..MD_06`, chỉ rõ đoạn nào cần **loại bỏ hoàn toàn** (và nêu lý do bảo mật hoặc sai lệch an toàn thực phẩm), đoạn nào được **giữ lại đưa vào Knowledge Base**.
2. Biên tập các đoạn hợp lệ thành một tệp văn bản chuẩn hóa bằng Markdown (`BioFresh_Customer_KB.md`) chia theo các tiêu đề phân cấp rõ ràng (`#`, `##`, gạch đầu dòng điều kiện) để Gemini Gems dễ dàng trích xuất chính xác.
3. Viết 3 quy tắc phản hồi ngắn gọn đặt vào mục `Instructions` của Gem để đảm bảo trợ lý chỉ tư vấn đúng dải nhiệt độ 0 - 4 độ C trong `BioFresh_Customer_KB.md`.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng sàng lọc 6 đoạn ghi chú thô kèm lý do.
  - (2) Nội dung hoàn chỉnh của tệp `BioFresh_Customer_KB.md`.
  - (3) 3 quy tắc Instructions neo chặt phản hồi vào tài liệu.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Rà soát toàn bộ 6 đoạn ghi chú thô `MD_01..MD_06` (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên tập các đoạn hợp lệ thành một tệp văn bản chuẩn hóa bằng Markdown (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Viết 3 quy tắc phản hồi ngắn gọn đặt vào mục `Instructions` của Gem (25% - 2.5 điểm):**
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
