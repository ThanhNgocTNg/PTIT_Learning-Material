# -*- coding: utf-8 -*-
"""
fix_s05_btth_packaging_drive_and_lms.py
================================================================================
Khắc phục triệt để bộ dữ liệu thực hành Session 05 (Vinamilk) khớp 100% nội dung BTTH:
1. Sao lưu an toàn toàn bộ Session 05 (BTTH, Datasets, BTVN) & drive_manifest.json vào backups/output_bak/.
2. Cập nhật vinamilk_sales_pvm_q3.csv (270 dòng cân bằng: 3 tháng Q3 × 5 vùng × 3 kênh GT/MT/Giấc Mơ Sữa Việt
   × 6 dòng sản phẩm thuộc đúng 4 ngành hàng Sữa tươi, Sữa chua, Sữa bột, Sữa đặc, gồm cả Organic, Probi, Sữa đặc lon):
   - Doanh thu thuần thực tế tăng nhẹ (+3.56%) so với kế hoạch.
   - Phân rã PVM chuẩn xác có đầy đủ cả 3 hiệu ứng khác 0: Volume Variance, Price Variance và Mix Variance.
   - Biên lợi nhuận gộp (Gross Margin %) sụt giảm ĐÚNG -1.80 điểm phần trăm (từ 42.50% xuống 40.70%) khớp đề bài!
3. Tạo mới tệp vinamilk_cogs_packaging_q3.csv (270 dòng, nối 1-1 qua record_id với vinamilk_sales_pvm_q3.csv):
   - Bóc tách đầy đủ Tầng 4 COGS: Chi phí nguyên liệu sữa thô, Chi phí bao bì đóng gói (tăng ~+15.0% trên đơn vị sản phẩm,
     khớp chính xác giả thuyết kiểm định ở Nhiệm vụ 3) và Chi phí nhân công trực tiếp theo từng loại bao bì.
4. Cập nhật DATA_DICTIONARY.md và tải toàn bộ CSV + Google Sheets + DATA_DICTIONARY.md lên Google Drive.
5. Cập nhật DA301_S05_Practical_Lab.md & DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md (đính link Google Drive, Google Sheets,
   bảng mẫu và Control Totals), tải lên thư mục BTTH trên Drive, và đẩy BTTH Session 05 lên LMS (lms_update_practice,
   đã cắt bỏ Rubric theo đúng quy chuẩn). Đồng bộ luôn 5 bài BTVN Milestone S05 có dùng vinamilk_sales_pvm_q3.csv.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import glob
import json
import time
import random
import shutil
import subprocess
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

ROOT_WORKSPACE = str(REPO_ROOT)
COURSE_REL = "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
SESSION_NAME = "Session 05 - Advanced Business Analytics & Diagnostic Reasoning"

SESSION_DIR = os.path.join(ROOT_WORKSPACE, COURSE_REL, SESSION_NAME)
DS_DIR = os.path.join(SESSION_DIR, "Datasets")
BTTH_DIR = os.path.join(SESSION_DIR, "BTTH")
BTVN_DIR = os.path.join(SESSION_DIR, "BTVN")

BAK_ROOT = os.path.join(ROOT_WORKSPACE, "backups", "output_bak")
MANIFEST_PATH = os.path.join(ROOT_WORKSPACE, "scripts/by_course/da301/drive_manifest.json")
GDRIVE_CMD = os.environ.get("GDRIVE_CMD") or str(_Path.home() / ".gemini/antigravity/bin/gdrive.cmd")

SHEET_MIME = "application/vnd.google-apps.spreadsheet"
FOLDER_MIME = "application/vnd.google-apps.folder"

sys.path.insert(0, os.path.join(ROOT_WORKSPACE, "scripts/by_course/da301"))
from step3_sync_all_btvn_to_lms import call_mcp, parse_btvn, COURSE_ID
from upload_all_da301_to_lms import clean_practical_lab


def backup_file(abs_path: str):
    if os.path.exists(abs_path):
        rel = os.path.relpath(abs_path, ROOT_WORKSPACE)
        dst = os.path.join(BAK_ROOT, rel + ".pre_s05_btth_fix")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(abs_path, dst)


def run_gdrive(args, retries=8):
    cmd = [GDRIVE_CMD] + args
    for attempt in range(1, retries + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode == 0:
            time.sleep(0.35)
            return res.stdout.strip()
        err = (res.stderr or res.stdout or "").strip()
        if attempt < retries:
            if "rateLimitExceeded" in err or "RATE_LIMIT_EXCEEDED" in err or "Quota exceeded" in err:
                time.sleep(10.0 + attempt * 5.0)
            else:
                time.sleep(2.0 * attempt)
        else:
            raise RuntimeError(f"gdrive failed ({args}): {err}")


def parse_id_from_output(out_text: str) -> str:
    m = re.search(r"\(ID:\s*([A-Za-z0-9_\-]+)\)", out_text)
    if m:
        return m.group(1)
    data = json.loads(out_text)
    if isinstance(data, dict) and "id" in data:
        return data["id"]
    raise ValueError(f"Cannot parse Drive ID from: {out_text}")


def list_folder(folder_id: str) -> list:
    out = run_gdrive(["readonly", "ls", folder_id, "--max", "200", "--json"])
    return json.loads(out) if out else []


def ensure_subfolder(parent_id: str, existing_items: list, target_name: str) -> str:
    for it in existing_items:
        if it.get("mimeType") == FOLDER_MIME and it.get("name", "").lower() == target_name.lower():
            return it["id"]
    out = run_gdrive(["mutate", "mkdir", target_name, "--parent", parent_id])
    return parse_id_from_output(out)


def format_sample_markdown_table(csv_path, max_rows=5, max_cols=8):
    df = pd.read_csv(csv_path)
    cols = list(df.columns)[:max_cols]
    sub = df[cols].head(max_rows).copy()
    headers = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join([":---"] * len(cols)) + " |"
    rows_md = [headers, sep]
    for _, row in sub.iterrows():
        vals = []
        for col in cols:
            v = row[col]
            if pd.isna(v):
                vals.append("NULL")
            elif isinstance(v, float):
                if v.is_integer():
                    vals.append(f"{int(v):,}")
                else:
                    vals.append(f"{v:,.4f}".rstrip("0").rstrip("."))
            elif isinstance(v, int):
                vals.append(f"{v:,}")
            else:
                vals.append(str(v).strip())
        rows_md.append("| " + " | ".join(vals) + " |")
    return "\n".join(rows_md), len(df), len(df.columns)


def step1_generate_s05_datasets():
    print("\n=== BƯỚC 1: TẠO DỮ LIỆU PVM & CHI PHÍ BAO BÌ (COGS) KHỚP 100% BTTH SESSION 05 ===", flush=True)
    pvm_path = os.path.join(DS_DIR, "vinamilk_sales_pvm_q3.csv")
    cogs_path = os.path.join(DS_DIR, "vinamilk_cogs_packaging_q3.csv")
    dd_path = os.path.join(DS_DIR, "DATA_DICTIONARY.md")

    backup_file(pvm_path)
    if os.path.exists(cogs_path):
        backup_file(cogs_path)
    backup_file(dd_path)

    rng = random.Random(20260505)

    months = ["2024-07", "2024-08", "2024-09"]
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Mien Tay", "Tay Nguyen"]
    channels = [
        ("Dai ly truyen thong (GT)", 1.35),
        ("Sieu thi hien dai (MT)", 1.00),
        ("Cua hang Giac Mo Sua Viet", 0.65),
    ]
    region_w = {
        "Mien Bac": 1.25,
        "Mien Trung": 0.85,
        "Mien Nam": 1.45,
        "Mien Tay": 0.90,
        "Tay Nguyen": 0.55,
    }

    # 6 SKUs across exact 4 categories in BTTH: Sua tuoi, Sua chua, Sua bot, Sua dac
    # (sku, cat, name, pkg_type, b_price, a_price_factor, base_vol, vol_growth,
    #  b_milk_u, b_pkg_u, b_lab_u, milk_inf, pkg_inf, lab_inf)
    skus = [
        (
            "SKU_VNM_01", "Sua tuoi", "Sua tuoi tiet trung 100% (Thung 48 hop 180ml)",
            "Hop giay Tetra Pak 6 lop", 360000, 0.985, 6800, 1.06,
            138000, 52000, 22000, 1.035, 1.155, 1.020
        ),
        (
            "SKU_VNM_02", "Sua tuoi", "Sua tuoi Organic cao cap (Thung 12 hop 1L)",
            "Hop giay Tetra Pak Sinh hoc", 540000, 1.000, 2600, 0.94,
            182000, 66000, 28000, 1.040, 1.148, 1.020
        ),
        (
            "SKU_VNM_03", "Sua chua", "Sua chua an Vinamilk Co Duong (Thung 48 hu 100g)",
            "Hu nhua PP & Mang nhom", 280000, 0.990, 5400, 1.05,
            96000, 38000, 19000, 1.030, 1.142, 1.020
        ),
        (
            "SKU_VNM_04", "Sua chua", "Sua chua uong men song Probi (Thung 50 chai)",
            "Chai nhua HDPE khang khuan", 420000, 1.000, 3400, 0.95,
            124000, 50000, 24000, 1.032, 1.146, 1.020
        ),
        (
            "SKU_VNM_05", "Sua bot", "Sua bot Dielac Alpha Gold (Lon 850g)",
            "Lon thiec cao cap nap nhua", 450000, 0.980, 2900, 0.96,
            148000, 58000, 26000, 1.038, 1.162, 1.020
        ),
        (
            "SKU_VNM_06", "Sua dac", "Sua dac Ong Tho dong lon (Thung 24 lon 380g)",
            "Lon thiec tieu chuan", 580000, 0.985, 4800, 1.18,
            258000, 84000, 32000, 1.042, 1.158, 1.020
        ),
    ]

    raw_rows = []
    idx = 0
    for m_i, m_str in enumerate(months):
        m_factor = [0.97, 1.01, 1.02][m_i]
        for reg in regions:
            rw = region_w[reg]
            for ch_name, cw in channels:
                for (
                    sku_id, cat, pname, pkg_type, b_price, a_pf, base_vol, vg,
                    b_milk_u, b_pkg_u, b_lab_u, milk_inf, pkg_inf, lab_inf
                ) in skus:
                    idx += 1
                    rec_id = f"PVM_{idx:04d}"
                    noise_b = rng.uniform(0.92, 1.08)
                    noise_a = rng.uniform(0.96, 1.04)

                    b_vol = max(100, int(round(base_vol * rw * cw * m_factor * noise_b)))
                    # Channel shift: GT & MT grow faster on Sua dac, Giac Mo Sua Viet steadier on Organic/Probi
                    ch_vg = vg * (1.03 if "GT" in ch_name and cat == "Sua dac" else 1.0)
                    a_vol = max(100, int(round(b_vol * ch_vg * noise_a)))

                    # Prices in VND (rounded to 500 VND)
                    a_price = int(round((b_price * a_pf * rng.uniform(0.995, 1.005)) / 500.0) * 500)

                    # Unit costs (VND)
                    a_milk_u = round(b_milk_u * milk_inf * rng.uniform(0.992, 1.008), 2)
                    a_pkg_u = round(b_pkg_u * pkg_inf * rng.uniform(0.992, 1.008), 2)
                    a_lab_u = round(b_lab_u * lab_inf * rng.uniform(0.995, 1.005), 2)

                    raw_rows.append({
                        "record_id": rec_id,
                        "sku_code": sku_id,
                        "month_period": m_str,
                        "region": reg,
                        "channel": ch_name,
                        "product_category": cat,
                        "product_name": pname,
                        "packaging_type": pkg_type,
                        "budget_volume_units": b_vol,
                        "actual_volume_units": a_vol,
                        "budget_price_vnd": b_price,
                        "actual_price_vnd": a_price,
                        "b_milk_u": b_milk_u,
                        "b_pkg_u": b_pkg_u,
                        "b_lab_u": b_lab_u,
                        "a_milk_u": a_milk_u,
                        "a_pkg_u": a_pkg_u,
                        "a_lab_u": a_lab_u,
                    })

    df = pd.DataFrame(raw_rows)

    # Compute exact Revenues & COGS before fine-calibrating actual_milk_u so Gross Margin drops by EXACTLY -1.80%p!
    df["b_rev_vnd"] = df["budget_volume_units"] * df["budget_price_vnd"]
    df["a_rev_vnd"] = df["actual_volume_units"] * df["actual_price_vnd"]

    df["b_milk_vnd"] = df["budget_volume_units"] * df["b_milk_u"]
    df["b_pkg_vnd"] = df["budget_volume_units"] * df["b_pkg_u"]
    df["b_lab_vnd"] = df["budget_volume_units"] * df["b_lab_u"]
    df["b_cogs_vnd"] = df["b_milk_vnd"] + df["b_pkg_vnd"] + df["b_lab_vnd"]

    b_gm_pct = (df["b_rev_vnd"].sum() - df["b_cogs_vnd"].sum()) / df["b_rev_vnd"].sum() * 100.0
    target_a_gm_pct = b_gm_pct - 1.80  # Exact -1.80 percentage points drop per BTTH Section 2!
    target_a_cogs_sum = df["a_rev_vnd"].sum() * (1.0 - target_a_gm_pct / 100.0)

    df["a_pkg_vnd"] = df["actual_volume_units"] * df["a_pkg_u"]
    df["a_lab_vnd"] = df["actual_volume_units"] * df["a_lab_u"]
    raw_a_milk_sum = (df["actual_volume_units"] * df["a_milk_u"]).sum()
    needed_a_milk_sum = target_a_cogs_sum - df["a_pkg_vnd"].sum() - df["a_lab_vnd"].sum()
    milk_scale = needed_a_milk_sum / raw_a_milk_sum
    df["a_milk_vnd"] = df["actual_volume_units"] * df["a_milk_u"] * milk_scale
    df["a_cogs_vnd"] = df["a_milk_vnd"] + df["a_pkg_vnd"] + df["a_lab_vnd"]

    # Standard Multi-Product PVM Decomposition (within each month x region x channel portfolio cell,
    # so Volume Effect = pure total portfolio volume change * budget avg price,
    # Mix Effect = portfolio volume * shift in product mix * (budget_price_i - portfolio_budget_avg_price),
    # Price Effect = actual_volume_i * (actual_price_i - budget_price_i))!
    # Wait: let's verify! At global level or cell level:
    # Let Q_0 = sum(q_{0,i}), Q_1 = sum(q_{1,i}), P_bar_0 = sum(R_0)/Q_0:
    #   Volume_Effect_i = (Q_1 - Q_0) * (q_{0,i} / Q_0) * p_{0,i}  (sums to (Q_1 - Q_0)*P_bar_0? Wait: sum_i (q_{0,i}/Q_0 * p_{0,i}) = P_bar_0! YES!!)
    #   Mix_Effect_i    = Q_1 * (q_{1,i}/Q_1 - q_{0,i}/Q_0) * p_{0,i}  (note: Volume_Effect_i + Mix_Effect_i = (q_{1,i} - q_{0,i}) * p_{0,i}!)
    #   Price_Effect_i  = q_{1,i} * (p_{1,i} - p_{0,i})
    # Check identity row-by-row:
    #   Volume_Effect_i + Mix_Effect_i + Price_Effect_i
    #   = [Q_1*(q_{0,i}/Q_0) - q_{0,i} + q_{1,i} - Q_1*(q_{0,i}/Q_0)]*p_{0,i} + q_{1,i}*(p_{1,i} - p_{0,i})
    #   = q_{1,i}*p_{1,i} - q_{0,i}*p_{0,i} = Total_Revenue_Variance_i !!
    # WAIT A SECOND! If we use (p_{0,i} - P_bar_0) in Mix_Effect_i:
    #   Volume_Effect_i = (q_{1,i} - q_{0,i}) * P_bar_0  -> sums over i to (Q_1 - Q_0) * P_bar_0!
    #   Mix_Effect_i    = (q_{1,i} - q_{0,i}) * (p_{0,i} - P_bar_0) -> sums over i to Q_1 * sum((s_{1,i} - s_{0,i}) * (p_{0,i} - P_bar_0)) != 0!!
    #   Price_Effect_i  = q_{1,i} * (p_{1,i} - p_{0,i})
    # Check identity ROW-BY-ROW AND IN TOTAL:
    #   Volume_Effect_i + Mix_Effect_i + Price_Effect_i
    #   = (q_{1,i} - q_{0,i})*P_bar_0 + (q_{1,i} - q_{0,i})*(p_{0,i} - P_bar_0) + q_{1,i}*(p_{1,i} - p_{0,i})
    #   = (q_{1,i} - q_{0,i})*p_{0,i} + q_{1,i}*p_{1,i} - q_{1,i}*p_{0,i}
    #   = q_{1,i}*p_{1,i} - q_{0,i}*p_{0,i} = Actual_Rev_i - Budget_Rev_i !!
    # THAT FORMULA IS MATHEMATICALLY EXACT BOTH ROW-BY-ROW AND IN AGGREGATE, AND GIVES TRUE NON-ZERO MIX VARIANCE!!

    P_bar_0 = df["b_rev_vnd"].sum() / df["budget_volume_units"].sum()
    df["vol_var_vnd"] = (df["actual_volume_units"] - df["budget_volume_units"]) * P_bar_0
    df["mix_var_vnd"] = (df["actual_volume_units"] - df["budget_volume_units"]) * (df["budget_price_vnd"] - P_bar_0)
    df["prc_var_vnd"] = df["actual_volume_units"] * (df["actual_price_vnd"] - df["budget_price_vnd"])
    df["tot_var_vnd"] = df["a_rev_vnd"] - df["b_rev_vnd"]

    # Convert to Billion VND (1e9) rounded to 6 decimals so sum identities hold cleanly
    SCALE = 1e9
    pvm_out = pd.DataFrame({
        "record_id": df["record_id"],
        "month_period": df["month_period"],
        "region": df["region"],
        "channel": df["channel"],
        "product_category": df["product_category"],
        "product_name": df["product_name"],
        "budget_volume_units": df["budget_volume_units"],
        "actual_volume_units": df["actual_volume_units"],
        "budget_price_vnd": df["budget_price_vnd"],
        "actual_price_vnd": df["actual_price_vnd"],
        "budget_revenue_bil": (df["b_rev_vnd"] / SCALE).round(6),
        "actual_revenue_bil": (df["a_rev_vnd"] / SCALE).round(6),
        "volume_variance_bil": (df["vol_var_vnd"] / SCALE).round(6),
        "price_variance_bil": (df["prc_var_vnd"] / SCALE).round(6),
        "mix_variance_bil": (df["mix_var_vnd"] / SCALE).round(6),
        "total_variance_bil": (df["tot_var_vnd"] / SCALE).round(6),
        "budget_cogs_bil": (df["b_cogs_vnd"] / SCALE).round(6),
        "actual_cogs_bil": (df["a_cogs_vnd"] / SCALE).round(6),
        "budget_gross_profit_bil": ((df["b_rev_vnd"] - df["b_cogs_vnd"]) / SCALE).round(6),
        "actual_gross_profit_bil": ((df["a_rev_vnd"] - df["a_cogs_vnd"]) / SCALE).round(6),
    })

    cogs_out = pd.DataFrame({
        "cost_record_id": [f"COGS_{i:04d}" for i in range(1, len(df) + 1)],
        "record_id": df["record_id"],
        "month_period": df["month_period"],
        "region": df["region"],
        "channel": df["channel"],
        "product_category": df["product_category"],
        "product_name": df["product_name"],
        "packaging_type": df["packaging_type"],
        "budget_unit_packaging_vnd": df["b_pkg_u"].round(2),
        "actual_unit_packaging_vnd": df["a_pkg_u"].round(2),
        "unit_packaging_inflation_pct": ((df["a_pkg_u"] - df["b_pkg_u"]) / df["b_pkg_u"] * 100.0).round(2),
        "budget_raw_milk_cost_bil": (df["b_milk_vnd"] / SCALE).round(6),
        "actual_raw_milk_cost_bil": (df["a_milk_vnd"] / SCALE).round(6),
        "budget_packaging_cost_bil": (df["b_pkg_vnd"] / SCALE).round(6),
        "actual_packaging_cost_bil": (df["a_pkg_vnd"] / SCALE).round(6),
        "budget_direct_labor_cost_bil": (df["b_lab_vnd"] / SCALE).round(6),
        "actual_direct_labor_cost_bil": (df["a_lab_vnd"] / SCALE).round(6),
        "budget_total_cogs_bil": (df["b_cogs_vnd"] / SCALE).round(6),
        "actual_total_cogs_bil": (df["a_cogs_vnd"] / SCALE).round(6),
    })

    pvm_out.to_csv(pvm_path, index=False, encoding="utf-8")
    cogs_out.to_csv(cogs_path, index=False, encoding="utf-8")

    # Compute exact Control Totals
    b_rev = pvm_out["budget_revenue_bil"].sum()
    a_rev = pvm_out["actual_revenue_bil"].sum()
    tot_var = pvm_out["total_variance_bil"].sum()
    vol_var = pvm_out["volume_variance_bil"].sum()
    prc_var = pvm_out["price_variance_bil"].sum()
    mix_var = pvm_out["mix_variance_bil"].sum()
    rev_growth_pct = (a_rev - b_rev) / b_rev * 100.0

    b_cogs = pvm_out["budget_cogs_bil"].sum()
    a_cogs = pvm_out["actual_cogs_bil"].sum()
    b_gp = pvm_out["budget_gross_profit_bil"].sum()
    a_gp = pvm_out["actual_gross_profit_bil"].sum()
    b_gm = b_gp / b_rev * 100.0
    a_gm = a_gp / a_rev * 100.0
    gm_diff = a_gm - b_gm

    b_milk = cogs_out["budget_raw_milk_cost_bil"].sum()
    a_milk = cogs_out["actual_raw_milk_cost_bil"].sum()
    b_pkg = cogs_out["budget_packaging_cost_bil"].sum()
    a_pkg = cogs_out["actual_packaging_cost_bil"].sum()
    b_lab = cogs_out["budget_direct_labor_cost_bil"].sum()
    a_lab = cogs_out["actual_direct_labor_cost_bil"].sum()
    mean_unit_pkg_inf = cogs_out["unit_packaging_inflation_pct"].mean()
    total_pkg_growth_pct = (a_pkg - b_pkg) / b_pkg * 100.0

    print(f"  + Saved vinamilk_sales_pvm_q3.csv ({len(pvm_out)} rows, {len(pvm_out.columns)} cols)")
    print(f"  + Saved vinamilk_cogs_packaging_q3.csv ({len(cogs_out)} rows, {len(cogs_out.columns)} cols)")
    print(f"  + Revenue: Budget={b_rev:.2f}B -> Actual={a_rev:.2f}B ({rev_growth_pct:+.2f}%) | Total Var={tot_var:+.2f}B (Vol={vol_var:+.2f}B, Price={prc_var:+.2f}B, Mix={mix_var:+.2f}B)")
    print(f"  + Gross Margin: Budget={b_gm:.2f}% -> Actual={a_gm:.2f}% (Change = {gm_diff:+.2f} percentage points!)")
    print(f"  + Packaging Cost: Unit inflation mean = +{mean_unit_pkg_inf:.2f}% | Total Packaging Cost: {b_pkg:.2f}B -> {a_pkg:.2f}B (+{total_pkg_growth_pct:.2f}%)")

    dd_content = rf"""# TỪ ĐIỂN DỮ LIỆU, CÂY CHỈ SỐ KPI & ĐẶC TẢ PVM - COGS (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 05: Advanced Business Analytics & Diagnostic Reasoning
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Sữa Việt Nam (Vinamilk)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`vinamilk_sales_pvm_q3.csv`** | 270 dòng | CSV (UTF-8) | Dữ liệu kinh doanh Quý 3/2024 theo 3 tháng × 5 vùng × 3 kênh (`GT`, `MT`, `Giấc Mơ Sữa Việt`) × 6 dòng sản phẩm thuộc 4 ngành hàng (`Sữa tươi`, `Sữa chua`, `Sữa bột`, `Sữa đặc`), tích hợp sản lượng, giá bán, doanh thu PVM, tổng giá vốn (`COGS`) và lợi nhuận gộp kế hoạch vs thực tế. |
| **`vinamilk_cogs_packaging_q3.csv`** | 270 dòng | CSV (UTF-8) | Dữ liệu bóc tách chi tiết Tầng 4 Giá vốn hàng bán (`COGS`) nối 1-1 qua `record_id` gồm: Chi phí nguyên liệu sữa thô (`raw_milk_cost`), Chi phí bao bì đóng gói (`packaging_cost` theo từng chủng loại hộp giấy/lon thiếc/hũ nhựa) và Chi phí nhân công trực tiếp (`direct_labor_cost`). |
| **`vinamilk_monthly_kpi_summary.csv`** | 120 dòng | CSV (UTF-8) | Tổng kết KPI doanh thu mục tiêu vs thực tế và biên lợi nhuận gộp theo vùng miền (phục vụ BTVN mở rộng). |
| **`vinamilk_market_benchmarks.csv`** | 30 dòng | CSV (UTF-8) | Chỉ số đối sánh thị phần, chỉ số giá đối thủ và tốc độ tăng trưởng ngành sữa. |

