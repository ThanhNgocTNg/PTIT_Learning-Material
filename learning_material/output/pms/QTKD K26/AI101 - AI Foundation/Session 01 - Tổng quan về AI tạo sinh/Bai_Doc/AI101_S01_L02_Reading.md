# Lesson 2: Ứng dụng AI trong doanh nghiệp

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Trình bày bốn nhóm ứng dụng trọng tâm của AI tạo sinh gồm: soạn thảo nội dung, tóm tắt văn bản, trích xuất – phân loại dữ liệu phi cấu trúc và hỗ trợ tra cứu quy trình – học tập nội bộ.
- Vận dụng bốn tiêu chí sàng lọc đầu việc để nhận biết tác vụ phù hợp giao AI hỗ trợ và tác vụ cần hạn chế tự động hóa.
- Phân định trách nhiệm theo mô hình <dfn title="Nguyên tắc vận hành đặt con người giữ vai trò rà soát, kiểm chứng và chịu trách nhiệm phê duyệt cuối cùng đối với mọi đầu ra do AI hỗ trợ.">Human-in-the-Loop (HITL)</dfn> gắn liền với liêm chính học thuật khi sinh viên dùng AI ở đại học.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Sau khi hiểu cơ chế xác suất và 4 giới hạn của LLM ở Bài 1, Bài 2 giải quyết câu hỏi thực tiễn tại nơi thực tập và trên giảng đường: đâu là 4 nhóm việc AI hỗ trợ hiệu quả nhất và phân tầng kiểm duyệt con người ra sao để vừa tiết kiệm thời gian vừa giữ trọn trách nhiệm cá nhân.</p>
</div>

## 2. NovaCare Retail và bài toán phân tầng kiểm soát cho 120 đầu việc phòng ban

Tiếp nối khảo sát tại doanh nghiệp giả định **NovaCare Retail**, nhóm `Operations Intern` tổng hợp tệp `novacare_ai_usecases_audit.csv` gồm **120 đầu việc hằng tuần** tại 6 phòng ban của chuỗi NovaTech và Nhà thuốc Bình An, tốn **5.300 phút** thủ công.

```mermaid
flowchart LR
    A["120 đầu việc phòng ban (5.300 phút thủ công)"] --> B["Gom nhóm 500 phiếu khảo sát NCR_AI_005 (60 phút)"]
    A --> C["Trích xuất hóa đơn nhà cung cấp NCR_AI_003 (55 phút)"]
    A --> D["Duyệt hoàn tiền ngoại lệ NCR_AI_006 (35 phút)"]
    B --> E{"Phân tầng kiểm soát con người như thế nào?"}
    C --> E
    D --> E
```

Khi thảo luận nhóm, các bạn `Intern` thấy ba việc: gom nhóm chủ đề 500 phiếu khảo sát đã ẩn danh (`NCR_AI_005`), trích xuất thông tin ảnh hóa đơn nhà cung cấp tại phòng Kế toán Nội bộ (`NCR_AI_003`) và duyệt hoàn tiền laptop quá hạn đổi trả (`NCR_AI_006`) đều tốn sức nhưng hậu quả nếu sai sót khác hẳn nhau. Làm thế nào để xây dựng khung phân tầng nhất quán nhằm giao đúng việc cho AI hỗ trợ và quy định rõ mức độ kiểm chứng của con người ở từng cấp rủi ro?

*Ghi chú: NovaCare Retail và tệp `novacare_ai_usecases_audit.csv` là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bốn nhóm ứng dụng kinh doanh, mô hình Human-in-the-Loop và liêm chính học thuật

Giá trị của AI tạo sinh nằm ở việc tách khâu sơ chế thông tin tốn sức để AI tạo bản nháp, dành thời gian nhân sự cho bước kiểm chứng và quyết định.

### 3.1. Bốn nhóm ứng dụng AI tạo sinh phổ biến trong doanh nghiệp

Tổng hợp từ báo cáo của McKinsey & Company (2023) và Davenport & Mittal (2023), AI tạo sinh hiệu quả nhất trên bốn nhóm tác vụ gắn với <dfn title="Dữ liệu văn bản tự do, email, ghi chú cuộc họp, bình luận khách hàng hoặc ảnh chứng từ chưa sắp xếp sẵn thành hàng cột cố định.">Dữ liệu phi cấu trúc (Unstructured Data)</dfn>:

1. **Nhóm 1 – Soạn thảo và biên tập nội dung giao tiếp, truyền thông (`Drafting & Editing`):** Tạo nháp bài đăng mạng xã hội, thư chăm sóc khách hàng, thông báo nội bộ hoặc chỉnh giọng văn theo kênh (`NCR_AI_002`).
2. **Nhóm 2 – Tóm tắt và tổng hợp văn bản dài (`Summarization & Synthesis`):** Rút gọn biên bản họp, cô đọng lịch sử trao đổi bảo hành nhiều lượt (`NCR_AI_001`) hoặc tóm lược báo cáo thị trường.
3. **Nhóm 3 – Trích xuất và phân loại thông tin (`Extraction & Classification`):** Tách trường thông tin từ văn bản hoặc ảnh chứng từ thành bảng (`NCR_AI_003`), và gom nhóm chủ đề, sắc thái từ hàng trăm phiếu khảo sát (`NCR_AI_005`).
4. **Nhóm 4 – Hỗ trợ tra cứu quy trình và học tập nội bộ (`SOP Lookup & Onboarding Support`):** Dựng trợ lý hỏi đáp trên sổ tay <dfn title="Tài liệu hướng dẫn chuẩn hóa trình tự các bước thực hiện một nghiệp vụ thống nhất trong tổ chức.">Quy trình vận hành chuẩn (SOP)</dfn>, giúp `Intern` và nhân viên mới tra cứu quy định hoặc ôn tập hội nhập.

Ở cả bốn nhóm ứng dụng này, AI tăng tốc xử lý ngôn ngữ và cấu trúc hóa dữ liệu chứ không tự ban hành quyết định kinh doanh mới.

### 3.2. Bốn tiêu chí sàng lọc đầu việc phù hợp giao AI hỗ trợ

Dựa trên <dfn title="Mức sai số tối đa mà một bước công việc có thể chấp nhận trước khi được người phụ trách rà soát mà không gây tổn hại sức khỏe, tài chính hay pháp lý.">Ngưỡng chấp nhận rủi ro (Risk Tolerance)</dfn>, nhân sự sàng lọc đầu việc qua 4 tiêu chí:

<div class="overflow-x-auto">

| Tiêu chí sàng lọc | Đặc điểm công việc phù hợp giao AI hỗ trợ | Đặc điểm công việc hạn chế hoặc do con người thực hiện chính |
| :--- | :--- | :--- |
| **1. Tần suất & Quy luật** | Lặp lại thường xuyên với bố cục quen thuộc (tóm tắt phiếu, gom nhóm khảo sát). | Ngoại lệ hiếm gặp, đàm phán hợp đồng nhạy cảm hoặc xử lý khủng hoảng. |
| **2. Dữ liệu căn cứ đầu vào** | Toàn bộ dữ kiện cần dùng đã có sẵn trên văn bản, bảng biểu hoặc tệp quy chế. | Phụ thuộc quan sát hiện trường trực tiếp hoặc bối cảnh chưa văn bản hóa. |
| **3. Khả năng phát hiện lỗi** | Người phụ trách chỉ mất 1–3 phút đọc hoặc đối chiếu bảng gốc là nhận ra lỗi. | Lỗi ẩn sâu khó nhận biết hoặc sai sót nhỏ gây hậu quả y tế, tài chính, pháp lý nặng nề. |
| **4. Thẩm quyền & Thấu cảm** | Truyền đạt hướng dẫn tiêu chuẩn, tổng hợp thông tin khách quan. | Đòi hỏi thẩm quyền duyệt chi ngoại lệ hoặc sự thấu cảm trực tiếp với khách bức xúc. |

</div>

### 3.3. Mô hình phân quyền 3 cấp độ Human-in-the-Loop và Liêm chính học thuật đại học

Theo NIST (2023), máy móc không có tư cách pháp nhân nên <dfn title="Nghĩa vụ chịu trách nhiệm về tính chính xác, đạo đức và hệ quả thực tế của sản phẩm thuộc về cá nhân sử dụng và phê duyệt.">Trách nhiệm giải trình (Accountability)</dfn> thuộc về con người 100%. Để tránh <dfn title="Thói quen chủ quan bỏ qua bước kiểm tra tài liệu gốc sau vài lần thấy công cụ AI xuất văn bản có vẻ trôi chảy.">Tâm lý chủ quan do tự động hóa (Automation Complacency)</dfn>, các đầu việc được xếp nhất quán vào ba cấp độ:

- **Cấp độ 1 – AI tạo nháp, con người biên tập (Rủi ro thấp):** Áp dụng cho soạn nháp truyền thông (`NCR_AI_002`), tóm tắt phản hồi (`NCR_AI_001`) và **gom nhóm sơ bộ khảo sát dịch vụ ẩn danh (`NCR_AI_005`)**; `Intern` đọc và biên tập lại tên chủ đề, câu chữ.
- **Cấp độ 2 – AI trích xuất, con người đối chiếu bản gốc (Rủi ro trung bình):** Áp dụng khi tách số lượng, đơn giá hóa đơn nhà cung cấp (`NCR_AI_003`); kế toán đối chiếu khớp từng số tiền với chứng từ gốc trước khi hạch toán.
- **Cấp độ 3 – Con người quyết định 100% (Rủi ro cao):** Áp dụng cho tư vấn thuốc kê đơn (`NCR_AI_004`) và duyệt chi hoàn tiền ngoại lệ (`NCR_AI_006`); AI không tự sinh quyết định gửi khách.

