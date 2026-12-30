# Lesson 1: Các thành phần trong tổ chức dữ liệu

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Trình bày tổng quan về giao diện, vai trò và lợi thế cộng tác của Google Sheets trong phân tích dữ liệu kinh doanh.
- Phân biệt chính xác các thành phần cơ bản của một bảng dữ liệu chuẩn gồm Bản ghi (<dfn title="Bản ghi - một hàng ngang trong bảng dữ liệu biểu diễn một đối tượng hoặc sự kiện giao dịch duy nhất.">Record</dfn>), Trường thông tin (<dfn title="Trường dữ liệu - một cột dọc trong bảng dữ liệu đại diện cho một thuộc tính đặc trưng cụ thể.">Field</dfn>) và Dòng tiêu đề (<dfn title="Dòng tiêu đề - hàng đầu tiên trong bảng tính chứa tên gọi định danh cho từng trường dữ liệu.">Header</dfn>).
- Nhận diện và áp dụng đúng bốn kiểu dữ liệu cốt lõi trong Google Sheets: Văn bản (Text), Số (Number), Ngày/Giờ (Date/Time) và Luận lý (Boolean), đồng thời phân biệt với các định dạng hiển thị số như Tiền tệ (Currency) và Phần trăm (Percent).
- Áp dụng bốn nguyên tắc tổ chức bảng tính sạch theo **Broman & Woo (2018)** (và phân biệt rõ với ba nguyên tắc <dfn title="Dữ liệu chuẩn hóa - cấu trúc bảng chuẩn mực của Wickham (2014): mỗi biến là một cột, mỗi quan sát là một hàng, mỗi loại đơn vị quan sát là một bảng.">Tidy Data</dfn>) để sẵn sàng cho lọc, tính toán hàm và lập <dfn title="Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích.">Pivot Table</dfn>.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Một ngôi nhà kiên cố bắt đầu từ nền móng vững chắc, và một dự án phân tích dữ liệu thành công bắt đầu từ cấu trúc bảng tính chuẩn mực. Rời bức tranh tổng quan ở Session 1, bài học này sẽ đưa bạn vào không gian thực chiến của Google Sheets để làm chủ từng viên gạch cấu thành: Record, Field, Header và các kiểu dữ liệu cốt lõi.
  </p>
</div>

## 2. Coolmate và bài toán tái cấu trúc sổ theo dõi đơn hàng đa kênh

Trong giai đoạn 2024–2025, Coolmate — thương hiệu thời trang nam trực tiếp đến người tiêu dùng (D2C) tại Việt Nam — xử lý hàng trăm nghìn đơn hàng mỗi tháng thông qua website Coolmate.me, Shopee, Lazada và TikTok Shop. Với mô hình vận hành kho trung tâm tại Hà Nội và TP. Hồ Chí Minh, đội ngũ vận hành và chăm sóc khách hàng thường xuyên làm việc chung trên Google Sheets để theo dõi đơn đổi trả 60 ngày và hiệu suất các dòng sản phẩm chủ lực như áo thun Cotton Compact, quần short thể thao và đồ lót nam.

Tuy nhiên, vào đợt siêu khuyến mãi tháng 11/2024, nhóm vận hành gặp bế tắc khi ghép bốn trang tính theo dõi đơn hàng do bốn nhân sự phụ trách từng kênh gửi về. Một tệp được trình bày theo kiểu báo cáo in ấn: có hai dòng tiêu đề gộp ô (Merged Cells) cho từng nhóm sản phẩm, xen kẽ các dòng trống ngăn cách giữa các tuần, có dòng tổng cộng nằm ngay giữa bảng và cột giá trị đơn hàng vừa ghi số vừa ghi thêm chữ "VNĐ". Khi trưởng nhóm dữ liệu cố gắng lọc đơn theo kho giao hàng hoặc tạo Pivot Table trên Google Sheets, toàn bộ công cụ báo lỗi và cho ra kết quả sai lệch.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Cấu trúc bảng dữ liệu chuẩn và kiểu dữ liệu trong Google Sheets

