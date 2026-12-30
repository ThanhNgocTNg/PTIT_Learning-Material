# Lesson 2: Tính năng tách dữ liệu thành nhiều cột

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Sử dụng tính năng `Split text to columns` và hàm <dfn title="Hàm phân tách một chuỗi văn bản thành nhiều ô mảng liền kề dựa trên ký tự phân cách.">`SPLIT`</dfn> trên Google Sheets để tách nhanh dữ liệu gộp theo ký tự phân cách (delimiter).
- Vận dụng thành thạo bộ ba hàm `LEFT`, `RIGHT`, `MID` để trích xuất mã sản phẩm, kích cỡ, màu sắc hoặc mã khu vực có cấu trúc cố định.
- Kết hợp linh hoạt dữ liệu từ nhiều cột thành một chuỗi khóa hoặc nhãn chuẩn bằng toán tử `&`, hàm `CONCATENATE` và hàm `TEXTJOIN` *(tham khảo mở rộng)*.
- Lựa chọn đúng công cụ tách hoặc ghép chuỗi phù hợp với tính chất dữ liệu (tĩnh hay cập nhật liên tục, có hay không có ký tự phân cách).

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Dữ liệu thô từ hệ thống ERP hay sàn thương mại điện tử thường bị nén dồn vào một chuỗi ký tự hỗn tạp như mã đơn hàng kèm kích thước và màu sắc. Tiếp nối kỹ năng xử lý thời gian, bài học này sẽ hướng dẫn bạn kỹ thuật phân tách chuỗi đa năng (Split Text to Columns, SPLIT, LEFT, RIGHT, MID) để đưa từng thông số về đúng trường dữ liệu độc lập.
  </p>
</div>

## 2. Biti's Hunter và bài toán bóc tách mã SKU tổng hợp để tối ưu tồn kho cỡ giày

Tiếp nối công việc chuẩn hóa dữ liệu bán hàng của Biti's Hunter sau chiến dịch Back to School, phòng kế hoạch sản xuất đặt ra yêu cầu phân tích sâu hơn: xác định chính xác **dòng sản phẩm**, **giới tính**, **màu sắc** và **kích cỡ giày (size 36 đến 44)** nào đang bán chạy nhất tại từng khu vực để lập lệnh sản xuất cho vụ Tết 2025.

Thách thức nằm ở cách hệ thống kho và sàn thương mại điện tử xuất dữ liệu: thay vì chia thành các cột riêng biệt, toàn bộ thuộc tính sản phẩm lại bị dồn chung vào một cột duy nhất là `Ma_SKU_Chi_Tiet` với cấu trúc dạng `HSM004400-TRG-42` (trong đó `HS` là Hunter Street, `M` là Nam, `004400` là mã mẫu, `TRG` là màu Trắng, `42` là cỡ giày), còn thông tin địa chỉ giao hàng bị gộp trong một ô duy nhất dạng `"125 Nguyễn Trãi, Quận 5, TP. Hồ Chí Minh"`. Nếu không tách các cột thuộc tính này ra riêng biệt, nhóm phân tích hoàn toàn không thể lập bảng thống kê doanh số theo cỡ giày hay theo quận/huyện.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Kỹ thuật tách, trích xuất và kết hợp chuỗi dữ liệu trên Google Sheets

Trong thực tế vận hành doanh nghiệp, dữ liệu trích xuất từ phần mềm ERP, sàn thương mại điện tử hay đơn vị giao vận hiếm khi được tách sẵn đúng các cột mà người phân tích mong muốn. Khi phải đối mặt với hàng chục nghìn dòng dữ liệu gộp (mã SKU tổng hợp, họ tên dính liền số điện thoại, địa chỉ gộp chung tỉnh thành), nhân sự thiếu kỹ năng xử lý chuỗi thường rơi vào tình trạng phải sao chép thủ công hoặc từ bỏ việc phân tích ở cấp độ chi tiết.

Việc không bóc tách được dữ liệu gộp làm doanh nghiệp mất đi tầm nhìn ở tầng tác nghiệp cốt lõi. Một hãng giày có thể biết tổng số đôi giày Hunter bán được tăng trưởng tốt, nhưng lại không nhận ra mình đang tồn kho ứ đọng cỡ 39 và 44 trong khi liên tục cháy hàng cỡ 41 và 42 ở khu vực miền Nam, gây đọng vốn lưu động và đánh mất doanh số ngay trong mùa cao điểm.

### 3.1. Phân tách dữ liệu bằng Split text to columns và hàm SPLIT

