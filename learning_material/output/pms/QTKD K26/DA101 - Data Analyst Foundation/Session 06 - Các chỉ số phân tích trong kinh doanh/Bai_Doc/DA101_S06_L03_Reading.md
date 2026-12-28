# Lesson 3: Tư duy phân tích dữ liệu kinh doanh

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Xác định chính xác chỉ số và chiều phân tích phù hợp để trả lời một câu hỏi kinh doanh cụ thể.
- Vận dụng ba trụ cột của tư duy phân tích dữ liệu kinh doanh: **So sánh (Comparison)**, **Phân tích xu hướng (Trend Analysis)** và **Phân tích cơ cấu (Composition Analysis)**.
- Sử dụng thành thạo nhóm hàm tổng hợp cơ bản (`SUM`, `COUNT`, `COUNTA`, `AVERAGE`) trên Google Sheets.
- Vận dụng linh hoạt nhóm hàm tính toán có điều kiện một tiêu chí (`SUMIF`, `COUNTIF`), nhiều tiêu chí đồng thời (<dfn title="Hàm tính tổng các ô trong một dải thỏa mãn đồng thời nhiều điều kiện định trước.">`SUMIFS`</dfn>, `COUNTIFS`, `AVERAGEIFS`) và hàm xử lý lỗi `IFERROR` để bóc tách dữ liệu kinh doanh đa chiều an toàn, không lỗi công thức.

<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800;">KẾT NỐI BÀI HỌC</h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">
    Biết công thức chỉ số là chưa đủ, bạn cần công cụ mạnh mẽ để tính toán chúng theo từng lát cắt kinh doanh: theo ngành hàng, theo khu vực hay theo từng nhân viên. Bài học này sẽ trang bị cho bạn tư duy so sánh – cơ cấu cùng bộ hàm tính toán điều kiện kinh điển (SUMIFS, COUNTIFS) trên Google Sheets.
  </p>
</div>

## 2. Thế Giới Di Động (MWG) và bài toán giải mã cơ cấu doanh thu chuỗi Bách Hóa Xanh nửa đầu năm 2025

Sau khi hoàn thiện khung KPI cho mảng điện máy và đánh giá chiến dịch trực tuyến, nhóm phân tích dữ liệu của Tập đoàn Thế Giới Di Động (MWG) được giao nhiệm vụ rà soát hiệu quả bán hàng 6 tháng đầu năm 2025 của cụm 150 cửa hàng Bách Hóa Xanh khu vực Đông Nam Bộ (TP. Hồ Chí Minh, Bình Dương, Đồng Nai). Bảng dữ liệu đã làm sạch gồm hơn 24.000 dòng tổng hợp doanh số theo từng ngày, tỉnh thành, nhóm ngành hàng (Hàng tươi sống, Hàng tiêu dùng nhanh FMCG, Đồ gia dụng) và trạng thái cửa hàng (Cửa hàng mới mở hay Cửa hàng hoạt động trên 1 năm).

Ban điều hành đặt ra ba câu hỏi quản trị trực tiếp: (1) Tổng doanh thu và doanh thu trung bình mỗi cửa hàng theo từng tỉnh đang chênh lệch ra sao? (2) Xu hướng tăng trưởng doanh thu theo từng tháng từ tháng 1 đến tháng 6 có ổn định không? và (3) Tỷ trọng đóng góp (cơ cấu) của nhóm Hàng tươi sống tại các cửa hàng TP. Hồ Chí Minh trong Quý 2 đạt bao nhiêu phần trăm, có đạt mục tiêu trên 45% hay chưa? Để trả lời chính xác cả ba câu hỏi này trong vòng 30 phút mà không lọc tay thủ công từng nhóm, nhóm phân tích cần kết hợp tư duy phân tích kinh doanh với bộ hàm tổng hợp có điều kiện trên Google Sheets.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Tư duy phân tích dữ liệu kinh doanh và bộ hàm tính toán có điều kiện

Trong công việc thực tế, biết cú pháp hàm Google Sheets mới chỉ là điều kiện cần; điều kiện đủ tạo nên giá trị của một chuyên viên phân tích là **tư duy đặt câu hỏi và bóc tách con số**. Khi thiếu khung tư duy so sánh – xu hướng – cơ cấu, nhân sự dễ rơi vào tình trạng tính ra một con số tổng đơn độc (như *"Tổng doanh thu 6 tháng đạt 810 tỷ đồng"*) rồi lúng túng không biết đánh giá con số đó là tốt hay xấu, tăng nhờ yếu tố nào hay đang tiềm ẩn rủi ro ở phân khúc nào.

