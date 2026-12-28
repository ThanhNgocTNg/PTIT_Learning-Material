# Lesson 1: Tổng quan về AI và Generative AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ mối quan hệ bao hàm giữa <dfn title="Lĩnh vực khoa học máy tính xây dựng hệ thống phân loại, dự báo, nhận diện mẫu hoặc xử lý ngôn ngữ từ dữ liệu.">Trí tuệ nhân tạo (AI)</dfn>, <dfn title="Nhánh của AI có khả năng tạo mới văn bản, hình ảnh, âm thanh hoặc mã lệnh dựa trên phân phối xác suất học từ dữ liệu.">AI tạo sinh (Generative AI)</dfn> và <dfn title="Mô hình học sâu huấn luyện trên kho văn bản quy mô lớn để xử lý ngữ cảnh và sinh ngôn ngữ tự nhiên.">Mô hình ngôn ngữ lớn (LLM)</dfn>.
- Giải thích cơ chế vận hành của LLM qua ba bước: tách từ theo bộ tách từ, liên kết ngữ nghĩa trong cửa sổ ngữ cảnh và lấy mẫu theo phân phối xác suất.
- Nhận diện thế mạnh cùng bốn giới hạn cốt lõi của AI tạo sinh: ảo giác thông tin, ngưỡng cắt tri thức, thiên kiến dữ liệu và bản quyền nội dung.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Bài mở đầu AI101 giúp bạn hiểu cơ chế vận hành bên trong của Google Gemini và ChatGPT. Nắm rõ lý do cùng một câu hỏi có thể sinh các câu trả lời khác nhau và vì sao AI đôi khi tự suy diễn dữ kiện là nền tảng cho kỹ thuật thiết kế câu lệnh ở các buổi tiếp theo.</p>
</div>

## 2. NovaCare Retail và bài toán nhận diện ranh giới năng lực của AI tạo sinh

Tại doanh nghiệp bán lẻ giả định **NovaCare Retail** (vận hành chuỗi thiết bị số **NovaTech** và **Nhà thuốc Bình An**), nhóm chuyển đổi số tiếp nhận các bạn `Business Analyst Intern` và `Operations Intern` rà soát **120 đầu việc** trong tệp `novacare_ai_usecases_audit.csv`.

```mermaid
flowchart LR
    A["Khảo sát 120 đầu việc tại NovaCare Retail"] --> B["Thái cực 1: Ngại dùng AI cho tác vụ tóm tắt văn bản an toàn"]
    A --> C["Thái cực 2: Đề xuất để AI tự tư vấn liều thuốc kê đơn"]
    B --> D["Tốn nhiều thời gian xử lý thủ công lặp lại"]
    C --> E["Rủi ro sai lệch chuyên môn y tế và trách nhiệm pháp lý"]
```

Khảo sát ghi nhận hai xu hướng trái ngược: một số nhân viên ngại dùng AI ngay cả khi tóm tắt phản hồi bảo hành đã khử định danh (`NCR_AI_001`) hay viết nháp bài truyền thông tựu trường (`NCR_AI_002`); ngược lại, vài nhân sự mới tin AI luôn đúng như bách khoa toàn thư nên đề xuất để AI tự soạn hướng dẫn liều uống thuốc huyết áp gửi người bệnh cao tuổi (`NCR_AI_004`). Vậy LLM tạo ra câu chữ bằng cơ chế nào, và đâu là giới hạn giúp một `Intern` hay `Junior` biết việc nào nên giao AI hỗ trợ, việc nào con người phải trực tiếp quyết định?

*Ghi chú: NovaCare Retail (NovaTech, Nhà thuốc Bình An) là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bản chất, cơ chế sinh ngôn ngữ theo xác suất và giới hạn của AI tạo sinh

Nhiều sai sót khi dùng AI xuất phát từ chỗ hình dung LLM như phần mềm tra cứu cơ sở dữ liệu cố định. Thực tế, cả sự linh hoạt ngôn từ lẫn nguy cơ thông tin sai lệch đều bắt nguồn từ bản chất xác suất.

### 3.1. Phân biệt Trí tuệ nhân tạo (AI), AI tạo sinh (Generative AI) và Mô hình ngôn ngữ lớn (LLM)

Ba khái niệm có quan hệ tập hợp lồng nhau từ rộng đến hẹp:
- **Trí tuệ nhân tạo (AI):** Lĩnh vực rộng nhất gồm mọi hệ thống máy tính phân tích, phân loại, dự báo hoặc hỗ trợ quyết định. Trong kinh doanh, <dfn title="Nhánh AI phân tích dữ liệu lịch sử dạng bảng để dự báo con số hoặc gắn nhãn phân loại mà không sinh nội dung mới.">AI phân tích truyền thống (Analytical AI)</dfn> dùng để dự báo tồn kho, phát hiện giao dịch bất thường hoặc chấm điểm tín dụng.
- **AI tạo sinh (Generative AI):** Nhánh con của AI tạo ra nội dung mới (văn bản, hình ảnh, âm thanh, mã lệnh) dựa trên quy luật học từ dữ liệu huấn luyện.
- **Mô hình ngôn ngữ lớn (LLM):** Dòng mô hình trọng tâm của AI tạo sinh chuyên xử lý và sinh ngôn ngữ tự nhiên (Gemini, GPT, Claude), xây dựng trên kiến trúc Transformer (Vaswani et al., 2017).

