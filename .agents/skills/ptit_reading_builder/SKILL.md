---
name: ptit_reading_builder
description: >-
  Kỹ năng tự động hóa quy trình xây dựng, format và đóng gói nội dung "Bài đọc" (Reading Material) cho dự án giáo trình điện tử PTIT x Rikkei Education. Sử dụng skill này khi user yêu cầu tạo, sửa, hoặc rà soát các file *Reading.md.
---

# Hướng dẫn xây dựng và format nội dung Bài đọc (Reading Material)

Kỹ năng này định nghĩa bộ tiêu chuẩn cấu trúc và giao diện bắt buộc cho tất cả các Bài đọc (Reading Material) của các môn học.

## 0. Tiêu chuẩn Tiêu đề Bài học (Lesson Title Standard)
- Tiêu đề H1 (`# Lesson X: [Tên bài học]`) **BẮT BUỘC giữ nguyên chính xác 100% theo Khung chương trình (Syllabus)**.
- Tuyệt đối **KHÔNG TỰ Ý THÊM BỚT**, không thêm phụ đề (subtitles) hay diễn đạt lại.

## 0.1. Tiêu chuẩn Nhất quán Doanh nghiệp trong cùng Session (Single Enterprise per Session Standard)
- **Quy tắc bắt buộc:** Trong cùng một Session học tập, **100% CÁC BÀI ĐỌC (Lesson 1, Lesson 2, Lesson 3...) BẮT BUỘC DÙNG CHUNG DUY NHẤT 1 DOANH NGHIỆP / CASE STUDY XUYÊN SUỐT** (ví dụ AI101: mọi bài đọc của Session 01 cùng dùng NovaCare Retail). Môn kỹ năng `SKL`, `SSK` dùng tình huống cá nhân theo `soft_skills_material_builder`.
- **Tiêu chuẩn Gần gũi & Thời gian Hiện đại:** Bắt buộc ưu tiên các doanh nghiệp, thương hiệu thân thuộc, gần gũi với sinh viên và bối cảnh Việt Nam (Vinamilk, Thế Giới Di Động, VinFast, Highlands Coffee, Haidilao, CellphoneS, Base.vn, Coolmate, FPT...). Dữ liệu, bối cảnh và tình huống phải **thuộc các năm gần đây (ưu tiên từ 2020 đến nay)**; tuyệt đối không dùng các ví dụ cũ kỹ từ thế kỷ trước (thập niên 1970, 1980, 1990).
- **Tuyệt đối KHÔNG phân mảnh:** Cấm hoàn toàn việc mỗi Lesson dùng một doanh nghiệp rời rạc (Ví dụ vi phạm: L01 IBM, L02 FPT, L03 Vinamilk). Mạch truyện phải liền mạch: L01 đặt bối cảnh & thách thức -> L02 đào sâu công cụ/quy trình giải quyết tại doanh nghiệp đó -> L03 tối ưu/mở rộng tại doanh nghiệp đó.
- **Đồng bộ bài tự luận Essay:** 3 câu hỏi bám lý thuyết cốt lõi của bài, gắn với tình huống của Session để kiểm tra mức độ hiểu; không hỏi chép lại định nghĩa, không đòi phân tích ngoài phạm vi bài. Chi tiết ở mục 6.


## 0.2. Quy định Lưu trữ Tệp Sao lưu (.bak / Backup)
- **TUYỆT ĐỐI KHÔNG lưu file .bak hoặc file tạm** trực tiếp trong thư mục Bài đọc/ hay bất kỳ thư mục con nào của learning_material/output/.
- Mọi bản sao lưu trước khi cập nhật nội dung bài đọc BẮT BUỘC phải lưu tại backups/output_bak/... theo đúng cấu trúc đường dẫn tương đối.

## 0.3. Tiêu chuẩn Ngôn ngữ Phổ thông & Quy trình Chung (Plain Business Language & Standard General Workflow)
- **Ngôn ngữ phổ thông, tự nhiên, sát thực tế doanh nghiệp (Tuyệt đối KHÔNG viết lộ các câu meta-comment như 'Dành cho sinh viên khối ngành kinh tế...', 'Sinh viên kinh tế không cần...' vào nội dung học liệu):**
  - Tuyệt đối KHÔNG dùng các từ dịch cứng, tối nghĩa từ tiếng Anh sang tiếng Việt.
  - Bắt buộc dùng **`AI Agent`** (tuyệt đối KHÔNG dịch thành *"Tác tử nhân tạo"* hay *"tác tử"*).
  - Bắt buộc dùng **`Tự rà soát và điều chỉnh (Reflection)`** (KHÔNG dịch thành *"Phản tư"*).
  - Dùng các cụm từ tự nhiên, quen thuộc: *Quá tải bộ nhớ thông tin* (thay vì *Ngộ độc ngữ cảnh*), *Quy chuẩn bàn giao dữ liệu* (thay vì *Khế ước chuyển giao*), *Câu lệnh gộp chung quá dài* (thay vì *Câu lệnh nguyên khối*), *Chèn câu lệnh giả mạo* (thay vì *Tiêm chỉ thị*).
