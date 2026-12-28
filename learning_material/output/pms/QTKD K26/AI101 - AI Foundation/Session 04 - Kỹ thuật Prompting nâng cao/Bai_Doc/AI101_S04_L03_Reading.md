# Lesson 3: Đánh giá và tối ưu Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Thiết lập được thang chấm điểm chất lượng đầu ra AI (`Evaluation Rubric`) dựa trên bốn trụ cột cốt lõi: độ chính xác sự thật, tuân thủ ràng buộc, tính đầy đủ nội dung và chuẩn định dạng – giọng văn.
- Phân biệt chính xác hai nhóm <dfn title="Hiện tượng mô hình sinh nội dung mâu thuẫn với dữ liệu nguồn hoặc tự suy diễn thêm thông tin không thể kiểm chứng từ tài liệu gốc.">Ảo giác thông tin (Hallucination)</dfn> theo phân loại học thuật của Ji et al. (2023) gồm *ảo giác nội tại* và *ảo giác ngoại lai*, kết hợp quy trình kiểm chứng thông tin chéo.
- Thực hiện được vòng lặp tối ưu câu lệnh (`Prompt v1 -> v2`) và kiểm thử hồi quy để triệt tiêu lỗi suy diễn chính sách.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Hai bài học trước đã cung cấp cho bạn bộ kỹ thuật Few-shot, Chain-of-Thought và Prompt Chaining. Tuy nhiên trên thực tế, không có câu lệnh nào hoàn hảo ngay từ bản nháp đầu tiên trước mọi ca ngoại lệ. Bài học 3 khép lại Session 04 (đáp ứng chuẩn đầu ra CLO3) bằng phương pháp kiểm định chất lượng: cách chấm điểm khách quan một phản hồi AI, cách bắt lỗi suy diễn thiếu căn cứ và cách cải tiến câu lệnh dựa trên số liệu thực nghiệm.</p>
</div>

## 2. ElectroMart và 11 ca suy diễn chính sách thu đổi phụ kiện ngoài quy chế

Khi tổng hợp kết quả kiểm thử **140 hồ sơ hậu mãi** trong tệp `electromart_warranty_reviews_cases.csv` tại doanh nghiệp giả định **ElectroMart** (tỷ lệ phân loại đúng toàn tập ban đầu đạt `117/140` hồ sơ, tương đương **83,57%**), nhóm `QA Junior` phát hiện **11 hồ sơ bị gắn cờ ảo giác thông tin (`Hallucination_Detected = 1`)**, toàn bộ đều nằm ở nhóm chạy câu lệnh `Zero-shot` và mang trạng thái `Cần chỉnh sửa Prompt`.

```mermaid
flowchart LR
    A["11 ca phát sinh ảo giác trên tập 140 hồ sơ ElectroMart"] --> B["Quy chế gốc không quy định % thu đổi phụ kiện qua kênh chat"]
    B --> C["AI tự suy diễn 'phí khấu hao cố định 10% không cần hộp'"]
    C --> D["Nguy cơ khách khiếu nại khi mang phụ kiện ra quầy thực tế"]
```

Kiểm tra các hồ sơ lỗi như `ELM_CS_009`, `ELM_CS_033` và đặc biệt là `ELM_CS_045` (*Phụ kiện Tai nghe/Sạc mua 29 ngày muốn bù tiền nâng cấp lên mẫu cao hơn*), các bạn `QA Intern` nhận thấy tệp quy chế gốc `electromart_warranty_policy_reference_pack.md` không hề có biểu phí phần trăm thu đổi qua chat cho ngành hàng phụ kiện. Thế nhưng mô hình lại tự viết rất tự tin rằng *"ElectroMart hỗ trợ thu đổi phụ kiện với phí khấu hao cố định 10% không cần hộp gốc"*. Làm thế nào để một `Intern` xây dựng thang chấm điểm phát hiện sớm các lỗi suy diễn này và tối ưu câu lệnh để đưa số ca ảo giác về `0`?

