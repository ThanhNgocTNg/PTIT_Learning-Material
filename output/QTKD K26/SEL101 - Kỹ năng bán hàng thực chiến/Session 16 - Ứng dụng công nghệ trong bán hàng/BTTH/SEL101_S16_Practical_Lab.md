# Bài tập thực hành: Ứng dụng công nghệ trong bán hàng

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">THỰC HÀNH TẠI LỚP: QUẢN TRỊ PIPELINE BÁN HÀNG CRM & TỰ ĐỘNG HÓA ĐA KÊNH TẠI COOLMATE</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>SEL101 - Kỹ năng bán hàng thực chiến</strong> | Session 16: <strong>Ứng dụng công nghệ trong bán hàng</strong> | Thời lượng thực hành: <strong>60 phút</strong> | Hình thức: Làm việc nhóm 3-4 sinh viên hoặc cá nhân độc lập.
  </p>
</div>

---

> [!NOTE]
> **Ghi chú học thuật**: Toàn bộ số liệu, tên nhân vật và tình huống trong bài thực hành là dữ liệu giả định phục vụ mục đích học tập.

## 1. MỤC TIÊU VÀ ĐẦU RA THỰC HÀNH

- **Mục tiêu năng lực:** Nắm vững cấu trúc hệ thống CRM (Customer Relationship Management) và Phễu bán hàng số (Sales Pipeline); tự thiết kế kịch bản tự động hóa thu hồi giỏ hàng bỏ quên (Abandoned Cart Automation); tính toán các chỉ số đo lường hiệu quả bán hàng trên Dashboard (Conversion Rate, AOV, CAC, Repeat Purchase Rate); thiết kế quy trình đồng bộ dữ liệu khách hàng đa kênh (Omnichannel CRM Sync) để cá nhân hóa chăm sóc sau bán.
- **Đầu vào (Input):** Dữ liệu vận hành kinh doanh đa kênh (Website D2C, Shopee, TikTok Shop, Fanpage/Zalo) của Thương hiệu Thời trang Nam Coolmate *(Dữ liệu giả định phục vụ mục đích học tập)*.
- **Sản phẩm đầu ra bắt buộc (Output):**
  1. Bảng định nghĩa tiêu chí chuyển đổi 5 giai đoạn Phễu bán hàng số trên CRM.
  2. Kịch bản Tự động hóa 3 điểm chạm trong 24 giờ thu hồi giỏ hàng bỏ quên.
  3. Bảng tính toán các chỉ số KPI bán hàng tháng và nhận định sức khỏe phễu.
  4. Lưu đồ Quy trình Đồng bộ Dữ liệu Khách hàng Đa kênh & Phân luồng Chăm sóc tự động trên CRM.

---

## 2. BỐI CẢNH VÀ DỮ LIỆU TÌNH HUỐNG THỰC HÀNH

Coolmate vận hành mô hình bán hàng trực tiếp tới người tiêu dùng (D2C) kết hợp đa kênh: Website Coolmate.me (45% doanh thu), Sàn TMĐT Shopee/Lazada (35% doanh thu), và TikTok Shop (20% doanh thu).

**Số liệu vận hành tháng vừa qua và các điểm nghẽn hiện tại *(Dữ liệu giả định phục vụ học tập)*:**
- **Dữ liệu phễu Website tháng qua:**
  - Tổng lượng truy cập xem sản phẩm (Traffic): **450.000 lượt**.
  - Số lượt thêm sản phẩm vào giỏ hàng (Add-to-cart): **65.000 giỏ hàng**.
  - Số giỏ hàng bị bỏ quên chưa thanh toán (Abandoned Carts): **46.800 giỏ hàng** (chiếm 72%).
  - Tổng số đơn hàng thanh toán thành công (Won Orders): **18.200 đơn hàng**.
  - Tổng doanh thu đạt được trên Website: **7.280.000.000 VNĐ**.
  - Tổng chi phí Marketing & Bán hàng thu hút khách mới: **1.820.000.000 VNĐ**, mang về **14.000 khách hàng mua lần đầu** (còn lại 4.200 đơn đến từ khách hàng cũ quay lại mua).
