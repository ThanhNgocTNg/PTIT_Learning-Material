# Bài tập về nhà: Tái cấu trúc quy trình xử lý phản hồi đại lý phân phối NutriPure bằng chuỗi Prompt kết hợp Few-shot

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Mạng lưới phân phối truyền thống (kênh GT) của NutriPure gồm hàng trăm nghìn điểm bán lẻ tạp hóa trên khắp các tỉnh thành. Hàng tuần, đội ngũ Giám sát Bán hàng gửi về hàng trăm phiếu ghi nhận ý kiến của chủ tiệm tạp hóa liên quan đến tủ mát trưng bày, chiết khấu thanh toán, hạn sử dụng hàng cận date và hỗ trợ bảng hiệu.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Vận hành Kênh Phân phối (Trade Operations Specialist) tại NutriPure**. Trước đây, nhân viên tổng hợp dùng một câu lệnh Zero-shot đơn giản nên AI thường xếp nhầm các ca 'hỏng lốc máy tủ mát làm sữa chua bị chảy' vào nhóm góp ý thông thường thay vì nhóm khẩn cấp cần kỹ thuật viên xử lý trong 4 giờ. Bạn cần kết hợp kỹ thuật **Few-shot Prompting** vào bên trong một **chuỗi 3 câu lệnh nối tiếp** để chuẩn hóa toàn bộ khâu phân loại, điều phối phòng ban và soạn tin nhắn phản hồi đại lý.

## 4. Dữ liệu / Thông tin đầu vào
Tập 7 phiếu ghi nhận thực tế từ chủ điểm bán tạp hóa gửi về hệ thống kênh GT của NutriPure:

<div class="overflow-x-auto">

| Ma_Phieu | Khu_Vuc | Noi_Dung_Phan_Anh_Cua_Chu_Tiem_Tap_Hoa | Doanh_So_Thang_Trieu |
| :--- | :--- | :--- | :--- |
| GT_101 | Hải Phòng | Tủ mát NutriPure cấp cho tiệm tự nhiên mất nguồn từ sáng, trong tủ đang có 15 thùng sữa chua ăn | 45 |
| GT_102 | Nghệ An | Đề nghị bổ sung thêm kệ nhựa để trưng bày dòng sữa hạt Super Nut mới nhập tuần trước | 28 |
| GT_103 | Đắk Lắk | Khoản thưởng trưng bày quý trước trên ứng dụng đặt hàng của tiệm lệch thiếu 450.000 đồng | 52 |
| GT_104 | Cần Thơ | Xe giao hàng hôm qua giao nhầm 3 thùng Vfresh Cam sang Vfresh Đào, tiệm chưa khui thùng | 34 |
| GT_105 | Bình Dương | Tủ đông kem kêu to bất thường và đóng tuyết dày làm kẹt nắp trượt, cần thợ kiểm tra ngay | 60 |
| GT_106 | Thanh Hóa | Hỏi điều kiện đăng ký gói tích lũy doanh số nhận thưởng mùa tựu trường cho dòng Dielac | 31 |
| GT_107 | Đồng Nai | Bạt hiệu mặt tiền tiệm bị rách sau trận mưa lớn chiều qua, nhờ công ty khảo sát thay mới | 48 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế chuỗi 3 câu lệnh phối hợp kỹ thuật nâng cao: (1) Câu lệnh Bước 1 dùng **Few-shot Prompting** (cung cấp 3 ví dụ mẫu chuẩn) để phân loại chính xác 7 phiếu `GT_101..GT_107` theo Bộ phận xử lý (`Bảo trì Thiết bị lạnh`, `Kế toán Công nợ`, `Điều vận Kho`, `Trade Marketing`) và Mức ưu tiên (`Khẩn cấp P1 - 4h`, `Ưu tiên P2 - 24h`, `Tiêu chuẩn P3 - 72h`); (2) Câu lệnh Bước 2 tổng hợp bảng điều phối công việc ưu tiên theo rủi ro hỏng hàng lạnh và doanh số điểm bán; (3) Câu lệnh Bước 3 dùng **Role-based Prompting** soạn tin nhắn Zalo phản hồi riêng cho 2 chủ tiệm mức Khẩn cấp P1 (`GT_101`, `GT_105`) kèm hướng dẫn bảo quản tạm thời.
2. Chạy thực tế cả 3 bước trên Google Gemini và ghi nhận toàn bộ kết quả.
3. Giải thích vì sao việc nhúng 3 ví dụ mẫu (Few-shot) ngay ở Bước 1 giúp triệt tiêu nguy cơ phân loại sai mức độ khẩn cấp ở Bước 2 và Bước 3.
4. Chuẩn hóa bộ 3 câu lệnh thành mẫu quy trình vận hành tuần cho trợ lý vùng kênh GT.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Toàn văn chuỗi 3 câu lệnh kết hợp Few-shot & Role-based.
  - (2) Bảng kết quả phân loại và điều phối 7 phiếu đại lý.
  - (3) Nội dung 2 tin nhắn Zalo phản hồi khẩn cấp P1.
  - (4) Phân tích hiệu quả phối hợp kỹ thuật và mẫu tái sử dụng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế chuỗi 3 câu lệnh phối hợp kỹ thuật nâng cao (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chạy thực tế cả 3 bước trên Google Gemini và ghi nhận toàn bộ kết quả (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Giải thích vì sao việc nhúng 3 ví dụ mẫu (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Chuẩn hóa bộ 3 câu lệnh thành mẫu quy trình vận hành tuần cho (20% - 2.0 điểm):**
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
