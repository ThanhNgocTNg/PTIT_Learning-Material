# -*- coding: utf-8 -*-
"""
generate_labs_and_worksheets.py
Generates 12 Practical Labs and 12 companion Worksheets for MKT101 (Syllabus Ver 2):
  - Session 01 (Coolmate): Phân tích hệ sinh thái POEM và Touchpoint
  - Session 02 (Biti's Hunter & Ananas): Digital Marketing Audit (Tab 1 Workbook)
  - Session 03 (Highlands Coffee): Thu thập dữ liệu nền cho Customer Persona
  - Session 04 (The Coffee House): Customer Persona + Customer Journey Map (Tab 2 Workbook)
  - Session 05 (VinFast): Thiết lập Mục tiêu SMART & Định vị thương hiệu số (Tab 3 Workbook)
  - Session 06 (Shopee): Xây dựng chiến lược kênh Digital Marketing (Tab 4 Workbook)
  - Session 07 (ShopeeFood): Xây dựng Content Strategy & Social Media Plan (Tab 5 Workbook)
  - Session 08 (Đồ án giữa môn): Đánh giá và bảo vệ chiến lược chặng 1
  - Session 09 (CellphoneS): Đánh giá Website/Landing Page & Đề xuất tối ưu SEO/Chuyển đổi (Tab 6 Workbook)
  - Session 10 (CellphoneS): Lập Kế hoạch hành động và Dự toán ngân sách 1 tháng (Tab 7 Workbook)
  - Session 11 (Shopee / GA4): Đọc dữ liệu GA4 Demo Account & Tối ưu phễu (Tab 8 Workbook)
  - Session 12 (Final Project): Hoàn thiện và Bảo vệ Kế hoạch Digital Marketing hoàn chỉnh
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

BASE_DIR = str(REPO_ROOT)
COURSE_DIR = os.path.join(BASE_DIR, "Học liệu đầu ra", "QTKD K26", "MKT101 - Digital Marketing")

LABS_DATA = [
    # SESSION 01
    {
        "session_folder": "Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số",
        "lab_file": "MKT101_S01_Practical_Lab.md",
        "worksheet_file": "MKT101_S01_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "01",
        "title": "Phân tích hệ sinh thái Digital Marketing (POEM) và Điểm chạm (Touchpoints)",
        "duration": "30 phút",
        "type": "Lý thuyết kết hợp thực hành tại lớp",
        "enterprise": "Coolmate",
        "clo": "CLO1",
        "lab_content": """# Bài Thực Hành Buổi 01: Phân tích Hệ Sinh Thái Digital Marketing (POEM) và Điểm Chạm (Touchpoints)

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số
- **Thời lượng:** 30 phút thực hành tại lớp
- **Hình thức làm việc:** Cá nhân hoặc Nhóm nhỏ (2-3 sinh viên)
- **Doanh nghiệp nghiên cứu:** Coolmate (Thương hiệu thời trang nam D2C)
- **Chuẩn đầu ra đáp ứng:** CLO1 (Giải thích được các khái niệm, vai trò, kênh và hoạt động cơ bản của Digital Marketing)

---

## 1. Mục tiêu bài thực hành
- Nhận diện và phân loại đúng các kênh tiếp thị số của Coolmate theo mô hình POEM (Paid - Owned - Earned Media).
- Chỉ ra các điểm chạm số (Touchpoints) nổi bật của khách hàng trong suốt hành trình mua sắm từ Nhận biết tới Sau mua.
- Phân tích rủi ro phụ thuộc đơn kênh và đề xuất cách thức phối hợp đa kênh tạo tăng trưởng bền vững.

---

## 2. Bối cảnh doanh nghiệp thực tế: Coolmate
Coolmate là thương hiệu thời trang nam trực tuyến tiên phong tại Việt Nam theo mô hình Direct-to-Consumer (D2C). Thay vì vận hành chuỗi cửa hàng vật lý, Coolmate xây dựng hệ sinh thái tiếp thị số đa kênh:
- Website thương mại điện tử mượt mà trên di động với chính sách đổi trả 60 ngày miễn phí.
- Kênh quảng cáo trả phí trên Meta Ads, Google Ads và TikTok Ads.
- Hàng chục nghìn bài đánh giá tự nhiên từ khách hàng và nội dung video mở hộp trên mạng xã hội.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Phân loại Hệ sinh thái Kênh theo mô hình POEM (2.5 điểm)**
  Truy cập Google Search và quan sát sự hiện diện số của Coolmate. Liệt kê ít nhất 2 kênh cụ thể cho mỗi nhóm trong mô hình POEM: Paid Media (Kênh trả phí), Owned Media (Kênh sở hữu), và Earned Media (Kênh lan tỏa).

- **Task 2: Xác định Điểm chạm Số (Touchpoints) theo Hành trình Khách hàng (2.5 điểm)**
  Chỉ ra 4 điểm chạm số tiêu biểu mà một khách hàng nam trẻ tuổi trải qua khi mua một chiếc áo thun tại Coolmate, tương ứng với 4 giai đoạn: Nhận biết, Tìm hiểu (ZMOT), Mua hàng, và Chăm sóc sau bán.

- **Task 3: Phân tích Rủi ro Phụ thuộc Đơn kênh (2.5 điểm)**
  Phân tích một rủi ro kinh doanh nghiêm trọng nếu Coolmate chỉ phụ thuộc 100% vào kênh quảng cáo Facebook Ads để tìm kiếm khách hàng mới mà bỏ bê website và chăm sóc khách hàng cũ.

- **Task 4: Đề xuất Giải pháp Phối hợp Đa kênh Bền vững (2.5 điểm)**
  Đề xuất một giải pháp phối hợp cụ thể giữa kênh Trả phí (Paid) và kênh Sở hữu (Owned) để giúp Coolmate chuyển hóa lưu lượng truy cập quảng cáo thành dữ liệu khách hàng trung thành.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Sử dụng trình duyệt web truy cập `google.com.vn`, gõ từ khóa "Coolmate" để quan sát các kết quả quảng cáo và bài viết tự nhiên.
2. Truy cập website chính thức `coolmate.me` để quan sát giao diện, thanh menu, tính năng giỏ hàng và các cam kết dịch vụ.
3. Ghi nhận toàn bộ câu trả lời vào file *Phiếu trình bày bài làm* theo mẫu quy định.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành của sinh viên dựa trên thang điểm 10.0:

- **Tiêu chí 1: Phân loại hệ sinh thái POEM chuẩn xác (Task 1 - 2.5 điểm):**
  - Liệt kê đầy đủ và phân loại chính xác các kênh vào 3 nhóm Paid, Owned, Earned (1.5 điểm).
  - Có dẫn chứng đường dẫn hoặc minh chứng thực tế rõ ràng từ Coolmate (1.0 điểm).
- **Tiêu chí 2: Xác định điểm chạm số theo hành trình (Task 2 - 2.5 điểm):**
  - Chỉ ra đủ 4 điểm chạm cụ thể tương ứng với 4 chặng hành trình khách hàng (1.5 điểm).
  - Phân biệt rạch ròi giữa khái niệm Kênh (Channel) và Điểm chạm (Touchpoint) (1.0 điểm).
- **Tiêu chí 3: Phân tích rủi ro phụ thuộc đơn kênh (Task 3 - 2.5 điểm):**
  - Nêu rõ nguyên nhân và hậu quả kinh doanh khi phụ thuộc vào duy nhất một nền tảng (1.5 điểm).
  - Lập luận logic, sát thực tế thị trường quảng cáo số tại Việt Nam (1.0 điểm).
