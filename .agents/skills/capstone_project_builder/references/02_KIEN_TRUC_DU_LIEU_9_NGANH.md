# Kiến Trúc & Kỹ Thuật Sinh Bộ Dữ Liệu Đa Ngành Quy Mô Lớn — Chuẩn `PRJ301/PRJ303`

> Đúc kết từ 9 hệ sinh thái dữ liệu thực chiến của `PRJ301 / PRJ303` (tổng cộng **92 bảng CSV — `13.115.862` dòng dữ liệu** trên giai đoạn 3 năm `2023-01-01 → 2025-12-31`, mã hóa `UTF-8 có BOM`). Tài liệu này hướng dẫn chi tiết cách thiết kế lược đồ đa bảng, tiêm 11 lỗi chất lượng dữ liệu và cài đặt 6–8 "Vấn đề kinh doanh ẩn" có tính liên kết chặt chẽ với Business Case và AI Agent.

---

## 1. Bức Tranh Toàn Cảnh 9 Hệ Sinh Thái Dữ Liệu Mẫu (`800K – 2,6M` dòng/bộ đề)

Mỗi bộ đề đại diện cho **một mô hình vận hành ngành khác biệt hoàn toàn** để các nhóm trong cùng lớp không thể sao chép công thức hay insight của nhau, nhưng có **độ phức tạp phân tích tương đương nhau**:

<div class="overflow-x-auto">

| Mã Case | Thương hiệu & Phạm vi giả định | Số bảng | Tổng số dòng | Cấu trúc 3 Tầng Bảng (`Master/Dim` + `Core Fact` + `Operational/Signal Tables`) |
| :--- | :--- | :---: | :---: | :--- |
| **`01_Shopee`** | Shopee VN – Mảng bán lẻ trực tiếp (1P) | 11 | `1.405.920` | **Dim:** `customers` (183K), `products` (2,4K), `suppliers` (60), `vouchers` (29)<br>**Fact:** `orders` (302K), `order_items` (526K), `shipments` (290K), `returns` (19K)<br>**Signal:** `reviews` (74,7K), `web_traffic_daily` (3,3K), `marketing_spend_daily` (4,4K) |
| **`02_Katinat`** | KATINAT – Cụm 16 cửa hàng F&B | 9 | `1.690.269` | **Dim:** `stores` (16), `menu_items` (39), `employees` (1,1K), `members` (44,7K)<br>**Fact:** `receipts` (571,6K), `receipt_items` (992,8K)<br>**Signal:** `shift_staffing` (45,5K), `inventory_weekly` (17,4K), `customer_feedback` (17,1K) |
| **`03_GHN`** | Giao Hàng Nhanh – Khu vực thí điểm | 8 | `1.039.948` | **Dim:** `hubs` (31), `drivers` (844), `merchants` (2,6K)<br>**Fact:** `shipments` (373,1K), `delivery_attempts` (460,2K), `cod_remittance` (192,2K)<br>**Signal:** `complaints` (9,9K), `hub_monthly_costs` (1,1K) |
| **`04_Victoria`** | Victoria Healthcare – 5 phòng khám | 8 | `1.068.967` | **Dim:** `branches` (5), `doctors` (63), `patients` (153K), `service_catalog` (29)<br>**Fact:** `appointments` (235,7K), `visit_services` (590,5K)<br>**Signal:** `insurance_claims` (54K), `patient_surveys` (35,7K) |
| **`05_MuongThanh`** | Mường Thanh – 5 khách sạn/resort | 8 | `1.140.466` | **Dim:** `hotels` (5), `room_types` (20), `guests` (229,8K)<br>**Fact:** `bookings` (281K), `ancillary_charges` (534,2K)<br>**Signal:** `room_inventory_daily` (21,9K), `guest_reviews` (68,1K), `competitor_rates_daily` (5,5K) |
| **`06_VUS`** | VUS – 10 trung tâm Anh ngữ | 12 | `2.248.392` | **Dim:** `centers` (10), `courses` (16), `teachers` (221), `classes` (4,4K), `students` (38,1K)<br>**Fact:** `leads` (320,1K), `enrollments` (52,7K), `payments` (92,7K), `attendance` (1,58M)<br>**Signal:** `marketing_spend_monthly` (1,4K), `assessments` (137,8K), `course_surveys` (23K) |
| **`07_GS25`** | GS25 VN – 12 cửa hàng tiện lợi | 12 | `2.595.261` | **Dim:** `stores` (12), `suppliers` (60), `products` (1,5K), `promotions` (92), `members` (30K)<br>**Fact:** `receipts` (643,4K), `receipt_items` (1,49M), `purchase_orders` (8,9K), `purchase_order_lines` (143K)<br>**Signal:** `stock_weekly_top_sku` (230K), `inventory_count_monthly` (4,9K), `waste_log` (44,6K) |
| **`08_IVYmoda`** | IVY moda – 10 cửa hàng + Online | 11 | `799.977` | **Dim:** `locations` (14), `collections` (11), `styles` (505), `skus` (6,2K), `customers` (140K)<br>**Fact:** `orders` (219,4K), `order_lines` (325,6K), `returns` (24,7K)<br>**Signal:** `inventory_monthly` (72,5K), `store_traffic_daily` (10,7K), `livestream_sessions` (427) |
| **`09_Cocoon`** | Cocoon – Danh mục ~46 SKU mỹ phẩm | 13 | `1.126.662` | **Dim:** `products` (46), `production_batches` (818), `customers` (207,4K), `distributors` (B2B)<br>**Fact:** `orders` (273K), `order_items` (523,3K), `returns`, `b2b_invoices`<br>**Signal:** `kol_campaigns` (358), `ad_spend_daily` (4,4K), `reviews` (81,2K), `inventory_writeoffs`, `cs_tickets` |

