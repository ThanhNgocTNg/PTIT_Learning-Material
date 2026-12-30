# Lesson 3: Các hàm chuẩn hoá dữ liệu

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Sử dụng hàm `TRIM` để loại bỏ hoàn toàn khoảng trắng thừa ở đầu, cuối và giữa các từ trong chuỗi dữ liệu.
- Áp dụng đúng mục đích bộ ba hàm chuẩn hóa chữ hoa – chữ thường: `UPPER`, `LOWER` và `PROPER`.
- Sử dụng hàm `SUBSTITUTE` để thay thế chính xác ký tự rác, đơn vị tiền tệ hoặc dấu phân cách sai quy chuẩn theo công thức tự động.
- Sử dụng hàm `VALUE` và kỹ thuật **lồng hàm (Nested Functions)** như `=VALUE(SUBSTITUTE(TRIM(...)))` để làm sạch và chuyển đổi chuỗi số bẩn sang kiểu Số (Number) chỉ trong một bước.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Những khoảng trắng thừa vô hình hay sự lộn xộn giữa chữ hoa và chữ thường có thể khiến các hàm tìm kiếm và tính toán hoàn toàn bị vô hiệu hóa. Để khép lại chu trình làm sạch dữ liệu nâng cao, bài học này giúp bạn hoàn thiện bộ kỹ năng 'đánh bóng' dữ liệu bằng các hàm TRIM, PROPER và ép kiểu dữ liệu chuẩn với VALUE.
  </p>
</div>

## 2. Biti's Hunter và bài toán làm sạch cột đơn giá, tên khách hàng từ 40 cửa hàng đại lý

Bước sang giai đoạn chốt dữ liệu cuối năm 2024 để gửi ưu đãi tri ân thành viên và đối soát chiết khấu đại lý, đội ngũ dữ liệu của Biti's Hunter nhận về bảng tổng hợp hơn 18.500 giao dịch từ 40 cửa hàng nhượng quyền và đại lý cấp 1 toàn quốc. Khác với dữ liệu chuẩn hóa từ hệ thống POS trung tâm, bảng dữ liệu đại lý được nhập tay trên nhiều thiết bị khác nhau nên xuất hiện dày đặc các lỗi chuỗi tinh vi.

Cụ thể, ở cột `Ten_Khach_Hang`, tên khách bị viết hỗn loạn đủ kiểu chữ hoa – thường kèm nhiều khoảng trắng thừa như `"  nguyễn   minh   QUÂN "`; ở cột `Ma_Cua_Hang`, một số đại lý gõ chữ thường `"dl-hcm-05"` trong khi quy chuẩn hệ thống là in hoa `"DL-HCM-05"`; đặc biệt ở cột `Gia_Ban_Thuc_Te`, các đại lý nhập hỗn hợp `"  1.099.000 VNĐ"`, `"950,000đ"` và `"899.000 d"`. Nếu dùng công cụ Find and Replace thủ công, mỗi lần đại lý gửi bản cập nhật mới vào tuần sau, nhóm phân tích lại phải lặp lại hàng chục thao tác bấm tay dễ sót lỗi. Nhóm cần một hệ thống hàm chuẩn hóa tự động để xử lý gọn toàn bộ cột dữ liệu bẩn này.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bộ hàm chuẩn hóa văn bản, chuyển đổi số và kỹ thuật lồng hàm

Trong thực tế quản trị dữ liệu, khoảng trắng vô hình, viết hoa không đồng nhất và ký tự đơn vị dính liền vào con số là những "kẻ phá hoại thầm lặng" đối với mọi công thức thống kê. Khi nhân sự phải dò tìm vì sao hàm `SUMIF` trả về `0` dù mắt thường thấy tên cửa hàng giống hệt nhau, hoặc vì sao danh sách khách hàng trùng tên bị đếm tách thành ba người khác nhau, họ mất rất nhiều thời gian kiểm tra thủ công và dễ rơi vào bế tắc trước giờ họp báo cáo.

