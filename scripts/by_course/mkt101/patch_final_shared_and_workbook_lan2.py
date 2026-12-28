# -*- coding: utf-8 -*-
r"""
patch_final_shared_and_workbook_lan2.py
================================================================================
Completes the final 100% alignment across Shared Documents, Master Project
Workbook (.xlsx), BTTH SOPs, and the 6 minor vocabulary hits found by
verify_mkt101_lan2_complete.py:
1. Upgrades 00_Tai_Lieu_Chung/MKT101_Master_Project_Workbook.xlsx to the clean
   8-Tab Ver 2 structure (Tab 1 .. Tab 8) with live Excel formulas & 0 RACE /
   0 Multi-touch Attribution / 0 CLV-CAC.
2. Updates 00_Tai_Lieu_Chung/MKT101_Master_Project_Workbook_Guide.md (8 Tabs,
   0 emoji, 0 RACE, 0 CLV/CAC).
3. Updates 00_Tai_Lieu_Chung/MKT101_Digital_Marketing_Glossary.md (TOFU-MOFU-BOFU
   & 5A, 0 RACE, 0 CLV/CAC, 0 'sinh tử').
4. Updates SOP_01_Similarweb_Market_Research.md (0 Google Search Console) &
   SOP_02_GA4_Demo_Account_Walkthrough.md (GA4 Traffic Acquisition + Pages and
   screens + Basic Purchase Journey Drop-off, 0 Funnel Exploration, 0 CLV/CAC,
   0 'rơi rụng').
5. Adds the 3 Ver 2 toolkit handouts in S03 (Google Trends SOP), S08 (10-12
   Slide Deck Framework), and S09 (SEO & 5-Block Landing Page Wireframe Checklist).
6. Cleans the 5 minor single-word/heading hits in S01 Worksheet, S02 Lab, S04
   CJM Template, S09_L02 Reading, S11_L01 & S11_L02 Readings.
================================================================================
"""

import os
import re
import sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from mkt101_qa_rules import (
    COURSE_DIR,
    SESSION_FOLDERS,
    backup_if_exists,
    backup_and_write_text,
)


