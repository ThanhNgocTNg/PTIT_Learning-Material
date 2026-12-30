# Lesson 2: Phân rã bài toán và thiết kế chuỗi Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được tư duy <dfn title="Phương pháp chia một bài toán nghiệp vụ phức tạp nhiều mục tiêu thành các nhiệm vụ con tuần tự, mỗi nhiệm vụ có đầu vào và đầu ra rõ ràng.">Phân rã bài toán (Task Decomposition)</dfn> và phân biệt rõ ranh giới giữa `Chain-of-Thought` (1 câu lệnh) với <dfn title="Kỹ thuật tổ chức quy trình qua nhiều câu lệnh riêng biệt nối tiếp nhau, trong đó đầu ra đã được kiểm duyệt của bước trước làm đầu vào cho bước kế tiếp.">Chuỗi câu lệnh nối tiếp (Prompt Chaining)</dfn>.
- Chia tách được một yêu cầu công việc đa đầu ra thành các bước đơn nhiệm tuân thủ nguyên tắc không chồng chéo, không bỏ sót (`MECE`).
- Thực thi được quy trình `Prompt Chaining (3 bước)` trên Google Gemini kết hợp Google Docs/Sheets kèm chốt kiểm duyệt trung gian để chặn sai số lan truyền.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Ở Bài học 1, kỹ thuật Chain-of-Thought giúp AI suy luận từng bước bên trong một câu lệnh để gắn đúng mã bảo hành. Tuy nhiên, khi một nghiệp vụ đòi hỏi nhiều sản phẩm khác hẳn bản chất — vừa bóc tách bảng thông số từ đoạn chat rối, vừa đối chiếu quy chế ngoại lệ, vừa xuất đồng thời thư khách hàng và phiếu điều phối kỹ thuật — dồn tất cả vào một câu lệnh dài sẽ làm phân tán sự chú ý của mô hình. Bài học 2 hướng dẫn bạn thiết kế chuỗi câu lệnh nối tiếp có chốt kiểm duyệt.</p>
</div>

## 2. ElectroMart và rủi ro sai lệch dây chuyền khi gộp 4 công đoạn vào một câu lệnh dài

Tại trung tâm hậu mãi của doanh nghiệp giả định **ElectroMart**, nhiều hồ sơ phức tạp trong tệp `electromart_warranty_reviews_cases.csv` cần xử lý trọn gói nhiều đầu ra. Điển hình là hồ sơ **`ELM_CS_024`**: khách mua *Nồi chiên không dầu* tại chuỗi **ElectroHome** được **29 ngày**, nhắn đoạn văn dài kể việc người nhà vô tình đánh rơi rổ chiên làm nứt tay cầm nhựa (`Has_Drop_Insurance = Không mua kèm`) và đề nghị đổi nồi mới theo chính sách 30 ngày.

```mermaid
flowchart LR
    A["Hồ sơ đa điều kiện ELM_CS_024 tại ElectroHome"] --> B["Gộp cả 4 công đoạn vào 1 câu lệnh dài 1.200 từ"]
    B --> C["AI trượt theo mốc '29 ngày <= 30 ngày', quên điều khoản loại trừ rơi vỡ"]
    C --> D["Sai đồng loạt cả email gửi khách lẫn phiếu điều phối quầy"]
```

Khi một bạn `CSKH Intern` gộp cả 4 việc (lọc thông số từ đoạn chat dài, tra quy chế bảo hành kèm ngoại lệ rơi vỡ, viết email trả lời khách và lập phiếu yêu cầu kho linh kiện) vào một câu lệnh đơn hơn 1.200 từ, ở đoạn đầu AI vẫn nhận ra lỗi làm rơi, nhưng đến đoạn cuối viết thư lại trượt theo con số *"29 ngày"* và hứa đổi mới miễn phí. Làm thế nào để tách quy trình này thành các mắt xích độc lập nhằm khóa chặt chất lượng ở từng chặng?

*Ghi chú: ElectroMart và tệp `electromart_warranty_reviews_cases.csv` là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Tư duy phân rã bài toán và kiến trúc Chuỗi câu lệnh nối tiếp (`Prompt Chaining`)

Nghiên cứu tương tác Người – AI của Wu et al. (2022) (*AI Chains*) chứng minh rằng khi gộp nhiều tác vụ nhận thức khác loại (trích xuất dữ liệu, đối chiếu quy tắc logic, biên tập văn phong đa đối tượng) vào một câu lệnh gộp quá dài, mô hình dễ bỏ sót ràng buộc phụ, đồng thời người dùng rất khó sửa lỗi cục bộ vì chỉnh lời văn ở cuối lại làm xô lệch kết quả phân tích ở đầu.

### 3.1. Phân biệt rõ `Chain-of-Thought (CoT)` và `Prompt Chaining`

