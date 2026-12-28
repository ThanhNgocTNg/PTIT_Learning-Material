# Lesson 1: Bảng tổng hợp trong Google Sheet/Excel (<dfn title="Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích.">Pivot Table</dfn>)

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:

- Trình bày khái niệm, cơ chế xoay trục và giá trị ứng dụng của <dfn title="Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích.">**Pivot Table**</dfn> trong phân tích dữ liệu kinh doanh.
- Phân biệt chức năng bốn khu vực cốt lõi gồm **Rows**, **Columns**, **Values** và **Filters** trong Pivot Table Editor.
- Lựa chọn đúng phương thức tổng hợp (`Summarize by`: `SUM`, `COUNTA`, `COUNTUNIQUE`, `AVERAGE`, `MAX/MIN`) và phân biệt với chế độ hiển thị tỷ trọng (`Show as`: `% of row`, `% of column`, `% of grand total`).
- Vận dụng quy trình chuẩn để khởi tạo bảng tổng hợp, kiểm định độ chính xác bằng cách đối chiếu `Grand Total` với dữ liệu nguồn và diễn giải nhận định cơ bản phục vụ quyết định kinh doanh.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Từ tập dữ liệu đã được tổ chức phẳng và làm sạch ở các buổi học trước, bước tiếp theo là tổng hợp và phân nhóm theo nhiều chiều. Nếu viết hàng chục hàm SUMIFS thủ công khiến bảng tính nặng nề và dễ sai sót, thì Pivot Table giúp bạn xoay trục và tổng hợp hàng vạn dòng dữ liệu chỉ sau vài cú kéo thả. Khởi đầu Session 9, bài học này sẽ giúp bạn giải mã cấu trúc 4 khu vực then chốt của Pivot Table.
  </p>
</div>

## 2. Vinamilk và áp lực tổng hợp dữ liệu phân phối đa vùng trên toàn quốc

Giai đoạn 2023–2025, Công ty Cổ phần Sữa Việt Nam (**Vinamilk**) vận hành hơn 200.000 điểm bán lẻ truyền thống (<dfn title="General Trade - kênh bán hàng truyền thống gồm tạp hóa, chợ và đại lý nhỏ lẻ.">GT</dfn>), hàng nghìn siêu thị hiện đại (<dfn title="Modern Trade - kênh bán hàng hiện đại gồm siêu thị, đại siêu thị và cửa hàng tiện lợi.">MT</dfn>), cùng hệ thống cửa hàng Giấc Mơ Sữa Việt và kênh thương mại điện tử. Mỗi tuần, hệ thống quản lý phân phối (<dfn title="Distribution Management System - phần mềm quản lý nhà phân phối, đơn hàng và điểm bán.">DMS</dfn>) xuất ra hơn 18.450 dòng giao dịch sạch trải dài bốn vùng gồm Miền Bắc, Miền Trung, Miền Nam và Đồng bằng Sông Cửu Long (ĐBSCL).

Trước cuộc họp điều phối hàng tồn kho sáng thứ Hai, phòng Kinh doanh cần tổng hợp nhanh doanh thu thuần, số điểm bán phát sinh đơn và tỷ trọng từng kênh tại từng vùng. Nếu chuyên viên tiếp tục viết hàng chục công thức <dfn title="Hàm tính tổng các ô trong một dải thỏa mãn đồng thời nhiều điều kiện định trước.">`SUMIFS`</dfn> và `COUNTIFS` thủ công, chỉ một yêu cầu đổi góc nhìn sang nhóm ngành hàng cũng buộc cả nhóm phải sửa lại toàn bộ bảng tính từ đầu. Vinamilk cần một phương pháp gom nhóm và xoay chiều tự động, chính xác chỉ trong vài phút.

## 3. Khái niệm, cấu trúc và cơ chế vận hành của Pivot Table

Khi chưa làm chủ bảng tổng hợp tự động, nhân sự phân tích chịu áp lực rất lớn mỗi kỳ chốt báo cáo tuần hoặc tháng. Việc viết lặp lại công thức điều kiện trên hàng chục nghìn dòng dữ liệu vừa làm chậm tệp tính toán, vừa dễ phát sinh lỗi lệch vùng tham chiếu, quên khóa địa chỉ tuyệt đối `$` hoặc bỏ sót danh mục mới xuất hiện. Mỗi khi cấp quản lý yêu cầu đổi lát cắt báo cáo, chuyên viên rơi vào thế bị động và tốn nhiều giờ dựng lại bảng.

