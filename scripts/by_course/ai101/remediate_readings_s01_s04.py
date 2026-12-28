# -*- coding: utf-8 -*-
"""
remediate_readings_s01_s04.py
Standardized Readings (9 files) and Situational Essays (9 files) for Sessions 01, 02, 04 of AI101.
Complies 100% with Feedback 1.1, 5.1, 5.2, 6.1, 6.2 and QUY_CHUAN_TU_NGU_HOC_THUAT.md.
"""


def dfn(term: str, desc: str) -> str:
    return f'<dfn title="{desc}">{term}</dfn>'


def conn_box(text: str) -> str:
    return f"""<div style="background: #ffffff; border: 2px solid #10B981; border-radius: 18px; padding: 18px 22px; margin: 20px 0; box-shadow: 0 4px 14px rgba(16,185,129,0.06);">
  <h4 style="color: #15803d; margin-top: 0; margin-bottom: 8px; font-size: 1.05em; font-weight: 800; display: flex; align-items: center; gap: 8px;">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#15803d" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg>
    KẾT NỐI BÀI HỌC
  </h4>
  <p style="margin: 0; color: #14532d; line-height: 1.65; font-size: 0.95em;">{text}</p>
</div>"""


PALETTES = {
    "blue": ("#EFF6FF", "#BFDBFE", "#1D4ED8", "#2563EB"),
    "amber": ("#FFFBEB", "#FDE68A", "#B45309", "#D97706"),
    "emerald": ("#ECFDF5", "#A7F3D0", "#047857", "#059669"),
    "rose": ("#FFF1F2", "#FECDD3", "#DC2626", "#DC2626"),
}

ICONS = {
    "target": '<circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle>',
    "grid": '<rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect>',
    "layers": '<polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>',
    "check": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>',
    "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline>',
    "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle>',
    "bolt": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>',
    "search": '<circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path>',
    "pulse": '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>',
    "image": '<rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><circle cx="8.5" cy="8.5" r="1.5"></circle><polyline points="21 15 16 10 5 21"></polyline>',
    "branch": '<line x1="6" y1="3" x2="6" y2="15"></line><circle cx="18" cy="6" r="3"></circle><circle cx="6" cy="18" r="3"></circle><path d="M18 9a9 9 0 0 1-9 9"></path>',
}


def visual_card_block(title: str, header_icon: str, cols: int, cards: list) -> str:
    card_html = []
    for color_key, c_icon, c_title, badge, line1, line2 in cards:
        bg, bdr, t_col, b_col = PALETTES[color_key]
        svg_path = ICONS[c_icon]
        card_html.append(f"""    <div style="background: {bg}; border: 1.5px solid {bdr}; border-radius: 14px; padding: 16px;">
      <h5 style="margin: 0 0 8px 0; color: {t_col}; font-size: 13.5px; font-weight: 800; display: flex; align-items: center; gap: 6px;">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{svg_path}</svg>
        {c_title}
      </h5>
      <span style="margin-bottom: 10px; display: inline-block; background: {b_col}; border-radius: 5px; padding: 2px 7px; font-size: 9.5px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 0.3px;">{badge}</span>
      <p style="margin: 0 0 6px 0; color: #334155; font-size: 13px; line-height: 1.55;">{line1}</p>
      <p style="margin: 0; color: #334155; font-size: 13px; line-height: 1.55;">{line2}</p>
    </div>""")
    cards_joined = "\n".join(card_html)
    return f"""<div style="background: #ffffff; border: 1.5px solid #E2E8F0; border-radius: 18px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 16px rgba(0,0,0,0.04);">
  <div style="border-bottom: 1px solid #F1F5F9; padding-bottom: 14px; margin-bottom: 18px; display: flex; align-items: center; gap: 12px;">
    <div style="background: #2563EB; width: 32px; height: 32px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICONS[header_icon]}</svg>
    </div>
    <span style="font-size: 15.5px; font-weight: 800; color: #0F172A; letter-spacing: 0.2px;">{title}</span>
  </div>
  <div style="display: grid; grid-template-columns: repeat({cols}, 1fr); gap: 16px;">
{cards_joined}
  </div>
</div>"""


def summary_grid(items: list) -> str:
    borders = [
        ("#3B82F6", "#2563EB", "rgba(59,130,246,0.05)"),
        ("#10B981", "#059669", "rgba(16,185,129,0.05)"),
        ("#F59E0B", "#D97706", "rgba(245,158,11,0.05)"),
    ]
    blocks = []
    for idx, (icon_key, heading, body) in enumerate(items):
        bdr, stroke, shd = borders[idx % 3]
        blocks.append(f"""  <div style="background: #ffffff; border: 2px solid {bdr}; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px {shd};">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon_key]}</svg>
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">{heading}</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">{body}</p>
  </div>""")
    return '<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">\n' + "\n".join(blocks) + "\n</div>"


def luu_y_section(red_title: str, red_body: str, green_title: str, green_body: str) -> str:
    return f"""<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">{red_title}</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">{red_body}</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">{green_title}</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">{green_body}</p>
</div>"""


def md_table(table_md: str) -> str:
    return f'<div class="overflow-x-auto">\n\n{table_md.strip()}\n\n</div>'


