# Lesson 2: Cấu trúc Agent Skills: SKILL.md, Instructions, References, Scripts.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ cấu trúc 4 phần của một gói Kỹ năng nghiệp vụ (Agent Skill) gồm: Tệp định danh <code>SKILL.md</code>, Hướng dẫn quy trình <code>instructions.md</code>, Tài liệu tra cứu <code>references/</code> và Công cụ tính toán <code>scripts/</code>.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình chung 4 bước đóng gói quy trình làm việc (SOP) thành kỹ năng cho AI Agent</strong> để tái sử dụng nhiều lần.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng kỹ năng đã đóng gói để giải quyết bài toán tính toán kế hoạch trả góp mua xe chính xác 100%, không bị sai lệch số liệu.</li>
  </ul>
</div>

---

## 2. VinFast và Bài Toán Tối Ưu Hóa Hệ Thống Tri Thức Cho AI Agent

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tại Trung tâm Nghiên cứu Ứng dụng AI của VinFast, các kỹ sư từng xây dựng một AI Agent ôm đồm đa nhiệm (Mega-Agent) với tham vọng giải quyết mọi tác vụ bán hàng xe điện. Toàn bộ tài liệu hướng dẫn kỹ thuật xe, biểu phí bảo hiểm, chính sách thuế của 50 bang tại Mỹ và kịch bản đối thoại bán hàng được gom chung vào một tệp System Prompt khổng lồ dài hơn 60.000 từ.
  </p>
</div>

Bất cập vận hành nghiêm trọng nhanh chóng xuất hiện: Chi phí token cho mỗi lượt hỏi đáp tăng vọt vì prompt quá dài. Tệ hơn nữa, mô hình liên tục gặp hiện tượng "lạc trôi ngữ cảnh" (Context Drift): Khi khách hàng hỏi về thông số pin của mẫu xe VF 7, AI Agent lại trích dẫn quy định bảo dưỡng động cơ của xe buýt điện VinBus. Khi cần tính số tiền thanh toán hàng tháng, AI Agent tính nhẩm trực tiếp bằng mô hình ngôn ngữ dẫn đến các phép tính cộng trừ nhân chia sai lệch hoàn toàn.

Để chấm dứt tình trạng này, VinFast đã chuyển đổi toàn diện sang **Chuẩn cấu trúc Agent Skills (Agent Skills Standard)**. Thay vì dồn mọi tri thức vào một tệp prompt duy nhất, tri thức và năng lực của AI Agent được phân rã thành các gói kỹ năng nghiệp vụ độc lập, chuyên biệt và được đóng gói theo cấu trúc thư mục chuẩn 4 phần: `SKILL.md`, `instructions/`, `references/`, và `scripts/`.

---

## 3. Cấu Trúc Chi Tiết 4 Thành Phần Của Một Agent Skill Chuẩn Mực

Nếu thiếu cấu trúc đóng gói kỹ năng phân tầng, chuyên viên kỹ thuật và nhân sự vận hành tuyến đầu sẽ gặp áp lực khổng lồ khi phải quản trị những tệp prompt cồng kềnh chứa hàng chục nghìn dòng văn bản hỗn tạp. Sự nhầm lẫn giữa quy định bảo dưỡng, biểu phí bảo hiểm và chính sách khuyến mãi khiến AI Agent liên tục đưa ra câu trả lời sai lệch, làm giảm sút uy tín tư vấn.

Hậu quả trực tiếp là chi phí token cho mỗi lượt hỏi đáp tăng gấp nhiều lần, nguy cơ tranh chấp pháp lý do báo sai biểu giá và doanh nghiệp hoàn toàn bất lực trong việc cập nhật chính sách mới. Do đó, việc phân rã tri thức thành 4 thành phần chuyên biệt (SKILL.md, instructions, references, scripts) là phương pháp duy nhất để duy trì hệ thống AI Agent vận hành bền vững và an toàn.

### 3.1. Khung cấu trúc thư mục chuẩn mực của một Agent Skill

