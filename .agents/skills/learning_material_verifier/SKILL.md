---
name: learning_material_verifier
description: >-
  Kỹ năng thẩm định và kiểm toán học liệu độc lập (Quality Gate & Compliance Verifier).
  Tách biệt hoàn toàn với kỹ năng sản xuất tài nguyên. Tự động kích hoạt sau mỗi lần sản xuất học liệu
  để kiểm tra toàn diện: cấu trúc bài đọc 8 thành phần, rubric BTVN 7 phần (cấm tuyệt đối markdown table),
  essay 3 câu gắn ngữ cảnh, trắc nghiệm theo 2 template LMS 16 cột và 14 cột (tỷ lệ <= 1.35), 0 từ cấm, tính nhất quán doanh nghiệp.
---

# KỸ NĂNG: LEARNING MATERIAL VERIFIER (THẨM ĐỊNH & KIỂM TOÁN HỌC LIỆU ĐỘC LẬP)

> **CỔNG CHẤT LƯỢNG NGHIỆM THU HỌC LIỆU ĐỘC LẬP (INDEPENDENT QUALITY ASSURANCE GATE)**  
> **Áp dụng tại:** thư mục gốc của repo | **Cập nhật:** 10/2026

---

## 🎯 1. NGUYÊN TẮC TÁCH BIỆT TRÁCH NHIỆM (SEPARATION OF CONCERNS)

1. **Độc lập hoàn toàn với Khâu Sản xuất:**
   - Kỹ năng này **KHÔNG** tham gia soạn thảo hay sinh mới nội dung học liệu.
   - Kỹ năng đóng vai trò là **Thẩm định viên độc lập (Independent Auditor / Quality Gatekeeper)** với góc nhìn phản biện nghiêm ngặt, chỉ đánh giá, chấm điểm và xác nhận học liệu có đạt chuẩn để nghiệm thu hay không.
2. **Kích hoạt tự động bắt buộc (Auto-Trigger):**
   - Bất kỳ khi nào một môn học hoặc một buổi học (Session) được sản xuất xong bởi các skill sản xuất (`direct_material_generator`, `qtkd-lesson-generator`, `ptit_reading_builder`, `ptit_homework_builder`...), `learning_material_verifier` **BẮT BUỘC TỰ ĐỘNG ĐƯỢC GỌI LÊN** để kiểm tra trước khi bàn giao cho người dùng hoặc đồng bộ lên hệ thống LMS.
   - Nếu kết quả kiểm toán **FAIL**, quy trình sản xuất bị chặn lại và yêu cầu khắc phục lỗi (CAPA) ngay lập tức.

---

## 🔍 2. KHUNG TIÊU CHÍ KIỂM TOÁN

```
┌────────────────────────────────────────────────────────────────────────┐
│                   HỆ THỐNG 7 TRỤ CỘT KIỂM TOÁN HỌC LIỆU                │
├─────────────────────────┬──────────────────────────────────────────────┤
│ 1. Cấu trúc Bài đọc     │ 8 thành phần, một doanh nghiệp mỗi Session   │
│ 2. Cấu trúc BTVN        │ 7 phần, Rubric dạng list, CẤM Markdown Table │
│ 3. Câu hỏi Tự luận      │ 3 câu gắn ngữ cảnh, 100% Pure Markdown       │
│ 4. Trắc nghiệm LMS      │ 16 cột và 14 cột, 1 dòng/câu, tỷ lệ <= 1.35  │
│ 5. An toàn Nội dung     │ 0 từ cấm (QUY_CHUAN_TU_NGU_HOC_THUAT.md)     │
│ 6. Nguồn dẫn & Dữ liệu  │ Kích hoạt fact_citation_auditor kiểm chứng   │
│ 7. Vệ sinh Thư mục      │ CẤM .bak trong Học liệu đầu ra/, lưu ở backups│
└─────────────────────────┴──────────────────────────────────────────────┘
```

---

