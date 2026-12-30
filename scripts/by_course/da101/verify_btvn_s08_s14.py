from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import pathlib
import re

ROOT = pathlib.Path(str(REPO_ROOT))
COURSE_DIR = ROOT / "Học liệu đầu ra" / "QTKD K26" / "DA101 - Data Analyst Foundation"
SCRIPTS_DIR = ROOT / "scripts" / "by_course" / "da101"
CT_DATA = json.loads((SCRIPTS_DIR / "da101_control_totals.json").read_text(encoding="utf-8"))

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát", "tàn khốc", "đẫm máu",
    "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát", "đốt tiền",
    "toang", "siêu nhanh", "mới toanh", "trong tích tắc", "mổ xẻ", "giải phẫu",
    "nhức nhối", "rơi rụng", "ép khách", "ép mua", "nhồi nhét", "ảo tưởng",
    "học vẹt", "sống còn", "sinh tử", "tê liệt", "bỏ bê", "thần tốc", "chắp vá",
    "xả kho", "chợ rao vặt", "sao chép nguyên xi", "chăm chăm", "viển vông",
    "bơm thêm tiền", "hóc búa", "vụng về",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u27BF"
    "]",
    flags=re.UNICODE,
)

CSV_MAP = {
    (8, 1): ("longchau_midterm_raw_sales.csv", "longchau_pharmacy_directory.csv"),
    (8, 2): ("guardian_beauty_midterm_raw.csv", None),
    (8, 3): ("concung_mothercare_midterm_raw.csv", None),
    (9, 1): ("vinamilk_regional_sales_2025.csv", "vinamilk_distributor_targets_2025.csv"),
    (9, 2): ("th_truemilk_channel_quarterly.csv", None),
    (9, 3): ("masan_fmcg_regional_distribution.csv", None),
    (10, 1): ("sunhouse_shopee_campaign_2025.csv", "sunhouse_campaign_roas_targets.csv"),
    (10, 2): ("locknlock_multichannel_quarters.csv", None),
    (10, 3): ("kangaroo_seasonal_appliance_sales.csv", None),
    (11, 1): ("sunhouse_shopee_full_year_2025.csv", "sunhouse_sku_rating_reviews.csv"),
    (11, 2): ("philips_home_omnichannel_monthly.csv", None),
    (11, 3): ("tefal_dealer_scorecard_2025.csv", None),
    (12, 1): ("tch_loyalty_retention_2025.csv", "tch_store_cluster_benchmarks.csv"),
    (12, 2): ("phuclong_tea_launch_hourly.csv", None),
    (12, 3): ("katinat_delivery_app_retention.csv", None),
    (13, 1): ("cellphones_omnichannel_raw_2025.csv", "cellphones_warranty_margin_policy.csv"),
    (13, 2): ("hoanghamobile_tradein_program.csv", None),
    (13, 3): ("didongviet_store_location_roi.csv", None),
    (14, 1): ("pnj_final_capstone_raw_2025.csv", "pnj_collection_store_master.csv"),
    (14, 2): ("doji_gold_gift_portfolio_2025.csv", None),
    (14, 3): ("baotinminhchau_generational_sales.csv", None),
}


def get_ct(sess_num, fname):
    for it in CT_DATA["sessions"][f"Session_{sess_num:02d}"]:
        if it["filename"] == fname:
            return it
    raise KeyError(fname)


errors = []
total_checked = 0
rubric_uniqueness = {}

