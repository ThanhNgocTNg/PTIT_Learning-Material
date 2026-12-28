# Lesson 2: Các lỗi thường gặp trong tổ chức dữ liệu

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Nhận diện và phân loại bốn nhóm lỗi dữ liệu phổ biến nhất trong bảng tính kinh doanh: dữ liệu thiếu (Missing), dữ liệu trùng lặp (Duplicates), dữ liệu sai kiểu/sai định dạng (Wrong Type/Format) và dữ liệu không nhất quán hoặc không hợp lệ (Inconsistent & Invalid/Outliers).
- Phát hiện chính xác các lỗi hiển thị và lỗi cấu trúc đặc trưng trên Google Sheets như lỗi hiển thị `###`, cờ cảnh báo tam giác đỏ `Invalid`, và sự sai lệch căn lề mặc định (Default Alignment) mà không cần dùng công thức.
- Ứng dụng thanh trạng thái (Status Bar), bộ lọc (Filter) và các tính năng kiểm toán trực quan để lập hồ sơ bệnh án dữ liệu (Data Profiling) trước khi tiến hành làm sạch.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Một bảng tính trông có vẻ ngay ngắn nhưng bên dưới có thể chứa đầy những chiếc bẫy vô hình làm sai lệch hoàn toàn kết quả tính toán. Tiếp nối kiến thức tổ chức bảng phẳng ở bài trước, bài học này giúp bạn trang bị cặp mắt sắc bén để nhận diện toàn bộ các dấu hiệu lỗi trực quan đặc trưng trên Google Sheets trước khi chúng kịp gây hại cho doanh nghiệp.
  </p>
</div>

## 2. Coolmate và những con số chênh lệch khó hiểu trong báo cáo đổi trả Quý 4/2024

Sau khi đã tái cấu trúc được bảng đơn hàng đa kênh về dạng phẳng chuẩn <dfn title="Dữ liệu chuẩn hóa - cấu trúc bảng chuẩn mực: mỗi biến là một cột, mỗi quan sát là một hàng.">Tidy Data</dfn>, đội ngũ dữ liệu của Coolmate bắt đầu chạy tổng hợp số liệu tháng 12/2024 cho hơn 52.000 dòng đơn hàng từ bốn kênh bán. Tuy nhiên, khi đối chiếu kết quả giữa bảng Google Sheets của bộ phận vận hành với báo cáo đối soát doanh thu của phòng kế toán, trưởng nhóm phát hiện ra ba điểm bất thường nghiêm trọng.

Thứ nhất, tổng doanh thu trên bảng vận hành cao hơn số liệu kế toán tới 1,14 tỷ đồng (tương đương chênh lệch gần 4,2%). Thứ hai, khi mở bộ lọc để đếm số đơn theo tỉnh thành giao hàng nhằm tối ưu cước phí đối tác vận chuyển, hệ thống liệt kê tới 114 tên tỉnh thành khác nhau dù Việt Nam chỉ có 63 tỉnh thành. Thứ ba, giá trị đơn hàng trung bình của kênh Website bất ngờ vọt lên mức bất thường do xuất hiện một số bản ghi có số lượng đặt mua bằng `-2` hoặc đơn giá nhập nhầm thêm hai chữ số `0`. Ngoài ra, trên trang tính xuất hiện nhiều ô bị che kín bởi chuỗi ký tự `###` và các góc ô có dấu tam giác đỏ cảnh báo lỗi `Invalid`. Đội ngũ cần lập danh mục nhận diện đầy đủ mọi loại "rác dữ liệu" đang ẩn trong bảng bằng các công cụ trực quan sẵn có.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Hệ thống phân loại các lỗi dữ liệu và dấu hiệu nhận biết trực quan