Về mặt quyết định kinh doanh, một con số tổng không được phân tách đa chiều thường che giấu những bất ổn nghiêm trọng bên trong: doanh thu chung có thể tăng nhờ mở thêm cửa hàng mới ở một tỉnh, nhưng đồng thời doanh số của nhóm hàng chủ lực tại thị trường cốt lõi lại đang suy giảm âm thầm. Chỉ khi kết hợp tư duy phân tích ba góc nhìn với bộ hàm `SUMIFS`/`COUNTIFS`, doanh nghiệp mới tách lớp được bức tranh thật sự.

### 3.1. Ba trụ cột của tư duy phân tích dữ liệu kinh doanh

Một con số kinh doanh chỉ thực sự "lên tiếng" khi được đặt vào một trong ba góc nhìn phân tích kinh điển sau:

<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #2563EB; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">3 Góc Nhìn Cốt Lõi Trong Tư Duy Phân Tích Dữ Liệu Kinh Doanh</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px;">
    <div style="background: #EFF6FF; border: 1.5px solid #BFDBFE; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #1D4ED8; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
        1. TƯ DUY SO SÁNH (COMPARISON)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #2563EB; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Đối chiếu Thực tế vs. Mục tiêu / Nhóm</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Bản chất:</strong> Đặt con số cạnh một mốc chuẩn (KPI mục tiêu, khu vực khác, kênh khác hoặc kỳ trước) để phân định tốt – kém.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Ví dụ:</strong> So doanh thu/cửa hàng giữa TP.HCM, Bình Dương và Đồng Nai.</p>
    </div>
    <div style="background: #FFFBEB; border: 1.5px solid #FDE68A; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #B45309; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>
        2. PHÂN TÍCH XU HƯỚNG (TREND)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #D97706; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Biến động theo Trục Thời gian</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Bản chất:</strong> Theo dõi sự lên xuống liên tục của chỉ số qua các ngày, tuần, tháng, quý để nhận diện đà tăng, chững lại hay mùa vụ.</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Ví dụ:</strong> Đường diễn biến doanh thu từng tháng từ T1 đến T6/2025.</p>
    </div>
    <div style="background: #ECFDF5; border: 1.5px solid #A7F3D0; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: #047857; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M21.21 15.89A10 10 0 1 1 8 2.83"></path><path d="M22 12A10 10 0 0 0 12 2v10z"></path></svg>
        3. PHÂN TÍCH CƠ CẤU (COMPOSITION)
      </h5>
      <span style="margin-bottom: 12px; display: inline-block; background: #059669; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">Tỷ trọng Phần tử trên Tổng thể</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Bản chất:</strong> Tính tỷ lệ phần trăm đóng góp của từng phân khúc vào tổng chung (áp dụng quy luật 80/20 để tìm nhóm trụ cột).</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;"><strong>Ví dụ:</strong> Hàng tươi sống chiếm 47,8% tổng doanh thu cửa hàng tại TP.HCM trong Quý 2.</p>
    </div>
  </div>
</div>

### 3.2. Bộ hàm tổng hợp cơ bản và có điều kiện trên Google Sheets

Để chuyển hóa ngay ba góc nhìn tư duy trên thành con số chính xác và an toàn trên bảng tính, chuyên viên sử dụng 9 hàm tính toán nền tảng sau:

<div class="overflow-x-auto">

