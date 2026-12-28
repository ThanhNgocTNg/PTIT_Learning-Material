# Bài tập về nhà: Xây dựng Subagent 'Proposal Drafting Agent' tích hợp Điểm dừng Phê duyệt (Approval Breakpoint) tại Viettel Solutions

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S08_BTVN_M3_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 08 - Tư duy Multi-Agent và tối ưu hệ thống AI Agent
- **Mức độ:** Mức 3: Vận dụng cao (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Trong kinh doanh giải pháp B2B, việc cam kết mức giá chiết khấu hoặc thỏa thuận mức dịch vụ (SLA) sai quy định có thể gây thiệt hại tài chính nặng nề. Do đó, Viettel Solutions yêu cầu AI Agent khi soạn thảo bản chào thầu bắt buộc phải có Điểm dừng Phê duyệt của con người (Human-in-the-loop) nếu mức chiết khấu vượt quá 10%.

## 3. Tình huống
Bạn hãy xây dựng Subagent `Proposal Drafting Agent` trên Google Antigravity. Agent tiếp nhận hồ sơ đã thẩm định, tra cứu biểu giá dịch vụ, soạn thảo giải pháp kỹ thuật Viettel Cloud và bảng dự toán chi phí. Nếu có yêu cầu chiết khấu > 10%, Agent kích hoạt Approval Breakpoint chờ Giám đốc Kinh doanh phê duyệt trước khi xuất bản bản chào chính thức.

## 4. Dữ liệu / Thông tin đầu vào
Tệp hồ sơ thầu và biểu phí dịch vụ hạ tầng `datasets/service_catalog_pricing.csv`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập cấu hình Proposal Drafting Agent kết nối biểu phí dịch vụ:** Cung cấp danh mục gói cước Viettel Cloud, dịch vụ An toàn thông tin và chính sách chiết khấu chuẩn.
- **Nhiệm vụ 2: Cài đặt Điểm dừng Phê duyệt (Approval Breakpoint) trong luồng thực thi:** Cấu hình điều kiện can thiệp: Khi mức chiết khấu > 10%, Agent tạm dừng xuất bản và hiển thị thông báo chờ phê duyệt.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Bản Chào Giải pháp Hoàn Chỉnh sau phê duyệt:** Thực hiện phê duyệt mẫu và trích xuất Bản Chào Giải pháp Viettel Cloud cá nhân hóa chuyên nghiệp.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Bản Đề xuất Giải pháp Điện toán Đám mây Viettel Cloud Cá nhân hóa (`viettel_cloud_tailored_proposal.md`) do Proposal Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt giải pháp kỹ thuật: Khái quát kiến trúc hạ tầng Cloud đề xuất đáp ứng yêu cầu của khách hàng.
  2. Bảng dự toán chi phí dịch vụ minh bạch (Chi phí máy chủ ảo, lưu trữ đám mây, an toàn thông tin và mức chiết khấu đã qua phê duyệt).
  3. Cam kết mức độ sẵn sàng dịch vụ (SLA 99.99%) và phương án hỗ trợ kỹ thuật 24/7/365.
  4. Biên bản xác nhận phê duyệt của con người (Human Approval Log): Ghi rõ thời gian phê duyệt và chữ ký số thẩm quyền.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình kịch bản phê duyệt HITL (`hitl_approval_breakpoint_config.md`).
- **Dung lượng tệp kết quả:** 450 - 650 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Cấu hình Proposal Agent và cơ chế Điểm dừng Phê duyệt an toàn (3.0 điểm)
  - Thiết lập điều kiện ngắt luồng khi chiết khấu > 10% chuẩn xác và không có kẽ hở (1.5 điểm).
  - Ánh xạ đúng gói cước từ tệp `service_catalog_pricing.csv` vào giải pháp đề xuất (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Bản Chào Giải pháp do Proposal Agent xuất bản (4.5 điểm)
  - Bản chào giải pháp đáp ứng hoàn hảo 4 phần cấu trúc, ngôn phong thương mại chuẩn mực (2.5 điểm).
  - Bảng dự toán chi phí chính xác từng hạng mục, có biên bản xác nhận phê duyệt HITL (2.0 điểm).
- Tiêu chí 3: Tính thực tiễn của phương án cam kết SLA (2.5 điểm)
  - Điều khoản cam kết SLA và kế hoạch hỗ trợ kỹ thuật sát thực tế vận hành hạ tầng đám mây (1.5 điểm).
  - Định dạng Markdown đẹp mắt, cấu trúc bảng giá rõ ràng (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
