# Lesson 3: Xử lý các lỗi dữ liệu cơ bản

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Sử dụng thành thạo công cụ Sắp xếp (Sort) và Lọc dữ liệu (Filter / Filter Views) trên Google Sheets để khoanh vùng bản ghi lỗi mà không làm xáo trộn bảng.
- Áp dụng tính năng Tìm kiếm và Thay thế (Find and Replace) để đồng bộ nhanh các giá trị không nhất quán và ký tự thừa.
- Thực hiện loại bỏ dữ liệu trùng lặp an toàn bằng công cụ `Remove Duplicates` theo đúng cột khóa định danh.
- Thiết lập Định dạng có điều kiện (Conditional Formatting) và Xác thực dữ liệu (<dfn title="Kiểm thực dữ liệu - công cụ thiết lập quy tắc giới hạn kiểu và khoảng giá trị được phép nhập vào ô tính.">Data Validation</dfn>) để tự động phát hiện lỗi và ngăn chặn lỗi tái diễn ngay từ khâu nhập liệu.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Sau khi đã phát hiện ra các điểm bất thường và lỗi sai trong dữ liệu ở bài trước, bước hành động tất yếu là tiến hành bóc tách và làm sạch chúng. Bài học này sẽ trao cho bạn bộ công cụ sơ cứu cơ bản trên Google Sheets (Sort, Filter, Find & Replace, Remove Duplicates và Data Validation) để phục hồi độ sạch cho toàn bộ bảng dữ liệu.
  </p>
</div>

## 2. Coolmate và kế hoạch làm sạch 52.000 dòng đơn hàng cùng cơ chế phòng lỗi đầu nguồn

Sau khi hoàn thành hồ sơ kiểm toán dữ liệu tháng 12/2024 cho Coolmate (phát hiện 3.180 dòng trùng lặp, 412 ô giá trị sai kiểu văn bản, 7 biến thể tên TP. Hồ Chí Minh, 19 dòng số lượng âm và 4 đơn lỗi gõ thừa số 0), đội ngũ vận hành đối mặt với hai yêu cầu cấp bách từ ban giám đốc.

Yêu cầu thứ nhất là phải làm sạch toàn bộ 52.000 dòng dữ liệu hiện có trong vòng một buổi làm việc để kịp chốt báo cáo tổng kết năm với phòng kế toán, đảm bảo sai số bằng không. Yêu cầu thứ hai còn quan trọng hơn: thiết lập ngay cơ chế kiểm soát trên tệp Google Sheets dùng chung cho năm 2025 để nhân sự bốn kênh bán và hai kho vận không thể tiếp tục gõ sai tên tỉnh thành, nhập số âm hoặc gõ kèm chữ vào cột tiền tệ.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bộ công cụ làm sạch dữ liệu cơ bản và kiểm soát đầu vào trên Google Sheets

Khi đối mặt với hàng chục nghìn dòng dữ liệu lỗi, sai lầm gây áp lực lớn nhất cho nhân sự vận hành là cố gắng cuộn trang và sửa thủ công từng ô một. Cách làm thủ công này không chỉ tốn hàng giờ đồng hồ gây mệt mỏi, mà còn dễ phát sinh lỗi mới như bấm nhầm xóa cả dòng hợp lệ, hoặc sắp xếp nhầm một cột riêng lẻ khiến mã đơn hàng của khách A bị gán sang doanh thu của khách B.

Nếu doanh nghiệp chỉ dừng ở việc "dọn rác" sau khi sự cố đã xảy ra mà không dựng hàng rào kiểm soát đầu vào, chu kỳ sửa lỗi sẽ lặp đi lặp lại mỗi tuần, làm chậm tiến độ ra báo cáo quản trị và tiêu tốn nguồn lực phân tích vào những công việc lặp lại ít giá trị. Làm chủ bốn công cụ tích hợp sẵn của Google Sheets giúp chuyên viên vừa xử lý nhanh lỗi hiện tại, vừa chặn đứng lỗi ngay từ nguồn nhập liệu.