| Nhóm hàm | Tên hàm | Cú pháp chuẩn trên Google Sheets | Ví dụ công thức thực chiến | Chức năng cốt lõi |
| :--- | :--- | :--- | :--- | :--- |
| **Cơ bản** | **`SUM`** | `=SUM(range)` | `=SUM(F2:F24001)` | Cộng tổng toàn bộ các ô chứa số trong vùng chọn. |
| **Cơ bản** | **`COUNT`** | `=COUNT(range)` | `=COUNT(F2:F24001)` | Đếm số ô chứa **kiểu Số** (dùng `COUNTA` nếu đếm ô văn bản không trống). |
| **Cơ bản** | **`AVERAGE`** | `=AVERAGE(range)` | `=AVERAGE(F2:F24001)` | Tính trung bình cộng của các ô chứa số trong vùng chọn. |
| **1 điều kiện** | **`SUMIF`** | `=SUMIF(criteria_range, criterion, [sum_range])` | `=SUMIF($C$2:$C$24001, "TP.HCM", $F$2:$F$24001)` | Cộng tổng các ô ở `sum_range` thỏa mãn **1 điều kiện** tại `criteria_range`. |
| **1 điều kiện** | **`COUNTIF`** | `=COUNTIF(range, criterion)` | `=COUNTIF($C$2:$C$24001, "TP.HCM")` | Đếm số bản ghi thỏa mãn **1 điều kiện** cụ thể. |
| **Nhiều điều kiện** | **`SUMIFS`** | `=SUMIFS(sum_range, range1, crit1, range2, crit2, ...)` | `=SUMIFS($F$2:$F$24001, $C$2:$C$24001, "TP.HCM", $D$2:$D$24001, "Hàng tươi sống")` | Cộng tổng thỏa mãn **đồng thời từ 2 điều kiện trở lên** (logic VÀ – AND). |
| **Nhiều điều kiện** | **`COUNTIFS`** | `=COUNTIFS(range1, crit1, range2, crit2, ...)` | `=COUNTIFS($C$2:$C$24001, "TP.HCM", $F$2:$F$24001, ">=50000000")` | Đếm số bản ghi thỏa mãn **đồng thời nhiều điều kiện** (văn bản, số, ngày tháng). |
| **Nhiều điều kiện** | **`AVERAGEIFS`** | `=AVERAGEIFS(avg_range, range1, crit1, range2, crit2, ...)` | `=AVERAGEIFS($F$2:$F$24001, $C$2:$C$24001, "TP.HCM", $D$2:$D$24001, "Hàng tươi sống")` | Tính **trung bình cộng** các ô thỏa mãn đồng thời nhiều điều kiện. |
| **Xử lý lỗi** | **`IFERROR`** | `=IFERROR(giá_trị_tính, giá_trị_thay_thế)` | `=IFERROR(G2 / F2, 0)` (Biên lợi nhuận) · `=IFERROR(H2 / I2, 0)` (CPA) | Bắt và thay thế các mã lỗi tính toán (đặc biệt là `#DIV/0!` khi mẫu số doanh thu hoặc số đơn bằng `0`) bằng giá trị an toàn (`0` hoặc `"N/A"`). |

</div>

**Ứng dụng bắt buộc của `IFERROR` khi tính chỉ số tỷ lệ:** Khi lập bảng tổng hợp theo nhiều cửa hàng, ngành hàng hoặc chiến dịch, một số dòng có thể phát sinh doanh thu bằng `0` hoặc số đơn hàng bằng `0`. Nếu viết trực tiếp phép chia `=G2/F2` (tính Biên lợi nhuận) hoặc `=H2/I2` (tính CPA), Google Sheets sẽ trả về `#DIV/0!` làm hỏng cả dòng tổng phía dưới. Việc bọc `=IFERROR(G2/F2, 0)` hoặc `=IFERROR(H2/I2, 0)` giúp bảng báo cáo luôn sạch lỗi và dễ kiểm toán.

**Điểm khác biệt cú pháp cốt lõi giữa `SUMIF` và `SUMIFS`:**
- Trong `SUMIF(vùng_điều_kiện, điều_kiện, vùng_tính_tổng)`, vùng tính tổng nằm ở **cuối cùng**.
- Trong `SUMIFS(vùng_tính_tổng, vùng_đk_1, đk_1, vùng_đk_2, đk_2, ...)`, vùng tính tổng được đưa lên **vị trí đầu tiên**. Nhiều người dùng mới hay viết ngược thứ tự tham số này gây ra kết quả bằng `0` hoặc lỗi `#VALUE!`. Vì `SUMIFS` chạy tốt cho cả 1 điều kiện lẫn nhiều điều kiện, chuyên viên phân tích chuyên nghiệp thường ưu tiên dùng luôn `SUMIFS` và `COUNTIFS` để đồng nhất cú pháp.

### 3.3. Quy trình chung chuyển câu hỏi kinh doanh thành công thức phân tích (Standard General Workflow)

```mermaid
flowchart LR
    Q["Bước 1: Chốt Câu hỏi Kinh doanh"] --> M["Bước 2: Chọn Chỉ số & Góc nhìn (So sánh / Xu hướng / Cơ cấu)"]
    M --> F["Bước 3: Ánh xạ cột dữ liệu & Viết công thức SUMIFS / COUNTIFS (Khóa $)"]
    F --> C["Bước 4: Kiểm tra tổng đối chiếu (Sum Check = 100%) & Rút ra Insight"]
```

