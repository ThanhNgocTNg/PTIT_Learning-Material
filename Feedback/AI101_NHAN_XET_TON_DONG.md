# DANH SÁCH LỖI TỒN ĐỌNG HỌC LIỆU MÔN AI101 (K26)
**Học phần:** AI101 - AI Foundation  
**Tình trạng tổng quan:** KHÔNG ĐẠT (Cần xử lý các lỗi hệ thống dưới đây)  

---

## 1. Lỗi Rò Rỉ Kiến Thức Chưa Học (Scope Leakage)

### 1.1. Yêu cầu sử dụng `Gemini Gems`, `Instructions 4 khối` và `Knowledge Base` trước khi học (Session 01 – Session 06)
Theo Khung chương trình (PM), `AI Chatbot & Instructions` mới bắt đầu học ở **Session 06**, và **`Gemini Gems`, `Knowledge Base`, `Test Case`** mới được học ở **Session 07**. Tuy nhiên:
- **BTVN Session 01 – Session 04 (`60/60` file)** và **Session 05 (`14/15` file)**: Toàn bộ phần Công cụ thực hành (Mục 1) và Hướng dẫn thao tác công cụ (Mục 5) đều yêu cầu mở `Gem manager` -> `+ New Gem`, thiết lập `Instructions 4 khối`, tải tệp `Knowledge Base` và chạy kiểm thử hồi quy `v1.0 -> v2.0`, vừa vượt phạm vi kiến thức chưa học vừa mâu thuẫn với yêu cầu bài tập gốc ngay trong cùng file.
- **BTVN Session 06 (`08/15` file)**: Yêu cầu thao tác khởi tạo `Gem manager`, đính kèm `Knowledge Base` và kiểm thử hồi quy `v1.0 -> v2.0` của Session 07.
- **BTTH & Phiếu trình bày bài làm Session 01 – Session 05 (`10` file `Practical_Lab.md` + `Phieu_Trinh_Bay_Bai_Lam.md`)**: Mục tiêu thực hành, dòng thông tin link nộp bài và mục Nhiệm vụ 5 đều yêu cầu minh chứng `Gemini Gems` và nhật ký tinh chỉnh `Instructions / Knowledge Base` từ `v1` lên `v2`.
- **Kỹ thuật ngoài phạm vi môn học ở buổi đầu**: `Session 01\BTTH\AI101_S01_Practical_Lab.md` (dòng 51) yêu cầu dùng biểu thức chính quy Regular Expressions (`0[0-9]{9}`); `Session 01\BTVN\AI101_S01_BTVN_M2_BT1.md` (dòng 49) yêu cầu dùng hàm `COUNTIFS`, `AVERAGEIF` ngay tại buổi nhập môn AI.

---

## 2. Lỗi Hệ Thống Tại Bài Tập Về Nhà — BTVN (150 File)

### 2.1. Đảo ngược thứ tự thang đo tư duy giữa Mức 2 và Mức 3 (`60/150` file)
Trên toàn bộ 10 Session (S01 đến S10), thứ tự mức độ đang bị đảo ngược so với quy chuẩn bắt buộc (*Vận dụng cơ bản → Vận dụng nâng cao → Phân tích → Sáng tạo → Thiết kế*):
- Toàn bộ `30/30` file `*_BTVN_M2_BT*.md` đang gán nhãn `Mức 2: Phân tích (PT) - MEDIUM`.
- Toàn bộ `30/30` file `*_BTVN_M3_BT*.md` đang gán nhãn `Mức 3: Vận dụng nâng cao (VDNC) - FAIR`.

### 2.2. Lộ trực tiếp đáp án phân loại và kết quả tính toán ngay trong Rubric đề bài (`105/150` file)
Mục `## 7. Tiêu chí đánh giá sản phẩm (Rubric)` nằm trực tiếp trong đề bài giao cho sinh viên nhưng ghi sẵn đáp án đúng của từng mã dữ liệu hoặc công thức và con số kết quả cuối cùng (ví dụ: `AI101_S01_BTVN_M1_BT1.md` dòng 69–70; `AI101_S01_BTVN_M3_BT1.md` dòng 72–73 ghi sẵn `= 108 phút`; `AI101_S04_BTVN_M3_BT1.md` dòng 73 ghi sẵn toàn bộ phép tính và đáp số `15.500.000 VND`, `11.490.000 VND`).

