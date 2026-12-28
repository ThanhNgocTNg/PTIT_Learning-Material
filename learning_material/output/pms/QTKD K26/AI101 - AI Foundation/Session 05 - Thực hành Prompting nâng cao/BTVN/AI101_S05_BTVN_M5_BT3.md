# Bài tập về nhà: Hoạch định quy trình chuẩn SOP phối hợp con người và chuỗi Prompt an toàn thông tin tại NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Trước khi ban hành chính thức bộ chuỗi Prompt nâng cao cho toàn khối Kinh doanh & Tiếp thị sử dụng hàng ngày trên Google Gemini, Ban An toàn Thông tin và Pháp chế của NutriPure yêu cầu phải có một Quy trình Vận hành Chuẩn (SOP) quy định rõ dữ liệu nào được phép đưa vào chuỗi câu lệnh, dữ liệu nào phải ẩn danh hóa và quy trình lưu vết kiểm chứng.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Quản trị Tuân thủ & Chuyển đổi số AI (AI Governance & Operations Coordinator) tại NutriPure**. Trong quá trình chạy chuỗi Prompt nhiều bước, nhân viên thường có thói quen sao chép nguyên bản các tệp Excel kế hoạch nội bộ (chứa giá vốn xuất xưởng chưa công bố, công thức phối trộn thử nghiệm, danh sách số điện thoại khách hàng VIP hội viên) dán thẳng vào câu lệnh Bước 1. Bạn cần thiết kế bản SOP khép kín kết hợp kỹ thuật chuỗi Prompt hiệu suất cao với rào chắn an toàn thông tin tuyệt đối.

## 4. Dữ liệu / Thông tin đầu vào
Danh mục 6 loại dữ liệu phát sinh trong quy trình lập kế hoạch tung sản phẩm tại NutriPure cần phân quyền xử lý:

<div class="overflow-x-auto">

| Ma_DL | Ten_Loai_Du_Lieu_Nghiep_Vu | Vi_Du_Chi_Tiet | Muc_Do_Nhay_Cam_Bao_Mat |
| :--- | :--- | :--- | :--- |
| DL_01 | Thông tin dinh dưỡng công bố trên nhãn thương mại | Hàm lượng đạm, canxi, dung tích 180ml/1L đã in công khai trên bao bì | Công khai (Public) |
| DL_02 | Ngân sách dự kiến cấp chiến dịch đã mã hóa | Trần chi phí truyền thông 25 triệu / 40 triệu đồng theo mã `NTP_BR_xxx` | Nội bộ cho phép sau mã hóa |
| DL_03 | Danh sách hội viên CRM đăng ký dùng thử | Họ tên, số điện thoại di động, địa chỉ nhà riêng và lịch sử mua sữa của 2.000 phụ huynh | Mật - Chứa PII cá nhân |
| DL_04 | Biểu giá vốn sản xuất (COGS) & chiết khấu đại lý chiến lược quý tới | Giá thành nguyên liệu sữa tươi/lít và biên lợi nhuận ròng chưa công bố ra thị trường | Tối mật kinh doanh |
| DL_05 | Nhận xét văn bản của khách hàng về hương vị sản phẩm | Bình luận khen/chê vị ngọt, bao bì sau khi đã xóa tên và số điện thoại người viết | Nội bộ an toàn sau ẩn danh |
| DL_06 | Hồ sơ công thức nghiên cứu sản phẩm mới chưa đăng ký bản quyền | Tỷ lệ chủng men thử nghiệm của dự án R&D dự kiến ra mắt năm sau | Tối mật sở hữu trí tuệ |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết lập **Ma trận Phân loại & Xử lý Dữ liệu Đầu vào** cho cả 6 mã `DL_01..DL_06` theo 3 cấp độ hành động trước khi đưa vào chuỗi Prompt: (1) Được phép đưa trực tiếp, (2) Bắt buộc ẩn danh hóa / tổng hợp hóa trước khi đưa vào, và (3) Nghiêm cấm tuyệt đối đưa lên công cụ AI bên ngoài.
2. Thiết kế **Quy trình Vận hành Chuẩn 5 Bước (5-Step Safe Prompt Chaining SOP)** tích hợp trọn vẹn từ khâu Làm sạch dữ liệu đầu vào -> Phân rã & Chạy chuỗi Prompt -> Kiểm chứng chống ảo giác -> Phê duyệt con người -> Lưu trữ mẫu tái sử dụng.
3. Soạn thảo một mẫu 'Câu lệnh Tiền kiểm An toàn & Chuẩn hóa Đầu vào' (dùng trên dữ liệu giả lập không nhạy cảm) kèm bộ quy tắc ẩn danh hóa thực tế giúp nhân viên biến đổi dữ liệu dạng `DL_05` thành đầu vào an toàn cho chuỗi Prompt.
4. Đề xuất cơ chế xử lý sự cố và nhật ký lưu vết (Audit Log gồm những trường thông tin nào) để phòng ban dễ dàng truy xuất khi cần kiểm tra chất lượng một chiến dịch do AI hỗ trợ.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân loại bảo mật 6 nhóm dữ liệu `DL_01..DL_06`.
  - (2) Quy trình 5-Step Safe Prompt Chaining SOP.
  - (3) Quy tắc ẩn danh hóa thực hành và minh chứng câu lệnh.
  - (4) Cấu trúc Nhật ký lưu vết kiểm chứng (Audit Log).

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết lập **Ma trận Phân loại & Xử lý Dữ liệu Đầu vào** cho (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Quy trình Vận hành Chuẩn 5 Bước (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo một mẫu 'Câu lệnh Tiền kiểm An toàn & Chuẩn hóa Đầu vào' (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đề xuất cơ chế xử lý sự cố và nhật ký lưu vết (20% - 2.0 điểm):**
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