Ở góc độ kinh doanh, dữ liệu tên khách hàng và đơn giá không được chuẩn hóa trực tiếp làm giảm hiệu quả các chiến dịch chăm sóc khách hàng (CRM): gửi email xưng hô sai định dạng thiếu chuyên nghiệp (`"Kính gửi anh nguyễn minh QUÂN"`), tính sai tổng chi tiêu tích lũy của khách hàng thân thiết dẫn đến xét thiếu hạng thành viên, và sai lệch doanh thu chiết khấu giữa hãng với hệ thống đại lý.

### 3.1. Bốn nhóm hàm chuẩn hóa dữ liệu cốt lõi trên Google Sheets

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #059669; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">4 Nhóm Hàm Chuẩn Hóa Dữ Liệu Nâng Cao Trên Google Sheets</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="21" y1="10" x2="3" y2="10"></line><line x1="21" y1="6" x2="3" y2="6"></line><line x1="21" y1="14" x2="3" y2="14"></line><line x1="21" y1="18" x2="3" y2="18"></line></svg>
        1. XÓA KHOẢNG TRẮNG THỪA (TRIM)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">=TRIM(text)</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Cắt bỏ mọi khoảng trắng dư ở đầu, cuối chuỗi và rút gọn nhiều khoảng trắng liền nhau ở giữa về đúng 1 dấu cách.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Ứng dụng:</strong> Luôn là lớp làm sạch đầu tiên cho mọi cột văn bản và mã định danh.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 7 4 4 20 4 20 7"></polyline><line x1="9" y1="20" x2="15" y2="20"></line><line x1="12" y1="4" x2="12" y2="20"></line></svg>
        2. CHUẨN HÓA CHỮ HOA – THƯỜNG
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">UPPER / LOWER / PROPER</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> <code>UPPER</code> viết hoa toàn bộ (mã SKU), <code>LOWER</code> viết thường toàn bộ (email), <code>PROPER</code> viết hoa chữ cái đầu mỗi từ (họ tên).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Ứng dụng:</strong> Đồng nhất cách viết để gom nhóm chính xác trên <dfn title="Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích.">Pivot Table</dfn>.</p>
    </div>
    <div style="background: #FFF1F2; border: 1.5px solid #FECDD3; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #DC2626; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
        3. THAY THẾ KÝ TỰ (SUBSTITUTE)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #DC2626; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">=SUBSTITUTE(text, old, new)</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Thay thế một chuỗi con bằng chuỗi mới (hoặc thay bằng <code>""</code> để xóa bỏ hoàn toàn ký tự rác như <code>"VNĐ"</code>, <code>"."</code>).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Lưu ý:</strong> Phân biệt chữ hoa – chữ thường (case-sensitive).</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"></line><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
        4. CHUYỂN ĐỔI SANG SỐ (VALUE)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">=VALUE(text)</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Chức năng:</strong> Ép kiểu một chuỗi văn bản chỉ chứa chữ số (sau khi đã gỡ bỏ chữ và khoảng trắng) thành kiểu Số thực thụ.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Ứng dụng:</strong> Bọc ngoài cùng chuỗi hàm <code>SUBSTITUTE</code> và <code>TRIM</code> để tính toán được ngay.</p>
    </div>
  </div>
</div>

### 3.2. Bảng cú pháp chi tiết và kỹ thuật lồng hàm (Nested Functions)

Trong thực tế, một ô dữ liệu hiếm khi chỉ mắc duy nhất một lỗi mà thường mắc cùng lúc 2–3 lỗi (vừa dư khoảng trắng, vừa sai viết hoa, vừa dính ký tự đơn vị). Thay vì tạo 4 cột phụ tốn diện tích, chuyên viên áp dụng **kỹ thuật lồng hàm từ trong ra ngoài**: kết quả của hàm nằm bên trong trở thành đầu vào trực tiếp cho hàm bọc bên ngoài.

<div class="overflow-x-auto">

