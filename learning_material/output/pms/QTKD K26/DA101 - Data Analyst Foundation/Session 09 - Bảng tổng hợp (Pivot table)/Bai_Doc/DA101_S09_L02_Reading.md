# Lesson 2: Lọc và phân tích dữ liệu với <dfn title="Bảng tổng hợp đa chiều - công cụ tự động tổng hợp, nhóm và xoay dữ liệu theo nhiều chiều phân tích.">Pivot Table</dfn>

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:

- Thiết lập đúng **Pivot Filter** trong Pivot Table Editor và tạo **Slicer** tương tác (nêu rõ điều kiện dùng chung nguồn dữ liệu) trên Google Sheets.
- Thực hiện sắp xếp theo giá trị (`Sort by Values`) và thiết kế bảng tổng hợp đa chiều ít nhất hai chiều (Khu vực × Kênh bán, Ngành hàng × Quý).
- Tính toán và đối chiếu đồng thời chênh lệch tuyệt đối, tỷ trọng (%) (phân biệt tỷ trọng trong tổng thể với tỷ trọng đóng góp vào mức tăng/giảm) và tốc độ tăng trưởng giữa các kỳ (trọng tâm `QoQ`, mở rộng áp dụng cho `MoM` khi dữ liệu phân tách theo tháng).
- Tạo được báo cáo Pivot đa chiều và viết ít nhất hai nhận định quản trị đạt chuẩn: nêu rõ phạm vi dữ liệu/trạng thái lọc, chỉ tiêu so sánh, mức biến động tuyệt đối – tương đối và căn cứ định lượng.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Tạo ra một bảng tổng hợp mới chỉ là điểm khởi đầu; điều tạo nên sự khác biệt của một Data Analyst là khả năng 'xoay' bảng để nhìn dữ liệu dưới nhiều góc độ và đào sâu tìm nguyên nhân. Bài học này sẽ dẫn dắt bạn qua các kỹ thuật lọc nâng cao, nhóm dữ liệu và so sánh tỷ trọng đa chiều để tìm ra insight ẩn giấu.
  </p>
</div>

## 2. Vinamilk và yêu cầu phân tích đa chiều theo khu vực, kênh bán và mùa vụ

Sau bảng tổng hợp tuần ở bài học trước, ban giám đốc khối Kinh doanh của **Vinamilk** yêu cầu rà soát sâu hiệu suất bán niên Quý 1 và Quý 2 năm 2025 trên tập dữ liệu 42.000 dòng giao dịch. Lãnh đạo cần xác định trong bốn ngành hàng chủ lực (Sữa nước, Sữa chua, Sữa bột, Sữa đặc), nhóm nào dẫn dắt tăng trưởng ở kênh Hiện đại (MT) so với kênh Truyền thống (GT), đồng thời có thể lọc nhanh từng khu vực ngay trong phòng họp để thấy biến động Quý 2 so với Quý 1.

Nếu đội ngũ phân tích tạo rời rạc hàng chục bảng Pivot tĩnh cho từng vùng và từng kênh, trang tính sẽ cồng kềnh và khó đối chiếu chéo. Vinamilk cần kết hợp lọc cố định, bộ lọc tương tác Slicer, sắp xếp theo giá trị đóng góp và bảng chéo đa kỳ để bóc tách chính xác điểm mạnh và điểm nghẽn cục bộ.

## 3. Lọc, sắp xếp và phân tích đa chiều trên Pivot Table

Nếu chỉ dừng ở một bảng tổng hợp mặc định sắp xếp theo thứ tự bảng chữ cái A–Z và không có cơ chế lọc chủ động, chuyên viên phân tích sẽ chịu áp lực lớn khi trình bày trước ban lãnh đạo. Người đọc phải tự dò mắt qua hàng loạt dòng số để tìm nhóm đứng đầu hoặc nhóm sụt giảm, còn người thuyết trình lại mất thời gian mở khung thiết lập chỉnh sửa lại bộ lọc mỗi khi phát sinh câu hỏi mới, làm gián đoạn nhịp cuộc họp.

