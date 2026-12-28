# Bài tập về nhà: So sánh thực nghiệm câu lệnh đơn gộp chung và chuỗi Prompt bốn bước cho chiến dịch Vfresh tại NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Nhãn hàng nước trái cây `Nuoc Trai Cay Vfresh` của NutriPure chuẩn bị triển khai chiến dịch mùa hè hướng tới phân khúc `Gen Z Nang dong` trên kênh `TikTok Short Video`. Trong nội bộ nhóm sáng tạo đang có hai luồng ý kiến: một bên cho rằng chỉ cần viết một siêu câu lệnh dài (Mega-Prompt) để tiết kiệm thời gian, bên còn lại đề xuất tách thành chuỗi 4 câu lệnh chuyên biệt.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Tối ưu Quy trình Sáng tạo Nội dung AI (AI Content Workflow Analyst) tại NutriPure**. Để có căn cứ thuyết phục toàn đội chuẩn hóa quy trình làm việc, Trưởng phòng yêu cầu bạn thực hiện một phép thử đối chứng công bằng trên cùng một đề bài chiến dịch `NTP_BR_005` (`Nuoc Trai Cay Vfresh` - `Gen Z Nang dong` - ngân sách sản xuất 15 triệu đồng) giữa phương án Câu lệnh gộp chung (1 bước) và phương án Chuỗi câu lệnh nối tiếp (4 bước).

## 4. Dữ liệu / Thông tin đầu vào
Thông số đầu vào cố định dùng chung cho cả 2 phương án thử nghiệm (trích từ cấu trúc `Datasets/nutripure_product_launch_inputs.csv`):

<div class="overflow-x-auto">

| Tham_So_Dau_Vao | Noi_Dung_Quy_Dinh_Cho_Chien_Dich_Vfresh |
| :--- | :--- |
| Mã kế hoạch & Sản phẩm | NTP_BR_005 - Nước ép cam và đào Vfresh 100% không thêm đường tinh luyện (hộp 1L & 180ml) |
| Phân khúc mục tiêu | Gen Z năng động (18 - 24 tuổi), quan tâm lối sống lành mạnh, thích video nhịp độ nhanh 15-30 giây |
| Kênh triển khai | TikTok Short Video (yêu cầu 3 giây đầu có câu dẫn thu hút sự chú ý - Hook) |
| Trần ngân sách sản xuất | Tối đa 15 triệu đồng cho 3 video ngắn quay tại bối cảnh văn phòng/trường đại học |
| Ràng buộc pháp lý | Chỉ nêu đúng đặc điểm 'từ nước quả ép, không thêm đường tinh luyện', cấm hứa hẹn tác dụng giảm cân y khoa |
| Đầu ra yêu cầu trọn gói | Gồm: (1) Insight người xem, (2) Ý tưởng chủ đạo, (3) Kịch bản phân cảnh 30 giây theo giây, (4) Bảng dự toán 15 triệu |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế và chạy trên Google Gemini cả 2 phương án từ cùng bộ thông số trên: Phương án A (01 câu lệnh đơn yêu cầu làm trọn gói cả 4 đầu mục một lần) và Phương án B (Chuỗi 4 câu lệnh nối tiếp: Bước 1 phân tích rào cản & Insight Gen Z -> Bước 2 chốt ý tưởng & câu Hook 3 giây đầu -> Bước 3 viết kịch bản phân cảnh chi tiết -> Bước 4 lập dự toán chi phí <= 15 triệu đồng và kiểm duyệt từ ngữ).
2. Chấm điểm kết quả đầu ra của Phương án A và Phương án B theo 4 tiêu chí định lượng (thang 10 điểm/tiêu chí): Độ sắc nét của câu Hook 3 giây đầu, Mức độ chi tiết của kịch bản phân cảnh, Tính khả thi của bảng dự toán 15 triệu đồng, và Mức độ tuân thủ ràng buộc không hứa hẹn giảm cân.
3. Từ kết quả đối chứng, rút ra quy tắc quyết định khi nào nhân sự NutriPure được dùng câu lệnh đơn 1 bước và khi nào bắt buộc dùng chuỗi Prompt nhiều bước.
4. Phân tích sâu rủi ro tuân thủ pháp lý ngành thực phẩm - đồ uống nếu câu lệnh đơn (Mega-Prompt) làm suy giảm hiệu lực của các ràng buộc kiểm soát ngôn từ quảng cáo ở cuối câu lệnh (hiện tượng trôi sự chú ý ở ngữ cảnh dài).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Câu lệnh Phương án A và chuỗi 4 câu lệnh Phương án B kèm tóm tắt kết quả chạy thực tế.
  - (2) Bảng chấm điểm đối sánh 4 tiêu chí.
  - (3) Quy tắc lựa chọn phương pháp cho đội ngũ.
  - (4) Phân tích hiện tượng suy giảm hiệu lực ràng buộc ở câu lệnh gộp dài và ma trận tiêu chí chọn lựa giữa câu lệnh đơn với chuỗi câu lệnh.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế và chạy trên Google Gemini cả 2 phương án từ cùng bộ (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chấm điểm kết quả đầu ra của Phương án A và Phương án B (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Từ kết quả đối chứng, rút ra quy tắc quyết định khi nào nhân (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích sâu rủi ro tuân thủ pháp lý ngành thực phẩm - đồ (20% - 2.0 điểm):**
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
