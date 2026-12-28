# Bài tập về nhà: Thiết kế hệ sinh thái tiếp cận các bệnh viện tư nhân xây dựng hệ thống Bệnh án Điện tử Cloud CMC Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S06_L01_BTVN_TK_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 06 - Thực hành
- **Lesson:** Lesson 1: Thực hành tiếp cận và giao tiếp với khách hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Bộ Y tế ban hành lộ trình bắt buộc 100% bệnh viện trên cả nước phải loại bỏ hoàn toàn bệnh án giấy và chuyển đổi sang Bệnh án Điện tử (EMR - Electronic Medical Record) lưu trữ trên nền tảng đám mây an toàn.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Phát triển Giải pháp Y tế Số (Digital Healthcare Solutions Director)

Các bệnh viện đa khoa tư nhân quy mô 100 - 500 giường bệnh đang chịu áp lực lớn về thời hạn hoàn thành bệnh án điện tử nhưng hạ tầng máy chủ cục bộ (Server phòng lạnh) cũ kỹ không đáp ứng được dung lượng lưu trữ khổng lồ của hình ảnh chụp cắt lớp vi tính CT-Scanner và cộng hưởng từ MRI. Nếu lưu trữ đám mây thông thường, họ sợ bị rò rỉ hồ sơ bệnh nhân vi phạm pháp luật bảo mật y tế. Bạn cần thiết kế một hệ sinh thái tiếp cận dự án y tế toàn diện từ việc chẩn đoán an toàn thông tin đến giải pháp hạ tầng điện toán đám mây CMC Healthcare Cloud.

## 4. Dữ liệu / Thông tin đầu vào
| Các bên liên quan trong Bệnh viện | Mối quan tâm hàng đầu | Nỗi sợ hãi lớn nhất | Điểm chạm tiếp cận của CMC |
| :--- | :--- | :--- | :--- |
| **Giám đốc Bệnh viện (Thầy thuốc Ưu tú)**| Uy tín bệnh viện, nâng cao tốc độ cứu chữa người bệnh | Hệ thống sập giữa ca phẫu thuật, rò rỉ hồ sơ sức khỏe bệnh nhân | Báo cáo giải pháp hệ thống đám mây tiêu chuẩn y tế quốc tế chuẩn bảo mật y tế và dữ liệu cá nhân |
| **Trưởng phòng Công nghệ Thông tin** | Khả năng tích hợp với hệ thống quản lý bệnh viện HIS hiện tại | Phải đập đi xây lại hệ thống, mất nhiều công bảo trì server | Bản thiết kế kiến trúc đám mây lai (Hybrid Cloud) kết nối mượt mà |
| **Trưởng phòng Kế hoạch Tài chính** | Tối ưu hóa chi phí đầu tư ban đầu, dự toán ngân sách | Phải chi hàng chục tỷ mua máy chủ vật lý mới | Chuyển đổi từ chi phí mua sắm lớn (CapEx) sang thuê bao dịch vụ hàng tháng (OpEx) |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế Ma trận Tiếp cận Ba đỉnh Y tế (Medical Tri-Pillar Engagement)
Xây dựng thông điệp và tài liệu chuyên biệt phục vụ 3 đối tượng: Lãnh đạo Y khoa, Chuyên gia CNTT và Quản lý Tài chính bệnh viện.

### Nhiệm vụ 2: Sáng tạo Chương trình 'Thẩm định An toàn Dữ liệu Y tế 0 Đồng'
Cung cấp gói khảo sát miễn phí đánh giá mức độ sẵn sàng chuyển đổi EMR theo Thông tư 46/2018/TT-BYT của Bộ Y tế.

### Nhiệm vụ 3: Thiết kế Bài toán Chuyển dịch Tài chính CapEx sang OpEx
Chứng minh bệnh viện không cần bỏ ra 5 tỷ đầu tư cụm máy chủ mà chỉ cần chi trả 45 triệu/tháng theo mô hình Cloud as a Service.

### Nhiệm vụ 4: Xây dựng quy trình phối hợp triển khai thử nghiệm hệ thống lưu trữ PACS Cloud
Quy định quy trình kết nối thử nghiệm hệ thống truyền hình ảnh y khoa PACS giữa máy chụp MRI và CMC Cloud trong 30 ngày.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Ma trận Tiếp cận Ba đỉnh Y tế thấu hiểu sâu sắc từng vai trò.
- Phần 2: Chương trình khảo sát tuân thủ Thông tư 46/2018/TT-BYT miễn phí.
- Phần 3: Bảng phân tích kinh tế chuyển đổi tài chính CapEx sang OpEx.
- Phần 4: Quy trình kết nối thử nghiệm hệ thống PACS Cloud an toàn tuyệt đối.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Am hiểu sâu sắc quy định pháp lý và chuyên môn y tế (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Hiểu đúng các quy định nghiêm ngặt của Bộ Y tế về bảo mật hồ sơ bệnh án điện tử (2.0 điểm).
- Nắm vững các thuật ngữ chuyên ngành y tế số: EMR, HIS, LIS, PACS, chuẩn DICOM (1.5 điểm).

2. Tiêu chí 2: Lập luận kinh tế tài chính y tế thuyết phục (3.5 điểm)
- Công thức so sánh CapEx vs OpEx chi tiết: `Tiết kiệm = Chi phí mua server vật lý + Chi phí điện lạnh + Chi phí nhân sự bảo trì - Tiền thuê Cloud` (2.0 điểm).
- Khả năng mở rộng dung lượng lưu trữ không giới hạn khi số lượng bệnh nhân tăng (1.5 điểm).

3. Tiêu chí 3: Quy trình thử nghiệm lâm sàng thực tế và an toàn (3.0 điểm)
- Quy trình thử nghiệm hệ thống PACS không can thiệp vào quá trình khám chữa bệnh thực tế (1.5 điểm).
- Cam kết bảo mật dữ liệu theo thỏa thuận pháp lý NDA và chuẩn quốc tế chuẩn bảo mật y tế và dữ liệu cá nhân (1.5 điểm).
