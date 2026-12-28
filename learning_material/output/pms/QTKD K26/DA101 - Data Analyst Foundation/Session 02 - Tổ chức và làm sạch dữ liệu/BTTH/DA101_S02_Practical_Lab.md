# Bài thực hành Session 02: Tổ chức và Làm sạch Dữ liệu Cơ bản tại Coolmate

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 02 — Tổ chức và làm sạch dữ liệu (Buổi Lý thuyết)
- **Chuẩn đầu ra liên kết:** `CLO2`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức:** Cá nhân
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S02_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Tổ chức bảng dữ liệu theo chuẩn phân tích (1 dòng tiêu đề duy nhất, không gộp ô, tách biệt tab dữ liệu gốc và tab xử lý) và kiểm tra kiểu dữ liệu bằng nhóm hàm kiểm định cơ bản (`ISNUMBER`, `ISTEXT`, `ISDATE`).
- Nhận diện nhanh các nhóm lỗi dữ liệu cơ bản bằng **Conditional Formatting** (quy tắc có sẵn) và **Filter**.
- Thực hiện thành thạo **Remove Duplicates**, **Find & Replace** và **Data Validation** trên Google Sheets để làm sạch bảng đơn hàng và ngăn lỗi nhập liệu tái diễn.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Quản trị Dữ liệu Vận hành (Operations Data Executive)** tại **Coolmate**.

### Tình huống kinh doanh
Cuối tuần bán hàng tháng 3/2025, bộ phận Vận hành xuất tệp đơn hàng tổng hợp từ 3 kênh (`Website Coolmate`, `Shopee Mall`, `TikTok Shop`) để chuẩn bị bàn giao cho phòng Kế toán tính doanh thu thực nhận. Tuy nhiên, Trưởng bộ phận phát hiện tổng số lượng sản phẩm bị đội lên bất thường, đơn giá một số dòng thiếu chữ số 0 và tên tỉnh/thành phố bị phân tán thành nhiều biến thể. Bạn cần làm sạch bộ dữ liệu 450 dòng thô này trong 60 phút và thiết lập hàng rào khóa lỗi nhập liệu trước khi bàn giao.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 02):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1r-elwpBD6dxgS1nY9extOMB3-5hJ3gHC)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`coolmate_raw_orders_basic.csv`** *(450 dòng × 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1LDbR6PD-s9ndArBhnUcKOIc-J6S-ChfGC_PML-za1pY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1z2c7piyHLGUq3hYiOZBb4-7MDfc-BtcJ/view)
  - **`coolmate_product_price_list.csv`** *(5 dòng × 8 cột — Bảng giá niêm yết chuẩn cho 5 dòng sản phẩm: `Áo thun thể thao` 199.000 VNĐ, `Quần Short thể thao` 249.000 VNĐ, `Combo 3 Quần lót nam` 299.000 VNĐ, `Áo Polo Café` 329.000 VNĐ, `Áo khoác gió` 449.000 VNĐ)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/18Ju2vyO-17dh41UpM9VjliPVei8ea0xsi1RTExn93U8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1GAaLk8c9jF0qN8n5lc-udijuK5X7U_mN/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19U6ieKK7AVhnxCRawzdMQbRBlc91KnaZ/view)

#### Bảng trích xuất mẫu `coolmate_raw_orders_basic.csv` (5/450 dòng đầu × 9 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date | Customer_Name | City | Channel | Product_Category | Quantity | Unit_Price_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| CM25-1263 | 2025-03-15 | Nguyễn Bảo Đạt | Da Nang | TikTok Shop | Combo 3 Quần lót nam | 1 | 299000 | Hoàn thành |
| CM25-1380 | 2025-03-08 | Trịnh Mai Kiệt | Đà Nẵng | Shopee Mall | Áo khoác gió | 1 | 449000 | Hoàn thành |
| CM25-1023 | 2025-03-23 | Trịnh Anh Giang | TP.HCM | Shopee Mall | Combo 3 Quần lót nam | 1 | 299000 | hoàn thành |
| CM25-1418 | 2025-03-15 | Đinh Hải Sơn | Hà Nội | Website Coolmate | Combo 3 Quần lót nam | 3 | 299000 | Hoàn thành |
| CM25-1435 | 2025-03-01 | Bùi Quốc Giang | Da Nang | Shopee Mall | Áo khoác gió | 3 | 449000 | hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`coolmate_raw_orders_basic.csv`:** **450 dòng thô** → sau khi loại **15 dòng trùng `Order_ID`** còn **435 đơn duy nhất**.
- **Thống kê lỗi (tính sau khử trùng trên 435 đơn duy nhất):**
  - Lỗi số lượng: **4 dòng `Quantity` âm/bằng 0/rỗng** và **2 dòng `Quantity` ngoại lai** (tổng 6 dòng số lượng bất hợp lệ).
  - Lỗi đơn giá: **5 dòng `Unit_Price_VND` thiếu chữ số 0** (đối chiếu sửa chuẩn theo `coolmate_product_price_list.csv`).
  - Lỗi giá trị thiếu: **5 ô trống `City`** (bản thô trước khử trùng có 7 ô trống) và **3 ô trống `Order_Status`**.
