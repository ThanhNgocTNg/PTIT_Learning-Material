BUỔI 4 – CHẤT LƯỢNG & LÀM SẠCH DỮ LIỆU VỚI AI · CHECKPOINT 1

Hướng dẫn thực hiện · PRJ303 · Shopee Việt Nam · Ngành Thương mại điện tử

Trọng tâm: Xử lý dữ liệu với AI · Mẫu báo cáo nộp cuối buổi: 03_Mau_bao_cao_tien_do/Phien_04_Chat_luong_du_lieu_Checkpoint1.docx

1. Mục tiêu

Có bộ dữ liệu sạch, đáng tin để phân tích; mọi quyết định làm sạch được ghi lại.

Dùng AI hỗ trợ làm sạch nhưng tự kiểm chứng kết quả.

Báo cáo tiến độ trước giảng viên tại Checkpoint 1.

2. Yêu cầu

| # | Yêu cầu | Tiêu chí đạt |
| 1 | Tổ chức dữ liệu | Toàn bộ dữ liệu trong công cụ của nhóm, không mất dòng; mô tả các bảng liên kết qua khóa nào |
| 2 | Data profiling đầy đủ | Cho cả 11 bảng: số dòng, khoảng thời gian, % trống, số giá trị phân biệt, min/max cột số |
| 3 | Đánh giá 6 chiều chất lượng | ≥ 8 loại lỗi, mỗi loại có số dòng bị ảnh hưởng |
| 4 | Data cleaning log | Mỗi lỗi: cách xử lý (xóa/sửa/gắn cờ/giữ nguyên), lý do, tác động đến số liệu |
| 5 | Kiểm tra toàn vẹn | Khóa ngoại mồ côi, logic nghiệp vụ (thứ tự ngày, số âm, giá trị vô lý) |
| 6 | Prompt log | Prompt chính, kết quả, cách kiểm chứng; ≥ 1 ví dụ AI sai và nhóm phát hiện |
| 7 | Checkpoint 1 | Trình bày 7–8 phút: AS-IS, pain point, KPI, chất lượng dữ liệu |

3. Hướng dẫn thực hiện

Bước 1 – Rà 6 chiều chất lượng (Data dẫn dắt, cả nhóm chia bảng). Với từng bảng, kiểm tra:

| Chiều | Câu hỏi kiểm tra | Nguyên lý kiểm tra (làm bằng công cụ nào cũng được) |
| Đầy đủ | Cột nào thiếu giá trị, bao nhiêu %? | Đếm số ô trống/rỗng của từng cột, chia cho tổng số dòng |
| Duy nhất | Có dòng trùng hoàn toàn? Có một thực thể mang nhiều mã? | Tìm các dòng giống hệt nhau; so khớp tên + SĐT/email để phát hiện một người có nhiều mã |
| Hợp lệ | Định dạng ngày, số điện thoại, email có đúng chuẩn? | Đếm các giá trị không đúng mẫu chung của cột |
| Nhất quán | Một giá trị có nhiều cách viết (tỉnh/thành, kênh, danh mục)? | Liệt kê các giá trị khác nhau của cột kèm số lần xuất hiện |
| Chính xác | Có số âm, số quá lớn, ngày vô lý? | Xem giá trị nhỏ nhất/lớn nhất, các giá trị cực đoan |
| Toàn vẹn | Mã ở bảng con có tồn tại ở bảng cha? Thứ tự ngày có hợp lý? | Đối chiếu mã giữa hai bảng; so sánh các cột ngày với nhau |

Bước 2 – Làm sạch với AI (90 phút). Giao cho AI/agent xử lý từng loại lỗi (AI có thể tự thao tác hoặc sinh công thức/code), nhưng: (1) yêu cầu AI giải thích nó sẽ làm gì trước khi làm, (2) đếm số dòng trước/sau, (3) kiểm tra ngẫu nhiên 10–20 dòng đã sửa. Ghi mọi quyết định vào cleaning log. Nguyên tắc: không xóa khi chưa hiểu; ưu tiên gắn cờ (is_valid, is_duplicate) để phân tích có thể bật/tắt.

Bước 3 – Tạo dữ liệu sạch. Lưu thành bản mới (ví dụ clean_orders) thay vì ghi đè dữ liệu gốc. Chuẩn hóa danh mục (tỉnh/thành, kênh…) bằng bảng ánh xạ.

Bước 4 – Checkpoint 1 (7–8 phút + 3 phút góp ý). Trình bày: tóm tắt doanh nghiệp, AS-IS và 3 pain point lớn nhất, cây KPI, 3 lỗi dữ liệu đáng chú ý nhất và cách xử lý. Ghi lại góp ý của giảng viên vào mẫu báo cáo.

⚠️ AI rất hay tự "đoán" ý nghĩa cột hoặc tạo ra con số. Luôn đối chiếu với data_dictionary.md và kiểm tra lại kết quả trên dữ liệu thật.

4. Đầu ra

| Đầu ra | Hình thức | Người chủ trì | Hạn nộp |
| SP3 – Báo cáo chất lượng & làm sạch dữ liệu | Mẫu buổi 4 (phần A–D) | Data | 2 ngày sau buổi 4 |
| Mô tả phương pháp xử lý | Các bước, prompt, công thức/code (nếu có) trên thư mục chung | Data | 2 ngày sau buổi 4 |
| Prompt log | Mẫu buổi 4 – phần E | Data + AI Agent | 2 ngày sau buổi 4 |
| Slide Checkpoint 1 + góp ý | 5–7 slide; mẫu buổi 4 – phần F | Trưởng nhóm | Tại buổi 4 |

Tự kiểm tra trước khi nộp:

☐  Liệt kê ≥ 8 loại lỗi, có số dòng

☐  Số dòng trước/sau làm sạch khớp với log

☐  Dữ liệu gốc không bị ghi đè

☐  Có ít nhất 1 ví dụ AI làm sai và cách nhóm phát hiện