- **Tách bạch Quy trình Chung trong phần Lý thuyết:**
  - Trong phần Lý thuyết, mọi quy trình kỹ thuật/nghiệp vụ bắt buộc phải có **Quy trình chung (Standard General Workflow)** áp dụng tổng quát, tuyệt đối không trộn lẫn dữ liệu riêng của công ty vào quy trình lý thuyết chung.
- **Cấu trúc 8 thành phần chuẩn mực (Đúng thứ tự sư phạm, không đảo ngược, không nhảy cấp Heading `H1 -> H2 -> H3`):**
  - `# Lesson X: [Tên bài chính xác 100% theo Khung PM]` *(Thẻ H1 duy nhất ở đầu bài)*
  - Khối **Mục tiêu bài học (LLO)** + Khối **`KẾT NỐI BÀI HỌC`** *(Bắt buộc ở MỌI bài đọc, kể cả Lesson 2..N và bài mở đầu chặng mới, dẫn dắt rõ cầu nối từ bài liền trước sang bài hiện tại)*.
  - *Lưu ý trật tự các mục cuối bài:* Mục **Tổng kết** (`## Tổng kết`) **BẮT BUỘC ĐẶT TRƯỚC** mục **Lưu ý** (`## Lưu ý`), sau cùng là **Tài liệu tham khảo** (`## Tài liệu tham khảo` với tối thiểu **3–5 nguồn chuẩn APA 7th**).
  - Với bố cục đánh số 7 mục `H2`:
    1. `## 1. Mục tiêu bài học` (kèm khối Kết nối bài học)
    2. `## 2. [Tên bối cảnh / tình huống thực tế cụ thể]` (**TUYỆT ĐỐI KHÔNG đưa cụm `'Tình huống dẫn nhập'`, `'Case Study Thực Tiễn:'`, hay `'Tình huống thực tế:'` vào tiêu đề**; bắt buộc nêu mâu thuẫn/thách thức chưa giải quyết, có sơ đồ `mermaid` chuẩn và kết thúc bằng **câu hỏi dẫn nhập `?`**)
    3. `## 3. [Nội dung lý thuyết cốt lõi & Quy trình chung]` (Đánh số tiểu mục `### 3.1...`, `### 3.2...` bao phủ **100% các ý trong Syllabus** theo đúng trình tự tiên quyết — không dạy khái niệm phái sinh trước khái niệm nền)
    4. `## 4. [Tên bài toán / lời giải cụ thể cho tình huống mở đầu]` (**TUYỆT ĐỐI KHÔNG đưa cụm `'Tình huống dẫn nhập'`, `'Vận dụng giải quyết tình huống dẫn nhập'` hay `'Ứng dụng giải quyết bài toán:'` vào tiêu đề**; giải quyết trực tiếp câu hỏi mở đầu ở Mục 2)
    5. `## 5. Tổng kết` *(Đứng trước Lưu ý)*
    6. `## 6. Lưu ý` *(Đứng sau Tổng kết)*
    7. `## 7. Tài liệu tham khảo` *(Tối thiểu 3–5 nguồn học thuật/báo cáo ngành chuẩn APA 7th)*

## 1. Cách viết từng phần

> **Bố cục áp dụng là 8 thành phần, 7 mục H2 ở mục 0.3.** Phần dưới đây viết theo bố cục cũ (SEL101, MKT101), nên số mục trong ví dụ lệch một bậc: tình huống `## 1` nay là `## 2`, lý thuyết `## 2` nay là `## 3`, phần giải quyết tình huống nay là mục riêng `## 4`. Giữ lại vì cách viết và mẫu giao diện vẫn dùng được; khi khác nhau, theo mục 0.3.