Khi dữ liệu được thu thập từ nhiều nguồn vận hành khác nhau — vừa xuất tự động từ sàn thương mại điện tử, vừa nhập tay bởi nhân viên chăm sóc khách hàng và kho vận — lỗi dữ liệu là điều không thể tránh khỏi. Trong giai đoạn đầu làm quen với bảng tính, học viên chưa cần đến các công thức toán học phức tạp mà hoàn toàn có thể phát hiện tới 95% lỗi dữ liệu nhờ vào cơ chế hiển thị mặc định và các công cụ giao diện trực quan của Google Sheets.

### 3.1. Bốn nhóm lỗi dữ liệu cốt lõi trong thực tế

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #DC2626; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">4 Nhóm Lỗi Dữ Liệu Phổ Biến Nhất Trong Bảng Tính Kinh Doanh</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #FFF1F2; border: 1.5px solid #FECDD3; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #DC2626; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="9" y1="9" x2="15" y2="15"></line><line x1="15" y1="9" x2="9" y2="15"></line></svg>
        1. DỮ LIỆU THIẾU &amp; TRÙNG LẶP
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #DC2626; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Missing &amp; Duplicates</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Biểu hiện:</strong> Ô trống trơn hoàn toàn, hoặc cùng một đơn hàng xuất hiện lặp lại 2–3 dòng do xuất báo cáo nhiều đợt chồng lấn.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Làm hụt quy mô mẫu phân tích hoặc thổi phồng doanh thu ảo gấp nhiều lần.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 7 4 4 20 4 20 7"></polyline><line x1="9" y1="20" x2="15" y2="20"></line><line x1="12" y1="4" x2="12" y2="20"></line></svg>
        2. SAI KIỂU &amp; SAI ĐỊNH DẠNG
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Wrong Type / Format</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Biểu hiện:</strong> Con số bị lưu dưới dạng chữ (Text), ngày tháng bị lộn ngược định dạng vùng hoặc biến thành chuỗi số nguyên lạ.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Bảng tính không thể tính tổng trên thanh trạng thái (Status Bar), số liệu bị bỏ sót khi tính toán.</p>
    </div>
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
        3. DỮ LIỆU KHÔNG NHẤT QUÁN
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Inconsistent Data</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Biểu hiện:</strong> Cùng một tỉnh thành nhưng ghi nhiều cách ("HN", "Ha Noi", "Hà Nội", "Hà Nội "); hoặc gõ lẫn đơn vị tính.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Phân mảnh dữ liệu, làm sai lệch thứ hạng sản phẩm và thị phần địa lý.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
        4. KHÔNG HỢP LỆ &amp; NGOẠI LAI
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Invalid &amp; Outliers</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Biểu hiện:</strong> Giá trị vi phạm quy tắc nghiệp vụ (Số lượng = -2, Tuổi = 215) hoặc giá trị cực đoan do gõ nhầm chữ số 0.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Kéo lệch nghiêm trọng giá trị trung bình đơn hàng và làm sai quyết định tài chính.</p>
    </div>
  </div>
</div>

### 3.2. Bảng chẩn đoán các lỗi hiển thị và dấu hiệu trực quan đặc trưng trên Google Sheets

Trong Google Sheets, người phân tích dữ liệu chuyên nghiệp nhận diện lỗi chủ yếu thông qua **cặp mắt quan sát hành vi mặc định của phần mềm** và các **công cụ giao diện (UI)**, hoàn toàn không cần viết một dòng công thức nào:

<div class="overflow-x-auto">

