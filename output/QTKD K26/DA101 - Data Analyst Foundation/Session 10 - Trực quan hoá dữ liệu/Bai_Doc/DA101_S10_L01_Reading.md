# Lesson 1: Các dạng biểu đồ trong phân tích dữ liệu

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:

- Giải thích vai trò của **Trực quan hóa dữ liệu (Data Visualization)** trong việc tăng tốc tiếp nhận thông tin và hỗ trợ ra quyết định.
- Phân loại được bốn dạng biểu đồ nền tảng gồm <dfn title="Biểu đồ cột dọc - trực quan hóa dữ liệu so sánh giá trị giữa các danh mục hoặc xu hướng thời gian ngắn.">**Column Chart**</dfn>, **Bar Chart**, <dfn title="Biểu đồ đường - trực quan hóa dữ liệu xu hướng liên tục theo các mốc thời gian liền kề.">**Line Chart**</dfn>, **Pie / Donut Chart** và dạng mở rộng **Stacked Bar 100%** (so sánh cơ cấu nhiều nhóm/kỳ).
- Vận dụng ma trận lựa chọn biểu đồ theo ba mục tiêu phân tích cốt lõi (**So sánh**, **Xu hướng**, **Cơ cấu**) và giải thích được lý do ưu tiên một dạng biểu đồ cụ thể trên bộ dữ liệu kinh doanh.
- Phát hiện được lỗi trực quan hóa (Chart Junk, cắt trục giá trị, biểu đồ tròn quá nhiều lát cắt) và thiết kế được biểu đồ hoàn chỉnh kèm tiêu đề hành động (Action Title) phản ánh đúng chỉ tiêu, đơn vị và phạm vi dữ liệu.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Một bức tranh bằng vạn lời nói, nhưng chọn sai bức tranh có thể làm sai lệch cả một quyết định triệu đô. Bước vào không gian trực quan hóa dữ liệu của Session 10, bài học này sẽ giúp bạn nắm vững ngôn ngữ hình ảnh: khi nào dùng Column, Bar, Line hay <dfn title="Biểu đồ tròn - trực quan hóa tỷ trọng cơ cấu đóng góp của các nhóm trong một tổng thể 100%.">Pie Chart</dfn> để truyền tải đúng thông điệp dữ liệu.
  </p>
</div>

## 2. Sunhouse Mall và bài toán chọn đúng biểu đồ trong các đợt siêu sale Shopee

Giai đoạn 2024–2025, gian hàng chính hãng **Sunhouse Mall** trên Shopee Việt Nam liên tục triển khai các chiến dịch ngày đôi 9.9, 10.10, 11.11 và 12.12 với hơn 180 mã đồ gia dụng. Sau 72 giờ mở bán chiến dịch 11.11 năm 2025, đội ngũ vận hành phải gửi báo cáo tổng kết trong vòng 24 giờ để kịp phân bổ ngân sách Shopee Ads và tồn kho cho đợt 12.12.

Tuy nhiên, bản báo cáo đầu tiên gồm 6 trang bảng số dày đặc, một biểu đồ tròn 3D chia tới 11 lát cắt sản phẩm và một biểu đồ đường nối các danh mục không liên tục theo thời gian đã khiến cuộc họp kéo dài thêm gần một giờ chỉ để giải thích lại con số. Ban giám đốc không nhìn thấy ngay nhóm hàng dẫn đầu doanh thu, khung giờ đỉnh điểm 0h–24h hay **cơ cấu nguồn lưu lượng truy cập** giữa Shopee Live, Shopee Ads và tìm kiếm tự nhiên. Đội ngũ Sunhouse Mall cần chuẩn hóa lại nguyên tắc chọn đúng biểu đồ và loại bỏ nhiễu thị giác.

## 3. Vai trò, phân loại biểu đồ và nguyên tắc trực quan hóa chuẩn mực