READINGS_S01_S04 = {
    # =========================================================================
    # SESSION 01 - LESSON 01
    # =========================================================================
    r"Session 01 - Tổng quan về AI tạo sinh\Bai_Doc\AI101_S01_L01_Reading.md": f"""# Lesson 1: Tổng quan về AI và Generative AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ mối quan hệ bao hàm giữa {dfn("Trí tuệ nhân tạo (AI)", "Lĩnh vực khoa học máy tính xây dựng các hệ thống mô phỏng năng lực nhận thức, phân loại và dự báo của con người.")}, {dfn("AI tạo sinh (Generative AI)", "Nhánh của AI có khả năng tổng hợp mới văn bản, hình ảnh, âm thanh hoặc bảng biểu dựa trên phân phối xác suất học được.")} và {dfn("Mô hình ngôn ngữ lớn (LLM)", "Mô hình học sâu huấn luyện trên kho văn bản quy mô lớn để đọc hiểu ngữ cảnh và sinh ngôn ngữ tự nhiên.")}.
- Giải thích nguyên lý vận hành cốt lõi của Mô hình ngôn ngữ lớn qua cơ chế tách đơn vị từ, cửa sổ ngữ cảnh và dự đoán từ tiếp theo theo xác suất.
- Đánh giá khách quan các khả năng vượt trội và giới hạn tự nhiên của AI tạo sinh trong hoạt động doanh nghiệp.

{conn_box("Trong làn sóng chuyển đổi số hiện nay, các công cụ AI tạo sinh đang thay đổi mạnh mẽ cách vận hành từ tiếp thị, nhân sự đến dịch vụ khách hàng. Trước khi học cách viết câu lệnh hay thiết kế trợ lý chuyên biệt ở các buổi sau, bài học mở đầu này giúp bạn nắm vững bản chất vận hành bên trong của công nghệ để khai thác đúng năng lực của AI mà không rơi vào kỳ vọng sai lệch.")}

## 2. FPT Retail và bài toán nhận diện đúng năng lực của AI tạo sinh trên chuỗi bán lẻ

Trong giai đoạn 2024–2025, Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail) vận hành song song hai chuỗi bán lẻ quy mô lớn là FPT Shop và hệ thống Nhà thuốc Long Châu. Đầu năm 2025, Ban Chuyển đổi số thực hiện khảo sát nhanh trên **120 đầu việc nghiệp vụ** (tệp `fpt_retail_ai_usecases_audit.csv`) nhằm chuẩn bị lộ trình ứng dụng AI cho khối văn phòng và vận hành chuỗi.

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

Tại nhiều doanh nghiệp, nhân sự khối kinh doanh và vận hành thường xuyên đối mặt với khối lượng văn bản, báo cáo và phản hồi khách hàng tăng nhanh hơn tốc độ mở rộng nhân lực. Khi thiếu kiến thức nền tảng về bản chất công nghệ, người lao động dễ rơi vào trạng thái lúng túng: hoặc tự làm thủ công toàn bộ các khâu soạn thảo lặp lại gây quá tải, hoặc phó mặc việc kiểm chứng dữ liệu cho máy móc vì lầm tưởng câu văn trôi chảy đồng nghĩa với thông tin chính xác.

Hệ quả trực tiếp của việc hiểu sai cơ chế hoạt động AI là những rủi ro đáng kể đối với uy tín thương hiệu và tuân thủ pháp lý. Một thông báo khuyến mãi chứa thông số kỹ thuật tự suy diễn hay một lời tư vấn hậu mãi trích dẫn sai quy chế nội bộ đều có thể dẫn đến khiếu nại diện rộng, phát sinh chi phí đền bù và làm suy giảm niềm tin của khách hàng đối với chất lượng dịch vụ.

### 3.1. Phân biệt Trí tuệ nhân tạo (AI), AI tạo sinh (Generative AI) và Mô hình ngôn ngữ lớn (LLM)

{visual_card_block("Ba Cấp Độ Khái Niệm: Từ AI Tổng Quát Đến Mô Hình Ngôn Ngữ Lớn", "target", 3, [
    ("blue", "grid", "1. TRÍ TUỆ NHÂN TẠO (AI)", "Lĩnh vực bao trùm", "<strong>Bản chất:</strong> Hệ thống máy tính thực hiện tác vụ phân loại, nhận diện mẫu và dự báo số liệu.", "<strong>Ví dụ:</strong> Dự báo nhu cầu tồn kho cửa hàng, phát hiện giao dịch bất thường."),
    ("amber", "layers", "2. AI TẠO SINH (GEN AI)", "Nhánh tạo mới nội dung", "<strong>Bản chất:</strong> Nhánh con của AI tạo mới văn bản, hình ảnh, âm thanh dựa trên quy luật xác suất.", "<strong>Ví dụ:</strong> Thiết kế ảnh minh họa chiến dịch, phác thảo kịch bản truyền thông."),
    ("emerald", "chat", "3. MÔ HÌNH NGÔN NGỮ LỚN", "Trọng tâm ngôn ngữ", "<strong>Bản chất:</strong> Nhóm mô hình thuộc AI tạo sinh chuyên đọc hiểu ngữ cảnh và sinh ngôn ngữ tự nhiên.", "<strong>Ví dụ:</strong> Google Gemini, GPT-4o, Claude hỗ trợ tóm tắt và soạn thảo tài liệu."),
])}

Theo Russell và Norvig (2020), các hệ thống {dfn("AI phân tích truyền thống (Analytical AI)", "Hệ thống AI quan sát dữ liệu lịch sử để đưa ra nhãn phân loại hoặc con số dự báo định lượng.")} tập trung gắn nhãn hoặc dự báo con số từ dữ liệu sẵn có, chẳng hạn dự báo sản lượng tiêu thụ hàng tuần tại nhà thuốc. Ngược lại, **AI tạo sinh (Generative AI)** học phân phối xác suất của kho dữ liệu huấn luyện để tổng hợp ra sản phẩm đầu ra mới. Trong đó, **Mô hình ngôn ngữ lớn (LLM)** là kiến trúc cốt lõi đứng sau các trợ lý hội thoại hiện đại, được huấn luyện trên hàng nghìn tỷ từ vựng nhằm xử lý các bài toán ngôn ngữ kinh doanh.

### 3.2. Nguyên lý hoạt động cơ bản của Mô hình ngôn ngữ lớn (LLM)

Mô hình ngôn ngữ lớn không phải là cơ sở dữ liệu lưu sẵn các trang văn bản cố định, mà hoạt động dựa trên ba cơ chế kỹ thuật liên kết chặt chẽ (Vaswani et al., 2017):
1. **Tách đơn vị từ ({dfn("Tokenization", "Quá trình chia nhỏ câu chữ đầu vào thành các mảnh ký tự cơ bản gọi là Token để mô hình xử lý.")}):** Khi nhận câu lệnh, mô hình chia văn bản thành các **Đơn vị từ (Token)** — có thể là một từ ngắn, một phần từ ghép hoặc dấu câu. Mọi giới hạn xử lý của mô hình đều đo bằng số lượng token.
2. **Xử lý trong {dfn("Cửa sổ ngữ cảnh (Context Window)", "Giới hạn tổng số lượng token tối đa gồm câu lệnh mới, lịch sử hội thoại và tài liệu đính kèm mà mô hình ghi nhớ cùng lúc trong một phiên làm việc.")}:** Cửa sổ ngữ cảnh đóng vai trò bộ nhớ làm việc ngắn hạn của phiên trò chuyện, nơi {dfn("Cơ chế chú ý (Attention Mechanism)", "Kỹ thuật mạng nơ-ron đánh giá trọng số liên kết ngữ nghĩa giữa các từ đứng cách xa nhau trong văn bản.")} giúp mô hình nắm bắt mối liên hệ giữa các dữ kiện để hiểu đúng ý định người dùng.
3. **Dự đoán đơn vị từ tiếp theo ({dfn("Next-Token Prediction", "Nguyên lý tính phân phối xác suất trên bộ từ điển để chọn đơn vị từ tiếp theo phù hợp nhất với chuỗi ngữ cảnh đứng trước.")}):** Dựa trên toàn bộ chuỗi token trong cửa sổ ngữ cảnh, mô hình ước lượng xác suất cho từng token tiếp theo và lặp lại liên tục cho đến khi hoàn chỉnh phản hồi.

```mermaid
flowchart LR
    A["Câu lệnh đầu vào"] --> B["Tách đơn vị từ (Tokenization)"]
    B --> C["Đưa vào Cửa sổ ngữ cảnh"]
    C --> D["Dự đoán từ tiếp theo theo xác suất"]
    D --> E["Chuỗi phản hồi ngôn ngữ hoàn chỉnh"]
```

### 3.3. Khả năng vượt trội và những giới hạn cốt lõi của AI tạo sinh

Để cộng tác hiệu quả với AI (Mollick, 2024), nhân sự quản trị cần đối chiếu rõ mặt mạnh và giới hạn tự nhiên của công nghệ:

{md_table('''| Khía cạnh đánh giá | Khả năng vượt trội của AI tạo sinh | Giới hạn cốt lõi cần kiểm soát |
| :--- | :--- | :--- |
| **Biên tập ngôn ngữ** | Chuyển đổi linh hoạt giọng văn, dịch thuật thương mại, soạn bản nháp email và kịch bản tư vấn nhanh chóng. | Văn phong mặc định dễ mang tính khuôn mẫu chung chung nếu thiếu bối cảnh thương hiệu và ràng buộc cụ thể. |
| **Tổng hợp & Cấu trúc hóa** | Tóm tắt báo cáo dài, trích xuất ý chính từ biên bản họp và chuyển văn bản tự do sang bảng có cấu trúc. | Phụ thuộc dung lượng **Cửa sổ ngữ cảnh**; hội thoại kéo dài qua nhiều chủ đề dễ gây suy giảm độ tập trung ở đoạn giữa. |
| **Độ tin cậy sự thật** | Giải thích khái niệm quản trị phổ quát (SWOT, PESTEL, 4Ps) và gợi ý khung phân tích mạch lạc. | Tiềm ẩn rủi ro **Ảo giác thông tin** — tự suy diễn thông tin không có thật về số liệu, điều khoản hoặc nguồn trích dẫn. |
| **Cập nhật & Trách nhiệm** | Giải thích logic công thức bảng tính và gợi ý đa chiều phương án trước cuộc họp. | Tồn tại ngưỡng cắt dữ liệu huấn luyện và hoàn toàn **không có tư cách pháp nhân chịu trách nhiệm pháp lý**. |''')}

Trong đó, {dfn("Ảo giác thông tin (Hallucination)", "Hiện tượng mô hình AI sinh ra câu trả lời mạch lạc về ngôn từ nhưng chứa số liệu, quy định hoặc trích dẫn tự suy diễn không có thật.")} và {dfn("Ngưỡng cắt tri thức (Knowledge Cutoff)", "Mốc thời gian kết thúc tập dữ liệu huấn luyện gốc của mô hình, khiến mô hình không tự biết các sự kiện nội bộ hoặc biến động mới nếu không được cung cấp thêm.")} là hai giới hạn trọng yếu. Khi gặp câu hỏi về quy chế riêng không nằm trong ngữ cảnh đính kèm, mô hình vẫn ghép các chuỗi từ có xác suất đi cùng nhau cao nhất thay vì tự động dừng lại.

### 3.4. Quy trình chung đánh giá mức độ phù hợp của tác vụ trước khi dùng LLM (Standard General Workflow)

Trước khi giao công việc văn phòng cho công cụ AI tạo sinh, nhân sự áp dụng quy trình sàng lọc 4 bước tổng quát:
1. **Bước 1 – Xác định bản chất đầu ra:** Phân biệt tác vụ ngôn ngữ (soạn nháp, tóm tắt, phân loại) với tác vụ tính toán kế toán chính xác tuyệt đối cần dùng bảng tính chuyên dụng.
2. **Bước 2 – Đánh giá ngưỡng chịu rủi ro:** Xác định hậu quả nếu có sai lệch nhỏ; các quyết định y tế, pháp lý và cam kết tài chính có độ dung sai bằng không.
3. **Bước 3 – Kiểm tra dữ liệu căn cứ:** Đảm bảo thông tin chính sách cần thiết đã được cung cấp trực tiếp trong câu lệnh để AI không tự suy đoán.
4. **Bước 4 – Thiết lập điểm duyệt của con người:** Chỉ định rõ nhân sự đối chiếu lại số liệu, tên riêng và điều khoản trước khi ban hành kết quả.

## 4. Chuẩn hóa nhận thức và khoanh vùng rủi ro ảo giác thông tin tại FPT Retail

Vận dụng nguyên lý của LLM lên **120 tác vụ** trong tệp `fpt_retail_ai_usecases_audit.csv`, Ban Chuyển đổi số FPT Retail đã phân tách rạch ròi hai nhóm công việc cho hệ thống FPT Shop và Nhà thuốc Long Châu. Với các tác vụ ngôn ngữ đã có sẵn dữ liệu đầu vào như **tóm tắt lịch sử phản hồi ẩn danh tại CSKH FPT Shop (`FPT_AI_001`)** và **soạn khung email khuyến mãi (`FPT_AI_002`)**, cơ chế xử lý ngữ cảnh của LLM giúp giảm thời gian thực hiện `FPT_AI_001` từ **40 phút xuống 18 phút** và `FPT_AI_002` từ **45 phút xuống 20 phút** sau khi nhân viên biên tập lại giọng văn thương hiệu.

Ngược lại, đề xuất dùng AI tự soạn **hướng dẫn liều dùng thuốc kê đơn cho người cao tuổi (`FPT_AI_004`)** được khoanh vùng rủi ro mức `Cao - Y te` vì LLM sinh từ theo xác suất thống kê chứ không nắm bệnh sử cá nhân hay tương tác dược lý lâm sàng. Tương tự, tác vụ **phê duyệt hoàn tiền ngoài chính sách bảo hành laptop (`FPT_AI_006`)** thuộc rủi ro `Cao - Tai chinh` đòi hỏi thẩm quyền của quản lý cửa hàng. Nhờ đó, FPT Retail ban hành quy tắc nhất quán: tận dụng LLM để tăng tốc soạn thảo và tổng hợp thông tin có sẵn, đồng thời nghiêm cấm dùng văn bản AI tự sinh làm quyết định y tế hay cam kết tài chính khi chưa qua thẩm định chuyên môn.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("target", "Hệ khái niệm AI – GenAI – LLM", "AI tạo sinh là nhánh của AI chuyên tạo mới nội dung, trong đó LLM là mô hình cốt lõi đọc hiểu và sinh ngôn ngữ tự nhiên."),
    ("pulse", "Nguyên lý Xác suất & Ngữ cảnh", "LLM tách văn bản thành Token, xử lý trong Cửa sổ ngữ cảnh và sinh phản hồi bằng cơ chế dự đoán từ tiếp theo có xác suất cao nhất."),
    ("shield", "Kiểm soát Ảo giác thông tin", "Nhận diện rõ hiện tượng Hallucination và giới hạn trách nhiệm pháp lý giúp nhân sự luôn đối chiếu dữ liệu gốc trước khi sử dụng."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi mới tiếp cận AI tạo sinh trong công việc, người dùng thường gặp những nhận thức sai lầm cần lưu ý nguy cơ sau:",
    "Sai lầm phổ biến nhất là đánh đồng sự trôi chảy ngôn từ với tính chính xác sự thật, dẫn đến sao chép nguyên văn số liệu hoặc điều khoản do LLM tự suy diễn vào báo cáo chính thức mà không kiểm tra chéo. Bên cạnh đó, việc dùng LLM tính nhẩm bảng tài chính hàng trăm dòng hoặc kéo dài một phiên hội thoại qua quá nhiều chủ đề rời rạc sẽ làm nhiễu cửa sổ ngữ cảnh và giảm độ chính xác.",
    "Để khai thác Mô hình ngôn ngữ lớn an toàn và đạt hiệu suất cao ngay từ đầu, doanh nghiệp nên:",
    "Định vị AI tạo sinh là trợ lý khởi tạo bản nháp, tổng hợp văn bản và gợi ý góc nhìn chứ không phải nguồn sự thật gốc duy nhất. Khi xử lý nghiệp vụ nội bộ, nhân sự cần cung cấp trực tiếp văn bản quy định liên quan vào câu lệnh và mở phiên trò chuyện mới cho từng chủ đề độc lập để giữ cửa sổ ngữ cảnh sạch sẽ."
)}

## 7. Tài liệu tham khảo

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
2. Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). Attention is all you need. *Advances in Neural Information Processing Systems (NeurIPS)*, 30, 5998–6008.
3. Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., & Fung, P. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys*, 55(12), 1–38.
4. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
""",

    # =========================================================================
    # SESSION 01 - LESSON 02
    # =========================================================================
    r"Session 01 - Tổng quan về AI tạo sinh\Bai_Doc\AI101_S01_L02_Reading.md": f"""# Lesson 2: Ứng dụng AI trong doanh nghiệp

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân loại bốn nhóm ứng dụng trọng tâm của AI tạo sinh trong vận hành, tiếp thị, chăm sóc khách hàng, nhân sự và kế toán nội bộ.
- Vận dụng bộ tiêu chí đánh giá tác vụ để xác định công việc nên giao cho AI hỗ trợ và công việc cần hạn chế tự động hóa.
- Thiết lập cơ chế phân định trách nhiệm giữa con người và AI theo nguyên tắc {dfn("Human-in-the-Loop (HITL)", "Mô hình quản trị đặt con người giữ vai trò trung tâm rà soát, hiệu chỉnh và phê duyệt cuối cùng đối với đầu ra của hệ thống AI.")}.

{conn_box("Ở Bài học 1, bạn đã nắm được nguyên lý dự đoán xác suất và giới hạn tự nhiên của Mô hình ngôn ngữ lớn. Bước sang Bài học 2, chúng ta chuyển từ góc nhìn công nghệ sang góc nhìn quản trị vận hành: cách rà soát danh mục đầu việc hằng ngày của phòng ban để chọn đúng điểm rơi ứng dụng AI tiết kiệm thời gian cao nhất mà vẫn phân quyền trách nhiệm rạch ròi giữa nhân sự và máy móc.")}

## 2. FPT Retail và bài toán phân loại 120 tác vụ nghiệp vụ để triển khai AI có kiểm soát

Tiếp nối giai đoạn chuẩn hóa nhận thức, Ban Chuyển đổi số FPT Retail tiến hành kiểm toán chi tiết tệp `fpt_retail_ai_usecases_audit.csv` gồm **120 tác vụ thực tế** tại 6 bộ phận thuộc FPT Shop và Nhà thuốc Long Châu, với tổng thời gian xử lý thủ công lên tới **5.300 phút** (trung bình **44,17 phút/tác vụ**).

```mermaid
flowchart LR
    A["Danh mục 120 tác vụ (5.300 phút thủ công)"] --> B["Khảo sát ẩn danh FPT_AI_005 (60 phút)"]
    A --> C["Hóa đơn nhà cung cấp FPT_AI_003 (55 phút)"]
    A --> D["Hoàn tiền ngoại lệ FPT_AI_006 (35 phút)"]
    B --> E{"Phân quyền kiểm soát thế nào?"}
    C --> E
    D --> E
```

Áp lực đặt ra là các trưởng bộ phận đều muốn rút ngắn nhanh thời gian làm hồ sơ, nhưng mức độ rủi ro giữa các đầu việc lại rất khác biệt: tổng hợp khảo sát 500 khách hàng ẩn danh (`FPT_AI_005`) hoàn toàn khác với trích xuất số tiền hóa đơn nhà cung cấp (`FPT_AI_003`) hay duyệt chi hoàn tiền laptop ngoài chính sách (`FPT_AI_006`). Làm thế nào để doanh nghiệp xây dựng bộ tiêu chí sàng lọc đầu việc khoa học và thiết lập các tầng kiểm duyệt con người tương xứng với từng mức độ rủi ro?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Hệ sinh thái ứng dụng AI trong kinh doanh và mô hình phối hợp Người – Máy

Trong điều hành thường nhật, chuyên viên các phòng ban thường tiêu tốn lượng lớn thời gian cho các tác vụ hành chính lặp lại như đọc tóm tắt chuỗi thư điện tử, nhập liệu chứng từ và soạn thông báo định kỳ. Khi thiếu khung phân loại bài bản, nhân sự dễ áp dụng công cụ manh mún: mất nhiều giờ cố dùng AI giải quyết các phán quyết ngoại lệ phức tạp, nhưng lại bỏ qua hàng loạt tác vụ chuẩn hóa văn bản có thể rút ngắn hơn một nửa thời gian thao tác.

Về mặt quản trị rủi ro, việc triển khai AI thiếu ranh giới trách nhiệm dễ dẫn đến tình trạng đùn đẩy lỗi khi phát sinh sự cố khách hàng. Nếu nhân viên gửi thẳng nội dung do máy sinh ra cho đối tác mà không qua bước kiểm duyệt chuyên môn, những sai sót về tỷ lệ chiết khấu, điều kiện đổi trả hay hướng dẫn sử dụng sản phẩm sẽ làm tăng chi phí bồi hoàn và ảnh hưởng trực tiếp đến uy tín tổ chức.

### 3.1. Các nhóm ứng dụng AI tạo sinh phổ biến trong hoạt động doanh nghiệp

{visual_card_block("Bốn Nhóm Ứng Dụng Trọng Tâm Của AI Tạo Sinh Trong Doanh Nghiệp", "grid", 2, [
    ("rose", "doc", "1. SÁNG TẠO & BIÊN TẬP NỘI DUNG", "Marketing & Truyền thông", "<strong>Đặc trưng:</strong> Khởi tạo bản nháp bài đăng đa kênh, email khuyến mãi, kịch bản tư vấn và mô tả sản phẩm.", "<strong>Giá trị:</strong> Xóa bỏ rào cản trang trắng, tạo nhanh nhiều phương án tiêu đề để lựa chọn."),
    ("amber", "layers", "2. TỔNG HỢP & TÓM TẮT THÔNG TIN", "Văn phòng & CSKH", "<strong>Đặc trưng:</strong> Cô đọng lịch sử trao đổi khách hàng, biên bản họp hoặc báo cáo khảo sát nhiều trang.", "<strong>Giá trị:</strong> Nắm bắt nhanh điểm nghẽn chính để bàn giao ca làm việc mạch lạc."),
    ("blue", "search", "3. TRÍCH XUẤT & PHÂN LOẠI DỮ LIỆU", "Vận hành & Kế toán", "<strong>Đặc trưng:</strong> Tách trường thông tin từ văn bản tự do, chứng từ ảnh chụp và gắn nhãn sắc thái phản hồi.", "<strong>Giá trị:</strong> Chuyển dữ liệu phi cấu trúc sang bảng chuẩn để đưa vào phân tích."),
    ("emerald", "user", "4. HỖ TRỢ TRI THỨC & ĐÀO TẠO", "Nhân sự & Tuyến đầu", "<strong>Đặc trưng:</strong> Tra cứu nhanh quy trình tác nghiệp chuẩn, tạo câu hỏi ôn tập và đóng vai khách hàng giả lập.", "<strong>Giá trị:</strong> Rút ngắn thời gian hội nhập nghiệp vụ cho nhân viên mới tại cửa hàng."),
])}

Theo McKinsey & Company (2023) và Davenport & Mittal (2023), thế mạnh cốt lõi của cả bốn nhóm ứng dụng trên nằm ở năng lực xử lý {dfn("Dữ liệu phi cấu trúc (Unstructured Data)", "Dữ liệu chưa được tổ chức thành hàng cột cố định như email, tin nhắn tự do, biên bản họp hoặc ảnh chụp chứng từ.")} và hỗ trợ tra cứu {dfn("Quy trình vận hành chuẩn (SOP - Standard Operating Procedure)", "Văn bản hướng dẫn tuần tự từng bước thực hiện công việc thống nhất trong doanh nghiệp.")}. Nhờ giải phóng nhân sự khỏi khâu sơ chế văn bản thủ công, doanh nghiệp tập trung được nguồn lực cho hoạt động tư vấn thấu cảm và ra quyết định chiến lược.

### 3.2. Khung tiêu chí xác định công việc phù hợp để AI hỗ trợ

Để lựa chọn đúng tác vụ có hiệu suất cao và kiểm soát tốt {dfn("Ngưỡng chấp nhận rủi ro (Risk Tolerance)", "Mức độ sai lệch tối đa mà một quy trình nghiệp vụ có thể dung thứ mà không gây thiệt hại nghiêm trọng về pháp lý, tài chính hay sức khỏe.")}, nhà quản lý đối chiếu từng đầu việc qua bốn tiêu chí:

{md_table('''| Tiêu chí đánh giá | Công việc rất phù hợp để AI hỗ trợ | Công việc hạn chế hoặc do con người đảm nhiệm chính |
| :--- | :--- | :--- |
| **1. Tần suất & Tính quy luật** | Lặp lại hằng ngày/tuần với cấu trúc đầu ra tương đồng (tóm tắt phiếu ghi nhận, phân nhóm khảo sát). | Sự kiện cá biệt hiếm gặp, đàm phán chiến lược cấp cao hoặc xử lý khủng hoảng truyền thông. |
| **2. Sự sẵn có dữ liệu đầu vào** | Thông tin cần xử lý đã nằm rõ ràng trong văn bản, bảng biểu hoặc tài liệu chính sách đính kèm. | Đòi hỏi nắm bắt bối cảnh ngầm định bất thành văn, quan hệ đối ngoại tế nhị hoặc kiểm tra hiện trường. |
| **3. Hậu quả nếu có sai số** | Lỗi sai dễ phát hiện bằng mắt thường khi đọc rà soát bản nháp trong vài phút trước khi gửi. | Sai sót nhỏ gây hệ quả nghiêm trọng về sức khỏe y tế, cam kết tài chính lớn hoặc tranh chấp pháp lý. |
| **4. Thẩm quyền & Thấu cảm** | Truyền đạt thông tin tiêu chuẩn, hướng dẫn thao tác rõ ràng, tổng hợp số liệu sơ bộ. | Cần sự đồng cảm sâu sắc với khách hàng bức xúc hoặc cần chữ ký chịu trách nhiệm cá nhân. |''')}

### 3.3. Phân định trách nhiệm giữa con người và AI theo nguyên tắc Human-in-the-Loop

Theo khung quản trị rủi ro NIST AI RMF (NIST, 2023), AI có thể hỗ trợ thực thi tác vụ nhưng {dfn("Trách nhiệm giải trình (Accountability)", "Nghĩa vụ pháp lý và quản trị của nhân sự phê duyệt cuối cùng đối với tính chính xác và hệ quả của sản phẩm đầu ra.")} luôn thuộc về con người 100%. Nhằm ngăn ngừa hiện tượng {dfn("Sự chủ quan do tự động hóa (Automation Complacency)", "Tâm lý lơ là bỏ qua bước kiểm tra đối chiếu chứng từ gốc sau một thời gian thấy hệ thống AI hoạt động trôi chảy.")}, doanh nghiệp thiết lập {dfn("Ma trận phân quyền quản trị AI (AI Governance Matrix)", "Khung phân tầng mức độ can thiệp và kiểm duyệt bắt buộc của con người tương ứng với cấp độ rủi ro của từng nhóm tác vụ.")} gồm ba cấp độ:
- **Cấp độ 1 – AI tạo bản nháp, con người biên tập:** Áp dụng cho việc rủi ro thấp (soạn khung email, tóm tắt phản hồi ẩn danh); AI khởi tạo 70%–80% khung nội dung, nhân sự hiệu chỉnh câu chữ trước khi gửi.
- **Cấp độ 2 – AI trích xuất, con người đối chiếu gốc:** Áp dụng cho việc rủi ro trung bình (trích xuất hóa đơn, gom nhóm khảo sát); nhân sự bắt buộc kiểm dò các con số trọng yếu với chứng từ gốc.
- **Cấp độ 3 – Con người quyết định 100%:** Áp dụng cho việc rủi ro cao về y tế, tài chính ngoại lệ hoặc pháp lý; AI chỉ hỗ trợ tra cứu văn bản nền, quyền phán quyết thuộc hoàn toàn về nhân sự có thẩm quyền.

```mermaid
flowchart TD
    A["Tiếp nhận tác vụ phòng ban"] --> B{"Đánh giá mức độ rủi ro sai số"}
    B -->|"Rủi ro thấp"| C["Cấp 1: AI tạo bản nháp - Nhân sự biên tập"]
    B -->|"Rủi ro trung bình"| D["Cấp 2: AI trích xuất - Nhân sự đối chiếu gốc"]
    B -->|"Rủi ro cao"| E["Cấp 3: Con người thẩm định và quyết định 100%"]
    C --> F["Con người chịu trách nhiệm giải trình cuối cùng"]
    D --> F
    E --> F
```

### 3.4. Quy trình chung rà soát và phân công tác vụ cho AI trong phòng ban (Standard General Workflow)

Trưởng bộ phận hoặc chuyên viên nghiệp vụ triển khai AI có kiểm soát qua 4 bước chuẩn:
1. **Bước 1 – Kiểm kê danh mục đầu việc:** Liệt kê các tác vụ tốn nhiều thời gian kèm thời lượng thủ công trung bình và định dạng dữ liệu đầu vào.
2. **Bước 2 – Chấm điểm hiệu suất và rủi ro:** Đánh giá song song số phút có thể tiết kiệm và mức độ rủi ro ảo giác hoặc bảo mật thông tin.
3. **Bước 3 – Gán cấp độ quản trị HITL:** Xếp từng đầu việc vào đúng một trong ba cấp độ kiểm soát tương ứng.
4. **Bước 4 – Đo lường thực nghiệm và ban hành SOP:** Chạy thí điểm quy mô nhỏ, đo thời gian tiết kiệm thực tế và thống nhất quy định kiểm duyệt đầu ra.

## 4. Ma trận phân quyền tác vụ và hiệu quả tiết kiệm 2.960 phút làm việc tại FPT Retail

Áp dụng mô hình ba cấp độ Human-in-the-Loop lên **120 tác vụ** trong tệp `fpt_retail_ai_usecases_audit.csv`, FPT Retail đã thiết lập quy chế phân quyền rõ ràng cho FPT Shop và Nhà thuốc Long Châu. Ở **Cấp độ 1** (rủi ro thấp), tác vụ tổng hợp bảng khảo sát dịch vụ 500 khách hàng ẩn danh tại Kế toán Nội bộ (`FPT_AI_005`) giảm thời gian từ **60 phút xuống 27 phút** nhờ AI gom nhóm nhanh chủ đề góp ý. Ở **Cấp độ 2** (rủi ro trung bình), tác vụ trích xuất hóa đơn nhà cung cấp từ ảnh chụp tại Marketing Bán lẻ (`FPT_AI_003`) giảm từ **55 phút xuống 24 phút**, trong đó chuyên viên dành thời gian kiểm dò từng con số thanh toán với ảnh gốc. Ở **Cấp độ 3** (rủi ro cao), các ca tư vấn thuốc kê đơn (`FPT_AI_004`) và duyệt hoàn tiền ngoài chính sách (`FPT_AI_006`) được khóa chặt thẩm quyền tại dược sĩ có chứng chỉ và quản lý cửa hàng.

Tổng kết trên toàn bộ 120 bản ghi kiểm toán, mô hình phân công có kiểm soát giúp FPT Retail giảm tổng thời gian xử lý từ **5.300 phút xuống 2.340 phút**, tiết kiệm **2.960 phút làm việc** (cải thiện hiệu suất thời gian **55,8%**) mà không phát sinh sự cố sai lệch chuyên môn y tế hay thất thoát chi phí hoàn tiền.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("grid", "Bốn Nhóm Ứng Dụng Cốt Lõi", "AI tạo sinh phát huy giá trị cao nhất ở soạn thảo nội dung, tóm tắt tài liệu dài, trích xuất phân loại dữ liệu và hỗ trợ đào tạo nội bộ."),
    ("check", "Tiêu Chí Chọn Việc Cho AI", "Ưu tiên công việc lặp lại theo quy luật, sẵn có văn bản đầu vào, dễ rà soát lỗi và không đòi hỏi phán quyết pháp lý đặc thù."),
    ("user", "Quản Trị Human-in-the-Loop", "Phân tầng 3 cấp độ kiểm soát theo rủi ro, trong đó con người luôn giữ quyền phê duyệt cuối cùng và chịu trách nhiệm giải trình 100%."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi triển khai ứng dụng AI trong doanh nghiệp, các phòng ban cần đặc biệt lưu ý nguy cơ từ những sai lầm quản trị sau:",
    "Nguy cơ thứ nhất là tự động hóa thiếu chọn lọc, giao phó các khiếu nại nhạy cảm hoặc duyệt chi ngoại lệ cho AI phản hồi thẳng tới khách hàng. Nguy cơ thứ hai là tâm lý chủ quan sau vài tuần đầu thấy AI viết mạch lạc nên bỏ qua bước đối chiếu số liệu chứng từ gốc, tạo kẽ hở cho sai sót tài chính lọt ra bên ngoài.",
    "Để xây dựng mô hình phối hợp Người – Máy bền vững và hiệu quả, doanh nghiệp nên:",
    "Khởi đầu từ các tác vụ tần suất cao, cấu trúc rõ ràng và rủi ro thấp để nhân sự rèn phản xạ kiểm duyệt chất lượng. Ban hành ma trận phân quyền minh bạch quy định rõ trường dữ liệu nào bắt buộc đối soát gốc, đồng thời gắn trách nhiệm cuối cùng cho cá nhân ký duyệt hoặc gửi kết quả đi."
)}

## 7. Tài liệu tham khảo

1. Davenport, T. H., & Mittal, N. (2023). *All-in on AI: How Smart Companies Win Big with Artificial Intelligence*. Harvard Business Review Press.
2. McKinsey & Company. (2023). *The Economic Potential of Generative AI: The Next Productivity Frontier*. McKinsey Global Institute.
3. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
4. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
""",

    # =========================================================================
    # SESSION 01 - LESSON 03
    # =========================================================================
    r"Session 01 - Tổng quan về AI tạo sinh\Bai_Doc\AI101_S01_L03_Reading.md": f"""# Lesson 3: Làm quen với Google Gemini

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Sử dụng thành thạo các tính năng cơ bản trên giao diện Google Gemini gồm tách phiên hội thoại theo chủ đề, tinh chỉnh phản hồi, kiểm chứng nguồn và xuất dữ liệu sang bộ công cụ văn phòng.
- Khai thác năng lực {dfn("Tương tác đa phương thức (Multimodal Interaction)", "Khả năng của mô hình AI tiếp nhận, đối chiếu và xử lý đồng thời nhiều định dạng dữ liệu như văn bản, hình ảnh và tệp tài liệu bảng biểu.")} để xử lý chứng từ và tài liệu kinh doanh.
- Nhận diện đúng các nhóm {dfn("Thông tin định danh cá nhân (PII - Personally Identifiable Information)", "Dữ liệu gắn với danh tính một cá nhân cụ thể như họ tên kèm số điện thoại, CCCD, địa chỉ riêng, hồ sơ y tế hoặc tài khoản ngân hàng.")} và thực hiện ẩn danh hóa an toàn trước khi tải dữ liệu lên AI.

{conn_box("Sau khi nắm vững nguyên lý xác suất của LLM ở Bài 1 và mô hình phân quyền Human-in-the-Loop ở Bài 2, Bài học 3 đưa bạn đi trực tiếp vào nền tảng thực hành cốt lõi của học phần là Google Gemini. Bạn sẽ làm chủ cách kết hợp văn bản, hình ảnh, tệp dữ liệu trong một luồng làm việc liền mạch đi đôi với hàng rào bảo mật thông tin khách hàng ngay từ thao tác đầu tiên.")}

## 2. FPT Retail và bài toán xử lý dữ liệu đa định dạng kèm bảo mật thông tin khách hàng

Khi triển khai thí điểm công cụ AI tại FPT Shop và Nhà thuốc Long Châu, dữ liệu thực tế trong tệp `fpt_retail_ai_usecases_audit.csv` bao gồm đồng thời ba định dạng: tin nhắn văn bản (`FPT_AI_001`), ảnh chụp hóa đơn giao hàng của nhà cung cấp (`FPT_AI_003`) và bảng khảo sát dịch vụ 500 khách hàng (`FPT_AI_005`). Google Gemini được chọn làm công cụ chuẩn nhờ khả năng đọc hiểu cả ba định dạng này và kết nối trực tiếp với Google Docs, Google Sheets.

```mermaid
flowchart LR
    A["Dữ liệu thực tế FPT Retail (Văn bản, Ảnh chụp, Tệp bảng)"] --> B{"Kiểm tra nhãn PII_Sensitivity"}
    B -->|"Không chứa PII (FPT_AI_003)"| C["Đưa lên Google Gemini trích xuất nhanh"]
    B -->|"Có PII nhạy cảm (FPT_AI_008, FPT_AI_012)"| D["Nguy cơ rò rỉ dữ liệu nếu tải nguyên bản"]
```

Tuy nhiên, kết quả rà soát cột `PII_Sensitivity` cảnh báo hàng chục tác vụ gắn nhãn `Co_PII_Can_An_Danh` như danh sách khách hàng thân thiết Long Châu (`FPT_AI_008`) hay biên bản hoàn tiền laptop có kèm số điện thoại và số tài khoản người mua (`FPT_AI_012`). Làm thế nào để nhân sự khai thác tối đa sức mạnh xử lý đa phương thức trên Google Gemini mà vẫn bảo đảm tuân thủ nghiêm ngặt quy định bảo vệ dữ liệu cá nhân và bí mật doanh nghiệp?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Khai thác Google Gemini đa phương thức và nguyên tắc bảo mật dữ liệu doanh nghiệp

Trong công việc văn phòng hằng ngày, nhân sự thường mất nhiều thời gian chuyển đổi thủ công giữa các định dạng tài liệu: nhìn ảnh chụp biên nhận để gõ lại từng dòng vào bảng tính hoặc chép tóm tắt tệp PDF dài sang báo cáo. Khi chưa nắm rõ tính năng đa phương thức, người dùng chỉ xem công cụ AI như ô hỏi đáp chữ viết đơn thuần, bỏ lỡ khả năng trích xuất trực tiếp từ hình ảnh và tệp bảng biểu.

Ở chiều ngược lại, sự tiện lợi của thao tác kéo – thả tệp tài liệu và ảnh chụp màn hình lên nền tảng trực tuyến lại làm gia tăng nguy cơ rò rỉ dữ liệu nội bộ. Chỉ một thao tác bất cẩn tải bảng danh sách khách hàng chưa xóa số điện thoại hay hợp đồng chưa công bố lên tài khoản công cộng cũng có thể vi phạm quy định pháp luật về dữ liệu cá nhân và gây tổn hại nghiêm trọng đến uy tín thương hiệu.

### 3.1. Tổng quan giao diện và các tính năng cơ bản của Google Gemini

**Google Gemini** (`gemini.google.com`) là trợ lý AI tạo sinh kết nối chặt chẽ với hệ sinh thái {dfn("Google Workspace", "Bộ công cụ làm việc trực tuyến của Google gồm Gmail, Google Docs, Google Sheets, Google Slides và Google Drive.")} (Google Cloud, 2024). Bốn tính năng cốt lõi người dùng cần làm chủ gồm:
1. **Quản lý phiên hội thoại độc lập (`+ New chat`):** Mở phiên mới cho từng đầu việc riêng biệt để tránh hiện tượng {dfn("Nhiễm chéo ngữ cảnh (Context Contamination)", "Tình trạng dữ liệu hoặc quy tắc của công việc cũ trong cùng cuộc trò chuyện làm sai lệch câu trả lời của công việc mới.")}, kết hợp đổi tên (`Rename`) và ghim (`Pin`) các luồng quan trọng.
2. **Hộp nhập lệnh đính kèm tệp (`+ Add files`):** Cho phép kết hợp câu lệnh văn bản với tệp ảnh (`.png`, `.jpg`) hoặc tài liệu (`.pdf`, `.docx`, `.csv`) tải từ máy tính và Google Drive.
3. **Tinh chỉnh và đối chiếu nguồn ({dfn("Double-check response", "Tính năng biểu tượng chữ G trên Google Gemini tự động đối chiếu các mệnh đề trong câu trả lời với kết quả tìm kiếm Google để đánh dấu thông tin có nguồn xác thực.")}):** Dùng `Modify response` để điều chỉnh độ dài, giọng văn chuyên nghiệp và nhấn nút chữ `G` để kiểm tra nguồn xác thực công khai.
4. **Xuất kết quả sang bảng tính và tài liệu:** Nhấn `Export to Sheets` dưới chân bảng kết quả hoặc `Export to Docs` để chuyển dữ liệu sang văn bản làm việc mà không vỡ định dạng.

### 3.2. Tương tác đa phương thức với văn bản, hình ảnh và tệp tài liệu

{visual_card_block("Ba Phương Thức Tương Tác Dữ Liệu Đầu Vào Trên Google Gemini", "image", 3, [
    ("blue", "chat", "1. TƯƠNG TÁC VĂN BẢN", "Text Modality", "<strong>Đầu vào:</strong> Hội thoại ẩn danh, ghi chú cuộc họp, bản nháp email hoặc mô tả yêu cầu nghiệp vụ.", "<strong>Ứng dụng:</strong> Biên tập văn phong thương mại, dịch thuật, phân nhóm ý định khách hàng."),
    ("amber", "image", "2. TƯƠNG TÁC HÌNH ẢNH", "Image Modality", "<strong>Đầu vào:</strong> Ảnh chụp hóa đơn giao hàng phẳng rõ, sơ đồ bảng trắng, ảnh quầy kệ trưng bày.", "<strong>Ứng dụng:</strong> Chuyển chữ trên ảnh thành bảng số liệu, chuyển phác thảo thành quy trình."),
    ("emerald", "doc", "3. TƯƠNG TÁC TÀI LIỆU", "Document & Sheet", "<strong>Đầu vào:</strong> Sổ tay quy định PDF, báo cáo DOCX hoặc tệp dữ liệu khảo sát khách hàng CSV sạch.", "<strong>Ứng dụng:</strong> Hỏi đáp bám sát tài liệu gốc, đối chiếu điều khoản và tổng hợp xu hướng."),
])}

Nhờ kiến trúc {dfn("Đa phương thức gốc (Natively Multimodal)", "Kiến trúc mô hình được huấn luyện trực tiếp trên nhiều loại dữ liệu văn bản, hình ảnh, âm thanh ngay từ gốc thay vì ghép nối các phần mềm rời rạc.")}, Gemini có thể đối chiếu chéo thông tin giữa ảnh chụp chứng từ với bảng danh mục đính kèm trong cùng một lượt xử lý.

### 3.3. Nguyên tắc bảo mật thông tin và ẩn danh hóa dữ liệu nhạy cảm (PII)

Theo Nghị định 13/2023/NĐ-CP về Bảo vệ dữ liệu cá nhân và khung quản trị NIST (2023), trước khi đưa dữ liệu lên công cụ AI công cộng, nhân sự bắt buộc phân loại {dfn("Dữ liệu cá nhân nhạy cảm (Sensitive PII)", "Thông tin gắn liền quyền riêng tư đặc biệt như hồ sơ bệnh án, đơn thuốc, bảng lương cá nhân, số tài khoản và sao kê ngân hàng.")} và thực hiện {dfn("Ẩn danh hóa dữ liệu (Data Anonymization)", "Quá trình xóa bỏ hoặc thay thế các trường định danh thật bằng mã giả lập như KH_001 trước khi đưa dữ liệu vào công cụ xử lý.")}:

{md_table('''| Nhóm dữ liệu cần bảo vệ | Ví dụ thực tế trong doanh nghiệp | Quy tắc xử lý bắt buộc trước khi đưa vào AI |
| :--- | :--- | :--- |
| **1. Định danh cá nhân cơ bản** | Họ tên đầy đủ đi kèm số điện thoại, địa chỉ nhà riêng, email cá nhân, số CCCD. | **Không tải nguyên bản.** Xóa cột định danh hoặc thay bằng mã giả lập `KH_001`, `[SDT_AN_DANH]`. |
| **2. Dữ liệu cá nhân nhạy cảm** | Đơn thuốc, bệnh lý cá nhân, bảng lương chi tiết, số tài khoản và sao kê thẻ. | **Nghiêm cấm tải lên AI công cộng.** Tách bỏ hoàn toàn thông tin gắn danh tính cá nhân. |
| **3. Bí mật thương mại nội bộ** | Hợp đồng chưa công bố, bảng chiết khấu nhà cung cấp, biên bản chiến lược giá. | Thay tên đối tác bằng `Đối tác A` và thay con số mật bằng biến giữ chỗ `[GIA_TRI_HOP_DONG]`. |
| **4. Thông tin xác thực kỹ thuật** | Mật khẩu phần mềm POS/CRM, mã OTP, khóa kết nối hệ thống nội bộ. | **Tuyệt đối không nhập** vào cửa sổ trò chuyện AI trong mọi tình huống. |''')}

### 3.4. Quy trình chung thao tác an toàn trên công cụ AI tạo sinh công cộng (Standard General Workflow)

```mermaid
flowchart LR
    A["1. Quét PII và Bí mật kinh doanh"] --> B["2. Ẩn danh hóa trên bản sao tệp"]
    B --> C["3. Tải tệp sạch và gửi yêu cầu trên Gemini"]
    C --> D["4. Đối chiếu gốc và Xuất sang Docs/Sheets"]
```

1. **Bước 1 – Rà soát an toàn đầu vào:** Kiểm tra toàn bộ văn bản, các cột CSV và các góc ảnh chụp xem có chứa tên thật, số điện thoại hay thông tin mật không.
2. **Bước 2 – Làm sạch dữ liệu trên bản sao:** Tạo bản sao tệp, xóa cột PII không cần thiết hoặc che mờ vùng thông tin cá nhân trên ảnh.
3. **Bước 3 – Gửi yêu cầu đa phương thức rõ ràng:** Mở phiên chat mới, đính kèm tệp sạch và nêu rõ các cột cần trích xuất kèm quy tắc cảnh báo chỗ chữ mờ.
4. **Bước 4 – Kiểm chứng và xuất kết quả:** Đối chiếu số liệu trọng yếu với chứng từ gốc trước khi xuất sang Google Sheets hoặc Google Docs.

### 3.5. Hướng dẫn từng bước thao tác thực hành trên Google Gemini

1. **Bước 1 – Mở phiên sạch:** Truy cập `https://gemini.google.com`, nhấp **`+ New chat`** ở thanh bên trái và chọn **`Rename`** đặt tên phiên theo đầu việc.
2. **Bước 2 – Khử PII thủ công trên bản sao:** Trên Google Sheets chọn **`File -> Make a copy`**, nhấp chuột phải xóa các cột Họ tên, Số điện thoại, Email (hoặc dùng `Ctrl + H` tìm và thay thế chuỗi nhạy cảm bằng `[DA_AN_DANH]`), tải xuống tệp `.csv`. Với ảnh chứng từ, dùng công cụ hình chữ nhật màu tối che kín góc thông tin người mua.
3. **Bước 3 – Đính kèm tệp:** Nhấp dấu **`+` (`Add files`)** dưới khung nhập lệnh -> chọn **`Upload files`** hoặc **`Add from Drive`** để tải ảnh/tài liệu sạch lên.
4. **Bước 4 – Gửi lệnh và kiểm chứng:** Dùng **`Shift + Enter`** xuống dòng ghi rõ các cột cần xuất và yêu cầu ghi `[Không đọc được]` nếu ảnh mờ; sau khi nhận phản hồi, nhấn nút chữ **`G` (`Double-check response`)** để rà soát các thông tin tra cứu ngoài.
5. **Bước 5 – Xuất định dạng chuẩn:** Nhấn **`Export to Sheets`** dưới bảng dữ liệu hoặc **`Share & export -> Export to Docs`** để lưu báo cáo.

## 4. Chuẩn hóa quy trình làm việc đa phương thức và lọc dữ liệu PII trên Google Gemini tại FPT Retail

Áp dụng quy trình làm việc an toàn trên Google Gemini cho tệp `fpt_retail_ai_usecases_audit.csv`, bộ phận Marketing Bán lẻ FPT Retail khi xử lý tác vụ **trích xuất hóa đơn nhà cung cấp từ ảnh chụp (`FPT_AI_003` – nhãn `Khong_PII`)** chỉ cần tải ảnh chứng từ rõ nét lên phiên chat mới kèm yêu cầu xuất bảng 5 cột (*Mã hóa đơn, Ngày phát hành, Mặt hàng, Số lượng, Thành tiền trước thuế*) và ghi chú `[Cần kiểm tra chứng từ gốc]` nếu chữ mờ. Chuyên viên nhấn **Export to Sheets**, đối chiếu cột tổng tiền và hoàn thành trong **24 phút** thay vì 55 phút nhập tay.

Với các tác vụ gắn nhãn `Co_PII_Can_An_Danh` như **soạn thông báo ưu đãi khách hàng thân thiết Long Châu (`FPT_AI_008`)** hay **tổng hợp khảo sát 500 khách hàng (`FPT_AI_005`)**, nhân sự xóa toàn bộ cột Số điện thoại, Email và Họ tên trên bản sao trước khi đưa tệp CSV ẩn danh lên Gemini tổng hợp xu hướng, hoặc yêu cầu Gemini soạn mẫu nội dung chứa biến `[Tên_Khách_Hàng]` rồi đưa về phần mềm CRM nội bộ trộn thư tự động, bảo đảm an toàn dữ liệu 100%.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("layers", "Làm Chủ Không Gian Gemini", "Tách phiên hội thoại độc lập theo chủ đề, tận dụng tinh chỉnh văn phong, kiểm chứng nguồn nút G và xuất thẳng sang Docs/Sheets."),
    ("image", "Tương Tác Đa Phương Thức", "Kết hợp linh hoạt văn bản, hình ảnh chụp chứng từ và tệp PDF/CSV sạch giúp rút ngắn đáng kể thời gian nhập liệu và tổng hợp."),
    ("lock", "Bảo Mật & Ẩn Danh Hóa PII", "Tuyệt đối không tải thông tin định danh cá nhân hay bí mật kinh doanh lên AI công cộng; luôn xóa hoặc mã hóa PII trên bản sao trước."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi thao tác với hình ảnh và tài liệu trên Google Gemini, người dùng cần lưu ý nguy cơ từ các lỗi sai thường gặp sau:",
    "Lỗi nghiêm trọng nhất là chụp toàn màn hình phần mềm quản lý đơn hàng hoặc đơn thuốc còn hiển thị góc chứa họ tên, số điện thoại khách hàng rồi tải thẳng lên cửa sổ chat. Ngoài ra, việc tải ảnh chụp nghiêng mờ mà không dặn AI cảnh báo ô khó đọc dễ khiến mô hình nhận diện nhầm chữ số hàng đơn vị trên hóa đơn.",
    "Để sử dụng Google Gemini hiệu quả và tuân thủ chặt chẽ an toàn thông tin, doanh nghiệp nên:",
    "Thực hiện nghiêm quy tắc làm sạch trước khi tải lên trên bản sao dữ liệu, luôn chèn điều kiện yêu cầu Gemini đánh dấu rõ vùng chữ mờ thay vì tự ước đoán con số, đồng thời đối chiếu lại các trường số tiền trọng yếu trên Google Sheets với chứng từ gốc."
)}

## 7. Tài liệu tham khảo

1. Google Cloud. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google Workspace & Gemini Documentation.
2. Chính phủ. (2023). *Nghị định số 13/2023/NĐ-CP về Bảo vệ dữ liệu cá nhân*.
3. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
4. Davenport, T. H., & Mittal, N. (2023). *All-in on AI: How Smart Companies Win Big with Artificial Intelligence*. Harvard Business Review Press.
""",

    # =========================================================================
    # SESSION 02 - LESSON 01
    # =========================================================================
    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L01_Reading.md": f"""# Lesson 1: Tư duy giao tiếp với AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích cơ chế AI tạo sinh tiếp nhận câu lệnh, giải mã ngữ cảnh và thu hẹp không gian xác suất để sinh phản hồi.
- Phân tích mối quan hệ nhân quả giữa chất lượng thông tin đầu vào và độ chính xác đầu ra theo nguyên lý {dfn("GIGO (Garbage In, Garbage Out)", "Nguyên lý quản trị dữ liệu khẳng định đầu vào kém chất lượng hoặc mơ hồ tất yếu dẫn đến kết quả đầu ra sai lệch.")}.
- Nhận diện 5 lỗi giao tiếp phổ biến với AI trong công việc kinh doanh và áp dụng quy trình rà soát câu lệnh trước khi gửi.

{conn_box("Ở Session 01, bạn đã nắm vững nguyên lý dự đoán đơn vị từ theo xác suất của Mô hình ngôn ngữ lớn, cách tương tác đa phương thức trên Google Gemini và quy tắc ẩn danh hóa thông tin nhạy cảm PII tại FPT Retail. Bước sang Session 02 cùng bài toán thực tế tại thương hiệu Coolmate, chúng ta giải quyết câu hỏi tiếp theo: vì sao cùng dùng chung công cụ Google Gemini nhưng chất lượng phản hồi giữa các nhân sự lại chênh lệch rất lớn, và làm thế nào để chuyển từ thói quen gõ từ khóa rời rạc sang tư duy giao việc tường minh cho trợ lý AI.")}

## 2. Coolmate và bài toán phản hồi hàng nghìn yêu cầu khách hàng đa kênh

Coolmate (thuộc Công ty Cổ phần Fastech Asia) là thương hiệu thời trang nam thương mại điện tử theo mô hình bán hàng trực tiếp tới người tiêu dùng (D2C), nổi bật với cam kết đổi trả miễn phí trong 60 ngày. Mỗi ngày, trung tâm Chăm sóc khách hàng (CSKH) tiếp nhận hàng nghìn tin nhắn từ 5 kênh gồm Facebook Inbox, Zalo OA, Shopee Chat, Email CSKH và TikTok Shop với thời gian cam kết phản hồi (SLA) trung bình **10,52 giờ**.

```mermaid
flowchart LR
    A["Yêu cầu khách hàng từ 5 kênh Coolmate"] --> B["Tư vấn viên gõ câu lệnh sơ lược 3-4 chữ"]
    B --> C["Khuyết số ngày mua & quy định đổi trả 60 ngày"]
    C --> D["AI tự suy diễn chính sách (Điểm TB 4,25/10)"]
```

Khi kiểm tra ngẫu nhiên **120 yêu cầu thực tế** trong tệp `coolmate_customer_requests_raw.csv`, bộ phận Đảm bảo Chất lượng nhận thấy điểm chất lượng phản hồi từ các câu lệnh tự phát ban đầu (`Raw_Prompt_Score_10`) chỉ đạt trung bình **4,25/10 điểm**. Nhiều tư vấn viên chỉ gõ bốn chữ *"Trả lời hỏi size"* (`CM_REQ_003`, đạt 4,7 điểm) hoặc nhờ soạn thư xử lý lỗi đường may Áo Thun Excool (`CM_REQ_004`, đạt 3,5 điểm) mà không cung cấp số ngày mua hàng và chính sách 60 ngày, khiến AI tự suy diễn hướng đền bù sai quy định. Vậy mô hình AI giải mã yêu cầu của con người theo cơ chế nào và những rào cản giao tiếp nào đang làm suy giảm chất lượng đầu ra?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Nguyên lý giao tiếp với AI và nhận diện các rào cản câu lệnh

Trong nhịp độ vận hành khẩn trương, nhân viên tuyến đầu thường mang nguyên thói quen nhắn tin vắn tắt với đồng nghiệp cùng phòng hoặc gõ từ khóa tìm kiếm sang giao tiếp với AI tạo sinh. Do quên rằng hệ thống AI chưa hề biết quy chế riêng của doanh nghiệp, người dùng bỏ trống các dữ kiện nền tảng quan trọng rồi lại mất nhiều thời gian tự viết lại từ đầu khi nhận về văn bản chung chung, lệch giọng điệu thương hiệu.

Hệ lụy của lối giao tiếp thiếu tường minh này ảnh hưởng trực tiếp đến năng suất phục vụ và niềm tin khách hàng. Những phản hồi thiếu đồng bộ giữa các kênh chat, tư vấn sai thời hạn đổi trả hoặc trình bày dàn trải khó đọc trên điện thoại không chỉ kéo dài thời gian xử lý ca việc (SLA) mà còn dễ gây tranh chấp dịch vụ trên các sàn thương mại điện tử.

### 3.1. Cơ chế AI tiếp nhận, giải mã ngữ cảnh và suy luận ý định yêu cầu

Đồng nghiệp lâu năm trong cùng phòng ban luôn chia sẻ sẵn {dfn("Ngữ cảnh ngầm định (Implicit Context)", "Những quy ước, chính sách nội bộ và thói quen làm việc mà nhân sự trong cùng tổ chức tự hiểu với nhau dù không cần nói ra bằng lời.")} như mặt hàng kinh doanh, quy định đổi trả hay cách xưng hô. Ngược lại, ở đầu mỗi phiên làm việc mới, mô hình AI hoàn toàn không biết bất kỳ thông tin nội bộ nào nếu người dùng không chuyển hóa thành {dfn("Ngữ cảnh tường minh (Explicit Context)", "Toàn bộ dữ kiện tình huống, thông số đơn hàng và quy định chính sách được viết rõ ràng bằng câu chữ trực tiếp trong câu lệnh.")}.

Khi tiếp nhận một {dfn("Câu lệnh (Prompt)", "Đoạn văn bản chỉ dẫn đầu vào do người dùng cung cấp để giao nhiệm vụ, bối cảnh và quy tắc trình bày cho mô hình AI.")}, LLM xử lý qua ba chặng: (1) Quét chuỗi token để nhận diện chủ đề và hành động; (2) Dùng các dữ kiện bối cảnh làm hàng rào thu hẹp vùng xác suất về đúng miền nghiệp vụ; (3) Nếu người dùng bỏ khuyết thông số quan trọng (như số ngày mua hoặc kênh liên hệ), mô hình sẽ tự lấp đầy khoảng trống bằng thông lệ trung bình phổ biến trên Internet — gây ra sai lệch so với quy chế công ty.

```mermaid
flowchart LR
    A["Ý định công việc của nhân sự"] --> B["Diễn đạt thành Câu lệnh (Prompt)"]
    B --> C{"Đủ bối cảnh & ràng buộc?"}
    C -->|"Đầy đủ, tường minh"| D["Thu hẹp xác suất đúng chuẩn doanh nghiệp"]
    C -->|"Sơ lược, khuyết dữ liệu"| E["AI tự lấp khoảng trống theo thông lệ chung"]
```

### 3.2. Nguyên lý GIGO: Mối quan hệ nhân quả giữa chất lượng đầu vào và đầu ra

{visual_card_block("Đối Chiếu Hai Tư Duy Giao Tiếp Với AI Tạo Sinh", "chat", 2, [
    ("blue", "search", "1. TƯ DUY TÌM KIẾM TỪ KHÓA (THỤ ĐỘNG)", "Đầu vào sơ sài", "<strong>Đặc trưng:</strong> Viết câu sơ lược 3–5 từ, không nêu người đọc, bỏ trống dữ liệu đơn hàng và quy chế nội bộ.", "<strong>Hệ quả:</strong> Phản hồi chung chung, lệch giọng văn, tốn nhiều lượt nhắn chỉnh sửa liên tiếp."),
    ("emerald", "doc", "2. TƯ DUY ỦY THÁC CÔNG VIỆC (CHỦ ĐỘNG)", "Đầu vào tường minh", "<strong>Đặc trưng:</strong> Giao việc như hướng dẫn nhân viên mới: đủ tình huống, chính sách, giới hạn và mẫu đầu ra.", "<strong>Hệ quả:</strong> Kết quả sát thực tế ngay từ lượt đầu, dễ kiểm duyệt và tái sử dụng lâu dài."),
])}

Trong kỹ thuật {dfn("Thiết kế câu lệnh (Prompt Engineering)", "Phương pháp cấu trúc hóa và tối ưu câu lệnh đầu vào một cách có hệ thống nhằm dẫn dắt mô hình AI tạo ra kết quả chính xác, ổn định.")}, nguyên lý **GIGO (Đầu vào kém chất lượng dẫn đến đầu ra sai lệch)** giữ vai trò kim chỉ nam (Schulhoff et al., 2024). Theo Mollick (2024), hãy xem AI như một cộng sự mới nhận việc có kỹ năng viết tốt nhưng chưa từng dự buổi đào tạo nội bộ nào của công ty: mọi dữ kiện không viết rõ trên mặt chữ đều coi như AI chưa biết, và cần tinh chỉnh qua {dfn("Đối thoại lặp có phản hồi (Iterative Dialogue)", "Quá trình trao đổi tiếp nối nhằm chỉ rõ điểm cần điều chỉnh về độ dài, giọng điệu hoặc bố cục dựa trên bản nháp trước đó của AI.")}.

### 3.3. Năm lỗi thường gặp khi giao tiếp với AI trong công việc kinh doanh

Tổng hợp từ thực tiễn triển khai doanh nghiệp (Google Cloud, 2024), năm rào cản phổ biến nhất gồm:

{md_table('''| Nhóm lỗi giao tiếp | Biểu hiện cụ thể trên câu lệnh | Hệ quả trực tiếp ở phản hồi của AI |
| :--- | :--- | :--- |
| **1. Diễn đạt quá sơ lược** | Chỉ gõ vài chữ chung chung như *"Viết bài áo polo"* hoặc *"Trả lời hỏi size"*. | Văn bản dàn trải lý thuyết, không khớp thông số chất liệu và bảng size thực tế. |
| **2. Thiếu bối cảnh ca việc** | Nhờ soạn tin nhắn đổi hàng nhưng không nêu kênh liên hệ, mặt hàng và số ngày đã nhận. | Phản hồi thiếu cá nhân hóa, hỏi lại khách những thông tin đã có sẵn trên đơn hàng. |
| **3. Quên ràng buộc chính sách** | Yêu cầu xử lý khiếu nại nhưng bỏ sót mốc thời hạn đổi trả 60 ngày hoặc nhóm hàng miễn đổi. | AI tự suy diễn phương án đền bù hoặc nhận đổi hàng vượt quy định doanh nghiệp. |
| **4. Thiếu định dạng đầu ra** | Không chỉ rõ cần tin nhắn ngắn 3 ý cho Zalo hay bảng 4 cột cho báo cáo nội bộ. | Nhận khối văn bản quá dài, gây khó đọc trên màn hình điện thoại di động. |
| **5. Yêu cầu tự mâu thuẫn** | Vừa bắt giải thích đầy đủ 5 điều khoản thuế GTGT vừa giới hạn tối đa 1 câu dưới 15 từ. | Xảy ra xung đột chỉ dẫn khiến mô hình bỏ sót điều khoản quan trọng. |''')}

Hiện tượng thứ năm được gọi là {dfn("Xung đột chỉ dẫn (Instruction Conflict)", "Tình trạng người dùng đưa vào cùng một câu lệnh hai yêu cầu đối lập hoặc triệt tiêu lẫn nhau khiến mô hình không thể thỏa mãn đồng thời.")}.

### 3.4. Quy trình chung tự rà soát câu lệnh trước khi gửi cho AI (Standard General Workflow)

1. **Bước 1 – Phép thử người mới nhận việc:** Đọc lại câu lệnh xem một nhân sự mới vào công ty sáng nay đọc đoạn chữ này đã đủ dữ kiện làm đúng yêu cầu chưa.
2. **Bước 2 – Bổ sung thông số cứng và giới hạn:** Đưa đầy đủ thời gian, dòng hàng, kênh giao tiếp và quy định không được vi phạm vào câu lệnh.
3. **Bước 3 – Kiểm tra tính tương thích độ dài:** Đảm bảo giới hạn số từ tương xứng với lượng thông tin bắt buộc truyền tải.
4. **Bước 4 – Tinh chỉnh có trọng tâm:** Nếu bản nháp đầu đạt 80% kỳ vọng, nêu rõ phần cần giữ nguyên và phần cần rút gọn ở lượt phản hồi kế tiếp.

## 4. Chẩn đoán 5 nhóm lỗi câu lệnh chăm sóc khách hàng đa kênh tại Coolmate

Đối chiếu **120 bản ghi** trong tệp `coolmate_customer_requests_raw.csv`, đội ngũ Quản lý Chất lượng Coolmate xác định trọn vẹn nguyên nhân khiến điểm câu lệnh tự phát chỉ đạt **4,25/10** nằm ở đúng 5 nhóm lỗi: (1) *Thiếu bối cảnh đơn hàng* ở ca `CM_REQ_001` (Tất Khử Mùi mua 12 ngày) và `CM_REQ_006` (Đồ Lót Nam Modal đạt 3,2 điểm, quên nêu tình trạng chưa qua sử dụng); (2) *Không nêu định dạng đầu ra* ở ca Zalo OA `CM_REQ_002` khiến AI soạn thư dài 350 từ; (3) *Câu lệnh sơ lược 4 từ* trên Shopee Chat `CM_REQ_003` và `CM_REQ_018` khi tư vấn Áo Polo Cafe; (4) *Thiếu ràng buộc chính sách 60 ngày* ở ca `CM_REQ_014` (đơn mua 75 ngày đã quá hạn nhưng AI vẫn hứa đổi miễn phí); và (5) *Đặt yêu cầu mâu thuẫn* ở ca hóa đơn VAT TikTok Shop `CM_REQ_005`. Khi khắc phục đồng bộ 5 rào cản này bằng khung câu lệnh có cấu trúc ở bài học tiếp theo, điểm chất lượng trung bình trên 120 ca việc đã tăng lên **8,96/10 điểm**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("chat", "Không Mặc Định Ngữ Cảnh Ngầm", "AI không tự biết quy chế riêng của doanh nghiệp; mọi khoảng trống dữ kiện không viết rõ sẽ bị lấp đầy bằng xác suất phổ thông."),
    ("pulse", "Nguyên Lý Nhân Quả GIGO", "Đầu vào kém chất lượng dẫn đến đầu ra sai lệch; cần chuyển từ thói quen gõ từ khóa sang tư duy ủy thác công việc đủ dữ kiện."),
    ("check", "Khắc Phục 5 Lỗi Giao Tiếp", "Loại bỏ diễn đạt sơ lược, bổ sung bối cảnh đơn hàng, khóa ràng buộc chính sách, chỉ rõ định dạng và tránh yêu cầu mâu thuẫn."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi giao tiếp hằng ngày với công cụ AI, nhân sự nghiệp vụ cần lưu ý nguy cơ từ những thói quen kém hiệu quả sau:",
    "Sai lầm thường gặp là dùng các tính từ cảm tính đa nghĩa như hãy viết thật hay, thật ngắn gọn mà không định lượng rõ số từ và số ý, hoặc sớm kết luận công cụ không hiệu quả chỉ sau một câu lệnh sơ sài thiếu thông số sản phẩm và quy định nội bộ.",
    "Để rèn luyện tư duy giao tiếp với AI sắc bén trong môi trường kinh doanh, doanh nghiệp nên:",
    "Chuyển hóa mọi mong muốn cảm tính thành tiêu chí đo lường cụ thể về độ dài, bố cục và kênh nhận tin; luôn đính kèm dữ kiện ca việc cùng điều khoản chính sách áp dụng ngay từ lượt câu lệnh đầu tiên."
)}