### Trụ Cột 1: Thẩm Định Bài Đọc (`*_Reading.md`)
- [ ] **Tiêu đề H1 & Phân cấp Heading (`H1 -> H2 -> H3`):** Bắt buộc có đúng 1 thẻ `#` / `<h1>` giữ nguyên 100% tên bài theo Syllabus PM; tuyệt đối không nhảy cấp tiêu đề (`H1 -> H3` hoặc `H2 -> H4` trong các hộp Lưu ý / Tổng kết).
- [ ] **Quy tắc Doanh nghiệp xuyên suốt (Single Enterprise per Session):** Toàn bộ các Lesson trong cùng một Session bắt buộc dùng chung duy nhất một doanh nghiệp thực tế. Cấm phân mảnh doanh nghiệp rời rạc giữa các lesson.
- [ ] **Đầy đủ 8 thành phần theo đúng thứ tự sư phạm & Dung lượng `1.200 – 1.800 từ` văn bản thuần:**
  - Khối **Mục tiêu bài học (LLO)** + Khối **`KẾT NỐI BÀI HỌC`** (bắt buộc ở 100% bài đọc, dẫn dắt rõ cầu nối từ bài liền trước).
  - Mục **Tình huống doanh nghiệp** nêu mâu thuẫn/bài toán chưa giải quyết, có sơ đồ `mermaid` chuẩn (cấm `pie`) và kết thúc bằng **câu hỏi dẫn nhập (`?`)** (*Môn Kỹ năng mềm `SKL/SSK` dùng tiền tố `## 2. Tình huống dẫn nhập: ...`; các môn QTKD/Dữ liệu bỏ tiền tố này*).
  - Mục **Lý thuyết cốt lõi** bao phủ 100% các ý trong Syllabus theo đúng trình tự tiên quyết (không dạy khái niệm phái sinh trước khái niệm gốc).
  - Mục **Giải quyết tình huống mở đầu** trả lời trực tiếp bài toán ở phần mở đầu.
  - Mục **Tổng kết** đặt **TRƯỚC** mục **Lưu ý** (Hộp Đỏ Cảnh báo rủi ro & Hộp Xanh Định hướng giải pháp dùng thẻ `<h3>`), cuối cùng là **Tài liệu tham khảo** (tối thiểu **3–5 nguồn chuẩn APA 7th**).
  - Thuật ngữ tiếng Anh bọc `<dfn title="...">`, mọi bảng Markdown bọc trong `<div class="overflow-x-auto">`, 0 Text Emoji Unicode.

---

### Trụ Cột 2: Thẩm Định Bài Tập Về Nhà (`BTVN/*_BTVN_M*.md`) & BTTH (`BTTH/*.md`)
- [ ] **Tiêu đề H1:** `# Bài tập về nhà: [Tên bài tập viết hoa chữ cái đầu, tuyệt đối không capslock toàn bộ]`.
- [ ] **Đầy đủ đúng 7 phần bắt buộc & Trật tự 5 mức Bloom chuẩn (không đảo ngược `M2` và `M3`):**
  1. `## 1. Thông tin bài tập` (Mã bài, Học phần, Session, Lesson, Mã `CLO`, Mức độ Bloom theo đúng thứ tự `M1: VDCB [EASY] -> M2: VDNC [FAIR] -> M3: PT [MEDIUM] -> M4: ST [GOOD] -> M5: TK [EXCELLENT]`, Thời gian `<= 60 phút`).
  2. `## 2. Bối cảnh` & `## 3. Tình huống` & `## 4. Dữ liệu / Thông tin đầu vào`: **Phân hóa độc lập trên cả 15 bài/Session** (môn kỹ năng `SKL`, `SSK` chỉ có 1 bài/Session, không báo thiếu bài và không xét thứ tự `M1..M5`; cấm copy-paste cùng 1 đoạn văn hay cùng 1 bảng số liệu cố định cho 15 bài; cấm rò rỉ dữ liệu chỉ số cuối môn vào các buổi đầu môn; có dòng `*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*` nếu là số liệu giả định).
  3. `## 5. Nhiệm vụ thực hành` & `## 6. Yêu cầu sản phẩm đầu ra`: Độ sâu tư duy và mức tự chủ tăng dần thực chất từ `M1` đến `M5`.
  4. `## 7. Tiêu chí đánh giá sản phẩm (Rubric)`: **BẮT BUỘC ĐỊNH DẠNG 100% BULLET LIST** thiết kế đủ 5 mức chất lượng (*Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém*), kiểm tra câu cuối kết thúc trọn vẹn không bị cắt cụt chữ.