Về rủi ro kinh doanh, phân tích một chiều dễ rơi vào cái bẫy "trung bình đánh lừa". Tổng doanh thu công ty có thể tăng dương 8%, nhưng bên dưới là một ngành hàng tăng mạnh nhờ mùa nắng nóng trong khi một ngành hàng khác đang giảm sâu tại một khu vực cụ thể. Nếu không bóc tách đa chiều và đối chiếu giữa các nhóm cùng thời kỳ, doanh nghiệp sẽ phát hiện quá muộn các điểm nghẽn cục bộ và bỏ lỡ thời điểm điều chỉnh kế hoạch bán hàng.

### 3.1. Công cụ lọc và sắp xếp dữ liệu trên Pivot Table

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #059669; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">Ba Công cụ Điều khiển Góc nhìn Phân tích trên Pivot Table</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px;">
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
        1. PIVOT FILTER
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Bộ lọc trong Pivot Editor</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Thiết lập bên trong Pivot Table Editor theo danh sách giá trị hoặc điều kiện (`Filter by condition`).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác nghiệp:</strong> Duy trì các điều kiện lọc nền ổn định như chỉ giữ đơn `Hoàn thành`.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"></rect><line x1="7" y1="8" x2="17" y2="8"></line></svg>
        2. SLICER TƯƠNG TÁC
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Thanh lọc trực quan đa bảng</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Đặc trưng:</strong> Đặt trực tiếp trên trang báo cáo, đồng bộ nhiều bảng Pivot và biểu đồ <em>nếu dùng chung phạm vi dữ liệu nguồn</em>.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác nghiệp:</strong> Cho phép lãnh đạo bấm chọn Khu vực hoặc Kênh ngay trong buổi họp.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 6px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><polyline points="19 12 12 19 5 12"></polyline></svg>
        3. SORT BY VALUES
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase;">Xếp hạng theo hiệu suất</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Thao tác:</strong> Tại mục <code>Rows</code> chọn trường → đổi <code>Sort by</code> thành chỉ số trong <code>Values</code> → chọn <code>Descending</code>.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Tác nghiệp:</strong> Làm nổi bật ngay nhóm Top đóng góp cao nhất hoặc yếu nhất.</p>
    </div>
  </div>
</div>

**Phân biệt cơ chế hoạt động và cách kiểm tra `Slicer` khi có nhiều Pivot Table:** Trên Google Sheets, `Pivot Filter` dùng để duy trì điều kiện lọc nền ổn định riêng cho từng bảng (ví dụ luôn loại đơn hủy), còn `Slicer` dùng để thay đổi lát cắt phân tích linh hoạt trong buổi họp (Google Workspace Learning Center, 2025). Một `Slicer` sẽ đồng bộ lọc mọi bảng Pivot và biểu đồ **nằm trên cùng trang tính và dùng chung chính xác một phạm vi `Data range`** (ví dụ `02_Clean_Data!A1:J42001`). Trước khi tạo `Slicer`, chuyên viên cần bấm vào từng bảng Pivot để kiểm tra ô `Data range` ở đầu khung `Pivot Table Editor` xem có trùng khớp nhau không. Lưu ý quan trọng: dùng chung nguồn dữ liệu không đồng nghĩa các bảng có cùng cấu hình trường hay cùng `Pivot Filter` nền; mỗi bảng vẫn giữ thiết lập `Rows`/`Columns`/`Filters` riêng, nhưng sẽ chịu chung điều kiện lọc bổ sung của `Slicer`. *Ví dụ thao tác:* tạo hai bảng Pivot từ cùng vùng `02_Clean_Data!A1:J42001` (Bảng 1 theo `Ngành hàng × Quý`, Bảng 2 theo `Khu vực × Kênh`), chọn **Data → Add a slicer**, gán cột `Region` rồi thử chọn `Miền Trung` và quan sát cả hai bảng cùng co lại về phạm vi Miền Trung; sau đó chọn lại **Select all** để khôi phục toàn quốc.

### 3.2. Phân tích đa chiều và so sánh nhóm theo thời kỳ