| Loại lỗi / Dấu hiệu trực quan | Biểu hiện nhìn thấy trên màn hình | Nguyên nhân kỹ thuật gốc rễ | Cách nhận diện & Khắc phục trực quan |
| :--- | :--- | :--- | :--- |
| **Lỗi hiển thị `###`** | Toàn bộ ô bị che kín bởi chuỗi `###` hoặc `#######` | • **Độ rộng cột quá hẹp:** Con số hoặc ngày tháng dài hơn chiều rộng cột. Google Sheets không cho phép hiển thị một phần con số vì sợ người đọc hiểu nhầm (ví dụ `1.000.000` bị che thành `1.000`).<br>• **Ngày tháng âm:** Phép tính thời gian trả về kết quả âm. | • **Khắc phục:** Rê chuột vào vạch phân cách giữa hai chữ cái tiêu đề cột ở trên cùng và **nhấp đúp chuột (Double-click)** để cột tự động mở rộng vừa khít giá trị (Auto-fit width). |
| **Cảnh báo tam giác đỏ `Invalid`** | Xuất hiện cờ tam giác màu đỏ nhỏ ở góc trên bên phải của ô dữ liệu | Ô tính đã được cài đặt quy tắc **Xác thực dữ liệu (Data Validation)** nhưng người dùng gõ tay một giá trị không hợp lệ (ví dụ: gõ chữ vào ô bắt buộc là ngày, hoặc chọn ngoài danh sách Dropdown). Khi rê chuột vào ô sẽ hiện thông báo: *“Invalid: Input must fall within specified range”* hoặc *“Item not found in list”*. | • **Khắc phục:** Di chuột vào ô để đọc cảnh báo; bấm vào mũi tên thả xuống (Dropdown) để chọn lại giá trị hợp lệ theo quy chuẩn. |
| **Lỗi Căn lề ngầm (Default Alignment Mismatch)** | Con số ở cột tiền tệ hoặc ngày tháng bị **căn lề TRÁI** thay vì căn lề PHẢI | **Quy tắc căn lề tự nhiên của Google Sheets:**<br>• Kiểu Số & Ngày tháng: Mặc định luôn **CĂN PHẢI**.<br>• Kiểu Văn bản (Text): Mặc định luôn **CĂN TRÁI**.<br>Nếu một ô số bị căn trái, ô đó đang bị lưu nhầm thành Văn bản (Text) do có dấu cách ở đầu, gõ thừa chữ `"đ"`, `"VND"` hoặc có dấu nháy đơn `'` phía trước. | • **Nhận diện bằng mắt:** Cột số có ô nằm lệch sang mép trái.<br>• **Kiểm tra bằng Thanh trạng thái (Status Bar):** Dùng chuột bôi đen toàn bộ cột số, nhìn xuống góc dưới bên phải màn hình: nếu ô hợp lệ sẽ hiện cả `Sum`, `Avg`, `Count`; nếu dính ô Text thì **`Sum` sẽ biến mất hoặc chỉ tính số lượng ô `Count`**! |
| **Lỗi ngày tháng dạng số nguyên (`45627`)** | Ô ngày tháng hiển thị một con số nguyên 5 chữ số khó hiểu (như `45627`) | Google Sheets lưu trữ ngày tháng dưới dạng số thứ tự (Serial Number) tính từ mốc quy ước ngày 01/01/1900. Khi ô bị mất định dạng ngày và nhảy sang định dạng số thường (`Number`), con số tuần tự sẽ lộ ra. | • **Khắc phục:** Chọn ô hoặc cột bị lỗi → Vào thanh menu `Format → Number → Date` để chuyển lại về dạng hiển thị ngày quen thuộc `DD/MM/YYYY`. |
| **Xung đột định dạng ngày (Locale Mismatch)** | Ngày `15/05/2024` bị căn trái, còn ngày `05/08/2024` lại bị hiểu lầm thành ngày 08 tháng 05 | Trang tính cài đặt ngôn ngữ Mỹ (`MM/DD/YYYY` - Tháng trước Ngày sau) trong khi người nhập gõ theo chuẩn Việt Nam (`DD/MM/YYYY`). Với ngày > 12, máy không có tháng 15 nên tự động coi là Text và căn trái. Với ngày <= 12 (từ ngày 01 đến 12), máy hiểu sai đảo lộn tháng thành ngày mà không hề báo lỗi. | • **Khắc phục:** Vào `File → Settings → Locale` chuyển sang **Vietnam** để bảng tính hiểu đúng chuẩn ngày Việt Nam. |
| **Ô giả trống (Ghost Empty Cells)** | Ô nhìn bên ngoài có vẻ trắng trơn nhưng không phải là ô trống thực sự | Người dùng gõ một hoặc nhiều phím cách (dấu cách trắng `"   "`) vào ô rồi bỏ đi. Ô này không phải là `Blank` mà là chuỗi văn bản chứa ký tự khoảng trắng vô hình. | • **Nhận diện:** Bật bộ lọc Filter trên cột, mở danh sách giá trị sẽ thấy một dòng trống có thể tích chọn nằm tách biệt hoàn toàn với dòng `(Blanks)`. |
| **Lỗi ký tự rác quy ước tùy tiện** | Cột số lượng hay đơn giá chứa lẫn các ký tự: `"-"`, `"N/A"`, `"null"`, `"None"`, `"Chưa có"` | Nhân viên nhập liệu có thói quen gõ các ký tự quy ước khi chưa có số liệu. Sự xuất hiện của các chữ cái này biến toàn bộ ô thành kiểu Văn bản và làm gián đoạn khả năng tính toán của cột. | • **Nhận diện:** Dùng tính năng Tìm kiếm `Ctrl + F` gõ tìm `"-"` hoặc `"N/A"`; hoặc mở bộ lọc Filter để nhìn thấy chúng nằm ngay trong danh sách giá trị. |