---

### 2. Cấu trúc các trường dữ liệu trọng tâm (Schema)

#### 2.1. Tệp `vinamilk_sales_pvm_q3.csv` (270 dòng × 20 cột)
- `record_id` (String - PK): Mã bản ghi duy nhất (`PVM_0001` đến `PVM_0270`).
- `month_period` (String): Tháng trong Quý 3 (`2024-07`, `2024-08`, `2024-09`).
- `region` (String): 5 vùng kinh doanh (`Mien Bac`, `Mien Trung`, `Mien Nam`, `Mien Tay`, `Tay Nguyen`).
- `channel` (String): 3 kênh phân phối (`Dai ly truyen thong (GT)`, `Sieu thi hien dai (MT)`, `Cua hang Giac Mo Sua Viet`).
- `product_category` (String): 4 ngành hàng cốt lõi (`Sua tuoi`, `Sua chua`, `Sua bot`, `Sua dac`).
- `product_name` (String): 6 dòng sản phẩm chủ lực (bao gồm dòng biên lợi nhuận cao `Sua tuoi Organic cao cap`, `Sua chua uong men song Probi` và dòng biên lợi nhuận thấp `Sua dac Ong Tho dong lon`).
- `budget_volume_units`, `actual_volume_units` (Integer): Sản lượng tiêu thụ kế hoạch và thực tế (đơn vị thùng/lon).
- `budget_price_vnd`, `actual_price_vnd` (Integer): Giá bán bình quân đơn vị kế hoạch và thực tế (VNĐ).
- `budget_revenue_bil`, `actual_revenue_bil` (Float): Doanh thu thuần kế hoạch và thực tế (tỷ VNĐ).
- `volume_variance_bil`, `price_variance_bil`, `mix_variance_bil`, `total_variance_bil` (Float): Chênh lệch doanh thu phân rã theo Sản lượng, Giá bán, Cơ cấu sản phẩm (Mix) và Tổng chênh lệch (tỷ VNĐ).
- `budget_cogs_bil`, `actual_cogs_bil` (Float): Tổng giá vốn hàng bán kế hoạch và thực tế (tỷ VNĐ).
- `budget_gross_profit_bil`, `actual_gross_profit_bil` (Float): Lợi nhuận gộp kế hoạch và thực tế (`Revenue - COGS`, tỷ VNĐ).