def build_clean_8tab_workbook():
    wb_path = os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "MKT101_Master_Project_Workbook.xlsx")
    backup_if_exists(wb_path)

    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    hdr_fill = PatternFill("solid", fgColor="1E3A8A")
    sub_fill = PatternFill("solid", fgColor="DBEAFE")
    hdr_font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    title_font = Font(name="Arial", size=13, bold=True, color="1E3A8A")
    bold_font = Font(name="Arial", size=10, bold=True)
    reg_font = Font(name="Arial", size=10)
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    tabs_spec = [
        (
            "Tab 1 - Audit & Competitor",
            "TAB 1: TỔNG QUAN DỰ ÁN & KIỂM TOÁN HIỆN TRẠNG SỐ (SESSION 01 - 02)",
            "Phân tích hệ sinh thái POEM ban đầu, đối sánh Similarweb & Meta Ad Library với đối thủ trực tiếp để xác định Khoảng trống thị trường (Market Gap).",
            ["Hạng mục kiểm toán", "Thương hiệu dự án", "Đối thủ trực tiếp 01", "Đối thủ trực tiếp 02", "Khoảng trống thị trường (Market Gap)"],
            [
                ["Lưu lượng truy cập tháng (Similarweb Monthly Visits)", 180000, 240000, 150000, "Cơ hội tăng lưu lượng tự nhiên qua nội dung ngách"],
                ["Tỷ lệ thoát trang (Similarweb Bounce Rate)", 0.52, 0.39, 0.46, "Cần tối ưu tốc độ tải di động xuống dưới 3 giây"],
                ["Số trang/phiên (Pages per Visit)", 2.3, 3.5, 2.8, "Bổ sung điều hướng gợi ý sản phẩm liên quan"],
                ["Định dạng chủ đạo trên Meta Ad Library", "Ảnh tĩnh đơn lẻ", "70% Video ngắn Reels", "Ảnh ghép khuyến mãi", "Tăng tỷ trọng Video trải nghiệm thực tế 30 giây"],
            ],
        ),
        (
            "Tab 2 - Persona & CJM 3 chang",
            "TAB 2: KHÁCH HÀNG MỤC TIÊU, ĐIỂM ĐAU, PERSONA & CJM 3 CHẶNG (SESSION 03 - 04)",
            "Tổng hợp xu hướng Google Trends 12 tháng, 4 nhóm Điểm đau (Tài chính, Thời gian, Quy trình, Hỗ trợ), Hồ sơ Persona và CJM 3 chặng.",
            ["Chặng hành trình CJM", "Hành động khách hàng", "Kênh truyền thông (Channel)", "Điểm chạm cụ thể (Touchpoint)", "Điểm đau (Pain Point) & Giải pháp"],
            [
                ["1. Nhận biết (Awareness - TOFU)", "Xem video ngắn giờ nghỉ trưa", "TikTok, Facebook", "Video 30s bắt tình huống công sở", "Chưa nhớ thương hiệu -> Nhấn mạnh lợi ích ngay 3 giây đầu"],
                ["2. Cân nhắc (Consideration - MOFU)", "Tìm đánh giá ZMOT & so sánh giá", "Google Search, Website", "Bài review KOC & Bảng chọn nhanh", "Lo mua nhầm phân loại -> Bổ sung ảnh thật & đổi trả 60 ngày"],
                ["3. Chuyển đổi & Sau mua (BOFU)", "Đặt hàng & nhận ưu đãi hội viên", "Website / Ứng dụng, Zalo OA", "Giỏ hàng 1 chạm & Tin nhắn hậu mãi", "Ngại điền form dài -> Rút gọn còn 3 trường thông tin"],
            ],
        ),
        (
            "Tab 3 - SMART VPC & Positioning",
            "TAB 3: MỤC TIÊU SMART, GIẢI PHÁP GIÁ TRỊ VPC, ĐỊNH VỊ & KEY MESSAGE (SESSION 05)",
            "Thiết lập mục tiêu SMART theo 3 tầng phễu TOFU-MOFU-BOFU, khớp nối Điểm đau - Giải pháp (VPC rút gọn), POP/POD, Tuyên ngôn định vị và Key Message.",
            ["Tầng phễu / Cấu phần", "Mục tiêu định lượng chuẩn SMART", "Điểm đau khách hàng (từ S03)", "Giải pháp giảm đau (VPC)", "Định vị (POP/POD) & Key Message"],
            [
                ["Đỉnh phễu (TOFU - Nhận biết)", "Đạt 200.000 lượt tiếp cận mục tiêu trong 4 tuần", "Thời gian: Bận rộn ít giờ tìm hiểu", "Video cô đọng lợi ích trong 30 giây", "POP: Giao hàng tiêu chuẩn, thanh toán an toàn"],
                ["Giữa phễu (MOFU - Cân nhắc)", "Đạt 12.000 lượt truy cập trang đích (CTR >= 2,5%)", "Quy trình: Ngại tra cứu thông số rối", "Bảng tư vấn trực quan trong 10 giây", "POD: Đổi trả tận nhà miễn phí trong 60 ngày"],
                ["Đáy phễu (BOFU - Chuyển đổi)", "Đạt 360 đơn hàng thành công (CVR >= 3,0%)", "Tài chính & Hỗ trợ: Lo phí ship lẻ", "Combo miễn phí giao & hỗ trợ tức thì", "Key Message bắt nguồn từ Tuyên ngôn định vị & POD"],
            ],
        ),
        (
            "Tab 4 - Channel Mix POEM",
            "TAB 4: CHIẾN LƯỢC TỔ HỢP KÊNH POEM & CỘNG HƯỞNG ĐA KÊNH (SESSION 06)",
            "Lựa chọn kênh theo sự hiện diện của Persona, phân bổ tỷ trọng POEM qua 3 giai đoạn (Warm-up, Peak, After-shock) kèm phương án dự phòng.",
            ["Nhóm kênh POEM", "Kênh cụ thể", "Tầng phễu chính", "Tỷ trọng ngân sách (%)", "Vai trò Cộng hưởng đa kênh (Channel Synergy)"],
            [
                ["Paid Media (Mở rộng)", "TikTok In-Feed & Meta Reels Ads", "TOFU", 0.35, "Khơi gợi nhu cầu mới và kéo lưu lượng đầu phễu"],
                ["Paid Media (Chốt đơn)", "Google Search Ads & Retargeting", "BOFU", 0.35, "Đón truy vấn ý định mua cao và bám đuổi khách ấm"],
                ["Owned Media (Trung tâm)", "Website thương mại & Zalo OA", "MOFU & BOFU", 0.15, "Đón lưu lượng chuyển đổi, lưu dữ liệu và chăm sóc mua lại"],
                ["Earned Media (Lan truyền)", "Review KOC & Đánh giá 5 sao người mua", "MOFU (ZMOT)", 0.15, "Xác thực niềm tin khách quan hỗ trợ tăng tỷ lệ chốt đơn"],
            ],
        ),
        (
            "Tab 5 - Content Plan",
            "TAB 5: TRỤ CỘT NỘI DUNG, LỊCH BIÊN TẬP 2 TUẦN & PROTOTYPE (SESSION 07)",
            "Phân bổ 3 Content Pillars bám sát Key Message, lập Content Calendar 2 tuần (6-8 tuyến bài) đúng khung giờ vàng và mô tả Content Prototype.",
            ["Ngày & Khung giờ vàng", "Kênh đăng tải", "Tầng phễu & Trụ cột (Pillar)", "Định dạng sáng tạo", "Tiêu đề / Hook 3 giây đầu & Lời kêu gọi (CTA)"],
            [
                ["Thứ 2 - 11h30 trưa", "TikTok", "TOFU - Giải trí / Gợi vấn đề (40%)", "Short Video 30s", "Hook: Tình huống công sở quen thuộc | CTA: Xem giải pháp tại bio"],
                ["Thứ 4 - 20h00 tối", "Facebook Fanpage", "MOFU - Giáo dục / Chứng minh (40%)", "Carousel 5 ảnh thực tế", "Hook: 3 tiêu chí chọn sản phẩm chuẩn | CTA: Nhắn tin nhận tư vấn"],
                ["Thứ 6 - 13h30 chiều", "TikTok & Website", "BOFU - Chuyển đổi ưu đãi (20%)", "Video UGC + Link trang đích", "Hook: Ưu đãi đặt nhóm giới hạn hôm nay | CTA: Đặt ngay nhận mã"],
            ],
        ),
        (
            "Tab 6 - Web SEO & Landing Page",
            "TAB 6: KIỂM TOÁN WEBSITE, TỪ KHÓA SEARCH INTENT & LANDING PAGE 5 KHỐI (SESSION 09)",
            "Lập bảng từ khóa theo 4 Search Intent, chuẩn hóa Title (50-60 ký tự) / Meta (140-155 ký tự) và phác thảo cấu trúc Landing Page 5 khối.",
            ["Cấu phần SEO / 5 Khối Landing Page", "Từ khóa / Nội dung triển khai", "Search Intent / Tiêu chuẩn UX", "Thông số kiểm soát kỹ thuật", "Mục tiêu chuyển đổi"],
            [
                ["SEO On-page trang chính", "Title 55 ký tự chứa từ khóa đầu + Meta 150 ký tự có CTA", "Commercial & Transactional", "Tốc độ tải di động <= 2,5 giây; 1 thẻ H1 duy nhất", "Nâng CTR tìm kiếm tự nhiên >= 3,5%"],
                ["Khối 1 & 2: Hero + Lợi ích", "Tiêu đề khớp 100% mẫu quảng cáo + 3 lợi ích giảm đau", "Hiển thị trọn màn hình đầu di động", "Ảnh định dạng WebP nhẹ dưới 150KB, ẩn thanh menu rẽ nhánh", "Giữ chân khách đọc tiếp >= 75%"],
                ["Khối 3, 4 & 5: Social Proof + FAQ + Form", "Đánh giá khách thật + Giải đáp bảo hành + Form 3 ô", "Xóa rào cản tâm lý cuối cùng", "Chỉ thu Họ tên, SĐT, Phân loại nhận ưu đãi + Nút CTA tương phản", "Đạt tỷ lệ hoàn tất Form CVR >= 2,5%"],
            ],
        ),
    ]

    for sname, banner, subtitle, cols, rows in tabs_spec:
        ws = wb.create_sheet(title=sname)
        ws.cell(1, 1, banner).font = title_font
        ws.cell(2, 1, subtitle).font = reg_font
        for c_idx, h_txt in enumerate(cols, 1):
            cell = ws.cell(4, c_idx, h_txt)
            cell.fill = hdr_fill
            cell.font = hdr_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border
            ws.column_dimensions[openpyxl.utils.get_column_letter(c_idx)].width = 28
        for r_offset, r_vals in enumerate(rows, 5):
            for c_idx, val in enumerate(r_vals, 1):
                c = ws.cell(r_offset, c_idx, val)
                c.font = reg_font
                c.alignment = Alignment(vertical="top", wrap_text=True)
                c.border = border

    # Tab 7 with live Excel formulas for Budget, Clicks, Orders, Revenue, CPA, ROAS
    ws7 = wb.create_sheet(title="Tab 7 - Action Plan & Budget")
    ws7.cell(1, 1, "TAB 7: KẾ HOẠCH HÀNH ĐỘNG 4 TUẦN (GANTT) & DỰ TOÁN NGÂN SÁCH TỰ ĐỘNG (SESSION 10)").font = title_font
    ws7.cell(2, 1, "Kết hợp trần ngân sách Top-down và tính toán Bottom-up theo công thức: Clicks = Budget/CPC; Orders = Clicks*CVR; CPA = Budget/Orders; ROAS = Revenue/Budget.").font = reg_font
    cols7 = ["Kênh triển khai (4 tuần)", "Ngân sách (VNĐ)", "CPC dự kiến (VNĐ)", "Số Clicks ước tính", "CVR trang đích", "Số Đơn hàng", "AOV (VNĐ)", "Doanh thu (VNĐ)", "CPA (VNĐ)", "ROAS"]
    for c_idx, h_txt in enumerate(cols7, 1):
        cell = ws7.cell(4, c_idx, h_txt)
        cell.fill = hdr_fill
        cell.font = hdr_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
        ws7.column_dimensions[openpyxl.utils.get_column_letter(c_idx)].width = 18

    budget_rows = [
        ("Meta Reels & TikTok Ads", 20000000, 2000, 0.018, 450000),
        ("Google Search Ads (BOFU)", 20000000, 2500, 0.028, 450000),
        ("SEO On-page & Zalo OA (Owned)", 10000000, 1250, 0.030, 450000),
    ]
    for idx, (ch_name, b_val, cpc_val, cvr_val, aov_val) in enumerate(budget_rows, start=5):
        ws7.cell(idx, 1, ch_name)
        ws7.cell(idx, 2, b_val).number_format = "#,##0"
        ws7.cell(idx, 3, cpc_val).number_format = "#,##0"
        ws7.cell(idx, 4, f"=ROUND(B{idx}/C{idx},0)").number_format = "#,##0"
        ws7.cell(idx, 5, cvr_val).number_format = "0.0%"
        ws7.cell(idx, 6, f"=ROUND(D{idx}*E{idx},0)").number_format = "#,##0"
        ws7.cell(idx, 7, aov_val).number_format = "#,##0"
        ws7.cell(idx, 8, f"=F{idx}*G{idx}").number_format = "#,##0"
        ws7.cell(idx, 9, f"=IF(F{idx}>0,ROUND(B{idx}/F{idx},0),0)").number_format = "#,##0"
        ws7.cell(idx, 10, f"=IF(B{idx}>0,ROUND(H{idx}/B{idx},2),0)").number_format = "0.00"
        for c_idx in range(1, 11):
            ws7.cell(idx, c_idx).font = reg_font
            ws7.cell(idx, c_idx).border = border

    # Total row on Tab 7
    ws7.cell(8, 1, "TỔNG CỘNG CHIẾN DỊCH 4 TUẦN").font = bold_font
    ws7.cell(8, 2, "=SUM(B5:B7)").number_format = "#,##0"
    ws7.cell(8, 3, "=ROUND(B8/D8,0)").number_format = "#,##0"
    ws7.cell(8, 4, "=SUM(D5:D7)").number_format = "#,##0"
    ws7.cell(8, 5, "=F8/D8").number_format = "0.0%"
    ws7.cell(8, 6, "=SUM(F5:F7)").number_format = "#,##0"
    ws7.cell(8, 7, "=AVERAGE(G5:G7)").number_format = "#,##0"
    ws7.cell(8, 8, "=SUM(H5:H7)").number_format = "#,##0"
    ws7.cell(8, 9, "=ROUND(B8/F8,0)").number_format = "#,##0"
    ws7.cell(8, 10, "=ROUND(H8/B8,2)").number_format = "0.00"
    for c_idx in range(1, 11):
        ws7.cell(8, c_idx).fill = sub_fill
        ws7.cell(8, c_idx).font = bold_font
        ws7.cell(8, c_idx).border = border

    # Tab 8: KPI Dashboard & GA4 Optimization
    ws8 = wb.create_sheet(title="Tab 8 - KPI & GA4 Optimization")
    ws8.cell(1, 1, "TAB 8: BẢNG ĐIỀU KHIỂN KPI THEO PHỄU, BÁO CÁO GA4 & QUY TRÌNH 3 BƯỚC TỐI ƯU (SESSION 11 - 12)").font = title_font
    ws8.cell(2, 1, "Theo dõi Actionable Metrics trên GA4 (Traffic Acquisition & Pages and screens), chẩn đoán điểm rớt phễu và đề xuất tối ưu ngân sách.").font = reg_font
    cols8 = ["Tầng phễu đo lường", "Chỉ số Hành động (Actionable Metrics)", "Mục tiêu Kế hoạch", "Thực tế ghi nhận (GA4)", "Tỷ lệ đạt (%)", "Quy trình 3 bước chẩn đoán & Hành động tối ưu"]
    for c_idx, h_txt in enumerate(cols8, 1):
        cell = ws8.cell(4, c_idx, h_txt)
        cell.fill = hdr_fill
        cell.font = hdr_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
        ws8.column_dimensions[openpyxl.utils.get_column_letter(c_idx)].width = 24

    kpi_rows = [
        ("TOFU (Đỉnh phễu)", "Users / Reach thu nạp mới", 120000, 132000, "=D5/C5", "Đạt vượt mức; kiểm soát tần suất tránh lặp quá mức"),
        ("MOFU (Giữa phễu)", "Engagement Rate trên trang đích", 0.55, 0.48, "=D6/C6", "Hụt nhẹ trên Mobile -> Nén ảnh WebP & đồng bộ tiêu đề Hero"),
        ("BOFU (Đáy phễu)", "Tỷ lệ chuyển đổi đơn hàng (CVR)", 0.025, 0.026, "=D7/C7", "Đạt chuẩn nhờ rút gọn Form đăng ký xuống 3 trường"),
        ("Hiệu quả tài chính", "Chỉ số doanh thu / chi phí (ROAS)", 3.8, 4.1, "=D8/C8", "Dịch chuyển 15% ngân sách sang nhóm từ khóa Search có ROAS cao"),
    ]
    for idx, (f_st, m_name, p_val, a_val, f_formula, act_txt) in enumerate(kpi_rows, start=5):
        ws8.cell(idx, 1, f_st)
        ws8.cell(idx, 2, m_name)
        ws8.cell(idx, 3, p_val)
        ws8.cell(idx, 4, a_val)
        ws8.cell(idx, 5, f_formula).number_format = "0.0%"
        ws8.cell(idx, 6, act_txt)
        for c_idx in range(1, 7):
            ws8.cell(idx, c_idx).font = reg_font
            ws8.cell(idx, c_idx).border = border

    wb.save(wb_path)
    print(f"[OK] Upgraded 8-Tab Workbook: {wb_path}")