for sess_num in range(8, 15):
    sess_dirs = [p for p in COURSE_DIR.iterdir() if p.is_dir() and p.name.startswith(f"Session {sess_num:02d}")]
    if not sess_dirs:
        errors.append(f"Missing session dir {sess_num}")
        continue
    btvn_dir = sess_dirs[0] / "BTVN"
    # check no stray files
    for p in btvn_dir.iterdir():
        if p.suffix != ".md":
            errors.append(f"Non-md file in BTVN: {p}")

    for level in range(1, 6):
        for bt_num in range(1, 4):
            fname = f"DA101_S{sess_num:02d}_BTVN_M{level}_BT{bt_num}.md"
            fpath = btvn_dir / fname
            if not fpath.exists():
                errors.append(f"Missing file: {fname}")
                continue
            total_checked += 1
            txt = fpath.read_text(encoding="utf-8")
            low = txt.lower()

            # 1. Check 7 sections
            secs = re.findall(r"^## (\d+)\.", txt, re.M)
            if secs != ["1", "2", "3", "4", "5", "6", "7"]:
                errors.append(f"{fname}: invalid sections {secs}")

            # 2. Check clean ending
            if not txt.strip().endswith("."):
                errors.append(f"{fname}: does not end with period")

            # 3. Check duplicate titles
            h1 = txt.splitlines()[0]
            if re.search(r"thực hành\s+thực hành|và\s+thực hành", h1, re.I):
                errors.append(f"{fname}: duplicate wording in H1: {h1}")

            # 4. Check out-of-PM terms
            for term in ["Calculated Field", "SPARKLINE", "KPI Scorecard", "Executive Dashboard", "PERCENTILE"]:
                if re.search(term, txt, re.I):
                    errors.append(f"{fname}: contains out-of-PM term '{term}'")
            if sess_num == 8:
                for term in ["Pivot Table", "PivotTable", "Dashboard"]:
                    if re.search(term, txt, re.I):
                        errors.append(f"{fname}: S08 contains '{term}'")

            # 5. Check Rubric section (no table, 5 tiers x 4 criteria)
            m_rub = re.search(r"## 7\. Tiêu chí đánh giá sản phẩm \(Rubric\)(.*)$", txt, re.S)
            if not m_rub:
                errors.append(f"{fname}: missing Rubric")
            else:
                rub = m_rub.group(1)
                if "|---" in rub or "| :---" in rub:
                    errors.append(f"{fname}: Markdown table in Rubric!")
                for tier in ["Xuất sắc", "Giỏi", "Khá", "Trung bình", "Yếu/Kém"]:
                    if rub.count(f"*{tier}") < 4:
                        errors.append(f"{fname}: Rubric tier '{tier}' count < 4 ({rub.count(f'*{tier}')})")
                rubric_uniqueness.setdefault((sess_num, bt_num), set()).add(rub)

            # 6. Forbidden words & emojis
            for fw in FORBIDDEN_WORDS:
                if fw in low:
                    errors.append(f"{fname}: forbidden word '{fw}'")
            if EMOJI_RE.search(txt):
                errors.append(f"{fname}: contains Unicode emoji")

            # 7. Drive links
            if "drive.google.com" not in txt or "docs.google.com/spreadsheets" not in txt:
                errors.append(f"{fname}: missing Google Drive / Sheets links")

            # 8. Control totals match
            csv_name, master_name = CSV_MAP[(sess_num, bt_num)]
            ct = get_ct(sess_num, csv_name)
            if f"{ct['raw_rows']:,}" not in txt:
                errors.append(f"{fname}: missing raw_rows {ct['raw_rows']:,}")
            if f"{ct['valid_completed_orders']:,}" not in txt:
                errors.append(f"{fname}: missing valid_completed_orders {ct['valid_completed_orders']:,}")
            is_mil = ct.get("extra_metrics", {}).get("unit") == "Million_VND"
            rev_str = f"{float(ct['valid_net_revenue_vnd']):,.2f}" if is_mil else f"{int(ct['valid_net_revenue_vnd']):,}"
            if rev_str not in txt:
                errors.append(f"{fname}: missing valid_net_revenue {rev_str}")
            if master_name:
                mct = get_ct(sess_num, master_name)
                if master_name not in txt or f"{mct['raw_rows']:,} dòng" not in txt:
                    errors.append(f"{fname}: missing master {master_name} ({mct['raw_rows']} rows)")
                if level == 1:
                    if master_name in m_rub.group(1):
                        errors.append(f"{fname}: M1_BT1 Rubric should NOT require master {master_name}")
                    m_sec5 = re.search(r"## 5\. Nhiệm vụ thực hành(.*?)## 6\.", txt, re.S)
                    if m_sec5 and master_name in m_sec5.group(1):
                        errors.append(f"{fname}: M1_BT1 Nhiệm vụ should NOT require master {master_name}")
                else:
                    if master_name not in m_rub.group(1):
                        errors.append(f"{fname}: master {master_name} not mentioned in Rubric")

            # 9. Check S10 BT1 & S11 BT1 do not falsely ask for "Khu vực" column
            if sess_num in (10, 11) and bt_num == 1:
                if "Khu vực" in txt:
                    errors.append(f"{fname}: Sunhouse dataset has no Khu vực column!")

            # 10. Check S12 BT1 does not falsely ask for "Kênh bán hàng"
            if sess_num == 12 and bt_num == 1:
                if "Kênh bán hàng" in txt:
                    errors.append(f"{fname}: TCH dataset has no Kênh bán hàng column!")

# Check rubric differentiation across M1..M5
for (s, b), rub_set in rubric_uniqueness.items():
    if len(rub_set) != 5:
        errors.append(f"S{s:02d} BT{b}: Rubric not uniquely differentiated across 5 levels (unique={len(rub_set)})")

print(f"Total BTVN files checked: {total_checked}")
print(f"Total errors found: {len(errors)}")
for e in errors[:50]:
    print("  ERR:", e)
