# Bài tập về nhà: Ẩn danh hóa dữ liệu PII khách hàng trước khi tóm tắt lịch sử tư vấn trên Google Gemini tại Bình An

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 3: Làm quen với Google Gemini
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Hệ thống Nhà thuốc NovaCare Bình An phục vụ hàng triệu khách hàng mua dược phẩm và thực phẩm bảo vệ sức khỏe trên toàn quốc giai đoạn 2024 - 2026. Khi sử dụng công cụ AI tạo sinh công cộng như Google Gemini để tóm tắt ghi chú chăm sóc khách hàng, việc để lộ thông tin định danh cá nhân (PII) và tình trạng bệnh lý là vi phạm nghiêm trọng quy định bảo vệ dữ liệu cá nhân.

## 3. Tình huống
Bạn là Nhân viên Hỗ trợ Vận hành Chăm sóc Sức khỏe tại văn phòng Nhà thuốc Bình An. Đội ngũ tổng đài cần tóm tắt nhanh 7 phiếu ghi chú cuộc gọi nhắc lịch tái khám và bổ sung vitamin để bàn giao ca chiều, nhưng dữ liệu xuất thô từ CRM vẫn chứa nguyên họ tên, số điện thoại, căn cước công dân và địa chỉ nhà riêng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 phiếu ghi chú thô trước khi xử lý bảo mật (tham chiếu quy tắc trường `PII_Sensitivity` trong `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Phieu | Ho_Ten_Khach | So_Dien_Thoai | Thong_Tin_Dinh_Danh_Khac | Noi_Dung_Ghi_Chu_Cuoc_Goi | Muc_Dich_Tom_Tat |
| :--- | :--- | :--- | :--- | :--- | :--- |
| LC_P01 | Nguyen Van Minh | 0903112456 | CCCD 001082019283 | Khách hỏi lịch uống viên bổ khớp sau bữa sáng hay tối | Chuyển dược sĩ gọi lại |
| LC_P02 | Tran Thi Thu Ha | 0988776543 | Số 14 Ngõ 82 Cầu Giấy, HN | Khách phản ánh hộp siro ho giao thiếu cốc đong nhựa | Bổ sung phụ kiện đơn giao |
| LC_P03 | Le Hoang Nam | 0912334890 | Email nam.lh88@gmail.com | Khách muốn đổi sang lọ vitamin C hàm lượng 500mg không đường | Kiểm tra tồn kho quầy |
| LC_P04 | Pham Ngoc Lan | 0977654321 | Mã BHYT DN4790123847 | Khách nhờ giải thích cách bảo quản bút tiêm insulin trong tủ mát | Cảnh báo ưu tiên dược sĩ |
| LC_P05 | Vo Minh Quan | 0938119220 | Số 215 Nguyễn Trãi, Q1, TPHCM | Khách hỏi chương trình tích điểm đổi phiếu mua hàng tháng 11 | Tư vấn ưu đãi hội viên |
| LC_P06 | Dang Thanh Tam | 0965443210 | Ngày sinh 12/04/1965, STK 190348291 | Khách yêu cầu hoàn tiền đơn đặt nhầm máy đo huyết áp cổ tay | Chuyển bộ phận đối soát |
| LC_P07 | Bui Phuong Thao | 0944556789 | Số 08 Lê Lợi, Hải Châu, Đà Nẵng | Khách khen dược sĩ ca sáng hướng dẫn chi tiết lịch uống men vi sinh | Ghi nhận khen thưởng ca |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Nhận diện toàn bộ các trường và chi tiết thuộc nhóm dữ liệu định danh cá nhân (PII) hoặc thông tin nhạy cảm xuất hiện trong 7 phiếu ghi chú trên, sau đó lập phiên bản dữ liệu đã ẩn danh hóa hoàn toàn bằng mã giả (`[KH_01]..[KH_07]`, xóa/thay thế SĐT, CCCD, BHYT, STK, email, địa chỉ chi tiết).
2. Sử dụng đúng bản dữ liệu đã ẩn danh hóa để nhập lên Google Gemini kèm câu lệnh yêu cầu tóm tắt thành danh sách bàn giao ca phân theo mức độ khẩn cấp.
3. Kiểm tra lại kết quả phản hồi của Google Gemini để xác nhận: không lộ bất kỳ trường PII nào, giữ nguyên ý nghĩa nghiệp vụ của cả 7 phiếu và đánh dấu riêng các phiếu liên quan đến chuyên môn y dược (`LC_P01`, `LC_P04`) cho dược sĩ có chứng chỉ xử lý.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Danh mục các loại PII phát hiện được và bảng dữ liệu 7 dòng sau khi đã ẩn danh hóa đúng chuẩn.
  - (2) Câu lệnh thực tế gửi lên Google Gemini kèm bản chụp hoặc trích xuất toàn văn kết quả tóm tắt bàn giao ca.
  - (3) Bản đối chiếu kiểm tra an toàn thông tin và lưu ý bàn giao riêng cho dược sĩ chuyên môn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Nhận diện toàn bộ các trường và chi tiết thuộc nhóm dữ liệu định (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Sử dụng đúng bản dữ liệu đã ẩn danh hóa để nhập lên Google (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Kiểm tra lại kết quả phản hồi của Google Gemini để xác nhận (25% - 2.5 điểm):**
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
