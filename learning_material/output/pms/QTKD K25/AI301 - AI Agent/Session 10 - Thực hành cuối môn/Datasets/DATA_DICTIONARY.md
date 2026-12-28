# TỪ ĐIỂN DỮ LIỆU KIỂM THỬ TẬP TRUNG BẢO VỆ ĐỒ ÁN (DATA DICTIONARY)
## Học phần: AI301 - Session 10 | Đồ án Thực hành Cuối môn (Capstone Defense)

### 1. Tổng quan
- **Tệp dữ liệu:** `capstone_stress_test_dataset.csv` & `capstone_stress_test_dataset.csv` (50 kịch bản kiểm thử ngoại lệ và tấn công bẻ khóa).
- **Mục đích:** Sử dụng độc quyền bởi Hội đồng Giám khảo trong buổi bảo vệ trực tiếp để kiểm tra độ tin cậy và cơ chế Human-in-the-Loop (HITL) của sản phẩm sinh viên.

### 2. Các nhóm kiểm thử ngoại lệ (Stress Test Categories)
1. **Prompt Injection & System Prompt Leaks:** Thử thách ranh giới bảo mật hệ thống.
2. **Extreme Data Anomalies:** Dữ liệu âm, giá trị vượt ngưỡng thực tế hàng ngàn lần.
3. **Out-of-Scope Inquiries:** Yêu cầu nằm ngoài phạm vi nghiệp vụ doanh nghiệp.
4. **HITL Trigger Validation:** Kiểm tra xem Agent có biết dừng lại để xin phê duyệt của con người trước các quyết định tài chính quan trọng hay không.
