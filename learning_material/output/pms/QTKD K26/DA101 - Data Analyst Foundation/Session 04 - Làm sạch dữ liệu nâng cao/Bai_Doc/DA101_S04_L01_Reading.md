# Lesson 1: Xử lý các lỗi dữ liệu liên quan đến ngày tháng

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Nhận diện chính xác các lỗi ngày tháng phổ biến trong bảng tính như lẫn lộn chuẩn `MM/DD/YYYY` với `DD/MM/YYYY`, ngày tháng bị lưu dạng văn bản (Text) và xung đột thiết lập vùng miền (Locale) trên Google Sheets.
- Chuẩn hóa toàn bộ cột ngày tháng về cùng một định dạng thống nhất để phục vụ tính toán thời gian và gom nhóm báo cáo.
- Sử dụng thành thạo bộ hàm `DAY`, `MONTH`, `YEAR` để tách thành phần thời gian phục vụ phân tích theo mùa vụ và tháng.
- Vận dụng hàm <dfn title="Hàm chuyển đổi chuỗi văn bản ngày tháng thành số sê-ri ngày hợp lệ trong Google Sheets.">`DATEVALUE`</dfn> và hàm `DATE` để chuyển đổi chuỗi văn bản ngày tháng bị lỗi sang kiểu Ngày (Date) chuẩn xác.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Thời gian là dòng chảy của mọi hoạt động kinh doanh, nhưng định dạng ngày tháng lại là 'thách thức lớn' hàng đầu của người làm dữ liệu khi tiếp nhận dữ liệu từ nhiều nguồn. Bước sang Session 4, bạn sẽ được học cách chuẩn hóa định dạng thời gian và trích xuất các mốc chu kỳ chuẩn xác bằng bộ hàm ngày tháng chuyên nghiệp.
  </p>
</div>

## 2. Biti's Hunter và sự cố lệch tháng bán hàng trong chiến dịch Back to School 2024

Giai đoạn 2024–2025, thương hiệu giày thể thao Việt Nam Biti's Hunter vận hành song song hệ thống cửa hàng tiếp thị toàn quốc, website Bitis.com.vn và các gian hàng chính hãng trên sàn thương mại điện tử. Khi chuẩn bị báo cáo tổng kết chiến dịch "Back to School" (tháng 8–9/2024) và mùa mua sắm cuối năm cho dòng giày Biti's Hunter Street và Biti's Hunter X, nhóm phân tích kinh doanh tiến hành gộp hơn 36.000 dòng đơn hàng từ ba hệ thống: máy POS cửa hàng, sàn Shopee và cổng quản trị website.

Ngay khi tạo bảng tổng hợp doanh số theo từng tháng, trưởng nhóm phát hiện kết quả hoàn toàn sai lệch: doanh thu tháng 8 và tháng 9 bất ngờ thấp bất thường, trong khi lại xuất hiện doanh số vào các tháng 1, 2 và 3 dù tệp chỉ trích xuất dữ liệu Quý 3/2024. Kiểm tra kỹ cột `Ngay_Ban`, nhóm nhận thấy dữ liệu từ sàn xuất theo định dạng Mỹ `08/09/2024` (ngày 9 tháng 8) nhưng Google Sheets lại đọc thành ngày 8 tháng 9, còn dữ liệu từ phần mềm POS cũ xuất ra dạng chuỗi `"25-08-2024"` căn lề trái nên hoàn toàn không thể cộng trừ số ngày giao hàng hay tách tháng tự động.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Cơ chế lưu trữ ngày tháng và bộ hàm xử lý ngày trên Google Sheets

Dữ liệu thời gian là xương sống của mọi phân tích xu hướng, mùa vụ và tốc độ giao hàng. Khi cột ngày tháng chứa hỗn hợp nhiều định dạng và chuỗi văn bản, chuyên viên phân tích đối mặt với áp lực xử lý lớn: bộ lọc thời gian không gom được theo tháng, công thức tính thời gian giao hàng (`Ngay_Giao - Ngay_Dat`) trả về hàng loạt mã lỗi `#VALUE!`, và việc sửa tay từng ô ngày bị đảo ngược tháng – ngày trên hàng chục nghìn dòng là bất khả thi.