- **Điểm nghẽn dữ liệu đa kênh:** Khách hàng đã mua hàng nhiều lần trên Shopee/TikTok khi nhắn tin qua Fanpage Facebook hoặc Zalo OA để hỏi đổi size thì nhân viên CSKH không tra cứu được lịch sử mua hàng ngay trên một màn hình, phải mở từng file Excel/Google Sheets đối chiếu thủ công mất 5–7 phút/khách, dẫn đến tỷ lệ hủy đơn trước khi giao là 6,5%.

Bạn trong vai trò Chuyên viên Quản trị Vận hành Bán hàng & CRM (Sales Operations & CRM Executive) tại Coolmate, hãy thực hiện 4 nhiệm vụ thực hành dưới đây.

---

## 3. NHIỆM VỤ THỰC HÀNH

### Task 1: Vận dụng cơ bản
Hãy thiết lập bảng định nghĩa cho **5 giai đoạn của Phễu bán hàng số (Digital Sales Pipeline)** tại Coolmate:
- **Giai đoạn 1:** Khách hàng Tiềm năng Thô (Visitor / Unqualified Lead).
- **Giai đoạn 2:** Lead Đủ điều kiện Tiếp thị (MQL - Marketing Qualified Lead).
- **Giai đoạn 3:** Lead Đủ điều kiện Bán hàng (SQL / Checkout Initiated).
- **Giai đoạn 4:** Cơ hội Bán hàng (Opportunity / Pending Payment & Confirmation).
- **Giai đoạn 5:** Chốt đơn Thành công (Closed-Won).
*Yêu cầu:* Với mỗi giai đoạn, sinh viên tự xác định rõ: (1) Hành vi cụ thể của khách hàng trên hệ thống, (2) Dữ liệu thu thập được trên CRM, và (3) Tiêu chí vượt cổng (Stage Gate) để chuyển sang giai đoạn kế tiếp.

### Task 2: Vận dụng chuyên sâu
Để giải quyết bài toán **46.800 giỏ hàng bị bỏ quên (72%)**, hãy tự thiết kế **Kịch bản Tự động hóa Thu hồi Giỏ hàng (Abandoned Cart Automation Flow)** gồm 3 điểm chạm trong vòng 24 giờ kể từ lúc khách rời trang thanh toán:
1. Xác định thời điểm kích hoạt (Trigger Time: ví dụ sau 1 giờ, 8 giờ, 24 giờ) và kênh gửi (App Notification, Zalo ZNS, Email...) cho từng điểm chạm.
2. Tự soạn nội dung thông điệp cụ thể (tiêu đề + lời nhắn ngắn gọn) cho cả 3 điểm chạm theo cấp độ tâm lý tăng dần (từ nhắc nhở hỗ trợ kỹ thuật/size số ➔ củng cố niềm tin bằng đánh giá thực tế ➔ ưu đãi giới hạn thời gian).
3. Nêu điều kiện tự động dừng kịch bản (Stop Condition) để không gửi tin nhắn làm phiền nếu khách hàng đã hoàn tất thanh toán ở điểm chạm trước đó.

### Task 3: Phân tích
Dựa trên số liệu tháng vừa qua tại Mục 2, hãy tính toán và phân tích các chỉ số hiển thị trên **Sales Analytics Dashboard**:
1. **Tỷ lệ Chuyển đổi Tổng thể (Overall Conversion Rate %)** từ Traffic sang Đơn hàng thành công, và **Tỷ lệ Chuyển đổi từ Giỏ hàng sang Đơn hàng thành công (Cart-to-Order Rate %)**.
2. **Giá trị Đơn hàng Trung bình (AOV - Average Order Value):** `Tổng doanh thu / Tổng số đơn hàng thành công`.
3. **Chi phí Thu hút Một Khách hàng Mới (CAC - Customer Acquisition Cost):** `Tổng chi phí Marketing & Bán hàng / Số khách hàng mới`.
4. **Tỷ lệ Đơn hàng từ Khách mua lại (Repeat Order Share %):** Tính tỷ trọng đơn hàng từ khách cũ trên tổng số 18.200 đơn hàng, và giải thích vì sao nếu chỉ dựa vào đơn hàng đầu tiên (với AOV và CAC vừa tính được) thì doanh nghiệp thương mại điện tử bắt buộc phải đẩy mạnh chăm sóc khách hàng mua lặp lại để có lãi ròng.