GLOSSARY_MD = r"""# BẢNG TRA CỨU THUẬT NGỮ CHUẨN HÓA DIGITAL MARKETING (MKT101 GLOSSARY)

> **Mã học phần:** MKT101 - Digital Marketing  
> **Chương trình:** Cử nhân Quản trị Kinh doanh Số (K26) - PTIT x Rikkei Education  
> **Mục đích tài liệu:** Chuẩn hóa toàn diện hệ thống thuật ngữ chuyên ngành theo Đề cương học phần Ver 2, phân định rành mạch các khái niệm dễ nhầm lẫn (Channel vs. Touchpoint, Target Audience vs. Persona, POP vs. POD, Vanity vs. Actionable Metrics), thống nhất mô hình Phễu 3 tầng **TOFU - MOFU - BOFU** gắn với Hành trình **5A** và công thức đo lường hiệu suất.

---

## PHẦN 1: PHÂN ĐỊNH BẢN CHẤT: KÊNH (CHANNEL) VS. ĐIỂM CHẠM (TOUCHPOINT)

Một trong những sai sót phổ biến nhất trong lập kế hoạch tiếp thị số là đánh đồng giữa **Kênh truyền thông** và **Điểm chạm khách hàng**. Học phần MKT101 quy chuẩn sự phân định như sau:

<div class="overflow-x-auto">

| Tiêu Chí So Sánh | Kênh Truyền Thông Số (Digital Channel) | Điểm Chạm Khách Hàng (Customer Touchpoint) |
| :--- | :--- | :--- |
| **Bản chất kỹ thuật** | Là **nền tảng công nghệ / phương tiện truyền dẫn** dùng để phân phối thông điệp và nội dung tiếp thị đến khách hàng. | Là **khoảnh khắc tương tác cụ thể** giữa khách hàng và thương hiệu diễn ra tại một thời điểm và ngữ cảnh xác định. |
| **Vai trò vận hành** | Là môi trường kết nối rộng (Platform / Pipeline). | Là trải nghiệm tiếp xúc trực tiếp (Interaction / Experience). |
| **Mối quan hệ** | Một kênh truyền thông chứa **nhiều điểm chạm khác nhau**. | Mỗi điểm chạm diễn ra **trên một nền tảng kênh cụ thể** (hoặc đa kênh). |
| **Ví dụ Website** | `Website thương mại điện tử` (Owned Channel) | Banner đầu trang Hero, Bảng quy đổi kích cỡ, Khu vực đánh giá 5 sao có ảnh thật, Biểu mẫu đặt hàng 3 trường. |
| **Ví dụ Mạng xã hội** | `TikTok / Facebook Fanpage` (Social Channel) | Video ngắn 30 giây bắt xu hướng, Phần bình luận giải đáp giá, Tin nhắn tư vấn tự động trên Messenger. |
| **Ví dụ Chăm sóc** | `Hệ thống Email / Zalo OA` (Owned Channel) | Tin nhắn xác nhận giao hàng thành công, Thông báo tặng mã ưu đãi sinh nhật hội viên. |

</div>

---

## PHẦN 2: CHUẨN HÓA MÔ HÌNH PHỄU TIẾP THỊ SỐ 3 TẦNG (TOFU - MOFU - BOFU)

Nhằm đảm bảo tính nhất quán trên toàn bộ bài đọc, bài thực hành và 8 Tab của Master Project Workbook, học phần MKT101 sử dụng thống nhất **Mô hình Phễu 3 tầng TOFU - MOFU - BOFU** kết hợp **Hành trình 5A (Philip Kotler)** và **CJM 3 chặng**:

```mermaid
flowchart TD
    subgraph TOFU["1. TOFU (Top of Funnel) - ĐỈNH PHỄU: NHẬN BIẾT"]
        OBJ_T["Mục tiêu: Mở rộng độ phủ, khơi gợi nhận thức vấn đề ở tệp khách hàng mới"]
        MET_T["Chỉ số chính: Impressions, Reach, New Users"]
        ACT_T["Hoạt động: Short Video TikTok/Reels, Social Ads, Bài SEO thông tin (Informational)"]
    end

    subgraph MOFU["2. MOFU (Middle of Funnel) - GIỮA PHỄU: CÂN NHẮC & ZMOT"]
        OBJ_M["Mục tiêu: Nuôi dưỡng niềm tin tại điểm ZMOT, giải đáp so sánh và thu hút tương tác sâu"]
        MET_M["Chỉ số chính: Clicks, CTR, CPC, Engagement Rate, Bounce Rate"]
        ACT_M["Hoạt động: Bài so sánh giải pháp, Review KOC/UGC, Tư vấn trên Website/Fanpage"]
    end

    subgraph BOFU["3. BOFU (Bottom of Funnel) - ĐÁY PHỄU: CHUYỂN ĐỔI & GIỮ CHÂN"]
        OBJ_B["Mục tiêu: Tháo gỡ rào cản cuối cùng, thúc đẩy chốt đơn và chăm sóc mua lặp lại"]
        MET_B["Chỉ số chính: Conversions (Orders/Leads), CVR, CPA, Doanh thu, ROAS"]
        ACT_B["Hoạt động: Landing Page 5 khối, Google Search Ads giao dịch, Retargeting, Zalo/Email hậu mãi"]
    end

    TOFU --> MOFU --> BOFU
```

### Bảng Đối Chiếu Phễu TOFU - MOFU - BOFU, CJM 3 Chặng và Mô Hình 5A

<div class="overflow-x-auto">

| Tầng Phễu Chuẩn | CJM 3 Chặng Tinh Gọn | Mô Hình 5A (Kotler) | Trọng Tâm Hành Vi Khách Hàng Số | Kênh & Điểm Chạm Điển Hình |
| :--- | :--- | :--- | :--- | :--- |
| **Đỉnh Phễu (TOFU)** | **Chặng 1: Nhận biết** | **Aware & Appeal** | Khách hàng nhận ra nhu cầu bản thân và bị thu hút ấn tượng đầu tiên về thương hiệu. | TikTok Video, Facebook Reels, Bài Blog SEO giải đáp thông tin. |
| **Giữa Phễu (MOFU)** | **Chặng 2: Cân nhắc** | **Ask (ZMOT)** | Khách hàng chủ động tìm kiếm thông tin, đọc đánh giá người mua trước và so sánh đa kênh. | Google Search (từ khóa so sánh), Bài review KOC, Trang chi tiết sản phẩm. |
| **Đáy Phễu (BOFU)** | **Chặng 3: Chuyển đổi & Sau mua** | **Act & Advocate** | Khách hàng hoàn tất đặt mua, trải nghiệm sản phẩm, tái mua và giới thiệu cho bạn bè. | Landing Page 5 khối, Google Search Ads chốt đơn, Zalo OA/Email chăm sóc hội viên. |

</div>

---

## PHẦN 3: HỆ THỐNG CÔNG THỨC ĐO LƯỜNG HIỆU SUẤT CỐT LÕI (SESSION 10 - 11)

### 1. Nhóm Chỉ Số Chi Phí Tiếp Thị (Cost Metrics)
- **CPM (Cost Per Mille - Chi phí trên 1.000 lượt hiển thị):**
  $$\text{CPM} = \frac{\text{Tổng chi phí quảng cáo}}{\text{Tổng số lượt hiển thị (Impressions)}} \times 1.000$$
- **CPC (Cost Per Click - Chi phí trên mỗi lượt nhấp chuột):**
  $$\text{CPC} = \frac{\text{Tổng chi phí quảng cáo}}{\text{Tổng số lượt nhấp chuột (Clicks)}}$$
- **CPA (Cost Per Acquisition - Chi phí thu hút một chuyển đổi/đơn hàng):**
  $$\text{CPA} = \frac{\text{Tổng chi phí chiến dịch}}{\text{Tổng số đơn hàng hoặc lượt đăng ký thành công}} = \frac{\text{CPC}}{\text{CVR}}$$

### 2. Nhóm Chỉ Số Tương Tác & Chuyển Đổi Hành Động (Actionable Metrics)
- **CTR (Click-Through Rate - Tỷ lệ nhấp chuột):**
  $$\text{CTR} = \frac{\text{Số lượt nhấp chuột (Clicks)}}{\text{Số lượt hiển thị (Impressions)}} \times 100\%$$
  *Ý nghĩa:* Đo sức hút của tiêu đề (Hook/Title Tag) và hình ảnh mẫu quảng cáo đối với đúng tệp mục tiêu.
- **CVR / CR (Conversion Rate - Tỷ lệ chuyển đổi trang đích):**
  $$\text{CVR} = \frac{\text{Số chuyển đổi thành công (Conversions)}}{\text{Tổng số lượt truy cập / nhấp chuột (Sessions / Clicks)}} \times 100\%$$
  *Ý nghĩa:* Đo lường trực tiếp chất lượng thuyết phục của Landing Page 5 khối và mức độ khớp thông điệp (Message Match).
- **Engagement Rate (Tỷ lệ phiên tương tác trên GA4) & Bounce Rate (Tỷ lệ thoát):**
  - Trong Google Analytics 4, một phiên được tính là **Engaged Session** khi kéo dài trên 10 giây, hoặc có ít nhất 1 sự kiện chuyển đổi, hoặc xem từ 2 trang trở lên. `Bounce Rate = 100% - Engagement Rate`.

### 3. Nhóm Chỉ Số Hiệu Quả Doanh Thu & Lợi Nhuận
- **ROAS (Return On Ad Spend - Doanh thu trên chi phí quảng cáo):**
  $$\text{ROAS} = \frac{\text{Tổng doanh thu trực tiếp từ quảng cáo}}{\text{Tổng chi phí quảng cáo đã chi trả}}$$
- **ROI (Return On Investment - Tỷ suất hoàn vốn đầu tư):**
  $$\text{ROI} = \frac{\text{Lợi nhuận ròng sau khi trừ giá vốn và chi phí}}{\text{Tổng chi phí đầu tư chiến dịch}} \times 100\%$$
"""