Vì cả hai kỹ thuật đều nhắc tới việc xử lý *"theo từng bước"*, người học cần nắm rõ bảng phân biệt sau để chọn đúng công cụ:

<div class="overflow-x-auto">

| Tiêu chí so sánh | Chain-of-Thought (`CoT` — Bài 4.1) | Prompt Chaining (`Chuỗi câu lệnh` — Bài 4.2) |
| :--- | :--- | :--- |
| **Số lượt câu lệnh** | Diễn ra trọn vẹn trong **01 câu lệnh duy nhất** (1 lượt gửi – 1 lượt nhận). | Tách thành **2 đến 4 câu lệnh riêng biệt** chạy nối tiếp nhau. |
| **Bản chất học thuật** | Kích hoạt các bước lập luận trung gian nội tại trước khi chốt 1 kết luận (Wei et al., 2022). | Chia quy trình lớn thành chuỗi mắt xích đơn nhiệm có bàn giao dữ liệu sạch (Wu et al., 2022). |
| **Kiểm soát của con người** | Không có điểm dừng giữa chừng; con người rà soát sau khi AI trả lời xong. | Có **Chốt kiểm duyệt trung gian (*Stage-Gate Check*)** hoặc phép tính Google Sheets xen giữa hai bước. |
| **Tình huống sử dụng** | Phân loại/chẩn đoán 1 bài toán quy tắc có đầu vào đã gọn. | Bài toán đa công đoạn: Trích xuất dữ liệu rối -> Tính toán/Đối chiếu chính sách -> Xuất nhiều ấn phẩm khác nhau. |

</div>

### 3.2. Ba nguyên tắc phân rã bài toán (`Task Decomposition`)

Khi chia nhỏ bài toán phức tạp, một `Business Analyst Intern` hay `Junior` áp dụng ba nguyên tắc:
1. **<dfn title="Nguyên tắc mỗi câu lệnh con trong chuỗi chỉ đảm nhận duy nhất một mục tiêu rõ ràng như Trích xuất, Đối chiếu quy chế hoặc Soạn thảo ấn phẩm.">Nguyên tắc Đơn nhiệm (Single Responsibility)</dfn>:** Bước trích xuất chỉ bóc tách sự thật khách quan chưa phán xét đúng sai; bước đối chiếu quy chế chỉ chốt phương án chưa cần chau chuốt lời chào hỏi.
2. **Chuẩn hóa gói dữ liệu bàn giao (`Structured Intermediate Output`):** Đầu ra của bước trước phải là bảng thông số phẳng hoặc khối thẻ `<du_lieu_buoc_1>` gọn sạch để truyền sang bước sau mà không kéo theo văn bản nháp dư thừa.
3. **Nguyên tắc <dfn title="Mutually Exclusive, Collectively Exhaustive: các bước con tách biệt không dẫm chân lên nhau nhưng ghép lại giải quyết đủ 100% yêu cầu đề bài.">MECE (Không chồng chéo – Không bỏ sót)</dfn>:** Đảm bảo các bước nối khít nhau và bao phủ đủ mọi sản phẩm đầu ra.

### 3.3. Kiến trúc `Prompt Chaining (3 bước)` kèm Chốt kiểm duyệt trung gian

Giữa các câu lệnh trong chuỗi luôn đặt một **<dfn title="Bước dừng ngắn 10-20 giây để nhân sự kiểm tra bảng kết quả trung gian hoặc đối chiếu phép tính trên Google Sheets trước khi chuyển sang câu lệnh tiếp theo.">Chốt kiểm duyệt trung gian (Stage-Gate Check)</dfn>** nhằm ngăn **<dfn title="Hiện tượng một thông số bị trích xuất lệch ở Bước 1 không được phát hiện, làm toàn bộ quyết định ở Bước 2 và ấn phẩm Bước 3 sai dây chuyền theo.">Sai số lan truyền (Cascading Error)</dfn>**:

<div class="overflow-x-auto">

| Chặng trong chuỗi | Mục tiêu đơn nhiệm | Đầu vào (`Input`) | Đầu ra bàn giao (`Output`) & Chốt duyệt |
| :--- | :--- | :--- | :--- |
| **Bước 1: `Prompt Trích xuất`** | Lọc bỏ cảm xúc, bóc tách thông số khách quan. | Tin nhắn khiếu nại thô đã khử PII. | Bảng 5 trường: `Chuỗi cửa hàng`, `Nhóm sản phẩm`, `Số ngày mua`, `Nguyên nhân lỗi`, `Bảo hiểm rơi vỡ`. *(Duyệt khớp dòng gốc).* |
| **Bước 2: `Prompt Đối chiếu`** | So khớp bảng thông số sạch với quy chế hậu mãi. | Bảng 5 trường đã duyệt + Văn bản quy chế gốc. | Quyết định chuẩn: `Mã phân luồng`, `Điều khoản căn cứ`, `Hướng hỗ trợ`. *(Duyệt đúng điều khoản loại trừ).* |
| **Bước 3: `Prompt Soạn thảo`** | Chuyển quyết định đã khóa thành ấn phẩm giao tiếp. | Quyết định từ Bước 2 + Chuẩn giọng văn từng kênh. | Xuất 2 ấn phẩm: (1) Thư giải thích lịch sự gửi khách; (2) Phiếu điều phối kỹ thuật/linh kiện nội bộ. |

