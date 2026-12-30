# Lesson 3: Kiến trúc AI Agent thực chiến, Kỹ năng nghiệp vụ và Đánh giá các Nền tảng phát triển.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>4 thành phần cốt lõi trong cấu trúc của một AI Agent</strong> (Bộ não xử lý LLM, Bộ nhớ thông tin, Kỹ năng nghiệp vụ và Môi trường chạy công cụ) cùng 4 nguyên tắc an toàn khi vận hành.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ lợi ích của việc đóng gói Kỹ năng nghiệp vụ (Agent Skills) và nắm vững <strong>Quy trình chung 4 bước vận hành AI Agent</strong> trên nền tảng Google Antigravity.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Ứng dụng quy trình và câu lệnh chuẩn để thiết lập AI Agent tư vấn bán hàng chính xác, tiết kiệm chi phí vận hành cho doanh nghiệp.</li>
  </ul>
</div>

---

## 2. FPT Telecom và Kiến Trúc AI Agent Trong Doanh Nghiệp Toàn Diện

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tại FPT Telecom, khi bắt đầu triển khai AI hỗ trợ bộ phận kinh doanh và chăm sóc khách hàng, đội ngũ kỹ thuật từng gặp một sai lầm phổ biến: <strong>Dồn toàn bộ tài liệu nghiệp vụ, bảng giá cước dịch vụ và quy tắc bán hàng vào một câu lệnh Prompt duy nhất dài hơn 6.000 từ</strong> (Monolithic Prompting). 
  </p>
</div>

Hệ quả thực tế tại doanh nghiệp:
1. **Chi phí tiêu hao API tăng vọt:** Mỗi câu hỏi đơn giản của khách hàng đều buộc mô hình phải đọc lại toàn bộ 6.000 từ. Với hơn 2.000 lượt yêu cầu mỗi ngày, chi phí tiêu tốn hơn 1.200.000 VNĐ tiền gọi API mô hình ngôn ngữ lớn (LLM) mỗi ngày mà không mang lại thêm giá trị.
2. **Hiện tượng quá tải bộ nhớ thông tin (Context Overflow):** Do prompt quá dài, mô hình bắt đầu "nhớ trước quên sau", bị bịa đặt thông tin, tự ý báo sai giá cước gói Internet Leased Line và cam kết mức chiết khấu vượt quá thẩm quyền cho phép.
3. **Hệ thống cực kỳ dễ gãy (Prompt Fragility):** Khi phòng kinh doanh cập nhật chính sách khuyến mại mới, kỹ sư sửa vài dòng trong Prompt thì các quy tắc tính thuế và xác thực mã số thuế ở đoạn dưới bị chệch hướng hoàn toàn.

Khủng hoảng vận hành trên buộc FPT Telecom phải từ bỏ tư duy nhồi nhét vào Prompt để chuyển sang **Kiến trúc AI Agent chia theo mô-đun (Modular Agent Architecture)** và **Xây dựng Kỹ năng Nghiệp vụ (Agent Skills)** độc lập trên nền tảng Google Antigravity.

---

## 3. Kiến Trúc AI Agent Thực Chiến, Kỹ Năng Nghiệp Vụ Và Nền Tảng Phát Triển

Nếu thiếu kiến trúc module hóa và phương pháp quản trị kỹ năng độc lập, nhân viên vận hành và chuyên viên kỹ thuật tuyến đầu phải đối mặt với áp lực duy trì các tệp câu lệnh khổng lồ chắp vá. Sự lúng túng khi gỡ lỗi và sự bất an trước các phản hồi thiếu nhất quán của mô hình khiến việc ứng dụng AI vào thực tế bị đình trệ.

Hậu quả lên doanh số và rủi ro kinh doanh là chi phí vận hành hạ tầng API leo thang chóng mặt, dữ liệu giá cước bị sai lệch gây khiếu nại khách hàng, và doanh nghiệp đối mặt với rủi ro bảo mật nghiêm trọng khi dữ liệu nội bộ bị phơi bày trong prompt gộp chung quá dài. Do đó, việc nắm vững 4 thành phần kỹ thuật cốt lõi, 4 quy tắc vận hành sống còn và làm chủ nền tảng phát triển AI Agent Google Antigravity là yêu cầu bắt buộc đối với chuyên viên chuyển đổi số.

### 3.1. Bốn thành phần cốt lõi của một AI Agent trong doanh nghiệp

Một AI Agent vận hành thực tế trong doanh nghiệp được cấu thành từ 4 thành phần phối hợp chặt chẽ với nhau:

| Thành Phần Cốt Lõi | Nguyên Lý Hoạt Động | Vai Trò Trong Quy Trình Nghiệp Vụ |
| :--- | :--- | :--- |
| **1. Bộ não điều phối (LLM Core)** | Tiếp nhận yêu cầu bằng ngôn ngữ tự nhiên, phân tích ý định của người dùng, lập kế hoạch các bước xử lý và quyết định chọn kỹ năng hoặc công cụ phù hợp | Đóng vai trò trung tâm suy luận và điều phối toàn bộ luồng công việc |
| **2. Bộ nhớ thông tin (Memory)** | Lưu giữ thông tin trao đổi trong phiên làm việc hiện tại (Bộ nhớ ngắn hạn) và tra cứu lịch sử giao dịch, hồ sơ khách hàng qua các kỳ trước (Bộ nhớ dài hạn) | Đảm bảo tính xuyên suốt, cá nhân hóa và không bỏ sót thông tin khách hàng |
| **3. Kỹ năng nghiệp vụ (Agent Skills)** | Đóng gói các quy trình làm việc chuẩn (SOP), bảng dữ liệu tra cứu và công thức tính toán thành từng mô-đun chuyên môn độc lập | Giúp AI Agent xử lý chuẩn xác từng nghiệp vụ chuyên sâu mà không bị quá tải thông tin |
| **4. Môi trường thực thi (Execution Runtime)** | Cung cấp không gian làm việc an toàn để AI Agent mở tệp dữ liệu, chạy công cụ tính toán số học, kết nối cơ sở dữ liệu và xuất báo cáo | Biến kế hoạch suy luận của AI Agent thành kết quả công việc thực tế, chính xác 100% |

### 3.2. Bốn quy tắc vận hành sống còn khi ứng dụng AI Agent trong doanh nghiệp

Khi đưa AI Agent vào quy trình vận hành trực tiếp có tác động đến doanh thu và khách hàng, doanh nghiệp bắt buộc phải tuân thủ 4 nguyên tắc bảo vệ sau:

1. **Quy tắc 1: Nghiêm cấm để AI tự tính nhẩm các con số tài chính:** Mô hình ngôn ngữ lớn là bộ máy sinh từ ngữ xác suất, không phải máy tính số học. Mọi phép tính số học (tính tổng tiền cước, tính chiết khấu, tính điểm BANT) bắt buộc phải giao cho **Mã lệnh thực thi (Scripts)** viết bằng Python thực hiện.
2. **Quy tắc 2: Thiết lập Điểm dừng kiểm soát của con người (Human-in-the-Loop - HITL):** Không bao giờ trao toàn quyền tự động cho Agent thực hiện các hành động có rủi ro cao hoặc không thể đảo ngược (gửi báo giá chính thức, ký duyệt hợp đồng, xóa dữ liệu). Agent chuẩn bị đầy đủ dữ liệu và trình con người phê duyệt trước khi gửi đi.
3. **Quy tắc 3: Phòng chống chèn câu lệnh giả mạo (Prompt Injection Defense):** Tách biệt rõ ràng giữa **Chỉ dẫn hệ thống (System Prompt)** và **Dữ liệu đầu vào của người dùng (User Data)**. Sử dụng hàng rào bảo vệ (Guardrails) để phát hiện và chặn đứng các câu hỏi cố tình bẻ khóa AI Agent.
4. **Quy tắc 4: Lưu vết toàn bộ Nhật ký Suy luận và Hành động (Execution Trace Logs):** Mọi quyết định của Agent đều phải được lưu trữ dưới dạng nhật ký ghi vết có cấu trúc, giúp đối soát minh bạch khi có sự cố và phục vụ công tác thanh tra chất lượng.

### 3.3. Xây dựng kỹ năng nghiệp vụ (Agent Skills) - Tại sao cần Skill thay vì dồn vào Prompt?

Bảng so sánh chi phí và hiệu năng thực tế tại doanh nghiệp:

| Tiêu Chí Đánh Giá | Dồn Hết Vào Prompt (Monolithic Prompt) | Phân Tách Theo Kỹ Năng (Agent Skills) |
| :--- | :--- | :--- |
| **Dung lượng Prompt mỗi lượt gọi** | Rất lớn (5.000 - 10.000 tokens) | Rất nhỏ và gọn (200 - 400 tokens) |
| **Chi phí gọi API thực tế** | Đắt gấp 10 - 20 lần (tiêu hao ngân sách nhanh) | Tiết kiệm 80% - 90% chi phí token hàng tháng |
| **Hiện tượng bịa đặt thông tin (Hallucination)** | Rất cao, dễ lẫn lộn giữa các quy định nghiệp vụ | Rất thấp, Agent chỉ tập trung vào một kỹ năng tại một thời điểm |
| **Xử lý số liệu và tính toán** | Hay bị tính nhẩm sai do dựa vào LLM | Chính xác 100% nhờ script Python riêng của Skill |
| **Khả năng bảo trì và nâng cấp** | Rất khó; sửa một dòng có nguy cơ làm hỏng toàn bộ | Cực kỳ dễ; đổi chính sách giá chỉ sửa 1 file CSV trong Skill |
| **Tính tái sử dụng trong tổ chức** | Bằng 0; prompt nào gắn chết với chatbot đó | Rất cao; 1 Skill có thể cắm cho nhiều Agent khác nhau dùng chung |