Về mặt kinh doanh, độ trễ báo cáo và sai sót công thức trực tiếp gây rủi ro ra quyết định. Cộng thiếu vài trăm đơn hàng ở kênh siêu thị hoặc đếm trùng mã khách hàng sẽ làm sai lệch đánh giá sức mua từng vùng, dẫn đến phân bổ ngân sách khuyến mãi lệch trọng tâm, dư thừa tồn kho nơi bán chậm và đứt hàng tại điểm bán chủ lực.

### 3.1. Khái niệm và bốn khu vực cốt lõi của Pivot Table

**Pivot Table (Bảng tổng hợp đa chiều)** là công cụ tích hợp trong Google Sheets và Excel giúp tự động phân loại, gom nhóm, tính toán và xoay chiều bảng dữ liệu phẳng quy mô lớn thành bảng tóm tắt cô đọng mà không cần viết công thức lặp thủ công, đồng thời giữ nguyên vẹn dữ liệu nguồn (Winston, 2021; Google Workspace Learning Center, 2025).

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #2563EB; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">Cấu trúc 4 Khu vực Cốt lõi của Pivot Table Editor</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px;">
    <div style="background: #FFF1F2; border: 1.5px solid #FECDD3; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #DC2626; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"></line><line x1="8" y1="12" x2="21" y2="12"></line><line x1="8" y1="18" x2="21" y2="18"></line></svg>
        1. ROWS (HÀNG)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #DC2626; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Chiều phân loại dọc</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Bản chất:</strong> Nhóm dữ liệu định tính theo hàng (Khu vực, Ngành hàng, Tháng).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Khuyến nghị trình bày:</strong> Thường đặt trường có nhiều giá trị vào Rows để dễ cuộn dọc, tùy mục đích báo cáo.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"></rect><line x1="9" y1="3" x2="9" y2="21"></line><line x1="15" y1="3" x2="15" y2="21"></line></svg>
        2. COLUMNS (CỘT)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Chiều đối chiếu ngang</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Bản chất:</strong> Tách chiều so sánh thứ hai theo cột (Kênh bán, Quý).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Khuyến nghị trình bày:</strong> Nên chọn trường ít nhóm (2–5 giá trị) để bảng dễ đọc trên một màn hình.</p>
    </div>
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"></line><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
        3. VALUES (GIÁ TRỊ)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Phép tính định lượng</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Bản chất:</strong> Nơi tổng hợp số liệu (Doanh thu, Đơn hàng, Điểm bán).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác nghiệp:</strong> Chọn đúng hàm tổng hợp và chế độ hiển thị phần trăm.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
        4. FILTERS (BỘ LỌC)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Giới hạn phạm vi</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Bản chất:</strong> Lọc tập bản ghi đầu vào áp dụng cho toàn bảng tổng hợp.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác nghiệp:</strong> Loại trừ đơn hủy, hoàn trả hoặc khoanh vùng một kỳ cụ thể.</p>
    </div>
  </div>
</div>

### 3.2. Phân biệt phép tính tổng hợp (`Summarize by`) và chế độ hiển thị (`Show as`)

Trong khu vực `Values`, người phân tích cần phân biệt rõ hai thiết lập độc lập trên Google Sheets (Google Workspace Learning Center, 2025; Alexander & Kusleika, 2022):
- **`Summarize by` (Phép tính tổng hợp):** Quyết định **cách tính toán** giá trị số học từ dữ liệu nguồn (`SUM`, `COUNTA`, `COUNTUNIQUE`, `AVERAGE`, `MAX`, `MIN`). Lưu ý trên Google Sheets, `COUNT` chỉ đếm ô kiểu Số nên khi đếm mã đơn hay mã điểm bán dạng văn bản phải dùng `COUNTA` hoặc `COUNTUNIQUE`.
- **`Show as` (Chế độ hiển thị):** Giữ nguyên phép tính ở trên nhưng thay đổi **cách biểu diễn kết quả** sang dạng phần trăm (`Default` = giá trị gốc, `% of row` = tỷ trọng theo hàng, `% of column` = tỷ trọng theo cột, `% of grand total` = tỷ trọng trên tổng toàn bảng). Khi muốn hiển thị song song cả giá trị tuyệt đối và tỷ trọng phần trăm cho cùng một chỉ tiêu (như `Net_Revenue`), chuyên viên chỉ cần thêm cùng trường đó hai lần vào `Values` và chọn `Show as: Default` cho lần thứ nhất, `Show as: % of grand total` (hoặc `% of row`) cho lần thứ hai.

