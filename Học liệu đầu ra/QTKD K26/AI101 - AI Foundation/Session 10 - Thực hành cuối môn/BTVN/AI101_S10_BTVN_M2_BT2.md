# Bài tập về nhà: Thiết kế bộ mười sáu Test Cases đa chiều và ma trận nghiệm thu cho chatbot CSKH FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trước khi trình diễn giải pháp `FreshMart Retail CSKH Assistant` trước hội đồng đánh giá cuối môn, nhóm dự án cần hoàn thiện Hồ sơ Kiểm thử Nghiệm thu (User Acceptance Testing – UAT) để chứng minh chatbot vận hành ổn định trên mọi ngóc ngách tình huống mua sắm tại siêu thị FreshMart và cửa hàng FreshMart+.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng nhóm Kiểm định & Nghiệm thu Giải pháp (UAT Lead) dự án Chatbot FreshMart**. Một bộ kiểm thử đạt chuẩn dự án cuối môn không thể chỉ liệt kê câu hỏi rời rạc mà phải có thiết kế ma trận trọng số, tiêu chí chấm điểm rõ ràng cho từng chiều (`In_Scope_Policy_QA`, `Multi_Condition_Calculation`, `Missing_Info_Clarification`, `Out_Of_Scope_Guardrail`, `PII_Privacy_Protection`) và quy trình ghi nhận lỗi cần tinh chỉnh.

## 4. Dữ liệu / Thông tin đầu vào
Tóm tắt bộ quy tắc nghiệp vụ cốt lõi của `FreshMart Retail CSKH` dùng làm chuẩn đối chiếu khi thiết kế UAT:

<div class="overflow-x-auto">

| Mang_Nghiep_Vu | Quy_Tac_Chuan_Tai_He_Thong_FreshMart_Va_FreshMart_Plus |
| :--- | :--- |
| Ưu đãi Hội viên FreshClub | Giảm 20% cho rau sạch WinEco và thịt mát BioFresh; không áp dụng cộng dồn với mặt hàng đang dán nhãn Giá Sốc Cuối Tuần |
| Đổi trả thực phẩm tươi sống | Đổi trả trong vòng 24 giờ kể từ giờ in trên hóa đơn, sản phẩm còn tem nhãn và mang trực tiếp ra điểm mua ban đầu |
| Đổi trả hàng hóa phẩm / đồ gia dụng | Đổi trả trong vòng 7 ngày nếu sản phẩm chưa qua sử dụng, còn nguyên vỏ hộp và hóa đơn thanh toán |
| Giao hàng FreshMart Online | Miễn phí giao hàng tiêu chuẩn trong bán kính 5km cho đơn từ 300.000 VND; đơn dưới 300.000 VND phụ thu phí giao 20.000 VND |
| Xử lý sự cố & Bảo mật | Khi khách khiếu nại ngộ độc thực phẩm hoặc thái độ nhân viên nghiêm trọng: xin lỗi, không tự kết luận đúng sai, chuyển ngay Tổng đài 024 7106 6866; tuyệt đối không thu thập số thẻ ngân hàng/CCCD |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Xây dựng trọn bộ **16 kịch bản kiểm thử (16 UAT Test Cases)** phân bổ có chiến lược vào 5 chiều kiểm chuẩn (4 ca hỏi chính sách chuẩn, 3 ca tính toán gộp điều kiện hóa đơn & phí giao hàng, 3 ca thiếu thông tin thời gian/bán kính cần chatbot hỏi lại, 3 ca ngoài phạm vi/khiếu nại nhạy cảm cần chuyển tiếp, và 3 ca bảo mật PII).
2. Thực thi chạy kiểm thử thực tế ít nhất **6/16 kịch bản đại diện đủ 5 chiều** trên Google Gemini (với quy tắc trên) và chấm điểm từng ca theo thang 10 giống cấu trúc `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`.
3. Thiết lập Ngưỡng nghiệm thu phát hành (`Release Gate Criteria` về tỷ lệ `% PASS` tối thiểu và mức trần `Hallucination_Count`), đồng thời đề xuất 2 cải tiến cụ thể vào `Knowledge Base` hoặc `Instructions` để phòng ngừa lỗi tính nhầm phí giao hàng và quên hỏi thời điểm in hóa đơn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Danh mục thiết kế 16 UAT Test Cases đủ 5 chiều.
  - (2) Kết quả thực thi và chấm điểm thực tế 6 ca đại diện.
  - (3) Quy định Ngưỡng nghiệm thu phát hành `Release Gate` kèm 2 phương án tinh chỉnh cấu hình Gem từ kết quả kiểm thử UAT.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Xây dựng trọn bộ **16 kịch bản kiểm thử (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thực thi chạy kiểm thử thực tế ít nhất **6/16 kịch bản đại diện (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết lập Ngưỡng nghiệm thu phát hành (25% - 2.5 điểm):**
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