Khi dữ liệu trong một ô được ngăn cách rõ ràng bởi một **ký tự phân cách (Delimiter)** như dấu phẩy (`,`), dấu gạch ngang (`-`), dấu gạch chéo (`/`) hoặc khoảng trắng, Google Sheets cung cấp hai công cụ tách nhanh:

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #7C3AED; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="3" x2="12" y2="21"></line><polyline points="8 8 4 12 8 16"></polyline><polyline points="16 8 20 12 16 16"></polyline></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">So Sánh 2 Công Cụ Tách Cột Theo Ký Tự Phân Cách</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="12" y1="3" x2="12" y2="21"></line></svg>
        1. SPLIT TEXT TO COLUMNS (CÔNG CỤ TĨNH)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Data → Split text to columns</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Tách trực tiếp một lần thành giá trị cố định, không để lại công thức nên bảng tính nhẹ.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Phù hợp khi:</strong> Xử lý tệp dữ liệu lịch sử chốt cố định; bắt buộc phải chèn đủ cột trống bên phải trước khi tách.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path></svg>
        2. HÀM =SPLIT() (CÔNG THỨC ĐỘNG)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">=SPLIT(text, delimiter)</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Tự động cập nhật kết quả tách sang các cột kế bên mỗi khi dữ liệu gốc thay đổi hoặc thêm dòng mới.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Phù hợp khi:</strong> Xây dựng mẫu báo cáo định kỳ chạy hàng tuần/tháng, bảo toàn nguyên vẹn cột dữ liệu gốc.</p>
    </div>
  </div>
</div>

**Hai hành vi kỹ thuật cần đặc biệt lưu ý khi dùng hàm `SPLIT`:**
1. **Tự động ép kiểu sang Số và làm mất số `0` ở đầu:** Khi tách chuỗi có phần thuần số như mã mẫu `"004400"` hoặc số điện thoại `"0912345678"`, `SPLIT` sẽ tự chuyển thành kiểu Number (`4400`, `912345678`). Với mã định danh cần giữ nguyên số `0` đầu, hãy dùng `LEFT`/`MID`/`RIGHT` để tách dưới dạng Text, hoặc bọc hàm `TEXT(..., "000000")`.
2. **Giữ lại khoảng trắng thừa sau dấu phân cách:** Khi tách địa chỉ như `"125 Nguyễn Trãi, Quận 5, TP. Hồ Chí Minh"` theo dấu phẩy `","`, các phần tử phía sau vẫn mang khoảng trắng đầu (`" Quận 5"`, `" TP. Hồ Chí Minh"`), khiến bộ lọc hoặc Pivot Table gom sai nhóm. Cách xử lý chuẩn là áp dụng `TRIM` cho từng cột kết quả sau khi tách (hoặc bọc `=ARRAYFORMULA(TRIM(SPLIT(A2, ",")))` — *tham khảo mở rộng*).

### 3.2. Trích xuất theo vị trí ký tự bằng LEFT, RIGHT, MID và kết hợp cột bằng &, CONCATENATE (mở rộng: TEXTJOIN)

Khi một chuỗi mã không có ký tự phân cách (ví dụ `HSM004400`), hoặc khi bạn chỉ cần lấy đúng một phần cố định bên trái, bên phải hay ở giữa mà không muốn tách tràn sang nhiều cột thừa, bộ ba hàm trích xuất ký tự là lựa chọn tối ưu. Ngược lại, khi cần tạo **Khóa ghép duy nhất (Composite Key)** hoặc nhãn sản phẩm đầy đủ từ nhiều cột rời, bạn sử dụng nhóm hàm kết hợp chuỗi:

<div class="overflow-x-auto">

| Nhóm hàm | Hàm / Toán tử | Cú pháp chuẩn | Ví dụ minh họa (Ô `A2` = `"HSM004400-TRG-42"`) | Kết quả trả về |
| :--- | :--- | :--- | :--- | :--- |
| **Tách cột** | **`SPLIT`** | `=SPLIT(text, delimiter)` | `=SPLIT(A2, "-")` | 3 ô ngang: `HSM004400` \| `TRG` \| `42` |
| **Trích trái** | **`LEFT`** | `=LEFT(string, [num_chars])` | `=LEFT(A2, 2)` | `HS` (Mã dòng Hunter Street) |
| **Trích phải** | **`RIGHT`** | `=RIGHT(string, [num_chars])` | `=RIGHT(A2, 2)` | `42` (Cỡ giày) |
| **Trích giữa** | **`MID`** | `=MID(string, start_at, length)` | `=MID(A2, 3, 1)` | `M` (Mã giới tính Nam) |
| **Ghép ngắn** | **Toán tử `&`** | `=B2 & "-" & C2` | `="HS" & "-" & "42"` | `HS-42` |
| **Ghép cơ bản** | **`CONCATENATE`** | `=CONCATENATE(str1, str2, ...)` | `=CONCATENATE(B2, " - Size ", D2)` | `HSM004400 - Size 42` |
| **Ghép nâng cao (tham khảo mở rộng)** | **`TEXTJOIN`** | `=TEXTJOIN(delimiter, ignore_empty, range)` | `=TEXTJOIN(" | ", TRUE, B2:D2)` | `HSM004400 | TRG | 42` (tự bỏ qua ô trống) |

