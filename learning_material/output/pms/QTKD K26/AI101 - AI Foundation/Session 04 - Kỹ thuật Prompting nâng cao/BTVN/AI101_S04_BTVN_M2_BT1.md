# Bài tập về nhà: Thiết kế chuỗi Prompt Chaining 3 bước xử lý yêu cầu đổi sang dòng máy cao hơn tại ElectroMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S04_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.)
- **Session:** Session 04 - Kỹ thuật Prompting nâng cao
- **Nội dung trọng tâm:** Lesson 2: Thiết kế chuỗi Prompt nối tiếp (Prompt Chaining)
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, `Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs

## 2. Bối cảnh
Tại ElectroMart giai đoạn 2024 - 2026, nghiệp vụ khách hàng mang sản phẩm đang dùng đến yêu cầu 'bù tiền đổi sang dòng máy cao cấp hơn' (`ELM_CS_005`, `ELM_CS_010`) đòi hỏi xử lý qua nhiều tầng điều kiện nối tiếp: kiểm tra ngoại quan & thời gian mua, tính toán giá trị thu lại / phí đổi trả theo bảng quy định, đối chiếu giá máy mới và tư vấn phương án thanh toán phần chênh lệch.

## 3. Tình huống
Bạn là Trưởng ca Tư vấn Bán hàng & Thu cũ Đổi mới tại siêu thị ElectroMart. Thay vì để nhân viên tính nhẩm lộn xộn hoặc hỏi AI bằng một câu duy nhất dễ làm sai công thức bù tiền, bạn cần thiết kế một chuỗi 3 câu lệnh nối tiếp (3-Step Prompt Chain), trong đó đầu ra đã xác thực của bước trước trở thành đầu vào trực tiếp của bước sau.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số hồ sơ khách hàng yêu cầu lên đời máy và quy tắc tính toán giả định học tập tại ElectroMart (tham chiếu `Datasets/electromart_warranty_reviews_cases.csv`):

<div class="overflow-x-auto">

| Ma_Tham_So | Hang_Muc_Du_Lieu | Gia_Tri_Cu_The_Trong_Tinh_Huong |
| :--- | :--- | :--- |
| PC_M01 | Sản phẩm khách đang giữ | Điện thoại bản tiêu chuẩn 128GB, giá mua trên hóa đơn gốc: `20.000.000 VND` |
| PC_M02 | Số ngày đã sử dụng | Đã mua cách đây `18 ngày` (nằm trong khung từ ngày 1 đến ngày 30) |
| PC_M03 | Tình trạng kiểm tra tại quầy | Máy hoạt động hoàn toàn bình thường (không lỗi NSX), ngoại quan đẹp 99%, còn nguyên hộp nhưng làm mất củ sạc rời đi kèm |
| PC_M04 | Quy tắc tính giá trị thu lại (giả định học tập) | Hàng không lỗi đổi trả tháng đầu trừ phí `20%` giá hóa đơn gốc; mất phụ kiện sạc rời trừ thêm phí niêm yết `500.000 VND` |
| PC_M05 | Sản phẩm khách muốn đổi lên | Điện thoại dòng Pro 256GB mới nguyên hộp, giá niêm yết hiện tại: `27.990.000 VND` |
| PC_M06 | Ưu đãi trợ giá lên đời hiện hành | Chương trình Thu cũ đổi mới trợ giá thêm `1.000.000 VND` trực tiếp khi lên đời dòng Pro 256GB |
| PC_M07 | Nhu cầu thanh toán phần bù | Khách muốn trả trước một phần tiền mặt và hỏi phương án chia nhỏ phần chênh lệch còn lại trong 6 tháng |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/electromart_warranty_reviews_cases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế kiến trúc Chuỗi 3 câu lệnh nối tiếp (Prompt Chaining): `Prompt Bước 1` (Xác định diện nghiệp vụ & liệt kê đầy đủ các khoản khấu trừ áp dụng từ `PC_M01..PC_M04`), `Prompt Bước 2` (Nhận kết quả Bước 1 + `PC_M05`, `PC_M06` để lập bảng diễn giải từng dòng tính ra Số tiền thực thu lại máy cũ và Số tiền chênh lệch cuối cùng khách cần bù), và `Prompt Bước 3` (Nhận con số chênh lệch đã kiểm chứng ở Bước 2 + `PC_M07` để soạn Phiếu tư vấn minh bạch dễ hiểu đưa cho khách tại quầy).
2. Tự thực hiện phép tính tay độc lập trước để làm mốc đối soát chuẩn: tính chính xác Giá trị thu lại máy cũ sau khi trừ 20% và trừ 500.000 VND mất củ sạc, sau đó tính Số tiền khách cần bù khi mua máy mới 27.990.000 VND có trừ khoản trợ giá lên đời 1.000.000 VND.
3. Thực thi tuần tự chuỗi `Prompt Bước 1 -> Bước 2 -> Bước 3` trên Google Gemini (kiểm tra kết quả từng bước trước khi chuyển tiếp) và đánh giá lợi ích kiểm soát sai số tài chính của điểm chốt kiểm tra trung gian (Human Checkpoint) so với việc gộp chung toàn bộ vào 1 câu lệnh đơn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).
2. **Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.
3. **Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Sơ đồ thiết kế chuỗi Prompt Chaining 3 bước kèm toàn văn 3 câu lệnh nối tiếp.
  - (2) Phép tính tay đối soát chuẩn từng dòng tiền thu lại, trợ giá và số tiền chênh lệch khách cần bù.
  - (3) Minh chứng kết quả chạy chuỗi 3 bước trên Google Gemini kèm phân tích vai trò kiểm soát rủi ro tài chính của điểm chốt trung gian giữa các bước.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế kiến trúc Chuỗi 3 câu lệnh nối tiếp (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Tự thực hiện phép tính tay độc lập trước để làm mốc đối soát chuẩn (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực thi tuần tự chuỗi `Prompt Bước 1 -> Bước 2 -> Bước 3` (25% - 2.5 điểm):**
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