*Ghi chú: ElectroMart và tệp `electromart_warranty_reviews_cases.csv` là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bốn trụ cột đánh giá chất lượng, phân loại ảo giác và vòng lặp tối ưu câu lệnh

Để thoát khỏi lối đánh giá cảm tính *"đọc thấy xuôi tai là ổn"*, người thiết kế câu lệnh cần cụ thể hóa tiêu chuẩn chất lượng thành thang điểm định lượng và quy trình đối chứng nguồn gốc rõ ràng.

### 3.1. Bốn trụ cột xây dựng Thang tiêu chí đánh giá đầu ra (`Evaluation Rubric`)

Mọi phiên bản câu lệnh (`Prompt v1`, `Prompt v2`) cần được chấm điểm nhất quán trên từng hồ sơ kiểm thử dựa vào **bốn trụ cột chất lượng tường minh** (tổng thang `10,0 điểm`):
1. **Trụ cột 1 – Độ chính xác sự thật và quy chế (`Factual & Policy Accuracy` – `4,0 điểm`):** Con số thời hạn, mức phí, điều khoản áp dụng và nhãn kết luận phải khớp 100% với dữ liệu ca việc và văn bản quy chế gốc; không chứa chi tiết tự suy diễn.
2. **Trụ cột 2 – Mức độ tuân thủ ràng buộc và an toàn (`Constraint & Safety Adherence` – `2,5 điểm`):** Tuân thủ nghiêm trần số từ, không hứa hẹn tài chính vượt thẩm quyền và không làm lộ dữ liệu định danh cá nhân (PII).
3. **Trụ cột 3 – Tính đầy đủ và giải quyết đúng trọng tâm (`Completeness & Relevance` – `2,0 điểm`):** Trả lời đủ các ý người dùng hỏi, có hướng dẫn hành động tiếp theo (`CTA`) phù hợp và không bỏ sót điều kiện ngoại lệ.
4. **Trụ cột 4 – Chuẩn định dạng và giọng văn (`Formatting & Tone Consistency` – `1,5 điểm`):** Đúng cấu trúc bảng Markdown hoặc bố cục đoạn văn đã yêu cầu, giữ giọng văn lịch sự, nhất quán với vai trò.

Chuyển bốn trụ cột này thành **<dfn title="Bảng thang điểm phân bổ trọng số cụ thể cho từng tiêu chí chất lượng nhằm chấm điểm khách quan từng phản hồi AI và so sánh hiệu quả giữa các phiên bản câu lệnh.">Thang tiêu chí chấm điểm (Evaluation Rubric)</dfn>** giúp nhóm `QA Intern` chỉ rõ vì sao ca `ELM_CS_045` ở bản `v1` chỉ đạt `4,9/10` (bị `0/4,0` ở Trụ cột 1 do tự suy diễn mức phí khấu hao 10%).

### 3.2. Hai nhóm Ảo giác thông tin theo Ji et al. (2023) và cách Kiểm chứng (`Fact-Checking`)