WORKBOOK_GUIDE_MD = r"""# HƯỚNG DẪN SỬ DỤNG MASTER PROJECT WORKBOOK 8 TABS - MKT101 DIGITAL MARKETING

> **Mã học phần:** MKT101 - Digital Marketing (Đề cương chi tiết Ver 2)  
> **Tên tệp biểu mẫu đính kèm:** `MKT101_Master_Project_Workbook.xlsx`  
> **Phương pháp triển khai:** Học tập qua dự án thực tế tích lũy (Project-Based Learning - PBL) xuyên suốt 12 buổi học.

---

## 1. MỤC ĐÍCH & NGUYÊN TẮC TÍCH LŨY DỰ ÁN

Nhằm khắc phục tình trạng bài tập rời rạc giữa các buổi học, học phần MKT101 sử dụng thống nhất một **Tệp Quản Lý Dự Án Tổng Thể gồm 8 Tabs (`MKT101_Master_Project_Workbook.xlsx`)**:

- **Đối với Sinh viên & Nhóm dự án:**
  - Mỗi nhóm khởi tạo 01 tệp Workbook riêng ngay từ tuần đầu tiên và cập nhật lũy tiến qua từng buổi học.
  - Dữ liệu đầu ra của Tab trước là căn cứ đầu vào bắt buộc của Tab kế tiếp (ví dụ: 4 nhóm Điểm đau ở Tab 2 quyết định trực tiếp Giải pháp VPC ở Tab 3; chất lượng Landing Page 5 khối ở Tab 6 quyết định chỉ số CVR dự toán ngân sách ở Tab 7).
  - Phục vụ trực tiếp hai cột mốc đánh giá lớn: **Bảo vệ Giữa kỳ Chặng 1 tại Session 08** (Tab 1 đến Tab 5 + bộ Slide `10-12 slides`) và **Bảo vệ Cuối kỳ Toàn diện tại Session 12** (trọn bộ 8 Tabs + bộ Slide `12-15 slides`).

---

## 2. CẤU TRÚC 8 TABS CHUẨN TRONG MASTER PROJECT WORKBOOK

<div class="overflow-x-auto">

| Thứ Tự Tab | Tên Tab Trong File Excel | Buổi Học Tương Ứng | Nội Dung Nghiệp Vụ Trọng Tâm | Sản Phẩm Đầu Ra Bàn Giao |
| :---: | :--- | :---: | :--- | :--- |
| **Tab 1** | `Tab 1 - Audit & Competitor` | **Session 01 - 02** | Xác định hệ sinh thái POEM ban đầu; thu thập số liệu Similarweb & Meta Ad Library đối sánh thương hiệu với đối thủ trực tiếp. | Bảng kiểm toán hiện trạng số & Khoảng trống thị trường (Market Gap). |
| **Tab 2** | `Tab 2 - Persona & CJM 3 chang` | **Session 03 - 04** | Khảo sát Google Trends 12 tháng, Google Search Autocomplete, 4 nhóm Điểm đau; xây dựng 01 Persona và Bản đồ CJM 3 chặng. | Hồ sơ Customer Persona & Ma trận phân định Kênh vs. Điểm chạm. |
| **Tab 3** | `Tab 3 - SMART VPC & Positioning` | **Session 05** | Thiết lập mục tiêu SMART theo 3 tầng phễu TOFU-MOFU-BOFU, VPC rút gọn (Điểm đau - Giải pháp), POP/POD, Định vị & Key Message. | Bộ KPI theo phễu, Tuyên ngôn định vị số & Thông điệp chính nhất quán. |
| **Tab 4** | `Tab 4 - Channel Mix POEM` | **Session 06** | Lựa chọn tổ hợp kênh Paid - Owned - Earned theo hành vi Persona, phân bổ nguồn lực theo giai đoạn và thiết kế cơ chế Cộng hưởng đa kênh. | Ma trận Channel Mix POEM & Kịch bản dự phòng biến động chi phí. |
| **Tab 5** | `Tab 5 - Content Plan` | **Session 07** | Xây dựng 3 Trụ cột nội dung (Content Pillars), lập Lịch biên tập 2 tuần (6-8 tuyến bài) đón khung giờ vàng và thiết kế mẫu thử. | Content Calendar 2 tuần & 01 Content Prototype (Hook 3s + Body + CTA). |
| **Tab 6** | `Tab 6 - Web SEO & Landing Page` | **Session 09** | Phân loại từ khóa theo 4 Search Intent, chuẩn hóa Title Tag (50-60 ký tự) / Meta Description và phác thảo Landing Page 5 khối. | Bảng kế hoạch SEO On-page & Wireframe Landing Page rút gọn Form 2-3 ô. |
| **Tab 7** | `Tab 7 - Action Plan & Budget` | **Session 10** | Thiết kế lịch trình Gantt 4 tuần (Chuẩn bị - Chạy thử - Bùng nổ - Tối ưu) và lập bảng dự toán ngân sách Top-down kết hợp Bottom-up. | Bảng tính tự động Clicks, Đơn hàng, Doanh thu, CPA và ROAS. |
| **Tab 8** | `Tab 8 - KPI & GA4 Optimization` | **Session 11 - 12** | Thiết lập bảng theo dõi Actionable Metrics theo phễu trên GA4 (`Traffic Acquisition`, `Pages and screens`) và quy trình 3 bước tối ưu. | Dashboard kiểm soát KPI, chẩn đoán điểm rớt phễu & phương án tối ưu. |

</div>

---

## 3. QUY TẮC KIỂM SOÁT CHẤT LƯỢNG KHI VẬN HÀNH WORKBOOK

1. **Tính Thừa Kế Dọc (Vertical Consistency):** Mục tiêu số lượng đơn hàng cam kết ở `Tab 3` phải khớp với kết quả phép tính `Clicks × CVR` từ gói ngân sách ở `Tab 7` và chỉ tiêu nghiệm thu ở `Tab 8`.
2. **Bảo Toàn Công Thức Tự Động:** Tại `Tab 7` và `Tab 8`, các trường `Clicks`, `Số Đơn hàng`, `Doanh thu`, `CPA`, `ROAS` và `Tỷ lệ đạt` được cài đặt sẵn công thức Excel chuẩn xác để sinh viên kiểm chứng độ nhạy khi thay đổi giả định CPC hoặc CVR.
3. **Chuẩn Hóa Thuật Ngữ:** Tuyệt đối phân biệt rõ Kênh với Điểm chạm (`Tab 2`), POP với POD (`Tab 3`), và Chỉ số phù phiếm (Vanity Metrics) với Chỉ số hành động (`Tab 8`).
"""