Trên môi trường Google Antigravity, một Kỹ năng nghiệp vụ được đóng gói chuẩn mực gồm:
- `SKILL.md`: Bản đặc tả định danh YAML Frontmatter và điều kiện kích hoạt.
- `instructions/`: Thư mục quy trình thao tác chuẩn (SOP).
- `references/`: Thư mục dữ liệu tra cứu tĩnh (.csv, .md) ở chế độ chỉ đọc.
- `scripts/`: Thư mục mã lệnh Python thực thi tính toán logic nghiệp vụ chính xác tuyệt đối.

### 3.4. Đánh giá thực chiến 4 nền tảng xây dựng AI Agent phổ biến hiện nay

| Tiêu Chí Thực Chiến | Google Antigravity | OpenAI Codex / Copilot | Claude Code | Cline |
| :--- | :--- | :--- | :--- | :--- |
| **Bản chất công cụ** | Môi trường phát triển Agentic Workflow hoàn chỉnh | Trợ lý hỗ trợ gõ code thời gian thực trong IDE | AI Agent hỗ trợ kỹ thuật phần mềm qua CLI Terminal | Tiện ích mở rộng mã nguồn mở tự do kết nối API |
| **Mức độ tự chủ (Autonomy)** | Rất cao (Tự lập kế hoạch, gọi Skill, kích hoạt Subagents) | Thấp (Chỉ gợi ý dòng lệnh theo ngữ cảnh con trỏ) | Rất cao (Tự đọc toàn bộ dự án, sửa code và chạy test) | Tự chạy lệnh Terminal và chỉnh sửa tệp tin (Cao) |
| **Quản lý Kỹ năng (Skills)** | Hỗ trợ chuẩn mực kiến trúc Agent Skills module hóa | Không hỗ trợ kiến trúc Agent Skills | Quản lý qua ngữ cảnh dự án và tệp hướng dẫn CLAUDE.md | Quản lý qua tập lệnh tùy chỉnh và tệp cấu hình |
| **Chi phí vận hành** | Theo hạn mức Google Cloud / Workspace doanh nghiệp | Thuê bao cố định ($10 - $19 USD/tháng) | Theo lượng token API ($5 - $20 USD/ngày thực tế) | Miễn phí phần mềm (chỉ trả tiền token API tự chọn) |
| **Đối tượng & Tác vụ phù hợp** | Chuyên viên nghiệp vụ, AI Engineer xây Agent doanh nghiệp | Lập trình viên tăng tốc độ gõ code hàng ngày | Kỹ sư phần mềm sửa lỗi và tái cấu trúc hệ thống lớn | Cá nhân và nhóm nhỏ muốn thử nghiệm tự do đa mô hình |

### 3.5. Quy trình chung vận hành AI Agent trên Google Antigravity & Chu trình ReAct

Google Antigravity là môi trường làm việc trực quan giúp người dùng dễ dàng thiết lập và giao việc cho AI Agent thông qua 3 khu vực hiển thị chính:
1. **Khu vực Quản lý Thư mục Dự án (Explorer & Workspace):** Nơi lưu trữ các bảng dữ liệu (`datasets/`), các gói kỹ năng nghiệp vụ (`.agents/skills/`) và tệp quy tắc chung (`.agents/AGENTS.md`).
2. **Khu vực Soạn thảo và Xem kết quả (Editor & Artifacts):** Nơi hiển thị trực tiếp các báo cáo phân tích, bảng dữ liệu CSV và tài liệu do AI Agent tạo ra.
3. **Khu vực Trò chuyện và Theo dõi tiến trình (Agent Chat & Trace):** Cửa sổ nơi bạn nhập câu lệnh yêu cầu và quan sát từng bước AI Agent suy nghĩ, mở tệp và chạy công cụ.

