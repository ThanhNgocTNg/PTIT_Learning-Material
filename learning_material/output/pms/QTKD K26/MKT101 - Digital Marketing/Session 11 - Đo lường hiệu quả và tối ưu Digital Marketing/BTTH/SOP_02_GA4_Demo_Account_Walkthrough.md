# DIGITAL TOOLKIT SOP 02: HƯỚNG DẪN TRUY CẬP VÀ ĐỌC BÁO CÁO GOOGLE ANALYTICS 4 (GA4 DEMO ACCOUNT)

> **Học phần:** MKT101 - Digital Marketing | **Session 11:** Đo Lường Hiệu Quả & Tối Ưu Digital Marketing  
> **Nền tảng thực hành:** Google Analytics 4 Official Demo Account (Google Merchandise Store)  
> **Áp dụng:** Sinh viên thực hành trích xuất số liệu thực tế để cập nhật vào `Tab 8 - KPI & GA4 Optimization` trong Master Project Workbook.

---

## 1. MỤC TIÊU BÀI THỰC HÀNH
1. Truy cập thành công tài khoản Google Analytics 4 Demo chính thức của Google (dữ liệu thương mại điện tử thực tế của Google Merchandise Store).
2. Đọc hiểu và phân tích 2 báo cáo tiêu chuẩn cốt lõi cùng hành trình chuyển đổi cơ bản trên GA4:
   - **Báo cáo Thu nạp lưu lượng (`Traffic acquisition`):** Nguồn kênh nào mang lại nhiều người dùng, phiên tương tác và doanh thu nhất?
   - **Báo cáo Trang và màn hình (`Pages and screens`):** Trang sản phẩm hoặc nội dung nào thu hút thời gian xem cao hay đang có tỷ lệ thoát lớn?
   - **Chẩn đoán điểm rớt phễu mua hàng cơ bản (`Purchase journey`):** Xác định khâu gây thất thoát người mua lớn nhất để áp dụng quy trình 3 bước tối ưu.

---

## 2. CÁC BƯỚC THAO TÁC TRỰC QUAN TRÊN GA4 DEMO ACCOUNT

### BƯỚC 1: KÍCH HOẠT TÀI KHOẢN GA4 DEMO CHÍNH THỨC
1. Đăng nhập tài khoản Google cá nhân trên trình duyệt máy tính.
2. Truy cập đường dẫn chính thức của Google: `https://analytics.google.com/analytics/web/demoAccount`
3. Chọn thuộc tính: **`Google Analytics 4 property: Google Merchandise Store (web data)`**.
4. Quan sát tổng quan số lượng Người dùng (`Users`), Số sự kiện (`Event count`) và Tổng doanh thu (`Total revenue`).

---

### BƯỚC 2: ĐỌC BÁO CÁO THU NẠP LƯU LƯỢNG (TRAFFIC ACQUISITION)
1. Tại thanh điều hướng bên trái, chọn **Reports (Báo cáo)** -> **Acquisition (Thu nạp)** -> **Traffic acquisition (Thu nạp lưu lượng truy cập)**.
2. Chọn khoảng thời gian góc trên bên phải: **Last 30 days (30 ngày qua)** -> Nhấn **Apply**.
3. Đối chiếu bảng dữ liệu mẫu theo nhóm kênh mặc định (`Session default channel group`):

<div class="overflow-x-auto">

| Nhóm kênh mặc định (Channel Group) | Users | Sessions | Engagement Rate | Conversions (Key Events) | Total Revenue |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Direct** | 42.500 | 58.000 | 62,4% | 1.850 | \$45.200 |
| **2. Organic Search** | 35.200 | 49.100 | 58,1% | 1.420 | \$38.900 |
| **3. Paid Search** | 18.400 | 25.600 | 65,8% | 980 | \$28.400 |
| **4. Paid Social** | 12.100 | 16.800 | 41,2% | 210 | \$6.500 |
| **5. Referral** | 8.900 | 12.300 | 68,5% | 520 | \$14.200 |
| **6. Organic Social** | 4.200 | 5.800 | 36,5% | 65 | \$1.800 |

</div>

*Ghi chú: Bảng số liệu minh họa trích xuất phục vụ mục đích học tập.*

---

### BƯỚC 3: KIỂM TRA BÁO CÁO TRANG (`PAGES AND SCREENS`) & ĐIỂM RỚT PHỄU CƠ BẢN
1. Vào **Reports (Báo cáo)** -> **Engagement (Mức độ tương tác)** -> **Pages and screens** để xác định các trang sản phẩm có lượt xem cao nhưng thời gian tương tác thấp.
2. Vào mục **Monetization (Kiếm tiền)** -> **Purchase journey (Hành trình mua hàng)** để quan sát tỷ lệ chuyển tiếp tự nhiên qua các bước mua sắm chuẩn:

```mermaid
flowchart TD
    S1["Bước 1: Bắt đầu phiên (Session start) - 100.000 người dùng (100%)"] --> S2
    S2["Bước 2: Xem sản phẩm (View item) - 45.000 người dùng (Tỷ lệ hụt: 55%)"] --> S3
    S3["Bước 3: Thêm vào giỏ (Add to cart) - 12.000 người dùng (Tỷ lệ hụt: 73,3%)"] --> S4
    S4["Bước 4: Bắt đầu thanh toán (Begin checkout) - 6.500 người dùng (Tỷ lệ hụt: 45,8%)"] --> S5
    S5["Bước 5: Hoàn tất đơn hàng (Purchase) - 3.200 người dùng (CVR toàn phễu: 3,2%)"]
```

3. **Áp dụng Quy trình 3 bước tối ưu:**
   - **Bước 1 (Đọc dữ liệu):** Tỷ lệ chuyển đổi toàn phễu đạt $3.200 / 100.000 = 3,2\%$, nhưng kênh `Organic Social` và `Paid Social` có `Engagement Rate` thấp dưới 42%.
   - **Bước 2 (Chẩn đoán điểm nghẽn):** Mức suy giảm lớn nhất diễn ra từ bước *Xem sản phẩm* sang *Thêm vào giỏ hàng* (giảm 73,3% lượng người xem).
   - **Bước 3 (Đề xuất hành động):** Bổ sung hình ảnh thực tế/đánh giá người mua ngay trên trang sản phẩm, ghim nút "Thêm vào giỏ" nổi bật trên màn hình di động và minh bạch phí giao hàng sớm.

---

## 3. CHECKLIST HOÀN THÀNH BÀI THỰC HÀNH
- Chụp ảnh màn hình báo cáo **Traffic acquisition** và **Pages and screens** trong khoảng 30 ngày gần nhất.
- Phân biệt rõ cặp chỉ số bề nổi (Vanity Metrics) và chỉ số hành động (Actionable Metrics: CTR, Engagement Rate, CVR, CPA, ROAS).
- Điền kết quả chẩn đoán điểm rớt phễu và 03 hành động tối ưu cụ thể vào **`Tab 8 - KPI & GA4 Optimization`** của Master Project Workbook.
