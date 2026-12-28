# Bài tập về nhà: Xây dựng chuỗi bốn Prompt liên hoàn lập kế hoạch nội dung cho sữa chua Hy Lạp cao đạm NutriPure

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S05_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 05 - Thực hành Prompting nâng cao
- **Nội dung trọng tâm:** Thực hành giải quyết bài toán nghiệp vụ nhiều bước
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
NutriPure phát triển dòng `Sua Chua Hy Lap Cao Dam` hướng đến người tiêu dùng trẻ chú trọng tập luyện thể chất và kiểm soát chế độ ăn khoa học. Nhóm Digital Marketing cần triển khai một kế hoạch nội dung đa điểm chạm kết hợp `TikTok Short Video` và `E-commerce Shopee Mall`, đòi hỏi sự thống nhất chặt chẽ từ nghiên cứu nhu cầu khách hàng, thông điệp dinh dưỡng đến kịch bản chuyển đổi mua hàng.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Lập kế hoạch Nội dung Số (Digital Content Planner) tại NutriPure**. Với ngân sách thử nghiệm giới hạn 40 triệu đồng (`NTP_BR_012`), Giám đốc Nhãn hàng yêu cầu mọi nội dung quảng bá phải dựa đúng trên hàm lượng đạm (protein) thực tế trên nhãn bao bì, giải quyết đúng băn khoăn của người tập luyện về cảm giác no lâu và hương vị sánh đặc, đồng thời dẫn dắt mượt mà về giỏ hàng trực tuyến. Bạn cần thiết kế và chạy trọn vẹn chuỗi 4 câu lệnh nối tiếp để hoàn thành hồ sơ kế hoạch này.

## 4. Dữ liệu / Thông tin đầu vào
Dữ liệu hồ sơ sản phẩm và chỉ tiêu chiến dịch `Sua Chua Hy Lap Cao Dam` (kết hợp `Datasets/nutripure_product_launch_inputs.csv`):

<div class="overflow-x-auto">

| Hang_Muc_Du_Lieu | Thong_So_Chuan_Cung_Cap_Cho_Chuoi_Prompt |
| :--- | :--- |
| Mã chiến dịch & Sản phẩm | NTP_BR_012 - Sữa chua ăn NutriPure Hy Lạp Cao Đạm (hộp 100g, vị Nguyên bản ít đường & vị Đào) |
| Thông số dinh dưỡng chuẩn | Cung cấp 8,5g đạm (protein) tự nhiên/hộp 100g, kết cấu sánh mịn gấp đôi sữa chua thường, lên men tự nhiên |
| Tệp khách hàng trọng tâm | Gen Z năng động & Nhân viên văn phòng tập gym/yoga/chạy bộ (20 - 32 tuổi) cần bữa phụ nhanh sau tập |
| Hệ kênh phối hợp | Kênh thu hút: 03 video TikTok 25 giây -> Kênh chuyển đổi: Trang chi tiết combo lốc 4 hộp trên Shopee Mall |
| Ngân sách & KPI mục tiêu | Ngân sách 40 triệu đồng; tỷ lệ chuyển đổi mục tiêu (Estimated_Conversion_Pct): đạt từ 4,2% trở lên |
| Quy định tuân thủ | Không dùng từ ngữ so sánh hạ thấp đối thủ, không tuyên bố thay thế hoàn toàn bữa ăn chính hoặc thuốc tăng cơ |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/nutripure_product_launch_inputs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân rã bài toán thành kiến trúc chuỗi 4 câu lệnh nối tiếp (Bước 1: Lập bản đồ 3 thời điểm tiêu dùng bữa phụ của người tập luyện -> Bước 2: Phát triển ma trận thông điệp kết nối chỉ số 8,5g đạm/100g với từng thời điểm -> Bước 3: Viết kịch bản chi tiết cho 02 video TikTok 25 giây -> Bước 4: Chuyển hóa cùng hệ thông điệp thành bộ nội dung trang bán hàng Shopee Mall gồm tiêu đề chuẩn tìm kiếm, 5 gạch đầu dòng lợi ích và lời kêu gọi mua combo).
2. Soạn thảo đầy đủ 4 câu lệnh theo cấu trúc 5 thành phần RCTCO, thiết kế rõ khối dữ liệu kết nối từ đầu ra bước trước sang đầu vào bước sau.
3. Thực thi tuần tự cả 4 bước trên Google Gemini, đối chiếu thông số dinh dưỡng đầu ra với bảng gốc và tinh chỉnh tối ưu ít nhất 01 câu lệnh trong chuỗi để nâng cao sức thuyết phục thương mại mà vẫn giữ nghiêm ngặt rào chắn tuân thủ.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Sơ đồ kiến trúc chuỗi 4 bước.
  - (2) Toàn văn 4 câu lệnh chuẩn RCTCO.
  - (3) Kết quả thực thi chuỗi 4 bước trên Google Gemini kèm biên bản kiểm chứng thông số dinh dưỡng và nhật ký tinh chỉnh tối ưu câu lệnh.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân rã bài toán thành kiến trúc chuỗi 4 câu lệnh nối tiếp (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo đầy đủ 4 câu lệnh theo cấu trúc 5 thành phần RCTCO (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực thi tuần tự cả 4 bước trên Google Gemini (25% - 2.5 điểm):**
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
