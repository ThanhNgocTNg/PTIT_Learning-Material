# Lesson 2: Tạo biểu đồ trong Google Sheet

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:

- Phân biệt và thao tác đúng hai thẻ cấu hình trong <dfn title="Trình chỉnh sửa biểu đồ - bảng điều khiển cấu hình và tùy biến trực quan hóa trên Google Sheets.">**Chart Editor**</dfn> trên Google Sheets gồm **Setup** và **Customize**.
- Xác định chính xác vùng dữ liệu (`Data range`), loại biểu đồ (`Chart type`), trục hoành (`X-axis`) và chuỗi giá trị (`Series`).
- Tùy chỉnh được tiêu đề hành động, bảng màu có điểm nhấn, chú giải (`Legend`), nhãn dữ liệu (`Data labels`) và tạo được **Combo Chart** có trục phụ (`Right axis`).
- Dựng biểu đồ từ <dfn title="Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích.">**Pivot Table**</dfn>, kiểm tra phạm vi dữ liệu, loại bỏ dòng `Grand Total` đúng phương án, tùy chỉnh hiển thị, kiểm thử khả năng tự cập nhật qua `Slicer` và đối chiếu khớp số liệu với Pivot Table gốc.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Hiểu nguyên tắc chọn biểu đồ ở bài trước là nền móng, còn việc tự tay nhào nặn một biểu đồ sắc nét, chuẩn mực thẩm mỹ và có tiêu đề hành động là kỹ năng nghề nghiệp thực tế. Bài học này sẽ hướng dẫn bạn từng bước làm chủ bảng điều khiển Chart Editor trên Google Sheets để biến dữ liệu thô thành những tác phẩm trực quan giàu sức thuyết phục.
  </p>
</div>

## 2. Sunhouse Mall và quy trình dựng biểu đồ báo cáo hiệu suất trực tiếp trên Google Sheets

Sau khi thống nhất khung chọn biểu đồ, đội ngũ vận hành gian hàng **Sunhouse Mall** trên Shopee Việt Nam triển khai báo cáo tuần Quý 4 năm 2025 trên tệp Google Sheets dùng chung. Dữ liệu đơn hàng đã được làm sạch ở tab `02_Clean_Data` và tổng hợp bằng Pivot Table ở tab `03_Analysis_Pivot` cho 6 tuần liên tiếp.

Tuy nhiên, khi nhân sự mới chèn biểu đồ mặc định từ Pivot Table, ba sự cố kỹ thuật lập tức xuất hiện: bôi đen nhầm dòng `Grand Total` tạo ra một cột tổng cao vọt nén bẹp toàn bộ các tuần thành phần; tiêu đề mặc định khô cứng kèm bảng màu cầu vồng khó đọc; và khi ghép Doanh thu (triệu đồng) cùng Tỷ suất lợi nhuận (%) lên chung một trục tung, đường tỷ suất lợi nhuận bị ép sát đáy. Sunhouse Mall cần chuẩn hóa quy trình dựng biểu đồ sạch bằng **Chart Editor**.

## 3. Làm chủ Chart Editor và quy trình tạo biểu đồ chuẩn trên Google Sheets

Khi chuyên viên dừng ở bước *Insert → Chart* và giữ nguyên biểu đồ mặc định, áp lực chỉnh sửa lặp lại nảy sinh mỗi kỳ báo cáo. Chữ trên trục hoành bị nghiêng hoặc cắt cụt, nhãn số chồng chéo, đường lưới đậm che mờ xu hướng khiến người làm báo cáo phải sao chép sang công cụ khác vẽ lại thủ công, làm đứt mạch liên kết động với dữ liệu nguồn.

Về hậu quả kinh doanh, biểu đồ chưa tinh chỉnh dễ che giấu rủi ro cốt lõi. Nếu cột `Grand Total` lọt vào biểu đồ so sánh hoặc đường tỷ suất lợi nhuận bị ép sát trục 0 do thiếu trục phụ, ban giám đốc có thể chỉ thấy doanh thu tăng trưởng mạnh mà bỏ sót tín hiệu biên lợi nhuận đang thu hẹp nhanh trong các tuần khuyến mãi sâu.

### 3.1. Phân vai hai thẻ Setup và Customize trong Chart Editor