### 2.3. Mâu thuẫn cấu trúc giữa Mục 5, Mục 6 và Mục 7 & Quá tải thời lượng (`150/150` file)
- `150/150` file BTVN có nhiệm vụ mở rộng chèn cuối Mục 5 (xử lý 10–20 bản ghi CSV + chạy v1/v2) không được phân bổ điểm trong thang `10.0 điểm (100%)` của Rubric Mục 7 (chỉ gắn 1 dòng bullet không điểm số ở cuối bài).
- `29/150` file BTVN bị lệch số lượng phần giữa Mục 6 (liệt kê 4 hoặc 5 phần đầu ra) và Mục 7 (vẫn ghi *"bố cục rõ 3 phần"* hoặc *"đủ 4 mục"*).
- Khối lượng thực hiện một bài BTVN đơn lẻ quá lớn (600 – 1.200 từ + xử lý 2 CSV + làm sạch tài liệu + kiểm thử nhiều vòng), vượt giới hạn tổng thời lượng BTVN tối đa `01 giờ / Session`.
- `150/150` file BTVN có bảng Markdown chưa bọc trong thẻ `<div class="overflow-x-auto">`.

---

## 3. Lỗi Hệ Thống Tại Bài Tập Thực Hành — BTTH (10 Session)

### 3.1. Sai lệch số lượng Task chuẩn và thiếu thang điểm cho Task 5 (`10/10` file)
- Toàn bộ 10 file `Practical_Lab.md` (S01–S09 có `Nhiệm vụ 1..5`, S10 có `Chặng 1..5`) đều thiết kế **05 nhiệm vụ** thay vì chuẩn bắt buộc **04 Task kế thừa** (`Task 1: Vận dụng cơ bản - 10p`, `Task 2: Vận dụng chuyên sâu - 10p`, `Task 3: Phân tích - 20p`, `Task 4: Sáng tạo - 20p`).
- Các tiêu đề nhiệm vụ chưa ghi nhãn mức độ tư duy và thời lượng tương ứng; riêng **Nhiệm vụ 5 / Chặng 5 hoàn toàn không có điểm trong bảng Rubric 10.0 điểm**.

### 3.2. Tự mâu thuẫn thông số số cột tệp CSV ngay trong Mục 2 (`10/10` file `Practical_Lab.md`)
Cả 10 file đều khai báo lặp 2 lần cùng một tệp CSV chính với số cột khác nhau trong cùng mục `### Bộ dữ liệu và Tài liệu nguồn đầu vào`:
- `AI101_S01_Practical_Lab.md`: Dòng 35 ghi `120 bản ghi × 10 cột`, dòng 39 ghi `120 dòng × 12 cột` (tệp thật `12` cột).
- `AI101_S02_Practical_Lab.md`: Ghi `120 × 9 cột` và `120 × 11 cột` (tệp thật `11` cột).
- `AI101_S03_Practical_Lab.md`: Ghi `150 × 9 cột` và `150 × 11 cột` (tệp thật `11` cột).
- `AI101_S04_Practical_Lab.md`: Ghi `140 × 9 cột` và `140 × 11 cột` (tệp thật `11` cột).
- `AI101_S05_Practical_Lab.md`: Ghi `150 × 9 cột` và `150 × 11 cột` (tệp thật `11` cột).
- `AI101_S06_Practical_Lab.md`: Ghi `140 × 9 cột` và `140 × 11 cột` (tệp thật `11` cột).
- `AI101_S07_Practical_Lab.md`: Ghi `130 × 8 cột` và `130 × 10 cột` (tệp thật `10` cột).
- `AI101_S08_Practical_Lab.md`: Ghi `150 × 8 cột` và `150 × 11 cột` (tệp thật `11` cột).
- `AI101_S09_Practical_Lab.md`: Ghi `160 × 8 cột` và `160 × 10 cột` (tệp thật `10` cột).
- `AI101_S10_Practical_Lab.md`: Ghi `160 × 8 cột` và `160 × 9 cột` (tệp thật `9` cột).