Khi chuyên viên chỉ gửi bảng tính dày đặc hoặc chọn nhầm loại biểu đồ không phù hợp với bản chất dữ liệu, áp lực giải trình đổ dồn lên buổi họp báo cáo. Người trình bày phải liên tục đọc lại từng con số và tính nhẩm so sánh bằng lời, trong khi người nghe dễ mất tập trung và bỏ lỡ phát hiện chính.

Ở góc độ kinh doanh, một biểu đồ thiết kế sai chuẩn còn gây hại lớn hơn việc không vẽ biểu đồ vì làm biến dạng nhận thức thị giác. Biểu đồ cột cắt trục tung không bắt đầu từ `0` phóng đại chênh lệch nhỏ 3% thành cảm giác tăng gấp đôi; biểu đồ tròn 11 lát cắt 3D làm sai lệch góc nhìn diện tích. Những méo mó thị giác đó trực tiếp dẫn đến quyết định điều chỉnh giá bán, ngân sách quảng cáo và nhập hàng sai lệch.

### 3.1. Vai trò và bốn dạng biểu đồ cơ bản

**Trực quan hóa dữ liệu (Data Visualization)** chuyển hóa số liệu định lượng thành hình ảnh đồ họa giúp não bộ nhận diện nhanh độ dài, độ dốc và tỷ lệ, từ đó khám phá mẫu hình nhanh chóng, chuẩn hóa cách hiểu chung giữa các phòng ban và rút ngắn thời gian ra quyết định.

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #2563EB; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">Bốn Dạng Biểu đồ Nền tảng trong Phân tích Dữ liệu Kinh doanh</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #FFF1F2; border: 1.5px solid #FECDD3; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #DC2626; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
        1. COLUMN CHART (CỘT DỌC)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #DC2626; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">So sánh danh mục ngắn</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> So sánh giá trị giữa ít nhóm (khuyến nghị khoảng 2–5 nhóm) có nhãn ngắn gọn.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý trục:</strong> Trục giá trị nên bắt đầu từ 0 để bảo toàn tỷ lệ chiều cao cột.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="4" y1="6" x2="20" y2="6"></line><line x1="4" y1="12" x2="14" y2="12"></line><line x1="4" y1="18" x2="10" y2="18"></line></svg>
        2. BAR CHART (THANH NGANG)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Xếp hạng & nhãn dài</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> So sánh nhiều danh mục hoặc tên sản phẩm dài không bị nghiêng chữ.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý hiển thị:</strong> Sắp xếp thanh giảm dần từ trên xuống để nổi bật thứ hạng Top.</p>
    </div>
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>
        3. LINE CHART (BIỂU ĐỒ ĐƯỜNG)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Xu hướng thời gian</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Thể hiện biến động liên tục theo giờ, ngày, tuần, tháng hoặc quý.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý đọc:</strong> Không nối danh mục rời rạc; khuyến nghị 3–4 đường để tránh rối mắt.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M21.21 15.89A10 10 0 1 1 8 2.83"></path><path d="M22 12A10 10 0 0 0 12 2v10z"></path></svg>
        4. PIE / DONUT CHART (TRÒN)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Cơ cấu tỷ trọng 100%</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Biểu diễn tỷ trọng các thành phần thuộc cùng một tổng thể 100% tại một thời điểm.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý đọc:</strong> Khuyến nghị 2–5 lát cắt; nhóm nhỏ nên gộp vào "Khác" hoặc chuyển Bar Chart.</p>
    </div>
  </div>
</div>

**Dạng mở rộng cho mục tiêu cơ cấu đa nhóm/đa kỳ — `Stacked Bar 100%` (Biểu đồ thanh chồng 100%):** Khi cần so sánh sự thay đổi cơ cấu tỷ trọng giữa nhiều nhóm hoặc qua nhiều kỳ thời gian (ví dụ so sánh tỷ trọng 4 kênh bán hàng qua 4 quý liên tiếp), vẽ 4 biểu đồ tròn rời rạc khiến người xem rất khó đối chiếu góc cắt. Lúc này, **Stacked Bar 100%** chuẩn hóa mỗi thanh về đúng `100%`, giúp mắt người so sánh trực diện độ dài từng phân đoạn giữa các kỳ (Few, 2012; Knaflic, 2015).