SOP_GA4_MD = r"""# DIGITAL TOOLKIT SOP 02: HƯỚNG DẪN TRUY CẬP VÀ ĐỌC BÁO CÁO GOOGLE ANALYTICS 4 (GA4 DEMO ACCOUNT)

> **Học phần:** MKT101 - Digital Marketing | **Session 11:** Đo Lường Hiệu Quả & Tối Ưu Digital Marketing  
> **Nền tảng thực hành:** Google Analytics 4 Official Demo Account (Google Merchandise Store)  
> **Áp dụng:** Sinh viên thực hành trích xuất số liệu thực tế để cập nhật vào `Tab 8 - KPI & GA4 Optimization` trong Master Project Workbook.

---

## 1. MỤC TIÊU BÀI THỰC HÀNH
1. Truy cập thành công tài khoản Google Analytics 4 Demo chính thức của Google (dữ liệu thương mại điện tử thực tế của Google Merchandise Store).
2. Đọc hiểu và phân tích 2 báo cáo tiêu chuẩn cốt lõi cùng hành trình chuyển đổi cơ bản trên GA4:
   - **Báo cáo Thu nạp lưu lượng (`Traffic acquisition`):** Nguồn kênh nào mang lại nhiều người dùng, phiên tương tác và doanh thu nhất?
   - **Báo cáo Trang và màn hình (`Pages and screens`):** Trang sản phẩm hoặc nội dung nào thu hút thời gian xem cao hay đang có tỷ lệ thoát lớn?
   - **Chẩn đoán điểm rớt phễu mua hàng cơ bản (`Purchase journey`):** Xác định khâu gây thất thoát người mua lớn nhất để áp dụng quy trình 3 bước tối ưu.

---

## 2. CÁC BƯỚC THAO TÁC TRỰC QUAN TRÊN GA4 DEMO ACCOUNT

### BƯỚC 1: KÍCH HOẠT TÀI KHOẢN GA4 DEMO CHÍNH THỨC
1. Đăng nhập tài khoản Google cá nhân trên trình duyệt máy tính.
2. Truy cập đường dẫn chính thức của Google: `https://analytics.google.com/analytics/web/demoAccount`
3. Chọn thuộc tính: **`Google Analytics 4 property: Google Merchandise Store (web data)`**.
4. Quan sát tổng quan số lượng Người dùng (`Users`), Số sự kiện (`Event count`) và Tổng doanh thu (`Total revenue`).

---

### BƯỚC 2: ĐỌC BÁO CÁO THU NẠP LƯU LƯỢNG (TRAFFIC ACQUISITION)
1. Tại thanh điều hướng bên trái, chọn **Reports (Báo cáo)** -> **Acquisition (Thu nạp)** -> **Traffic acquisition (Thu nạp lưu lượng truy cập)**.
2. Chọn khoảng thời gian góc trên bên phải: **Last 30 days (30 ngày qua)** -> Nhấn **Apply**.
3. Đối chiếu bảng dữ liệu mẫu theo nhóm kênh mặc định (`Session default channel group`):

<div class="overflow-x-auto">

| Nhóm kênh mặc định (Channel Group) | Users | Sessions | Engagement Rate | Conversions (Key Events) | Total Revenue |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Direct** | 42.500 | 58.000 | 62,4% | 1.850 | \$45.200 |
| **2. Organic Search** | 35.200 | 49.100 | 58,1% | 1.420 | \$38.900 |
| **3. Paid Search** | 18.400 | 25.600 | 65,8% | 980 | \$28.400 |
| **4. Paid Social** | 12.100 | 16.800 | 41,2% | 210 | \$6.500 |
| **5. Referral** | 8.900 | 12.300 | 68,5% | 520 | \$14.200 |
| **6. Organic Social** | 4.200 | 5.800 | 36,5% | 65 | \$1.800 |

</div>

*Ghi chú: Bảng số liệu minh họa trích xuất phục vụ mục đích học tập.*

---

### BƯỚC 3: KIỂM TRA BÁO CÁO TRANG (`PAGES AND SCREENS`) & ĐIỂM RỚT PHỄU CƠ BẢN
1. Vào **Reports (Báo cáo)** -> **Engagement (Mức độ tương tác)** -> **Pages and screens** để xác định các trang sản phẩm có lượt xem cao nhưng thời gian tương tác thấp.
2. Vào mục **Monetization (Kiếm tiền)** -> **Purchase journey (Hành trình mua hàng)** để quan sát tỷ lệ chuyển tiếp tự nhiên qua các bước mua sắm chuẩn:

```mermaid
flowchart TD
    S1["Bước 1: Bắt đầu phiên (Session start) - 100.000 người dùng (100%)"] --> S2
    S2["Bước 2: Xem sản phẩm (View item) - 45.000 người dùng (Tỷ lệ hụt: 55%)"] --> S3
    S3["Bước 3: Thêm vào giỏ (Add to cart) - 12.000 người dùng (Tỷ lệ hụt: 73,3%)"] --> S4
    S4["Bước 4: Bắt đầu thanh toán (Begin checkout) - 6.500 người dùng (Tỷ lệ hụt: 45,8%)"] --> S5
    S5["Bước 5: Hoàn tất đơn hàng (Purchase) - 3.200 người dùng (CVR toàn phễu: 3,2%)"]
```

3. **Áp dụng Quy trình 3 bước tối ưu:**
   - **Bước 1 (Đọc dữ liệu):** Tỷ lệ chuyển đổi toàn phễu đạt $3.200 / 100.000 = 3,2\%$, nhưng kênh `Organic Social` và `Paid Social` có `Engagement Rate` thấp dưới 42%.
   - **Bước 2 (Chẩn đoán điểm nghẽn):** Mức suy giảm lớn nhất diễn ra từ bước *Xem sản phẩm* sang *Thêm vào giỏ hàng* (giảm 73,3% lượng người xem).
   - **Bước 3 (Đề xuất hành động):** Bổ sung hình ảnh thực tế/đánh giá người mua ngay trên trang sản phẩm, ghim nút "Thêm vào giỏ" nổi bật trên màn hình di động và minh bạch phí giao hàng sớm.

---

## 3. CHECKLIST HOÀN THÀNH BÀI THỰC HÀNH
- Chụp ảnh màn hình báo cáo **Traffic acquisition** và **Pages and screens** trong khoảng 30 ngày gần nhất.
- Phân biệt rõ cặp chỉ số bề nổi (Vanity Metrics) và chỉ số hành động (Actionable Metrics: CTR, Engagement Rate, CVR, CPA, ROAS).
- Điền kết quả chẩn đoán điểm rớt phễu và 03 hành động tối ưu cụ thể vào **`Tab 8 - KPI & GA4 Optimization`** của Master Project Workbook.
"""

