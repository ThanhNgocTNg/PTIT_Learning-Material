# Bài tập về nhà: Thiết kế chuỗi ba Prompt nối tiếp chuyển hóa ý kiến dùng thử sữa hạt Super Nut thành nội dung bán hàng

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Dòng sữa hạt 9 loại hạt `NutriPure Super Nut` nhận được hàng trăm phiếu ghi nhận cảm nhận của khách hàng tại các điểm dùng thử cuối tuần ở hệ thống siêu thị. Bộ phận Thương mại Điện tử của NutriPure muốn chuyển hóa nhanh các nhận xét thực tế này thành nội dung mô tả ngắn trên gian hàng Shopee Mall mà vẫn giữ nguyên tính trung thực, không phóng đại công dụng.

## 3. Tình huống
Bạn đảm nhận vai trò **Cộng tác viên Nội dung Thương mại Điện tử (E-commerce Content Associate) tại NutriPure**. Nếu đưa thẳng 8 ý kiến thô của khách hàng cho AI và bảo 'viết bài bán hàng hấp dẫn', AI thường tự ý thêm thắt các cam kết sức khỏe chưa kiểm chứng. Trưởng nhóm yêu cầu bạn thiết kế chuỗi 3 câu lệnh nối tiếp (Prompt Chaining) để trích xuất ưu điểm thật từ ý kiến khách hàng trước khi viết nội dung gian hàng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 ý kiến khách hàng dùng thử dòng `Sua Hat Super Nut` tại siêu thị cuối tuần (tham chiếu bối cảnh `Datasets/nutripure_product_launch_inputs.csv`):

<div class="overflow-x-auto">

| Ma_YK | Phan_Khuc | Nhan_Xet_Thuc_Te_Tai_Quay | Muc_Do_Yeu_Thich_5 |
| :--- | :--- | :--- | :--- |
| SN_01 | Nhan vien Van phong | Vi beo tu nhien cua hat oc cho va hanh nhan, it ngot nen uong buoi sang khong bi ngan | 5 |
| SN_02 | Gen Z Nang dong | Hop 180ml gon nhe mang di tap gym tien loi, mui thom diu | 5 |
| SN_03 | Gia dinh Tre | Con nho 7 tuoi thich uong lanh, nhung gia ban le nhinh hon sua tuoi thong thuong | 4 |
| SN_04 | Nguoi Cao tuoi | De tieu hoa, khong gay day bung nhu mot so loai sua nhieu duong | 5 |
| SN_05 | Nhan vien Van phong | Bao bi mau kem trang nha, ong hut giay hoi mem khi cam manh | 4 |
| SN_06 | Gen Z Nang dong | Ket hop pha cung ca phe den buoi sang rat hop vi, it ngot | 5 |
| SN_07 | Gia dinh Tre | Thich thanh phan tu 9 loai hat cao cap, mong co them loc khuyen mai mua theo thung | 4 |
| SN_08 | Nguoi Cao tuoi | Vi thanh nhe, uong buoi toi truoc khi ngu 2 tieng rat de chiu | 5 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế chuỗi 3 câu lệnh nối tiếp (Prompt 1 -> Prompt 2 -> Prompt 3): Prompt 1 trích xuất và thống kê các điểm khen thực tế cùng điểm cần lưu ý từ 8 dòng dữ liệu; Prompt 2 chọn 3 lợi điểm bán hàng nổi bật nhất dành cho nhóm `Nhan vien Van phong` & `Gen Z Nang dong`; Prompt 3 soạn thảo đoạn mô tả sản phẩm 150 từ cho gian hàng `E-commerce Shopee Mall`.
2. Chạy tuần tự cả 3 câu lệnh trên Google Gemini (sao chép kết quả đầu ra của câu lệnh trước dán vào mục dữ liệu đầu vào của câu lệnh sau) và lưu lại kết quả từng chặng.
3. Kiểm tra đoạn mô tả cuối cùng ở Prompt 3 để xác nhận 100% chi tiết hương vị, dung tích 180ml và cách sử dụng đều bắt nguồn từ bảng 8 ý kiến gốc, không có chi tiết tự suy diễn thiếu căn cứ.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Toàn văn 3 câu lệnh trong chuỗi Prompt Chaining.
  - (2) Kết quả đầu ra thực tế của từng bước trên Google Gemini.
  - (3) Danh mục đối chiếu tính xác thực của đoạn mô tả cuối cùng với bảng dữ liệu gốc.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế chuỗi 3 câu lệnh nối tiếp (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chạy tuần tự cả 3 câu lệnh trên Google Gemini (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Kiểm tra đoạn mô tả cuối cùng ở Prompt 3 để xác nhận 100% (25% - 2.5 điểm):**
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