Trên Google Sheets, mọi thao tác cấu hình biểu đồ tập trung trong bảng điều khiển `Chart Editor` chia làm hai thẻ tách biệt về chức năng (Google Workspace Learning Center, 2025):

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #059669; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">Phân vai Hai Thẻ Thiết lập trong Chart Editor của Google Sheets</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"></rect><line x1="3" y1="9" x2="21" y2="9"></line><line x1="9" y1="21" x2="9" y2="9"></line></svg>
        1. THẺ SETUP (CẤU TRÚC)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Dữ liệu đúng & Loại đúng</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Chọn `Chart type`, `Data range`, `X-axis` và các chuỗi `Series`.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác nghiệp:</strong> Kiểm soát `Use row as headers` và loại bỏ dòng tổng cộng.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19l7-7 3 3-7 7-3-3z"></path><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"></path></svg>
        2. THẺ CUSTOMIZE (HIỂN THỊ)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Thẩm mỹ sạch & Nhấn thông điệp</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Chỉnh tiêu đề, màu sắc, `Data labels`, `Legend`, trục số và lưới.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác nghiệp:</strong> Đặt Action Title, bật `Right axis` cho Combo Chart, giảm mờ lưới.</p>
    </div>
  </div>
</div>

**Liên kết lỗi thường gặp trong tình huống Sunhouse Mall với vị trí xử lý trong `Chart Editor`:**

<div class="overflow-x-auto">

| Vấn đề gặp phải | Nguyên nhân gốc | Vị trí xử lý trong `Chart Editor` |
| :--- | :--- | :--- |
| Xuất hiện cột `Grand Total` nén bẹp các tuần thành phần | Chọn vùng dữ liệu bao gồm cả dòng tổng cộng | **Thẻ `Setup`** → chỉnh `Data range` (hoặc bỏ `Show totals` ở Pivot riêng) |
| Tiêu đề mặc định khô cứng, bảng màu cầu vồng, chú giải thừa | Giữ nguyên định dạng hiển thị mặc định của Google Sheets | **Thẻ `Customize`** → `Chart & axis titles`, `Series`, `Legend` |
| Đường tỷ suất lợi nhuận (%) bị ép sát đáy khi ghép cùng Doanh thu (triệu đồng) | Hai chỉ tiêu khác đơn vị đo nhưng đang dùng chung một trục tung trái | **Thẻ `Customize`** → `Series` → chọn chuỗi tỷ lệ (%) → `Axis: Right axis` |

</div>

### 3.2. Năm nhóm tùy chỉnh trọng yếu trong Customize

Áp dụng nguyên tắc trực quan hóa sạch của Knaflic (2015), Few (2012) và Kirk (2019) trên giao diện Google Sheets (Google Workspace Learning Center, 2025):

<div class="overflow-x-auto">

| Nhóm trong Customize | Thiết lập khuyến nghị chuẩn | Tác động trực quan |
| :--- | :--- | :--- |
| **Chart & axis titles** | Viết `Chart title` là câu Action Title in đậm; thêm `Subtitle` ghi đơn vị và kỳ; đặt rõ tiêu đề trục trái và trục phải khi dùng Combo Chart | Người xem nắm ngay thông điệp, ngữ cảnh và không nhầm lẫn đơn vị đo |
| **Series** | Phối màu xám nền (`#CBD5E1`) kết hợp 1 màu nhấn; để **đổi màu riêng cho từng cột** (như nhấn cam Tuần 45–46), chọn chuỗi → `Format data point → Add` (hoặc nhấp đúp trực tiếp vào cột đó); bật `Data labels`; gán `Right axis` cho chuỗi tỷ lệ trong Combo Chart | Tạo điểm nhấn tức thì vào đúng nhóm dữ liệu trọng tâm và tách riêng hai thang đo |
| **Legend** | Đặt `Position: Top` hoặc chọn `None` khi chỉ có 1 chuỗi dữ liệu | Mở rộng diện tích vẽ cột/đường |
| **Vertical / Horizontal axis** | Phân biệt **Trục giá trị (Value axis)** và **Trục danh mục (Category axis)**: đặt `Min = 0` cho trục giá trị biểu diễn số tuyệt đối (Vertical với Column/Combo Chart, Horizontal với Bar Chart); định dạng số gọn (triệu, tỷ, `%`) | Bảo toàn tỷ lệ trung thực trên trục số, tránh nhầm trục danh mục và tránh chữ nghiêng |
| **Gridlines and ticks** | Lựa chọn đường lưới theo **trục giá trị** của từng loại biểu đồ: giữ lưới ngang mờ (`#E2E8F0`) và tắt lưới dọc cho Column/Line/Combo Chart; ngược lại giữ lưới dọc mờ và tắt lưới ngang cho Bar Chart (hoặc tắt lưới khi đã có `Data labels` rõ ràng) | Loại bỏ nhiễu thị giác, giữ nền biểu đồ thoáng phù hợp từng dạng biểu đồ |