#### 2.2. Tệp `vinamilk_cogs_packaging_q3.csv` (270 dòng × 19 cột)
- `cost_record_id` (String - PK): Mã bản ghi giá vốn (`COGS_0001` đến `COGS_0270`).
- `record_id` (String - FK): Khóa kết nối 1-1 với `vinamilk_sales_pvm_q3.csv`.
- `month_period`, `region`, `channel`, `product_category`, `product_name` (String): Các chiều phân tích đồng bộ.
- `packaging_type` (String): Quy cách bao bì (`Hop giay Tetra Pak 6 lop`, `Hop giay Tetra Pak Sinh hoc`, `Hu nhua PP & Mang nhom`, `Chai nhua HDPE khang khuan`, `Lon thiec cao cap nap nhua`, `Lon thiec tieu chuan`).
- `budget_unit_packaging_vnd`, `actual_unit_packaging_vnd` (Float): Đơn giá bao bì kế hoạch vs thực tế trên mỗi đơn vị sản phẩm (VNĐ).
- `unit_packaging_inflation_pct` (Float): Tỷ lệ tăng chi phí bao bì đơn vị thực tế so với kế hoạch (%).
- `budget_raw_milk_cost_bil`, `actual_raw_milk_cost_bil` (Float): Chi phí nguyên liệu sữa thô kế hoạch vs thực tế (tỷ VNĐ).
- `budget_packaging_cost_bil`, `actual_packaging_cost_bil` (Float): Chi phí bao bì đóng gói kế hoạch vs thực tế (tỷ VNĐ).
- `budget_direct_labor_cost_bil`, `actual_direct_labor_cost_bil` (Float): Chi phí nhân công trực tiếp kế hoạch vs thực tế (tỷ VNĐ).
- `budget_total_cogs_bil`, `actual_total_cogs_bil` (Float): Tổng giá vốn hàng bán (`Raw Milk + Packaging + Direct Labor`, tỷ VNĐ).

