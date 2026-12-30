# Lesson 3: Đánh giá định lượng hiệu năng Agent, tối ưu chi phí và kiểm soát rủi ro hệ thống.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>4 chỉ số đo lường hiệu quả hoạt động của AI Agent</strong> (Tỷ lệ hoàn thành việc, Độ chính xác khi chọn công cụ, Tỷ lệ bịa đặt thông tin, Chi phí & Thời gian xử lý).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ 3 kỹ thuật tiết kiệm chi phí vận hành và <strong>Quy trình chung 4 bước kiểm soát rủi ro kết hợp bước con người kiểm duyệt (Human-in-the-loop)</strong>.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Áp dụng cơ chế chốt chặn kiểm duyệt của con người để kiểm soát an toàn cho bài toán phê duyệt chiết khấu và giá thầu lớn tại Viettel Solutions.</li>
  </ul>
</div>

---

## 2. Viettel Solutions và Bài Toán Kiểm Soát Rủi Ro Hệ Thống AI Agent

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Trong một đợt thử nghiệm tự động hóa quy trình chào thầu B2B tại Viettel Solutions, một sự cố suýt gây thiệt hại nghiêm trọng đã xảy ra: AI Agent tính giá thầu tự động do gặp lỗi làm tròn số đã đề xuất mức chiết khấu lên đến 35% cho một hợp đồng Trung tâm Dữ liệu trị giá 80 tỷ đồng, thấp hơn cả giá thành hòa vốn của tập đoàn.
  </p>
</div>

Rất may mắn, bản chào thầu chưa bị gửi đi nhờ quy chế kiểm soát nội bộ. Tuy nhiên, sự cố đã gióng lên một hồi chuông cảnh tỉnh sâu sắc: Khi hệ thống AI Agent được trao quyền tự chủ ngày càng cao, rủi ro tài chính và pháp lý sẽ tăng theo cấp số nhân nếu doanh nghiệp không có một **Khung đánh giá định lượng hiệu năng (Agent Evaluation Framework)** chuẩn mực và cơ chế **Con người kiểm soát (Human-in-the-loop - HITL)** nghiêm ngặt.

Ban Lãnh đạo Viettel Solutions đã lập tức chỉ đạo xây dựng bộ chỉ số đo lường hiệu năng định lượng, áp dụng các kỹ thuật tối ưu hóa chi phí token và thiết lập cơ chế Bước chờ con người phê duyệt (Approval Breakpoints) cho mọi quyết định tài chính trọng yếu. Hệ thống AI Agent giờ đây vận hành như một đối tác ăn ý của con người, kết hợp hoàn hảo giữa tốc độ tính toán của máy móc và sự cẩn trọng chiến lược của chuyên gia.

---

## 3. Khung Đánh Giá Định Lượng, Kỹ Thuật Tối Ưu & Cơ Chế Human-in-the-loop

Nếu thiếu khung đánh giá định lượng và cơ chế kiểm soát rủi ro, ban quản trị và đội ngũ kỹ thuật tuyến đầu sẽ hoàn toàn mù mờ về chất lượng thực tế của hệ thống AI Agent. Việc chỉ đánh giá AI Agent bằng cảm tính qua một vài câu hỏi ngẫu nhiên khiến doanh nghiệp không thể phát hiện các lỗi tiềm ẩn trong logic tính toán và tỷ lệ AI trả lời sai sự thật của mô hình.

Hậu quả trực tiếp là ngân sách vận hành API bị thiêu rụi nhanh chóng, rủi ro pháp lý cận kề khi AI Agent đưa ra các cam kết vượt thẩm quyền và doanh nghiệp đối mặt với các tổn thất tài chính khổng lồ khi giá thầu bị tính sai lệch. Do đó, việc thiết lập 4 chỉ số đo lường hiệu năng định lượng, áp dụng 3 kỹ thuật tối ưu chi phí và làm chủ cơ chế Human-in-the-loop là yêu cầu bắt buộc đối với mọi kiến trúc sư giải pháp AI.

### 3.1. Khung 4 chỉ số đo lường hiệu năng định lượng (Agent Evaluation Metrics)

Để đánh giá một AI Agent có sẵn sàng vận hành sản xuất hay không, doanh nghiệp đo lường định lượng qua 4 chỉ số:
1. **Tỷ lệ Hoàn thành Nhiệm vụ (Task Completion Rate - TCR):** Tỷ lệ phần trăm các phiên tác vụ mà Agent hoàn thành trọn vẹn mục tiêu mà không bị treo hoặc đứt gãy luồng xử lý:
   $$	ext{TCR} = rac{	ext{Số nhiệm vụ hoàn tất thành công}}{	ext{Tổng số nhiệm vụ tiếp nhận}} 	imes 100\%$$
   *(Tiêu chuẩn doanh nghiệp: TCR phải đạt tối thiểu 92%).*