S03_GOOGLE_TRENDS_SOP = r"""# HƯỚNG DẪN TRA CỨU GOOGLE TRENDS & GOOGLE SEARCH AUTOCOMPLETE (SOP BUỔI 03)

> **Học phần:** MKT101 - Digital Marketing | **Session 03:** Khách hàng mục tiêu và hành vi trong môi trường số  
> **Đầu ra kết nối:** Cập nhật dữ liệu xu hướng tìm kiếm 12 tháng và 4 nhóm Điểm đau vào `Tab 2 - Persona & CJM 3 chang` của Master Project Workbook.

---

## 1. Mục tiêu công cụ
Hướng dẫn sinh viên thu thập bằng chứng khách quan về **Nhu cầu**, **Điểm đau** (Tài chính, Thời gian, Quy trình, Hỗ trợ) và **Đặc trưng hành vi khách hàng số** (tìm kiếm thông tin, đọc đánh giá người mua trước và so sánh đa kênh ở giai đoạn Ask/ZMOT thuộc tầng MOFU) hoàn toàn miễn phí.

---

## 2. Quy trình 4 bước thực hành chuẩn

### Bước 1: Thiết lập bộ lọc trên Google Trends
1. Truy cập `https://trends.google.com/trends/` và chọn mục **Khám phá (Explore)**.
2. Thiết lập 3 thông số bắt buộc: **Quốc gia = Việt Nam**, **Thời gian = 12 tháng qua**, **Danh mục = Tất cả danh mục** (hoặc ngành hàng tương ứng), **Loại tìm kiếm = Tìm kiếm trên Web**.

### Bước 2: Đối sánh thương hiệu và nhóm 5 từ khóa nhu cầu
1. Nhập tên thương hiệu dự án đối sánh cùng 02 đối thủ trực tiếp (ví dụ: `Highlands Coffee`, `Phúc Long`, `The Coffee House`) để đọc chỉ số quan tâm tương đối (thang 0 - 100) và tính mùa vụ.
2. Tiếp tục tra cứu 05 từ khóa phản ánh nhu cầu sản phẩm (ví dụ: `cà phê mang đi`, `đặt nước văn phòng`, `trà trái cây ít đường`...) và ghi nhận mục **Cụm từ tìm kiếm có liên quan (Related queries)** đang tăng trưởng mạnh.

### Bước 3: Khai thác Điểm đau bằng Google Search Autocomplete
Gõ tên sản phẩm/thương hiệu kèm các từ khóa gợi mở vấn đề trên thanh tìm kiếm Google (chế độ ẩn danh) để ghi lại danh sách 5 - 10 gợi ý tự động:

<div class="overflow-x-auto">

| Mẫu cú pháp gõ thử nghiệm | Ví dụ gợi ý thực tế từ Google Autocomplete | Nhóm Điểm đau được phát hiện |
| :--- | :--- | :--- |
| `[Tên sản phẩm] + giá / phí` | "đặt cà phê giao tận nơi phí ship cao không" | **Điểm đau Tài chính** (ngại phí giao đơn lẻ) |
| `[Tên sản phẩm] + bao lâu / chờ` | "đặt trước cà phê sáng bao lâu có món" | **Điểm đau Thời gian** (xếp hàng 10-15 phút giờ cao điểm) |
| `[Tên thương hiệu] + cách dùng / lỗi` | "cách áp mã ưu đãi trên app sao không được" | **Điểm đau Quy trình** (thao tác nhiều bước phức tạp) |
| `[Tên thương hiệu] + đổi trả / liên hệ` | "giao nhầm món liên hệ tổng đài nào xử lý" | **Điểm đau Hỗ trợ** (phản hồi sự cố sau mua chậm) |

</div>

*Ghi chú: Ví dụ minh họa phục vụ mục đích học tập.*

### Bước 4: Tổng hợp kết quả vào Tab 2 Workbook
Chụp ảnh màn hình biểu đồ xu hướng 12 tháng, chọn lọc 02 - 03 Điểm đau cốt lõi nhất kèm đánh giá 3 tiêu chí chọn phân khúc mục tiêu (Quy mô, Cạnh tranh, Phù hợp nguồn lực - Resource Fit) để bàn giao vào `Tab 2`.
"""

