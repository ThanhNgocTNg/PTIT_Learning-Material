---
name: fact_citation_auditor
description: >-
  Kỹ năng thẩm định học thuật chuyên sâu: Kiểm tra tính xác thực của danh ngôn, phát biểu, định nghĩa
  khoa học, số liệu thống kê và nguồn trích dẫn học thuật (Anti-Hallucination & Academic Fact Checker).
  Được gọi tự động bởi learning_material_verifier sau khi sản xuất học liệu.
---

# KỸ NĂNG: FACT & CITATION AUDITOR (THẨM ĐỊNH NGUỒN, DANH NGÔN & SỐ LIỆU HỌC THUẬT)

> **HÀNG RÀO CHỐNG ẢO GIÁC HỌC THUẬT (ANTI-HALLUCINATION ACADEMIC QUALITY GATE)**  
> **Áp dụng tại:** `D:\Tài nguyên học tập\` | **Cập nhật:** 10/2026

---

## 🎯 1. MỤC TIÊU CỐT LÕI

Kỹ năng này giải quyết thách thức lớn nhất của các mô hình AI khi sinh học liệu: **Ảo giác học thuật (Hallucination)**, bao gồm việc tự sáng tác danh ngôn gán cho người nổi tiếng, tự bịa số liệu thống kê không nguồn dẫn, hoặc trích dẫn các tài liệu không tồn tại.

`fact_citation_auditor` đóng vai trò là Chuyên gia Thẩm định Học thuật (Fact-Checking & Academic Citation Specialist), chịu trách nhiệm rà soát mọi tuyên bố tri thức, số liệu và nguồn trích dẫn trong toàn bộ học liệu.

---

## 🔍 2. KHUNG THẨM ĐỊNH 4 TẦNG HỌC THUẬT

```
┌────────────────────────────────────────────────────────────────────────┐
│                   4 TẦNG KIỂM TRA TÍNH XÁC THỰC HỌC THUẬT              │
├─────────────────────────┬──────────────────────────────────────────────┤
│ Tầng 1: Danh ngôn & Ý kiến│ Kiểm tra tính xác thực của phát biểu, tác giả│
│ Tầng 2: Định nghĩa & Khung│ Khớp với sách giáo khoa chuẩn mực quốc tế    │
│ Tầng 3: Số liệu Thống kê  │ Có nguồn dẫn uy tín HOẶC disclaimer giả định │
│ Tầng 4: Danh mục Nguồn    │ Chuẩn APA/Harvard, sách/báo cáo tồn tại thật │
└─────────────────────────┴──────────────────────────────────────────────┘
```

---

### Tầng 1: Thẩm Định Danh Ngôn & Phát Biểu (Quotes & Attribution Verification)
1. **Kiểm tra tác giả chính chủ:**
   - Mọi câu nói, trích dẫn gán cho các nhân vật kinh điển (Peter Drucker, Philip Kotler, Michael Porter, Steve Jobs, Bill Gates, Simon Sinek, Garr Reynolds, Barbara Minto...) phải được kiểm chứng: Nhân vật đó có thực sự phát biểu câu nói này không?
   - Cấm hoàn toàn việc tự gán một câu châm ngôn vô danh hoặc tự sinh vào miệng của một nhà tư tưởng lớn.
2. **Ngữ cảnh phát biểu:**
   - Câu nói phải được đặt đúng ngữ cảnh chuyên môn, nêu rõ tác phẩm gốc (Tên sách, bài báo HBR, bài diễn thuyết TED hoặc sự kiện).

---

### Tầng 2: Thẩm Định Định Nghĩa & Khung Lý Thuyết (Definition & Framework Rigor)
1. **Chuẩn hóa theo giáo trình kinh điển:**
   - Các mô hình quản trị, kinh doanh và công nghệ phải khớp với định nghĩa của các nhà sáng lập lý thuyết hoặc sách giáo khoa chuẩn mực:
     - **Quản trị học:** Henri Fayol (P.O.L.C), Stephen Robbins & Mary Coulter (*Management*).
     - **Marketing:** Philip Kotler & Gary Armstrong (*Principles of Marketing*), mô hình 4P/7P của E. Jerome McCarthy / Booms & Bitner.
     - **Chiến lược:** Michael Porter (*Competitive Strategy* - 5 Lực lượng cạnh tranh, Chuỗi giá trị).
     - **Thuyết trình:** Barbara Minto (*The Pyramid Principle*), Garr Reynolds (*Presentation Zen*), Nancy Duarte (*Resonate*, *Slide:ology*).
     - **Trí tuệ nhân tạo:** Stuart Russell & Peter Norvig (*Artificial Intelligence: A Modern Approach*).
2. **Cấm xuyên tạc bản chất khái niệm:**
   - Không được cắt xén làm sai lệch các khái niệm cốt lõi (ví dụ: nhầm lẫn giữa Chatbot, AI Automation và AI Agent; nhầm lẫn giữa OKR và KPI).

---

### Tầng 3: Thẩm Định Số Liệu Thống Kê & Đo Lường (Statistical Data & Evidence Audit)
Mọi số liệu định lượng (phần trăm tăng trưởng, doanh thu, khảo sát thị trường, tỷ lệ chuyển đổi...) xuất hiện trong bài đọc, bài thực hành và bài tập về nhà bắt buộc phải thuộc một trong hai nhóm sau:

#### Nhóm A: Số liệu thực tế của Doanh nghiệp / Thị trường
- **BẮT BUỘC ghi rõ nguồn dẫn xuất xứ uy tín:**
  - Tổ chức nghiên cứu thị trường: Gartner, McKinsey & Company, Boston Consulting Group (BCG), Bain & Company, Statista, Nielsen, PwC, Deloitte, EY, KPMG...
  - Báo cáo chính thống: Báo cáo tài chính kiểm toán của doanh nghiệp niêm yết, Báo cáo thường niên, Tổng cục Thống kê Việt Nam (GSO), Ngân hàng Thế giới (World Bank).
  - Cú pháp chuẩn mực: `(Theo Báo cáo Gartner, 2024)`, `(Nguồn: Báo cáo thường niên FPT Software, 2023)`.

#### Nhóm B: Số liệu giả định phục vụ thực hành & giải quyết tình huống (Case Study)
- Nếu số liệu được xây dựng nhằm mô phỏng bài toán cho sinh viên tính toán, phân tích:
- **BẮT BUỘC PHẢI CÓ DÒNG GHI CHÚ MIỄN TRỪ TRÁCH NHIỆM (DISCLAIMER) CHUẨN:**
  ```markdown
  *Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
  ```
- 🚨 **CẢNH BÁO:** Bất kỳ bài học nào đưa ra số liệu chi tiết mà KHÔNG có nguồn dẫn thực tế và KHÔNG có dòng ghi chú giả định sẽ bị tính là lỗi học thuật nghiêm trọng.

---

### Tầng 4: Thẩm Định Danh Mục Tài Liệu Tham Khảo (Reference List Audit)
1. **Quy chuẩn danh mục tham khảo (`## 5. Tài liệu tham khảo` trong Reading):**
   - Tối thiểu 2 đến 3 nguồn học thuật chất lượng cao.
   - Định dạng chuẩn APA hoặc Harvard: `Họ tên tác giả (Năm xuất bản). *Tên sách/bài báo*. Nhà xuất bản / Tạp chí.`
