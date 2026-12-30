# Lesson 1: Quy trình xây dựng Agent và thiết kế Agent Blueprint (Goal – Input – Workflow – Output).

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình chung 4 giai đoạn xây dựng một AI Agent nghiệp vụ</strong> từ khâu khảo sát thực tế đến khi đưa vào sử dụng.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ cấu trúc chuẩn của một Bản thiết kế AI Agent (Agent Blueprint) giúp kiểm soát chặt chẽ dữ liệu đầu vào, các bước xử lý và kết quả đầu ra.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Áp dụng quy trình thiết kế chuẩn để giải quyết bài toán tư vấn gói vay trả góp và thẩm định hồ sơ khách hàng mua xe điện tại VinFast.</li>
  </ul>
</div>

---

## 2. VinFast và Bước Chuyển Dịch Sang Bản Thiết Kế AI Agent Chuẩn Mực

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Khi VinFast mở rộng kinh doanh xe điện thông minh (VF 6, VF 7, VF 8, VF 9) sang các thị trường quốc tế như Mỹ, Canada và Châu Âu, đội ngũ tư vấn bán hàng toàn cầu phải đối mặt với một lượng thông tin đồ sộ: chính sách thuê pin linh hoạt, ưu đãi tín dụng thuế xe sạch (IRA) tại từng bang của Mỹ, hệ thống tiêu chuẩn cổng sạc NACS/CCS và các gói bảo hiểm thân vỏ đặc thù.
  </p>
</div>

Giai đoạn đầu, một số chi nhánh đã tự ý cài đặt các chatbot hỏi đáp bằng cách sao chép hàng trăm trang tài liệu bán hàng vào prompt hệ thống. Hậu quả là AI Agent hoạt động chập chờn: lúc thì tư vấn nhầm mức giá ưu đãi của thị trường Canada cho khách hàng ở bang California, lúc thì bịa đặt chính sách bảo dưỡng miễn phí không có thật. Điều này không chỉ gây mất uy tín thương hiệu mà còn tiềm ẩn rủi ro pháp lý nghiêm trọng.

Ban Giám đốc Chuyển đổi số của VinFast đã lập tức đình chỉ cách làm tự phát này và yêu cầu áp dụng quy trình chuẩn hóa: Mọi AI Agent trước khi phát triển bắt buộc phải có một **Bản thiết kế AI Agent (Agent Blueprint)** hoàn chỉnh dựa trên khung 4 trụ cột **GIWO (Goal – Input – Workflow – Output)**. Nhờ có bản thiết kế kiến trúc chuẩn mực, hệ thống Sales Advisory Agent của VinFast đã đạt độ chính xác thông tin trên 99.2%, rút ngắn thời gian phản hồi thắc mắc kỹ thuật từ 15 phút xuống còn dưới 10 giây và tăng tỷ lệ khách hàng đặt cọc lái thử lên 35%.

---

## 3. Quy Trình Xây Dựng AI Agent & Kiến Trúc Bản Thiết Kế (Agent Blueprint)

Nếu thiếu quy trình kỹ thuật chuẩn hóa và bản thiết kế Agent Blueprint, đội ngũ triển khai sẽ rơi vào tình trạng phát triển AI Agent chắp vá, câu lệnh prompt phình to mất kiểm soát. Các kỹ sư và chuyên viên nghiệp vụ không thể kiểm soát luồng suy luận của mô hình, dẫn đến việc AI Agent đưa ra các tư vấn sai lệch về chính sách ưu đãi thuế, lãi suất ngân hàng và chi phí lăn bánh của xe điện.

Hậu quả trực tiếp là uy tín thương hiệu bị xói mòn nghiêm trọng trên thị trường quốc tế, rủi ro pháp lý tiềm ẩn khi cam kết sai hạn mức tín dụng và tỷ lệ chuyển đổi khách hàng đăng ký lái thử sụt giảm. Do đó, việc nắm vững chu trình 4 giai đoạn phát triển AI Agent và khung thiết kế GIWO là yếu tố sống còn để doanh nghiệp tự động hóa kinh doanh an toàn và bền vững.