S08_SLIDE_DECK_FRAMEWORK = r"""# KHUNG CẤU TRÚC BỘ SLIDE BẢO VỆ GIỮA KỲ 10-12 SLIDES (SOP BUỔI 08)

> **Học phần:** MKT101 - Digital Marketing | **Session 08:** Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)  
> **Quy chuẩn bắt buộc:** Độ dài **10 - 12 slides**, thời lượng **8 - 10 phút thuyết trình + 5 phút hỏi đáp phản biện**, trình bày mạch lạc dữ liệu từ `Tab 1` đến `Tab 5` của Master Project Workbook.

---

## 1. Cấu trúc phân bổ chi tiết 10 - 12 Slides chuẩn Pitching

<div class="overflow-x-auto">

| Thứ tự Slide | Tiêu đề nội dung trọng tâm | Nguồn dữ liệu trích xuất | Thời lượng nói gợi ý |
| :---: | :--- | :--- | :---: |
| **Slide 01** | Trang bìa dự án, thông tin nhóm & Tóm tắt bài toán doanh nghiệp | Khái quát thương hiệu lựa chọn | 30 giây |
| **Slide 02** | Kiểm toán hiện trạng số (Similarweb & Meta Ad Library) | `Tab 1 - Audit & Competitor` | 60 giây |
| **Slide 03** | Đối sánh đối thủ cạnh tranh & Khoảng trống thị trường (Market Gap) | `Tab 1 - Audit & Competitor` | 45 giây |
| **Slide 04** | Phân khúc mục tiêu (3 tiêu chí), Google Trends & 4 nhóm Điểm đau | `Tab 2 - Persona & CJM 3 chang` | 60 giây |
| **Slide 05** | Hồ sơ Chân dung khách hàng đại diện (Customer Persona) | `Tab 2 - Persona & CJM 3 chang` | 45 giây |
| **Slide 06** | Bản đồ hành trình khách hàng CJM 3 chặng (tách rõ Kênh vs Điểm chạm) | `Tab 2 - Persona & CJM 3 chang` | 60 giây |
| **Slide 07** | Hệ thống mục tiêu SMART theo 3 tầng phễu TOFU - MOFU - BOFU | `Tab 3 - SMART VPC & Positioning` | 45 giây |
| **Slide 08** | Khớp nối Điểm đau - Giải pháp (VPC rút gọn), POP/POD, Định vị & Key Message | `Tab 3 - SMART VPC & Positioning` | 60 giây |
| **Slide 09** | Ma trận lựa chọn Kênh POEM & Cơ chế Cộng hưởng đa kênh | `Tab 4 - Channel Mix POEM` | 60 giây |
| **Slide 10** | Chiến lược 3 Trụ cột nội dung (Content Pillars) & Lịch biên tập 2 tuần | `Tab 5 - Content Plan` | 45 giây |
| **Slide 11** | Trình diễn Mẫu thử ấn phẩm thực tế (Content Prototype: Hook 3s & CTA) | `Tab 5 - Content Plan` | 45 giây |
| **Slide 12** | Tổng kết tính nhất quán chiến lược Chặng 1 & Mở đường sang Chặng 2 | Liên kết dọc Tab 1 -> Tab 5 | 30 giây |

</div>

---

## 2. Ba nguyên tắc trình bày giúp đạt điểm tối đa trước Hội đồng
1. **Tiêu đề mang tính kết luận (Action Titles):** Thay vì đặt tiêu đề chung chung *"Phân tích Similarweb"*, hãy viết kết luận dữ liệu ngay trên đầu trang (ví dụ: *"Tỷ lệ thoát 58% mở ra cơ hội tối ưu video tư vấn nhanh cho khách mới"*).
2. **Trực quan hóa bảng biểu & Sơ đồ:** Không chép đoạn văn dài lên slide; ưu tiên sơ đồ phễu 3 tầng, bảng đối chiếu ngắn gọn và hình ảnh chụp màn hình công cụ thực chứng.
3. **Kiểm tra mạch nhân quả trước giờ G:** Mọi Điểm đau nêu ở Slide 04 - 06 bắt buộc phải có Giải pháp ở Slide 08 và được cụ thể hóa thành Kênh/Tuyến bài ở Slide 09 - 11.
"""

