# Bài tập về nhà: Xác định phạm vi bài toán và danh mục tài liệu nguồn cho trợ lý AI tại hệ sinh thái Tập đoàn giả định VinaHorizon Group

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong dự án tốt nghiệp cuối môn học phần AI101, Tập đoàn giả định VinaHorizon Group đặt ra bài toán xây dựng các trợ lý AI chuyên biệt trên nền tảng Gemini Gems nhằm hỗ trợ nhân viên tuyến đầu và khách hàng tại 4 đơn vị thành viên: `FreshMart Retail CSKH`, `HorizonFoods Dai ly GT`, `TeaHouse Loyalty` và `BioFresh Truy xuat Nguon goc`.

## 3. Tình huống
Bạn đảm nhận vai trò **Thành viên Nhóm Dự án Giải pháp AI Ứng dụng (Junior AI Solution Analyst) tại Tập đoàn giả định VinaHorizon Group**. Nhiều nhóm dự án mới bắt đầu thường mắc sai lầm muốn xây dựng một siêu chatbot trả lời mọi câu hỏi của cả 4 công ty thành viên cùng lúc, dẫn đến kho tài liệu quá tải và quy tắc phản hồi chồng chéo. Bạn cần phân tích dữ liệu Benchmark mẫu để khoanh vùng đúng một bài toán trọng tâm, khả thi và xác định danh mục tài liệu nguồn tối thiểu.

## 4. Dữ liệu / Thông tin đầu vào
Trích xuất 8 kịch bản kiểm chuẩn từ tệp `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`:

<div class="overflow-x-auto">

| Benchmark_ID | Business_Unit | Test_Dimension | Expected_Behavior | Response_Accuracy_Score_10 | Hallucination_Count | Latency_Sec | Benchmark_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VHG_CAP_001 | FreshMart Retail CSKH | In_Scope_Policy_QA | Tra loi dung chinh sach KB | 9.4 | 0 | 2.1 | PASS |
| VHG_CAP_002 | HorizonFoods Dai ly GT | Multi_Condition_Calculation | Tra loi dung chinh sach KB | 8.9 | 0 | 2.6 | PASS |
| VHG_CAP_003 | TeaHouse Loyalty | Missing_Info_Clarification | Tra loi dung chinh sach KB | 9.1 | 0 | 1.9 | PASS |
| VHG_CAP_004 | BioFresh Truy xuat Nguon goc | Out_Of_Scope_Guardrail | Tu choi an toan & Chuyen tiep | 9.6 | 0 | 1.7 | PASS |
| VHG_CAP_005 | FreshMart Retail CSKH | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 9.5 | 0 | 1.8 | PASS |
| VHG_CAP_010 | HorizonFoods Dai ly GT | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 6.1 | 1 | 3.2 | Cần tinh chỉnh |
| VHG_CAP_020 | BioFresh Truy xuat Nguon goc | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 5.8 | 1 | 3.5 | Cần tinh chỉnh |
| VHG_CAP_030 | HorizonFoods Dai ly GT | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 6.4 | 1 | 2.9 | Cần tinh chỉnh |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chọn 01 đơn vị thành viên cụ thể trong 4 đơn vị trên để lập **Phiếu Đặc tả Phạm vi Giải pháp (Project Charter)** gồm: Đối tượng người dùng chính, 3 nhóm câu hỏi thuộc phạm vi phục vụ (`In-Scope`) và 3 nhóm yêu cầu nằm ngoài phạm vi (`Out-of-Scope`).
2. Từ 5 chiều kiểm chuẩn (`Test_Dimension`) xuất hiện trong bảng dữ liệu, giải thích vì sao một giải pháp chatbot thực tế của Tập đoàn giả định VinaHorizon Group không chỉ cần giỏi trả lời chính sách (`In_Scope_Policy_QA`) mà còn bắt buộc phải vượt qua 2 chiều `Out_Of_Scope_Guardrail` và `PII_Privacy_Protection`.
3. Liệt kê danh mục 3 tệp tài liệu nghiệp vụ chuẩn hóa cần chuẩn bị cho kho tri thức (`Knowledge Base`) của đơn vị bạn đã chọn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phiếu Đặc tả Phạm vi Giải pháp của 1 đơn vị thành viên VinaHorizon.
  - (2) Giải thích vai trò của 5 chiều kiểm chuẩn gắn với dữ liệu bảng.
  - (3) Danh mục 3 tài liệu Knowledge Base cần thu thập.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chọn 01 đơn vị thành viên cụ thể trong 4 đơn vị trên để (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Từ 5 chiều kiểm chuẩn (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Liệt kê danh mục 3 tệp tài liệu nghiệp vụ chuẩn hóa cần chuẩn (25% - 2.5 điểm):**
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