</div>

### 3.3. Quy trình chung tạo biểu đồ sạch từ Pivot Table (Standard General Workflow)

```mermaid
flowchart LR
    A["1. Xử lý Grand Total theo 1 trong 2 phương án"] --> B["2. Chèn biểu đồ & Cấu hình Setup"]
    B --> C["3. Tinh chỉnh Customize, Right axis & Kiểm tra 2 trục"]
    C --> D["4. Chuyển sang tab Dashboard"]
    D --> E["5. Kiểm thử Slicer & Đối chiếu Pivot"]
```

1. **Xử lý dòng `Grand Total` theo đúng tiêu chí lựa chọn:**
   - *Phương án 1 (Chỉnh `Data range` trong `Chart Editor → Setup` — dùng khi Pivot Table phục vụ nhiều báo cáo hoặc đang có công thức khác tham chiếu dòng tổng):* Giữ nguyên bảng Pivot, chỉ bôi đen `Data range` từ dòng tiêu đề đến dòng dữ liệu cuối cùng, dừng lại ngay trước dòng `Grand Total` (ví dụ `A1:C7` thay vì `A1:C8`).
   - *Phương án 2 (Bỏ tích `Show totals` trong `Pivot Table Editor` — chỉ dùng khi Pivot Table lập riêng để nuôi biểu đồ):* Trước khi bỏ tích, kiểm tra xem trên tab Dashboard hoặc các công thức `SUM`/`GETPIVOTDATA` có ô nào đang tham chiếu dòng tổng của Pivot này không; nếu không, bỏ tích `Show totals` để loại dòng tổng ngay từ gốc.
2. **Thiết lập thẻ `Setup`:** Chọn **Insert → Chart**, chọn `Chart type` phù hợp (Bar, Column, Line, Donut hoặc **Combo chart**), kiểm tra lại `Data range`, `Use row as headers`, `X-axis` và các chuỗi `Series`.
3. **Hoàn thiện thẻ `Customize` và kiểm tra hai trục của Combo Chart:** Cập nhật `Action Title`, phối màu có chủ đích (dùng `Format data point` để tô màu nhấn cho cột trọng tâm), bật `Data labels`. Nếu là **Combo Chart** ghép hai đơn vị khác nhau, vào **Customize → Series → chọn chuỗi tỷ lệ (%) → Axis: Right axis**, sau đó **bắt buộc kiểm tra 3 điểm trên cả hai trục**: (a) trục trái (`Left axis`) hiển thị Doanh thu kèm tiêu đề, đơn vị `triệu đồng` và `Min = 0`; (b) trục phải (`Right axis`) hiển thị Tỷ suất lợi nhuận kèm tiêu đề, đơn vị `%` và khoảng giá trị hợp lý (ví dụ `0%–25%`); (c) màu đường biểu diễn khớp rõ với chú giải/nhãn trục phải để người xem không hiểu nhầm hai chuỗi dùng chung một thang đo.
4. **Chuyển lên tab báo cáo:** Di chuyển biểu đồ sang tab `04_Dashboard_Report` để tách biệt tầng tính toán với tầng trình bày.
5. **Kiểm thử động trước bàn giao:** Bấm thử từng giá trị trên **Slicer** để xác nhận biểu đồ tự cập nhật chính xác, đồng thời đối chiếu nhãn số liệu, đơn vị và vùng chọn với Pivot Table gốc.

## 4. Triển khai biểu đồ kết hợp hiệu suất 6 tuần tại Sunhouse Mall

Trên tab `03_Analysis_Pivot` của **Sunhouse Mall (Shopee Việt Nam)**, bảng tổng hợp Quý 4 năm 2025 theo dõi song song Doanh thu thuần và Tỷ suất lợi nhuận ròng từ Tuần 41 đến Tuần 46:

<div class="overflow-x-auto">