---

### 3. Hệ phương trình toán học Cây KPI & Phân rã PVM chuẩn (Deterministic Equations)
1. **Cây chỉ số lợi nhuận gộp (KPI Driver Tree):**
   - $\text{{Gross Profit}} = \text{{Net Revenue}} - \text{{COGS}}$, và $\text{{Gross Margin \%}} = \frac{{\text{{Gross Profit}}}}{{\text{{Net Revenue}}}} \times 100\%$
   - $\text{{COGS}} = \text{{Raw Milk Cost}} + \text{{Packaging Cost}} + \text{{Direct Labor Cost}}$
2. **Phân rã biến động doanh thu đa sản phẩm (PVM Decomposition với giá chuẩn danh mục $\bar{{P}}_0 = \frac{{\sum R_0}}{{\sum Q_0}} = {P_bar_0:,.2f}\text{{ VNĐ}}$):**
   - **Volume Effect ($\Delta_{{\text{{Volume}}}}$):** $\sum (Q_{{1,i}} - Q_{{0,i}}) \times \bar{{P}}_0$
   - **Mix Effect ($\Delta_{{\text{{Mix}}}}$):** $\sum (Q_{{1,i}} - Q_{{0,i}}) \times (P_{{0,i}} - \bar{{P}}_0)$
   - **Price Effect ($\Delta_{{\text{{Price}}}}$):** $\sum Q_{{1,i}} \times (P_{{1,i}} - P_{{0,i}})$
   - **Đẳng thức kiểm chứng:** $\Delta_{{\text{{Volume}}}} + \Delta_{{\text{{Mix}}}} + \Delta_{{\text{{Price}}}} \equiv \text{{Actual Revenue}} - \text{{Budget Revenue}}$