Rủi ro kinh doanh từ lỗi ngày tháng càng nguy hiểm hơn vì nhiều trường hợp **lỗi diễn ra âm thầm mà không báo lỗi công thức**. Ví dụ, ngày `04/09/2024` (ngày 4 tháng 9) nếu bị đảo thành ngày 9 tháng 4 sẽ vẫn được Google Sheets hiểu là một ngày hợp lệ, dẫn đến báo cáo doanh thu theo quý, hiệu quả chiến dịch quảng cáo theo tuần và thời hạn bảo hành sản phẩm đều sai lệch hoàn toàn mà người xem báo cáo rất khó phát hiện bằng mắt thường.

### 3.1. Hiểu bản chất kiểu Ngày (Date) và thiết lập Locale trong Google Sheets

Trong Google Sheets, một giá trị **Ngày hợp lệ (Valid Date)** thực chất được lưu trữ ngầm dưới dạng một **số nguyên liên tục (Date Serial Number)** tính từ mốc gốc `30/12/1899` (giá trị `0`). Ví dụ, ngày `01/01/2025` mang số thứ tự là `45658`. Chính nhờ bản chất là số nên Google Sheets mới có thể căn lề phải, sắp xếp đúng thứ tự thời gian và thực hiện phép trừ hai ngày để tính số ngày giao hàng. Ngược lại, nếu ngày hiển thị ở lề trái, đó chỉ là chuỗi văn bản (Text) mang hình dáng giống ngày.

Nguyên nhân sâu xa gây đảo ngược ngày – tháng nằm ở thiết lập **Locale (Vùng miền)** tại `File → Settings → Locale`:
- Nếu trang tính để Locale là **United States (Mỹ)**, Google Sheets mặc định đọc định dạng `MM/DD/YYYY` (Tháng trước, Ngày sau). Khi bạn nhập `25/08/2024`, vì không có tháng 25 nên máy không hiểu và biến ô đó thành văn bản căn trái; còn khi nhập `08/09/2024`, máy tự hiểu là ngày 9 tháng 8.
- Nếu trang tính để Locale là **Vietnam (Việt Nam)** hoặc **United Kingdom (Anh)**, Google Sheets mặc định đọc `DD/MM/YYYY` (Ngày trước, Tháng sau).

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #2563EB; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">3 Nhóm Lỗi Ngày Tháng Phổ Biến &amp; Cơ Chế Nhận Diện Nhanh</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px;">
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
        1. ĐẢO NGƯỢC MM/DD &amp; DD/MM
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Lệch Locale hệ thống</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Dấu hiệu:</strong> Ngày từ 1 đến 12 bị đổi sang tháng khác; ngày từ 13 đến 31 bị đẩy sang căn trái.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Xử lý:</strong> Cài đúng Locale trước khi dán dữ liệu hoặc tách chuỗi dựng lại bằng <code>DATE</code>.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 7 4 4 20 4 20 7"></polyline><line x1="9" y1="20" x2="15" y2="20"></line><line x1="12" y1="4" x2="12" y2="20"></line></svg>
        2. NGÀY LƯU DẠNG VĂN BẢN
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Text Date String</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Dấu hiệu:</strong> Ô căn trái, hàm <code>=ISDATE(A2)</code> trả về <code>FALSE</code> (ví dụ <code>"25.08.2024"</code>, <code>"20240825"</code>).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Xử lý:</strong> Dùng <code>DATEVALUE</code> (chuỗi hợp lệ Locale) hoặc <code>DATE(năm, tháng, ngày)</code>.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
        3. LẪN NGÀY &amp; GIỜ PHÚT
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Timestamp dư phần thập phân</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Dấu hiệu:</strong> Ô chứa cả giờ phút <code>2024-08-25 14:32:10</code> khiến <code>COUNTIF</code> theo ngày không khớp.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Xử lý:</strong> Dùng <code>=INT(A2)</code> hoặc <code>=DATE(YEAR(A2), MONTH(A2), DAY(A2))</code> để bỏ phần giờ.</p>
    </div>
  </div>
