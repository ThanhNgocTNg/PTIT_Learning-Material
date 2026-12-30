# -*- coding: utf-8 -*-
"""
Prepare backups for all BTVN files (S01-S15), generate missing masan_synergy_metrics.csv in S15,
and inspect exact LMS session homework counts + Google Drive folder tree for S01-S15.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import glob
import json
import shutil
import random
import subprocess
import pandas as pd

random.seed(42)

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")
BAK_DIR = str(REPO_ROOT / "backups/output_bak/learning_material/output/pms/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")
OUTLINE_FILE = r"C:\Users\Admin\.gemini\antigravity\brain\e5246745-1103-4063-88ec-6e7da118a21c\.system_generated\steps\6268\output.txt"
DRIVE_ROOT_ID = "1PERn2pDLKlYY46qstOKGDLcRgVAHPEe_"

def backup_all_btvn():
    sessions = sorted([d for d in os.listdir(BASE_DIR) if os.path.isdir(os.path.join(BASE_DIR, d)) and d.startswith("Session")])
    copied = 0
    for s in sessions:
        src_btvn = os.path.join(BASE_DIR, s, "BTVN")
        dst_btvn = os.path.join(BAK_DIR, s, "BTVN")
        if os.path.exists(src_btvn):
            os.makedirs(dst_btvn, exist_ok=True)
            for fname in os.listdir(src_btvn):
                sf = os.path.join(src_btvn, fname)
                df = os.path.join(dst_btvn, fname)
                if os.path.isfile(sf) and not os.path.exists(df):
                    shutil.copy2(sf, df)
                    copied += 1
    print(f"[BACKUP] Backed up {copied} new BTVN files across {len(sessions)} sessions.")

def create_s15_synergy():
    s15_ds = os.path.join(BASE_DIR, "Session 15 - Thực hành tổng hợp", "Datasets")
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Mien Tay", "Tay Nguyen"]
    pairs = [
        ("WinMart_Plus", "Masan_Consumer_Chinsu", "Cross_Sell_Combo"),
        ("WinMart_Plus", "Masan_MEATLife_MEATDeli", "Fresh_Traffic_Driver"),
        ("WinMart_Supermarket", "PhucLong_Kiosk", "Shop_In_Shop_Synergy"),
        ("WinMart_Supermarket", "Masan_Consumer_Omachi", "Endcap_Promo_Bundle"),
        ("WIN_Membership_App", "Techcombank_Cashless", "Payment_Loyalty_Synergy"),
        ("WinMart_Plus", "Vinacafe_WakeUp247", "Morning_Combo_Synergy"),
        ("WinMart_Supermarket", "Masan_MEATLife_Pork", "Cold_Chain_Shared_Logistics"),
        ("WIN_Membership_App", "PhucLong_Tea_Voucher", "Digital_Coupon_Conversion"),
    ]
    rows = []
    idx = 1
    for reg in regions:
        for retail_bu, partner_bu, syn_type in pairs:
            standalone_rev = round(random.uniform(420.0, 1650.0), 2)
            uplift_pct = round(random.uniform(8.5, 24.5), 2)
            synergy_rev = round(standalone_rev * (1.0 + uplift_pct / 100.0), 2)
            shared_cost_saving = round(standalone_rev * random.uniform(0.025, 0.065), 2)
            conv_rate = round(random.uniform(14.0, 38.5), 2)
            rows.append({
                "synergy_id": f"SYN_{idx:03d}",
                "region": reg,
                "retail_channel": retail_bu,
                "ecosystem_partner": partner_bu,
                "synergy_mechanism": syn_type,
                "standalone_baseline_mil": standalone_rev,
                "synergy_actual_revenue_mil": synergy_rev,
                "revenue_uplift_pct": uplift_pct,
                "shared_cost_saving_mil": shared_cost_saving,
                "member_conversion_rate_pct": conv_rate
            })
            idx += 1
    df = pd.DataFrame(rows)
    out_csv = os.path.join(s15_ds, "masan_synergy_metrics.csv")
    df.to_csv(out_csv, index=False, encoding="utf-8")
    print(f"[S15] Created masan_synergy_metrics.csv with {len(df)} rows.")

    dd_path = os.path.join(s15_ds, "DATA_DICTIONARY.md")
    with open(dd_path, "r", encoding="utf-8") as f:
        dd = f.read()
    if "masan_synergy_metrics.csv" not in dd:
        dd = dd.replace(
            "| **`masan_consumer_ecosystem.csv`** | 350 dòng | CSV (UTF-8) |",
            "| **`masan_consumer_ecosystem.csv`** | 350 dòng | CSV (UTF-8) |\n| **`masan_synergy_metrics.csv`** | 40 dòng | CSV (UTF-8) | Dữ liệu định lượng hiệu ứng hiệp lực (Synergy Uplift & Cost Saving) giữa bán lẻ WinCommerce, Masan Consumer, MEATDeli và Phúc Long trên 5 vùng miền. |"
        )
        dd += (
            f"\n- **Tệp `masan_synergy_metrics.csv` (40 dòng):**\n"
            f"  - Tổng doanh thu cơ sở độc lập (`SUM(standalone_baseline_mil)`): **{df['standalone_baseline_mil'].sum():,.2f} triệu VNĐ**\n"
            f"  - Tổng doanh thu hiệp lực thực tế (`SUM(synergy_actual_revenue_mil)`): **{df['synergy_actual_revenue_mil'].sum():,.2f} triệu VNĐ**\n"
            f"  - Tổng chi phí vận hành tiết kiệm nhờ dùng chung hạ tầng (`SUM(shared_cost_saving_mil)`): **{df['shared_cost_saving_mil'].sum():,.2f} triệu VNĐ**\n"
        )
        with open(dd_path, "w", encoding="utf-8") as f:
            f.write(dd)
        print("[S15] Updated DATA_DICTIONARY.md with masan_synergy_metrics.csv.")

def check_lms_and_drive():
    outline = json.load(open(OUTLINE_FILE, encoding="utf-8"))
    print("\n=== LMS SESSION HOMEWORK COUNTS ===")
    for s in outline["sessions"]:
        print(f"  {s['name']} | id={s['id']} | type={s.get('type')} | hw={len(s.get('homeworks', []))}")

    print("\n=== CHECKING upload_all_da301_to_lms.py FOR EXAM SESSIONS ===")
    with open(str(REPO_ROOT / "scripts/by_course/da301/upload_all_da301_to_lms.py"), "r", encoding="utf-8") as f:
        u_txt = f.read()
    for line in u_txt.splitlines():
        if "Session 08" in line or "Session 15" in line or "TYPE_THI" in line or "homework" in line.lower():
            print("  ", line[:110])

if __name__ == "__main__":
    backup_all_btvn()
    create_s15_synergy()
    check_lms_and_drive()