1. **[Tên tình huống thực tế / doanh nghiệp]:** Trình bày trực tiếp tên câu chuyện kinh doanh thực tế của chính doanh nghiệp xuyên suốt Session (Ví dụ: `## 1. Vinamilk và Cuộc Chuyển Mình Lịch Sử Sang Bán Hàng Tư Vấn Giải Pháp Dinh Dưỡng`, `## 1. Thế Giới Di Động (MWG) và Nghệ thuật Đọc vị Chân dung Khách hàng`). **BẮT BUỘC BỎ TIỀN TỐ "Case Study Thực Tiễn:", "Tình huống thực tế:"**. Kèm thẻ hình ảnh minh họa bằng HTML:
   `<div style="margin: 20px 0; text-align: center;"><img src="..." style="width: 100%; max-width: 800px; border-radius: 12px; box-shadow: 0 8px 15px rgba(0,0,0,0.1);"></div>`
2. **[Tên nội dung cốt lõi]:** Trình bày trực tiếp tên nội dung bài học (Ví dụ: `## 2. Nền tảng học tập chủ động`). Tuyệt đối **KHÔNG** dùng các tiền tố công thức như `Lý Thuyết & Công Cụ:`, `Lý thuyết và phương pháp:`. Trình bày lý thuyết hàn lâm sâu sắc, không dùng bullet points sơ sài. Luôn có giải thích nguồn gốc và nguyên lý.
   - **Đoạn văn mở đầu lý thuyết (Áp lực tác nghiệp & Hậu quả doanh số):**
     + Ngay sau tiêu đề `## 2. ...` và trước khi đi vào tiểu mục lý thuyết đầu tiên (`### 2.1...`), BẮT BUỘC trình bày 2 đoạn văn xuôi thuần túy (prose) trả lời 2 câu hỏi thực tiễn:
       * *Đoạn 1:* "Nếu thiếu công cụ/phương pháp này, nhân viên tuyến đầu gặp áp lực tác nghiệp gì?" (áp lực tâm lý, sự bế tắc, lúng túng khi giao tiếp...).
       * *Đoạn 2:* "Hậu quả lên doanh số và rủi ro kinh doanh thế nào?" (tỷ lệ thất thoát khách hàng, sụt giảm doanh thu, tổn thất uy tín...).
     + **ĐỊNH DẠNG VĂN XUÔI THUẦN TÚY (PROSE ONLY):** Tuyệt đối KHÔNG đóng khung thẻ hộp (như `<div>` cam/đỏ hay tiêu đề hộp `TẦM QUAN TRỌNG TÁC NGHIỆP: NẾU THIẾU CÔNG CỤ NÀY?`). Trình bày thành các đoạn văn xuôi tự nhiên, mạch lạc, đồng nhất định dạng với phần nội dung lý thuyết.
     + **TUYỆT ĐỐI CẤM CHÈN BANNER / PILL BADGE QUY TRÌNH:** Tuyệt đối KHÔNG chèn các dải nhãn/banner dạng viên thuốc in hoa (như `KHỞI ĐẦU QUY TRÌNH • THẤU HIỂU TÂM LÝ & CHÂN DUNG KHÁCH HÀNG`, `BƯỚC X TRONG QUY TRÌNH...`, `BỔ TRỢ CÔNG NGHỆ...`) chen ngang giữa các đoạn văn dẫn nhập và các tiểu mục lý thuyết.
   - **Tiểu mục giải quyết tình huống dẫn nhập (Cuối Mục 2):**
     + Nằm ở cuối Mục 2 (ngay trước `## 3. Lưu ý`), giải quyết trọn vẹn tình huống kinh doanh đã nêu ở Mục 1 bằng các công cụ lý thuyết vừa học.
     + **BỎ TIỀN TỐ TRONG TIÊU ĐỀ ĐẦU MỤC:** Tiêu đề tiểu mục chỉ gồm số thứ tự và nội dung thực tế (Ví dụ: `### 2.4. Lời giải cho bài toán đọc vị chân dung khách hàng tại Thế Giới Di Động (MWG)`). Tuyệt đối KHÔNG gắn tiền tố `Giải quyết tình huống dẫn nhập:` hay các khẩu hiệu in hoa cứng nhắc `LỜI GIẢI THỰC CHIẾN TỪ TÌNH HUỐNG...`.
     + **Trình bày văn xuôi liền mạch:** Viết thành đoạn văn phân tích logic từ căn nguyên vấn đề -> giải pháp áp dụng -> kết quả kinh doanh đạt được, không dùng danh sách gạch đầu dòng rời rạc.
