# Bài thực hành Session 05: Thực hành Prompting nâng cao — Phân rã Bài toán Ra mắt Sản phẩm và Đóng gói Chuỗi Câu lệnh Tái sử dụng tại NutriPure

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 05 — Thực hành Prompting nâng cao (Buổi Thực hành chuyên sâu)
- **Doanh nghiệp tình huống:** Công ty Dinh dưỡng giả định NutriPure
- **Chuẩn đầu ra đáp ứng:** `CLO2`, `CLO3`, `CLO5`
  - `CLO2`: Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.
  - `CLO3`: Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (`gemini.google.com`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S05_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Vận dụng tư duy **Phân rã bài toán (`Task Decomposition`)** để chia nhỏ bài toán lập kế hoạch truyền thông ra mắt sản phẩm nhiều điều kiện thành chuỗi nhiệm vụ tuần tự rõ Đầu vào – Xử lý – Đầu ra.
- Thiết kế và vận hành **chuỗi câu lệnh nối tiếp 4 bước (`4-Step Prompt Chaining`)** trên Google Gemini kết hợp dữ liệu ngân sách, KPI vùng và hồ sơ công bố dinh dưỡng thực tế của NutriPure.
- Kiểm chứng thông tin dinh dưỡng – pháp quy quảng cáo ngành sữa và chuẩn hóa thành **Bộ khung chuỗi câu lệnh tham số hóa có khả năng tái sử dụng (`Reusable Prompt Playbook`)**.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`Marketing Intern` tại Bộ phận Truyền thông & Phát triển Sản phẩm của công ty dinh dưỡng giả định NutriPure**.

### Tình huống kinh doanh
Khối Marketing của **NutriPure** đang chuẩn hóa quy trình lập kế hoạch nội dung cho 5 dòng sản phẩm (`Sua Tuoi Green Farm`, `Sua Chua Hy Lap Cao Dam`, `Sua Hat Super Nut`, `Sua Bot Dielac Alpha`, `Nuoc Trai Cay Vfresh`) hướng tới 5 phân khúc khách hàng trên 5 kênh triển khai, kết hợp theo dõi độ phủ điểm bán và doanh số vùng (`nutripure_survey_kpi_and_horeca.csv`).

Thực tiễn rà soát **150 bản đề bài chiến dịch (`nutripure_product_launch_inputs.csv`)** cho thấy khi tích hợp quá tải thông tin phân khúc, kịch bản sáng tạo, chia ngân sách và rà soát pháp lý vào một câu lệnh đơn lẻ, AI thường làm lệch hạn mức ngân sách `Draft_Budget_Mil_VND` hoặc tự suy diễn thông tin dinh dưỡng và công dụng y khoa trái quy định pháp luật. Trong **60 phút** thực hành chuyên sâu, bạn cần thiết kế chuỗi 4 câu lệnh nối tiếp khép kín, kiểm chứng chặt với `nutripure_nutrition_and_ad_compliance_pack.md` và đóng gói bộ khung câu lệnh tái sử dụng cho nhiều nhãn hàng.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/nutripure_product_launch_inputs.csv` (150 bản ghi × 11 cột).
- **Các trường dữ liệu:** `Brief_ID`, `Product_Line`, `Target_Segment`, `Distribution_Channel`, `Chain_Step_Count`, `Draft_Budget_Mil_VND`, `Fact_Check_Score_10`, `Reusable_Template_Ready`, `Estimated_Conversion_Pct`, `Target_Unit_Cost_VND`, `Campaign_KPI_Constraint`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 150 dòng × 11 cột; Tổng `Draft_Budget_Mil_VND` = 6.750 triệu VNĐ; Điểm `Fact_Check_Score_10` trung bình = 9.01/10; Số bước chuỗi `Chain_Step_Count` trung bình = 3.99 bước.
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Chốt số học ngân sách & KPI vùng trước khi chạy chuỗi):** Nhập `nutripure_product_launch_inputs.csv` (tab `01_Launch_Briefs`) và `nutripure_survey_kpi_and_horeca.csv` (tab `02_Regional_KPI`); dùng hàm bảng tính thống kê ngân sách, điểm `Fact_Check_Score_10` và tính tỷ lệ hoàn thành doanh số `= Actual_Revenue_Mil_VND / Target_Revenue_Mil_VND`.
**Bước 2 (Google Gemini & Google Docs — Vận hành chuỗi 4 bước có khối bàn giao `<ket_qua_chot_buoc_N>`):** Ở cuối mỗi bước trên Google Gemini, yêu cầu AI đặt kết quả đã duyệt vào trong thẻ `<ket_qua_chot_buoc_N>...</ket_qua_chot_buoc_N>` để chỉ truyền phần dữ liệu sạch sang bước tiếp theo, tránh kế thừa ngữ cảnh ngoài ý muốn từ các phương án nháp.
**Bước 3 (Phiên kiểm chứng độc lập — Bước 4):** Mở một phiên **`+ New chat`** hoàn toàn mới đóng vai Chuyên gia Pháp chế & Kiểm soát Chất lượng Nội dung, nạp tệp `nutripure_nutrition_and_ad_compliance_pack.md` cùng bản thảo Bước 3 để đối soát từng chỉ số kcal/đạm/canxi, điều kiện bảo quản lạnh `2°C – 6°C`, độ tuổi khuyến nghị và từ ngữ cấm.

### Nhiệm vụ 1: Đối soát danh mục chiến dịch, KPI vùng và lập sơ đồ phân rã bài toán 4 bước (Vận dụng cơ bản — 10 phút — 2.0 điểm)
1. Trên Google Sheets `AI101_S05_[HoTen]_[MaSV]`, thống kê tổng và trung bình `Draft_Budget_Mil_VND`, đối chiếu điểm `Fact_Check_Score_10` trung bình giữa nhóm `San_Sang_Tai_Su_Dung` và nhóm `Can_Bo_Sung_Rang_Buoc`, đồng thời xác định khu vực đang hụt chỉ tiêu độ phủ điểm bán trong `nutripure_survey_kpi_and_horeca.csv`.
2. Chọn 01 đề bài chiến dịch cụ thể (ưu tiên bản ghi thuộc nhóm `Can_Bo_Sung_Rang_Buoc`) và lập **Sơ đồ Phân rã Bài toán 4 Nhiệm vụ** chỉ rõ `Input -> Xử lý -> Output trung gian` của từng bước.

### Nhiệm vụ 2: Thiết kế và vận hành chuỗi câu lệnh nối tiếp 4 bước trên Google Gemini (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)
1. Thực thi tuần tự **chuỗi 4 câu lệnh (`Prompt Chaining`)** trên Google Gemini và lưu minh chứng vào Google Docs `AI101_S05_Prompt_Chain_[HoTen]_[MaSV]`:
2. - **Bước 1 (Chân dung & Động lực mua hàng):** Từ `Product_Line`, `Target_Segment` và ghi chú thực địa vùng miền, xác định 3 động lực mua hàng, 2 rào cản và 1 thông điệp định vị cốt lõi.
3. - **Bước 2 (Ma trận thông điệp theo kênh):** Nhận `<ket_qua_chot_buoc_1>` và `Distribution_Channel` để thiết kế cấu trúc nội dung 3 giai đoạn (Thu hút – Thuyết phục – Chuyển đổi).
4. - **Bước 3 (Kịch bản chi tiết & Bảng phân bổ ngân sách):** Nhận `<ket_qua_chot_buoc_2>`, thông số gốc từ `nutripure_nutrition_and_ad_compliance_pack.md`, hạn mức `Draft_Budget_Mil_VND` và `Campaign_KPI_Constraint` để sản xuất nội dung hoàn chỉnh kèm bảng phân bổ chi phí khớp đúng 100% trần ngân sách.
5. - **Bước 4 (Cổng kiểm chứng độc lập trên phiên `+ New chat` mới):** Đối soát toàn bộ sản phẩm Bước 3 với hồ sơ dinh dưỡng và danh mục ngôn từ pháp quy ngành sữa.

### Nhiệm vụ 3: Kiểm chứng chống suy diễn sai dinh dưỡng – pháp lý và tối ưu hóa vòng lặp (Phân tích — 20 phút — 3.0 điểm)
1. Ghi nhận đầy đủ các điểm sai lệch hoặc rủi ro mà Bước 4 phát hiện trên bản nháp vòng 1 (ví dụ: sai số liệu `kcal`/`protein`, thiếu lưu ý bảo quản lạnh `2°C – 6°C` đối với Sữa chua Hy Lạp, vi phạm độ tuổi khuyến nghị `2 – 6 tuổi` của Dielac Alpha Gold 4, dùng từ ngữ điều trị y khoa hoặc cộng lệch ngân sách).
2. Cập nhật bổ sung các điều kiện kiểm soát vào khối `[Constraints]` của chuỗi câu lệnh và chạy lại vòng tối ưu (Vòng 2) cho đến khi đạt chuẩn 100% trên cả 4 tiêu chí: Đúng phân khúc – Khớp trần ngân sách – Chính xác tuyệt đối thông số công bố – Tuân thủ pháp quy quảng cáo thực phẩm.

### Nhiệm vụ 4: Đóng gói Bộ khung chuỗi câu lệnh tham số hóa tái sử dụng cho đa nhãn hàng (Sáng tạo — 20 phút — 2.5 điểm)
1. Chuẩn hóa chuỗi 4 câu lệnh đã tối ưu thành **Bộ Khung Chuỗi Câu Lệnh Tái Sử Dụng (`Reusable Prompt Playbook`)** trên tab `03_Reusable_Templates` của Google Sheets và Google Docs bằng hệ thống biến chuẩn: `{{Product_Line}}`, `{{Target_Segment}}`, `{{Distribution_Channel}}`, `{{Draft_Budget_Mil_VND}}`, `{{Campaign_KPI_Constraint}}`, `{{Verified_Nutrition_Facts}}`.
2. Thực hiện phép thử chuyển đổi thực tế sang một dòng sản phẩm thứ hai khác hẳn đối tượng (ví dụ chuyển từ `Sua Tuoi Green Farm` sang `Sua Bot Dielac Alpha` hoặc `Sua Hat Super Nut`) để chứng minh bộ khung vận hành ổn định, nhất quán.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`AI101_S05_[HoTen]_[MaSV]`):** Đủ 3 tab (`01_Launch_Briefs`, `02_Regional_KPI`, `03_Reusable_Templates`) chứa công thức đối soát chiến dịch, tỷ lệ hoàn thành KPI vùng và danh mục biến tham số hóa.
2. **Tệp Google Docs (`AI101_S05_Prompt_Chain_[HoTen]_[MaSV]`):** Lưu sơ đồ phân rã bài toán, toàn văn chuỗi 4 câu lệnh và kết quả thực thi qua 2 vòng kiểm chứng.
3. **Biên bản kiểm chứng dinh dưỡng – pháp quy & cải tiến vòng lặp:** Tổng hợp rõ lỗi phát hiện ở Vòng 1 và kết quả khắc phục ở Vòng 2 tại Mục Nhiệm vụ 3 của Phiếu bài làm.
4. **Bộ khung câu lệnh tham số hóa & minh chứng chạy chéo nhãn hàng thứ hai:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S05_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Đối soát dữ liệu đa nguồn và lập sơ đồ phân rã bài toán 4 bước (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Tính toán chính xác các chỉ số ngân sách, điểm kiểm chứng và tỷ lệ hoàn thành doanh số vùng trên Google Sheets; sơ đồ phân rã 4 bước có `Input – Process – Output` rành mạch, logic.
  - *Khá (1.4 – 1.7): Đúng bảng thống kê số liệu trên Google Sheets và chia đủ 4 bước nhưng phần mô tả dữ liệu bàn giao trung gian còn ngắn.
  - *Trung bình (1.0 – 1.3): Mới khai thác 1 tệp dữ liệu hoặc chia bước còn chồng chéo nhiệm vụ.
  - *Chưa đạt (< 1.0): Không thực hiện phân rã bài toán trước khi đặt câu lệnh.
- **Tiêu chí 2 — Thiết kế và vận hành chuỗi câu lệnh nối tiếp 4 bước Prompt Chaining (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Chuỗi 4 câu lệnh vận hành liên hoàn qua khối bàn giao `<ket_qua_chot_buoc_N>` sạch sẽ; nội dung truyền thông bám sát phân khúc và bảng ngân sách cộng khớp chính xác 100% hạn mức đề bài.
  - *Khá (1.8 – 2.1): Thực thi đủ 4 bước trên Google Gemini đạt chất lượng tốt nhưng bảng chia hạng mục chi phí còn thiếu 1 dòng kiểm tổng.
  - *Trung bình (1.3 – 1.7): Các bước trong chuỗi chưa kế thừa chặt chẽ kết quả của nhau hoặc bỏ qua ràng buộc `Campaign_KPI_Constraint`.
  - *Chưa đạt (< 1.3): Thiếu từ 2 bước trở lên trong chuỗi câu lệnh hoặc không có minh chứng thực thi.
- **Tiêu chí 3 — Kiểm chứng thông tin dinh dưỡng – pháp quy và tối ưu hóa vòng lặp (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Thực hiện Bước 4 trên phiên hội thoại độc lập, đối soát chặt chẽ từng con số dinh dưỡng, điều kiện bảo quản lạnh và ngôn từ pháp quy quảng cáo từ tài liệu nguồn; ghi nhận rõ sự cải thiện từ Vòng 1 sang Vòng 2.
  - *Khá (2.1 – 2.6): Có bước rà soát pháp lý và chỉnh sửa câu lệnh hiệu quả nhưng nhật ký so sánh trước – sau tối ưu trình bày còn vắn tắt.
  - *Trung bình (1.5 – 2.0): Chỉ kiểm tra lỗi diễn đạt hình thức mà bỏ sót việc đối chiếu hàm lượng dinh dưỡng và độ tuổi sử dụng.
  - *Chưa đạt (< 1.5): Không thực hiện bước kiểm chứng độc lập và tối ưu hóa kết quả đầu ra.
- **Tiêu chí 4 — Đóng gói Bộ khung chuỗi câu lệnh tham số hóa tái sử dụng (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Tách biến tham số hóa `{{...}}` khoa học, không sót dữ liệu cứng của nhãn hàng cũ và chứng minh vận hành thành công trên một dòng sản phẩm thứ hai khác phân khúc của NutriPure.
  - *Khá (1.8 – 2.1): Xây dựng được bộ khung tham số hóa rõ ràng nhưng phần kiểm chứng chéo sang dòng sản phẩm thứ hai ghi nhận còn tóm tắt.
  - *Trung bình (1.3 – 1.7): Bộ mẫu vẫn lẫn nhiều chi tiết cố định của sản phẩm đầu tiên nên khó tái sử dụng ngay.
  - *Chưa đạt (< 1.3): Chưa chuẩn hóa thành bộ khung câu lệnh tái sử dụng.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Hoàn thành sản phẩm trong 60 phút thực hành trên lớp; kiểm tra quyền chia sẻ **Viewer** cho cả tệp Google Sheets và Google Docs trước khi nộp LMS.
- Mọi thông số dinh dưỡng đưa vào kịch bản truyền thông bắt buộc trích dẫn đúng từ `Datasets/nutripure_nutrition_and_ad_compliance_pack.md`, tuyệt đối không tự suy diễn thông tin không có thật.
- Cuối buổi, giảng viên tổ chức đối chiếu chéo nhanh (Peer Check): nhóm A thử thay một mã `Brief_ID` mới vào bộ khung tham số hóa của nhóm B.