| Mục tiêu chuẩn hóa | Dữ liệu thô (Ô `A2`) | Công thức lồng hàm chuẩn trên Google Sheets | Kết quả đầu ra (Kiểu dữ liệu) |
| :--- | :--- | :--- | :--- |
| **Chuẩn hóa Họ tên** | `"  nguyễn   minh  QUÂN "` | `=PROPER(TRIM(A2))` | `"Nguyễn Minh Quân"` (Text) |
| **Chuẩn hóa Mã cửa hàng** | `" dl-hcm-05 "` | `=UPPER(TRIM(A2))` | `"DL-HCM-05"` (Text) |
| **Chuẩn hóa Email khách** | `"  MinhQuan@GMAIL.com "` | `=LOWER(TRIM(A2))` | `"minhquan@gmail.com"` (Text) |
| **Xóa đơn vị & đổi sang Số** | `"  1.099.000 VNĐ "` | `=VALUE(SUBSTITUTE(SUBSTITUTE(TRIM(A2), " VNĐ", ""), ".", ""))` | `1099000` (Number) |
| **Xóa đồng thời nhiều biến thể chữ & dấu phân cách** | `" 950,000đ"` / `"899.000 d"` | `=VALUE(TRIM(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(LOWER(TRIM(A2)), "vnđ", ""), "đ", ""), "d", ""), ".", ""), ",", "")))` | `950000` / `899000` (Number) |

</div>

### 3.3. Quy trình chung xây dựng công thức lồng hàm làm sạch tự động (Standard General Workflow)

Để viết các công thức lồng hàm nhiều lớp mà không bị nhầm ngoặc hoặc khó kiểm lỗi, chuyên viên luôn thực hiện theo nguyên tắc **xây từng lớp từ trong ra ngoài (Inside-Out Building)**:

```mermaid
flowchart LR
    L1["Lớp 1 (Trong cùng): TRIM(A2) - Xóa khoảng trắng thừa"] --> L2["Lớp 2: UPPER / LOWER / PROPER - Chuẩn hóa chữ"]
    L2 --> L3["Lớp 3: SUBSTITUTE(...) - Gỡ ký tự rác & dấu phân cách sai"]
    L3 --> L4["Lớp 4 (Ngoài cùng): VALUE(...) - Ép kiểu sang Số nếu là cột định lượng"]
    L4 --> L5["Kiểm chứng bằng ISNUMBER / COUNTA & Dán giá trị sạch"]
```

1. **Bước 1 – Chạy lớp trong cùng trước:** Thử `=TRIM(A2)` và quan sát kết quả đã gọn khoảng trắng chưa.
2. **Bước 2 – Bọc lớp chuẩn hóa chữ:** Nếu cần gỡ chữ không phân biệt hoa/thường (như `"VNĐ"`, `"vnđ"`, `"Vnd"`), bọc `LOWER(...)` trước khi chạy `SUBSTITUTE` để chỉ cần xóa đúng một dạng chữ thường `"vnđ"`, giảm một nửa số lần lồng hàm.
3. **Bước 3 – Bọc lớp `SUBSTITUTE` gỡ ký tự thừa:** Loại bỏ lần lượt đơn vị tiền tệ và dấu chấm/phẩy phân cách nghìn không phù hợp với Locale trang tính.
4. **Bước 4 – Bọc lớp `VALUE` (cho cột số) và kiểm thử:** Bọc `=VALUE(...)` ở ngoài cùng, kéo xuống toàn bộ cột, sau đó tạo cột kiểm tra `=ISNUMBER(C2)` và bật bộ lọc (Filter) chọn các dòng `FALSE` để khoanh vùng chính xác toàn bộ các ô bị lỗi chuyển đổi mà không bỏ sót bất kỳ mã lỗi nào.

### 3.4. Gắn cờ kiểm tra chất lượng tự động bằng hàm `IF` cơ bản

Sau khi chuẩn hóa ngày tháng, chuỗi văn bản và đơn giá, chuyên viên thường tạo thêm một cột cờ trạng thái (`Valid_Flag`) để đánh dấu dòng nào đã sạch hoàn toàn và dòng nào cần rà soát lại. Hàm logic **`IF`** có cú pháp:

`=IF(điều_kiện_kiểm_tra, giá_trị_nếu_ĐÚNG, giá_trị_nếu_SAI)`

