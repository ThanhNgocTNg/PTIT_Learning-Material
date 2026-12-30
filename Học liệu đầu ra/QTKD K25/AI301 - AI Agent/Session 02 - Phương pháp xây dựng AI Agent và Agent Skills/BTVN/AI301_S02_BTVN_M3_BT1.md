# Bài tập về nhà: Xây dựng và kiểm thử Custom Skill tính toán tài chính xe điện VinFast

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S02_BTVN_M3_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 02 - Phương pháp xây dựng AI Agent và Agent Skills
- **Mức độ:** Mức 3: Phân tích & Tích hợp - Bloom Level 4
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm 2 sinh viên

## 2. Bối cảnh
VinFast Showroom triển khai chính sách tài chính đa dạng: Trả góp ngân hàng, Thuê pin linh hoạt và Mua đứt kèm pin.

## 3. Tình huống
Khách hàng mua xe thường phân vân giữa phương án trả góp 36 tháng và 60 tháng. Bạn phải thiết kế quy trình hoạt động cho Kỹ năng `ev_financing_calculator` sử dụng công cụ tính toán tự động để xác định số tiền thanh toán hàng tháng theo dư nợ giảm dần và thiết kế 3 bộ Test Case kiểm thử độ tin cậy.

## 4. Dữ liệu / Thông tin đầu vào
Giá xe VF 7 Plus: 999.000.000 VNĐ. Khách hàng trả trước 25%. Lãi suất ưu đãi năm đầu 7.5%/năm, các năm sau 9.5%/năm. Thời hạn vay 48 tháng.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập Kịch bản Prompting Tính toán Tài chính:** Viết prompt điều khiển Agent tính toán chi tiết số tiền gốc, tiền lãi và tổng chi phí trong suốt kỳ vay.
- **Nhiệm vụ 2: Đóng gói Custom Skill hoàn chỉnh:** Soạn thảo SKILL.md, tài liệu lãi suất ngân hàng trong `references/`.
- **Nhiệm vụ 3: Thiết kế 3 bộ kiểm thử (Chuẩn, Biên, Đối kháng):** Chạy thử nghiệm bẫy lỗi và đánh giá phản ứng của Skill trước các câu lệnh lừa đảo prompt.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Kỹ thuật Markdown (.md).
- Dung lượng: 400 - 550 từ.
- Kèm kết quả chạy 3 bộ Test Cases có số liệu minh chứng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Quy trình tính toán và bảng đối chiếu số liệu tài chính chính xác (3.5 điểm).
 - Xác định đúng các tham số đầu vào và công thức tính trả góp chuẩn mực (2.0 điểm).
 - Trình bày bảng kết quả rõ ràng, đầy đủ các chỉ số tài chính cần thiết (1.5 điểm).
- Tiêu chí 2: Đóng gói Custom Skill chuẩn cấu trúc 4 phần (3.0 điểm).
 - Tệp SKILL.md và tài liệu tham chiếu chuẩn hóa (1.5 điểm).
 - Tách biệt tuyệt đối giữa tri thức tra cứu và mã lệnh thực thi (1.5 điểm).
- Tiêu chí 3: Thiết kế và thực thi 3 bộ Test Cases xuất sắc (3.5 điểm).
 - Test case chuẩn ra kết quả chính xác từng đồng (1.5 điểm).
 - Test case biên và đối kháng bắt lỗi thành công, giữ vững an toàn (2.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