3. **Tổng kết & Lưu ý (Đặt `Tổng kết` trước `Lưu ý`, giữ đúng phân cấp `H2 -> H3`, cấm nhảy `H2 -> H4`):**
   - **Tổng kết:** Sử dụng các thẻ Card giao diện trực quan, lưới cân đối (grid), màu sắc phân tách rõ ràng để tóm tắt lý thuyết thay vì liệt kê gạch đầu dòng; tiêu đề thẻ con bên trong dùng `<h3>` (không nhảy từ `<h2>` xuống `<h4>`).
   - **Lưu ý:** Tiêu đề H2 chuẩn xác và duy nhất là **`## Lưu ý`** (kèm số thứ tự mục). **BẮT BUỘC BỎ MỌI TIỀN TỐ / PHỤ ĐỀ NỐI DÀI** (tuyệt đối KHÔNG đặt `## Lưu ý: Cạm bẫy tâm lý...`, `## Cảnh báo rủi ro & giải pháp:`). Dùng giao diện UI Box chuẩn với tiêu đề bên trong là thẻ `<h3>` (không dùng `<h4>` dưới `##` để tránh nhảy cấp Heading):
     - **Hộp Đỏ (Cảnh báo rủi ro):** Nền `#FEF2F2`, viền `#F87171`, tiêu đề `<h3>` là câu văn dẫn dắt mô tả đầy đủ (ví dụ: *"Khi áp dụng công cụ, cần đặc biệt lưu ý nguy cơ:"*), KHÔNG dùng nhãn cứng nhắc *"CẢNH BÁO RỦI RO"* và KHÔNG dùng emoji ❌.
     - **Hộp Xanh (Định hướng giải pháp):** Nền `#F0FDF4`, viền `#34D399`, tiêu đề `<h3>` là câu văn dẫn dắt mô tả, KHÔNG dùng emoji ✅.
4. **Tài liệu tham khảo:** Tối thiểu **3 – 5 nguồn học thuật & báo cáo ngành uy tín trình bày đúng chuẩn APA 7th** (cấm chỉ liệt kê 1–2 nguồn sơ sài).

## 2. Tiêu chuẩn Giao diện Hiện đại & Trẻ trung (Modern Youthful EdTech UI)
*Áp dụng bắt buộc từ môn SEL101, môn DA101 và toàn bộ các môn học về sau (ngoại trừ môn MKT101 giữ phong cách riêng).*

- Không được trình bày bằng plain-text thuần túy.
- **Phong cách chủ đạo:** Thiết kế trẻ trung, hiện đại theo chuẩn EdTech / SaaS UI hiện đại (thẻ bo góc tròn lớn `20-24px`, viền màu nổi bật `2px solid`, thẻ pill phân cấp, đầu nối quy trình trực quan).
- **Bảng màu tươi sáng, hiện đại:**
  - Xanh lam (Blue): Border `#3B82F6`, Text `#2563EB`, Tag bg `#EFF6FF`, Border subtle `#BFDBFE`
  - Xanh ngọc lục bảo (Emerald): Border `#10B981`, Text `#059669`, Tag bg `#ECFDF5`, Border subtle `#A7F3D0`
  - Hổ phách / Vàng ấm (Amber): Border `#F59E0B`, Text `#D97706`, Tag bg `#FFFBEB`, Border subtle `#FDE68A`
  - Tím (Purple): Border `#8B5CF6`, Text `#7C3AED`, Tag bg `#F5F3FF`, Border subtle `#DDD6FE`
  - Đỏ hoa hồng (Rose): Border `#F43F5E`, Text `#E11D48`, Tag bg `#FFF1F2`, Border subtle `#FECDD3`