### 3.1. Bốn nhóm công cụ xử lý và kiểm soát dữ liệu cốt lõi

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #059669; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"></path></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">4 Công Cụ Xử Lý &amp; Kiểm Soát Dữ Liệu Cơ Bản Trên Google Sheets</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
        1. SORT &amp; FILTER
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Khoanh vùng dữ liệu lỗi</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Sắp xếp đa tầng theo nhiều cột và lọc nhanh các ô trống, giá trị âm hoặc nhóm bất thường.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý cộng tác:</strong> Dùng <code>Filter views</code> khi nhiều người cùng xem một bảng tính.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        2. FIND AND REPLACE
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đồng bộ hàng loạt</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Phím tắt <code>Ctrl + H</code> thay thế đồng loạt tên viết tắt không nhất quán hoặc xóa ký tự thừa.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý an toàn:</strong> Luôn chọn phạm vi cụ thể (<code>Specific range</code>) và tích <code>Match entire cell contents</code> khi cần.</p>
    </div>
    <div style="background: #FFF1F2; border: 1.5px solid #FECDD3; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #DC2626; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>
        3. REMOVE DUPLICATES
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #DC2626; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Khử trùng lặp chuẩn xác</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Vào <code>Data → Data cleanup → Remove duplicates</code> để giữ lại bản ghi đầu tiên và xóa bản ghi lặp.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý cốt lõi:</strong> Phải tích chọn <code>Data has header row</code> và chọn đúng tổ hợp cột khóa.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        4. CONDITIONAL FORMATTING &amp; DATA VALIDATION
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Cảnh báo &amp; Phòng lỗi đầu nguồn</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Tô màu tự động ô vi phạm quy tắc (Conditional Formatting) và khóa danh sách chọn thả xuống (Data Validation).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Ngăn chặn nhập sai chính tả, số âm hoặc ngày không hợp lệ ngay khi gõ phím.</p>
    </div>
  </div>
</div>

### 3.2. Hướng dẫn thao tác chuẩn cho từng công cụ

<div class="overflow-x-auto">

| Công cụ | Đường dẫn trên Google Sheets | Tình huống ứng dụng thực tế | Mẹo thao tác tránh sai sót |
| :--- | :--- | :--- | :--- |
| **Sort range** | `Data → Sort range → Advanced range sorting options` | Sắp xếp theo Ngày đặt tăng dần, sau đó theo Giá trị đơn giảm dần để soi ngoại lai | Luôn bôi đen **toàn bộ bảng** và tích `Data has header row`; tuyệt đối không sort 1 cột lẻ. |
| **Filter / Filter views** | `Data → Create a filter` hoặc `Data → Filter views` | Lọc tất cả dòng có `Tinh_Thanh` = `(Blanks)` hoặc `So_Luong <= 0` để xử lý riêng | Dùng Filter views khi làm việc nhóm để không làm thay đổi góc nhìn của đồng nghiệp. |
| **Find and Replace** | `Edit → Find and replace` (`Ctrl + H`) | Thay toàn bộ `"TP.HCM"`, `"HCM"` thành `"TP. Hồ Chí Minh"`; xóa ký tự `"đ"` trong cột tiền | Luôn giới hạn vùng `Specific range` (chỉ cột đang sửa) để không thay nhầm sang cột khác. |
| **Remove Duplicates** | `Data → Data cleanup → Remove duplicates` | Xóa các dòng đơn hàng bị dán lặp hai lần từ file xuất sàn TMĐT | Nếu 1 đơn hàng có nhiều dòng sản phẩm, chọn cặp khóa `(Ma_Don + Ma_SKU)` thay vì chỉ `Ma_Don`. |
| **Conditional Formatting** | `Format → Conditional formatting` | Tự động tô nền đỏ cảnh báo cho các ô vi phạm: ô trống (`Is empty`), số lượng âm (`Less than or equal to 0`) | Sử dụng các quy tắc định dạng có sẵn trong danh mục Format rules để kiểm soát trực quan nhanh chóng mà không cần viết công thức. |
| <dfn title="Kiểm thực dữ liệu - công cụ thiết lập quy tắc giới hạn kiểu và khoảng giá trị được phép nhập vào ô tính.">**Data Validation**</dfn> | `Data → Data validation → Add rule` | Tạo danh sách thả xuống (Dropdown) chuẩn cho `Kenh_Ban`, `Kho_Xuat`; chặn nhập số `<= 0` | Chọn chế độ `Reject the input` (Chặn nhập) đối với các trường bắt buộc chuẩn hóa nghiêm ngặt. |

</div>