Ví dụ ứng dụng trực tiếp trong kiểm soát làm sạch dữ liệu:
- Kiểm tra một cột giá bán đã chuyển sang kiểu Số hợp lệ chưa: `=IF(ISNUMBER(G2), "Valid", "Invalid")`
- Kiểm tra đồng thời ngày hợp lệ và đơn giá dương bằng hàm `AND`: `=IF(AND(ISDATE(C2), ISNUMBER(G2), G2>0), "Valid", "Cần kiểm tra")`

Nhờ cột `Valid_Flag`, chuyên viên chỉ cần bật Filter chọn `"Cần kiểm tra"` để khoanh vùng toàn bộ bản ghi bất thường trong vài giây.

## 4. Xây dựng bộ công thức làm sạch tự động cho 18.500 giao dịch đại lý tại Biti's Hunter

Áp dụng quy trình xây dựng công thức lồng hàm từ trong ra ngoài cho bảng 18.500 giao dịch từ 40 đại lý của Biti's Hunter, đội ngũ phân tích thiết lập một trang tính xử lý chuẩn hóa tự động (`DaiLy_AutoClean`) với ba công thức cốt lõi cho ba cột bẩn:

1. **Chuẩn hóa cột `Ten_Khach_Hang` (từ ô `C2`) và gộp trùng theo khóa định danh:** Áp dụng công thức `=PROPER(TRIM(C2))` để chuyển các chuỗi lộn xộn như `"  nguyễn   minh   QUÂN "` về `"Nguyễn Minh Quân"` cho hệ thống email tự động. Khi gộp trùng hồ sơ khách hàng, nhóm chuẩn hóa `So_Dien_Thoai` / `Ma_Khach_Hang` và dùng cột khóa định danh này để loại bỏ 640 bản ghi trùng lặp *(lưu ý nghiệp vụ: tuyệt đối không dùng họ tên làm khóa gộp trùng vì hai khách hàng khác nhau hoàn toàn có thể trùng họ tên)*.
2. **Chuẩn hóa cột `Ma_Cua_Hang` (từ ô `B2`) và `Email` (từ ô `D2`):** Dùng `=UPPER(TRIM(B2))` đưa toàn bộ mã đại lý về chuẩn in hoa `"DL-HCM-05"`, và dùng `=LOWER(TRIM(D2))` đưa toàn bộ địa chỉ thư điện tử về chữ thường thống nhất để ghép nối chính xác với cơ sở dữ liệu CRM.
3. **Chuẩn hóa cột `Gia_Ban_Thuc_Te` (từ ô `F2`) sang kiểu Số:** Nhận thấy các đại lý viết hỗn hợp `"VNĐ"`, `"vnđ"`, `"đ"`, `"d"`, dấu chấm `.` và dấu phẩy `,` ngăn cách hàng nghìn (không có xu lẻ sau dấu thập phân ở tiền Việt Nam), nhóm sử dụng công thức lồng hàm chuẩn 4 lớp:
   `=VALUE(TRIM(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(LOWER(TRIM(F2)), "vnđ", ""), "đ", ""), "d", ""), ".", ""), ",", "")))`