- [ ] 🚨 **Ràng buộc bắt buộc:** **TUYỆT ĐỐI KHÔNG DÙNG BẢNG MARKDOWN TABLE (`|---|`) TRONG RUBRIC BTVN**.
- [ ] **BTTH & Phiếu trình bày bài làm (`Practical_Lab.md`, `Phieu_Trinh_Bay_Bai_Lam.md`):** 4 Tasks định danh rõ mức Bloom & thời lượng phút (`<= 60 phút`); Phiếu trình bày đúng phân cấp `H1 -> H2` (cấm nhảy `# -> ###`), tách đủ **4 mục sản phẩm độc lập 1-1** với 4 Tasks (cấm gộp `Task 2 & 3`), bảng bọc `<div class="overflow-x-auto">`. Đồng bộ 100% `00_Tai_Lieu_Chung/` và `SOP/Handout/Rubric` theo phiên bản Syllabus mới nhất.

---

### Trụ Cột 3: Thẩm Định Câu Hỏi Tự Luận (`*_Essay.md`)
- [ ] **Số lượng & Phân cấp Heading:** Đúng 3 câu hỏi/bài học; tuân thủ phân cấp `H1 -> H2 -> H3` (có tiêu đề `##` bao ngoài trước `### Câu 1..3`, không nhảy `# -> ###`).
- [ ] **Bản chất câu hỏi:** Bám sát ngữ liệu bài đọc để kiểm tra mức độ hiểu lý thuyết cốt lõi, tránh câu hỏi học vẹt chép lại nguyên văn định nghĩa; không dùng thẻ `<div>`/`<span>` hay code block.
- [ ] **Cấu trúc chuẩn:**
  ```markdown
  # Câu hỏi bài đọc: [Tên bài học]
  ## Danh sách câu hỏi tự luận
  ### Câu 1: [Tên chủ đề câu hỏi]
  **Câu hỏi:** [Nội dung câu hỏi]
  **Câu trả lời:** [Nội dung câu trả lời chuẩn xác, súc tích]
  ```

---

### Trụ Cột 4: Thẩm Định Trắc Nghiệm Chuẩn LMS (2 Template riêng — Bỏ Quiz Đầu giờ)
- [ ] **Lesson Quiz (`*_L[YY]_Quiz.xlsx` — 5 câu/file):**
  - Template duy nhất: `Lesson quiz template.xlsx`, Sheet `Template Import Quiz`, 16 cột phẳng, tổng 6 dòng (1 header + 5 câu tình huống thực tế, không hỏi định nghĩa suông, phương án nhiễu hợp lý).
- [ ] **Exit Quiz / Session Quiz (`*_Exit_Quiz.xlsx` — Ngân hàng 45 câu/file):**
  - Template bắt buộc duy nhất: `learning_material/resources/Exit quiz template.xlsx` (giữ nguyên cả 2 sheet `Template Import Quiz` và `Huong dan`), 14 cột phẳng, tổng 46 dòng (45 câu **Context-Driven** độc lập).
  - **Chống công thức ghép chuỗi & phương án nhiễu rập khuôn:** Cấm khuôn câu dẫn lặp lại (*"vận dụng nghiệp vụ tình huống XX"*, *"quyết định nào chuẩn xác nhất"* hàng loạt), cấm `"Thực hiện + <danh từ>"`, cấm 3 đáp án nhiễu vô lý (*"Sao chép y nguyên..."*, *"Bỏ qua..."*, *"Cắt giảm toàn bộ..."*), cấm cắt cụt từ tiếng Việt ở cuối ô.
  - Đủ 4 cột giải thích **riêng biệt, sâu sắc cho từng phương án** (`Đúng. Vì ...` / 3 câu `Sai. Vì ...` khác nhau), 0 tiền tố kép `"Sai. Đúng."`, 0 nhân bản bộ đáp án, 0 lồng ngoặc lỗi `(...(...))`, 0 lộ đáp án qua từ khóa mở đầu cố định (`"Bắt buộc..."`).