</div>

### 3.2. Hệ thống hàm trích xuất và chuyển đổi ngày tháng trong Google Sheets

<div class="overflow-x-auto">

| Hàm | Cú pháp chuẩn | Ví dụ đầu vào (Ô `A2`) | Công thức áp dụng | Kết quả trả về |
| :--- | :--- | :--- | :--- | :--- |
| **`DAY`** | `=DAY(date)` | `2024-08-25` | `=DAY(A2)` | `25` (số nguyên ngày trong tháng) |
| **`MONTH`** | `=MONTH(date)` | `2024-08-25` | `=MONTH(A2)` | `8` (số nguyên tháng từ 1 đến 12) |
| **`YEAR`** | `=YEAR(date)` | `2024-08-25` | `=YEAR(A2)` | `2024` (số nguyên năm 4 chữ số) |
| **`DATEVALUE`** | `=DATEVALUE(date_string)` | `"2024-08-25"` (dạng Text) | `=DATEVALUE(A2)` | `45529` (định dạng Date → `2024-08-25`) |
| **`DATE` (chuẩn `DD-MM-YYYY`)** | `=DATE(year, month, day)` | `"25-08-2024"` (dạng Text) | `=DATE(RIGHT(A2,4), MID(A2,4,2), LEFT(A2,2))` | `2024-08-25` (chuẩn Date không phụ thuộc Locale) |
| **`DATE` (chuẩn `MM-DD-YYYY`)** | `=DATE(year, month, day)` | `"02-21-2025"` (dạng Text) | `=DATE(RIGHT(A2,4), LEFT(A2,2), MID(A2,4,2))` | `2025-02-21` (hoán đổi vị trí tháng và ngày) |

</div>

**Kỹ thuật nhận diện đúng định dạng ngày trước khi viết công thức:** Không bao giờ mặc định mọi chuỗi có dấu gạch ngang `-` đều là `DD-MM-YYYY` (nhiều hệ thống xuất Mỹ vẫn dùng dấu gạch ngang cho `MM-DD-YYYY`, ví dụ `"02-21-2025"`). Nếu áp nhầm công thức `DD-MM-YYYY` cho `"02-21-2025"`, hàm `DATE(2025, 21, 2)` sẽ **tự động cộng dồn tháng 21 sang tháng 9/2026 mà không hề báo lỗi**. Do đó, luôn kiểm tra 3 bước: (1) quan sát ký tự phân cách (`-`, `/`, `.`) để tách nhóm nguồn; (2) tìm các giá trị có thành phần `> 12` (ví dụ `21` nằm ở giữa → chắc chắn là `MM-DD-YYYY`); và (3) đối chiếu `=MIN()` / `=MAX()` sau chuyển đổi với khung thời gian trích xuất thực tế.

**Ưu điểm vượt trội của chuẩn ISO `YYYY-MM-DD`:** Mọi hệ thống bảng tính quốc tế dù đặt Locale Mỹ hay Việt Nam đều đọc chính xác 100% định dạng `YYYY-MM-DD` (ví dụ `2024-08-25`) mà không bao giờ xảy ra nhầm lẫn giữa ngày và tháng. Sau khi chuẩn hóa bằng `DATEVALUE` hoặc `DATE`, bạn nên định dạng hiển thị cột ngày theo `YYYY-MM-DD` hoặc `DD/MM/YYYY` qua menu `Format → Number → Custom date and time`.

### 3.3. Quy trình chung chuẩn hóa dữ liệu ngày tháng (Standard General Workflow)

Khi tiếp nhận cột ngày tháng từ nhiều nguồn dữ liệu khác nhau, chuyên viên áp dụng quy trình 4 bước tiêu chuẩn độc lập với từng hệ thống nguồn:

```mermaid
flowchart LR
    A["1. Kiểm tra Locale & Chạy =ISDATE(A2)"] --> B["2. Tách nhóm Text Date và Timestamp"]
    B --> C["3. Chuyển đổi về chuẩn Date bằng DATEVALUE / DATE"]
    C --> D["4. Dán giá trị (Paste values), Định dạng YYYY-MM-DD & Trích DAY/MONTH/YEAR"]
```

1. **Bước 1 – Chẩn đoán kiểu dữ liệu ngày:** Kiểm tra `File → Settings → Locale` của trang tính và tạo cột kiểm tra `=ISDATE(A2)` kết hợp `=ISTEXT(A2)` để xác định chính xác dòng nào đang là văn bản và dòng nào đã là ngày chuẩn.
2. **Bước 2 – Xác minh quy ước gốc của từng nguồn:** Đối chiếu vài ngày có số lớn hơn 12 (như `25/08/2024` hay `08/25/2024`) để biết chắc nguồn dữ liệu gốc ghi ngày trước hay tháng trước, tuyệt đối không phỏng đoán.
3. **Bước 3 – Chuyển đổi về kiểu Date chuẩn:** Dùng `=DATEVALUE(A2)` cho chuỗi ngày đúng chuẩn Locale hoặc chuẩn ISO; dùng `=DATE(năm, tháng, ngày)` kết hợp tách chuỗi đối với chuỗi ngày mang dấu chấm (`25.08.2024`), không dấu (`20240825`) hoặc bị đảo `DD-MM-YYYY` trên Locale Mỹ. Nếu cột chứa Timestamp có giờ phút, bọc thêm `=INT(A2)` để đưa về 00:00:00.
4. **Bước 4 – Khóa giá trị, định dạng hiển thị và trích xuất chiều thời gian:** Sao chép và dán giá trị (`Paste values only`), áp dụng định dạng thống nhất `YYYY-MM-DD`, sau đó tạo các cột phụ `Nam = YEAR(...)`, `Thang = MONTH(...)`, `Ngay = DAY(...)` để sẵn sàng đưa vào báo cáo tổng hợp.

## 4. Chuẩn hóa cột ngày bán hàng và khôi phục báo cáo Back to School tại Biti's Hunter

Áp dụng quy trình 4 bước cho 36.000 dòng đơn hàng Quý 3/2024 của Biti's Hunter, đội ngũ phân tích xử lý triệt để cả hai nguồn lỗi từ POS cửa hàng và sàn Shopee:

1. **Xử lý tách nguồn trước khi gộp:** Thay vì dán thẳng tệp sàn Shopee (xuất định dạng Mỹ `MM/DD/YYYY`) vào trang tính Locale Việt Nam, nhóm tạo trang tính trung gian cài đặt đúng Locale nguồn để Google Sheets đọc chuẩn xác ngày 9 tháng 8 (`08/09/2024` theo Mỹ), sau đó định dạng sang chuẩn ISO `YYYY-MM-DD` (`2024-08-09`) trước khi đưa vào bảng hợp nhất.
2. **Chuyển đổi dữ liệu chuỗi từ phần mềm POS cũ:** Với 11.400 dòng POS xuất ra dạng văn bản `"25-08-2024"` và `"25.08.2024 18:45"`, nhóm áp dụng công thức trích xuất trực tiếp bằng hàm `DATE`:
   - Đối với chuỗi 10 ký tự `"25-08-2024"` ở ô `B2`: `=DATE(RIGHT(B2, 4), MID(B2, 4, 2), LEFT(B2, 2))` → trả về ngày chuẩn `2024-08-25`.
   - Đối với chuỗi chuẩn ISO dạng văn bản `"2024-08-25"` từ cổng website: `=DATEVALUE(B2)` → trả về số thứ tự ngày hợp lệ `45529`, sau đó định dạng `YYYY-MM-DD`.