S09_WIREFRAME_CHECKLIST = r"""# CHECKLIST KIỂM TOÁN WEBSITE, SEO ON-PAGE & WIREFRAME LANDING PAGE 5 KHỐI (SOP BUỔI 09)

> **Học phần:** MKT101 - Digital Marketing | **Session 09:** Các công cụ Website, Search, SEO và Landing Page  
> **Đầu ra kết nối:** Hoàn thiện trọn vẹn `Tab 6 - Web SEO & Landing Page` trong Master Project Workbook trước khi lập dự toán ngân sách ở Session 10.

---

## 1. Bảng kiểm tra nhanh UX Website & SEO On-page cơ bản

<div class="overflow-x-auto">

| Nhóm hạng mục | Tiêu chí kiểm tra thực tế | Ngưỡng kỹ thuật đạt chuẩn | Mục đích tác động chuyển đổi |
| :--- | :--- | :--- | :--- |
| **UX Di động (Mobile-First)** | Tốc độ tải trang trên mạng di động & hiển thị nút bấm | Tải trang **<= 2,5 - 3,0 giây**; ảnh WebP nhẹ < 150KB | Ngăn chặn khách thoát trang sớm ngay màn hình đầu |
| **Khớp Search Intent** | Đối chiếu từ khóa mục tiêu với 10 kết quả đầu trên Google | Phân loại đúng: Informational, Navigational, Commercial, Transactional | Đưa người tìm kiếm vào đúng loại trang họ mong đợi |
| **Thẻ Title & Meta Description** | Độ dài ký tự, vị trí từ khóa chính và lời mời nhấp chuột | Title **50 - 60 ký tự**; Meta **140 - 155 ký tự** có CTA | Tối đa hóa tỷ lệ nhấp tìm kiếm tự nhiên (Organic CTR) |
| **Cấu trúc Heading & Alt ảnh** | Trật tự thẻ tiêu đề bài viết và mô tả hình ảnh sản phẩm | Duy nhất **01 thẻ H1**, chia ý bằng H2 - H3; đủ Alt Text tự nhiên | Giúp người đọc quét nhanh thông tin và bộ máy tìm kiếm hiểu trang |

</div>

---

## 2. Khung phác thảo Wireframe Landing Page chuyển đổi chuẩn 5 khối

Khác với Website đa danh mục, Landing Page chiến dịch cần **lược bỏ thanh menu điều hướng rẽ nhánh** và sắp xếp theo đúng mạch tâm lý 5 khối từ trên xuống dưới:

```mermaid
flowchart TD
    B1["KHỐI 1: HERO SECTION (Màn hình đầu tiên)<br>Tiêu đề khớp 100% quảng cáo (Message Match) + Hình ảnh chủ đạo + Nút CTA nổi bật"] --> B2
    B2["KHỐI 2: LỢI ÍCH & GIẢI PHÁP CỐT LÕI<br>3 - 4 lợi ích trực diện giải quyết Điểm đau của Persona (không liệt kê thông số khô khan)"] --> B3
    B3["KHỐI 3: BẰNG CHỨNG XÃ HỘI (SOCIAL PROOF)<br>Đánh giá thực tế của người mua, con số kiểm chứng, chứng nhận chính hãng"] --> B4
    B4["KHỐI 4: ƯU ĐÃI HÀNH ĐỘNG & BIỂU MẪU TỐI GIẢN<br>Thông tin gói ưu đãi giới hạn + Biểu mẫu tinh gọn 2 - 3 trường (Họ tên, SĐT, Lựa chọn) + CTA"] --> B5
    B5["KHỐI 5: XỬ LÝ RÀO CẢN CUỐI (FAQ & CAM KẾT)<br>Giải đáp 3 - 4 băn khoăn lớn nhất về phí giao hàng, đổi trả, bảo mật thông tin"]
```
"""


def replace_in_file(rel_path: str, replacements: list):
    full_p = os.path.join(COURSE_DIR, rel_path)
    with open(full_p, "r", encoding="utf-8") as f:
        txt = f.read()
    for old, new in replacements:
        txt = txt.replace(old, new)
    # Strip variation selector emoji \ufe0f if any
    txt = txt.replace("\ufe0f", "")
    backup_and_write_text(full_p, txt)
    print(f"[OK] Patched: {rel_path}")


def main():
    # 1. Upgrade 8-Tab Workbook
    build_clean_8tab_workbook()

    # 2. Write upgraded Glossary, Workbook Guide & SOP_02
    backup_and_write_text(
        os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "MKT101_Digital_Marketing_Glossary.md"),
        GLOSSARY_MD,
    )
    backup_and_write_text(
        os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "MKT101_Master_Project_Workbook_Guide.md"),
        WORKBOOK_GUIDE_MD,
    )
    backup_and_write_text(
        os.path.join(COURSE_DIR, SESSION_FOLDERS[11], "BTTH", "SOP_02_GA4_Demo_Account_Walkthrough.md"),
        SOP_GA4_MD,
    )

    # 3. Write 3 helpful Ver 2 SOP/Templates in S03, S08, S09
    backup_and_write_text(
        os.path.join(COURSE_DIR, SESSION_FOLDERS[3], "BTTH", "SOP_Google_Trends_Search_Research.md"),
        S03_GOOGLE_TRENDS_SOP,
    )
    backup_and_write_text(
        os.path.join(COURSE_DIR, SESSION_FOLDERS[8], "BTTH", "Template_Midterm_Pitching_Slide_Deck.md"),
        S08_SLIDE_DECK_FRAMEWORK,
    )
    backup_and_write_text(
        os.path.join(COURSE_DIR, SESSION_FOLDERS[9], "BTTH", "Checklist_Website_SEO_LandingPage_5Blocks.md"),
        S09_WIREFRAME_CHECKLIST,
    )

    # 4. Clean the 6 minor single-word/heading findings
    replace_in_file(
        os.path.join(SESSION_FOLDERS[1], "BTTH", "MKT101_S01_Phieu_Trinh_Bay_Bai_Lam.md"),
        [("### Thông tin sinh viên / nhóm", "## Thông tin sinh viên / nhóm")],
    )
    replace_in_file(
        os.path.join(SESSION_FOLDERS[2], "BTTH", "MKT101_S02_Practical_Lab.md"),
        [("phát triển thần tốc", "phát triển nhanh chóng")],
    )
    replace_in_file(
        os.path.join(SESSION_FOLDERS[2], "BTTH", "SOP_01_Similarweb_Market_Research.md"),
        [("Google Search Console (hoặc Google Trends)", "Google Trends & Google Search Autocomplete")],
    )
    replace_in_file(
        os.path.join(SESSION_FOLDERS[4], "BTTH", "CJM_Template_TheCoffeeHouse.md"),
        [("Bịa đặt hồ sơ Persona", "Suy diễn chủ quan hồ sơ Persona")],
    )
    replace_in_file(
        os.path.join(SESSION_FOLDERS[9], "Bai_Doc", "MKT101_S09_L02_Reading.md"),
        [("Nhồi nhét từ khóa", "Lặp lại từ khóa dày đặc thiếu tự nhiên"), ("nhồi nhét từ khóa", "lặp lại từ khóa quá mức")],
    )
    replace_in_file(
        os.path.join(SESSION_FOLDERS[11], "Bai_Doc", "MKT101_S11_L01_Reading.md"),
        [("ảo tưởng", "ngộ nhận cảm tính"), ("Ảo tưởng", "Ngộ nhận cảm tính")],
    )
    replace_in_file(
        os.path.join(SESSION_FOLDERS[11], "Bai_Doc", "MKT101_S11_L02_Reading.md"),
        [("bơm thêm tiền", "chi thêm ngân sách"), ("Bơm thêm tiền", "Chi thêm ngân sách")],
    )


if __name__ == "__main__":
    main()
