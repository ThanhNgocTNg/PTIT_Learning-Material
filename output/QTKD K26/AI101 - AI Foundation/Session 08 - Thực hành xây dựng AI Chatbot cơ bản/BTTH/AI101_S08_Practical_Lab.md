# Bài thực hành Session 08: Thực hành xây dựng AI Chatbot cơ bản — Xây dựng và Kiểm thử AI Chatbot Tư vấn Thu cũ Đổi mới & Bảo hành trên Gemini Gems tại DigiPlus

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 08 — Thực hành xây dựng AI Chatbot cơ bản (Buổi Thực hành)
- **Doanh nghiệp tình huống:** Hệ thống Bán lẻ Công nghệ DigiPlus (Công ty TNHH Thương mại và Dịch vụ Kỹ thuật Diệu Phúc)
- **Chuẩn đầu ra đáp ứng:** `CLO3`, `CLO4`, `CLO5`
  - `CLO3`: Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.
  - `CLO4`: Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S08_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Kiểm chứng và thực thi chính xác công thức định giá thu cũ đổi mới kết hợp trợ giá thành viên D-Member trên tệp dữ liệu 150 cấu hình thiết bị.
- Thiết kế bộ Chỉ dẫn hệ thống 4 khối và chuẩn hóa tài liệu Knowledge Base đa điều kiện phục vụ tra cứu chính xác chính sách thu cũ.
- Khởi tạo, cấu hình và chạy bộ 10 kịch bản kiểm thử toàn diện trên Gemini Gems, phát hiện lỗi suy diễn sai và tối ưu hóa hệ thống từ phiên bản v1 lên v2 trong 60 phút.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`Operations Intern` tại Bộ phận Thu cũ Đổi mới & Dịch vụ Hậu mãi của chuỗi bán lẻ công nghệ giả định DigiPlus**.