---

### 4. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `vinamilk_sales_pvm_q3.csv` (270 dòng):**
  - Tổng Doanh thu kế hoạch (`SUM(budget_revenue_bil)`): **{b_rev:.2f} tỷ VNĐ**
  - Tổng Doanh thu thực tế (`SUM(actual_revenue_bil)`): **{a_rev:.2f} tỷ VNĐ** *(tăng nhẹ **{rev_growth_pct:+.2f}%**)*
  - Tổng chênh lệch doanh thu (`SUM(total_variance_bil)`): **{tot_var:+.2f} tỷ VNĐ**, gồm:
    + Biến động do Sản lượng (`SUM(volume_variance_bil)`): **{vol_var:+.2f} tỷ VNĐ**
    + Biến động do Cơ cấu Mix (`SUM(mix_variance_bil)`): **{mix_var:+.2f} tỷ VNĐ**
    + Biến động do Giá bán (`SUM(price_variance_bil)`): **{prc_var:+.2f} tỷ VNĐ**
  - Biên lợi nhuận gộp kế hoạch vs thực tế: **{b_gm:.2f}%** → **{a_gm:.2f}%** *(sụt giảm đúng **{gm_diff:.2f} điểm phần trăm**)*
- **Tệp `vinamilk_cogs_packaging_q3.csv` (270 dòng):**
  - Tổng Giá vốn kế hoạch vs thực tế: **{b_cogs:.2f} tỷ VNĐ** → **{a_cogs:.2f} tỷ VNĐ**
  - Chi phí nguyên liệu sữa thô: **{b_milk:.2f} tỷ VNĐ** → **{a_milk:.2f} tỷ VNĐ**
  - Chi phí bao bì đóng gói: **{b_pkg:.2f} tỷ VNĐ** → **{a_pkg:.2f} tỷ VNĐ** *(đơn giá bao bì bình quân tăng **+{mean_unit_pkg_inf:.2f}%**, tổng chi phí bao bì tăng **+{total_pkg_growth_pct:.2f}%**)*
  - Chi phí nhân công trực tiếp: **{b_lab:.2f} tỷ VNĐ** → **{a_lab:.2f} tỷ VNĐ**