</div>

### Vì sao quy mô phải đạt `800.000 – 2.500.000` dòng (30–80 MB CSV/case)?
1. **Chặn đứng thao tác sửa tay thủ công:** Sinh viên không thể cuộn mắt nhìn từng dòng Excel để xóa tay, buộc phải học quy trình chuẩn của Data Analyst / BI Engineer (Power Query, SQL, Python/Pandas, DuckDB, hoặc giao việc có kiểm soát cho AI Coding Agent).
2. **Đủ độ lớn thống kê cho Cohort, RFM & Time-Series 36 tháng:** Cho phép bóc tách xu hướng mùa vụ 3 năm (`2023–2025`), thấy rõ điểm gãy trước–sau sự kiện (ví dụ: mở cửa hàng mới tháng 03/2024, cập nhật iOS tháng 03/2025) mà không bị nhiễu mẫu nhỏ.
3. **Chuẩn bị trực tiếp cho Star Schema BI (`SP5`):** Bắt buộc sinh viên thiết kế mô hình `Fact – Dimension` + `Dim_Date` thay vì gộp phẳng tất cả vào 1 sheet duy nhất (vượt ngưỡng 1.048.576 dòng của Excel ở nhiều bảng như `attendance` 1,58M dòng hay `receipt_items` 1,49M dòng!).

---

## 2. Nguyên Tắc Thiết Kế Lược Đồ 3 Tầng Bảng & Tài Liệu Kèm Theo

Khi xây dựng một bộ đề mới bằng script Python (`generators/gen_XX_<brand>.py` với `np.random.default_rng(SEED)` cố định):

1. **Tầng 1 — Bảng Danh mục Chiều (`3–5 Dimension Tables`):**
   - Quy mô vừa và thật (`5–30` chi nhánh/cửa hàng/bưu cục, `30–2.400` sản phẩm/SKU có cả `list_price` và `unit_cost`, `30.000–220.000` khách hàng/bệnh nhân/học viên có `signup_date` và `acquisition_channel`).
2. **Tầng 2 — Bảng Giao dịch Lõi tách Header & Line (`2–4 Core Transactional Fact Tables`):**
   - Luôn tách bảng Header (`orders`, `receipts`, `appointments`, `purchase_orders`) và bảng Chi tiết dòng (`order_items`, `receipt_items`, `visit_services`, `purchase_order_lines`) để kiểm tra năng lực nối bảng đúng cấp độ hạt (*granularity*) — tránh lỗi nhân đôi doanh thu/chi phí vận chuyển khi `JOIN`!
