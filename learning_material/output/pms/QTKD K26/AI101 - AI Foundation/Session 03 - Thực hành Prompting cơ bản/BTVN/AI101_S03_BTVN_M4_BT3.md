# Bài tập về nhà: Xây dựng bộ câu lệnh tổng hợp đề xuất vật tư tiêu hao và soạn email đặt hàng định kỳ tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Kết hợp trích xuất kiểm kê vật tư và soạn thảo đặt hàng định kỳ
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Mỗi tối Chủ nhật hàng tuần tại hệ thống AromaBean Café giai đoạn 2024 - 2026, các cửa hàng phải kiểm đếm tồn kho vật tư tiêu hao phi thực phẩm (ly nhựa PET, ly giấy nóng, nắp cầu, nắp phẳng, túi chữ T, ống hút giấy, khăn giấy) và gửi đề xuất đặt bù hàng về Kho Trung tâm khu vực trước 09:00 sáng thứ Hai.

## 3. Tình huống
Bạn là `QA Intern` hỗ trợ tổ kiểm soát chất lượng. Nhân viên ca tối vừa kiểm kho xong và nhắn vào nhóm nội bộ một danh sách ghi chú thô lộn xộn đơn vị tính (cây, thùng, xấp) so với định mức an toàn tuần. Bạn cần thiết kế bộ câu lệnh trên Google Gemini để chuẩn hóa bảng chênh lệch cần đặt và soạn luôn Email đặt hàng đúng mẫu gửi bộ phận Cung ứng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng ghi chú kiểm kê vật tư tiêu hao cuối tuần tại chi nhánh AromaBean Café Hải Châu (tham chiếu bối cảnh vận hành trong `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_VT | Ten_Vat_Tu_Tieu_Hao | Dinh_Muc_An_Toan_Tuan_Thung | Ton_Kho_Thuc_Te_Cuoi_CN_Thung | Quy_Cach_Dong_Goi | Ghi_Chu_Phat_Sinh_Tuan_Toi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SUP_01 | Ly nhựa PET cỡ M (16oz) | 12 | 3 | 1.000 cái / thùng | Tuần tới tòa nhà đối diện có hội thảo 2 ngày, dự kiến tăng tiêu thụ |
| SUP_02 | Ly giấy nóng 2 lớp cỡ S | 4 | 4 | 500 cái / thùng | Đủ định mức an toàn, không cần đặt thêm |
| SUP_03 | Nắp phẳng dùng ép màng giao hàng | 8 | 2 | 2.000 cái / thùng | Tồn thấp, cần giao ưu tiên trong chuyến xe thứ Ba |
| SUP_04 | Ống hút giấy bọc màng lẻ (Phi 8) | 10 | 3 | 2.500 cái / thùng | Tồn thấp do đơn giao App tăng mạnh |
| SUP_05 | Ống hút to hút thạch Freeze (Phi 12) | 6 | 5 | 1.500 cái / thùng | Chỉ thiếu nhẹ 1 thùng |
| SUP_06 | Túi nilon chữ T đựng 2 ly | 5 | 1 | 20 kg / thùng | Sắp chạm đáy tồn kho, cần giao gấp |
| SUP_07 | Khăn giấy ăn in logo AromaBean | 6 | 6 | 40 gói / thùng | Đủ định mức an toàn, không cần đặt thêm |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thực hiện tính toán kiểm tra trước bằng công thức chuẩn `So_Thung_Can_Dat_Co_Ban = Dinh_Muc_An_Toan_Tuan_Thung - Ton_Kho_Thuc_Te_Cuoi_CN_Thung` cho cả 7 mặt hàng (và dự phòng thêm +2 thùng cho `SUP_01` do có hội thảo tòa nhà đối diện) để làm đáp án đối chiếu.
2. Thiết kế Câu lệnh số 1 yêu cầu Google Gemini lọc ra chỉ những mặt hàng cần đặt bù (`So_Thung_Can_Dat > 0`), cộng thêm 2 thùng dự phòng hội thảo cho `SUP_01`, gắn nhãn `Giao_Uu_Tien_Thu_Ba` cho các mã có tồn kho thực tế `<= 2 thùng` (`SUP_03`, `SUP_06`) và xuất thành bảng đặt hàng chuẩn.
3. Thiết kế Câu lệnh số 2 yêu cầu Google Gemini dựa đúng vào bảng kết quả đã kiểm chứng để soạn Email đề xuất cấp vật tư tuần 47 gửi Phòng Cung ứng Miền Trung (tiêu đề chuẩn `[DAT_VAT_TU_TUAN_47] - Chi nhánh ĐN Hải Châu`, văn phong ngắn gọn, đính kèm bảng đặt hàng và nêu rõ lý do tăng 2 thùng `SUP_01`).
4. Chạy cả 2 câu lệnh trên Google Gemini và đối chiếu từng con số thùng đặt hàng trong đầu ra AI với phép tính tay ở Nhiệm vụ 1 để đảm bảo 0 sai lệch tồn kho.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bảng tính tay đối soát số lượng thùng cần đặt của 7 mã vật tư `SUP_01..SUP_07`.
  - (2) Toàn văn 02 câu lệnh Prompt (Chuẩn hóa bảng đặt bù vật tư và Soạn email gửi Phòng Cung ứng).
  - (3) Kết quả bảng đặt hàng và Email hoàn chỉnh thu được từ Google Gemini.
  - (4) Biên bản kiểm tra độ khớp số lượng đặt và nhãn ưu tiên giao thứ Ba.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thực hiện tính toán kiểm tra trước bằng công thức chuẩn `So_Thung_Can_Dat_Co_Ban = Dinh_Muc_An_Toan_Tuan_Thung (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Câu lệnh số 1 yêu cầu Google Gemini lọc ra chỉ những (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế Câu lệnh số 2 yêu cầu Google Gemini dựa đúng vào bảng (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Chạy cả 2 câu lệnh trên Google Gemini và đối chiếu từng con số (20% - 2.0 điểm):**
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