2. **Xác minh sự tồn tại của nguồn:**
   - Tuyệt đối cấm việc AI tự bịa ra tên sách, tên tác giả hoặc nhà xuất bản không có thật.
   - Các nguồn dẫn phải là sách kinh điển, bài báo trên các tạp chí uy tín (Harvard Business Review, Forbes, MIT Sloan Management Review...) hoặc tài liệu đào tạo chính thống của các tổ chức quốc tế.

---

## 🛠️ 3. LỆNH THỰC THI KIỂM TOÁN HỌC THUẬT

Chạy công cụ kiểm tra tính xác thực nguồn và dữ liệu:
```powershell
python "D:\Tài nguyên học tập\scripts\common_utilities\audit_citations_and_facts.py" --course "<Đường dẫn thư mục môn học>"
```

### Các Cảnh Báo Được Báo Cáo:
- `[UNVERIFIED_QUOTE]`: Phát hiện trích dẫn danh ngôn không rõ xuất xứ hoặc có nguy cơ gán sai tác giả.
- `[UNSOURCED_DATA]`: Phát hiện số liệu thống kê nhưng thiếu nguồn dẫn và thiếu disclaimer giả định.
- `[INVALID_REFERENCE]`: Mục tài liệu tham khảo có định dạng sai chuẩn hoặc thiếu thông tin tác giả/nhà xuất bản.
- `[TERMINOLOGY_DRIFT]`: Định nghĩa thuật ngữ sai lệch so với giáo trình chuẩn.
