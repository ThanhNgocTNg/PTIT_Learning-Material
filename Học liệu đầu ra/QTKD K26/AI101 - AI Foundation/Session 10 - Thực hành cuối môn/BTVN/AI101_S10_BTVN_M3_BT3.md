# Bài tập về nhà: Đánh giá giới hạn kỹ thuật và rủi ro vận hành thực tế của giải pháp Gemini Gems tại Tập đoàn giả định VinaHorizon Group

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Ở chặng cuối của dự án Final Project, hội đồng chấm thi doanh nghiệp tại Tập đoàn giả định VinaHorizon Group luôn đặt câu hỏi phản biện: *'Giải pháp Gemini Gems của nhóm bạn giải quyết tốt phần nào ngay hôm nay, và có những giới hạn kỹ thuật nào chưa thể làm thay hệ thống phần mềm lõi của tập đoàn?'*. Người trình bày xuất sắc là người hiểu rõ cả năng lực lẫn giới hạn thực tế của công cụ.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng nhóm Trình bày Giải pháp Dự án Cuối môn (Solution Lead) tại Tập đoàn giả định VinaHorizon Group**. Một số thành viên trong nhóm đang viết báo cáo khẳng định rằng nguyên mẫu Gemini Gems có thể tự động trừ điểm thẻ hội viên theo thời gian thực, tự kiểm tra tồn kho từng cửa hàng FreshMart+ trên toàn quốc và cam kết chính xác 100% không bao giờ sai. Bạn cần rà soát lại các tuyên bố này dựa trên nguyên lý hoạt động của Gemini Gems để lập báo cáo đánh giá khách quan, trung thực.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 tính năng kỳ vọng từ phía bộ phận kinh doanh Tập đoàn giả định VinaHorizon Group cần thẩm định tính khả thi trên Gemini Gems:

<div class="overflow-x-auto">

| Ma_YC | Yeu_Cau_Nghiep_Vu_Tu_Phong_Kinh_Doanh | Nguon_Du_Lieu_Can_Thiet |
| :--- | :--- | :--- |
| YC_01 | Giải đáp quy chế tích điểm hội viên FreshClub và điều kiện đổi trả hàng tươi sống 24h | Văn bản quy chế chính thức ổn định theo quý (PDF/Markdown) |
| YC_02 | Hướng dẫn quy trình 4 bước cho nhân viên cửa hàng mới xử lý khi tem giá kệ lệch với máy POS | Sổ tay SOP vận hành cửa hàng chuẩn hóa |
| YC_03 | Kiểm tra xem lúc 17h15 hôm nay cửa hàng FreshMart+ số 42 Cầu Giấy còn mấy khay thịt ba rọi BioFresh | Cơ sở dữ liệu tồn kho ERP thời gian thực thay đổi từng phút |
| YC_04 | Thực hiện lệnh hoàn 150.000 VND trực tiếp vào ví thanh toán ngân hàng của khách hàng ngay trong khung chat | Hệ thống cổng thanh toán lõi có xác thực bảo mật giao dịch |
| YC_05 | Tính nhẩm ước lượng mức chiết khấu thương mại tham khảo theo bảng bậc thang doanh số tháng cho đại lý GT | Bảng biểu bậc thang chiết khấu cố định trong tài liệu KB |
| YC_06 | Tra cứu lịch sử mua hàng cá nhân 6 tháng qua của một số điện thoại khách hàng bất kỳ | Hệ thống CRM nội bộ chứa dữ liệu định danh cá nhân PII bảo mật |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân loại 6 yêu cầu `YC_01..YC_06` thành 2 nhóm rõ rệt: (a) **Khả thi ngay với Gemini Gems** (dựa trên Instructions + tệp Knowledge tĩnh) và (b) **Nằm ngoài giới hạn của Gemini Gems độc lập** (đòi hỏi tích hợp API hệ thống lõi ERP/CRM/Payment và xác thực bảo mật).
2. Phân tích 3 giới hạn cốt lõi của một giải pháp chatbot dựng trên Gemini Gems khi áp dụng vào tập đoàn bán lẻ lớn (tính tĩnh của tệp Knowledge Base khi dữ liệu đổi từng phút, không có quyền thực thi giao dịch hệ thống, và rủi ro xác suất của mô hình ngôn ngữ lớn).
3. Đề xuất phương án xử lý khéo léo trong `Instructions` của Gem khi người dùng hỏi các yêu cầu thuộc nhóm (b) như `YC_03`, `YC_04`, `YC_06` để trải nghiệm khách hàng vẫn trọn vẹn, chuyên nghiệp.
4. Đề xuất lộ trình kiến trúc mở rộng 2 giai đoạn cho Tập đoàn giả định VinaHorizon Group: xác định rõ những nghiệp vụ nào tiếp tục vận hành tối ưu trên `Gemini Gems` (Giai đoạn 1) và những nghiệp vụ nào cần tích hợp hệ thống chatbot kết nối API ERP/CRM thời gian thực (Giai đoạn 2).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân loại tính khả thi của `YC_01..YC_06`.
  - (2) Phân tích 3 giới hạn kỹ thuật thực tế của Gemini Gems.
  - (3) Kịch bản điều hướng thông minh khi gặp yêu cầu cần hệ thống thời gian thực.
  - (4) Bản đề xuất lộ trình phân tầng kiến trúc triển khai giải pháp AI Chatbot 2 giai đoạn khả thi cho Tập đoàn giả định VinaHorizon Group.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân loại 6 yêu cầu `YC_01..YC_06` thành 2 nhóm rõ rệt (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích 3 giới hạn cốt lõi của một giải pháp chatbot dựng trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đề xuất phương án xử lý khéo léo trong `Instructions` của Gem khi người (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đề xuất lộ trình kiến trúc mở rộng 2 giai đoạn cho Tập đoàn (20% - 2.0 điểm):**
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