Mọi kỹ năng nghiệp vụ khi đóng gói trong hệ thống AI Agent đều tuân thủ cấu trúc thư mục phân tầng gồm 4 thành phần bắt buộc:
- **Thư mục kỹ năng (`skills/<ten_ky_nang>/`):** Định danh duy nhất cho gói kỹ năng dạng snake_case phản ánh đúng nghiệp vụ cốt lõi (ví dụ: `ev_financing_calculator`).
  - **Tệp định danh và điều phối (`SKILL.md`):** Tệp tài liệu bắt buộc chứa khối YAML Frontmatter (tên, mô tả, từ khóa kích hoạt) và phần thân văn bản tóm tắt mục tiêu, quy trình vận hành.
  - **Tệp hướng dẫn quy trình tác nghiệp (`instructions.md` hoặc thư mục `instructions/`):** Tài liệu đặc tả quy trình thao tác chuẩn (SOP), các bước tác nghiệp tuần tự, quy tắc rẽ nhánh điều kiện và hàng rào an toàn nghiệp vụ.
  - **Thư mục tài liệu tra cứu tĩnh (`references/`):** Kho tri thức tham chiếu bất biến chứa các bảng giá, biểu phí, ma trận chính sách định dạng `.csv` hoặc `.md` ở chế độ chỉ đọc.
  - **Thư mục công cụ tính toán (`scripts/`):** Chứa các công cụ tính toán tự động đóng gói sẵn, giúp AI Agent thực hiện các phép tính tài chính và thống kê chính xác 100%.

### 3.2. Quy trình chung 4 bước đóng gói một Kỹ năng nghiệp vụ (Agent Skill)

Để biến một quy trình làm việc của doanh nghiệp thành một gói Kỹ năng (Agent Skill) dùng lại được nhiều lần, bạn thực hiện theo **quy trình chung gồm 4 bước**:
1. **Bước 1 - Khai báo thông tin nhận diện (`SKILL.md`):** Đặt tên kỹ năng ngắn gọn và mô tả rõ khi gặp yêu cầu nào thì AI Agent cần sử dụng kỹ năng này.
2. **Bước 2 - Viết hướng dẫn quy trình làm việc chuẩn (`instructions.md`):** Trình bày rõ ràng từng bước thực hiện (SOP), tiêu chuẩn trình bày và các điều cấm vi phạm.
3. **Bước 3 - Đưa bảng biểu, chính sách vào thư mục tra cứu (`references/`):** Tách riêng các bảng giá, biểu phí, quy định thành các tệp CSV/Markdown sạch sẽ để dễ cập nhật khi có thay đổi.
4. **Bước 4 - Đưa các công thức tính toán vào công cụ xử lý (`scripts/`):** Giao toàn bộ việc tính toán số liệu tài chính cho công cụ tính toán tự động để đảm bảo kết quả chính xác 100%.

Dưới đây là mẫu cấu trúc tệp định danh `SKILL.md` chuẩn mực cho mọi bài toán kinh doanh:

```markdown
---
name: ten_ky_nang_nghiep_vu
description: Mô tả rõ chức năng của kỹ năng và điều kiện kích hoạt khi người dùng yêu cầu.
version: 1.0.0
---
# Tên Kỹ Năng Nghiệp Vụ Chuẩn

## Khi nào sử dụng kỹ năng này
- Kích hoạt khi người dùng yêu cầu phân tích hồ sơ, tra cứu biểu phí hoặc tính toán phương án tài chính.

## Luồng thực hiện tóm tắt
- Đọc hướng dẫn tại `instructions.md` -> Tra cứu bảng dữ liệu tại `references/` -> Chạy công cụ tính toán số liệu -> Xuất bảng tổng hợp kết quả.
```

### 3.3. Cấu trúc chuẩn của tệp hướng dẫn quy trình làm việc (instructions.md)

Tệp `instructions.md` đóng vai trò như cuốn sổ tay hướng dẫn công việc (SOP) cho AI Agent, bao gồm 4 phần chính:
1. **Phạm vi áp dụng (Scope):** Nêu rõ kỹ năng này dùng cho những nhóm sản phẩm, dịch vụ hoặc đối tượng khách hàng nào.
2. **Các bước thực hiện tuần tự (Step-by-Step SOP):** Hướng dẫn rõ thứ tự từ bước tiếp nhận thông tin, kiểm tra dữ liệu, tính toán cho đến bước tổng hợp báo cáo.
3. **Tiêu chuẩn trình bày kết quả (Response Standards):** Quy định ngôn ngữ lịch sự, rõ ràng, các con số tiền tệ phải được định dạng dễ đọc.
4. **Giới hạn an toàn (Safety Guardrails):** Nghiêm cấm AI Agent tự tính nhẩm các con số tài chính phức tạp hoặc đưa ra các cam kết vượt quá quy định của công ty.

### 3.4. Phân tích so sánh: Tài liệu gộp chung quá dài vs Đóng gói Kỹ năng (Agent Skills)