- **Phân bổ trạng thái sau khử trùng (435 đơn):** `Hoàn thành` (**305** đơn), `Đang giao` (**83** đơn), `Đã hủy` (**44** đơn), `(Trống)` (**3** đơn).
- **Doanh thu thực nhận hợp lệ (chỉ tính đơn `Hoàn thành` có số lượng hợp lệ):** **301 đơn** — Tổng doanh thu thuần: **176,492,000 VNĐ**. *(Lưu ý phân biệt nghiệp vụ: tổng giá trị đơn đặt hàng có số lượng hợp lệ trên mọi trạng thái [GMV] là 429 đơn — 246,721,000 VNĐ, nhưng báo cáo doanh thu kế toán chỉ ghi nhận các đơn `Hoàn thành`).*
- **`coolmate_product_price_list.csv`:** Bảng giá niêm yết chuẩn gồm **5 dòng** (`CM-AT`, `CM-QS`, `CM-CB`, `CM-PL`, `CM-AK`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 60 phút)

### Nhiệm vụ 1: Khởi tạo bảng chuẩn, kiểm tra kiểu dữ liệu và tô màu phát hiện lỗi (10 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S02_[HoTen]_[MaSV]`, nhập `coolmate_raw_orders_basic.csv` vào tab `01_Raw_Data` (đóng băng dòng 1), sau đó nhân bản sang tab `02_Clean_Data` để thao tác.
2. Kiểm tra nhanh kiểu dữ liệu bằng hàm kiểm định trên 3 dòng mẫu (`ISDATE` cho `Order_Date`, `ISTEXT` cho `City`, `ISNUMBER` cho `Quantity` và `Unit_Price_VND`).
3. Thiết lập **03 quy tắc Conditional Formatting** trên tab `02_Clean_Data` trước khi sửa lỗi:
   - Quy tắc có sẵn: Bôi màu ô rỗng (`Is empty`) trên toàn bảng `A2:I451`.
   - Quy tắc có sẵn: Bôi màu cột `Quantity` (`G2:G451`) với điều kiện `Less than or equal to 0` hoặc `Greater than 50`.
   - Quy tắc phát hiện trùng `Order_ID` (`A2:A451`): chọn *Custom formula is* và **dán sẵn công thức mẫu** `=COUNTIF($A$2:$A$500, A2)>1` *(lưu ý: công thức được cung cấp sẵn để sinh viên áp dụng trực tiếp; hàm `COUNTIF` sẽ được học chi tiết ở Session 06)*.

### Nhiệm vụ 2: Loại bỏ trùng lặp và chuẩn hóa danh mục nhất quán (15 phút — Vận dụng nâng cao — 30%)
1. Sử dụng **Data → Data cleanup → Remove duplicates** dựa trên cột khóa `Order_ID` để xóa 15 dòng trùng lặp; xác nhận bảng còn đúng **435 đơn duy nhất**.
2. Sử dụng **Find and Replace (`Ctrl + H`)** (bật *Match entire cell contents* khi cần) để chuẩn hóa đồng nhất:
   - Cột `City` về danh sách tỉnh/thành thống nhất có dấu (`Hà Nội`, `TP.HCM`, `Đà Nẵng`, `Hải Phòng`, `Cần Thơ`).
   - Cột `Order_Status` về 3 nhãn chuẩn viết hoa chữ đầu (`Hoàn thành`, `Đang giao`, `Đã hủy`).

### Nhiệm vụ 3: Dùng Filter xử lý thiếu, sai giá, ngoại lai và đối soát Trước – Sau (20 phút — Phân tích — 30%)
Bật bộ lọc (`Filter`) trên tab `02_Clean_Data` để rà soát và xử lý theo đúng nguyên tắc nghiệp vụ:
1. **Đơn giá thiếu số 0 (`Unit_Price_VND`):** Lọc tìm 5 dòng có đơn giá bất thường, đối chiếu theo cột `Product_Category` trong `coolmate_product_price_list.csv` để điều chỉnh đúng về giá niêm yết chuẩn (`199000`, `249000`, `299000`, `329000`, `449000`).
2. **Giá trị thiếu (`City`, `Order_Status`):** Lọc các ô rỗng (5 ô `City`, 3 ô `Order_Status`) và gắn nhãn chuẩn `"Chưa xác định"` (không tự ý suy đoán thông tin).
3. **Số lượng bất hợp lệ (`Quantity` rỗng, `<= 0` hoặc ngoại lai):** Thêm cột `Data_Flag` ở cột `J`, gắn nhãn `"Loại - Lỗi số lượng"` cho 6 dòng lỗi và `"Hợp lệ"` cho 429 dòng còn lại. Lọc đồng thời `Data_Flag = "Hợp lệ"` và `Order_Status = "Hoàn thành"`, kiểm tra trên Status Bar số đơn hợp lệ (**301 đơn**).
4. Hoàn thiện bảng đối chiếu **Trước và Sau làm sạch** vào Phiếu trình bày.

