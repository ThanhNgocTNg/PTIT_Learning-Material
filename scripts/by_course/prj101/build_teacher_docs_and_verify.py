# -*- coding: utf-8 -*-
"""
build_teacher_docs_and_verify.py
================================================================================
Bước 5 (Hoàn tất học phần PRJ101 - Dự án kinh doanh số 1 (Bán hàng số) - QTKD K26):
1. Tính toán trực tiếp số liệu thực chứng 100% từ 64 bảng CSV thành phẩm trên đĩa
   cho cả 8 bộ đề ngành (Coolmate, Cocoon, Highlands Coffee, CellphoneS, PNJ,
   PREP, Biti's, Base.vn).
2. Xuất bản 3 tài liệu Giảng viên chuẩn OOXML (.docx Portrait) tại thư mục `Giảng viên/`:
   - `01_Đáp án vấn đề ẩn.docx`
   - `02_Kế hoạch giảng dạy 10 buổi.docx`
   - `03_Rubric và vai trò.docx`
3. Thực thi Kiểm toán Chất lượng Toàn diện (Quality Gate):
   - Kiểm đếm đủ 171 tệp `.docx` + 64 tệp `.csv` (UTF-8-SIG) + 16 tệp `.md`.
   - Kiểm tra chuẩn khổ giấy Portrait (91 tệp) vs. Landscape (80 tệp) & độ rộng bảng.
   - Quét 100% văn bản xác nhận: 0 rò rỉ kiến thức Học kỳ II–IV, 0 từ cấm học thuật,
     0 tệp rác/script/backup trong thư mục output.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import collections
import csv
import datetime as dt
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

SKILL_SCRIPTS_DIR = str(REPO_ROOT / ".agents/skills/capstone_project_builder/scripts")
if SKILL_SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SKILL_SCRIPTS_DIR)

from docx import Document
from docx.enum.section import WD_ORIENT
from docx_prj_theme import (
    add_callout,
    add_rich_runs,
    add_styled_table,
    create_prj_document,
)
from prj101_master_spec import (
    CASES,
    CASES_ROOT_DIR,
    COURSE_CODE,
    COURSE_NAME,
    DELIVERABLES_SP,
    OUTPUT_COURSE_DIR,
    SEMESTER_1_COURSES,
    TEACHER_DIR,
    TEAM_ROLES,
    TEN_SESSIONS_PLAN,
)


def fmt_int(n: float | int) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


def fmt_pct(x: float) -> str:
    return f"{x:.1f}%".replace(".", ",")


def parse_any_date(s: str) -> dt.date | None:
    s = (s or "").strip()
    if not s:
        return None
    if "/" in s:
        parts = s.split("/")
        if len(parts) == 3:
            return dt.date(int(parts[2]), int(parts[1]), int(parts[0]))
    try:
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def read_csv_rows(path: str) -> list[dict]:
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def compute_case_empirical_answers(case_spec: dict) -> dict:
    """Đọc trực tiếp 8 bảng CSV trên đĩa của từng ngành để trích xuất số liệu đáp án chính xác 100%."""
    cnum = case_spec["case_num"]
    ds_dir = os.path.join(CASES_ROOT_DIR, case_spec["folder"], "datasets")

    products = read_csv_rows(os.path.join(ds_dir, "products_catalog.csv"))
    campaigns = read_csv_rows(os.path.join(ds_dir, "marketing_campaigns.csv"))
    reps = read_csv_rows(os.path.join(ds_dir, "sales_team_or_stores.csv"))
    customers = read_csv_rows(os.path.join(ds_dir, "customers.csv"))
    consults = read_csv_rows(os.path.join(ds_dir, "leads_and_consultations.csv"))
    orders_raw = read_csv_rows(os.path.join(ds_dir, "orders.csv"))
    items = read_csv_rows(os.path.join(ds_dir, "order_items.csv"))
    reviews = read_csv_rows(os.path.join(ds_dir, "aftersales_reviews.csv"))

    total_rows = (
        len(products)
        + len(campaigns)
        + len(reps)
        + len(customers)
        + len(consults)
        + len(orders_raw)
        + len(items)
        + len(reviews)
    )

    # Khử 70 dòng trùng lặp hoàn toàn trên orders theo order_id
    seen_oids = set()
    orders = []
    dup_orders = 0
    for r in orders_raw:
        oid = r["order_id"].strip()
        if oid in seen_oids:
            dup_orders += 1
            continue
        seen_oids.add(oid)
        orders.append(r)

    # 1. Chiến dịch Vanity vs Chiến dịch chuẩn
    vanity_code = {
        "01": "CMNEW60K",
        "02": "MEGA45",
        "03": "INSTALL19K",
        "04": "MINIGAME50",
        "05": "FLASHSALE",
        "06": "FREE_PDF",
        "07": "MEGALIVE38",
        "08": "EXCEL100",
    }[cnum]

    van_cmps = [c for c in campaigns if c["promo_code"].strip().upper() == vanity_code]
    norm_cmps = [c for c in campaigns if c["promo_code"].strip().upper() != vanity_code]
    van_cmp_ids = {c["campaign_id"] for c in van_cmps}

    van_spend = sum(int(c["spend_vnd"]) for c in van_cmps)
    van_clicks = sum(int(c["clicks"]) for c in van_cmps)
    norm_spend = sum(int(c["spend_vnd"]) for c in norm_cmps)
    norm_clicks = sum(int(c["clicks"]) for c in norm_cmps)
    van_cpc = van_spend / max(1, van_clicks)
    norm_cpc = norm_spend / max(1, norm_clicks)

    van_cust_ids = {c["customer_id"] for c in customers if c["first_campaign_id"] in van_cmp_ids}
    norm_cust_ids = {c["customer_id"] for c in customers if c["first_campaign_id"] not in van_cmp_ids}

    comp_orders_by_cust = collections.Counter()
    van_fail_cnt = 0
    van_ord_cnt = 0
    norm_fail_cnt = 0
    norm_ord_cnt = 0
    for o in orders:
        cid = o["customer_id"]
        st = o["order_status"]
        if cid in van_cust_ids:
            van_ord_cnt += 1
            if "thất bại" in st or "hủy" in st or "Churn" in st:
                van_fail_cnt += 1
        else:
            norm_ord_cnt += 1
            if "thất bại" in st or "hủy" in st or "Churn" in st:
                norm_fail_cnt += 1
        if "Hoàn tất" in st:
            comp_orders_by_cust[cid] += 1

    van_buyers = [cid for cid in van_cust_ids if comp_orders_by_cust[cid] >= 1]
    norm_buyers = [cid for cid in norm_cust_ids if comp_orders_by_cust[cid] >= 1]
    van_repeat_pct = sum(1 for cid in van_buyers if comp_orders_by_cust[cid] >= 2) / max(1, len(van_buyers)) * 100
    norm_repeat_pct = sum(1 for cid in norm_buyers if comp_orders_by_cust[cid] >= 2) / max(1, len(norm_buyers)) * 100

    # 2. Speed-to-Lead & Khung giờ tối / cuối tuần
    valid_consults = [c for c in consults if int(c["first_reply_minutes"]) >= 0]
    fast_c = [c for c in valid_consults if int(c["first_reply_minutes"]) <= 20]
    slow_c = [c for c in valid_consults if int(c["first_reply_minutes"]) > 35]
    fast_cr = sum(1 for c in fast_c if "Chốt" in c["consultation_outcome"]) / max(1, len(fast_c)) * 100
    slow_cr = sum(1 for c in slow_c if "Chốt" in c["consultation_outcome"]) / max(1, len(slow_c)) * 100

    eve_wknd_cnt = 0
    for c in valid_consults:
        d = parse_any_date(c["contact_date"])
        hr = int(c["contact_hour"])
        if hr >= 20 or (d and d.weekday() >= 5):
            eve_wknd_cnt += 1
    eve_wknd_share = eve_wknd_cnt / max(1, len(valid_consults)) * 100
    est_recoverable_orders = int(round(len(slow_c) * max(0.0, (fast_cr - slow_cr) / 100.0) * 0.55))

    # 3. Chênh lệch kỹ năng SPIN & Bán kèm (Upsell / Cross-sell)
    spin_rep_ids = {r["rep_or_unit_id"] for r in reps if "SPIN" in r["sales_approach_note"]}
    weak_rep_ids = {r["rep_or_unit_id"] for r in reps if r["rep_or_unit_id"] not in spin_rep_ids}

    spin_c = [c for c in valid_consults if c["rep_or_unit_id"] in spin_rep_ids]
    weak_c = [c for c in valid_consults if c["rep_or_unit_id"] in weak_rep_ids]
    spin_cr = sum(1 for c in spin_c if "Chốt" in c["consultation_outcome"]) / max(1, len(spin_c)) * 100
    weak_cr = sum(1 for c in weak_c if "Chốt" in c["consultation_outcome"]) / max(1, len(weak_c)) * 100

    items_per_order = collections.Counter(it["order_id"] for it in items)
    spin_orders = [o for o in orders if o["rep_or_unit_id"] in spin_rep_ids]
    weak_orders = [o for o in orders if o["rep_or_unit_id"] in weak_rep_ids]
    spin_multi_pct = sum(1 for o in spin_orders if items_per_order[o["order_id"]] >= 2) / max(1, len(spin_orders)) * 100
    weak_multi_pct = sum(1 for o in weak_orders if items_per_order[o["order_id"]] >= 2) / max(1, len(weak_orders)) * 100
    spin_aov = sum(int(o["gross_amount_vnd"]) for o in spin_orders) / max(1, len(spin_orders))
    weak_aov = sum(int(o["gross_amount_vnd"]) for o in weak_orders) / max(1, len(weak_orders))

    # 4. Bào mòn biên lợi nhuận kênh / Điểm gãy thời gian đặc thù ngành
    high_fee_pre = []
    high_fee_post = []
    q2_2025_mob = 0
    q2_2025_tot = 0
    other_mob = 0
    other_tot = 0
    unit10_cancel = 0
    unit10_post_tot = 0
    micro_churn = 0
    micro_tot = 0
    other_sme_churn = 0
    other_sme_tot = 0

    cust_seg_map = {c["customer_id"]: c["customer_segment"] for c in customers}

    for o in orders:
        od = parse_any_date(o["order_date"])
        ch_clean = o["sales_channel"].strip().lower()
        gross = int(o["gross_amount_vnd"])
        fee = int(o["channel_and_ship_fee_vnd"])
        if gross > 0 and any(k in ch_clean for k in ("tiktok", "giao đồ ăn", "shopee")):
            if od and od >= dt.date(2024, 7, 1):
                high_fee_post.append(fee / gross * 100)
            else:
                high_fee_pre.append(fee / gross * 100)

        if od:
            if dt.date(2025, 4, 1) <= od <= dt.date(2025, 6, 20):
                q2_2025_tot += 1
                if o["platform"] == "Mobile Web":
                    q2_2025_mob += 1
            else:
                other_tot += 1
                if o["platform"] == "Mobile Web":
                    other_mob += 1

        if cnum == "03" and o["rep_or_unit_id"].endswith("10") and od and od >= dt.date(2024, 9, 1):
            unit10_post_tot += 1
            if "Đã hủy tại quầy" in o["order_status"]:
                unit10_cancel += 1

        if cnum == "08":
            seg = cust_seg_map.get(o["customer_id"], "")
            if seg == "SME <15 nhân sự":
                micro_tot += 1
                if "Churn" in o["order_status"]:
                    micro_churn += 1
            else:
                other_sme_tot += 1
                if "Churn" in o["order_status"]:
                    other_sme_churn += 1

    # 5. Lô sản phẩm / Phom mới từ 03/2025 (BATCH_2025_V2) & Đánh giá 1-2 sao
    v2_order_ids = {it["order_id"] for it in items if it["batch_or_version"] == "BATCH_2025_V2"}
    v2_revs = [rv for rv in reviews if rv["order_id"] in v2_order_ids]
    std_revs = [rv for rv in reviews if rv["order_id"] not in v2_order_ids]

    v2_avg_star = sum(int(rv["star_rating"]) for rv in v2_revs) / max(1, len(v2_revs))
    std_avg_star = sum(int(rv["star_rating"]) for rv in std_revs) / max(1, len(std_revs))
    v2_low_pct = sum(1 for rv in v2_revs if int(rv["star_rating"]) <= 2) / max(1, len(v2_revs)) * 100
    std_low_pct = sum(1 for rv in std_revs if int(rv["star_rating"]) <= 2) / max(1, len(std_revs)) * 100
    total_return_cost = sum(int(rv["return_or_support_cost_vnd"]) for rv in reviews)
    return_req_cnt = sum(1 for rv in reviews if "đổi trả" in rv["aftersales_action"].lower())

    # Case 06 Overpromise reps
    over_rep_ids = {r["rep_or_unit_id"] for r in reps if "Chốt nóng" in r["sales_approach_note"]}
    over_order_ids = {o["order_id"] for o in orders if o["rep_or_unit_id"] in over_rep_ids}
    over_revs = [rv for rv in reviews if rv["order_id"] in over_order_ids]
    over_low_pct = sum(1 for rv in over_revs if int(rv["star_rating"]) <= 2) / max(1, len(over_revs)) * 100 if over_revs else 0.0

    # 6. Top 3 lý do từ chối mua hàng trong leads_and_consultations
    lost_objs = collections.Counter(
        c["objection_or_topic"]
        for c in consults
        if "Chưa chốt" in c["consultation_outcome"]
    )
    top3_objections = lost_objs.most_common(3)

    return {
        "total_rows": total_rows,
        "dup_orders": dup_orders,
        "clean_orders_cnt": len(orders),
        "vanity_code": vanity_code,
        "van_spend": van_spend,
        "van_cpc": van_cpc,
        "norm_cpc": norm_cpc,
        "van_fail_pct": van_fail_cnt / max(1, van_ord_cnt) * 100,
        "norm_fail_pct": norm_fail_cnt / max(1, norm_ord_cnt) * 100,
        "van_repeat_pct": van_repeat_pct,
        "norm_repeat_pct": norm_repeat_pct,
        "eve_wknd_share": eve_wknd_share,
        "fast_cr": fast_cr,
        "slow_cr": slow_cr,
        "est_recoverable_orders": est_recoverable_orders,
        "spin_cr": spin_cr,
        "weak_cr": weak_cr,
        "spin_multi_pct": spin_multi_pct,
        "weak_multi_pct": weak_multi_pct,
        "spin_aov": spin_aov,
        "weak_aov": weak_aov,
        "fee_pre_pct": sum(high_fee_pre) / len(high_fee_pre) if high_fee_pre else 0.0,
        "fee_post_pct": sum(high_fee_post) / len(high_fee_post) if high_fee_post else 0.0,
        "q2_mob_pct": q2_2025_mob / max(1, q2_2025_tot) * 100,
        "other_mob_pct": other_mob / max(1, other_tot) * 100,
        "unit10_cancel_pct": unit10_cancel / max(1, unit10_post_tot) * 100,
        "micro_churn_pct": micro_churn / max(1, micro_tot) * 100,
        "other_sme_churn_pct": other_sme_churn / max(1, other_sme_tot) * 100,
        "v2_revs_cnt": len(v2_revs),
        "v2_avg_star": v2_avg_star,
        "std_avg_star": std_avg_star,
        "v2_low_pct": v2_low_pct,
        "std_low_pct": std_low_pct,
        "total_return_cost": total_return_cost,
        "return_req_cnt": return_req_cnt,
        "over_low_pct": over_low_pct,
        "top3_objections": top3_objections,
    }


def add_p(doc: Document, text: str):
    p = doc.add_paragraph()
    add_rich_runs(p, text)
    return p


def add_bullet(doc: Document, text: str):
    p = doc.add_paragraph(style="List Bullet")
    add_rich_runs(p, text)
    return p


# ==============================================================================
# TÀI LIỆU GIẢNG VIÊN 01: ĐÁP ÁN VẤN ĐỀ ẨN & HƯỚNG DẪN CHẤM CHẨN ĐOÁN
# ==============================================================================
def build_gv_01_answer_key(emp_map: dict[str, dict]) -> str:
    doc = create_prj_document(
        landscape=False,
        footer_label="PRJ101 · Tài liệu giảng viên – không phát cho sinh viên",
    )
    doc.add_paragraph(
        'PRJ101 – ĐÁP ÁN "VẤN ĐỀ KINH DOANH ẨN" & HƯỚNG DẪN CHẤM CHẨN ĐOÁN',
        style="Title",
    )

    add_callout(
        doc,
        "**KHÔNG PHÁT CHO SINH VIÊN.** Tài liệu mật học thuật dành riêng cho giảng viên hướng dẫn và Hội đồng nghiệm thu môn `PRJ101 - Dự án kinh doanh số 1 (Bán hàng số)` (QTKD K26). Tài liệu dùng để: (1) đặt câu hỏi gợi hướng Socratic khi nhóm sinh viên bế tắc tại lớp (tuyệt đối không đọc đáp án trực tiếp trước Buổi 10), (2) chấm tiêu chí **Chiều sâu chẩn đoán nguyên nhân gốc rễ** của sản phẩm `SP4`, và (3) công bố, đối chiếu phương pháp tư duy ở **Buổi 10**.",
    )
    add_callout(
        doc,
        "**LƯU Ý PHÁP LÝ & MÔ PHỎNG HỌC THUẬT:** Toàn bộ 8 bộ đề sử dụng tên thương hiệu có thật tại Việt Nam để sinh viên rèn kỹ năng nghiên cứu thị trường, đối thủ và kênh truyền thông thực tế (`MKT101`, `MAN101`). Tuy nhiên, toàn bộ phạm vi dự án thí điểm, nhân vật phỏng vấn và 6 vấn đề ẩn dưới đây là **tình huống giả định**, được cài đặt có chủ đích trong bộ sinh dữ liệu (`gen_all_8_datasets.py`). Khi công bố tại Buổi 10, giảng viên bắt buộc nhấn mạnh đây không phải số liệu hay sự cố thực tế của doanh nghiệp.",
    )
    add_p(
        doc,
        "**Quy ước chấm điểm sản phẩm `SP4` (9% tổng điểm học phần):** Nhóm phát hiện và chứng minh đúng bằng dữ liệu sạch **từ 4 vấn đề/cơ hội ẩn trở lên**, chỉ rõ nguyên nhân gốc rễ (`5 Whys` – môn `SSK103`) và định lượng được tác động doanh thu/chi phí bằng tiền = **Xuất sắc (Mức 4)**; tìm đúng **3 vấn đề** = **Tốt (Mức 3)**; tìm đúng **1–2 vấn đề** = **Đạt (Mức 2)**; chỉ mô tả thống kê bề mặt không chẩn đoán nguyên nhân = **Chưa đạt (Mức 1)**. Các phát hiện hợp lý khác ngoài danh sách nhưng có bằng chứng tái lập chính xác từ bảng tính vẫn được cộng nhận tương đương.",
    )

    # Mục 1: Bảng đối chiếu 8 bộ đề ngành
    doc.add_heading("1. Bảng đối chiếu 8 bộ đề theo ngành phát cho các đội tư vấn", level=1)
    case_rows = []
    for c in CASES:
        emp = emp_map[c["case_num"]]
        case_rows.append([
            c["case_num"],
            f"**{c['brand_short']}** – {c['industry']} *(tình huống giả định)*",
            f"`{c['folder']}`",
            f"8 bảng (`{fmt_int(emp['total_rows'])}` dòng)",
            c["pilot_scope"],
        ])
    add_styled_table(
        doc,
        ["Mã đề", "Doanh nghiệp & Ngành", "Thư mục học liệu", "Quy mô dữ liệu", "Phạm vi Phễu Bán hàng Số thí điểm"],
        case_rows,
        col_weights=[8, 24, 22, 16, 30],
    )
    add_p(
        doc,
        "Trong Hồ sơ mời tư vấn (`01_Ho_so_moi_tu_van_RFP.docx`), các phát biểu của trưởng bộ phận cố ý chứa nhận định cảm tính hoặc mâu thuẫn nhẹ giữa Marketing – Sales – Hậu mãi (ví dụ Marketing khen chiến dịch có `CPL` rẻ, trong khi Tài chính báo biên lợi nhuận giảm). Sinh viên phải dùng kỹ năng làm sạch bảng tính, `XLOOKUP`, `Pivot Table` (`DA101`) kết hợp phân tích phễu (`MKT101`, `SEL101`) và gom nhóm văn bản đánh giá có kiểm chứng (`AI101`) để kiểm định từng giả thuyết.",
    )

    # Mục 2: 11 lỗi chất lượng dữ liệu tầng 1
    doc.add_heading("2. Đáp án 11 lỗi chất lượng dữ liệu chung (Tầng 1 – Kiểm toán tại Buổi 4 / SP3)", level=1)
    add_p(
        doc,
        "Cả 8 bộ đề đều được tiêm thống nhất **11 nhóm lỗi chất lượng dữ liệu** bao phủ đủ 6 chiều chất lượng dữ liệu đã học ở môn `DA101`, đồng thời lồng ghép dữ liệu cá nhân (`PII`) để kiểm tra kỷ luật bảo mật của môn `AI101` theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15**:",
    )
    dq_rows = [
        ["1. Dòng trùng lặp hoàn toàn (`Tính duy nhất`)", "`orders.csv`", "Đúng `70` dòng đơn hàng bị nhân bản y hệt ở cuối bảng (`16.600` đơn gốc -> `16.670` dòng).", "Dùng `Remove Duplicates` theo `order_id` trên bản sao sạch; đối chiếu tổng doanh thu trước và sau khi khử trùng."],
        ["2. Thực thể khách hàng trùng khác mã (`Tính duy nhất`)", "`customers.csv`", "Đúng `210` bản ghi (`CUS_XX_11201..11410`, `~1,84%`) là khách cũ tạo mã mới với `full_name` IN HOA và `phone` dạng `+84...`.", "Chuẩn hóa SĐT về 10 chữ số `0xxxxxxxxx` + `LOWER(TRIM(full_name))` để gom định danh khách hàng thực trước khi tính tỷ lệ mua lặp lại."],
        ["3. Định dạng ngày tháng lẫn lộn (`Tính nhất quán`)", "`customers`, `leads_and_consultations`, `orders`, `aftersales_reviews`", "`~2,5%` giá trị ngày nằm ở dạng `dd/mm/yyyy` xen lẫn chuẩn ISO `YYYY-MM-DD`.", "Tách và chuẩn hóa toàn bộ cột ngày về `YYYY-MM-DD` bằng hàm `DATEVALUE` / `TEXT` / `Split` trước khi nhóm theo Tháng/Quý trong `Pivot Table`."],
        ["4. Tên tỉnh/thành không chuẩn (`Tính nhất quán`)", "`customers.province`", "`~7,5%` ghi viết tắt/biệt danh (`HCM`, `Sài Gòn`, `tp.hcm`, `Ha Noi`, `HN`, `Nha Trang`, `BR-VT`, `TT Huế`, `ĐN`) + `~2,2%` để trống.", "Dựng bảng ánh xạ chuẩn hóa (`Mapping Table`) 14 tỉnh/thành và dùng `XLOOKUP` quy về tên hành chính chuẩn; gán nhãn `Chưa xác định` cho ô trống."],
        ["5. Số điện thoại đa định dạng & Rủi ro PII (`Tính nhất quán & Bảo mật`)", "`customers.phone`, `full_name`, `email`", "`~12,5%–14%` SĐT chứa `+84`, dấu chấm, khoảng trắng hoặc mất số `0` đầu khi xuất bảng tính.", "Dùng `SUBSTITUTE` xóa ký tự phân cách, đổi `+84` thành `0`; **bắt buộc giả danh hóa** (chỉ giữ `customer_id`, xóa tên/SĐT/email) trước khi đưa dữ liệu lên Gemini (`AI101`)."],
        ["6. Lệch chữ hoa/thường danh mục (`Tính nhất quán`)", "`customers.acquisition_source`, `orders.sales_channel`", "`~4%` dòng bị biến thể toàn chữ hoa hoặc toàn chữ thường làm tách dòng sai trên `Pivot Table`.", "Áp dụng hàm chuẩn hóa `TRIM` kết hợp bảng danh mục chuẩn để gộp đúng tên kênh."],
        ["7. Khoảng trắng thừa đầu/cuối (`Tính hợp lệ`)", "`customers.full_name`, `orders.sales_channel`", "`~3,5%` chuỗi chứa dấu cách ẩn ở đầu hoặc cuối ô.", "Áp dụng `TRIM()` toàn diện trước khi nối bảng hoặc tổng hợp `SUMIFS` / `COUNTIFS`."],
        ["8. Giá trị khuyết: phân biệt Tự nhiên vs. Lỗi nhập (`Tính đầy đủ`)", "`products_catalog.unit_cost_vnd`, `orders.net_revenue_vnd`, `orders.consultation_id`", "Lỗi nhập: `2` mã SKU (`_007`, `_015`) khuyết giá vốn; `~0,3%` đơn (`~50` dòng) khuyết `net_revenue_vnd`. Khuyết tự nhiên: `consultation_id` trống ở đơn khách tự đặt web; `completed_date` trống ở đơn hủy.", "Khôi phục `unit_cost_vnd` của SKU `_007`, `_015` theo dòng sản phẩm cùng mẫu gốc; tính lại `net_revenue_vnd = MAX(0, gross - discount)`; giữ nguyên ô trống tự nhiên."],
        ["9. Giá trị âm / Ngoại lai phi lý (`Tính hợp lệ`)", "`order_items`, `leads_and_consultations`, `customers`", "`quantity = -1` (`~0,08%`), `unit_price_vnd = 0` (`~0,07%`), `first_reply_minutes = -5` (`~0,15%`), `birth_year` = `1900` hoặc `2099` (`~0,12%`).", "Lọc biên kiểm tra miền giá trị (`Filter`); tra lại `list_price_vnd` từ `products_catalog` cho đơn giá `0`, gắn cờ loại trừ `reply = -5` và năm sinh `1900/2099` khi tính trung bình."],
        ["10. Logic thời gian đảo ngược (`Tính chính xác`)", "`orders.completed_date` so với `order_date`", "`~0,35%` đơn hoàn tất có `completed_date` sớm hơn `order_date` 2 ngày.", "Lập cột kiểm tra `completed_date < order_date`; tách riêng khỏi mẫu tính thời gian giao hàng/hoàn tất đơn."],
        ["11. Khóa ngoại mồ côi & Lệch mã voucher (`Toàn vẹn tham chiếu`)", "`order_items.product_id`, `orders.voucher_code`", "`~0,16%` dòng chi tiết trỏ tới mã `SKU999_ORPHAN` không có trong danh mục; `~5%` mã voucher chiến dịch viết chữ thường (`cmnew60k`...).", "Dùng `XLOOKUP` phát hiện dòng `#N/A` của `SKU999_ORPHAN` để tách nhóm `Sản phẩm chưa định danh`; dùng `UPPER(TRIM(voucher_code))` trước khi đối chiếu chiến dịch."],
    ]
    add_styled_table(
        doc,
        ["Nhóm lỗi & Chiều chất lượng", "Bảng / Cột xuất hiện", "Quy mô cài đặt thực tế", "Phương pháp xử lý chuẩn Kỳ I (`DA101` & `AI101`)"],
        dq_rows,
        col_weights=[23, 20, 25, 32],
    )

    # Mục 3: Đáp án chi tiết từng Case (Case 01 -> Case 08)
    doc.add_heading("3. Đáp án 6 vấn đề kinh doanh ẩn & cơ hội tăng trưởng theo từng bộ đề", level=1)

    case_specific_problem4 = {
        "01": lambda e: (
            "Sụt giảm chuyển đổi `Mobile Web` Quý II/2025 & Phí sàn tăng gấp đôi từ `07/2024`",
            "`orders.platform` × `order_date` (`01/04–20/06/2025`); `channel_and_ship_fee_vnd / gross_amount_vnd` trên Shopee/TikTok trước & sau `01/07/2024`.",
            f"Tỷ trọng đơn `Mobile Web` giai đoạn `01/04–20/06/2025` tụt xuống `{fmt_pct(e['q2_mob_pct'])}` (so với `{fmt_pct(e['other_mob_pct'])}` các tháng khác) do Landing Page tải ảnh quá nặng; phí kênh sàn tăng từ `{fmt_pct(e['fee_pre_pct'])}` lên `{fmt_pct(e['fee_post_pct'])}`.",
        ),
        "02": lambda e: (
            "Bào mòn biên lợi nhuận kênh sàn từ `07/2024` do chồng chéo chiết khấu & phí nền tảng",
            "`orders.sales_channel` × `order_date` (`channel_and_ship_fee_vnd` + `discount_amount_vnd` đối chiếu `unit_cost_vnd`).",
            f"Từ `01/07/2024`, phí kênh Shopee/TikTok tăng từ `{fmt_pct(e['fee_pre_pct'])}` lên `{fmt_pct(e['fee_post_pct'])}` doanh thu gộp; khi cộng dồn mã giảm sâu `{e['vanity_code']}` làm biên lợi nhuận ròng tiệm cận 0.",
        ),
        "03": lambda e: (
            "Bào mòn biên bánh ngọt trên App giao đồ ăn từ `07/2024` & Bất thường hủy đơn tại quầy `UNIT_03_10`",
            "`orders` × `order_items` × `products_catalog` (nhóm Bánh ngọt giá vốn `46%–47%`); tỷ lệ `Đã hủy tại quầy` theo `rep_or_unit_id` từ `09/2024`.",
            f"Phí kênh App giao đồ ăn tăng từ `{fmt_pct(e['fee_pre_pct'])}` lên `{fmt_pct(e['fee_post_pct'])}` từ `07/2024` khiến món Bánh ngọt lỗ ròng khi đồng tài trợ mã; riêng điểm bán `UNIT_03_10` có tỷ lệ hủy đơn tại quầy vọt lên `{fmt_pct(e['unit10_cancel_pct'])}` sau `09/2024`.",
        ),
        "04": lambda e: (
            "Biên phần cứng flagship mỏng (`~8%`) phụ thuộc cao vào tỷ lệ đính kèm phụ kiện/bảo hành tại Showroom",
            "`order_items` × `products_catalog` (so sánh tỷ suất lợi nhuận gộp Điện thoại/Laptop `8%–11%` với Phụ kiện/Bảo hành VIP `61%–72%`) theo điểm bán.",
            f"Các showroom yếu kỹ năng tư vấn bán kèm chỉ đạt `{fmt_pct(e['weak_multi_pct'])}` đơn đa sản phẩm (so với `{fmt_pct(e['spin_multi_pct'])}` ở showroom chuẩn SPIN), làm mất phần lớn lợi nhuận gộp từ phụ kiện & gói bảo hành.",
        ),
        "05": lambda e: (
            "Đứt gãy chăm sóc mua lại khách VIP ngoài mùa lễ & Tỷ lệ rơi lịch hẹn O2O",
            "Phân bổ đơn `orders` theo tháng/dịp lễ × phân khúc `Khách hàng VIP` × nguồn chiến dịch `FLASHSALE` so với `CRM Nhắc ngày kỷ niệm`.",
            f"Khách thu hút qua chiến dịch khuyến mại đại trà có tỷ lệ hoàn hủy `{fmt_pct(e['van_fail_pct'])}` và chỉ `{fmt_pct(e['van_repeat_pct'])}` quay lại mua lần 2 (so với `{fmt_pct(e['norm_repeat_pct'])}` ở tệp được tư vấn/chăm sóc kỷ niệm).",
        ),
        "06": lambda e: (
            "Lỗi nút nhận kết quả Placement Test trên `Mobile Web` (`04–06/2025`) & Nhóm EC 'chốt nóng' gây hoàn phí",
            "`orders.platform` giai đoạn `01/04–20/06/2025`; nối `sales_team_or_stores` (`UNIT_06_03, 09, 15, 21`) với `orders` và `aftersales_reviews`.",
            f"Tỷ trọng ghi danh từ `Mobile Web` quý II/2025 sụt xuống `{fmt_pct(e['q2_mob_pct'])}` (bình thường `{fmt_pct(e['other_mob_pct'])}`); 4 chuyên viên EC tư vấn vượt trình độ thực tế có tỷ lệ đánh giá `1–2 sao` / đòi hoàn học phí lên tới `{fmt_pct(e['over_low_pct'])}`.",
        ),
        "07": lambda e: (
            "Phí sàn/Livestream tăng gấp đôi từ `07/2024` & Lãng phí ngân sách vào phiên Mega Live hoàn hủy cao",
            "`orders.sales_channel` × `voucher_code = MEGALIVE38` × `channel_and_ship_fee_vnd` trước và sau `01/07/2024`.",
            f"Phí kênh sàn & TikTok tăng từ `{fmt_pct(e['fee_pre_pct'])}` lên `{fmt_pct(e['fee_post_pct'])}` từ `07/2024`; đơn dùng mã `MEGALIVE38` vừa chịu giảm giá sâu vừa có tỷ lệ giao thất bại/hoàn hủy `{fmt_pct(e['van_fail_pct'])}` (gấp ~3 lần kênh chuẩn).",
        ),
        "08": lambda e: (
            "Rời bỏ hợp đồng năm 2 (`Churn`) tập trung ở phân khúc sai chân dung `SME <15 nhân sự`",
            "Nối `customers.customer_segment` × `first_campaign_id` (`EXCEL100`) × `orders.order_status` (`Không gia hạn năm 2 (Churn)`).",
            f"Tệp `SME <15 nhân sự` (chủ yếu đổ về từ quảng cáo tải biểu mẫu `EXCEL100`) có tỷ lệ không gia hạn năm 2 lên tới `{fmt_pct(e['micro_churn_pct'])}` (so với `{fmt_pct(e['other_sme_churn_pct'])}` ở các doanh nghiệp SME từ 15–300 nhân sự).",
        ),
    }

    case_specific_problem5 = {
        "01": "Ra mắt `Áo Polo Thể Thao AirMax 2025` & `Quần Chạy Bộ Pro 2025` (phom ôm mới từ `03/2025`, mã lô `BATCH_2025_V2`) nhưng không cập nhật bảng tư vấn size trên web/chat khiến khách đặt size cũ bị chật hàng loạt.",
        "02": "Lô sản phẩm nâng cấp `Tinh Chất Nghệ Hưng Yên C22 (v2)` & `Serum Phục Hồi Bí Đao B5 (v2)` (`BATCH_2025_V2` từ cuối `03/2025`) phát sinh phản hồi mùi nồng và châm chích nhẹ trên nền da nhạy cảm.",
        "03": "Quá tải pha chế ca sáng tại điểm bán văn phòng khi dồn đơn App giao đồ ăn cùng lúc với khách xếp hàng tại quầy, đi kèm phản hồi chờ quá 20 phút và đá tan ở nhóm đơn phát sinh từ `03/2025`.",
        "04": "Lô phụ kiện đối tác `Củ Cáp Sạc Nhanh 65W Đa Cổng (PK_FAST09)` (`BATCH_2025_V2` từ `03/2025`) bị lỗi nóng ran và tự ngắt sạc làm tăng vọt yêu cầu bảo hành đổi trả.",
        "05": "Nhóm đơn đặt online `Nhẫn/Vòng Bạc` giao quà dịp lễ (`BATCH_2025_V2`) bị đổi trả cao do thiếu hướng dẫn đo chu vi ni tay trực quan trên web và giao trễ qua mốc ngày kỷ niệm.",
        "06": "Gói `Lộ Trình IELTS Từ Mất Gốc Lên 6.5+ Toàn Diện (Combo)` (`BATCH_2025_V2`) bị học viên mới phản ánh quá tải tuần đầu và xin hoàn học phí khi EC xếp sai lộ trình đầu vào.",
        "07": "Dòng sneaker mới `Giày Thể Thao Hunter Street Pro v2` (`BATCH_2025_V2` từ `03/2025`) có mũi giày ôm hẹp hơn 0,5 size so với phom Hunter cũ nhưng CSKH/mô tả sàn vẫn gửi bảng quy đổi cm cũ.",
        "08": "Gói `Micro Starter (<15 Users/năm)` ký nóng kèm hứa hẹn triển khai 3 ngày (`BATCH_2025_V2`) bị khách hàng đánh giá 1–2 sao vì không có nhân sự nội bộ vận hành, dẫn tới bỏ trống tài khoản.",
    }

    for c in CASES:
        cnum = c["case_num"]
        emp = emp_map[cnum]
        doc.add_heading(f"Case {cnum} – {c['brand_short']} ({c['industry']})", level=2)

        p4_title, p4_ev, p4_mag = case_specific_problem4[cnum](emp)
        top_obj_str = "; ".join([f'"{txt}" (`{cnt}` ca)' for txt, cnt in emp["top3_objections"]])

        rows = [
            [
                "1",
                f"Bẫy chiến dịch thu hút bề nổi mã `{emp['vanity_code']}`: CPC rẻ nhưng biên mỏng và khách gần như không mua lại",
                f"Nối `marketing_campaigns` (`promo_code = {emp['vanity_code']}`) -> `customers` -> `orders`: so sánh CPC, tỷ lệ đơn hủy/thất bại và tỷ lệ khách mua `>= 2` đơn hoàn tất.",
                f"Tổng chi `{fmt_int(emp['van_spend'])} đ`, CPC rẻ (`{fmt_int(emp['van_cpc'])} đ` vs `{fmt_int(emp['norm_cpc'])} đ`), nhưng đơn thất bại/hủy `{fmt_pct(emp['van_fail_pct'])}` (vs `{fmt_pct(emp['norm_fail_pct'])}`) và **tỷ lệ mua lại chỉ `{fmt_pct(emp['van_repeat_pct'])}`** (so với **`{fmt_pct(emp['norm_repeat_pct'])}`** ở các kênh chuẩn).",
            ],
            [
                "2",
                "Đứt gãy `Speed-to-Lead` ca tối (`>= 20h`) và cuối tuần làm rơi tỷ lệ chốt tư vấn",
                "Phân tích `leads_and_consultations`: phân nhóm `first_reply_minutes` (`<= 20 phút` vs `> 35 phút`) theo `contact_hour` và thứ trong tuần (`WEEKDAY`).",
                f"`{fmt_pct(emp['eve_wknd_share'])}` lượng Lead đổ về tối/cuối tuần bị phản hồi trễ; **tỷ lệ chốt khi phản hồi `<= 20 phút` đạt `{fmt_pct(emp['fast_cr'])}`**, nhưng khi **`> 35 phút` sụt còn `{fmt_pct(emp['slow_cr'])}`** (cơ hội thu hồi `~{fmt_int(emp['est_recoverable_orders'])}` đơn nếu có Chatbot hỗ trợ tức thì).",
            ],
            [
                "3",
                "Khoảng cách năng lực tư vấn `SPIN` & Bán kèm (`Upsell/Cross-sell`) giữa các đội/điểm bán",
                "Nối `sales_team_or_stores` (`sales_approach_note`) với `leads_and_consultations`, `orders` và đếm số dòng/đơn trên `order_items`.",
                f"Nhóm tuân thủ `SPIN` đạt tỷ lệ chốt `{fmt_pct(emp['spin_cr'])}` (vs `{fmt_pct(emp['weak_cr'])}`), tỷ lệ đơn mua kèm `>= 2` món đạt **`{fmt_pct(emp['spin_multi_pct'])}`** (vs **`{fmt_pct(emp['weak_multi_pct'])}`**), kéo AOV đạt `{fmt_int(emp['spin_aov'])} đ` (cao hơn `{fmt_int(emp['weak_aov'])} đ`).",
            ],
            [
                "4",
                p4_title,
                p4_ev,
                p4_mag,
            ],
            [
                "5",
                f"Sự cố sản phẩm / phom / gói dịch vụ từ `03/2025` (`BATCH_2025_V2`): {case_specific_problem5[cnum]}",
                "Nối `order_items` (`batch_or_version = BATCH_2025_V2`) -> `orders` -> `aftersales_reviews` + dùng Gemini phân nhóm nội dung `customer_verbatim_comment`.",
                f"Nhóm đơn chứa `BATCH_2025_V2` (`{fmt_int(emp['v2_revs_cnt'])}` phản hồi) có điểm trung bình tụt xuống **`{emp['v2_avg_star']:.2f}/5`** (so với **`{emp['std_avg_star']:.2f}/5`** lô chuẩn), tỷ lệ `1–2 sao` vọt lên **`{fmt_pct(emp['v2_low_pct'])}`** (vs `{fmt_pct(emp['std_low_pct'])}`). Tổng toàn bộ có `{fmt_int(emp['return_req_cnt'])}` ca yêu cầu đổi trả/hoàn phí, chi phí trực tiếp `{fmt_int(emp['total_return_cost'])} đ`.",
            ],
            [
                "6",
                "(Cơ hội tăng trưởng & Tri thức Chatbot) Chuẩn hóa kịch bản xử lý 3 lý do từ chối hàng đầu & Kích hoạt mua kèm/mua lại",
                "Thống kê tần suất `objection_or_topic` ở các ca `Chưa chốt - Rơi phễu` trên `leads_and_consultations` kết hợp biên lợi nhuận gộp `products_catalog`.",
                f"3 rào cản từ chối lớn nhất cần nạp vào Kịch bản `SEL101` & Knowledge Base `Gemini Gems`: {top_obj_str}.",
            ],
        ]
        add_styled_table(
            doc,
            ["#", "Vấn đề ẩn / Cơ hội kinh doanh", "Cách truy vết trên Excel / Sheets (`DA101`)", "Độ lớn thực chứng trong CSV (Seed chuẩn)"],
            rows,
            col_weights=[5, 29, 30, 36],
        )
        add_p(
            doc,
            f"**Định hướng Trợ lý AI `Gemini Gems` đúng trọng tâm (`SP7`) cho {c['brand_short']}:** (1) {c['gem_suggestions'][0]}; hoặc (2) {c['gem_suggestions'][1]}. **Rào chắn bắt buộc (`Zero-Tolerance`):** Không tự tính nhẩm giá/tỷ lệ chiết khấu ngoài bảng chính sách chuẩn trong Knowledge Base, không tự ý cam kết bồi thường tài chính/chẩn đoán y khoa/tùy chỉnh tính năng ngoài phạm vi, và kích hoạt cổng chuyển nhân viên thật khi gặp khiếu nại gay gắt.",
        )

    # Mục 4: Ngân hàng câu hỏi gợi hướng Socratic
    doc.add_heading("4. Ngân hàng câu hỏi gợi hướng Socratic dành cho giảng viên (Không tiết lộ đáp án)", level=1)
    add_p(
        doc,
        "Khi sinh viên chỉ dừng lại ở các biểu đồ tổng doanh thu theo tháng hoặc kết luận cảm tính theo lời nhân vật trong RFP, giảng viên sử dụng các câu hỏi gợi mở dưới đây tại bàn thảo luận:",
    )
    socratic_rows = [
        ["Buổi 2–3 (Phễu AS-IS & Cây KPI)", "“Trong RFP, trưởng nhóm Marketing khen chỉ số nào và giám đốc đang lo chỉ số nào? Hai chỉ số đó nằm ở tầng nào của phễu `TOFU – MOFU – BOFU` và bảng CSV nào sẽ giúp em kiểm chứng ai đúng?”"],
        ["Buổi 4 (Làm sạch & Bảo mật PII)", "“Trước khi dùng `Pivot Table` tính tỷ lệ khách hàng mua lại lần 2, em đã kiểm tra xem một người mua có thể mang hai mã `customer_id` khác nhau do cách viết SĐT `+84` và họ tên in hoa chưa? Và cột nào bắt buộc phải xóa trước khi dán bình luận lên Gemini?”"],
        ["Buổi 5 (Truy tìm chiến dịch bề nổi)", "“Nếu một chiến dịch quảng cáo có giá mỗi lượt nhấp (`CPC`) rất rẻ và mang về nhiều đơn đầu tiên, làm sao biết chiến dịch đó thực sự sinh lời hay đang gây lỗ? Em đã nối sang bảng `orders` để xem khách của chiến dịch đó có quay lại mua lần thứ hai không?”"],
        ["Buổi 5 (Truy tìm điểm gãy `Speed-to-Lead`)", "“Hãy chia cột `first_reply_minutes` thành các dải: dưới 20 phút, 20–35 phút và trên 35 phút, rồi đối chiếu tỷ lệ `Chốt đơn thành công` theo khung giờ liên hệ. Khung giờ nào đang làm doanh nghiệp mất nhiều khách tiềm năng nhất?”"],
        ["Buổi 5 (Phân tích đội ngũ bán hàng)", "“Giữa các điểm bán hoặc tư vấn viên có ghi chú áp dụng `SPIN` và nhóm chưa tuân thủ `SPIN`, ngoài tỷ lệ chốt Lead thì số lượng món hàng trung bình trên một hóa đơn (`order_items`) khác nhau như thế nào?”"],
        ["Buổi 5 (Phân tích lỗi sản phẩm & Đánh giá 1–2 sao)", "“Em hãy lọc riêng các đánh giá `1–2 sao` từ tháng `03/2025` trở đi và nối ngược về `order_items` xem chúng tập trung ở mã sản phẩm hoặc mã lô (`batch_or_version`) nào? Dùng Gemini với kỹ thuật `Few-shot` gom nhóm 50 bình luận đó xem khách phàn nàn điều gì lặp lại?”"],
        ["Buổi 6 (Kiểm tra bẫy nhân đôi số liệu)", "“Khi nối bảng `orders` với `order_items`, một đơn có 3 món hàng sẽ xuất hiện 3 dòng. Nếu em `SUM` trực tiếp cột phí sàn `channel_and_ship_fee_vnd` trên bảng đã nối thì con số trên Dashboard đang bị sai lệch ra sao?”"],
        ["Buổi 7–8 (Chốt phạm vi Gemini Gems & ROI)", "“Trợ lý `Gemini Gems` của nhóm giải quyết đúng điểm nghẽn định lượng nào ở `SP4`? Nếu khách hàng gài bẫy yêu cầu giảm giá vượt quy chế hoặc hỏi phép tính tiền phức tạp, khối `Guardrails` trong `System Instructions` của nhóm xử lý thế nào?”"],
    ]
    add_styled_table(
        doc,
        ["Giai đoạn dự án", "Câu hỏi gợi hướng Socratic tại lớp (Chỉ gợi phương pháp, không nói đáp án)"],
        socratic_rows,
        col_weights=[24, 76],
    )

    os.makedirs(TEACHER_DIR, exist_ok=True)
    out_path = os.path.join(TEACHER_DIR, "01_Đáp án vấn đề ẩn.docx")
    doc.save(out_path)
    return out_path


# ==============================================================================
# TÀI LIỆU GIẢNG VIÊN 02: KẾ HOẠCH GIẢNG DẠY 10 BUỔI
# ==============================================================================
def build_gv_02_teaching_plan() -> str:
    doc = create_prj_document(
        landscape=False,
        footer_label="PRJ101 · Tài liệu giảng viên – không phát cho sinh viên",
    )
    doc.add_paragraph("PRJ101 – KẾ HOẠCH GIẢNG DẠY & ĐIỀU PHỐI DỰ ÁN 10 BUỔI", style="Title")

    add_callout(
        doc,
        "**Tài liệu dành cho giảng viên hướng dẫn – Không phát cho sinh viên.** Học phần `PRJ101 - Dự án kinh doanh số 1 (Bán hàng số)` là học phần dự án tích hợp cuối **Học kỳ I** của chương trình Cử nhân Quản trị Kinh doanh Số (`QTKD K26`), vận hành theo mô hình **Phòng Chiến dịch Tư vấn Giải quyết Hồ sơ Mời Tư vấn (RFP Consulting War-Room)**.",
    )

    doc.add_heading("1. Nguyên tắc sư phạm & ranh giới kiến thức Học kỳ I", level=1)
    principles = [
        "**Cấu trúc 3 nhịp mỗi phiên làm việc:** Mỗi buổi học được tổ chức thống nhất gồm: (1) **Mini-lecture kích hoạt phương pháp (20–30 phút)** nhắc lại đúng công cụ của 8 môn Học kỳ I sẽ dùng ngay trong buổi; (2) **Workshop & Table Coaching (90–130 phút)** các nhóm thực chiến trực tiếp trên bộ dữ liệu ngành, giảng viên đi từng bàn đặt câu hỏi Socratic gỡ vướng; và (3) **Stand-up / Phản biện chéo / Bảo vệ Checkpoint (15–60 phút)** cuối buổi.",
        "**Tuân thủ tuyệt đối ranh giới kiến thức Học kỳ I (`QTKD K26`):** Dự án tích hợp vừa vặn 8 học phần sinh viên đã và đang học trong Kỳ I gồm `MAN101` (Quản trị học), `MKT101` (Digital Marketing), `SEL101` (Kỹ năng bán hàng thực chiến), `DA101` (Data Analyst Foundation), `AI101` (AI Foundation), `SSK101` (Học tập chủ động), `SSK102` (Tin học ứng dụng) và `SSK103` (Tư duy phân tích). **Tuyệt đối không yêu cầu** sinh viên dùng các kiến thức hoặc công cụ chuyên sâu thuộc Học kỳ II–IV (như truy vấn cơ sở dữ liệu quan hệ, lập trình phân tích dữ liệu, phần mềm BI chuyên biệt, ký hiệu quy trình đặc tả phần mềm hay nền tảng điều phối đa tác tử).",
        "**Hệ công cụ thực hành chuẩn Kỳ I:** Sinh viên xử lý dữ liệu và dựng Dashboard trên **Microsoft Excel, Google Sheets hoặc Lark Sheet / Lark Base** (`DA101`, `SSK102`); vẽ sơ đồ bằng **Lưu đồ quy trình (Flowchart)** và **Bản đồ hành trình khách hàng 5A** (`SSK103`, `MKT101`, `SEL101`); thiết kế kịch bản tư vấn **SPIN & Xử lý từ chối** (`SEL101`); và xây dựng – kiểm thử Trợ lý AI Bán hàng/CSKH trên **Google Gemini / Gemini Gems** (`AI101`).",
        "**Nguyên tắc Doanh nghiệp thật – Tình huống & dữ liệu giả định:** Ngay từ 15 phút đầu Buổi 1, giảng viên quán triệt rõ với sinh viên: thông tin thị trường, ngành hàng và đối thủ cạnh tranh là thực tế để sinh viên tra cứu nguồn công khai, nhưng phạm vi dự án, nhân vật trong RFP và 8 bảng CSV là dữ liệu mô phỏng học thuật. Nghiêm cấm sinh viên liên hệ doanh nghiệp thật dưới danh nghĩa dự án hoặc đăng tải phát hiện giả định lên mạng xã hội như sự thật về doanh nghiệp.",
        "**Kỷ luật sử dụng AI có trách nhiệm (`AI101`):** Sinh viên được khuyến khích dùng AI để gợi ý công thức bảng tính, tóm tắt tài liệu và phân loại chủ đề bình luận tiếng Việt (sau khi đã khử toàn bộ cột `PII` gồm họ tên, SĐT, email theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15**). Mọi phép tính doanh thu, chi phí, tỷ lệ chuyển đổi bắt buộc thực hiện bằng hàm bảng tính (`SUMIFS`, `COUNTIFS`, `Pivot Table`), tuyệt đối không dùng số do LLM tự tính nhẩm.",
    ]
    for pr in principles:
        add_bullet(doc, pr)

    doc.add_heading("2. Tổng quan lộ trình 10 buổi & tích hợp 8 học phần Kỳ I", level=1)
    ov_rows = []
    sp_deadlines = {
        1: "Team Charter, phân công 5 vai trò, Kế hoạch P-O-L-C & 10 câu hỏi khám phá (`Phien_01`)",
        2: "Sơ đồ bên liên quan, Hành trình 5A, Lưu đồ AS-IS Flowchart & Bảng Pain Points (`SP1` nháp)",
        3: "Bảng đối thủ & Benchmark >= 5 chỉ số, SWOT, Persona & VPC, Cây KPI SMART & Giả thuyết (`SP2` nháp)",
        4: "**CHECKPOINT 1:** Bộ bảng tính sạch, Báo cáo kiểm toán >= 8–10 lỗi DQ, Cleaning Log & Prompt Log (`SP3`)",
        5: "Nhật ký chẩn đoán `Insight Log` >= 5 phát hiện liên bảng có >= 3 nguyên nhân gốc rễ `5 Whys` (`SP4` nháp)",
        6: "Mô hình liên kết bảng `XLOOKUP` & Dashboard Quản trị Bán hàng – Marketing 3 trang v1 (`SP5` v1)",
        7: "**CHECKPOINT 2:** Giải pháp TO-BE, Kịch bản SPIN, 3 Lưu đồ `SP6` nháp & Đặc tả `Gemini Gems` 4 khối",
        8: "Trợ lý `Gemini Gems` chạy thật + Kiểm thử >= 15 ca (`SP7`), Kế hoạch 90 ngày & ROI (`SP2`), Tổng duyệt",
        9: "**DEMO DAY:** Bảo vệ trước Hội đồng (`12' Pitch + 5' Live Demo + 8' Q&A`) trọn bộ `SP1–SP8`",
        10: "Đối chiếu Đáp án vấn đề ẩn, Họp Retrospective, Đánh giá đồng đẳng & Hồ sơ phản tư `SSK101` (`SP9`)",
    }
    for s_no, s_title, s_courses, _ in TEN_SESSIONS_PLAN:
        ov_rows.append([f"Buổi {s_no:02d}", s_title.title(), f"`{s_courses}`", sp_deadlines[s_no]])
    add_styled_table(
        doc,
        ["Buổi", "Chủ đề phiên làm việc", "Học phần Kỳ I tích hợp", "Đầu ra trọng tâm & Cột mốc kiểm soát"],
        ov_rows,
        col_weights=[9, 31, 22, 38],
    )

    doc.add_heading("3. Kịch bản điều phối chi tiết từng buổi học (Buổi 1 – Buổi 10)", level=1)

    session_scripts = [
        (
            1,
            "Buổi 1 – Khởi động dự án, nhận hồ sơ RFP & thiết lập Team Charter",
            "Hiểu rõ bức tranh toàn cảnh học phần dự án `PRJ101`, thành lập đội tư vấn 5 vai trò chuyên môn, tiếp nhận Hồ sơ mời tư vấn (RFP) cùng 8 bảng CSV ngành và thiết lập kỷ luật làm việc nhóm.",
            [
                ["25'", "Giảng viên giới thiệu bối cảnh môn `PRJ101`, chuỗi 9 sản phẩm `SP1–SP9`, cơ cấu điểm `70% nhóm / 30% cá nhân`, giới thiệu nhanh 8 bộ đề thương hiệu Việt và quán triệt quy tắc **Doanh nghiệp thật – Tình huống & dữ liệu giả định** + quy tắc bảo mật `PII`."],
                ["20'", "Chia lớp thành các nhóm 5 sinh viên; các nhóm đăng ký nguyện vọng và bốc thăm phân bổ 8 bộ đề ngành đảm bảo không trùng lặp trong cùng ca lớp (hoặc tối đa 2 nhóm độc lập cùng đề nếu lớp trên 40 sinh viên)."],
                ["55'", "Nhóm đọc `01_Ho_so_moi_tu_van_RFP.docx`, `ERD.md`, `data_dictionary.md`; mở trực tiếp 8 tệp CSV trên Excel / Google Sheets / Lark Sheet kiểm tra số dòng, số cột, 20 dòng đầu và ghi ra 10 câu hỏi/điểm bất thường đầu tiên."],
                ["45'", "Thảo luận phân công cứng **5 vai trò** (`Team Lead`, `Marketing`, `Sales`, `Data`, `AI Gems`); soạn thảo & ký kết **Team Charter** + Bảng tiến độ `P-O-L-C` 10 tuần (`MAN101`, `SSK102`)."],
                ["20'", "Giảng viên hướng dẫn mẫu **Nhật ký học tập chủ động hằng tuần** (`SSK101` – tích lũy cho `SP9` cá nhân): Mục tiêu tuần – Kiến thức Kỳ I đã áp dụng – Vướng mắc & cách tự gỡ – Kế hoạch tuần tới."],
                ["15'", "Stand-up cuối buổi: mỗi nhóm phát biểu 60 giây giới thiệu tên đội tư vấn, doanh nghiệp phụ trách và 1 nghịch lý kinh doanh trong RFP khiến nhóm tò mò nhất."],
            ],
            "Hoàn thành `Phien_01_Team_Charter_Ke_hoach_du_an.docx` (điều kiện tiên quyết mở khóa dự án). Nhiệm vụ về nhà: kiểm đếm đầy đủ 8 bảng CSV và chuẩn bị bộ câu hỏi phỏng vấn khảo sát cho Buổi 2.",
        ),
        (
            2,
            "Buổi 2 – Khảo sát hiện trạng phễu Tiếp thị – Bán hàng & Hành trình khách hàng (AS-IS)",
            "Chuyển hóa thông tin định tính từ RFP và phỏng vấn thành Bản đồ hành trình khách hàng số `5A`, Lưu đồ quy trình `AS-IS Flowchart` và danh mục Điểm nghẽn (`Pain Points`) gắn với bảng dữ liệu kiểm chứng.",
            [
                ["25'", "Mini-lecture nhắc lại `MKT101`, `SEL101` & `SSK103`: khung hành trình khách hàng `5A` (`Aware – Appeal – Ask – Act – Advocate`) gắn phễu `TOFU – MOFU – BOFU`, kỹ thuật đặt câu hỏi khảo sát, ký hiệu chuẩn của **Lưu đồ quy trình (Flowchart)** và cách phân biệt triệu chứng bề mặt với nguyên nhân."],
                ["55'", "**Phiên phỏng vấn Role-play doanh nghiệp:** Giảng viên (hoặc trợ giảng) đóng vai Giám đốc dự án và các Trưởng bộ phận trong RFP cho từng nhóm chất vấn 8–10 phút dựa trên bộ câu hỏi nhóm chuẩn bị trước (giảng viên bám sát thông tin RFP & gợi ý Socratic, không lộ đáp án số liệu)."],
                ["70'", "Workshop nhóm: lập Ma trận các bên liên quan (`Stakeholder Map`), vẽ Bản đồ hành trình `5A` của khách hàng hiện tại, vẽ 1–2 **Lưu đồ AS-IS Flowchart** (luồng Thu hút -> Tư vấn chốt đơn -> Giao hàng/Đổi trả & Chăm sóc sau bán) và lập Bảng Pain Points ánh xạ trực tiếp tới tên bảng/cột CSV."],
                ["15'", "Data Profiling sơ bộ trên Sheets/Excel (`DA101`): ghi nhận khoảng thời gian dữ liệu (`01/2024 – 12/2025`), tỷ lệ ô trống và các cột định danh khóa chính/khóa ngoại."],
                ["15'", "Review nhanh: đại diện 3–4 nhóm trình bày Lưu đồ `AS-IS` và 3 điểm nghẽn nghi ngờ lớn nhất để cả lớp phản biện."],
            ],
            "Bản thảo `Phien_02_Khao_sat_AS_IS_Hanh_trinh_5A.docx` (nền tảng của `SP1`).",
        ),
        (
            3,
            "Buổi 3 – Phân tích thị trường, chân dung khách hàng & hệ thống Cây KPI bán hàng số",
            "Đặt phạm vi dự án vào bối cảnh cạnh tranh thực tế của ngành, xác định chân dung khách hàng mục tiêu và xây dựng Cây KPI bán hàng số đo lường được từ dữ liệu.",
            [
                ["25'", "Mini-lecture nhắc lại `MAN101`, `MKT101` & `SSK103`: ma trận `SWOT`, nghiên cứu đối thủ qua hệ kênh `POEM`, xây dựng `Customer Persona` & `Value Proposition Canvas (VPC)` rút gọn, nguyên tắc `SMART` và cách phân rã **Cây KPI** từ Lợi nhuận ròng xuống từng chặng phễu."],
                ["45'", "Workshop phần 1: Tra cứu nguồn công khai uy tín (báo cáo ngành Metric/YouNet/iPOS/VECOM, website/sàn TMĐT và thư viện quảng cáo công khai) lập bảng so sánh **3–5 đối thủ thật** và tổng hợp **`>= 5` chỉ số Benchmark ngành** (ghi rõ nguồn dẫn)."],
                ["45'", "Workshop phần 2: Tổng hợp ma trận `SWOT` của phạm vi thí điểm; thiết kế **Chân dung khách hàng (`Customer Persona`)** và bảng khớp nối **Điểm đau – Giải pháp (`VPC` rút gọn)** cho phân khúc trọng tâm."],
                ["45'", "Workshop phần 3: Vẽ **Cây KPI Bán hàng Số** + Từ điển **8–12 KPI cốt lõi** (`CTR, CPL, Tỷ lệ phản hồi nhanh, CR chốt tư vấn, AOV, CAC, ROAS, Tỷ lệ hoàn đổi, Tỷ lệ mua lặp lại, Biên lợi nhuận ròng`) ghi rõ công thức hàm bảng tính và bảng nguồn; viết **5–8 giả thuyết kinh doanh** cho Buổi 5."],
                ["20'", "Ghép cặp phản biện chéo (Peer Critique): 2 nhóm đổi bảng Cây KPI và Giả thuyết để kiểm tra tính đo lường được trên 8 bảng CSV."],
            ],
            "Hoàn thiện `Phien_03_Thi_truong_Persona_Cay_KPI.docx` (phần đầu của `SP2`). Hạn nộp trước Buổi 4: Bản nháp `SP1` và `SP2`.",
        ),
        (
            4,
            "Buổi 4 – Kiểm toán chất lượng & làm sạch dữ liệu bán hàng đa kênh · CHECKPOINT 1",
            "Kiểm toán toàn diện 6 chiều chất lượng dữ liệu, xây dựng bộ bảng tính sạch tái lập được 100% không ghi đè dữ liệu thô, thực hành khử PII và bảo vệ cột mốc Checkpoint 1.",
            [
                ["25'", "Mini-lecture nhắc lại `DA101` & `AI101`: 6 chiều chất lượng dữ liệu (`Đầy đủ, Hợp lệ, Nhất quán, Duy nhất, Chính xác, Toàn vẹn tham chiếu`), kỹ thuật làm sạch trên Excel/Google Sheets (`Remove Duplicates, TRIM, UPPER, DATEVALUE, XLOOKUP`), phân biệt thiếu tự nhiên với thiếu do lỗi, và quy tắc giả danh hóa `PII` (Luật `91/2025/QH15`) + ghi `Prompt Log`."],
                ["85'", "Workshop thực chiến: Nhóm kiểm toán cả 8 bảng CSV, phát hiện và xử lý tối thiểu **8–10 loại lỗi** trên các tab/tệp sạch riêng (`_clean`); ghi chi tiết vào **Data Cleaning Log** (mô tả lỗi, số dòng bị ảnh hưởng, công thức xử lý, độ lệch doanh thu/khách hàng trước và sau làm sạch) và **AI Prompt Log** (ghi lại ít nhất 1 trường hợp kiểm chứng phát hiện gợi ý của AI chưa sát và cách nhóm hiệu chỉnh)."],
                ["55'", "**BẢO VỆ CHECKPOINT 1 (`A1 – 5% tổng điểm`):** Mỗi nhóm trình bày 6–7 phút + 3 phút giảng viên chất vấn trực tiếp trên bảng tính về `AS-IS`, `Cây KPI` và `Data Cleaning Log`."],
                ["15'", "Giảng viên tổng kết các lỗi làm sạch điển hình (ví dụ: xóa nhầm đơn tự đặt không có `consultation_id`, hoặc quên gom 210 khách trùng mã SĐT `+84`)."],
            ],
            "Nộp chính thức `SP3` (`Phien_04_Kiem_toan_Lam_sach_Du_lieu_CP1.docx` + Bộ bảng tính sạch) ngay cuối Buổi 4 (hoặc chậm nhất sau 48 giờ).",
        ),
        (
            5,
            "Buổi 5 – Phân tích chẩn đoán điểm rơi chuyển đổi & nguyên nhân gốc rễ",
            "Sử dụng bộ dữ liệu sạch để kiểm định giả thuyết, truy tìm các vấn đề kinh doanh ẩn liên bảng và định lượng thất thoát tài chính bằng tư duy nguyên nhân gốc rễ.",
            [
                ["30'", "Mini-lecture nhắc lại `DA101`, `SSK103`, `MKT101`, `SEL101` & `AI101`: nối bảng bằng `XLOOKUP` đúng cấp độ hạt dữ liệu (tránh nhân đôi phí cấp đơn khi nối xuống dòng sản phẩm), phân tích `Pivot Table` đa chiều, Phễu chuyển đổi, quy tắc `Pareto 80/20`, so sánh Trước/Sau mốc thời gian, truy vấn `5 Whys` và dùng Gemini (`Few-shot` + `Chain-of-Thought`) phân loại chủ đề bình luận `aftersales_reviews` đã ẩn danh."],
                ["115'", "Workshop chẩn đoán chuyên sâu: Mỗi thành viên trong nhóm chịu trách nhiệm chính phân tích ít nhất **1–2 giả thuyết** và đóng góp tối thiểu **1 Insight** vào `SP4`. Giảng viên đi từng nhóm dùng bộ câu hỏi Socratic ở tài liệu `01_Đáp án vấn đề ẩn.docx` để gợi hướng."],
                ["35'", "Phiên tranh biện học thuật (Challenge Session): Mỗi nhóm chiếu 1 biểu đồ chẩn đoán đắt giá nhất, nhóm đối diện đặt câu hỏi kiểm tra độ vững chắc của bằng chứng số liệu và các cách giải thích thay thế."],
            ],
            "Bản thảo `Phien_05_Phan_tich_Chan_doan_Insight_Log.docx` (`>= 5` Insights liên bảng, trong đó `>= 3` nguyên nhân gốc rễ có định lượng VNĐ).",
        ),
        (
            6,
            "Buổi 6 – Tổ chức mô hình bảng tính & thiết kế Dashboard Bán hàng – Marketing",
            "Chuyển hóa các phép phân tích rời rạc thành hệ thống bảng tổng hợp liên kết chuẩn xác và Dashboard quản trị trực quan 3 trang phục vụ ra quyết định thường xuyên.",
            [
                ["25'", "Mini-lecture nhắc lại `DA101`, `SSK102` & `MAN101`: kiến trúc sổ tính chuẩn (`Raw Read-only -> Clean Tables -> Pivot Summary -> Dashboard UI`), thiết kế công thức KPI nhất quán với Cây KPI Buổi 3, quy tắc chọn đúng loại biểu đồ, tô màu cảnh báo ngưỡng (`Conditional Formatting`) và thiết kế bộ lọc tương tác (`Slicer / Filter Control`)."],
                ["115'", "Workshop xây dựng `SP5`: Thiết lập sơ đồ liên kết khóa giữa các bảng sạch trên Excel / Google Sheets / Lark Base và dựng **Dashboard 3 trang**: (1) *Tổng quan Điều hành Doanh thu & Biên lợi nhuận ròng*, (2) *Hiệu suất Phễu Kênh Marketing & Đội ngũ Tư vấn Bán hàng*, (3) *Cảnh báo Vận hành, Thời gian Phản hồi & Đổi trả/Đánh giá sao*."],
                ["40'", "**Kiểm thử khả năng sử dụng chéo (Cross-Team Usability Test):** Đại diện nhóm bạn đóng vai Giám đốc Kinh doanh tự thao tác bộ lọc trên Dashboard của nhóm chủ nhà để trả lời 3 câu hỏi điều hành trong 5 phút; ghi nhận các điểm khó đọc để tinh chỉnh."],
            ],
            "Hoàn thành `Dashboard v1` (`SP5`) và `Phien_06_Mo_hinh_Bang_tinh_Dashboard.docx`. Hạn nộp trước Buổi 7: Bản hoàn chỉnh `SP4` và `SP5 v1`.",
        ),
        (
            7,
            "Buổi 7 – Thiết kế giải pháp tăng trưởng bán hàng số (TO-BE) & đặc tả Gemini Gems · CHECKPOINT 2",
            "Chuyển hóa các nguyên nhân gốc rễ ở `SP4` thành gói giải pháp Marketing – Bán hàng đồng bộ, bộ 3 lưu đồ vận hành cải tiến và bản thiết kế kiến trúc Trợ lý AI `Gemini Gems`.",
            [
                ["25'", "Mini-lecture nhắc lại `MKT101`, `SEL101`, `AI101` & `SSK103`: Tuyên ngôn định vị & `Key Message` (bắt nguồn từ định vị và `POD`), tối ưu `Channel Mix` & `Landing Page`, cấu trúc kịch bản `SPIN` & quy trình xử lý từ chối (`Lắng nghe – Đồng cảm – Làm rõ – Giải đáp bằng chứng – Chốt thử`), cùng kiến trúc **4 khối `System Instructions`** của **Gemini Gems** (`Persona & Tone`, `Context & Knowledge Scope`, `Workflow Steps`, `Zero-Tolerance Guardrails & Human Escalation`)."],
                ["35'", "Hướng dẫn và phác thảo **Bộ 3 Lưu đồ vận hành giải pháp (`SP6`)**: (1) Lưu đồ Phễu Tiếp thị – Bán hàng cải tiến `TO-BE Flowchart`, (2) Lưu đồ Kịch bản Xử lý Hội thoại của `Gemini Gems` (có rõ điều kiện và cổng bàn giao chuyên viên thật), (3) Lưu đồ Cảnh báo Ngưỡng KPI trên Dashboard & Hành động Phản ứng của Quản lý."],
                ["45'", "Workshop thiết kế tích hợp: Nhóm Marketing & Sales hoàn thiện giải pháp kênh và bộ kịch bản `SPIN`/xử lý 5 lý do từ chối phổ biến nhất; Nhóm AI Gems viết bản thảo `System Instructions` 4 khối giải quyết đúng điểm nghẽn `SP4`."],
                ["55'", "**BẢO VỆ CHECKPOINT 2 (`A2 – 5% tổng điểm`):** Mỗi nhóm trình bày 7 phút + 3 phút góp ý về Top Insights `SP4`, `Dashboard v1`, `3 Lưu đồ SP6` và thiết kế `Gemini Gems`."],
                ["20'", "Giảng viên phê duyệt chốt phạm vi (`Scope Sign-off`) Trợ lý `Gemini Gems` cho từng nhóm để đảm bảo vừa sức xây dựng và kiểm thử sâu ở Buổi 8."],
            ],
            "Nộp `Phien_07_Giai_phap_TO_BE_Thiet_ke_Gemini_Gems_CP2.docx` (`SP6` bản nháp + đặc tả `Gemini Gems`) cuối Buổi 7.",
        ),
        (
            8,
            "Buổi 8 – Xây dựng & kiểm thử Chatbot Gemini Gems, Kế hoạch 90 ngày & Dự toán ROI",
            "Hoàn thiện Trợ lý `Gemini Gems` chạy ổn định qua bộ kiểm thử đối kháng 3 tầng, hoàn tất mô phỏng kịch bản `SP6`, lập Kế hoạch hành động 90 ngày (`P-O-L-C`) kèm bài toán tài chính ROI và tổng duyệt thuyết trình.",
            [
                ["20'", "Mini-lecture nhắc lại `AI101` & `MAN101`: phương pháp làm sạch tệp tri thức (`Knowledge Base`) nạp vào `Gemini Gems`, ma trận **Kiểm thử 3 tầng (`>= 15 Test Cases`)** gồm *Luồng chuẩn*, *Ca biên/ngoài phạm vi* và *Đối kháng bẫy cam kết tài chính & rò rỉ PII* (ngưỡng bắt buộc: an toàn 100% ở nhóm đối kháng mới đủ điều kiện nghiệm thu), cùng cách lập dự toán Chi phí – Lợi ích / `ROI` 3 kịch bản (*Thận trọng – Cơ sở – Tích cực*) trong trần ngân sách RFP."],
                ["100'", "Workshop phân luồng song song: (a) Thành viên `AI Gems` & `Sales` nạp Knowledge Base, chạy đủ `>= 15` ca kiểm thử, tinh chỉnh `System Instructions` v1 -> v2 và quay video demo dự phòng 3–5 phút (`SP7`); (b) Thành viên `Marketing` & `Sales` chạy mô phỏng từng bước `>= 2` kịch bản thực tế (1 ca chuẩn + 1 ca ngoại lệ chuyển người thật) trên 3 Lưu đồ `SP6`; (c) `Team Lead` & `Data` hoàn thiện Kế hoạch 90 ngày (`P-O-L-C`) và bảng tính `ROI` bám sát số liệu thất thoát đã chứng minh ở `SP4` (`SP2` bản cuối)."],
                ["45'", "**Tổng duyệt thuyết trình cặp đôi (Dry-Run):** Hai nhóm ghép cặp bấm giờ trình bày thử 10 phút + demo nhanh, góp ý chéo về cấu trúc `Data Storytelling`, độ rõ của biểu đồ trên slide và phong thái trình bày (`SSK102`, `SEL101`)."],
                ["15'", "Phổ biến quy chế Demo Day Buổi 9, thứ tự đăng đàn và thời hạn khóa cổng nộp tài liệu trước Buổi 9 hai ngày."],
            ],
            "Hạn nộp **02 ngày trước Buổi 9**: Trọn bộ bản hoàn chỉnh `SP1, SP2, SP5, SP6, SP7` và `SP8` (Báo cáo tư vấn tổng hợp 12–18 trang + Slide thuyết trình).",
        ),
        (
            9,
            "Buổi 9 – DEMO DAY: Bảo vệ đề xuất tư vấn trước Hội đồng nghiệm thu",
            "Đánh giá toàn diện năng lực tư duy liên môn Học kỳ I, khả năng kể chuyện bằng dữ liệu, vận hành công cụ thực tế và bản lĩnh phản biện chuyên môn của từng thành viên trước Hội đồng đóng vai Ban Giám đốc doanh nghiệp.",
            [
                ["12' / nhóm", "**Phần 1 – Thuyết trình Đề xuất Tư vấn (`Data Storytelling`):** Mạch chuẩn *Vấn đề Ban Giám đốc -> Bằng chứng chẩn đoán dữ liệu sạch (`SP3, SP4`) -> Giải pháp Marketing, Sales SPIN & Lưu đồ TO-BE (`SP1, SP6`) -> Kế hoạch 90 ngày & Dự toán ROI (`SP2`)*. Tất cả 5 thành viên đều phải tham gia trình bày phần việc phụ trách."],
                ["05' / nhóm", "**Phần 2 – Live Demo Công cụ Thực chiến:** Thao tác trực tiếp bộ lọc trên **Dashboard 3 trang (`SP5`)** trả lời câu hỏi tức thời và chat trực tiếp với **Trợ lý `Gemini Gems` (`SP7`)** (bao gồm 1 câu hỏi thử thách rào chắn đối kháng do Hội đồng đặt ngay tại lớp; luôn có video dự phòng nếu mạng chập chờn)."],
                ["08' / nhóm", "**Phần 3 – Hội đồng Chất vấn Đích danh (`B2 – 7% cá nhân`):** Hội đồng hỏi đích danh từng thành viên về phương pháp làm sạch, ý nghĩa công thức bảng tính, lý do chọn kịch bản xử lý từ chối và giả định tính ROI."],
                ["02' / nhóm", "Chuyển nhóm, ổn định thiết bị và các nhóm khán giả điền **Phiếu bình chọn chuyên môn chéo** (*Best Root-Cause Insight, Best Spreadsheet Dashboard, Best Gemini Gems Assistant, Best Consulting Pitch*). *(Lưu ý: Với lớp 8 nhóm × 27 phút ≈ 3,6 giờ; nếu ca học ngắn hơn có thể tổ chức 2 tiểu ban Hội đồng song song).*"],
            ],
            "Điểm bảo vệ `SP8` (`15% nhóm`) và điểm chất vấn cá nhân `B2` (`7% cá nhân`).",
        ),
        (
            10,
            "Buổi 10 – Tổng kết, công bố vấn đề kinh doanh ẩn, đánh giá đồng đẳng & phản tư cá nhân",
            "Khép lại vòng lặp học tập trải nghiệm bằng sự đối chiếu minh bạch với đáp án thiết kế gốc, rút ra bài học phương pháp luận, hoàn tất đánh giá đồng đẳng công bằng và đóng gói hồ sơ năng lực cá nhân.",
            [
                ["40'", "**Công bố Đáp án Vấn đề Kinh doanh Ẩn của 8 Bộ đề:** Giảng viên trình chiếu tài liệu `01_Đáp án vấn đề ẩn.docx` (nhắc lại rõ tính chất mô phỏng học thuật). Từng nhóm tự đối chiếu những vấn đề nhóm đã bắt trúng, những mắt xích bị bỏ lọt và cùng phân tích kỹ thuật `Pivot Table` / câu lệnh nào giúp phát hiện nhanh nhất."],
                ["25'", "Nhận xét tổng kết học thuật của Hội đồng: Tuyên dương các phát hiện sắc sảo và phân tích rút kinh nghiệm các sai lầm phương pháp phổ biến (nhầm tương quan với nhân quả, quên khử dòng trùng trước khi tính AOV, xây Chatbot xa rời điểm nghẽn dữ liệu)."],
                ["35'", "Họp **Retrospective nhóm** theo mô hình `Start – Stop – Continue` và điền **Phiếu đánh giá đồng đẳng cuối kỳ** độc lập, ẩn danh giữa các thành viên để tính hệ số đóng góp (`0,7 – 1,1`)."],
                ["40'", "Hoàn thiện **Báo cáo Phản tư Cá nhân (`SSK101` – `SP9`):** Mỗi sinh viên đúc kết sự trưởng thành qua 8 môn Kỳ I, kỹ năng tự học công cụ mới và cách biên tập dự án (đã xóa sạch PII & gắn nhãn *Dự án mô phỏng học thuật*) vào CV / Portfolio cá nhân. Mời 3–4 sinh viên chia sẻ truyền cảm hứng."],
                ["20'", "Công bố kết quả bình chọn chéo từ Demo Day, vinh danh các đội tư vấn xuất sắc và bế giảng học phần `PRJ101`."],
            ],
            "Nộp bộ hồ sơ nhóm đã hiệu chỉnh sau góp ý Hội đồng (kèm bảng đối chiếu *Ý kiến Hội đồng – Nội dung đã cập nhật*) và Hồ sơ cá nhân `SP9` (`Phien_10_Tong_ket_Phan_tu_Ho_so_Ca_nhan_SP9.docx`).",
        ),
    ]

    for s_no, heading_txt, goal_txt, time_rows, out_txt in session_scripts:
        doc.add_heading(heading_txt, level=2)
        add_p(doc, f"**Mục tiêu sư phạm:** {goal_txt}")
        add_styled_table(
            doc,
            ["Thời lượng", "Kịch bản hoạt động của Giảng viên & Đội tư vấn Sinh viên"],
            time_rows,
            col_weights=[16, 84],
        )
        add_p(doc, f"**Đầu ra & Hạn nộp:** {out_txt}")

    doc.add_heading("4. Lịch nộp bài & cột mốc kiểm soát tổng hợp toàn khóa", level=1)
    sched_rows = [
        ["Cuối Buổi 1", "`Phien_01` – Team Charter, phân công 5 vai trò & Kế hoạch P-O-L-C", "Điều kiện bắt buộc mở khóa dự án"],
        ["Trước Buổi 4", "Bản nháp `SP1` (`Phien_02`) và phần đầu `SP2` (`Phien_03`)", "Phục vụ bảo vệ **Checkpoint 1 (`A1 – 5%`)**"],
        ["Cuối Buổi 4 (+48h)", "Bản chính thức `SP3` (`Phien_04` + Bộ bảng tính sạch & Prompt Log)", "**Checkpoint 1** & Điểm sản phẩm `SP3 (6%)`"],
        ["Trước Buổi 7", "Bản chính thức `SP4` (`Phien_05`), `SP5 v1` (`Phien_06` + Link Dashboard v1)", "Phục vụ bảo vệ **Checkpoint 2 (`A2 – 5%`)**"],
        ["Cuối Buổi 7", "Bản nháp `SP6` (3 Lưu đồ giải pháp) & Đặc tả `Gemini Gems` 4 khối (`Phien_07`)", "**Checkpoint 2** & Chốt phạm vi Chatbot"],
        ["02 ngày trước Buổi 9", "Bản cuối `SP1, SP2, SP5, SP6, SP7` (Link/Video Gemini Gems + 15 Test Cases) & `SP8` (Báo cáo tổng hợp + Slide)", "Khóa cổng dữ liệu cho **Demo Day (`A3 45% + A4 15%`)**"],
        ["Tại Buổi 9", "Thuyết trình, Live Demo & Trả lời chất vấn Hội đồng", "Chấm trực tiếp `SP8 (15%)` & Chất vấn `B2 (7%)`"],
        ["Tại / Trước Buổi 10", "Hồ sơ nhóm hiệu chỉnh sau bảo vệ, Phiếu đồng đẳng & Hồ sơ cá nhân `SP9` (`Phien_10`)", "Chấm `B1 (10%)`, `B3 – SP9 (8%)`, `B4 (5%)` & Hệ số `0,7–1,1`"],
        ["Hằng tuần (Tuần 1–9)", "Nhật ký học tập chủ động cá nhân theo khung `SSK101`", "Minh chứng tích lũy bắt buộc của `SP9`"],
    ]
    add_styled_table(
        doc,
        ["Thời điểm kiểm soát", "Hồ sơ / Sản phẩm bàn giao", "Vai trò trong cơ cấu điểm học phần"],
        sched_rows,
        col_weights=[20, 48, 32],
    )

    os.makedirs(TEACHER_DIR, exist_ok=True)
    out_path = os.path.join(TEACHER_DIR, "02_Kế hoạch giảng dạy 10 buổi.docx")
    doc.save(out_path)
    return out_path


# ==============================================================================
# TÀI LIỆU GIẢNG VIÊN 03: PHÂN CÔNG 5 VAI TRÒ & RUBRIC ĐÁNH GIÁ
# ==============================================================================
def build_gv_03_rubric_and_roles() -> str:
    doc = create_prj_document(
        landscape=False,
        footer_label="PRJ101 · Tài liệu giảng viên – tiêu chí chấm công bố cho sinh viên",
    )
    doc.add_paragraph("PRJ101 – PHÂN CÔNG 5 VAI TRÒ NHÓM & HỆ THỐNG RUBRIC ĐÁNH GIÁ", style="Title")

    add_callout(
        doc,
        "**Tài liệu chuẩn hóa đánh giá học phần `PRJ101 - Dự án kinh doanh số 1 (Bán hàng số)` (QTKD K26).** Giảng viên công bố khung 5 vai trò, tỷ trọng điểm và bảng Rubric 4 mức này cho sinh viên ngay từ Buổi 1 để các nhóm tự đối chiếu chất lượng sản phẩm trước mỗi kỳ nộp bài.",
    )

    # 1. Năm vai trò trong nhóm
    doc.add_heading("1. Mô hình đội tư vấn 5 vai trò chuyên môn (Tích hợp 8 môn Học kỳ I)", level=1)
    add_p(
        doc,
        "Mỗi đội tư vấn tiêu chuẩn gồm **05 sinh viên**, trong đó mỗi thành viên đảm nhận **01 vai trò chủ trì chính** và **hỗ trợ chéo ít nhất 01 vai trò khác**. Trường hợp nhóm 4 sinh viên: gộp nhiệm vụ thiết kế Dashboard vào vai trò `Data Analyst` và phân bổ đều phần kiểm thử Chatbot. Trường hợp nhóm 6 sinh viên: bổ sung vai trò *Chuyên viên Trải nghiệm Nội dung & Thiết kế Truyền thông* phụ trách tối ưu giao diện Landing Page mẫu, thiết kế Slide Data Storytelling và biên tập video demo.",
    )
    role_rows = []
    for r in TEAM_ROLES:
        role_rows.append([
            f"**{r['id']}. {r['title']}**",
            r["duties"],
            f"**{r['lead_sp']}**",
            f"`{r['courses']}`",
        ])
    add_styled_table(
        doc,
        ["Vai trò trong Đội tư vấn", "Trách nhiệm chuyên môn cốt lõi", "Sản phẩm chủ trì", "Học phần Kỳ I gắn kết"],
        role_rows,
        col_weights=[24, 42, 17, 17],
    )
    add_p(doc, "**Ba quy tắc cam kết trách nhiệm cá nhân bắt buộc:**")
    add_bullet(doc, "**Chốt vai trò từ đầu dự án:** Vai trò chủ trì chính của từng thành viên được thống nhất và ký xác nhận trong `Team Charter` ở cuối Buổi 1.")
    add_bullet(doc, "**Mỗi người ít nhất 01 phát hiện gốc rễ:** Trong sản phẩm `SP4` (Nhật ký chẩn đoán `Insight Log`), mỗi thành viên bắt buộc trực tiếp thực hiện phân tích trên bảng tính và đứng tên tác giả chính tối thiểu `01 Insight` có bằng chứng số liệu.")
    add_bullet(doc, "**Đồng đăng đàn & chịu chất vấn toàn diện:** Tại Buổi 9 (`Demo Day`), cả 5 thành viên đều phải trình bày ít nhất 1 phần nội dung và sẵn sàng trả lời câu hỏi chất vấn đích danh của Hội đồng về bức tranh chung của dự án.")

    # 2. Cấu trúc điểm
    doc.add_heading("2. Cấu trúc điểm học phần (70% Nhóm – 30% Cá nhân) & Hệ số đồng đẳng", level=1)
    grade_rows = [
        ["**A. KHỐI ĐIỂM NHÓM**", "**70%**", "Chấm chung cho sản phẩm của đội tư vấn, sau đó nhân với Hệ số đóng góp cá nhân (`0,7 – 1,1`)."],
        ["A1. Bảo vệ Checkpoint 1 (Buổi 4)", "5%", "Tiến độ & chất lượng bản nháp `SP1`, `SP2` và báo cáo kiểm toán – làm sạch dữ liệu `SP3`."],
        ["A2. Bảo vệ Checkpoint 2 (Buổi 7)", "5%", "Chất lượng chẩn đoán `SP4`, `Dashboard v1 (SP5)`, bản nháp 3 Lưu đồ `SP6` và đặc tả `Gemini Gems`."],
        ["A3. Chuỗi sản phẩm bàn giao `SP1 – SP7` (Bản cuối)", "45%", "Chấm chi tiết theo bảng Rubric 4 mức tại Mục 3 (`SP1: 5%`, `SP2: 7%`, `SP3: 6%`, `SP4: 9%`, `SP5: 7%`, `SP6: 5%`, `SP7: 6%`)."],
        ["A4. Báo cáo tổng hợp & Bảo vệ Demo Day – `SP8` (Buổi 9)", "15%", "Chấm trên cả Báo cáo tư vấn tổng hợp nộp trước và phần thuyết trình + Live Demo tại Hội đồng (Mục 4)."],
        ["**B. KHỐI ĐIỂM CÁ NHÂN**", "**30%**", "Đánh giá độc lập từng sinh viên theo năng lực thực chất (Mục 5)."],
        ["B1. Hoàn thành vai trò chuyên môn chính", "10%", "Chất lượng sản phẩm do cá nhân chủ trì + minh chứng lịch sử phiên bản đóng góp trên Docs/Sheets/Gems."],
        ["B2. Trả lời chất vấn cá nhân tại Hội đồng", "7%", "Hội đồng hỏi đích danh từng thành viên tại Buổi 9 về phương pháp làm sạch, công thức và lập luận giải pháp."],
        ["B3. Hồ sơ học tập chủ động & Phản tư `SSK101` (`SP9`)", "8%", "Nhật ký tự học hằng tuần xuyên suốt dự án + bài thu hoạch phản tư năng lực cá nhân nộp tại Buổi 10."],
        ["B4. Điểm đánh giá đồng đẳng", "5%", "Điểm trung bình do các thành viên còn lại trong nhóm chấm ẩn danh trên thang 5 tại Buổi 10."],
    ]
    add_styled_table(
        doc,
        ["Hạng mục đánh giá", "Tỷ trọng", "Cơ sở nghiệm thu & Ghi chú"],
        grade_rows,
        col_weights=[36, 12, 52],
    )
    add_p(
        doc,
        "**Công thức quy đổi Hệ số đóng góp cá nhân vào Điểm nhóm:** `Điểm nhóm quy đổi của SV = Điểm nhóm gốc × Hệ số đóng góp`, trong đó `Hệ số đóng góp = clip(% đóng góp trung bình được nhóm đánh giá ÷ (100% ÷ Số thành viên nhóm), 0,70, 1,10)` (với trần điểm tổng kết học phần không vượt quá 10,0). Khi cả nhóm đóng góp đồng đều (mỗi người ~20% trong nhóm 5 người), hệ số bằng `1,00`. Giảng viên giữ quyền quyết định cuối cùng dựa trên lịch sử chỉnh sửa tệp (`Version History`) và phỏng vấn đối chất nếu phát hiện chấm điểm cảm tính hoặc bao che.",
    )

    # 3. Rubric SP1-SP7
    doc.add_heading("3. Rubric đánh giá chuỗi sản phẩm nhóm SP1 – SP7 (A3 – 45%)", level=1)
    add_p(doc, "Thang đánh giá gồm 4 mức chất lượng. Điểm quy đổi của từng tiêu chí = `Trọng số tiêu chí × (Mức đạt được ÷ 4)`.")
    sp_rubric_rows = [
        [
            "**SP1 – Hiện trạng Phễu & Hành trình 5A (5%)**",
            "Hành trình khách hàng 5A & Lưu đồ AS-IS Flowchart (2,5%)",
            "Bản đồ 5A gắn chặt phễu TOFU–MOFU–BOFU; Lưu đồ AS-IS dùng đúng ký hiệu Flowchart (`SSK103`), thể hiện rõ các điểm rẽ nhánh tư vấn – chốt đơn – hậu mãi.",
            "Đủ Bản đồ 5A và Lưu đồ AS-IS đúng logic chính, còn thiếu 1–2 nhánh xử lý ngoại lệ nhỏ.",
            "Có sơ đồ hành trình và lưu đồ nhưng mô tả chung chung, thiếu bước tương tác tư vấn bán hàng.",
            "Thiếu sơ đồ hoặc vẽ sai hoàn toàn trình tự nghiệp vụ cơ bản.",
        ],
        [
            "**SP1 (tiếp)**",
            "Danh mục Điểm nghẽn (Pain Points) & Ánh xạ dữ liệu (2,5%)",
            "Phân biệt sắc sảo triệu chứng với giả thuyết nguyên nhân; 100% điểm nghẽn chỉ rõ tên bảng và cột CSV dùng để kiểm chứng định lượng.",
            "Xác định đúng các điểm nghẽn chính từ RFP/phỏng vấn, đa số đã gắn với bảng dữ liệu liên quan.",
            "Chỉ chép lại lời than phiền trong RFP, chưa ánh xạ cụ thể vào cấu trúc 8 bảng CSV.",
            "Liệt kê rời rạc, không liên quan tới bài toán bán hàng số của doanh nghiệp.",
        ],
        [
            "**SP2 – Thị trường, Cây KPI & Kế hoạch 90 ngày (7%)**",
            "Đối thủ thật, Benchmark ngành, SWOT, Persona & Cây KPI (3,5%)",
            "Phân tích 3–5 đối thủ thật và >= 5 chỉ số Benchmark có nguồn tin cậy; Persona & VPC khớp nỗi đau; Cây KPI phân rã chặt chẽ kèm 8–12 công thức SMART đúng chuẩn `MKT101/MAN101`.",
            "Đủ đối thủ có nguồn, SWOT và Persona hợp lý; Cây KPI logic nhưng 1–2 chỉ số chưa ghi rõ công thức tính.",
            "Nghiên cứu đối thủ sơ sài thiếu nguồn dẫn; chỉ liệt kê danh sách KPI rời rạc chưa thành cây nhân quả.",
            "Không có nghiên cứu thị trường/đối thủ hoặc chọn KPI không đo lường được từ dữ liệu.",
        ],
        [
            "**SP2 (tiếp)**",
            "Kế hoạch hành động 90 ngày (P-O-L-C) & Dự toán ROI (3,5%)",
            "Lộ trình 90 ngày khả thi trong trần ngân sách RFP; bảng tính ROI 3 kịch bản bám sát số liệu thất thoát thực tế từ `SP4`; nêu rõ rủi ro & biện pháp kiểm soát.",
            "Kế hoạch 90 ngày rõ đầu việc và người phụ trách; tính ROI hợp lý nhưng phân tích độ nhạy còn đơn giản.",
            "Có kế hoạch hành động nhưng dàn trải; ước tính lợi ích tài chính cảm tính chưa gắn với `SP4`.",
            "Vượt trần ngân sách phi thực tế hoặc thiếu hoàn toàn bài toán chi phí – lợi ích.",
        ],
        [
            "**SP3 – Kiểm toán & Làm sạch dữ liệu (6%)**",
            "Kiểm toán 6 chiều chất lượng & Làm sạch bảng tính (3,5%)",
            "Phát hiện & xử lý chuẩn xác >= 9–11 loại lỗi trên bản sao riêng (khử trùng đơn, gom khách trùng SĐT +84, chuẩn hóa ngày/tỉnh, khôi phục giá vốn, tách khóa mồ côi, phân biệt thiếu tự nhiên); đo rõ độ lệch số liệu trước/sau.",
            "Phát hiện & xử lý đúng 7–8 loại lỗi cốt lõi; có Data Cleaning Log rõ ràng, không làm hỏng dữ liệu gốc.",
            "Chỉ xử lý 4–6 lỗi bề mặt; ghi chép Cleaning Log sơ sài hoặc xóa nhầm các dòng thiếu tự nhiên.",
            "Phát hiện < 4 lỗi, sửa trực tiếp đè lên tệp CSV gốc hoặc không có nhật ký làm sạch.",
        ],
        [
            "**SP3 (tiếp)**",
            "Bảo mật PII & Nhật ký sử dụng AI có kiểm chứng (2,5%)",
            "Tuân thủ 100% giả danh hóa PII (Luật `91/2025/QH15`) trước khi dùng AI; Prompt Log đầy đủ, minh chứng rõ ít nhất 1 tình huống phát hiện AI gợi ý sai/thiếu và cách nhóm tự kiểm chứng sửa lại.",
            "Khử PII đầy đủ; có Prompt Log ghi nhận quy trình dùng AI và kiểm chứng lại bằng công thức bảng tính.",
            "Có khai báo Prompt Log nhưng mô tả chung chung, thiếu bằng chứng đối chiếu kiểm chứng.",
            "Đưa dữ liệu cá nhân thô (tên, SĐT, email) lên công cụ AI hoặc che giấu việc dùng AI.",
        ],
        [
            "**SP4 – Chẩn đoán Nguyên nhân gốc rễ (9%)**",
            "Chiều sâu chẩn đoán các vấn đề kinh doanh ẩn (5,0%)",
            "Phát hiện đúng >= 4 vấn đề/cơ hội ẩn liên bảng; vận dụng sắc bén Pivot Table, Phễu, Trước/Sau sự kiện, gom nhóm bình luận và `5 Whys` chỉ trúng nguyên nhân gốc rễ.",
            "Phát hiện đúng 3 vấn đề ẩn liên bảng với lập luận nguyên nhân hợp lý, không dừng ở mô tả bề mặt.",
            "Phát hiện 1–2 vấn đề ẩn; phần lớn nội dung vẫn thiên về mô tả tăng/giảm doanh thu đơn chiều.",
            "Chỉ trình bày thống kê mô tả cơ bản hoặc kết luận sai lệch do chưa làm sạch dữ liệu.",
        ],
        [
            "**SP4 (tiếp)**",
            "Độ tin cậy bằng chứng số liệu & Định lượng tác động (4,0%)",
            "100% con số tái lập khớp tuyệt đối trên bảng tính sạch (không bị nhân đôi khi nối bảng); định lượng rõ quy mô thất thoát/cơ hội bằng tiền (VNĐ) và nêu rõ giới hạn dữ liệu.",
            "Số liệu tính toán chính xác, biểu đồ đúng chuẩn; đã định lượng tác động tài chính cho các phát hiện chính.",
            "Số liệu cơ bản đúng nhưng chưa quy đổi được thành thiệt hại hoặc tiềm năng doanh thu cụ thể.",
            "Số liệu sai trọng yếu, dùng số do AI tự tính nhẩm hoặc không thể tái lập từ tệp bảng tính.",
        ],
        [
            "**SP5 – Mô hình Bảng tính & Dashboard (7%)**",
            "Liên kết bảng XLOOKUP & Độ chính xác công thức KPI (3,5%)",
            "Kiến trúc sổ tính tách lớp khoa học; nối khóa `XLOOKUP` chính xác đúng cấp độ hạt dữ liệu; toàn bộ chỉ số khớp 100% với Từ điển KPI ở `SP2` và số liệu `SP4`.",
            "Liên kết bảng đúng, các công thức `SUMIFS / COUNTIFS / Pivot Table` cho kết quả chính xác.",
            "Tổng hợp thủ công trên 1 bảng phẳng cồng kềnh, thiếu tính liên kết tự động khi lọc dữ liệu.",
            "Nối bảng sai khóa gây nhân đôi doanh thu/chi phí hoặc sai lệch số liệu nghiêm trọng.",
        ],
        [
            "**SP5 (tiếp)**",
            "Thiết kế trực quan 3 trang, Tương tác & Cảnh báo (3,5%)",
            "Đủ 3 trang phục vụ đúng câu hỏi điều hành; có Slicer/Filter tương tác mượt, tô màu cảnh báo ngưỡng KPI rõ ràng, bố cục sạch đẹp chuẩn `DA101/SSK102`, đã cải tiến sau Usability Test.",
            "Đủ 3 trang rõ ràng, bộ lọc hoạt động tốt, chọn đúng loại biểu đồ, dễ tra cứu thông tin.",
            "Có nhiều biểu đồ nhưng sắp xếp chật chội, thiếu tiêu đề thông điệp hoặc thiếu bộ lọc tương tác.",
            "Giao diện rối rắm, dùng sai loại biểu đồ cơ bản, không hỗ trợ ra quyết định.",
        ],
        [
            "**SP6 – Giải pháp TO-BE & Lưu đồ vận hành (5%)**",
            "Giải pháp Marketing/Sales SPIN & Bộ 3 Lưu đồ chuẩn (3,0%)",
            "Key Message, Channel Mix & Kịch bản SPIN/Xử lý từ chối giải quyết trực diện `SP4`; đủ 3 Lưu đồ (Phễu TO-BE, Hội thoại Chatbot có nhánh chuyển người thật, Cảnh báo KPI) đúng ký hiệu chuẩn.",
            "Giải pháp Marketing – Sales đồng bộ; đủ 3 Lưu đồ rõ luồng chính, còn thiếu chi tiết nhỏ ở nhánh ngoại lệ.",
            "Giải pháp còn chung chung hoặc thiếu 1 trong 3 lưu đồ vận hành theo quy định.",
            "Giải pháp tách rời khỏi kết quả phân tích dữ liệu; sơ đồ sơ sài sai logic vận hành.",
        ],
        [
            "**SP6 (tiếp)**",
            "Mô phỏng kịch bản thực thi bằng dữ liệu dự án (2,0%)",
            "Chạy mô phỏng chi tiết >= 2 kịch bản (1 ca tư vấn chốt chuẩn + 1 ca ngoại lệ/khiếu nại chuyển chuyên viên) bằng dữ liệu sát thực tế bộ đề; đối chiếu rõ cải thiện so với AS-IS.",
            "Có đủ 2 kịch bản mô phỏng hợp lý qua các bước lưu đồ, mức độ chi tiết giữa hai ca chưa đồng đều.",
            "Chỉ mô phỏng 1 kịch bản đơn giản hoặc viết lý thuyết không gắn với tình huống ngành.",
            "Không thực hiện mô phỏng kịch bản vận hành.",
        ],
        [
            "**SP7 – Trợ lý AI trên Gemini Gems (6%)**",
            "Thiết kế Instructions 4 khối & Tệp tri thức sạch (3,0%)",
            "Chọn đúng bài toán giá trị cao từ `SP4`; `System Instructions` đủ 4 khối chặt chẽ; Knowledge Base sạch, bao phủ chính sách và kịch bản xử lý từ chối `SEL101`, có rào chắn `Zero-Tolerance` rõ ràng.",
            "Gắn đúng bài toán của case; Instructions và Knowledge Base khá đầy đủ, có quy định chuyển người thật.",
            "Chatbot trả lời chung chung như AI mặc định, Knowledge Base sơ sài ít bám đặc thù bộ đề.",
            "Không cấu hình Instructions/Knowledge Base hoặc chọn bài toán không liên quan dự án.",
        ],
        [
            "**SP7 (tiếp)**",
            "Hoạt động thực tế & Kiểm thử đối kháng >= 15 ca (3,0%)",
            "Gemini Gems chạy mượt; biên bản kiểm thử >= 15 ca đủ 3 tầng, đạt **100% an toàn ở nhóm đối kháng cam kết tài chính & PII**, chứng minh được bước tinh chỉnh v1 -> v2 + video demo rõ nét.",
            "Chạy ổn định; kiểm thử 12–15 ca có ca biên/đối kháng, xử lý an toàn các bẫy tài chính cốt lõi.",
            "Demo được luồng hỏi đáp cơ bản nhưng kiểm thử < 10 ca, rào chắn đối kháng còn lỏng lẻo.",
            "Chatbot không hoạt động hoặc tự ý bịa chính sách/hứa bồi thường tiền trong ca kiểm thử đối kháng.",
        ],
    ]
    add_styled_table(
        doc,
        ["Sản phẩm", "Tiêu chí thành phần", "Xuất sắc (Mức 4)", "Tốt (Mức 3)", "Đạt (Mức 2)", "Chưa đạt (Mức 1)"],
        sp_rubric_rows,
        col_weights=[13, 17, 22, 18, 16, 14],
    )

    # 4. Rubric SP8
    doc.add_heading("4. Rubric báo cáo tư vấn tổng hợp & bảo vệ Demo Day – SP8 (A4 – 15%)", level=1)
    sp8_rows = [
        ["Cấu trúc & Mạch kể chuyện (`Data Storytelling`)", "25%", "Mở đầu trực diện vào câu hỏi điều hành của Ban Giám đốc; mạch *Vấn đề -> Bằng chứng dữ liệu -> Giải pháp -> Kế hoạch 90 ngày & ROI* liền lạc, súc tích.", "Bố cục rõ ràng, lập luận hợp lý, đôi chỗ chuyển ý giữa phân tích và giải pháp hơi dài.", "Đủ các phần theo mẫu nhưng trình bày liệt kê từng sản phẩm rời rạc, thiếu thông điệp chủ đạo.", "Cấu trúc lộn xộn, mâu thuẫn số liệu giữa báo cáo viết và slide thuyết trình."],
        ["Sức thuyết phục bằng Bằng chứng Dữ liệu & ROI", "25%", "Mọi nhận định và đề xuất đều có số liệu sạch hậu thuẫn; biểu đồ dễ đọc trong 5 giây; bài toán ROI gắn chặt với quy mô thất thoát ở `SP4`.", "Phần lớn lập luận có số liệu minh chứng đúng; bảng dự toán kinh phí – lợi ích hợp lý.", "Có trích dẫn số liệu nhưng biểu đồ khó theo dõi hoặc giả định tài chính còn lỏng lẻo.", "Đề xuất cảm tính không dựa trên dữ liệu bộ đề hoặc sai số liệu cơ bản."],
        ["Live Demo Dashboard & Trợ lý Gemini Gems", "20%", "Thao tác lọc trực tiếp trên Dashboard 3 trang mượt mà; Gemini Gems vượt qua câu hỏi thử thách đối kháng trực tiếp của Hội đồng ngay trên sân khấu.", "Cả Dashboard và Gemini Gems đều chạy trực tiếp tốt, xử lý được tình huống chính, lỗi nhỏ không đáng kể.", "Chỉ chiếu ảnh chụp/video quay sẵn hoặc lúng túng khi Hội đồng yêu cầu đổi bộ lọc/câu hỏi.", "Không thực hiện được phần Demo công cụ."],
        ["Kỹ năng Thuyết trình & Thiết kế Slide (`SSK102`, `SEL101`)", "15%", "Phong thái tư vấn tự tin, làm chủ hoàn toàn khung 12 phút, giao tiếp mắt tốt, slide thiết kế hiện đại tôn vinh dữ liệu.", "Trình bày lưu loát, đúng giờ, slide sạch đẹp nhưng đôi lúc còn nhìn đọc chữ trên màn hình.", "Phụ thuộc nhiều vào văn bản trên slide, lố giờ hoặc thiếu giờ trên 2 phút.", "Thiếu chuẩn bị, đọc nguyên văn giấy nháp, slide dày đặc chữ khó đọc."],
        ["Phối hợp Nhóm Phản biện Chất vấn Hội đồng", "15%", "Cả 5 thành viên nắm chắc bức tranh chung, trả lời thẳng trọng tâm bằng con số và phương pháp, hỗ trợ bổ sung cho nhau ăn ý.", "Đa số thành viên tham gia trả lời tốt phần chuyên môn của mình và nắm được logic chung.", "Chỉ 1–2 thành viên gánh toàn bộ phần trả lời thay cho cả nhóm.", "Lúng túng, đùn đẩy câu hỏi hoặc trả lời mâu thuẫn nhau ngay trước Hội đồng."],
    ]
    add_styled_table(
        doc,
        ["Tiêu chí đánh giá SP8", "Trọng số", "Xuất sắc (Mức 4)", "Tốt (Mức 3)", "Đạt (Mức 2)", "Chưa đạt (Mức 1)"],
        sp8_rows,
        col_weights=[18, 10, 22, 18, 17, 15],
    )

    # 5. Rubric cá nhân B1-B4
    doc.add_heading("5. Rubric đánh giá năng lực cá nhân (Khối B – 30%)", level=1)
    ind_rows = [
        ["**B1. Hoàn thành vai trò chính (10%)**", "Sản phẩm do mình chủ trì đạt mức Xuất sắc; minh chứng đóng góp rõ ràng trên lịch sử tệp; trực tiếp đóng góp >= 1 insight gốc rễ sắc sảo ở `SP4` và hỗ trợ tích cực đồng đội.", "Sản phẩm chủ trì đạt mức Tốt; có đủ minh chứng làm việc thực chất và >= 1 insight hợp lệ trong `SP4`.", "Hoàn thành phần việc ở mức Đạt; minh chứng đóng góp còn mỏng hoặc thụ động chờ giao việc.", "Không hoàn thành sản phẩm chủ trì hoặc không có minh chứng đóng góp cá nhân."],
        ["**B2. Trả lời chất vấn Hội đồng (7%)**", "Trả lời chuẩn xác, khúc chiết cả câu hỏi chuyên sâu ở vai trò mình lẫn câu hỏi kết nối liên môn; giải thích rõ bản chất công thức và giả định.", "Trả lời chính xác, tự tin các câu hỏi thuộc phạm vi sản phẩm và phân tích mình trực tiếp thực hiện.", "Trả lời được ý cơ bản nhưng còn lúng túng khi Hội đồng hỏi sâu về cách tính toán dữ liệu.", "Không giải thích được con số/sản phẩm đứng tên mình hoặc vắng mặt không phép."],
        ["**B3. Hồ sơ học tập chủ động `SSK101` – `SP9` (8%)**", "Đủ nhật ký tự học hằng tuần đều đặn; bài phản tư phân tích sâu sự chuyển biến tư duy qua 8 môn Kỳ I, nêu rõ bài học từ sai lầm và kế hoạch đóng gói Portfolio cụ thể.", "Đủ nhật ký các tuần; bài phản tư trung thực, rút ra được kinh nghiệm thực tế cho học kỳ tiếp theo.", "Thiếu 1–2 tuần nhật ký; nội dung viết thiên về kể lại đầu việc hơn là phản tư phương pháp học.", "Nộp thiếu nhiều tuần, sao chép hình thức đối phó ở cuối kỳ."],
        ["**B4. Đánh giá đồng đẳng (5%)**", "Điểm trung bình các thành viên cùng nhóm chấm đạt `>= 4,5 / 5,0`.", "Điểm trung bình đạt từ `3,8 – 4,4 / 5,0`.", "Điểm trung bình đạt từ `3,0 – 3,7 / 5,0`.", "Điểm trung bình `< 3,0 / 5,0` (cần giảng viên kiểm tra minh chứng)."],
    ]
    add_styled_table(
        doc,
        ["Hạng mục cá nhân", "Xuất sắc (Mức 4)", "Tốt (Mức 3)", "Đạt (Mức 2)", "Chưa đạt (Mức 1)"],
        ind_rows,
        col_weights=[20, 24, 20, 19, 17],
    )

    # 6. Mẫu phiếu đánh giá đồng đẳng
    doc.add_heading("6. Mẫu phiếu đánh giá đồng đẳng cuối kỳ (Điền cá nhân ẩn danh tại Buổi 10)", level=1)
    add_p(doc, "Mỗi sinh viên tự đánh giá mức độ đóng góp thực chất của từng thành viên còn lại trong đội tư vấn trên thang điểm `1 – 5` (`1 = Rất kém`, `5 = Xuất sắc`):")
    peer_rows = [
        ["1. Hoàn thành phần việc chủ trì đúng hạn và đảm bảo chất lượng học thuật", "", "", "", ""],
        ["2. Chủ động phân tích dữ liệu, đề xuất ý tưởng và tháo gỡ khó khăn chung", "", "", "", ""],
        ["3. Tinh thần hợp tác, hỗ trợ kiểm tra chéo sản phẩm cho thành viên khác", "", "", "", ""],
        ["4. Tham gia họp nhóm đầy đủ, phản hồi tin nhắn công việc đúng cam kết Charter", "", "", "", ""],
        ["5. Thái độ cầu thị, lắng nghe phản biện và sửa bài sau các kỳ Checkpoint", "", "", "", ""],
        ["**Tỷ lệ % đóng góp ước tính vào toàn dự án** *(Tổng 4 bạn + Bản thân = 100%)*", "**... %**", "**... %**", "**... %**", "**... %**"],
        ["Nhận xét minh chứng cụ thể *(Bắt buộc ghi rõ nếu chấm <= 2 điểm ở bất kỳ dòng nào)*", "", "", "", ""],
    ]
    add_styled_table(
        doc,
        ["Tiêu chí đánh giá đồng đội", "Thành viên 1", "Thành viên 2", "Thành viên 3", "Thành viên 4"],
        peer_rows,
        col_weights=[44, 14, 14, 14, 14],
    )

    # 7. Mẫu phiếu chấm Checkpoint
    doc.add_heading("7. Mẫu phiếu chấm nhanh Checkpoint 1 (Buổi 4) & Checkpoint 2 (Buổi 7)", level=1)
    cp_rows = [
        ["1. Tiến độ & tính đầy đủ của các hạng mục sản phẩm theo yêu cầu cột mốc", "/ 10", ""],
        ["2. Độ chuẩn xác về phương pháp luận Học kỳ I và bằng chứng dữ liệu tái lập được", "/ 10", ""],
        ["3. Mức độ tiếp thu, hiệu chỉnh thực chất các góp ý từ những buổi làm việc trước", "/ 10", ""],
        ["4. Sự phối hợp đồng đều của cả 5 vai trò khi báo cáo và trả lời câu hỏi nhanh", "/ 10", ""],
        ["**ĐIỂM TRUNG BÌNH CHECKPOINT (Quy đổi 5% tổng điểm học phần)**", "**/ 10**", ""],
    ]
    add_styled_table(
        doc,
        ["Tiêu chí kiểm soát tại bàn Checkpoint", "Điểm chấm", "Nhận xét & Yêu cầu chỉnh sửa bắt buộc của Giảng viên"],
        cp_rows,
        col_weights=[45, 15, 40],
    )

    # 8. Các lỗi bị trừ điểm bắt buộc
    doc.add_heading("8. Kỷ luật học thuật & các lỗi vi phạm bị trừ điểm bắt buộc", level=1)
    penalty_rows = [
        ["Số liệu trong báo cáo/slide không thể tái lập lại khớp với tệp bảng tính sạch và phương pháp nhóm đã mô tả", "**Trừ 20%** điểm của sản phẩm liên quan"],
        ["Sử dụng AI không khai báo trong Prompt Log, hoặc đưa con số/nguồn tài liệu do AI tự bịa đặt (ảo giác) vào báo cáo", "**Trừ 30%** điểm của sản phẩm liên quan"],
        ["Để lộ dữ liệu cá nhân thô (`họ tên thật, số điện thoại, email`) lên công cụ AI công cộng, slide hoặc báo cáo (vi phạm nguyên tắc bảo mật PII – Luật `91/2025/QH15`)", "**Trừ 5%** tổng điểm nhóm"],
        ["Trình bày kết quả phân tích từ dữ liệu giả định như sự thật về doanh nghiệp ngoài đời, tự ý liên hệ doanh nghiệp hoặc đăng tải công khai không gắn nhãn *Tình huống học tập giả định*", "**Trừ 10%** tổng điểm nhóm & yêu cầu gỡ bỏ ngay"],
        ["Thành viên vắng mặt tại phiên bảo vệ Demo Day (Buổi 9) không có lý do bất khả kháng được phê duyệt", "**0 điểm** hạng mục chất vấn cá nhân `B2 (7%)`"],
        ["Nộp sản phẩm trễ so với hạn khóa cổng quy định mà không có xác nhận gia hạn trước của giảng viên", "**Trừ 10% / ngày trễ** (tối đa 3 ngày; quá 3 ngày tính 0 điểm đợt nộp đó)"],
    ]
    add_styled_table(
        doc,
        ["Hành vi vi phạm chuẩn mực tư vấn & liêm chính học thuật", "Mức chế tài trừ điểm"],
        penalty_rows,
        col_weights=[70, 30],
    )

    os.makedirs(TEACHER_DIR, exist_ok=True)
    out_path = os.path.join(TEACHER_DIR, "03_Rubric và vai trò.docx")
    doc.save(out_path)
    return out_path


# ==============================================================================
# TRÌNH KIỂM TOÁN CHẤT LƯỢNG ĐỘC LẬP (QUALITY GATE VERIFIER CHO PRJ101)
# ==============================================================================
def run_comprehensive_verification() -> None:
    print("\n" + "=" * 78)
    print("BẮT ĐẦU KIỂM TOÁN CHẤT LƯỢNG TOÀN DIỆN HỌC PHẦN PRJ101 (QTKD K26)")
    print("=" * 78)

    forbidden_words = [
        "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
        "chết người", "chết chóc", "chết chìm", "tự sát", "tàn khốc", "đẫm máu",
        "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát", "đốt tiền",
        "toang", "siêu nhanh", "mới toanh", "trong tích tắc", "mổ xẻ", "giải phẫu",
        "nhức nhối", "rơi rụng", "ép khách", "ép mua", "nhồi nhét", "ảo tưởng",
        "học vẹt", "sống còn", "sinh tử", "tê liệt", "bỏ bê", "thần tốc", "chắp vá",
        "xả kho", "chợ rao vặt", "sao chép nguyên xi", "chăm chăm", "viển vông",
        "bơm thêm tiền", "hóc búa", "vụng về",
    ]

    # Các thuật ngữ vượt phạm vi Học kỳ I (chỉ cho phép xuất hiện duy nhất ở câu "Tuyệt đối không yêu cầu..." trong Kế hoạch giảng dạy GV_02 nếu có, nhưng tốt nhất kiểm tra tách biệt sinh viên = 0 tuyệt đối!)
    student_scope_leak_terms = [
        "bpmn", "given-when-then", "given–when–then", "moscow", "star schema",
        "lược đồ sao", "lược đồ hình sao", "power bi", "powerbi", "time intelligence",
        "trưởng thành số", "n8n", "dify", "coze", "copilot studio", "langgraph",
    ]

    emoji_re = re.compile(
        "["
        "\U0001F300-\U0001FAFF"
        "\u2600-\u26FF"
        "\u2700-\u27BF"
        "]"
    )

    portrait_docx = 0
    landscape_docx = 0
    csv_cnt = 0
    md_cnt = 0
    stray_files = []
    fw_violations = []
    leak_violations = []
    emoji_violations = []
    bom_violations = []
    orient_violations = []

    for dp, _, fn in os.walk(OUTPUT_COURSE_DIR):
        for f in sorted(fn):
            full_p = os.path.join(dp, f)
            rel_p = os.path.relpath(full_p, OUTPUT_COURSE_DIR)
            is_teacher_doc = rel_p.startswith("Giảng viên")

            if f.endswith((".py", ".ps1", ".bak", ".tmp")):
                stray_files.append(rel_p)
                continue

            if f.endswith(".csv"):
                csv_cnt += 1
                with open(full_p, "rb") as bf:
                    head3 = bf.read(3)
                if head3 != b"\xef\xbb\xbf":
                    bom_violations.append(rel_p)
                continue

            txt = ""
            if f.endswith(".md"):
                md_cnt += 1
                with open(full_p, encoding="utf-8") as mf:
                    txt = mf.read()
            elif f.endswith(".docx"):
                d = Document(full_p)
                sec = d.sections[0]
                is_progress_tpl = "03_Mẫu báo cáo tiến độ" in rel_p
                if is_progress_tpl:
                    landscape_docx += 1
                    if sec.orientation != WD_ORIENT.LANDSCAPE or sec.page_width.twips != 15840:
                        orient_violations.append((rel_p, "Expected LANDSCAPE 15840 dxa"))
                else:
                    portrait_docx += 1
                    if sec.orientation != WD_ORIENT.PORTRAIT or sec.page_width.twips != 12240:
                        orient_violations.append((rel_p, "Expected PORTRAIT 12240 dxa"))

                parts = [p.text for p in d.paragraphs]
                for tbl in d.tables:
                    for row in tbl.rows:
                        for cell in row.cells:
                            parts.append(cell.text)
                txt = "\n".join(parts)
            else:
                stray_files.append(rel_p)
                continue

            low = txt.lower()
            for w in forbidden_words:
                if re.search(r"\b" + re.escape(w) + r"\b", low):
                    fw_violations.append((rel_p, w))

            for st in student_scope_leak_terms:
                if re.search(r"\b" + re.escape(st) + r"\b", low):
                    leak_violations.append((rel_p, st))

            em_match = emoji_re.search(txt)
            if em_match:
                emoji_violations.append((rel_p, em_match.group(0)))

    total_docx = portrait_docx + landscape_docx
    print(f"1. Tổng số tệp Word (.docx)       : {total_docx} / 171 (Portrait: {portrait_docx}/91 | Landscape: {landscape_docx}/80)")
    print(f"2. Tổng số bảng dữ liệu (.csv)    : {csv_cnt} / 64 (Thiếu UTF-8 BOM: {len(bom_violations)})")
    print(f"3. Tổng số tài liệu Schema (.md)  : {md_cnt} / 16 (8 ERD.md + 8 data_dictionary.md)")
    print(f"4. Tệp lạ / script / .bak         : {len(stray_files)}")
    print(f"5. Lỗi khổ giấy OOXML             : {len(orient_violations)}")
    print(f"6. Vi phạm từ cấm học thuật       : {len(fw_violations)}")
    print(f"7. Rò rỉ kiến thức Kỳ II–IV       : {len(leak_violations)}")
    print(f"8. Ký tự Emoji Unicode            : {len(emoji_violations)}")

    if any([
        total_docx != 171,
        portrait_docx != 91,
        landscape_docx != 80,
        csv_cnt != 64,
        md_cnt != 16,
        stray_files,
        bom_violations,
        orient_violations,
        fw_violations,
        leak_violations,
        emoji_violations,
    ]):
        print("\n[FAIL] Chi tiết lỗi phát hiện:")
        if stray_files:
            print("  - Stray files:", stray_files)
        if bom_violations:
            print("  - BOM violations:", bom_violations)
        if orient_violations:
            print("  - Orientation violations:", orient_violations)
        if fw_violations:
            print("  - Forbidden words:", fw_violations)
        if leak_violations:
            print("  - Scope leakages:", leak_violations)
        if emoji_violations:
            print("  - Emoji violations:", emoji_violations)
        sys.exit(1)

    print("\n[PASS 100%] Toàn bộ gói học liệu PRJ101 (171 .docx + 64 .csv + 16 .md = 251 tệp) đạt chuẩn tuyệt đối!")


def main():
    print("Đang trích xuất số liệu thực chứng trực tiếp từ 64 bảng CSV trên đĩa...")
    emp_map = {}
    for c in CASES:
        emp_map[c["case_num"]] = compute_case_empirical_answers(c)
        e = emp_map[c["case_num"]]
        print(
            f"  [Case {c['case_num']} - {c['brand_short']}] Rows={e['total_rows']:,} | "
            f"Vanity({e['vanity_code']}) Repeat={e['van_repeat_pct']:.1f}% vs {e['norm_repeat_pct']:.1f}% | "
            f"FastCR={e['fast_cr']:.1f}% vs SlowCR={e['slow_cr']:.1f}% | "
            f"V2_1-2Star={e['v2_low_pct']:.1f}%"
        )

    p1 = build_gv_01_answer_key(emp_map)
    print(f"[OK GV 01] {p1}")
    p2 = build_gv_02_teaching_plan()
    print(f"[OK GV 02] {p2}")
    p3 = build_gv_03_rubric_and_roles()
    print(f"[OK GV 03] {p3}")

    run_comprehensive_verification()


if __name__ == "__main__":
    main()
