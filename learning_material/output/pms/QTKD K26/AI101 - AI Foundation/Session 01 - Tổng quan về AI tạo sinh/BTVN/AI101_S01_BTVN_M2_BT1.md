# Bài tập về nhà: Kiểm toán danh mục tác vụ cửa hàng và ẩn danh hóa hồ sơ bảo hành trước khi đưa lên Google Gemini tại NovaTech

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Kiểm toán tác vụ AI và ẩn danh hóa hồ sơ nghiệp vụ
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Tại các cụm cửa hàng NovaTech khu vực TP.HCM giai đoạn 2024 - 2026, cửa hàng trưởng phải cân đối giữa việc phục vụ khách trực tiếp và xử lý hàng loạt báo cáo tổng hợp phản hồi bảo hành, kiểm kê trưng bày và giải trình doanh số ca. Ban Vận hành muốn chuẩn hóa quy trình sử dụng Google Gemini tại cấp cửa hàng để tiết kiệm thời gian hành chính nhưng vẫn kiểm soát chặt rò rỉ dữ liệu khách hàng và cam kết bảo hành.

## 3. Tình huống
Bạn là `Operations Intern` hỗ trợ nhóm giám sát chất lượng.HCM. Qua đợt kiểm tra định kỳ, bạn thu thập được nhật ký 8 phiếu công việc và ghi chú bảo hành mà các cửa hàng đang xử lý lộn xộn. Bạn cần kiểm toán toàn bộ danh mục này, chuẩn hóa khâu ẩn danh hóa và chạy thử quy trình tổng hợp mẫu trên Google Gemini.

## 4. Dữ liệu / Thông tin đầu vào
Bảng kiểm toán 8 phiếu công việc và hồ sơ bảo hành tại cụm cửa hàng NovaTech TP.HCM (tham chiếu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Ho_So | Cua_Hang | Noi_Dung_Thuc_Te_Ghi_Nhan | Phuong_Thuc_Du_Lieu | Thong_Tin_Nhay_Cam_Kem_Theo | TG_Thu_Cong_Phut | TG_Du_Kien_Co_AI_Phut |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| NT_OP_01 | NovaTech Q1 | Khách Lê Minh Tuấn (0909123789, IMEI 356789102345678) báo máy nóng khi sạc nhanh | Văn bản | Họ tên, SĐT, số IMEI thiết bị | 25 | 10 |
| NT_OP_02 | NovaTech Q3 | Tổng hợp 30 phiếu khảo sát ẩn danh về thái độ đón tiếp của bảo vệ và thu ngân | Bảng biểu CSV | Không có PII | 50 | 18 |
| NT_OP_03 | NovaTech Q7 | Ảnh chụp bảng phân công lịch trực vệ sinh quầy trải nghiệm điện thoại tuần 46 | Hình ảnh | Chỉ gồm mã ca và khu vực kệ | 20 | 8 |
| NT_OP_04 | NovaTech Tân Bình | Xét duyệt ngoại lệ đổi máy mới miễn phí cho đơn hàng trị giá 34.990.000 VND quá hạn 5 ngày | Hồ sơ biên bản | Số hóa đơn VAT, CCCD khách hàng | 40 | 40 |
| NT_OP_05 | NovaTech Gò Vấp | Khách Nguyễn Thu Thủy (Số 42 Phan Văn Trị, SĐT 0982345111) hỏi tiến độ thay màn hình laptop | Văn bản | Họ tên, địa chỉ, SĐT | 20 | 9 |
| NT_OP_06 | NovaTech Thủ Đức | Soạn kịch bản lời chào giới thiệu khu vực trải nghiệm phụ kiện sạc dự phòng cuối tuần | Văn bản | Không có PII | 35 | 12 |
| NT_OP_07 | NovaTech Bình Thạnh | Ký biên bản xác nhận chênh lệch quỹ tiền mặt cuối ca 2.800.000 VND tại két thu ngân | Biên bản nội bộ | Mã nhân viên thu ngân, số liệu quỹ | 45 | 45 |
| NT_OP_08 | NovaTech Phú Nhuận | Khách Trần Quốc Bảo (email bao.tq@company.vn) phản ánh thời gian chờ cài phần mềm mất 45 phút | Văn bản | Họ tên, email công ty | 25 | 10 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thực hiện kiểm toán 8 hồ sơ: phân loại từng mã vào nhóm Được phép dùng Google Gemini ngay, Phải ẩn danh hóa trước khi dùng Gemini, hoặc Nghiêm cấm đưa lên Gemini (con người xử lý nội bộ 100%), đồng thời tính tổng số phút tiết kiệm thực tế hợp lệ (lưu ý các ca cấm dùng AI thì thời gian tiết kiệm bằng 0).
2. Thiết lập quy tắc che giấu thông tin (Masking Rule) và viết lại trọn vẹn nội dung đã ẩn danh hóa của 3 hồ sơ bảo hành/dịch vụ `NT_OP_01`, `NT_OP_05`, `NT_OP_08` để chuẩn bị làm đầu vào sạch.
3. Đưa 3 hồ sơ đã ẩn danh hóa ở Nhiệm vụ 2 lên Google Gemini để tổng hợp điểm nghẽn dịch vụ bảo hành kèm khung tin nhắn phản hồi trung tính, sau đó đúc kết danh mục kiểm tra nhanh 5 bước (Pre-Prompt Checklist) tại quầy thu ngân NovaTech nhằm ngăn rò rỉ IMEI, CCCD, SĐT và biên bản quỹ.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng kết quả kiểm toán 8 hồ sơ kèm phép tính tổng thời gian tiết kiệm hợp lệ của cụm cửa hàng.
  - (2) Dữ liệu trước và sau khi ẩn danh hóa của `NT_OP_01`, `NT_OP_05`, `NT_OP_08` theo quy tắc Masking rõ ràng.
  - (3) Minh chứng tương tác trên Google Gemini cho 3 hồ sơ đã ẩn danh hóa kèm danh mục kiểm tra an toàn 5 bước trước khi nhập dữ liệu vào AI tại cửa hàng NovaTech.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thực hiện kiểm toán 8 hồ sơ (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết lập quy tắc che giấu thông tin (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đưa 3 hồ sơ đã ẩn danh hóa ở Nhiệm vụ 2 lên Google (25% - 2.5 điểm):**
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