### 2.1. Mẫu Thẻ Quy trình / Phễu / Khung năng lực (Funnel / Process Step Card)
```html
<div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 24px; padding: 22px 24px; margin: 15px 0; display: flex; align-items: center; justify-content: space-between; gap: 20px; box-shadow: 0 4px 14px rgba(59,130,246,0.06); flex-wrap: wrap;">
  <div style="display: flex; align-items: flex-start; gap: 18px; flex: 1; min-width: 280px;">
    <!-- Index Badge -->
    <div style="width: 48px; height: 48px; min-width: 48px; border: 2px solid #3B82F6; border-radius: 14px; display: flex; align-items: center; justify-content: center; font-size: 22px; font-weight: 800; color: #2563EB; background: #ffffff;">1</div>
    <!-- Content Block -->
    <div>
      <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 6px; flex-wrap: wrap;">
        <h3 style="margin: 0; color: #0F172A; font-size: 17px; font-weight: 700;">Đáng giá (Value - V)</h3>
        <span style="background: #EFF6FF; color: #2563EB; border: 1px solid #BFDBFE; font-size: 11px; font-weight: 700; padding: 2px 10px; border-radius: 9999px;">Tầng 1</span>
      </div>
      <p style="margin: 0 0 10px 0; color: #334155; font-size: 14px; line-height: 1.6;">Nguồn lực có giúp doanh nghiệp nắm bắt kịp thời cơ hội hoặc hóa giải nguy cơ từ môi trường?</p>
      <div style="display: inline-flex; align-items: center; background: #FEF2F2; color: #DC2626; border: 1px solid #FECACA; font-size: 12px; font-weight: 600; padding: 4px 12px; border-radius: 9999px;">
        <span style="color: #EF4444; margin-right: 6px; font-size: 8px;">●</span> Nếu Không: Bất lợi cạnh tranh
      </div>
    </div>
  </div>
  <!-- Right Illustration Box (100% Inline SVG - Zero Unicode Emoji) -->
  <div style="width: 85px; height: 85px; min-width: 85px; border: 1.5px solid #DBEAFE; border-radius: 18px; background: #ffffff; display: flex; align-items: center; justify-content: center; color: #2563EB; box-shadow: 0 2px 6px rgba(0,0,0,0.02);"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 22 8.5 22 15.5 12 22 2 15.5 2 8.5 12 2"></polygon></svg></div>
</div>

<!-- Connector Badge giữa 2 thẻ liền kề -->
<div style="text-align: center; margin: -8px 0 -8px 0; position: relative; z-index: 10;">
  <span style="display: inline-block; padding: 4px 16px; border-radius: 9999px; border: 1.5px solid #2563EB; background: #ffffff; color: #2563EB; font-weight: 700; font-size: 11px; letter-spacing: 0.5px; box-shadow: 0 2px 6px rgba(37,99,235,0.12);">ĐẠT (YES) ↓</span>
</div>
```

### 2.2. Mẫu Hộp Cảnh báo & Giải pháp Hiện đại (Mục Lưu ý — Dùng `<h3>` dưới `<h2>`)
```html
<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi áp dụng công cụ, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">[Nội dung phân tích sai lầm và rủi ro thực tế]</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">[Nội dung định hướng giải pháp hành động chuẩn mực]</p>
</div>
```

### 2.3. Tiêu chuẩn Cân chỉnh Khối nội dung / Lưới Thẻ Hiện đại (Grid / Block Alignment Standard)
- **QUY TẮC CÂN ĐỐI BẮT BUỘC:** Khi trình bày các khối nội dung dạng thẻ (Cards / Blocks) tại Mục 4 (Tổng kết) hoặc các mô hình lý thuyết trong Mục 2: **BẮT BUỘC PHẢI CÂN ĐỐI, CHIA ĐỀU CÁC HÀNG VÀ CỘT, TUYỆT ĐỐI KHÔNG ĐỂ TÌNH TRẠNG LỆCH HÀNG (NHƯ 3 TRÊN 1 DƯỚI)**.
- **Khối 4 thẻ (Ví dụ 4 thẻ Tổng kết, Mô hình 4 bước/4 góc phần tư):** BẮT BUỘC dùng lưới 2 cột chia đều **2 trên 2 dưới**:
  ```html
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
    <!-- 2 thẻ hàng trên, 2 thẻ hàng dưới đối xứng hoàn hảo -->
  </div>
  ```
  *(CẤM dùng `repeat(auto-fit, minmax(240px, 1fr))` cho 4 thẻ vì sẽ khiến trình duyệt tự co 3 thẻ hàng trên và đẩy 1 thẻ lẻ loi xuống hàng dưới).*
- **Khối 2 thẻ (So sánh đối chiếu / Phân loại 2 nhóm):** Dàn đều 2 cột trên 1 hàng (50% - 50%):
  ```html
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
    <!-- 2 thẻ song song trên 1 hàng -->
  </div>
  ```
- **Khối 3 thẻ (3 kênh nhận diện / 3 giai đoạn / 3 đòn bẩy):** Dàn đều 3 cột trên 1 hàng (33.3% mỗi cột):
  ```html
  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
    <!-- 3 thẻ đều nhau trên 1 hàng -->
  </div>
  ```
