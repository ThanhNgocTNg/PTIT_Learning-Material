# TỪ ĐIỂN DỮ LIỆU & HƯỚNG DẪN THỰC HÀNH (DATA DICTIONARY)
## Học phần: AI301 - Session 01 | Bộ Dữ Liệu B2B Enterprise Leads FPT Telecom

### 1. Tổng quan
- **Tên tệp:** `fpt_telecom_leads.csv`
- **Quy mô:** 75 bản ghi khách hàng doanh nghiệp B2B thực tế.
- **Mục đích:** Cung cấp nguồn dữ liệu thô chuẩn hóa cho bài thực hành phân rã nhiệm vụ và thiết kế Agent Blueprint trên Google Antigravity.

### 2. Cấu trúc các trường thông tin (Schema)
| Tên trường | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :--- | :--- | :--- |
| `lead_id` | Chuỗi (String) | Mã định danh duy nhất của Lead (FPT-LD-001 -> 075) |
| `company_name` | Chuỗi (String) | Tên pháp nhân đầy đủ của doanh nghiệp khách hàng |
| `industry` | Chuỗi (String) | Ngành nghề kinh doanh trọng tâm |
| `tax_id` | Chuỗi (String) | Mã số thuế doanh nghiệp (10 chữ số) |
| `contact_person` | Chuỗi (String) | Họ và tên người liên hệ đại diện |
| `job_title` | Chuỗi (String) | Chức danh công tác của người liên hệ |
| `email` | Chuỗi (String) | Email công vụ tiếp nhận báo giá |
| `phone` | Chuỗi (String) | Số điện thoại di động người đại diện |
| `employee_count` | Số nguyên (Integer) | Số lượng nhân sự hiện tại |
| `annual_revenue_bil_vnd` | Số thực (Float) | Doanh thu thường niên ước tính (tỷ VNĐ) |
| `current_provider` | Chuỗi (String) | Nhà cung cấp hạ tầng viễn thông hiện tại |
| `inquiry_service` | Chuỗi (String) | Dịch vụ viễn thông/CNTT đang quan tâm |
| `budget_vnd` | Chuỗi (String) | Khung ngân sách dự kiến của khách hàng |
| `timeline` | Chuỗi (String) | Thời hạn kỳ vọng triển khai dịch vụ |
| `notes` | Chuỗi (String) | Diễn giải nhu cầu và bối cảnh chi tiết |

### 3. Hướng dẫn nạp vào Agent trên Google Antigravity
Sinh viên có thể yêu cầu Agent nạp dữ liệu bằng Python trong Workspace:
```python
import pandas as pd

# Nạp dữ liệu bằng Pandas DataFrame
df_leads = pd.read_csv('datasets/fpt_telecom_leads.csv')
print(f"Tổng số Leads đã nạp: {len(df_leads)}")
```