1. **Bước 1 – Chốt câu hỏi kinh doanh cụ thể:** Xác định rõ đối tượng phân tích (tỉnh nào, nhóm hàng nào), mốc thời gian (tháng/quý nào) và tiêu chí đánh giá.
2. **Bước 2 – Chọn đúng góc nhìn và chỉ số:** Cần xếp hạng nhóm thì dùng So sánh; cần xem tiến triển theo thời gian thì dùng Xu hướng; cần xem tỷ trọng đóng góp thì dùng Cơ cấu (`Phần tử / Tổng thể`).
3. **Bước 3 – Lập bảng tóm tắt bằng hàm có điều kiện và cố định vùng bằng dấu `$`:** Dùng phím `F4` để khóa địa chỉ tuyệt đối (`$F$2:$F$24001`) cho mọi vùng dữ liệu trong `SUMIFS`/`COUNTIFS` để có thể kéo công thức ngang – dọc toàn bảng mà không bị trượt vùng.
4. **Bước 4 – Đối chiếu chéo tổng (Cross-Check):** Luôn cộng tổng tất cả các nhóm vừa tách bằng `SUMIFS` để kiểm tra xem có khớp 100% với tổng toàn bảng tính bằng `SUM` hay không; nếu lệch, chắc chắn có danh mục bị gõ sai chính tả hoặc bị bỏ sót điều kiện.

## 4. Giải mã cơ cấu và xu hướng cụm 150 cửa hàng Bách Hóa Xanh tại Thế Giới Di Động (MWG)

Áp dụng quy trình 4 bước trên bảng dữ liệu 24.000 dòng của cụm 150 cửa hàng Bách Hóa Xanh khu vực Đông Nam Bộ (cột `B`: Tháng `1–6`, cột `C`: Tỉnh thành, cột `D`: Nhóm ngành hàng, cột `E`: Trạng thái cửa hàng, cột `F`: Doanh thu), nhóm phân tích Thế Giới Di Động trả lời dứt điểm cả ba câu hỏi của ban điều hành:

1. **Câu hỏi 1 – Tư duy So sánh giữa các tỉnh (dùng `SUMIF` và chia chuẩn theo 6 tháng; kết hợp `AVERAGEIFS` kiểm tra bình quân theo bản ghi):**
   - Tổng doanh thu TP.HCM trong 6 tháng: `=SUMIF($C$2:$C$24001, "TP.HCM", $F$2:$F$24001)` → **486 tỷ đồng** (90 cửa hàng × 6 tháng → trung bình **0,90 tỷ đồng/cửa hàng/tháng**).
   - Bình Dương: **198 tỷ đồng** (35 cửa hàng × 6 tháng → trung bình **0,94 tỷ đồng/cửa hàng/tháng**).
   - Đồng Nai: **126 tỷ đồng** (25 cửa hàng × 6 tháng → trung bình **0,84 tỷ đồng/cửa hàng/tháng**).
   - *Lưu ý kỹ thuật:* Vì mỗi dòng trong bảng là doanh số theo ngày và ngành hàng, để tính bình quân mỗi cửa hàng/tháng phải lấy `Tổng doanh thu tỉnh / (Số cửa hàng × 6 tháng)` thay vì dùng trực tiếp `AVERAGEIFS` trên cột doanh thu ngày; còn `AVERAGEIFS` được dùng khi cần tính doanh số trung bình trên mỗi dòng giao dịch theo tỉnh và ngành hàng.
   - *Phát hiện:* Dù tổng quy mô TP.HCM lớn nhất, Bình Dương mới là khu vực có hiệu suất doanh thu bình quân trên mỗi cửa hàng cao nhất cụm.
2. **Câu hỏi 2 – Tư duy Xu hướng theo 6 tháng đầu năm (dùng `SUMIFS` kết hợp khóa cột tháng):**
   - Tính tổng doanh thu từng tháng `1` đến `6` cho nhóm cửa hàng hoạt động trên 1 năm (`"Trên 1 năm"`): `=SUMIFS($F$2:$F$24001, $B$2:$B$24001, H2, $E$2:$E$24001, "Trên 1 năm")` (với `H2` chứa số tháng `1..6`).
   - *Phát hiện:* Doanh thu nhóm cửa hàng cũ tăng trưởng đều đặn 5 tháng liên tiếp từ tháng 2 đến tháng 6 (tăng bình quân +4,2% MoM), chứng tỏ tăng trưởng đến từ sức mua thực chứ không chỉ nhờ mở thêm cửa hàng mới.