## 7. Tài liệu tham khảo

1. Google Cloud. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google Workspace & Gemini Documentation.
2. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
3. Schulhoff, S., Ilie, M., Balepur, N., Kahadze, K., Liu, A., Si, C., & Resnik, P. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
""",

    # =========================================================================
    # SESSION 02 - LESSON 02
    # =========================================================================
    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L02_Reading.md": f"""# Lesson 2: Cấu trúc của một Prompt hiệu quả

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Trình bày chức năng riêng biệt của từng thành phần trong khung kiến trúc câu lệnh 5 yếu tố chuẩn {dfn("RCTCO", "Khung cấu trúc câu lệnh gồm 5 thành phần: Role (Vai trò), Context (Bối cảnh), Task (Nhiệm vụ), Constraints (Ràng buộc) và Output Format (Định dạng đầu ra).")}.
- Thiết lập chặt chẽ Vai trò, Bối cảnh, Nhiệm vụ bằng động từ hành động đơn nghĩa kết hợp Ràng buộc chính sách và Định dạng đầu ra rõ ràng.
- Thực hành lắp ráp và chỉnh sửa câu lệnh RCTCO trực tiếp trên giao diện Google Gemini để đạt kết quả ổn định.

{conn_box("Nếu Bài học 1 giúp bạn chẩn đoán 5 rào cản phổ biến làm suy giảm chất lượng giao tiếp với AI, thì Bài học 2 cung cấp công thức chuẩn hóa để khắc phục triệt để cả 5 lỗi đó. Khung kiến trúc 5 thành phần RCTCO đóng vai trò bản thiết kế nền tảng giúp mọi nhân sự kinh doanh viết ra những câu lệnh mạch lạc, kiểm soát chặt chính sách và cho đầu ra đồng nhất.")}

## 2. Coolmate và bài toán chuẩn hóa khung câu lệnh chăm sóc khách hàng