<div class="overflow-x-auto">

| Nhóm thiết lập | Tùy chọn | Bản chất xử lý | Ứng dụng nghiệp vụ điển hình |
| :--- | :--- | :--- | :--- |
| **Summarize by** | **SUM** | Cộng toàn bộ giá trị số trong nhóm | Tổng doanh thu thuần, sản lượng bán, lợi nhuận gộp |
| **Summarize by** | **COUNTA** | Đếm mọi ô không rỗng (cả văn bản và số) | Tổng số dòng giao dịch hoặc số đơn từ cột `Order_ID` |
| **Summarize by** | **COUNTUNIQUE** | Đếm số giá trị duy nhất không lặp | Số điểm bán hoạt động (`Outlet_ID`) hoặc số SKU có bán |
| **Summarize by** | **AVERAGE** | Trung bình cộng các giá trị trong nhóm | Giá trị đơn hàng trung bình hoặc doanh thu bình quân/dòng |
| **Summarize by** | **MAX / MIN** | Giá trị lớn nhất / nhỏ nhất trong nhóm | Đơn hàng lớn nhất hoặc mức chiết khấu thấp nhất của kênh |
| **Show as** | **% of row / column / grand total** | Quy đổi kết quả tổng hợp sang tỷ trọng phần trăm | Đo cơ cấu đóng góp của từng vùng hoặc từng kênh vào tổng chung |

</div>

### 3.3. Quy trình chung khởi tạo Pivot Table (Standard General Workflow)

Quy trình năm bước sau áp dụng độc lập cho mọi tập dữ liệu kinh doanh, gắn liền với thao tác thực tế trên giao diện Google Sheets:

```mermaid
flowchart LR
    A["Bước 1: Kiểm tra bảng sạch"] --> B["Bước 2: Chèn Pivot Table"]
    B --> C["Bước 3: Cấu hình 4 khu vực"]
    C --> D["Bước 4: Chọn Summarize by & Show as"]
    D --> E["Bước 5: Kiểm định Grand Total & Đọc Insight"]
```

1. **Kiểm tra dữ liệu nguồn (`02_Clean_Data`) theo checklist đầu vào:** Trước khi khởi tạo Pivot Table, bắt buộc xác nhận đủ 5 điều kiện: (a) dòng 1 là tiêu đề duy nhất, không ô gộp (`Merge cells`), không dòng/cột trống cắt ngang; (b) các cột mã định danh (`Order_ID`, `Outlet_ID`) không bị trống; (c) kiểu dữ liệu đúng chuẩn (ngày tháng đúng định dạng ngày, các trường số cộng được và không bị lưu dưới dạng văn bản); (d) tên danh mục (khu vực, kênh bán, trạng thái đơn) đã chuẩn hóa thống nhất, không lệch chính tả hay khoảng trắng thừa; và (e) không có bản ghi trùng lặp ngoài dự kiến.
2. **Khởi tạo bảng:** Đặt con trỏ vào bất kỳ ô nào trong bảng sạch → chọn menu **Insert → Pivot table** → kiểm tra `Data range` bao phủ trọn bảng → chọn **New sheet** → bấm **Create** và đổi tên tab thành `03_Analysis_Pivot` (Google Workspace Learning Center, 2025).
3. **Cấu hình 4 khu vực trong Pivot Table Editor (khung bên phải):** Bấm **Add** ở từng mục để đưa chiều phân loại chính vào `Rows`, chiều đối chiếu vào `Columns`, điều kiện loại trừ nhiễu vào `Filters` và trường số liệu vào `Values`.
4. **Chọn `Summarize by`, `Show as` và định dạng:** Thiết lập phép tính phù hợp (ví dụ `SUM`, `COUNTUNIQUE`) và thêm cột hiển thị `% of grand total` nếu cần xem cơ cấu; đổi tên tiêu đề cột rõ nghĩa và định dạng số có dấu phân cách hàng nghìn.
5. **Kiểm định chéo (`Cross-check`) theo từng chỉ tiêu trên cùng phạm vi lọc:** Đối chiếu dòng <dfn title="Dòng tổng cộng cuối bảng tổng hợp, dùng để đối chiếu khớp 100% với tổng dữ liệu nguồn.">`Grand Total`</dfn> của **từng chỉ tiêu** trong Pivot Table với hàm tương ứng trên bảng nguồn **cùng phạm vi lọc** (đặc biệt khi đã loại trừ đơn hủy hoặc đơn không hoàn thành): đối chiếu tổng doanh thu bằng `SUMIFS` (hoặc `SUM` sau khi lọc bảng nguồn), số dòng giao dịch bằng `COUNTA` (nếu sử dụng chỉ tiêu này), và số đối tượng duy nhất bằng `COUNTUNIQUEIFS` / `COUNTUNIQUE` (cho cột `Outlet_ID`). Chỉ khi mọi chỉ tiêu đều khớp mới tiến hành diễn giải nhận định kinh doanh.