### 3.3. Quá tải thời lượng thực hành tại 5 buổi Lý thuyết (`S01, S02, S04, S06, S07`)
Thời lượng thực hành trên lớp chỉ có `30 phút` nhưng yêu cầu xử lý đồng thời 3 tệp dữ liệu nguồn, tính công thức Google Sheets, lập log Google Docs và thực nghiệm đa kịch bản trên Gemini qua 5 nhiệm vụ.

---

## 4. Lỗi Hệ Thống Tại Hệ Thống Quiz (25 File Excel)

### 4.1. Rác dữ liệu mẫu `'Con chó'`, `'Con mèo'`, `'Con chim'` trên 100% Lesson Quiz (`15/15` file)
Toàn bộ 15 file Lesson Quiz (`S01_L01..L03`, `S02_L01..L03`, `S04_L01..L03`, `S06_L01..L03`, `S07_L01..L03`) tại **Dòng 6 (Câu hỏi số 5), cột `right_1`, `right_2`, `right_3`** đều còn nguyên dữ liệu rác `'Con chó'`, `'Con mèo'`, `'Con chim'`.

### 4.2. Phương án nhiễu hiển nhiên sai, phi lý hoặc hài hước trên toàn bộ 10 Session
Nhiều câu hỏi trong cả Lesson Quiz và Exit Quiz sử dụng phương án sai vô lý, cực đoan hoặc phi thực tế khiến sinh viên loại trừ ngay mà không cần nắm kiến thức bài học (ví dụ: `S08_Exit_Quiz` dòng 32 *"Người trực tiếp viết Instructions luôn quên sạch toàn bộ tiếng Việt ngay sau khi bấm nút lưu"*; `S07_Exit_Quiz` dòng 23 *"đạt 100% chứng tỏ mô hình bị hỏng nặng phần cứng"*; `S01_Exit_Quiz` dòng 4 *"chuyển PDF sang MP3 phát qua loa ngoài"*; `S06_Exit_Quiz` dòng 4 *"chỉ hoạt động giờ hành chính và tự ngắt vào cuối tuần"*, *"tự động khóa tài khoản khi nhắc tới phí vận chuyển"*; `S02_L03_Quiz` dòng 5 *"khóa tài khoản vĩnh viễn do vượt quá hai trăm chữ cái"*).

### 4.3. Thiếu toàn bộ hệ thống Quiz Đầu giờ (Entrance Quiz)
Các thư mục `Quiz/` từ Session 02 đến Session 10 mới chỉ có `Exit_Quiz.xlsx` (45 câu `BAI_MOI` mã `10, 11, 6`) và `Lesson_Quiz.xlsx`, hoàn toàn chưa có bộ `Entrance Quiz / Quiz Đầu giờ` (cấu trúc bài cũ mã `4, 5, 6` + bài mới mã `7, 8, 9`).

---

## 5. Lỗi Từ Ngữ Cấm & Phi Học Thuật

### 5.1. Vi phạm trực tiếp danh mục từ cấm (`QUY_CHUAN_TU_NGU_HOC_THUAT.md`) — 09 vị trí
1. `Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L03_Reading.md` (Dòng 17): từ cấm **`sếp`** (*"Thay vào đó, sếp sẽ nhắn một câu ngắn gọn..."*).
2. `Session 08 - Thực hành xây dựng AI Chatbot cơ bản\BTVN\AI101_S08_BTVN_M3_BT2.md` (Dòng 49): từ cấm **`ép mua`** (*"...không ép mua mà phân tích lợi ích minh bạch..."*).
3. `Session 10 - Thực hành cuối môn\BTVN\AI101_S10_BTVN_M2_BT3.md` (Dòng 67): từ cấm **`thần thánh`** (*"Tránh tuyệt đối thái độ thần thánh hóa AI..."*).
4. `Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_Exit_Quiz.xlsx` (Dòng 9, Cột `explanation_4`): từ cấm **`ép mua`**.
5. `Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_Exit_Quiz.xlsx` (Dòng 15, Cột `question_content`): từ cấm **`sếp`**.
6. `Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_Exit_Quiz.xlsx` (Dòng 21, Cột `answer_1`): từ cấm **`học vẹt`**.
7. `Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_Exit_Quiz.xlsx` (Dòng 40, Cột `explanation_4`): từ cấm **`ép khách`**.
8. `Session 08 - Thực hành xây dựng AI Chatbot cơ bản\Quiz\AI101_S08_Exit_Quiz.xlsx` (Dòng 32, Cột `answer_3`): từ cấm **`quên sạch`**.
9. `Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot\Quiz\AI101_S09_Exit_Quiz.xlsx` (Dòng 3, Cột `explanation_2`): từ cấm **`ép khách`**.

