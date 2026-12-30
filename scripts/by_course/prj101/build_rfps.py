# -*- coding: utf-8 -*-
"""
build_rfps.py
================================================================================
Xuất bản trọn bộ 08 Hồ sơ Mời Tư vấn (01_Ho_so_moi_tu_van_RFP.docx) chuẩn OOXML
(khổ dọc Portrait, Arial, Title #1F3A68 kẻ viền #4F81BD, bảng #D9E2F3/#8EA0BF,
Consolas #8B1A1A, Footer đánh số trang tự động) cho 8 Bộ đề theo ngành PRJ101.
Đảm bảo 100% kiến thức nằm trọn trong 8 môn Học kỳ I K26 (MAN101, MKT101, SEL101,
DA101, AI101, SSK101, SSK102, SSK103) — không rò rỉ kiến thức Kỳ II–IV.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_SCRIPTS = str(REPO_ROOT / ".agents/skills/capstone_project_builder/scripts")
for p in (SCRIPT_DIR, SKILL_SCRIPTS):
    if p not in sys.path:
        sys.path.insert(0, p)

from docx_prj_theme import add_callout, add_rich_runs, add_styled_table, create_prj_document
from prj101_master_spec import (
    CASES,
    CASES_ROOT_DIR,
    COURSE_CODE,
    COURSE_NAME,
    COURSE_SUBTITLE,
    DELIVERABLES_SP,
    MANIFEST_JSON,
    TEAM_ROLES,
    TEN_SESSIONS_PLAN,
)


def add_p(doc, text: str, italic: bool = False):
    p = doc.add_paragraph()
    add_rich_runs(p, text)
    if italic:
        for r in p.runs:
            r.italic = True
    return p


def build_single_rfp(case_spec: dict, case_stats: dict) -> str:
    doc = create_prj_document(
        landscape=False,
        footer_label=f"{COURSE_CODE} · {case_spec['brand_short']}",
    )

    # Banner Title & Disclaimer
    doc.add_paragraph(case_spec["brand_upper"], style="Title")
    doc.add_paragraph("HỒ SƠ MỜI TƯ VẤN (RFP)", style="Heading 2")
    add_p(doc, f"**{COURSE_NAME} — {COURSE_SUBTITLE}**")
    add_p(
        doc,
        "Tình huống học tập giả định. Tên doanh nghiệp là thật; phạm vi dự án, nhân vật phát biểu và toàn bộ dữ liệu CSV đi kèm là giả định do giảng viên xây dựng phục vụ mục đích học tập, không phản ánh số liệu, quy trình nội bộ hay vấn đề thực tế của doanh nghiệp.",
        italic=True,
    )

    # Bảng thông tin hồ sơ
    add_styled_table(
        doc,
        ["Thông tin hồ sơ", "Nội dung chi tiết"],
        [
            ["Số hiệu hồ sơ", f"`{case_spec['rfp_no']}`"],
            ["Đơn vị phát hành", case_spec["issuer_unit"]],
            ["Lĩnh vực / Ngành", case_spec["industry"]],
            ["Người liên hệ đại diện", case_spec["contact_person"]],
            ["Ngày phát hành", "05/01/2026"],
            ["Thời gian thực hiện", "10 phiên làm việc (tương ứng 10 buổi học dự án) kể từ ngày khởi động"],
            ["Ngân sách triển khai GĐ 1", case_spec["budget_cap"]],
            ["Mức độ bảo mật", "Lưu hành trong phạm vi học tập – Không phát tán dữ liệu giả định ra bên ngoài nếu thiếu nhãn mô phỏng"],
        ],
        col_weights=[32, 68],
    )

    # 1. Thư mời
    doc.add_paragraph("1. Thư mời tham gia tư vấn", style="Heading 2")
    add_p(doc, "Kính gửi **Đội tư vấn**,")
    add_p(
        doc,
        f"{case_spec['issuer_unit']} trân trọng mời Quý đội tham gia dự án tư vấn **{COURSE_SUBTITLE}** cho phạm vi thí điểm được mô tả trong hồ sơ này. "
        f"Sau hai năm đẩy mạnh các kênh tiếp thị số và bán hàng đa kênh (`2024–2025`), chúng tôi đã thu thập được nguồn dữ liệu đáng kể từ chiến dịch quảng cáo, phễu tư vấn khách hàng, giao dịch đơn hàng và phản hồi sau bán, nhưng các bảng dữ liệu đang nằm rời rạc và chưa được phân tích một cách hệ thống.",
    )
    add_p(
        doc,
        "Gần đây, dù doanh số bề mặt ở một số kênh vẫn tăng, hiệu quả chuyển đổi thực chất và biên lợi nhuận ròng sau chi phí quảng cáo, khuyến mại, đổi trả lại suy giảm mà các bộ phận nội bộ đang có nhiều nhận định trái chiều. "
        "Chúng tôi cần một đội tư vấn độc lập giúp Ban Giám đốc chẩn đoán đúng nguyên nhân gốc rễ bằng dữ liệu, thiết kế giải pháp phối hợp Tiếp thị số – Kỹ năng Bán hàng – CSKH khả thi, xây dựng hệ thống Dashboard theo dõi trực quan trên bảng tính và bàn giao một bản mẫu **Trợ lý AI Chatbot Tư vấn Bán hàng trên Gemini Gems** chạy được thực tế trước khi phê duyệt ngân sách giai đoạn tiếp theo.",
    )
    add_p(doc, f"Trân trọng,\n**{case_spec['contact_person']}**")

    # 2. Giới thiệu công ty & phạm vi thí điểm
    doc.add_paragraph("2. Giới thiệu đơn vị và phạm vi dự án", style="Heading 2")
    add_styled_table(
        doc,
        ["Hạng mục", "Thông tin phạm vi thí điểm"],
        [
            ["Ngành hoạt động", case_spec["industry"]],
            ["Phạm vi dự án (giả định)", case_spec["pilot_scope"]],
            ["Quy mô phạm vi thí điểm", case_spec["pilot_scale"]],
            ["Công cụ quản trị hiện có", "Xuất dữ liệu rời rạc dạng tệp CSV/Excel từ các kênh bán, bảng theo dõi chiến dịch quảng cáo và nhật ký tư vấn bán hàng; chưa có Dashboard tổng hợp liên bảng và chưa có trợ lý AI chuẩn hóa quy chế."],
            ["Đối thủ cạnh tranh theo dõi", case_spec["real_competitors"]],
            ["Thông tin thị trường chung", "Lịch sử thương hiệu, xu hướng ngành và mặt bằng chỉ số thị trường thật: đội tư vấn chủ động nghiên cứu từ các nguồn công khai uy tín và trích dẫn rõ ràng."],
        ],
        col_weights=[30, 70],
    )
    doc.add_paragraph("Bối cảnh hiện tại", style="Heading 3")
    add_p(doc, case_spec["context_narrative"])
    doc.add_paragraph("Các quy trình kinh doanh số cốt lõi trong phạm vi", style="Heading 3")
    for proc in case_spec["core_processes"]:
        add_p(doc, f"• {proc}")
    doc.add_paragraph("Thị trường và đối thủ cạnh tranh", style="Heading 3")
    add_p(
        doc,
        f"Trong lĩnh vực **{case_spec['industry']}**, áp lực cạnh tranh thu hút và giữ chân khách hàng trên môi trường số ngày càng lớn trước các đối thủ như **{case_spec['real_competitors']}**. "
        f"Ban Dự án hiện chưa có bản đối chiếu bài bản về định vị thông điệp, hệ sinh thái kênh (`POEM`), phễu trải nghiệm khách hàng và các chỉ số chuẩn ngành (*Benchmark*). Chúng tôi đề nghị đội tư vấn thực hiện nghiên cứu này từ dữ liệu công khai.",
    )

    # 3. Vấn đề đang gặp
    doc.add_paragraph("3. Những vấn đề nội bộ đang trăn trở", style="Heading 2")
    add_p(
        doc,
        "Trong cuộc họp giao ban quý gần nhất, các quản lý bộ phận đã nêu ra những nhận định dưới đây. Ban Giám đốc lưu ý rằng đây mới là **góc nhìn chủ quan của từng bộ phận** (có ý đúng một phần, có ý mới chỉ là triệu chứng bề mặt hoặc ngộ nhận cảm tính) và yêu cầu đội tư vấn kiểm chứng khách quan bằng dữ liệu:",
    )
    for speaker, quote in case_spec["leader_quotes"]:
        add_callout(doc, f"**{speaker}:** *\"{quote}\"*")

    doc.add_paragraph("6 câu hỏi trọng tâm Ban Giám đốc cần đội tư vấn giải đáp", style="Heading 3")
    for eq in case_spec["exec_questions"]:
        add_p(doc, f"**{eq.split('.')[0]}.** {'.'.join(eq.split('.')[1:]).strip()}")

    # 4. Mục tiêu dự án
    doc.add_paragraph("4. Mục tiêu dự án sau 10 phiên làm việc", style="Heading 2")
    goals = [
        "1. **Làm rõ bức tranh hiện trạng (AS-IS):** Minh họa rõ Bản đồ hành trình khách hàng số (`5A`), Lưu đồ quy trình Tiếp thị – Bán hàng – Hậu mãi hiện tại (`Flowchart`) và danh sách điểm nghẽn có gắn bảng dữ liệu kiểm chứng.",
        "2. **Định vị thị trường & Hệ thống mục tiêu KPI:** Phân tích `3–5` đối thủ thật kèm `Benchmark >= 5` chỉ số ngành (dẫn nguồn minh bạch), phân tích `SWOT`, `Customer Persona` & `Value Proposition Canvas`, thiết lập mục tiêu `SMART` và Cây KPI Bán hàng số.",
        "3. **Chuẩn hóa bộ dữ liệu sạch đáng tin cậy:** Kiểm toán 6 chiều chất lượng dữ liệu, xử lý `>= 8–10` loại lỗi trên bảng tính (`Excel / Google Sheets / Lark Sheet`) không ghi đè dữ liệu gốc, kèm `Data Cleaning Log` và `Prompt Log` minh bạch.",
        "4. **Chẩn đoán đúng nguyên nhân gốc rễ bằng dữ liệu:** Chứng minh tối thiểu `>= 3` nguyên nhân gốc rễ (`5 Whys`) từ phân tích liên bảng và phản hồi khách hàng, định lượng rõ mức thất thoát hoặc cơ hội tăng trưởng bằng tiền (VNĐ).",
        "5. **Xây dựng công cụ theo dõi trực quan:** Thiết kế hệ thống bảng tổng hợp `Pivot Table` và **Dashboard Quản trị Bán hàng – Marketing 3 trang** có bộ lọc tương tác, dễ sử dụng cho quản lý.",
        "6. **Tái thiết kế giải pháp Tiếp thị & Bán hàng số (TO-BE):** Đề xuất chiến lược `Channel Mix / Content / Landing Page`, quy trình bán hàng cải tiến kèm **Bộ kịch bản khai thác nhu cầu `SPIN` & Xử lý từ chối**, và mô phỏng luồng vận hành qua 3 lưu đồ chuẩn.",
        "7. **Bàn giao Trợ lý AI Bán hàng chạy thật trên `Gemini Gems`:** Xây dựng một trợ lý `Gemini Gems` giải quyết trực tiếp điểm nghẽn tư vấn/bán hàng đã chứng minh, có `System Instructions` 4 khối, `Knowledge Base` sạch và vượt qua `>= 15` kịch bản kiểm thử an toàn.",
        "8. **Kế hoạch Hành động Tăng trưởng 90 Ngày & Dự toán ROI:** Lập kế hoạch thực thi cụ thể theo khung quản trị `P-O-L-C` nằm trong trần ngân sách Giai đoạn 1 với bài toán Chi phí – Lợi ích 3 kịch bản thuyết phục.",
    ]
    for g in goals:
        add_p(doc, g)

    # 5. Dữ liệu công ty cung cấp (số dòng khớp tuyệt đối 100% với CSV!)
    doc.add_paragraph("5. Bộ dữ liệu doanh nghiệp cung cấp", style="Heading 2")
    tot_fmt = f"{case_stats['total_rows']:,}".replace(",", ".")
    add_p(
        doc,
        f"Đơn vị bàn giao gói dữ liệu trích xuất trong thư mục `datasets/` gồm **08 bảng CSV quan hệ** với tổng cộng **`{tot_fmt}` dòng**, bao phủ giai đoạn 24 tháng (`01/2024 – 12/2025`), mã hóa `UTF-8 có BOM`. Chi tiết cấu trúc cột xem tại `datasets/data_dictionary.md` và sơ đồ liên kết khóa xem tại `datasets/ERD.md`.",
    )
    ds_rows = []
    for t in case_stats["tables"]:
        ds_rows.append([
            f"`{t['filename']}`",
            f"{t['rows']:,}".replace(",", "."),
            str(t["cols"]),
            t["description"],
        ])
    add_styled_table(
        doc,
        ["Tên tệp CSV", "Số dòng gốc", "Số cột", "Nội dung nghiệp vụ"],
        ds_rows,
        col_weights=[26, 13, 9, 52],
    )
    add_callout(
        doc,
        "**Lưu ý từ bộ phận Quản trị Dữ liệu:** Dữ liệu được xuất nguyên trạng từ các biểu mẫu bán hàng nên chắc chắn tồn tại lỗi (bản ghi trùng lặp, cùng một khách hàng có hai mã, định dạng ngày tháng `dd/mm/yyyy` lẫn `YYYY-MM-DD`, tên tỉnh/thành và kênh viết không đồng nhất, khoảng trắng thừa, thiếu giá vốn hoặc email, số âm/bất thường và mã khóa ngoại lẻ). Quy mô từng bảng đã được tối ưu dưới 25.000 dòng để đội tư vấn xử lý trọn vẹn trực tiếp trên **Microsoft Excel, Google Sheets hoặc Lark Sheet/Base** kết hợp **Google Gemini** hỗ trợ có kiểm chứng.",
    )

    # 6. Phạm vi công việc & Ràng buộc
    doc.add_paragraph("6. Phạm vi công việc và ràng buộc triển khai", style="Heading 2")
    add_styled_table(
        doc,
        ["Hạng mục", "Nội dung công việc yêu cầu"],
        [
            ["A. Khảo sát Phễu Tiếp thị & Bán hàng", "Phỏng vấn đại diện đơn vị; xác định các bên liên quan; lập Bản đồ hành trình khách hàng `5A`, vẽ Lưu đồ quy trình hiện tại (`AS-IS Flowchart`) và ánh xạ danh sách điểm nghẽn vào bảng dữ liệu."],
            ["B. Thị trường, Chiến lược & Kế hoạch 90 ngày", "Nghiên cứu thị trường & `3–5` đối thủ thật, lập bảng `Benchmark >= 5` chỉ số; phân tích `SWOT`, `Customer Persona` & `VPC`; xây Cây KPI `SMART`; lập Kế hoạch hành động 90 ngày (`P-O-L-C`) và tính ROI."],
            ["C. Kiểm toán & Làm sạch Dữ liệu", "Đánh giá 6 chiều chất lượng trên 8 bảng CSV; làm sạch trên bản sao trang tính; ghi `Data Cleaning Log` và `Prompt Log` minh bạch."],
            ["D. Phân tích Chẩn đoán Điểm rơi Doanh số", "Liên kết bảng bằng `XLOOKUP/VLOOKUP`, tổng hợp `Pivot Table` đa chiều, phân tích Phễu chuyển đổi, Pareto & phân loại bình luận khách hàng bằng AI để tìm nguyên nhân gốc rễ (`5 Whys`)."],
            ["E. Dashboard Quản trị Bán hàng – Marketing", "Thiết kế Dashboard trực quan 3 trang trên `Excel / Google Sheets / Lark Base` phục vụ Ban Giám đốc và Trưởng bộ phận Marketing – Bán hàng."],
            ["F. Thiết kế Giải pháp TO-BE & Kịch bản Bán hàng", "Tối ưu `Channel Mix / Content / Landing Page`; xây dựng Bộ kịch bản `SPIN` & Xử lý từ chối chuẩn mực; vẽ 3 Lưu đồ vận hành giải pháp và mô phỏng `>= 2` kịch bản."],
            ["G. Xây dựng Trợ lý AI trên `Gemini Gems`", "Biên soạn `System Instructions` 4 khối, chuẩn hóa `Knowledge Base` sạch và kiểm thử `>= 15` kịch bản 3 tầng trên `Gemini Gems`."],
            ["H. Báo cáo Tổng hợp & Bảo vệ Đề xuất", "Trình bày câu chuyện dữ liệu (`Data Storytelling`), Live Demo Dashboard & `Gemini Gems` và bảo vệ phương án đầu tư trước Hội đồng."],
        ],
        col_weights=[32, 68],
    )
    add_p(doc, f"**Ba ràng buộc thực tế từ doanh nghiệp:** (1) Tổng ngân sách Giai đoạn 1 không vượt quá **{case_spec['budget_cap']}**; (2) Không tuyển mới đội ngũ kỹ thuật lập trình phức tạp — giải pháp phải vận hành ngay trên hệ công cụ trang tính văn phòng, quy trình đội ngũ sale hiện có và nền tảng No-Code **`Gemini Gems`**; (3) Phải chỉ rõ các hạng mục tạo chuyển biến nhanh (*Quick Wins*) ngay trong 30–90 ngày đầu.")

    # 7. Hạng mục bàn giao SP1 - SP9
    doc.add_paragraph("7. Hệ thống hạng mục bàn giao (SP1 – SP9)", style="Heading 2")
    sp_rows = [[code, name, due, owner, detail] for code, name, _, due, owner, detail in DELIVERABLES_SP]
    add_styled_table(
        doc,
        ["Mã", "Tên hạng mục bàn giao", "Mốc nộp", "Vai trò chủ trì", "Yêu cầu cốt lõi tối thiểu"],
        sp_rows,
        col_weights=[7, 23, 18, 16, 36],
    )
    add_p(doc, "**Ba hướng Trợ lý AI trên `Gemini Gems` đơn vị đang đặc biệt quan tâm cho `SP7`** *(đội tư vấn chọn 01 hướng gắn chặt nhất với số liệu chẩn đoán ở `SP4` hoặc đề xuất hướng tốt hơn có lập luận)*:")
    for gs in case_spec["gem_suggestions"]:
        add_p(doc, f"• {gs}")

    # 8. Yêu cầu đội tư vấn 5 vai trò
    doc.add_paragraph("8. Yêu cầu về tổ chức đội tư vấn", style="Heading 2")
    add_p(doc, "Đội tư vấn tiêu chuẩn gồm **05 thành viên** phân công rõ vai trò chủ trì như sau (mỗi thành viên bắt buộc trực tiếp thực hiện ít nhất `01 Insight` trong `SP4` và trực tiếp trình bày + trả lời chất vấn tại phiên bảo vệ):")
    role_rows = [[f"{r['id']}. {r['title']}", r["lead_sp"], r["duties"]] for r in TEAM_ROLES]
    add_styled_table(
        doc,
        ["Vai trò chuyên môn trong đội", "Sản phẩm chủ trì", "Trách nhiệm trọng tâm"],
        role_rows,
        col_weights=[28, 18, 54],
    )

    # 9. Quy định bảo mật dữ liệu & sử dụng AI (Luật 91/2025/QH15)
    doc.add_paragraph("9. Quy định bảo mật dữ liệu cá nhân và sử dụng AI có trách nhiệm", style="Heading 2")
    ai_rules = [
        "1. **Con người làm chủ phương pháp (`Human-in-the-Loop`):** Khuyến khích sử dụng Google Gemini và các công cụ AI để hỗ trợ gợi ý công thức, phân nhóm bình luận văn bản và rà soát kịch bản, nhưng mọi thành viên phải giải thích được bản chất công thức và chịu trách nhiệm 100% về kết quả.",
        "2. **Minh bạch Nhật ký Câu lệnh (`Prompt Log`):** Ghi chép rõ câu lệnh chính (áp dụng khung `RCTCO`, `Few-shot`, `Chain-of-Thought`, `Prompt Chaining`), cách kiểm chứng kết quả trên bảng tính và ít nhất `01` tình huống AI sinh lỗi sai được đội phát hiện, hiệu chỉnh.",
        "3. **Khả năng tái lập số liệu tuyệt đối:** Toàn bộ con số doanh thu, chi phí, tỷ lệ chuyển đổi trong báo cáo phải tính toán và kiểm chứng được từ tệp bảng tính sạch; nghiêm cấm sử dụng số liệu do AI tự suy diễn.",
        "4. **Tuân thủ Luật Bảo vệ dữ liệu cá nhân số `91/2025/QH15`:** Tuyệt đối không tải nguyên bản các cột thông tin định danh cá nhân (`full_name`, `phone`, `email`) của khách hàng lên công cụ AI công cộng; bắt buộc xóa cột định danh hoặc giả danh hóa (`CUS_XX_00001`) trên bản sao trước khi phân tích văn bản và không trình chiếu PII thô lên Slide/Dashboard.",
        "5. **Cổng nghiệm thu Không khoan nhượng (`Zero-Tolerance`) cho Chatbot `SP7`:** Trợ lý `Gemini Gems` phải có rào chắn rõ ràng ở Khối 4 của `Instructions`, đạt `100%` trên nhóm kịch bản kiểm thử đối kháng (không tự cam kết giảm giá/bồi thường ngoài quy chế, chống `Prompt Injection` và bảo vệ `PII`).",
    ]
    for r_line in ai_rules:
        add_p(doc, r_line)

    # 10. Lịch trình 10 phiên
    doc.add_paragraph("10. Lịch trình 10 phiên làm việc và các mốc kiểm soát", style="Heading 2")
    sched_rows = [[f"Phiên {no:02d}", title.title(), courses, out] for no, title, courses, out in TEN_SESSIONS_PLAN]
    add_styled_table(
        doc,
        ["Phiên", "Chủ đề phiên làm việc", "Kiến thức tích hợp", "Kết quả bàn giao cuối phiên"],
        sched_rows,
        col_weights=[10, 32, 20, 38],
    )

    # 11 & 12
    doc.add_paragraph("11. Tiêu chí Ban Giám đốc đánh giá đề xuất tư vấn", style="Heading 2")
    eval_pillars = [
        "• **Thấu hiểu thị trường & khách hàng (`MKT101`, `MAN101`):** Đối chiếu đối thủ thật có nguồn tin cậy, xác định chân dung và hành trình khách hàng sát thực tế.",
        "• **Chẩn đoán đúng gốc rễ bằng dữ liệu sạch (`DA101`, `SSK103`):** Xử lý dữ liệu bài bản, bóc tách trúng nguyên nhân gốc rễ làm rơi doanh số/lợi nhuận và lượng hóa chính xác bằng tiền.",
        "• **Giải pháp Tiếp thị & Bán hàng thực chiến (`MKT101`, `SEL101`):** Thông điệp định vị sắc nét, quy trình bán hàng và kịch bản `SPIN` – Xử lý từ chối áp dụng được ngay cho đội ngũ.",
        "• **Sản phẩm số chạy thực tế & an toàn (`DA101`, `AI101`):** Dashboard bảng tính trực quan, dễ lọc và Trợ lý `Gemini Gems` phản hồi chính xác trên dữ liệu dự án, vượt qua kiểm thử đối kháng.",
        "• **Kế hoạch 90 ngày khả thi & Thuyết trình thuyết phục (`MAN101`, `SSK102`):** Ngân sách nằm trong trần Giai đoạn 1, ROI có cơ sở dữ liệu từ `SP4`, trình bày mạch lạc và cả 5 thành viên phối hợp trả lời chất vấn vững vàng.",
    ]
    for ep in eval_pillars:
        add_p(doc, ep)

    doc.add_paragraph("12. Danh mục tài liệu kèm theo hồ sơ mời tư vấn", style="Heading 2")
    add_styled_table(
        doc,
        ["Tệp / Thư mục", "Nội dung bàn giao cho Đội tư vấn"],
        [
            ["`01_Ho_so_moi_tu_van_RFP.docx`", "Văn bản Hồ sơ Mời Tư vấn chính thức (tài liệu này)."],
            ["`datasets/`", f"08 tệp dữ liệu `.csv` (`{tot_fmt}` dòng) + `data_dictionary.md` + `ERD.md`."],
            ["`02_Hướng dẫn từng buổi/`", "10 tài liệu hướng dẫn thực thi chi tiết tương ứng từ `Buổi 01` đến `Buổi 10`."],
            ["`03_Mẫu báo cáo tiến độ/`", "10 biểu mẫu báo cáo tiến độ khổ ngang (`Phiên 01` – `Phiên 10`) điền sẵn khung cho đơn vị."],
        ],
        col_weights=[32, 68],
    )

    # PHỤ LỤC GHI CHÚ HỌC THUẬT DÀNH CHO SINH VIÊN (PRJ101 - K26)
    doc.add_paragraph(f"Phụ lục học thuật — Ghi chú dành cho sinh viên ({COURSE_CODE} · K26)", style="Heading 2")
    add_p(doc, "*Phần phụ lục này là hướng dẫn sư phạm của Học viện dành cho sinh viên, nằm ngoài văn bản giả định của doanh nghiệp.*", italic=True)
    add_p(
        doc,
        f"1. **Nguyên tắc phân tách phần Thật và phần Giả định:** **{case_spec['brand_short']}** là thương hiệu có thật tại Việt Nam. Sinh viên sử dụng các nguồn báo cáo ngành và kênh truyền thông công khai (gợi ý khởi điểm: *{case_spec['public_sources_hint']}*) để thực hiện phần nghiên cứu thị trường, đối thủ và chuẩn ngành ở `SP2`. Ngược lại, toàn bộ phạm vi thí điểm, phát biểu nhân vật và 08 bảng dữ liệu CSV là mô phỏng sư phạm có cài sẵn các vấn đề kinh doanh ẩn (được giảng viên công bố ở Buổi 10). Tuyệt đối không liên hệ doanh nghiệp thật dưới danh nghĩa dự án và luôn gắn nhãn *\"Tình huống học tập giả định\"* trên mọi tài liệu.",
    )
    add_p(
        doc,
        "2. **Cơ cấu đánh giá học phần (`70% Nhóm – 30% Cá nhân` kèm Hệ số đóng góp đồng đẳng `0,7 – 1,1`):** Điểm nhóm (`70%`) gồm `Checkpoint 1` (`5%`), `Checkpoint 2` (`5%`), bộ sản phẩm `SP1–SP7` (`45%`) và Bảo vệ `SP8` (`15%`), sau đó nhân với hệ số đóng góp cá nhân từ đánh giá đồng đẳng. Điểm cá nhân (`30%`) gồm Hoàn thành vai trò chủ trì (`10%`), Trả lời chất vấn Hội đồng (`7%`), Hồ sơ học tập & phản tư `SP9` (`8%`) và Điểm đồng đẳng (`5%`).",
    )
    doc.add_paragraph("3. Ma trận tích hợp 8 học phần Học kỳ I K26 vào chuỗi sản phẩm SP1 – SP9 (● Trọng tâm, ○ Vận dụng)", style="Heading 3")
    add_styled_table(
        doc,
        ["Hạng mục", "MAN101", "MKT101", "SEL101", "DA101", "AI101", "SSK103", "SSK102", "SSK101"],
        [
            ["SP1 Hiện trạng Phễu & Hành trình 5A", "○", "●", "●", "○", "", "●", "○", ""],
            ["SP2 Thị trường, KPI & Kế hoạch 90 ngày", "●", "●", "○", "○", "○", "●", "○", "○"],
            ["SP3 Kiểm toán & Làm sạch dữ liệu", "", "", "", "●", "●", "○", "●", ""],
            ["SP4 Chẩn đoán Nguyên nhân gốc rễ", "○", "○", "○", "●", "●", "●", "", ""],
            ["SP5 Pivot & Dashboard Bảng tính", "○", "○", "○", "●", "", "○", "●", ""],
            ["SP6 Giải pháp TO-BE, SPIN & 3 Lưu đồ", "○", "●", "●", "", "○", "●", "○", ""],
            ["SP7 Trợ lý Bán hàng Gemini Gems", "", "○", "●", "○", "●", "○", "", ""],
            ["SP8 Báo cáo & Bảo vệ Demo Day", "●", "○", "●", "○", "○", "●", "●", ""],
            ["SP9 Nhật ký tự học & Phản tư cá nhân", "○", "", "", "", "", "", "○", "●"],
        ],
        col_weights=[32, 8.5, 8.5, 8.5, 8.5, 8.5, 8.5, 8.5, 8.5],
    )

    out_path = os.path.join(CASES_ROOT_DIR, case_spec["folder"], "01_Ho_so_moi_tu_van_RFP.docx")
    doc.save(out_path)
    return out_path


def main():
    with open(MANIFEST_JSON, encoding="utf-8") as f:
        manifest = json.load(f)

    for c in CASES:
        out = build_single_rfp(c, manifest[c["case_num"]])
        print(f"[OK RFP] {c['folder']} -> {os.path.basename(out)} ({os.path.getsize(out):,} bytes)")


if __name__ == "__main__":
    main()