Bảng chéo đa chiều (Cross-tabulation) giúp bóc tách nguyên nhân biến động qua nhiều lớp cắt:

<div class="overflow-x-auto">

| Kiểu thiết kế đa chiều | Cấu hình Rows / Columns | Câu hỏi quản trị giải đáp |
| :--- | :--- | :--- |
| **Ma trận Khu vực × Kênh** | `Rows`: Khu vực · `Columns`: Kênh bán | Kênh nào giữ vai trò chủ lực tại từng vùng địa lý? |
| **Ma trận Ngành hàng × Quý** | `Rows`: Ngành hàng · `Columns`: Quý / Tháng | Ngành hàng nào tăng tốc theo mùa vụ hoặc đang sụt giảm? |
| **Phân cấp 2 tầng trong Rows** | `Rows`: Khu vực → Kênh bán | Cơ cấu chi tiết từng kênh bên trong mỗi khu vực ra sao? |
| **Đa chỉ số song hành** | `Values`: `SUM(Doanh thu)` + `AVERAGE(AOV)` + `COUNTA(Đơn)` | Doanh thu tăng do lượng đơn tăng hay do giá trị mỗi đơn tăng? |

</div>

Khi so sánh các kỳ thời gian (như `QoQ` giữa hai quý hoặc `MoM` giữa hai tháng), cần phân biệt và đọc song song ba thước đo (Few, 2012; Winston, 2021):
- **Chênh lệch tuyệt đối:** `= Giá trị kỳ sau - Giá trị kỳ trước` (cho biết quy mô tiền tăng/giảm thực tế).
- **Tốc độ tăng trưởng (`% QoQ` / `% MoM`):** `=IF(OR(B2="", B2=0), "Không xác định", (C2 - B2) / B2)` — dùng hàm `IF` kiểm tra riêng mẫu số để phân biệt trường hợp kỳ gốc bằng 0 hoặc thiếu dữ liệu. **Không nên** mặc định dùng `=IFERROR((C2-B2)/B2, 0)` trả về `0%` cho mọi lỗi vì dễ gây hiểu nhầm rằng phân khúc đó tăng trưởng 0% thay vì không xác định được tỷ lệ.
- **Tỷ trọng (`%`) — cần phân biệt rõ hai loại trả lời hai câu hỏi quản trị khác nhau:**
  - *Tỷ trọng trong tổng doanh thu:* `= Doanh thu nhóm / Tổng doanh thu` (ví dụ trong tình huống Vinamilk ở Mục 4, Sữa nước chiếm `631,30 / 1.352,93 = 46,7%` tổng doanh thu 6 tháng — trả lời câu hỏi nhóm nào giữ quy mô lớn nhất).
  - *Tỷ trọng đóng góp vào mức tăng/giảm:* `= Chênh lệch nhóm / Tổng chênh lệch toàn hệ thống` (ví dụ kênh MT đóng góp `45,00 / 52,93 = 85,0%` tổng mức tăng doanh thu Q2 so với Q1 — trả lời câu hỏi nhóm nào tạo ra phần lớn biến động giữa hai kỳ).

### 3.3. Quy trình chung phân tích và rút ra nhận định từ Pivot Table (Standard General Workflow)

```mermaid
flowchart LR
    A["1. Chốt câu hỏi & Pivot Filter nền"] --> B["2. Kiểm tra Data range & Tạo Slicer"]
    B --> C["3. Dựng ma trận đa chiều"]
    C --> D["4. Sort by Values & Tính chênh lệch/QoQ"]
    D --> E["5. Kiểm tra bộ lọc, Grand Total & Viết nhận định"]
```