### 3.1. Chu trình 4 giai đoạn phát triển AI Agent trong doanh nghiệp

Xây dựng AI Agent trong doanh nghiệp không phải là việc viết câu lệnh ngẫu hứng mà tuân theo một chu trình chuẩn hóa gồm 4 giai đoạn:

1. **Giai đoạn 1 - Khảo sát và Xác định phạm vi:** Làm việc với bộ phận nghiệp vụ để xác định điểm nghẽn vận hành, phạm vi công việc cần tự động hóa và các chỉ số đo lường hiệu quả (KPI).
2. **Giai đoạn 2 - Thiết kế Bản thiết kế AI Agent (Agent Blueprint):** Đặc tả chi tiết 4 thành phần GIWO gồm Mục tiêu, Dữ liệu đầu vào, Quy trình các bước xử lý và Định dạng kết quả đầu ra kèm giới hạn an toàn.
3. **Giai đoạn 3 - Đóng gói Kỹ năng và Kết nối Công cụ:** Xây dựng các gói kỹ năng nghiệp vụ (`SKILL.md`, hướng dẫn quy trình, bảng dữ liệu tham chiếu, công cụ tính toán) và tích hợp vào môi trường làm việc.
4. **Giai đoạn 4 - Kiểm thử và Giám sát vận hành:** Chạy thử nghiệm với bộ dữ liệu thực tế và các tình huống ngoại lệ, thiết lập bước con người kiểm duyệt trước khi đưa vào vận hành chính thức.

### 3.2. Khung thiết kế Agent Blueprint chuẩn mực: GIWO Framework

Bản thiết kế Agent Blueprint là tài liệu kỹ thuật quan trọng nhất của dự án Agent, quy định chi tiết 4 trụ cột không thể thiếu:
1. **Mục tiêu (Goal):** Tuân thủ nguyên tắc SMART: định lượng cụ thể, có ranh giới rõ ràng và đo lường được bằng số liệu. Ví dụ: *"Tự động phân loại 100% khách hàng đăng ký lái thử, tính toán chính xác gói tài chính xe điện và soạn email đề xuất trong 3 phút"*.
2. **Đầu vào (Input):** Quy định rõ định dạng, kiểu dữ liệu, các trường bắt buộc và tài liệu nghiệp vụ tham chiếu đi kèm (JSON hồ sơ khách hàng, tệp bảng giá xe điện niêm yết theo từng bang, biểu phí ngân hàng).
3. **Quy trình (Workflow):** Các bước thực thi tuần tự, các nhánh rẽ điều kiện (Decision Logic), công cụ cần kích hoạt và cơ chế xử lý lỗi phát sinh.
4. **Đầu ra (Output):** Đặc tả cấu trúc dữ liệu bàn giao (Schema JSON hoặc Báo cáo Markdown), phong cách giao tiếp và các hành động ghi nhận CRM.

### 3.3. Phân tích so sánh: Tiếp cận tự phát vs Bản thiết kế chuẩn mực

| Khía Cạnh Đánh Giá | Tiếp Cận Tự Phát (Ad-hoc Prompting) | Tiếp Cận Bản Thiết Kế (Blueprint-driven) |
| :--- | :--- | :--- |
| **Tính nhất quán của kết quả** | Kém, mỗi lần chạy cho ra một định dạng khác nhau | Chuẩn hóa 100%, tuân thủ đúng Schema quy định |
| **Kiểm soát ranh giới an toàn** | Rất khó, dễ bị người dùng bẻ khóa qua prompt injection | Chặt chẽ nhờ hàng rào an toàn (Guardrails) tường minh |
| **Khả năng bảo trì & Nâng cấp** | Cực kỳ khó khăn, prompt dài dòng và chắp vá | Dễ dàng, nâng cấp độc lập từng module nghiệp vụ |
| **Khả năng cộng tác nhóm** | Cá nhân tự làm, người khác không hiểu logic | Tài liệu hóa minh bạch, nhiều kỹ sư cùng phát triển |
| **Chi phí vận hành Token** | Lãng phí do nhồi nhét nhiều thông tin dư thừa | Tối ưu hóa chính xác cho từng mắt xích quy trình |

