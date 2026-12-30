# -*- coding: utf-8 -*-
"""
audit_s06_s15_after_fix.py
================================================================================
Kiểm toán độc lập toàn diện 10 BTTH + 150 BTVN + Datasets từ Session 06 -> Session 15
sau khi nâng cấp dữ liệu và điều chỉnh bài tập.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import json
import glob
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
)
MANIFEST_PATH = os.path.join(ROOT, "scripts/by_course/da301/drive_manifest.json")

STALE_PATTERNS = [
    r"`thtruemilk_regional_sales\.csv` \(60 bản ghi\)",
    r"trên 60 bản ghi TH True Milk",
    r"`ghtk_multi_source_schema_sample\.csv` \(45 bản ghi\)",
    r"toàn bộ 45 vận đơn",
    r"`longchau_prescriptions_sales\.csv` \(60 đơn thuốc\)",
    r"cho 60 đơn thuốc Long Châu",
    r"cho 60 vận đơn trong `jtexpress_waybills_day1\.csv`",
    r"\(55 bản ghi\)",
    r"`Origin_Hub_ID`",
    r"`Destination_Hub_ID`",
    r"`Waybill_Code`",
    r"`Weight_kg`",
    r"`wincommerce_seasonal_sales_series\.csv` \(48 tuần\)",
    r"trên 60 dòng giao dịch",
    r"`pnj_executive_kpi_snapshot\.csv` \(45 bản ghi\)",
    r"trên 60 giao dịch trong `doji_store_transactions\.csv`",
    r"`vtp_enterprise_analytics_mvp_data\.csv` \(60 vận đơn\)",
    r"`masan_capstone_stress_test_sales\.csv` \(65 bản ghi",
    r"Clean \+ Quarantine = 65",
]


def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    issues = []
    btth_checked = 0
    btvn_checked = 0

    for n in range(6, 16):
        s_dirs = [d for d in os.listdir(COURSE_DIR) if d.startswith(f"Session {n:02d}")]
        assert len(s_dirs) == 1
        s_name = s_dirs[0]
        s_dir = os.path.join(COURSE_DIR, s_name)
        ds_dir = os.path.join(s_dir, "Datasets")
        btth_dir = os.path.join(s_dir, "BTTH")
        btvn_dir = os.path.join(s_dir, "BTVN")
        s_info = manifest["sessions"][s_name]

        # Load all CSV schemas & shapes
        csv_shapes = {}
        csv_cols = {}
        all_cols_union = set()
        for cf in glob.glob(os.path.join(ds_dir, "*.csv")):
            fn = os.path.basename(cf)
            df = pd.read_csv(cf)
            csv_shapes[fn] = (len(df), len(df.columns))
            csv_cols[fn] = set(df.columns)
            all_cols_union.update(df.columns)
            if fn not in s_info.get("csvs", {}):
                issues.append(f"[{s_name}] CSV missing in drive_manifest.json: {fn}")

        # 1. Audit BTTH
        lab_path = os.path.join(btth_dir, f"DA301_S{n:02d}_Practical_Lab.md")
        wk_path = os.path.join(btth_dir, f"DA301_S{n:02d}_Phieu_Trinh_Bay_Bai_Lam.md")
        for p in (lab_path, wk_path):
            if not os.path.exists(p):
                issues.append(f"[{s_name}] Missing BTTH file: {p}")
                continue
            txt = open(p, encoding="utf-8").read()
            if any(ch in txt for ch in ("\x07", "\x08", "\x0c")):
                issues.append(f"[{os.path.basename(p)}] Contains control character escape corruption")
            for pat in STALE_PATTERNS:
                if re.search(pat, txt):
                    issues.append(f"[{os.path.basename(p)}] Contains stale pattern: {pat}")

        lab_txt = open(lab_path, encoding="utf-8").read()
        btth_checked += 1
        for req_tok in [
            "https://drive.google.com/drive/folders/",
            "https://docs.google.com/spreadsheets/d/",
            "#### Bảng 4.1:",
            "#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):",
            f"DA301_S{n:02d}_Phieu_Trinh_Bay_Bai_Lam.md",
        ]:
            if req_tok not in lab_txt:
                issues.append(f"[DA301_S{n:02d}_Practical_Lab.md] Missing required token: {req_tok}")

        # Check row/col claims inside BTTH Section 4
        m_s4 = re.search(r"## 4\..*?(?=\n---\n\n## 5\.)", lab_txt, flags=re.S)
        s4_txt = m_s4.group(0) if m_s4 else ""
        for fn, r_str, c_str in re.findall(r"\*\*`([a-zA-Z0-9_]+\.csv)`\*\*\s+\*\(([\d,]+)\s+dòng,\s+(\d+)\s+cột\)\*", s4_txt):
            if fn not in csv_shapes:
                issues.append(f"[DA301_S{n:02d}_Practical_Lab.md] Unknown CSV in Sec 4: {fn}")
            else:
                exp_r, exp_c = csv_shapes[fn]
                if int(r_str.replace(",", "")) != exp_r or int(c_str) != exp_c:
                    issues.append(
                        f"[DA301_S{n:02d}_Practical_Lab.md] Shape mismatch for {fn}: got ({r_str},{c_str}), expected ({exp_r},{exp_c})"
                    )

        # 2. Audit 15 BTVNs
        btvn_files = sorted(glob.glob(os.path.join(btvn_dir, "*.md")))
        if len(btvn_files) != 15:
            issues.append(f"[{s_name}] Expected 15 BTVNs, found {len(btvn_files)}")

        for bf in btvn_files:
            btvn_checked += 1
            bname = os.path.basename(bf)
            btxt = open(bf, encoding="utf-8").read()

            if any(ch in btxt for ch in ("\x07", "\x08", "\x0c")):
                issues.append(f"[{bname}] Contains control character escape corruption")

            for pat in STALE_PATTERNS:
                if re.search(pat, btxt):
                    issues.append(f"[{bname}] Contains stale pattern: {pat}")

            for req_tok in [
                "https://drive.google.com/drive/folders/",
                "https://docs.google.com/spreadsheets/d/",
                "#### Bảng 3.1:",
                "#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):",
            ]:
                if req_tok not in btxt:
                    issues.append(f"[{bname}] Missing required token in Sec 3: {req_tok}")

            # Verify shape claims in Section 3
            m_s3 = re.search(r"## 3\. Dữ liệu đầu vào\n.*?(?=\n## 4\.)", btxt, flags=re.S)
            s3_txt = m_s3.group(0) if m_s3 else ""
            for fn, r_str, c_str in re.findall(r"\*\*`([a-zA-Z0-9_]+\.csv)`\*\*\s+\*\(([\d,]+)\s+dòng,\s+(\d+)\s+cột\)\*", s3_txt):
                if fn not in csv_shapes:
                    issues.append(f"[{bname}] Unknown CSV in Sec 3: {fn}")
                else:
                    exp_r, exp_c = csv_shapes[fn]
                    if int(r_str.replace(",", "")) != exp_r or int(c_str) != exp_c:
                        issues.append(
                            f"[{bname}] Shape mismatch for {fn}: got ({r_str},{c_str}), expected ({exp_r},{exp_c})"
                        )

            # Verify column schema in Nhiệm vụ 1 (for BT2 & BT3)
            m_cols = re.search(
                r"đối chiếu đầy đủ (?:các trường dữ liệu|lược đồ cột) \(`([^`]+)`\)",
                btxt,
            )
            if m_cols:
                groups = [g.strip() for g in m_cols.group(1).split("|")]
                for grp in groups:
                    for col_tok in [c.strip() for c in grp.split(",") if c.strip()]:
                        if col_tok not in all_cols_union:
                            issues.append(f"[{bname}] Column '{col_tok}' in Task 1 not found in any {s_name} CSV!")

            # Verify Rubric (Section 7) has 0 Markdown tables
            m_rub = re.search(r"## 7\..*", btxt, flags=re.S)
            if m_rub and re.search(r"^\s*\|.*\|\s*$", m_rub.group(0), flags=re.M):
                issues.append(f"[{bname}] Forbidden Markdown table found in Section 7 Rubric!")

    print(f"=== KẾT QUẢ KIỂM TOÁN S06-S15 ===")
    print(f"- BTTH đã kiểm tra: {btth_checked}/10")
    print(f"- BTVN đã kiểm tra: {btvn_checked}/150")
    print(f"- Tổng lỗi phát hiện: {len(issues)}")
    for it in issues[:30]:
        print("  [ISSUE]", it)
    if issues:
        sys.exit(1)
    print("=> ĐẠT CHUẨN TUYỆT ĐỐI 100% (0 LỖI)!")


if __name__ == "__main__":
    main()