### 3.2. Ma trận lựa chọn biểu đồ và bốn nguyên tắc chuẩn mực

<div class="overflow-x-auto">

| Mục tiêu phân tích | Câu hỏi kinh doanh | Biểu đồ ưu tiên | Biểu đồ cần tránh |
| :--- | :--- | :--- | :--- |
| **So sánh (Comparison)** | Sản phẩm hay khu vực nào bán cao hơn? | **Bar Chart** (nhãn dài, nhiều nhóm, cần xếp hạng), **Column Chart** (ít nhóm, nhãn ngắn) | Pie Chart, Line Chart |
| **Xu hướng (Trend)** | Doanh thu biến động ra sao theo thời gian? | **Line Chart** (chuỗi thời gian liên tục), **Column Chart** (ít mốc thời gian) | Pie Chart |
| **Cơ cấu (Composition)** | Mỗi kênh chiếm bao nhiêu % tổng thể? | **Pie / Donut** (1 tổng thể 100% tại 1 thời điểm, khuyến nghị 2–5 nhóm), **Stacked Bar 100%** (so sánh cơ cấu nhiều nhóm/kỳ) | Pie Chart quá nhiều lát cắt, biểu đồ 3D |

</div>

**Tiêu chí đối chiếu khi nhiều biểu đồ cùng đáp ứng một mục tiêu:** Các con số như 2–5 nhóm, 3–4 đường hay 2–5 lát cắt là **ngưỡng khuyến nghị thiết kế** nhằm bảo đảm khả năng đọc nhanh chứ không phải giới hạn kỹ thuật tuyệt đối; việc lựa chọn còn phụ thuộc vào độ dài nhãn, mức độ chênh lệch giữa các giá trị và khả năng phân biệt chuỗi (Few, 2012; Wexler, Shaffer, & Cotgreave, 2017). Cụ thể:
- *Giữa Column Chart và Bar Chart (So sánh):* ưu tiên **Bar Chart** khi có nhiều nhóm cần xếp hạng hoặc tên danh mục dài (ví dụ *"Máy lọc nước & cây nóng lạnh"*) để nhãn nằm ngang dễ đọc; ưu tiên **Column Chart** khi so sánh ít nhóm có nhãn ngắn (ví dụ 4 quý Q1–Q4).
- *Giữa Pie/Donut Chart và Stacked Bar 100% (Cơ cấu):* chỉ dùng **Pie/Donut** khi mọi thành phần thuộc **cùng một tổng thể cộng lại bằng 100%** tại **một thời điểm duy nhất**; dùng **Stacked Bar 100%** khi cần so sánh tỷ trọng cơ cấu thay đổi giữa nhiều nhóm hoặc nhiều kỳ liên tiếp.

Theo Knaflic (2015), Few (2012) và Tufte (2001), mọi biểu đồ kinh doanh chuẩn mực cần đáp ứng bốn nguyên tắc: (1) **Giảm nhiễu thị giác (Chart Junk)** như bỏ 3D, viền đậm, đường lưới dày; (2) **Giữ trục giá trị bắt đầu từ `0` đối với biểu đồ cột và thanh biểu diễn giá trị tuyệt đối** (ví dụ không cắt trục bắt đầu từ 800 triệu làm cột 1.420 triệu trông cao gấp 4 lần cột 960 triệu; lưu ý khi biểu đồ thể hiện hai chỉ số khác đơn vị đo như Combo Chart, cần tách hai trục giá trị riêng và kiểm tra đơn vị, thang đo của từng trục); (3) **Kiểm soát mật độ hiển thị** (khuyến nghị không vượt quá 5 lát cắt trên Pie/Donut Chart và gộp nhóm nhỏ vào "Khác"); và (4) **Đặt tiêu đề hành động (Action Title)** nêu thẳng phát hiện chính kèm chỉ tiêu, đơn vị và phạm vi dữ liệu thay vì tiêu đề mô tả thụ động (ví dụ: đổi *"Doanh thu theo nhóm ngành hàng"* thành *"Nồi chiên không dầu dẫn đầu với 1.420 triệu đồng, chiếm 35,5% doanh thu chiến dịch 11.11"*).

