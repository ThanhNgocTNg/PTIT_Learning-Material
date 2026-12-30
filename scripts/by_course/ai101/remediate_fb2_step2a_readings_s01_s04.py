# -*- coding: utf-8 -*-
"""
remediate_fb2_step2a_readings_s01_s04.py
Tái biên soạn hoàn chỉnh 9 Bài đọc Lý thuyết của Session 01, Session 02 và Session 04
môn AI101 - AI Foundation theo đúng 100% yêu cầu Feedback vòng 2 (1A + 2A + 3A) và chuẩn ptit_reading_builder:
- Dung lượng văn bản thuần (sau khi bóc HTML & Mermaid): 1.300 – 1.780 từ (chuẩn 1.200 – 1.800 từ).
- Doanh nghiệp giả định nhất quán theo Session: NovaCare Retail (S01), UrbanMate (S02), ElectroMart (S04).
- Vai đóng người học: Intern / Junior (giữ nguyên tiếng Anh Intern, Junior theo chỉ đạo của User).
- Giao diện chuẩn: Khối Kết nối bài học, bảng bọc <div class="overflow-x-auto">, Mục 5 Tổng kết dạng Grid 3 thẻ SVG <h3>,
  Mục 6 Lưu ý dạng Hộp Đỏ (#FEF2F2) & Hộp Xanh (#F0FDF4) <h3> viết riêng biệt cho từng bài học, 0 từ cấm, 0 emoji.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/AI101 - AI Foundation")


def count_plain_words(md_text: str) -> int:
    t = re.sub(r"```mermaid.*?```", " ", md_text, flags=re.S)
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[#*|>`_\-\[\]\(\)]", " ", t)
    return len([w for w in t.split() if w.strip()])


def connect_box(text: str) -> str:
    return (
        '<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; '
        'margin: 16px 0; border-radius: 0 10px 10px 0;">\n'
        '  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">'
        "KẾT NỐI BÀI HỌC:</strong>\n"
        f'  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">{text}</p>\n'
        "</div>"
    )


SVG_ICONS = [
    ('<circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle>', "#3B82F6", "#2563EB"),
    ('<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>', "#F59E0B", "#D97706"),
    ('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>', "#10B981", "#059669"),
]


def summary_grid_3(cards: list[tuple[str, str]]) -> str:
    parts = ['<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">']
    for idx, (title, body) in enumerate(cards):
        svg_inner, border_hex, text_hex = SVG_ICONS[idx % 3]
        parts.append(
            f'  <div style="background: #ffffff; border: 2px solid {border_hex}; border-radius: 20px; padding: 18px;">\n'
            f'    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: {text_hex};">\n'
            f'      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">{svg_inner}</svg>\n'
            f'      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">{title}</h3>\n'
            f'    </div>\n'
            f'    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">{body}</p>\n'
            f'  </div>'
        )
    parts.append("</div>")
    return "\n".join(parts)


def luu_y_boxes(risk_title: str, risk_body: str, sol_title: str, sol_body: str) -> str:
    return (
        '<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">\n'
        f'  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">{risk_title}</h3>\n'
        f'  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">{risk_body}</p>\n'
        '</div>\n\n'
        '<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">\n'
        f'  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">{sol_title}</h3>\n'
        f'  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">{sol_body}</p>\n'
        '</div>'
    )


READINGS_S01_S04 = {
    # =========================================================================
    # SESSION 01 - LESSON 01
    # =========================================================================
    "Session 01 - Tổng quan về AI tạo sinh/Bai_Doc/AI101_S01_L01_Reading.md": f"""# Lesson 1: Tổng quan về AI và Generative AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ mối quan hệ bao hàm giữa <dfn title="Lĩnh vực khoa học máy tính xây dựng hệ thống phân loại, dự báo, nhận diện mẫu hoặc xử lý ngôn ngữ từ dữ liệu.">Trí tuệ nhân tạo (AI)</dfn>, <dfn title="Nhánh của AI có khả năng tạo mới văn bản, hình ảnh, âm thanh hoặc mã lệnh dựa trên phân phối xác suất học từ dữ liệu.">AI tạo sinh (Generative AI)</dfn> và <dfn title="Mô hình học sâu huấn luyện trên kho văn bản quy mô lớn để xử lý ngữ cảnh và sinh ngôn ngữ tự nhiên.">Mô hình ngôn ngữ lớn (LLM)</dfn>.
- Giải thích cơ chế vận hành của LLM qua ba bước: tách từ theo bộ tách từ, liên kết ngữ nghĩa trong cửa sổ ngữ cảnh và lấy mẫu theo phân phối xác suất.
- Nhận diện thế mạnh cùng bốn giới hạn cốt lõi của AI tạo sinh: ảo giác thông tin, ngưỡng cắt tri thức, thiên kiến dữ liệu và bản quyền nội dung.

{connect_box("Bài mở đầu AI101 giúp bạn hiểu cơ chế vận hành bên trong của Google Gemini và ChatGPT. Nắm rõ lý do cùng một câu hỏi có thể sinh các câu trả lời khác nhau và vì sao AI đôi khi tự suy diễn dữ kiện là nền tảng cho kỹ thuật thiết kế câu lệnh ở các buổi tiếp theo.")}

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