### 3.3. Quy trình chung xử lý lỗi cơ bản và khóa chuẩn đầu vào (Standard General Workflow)

Để quá trình làm sạch dữ liệu diễn ra tuần tự, không gây xung đột giữa các thao tác, chuyên viên tuân thủ thứ tự 5 bước chuẩn hóa sau:

```mermaid
flowchart LR
    S1["1. Sao lưu Raw Data"] --> S2["2. Xóa khoảng trắng (TRIM) & Chuẩn hóa danh mục (Ctrl+H)"]
    S2 --> S3["3. Xóa bản ghi trùng lặp (Remove Duplicates)"]
    S3 --> S4["4. Lọc & Xử lý ô trống, giá trị ngoại lai"]
    S4 --> S5["5. Gắn Conditional Formatting & Data Validation"]
```

**Lý do của thứ tự này:** Bước đầu tiên luôn là sao lưu dữ liệu gốc để đảm bảo khả năng đối chiếu. Tiếp theo, cần xóa khoảng trắng thừa (`Trim whitespace`) và đồng bộ tên danh mục bằng `Find and Replace` trước khi chạy `Remove Duplicates`, bởi nếu hai dòng cùng một đơn hàng nhưng một dòng ghi `"Hà Nội"` còn dòng kia ghi `"Hà Nội "` hoặc `"HN"`, công cụ xóa trùng lặp sẽ không nhận diện được chúng là giống nhau. Sau khi khử sạch trùng lặp mới tiến hành lọc xử lý ô trống và ngoại lai để tránh sửa cùng một bản ghi hai lần. Cuối cùng, khi bảng đã sạch, việc thiết lập Conditional Formatting và Data Validation sẽ chuyển hệ thống từ trạng thái "chữa cháy bị động" sang "phòng ngừa chủ động".

## 4. Làm sạch 52.000 dòng đơn hàng và thiết lập hàng rào kiểm soát tại Coolmate

Vận dụng quy trình 5 bước trên bản sao `Coolmate_T12_Clean` (Bước 1 – Sao lưu từ sheet `Raw_Data`) của 52.000 đơn hàng tháng 12/2024, đội ngũ dữ liệu Coolmate giải quyết dứt điểm cả hai yêu cầu của ban giám đốc trong vòng chưa đầy 90 phút:

1. **Bước 2 – Xóa khoảng trắng thừa và đồng bộ tên danh mục, tiền tệ:** Chọn riêng cột `Gia_Tri_Don`, nhấn `Ctrl + H` tìm ký tự `"đ"` và `"VNĐ"` thay bằng rỗng (bỏ trống ô Replace with) trong `Specific range`. Ngay lập tức toàn bộ 412 ô kênh TikTok Shop tự động căn phải thành định dạng số chuẩn. Tiếp theo, trên cột `Tinh_Thanh`, nhóm áp dụng `Data → Data cleanup → Trim whitespace` xóa khoảng trắng thừa đầu cuối và bật `Match entire cell contents` trong `Find and Replace` để thay đồng loạt các biến thể `"HCM"`, `"TP.HCM"`, `"HCMC"`, `"Sai Gon"` về đúng chuẩn `"TP. Hồ Chí Minh"`, rút gọn từ 114 tên về đúng 63 tỉnh thành.
2. **Bước 3 – Loại bỏ trùng lặp chuẩn khóa:** Khi các ký tự thừa và tên danh mục đã đồng nhất, nhóm chọn toàn bộ bảng, mở `Data → Data cleanup → Remove duplicates`, tích `Data has header row` và chọn tổ hợp khóa `(Ma_Don + Ma_SKU)` vì một đơn hàng Coolmate có thể chứa nhiều sản phẩm khác nhau. Google Sheets tự động loại bỏ chính xác **3.180 dòng trùng lặp**, đưa bảng về 48.820 bản ghi thực tế.
3. **Bước 4 – Lọc và xử lý ngoại lai, ô trống:** Bật `Filter` trên cột `So_Luong` với điều kiện `Less than or equal to 0`, tách 19 dòng số lượng âm chuyển sang trang tính `Don_Hoan_Tra` thay vì trộn chung vào bảng doanh thu bán hàng. Tiếp tục sắp xếp cột `Gia_Tri_Don` giảm dần (`Sort Z → A`) để kiểm tra top đơn hàng lớn nhất: giữ nguyên 7 đơn B2B hợp lệ (gắn thẻ `Loai_Khach = B2B`) và đối chiếu hóa đơn gốc sửa lại đúng đơn giá cho 4 đơn bị gõ thừa hai số 0. Với 285 ô trống cột tỉnh thành của đơn nhận tại kho, nhóm lọc `(Blanks)` và điền thống nhất `"Nhận tại kho"`. Kết quả tổng doanh thu sau làm sạch khớp 100% với số liệu phòng kế toán.
4. **Bước 5 – Dựng hàng rào phòng lỗi cho năm 2025:** Trên mẫu nhập liệu 2025, nhóm cài đặt **Conditional Formatting** với quy tắc định dạng có sẵn tự động tô màu đỏ cảnh báo các ô bị bỏ trống (`Is empty`) và các ô số lượng âm (`Less than or equal to 0`), đồng thời cài đặt **Data Validation** tạo menu thả xuống (`Dropdown`) cho 63 tỉnh thành, 4 kênh bán ở chế độ `Reject the input`, kết hợp quy tắc chặn số âm (`Number greater than 0`) cho cột số lượng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi thao tác các công cụ làm sạch dữ liệu cơ bản trên Google Sheets, người dùng cần tránh những rủi ro nghiêm trọng sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Nguy hiểm nhất là dùng <code>Find and Replace</code> trên toàn bộ trang tính (<code>All sheets</code>) mà không bật <code>Match entire cell contents</code>: ví dụ thay <code>"HN"</code> thành <code>"Hà Nội"</code> sẽ làm biến dạng cả mã đơn hàng <code>CM-HN-001</code> thành <code>CM-Hà Nội-001</code>. Rủi ro thứ hai là dùng <code>Remove Duplicates</code> chỉ chọn cột <code>Ma_Don</code> trên bảng chi tiết sản phẩm, dẫn đến xóa mất các món thứ hai, thứ ba nằm trong cùng một hóa đơn. Rủi ro thứ ba là bôi đen một cột đơn lẻ rồi bấm Sort, làm lệch hoàn toàn dữ liệu giữa các dòng.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để đảm bảo mọi thao tác làm sạch đều chính xác và an toàn tuyệt đối, chuyên viên phân tích nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn kiểm tra kỹ cấp độ chi tiết của bảng (mỗi dòng là 1 đơn hàng hay 1 dòng sản phẩm) trước khi chọn cột khóa cho <code>Remove Duplicates</code>. Giới hạn phạm vi <code>Specific range</code> cho mọi lệnh tìm kiếm và thay thế. Với bảng dữ liệu có nhiều bộ phận cùng nhập liệu hàng ngày, luôn tạo một sheet riêng tên <code>Danh_Muc_Chuan</code> (Master List) chứa tên tỉnh thành, kênh bán và mã kho chuẩn để làm nguồn cho <code>Data Validation</code>, giúp cập nhật danh mục tập trung tại một nơi duy nhất.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Sort &amp; Filter An toàn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Sắp xếp toàn bộ vùng bảng, dùng Filter để cô lập ô trống và ngoại lai, ưu tiên Filter views khi cộng tác nhóm.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Find and Replace Đúng phạm vi</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đồng bộ tên gọi không nhất quán và xóa đơn vị gõ thừa trong phạm vi cột cụ thể, bật khớp toàn bộ ô khi thay mã viết tắt.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F43F5E; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(244,63,94,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E11D48" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Remove Duplicates Chuẩn khóa</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Xác định chính xác cột khóa định danh duy nhất (đơn khóa hoặc khóa ghép) trước khi xóa bản ghi trùng lặp.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Kiểm soát Chủ động Đầu nguồn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp Conditional Formatting để phát hiện lỗi tức thì và Data Validation (Dropdown, chặn số âm) để ngăn lỗi tái diễn.</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Google Workspace Learning Center. (2024). *Clean up data in Google Sheets — Remove duplicates, trim whitespace, and data validation*. Google LLC.
2. Google Docs Editors Help. (2024). *Use conditional formatting rules in Google Sheets*. Google LLC.
3. Alexander, M., Kusleika, R., & Walkenbach, J. (2022). *Excel Formulas and Functions* (7th ed.). John Wiley & Sons.
4. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten* (2nd ed.). Analytics Press.