</div>

**Tham khảo mở rộng — Điểm mạnh của `TEXTJOIN` so với `&` và `CONCATENATE`:** Khi ghép nhiều cột có thể chứa ô trống (như ghép Số nhà, Phường, Quận, Tỉnh), toán tử `&` và `CONCATENATE` sẽ tạo ra các dấu phẩy thừa xấu xí (`", , Quận 5, TP.HCM"`). Trong khi đó, đặt tham số `ignore_empty = TRUE` trong `=TEXTJOIN(", ", TRUE, B2:E2)` sẽ tự động bỏ qua các ô trống và chỉ chèn dấu phẩy giữa những ô có dữ liệu.

### 3.3. Quy trình chung lựa chọn kỹ thuật tách và ghép dữ liệu (Standard General Workflow)

```mermaid
flowchart TD
    A["Nhận cột dữ liệu gộp (Composite Column)"] --> B{"Có ký tự phân cách rõ ràng (dấu phẩy, gạch ngang)?"}
    B -->|"Có"| C{"Dữ liệu có cập nhật định kỳ không?"}
    C -->|"Dữ liệu tĩnh 1 lần"| D["Chèn cột trống bên phải & dùng Split text to columns"]
    C -->|"Cập nhật liên tục"| E["Dùng hàm =SPLIT(text, delimiter) sang vùng cột mới"]
    B -->|"Không (Mã viết liền cố định độ dài)"| F["Dùng LEFT / MID / RIGHT để trích đúng vị trí ký tự"]
    D --> G["Tạo khóa ghép (nếu cần) bằng &, CONCATENATE (hoặc TEXTJOIN tham khảo mở rộng)"]
    E --> G
    F --> G
```

## 4. Bóc tách mã SKU và địa chỉ giao hàng phục vụ kế hoạch sản xuất Tết 2025 tại Biti's Hunter

Áp dụng quy trình tách – trích xuất – kết hợp chuỗi cho 36.000 dòng dữ liệu đơn hàng của Biti's Hunter, đội ngũ phân tích đã mở khóa toàn bộ thông tin chi tiết bị ẩn trong cột `Ma_SKU_Chi_Tiet` và cột `Dia_Chi_Giao` chỉ trong vài phút:

1. **Bước 1 – Tách nhóm thuộc tính chính của SKU bằng hàm `SPLIT`:** Tại cột `G2`, nhóm nhập công thức `=SPLIT(B2, "-")` (với `B2` chứa `"HSM004400-TRG-42"`). Google Sheets tự động tách thành ba cột sạch: Cột `G` (`Ma_Mau_Goc` = `HSM004400`), Cột `H` (`Ma_Mau_Sac` = `TRG`) và Cột `I` (`Co_Giay` = `42`). Vì bảng đơn hàng tiếp tục nhận dữ liệu mới mỗi tuần, việc dùng hàm `SPLIT` giúp các dòng mới tự động được tách mà không cần thao tác lại.
2. **Bước 2 – Bóc tách sâu dòng sản phẩm và giới tính bằng `LEFT` và `MID`:** Từ cột `G2` (`HSM004400`) không có dấu ngăn cách, nhóm dùng:
   - `=LEFT(G2, 2)` để tách **Mã dòng sản phẩm** (`HS` = Hunter Street, `HX` = Hunter X, `HC` = Hunter Core).
   - `=MID(G2, 3, 1)` để tách **Mã giới tính** (`M` = Nam, `W` = Nữ, `U` = Unisex).
   - `=RIGHT(G2, 6)` để giữ riêng **Mã thiết kế mẫu** (`004400`).
