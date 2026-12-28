# Bài tập về nhà: Thiết kế ma trận đánh giá rủi ro ảo giác và cơ chế kiểm duyệt con người cho 4 phòng ban trọng yếu tại NovaCare Retail

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Tổng hợp Session 01: Ma trận quản trị rủi ro ảo giác và phân quyền quyết định
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Khi mở rộng triển khai AI tạo sinh sang quy mô toàn hệ thống NovaCare Retail giai đoạn 2024 - 2026, Ban Điều hành nhận thấy không thể áp dụng cùng một mức kiểm duyệt cứng nhắc cho mọi phòng ban: kiểm duyệt quá lỏng ở khối Dược và Tài chính gây rủi ro lớn, nhưng kiểm duyệt quá nhiều tầng ở khâu lên ý tưởng Marketing lại làm mất lợi thế tốc độ.

## 3. Tình huống
Bạn là `Junior Business Analyst` phụ trách kiểm thử quy trình. Bạn được giao thiết kế Ma trận Quản trị Rủi ro Ảo giác và Cơ chế Kiểm duyệt Con người (Human-in-the-Loop Governance Matrix) bao phủ 8 bài toán đại diện cho 4 khối nghiệp vụ: Dược Bình An, Bán lẻ NovaTech, Marketing và Tài chính - Kế toán.

## 4. Dữ liệu / Thông tin đầu vào
Bảng hồ sơ 8 bài toán ứng dụng AI đại diện cho 4 khối nghiệp vụ tại NovaCare Retail (trích lọc mở rộng từ `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Bai_Toan | Khoi_Nghiep_Vu | Ten_Tac_Vu_Nghiep_Vu | Phuong_Thuc_Tuong_Tac | Tan_Suat_Thang | Muc_Thiet_Hai_Neu_Sai | TG_Thu_Cong_Phut |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GOV_01 | Marketing | Lên 10 ý tưởng thông điệp chủ đạo chiến dịch Back-to-School | Văn bản | 40 lượt | Thấp (chỉ dùng nội bộ chọn lọc) | 60 |
| GOV_02 | Marketing | Xuất bản bảng so sánh giá và thông số kỹ thuật lên trang chủ NovaTech | Văn bản + Bảng biểu | 120 lượt | Cao (khiếu nại giá & uy tín thương hiệu) | 45 |
| GOV_03 | Bán lẻ NovaTech | Tổng hợp ý kiến ẩn danh của khách hàng trải nghiệm khu vực gaming | Tệp CSV ẩn danh | 80 lượt | Thấp | 50 |
| GOV_04 | Bán lẻ NovaTech | Phê duyệt đổi sản phẩm mới ngoài quy định cho khách doanh nghiệp | Biên bản hồ sơ | 30 lượt | Cao (thất thoát chi phí bảo hành) | 35 |
| GOV_05 | Dược Bình An | Biên tập bài kiến thức dinh dưỡng tăng đề kháng mùa lạnh | Văn bản + Tài liệu y văn | 60 lượt | Trung bình - Cao (uy tín chuyên môn) | 65 |
| GOV_06 | Dược Bình An | Hướng dẫn phối hợp thuốc kê đơn cho người cao tuổi đa bệnh lý | Đơn thuốc & Hồ sơ | 500 lượt | Đặc biệt nghiêm trọng (an toàn tính mạng) | 25 |
| GOV_07 | Tài chính - Kế toán | Đọc trích xuất bảng kê chi phí văn phòng phẩm từ PDF số hóa | Tài liệu PDF | 90 lượt | Trung bình (lệch số liệu hạch toán) | 40 |
| GOV_08 | Tài chính - Kế toán | Ký lệnh giải ngân thanh toán công nợ nhà cung cấp cuối kỳ | Chứng từ ngân hàng | 50 lượt | Đặc biệt nghiêm trọng (rủi ro tài chính) | 30 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế công thức hoặc thang chấm điểm phân tầng rủi ro cho mỗi bài toán dựa trên 2 trục: Xác suất phát sinh ảo giác của LLM (Thấp / Trung bình / Cao) và Mức độ trọng yếu của hậu quả nếu xảy ra sai sót (Nội bộ nhẹ / Thương hiệu - Kế toán / Pháp lý - Y tế - Thanh toán), từ đó xếp hạng cả 8 bài toán `GOV_01..GOV_08`.
2. Xác lập 4 mô hình vận hành chuẩn tương ứng với 4 mức rủi ro: (Mức 1) AI tạo nháp - Nhân viên tự rà soát nhanh; (Mức 2) AI xử lý kèm tài liệu nguồn - Chuyên viên đối soát chéo từng số liệu; (Mức 3) AI soạn khung từ tài liệu chuẩn - Chuyên gia có chứng chỉ phê duyệt bắt buộc; (Mức 4) Con người thực hiện và quyết định 100%.
3. Thực hành trên Google Gemini cho bài toán `GOV_02` hoặc `GOV_05`: cung cấp một đoạn thông tin gốc ngắn và yêu cầu Gemini tạo bản nháp kèm tự đánh dấu `[CAN_KIEM_CHUNG]` vào mọi con số hoặc khẳng định chuyên môn để hỗ trợ người kiểm duyệt.
4. Ước tính tổng số giờ lao động tiết kiệm được mỗi tháng trên toàn tập đoàn đối với các bài toán được phép áp dụng AI (tính theo `Tan_Suat_Thang`) và đề xuất quy định lưu vết kiểm toán (Audit Trail).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Ma trận chấm điểm rủi ro 2 trục và bảng xếp hạng mô hình vận hành (Mức 1 đến Mức 4) cho cả 8 bài toán `GOV_01..GOV_08`.
  - (2) Đặc tả chi tiết trách nhiệm người thực hiện và người phê duyệt ở từng mô hình vận hành.
  - (3) Minh chứng thực nghiệm kỹ thuật gắn nhãn `[CAN_KIEM_CHUNG]` trên Google Gemini cho `GOV_02` hoặc `GOV_05`.
  - (4) Bảng tính tổng số giờ tiết kiệm/tháng hợp lệ và cơ chế lưu vết kiểm toán nội bộ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế công thức hoặc thang chấm điểm phân tầng rủi ro cho mỗi (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xác lập 4 mô hình vận hành chuẩn tương ứng với 4 mức rủi ro (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hành trên Google Gemini cho bài toán `GOV_02` hoặc `GOV_05` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Ước tính tổng số giờ lao động tiết kiệm được mỗi tháng trên toàn (20% - 2.0 điểm):**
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
