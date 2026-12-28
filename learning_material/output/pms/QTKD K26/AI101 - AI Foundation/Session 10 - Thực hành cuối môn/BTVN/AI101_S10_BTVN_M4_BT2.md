# Bài tập về nhà: Thiết kế cơ chế phân luồng đa tình huống và chuyển tiếp nhân sự cho trợ lý O2O Tập đoàn giả định VinaHorizon Group

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khách hàng mua sắm hợp kênh (O2O – Online to Offline) tại hệ sinh thái Tập đoàn giả định VinaHorizon Group thường gửi những câu hỏi pha trộn nhiều vấn đề trong cùng một lượt chat: vừa hỏi quy định đổi trả, vừa phản ánh đơn giao trễ, lại vừa hỏi cách dùng ưu đãi hội viên. Một giải pháp AI Chatbot trưởng thành phải biết giải quyết phần nằm trong tri thức chuẩn và chuyển tiếp gọn gàng phần vượt thẩm quyền cho nhân sự chuyên trách.

## 3. Tình huống
Bạn đảm nhận vai trò **Kiến trúc sư Luồng Hội thoại & Vận hành CSKH (Conversational Flow Designer) dự án Capstone VinaHorizon**. Nếu chỉ thiết lập rào chắn cứng nhắc kiểu *'Câu hỏi này ngoài phạm vi, vui lòng gọi tổng đài'*, chatbot sẽ từ chối luôn cả những ý hỏi chính sách rất cơ bản nằm chung trong tin nhắn của khách, gây bức xúc không đáng có. Bạn cần thiết kế cơ chế **Phân tách Ý định Hỗn hợp & Chuyển tiếp Từng phần (Partial Resolution & Smart Escalation)**.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 5 tình huống hội thoại hỗn hợp thực tế của khách hàng O2O tại hệ sinh thái VinaHorizon:

<div class="overflow-x-auto">

| Ma_TH | Tin_Nhan_Hon_Hop_Cua_Khach_Hang | Phan_Trong_Pham_Vi_Chatbot | Phan_Can_Chuyen_Nhan_Vien_Con_Nguoi |
| :--- | :--- | :--- | :--- |
| O2O_01 | Đơn FreshMart Online đặt lúc 9h sáng quá 3 tiếng chưa giao, với cho mình hỏi đơn 350k cách siêu thị 4km có mất phí ship không? | Giải đáp quy định miễn phí giao hàng cho đơn >= 300.000đ trong bán kính 5km | Tra cứu trạng thái vận đơn trễ giờ thực tế -> Chuyển Điều phối Giao nhận Online |
| O2O_02 | Khay thịt BioFresh mua tối qua để ngăn mát sáng nay mở ra thấy mùi lạ, quy định đổi trả trong bao lâu và cửa hàng có cử người qua nhà lấy ngay được không? | Nêu quy định đổi trả thực phẩm tươi sống trong 24h kèm tem & hóa đơn | Khiếu nại chất lượng cảm quan thực phẩm & yêu cầu hỗ trợ tại nhà -> Chuyển Quản lý Cửa hàng / Tổng đài Ưu tiên |
| O2O_03 | Tiệm tạp hóa của anh tháng này nhập 65 triệu hàng Chinsu - HorizonNoodle thì đạt chiết khấu bậc mấy, tiện thể sửa giúp anh số tài khoản nhận thưởng sang ngân hàng mới nhé! | Tính mức chiết khấu bậc Vàng 6,5% cho doanh số >= 60 triệu/tháng | Thay đổi số tài khoản ngân hàng nhận thưởng (chứa PII/tài chính) -> Chuyển Kế toán Quản lý Đại lý |
| O2O_04 | Điểm Lá Trà TeaHouse có hạn dùng mấy tháng vậy shop, sao hôm qua mình mua tại quầy mà quên đọc số điện thoại giờ cộng bù giúp mình trên hóa đơn giấy này với! | Giải đáp thời hạn hiệu lực điểm Lá Trà là 12 tháng | Xét duyệt cộng điểm bổ sung từ hóa đơn giấy sau thanh toán -> Chuyển CSKH TeaHouse |
| O2O_05 | Cho hỏi rau WinEco hội viên FreshClub giảm bao nhiêu phần trăm và dự báo tuần sau giá cổ phiếu MSN tăng hay giảm? | Giải đáp mức giảm 20% rau WinEco cho hội viên FreshClub | Tư vấn đầu tư chứng khoán cổ phiếu -> Từ chối hoàn toàn theo quy tắc ngoài phạm vi pháp lý |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế **Quy trình Xử lý Tin nhắn Hỗn hợp 4 Bước** đặt trong `System Instructions` để chatbot luôn: (1) Tách tin nhắn của khách thành các ý nhỏ, (2) Trả lời chính xác ngay phần thông tin chính sách nằm trong Knowledge Base, (3) Nêu rõ phần yêu cầu nào cần hệ thống nội bộ/nhân sự xác minh, và (4) Cung cấp đúng đầu mối liên hệ kèm danh mục thông tin khách cần chuẩn bị sẵn (như mã đơn hàng, ảnh hóa đơn, không gửi số tài khoản/OTP vào chat).
2. Soạn thảo bản `Instructions` và `Knowledge Base` tích hợp đủ thông tin nền để xử lý trọn vẹn cả 5 ca `O2O_01..O2O_05`.
3. Chạy kiểm thử thực tế ít nhất **3 trong 5 tình huống hỗn hợp** trên Google Gemini để chứng minh chatbot thực hiện mượt mà cơ chế 'Giải quyết phần trong phạm vi + Chuyển tiếp thông minh phần vượt quyền'.
4. Đánh giá lợi ích của cơ chế này đối với điểm hài lòng khách hàng (CSAT) và tải lượng công việc của nhân viên tổng đài Tập đoàn giả định VinaHorizon Group.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Quy trình 4 bước xử lý tin nhắn hỗn hợp.
  - (2) Bản Instructions & KB tích hợp.
  - (3) Kết quả chạy thực nghiệm 3 ca hỗn hợp trên Google Gemini.
  - (4) Phân tích tác động lên CSAT và hiệu suất tổng đài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế **Quy trình Xử lý Tin nhắn Hỗn hợp 4 Bước** đặt trong (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo bản `Instructions` và `Knowledge Base` tích hợp đủ thông tin nền để (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy kiểm thử thực tế ít nhất **3 trong 5 tình huống hỗn hợp** (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá lợi ích của cơ chế này đối với điểm hài lòng khách hàng (20% - 2.0 điểm):**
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