</div>

<div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-radius: 14px; padding: 16px 20px; margin: 18px 0;">
  <h5 style="margin: 0 0 6px 0; color: #0F172A; font-size: 13.5px; font-weight: 800;">Bí quyết của chuyên viên phân tích: Quan sát Thanh Trạng Thái (Status Bar)</h5>
  <p style="margin: 0; color: #475569; font-size: 13px; line-height: 1.6;">
    Khi tiếp nhận một bảng dữ liệu mới, hãy bôi đen nhanh một cột số bất kỳ (ví dụ cột Doanh thu) rồi liếc mắt nhìn xuống **góc dưới cùng bên phải màn hình Google Sheets**. Nếu góc này hiển thị <code>Sum: 154,200,000 | Count: 500</code> thì toàn bộ cột đã được nhận diện đúng kiểu số. Nhưng nếu góc này <strong>chỉ hiển thị mỗi chữ <code>Count: 500</code> mà không có chữ <code>Sum</code> nào</strong>, bạn biết chắc chắn 100% cột đó đang chứa dữ liệu bị lưu nhầm dạng Văn bản (Text)!
  </p>
</div>

### 3.3. Quy trình 5 bước kiểm toán chất lượng dữ liệu bằng công cụ trực quan (Standard Visual Profiling Workflow)

Không cần viết bất kỳ công thức nào, chuyên viên phân tích tuân thủ quy trình kiểm toán 5 bước bằng mắt và công cụ giao diện sẵn có của Google Sheets:

```mermaid
flowchart TD
    A["Bước 1: Quét trực quan & Khắc phục lỗi hiển thị\n(Double-click cột sửa lỗi ### | Quan sát căn lề Trái/Phải)"] --> B["Bước 2: Kiểm tra cột số bằng Thanh Trạng Thái\n(Bôi đen cột số -> Kiểm tra xem có hiện chỉ số SUM hay chỉ hiện COUNT)"]
    B --> C["Bước 3: Mở Bộ lọc Filter rà soát toàn diện\n(Xem mục Blanks ở đáy | Quét danh sách biến thể tên lệch & ký tự rác)"]
    C --> D["Bước 4: Sắp xếp Sort Range rà soát biên dữ liệu\n(Sort A-Z tìm giá trị âm/0 | Sort Z-A tìm giá trị ngoại lai cực lớn | Soi cờ Invalid)"]
    D --> E["Bước 5: Xuất bảng Nhật ký Lỗi (Data Audit Log)\n(Ghi nhận cột lỗi, loại lỗi, số dòng ảnh hưởng & phương án xử lý)"]
```

Quy trình 5 bước này tận dụng triệt để năng lực sẵn có của bảng tính, giúp phát hiện và ghi nhận toàn diện lỗi chỉ trong vòng 3 đến 5 phút mà không sợ viết sai cú pháp công thức.