1. **Xác định phạm vi và thiết lập `Pivot Filter`:** Chốt câu hỏi kinh doanh, đưa điều kiện lọc nền ổn định (như `Order_Status = Hoàn thành`) vào `Pivot Filter` cho từng bảng.
2. **Kiểm tra nguồn dữ liệu và tạo `Slicer`:** Kiểm tra ô `Data range` của các bảng Pivot có trùng khớp hoàn toàn không, sau đó vào **Data → Add a slicer** trên đúng vùng dữ liệu nguồn chung để lọc tương tác theo Khu vực hoặc Kênh; kiểm tra xác nhận bảng nào chịu tác động của Slicer.
3. **Dựng ma trận đa chiều:** Kết hợp `Rows` và `Columns` (khuyến nghị trình bày không quá 5–6 cột ngang để báo cáo dễ đọc, không phải giới hạn kỹ thuật).
4. **Sắp xếp và đối chiếu chỉ số:** Thiết lập `Sort by Values` giảm dần, so sánh đồng thời số tuyệt đối, hai loại tỷ trọng và tốc độ tăng trưởng `QoQ`.
5. **Kiểm tra trạng thái lọc và viết nhận định:** Luôn ghi chú rõ trạng thái `Slicer` trên tiêu đề từng bảng, đối chiếu `Grand Total` rồi viết nhận định đủ 4 yếu tố: *phạm vi dữ liệu/trạng thái lọc – chỉ tiêu so sánh – biến động tuyệt đối & tương đối – căn cứ định lượng*.

## 4. Phân tích ma trận ngành hàng và đối chiếu hai kênh MT – GT tại Vinamilk

Trên tập 42.000 bản ghi bán niên 2025 (`02_Clean_Data!A1:J42001`) của **Vinamilk**, nhóm phân tích thiết lập `Pivot Filter` nền giữ `Order_Status = Hoàn thành` và chèn hai **Slicer** (`Region` và `Channel`) dùng chung vùng nguồn. Để bảo đảm mỗi nhận định gắn đúng phạm vi lát cắt mà không bị Slicer làm lệch chéo giữa các bảng, nhóm thực hiện tuần tự ba bước điều khiển trạng thái Slicer dưới đây:

**Bước A — Toàn quốc (Trạng thái Slicer: `Region = All`, `Channel = All`):** Dựng **Bảng 1 (Ngành hàng × Quý)** với `Rows: Product_Category` (cấu hình `Sort by: SUM of Net_Revenue`, `Descending`), `Columns: Quarter`, `Values: SUM(Net_Revenue)`:

<div class="overflow-x-auto">

| Ngành hàng (Phạm vi: Toàn quốc · Slicer: All) | Q1/2025 (tỷ đồng) | Q2/2025 (tỷ đồng) | Tổng 6 tháng (tỷ đồng) | Chênh lệch Q2–Q1 | Tăng trưởng QoQ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Sữa nước** | 295,00 | 336,30 | **631,30** | +41,30 | +14,0% |
| **Sữa chua** | 132,00 | 155,76 | **287,76** | +23,76 | +18,0% |
| **Sữa bột** | 118,50 | 104,28 | **222,78** | -14,22 | -12,0% |
| **Sữa đặc** | 104,50 | 106,59 | **211,09** | +2,09 | +2,0% |
| **Grand Total (Toàn quốc)** | **650,00** | **702,93** | **1.352,93** | **+52,93** | **+8,1%** |

</div>

**Bước B — Đối chiếu Kênh MT và Kênh GT (Trạng thái Slicer: `Region = All`, `Channel = All`):** Bổ sung `Channel` vào `Columns` để tách biến động Q2 so với Q1 giữa hai kênh (**Bảng 2**), đồng thời sắp xếp giảm dần theo mức đóng góp tăng trưởng tại kênh MT (`Sort by Values` trên cột chênh lệch cho thấy Sữa nước `+27,60 tỷ` và Sữa chua `+17,40 tỷ` đứng đầu):

<div class="overflow-x-auto">

