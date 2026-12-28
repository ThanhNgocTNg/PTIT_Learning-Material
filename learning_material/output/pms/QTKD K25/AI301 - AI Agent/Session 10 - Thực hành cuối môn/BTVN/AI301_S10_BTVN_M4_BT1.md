# Bài tập về nhà: Thiết lập Kế hoạch Ứng phó Rủi ro Kỹ thuật (Backup Plan) cho buổi bảo vệ đồ án Capstone

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S10_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 10 - Thực hành cuối môn
- **Mức độ:** Mức 4: Vận dụng cao chuyên sâu (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Trong các buổi bảo vệ trực tiếp, các sự cố kỹ thuật bất ngờ (mất kết nối mạng Internet, dịch vụ LLM bị nghẽn mạng quá tải, hoặc lỗi crash ứng dụng đột ngột) hoàn toàn có thể xảy ra. Nhóm sinh viên chuyên nghiệp bắt buộc phải có Kế hoạch Vận hành Dự phòng (Backup Plan) vững chắc.

## 3. Tình huống
Bạn hãy xây dựng Kế hoạch Ứng phó Rủi ro Kỹ thuật toàn diện cho buổi bảo vệ đồ án. Yêu cầu AI Agent rà soát toàn bộ các điểm nghẽn tiềm ẩn và tự động xuất bản Bản Kế hoạch Phòng ngừa Sự cố Kỹ thuật & Phương án Dự phòng.

## 4. Dữ liệu / Thông tin đầu vào
Quy trình tổ chức phòng thi và danh mục các điểm rủi ro kỹ thuật trong môi trường Live Demo.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Nhận diện 04 kịch bản sự cố kỹ thuật nghiêm trọng có thể xảy ra trong phòng thi:** Sự cố mất mạng Internet; Sự cố API LLM hết hạn mức hoặc bị nghẽn mạng; Sự cố lỗi dữ liệu đầu vào; Sự cố hỏng thiết bị hiển thị.
- **Nhiệm vụ 2: Thiết lập quy trình chuyển mạch dự phòng tức thì cho từng kịch bản:** Chuẩn bị mạng 4G/5G cá nhân dự phòng, chuẩn bị video quay màn hình phiên chạy chuẩn và bản in kết quả.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Bản Kế hoạch Ứng phó Rủi ro Hoàn chỉnh:** Trích xuất bản kế hoạch chi tiết với quy trình chuyển mạch trong vòng dưới 30 giây.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Kế hoạch Phòng ngừa Sự cố Kỹ thuật & Phương án Dự phòng (`technical_contingency_plan.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Ma trận nhận diện rủi ro kỹ thuật: Phân tích 04 sự cố tiềm ẩn và mức độ ảnh hưởng đến buổi bảo vệ.
  2. Quy trình chuyển mạch dự phòng chi tiết cho từng sự cố (Hành động cụ thể của từng thành viên trong vòng 30 giây).
  3. Danh mục tài liệu và phương tiện dự phòng bắt buộc (USB chứa video demo, bản in kết quả nghiệp vụ, bộ phát 4G).
  4. Lời thoại xử lý tình huống chuyên nghiệp trước Hội đồng khi phát sinh sự cố bất khả kháng.
- **Tệp cấu hình đính kèm:** 01 Tệp danh mục kiểm tra phương tiện dự phòng (`backup_readiness_checklist.md`).
- **Dung lượng tệp kết quả:** 450 - 650 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Nhận diện rủi ro toàn diện và phương án chuyển mạch khả thi (3.0 điểm)
  - Bao quát đầy đủ các sự cố thực tế thường gặp trong các buổi bảo vệ trực tiếp (1.5 điểm).
  - Quy trình chuyển mạch trong vòng 30 giây rõ ràng, không làm gián đoạn buổi bảo vệ (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Kế hoạch do AI Agent xuất bản (4.5 điểm)
  - Tài liệu có đủ 4 khối cấu trúc chuẩn, tính ứng dụng thực tiễn cực cao (2.5 điểm).
  - Lời thoại xử lý tình huống khéo léo, thể hiện tác phong kỹ sư chuyên nghiệp (2.0 điểm).
- Tiêu chí 3: Danh mục phương tiện dự phòng đầy đủ và chuẩn bị chu đáo (2.5 điểm)
  - Bảo đảm nhóm sinh viên luôn có phương án B hoàn hảo trong mọi tình huống (1.5 điểm).
  - Định dạng Markdown sạch đẹp, chuẩn mực (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
