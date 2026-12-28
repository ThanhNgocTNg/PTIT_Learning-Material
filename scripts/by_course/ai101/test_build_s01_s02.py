import sys
import os
import re

from audit_against_feedback_report import find_forbidden_words, check_scope_leakage, EMOJI_RE

def audit_single_reading(txt, rel, s_num):
    issues = []
    fw = find_forbidden_words(txt)
    if fw:
        issues.append(f"forbidden words: {fw}")
    if EMOJI_RE.search(txt):
        issues.append("contains Unicode emoji")
    check_scope_leakage(txt, s_num, rel, issues)

    m_sec2 = re.search(r"## 2\..*?(?=^## 3\.)", txt, flags=re.S | re.M)
    if not m_sec2:
        issues.append("missing ## 2. or ## 3.")
    else:
        sec2 = m_sec2.group(0)
        if "```mermaid" not in sec2 and "<svg" not in sec2:
            issues.append("sec2 missing diagram")
        sec2_clean = re.sub(r"\*Ghi chú:.*?\*", "", sec2).strip()
        if not sec2_clean.endswith("?"):
            issues.append(f"sec2 not ending in ?: {sec2_clean[-40:]!r}")

    no_code = re.sub(r"```.*?```", " ", txt, flags=re.S)
    plain = re.sub(r"<[^>]+>", " ", no_code)
    wc = len(plain.split())
    if not (1200 <= wc <= 1800):
        issues.append(f"wc={wc} outside [1200, 1800]")

    m_sec3 = re.search(r"## 3\..*?(?=^## 4\.)", txt, flags=re.S | re.M)
    total_dfn = len(re.findall(r"<dfn\b", txt))
    sec3_dfn = len(re.findall(r"<dfn\b", m_sec3.group(0))) if m_sec3 else 0
    if total_dfn < 6 or sec3_dfn < 4:
        issues.append(f"dfn insufficient total={total_dfn}, sec3={sec3_dfn}")

    p5 = txt.find("## 5. Tổng kết")
    p6 = txt.find("## 6. Lưu ý")
    if p5 == -1 or p6 == -1 or p5 > p6:
        issues.append("## 5. Tổng kết must be BEFORE ## 6. Lưu ý")

    if "AI101_S02_L01_Reading.md" in rel:
        m_kn = re.search(r"KẾT NỐI BÀI HỌC.*?</div>", txt, flags=re.S)
        if not m_kn or "Session 01" not in m_kn.group(0):
            issues.append("S02_L01 missing Session 01 in recap")

    return wc, issues

def dfn(term: str, desc: str) -> str:
    return f'<dfn title="{desc}">{term}</dfn>'

def md_table(table_md: str) -> str:
    return f'<div class="overflow-x-auto">\n\n{table_md.strip()}\n\n</div>'

def conn_box(text: str) -> str:
    return f"""<div style="background: #F8FAFC; border-left: 4px solid #3B82F6; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.6; font-size: 13.5px;">{text.strip()}</p>
</div>"""