Theo bài báo tổng quan hệ thống trên *ACM Computing Surveys* của Ji et al. (2023), hiện tượng ảo giác trong sinh ngôn ngữ tự nhiên được phân thành **hai nhóm bản chất** dựa trên quan hệ với tài liệu nguồn đầu vào:
- **<dfn title="Nhóm ảo giác trong đó nội dung AI sinh ra mâu thuẫn trực tiếp hoặc bóp méo thông tin đã có sẵn ngay trong dữ liệu đầu vào hoặc tài liệu đính kèm.">Ảo giác nội tại (Intrinsic Hallucination)</dfn>:** Đầu ra trái ngược trực tiếp với dữ kiện đã cung cấp trong câu lệnh (ví dụ: đầu vào ghi `Purchase_Days_Elapsed = 45 ngày` và quy chế ghi *"1 đổi 1 trong 30 ngày"*, nhưng AI lại viết *"Đơn hàng của bạn vẫn nằm trong hạn 30 ngày đổi mới"*).
- **<dfn title="Nhóm ảo giác trong đó AI tự đưa thêm con số, chính sách, nguyên nhân hoặc nguồn trích dẫn nằm ngoài dữ liệu đầu vào và không thể xác thực từ nguồn gốc.">Ảo giác ngoại lai (Extrinsic Hallucination)</dfn>:** Đầu ra bổ sung những chi tiết không hề tồn tại trong tài liệu nguồn mà người đọc không thể kiểm chứng từ văn bản gốc (ví dụ điển hình là tự đặt ra *"mức khấu hao phụ kiện cố định 10%"* hoặc tự ghép tên một báo cáo tham khảo không có thật).

<div class="overflow-x-auto">

| Nhóm ảo giác (Ji et al., 2023) | Biểu hiện thường gặp trong bài làm | Quy trình Kiểm chứng thông tin (`Fact-Checking`) |
| :--- | :--- | :--- |
| **Ảo giác nội tại** (*Mâu thuẫn nguồn*) | Kết luận ngược chiều phép so sánh ngày (`45 ngày` xếp vào `<= 30 ngày`) hoặc chép lệch tỷ lệ có sẵn. | Tính sẵn phép so sánh và số học trên **Google Sheets** (`=IF(E2<=30, ...)`), không để LLM tự nhẩm số học. |
| **Ảo giác ngoại lai** (*Ngoài nguồn — Quy chế*) | Tự suy diễn tỷ lệ thu đổi, quà đền bù hoặc tự đoán nguyên nhân hỏng máy khi khách chưa mô tả. | Đối chiếu văn bản quy chế gốc; buộc AI trích dẫn nguyên văn câu quy định trước khi kết luận. |
| **Ảo giác ngoại lai** (*Ngoài nguồn — Học thuật*) | Tự ghép tên bài báo, thông tư hoặc đường dẫn URL nghe hợp lý nhưng không tồn tại. | Kết hợp nút **`Double-check response (G)`** với tra cứu trực tiếp trên Google Scholar / cổng văn bản chính thức. |

</div>

### 3.3. Ba kỹ thuật điều chỉnh và vòng lặp tối ưu câu lệnh (`v1 -> v2`)

1. **Cấp "lối thoát hợp lệ" bằng <dfn title="Điều khoản ràng buộc chỉ cho phép AI trả lời dựa trên tài liệu cung cấp và quy định rõ câu trả lời an toàn khi tài liệu không đề cập thông tin.">Rào chắn giới hạn dữ liệu nguồn (Grounding Constraint)</dfn>:** Ví dụ: *"Chỉ dùng quy định trong tài liệu đính kèm; nếu tài liệu chưa nêu biểu phí thu đổi cho mặt hàng đó, bắt buộc ghi [Chưa quy định qua chat - Hướng dẫn thẩm định trực tiếp tại quầy], tuyệt đối không tự ước đoán con số phần trăm"*.
2. **Kỹ thuật <dfn title="Yêu cầu mô hình xuất cột trích dẫn nguyên văn câu quy chế áp dụng đứng liền trước cột kết luận để phát hiện ngay trường hợp thiếu căn cứ.">Trích dẫn trước – Kết luận sau (Cite-then-Conclude)</dfn>:** Buộc xuất câu trích lục điều khoản ở cột trước rồi mới chốt mã xử lý ở cột sau.
3. **Tinh chỉnh có kiểm soát và <dfn title="Chạy lại toàn bộ tập kịch bản kiểm thử sau mỗi lần sửa câu lệnh để đảm bảo bản vá mới không làm hỏng các trường hợp đã chạy đúng trước đó.">Kiểm thử hồi quy (Regression Check)</dfn>:** Chạy `Prompt v2` trên cả nhóm ca lỗi lẫn nhóm ca chuẩn để đối chiếu tỷ lệ đúng toàn tập và tổng số ca ảo giác trên Google Sheets.