2. **Độ Chính xác Lựa chọn Công cụ (Tool Selection Accuracy - TSA):** Tỷ lệ Agent kích hoạt đúng công cụ cần thiết cho từng tình huống và truyền đúng định dạng tham số.
3. **Tỷ lệ AI Bịa đặt Thông tin (Hallucination Rate - HR):** Tần suất Agent tự ý bịa đặt thông tin hoặc trích dẫn các điều khoản chính sách không có thật trong tài liệu tham chiếu.
4. **Hiệu Suất Chi Phí và Độ Trễ (Cost & Latency Efficiency):** Chi phí token trung bình tiêu hao cho mỗi nhiệm vụ thành công và thời gian phản hồi trung bình của AI Agent.

### 3.2. Ba kỹ thuật tối ưu hóa chi phí và hiệu năng vận hành AI Agent

Để vận hành hệ thống AI Agent ổn định với chi phí hợp lý trên quy mô lớn, doanh nghiệp áp dụng 3 kỹ thuật tối ưu cốt lõi:

| Kỹ Thuật Tối Ưu | Nguyên Lý Hoạt Động | Hiệu Quả Mang Lại Cho Doanh Nghiệp |
| :--- | :--- | :--- |
| **1. Lưu sẵn câu trả lời cho câu hỏi tương tự (Semantic Caching)** | Lưu trữ kết quả của các yêu cầu phổ biến đã xử lý trước đó; khi gặp câu hỏi có ý nghĩa tương đương, hệ thống trả lời ngay từ bộ nhớ lưu sẵn mà không cần chạy lại mô hình từ đầu | Tiết kiệm 40% – 60% chi phí vận hành và rút ngắn thời gian phản hồi xuống dưới 1 giây |
| **2. Tóm lược và lọc bớt thông tin thừa (Context Pruning)** | Chỉ trích xuất và đưa vào bộ nhớ xử lý những cột dữ liệu, đoạn thông tin thực sự liên quan đến yêu cầu hiện tại thay vì nạp toàn bộ bảng tính lớn | Giữ bộ nhớ thông tin luôn gọn nhẹ, tăng độ chính xác và ngăn chặn tình trạng quá tải thông tin |
| **3. Cải tiến từ Nhật ký lỗi thực tế (Failure Logs Analysis)** | Ghi nhận lại toàn bộ các tình huống AI Agent xử lý chưa đạt hoặc bị vướng mắc để phân tích nguyên nhân và bổ sung quy tắc hướng dẫn vào `instructions.md` | Giúp hệ thống ngày càng hoàn thiện, giảm thiểu tỷ lệ sai sót lặp lại trong quá trình vận hành |

### 3.3. Cơ chế Con người Kiểm duyệt (Human-in-the-loop - HITL) & Quy trình chung 4 bước kiểm soát rủi ro

Cơ chế **Con người Kiểm duyệt (Human-in-the-loop - HITL)** phân chia quyền hạn của AI Agent thành 3 mức độ an toàn (3 vùng màu):
- **Vùng Xanh (AI làm tự động 100%):** Các việc chỉ đọc và phân tích dữ liệu như tra cứu tài liệu, làm sạch bảng tính, tính chỉ số KPI và viết bản nháp báo cáo.
- **Vùng Vàng (AI thực hiện và gửi thông báo giám sát):** Các việc cập nhật ghi chú nội bộ hoặc gửi thông báo nhắc việc cho đồng nghiệp; hệ thống lưu lại nhật ký để quản lý kiểm tra khi cần.
- **Vùng Đỏ (Bắt buộc chờ con người phê duyệt):** Các quyết định quan trọng có ảnh hưởng tới tài chính và pháp lý như gửi báo giá chính thức cho khách hàng, duyệt mức giảm giá chiết khấu lớn hoặc ký hợp đồng.

Khi áp dụng vào thực tế doanh nghiệp, cơ chế này vận hành theo **Quy trình chung 4 bước kiểm soát rủi ro (HITL Workflow)**:
1. **Bước 1 - AI Agent tính toán và kiểm tra quy định:** AI Agent tiếp nhận yêu cầu, tự động tính toán các chỉ số tài chính (như biên lợi nhuận sau giảm giá) và đối chiếu với quy định của công ty.
2. **Bước 2 - Phân loại mức độ rủi ro theo thẩm quyền:** Hệ thống tự động kiểm tra xem yêu cầu đang ở Vùng Xanh, Vàng hay Đỏ (ví dụ: giảm giá dưới 5% hay trên 10%).
3. **Bước 3 - Tạm dừng và trình Phiếu xin ý kiến phê duyệt:** Nếu rơi vào Vùng Đỏ, AI Agent lập tức tạm dừng việc gửi tin, lập bảng tóm tắt đầy đủ số liệu và lý do để trình lên người quản lý có thẩm quyền.
4. **Bước 4 - Thực hiện theo quyết định của người quản lý:** Chỉ khi người quản lý nhấn nút **Phê duyệt**, AI Agent mới tiếp tục hoàn tất giao dịch; nếu bị **Từ chối**, AI Agent sẽ điều chỉnh lại phương án theo chỉ đạo.

### 3.4. Phân tích so sánh: AI tự động hoàn toàn vs Cơ chế Human-in-the-loop