| Ngành hàng (Phạm vi: Toàn quốc · Tách theo Kênh) | Kênh MT Q1 → Q2 (tỷ đồng) | Chênh lệch MT (% QoQ) | Kênh GT Q1 → Q2 (tỷ đồng) | Chênh lệch GT (% QoQ) |
| :--- | :---: | :---: | :---: | :---: |
| **Sữa nước** | 115,00 → 142,60 | +27,60 (+24,0%) | 180,00 → 193,70 | +13,70 (+7,6%) |
| **Sữa chua** | 58,00 → 75,40 | +17,40 (+30,0%) | 74,00 → 80,36 | +6,36 (+8,6%) |
| **Sữa bột** | 42,50 → 41,65 | -0,85 (-2,0%) | 76,00 → 62,63 | **-13,37 (-17,6%)** |
| **Sữa đặc** | 34,50 → 35,35 | +0,85 (+2,5%) | 70,00 → 71,24 | +1,24 (+1,8%) |
| **Tổng theo kênh** | **250,00 → 295,00** | **+45,00 (+18,0%)** | **400,00 → 407,93** | **+7,93 (+2,0%)** |

</div>

**Bước C — Đào sâu lát cắt Khu vực × Kênh cho điểm nghẽn Sữa bột (Bấm Slicer chọn `Channel = GT`, sau đó đối chiếu từng `Region`, trọng tâm `Region = Miền Trung`):** Dựng bảng chéo `Rows: Region`, `Columns: Quarter` (lọc `Product_Category = Sữa bột`, `Channel = GT`) thu được **Bảng 3**:

<div class="overflow-x-auto">

| Khu vực (Phạm vi: Sữa bột · Slicer: `Channel = GT`) | Q1/2025 (tỷ đồng) | Q2/2025 (tỷ đồng) | Chênh lệch Q2–Q1 | Tăng trưởng QoQ | Tỷ trọng trong mức giảm Sữa bột GT |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Miền Trung** *(Lát cắt `Region = Miền Trung`)* | 39,07 | 30,67 | **-8,40** | **-21,5%** | **62,8%** (`-8,40 / -13,37`) |
| **Ba khu vực còn lại (Nam, Bắc, ĐBSCL)** | 36,93 | 31,96 | -4,97 | -13,5% | 37,2% (`-4,97 / -13,37`) |
| **Tổng Sữa bột kênh GT** | **76,00** | **62,63** | **-13,37** | **-17,6%** | **100,0%** |

</div>

*Ghi chú: Toàn bộ số liệu toàn quốc và theo từng kênh/vùng là dữ liệu giả định đồng nhất phục vụ mục đích học tập. Sau khi ghi nhận số liệu lát cắt ở Bước C, chuyên viên chọn lại **Select all** trên cả hai Slicer để trả báo cáo về phạm vi toàn quốc.*