## 4. Xây dựng báo cáo tổng hợp phân phối đa vùng tại Vinamilk

Với 18.450 bản ghi sạch trích xuất từ hệ thống DMS của **Vinamilk** trong một tuần giao dịch (mỗi dòng ghi nhận một giao dịch gắn với mã điểm bán `Outlet_ID`), nhóm phân tích tạo trang `03_Analysis_Pivot` và cấu hình **Pivot Table Editor** theo đúng thông số dưới đây:

<div style="background: #F8FAFC; border: 1.5px solid #CBD5E1; border-radius: 16px; padding: 18px 20px; margin: 18px 0;">
  <div style="font-size: 14px; font-weight: 800; color: #0F172A; margin-bottom: 12px; border-bottom: 1px solid #E2E8F0; padding-bottom: 8px;">Mô phỏng Cấu hình Pivot Table Editor (Google Sheets — Tab 03_Analysis_Pivot)</div>
  <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; font-size: 13px; color: #334155;">
    <div style="background: #ffffff; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px;">
      <strong style="color: #DC2626;">Rows (Hàng):</strong> <code>Region</code> (Sort by: <code>SUM of Net_Revenue</code>, Order: <code>Descending</code>, tích <code>Show totals</code>)
    </div>
    <div style="background: #ffffff; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px;">
      <strong style="color: #B45309;">Columns (Cột):</strong> <code>Channel</code> (GT, MT, Cửa hàng &amp; TMĐT; tích <code>Show totals</code>)
    </div>
    <div style="background: #ffffff; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px;">
      <strong style="color: #1D4ED8;">Values (Giá trị — 3 trường):</strong><br>
      (1) <code>Net_Revenue</code> → Summarize by: <code>SUM</code> · Show as: <code>Default</code><br>
      (2) <code>Net_Revenue</code> → Summarize by: <code>SUM</code> · Show as: <code>% of grand total</code><br>
      (3) <code>Outlet_ID</code> → Summarize by: <code>COUNTUNIQUE</code> · Show as: <code>Default</code>
    </div>
    <div style="background: #ffffff; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px;">
      <strong style="color: #047857;">Filters (Bộ lọc nền):</strong> <code>Order_Status</code> → Filter by values → Chỉ chọn <code>Hoàn thành</code> (loại đơn hủy/hoàn)
    </div>
  </div>
</div>

