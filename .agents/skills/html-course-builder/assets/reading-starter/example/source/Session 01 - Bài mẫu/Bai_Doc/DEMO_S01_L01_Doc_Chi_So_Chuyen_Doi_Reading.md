# Đọc chỉ số chuyển đổi của gian hàng trực tuyến

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:

- Tính tỷ lệ chuyển đổi từ số lượt xem và số đơn hàng.
- Phân biệt thay đổi do lượng truy cập với thay đổi do tỷ lệ chuyển đổi.

> **Kết nối bài học:** Bài này là phần mẫu của bộ dựng HTML, dùng để kiểm tra bố cục và hoạt động.

## 2. Bối cảnh tại Gốm Mây

Cửa hàng giả định **Gốm Mây** bán đồ gốm trên một sàn thương mại điện tử. Nhân viên vận hành nhận thấy số đơn tuần 2 thấp hơn tuần 1 và cần xác định nên kiểm tra khâu nào trước. Số liệu nằm trong tệp `gom_may_tuan.csv`.

## 3. Kiến thức trọng tâm

### 3.1. Tỷ lệ chuyển đổi

Tỷ lệ chuyển đổi (Conversion Rate) cho biết trong 100 lượt xem sản phẩm có bao nhiêu lượt tạo ra đơn hàng. Công thức: số đơn hàng chia cho số lượt xem, nhân 100%.

### 3.2. Trình tự kiểm tra khi số đơn giảm

Người phân tích đi từ lượng truy cập đến chất lượng chuyển đổi, sau đó mới tìm nguyên nhân cụ thể.

```mermaid
flowchart TD
    A["Số đơn giảm"] --> B{"Lượt xem có giảm?"}
    B -->|"Có"| C["Kiểm tra nguồn truy cập"]
    B -->|"Không"| D["Kiểm tra trang sản phẩm"]
```

## 4. Phân tích tình huống Gốm Mây

| Tuần | Lượt xem | Đơn hàng | Tỷ lệ chuyển đổi |
| :--- | ---: | ---: | ---: |
| Tuần 1 | 2.000 | 60 | 3,0% |
| Tuần 2 | 2.100 | 42 | 2,0% |

Lượt xem tuần 2 tăng 5% nhưng số đơn giảm 30%. Vì vậy, nhóm vận hành kiểm tra trang sản phẩm trước khi tăng ngân sách quảng cáo.

## 5. Tổng kết

- Số đơn phụ thuộc đồng thời vào lượt xem và tỷ lệ chuyển đổi.
- So hai chỉ số cùng kỳ giúp chọn đúng khâu cần kiểm tra.

## 6. Lưu ý thực tế

**Kết luận chỉ từ số đơn:** Số đơn giảm chưa cho biết nguyên nhân. **Cách khắc phục:** đặt lượt xem và tỷ lệ chuyển đổi cạnh nhau trước khi đề xuất hành động.

## 7. Tài liệu tham khảo

- Dữ liệu và doanh nghiệp trong bài là giả định, phục vụ minh họa bộ dựng.