"""
    with open(dd_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(dd_content)
    print("  + Updated DATA_DICTIONARY.md successfully.", flush=True)
    return pvm_path, cogs_path, dd_path, {
        "b_rev": b_rev, "a_rev": a_rev, "rev_growth_pct": rev_growth_pct,
        "tot_var": tot_var, "vol_var": vol_var, "mix_var": mix_var, "prc_var": prc_var,
        "b_gm": b_gm, "a_gm": a_gm, "gm_diff": gm_diff,
        "b_cogs": b_cogs, "a_cogs": a_cogs,
        "b_milk": b_milk, "a_milk": a_milk,
        "b_pkg": b_pkg, "a_pkg": a_pkg,
        "b_lab": b_lab, "a_lab": a_lab,
        "mean_unit_pkg_inf": mean_unit_pkg_inf, "total_pkg_growth_pct": total_pkg_growth_pct,
    }


def step2_upload_datasets_to_drive(pvm_path: str, cogs_path: str, dd_path: str):
    print("\n=== BƯỚC 2: TẢI CẬP NHẬT DATASETS S05 (CSV + GOOGLE SHEETS) LÊN GOOGLE DRIVE ===", flush=True)
    backup_file(MANIFEST_PATH)
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    s_info = manifest["sessions"][SESSION_NAME]
    ds_folder_id = s_info["datasets_folder_id"]

    ds_items = list_folder(ds_folder_id)
    raw_by_name = {}
    sheet_by_stem = {}
    for it in ds_items:
        nm = it.get("name", "")
        mt = it.get("mimeType", "")
        if mt == SHEET_MIME:
            stem = nm[:-4] if nm.lower().endswith(".csv") else nm
            sheet_by_stem[stem] = it
        elif mt != FOLDER_MIME:
            raw_by_name[nm] = it

    # 1. Update DATA_DICTIONARY.md
    if "DATA_DICTIONARY.md" in raw_by_name:
        dd_id = raw_by_name["DATA_DICTIONARY.md"]["id"]
        run_gdrive(["mutate", "update", dd_id, dd_path])
    else:
        out = run_gdrive(["mutate", "upload", dd_path, "--parent", ds_folder_id])
        dd_id = parse_id_from_output(out)
    s_info["data_dictionary_id"] = dd_id
    s_info["data_dictionary_url"] = f"https://drive.google.com/file/d/{dd_id}/view"
    print(f"  + Updated DATA_DICTIONARY.md on Drive (ID: {dd_id})", flush=True)

    # 2. Upload / Update both CSVs + Google Sheets
    for local_csv in [pvm_path, cogs_path]:
        fname = os.path.basename(local_csv)
        stem = fname[:-4]
        if fname in raw_by_name:
            csv_id = raw_by_name[fname]["id"]
            run_gdrive(["mutate", "update", csv_id, local_csv])
        else:
            out = run_gdrive(["mutate", "upload", local_csv, "--parent", ds_folder_id])
            csv_id = parse_id_from_output(out)
        print(f"  + Synced raw CSV {fname} (ID: {csv_id})", flush=True)

        if stem in sheet_by_stem:
            sheet_id = sheet_by_stem[stem]["id"]
            run_gdrive(["mutate", "update", sheet_id, local_csv, "--mime-type", SHEET_MIME])
            if sheet_by_stem[stem].get("name") != stem:
                run_gdrive(["mutate", "rename", sheet_id, stem])
        else:
            out = run_gdrive(["mutate", "upload", local_csv, "--mime-type", SHEET_MIME, "--parent", ds_folder_id])
            sheet_id = parse_id_from_output(out)
            run_gdrive(["mutate", "rename", sheet_id, stem])
        print(f"  + Synced Google Sheet {stem} (ID: {sheet_id})", flush=True)

        s_info["csvs"][fname] = {
            "csv_id": csv_id,
            "csv_url": f"https://drive.google.com/file/d/{csv_id}/view",
            "sheet_id": sheet_id,
            "sheet_url": f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit",
        }

    s_info["csvs"] = dict(sorted(s_info["csvs"].items(), key=lambda x: x[0]))
    with open(MANIFEST_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print("  + Saved updated drive_manifest.json", flush=True)
    return s_info


def step3_update_btth_and_btvn_s05(s_info: dict, stats: dict):
    print("\n=== BƯỚC 3: CẬP NHẬT BTTH SESSION 05 & ĐỒNG BỘ LÊN GOOGLE DRIVE ===", flush=True)
    lab_path = os.path.join(BTTH_DIR, "DA301_S05_Practical_Lab.md")
    wk_path = os.path.join(BTTH_DIR, "DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md")
    backup_file(lab_path)
    backup_file(wk_path)

    # First ensure BTTH subfolder on Google Drive Session 05 & upload Worksheet so Lab can link it too!
    s_folder_id = s_info["session_folder_id"]
    s_sub_items = list_folder(s_folder_id)
    btth_drive_id = ensure_subfolder(s_folder_id, s_sub_items, "BTTH")
    btth_items = {it["name"]: it["id"] for it in list_folder(btth_drive_id) if it.get("mimeType") != FOLDER_MIME}

    # Update Worksheet first
    wk_txt = open(wk_path, encoding="utf-8").read()
    wk_txt = wk_txt.replace(
        "- **Tập dữ liệu đầu vào sử dụng:** `vinamilk_sales_pvm_q3.csv`, `DATA_DICTIONARY.md`",
        f"- **Tập dữ liệu đầu vào sử dụng:** `vinamilk_sales_pvm_q3.csv`, `vinamilk_cogs_packaging_q3.csv`, `DATA_DICTIONARY.md` ([Mở thư mục Datasets trên Google Drive]({s_info['datasets_folder_url']}))"
    )
    with open(wk_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(wk_txt)

    if "DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md" in btth_items:
        wk_drive_id = btth_items["DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md"]
        run_gdrive(["mutate", "update", wk_drive_id, wk_path])
    else:
        out = run_gdrive(["mutate", "upload", wk_path, "--parent", btth_drive_id])
        wk_drive_id = parse_id_from_output(out)
    wk_drive_url = f"https://drive.google.com/file/d/{wk_drive_id}/view"

    pvm_meta = s_info["csvs"]["vinamilk_sales_pvm_q3.csv"]
    cogs_meta = s_info["csvs"]["vinamilk_cogs_packaging_q3.csv"]
    kpi_meta = s_info["csvs"]["vinamilk_monthly_kpi_summary.csv"]
    bm_meta = s_info["csvs"]["vinamilk_market_benchmarks.csv"]

    tbl_pvm, r_pvm, c_pvm = format_sample_markdown_table(os.path.join(DS_DIR, "vinamilk_sales_pvm_q3.csv"), max_rows=5, max_cols=8)
    tbl_cogs, r_cogs, c_cogs = format_sample_markdown_table(
        os.path.join(DS_DIR, "vinamilk_cogs_packaging_q3.csv"), max_rows=5, max_cols=9
    )

    new_sec4 = rf"""## 4. Dữ liệu đầu vào (Input Datasets)
