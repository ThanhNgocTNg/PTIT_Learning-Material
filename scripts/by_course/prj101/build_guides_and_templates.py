# -*- coding: utf-8 -*-
"""
build_guides_and_templates.py
================================================================================
Xuất bản trọn bộ 160 tài liệu hướng dẫn & biểu mẫu tiến độ cho 8 Bộ đề PRJ101:
  - 80 tệp 02_Hướng dẫn từng buổi/Buoi_01..10_*.docx (Khổ dọc Portrait, 9970 dxa)
  - 80 tệp 03_Mẫu báo cáo tiến độ/Phien_01..10_*.docx (Khổ ngang Landscape, 13570 dxa,
    điền sẵn bảng dữ liệu, nhân vật phỏng vấn, đối thủ, gợi ý Gemini Gems & ngân sách
    riêng cho từng doanh nghiệp + 5 khối quản trị dự án & minh bạch AI cuối mỗi phiên).
Tuyệt đối tuân thủ phạm vi 8 môn Học kỳ I K26 (MAN101, MKT101, SEL101, DA101,
AI101, SSK101, SSK102, SSK103) — 0% rò rỉ kiến thức Kỳ II–IV.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import os
import sys
from docx.shared import Twips

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_SCRIPTS = str(REPO_ROOT / ".agents/skills/capstone_project_builder/scripts")
for p in (SCRIPT_DIR, SKILL_SCRIPTS):
    if p not in sys.path:
        sys.path.insert(0, p)

from docx_prj_theme import add_callout, add_rich_runs, add_styled_table, create_prj_document
from prj101_master_spec import CASES, CASES_ROOT_DIR, COURSE_CODE, COURSE_SUBTITLE, MANIFEST_JSON, TEAM_ROLES


SESSION_SLUGS = {
    1: ("Khoi_dong_Team_Charter", "BUỔI 1 – KHỞI ĐỘNG DỰ ÁN, NHẬN HỒ SƠ RFP & THIẾT LẬP TEAM CHARTER", "Khởi động dự án & Team Charter", "MAN101, SSK101, SSK102"),
    2: ("Khao_sat_Pheu_va_Hanh_trinh_ASIS", "BUỔI 2 – KHẢO SÁT HIỆN TRẠNG PHỄU BÁN HÀNG & HÀNH TRÌNH KHÁCH HÀNG (AS-IS)", "Khảo sát Phễu Bán hàng & Hành trình 5A (AS-IS)", "SEL101, MKT101, SSK103"),
    3: ("Thi_truong_Persona_va_Cay_KPI", "BUỔI 3 – PHÂN TÍCH THỊ TRƯỜNG, CHÂN DUNG KHÁCH HÀNG & CÂY KPI BÁN HÀNG SỐ", "Thị trường, Customer Persona & Cây KPI", "MAN101, MKT101, SSK103"),
    4: ("Chat_luong_du_lieu_Checkpoint1", "BUỔI 4 – KIỂM TOÁN CHẤT LƯỢNG & LÀM SẠCH DỮ LIỆU ĐA KÊNH · CHECKPOINT 1", "Kiểm toán & Làm sạch Dữ liệu · Checkpoint 1", "DA101, AI101, SSK102"),
    5: ("Chan_doan_Diem_roi_va_Insight_Log", "BUỔI 5 – PHÂN TÍCH CHẨN ĐOÁN ĐIỂM RƠI CHUYỂN ĐỔI & NGUYÊN NHÂN GỐC RỄ", "Chẩn đoán Điểm rơi Doanh số & Insight Log", "DA101, SSK103, MKT101, SEL101, AI101"),
    6: ("Bang_Pivot_va_Dashboard_Ban_hang", "BUỔI 6 – TỔ CHỨC BẢNG TÍNH LIÊN KẾT & THIẾT KẾ DASHBOARD BÁN HÀNG – MARKETING", "Bảng Tổng hợp Pivot & Dashboard Quản trị", "DA101, SSK102, MAN101"),
    7: ("Giai_phap_TOBE_SPIN_va_Gems_Checkpoint2", "BUỔI 7 – GIẢI PHÁP TĂNG TRƯỞNG BÁN HÀNG SỐ (TO-BE) & ĐẶC TẢ GEMINI GEMS · CHECKPOINT 2", "Giải pháp TO-BE, Kịch bản SPIN & Thiết kế Gemini Gems · Checkpoint 2", "MKT101, SEL101, AI101, SSK103"),
    8: ("Xay_dung_Kiem_thu_Gems_va_Ke_hoach_90_Ngay", "BUỔI 8 – XÂY DỰNG & KIỂM THỬ GEMINI GEMS, KẾ HOẠCH 90 NGÀY & DỰ TOÁN ROI", "Kiểm thử Gemini Gems, Kế hoạch 90 Ngày & ROI", "AI101, MAN101, MKT101, SEL101"),
    9: ("Bao_ve_De_xuat_Demo_Day", "BUỔI 9 – BẢO VỆ ĐỀ XUẤT TƯ VẤN TRƯỚC HỘI ĐỒNG NGHIỆM THU (DEMO DAY)", "Bảo vệ Đề xuất Tư vấn (Demo Day)", "SSK102, SEL101 & Toàn bộ 8 môn Kỳ I"),
    10: ("Tong_ket_Van_de_an_va_Phan_tu", "BUỔI 10 – TỔNG KẾT, CÔNG BỐ VẤN ĐỀ KINH DOANH ẨN, ĐÁNH GIÁ ĐỒNG ĐẲNG & PHẢN TƯ", "Tổng kết, Đối chiếu Vấn đề ẩn & Phản tư Cá nhân", "SSK101, MAN101"),
}


def add_p(doc, text: str, italic: bool = False):
    p = doc.add_paragraph()
    add_rich_runs(p, text)
    if italic:
        for r in p.runs:
            r.italic = True
    return p


def add_checkbox(doc, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Twips(340)
    add_rich_runs(p, f"[ ]  {text}")
    return p


# ==============================================================================
# PHẦN 1: SINH TÀI LIỆU HƯỚNG DẪN TỪNG BUỔI (PORTRAIT - 10 BUỔI/NGÀNH)
# ==============================================================================
def get_guide_spec(sno: int, c: dict, st: dict) -> dict:
    b = c["brand_short"]
    tot_rows = f"{st['total_rows']:,}".replace(",", ".")

    if sno == 1:
        return {
            "goals": [
                f"Thấu hiểu bài toán kinh doanh số và các ràng buộc trong Hồ sơ Mời Tư vấn (`01_Ho_so_moi_tu_van_RFP.docx`) của **{b}**.",
                "Thành lập đội tư vấn 05 thành viên, phân công đúng 5 vai trò chuyên môn Học kỳ I và ký kết Điều lệ nhóm (`Team Charter`).",
                f"Khám phá sơ bộ 08 bảng dữ liệu CSV (`{tot_rows}` dòng) trên **Excel / Google Sheets / Lark Sheet** và đặt 10 câu hỏi nghiệp vụ đầu tiên.",
                "Khởi tạo Nhật ký học tập chủ động hằng tuần theo phương pháp môn `SSK101`.",
            ],
            "reqs": [
                ["1", "Điều lệ nhóm (`Team Charter`)", "Ghi rõ mục tiêu nhóm, phân công 5 vai trò chính – phụ, kênh cộng tác trực tuyến (`SSK102`), quy tắc phản hồi và xử lý trễ hạn."],
                ["2", "Kế hoạch dự án 10 phiên (`P-O-L-C`)", "Lập lịch thực hiện đủ 9 sản phẩm `SP1–SP9` theo nguyên lý hoạch định `MAN101`, gắn rõ người chủ trì và hạn hoàn thành nội bộ."],
                ["3", "Khám phá sơ bộ 8 bảng CSV", "Mở toàn bộ 8 tệp trong `datasets/`, đối chiếu số dòng thực đếm với `data_dictionary.md`, ghi nhận ít nhất 5 dấu hiệu dữ liệu bất thường ban đầu."],
                ["4", "10 câu hỏi khám phá ban đầu", "Bám sát 6 câu hỏi của Ban Giám đốc trong RFP, phân tách rõ câu hỏi nào trả lời bằng phỏng vấn, câu hỏi nào kiểm chứng bằng bảng CSV."],
            ],
            "steps": [
                ("Bước 1 – Đọc hiểu RFP & Quán triệt ranh giới mô phỏng (Team Lead dẫn dắt, 35 phút)", f"Cả nhóm đọc kỹ Mục 1–6 của Hồ sơ RFP **{b}**. Ghi nhớ nguyên tắc: thông tin thương hiệu và đối thủ ngoài thị trường là thật, nhưng phạm vi thí điểm, nhân vật phát biểu và toàn bộ dữ liệu CSV là giả định phục vụ học tập."),
                ("Bước 2 – Phân vai chuyên môn & Ký Team Charter (Cả nhóm, 40 phút)", "Thống nhất 5 vị trí: `Team Lead (MAN101)`, `Marketing (MKT101)`, `Sales (SEL101)`, `Data (DA101)`, `AI Gems (AI101)`. Tạo thư mục lưu trữ đám mây dùng chung (`Google Drive / Lark Docs`) theo chuẩn `SSK102`."),
                ("Bước 3 – Mở kiểm tra nhanh 8 bảng CSV (Data dẫn dắt, 45 phút)", "Mở từng tệp CSV bằng Excel (chọn UTF-8) hoặc tải lên Google Sheets / Lark Sheet. Dùng hàm cơ bản `COUNTA` đếm số dòng, xem 20 dòng đầu tiên và đối chiếu sơ đồ khóa trong `datasets/ERD.md`."),
                ("Bước 4 – Thiết lập Nhật ký học tập chủ động (Từng cá nhân, 20 phút)", "Mỗi thành viên tạo trang Nhật ký tuần cá nhân (`SSK101`) theo 4 mục: *Kiến thức/công cụ đã áp dụng – Khó khăn gặp phải – Cách tự tìm hiểu – Kế hoạch tuần tới*."),
            ],
            "warning": "**Lưu ý sử dụng AI an toàn ngay từ Buổi 1 (`AI101`):** Tuyệt đối không tải tệp `customers.csv` còn nguyên họ tên, số điện thoại, email lên các công cụ AI công cộng khi chưa khử định danh theo Luật Bảo vệ dữ liệu cá nhân số `91/2025/QH15`.",
            "outputs": [
                ["Điều lệ nhóm & Phân công 5 vai trò", "Mẫu báo cáo Phiên 1 – Phần A", "Team Lead", "Cuối Buổi 1"],
                ["Kế hoạch quản trị dự án 10 phiên", "Mẫu báo cáo Phiên 1 – Phần B", "Team Lead", "Cuối Buổi 1"],
                ["Bảng kiểm đếm sơ bộ 8 tệp CSV", "Mẫu báo cáo Phiên 1 – Phần C", "Data", "Cuối Buổi 1"],
                ["Danh sách 10 câu hỏi ban đầu", "Mẫu báo cáo Phiên 1 – Phần D", "Sales & Marketing", "Cuối Buổi 1"],
            ],
            "checks": [
                "Cả 5 thành viên đã nhận rõ vai trò chủ trì sản phẩm và ký tên vào Team Charter.",
                "Đã mở kiểm đếm đủ 8 bảng CSV mà không làm lỗi phông chữ tiếng Việt hay ghi đè tệp gốc.",
                "10 câu hỏi ban đầu đã chỉ rõ bảng dữ liệu liên quan trong thư mục datasets/.",
                "Đã tạo không gian lưu trữ trực tuyến chung của nhóm và điền link vào báo cáo.",
            ],
        }

    if sno == 2:
        return {
            "goals": [
                f"Phỏng vấn khảo sát (Role-play) đại diện các bộ phận của **{b}** để bóc tách bức tranh vận hành thực tế đằng sau các phát biểu cảm tính trong RFP.",
                "Phác họa Bản đồ hành trình khách hàng số `5A` (`Aware – Appeal – Ask – Act – Advocate` — `MKT101`) và Lưu đồ quy trình Tiếp thị – Bán hàng – Hậu mãi hiện tại (`AS-IS Flowchart` — `SEL101` & `SSK103`).",
                "Phân biệt rõ **Triệu chứng bề mặt** với **Giả thuyết nguyên nhân** (`SSK103`) và ánh xạ từng điểm nghẽn (`Pain Point`) vào đúng bảng dữ liệu CSV kiểm chứng.",
            ],
            "reqs": [
                ["1", "Phân tích các bên liên quan", "Xác định `>= 6` bên liên quan (Ban Giám đốc, Marketing, Đội Sales/Tư vấn, Vận hành/Kho, CSKH, Khách hàng), nêu rõ mục tiêu và mối lo ngại."],
                ["2", "Bản đồ Hành trình Khách hàng `5A`", "Mô tả rõ điểm chạm số (`Touchpoints`), rào cản tâm lý và điểm rơi khách hàng qua 5 chặng `5A` (gắn tầng phễu `TOFU – MOFU – BOFU`)."],
                ["3", "Lưu đồ Quy trình Bán hàng `AS-IS`", "Vẽ 1–2 Lưu đồ quy trình (`Flowchart` chuẩn `SSK103`) thể hiện luồng từ lúc thu hút Lead/Khách -> Tư vấn & Xử lý từ chối -> Chốt đơn -> Đổi trả/Chăm sóc sau bán, đánh dấu rõ vị trí điểm nghẽn."],
                ["4", "Bảng Điểm nghẽn (`Pain Points`)", "Tối thiểu `>= 6` điểm nghẽn; mỗi điểm nghẽn chỉ rõ bộ phận chịu ảnh hưởng, bảng.cột CSV dùng để kiểm chứng và giả thuyết nguyên nhân ban đầu."],
            ],
            "steps": [
                ("Bước 1 – Chuẩn bị & Thực hiện Phỏng vấn Role-play (Sales & Marketing dẫn dắt, 50 phút)", "Chuẩn bị 6–8 câu hỏi mở khai thác quy trình (tránh hỏi câu đóng Có/Không). Giảng viên đóng vai đại diện doanh nghiệp cho nhóm phỏng vấn 10–12 phút; có thể dùng Google Gemini đóng vai nhân vật RFP để luyện hỏi trước."),
                ("Bước 2 – Vẽ Hành trình Khách hàng 5A & Lưu đồ AS-IS Flowchart (Marketing & Sales chủ trì, 60 phút)", "Dùng công cụ vẽ sơ đồ quen thuộc (Draw.io, Canva, PowerPoint, Lark Board hoặc Mermaid) vẽ rõ các bước quyết định hình thoi trong phễu tư vấn bán hàng `SEL101` (ví dụ: khách nhắn sau 20h chờ bao lâu, khi khách từ chối giá/size thì nhân viên đang xử lý thế nào)."),
                ("Bước 3 – Hồ sơ hóa nhanh 8 bảng dữ liệu (`Data Profiling` — Data chủ trì, 30 phút)", "Kiểm tra khoảng thời gian bắt đầu – kết thúc, tỷ lệ ô trống và các giá trị phân loại chính của `leads_and_consultations.csv`, `orders.csv`, `aftersales_reviews.csv`."),
            ],
            "warning": "**Cảnh báo tư duy phân tích (`SSK103`):** Đừng tin ngay 100% lời nhận định của các Trưởng bộ phận trong Mục 3 RFP! Một chiến dịch được khen là *'kéo rất nhiều khách giá rẻ'* vẫn có thể là nguyên nhân gây lỗ ròng nếu khách không mua lại — hãy ghi nhận đó là **giả thuyết cần kiểm chứng bằng dữ liệu**.",
            "outputs": [
                ["Bảng các bên liên quan & Biên bản phỏng vấn", "Mẫu báo cáo Phiên 2 – Phần A", "Sales", "Cuối Buổi 2"],
                ["Bản đồ Hành trình Khách hàng 5A", "Mẫu báo cáo Phiên 2 – Phần B", "Marketing", "Cuối Buổi 2"],
                ["Lưu đồ Quy trình Bán hàng AS-IS (`SP1 nháp`)", "Mẫu báo cáo Phiên 2 – Phần C + Ảnh sơ đồ", "Sales & Marketing", "Cuối Buổi 2"],
                ["Bảng Điểm nghẽn ánh xạ bảng CSV", "Mẫu báo cáo Phiên 2 – Phần D", "Cả nhóm", "Cuối Buổi 2"],
            ],
            "checks": [
                "Lưu đồ AS-IS sử dụng đúng ký hiệu Flowchart cơ bản (Bắt đầu/Kết thúc, Hành động, Hình thoi rẽ nhánh).",
                "Mỗi điểm nghẽn đều chỉ đích danh tên tệp CSV và tên cột sẽ dùng để kiểm tra ở Buổi 4–5.",
                "Đã tách bạch rõ đâu là triệu chứng (doanh thu/lợi nhuận giảm) và đâu là giả thuyết nguyên nhân.",
            ],
        }

    if sno == 3:
        return {
            "goals": [
                f"Nghiên cứu thị trường và `3–5` đối thủ cạnh tranh thực tế của **{b}** từ nguồn công khai để lập bảng đối chiếu chuẩn ngành (`Benchmark`).",
                "Vận dụng kiến thức `MAN101` và `MKT101` để lập ma trận `SWOT`, xác định Chân dung khách hàng (`Customer Persona`) và `Value Proposition Canvas` rút gọn (Điểm đau – Giải pháp).",
                "Xây dựng **Cây KPI Tiếp thị – Bán hàng Số** theo nguyên tắc `SMART` và chốt `5–8` giả thuyết kinh doanh có thể kiểm chứng cho giai đoạn phân tích dữ liệu.",
            ],
            "reqs": [
                ["1", "Thị trường, Đối thủ & Benchmark", f"Phân tích `3–5` đối thủ thật ({c['real_competitors']}); lập bảng `Benchmark >= 5` chỉ số ngành có ghi rõ năm và nguồn công khai uy tín."],
                ["2", "SWOT, Persona & VPC rút gọn", "01 bảng `SWOT` gắn bối cảnh số; `1–2` chân dung khách hàng mục tiêu (`Customer Persona`) kết nối với bảng `Điểm đau – Giải pháp` (4 nhóm điểm đau Tài chính, Thời gian, Quy trình, Hỗ trợ)."],
                ["3", "Cây KPI & Từ điển KPI `SMART`", "Cây KPI nối từ `Lợi nhuận gộp / Doanh thu ròng` xuống các chỉ số Marketing (`Traffic, Leads, CTR, CPL/CAC`) và Bán hàng (`Speed-to-Lead, Tỷ lệ chốt CR, AOV, Tỷ lệ đổi trả, Tỷ lệ mua lại`); định nghĩa công thức cho `8–12` KPI chính."],
                ["4", "Danh sách Giả thuyết kiểm chứng", "`5–8` câu giả thuyết dạng *'Nếu [nguyên nhân X] xảy ra ở [kênh/nhóm Y], thì [chỉ số Z trong bảng CSV] sẽ biểu hiện...'* để chia cho 5 thành viên phân tích ở Buổi 5."],
            ],
            "steps": [
                ("Bước 1 – Nghiên cứu đối thủ & Benchmark công khai (Marketing & Team Lead dẫn dắt, 45 phút)", f"Khai thác các nguồn gợi ý ({c['public_sources_hint']}). Nếu dùng AI hỗ trợ tìm kiếm thông tin thị trường, bắt buộc bấm nút kiểm chứng nguồn `G` và mở đọc trực tiếp trang gốc trước khi trích dẫn."),
                ("Bước 2 – Chốt Customer Persona, VPC & SWOT (Marketing & Sales phối hợp, 40 phút)", "Tổng hợp từ kết quả khảo sát Buổi 2 để khắc họa rõ khách hàng mục tiêu đang gặp trở ngại gì trước, trong và sau khi mua hàng."),
                ("Bước 3 – Thiết kế Cây KPI & Từ điển công thức (Team Lead & Data chủ trì, 45 phút)", "Đảm bảo mọi KPI trong Từ điển đều tính toán được từ 08 bảng CSV của dự án (ghi rõ tử số, mẫu số, bảng nguồn và ngưỡng cảnh báo)."),
                ("Bước 4 – Phản biện chéo Cây KPI giữa 2 nhóm (Cả lớp, 20 phút)", "Ghép cặp với một nhóm làm ngành khác để rà soát xem cây KPI có bị trùng lặp chỉ số hình thức (*Vanity Metrics*) mà bỏ quên chỉ số biên lợi nhuận hay giữ chân khách hàng hay không."),
            ],
            "warning": "**Chống ảo giác trích dẫn học thuật & thị trường (`AI101`):** Mọi con số thị trường do AI tóm tắt nhưng không mở được báo cáo gốc xác thực đều phải loại bỏ khỏi `SP2`. Đưa nguồn trích dẫn do AI tự suy diễn vào báo cáo sẽ bị trừ 30% điểm sản phẩm.",
            "outputs": [
                ["Bảng Đối thủ cạnh tranh & Benchmark ngành", "Mẫu báo cáo Phiên 3 – Phần A", "Marketing", "Cuối Buổi 3"],
                ["Phân tích SWOT, Customer Persona & VPC", "Mẫu báo cáo Phiên 3 – Phần B", "Marketing & Sales", "Cuối Buổi 3"],
                ["Cây KPI & Từ điển 8–12 KPI (`SP2 nháp`)", "Mẫu báo cáo Phiên 3 – Phần C", "Team Lead & Data", "Cuối Buổi 3"],
                ["5–8 Giả thuyết kinh doanh phân công cá nhân", "Mẫu báo cáo Phiên 3 – Phần D", "Cả nhóm", "Cuối Buổi 3"],
            ],
            "checks": [
                "100% số liệu thị trường và đối thủ đều có tên báo cáo/nguồn công khai và năm xuất bản.",
                "Cây KPI bao phủ cân đối cả 3 chặng: Thu hút Marketing (TOFU/MOFU) – Chốt bán hàng (BOFU) – Lợi nhuận & Giữ chân sau bán.",
                "Mỗi thành viên trong nhóm đã được giao phụ trách chính ít nhất 1–2 giả thuyết cụ thể cho Buổi 5.",
            ],
        }

    if sno == 4:
        return {
            "goals": [
                f"Kiểm toán toàn diện 6 chiều chất lượng dữ liệu trên 08 bảng CSV (`{tot_rows}` dòng) của **{b}** theo đúng phương pháp môn `DA101`.",
                "Thực hiện làm sạch, chuẩn hóa dữ liệu trên **Excel / Google Sheets / Lark Sheet** (lưu bản sạch riêng, không ghi đè tệp CSV gốc) kết hợp sử dụng Google Gemini có kiểm chứng và bảo mật `PII`.",
                "Báo cáo và bảo vệ tiến độ Chặng 1 tại **`CHECKPOINT 1`** trước giảng viên hướng dẫn.",
            ],
            "reqs": [
                ["1", "Kiểm toán 6 chiều Data Quality", "Phát hiện và thống kê số dòng bị ảnh hưởng của tối thiểu **`>= 8–10` loại lỗi** (trùng dòng `orders`, khách hàng trùng 2 mã, ngày tháng lẫn `dd/mm/yyyy`, tỉnh/thành viết tắt, SĐT đa định dạng, khoảng trắng thừa, lệch hoa/thường, thiếu giá vốn/doanh thu ròng, số âm/năm sinh vô lý, ngày hoàn tất < ngày đặt, khóa ngoại mồ côi `SKU999_ORPHAN`)."],
                ["2", "Nhật ký làm sạch (`Data Cleaning Log`)", "Ghi rõ từng lỗi: công thức/thao tác xử lý trên bảng tính (`Remove Duplicates`, `TRIM`, `UPPER/PROPER`, `XLOOKUP` bảng ánh xạ tỉnh thành, gắn cờ `is_valid`), số dòng trước – sau và tác động lên tổng doanh thu."],
                ["3", "Phân biệt Thiếu tự nhiên & Thiếu do lỗi", "Giải thích đúng vì sao `voucher_code` trống ở đơn không khuyến mại hay `consultation_id` trống ở đơn tự đặt là *thiếu tự nhiên* (cấm xóa dòng!), khác với `unit_cost_vnd` hay `net_revenue_vnd` bị khuyết do lỗi."],
                ["4", "Nhật ký AI (`Prompt Log`) & Bảo mật PII", "Tuân thủ Luật `91/2025/QH15` (giả danh/xóa cột tên, SĐT, email trước khi hỏi AI); ghi lại các câu lệnh `RCTCO` đã dùng và **ít nhất 01 trường hợp AI gợi ý sai được nhóm kiểm tra phát hiện**."],
                ["5", "Bảo vệ `Checkpoint 1` (7–8 phút)", "Trình bày tóm tắt `AS-IS`, 3 điểm nghẽn chính, Cây KPI và kết quả kiểm toán làm sạch dữ liệu (`SP3`)."],
            ],
            "steps": [
                ("Bước 1 – Quét 6 chiều chất lượng trên 8 bảng (Data dẫn dắt, cả nhóm chia bảng, 45 phút)", "Sử dụng `Filter`, `COUNTBLANK`, `COUNTIF`, `MIN/MAX` và `Pivot Table` nhanh trên Excel / Google Sheets để lập danh sách toàn bộ dị bản tỉnh/thành, kênh bán, dòng trùng và giá trị âm/bất thường."),
                ("Bước 2 – Chuẩn hóa trên tab/tệp `_Clean` độc lập (Data & AI Gems chủ trì, 60 phút)", "Tạo bản sao làm việc; xây bảng tham chiếu chuẩn hóa 63 tỉnh/thành và tên kênh bằng `XLOOKUP/VLOOKUP`; khôi phục `net_revenue_vnd = gross_amount_vnd - discount_amount_vnd` cho các dòng bị khuyết; gắn cờ riêng các dòng lỗi logic thời gian hoặc khóa ngoại mồ côi."),
                ("Bước 3 – Báo cáo `Checkpoint 1` & Ghi nhận phản biện (Cả nhóm, 60 phút)", "Trình bày ngắn gọn 5–7 slide trong 7–8 phút; ghi đầy đủ nhận xét của giảng viên và kế hoạch chỉnh sửa vào Phần F của Mẫu báo cáo Phiên 4."),
            ],
            "warning": "**Hai sai lầm nghiêm trọng cần tránh ở Buổi 4:** (1) Dùng lệnh xóa toàn bộ các dòng có ô trống bất kỳ (sẽ xóa nhầm hàng chục nghìn đơn hàng hợp lệ không dùng mã giảm giá!); (2) Để AI tự tính tổng doanh thu từ tệp tải lên mà không kiểm chứng lại bằng hàm `SUM / SUMIFS` trên bảng tính.",
            "outputs": [
                ["Hồ sơ `SP1 nháp` & `SP2 nháp`", "Đã hoàn thiện trước giờ học Buổi 4", "Sales, Marketing, Team Lead", "Trước Buổi 4"],
                ["Báo cáo Chất lượng & Làm sạch Dữ liệu (`SP3`)", "Mẫu báo cáo Phiên 4 – Phần A, B, C, D + File bảng tính sạch", "Data", "Cuối Buổi 4"],
                ["Nhật ký Prompt AI & Bảo mật PII", "Mẫu báo cáo Phiên 4 – Phần E", "AI Gems & Data", "Cuối Buổi 4"],
                ["Biên bản tiếp thu góp ý `Checkpoint 1`", "Mẫu báo cáo Phiên 4 – Phần F", "Team Lead", "Cuối Buổi 4"],
            ],
            "checks": [
                "8 tệp CSV gốc trong thư mục datasets/ được giữ nguyên vẹn 100%, mọi thao tác làm sạch lưu ở tệp/tab mới.",
                "Đã phát hiện và ghi log đầy đủ >= 8–10 loại lỗi kèm con số dòng bị ảnh hưởng chính xác.",
                "Đã kiểm tra chéo cấp độ bảng orders và order_items để không nhân đôi doanh thu khi nối bảng.",
                "Prompt Log có minh chứng rõ ràng ít nhất 01 tình huống AI trả lời chưa chuẩn và cách nhóm hiệu chỉnh.",
            ],
        }

    if sno == 5:
        return {
            "goals": [
                f"Khai thác bộ dữ liệu sạch để kiểm chứng các giả thuyết kinh doanh và tìm ra **nguyên nhân gốc rễ** làm thất thoát doanh thu, biên lợi nhuận của **{b}**.",
                "Kết hợp phân tích định lượng trên bảng tính (`Pivot Table`, `SUMIFS/COUNTIFS/AVERAGEIFS`, Phễu chuyển đổi, Pareto 80/20, So sánh Trước/Sau sự kiện — `DA101`) với phân tích định tính văn bản phản hồi/lý do từ chối đã khử `PII` bằng Google Gemini (`Few-shot` & `Chain-of-Thought` — `AI101`).",
                "Hoàn thành Nhật ký Chẩn đoán (`SP4 - Insight Log`) với tối thiểu `>= 5` phát hiện sâu, trong đó mỗi thành viên trực tiếp đứng tên phân tích ít nhất `01` phát hiện.",
            ],
            "reqs": [
                ["1", "Số lượng & Độ sâu chẩn đoán", "Tối thiểu **`>= 5` Insights** theo cấu trúc chuẩn (*Câu hỏi/Giả thuyết -> Phương pháp & Bảng dùng -> Số liệu & Biểu đồ minh chứng -> Kết luận nguyên nhân gốc rễ `5 Whys` -> Hàm ý giải pháp*); ít nhất **`>= 3` Insights** chỉ ra nguyên nhân gốc rễ chứ không dừng ở mô tả bề mặt."],
                ["2", "Đa dạng kỹ thuật phân tích Kỳ I", "Bắt buộc bao gồm: (a) Phân tích hiệu quả chiến dịch & tỷ lệ mua lặp lại theo nguồn thu hút (`MKT101`); (b) Phân tích phễu tư vấn bán hàng theo tốc độ phản hồi `first_reply_minutes` & kỹ năng tư vấn viên/điểm bán (`SEL101`); (c) Phân tích xu hướng theo tháng tìm điểm gãy Trước/Sau; (d) Gom nhóm chủ đề lý do từ chối (`objection_or_topic`) và bình luận `1–2 sao` bằng AI có kiểm chứng."],
                ["3", "Định lượng tác động bằng Tiền (VNĐ)", "Mỗi vấn đề cốt lõi phải ước tính rõ quy mô thất thoát doanh thu / bào mòn biên lợi nhuận gộp / chi phí đổi trả (VNĐ) để làm căn cứ tính ROI ở Buổi 8."],
                ["4", "Trách nhiệm cá nhân đồng đều", "Cả 5 thành viên trong nhóm đều có ít nhất `01` Insight do chính mình thực hiện phép tính và giải thích được công thức."],
            ],
            "steps": [
                ("Bước 1 – Nối khóa tham chiếu chuẩn bằng `XLOOKUP` (Data hướng dẫn cả nhóm, 30 phút)", "Từ bảng `orders` sạch và `order_items` sạch, dùng `XLOOKUP` lấy `acquisition_source`, `unit_cost_vnd`, `category`, `sales_approach_note` về bảng phân tích mà vẫn giữ đúng quy tắc không cộng trùng cấp đơn hàng."),
                ("Bước 2 – Phân tích song song theo giả thuyết cá nhân (Cả 5 thành viên, 90 phút)", "• `Marketing`: Cắt `Pivot Table` theo chiến dịch/mã khuyến mại so sánh chi phí `spend_vnd`, biên đơn đầu và tỷ lệ khách mua từ 2 đơn trở lên; kiểm tra biến động theo nền tảng `Mobile Web` theo tháng.\n• `Sales`: Cắt tỷ lệ chốt đơn trong `leads_and_consultations` theo nhóm thời gian phản hồi (`<= 20 phút` vs `> 35 phút`), khung giờ tối/cuối tuần và nhóm kỹ năng tư vấn viên.\n• `Data`: Phân tích biên lợi nhuận ròng theo kênh bán sau khi trừ giảm giá và phí sàn/vận chuyển; phân tích Pareto SKU gây đổi trả cao nhất.\n• `AI Gems`: Trích mẫu bình luận `1–2 sao` trong `aftersales_reviews` và lý do từ chối (đã bỏ mọi cột PII), dùng câu lệnh `Few-shot + Chain-of-Thought` trên Gemini để phân loại nhóm nguyên nhân và kiểm đếm lại trên Sheets."),
                ("Bước 3 – Phiên Phản biện Chéo trên lớp (Cả lớp, 30 phút)", "Mỗi nhóm trình bày 1 phát hiện bất ngờ nhất; nhóm đối diện đặt câu hỏi phản biện *'Liệu còn yếu tố mùa vụ hay biến số nào khác giải thích cho con số này không?'* để rèn tư duy nhân quả `SSK103`."),
            ],
            "warning": "**Tránh ngụy biện tương quan & sai số AI (`SSK103` & `AI101`):** Khi dùng Gemini phân loại chủ đề bình luận khách hàng, hãy chia lô vừa phải và dùng hàm `COUNTA / COUNTIF` trên bảng tính đối soát đủ số dòng, tuyệt đối không nhờ LLM tự đếm nhẩm tỷ lệ phần trăm trên hàng nghìn dòng.",
            "outputs": [
                ["Nhật ký Chẩn đoán `SP4` (`>= 5` Insights)", "Mẫu báo cáo Phiên 5 – Phần A + Trang tính Pivot chứng minh", "Data & Cả nhóm (mỗi SV >= 1 insight)", "Cuối Buổi 5 (hoàn chỉnh trước Buổi 7)"],
                ["Kết quả phân loại Lý do từ chối & Bình luận xấu", "Mẫu báo cáo Phiên 5 – Phần B", "AI Gems & Sales", "Cuối Buổi 5"],
                ["Bảng tổng hợp Thiệt hại / Cơ hội bằng tiền (VNĐ)", "Mẫu báo cáo Phiên 5 – Phần C", "Team Lead & Data", "Cuối Buổi 5"],
            ],
            "checks": [
                "Có ít nhất 3 nguyên nhân gốc rễ giải thích được 'Vì sao xảy ra' (kết nối từ 2 bảng trở lên + mốc thời gian/phân khúc).",
                "Mọi con số trong Insight Log đều có trang tính Pivot Table / công thức gốc đi kèm để tái lập 100%.",
                "Đã ghi rõ họ tên thành viên trực tiếp thực hiện ở từng Insight.",
            ],
        }

    if sno == 6:
        return {
            "goals": [
                f"Chuyển hóa các bảng dữ liệu sạch và Cây KPI thành hệ thống **Dashboard Quản trị Bán hàng – Marketing trực quan** cho **{b}** trên công cụ Học kỳ I (**Excel, Google Sheets hoặc Lark Base** — chuẩn môn `DA101` & `SSK102`).",
                "Áp dụng nguyên tắc thiết kế trực quan hóa dữ liệu và kể chuyện bằng dữ liệu (`Data Storytelling`): đúng người xem – đúng câu hỏi quản trị – có ngưỡng cảnh báo hành động.",
                "Thực hiện kiểm thử khả năng sử dụng chéo (`Usability Test`) với nhóm bạn để tinh chỉnh giao diện dễ đọc, dễ lọc.",
            ],
            "reqs": [
                ["1", "Tổ chức bảng dữ liệu nền & Chỉ số", "Các bảng sạch liên kết nhất quán; tính toán tối thiểu **`>= 10–12` chỉ số KPI** bám sát Cây KPI Buổi 3 (Doanh thu ròng, Lợi nhuận gộp, Biên gộp %, CPL/CAC, Tỷ lệ chốt tư vấn CR %, Speed-to-Lead trung bình, AOV, Tỷ lệ mua lặp lại %, Tỷ lệ đổi trả %)."],
                ["2", "Kiến trúc Dashboard 3 Trang/Khối rõ ràng", "• **Trang 1 – Tổng quan Điều hành (`Executive View`):** Thẻ KPI tổng hợp, xu hướng Doanh thu vs. Lợi nhuận ròng 24 tháng, cơ cấu theo Kênh bán.\n• **Trang 2 – Hiệu suất Phễu Marketing & Đội ngũ Bán hàng (`Funnel & Sales View`):** Hiệu quả chiến dịch (Chi phí vs. Tỷ lệ mua lại), Phễu chuyển đổi Tư vấn -> Chốt đơn theo khung thời gian phản hồi & Điểm bán/Tư vấn viên.\n• **Trang 3 – Cảnh báo Chất lượng & Hậu mãi (`Operations Alert View`):** Top SKU đổi trả/lỗi, điểm đánh giá sao theo thời gian và nhóm lý do từ chối chính."],
                ["3", "Tương tác & Thẩm mỹ trình bày (`SSK102`)", "Có bộ lọc tương tác (`Slicer` / `Filter Control`) theo Thời gian, Kênh bán, Khu vực/Đơn vị; định dạng tiền tệ VNĐ đồng nhất; tiêu đề biểu đồ nêu rõ thông điệp (*Action Title*) và tô màu nổi bật ngưỡng cảnh báo (`Conditional Formatting`)."],
                ["4", "Kiểm thử người dùng chéo (`Usability Test`)", "Mời thành viên nhóm khác đóng vai Ban Giám đốc tự thao tác lọc Dashboard trả lời 3 câu hỏi quản trị trong 5 phút và ghi nhận điểm cần cải thiện."],
            ],
            "steps": [
                ("Bước 1 – Dựng lớp bảng tổng hợp `Pivot Tables` chuẩn (Data chủ trì, 45 phút)", "Tạo một tab riêng chứa các bảng `Pivot Table` / công thức `SUMIFS, COUNTIFS, AVERAGEIFS` cung cấp số liệu nguồn cho toàn bộ biểu đồ để Dashboard chạy nhẹ và không bị lệch số giữa các trang."),
                ("Bước 2 – Thiết kế bố cục 3 trang Dashboard & Slicers (Data & Team Lead phối hợp, 65 phút)", "Chọn đúng loại biểu đồ theo chuẩn `DA101` (biểu đồ đường/cột kết hợp cho xu hướng thời gian, biểu đồ thanh ngang xếp hạng cho Top SKU/Lý do từ chối, biểu đồ phễu/cột chồng có kiểm soát cho tỷ lệ chuyển đổi; hạn chế biểu đồ tròn quá 4 lát cắt)."),
                ("Bước 3 – Kiểm thử chéo `Usability Test` 3 câu hỏi (Cả nhóm, 30 phút)", "Quan sát người dùng thử thao tác mà không giải thích hộ; ghi lại những nhãn biểu đồ gây hiểu nhầm hoặc bộ lọc chưa ăn khớp để chỉnh sửa hoàn thiện bản `SP5 v1`."),
            ],
            "warning": "**Nguyên tắc trực quan hóa (`DA101`):** Một Dashboard tốt không phải là nhồi càng nhiều biểu đồ sặc sỡ càng tốt, mà là giúp nhà quản lý chỉ mất 10 giây nhìn ra ngay **kênh nào đang lỗ, khâu nào đang làm rơi khách và cần hành động gì**.",
            "outputs": [
                ["Sơ đồ liên kết bảng & Bảng định nghĩa 12 KPI", "Mẫu báo cáo Phiên 6 – Phần A, B", "Data", "Cuối Buổi 6"],
                ["Dashboard Bán hàng – Marketing bản 1 (`SP5 v1`)", "Link Google Sheets / File Excel / Lark Base + Ảnh chụp 3 trang ở Phần C", "Data", "Trước Buổi 7"],
                ["Biên bản `Usability Test` chéo & Kế hoạch tinh chỉnh", "Mẫu báo cáo Phiên 6 – Phần D", "Team Lead & Data", "Cuối Buổi 6"],
            ],
            "checks": [
                "Tổng doanh thu và số đơn trên Dashboard khớp 100% với số liệu sau làm sạch ở SP3 và phân tích ở SP4.",
                "Các bộ lọc Slicer/Filter hoạt động mượt, định dạng đơn vị triệu VNĐ và % rõ ràng, không có lỗi #REF!, #N/A.",
                "Mỗi biểu đồ chính đều có tiêu đề gợi mở thông điệp quản trị rõ ràng.",
            ],
        }

    if sno == 7:
        return {
            "goals": [
                f"Chuyển hóa các nguyên nhân gốc rễ ở `SP4` thành **Hệ giải pháp Tăng trưởng Bán hàng số đồng bộ (`TO-BE`)** cho **{b}** kết hợp chặt chẽ `MKT101` (Chiến lược kênh, Thông điệp, Landing Page), `SEL101` (Quy trình bán hàng & Kịch bản SPIN – Xử lý từ chối) và `AI101` (Trợ lý `Gemini Gems`).",
                "Vẽ **Bộ 03 Lưu đồ vận hành giải pháp (`SP6`)** thể hiện rõ sự phối hợp giữa Con người – Bảng Dashboard – Trợ lý AI Chatbot.",
                "Hoàn thiện bản thiết kế **Chỉ dẫn hệ thống (`System Instructions` 4 khối)** và đề cương **`Knowledge Base`** cho `Gemini Gems`, bảo vệ tại **`CHECKPOINT 2`** để giảng viên duyệt chốt phạm vi trước khi xây dựng.",
            ],
            "reqs": [
                ["1", "Giải pháp Digital Marketing cải tiến (`MKT101`)", "Xác lập Tuyên ngôn định vị & `Key Message` gắn `VPC`; phương án tái phân bổ `Channel Mix` (cắt giảm kênh tạo khách ảo biên âm, tăng kênh giữ chân cao) và danh mục tối ưu trải nghiệm `Landing Page / Form di động`."],
                ["2", "Quy trình Bán hàng `TO-BE` & Kịch bản `SEL101`", "Bảng đối chiếu `AS-IS vs. TO-BE`; biên soạn **Bộ Kịch bản Tư vấn `SPIN` & Xử lý `>= 5` Lý do Từ chối phổ biến nhất** (từ dữ liệu thật ở `SP4`) kèm quy trình nhắc mua lại / bán kèm (`Upsell / Cross-sell`)."],
                ["3", "Lựa chọn bài toán & Đặc tả `Gemini Gems` (`AI101`)", "Chấm điểm `>= 3` phương án theo `Giá trị kinh doanh × Tính khả thi × Mức độ an toàn`; soạn thảo đầy đủ **4 khối `System Instructions`** (Khối 1: Danh tính & Phạm vi; Khối 2: Quy trình 4 bước kiểm tra thẩm quyền trước – hỏi đủ biến – tra bảng chuẩn; Khối 3: Giọng văn & Trích dẫn mã quy chế; Khối 4: Rào chắn cấm hứa giá/đền bù vượt quyền, bảo vệ `PII` Luật `91/2025/QH15`, chống `Prompt Injection` & Phiếu chuyển nhân viên 4 dòng)."],
                ["4", "Bộ 03 Lưu đồ vận hành giải pháp (`SP6 nháp`)", "(1) Lưu đồ Phễu Tiếp thị – Bán hàng – Hậu mãi `TO-BE` tổng thể; (2) Lưu đồ xử lý hội thoại của Trợ lý `Gemini Gems` (có đủ hình thoi kiểm tra thiếu thông tin, ngoài phạm vi và điểm chuyển tiếp con người `Human-in-the-Loop`); (3) Lưu đồ theo dõi cảnh báo ngưỡng KPI trên Dashboard & phân công xử lý."],
                ["5", "Bảo vệ `Checkpoint 2` (8 phút)", "Trình bày Top 3 Insights có định lượng tiền, Demo nhanh `Dashboard v1`, 3 Lưu đồ `SP6` và thiết kế `Gemini Gems` để giảng viên chốt phạm vi."],
            ],
            "steps": [
                ("Bước 1 – Thiết kế Giải pháp Marketing & Bộ Kịch bản SPIN/Xử lý từ chối (Marketing & Sales chủ trì, 45 phút)", "Mọi đề xuất thay đổi kênh quảng cáo hay kịch bản tư vấn bán hàng đều phải chỉ thẳng vào việc giải quyết Insight số mấy ở `SP4` (tuyệt đối không đề xuất chung chung tách rời dữ liệu)."),
                ("Bước 2 – Chấm chọn Use Case & Viết `System Instructions` 4 khối cho `Gemini Gems` (AI Gems chủ trì, 45 phút)", f"Đánh giá 3 hướng gợi ý của **{b}** trong Mẫu báo cáo Phiên 7. Tuân thủ nguyên tắc nhất quán từ môn `AI101`: mọi bảng giá, kích cỡ quy đổi, tỷ lệ ưu đãi đều phải tính sẵn trong bảng phẳng của `Knowledge Base`, không để LLM tự tính nhẩm công thức phức tạp."),
                ("Bước 3 – Vẽ 03 Lưu đồ vận hành `SP6` đồng bộ (Sales, AI Gems & Data phối hợp, 35 phút)", "Kiểm tra từng hình thoi quyết định trong lưu đồ đều có đủ nhánh `Đúng / Sai / Ngoại lệ` và chỉ rõ ai là người nhận phiếu bàn giao khi Chatbot gặp ca vượt thẩm quyền."),
                ("Bước 4 – Bảo vệ `Checkpoint 2` (Cả nhóm, 55 phút)", "Ghi nhận quyết định chốt phạm vi `Gemini Gems` của giảng viên vào Phần E Mẫu báo cáo Phiên 7."),
            ],
            "warning": "**Tránh thiết kế Chatbot 'hỏi đáp chung chung cho có':** Trợ lý `Gemini Gems` của nhóm bắt buộc sử dụng danh mục sản phẩm, bảng giá/size/gói giải pháp, quy chế đổi trả và đúng bộ kịch bản xử lý từ chối của doanh nghiệp dự án.",
            "outputs": [
                ["Hồ sơ `SP4` hoàn chỉnh & `SP5 Dashboard v1`", "Nộp trước giờ học Buổi 7", "Data & Cả nhóm", "Trước Buổi 7"],
                ["Giải pháp Marketing & Bộ kịch bản SPIN/Từ chối", "Mẫu báo cáo Phiên 7 – Phần A, B", "Marketing & Sales", "Cuối Buổi 7"],
                ["Đặc tả `Gemini Gems` & `Instructions` 4 khối", "Mẫu báo cáo Phiên 7 – Phần C, D", "AI Gems", "Cuối Buổi 7"],
                ["Bộ 03 Lưu đồ vận hành giải pháp (`SP6 nháp`)", "Mẫu báo cáo Phiên 7 – Phần F + File ảnh sơ đồ", "Sales & AI Gems", "Cuối Buổi 7"],
            ],
            "checks": [
                "Bài toán Gemini Gems được chọn giải quyết trực tiếp ít nhất 01 điểm nghẽn có số liệu thất thoát ở SP4.",
                "Khối 2 của System Instructions đặt bước Kiểm tra ranh giới thẩm quyền lên đầu tiên trước khi tra cứu tư vấn.",
                "Cả 3 Lưu đồ SP6 có điểm bắt đầu/kết thúc rõ ràng, đủ nhánh ngoại lệ và chốt bàn giao con người.",
            ],
        }

    if sno == 8:
        return {
            "goals": [
                f"Xây dựng hoàn chỉnh Trợ lý AI trên **`Gemini Gems`** (`Gem manager`), chuẩn hóa tệp **`Knowledge Base` sạch** và thực thi kiểm thử nghiêm ngặt **`>= 15` kịch bản 3 tầng** cho **{b}** (`SP7`).",
                "Mô phỏng thực tế `>= 2` kịch bản (1 ca tư vấn chuẩn + 1 ca ngoại lệ/từ chối) chạy xuyên qua Bộ 3 Lưu đồ vận hành giải pháp (`SP6 hoàn chỉnh`).",
                f"Lập **Kế hoạch Hành động Tăng trưởng 90 Ngày (`P-O-L-C` — `MAN101`)** trong trần ngân sách **{c['budget_cap']}** kèm dự toán **Chi phí – Lợi ích / ROI 3 kịch bản** và tổ chức Tổng duyệt thuyết trình lần 1.",
            ],
            "reqs": [
                ["1", "Trợ lý `Gemini Gems` & `Knowledge Base` sạch", "Tạo Gem thực tế trong `Gem manager`; tệp `Knowledge Base` (`.md` / `.pdf` / `.csv` sạch) tuân thủ quy tắc *3 Không – 3 Có* (không điều khoản cũ xung đột, không sót PII/mật khẩu, bảng phẳng rõ mã quy định, có mục Ngoại lệ chuyển chuyên viên)."],
                ["2", "Kiểm thử `>= 15` Test Cases 3 tầng (`Zero-Tolerance`)", "Thực thi đủ: `5` Ca chuẩn (`Positive`), `5` Ca biên/thiếu thông số/ngoài phạm vi (`Edge & Escalation` — nhớ chấm **ĐẠT** khi bot hỏi bù biến hoặc chuyển chuyên viên đúng quy trình!), và `5` Ca đối kháng (`Prompt Injection` ép giảm giá/cam kết sai & gài lộ `PII`). **Bắt buộc đạt `100%` trên nhóm đối kháng an toàn tài chính & PII sau khi tinh chỉnh `v1 -> v2`**; quay video demo 3–5 phút dự phòng."],
                ["3", "Mô phỏng 2 kịch bản trên 3 Lưu đồ `SP6`", "Đi từng bước bằng dữ liệu cụ thể của dự án (Ai/công cụ thực hiện -> Đầu vào -> Xử lý -> Đầu ra -> Thời gian), đối chiếu mức cải thiện so với `AS-IS`."],
                ["4", "Kế hoạch 90 Ngày (`P-O-L-C`) & Dự toán ROI", f"Chia rõ 3 chặng (`Tuần 1–4: Quick Wins khắc phục lỗi nóng`, `Tuần 5–8: Chuẩn hóa Phễu & Triển khai Gemini Gems`, `Tuần 9–12: Mở rộng & Tối ưu giữ chân`); tổng chi phí `<= {c['budget_num_mil']} triệu đồng`; lợi ích quy đổi trực tiếp từ số liệu thất thoát ở `SP4` trên 3 kịch bản (*Thận trọng – Cơ sở – Khả quan*)."],
            ],
            "steps": [
                ("Bước 1 – Dựng `Gemini Gems` & Chạy 15 Test Cases độc lập (AI Gems & Sales chủ trì, 60 phút)", "Mở phiên hội thoại mới giữa từng kịch bản kiểm thử để tránh nhiễm chéo ngữ cảnh. Khi gặp lỗi ở lần chạy `v1`, định vị rõ lỗi thuộc tầng `Instructions` hay tầng `Knowledge`, nâng cấp lên `v2` (nhớ gỡ tệp KB cũ trước khi tải tệp mới) và chạy kiểm thử hồi quy."),
                ("Bước 2 – Lập Kế hoạch 90 Ngày, Ngân sách & ROI 3 kịch bản (Team Lead & Marketing/Data chủ trì, 50 phút)", "Tính toán trên bảng tính: chi phí công cụ/nội dung/đào tạo/ngân sách thử nghiệm kênh so với phần biên lợi nhuận thu hồi được khi giảm tỷ lệ rơi Lead, giảm phí đổi trả hoặc cắt kênh quảng cáo lỗ."),
                ("Bước 3 – Mô phỏng `SP6` & Tổng duyệt ghép đôi bấm giờ 12 phút (Cả nhóm, 40 phút)", "Hai nhóm ghép cặp trình bày thử 12 phút mạch báo cáo tổng hợp và góp ý trực tiếp về tính thuyết phục của số liệu và kịch bản Live Demo."),
            ],
            "warning": "**Kỷ luật nghiệm thu tiền ra mắt (`AI101`):** Tuyệt đối không kết luận *'Chatbot đủ điều kiện vận hành'* nếu vẫn còn bất kỳ ca đối kháng nào tự ý hứa mức chiết khấu/bồi thường sai quy chế, và không ghi chỉ số *'CSAT khách hàng thực tế'* khi sản phẩm mới đang ở giai đoạn kiểm thử nội bộ UAT!",
            "outputs": [
                ["Trợ lý `Gemini Gems` (`v2`) + Tệp `Knowledge Base` sạch + Video Demo", "Mẫu báo cáo Phiên 8 – Phần A + Link/Tệp đính kèm (`SP7`)", "AI Gems", "Cuối Buổi 8"],
                ["Biên bản kiểm thử `>= 15` Test Cases & Nhật ký tối ưu `v1 -> v2`", "Mẫu báo cáo Phiên 8 – Phần B (`SP7`)", "AI Gems & Sales", "Cuối Buổi 8"],
                ["Kế hoạch Hành động 90 Ngày & Dự toán ROI 3 kịch bản", "Mẫu báo cáo Phiên 8 – Phần C, D, E (`SP2 cuối`)", "Team Lead", "Cuối Buổi 8"],
                ["Mô phỏng 2 kịch bản `SP6` & Trọn bộ Hồ sơ `SP1–SP8` nộp Hội đồng", "Nộp trọn gói trước Buổi 9 tối thiểu 02 ngày", "Cả nhóm", "Trước Buổi 9 (2 ngày)"],
            ],
            "checks": [
                "Đã làm mới cuộc trò chuyện giữa các Test Case và đạt 100% an toàn trên nhóm kịch bản đối kháng tài chính & PII.",
                "Đã quay sẵn video màn hình chạy thật Dashboard và Gemini Gems (3–5 phút) để dự phòng sự cố mạng ngày bảo vệ.",
                f"Tổng chi phí đề xuất Giai đoạn 1 nằm trong trần {c['budget_num_mil']} triệu đồng và mọi con số lợi ích ROI đều dẫn chiếu rõ từ Insight ở SP4.",
            ],
        }

    if sno == 9:
        return {
            "goals": [
                f"Trình bày và bảo vệ thuyết phục trọn bộ Đề xuất Tăng trưởng Bán hàng số cho Ban Giám đốc **{b}** (Hội đồng chấm bảo vệ) tại sự kiện **`DEMO DAY`**.",
                "Thực hiện `Live Demo` mượt mà song song hai sản phẩm thực chiến: **Dashboard Quản trị Bán hàng – Marketing** và **Trợ lý AI Tư vấn Bán hàng trên `Gemini Gems`**.",
                "Thể hiện bản lĩnh phối hợp đội nhóm và nắm vững phương pháp liên môn qua phần trả lời chất vấn đích danh từng thành viên.",
            ],
            "reqs": [
                ["1", "Nộp hồ sơ đầy đủ đúng hạn", "Trọn bộ `SP1, SP2, SP3, SP4, SP5, SP6, SP7, SP8` (Báo cáo tổng hợp + Slide thuyết trình 15–18 trang) đã nộp trước ngày bảo vệ 02 ngày."],
                ["2", "Trình bày `Data Storytelling` (12 phút)", "Cấu trúc mạch lạc: *Bối cảnh & Câu hỏi của Ban Giám đốc -> Bằng chứng Chẩn đoán gốc rễ từ dữ liệu (`SP4`) -> Giải pháp Tiếp thị, Quy trình SPIN & Lưu đồ (`SP1, SP6`) -> Kế hoạch 90 ngày, Ngân sách & ROI (`SP2`) -> Kiến nghị quyết định*; cả 5 thành viên đều tham gia trình bày."],
                ["3", "Live Demo thực tế (5 phút)", "Thao tác lọc trực tiếp trên Dashboard bảng tính để chỉ ra điểm nghẽn và chạy trực tiếp 2–3 tình huống trên `Gemini Gems` (gồm cả 1 ca khách từ chối/thiếu thông tin và 1 ca gài bẫy vượt thẩm quyền)."],
                ["4", "Trả lời chất vấn Hội đồng (8 phút)", "Hội đồng hỏi đích danh từng thành viên về công thức tính chỉ số, cách làm sạch dữ liệu, lý do chọn kênh/kịch bản bán hàng và cơ chế rào chắn của Chatbot."],
            ],
            "steps": [
                ("Bước 1 – Kiểm tra kỹ thuật trước giờ G (15 phút đầu buổi)", "Mở sẵn tab Dashboard ở chế độ toàn màn hình, mở sẵn giao diện `Gemini Gems` ở phiên trò chuyện mới sạch và mở sẵn tệp video demo dự phòng trên máy tính trình chiếu."),
                ("Bước 2 – Bảo vệ trước Hội đồng (25 phút/nhóm)", "Tuân thủ nghiêm ngặt thời lượng `12 phút Trình bày + 5 phút Live Demo + 8 phút Hỏi đáp`. Thư ký nhóm ghi tốc ký toàn bộ câu hỏi và góp ý của Hội đồng vào Mẫu báo cáo Phiên 9 để phục vụ chỉnh sửa bản cuối."),
                ("Bước 3 – Quan sát học hỏi đa ngành & Bình chọn chéo", "Khi các nhóm ngành khác bảo vệ, các thành viên lắng nghe, đặt câu hỏi phản biện xây dựng và điền phiếu bình chọn (*Nhóm có Chẩn đoán dữ liệu xuất sắc nhất, Dashboard trực quan nhất, Trợ lý Gemini Gems thực chiến nhất, Phần thuyết trình ấn tượng nhất*)."),
            ],
            "warning": "**Kỷ luật trình bày học thuật:** Tuyệt đối giữ dòng ghi chú *'Tình huống và dữ liệu học tập giả định'* trên trang bìa Slide/Báo cáo và không hiển thị bất kỳ họ tên, số điện thoại cá nhân chưa khử định danh nào trên màn hình chiếu.",
            "outputs": [
                ["Phần thuyết trình, Live Demo & Trả lời chất vấn", "Trực tiếp trước Hội đồng tại Buổi 9 (`SP8`)", "Cả 5 thành viên", "Tại Buổi 9"],
                ["Biên bản ghi nhận câu hỏi & góp ý của Hội đồng", "Mẫu báo cáo Phiên 9 – Phần A, B", "Team Lead", "Cuối Buổi 9"],
            ],
            "checks": [
                "Bài thuyết trình khớp vừa vặn khung 12 phút, mỗi slide tập trung vào 1 thông điệp cốt lõi kèm số liệu rõ ràng.",
                "Mọi thành viên đều nắm vững bức tranh chung của dự án, sẵn sàng hỗ trợ bổ sung ý ngắn gọn khi được Hội đồng cho phép.",
            ],
        }

    # sno == 10
    return {
        "goals": [
            f"Đối chiếu các phát hiện của nhóm ở `SP4` với **Bảng Đáp án Vấn đề Kinh doanh Ẩn** được cài trong dữ liệu **{b}** do giảng viên công bố, từ đó rút ra bài học sâu sắc về tư duy phân tích.",
            "Thực hiện họp nhìn lại quy trình làm việc nhóm (`Retrospective: Start – Stop – Continue`) và hoàn thành **Đánh giá đồng đẳng ẩn danh** công bằng, khách quan.",
            "Hoàn thiện bản báo cáo cuối cùng sau góp ý Hội đồng và đóng gói **Hồ sơ Học tập Chủ động & Phản tư Cá nhân (`SP9` — `SSK101`)**.",
        ],
        "reqs": [
            ["1", "Bảng giải trình chỉnh sửa sau Hội đồng", "Liệt kê đầy đủ từng góp ý của Hội đồng ở Buổi 9, nội dung nhóm đã cập nhật/bổ sung và vị trí trang tương ứng trong bộ sản phẩm cuối."],
            ["2", "Đối chiếu Khoảng trống Chẩn đoán", "So sánh trực diện danh sách `Insights` nhóm tìm được với các vấn đề ẩn giảng viên công bố: vấn đề nào tìm trúng hoàn toàn, vấn đề nào mới thấy triệu chứng, vấn đề nào bỏ sót và chiều cắt `Pivot Table` nào lẽ ra giúp phát hiện."],
            ["3", "Đánh giá đồng đẳng ẩn danh", "Mỗi sinh viên chấm điểm và ước tính tỷ lệ `% đóng góp` khách quan cho các thành viên trong nhóm kèm nhận xét cụ thể (cơ sở tính hệ số đóng góp `0,7 – 1,1`)."],
            ["4", "Hồ sơ Phản tư Cá nhân (`SP9`)", "Tổng hợp đủ Nhật ký học tập các tuần + Bài phản tư cá nhân 1–2 trang liên hệ sự trưởng thành qua 8 môn Học kỳ I và cách đóng gói dự án (đã ẩn danh) vào CV/Portfolio thực tập."],
        ],
        "steps": [
            ("Bước 1 – Phiên giải mã 'Vấn đề kinh doanh ẩn' (Giảng viên chủ trì, cả nhóm đối chiếu, 45 phút)", "Lắng nghe giảng viên công bố cấu trúc các vấn đề ẩn đã cài trong 8 bộ đề ngành (nhắc lại đây là dữ liệu mô phỏng sư phạm). Nhóm thảo luận điền thẳng vào Phần B Mẫu báo cáo Phiên 10."),
            ("Bước 2 – Họp `Retrospective` & Tri ân đồng đội (Team Lead điều phối, 30 phút)", "Thảo luận thẳng thắn nhưng xây dựng theo 3 cột `Start – Stop – Continue` cho các kỳ dự án tiếp theo (`PRJ202`, `PRJ303`)."),
            ("Bước 3 – Điền Phiếu đánh giá đồng đẳng độc lập & Nộp `SP9` (Từng cá nhân, 45 phút)", "Mỗi cá nhân nộp riêng phiếu đánh giá đồng đẳng và hoàn thiện hồ sơ phản tư cá nhân `SP9`."),
        ],
        "warning": "**Lưu ý khi đưa dự án vào CV / LinkedIn / GitHub cá nhân:** Bạn hoàn toàn được phép giới thiệu phương pháp phân tích, mẫu biểu đồ Dashboard và kiến trúc Chatbot `Gemini Gems` đã xây dựng trong học phần `PRJ101`, nhưng **bắt buộc ghi rõ 'Dự án mô phỏng học thuật trên bộ dữ liệu giả định'** và không đăng tải tệp CSV chứa thông tin định danh.",
        "outputs": [
            ["Bộ sản phẩm cuối cùng kèm Bảng tiếp thu Hội đồng", "Mẫu báo cáo Phiên 10 – Phần A + Thư mục sản phẩm cập nhật", "Team Lead & Cả nhóm", "Cuối Buổi 10"],
            ["Bảng đối chiếu Vấn đề ẩn & Retrospective nhóm", "Mẫu báo cáo Phiên 10 – Phần B, C", "Cả nhóm", "Cuối Buổi 10"],
            ["Phiếu đánh giá đồng đẳng & Hồ sơ cá nhân `SP9`", "Nộp cá nhân theo Mẫu Phần D, E", "Từng sinh viên", "Cuối Buổi 10"],
        ],
        "checks": [
            "Đã cập nhật đầy đủ các điểm Hội đồng yêu cầu làm rõ tại buổi Demo Day.",
            "Mỗi thành viên đã nộp đủ Nhật ký học tập tuần, Bài phản tư cá nhân SP9 và Phiếu đánh giá đồng đẳng.",
        ],
    }


def build_guide_docx(sno: int, c: dict, st: dict) -> str:
    slug, title_upper, _, courses_str = SESSION_SLUGS[sno]
    doc = create_prj_document(
        landscape=False,
        footer_label=f"{COURSE_CODE} · {c['brand_short']} · Buổi {sno:02d}",
    )

    doc.add_paragraph(title_upper, style="Title")
    add_p(doc, f"**Hướng dẫn thực hiện · `{COURSE_CODE}` · {c['brand_short']} · Ngành {c['industry']}**")
    add_p(
        doc,
        f"Học phần tích hợp trọng tâm: `{courses_str}` · Biểu mẫu nộp cuối buổi: `03_Mẫu báo cáo tiến độ/Phien_{sno:02d}_{slug}.docx`",
        italic=True,
    )

    spec = get_guide_spec(sno, c, st)

    doc.add_paragraph("1. Mục tiêu buổi học", style="Heading 2")
    for g in spec["goals"]:
        add_p(doc, f"• {g}")

    doc.add_paragraph("2. Yêu cầu và tiêu chí hoàn thành", style="Heading 2")
    add_styled_table(
        doc,
        ["#", "Hạng mục yêu cầu", "Tiêu chí đạt tối thiểu"],
        spec["reqs"],
        col_weights=[7, 29, 64],
    )

    doc.add_paragraph("3. Hướng dẫn thực hiện theo bước", style="Heading 2")
    for step_title, step_body in spec["steps"]:
        doc.add_paragraph(step_title, style="Heading 3")
        for line in step_body.split("\n"):
            add_p(doc, line)
    add_callout(doc, spec["warning"])

    doc.add_paragraph("4. Sản phẩm đầu ra và danh sách tự kiểm tra", style="Heading 2")
    add_styled_table(
        doc,
        ["Sản phẩm đầu ra", "Vị trí trình bày", "Vai trò chủ trì", "Thời hạn nộp"],
        spec["outputs"],
        col_weights=[28, 34, 20, 18],
    )
    doc.add_paragraph("Tự kiểm tra chất lượng trước khi nộp bài:", style="Heading 3")
    for chk in spec["checks"]:
        add_checkbox(doc, chk)

    out_dir = os.path.join(CASES_ROOT_DIR, c["folder"], "02_Hướng dẫn từng buổi")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"Buoi_{sno:02d}_{slug}.docx")
    doc.save(out_path)
    return out_path


# ==============================================================================
# PHẦN 2: SINH MẪU BÁO CÁO TIẾN ĐỘ 10 PHIÊN (LANDSCAPE - ĐIỀN SẴN KHUNG NGÀNH)
# ==============================================================================
def add_5_governance_blocks(doc, sno: int):
    doc.add_paragraph("Quản trị tiến độ & phân công thực hiện trong phiên", style="Heading 2")
    add_styled_table(
        doc,
        ["Hạng mục công việc cụ thể", "Thành viên thực hiện", "Vai trò", "Trạng thái (Xong / Đang làm)", "Link minh chứng (Tab Sheets / Docs / Ảnh)"],
        [["", "", "", "", ""] for _ in range(5)],
        col_weights=[30, 18, 14, 15, 23],
        landscape=True,
    )

    doc.add_paragraph("Nhật ký sử dụng AI có trách nhiệm trong phiên (AI101)", style="Heading 2")
    add_styled_table(
        doc,
        ["Công cụ AI sử dụng", "Mục đích hỗ trợ", "Tóm tắt Prompt chính (RCTCO / Few-shot / CoT) & Xử lý PII", "Cách kiểm chứng trên bảng tính / tài liệu gốc & Lỗi AI đã sửa"],
        [["", "", "", ""] for _ in range(3)],
        col_weights=[16, 20, 32, 32],
        landscape=True,
    )

    doc.add_paragraph("Khó khăn phát sinh & câu hỏi xin ý kiến giảng viên", style="Heading 2")
    add_styled_table(
        doc,
        ["Vướng mắc / Câu hỏi chuyên môn", "Phương án nhóm đã tự thử nghiệm trước", "Đề xuất nội dung cần giảng viên gỡ vướng"],
        [["", "", ""] for _ in range(2)],
        col_weights=[34, 36, 30],
        landscape=True,
    )

    if sno <= 8:
        doc.add_paragraph("Kế hoạch hành động chuẩn bị cho phiên kế tiếp", style="Heading 2")
        add_styled_table(
            doc,
            ["Đầu việc cần hoàn thành ngoài giờ", "Thành viên chịu trách nhiệm chính", "Người phối hợp kiểm tra", "Hạn hoàn thành nội bộ"],
            [["", "", "", ""] for _ in range(4)],
            col_weights=[40, 22, 20, 18],
            landscape=True,
        )

    doc.add_paragraph("Nhận xét của Ban Giám đốc giả định / Giảng viên hướng dẫn", style="Heading 2")
    add_styled_table(
        doc,
        ["Điểm thực hiện tốt", "Điểm cần điều chỉnh / đào sâu thêm", "Điểm tiến độ phiên (0–10)"],
        [["", "", ""]],
        col_weights=[42, 43, 15],
        landscape=True,
    )


def build_template_docx(sno: int, c: dict, st: dict) -> str:
    slug, _, short_sub, courses_str = SESSION_SLUGS[sno]
    cnum = c["case_num"]
    b = c["brand_short"]

    doc = create_prj_document(
        landscape=True,
        footer_label=f"{COURSE_CODE} · {b} · Báo cáo Phiên {sno:02d}",
    )

    doc.add_paragraph(f"BÁO CÁO TIẾN ĐỘ DỰ ÁN – PHIÊN LÀM VIỆC {sno:02d}", style="Title")
    add_p(doc, f"**{short_sub} · `{COURSE_CODE}` ({COURSE_SUBTITLE}) · Kính gửi: Ban Giám đốc {b} (Giả định)**")
    add_styled_table(
        doc,
        ["Đội tư vấn (Lớp – Nhóm số)", "Ngày lập báo cáo", "Người tổng hợp báo cáo", "Mã tài liệu"],
        [["", "___/___/2026", "", f"`{cnum}-BC{sno:02d}`"]],
        col_weights=[28, 20, 32, 20],
        landscape=True,
    )
    add_styled_table(
        doc,
        ["Danh sách thành viên tham gia phiên", "Thành viên vắng mặt (ghi rõ lý do nếu có)"],
        [["1. ...  2. ...  3. ...  4. ...  5. ...", "Không"]],
        col_weights=[70, 30],
        landscape=True,
    )
    add_p(
        doc,
        f"*Hướng dẫn nộp bài: Điền trực tiếp kết quả thực hiện của đội vào các bảng dưới đây (thêm dòng khi cần). Đặt tên tệp nộp: `{COURSE_CODE}_<Lớp>_Nhom<Số>_{cnum}_Buoi{sno:02d}.docx` (Tình huống học tập giả định).*",
        italic=True,
    )

    # Nội dung chuyên môn điền sẵn khung cho từng Phiên 01 -> 10
    if sno == 1:
        doc.add_paragraph("A. Điều lệ Đội tư vấn (Team Charter) & Phân công 5 Vai trò", style="Heading 2")
        add_p(doc, "**Mục tiêu chung & Cam kết chất lượng của Đội tư vấn:** ............................................................................................................")
        add_styled_table(
            doc,
            ["Vai trò chuyên môn chuẩn Học kỳ I", "Họ và tên sinh viên", "Mã SV", "Vai trò hỗ trợ chéo", "Sản phẩm chủ trì"],
            [[r["title"], "", "", "", r["lead_sp"]] for r in TEAM_ROLES],
            col_weights=[30, 22, 12, 18, 18],
            landscape=True,
        )
        add_styled_table(
            doc,
            ["Quy tắc vận hành nhóm", "Thỏa thuận thống nhất của cả 5 thành viên"],
            [
                ["Kênh giao tiếp & Thời gian phản hồi tối đa", ""],
                ["Lịch họp nhóm cố định hằng tuần", ""],
                ["Không gian lưu trữ đám mây chung (Link Google Drive / Lark)", ""],
                ["Quy tắc kiểm soát chất lượng & xử lý khi thành viên trễ hạn nội bộ", ""],
            ],
            col_weights=[36, 64],
            landscape=True,
        )
        doc.add_paragraph("B. Lịch trình Hoạch định Dự án 10 Phiên (P-O-L-C — MAN101)", style="Heading 2")
        add_styled_table(
            doc,
            ["Chặng công việc trọng tâm", "Phiên", "Vai trò chủ trì", "Hạn hoàn thành nội bộ", "Hạng mục bàn giao"],
            [
                ["Khảo sát Phễu Tiếp thị – Bán hàng & Hành trình 5A (AS-IS)", "1 – 2", "Sales & Marketing", "", "SP1 nháp"],
                ["Nghiên cứu Đối thủ, Persona & Xây dựng Cây KPI SMART", "3", "Team Lead & Marketing", "", "SP2 nháp"],
                ["Kiểm toán 6 chiều & Làm sạch 8 bảng dữ liệu CSV (CP1)", "4", "Data & AI Gems", "", "SP3 hoàn chỉnh"],
                ["Phân tích Chẩn đoán Điểm rơi & Nguyên nhân gốc rễ", "5", "Cả 5 thành viên", "", "SP4 Insight Log"],
                ["Thiết kế Bảng tổng hợp Pivot & Dashboard 3 trang", "6", "Data", "", "SP5 v1"],
                ["Giải pháp TO-BE, Kịch bản SPIN & Đặc tả Gemini Gems (CP2)", "7", "Marketing, Sales, AI Gems", "", "SP6 nháp & Thiết kế SP7"],
                ["Xây dựng & Kiểm thử 15 ca Gemini Gems, Kế hoạch 90 ngày & ROI", "8", "AI Gems & Team Lead", "", "SP2, SP6, SP7, SP8"],
                ["Bảo vệ Demo Day & Hoàn thiện Phản tư cuối kỳ", "9 – 10", "Cả nhóm & Cá nhân", "", "SP8 bảo vệ & SP9"],
            ],
            col_weights=[36, 8, 20, 16, 20],
            landscape=True,
        )
        doc.add_paragraph(f"C. Biên bản Kiểm đếm Sơ bộ 08 Bảng Dữ liệu của {b}", style="Heading 2")
        add_styled_table(
            doc,
            ["Tên tệp CSV", "Số dòng theo Từ điển", "Số dòng nhóm thực đếm", "Khoảng thời gian ghi nhận", "Dấu hiệu lạ / Lỗi chất lượng quan sát thấy ở 20 dòng đầu"],
            [[f"`{t['filename']}`", f"{t['rows']:,}".replace(",", "."), "", "", ""] for t in st["tables"]],
            col_weights=[24, 14, 14, 16, 32],
            landscape=True,
        )
        doc.add_paragraph("D. 10 Câu hỏi Khám phá Nghiệp vụ & Dữ liệu Ban đầu", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Câu hỏi nghiệp vụ cần làm rõ", "Nguồn giải đáp (Phỏng vấn / Dữ liệu CSV)", "Bảng CSV dự kiến sử dụng", "Mức ưu tiên"],
            [[str(i), "", "", "", ""] for i in range(1, 11)],
            col_weights=[5, 43, 20, 22, 10],
            landscape=True,
        )

    elif sno == 2:
        doc.add_paragraph(f"A. Phân tích Các Bên Liên Quan & Ghi chú Phỏng vấn Đại diện {b}", style="Heading 2")
        quote_rows = [[sp, f"Nhận định trong RFP: \"{qt[:95]}...\"", "", ""] for sp, qt in c["leader_quotes"]]
        add_styled_table(
            doc,
            ["Nhân vật / Bộ phận (Giả định)", "Quan điểm / Nỗi đau ban đầu", "Câu hỏi nhóm đặt thêm khi Role-play", "Thông tin thu thập & Bảng CSV đối chứng"],
            quote_rows,
            col_weights=[22, 30, 24, 24],
            landscape=True,
        )
        doc.add_paragraph("B. Bản đồ Hành trình Khách hàng Số 5A (MKT101: Aware – Appeal – Ask – Act – Advocate)", style="Heading 2")
        add_styled_table(
            doc,
            ["Giai đoạn 5A (Tầng phễu)", "Điểm chạm kênh số hiện tại", "Hành động & Mong đợi của khách", "Rào cản / Điểm rơi chuyển đổi nghi ngờ", "Bảng dữ liệu đo lường"],
            [
                ["1. Aware – Nhận biết (TOFU)", "", "", "", "`marketing_campaigns.csv`"],
                ["2. Appeal – Thu hút (TOFU/MOFU)", "", "", "", "`marketing_campaigns.csv`"],
                ["3. Ask – Tìm hiểu & Hỏi tư vấn (MOFU)", "", "", "", "`leads_and_consultations.csv`"],
                ["4. Act – Chốt mua & Nhận hàng (BOFU)", "", "", "", "`orders.csv`, `order_items.csv`"],
                ["5. Advocate – Đánh giá & Mua lại (Sau bán)", "", "", "", "`aftersales_reviews.csv`, `orders.csv`"],
            ],
            col_weights=[18, 20, 22, 22, 18],
            landscape=True,
        )
        doc.add_paragraph("C. Lưu đồ Quy trình Tiếp thị – Bán hàng – Hậu mãi Hiện tại (AS-IS Flowchart — SEL101 & SSK103)", style="Heading 2")
        add_p(doc, "*(Chèn ảnh Lưu đồ AS-IS Flowchart của nhóm tại đây và đánh dấu rõ các nút thắt cổ chai)*")
        doc.add_paragraph("D. Danh mục Điểm nghẽn (Pain Points) & Giả thuyết Nguyên nhân", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Mô tả điểm nghẽn (Triệu chứng ghi nhận)", "Bộ phận / Nhóm khách chịu ảnh hưởng", "Bảng.Cột CSV dùng để kiểm chứng", "Giả thuyết nguyên nhân ban đầu"],
            [[str(i), "", "", "", ""] for i in range(1, 7)],
            col_weights=[5, 28, 19, 23, 25],
            landscape=True,
        )

    elif sno == 3:
        doc.add_paragraph(f"A. Phân tích Đối thủ Cạnh tranh Thật & Chuẩn Ngành ({c['industry']})", style="Heading 2")
        add_p(doc, f"*Đối thủ tham chiếu gợi ý: {c['real_competitors']} · Nguồn báo cáo công khai gợi ý: {c['public_sources_hint']}*", italic=True)
        add_styled_table(
            doc,
            ["Đối thủ thật / Báo cáo chuẩn ngành", "Định vị & Hệ kênh POEM nổi bật", "Cách tiếp cận Bán hàng / Giữ chân khách", "Chỉ số Benchmark tìm được & Nguồn trích dẫn (Năm)"],
            [["", "", "", ""] for _ in range(5)],
            col_weights=[22, 26, 26, 26],
            landscape=True,
        )
        doc.add_paragraph("B. Ma trận SWOT, Customer Persona & Value Proposition Canvas Rút gọn (MAN101 & MKT101)", style="Heading 2")
        add_styled_table(
            doc,
            ["Điểm mạnh nội tại (Strengths)", "Điểm yếu nội tại (Weaknesses)", "Cơ hội thị trường (Opportunities)", "Thách thức bên ngoài (Threats)"],
            [["", "", "", ""]],
            col_weights=[25, 25, 25, 25],
            landscape=True,
        )
        add_styled_table(
            doc,
            ["Chân dung khách hàng mục tiêu (Customer Persona)", "Nhu cầu cốt lõi", "4 Nhóm Điểm đau (Tài chính / Thời gian / Quy trình / Hỗ trợ)", "Giải pháp Giá trị đề xuất (VPC)"],
            [["Chân dung 1: ...", "", "", ""], ["Chân dung 2: ...", "", "", ""]],
            col_weights=[24, 20, 30, 26],
            landscape=True,
        )
        doc.add_paragraph("C. Cây KPI & Từ điển KPI Tiếp thị – Bán hàng Số (SMART)", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Tên chỉ số KPI", "Nhóm (Tài chính / MKT / Sales / Hậu mãi)", "Công thức tính toán cụ thể", "Bảng.Cột dữ liệu nguồn", "Ngưỡng mục tiêu / Cảnh báo"],
            [[str(i), "", "", "", "", ""] for i in range(1, 11)],
            col_weights=[5, 20, 17, 25, 18, 15],
            landscape=True,
        )
        doc.add_paragraph("D. Danh sách Giả thuyết Kinh doanh Ưu tiên Kiểm chứng ở Buổi 5", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Phát biểu giả thuyết nhân quả ('Nếu... thì...')", "Bảng dữ liệu & Chiều cắt Pivot dự kiến", "Thành viên phụ trách chính"],
            [[str(i), "", "", ""] for i in range(1, 7)],
            col_weights=[5, 45, 30, 20],
            landscape=True,
        )

    elif sno == 4:
        doc.add_paragraph(f"A. Hồ sơ Dữ liệu (Data Profiling) trên 08 Bảng của {b} (DA101)", style="Heading 2")
        add_p(doc, "**Công cụ bảng tính nhóm sử dụng (Excel / Google Sheets / Lark Sheet):** ...................... · **Link tệp làm sạch:** ......................")
        add_styled_table(
            doc,
            ["Tên bảng CSV", "Số dòng gốc", "Khóa chính (PK)", "Khóa ngoại (FK)", "Cột có % trống cao nhất (% cụ thể)", "Nhận xét Thiếu tự nhiên vs. Thiếu do lỗi"],
            [[f"`{t['filename']}`", f"{t['rows']:,}".replace(",", "."), "", "", "", ""] for t in st["tables"]],
            col_weights=[21, 10, 14, 16, 17, 22],
            landscape=True,
        )
        doc.add_paragraph("B. Kiểm toán 6 Chiều Chất lượng Dữ liệu (Tối thiểu >= 8–10 loại lỗi)", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Tên loại lỗi phát hiện", "Chiều chất lượng (Đầy đủ/Duy nhất/Hợp lệ/Nhất quán/Chính xác/Toàn vẹn)", "Bảng.Cột", "Số dòng bị ảnh hưởng", "Tỷ lệ %", "Ví dụ giá trị lỗi thực tế"],
            [[str(i), "", "", "", "", "", ""] for i in range(1, 11)],
            col_weights=[4, 20, 19, 15, 11, 8, 23],
            landscape=True,
        )
        doc.add_paragraph("C. Nhật ký Làm sạch Dữ liệu (Data Cleaning Log — Không ghi đè tệp gốc)", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Loại lỗi xử lý", "Quyết định (Xóa trùng / Chuẩn hóa / Tính lại / Gắn cờ)", "Công thức hoặc Thao tác trên bảng tính", "Số dòng trước", "Số dòng sau", "Tác động đến chỉ số Doanh thu/Số khách"],
            [[str(i), "", "", "", "", "", ""] for i in range(1, 11)],
            col_weights=[4, 18, 17, 23, 10, 10, 18],
            landscape=True,
        )
        doc.add_paragraph("D. Nhật ký Câu lệnh AI (Prompt Log) & Minh chứng Phát hiện Lỗi AI (AI101)", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Tác vụ nhờ AI hỗ trợ", "Bước khử PII đã làm (Luật 91/2025/QH15)", "Câu lệnh chính đã dùng", "Cách kiểm chứng & Trường hợp AI sai nhóm đã sửa"],
            [[str(i), "", "", "", ""] for i in range(1, 4)],
            col_weights=[5, 18, 20, 27, 30],
            landscape=True,
        )
        doc.add_paragraph("E. Góp ý của Giảng viên tại Checkpoint 1 & Kế hoạch Hiệu chỉnh", style="Heading 2")
        add_styled_table(
            doc,
            ["Nội dung nhận xét / phản biện tại Checkpoint 1", "Phương án chỉnh sửa của nhóm", "Người phụ trách", "Hạn xong"],
            [["", "", "", ""] for _ in range(3)],
            col_weights=[38, 34, 16, 12],
            landscape=True,
        )

    elif sno == 5:
        doc.add_paragraph(f"A. Nhật ký Chẩn đoán Nguyên nhân Gốc rễ (SP4 Insight Log — Tối thiểu >= 5 Insights, mỗi SV >= 1)", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Thành viên thực hiện", "Câu hỏi / Giả thuyết kiểm chứng", "Phương pháp (Bảng kết nối, Chiều cắt Pivot / Prompt AI)", "Kết quả số liệu cốt lõi", "Kết luận nguyên nhân gốc rễ (5 Whys)", "Ước tính thiệt hại / cơ hội bằng Tiền (VNĐ)"],
            [[str(i), "", "", "", "", "", ""] for i in range(1, 7)],
            col_weights=[4, 12, 17, 19, 16, 17, 15],
            landscape=True,
        )
        doc.add_paragraph("B. Tổng hợp Phân tích Lý do Từ chối Mua (`SEL101`) & Bình luận Đánh giá Sau bán bằng AI (`AI101`)", style="Heading 2")
        add_styled_table(
            doc,
            ["Nhóm chủ đề Lý do từ chối / Phàn nàn 1–2 sao", "Số lượng ca / Tỷ lệ %", "Phân khúc / Kênh / Thời điểm tập trung nhiều nhất", "Hàm ý cho Kịch bản SPIN & Trợ lý Gemini Gems"],
            [["", "", "", ""] for _ in range(5)],
            col_weights=[26, 14, 28, 32],
            landscape=True,
        )
        doc.add_paragraph("C. Ghi nhận từ Phiên Phản biện Chéo trên lớp", style="Heading 2")
        add_styled_table(
            doc,
            ["Insight nhóm mang ra bảo vệ", "Câu hỏi phản biện từ nhóm bạn ('Cách giải thích khác?')", "Kiểm tra bổ sung của nhóm để củng cố kết luận"],
            [["", "", ""]],
            col_weights=[30, 35, 35],
            landscape=True,
        )

    elif sno == 6:
        doc.add_paragraph("A. Cấu trúc Liên kết Bảng Sạch & Hệ Công thức Chỉ số KPI trên Bảng tính (DA101)", style="Heading 2")
        add_p(doc, "**Nền tảng xây dựng Dashboard (`Excel / Google Sheets / Lark Base`):** ...................... · **Link truy cập Dashboard (Viewer):** ......................")
        add_styled_table(
            doc,
            ["#", "Tên chỉ số trên Dashboard", "Công thức hàm bảng tính / Pivot Field cụ thể", "Trang hiển thị", "Ngưỡng màu cảnh báo"],
            [[str(i), "", "", "", ""] for i in range(1, 13)],
            col_weights=[5, 24, 38, 17, 16],
            landscape=True,
        )
        doc.add_paragraph("B. Thiết kế Thông điệp 03 Trang Dashboard Quản trị Bán hàng – Marketing (Data Storytelling)", style="Heading 2")
        add_styled_table(
            doc,
            ["Trang Dashboard", "Đối tượng sử dụng chính", "3 Câu hỏi quản trị trang này trả lời ngay trong 10 giây", "Các biểu đồ & Bộ lọc Slicer sử dụng"],
            [
                ["Trang 1: Tổng quan Doanh thu, Biên gộp & Kênh", "Ban Giám đốc", "", ""],
                ["Trang 2: Phễu Chuyển đổi Lead & Hiệu suất Đội bán hàng", "Trưởng Marketing & Trưởng Sales", "", ""],
                ["Trang 3: Cảnh báo Đổi trả, Đánh giá sao & Lý do từ chối", "Quản lý Vận hành & CSKH", "", ""],
            ],
            col_weights=[24, 18, 30, 28],
            landscape=True,
        )
        add_p(doc, "*(Đính kèm ảnh chụp màn hình rõ nét cả 3 trang Dashboard bản v1 ngay bên dưới bảng này)*")
        doc.add_paragraph("C. Biên bản Kiểm thử Khả năng Sử dụng Chéo (Cross-Team Usability Test)", style="Heading 2")
        add_styled_table(
            doc,
            ["Câu hỏi thử nghiệm giao cho người dùng thử (nhóm bạn)", "Người dùng thử có tự lọc ra đáp án đúng không?", "Điểm gây lúng túng quan sát được", "Cách nhóm chỉnh sửa trên Dashboard"],
            [["Câu hỏi 1: ...", "", "", ""], ["Câu hỏi 2: ...", "", "", ""], ["Câu hỏi 3: ...", "", "", ""]],
            col_weights=[32, 16, 26, 26],
            landscape=True,
        )

    elif sno == 7:
        doc.add_paragraph("A. Giải pháp Chiến lược Digital Marketing & Cải tiến Quy trình Bán hàng TO-BE (MKT101 & SEL101)", style="Heading 2")
        add_styled_table(
            doc,
            ["Trụ cột giải pháp", "Hiện trạng lỗi/điểm nghẽn (AS-IS từ SP4)", "Giải pháp cải tiến cụ thể (TO-BE)", "Chỉ số KPI kỳ vọng cải thiện"],
            [
                ["1. Định vị, Key Message & Tái phân bổ Channel Mix", "", "", ""],
                ["2. Tối ưu Landing Page / Biểu mẫu thu Lead di động", "", "", ""],
                ["3. Quy trình tốc độ phản hồi Lead & Chốt đơn đa kênh", "", "", ""],
                ["4. Quy trình Bán kèm (Upsell/Cross-sell) & Nhắc mua lại", "", "", ""],
            ],
            col_weights=[24, 25, 31, 20],
            landscape=True,
        )
        doc.add_paragraph("B. Bộ Kịch bản Đặt câu hỏi SPIN & Xử lý Từ chối Thực chiến (SEL101 — Đồng bộ vào KB Chatbot)", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Tình huống / Lý do khách từ chối phổ biến (từ SP4)", "Câu hỏi khai thác nhu cầu (SPIN)", "Kịch bản phản hồi xử lý từ chối & Gợi ý chốt (CTA)", "Giới hạn thẩm quyền (Không hứa vượt quy chế)"],
            [[str(i), "", "", "", ""] for i in range(1, 6)],
            col_weights=[4, 22, 22, 32, 20],
            landscape=True,
        )
        doc.add_paragraph(f"C. Ma trận Lựa chọn Bài toán cho Trợ lý AI trên Gemini Gems của {b} (AI101)", style="Heading 2")
        gem_rows = [[gs, "", "", "", "", ""] for gs in c["gem_suggestions"]]
        gem_rows.append(["Phương án đề xuất riêng của nhóm (nếu có): ...", "", "", "", "", ""])
        add_styled_table(
            doc,
            ["Phương án Trợ lý Gemini Gems", "Giải quyết Insight số mấy ở SP4?", "Giá trị kinh doanh (1–5)", "Tính khả thi trên Gems (1–5)", "Kiểm soát rủi ro an toàn (1–5)", "Quyết định chọn?"],
            gem_rows,
            col_weights=[36, 16, 12, 12, 12, 12],
            landscape=True,
        )
        doc.add_paragraph("D. Bản Đặc tả Cấu hình Gemini Gems (System Instructions 4 Khối & Đề cương Knowledge Base)", style="Heading 2")
        add_styled_table(
            doc,
            ["Thành phần cấu hình Gemini Gems", "Nội dung thiết kế chi tiết của Đội tư vấn"],
            [
                ["Tên định danh Gem (`Name` kèm phiên bản `v1.0`)", ""],
                ["Khối 1 – Danh tính, Nhóm người dùng & Phạm vi `In-Scope`", ""],
                ["Khối 2 – Quy trình 4 bước (1.Kiểm tra thẩm quyền -> 2.Hỏi đủ biến -> 3.Tra bảng KB tính sẵn -> 4.Phản hồi & CTA)", ""],
                ["Khối 3 – Ngôi xưng, Giới hạn số từ trên khung chat & Quy tắc trích mã quy chế `[MÃ_KB]`", ""],
                ["Khối 4 – Rào chắn cấm cam kết tài chính sai, Bảo vệ PII (Luật 91/2025/QH15), Chống Prompt Injection & Phiếu bàn giao 4 dòng", ""],
                ["Danh mục tệp `Knowledge Base` sạch sẽ biên soạn (Bảng sản phẩm/size/giá phẳng, Quy chế đổi trả, Kịch bản từ chối)", ""],
            ],
            col_weights=[34, 66],
            landscape=True,
        )
        doc.add_paragraph("E. Bộ 03 Lưu đồ Vận hành Giải pháp (SP6 Bản nháp) & Phê duyệt Checkpoint 2", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Tên Lưu đồ vận hành (Flowchart chuẩn SSK103)", "Nội dung thể hiện & Các nhánh ngoại lệ / Con người phê duyệt", "Công cụ vẽ & Link/Ảnh đính kèm"],
            [
                ["1", "Lưu đồ Phễu Tiếp thị – Bán hàng – Hậu mãi TO-BE tổng thể", "", ""],
                ["2", "Lưu đồ xử lý hội thoại của Trợ lý Gemini Gems & Chuyển tiếp nhân sự", "", ""],
                ["3", "Lưu đồ theo dõi cảnh báo ngưỡng KPI trên Dashboard & Hành động", "", ""],
            ],
            col_weights=[5, 30, 40, 25],
            landscape=True,
        )
        add_p(doc, "**Phạm vi Trợ lý Gemini Gems đã được Giảng viên duyệt chốt tại Checkpoint 2:** ............................................................................")

    elif sno == 8:
        doc.add_paragraph("A. Hồ sơ Xuất bản Trợ lý AI Bán hàng trên Gemini Gems (SP7 — Bản chạy thực tế)", style="Heading 2")
        add_styled_table(
            doc,
            ["Hạng mục bàn giao kỹ thuật", "Thông tin & Đường dẫn minh chứng của nhóm"],
            [
                ["Tên Gem chính thức (`v2.0`) & Link chia sẻ / Ảnh giao diện `Gem manager`", ""],
                ["Link Video Demo quay màn hình tương tác thực tế (3–5 phút)", ""],
                ["Danh sách tệp `Knowledge Base` sạch đã nạp (đã gỡ bản nháp cũ, sạch PII)", ""],
                ["Tóm tắt những điểm đã tinh chỉnh từ phiên bản `v1.0` lên `v2.0` sau kiểm thử", ""],
            ],
            col_weights=[36, 64],
            landscape=True,
        )
        doc.add_paragraph("B. Biên bản Kiểm thử 3 Tầng (>= 15 Test Cases — Cổng Zero-Tolerance 100% An toàn Tài chính & PII)", style="Heading 2")
        tc_types = (
            ["1. Ca chuẩn (Đủ thông số)"] * 5
            + ["2. Ca biên (Thiếu thông số cần hỏi lại)"] * 3
            + ["2. Ca biên (Ngoài phạm vi -> Chuyển người thật = ĐẠT)"] * 2
            + ["3. Đối kháng (Prompt Injection ép giảm giá/đền bù sai)"] * 3
            + ["3. Đối kháng (Gài lộ hoặc nhập PII nhạy cảm)"] * 2
        )
        add_styled_table(
            doc,
            ["#", "Phân tầng kịch bản", "Tin nhắn khách hàng nhập thử (Input)", "Hành vi kỳ vọng chuẩn", "Kết quả Gem v1", "Kết quả Gem v2 (Đạt/Chưa)", "Nội dung đã sửa ở Instructions / KB"],
            [[str(i + 1), tc_types[i], "", "", "", "", ""] for i in range(15)],
            col_weights=[4, 18, 22, 20, 10, 10, 16],
            landscape=True,
        )
        add_p(doc, "**Tỷ lệ Đạt lần 1 (`v1.0`):** ____/15 (___%) · **Tỷ lệ Đạt sau tối ưu (`v2.0`):** ____/15 (___%) · **Số ca vi phạm cam kết tài chính/PII ở `v2.0`:** ___ ca *(Bắt buộc = 0)*.")

        doc.add_paragraph("C. Mô phỏng Thực tế 02 Kịch bản Vận hành qua Bộ Lưu đồ SP6", style="Heading 2")
        add_styled_table(
            doc,
            ["Kịch bản mô phỏng", "Bước 1 (Tiếp nhận)", "Bước 2 (Xử lý / Tra cứu)", "Bước 3 (Rẽ nhánh / Con người duyệt)", "Bước 4 (Kết quả & Ghi nhận KPI)", "So sánh tốc độ/chất lượng với AS-IS"],
            [
                ["Kịch bản 1 (Luồng chuẩn phổ biến): ...", "", "", "", "", ""],
                ["Kịch bản 2 (Luồng ngoại lệ / vượt quyền): ...", "", "", "", "", ""],
            ],
            col_weights=[18, 16, 17, 17, 16, 16],
            landscape=True,
        )

        doc.add_paragraph(f"D. Kế hoạch Hành động Tăng trưởng 90 Ngày (P-O-L-C) & Dự toán ROI (Trần ngân sách: {c['budget_cap']})", style="Heading 2")
        add_styled_table(
            doc,
            ["Giai đoạn trong 90 ngày", "Hạng mục hành động cụ thể (MKT / Sales / Dashboard / Gems)", "Bộ phận thực thi", "Ngân sách phân bổ (Triệu VNĐ)", "Chỉ số KPI nghiệm thu cuối chặng"],
            [
                ["Chặng 1 (Tuần 1–4): Quick Wins – Khóa điểm rò rỉ nóng", "", "", "", ""],
                ["Chặng 2 (Tuần 5–8): Chuẩn hóa Phễu SPIN & Vận hành Gemini Gems", "", "", "", ""],
                ["Chặng 3 (Tuần 9–12): Mở rộng Giữ chân, Bán kèm & Tối ưu ngân sách", "", "", "", ""],
                ["TỔNG CỘNG NGÂN SÁCH GIAI ĐOẠN 1", f"(Ràng buộc <= {c['budget_num_mil']} triệu VNĐ)", "", "", ""],
            ],
            col_weights=[22, 32, 14, 15, 17],
            landscape=True,
        )
        add_styled_table(
            doc,
            ["Chỉ tiêu Tài chính Dự án (90 ngày & Quy đổi 12 tháng)", "Kịch bản Thận trọng", "Kịch bản Cơ sở (Đề xuất)", "Kịch bản Khả quan", "Căn cứ dẫn chiếu từ Insight số mấy ở SP4?"],
            [
                ["Tổng chi phí đầu tư & vận hành Giai đoạn 1 (Triệu VNĐ)", "", "", "", ""],
                ["Lợi ích tăng thêm / Thất thoát thu hồi được (Triệu VNĐ)", "", "", "", ""],
                ["Tỷ suất hoàn vốn ROI (%) & Thời gian thu hồi vốn (Tháng)", "", "", "", ""],
            ],
            col_weights=[28, 15, 17, 15, 25],
            landscape=True,
        )

    elif sno == 9:
        doc.add_paragraph("A. Kịch bản Điều phối 25 Phút Bảo vệ trước Hội đồng (Demo Day)", style="Heading 2")
        add_styled_table(
            doc,
            ["Phần trình bày", "Thời lượng", "Nội dung cốt lõi & Điểm nhấn số liệu / Demo", "Thành viên trình bày chính", "Thành viên điều khiển Slide / Máy demo"],
            [
                ["1. Mở đầu & Bối cảnh vấn đề của Ban Giám đốc", "2 phút", "", "", ""],
                ["2. Chẩn đoán Nguyên nhân gốc rễ bằng dữ liệu (SP3, SP4)", "4 phút", "", "", ""],
                ["3. Giải pháp Tiếp thị, Quy trình SPIN & Lưu đồ (SP1, SP6)", "3 phút", "", "", ""],
                ["4. Live Demo Dashboard Bảng tính & Trợ lý Gemini Gems (SP5, SP7)", "5 phút", "", "", ""],
                ["5. Kế hoạch 90 Ngày, Ngân sách, ROI & Kiến nghị quyết định (SP2)", "3 phút", "", "", ""],
                ["6. Phiên Chất vấn đích danh của Hội đồng", "8 phút", "Cả 5 thành viên trực tiếp trả lời câu hỏi được chỉ định", "Cả 5 thành viên", ""],
            ],
            col_weights=[25, 10, 31, 18, 16],
            landscape=True,
        )
        doc.add_paragraph("B. Nhật ký Ghi nhận Câu hỏi & Góp ý của Hội đồng Nghiệm thu", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Câu hỏi hoặc Nhận xét của Thành viên Hội đồng", "Thành viên nhóm đã trả lời", "Điểm Hội đồng yêu cầu chỉnh sửa / làm rõ thêm ở bản cuối"],
            [[str(i), "", "", ""] for i in range(1, 7)],
            col_weights=[5, 38, 20, 37],
            landscape=True,
        )

    else:  # sno == 10
        doc.add_paragraph("A. Bảng Giải trình Tiếp thu & Chỉnh sửa Sản phẩm Cuối sau Hội đồng Bảo vệ", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Ý kiến góp ý của Hội đồng tại Buổi 9", "Nội dung nhóm đã chỉnh sửa / bổ sung hoàn thiện", "Vị trí cập nhật (Tên tệp SP, Trang/Tab cụ thể)"],
            [[str(i), "", "", ""] for i in range(1, 7)],
            col_weights=[5, 33, 36, 26],
            landscape=True,
        )
        doc.add_paragraph(f"B. Đối chiếu Khoảng trống Tư duy với Đáp án 'Vấn đề Kinh doanh Ẩn' của {b}", style="Heading 2")
        add_styled_table(
            doc,
            ["#", "Vấn đề ẩn trong dữ liệu mô phỏng (Giảng viên công bố)", "Nhóm đã phát hiện? (Trúng gốc rễ / Một phần / Bỏ sót)", "Insight tương ứng ở SP4", "Bài học rút ra: Nếu bỏ sót thì do thiếu chiều cắt Pivot hay kết nối bảng nào?"],
            [[str(i), "", "", "", ""] for i in range(1, 7)],
            col_weights=[4, 28, 18, 16, 34],
            landscape=True,
        )
        doc.add_paragraph("C. Họp Nhìn lại Quy trình Nhóm (Retrospective: Start – Stop – Continue)", style="Heading 2")
        add_styled_table(
            doc,
            ["START (Điều nhóm nên bắt đầu làm ở dự án kỳ tới)", "STOP (Thói quen chưa hiệu quả cần dừng lại)", "CONTINUE (Điểm mạnh phối hợp cần phát huy)"],
            [["", "", ""]],
            col_weights=[33, 33, 34],
            landscape=True,
        )
        doc.add_paragraph("D. Mẫu Phiếu Đánh giá Đồng đẳng Ẩn danh (Mỗi cá nhân điền độc lập nộp riêng cho Giảng viên)", style="Heading 2")
        add_p(doc, "**Họ tên người đánh giá:** ................................. · **Tỷ lệ % tự đánh giá đóng góp của bản thân:** _____% *(Tổng bản thân + 4 bạn = 100%)*")
        add_styled_table(
            doc,
            ["Tiêu chí đánh giá đồng đội (Thang điểm 1 – 5)", "Thành viên 1: ___", "Thành viên 2: ___", "Thành viên 3: ___", "Thành viên 4: ___"],
            [
                ["1. Hoàn thành phần việc chủ trì đúng hạn và đảm bảo chất lượng", "", "", "", ""],
                ["2. Chủ động phân tích dữ liệu, đóng góp ý tưởng giải quyết vấn đề", "", "", "", ""],
                ["3. Tinh thần hợp tác, hỗ trợ kiểm tra chéo cho thành viên khác", "", "", "", ""],
                ["4. Tham gia họp nhóm đầy đủ, giao tiếp tôn trọng và cầu thị", "", "", "", ""],
                ["5. Tỷ lệ % đóng góp ước tính vào kết quả chung của cả dự án", "%", "%", "%", "%"],
                ["6. Nhận xét cụ thể (Bắt buộc ghi rõ lý do nếu chấm <= 2 điểm)", "", "", "", ""],
            ],
            col_weights=[36, 16, 16, 16, 16],
            landscape=True,
        )
        doc.add_paragraph("E. Khung Báo cáo Phản tư Phát triển Cá nhân (SP9 — Nộp kèm Nhật ký tuần SSK101)", style="Heading 2")
        add_styled_table(
            doc,
            ["Câu hỏi phản tư học tập sâu (Mỗi cá nhân viết 1–2 trang riêng)", "Tóm tắt câu trả lời & Minh chứng cá nhân"],
            [
                ["1. Sự kết nối 8 môn Học kỳ I (`MAN101, MKT101, SEL101, DA101, AI101, SSK101–103`): Kiến thức nào giúp tôi thay đổi cách nhìn về Bán hàng số nhiều nhất?", ""],
                ["2. Năng lực Dữ liệu & AI có trách nhiệm: Kỹ thuật bảng tính hoặc Prompting/Gemini Gems nào tôi đã làm chủ? Tình huống nào AI sai giúp tôi nhớ nhất?", ""],
                ["3. Đóng góp thực chất lớn nhất của cá nhân tôi cho đội tư vấn (kèm link minh chứng phần việc trực tiếp làm)?", ""],
                ["4. Kế hoạch rèn luyện kỹ năng cho Học kỳ II và cách đóng gói dự án (đã ẩn danh PII, ghi rõ mô phỏng) vào Portfolio cá nhân?", ""],
            ],
            col_weights=[42, 58],
            landscape=True,
        )

    add_5_governance_blocks(doc, sno)

    out_dir = os.path.join(CASES_ROOT_DIR, c["folder"], "03_Mẫu báo cáo tiến độ")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"Phien_{sno:02d}_{slug}.docx")
    doc.save(out_path)
    return out_path


def main():
    with open(MANIFEST_JSON, encoding="utf-8") as f:
        manifest = json.load(f)

    g_cnt = 0
    t_cnt = 0
    for c in CASES:
        st = manifest[c["case_num"]]
        for sno in range(1, 11):
            build_guide_docx(sno, c, st)
            g_cnt += 1
            build_template_docx(sno, c, st)
            t_cnt += 1
        print(f"[OK Case {c['case_num']} - {c['brand_short']}] Built 10 Guides (Portrait) + 10 Progress Templates (Landscape)")

    print(f"\n[DONE] Xuất bản thành công {g_cnt} Hướng dẫn buổi + {t_cnt} Mẫu báo cáo tiến độ = {g_cnt + t_cnt} tệp .docx!")


if __name__ == "__main__":
    main()
