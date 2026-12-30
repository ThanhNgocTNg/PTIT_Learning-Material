# Bài tập về nhà: Thiết kế bộ quy tắc phân quyền sử dụng Google Gemini và bảo vệ dữ liệu cá nhân cho hệ thống NovaTech và Bình An

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Tổng hợp Session 01: Quản trị sử dụng AI có trách nhiệm và bảo mật thông tin
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
NovaCare Retail vận hành song song hai mảng bán lẻ có mức độ nhạy cảm dữ liệu rất khác nhau giai đoạn 2024 - 2026: mảng công nghệ điện máy (NovaTech) và mảng chăm sóc sức khỏe - dược phẩm (Nhà thuốc & Tiêm chủng Bình An). Khi hàng chục nghìn cán bộ nhân viên bắt đầu tiếp cận các công cụ Generative AI như Google Gemini, tập đoàn cần một khung quy định thống nhất nhưng có phân tầng theo mức độ nhạy cảm dữ liệu để tuân thủ Nghị định bảo vệ dữ liệu cá nhân.

## 3. Tình huống
Bạn là `Junior` phụ trách mảng Quản trị Dữ liệu và Tuân thủ AI (AI Governance & Data Privacy Lead) tại Hội sở NovaCare Retail. Ban Tổng Giám đốc yêu cầu bạn thiết kế Bản quy định phân tầng dữ liệu và quyền sử dụng Google Gemini áp dụng chung cho toàn tập đoàn, giải quyết hoàn toàn tình trạng nhân viên chưa phân biệt được loại dữ liệu nào được phép đưa vào AI.

## 4. Dữ liệu / Thông tin đầu vào
Bảng khảo sát hiện trạng 8 nhóm dữ liệu đang phát sinh hàng ngày tại NovaTech và Bình An (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Nhom_DL | Ten_Nhom_Du_Lieu | Don_Vi_Phat_Sinh | Vi_Du_Truong_Thong_Tin | Tan_Suat_Nhan_Vien_Muon_Dung_AI | Rui_Ro_Phap_Ly_Thuong_Hieu |
| :--- | :--- | :--- | :--- | :--- | :--- |
| DG_01 | Thông số kỹ thuật hãng công bố | NovaTech | CPU, RAM, kích thước màn hình, dung lượng pin công khai | Rất cao | Thấp (chỉ cần chống ảo giác thông số) |
| DG_02 | Thể lệ khuyến mãi đã đăng website | NovaTech & Bình An | Thời gian áp dụng, mức giảm giá niêm yết công khai | Cao | Thấp |
| DG_03 | Phản hồi dịch vụ khách hàng thô | CSKH Tập đoàn | Nội dung khen chê kèm tên, SĐT, mã đơn hàng khách | Rất cao | Cao về lộ PII cá nhân nếu chưa ẩn danh |
| DG_04 | Hồ sơ đơn thuốc và lịch sử bệnh lý | Bình An | Chẩn đoán bệnh, thuốc kê đơn, mã BHYT, tuổi bệnh nhân | Trung bình | Đặc biệt nghiêm trọng (dữ liệu cá nhân nhạy cảm y tế) |
| DG_05 | Biên bản kiểm điểm & bảng lương nhân sự | Nhân sự Tập đoàn | Họ tên nhân viên, thu nhập thực nhận, mức phạt nội quy | Thấp | Nghiêm trọng về bảo mật nội bộ và lao động |
| DG_06 | Tài liệu quy trình phục vụ quầy chuẩn | Đào tạo Nội bộ | Các bước chào hỏi, quy chuẩn đồng phục, trưng bày kệ | Cao | Thấp - Trung bình |
| DG_07 | Hợp đồng mua sỉ & biểu chiết khấu nhà cung cấp | Mua hàng Tập đoàn | Giá nhập gốc, thưởng doanh số năm (Rebate) của hãng | Trung bình | Đặc biệt nghiêm trọng (bí mật kinh doanh cốt lõi) |
| DG_08 | Báo cáo khảo sát thị trường ẩn danh | Marketing Chiến lược | Tỷ lệ nhận biết thương hiệu theo nhóm tuổi tổng hợp | Cao | Thấp |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế Hệ thống phân loại dữ liệu 4 cấp độ (Đèn Xanh - Công khai / Đèn Vàng - Nội bộ phổ thông / Đèn Cam - Có chứa PII bắt buộc ẩn danh hóa / Đèn Đỏ - Mật kinh doanh & Y tế nhạy cảm tuyệt đối cấm đưa lên AI công cộng) và ánh xạ chính xác cả 8 nhóm dữ liệu `DG_01..DG_08` vào 4 cấp độ đó.
2. Xây dựng Quy chuẩn kỹ thuật ẩn danh hóa bắt buộc dành riêng cho cấp độ Đèn Cam (`DG_03`), quy định rõ cách biến đổi từng loại định danh (Họ tên, SĐT, địa chỉ, mã đơn, email, IMEI) trước khi mở cửa sổ Google Gemini.
3. Sử dụng Google Gemini để kiểm nghiệm thực tế: nhập quy chuẩn phân loại 4 cấp độ bạn vừa thiết kế và yêu cầu Gemini sinh ra 4 tình huống đố vui nhanh (Mini Case) để kiểm tra mức độ hiểu bài của nhân viên mới giữa NovaTech và Bình An, sau đó rà soát và hiệu chỉnh lại đáp án.
4. Thiết kế Cơ chế giám sát, báo cáo sự cố và trách nhiệm giải trình (Accountability) khi nhân viên phát hiện bản thân hoặc đồng nghiệp lỡ dán dữ liệu Đèn Đỏ lên công cụ AI hoặc khi AI sinh thông tin sai lệch ra bên ngoài.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Khung phân loại dữ liệu 4 cấp độ (Xanh - Vàng - Cam - Đỏ) kèm bảng ánh xạ và quy tắc hành động cho `DG_01..DG_08`.
  - (2) Quy chuẩn kỹ thuật ẩn danh hóa chi tiết cho dữ liệu cấp độ Đèn Cam.
  - (3) Minh chứng câu lệnh và bộ 4 tình huống kiểm tra nhân viên mới được tạo và hiệu chỉnh cùng Google Gemini.
  - (4) Quy trình ứng phó sự cố dữ liệu AI và phân định trách nhiệm giải trình cấp tập đoàn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế Hệ thống phân loại dữ liệu 4 cấp độ (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xây dựng Quy chuẩn kỹ thuật ẩn danh hóa bắt buộc dành riêng cho (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Sử dụng Google Gemini để kiểm nghiệm thực tế (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết kế Cơ chế giám sát, báo cáo sự cố và trách nhiệm giải trình (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 650 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