</div>

```mermaid
flowchart LR
    I["Tin nhắn khiếu nại thô"] --> P1["Prompt 1: Trích xuất bảng 5 thông số"]
    P1 --> G1{"Chốt duyệt 1: Khớp số ngày & bảo hiểm?"}
    G1 -->|"Đã khớp"| P2["Prompt 2: Đối chiếu quy chế & chốt phương án"]
    P2 --> G2{"Chốt duyệt 2: Đúng điều khoản loại trừ?"}
    G2 -->|"Chính xác"| P3["Prompt 3: Soạn thư khách hàng & Phiếu nội bộ"]
```

## 4. Vận dụng chuỗi 3 bước xử lý chuẩn 29/29 hồ sơ phức tạp tại ElectroMart

Áp dụng **`Prompt Chaining (3 bước)`** cho ca **`ELM_CS_024`** và toàn bộ **29 hồ sơ đa điều kiện** trong tệp `electromart_warranty_reviews_cases.csv`:
- **Bước 1:** Gemini tách bảng 5 thông số gọn sạch: `ElectroHome | Nồi chiên & Gia dụng | 29 ngày | Rơi nứt tay cầm rổ chiên do ngoại lực | Không mua kèm bảo hiểm rơi vỡ`. Bạn `CSKH Intern` đối chiếu khớp phiếu gốc trong 10 giây.
- **Bước 2:** Nhận bảng sạch và tệp `electromart_warranty_policy_reference_pack.md`, Gemini xác định dù `29 <= 30 ngày`, lỗi rơi vỡ ngoại lực không có gói bảo hiểm thuộc diện từ chối đổi mới 1-1, chốt mã `HỖ_TRỢ_ĐẶT_LINH_KIỆN_TÍNH_PHÍ`.
- **Bước 3:** Từ quyết định đã khóa, Gemini xuất email chia sẻ lịch sự với khách kèm phiếu yêu cầu quầy kỹ thuật ElectroHome báo giá rổ chiên chính hãng thay thế.

Cả **29/29 hồ sơ** chạy `Prompt Chaining (3 bước)` đều đạt kết quả phân loại **Đúng** (độ chính xác trên tập 29 hồ sơ đạt **100,0%**, điểm `Rubric` trung bình đạt **9,24/10**, `0` ảo giác).

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">CoT khác Prompt Chaining</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">CoT suy luận từng bước trong 1 câu lệnh đơn; Prompt Chaining tách thành nhiều câu lệnh nối tiếp có chốt duyệt con người ở giữa.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Ba nguyên tắc phân rã</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Mỗi mắt xích một nhiệm vụ đơn nhiệm, bàn giao dữ liệu trung gian có cấu trúc sạch và bao phủ đầy đủ theo nguyên tắc MECE.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Chặn sai số lan truyền</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chốt duyệt 15 giây giữa các bước giúp bắt lỗi sớm và cho phép sửa giọng văn ở Bước 3 mà không ảnh hưởng kết luận Bước 2.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi vận hành chuỗi câu lệnh nối tiếp, người học cần tránh lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Sao chép nguyên cả đoạn hội thoại dài dòng của Bước 1 dán sang Bước 2 làm loãng cửa sổ ngữ cảnh, hoặc lạm dụng chia thành 4-5 câu lệnh vụn vặt cho cả những tác vụ đơn giản như viết một thông báo họp ngắn.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để thiết kế chuỗi Prompt gọn nhẹ và kiểm soát chặt chất lượng, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Chỉ truyền đúng bảng thông số sạch đã kiểm duyệt bọc trong thẻ <du_lieu_buoc_1> sang bước tiếp theo, tách mọi phép tính tổng hay trừ ngày ra tính trên Google Sheets ở giữa hai bước, và chỉ dùng Prompt Chaining khi bài toán có từ 2-3 công đoạn khác bản chất trở lên.</p>
</div>

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
3. Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems (NeurIPS)*, 35, 24824–24837.
4. Wu, T., Terry, M., & Cai, C. J. (2022). AI Chains: Transparent and controllable human-AI interaction by chaining large language model prompts. *Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems (CHI '22)*, 1–22.