## 4. Lập hồ sơ kiểm toán lỗi trực quan trong tập đơn hàng tháng 12/2024 tại Coolmate

Áp dụng quy trình kiểm toán 5 bước hoàn toàn bằng công cụ trực quan trên 52.000 dòng dữ liệu đơn hàng tháng 12/2024 của Coolmate, chuyên viên phân tích đã làm sáng tỏ căn nguyên cho cả ba điểm bất thường mà phòng kế toán ghi nhận:

1. **Giải mã nguyên nhân chênh lệch 1,14 tỷ đồng (Lỗi trùng lặp + Sai kiểu dữ liệu căn lề trái):**
   - **Lỗi trùng lặp:** Khi mở tính năng `Data → Data cleanup → Remove duplicates` và quan sát bảng dữ liệu, nhóm phát hiện **3.180 dòng đơn hàng bị dán lặp nguyên bản ghi** do bộ phận sàn Shopee xuất hai đợt báo cáo tuần 2 và tuần 3 bị chồng lấn ngày 14–15/12.
   - **Lỗi sai kiểu dữ liệu:** Khi quan sát cột `Gia_Tri_Don`, nhóm phát hiện **412 dòng đơn hàng thuộc kênh TikTok Shop bị căn lề TRÁI** bất thường do hệ thống xuất khẩu tự động chèn thêm ký tự `"đ"` ở đuôi. Khi bôi đen các dòng này, thanh Status Bar ở góc dưới hoàn toàn không hiển thị `Sum`. Số tiền bị bỏ sót này kết hợp với số tiền bị cộng dồn trùng lặp tạo nên đúng khoản chênh lệch 1,14 tỷ đồng.
2. **Giải mã nguyên nhân xuất hiện 114 tỉnh thành (Lỗi không nhất quán + Khoảng trắng thừa phát hiện qua Filter):**
   - Khi bấm vào biểu tượng phễu `Create a filter` trên cột `Tinh_Thanh` và mở danh sách thả xuống, nhóm lập tức nhìn thấy hàng loạt biến thể không chuẩn hóa: `"HN"`, `"Ha Noi"`, `"Hà Nội"` và đặc biệt là `"Hà Nội "` (có dấu cách thừa ở đuôi khiến bộ lọc tách thành một mục riêng). Tương tự, TP.HCM bị gõ thành 6 dạng khác nhau, cộng thêm các dòng ghi `"-"`, `"Chưa rõ"` và mục `(Blanks)` có 285 ô trống.
3. **Giải mã giá trị trung bình đơn Website vọt bất thường (Lỗi không hợp lệ + Cờ tam giác đỏ `Invalid`):**
   - Khi dùng tính năng `Data → Sort range` sắp xếp cột `So_Luong` từ nhỏ đến lớn, nhóm phát hiện 19 dòng có số lượng đặt hàng ghi **số âm `-2` và `-1`** do nhân viên nhập hoàn trả trực tiếp vào bảng đơn bán.
   - Sắp xếp cột `Gia_Tri_Don` từ lớn đến nhỏ phát hiện ngay bản ghi 1 chiếc áo thun trị giá **29.900.000 đồng** do nhân viên gõ thừa hai chữ số 0 (giá gốc là 299.000 đồng).
   - Tại cột `Kenh_Ban`, một số ô xuất hiện **cờ tam giác đỏ `Invalid`** ở góc ô do nhân viên gõ chữ `"Web"` thay vì chọn đúng giá trị `"Website"` có trong danh sách Data Validation chuẩn.

## 5. Lưu ý: Cẩm nang nhận diện lỗi dành cho chuyên viên phân tích