Kết quả sau khi áp dụng công thức xuống cả 18.500 dòng và kiểm tra bằng `=ISNUMBER()`: **18.494 dòng (99,97%)** chuyển thành số thuần hợp lệ ngay lập tức, chỉ còn 6 dòng trả về `#VALUE!` được lọc ra riêng — hóa ra đó là 6 ô đại lý gõ chữ `"Tặng kèm"` thay vì số tiền, được nhóm chuyển sang cột ghi chú khuyến mãi và điền giá trị `0`. Quan trọng hơn, từ kỳ báo cáo tháng 1/2025 trở đi, nhóm chỉ cần dán tệp thô mới từ 40 đại lý vào trang `Raw_Data`, toàn bộ dữ liệu sạch tự động cập nhật mà không cần lặp lại thao tác thủ công.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi sử dụng các hàm chuẩn hóa văn bản và chuyển đổi số trên Google Sheets, người học cần chú ý những cạm bẫy sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Thứ nhất, hàm <code>SUBSTITUTE</code> phân biệt chữ hoa – chữ thường: nếu bạn chỉ viết <code>SUBSTITUTE(A2, "VNĐ", "")</code> thì các ô viết <code>"vnđ"</code> hoặc <code>"Vnd"</code> sẽ không bị xóa và gây lỗi <code>#VALUE!</code> khi đưa vào hàm <code>VALUE</code>. Thứ hai, không được xóa dấu chấm <code>"."</code> hoặc dấu phẩy <code>","</code> một cách máy móc nếu dữ liệu có chứa phần thập phân (ví dụ <code>"12.50 USD"</code> mà xóa dấu chấm sẽ biến thành <code>1250</code>, tăng gấp 100 lần). Thứ ba, hàm <code>PROPER</code> sẽ biến các từ viết tắt chuẩn như <code>"TP.HCM"</code> thành <code>"Tp.Hcm"</code> nên không dùng <code>PROPER</code> cho mã định danh hay từ viết tắt.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để các công thức chuẩn hóa vận hành bền vững và xử lý mượt mọi trường hợp ngoại lệ, chuyên viên nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn bọc <code>LOWER(TRIM(...))</code> trước khi chạy <code>SUBSTITUTE</code> xóa đơn vị tiền tệ để bao phủ mọi cách viết hoa – thường. Xác nhận trước dữ liệu có số thập phân hay không trước khi gỡ dấu chấm/dấu phẩy. Đồng thời, bọc thêm hàm <code>IFERROR(công_thức, "Cần kiểm tra")</code> (sẽ học chi tiết cú pháp ở Session 06) ở ngoài cùng trong bước rà soát để tự động khoanh vùng những ô chứa chữ bất thường (như <code>"Miễn phí"</code>, <code>"Chưa thu"</code>) mà không làm gián đoạn phép tính của cả bảng.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="21" y1="10" x2="3" y2="10"></line><line x1="21" y1="6" x2="3" y2="6"></line><line x1="21" y1="14" x2="3" y2="14"></line><line x1="21" y1="18" x2="3" y2="18"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Làm sạch Khoảng trắng (TRIM)</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Loại bỏ khoảng trắng vô hình ở đầu, cuối và rút gọn khoảng trắng kép giữa chuỗi để các hàm dò tìm và gom nhóm khớp chính xác.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 7 4 4 20 4 20 7"></polyline><line x1="9" y1="20" x2="15" y2="20"></line><line x1="12" y1="4" x2="12" y2="20"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Đồng bộ Chữ (UPPER, LOWER, PROPER)</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Dùng <code>UPPER</code> cho mã định danh, <code>LOWER</code> cho email/chuẩn hóa trước thay thế, và <code>PROPER</code> cho họ tên khách hàng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F43F5E; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(244,63,94,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E11D48" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Thay thế &amp; Ép kiểu (SUBSTITUTE, VALUE)</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Gỡ bỏ đơn vị tiền tệ, ký tự thừa bằng <code>SUBSTITUTE</code> rồi chuyển đổi chuỗi số sang kiểu Số thực thụ bằng <code>VALUE</code>.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Kỹ thuật Lồng hàm Tự động</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp <code>VALUE(SUBSTITUTE(TRIM(...)))</code> từ trong ra ngoài giúp tái sử dụng quy trình làm sạch cho mọi kỳ báo cáo về sau.</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Google Docs Editors Help. (2024). *Google Sheets function list — Text functions (TRIM, UPPER, LOWER, PROPER, SUBSTITUTE, VALUE)*. Google LLC.
2. Alexander, M., Kusleika, R., & Walkenbach, J. (2022). *Excel Formulas and Functions* (7th ed.). John Wiley & Sons.
3. Dasu, T., & Johnson, T. (2003). *Exploratory Data Mining and Data Cleaning*. John Wiley & Sons.
4. Google Career Certificates. (2023). *Process Data from Dirty to Clean — Google Data Analytics Professional Certificate*. Coursera.