### Task 4: Sáng tạo
Thay vì để nhân viên CSKH phải tra cứu thủ công trên nhiều file rời rạc, hãy thiết kế **Quy trình Đồng bộ Dữ liệu Khách hàng Đa kênh về CRM Trung tâm (Omnichannel Customer Profile & Post-Purchase Workflow)** theo 3 bước:
1. **Định danh hợp nhất khách hàng (Unified Customer ID):** Đề xuất trường dữ liệu định danh chung (ví dụ: Số điện thoại di động) để hệ thống CRM tự động gộp lịch sử mua hàng của cùng 1 khách từ Website, Shopee, TikTok Shop và Zalo OA về một Hồ sơ Khách hàng 360 độ duy nhất.
2. **Giao diện hỗ trợ nhân viên tư vấn (Agent Desktop View):** Khi khách hàng nhắn tin qua Fanpage/Zalo yêu cầu đổi size hoặc hỏi sản phẩm, màn hình CRM của nhân viên tư vấn cần tự động hiển thị 04 thông tin quan trọng nào của khách để nhân viên phản hồi ngay trong 30 giây?
3. **Quy tắc phân luồng chăm sóc tự động sau mua (Post-Purchase Trigger):** Thiết lập 02 quy tắc tự động trên CRM sau khi đơn hàng chuyển sang trạng thái *Giao hàng thành công* (ví dụ: lúc nào gửi tin nhắn hướng dẫn bảo quản/khảo sát CSAT, lúc nào gắn thẻ VIP cho khách mua từ lần thứ 3 trở lên).

---

## 4. TIÊU CHÍ ĐÁNH GIÁ VÀ HƯỚNG DẪN CHẤM ĐIỂM (RUBRIC)

Thang điểm tổng: 10.0 điểm. Tiêu chí chấm điểm được phân rã chi tiết dưới dạng văn bản Markdown thuần túy:

1. Tiêu chí Đánh giá Task 1: Vận dụng cơ bản (2.5 điểm)
- Định nghĩa rõ ràng hành vi khách hàng và dữ liệu ghi nhận tại cả 5 giai đoạn của phễu CRM (1.25 điểm).
- Xác định đúng tiêu chí vượt cổng (Stage Gate) giữa các giai đoạn (1.25 điểm).

2. Tiêu chí Đánh giá Task 2: Vận dụng chuyên sâu (2.5 điểm)
- Thiết kế chuỗi 3 điểm chạm trong 24 giờ có lựa chọn kênh và nhịp thời gian hợp lý (1.0 điểm).
- Nội dung thông điệp tự nhiên, đi từ hỗ trợ sang thúc đẩy hành động và nêu rõ điều kiện dừng tự động khi khách đã mua (1.5 điểm).

3. Tiêu chí Đánh giá Task 3: Phân tích (2.5 điểm)
- Tính toán chính xác các chỉ số: Overall Conversion Rate = `18.200 / 450.000 = 4,04%`; Cart-to-Order Rate = `18.200 / 65.000 = 28%`; AOV = `7.280.000.000 / 18.200 = 400.000 VNĐ/đơn`; CAC = `1.820.000.000 / 14.000 = 130.000 VNĐ/khách mới`; Tỷ trọng đơn từ khách cũ = `4.200 / 18.200 = 23,08%` (1.5 điểm).
- Phân tích đúng mối quan hệ giữa CAC (130.000đ), AOV (400.000đ) và vai trò quyết định của tỷ lệ mua lặp lại đối với biên lợi nhuận dài hạn (1.0 điểm).

4. Tiêu chí Đánh giá Task 4: Sáng tạo (2.5 điểm)
- Thiết kế hợp lý cơ chế gộp hồ sơ khách hàng đa kênh qua trường định danh (Số điện thoại) và xác định đúng 4 thông tin cần hiển thị trên màn hình tư vấn viên (1.25 điểm).
- Thiết lập 2 quy tắc tự động hóa chăm sóc sau mua rõ ràng, giải quyết trực tiếp điểm nghẽn thao tác thủ công của đội ngũ (1.25 điểm).