### Nhiệm vụ 4: Thiết lập hàng rào Data Validation chống tái diễn lỗi (15 phút — Sáng tạo — 20%)
Trên tab `02_Clean_Data`, thiết lập bộ quy tắc **Data Validation** ở chế độ chặn nhập sai (`Reject the input`):
1. Tạo danh sách thả xuống (`Dropdown`) cho cột `City` (`Hà Nội`, `TP.HCM`, `Đà Nẵng`, `Hải Phòng`, `Cần Thơ`, `Chưa xác định`) và `Order_Status` (`Hoàn thành`, `Đang giao`, `Đã hủy`, `Chưa xác định`).
2. Thiết lập ràng buộc số nguyên hợp lệ (`Between 1 and 50`) cho cột `Quantity`.
3. Kiểm thử bằng cách thử nhập một giá trị sai vào dòng trống ngay dưới bảng để xác nhận hệ thống từ chối, sau đó xóa dòng thử nghiệm.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S02_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Nguyên trạng 450 dòng thô ban đầu.
   - Tab `02_Clean_Data`: Đã loại trùng còn 435 dòng, chuẩn hóa `City` và `Order_Status`, sửa 5 dòng đơn giá theo bảng giá niêm yết, gắn cột `Data_Flag` và cài đặt đủ `Data Validation`.
2. **Phiếu trình bày bài làm:** Hoàn thành `BTTH/DA101_S02_Phieu_Trinh_Bay_Bai_Lam.md` kèm đường dẫn Google Sheets ở chế độ `Viewer`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Thiết lập bảng chuẩn, kiểm định kiểu dữ liệu và Conditional Formatting (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Giữ nguyên `01_Raw_Data`, kiểm định đúng kiểu dữ liệu và thiết lập đủ 3 quy tắc Conditional Formatting hoạt động chính xác.
  - *Khá (1.4 – 1.7):* Đủ cấu trúc bảng nhưng thiếu 1 trong 3 quy tắc tô màu hoặc phạm vi vùng áp dụng bị lệch.
  - *Trung bình (1.0 – 1.3):* Chỉ tìm lỗi bằng mắt thường, không dùng Conditional Formatting.
  - *Chưa đạt (< 1.0):* Sửa đè trực tiếp lên `01_Raw_Data`.
- **Tiêu chí 2 — Remove Duplicates và chuẩn hóa danh mục nhất quán (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Loại bỏ chính xác 15 dòng trùng `Order_ID` (còn 435 đơn); 100% giá trị `City` và `Order_Status` chuẩn hóa đồng nhất.
  - *Khá (2.1 – 2.6):* Loại trùng đúng nhưng còn sót 1–2 biến thể nhỏ ở `City` hoặc `Order_Status`.
  - *Trung bình (1.5 – 2.0):* Loại trùng sai cột khóa hoặc chuẩn hóa thủ công thiếu nhất quán.
  - *Chưa đạt (< 1.5):* Vẫn còn bản ghi trùng lặp và nhiều biến thể danh mục chưa xử lý.
- **Tiêu chí 3 — Xử lý giá trị thiếu/sai giá/ngoại lai và đối soát Control Totals (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Sửa đúng 5 dòng đơn giá theo `coolmate_product_price_list.csv`, xử lý minh bạch ô trống và 6 dòng lỗi số lượng bằng `Data_Flag`, không tự ý điền số liệu thiếu căn cứ; đối soát đúng 301 đơn Hoàn thành hợp lệ (176,492,000 VNĐ).
  - *Khá (2.1 – 2.6):* Xử lý đúng phần lớn lỗi nhưng còn sót 1 dòng lỗi giá hoặc nhầm giữa GMV và doanh thu đơn Hoàn thành.
  - *Trung bình (1.5 – 2.0):* Tự ý xóa toàn bộ dòng lỗi làm mất dấu vết đối soát hoặc điền số liệu tùy tiện.
  - *Chưa đạt (< 1.5):* Bỏ qua các giá trị âm, ngoại lai và đơn giá sai.
- **Tiêu chí 4 — Thiết lập Data Validation phòng ngừa lỗi (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Cài đủ quy tắc Data Validation (`City`, `Order_Status`, `Quantity`) ở chế độ `Reject the input` và kiểm thử thành công.
  - *Khá (1.4 – 1.7):* Cài đặt đúng nhưng để chế độ `Show a warning` thay vì chặn nhập sai.
  - *Trung bình (1.0 – 1.3):* Chỉ tạo Dropdown cho 1 cột.
  - *Chưa đạt (< 1.0):* Không thiết lập Data Validation.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Kiểm tra nhanh danh sách giá trị duy nhất bằng bộ lọc trên cột `City` và `Order_Status` ở tab `02_Clean_Data` để chắc chắn không còn biến thể trùng nghĩa.
- Đảm bảo tệp Google Sheets mở quyền xem (`Viewer`) cho giảng viên trước khi gắn link vào Phiếu trình bày.