Khi làm việc với bảng tính mỗi ngày, nhiều nhân sự văn phòng có thói quen trình bày dữ liệu sao cho "đẹp mắt khi in" bằng cách gộp ô tiêu đề, chèn dòng trống chia cụm hoặc viết ghi chú tùy tiện ngay trong cột số liệu. Thói quen này đặt chuyên viên phân tích vào áp lực tác nghiệp rất lớn: thay vì tập trung tìm nguyên nhân biến động đơn hàng, họ mất hàng giờ đồng hồ để tách ô thủ công, xóa dòng trống và sửa lại định dạng trước khi chạy được một công thức cộng đơn giản.

Về mặt kinh doanh, một bảng dữ liệu tổ chức thiếu chuẩn mực khiến các hàm thống kê tự động bỏ sót bản ghi hoặc cộng trùng dòng tổng phụ, làm sai lệch báo cáo doanh thu và tỷ lệ đổi trả giữa các kênh bán hàng. Nếu đội ngũ quản lý dựa vào những con số bị méo mó đó để nhập thêm hàng tồn kho hoặc cắt giảm ngân sách một kênh đang hiệu quả, doanh nghiệp sẽ chịu tổn thất trực tiếp về dòng tiền và tốc độ xoay vòng hàng hóa.

### 3.1. Tổng quan về Google Sheets trong phân tích dữ liệu

**Google Sheets** là ứng dụng bảng tính trực tuyến chạy trên nền tảng đám mây thuộc hệ sinh thái Google Workspace. Trong các doanh nghiệp thương mại điện tử và đội ngũ phân tích dữ liệu nền tảng, Google Sheets được ưa chuộng nhờ bốn ưu thế thực tiễn: (1) cộng tác thời gian thực giữa nhiều bộ phận trên cùng một tệp duy nhất; (2) tự động lưu lịch sử phiên bản (Version History) giúp khôi phục dữ liệu khi thao tác nhầm; (3) hệ thống hàm xử lý văn bản, ngày tháng, điều kiện và Pivot Table đầy đủ cho tập dữ liệu vừa và nhỏ; và (4) kết nối trực tiếp với Google Forms và Looker Studio để cập nhật báo cáo tự động.

### 3.2. Các thành phần cốt lõi của một bảng dữ liệu

Mọi bảng dữ liệu phục vụ phân tích (khác với bảng báo cáo trình bày) đều được cấu thành từ ba thành phần cơ bản:
- **Dòng tiêu đề (Header):** Là **dòng đầu tiên duy nhất** của bảng, chứa tên của từng cột. Tên tiêu đề cần ngắn gọn, rõ nghĩa, không trùng lặp và không gộp ô (ví dụ: `Ma_Don`, `Ngay_Dat`, `Kenh_Ban`, `Doanh_Thu`).
- **Trường thông tin (Field / Column):** Là mỗi cột dọc trong bảng, đại diện cho **một thuộc tính duy nhất** của đối tượng quan sát. Toàn bộ các ô trong cùng một cột phải mang cùng một ý nghĩa và cùng một kiểu dữ liệu.
- **Bản ghi (Record / Row):** Là mỗi hàng ngang bên dưới dòng tiêu đề, đại diện cho **một đối tượng hoặc một sự kiện đơn lẻ** (ví dụ: một đơn hàng cụ thể hoặc một dòng sản phẩm trong hóa đơn).

### 3.3. Bốn kiểu dữ liệu cơ bản và định dạng hiển thị số trong Google Sheets

Google Sheets nhận diện và xử lý phép tính khác nhau tùy thuộc vào kiểu dữ liệu lưu trong từng ô. Việc phân biệt sai kiểu dữ liệu (như lưu số dưới dạng văn bản) là nguyên nhân hàng đầu khiến các hàm `SUM`, `AVERAGE` hoặc sắp xếp theo ngày bị sai kết quả. Về bản chất lưu trữ, Google Sheets có **4 kiểu dữ liệu cốt lõi**:

<div class="overflow-x-auto">