s01_l01_text = f"""# Lesson 1: Tổng quan về AI và Generative AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ mối quan hệ bao hàm giữa {dfn("Trí tuệ nhân tạo (AI)", "Lĩnh vực khoa học máy tính xây dựng các hệ thống mô phỏng năng lực nhận thức, phân loại và dự báo của con người.")}, {dfn("AI tạo sinh (Generative AI)", "Nhánh của AI có khả năng tổng hợp mới văn bản, hình ảnh, âm thanh hoặc bảng biểu dựa trên phân phối xác suất học được.")} và {dfn("Mô hình ngôn ngữ lớn (LLM)", "Mô hình học sâu huấn luyện trên kho văn bản quy mô lớn để đọc hiểu ngữ cảnh và sinh ngôn ngữ tự nhiên.")}.
- Giải thích nguyên lý vận hành cốt lõi của Mô hình ngôn ngữ lớn qua cơ chế tách đơn vị từ, cửa sổ ngữ cảnh và dự đoán từ tiếp theo theo xác suất.
- Đánh giá khách quan các khả năng vượt trội và giới hạn tự nhiên của AI tạo sinh trong hoạt động doanh nghiệp bán lẻ.

{conn_box("Trước khi thiết kế câu lệnh hay trợ lý chuyên biệt ở các buổi sau, bài học mở đầu này giúp bạn nắm vững nguyên lý vận hành bên trong của LLM để khai thác đúng năng lực công nghệ và kiểm soát triệt để rủi ro sai lệch.")}

## 2. FPT Retail và bài toán nhận diện đúng năng lực của AI tạo sinh trên chuỗi bán lẻ

Trong giai đoạn 2024–2025, Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail) vận hành song song hai chuỗi bán lẻ quy mô lớn là FPT Shop và hệ thống Nhà thuốc Long Châu. Đầu năm 2025, Ban Chuyển đổi số thực hiện khảo sát nhanh trên **120 đầu việc nghiệp vụ** (tệp `fpt_retail_ai_usecases_audit.csv`) nhằm chuẩn bị lộ trình ứng dụng AI cho khối văn phòng và vận hành chuỗi điểm bán.

```mermaid
flowchart LR
    A["Khảo sát 120 tác vụ tại FPT Retail"] --> B["Xu hướng 1: E ngại dùng AI cho việc tóm tắt văn bản an toàn"]
    A --> C["Xu hướng 2: Giao phó việc tư vấn liều thuốc kê đơn cho AI"]
    B --> D["Lãng phí thời gian xử lý thủ công"]
    C --> E["Rủi ro sai lệch chuyên môn y tế và tài chính"]
```

Kết quả khảo sát cho thấy hai thái cực trái ngược: nhiều nhân viên e ngại không dám dùng AI cho các tác vụ an toàn như tóm tắt lịch sử phản hồi khách hàng đã ẩn danh (`FPT_AI_001`), trong khi một số nhân sự mới lại xem công cụ trò chuyện AI như bộ bách khoa chính xác tuyệt đối, thậm chí đề xuất để AI tự soạn hướng dẫn liều dùng thuốc kê đơn cho người cao tuổi (`FPT_AI_004`). Vậy các mô hình AI tạo sinh thực sự hoạt động dựa trên nguyên lý nào bên trong, và đâu là ranh giới năng lực quyết định công việc nào phù hợp hay không phù hợp để giao cho máy?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bản chất, nguyên lý vận hành và giới hạn của AI tạo sinh

Sự lúng túng trong ứng dụng AI bắt nguồn từ việc thiếu hiểu biết về cơ chế toán học bên trong mô hình. Khi xem LLM như một kho chân lý tuyệt đối, tổ chức đối mặt với rủi ro thông tin tự suy diễn sai lệch gây tổn hại pháp lý và uy tín.

### 3.1. Phân biệt Trí tuệ nhân tạo (AI), AI tạo sinh (Generative AI) và Mô hình ngôn ngữ lớn (LLM)

Mối quan hệ giữa ba khái niệm được phân tầng thu hẹp dần:
- **Trí tuệ nhân tạo (AI):** Hệ thống mô phỏng năng lực nhận thức của con người. {dfn("AI phân tích truyền thống (Analytical AI)", "Hệ thống AI quan sát dữ liệu lịch sử để đưa ra nhãn phân loại hoặc con số dự báo định lượng.")} tập trung xử lý dự báo từ dữ liệu lịch sử dạng bảng.
- **AI tạo sinh (Generative AI):** Phân nhánh sáng tạo nội dung mới (văn bản, hình ảnh, mã nguồn) dựa trên phân phối xác suất học được.
- **Mô hình ngôn ngữ lớn (LLM):** Công nghệ chủ lực của AI tạo sinh chuyên về ngôn ngữ tự nhiên. LLM được xây dựng trên mạng nơ-ron sâu với hàng chục tỷ tham số, tiếp nhận ngữ cảnh và sinh văn bản tự nhiên mạch lạc.

### 3.2. Nguyên lý hoạt động cơ bản của Mô hình ngôn ngữ lớn (LLM)

Mô hình ngôn ngữ lớn vận hành qua chuỗi 3 công đoạn xử lý xác suất:
1. **Tách đơn vị từ ({dfn("Tokenization", "Quá trình chia nhỏ câu chữ đầu vào thành các mảnh ký tự cơ bản gọi là Token để mô hình xử lý.")}):** Văn bản đầu vào được phân rã thành các chuỗi ký tự cơ bản (Token). Trong tiếng Việt, một từ phức có thể được chia thành 1 đến 3 token.
2. **Xử lý trong {dfn("Cửa sổ ngữ cảnh (Context Window)", "Giới hạn tổng số lượng token tối đa gồm câu lệnh mới, lịch sử hội thoại và tài liệu đính kèm mà mô hình ghi nhớ cùng lúc trong một phiên làm việc.")}:** Mô hình đưa toàn bộ token vào bộ nhớ làm việc. Thông qua {dfn("Cơ chế chú ý (Attention Mechanism)", "Kỹ thuật mạng nơ-ron đánh giá trọng số liên kết ngữ nghĩa giữa các từ đứng cách xa nhau trong văn bản.")}, mô hình tính toán mối liên hệ ngữ nghĩa giữa các từ để xác định trọng tâm.
3. **Dự đoán từ tiếp theo ({dfn("Next-Token Prediction", "Nguyên lý tính phân phối xác suất trên bộ từ điển để chọn đơn vị từ tiếp theo phù hợp nhất với chuỗi ngữ cảnh đứng trước.")}):** Mô hình tính toán phân phối xác suất để chọn ra token tiếp theo có khả năng xuất hiện cao nhất dựa trên chuỗi từ đứng trước.

### 3.3. Khả năng vượt trội và những giới hạn cốt lõi của AI tạo sinh

Việc ứng dụng AI đòi hỏi nhà quản trị nắm chắc thế mạnh và điểm yếu cố hữu:

{md_table("""
| Miền năng lực | Điểm mạnh vượt trội | Giới hạn cố hữu và Rủi ro |
| :--- | :--- | :--- |
| **Biên tập ngôn ngữ** | Diễn đạt mượt mà, chuyển đổi linh hoạt văn phong thương mại. | Thiếu tư duy phản biện; dễ bị ảnh hưởng bởi thiên kiến ngữ liệu. |
| **Tổng hợp & Cấu trúc** | Đọc hiểu và tóm tắt nhanh báo cáo, trích xuất dữ liệu dạng bảng. | Dễ bỏ sót điều kiện ràng buộc ngầm nếu câu lệnh thiếu cấu trúc. |
| **Độ tin cậy sự thật** | Giải thích sắc bén các khung lý thuyết kinh doanh phổ quát. | Dễ tự suy diễn số liệu và trích dẫn quy định không có thật. |
| **Cập nhật & Trách nhiệm** | Tối ưu logic công thức và gợi ý ý tưởng truyền thông phong phú. | Không tự cập nhật biến động sau ngày cắt tri thức; không chịu trách nhiệm pháp lý. |
""")}

Trong các giới hạn trên, nguy hiểm nhất là {dfn("Ảo giác thông tin (Hallucination)", "Hiện tượng mô hình AI sinh ra câu trả lời mạch lạc về ngôn từ nhưng chứa số liệu, quy định hoặc trích dẫn tự suy diễn không có thật.")}. Vì LLM chỉ tối ưu xác suất ngôn từ trôi chảy, mô hình có thể tự tin khẳng định một chính sách giảm giá hoặc phác đồ dùng thuốc hoàn toàn không có thật nếu thiếu tài liệu neo bám. Ngoài ra, {dfn("Ngưỡng cắt tri thức (Knowledge Cutoff)", "Mốc thời gian kết thúc tập dữ liệu huấn luyện gốc của mô hình, khiến mô hình không tự biết các sự kiện nội bộ hoặc biến động mới nếu không được cung cấp thêm.")} khiến mô hình không thể tự biết các quy định nội bộ mới phát sinh nếu người dùng không cung cấp bổ sung.

### 3.4. Quy trình chung đánh giá mức độ phù hợp của tác vụ trước khi dùng LLM

Nhân viên áp dụng quy trình 4 bước chuẩn mực trước khi giao việc cho AI:
1. **Bước 1 – Xác định bản chất đầu ra:** Phân biệt rõ tác vụ ngôn từ sáng tạo hay tác vụ đòi hỏi chính xác 100% dữ kiện số học hoặc y khoa.
2. **Bước 2 – Đánh giá ngưỡng chịu rủi ro:** Nếu sai sót gây tổn hại sức khỏe hoặc vi phạm pháp lý tài chính, bắt buộc con người giữ quyền quyết định.
3. **Bước 3 – Chuẩn bị dữ liệu căn cứ:** Thu thập văn bản quy chế chính thức đính kèm vào phiên làm việc để neo bám tri thức cho AI.
4. **Bước 4 – Thiết lập điểm chốt duyệt:** Chỉ định rõ nhân sự chuyên môn chịu trách nhiệm giải trình cuối cùng trước khi phản hồi được gửi đi.

## 4. Chuẩn hóa nhận thức và khoanh vùng rủi ro ảo giác thông tin tại FPT Retail

Trở lại tình huống thực tế tại FPT Retail, việc phân tích tệp `fpt_retail_ai_usecases_audit.csv` giúp phân định ranh giới ứng dụng cụ thể:

{md_table("""
| Mã tác vụ | Tên công việc thực tế | Bộ phận | Rủi ro suy diễn sai | Cơ chế quản trị bắt buộc |
| :--- | :--- | :--- | :--- | :--- |
| `FPT_AI_001` | Tóm tắt lịch sử phản hồi khiếu nại bảo hành | CSKH FPT Shop | Thấp | AI soạn nháp + Nhân viên duyệt |
| `FPT_AI_003` | Soạn thảo bài truyền thông chương trình khuyến mãi | Marketing Bán lẻ | Trung bình | AI đề xuất ý tưởng + Nhân viên hoàn thiện |
| `FPT_AI_004` | Tư vấn liều dùng thuốc kê đơn cho người cao tuổi | Dược sĩ Long Châu | Rất cao | Con người quyết định 100% (Cấm AI tự động) |
| `FPT_AI_006` | Phê duyệt hoàn tiền ngoài chính sách đổi trả | Vận hành Cửa hàng | Cao | Con người kiểm tra chứng từ và phê duyệt |
""")}

Việc khoanh vùng này giúp FPT Retail tiết kiệm thời gian vận hành cho các tác vụ văn phòng an toàn, đồng thời bảo vệ tuyệt đối an toàn người bệnh tại chuỗi Long Châu.

## 5. Tổng kết

- AI là tập hợp rộng các công nghệ mô phỏng nhận thức con người; Generative AI chuyên sáng tạo nội dung mới; LLM là mô hình chuyên sâu về ngôn ngữ tự nhiên dựa trên mạng nơ-ron học sâu.
- Nguyên lý vận hành cốt lõi của LLM là tách chuỗi ký tự thành token, xử lý ngữ cảnh qua cơ chế chú ý và liên tục dự đoán token tiếp theo có xác suất cao nhất.
- AI tạo sinh vượt trội về biên tập văn phong và cấu trúc thông tin nhưng luôn tiềm ẩn nguy cơ ảo giác thông tin và giới hạn bởi ngưỡng cắt tri thức.
- Nguyên tắc ứng dụng an toàn trong doanh nghiệp: Luôn neo bám tài liệu căn cứ chính thức, khoanh vùng rủi ro và bắt buộc con người phê duyệt cuối cùng.

## 6. Lưu ý

- **Tuyệt đối không nhầm lẫn giữa sự trôi chảy ngôn từ và tính xác thực của thông tin:** Câu trả lời mạch lạc, văn phong tự tin của AI không đồng nghĩa với việc thông tin đó đúng sự thật.
- **Không nhập dữ liệu định danh cá nhân (PII) hoặc bí mật kinh doanh lên công cụ AI công cộng:** Mọi văn bản chứa số điện thoại, bệnh án, số tài khoản phải được ẩn danh hóa trước khi xử lý.
- **Tuân thủ nguyên tắc Con người giữ quyền kiểm soát (Human-in-the-loop):** Con người luôn là chủ thể chịu trách nhiệm pháp lý và đạo đức duy nhất đối với mọi sản phẩm đầu ra do AI hỗ trợ.

## 7. Tài liệu tham khảo

- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
- Vaswani, A., et al. (2017). Attention Is All You Need. *Advances in Neural Information Processing Systems (NeurIPS 2017)*, 30, 5998–6008.
"""

wc, issues = audit_single_reading(s01_l01_text, "AI101_S01_L01_Reading.md", 1)
print(f"S01_L01 Word Count: {wc}")
print(f"Issues: {issues}")