### 3.3. Quy trình chung chọn và kiểm định biểu đồ (Standard General Workflow)

```mermaid
flowchart LR
    A["Bước 1: Xác định mục tiêu & Kiểm tra dữ liệu nguồn"] --> B["Bước 2: Kiểm tra số nhóm và độ dài nhãn"]
    B --> C["Bước 3: Chọn dạng biểu đồ khớp ma trận"]
    C --> D["Bước 4: Cắt bỏ Chart Junk và kiểm tra gốc trục"]
    D --> E["Bước 5: Đặt Action Title, đối chiếu số liệu & kiểm định 5 giây"]
```

**Checklist kiểm định biểu đồ ("đọc 5 giây") ở Bước 5:** Trước khi đưa biểu đồ vào báo cáo, kiểm tra nhanh 5 tiêu chí: (1) loại biểu đồ có khớp trực tiếp câu hỏi phân tích không; (2) trục X và trục Y đã gán đúng biến dữ liệu chưa; (3) đơn vị đo và kỳ phân tích đã hiển thị rõ ràng chưa; (4) thang đo trục giá trị có bảo toàn tỷ lệ trung thực không (đặc biệt kiểm tra riêng hai trục nếu là Combo Chart); và (5) `Action Title` có phản ánh chính xác chỉ tiêu, con số và phạm vi dữ liệu trong bảng nguồn không.

## 4. Tái thiết kế hệ thống biểu đồ báo cáo chiến dịch 11.11 tại Sunhouse Mall

Thay cho báo cáo 6 trang bảng và biểu đồ tròn 3D gồm 11 lát cắt, đội ngũ **Sunhouse Mall (Shopee Việt Nam)** tách rõ ba câu hỏi quản trị đi kèm ba bảng dữ liệu độc lập chuẩn cấu trúc để dựng trực tiếp trên bảng tính: (1) Nhóm ngành hàng nào dẫn đầu doanh thu? (2) Doanh thu biến động theo 24 khung giờ ra sao? và (3) Cơ cấu nguồn lưu lượng truy cập toàn chiến dịch phân bổ thế nào?

**Bảng 1A – Doanh thu theo nhóm ngành hàng chiến dịch 11.11 (dùng cho Bar Chart):**

<div class="overflow-x-auto">

| Nhóm ngành hàng | Doanh thu 11.11 (triệu đồng) | Tỷ trọng doanh thu (%) |
| :--- | :---: | :---: |
| **Nồi chiên không dầu** | 1.420 | 35,5% |
| **Bếp từ đôi & đơn** | 960 | 24,0% |
| **Bộ nồi inox & chảo chống dính** | 720 | 18,0% |
| **Máy lọc nước & cây nóng lạnh** | 540 | 13,5% |
| **Gia dụng nhỏ khác (7 nhóm gộp)** | 360 | 9,0% |
| **Tổng cộng chiến dịch** | **4.000** | **100,0%** |

</div>

**Bảng 1B – Cơ cấu nguồn lưu lượng truy cập toàn chiến dịch 11.11 (dùng cho Donut Chart):**

<div class="overflow-x-auto">

| Nguồn lưu lượng truy cập | Tỷ trọng lưu lượng (%) |
| :--- | :---: |
| **Shopee Live** | 46,0% |
| **Shopee Ads** | 31,0% |
| **Tự nhiên / Search** | 17,0% |
| **Affiliate & Khác** | 6,0% |
| **Tổng cơ cấu lưu lượng** | **100,0%** |

</div>

**Bảng 2 – Dữ liệu doanh thu liên tục theo 24 khung giờ ngày 11.11 (cấu trúc chuẩn 2 cột phục vụ chọn trực tiếp X-axis và Series cho Line Chart):**