- [ ] **Bỏ Entrance Quiz:** Không yêu cầu file Quiz Đầu giờ.
- [ ] ⚖️ **RÀNG BUỘC CÂN BẰNG THỊ GIÁC & VỊ TRÍ ĐÁP ÁN:**
  - Tỷ lệ độ dài 4 phương án $\max / \min \le 1.35$; phân bổ vị trí đáp án đúng tự nhiên 20%–30% (không quá 33%–35%, không 3 câu liên tiếp trùng đáp án).

---

### Trụ Cột 5: An Toàn Nội Dung, Từ Cấm & Chống Emoji (`QUY_CHUAN_TU_NGU_HOC_THUAT.md`)
- [ ] Quét toàn bộ nội dung học liệu (`.md` và `.xlsx`) theo danh mục từ cấm đầy đủ tại `QUY_CHUAN_TU_NGU_HOC_THUAT.md`:
  `thảm họa`, `thảm hoạ`, `ác mộng`, `kinh hoàng`, `kinh khiếp`, `khủng khiếp`, `chết người`, `chết chóc`, `chết chìm`, `tự sát`, `tàn khốc`, `đẫm máu`, `hủy diệt`, `tàn phá`, `vỡ trận`, `bóp nghẹt`, `nghiền nát`, `đốt tiền`, `toang`, `siêu nhanh`, `mới toanh`, `trong tích tắc`, `mổ xẻ`, `giải phẫu`, `nhức nhối`, `rơi rụng`, `ép khách`, `ép mua`, `nhồi nhét`, `ảo tưởng`, `học vẹt`, `sống còn`, `sinh tử`, `tê liệt`, `bỏ bê`, `thần tốc`, `chắp vá`, `xả kho`, `chợ rao vặt`, `sao chép nguyên xi`, `chăm chăm`, `viển vông`, `bơm thêm tiền`, `hóc búa`, `vụng về`.
- [ ] **0 Text Emoji Unicode**, ngôn ngữ 100% tiếng Việt có dấu, văn phong học thuật, trung tính và khách quan.

---

### Trụ Cột 6: Thẩm Định Nguồn & Số Liệu Thực Nghiệm (Fact & Citation)
- [ ] Tự động kích hoạt skill [`fact_citation_auditor`](../fact_citation_auditor/SKILL.md) để:
  - Kiểm tra tính xác thực của danh ngôn, phát biểu của các chuyên gia / CEO.
  - Kiểm tra các định nghĩa lý thuyết có trích dẫn đúng nguyên bản học thuật.
  - Kiểm tra các số liệu thực chứng phải có nguồn dẫn hoặc có disclaimer giả định.

---

## 🛠️ 3. LỆNH THỰC THI KIỂM TOÁN TỰ ĐỘNG

Khi thẩm định một môn học, Agent chạy trực tiếp script kiểm toán tự động:
```powershell
python "scripts/common_utilities/verify_learning_material.py" --course "<Đường dẫn thư mục môn học>"
```

### Tiêu Chí Xếp Hạng Kết Quả:
- 🟢 **PASS (ĐẠT CHUẨN XUẤT BẢN):** 100% các tiêu chí đều đạt, 0 lỗi vi phạm. Sẵn sàng bàn giao; chỉ đưa lên LMS khi người phụ trách yêu cầu.
- 🟡 **WARNING (CẦN LƯU Ý):** Có khuyến nghị tối ưu (ví dụ: bổ sung thêm 1 nguồn tài liệu tham khảo), nhưng không vi phạm các quy tắc nghiêm ngặt.
- 🔴 **FAIL (CHẶN NGHIỆM THU):** Có ít nhất 1 lỗi vi phạm cấu trúc (vỡ markdown table rubric, từ cấm, tỷ lệ quiz > 1.35, thiếu phần bắt buộc). Bắt buộc sửa chữa trước khi tiếp tục.
