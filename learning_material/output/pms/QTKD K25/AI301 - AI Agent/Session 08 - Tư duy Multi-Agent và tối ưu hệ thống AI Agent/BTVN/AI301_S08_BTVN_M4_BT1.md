# Bài tập về nhà: Xây dựng Master Orchestrator phối hợp các Subagents qua bộ nhớ đệm Semantic Cache và cô đọng ngữ cảnh

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S08_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 08 - Tư duy Multi-Agent và tối ưu hệ thống AI Agent
- **Mức độ:** Mức 4: Vận dụng cao chuyên sâu (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Khi vận hành hệ thống Đa AI Agent xử lý đồng thời hàng chục hồ sơ thầu B2B, việc truyền toàn bộ lịch sử trao đổi giữa các Agent sẽ gây bùng nổ độ dài ngữ cảnh (Context Bloat), làm chậm tốc độ phản hồi và tốn kém chi phí token. Cần giải pháp điều phối tối ưu hóa bằng Semantic Cache và Context Pruning.

## 3. Tình huống
Bạn hãy xây dựng Master Orchestrator trên Google Antigravity điều phối 3 Subagents. Thiết lập cơ chế Semantic Cache (tái sử dụng kết quả tra cứu biểu giá và thông tin doanh nghiệp tương tự) và Context Pruning (chỉ chuyển giao các biến trạng thái cốt lõi giữa các bước), sau đó xuất bản Báo cáo Điều phối Đa Agent.

## 4. Dữ liệu / Thông tin đầu vào
Tệp hồ sơ thầu B2B và biểu phí dịch vụ Viettel Solutions.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết kế kiến trúc điều phối Master Orchestrator trên Google Antigravity:** Định nghĩa luồng chuyển giao dữ liệu (Handoff Protocol) giữa Master Orchestrator và 3 Subagents.
- **Nhiệm vụ 2: Cài đặt giải pháp Semantic Cache và cô đọng ngữ cảnh động:** Cấu hình lưu đệm các câu trả lời trùng lặp và lược bỏ các đoạn văn bản thừa khi bàn giao kết quả giữa các Agent.
- **Nhiệm vụ 3: Vận hành thử nghiệm và yêu cầu Orchestrator xuất bản Báo cáo Điều phối:** Chạy hệ thống trên 3 hồ sơ thầu liên tiếp, đo lường mức giảm chi phí token và trích xuất Báo cáo Tối ưu Hiệu năng.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Điều phối Đa Agent & Tối ưu Hiệu năng Truyền tin (`multi_agent_orchestration_audit.md`) do Orchestrator xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Sơ đồ luồng điều phối liên tác (Inter-Agent Workflow): Mô tả quy chuẩn truyền tin giữa Orchestrator và 3 Subagents.
  2. Bảng đo lường hiệu năng: So sánh thời gian phản hồi (Latency) và số lượng Token tiêu thụ trước và sau khi áp dụng Semantic Cache.
  3. Bóc tách nhật ký tương tác (Inter-Agent Trace): Phân tích 01 kịch bản bàn giao dữ liệu thành công từ Research -> Scoring -> Proposal.
  4. Đánh giá độ tin cậy và Khuyến nghị tối ưu hóa hệ thống Multi-Agent khi mở rộng quy mô.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình Master Orchestrator (`master_orchestrator_config.md`).
- **Dung lượng tệp kết quả:** 450 - 650 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế kiến trúc điều phối Multi-Agent khoa học và tối ưu (3.0 điểm)
  - Sơ đồ điều phối phân định rõ ràng trách nhiệm của từng Agent, không chồng chéo vai trò (1.5 điểm).
  - Cấu hình Semantic Cache và Context Pruning có căn cứ kỹ thuật vững chắc (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Điều phối do Orchestrator xuất bản (4.5 điểm)
  - Báo cáo trình bày đầy đủ 4 phần cấu trúc chuẩn, nhật ký Trace minh bạch (2.5 điểm).
  - Bảng đo lường hiệu năng chứng minh rõ rệt mức giảm chi phí token và độ trễ (2.0 điểm).
- Tiêu chí 3: Tính thực tiễn của khuyến nghị mở rộng quy mô (2.5 điểm)
  - Các đề xuất tối ưu hóa hệ thống có tính ứng dụng cao khi triển khai diện rộng tại tập đoàn (1.5 điểm).
  - Định dạng Markdown đẹp mắt, văn phong kỹ thuật chuẩn xác (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