### 3.2. Nguyên lý hoạt động cơ bản của Mô hình ngôn ngữ lớn (LLM)

Khi nhận câu hỏi, LLM không mở ổ cứng chép lại đoạn văn có sẵn mà vận hành qua ba bước nối tiếp:
1. **Tách văn bản thành đơn vị từ (<dfn title="Quá trình bộ tách từ chia chuỗi văn bản đầu vào thành các mảnh từ hoặc cụm ký tự cơ bản gọi là token để quy đổi sang dạng số.">Tokenization</dfn>):** Bộ tách từ (*Tokenizer*) chia văn bản thành các `token` (từ đơn, âm tiết, mảnh từ hoặc dấu câu). Số token của một câu tiếng Việt không cố định mà phụ thuộc trực tiếp vào thuật toán và bộ từ điển của từng bộ tách từ.
2. **Liên kết ngữ nghĩa trong <dfn title="Giới hạn tổng số lượng token tối đa gồm câu lệnh hiện tại, lịch sử trò chuyện và tệp đính kèm mà mô hình theo dõi cùng lúc trong một phiên.">Cửa sổ ngữ cảnh (Context Window)</dfn>:** Chuỗi token đi qua <dfn title="Cơ chế toán học tính trọng số liên kết giữa các token trong câu để xác định từ khóa nào đang chi phối ý nghĩa ngữ cảnh.">Cơ chế chú ý (Attention Mechanism)</dfn>, giúp phân biệt chữ *"đổi mới"* gắn với *"laptop trong 30 ngày"* hay *"chương trình khuyến mãi"*.
3. **Dự đoán phân phối xác suất và lấy mẫu từ kế tiếp (<dfn title="Cơ chế mô hình tính phân phối xác suất cho toàn bộ từ điển ở bước kế tiếp rồi lấy mẫu chọn một token theo phân phối đó.">Probabilistic Next-Token Sampling</dfn>):** Ở mỗi bước, mô hình tính phân phối xác suất trên tập từ vựng cho vị trí tiếp theo. Thay vì luôn chọn cứng một token xác suất cao nhất (chỉ xảy ra khi khóa `temperature = 0`), hệ thống hội thoại mặc định **lấy mẫu theo phân phối xác suất** (qua `temperature`, `top-p`), rồi nối token vừa chọn vào chuỗi để sinh từ kế tiếp.

Cơ chế **lấy mẫu theo phân phối xác suất** giải thích vì sao **cùng một câu lệnh chạy hai lần có thể ra hai câu trả lời khác nhau về diễn đạt hoặc chi tiết**. Kỹ thuật Prompting chính là cách cung cấp bối cảnh và ràng buộc rõ ràng để thu hẹp phân phối xác suất về vùng kết quả tin cậy.

### 3.3. Thế mạnh nổi bật và bốn giới hạn tự nhiên cần kiểm soát

Ở vị trí `Intern` hoặc `Junior`, sinh viên cần cân nhắc song song mặt mạnh và bốn giới hạn cốt lõi của LLM:

<div class="overflow-x-auto">

| Khía cạnh | Khả năng hỗ trợ mạnh của LLM | Giới hạn tự nhiên & Rủi ro cần kiểm soát |
| :--- | :--- | :--- |
| **1. Ngôn ngữ & Cấu trúc** | Biên tập mạch lạc, chuyển đổi nhanh giữa đoạn văn, danh sách và bảng biểu. | Câu chữ trôi chảy không bảo chứng sự thật; dễ che khuất lỗi số liệu dưới giọng văn tự tin. |
| **2. Độ xác thực thông tin** | Tóm tắt, phân nhóm tốt tài liệu đính kèm trực tiếp trong câu lệnh. | Dễ sinh **Ảo giác thông tin (Hallucination)** khi thiếu nguồn hoặc vướng **Ngưỡng cắt tri thức (Knowledge Cutoff)**. |
| **3. Tính khách quan xã hội** | Gợi ý nhanh nhiều góc tiếp cận cho bài truyền thông hoặc kịch bản giao tiếp. | Tiềm ẩn **Thiên kiến (AI Bias)** phản ánh mất cân bằng giới tính, vùng miền, nghề nghiệp trong dữ liệu huấn luyện. |
| **4. Pháp lý & Bản quyền** | Hỗ trợ lên dàn ý, phác thảo nháp và rà soát lỗi diễn đạt. | Nội dung do AI sinh thuần túy không mặc nhiên được bảo hộ quyền tác giả độc quyền; AI không chịu trách nhiệm pháp lý. |