Sau khi phát hiện điểm câu lệnh tự phát chỉ đạt **4,25/10** trên 120 ca việc trong tệp `coolmate_customer_requests_raw.csv`, Ban Vận hành Dịch vụ Khách hàng Coolmate nhận thấy không thể chỉ nhắc tư vấn viên *"hãy viết chi tiết hơn"*. Với hàng chục nhân sự trực ca luân phiên trên 5 kênh trực tuyến, mỗi kênh lại đòi hỏi quy chuẩn khác hẳn nhau: tin nhắn Shopee Chat đổi size Áo Polo Cafe cần gọn dưới 80 từ, trong khi Email CSKH xử lý lỗi đường may Áo Thun Excool cần cấu trúc thư trang trọng kèm quy trình bưu tá thu hồi hai chiều.

```mermaid
flowchart LR
    A["5 kênh CSKH Coolmate trực ca luân phiên"] --> B["Viết câu lệnh tự do không theo khuôn mẫu"]
    B --> C["Quên giới hạn từ kênh Chat hoặc thiếu quy chế 60 ngày"]
    C --> D["Chất lượng phản hồi thiếu đồng bộ giữa các ca"]
```

Nếu thiếu một khuôn mẫu chung, mỗi tư vấn viên sẽ tiếp tục viết theo thói quen cá nhân, vừa tốn nhiều lượt nhắn sửa lại vừa tiềm ẩn rủi ro sai cam kết thương hiệu trong khung giờ cao điểm khuyến mãi. Vậy một câu lệnh nghiệp vụ chuẩn mực cần bao gồm những thành phần cấu trúc nào để khóa chặt cả nội dung chuyên môn lẫn hình thức trình bày ngay từ lượt đầu tiên?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Khung thiết kế câu lệnh chuẩn 5 thành phần RCTCO

Khi soạn câu lệnh không theo cấu trúc, nhân sự văn phòng thường làm việc theo lối thử – sai cảm tính: nhớ ra điều kiện nào bổ sung điều kiện đó, lúc quên nêu người nhận tin, lúc quên khống chế độ dài, khiến một đầu việc đơn giản kéo dài thành nhiều lượt chỉnh sửa. Áp lực này bộc lộ rõ nhất trong các chiến dịch bán hàng cao điểm khi mỗi nhân viên phải giải quyết hàng chục phiếu yêu cầu liên tiếp.

Đối với tổ chức, sự thiếu vắng cấu trúc câu lệnh chuẩn làm triệt tiêu khả năng nhân rộng năng suất cho toàn đội ngũ: một vài cá nhân quen công nghệ có thể khai thác tốt, nhưng mặt bằng chất lượng văn bản chung của phòng ban vẫn dao động thất thường, làm tăng nguy cơ chệch tông giọng thương hiệu và trễ cam kết SLA.

{visual_card_block("Ba Tầng Chức Năng Trong Kiến Trúc Câu Lệnh Chuẩn RCTCO", "layers", 3, [
    ("blue", "user", "1. TẦNG ĐỊNH VỊ (R & C)", "Role + Context", "<strong>Chức năng:</strong> Xác lập góc nhìn chuyên gia của AI và nạp đầy đủ bối cảnh, thông số thực tế của ca việc.", "<strong>Tác động:</strong> Kích hoạt đúng hệ thuật ngữ nghề nghiệp và bám sát dữ kiện đơn hàng."),
    ("amber", "check", "2. TẦNG HÀNH ĐỘNG (T)", "Task", "<strong>Chức năng:</strong> Chỉ định chính xác công việc cần thực hiện thông qua các động từ hành động đơn nghĩa.", "<strong>Tác động:</strong> Hướng AI đi thẳng vào trọng tâm xử lý thay vì diễn giải lan man."),
    ("emerald", "lock", "3. TẦNG KIỂM SOÁT (C & O)", "Constraints + Output", "<strong>Chức năng:</strong> Thiết lập ranh giới chính sách không được vượt qua và đóng khuôn bố cục trình bày kết quả.", "<strong>Tác động:</strong> Ngăn chặn suy diễn ngoài quy chế và xuất định dạng dùng được ngay."),
])}

### 3.1. Xác định vai trò (Role) và Cung cấp bối cảnh (Context)

- **{dfn("Vai trò (Role)", "Thành phần định danh chức danh chuyên môn, lĩnh vực ngành hàng và phong cách ứng xử mà người dùng giao cho mô hình AI đảm nhận.")}:** Giúp mô hình lựa chọn đúng từ vựng chuyên ngành và thái độ giao tiếp phù hợp (ví dụ: *Chuyên viên CSKH thương hiệu thời trang nam D2C cầu thị, lịch sự*).
- **{dfn("Bối cảnh (Context)", "Thành phần cung cấp bức tranh tình huống, đối tượng người đọc và dữ liệu thực tế của ca việc cần xử lý.")}:** Gồm kênh liên hệ, sản phẩm khách mua, số ngày từ lúc nhận hàng và nội dung phản ánh. Khi chèn đoạn tin nhắn gốc của khách vào Context, người viết nên dùng {dfn("Dấu phân tách dữ liệu (Delimiters)", "Các ký hiệu đánh dấu ranh giới như cặp dấu ngoặc kép ba hoặc nhãn ngoặc vuông giúp AI phân biệt rõ lời chỉ dẫn hệ thống với dữ liệu văn bản cần xử lý.")} như `\"\"\"...\"\"\"` hoặc nhãn `[DỮ_LIỆU_KHÁCH_HÀNG]` để AI không nhầm lời phàn nàn của khách thành mệnh lệnh điều khiển.

### 3.2. Xác định nhiệm vụ (Task)

{dfn("Nhiệm vụ (Task)", "Mệnh lệnh cốt lõi chỉ định hành động cụ thể mà AI phải thực hiện trên dữ liệu đầu vào để tạo ra sản phẩm mong muốn.")} cần mở đầu bằng các động từ hành động rõ ràng, đo lường được như *Soạn thảo*, *Tóm tắt*, *Phân loại*, *Trích xuất*, *Đối chiếu*. Thay vì viết mơ hồ *"Hãy xử lý đơn hàng này"*, cần chỉ rõ: *"Soạn thảo email xin lỗi khách hàng, xác nhận đơn hàng đủ điều kiện đổi mới miễn phí và hướng dẫn 2 bước giao nhận tận nơi"*.

### 3.3. Thiết lập yêu cầu, ràng buộc (Constraints) và Định dạng đầu ra (Output Format)

- **{dfn("Ràng buộc (Constraints)", "Hệ thống giới hạn bắt buộc về phạm vi chính sách, độ dài từ ngữ, giọng điệu và các hành vi bị nghiêm cấm khi AI sinh phản hồi.")}:** Là hàng rào ngăn AI tự suy diễn ưu đãi ngoài quy định (ví dụ: *Chỉ áp dụng chính sách đổi trả 60 ngày được cung cấp; không tự cam kết tặng thẻ quà tặng; tối đa 90 từ*).
- **{dfn("Định dạng đầu ra (Output Format)", "Quy định cụ thể về hình thức bố cục của kết quả như bảng Markdown gồm các cột đặt tên sẵn, danh sách đánh số hoặc khung Email chuẩn.")}:** Giúp nhân sự sao chép sử dụng ngay vào hệ thống nghiệp vụ mà không mất thời gian biên tập lại cấu trúc.

{md_table('''| Thành phần RCTCO | Câu hỏi định hướng khi soạn | Ví dụ câu chữ chuẩn hóa trong thực tế |
| :--- | :--- | :--- |
| **1. Role** | AI đóng vai vị trí chuyên môn nào? | *"Bạn là Chuyên viên CSKH tận tâm của thương hiệu thời trang nam Coolmate."* |
| **2. Context** | Tình huống, kênh chat và thông số đơn là gì? | *"Khách nhắn Zalo OA báo đơn Đồ Lót Nam Modal đặt 5 ngày trước giao trễ hẹn 2 ngày."* |
| **3. Task** | Hành động cụ thể cần thực hiện là gì? | *"Soạn tin nhắn xin lỗi sự chậm trễ và nêu 2 hướng hỗ trợ kiểm tra hành trình hoặc hoàn tiền."* |
| **4. Constraints** | Giới hạn chính sách, độ dài và điều cấm là gì? | *"Nhận trách nhiệm khâu vận chuyển, không tự hứa tặng mã giảm giá ngoài quy định, dưới 90 từ."* |
| **5. Output Format** | Kết quả cần trình bày theo bố cục nào? | *"Chia 3 đoạn ngắn dễ đọc trên điện thoại: Lời xin lỗi - Hai phương án hỗ trợ - Câu hỏi chốt."* |''')}

```mermaid
flowchart LR
    R["1. Role (Vai trò)"] --> C["2. Context (Bối cảnh & Dữ liệu)"]
    C --> T["3. Task (Động từ hành động)"]
    T --> K["4. Constraints (Ràng buộc chính sách)"]
    K --> O["5. Output Format (Bố cục chuẩn)"]
```

### 3.4. Quy trình chung lắp ráp câu lệnh theo khung RCTCO (Standard General Workflow)

1. **Bước 1 – Dựng khung 5 nhãn tường minh:** Khởi tạo 5 đầu mục `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng đầu ra]`.
2. **Bước 2 – Nạp dữ kiện thật và quy chế:** Đặt thông số ca việc vào `[Bối cảnh]` và chép chính xác điều khoản áp dụng vào `[Ràng buộc]`.
3. **Bước 3 – Khớp nối Task và Output Format:** Đảm bảo mọi yêu cầu nêu ở `[Nhiệm vụ]` đều có vị trí hiển thị tương ứng trong `[Định dạng đầu ra]`.
4. **Bước 4 – Chạy thử và tinh gọn:** Kiểm tra trên 2–3 ca thực tế để siết lại các điều kiện còn hở trước khi lưu làm mẫu chung.

### 3.5. Hướng dẫn từng bước soạn thảo và kiểm thử câu lệnh RCTCO trên Google Gemini

1. **Bước 1 – Tách dòng bằng `Shift + Enter`:** Mở **`+ New chat`** trên `gemini.google.com`, gõ sẵn 5 nhãn khối và dùng **`Shift + Enter`** để xuống dòng giữa các mục mà không làm gửi sớm câu lệnh.
2. **Bước 2 – Đóng gói dữ liệu bằng dấu phân cách:** Đặt tin nhắn gốc của khách nằm giữa cặp dấu `\"\"\"...\"\"\"` ngay trong khối `[Bối cảnh]`.
3. **Bước 3 – Kiểm tra giới hạn số lượng:** Chốt rõ số từ tối đa ở `[Ràng buộc]` và số cột/đoạn ở `[Định dạng đầu ra]` trước khi nhấn `Enter`.
4. **Bước 4 – Sửa tại gốc bằng nút `Edit`:** Nếu kết quả lần đầu cần điều chỉnh, di chuột lên góc phải câu lệnh vừa gửi, nhấp biểu tượng **cây bút (`Edit`)** để bổ sung điều kiện thẳng vào câu lệnh gốc rồi nhấn **`Update`**, giữ cửa sổ ngữ cảnh luôn gọn sạch.

## 4. Nâng điểm chất lượng phản hồi từ 4,25 lên 8,96 nhờ khung RCTCO tại Coolmate

Triển khai khung RCTCO trên **120 yêu cầu** thuộc tệp `coolmate_customer_requests_raw.csv`, sự thay đổi thể hiện rõ qua ca **`CM_REQ_004`** (*Email CSKH phản ánh bung chỉ đường may Áo Thun Excool mua cách đây 28 ngày*). Trước đây, câu lệnh tự phát *"Viết email trả lời khách phàn nàn áo bung chỉ"* chỉ đạt **3,5/10 điểm** vì AI yêu cầu khách tự mang áo ra cửa hàng và chịu phí vận chuyển — trái ngược mô hình D2C trực tuyến của Coolmate.

Khi chuyển sang cấu trúc RCTCO nạp rõ dữ kiện `28 ngày` nằm trong hạn đổi trả 60 ngày tận nơi miễn phí (bưu tá giao áo mới và thu hồi áo lỗi), cấm tự suy diễn thẻ quà tặng ngoài quy chế và khóa bố cục Email 4 phần dài 130–170 từ, điểm chất lượng ca `CM_REQ_004` tăng lên **8,3/10 điểm**. Trên toàn bộ 120 bản ghi đối soát, điểm trung bình của đội ngũ CSKH Coolmate tăng từ **4,25/10 lên 8,96/10 điểm**, giúp tư vấn viên chỉ mất chưa đến một phút rà soát mã đơn trước khi phản hồi khách hàng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("user", "Role & Context Chuẩn Xác", "Role định hình góc nhìn chuyên môn, còn Context nạp đầy đủ dữ kiện đơn hàng, kênh liên hệ và đối tượng nhận tin thực tế."),
    ("check", "Task Bằng Động Từ Mạnh", "Mệnh lệnh nhiệm vụ bắt đầu bằng động từ đơn nghĩa như Soạn thảo, Trích xuất, Phân loại giúp AI xử lý thẳng vào trọng tâm."),
    ("lock", "Constraints & Output Khép Kín", "Constraints khóa chặt ranh giới chính sách và độ dài từ, trong khi Output Format đóng khuôn bố cục sẵn sàng sử dụng ngay."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi áp dụng khung cấu trúc RCTCO vào công việc, người viết câu lệnh cần lưu ý nguy cơ từ các lỗi sai phổ biến sau:",
    "Sai lầm thường gặp là đầu tư viết phần Vai trò quá hoa mỹ nhưng lại bỏ sơ sài phần Bối cảnh và Ràng buộc không có số liệu chính sách thật, hoặc dán chung lời phàn nàn của khách lẫn vào lời chỉ dẫn mà không có dấu phân cách khiến AI hiểu nhầm yêu cầu.",
    "Để sử dụng công thức RCTCO linh hoạt và đạt hiệu quả thực thi cao nhất, doanh nghiệp nên:",
    "Dành trọng tâm kiểm tra kỹ nhất cho hai khối Context và Constraints, luôn dùng dấu phân tách dữ liệu rõ ràng và sử dụng tính năng Edit câu lệnh gốc trên Google Gemini để hoàn thiện mẫu chuẩn thay vì nhắn sửa nối đuôi nhiều lượt."
)}

## 7. Tài liệu tham khảo

1. Google Cloud. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google Workspace & Gemini Documentation.
2. Schulhoff, S., Ilie, M., Balepur, N., Kahadze, K., Liu, A., Si, C., & Resnik, P. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
3. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
""",

    # =========================================================================
    # SESSION 02 - LESSON 03
    # =========================================================================
    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L03_Reading.md": f"""# Lesson 3: Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Vận dụng {dfn("Tư duy ngược từ kết quả đầu ra (Outcome-Backward Thinking)", "Phương pháp phân tích bắt đầu từ việc xác định rõ sản phẩm nghiệm thu cuối cùng và người nhận tin trước khi thiết kế thông tin đầu vào.")} để xác định mục tiêu của yêu cầu công việc thực tế.
- Bóc tách đầy đủ ba lớp thông tin đầu vào gồm dữ liệu ca việc, quy tắc chính sách rẽ nhánh và chuẩn mực kênh thương hiệu.
- Thiết kế {dfn("Mẫu câu lệnh tham số hóa (Prompt Template)", "Khung câu lệnh chuẩn giữ cố định quy chế nghiệp vụ và tách riêng các biến giữ chỗ trong ngoặc vuông để tái sử dụng nhanh cho nhiều ca việc.")} giúp đồng bộ chất lượng xử lý trong toàn phòng ban.

{conn_box("Ở Bài học 2, bạn đã nắm vững cấu trúc 5 thành phần RCTCO. Tuy nhiên, trong môi trường làm việc thực tế, không ai giao việc cho bạn dưới dạng 5 mục có sẵn; thay vào đó, cấp quản lý sẽ gửi một yêu cầu ngắn gọn trên nhóm làm việc hoặc khách hàng sẽ nhắn đoạn phản ánh kèm nhiều chi tiết thừa thiếu lẫn lộn. Bài học 3 trang bị cho bạn tư duy phiên dịch nghiệp vụ: chắt lọc dữ kiện từ bài toán đời thực và đóng gói thành biểu mẫu câu lệnh tái sử dụng.")}

## 2. Coolmate và bài toán chuyển hóa chính sách đổi trả 60 ngày thành câu lệnh tác nghiệp

Khi đưa công thức RCTCO vào vận hành thực tế trên 120 yêu cầu thuộc tệp `coolmate_customer_requests_raw.csv`, đội ngũ CSKH Coolmate đối mặt với bài toán rẽ nhánh điều kiện nghiệp vụ: trên màn hình CRM chỉ hiển thị các trường thô như `Order_Days_Ago`, `Product_Line`, `Channel`, trong khi chính sách công ty quy định hướng xử lý rất khác nhau theo từng mốc thời gian.

```mermaid
flowchart TD
    A["Yêu cầu đổi trả / xuất VAT từ CRM Coolmate"] --> B{"Đối chiếu mốc thời gian chính sách"}
    B -->|"Đơn 28 ngày (CM_REQ_021 ≤ 60 ngày)"| C["Đủ điều kiện đổi mới miễn phí tận nơi"]
    B -->|"Đơn 75 ngày (CM_REQ_016 > 60 ngày)"| D["Quá hạn 60 ngày - Từ chối lịch sự, giữ thiện cảm"]
    B -->|"Hóa đơn VAT (CM_REQ_005, CM_REQ_010)"| E["Xét thời hạn 7 ngày kê khai thuế điện tử"]
```

Cụ thể, cùng yêu cầu đổi size Áo Thun Excool qua Facebook Inbox, nhưng ca `CM_REQ_021` (mua **28 ngày**) nằm trong hạn 60 ngày đổi miễn phí, còn ca `CM_REQ_016` (mua **75 ngày**) đã quá hạn tiêu chuẩn; tương tự, yêu cầu xuất hóa đơn VAT TikTok Shop (`CM_REQ_005`, `CM_REQ_010`) chịu mốc giới hạn 7 ngày kế toán. Làm thế nào để chuyển hóa các quy tắc rẽ nhánh và dữ liệu CRM này thành bộ mẫu câu lệnh chuẩn để tư vấn viên không mất 15 phút tự tra sổ tay và gõ lại câu lệnh mới cho từng đơn hàng?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Phương pháp chuyển đổi bài toán kinh doanh thực tế thành câu lệnh chuẩn

Khi tiếp nhận bài toán thực tế đa điều kiện, trở ngại lớn nhất của nhân sự không phải là quên tên các mục RCTCO mà là lúng túng không biết chọn lọc dữ kiện nào đưa vào câu lệnh. Nhiều nhân viên sao chép nguyên văn bản quy chế dài hàng chục trang gồm cả những mục không liên quan dán vào khung chat, làm loãng ngữ cảnh và khiến mô hình ghép nhầm quy định của dòng sản phẩm khác.

Nếu thiếu phương pháp chuyển đổi bài toán thành biểu mẫu câu lệnh dùng chung, phòng ban sẽ rơi vào tình trạng thiếu nhất quán giữa các ca trực: cùng một đơn hàng quá hạn 60 ngày, nhân viên ca sáng từ chối khô khan gây bức xúc, nhân viên ca chiều lại lỡ lời hứa hỗ trợ ngoại lệ vượt thẩm quyền, làm phát sinh khiếu nại chéo và kéo giảm hiệu suất SLA.

### 3.1. Xác định mục tiêu kinh doanh và kết quả đầu ra mong muốn

{visual_card_block("Ba Câu Hỏi Định Vị Mục Tiêu Nghiệp Vụ Trước Khi Viết Prompt", "target", 3, [
    ("blue", "user", "1. AI ĐỌC KẾT QUẢ NÀY?", "Đối tượng nhận tin", "<strong>Phân tích:</strong> Người nhận là khách lẻ trên kênh chat, đối tác B2B hay cấp quản lý đọc báo cáo?", "<strong>Quyết định:</strong> Lựa chọn mức độ thuật ngữ, ngôi xưng và giọng điệu phù hợp."),
    ("amber", "pulse", "2. HÀNH ĐỘNG TIẾP THEO?", "Mục đích vận hành", "<strong>Phân tích:</strong> Sau khi đọc xong, người nhận cần xác nhận thông tin gì hay thực hiện bước nào?", "<strong>Quyết định:</strong> Thiết kế lời kêu gọi hành động rõ ràng ở cuối phản hồi."),
    ("emerald", "check", "3. TIÊU CHUẨN NGHIỆM THU?", "Thước đo chất lượng", "<strong>Phân tích:</strong> Những thông tin bắt buộc xuất hiện và ranh giới chính sách cấm vi phạm là gì?", "<strong>Quyết định:</strong> Chuyển thẳng thành điều kiện khóa tại Constraints và Output Format."),
])}

Áp dụng **Tư duy ngược từ đầu ra**, người viết xác định rõ {dfn("Lời kêu gọi hành động (CTA - Call to Action)", "Câu hướng dẫn cụ thể ở cuối thông điệp giúp người nhận biết chính xác bước tiếp theo cần thực hiện như xác nhận địa chỉ hoặc gửi mã đơn.")} và {dfn("Tiêu chí nghiệm thu (Acceptance Criteria)", "Danh mục các điều kiện về nội dung, chính sách và hình thức mà văn bản đầu ra bắt buộc đáp ứng để được sử dụng.")} trước khi đặt bút viết câu lệnh.

### 3.2. Xác định thông tin đầu vào cần cung cấp cho AI

Mọi câu lệnh giải quyết bài toán thực tế cần nạp đủ ba lớp thông tin đã chọn lọc gồm {dfn("Dữ liệu biến thiên ca việc (Case Data)", "Các thông số thay đổi theo từng đơn hàng cụ thể như kênh liên hệ, tên sản phẩm, số ngày đã mua đã được ẩn danh PII.")}, {dfn("Quy tắc nghiệp vụ (Business Rules)", "Các điều kiện logic Nếu - Thì trích từ quy chế chính thức của doanh nghiệp để quyết định phương án xử lý hợp lệ.")} và quy chuẩn thương hiệu:

{md_table('''| Lớp thông tin đầu vào | Bản chất dữ liệu | Ví dụ áp dụng thực tế tại doanh nghiệp |
| :--- | :--- | :--- |
| **Lớp 1: Dữ liệu ca việc (Case Data)** | Thông số riêng biệt thay đổi theo từng đơn hàng hoặc kỳ báo cáo (sạch PII). | Kênh `Facebook Inbox`, dòng hàng `Áo Thun Excool`, yêu cầu `Đổi size`, thời gian `28 ngày` hoặc `75 ngày`. |
| **Lớp 2: Quy tắc nghiệp vụ (Business Rules)** | Điều kiện rẽ nhánh Nếu – Thì từ sổ tay chính sách quyết định hướng giải quyết. | *"Nếu số ngày mua ≤ 60 và chưa cắt tem mác: Đổi miễn phí tận nơi. Nếu > 60 ngày: Từ chối lịch sự."* |
| **Lớp 3: Chuẩn thương hiệu & Kênh** | Ngôi xưng, giọng văn thương hiệu và giới hạn độ dài hiển thị của kênh đích. | Xưng *"Coolmate – bạn"*, cầu thị; kênh chat tối đa 95 từ chia 3 ý, Email từ 130–170 từ có tiêu đề. |''')}

### 3.3. Xây dựng Prompt hoàn chỉnh và tham số hóa từ yêu cầu thực tế

Để biến câu lệnh thành công cụ dùng chung bền vững, chuyên viên sử dụng {dfn("Biến giữ chỗ (Variable Placeholders)", "Các ký hiệu đặt trong ngoặc vuông in hoa như [KÊNH_LIÊN_HỆ], [SỐ_NGÀY_MUA] đánh dấu vị trí điền thông số ca việc mới.")} cho toàn bộ dữ liệu Lớp 1, đồng thời khóa cố định Lớp 2 và Lớp 3. Trước khi ban hành, mẫu câu lệnh bắt buộc được kiểm tra qua các {dfn("Tình huống biên (Edge Cases)", "Các trường hợp nằm sát ngưỡng giới hạn chính sách như ngày thứ 60, ngày thứ 61 hoặc đơn thiếu thông tin nhằm kiểm tra độ chính xác rẽ nhánh.")}.

### 3.4. Quy trình chung chuyển hóa yêu cầu nghiệp vụ thành Prompt tái sử dụng (Standard General Workflow)

```mermaid
flowchart LR
    A["1. Giải mã yêu cầu thô & Chốt đầu ra"] --> B["2. Tách 3 lớp dữ liệu đầu vào"]
    B --> C["3. Ánh xạ vào RCTCO kèm biến [THAM_SỐ]"]
    C --> D["4. Kiểm thử ca trong hạn / quá hạn & Đóng gói"]
```

1. **Bước 1 – Giải mã mục tiêu nghiệm thu:** Tách bỏ chi tiết cảm xúc dư thừa để chốt rõ đối tượng nhận và hành động cần thúc đẩy.
2. **Bước 2 – Kiểm kê 3 lớp dữ liệu:** Liệt kê các biến ca việc, trích lục đúng điều khoản `Nếu – Thì` liên quan và quy chuẩn kênh.
3. **Bước 3 – Ánh xạ vào khung RCTCO tham số hóa:** Đưa các biến `[THAM_SỐ]` lên khu vực đầu bối cảnh để dễ điền nhanh.
4. **Bước 4 – Kiểm thử đối xứng và lưu thư viện:** Chạy thử tối thiểu 1 ca hợp lệ và 1 ca quá hạn trước khi chia sẻ cho đội nhóm.