<div class="overflow-x-auto">

| Khung giờ (`X-axis`) | Doanh thu (`Series`, triệu đồng) |
| :--- | :---: |
| 00h–01h *(Đỉnh 1)* | **380** |
| 01h–02h *(Đỉnh 1)* | **340** |
| 02h–03h | 110 |
| 03h–04h | 55 |
| 04h–05h | 40 |
| 05h–06h | 45 |
| 06h–07h | 75 |
| 07h–08h | 95 |
| 08h–09h | 120 |
| 09h–10h | 155 |
| 10h–11h | 165 |
| 11h–12h | 170 |
| 12h–13h | 220 |
| 13h–14h | 180 |
| 14h–15h | 135 |
| 15h–16h | 120 |
| 16h–17h | 115 |
| 17h–18h | 125 |
| 18h–19h | 145 |
| 19h–20h | 190 |
| 20h–21h *(Đỉnh 2)* | **360** |
| 21h–22h *(Đỉnh 2)* | **370** |
| 22h–23h | 175 |
| 23h–24h | 115 |
| **Tổng cộng 24 giờ** | **4.000** |

</div>

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Việc tách riêng Bảng 1A và Bảng 1B giúp tránh nhầm lẫn rằng tỷ trọng nguồn lưu lượng thuộc về từng nhóm sản phẩm; đồng thời cấu trúc 2 cột liên tục của Bảng 2 giúp chọn vùng dữ liệu (`Data range`) trực tiếp khi vẽ Line Chart mà không phải ghép cột thủ công.*

Báo cáo mới sử dụng đúng ba biểu đồ chuẩn mực khớp với ba bảng độc lập: (1) **Bar Chart** từ Bảng 1A sắp xếp giảm dần với trục giá trị bắt đầu từ `0` làm nổi bật Nồi chiên không dầu (1.420 triệu đồng, 35,5%) và Bếp từ (960 triệu đồng, 24,0%); (2) **Line Chart** từ Bảng 2 theo 24 khung giờ liên tục cho thấy hai đỉnh doanh thu `00h–02h` (720 triệu đồng) và `20h–22h` (730 triệu đồng); và (3) **Donut Chart** từ Bảng 1B gồm 4 lát cắt kèm tiêu đề hành động chính xác theo đúng chỉ tiêu đo lường: *"Shopee Live chiếm 46,0% tổng lưu lượng truy cập chiến dịch 11.11, vượt Shopee Ads (31,0%)"* *(không viết nhầm thành "46% doanh thu" vì tỷ trọng lưu lượng không đồng nghĩa với tỷ trọng doanh thu)*.