- **Khối 5 thẻ (như Tổng kết 5 kỹ năng):** Dùng lưới 6 cột: 3 thẻ hàng trên (`grid-column: span 2;`) và 2 thẻ hàng dưới (`grid-column: span 3;`) để cả 2 hàng đều dàn kín 100% bề rộng lưới.
  ```html
  <div style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 16px; margin: 20px 0;">
    <!-- Thẻ 1, 2, 3: style="grid-column: span 2; ..." (Hàng 1: 3 thẻ) -->
    <!-- Thẻ 4, 5:    style="grid-column: span 3; ..." (Hàng 2: 2 thẻ) -->
  </div>
  ```

#### Mẫu 01 Thẻ Tóm tắt Cốt lõi (Single Summary Card Template - Dùng `<h3>` và Vector SVG, 0 Emoji):
```html
<div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
  <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
    <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bản chất Phân tích</h3>
  </div>
  <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chuyển hóa dữ liệu thô thành tri thức hành động qua tháp DIKW.</p>
</div>
```

### 2.4. Tiêu chuẩn Visual Component Trực quan Hóa Nội dung Lý thuyết (Theory Visual Standard)
- **Vị trí hiển thị:** BẮT BUỘC đặt **TRƯỚC** phần nội dung phân tích chi tiết. Đoạn văn xuôi/danh sách ngay sau khối visual đóng vai trò là bài giải thích chuyên sâu cho visual đó.
- **Nguyên tắc cô đọng chữ (Concise Visual Rule):** Chữ trong visual phải được giản lược tối đa, tập trung vào từ khóa cốt lõi và 2 ý nghiệp vụ cô đọng (ví dụ: `**Đặc trưng:** ...`, `**Yêu cầu tác nghiệp / Hành động:** ...`). Không nhồi nhét đoạn văn dài vào trong thẻ visual.
- **Cấu trúc Khung chứa Visual (Outer Container):**
  - Khung viền trắng viền nhạt: `background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);`
  - **Thanh tiêu đề trên (Header bar) với Icon Code Squircle:**
    - Khung icon squircle: `<div style="background: [Mã màu nhấn]; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">...</svg></div>`
    - Tiêu đề in đậm: `font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;`.
    - Đường phân cách dưới: `border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;`.
  - **TUYỆT ĐỐI KHÔNG dùng cụm "Mô Hình Trực Quan: " hay "So Sánh Trực Quan: "**: Tiêu đề đi thẳng vào chủ đề (Ví dụ: `4 Nhóm Thách Thức Tuyến Đầu Của Nghề Bán Hàng`, `3 Vai Trò Chiến Lược Của Lực Lượng Bán Hàng Tuyến Đầu`).
  - **BỎ HOÀN TOÀN các nhãn/badge góc phải**: Không chèn các viên thuốc nhãn in hoa xám góc phải như `THỰC TIỄN BÁN HÀNG`, `MÔ HÌNH BÁN HÀNG`... để thanh tiêu đề tinh gọn và trang nhã.
- **Quy Chuẩn Bắt Buộc Về Icon (Icon Code Standard - 100% Vector SVG):**
  - **TUYỆT ĐỐI CẤM DÙNG EMOJI UNICODE (📦, 🛍️, 🏢, 🤝, ☆, 🛡, 👥, 👁, 📊, ⚡...):** Không được dùng bất kỳ emoji text nào trong visual hay học liệu.
  - **Khung Icon Squircle tiêu đề chính:** Dùng SVG vector màu trắng nét mảnh (`stroke-width="2.2"`, `viewBox="0 0 24 24"` chuẩn Lucide/Feather) đặt trong khối squircle 32x32px bo góc 8px (`border-radius: 8px;`).
  - **Icon trong tiêu đề thẻ con (`<h5>`):** Dùng inline SVG vector (`<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">...</svg>`) với màu stroke đồng bộ với mã màu chữ tiêu đề của thẻ đó.