### 3.4. Quy trình chung 4 bước chuyển hóa bài toán thành Bản thiết kế (Agent Blueprint)

Để thiết lập một AI Agent hoạt động ổn định trong bất kỳ bộ phận nào (Kinh doanh, Nhân sự, Tài chính hay Chăm sóc khách hàng), người phụ trách cần thực hiện **quy trình chung 4 bước** để hoàn thiện Bản thiết kế:
1. **Bước 1 - Chuẩn hóa Mục tiêu định lượng (Goal Specification):** Chuyển mong muốn chung chung thành chỉ số cụ thể (thời gian xử lý tối đa, tỷ lệ chính xác yêu cầu).
2. **Bước 2 - Quy định Cấu trúc Dữ liệu Đầu vào (Input Schema):** Liệt kê rõ các trường thông tin bắt buộc phải có và các bảng dữ liệu dùng để tra cứu.
3. **Bước 3 - Sơ đồ hóa Quy trình và Điều kiện rẽ nhánh (Workflow & Logic):** Xác định rõ thứ tự các bước làm việc và cách xử lý khi gặp từng nhóm đối tượng khác nhau.
4. **Bước 4 - Thiết lập Mẫu báo cáo đầu ra và Giới hạn an toàn (Output & Guardrails):** Quy định mẫu văn bản trả về và những cam kết mà AI Agent không được tự ý đưa ra.

Dưới đây là mẫu Bản thiết kế chuẩn (`BLUEPRINT.md`) bằng tiếng Việt có dấu rõ ràng:

```markdown
# BẢN THIẾT KẾ AI AGENT: [Tên AI Agent Nghiệp Vụ]
- Phiên bản: 1.0
- Bộ phận phụ trách: [Tên phòng ban]
- Môi trường làm việc: Google Antigravity Workspace

### 1. Mục tiêu (Goal)
Tự động tiếp nhận thông tin yêu cầu, tra cứu bảng dữ liệu chuẩn, tính toán phương án tài chính chính xác và soạn thảo bản đề xuất tư vấn trong thời gian dưới 1 phút.

### 2. Quy chuẩn Dữ liệu Đầu vào (Input Specifications)
- Hồ sơ yêu cầu: Gồm thông tin khách hàng, nhu cầu sản phẩm, mức ngân sách và điểm đánh giá tín nhiệm.
- Bảng giá và Chính sách: Tệp dữ liệu CSV/Excel chứa đơn giá niêm yết và các gói ưu đãi hiện hành.

### 3. Quy trình thực hiện chuẩn (Execution Workflow)
- Bước 1: Kiểm tra tính đầy đủ của thông tin đầu vào.
- Bước 2: Tra cứu thông số sản phẩm và đối chiếu điều kiện áp dụng.
- Bước 3: Sử dụng công cụ tính toán để tính chính xác chi phí trả góp hoặc mức chiết khấu.
- Bước 4: Áp dụng điều kiện phân loại: Nếu hồ sơ chưa đủ điều kiện vay, chuyển sang đề xuất phương án thanh toán trực tiếp.
- Bước 5: Xuất bản thảo thư tư vấn kèm bảng tính chi tiết trình chuyên viên kiểm duyệt.

### 4. Quy chuẩn Đầu ra (Output Specifications)
- Định dạng: Báo cáo gồm 4 phần rõ ràng kèm bảng số liệu chi tiết.
- Nguyên tắc an toàn: Tuyệt đối không tự ý cam kết mức lãi suất ngoài bảng quy định khi chưa có phê duyệt chính thức.
```

---

## 4. Thẩm định hồ sơ tín dụng xe điện tại VinFast