| Kiểu dữ liệu cốt lõi | Cách Google Sheets căn lề mặc định | Ví dụ chuẩn trên Google Sheets | Mục đích sử dụng chính |
| :--- | :--- | :--- | :--- |
| **Văn bản (Text / String)** | Căn lề trái | `CM-202501`, `Shopee`, `Áo thun Cotton` | Lưu mã định danh, tên sản phẩm, địa chỉ, trạng thái đơn |
| **Số (Number)** | Căn lề phải | `2`, `1500`, `299000`, `0.15` | Lưu số lượng, giá bán, doanh thu, tỷ lệ để thực hiện phép tính |
| **Ngày / Giờ (Date / Time)** | Căn lề phải | `2024-11-11`, `11/11/2024 14:30:00` | Lưu mốc đặt hàng, ngày giao; bản chất là số thứ tự liên tục để trừ ngày |
| **Luận lý (Boolean)** | Căn giữa | `TRUE`, `FALSE` | Biểu diễn trạng thái nhị phân (đã giao/chưa giao, có đổi trả/không) |

</div>

**Định dạng hiển thị số (Number Display Formats):** Các dạng phổ biến như **Tiền tệ (Currency)** (ví dụ `299000` hiển thị thành `299.000 ₫`), **Phần trăm (Percent)** (ví dụ `0.15` hiển thị thành `15%`) hay **Custom Number Format** thực chất chỉ là lớp định dạng hiển thị bên ngoài của kiểu **Số (Number)**. Dữ liệu gốc trong ô vẫn là con số thuần nên mọi phép cộng, nhân, chia vẫn hoạt động chính xác.

*Lưu ý kỹ thuật:* Trong Google Sheets, bạn có thể kiểm tra nhanh kiểu dữ liệu bằng cách quan sát lề ô mặc định (khi chưa chỉnh căn lề thủ công) hoặc dùng hàm `=ISNUMBER(B2)`, `=ISTEXT(B2)`, `=ISDATE(C2)` để xác nhận ô có đúng kiểu mong muốn hay không.

### 3.4. Nguyên tắc tổ chức bảng tính phục vụ phân tích (Broman & Woo, 2018)

Trong khoa học dữ liệu, chuẩn <dfn title="Dữ liệu chuẩn hóa - mô hình của Hadley Wickham (2014) gồm 3 nguyên tắc: mỗi biến là một cột, mỗi quan sát là một hàng, mỗi loại đơn vị quan sát là một bảng.">**Tidy Data**</dfn> của Hadley Wickham (2014) xác lập ba nguyên tắc nền tảng về cấu trúc dữ liệu: (1) mỗi biến là một cột, (2) mỗi quan sát là một dòng và (3) mỗi loại đơn vị quan sát là một bảng. Khi chuyển hóa lý thuyết đó vào môi trường bảng tính thực tế như Google Sheets/Excel, **Broman & Woo (2018)** đề xuất **4 nguyên tắc tổ chức bảng tính thực hành** bắt buộc phải tuân thủ:

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #2563EB; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="3" y1="9" x2="21" y2="9"></line><line x1="9" y1="21" x2="9" y2="9"></line></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">4 Nguyên Tắc Tổ Chức Bảng Tính Chuẩn (Broman &amp; Woo, 2018)</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #FFF1F2; border: 1.5px solid #FECDD3; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #DC2626; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
        1. DUY NHẤT 1 DÒNG TIÊU ĐỀ
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #DC2626; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Chuẩn hóa Header</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Toàn bộ tên cột nằm gọn trên dòng 1, không chia tiêu đề nhiều tầng.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Giúp bộ lọc Filter và Pivot Table nhận diện chính xác từng trường dữ liệu.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
        2. KHÔNG GỘP Ô (NO MERGED CELLS)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Cấu trúc phẳng 1-1</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Mỗi ô chỉ chứa đúng một giá trị nguyên tử, lặp lại giá trị nhóm ở từng dòng.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Tránh đứt gãy vùng chọn khi sắp xếp (Sort) hoặc sao chép công thức hàng loạt.</p>
    </div>
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg>
        3. KHÔNG DÒNG TRỐNG &amp; TỔNG PHỤ XEN GIỮA
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Liên tục bản ghi</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Không chèn dòng trống phân cách tuần hay dòng "Tổng cộng" xen vào giữa bảng.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Ngăn chặn lỗi cộng gấp đôi doanh thu và lỗi ngắt quãng vùng dữ liệu tự động.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>
        4. MỖI CỘT MỘT KIỂU DỮ LIỆU THỐNG NHẤT
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đồng nhất kiểu</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Cột tiền tệ chỉ lưu số thuần và định dạng hiển thị, không gõ tay chữ "VNĐ" vào ô.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác động:</strong> Đảm bảo mọi phép cộng, trung bình và so sánh lớn hơn/nhỏ hơn hoạt động chuẩn xác.</p>
    </div>
  </div>