<div style="background: #FEF2F2; border-left: 5px solid #EF4444; padding: 18px 22px; margin: 20px 0; border-radius: 0 14px 14px 0;">
  <h4 style="color: #991B1B; margin-top: 0; margin-bottom: 8px; font-weight: 800; font-size: 15px;">SAI LẦM PHỔ BIẾN CẦN TRÁNH</h4>
  <p style="color: #7F1D1D; margin: 0 0 8px 0; line-height: 1.6; font-size: 14px;"><strong>Căn giữa hoặc căn phải thủ công cho cột số bị lỗi:</strong> Khi thấy con số bị căn lề trái, nhiều bạn vội vàng bấm nút căn phải (Align Right) trên thanh công cụ cho đẹp mắt. Đây là sai lầm nguy hiểm vì thao tác này chỉ đổi hình thức hiển thị bên ngoài nhưng bản chất bên trong ô vẫn là chữ (Text). Google Sheets vẫn không thể tính toán được và thanh Status Bar vẫn bỏ qua ô đó!</p>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.6; font-size: 14px;"><strong>Xóa vội các ô bị lỗi <code>###</code>:</strong> Tưởng nhầm <code>###</code> là mã lỗi hỏng dữ liệu nên bấm phím Delete xóa mất con số gốc. Thực chất chỉ cần nhấp đúp kéo rộng cột là con số sẽ hiện ra nguyên vẹn.</p>
</div>

<div style="background: #F0FDF4; border-left: 5px solid #22C55E; padding: 18px 22px; margin: 20px 0; border-radius: 0 14px 14px 0;">
  <h4 style="color: #166534; margin-top: 0; margin-bottom: 8px; font-weight: 800; font-size: 15px;">THỰC HÀNH CHUẨN MỰC</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn lập bảng Nhật ký Kiểm toán Dữ liệu (Data Audit Log) ghi lại 4 thông tin: tên cột bị lỗi, loại lỗi phát hiện trực quan (lỗi <code>###</code>, cờ <code>Invalid</code>, số căn trái, ô trống <code>Blanks</code>), số lượng dòng bị ảnh hưởng và phương án xử lý đề xuất. Tận dụng triệt để cặp mắt quan sát căn lề tự nhiên, thanh Status Bar và danh sách thả xuống của bộ lọc Filter trước khi bắt tay vào làm sạch dữ liệu.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #F43F5E; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(244,63,94,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E11D48" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="9" y1="9" x2="15" y2="15"></line><line x1="15" y1="9" x2="9" y2="15"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Lỗi Hiển Thị &amp; Cột ###</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Ô hiện chuỗi <code>###</code> chủ yếu do độ rộng cột quá hẹp. Nhấp đúp chuột vào đường phân cách cột để mở rộng tự động, tuyệt đối không xóa dữ liệu.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 7 4 4 20 4 20 7"></polyline><line x1="9" y1="20" x2="15" y2="20"></line><line x1="12" y1="4" x2="12" y2="20"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Căn Lề Mặc Định &amp; Status Bar</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Số luôn tự động căn phải, chữ căn trái. Nếu cột số bị căn trái hoặc thanh Status Bar ở góc dưới không hiện <code>Sum</code>, ô đó đang bị lưu nhầm dạng Text.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bộ Lọc Filter &amp; Ô Giả Trống</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Mở menu Filter giúp quét sạch các biến thể chính tả, khoảng trắng thừa và phân biệt giữa ô trống thực sự <code>(Blanks)</code> với ô giả trống chứa dấu cách.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Cảnh Báo Tam Giác Đỏ Invalid</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Cờ đỏ ở góc ô cảnh báo dữ liệu vi phạm quy tắc Data Validation. Di chuột để đọc lỗi và dùng Sort range để phát hiện các giá trị âm hoặc ngoại lai.</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Rahm, E., & Do, H. H. (2000). Data cleaning: Problems and current approaches. *IEEE Data Engineering Bulletin*, 23(4), 3–13.
2. Dasu, T., & Johnson, T. (2003). *Exploratory Data Mining and Data Cleaning*. John Wiley & Sons.
3. Google Career Certificates. (2023). *Process Data from Dirty to Clean — Google Data Analytics Professional Certificate*. Coursera.
4. Walkenbach, J. (2015). *Excel 2016 Bible*. John Wiley & Sons.