### 4.1. Bài toán kinh doanh thực tế
Tại thị trường Mỹ, khách hàng mua xe điện VinFast (VF 6, VF 7, VF 8, VF 9) thường lựa chọn hình thức vay trả góp qua ngân hàng. Đội ngũ tư vấn bán hàng cần một công cụ thẩm định nhanh hồ sơ sơ bộ: Dựa trên điểm tín dụng FICO, thu nhập hàng tháng và tỷ lệ trả trước, AI Agent phải xác định ngay khách hàng có đủ điều kiện vay hay không, số tiền trả góp hàng tháng là bao nhiêu, và đưa ra khuyến nghị an toàn.

### 4.2. Quy trình giải quyết nghiệp vụ 4 bước
1. **Bước 1 - Tiếp nhận & Xác thực:** Tiếp nhận thông tin khách hàng, kiểm tra tính đầy đủ của các trường thu nhập, điểm FICO và dòng xe lựa chọn.
2. **Bước 2 - Thẩm định Điều kiện Tín dụng:** Đối chiếu điểm FICO với tiêu chuẩn ngân hàng đối tác: FICO >= 680 đạt chuẩn lãi suất ưu đãi; FICO từ 620 đến 679 yêu cầu tăng tỷ lệ trả trước; FICO < 620 từ chối vay trả góp và chỉ tư vấn mua trả thẳng.
3. **Bước 3 - Tính toán Kế hoạch Tài chính:** Tự động tính toán số tiền trả góp hàng tháng theo công thức dư nợ giảm dần chuẩn xác.
4. **Bước 4 - Xuất Báo cáo Tư vấn:** Tạo thư tư vấn tài chính chuyên nghiệp kèm bảng kế hoạch thanh toán chi tiết.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Thời gian thẩm định sơ bộ rút ngắn từ 2 ngày làm việc xuống dưới 90 giây.
- Tăng tỷ lệ khách hàng đặt cọc lái thử xe lên 35% nhờ phản hồi thông tin tài chính minh bạch và tức thì.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng bản thiết kế Agent Blueprint, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không bỏ qua khâu thiết kế Blueprint để lao vào viết prompt tự phát; không đưa ra các cam kết tài chính cố định (như lãi suất ngân hàng, tỷ lệ duyệt vay) trong phần Output khi chưa có sự xác nhận của tổ chức tín dụng đối tác; không để AI Agent vận hành mà thiếu hàng rào an toàn (Guardrails) kiểm soát các điều kiện biên.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt buộc tài liệu hóa toàn diện mục tiêu theo nguyên tắc SMART và đặc tả quy chuẩn dữ liệu đầu vào (Input Schema) trước khi lập trình; phân tách rành mạch giữa quy trình AI Agent tự động và các điểm chạm con người phê duyệt (Human-in-the-Loop); kiểm tra đối chuẩn chất lượng định kỳ trên môi trường Google Antigravity.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Quy Trình 4 Giai Đoạn</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Khảo sát nghiệp vụ -> Thiết kế Blueprint -> Phát triển Skills -> Kiểm thử & Giám sát vận hành.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Khung Thiết Kế GIWO</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Định hình rõ ràng 4 trụ cột: Goal đo lường được, Input hợp lệ, Workflow logic và Output chuẩn cấu trúc.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Hàng Rào An Toàn Guardrails</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kiểm soát ranh giới thẩm quyền, ngăn chặn cam kết vượt mức và bảo vệ uy tín thương hiệu doanh nghiệp.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Hiệu Quả Thực Tiễn VinFast</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Rút ngắn thời gian thẩm định vay mua xe từ 2 ngày xuống 90 giây, đạt độ chính xác thông tin 99.2%.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
2. Google Cloud. (2024). *Enterprise Architecture Guide for Autonomous Agents and Agentic Workflows*. Google Tech Publishing.
3. VinFast Auto. (2024). *Digital Showroom & Intelligent Customer Engagement Architecture Report*. Vingroup.