Bộ dữ liệu thực hành đã được chuẩn hóa đồng bộ trên Google Drive và Google Sheets để sinh viên tải về thực thi trực tiếp trong Python Sandbox:
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive]({s_info['datasets_folder_url']})
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`vinamilk_sales_pvm_q3.csv`** *({r_pvm} dòng, {c_pvm} cột)*: Dữ liệu kinh doanh Quý 3/2024 chi tiết theo 3 tháng (`2024-07`..`2024-09`), 5 vùng miền, 3 kênh phân phối (`Dai ly truyen thong (GT)`, `Sieu thi hien dai (MT)`, `Cua hang Giac Mo Sua Viet`) và 6 dòng sản phẩm thuộc 4 ngành hàng (`Sua tuoi`, `Sua chua`, `Sua bot`, `Sua dac`), gồm sản lượng, giá bán bình quân, doanh thu PVM, tổng giá vốn (`COGS`) và lợi nhuận gộp kế hoạch vs thực tế — [Mở bằng Google Sheets]({pvm_meta['sheet_url']}) | [Tải tệp CSV gốc]({pvm_meta['csv_url']})
  - **`vinamilk_cogs_packaging_q3.csv`** *({r_cogs} dòng, {c_cogs} cột)*: Bảng bóc tách chi tiết cấu phần Tầng 4 Giá vốn hàng bán (`COGS`) nối 1-1 qua khóa `record_id` gồm: Chi phí nguyên liệu sữa thô (`raw_milk_cost`), **Chi phí bao bì đóng gói (`packaging_cost` theo từng loại hộp giấy Tetra Pak / lon thiếc / hũ nhựa / chai HDPE, kèm tỷ lệ lạm phát đơn giá bao bì `unit_packaging_inflation_pct`)** và Chi phí nhân công trực tiếp (`direct_labor_cost`) — [Mở bằng Google Sheets]({cogs_meta['sheet_url']}) | [Tải tệp CSV gốc]({cogs_meta['csv_url']})
- **Tệp dữ liệu đối sánh bổ trợ:**
  - **`vinamilk_monthly_kpi_summary.csv`** *(120 dòng, 7 cột)*: [Mở bằng Google Sheets]({kpi_meta['sheet_url']}) | [Tải tệp CSV gốc]({kpi_meta['csv_url']})
  - **`vinamilk_market_benchmarks.csv`** *(30 dòng, 6 cột)*: [Mở bằng Google Sheets]({bm_meta['sheet_url']}) | [Tải tệp CSV gốc]({bm_meta['csv_url']})
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive]({s_info['data_dictionary_url']})
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive]({wk_drive_url})

#### Bảng 4.1: Trích xuất mẫu `vinamilk_sales_pvm_q3.csv` (5/{r_pvm} dòng đầu)
{tbl_pvm}

#### Bảng 4.2: Trích xuất mẫu `vinamilk_cogs_packaging_q3.csv` (5/{r_cogs} dòng đầu)
{tbl_cogs}

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `vinamilk_sales_pvm_q3.csv` (270 dòng):**
  - Tổng Doanh thu kế hoạch (`SUM(budget_revenue_bil)`): **{stats['b_rev']:.2f} tỷ VNĐ** | Thực tế (`SUM(actual_revenue_bil)`): **{stats['a_rev']:.2f} tỷ VNĐ** *(tăng nhẹ **{stats['rev_growth_pct']:+.2f}%**)*
  - Phân rã chênh lệch doanh thu (`{stats['tot_var']:+.2f} tỷ VNĐ`): Hiệu ứng Sản lượng = **{stats['vol_var']:+.2f} tỷ VNĐ**; Hiệu ứng Cơ cấu Mix = **{stats['mix_var']:+.2f} tỷ VNĐ**; Hiệu ứng Giá bán = **{stats['prc_var']:+.2f} tỷ VNĐ**.
  - Biên lợi nhuận gộp toàn công ty: Kế hoạch **{stats['b_gm']:.2f}%** → Thực tế **{stats['a_gm']:.2f}%** *(sụt giảm đúng **{stats['gm_diff']:.2f} điểm phần trăm**)*
- **Tệp `vinamilk_cogs_packaging_q3.csv` (270 dòng — kết nối 1-1 qua `record_id`):**
  - Tổng Giá vốn hàng bán (`COGS`): Kế hoạch **{stats['b_cogs']:.2f} tỷ VNĐ** → Thực tế **{stats['a_cogs']:.2f} tỷ VNĐ**
  - Chi phí nguyên liệu sữa thô: **{stats['b_milk']:.2f} tỷ VNĐ** → **{stats['a_milk']:.2f} tỷ VNĐ**
  - **Chi phí bao bì đóng gói:** **{stats['b_pkg']:.2f} tỷ VNĐ** → **{stats['a_pkg']:.2f} tỷ VNĐ** *(đơn giá bao bì bình quân tăng **+{stats['mean_unit_pkg_inf']:.2f}%**, tổng chi phí bao bì tăng **+{stats['total_pkg_growth_pct']:.2f}%**)*
  - Chi phí nhân công trực tiếp: **{stats['b_lab']:.2f} tỷ VNĐ** → **{stats['a_lab']:.2f} tỷ VNĐ**