### 5.2. Khẩu ngữ và từ ngữ thiếu tính học thuật khác cần xử lý
- **`cụt lủn`**: `Session 02\Bai_Doc\AI101_S02_L01_Reading.md` (dòng 17, 97).
- **`tâm phục khẩu phục`**: `Session 04\BTVN\AI101_S04_BTVN_M3_BT1.md` (dòng 75).
- **`mù quáng` / `tin tưởng mù quáng`**: `S01_Exit_Quiz.xlsx` (dòng 40, 43), `S05_Exit_Quiz.xlsx` (dòng 33), `S08_Exit_Quiz.xlsx` (dòng 41), `AI101_S09_BTVN_M2_BT2.md` (dòng 47).
- **`nhồi nhét`**: `S02_Exit_Quiz.xlsx` (dòng 20, 22, 33, 46), `S03_Exit_Quiz.xlsx` (dòng 34), `S07_Exit_Quiz.xlsx` (dòng 16), `AI101_S07_BTVN_M5_BT2.md` (dòng 15).
- **`rác đầu vào`**: `Session 07\Bai_Doc\AI101_S07_L02_Reading.md` (dòng 30).

---

## 6. Lỗi Cấu Trúc Bài Đọc (`Reading.md`) & Câu Hỏi Tự Luận (`Essay.md`)

### 6.1. Bài đọc (`15/15` file `*_Reading.md`)
- **Mục 2 (Tình huống dẫn nhập) thiếu sơ đồ trực quan và thiếu câu hỏi dẫn nhập cuối mục (`15/15` file)**: Toàn bộ Mục 2 chỉ có văn bản thuần và kết thúc bằng câu trần thuật.
- **Dung lượng vượt xa chuẩn 1.200 – 1.800 từ (`15/15` file)**: Độ dài văn bản thuần từ `2.209` đến `3.658` từ/bài (tổng độ dài mã nguồn `3.820 – 4.667` từ/bài).
- **Thiếu thẻ `<dfn>` cho phần lớn thuật ngữ chuyên ngành trong thân bài**: Mới chỉ gắn `1–3` thẻ `<dfn>` ở phần Mục tiêu đầu bài; các thuật ngữ tiếng Anh cốt lõi ở Mục 3 vẫn mở ngoặc giải thích trực tiếp trong dòng.
- **Đảo ngược thứ tự Mục 5 và Mục 6 (`15/15` file)**: Đang đặt `## 5. Lưu ý` trước `## 6. Tổng kết` (chuẩn 8 phần yêu cầu *Tổng kết* trước *Lưu ý*). Hộp `KẾT NỐI BÀI HỌC` tại `AI101_S02_L01_Reading.md` chưa nhắc lại nội dung bài học trước của Session 01.

### 6.2. Câu hỏi tự luận bài đọc (`15/15` file `*_Essay.md`)
- **Nhảy cấp Heading `H1 -> H3` (`15/15` file)**: Dòng 1 dùng `#`, dòng 3 nhảy thẳng sang `### Câu 1` (bỏ qua cấp `##`).
- **Câu hỏi mang tính học thuộc lý thuyết thuần túy (`45/45` câu)**: Chỉ yêu cầu trình bày khái niệm, liệt kê thành phần kèm đoạn văn trả lời chép sẵn, chưa có ngữ cảnh tình huống thực tế.