**Lưu ý cách đọc và tổ chức bảng kết quả từ Pivot Table nhiều chỉ tiêu:** Khi đặt `Channel` ở `Columns` và thêm đồng thời 3 trường vào `Values`, Google Sheets sẽ hiển thị **theo từng nhóm cột kênh** (mỗi kênh gồm 3 cột con tương ứng 3 chỉ tiêu), cộng thêm nhóm 3 cột `Grand Total` ở phía bên phải cùng. Để báo cáo gọn rõ cho cuộc họp điều phối, bảng trình bày dưới đây **được rút gọn và định dạng lại từ kết quả Pivot Table gốc** bằng cách giữ lại 3 cột `SUM of Net_Revenue` theo từng kênh và 3 cột tổng theo vùng ở nhóm `Grand Total` (gồm `Tổng Doanh thu`, `Tỷ trọng (%)` lấy từ cột `Grand Total` của trường `Net_Revenue` cấu hình `% of grand total`, và `Điểm bán hoạt động` lấy từ cột `Grand Total` của `COUNTUNIQUE(Outlet_ID)`). Nếu muốn tạo bảng tóm tắt tự động không phát sinh nhiều cột con, chuyên viên có thể tách thành hai Pivot nhỏ đặt cạnh nhau: Pivot 1 (`Rows: Region`, `Columns: Channel`, `Values: SUM(Net_Revenue)`) và Pivot 2 (`Rows: Region`, `Values: SUM(Net_Revenue)` hiển thị `% of grand total` và `COUNTUNIQUE(Outlet_ID)`).

<div class="overflow-x-auto">