3. **Bước 3 – Tách địa chỉ giao hàng bằng `Split text to columns` kết hợp `TRIM`:** Trên bản sao tệp chốt Quý 3, nhóm chèn 3 cột trống bên phải cột `Dia_Chi_Giao`, chọn cột địa chỉ và vào `Data → Split text to columns` với ký tự phân cách là dấu phẩy (`,`), sau đó chạy `Data → Data cleanup → Trim whitespace` (hoặc bọc `=ARRAYFORMULA(TRIM(SPLIT(A2, ",")))` — *tham khảo mở rộng*) để xóa sạch khoảng trắng đứng đầu ở cột `Quan_Huyen` và `Tinh_Thanh`.
4. **Bước 4 – Tạo khóa ghép quản trị tồn kho bằng toán tử `&` (hoặc `TEXTJOIN` tham khảo mở rộng):** Để ghép nối bảng bán hàng với bảng định mức tồn kho của nhà máy theo đúng cấp độ mẫu – màu – cỡ, nhóm tạo cột `Khoa_Ton_Kho` bằng công thức `=J2 & "-" & K2 & "-" & H2 & "-" & I2` (hoặc `=TEXTJOIN("-", TRUE, J2, K2, H2, I2)` — *tham khảo mở rộng*) cho ra định dạng thống nhất `HS-M-TRG-42`. Kết quả phân tích sau khi tách cột chỉ rõ 68% doanh số dòng Hunter Street Nam tại khu vực phía Nam tập trung ở ba cỡ `40`, `41`, `42` và hai màu Trắng (`TRG`), Đen (`DEN`), giúp nhà máy Biti's điều chỉnh tỷ lệ phân bổ khuôn cỡ cho lô hàng Tết 2025.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi tách và trích xuất cột dữ liệu trên Google Sheets, người dùng cần đề phòng những lỗi thao tác sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Lỗi nghiêm trọng nhất khi dùng <code>Split text to columns</code> là quên chèn sẵn cột trống ở bên phải, khiến dữ liệu vừa tách ghi đè và xóa mất nội dung của các cột kế bên. Với hàm <code>=SPLIT()</code>, nếu có dữ liệu chắn ngang ở các ô bên phải, công thức sẽ trả về lỗi tràn mảng <code>#REF!</code>. Ngoài ra, khi tách địa chỉ khách hàng nhập tự do có số lượng dấu phẩy không đều giữa các dòng (có dòng 2 dấu phẩy, có dòng 4 dấu phẩy), cột Tỉnh/Thành sau khi tách sẽ bị lệch hàng không thẳng cột.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để thao tác tách – ghép chuỗi luôn chuẩn xác và không làm hỏng dữ liệu liền kề, chuyên viên nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn kiểm tra số lượng ký tự phân cách tối đa trong cột trước khi tách và chèn dư tối thiểu 1–2 cột trống bên phải (hoặc thực hiện hàm <code>SPLIT</code> ở cuối bảng tính). Khi dùng <code>LEFT</code>, <code>RIGHT</code>, <code>MID</code> để tách phần số (như cỡ giày <code>"42"</code>), nhớ rằng kết quả trả về mặc định là kiểu Văn bản (Text); nếu cần so sánh số học, hãy bọc thêm hàm <code>VALUE()</code>. Khi ghép các trường có khả năng bị trống, có thể tham khảo mở rộng hàm <code>TEXTJOIN(..., TRUE, ...)</code> thay cho <code>CONCATENATE</code>.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="3" x2="12" y2="21"></line><polyline points="8 8 4 12 8 16"></polyline><polyline points="16 8 20 12 16 16"></polyline></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tách theo Delimiter</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Dùng <code>Split text to columns</code> cho dữ liệu tĩnh một lần và hàm <code>=SPLIT()</code> cho bảng tính cập nhật tự động định kỳ.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="3"></circle><circle cx="6" cy="18" r="3"></circle><line x1="20" y1="4" x2="8.12" y2="15.88"></line><line x1="14.47" y1="14.48" x2="20" y2="20"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Trích xuất LEFT, RIGHT, MID</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Cắt chính xác từng thành phần trong chuỗi mã viết liền có độ dài cố định như mã dòng sản phẩm, giới tính và kích cỡ.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Kết hợp &amp;, CONCATENATE</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tạo khóa ghép chuẩn hóa từ nhiều cột riêng biệt bằng toán tử <code>&amp;</code> hoặc <code>CONCATENATE</code> (tham khảo mở rộng: <code>TEXTJOIN</code> để tự bỏ qua ô trống).</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Google Docs Editors Help. (2024). *Split text, remove duplicates, or trim whitespace — SPLIT, LEFT, RIGHT, MID, TEXTJOIN*. Google LLC.
2. Alexander, M., Kusleika, R., & Walkenbach, J. (2022). *Excel Formulas and Functions* (7th ed.). John Wiley & Sons.
3. Wickham, H. (2014). Tidy data. *Journal of Statistical Software*, 59(10), 1–23.
4. Winston, W. L. (2021). *Microsoft Excel Data Analysis and Business Modeling* (7th ed.). Microsoft Press.
