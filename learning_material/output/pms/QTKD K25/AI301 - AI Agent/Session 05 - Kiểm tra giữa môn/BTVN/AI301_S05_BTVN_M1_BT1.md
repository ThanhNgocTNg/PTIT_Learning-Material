# Bài tập về nhà: Rà soát và hoàn thiện Bản thiết kế Blueprint cho hệ thống AI Agent tích hợp

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S05_BTVN_M1_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 05 - Kiểm tra giữa môn
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
FPT SmartRetail đang chuẩn bị triển khai diện rộng hệ thống AI Agent tích hợp hỗ trợ cả hai mảng Bán hàng (Sales) và Nghiên cứu Thị trường (BizDev).

## 3. Tình huống
Sau bài thi thực hành giữa kỳ, bạn được giao rà soát lại toàn bộ bản thiết kế Agent Blueprint của hệ thống nhằm khắc phục các điểm thiếu sót về Input Schema và bổ sung các Hàng rào an toàn (Guardrails) bảo vệ dữ liệu doanh nghiệp.

## 4. Dữ liệu / Thông tin đầu vào
Bản thảo Blueprint hiện tại còn thiếu: Quy định về kiểu dữ liệu của mã số thuế, giới hạn quyền hạn chiết khấu tối đa của nhân viên bán hàng, và kịch bản xử lý khi cơ sở dữ liệu đối thủ bị lỗi.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Hoàn thiện chuẩn khung GIWO:** Bổ sung chi tiết các thành tố Goal, Input, Workflow, Output đạt tiêu chuẩn kỹ thuật.
- **Nhiệm vụ 2: Thiết lập danh mục 3 Guardrails cốt tử:** Quy định rõ các hành vi bị nghiêm cấm đối với AI Agent khi tiếp xúc với khách hàng.
- **Nhiệm vụ 3: Viết tài liệu hướng dẫn nghiệm thu Blueprint:** Xây dựng bảng tiêu chí kiểm tra (Checklist) để ban quản lý dự án đánh giá trước khi đưa vào triển khai.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Tài liệu Blueprint Hoàn thiện Markdown (.md).
- Dung lượng: 450 - 600 từ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Khung GIWO được hoàn thiện chi tiết và chuẩn mực (3.5 điểm).
 - Mục tiêu định lượng SMART, Input Contract chặt chẽ (2.0 điểm).
 - Luồng Workflow phân nhánh logic, không còn điểm hổng (1.5 điểm).
- Tiêu chí 2: Thiết lập 3 Guardrails bảo vệ an toàn doanh nghiệp (3.5 điểm).
 - Kiểm soát nghiêm ngặt thẩm quyền chiết khấu và phát ngôn (2.0 điểm).
 - Cơ chế phòng chống rò rỉ dữ liệu khách hàng vững chắc (1.5 điểm).
- Tiêu chí 3: Bộ Checklist nghiệm thu chuyên nghiệp (3.0 điểm).
 - Tiêu chí định lượng rõ ràng, dễ dàng áp dụng trong thực tế (1.5 điểm).
 - Tính bao quát cao, bao phủ cả kỹ thuật và an toàn thông tin (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