</div>

### 3.5. Quy trình chung chuẩn hóa cấu trúc bảng dữ liệu (Standard General Workflow)

Khi tiếp nhận một bảng tính thiết kế theo kiểu báo cáo thủ công từ bất kỳ phòng ban nào, chuyên viên phân tích thực hiện quy trình chuẩn hóa cấu trúc gồm 4 bước sau:

```mermaid
flowchart LR
    A["Bước 1: Tạo bản sao (Sheet Clean)"] --> B["Bước 2: Bỏ gộp ô & Rút gọn 1 Header"]
    B --> C["Bước 3: Xóa dòng trống & Dòng tổng phụ"]
    C --> D["Bước 4: Chuẩn hóa kiểu dữ liệu, Freeze Row 1 & Kiểm tra Filter"]
```

1. **Bước 1 – Nhân bản trang tính gốc:** Giữ nguyên sheet dữ liệu đầu vào (`Raw_Data`), tạo bản sao (`Structured_Data`) để thao tác.
2. **Bước 2 – Phẳng hóa tiêu đề và bỏ toàn bộ ô gộp:** Quét toàn bảng, chọn *Format → Merge cells → Unmerge*, điền đầy đủ giá trị bị trống sau khi tách ô và rút gọn dòng tiêu đề về duy nhất dòng số 1.
3. **Bước 3 – Loại bỏ dòng nhiễu cấu trúc:** Xóa các dòng tiêu đề báo cáo phía trên bảng, các dòng trống xen giữa và toàn bộ dòng tổng phụ (*Subtotal/Total*) nằm trong thân bảng.
4. **Bước 4 – Thiết lập kiểu dữ liệu chuẩn và cố định Header:** Áp dụng đúng định dạng `Number`, `Currency`, `Date` hoặc `Plain text` (với mã số có số 0 ở đầu như số điện thoại) cho từng cột, sau đó cố định dòng 1 (*View → Freeze → 1 row*) để dễ theo dõi khi cuộn dữ liệu.

## 4. Tái cấu trúc bảng đơn hàng đa kênh theo nguyên tắc bảng tính chuẩn tại Coolmate

Áp dụng quy trình 4 bước cho tập bảng tính đợt khuyến mãi tháng 11/2024 của Coolmate, nhóm phân tích chuyển đổi bốn trang tính báo cáo rời rạc thành một bảng dữ liệu phẳng hợp nhất (`Coolmate_Orders_Clean`) gồm 10 cột chuẩn duy nhất trên dòng 1: `Ma_Don`, `Ngay_Dat`, `Kenh_Ban`, `Kho_Xuat`, `Nhom_San_Pham`, `So_Luong`, `Gia_Tri_Don`, `Phi_Van_Chuyen`, `Da_Giao`, `Yeu_Cau_Doi_Tra`.

Trước khi tái cấu trúc, mỗi bảng của nhân sự kênh có hai dòng tiêu đề gộp ô cho cột "Doanh thu (Shopee / Web)", dòng tổng cuối mỗi tuần và ô tiền tệ gõ tay `"349.000 VNĐ"`. Sau khi chuẩn hóa *(trích xuất 7/10 cột tiêu biểu; 3 cột còn lại gồm `Nhom_San_Pham`, `Phi_Van_Chuyen`, `Da_Giao` được tổ chức theo cùng nguyên tắc)*:

<div class="overflow-x-auto">