Từ ba bước phân tích tách bạch trạng thái Slicer, ban giám đốc chốt ba nhận định định lượng đúng phạm vi dữ liệu:
1. **Phạm vi toàn quốc (Bảng 1 & Bảng 2):** Doanh thu Q2/2025 tăng **+52,93 tỷ đồng** (**+8,1% QoQ**, từ 650,00 lên 702,93 tỷ đồng). Trong đó, **kênh MT đóng góp khoảng 85,0% tổng mức tăng doanh thu toàn quốc** (`45,00 / 52,93 = 85,0%`), tương ứng tăng **+45,00 tỷ đồng** với tốc độ tăng trưởng đạt **+18,0% QoQ** — cao hơn đáng kể so với tốc độ **+2,0% QoQ** (**+7,93 tỷ đồng**) của kênh GT. Xếp hạng theo mức đóng góp tại kênh MT cho thấy Sữa nước (`+27,60 tỷ`) và Sữa chua (`+17,40 tỷ`) là hai nhóm dẫn dắt chính.
2. **Phạm vi kênh GT (Bảng 2):** Kênh GT tăng trưởng chậm (`+2,0% QoQ`) chủ yếu do ngành hàng **Sữa bột** giảm mạnh **-13,37 tỷ đồng** (**-17,6% QoQ**, từ 76,00 xuống 62,63 tỷ đồng).
3. **Phạm vi lát cắt `Channel = GT`, `Region = Miền Trung` (Bảng 3):** Riêng Sữa bột tại GT Miền Trung giảm **-8,40 tỷ đồng** (**-21,5% QoQ**, từ 39,07 xuống 30,67 tỷ đồng), chiếm **62,8%** tổng mức sụt giảm Sữa bột của toàn kênh GT (`8,40 / 13,37`). Trên cơ sở đó, Vinamilk có căn cứ định lượng để bổ sung năng lực giao vận lạnh cho kênh MT và ưu tiên rà soát chính sách trưng bày, giá bán Sữa bột tại hệ thống đại lý GT Miền Trung trong Quý 3.

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi lọc và so sánh đa chiều trên Pivot Table, người phân tích cần tránh các sai lầm sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Quên kiểm tra hoặc quên đặt lại trạng thái <code>Slicer</code> trước khi chụp báo cáo làm người đọc nhầm số liệu một vùng thành toàn quốc; viết công thức chênh lệch tham chiếu cứng vào ô dòng <code>Grand Total</code> (ví dụ <code>=C6-B6</code>) khiến khi Slicer lọc làm bảng rút ngắn từ 6 dòng xuống 4 dòng thì công thức trỏ nhầm vào ô trống hoặc sai hàng; và nhầm lẫn giữa tốc độ tăng trưởng phần trăm với tỷ trọng đóng góp vào mức tăng tuyệt đối.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để kết quả lọc và nhận định quản trị đạt độ tin cậy cao nhất, chuyên viên nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Ghi chú rõ phạm vi và trạng thái Slicer ngay trên tiêu đề mỗi bảng; đặt công thức so sánh ở cột ngang cùng hàng (và kiểm tra lại sau mỗi lần lọc hoặc dùng <code>GETPIVOTDATA</code> khi cần cố định theo tên nhóm); luôn sắp xếp giảm dần theo giá trị (<code>Sort by Values</code>) và đọc song hành số tuyệt đối, tỷ trọng đóng góp cùng tốc độ tăng trưởng.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #EFF6FF; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Lọc & Sắp xếp chuẩn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp `Pivot Filter` cố định, `Slicer` tương tác đa bảng và `Sort by Values` để làm nổi bật thứ hạng hiệu suất.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #FFFBEB; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"></rect><line x1="3" y1="9" x2="21" y2="9"></line><line x1="9" y1="21" x2="9" y2="9"></line></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Ma trận đa chiều</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Bóc tách theo bảng chéo (Khu vực × Kênh, Ngành hàng × Quý) giúp lộ rõ điểm nghẽn ẩn sau số tổng trung bình.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
      <div style="background: #ECFDF5; width: 30px; height: 30px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>
      </div>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Nhận định quản trị</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đọc song song giá trị tuyệt đối, tỷ trọng và tốc độ tăng trưởng giữa các kỳ để chốt nhận định định lượng rõ ràng.</p>
  </div>
</div>

**Checklist tự kiểm tra báo cáo Pivot đa chiều trước khi trình bày:**
- Mọi bảng Pivot liên kết với `Slicer` đều dùng chung chính xác một `Data range` và đã xác nhận bảng nào chịu tác động của bộ lọc.
- Trạng thái `Pivot Filter` nền và `Slicer` hiện tại được ghi chú rõ trên tiêu đề từng bảng.
- Đơn vị tính, dòng `Grand Total` và các công thức so sánh (`Chênh lệch`, `% QoQ`, `Tỷ trọng đóng góp`) không bị lệch tham chiếu sau khi lọc.
- Công thức tăng trưởng có kiểm tra mẫu số bằng 0/rỗng thay vì mặc định trả về `0%`.
- Mỗi nhận định quản trị đều nêu rõ phạm vi dữ liệu, chỉ tiêu so sánh, biến động tuyệt đối – tương đối và phân biệt rõ tỷ trọng đóng góp với tốc độ tăng trưởng.

## 7. Tài liệu tham khảo

1. Google Workspace Learning Center. (2025). *Filter your data with slicers and pivot table filters in Google Sheets*. Google Help Documentation.
2. Winston, W. L. (2021). *Microsoft Excel Data Analysis and Business Modeling* (7th ed.). Microsoft Press.
3. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten* (2nd ed.). Analytics Press.
4. Alexander, M., & Jelen, B. (2022). *Microsoft Excel Pivot Table Data Crunching*. Microsoft Press.