- **Bảng Màu Chuẩn Theo Số Lượng Thẻ:**
  - **Khối 4 Thẻ / Ma trận 4 góc phần tư (`repeat(2, 1fr)`):**
    - Thẻ 1 (Đỏ/Rose - Góc trên trái): Nền `#FFF1F2`, viền `#FECDD3`, Tiêu đề & Badge `#DC2626`.
    - Thẻ 2 (Vàng/Amber - Góc trên phải): Nền `#FFFBEB`, viền `#FDE68A`, Tiêu đề `#B45309`, Badge `#D97706`.
    - Thẻ 3 (Xanh dương/Blue - Góc dưới trái): Nền `#EFF6FF`, viền `#BFDBFE`, Tiêu đề `#1D4ED8`, Badge `#2563EB`.
    - Thẻ 4 (Xanh lá/Emerald - Góc dưới phải): Nền `#ECFDF5`, viền `#A7F3D0`, Tiêu đề `#047857`, Badge `#059669`.
  - **Khối 3 Thẻ / 3 Trụ Cột / 3 Nguyên Tắc (`repeat(3, 1fr)`):**
    - Thẻ 1: Xanh dương (`#EFF6FF`, viền `#BFDBFE`, badge `#2563EB`).
    - Thẻ 2: Vàng hổ phách (`#FFFBEB`, viền `#FDE68A`, badge `#D97706`).
    - Thẻ 3: Xanh lá (`#ECFDF5`, viền `#A7F3D0`, badge `#059669`).
  - **Khối 2 Thẻ / So Sánh Đối Chiếu 2 Mô Hình (`repeat(2, 1fr)`):**
    - Thẻ 1: Xanh dương (`#EFF6FF`, viền `#BFDBFE`, badge `#2563EB`).
    - Thẻ 2: Xanh lá (`#ECFDF5`, viền `#A7F3D0`, badge `#059669`).
- **Cấu trúc bên trong mỗi thẻ nhỏ (Bố cục Phân tầng Dọc - Vertical Stack):**
  - **Tiêu đề thẻ (`<h5>`):** Đặt ở dòng trên cùng kèm inline SVG vector và chữ in hoa, chiếm trọn 100% chiều ngang để không bị ép rớt chữ (Ví dụ: `1. TẠO RA DOANH THU`).
  - **Thẻ nhãn định danh (Badge):** BẮT BUỘC đặt ở **dòng riêng biệt ngay bên dưới tiêu đề** (`margin-bottom: 12px; display: inline-block; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;`). TUYỆT ĐỐI KHÔNG xếp cùng hàng (`flex space-between`) với tiêu đề vì sẽ thu hẹp không gian khiến tiêu đề bị bẻ gãy thành nhiều dòng vụn vặt.
  - **Phần thân thẻ:** Có 2 gạch đầu dòng cô đọng: `**Đặc trưng / Bản chất:** ...` và `**Yêu cầu tác nghiệp / Tác động:** ...`.

## 3. Quy trình Lưu trữ & Định dạng (Storage & Format Flow)

- **Chỉ duy trì định dạng `.md`:** Toàn bộ nội dung học liệu được viết, lưu trữ và cập nhật trực tiếp dưới định dạng Markdown (`.md`).
- **KHÔNG tự ý sinh `.docx`:** Tuyệt đối KHÔNG tự động chuyển đổi sang `.docx` khi tạo, sửa hoặc rà soát bài đọc. **CHỈ** thực hiện xuất bản hoặc biên dịch sang `.docx` khi người dùng có yêu cầu rõ ràng.
- Lưu trữ trực tiếp ngay tại thư mục Session tương ứng của môn học.
- **Tuyệt đối KHÔNG tạo hoặc sử dụng các folder verify (`[MÃ MÔN HỌC]_Verify`)**.

## 4. Hành động thực thi

Mỗi khi agent được gọi để xử lý Bài đọc, agent PHẢI:
- Tự động áp dụng tất cả các rules Premium UI trên.
- Sửa nội dung file MD cẩn thận để không phá vỡ cú pháp HTML.
- **KHÔNG chạy lệnh biên dịch sang `.docx` trừ khi người dùng yêu cầu cụ thể.**

## 5. Tiêu chuẩn Thời lượng Buổi học & Slide (120 Phút)
- Thời lượng tiêu chuẩn của 1 buổi học (Session) là **120 phút** (không dùng 150 phút).
- Khi tạo hoặc cập nhật Slide hay Kế hoạch bài giảng (Lesson Plan), toàn bộ cấu trúc phân bổ thời gian và dung lượng nội dung phải chuẩn hóa theo tổng thời lượng **120 phút**. Slide làm theo `rikkei-course-slides` (tệp `.pptx`, có ghi chú giảng viên).

## 6. Tiêu chuẩn Câu hỏi Bài đọc & Tự luận (`*_Essay.md`)
- **Phân cấp Heading nghiêm ngặt (`H1 -> H2 -> H3`, cấm nhảy cấp `# -> ###`):**
  - Dòng đầu có tiêu đề `# Câu hỏi bài đọc: ...` (`H1`), theo sau bắt buộc có tiêu đề cấp 2 `## Danh sách câu hỏi tự luận` (`H2`) rồi mới đến `### Câu 1..3` (`H3`).