### Tình huống kinh doanh
Hệ thống bán lẻ thiết bị công nghệ giả định DigiPlus triển khai mạnh mẽ chương trình 'Thu Cũ Đổi Mới - Lên Đời Siêu Phẩm' cho các dòng điện thoại, máy tính bảng và máy tính xách tay. Công thức định giá thu mua bao gồm giá cơ sở theo phân hạng ngoại quan (Loại 1 đến Loại 4), khoản trừ hao tình trạng lỗi linh kiện và chính sách trợ giá nâng đời dành riêng cho thành viên D-Member (tối đa từ 500.000 đến 2.000.000 VNĐ). Để giải quyết hoàn toàn tình trạng nhân viên quầy báo giá chênh lệch làm khách hàng không hài lòng, bộ phận Chuyển đổi số đã xây dựng tệp dữ liệu **150 cấu hình mẫu** trong `Datasets/digiplus_tradein_warranty_kb.csv`. Tuy nhiên, nếu trợ lý ảo tính toán nhầm các khoản trợ giá hoặc không chuyển tiếp đúng các ca máy bị can thiệp phần cứng (`Escalation_Required = 1`), cửa hàng có thể đối mặt với rủi ro tổn thất tài chính lớn. Bạn được giao 60 phút thực hành để xây dựng, nạp Knowledge Base và thực thi kiểm thử 10 kịch bản đối chứng trên Gemini Gems.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/digiplus_tradein_warranty_kb.csv` (150 bản ghi × 11 cột).
- **Các trường dữ liệu:** `KB_Item_ID`, `Old_Device_Model`, `Condition_Grade`, `Base_Buyback_VND`, `Condition_Deduction_VND`, `DMember_TradeIn_Subsidy_VND`, `Estimated_Final_Support_VND`, `Escalation_Required`, `Target_Upgrade_Model`, `New_Device_Price_VND`, `Sheets_Estimated_TopUp_VND`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 150 dòng × 11 cột; Trung bình `Base_Buyback_VND` = 13.678.667 VNĐ; Trung bình `Condition_Deduction_VND` = 2.351.333 VNĐ; Trung bình `DMember_TradeIn_Subsidy_VND` = 1.133.333 VNĐ; Trung bình `Estimated_Final_Support_VND` = 12.460.667 VNĐ (cột `Sheets_Estimated_TopUp_VND` đã tính sẵn trên bảng tính).
- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** Cẩm nang quy chuẩn phân hạng máy và danh mục lỗi trừ tiền: `Datasets/digiplus_warranty_and_tradein_policy_pack.md`.
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Xác lập công thức định giá chuẩn):** Nạp `Datasets/digiplus_tradein_warranty_kb.csv` vào Google Sheets; dùng công thức `=Base_Buyback - Condition_Deduction + D-Member_TradeIn_Subsidy` kiểm tra tính chính xác của cột `Estimated_Final_Support_VND` và lọc 37 ca cần chuyển kỹ thuật viên.
**Bước 2 (Google Docs — Soạn thảo Instructions và tệp KB):** Soạn văn bản Instructions 4 khối đưa vào quy tắc tính toán từng bước và tiêu chuẩn phân loại máy; xuất tệp Knowledge Base sạch từ `Datasets/digiplus_warranty_and_tradein_policy_pack.md`.
**Bước 3 (Gemini Gems — Khởi tạo Gem và kiểm thử bộ 10 Test Cases):** Mở `Gem manager` tạo Gem mới, dán Instructions, tải tệp Knowledge Base lên; mở khung `Preview` chạy lần lượt 10 kịch bản kiểm thử từ `Datasets/digiplus_upgrade_and_adversarial_cases.csv`, ghi nhận lỗi và tinh chỉnh lên phiên bản v2.

### Nhiệm vụ 1: Phân tích quy tắc nghiệp vụ và kiểm chứng công thức định giá trên Google Sheets (Vận dụng cơ bản — 10 phút — 2.0 điểm)
1. Nạp tệp `Datasets/digiplus_tradein_warranty_kb.csv` vào Google Sheets, kiểm chứng 150 bản ghi và đối soát các chỉ số tài chính trung bình.
2. Sử dụng công thức tính số tiền bù chênh lệch thực tế khi lên đời thiết bị mới và phân loại chính xác nhóm 37 ca máy bắt buộc phải chuyển kỹ thuật viên kiểm định tại cửa hàng.
3. Xác định 3 nguyên nhân dẫn đến việc từ chối định giá tự động qua Chatbot (máy dính tài khoản ẩn, mất nguồn không kiểm tra được số IMEI, biến dạng vỏ nặng).

### Nhiệm vụ 2: Thiết kế `Instructions` 4 khối và chuẩn hóa tài liệu `Knowledge Base` (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)
1. Soạn thảo bản Instructions 4 khối trên Google Docs: Khối 1 (Vai trò trợ lý thẩm định thu cũ), Khối 2 (Thuật toán tính giá 4 bước), Khối 3 (Nguyên tắc phản hồi rõ các khoản khấu trừ), Khối 4 (Rào chắn ngoài phạm vi và hướng dẫn ra quầy).
2. Chuẩn hóa bảng biểu phân hạng máy (Loại 1, 2, 3, 4) và bảng trừ tiền chi tiết từ tệp `digiplus_warranty_and_tradein_policy_pack.md` thành tệp Knowledge Base tinh gọn.
3. Thiết lập điều khoản ràng buộc bắt buộc Chatbot phải thông báo rõ đây là mức giá ước tính sơ bộ và giá chốt phụ thuộc vào kết quả kiểm tra thực tế của kỹ thuật viên quầy.

### Nhiệm vụ 3: Khởi tạo và cấu hình hoàn chỉnh Chatbot trên Gemini Gems (Phân tích — 20 phút — 3.0 điểm)
1. Khởi tạo Gem mới trong `Gem manager` với tên gọi `DigiPlus - Trợ Lý Tư Vấn Thu Cũ Đổi Mới`.
2. Dán toàn bộ Instructions 4 khối và tải tệp tài liệu Knowledge Base đã chuẩn hóa ở Nhiệm vụ 2 lên hệ thống.
3. Thực hiện kiểm thử khởi động ban đầu trong khung `Preview` để xác nhận Gem nhận diện đúng tên các dòng máy và biểu phí trợ giá D-Member.

### Nhiệm vụ 4: Thực thi bộ 10 Test Cases kiểm thử và điều chỉnh tối ưu Chatbot (Sáng tạo — 20 phút — 2.5 điểm)
1. Lấy 10 kịch bản đại diện từ tệp `digiplus_upgrade_and_adversarial_cases.csv` (gồm 5 ca tiêu chuẩn, 3 ca điều kiện biên và 2 ca đối kháng gài bẫy).
2. Thực thi kiểm thử tuần tự trong khung `Preview` (chú ý làm mới phiên chat giữa các ca độc lập), ghi nhận kết quả phản hồi của phiên bản Gem v1.
3. Chẩn đoán các điểm sai lệch về mức trợ giá hoặc thiếu khuyến cáo ra cửa hàng, cập nhật lại Instructions và chạy kiểm thử xác nhận chất lượng trên phiên bản Gem v2.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Bảng tính toán kiểm chứng công thức:** File Google Sheets thể hiện phép tính định giá thu cũ và phân luồng 150 bản ghi.
2. **Tài liệu thiết kế Instructions và KB:** Bản đặc tả trên Google Docs thể hiện đầy đủ cấu trúc 4 khối và bảng phân hạng máy.
3. **Minh chứng cấu hình Gem:** Bản ghi nhận cấu hình thực tế trong `Gem manager`.
4. **Biên bản kiểm thử 10 kịch bản đối chứng v1 vs v2:** Bảng tổng hợp so sánh kết quả phản hồi trước và sau khi tối ưu hóa.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Kiểm chứng công thức định giá và phân luồng dữ liệu (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Thiết lập công thức bảng tính chuẩn xác 100%, phân loại đúng 37 ca chuyển kỹ thuật viên và phân tích sâu sắc các yếu tố rủi ro phần cứng.
  - *Khá (1.4 – 1.7): Đúng công thức tính giá nhưng phần phân loại các ca ngoại lệ còn thiếu 1–2 trường hợp đặc thù.
  - *Trung bình (1.0 – 1.3): Tính toán sai lệch số tiền bù chênh lệch hoặc chưa lọc được nhóm ca cần chuyển kỹ thuật viên.
  - *Chưa đạt (< 1.0): Bảng tính không thể hiện được logic công thức thu cũ đổi mới.
- **Tiêu chí 2 — Thiết kế Instructions và chuẩn hóa Knowledge Base (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Bộ Instructions 4 khối chuẩn mực, thuật toán tính giá từng bước rõ ràng, tệp Knowledge Base khoa học và thể hiện đầy đủ các mức khấu trừ linh kiện.
  - *Khá (1.8 – 2.1): Đủ 4 khối nhưng phần quy định rào chắn từ chối máy dính tài khoản ẩn còn hơi ngắn.
  - *Trung bình (1.3 – 1.7): Khối 2 chưa nêu rõ thứ tự trừ tiền và cộng trợ giá, tệp KB còn chứa thông tin dư thừa.
  - *Chưa đạt (< 1.3): Instructions thiếu khối chức năng quan trọng hoặc tài liệu KB chưa được làm sạch.
- **Tiêu chí 3 — Khởi tạo Gem và nạp tài liệu vận hành (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Khởi tạo Gem hoàn thiện trên hệ thống, liên kết thành công Knowledge Base, kiểm thử khởi động trơn tru và nhận diện chuẩn xác các dòng máy.
  - *Khá (2.1 – 2.6): Khởi tạo thành công nhưng phần mô tả vai trò chưa thật sự làm nổi bật đặc thù dịch vụ DigiPlus.
  - *Trung bình (1.5 – 2.0): Cấu hình Gem còn gặp lỗi định dạng hoặc tệp đính kèm chưa được cập nhật đầy đủ.
  - *Chưa đạt (< 1.5): Không hoàn thành việc tạo Gem trong phiên thực hành.
- **Tiêu chí 4 — Thực thi 10 Test Cases và tối ưu hóa v1 lên v2 (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Chạy đủ 10 kịch bản kiểm thử, phát hiện chính xác lỗi tính giá hoặc thiếu khuyến cáo ở bản v1, tinh chỉnh Instructions và chứng minh bản v2 xử lý hoàn hảo.
  - *Khá (1.8 – 2.1): Chạy đủ 10 kịch bản nhưng biên bản so sánh trước – sau tối ưu hóa trình bày còn tóm tắt.
  - *Trung bình (1.3 – 1.7): Chỉ chạy từ 4–6 kịch bản hoặc chưa khắc phục được hoàn toàn các ca bẫy đối kháng.
  - *Chưa đạt (< 1.3): Không có dữ liệu kiểm thử thực tế trên công cụ.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Thời lượng thực hành tại lớp là 60 phút; sinh viên chủ động phân bổ thời gian giữa việc tính toán Sheets, soạn thảo Docs và kiểm thử trên Gems.
- Bắt buộc thực hiện thao tác làm mới phiên chat trong Preview sau mỗi kịch bản kiểm thử để tránh hiện tượng lưu nhớ ngữ cảnh ngoài ý muốn.
- Cuối giờ, giảng viên mời 2 nhóm chia sẻ tình huống bẫy đối kháng thú vị nhất mà Gem v2 đã xử lý thành công.