| Tiêu Chí So Sánh | Tài Liệu Gộp Chung Quá Dài (Monolithic Prompt) | Đóng Gói Kỹ Năng (Agent Skills) |
| :--- | :--- | :--- |
| **Lượng thông tin phải xử lý** | Rất nặng (nạp toàn bộ hàng chục trang cùng lúc) | Gọn nhẹ (chỉ mở đúng kỹ năng cần dùng cho việc đó) |
| **Độ tập trung và chính xác** | Dễ bị nhầm lẫn thông tin giữa các sản phẩm khác nhau | Rất cao, mỗi kỹ năng tập trung xử lý chuẩn một nghiệp vụ |
| **Độ chính xác khi tính toán** | Dễ sai sót do AI tự ước lượng và tính nhẩm bằng lời | Chính xác 100% nhờ kết hợp với công cụ tính toán chuẩn |
| **Khả năng cập nhật, sửa đổi** | Rất tốn công vì phải dò sửa trong một văn bản khổng lồ | Dễ dàng, chỉ cần cập nhật lại bảng giá trong thư mục `references/` |

---

## 4. Tính toán tài chính trả góp xe điện tại VinFast

### 4.1. Bài toán kinh doanh thực tế
Trung tâm Nghiên cứu Ứng dụng AI của VinFast cần đóng gói kỹ năng `ev_financing_calculator` cho đội ngũ bán hàng toàn cầu. Kỹ năng này phải xử lý trơn tru mọi kịch bản tính tiền trả góp cho các dòng xe VF 6, VF 7, VF 8, VF 9 theo từng mức trả trước và thời hạn vay khác nhau, bảo đảm độ chính xác số học tuyệt đối.

### 4.2. Quy trình nghiệp vụ đóng gói trong Custom Skill
1. **Định danh & Điều phối (`SKILL.md`):** Khai báo từ khóa kích hoạt ("tính trả góp", "vay mua xe VF 8", "lãi suất ngân hàng") để Agent tự động nạp đúng kỹ năng.
2. **Quy trình chuẩn (`instructions.md`):** Quy định các bước tiếp nhận tham số, kiểm tra điều kiện trả trước tối thiểu 10%, và hàng rào an toàn cấm tự đoán lãi suất.
3. **Tri thức tham chiếu (`references/`):** Lưu trữ bảng giá xe niêm yết và biểu lãi suất ngân hàng cập nhật hàng tháng.
4. **Công cụ tính toán tự động (`scripts/`):** Tích hợp công cụ tính toán số học tự động chạy ngầm, loại bỏ hoàn toàn hiện tượng tính nhẩm sai lệch của mô hình ngôn ngữ.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Triệt tiêu 100% lỗi sai sót số học, tiết kiệm hơn 85% chi phí token so với việc dùng prompt gộp chung quá dài.
- Bản kế hoạch tài chính trực quan, chuyên nghiệp giúp nhân viên bán hàng chốt cọc nhanh chóng và tăng uy tín thương hiệu trên trường quốc tế.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi thiết kế và đóng gói Agent Skills, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không để AI Agent tự tính nhẩm các phép tính số học tài chính mà không thông qua script; không lưu trữ dữ liệu nhạy cảm hoặc mật khẩu trong mã nguồn; không để tệp instructions.md quá mơ hồ thiếu các ví dụ cụ thể.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn duy trì tính độc lập của từng kỹ năng theo nguyên tắc đơn trách nhiệm; tổ chức tệp dữ liệu tra cứu tĩnh trong references/ ở định dạng CSV có cấu trúc rõ ràng; ủy quyền toàn bộ phép tính toán số học cho script Python có cơ chế xử lý ngoại lệ.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Tệp SKILL.md</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chứa YAML Frontmatter để định tuyến thông minh và phần thân Markdown chỉ dẫn tổng quan nhiệm vụ.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. Quy Trình Instructions</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Quy trình thao tác chuẩn SOP từng bước, tiêu chuẩn ngôn ngữ và các hàng rào nghiêm cấm vi phạm.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Kho Tra Cứu References</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Lưu trữ biểu phí, bảng giá niêm yết và chính sách bất biến ở chế độ chỉ đọc để tránh sai lệch thông số.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Mã Lệnh Thực Thi Scripts</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Mã Python thực thi các thuật toán số học chính xác tuyệt đối, triệt tiêu hoàn toàn bịa đặt thông tin tính toán.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
2. Google Cloud. (2024). *Enterprise Architecture Guide for Autonomous Agents and Agentic Workflows*. Google Tech Publishing.
3. VinFast Auto. (2024). *Digital Showroom & Intelligent Customer Engagement Architecture Report*. Vingroup.