```mermaid
flowchart TD
    A["Tiếp nhận đầu việc trong phòng ban / học tập"] --> B{"Đánh giá mức độ rủi ro nếu AI sai số"}
    B -->|"Rủi ro thấp (Soạn nháp, Tóm tắt, Gom nhóm khảo sát)"| C["Cấp 1: AI tạo bản nháp - Nhân sự biên tập"]
    B -->|"Rủi ro trung bình (Trích xuất số liệu chứng từ)"| D["Cấp 2: AI trích xuất - Nhân sự đối chiếu bản gốc"]
    B -->|"Rủi ro cao (Y tế kê đơn, Duyệt chi ngoại lệ)"| E["Cấp 3: Con người trực tiếp quyết định 100%"]
    C --> F["Cá nhân nộp bài / phê duyệt chịu trách nhiệm giải trình"]
    D --> F
    E --> F
```

**Sử dụng AI ở đại học và Liêm chính học thuật (`Academic Integrity`):** Sinh viên nên dùng AI để gợi ý dàn ý, giải thích khái niệm khó, phản biện lập luận hoặc soát lỗi diễn đạt. Ngược lại, ba hành vi vi phạm liêm chính học thuật gồm: (1) nộp nguyên văn bài do AI viết không có tư duy cá nhân; (2) chèn tài liệu tham khảo hay số liệu do AI tự sinh mà không mở đọc nguồn gốc xác thực; và (3) dùng AI trong bài thi cấm công cụ hỗ trợ hoặc không khai báo phạm vi dùng AI theo yêu cầu môn học.

## 4. Vận dụng ma trận 3 cấp độ tiết kiệm 2.260 phút mỗi tuần tại NovaCare Retail

Áp dụng ba cấp độ kiểm soát lên **120 đầu việc** trong `novacare_ai_usecases_audit.csv` tại NovaCare Retail:
- **Cấp độ 1:** Gom nhóm khảo sát dịch vụ 500 khách hàng ẩn danh (`NCR_AI_005`) giảm từ **60 xuống 25 phút**; tóm tắt phiếu bảo hành (`NCR_AI_001`) giảm từ 40 xuống 18 phút và soạn nháp truyền thông (`NCR_AI_002`) giảm từ 45 xuống 20 phút dưới sự biên tập của `CSKH Intern` và `Marketing Intern`.
- **Cấp độ 2:** Trích xuất hóa đơn nhà cung cấp từ ảnh chụp tại phòng Kế toán Nội bộ (`NCR_AI_003`) giảm từ **55 xuống 24 phút**, giúp `Junior` Kế toán tập trung kiểm dò đơn giá trên Google Sheets.
- **Cấp độ 3:** Toàn bộ 40 đầu việc tư vấn thuốc kê đơn (`NCR_AI_004`) và duyệt hoàn tiền ngoại lệ (`NCR_AI_006`) giữ nguyên 100% thời gian thẩm định của dược sĩ và quản lý (`0` phút cắt giảm).

Tổng quỹ thời gian giảm từ **5.300 xuống 3.040 phút**, tiết kiệm **2.260 phút/tuần** (**42,6%**) mà vẫn giữ vững an toàn y tế và tài chính.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bốn nhóm ứng dụng chính</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Soạn thảo nội dung, Tóm tắt văn bản, Trích xuất - phân loại dữ liệu phi cấu trúc và Hỗ trợ tra cứu SOP - học tập nội bộ.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Ba cấp Human-in-the-Loop</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Cấp 1 (biên tập bản nháp & gom nhóm khảo sát), Cấp 2 (đối chiếu số liệu chứng từ gốc) và Cấp 3 (con người quyết định 100%).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Liêm chính học thuật</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Dùng AI để học sâu và gợi ý dàn ý, không nộp bài sao chép thụ động hoặc đưa nguồn trích dẫn chưa tự mở đọc kiểm chứng.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi phân loại đầu việc cho AI hỗ trợ, người mới thực tập cần tránh lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Đánh đồng gom nhóm khảo sát định tính (Cấp độ 1 chỉ cần biên tập chủ đề) với trích xuất số tiền hóa đơn kế toán (Cấp độ 2 phải đối chiếu khớp từng chữ số với chứng từ gốc), hoặc chủ quan bỏ qua bước kiểm tra sau vài tuần đầu thấy AI chạy trôi chảy.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để duy trì chất lượng ổn định trong học tập và kỳ thực tập, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Gắn nhãn cấp độ HITL cho từng đầu việc trước khi làm, tự mở đọc tài liệu gốc xác thực mọi con số và trích dẫn trong bài tiểu luận, đồng thời khai báo minh bạch phạm vi dùng AI hỗ trợ.</p>
</div>

## 7. Tài liệu tham khảo

1. Davenport, T. H., & Mittal, N. (2023). *All-in on AI: How Smart Companies Win Big with Artificial Intelligence*. Harvard Business Review Press.
2. McKinsey & Company. (2023). *The Economic Potential of Generative AI: The Next Productivity Frontier*. McKinsey Global Institute.
3. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
4. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