### 3.5. Hướng dẫn từng bước đóng gói và vận hành mẫu Prompt tham số hóa trên Google Docs & Gemini

1. **Bước 1 – Tách vùng biến số trên Google Docs:** Chia mẫu câu lệnh thành hai nửa gồm `KHỐI ĐIỀN BIẾN CA VIỆC` ở trên cùng (`[KÊNH_LIÊN_HỆ]`, `[DÒNG_SẢN_PHẨM]`, `[SỐ_NGÀY_MUA]`) và `KHỐI QUY TẮC CỐ ĐỊNH` ở bên dưới.
2. **Bước 2 – Rà sót biến bằng `Ctrl + F`:** Sau khi dán mẫu sang **`+ New chat`** trên Google Gemini và điền thông số đơn hàng, nhấn `Ctrl + F` gõ `[` để chắc chắn không còn biến giữ chỗ nào bị bỏ quên.
3. **Bước 3 – Chạy thử đối xứng 2 phiên độc lập:** Kiểm tra 1 ca trong hạn (`28 ngày ≤ 60 ngày`) ở phiên đầu, sau đó mở **`+ New chat`** kiểm tra 1 ca quá hạn (`75 ngày > 60 ngày`) để xác nhận logic rẽ nhánh hoạt động độc lập.
4. **Bước 4 – Lưu kèm đầu ra chuẩn:** Dán hai kết quả đạt chuẩn vào phụ lục dưới tệp Google Docs làm thước đo đối chứng cho cả phòng ban.

## 4. Chuyển đổi quy trình xử lý đổi trả 60 ngày và hóa đơn VAT thành bộ Prompt mẫu tại Coolmate

Áp dụng quy trình 4 bước cho tệp `coolmate_customer_requests_raw.csv`, đội ngũ CSKH Coolmate đã đóng gói 5 mẫu Prompt tham số hóa cho 5 nhóm ý định khách hàng. Trong mẫu xử lý đổi trả, phần đầu khai báo 4 biến `[KÊNH_LIÊN_HỆ]`, `[DÒNG_SẢN_PHẨM]`, `[Ý_ĐỊNH_KHÁCH_HÀNG]`, `[SỐ_NGÀY_MUA]`; phần Ràng buộc quy định rõ: *Quy tắc 1 (≤ 60 ngày, đồ lót chưa qua sử dụng): xác nhận đổi miễn phí tận nơi*; *Quy tắc 2 (> 60 ngày): giải thích lịch sự đơn đã vượt hạn 60 ngày, cảm ơn khách gắn bó và không tự tạo mã giảm giá không có thật*.

Khi vận hành thực tế, với ca **`CM_REQ_021`** (`Facebook Inbox`, `Áo Thun Excool`, `28 ngày`), AI kích hoạt đúng Quy tắc 1, soạn tin nhắn 82 từ hỏi chiều cao – cân nặng chốt size mới và xin địa chỉ bưu tá thu đổi tận nhà (đạt **8,6/10 điểm**, SLA giảm còn 4 giờ). Với ca **`CM_REQ_016`** (`75 ngày`), AI nhận diện `75 > 60`, kích hoạt Quy tắc 2 từ chối khéo léo, giữ trọn thiện cảm thương hiệu mà không vượt thẩm quyền (đạt **9,3/10 điểm**).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("target", "Tư Duy Ngược Từ Đầu Ra", "Xác định rõ người đọc, hành động tiếp theo (CTA) và tiêu chuẩn nghiệm thu trước khi bắt tay thiết kế câu lệnh."),
    ("layers", "Đủ 3 Lớp Dữ Liệu Đầu Vào", "Cung cấp trọn vẹn dữ liệu biến thiên ca việc, điều khoản chính sách Nếu – Thì và quy chuẩn giọng văn theo từng kênh."),
    ("doc", "Tham Số Hóa Tái Sử Dụng", "Tách riêng vùng biến giữ chỗ trong ngoặc vuông và kiểm thử đối xứng cả ca hợp lệ lẫn quá hạn để nhân rộng cho phòng ban."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi chuyển đổi yêu cầu nghiệp vụ thành câu lệnh thực tế, nhân sự thường vấp phải những lỗi thiết kế cần lưu ý nguy cơ sau:",
    "Lỗi phổ biến là chỉ viết quy tắc cho kịch bản thuận lợi đủ điều kiện mà bỏ quên nhánh xử lý khi đơn hàng quá hạn hoặc thiếu mã đơn, hoặc viết điều kiện mơ hồ như mua chưa quá lâu thay vì con số định lượng ≤ 60 ngày khiến AI suy luận sai.",
    "Để xây dựng bộ câu lệnh nghiệp vụ sát thực tế và dễ dàng nhân rộng cho đội nhóm, doanh nghiệp nên:",
    "Lượng hóa mọi điều kiện chính sách thành ngưỡng số học rõ ràng, gom toàn bộ biến giữ chỗ lên đầu biểu mẫu để kiểm tra nhanh bằng Ctrl + F và định kỳ cập nhật khối Ràng buộc ngay khi công ty thay đổi quy chế bán hàng."
)}

## 7. Tài liệu tham khảo

1. Google Cloud. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google Workspace & Gemini Documentation.
2. Davenport, T. H., & Mittal, N. (2023). *All-in on AI: How Smart Companies Win Big with Artificial Intelligence*. Harvard Business Review Press.
3. Schulhoff, S., Ilie, M., Balepur, N., Kahadze, K., Liu, A., Si, C., & Resnik, P. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
""",

    # =========================================================================
    # SESSION 04 - LESSON 01
    # =========================================================================
    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L01_Reading.md": f"""# Lesson 1: Các kỹ thuật Prompting

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt bản chất, cơ chế hoạt động và ưu – nhược điểm của ba kỹ thuật {dfn("Zero-shot Prompting", "Kỹ thuật giao trực tiếp nhiệm vụ cho AI bằng chỉ dẫn rõ ràng mà không đính kèm ví dụ mẫu.")}, {dfn("Few-shot Prompting", "Kỹ thuật cung cấp từ 2 đến 5 cặp ví dụ mẫu Đầu vào - Đầu ra chuẩn mực để AI học quy luật phân loại và định dạng.")} và {dfn("Role-based Prompting", "Kỹ thuật thiết lập vai trò, tiêu chuẩn chuyên môn và hệ quy chiếu nghề nghiệp cụ thể cho mô hình AI.")}.
- Thiết kế bộ ví dụ mẫu đa dạng, cân bằng nhãn để khóa chặt quy luật xử lý và cấu trúc dữ liệu hàng loạt.
- Vận dụng ma trận lựa chọn kỹ thuật Prompting phù hợp với độ phức tạp và yêu cầu nhất quán của từng nghiệp vụ.

{conn_box("Ở Session 02 và buổi thực hành Session 03, bạn đã sử dụng thành thạo khung câu lệnh cơ bản RCTCO cho các tác vụ soạn thảo và tổng hợp thông tin. Tuy nhiên, khi cần phân loại đồng nhất hàng trăm hồ sơ bảo hành đa ngành hàng có nhiều mốc điều kiện sát ranh giới, chỉ mô tả bằng lời dẫn thông thường vẫn dễ xảy ra lệch nhãn. Session 04 mở ra các kỹ thuật Prompting nâng cao, khởi đầu bằng phương pháp dạy AI qua ví dụ mẫu và hệ quy chiếu chuyên gia.")}

## 2. Thế Giới Di Động và bài toán phân loại yêu cầu bảo hành đa ngành hàng

Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG) vận hành hai chuỗi bán lẻ lớn là **Thế Giới Di Động** và **Điện Máy Xanh**, tiếp nhận hàng nghìn yêu cầu hậu mãi mỗi ngày trên 5 nhóm ngành hàng có quy chế khác biệt: Điện thoại iPhone/Samsung, Laptop văn phòng, Máy lạnh Điện Máy Xanh, Nồi chiên & Gia dụng, và Phụ kiện Tai nghe/Sạc.

```mermaid
flowchart LR
    A["140 hồ sơ bảo hành đa ngành hàng MWG"] --> B["Dùng câu lệnh Zero-shot không kèm mẫu"]
    B --> C["Nhầm mốc 30 ngày đổi mới với 365 ngày bảo hành hãng"]
    C --> D["Độ chính xác chỉ đạt 62,0% - 73,0% và lệch mã nhãn"]
```

Khi đánh giá thử nghiệm **140 hồ sơ bảo hành** trong tệp `mwg_warranty_reviews_cases.csv`, nhóm vận hành ghi nhận câu lệnh giao việc trực tiếp không kèm ví dụ (`Zero-shot`) chỉ đạt độ chính xác phân loại từ **62,0% đến 73,0%** — điển hình ca `MWG_CS_001` (khách báo lỗi màn hình điện thoại nhưng thực tế đã mua **45 ngày**, vượt mốc 30 ngày đổi mới) chỉ đạt **62,0%**, hay ca `MWG_CS_005` (Phụ kiện ngày thứ 29) chỉ đạt **66,2%**. Làm thế nào để nâng độ chính xác phân loại vượt ngưỡng 95% và khóa chặt định dạng mã phân luồng đồng nhất cho cả hai chuỗi siêu thị?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Hệ thống kỹ thuật Prompting cốt lõi và ma trận lựa chọn ứng dụng

Trong tác nghiệp xử lý dữ liệu hàng loạt, nhiều chuyên viên gặp tình trạng dù đã mô tả quy định khá chi tiết nhưng mô hình AI vẫn xuất nhãn kết quả thiếu đồng bộ: dòng trên ghi *"Đổi mới tại quầy"*, dòng dưới ghi *"Hỗ trợ 1 đổi 1"*, dòng khác lại viết giải thích dài ba câu thay vì xuất đúng mã cột. Việc phải chỉnh sửa thủ công lại từng dòng khiến năng suất xử lý lô dữ liệu sụt giảm đáng kể.

Ở quy mô vận hành chuỗi hàng nghìn cửa hàng, sai lệch trong khâu phân luồng đầu vào kéo theo hệ lụy dây chuyền: phiếu bảo hành chuyển nhầm bộ phận kỹ thuật làm trễ hẹn trả thiết bị cho khách, số liệu thống kê tỷ lệ lỗi theo ngành hàng bị nhiễu và phát sinh chi phí điều phối lại hồ sơ giữa siêu thị với trung tâm bảo hành hãng.

### 3.1. Zero-shot Prompting và Few-shot Prompting: Từ giao việc trực tiếp đến học qua ví dụ mẫu

{visual_card_block("Ba Kỹ Thuật Thiết Kế Câu Lệnh Cốt Lõi Trong Nghiệp Vụ", "bolt", 3, [
    ("blue", "pulse", "1. ZERO-SHOT PROMPTING", "Không kèm ví dụ mẫu", "<strong>Cơ chế:</strong> Giao thẳng nhiệm vụ dựa hoàn toàn vào năng lực ngôn ngữ sẵn có của LLM.", "<strong>Phù hợp:</strong> Tóm tắt nhanh, dịch thuật cơ bản, phác thảo ý tưởng đơn lẻ."),
    ("amber", "grid", "2. FEW-SHOT PROMPTING", "Đính kèm 2–5 ví dụ mẫu", "<strong>Cơ chế:</strong> Cung cấp các cặp Đầu vào – Đầu ra chuẩn để AI học chính xác quy luật và khuôn mẫu.", "<strong>Phù hợp:</strong> Phân loại hồ sơ hàng loạt, chuẩn hóa mã bảng tính, giữ giọng văn đặc thù."),
    ("emerald", "user", "3. ROLE-BASED PROMPTING", "Hệ quy chiếu chuyên gia", "<strong>Cơ chế:</strong> Thiết lập chức danh, tiêu chuẩn xét duyệt ngành hàng và nguyên tắc hành xử chuyên môn.", "<strong>Phù hợp:</strong> Thẩm định chính sách hậu mãi, phản biện kế hoạch, tư vấn chuyên sâu."),
])}

Nghiên cứu nền tảng của Brown và cộng sự (2020) chứng minh các LLM sở hữu năng lực {dfn("Học trong ngữ cảnh (In-Context Learning)", "Khả năng của mô hình ngôn ngữ tự nhận diện quy luật xử lý và khuôn mẫu định dạng thông qua vài ví dụ minh họa đặt ngay trong câu lệnh mà không cần huấn luyện lại tham số.")}:
- **Zero-shot Prompting:** Tiết kiệm thời gian soạn thảo và tốn ít token, nhưng AI dễ tự diễn giải tên nhãn khác với quy ước nội bộ (trường hợp chỉ kèm đúng 1 ví dụ minh họa được gọi là {dfn("One-shot Prompting", "Kỹ thuật đính kèm duy nhất 1 cặp ví dụ mẫu Đầu vào - Đầu ra để định hình bố cục trình bày cơ bản cho AI.")}).
- **Few-shot Prompting:** Đính kèm 3–5 cặp ví dụ đại diện trên một {dfn("Không gian nhãn khép kín (Closed Label Space)", "Danh sách cố định các mã phân loại hợp lệ được quy định trước, nghiêm cấm AI tự sáng tạo thêm tên nhãn mới ngoài danh mục.")} giúp mô hình nắm bắt tức thì cả điều kiện biên lẫn cú pháp ký tự đầu ra.

### 3.2. Role-based Prompting và sức mạnh cộng hưởng đa kỹ thuật

**Role-based Prompting** xây dựng {dfn("Hệ quy chiếu chuyên gia (Domain Persona)", "Tập hợp góc nhìn nghề nghiệp, thứ tự ưu tiên xét duyệt và chuẩn mực thuật ngữ gắn với một vị trí chuyên môn cụ thể.")} thay vì chỉ gán danh xưng xã giao. Khi kết hợp thành tổ hợp **`Role-based + Few-shot`** và kiểm soát chặt nguy cơ {dfn("Thiên lệch nhãn mẫu (Label Bias)", "Hiện tượng mô hình nghiêng hẳn về một kết luận do các ví dụ mẫu trong Few-shot chỉ toàn ca đồng ý mà thiếu ca từ chối đối xứng.")}, câu lệnh đạt độ ổn định cao nhất cả về lập luận chính sách lẫn định dạng cột (Schulhoff et al., 2024).

### 3.3. Ma trận lựa chọn kỹ thuật Prompting phù hợp với yêu cầu công việc

{md_table('''| Kỹ thuật Prompting | Tốc độ chuẩn bị | Độ đồng nhất định dạng | Tình huống nghiệp vụ nên lựa chọn |
| :--- | :--- | :--- | :--- |
| **Zero-shot Prompting** | Rất nhanh (1–2 phút) | Trung bình | Tác vụ dùng một lần: tóm tắt email ngắn, dịch đoạn văn thông thường, gợi ý ý tưởng sơ bộ. |
| **Role-based Prompting** | Nhanh (2–3 phút) | Khá cao về giọng văn | Tác vụ tư vấn, giải thích quy định đòi hỏi đúng chuẩn mực nghề nghiệp (Chuyên viên bảo hành, Nhân sự). |
| **Few-shot Prompting** | Trung bình (chọn 3–5 mẫu) | Rất cao (khóa chặt mã nhãn) | Xử lý lô dữ liệu bảng cần đồng bộ 100% mã phân loại để đưa vào Google Sheets thống kê. |
| **Role-based + Few-shot** | Đầu tư chuẩn một lần | Tối ưu cả lý lẽ và khuôn mẫu | Nghiệp vụ cốt lõi nhiều điều kiện biên như thẩm định bảo hành, phân luồng khiếu nại đa ngành hàng. |''')}

```mermaid
flowchart TD
    A["Bắt đầu thiết kế câu lệnh"] --> B{"Cần xử lý hàng loạt & khóa chặt mã nhãn?"}
    B -->|"Không (Tác vụ đơn lẻ)"| C{"Cần góc nhìn chuyên gia đặc thù?"}
    C -->|"Không"| D["Chọn Zero-shot Prompting"]
    C -->|"Có"| E["Chọn Role-based Prompting"]
    B -->|"Có (Chuẩn hóa bảng dữ liệu)"| F{"Nhiều điều kiện biên phức tạp?"}
    F -->|"Ít điều kiện biên"| G["Chọn Few-shot (3 ví dụ mẫu)"]
    F -->|"Nhiều điều kiện biên"| H["Kết hợp Role-based + Few-shot"]
```

### 3.4. Quy trình chung quyết định và thiết kế bộ ví dụ mẫu chuẩn (Standard General Workflow)

1. **Bước 1 – Khóa tập nhãn kết quả:** Liệt kê danh sách cố định các mã nhãn đầu ra được phép sử dụng.
2. **Bước 2 – Chọn 3–5 ví dụ cân bằng nhánh:** Đảm bảo có đủ 1 ca đủ điều kiện, 1 ca quá hạn từ chối và 1 ca sát mốc ranh giới thời gian.
3. **Bước 3 – Đồng bộ 100% cú pháp ví dụ:** Viết mọi cặp `Đầu vào mẫu -> Đầu ra chuẩn` theo cùng một cấu trúc dấu phân cách cột `|`.
4. **Bước 4 – Đặt ca thực tế ở cuối lệnh:** Kết thúc bằng khối dữ liệu cần phân loại để mô hình tiếp nối đúng khuôn mẫu.

### 3.5. Hướng dẫn từng bước thiết kế và chạy câu lệnh Few-shot xử lý dữ liệu bảng trên Gemini & Sheets

1. **Bước 1 – Lọc dòng mẫu trên Google Sheets:** Bật `Data -> Create a filter`, trích 3–5 dòng sạch PII đại diện đủ các nhánh kết quả và gán sẵn nhãn chuẩn của chuyên gia.
2. **Bước 2 – Đóng khuôn mẫu trên Gemini:** Mở **`+ New chat`**, nhập khối `[Vai trò]`, danh sách nhãn khép kín và đặt 3 cặp ví dụ đồng nhất dấu `|` bên trong vùng `[CÁC_VÍ_DỤ_MẪU]`.
3. **Bước 3 – Chạy theo lô 20–30 dòng:** Dán cụm 20–30 dòng cần xử lý vào vùng `[HỒ_SƠ_CẦN_PHÂN_LOẠI]` cuối câu lệnh, yêu cầu xuất bảng Markdown giữ nguyên cột `Case_ID`.
4. **Bước 4 – Đối soát trên Sheets:** Nhấn **`Export to Sheets`** và dùng hàm `COUNTIF` kiểm tra đủ số dòng `Case_ID` cùng tính hợp lệ của toàn bộ mã nhãn.

## 4. Nâng độ chính xác phân loại bảo hành từ 62% lên trên 95% bằng Few-shot và Role-based tại Thế Giới Di Động

Thực nghiệm trên **140 hồ sơ** thuộc tệp `mwg_warranty_reviews_cases.csv` cho thấy rõ lý do `Zero-shot` thất bại ở ca `MWG_CS_001` (*Điện thoại iPhone/Samsung – Báo lỗi màn hình trong 30 ngày – Đã mua 45 ngày*): mô hình bị cuốn theo cụm chữ *"trong 30 ngày"* ở lời khai của khách mà bỏ sót phép đối chiếu số ngày thực tế `45 ngày > 30 ngày`.

Khi đội ngũ MWG chuyển sang tổ hợp **`Role-based + Few-shot`** gồm vai trò *Chuyên viên Thẩm định Hậu mãi MWG* đi kèm 3 ví dụ mẫu cân bằng (*Ví dụ 1: 18 ngày ≤ 30 ngày -> `ĐỔI_MỚI_TẠI_SIÊU_THỊ`; Ví dụ 2: Laptop 380 ngày > 365 ngày -> `BÁO_GIÁ_SỬA_CHỮA_DỊCH_VỤ`; Ví dụ 3: Máy lạnh giao lắp trễ ở ngày thứ 7 -> `ƯU_TIÊN_ĐIỀU_PHỐI_KỸ_THUẬT`*), độ chính xác phân loại tăng vọt lên mức **88,2% đến 97,9%** (tiêu biểu `MWG_CS_003` đạt **97,5%**, `MWG_CS_034` đạt **97,9%**, `MWG_CS_011` đơn 380 ngày đạt **95,7%**) và duy trì **0 ca ảo giác thông tin**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("bolt", "Zero-shot Cho Tác Vụ Nhanh", "Giao trực tiếp yêu cầu không kèm mẫu phù hợp với các việc tóm tắt, dịch thuật đơn lẻ không đòi hỏi mã phân loại cứng."),
    ("grid", "Few-shot Khóa Chuẩn Định Dạng", "Đính kèm 3–5 ví dụ mẫu đại diện đủ các nhánh giúp AI học chính xác logic xét điều kiện và đồng bộ cấu trúc bảng."),
    ("user", "Cộng Hưởng Role-based + Few-shot", "Kết hợp hệ quy chiếu chuyên gia với bộ ví dụ cân bằng mang lại độ chính xác trên 95% cho các bài toán đa điều kiện."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi sử dụng kỹ thuật Few-shot và Role-based Prompting, người thiết kế cần lưu ý nguy cơ từ những sai lầm kỹ thuật sau:",
    "Nguy cơ lớn nhất là thiên lệch nhãn mẫu khi đưa cả 3 ví dụ đều mang kết quả đồng ý đổi mới khiến AI có xu hướng duyệt nhầm cả đơn quá hạn, hoặc viết định dạng giữa các ví dụ mẫu không đồng nhất làm mất tác dụng khóa khuôn đầu ra.",
    "Để tối ưu hóa chất lượng bộ ví dụ mẫu và vai trò chuyên gia trong câu lệnh, doanh nghiệp nên:",
    "Chọn lọc từ 3 đến 5 ví dụ bao phủ đủ nhánh hợp lệ, nhánh từ chối quá hạn và nhánh sát ranh giới ngày thứ 29–30, đồng thời kiểm tra đồng bộ từng ký tự phân cách cột trước khi chạy phân loại hàng loạt."
)}

## 7. Tài liệu tham khảo

1. Brown, T., Mann, B., Ryder, N., Subbiah, M., Kaplan, J. D., Dhariwal, P., & Amodei, D. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems (NeurIPS)*, 33, 1877–1901.
2. Schulhoff, S., Ilie, M., Balepur, N., Kahadze, K., Liu, A., Si, C., & Resnik, P. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
3. Google Cloud. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google Workspace & Gemini Documentation.
""",

    # =========================================================================
    # SESSION 04 - LESSON 02
    # =========================================================================
    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L02_Reading.md": f"""# Lesson 2: Phân rã bài toán và thiết kế chuỗi Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích bản chất của tư duy {dfn("Phân rã bài toán (Task Decomposition)", "Phương pháp chia nhỏ một bài toán nghiệp vụ đa tầng phức tạp thành các nhiệm vụ con tuần tự, đơn nhiệm và dễ kiểm soát chất lượng.")} khi xử lý quy trình nhiều bước.
- Tách một yêu cầu công việc phức tạp thành các bước nhiệm vụ nhỏ độc lập theo nguyên tắc đơn nhiệm và đầu ra tường minh.
- Thiết kế và vận hành {dfn("Chuỗi câu lệnh nối tiếp (Prompt Chaining)", "Kỹ thuật liên kết tuần tự nhiều câu lệnh, trong đó đầu ra đã kiểm duyệt của câu lệnh trước trở thành đầu vào trực tiếp cho câu lệnh kế tiếp.")} kèm chốt kiểm soát trung gian.

{conn_box("Kỹ thuật Few-shot ở Bài học 1 giúp bạn chuẩn hóa rất tốt một tác vụ phân loại đơn lẻ. Tuy nhiên, một hồ sơ hậu mãi phức tạp ngoài thực tế thường đòi hỏi nhiều công đoạn nối tiếp nhau: vừa bóc tách sự kiện từ tin nhắn dài, vừa đối chiếu chéo nhiều quy chế bảo hành – rơi vỡ, lại vừa soạn thư trả lời khách kèm phiếu điều phối nội bộ. Bài học 2 hướng dẫn bạn chia nhỏ bài toán lớn thành dây chuyền câu lệnh mạch lạc.")}

## 2. Thế Giới Di Động và bài toán xử lý hồ sơ khiếu nại hậu mãi nhiều bước

Trong tệp `mwg_warranty_reviews_cases.csv` của Thế Giới Di Động và Điện Máy Xanh, nhiều hồ sơ thực tế bao gồm nhiều tầng điều kiện đan xen: chẳng hạn ca `MWG_CS_024` (khách mua **Nồi chiên & Gia dụng** tại Điện Máy Xanh ở ngày thứ **29** báo làm rơi nứt tay cầm và hỏi quyền lợi đổi mới), ca `MWG_CS_008` (Máy lạnh mua **380 ngày** phản ánh lịch bảo trì trễ hẹn) hay ca `MWG_CS_020` (Phụ kiện mua **7 ngày** muốn bù phí đổi sang dòng cao hơn).