3. **Tầng 3 — Bảng Tín hiệu Vận hành, Chất lượng & Thị trường (`3–5 Operational & Text Signal Tables`):**
   - Phải có ít nhất **01 bảng văn bản phi cấu trúc ngắn** (`reviews`, `customer_feedback`, `complaints`, `cs_tickets`, `guest_reviews`) chứa tiếng Việt tự nhiên để sinh viên dùng AI phân loại chủ đề/cảm xúc ở Buổi 5 và làm nguồn tri thức cho AI Agent ở Buổi 7–8.
   - Phải có ít nhất **01 bảng đối chiếu Kế hoạch vs. Thực tế** (`promised_date` vs `delivered_date`, `scheduled_staff` vs `present_staff`, `book_inventory` vs `counted_inventory`, `declared_weight_g` vs `actual_weight_g`, `competitor_rates_daily` vs `ADR`) để sinh viên phát hiện thất thoát/điểm nghẽn vận hành.
4. **Tự động sinh `ERD.md` và `data_dictionary.md` trực tiếp từ dữ liệu sau khi tiêm lỗi:**
   - **`ERD.md`:** Gồm khối sơ đồ `mermaid` (`erDiagram` khai báo đủ `PK`, `FK` và kiểu dữ liệu), mục **Diễn giải quan hệ** từng cặp khóa ngoại, và mục **Gợi ý mô hình hóa cho BI (lược đồ hình sao)** chỉ rõ bảng nào là `Fact`, bảng nào là `Dimension` + gợi ý tạo `Dim_Date`.
   - **`data_dictionary.md`:** Khai báo giai đoạn dữ liệu, định dạng `CSV, mã hóa UTF-8 (có BOM)`, lời nhắc *"Dữ liệu trích xuất nguyên trạng chưa làm sạch"*, bảng tổng hợp số dòng/số cột thực tế của toàn bộ bảng, và bảng chi tiết từng cột (`Cột | Kiểu | Mô tả | % trống | Ví dụ` — trong đó **`% trống` và `Ví dụ` phải được script Python tính tự động trên chính file CSV thành phẩm** để khớp 100%).

---

## 3. Công Thức Tiêm 2 Tầng Bẫy Vào Script Sinh Dữ Liệu (`generators/gen_XX_*.py`)

### Tầng 1: 11 Lỗi Chất Lượng Dữ Liệu (Tiêm ở bước hậu xử lý `inject_dirty_data()`)
Không tiêm lỗi ngẫu nhiên phá hỏng toàn bộ bảng, mà tiêm theo **tỷ lệ kiểm soát thực tế** để phân biệt rõ sinh viên làm sạch bài bản với sinh viên xóa bừa:

1. **Dòng trùng lặp hoàn toàn (`0,2% – 0,5%` ở bảng Fact chính):** Bốc ngẫu nhiên `~1.200` dòng `orders`/`receipts` chèn lặp lại nguyên xi (ví dụ `Shopee_orders.csv` có đúng `1.203` dòng trùng trên `302.084` dòng).
2. **Thực thể trùng nhưng mang 2 mã khác nhau (`1,2% – 3%` ở bảng Khách hàng/Bệnh nhân/Lead):** Tạo bản ghi `customer_id` mới cho cùng một người nhưng biến đổi nhẹ: họ tên chuyển sang `IN HOA`, hoặc SĐT đổi đầu `09...` thành `+849...`.
3. **Lẫn định dạng ngày giờ (`1% – 5%`):** Trong cột ISO `YYYY-MM-DD HH:MM:SS`, chuyển ngẫu nhiên `~1,5%` dòng sang định dạng Việt Nam `DD/MM/YYYY HH:MM` (ví dụ `4.448` dòng trong `Shopee_orders.csv`).
4. **Tên Tỉnh/Thành phố không chuẩn hóa (`4% – 10%`):** Pha trộn các biến thể gõ tay thực tế: `"TP. Hồ Chí Minh"` vs `"HCM"`, `"Sài Gòn"`, `"tp.hcm"`; `"Khánh Hòa"` vs `"Khánh Hoà"`, `"Khanh Hoa"`, `"Nha Trang"`; `"Bà Rịa - Vũng Tàu"` vs `"BR-VT"`, `"Vũng Tàu"`; `"Thừa Thiên Huế"` vs `"TT Huế"`, `"Huế"`.
5. **Số điện thoại đa định dạng (`~10% – 15%`):** Biến đổi từ chuẩn `0xxxxxxxxx` sang `+84xxxxxxxxx`, `09xx xxx xxx` (có dấu cách), `08xx.xxx.xxx` (có dấu chấm), hoặc mất số `0` đầu (do xuất từ Excel).
6. **Giá trị danh mục lệch chữ hoa/thường (`1% – 6%`):** `"Grab"` / `"GRAB"` / `"grab food"`, `"FB Ads"` / `"facebook"`.
7. **Khoảng trắng thừa đầu/cuối chuỗi (`1,5% – 5%`):** Chèn `" "` ở đầu hoặc cuối `full_name` (`2.759` dòng trong `Shopee_customers.csv`) hoặc tên danh mục để làm gãy phép `JOIN` / `GROUP BY` nếu chưa `TRIM`.
8. **Giá trị thiếu có chủ đích — Phân biệt "Thiếu tự nhiên" và "Thiếu do lỗi":**
   - *Thiếu tự nhiên (cấm xóa/điền bừa):* `voucher_code` trống `72,3%` (đơn không dùng mã giảm giá), `delivered_date` trống `4,6%` (đơn giao thất bại), `customer_id` trống ở POS cửa hàng (khách vãng lai không tích điểm), `actual_weight_g` trống `30%` (chỉ 70% kiện hàng được cân kiểm tra lại).
   - *Thiếu do lỗi:* `email` trống `13,8%`, `province` trống `2,5%`, `unit_cost` trống `2,5%`, `total_amount` trống `0,28%` (nhưng có thể tính lại chính xác từ `subtotal - discount_amount + shipping_fee`!).
9. **Giá trị ngoại lai vô lý (`< 0,1%`):** `birth_date = '1900-01-01'` hoặc `'2099-01-01'`, số lượng âm hoặc quá lớn, `prep_time_min < 0`, đơn giá `= 0`.
10. **Vi phạm logic thứ tự thời gian (`~0,3%`):** `delivered_date < shipped_date` hoặc `paid_date < invoice_date`.
11. **Khóa ngoại "mồ côi" hoặc lệch kiểu chữ (`0,05% – 0,2%`):** Mã `SKU99999` không có trong danh mục `products`, hoặc mã `voucher_code` viết thường (`newbie70k`) không khớp khóa chính viết hoa (`NEWBIE70K`).

---

### Tầng 2: Thiết Kế 6–8 "Vấn Đề Kinh Doanh Ẩn" (`Hidden Business Problems`) Theo Công Thức Liên Kết 4 Chiều
Một "vấn đề ẩn" đạt chuẩn `PRJ301` **KHÔNG BAO GIỜ** nhìn thấy được chỉ bằng 1 lệnh `SUM`/`AVERAGE` trên toàn bảng, mà phải thỏa mãn **4 tiêu chuẩn thiết kế**:

1. **Đòi hỏi kết hợp ít nhất 2–3 bảng + 1 điểm gãy thời gian hoặc phân khúc (`Multi-Table × Breakpoint`):**
   - *Mẫu A — Đánh đổi Chi phí vs. Chất lượng sau một quyết định vận hành:* Từ `07/2024`, chuyển 48% đơn Miền Trung sang hãng vận chuyển giá rẻ `NhanhGo` (cước rẻ hơn 18%) → làm tỷ lệ giao trễ vọt lên `26–29%` (so với `12%`), kéo tăng giao thất bại và review 1–2 sao có từ khóa `"chậm"`, `"NhanhGo"`.
   - *Mẫu B — Bẫy Tăng trưởng Ảo / Săn khuyến mại (`Vanity CAC vs. Negative LTV`):* Chiến dịch `NEWBIE70K` trên TikTok (`09–12/2024`) hoặc KOL Mega có CAC thấp/doanh số đầu cao nhưng biên lợi nhuận đơn đầu âm và tỷ lệ mua lại lần 2 chỉ đạt `14%` (so với `52%` trung bình).
   - *Mẫu C — Ăn mòn nội bộ (`Cannibalization`) hoặc Lệch cung cầu cục bộ:* Mở cửa hàng mới `CH13, CH14` quá gần làm doanh thu `CH03, CH05` sụt `24–27%` nhưng định mức nhập nguyên liệu vẫn giữ như cũ → tỷ lệ hao hủy tăng gấp `1,6` lần.
   - *Mẫu D — Sự cố Kỹ thuật / Lô sản xuất ngầm (`Silent Technical/Batch Regression`):* Sau bản cập nhật iOS `10/03–20/05/2025`, lượt `sessions` và `checkout_started` vẫn bình thường nhưng đơn thành công trên iOS sụt `55%`; hoặc lô `Serum B5` công thức `v2` từ `20/03/2025` làm điểm đánh giá rơi từ `4,40` xuống `3,74` và ticket `"kích ứng da"` tăng vọt.
   - *Mẫu E — Rủi ro Gian lận / Rò rỉ Tài chính vi mô (`Fraud & Leakage Signal`):* Một thu ngân `NV0771` tại `CH11` có tỷ lệ hủy hóa đơn tiền mặt ca tối (`>= 18h`) lên tới `20%` (so với `0,6%` toàn chuỗi); hoặc 6 tài xế bưu cục giữ tiền COD chậm 2–7 ngày; hoặc 22% shop ngành Gia dụng khai thiếu 25–50% khối lượng kiện hàng.
   - *Mẫu F — 1 đến 2 Cơ hội Tăng trưởng & Quy luật Mùa vụ:* Tần suất mua lại cao của ngành Mẹ & Bé, làn sóng khách Hàn Quốc chi tiêu Spa cao ở Đà Nẵng/Nha Trang, hiệu ứng "chờ sale" 12 ngày trước ngày đôi `11/11, 12/12`.
2. **Cài "Manh mối đối thoại mù mờ" vào Mục 3 của RFP:**
   - Ví dụ: Để gợi mở lỗi iOS mà không lộ đáp án, cho Product Owner phát biểu tự tin trong RFP: *"Lượt truy cập app vẫn tốt. Đầu năm 2025 chúng tôi ra bản cập nhật lớn cho iOS với giao diện thanh toán mới."* Đội nào tinh ý nối câu nói đó với bảng `web_traffic_daily × orders (platform='App iOS')` sẽ tìm ra ngay khoản thất thu hàng tỷ đồng!
3. **Định lượng được thành Tiền (`VNĐ/năm`) cho Business Case (`SP2/SP8`):**
   - Mỗi vấn đề ẩn đều tính ra được thiệt hại doanh thu/biên lợi nhuận gộp cụ thể, giúp sinh viên dùng chính con số từ `SP4` làm đầu vào tính ROI cho lộ trình đầu tư (cấm sinh viên tự ước đoán lợi ích cảm tính).
4. **Mở đường trực tiếp cho 2–3 bài toán AI Agent "đúng bài" (`SP6/SP7`):**
   - Vấn đề giao trễ theo hãng × miền → *Agent giám sát SLA vận chuyển & tự đề xuất đổi hãng*; vấn đề bom hàng COD đơn đầu ở 5 tỉnh → *Agent chấm điểm rủi ro COD trước xác nhận*; vấn đề 45% ticket hỏi cách chọn sản phẩm theo loại da / trạng thái đơn → *Agent CSKH kết nối dữ liệu đơn hàng & danh mục SKU có Guardrails bảo vệ PII*.