- **Tiêu chí 4: Đề xuất giải pháp phối hợp đa kênh (Task 4 - 2.5 điểm):**
  - Đưa ra giải pháp kết hợp mạch lạc giữa Paid Media và Owned Media (1.5 điểm).
  - Tính khả thi cao và làm nổi bật giá trị tích lũy tài sản dữ liệu người dùng (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 01

### Thông tin sinh viên / nhóm
- **Họ và tên sinh viên:** ............................................................
- **Mã sinh viên:** ...................................................................
- **Lớp / Khóa:** .....................................................................
- **Nhóm số (nếu có):** ...............................................................
- **Ngày thực hiện:** .................................................................

---

### Task 1: Bảng Phân loại Hệ sinh thái Kênh POEM của Coolmate

| Nhóm truyền thông | Kênh số cụ thể quan sát được tại Coolmate | Minh chứng / Biểu hiện thực tế |
| :--- | :--- | :--- |
| **Paid Media (Trả phí)** | 1. ....................................................<br>2. .................................................... | .......................................................................... |
| **Owned Media (Sở hữu)** | 1. ....................................................<br>2. .................................................... | .......................................................................... |
| **Earned Media (Lan tỏa)**| 1. ....................................................<br>2. .................................................... | .......................................................................... |

---

### Task 2: Xác định 4 Điểm chạm Số (Touchpoints) theo Hành trình

1. **Giai đoạn Nhận biết (Awareness):**
   - Kênh tương tác: ..................................................................
   - Điểm chạm cụ thể (Touchpoint): ...................................................

2. **Giai đoạn Tìm hiểu (ZMOT - Zero Moment of Truth):**
   - Kênh tương tác: ..................................................................
   - Điểm chạm cụ thể (Touchpoint): ...................................................

3. **Giai đoạn Mua hàng (Action/Purchase):**
   - Kênh tương tác: ..................................................................
   - Điểm chạm cụ thể (Touchpoint): ...................................................

4. **Giai đoạn Sau mua & Ủng hộ (Advocate):**
   - Kênh tương tác: ..................................................................
   - Điểm chạm cụ thể (Touchpoint): ...................................................

---

### Task 3: Phân tích Rủi ro Phụ thuộc Đơn kênh
- **Nền tảng duy nhất giả định phụ thuộc:** ...........................................
- **Nguyên nhân rủi ro:** .............................................................
- **Hậu quả tác động lên dòng tiền và quan hệ khách hàng:** ..........................

---

### Task 4: Đề xuất Phối hợp Đa kênh Bền vững
- **Mô tả giải pháp kết nối giữa Paid Media và Owned Media:** ..........................
- **Phương thức chuyển đổi người truy cập thành dữ liệu khách hàng trung thành:** .......
- **Lợi ích dài hạn mang lại cho doanh nghiệp:** .......................................
"""
    },
    # SESSION 02
    {
        "session_folder": "Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số",
        "lab_file": "MKT101_S02_Practical_Lab.md",
        "worksheet_file": "MKT101_S02_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "02",
        "title": "Digital Marketing Audit - Đánh giá hiện trạng tiếp thị số (Tab 1 Workbook)",
        "duration": "60 phút",
        "type": "Thực hành tại lớp",
        "enterprise": "Biti's Hunter & Ananas",
        "clo": "CLO2",
        "lab_content": """# Bài Thực Hành Buổi 02: Digital Marketing Audit - Đánh Giá Hiện Trạng Tiếp Thị Số

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số
- **Thời lượng:** 60 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp & Đối thủ nghiên cứu:** Biti's Hunter (Doanh nghiệp chính) & Ananas (Đối thủ cạnh tranh trực tiếp)
- **Công cụ triển khai:** Similarweb (bản miễn phí), Meta Ad Library, Google Search, Google Sheets
- **Học liệu hỗ trợ:** SOP_01_Similarweb_Market_Research.md và Tab 1 trong Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO2 (Phân tích được khách hàng mục tiêu, hành vi số, hiện trạng Digital Marketing và điểm chạm)

---

## 1. Mục tiêu bài thực hành
- Thực hiện quy trình đánh giá hiện trạng tiếp thị số (Digital Marketing Audit) trên 3 trụ cột: Website, Kênh mạng xã hội chính và Quảng cáo trả phí.
- Thu thập và so sánh các chỉ số hiện diện số cơ bản giữa doanh nghiệp nghiên cứu và đối thủ cạnh tranh trực tiếp.
- Xác định 2-3 vấn đề tồn đọng hoặc cơ hội cải tiến số làm đầu vào cho Tab 1 trong Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: Biti's Hunter vs. Ananas
Trong phân khúc giày sneaker trẻ trung tại thị trường Việt Nam, Biti's Hunter và Ananas là hai thương hiệu nội địa có chiến lược tiếp thị số đặc sắc:
- **Biti's Hunter:** Thương hiệu lớn với chiến lược truyền thông phủ rộng đa kênh, đẩy mạnh các chiến dịch mùa Tết và sàn thương mại điện tử.
- **Ananas:** Thương hiệu phát triển thần tốc với định vị đậm chất văn hóa đường phố, tối ưu trải nghiệm website trực tiếp (D2C) và xây dựng cộng đồng người yêu giày trung thành.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Thu thập Chỉ số Hiện diện Website qua Similarweb (2.5 điểm)**
  Truy cập Similarweb (hoặc công cụ tương đương theo hướng dẫn tại SOP 01), thu thập 3 chỉ số chính của website Biti's (`bitis.com.vn`) và Ananas (`ananas.vn`): Tổng lượt truy cập ước tính hàng tháng (Monthly Visits), Tỷ lệ thoát trang (Bounce Rate), và Cơ cấu nguồn lưu lượng truy cập chính (Direct, Search, Social, Paid).

- **Task 2: Audit Kênh Mạng Xã Hội Chính (2.5 điểm)**
  Khảo sát kênh Fanpage Facebook chính thức của Biti's Hunter và Ananas trong 30 ngày gần nhất: Ghi nhận số lượng người theo dõi, tần suất đăng bài mỗi tuần, hình thức nội dung chủ đạo (hình ảnh, video ngắn, minigame) và mức độ tương tác trung bình.

- **Task 3: Kiểm tra Hoạt động Quảng cáo qua Meta Ad Library (2.5 điểm)**
  Truy cập Thư viện quảng cáo Meta Ad Library, tìm kiếm trang của Biti's và Ananas: Xác định số lượng mẫu quảng cáo đang chạy, thông điệp truyền thông chính và định dạng quảng cáo phổ biến (ảnh đơn, album, video).

- **Task 4: So sánh Hiện trạng và Chốt 2-3 Cơ hội Trọng tâm (2.5 điểm)**
  Điền Bảng so sánh hiện trạng vào Tab 1 của Master Project Workbook, chỉ ra điểm mạnh, điểm yếu của Biti's Hunter so với Ananas và xác định 2-3 vấn đề cốt lõi cần giải quyết cho chiến dịch tiếp thị số sắp tới.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Đọc kỹ tài liệu hướng dẫn công cụ tại `SOP_01_Similarweb_Market_Research.md` trong thư mục BTTH.
2. Mở file `MKT101_Master_Project_Workbook.xlsx` tại thư mục `00_Tai_Lieu_Chung`, chuyển đến sheet **Tab 1: Digital Marketing Audit**.
3. Điền toàn bộ số liệu thu thập được và hoàn thiện Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Dữ liệu Website đầy đủ và chuẩn xác (Task 1 - 2.5 điểm):**
  - Thu thập đầy đủ các chỉ số Visits, Bounce Rate và nguồn traffic của cả 2 doanh nghiệp (1.5 điểm).
  - Có ảnh chụp màn hình hoặc nguồn dẫn dữ liệu minh chứng rõ ràng (1.0 điểm).
- **Tiêu chí 2: Audit mạng xã hội có chiều sâu (Task 2 - 2.5 điểm):**
  - Phân tích chi tiết tần suất đăng, định dạng bài viết và mức độ tương tác (1.5 điểm).
  - Nhận xét xác thực về phong cách truyền thông của từng thương hiệu (1.0 điểm).
- **Tiêu chí 3: Quan sát quảng cáo Meta Ad Library chuẩn xác (Task 3 - 2.5 điểm):**
  - Khảo sát đúng Thư viện quảng cáo, liệt kê chuẩn số lượng và thông điệp đang chạy (1.5 điểm).
  - Nhận diện đúng góc độ tiếp cận khách hàng của mẫu quảng cáo (1.0 điểm).
- **Tiêu chí 4: Bảng so sánh và đề xuất cơ hội cải tiến (Task 4 - 2.5 điểm):**
  - Hoàn thiện trọn vẹn Tab 1 trong Master Project Workbook (1.5 điểm).
  - Xác định 2-3 vấn đề tồn đọng hoặc cơ hội có tính thực tiễn cao cho dự án (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 02: Digital Marketing Audit

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
                          4. ........................................................
- **Thương hiệu chọn:** Biti's Hunter | **Đối thủ so sánh:** Ananas
- **Ngày thực hiện:** .................................................................

---

### Task 1: Bảng Thu thập Chỉ số Website (Nguồn: Similarweb)

| Chỉ số đo lường | Biti's Hunter (`bitis.com.vn`) | Ananas (`ananas.vn`) | So sánh & Nhận xét nhanh |
| :--- | :--- | :--- | :--- |
| **Lượt truy cập ước tính (Monthly Visits)** | .............................. | .............................. | ............................................ |
| **Tỷ lệ thoát trang (Bounce Rate)** | .............................. | .............................. | ............................................ |
| **Thời lượng truy cập trung bình** | .............................. | .............................. | ............................................ |
| **Nguồn Traffic số 1 (Kênh lớn nhất)** | .............................. | .............................. | ............................................ |
| **Nguồn Traffic số 2** | .............................. | .............................. | ............................................ |

---

### Task 2: Audit Kênh Mạng Xã Hội Chính (Facebook Fanpage)

1. **Biti's Hunter:**
   - Số lượng người theo dõi: .........................................................
   - Tần suất đăng bài (bài/tuần): ....................................................
   - Hình thức nội dung chủ đạo: ......................................................
   - Tương tác trung bình (like, cmt, share): ..........................................

2. **Ananas:**
   - Số lượng người theo dõi: .........................................................
   - Tần suất đăng bài (bài/tuần): ....................................................
   - Hình thức nội dung chủ đạo: ......................................................
   - Tương tác trung bình (like, cmt, share): ..........................................

---

### Task 3: Quan sát Hoạt động Quảng cáo (Meta Ad Library)

1. **Biti's Hunter:**
   - Số lượng quảng cáo đang chạy: ....................................................
   - Thông điệp quảng cáo chính: ......................................................
   - Định dạng quảng cáo: .............................................................

2. **Ananas:**
   - Số lượng quảng cáo đang chạy: ....................................................
   - Thông điệp quảng cáo chính: ......................................................
   - Định dạng quảng cáo: .............................................................

---

### Task 4: Kết luận Hiện trạng & 2-3 Vấn đề / Cơ hội Trọng tâm

1. **Điểm mạnh hiện diện số của Biti's Hunter:** ......................................
2. **Điểm yếu / Khoảng cách so với Ananas:** ..........................................
3. **Hai đến ba vấn đề cốt lõi cần giải quyết trong chiến dịch:**
   - Vấn đề 1: ........................................................................
   - Vấn đề 2: ........................................................................
   - Vấn đề 3: ........................................................................
"""
    },
    # SESSION 03
    {
        "session_folder": "Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số",
        "lab_file": "MKT101_S03_Practical_Lab.md",
        "worksheet_file": "MKT101_S03_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "03",
        "title": "Thu thập dữ liệu nền cho Customer Persona và Khảo sát Nhu cầu Tìm kiếm",
        "duration": "30 phút",
        "type": "Lý thuyết kết hợp thực hành tại lớp",
        "enterprise": "Highlands Coffee",
        "clo": "CLO2",
        "lab_content": """# Bài Thực Hành Buổi 03: Thu Thập Dữ Liệu Nền Cho Customer Persona và Khảo Sát Nhu Cầu Tìm Kiếm

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số
- **Thời lượng:** 30 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** Highlands Coffee
- **Công cụ triển khai:** Google Search, Google Trends, Google Sheets
- **Chuẩn đầu ra đáp ứng:** CLO2 (Phân tích được khách hàng mục tiêu, hành vi số và nhu cầu thực tế)

---

## 1. Mục tiêu bài thực hành
- Sử dụng Google Trends để kiểm chứng xu hướng tìm kiếm trực tuyến liên quan đến ngành hàng cà phê và đồ uống trong 12 tháng qua.
- Ứng dụng Google Search Autocomplete và People Also Ask để thu thập ít nhất 3 thắc mắc và 3 điểm đau (Pain Points) thực tế của khách hàng.
- Lập bảng tổng hợp dữ liệu thô phục vụ trực tiếp cho việc xây dựng Customer Persona ở Session 04.

---

## 2. Bối cảnh doanh nghiệp thực tế: Highlands Coffee
Highlands Coffee phục vụ hàng triệu lượt khách hàng mỗi tuần. Tuy nhiên, hành vi của khách hàng số có sự phân hóa mạnh mẽ giữa khách mua trực tiếp tại quầy và khách đặt hàng qua ứng dụng di động hoặc đối tác giao đồ ăn. Việc lắng nghe dữ liệu tìm kiếm sẽ giúp thương hiệu thấu hiểu băn khoăn về giá cả, menu và thời gian phục vụ.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Khảo sát Xu hướng Từ khóa trên Google Trends (2.5 điểm)**
  Nhập 3 từ khóa liên quan ("Highlands Coffee", "menu Highlands", "đặt cà phê online") trên Google Trends tại Việt Nam trong phạm vi 12 tháng gần nhất: Nhận xét xu hướng tăng giảm theo mùa vụ và các tỉnh/thành phố có mức độ quan tâm cao nhất.

- **Task 2: Thu thập Câu hỏi Phổ biến qua Google Search (2.5 điểm)**
  Gõ từ khóa "Highlands Coffee" và "mua Highlands" trên Google Search: Ghi nhận ít nhất 3 cụm từ gợi ý tự động (Autocomplete) và 3 câu hỏi trong hộp "Mọi người cũng hỏi" (People Also Ask).

- **Task 3: Nhận diện 4 Nhóm Điểm đau (Pain Points) của Khách hàng (2.5 điểm)**
  Dựa trên các bài đánh giá trực tuyến và dữ liệu tìm kiếm, chỉ ra ít nhất 1 điểm đau cụ thể của khách hàng Highlands Coffee thuộc mỗi nhóm: Tài chính, Thời gian/Tiện lợi, Quy trình mua hàng, và Dịch vụ hỗ trợ.

- **Task 4: Tổng hợp Bảng Dữ liệu Thô chuẩn bị cho Session 04 (2.5 điểm)**
  Tổng hợp toàn bộ phát hiện thành bảng dữ liệu thô chuẩn hóa, sẵn sàng làm nguyên liệu xây dựng hồ sơ Customer Persona và Customer Journey Map ở buổi học tiếp theo.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Truy cập `trends.google.com`, chọn quốc gia Việt Nam, thời gian 12 tháng qua, nhập từ khóa nghiên cứu.
2. Mở cửa sổ ẩn danh trên trình duyệt, truy cập `google.com.vn` để thu thập dữ liệu gợi ý không bị ảnh hưởng bởi lịch sử cá nhân.
3. Điền kết quả vào Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Phân tích xu hướng Google Trends chuẩn xác (Task 1 - 2.5 điểm):**
  - Trích xuất đúng số liệu xu hướng và phân bố địa phương của 3 từ khóa (1.5 điểm).
  - Rút ra nhận định có giá trị về tính thời điểm và mùa vụ tiêu dùng (1.0 điểm).
- **Tiêu chí 2: Thu thập thắc mắc tìm kiếm phong phú (Task 2 - 2.5 điểm):**
  - Liệt kê đủ ít nhất 3 gợi ý tự động và 3 câu hỏi People Also Ask (1.5 điểm).
  - Phản ánh trung thực các băn khoăn thực tế của người dùng (1.0 điểm).
- **Tiêu chí 3: Phân loại 4 nhóm điểm đau sắc bén (Task 3 - 2.5 điểm):**
  - Đưa ra điểm đau xác thực cho cả 4 nhóm Tài chính, Thời gian, Quy trình, Dịch vụ (1.5 điểm).
  - Có dẫn chứng cụ thể từ phản hồi khách hàng (1.0 điểm).
- **Tiêu chí 4: Bảng dữ liệu thô hoàn chỉnh cho buổi 4 (Task 4 - 2.5 điểm):**
  - Trình bày thông tin ngăn nắp, rõ ràng, tính ứng dụng cao (1.5 điểm).
  - Đóng vai trò là đầu vào chuẩn xác cho Customer Persona (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 03: Khảo Sát Dữ Liệu Nền Khách Hàng

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** Highlands Coffee
- **Ngày thực hiện:** .................................................................

---

### Task 1: Bảng Khảo sát Google Trends (12 tháng qua tại Việt Nam)

| Từ khóa nghiên cứu | Xu hướng tìm kiếm chung (Tăng / Giảm / Đi ngang) | Thời điểm tìm kiếm cao nhất | Top 3 Tỉnh/Thành phố quan tâm nhất |
| :--- | :--- | :--- | :--- |
| **"Highlands Coffee"** | ................................................ | ........................... | ................................... |
| **"menu Highlands"** | ................................................ | ........................... | ................................... |
| **"đặt cà phê online"** | ................................................ | ........................... | ................................... |

*Nhận xét khái quát về mùa vụ và xu hướng tiêu dùng:* .................................

---

### Task 2: Thu thập Thắc mắc Tìm kiếm (Google Search)

1. **Ba cụm từ gợi ý tự động (Google Autocomplete):**
   - Cụm từ 1: ........................................................................
   - Cụm từ 2: ........................................................................
   - Cụm từ 3: ........................................................................

2. **Ba câu hỏi trong "Mọi người cũng hỏi" (People Also Ask):**
   - Câu hỏi 1: .......................................................................
   - Câu hỏi 2: .......................................................................
   - Câu hỏi 3: .......................................................................

---

### Task 3: Bốn Nhóm Điểm đau (Pain Points) của Khách hàng Highlands Coffee

1. **Điểm đau Tài chính (Financial):** .................................................
2. **Điểm đau Thời gian & Tiện lợi (Time/Productivity):** ..............................
3. **Điểm đau Quy trình (Process):** ..................................................
4. **Điểm đau Hỗ trợ & Dịch vụ (Support/Experience):** ................................

---

### Task 4: Bảng Dữ liệu Thô Đầu vào cho Session 04

- **Nhóm khách hàng mục tiêu phác thảo:** .............................................
- **Độ tuổi và nghề nghiệp chính:** ...................................................
- **Thói quen sử dụng ứng dụng & kênh số:** ...........................................
- **Nhu cầu cốt lõi nhất cần giải quyết:** ............................................
"""
    },
    # SESSION 04
    {
        "session_folder": "Session 04 - Xây dựng Customer Persona và Customer Journey",
        "lab_file": "MKT101_S04_Practical_Lab.md",
        "worksheet_file": "MKT101_S04_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "04",
        "title": "Xây dựng Customer Persona và Customer Journey Map (Tab 2 Workbook)",
        "duration": "60 phút",
        "type": "Thực hành tại lớp",
        "enterprise": "The Coffee House",
        "clo": "CLO2",
        "lab_content": """# Bài Thực Hành Buổi 04: Xây Dựng Customer Persona và Customer Journey Map

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 04 - Xây dựng Customer Persona và Customer Journey
- **Thời lượng:** 60 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** The Coffee House
- **Công cụ triển khai:** Google Sheets, Lark Suite / Canva
- **Học liệu hỗ trợ:** CJM_Template_TheCoffeeHouse.md và Tab 2 trong Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO2 (Phân tích được khách hàng mục tiêu, hành vi số và điểm chạm Customer Journey)

---

## 1. Mục tiêu bài thực hành
- Xây dựng 01 hồ sơ Chân dung khách hàng mục tiêu (Customer Persona) chi tiết từ dữ liệu nghiên cứu thực tế.
- Lập Bản đồ hành trình khách hàng số (Customer Journey Map - CJM) theo 3 giai đoạn đồng bộ với Phễu (Nhận biết - Cân nhắc - Mua hàng/Sau mua).
- Gắn đúng Kênh (Channel), Điểm chạm (Touchpoint), Điểm đau (Pain Point) và đề xuất giải pháp cải thiện trải nghiệm khách hàng tại Tab 2 của Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: The Coffee House
The Coffee House là chuỗi cà phê nổi tiếng với không gian trẻ trung, thân thiện và ứng dụng di động "Nhà Cà Phê" có hàng triệu thành viên. Phân khúc khách hàng mục tiêu chính là các bạn trẻ Gen Z, sinh viên đại học và nhân viên văn phòng trẻ tuổi tìm kiếm không gian học tập, làm việc và gặp gỡ bạn bè.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Xây dựng Hồ sơ Customer Persona Chính (2.5 điểm)**
  Hoàn thiện hồ sơ 01 chân dung khách hàng đại diện: Tên gọi, ảnh đại diện, độ tuổi, nghề nghiệp, mức thu nhập, mục tiêu cá nhân, thói quen sử dụng nền tảng số và 3 điểm đau lớn nhất.

- **Task 2: Lập Bản đồ Hành trình 3 Giai đoạn theo Phễu (2.5 điểm)**
  Vẽ Bản đồ hành trình khách hàng (CJM) theo 3 chặng: Chặng 1 - Nhận biết (Awareness/TOFU), Chặng 2 - Cân nhắc (Consideration/MOFU), và Chặng 3 - Mua hàng & Sau mua (Purchase & Loyalty/BOFU).

- **Task 3: Khớp nối Kênh, Điểm chạm và Cảm xúc (2.5 điểm)**
  Điền chi tiết vào từng chặng: Khách hàng sử dụng Kênh nào? Gặp Điểm chạm (Touchpoint) nào? Cảm xúc và suy nghĩ nội tâm của họ ra sao?

- **Task 4: Đề xuất Giải pháp Cải thiện Trải nghiệm Khách hàng (2.5 điểm)**
  Phát hiện 2 điểm chạm có trải nghiệm chưa mượt mà trong hành trình và đề xuất 2 giải pháp tiếp thị số cụ thể để hóa giải điểm đau, hoàn thiện Tab 2 trong Master Project Workbook.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Tham khảo cấu trúc chi tiết tại `CJM_Template_TheCoffeeHouse.md` trong thư mục BTTH.
2. Mở file `MKT101_Master_Project_Workbook.xlsx`, chuyển đến **Tab 2: Customer Persona & CJM**.
3. Điền đầy đủ thông tin và hoàn thiện Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Hồ sơ Persona chân thực và sống động (Task 1 - 2.5 điểm):**
  - Đầy đủ thông tin nhân khẩu học, tâm lý học và hành vi số thực tế (1.5 điểm).
  - Có câu trích dẫn đặc trưng và 3 điểm đau sát thực tế (1.0 điểm).
- **Tiêu chí 2: Cấu trúc CJM 3 chặng đồng bộ với Phễu (Task 2 - 2.5 điểm):**
  - Phân chia mạch lạc 3 chặng Nhận biết, Cân nhắc, Mua hàng/Sau mua (1.5 điểm).
  - Thể hiện được sự liên kết với mô hình TOFU - MOFU - BOFU (1.0 điểm).
- **Tiêu chí 3: Khớp nối chính xác Kênh, Điểm chạm và Cảm xúc (Task 3 - 2.5 điểm):**
  - Phân biệt đúng Kênh vs. Điểm chạm tại từng bước (1.5 điểm).
  - Mô tả rõ ràng biểu đồ cảm xúc của khách hàng (1.0 điểm).
- **Tiêu chí 4: Giải pháp cải tiến trải nghiệm khả thi (Task 4 - 2.5 điểm):**
  - Hoàn thiện đầy đủ Tab 2 trong Master Project Workbook (1.5 điểm).
  - Hai giải pháp đề xuất có tính sáng tạo và khả thi cao trên kênh số (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 04: Customer Persona & CJM

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** The Coffee House
- **Ngày thực hiện:** .................................................................

---

### Task 1: Hồ sơ Chân dung Khách hàng (Customer Persona)

- **Họ tên đại diện:** ............................. | **Tuổi:** .......... | **Giới tính:** .............
- **Nghề nghiệp:** ................................. | **Thu nhập hàng tháng:** ...................
- **Nơi ở / Học tập:** ...............................................................
- **Câu trích dẫn tiêu biểu (Quote):** *"..................................................."*
- **Mục tiêu cá nhân:** 1. ...........................................................
                        2. ...........................................................
- **Thói quen số (Digital Habits):**
  - Mạng xã hội ưa thích: .............................................................
  - Thói quen tìm kiếm & đặt đồ ăn: ...................................................
- **Ba Điểm đau lớn nhất (Top 3 Pain Points):**
  - Điểm đau 1: ......................................................................
  - Điểm đau 2: ......................................................................
  - Điểm đau 3: ......................................................................

---

### Task 2 & 3: Bản đồ Hành trình Khách hàng Số (Customer Journey Map)

| Thành phần hành trình | Chặng 1: Nhận biết (TOFU) | Chặng 2: Cân nhắc (MOFU) | Chặng 3: Mua & Sau mua (BOFU) |
| :--- | :--- | :--- | :--- |
| **Hành động của khách** | .................................... | .................................... | .................................... |
| **Kênh sử dụng (Channel)**| .................................... | .................................... | .................................... |
| **Điểm chạm (Touchpoint)**| .................................... | .................................... | .................................... |
| **Cảm xúc / Băn khoăn** | .................................... | .................................... | .................................... |
| **Điểm đau phát sinh** | .................................... | .................................... | .................................... |

---

### Task 4: Đề xuất 2 Giải pháp Cải thiện Trải nghiệm Điểm chạm

1. **Giải pháp 1 (Cải thiện tại Chặng .............):**
   - Điểm chạm cần tối ưu: ............................................................
   - Hành động tiếp thị số cụ thể: ...................................................

2. **Giải pháp 2 (Cải thiện tại Chặng .............):**
   - Điểm chạm cần tối ưu: ............................................................
   - Hành động tiếp thị số cụ thể: ...................................................
"""
    },
    # SESSION 05
    {
        "session_folder": "Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing",
        "lab_file": "MKT101_S05_Practical_Lab.md",
        "worksheet_file": "MKT101_S05_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "05",
        "title": "Thiết lập Mục tiêu SMART, Đề xuất Giá trị và Định vị Thương hiệu Số (Tab 3 Workbook)",
        "duration": "30 phút",
        "type": "Lý thuyết kết hợp thực hành tại lớp",
        "enterprise": "VinFast",
        "clo": "CLO3",
        "lab_content": """# Bài Thực Hành Buổi 05: Thiết Lập Mục Tiêu SMART, Đề Xuất Giá Trị và Định Vị Số

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing
- **Thời lượng:** 30 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** VinFast (Chiến dịch xe máy điện thông minh)
- **Công cụ triển khai:** Google Sheets, Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO3 (Vận dụng được các framework, công cụ để xác định mục tiêu và định hướng chiến lược)

---

## 1. Mục tiêu bài thực hành
- Thiết lập hệ thống 3 mục tiêu chiến dịch tiếp thị số 1 tháng theo đúng nguyên tắc SMART gắn liền với 3 tầng phễu TOFU - MOFU - BOFU.
- Xây dựng Đề xuất giá trị (Value Proposition) khớp nối tính năng giải pháp với nỗi đau khách hàng.
- Xác lập Điểm tương đồng (POP), Điểm khác biệt (POD) và soạn thảo Tuyên ngôn định vị thương hiệu (Positioning Statement) kèm Thông điệp cốt lõi (Key Message) tại Tab 3 của Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: VinFast
VinFast triển khai chiến dịch đẩy mạnh doanh số các dòng xe máy điện thế hệ mới nhắm vào sinh viên và người trẻ tuổi đi làm. Thách thức lớn nhất là thuyết phục người tiêu dùng chuyển đổi thói quen từ xe máy xăng sang xe máy điện thông minh và tin tưởng vào mạng lưới trạm sạc toàn quốc.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Xây dựng 3 Mục tiêu SMART theo Tầng Phễu (2.5 điểm)**
  Soạn thảo 3 câu mục tiêu theo chuẩn cú pháp SMART cho chiến dịch 1 tháng: 01 mục tiêu Đỉnh phễu (Nhận diện thương hiệu TOFU), 01 mục tiêu Giữa phễu (Thu hút khách tiềm năng MOFU), và 01 mục tiêu Đáy phễu (Doanh số/Chuyển đổi BOFU).

- **Task 2: Khớp nối Đề xuất Giá trị (Value Proposition) (2.5 điểm)**
  Điền bảng đối chiếu khớp nối giữa 3 nỗi đau lớn nhất của khách hàng trẻ với 3 giải pháp tính năng tương ứng của xe máy điện VinFast.

- **Task 3: Xác lập Điểm tương đồng (POP) và Điểm khác biệt (POD) (2.5 điểm)**
  Chỉ ra ít nhất 2 Điểm tương đồng bắt buộc (POP) mà xe VinFast phải đạt chuẩn so với xe xăng, và 2 Điểm khác biệt độc tôn (POD) vượt trội đối thủ.

- **Task 4: Soạn thảo Tuyên ngôn Định vị và Thông điệp Cốt lõi (2.5 điểm)**
  Viết Tuyên ngôn định vị thương hiệu số (Positioning Statement) theo công thức chuẩn 4 thành tố và sáng tạo 01 Thông điệp cốt lõi (Key Message) ngắn gọn, truyền cảm hứng.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Mở file `MKT101_Master_Project_Workbook.xlsx`, chuyển đến **Tab 3: Chiến lược & Định vị**.
2. Kiểm tra câu mục tiêu đảm bảo đủ 5 yếu tố Specific, Measurable, Achievable, Relevant, Time-bound.
3. Hoàn thiện Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Mục tiêu SMART chuẩn cú pháp (Task 1 - 2.5 điểm):**
  - Đầy đủ 3 mục tiêu phân bổ đúng 3 tầng phễu TOFU, MOFU, BOFU (1.5 điểm).
  - Có số liệu định lượng, kênh triển khai và thời hạn rõ ràng (1.0 điểm).
- **Tiêu chí 2: Khớp nối giá trị logic (Task 2 - 2.5 điểm):**
  - Khớp nối chính xác giữa nỗi đau khách hàng với tính năng giải pháp (1.5 điểm).
  - Làm nổi bật giá trị xoa dịu nỗi đau thiết thực (1.0 điểm).
- **Tiêu chí 3: Phân định rạch ròi POP và POD (Task 3 - 2.5 điểm):**
  - Chỉ ra đúng 2 POP tiêu chuẩn và 2 POD độc tôn cạnh tranh (1.5 điểm).
  - Lập luận thuyết phục và có tính khả thi kỹ thuật (1.0 điểm).
- **Tiêu chí 4: Tuyên ngôn định vị và Key Message đắt giá (Task 4 - 2.5 điểm):**
  - Hoàn thiện Tab 3 trong Master Project Workbook (1.5 điểm).
  - Tuyên ngôn định vị đủ 4 thành tố; Key Message ngắn gọn, hấp dẫn (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 05: Mục Tiêu SMART & Định Vị

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** VinFast
- **Ngày thực hiện:** .................................................................

---

### Task 1: Hệ thống 3 Mục tiêu SMART cho Chiến dịch 1 Tháng

1. **Mục tiêu Đỉnh phễu (TOFU - Nhận diện thương hiệu):**
   - Câu mục tiêu SMART: *"............................................................"*

2. **Mục tiêu Giữa phễu (MOFU - Thu hút khách tiềm năng / Leads):**
   - Câu mục tiêu SMART: *"............................................................"*

3. **Mục tiêu Đáy phễu (BOFU - Đơn hàng / Doanh số):**
   - Câu mục tiêu SMART: *"............................................................"*

---

### Task 2: Bảng Khớp nối Đề xuất Giá trị (Value Proposition)

| Nỗi đau của khách hàng (Customer Pains) | Giải pháp tương ứng của VinFast (Pain Relievers) | Lợi ích thực tế mang lại |
| :--- | :--- | :--- |
| 1. .................................... | 1. .................................... | .................................... |
| 2. .................................... | 2. .................................... | .................................... |
| 3. .................................... | 3. .................................... | .................................... |

---

### Task 3: Điểm Tương Đồng (POP) và Điểm Khác Biệt (POD)

1. **Hai Điểm tương đồng bắt buộc (Points of Parity - POP):**
   - POP 1: ..........................................................................
   - POP 2: ..........................................................................

2. **Hai Điểm khác biệt độc tôn (Points of Difference - POD):**
   - POD 1: ..........................................................................
   - POD 2: ..........................................................................

---

### Task 4: Tuyên ngôn Định vị và Thông điệp Cốt lõi

- **Tuyên ngôn định vị (Positioning Statement):**
  *"Dành cho ..........................................................................,
  xe máy điện VinFast là ..............................................................
  mang lại ............................................................................,
  khác biệt so với xe máy xăng truyền thống nhờ ......................................"*

- **Thông điệp cốt lõi của chiến dịch (Key Message):**
  *"..................................................................................."*
"""
    },
    # SESSION 06
    {
        "session_folder": "Session 06 - Xây dựng chiến lược kênh Digital Marketing",
        "lab_file": "MKT101_S06_Practical_Lab.md",
        "worksheet_file": "MKT101_S06_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "06",
        "title": "Xây dựng Chiến lược kênh và Phân bổ Ngân sách (Tab 4 Workbook)",
        "duration": "60 phút",
        "type": "Thực hành tại lớp",
        "enterprise": "Shopee",
        "clo": "CLO3",
        "lab_content": """# Bài Thực Hành Buổi 06: Xây Dựng Chiến Lược Kênh và Phân Bổ Ngân Sách

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 06 - Xây dựng chiến lược kênh Digital Marketing
- **Thời lượng:** 60 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** Shopee (Chiến dịch kích cầu mua sắm số)
- **Công cụ triển khai:** Google Search, Meta Ad Library, Google Sheets
- **Học liệu hỗ trợ:** Handout_Channel_Mix_Attribution.md và Tab 4 trong Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO3 (Lựa chọn kênh, xây dựng định hướng chiến lược và phân bổ ngân sách)

---

## 1. Mục tiêu bài thực hành
- Đánh giá và lựa chọn 2-3 kênh truyền thông số chủ lực phù hợp với khách hàng mục tiêu và ngân sách chiến dịch.
- Phân định rõ vai trò của từng kênh trong mô hình POEM và gán vào các tầng phễu TOFU - MOFU - BOFU.
- Lập bảng phân bổ tỷ trọng ngân sách sơ bộ giữa các kênh và xác định chỉ số KPI đầu ra tại Tab 4 của Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: Shopee
Shopee là sàn thương mại điện tử hàng đầu tại Đông Nam Á. Để tạo ra hàng triệu đơn hàng mỗi ngày, Shopee không thể chi tiền tràn lan trên mọi nền tảng mà phải thiết lập một chiến lược phối hợp kênh (Channel Mix) cực kỳ chặt chẽ giữa quảng cáo trả phí (Facebook Ads, Google Search Ads), kênh sở hữu (Ứng dụng Shopee, Thông báo đẩy) và mạng lưới tiếp thị liên kết (Shopee Affiliate).

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Lựa chọn 2-3 Kênh Truyền thông Chủ lực (2.5 điểm)**
  Dựa trên chân dung khách hàng mục tiêu của dự án, lựa chọn đúng 2-3 kênh truyền thông số chủ lực (ví dụ: TikTok, Meta Ads, Google Search) và giải thích lý do lựa chọn dựa trên thói quen số của khách hàng.

- **Task 2: Gán Vai trò Kênh theo POEM và Tầng Phễu (2.5 điểm)**
  Xác định vai trò của từng kênh được chọn: Kênh nào thuộc Paid, Owned hay Earned? Kênh nào chịu trách nhiệm kéo nhận diện ở TOFU, kênh nào nuôi dưỡng ở MOFU, và kênh nào chốt chuyển đổi ở BOFU?

- **Task 3: Lập Bảng Phân bổ Tỷ trọng Ngân sách (Channel Mix) (2.5 điểm)**
  Với tổng ngân sách giả định 50.000.000 VNĐ cho chiến dịch 1 tháng, hãy phân bổ tỷ trọng phần trăm (%) và số tiền cụ thể cho từng kênh, bảo đảm cân đối hợp lý giữa chi phí tìm khách mới và chi phí chuyển đổi.

- **Task 4: Thiết lập Chỉ số KPI Đầu ra cho Từng Kênh (2.5 điểm)**
  Gán ít nhất 2 chỉ số KPI định lượng cụ thể cho mỗi kênh đã chọn (ví dụ: TikTok đạt 500.000 Reach; Google Search đạt 5.000 Clicks; Facebook Ads đạt 300 Đơn hàng), hoàn thành Tab 4 của Master Project Workbook.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Đọc tài liệu tham khảo `Handout_Channel_Mix_Attribution.md` trong thư mục BTTH để nắm quy luật phân bổ ngân sách.
2. Mở file `MKT101_Master_Project_Workbook.xlsx`, chuyển đến **Tab 4: Chiến lược Kênh**.
3. Điền các thông số phân bổ và hoàn thiện Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Lựa chọn kênh logic và có căn cứ (Task 1 - 2.5 điểm):**
  - Chọn 2-3 kênh chủ lực phù hợp với thói quen số của đối tượng mục tiêu (1.5 điểm).
  - Có lập luận thuyết phục dựa trên dữ liệu hành vi (1.0 điểm).
- **Tiêu chí 2: Phân định vai trò kênh theo phễu rõ ràng (Task 2 - 2.5 điểm):**
  - Gán đúng vai trò theo mô hình POEM và tầng phễu tương ứng (1.5 điểm).
  - Không bị chồng chéo nhiệm vụ giữa các kênh (1.0 điểm).
- **Tiêu chí 3: Phân bổ ngân sách khoa học (Task 3 - 2.5 điểm):**
  - Tỷ trọng ngân sách cân đối, tổng các kênh tròn 100% (50 triệu VNĐ) (1.5 điểm).
  - Phù hợp với mục tiêu tăng trưởng ngắn hạn của chiến dịch (1.0 điểm).
- **Tiêu chí 4: Thiết lập KPI định lượng khả thi (Task 4 - 2.5 điểm):**
  - Hoàn thiện đầy đủ Tab 4 trong Master Project Workbook (1.5 điểm).
  - Các chỉ số KPI bám sát mục tiêu SMART và có tính khả thi cao (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 06: Chiến Lược Kênh & Ngân Sách

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** Shopee
- **Ngày thực hiện:** .................................................................

---

### Task 1: Lựa chọn Kênh Truyền thông Chủ lực

1. **Kênh 1:** ........................................................................
   - Lý do chọn: ......................................................................
2. **Kênh 2:** ........................................................................
   - Lý do chọn: ......................................................................
3. **Kênh 3:** ........................................................................
   - Lý do chọn: ......................................................................

---

### Task 2 & 3: Bảng Ma trận Kênh, Tầng Phễu và Phân bổ Ngân sách (Tổng 50 Triệu)

| Kênh truyền thông | Phân loại POEM | Tầng Phễu đảm nhiệm (TOFU/MOFU/BOFU) | Tỷ trọng ngân sách (%) | Ngân sách cụ thể (VNĐ) |
| :--- | :--- | :--- | :--- | :--- |
| **Kênh 1: ....................** | .................... | .................... | ..........% | .................... VNĐ |
| **Kênh 2: ....................** | .................... | .................... | ..........% | .................... VNĐ |
| **Kênh 3: ....................** | .................... | .................... | ..........% | .................... VNĐ |
| **Tổng cộng:** | - | - | **100%** | **50.000.000 VNĐ** |

---

### Task 4: Bảng KPI Đầu ra theo Kênh

1. **Kênh 1:**
   - KPI 1: ..........................................................................
   - KPI 2: ..........................................................................

2. **Kênh 2:**
   - KPI 1: ..........................................................................
   - KPI 2: ..........................................................................

3. **Kênh 3:**
   - KPI 1: ..........................................................................
   - KPI 2: ..........................................................................
"""
    },
    # SESSION 07
    {
        "session_folder": "Session 07 - Xây dựng Content Strategy và Social Media Plan",
        "lab_file": "MKT101_S07_Practical_Lab.md",
        "worksheet_file": "MKT101_S07_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "07",
        "title": "Xây dựng Content Strategy và Social Media Plan (Tab 5 Workbook)",
        "duration": "60 phút",
        "type": "Thực hành tại lớp",
        "enterprise": "ShopeeFood",
        "clo": "CLO3",
        "lab_content": """# Bài Thực Hành Buổi 07: Xây Dựng Content Strategy và Social Media Plan

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 07 - Xây dựng Content Strategy và Social Media Plan
- **Thời lượng:** 60 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** ShopeeFood (Ứng dụng đặt món trực tuyến)
- **Công cụ triển khai:** Google Sheets, Canva, TikTok Creative Center
- **Học liệu hỗ trợ:** Content_Calendar_ShopeeFood_Template.md và Tab 5 trong Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO3 (Xây dựng chiến lược nội dung và kế hoạch truyền thông mạng xã hội)

---

## 1. Mục tiêu bài thực hành
- Xác lập 3 Trụ cột nội dung (Content Pillars) phục vụ mục tiêu chiến dịch số.
- Lập Lịch biên tập nội dung mẫu (Content Calendar) trong 2 tuần cho kênh mạng xã hội chính.
- Thiết kế 01 sản phẩm nội dung mẫu (Prototype: bài viết Fanpage hoặc kịch bản video TikTok ngắn) hoàn thiện Tab 5 của Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: ShopeeFood
ShopeeFood là nền tảng giao đồ ăn trực tuyến cạnh tranh khốc liệt tại Việt Nam. Để thu hút giới trẻ văn phòng và sinh viên, ShopeeFood không chỉ quảng cáo giảm giá đơn thuần mà sáng tạo nội dung hài hước "bắt trend", gợi ý món ngon bữa trưa, minigame tương tác và chia sẻ cẩm nang ăn uống theo khu vực.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Xác lập 3 Trụ cột Nội dung (Content Pillars) (2.5 điểm)**
  Xây dựng 3 trụ cột nội dung chính bám sát tâm lý khách hàng: ví dụ Trụ cột 1 - Nội dung Giáo dục/Gợi ý ẩm thực (40%), Trụ cột 2 - Nội dung Tương tác/Bắt trend giải trí (30%), và Trụ cột 3 - Nội dung Bán hàng/Ưu đãi độc quyền (30%).

- **Task 2: Lập Lịch Biên tập Nội dung 2 Tuần (Content Calendar) (2.5 điểm)**
  Thiết kế bảng lịch đăng bài trong 2 tuần (tối thiểu 6 bài đăng): Phân bổ rõ Ngày đăng, Khung giờ vàng, Tiêu đề chủ đề, Trụ cột nội dung, Định dạng (ảnh đơn, album, video) và Lời kêu gọi hành động (CTA).

- **Task 3: Thiết kế 01 Ấn phẩm Nội dung Mẫu (Prototype) (2.5 điểm)**
  Sáng tạo 01 bài đăng mẫu hoàn chỉnh trên Canva hoặc soạn thảo kịch bản video ngắn (TikTok/Reels 30 giây): Bao gồm câu móc giật tít (Hook), nội dung thân bài (Body) và CTA dẫn về link đặt món.

- **Task 4: Rà soát Tính Đồng bộ với Thông điệp Cốt lõi (2.5 điểm)**
  Đối chiếu sản phẩm nội dung mẫu với Tuyên ngôn định vị và Key Message đã xác lập tại Session 05, đảm bảo giữ vững giọng điệu thương hiệu (Brand Voice) và hoàn thiện Tab 5 trong Master Project Workbook.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Tham khảo mẫu tại file `Content_Calendar_ShopeeFood_Template.md` trong thư mục BTTH.
2. Mở file `MKT101_Master_Project_Workbook.xlsx`, chuyển đến **Tab 5: Kế hoạch Nội dung**.
3. Dùng Canva để thiết kế hình ảnh mẫu hoặc viết kịch bản chi tiết vào Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Thiết lập 3 trụ cột nội dung rõ nét (Task 1 - 2.5 điểm):**
  - Xác định 3 trụ cột nội dung mạch lạc, có tỷ lệ phần trăm phân bổ hợp lý (1.5 điểm).
  - Phù hợp với insight của đối tượng mục tiêu trẻ tuổi (1.0 điểm).
- **Tiêu chí 2: Lịch biên tập nội dung chi tiết (Task 2 - 2.5 điểm):**
  - Đủ tối thiểu 6 bài đăng trong 2 tuần với đầy đủ các trường thông tin (1.5 điểm).
  - Khung giờ đăng bài được lựa chọn có căn cứ hành vi người dùng (1.0 điểm).
- **Tiêu chí 3: Ấn phẩm mẫu (Prototype) sáng tạo và chỉn chu (Task 3 - 2.5 điểm):**
  - Có câu móc Hook hấp dẫn, hình ảnh/kịch bản thu hút thị giác (1.5 điểm).
  - Lời kêu gọi hành động CTA sắc nét và định hướng rõ ràng (1.0 điểm).
- **Tiêu chí 4: Tính đồng bộ thương hiệu (Task 4 - 2.5 điểm):**
  - Hoàn thiện đầy đủ Tab 5 trong Master Project Workbook (1.5 điểm).
  - Giữ vững giọng điệu thương hiệu và gắn kết chặt chẽ với Key Message (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 07: Kế Hoạch Nội Dung & Social Media

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** ShopeeFood
- **Ngày thực hiện:** .................................................................

---

### Task 1: Ba Trụ Cột Nội Dung (Content Pillars)

1. **Trụ cột 1 (Tỷ lệ: ......%):** ...................................................
   - Mục tiêu tiếp thị: ...............................................................
   - Chủ đề triển khai mẫu: ...........................................................

2. **Trụ cột 2 (Tỷ lệ: ......%):** ...................................................
   - Mục tiêu tiếp thị: ...............................................................
   - Chủ đề triển khai mẫu: ...........................................................

3. **Trụ cột 3 (Tỷ lệ: ......%):** ...................................................
   - Mục tiêu tiếp thị: ...............................................................
   - Chủ đề triển khai mẫu: ...........................................................

---

### Task 2: Lịch Biên Tập Nội Dung Mẫu (Content Calendar 2 Tuần)

| Bài số | Ngày đăng | Khung giờ | Trụ cột nội dung | Chủ đề / Tiêu đề bài viết | Định dạng ấn phẩm | Lời kêu gọi CTA |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | Thứ 2 (T1) | 11h00 | .................... | ......................................... | Ảnh đơn | .................... |
| **02** | Thứ 4 (T1) | 15h30 | .................... | ......................................... | Video ngắn | .................... |
| **03** | Thứ 6 (T1) | 18h00 | .................... | ......................................... | Album ảnh | .................... |
| **04** | Thứ 2 (T2) | 11h00 | .................... | ......................................... | Video ngắn | .................... |
| **05** | Thứ 4 (T2) | 15h30 | .................... | ......................................... | Minigame | .................... |
| **06** | Thứ 7 (T2) | 10h30 | .................... | ......................................... | Ảnh đơn | .................... |

---

### Task 3: Bản Thiết Kế Ấn Phẩm Mẫu (Prototype)
- **Định dạng lựa chọn:** Bài viết Facebook / Kịch bản Video TikTok ngắn (30s)
- **Tiêu đề giật tít (Hook):** *"...................................................."*
- **Nội dung thân bài (Body Text / Kịch bản cảnh quay):**
  .....................................................................................
  .....................................................................................
- **Lời kêu gọi hành động (CTA):** *"................................................"*
- **Đường link ấn phẩm thiết kế (Canva/Google Drive nếu có):** ........................

---

### Task 4: Đánh giá Tính Đồng Bộ với Key Message
- **Key Message chiến dịch (Session 05):** ...........................................
- **Mức độ thể hiện của ấn phẩm mẫu đối với Key Message:** ...........................
- **Tự chấm điểm mức độ sẵn sàng đăng tải (Thang 10):** ........../10 điểm
"""
    },
    # SESSION 08
    {
        "session_folder": "Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)",
        "lab_file": "MKT101_S08_Practical_Lab.md",
        "worksheet_file": "MKT101_S08_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "08",
        "title": "Bảo vệ Chiến lược Digital Marketing Chặng 1 (Đồ án Giữa kỳ)",
        "duration": "90 phút",
        "type": "Đánh giá giữa kỳ / Thuyết trình bảo vệ",
        "enterprise": "Đồ án giữa môn (Project Chặng 1)",
        "clo": "CLO5",
        "lab_content": """# Bài Đánh Giá Giữa Kỳ Buổi 08: Bảo Vệ Chiến Lược Digital Marketing Chặng 1

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)
- **Thời lượng:** 90 phút (8-10 phút trình bày + 5 phút phản biện mỗi nhóm)
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Sản phẩm nộp:** File Master Project Workbook (Tab 1 đến Tab 5) + Pitching Deck (8-10 slides)
- **Học liệu hỗ trợ:** Rubric_Midterm_Project_Evaluation.md tại thư mục BTTH
- **Chuẩn đầu ra đáp ứng:** CLO5 (Đánh giá được tính phù hợp của kế hoạch và đề xuất điều chỉnh dựa trên dữ liệu)

---

## 1. Mục tiêu bài đánh giá giữa kỳ
- Tổng hợp và rà soát tính logic liền mạch của toàn bộ 5 Tab đầu tiên trong Master Project Workbook (Audit -> Persona/CJM -> Chiến lược -> Kênh -> Nội dung).
- Chuyển hóa hồ sơ chiến lược thành Slide thuyết trình chuyên nghiệp (Pitching Deck 8-10 slides).
- Bảo vệ kế hoạch chiến lược trước Hội đồng giảng viên và chuyên gia doanh nghiệp, tiếp thu góp ý để hoàn thiện Chặng 2.

---

## 2. Bối cảnh dự án xuyên suốt Chặng 1
Các nhóm sinh viên đã trải qua 7 buổi học nền tảng, hoàn thành việc phân tích hiện trạng thị trường số của doanh nghiệp và đối thủ, thấu hiểu chân dung khách hàng, xác lập mục tiêu SMART, xây dựng định vị thương hiệu, lựa chọn kênh và lập kế hoạch nội dung. Buổi 08 là cột mốc chốt chặn quan trọng nhằm nghiệm thu tính khả thi trước khi bước sang giai đoạn lập kế hoạch ngân sách và triển khai kỹ thuật.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Hoàn thiện Hồ sơ Chiến lược Chặng 1 trên Master Project Workbook (2.5 điểm)**
  Rà soát và hoàn thiện 100% dữ liệu trên 5 Tab: Tab 1 (Audit), Tab 2 (Persona & CJM), Tab 3 (Mục tiêu & Định vị), Tab 4 (Chiến lược Kênh), và Tab 5 (Kế hoạch Nội dung & Prototype).

- **Task 2: Thiết kế Slide Thuyết trình Pitching Deck 8-10 Slides (2.5 điểm)**
  Tóm tắt kế hoạch thành bộ Slide thuyết trình theo cấu trúc chuẩn: Vấn đề thị trường -> Chân dung khách hàng -> Chiến lược & Định vị -> Kênh & Ngân sách -> Kế hoạch Nội dung & Mẫu ấn phẩm.

- **Task 3: Thuyết trình Bảo vệ Dự án Trước Hội đồng (2.5 điểm)**
  Đại diện nhóm trình bày mạch lạc trong thời gian 8-10 phút, lập luận dựa trên dữ liệu nghiên cứu thực tế và thể hiện tinh thần làm việc nhóm chuyên nghiệp.

- **Task 4: Phản biện và Lập Kế hoạch Điều chỉnh cho Chặng 2 (2.5 điểm)**
  Lắng nghe và trả lời thỏa đáng các câu hỏi phản biện từ Giảng viên; ghi chép chi tiết biên bản góp ý và đề xuất các điểm cần chỉnh sửa cho Chặng 2 của dự án.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Xem chi tiết bộ tiêu chí chấm thi tại file `Rubric_Midterm_Project_Evaluation.md` trong thư mục BTTH.
2. Chuẩn bị sẵn file Master Project Workbook hoàn chỉnh và file trình chiếu Slide trên Google Slides hoặc Canva.
3. Cử đại diện nhóm điều phối bài thuyết trình và ghi biên bản phản biện.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Tính hoàn thiện và logic của Workbook Chặng 1 (Task 1 - 2.5 điểm):**
  - Hoàn thành đầy đủ 5 Tab từ Tab 1 đến Tab 5 (1.5 điểm).
  - Luồng tư duy nhất quán từ hiện trạng đến mục tiêu và nội dung (1.0 điểm).
- **Tiêu chí 2: Chất lượng Slide Pitching Deck (Task 2 - 2.5 điểm):**
  - Slide thiết kế trực quan, đúng dung lượng 8-10 trang, không nhồi nhét chữ (1.5 điểm).
  - Trình bày dữ liệu rõ ràng, hình ảnh thương hiệu chỉn chu (1.0 điểm).
- **Tiêu chí 3: Kỹ năng thuyết trình và tác phong (Task 3 - 2.5 điểm):**
  - Đúng thời lượng quy định (8-10 phút), giọng nói tự tin, mạch lạc (1.5 điểm).
  - Phân công thành viên trình bày đồng đều, gắn kết (1.0 điểm).
- **Tiêu chí 4: Năng lực phản biện và kế hoạch điều chỉnh (Task 4 - 2.5 điểm):**
  - Trả lời đúng trọng tâm câu hỏi của Hội đồng giám khảo (1.5 điểm).
  - Có biên bản ghi nhận góp ý và kế hoạch hoàn thiện Chặng 2 rõ ràng (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 08: Biên Bản Bảo Vệ Giữa Kỳ

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thương hiệu nghiên cứu:** ........................................................
- **Thành viên tham gia thuyết trình:**
  1. ........................................................ (Phụ trách: ............)
  2. ........................................................ (Phụ trách: ............)
  3. ........................................................ (Phụ trách: ............)
  4. ........................................................ (Phụ trách: ............)
- **Ngày bảo vệ:** ...................................................................

---

### Task 1 & 2: Kiểm tra Danh mục Hồ sơ Chặng 1 đã Nộp
- [ ] Tab 1: Digital Marketing Audit (Đầy đủ dữ liệu Similarweb & Ads)
- [ ] Tab 2: Customer Persona & Customer Journey Map
- [ ] Tab 3: Mục tiêu SMART & Tuyên ngôn Định vị thương hiệu
- [ ] Tab 4: Chiến lược Kênh & Phân bổ Ngân sách sơ bộ
- [ ] Tab 5: Kế hoạch Nội dung & 01 Ấn phẩm Mẫu (Prototype)
- [ ] Slide Pitching Deck giữa kỳ (Độ dài: ...... slides)
- Đường dẫn lưu trữ Slide / Workbook: ................................................

---

### Task 3: Tóm tắt 3 Luận điểm Cốt lõi của Bài Thuyết trình
1. **Luận điểm 1 (Cơ hội thị trường):** ..............................................
2. **Luận điểm 2 (Định vị & Thông điệp):** ...........................................
3. **Luận điểm 3 (Kênh & Ấn phẩm nội dung):** .......................................

---

### Task 4: Biên Bản Phản Biện & Kế Hoạch Điều Chỉnh Chặng 2

1. **Các câu hỏi chất vấn chính từ Giảng viên / Hội đồng:**
   - Câu hỏi 1: .......................................................................
   - Câu trả lời của nhóm: ............................................................
   - Câu hỏi 2: .......................................................................
   - Câu trả lời của nhóm: ............................................................

2. **Các điểm tồn đọng cần chỉnh sửa sau góp ý:**
   - Điểm cần sửa 1: ..................................................................
   - Điểm cần sửa 2: ..................................................................

3. **Kế hoạch hành động chuẩn bị cho Chặng 2 (Session 09 - 12):**
   - Người phụ trách chỉnh sửa: .......................................................
   - Thời hạn hoàn thành: .............................................................
"""
    },
    # SESSION 09
    {
        "session_folder": "Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing",
        "lab_file": "MKT101_S09_Practical_Lab.md",
        "worksheet_file": "MKT101_S09_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "09",
        "title": "Đánh giá Website/Landing Page và Đề xuất Tối ưu SEO/Chuyển đổi (Tab 6 Workbook)",
        "duration": "30 phút",
        "type": "Lý thuyết kết hợp thực hành tại lớp",
        "enterprise": "CellphoneS",
        "clo": "CLO1, CLO4",
        "lab_content": """# Bài Thực Hành Buổi 09: Đánh Giá Website/Landing Page và Đề Xuất Tối Ưu SEO/Chuyển Đổi

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing
- **Thời lượng:** 30 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** CellphoneS
- **Công cụ triển khai:** Google Search, SEO Meta in 1-Click (hoặc xem Source), Google Sheets
- **Học liệu hỗ trợ:** Tab 6 trong Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO1, CLO4 (Vận dụng kiến thức Website, SEO On-page và Landing Page để tối ưu hóa)

---

## 1. Mục tiêu bài thực hành
- Nghiên cứu 5-10 từ khóa liên quan đến sản phẩm dự án bằng Google Search và phân loại đúng theo 4 nhóm Search Intent.
- Thực hiện kiểm tra nhanh (Audit) 01 trang sản phẩm hoặc Landing Page thực tế theo Checklist trải nghiệm chuẩn.
- Đề xuất 3 điểm cải thiện cụ thể: viết lại Title/Meta chuẩn SEO và phác thảo cấu trúc 5 khối Landing Page tại Tab 6 của Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: CellphoneS
CellphoneS vận hành hàng chục nghìn trang sản phẩm và liên tục ra mắt các Landing Page phục vụ các đợt mở bán điện thoại, phụ kiện. Để tối ưu hóa tỷ lệ chuyển đổi và thứ hạng tìm kiếm tự nhiên, đội ngũ tiếp thị phải thường xuyên rà soát thẻ Title, Meta Description và đảm bảo cấu trúc trang đích tập trung vào hành động mua hàng của người tiêu dùng.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Nghiên cứu Từ khóa và Phân loại Search Intent (2.5 điểm)**
  Tìm kiếm 5-8 từ khóa liên quan đến dòng sản phẩm công nghệ của dự án và phân loại chính xác vào 4 nhóm: Thông tin (Informational), Điều hướng (Navigational), Thương mại (Commercial), hoặc Giao dịch (Transactional).

- **Task 2: Audit Trang Sản phẩm theo Checklist Chuẩn (2.5 điểm)**
  Chọn 01 trang sản phẩm trên website CellphoneS, đánh giá nhanh theo 4 tiêu chí: Tốc độ tải trang cảm nhận trên di động, hiển thị thẻ H1, cấu trúc mô tả sản phẩm và tính nổi bật của nút CTA Mua ngay.

- **Task 3: Viết lại Thẻ Title Tag và Meta Description Chuẩn SEO (2.5 điểm)**
  Soạn thảo lại thẻ Tiêu đề (Title - dưới 60 ký tự) và Thẻ mô tả (Meta Description - 140 đến 155 ký tự) chuẩn SEO cho trang sản phẩm đã chọn, bắt buộc chứa từ khóa chính và lời kêu gọi kích thích lượt nhấp chuột.

- **Task 4: Phác thảo Bố cục Landing Page 5 Khối Chuẩn Chuyển đổi (2.5 điểm)**
  Phác thảo cấu trúc Landing Page chiến dịch gồm đủ 5 khối: Hero Banner, Lợi ích cốt lõi, Bằng chứng xã hội (Social Proof), Bảng giá ưu đãi, và Form đăng ký kèm cam kết xóa bỏ rào cản, hoàn thiện Tab 6 của Master Project Workbook.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Sử dụng Google Search trong tab ẩn danh để tìm kiếm từ khóa và quan sát trang kết quả.
2. Mở file `MKT101_Master_Project_Workbook.xlsx`, chuyển đến **Tab 6: Website & Landing Page**.
3. Điền các nội dung đề xuất tối ưu vào Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Phân loại Search Intent chuẩn xác (Task 1 - 2.5 điểm):**
  - Nghiên cứu đủ 5-8 từ khóa sát với sản phẩm dự án (1.5 điểm).
  - Phân loại đúng bản chất 4 nhóm ý định tìm kiếm (1.0 điểm).
- **Tiêu chí 2: Audit trải nghiệm trang sắc sảo (Task 2 - 2.5 điểm):**
  - Đánh giá khách quan 4 tiêu chí trải nghiệm trên giao diện di động (1.5 điểm).
  - Chỉ ra chính xác các điểm nghẽn trải nghiệm của trang (1.0 điểm).
- **Tiêu chí 3: Title và Meta chuẩn SEO On-page (Task 3 - 2.5 điểm):**
  - Đúng số lượng ký tự quy định, chứa từ khóa chính ở đầu (1.5 điểm).
  - Lời văn hấp dẫn, kích thích tỷ lệ nhấp chuột CTR (1.0 điểm).
- **Tiêu chí 4: Bố cục Landing Page 5 khối hoàn chỉnh (Task 4 - 2.5 điểm):**
  - Hoàn thiện Tab 6 trong Master Project Workbook (1.5 điểm).
  - Cấu trúc 5 khối logic, nút CTA rõ ràng và có cam kết xóa bỏ rào cản (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 09: Website & Landing Page Optimization

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** CellphoneS
- **Ngày thực hiện:** .................................................................

---

### Task 1: Bảng Phân loại Từ khóa & Search Intent

| STT | Từ khóa tìm kiếm | Nhóm Search Intent (Thông tin / Điều hướng / Thương mại / Giao dịch) | Giải thích lý do phân loại |
| :--- | :--- | :--- | :--- |
| 1 | ......................................... | .................................... | .................................................... |
| 2 | ......................................... | .................................... | .................................................... |
| 3 | ......................................... | .................................... | .................................................... |
| 4 | ......................................... | .................................... | .................................................... |
| 5 | ......................................... | .................................... | .................................................... |

---

### Task 2: Kết quả Audit Nhanh Trang Sản phẩm
- **Đường link trang sản phẩm khảo sát:** .............................................
- **Đánh giá hiển thị trên di động:** .................................................
- **Kiểm tra thẻ Heading H1:** ........................................................
- **Độ nổi bật của nút CTA Mua ngay:** ................................................
- **Điểm tồn đọng lớn nhất:** ........................................................

---

### Task 3: Soạn thảo Thẻ Tiêu Đề và Mô Tả Chuẩn SEO

1. **Thẻ Tiêu đề (Title Tag - dưới 60 ký tự):**
   - Nội dung viết lại: *"............................................................."*
   - Số lượng ký tự: .......... ký tự | Từ khóa chính: ................................

2. **Thẻ Mô tả (Meta Description - 140 đến 155 ký tự):**
   - Nội dung viết lại: *".............................................................
   ..................................................................................."*
   - Số lượng ký tự: .......... ký tự | Lời kêu gọi hành động: .........................

---

### Task 4: Phác thảo Bố cục Cấu trúc Landing Page 5 Khối

1. **Khối 1: Hero Banner:** Tiêu đề chính + Hình ảnh sản phẩm + Nút CTA 1: ...........
2. **Khối 2: Lợi ích cốt lõi & Tính năng:** Ba điểm nổi bật nhất: ....................
3. **Khối 3: Bằng chứng xã hội (Social Proof):** Đánh giá / Chứng chỉ: ...............
4. **Khối 4: Bảng giá & Ưu đãi đặc biệt:** Giá niêm yết + Quà tặng: ...................
5. **Khối 5: Form đăng ký, CTA & Cam kết:** Các trường thông tin + Cam kết: ..........
"""
    },
    # SESSION 10
    {
        "session_folder": "Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)",
        "lab_file": "MKT101_S10_Practical_Lab.md",
        "worksheet_file": "MKT101_S10_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "10",
        "title": "Thiết kế Kế hoạch Hành động và Dự toán Ngân sách 1 Tháng (Tab 7 Workbook)",
        "duration": "60 phút",
        "type": "Thực hành tại lớp",
        "enterprise": "CellphoneS",
        "clo": "CLO4",
        "lab_content": """# Bài Thực Hành Buổi 10: Thiết Kế Kế Hoạch Hành Động và Dự Toán Ngân Sách 1 Tháng

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)
- **Thời lượng:** 60 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** CellphoneS (Kế hoạch chiến dịch bán hàng trực tuyến)
- **Công cụ triển khai:** Google Sheets, Master Project Workbook
- **Học liệu hỗ trợ:** Digital_Marketing_Budget_Benchmark_Template.md và Tab 7 trong Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO4 (Xây dựng được kế hoạch Digital Marketing hoàn chỉnh gồm mục tiêu, kênh, hoạt động, KPI và tiến độ)

---

## 1. Mục tiêu bài thực hành
- Tích hợp toàn bộ chiến lược kênh, nội dung và đề xuất website thành một Kế hoạch hành động 4 tuần (Action Plan) chi tiết.
- Lập bảng dự toán ngân sách dựa trên File mẫu tích hợp sẵn công thức và bảng chỉ số Benchmark ngành tại Việt Nam.
- Rà soát tính khớp nối logic giữa Ngân sách -> Hoạt động -> Mục tiêu SMART tại Tab 7 của Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: CellphoneS
Một chiến lược tiếp thị dù xuất sắc đến đâu cũng sẽ thất bại nếu không có một kế hoạch hành động chi tiết đến từng tuần, phân công rõ người phụ trách và kiểm soát chặt chẽ ngân sách quảng cáo. CellphoneS luôn quản trị các chiến dịch mở bán thông qua bảng phân rã công việc (WBS) và dự toán chi phí chi tiết theo từng chỉ số CPC, CTR và CVR.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Lập Bảng Kế hoạch Hành động 4 Tuần (Action Plan) (2.5 điểm)**
  Phân rã các đầu việc triển khai chiến dịch trong 4 tuần: Tuần 1 (Chuẩn bị & Teasing nhận diện), Tuần 2 (Bùng nổ truyền thông & Mở bán), Tuần 3 (Thúc đẩy chuyển đổi & Tiếp thị lại), Tuần 4 (Tri ân & Chăm sóc sau bán). Ghi rõ Kênh, Tầng phễu, Hoạt động cụ thể và Người phụ trách chính.

- **Task 2: Dự toán Ngân sách Chiến dịch theo Benchmark Ngành (2.5 điểm)**
  Nhập ngân sách giả định (ví dụ 50 triệu VNĐ) vào Bảng dự toán mẫu có sẵn công thức: Ứng dụng các chỉ số Benchmark tham khảo tại Việt Nam (CPC trung bình 2.500 - 4.000 VNĐ; CTR 1.5% - 2.5%; CR chuyển đổi 2% - 3%) để ước tính số Clicks, Leads và Đơn hàng đạt được.

- **Task 3: Rà soát Tính Khớp Nối Logic với Mục tiêu SMART (2.5 điểm)**
  Đối chiếu số lượng Clicks, Leads và Đơn hàng được tính toán từ bảng ngân sách với 3 mục tiêu SMART đã cam kết tại Session 05. Kiểm tra xem ngân sách đề xuất có đủ sức đạt được mục tiêu hay cần điều chỉnh lại kỳ vọng.

- **Task 4: Xây dựng Kế hoạch Quản trị Rủi ro Cơ bản (2.5 điểm)**
  Dự liệu ít nhất 2 rủi ro phát sinh trong quá trình thực thi (ví dụ: chi phí quảng cáo CPC tăng vọt, hoặc tài khoản quảng cáo bị gián đoạn) và đề xuất phương án ứng phó dự phòng, hoàn thành Tab 7 của Master Project Workbook.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Tham khảo bảng chỉ số tham khảo tại `Digital_Marketing_Budget_Benchmark_Template.md` trong thư mục BTTH.
2. Mở file `MKT101_Master_Project_Workbook.xlsx`, chuyển đến **Tab 7: Action Plan & Budget**.
3. Điền số liệu, kiểm tra công thức tự động tính và hoàn thiện Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Action Plan 4 tuần mạch lạc và chi tiết (Task 1 - 2.5 điểm):**
  - Phân bổ hoạt động hợp lý theo từng tuần, có đầy đủ người phụ trách (1.5 điểm).
  - Bám sát dòng chảy của 3 tầng phễu TOFU - MOFU - BOFU (1.0 điểm).
- **Tiêu chí 2: Dự toán ngân sách dựa trên Benchmark xác thực (Task 2 - 2.5 điểm):**
  - Sử dụng công thức tính toán chính xác giữa Ngân sách, CPC, Clicks, CR (1.5 điểm).
  - Các chỉ số giả định phù hợp với thực tế thị trường Việt Nam (1.0 điểm).
- **Tiêu chí 3: Tính logic giữa Ngân sách và Mục tiêu SMART (Task 3 - 2.5 điểm):**
  - Đối chiếu khớp nối thuyết phục giữa nguồn lực đầu vào và kết quả đầu ra (1.5 điểm).
  - Không có sự mâu thuẫn giữa số tiền chi ra và số đơn hàng kỳ vọng (1.0 điểm).
- **Tiêu chí 4: Phương án quản trị rủi ro thực tế (Task 4 - 2.5 điểm):**
  - Hoàn thiện đầy đủ Tab 7 trong Master Project Workbook (1.5 điểm).
  - Đề xuất 2 phương án dự phòng thiết thực và khả thi (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 10: Action Plan & Dự Toán Ngân Sách

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** CellphoneS
- **Tổng ngân sách chiến dịch:** 50.000.000 VNĐ | **Thời gian:** 4 Tuần
- **Ngày thực hiện:** .................................................................

---

### Task 1: Bảng Kế hoạch Hành động 4 Tuần (Action Plan)

| Tuần | Giai đoạn chiến dịch | Tầng Phễu | Hoạt động tiếp thị trọng tâm | Kênh triển khai | Người phụ trách chính |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T1** | Khởi động & Teasing | TOFU | ......................................... | .................... | .................... |
| **T2** | Bùng nổ mở bán | TOFU/MOFU | ......................................... | .................... | .................... |
| **T3** | Chốt đơn & Re-targeting | MOFU/BOFU | ......................................... | .................... | .................... |
| **T4** | Tri ân & Chăm sóc sau bán| BOFU | ......................................... | .................... | .................... |

---

### Task 2: Dự toán Ngân sách theo Chỉ số Benchmark Ngành

| Kênh quảng cáo | Ngân sách (VNĐ) | CPC ước tính (VNĐ) | Số Clicks dự kiến | CR ước tính (%) | Số Leads / Đơn hàng dự kiến |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Facebook Ads** | .................... | .................... | .................... | ...........% | .................... |
| **Google Search** | .................... | .................... | .................... | ...........% | .................... |
| **TikTok Ads** | .................... | .................... | .................... | ...........% | .................... |
| **Tổng cộng:** | **50.000.000 VNĐ** | - | **....................** | - | **....................** |

---

### Task 3: Rà soát Logic với Mục tiêu SMART (Session 05)
- **Mục tiêu SMART đã cam kết:** .....................................................
- **Kết quả tính toán từ ngân sách:** ................................................
- **Đánh giá mức độ khả thi:** Đạt / Vượt / Chưa đủ ngân sách
- **Giải pháp điều chỉnh (nếu có chênh lệch):** ......................................

---

### Task 4: Kế hoạch Quản trị Rủi ro Thực thi
1. **Rủi ro 1 (Chi phí giá thầu CPC tăng cao đột biến):**
   - Phương án dự phòng: ..............................................................
2. **Rủi ro 2 (Tài khoản quảng cáo bị gián đoạn hoạt động):**
   - Phương án dự phòng: ..............................................................
"""
    },
    # SESSION 11
    {
        "session_folder": "Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing",
        "lab_file": "MKT101_S11_Practical_Lab.md",
        "worksheet_file": "MKT101_S11_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "11",
        "title": "Đọc dữ liệu GA4 Demo Account và Phân tích Tối ưu Phễu Chuyển đổi (Tab 8 Workbook)",
        "duration": "30 phút",
        "type": "Lý thuyết kết hợp thực hành tại lớp",
        "enterprise": "Shopee",
        "clo": "CLO1, CLO5",
        "lab_content": """# Bài Thực Hành Buổi 11: Đọc Dữ Liệu GA4 Demo Account và Phân Tích Tối Ưu Phễu

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing
- **Thời lượng:** 30 phút thực hành tại lớp
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Doanh nghiệp nghiên cứu:** Shopee & Tài khoản Google Analytics 4 Demo Account (Google Merchandise Store)
- **Công cụ triển khai:** GA4 Demo Account, Google Sheets
- **Học liệu hỗ trợ:** SOP_02_GA4_Demo_Account_Walkthrough.md và Tab 8 trong Master Project Workbook
- **Chuẩn đầu ra đáp ứng:** CLO1, CLO5 (Đo lường, đọc hiểu dữ liệu và đề xuất phương án tối ưu dựa trên KPI)

---

## 1. Mục tiêu bài thực hành
- Truy cập thành công tài khoản Google Analytics 4 Demo Account (theo hướng dẫn chuẩn SOP 02), đọc và ghi nhận các chỉ số về nguồn traffic và mức độ tương tác.
- Phân tích một bảng dữ liệu chuỗi phễu chiến dịch mẫu (Reach -> Clicks -> Leads -> Purchases), tính toán chuẩn xác các chỉ số CTR, CR, CPA và xác định điểm rớt phễu lớn nhất.
- Đề xuất 2 giải pháp tối ưu hóa cụ thể để hoàn thiện Tab 8 trong Master Project Workbook.

---

## 2. Bối cảnh doanh nghiệp thực tế: Phân tích Dữ liệu Số
Trong tiếp thị số, người quản lý không ra quyết định dựa trên cảm tính mà căn cứ vào dữ liệu định lượng. Thông qua việc quan sát dữ liệu thực tế trên tài khoản GA4 Demo Account và mô hình hóa phễu bán hàng của sàn thương mại điện tử như Shopee, sinh viên rèn luyện tư duy phát hiện điểm nghẽn và tối ưu hóa chi phí kinh doanh.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Đọc Báo cáo Thu nạp (Acquisition) trên GA4 Demo (2.5 điểm)**
  Truy cập GA4 Demo Account (theo SOP 02), mở Báo cáo Thu nạp lưu lượng (Traffic Acquisition): Ghi nhận Top 3 kênh mang lại nhiều người dùng nhất và kênh có tỷ lệ tương tác (Engagement Rate) cao nhất.

- **Task 2: Tính toán Chỉ số Hiệu suất từ Bảng Phễu Dữ liệu Mẫu (2.5 điểm)**
  Cho bộ số liệu chiến dịch mẫu: Lượt hiển thị (1.000.000), Nhấp chuột (25.000), Khách tiềm năng (1.500), Đơn hàng (150), Tổng chi phí (50.000.000 VNĐ). Hãy tính:
  1. Tỷ lệ nhấp chuột (CTR).
  2. Tỷ lệ chuyển đổi đơn hàng trên lượt nhấp (CR).
  3. Chi phí trên mỗi đơn hàng (CPA).

- **Task 3: Xác định Điểm rớt Phễu (Drop-off Point) Lớn nhất (2.5 điểm)**
  Dựa trên kết quả tính toán ở Task 2, so sánh tỷ lệ rơi rụng giữa các chặng và chỉ ra chặng phễu nào đang có mức độ thất thoát khách hàng nghiêm trọng nhất, phân tích 2 nguyên nhân giả định.

- **Task 4: Đề xuất 2 Phương án Tối ưu và Bảng KPI Theo dõi (2.5 điểm)**
  Đưa ra 2 hành động tối ưu hóa cụ thể để cải thiện điểm nghẽn đã tìm thấy và hoàn thành Bảng KPI theo dõi tại Tab 8 của Master Project Workbook.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Đọc kỹ các bước đăng nhập và định hướng màn hình tại `SOP_02_GA4_Demo_Account_Walkthrough.md` trong thư mục BTTH.
2. Mở file `MKT101_Master_Project_Workbook.xlsx`, chuyển đến **Tab 8: KPI & Tối ưu Phễu**.
3. Điền các công thức tính toán và hoàn thiện Phiếu trình bày bài làm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Đọc báo cáo GA4 chuẩn xác (Task 1 - 2.5 điểm):**
  - Trích xuất đúng số liệu Top 3 nguồn traffic và Engagement Rate từ GA4 Demo (1.5 điểm).
  - Có nhận xét xác thực về chất lượng của từng nguồn lưu lượng (1.0 điểm).
- **Tiêu chí 2: Tính toán công thức chuẩn mực (Task 2 - 2.5 điểm):**
  - Tính toán chính xác 100% các chỉ số CTR, CR và CPA kèm đơn vị đo (1.5 điểm).
  - Thể hiện rõ các bước áp dụng công thức (1.0 điểm).
- **Tiêu chí 3: Định vị điểm rớt phễu chính xác (Task 3 - 2.5 điểm):**
  - Chỉ ra đúng chặng phễu bị nghẽn nghiêm trọng nhất (1.5 điểm).
  - Phân tích nguyên nhân sâu sắc, có căn cứ thực tế (1.0 điểm).
- **Tiêu chí 4: Đề xuất tối ưu sắc bén và hoàn thiện Tab 8 (Task 4 - 2.5 điểm):**
  - Hoàn thiện đầy đủ Tab 8 trong Master Project Workbook (1.5 điểm).
  - Hai giải pháp đề xuất có tính hành động cao và đo lường được (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 11: Đọc GA4 & Tối Ưu Phễu

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thành viên tham gia:** 1. ........................................................
                          2. ........................................................
                          3. ........................................................
- **Doanh nghiệp:** Shopee / GA4 Demo Account
- **Ngày thực hiện:** .................................................................

---

### Task 1: Dữ liệu Thu thập từ GA4 Demo Account (Traffic Acquisition)

1. **Top 3 Kênh mang lại nhiều người dùng nhất (Users):**
   - Kênh 1: .................................................... (Số Users: ...........)
   - Kênh 2: .................................................... (Số Users: ...........)
   - Kênh 3: .................................................... (Số Users: ...........)

2. **Kênh có Tỷ lệ tương tác (Engagement Rate) cao nhất:**
   - Tên kênh: .................................................. (Tỷ lệ: ............%)

---

### Task 2: Tính toán Chỉ số Hiệu suất Chiến dịch Mẫu

*Số liệu đề bài: Impressions = 1.000.000 | Clicks = 25.000 | Leads = 1.500 | Orders = 150 | Chi phí = 50.000.000 VNĐ*

1. **Tỷ lệ nhấp chuột (CTR):**
   - Công thức: $\\text{CTR} = (25.000 / 1.000.000) \\times 100\\%$
   - Kết quả: .................................... %

2. **Tỷ lệ chuyển đổi đơn hàng trên Clicks (CR):**
   - Công thức: $\\text{CR} = (150 / 25.000) \\times 100\\%$
   - Kết quả: .................................... %

3. **Chi phí trên mỗi đơn hàng (CPA):**
   - Công thức: $\\text{CPA} = 50.000.000 / 150$
   - Kết quả: .................................... VNĐ/đơn hàng

---

### Task 3: Xác định Điểm rớt Phễu (Drop-off Point) Lớn nhất
- **Chặng phễu bị rớt mạnh nhất:** Từ .......................... sang ..........................
- **Tỷ lệ rơi rụng (% thất thoát):** .................................... %
- **Hai nguyên nhân giả định chính:**
  1. Nguyên nhân 1: ...................................................................
  2. Nguyên nhân 2: ...................................................................

---

### Task 4: Đề xuất 2 Hành động Tối ưu Cụ thể
1. **Hành động tối ưu 1:** ...........................................................
   - Mục tiêu cải thiện chỉ số: .......................................................
2. **Hành động tối ưu 2:** ...........................................................
   - Mục tiêu cải thiện chỉ số: .......................................................
"""
    },
    # SESSION 12
    {
        "session_folder": "Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan",
        "lab_file": "MKT101_S12_Practical_Lab.md",
        "worksheet_file": "MKT101_S12_Phieu_Trinh_Bay_Bai_Lam.md",
        "session_num": "12",
        "title": "Bảo vệ Kế hoạch Digital Marketing Hoàn chỉnh (Final Project Defense)",
        "duration": "90 phút",
        "type": "Thực hành / Đánh giá cuối kỳ",
        "enterprise": "Final Digital Marketing Plan (Tổng kết môn)",
        "clo": "CLO4, CLO5",
        "lab_content": """# Bài Đánh Giá Cuối Kỳ Buổi 12: Bảo Vệ Kế Hoạch Digital Marketing Hoàn Chỉnh

- **Môn học:** MKT101 - Digital Marketing
- **Buổi học:** Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan
- **Thời lượng:** 90 phút (10-12 phút thuyết trình + 5 phút phản biện mỗi nhóm)
- **Hình thức làm việc:** Nhóm dự án môn học (3-4 sinh viên)
- **Sản phẩm nộp:** Master Project Workbook (8 Tab hoàn thiện) + Pitching Deck (12-15 slides)
- **Học liệu hỗ trợ:** Rubric_Final_Project_Defense.md tại thư mục BTTH
- **Chuẩn đầu ra đáp ứng:** CLO4 (Xây dựng kế hoạch hoàn chỉnh) và CLO5 (Đánh giá và bảo vệ kế hoạch dựa trên dữ liệu)

---

## 1. Mục tiêu bài đánh giá cuối kỳ
- Nghiệm thu tính liền mạch toàn diện của toàn bộ 8 Tab trong Master Project Workbook (Audit -> Persona -> Chiến lược -> Kênh -> Nội dung -> Web/SEO -> Action Plan -> KPI & Tối ưu).
- Chuyển hóa kế hoạch hành động thành Pitching Deck chuẩn mực (12-15 slides) dẫn dắt bằng tư duy dữ liệu.
- Thuyết trình bảo vệ kế hoạch tiếp thị số và trả lời xuất sắc các câu hỏi phản biện từ Hội đồng chuyên môn.

---

## 2. Bối cảnh bảo vệ dự án tốt nghiệp môn học (PBL)
Môn học MKT101 vận hành theo phương pháp học tập qua dự án (Project-Based Learning). Buổi 12 là ngày hội bảo vệ kế hoạch Digital Marketing hoàn chỉnh. Mỗi nhóm đóng vai trò như một đội ngũ tiếp thị nội bộ hoặc Agency chuyên nghiệp pitching đề xuất chiến dịch tiếp thị số trước Ban Giám đốc doanh nghiệp.

---

## 3. Nhiệm vụ thực hành (4 Tasks bắt buộc)

- **Task 1: Hoàn thiện 100% Master Project Workbook 8 Tab (2.5 điểm)**
  Rà soát toàn bộ các công thức tính toán và số liệu trong cả 8 Tab, bảo đảm tính khớp nối chặt chẽ giữa Mục tiêu -> Chiến lược -> Kênh -> Ngân sách -> KPI và Phương án tối ưu.

- **Task 2: Thiết kế Slide Pitching Deck Chuẩn 12-15 Slides (2.5 điểm)**
  Xây dựng bộ slide thuyết trình chuyên nghiệp: Tóm tắt bức tranh nghiên cứu, định vị thương hiệu, kế hoạch triển khai 4 tuần, phân bổ ngân sách 50 triệu và bảng dự báo hiệu quả kinh doanh.

- **Task 3: Thuyết trình Bảo vệ Kế hoạch Trước Hội đồng (2.5 điểm)**
  Thuyết trình tự tin trong thời gian 10-12 phút, làm nổi bật tính khả thi về mặt tài chính và sự am hiểu sâu sắc về khách hàng mục tiêu.

- **Task 4: Trả lời Phản biện và Hoàn thiện Hồ sơ Đóng gói Dự án (2.5 điểm)**
  Phản biện sắc bén trước các câu hỏi của Giảng viên và Chuyên gia doanh nghiệp; hoàn thiện biên bản tổng kết môn học.

---

## 4. Hướng dẫn thực hiện chi tiết
1. Nghiên cứu kỹ Bộ tiêu chí đánh giá tại file `Rubric_Final_Project_Defense.md` trong thư mục BTTH.
2. Kiểm tra đường dẫn chia sẻ file Master Project Workbook và Slide thuyết trình ở chế độ công khai để Hội đồng theo dõi.
3. Hoàn thiện Phiếu trình bày bài làm và nộp hồ sơ dự án.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric thang điểm 10.0)

Tiêu chí đánh giá kết quả thực hành dựa trên thang điểm 10.0:

- **Tiêu chí 1: Chất lượng Master Project Workbook 8 Tab (Task 1 - 2.5 điểm):**
  - Hoàn thiện trọn vẹn 8 Tab, không có ô dữ liệu trống hoặc công thức lỗi (1.5 điểm).
  - Tính logic liền mạch xuyên suốt từ nghiên cứu đến thực thi (1.0 điểm).
- **Tiêu chí 2: Chất lượng Slide Pitching Deck (Task 2 - 2.5 điểm):**
  - Thiết kế chuẩn mực, hình ảnh sắc nét, dung lượng 12-15 trang (1.5 điểm).
  - Lập luận dựa trên số liệu và minh chứng rõ ràng (1.0 điểm).
- **Tiêu chí 3: Kỹ năng thuyết trình chuyên nghiệp (Task 3 - 2.5 điểm):**
  - Đúng thời lượng (10-12 phút), diễn đạt truyền cảm hứng và thuyết phục (1.5 điểm).
  - Phối hợp nhóm nhịp nhàng, tác phong chuyên nghiệp (1.0 điểm).
- **Tiêu chí 4: Năng lực phản biện và bảo vệ luận điểm (Task 4 - 2.5 điểm):**
  - Trả lời thông minh, bảo vệ vững chắc tính khả thi của kế hoạch (1.5 điểm).
  - Tinh thần cầu thị, tiếp thu phản hồi chuyên nghiệp (1.0 điểm).
""",
        "worksheet_content": """# Phiếu Trình Bày Bài Làm Buổi 12: Hồ Sơ Bảo Vệ Final Project

### Thông tin nhóm dự án
- **Tên nhóm / Dự án:** ..............................................................
- **Thương hiệu nghiên cứu:** ........................................................
- **Thành viên nhóm:** 1. ...........................................................
                       2. ...........................................................
                       3. ...........................................................
                       4. ...........................................................
- **Ngày bảo vệ:** ...................................................................

---

### Task 1: Bảng Kiểm Tra Hoàn Thiện 8 Tab Master Project Workbook
- [ ] Tab 1: Digital Marketing Audit (Hiện trạng & Đối thủ)
- [ ] Tab 2: Customer Persona & Customer Journey Map
- [ ] Tab 3: Mục tiêu SMART & Tuyên ngôn Định vị
- [ ] Tab 4: Chiến lược Kênh & Phân bổ Ngân sách
- [ ] Tab 5: Kế hoạch Nội dung & Mẫu ấn phẩm Prototype
- [ ] Tab 6: Đề xuất Tối ưu Website, SEO & Landing Page
- [ ] Tab 7: Kế hoạch Hành động 4 tuần & Dự toán chi phí
- [ ] Tab 8: Bảng KPI Đo lường & Phương án Tối ưu Phễu
- Đường dẫn file Workbook hoàn chỉnh: ................................................

---

### Task 2: Hồ Sơ Slide Pitching Deck Cuối Kỳ
- Tổng số slides: ........... slides (Khung chuẩn 12-15 slides)
- Điểm nhấn thị giác & dữ liệu lớn nhất trong slide: ................................
- Đường dẫn file trình chiếu: ........................................................

---

### Task 3 & 4: Tóm Tắt Phản Biện & Đánh Giá Tổng Kết

1. **Hai câu hỏi chất vấn hóc búa nhất từ Hội đồng chuyên môn:**
   - Câu hỏi 1: .......................................................................
   - Hướng giải trình của nhóm: .......................................................
   - Câu hỏi 2: .......................................................................
   - Hướng giải trình của nhóm: .......................................................

2. **Bài học kinh nghiệm lớn nhất tích lũy qua toàn bộ dự án môn học:**
   - Về tư duy chiến lược tiếp thị số: ................................................
   - Về kỹ năng phân tích và sử dụng dữ liệu: .........................................
   - Về kỹ năng phối hợp làm việc nhóm: ...............................................

3. **Chữ ký xác nhận của đại diện nhóm:** .............................................
"""
    }
]

def main():
    print("=" * 80)
    print("BẮT ĐẦU SẢN XUẤT 12 BÀI THỰC HÀNH (LABS) VÀ 12 PHIẾU BÀI LÀM (WORKSHEETS) MKT101 VER 2")
    print("=" * 80)

    count_labs = 0
    count_worksheets = 0

    for item in LABS_DATA:
        session_dir = os.path.join(COURSE_DIR, item["session_folder"])
        btth_dir = os.path.join(session_dir, "BTTH")
        os.makedirs(btth_dir, exist_ok=True)

        lab_path = os.path.join(btth_dir, item["lab_file"])
        ws_path = os.path.join(btth_dir, item["worksheet_file"])

        # Write Practical Lab
        with open(lab_path, "w", encoding="utf-8") as f:
            f.write(item["lab_content"].strip() + "\n")
        count_labs += 1
        print(f" -> Đã xuất bản Lab: {item['lab_file']}")

        # Write Worksheet
        with open(ws_path, "w", encoding="utf-8") as f:
            f.write(item["worksheet_content"].strip() + "\n")
        count_worksheets += 1
        print(f" -> Đã xuất bản Phiếu bài làm: {item['worksheet_file']}")

    print("=" * 80)
    print(f"HOÀN TẤT: {count_labs} Bài thực hành (Labs) và {count_worksheets} Phiếu bài làm.")
    print("=" * 80)

if __name__ == "__main__":
    main()
