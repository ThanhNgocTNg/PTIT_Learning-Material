# -*- coding: utf-8 -*-
"""
prj101_master_spec.py
================================================================================
Đặc tả Kiến trúc Tổng thể Học phần Dự án Cuối Học kỳ I — QTKD K26:
  Mã môn: PRJ101 - Dự án kinh doanh số 1 (Bán hàng số)
  Thời lượng: 10 phiên làm việc (10 buổi)
  Tích hợp chuẩn xác 100% kiến thức 8 môn Học kỳ I K26 (ZERO Scope Leakage):
    1. SSK101 - Kỹ năng Học tập chủ động & Phát triển bản thân
    2. SSK102 - Tin học ứng dụng (Docs/Word, Sheets/Excel/Lark, Slides, Cộng tác số)
    3. SSK103 - Tư duy phân tích (Issue Tree/MECE, Lưu đồ Flowchart, 5 Whys/Fishbone)
    4. MAN101 - Quản trị học (PESTEL/SWOT, P-O-L-C, Mục tiêu SMART/KPI, Kiểm soát)
    5. MKT101 - Digital Marketing (POEM, STP, Persona, Journey 5A, TOFU-MOFU-BOFU,
                VPC, Định vị & Key Message, Channel Mix, Content/Landing Page, CTR/CR/CPL/CAC/ROAS)
    6. SEL101 - Kỹ năng bán hàng thực chiến (Phễu bán hàng B2C/O2O/B2B, phân loại Lead,
                tiếp cận & khai thác nhu cầu SPIN, xử lý từ chối, chốt sale, chăm sóc & mua lại)
    7. DA101  - Data Analyst Foundation (Tổ chức & làm sạch dữ liệu trên Excel/Google Sheets/Lark,
                XLOOKUP/VLOOKUP, SUMIFS/COUNTIFS/AVERAGEIFS, Pivot Table, Dashboard & Data Storytelling)
    8. AI101  - AI Foundation (Human-in-the-Loop, Bảo mật PII Luật 91/2025/QH15, Prompting RCTCO,
                Few-shot, Chain-of-Thought, Prompt Chaining, Gemini Gems Instructions 4 khối + KB + 15 Test Cases)
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

BASE_DIR = str(REPO_ROOT)
OUTPUT_COURSE_DIR = os.path.join(
    BASE_DIR,
    "Học liệu đầu ra",
    "QTKD K26",
    "PRJ101 - Dự án kinh doanh số 1 (Bán hàng số)",
)
TEACHER_DIR = os.path.join(OUTPUT_COURSE_DIR, "Giảng viên")
CASES_ROOT_DIR = os.path.join(OUTPUT_COURSE_DIR, "Bộ đề theo ngành")
MANIFEST_JSON = os.path.join(BASE_DIR, "scripts", "by_course", "prj101", "prj101_dataset_stats.json")

COURSE_CODE = "PRJ101"
COURSE_NAME = "Dự án kinh doanh số 1 (Bán hàng số)"
COURSE_SUBTITLE = "Dự án Chẩn đoán Hiệu suất Tiếp thị – Bán hàng Số và Thiết kế Giải pháp Tăng trưởng Chuyển đổi"

# 8 Học phần tích hợp đúng chuẩn Học kỳ I K26
SEMESTER_1_COURSES = [
    ("MAN101", "Quản trị học", "Phân tích môi trường & SWOT, lập kế hoạch P-O-L-C, mục tiêu SMART, cây KPI, phân bổ nguồn lực & kiểm soát thực thi."),
    ("MKT101", "Digital Marketing", "Hệ sinh thái POEM, Digital Marketing Audit, STP, Customer Persona, Hành trình 5A (TOFU-MOFU-BOFU), VPC, Định vị & Key Message, Channel Mix, Landing Page & đo lường CTR/CR/CPL/CAC/ROAS."),
    ("SEL101", "Kỹ năng bán hàng thực chiến", "Phễu bán hàng đa kênh, phân loại Lead, kịch bản khai thác nhu cầu (SPIN), kỹ thuật xử lý từ chối (Objection Handling), chốt đơn, Upsell/Cross-sell & chăm sóc giữ chân sau bán."),
    ("DA101", "Data Analyst Foundation", "Tổ chức & làm sạch dữ liệu bảng trên Excel / Google Sheets / Lark Sheet, nối bảng XLOOKUP/VLOOKUP, hàm SUMIFS/COUNTIFS/AVERAGEIFS, Pivot Table, biểu đồ Dashboard & Data Storytelling."),
    ("AI101", "AI Foundation", "Nguyên tắc Human-in-the-Loop, giả danh/ẩn danh hóa PII (Luật 91/2025/QH15), Prompting RCTCO, Few-shot, Chain-of-Thought, Prompt Chaining và xây dựng – kiểm thử AI Chatbot bán hàng trên Gemini Gems."),
    ("SSK103", "Tư duy phân tích", "Cây vấn đề MECE, sơ đồ tư duy Mindmap, vẽ Lưu đồ quy trình (Flowchart), phân biệt triệu chứng với nguyên nhân gốc rễ (5 Whys / Fishbone) và lập luận bằng bằng chứng."),
    ("SSK102", "Tin học ứng dụng", "Trình bày báo cáo tư vấn chuyên nghiệp, quản trị bảng tính cộng tác đám mây, thiết kế slide thuyết trình trực quan và làm việc nhóm trực tuyến."),
    ("SSK101", "Kỹ năng Học tập chủ động & Phát triển bản thân", "Thiết lập mục tiêu học tập cá nhân, quản lý thời gian dự án 10 tuần, ghi nhật ký tự học hằng tuần và viết báo cáo phản tư phát triển năng lực."),
]

# 5 Vai trò chuẩn trong nhóm 5 sinh viên (Khớp 100% năng lực Kỳ I)
TEAM_ROLES = [
    {
        "id": 1,
        "title": "Trưởng nhóm & Quản trị Kế hoạch Kinh doanh (Team Lead / Management)",
        "short": "Team Lead",
        "lead_sp": "Chủ trì SP2, điều phối SP8",
        "courses": "MAN101, SSK101, SSK102, SSK103",
        "duties": "Lập kế hoạch P-O-L-C & điều phối tiến độ nhóm; dẫn dắt phân tích môi trường, đối thủ, SWOT, mục tiêu SMART & Cây KPI doanh thu – chi phí; lập Kế hoạch hành động 90 ngày, dự toán ngân sách – hiệu quả (ROI) và dẫn dắt mạch thuyết trình Hội đồng.",
    },
    {
        "id": 2,
        "title": "Chuyên viên Chiến lược Digital Marketing (Digital Marketing Specialist)",
        "short": "Marketing",
        "lead_sp": "Đồng chủ trì SP1 & SP6",
        "courses": "MKT101, SSK103",
        "duties": "Thực hiện Digital Marketing Audit (POEM), nghiên cứu kênh đối thủ, xây dựng STP, Customer Persona, Bản đồ hành trình khách hàng 5A (TOFU–MOFU–BOFU), Value Proposition Canvas, Tuyên ngôn định vị & Key Message; thiết kế kế hoạch tối ưu Channel Mix, Content & Landing Page.",
    },
    {
        "id": 3,
        "title": "Chuyên viên Quy trình & Kỹ năng Bán hàng Số (Digital Sales & CRM Specialist)",
        "short": "Sales",
        "lead_sp": "Chủ trì SP1, đồng chủ trì SP6",
        "courses": "SEL101, SSK103",
        "duties": "Phỏng vấn khảo sát nghiệp vụ, vẽ Lưu đồ quy trình tiếp cận – tư vấn – chốt đơn – chăm sóc sau bán hiện tại (AS-IS Flowchart) và cải tiến (TO-BE Flowchart); phân tích lý do từ chối mua/rơi phễu; biên soạn Bộ kịch bản đặt câu hỏi SPIN, xử lý từ chối & chăm sóc mua lại cho đội ngũ bán hàng và Chatbot.",
    },
    {
        "id": 4,
        "title": "Chuyên viên Phân tích Dữ liệu & Dashboard (Data Analyst)",
        "short": "Data",
        "lead_sp": "Chủ trì SP3 & SP5, đồng chủ trì SP4",
        "courses": "DA101, SSK102, SSK103",
        "duties": "Kiểm toán 6 chiều chất lượng dữ liệu & làm sạch 8 bảng CSV trên Excel / Google Sheets / Lark Sheet; ghi Data Cleaning Log; liên kết bảng bằng XLOOKUP/VLOOKUP, phân tích Pivot Table đa chiều tìm nguyên nhân gốc rễ; thiết kế Dashboard Bán hàng & Marketing 3 trang tính và dẫn dắt Data Storytelling.",
    },
    {
        "id": 5,
        "title": "Chuyên viên Ứng dụng AI & Chatbot Bán hàng (AI & Gemini Gems Specialist)",
        "short": "AI Gems",
        "lead_sp": "Chủ trì SP7, đồng chủ trì SP4 & SP6",
        "courses": "AI101, SEL101, MKT101",
        "duties": "Kiểm soát quy trình giả danh/ẩn danh hóa PII (Luật 91/2025/QH15) và Nhật ký câu lệnh (Prompt Log); dùng kỹ thuật Few-shot, Chain-of-Thought, Prompt Chaining phân loại bình luận/tin nhắn khách hàng; thiết kế System Instructions 4 khối, làm sạch Knowledge Base và xây dựng – kiểm thử >= 15 kịch bản trên Gemini Gems.",
    },
]

# Chuỗi 9 Sản phẩm Bàn giao (SP1 - SP9) chuẩn Kỳ I
DELIVERABLES_SP = [
    ("SP1", "Hồ sơ Hiện trạng Phễu Tiếp thị – Bán hàng & Hành trình Khách hàng (AS-IS)", "5%", "Buổi 2 (nháp trước Buổi 4; bản cuối trước Buổi 9)", "Sales chủ trì, Marketing đồng chủ trì", "Sơ đồ các bên liên quan, Bản đồ hành trình khách hàng số 5A, Lưu đồ quy trình Tiếp thị – Bán hàng – CSKH hiện tại (AS-IS Flowchart) và Bảng điểm nghẽn (Pain Points) ánh xạ vào bảng CSV kiểm chứng."),
    ("SP2", "Nghiên cứu Thị trường, Chân dung Khách hàng, Cây KPI & Kế hoạch Tăng trưởng 90 Ngày", "7%", "Buổi 3 & Buổi 8 (nháp trước Buổi 4; bản cuối trước Buổi 9)", "Team Lead chủ trì", "Bảng phân tích 3–5 đối thủ thật & Benchmark >= 5 chỉ số ngành (có nguồn), SWOT, Customer Persona & VPC rút gọn, Cây KPI & Từ điển 8–12 KPI SMART, Kế hoạch hành động 90 ngày (P-O-L-C) và Dự toán Chi phí – Lợi ích / ROI 3 kịch bản."),
    ("SP3", "Báo cáo Kiểm toán Chất lượng, Làm sạch Dữ liệu & Nhật ký Prompt AI", "6%", "Cuối Buổi 4 (Checkpoint 1)", "Data chủ trì, AI Gems hỗ trợ", "Bộ dữ liệu sạch lưu trên các tab/tệp riêng (không ghi đè gốc), Bảng kiểm toán >= 8–10 loại lỗi theo 6 chiều chất lượng, Data Cleaning Log (trước/sau & tác động số liệu) và Prompt Log minh bạch (có ít nhất 1 tình huống AI sai đã phát hiện & sửa)."),
    ("SP4", "Nhật ký Chẩn đoán Nguyên nhân Gốc rễ Hiệu suất Bán hàng Số (Insight Log)", "9%", "Trước Buổi 7 (Checkpoint 2)", "Data & AI Gems đồng chủ trì (mỗi SV >= 1 insight)", "Tối thiểu >= 5 Insights từ phân tích liên bảng (Pivot Table, Phễu TOFU-MOFU-BOFU, Pareto, Trước/Sau sự kiện, Phân tích tin nhắn/đánh giá bằng AI); ít nhất >= 3 nguyên nhân gốc rễ (5 Whys) có định lượng thất thoát/cơ hội bằng tiền (VNĐ)."),
    ("SP5", "Hệ thống Bảng Tổng hợp Pivot & Dashboard Quản trị Bán hàng – Marketing", "7%", "Buổi 6 (v1 trước Buổi 7; bản cuối trước Buổi 9)", "Data chủ trì", "Sơ đồ liên kết bảng (XLOOKUP/Data Model trên Excel, Google Sheets hoặc Lark Base), Bảng định nghĩa công thức KPI và Dashboard trực quan 3 trang (Tổng quan Điều hành, Phân tích Phễu Kênh & Đội bán hàng, Cảnh báo Vận hành) có bộ lọc tương tác."),
    ("SP6", "Kế hoạch Giải pháp Tiếp thị – Bán hàng Cải tiến (TO-BE) & Bộ Lưu đồ Vận hành", "5%", "Buổi 7 & Buổi 8 (nháp Buổi 7; bản cuối trước Buổi 9)", "Marketing & Sales đồng chủ trì", "Định vị & Key Message, Kế hoạch tối ưu Channel Mix/Content/Landing Page, Bộ kịch bản SPIN & Xử lý từ chối chuẩn SEL101, và Bộ 3 Lưu đồ vận hành giải pháp (Lưu đồ Phễu TO-BE, Lưu đồ xử lý hội thoại Chatbot có nhánh chuyển người thật, Lưu đồ cảnh báo KPI) kèm mô phỏng >= 2 kịch bản."),
    ("SP7", "Trợ lý AI Tư vấn Bán hàng & Xử lý Từ chối trên Gemini Gems", "6%", "Buổi 8 (bản cuối trước Buổi 9)", "AI Gems chủ trì, Sales đồng thiết kế KB", "Trợ lý Gemini Gems hoạt động thực tế giải quyết đúng điểm nghẽn ở SP4: văn bản System Instructions 4 khối, tệp Knowledge Base sạch (sản phẩm, chính sách, kịch bản xử lý từ chối), biên bản kiểm thử >= 15 Test Cases 3 tầng (đạt 100% nhóm đối kháng tài chính & PII) và video demo 3–5 phút."),
    ("SP8", "Báo cáo Tư vấn Tổng hợp, Slide Data Storytelling & Bảo vệ Demo Day", "15%", "Nộp trước Buổi 9 hai ngày; Bảo vệ tại Buổi 9", "Team Lead điều phối, cả nhóm trình bày", "Báo cáo tổng hợp gửi Ban Giám đốc (12–18 trang), bộ Slide thuyết trình mạch Vấn đề – Bằng chứng dữ liệu – Giải pháp Marketing/Sales/Chatbot – Kế hoạch 90 ngày & ROI, Live Demo trên lớp và trả lời chất vấn Hội đồng."),
    ("SP9", "Hồ sơ Học tập Chủ động, Nhật ký Tuần & Phản tư Phát triển Cá nhân", "8% (cá nhân)", "Buổi 10", "Từng cá nhân thực hiện độc lập", "Nhật ký học tập chủ động qua các tuần (theo khung SSK101), bài thu hoạch phản tư sâu về năng lực liên môn đã tích lũy, đóng góp thực tế và định hướng đóng gói dự án (đã ẩn danh PII) vào Portfolio cá nhân."),
]

# Lộ trình 10 Buổi Học chuẩn PRJ101
TEN_SESSIONS_PLAN = [
    (1, "KHỞI ĐỘNG DỰ ÁN, NHẬN HỒ SƠ RFP & THIẾT LẬP TEAM CHARTER", "MAN101, SSK101, SSK102", "Phân nhóm 5 vai trò, nhận RFP & 8 bảng CSV, khám phá sơ bộ trên Sheets/Excel, ký Team Charter & kế hoạch P-O-L-C."),
    (2, "KHẢO SÁT HIỆN TRẠNG PHỄU TIẾP THỊ – BÁN HÀNG & HÀNH TRÌNH KHÁCH HÀNG (AS-IS)", "SEL101, MKT101, SSK103", "Phỏng vấn Role-play doanh nghiệp, vẽ Hành trình khách hàng 5A, Lưu đồ AS-IS Flowchart & bảng Pain Points gắn bảng CSV."),
    (3, "PHÂN TÍCH THỊ TRƯỜNG, CHÂN DUNG KHÁCH HÀNG & HỆ THỐNG CÂY KPI BÁN HÀNG SỐ", "MAN101, MKT101, SSK103", "Nghiên cứu 3–5 đối thủ thật & Benchmark >= 5 chỉ số ngành, SWOT, Customer Persona & VPC, mục tiêu SMART, Cây KPI & 5–8 giả thuyết."),
    (4, "KIỂM TOÁN CHẤT LƯỢNG & LÀM SẠCH DỮ LIỆU BÁN HÀNG ĐA KÊNH · CHECKPOINT 1", "DA101, AI101, SSK102", "Kiểm toán 6 chiều Data Quality (>= 8–10 loại lỗi), làm sạch trên Sheets/Excel không ghi đè gốc, khử PII, ghi Cleaning Log & Prompt Log. Bảo vệ CP1."),
    (5, "PHÂN TÍCH CHẨN ĐOÁN ĐIỂM RƠI CHUYỂN ĐỔI & NGUYÊN NHÂN GỐC RỄ", "DA101, SSK103, MKT101, SEL101, AI101", "Nối bảng XLOOKUP, Pivot Table đa chiều, Phễu chuyển đổi, Pareto, Trước/Sau sự kiện, dùng Gemini phân nhóm phản hồi khách hàng. Xuất Insight Log >= 5 insights."),
    (6, "TỔ CHỨC MÔ HÌNH BẢNG TÍNH & THIẾT KẾ DASHBOARD BÁN HÀNG – MARKETING", "DA101, SSK102, MAN101", "Liên kết bảng sạch, tính hệ chỉ số KPI, dựng Dashboard 3 trang trên Excel / Google Sheets / Lark Base có bộ lọc tương tác & Usability Test chéo."),
    (7, "THIẾT KẾ GIẢI PHÁP TĂNG TRƯỞNG BÁN HÀNG SỐ (TO-BE) & ĐẶC TẢ GEMINI GEMS · CHECKPOINT 2", "MKT101, SEL101, AI101, SSK103", "Định vị & Key Message, tối ưu Channel Mix/Landing Page, kịch bản SPIN & Xử lý từ chối, vẽ 3 Lưu đồ SP6 và đặc tả Instructions 4 khối cho Gemini Gems. Bảo vệ CP2."),
    (8, "XÂY DỰNG & KIỂM THỬ CHATBOT GEMINI GEMS, KẾ HOẠCH 90 NGÀY & DỰ TOÁN ROI", "AI101, MAN101, MKT101, SEL101", "Nạp Knowledge Base sạch lên Gemini Gems, kiểm thử >= 15 Test Cases 3 tầng (100% đối kháng an toàn), mô phỏng 2 kịch bản SP6, lập Kế hoạch 90 ngày & ROI. Tổng duyệt."),
    (9, "BẢO VỆ ĐỀ XUẤT TƯ VẤN TRƯỚC HỘI ĐỒNG NGHIỆM THU (DEMO DAY)", "SSK102, SEL101 & toàn bộ 8 môn Kỳ I", "Trình bày 12 phút Data Storytelling + 5 phút Live Demo Dashboard & Gemini Gems + 8 phút chất vấn đích danh từng thành viên. Bình chọn chéo."),
    (10, "TỔNG KẾT, CÔNG BỐ VẤN ĐỀ KINH DOANH ẨN, ĐÁNH GIÁ ĐỒNG ĐẲNG & PHẢN TƯ", "SSK101, MAN101", "Công bố đáp án vấn đề ẩn của 8 doanh nghiệp, đối chiếu khoảng trống tư duy, họp Retrospective, chấm đồng đẳng ẩn danh & nộp Hồ sơ phản tư cá nhân SP9."),
]


# ==============================================================================
# ĐẶC TẢ CHI TIẾT 8 BỘ ĐỀ THEO NGÀNH (DOANH NGHIỆP THẬT - TÌNH HUỐNG & DATA GIẢ ĐỊNH)
# Quy mô dữ liệu chuẩn Học kỳ I (45.000 - 75.000 dòng / bộ đề, 8 bảng quan hệ,
# bảng lớn nhất ~18.000 - 24.000 dòng -> mở mượt trực tiếp trên Google Sheets & Excel!)
# Giai đoạn dữ liệu thống nhất: 01/01/2024 – 31/12/2025 (24 tháng trọn vẹn)
# ==============================================================================
CASES = [
    # --------------------------------------------------------------------------
    # CASE 01: COOLMATE (THỜI TRANG NAM D2C & BÁN HÀNG ĐA KÊNH)
    # --------------------------------------------------------------------------
    {
        "case_num": "01",
        "folder": "01_Coolmate_ThoiTrangD2C",
        "brand_upper": "COOLMATE VIỆT NAM",
        "brand_short": "Coolmate",
        "industry": "Thời trang D2C & Thương mại điện tử đa kênh",
        "rfp_no": "RFP-PRJ101-01/2026",
        "issuer_unit": "Ban Dự án Tăng trưởng Bán hàng Số – Coolmate (giả định)",
        "contact_person": "Trần Minh Đức – Giám đốc Tăng trưởng Bán hàng Đa kênh (nhân vật giả định)",
        "budget_cap": "600 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 600,
        "pilot_scope": "Mảng bán lẻ trực tuyến D2C dòng Đồ thể thao & Mặc hằng ngày trên 4 kênh: Website riêng, Shopee Mall, TikTok Shop và Tư vấn chốt đơn qua Zalo OA/Facebook Inbox",
        "pilot_scale": "48 SKU chủ lực, ~14.500 khách hàng, 4 kênh bán số, đội 16 nhân viên tư vấn chốt đơn & CSKH qua chat, doanh thu phạm vi thí điểm ~38 tỷ đồng/2 năm",
        "real_competitors": "YODY, Routine, Biluxury, Owen và các gian hàng thời trang nam nội địa trên Shopee Mall / TikTok Shop",
        "public_sources_hint": "Báo cáo Thị trường TMĐT Việt Nam của Metric.vn / YouNet ECI, VECOM, Google Trends ngành thời trang nam, Meta Ad Library và TikTok Creative Center",
        "context_narrative": (
            "Trong hai năm 2024–2025, mảng Đồ thể thao & Mặc hằng ngày của phạm vi thí điểm tăng trưởng nhanh về số lượng đơn nhờ đẩy mạnh ngân sách quảng cáo chuyển đổi trên TikTok, Facebook và các phiên siêu sale ngày đôi. "
            "Tuy nhiên, từ nửa cuối năm 2024 sang năm 2025, biên lợi nhuận ròng sau chi phí quảng cáo, mã giảm giá, phí sàn và chi phí đổi trả hai chiều liên tục sụt giảm. "
            "Đội tư vấn bán hàng qua chat (Zalo OA / Inbox) báo cáo lượng tin nhắn hỏi tư vấn tăng mạnh nhưng tỷ lệ chốt đơn thực tế không tăng tương ứng, đồng thời dữ liệu đang nằm rời rạc trên các file xuất từ Website, sàn TMĐT và bảng chấm công tư vấn viên."
        ),
        "core_processes": [
            "Thu hút & chuyển đổi khách hàng số: Quảng cáo/Nội dung (TOFU) -> Truy cập Landing Page / Gian hàng / Nhắn tin Inbox (MOFU) -> Tư vấn chọn size/combo & Chốt đơn (BOFU)",
            "Thực thi đơn hàng & Hậu mãi 60 ngày: Xác nhận đơn -> Giao hàng & Thu COD -> Đổi size/Trả hàng tận nơi miễn phí -> Chăm sóc mua lặp lại qua Zalo OA/Email",
            "Quản trị chiến dịch khuyến mại & Phối hợp Marketing – Đội Tư vấn Chat – Kho vận",
        ],
        "leader_quotes": [
            ("Anh Đức – Giám đốc Tăng trưởng Bán hàng Đa kênh", "Doanh số gộp năm 2025 nhìn trên báo cáo tổng vẫn tăng đẹp, nhưng trừ hết tiền quảng cáo, voucher và phí ship đổi trả hai chiều thì lợi nhuận còn rất mỏng. Tôi chưa rõ khâu nào đang làm thất thoát biên lợi nhuận nhiều nhất."),
            ("Chị Hà – Trưởng nhóm Digital Marketing", "Chiến dịch TikTok Ads gắn mã giảm giá chào bạn mới `CMNEW60K` từ tháng 08/2024 mang về lượng khách mới kỷ lục với chi phí CPL/CAC rất thấp. Tôi đề xuất dồn 60% ngân sách quý tới vào đúng công thức này."),
            ("Anh Nam – Trưởng nhóm Tư vấn Bán hàng qua Chat (Sales Inbox)", "Khách nhắn hỏi qua Facebook Inbox và Zalo OA rất đông, nhất là buổi tối sau 20h. Anh em sale làm hết công suất rồi, khách không chốt chủ yếu vì họ chỉ hỏi dạo so giá thôi chứ không phải do tốc độ phản hồi hay kỹ năng xử lý từ chối."),
            ("Chị Linh – Phụ trách Sản phẩm & Website", "Đầu tháng 04/2025 chúng tôi vừa làm mới toàn bộ giao diện Landing Page bộ sưu tập Áo Polo & Quần Chạy Bộ trên di động với nhiều hiệu ứng hình ảnh độ phân giải cao, lượt bấm từ quảng cáo vào trang vẫn rất tốt."),
            ("Anh Phúc – Phụ trách Hậu mãi & Đổi trả", "Tỷ lệ yêu cầu đổi trả của dòng Quần chạy bộ và Áo Polo thể thao đang tăng lên. Tôi đoán khách mua online thích mặc thử nhiều màu rồi trả lại chứ bảng hướng dẫn chọn size hiện tại đã đầy đủ rồi."),
        ],
        "exec_questions": [
            "1. Biên lợi nhuận thực tế đang bị bào mòn ở những điểm nào trên từng kênh bán (Website, Shopee, TikTok Shop, Chat Inbox)? Hãy định lượng rõ bằng tiền.",
            "2. Chiến dịch thu hút khách mới nào thực sự mang lại khách hàng có tỷ lệ mua lặp lại và lợi nhuận vòng đời dương, thay vì chỉ săn mã giảm giá một lần?",
            "3. Ở kênh Tư vấn Bán hàng qua Chat, thời gian phản hồi đầu tiên và cách xử lý lý do từ chối của từng tư vấn viên ảnh hưởng ra sao tới tỷ lệ chốt đơn?",
            "4. Vì sao tỷ lệ chuyển đổi trên Landing Page di động có dấu hiệu bất thường trong quý II/2025 dù lưu lượng quảng cáo đổ về không giảm?",
            "5. Đâu là nguyên nhân gốc rễ gây ra phần lớn chi phí đổi trả hàng (bảng size lệch phom sản phẩm mới hay lỗi chất lượng lô hàng)?",
            "6. Làm thế nào để tái cấu trúc phễu Marketing – Bán hàng và ứng dụng AI Chatbot trên Gemini Gems giúp giảm tải ca tối và nâng tỷ lệ chốt đơn an toàn?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Chọn Size chuẩn theo chiều cao – cân nặng – phom dáng & Gợi ý Combo (Upsell/Cross-sell) cho khách nhắn tin ca tối",
            "Trợ lý Gemini Gems Huấn luyện & Tra cứu nhanh Kịch bản Xử lý Từ chối (giá, phí ship, chất liệu vải, chính sách đổi 60 ngày) cho nhân viên Sales Inbox mới",
            "Trợ lý Gemini Gems Tiếp nhận Sơ bộ Yêu cầu Đổi size / Bảo hành 60 ngày có rào chắn kiểm tra điều kiện sản phẩm và chuyển chuyên viên ca ngoại lệ",
        ],
        "seed": 202601,
        "domain_type": "ecom_d2c",
    },

    # --------------------------------------------------------------------------
    # CASE 02: COCOON VIỆT NAM (MỸ PHẨM THUẦN CHAY D2C & SOCIAL/KOL COMMERCE)
    # --------------------------------------------------------------------------
    {
        "case_num": "02",
        "folder": "02_Cocoon_MyPhamD2C",
        "brand_upper": "COCOON VIỆT NAM",
        "brand_short": "Cocoon",
        "industry": "Mỹ phẩm thuần chay D2C & Social/Affiliate Commerce",
        "rfp_no": "RFP-PRJ101-02/2026",
        "issuer_unit": "Ban Kinh doanh Trực tuyến & Truyền thông Số – Cocoon Việt Nam (giả định)",
        "contact_person": "Lê Thảo Nguyên – Giám đốc Kinh doanh Thương mại Điện tử (nhân vật giả định)",
        "budget_cap": "550 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 550,
        "pilot_scope": "Mảng bán hàng trực tuyến D2C (Website, Shopee Mall, TikTok Shop, Tư vấn da qua Chat) và mạng lưới KOL/KOC Affiliate cho 36 SKU chăm sóc da & tóc chủ lực",
        "pilot_scale": "36 SKU chăm sóc da & tóc, ~15.000 khách hàng, 90 chiến dịch KOL/KOC, đội 14 tư vấn viên chăm sóc da trực tuyến, doanh thu thí điểm ~34 tỷ đồng/2 năm",
        "real_competitors": "Paula's Choice VN, La Roche-Posay, Simple, Zakka Naturals, Cỏ Mềm Homelab",
        "public_sources_hint": "Báo cáo ngành Làm đẹp & Chăm sóc cá nhân trên TMĐT của Metric.vn / YouNet ECI, Q&Me Vietnam Cosmetics Survey, TikTok Creative Center và Meta Ad Library",
        "context_narrative": (
            "Phạm vi thí điểm của Cocoon tăng trưởng mạnh độ nhận diện nhờ kết hợp nội dung giáo dục thành phần bản địa (bí đao, cà phê Đắk Lắk, nghệ Hưng Yên, bưởi) với booking KOL/KOC trên mạng xã hội. "
            "Tuy nhiên năm 2025, chi phí tiếp thị và hoa hồng KOL tăng nhanh hơn tốc độ tăng lợi nhuận gộp; tỷ lệ khách hàng mua lại sau khi dùng hết sản phẩm đầu tiên thấp hơn nhiều so với kỳ vọng chu kỳ tiêu dùng 45 ngày của mỹ phẩm, trong khi hộp thư tư vấn da liễu thường xuyên quá tải vào khung giờ tối."
        ),
        "core_processes": [
            "Phễu nội dung & KOL Marketing: Video review/Quảng cáo (TOFU) -> Vào gian hàng / Nhắn tin hỏi chu trình chăm sóc da (MOFU) -> Tư vấn sản phẩm hợp loại da & Chốt đơn (BOFU)",
            "Chăm sóc sau bán & Nhắc mua lại theo chu kỳ dùng hết sản phẩm (30–60 ngày)",
            "Tiếp nhận phản hồi kích ứng / đổi trả sản phẩm và kiểm soát tuân thủ nội dung quảng cáo mỹ phẩm",
        ],
        "leader_quotes": [
            ("Chị Nguyên – Giám đốc Kinh doanh TMĐT", "Chúng tôi chi ngân sách rất lớn thuê các Mega Influencer hàng triệu người theo dõi lên sóng livestream. Doanh số ngày lên sóng nổ rất to, nhưng cuối quý cộng lại hiệu quả thu hồi vốn quảng cáo lại thua xa dự tính."),
            ("Anh Khải – Phụ trách Booking KOL & Ads", "Các bạn Micro KOC nhỏ lẻ mỗi người chỉ ra vài chục đơn, quản lý mất công lắm; cứ dồn tiền vào 4–5 ngôi sao Mega KOL và tung mã giảm sâu 45% (`MEGA45`) là ra đơn nhanh nhất."),
            ("Chị Vy – Trưởng nhóm Tư vấn Chăm sóc Da (Beauty Sales Chat)", "Khoảng một nửa tin nhắn khách gửi vào chỉ hỏi đi hỏi lại 'da dầu mụn ẩn dùng combo nào, bầu dùng được không'. Tư vấn viên trả lời không xuể nên mất nhiều khách chờ lâu quá 30 phút tự thoát ra."),
            ("Anh Tùng – Quản lý Chất lượng & Kho vận", "Từ cuối tháng 03/2025 chúng tôi thấy lượng yêu cầu hoàn trả ở hai mã Tinh chất Nghệ & Serum Phục hồi tăng lên, có thể do đơn vị vận chuyển để hàng ngoài nắng nóng làm hộp bị móp thôi."),
            ("Chị Mai – Phụ trách CRM & Khách hàng thân thiết", "Mỹ phẩm thông thường dùng khoảng 40–50 ngày là hết một chai, nhưng dữ liệu cho thấy rất nhiều khách hài lòng chấm 5 sao ở đơn đầu vẫn quên không quay lại mua lần hai hoặc trễ tới hơn 90 ngày mới mua."),
        ],
        "exec_questions": [
            "1. So sánh hiệu quả thực chất (ROAS, biên lợi nhuận sau mã giảm giá và tỷ lệ khách mua lại lần 2) giữa nhóm Mega KOL, Macro KOL và Micro/Nano KOC?",
            "2. Đâu là nguyên nhân thực sự khiến tỷ lệ hoàn hàng và đánh giá 1–2 sao tăng vọt ở một số mã serum từ cuối tháng 03/2025?",
            "3. Thời gian chờ phản hồi tư vấn da qua chat tác động thế nào đến tỷ lệ chốt đơn và lý do từ chối phổ biến nhất của khách hàng mới là gì?",
            "4. Khoảng cách ngày mua lại thực tế của khách hàng so với số ngày dùng hết ước tính từng dòng sản phẩm đang chênh lệch ra sao, mở ra cơ hội doanh thu giữ chân lớn cỡ nào?",
            "5. Kênh quảng cáo và Landing Page nào đang thu hút nhiều lượt truy cập nhưng tỷ lệ bỏ giỏ hàng ở bước thanh toán cao bất thường?",
            "6. Thiết kế kế hoạch Marketing – Bán hàng 90 ngày và Trợ lý Gemini Gems tư vấn chu trình da an toàn (không chẩn đoán bệnh lý y khoa) như thế nào?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Chọn Sản phẩm & Chu trình Chăm sóc Da cơ bản theo loại da (có rào chắn chuyển chuyên viên với da bệnh lý/kích ứng nặng)",
            "Trợ lý Gemini Gems Hỗ trợ Nhân viên Sales tra cứu nhanh Thành phần, Cách kết hợp hoạt chất & Kịch bản Xử lý Từ chối về giá/độ an toàn",
            "Trợ lý Gemini Gems Chăm sóc Sau bán: Hướng dẫn sử dụng đúng liều lượng & Gợi ý sản phẩm bổ trợ theo chu kỳ dùng hết 45 ngày",
        ],
        "seed": 202602,
        "domain_type": "beauty_d2c",
    },

    # --------------------------------------------------------------------------
    # CASE 03: HIGHLANDS COFFEE (CHUỖI F&B & BÁN HÀNG O2O APP / DELIVERY)
    # --------------------------------------------------------------------------
    {
        "case_num": "03",
        "folder": "03_Highlands_ChuoiFnBO2O",
        "brand_upper": "HIGHLANDS COFFEE",
        "brand_short": "Highlands Coffee",
        "industry": "Chuỗi F&B & Bán hàng Đa kênh O2O (Tại quầy – App Thành viên – Giao đồ ăn)",
        "rfp_no": "RFP-PRJ101-03/2026",
        "issuer_unit": "Khối Kinh doanh Số & Trải nghiệm Khách hàng O2O – Highlands Coffee (giả định)",
        "contact_person": "Phạm Quốc Hưng – Giám đốc Vận hành Kinh doanh O2O Khu vực (nhân vật giả định)",
        "budget_cap": "650 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 650,
        "pilot_scope": "Cụm 14 cửa hàng thí điểm tại TP.HCM & Hà Nội vận hành đồng thời 3 kênh bán: Tại quầy (POS), Đặt trước qua App Thành viên (Pick-up) và Siêu ứng dụng Giao đồ ăn (GrabFood/ShopeeFood)",
        "pilot_scale": "14 cửa hàng, 38 món đồ uống & bánh ngọt, ~16.000 hội viên đăng ký App, ~24.000 đơn hàng mẫu đại diện & nhật ký chiến dịch O2O trong 24 tháng",
        "real_competitors": "Phúc Long, The Coffee House, KATINAT, Trung Nguyên Legend, Starbucks Vietnam",
        "public_sources_hint": "Báo cáo Thị trường Kinh doanh Ẩm thực tại Việt Nam của iPOS.vn / Virac, Q&Me Vietnam Coffee Chain Report, Meta Ad Library và ứng dụng đặt món công khai",
        "context_narrative": (
            "Cụm 14 cửa hàng thí điểm đẩy mạnh chuyển dịch sang mô hình O2O trong giai đoạn 2024–2025 nhằm tăng tần suất uống mỗi tuần của dân văn phòng và sinh viên. "
            "Tuy số lượng đơn qua các siêu ứng dụng giao đồ ăn tăng nhanh, lợi nhuận gộp của cụm cửa hàng lại đi ngang do chiết khấu nền tảng và tài trợ mã miễn phí giao hàng. "
            "Trong khi đó, chiến dịch tải App Thành viên thu về hàng chục nghìn lượt đăng ký nhưng tỷ lệ hội viên đặt đơn lần 2 trên App riêng rất thấp, và khung giờ chiều 14h–17h tại nhiều cửa hàng vẫn vắng khách."
        ),
        "core_processes": [
            "Thu hút & Kích hoạt Hội viên O2O: Quảng cáo/QR tại quầy -> Tải App đăng ký thành viên -> Nhận ưu đãi đơn đầu -> Duy trì đặt trước (Order Ahead) & Upsell combo bánh – nước",
            "Bán hàng & Phục vụ tại điểm bán / Giao hàng: Tiếp nhận đơn -> Thu ngân gợi ý nâng size/thêm bánh (Cross-sell) -> Pha chế & Bàn giao -> Xử lý phản hồi trễ món/sai công thức",
            "Quản trị khuyến mại theo khung giờ (Happy Hour / Combo trà chiều) & Đối soát biên lợi nhuận từng kênh",
        ],
        "leader_quotes": [
            ("Anh Hưng – Giám đốc Vận hành O2O Khu vực", "Tỷ trọng đơn qua các ứng dụng giao đồ ăn đã vượt 35% tổng số hóa đơn, nhìn quầy lúc nào cũng bận rộn đóng ly mang đi nhưng lợi nhuận cuối tháng của nhiều cửa hàng lại thấp hơn cả năm trước."),
            ("Chị Trang – Trưởng nhóm Digital & Loyalty Marketing", "Chúng tôi chạy quảng cáo tặng mã đồng giá 19K kéo khách cài App Thành viên rất thành công về mặt số lượt đăng ký mới, nhưng không hiểu sao sau đơn đầu tiên hơn 75% tài khoản bỏ không mở App nữa."),
            ("Anh Khánh – Quản lý Vận hành Cụm cửa hàng", "Nhân viên thu ngân tại quầy nào cũng được đào tạo kịch bản mời nâng cỡ ly lớn và mua kèm bánh ngọt rồi, tôi nghĩ sức mua khách hàng giảm đều ở mọi cửa hàng chứ không phải do kỹ năng bán thêm tại quầy chênh lệch."),
            ("Chị Thảo – Phụ trách Kênh Giao hàng Đối tác", "Từ tháng 07/2024 chúng tôi bật chế độ tự động đồng tài trợ mã Freeship + Giảm 25% cả ngày cho toàn bộ thực đơn bao gồm cả bánh ngọt để đua top hiển thị trên App giao đồ ăn."),
            ("Anh Minh – Phụ trách CSKH Đa kênh", "Giờ cao điểm sáng 8h–9h30 tại ba cửa hàng văn phòng CH03, CH06, CH11 bị dồn hàng trăm bình luận 1–2 sao phàn nàn chờ lấy nước quá 18 phút làm khách hủy đơn và bỏ sang quán đối diện."),
        ],
        "exec_questions": [
            "1. Biên lợi nhuận ròng sau chiết khấu nền tảng và đồng tài trợ khuyến mại đang khác biệt thế nào giữa kênh Tại quầy, App Thành viên riêng và App Giao đồ ăn (đặc biệt ở nhóm Bánh ngọt giá vốn cao)?",
            "2. Vì sao hơn 75% hội viên cài App mới rời bỏ sau đơn đầu tiên, và nhóm hội viên trung thành có hành vi mua khung giờ/sản phẩm gì khác biệt?",
            "3. Hiệu suất bán chéo (Cross-sell bánh/topping) và nâng size (Upsell) giữa 14 cửa hàng và các ca trực đang chênh lệch ra sao? Tiềm năng tăng giá trị hóa đơn trung bình (AOV) là bao nhiêu?",
            "4. Sự cố quá tải thời gian pha chế ca sáng ở CH03, CH06, CH11 bắt nguồn từ thiếu nhân sự định biên hay do dồn đơn khuyến mại App giao hàng trùng giờ cao điểm văn phòng?",
            "5. Khung giờ trũng 14h–16h30 ở khu văn phòng và mùa vụ thời tiết (nóng/lạnh giữa TP.HCM và Hà Nội) mở ra cơ hội thiết kế gói Combo B2B/Trà chiều nào?",
            "6. Xây dựng Kế hoạch 90 ngày dịch chuyển khách từ App ngoài về App riêng và Trợ lý Gemini Gems tư vấn thực đơn – nhận đặt combo trà chiều văn phòng như thế nào?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Gợi ý Combo Đồ uống & Bánh ngọt theo khẩu vị / số người (Đặt trà chiều văn phòng & Hướng dẫn ưu đãi Hội viên App riêng)",
            "Trợ lý Gemini Gems Hỗ trợ Cửa hàng & CSKH tiếp nhận phản hồi đơn giao hàng (trễ món, đổ vỡ, thiếu topping) đúng ngưỡng thẩm quyền voucher quy chế",
            "Trợ lý Gemini Gems Huấn luyện Kịch bản Upsell/Cross-sell 15 giây tại quầy thu ngân & Xử lý tình huống khách phàn nàn chờ lâu giờ cao điểm",
        ],
        "seed": 202603,
        "domain_type": "fnb_o2o",
    },

    # --------------------------------------------------------------------------
    # CASE 04: CELLPHONES (BÁN LẺ CÔNG NGHỆ GIÁ TRỊ CAO OMNICHANNEL)
    # --------------------------------------------------------------------------
    {
        "case_num": "04",
        "folder": "04_CellphoneS_BanLeCongNghe",
        "brand_upper": "HỆ THỐNG BÁN LẺ CELLPHONES",
        "brand_short": "CellphoneS",
        "industry": "Bán lẻ Thiết bị Công nghệ Giá trị cao Omnichannel (Online-to-Showroom)",
        "rfp_no": "RFP-PRJ101-04/2026",
        "issuer_unit": "Khối Kinh doanh Omnichannel & Tư vấn Bán hàng Số – CellphoneS (giả định)",
        "contact_person": "Hoàng Gia Bảo – Giám đốc Kinh doanh Đa kênh Khu vực (nhân vật giả định)",
        "budget_cap": "750 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 750,
        "pilot_scope": "Cụm 12 cửa hàng kết hợp Tổng đài Tư vấn Bán hàng Online-to-Offline (Website SEO/Google Ads, Đặt cọc Pre-order, Thu cũ lên đời Trade-in & Bán kèm phụ kiện/bảo hành mở rộng)",
        "pilot_scale": "12 showroom, 65 mã điện thoại – laptop – phụ kiện, ~14.000 khách hàng & phiếu đăng ký tư vấn (Lead), đội 48 tư vấn viên bán hàng O2O",
        "real_competitors": "Thế Giới Di Động, FPT Shop, Hoàng Hà Mobile, Di Động Việt, ShopDunk",
        "public_sources_hint": "Báo cáo ngành Bán lẻ Điện tử Tiêu dùng Việt Nam (GfK / Statista / Virac công khai), Similarweb lưu lượng website công nghệ, Google Trends và Meta Ad Library",
        "context_narrative": (
            "Với đặc thù sản phẩm điện thoại và laptop có giá trị đơn hàng cao (10–35 triệu đồng), hơn 65% khách hàng của phạm vi thí điểm tìm hiểu thông số, giá thu cũ đổi mới và ưu đãi trả góp trên Website/Social trước, để lại thông tin tư vấn (Lead), rồi mới ghé showroom trải nghiệm và chốt mua. "
            "Năm 2025, ngân sách quảng cáo Google Search và Social thu về lượng Lead đăng ký giữ máy/định giá thu cũ rất lớn, nhưng tỷ lệ khách thực sự đến cửa hàng hoàn tất giao dịch lại sụt giảm rõ rệt, đồng thời tỷ lệ bán kèm hệ sinh thái phụ kiện – gói bảo hành biên lợi nhuận cao rất không đồng đều giữa các cửa hàng."
        ),
        "core_processes": [
            "Phễu bán hàng O2O giá trị cao: Tìm kiếm SEO/Quảng cáo (TOFU) -> Để lại Lead hỏi Thu cũ đổi mới / Trả góp 0% trên Landing Page (MOFU) -> Tư vấn viên gọi/chat hẹn lịch ra Showroom -> Trải nghiệm & Chốt đơn + Bán kèm phụ kiện (BOFU)",
            "Quy trình định giá sơ bộ Thu cũ lên đời (Trade-in) và tư vấn tài chính trả góp",
            "Chăm sóc sau bán 30 ngày đầu & Giải đáp chính sách bảo hành 1 đổi 1",
        ],
        "leader_quotes": [
            ("Anh Bảo – Giám đốc Kinh doanh Đa kênh Khu vực", "Bán một chiếc điện thoại flagship biên lợi nhuận phần cứng rất mỏng; lợi nhuận thực nằm ở việc chốt được khách Thu cũ lên đời, bán kèm phụ kiện bảo vệ và gói bảo hành mở rộng. Nhưng hiện tại chúng ta đang để rơi quá nhiều Lead đăng ký online."),
            ("Anh Quân – Trưởng phòng Digital Performance", "Chúng tôi đã bàn giao hơn mười mấy nghìn Lead đăng ký quan tâm từ Facebook Lead Ads và Landing Page Thu cũ đổi mới cho đội sale. Lead chất lượng tốt cả, không chốt được là do giá ngoài thị trường cạnh tranh thôi."),
            ("Chị Hương – Trưởng bộ phận Telesales & Chat O2O", "Khách hỏi thu cũ đổi mới cứ muốn biết ngay số tiền phải bù chính xác qua tin nhắn, khi nghe tư vấn viên bảo 'anh chị cứ mang máy ra cửa hàng kỹ thuật xem rồi báo' là nhiều người ngại không đi nữa."),
            ("Anh Đạt – Quản lý Cụm Showroom", "Hai cửa hàng lớn CH04 và CH09 có lượng khách ghé trải nghiệm cuối tuần rất đông nhưng tỷ lệ chốt hóa đơn và tỷ lệ bán kèm phụ kiện chỉ bằng một nửa các cửa hàng khác trong hệ thống."),
            ("Chị Vân – Phụ trách Hậu mãi & Trả góp", "Gần đây có nhiều khách phàn nàn hồ sơ trả góp bị từ chối tại quầy làm mất thời gian đi lại, và một lô củ sạc nhanh thương hiệu đối tác phụ kiện `PK_FAST09` bị khách mang ra đổi bảo hành liên tục."),
        ],
        "exec_questions": [
            "1. Phễu chuyển đổi từ `Lead đăng ký Online -> Liên hệ thành công -> Đặt hẹn ra Showroom -> Chốt mua thực tế` đang bị gãy nặng nhất ở bước nào, trên kênh quảng cáo nào và ở khung thời gian phản hồi nào?",
            "2. Lý do từ chối mua hàng phổ biến nhất trong nhật ký tư vấn (chênh lệch kỳ vọng giá thu cũ, thủ tục trả góp, hết màu/dung lượng tại quầy hay so sánh giá sàn TMĐT) đang làm mất bao nhiêu doanh thu?",
            "3. Vì sao CH04 và CH09 có lưu lượng khách ghé cao nhưng tỷ lệ chốt đơn và tỷ lệ đính kèm phụ kiện/gói bảo hành (Attach Rate) lại tụt hậu?",
            "4. Nhóm phụ kiện hoặc nhà cung cấp nào đang gây tỷ lệ đổi trả lỗi kỹ thuật bất thường làm ảnh hưởng uy tín điểm bán?",
            "5. Làm thế nào để chuẩn hóa kịch bản tư vấn SPIN – Xử lý từ chối chênh lệch giá thu cũ & trả góp để nâng tỷ lệ khách đến showroom?",
            "6. Thiết kế Trợ lý Gemini Gems Tư vấn Ước tính Khung Thu cũ Đổi mới & Giải đáp Điều kiện Trả góp / Bảo hành (bám bảng giá chuẩn trên Sheets, không cam kết giá thu mua cứng khi chưa kiểm máy) như thế nào?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Sơ bộ Khung Giá Thu cũ Đổi mới 4 phân hạng ngoại quan & Đặt lịch hẹn kiểm định nhanh tại Showroom gần nhất",
            "Trợ lý Gemini Gems Giải đáp Điều kiện Trả góp 0%, Chính sách Bảo hành 1 đổi 1 & Gợi ý Combo Phụ kiện tương thích theo đúng đời máy",
            "Trợ lý Gemini Gems Hỗ trợ Tư vấn viên Showroom tra cứu nhanh Bảng so sánh thông số kỹ thuật đối thủ & Kịch bản Xử lý Từ chối so giá sàn online",
        ],
        "seed": 202604,
        "domain_type": "tech_omnichannel",
    },

    # --------------------------------------------------------------------------
    # CASE 05: PNJ (TRANG SỨC CAO CẤP & BÁN HÀNG TƯ VẤN O2O ĐẶT LỊCH HẸN)
    # --------------------------------------------------------------------------
    {
        "case_num": "05",
        "folder": "05_PNJ_TrangSucTuVanO2O",
        "brand_upper": "CÔNG TY VÀNG BẠC ĐÁ QUÝ PHÚ NHUẬN (PNJ)",
        "brand_short": "PNJ",
        "industry": "Bán lẻ Trang sức Tư vấn Giá trị cao & Phễu O2O Đặt lịch hẹn Cửa hàng",
        "rfp_no": "RFP-PRJ101-05/2026",
        "issuer_unit": "Ban Phát triển Bán hàng Số & Chăm sóc Khách hàng Tinh hoa – PNJ (giả định)",
        "contact_person": "Đặng Ngọc Mai – Giám đốc Kinh doanh Bán lẻ Đa kênh (nhân vật giả định)",
        "budget_cap": "700 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 700,
        "pilot_scope": "Mảng Trang sức Vàng thời trang 18K/14K, Trang sức Kim cương & Quà tặng dịp kỷ niệm tại 10 trung tâm kim hoàn thí điểm kết hợp kênh Tư vấn Đặt lịch hẹn Online (Website, Facebook/Zalo, E-commerce)",
        "pilot_scale": "10 trung tâm kim hoàn, 54 mẫu bộ sưu tập trang sức chủ lực, ~12.500 khách hàng & Lead tư vấn quà tặng/nhẫn cưới, 40 tư vấn viên kim hoàn",
        "real_competitors": "DOJI, Thế Giới Kim Cương, SJC (mảng nữ trang), Lộc Phúc Fine Jewelry, Tierra Diamond",
        "public_sources_hint": "Báo cáo thường niên công khai ngành bán lẻ trang sức Việt Nam, World Gold Council Vietnam Consumer Insights, Google Trends mùa cưới/lễ 8-3/20-10/Valentine và Meta Ad Library",
        "context_narrative": (
            "Khác với vàng tích trữ biên lợi nhuận thấp, mảng Trang sức Thiết kế & Trang sức Kim cương mang lại biên lợi nhuận gộp cao nhưng đòi hỏi quy trình bán hàng tư vấn cảm xúc và niềm tin rất sâu (nhẫn cầu hôn, nhẫn cưới, quà kỷ niệm, quà tặng doanh nghiệp). "
            "Trong hai năm 2024–2025, đơn vị thí điểm đầu tư mạnh vào các chiến dịch Digital Marketing thu hút khách trẻ đặt lịch hẹn tư vấn riêng tại cửa hàng hoặc đặt mua trang sức bạc/vàng nhẹ online. "
            "Tuy nhiên, tỷ lệ khách đặt lịch hẹn online nhưng không đến cửa hàng (No-show) khá cao, doanh số mua lặp lại vào các dịp kỷ niệm năm sau của tệp khách hàng cũ bị bỏ ngỏ, và nhiều tư vấn viên mới còn lúng túng trước các câu hỏi so sánh chính sách thu đổi trang sức."
        ),
        "core_processes": [
            "Phễu tư vấn trang sức O2O: Chiến dịch dịp lễ/mùa cưới (TOFU) -> Tư vấn chọn mẫu theo ngân sách/ý nghĩa qua Chat & Đặt lịch hẹn thử tại quầy (MOFU) -> Đón tiếp tư vấn 1-1 tại cửa hàng & Chốt đơn (BOFU)",
            "Chăm sóc vòng đời khách hàng (CRM): Lưu ngày kỷ niệm/sinh nhật -> Nhắc lịch làm sạch siêu âm miễn phí -> Gợi ý quà tặng mua lặp lại & Nâng cấp thu đổi trang sức",
            "Bán hàng trực tuyến dòng trang sức trẻ giá dưới 5 triệu đồng (giao nhanh quà tặng)",
        ],
        "leader_quotes": [
            ("Chị Mai – Giám đốc Kinh doanh Bán lẻ Đa kênh", "Mỗi mùa Valentine, 8/3, 20/10 hay mùa cưới cuối năm doanh số tăng vọt, nhưng hết lễ là các tháng thường trầm lắng hẳn. Trong khi đó kho dữ liệu khách từng mua nhẫn cưới, quà sinh nhật năm ngoái gần như chưa được khai thác chủ động."),
            ("Anh Hoàng – Trưởng phòng Digital Marketing", "Chiến dịch quảng cáo dẫn về biểu mẫu 'Đặt lịch thử nhẫn cưới & kim cương nhận ưu đãi' thu về hàng nghìn lượt điền form với chi phí rất hợp lý, nhưng cửa hàng cứ báo khách đặt rồi không thấy tới."),
            ("Chị Lan – Quản lý Đào tạo Tư vấn viên Kim hoàn", "Khách mua kim cương và vàng tây 18K bây giờ tìm hiểu kỹ lắm; họ hỏi xoáy về sự khác nhau giữa giá trị thu mua tiền mặt với thu đổi nâng cấp mẫu mới, nhân viên mới giải thích ấp úng là khách xin về suy nghĩ thêm rồi mất hút."),
            ("Anh Việt – Phụ trách E-commerce Giao tận nơi", "Dòng trang sức Bạc trẻ trung bán online trên sàn và website ra đơn khá nhanh, nhưng tỷ lệ đổi trả vì đặt nhầm ni (cỡ) nhẫn/lắc tay và phàn nàn hộp quà tặng giao trễ sau ngày lễ đang làm mất điểm thương hiệu."),
            ("Chị Thu – Cửa hàng trưởng Trung tâm Kim hoàn CH05", "Cửa hàng chúng tôi có tệp khách VIP hạng Vàng và Kim Cương rất quý, nhưng từ đầu năm 2025 tần suất các anh chị ấy quay lại mua quà tặng giảm hẳn mà chúng tôi chưa rõ lý do."),
        ],
        "exec_questions": [
            "1. Vì sao tỷ lệ khách đặt lịch hẹn tư vấn online nhưng không đến cửa hàng (No-show) cao? Mối liên hệ giữa thời gian gọi xác nhận, tin nhắn nhắc lịch và nguồn kênh quảng cáo là gì?",
            "2. Phân tích nhật ký tư vấn tại quầy & qua chat: đâu là những rào cản/từ chối khiến khách xem trang sức kim cương & vàng 18K giá trị cao chưa chốt đơn?",
            "3. Ở mảng đặt quà tặng online giao tận nơi, thiệt hại do chọn sai ni tay (size nhẫn/vòng) và giao trễ qua mốc ngày lễ (14/2, 8/3, 20/10) lớn tới mức nào?",
            "4. Điều gì đã xảy ra từ đầu năm 2025 khiến tần suất quay lại mua hàng của nhóm khách hàng thân thiết hạng cao sụt giảm?",
            "5. Tiềm năng doanh thu từ chiến dịch chăm sóc cá nhân hóa trước 14 ngày diễn ra sinh nhật/kỷ niệm ngày cưới của tệp khách hiện hữu là bao nhiêu?",
            "6. Thiết kế Kế hoạch 90 ngày và Trợ lý Gemini Gems Tư vấn Gợi ý Quà tặng Trang sức theo Dịp – Ngân sách – Cách đo ni nhẫn & Giải thích minh bạch Chính sách Thu đổi (Zero-Tolerance với cam kết tỷ lệ ngoài quy chế) ra sao?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Chọn Quà tặng Trang sức theo Dịp kỷ niệm & Ngân sách + Hướng dẫn tự đo ni nhẫn tại nhà & Đặt lịch hẹn thử tại cửa hàng",
            "Trợ lý Gemini Gems Tra cứu minh bạch Chính sách Thu đổi – Bảo hành Trang sức Vàng 24K / Vàng tây 18K / Kim cương GIA (tích hợp cổng chuyển chuyên viên với ca mất hóa đơn/móp méo)",
            "Trợ lý Gemini Gems Hỗ trợ Tư vấn viên Kim hoàn chuẩn bị Kịch bản Tư vấn cảm xúc SPIN & Xử lý Từ chối về chênh lệch tuổi vàng / giá chế tác",
        ],
        "seed": 202605,
        "domain_type": "jewelry_o2o",
    },

    # --------------------------------------------------------------------------
    # CASE 06: PREP (EDTECH LUYỆN THI TRỰC TUYẾN & PHỄU TƯ VẤN TUYỂN SINH SỐ)
    # --------------------------------------------------------------------------
    {
        "case_num": "06",
        "folder": "06_PREP_GiaoDucTrucTuyen",
        "brand_upper": "NỀN TẢNG HỌC & LUYỆN THI THÔNG MINH PREP",
        "brand_short": "PREP",
        "industry": "Giáo dục Trực tuyến (EdTech) & Phễu Tư vấn Tuyển sinh Số B2C",
        "rfp_no": "RFP-PRJ101-06/2026",
        "issuer_unit": "Khối Tăng trưởng Tuyển sinh & Tư vấn Học thuật – PREP (giả định)",
        "contact_person": "Nguyễn Hải Đăng – Giám đốc Tăng trưởng Tuyển sinh Số (nhân vật giả định)",
        "budget_cap": "550 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 550,
        "pilot_scope": "Phễu tiếp thị & tư vấn tuyển sinh trực tuyến cho 3 dòng sản phẩm lộ trình: Luyện thi IELTS, TOEIC và Tiếng Anh Giao tiếp (từ quảng cáo/bài test đầu vào miễn phí -> Đội Tư vấn tuyển sinh EC gọi/chat -> Đăng ký gói học -> Tái tục nâng band)",
        "pilot_scale": "18 gói khóa học & combo lộ trình, ~22.000 Lead đăng ký nhận lộ trình/test thử, ~11.500 học viên ghi danh, đội 28 Chuyên viên Tư vấn Tuyển sinh (Education Consultants - EC)",
        "real_competitors": "IELTS Fighter, DOL English, Elsa Speak, British Council / IDP (mảng khóa luyện), Jaxtina",
        "public_sources_hint": "Báo cáo EdTech Việt Nam (Technode / Nextrans / Google Trends nhu cầu IELTS – TOEIC sinh viên & người đi làm), Similarweb, YouTube/TikTok & Meta Ad Library ngành Anh ngữ",
        "context_narrative": (
            "Mô hình bán hàng số trong ngành EdTech là sự kết hợp chặt chẽ giữa Digital Marketing tạo phễu trải nghiệm (bài kiểm tra trình độ đầu vào miễn phí, tài liệu mẫu) và đội ngũ Tư vấn Tuyển sinh (`Education Consultant - EC`) tư vấn lộ trình học qua điện thoại/Zalo để chốt gói khóa học trị giá 2–9 triệu đồng. "
            "Năm 2025, số lượng Lead đổ về hệ thống tăng hơn 40% nhờ đẩy mạnh quảng cáo video ngắn, nhưng chi phí thực tế để có một học viên đóng học phí (`CAC`) lại tăng vọt, tỷ lệ hoàn tiền trong 7 ngày đầu ở một số gói combo tăng lên, và tỷ lệ học viên hoàn thành chặng nền tảng mua tiếp chặng nâng cao thấp hơn mục tiêu."
        ),
        "core_processes": [
            "Phễu thu hút & phân loại Lead: Quảng cáo/SEO/KOL học thuật (TOFU) -> Làm bài Test đầu vào miễn phí trên Landing Page (MOFU) -> Tư vấn viên EC liên hệ giải thích kết quả & Tư vấn lộ trình -> Chốt học phí / Trả góp học phí (BOFU)",
            "Đồng hành kích hoạt học tập 14 ngày đầu (Onboarding) & Giảm tỷ lệ bỏ dở giữa chừng",
            "Tư vấn nâng cấp / tái tục lên chặng mục tiêu cao hơn (ví dụ Foundation -> Intermediate -> Chuyên sâu 6.5+)",
        ],
        "leader_quotes": [
            ("Anh Đăng – Giám đốc Tăng trưởng Tuyển sinh Số", "Marketing báo cáo CPL (chi phí trên mỗi số điện thoại đăng ký) giảm rất đẹp, nhưng phòng Tài chính lại cảnh báo CAC (chi phí trên mỗi học viên thực đóng tiền) tăng gần 35%. Giữa số lượng Lead và doanh thu thực đang có một khoảng vênh lớn."),
            ("Chị Ngọc – Trưởng phòng Digital Marketing", "Chiến dịch minigame tặng kho đề PDF trên TikTok mang về hàng nghìn Lead sinh viên mỗi tháng với giá rẻ bằng một phần ba Google Search và Bài Test đầu vào trên Web. Đội EC chưa khai thác hết nguồn Lead dồi dào này thôi."),
            ("Anh Sơn – Trưởng phòng Tư vấn Tuyển sinh (Sales EC)", "Mỗi bạn EC một ngày phải gọi và nhắn Zalo cho hàng chục Lead mới lẫn cũ. Việc ca tối cuối tuần Lead đổ về đông nên sáng thứ Hai anh em mới gọi lại thì đâu có chậm lắm, người thật sự muốn học họ vẫn đợi mà."),
            ("Chị Hiền – Phụ trách Chăm sóc Học viên & Học vụ", "Một bộ phận học viên mua gói Combo Trọn Gói dài hạn xin hoàn phí hoặc bỏ không đăng nhập học ngay trong 2–3 tuần đầu với lý do 'lộ trình thực tế nặng hơn lời tư vấn ban đầu'."),
            ("Anh Kiên – Phụ trách Sản phẩm Web/App", "Bài Test đánh giá năng lực đầu vào miễn phí trên Website có lượng người bấm bắt đầu làm bài rất đông, nhưng từ tháng 05/2025 tỷ lệ làm xong đến bước nhận kết quả để lại SĐT trên trình duyệt điện thoại tự nhiên hụt mạnh."),
        ],
        "exec_questions": [
            "1. Đối chiếu toàn phễu `CPL -> Tỷ lệ nghe máy -> Tỷ lệ chốt đóng phí -> CAC -> Tỷ lệ học tiếp`: nguồn kênh nào thực sự hiệu quả, nguồn nào đang tạo 'Lead rác' làm lãng phí giờ công của đội Sales EC?",
            "2. Tốc độ liên hệ đầu tiên (`Speed-to-Lead`: dưới 15 phút, 1–4 giờ, trên 24 giờ) ảnh hưởng lớn đến mức nào tới tỷ lệ chốt học viên, đặc biệt ở các Lead hoàn thành bài Test đầu vào tối cuối tuần?",
            "3. Vì sao một số tư vấn viên EC có doanh số chốt đơn đầu rất cao nhưng tỷ lệ học viên xin hoàn tiền 7 ngày đầu và phàn nàn 'tư vấn quá đà' cũng cao đột biến?",
            "4. Điểm gãy ở bước nào trong phễu làm bài Test đầu vào trên di động từ tháng 05/2025 đang làm thất thoát hàng nghìn Lead chất lượng cao?",
            "5. Yếu tố hành vi học tập nào trong 3 tuần đầu (số buổi đăng nhập, nộp bài chấm chữa) quyết định xác suất học viên mua tiếp khóa nâng band?",
            "6. Thiết kế Kế hoạch 90 ngày tối ưu phễu Tuyển sinh Số và Trợ lý Gemini Gems Tư vấn Sơ bộ Lộ trình Học theo Điểm đầu vào – Mục tiêu – Thời gian rảnh (trung thực, không cam kết điểm đầu ra ảo) ra sao?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Sơ bộ Lộ trình Khóa học IELTS/TOEIC theo Trình độ hiện tại, Band mục tiêu & Quỹ thời gian học mỗi ngày (hỗ trợ 24/7 tối cuối tuần trước khi bàn giao EC)",
            "Trợ lý Gemini Gems Huấn luyện Nhân viên Tư vấn EC mới thực hành Kịch bản SPIN khai thác nỗi lo mất gốc & Xử lý Từ chối ('học online sợ thiếu động lực', 'học phí cao') đúng chuẩn cam kết",
            "Trợ lý Gemini Gems Hỗ trợ Học viên mới 14 ngày đầu giải đáp cách sử dụng nền tảng, quy chế bảo lưu/đổi lộ trình và nhắc lịch ôn tập",
        ],
        "seed": 202606,
        "domain_type": "edtech_b2c",
    },

    # --------------------------------------------------------------------------
    # CASE 07: BITI'S (GIÀY DÉP THƯƠNG HIỆU VIỆT OMNICHANNEL & SÀN TMĐT)
    # --------------------------------------------------------------------------
    {
        "case_num": "07",
        "folder": "07_Bitis_GiayDepDaKenh",
        "brand_upper": "BITI'S VIỆT NAM",
        "brand_short": "Biti's",
        "industry": "Giày dép Thương hiệu Việt Đa kênh (Cửa hàng Tiếp thị – Website – Sàn TMĐT – Livestream)",
        "rfp_no": "RFP-PRJ101-07/2026",
        "issuer_unit": "Khối Kinh doanh Thương mại Điện tử & Bán lẻ O2O – Biti's (giả định)",
        "contact_person": "Võ Thành Trung – Giám đốc Kinh doanh Bán lẻ Số (nhân vật giả định)",
        "budget_cap": "650 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 650,
        "pilot_scope": "Phạm vi thí điểm gồm dòng Giày thể thao Hunter, Sandal học đường & Giày trẻ em phân phối qua 10 cửa hàng kết nối O2O, Website chính hãng, Shopee Mall và phiên Livestream TikTok Shop",
        "pilot_scale": "10 cửa hàng O2O + 3 kênh online, 52 dòng mẫu mã (trải dài dải size chân), ~15.000 khách hàng, 180 phiên livestream bán hàng trong 24 tháng",
        "real_competitors": "Ananas, Juno / MWC (phân khúc phổ thông), Adidas / Nike / Skechers (phân khúc sneaker tầm trung giảm giá trên sàn)",
        "public_sources_hint": "Báo cáo ngành Giày dép & Thời trang trên sàn TMĐT của Metric.vn / YouNet ECI, Google Trends mùa Tựu trường (Back-to-School) & Tết Nguyên Đán, TikTok Shop & Meta Ad Library",
        "context_narrative": (
            "Phạm vi thí điểm sở hữu hai mùa cao điểm vàng là mùa Tựu trường (tháng 7–9) và mùa Tết (tháng 12–1), đồng thời đang mở rộng mạnh kênh Livestream TikTok Shop cho dòng sneaker trẻ. "
            "Dù tổng sản lượng đôi bán ra tăng khá, bộ phận Kinh doanh Số đang đối mặt với ba nghịch lý: nhiều mẫu bán chạy liên tục báo 'hết size phổ biến 38–42' trên kênh online trong khi tổng tồn kho cuối kỳ vẫn cao; các phiên Livestream giảm giá sâu kéo doanh thu lớn nhưng tỷ lệ hủy đơn/hoàn hàng vì lệch cỡ chân và chi phí thuê host ăn mòn gần hết lãi; và tệp phụ huynh mua giày trẻ em chưa được chăm sóc quay lại theo chu kỳ trẻ lớn chân (6–9 tháng)."
        ),
        "core_processes": [
            "Tiếp thị mùa vụ & Livestream thương mại: Chiến dịch Tựu trường / Tết / Ra mắt mẫu mới -> Livestream & Quảng cáo sàn -> Tư vấn chọn cỡ chân & Chốt đơn",
            "Điều phối tồn kho dải size O2O (Ship-from-Store / Click-and-Collect) và xử lý đổi cỡ giày 14 ngày",
            "Chăm sóc khách hàng gia đình & nhắc mua theo chu kỳ thay giày học đường/thể thao",
        ],
        "leader_quotes": [
            ("Anh Trung – Giám đốc Kinh doanh Bán lẻ Số", "Nhìn báo cáo tổng tồn kho cuối quý vẫn còn hàng chục nghìn đôi, vậy mà đội chạy quảng cáo lại kêu nhiều mẫu chủ lực hết sạch size vàng nên khách vào trang sản phẩm không bấm mua được, làm phí tiền click quảng cáo."),
            ("Chị Yến – Trưởng nhóm Livestream & Social Commerce", "Các phiên Mega Livestream thuê KOL ngoài với phí cố định cao và tung deal giảm sâu 35–40% tạo không khí rất sôi động. Còn tỷ lệ bom hàng hay trả hàng sau live thì ngành giày dép online ai chẳng bị khoảng 20%."),
            ("Anh Lâm – Quản lý Chuỗi Cửa hàng O2O", "Khách đặt online chọn nhận hoặc đổi size tại cửa hàng là cơ hội tốt để nhân viên quầy tư vấn bán thêm vớ thể thao, lót giày, chai vệ sinh giày, nhưng hiện hầu như cửa hàng chỉ đưa hộp giày cho khách ký nhận rồi về."),
            ("Chị Phương – Phụ trách CSKH & Vận hành Sàn", "Dòng mẫu mới `Hunter Street Pro v2` ra mắt đầu năm 2025 có phom mũi giày ôm hẹp hơn bản cũ nửa size, nhưng trên trang mô tả và tin nhắn mẫu vẫn gửi chung bảng quy đổi cm cũ nên khách mua về bị kích chân đòi đổi hàng loạt."),
            ("Anh Hải – Trưởng nhóm Performance Marketing", "Chúng tôi vẫn giữ nguyên ngân sách chạy quảng cáo đều cho mọi mã sản phẩm kể cả những mã trên web chỉ còn lẻ size 35 và 44, vì hệ thống quảng cáo chưa nối với bảng tồn size chi tiết."),
        ],
        "exec_questions": [
            "1. Lãng phí chi phí quảng cáo do đổ lưu lượng vào các sản phẩm đã đứt gãy dải size chủ lực (Out-of-Stock size 38–42) và lệch phân bổ dải size giữa kho Online với Cửa hàng đang gây thất thu bao nhiêu?",
            "2. Đánh giá hiệu quả tài chính thực sự (lợi nhuận ròng sau giá vốn, giảm giá, phí sàn, thù lao Host và chi phí hoàn hàng) giữa Livestream in-house (nhân viên nội bộ) và Mega Livestream thuê Host ngoài?",
            "3. Tác động định lượng của việc sai lệch bảng tư vấn phom size ở dòng `Hunter Street Pro v2` lên tỷ lệ hoàn đổi và đánh giá sao trên sàn?",
            "4. Cơ hội tăng doanh thu bán kèm phụ kiện chăm sóc giày (Cross-sell tất, xịt chống thấm, bọt vệ sinh) tại cửa hàng và trên giỏ hàng online lớn đến đâu?",
            "5. Phân tích chu kỳ mua lặp lại theo mùa Tựu trường – Tết của nhóm khách hàng Phụ huynh mua giày trẻ em/sandal học sinh?",
            "6. Xây dựng Kế hoạch Bán hàng số 90 ngày và Trợ lý Gemini Gems Tư vấn Chọn Size Giày chuẩn theo chiều dài bàn chân (cm) × Phom từng dòng sản phẩm & Xử lý đổi size O2O như thế nào?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Đo chân (cm) & Chọn đúng Size theo từng dòng phom giày (phân biệt rõ phom ôm `Hunter Street Pro v2` với phom tiêu chuẩn) + Gợi ý phụ kiện vệ sinh giày",
            "Trợ lý Gemini Gems Hỗ trợ Host Livestream & CSKH tra cứu nhanh Điểm khác biệt công nghệ đế/vải, Chính sách đổi size 14 ngày tại cửa hàng gần nhất & Kịch bản Xử lý Từ chối",
            "Trợ lý Gemini Gems Gợi ý Giày học đường / Thể thao theo độ tuổi & mục đích vận động cho phụ huynh mùa Tựu trường",
        ],
        "seed": 202607,
        "domain_type": "footwear_omnichannel",
    },

    # --------------------------------------------------------------------------
    # CASE 08: BASE.VN (NỀN TẢNG SAAS QUẢN TRỊ DOANH NGHIỆP - BÁN HÀNG TƯ VẤN B2B)
    # --------------------------------------------------------------------------
    {
        "case_num": "08",
        "folder": "08_BaseVN_SaaSB2B",
        "brand_upper": "NỀN TẢNG QUẢN TRỊ DOANH NGHIỆP BASE.VN",
        "brand_short": "Base.vn",
        "industry": "Phần mềm Quản trị Doanh nghiệp B2B SaaS & Bán hàng Tư vấn Giải pháp Số",
        "rfp_no": "RFP-PRJ101-08/2026",
        "issuer_unit": "Khối Tăng trưởng Khách hàng SME & Bán hàng Tư vấn B2B – Base.vn (giả định)",
        "contact_person": "Lương Tuấn Kiệt – Giám đốc Kinh doanh Khối Doanh nghiệp Vừa và Nhỏ (nhân vật giả định)",
        "budget_cap": "700 triệu đồng cho Kế hoạch Tăng trưởng 90 ngày (Giai đoạn 1)",
        "budget_num_mil": 700,
        "pilot_scope": "Phễu Inbound Digital Marketing & Bán hàng Tư vấn B2B cho phân khúc Doanh nghiệp SME (quy mô 20–300 nhân sự) với 4 bộ giải pháp: Quản trị Công việc (Work+), Nhân sự (HRM+), Bán hàng (CRM+) và Tài chính – Phê duyệt (Request/Finance)",
        "pilot_scale": "16 gói giải pháp thuê bao năm, ~12.000 Lead doanh nghiệp B2B (MQL/SQL), ~3.200 cuộc họp Demo tư vấn, ~1.450 hợp đồng thuê bao & gia hạn, đội 24 Chuyên viên Tư vấn B2B (SDR & Account Executive - AE)",
        "real_competitors": "MISA AMIS, 1Office, FastWork, Lark Suite, Odoo (các đối tác triển khai SME tại Việt Nam)",
        "public_sources_hint": "Báo cáo Chuyển đổi số Doanh nghiệp SME Việt Nam (Bộ KH&ĐT / VCCI / VINASA công khai), Website bảng giá & tài liệu Ebook công khai của các nền tảng SaaS B2B tại Việt Nam, LinkedIn & Meta Ad Library",
        "context_narrative": (
            "Trong bán hàng B2B SaaS, doanh nghiệp không chốt đơn ngay qua một cú nhấp chuột mà đi qua phễu tư vấn nhiều chặng: tải tài liệu Ebook / tham dự hội thảo trực tuyến Webinar (`TOFU`) -> đăng ký nhận Demo giải pháp (`MOFU`) -> chuyên viên `SDR` sàng lọc quy mô doanh nghiệp (`Lead Qualification`) -> chuyên viên `AE` họp Demo khai thác bài toán bằng kỹ thuật `SPIN`, báo giá và xử lý từ chối -> ký hợp đồng thuê bao năm (`BOFU`) và chăm sóc kích hoạt sử dụng để **gia hạn năm thứ 2 (`Renewal`)**. "
            "Năm 2025, lượng Lead tải tài liệu từ quảng cáo tăng mạnh nhưng tỷ lệ chuyển thành lịch hẹn Demo thực tế giảm, chu kỳ chốt hợp đồng kéo dài hơn và tỷ lệ doanh nghiệp SME không gia hạn hợp đồng sau năm đầu tiên ở một số nhóm ngành tăng đáng lo ngại."
        ),
        "core_processes": [
            "Phễu Inbound Marketing B2B: Ebook / Webinar / SEO Từ khóa nỗi đau quản trị (TOFU) -> Landing Page Đăng ký Demo (MOFU) -> SDR gọi sàng lọc trong giờ hành chính -> Chuyển SQL cho AE",
            "Quy trình Bán hàng Tư vấn Giải pháp B2B: Khảo sát nỗi đau SPIN -> Demo cá nhân hóa theo ngành của khách -> Đề xuất gói & Xử lý từ chối (giá, ngại nhân viên khó dùng, bảo mật) -> Đàm phán & Ký hợp đồng năm",
            "Triển khai bàn giao (Onboarding 30 ngày đầu), theo dõi mức độ sử dụng thực tế (Adoption) & Tái ký gia hạn năm kế tiếp",
        ],
        "leader_quotes": [
            ("Anh Kiệt – Giám đốc Kinh doanh Khối SME", "Chi phí thu hút một khách hàng doanh nghiệp mới (CAC) trong ngành phần mềm B2B rất tốn kém; doanh nghiệp chỉ thực sự có lãi lớn khi khách hàng dùng hiệu quả, gia hạn sang năm thứ 2, thứ 3 và mua mở rộng thêm phân hệ mới."),
            ("Chị Thảo – Trưởng phòng Inbound & Content Marketing", "Các chiến dịch quảng cáo tải 'Bộ 100 biểu mẫu Excel nhân sự miễn phí' trên Facebook thu về hàng nghìn email/SĐT mỗi quý với CPL rẻ kỷ lục. Đội SDR cứ chê Lead không chất lượng chứ số lượng chúng tôi giao vượt 130% KPI rồi."),
            ("Anh Dũng – Trưởng nhóm Phát triển Kinh doanh (SDR & AE)", "Nhiều khách đăng ký form Demo vào chiều thứ Sáu hoặc ngoài giờ, thứ Hai đội SDR gọi lại thì họ bảo đang họp hoặc quên mất đã đăng ký. Mà vào buổi Demo, cứ chiếu đủ 40 tính năng của phần mềm cho khách xem hết sự đồ sộ là tốt nhất rồi."),
            ("Chị Minh – Trưởng bộ phận Triển khai & Thành công Khách hàng (Customer Success)", "Một số hợp đồng ký mới cuối năm 2024 được AE chiết khấu sâu kèm hứa hẹn 'triển khai 3 ngày chạy trơn tru cho mọi phòng ban', đến khi vào vận hành thực tế doanh nghiệp dưới 15 nhân sự không có người phụ trách nên bỏ trống tài khoản rồi hủy gia hạn."),
            ("Anh Long – Phụ trách Kênh Đối tác & Hội thảo Webinar", "Các buổi Webinar chuyên đề quản trị theo ngành (Xây dựng, Phân phối, Dịch vụ) nhìn lượng người đăng ký không đông bằng tải biểu mẫu miễn phí nên Marketing đang định cắt giảm bớt ngân sách Webinar."),
        ],
        "exec_questions": [
            "1. Phân tích hiệu quả toàn phễu B2B (`Lead -> SQL đủ điều kiện -> Họp Demo -> Ký hợp đồng -> Gia hạn năm 2`) theo từng nguồn kênh (Tải biểu mẫu Excel đại trà, SEO tìm kiếm giải pháp, Webinar chuyên ngành, Giới thiệu): kênh nào mang lại giá trị hợp đồng ròng cao nhất?",
            "2. Nhóm khách hàng sai chân dung mục tiêu (ví dụ hộ kinh doanh/công ty quá nhỏ `< 15 nhân sự` chưa có quy trình) đang tiêu tốn bao nhiêu giờ Demo của đội AE nhưng có tỷ lệ chốt thấp và tỷ lệ hủy gia hạn năm sau cao gấp mấy lần?",
            "3. Thời gian SDR liên hệ sau khi khách điền form đăng ký Demo và lỗi 'Demo dàn trải tính năng không bám nỗi đau ngành' ảnh hưởng thế nào đến tỷ lệ thắng thầu (`Win Rate`)?",
            "4. Những lý do từ chối nào của Giám đốc SME (ngại nhân viên lớn tuổi khó dùng, chi phí thuê bao theo đầu người, lo bảo mật dữ liệu đám mây, muốn tùy chỉnh riêng) đang làm tắc nghẽn nhiều thương vụ nhất?",
            "5. Mối quan hệ giữa tỷ lệ kích hoạt tài khoản nhân viên trong 30 ngày đầu (`Onboarding Adoption %`) với quyết định gia hạn hợp đồng năm tiếp theo là gì?",
            "6. Thiết kế Kế hoạch Tăng trưởng B2B 90 ngày và Trợ lý Gemini Gems Tư vấn Sàng lọc Nhu cầu Sơ bộ theo Quy mô/Ngành & Hỗ trợ AE Tra cứu Kịch bản SPIN – Xử lý Từ chối B2B (không tự cam kết tính năng tùy chỉnh ngoài danh mục chuẩn) như thế nào?",
        ],
        "gem_suggestions": [
            "Trợ lý Gemini Gems Tư vấn Sơ bộ Gói Giải pháp Quản trị phù hợp theo Quy mô nhân sự & Nỗi đau vận hành của SME + Đặt lịch hẹn Demo với chuyên viên ngành",
            "Trợ lý Gemini Gems Cẩm nang Tác chiến cho SDR/AE: Tra cứu nhanh Câu hỏi SPIN theo ngành khách hàng, Bảng đối chiếu gói sản phẩm & Kịch bản Xử lý Từ chối B2B chuẩn mực",
            "Trợ lý Gemini Gems Hỗ trợ Khách hàng SME 30 ngày đầu (Onboarding): Giải đáp thao tác khởi tạo quy trình mẫu để tăng tỷ lệ kích hoạt người dùng",
        ],
        "seed": 202608,
        "domain_type": "saas_b2b",
    },
]