- **Bám sát nội dung bài đọc & Tránh học vẹt máy móc:**
  - Không đặt câu hỏi yêu cầu chép lại định nghĩa/danh sách suông (*"Trình bày định nghĩa..."*, *"Liệt kê 5 bước..."*); đặt câu hỏi gắn với ngữ liệu/bối cảnh trong bài đọc để kiểm tra mức độ hiểu và nhận diện bản chất lý thuyết.
- **Quy cách trình bày đúng 3 câu hỏi:**
  - `# Câu hỏi bài đọc: [Mã bài - Tên bài học]`
  - `## Danh sách câu hỏi tự luận`
  - `### Câu [1-3]: [Tên chủ đề câu hỏi]`
  - `**Câu hỏi:** [Nội dung câu hỏi]`
  - `**Câu trả lời:** [Nội dung lời giải mẫu chuẩn xác, súc tích]` *(nếu dùng `<details><summary>...</summary>` để ẩn lời giải trên bản đọc offline thì khi upload LMS phải bóc thẻ wrapper để lấy văn bản thuần)*.
- **Quy chuẩn Upload LMS (`lms_set_lesson_reading`):**
  - Trường `content` của từng item trong `questions` (`type: "TEXT"`, `points: 10.0`): Chứa tiêu đề và nội dung Câu hỏi.
  - Trường `options[0].content` (`isCorrect: true`): Chứa nội dung Câu trả lời mẫu.

## 7. Ràng buộc Chống Tái Phạm Lỗi Hệ Thống (Anti-Regression Guardrails từ Feedback MKT101)
1. **Kiểm soát chặt dung lượng Micro-learning (`1.200 – 1.800 từ` văn bản thuần):**
   - Sau khi loại bỏ thẻ HTML và khối mã `mermaid`, số từ văn bản thuần của mỗi bài đọc bắt buộc nằm trong ngưỡng **`1.200 – 1.800 từ`** (không viết sơ sài `< 1.200 từ` và không viết lan man vượt `> 1.800 từ`).
2. **Đối soát 1-1 với Syllabus & Đúng trình tự tiên quyết kiến thức:**
   - Kiểm tra từng cụm từ trong Mục tiêu bài học (LLO) và cột Nội dung chi tiết của Syllabus đều phải có tiểu mục lý thuyết giải thích tường minh trong bài đọc (ví dụ: tiêu đề có *"Nhu cầu và Điểm đau"* thì phải định nghĩa cả *Nhu cầu* lẫn *Điểm đau*; Syllabus yêu cầu *Hành vi khách hàng số* thì phải có tiểu mục riêng).
   - Không dạy khái niệm phái sinh trước khái niệm gốc (ví dụ: không dạy *Key Message* ở Lesson 2 khi *Tuyên ngôn Định vị* đến Lesson 3 mới học).
3. **Chuẩn hóa kỹ thuật HTML/Markdown trên LMS:**
   - Mọi bài đọc (`.md` và `.html`) phải có đúng 1 thẻ tiêu đề cấp 1 (`#` / `<h1>`), phân cấp tuần tự `H1 -> H2 -> H3` (tuyệt đối không nhảy `H1 -> H3` hoặc `H2 -> H4`).
   - Bọc các thuật ngữ chuyên ngành tiếng Anh xuất hiện lần đầu bằng thẻ `<dfn title="Giải thích ngắn gọn...">Thuật ngữ</dfn>` để hiển thị Tooltip thay vì giải thích thô rườm rà trong dòng.
   - Bọc **100% bảng Markdown** bên trong `<div class="overflow-x-auto">\n\n| ... |\n\n</div>` để không vỡ khung trên thiết bị di động.
   - Trong sơ đồ `mermaid`, chỉ dùng các loại biểu đồ tương thích chuẩn (`flowchart`, `graph`, `sequenceDiagram`), **tuyệt đối không dùng `pie`**.
   - **0 từ cấm** theo `QUY_CHUAN_TU_NGU_HOC_THUAT.md` (*mổ xẻ, giải phẫu, rơi rụng, nhức nhối, ép khách, nhồi nhét, ảo tưởng, sống còn, sinh tử, mới toanh, học vẹt, chắp vá, thần tốc, tê liệt...*) và **0 Text Emoji Unicode**.


