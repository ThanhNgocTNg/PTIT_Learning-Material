# TỪ ĐIỂN DỮ LIỆU & HƯỚNG DẪN THỰC HÀNH (DATA DICTIONARY)
## Học phần: AI301 - Session 02 | VinFast Sales Financing Advisory Agent

### 1. Danh mục các tệp dữ liệu
1. `vinfast_car_models.csv`: Danh mục 10 phiên bản xe điện VinFast (VF 3 đến VF 9) kèm thông số pin và chính sách giá.
2. `financing_loan_packages.csv`: Chính sách lãi suất và tỷ lệ vay tối đa của 5 ngân hàng đối tác.
3. `customer_financial_profiles.csv`: 50 hồ sơ khách hàng gửi yêu cầu tư vấn phương án trả góp.

### 2. Công thức tính toán tài chính chuẩn (Amortization Formula)
- Tiền gốc trả hàng tháng: $G = \frac{P}{N}$
- Tiền lãi tháng đầu: $L_1 = P \times \frac{r}{12}$
- Nghĩa vụ nợ hàng tháng: $M_1 = G + L_1$
- Tỷ lệ an toàn tài chính (Debt Service Ratio - DSR): $DSR = \frac{M_1 + \text{Nợ cũ}}{\text{Thu nhập}} \le 50\%$