```mermaid
flowchart LR
    A["Hồ sơ khiếu nại đa điều kiện MWG"] --> B["Gộp 4 công đoạn vào 1 câu lệnh dài 1.200 từ"]
    B --> C["AI bỏ sót điều khoản loại trừ rơi vỡ ở đoạn giữa"]
    C --> D["Sai lệch dây chuyền cả thư gửi khách lẫn phiếu nội bộ"]
```

Ban đầu, một số chuyên viên gom cả 4 công đoạn — đọc tin nhắn tự do, trích xuất thông số đơn, tra cứu kép chính sách lỗi kỹ thuật lẫn rơi vỡ, và viết đồng thời email khách hàng cùng phiếu giao việc nội bộ — gộp chung vào một câu lệnh dài hơn 1.200 từ. Hệ quả là mô hình thường bỏ sót điều kiện loại trừ ngoại lực ở đoạn giữa và kéo sai toàn bộ văn bản phía sau. Làm thế nào để tổ chức lại quy trình xử lý thành các chặng câu lệnh độc lập, dễ dàng kiểm soát chất lượng ở từng mắt xích?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Tư duy phân rã bài toán và kiến trúc chuỗi câu lệnh nối tiếp

Trong vận hành nghiệp vụ, khi nhân sự đưa quá nhiều yêu cầu khác bản chất vào một câu lệnh gộp chung quá dài, việc chẩn đoán lỗi trở nên rất khó khăn: khi kết quả cuối bị lệch, người dùng không rõ lỗi phát sinh từ khâu đọc sai ngày mua, khâu áp dụng nhầm điều khoản hay khâu diễn đạt câu chữ. Sửa một chi tiết ở đoạn cuối câu lệnh dài thường vô tình làm xáo trộn phần đầu vốn đã chạy ổn định.

Về mặt kiểm soát rủi ro kinh doanh, lối xử lý gộp một bước làm mất đi điểm dừng kiểm duyệt trung gian của con người. Nếu bước nhận định nguyên nhân hư hỏng ban đầu bị sai lệch mà AI đã tự động viết tiếp thư cam kết đổi máy mới ở bước cuối, doanh nghiệp dễ để lọt quyết định vượt thẩm quyền hoặc tốn gấp đôi thời gian làm lại toàn bộ hồ sơ.

### 3.1. Tư duy phân rã bài toán (Task Decomposition) trong làm việc với AI

{visual_card_block("So Sánh Câu Lệnh Gộp Chung Quá Dài Và Tư Duy Phân Rã Bài Toán", "branch", 2, [
    ("rose", "lock", "1. CÂU LỆNH GỘP CHUNG QUÁ DÀI", "Rủi ro bỏ sót cao", "<strong>Đặc trưng:</strong> Đưa đồng thời 4–5 nhiệm vụ khác bản chất (trích xuất, xét quy chế, viết thư) vào một lượt gửi.", "<strong>Hạn chế:</strong> Dễ quên ràng buộc giữa văn bản; sai bước đầu làm hỏng toàn bộ kết quả cuối."),
    ("emerald", "check", "2. PHÂN RÃ THEO TỪNG CHẶNG NHỎ", "Kiểm soát từng bước", "<strong>Đặc trưng:</strong> Tách thành dây chuyền 2–4 câu lệnh ngắn gọn, mỗi chặng chuyên trách một nhiệm vụ duy nhất.", "<strong>Ưu thế:</strong> Dễ rà soát dữ liệu trung gian; chặng nào chưa đạt chỉ cần tinh chỉnh đúng chặng đó."),
])}

Nghiên cứu về {dfn("Suy luận nhiều bước (Multi-step Reasoning)", "Quá trình dẫn dắt mô hình ngôn ngữ giải quyết tuần tự các bước logic trung gian trước khi đi đến kết luận cuối cùng.")} trên LLM của Wei và cộng sự (2022) chứng minh rằng khi bài toán phức tạp được tách thành các bước trung gian tường minh, độ chính xác logic tăng lên rõ rệt so với việc yêu cầu mô hình nhảy thẳng tới đáp án cuối.

### 3.2. Nguyên tắc chia bài toán phức tạp thành các nhiệm vụ nhỏ

Khi bóc tách bài toán kinh doanh, người thiết kế tuân thủ ba nguyên tắc nền tảng:
- **{dfn("Nguyên tắc Đơn nhiệm (Single Responsibility Principle)", "Quy tắc thiết kế trong đó mỗi câu lệnh con chỉ đảm nhận duy nhất một chức năng nhận thức như Trích xuất, Đối chiếu hoặc Soạn thảo.")}:** Không trộn lẫn bước lọc dữ liệu thô với bước sáng tạo lời văn thuyết phục.
- **Đầu ra trung gian có cấu trúc:** Kết quả mỗi chặng phải trình bày dưới dạng bảng thông số hoặc cặp `Khóa : Giá trị` rõ ràng thay vì đoạn văn xuôi tự do.
- **Nguyên tắc {dfn("MECE (Mutually Exclusive, Collectively Exhaustive)", "Nguyên tắc phân chia công việc đảm bảo các bước con tách bạch không chồng chéo nhau nhưng hợp lại giải quyết trọn vẹn 100% bài toán gốc.")}:** Đảm bảo các chặng không lặp lại thừa công việc của nhau và không bỏ sót yêu cầu đầu ra.

### 3.3. Kỹ thuật chuỗi câu lệnh nối tiếp (Prompt Chaining)

Trong **Prompt Chaining**, kết quả đầu ra của `Prompt 1` sau khi đi qua {dfn("Chốt kiểm duyệt trung gian (Stage-Gate Check)", "Điểm dừng ngắn 10-15 giây để nhân sự rà soát tính chính xác của bảng thông số đầu ra bước trước trước khi nạp sang bước kế tiếp.")} sẽ trở thành đầu vào sạch cho `Prompt 2`, giúp chặn đứng nguy cơ {dfn("Sai số lan truyền (Cascading Error)", "Hiện tượng một dữ kiện trích xuất sai ở chặng đầu không được phát hiện và kéo theo kết luận sai dây chuyền ở tất cả các chặng sau.")} (Google Cloud, 2024; Schulhoff et al., 2024):

{md_table('''| Mắt xích trong chuỗi | Mục tiêu đơn nhiệm | Đầu vào nhận vào (Input) | Quy chuẩn bàn giao dữ liệu sang bước sau (Output) |
| :--- | :--- | :--- | :--- |
| **Prompt 1: Trích xuất** | Lọc bỏ chi tiết cảm xúc, bóc tách thông số cốt lõi. | Tin nhắn phản ánh tự do hoặc biên bản cuộc gọi khách hàng. | Bảng 5 trường: `Chuỗi`, `Ngành hàng`, `Số ngày mua`, `Bản chất sự cố`, `Gói bảo hiểm kèm theo`. |
| **Prompt 2: Đối chiếu** | So khớp thông số sạch với quy chế để chốt hướng xử lý. | Bảng 5 trường đã duyệt từ **Prompt 1** + Đoạn quy chế bảo hành. | Quyết định chuẩn: `Đủ điều kiện đổi (Có/Không)`, `Điều khoản căn cứ`, `Hướng giải quyết & Bộ phận nhận`. |
| **Prompt 3: Soạn thảo** | Chuyển quyết định đã duyệt thành văn bản đúng đối tượng. | Phương án từ **Prompt 2** + Quy chuẩn giọng văn kênh đích. | (1) Tin nhắn/Email phản hồi khách hàng; (2) Phiếu ghi chú điều phối nội bộ siêu thị. |''')}

```mermaid
flowchart LR
    I["Tin nhắn thô phức tạp"] --> P1["Prompt 1: Trích xuất bảng 5 thông số"]
    P1 --> G1{"Duyệt thông số"}
    G1 -->|"Chính xác"| P2["Prompt 2: Đối chiếu quy chế & Chốt phương án"]
    P2 --> G2{"Duyệt phương án"}
    G2 -->|"Đúng chính sách"| P3["Prompt 3: Xuất thư khách hàng & Phiếu nội bộ"]
```

### 3.4. Quy trình chung thiết kế và vận hành chuỗi Prompt nhiều bước (Standard General Workflow)

1. **Bước 1 – Mô hình hóa luồng làm việc chuyên gia:** Liệt kê trình tự đọc hồ sơ, tra bảng quy định, chốt phương án và viết phản hồi của nhân sự giàu kinh nghiệm thành 2–4 mắt xích.
2. **Bước 2 – Thiết kế quy chuẩn bàn giao dữ liệu:** Khớp nối chính xác các trường Output của bước trước với Input mà bước sau cần đọc.
3. **Bước 3 – Thực thi tuần tự kèm kiểm tra mắt thường:** Dành 10–15 giây xác nhận bảng kết quả trung gian trước khi chuyển chặng.
4. **Bước 4 – Tinh chỉnh cục bộ mắt xích yếu:** Nếu văn phong cuối cần điều chỉnh, chỉ sửa `Prompt 3` mà giữ nguyên `Prompt 1` và `Prompt 2`.

### 3.5. Hướng dẫn từng bước thực thi Chuỗi câu lệnh nối tiếp (Prompt Chaining) trên Google Gemini & Docs

1. **Bước 1 – Chuẩn bị khung lưu trữ nháp trên Google Docs:** Tạo 3 mục `Kết quả Chặng 1`, `Kết quả Chặng 2` và `Ấn phẩm Chặng 3`; các phép tính ngày hạn mức hoặc tổng tiền thực hiện trước trên Google Sheets.
2. **Bước 2 – Chạy `Prompt 1` trích xuất bảng sạch:** Gửi tin nhắn thô lên Google Gemini yêu cầu xuất bảng thông số 5 trường; kiểm dò ngay số ngày mua so với hồ sơ gốc.
3. **Bước 3 – Chuyển giao ngữ cảnh sang `Prompt 2`:** Dán bảng thông số đã duyệt vào khối `[DỮ_LIỆU_BƯỚC_1]` kèm đoạn quy chế chính thức vào khối `[QUY_CHẾ_ÁP_DỤNG]` để AI chốt phương án nghiệp vụ.
4. **Bước 4 – Chạy `Prompt 3` xuất đa ấn phẩm:** Nạp phương án đã duyệt vào `Prompt 3` kèm giới hạn số từ và ngôi xưng, sau đó nhấn **`Share & export -> Export to Docs`**.

## 4. Thiết kế chuỗi 3 bước Prompt Chaining giải quyết khiếu nại hậu mãi tại Thế Giới Di Động

Triển khai kiến trúc **`Prompt Chaining (3 buoc)`** trên 35 hồ sơ phức tạp trong tệp `mwg_warranty_reviews_cases.csv`, quy trình giải quyết ca **`MWG_CS_024`** (*Điện Máy Xanh – Nồi chiên & Gia dụng – Hỏi bảo hành rơi vỡ ở ngày thứ 29*) diễn ra mạch lạc qua 3 chặng:
- **Chặng 1 (`Prompt 1`):** Bóc tách đoạn chat dài của khách thành bảng thông số chuẩn: `Điện Máy Xanh | Gia dụng | 29 ngày | Rơi nứt tay cầm rổ chiên (tác động ngoại lực) | Không mua gói bảo hiểm rơi vỡ`.
- **Chặng 2 (`Prompt 2`):** Đối chiếu bảng sạch với quy chế kép, phân định rõ: tuy `29 ngày ≤ 30 ngày`, nhưng chính sách 1 đổi 1 tháng đầu chỉ áp dụng cho lỗi kỹ thuật nhà sản xuất và loại trừ rơi vỡ ngoại lực; từ đó chốt phương án từ chối đổi mới miễn phí, hỗ trợ đặt linh kiện rổ chiên chính hãng có tính phí.
- **Chặng 3 (`Prompt 3`):** Sinh đồng thời tin nhắn giải thích thấu đáo cho khách hàng và phiếu điều phối chuyển quầy bảo hành siêu thị.

Thực nghiệm trên toàn bộ nhóm hồ sơ dùng chuỗi 3 bước đạt độ chính xác từ **88,0% đến 97,7%** (`MWG_CS_024` đạt **97,4%**, `MWG_CS_036` đạt **97,7%**, `MWG_CS_008` đạt **96,7%**) và ghi nhận **0 ca ảo giác thông tin**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("grid", "Tư Duy Task Decomposition", "Thay thế câu lệnh gộp chung quá dài bằng các nhiệm vụ con đơn nhiệm, tuần tự và bao phủ trọn vẹn yêu cầu theo nguyên tắc MECE."),
    ("branch", "Chuỗi Nối Tiếp Prompt Chaining", "Truyền kết quả có cấu trúc của bước trước làm đầu vào sạch cho bước sau giúp AI suy luận chính xác các quy chế đa điều kiện."),
    ("check", "Chốt Kiểm Duyệt Trung Gian", "Đặt điểm rà soát nhanh 10–15 giây giữa các chặng để chặn đứng sai số lan truyền và dễ dàng tinh chỉnh cục bộ từng bước."),
])}

## 6. Lưu ý

{luu_y_section(
    "Khi thiết kế và vận hành chuỗi câu lệnh nối tiếp, người dùng cần lưu ý nguy cơ từ các sai lầm thiết kế sau:",
    "Rủi ro lớn nhất là hiệu ứng sai số lan truyền khi nhân sự sao chép kết quả Bước 1 trích xuất nhầm số ngày mua sang Bước 2 mà không rà soát lại, hoặc chia nhỏ vụn vặt một tác vụ đơn giản thành 7–8 bước gây lãng phí thời gian thao tác.",
    "Để xây dựng chuỗi Prompt tinh gọn, tin cậy và dễ kiểm soát trong công việc thực tế, doanh nghiệp nên:",
    "Duy trì độ dài chuỗi tối ưu từ 2 đến 4 bước ứng với các chặng tư duy lớn (Trích xuất -> Đối chiếu chính sách -> Khởi tạo văn bản) và luôn đóng khuôn đầu ra trung gian dưới dạng bảng ngắn gọn dễ kiểm dò bằng mắt thường."
)}

## 7. Tài liệu tham khảo

1. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., & Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems (NeurIPS)*, 35, 24824–24837.
2. Schulhoff, S., Ilie, M., Balepur, N., Kahadze, K., Liu, A., Si, C., & Resnik, P. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
3. Google Cloud. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google Workspace & Gemini Documentation.
""",

    # =========================================================================
    # SESSION 04 - LESSON 03
    # =========================================================================
    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L03_Reading.md": f"""# Lesson 3: Đánh giá và tối ưu Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Xây dựng bộ tiêu chí đánh giá chất lượng đầu ra của AI dựa trên bốn trụ cột: độ chính xác sự thật, mức độ tuân thủ ràng buộc, tính đầy đủ và chuẩn định dạng giọng văn.
- Nhận diện các biểu hiện của {dfn("Ảo giác thông tin (Hallucination)", "Hiện tượng mô hình AI tự suy diễn thông tin không có thật về số liệu, điều khoản quy chế hoặc nguồn trích dẫn trong văn bản đầu ra.")} và thực hiện kiểm chứng chéo với tài liệu gốc.
- Vận dụng quy trình {dfn("Tối ưu hóa câu lệnh theo vòng lặp (Iterative Prompt Optimization)", "Phương pháp thử nghiệm trên tập ca mẫu, đo lường lỗi sai, tinh chỉnh từng biến trong câu lệnh và kiểm tra hồi quy để đạt độ ổn định cao.")} dựa trên bằng chứng thực nghiệm.

{conn_box("Ở Bài học 1 và Bài học 2, bạn đã trang bị kỹ thuật Few-shot, Role-based và chuỗi câu lệnh nối tiếp Prompt Chaining. Tuy nhiên, không có bản câu lệnh nào đạt độ hoàn thiện tuyệt đối trên mọi tình huống biên ngay từ lần viết đầu tiên. Bài học 3 khép lại cụm Prompting nâng cao bằng năng lực kiểm định chất lượng (đáp ứng chuẩn đầu ra CLO3): thiết lập thước đo nghiệm thu, phát hiện suy diễn thiếu căn cứ và tối ưu hóa câu lệnh có hệ thống.")}

## 2. Thế Giới Di Động và bài toán kiểm soát ảo giác thông tin trong tư vấn hậu mãi

Khi kiểm toán toàn diện **140 hồ sơ bảo hành** trong tệp `mwg_warranty_reviews_cases.csv` của Thế Giới Di Động và Điện Máy Xanh (độ chính xác trung bình toàn tập **86,78%**), bộ phận Kiểm soát Nội bộ phát hiện **11 hồ sơ xuất hiện ảo giác thông tin (`Hallucination_Detected = 1`)**, toàn bộ đều mang trạng thái `Can Chinh Sua Prompt`.

```mermaid
flowchart LR
    A["11 ca lỗi ảo giác trên 140 hồ sơ MWG"] --> B["Thiếu biểu phí phụ kiện & thiếu rào chắn suy diễn"]
    B --> C["AI tự suy diễn phí thu đổi cố định 10% không có thật"]
    C --> D["Rủi ro tranh chấp trực tiếp tại quầy siêu thị"]
```

Phân tích chi tiết các ca lỗi như `MWG_CS_009` (Nồi chiên mua 120 ngày hỏi rơi vỡ), `MWG_CS_033` (Máy lạnh 380 ngày) hay `MWG_CS_045` (Phụ kiện Tai nghe/Sạc mua 29 ngày muốn đổi lên dòng cao hơn), nhóm kiểm toán nhận thấy AI đã tự suy diễn những điều khoản nghe rất hợp lý nhưng hoàn toàn không tồn tại trong quy chế MWG, như *"thu đổi phụ kiện khấu hao cố định 10% không cần hộp"*. Làm thế nào để xây dựng quy trình chấm điểm định lượng, kiểm chứng sự thật và gia cố câu lệnh nhằm triệt tiêu 100% các ca suy diễn sai quy chế này?

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 3. Khung đánh giá chất lượng đầu ra, kiểm chứng sự thật và vòng lặp tối ưu Prompt

Tại nhiều bộ phận kinh doanh, việc nghiệm thu một mẫu câu lệnh thường diễn ra cảm tính: người viết chỉ chạy thử một lần trên tình huống dễ, thấy văn phong trôi chảy liền chia sẻ cho cả phòng sử dụng đại trà. Khi gặp hồ sơ khuyết thông tin hoặc yêu cầu nằm ngoài bảng giá tiêu chuẩn, câu lệnh chưa kiểm định lập tức phát sinh cam kết thiếu căn cứ khiến nhân viên quầy lúng túng trước khách hàng.

Nếu thiếu thước đo định lượng và quy trình đối soát nguồn gốc, doanh nghiệp không thể xác định phiên bản câu lệnh sửa đổi sau thực sự cải thiện chất lượng hay lại gây lỗi mới ở nhánh nghiệp vụ khác. Những con số tự suy diễn lọt qua khâu kiểm duyệt sẽ trực tiếp làm phát sinh chi phí giải quyết khiếu nại và phá vỡ tính thống nhất của quy chuẩn dịch vụ.

### 3.1. Xây dựng bộ tiêu chí đánh giá kết quả đầu ra của AI

{visual_card_block("Bốn Trụ Cột Đánh Giá Chất Lượng Đầu Ra Của Câu Lệnh", "check", 2, [
    ("rose", "target", "1. ĐỘ CHÍNH XÁC SỰ THẬT (ACCURACY)", "Tiêu chí tiên quyết", "<strong>Đo lường:</strong> Mọi con số, mốc ngày, mức phí và điều khoản phải khớp 100% với tài liệu gốc.", "<strong>Ngưỡng đạt:</strong> Tuyệt đối không có chi tiết tự suy diễn không có thật (0 Hallucination)."),
    ("amber", "lock", "2. TÍNH TUÂN THỦ RÀNG BUỘC (COMPLIANCE)", "Kiểm soát ranh giới", "<strong>Đo lường:</strong> Thực hiện đúng giới hạn số từ, quy tắc từ chối ngoại lệ và không vượt thẩm quyền.", "<strong>Ngưỡng đạt:</strong> Tuân thủ trọn vẹn mọi điều kiện khóa trong khối Constraints."),
    ("blue", "layers", "3. TÍNH ĐẦY ĐỦ & TRỌNG TÂM (COMPLETENESS)", "Đáp ứng nhiệm vụ", "<strong>Đo lường:</strong> Giải quyết trọn vẹn các vế yêu cầu của khách hàng, không bỏ sót điều kiện phụ.", "<strong>Ngưỡng đạt:</strong> Có hướng dẫn bước hành động tiếp theo rõ ràng cho người nhận."),
    ("emerald", "doc", "4. ĐỊNH DẠNG & GIỌNG VĂN (FORMAT & TONE)", "Sẵn sàng sử dụng", "<strong>Đo lường:</strong> Xuất đúng cấu trúc bảng hoặc đoạn văn yêu cầu, ngôn từ lịch sự, khách quan.", "<strong>Ngưỡng đạt:</strong> Nhân sự dùng được ngay mà không phải kẻ lại bảng hay sửa bố cục."),
])}

Việc chuyển hóa bốn trụ cột trên thành {dfn("Thang tiêu chí chấm điểm (Evaluation Rubric)", "Bảng thước đo định lượng phân bổ điểm số rõ ràng cho từng tiêu chí chất lượng nhằm đánh giá khách quan các phiên bản câu lệnh.")} giúp đội ngũ so sánh minh bạch hiệu quả giữa bản nháp `v1` và bản nâng cấp `v2`.

### 3.2. Nhận diện Ảo giác thông tin (Hallucination) và quy trình kiểm chứng thông tin

Theo Ji và cộng sự (2023), nhân sự cần nhận diện bốn dạng suy diễn sai lệch phổ biến như {dfn("Ngoại suy vượt dữ kiện (Extrapolation)", "Lỗi AI tự suy đoán thêm nguyên nhân sự cố hoặc quy định mở rộng không hề xuất hiện trong dữ liệu đầu vào.")} và thực hiện {dfn("Kiểm chứng sự thật (Fact-Checking)", "Quy trình đối chiếu từng con số, mốc thời gian, điều khoản và trích dẫn trong phản hồi của AI với văn bản quy chế gốc hoặc nguồn chính thống.")}:

{md_table('''| Dạng suy diễn thiếu căn cứ | Dấu hiệu nhận biết trong đầu ra AI | Phương pháp kiểm chứng thông tin (Fact-Checking) |
| :--- | :--- | :--- |
| **1. Tự suy diễn điều khoản nội bộ** | Nêu mức phần trăm phí thu đổi, thời gian gia hạn hoặc quà tặng không có trong văn bản quy chế. | Đối chiếu từng con số với quy định gốc; buộc AI trích dẫn nguyên văn câu quy chế áp dụng. |
| **2. Nhầm lẫn phép so sánh số học** | Đơn mua 45 ngày nhưng kết luận nằm trong hạn 30 ngày đầu hoặc cộng sai tổng tiền hóa đơn. | Kiểm tra độc lập phép so sánh lớn hơn, nhỏ hơn (`>`, `≤`) và tổng tiền bằng công thức bảng tính. |
| **3. Ngoại suy nguyên nhân sự cố** | Khách báo laptop hao pin sau cập nhật nhưng AI tự kết luận do khách dùng sạc không chính hãng. | Đối soát với tin nhắn gốc của khách; loại bỏ mọi nhận định quy chụp chưa qua kiểm tra kỹ thuật. |
| **4. Sinh nguồn dẫn không tồn tại** | Nêu số hiệu thông tư, báo cáo thị trường hoặc đường dẫn trang web nghe hợp lý nhưng không có thật. | Nhấn nút Double-check (G) trên Gemini và tra cứu trực tiếp tên văn bản trên cổng chính thống. |''')}

### 3.3. Kỹ thuật điều chỉnh và tối ưu Prompt dựa trên kết quả kiểm thử

Khi phát hiện lỗi, người thiết kế áp dụng ba đòn bẩy tinh chỉnh có mục tiêu:
1. **Gia cố {dfn("Rào chắn neo dữ liệu (Grounding Guardrail)", "Mệnh lệnh ràng buộc AI chỉ được phép sử dụng thông tin trong tài liệu đính kèm và phải thông báo chuyển chuyên viên khi dữ liệu chưa đề cập.")}:** Cho phép AI trả lời *"Cần chuyển chuyên viên tra cứu trực tiếp"* khi quy chế không ghi mức phí cụ thể, giải tỏa áp lực buộc mô hình tự suy đoán theo xác suất.
2. **Áp dụng kỹ thuật {dfn("Trích dẫn trước, kết luận sau (Cite-then-Conclude)", "Kỹ thuật yêu cầu mô hình trích xuất nguyên văn câu quy định gốc ở cột trước rồi mới đưa ra kết luận xử lý ở cột sau nhằm triệt tiêu ảo giác.")}:** Giúp phát hiện tức thì mọi dòng kết luận không có câu gốc nâng đỡ.
3. **Tinh chỉnh đơn biến và {dfn("Kiểm thử hồi quy (Regression Check)", "Việc chạy lại toàn bộ tập ca kiểm thử chuẩn sau mỗi lần sửa câu lệnh để đảm bảo bản vá lỗi mới không làm hỏng các ca đã đạt chuẩn trước đó.")}:** Mỗi lượt chỉ sửa một thành phần rồi đo lường lại trên tập mẫu.