{summary_grid_3([
    ("Phân tầng AI - GenAI - LLM", "AI gồm cả AI phân tích số liệu và AI tạo sinh; LLM là dòng AI tạo sinh chuyên xử lý và sinh ngôn ngữ tự nhiên."),
    ("Lấy mẫu theo xác suất", "LLM tách token theo bộ tách từ, liên kết ngữ cảnh và lấy mẫu theo phân phối xác suất nên đầu ra có độ biến thiên tự nhiên."),
    ("Bốn giới hạn cốt lõi", "Kiểm soát chặt ảo giác thông tin, ngưỡng cắt tri thức, thiên kiến dữ liệu (AI Bias) và ranh giới bản quyền/pháp lý."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi sử dụng công cụ AI tạo sinh lần đầu, người học cần lưu ý lỗi thường gặp:",
    "Đánh đồng câu văn trôi chảy với độ chính xác thực tế, hoặc tưởng phần mềm lỗi khi cùng một câu lệnh chạy hai lần ra câu chữ khác nhau; sao chép nguyên bản nháp truyền thông mà không kiểm tra định kiến giới tính, vùng miền và bản quyền.",
    "Để khai thác LLM an toàn và đúng bản chất xác suất, giải pháp khắc phục là:",
    "Đính kèm dữ kiện nguồn khi hỏi quy định cụ thể, khóa độ biến thiên lấy mẫu bằng ràng buộc rõ ràng, và biên tập kiểm chứng 100% số liệu, thiên kiến cũng như bản quyền trước khi sử dụng."
)}

## 7. Tài liệu tham khảo

1. Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623.
2. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
3. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
4. Vaswani, A., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems (NeurIPS)*, 30, 5998–6008.
""",

    # =========================================================================
    # SESSION 01 - LESSON 02
    # =========================================================================
    "Session 01 - Tổng quan về AI tạo sinh/Bai_Doc/AI101_S01_L02_Reading.md": f"""# Lesson 2: Ứng dụng AI trong doanh nghiệp

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Trình bày bốn nhóm ứng dụng trọng tâm của AI tạo sinh gồm: soạn thảo nội dung, tóm tắt văn bản, trích xuất – phân loại dữ liệu phi cấu trúc và hỗ trợ tra cứu quy trình – học tập nội bộ.
- Vận dụng bốn tiêu chí sàng lọc đầu việc để nhận biết tác vụ phù hợp giao AI hỗ trợ và tác vụ cần hạn chế tự động hóa.
- Phân định trách nhiệm theo mô hình <dfn title="Nguyên tắc vận hành đặt con người giữ vai trò rà soát, kiểm chứng và chịu trách nhiệm phê duyệt cuối cùng đối với mọi đầu ra do AI hỗ trợ.">Human-in-the-Loop (HITL)</dfn> gắn liền với liêm chính học thuật khi sinh viên dùng AI ở đại học.

{connect_box("Sau khi hiểu cơ chế xác suất và 4 giới hạn của LLM ở Bài 1, Bài 2 giải quyết câu hỏi thực tiễn tại nơi thực tập và trên giảng đường: đâu là 4 nhóm việc AI hỗ trợ hiệu quả nhất và phân tầng kiểm duyệt con người ra sao để vừa tiết kiệm thời gian vừa giữ trọn trách nhiệm cá nhân.")}

## 2. NovaCare Retail và bài toán phân tầng kiểm soát cho 120 đầu việc phòng ban

Tiếp nối khảo sát tại doanh nghiệp giả định **NovaCare Retail**, nhóm `Operations Intern` tổng hợp tệp `novacare_ai_usecases_audit.csv` gồm **120 đầu việc hằng tuần** tại 6 phòng ban của chuỗi NovaTech và Nhà thuốc Bình An, tốn **5.300 phút** thủ công.

```mermaid
flowchart LR
    A["120 đầu việc phòng ban (5.300 phút thủ công)"] --> B["Gom nhóm 500 phiếu khảo sát NCR_AI_005 (60 phút)"]
    A --> C["Trích xuất hóa đơn nhà cung cấp NCR_AI_003 (55 phút)"]
    A --> D["Duyệt hoàn tiền ngoại lệ NCR_AI_006 (35 phút)"]
    B --> E{{"Phân tầng kiểm soát con người như thế nào?"}}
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
    A["Tiếp nhận đầu việc trong phòng ban / học tập"] --> B{{"Đánh giá mức độ rủi ro nếu AI sai số"}}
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

{summary_grid_3([
    ("Bốn nhóm ứng dụng chính", "Soạn thảo nội dung, Tóm tắt văn bản, Trích xuất - phân loại dữ liệu phi cấu trúc và Hỗ trợ tra cứu SOP - học tập nội bộ."),
    ("Ba cấp Human-in-the-Loop", "Cấp 1 (biên tập bản nháp & gom nhóm khảo sát), Cấp 2 (đối chiếu số liệu chứng từ gốc) và Cấp 3 (con người quyết định 100%)."),
    ("Liêm chính học thuật", "Dùng AI để học sâu và gợi ý dàn ý, không nộp bài sao chép thụ động hoặc đưa nguồn trích dẫn chưa tự mở đọc kiểm chứng."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi phân loại đầu việc cho AI hỗ trợ, người mới thực tập cần tránh lỗi thường gặp:",
    "Đánh đồng gom nhóm khảo sát định tính (Cấp độ 1 chỉ cần biên tập chủ đề) với trích xuất số tiền hóa đơn kế toán (Cấp độ 2 phải đối chiếu khớp từng chữ số với chứng từ gốc), hoặc chủ quan bỏ qua bước kiểm tra sau vài tuần đầu thấy AI chạy trôi chảy.",
    "Để duy trì chất lượng ổn định trong học tập và kỳ thực tập, cách khắc phục là:",
    "Gắn nhãn cấp độ HITL cho từng đầu việc trước khi làm, tự mở đọc tài liệu gốc xác thực mọi con số và trích dẫn trong bài tiểu luận, đồng thời khai báo minh bạch phạm vi dùng AI hỗ trợ."
)}

## 7. Tài liệu tham khảo

1. Davenport, T. H., & Mittal, N. (2023). *All-in on AI: How Smart Companies Win Big with Artificial Intelligence*. Harvard Business Review Press.
2. McKinsey & Company. (2023). *The Economic Potential of Generative AI: The Next Productivity Frontier*. McKinsey Global Institute.
3. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
4. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
""",

    # =========================================================================
    # SESSION 01 - LESSON 03
    # =========================================================================
    "Session 01 - Tổng quan về AI tạo sinh/Bai_Doc/AI101_S01_L03_Reading.md": f"""# Lesson 3: Làm quen với Google Gemini

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Thao tác đúng bốn tính năng cốt lõi trên Google Gemini gồm tách phiên (`+ New chat`), đính kèm tệp, kiểm chứng nguồn (`Double-check response`) và xuất dữ liệu sang Google Sheets / Google Docs.
- Vận dụng khả năng <dfn title="Năng lực của mô hình AI tiếp nhận, liên kết và xử lý đồng thời nhiều định dạng đầu vào như văn bản, ảnh chụp chứng từ và tệp PDF/CSV trong cùng một yêu cầu.">Tương tác đa phương thức (Multimodal Interaction)</dfn> gắn với ràng buộc trung thực thị giác.
- Phân biệt rõ **Giả danh hóa (*Pseudonymization*)** với **Ẩn danh hóa (*Anonymization*)** và tuân thủ bảo vệ <dfn title="Thông tin gắn với một cá nhân cụ thể hoặc giúp xác định danh tính người đó như họ tên kèm số điện thoại, CCCD, địa chỉ, hồ sơ y tế, tài khoản ngân hàng.">Dữ liệu cá nhân (PII)</dfn> theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15**.

{connect_box("Hai bài đầu đã trang bị nền tảng về cơ chế xác suất của LLM và mô hình Human-in-the-Loop. Bài 3 đưa bạn thực hành trực tiếp trên Google Gemini — kết hợp kỹ năng xử lý đồng thời văn bản, ảnh chụp, bảng biểu với tuân thủ pháp luật bảo vệ dữ liệu cá nhân ngay từ thao tác tải tệp đầu tiên.")}

## 2. NovaCare Retail và bài toán đọc chứng từ đa định dạng đi đôi với bảo vệ dữ liệu cá nhân

Tuần thực tập thứ hai tại **NovaCare Retail**, một bạn `Operations Intern` rà soát hai nhóm hồ sơ từ `novacare_tickets_pii_drill.csv` và `novacare_supplier_invoices_multimodal_pack.md`: ảnh phiếu giao hàng phụ kiện (`INV_NCR_2026_01`, dòng cáp sạc 100W bị nhòe mực ô đơn giá) và 60 phiếu phản hồi có lẫn số điện thoại, số tài khoản ngân hàng cùng ảnh đơn thuốc huyết áp của khách.

```mermaid
flowchart LR
    A["Hồ sơ đầu vào đa định dạng (Văn bản, Ảnh chụp, PDF/CSV)"] --> B{{"Phân loại dữ liệu cá nhân & bí mật nội bộ"}}
    B -->|"Không chứa PII (Phiếu giao linh kiện)"| C["Tải lên Google Gemini trích xuất & kiểm toán trên Sheets"]
    B -->|"Chứa PII cơ bản (Tên, SĐT trên tin nhắn)"| D["Khử định danh / Giả danh hóa trên bản sao trước khi tải"]
    B -->|"PII nhạy cảm y tế / Mật khẩu nội bộ"| E["Tuyệt đối không tải lên công cụ AI công cộng"]
```

Bạn `Intern` thấy Gemini đọc ảnh và bảng biểu rất nhanh, nhưng băn khoăn: khi ô số trên ảnh hóa đơn bị nhòe mực thì làm sao ngăn AI đoán mò con số, và thao tác thay tên thật khách hàng bằng mã `KH_001` đã được coi là "ẩn danh hoàn toàn" theo pháp luật hiện hành hay chưa?

*Ghi chú: NovaCare Retail và bộ hồ sơ thực hành Session 01 là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Khai thác Google Gemini đa phương thức và pháp luật bảo vệ dữ liệu cá nhân

Thế mạnh của thế hệ trợ lý AI hiện đại là kết hợp trực tiếp chỉ dẫn văn bản với hình ảnh và tệp văn phòng. Tuy nhiên, tải tệp lên đám mây càng thuận tiện thì người dùng càng phải nắm vững giới hạn kiểm chứng và ranh giới pháp lý về dữ liệu cá nhân.

### 3.1. Bốn tính năng làm việc cốt lõi trên giao diện Google Gemini

Tại `https://gemini.google.com`, người học cần thành thạo bốn thao tác nền tảng:
1. **Tách phiên độc lập theo chủ đề (`+ New chat`):** Mở `+ New chat` và đổi tên phiên (`Rename`) khi chuyển đầu việc giúp ngăn <dfn title="Tình trạng quy tắc hoặc dữ liệu của chủ đề cũ nằm trong lịch sử trò chuyện làm nhiễu và sai lệch câu trả lời của chủ đề mới.">Nhiễm chéo ngữ cảnh (Context Contamination)</dfn>.
2. **Đính kèm tệp đa định dạng (`+ Add files`):** Tải từ máy tính (`Upload files`) hoặc Google Drive (`Add from Drive`) các tệp ảnh (`.png`, `.jpg`), tài liệu (`.pdf`, `.docx`, `.md`) và bảng (`.csv`, Sheets).
3. **Chỉnh giọng văn và kiểm chứng nguồn công khai (`Double-check response`):** Dùng `Modify response` để rút gọn văn phong; bấm chữ **`G`** để đối chiếu với Google Search (tô xanh lá khi khớp nguồn web công khai, tô cam khi thiếu nguồn hoặc mâu thuẫn cần kiểm tra lại).
4. **Xuất thẳng sang công cụ văn phòng:** Bấm `Export to Sheets` chuyển bảng sang Google Sheets kiểm tra bằng công thức; chọn `Share & export -> Export to Docs` để xuất báo cáo giữ nguyên định dạng.

### 3.2. Tương tác đa phương thức với văn bản, hình ảnh và tệp tài liệu

Kiến trúc <dfn title="Mô hình AI được huấn luyện để biểu diễn và đối chiếu đồng thời chữ viết, bố cục hình ảnh, biểu đồ và tệp tài liệu trong cùng một không gian ngữ nghĩa.">Đa phương thức gốc (Natively Multimodal)</dfn> của họ mô hình Gemini (Gemini Team, Google, 2024) hỗ trợ ba kịch bản làm việc thiết thực cho sinh viên và `Intern`:
- **Văn bản + Hình ảnh (`Text + Image`):** Tải ảnh phiếu kho, sơ đồ bảng trắng hoặc kệ trưng bày để chuyển thành bảng thông số; luôn gắn **ràng buộc trung thực thị giác** yêu cầu ghi `[Chữ mờ - Cần đối chiếu bản gốc]` ở ô nhòe mực thay vì đoán số.
- **Văn bản + Tài liệu dài (`Text + PDF/DOCX/MD`):** Đính kèm quy chế nhiều trang và yêu cầu tóm tắt kèm trích tên mục hoặc số trang để tra ngược.
- **Đối chiếu đa nguồn (`Cross-Modal Verification`):** Đính kèm ảnh biên bản nhận hàng cùng tệp `.csv` đơn đặt hàng để tìm mã lệch số lượng, rồi xuất sang Google Sheets kiểm tra `Số lượng × Đơn giá`.

### 3.3. Pháp luật bảo vệ dữ liệu cá nhân và phân biệt Giả danh hóa với Ẩn danh hóa

Tại Việt Nam, hành lang pháp lý về dữ liệu cá nhân đã nâng từ Nghị định số `13/2023/NĐ-CP` lên cấp đạo luật với **Luật Bảo vệ dữ liệu cá nhân số `91/2025/QH15`** (thông qua ngày 26/06/2025, **hiệu lực từ `01/01/2026`**). Khi dùng AI công cộng, người học cần phân biệt rõ hai khái niệm kỹ thuật:

- **<dfn title="Kỹ thuật thay thế trường định danh trực tiếp như họ tên, SĐT bằng mã tham chiếu như KH_001 trong khi đơn vị vẫn lưu bảng ánh xạ riêng để đối chiếu ngược khi cần.">Giả danh hóa (Pseudonymization)</dfn>:** Thay `"Trần Hoàng Nam - 0900123456"` bằng `"KH_001"` trên bản sao đưa vào AI trong khi CRM nội bộ vẫn giữ bảng ánh xạ `KH_001 = Trần Hoàng Nam`. Dữ liệu giả danh hóa **chưa phải là ẩn danh hoàn toàn** — nếu nội dung chat còn sót địa chỉ riêng hoặc chi tiết đặc thù thì vẫn có nguy cơ suy luận ngược ra cá nhân.
- **<dfn title="Quá trình loại bỏ hoặc khái quát hóa vĩnh viễn mọi yếu tố định danh trực tiếp lẫn gián tiếp và không lưu bảng ánh xạ, khiến không thể truy ngược danh tính gốc.">Ẩn danh hóa (Anonymization)</dfn>:** Cắt bỏ không thể đảo ngược mọi liên kết định danh trực tiếp lẫn gián tiếp để dữ liệu không còn gắn với cá nhân xác định được nữa.

<div class="overflow-x-auto">

| Phân nhóm dữ liệu | Ví dụ trong học tập và công việc | Quy tắc xử lý bắt buộc trước khi dùng AI công cộng |
| :--- | :--- | :--- |
| **1. Dữ liệu định danh cơ bản** | Họ tên kèm SĐT, email cá nhân, địa chỉ nhà riêng, số CCCD. | **Không tải nguyên bản.** Tạo bản sao, xóa cột định danh hoặc **giả danh hóa** (`KH_001`) kèm quét sạch SĐT/địa chỉ trong văn bản. |
| **2. Dữ liệu cá nhân nhạy cảm** | Đơn thuốc, bệnh án, sao kê ngân hàng, tài chính cá nhân (Luật `91/2025/QH15`). | **Nghiêm cấm tải lên AI công cộng** dưới mọi hình thức văn bản hay ảnh chụp. |
| **3. Bí mật kinh doanh nội bộ** | Biên bản chiết khấu mật, chiến lược giá kỳ tới, hợp đồng độc quyền. | Không đưa lên tài khoản cá nhân công cộng; chỉ thực hành trên dữ liệu mô phỏng hoặc môi trường doanh nghiệp cấp phép. |
| **4. Thông tin xác thực kỹ thuật** | Mật khẩu, mã OTP, khóa `API Key`, đường dẫn quản trị nội bộ. | **Tuyệt đối không nhập** vào khung trò chuyện. |

</div>

### 3.4. Quy trình 3 bước làm sạch dữ liệu và kiểm chứng kép trên Gemini – Sheets

1. **Bước 1 – Tạo bản sao sạch (`File -> Make a copy`):** Trên bản sao `_Clean`, xóa cột `Họ tên`, `SĐT`, `Email`, `STK`; dùng `Ctrl + H` (biểu thức `0[0-9]{{9}}`) che SĐT nằm lẫn trong lời nhắn và che đen góc PII trên ảnh chứng từ.
2. **Bước 2 – Mở `+ New chat` đính kèm tệp sạch:** Đặt tên phiên rõ ràng và cài ràng buộc báo nhãn `[Chữ mờ]` khi ảnh không rõ nét.
3. **Bước 3 – Kiểm chứng kép bằng chữ `G` và Sheets:** Dùng nút `G` cho thông tin công khai và `Export to Sheets` kiểm tra lại phép tính số học.

## 4. Vận dụng xử lý hóa đơn nhòe mực và phân loại PII tại NovaCare Retail

Thực hành trên dữ liệu Session 01 tại NovaCare Retail, bạn `Operations Intern` giải quyết gọn cả hai bài toán:
- Trên phiếu **`INV_NCR_2026_01`**, dòng *Cáp sạc bọc dù 100W* có số lượng `200 sợi`, thành tiền trước thuế `17.000.000 VNĐ`, ô đơn giá nhòe giữa `85.000` và `88.000 VNĐ`. Nhờ ràng buộc trung thực thị giác, Gemini xuất `[Chữ mờ: 85.000 hoặc 88.000]`; xuất sang Sheets tính `=17000000 / 200` xác định đúng đơn giá **`85.000 VNĐ`** để đối chiếu kho.
- Với hồ sơ bảo mật: `RAW_PII_01` được xóa STK, địa chỉ và **giả danh hóa** thành `KH_001` trước khi tóm tắt; còn `RAW_PII_02` (đơn thuốc huyết áp kèm CCCD) và `RAW_PII_03` (biên bản chiết khấu mật kèm mật khẩu) được chặn ngay tại Bước 1, không tải lên AI công cộng.

## 5. Tổng kết

{summary_grid_3([
    ("Không gian Gemini chuẩn", "Tách phiên + New chat theo chủ đề, kết hợp Modify response, nút kiểm chứng G và xuất thẳng sang Google Sheets/Docs."),
    ("Đa phương thức trung thực", "Xử lý đồng thời văn bản, ảnh chụp và PDF/CSV kèm ràng buộc gắn cờ [Chữ mờ] và kiểm toán lại phép tính trên bảng tính."),
    ("Tuân thủ Luật 91/2025/QH15", "Phân biệt Giả danh hóa (KH_001 còn bảng đối chiếu) với Ẩn danh hóa hoàn toàn; cấm tải PII nhạy cảm và mật khẩu lên AI công cộng."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi tải bảng dữ liệu hoặc ảnh chụp lên Google Gemini, cần tránh lỗi thường gặp:",
    "Chỉ xóa cột SĐT ngoài bìa bảng tính mà quên quét cột nội dung tin nhắn tự do (nơi khách hay gõ lại SĐT và số tài khoản), hoặc lầm tưởng nút chữ G kiểm tra được đơn giá hóa đơn nội bộ.",
    "Để đảm bảo an toàn dữ liệu cá nhân và độ chính xác số liệu, cách khắc phục là:",
    "Dùng Ctrl + H quét sạch chuỗi số định danh bên trong nội dung văn bản trên bản sao, che kín vùng PII trên ảnh trước khi tải lên, và dùng công thức Google Sheets kiểm chứng mọi phép tính tiền hàng nội bộ."
)}

## 7. Tài liệu tham khảo

1. Chính phủ. (2023). *Nghị định số 13/2023/NĐ-CP ngày 17/04/2023 về Bảo vệ dữ liệu cá nhân*.
2. Gemini Team, Google. (2024). Gemini: A family of highly capable multimodal models. *arXiv preprint arXiv:2312.11805*.
3. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
4. Quốc hội. (2025). *Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15* (thông qua ngày 26/06/2025, có hiệu lực từ ngày 01/01/2026).
""",

    # =========================================================================
    # SESSION 02 - LESSON 01
    # =========================================================================
    "Session 02 - Tư duy Prompting cơ bản/Bai_Doc/AI101_S02_L01_Reading.md": f"""# Lesson 1: Tư duy giao tiếp với AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được cách LLM dựa vào ngữ cảnh tường minh để thu hẹp phân phối xác suất đầu ra và lý do mô hình tự lấp đầy khoảng trống khi câu lệnh thiếu dữ kiện.
- Phân tích được mối quan hệ nhân quả giữa chất lượng chỉ dẫn đầu vào và sản phẩm đầu ra theo nguyên lý tin học cổ điển <dfn title="Nguyên lý khoa học máy tính cổ điển khẳng định khi dữ liệu hoặc chỉ dẫn đầu vào mơ hồ, thiếu sót hay sai lệch thì kết quả đầu ra tất yếu sai lệch theo.">GIGO (Garbage In, Garbage Out)</dfn>.
- Nhận diện năm nhóm lỗi giao tiếp phổ biến khi viết câu lệnh và áp dụng quy trình tự rà soát trước khi gửi yêu cầu cho AI.

{connect_box("Ở Session 01, bạn đã hiểu rằng LLM sinh văn bản bằng cách lấy mẫu từ kế tiếp theo phân phối xác suất và đã làm quen với Google Gemini. Bước sang Session 02 tại thương hiệu thời trang giả định UrbanMate, chúng ta giải bài toán nền tảng của kỹ năng Prompting: vì sao cùng dùng một công cụ Gemini nhưng có bạn Intern nhận được bản nháp chuẩn xác ngay, còn bạn khác lại nhận về câu trả lời chung chung hoặc trái ngược quy định đổi trả.")}

## 2. UrbanMate và bài toán điểm chất lượng thấp khi gõ câu lệnh cảm tính

Tại thương hiệu thời trang trực tuyến D2C giả định **UrbanMate** (áp dụng chính sách đổi trả tận nơi miễn phí trong 60 ngày), bộ phận Chăm sóc khách hàng tiếp nhận tin nhắn qua 5 kênh gồm `Facebook Inbox`, `Zalo OA`, `Shopee Chat`, `Email CSKH` và `TikTok Shop`, với thời gian cam kết xử lý (SLA) trung bình **9,20 giờ**. Đầu kỳ thực tập, nhóm `CSKH Intern` được sử dụng Google Gemini để hỗ trợ soạn nhanh nội dung phản hồi.

```mermaid
flowchart LR
    A["Tin nhắn khách hàng từ 5 kênh UrbanMate"] --> B["CSKH Intern gõ câu lệnh cụt 3-4 từ"]
    B --> C["Thiếu số ngày mua & thiếu quy chế đổi trả 60 ngày"]
    C --> D["AI tự suy diễn hướng xử lý (Điểm TB 4,20/10)"]
```

Khi các anh chị `QA Junior` chấm kiểm tra **120 yêu cầu** trong tệp `urbanmate_customer_requests_raw.csv`, điểm chất lượng trung bình của các bản nháp sinh từ câu lệnh tự phát ban đầu (`Raw_Prompt_Score_10`) chỉ đạt **4,20/10 điểm**. Nhiều bạn `Intern` chỉ gõ bốn chữ *"Trả lời hỏi size"* (`UBM_REQ_003`, đạt 4,7 điểm) hoặc *"Xử lý áo bung chỉ"* (`UBM_REQ_004`, đạt 3,5 điểm) mà không nêu kênh liên hệ, số ngày nhận hàng hay quy định đổi trả 60 ngày — khiến AI tự suy diễn bảo khách mang áo ra cửa hàng vật lý và tự chịu phí vận chuyển. Vậy AI giải mã yêu cầu của con người như thế nào, và những lỗi giao tiếp cụ thể nào đang làm giảm chất lượng đầu ra?

*Ghi chú: UrbanMate và tệp `urbanmate_customer_requests_raw.csv` là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Cơ chế giải mã ngữ cảnh của AI, nguyên lý GIGO và năm lỗi giao tiếp thường gặp

Rào cản lớn nhất khi người mới chuyển từ thanh tìm kiếm từ khóa sang làm việc với AI tạo sinh là lầm tưởng rằng hệ thống "tự hiểu ngầm" bối cảnh công việc giống như một người bạn cùng nhóm ngồi cạnh mình.

### 3.1. Ngữ cảnh ngầm định của con người so với ngữ cảnh tường minh cho AI

Khi hai thành viên trong cùng nhóm nói *"Soạn giúp mình tin nhắn trả lời ca đổi áo sáng nay nhé"*, cả hai đã chia sẻ sẵn <dfn title="Những quy định nội bộ, đặc điểm mô hình kinh doanh, đối tượng khách hàng và quy ước độ dài mà các thành viên trong cùng nhóm mặc nhiên hiểu với nhau dù không nhắc lại.">Ngữ cảnh ngầm định (Implicit Context)</dfn>: UrbanMate bán thuần trực tuyến không có cửa hàng trưng bày, thời hạn đổi trả là 60 ngày, và tin nhắn chat trên điện thoại cần gói gọn tối đa 90 từ.

Ngược lại, mỗi khi mở `+ New chat`, LLM không hề biết bạn đang làm bài tập môn nào hay thực tập ở công ty nào nếu thông tin đó chưa được viết thành <dfn title="Toàn bộ thông số tình huống, quy định áp dụng, đối tượng nhận tin và giới hạn độ dài được diễn đạt rõ bằng chữ trực tiếp trong câu lệnh.">Ngữ cảnh tường minh (Explicit Context)</dfn>. Khi đọc một <dfn title="Đoạn văn bản đầu vào do người dùng soạn thảo để cung cấp bối cảnh, giao nhiệm vụ và đặt giới hạn trình bày cho mô hình AI.">Câu lệnh (Prompt)</dfn>, mô hình dùng từng điều kiện bạn nêu ra để thu hẹp phân phối xác suất đầu ra. Mọi khoảng trống thông tin bạn bỏ sót (như quên ghi đơn đã mua 75 ngày hoặc quên quy định đồ lót phải nguyên tem hộp) sẽ bị mô hình tự lấp đầy bằng những mẫu trả lời chung phổ biến nhất trên Internet.

```mermaid
flowchart LR
    A["Yêu cầu công việc trong suy nghĩ người dùng"] --> B["Diễn đạt thành Câu lệnh (Prompt)"]
    B --> C{{"Đã chuyển ngữ cảnh ngầm thành tường minh?"}}
    C -->|"Đủ thông số & quy chế"| D["Thu hẹp phân phối xác suất đúng chuẩn nghiệp vụ"]
    C -->|"Sơ lược, bỏ trống điều kiện"| E["Mô hình tự điền khoảng trống theo thông lệ chung trên mạng"]
```

### 3.2. Nguyên lý cổ điển GIGO trong thiết kế câu lệnh

Trong lịch sử khoa học máy tính từ cuối thập niên 1950 (gắn với kỹ sư George Fuechsel tại IBM, và xa hơn là tư tưởng về độ chính xác đầu vào của nhà toán học Charles Babbage từ thế kỷ 19), nguyên lý **GIGO (*Garbage In, Garbage Out* — Đầu vào kém chất lượng tất yếu dẫn đến đầu ra sai lệch)** là quy luật nền tảng của mọi hệ thống xử lý thông tin. Với AI tạo sinh, nguyên lý cổ điển này càng cần được lưu tâm vì LLM luôn viết ra câu chữ mượt mà ngay cả khi đầu vào rất mơ hồ.

Theo ẩn dụ sư phạm của Mollick (2024), bạn hãy hình dung AI như một trợ lý mới nhận việc buổi đầu tiên: tốc độ viết rất nhanh và sẵn sàng làm theo chỉ dẫn, nhưng chưa từng đọc nội quy đơn vị bạn và không tự dừng lại hỏi khi đề bài thiếu dữ kiện. Do đó, <dfn title="Phương pháp thiết kế, cấu trúc hóa và tinh chỉnh câu lệnh đầu vào có hệ thống nhằm dẫn dắt mô hình AI tạo ra kết quả chính xác, đúng mục tiêu.">Thiết kế câu lệnh (Prompt Engineering)</dfn> thực chất là kỹ năng giao việc rõ ràng, đủ căn cứ và biết cải thiện sản phẩm qua <dfn title="Quá trình rà soát bản nháp đầu tiên của AI và gửi chỉ dẫn bổ sung cụ thể để hiệu chỉnh độ dài, bố cục hoặc điều kiện còn thiếu.">Đối thoại tinh chỉnh theo vòng lặp (Iterative Refinement)</dfn>.

### 3.3. Năm nhóm lỗi thường gặp khi giao tiếp với AI trong học tập và công việc

Tổng hợp từ thực tế hướng dẫn sinh viên và nhân sự mới sử dụng AI văn phòng (tham chiếu thêm tài liệu thực hành của Google Workspace, 2024), năm nhóm lỗi giao tiếp phổ biến nhất gồm:

<div class="overflow-x-auto">

| Nhóm lỗi giao tiếp | Biểu hiện thường gặp trong câu lệnh | Hệ quả trực tiếp ở kết quả AI sinh ra |
| :--- | :--- | :--- |
| **1. Câu lệnh cụt kiểu từ khóa tìm kiếm** | Chỉ gõ 3–5 chữ rời rạc như *"Trả lời hỏi size"* hoặc *"Viết bài áo polo"*. | Văn bản sáo rỗng, chung chung, không khớp chất liệu sản phẩm hay nhu cầu thực của khách. |
| **2. Thiếu dữ kiện bối cảnh ca việc** | Không ghi rõ kênh liên hệ, tên mặt hàng, tình trạng nguyên tem và số ngày khách đã nhận hàng. | AI hỏi ngược lại thông tin đã có trên đơn hoặc tư vấn sai quy trình của kênh đó. |
| **3. Bỏ sót ràng buộc chính sách và điều cấm** | Quên nêu mốc đổi trả 60 ngày hoặc không dặn cấm tự hứa tặng mã giảm giá ngoài quy định. | AI hứa đổi hàng miễn phí cho cả đơn quá hạn 75 ngày hoặc tự tạo cam kết đền bù ảo. |
| **4. Không quy định định dạng và độ dài** | Không chốt cần tin nhắn chat tối đa 90 từ chia 3 ý hay bảng tổng hợp 4 cột. | Nhận về bức thư dài hơn 300 từ gây ngợp khi khách đọc trên màn hình điện thoại. |
| **5. Đưa các yêu cầu tự mâu thuẫn nhau** | Vừa bắt giải thích đủ 5 bước thủ tục hóa đơn vừa ép gói trọn trong 1 câu dưới 15 từ. | Gây <dfn title="Tình trạng câu lệnh chứa hai hay nhiều điều kiện đối nghịch nhau khiến mô hình buộc phải bỏ sót hoặc làm méo mó thông tin quan trọng.">Xung đột chỉ dẫn (Instruction Conflict)</dfn>, làm cụt nội dung cốt lõi. |

</div>

### 3.4. Quy trình 3 bước tự kiểm tra câu lệnh trước khi nhấn gửi

1. **Bước 1 – Phép thử đồng nghiệp mới:** Đọc lại câu lệnh và tự hỏi một người bạn chưa biết bối cảnh nội bộ đọc đoạn chữ này có đủ thông số để làm đúng hay chưa.
2. **Bước 2 – Rà soát dữ kiện cứng và điều cấm:** Kiểm tra đã có số ngày mua, tên sản phẩm, điều khoản áp dụng và giới hạn số từ của kênh gửi (`<= 90 từ` cho kênh chat; `130–170 từ` cho email) hay chưa.
3. **Bước 3 – Tinh chỉnh chỉ đích danh:** Khi cần AI sửa bản nháp, chỉ rõ phần cần giữ và điểm cần sửa cụ thể thay vì gõ cảm tính *"Viết lại cho hay hơn"*.

## 4. Chẩn đoán 5 nhóm lỗi trên tập 120 ca CSKH tại UrbanMate

Đối chiếu **120 bản ghi** trong tệp `urbanmate_customer_requests_raw.csv`, nhóm `QA Junior` và `CSKH Intern` tại UrbanMate xác định rõ nguyên nhân kéo điểm câu lệnh thô xuống **4,20/10**:
- **Câu lệnh từ khóa cụt:** Ca `UBM_REQ_003` (`Shopee Chat`) chỉ gõ *"Trả lời hỏi size"* nên AI lấy bảng kích cỡ Âu – Mỹ chung thay vì phom châu Á của *Áo Polo Sợi Cà Phê* (`4,7/10`).
- **Thiếu bối cảnh tình trạng hàng:** Ca `UBM_REQ_006` (*Quần Lót Nam Modal* mua 10 ngày, còn nguyên hộp niêm phong) bỏ sót chi tiết nguyên hộp nên AI trả lời lập lờ (`3,2/10`).
- **Thiếu định dạng & độ dài kênh:** Ca `UBM_REQ_002` (`Zalo OA`) không đặt trần `90 từ` nên AI viết thư dài hơn 320 từ.
- **Quên ràng buộc hạn 60 ngày:** Ca `UBM_REQ_014` (đã nhận hàng **75 ngày**) không nêu mốc 60 ngày khiến AI vẫn hứa cử bưu tá tới đổi miễn phí (`3,6/10`).
- **Xung đột chỉ dẫn:** Ca `UBM_REQ_005` (`TikTok Shop`) vừa bắt nêu đủ thủ tục đăng ký thông tin hóa đơn GTGT vừa giới hạn dưới 15 từ.

Khi khắc phục trọn vẹn 5 nhóm lỗi này bằng khung câu lệnh có cấu trúc ở Bài học 2, điểm chất lượng trung bình toàn tập 120 ca đã tăng từ **4,20/10 lên 8,93/10 điểm**.

## 5. Tổng kết

{summary_grid_3([
    ("Ngữ cảnh tường minh", "LLM không tự biết quy định ngầm của tổ chức; mọi thông số bỏ trống sẽ bị lấp đầy theo xác suất phổ biến trên mạng."),
    ("Nguyên lý cổ điển GIGO", "Chất lượng câu trả lời của AI tỷ lệ thuận trực tiếp với độ rõ ràng, đầy đủ và nhất quán của chỉ dẫn đầu vào."),
    ("Tránh 5 lỗi giao tiếp", "Không gõ từ khóa cụt, không thiếu dữ kiện ca việc, không quên chính sách, không bỏ ngỏ độ dài và không đặt điều kiện tự mâu thuẫn."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi chuyển từ công cụ tìm kiếm sang trò chuyện với AI, người học hay mắc lỗi thường gặp:",
    "Gõ câu lệnh vỏn vẹn vài từ khóa như trên thanh Google Search, hoặc khi thấy bản nháp đầu tiên chưa ưng ý lại gõ tiếp những câu sửa chung chung như 'Sửa lại chuyên nghiệp hơn đi' khiến mô hình đổi văn phong lan man mà vẫn giữ nguyên lỗi sai chính sách.",
    "Để giao tiếp với AI hiệu quả và tiết kiệm số lượt chỉnh sửa, giải pháp khắc phục là:",
    "Viết câu giao việc trọn vẹn có đủ thông số ca việc, quy chế áp dụng và trần độ dài tương xứng với khối lượng ý cần truyền tải; khi cần tinh chỉnh, hãy chỉ đích danh lỗi sai cần sửa (ví dụ: 'Đơn đã 75 ngày vượt mốc 60 ngày nên chuyển sang từ chối lịch sự, giữ tối đa 90 từ')."
)}

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
3. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
""",

    # =========================================================================
    # SESSION 02 - LESSON 02
    # =========================================================================
    "Session 02 - Tư duy Prompting cơ bản/Bai_Doc/AI101_S02_L02_Reading.md": f"""# Lesson 2: Cấu trúc của một Prompt hiệu quả

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được vai trò riêng biệt và sự phối hợp giữa năm thành phần trong khung thiết kế câu lệnh <dfn title="Khung thiết kế câu lệnh gồm 5 thành phần tuần tự: Role (Vai trò), Context (Bối cảnh), Task (Nhiệm vụ), Constraints (Ràng buộc) và Output Format (Định dạng đầu ra).">RCTCO</dfn>.
- Soạn thảo được câu lệnh hoàn chỉnh có Vai trò phù hợp, Bối cảnh bọc bằng dấu phân tách dữ liệu, Nhiệm vụ mở đầu bằng động từ hành động cụ thể, Ràng buộc định lượng và Định dạng đầu ra rõ ràng.
- Thao tác thành thạo kỹ thuật tách khối lệnh (`Shift + Enter`) và chỉnh sửa trực tiếp câu lệnh gốc (`Edit`) trên giao diện Google Gemini.

{connect_box("Bài học 1 đã chỉ ra 5 lỗi giao tiếp khiến điểm phản hồi tự phát tại UrbanMate chỉ đạt 4,20/10. Để một bạn Intern không phải nhớ rời rạc từng lỗi cần tránh trong ca trực bận rộn, Bài học 2 trang bị khung 5 thành phần RCTCO — hoạt động như một bảng kiểm trực quan giúp khóa chặt cả nội dung chính sách lẫn hình thức trình bày ngay từ lượt gửi đầu tiên.")}

## 2. UrbanMate và bài toán đồng bộ chất lượng phản hồi giữa các ca trực đa kênh

Sau đợt rà soát tuần đầu tại thương hiệu thời trang giả định **UrbanMate**, nhóm `QA Junior` nhận thấy lời dặn chung chung *"các bạn nhớ viết prompt kỹ hơn"* không giải quyết được sự chênh lệch chất lượng giữa các ca trực. Đội ngũ `CSKH Intern` luân phiên trực trên 5 kênh có quy chuẩn hiển thị khác hẳn nhau: 4 kênh nhắn tin nhanh (`Facebook Inbox`, `Zalo OA`, `Shopee Chat`, `TikTok Shop`) yêu cầu phản hồi **tối đa 90 từ** để khách đọc trọn trên màn hình điện thoại, còn kênh `Email CSKH` lại cần thư đầy đủ **130 – 170 từ** kèm dòng tiêu đề mã đơn.

```mermaid
flowchart LR
    A["Đội ngũ CSKH Intern trực luân phiên 5 kênh"] --> B["Mỗi cá nhân viết câu lệnh theo thói quen riêng"]
    B --> C["Người quên trần 90 từ kênh chat, người quên hạn đổi 60 ngày"]
    C --> D["Phản hồi thiếu đồng bộ và tốn nhiều lượt biên tập lại"]
```

Khi thiếu một cấu trúc chuẩn, người nhớ gán vai trò lại quên đính kèm hạn đổi 60 ngày, người nhớ chính sách lại quên khóa trần 90 từ cho kênh chat. Vậy một câu lệnh nghiệp vụ hiệu quả cần được lắp ghép từ những khối thành phần nào để mọi thành viên trong nhóm đều tạo ra đầu ra chuẩn xác và nhất quán?

*Ghi chú: UrbanMate và bộ dữ liệu thực hành trong Session 02 là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Khung thiết kế câu lệnh 5 thành phần RCTCO và kỹ thuật thao tác trên Gemini

Một câu lệnh tốt không cần lời lẽ cầu kỳ mà cần cung cấp đủ năm mảnh ghép thông tin giúp mô hình xác định rõ góc nhìn giao tiếp, dữ liệu ca việc, hành động cần thực thi, giới hạn chính sách và khuôn mẫu xuất kết quả.

### 3.1. Vai trò (`Role`) và Bối cảnh (`Context`)

- **<dfn title="Thành phần xác định vị trí công việc, lĩnh vực chuyên môn và thái độ giao tiếp mà người dùng muốn mô hình AI thể hiện khi soạn thảo.">Vai trò (Role)</dfn>:** Thiết lập hệ quy chiếu về ngôn từ, ngôi xưng và phong cách phù hợp đối tượng người đọc (ví dụ: *"Bạn là nhân viên hỗ trợ khách hàng của thương hiệu thời trang trực tuyến UrbanMate, giọng văn lịch sự, rõ ràng và cầu thị"*).
- **<dfn title="Thành phần cung cấp thông số tình huống cụ thể, kênh tiếp nhận và dữ liệu đầu vào đã khử PII của ca việc đang xử lý.">Bối cảnh (Context)</dfn>:** Nêu các dữ kiện thực tế của ca việc (kênh liên hệ, tên sản phẩm, số ngày từ lúc nhận hàng, nội dung khách nhắn). Khi dán văn bản thô của khách vào phần Context, bạn nên bọc dữ liệu trong **<dfn title="Cặp ký hiệu đánh dấu ranh giới như thẻ <data>...</data> hoặc cặp ba dấu nháy đơn '''...''' giúp mô hình phân biệt rạch ròi đâu là chỉ dẫn của bạn và đâu là dữ liệu cần xử lý.">Dấu phân tách dữ liệu (Delimiters)</dfn>** như `<data>...</data>`. Thao tác này ngăn mô hình hiểu nhầm các câu cảm thán hoặc yêu cầu bức xúc bên trong tin nhắn của khách thành mệnh lệnh điều khiển hệ thống.

### 3.2. Nhiệm vụ (`Task`)

**<dfn title="Mệnh lệnh cốt lõi chỉ rõ hành động cụ thể mà mô hình AI phải thực hiện trên dữ liệu bối cảnh để tạo ra sản phẩm mong muốn.">Nhiệm vụ (Task)</dfn>** trả lời trực diện câu hỏi *"Cần AI thực hiện hành động gì?"*. Sinh viên nên mở đầu Task bằng các **động từ hành động rõ nghĩa, kiểm đếm được** như: *Soạn thảo*, *Tóm tắt*, *Trích xuất*, *Phân loại*, *Đối chiếu*, *Chuyển đổi*.

Thay vì viết mơ hồ *"Hãy hỗ trợ khách hàng ca này"*, một câu Task chuẩn sẽ tách rõ các ý cần thực hiện: *"Soạn tin nhắn phản hồi khách hàng gồm: (1) xin lỗi về sự cố bung chỉ gấu áo, (2) xác nhận đơn hàng 28 ngày đủ điều kiện đổi mới tận nơi miễn phí hai chiều, và (3) hỏi khung giờ thuận tiện để bưu tá giao áo mới kết hợp thu hồi áo lỗi"*.

### 3.3. Yêu cầu & Ràng buộc (`Constraints`) và Định dạng đầu ra (`Output Format`)

- **<dfn title="Các quy định giới hạn về nguồn dữ liệu được phép dùng, điều khoản chính sách áp dụng, trần số từ và các cam kết bị cấm.">Ràng buộc (Constraints)</dfn>:** Khóa chặt ranh giới an toàn và độ dài định lượng (ví dụ: *Chỉ áp dụng quy chế đổi trả 60 ngày của UrbanMate; không tự hứa tặng mã giảm giá tiền mặt ngoài quy định; độ dài tối đa 90 từ với kênh chat hoặc 130–170 từ với Email CSKH*).
- **<dfn title="Quy định tường minh về cấu trúc bố cục kết quả trả về như bảng Markdown đặt sẵn tên cột, danh sách đánh số hoặc tin nhắn 3 đoạn.">Định dạng đầu ra (Output Format)</dfn>:** Quy định rõ bố cục kết quả để người dùng sao chép gửi ngay hoặc nhấn `Export to Sheets` mà không mất công chỉnh sửa lại hình thức.

<div class="overflow-x-auto">

| Thành phần RCTCO | Câu hỏi tự kiểm tra | Ví dụ áp dụng chuẩn tại UrbanMate |
| :--- | :--- | :--- |
| **1. Role (Vai trò)** | AI giao tiếp ở vị trí nào, giọng điệu gì? | *"Bạn là nhân viên CSKH thương hiệu thời trang trực tuyến UrbanMate, giọng văn lịch sự, cầu thị."* |
| **2. Context (Bối cảnh)** | Kênh nào, mặt hàng gì, mua bao lâu, khách nhắn gì? | *"Khách nhắn Zalo OA về đơn Quần Short Thể Thao đặt 5 ngày trước bị giao trễ 2 ngày, nội dung đặt trong thẻ `<data>`."* |
| **3. Task (Nhiệm vụ)** | Cần thực hiện chính xác những hành động nào? | *"Soạn tin nhắn xin lỗi sự chậm trễ, báo đang giục đối tác vận chuyển phát gấp và đưa 2 phương án hỗ trợ."* |
| **4. Constraints (Ràng buộc)** | Quy chế nào áp dụng, cấm hứa gì, tối đa bao nhiêu từ? | *"Xưng UrbanMate – bạn; không cam kết voucher tiền mặt ngoài quy chế; độ dài tối đa 90 từ."* |
| **5. Output Format (Định dạng)** | Trình bày mấy đoạn hoặc bảng gồm mấy cột? | *"Chia thành 3 đoạn ngắn trên điện thoại: (1) Xin lỗi & hiện trạng - (2) Hướng xử lý - (3) Câu hỏi xác nhận."* |

</div>

```mermaid
flowchart LR
    R["1. Role: Góc nhìn & giọng văn"] --> C["2. Context: Dữ kiện bọc trong thẻ <data>"]
    C --> T["3. Task: Động từ hành động rõ nghĩa"]
    T --> K["4. Constraints: Chính sách & trần số từ"]
    K --> O["5. Output Format: Bố cục dùng được ngay"]
```

### 3.4. Quy trình 3 bước lắp ráp và chỉnh sửa câu lệnh RCTCO trên Google Gemini

1. **Bước 1 – Tách 5 khối nhãn bằng `Shift + Enter`:** Mở `+ New chat`, gõ 5 nhãn `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng đầu ra]` bằng tổ hợp `Shift + Enter` để xuống dòng sạch sẽ mà không bị gửi lệnh sớm.
2. **Bước 2 – Bọc dữ liệu vào `<data>...</data>` và kiểm tra khớp nối:** Đặt văn bản đã khử PII vào thẻ `<data>`, kiểm tra chắc chắn số ý ở `[Nhiệm vụ]` phù hợp với trần số từ ở `[Ràng buộc]`.
3. **Bước 3 – Sửa trực tiếp tại gốc bằng nút `Edit` (biểu tượng cây bút):** Nếu bản nháp đầu thiếu một ràng buộc nhỏ, hãy bấm biểu tượng **cây bút (`Edit`)** ngay trên câu lệnh gốc để bổ sung điều kiện và nhấn **`Update`**. Cách này giữ luồng hội thoại gọn sạch và tạo ra một câu lệnh hoàn chỉnh để lưu vào sổ tay nhóm.

## 4. Vận dụng khung RCTCO nâng điểm chất lượng từ 4,20 lên 8,93 tại UrbanMate

Áp dụng khung 5 thành phần RCTCO trên tệp `urbanmate_customer_requests_raw.csv`, hiệu quả cải thiện thể hiện rõ ngay tại ca **`UBM_REQ_004`** (*kênh `Email CSKH`, khách báo Áo Thun ActiveCool nhận 28 ngày bị bung chỉ gấu áo 3cm*). Với câu lệnh thô ban đầu (*"Viết email trả lời khách phàn nàn áo bung chỉ"*), bản nháp chỉ đạt **3,5/10 điểm** do AI bảo khách tự mang áo ra cửa hàng — trái hẳn mô hình thuần trực tuyến D2C của UrbanMate.

Khi bạn `CSKH Intern` viết lại đầy đủ 5 khối RCTCO — nạp rõ mốc `28 ngày <= 60 ngày` được đổi mới tận nơi miễn phí hai chiều, cấm hứa thẻ quà tặng ngoài quy chế và khóa bố cục Email 4 phần dài **130 – 170 từ** (hoặc khóa trần **tối đa 90 từ** khi xử lý các ca kênh chat như `UBM_REQ_002` trên `Zalo OA`) — điểm chất lượng ca `UBM_REQ_004` tăng vọt lên **8,8/10 điểm**. Trên toàn bộ 120 bản ghi kiểm thử tại UrbanMate, điểm trung bình tăng từ **4,20/10 lên 8,93/10 điểm**.

## 5. Tổng kết

{summary_grid_3([
    ("Khung 5 mảnh ghép RCTCO", "Role định hình giọng văn; Context nạp dữ kiện; Task giao hành động; Constraints khóa chính sách/độ dài; Output Format chốt bố cục."),
    ("Tách chỉ dẫn và dữ liệu", "Luôn bọc tin nhắn khách hàng hoặc văn bản thô trong cặp thẻ <data>...</data> để tránh nhiễu mệnh lệnh."),
    ("Sửa tại gốc bằng nút Edit", "Dùng Shift + Enter chia 5 khối trực quan và bấm Edit cập nhật câu lệnh gốc để lưu được bản chuẩn dùng lâu dài."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi mới áp dụng khung RCTCO, sinh viên thường gặp lỗi sai phổ biến:",
    "Viết phần Role rất kêu ('Bạn là chuyên gia CSKH 10 năm kinh nghiệm') nhưng lại bỏ trống phần Constraints, lầm tưởng AI gán vai chuyên gia sẽ tự biết chính sách đổi hàng 60 ngày của công ty; hoặc dùng các từ định tính mơ hồ như 'viết ngắn gọn thôi' khiến mỗi lần chạy ra một độ dài khác nhau.",
    "Để khung RCTCO phát huy tối đa hiệu lực kiểm soát đầu ra, cách khắc phục là:",
    "Mọi con số thời hạn chính sách và điều cấm cụ thể phải viết tường minh ở Context/Constraints, lượng hóa mọi yêu cầu độ dài bằng con số đếm được (như 'tối đa 90 từ, chia 3 đoạn ngắn'), và linh hoạt rút gọn còn Task + Output Format khi chỉ tra cứu kiến thức tự học đơn giản."
)}

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
3. OpenAI. (2024). *Prompt Engineering Guide*. OpenAI Platform Documentation.
4. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
""",

    # =========================================================================
    # SESSION 02 - LESSON 03
    # =========================================================================
    "Session 02 - Tư duy Prompting cơ bản/Bai_Doc/AI101_S02_L03_Reading.md": f"""# Lesson 3: Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Áp dụng <dfn title="Cách tiếp cận bắt đầu từ việc xác định rõ sản phẩm đầu ra cuối cùng, người nhận, lời kêu gọi hành động (CTA) và tiêu chí nghiệm thu trước khi chọn dữ liệu đưa vào câu lệnh.">Tư duy ngược từ kết quả đầu ra (Outcome-Backward Thinking)</dfn> để làm rõ đích đến của một yêu cầu công việc thực tế.
- Bóc tách ba lớp thông tin đầu vào cần nạp cho AI gồm: dữ liệu biến thiên của ca việc, quy tắc nghiệp vụ rẽ nhánh (`Nếu – Thì`) và chuẩn mực kênh giao tiếp.
- Thiết kế và kiểm thử <dfn title="Khung câu lệnh chuẩn hóa giữ cố định phần quy chế và định dạng, đồng thời đặt các thông số thay đổi theo từng ca việc thành biến giữ chỗ như [SỐ_NGÀY_MUA] để tái sử dụng nhanh.">Mẫu câu lệnh tham số hóa (Prompt Template)</dfn> trên cả tình huống chuẩn lẫn tình huống biên.

{connect_box("Ở Bài học 2, bạn đã nắm vững 5 thành phần RCTCO. Tuy nhiên ngoài thực tế thực tập, anh chị hướng dẫn sẽ không giao việc sẵn thành 5 mục mà thường chuyển tiếp một tin nhắn dài của khách kèm lời nhắn 'Em kiểm tra quy định rồi soạn phản hồi giúp anh nhé'. Bài học 3 hướng dẫn bạn chuyển hóa yêu cầu công việc đời thường thành mẫu câu lệnh tham số hóa dùng chung cho cả nhóm.")}

## 2. UrbanMate và bài toán đóng gói quy tắc rẽ nhánh thành mẫu câu lệnh dùng chung

Khi áp dụng khung RCTCO cho 120 yêu cầu trong tệp `urbanmate_customer_requests_raw.csv` và sổ tay `urbanmate_messy_ops_policy_notes.md`, nhóm `CSKH Intern` tại **UrbanMate** nhận thấy nếu mỗi đơn hàng lại gõ tay từ đầu cả 5 khối RCTCO thì vẫn mất 8–10 phút/ca, trong khi các yêu cầu lặp lại theo nhóm nhưng rẽ nhánh kết quả rất chặt theo số ngày trên CRM.

```mermaid
flowchart TD
    A["Yêu cầu đổi cỡ / đăng ký hóa đơn GTGT trên CRM UrbanMate"] --> B{{"Đối chiếu số ngày với quy định nội bộ giả định"}}
    B -->|"Đơn đổi áo 28 ngày (UBM_REQ_021 <= 60 ngày)"| C["Đủ điều kiện đổi mới tận nơi miễn phí 2 chiều"]
    B -->|"Đơn đổi áo 75 ngày (UBM_REQ_016 > 60 ngày)"| D["Quá hạn 60 ngày - Từ chối lịch sự, không hứa voucher ảo"]
    B -->|"Đăng ký hóa đơn GTGT đơn sàn (UBM_REQ_005, 010)"| E["Xét mốc 7 ngày khóa sổ đối soát đơn sàn nội bộ UrbanMate"]
```

Chẳng hạn, cùng hỏi đổi cỡ *Áo Thun ActiveCool* trên `Facebook Inbox`, ca `UBM_REQ_021` (**28 ngày**) đủ điều kiện đổi tận nơi miễn phí, còn ca `UBM_REQ_016` (**75 ngày**) đã quá hạn 60 ngày nên phải từ chối lịch sự. Tương tự, với yêu cầu bổ sung thông tin xuất hóa đơn GTGT cho đơn lẻ mua qua `TikTok Shop`, quy định đối soát kế toán nội bộ giả định của UrbanMate tiếp nhận đăng ký tự động trong **07 ngày kể từ ngày đơn giao thành công** (`UBM_REQ_005` ở ngày thứ 6 hợp lệ, còn `UBM_REQ_010` ở ngày thứ 11 đã khóa kỳ đối soát tự động). Làm thế nào để một `Intern` đóng gói các quy tắc rẽ nhánh này thành một mẫu Prompt dùng lại nhiều lần mà vẫn xử lý chuẩn cả ca hợp lệ lẫn ca sát biên?

*Ghi chú: UrbanMate, hạn đổi trả 60 ngày và mốc 7 ngày đối soát hóa đơn đơn sàn nội bộ trên đây đều là tình huống và dữ liệu giả định phục vụ mục đích học tập (không phải thời hạn kê khai của pháp luật thuế).*

## 3. Phương pháp chuyển đổi yêu cầu thực tế thành mẫu câu lệnh tham số hóa

Trước một yêu cầu công việc chứa nhiều chi tiết rời rạc, người thiết kế câu lệnh hiệu quả không bắt đầu bằng việc gõ ngay chữ *"Bạn là..."*, mà đi ngược từ sản phẩm nghiệm thu cuối cùng quay về nguyên liệu đầu vào.

### 3.1. Xác định mục tiêu đầu ra: Lời kêu gọi hành động (`CTA`) và Tiêu chí nghiệm thu

Bước khởi đầu của **Tư duy ngược từ đầu ra (*Outcome-Backward Thinking*)** là chốt rõ hai yếu tố quyết định tính sử dụng thực tế của văn bản:
- **Người tiếp nhận và <dfn title="Câu hướng dẫn hành động tiếp theo cụ thể, dễ thực hiện đặt ở cuối phản hồi giúp người đọc biết ngay bước kế tiếp cần làm gì.">Lời kêu gọi hành động (CTA - Call to Action)</dfn>:** Mỗi nhánh kết quả đòi hỏi một CTA hoàn toàn khác nhau. Với đơn đủ điều kiện đổi cỡ (`<= 60 ngày`), CTA phải là *"Nhờ bạn nhắn lại chiều cao, cân nặng để chọn size mới và xác nhận địa chỉ để UrbanMate đặt lịch bưu tá thu đổi"*; nhưng với đơn đã quá hạn (`75 ngày`), CTA không được hỏi địa chỉ lấy hàng đổi mà chuyển thành *"Nếu bạn cần gợi ý cách bảo quản vải hoặc chọn phom cho đợt mua tới, bạn nhắn mình hỗ trợ ngay nhé"*.
- **Thiết lập <dfn title="Bộ điều kiện kiểm tra định lượng và định tính về độ chính xác chính sách, tính đầy đủ, giọng văn và độ dài mà sản phẩm phải đạt trước khi gửi đi.">Tiêu chí nghiệm thu (Acceptance Criteria)</dfn>:** Liệt kê trước 3–4 tiêu chí "Đạt" của đầu ra. Ví dụ với kênh chat tại UrbanMate: (1) kết luận đúng nhánh *Đủ điều kiện* hay *Quá hạn* theo số ngày nhận hàng; (2) không hứa tặng voucher hay hoàn tiền ngoài quy chế; (3) có câu CTA khớp đúng nhánh kết luận; và (4) tổng độ dài **không vượt quá 90 từ**. Bộ tiêu chí nghiệm thu này sẽ chuyển thẳng thành khối `Constraints` và `Output Format` của mẫu câu lệnh.

### 3.2. Bóc tách ba lớp thông tin đầu vào cần cung cấp cho AI

Sau khi chốt tiêu chí đầu ra, bạn tách yêu cầu công việc thành ba lớp thông tin có tần suất thay đổi khác nhau:

<div class="overflow-x-auto">

| Lớp thông tin đầu vào | Bản chất & Tần suất biến đổi | Minh họa thực tế tại UrbanMate |
| :--- | :--- | :--- |
| **Lớp 1: Dữ liệu ca việc (`Case Data`)** | Thông số riêng thay đổi theo từng đơn hàng cụ thể (đã khử PII). | Kênh `Facebook Inbox`, mặt hàng `Áo Thun ActiveCool`, tình trạng `Chưa giặt, nguyên tem`, số ngày nhận `28 ngày` (hoặc `75 ngày`). |
| **Lớp 2: Quy tắc nghiệp vụ (`Business Rules`)** | Điều kiện logic `Nếu – Thì` cố định theo quy chế hiện hành của đơn vị. | *Đổi trả:* `<= 60 ngày` (đồ lót phải chưa bóc hộp) -> đổi tận nơi miễn phí; `> 60 ngày` -> từ chối lịch sự. *Đối soát hóa đơn nội bộ:* `<= 7 ngày` từ lúc giao thành công -> gửi biểu mẫu mã số thuế; `> 7 ngày` -> báo đã khóa kỳ đối soát sàn tự động và hướng dẫn liên hệ hộp thư Kế toán. |
| **Lớp 3: Chuẩn thương hiệu & Kênh (`Channel Standards`)** | Quy ước cố định về ngôi xưng, thái độ và trần độ dài từng kênh. | Xưng `UrbanMate – bạn`; 4 kênh chat **tối đa 90 từ** chia 3 đoạn ngắn; kênh `Email CSKH` dài **130 – 170 từ** kèm dòng tiêu đề. |

</div>

### 3.3. Thiết kế Biến giữ chỗ (`Variable Placeholders`) và kiểm thử Tình huống biên (`Edge Cases`)

Vì Lớp 2 và Lớp 3 giữ nguyên qua hàng trăm đơn hàng, người thiết kế tách riêng Lớp 1 thành các **<dfn title="Các nhãn viết in hoa đặt trong ngoặc vuông như [KÊNH_LIÊN_HỆ], [SỐ_NGÀY_NHẬN_HÀNG] đánh dấu vị trí cần điền thông số mới ở mỗi lần tái sử dụng mẫu câu lệnh.">Biến giữ chỗ (Variable Placeholders)</dfn>**:
- **Gom biến lên đầu biểu mẫu:** Đặt toàn bộ biến (`[KÊNH_LIÊN_HỆ]`, `[TÊN_SẢN_PHẨM]`, `[TÌNH_TRẠNG_HÀNG]`, `[SỐ_NGÀY_NHẬN_HÀNG]`, `[TIN_NHẮN_KHÁCH]`) thành một khối `THÔNG TIN CA VIỆC` ngay đầu câu lệnh. Khi tái sử dụng, nhân sự chỉ cần điền 5 dòng đầu và nhấn `Ctrl + F` tìm ký tự `[` để chắc chắn không còn biến nào bỏ sót.
- **Kiểm thử bắt buộc trên <dfn title="Các trường hợp nằm sát ngưỡng giới hạn chính sách như ngày thứ 60, ngày thứ 61, mặt hàng nhạy cảm đã mở hộp hoặc ca việc bị thiếu thông tin ngày mua.">Tình huống biên (Edge Cases)</dfn>:** Trước khi đưa mẫu Prompt vào sổ tay nhóm, cần mở các phiên `+ New chat` độc lập để thử ít nhất ba dạng ca biên: (1) *ca sát ngưỡng thời gian* (`60 ngày` hợp lệ đối chiếu với `61` hoặc `75 ngày` quá hạn); (2) *ca điều kiện loại trừ sản phẩm* (`Quần Lót Nam Modal` mới `10 ngày` nhưng khách ghi *"đã mặc thử"* phải từ chối theo quy định vệ sinh); và (3) *ca khuyết dữ kiện* (`[SỐ_NGÀY_NHẬN_HÀNG] = Chưa rõ` phải hướng dẫn hỏi lại mã đơn hàng thay vì tự đoán còn hạn).

```mermaid
flowchart LR
    A["1. Chốt CTA & Tiêu chí nghiệm thu"] --> B["2. Tách 3 lớp thông tin (Ca việc / Quy tắc / Chuẩn kênh)"]
    B --> C["3. Gom Lớp 1 thành các [BIẾN_GIỮ_CHỖ] đầu mẫu"]
    C --> D["4. Kiểm thử đối xứng Ca chuẩn + Ca biên trên phiên chat mới"]
```

## 4. Đóng gói mẫu Prompt đổi trả & đối soát hóa đơn nội bộ tại UrbanMate

Áp dụng kiến trúc 3 lớp và biến giữ chỗ trên tệp `urbanmate_customer_requests_raw.csv`, bạn `Operations Intern` tại UrbanMate xây dựng hai mẫu câu lệnh chuẩn cho nhóm trực ca:
- **Mẫu đổi trả 60 ngày:** Điền ca **`UBM_REQ_021`** (`Facebook Inbox`, `Áo Thun ActiveCool`, `28 ngày`), Gemini chọn đúng nhánh hợp lệ, xuất tin nhắn **82 từ** (`<= 90 từ`) kèm CTA xin số đo và địa chỉ thu đổi (`8,8/10`). Mở `+ New chat` điền sang ca quá hạn **`UBM_REQ_016`** (`75 ngày`), mẫu tự chuyển sang nhánh từ chối lịch sự, giải thích rõ mốc 60 ngày và không hứa voucher ảo (`9,3/10`).
- **Mẫu tiếp nhận hóa đơn GTGT đơn sàn:** Ghi rõ đây là quy trình khóa sổ đối soát nội bộ 7 ngày của UrbanMate, xử lý chính xác cả ca hợp lệ `UBM_REQ_005` (`6 ngày`, gửi biểu mẫu điền mã số thuế) lẫn ca quá hạn đối soát tự động `UBM_REQ_010` (`11 ngày`, hướng dẫn gửi mã đơn về bộ phận Kế toán hỗ trợ tra cứu riêng).

## 5. Tổng kết

{summary_grid_3([
    ("Đi ngược từ đầu ra", "Chốt rõ đối tượng nhận, lời kêu gọi hành động (CTA) phù hợp từng nhánh và danh sách tiêu chí nghiệm thu trước khi viết lệnh."),
    ("Kiến trúc 3 lớp thông tin", "Tách riêng Dữ liệu ca việc biến thiên (Lớp 1) khỏi Quy tắc Nếu - Thì (Lớp 2) và Chuẩn giọng văn - độ dài kênh (Lớp 3)."),
    ("Tham số hóa & Kiểm thử biên", "Đặt [BIẾN_GIỮ_CHỖ] ở đầu biểu mẫu và luôn kiểm thử đối xứng trên ca chuẩn, ca sát ngưỡng quá hạn và ca thiếu dữ kiện."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi thiết kế mẫu câu lệnh tham số hóa dùng chung cho nhóm, cần tránh lỗi thường gặp:",
    "Đặt các biến [TÊN_SẢN_PHẨM], [SỐ_NGÀY] rải rác khắp đoạn văn dài khiến người dùng sau quên thay thế dẫn tới gửi nhầm thông tin đơn cũ cho khách mới; hoặc diễn đạt quy trình đối soát nội bộ 7 ngày của công ty thành 'quy định của Luật Thuế' gây hiểu sai pháp luật.",
    "Để vận hành thư viện Prompt Template an toàn và chuẩn xác, cách khắc phục là:",
    "Gom toàn bộ biến giữ chỗ lên khung thông tin đầu câu lệnh, tập thói quen bấm Ctrl + F tìm dấu ngoặc vuông '[' trước mỗi lần gửi, mở + New chat riêng khi kiểm thử các ca biên đối lập, và luôn ghi rõ nguồn gốc quy định là chính sách vận hành nội bộ của đơn vị."
)}

## 7. Tài liệu tham khảo

1. Davenport, T. H., & Mittal, N. (2023). *All-in on AI: How Smart Companies Win Big with Artificial Intelligence*. Harvard Business Review Press.
2. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
3. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
""",

    # =========================================================================
    # SESSION 04 - LESSON 01
    # =========================================================================
    "Session 04 - Kỹ thuật Prompting nâng cao/Bai_Doc/AI101_S04_L01_Reading.md": f"""# Lesson 1: Các kỹ thuật Prompting

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ cơ chế, ưu điểm và giới hạn thực nghiệm của bốn kỹ thuật thiết kế câu lệnh: <dfn title="Kỹ thuật giao nhiệm vụ trực tiếp bằng chỉ dẫn rõ ràng mà không đính kèm ví dụ mẫu Đầu vào - Đầu ra.">Zero-shot Prompting</dfn>, <dfn title="Kỹ thuật cung cấp 2 đến 5 cặp ví dụ mẫu Đầu vào - Đầu ra chuẩn ngay trong câu lệnh để mô hình học quy luật phân loại và định dạng.">Few-shot Prompting</dfn>, <dfn title="Kỹ thuật thiết lập vị trí chuyên môn và phong cách giao tiếp cụ thể cho mô hình AI.">Role-based Prompting</dfn> và <dfn title="Kỹ thuật yêu cầu mô hình trình bày tuần tự các bước lập luận trung gian trước khi chốt kết luận cuối cùng ngay trong một lượt phản hồi.">Chain-of-Thought (CoT - Suy luận từng bước)</dfn>.
- Thiết kế được bộ ví dụ mẫu cân bằng nhánh kết hợp suy luận từng bước để phân loại chính xác các hồ sơ có nhiều điều kiện biên.
- Sử dụng chuẩn xác chỉ số **Độ chính xác trên tập dữ liệu (*Dataset Accuracy %*)** tách biệt với trạng thái **Đúng/Sai** và **Điểm chất lượng Rubric** của từng hồ sơ đơn lẻ.

{connect_box("Ở Session 02 và buổi thực hành Session 03, bạn đã dùng khung RCTCO cho tác vụ soạn thảo và tóm tắt thông thường. Sang Session 04 tại doanh nghiệp điện máy giả định ElectroMart, khi cần phân loại hàng trăm phiếu bảo hành đan xen giữa thời gian mua, lỗi ngoại lực và gói bảo hiểm, chỉ viết lời dặn đơn thuần khiến AI dễ kết luận vội. Bài học này trang bị 4 kỹ thuật Prompting nâng cao để kiểm soát cả mạch suy luận lẫn bảng mã đầu ra.")}

## 2. ElectroMart và bài toán phân loại sai hồ sơ bảo hành khi chỉ dùng Zero-shot

Tại hệ thống bán lẻ điện máy giả định **ElectroMart** (chuỗi **ElectroMobile** và **ElectroHome**), nhóm `QA Intern` và `Junior Business Analyst` thử nghiệm phân loại **140 hồ sơ hậu mãi** trong `electromart_warranty_reviews_cases.csv` về các mã chuẩn (`ĐỔI_MỚI_1_ĐỔI_1`, `GỬI_BẢO_HÀNH_SỬA_CHỮA_HÃNG`, `HỖ_TRỢ_ĐẶT_LINH_KIỆN_TÍNH_PHÍ`, `BÁO_GIÁ_SỬA_CHỮA_DỊCH_VỤ`).

```mermaid
flowchart LR
    A["Tập thử nghiệm 30 hồ sơ Zero-shot tại ElectroMart"] --> B["AI bị cuốn theo cụm chữ 'lỗi trong 30 ngày' trong tin nhắn khách"]
    B --> C["Nhảy cóc qua bước so sánh Số ngày đã mua thực tế = 45 ngày"]
    C --> D["Chỉ đúng 10/30 hồ sơ (Độ chính xác tập mẫu 33,3%)"]
```

Trên **30 hồ sơ đầu tiên chạy bằng `Zero-shot`** (không ví dụ mẫu, không yêu cầu viết bước suy luận), chỉ có **10/30 hồ sơ đúng mã chuẩn** (độ chính xác tập 30 hồ sơ đạt **33,3%**, điểm `Rubric` trung bình **6,10/10**). Ở hồ sơ đơn lẻ **`ELM_CS_001`**, khách nhắn *"Điện thoại báo lỗi màn hình trong 30 ngày đầu"* nhưng hệ thống ghi nhận máy đã mua **45 ngày** (`45 > 30`): AI phân loại **Sai** (`Is_Correct_Classification = 0`, `Rubric` đạt `5,8/10`) vì bị cuốn theo chữ *"30 ngày"* trong tin nhắn mà bỏ qua phép so sánh ngày thực tế. Làm thế nào để dẫn dắt mô hình xét tuần tự từng điều kiện và khóa mã nhãn đồng nhất 100% trên bảng tính?

*Ghi chú: ElectroMart (ElectroMobile, ElectroHome) và tệp `electromart_warranty_reviews_cases.csv` là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Bốn kỹ thuật Prompting cốt lõi và chuẩn mực đo lường độ chính xác

Khi chuyển sang phân loại hồ sơ đa điều kiện, chọn đúng kỹ thuật Prompting quyết định việc mô hình phản xạ bề mặt từ vựng hay đối chiếu tuần tự theo quy chế.

### 3.1. Zero-shot và Few-shot Prompting: Khóa quy luật nhãn qua ví dụ mẫu

Nghiên cứu của Brown et al. (2020) chỉ ra rằng các mô hình ngôn ngữ lớn sở hữu năng lực <dfn title="Khả năng của LLM nhận diện quy luật xử lý và khuôn mẫu định dạng thông qua vài ví dụ minh họa đặt trực tiếp trong câu lệnh mà không cần huấn luyện lại mô hình.">Học trong ngữ cảnh (In-Context Learning)</dfn>:
- **Zero-shot Prompting:** Giao nhiệm vụ trực tiếp không kèm ví dụ mẫu (nếu kèm đúng 1 ví dụ gọi là *One-shot*). Phù hợp cho dịch thuật, tóm tắt đơn giản vì tiết kiệm token, nhưng dễ sinh biến thể tên nhãn khi phân loại bảng nội bộ.
- **Few-shot Prompting:** Cung cấp **3 đến 5 cặp ví dụ mẫu (`Đầu vào -> Đầu ra chuẩn`)** trên một <dfn title="Danh sách cố định các mã nhãn hợp lệ được quy định trước, không cho phép AI tự đặt tên nhãn mới ngoài danh sách.">Không gian nhãn khép kín (Closed Label Space)</dfn>. Các ví dụ mẫu cần phân bổ cân bằng giữa nhánh *Đủ điều kiện* và nhánh *Từ chối/Ngoại lệ* để tránh <dfn title="Xu hướng mô hình phân loại lệch về một nhãn do bộ ví dụ Few-shot bị nghiêng hẳn về nhãn đó.">Thiên lệch theo nhãn mẫu (Label Bias)</dfn>.

### 3.2. Role-based Prompting: Hiểu đúng tác dụng theo bằng chứng thực nghiệm

**Role-based Prompting** đặt vị trí công việc và chuẩn giao tiếp cho AI (ví dụ: *"Bạn là chuyên viên tiếp nhận bảo hành tại ElectroMart"*). Tuy nhiên, theo khảo sát hệ thống *The Prompt Report* của Schulhoff et al. (2024), **hiệu quả của việc gán vai trò đối với độ chính xác của các bài toán suy luận, phân loại là không ổn định nếu đứng độc lập**: `Role Prompting` rất mạnh trong việc kiểm soát **giọng văn, ngôi xưng và khung thuật ngữ ngành**, nhưng không tự giúp mô hình tính toán hay xét điều kiện logic chính xác hơn. Vì vậy, trong bài toán phân loại quy chế, `Role-based` cần phối hợp cùng `Few-shot` hoặc `Chain-of-Thought`.

### 3.3. Chain-of-Thought (`CoT` — Suy luận từng bước ngay trong một câu lệnh)

Với hồ sơ bảo hành nhiều tầng điều kiện (*Số ngày mua -> Lỗi kỹ thuật hay rơi vỡ ngoại lực -> Có gói bảo hiểm rơi vỡ hay không*), việc ép LLM in ngay nhãn kết luận ở token đầu tiên dễ dẫn tới lỗi kết luận vội. Nghiên cứu nền tảng của Wei et al. (2022) chứng minh kỹ thuật **<dfn title="Kỹ thuật yêu cầu mô hình viết tường minh các bước kiểm tra điều kiện trung gian trước khi xuất nhãn kết luận cuối cùng.">Chain-of-Thought (CoT - Suy luận từng bước)</dfn>** nâng cao đáng kể độ chính xác suy luận:
- **Zero-shot CoT:** Đưa chỉ dẫn yêu cầu mô hình lập luận tuần tự từng bước kiểm tra điều kiện trước khi chốt mã phân luồng.
- **Few-shot CoT:** Cung cấp 3 ví dụ mẫu mà ở mỗi ví dụ đều có cột/dòng `Suy luận từng bước` đặt liền trước `Mã kết luận`, giúp khóa đồng thời cả mạch kiểm tra logic lẫn cú pháp bảng Markdown.

### 3.4. Ma trận lựa chọn kỹ thuật và quy tắc tính Độ chính xác (`Dataset Accuracy`)

<div class="overflow-x-auto">

| Kỹ thuật Prompting | Tình huống áp dụng tối ưu | Thế mạnh chính | Lưu ý thực hành |
| :--- | :--- | :--- | :--- |
| **Zero-shot** | Tóm tắt văn bản ngắn, viết nháp email đơn lẻ, dịch nhanh. | Ngắn gọn, tiết kiệm token. | Dễ lệch mã nhãn nội bộ và dễ bỏ sót điều kiện biên. |
| **Role-based** | Soạn thư khách hàng, bản tin truyền thông cần chuẩn giọng thương hiệu. | Ổn định ngôi xưng, thái độ giao tiếp. | Không tự cải thiện độ chính xác suy luận nếu thiếu ví dụ/CoT (Schulhoff et al., 2024). |
| **Few-shot (3–5 mẫu)** | Chuẩn hóa danh mục sản phẩm, gắn nhãn hàng loạt xuất sang Sheets. | Khóa chặt cấu trúc cột và tập mã nhãn khép kín. | Chọn mẫu cân bằng đủ các nhánh kết quả. |
| **Chain-of-Thought (CoT)** | Xét duyệt hồ sơ nhiều điều kiện giao nhau (`Thời hạn × Nguyên nhân × Bảo hiểm`). | Buộc đối chiếu tuần tự từng điều kiện trước khi chốt nhãn (Wei et al., 2022). | Cột suy luận phải đứng trước cột kết luận; phép tính phức tạp vẫn tính trên Sheets. |

</div>

```mermaid
flowchart TD
    A["Chọn kỹ thuật cho tác vụ mới"] --> B{{"Cần xét nối tiếp nhiều điều kiện logic?"}}
    B -->|"Có"| C["Dùng Chain-of-Thought (kết hợp Few-shot khi cần xuất bảng mã chuẩn)"]
    B -->|"Không"| D{{"Cần khóa chặt mã nhãn hàng loạt?"}}
    D -->|"Có"| E["Dùng Few-shot (3-5 ví dụ cân bằng nhánh)"]
    D -->|"Không (Soạn thảo đơn lẻ)"| F["Dùng Zero-shot + Role-based định hình giọng văn"]
```

**Chuẩn mực khái niệm đo lường:** **Độ chính xác (`Accuracy %`) là chỉ số thống kê tính trên cả một tập dữ liệu** (`Accuracy = Số hồ sơ phân loại đúng / Tổng số hồ sơ kiểm thử × 100%`). Một hồ sơ đơn lẻ (như `ELM_CS_001`) chỉ mang kết quả nhị phân **Đúng (`1`)** hoặc **Sai (`0`)** kèm điểm chất lượng theo thang Rubric (ví dụ `5,8/10`), không bao giờ viết *"ca ELM_CS_001 đạt độ chính xác 62%"*.

## 4. Đối soát thực nghiệm 4 kỹ thuật trên 140 hồ sơ bảo hành tại ElectroMart

Tổng hợp **140 hồ sơ** trong `electromart_warranty_reviews_cases.csv` bằng `COUNTIFS` và `AVERAGEIFS` trên Google Sheets cho thấy sự khác biệt rõ nét:
- **`Zero-shot` (30 hồ sơ):** Đúng **10/30 hồ sơ** (độ chính xác tập mẫu **33,3%**, `Rubric` **6,10/10**, **11 ca ảo giác**); các ca biên như `ELM_CS_001` (`45 > 30 ngày`) bị phân loại **Sai**.
- **`Few-shot 3 ví dụ` (28 hồ sơ):** Khóa tập mã nhãn khép kín nâng số ca đúng lên **25/28 hồ sơ** (độ chính xác **89,3%**, `Rubric` **9,11/10**, `0` ảo giác).
- **`Role-based + Few-shot` (28 hồ sơ) & `Chain-of-Thought` (25 hồ sơ):** Đặt cột `Suy luận kiểm tra ngày mua & ngoại lực` trước cột `Mã kết luận` giúp **25/25 hồ sơ** `Chain-of-Thought` đều **Đúng** (độ chính xác **100,0%**, `Rubric` **9,35/10**, `0` ảo giác).

## 5. Tổng kết

{summary_grid_3([
    ("Bốn kỹ thuật cốt lõi", "Zero-shot cho việc đơn lẻ; Few-shot khóa nhãn bảng biểu; Role-based chỉnh giọng văn; Chain-of-Thought dẫn dắt suy luận đa điều kiện."),
    ("Hiểu đúng Role & CoT", "Role không tự thay thế được lập luận logic (Schulhoff et al., 2024); đặt bước suy luận CoT đứng trước kết luận giúp tránh nhảy cóc."),
    ("Đo lường đúng bản chất", "Tính tỷ lệ Accuracy (%) trên toàn tập mẫu nhiều hồ sơ; với từng hồ sơ riêng lẻ chỉ chấm Đúng/Sai và điểm chất lượng Rubric (/10)."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi triển khai Few-shot và Chain-of-Thought trên bảng dữ liệu, người học hay gặp lỗi thường gặp:",
    "Thiết kế bảng đầu ra đặt cột 'Mã kết luận' ở bên trái rồi mới đặt cột 'Giải thích từng bước' ở bên phải — vì LLM sinh từ tuần tự từ trái sang phải nên làm vậy sẽ khiến kết luận bị chốt xong trước khi mô hình kịp suy luận; hoặc gán phần trăm 'độ chính xác 62%' cho một dòng hồ sơ đơn lẻ.",
    "Để tối ưu độ chính xác phân loại và báo cáo đúng chuẩn dữ liệu, giải pháp khắc phục là:",
    "Luôn đặt cột 'Suy luận từng bước' đứng liền trước cột 'Mã kết luận', chọn ví dụ Few-shot đại diện cân bằng cả ca hợp lệ lẫn ca từ chối, chia lô xử lý 20-30 dòng mỗi lượt và dùng hàm COUNTIFS trên Google Sheets để tính Accuracy (%) cho toàn tập mẫu."
)}

## 7. Tài liệu tham khảo

1. Brown, T., et al. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems (NeurIPS)*, 33, 1877–1901.
2. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
3. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
4. Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems (NeurIPS)*, 35, 24824–24837.
""",

    # =========================================================================
    # SESSION 04 - LESSON 02
    # =========================================================================
    "Session 04 - Kỹ thuật Prompting nâng cao/Bai_Doc/AI101_S04_L02_Reading.md": f"""# Lesson 2: Phân rã bài toán và thiết kế chuỗi Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được tư duy <dfn title="Phương pháp chia một bài toán nghiệp vụ phức tạp nhiều mục tiêu thành các nhiệm vụ con tuần tự, mỗi nhiệm vụ có đầu vào và đầu ra rõ ràng.">Phân rã bài toán (Task Decomposition)</dfn> và phân biệt rõ ranh giới giữa `Chain-of-Thought` (1 câu lệnh) với <dfn title="Kỹ thuật tổ chức quy trình qua nhiều câu lệnh riêng biệt nối tiếp nhau, trong đó đầu ra đã được kiểm duyệt của bước trước làm đầu vào cho bước kế tiếp.">Chuỗi câu lệnh nối tiếp (Prompt Chaining)</dfn>.
- Chia tách được một yêu cầu công việc đa đầu ra thành các bước đơn nhiệm tuân thủ nguyên tắc không chồng chéo, không bỏ sót (`MECE`).
- Thực thi được quy trình `Prompt Chaining (3 bước)` trên Google Gemini kết hợp Google Docs/Sheets kèm chốt kiểm duyệt trung gian để chặn sai số lan truyền.

{connect_box("Ở Bài học 1, kỹ thuật Chain-of-Thought giúp AI suy luận từng bước bên trong một câu lệnh để gắn đúng mã bảo hành. Tuy nhiên, khi một nghiệp vụ đòi hỏi nhiều sản phẩm khác hẳn bản chất — vừa bóc tách bảng thông số từ đoạn chat rối, vừa đối chiếu quy chế ngoại lệ, vừa xuất đồng thời thư khách hàng và phiếu điều phối kỹ thuật — dồn tất cả vào một câu lệnh dài sẽ làm phân tán sự chú ý của mô hình. Bài học 2 hướng dẫn bạn thiết kế chuỗi câu lệnh nối tiếp có chốt kiểm duyệt.")}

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
    P1 --> G1{{"Chốt duyệt 1: Khớp số ngày & bảo hiểm?"}}
    G1 -->|"Đã khớp"| P2["Prompt 2: Đối chiếu quy chế & chốt phương án"]
    P2 --> G2{{"Chốt duyệt 2: Đúng điều khoản loại trừ?"}}
    G2 -->|"Chính xác"| P3["Prompt 3: Soạn thư khách hàng & Phiếu nội bộ"]
```

## 4. Vận dụng chuỗi 3 bước xử lý chuẩn 29/29 hồ sơ phức tạp tại ElectroMart

Áp dụng **`Prompt Chaining (3 bước)`** cho ca **`ELM_CS_024`** và toàn bộ **29 hồ sơ đa điều kiện** trong tệp `electromart_warranty_reviews_cases.csv`:
- **Bước 1:** Gemini tách bảng 5 thông số gọn sạch: `ElectroHome | Nồi chiên & Gia dụng | 29 ngày | Rơi nứt tay cầm rổ chiên do ngoại lực | Không mua kèm bảo hiểm rơi vỡ`. Bạn `CSKH Intern` đối chiếu khớp phiếu gốc trong 10 giây.
- **Bước 2:** Nhận bảng sạch và tệp `electromart_warranty_policy_reference_pack.md`, Gemini xác định dù `29 <= 30 ngày`, lỗi rơi vỡ ngoại lực không có gói bảo hiểm thuộc diện từ chối đổi mới 1-1, chốt mã `HỖ_TRỢ_ĐẶT_LINH_KIỆN_TÍNH_PHÍ`.
- **Bước 3:** Từ quyết định đã khóa, Gemini xuất email chia sẻ lịch sự với khách kèm phiếu yêu cầu quầy kỹ thuật ElectroHome báo giá rổ chiên chính hãng thay thế.

Cả **29/29 hồ sơ** chạy `Prompt Chaining (3 bước)` đều đạt kết quả phân loại **Đúng** (độ chính xác trên tập 29 hồ sơ đạt **100,0%**, điểm `Rubric` trung bình đạt **9,24/10**, `0` ảo giác).

## 5. Tổng kết

{summary_grid_3([
    ("CoT khác Prompt Chaining", "CoT suy luận từng bước trong 1 câu lệnh đơn; Prompt Chaining tách thành nhiều câu lệnh nối tiếp có chốt duyệt con người ở giữa."),
    ("Ba nguyên tắc phân rã", "Mỗi mắt xích một nhiệm vụ đơn nhiệm, bàn giao dữ liệu trung gian có cấu trúc sạch và bao phủ đầy đủ theo nguyên tắc MECE."),
    ("Chặn sai số lan truyền", "Chốt duyệt 15 giây giữa các bước giúp bắt lỗi sớm và cho phép sửa giọng văn ở Bước 3 mà không ảnh hưởng kết luận Bước 2."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi vận hành chuỗi câu lệnh nối tiếp, người học cần tránh lỗi thường gặp:",
    "Sao chép nguyên cả đoạn hội thoại dài dòng của Bước 1 dán sang Bước 2 làm loãng cửa sổ ngữ cảnh, hoặc lạm dụng chia thành 4-5 câu lệnh vụn vặt cho cả những tác vụ đơn giản như viết một thông báo họp ngắn.",
    "Để thiết kế chuỗi Prompt gọn nhẹ và kiểm soát chặt chất lượng, cách khắc phục là:",
    "Chỉ truyền đúng bảng thông số sạch đã kiểm duyệt bọc trong thẻ <du_lieu_buoc_1> sang bước tiếp theo, tách mọi phép tính tổng hay trừ ngày ra tính trên Google Sheets ở giữa hai bước, và chỉ dùng Prompt Chaining khi bài toán có từ 2-3 công đoạn khác bản chất trở lên."
)}

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
3. Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems (NeurIPS)*, 35, 24824–24837.
4. Wu, T., Terry, M., & Cai, C. J. (2022). AI Chains: Transparent and controllable human-AI interaction by chaining large language model prompts. *Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems (CHI '22)*, 1–22.
""",

    # =========================================================================
    # SESSION 04 - LESSON 03
    # =========================================================================
    "Session 04 - Kỹ thuật Prompting nâng cao/Bai_Doc/AI101_S04_L03_Reading.md": f"""# Lesson 3: Đánh giá và tối ưu Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Thiết lập được thang chấm điểm chất lượng đầu ra AI (`Evaluation Rubric`) dựa trên bốn trụ cột cốt lõi: độ chính xác sự thật, tuân thủ ràng buộc, tính đầy đủ nội dung và chuẩn định dạng – giọng văn.
- Phân biệt chính xác hai nhóm <dfn title="Hiện tượng mô hình sinh nội dung mâu thuẫn với dữ liệu nguồn hoặc tự bịa thêm thông tin không thể kiểm chứng từ tài liệu gốc.">Ảo giác thông tin (Hallucination)</dfn> theo phân loại học thuật của Ji et al. (2023) gồm *ảo giác nội tại* và *ảo giác ngoại lai*, kết hợp quy trình kiểm chứng thông tin chéo.
- Thực hiện được vòng lặp tối ưu câu lệnh (`Prompt v1 -> v2`) và kiểm thử hồi quy để triệt tiêu lỗi suy diễn chính sách.

{connect_box("Hai bài học trước đã cung cấp cho bạn bộ kỹ thuật Few-shot, Chain-of-Thought và Prompt Chaining. Tuy nhiên trên thực tế, không có câu lệnh nào hoàn hảo ngay từ bản nháp đầu tiên trước mọi ca ngoại lệ. Bài học 3 khép lại Session 04 (đáp ứng chuẩn đầu ra CLO3) bằng phương pháp kiểm định chất lượng: cách chấm điểm khách quan một phản hồi AI, cách bắt lỗi suy diễn thiếu căn cứ và cách cải tiến câu lệnh dựa trên số liệu thực nghiệm.")}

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

Chuyển bốn trụ cột này thành **<dfn title="Bảng thang điểm phân bổ trọng số cụ thể cho từng tiêu chí chất lượng nhằm chấm điểm khách quan từng phản hồi AI và so sánh hiệu quả giữa các phiên bản câu lệnh.">Thang tiêu chí chấm điểm (Evaluation Rubric)</dfn>** giúp nhóm `QA Intern` chỉ rõ vì sao ca `ELM_CS_045` ở bản `v1` chỉ đạt `4,9/10` (bị `0/4,0` ở Trụ cột 1 do bịa mức phí khấu hao 10%).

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

Phân tích **11 hồ sơ `Hallucination_Detected = 1`** trong tệp `electromart_warranty_reviews_cases.csv`, nhóm `QA Intern` tại ElectroMart xác định có `4` ca *ảo giác nội tại* (nhầm mốc ngày 45 và 380 với hạn 30/365 ngày) và `7` ca *ảo giác ngoại lai* (tự bịa phí thu đổi phụ kiện 10%). Nhóm nâng cấp lên `Prompt v2` bằng ba bước: (1) tính sẵn cờ kiểm tra hạn ngày trên Google Sheets; (2) dùng `Few-shot + CoT` yêu cầu trích dẫn câu quy chế trước cột mã kết luận; và (3) mở lối thoát hướng dẫn khách mang phụ kiện ra quầy thẩm định khi quy chế không ghi tỷ lệ. Kết quả kiểm thử hồi quy đưa số ca ảo giác từ **11 ca xuống 0 ca**, điểm `Rubric` trung bình của nhóm từng lỗi tăng từ **6,10/10 lên 9,28/10**, chuyển toàn bộ sang trạng thái `Đạt chuẩn nghiệp vụ`.

## 5. Tổng kết

{summary_grid_3([
    ("Bốn trụ cột Rubric (/10)", "Chấm khách quan trên 4 trụ cột: Độ chính xác sự thật (4,0đ), Tuân thủ ràng buộc (2,5đ), Đầy đủ trọng tâm (2,0đ) và Định dạng - giọng văn (1,5đ)."),
    ("Ảo giác Nội tại & Ngoại lai", "Theo Ji et al. (2023), ảo giác nội tại mâu thuẫn dữ liệu đầu vào, còn ảo giác ngoại lai tự thêm chi tiết ngoài nguồn không kiểm chứng được."),
    ("Lối thoát dữ liệu & Hồi quy", "Mở lối thoát 'Chưa có trong tài liệu' kết hợp Cite-then-Conclude và kiểm thử hồi quy giúp triệt tiêu suy diễn ngoài quy chế."),
])}

## 6. Lưu ý

{luu_y_boxes(
    "Khi kiểm chứng và tối ưu câu lệnh, người dùng thường vướng vào lỗi sai phổ biến:",
    "Hỏi ngược lại ngay trong cùng phiên chat vừa sinh lỗi rằng 'Bạn có chắc con số 10% trên là đúng không?' (mô hình thường có xu hướng hợp thức hóa câu trả lời cũ), hoặc viết câu lệnh ép AI 'bắt buộc phải báo mức phí cụ thể' ngay cả khi tài liệu gốc không hề có mục phí đó.",
    "Để kiểm định độc lập và triệt tiêu ảo giác ngoại lai bền vững, cách khắc phục là:",
    "Đối chiếu số học trực tiếp trên Google Sheets hoặc mở một phiên + New chat độc lập kèm tài liệu gốc để kiểm toán, luôn thiết kế câu trả lời thoát an toàn cho trường hợp ngoài quy chế, và ghi nhật ký sửa từng biến số để đo lường rõ qua kiểm thử hồi quy."
)}

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Ji, Z., et al. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys*, 55(12), 1–38.
3. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
4. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
""",
}


def main():
    for rel, content in sorted(READINGS_S01_S04.items()):
        out_p = os.path.join(COURSE_DIR, rel)
        wc = count_plain_words(content)
        assert 1220 <= wc <= 1795, f"Word count out of range [1200, 1800] for {rel}: {wc} words"
        with open(out_p, "w", encoding="utf-8", newline="\n") as f:
            f.write(content.strip() + "\n")
        print(f"[OK] {os.path.basename(out_p)} -> {wc} plain words")


if __name__ == "__main__":
    main()