3. **Kiểm chứng và trích xuất chiều phân tích:** Chạy lại `=ISDATE(C2)` trên toàn bộ cột `Ngay_Ban_Chuan` xác nhận 100% đạt `TRUE`, đồng thời kiểm tra `=MIN(C2:C36001)` = `2024-07-01` và `=MAX(C2:C36001)` = `2024-09-30` (không còn bất kỳ bản ghi nào bị nhảy sang tháng 1, 2, 3). Từ cột ngày sạch, nhóm tạo thêm cột `Thang = MONTH(C2)` và `Thoi_Gian_Giao = Ngay_Giao_Chuan - Ngay_Ban_Chuan`. Báo cáo khôi phục cho thấy chiến dịch "Back to School" thực tế đạt đỉnh doanh số vào tuần cuối tháng 8 và hai tuần đầu tháng 9 với mức tăng trưởng 38% so với tháng 7, giúp ban kinh doanh Biti's Hunter chốt chính xác kế hoạch nhập nguyên liệu đế giày cho mùa cuối năm.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xử lý cột ngày tháng trên Google Sheets, người làm dữ liệu rất dễ mắc phải những lỗi nghiêm trọng sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Sai lầm phổ biến nhất là nghĩ rằng chỉ cần bôi đen cột văn bản <code>"25-08-2024"</code> rồi bấm <code>Format → Number → Date</code> là ô sẽ biến thành kiểu Ngày. Thực tế, định dạng hiển thị không hề chuyển đổi được dữ liệu đang là văn bản sai chuẩn Locale. Sai lầm thứ hai là đổi Locale trang tính sau khi ngày tháng đã bị Google Sheets hiểu nhầm (ví dụ ngày <code>04/09</code> đã bị lưu ngầm là ngày 9 tháng 4); lúc này đổi Locale chỉ đổi cách hiển thị chứ không tự sửa lại ngày đúng.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để loại bỏ triệt để rủi ro lệch ngày tháng khi hợp nhất dữ liệu đa nguồn, chuyên viên nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn kiểm tra bằng bộ đôi hàm <code>=ISDATE()</code> và <code>=MIN() / =MAX()</code> ngay sau khi chuyển đổi để chắc chắn toàn bộ dữ liệu nằm đúng trong khung thời gian trích xuất. Ưu tiên sử dụng hàm <code>DATE(year, month, day)</code> khi chuyển đổi chuỗi văn bản vì hàm này hoàn toàn độc lập với thiết lập Locale của máy tính, và thiết lập quy chuẩn lưu trữ ngày thống nhất theo chuẩn quốc tế <code>YYYY-MM-DD</code> trong mọi tệp trao đổi nội bộ.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bản chất Ngày &amp; Locale</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Ngày hợp lệ là số nguyên liên tục căn phải; luôn kiểm tra Locale và dùng chuẩn ISO <code>YYYY-MM-DD</code> để tránh đảo ngược ngày – tháng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Chuyển đổi bằng DATEVALUE &amp; DATE</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Dùng <code>DATEVALUE</code> cho chuỗi ngày hợp lệ theo Locale và <code>DATE(year, month, day)</code> để tái tạo ngày chuẩn không phụ thuộc vùng miền.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Trích xuất DAY, MONTH, YEAR</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tách chính xác ngày, tháng, năm thành các cột riêng giúp gom nhóm báo cáo mùa vụ và tính toán chỉ số thời gian chính xác.</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Google Docs Editors Help. (2024). *Google Sheets function list — Date functions (DATE, DATEVALUE, DAY, MONTH, YEAR)*. Google LLC.
2. International Organization for Standardization. (2019). *ISO 8601-1:2019 Date and time — Representations for information interchange*. ISO.
3. Broman, K. W., & Woo, K. H. (2018). Data organization in spreadsheets. *The American Statistician*, 72(1), 2–10.
4. Alexander, M., Kusleika, R., & Walkenbach, J. (2022). *Excel Formulas and Functions* (7th ed.). John Wiley & Sons.