### 3.4. Quy trình chung kiểm thử và cải tiến liên tục câu lệnh nghiệp vụ (Standard General Workflow)

```mermaid
flowchart LR
    A["1. Lập tập 5-10 ca kiểm thử (Chuẩn, Biên, Khuyết dữ liệu)"] --> B["2. Chạy thử & Chấm điểm theo 4 trụ cột"]
    B --> C["3. Đối soát Fact-Checking phát hiện ảo giác"]
    C --> D["4. Gia cố Rào chắn / Few-shot & Kiểm thử hồi quy"]
```

1. **Bước 1 – Chuẩn bị tập mẫu đại diện:** Chọn 5–10 ca gồm ca chuẩn, ca sát mốc hạn (ngày 29, ngày 31) và ca hỏi ngoài bảng giá.
2. **Bước 2 – Chấm điểm định lượng:** Chạy câu lệnh và chấm điểm theo 4 trụ cột Rubric.
3. **Bước 3 – Phân tích căn nguyên lỗi:** Xác định lỗi do thiếu dữ liệu bối cảnh, thiếu rào chắn cấm suy diễn hay thiếu ví dụ mẫu biên.
4. **Bước 4 – Nâng cấp và kiểm thử hồi quy:** Cập nhật lên bản `v2` và xác nhận toàn bộ tập mẫu đều đạt chuẩn.

### 3.5. Hướng dẫn từng bước kiểm toán chống ảo giác và tối ưu Prompt trên Gemini & Sheets

1. **Bước 1 – Lập bảng chấm trên Google Sheets:** Tạo các cột `Mã ca`, `Nhóm kịch bản`, `Đáp án chuẩn`, `Đầu ra v1`, `Cờ Ảo giác (0/1)`, `Điểm v1`, `Đầu ra v2`.
2. **Bước 2 – Bật cột trích dẫn gốc trên Gemini:** Yêu cầu Gemini xuất cột `Câu quy định gốc` đứng liền trước cột `Kết luận xử lý`.
3. **Bước 3 – Đối soát kép bằng nút `G` và công thức Sheets:** Nhấn nút chữ **`G`** cho thông tin công khai và dùng hàm so sánh trên Google Sheets cho phép tính thời hạn, số tiền nội bộ.
4. **Bước 4 – Nâng cấp `Prompt v2` và chạy lại toàn bảng:** Bổ sung điều khoản cấm tự ước lượng phần trăm phí, chạy lại toàn bộ các dòng kiểm thử để xác nhận `SUM(Cờ Ảo giác) = 0`.

## 4. Triệt tiêu 11 ca ảo giác thông tin và chuẩn hóa quy trình nghiệm thu Prompt tại Thế Giới Di Động

Bóc tách **11 ca `Hallucination_Detected = 1`** trong tệp `mwg_warranty_reviews_cases.csv` (như `MWG_CS_009`, `MWG_CS_021`, `MWG_CS_033`, `MWG_CS_045`), đội ngũ Kiểm soát Chất lượng MWG xác định tất cả đều xuất phát từ câu lệnh `Zero-shot` không có rào chắn khi khách hỏi mức phí nằm ngoài bảng quy chế tiêu chuẩn. Điển hình ở ca **`MWG_CS_045`** (*Phụ kiện Tai nghe/Sạc mua 29 ngày muốn đổi lên dòng cao hơn*), do bảng chính sách không ghi tỷ lệ cố định nên AI đã tự suy diễn mức khấu hao 10%.

Nhóm dự án nâng cấp câu lệnh qua hai bước: (1) Chuyển sang tổ hợp `Role-based + Few-shot` có mẫu cho ngành Phụ kiện; (2) Khóa rào chắn bắt buộc so sánh tường minh `Purchase_Days_Elapsed` với mốc `30 ngày` / `365 ngày`, đồng thời quy định nếu bảng chính sách không nêu con số phần trăm thu đổi thì bắt buộc hướng dẫn khách mang sản phẩm ra siêu thị định giá trực tiếp, nghiêm cấm tự ước lượng. Sau kiểm thử hồi quy trên 140 hồ sơ, số ca ảo giác giảm về **0/11 ca**, độ chính xác nhóm ca khó tăng từ ~68% lên trên **93%**, đạt chuẩn `Dat Chuan Nghiep Vu`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Tổng kết

{summary_grid([
    ("check", "Bốn Trụ Cột Nghiệm Thu", "Đánh giá khách quan phản hồi AI qua Độ chính xác sự thật, Tính tuân thủ ràng buộc, Tính đầy đủ trọng tâm và Chuẩn định dạng."),
    ("search", "Kiểm Chứng Chống Ảo Giác", "Nhận diện 4 dạng suy diễn thiếu căn cứ và luôn đối soát số liệu, thời hạn, điều khoản với tài liệu gốc cùng bảng tính."),
    ("pulse", "Vòng Lặp Tối Ưu Thực Nghiệm", "Gia cố rào chắn cho phép báo thiếu dữ liệu, buộc trích dẫn trước khi kết luận và chạy kiểm thử hồi quy trên tập ca biên."),
])}

## 6. Lưu ý

{luu_y_section(
    "Trong quá trình đánh giá và tối ưu câu lệnh, nhân sự nghiệp vụ cần đặc biệt lưu ý nguy cơ từ các sai lầm kiểm thử sau:",
    "Sai lầm phổ biến nhất là chỉ chạy thử trên một tình huống thuận lợi rồi vội ban hành mà bỏ qua các ca sát ranh giới hạn mức hoặc ca khuyết biểu phí, cũng như sửa đồng loạt cả 5 phần câu lệnh khiến không thể xác định thay đổi nào thực sự khắc phục được lỗi.",
    "Để đảm bảo chất lượng đầu ra vững chắc và loại bỏ triệt để rủi ro ảo giác thông tin, doanh nghiệp nên:",
    "Duy trì tập kiểm thử chuẩn từ 5 đến 10 ca đa dạng, cài đặt sẵn lối thoát an toàn cho phép AI thông báo chuyển chuyên viên khi tài liệu chưa quy định mức phí và yêu cầu trích dẫn điều khoản gốc trước mọi kết luận."
)}

## 7. Tài liệu tham khảo

1. Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., & Fung, P. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys*, 55(12), 1–38.
2. Schulhoff, S., Ilie, M., Balepur, N., Kahadze, K., Liu, A., Si, C., & Resnik, P. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.
3. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
4. Google Cloud. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google Workspace & Gemini Documentation.
""",
}


ESSAYS_S01_S04 = {
    # =========================================================================
    # SESSION 01 ESSAYS (FPT Retail)
    # =========================================================================
    r"Session 01 - Tổng quan về AI tạo sinh\Bai_Doc\AI101_S01_L01_Essay.md": """# Câu hỏi tự luận: Tổng quan về AI và Generative AI

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Phân biệt hệ thống AI phân tích truyền thống và Mô hình ngôn ngữ lớn tại chuỗi bán lẻ
**Câu hỏi:** Trong buổi rà soát công nghệ tại FPT Retail, một thực tập sinh cho rằng phần mềm dự báo số lượng hộp thuốc tiêu thụ tuần tới tại Nhà thuốc Long Châu và công cụ Google Gemini hỗ trợ viết email khuyến mãi tại FPT Shop đều hoạt động giống hệt nhau vì cùng là AI. Dựa trên kiến thức bài đọc, bạn hãy phân biệt rõ mối quan hệ giữa Trí tuệ nhân tạo (AI), AI tạo sinh (Generative AI) và Mô hình ngôn ngữ lớn (LLM) để giải thích lại cho thực tập sinh này.
**Câu trả lời:** Trí tuệ nhân tạo (AI) là lĩnh vực bao trùm xây dựng các hệ thống mô phỏng trí tuệ con người, trong đó phần mềm dự báo sản lượng thuốc tại Long Châu thuộc nhóm AI phân tích truyền thống chuyên quan sát dữ liệu lịch sử để đưa ra con số dự báo. Ngược lại, AI tạo sinh (Generative AI) là nhánh con của AI học phân phối xác suất của dữ liệu để tạo mới văn bản, hình ảnh hoặc âm thanh. Mô hình ngôn ngữ lớn (LLM) như công cụ viết email tại FPT Shop là nhóm mô hình chuyên biệt thuộc AI tạo sinh, được huấn luyện trên kho văn bản lớn để đọc hiểu ngữ cảnh và sinh ngôn ngữ tự nhiên.

### Câu 2: Giải thích nguyên lý dự đoán từ theo xác suất của Mô hình ngôn ngữ lớn
**Câu hỏi:** Khi sử dụng công cụ AI để tóm tắt cùng một biên bản khảo sát dịch vụ ẩn danh tại quầy FPT Shop ở hai lượt chạy khác nhau, chuyên viên chăm sóc khách hàng nhận thấy hai bản tóm tắt có cách dùng từ hơi khác nhau dù ý chính vẫn tương đồng. Vận dụng nguyên lý hoạt động của Mô hình ngôn ngữ lớn trong bài đọc, bạn hãy giải thích vì sao hệ thống không trả về một đoạn văn bản cố định giống hệt nhau.
**Câu trả lời:** Mô hình ngôn ngữ lớn không lưu trữ sẵn các trang văn bản cố định như công cụ tra cứu cơ sở dữ liệu mà vận hành qua ba cơ chế nối tiếp: đầu tiên là tách câu lệnh thành các đơn vị từ cơ bản (Token); tiếp theo là đưa toàn bộ chuỗi token vào xử lý mối liên hệ ngữ nghĩa trong phạm vi Cửa sổ ngữ cảnh (Context Window); cuối cùng là tính phân phối xác suất trên bộ từ điển để dự đoán từng đơn vị từ tiếp theo phù hợp nhất. Chính cơ chế ước lượng xác suất chuỗi từ này khiến hai lần sinh phản hồi có thể khác biệt nhẹ về cách diễn đạt nhưng vẫn giữ nguyên ý nghĩa cốt lõi.

### Câu 3: Nhận diện rủi ro Ảo giác thông tin đối với tác vụ y tế tại Nhà thuốc Long Châu
**Câu hỏi:** Một nhân viên mới đề xuất cho phép công cụ trò chuyện AI tự động soạn hướng dẫn liều dùng thuốc kê đơn gửi trực tiếp cho bệnh nhân cao tuổi tại Nhà thuốc Long Châu vì thấy AI viết câu chữ rất mạch lạc, chuyên nghiệp. Dựa vào kiến thức về giới hạn của AI tạo sinh, bạn hãy chỉ rõ rủi ro cốt lõi của đề xuất này và cách xử lý đúng chuẩn.
**Câu trả lời:** Đề xuất này tiềm ẩn rủi ro nghiêm trọng do hiện tượng Ảo giác thông tin (Hallucination) và việc AI hoàn toàn không có tư cách pháp nhân chịu trách nhiệm pháp lý y tế. Vì LLM ghép nối chuỗi từ theo xác suất thống kê chứ không nắm vững sinh lý bệnh cá nhân hay tương tác thuốc lâm sàng của từng người bệnh, sự trôi chảy về ngôn từ không đảm bảo tính chính xác y khoa và rất dễ dẫn đến thông tin liều lượng tự suy diễn không có thật. Do đó, FPT Retail phải cấm dùng văn bản AI tự sinh làm chỉ định thuốc trực tiếp và bắt buộc do dược sĩ có chứng chỉ hành nghề thẩm định.
""",

    r"Session 01 - Tổng quan về AI tạo sinh\Bai_Doc\AI101_S01_L02_Essay.md": """# Câu hỏi tự luận: Ứng dụng AI trong doanh nghiệp

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Xác định nhóm ứng dụng AI tạo sinh phù hợp cho từng phòng ban
**Câu hỏi:** Ban Chuyển đổi số FPT Retail đang phân loại ba đầu việc thực tế gồm: soạn bản nháp email thông báo khuyến mãi laptop tại FPT Shop, cô đọng khảo sát dịch vụ của 500 khách hàng ẩn danh tại phòng Kế toán và chuyển thông tin trên ảnh chụp hóa đơn nhà cung cấp thành bảng dữ liệu. Dựa trên bốn nhóm ứng dụng trọng tâm của AI tạo sinh trong bài đọc, bạn hãy xếp từng đầu việc trên vào đúng nhóm tương ứng và nêu giá trị tác nghiệp của chúng.
**Câu trả lời:** Theo bốn nhóm ứng dụng cốt lõi trong doanh nghiệp, việc soạn bản nháp email khuyến mãi tại FPT Shop thuộc nhóm Sáng tạo và biên tập nội dung, giúp xóa bỏ rào cản trang trắng và tạo nhanh nhiều phương án thông điệp. Việc cô đọng khảo sát 500 khách hàng ẩn danh thuộc nhóm Tổng hợp và tóm tắt thông tin, giúp nắm bắt nhanh các điểm nghẽn dịch vụ chính. Việc đọc ảnh chụp hóa đơn nhà cung cấp sang bảng thuộc nhóm Trích xuất và phân loại dữ liệu, giúp chuyển dữ liệu phi cấu trúc thành bảng chuẩn phục vụ đối soát nhanh chóng.

### Câu 2: Đánh giá mức độ phù hợp của tác vụ trước khi giao cho AI hỗ trợ
**Câu hỏi:** Trưởng cửa hàng FPT Shop cân nhắc giữa hai việc: dùng AI hỗ trợ tổng hợp ý kiến góp ý giao hàng lặp lại hằng tuần và dùng AI tự động ra quyết định phê duyệt hoàn tiền ngoài chính sách bảo hành cho một khách hàng đang khiếu nại gay gắt. Vận dụng bốn tiêu chí chọn việc trong bài đọc, bạn hãy giải thích tác vụ nào phù hợp để AI hỗ trợ và tác vụ nào phải do con người đảm nhiệm chính.
**Câu trả lời:** Đối chiếu bốn tiêu chí tần suất quy luật, sự sẵn có dữ liệu đầu vào, mức độ rủi ro sai số và yêu cầu thẩm quyền thấu cảm, tác vụ tổng hợp góp ý giao hàng hằng tuần rất phù hợp để AI hỗ trợ vì lặp lại theo quy luật, sẵn có văn bản đầu vào và dễ kiểm dò lỗi bằng mắt thường. Ngược lại, tác vụ duyệt hoàn tiền ngoài chính sách bảo hành là sự kiện ngoại lệ nhạy cảm, đòi hỏi sự thấu cảm trực tiếp với khách hàng bức xúc và gắn liền thẩm quyền phê duyệt tài chính cá nhân nên bắt buộc do quản lý cửa hàng đảm nhiệm chính.

### Câu 3: Phân tầng kiểm soát theo nguyên tắc Human-in-the-Loop
**Câu hỏi:** Sau một tháng dùng AI trích xuất bảng số tiền từ ảnh hóa đơn nhà cung cấp tại bộ phận Marketing Bán lẻ FPT Retail, một chuyên viên thấy AI đọc khá chuẩn nên dự định bỏ luôn bước kiểm dò lại với ảnh hóa đơn gốc để tiết kiệm thời gian. Dựa trên mô hình ba cấp độ quản trị Human-in-the-Loop, bạn hãy đánh giá rủi ro của thói quen này và nêu quy trình kiểm soát đúng.
**Câu trả lời:** Ý định bỏ qua bước đối chiếu gốc mắc phải tâm lý chủ quan do tự động hóa (Automation Complacency), vi phạm nguyên tắc trách nhiệm giải trình luôn thuộc về con người 100%. Nghiệp vụ trích xuất số liệu thanh toán từ ảnh hóa đơn thuộc Cấp độ 2 (rủi ro trung bình: AI trích xuất, con người đối chiếu gốc), nơi chữ mờ hoặc góc chụp nghiêng có thể khiến AI nhận diện lệch chữ số dẫn đến sai sót hạch toán. Vì vậy, chuyên viên vẫn dùng AI để rút ngắn khâu nhập tay nhưng bắt buộc giữ bước đối chiếu các con số thành tiền trọng yếu với chứng từ gốc trước khi trình duyệt.
""",

    r"Session 01 - Tổng quan về AI tạo sinh\Bai_Doc\AI101_S01_L03_Essay.md": """# Câu hỏi tự luận: Làm quen với Google Gemini

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Quản lý phiên hội thoại và kiểm chứng thông tin trên Google Gemini
**Câu hỏi:** Một chuyên viên vận hành tại FPT Shop sử dụng duy nhất một cửa sổ trò chuyện trên Google Gemini suốt cả tuần để vừa soạn nội dung tiếp thị điện thoại, vừa tóm tắt báo cáo nhân sự, vừa tra cứu thông tin thị trường bên ngoài mà không kiểm chứng lại nguồn. Từ các tính năng cơ bản của Google Gemini trong bài đọc, bạn hãy chỉ ra bất cập của cách làm này và hướng khắc phục đúng chuẩn.
**Câu trả lời:** Việc dồn nhiều công việc khác chủ đề vào chung một luồng chat kéo dài sẽ gây ra hiện tượng nhiễm chéo ngữ cảnh (Context Contamination), khiến thông tin hoặc giọng điệu của tác vụ trước làm sai lệch phản hồi của tác vụ sau. Để thao tác chuyên nghiệp trên Google Gemini, chuyên viên cần nhấn nút tạo cuộc trò chuyện mới (+ New chat) và đặt tên riêng cho từng chủ đề độc lập. Đồng thời, khi tra cứu thông tin sự kiện bên ngoài, nhân sự cần kích hoạt tính năng kiểm chứng phản hồi (nút chữ G - Double-check response) để đối chiếu nguồn xác thực trước khi đưa vào báo cáo.

### Câu 2: Khai thác tương tác đa phương thức trong xử lý chứng từ bán lẻ
**Câu hỏi:** Khi nhận được xấp ảnh chụp biên nhận giao hàng từ nhà cung cấp phụ kiện kèm tệp PDF quy định đổi trả, nhân viên hành chính tại FPT Retail vẫn mở ảnh trên điện thoại rồi gõ tay từng dòng mã hàng vào bảng tính mất gần một giờ. Dựa vào kiến thức về tương tác đa phương thức trên Google Gemini, bạn hãy hướng dẫn nhân viên này quy trình rút ngắn thời gian xử lý.
**Câu trả lời:** Google Gemini sở hữu kiến trúc đa phương thức gốc, cho phép tiếp nhận và xử lý đồng thời văn bản, hình ảnh và tệp tài liệu trong cùng một lượt yêu cầu. Sau khi kiểm tra chứng từ không chứa thông tin cá nhân nhạy cảm, nhân viên chỉ cần chụp ảnh phẳng, đủ sáng, tải lên phiên trò chuyện mới qua nút đính kèm tệp (+ Add files) và viết câu lệnh chỉ rõ các cột cần trích xuất cùng quy tắc ghi chú rõ ô bị mờ thay vì tự suy đoán số. Khi bảng kết quả hiện ra, nhân viên nhấn nút xuất thẳng sang Google Sheets rồi đối chiếu nhanh tổng tiền với ảnh gốc.

### Câu 3: Thực hiện ẩn danh hóa dữ liệu định danh cá nhân (PII) trước khi tải lên AI
**Câu hỏi:** Để chuẩn bị chiến dịch chăm sóc khách hàng thân thiết tại Nhà thuốc Long Châu, một nhân viên dự định tải trực tiếp tệp bảng tính chứa Họ tên, Số điện thoại, Địa chỉ nhà riêng và Lịch sử mua thuốc của 500 khách hàng lên tài khoản Google Gemini cá nhân nhằm nhờ phân nhóm nhu cầu. Vận dụng nguyên tắc bảo mật thông tin trong bài đọc, bạn hãy giải thích vi phạm của hành động này và quy trình xử lý an toàn.
**Câu trả lời:** Tệp bảng tính này chứa đồng thời dữ liệu định danh cá nhân cơ bản (họ tên, số điện thoại, địa chỉ) và dữ liệu cá nhân nhạy cảm (lịch sử mua thuốc y tế); việc tải nguyên bản lên công cụ AI công cộng vi phạm nghiêm trọng quy định bảo vệ dữ liệu cá nhân và gây nguy cơ rò rỉ thông tin khách hàng. Theo quy trình làm sạch trước khi tải lên, nhân viên bắt buộc tạo bản sao làm việc trên Google Sheets, xóa toàn bộ cột họ tên, số điện thoại, địa chỉ hoặc thay bằng mã ẩn danh như KH_001, chỉ giữ lại nhóm nhu cầu chung để phân tích trên Gemini.
""",

    # =========================================================================
    # SESSION 02 ESSAYS (Coolmate)
    # =========================================================================
    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L01_Essay.md": """# Câu hỏi tự luận: Tư duy giao tiếp với AI

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Giải thích sự khác biệt giữa ngữ cảnh ngầm định và ngữ cảnh tường minh tại Coolmate
**Câu hỏi:** Một tư vấn viên lâu năm tại trung tâm Chăm sóc khách hàng Coolmate gõ vào Google Gemini câu lệnh vỏn vẹn bốn chữ: "Soạn thư đổi áo" cho khách hàng mua Áo Thun Excool cách đây 75 ngày, và bất ngờ khi thấy AI tự hứa đổi mới miễn phí trong vòng 7 ngày tại quầy cửa hàng. Dựa vào cơ chế AI tiếp nhận và giải mã ngữ cảnh trong bài đọc, bạn hãy giải thích nguyên nhân dẫn đến phản hồi sai lệch này.
**Câu trả lời:** Nguyên nhân xuất phát từ việc tư vấn viên nhầm lẫn giữa ngữ cảnh ngầm định của đồng nghiệp con người với ngữ cảnh tường minh cần cung cấp cho AI. Ở đầu phiên trò chuyện mới, mô hình AI hoàn toàn không biết Coolmate vận hành theo mô hình trực tuyến D2C đổi trả tận nơi hay có mốc giới hạn 60 ngày và đơn hàng này đã qua 75 ngày. Khi người dùng bỏ khuyết các dữ kiện cốt lõi đó, LLM tự động lấp đầy khoảng trống bằng thông lệ đổi hàng tại cửa hàng trong 7 ngày phổ biến trên Internet, dẫn đến câu trả lời sai hoàn toàn so với quy chế công ty.

### Câu 2: Vận dụng nguyên lý GIGO để cải thiện chất lượng câu lệnh chăm sóc khách hàng
**Câu hỏi:** Trong đợt kiểm toán 120 yêu cầu khách hàng của Coolmate, một số nhân viên phàn nàn rằng công cụ AI viết văn phong quá sáo rỗng, thiếu thực tế nên điểm chất lượng trung bình chỉ đạt 4,25/10 điểm. Vận dụng nguyên lý GIGO và tư duy ủy thác công việc trong bài đọc, bạn hãy phân tích gốc rễ vấn đề và định hướng thay đổi tư duy cho đội ngũ.
**Câu trả lời:** Theo nguyên lý GIGO (Đầu vào kém chất lượng dẫn đến đầu ra sai lệch), mô hình ngôn ngữ đóng vai trò bộ khuếch đại chất lượng thông tin đầu vào chứ không thể tự biết dữ kiện đơn hàng nội bộ. Điểm số 4,25/10 bắt nguồn từ tư duy tìm kiếm từ khóa thụ động khi nhân sự chỉ gõ vài từ sơ lược thiếu thông số sản phẩm, thời gian mua và kênh nhận tin. Để khắc phục, đội ngũ cần chuyển sang tư duy ủy thác công việc chủ động như hướng dẫn một nhân sự mới nhận việc: cung cấp tường minh tình huống, điều khoản chính sách áp dụng, giới hạn độ dài và bố cục mong muốn.