| Khu vực | Kênh GT (tỷ đồng) | Kênh MT (tỷ đồng) | Cửa hàng & TMĐT (tỷ đồng) | Tổng Doanh thu (tỷ đồng) | Tỷ trọng vùng (%) | Điểm bán hoạt động trong tuần (`Outlet_ID`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Miền Nam** | 24,80 | 14,60 | 5,20 | **44,60** | 42,9% | 4.120 |
| **Miền Bắc** | 16,40 | 10,20 | 3,80 | **30,40** | 29,2% | 2.890 |
| **ĐBSCL** | 12,10 | 3,50 | 1,10 | **16,70** | 16,1% | 1.950 |
| **Miền Trung** | 7,90 | 3,10 | 1,30 | **12,30** | 11,8% | 1.340 |
| **Grand Total** | **61,20** | **31,40** | **11,40** | **104,00** | **100,0%** | **10.300** |

</div>

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. **Điểm bán hoạt động (`10.300`)** được định nghĩa là số mã `Outlet_ID` duy nhất có ít nhất một giao dịch `Hoàn thành` trong tuần đang phân tích (trích từ 18.450 dòng giao dịch tuần); chỉ tiêu này **khác với** quy mô tổng mạng lưới hơn 200.000 điểm bán GT trên toàn quốc và không phản ánh tỷ lệ bao phủ dài hạn của doanh nghiệp.*

Sau khi kiểm định chéo trên cùng phạm vi lọc (`Order_Status = Hoàn thành`) xác nhận `Grand Total` doanh thu (104,00 tỷ đồng) khớp 100% với hàm `SUMIFS` và số điểm bán hoạt động (10.300 `Outlet_ID`) khớp 100% với hàm `COUNTUNIQUEIFS` trên bảng nguồn, ban điều phối Vinamilk rút ra ba nhận định đúng phạm vi dữ liệu: (1) Trong tuần phân tích, Miền Nam và Miền Bắc chiếm **72,1%** tổng doanh thu (75,00/104,00 tỷ đồng); (2) kênh GT đóng góp **58,8%** tổng doanh thu toàn hệ thống (61,20/104,00 tỷ đồng); và (3) riêng tại **ĐBSCL trong tuần được phân tích**, kênh GT chiếm **72,5% doanh thu vùng** (12,10/16,70 tỷ đồng — mức tỷ trọng kênh truyền thống cao nhất trong bốn vùng) trải rộng trên 1.950 điểm bán hoạt động. Đây là tín hiệu định lượng ban đầu cho kỳ dữ liệu tuần (chưa đủ để kết luận là đặc điểm cố định dài hạn); để ra quyết định ưu tiên phân bổ nguồn hàng qua nhà phân phối đại lý tại ĐBSCL cho tuần kế tiếp, đội ngũ cần đối chiếu bổ sung dữ liệu tồn kho hiện hữu, tốc độ tiêu thụ và nhu cầu đặt hàng thực tế.

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi khởi tạo và cấu hình Pivot Table, chuyên viên dễ gặp những sai sót nghiêm trọng sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tạo bảng tổng hợp từ dữ liệu còn dòng trống, ô gộp, bản ghi trùng lặp, mã định danh trống hoặc số liệu lưu dạng văn bản làm sai lệch kết quả; quên lọc bỏ đơn hủy hoặc đối chiếu <code>Grand Total</code> với bảng nguồn chưa lọc cùng điều kiện; kéo trường có quá nhiều giá trị rời rạc lên <code>Columns</code> làm bảng tràn ngang; và nhầm hàm <code>COUNT</code> với <code>COUNTA</code> khi đếm cột mã đơn văn bản dẫn đến kết quả bằng 0.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để bảng tổng hợp luôn chính xác và sẵn sàng cho báo cáo quản trị, người phân tích nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Hoàn tất checklist kiểm tra dữ liệu đầu vào trên tab riêng trước khi tạo Pivot Table, áp dụng quy tắc "nhiều giá trị vào Rows, ít giá trị vào Columns", kiểm định chéo từng chỉ tiêu (<code>SUM</code>, <code>COUNTA</code>, <code>COUNTUNIQUE</code>) trên cùng phạm vi lọc và luôn giới hạn nhận định kinh doanh trong đúng phạm vi kỳ dữ liệu phân tích.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #EFF6FF; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bản chất Pivot Table</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tự động gom nhóm, xoay trục và tổng hợp bảng dữ liệu lớn không cần công thức lặp thủ công, bảo toàn dữ liệu gốc.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #ECFDF5; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bốn khu vực cốt lõi</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Phân vai đúng giữa `Rows` (dọc), `Columns` (ngang ít nhóm), `Values` (tính toán) và `Filters` (phạm vi lọc).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #FFFBEB; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="5" x2="5" y2="19"></line><circle cx="6.5" cy="6.5" r="2.5"></circle><circle cx="17.5" cy="17.5" r="2.5"></circle></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Phương thức tổng hợp chuẩn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chọn chính xác giữa `SUM`, `COUNTA`, `COUNTUNIQUE`, `AVERAGE`, `MAX/MIN` và `Show as %` theo yêu cầu chỉ số.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #F5F3FF; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Mạch thực thi Khép kín</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đi trọn chuỗi: Câu hỏi kinh doanh → Chọn trường dữ liệu → Cấu hình Pivot Table → Kiểm định <code>Grand Total</code> → Rút ra nhận định định lượng.</p>
  </div>
</div>

**Checklist tự rà soát trước khi bàn giao Pivot Table:**
- Dữ liệu nguồn đã sạch (không ô gộp, không dòng/cột trống, mã định danh đủ, kiểu số/ngày đúng, danh mục chuẩn hóa, không trùng lặp ngoài dự kiến).
- Các trường phân loại đặt đúng vai trò giữa `Rows` (nhiều nhóm) và `Columns` (ít nhóm).
- Phép tính `Summarize by` (`SUM`, `COUNTA`, `COUNTUNIQUE`...) và chế độ `Show as` khớp bản chất từng chỉ tiêu.
- Bộ lọc `Filters` đã loại trừ đúng các bản ghi nhiễu (như đơn hủy/hoàn).
- Dòng `Grand Total` của từng chỉ tiêu (doanh thu, số bản ghi, số đối tượng duy nhất) khớp 100% với hàm kiểm định trên bảng nguồn ở cùng phạm vi lọc.
- Tiêu đề cột và định dạng số rõ ràng, dễ đọc.
- Nhận định kinh doanh gắn chặt phạm vi dữ liệu thực tế, không suy diễn vượt quá kỳ đo lường.

## 7. Tài liệu tham khảo

1. Google Workspace Learning Center. (2025). *Create and use pivot tables in Google Sheets*. Google Help Documentation.
2. Winston, W. L. (2021). *Microsoft Excel Data Analysis and Business Modeling* (7th ed.). Microsoft Press.
3. Alexander, M., & Kusleika, D. (2022). *Excel 365 Bible*. Wiley.
4. Davenport, T. H., & Harris, J. G. (2017). *Competing on Analytics*. Harvard Business Review Press.
