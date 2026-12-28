# Bài tập về nhà: Phân tích hiệu quả tương tác đa phương thức văn bản và tài liệu hóa đơn trên Google Gemini tại NovaCare Retail

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 3: Làm quen với Google Gemini (Tương tác đa phương thức)
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Phòng Kế toán và Mua hàng NovaCare Retail mỗi tháng tiếp nhận hàng nghìn chứng từ giao nhận phụ kiện công nghệ, bảng báo giá PDF và ảnh chụp biên bản kiểm đếm tại kho cửa hàng NovaTech. Khả năng tiếp nhận đa phương thức (Multimodal: văn bản, hình ảnh, tệp tài liệu bảng biểu) của Google Gemini mở ra cơ hội giảm thời gian nhập liệu thủ công, nhưng độ chính xác còn phụ thuộc mạnh vào chất lượng tệp đầu vào.

## 3. Tình huống
Bạn là Chuyên viên Cải tiến Quy trình Nội bộ tại Khối Tài chính - Kế toán NovaCare Retail. Trưởng phòng giao cho bạn bộ kết quả thử nghiệm 8 lượt xử lý đa phương thức trên Google Gemini để phân tích: định dạng đầu vào nào mang lại mức tiết kiệm thời gian tốt nhất và trường hợp nào tiềm ẩn rủi ro sai số con số kế toán cần khâu đối soát kép.

## 4. Dữ liệu / Thông tin đầu vào
Bảng số liệu 8 lượt thử nghiệm tương tác đa phương thức tại bộ phận Mua hàng - Kế toán NovaCare Retail (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Luot | Dinh_Dang_Dau_Vao | Tac_Vu_Xu_Ly | Chat_Luong_Tep_Nguon | Thoi_Gian_Thu_Cong_Phut | Thoi_Gian_Co_AI_Phut | Ty_Le_Khop_Ky_Tu_Pct | Loi_Phat_Hien |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MM_01 | PDF văn bản số (Digital PDF) | Trích xuất danh mục 15 mã cáp sạc và đơn giá chào hàng | Rõ nét 100% | 40 | 12 | 99.5 | Không lỗi |
| MM_02 | Ảnh chụp điện thoại thiếu sáng | Đọc số lượng thực nhận trên phiếu giao hàng viết tay | Mờ, nghiêng góc | 30 | 22 | 68.0 | Nhầm số 3 thành số 8 ở cột số lượng |
| MM_03 | Tệp bảng biểu CSV ẩn danh | Tổng hợp chênh lệch thời gian giao hàng của 5 nhà cung cấp | Chuẩn UTF-8 | 50 | 15 | 99.0 | Không lỗi |
| MM_04 | Ảnh chụp màn hình bảng giá | Chuyển bảng chiết khấu phụ kiện ốp lưng thành bảng Markdown | Độ phân giải cao | 25 | 9 | 98.0 | Lệch 1 ký tự tên mã màu |
| MM_05 | Ảnh chụp hóa đơn giấy nhàu | Trích xuất mã số thuế và tổng tiền thanh toán trước thuế | Nếp gấp ngang dòng tổng | 20 | 16 | 74.0 | Đọc thiếu 1 chữ số 0 ở hàng nghìn |
| MM_06 | Tài liệu Word hợp đồng mẫu | Đối chiếu điều khoản phạt giao hàng chậm giữa 2 bản dự thảo | Văn bản chuẩn | 55 | 18 | 97.5 | Không lỗi số liệu |
| MM_07 | Ảnh chụp tem nhãn thùng hàng | Lấy danh sách số Serial/IMEI lô tai nghe không dây | Bị bóng lóa đèn kho | 35 | 25 | 71.5 | Nhầm chữ O và số 0 trong dãy IMEI |
| MM_08 | Văn bản thuần túy | Soạn email nhắc nhà cung cấp gửi bổ sung biên bản bàn giao | Văn bản rõ | 15 | 5 | 100.0 | Không lỗi |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Tính toán tổng thời gian thủ công, tổng thời gian khi có AI hỗ trợ và tỷ lệ tiết kiệm thời gian trung bình của nhóm tệp nguồn chất lượng cao (`MM_01`, `MM_03`, `MM_04`, `MM_06`, `MM_08`) so với nhóm ảnh chụp vật lý kém chất lượng (`MM_02`, `MM_05`, `MM_07`).
2. Tạo một bảng báo giá phụ kiện giả định ngắn (5 mặt hàng cáp sạc/chuột không dây, không chứa thông tin mật) dưới dạng ảnh chụp màn hình hoặc tệp tài liệu, tải lên Google Gemini để thực hành trích xuất sang bảng Markdown và kiểm tra độ chính xác cộng tổng.
3. Từ các lỗi thực tế ở `MM_02`, `MM_05`, `MM_07`, đề xuất bộ tiêu chuẩn kỹ thuật cho tệp đầu vào đa phương thức và quy định kiểm tra chéo các trường số liệu trọng yếu (số lượng, tổng tiền, mã số thuế, dãy IMEI) tại NovaCare Retail.
4. Đánh giá hệ quả sai lệch dây chuyền lên báo cáo công nợ và thuế nếu kế toán viên NovaCare Retail bỏ qua bước hậu kiểm thủ công đối với nhóm chứng từ chụp ảnh vật lý có tỷ lệ khớp ký tự dưới 75% trong bảng dữ liệu.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích định lượng so sánh hiệu suất tiết kiệm thời gian và độ chính xác giữa hai nhóm định dạng đầu vào đa phương thức.
  - (2) Minh chứng thực hành tải tệp/ảnh báo giá giả định lên Google Gemini kèm bảng kết quả trích xuất và kiểm tra tổng cộng.
  - (3) Bộ quy định chuẩn hóa chất lượng tệp đầu vào và quy trình đối soát con số kế toán cho nhân viên NovaCare Retail.
  - (4) Phân tích tác động rủi ro sai số kế toán dây chuyền và ngưỡng chất lượng tệp tối thiểu cho phép trích xuất bán tự động.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Tính toán tổng thời gian thủ công (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Tạo một bảng báo giá phụ kiện giả định ngắn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Từ các lỗi thực tế ở `MM_02` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá hệ quả sai lệch dây chuyền lên báo cáo công nợ và (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 600 - 750 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.