Khi nhận yêu cầu, AI Agent xử lý công việc theo **Quy trình chung 4 bước ReAct (Suy nghĩ và Hành động)**:
- **Bước 1 - Phân tích và Lập kế hoạch (Thinking):** AI Agent đọc yêu cầu của người dùng, xác định mục tiêu và chọn kỹ năng nghiệp vụ phù hợp.
- **Bước 2 - Gọi công cụ thực hiện (Action):** AI Agent tự động mở tệp dữ liệu (`read_file`) hoặc chạy công cụ tính toán để lấy số liệu chính xác.
- **Bước 3 - Kiểm tra kết quả trả về (Observation):** AI Agent đọc kết quả từ công cụ và kiểm tra xem các con số đã hợp lý và đầy đủ chưa.
- **Bước 4 - Xuất báo cáo hoàn chỉnh (Final Response):** AI Agent tổng hợp kết quả thành bảng biểu hoặc báo cáo rõ ràng để trình người dùng phê duyệt.

---

## 4. Tối ưu vận hành AI Agent tại FPT Telecom

### 4.1. Bài toán kinh doanh thực tế
Khi triển khai AI Agent tư vấn viễn thông trên quy mô toàn quốc, FPT Telecom từng gặp sự cố chi phí token tăng gấp 8 lần do dồn toàn bộ bảng giá và kịch bản vào một prompt duy nhất. Hơn nữa, mô hình thường xuyên tính nhẩm sai số tiền thanh toán khi khách hàng hỏi nhiều gói cước cùng lúc.

### 4.2. Quy trình giải quyết nghiệp vụ trên Google Antigravity
1. **Bước 1 - Tổ chức Không gian làm việc:** Đóng gói tri thức thành các tệp bảng giá tham chiếu độc lập trong thư mục `references/` và tích hợp các công cụ tính toán tự động trong `scripts/`.
2. **Bước 2 - Thiết lập Quy tắc Nghiệp vụ:** Quy định rõ ràng trong `instructions.md` các điều kiện bắt buộc: Nghiêm cấm Agent tự tính nhẩm; bắt buộc gọi công cụ tính toán độc lập để lấy con số chính xác.
3. **Bước 3 - Điều phối bằng Prompting Chuẩn mực:** Chuyên viên kinh doanh chỉ cần ra lệnh bằng ngôn ngữ tự nhiên, Agent sẽ tự động nạp công cụ và trả về kết quả số học hoàn hảo.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Chi phí tiêu hao token hàng tháng giảm hơn 75% nhờ cơ chế nạp tri thức phân tầng.
- Triệt tiêu hoàn toàn 100% lỗi sai lệch số học trong báo giá, nâng mức độ hài lòng của khách hàng doanh nghiệp lên 96%.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng và triển khai AI Agent trong môi trường doanh nghiệp, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không nhồi nhét toàn bộ tri thức doanh nghiệp vào một câu lệnh Prompt duy nhất gây quá tải bộ nhớ thông tin và chi phí API leo thang; nghiêm cấm để AI Agent tự tính nhẩm các con số tài chính hoặc tự động gửi đi các văn bản cam kết pháp lý mà không có bước kiểm duyệt của con người.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Đóng gói tri thức nghiệp vụ thành các Custom Skills độc lập theo cấu trúc chuẩn (SKILL.md, instructions, references, scripts); ủy quyền 100% phép tính số học cho mã script Python chạy độc lập; khai thác tối đa giao diện 3 phân vùng và chu trình ReAct trên Google Antigravity để kiểm soát chặt chẽ từng bước suy luận.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Kiến Trúc 4 Thành Phần</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Hệ thống AI Agent hoàn chỉnh gồm Bộ não LLM Core, Bộ nhớ Memory, Kỹ năng nghiệp vụ Skills và Môi trường thực thi Runtime.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Tiêu Chuẩn Agent Skills</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đóng gói kỹ năng theo chuẩn 4 phần giúp tiết kiệm 80-90% chi phí API, ngăn chặn việc AI tự bịa thông tin và dễ dàng bảo trì dữ liệu doanh nghiệp.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Chu Trình Suy Luận ReAct</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Vận hành khép kín qua 4 nhịp: Suy luận (Thinking) -> Hành động (Action) -> Quan sát (Observation) -> Phản hồi (Response).</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Nền Tảng Google Antigravity</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Hỗ trợ toàn diện cho Agentic Workflow, thực thi code an toàn cục bộ và quản lý nhật ký vết suy luận minh bạch.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). *ReAct: Synergizing Reasoning and Acting in Language Models*. International Conference on Learning Representations (ICLR).
2. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
3. Google Cloud. (2024). *Enterprise Architecture Guide for Autonomous Agents and Agentic Workflows*. Google Tech Publishing.
4. Anthropic. (2024). *Model Context Protocol (MCP) Specification and Best Practices for AI Tool Integration*.