| Ma_Don (Text) | Ngay_Dat (Date) | Kenh_Ban (Text) | Kho_Xuat (Text) | So_Luong (Number) | Gia_Tri_Don (Number - Currency) | Yeu_Cau_Doi_Tra (Boolean) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| `CM2411001` | `2024-11-11` | `Website` | `Kho HN` | `3` | `597.000 ₫` | `FALSE` |
| `CM2411002` | `2024-11-11` | `Shopee` | `Kho HCM` | `2` | `358.000 ₫` | `TRUE` |
| `CM2411003` | `2024-11-12` | `TikTok Shop` | `Kho HCM` | `1` | `249.000 ₫` | `FALSE` |

</div>

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

Ngay khi đưa bảng về cấu trúc phẳng với đúng bốn kiểu dữ liệu cốt lõi (Text cho mã đơn và kênh bán, Date cho ngày đặt, Number cho số lượng và giá trị đơn áp dụng định dạng hiển thị tiền tệ, Boolean cho trạng thái đổi trả), trưởng nhóm dữ liệu Coolmate chỉ mất chưa đầy 3 phút để gộp hơn 48.000 đơn hàng của cả bốn kênh vào một trang tính duy nhất, bật bộ lọc và tạo Pivot Table đo lường chính xác tỷ lệ đổi trả theo từng kho và từng dòng sản phẩm.

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi thiết kế bảng dữ liệu trên Google Sheets, người mới thường vướng phải các lỗi cấu trúc sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Lỗi phổ biến nhất là trộn lẫn giữa "bảng lưu trữ dữ liệu" (Data Table) và "bảng trình bày báo cáo" (Report Table) bằng cách gộp ô, tô màu để phân loại thay vì tạo một cột danh mục riêng (ví dụ: tô màu vàng cho đơn ưu tiên thay vì thêm cột <code>Muc_Uu_Tien</code>). Google Sheets không thể lọc hay tính tổng theo màu ô bằng hàm tiêu chuẩn. Ngoài ra, việc nhập số điện thoại hoặc mã sản phẩm bắt đầu bằng số 0 ở định dạng Number sẽ khiến hệ thống tự động xóa mất số 0 ở đầu.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để đảm bảo bảng dữ liệu luôn sạch cấu trúc và dễ mở rộng trong suốt quá trình vận hành, đội ngũ nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Tách biệt hoàn toàn trang tính lưu dữ liệu phẳng (chuẩn Tidy Data) với trang tính trình bày báo cáo tổng hợp. Thiết lập định dạng <code>Plain text</code> trước khi nhập các mã định danh hoặc số điện thoại để giữ nguyên số 0 đầu dòng; sử dụng tính năng định dạng hiển thị (Custom Number Format) cho đơn vị tiền tệ thay vì gõ chữ kèm số. Đồng thời, ghi chú rõ tên cột không dấu hoặc viết thống nhất ngay từ đầu để các hàm và biểu đồ hoạt động ổn định.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="3" y1="9" x2="21" y2="9"></line><line x1="9" y1="21" x2="9" y2="9"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3 Thành phần Bảng chuẩn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Mọi bảng phân tích đều gồm 1 dòng tiêu đề (Header), các cột thuộc tính (Field) và các hàng bản ghi đơn lẻ (Record).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 7 4 4 20 4 20 7"></polyline><line x1="9" y1="20" x2="15" y2="20"></line><line x1="12" y1="4" x2="12" y2="20"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4 Kiểu dữ liệu &amp; Định dạng số</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Phân biệt đúng 4 kiểu cốt lõi (Text, Number, Date/Time, Boolean) với định dạng hiển thị số (Currency, Percent) để tính toán chính xác.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Nguyên tắc Bảng tính Chuẩn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Theo Broman &amp; Woo (2018): 1 dòng Header, không gộp ô, không dòng trống hay tổng phụ xen giữa và đồng nhất kiểu dữ liệu theo từng cột.</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Wickham, H. (2014). Tidy data. *Journal of Statistical Software*, 59(10), 1–23.
2. Google Workspace Learning Center. (2024). *Google Sheets training and help — Format numbers in a spreadsheet*. Google LLC.
3. Broman, K. W., & Woo, K. H. (2018). Data organization in spreadsheets. *The American Statistician*, 72(1), 2–10.
4. Winston, W. L. (2021). *Microsoft Excel Data Analysis and Business Modeling* (7th ed.). Microsoft Press.
