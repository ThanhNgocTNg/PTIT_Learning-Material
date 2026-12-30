# Bài thực hành Session 09: Thực hành giải quyết bài toán kinh doanh với AI Chatbot — Xây dựng và Tối ưu AI Chatbot Xử lý Đa Tình huống Hội viên FreshClub tại FreshMart

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 09 — Thực hành giải quyết bài toán kinh doanh với AI Chatbot (Buổi Thực hành)
- **Doanh nghiệp tình huống:** Công ty Cổ phần Dịch vụ Thương mại Tổng hợp FreshMart (Hệ thống siêu thị FreshMart & FreshMart+)
- **Chuẩn đầu ra đáp ứng:** `CLO3`, `CLO4`, `CLO5`
  - `CLO3`: Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.
  - `CLO4`: Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S09_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Giải mã ma trận phân luồng nghiệp vụ từ 160 kịch bản hội viên FreshClub, bóc tách ranh giới giữa siêu thị FreshMart và cửa hàng FreshMart+.
- Thiết kế Chatbot chuyên biệt đa tình huống trên Gemini Gems, tích hợp Cẩm nang SOP xử lý khiếu nại tem giá, tích điểm và hoàn tiền.
- Thực hiện kiểm thử theo Ma trận Đánh giá 12 kịch bản đại diện, tối ưu hóa tỷ lệ chuyển tiếp nhân sự và đề xuất giải pháp vận hành thực tế trong 60 phút.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`Junior Business Analyst` tại Bộ phận Chăm sóc Hội viên Đa kênh của hệ thống bán lẻ tiêu dùng giả định FreshMart (Chuỗi FreshMart & FreshMart+)**.

