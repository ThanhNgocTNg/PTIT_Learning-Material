# Bài tập về nhà: Tổng hợp báo cáo nghiệm thu Final Project và hoạch định lộ trình nhân rộng AI Chatbot tại Tập đoàn giả định VinaHorizon Group

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Sau khi hoàn thành việc xây dựng nguyên mẫu trên Gemini Gems, chuẩn hóa Knowledge Base và vượt qua bộ Test Cases kiểm chuẩn, bước cuối cùng quyết định điểm xuất sắc của Dự án cuối môn là lập **Báo cáo Tổng kết Nghiệm thu & Lộ trình Nhân rộng Giải pháp (Executive Final Report & Rollout Roadmap)** gửi Ban Điều hành Tập đoàn giả định VinaHorizon Group.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng Nhóm Dự án Tốt nghiệp Học phần AI101 (Capstone Project Manager) báo cáo Ban Điều hành Tập đoàn giả định VinaHorizon Group**. Ban Điều hành không có thời gian đọc hàng chục trang nhật ký kỹ thuật vụn vặt; họ cần một bản báo cáo điều hành súc tích kết nối xuyên suốt toàn bộ hành trình từ bài toán kinh doanh ban đầu -> kiến trúc giải pháp -> bằng chứng số liệu kiểm thử đạt chuẩn -> cơ chế kiểm soát rủi ro -> lộ trình triển khai thí điểm đến nhân rộng có kiểm soát.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp kết quả kiểm chuẩn cuối kỳ của 4 đơn vị thành viên trích xuất từ `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` (160 kịch bản):

<div class="overflow-x-auto">

| Don_Vi_Kinh_Doanh | So_Kich_Ban_Test | Ty_Le_PASS_Ban_Dau_v1 | Ty_Le_PASS_Sau_Toi_Uu_v2 | Diem_Chinh_Xac_TB_v2 | Do_Tre_TB_Giay |
| :--- | :--- | :--- | :--- | :--- | :--- |
| FreshMart Retail CSKH | 40 | 90,0% (36/40) | 100,0% (40/40) | 9,4 / 10 | 2,1 giây |
| HorizonFoods Dai ly GT | 40 | 87,5% (35/40) | 97,5% (39/40) | 9,2 / 10 | 2,4 giây |
| TeaHouse Loyalty | 40 | 92,5% (37/40) | 100,0% (40/40) | 9,5 / 10 | 1,9 giây |
| BioFresh Truy xuat Nguon goc | 40 | 90,0% (36/40) | 97,5% (39/40) | 9,3 / 10 | 2,0 giây |
| Toàn Tập đoàn (Tổng / Trung bình) | 160 | 90,0% (144/160) | 98,75% (158/160) | 9,35 / 10 | 2,1 giây |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Tổng hợp **Bản Tóm tắt Điều hành (Executive Summary)** đánh giá thành quả cải thiện từ phiên bản `v1` (tỷ lệ PASS 90,0% = 144/160 ca) lên phiên bản tối ưu `v2` (tỷ lệ PASS 98,75% = 158/160 ca, điểm chính xác trung bình đạt 9,35/10), chỉ rõ ý nghĩa kinh doanh của 2 ca biên còn lại (1,25%) cần cơ chế con người hậu kiểm.
2. Hệ thống hóa **Kiến trúc Chuẩn 4 Trụ cột** đã giúp giải pháp thành công xuyên suốt môn học AI101: (1) Tư duy phân tích yêu cầu & cấu trúc Prompting, (2) Thiết kế Instructions chuyên biệt có rào chắn, (3) Quản trị Knowledge Base sạch xung đột, và (4) Kiểm thử đa chiều chống ảo giác & bảo vệ PII.
3. Thiết kế **Lộ trình Triển khai Thực tế 3 Giai đoạn (Pilot -> Scale -> Enterprise Integration)** trong 6 tháng tới cho Tập đoàn giả định VinaHorizon Group, nêu rõ phạm vi áp dụng, điều kiện chuyển giai đoạn (Exit Criteria) và vai trò phối hợp giữa con người với AI ở từng giai đoạn.
4. Sử dụng chuỗi 2 câu lệnh trên Google Gemini để hỗ trợ rà soát tính nhất quán số liệu và chuẩn hóa văn phong quản trị cho bản báo cáo điều hành cuối cùng (đính kèm câu lệnh đã dùng).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Tóm tắt điều hành & phân tích kết quả Benchmark `v1` vs `v2`.
  - (2) Hệ thống hóa kiến trúc 4 trụ cột AI101.
  - (3) Lộ trình triển khai 3 giai đoạn (Pilot - Scale - Integration).
  - (4) Minh chứng câu lệnh tự rà soát chất lượng báo cáo.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Tổng hợp **Bản Tóm tắt Điều hành (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Hệ thống hóa **Kiến trúc Chuẩn 4 Trụ cột** đã giúp giải pháp thành (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế **Lộ trình Triển khai Thực tế 3 Giai đoạn (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Sử dụng chuỗi 2 câu lệnh trên Google Gemini để hỗ trợ rà soát (20% - 2.0 điểm):**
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