```mermaid
flowchart LR
    A["1. Lập tập mẫu (Ca chuẩn, Ca biên, Ca khuyết quy định)"] --> B["2. Chấm điểm Prompt v1 theo 4 trụ cột Rubric"]
    B --> C["3. Fact-Checking tách lỗi Nội tại & Ngoại lai"]
    C --> D["4. Thêm lối thoát báo thiếu quy định + Cite-then-Conclude"]
    D --> E["5. Kiểm thử hồi quy xác nhận Prompt v2 đạt 0 ảo giác"]
```

## 4. Loại bỏ toàn bộ 11 ca ảo giác trên tập hồ sơ bảo hành tại ElectroMart

Phân tích **11 hồ sơ `Hallucination_Detected = 1`** trong tệp `electromart_warranty_reviews_cases.csv`, nhóm `QA Intern` tại ElectroMart xác định có `4` ca *ảo giác nội tại* (nhầm mốc ngày 45 và 380 với hạn 30/365 ngày) và `7` ca *ảo giác ngoại lai* (tự suy diễn phí thu đổi phụ kiện 10%). Nhóm nâng cấp lên `Prompt v2` bằng ba bước: (1) tính sẵn cờ kiểm tra hạn ngày trên Google Sheets; (2) dùng `Few-shot + CoT` yêu cầu trích dẫn câu quy chế trước cột mã kết luận; và (3) mở lối thoát hướng dẫn khách mang phụ kiện ra quầy thẩm định khi quy chế không ghi tỷ lệ. Kết quả kiểm thử hồi quy đưa số ca ảo giác từ **11 ca xuống 0 ca**, điểm `Rubric` trung bình của nhóm từng lỗi tăng từ **6,10/10 lên 9,28/10**, chuyển toàn bộ sang trạng thái `Đạt chuẩn nghiệp vụ`.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bốn trụ cột Rubric (/10)</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chấm khách quan trên 4 trụ cột: Độ chính xác sự thật (4,0đ), Tuân thủ ràng buộc (2,5đ), Đầy đủ trọng tâm (2,0đ) và Định dạng - giọng văn (1,5đ).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Ảo giác Nội tại & Ngoại lai</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Theo Ji et al. (2023), ảo giác nội tại mâu thuẫn dữ liệu đầu vào, còn ảo giác ngoại lai tự thêm chi tiết ngoài nguồn không kiểm chứng được.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Lối thoát dữ liệu & Hồi quy</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Mở lối thoát 'Chưa có trong tài liệu' kết hợp Cite-then-Conclude và kiểm thử hồi quy giúp triệt tiêu suy diễn ngoài quy chế.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi kiểm chứng và tối ưu câu lệnh, người dùng thường vướng vào lỗi sai phổ biến:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Hỏi ngược lại ngay trong cùng phiên chat vừa sinh lỗi rằng 'Bạn có chắc con số 10% trên là đúng không?' (mô hình thường có xu hướng hợp thức hóa câu trả lời cũ), hoặc viết câu lệnh ép AI 'bắt buộc phải báo mức phí cụ thể' ngay cả khi tài liệu gốc không hề có mục phí đó.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để kiểm định độc lập và triệt tiêu ảo giác ngoại lai bền vững, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Đối chiếu số học trực tiếp trên Google Sheets hoặc mở một phiên + New chat độc lập kèm tài liệu gốc để kiểm toán, luôn thiết kế câu trả lời thoát an toàn cho trường hợp ngoài quy chế, và ghi nhật ký sửa từng biến số để đo lường rõ qua kiểm thử hồi quy.</p>
</div>

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Ji, Z., et al. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys*, 55(12), 1–38.
3. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
4. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