| Tuần báo cáo | Doanh thu thuần (triệu đồng) | Tỷ suất lợi nhuận ròng (%) | Hoạt động chính |
| :--- | :---: | :---: | :--- |
| **Tuần 41** | 1.150 | 18,5% | Vận hành thường ngày |
| **Tuần 42** | 1.240 | 18,2% | Chuẩn bị ngày đôi 10.10 |
| **Tuần 43** | 1.580 | 16,8% | Đợt sale giữa tháng |
| **Tuần 44** | 1.490 | 17,4% | Giai đoạn ổn định |
| **Tuần 45** | 2.350 | 14,1% | Siêu sale 11.11 (chiết khấu sâu) |
| **Tuần 46** | 1.980 | 12,8% | Kéo dài mã giảm giá sau 11.11 |
| **Tổng doanh thu 6 tuần / Trung bình cộng tỷ suất lợi nhuận tuần** | **9.790** | **16,3%** | *(Không chọn dòng này khi vẽ)* |

</div>

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Con số `16,3%` ở dòng cuối là **trung bình cộng đơn giản của 6 tỷ suất tuần** (`97,8% / 6`), **không phải** tỷ suất lợi nhuận chung của toàn giai đoạn 6 tuần (tỷ suất lợi nhuận ròng gia quyền theo doanh thu của cả 6 tuần là `1.546,75 / 9.790 ≈ 15,8%` do các tuần khuyến mãi sâu có doanh thu lớn hơn). Lưu ý: **Combo Chart sử dụng tỷ suất lợi nhuận từng tuần** để theo dõi xu hướng biến động theo thời gian; khi đánh giá hiệu quả sinh lời chung của cả 6 tuần bắt buộc dùng tỷ suất gia quyền (`≈ 15,8%`).*

Chuyên viên Sunhouse Mall áp dụng **Phương án 1**: khoanh vùng chính xác `Data range` là `A1:C7` (từ dòng tiêu đề đến hết `Tuần 46`, loại bỏ dòng 8 tổng cuối), chọn **Combo chart** trong `Setup`, sau đó vào `Customize → Series` chọn chuỗi `Tỷ suất lợi nhuận ròng` và chuyển `Axis` sang `Right axis` (trục phải), kiểm tra rõ trục trái (`Doanh thu thuần — triệu đồng`, `Min = 0`) và trục phải (`Tỷ suất lợi nhuận ròng — %`, `0%–25%`). Bằng tính năng `Format data point`, các cột Tuần 41–44 giữ màu xám nhạt (`#CBD5E1`), hai cột Tuần 45–46 tô màu cam nhấn (`#EA580C`), đường tỷ suất lợi nhuận giữ màu xanh đậm (`#1D4ED8`) kèm `Data labels`:

<div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-radius: 16px; padding: 18px 20px; margin: 18px 0;">
  <div style="font-size: 14px; font-weight: 800; color: #0F172A; margin-bottom: 10px;">Mô phỏng Cấu hình Chart Editor &amp; Bố cục Combo Chart Hoàn chỉnh (Sunhouse Mall)</div>
  <div style="display: grid; grid-template-columns: 1fr 1.35fr; gap: 14px; align-items: stretch;">
    <div style="background: #ffffff; border: 1px solid #E2E8F0; border-radius: 12px; padding: 12px; font-size: 12.5px; color: #334155; line-height: 1.6;">
      <strong style="color: #1D4ED8;">Thẻ Setup:</strong><br>
      • Chart type: <code>Combo chart</code><br>
      • Data range: <code>A1:C7</code> <em>(loại dòng 8 Grand Total)</em><br>
      • X-axis: <code>Tuần báo cáo</code><br>
      • Series 1: <code>Doanh thu thuần</code> (Columns)<br>
      • Series 2: <code>Tỷ suất LN ròng</code> (Line)<br>
      <strong style="color: #047857; display: inline-block; margin-top: 6px;">Thẻ Customize:</strong><br>
      • Series 1: Xám nền <code>#CBD5E1</code>; <code>Format data point</code> Tuần 45–46 màu cam <code>#EA580C</code><br>
      • Series 2: Xanh đậm <code>#1D4ED8</code>, <code>Axis: Right axis</code>, bật <code>Data labels</code><br>
      • Trục trái: <code>0 – 2.500 tr đ</code> · Trục phải: <code>0% – 25%</code>
    </div>
    <div style="background: #ffffff; border: 1px solid #E2E8F0; border-radius: 12px; padding: 12px;">
      <div style="font-size: 12.5px; font-weight: 800; color: #0F172A; margin-bottom: 4px;">Doanh thu đạt đỉnh Tuần 45 (2.350 tr đ) nhưng tỷ suất lợi nhuận giảm còn 12,8% ở Tuần 46</div>
      <div style="font-size: 11px; color: #64748B; margin-bottom: 8px;">Trục trái: Doanh thu thuần (triệu đồng, Min = 0) | Trục phải: Tỷ suất LN ròng tuần (%, đường xanh)</div>
      <svg viewBox="0 0 420 170" width="100%" style="display: block; max-height: 170px;">
        <line x1="42" y1="20" x2="42" y2="135" stroke="#94A3B8" stroke-width="1"/>
        <line x1="378" y1="20" x2="378" y2="135" stroke="#1D4ED8" stroke-width="1"/>
        <line x1="42" y1="135" x2="378" y2="135" stroke="#94A3B8" stroke-width="1"/>
        <line x1="42" y1="77" x2="378" y2="77" stroke="#E2E8F0" stroke-dasharray="3,3"/>
        <text x="36" y="138" font-size="9" fill="#64748B" text-anchor="end">0</text>
        <text x="36" y="80" font-size="9" fill="#64748B" text-anchor="end">1.250</text>
        <text x="36" y="24" font-size="9" fill="#64748B" text-anchor="end">2.500</text>
        <text x="384" y="138" font-size="9" fill="#1D4ED8">0%</text>
        <text x="384" y="80" font-size="9" fill="#1D4ED8">12,5%</text>
        <text x="384" y="24" font-size="9" fill="#1D4ED8">25%</text>
        <rect x="58" y="82" width="32" height="53" rx="3" fill="#CBD5E1"/>
        <rect x="112" y="78" width="32" height="57" rx="3" fill="#CBD5E1"/>
        <rect x="166" y="62" width="32" height="73" rx="3" fill="#CBD5E1"/>
        <rect x="220" y="66" width="32" height="69" rx="3" fill="#CBD5E1"/>
        <rect x="274" y="27" width="32" height="108" rx="3" fill="#EA580C"/>
        <rect x="328" y="44" width="32" height="91" rx="3" fill="#EA580C"/>
        <polyline fill="none" stroke="#1D4ED8" stroke-width="2.4" points="74,50 128,51 182,58 236,55 290,70 344,76"/>
        <circle cx="74" cy="50" r="3.5" fill="#1D4ED8"/><text x="74" y="43" font-size="8.5" font-weight="700" fill="#1D4ED8" text-anchor="middle">18,5%</text>
        <circle cx="128" cy="51" r="3.5" fill="#1D4ED8"/><text x="128" y="44" font-size="8.5" font-weight="700" fill="#1D4ED8" text-anchor="middle">18,2%</text>
        <circle cx="182" cy="58" r="3.5" fill="#1D4ED8"/><text x="182" y="51" font-size="8.5" font-weight="700" fill="#1D4ED8" text-anchor="middle">16,8%</text>
        <circle cx="236" cy="55" r="3.5" fill="#1D4ED8"/><text x="236" y="48" font-size="8.5" font-weight="700" fill="#1D4ED8" text-anchor="middle">17,4%</text>
        <circle cx="290" cy="70" r="3.5" fill="#1D4ED8"/><text x="290" y="63" font-size="8.5" font-weight="700" fill="#1D4ED8" text-anchor="middle">14,1%</text>
        <circle cx="344" cy="76" r="3.5" fill="#1D4ED8"/><text x="344" y="69" font-size="8.5" font-weight="700" fill="#1D4ED8" text-anchor="middle">12,8%</text>
        <text x="74" y="150" font-size="9" fill="#334155" text-anchor="middle">T41</text>
        <text x="128" y="150" font-size="9" fill="#334155" text-anchor="middle">T42</text>
        <text x="182" y="150" font-size="9" fill="#334155" text-anchor="middle">T43</text>
        <text x="236" y="150" font-size="9" fill="#334155" text-anchor="middle">T44</text>
        <text x="290" y="150" font-size="9" font-weight="700" fill="#EA580C" text-anchor="middle">T45</text>
        <text x="344" y="150" font-size="9" font-weight="700" fill="#EA580C" text-anchor="middle">T46</text>
      </svg>
    </div>
  </div>
</div>