### Câu 3: Nhận diện lỗi xung đột chỉ dẫn và thiếu định dạng đầu ra trên kênh chat
**Câu hỏi:** Khi xử lý yêu cầu xuất hóa đơn GTGT trên TikTok Shop của khách hàng Coolmate, một nhân viên viết câu lệnh: "Hãy giải thích chi tiết toàn bộ 5 trường thông tin xuất hóa đơn công ty và quy định thời hạn kê khai thuế 7 ngày, nhưng chỉ được viết gói gọn trong 1 câu dưới 15 từ". Dựa trên năm lỗi giao tiếp thường gặp trong bài đọc, bạn hãy chỉ tên lỗi sai trong câu lệnh này và cách điều chỉnh hợp lý.
**Câu trả lời:** Câu lệnh trên vi phạm trực tiếp lỗi đặt nhiều yêu cầu tự mâu thuẫn nhau (Xung đột chỉ dẫn - Instruction Conflict): khối lượng thông tin bắt buộc gồm 5 trường dữ liệu doanh nghiệp kèm điều khoản hạn mức 7 ngày không thể truyền tải đầy đủ và lịch sự trong giới hạn dưới 15 từ, khiến mô hình buộc phải bỏ sót thông tin quan trọng. Để sửa lại đúng chuẩn giao tiếp trên kênh chat di động TikTok Shop, nhân viên cần điều chỉnh giới hạn độ dài tương xứng khoảng 70 đến 90 từ và nêu rõ định dạng chia thành danh sách gạch đầu dòng ngắn gọn dễ đọc.
""",

    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L02_Essay.md": """# Câu hỏi tự luận: Cấu trúc của một Prompt hiệu quả

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Phối hợp vai trò của 5 thành phần trong cấu trúc câu lệnh RCTCO
**Câu hỏi:** Để khắc phục tình trạng mỗi ca trực viết câu trả lời một kiểu trên 5 kênh trực tuyến, trưởng bộ phận Dịch vụ khách hàng Coolmate yêu cầu chuẩn hóa toàn bộ câu lệnh theo khung 5 thành phần RCTCO. Dựa trên kiến thức bài đọc, bạn hãy giải thích ngắn gọn chức năng phối hợp của ba tầng Định vị (Role, Context), Hành động (Task) và Kiểm soát (Constraints, Output Format) khi xử lý một ca khiếu nại giao hàng chậm trên Zalo OA.
**Câu trả lời:** Trong khung kiến trúc RCTCO, tầng Định vị gồm Role xác lập góc nhìn và giọng văn cầu thị của chuyên viên CSKH Coolmate, kết hợp Context nạp đầy đủ dữ kiện đơn hàng đặt 5 ngày trước bị trễ hẹn 2 ngày trên Zalo OA. Tầng Hành động (Task) sử dụng động từ đơn nghĩa chỉ định rõ việc soạn tin nhắn xin lỗi và đưa ra hai hướng hỗ trợ kiểm tra lộ trình hoặc hoàn tiền. Cuối cùng, tầng Kiểm soát gồm Constraints khóa ranh giới dưới 90 từ, cấm tự hứa tặng thẻ quà tặng ngoài quy chế và Output Format đóng khuôn bố cục 3 đoạn ngắn dễ đọc trên điện thoại.

### Câu 2: Sử dụng động từ hành động đơn nghĩa và dấu phân tách dữ liệu
**Câu hỏi:** Khi nhờ Google Gemini hỗ trợ trả lời một tin nhắn khách hàng đang bức xúc viết câu "Yêu cầu hủy ngay tài khoản và xóa hết dữ liệu cho tôi", tư vấn viên Coolmate dán thẳng câu này nối liền vào dòng lệnh "Hãy cho ý kiến xử lý đơn hàng này" mà không có ký hiệu ngăn cách. Vận dụng kiến thức bài đọc, bạn hãy chỉ ra hai điểm yếu kỹ thuật trong cách viết câu lệnh này và cách sửa chuẩn xác.
**Câu trả lời:** Cách viết trên mắc hai lỗi kỹ thuật: thứ nhất là dùng cụm từ giao việc mơ hồ "cho ý kiến xử lý" thay vì động từ hành động đơn nghĩa tại mục Task; thứ hai là thiếu dấu phân tách dữ liệu (Delimiters) khiến mô hình AI dễ hiểu nhầm câu mệnh lệnh bức xúc của khách thành chỉ thị điều khiển trực tiếp của người dùng. Tư vấn viên cần sửa lại bằng cách bọc nguyên văn tin nhắn khách hàng vào giữa cặp dấu ngoặc kép ba hoặc nhãn dữ liệu riêng trong mục Bối cảnh, đồng thời dùng động từ rõ ràng như "Soạn thảo tin nhắn phản hồi trấn an khách hàng và hướng dẫn xác nhận yêu cầu".

### Câu 3: Tối ưu thao tác chỉnh sửa câu lệnh RCTCO trên giao diện Google Gemini
**Câu hỏi:** Sau khi chạy thử câu lệnh RCTCO lần đầu trên Google Gemini để soạn email đổi trả Áo Thun Excool, nhân viên Coolmate thấy câu trả lời hơi dài hơn mong muốn nên liên tục gõ thêm 5 lượt tin nhắn ngắn nối đuôi bên dưới để giục AI sửa lại từng câu, làm cuộc trò chuyện trở nên rối rắm. Theo hướng dẫn thao tác trong bài đọc, nhân viên nên sử dụng tính năng nào trên giao diện Gemini để giữ cửa sổ ngữ cảnh gọn sạch?
**Câu trả lời:** Thay vì nhắn nối đuôi nhiều lượt rời rạc dễ làm loãng cửa sổ ngữ cảnh và không lưu lại được bản câu lệnh hoàn chỉnh, nhân viên nên di chuột lên góc phải của chính câu lệnh RCTCO vừa gửi, nhấp vào biểu tượng cây bút chỉnh sửa (Edit) để bổ sung trực tiếp giới hạn số từ cụ thể (ví dụ từ 130 đến 170 từ) thẳng vào khối Ràng buộc hoặc điều chỉnh bố cục tại khối Định dạng đầu ra, sau đó nhấn Cập nhật (Update). Thao tác sửa tại gốc này vừa giữ phiên hội thoại sạch sẽ vừa tạo ra ngay một mẫu câu lệnh hoàn chỉnh để tái sử dụng cho các ca sau.
""",

    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L03_Essay.md": """# Câu hỏi tự luận: Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Áp dụng tư duy ngược từ kết quả đầu ra khi xử lý đơn hàng quá hạn tại Coolmate
**Câu hỏi:** Cấp quản lý tại trung tâm CSKH Coolmate giao nhiệm vụ thiết kế câu lệnh trả lời nhóm khách hàng muốn đổi size Áo Polo Cafe nhưng đơn hàng đã mua cách đây 75 ngày (vượt quá thời hạn 60 ngày theo quy chế). Vận dụng tư duy ngược từ đầu ra (Outcome-Backward Thinking) với ba câu hỏi định vị mục tiêu trong bài đọc, bạn hãy xác định kết quả mong muốn trước khi viết câu lệnh.
**Câu trả lời:** Áp dụng ba câu hỏi định vị mục tiêu ngược từ đầu ra: thứ nhất, đối tượng đọc kết quả là khách hàng cũ từng mua sản phẩm Coolmate đang chờ hỗ trợ trên kênh trực tuyến nên cần giọng văn ấm áp, trân trọng thay vì thông báo hành chính khô khan; thứ hai, hành động tiếp theo mong muốn là khách hàng thông cảm với quy định chung và tiếp tục duy trì thiện cảm với thương hiệu ở các lần mua sau; thứ ba, tiêu chuẩn nghiệm thu bắt buộc là giải thích minh bạch đơn hàng 75 ngày đã vượt mốc đổi trả 60 ngày nên từ chối đổi mới, đồng thời tuyệt đối không tự suy diễn mã giảm giá không có thật.

### Câu 2: Chắt lọc ba lớp thông tin đầu vào thay vì sao chép nguyên cuốn sổ tay quy chế
**Câu hỏi:** Để AI nắm được quy định công ty khi trả lời khách xin xuất hóa đơn GTGT trên kênh TikTok Shop của Coolmate, một nhân viên dự định sao chép toàn bộ cuốn sổ tay vận hành nội bộ dài 15 trang (gồm cả quy chế tuyển dụng, bảo trì kho bãi và đổi trả quần áo) dán vào câu lệnh. Dựa trên ba lớp thông tin đầu vào trong bài đọc, bạn hãy giải thích vì sao không nên làm vậy và chỉ rõ những thông tin cần trích lục.
**Câu trả lời:** Sao chép tràn lan cả 15 trang quy chế không liên quan sẽ làm loãng sự tập trung trong cửa sổ ngữ cảnh của mô hình và dễ khiến AI ghép nhầm điều khoản của nghiệp vụ khác vào câu trả lời. Theo nguyên tắc tối giản đúng trọng tâm, nhân viên chỉ cần cung cấp đủ ba lớp dữ liệu liên quan trực tiếp: Lớp 1 (Dữ liệu ca việc) gồm kênh TikTok Shop, mã đơn ẩn danh và số ngày từ khi thanh toán; Lớp 2 (Quy tắc nghiệp vụ) trích đúng điều khoản Nếu - Thì về hạn xuất hóa đơn điện tử trong 7 ngày và 5 trường thông tin thuế cần thu thập; Lớp 3 (Chuẩn thương hiệu) quy định ngôi xưng và giới hạn độ dài tin nhắn chat.

### Câu 3: Đóng gói mẫu câu lệnh tham số hóa và kiểm thử tình huống biên
**Câu hỏi:** Đội ngũ CSKH Coolmate vừa thiết kế xong một mẫu câu lệnh tham số hóa có chứa các biến giữ chỗ như `[KÊNH_LIÊN_HỆ]` và `[SỐ_NGÀY_MUA]`, nhưng sau khi chỉ chạy thử thành công trên một đơn hàng mua 28 ngày đã định ban hành ngay cho toàn phòng ban. Dựa vào quy trình đóng gói và vận hành mẫu câu lệnh trong bài đọc, bạn hãy chỉ ra bước kiểm tra còn thiếu trước khi đưa mẫu vào sử dụng đại trà.
**Câu trả lời:** Trước khi ban hành chính thức cho toàn bộ phận, đội ngũ bắt buộc phải thực hiện thêm bước kiểm thử đối xứng trên các tình huống biên ở hai phiên trò chuyện mới (+ New chat) độc lập: ngoài ca hợp lệ trong hạn (28 ngày nhỏ hơn hoặc bằng 60 ngày), cần thử nghiệm ngay ít nhất một ca quá hạn (như đơn 75 ngày lớn hơn 60 ngày) và ca sát mốc giới hạn để xác nhận quy tắc rẽ nhánh Nếu - Thì hoạt động chính xác mà không bị ảnh hưởng bởi ngữ cảnh ca trước. Bên cạnh đó, cần nhắc nhân sự dùng tổ hợp phím Ctrl + F kiểm tra ký tự ngoặc vuông nhằm tránh quên điền giá trị thực cho biến giữ chỗ.
""",

    # =========================================================================
    # SESSION 04 ESSAYS (Thế Giới Di Động)
    # =========================================================================
    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L01_Essay.md": """# Câu hỏi tự luận: Các kỹ thuật Prompting

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Khắc phục hạn chế của Zero-shot bằng Few-shot Prompting trong phân loại bảo hành
**Câu hỏi:** Tại bộ phận hậu mãi Thế Giới Di Động, khi nhân viên dùng câu lệnh không kèm ví dụ mẫu (Zero-shot) để phân loại 140 hồ sơ bảo hành đưa vào Google Sheets, kết quả trả về có độ chính xác chỉ đạt từ 62% đến 73% và tên nhãn viết mỗi dòng một kiểu khác nhau. Dựa vào kiến thức bài đọc, bạn hãy giải thích vì sao kỹ thuật Few-shot Prompting giúp giải quyết triệt để tình trạng này.
**Câu trả lời:** Khi dùng Zero-shot Prompting, mô hình chỉ dựa vào khả năng ngôn ngữ phổ quát sẵn có nên dễ tự diễn giải cách đặt tên nhãn phân loại và nhầm lẫn giữa lời khai của khách với số ngày mua thực tế. Ngược lại, kỹ thuật Few-shot Prompting tận dụng năng lực Học trong ngữ cảnh (In-Context Learning) của LLM bằng cách cung cấp từ 3 đến 5 cặp ví dụ mẫu Đầu vào - Đầu ra chuẩn mực trên một tập nhãn khép kín. Nhờ quan sát trực tiếp các cặp mẫu đồng bộ dấu phân cách cột, mô hình nắm bắt chính xác quy luật đối chiếu mốc thời hạn 30 ngày hay 365 ngày và khóa chặt định dạng mã phân luồng hàng loạt.

### Câu 2: Tránh bẫy thiên lệch nhãn mẫu khi thiết kế tổ hợp Role-based và Few-shot
**Câu hỏi:** Một chuyên viên tại Điện Máy Xanh soạn câu lệnh kết hợp vai trò thẩm định hậu mãi với 3 ví dụ mẫu Few-shot để phân luồng hồ sơ đổi trả, nhưng cả 3 ví dụ đưa vào đều là các đơn hàng mua dưới 20 ngày được duyệt `ĐỔI_MỚI_TẠI_SIÊU_THỊ`. Khi chạy thực tế, AI đã duyệt đổi mới nhầm cho cả laptop mua 380 ngày. Dựa vào bài đọc, bạn hãy giải thích lỗi kỹ thuật trên và cách chọn lại bộ ví dụ chuẩn.
**Câu trả lời:** Bộ câu lệnh này mắc lỗi thiên lệch nhãn trong ví dụ mẫu (Label Bias): khi tất cả các ví dụ minh họa chỉ toàn một nhánh kết quả đồng ý đổi mới, mô hình bị lệch xác suất suy luận và có xu hướng gán cùng nhãn đó cho cả những đơn hàng đã quá hạn bảo hành tiêu chuẩn. Để khắc phục, chuyên viên cần tuyển chọn lại từ 3 đến 5 ví dụ đại diện cân bằng cho đầy đủ các nhánh nghiệp vụ thực tế, bao gồm ít nhất 1 ca đủ điều kiện đổi mới (nhỏ hơn hoặc bằng 30 ngày), 1 ca hết hạn bảo hành chuyển sửa chữa dịch vụ (trên 365 ngày) và 1 ca sát ranh giới hoặc chậm cam kết lắp đặt.

### Câu 3: Lựa chọn kỹ thuật Prompting tối ưu theo tính chất công việc tại siêu thị
**Câu hỏi:** Trong cùng buổi sáng làm việc tại văn phòng Thế Giới Di Động, chuyên viên vận hành có hai đầu việc: (1) dịch nhanh một đoạn thư chào hỏi ngắn của đối tác nước ngoài sang tiếng Việt để đọc nội bộ, và (2) phân loại chính xác 80 hồ sơ bảo hành đa ngành hàng có nhiều ca sát ngày thứ 29–30. Vận dụng ma trận lựa chọn kỹ thuật Prompting trong bài đọc, bạn hãy tư vấn kỹ thuật phù hợp cho từng đầu việc.
**Câu trả lời:** Đối với đầu việc thứ nhất là dịch nhanh đoạn thư ngắn dùng một lần nội bộ và không đòi hỏi khuôn mẫu nhãn cố định, chuyên viên nên chọn kỹ thuật Zero-shot Prompting để tiết kiệm tối đa thời gian soạn câu lệnh (chỉ mất 1–2 phút). Ngược lại, đối với đầu việc thứ hai đòi hỏi xử lý hàng loạt 80 hồ sơ đưa vào bảng tính kèm nhiều điều kiện biên phức tạp giữa các ngành hàng điện thoại, gia dụng và máy lạnh, chuyên viên cần đầu tư áp dụng tổ hợp Role-based kết hợp Few-shot Prompting nhằm đảm bảo đồng thời tư duy thẩm định chính sách chuẩn xác và độ đồng nhất định dạng đầu ra cao nhất.
""",

    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L02_Essay.md": """# Câu hỏi tự luận: Phân rã bài toán và thiết kế chuỗi Prompt

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Phân rã câu lệnh gộp chung quá dài khi giải quyết khiếu nại gia dụng tại Điện Máy Xanh
**Câu hỏi:** Để xử lý hồ sơ khách hàng mua nồi chiên không dầu tại Điện Máy Xanh ở ngày thứ 29 báo vô tình làm rơi nứt tay cầm và xin đổi nồi mới, một nhân viên đưa cả 4 yêu cầu gồm lọc thông số tin nhắn, tra quy chế đổi mới, xét điều khoản rơi vỡ và viết thư trả lời kèm phiếu nội bộ vào chung một câu lệnh dài 1.200 từ, khiến AI bỏ sót điều khoản loại trừ rơi vỡ. Bạn hãy vận dụng tư duy phân rã bài toán (Task Decomposition) để thiết kế lại hướng xử lý.
**Câu trả lời:** Thay vì dùng một câu lệnh gộp chung quá dài dễ khiến mô hình bỏ sót điều kiện ở đoạn giữa, nhân viên cần áp dụng tư duy phân rã bài toán theo nguyên tắc Đơn nhiệm và MECE để tách thành 3 nhiệm vụ con tuần tự: Nhiệm vụ 1 chỉ tập trung đọc tin nhắn tự do để trích xuất bảng 5 thông số sạch (ngành hàng, 29 ngày mua, lỗi ngoại lực rơi nứt, không có gói bảo hiểm rơi vỡ); Nhiệm vụ 2 chuyên đối chiếu bảng thông số đó với quy chế bảo hành kép để chốt phương án từ chối đổi miễn phí và hỗ trợ đặt linh kiện tính phí; Nhiệm vụ 3 chuyển phương án đã duyệt thành tin nhắn gửi khách và phiếu điều phối quầy bảo hành.

### Câu 2: Vai trò của chốt kiểm duyệt trung gian trong chuỗi câu lệnh nối tiếp (Prompt Chaining)
**Câu hỏi:** Khi vận hành chuỗi 3 bước Prompt Chaining để giải quyết hồ sơ máy lạnh tại Điện Máy Xanh, một nhân viên sao chép thẳng bảng kết quả của Prompt 1 sang Prompt 2 và Prompt 3 mà không đọc kiểm tra lại, dẫn đến việc số ngày mua bị trích xuất nhầm từ 380 ngày thành 38 ngày và kéo sai toàn bộ thư phản hồi cuối cùng. Dựa vào bài đọc, bạn hãy gọi tên rủi ro này và nêu cơ chế khắc phục đúng quy chuẩn.
**Câu trả lời:** Tình huống trên là biểu hiện điển hình của rủi ro sai số lan truyền (Cascading Error) trong vận hành chuỗi câu lệnh nối tiếp: khi dữ kiện đầu ra của mắt xích đầu tiên bị lệch mà không được chặn lại, các mắt xích phía sau dù viết quy tắc chính xác đến đâu vẫn sẽ suy luận ra kết luận sai dây chuyền. Để khắc phục, quy trình Prompt Chaining chuẩn bắt buộc thiết lập chốt kiểm duyệt trung gian (Stage-Gate Check), định dạng đầu ra của Prompt 1 và Prompt 2 thành bảng thông số ngắn gọn để nhân sự chỉ mất 10 đến 15 giây kiểm dò số ngày mua và điều khoản căn cứ bằng mắt thường trước khi chuyển tiếp sang bước kế tiếp.

### Câu 3: Lợi thế tinh chỉnh cục bộ của kiến trúc chuỗi câu lệnh nối tiếp
**Câu hỏi:** Sau khi chạy thử quy trình 3 bước Prompt Chaining xử lý yêu cầu đổi phụ kiện tai nghe tại Thế Giới Di Động, trưởng ca hậu mãi nhận xét kết quả phân tích chính sách ở Bước 1 và Bước 2 đã chính xác 100%, nhưng lời văn tin nhắn gửi khách ở Bước 3 còn hơi dài và thiếu lời mời ra siêu thị gần nhất. Dựa trên quy trình vận hành chuỗi Prompt trong bài đọc, bạn hãy giải thích lợi thế của kiến trúc này khi thực hiện chỉnh sửa.
**Câu trả lời:** Lợi thế vượt trội của kiến trúc Prompt Chaining nằm ở tính mô-đun độc lập giữa các mắt xích giúp nhân sự tinh chỉnh cục bộ đúng bước cần cải thiện mà không gây tác dụng phụ lên các bước khác. Trong trường hợp này, do bảng trích xuất thông số ở Prompt 1 và quyết định nghiệp vụ ở Prompt 2 đã đạt độ chính xác tuyệt đối, chuyên viên hoàn toàn giữ nguyên hai câu lệnh đầu và chỉ cần cập nhật giới hạn số từ cùng lời kêu gọi hành động ra siêu thị ngay tại Prompt 3. Cách làm này vừa rút ngắn thời gian tối ưu hóa vừa bảo toàn sự ổn định của logic thẩm định chính sách.
""",

    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L03_Essay.md": """# Câu hỏi tự luận: Đánh giá và tối ưu Prompt

## Câu hỏi tình huống ôn tập bài đọc

### Câu 1: Chấm điểm phản hồi AI toàn diện theo bốn trụ cột đánh giá chất lượng
**Câu hỏi:** Khi kiểm tra bản nháp phản hồi do AI soạn cho khách hàng bảo hành laptop tại Thế Giới Di Động, một nhân viên khen bản nháp đạt điểm tối đa chỉ vì câu văn viết rất lịch sự và chia sẵn 3 mục đẹp mắt, dù bên trong AI ghi nhầm hạn bảo hành tiêu chuẩn và vượt quá giới hạn 120 từ đã đặt ra. Dựa trên bốn trụ cột đánh giá chất lượng đầu ra trong bài đọc, bạn hãy nhận xét cách chấm điểm của nhân viên này.
**Câu trả lời:** Cách đánh giá trên mang tính cảm tính phiến diện vì mới chỉ nhìn vào một trụ cột duy nhất là Định dạng và giọng văn (Format & Tone) mà bỏ qua các tiêu chí cốt lõi còn lại. Theo khung đánh giá bốn trụ cột chuẩn mực, một phản hồi chỉ đạt nghiệm thu khi thỏa mãn đồng thời: Độ chính xác sự thật (Accuracy - khớp 100% hạn bảo hành gốc, không có ảo giác), Tính tuân thủ ràng buộc (Compliance - không vượt giới hạn 120 từ đã khóa), Tính đầy đủ trọng tâm (Completeness) và Định dạng giọng văn. Việc ghi sai thời hạn bảo hành vi phạm trực tiếp trụ cột tiên quyết là Độ chính xác sự thật nên bản nháp này bắt buộc phải đánh giá chưa đạt và chỉnh sửa lại.

### Câu 2: Gia cố rào chắn chống ảo giác khi tài liệu không quy định mức phí cụ thể
**Câu hỏi:** Trong đợt kiểm toán 140 hồ sơ tại Thế Giới Di Động, ở ca khách hỏi đổi phụ kiện tai nghe mua 29 ngày sang mẫu cao cấp hơn (`MWG_CS_045`), do bảng chính sách đính kèm không ghi tỷ lệ phần trăm bù phí cố định nên AI đã tự suy diễn mức khấu hao 10% không có thật. Vận dụng kỹ thuật tối ưu Prompt trong bài đọc, bạn hãy thiết kế giải pháp khắc phục lỗi ảo giác này.
**Câu trả lời:** Để triệt tiêu hiện tượng AI tự suy diễn con số phần trăm khi tài liệu tham chiếu không quy định cụ thể, người thiết kế cần bổ sung đồng thời Rào chắn neo dữ liệu (Grounding Guardrail) và nguyên tắc Trích dẫn trước, kết luận sau (Cite-then-Conclude) vào khối Ràng buộc của câu lệnh. Cụ thể, câu lệnh phải buộc AI chỉ sử dụng số liệu có trong bảng chính sách đính kèm và cho phép lối thoát an toàn: nếu mức phí thu đổi hoặc giá linh kiện không được ghi rõ bằng con số trong văn bản, AI bắt buộc hướng dẫn khách mang sản phẩm ra siêu thị Thế Giới Di Động gần nhất để định giá trực tiếp, nghiêm cấm tự ước lượng phần trăm.

### Câu 3: Thực hiện kiểm thử hồi quy trước khi ban hành phiên bản câu lệnh mới
**Câu hỏi:** Sau khi sửa lại câu lệnh từ bản `Prompt v1` lên `Prompt v2` để khắc phục lỗi tự suy diễn phí thu đổi phụ kiện, chuyên viên kiểm soát chất lượng tại Thế Giới Di Động chỉ chạy thử lại duy nhất 1 ca phụ kiện vừa bị lỗi, thấy kết quả đúng liền định ban hành ngay cho toàn hệ thống. Dựa vào quy trình cải tiến liên tục câu lệnh trong bài đọc, bạn hãy giải thích vì sao cần thực hiện bước kiểm thử hồi quy trên tập mẫu rộng hơn.
**Câu trả lời:** Việc chỉ thử lại duy nhất một ca vừa sửa tiềm ẩn nguy cơ bỏ sót tác dụng phụ của câu lệnh mới lên các nhóm hồ sơ khác — chẳng hạn điều kiện cấm suy diễn viết quá cứng có thể khiến AI từ chối trả lời luôn cả những ca đổi mới lỗi nhà sản xuất trong 30 ngày vốn có sẵn quy định rõ ràng. Theo quy trình tối ưu hóa chuẩn mực, chuyên viên bắt buộc thực hiện Kiểm thử hồi quy (Regression Check) bằng cách chạy lại `Prompt v2` trên toàn bộ tập 5 đến 10 ca kiểm thử đại diện (bao gồm cả ca chuẩn hợp lệ, ca quá hạn và ca biên từng lỗi) trên bảng đối soát Google Sheets để xác nhận tổng cờ ảo giác bằng 0 và điểm trung bình toàn tập thực sự tăng lên.
""",
}