| Khía Cạnh So Sánh | AI Tự Động Hoàn Toàn (Full Autonomy) | Cơ Chế Human-in-the-loop (HITL) |
| :--- | :--- | :--- |
| **Mức độ an toàn pháp lý** | Cực kỳ nguy hiểm, doanh nghiệp chịu mọi rủi ro | An toàn tuyệt đối, con người là người chịu trách nhiệm |
| **Độ tin cậy của khách hàng** | Dễ mất lòng tin khi AI cam kết sai sự thật | Rất cao, mọi phản hồi đều được chuyên gia chuẩn hóa |
| **Tốc độ thực thi nghiệp vụ** | Tức thì trong vài giây | Thêm thời gian chờ chuyên viên con người kiểm duyệt |
| **Khả năng học hỏi hoàn thiện** | Kém, AI không biết mình sai ở đâu | Rất nhanh, nhận phản hồi trực tiếp từ chuyên viên |
| **Phạm vi áp dụng phù hợp** | Tác vụ đọc, tóm tắt thông tin nội bộ đơn giản | Tất cả các tác vụ tài chính, bán hàng, pháp lý trọng yếu |

---

## 4. Thiết lập điểm dừng phê duyệt giá thầu B2B tại Viettel Solutions

### 4.1. Bài toán kinh doanh thực tế
Trong các gói thầu viễn thông và công nghệ thông tin trị giá hàng chục tỷ đồng, việc áp dụng mức giảm giá chiết khấu cần được kiểm soát nghiêm ngặt. Nếu để AI Agent tự động quyết định giảm giá mà không có sự kiểm soát của con người, doanh nghiệp đối mặt với rủi ro xói mòn biên lợi nhuận hoặc vi phạm quy chế tài chính tập đoàn. Do đó, cơ chế Con người Kiểm soát (Human-in-the-loop - HITL) đóng vai trò là chốt chặn an toàn bắt buộc.

### 4.2. Quy trình kiểm soát giá thầu 4 cấp độ với chốt chặn HITL
1. **Mức 1 (Chiết khấu <= 5%):** Agent tự động tính toán và phê duyệt trong thẩm quyền được giao.
2. **Mức 2 (Chiết khấu 5.1% - 10%):** Kích hoạt điểm dừng HITL cấp 1: Chuyển thông báo cho Trưởng phòng Kinh doanh bấm duyệt trên hệ thống.
3. **Mức 3 (Chiết khấu > 10%):** Kích hoạt điểm dừng HITL cấp 2: Bắt buộc Giám đốc Khối Khách hàng Doanh nghiệp phê duyệt bằng chữ ký số.
4. **Mức 4 (Vượt ngưỡng 15%):** Hàng rào an toàn (Guardrails) tự động từ chối đề xuất giá và yêu cầu cơ cấu lại giải pháp kỹ thuật.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- 100% các quyết định chiết khấu lớn đều được kiểm soát minh bạch qua chữ ký số của cấp lãnh đạo.
- Thời gian luân chuyển hồ sơ phê duyệt giảm từ 3 ngày xuống còn 15 phút, đồng thời bảo vệ an toàn biên lợi nhuận mục tiêu của tập đoàn.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi vận hành và tối ưu hóa hệ thống AI Agent doanh nghiệp, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không bao giờ trao toàn quyền tự trị hoàn toàn cho AI Agent trong các quyết định chiết khấu tài chính và cam kết pháp lý; không đánh giá hiệu năng AI Agent bằng cảm tính mà phải dựa trên bộ câu hỏi và đáp án mẫu chuẩn (Benchmark Evals); không bỏ qua việc theo dõi chi phí token theo thời gian thực.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Thiết lập phân vùng 3 màu (Xanh, Vàng, Đỏ) với các Bước chờ con người phê duyệt (Approval Breakpoints) rõ ràng; tận dụng nhật ký thất bại (Failure Logs) để liên tục tối ưu hóa chỉ dẫn; áp dụng cơ chế Semantic Caching để cắt giảm chi phí vận hành từ 40% đến 60%.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Khung 4 Chỉ Số Định Lượng</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đo lường định lượng qua TCR, TSA, Hallucination Rate và Cost Efficiency để đảm bảo AI Agent sẵn sàng sản xuất.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Kỹ Thuật Tối Ưu Chi Phí</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Ứng dụng Semantic Caching, tóm lược và lọc bớt thông tin thừa và định tuyến mô hình thông minh giúp giảm hơn 50% chi phí.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Phân Vùng Kiểm Soát HITL</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Phân định ranh giới Vùng Xanh (Tự do), Vùng Vàng (Giám sát) và Vùng Đỏ (Điểm dừng phê duyệt bắt buộc).</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Kỷ Luật Tài Chính Viettel</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Loại bỏ hoàn toàn rủi ro chào thầu dưới giá thành, kết hợp hoàn hảo giữa tốc độ của AI và sự cẩn trọng của con người.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
2. ISO/IEC 42001 (2023). *Information technology — Artificial intelligence — Management system*. International Organization for Standardization.
3. Google Cloud. (2024). *Enterprise Architecture Guide for Autonomous Agents and Agentic Workflows*. Google Tech Publishing.
4. Viettel Solutions. (2024). *Enterprise Digital Transformation & Multi-Agent Tender Operations Report*.