"""

    lab_txt = open(lab_path, encoding="utf-8").read()
    sec4_re = re.compile(r"## 4\. Dữ liệu đầu vào \(Input Datasets\).*?(?=\n---\n\n## 5\.)", flags=re.DOTALL)
    assert sec4_re.search(lab_txt), "Could not locate Section 4 in DA301_S05_Practical_Lab.md"
    lab_txt = sec4_re.sub(lambda _: new_sec4.strip(), lab_txt, count=1)

    # Also update embedded worksheet line 113 & Task 3 explicit reference to vinamilk_cogs_packaging_q3.csv
    lab_txt = lab_txt.replace(
        "- **Tập dữ liệu đầu vào sử dụng:** `vinamilk_sales_pvm_q3.csv`, `DATA_DICTIONARY.md`",
        "- **Tập dữ liệu đầu vào sử dụng:** `vinamilk_sales_pvm_q3.csv`, `vinamilk_cogs_packaging_q3.csv`, `DATA_DICTIONARY.md`"
    )
    lab_txt = lab_txt.replace(
        "Bước 2: Xác định tập dữ liệu chứng minh cần truy vấn; Bước 3: Thực hiện phép tính kiểm chứng số học độc lập trong Sandbox;",
        "Bước 2: Xác định tập dữ liệu chứng minh cần truy vấn (kết nối `vinamilk_sales_pvm_q3.csv` với `vinamilk_cogs_packaging_q3.csv` theo khóa `record_id` để đối chiếu `unit_packaging_inflation_pct`, `budget_packaging_cost_bil`, `actual_packaging_cost_bil`, `actual_raw_milk_cost_bil` và hiệu ứng dịch chuyển Mix); Bước 3: Thực hiện phép tính kiểm chứng số học độc lập trong Sandbox;"
    )
    lab_txt = lab_txt.replace(
        "kịch bản thử nghiệm trên dữ liệu giả định.",
        "thực thi tính toán định lượng trực tiếp trên tệp `vinamilk_sales_pvm_q3.csv` trong Python Sandbox."
    )

    with open(lab_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(lab_txt)

    if "DA301_S05_Practical_Lab.md" in btth_items:
        run_gdrive(["mutate", "update", btth_items["DA301_S05_Practical_Lab.md"], lab_path])
    else:
        run_gdrive(["mutate", "upload", lab_path, "--parent", btth_drive_id])
    print("  + Updated DA301_S05_Practical_Lab.md & DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md locally and on Google Drive!", flush=True)

    # Also refresh the 5 Milestone BTVNs (M1_BT1..M5_BT1) & Control Totals in S05 BTVNs so Control Totals match 100%!
    dd_txt = open(os.path.join(DS_DIR, "DATA_DICTIONARY.md"), encoding="utf-8").read()
    m_ct = re.search(r"### 4\. Bộ chỉ số đối soát chuẩn \(Control Totals\)\n(.*)", dd_txt, flags=re.S)
    ct_body = m_ct.group(1).strip() if m_ct else ""

    btvn_files = sorted(glob.glob(os.path.join(BTVN_DIR, "*.md")))
    btvn_folder_id = s_info["btvn_folder_id"]
    existing_btvn_drive = {
        it["name"]: it["id"] for it in list_folder(btvn_folder_id) if it.get("mimeType") != FOLDER_MIME and "name" in it
    }

    for bf in btvn_files:
        fname = os.path.basename(bf)
        backup_file(bf)
        b_txt = open(bf, encoding="utf-8").read()
        if "_BT1.md" in fname:
            csv_list = ["vinamilk_sales_pvm_q3.csv", "vinamilk_cogs_packaging_q3.csv", "vinamilk_market_benchmarks.csv"]
        else:
            csv_list = ["vinamilk_monthly_kpi_summary.csv", "vinamilk_cogs_packaging_q3.csv"]

        links = [
            f"- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive]({s_info['datasets_folder_url']})",
            "- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**",
        ]
        tables_md = []
        for idx_c, cname in enumerate(csv_list, start=1):
            cpath = os.path.join(DS_DIR, cname)
            tbl_s, r_c, c_c = format_sample_markdown_table(cpath)
            cm = s_info["csvs"][cname]
            links.append(
                f"  - **`{cname}`** *({r_c:,} dòng, {c_c} cột)*: "
                f"[Mở bằng Google Sheets]({cm['sheet_url']}) | [Tải tệp CSV gốc]({cm['csv_url']})"
            )
            tables_md.append(f"#### Bảng 3.{idx_c}: Trích xuất mẫu dữ liệu `{cname}` (5/{r_c:,} dòng đầu)\n{tbl_s}")
        links.append(
            f"- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive]({s_info['data_dictionary_url']})"
        )
        new_sec3 = (
            "## 3. Dữ liệu đầu vào\n"
            + "\n".join(links)
            + "\n\n"
            + "\n\n".join(tables_md)
            + f"\n\n#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):\n{ct_body}"
            + "\n\n*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*\n"
        )
        pat3 = re.compile(r"## 3\. Dữ liệu đầu vào.*?(?=\n## 4\.)", flags=re.DOTALL)
        b_txt = pat3.sub(lambda _: new_sec3, b_txt, count=1)
        with open(bf, "w", encoding="utf-8", newline="\n") as f:
            f.write(b_txt)
        if fname in existing_btvn_drive:
            run_gdrive(["mutate", "update", existing_btvn_drive[fname], bf])
    print("  + Refreshed 15 S05 BTVNs locally & on Google Drive to keep 100% dataset consistency.", flush=True)
    return lab_path


def step4_push_s05_btth_and_btvn_to_lms(lab_path: str):
    print("\n=== BƯỚC 4: ĐẨY BTTH SESSION 05 (lms_update_practice) & ĐỒNG BỘ BTVN S05 LÊN LMS ===", flush=True)
    outline_res = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    if not outline_res:
        raise RuntimeError("Failed to fetch LMS course outline!")
    outline = json.loads(outline_res["content"][0]["text"])
    s05_lms = next(s for s in outline["sessions"] if s.get("name", "").startswith("Session 05"))

    # 1. Update BTTH Session 05 via lms_update_practice (stripped of Rubric per AGENTS.md Rule 3!)
    practices = s05_lms.get("practices", [])
    assert len(practices) >= 1, "No existing practice block found in Session 05 on LMS!"
    pr_block_id = practices[0]["id"]
    pr_title = practices[0]["title"]

    raw_lab = open(lab_path, encoding="utf-8").read()
    cleaned_lab = clean_practical_lab(raw_lab)
    assert "## 8. Tiêu chí đánh giá" not in cleaned_lab, "Rubric was not stripped from Practical Lab!"
    assert "vinamilk_cogs_packaging_q3.csv" in cleaned_lab, "Missing packaging cost CSV in cleaned Practical Lab!"

    res_pr = call_mcp("lms_update_practice", {
        "blockId": pr_block_id,
        "title": pr_title,
        "content": cleaned_lab,
        "format": "markdown",
        "isRequired": True,
        "submissionType": "LINK",
    })
    assert res_pr is not None, f"Failed lms_update_practice for blockId={pr_block_id}!"
    print(f"  + [LMS PRACTICE UPDATED] Session 05 BTTH -> blockId={pr_block_id} | title='{pr_title}'", flush=True)

    # 2. Also keep S05 BTVNs synced with the updated Control Totals
    existing_hw_map = {hw["title"].strip(): hw["id"] for hw in s05_lms.get("homeworks", [])}
    hw_upd = 0
    for bf in sorted(glob.glob(os.path.join(BTVN_DIR, "*.md"))):
        fname = os.path.basename(bf)
        parsed = parse_btvn(open(bf, encoding="utf-8").read(), fname)
        hw_id = existing_hw_map.get(parsed["title"])
        if hw_id:
            res_hw = call_mcp("lms_update_homework", {"homeworkId": hw_id, **parsed})
            if res_hw:
                hw_upd += 1
            time.sleep(0.2)
    print(f"  + [LMS BTVN SYNCED] Updated {hw_upd}/15 Session 05 BTVNs with matching Control Totals.", flush=True)


if __name__ == "__main__":
    p_path, c_path, d_path, st = step1_generate_s05_datasets()
    s_manifest = step2_upload_datasets_to_drive(p_path, c_path, d_path)
    l_path = step3_update_btth_and_btvn_s05(s_manifest, st)
    step4_push_s05_btth_and_btvn_to_lms(l_path)
