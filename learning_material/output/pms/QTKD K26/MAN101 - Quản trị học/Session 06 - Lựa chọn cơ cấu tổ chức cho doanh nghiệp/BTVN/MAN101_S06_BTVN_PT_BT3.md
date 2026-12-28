# Bài tập về nhà: Tính toán tối ưu hóa tầm hạn quản trị và tinh gọn nấc thang quản trị tại MediCare Pharma

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S06_L01_BTVN_VDNC_BT3

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 06 - Lựa chọn cơ cấu tổ chức cho doanh nghiệp

- **Lesson:** Lesson 1: Thực hành thiết kế và lựa chọn cơ cấu tổ chức

- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC) - Khá

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Cơ cấu tổ chức hiện tại của MediCare Pharma có tới 6 cấp quản trị từ Tổng Giám đốc xuống tới nhân viên trực tiếp (CEO -&gt; Phó TGĐ -&gt; Giám đốc Khối -&gt; Trưởng phòng -&gt; Phó phòng -&gt; Trưởng nhóm -&gt; Nhân viên). Tầm hạn quản trị trung bình của mỗi quản lý chỉ là 3.5 nhân viên, tạo ra bộ máy hành chính cồng kềnh và chi phí quản lý cao.

## 3. Tình huống

Trong vai trò Chuyên viên Tái thiết Kế Tổ chức, bạn cần tính toán mở rộng tầm hạn quản trị (Span of Control), tinh giản nấc thang quản trị từ 6 cấp xuống còn 4 cấp và tính toán số lượng nhân sự quản lý gián tiếp tiết giảm được.

## 4. Dữ liệu / Thông tin đầu vào

| Thông số tổ chức | Hiện trạng | Phương án Tinh gọn đề xuất |
| --- | --- | --- |
| **Tổng số nhân sự toàn tập đoàn** | 1.200 nhân sự | 1.200 nhân sự |
| **Số nấc thang quản trị (Cấp bậc)** | 6 cấp bậc quản lý | 4 cấp bậc quản lý |
| **Tầm hạn quản trị bình quân (Span)** | 3.5 nhân viên / quản lý | 7.0 nhân viên / quản lý |
| **Số lượng cấp quản lý gián tiếp** | 240 cán bộ quản lý | 150 cán bộ quản lý (tiết giảm 90 vị trí) |
| **Chi phí lương bình quân quản lý** | 35 triệu VNĐ/người/tháng | 40 triệu VNĐ/người/tháng (tăng lương năng lực) |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

### Nhiệm vụ 1: Phân tích hệ lụy của cơ cấu 'Hình tháp cao' (Tall Structure)

Chỉ rõ 03 tác hại nghiêm trọng khi MediCare Pharma duy trì 6 cấp bậc quản trị với tầm hạn quản trị hẹp (3.5): Tốc độ truyền đạt thông tin méo mó, chi phí quản lý phình to và sự thụ động của nhân viên cấp dưới.

### Nhiệm vụ 2: Tính toán bài toán tài chính tinh gọn bộ máy

Tính toán số tiền lương tiết kiệm ròng hàng năm của tập đoàn khi tinh giản từ 240 quản lý xuống 150 quản lý:

- Chi phí lương quản lý cũ: = 240 người * 35 triệu VNĐ * 12 tháng = 100.8 tỷ VNĐ/năm.

- Chi phí lương quản lý mới: = 150 người * 40 triệu VNĐ * 12 tháng = 72.0 tỷ VNĐ/năm.

- Số tiền tiết kiệm ròng: = 100.8 tỷ - 72.0 tỷ = 28.8 tỷ VNĐ/năm.

### Nhiệm vụ 3: Đánh giá điều kiện để mở rộng tầm hạn quản trị lên 7.0

Xác định 03 điều kiện bắt buộc về năng lực công nghệ (ERP số hóa), trình độ chuyên môn của nhân viên và quy trình làm việc chuẩn mực để nhà quản trị có thể quản lý hiệu quả 7 cấp dưới mà không bị quá tải.

### Nhiệm vụ 4: Kế hoạch điều chuyển và tái đào tạo 90 cán bộ quản lý dôi dư

Đề xuất phương án nhân sự nhân văn: Điều chuyển 90 nhân sự quản lý gián tiếp sang các vị trí chuyên gia phát triển thị trường và tư vấn kỹ thuật trực tiếp tạo ra doanh thu.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích tối ưu hóa tầm hạn quản trị (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Báo cáo phân tích hệ lụy của bộ máy hình tháp cồng kềnh.

- Bảng tính toán chi tiết bài toán tài chính tiết kiệm 28.8 tỷ VNĐ.

- 3 điều kiện tiên quyết mở rộng tầm hạn quản trị.

- Kế hoạch điều chuyển 90 nhân sự hợp tình hợp lý.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Phân tích bản chất tầm hạn quản trị (25% - 2.5 điểm)**

Lý giải sâu sắc mối liên hệ giữa số cấp quản trị, tầm hạn quản lý và tốc độ truyền tin (2.5 điểm).

- **Tiêu chí 2: Tính toán tài chính chuẩn xác (30% - 3.0 điểm)**

Áp dụng đúng công thức: Tiết kiệm ròng = (240 * 35 * 12) - (150 * 40 * 12) = 100.8 - 72.0 = 28.8 tỷ VNĐ (2.0 điểm).

- Nêu bật tác động giảm tỷ lệ SG&amp;A của khoản tiết kiệm này (1.0 điểm).

- **Tiêu chí 3: Xác định điều kiện mở rộng Span of Control (25% - 2.5 điểm)**

Chỉ ra vai trò của chuẩn hóa quy trình, năng lực nhân sự và công cụ số (2.5 điểm).

- **Tiêu chí 4: Phương án tái cơ cấu nhân sự nhân văn (20% - 2.0 điểm)**

Giải pháp điều chuyển tạo giá trị gia tăng thay vì sa thải cực đoan (2.0 điểm).