**Lưu ý phạm vi diễn giải và khuyến nghị:** Từ ba bảng hiện tại, ban giám đốc có đủ căn cứ ưu tiên tồn kho cho nhóm Nồi chiên không dầu và Bếp từ (chiếm 59,5% tổng doanh thu) và ghi nhận khung `20h–22h` đạt doanh thu cao nhất ngày (730 triệu đồng) trong khi Shopee Live dẫn đầu lưu lượng truy cập toàn chiến dịch (46,0%). Tuy nhiên, vì dữ liệu chưa tách doanh thu hoặc tỷ lệ chuyển đổi theo **từng nguồn truy cập tại từng khung giờ**, đề xuất tăng ngân sách livestream vào khung `20h–22h` cho đợt 12.12 mới là **giả thuyết ưu tiên cần kiểm chứng bổ sung** bằng báo cáo doanh thu/chuyển đổi theo nguồn × khung giờ trước khi chốt phân bổ ngân sách.

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi lựa chọn và thiết kế biểu đồ báo cáo kinh doanh, người phân tích dễ mắc các lỗi sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Dùng Line Chart nối các danh mục không có tính liên tục thời gian; nhồi từ 6 lát cắt trở lên hoặc bật hiệu ứng 3D trên biểu đồ tròn làm méo góc nhìn tỷ lệ; và cắt trục tung của biểu đồ cột bắt đầu trên 0 khiến chênh lệch nhỏ bị phóng đại sai lệch.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để biểu đồ trung thực, sắc nét và dễ đọc trong 5 giây đầu tiên, chuyên viên nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Xác định mục tiêu phân tích trước khi vẽ (So sánh → Bar/Column, Xu hướng → Line, Cơ cấu 2–5 nhóm → Pie/Donut), giữ trục Y bằng 0 cho mọi biểu đồ cột/thanh, sắp xếp giảm dần theo giá trị, cắt giảm Chart Junk và luôn viết tiêu đề hành động nêu thẳng phát hiện chính.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #EFF6FF; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Vai trò trực quan hóa</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Biến bảng số liệu thành tín hiệu thị giác giúp nhận diện nhanh xu hướng, chênh lệch và tăng tốc ra quyết định.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #ECFDF5; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Đúng mục tiêu, đúng biểu đồ</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">So sánh dùng Column/Bar, xu hướng thời gian dùng Line, cơ cấu tổng 100% tối đa 5 nhóm dùng Pie/Donut.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #FFFBEB; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Trung thực thị giác</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Giữ gốc trục Y từ 0 với biểu đồ cột, loại bỏ 3D và cắt giảm Chart Junk để bảo toàn tỷ lệ thật.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #F5F3FF; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tiêu đề hành động</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Viết Action Title khẳng định ngay phát hiện cốt lõi để người xem nắm trọn thông điệp tức thì.</p>
  </div>
</div>

**Bảng tóm tắt nhanh ra quyết định chọn biểu đồ khi gặp bộ dữ liệu mới:**

<div class="overflow-x-auto">

| Mục tiêu phân tích | Biểu đồ phù hợp | Điều kiện sử dụng khuyến nghị | Lỗi cần tránh |
| :--- | :--- | :--- | :--- |
| **So sánh** | `Column Chart` / `Bar Chart` | `Column` cho ít nhóm, nhãn ngắn; `Bar` cho nhiều nhóm, nhãn dài, sắp xếp giảm dần | Cắt trục giá trị khác `0`; dùng `Line Chart` nối danh mục rời rạc |
| **Xu hướng** | `Line Chart` | Chuỗi thời gian liên tục (giờ, ngày, tuần, tháng), khuyến nghị 3–4 đường | Quá nhiều đường chồng chéo; bỏ sót đơn vị thời gian |
| **Cơ cấu (1 thời điểm)** | `Pie / Donut Chart` | Các phần thuộc cùng một tổng thể `100%`, khuyến nghị 2–5 lát cắt | Hiệu ứng 3D; quá nhiều lát cắt nhỏ chưa gộp nhóm "Khác" |
| **Cơ cấu (nhiều kỳ/nhóm)** | `Stacked Bar 100%` | So sánh tỷ trọng cơ cấu thay đổi giữa nhiều nhóm hoặc nhiều kỳ liên tiếp | Vẽ hàng loạt biểu đồ tròn cạnh nhau gây khó đối chiếu |

</div>

*Ví dụ tự vận dụng nhanh:* Nếu phòng Kinh doanh cần theo dõi sự thay đổi tỷ trọng doanh thu của 4 kênh bán (Shopee Live, Shopee Ads, Tìm kiếm tự nhiên, Affiliate) qua 4 chiến dịch ngày đôi 9.9, 10.10, 11.11 và 12.12, hãy chọn **Stacked Bar 100%** (mỗi thanh là một chiến dịch chuẩn hóa 100%) thay vì vẽ 4 biểu đồ tròn riêng lẻ.

## 7. Tài liệu tham khảo

1. Knaflic, C. N. (2015). *Storytelling with Data: A Data Visualization Guide for Business Professionals*. John Wiley & Sons.
2. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten* (2nd ed.). Analytics Press.
3. Tufte, E. R. (2001). *The Visual Display of Quantitative Information* (2nd ed.). Graphics Press.
4. Wexler, S., Shaffer, J., & Cotgreave, A. (2017). *The Big Book of Dashboards*. Wiley.