### Tình huống kinh doanh
FreshMart vận hành hệ thống bán lẻ hiện đại lớn nhất Việt Nam với hơn 130 siêu thị FreshMart và gần 3.600 cửa hàng FreshMart+ phục vụ hàng chục triệu lượt khách mỗi tháng. Chương trình Hội viên FreshClub mang lại ưu đãi tiết kiệm 20% cho các sản phẩm thịt sạch BioFresh và rau sạch WinEco cùng cơ chế tích lũy điểm thưởng. Tuy nhiên, sự khác biệt về quy mô mặt bằng, danh mục hàng tươi sống và chính sách chiết khấu giữa hai mô hình điểm bán thường phát sinh các khiếu nại phức tạp về giá tem kệ, quét mã tích điểm và hoàn trả hàng lỗi. Để hỗ trợ nhân viên cửa hàng và trực tổng đài, Ban Công nghệ đã thu thập **160 kịch bản thực tế** trong `Datasets/freshmart_member_ops_scenarios.csv`. Kết quả cho thấy có **53/160 ca** bắt buộc phải kích hoạt chuyển tiếp nhân viên giải quyết tại quầy (`Human_Handover_Triggered = 1`). Bạn có 60 phút để thiết lập trợ lý ảo FreshMart trên Gemini Gems, nạp Knowledge Base SOP và tối ưu hóa ma trận phản hồi.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/freshmart_member_ops_scenarios.csv` (160 bản ghi × 10 cột).
- **Các trường dữ liệu:** `Scenario_ID`, `Store_Format`, `Business_Scenario`, `Member_Tier`, `Invoice_Value_VND`, `Is_Policy_Response_Accurate`, `Human_Handover_Triggered`, `Rubric_Eval_Score_10`, `Hours_Since_Purchase`, `Customer_Chat_Input`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 160 dòng × 10 cột (80 `Siêu thị FreshMart`. 80 `FreshMart+ Khu dân cư`); Trung bình `Invoice_Value_VND` = 641.000 VNĐ; Tỷ lệ phản hồi đúng quy chế toàn tập `Is_Policy_Response_Accurate` = 154/160 ca (96.25%); Tổng `Human_Handover_Triggered` = 53 ca; Điểm `Rubric_Eval_Score_10` trung bình = 9.12/10.
- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** Cẩm nang quy chuẩn vận hành và xử lý khiếu nại hội viên: `Datasets/freshmart_business_case_kb_raw_pack.md`.
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Phân tích ma trận 160 tình huống):** Nạp tệp `Datasets/freshmart_member_ops_scenarios.csv` vào Google Sheets; dùng `Pivot Table` hoặc `COUNTIF` thống kê số ca cần bàn giao nhân sự theo từng mô hình điểm bán (`Siêu thị FreshMart` vs `FreshMart+ Khu dân cư`) và theo hạng hội viên.
**Bước 2 (Google Docs — Biên soạn SOP Knowledge Base chuẩn):** Làm sạch tệp `freshmart_business_case_kb_raw_pack.md`, phân tách rõ quy trình 3 nhóm sự vụ: (a) Lệch giá tem kệ, (b) Quên quét mã hội viên tích điểm sau khi đã in hóa đơn, (c) Đổi trả thực phẩm tươi sống; sau đó lưu thành tệp `FreshMart_SOP_KB_Clean.md`.
**Bước 3 (Gemini Gems — Cấu hình Gem và chạy ma trận đánh giá 12 ca):** Tạo Gem mới trên `Gem manager`, dán Instructions 4 khối phân quyền xử lý, đính kèm tệp Knowledge Base; thực thi kiểm thử 12 ca đại diện và tối ưu hóa câu từ phản hồi.

### Nhiệm vụ 1: Tiếp nhận bài toán kinh doanh và giải mã ma trận phân luồng từ 160 kịch bản (Vận dụng cơ bản — 10 phút — 2.0 điểm)
1. Nạp tệp `Datasets/freshmart_member_ops_scenarios.csv` vào Google Sheets, kiểm chứng 160 bản ghi và đối soát các chỉ số trung bình theo 2 mô hình điểm bán.
2. Phân tích tỷ lệ kích hoạt chuyển tiếp nhân sự (`Human_Handover_Triggered = 1`) và chỉ ra 3 nguyên nhân cốt lõi khiến AI không được tự ý giải quyết tại chỗ (khiếu nại an toàn vệ sinh thực phẩm, tranh chấp số tiền lớn vượt trần phân quyền, lỗi hệ thống máy POS).
3. Đề xuất khung nguyên tắc phân loại nhanh 3 cấp độ giải quyết yêu cầu hội viên FreshClub (Tự động 100% / Hướng dẫn tự thao tác / Bàn giao quản lý siêu thị).

### Nhiệm vụ 2: Thiết kế Chatbot đa tình huống và chuẩn hóa Cẩm nang SOP FreshMart trên Gemini Gems (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)
1. Soạn thảo bản Instructions 4 khối trên Google Docs: Khối 1 (Định danh trợ lý hội viên FreshClub), Khối 2 (Quy trình tiếp nhận và phân luồng khiếu nại theo mô hình điểm bán), Khối 3 (Nguyên tắc ứng xử đồng cảm và cam kết SLA), Khối 4 (Quy chuẩn bàn giao và rào chắn bảo mật).
2. Chuẩn hóa tài liệu Knowledge Base từ `freshmart_business_case_kb_raw_pack.md`, đảm bảo quy định rõ thời hạn đổi trả thực phẩm tươi sống (trong 24 giờ kèm hóa đơn và bảo quản đúng chuẩn) và quy tắc hoàn tiền.
3. Thiết lập mẫu câu phản hồi chuẩn mực cho tình huống nhạy cảm khi giá tính tại quầy cao hơn giá niêm yết trên tem kệ.

### Nhiệm vụ 3: Kiểm thử theo Ma trận Tiêu chí Đánh giá 12 kịch bản (Phân tích — 20 phút — 3.0 điểm)
1. Khởi tạo Gem trên hệ thống với tên `FreshMart - Trợ Lý Vận Hành & Hội Viên WIN` và nạp tài liệu Knowledge Base chuẩn hóa.
2. Lựa chọn 12 kịch bản đại diện từ hai tệp dữ liệu (bao gồm 6 ca FreshMart, 6 ca FreshMart+ thuộc đủ các nhóm sự vụ tích điểm, lệch giá, đổi trả thịt BioFresh và rau WinEco).
3. Thực thi kiểm thử trong khung `Preview`, đánh giá từng phản hồi theo 4 tiêu chí: Độ chính xác chính sách, Thái độ giao tiếp, Khả năng nhận diện tình huống cần bàn giao và Tính súc tích.

### Nhiệm vụ 4: Tối ưu hóa sản phẩm qua vòng lặp và đề xuất phương án vận hành thực tế (Sáng tạo — 20 phút — 2.5 điểm)
1. Nhận diện các điểm hạn chế của phiên bản Gem v1 (ví dụ: trả lời quá dài dòng hoặc thiếu bước nhắc khách giữ lại bao bì sản phẩm lỗi).
2. Cập nhật lại Instructions để khắc phục hoàn toàn các hạn chế trên và chạy kiểm thử hồi quy xác nhận phiên bản Gem v2 đạt chuẩn.
3. Đề xuất 2 khuyến nghị vận hành thực tiễn để triển khai trợ lý này tại máy tính bảng dịch vụ khách hàng của siêu thị FreshMart.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Báo cáo phân tích phân luồng nghiệp vụ:** Bảng thống kê đối soát 160 kịch bản và cơ cấu chuyển tiếp nhân viên trên Google Sheets.
2. **Tài liệu Instructions và Cẩm nang SOP:** Bản đặc tả nghiệp vụ và tài liệu tri thức chuẩn hóa trên Google Docs.
3. **Minh chứng cấu hình Gem:** Bản ghi nhận cấu hình Gem trên `Gem manager`.
4. **Ma trận đánh giá nghiệm thu 12 kịch bản:** Bảng chấm điểm chi tiết và nhật ký cải tiến chất lượng từ v1 lên v2.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Phân tích phân luồng và giải mã ma trận kịch bản (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Phân tích chính xác 100% dữ liệu 160 kịch bản, bóc tách rõ nét sự khác biệt giữa FreshMart và FreshMart+, giải thích thuyết phục căn nguyên 53 ca chuyển tiếp nhân sự.
  - *Khá (1.4 – 1.7): Đúng số liệu thống kê nhưng phần so sánh giữa hai mô hình điểm bán còn hơi khái quát.
  - *Trung bình (1.0 – 1.3): Nhập tay số liệu hoặc bảng phân tích chưa thể hiện rõ tỷ lệ chuyển tiếp nhân viên theo từng nhóm sự vụ.
  - *Chưa đạt (< 1.0): Số liệu thống kê sai lệch lớn so với tệp dữ liệu gốc.
- **Tiêu chí 2 — Thiết kế Instructions và chuẩn hóa SOP Knowledge Base (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Bộ Instructions 4 khối xuất sắc, phân định rành mạch quyền hạn xử lý khiếu nại, cẩm nang SOP đầy đủ quy trình đổi trả hàng tươi sống và xử lý lệch giá tem kệ.
  - *Khá (1.8 – 2.1): Nội dung đầy đủ nhưng mẫu câu xử lý tình huống lệch giá tem kệ còn hơi cứng nhắc.
  - *Trung bình (1.3 – 1.7): Khối 2 chưa bao quát đủ các bước tiếp nhận hoặc tệp Knowledge Base chưa tách bạch chính sách giữa FreshMart và FreshMart+.
  - *Chưa đạt (< 1.3): Tài liệu thiết kế sơ sài, thiếu các quy chuẩn giải quyết sự vụ cơ bản.
- **Tiêu chí 3 — Kiểm thử theo Ma trận Đánh giá 12 kịch bản (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Khởi tạo Gem thành công, thực thi kiểm thử nghiêm túc đủ 12 kịch bản, chấm điểm khách quan theo 4 chiều tiêu chí và nhận diện chính xác các phản hồi chưa tối ưu.
  - *Khá (2.1 – 2.6): Kiểm thử đủ 12 kịch bản nhưng phần nhận xét chi tiết cho từng ca còn vắn tắt.
  - *Trung bình (1.5 – 2.0): Chỉ thực hiện kiểm thử từ 6–8 kịch bản hoặc bỏ qua tiêu chí kiểm tra chuyển tiếp nhân sự.
  - *Chưa đạt (< 1.5): Chưa thực hiện kiểm thử trên công cụ hoặc kết quả không có căn cứ đối chiếu.
- **Tiêu chí 4 — Tối ưu hóa vòng lặp và giải pháp vận hành thực tế (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Tinh chỉnh câu lệnh hiệu quả, chứng minh phiên bản v2 khắc phục hoàn toàn nhược điểm của v1, đề xuất 2 khuyến nghị vận hành sắc bén, có tính khả thi cao tại điểm bán.
  - *Khá (1.8 – 2.1): Có bước tối ưu hóa v2 đạt chuẩn nhưng phần đề xuất vận hành thực tế còn mang tính chung chung.
  - *Trung bình (1.3 – 1.7): Tối ưu hóa chưa hoàn toàn, phiên bản v2 vẫn lặp lại một số lỗi câu từ của bản v1.
  - *Chưa đạt (< 1.3): Không có minh chứng vòng lặp cải tiến và thiếu phần đề xuất thực tiễn.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Thời lượng thực hành tại lớp là 60 phút; sinh viên bám sát tiến độ 4 nhiệm vụ để hoàn thiện sản phẩm đồng bộ.
- Lưu ý kiểm tra tính nhất quán giữa câu trả lời của Chatbot và chính sách trong cẩm nang SOP; tuyệt đối không đưa các cam kết hoàn tiền vượt quá thẩm quyền vào câu trả lời.
- Cuối buổi, các nhóm chia sẻ nhanh cách giải quyết ca lệch giá tem kệ để rút kinh nghiệm chung.