</div>

- **<dfn title="Hiện tượng mô hình AI sinh câu trả lời trôi chảy nhưng chứa số liệu, trích dẫn hoặc quy định không có thật.">Ảo giác thông tin (Hallucination)</dfn> & <dfn title="Mốc thời gian kết thúc dữ liệu huấn luyện gốc, khiến mô hình không tự biết sự kiện mới hay quy chế nội bộ riêng nếu không được cung cấp.">Ngưỡng cắt tri thức (Knowledge Cutoff)</dfn>:** Thiếu quy chế đính kèm, mô hình dễ ghép ra mức phí hoặc tài liệu không tồn tại.
- **<dfn title="Sự thiên lệch có hệ thống trong đầu ra AI do dữ liệu huấn luyện mang sẵn định kiến xã hội, giới tính hoặc thiếu đại diện vùng miền.">Thiên kiến dữ liệu (AI Bias)</dfn> & Bản quyền:** Đầu ra AI có thể lặp lại định kiến hoặc gần ngữ liệu có bản quyền; cần tự biên tập, rà soát công bằng văn hóa và không sao chép nguyên bản để mạo nhận tác phẩm độc lập.

## 4. Phân định tác vụ an toàn và tác vụ rủi ro cao tại NovaCare Retail

Trong vai `Business Analyst Intern` tại NovaCare Retail, bạn áp dụng nguyên lý xác suất và bảng 4 giới hạn để phân loại các đầu việc mẫu trong `novacare_ai_usecases_audit.csv`:

<div class="overflow-x-auto">

| Mã tác vụ | Đầu việc tại NovaCare Retail | Phòng ban | Mức rủi ro | Khuyến nghị thực thi cho `Intern` / `Junior` |
| :--- | :--- | :--- | :--- | :--- |
| `NCR_AI_001` | Tóm tắt lịch sử phản hồi bảo hành đã khử định danh | CSKH NovaTech | Thấp | AI tạo bản nháp; `CSKH Intern` đọc kiểm tra trước ca trực. |
| `NCR_AI_002` | Soạn bản nháp bài truyền thông khuyến mãi tựu trường | Marketing Bán lẻ | Thấp | AI gợi ý 3 tiêu đề; `Marketing Intern` rà soát thể lệ, thiên kiến và bản quyền. |
| `NCR_AI_003` | Trích xuất thông tin hóa đơn nhà cung cấp từ ảnh chụp | Kế toán Nội bộ | Trung bình | AI tách bảng nháp; `Junior` Kế toán đối chiếu từng số với chứng từ gốc. |
| `NCR_AI_004` | Tư vấn liều dùng thuốc kê đơn cho người bệnh cao tuổi | Nhà thuốc Bình An | Cao – Y tế | Cấm AI tự sinh chỉ định y khoa; dược sĩ có chứng chỉ hành nghề tư vấn 100%. |

</div>

Phân loại đúng cơ chế giúp nhóm `Intern` khai thác tốc độ ngôn ngữ ở `NCR_AI_001`, `NCR_AI_002` và ngăn chặn rủi ro dùng mô hình xác suất vào tư vấn thuốc kê đơn tại Nhà thuốc Bình An.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Phân tầng AI - GenAI - LLM</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">AI gồm cả AI phân tích số liệu và AI tạo sinh; LLM là dòng AI tạo sinh chuyên xử lý và sinh ngôn ngữ tự nhiên.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Lấy mẫu theo xác suất</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">LLM tách token theo bộ tách từ, liên kết ngữ cảnh và lấy mẫu theo phân phối xác suất nên đầu ra có độ biến thiên tự nhiên.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bốn giới hạn cốt lõi</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kiểm soát chặt ảo giác thông tin, ngưỡng cắt tri thức, thiên kiến dữ liệu (AI Bias) và ranh giới bản quyền/pháp lý.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi sử dụng công cụ AI tạo sinh lần đầu, người học cần lưu ý lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Đánh đồng câu văn trôi chảy với độ chính xác thực tế, hoặc tưởng phần mềm lỗi khi cùng một câu lệnh chạy hai lần ra câu chữ khác nhau; sao chép nguyên bản nháp truyền thông mà không kiểm tra định kiến giới tính, vùng miền và bản quyền.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để khai thác LLM an toàn và đúng bản chất xác suất, giải pháp khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Đính kèm dữ kiện nguồn khi hỏi quy định cụ thể, khóa độ biến thiên lấy mẫu bằng ràng buộc rõ ràng, và biên tập kiểm chứng 100% số liệu, thiên kiến cũng như bản quyền trước khi sử dụng.</p>
</div>

## 7. Tài liệu tham khảo

1. Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623.
2. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
3. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
4. Vaswani, A., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems (NeurIPS)*, 30, 5998–6008.