3. **Câu hỏi 3 – Tư duy Cơ cấu nhóm Hàng tươi sống tại TP.HCM trong Quý 2 (dùng `SUMIFS` đa điều kiện):**
   - Doanh thu Hàng tươi sống tại TP.HCM trong Quý 2 (Tháng 4, 5, 6, tức điều kiện `">=4"`):
     `=SUMIFS($F$2:$F$24001, $C$2:$C$24001, "TP.HCM", $D$2:$D$24001, "Hàng tươi sống", $B$2:$B$24001, ">=4")` → **121,4 tỷ đồng**.
   - Tổng doanh thu toàn TP.HCM trong Quý 2:
     `=SUMIFS($F$2:$F$24001, $C$2:$C$24001, "TP.HCM", $B$2:$B$24001, ">=4")` → **254,0 tỷ đồng**.
   - Tỷ trọng cơ cấu: `121,4 / 254,0 = 47,8%`, **vượt mục tiêu 45%** mà ban điều hành đề ra. Ngoài ra, dùng `=COUNTIFS($C$2:$C$24001, "Đồng Nai", $D$2:$D$24001, "Hàng tươi sống", $F$2:$F$24001, "<15000000")` giúp khoanh vùng ngay 6 cửa hàng ở Đồng Nai có doanh số hàng tươi sống thấp dưới chuẩn để đội ngũ cung ứng bổ sung tủ mát và tối ưu giờ nhập rau thịt tươi.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi viết các hàm tính toán có điều kiện trên Google Sheets, người học rất dễ gặp phải những lỗi kỹ thuật sau:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Lỗi phổ biến nhất là <strong>lệch kích thước vùng chọn</strong> trong <code>SUMIFS</code> hoặc <code>COUNTIFS</code> (ví dụ vùng tính tổng là <code>F2:F1000</code> nhưng vùng điều kiện lại là <code>C2:C1005</code>), khiến Google Sheets lập tức báo lỗi <code>#VALUE!</code>. Lỗi thứ hai là quên khóa địa chỉ tuyệt đối bằng dấu <code>$</code> trước khi kéo công thức xuống các dòng dưới, làm vùng dữ liệu bị trượt dần và bỏ sót các bản ghi đầu bảng. Lỗi thứ ba là dùng hàm <code>COUNT</code> để đếm cột chứa mã đơn hàng dạng chữ (như <code>"DH001"</code>) nên nhận kết quả bằng <code>0</code> thay vì dùng <code>COUNTA</code>.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để công thức tổng hợp đa điều kiện luôn chính xác và dễ kiểm toán, chuyên viên phân tích nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Tham chiếu điều kiện vào ô tiêu đề bảng tóm tắt (ví dụ ô <code>H2</code>) thay vì gõ cứng văn bản vào công thức, đồng thời khóa tuyệt đối vùng dữ liệu (<code>$C$2:$C$24001</code>) bằng phím <code>F4</code>. Khi dùng điều kiện so sánh kết hợp tham chiếu ô (như lớn hơn giá trị tại ô <code>J1</code>), viết đúng cú pháp nối chuỗi <code>"&gt;="&amp;J1</code>. Cuối cùng, luôn tạo dòng <strong>Kiểm tra tổng (Total Check)</strong> so sánh tổng các dòng <code>SUMIFS</code> với hàm <code>SUM</code> toàn bảng để đảm bảo tỷ lệ khớp đạt đúng 100%.</p>
</div>

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3 Góc nhìn Phân tích</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Luôn đặt dữ liệu vào ba lăng kính: So sánh giữa các nhóm/mục tiêu, Xu hướng theo thời gian và Cơ cấu tỷ trọng đóng góp.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Hàm Cơ bản (SUM, COUNT, AVERAGE)</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Nắm vững phép cộng tổng, đếm ô số (<code>COUNT</code>) phân biệt với đếm ô khác trống (<code>COUNTA</code>), và tính trung bình cộng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Hàm Điều kiện (SUMIF/S, COUNTIF/S)</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Dùng <code>SUMIFS</code> (vùng tính tổng đứng đầu) và <code>COUNTIFS</code> để bóc tách dữ liệu theo đồng thời nhiều tiêu chí tỉnh, ngành hàng và thời gian.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Khóa Vùng &amp; Kiểm tra Tổng</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đảm bảo các vùng có kích thước bằng nhau, khóa dấu <code>$</code> khi kéo công thức và đối chiếu tổng cuối bảng đạt khớp 100%.</p>
  </div>
</div>

## 7. Tài liệu tham khảo

1. Google Docs Editors Help. (2024). *Google Sheets function list — Math, Statistical & Logical functions (SUM, COUNT, AVERAGE, SUMIF, COUNTIF, SUMIFS, COUNTIFS, AVERAGEIFS, IFERROR)*. Google LLC.
2. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
3. Knaflic, C. N. (2015). *Storytelling with Data: A Data Visualization Guide for Business Professionals*. John Wiley & Sons.
4. Winston, W. L. (2021). *Microsoft Excel Data Analysis and Business Modeling* (7th ed.). Microsoft Press.