Sau khi chuyển biểu đồ sang tab `04_Dashboard_Report` và kiểm thử Slicer, ban giám đốc ghi nhận rõ xu hướng đối nghịch: **doanh thu đạt đỉnh Tuần 45 (2.350 triệu đồng) và duy trì mức cao ở Tuần 46 (1.980 triệu đồng), nhưng tỷ suất lợi nhuận ròng tuần lại giảm liên tiếp từ 17,4% (Tuần 44) xuống 14,1% (Tuần 45) và 12,8% (Tuần 46)** — trùng khớp thời điểm triển khai khuyến mãi sâu 11.11 và kéo dài mã giảm giá. Cần phân biệt giữa kết quả quan sát được và nguyên nhân cần kiểm chứng: bảng tổng hợp hiện tại chưa tách chi tiết chi phí khuyến mãi, mức chiết khấu thực tế và cơ cấu nhóm sản phẩm bán ra, nên đây là **tín hiệu cảnh báo định lượng** để đội ngũ phân tích sâu thêm dữ liệu chi phí khuyến mãi và biên lợi nhuận theo SKU trước khi ra quyết định điều chỉnh hạn mức mã giảm giá cho đợt 12.12.

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi dựng biểu đồ từ Pivot Table trên Google Sheets, chuyên viên cần tránh những lỗi sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Bôi đen nhầm dòng `Grand Total` làm xuất hiện cột tổng vượt trội nén thấp các nhóm thành phần hoặc chiếm 50% biểu đồ tròn; vẽ Combo Chart ghép hai đơn vị đo khác nhau nhưng quên bật `Right axis` khiến đường phần trăm bị ép sát đáy; và giữ nguyên tiêu đề mặc định cùng chú giải thừa khi chỉ có một chuỗi dữ liệu.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để quy trình tạo biểu đồ luôn sạch, tự động cập nhật và dễ bảo trì, người phân tích nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bỏ tích `Show totals` trên bảng Pivot chuyên nuôi biểu đồ hoặc khóa chính xác `Data range` trong `Setup`; chuẩn hóa bảng màu tối giản (xám nền + tối đa 2 màu nhấn) xuyên suốt tab `04_Dashboard_Report`; bật `Data labels` dạng số gọn và thử bấm Slicer để kiểm tra biểu đồ tự cập nhật mượt mà trước khi bàn giao.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #EFF6FF; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"></rect><line x1="3" y1="9" x2="21" y2="9"></line><line x1="9" y1="21" x2="9" y2="9"></line></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Thiết lập Setup chuẩn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chọn đúng `Chart type`, kiểm soát `Data range`, `X-axis`, `Series` và tuyệt đối loại dòng `Grand Total` khỏi vùng chọn.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #FFFBEB; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19l7-7 3 3-7 7-3-3z"></path><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"></path></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tùy chỉnh Customize sạch</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đặt Action Title rõ nét, phối màu có chủ đích, bật `Data labels`, tinh gọn `Legend` và giảm mờ đường lưới thừa.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #ECFDF5; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Combo Chart & Dashboard</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Gán `Right axis` khi ghép hai đơn vị đo khác nhau và tổ chức biểu đồ lên tab báo cáo riêng tách khỏi bảng tính thô.</p>
  </div>
</div>

**Checklist tự kiểm tra biểu đồ trước khi bàn giao:**
- `Data range` chính xác, đã loại hoàn toàn dòng `Grand Total` theo đúng phương án (chỉnh vùng chọn hoặc bỏ `Show totals` ở Pivot riêng).
- `Chart type`, `X-axis` và các chuỗi `Series` khớp đúng câu hỏi phân tích.
- `Action Title`, `Subtitle`, đơn vị đo, chú giải (`Legend`) và `Data labels` rõ ràng, không chồng chéo.
- Đường lưới mờ khớp đúng hướng trục giá trị; màu nhấn tập trung vào đúng nhóm trọng tâm (`Format data point`).
- Với `Combo Chart`, đã gán `Right axis` cho chuỗi thứ hai và kiểm tra đầy đủ tiêu đề, đơn vị đo, khoảng giá trị của cả trục trái và trục phải.
- Đã chuyển biểu đồ sang tab `04_Dashboard_Report`, bấm thử `Slicer` để kiểm tra khả năng tự cập nhật và đối chiếu khớp số liệu với Pivot Table gốc.

## 7. Tài liệu tham khảo

1. Google Workspace Learning Center. (2025). *Add and edit a chart or graph in Google Sheets*. Google Help Documentation.
2. Knaflic, C. N. (2015). *Storytelling with Data: A Data Visualization Guide for Business Professionals*. John Wiley & Sons.
3. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten* (2nd ed.). Analytics Press.
4. Kirk, A. (2019). *Data Visualisation: A Handbook for Data Driven Design* (2nd ed.). SAGE Publications.
