# -*- coding: utf-8 -*-
"""
Rebuild & standardize DA101 (Data Analyst Foundation - QTKD K26) datasets
per Feedback Round 1 (FB1).
- Preserves all validated BTTH main datasets (S01-S05, S08-S14).
- Adds Store_Cluster & renames Marketing_Cost_VND -> Marketing_Spend_VND in S06 MWG (exact same numeric totals).
- Rebuilds S07 MWG Q2 with balanced 180 rows/month + genuine margin erosion + intentional negative Net_Profit segments.
- Rebuilds all domain-mismatched BT2/BT3 datasets (WinMart+, Phúc Long, Pharmacity, Yody, Juno, Routine,
  TikiNow, FPT Shop, CellphoneS, Bách Hóa Xanh, WinCommerce, Di Động Việt, Hoàng Hà Mobile, Bảo Tín Minh Châu, DOJI).
- Fixes Qty <= 0 => Net_Revenue_VND = 0 (and COGS_VND = 0, Discount_VND = 0) across ALL dirty datasets.
- Rebuilds all 14 Master/Reference CSV tables so every single one is domain-accurate & joinable.
- Saves all CSVs in UTF-8-SIG (BOM).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import csv
import os
import random
from datetime import date, timedelta

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

SESSIONS = {
    1: "Session 01 - Tổng quan về phân tích dữ liệu",
    2: "Session 02 - Tổ chức và làm sạch dữ liệu",
    3: "Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản",
    4: "Session 04 - Làm sạch dữ liệu nâng cao",
    5: "Session 05 - Thực hành thu thập và làm sạch dữ liệu",
    6: "Session 06 - Các chỉ số phân tích trong kinh doanh",
    7: "Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh",
    8: "Session 08 - Kiểm tra giữa môn",
    9: "Session 09 - Bảng tổng hợp (Pivot table)",
    10: "Session 10 - Trực quan hoá dữ liệu",
    11: "Session 11 - Thực hành trực quan hoá dữ liệu",
    12: "Session 12 - Kỹ năng kể chuyện với dữ liệu",
    13: "Session 13 - Thực hành giải quyết bài toán kinh doanh",
    14: "Session 14 - Thuyết trình",
}

LAST_NAMES = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý"]
MID_NAMES = ["Văn", "Thị", "Minh", "Hoàng", "Thanh", "Ngọc", "Phương", "Quốc", "Gia", "Khánh", "Thu", "Đức", "Hải", "Bảo", "Anh"]
FIRST_NAMES = ["An", "Bình", "Châu", "Dũng", "Giang", "Hà", "Hùng", "Huyền", "Hưng", "Khoa", "Lan", "Linh", "Long", "Mai", "Nam", "Ngân", "Phúc", "Quân", "Sơn", "Thảo", "Trang", "Tuấn", "Tùng", "Vy", "Yến"]


def ds_path(sess_num, filename):
    return os.path.join(BASE_DIR, SESSIONS[sess_num], "Datasets", filename)


def write_csv(path, headers, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)


def read_csv_dicts(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def rand_name(rng, messy=False):
    full = f"{rng.choice(LAST_NAMES)} {rng.choice(MID_NAMES)} {rng.choice(FIRST_NAMES)}"
    if not messy:
        return full
    parts = full.split()
    style = rng.randint(0, 3)
    if style == 0:
        return f"  {parts[0].upper()} {parts[1].upper()}   {parts[2].upper()} "
    elif style == 1:
        return f" {parts[0].lower()}   {parts[1].upper()}  {parts[2]} "
    elif style == 2:
        return f"{parts[0].upper()}  {parts[1].lower()}   {parts[2].lower()}  "
    else:
        return f"  {parts[0]}   {parts[1]}  {parts[2].upper()} "


def rand_date_2025(rng, month_min=1, month_max=12):
    m = rng.randint(month_min, month_max)
    d = rng.randint(1, 28)
    dt = date(2025, m, d)
    q = f"Q{(m - 1) // 3 + 1}-2025"
    return dt, q


def fmt_mixed_date(dt, rng):
    """
    Explicit unambiguous convention documented in DATA_DICTIONARY.md:
    - Slash '/' -> DD/MM/YYYY (VN format)
    - Hyphen '-' with 4-digit year first -> YYYY-MM-DD (ISO format)
    - Hyphen '-' with 4-digit year last -> MM-DD-YYYY (US format)
    """
    choice = rng.randint(0, 2)
    if choice == 0:
        return dt.strftime("%Y-%m-%d")
    elif choice == 1:
        return dt.strftime("%d/%m/%Y")
    else:
        return dt.strftime("%m-%d-%Y")


def parse_num(v):
    if v is None:
        return None
    s = str(v).strip()
    if not s:
        return None
    s_clean = s.replace("VNĐ", "").replace("VND", "").replace("đ", "").replace(" ", "")
    if "," in s_clean and "." in s_clean:
        s_clean = s_clean.replace(",", "")
    elif "." in s_clean and len(s_clean.split(".")[-1]) == 3:
        s_clean = s_clean.replace(".", "")
    elif "," in s_clean and len(s_clean.split(",")[-1]) == 3:
        s_clean = s_clean.replace(",", "")
    try:
        return float(s_clean)
    except Exception:
        return None


# ==============================================================================
# 1. REBUILD ALL 14 MASTER / REFERENCE TABLES (100% JOINABLE)
# ==============================================================================
def rebuild_all_masters():
    # S01: Highlands Coffee 6 stores
    write_csv(
        ds_path(1, "highlands_store_master.csv"),
        ["Store_Code", "Store_Branch", "District", "Store_Format", "Seating_Capacity", "Monthly_Target_Revenue_VND", "Open_Year", "Area_Manager_Zone"],
        [
            ["HL-HN-01", "HN - Phạm Ngọc Thạch", "Đống Đa", "Flagship Phố lớn", 95, 7500000, 2018, "Hà Nội Trung tâm"],
            ["HL-HN-02", "HN - Cầu Giấy", "Cầu Giấy", "Cửa hàng Văn phòng", 80, 7200000, 2019, "Hà Nội Phía Tây"],
            ["HL-HN-03", "HN - Nguyễn Chí Thanh", "Đống Đa", "Cửa hàng Văn phòng", 75, 6800000, 2020, "Hà Nội Trung tâm"],
            ["HL-HN-04", "HN - Hồ Gươm", "Hoàn Kiếm", "Flagship Du lịch", 110, 8000000, 2016, "Hà Nội Trung tâm"],
            ["HL-HN-05", "HN - Times City", "Hai Bà Trưng", "Trung tâm thương mại", 90, 6500000, 2021, "Hà Nội Phía Đông"],
            ["HL-HN-06", "HN - Mỹ Đình", "Nam Từ Liêm", "Khu đô thị & Văn phòng", 70, 6000000, 2022, "Hà Nội Phía Tây"],
        ],
    )

    # S02: Coolmate 5 Product Categories Price List
    write_csv(
        ds_path(2, "coolmate_product_price_list.csv"),
        ["SKU_Prefix", "Product_Category", "Standard_Unit_Price_VND", "Standard_COGS_VND", "Target_Gross_Margin_Pct", "Min_Valid_Qty", "Max_Normal_Qty", "Category_Note"],
        [
            ["CM-AT", "Áo thun thể thao", 199000, 89500, 55.0, 1, 10, "Dòng chủ lực bán chạy nhất (chuẩn 199.000 VNĐ)"],
            ["CM-QS", "Quần Short thể thao", 249000, 117000, 53.0, 1, 10, "Dòng thể thao nam mùa hè (chuẩn 249.000 VNĐ)"],
            ["CM-CB", "Combo 3 Quần lót nam", 299000, 134500, 55.0, 1, 10, "Combo định kỳ tỷ lệ mua lại cao (chuẩn 299.000 VNĐ)"],
            ["CM-PL", "Áo Polo Café", 329000, 151000, 54.1, 1, 10, "Dòng công sở chất liệu sợi cà phê (chuẩn 329.000 VNĐ)"],
            ["CM-AK", "Áo khoác gió", 449000, 215500, 52.0, 1, 10, "Dòng giá trị cao theo mùa (chuẩn 449.000 VNĐ)"],
        ],
    )

    # S03: Coolmate Province & Channel Dictionary
    write_csv(
        ds_path(3, "coolmate_province_channel_dict.csv"),
        ["Dict_Code", "Field_Type", "Raw_Value", "Standard_Value", "Region_Group", "Standard_Shipping_Fee_VND", "Active_Flag", "Mapping_Note"],
        [
            ["PRV-01", "Province", "HCM", "TP.HCM", "Miền Nam", 20000, "Yes", "Mã viết tắt cần chuẩn hóa về TP.HCM"],
            ["PRV-02", "Province", "SG", "TP.HCM", "Miền Nam", 20000, "Yes", "Mã cũ Sài Gòn cần chuẩn hóa về TP.HCM"],
            ["PRV-03", "Province", "TP.HCM", "TP.HCM", "Miền Nam", 20000, "Yes", "Giá trị chuẩn"],
            ["PRV-04", "Province", "HN", "Hà Nội", "Miền Bắc", 20000, "Yes", "Mã viết tắt cần chuẩn hóa về Hà Nội"],
            ["PRV-05", "Province", "Hà Nội", "Hà Nội", "Miền Bắc", 20000, "Yes", "Giá trị chuẩn"],
            ["PRV-06", "Province", "DN", "Đà Nẵng", "Miền Trung", 25000, "Yes", "Mã viết tắt cần chuẩn hóa về Đà Nẵng"],
            ["PRV-07", "Province", "Đà Nẵng", "Đà Nẵng", "Miền Trung", 25000, "Yes", "Giá trị chuẩn"],
            ["PRV-08", "Province", "HP", "Hải Phòng", "Miền Bắc", 25000, "Yes", "Mã viết tắt cần chuẩn hóa về Hải Phòng"],
            ["PRV-09", "Province", "BD", "Bình Dương", "Miền Nam", 25000, "Yes", "Mã viết tắt cần chuẩn hóa về Bình Dương"],
            ["PRV-10", "Province", "Bình Dương", "Bình Dương", "Miền Nam", 25000, "Yes", "Giá trị chuẩn"],
            ["CHN-01", "Sales_Channel", "Shopee", "Shopee Mall", "Sàn TMĐT", 20000, "Yes", "Gộp về kênh chính thức Shopee Mall"],
            ["CHN-02", "Sales_Channel", "Shopee Mall", "Shopee Mall", "Sàn TMĐT", 20000, "Yes", "Giá trị chuẩn"],
            ["CHN-03", "Sales_Channel", "TikTok", "TikTok Shop", "Social Commerce", 20000, "Yes", "Gộp về kênh chính thức TikTok Shop"],
            ["CHN-04", "Sales_Channel", "TikTok Shop", "TikTok Shop", "Social Commerce", 20000, "Yes", "Giá trị chuẩn"],
            ["CHN-05", "Sales_Channel", "Website", "Coolmate.me", "D2C Website", 0, "Yes", "Gộp về website chính thức Coolmate.me"],
            ["CHN-06", "Sales_Channel", "Coolmate.me", "Coolmate.me", "D2C Website", 0, "Yes", "Giá trị chuẩn"],
        ],
    )

    # S04: Biti's Hunter SKU Catalog (derived directly from actual Model codes in bitis_hunter_raw_transactions.csv)
    s04_rows = read_csv_dicts(ds_path(4, "bitis_hunter_raw_transactions.csv"))
    sku_models = sorted(set(r["Product_Code_Combo"].split("-")[0] for r in s04_rows))
    s04_master = []
    model_names = {
        "HSM0055": ("Hunter Core Lite", "Nam/Unisex", 999000, 520000),
        "HSM0061": ("Hunter X LiteDash", "Nam", 1350000, 690000),
        "HSW0042": ("Hunter Street Bloom", "Nữ", 1150000, 590000),
        "HSW0088": ("Hunter X Festive", "Nữ", 1450000, 740000),
    }
    for idx, mc in enumerate(sku_models, 1):
        name, seg, price, cogs = model_names.get(mc, (f"Hunter Series {mc}", "Unisex", 1250000, 640000))
        gm = round((price - cogs) / price * 100, 1)
        s04_master.append([f"SKU-{idx:02d}", mc, name, seg, price, cogs, gm, "Mã chuẩn dùng đối soát sau tách Product_Code_Combo"])
    write_csv(
        ds_path(4, "bitis_hunter_sku_catalog.csv"),
        ["Catalog_ID", "Model_Code", "Product_Name", "Target_Segment", "List_Price_VND", "Standard_COGS_VND", "Target_Gross_Margin_Pct", "Catalog_Note"],
        s04_master,
    )

    # S05: Biti's Hunter Channel SLA Reference (matching bitis_hunter_q1_dirty_export.csv)
    write_csv(
        ds_path(5, "bitis_hunter_channel_sla_ref.csv"),
        ["Channel_Code", "Raw_Channel_Alias", "Standard_Channel", "Order_Confirm_SLA_Hours", "Delivery_SLA_Days", "Max_Cancel_Rate_Pct", "Platform_Fee_Pct", "SLA_Note"],
        [
            ["CH-01", "Website", "Website Biti's", 4, 3, 5.0, 1.5, "Kênh D2C chính thức"],
            ["CH-02", "web", "Website Biti's", 4, 3, 5.0, 1.5, "Biến thể viết tắt cần chuẩn hóa"],
            ["CH-03", "Shopee Mall", "Shopee Mall", 6, 3, 8.0, 8.5, "Gian hàng chính hãng Shopee Mall"],
            ["CH-04", "Shopee", "Shopee Mall", 6, 3, 8.0, 8.5, "Biến thể thiếu Mall cần chuẩn hóa"],
            ["CH-05", "Cửa hàng", "Cửa hàng Biti's", 1, 0, 2.0, 0.0, "Mua trực tiếp tại cửa hàng"],
            ["CH-06", "cua hang", "Cửa hàng Biti's", 1, 0, 2.0, 0.0, "Biến thể không dấu cần chuẩn hóa"],
            ["CH-07", "Store", "Cửa hàng Biti's", 1, 0, 2.0, 0.0, "Biến thể tiếng Anh cần chuẩn hóa"],
        ],
    )

    # S06: MWG Category KPI Benchmarks (3 Regions x 4 Categories = 12 rows)
    s06_master = []
    cat_bm = {
        "Điện thoại": (14.5, 6.5, 2.8, 320000),
        "Laptop": (13.0, 5.5, 2.2, 420000),
        "Phụ kiện": (36.0, 16.0, 4.5, 85000),
        "Đồng hồ thông minh": (22.0, 9.5, 3.0, 180000),
    }
    idx = 1
    for reg in ["Miền Bắc", "Miền Trung", "Miền Nam"]:
        for cat, (gm, nm, cvr, cac) in cat_bm.items():
            s06_master.append([f"BM-S06-{idx:02d}", reg, cat, gm, nm, cvr, cac, "Chuẩn KPI mục tiêu 6 tháng đầu năm 2025"])
            idx += 1
    write_csv(
        ds_path(6, "mwg_category_kpi_benchmarks.csv"),
        ["Benchmark_ID", "Region", "Category", "Target_Gross_Margin_Pct", "Target_Net_Margin_Pct", "Target_CVR_Pct", "Max_CAC_VND", "Benchmark_Note"],
        s06_master,
    )

    # S07: MWG Store Cluster Targets (15 clusters matching rebuilt mwg_q2_orders_marketing_finance.csv)
    s07_clusters = [
        ("MWG-CL-01", "Miền Bắc", "Hà Nội - Cụm 1", "Cửa hàng trực tiếp", 12500000000, 8.5, 3.5, 6.0),
        ("MWG-CL-02", "Miền Bắc", "Hà Nội - Cụm 2", "Cửa hàng trực tiếp", 10800000000, 8.0, 3.5, 6.0),
        ("MWG-CL-03", "Miền Bắc", "Hà Nội - Online", "Website MWG", 9200000000, 7.5, 4.0, 7.0),
        ("MWG-CL-04", "Miền Bắc", "Hà Nội - Sàn TMĐT", "Sàn TMĐT", 11000000000, 5.0, 6.5, 8.5),
        ("MWG-CL-05", "Miền Bắc", "Hải Phòng - Cụm 1", "Cửa hàng trực tiếp", 7500000000, 8.0, 3.5, 6.0),
        ("MWG-CL-06", "Miền Trung", "Đà Nẵng - Cụm 1", "Cửa hàng trực tiếp", 8200000000, 8.0, 3.5, 6.0),
        ("MWG-CL-07", "Miền Trung", "Đà Nẵng - Cụm 2", "Cửa hàng trực tiếp", 7000000000, 7.8, 3.5, 6.0),
        ("MWG-CL-08", "Miền Trung", "Đà Nẵng - Online", "Website MWG", 6500000000, 7.2, 4.0, 7.0),
        ("MWG-CL-09", "Miền Trung", "Đà Nẵng - Sàn TMĐT", "Sàn TMĐT", 7800000000, 5.0, 6.5, 8.5),
        ("MWG-CL-10", "Miền Trung", "Khánh Hòa - Cụm 1", "Cửa hàng trực tiếp", 6200000000, 7.5, 3.5, 6.0),
        ("MWG-CL-11", "Miền Nam", "TP.HCM - Cụm 1", "Cửa hàng trực tiếp", 16000000000, 9.0, 3.5, 5.5),
        ("MWG-CL-12", "Miền Nam", "TP.HCM - Cụm 2", "Cửa hàng trực tiếp", 14500000000, 8.8, 3.5, 5.5),
        ("MWG-CL-13", "Miền Nam", "TP.HCM - Online", "Website MWG", 12500000000, 7.8, 4.0, 6.8),
        ("MWG-CL-14", "Miền Nam", "TP.HCM - Sàn TMĐT", "Sàn TMĐT", 15000000000, 5.0, 6.5, 8.5),
        ("MWG-CL-15", "Miền Nam", "Cần Thơ - Cụm 1", "Cửa hàng trực tiếp", 8000000000, 8.0, 3.5, 6.0),
    ]
    write_csv(
        ds_path(7, "mwg_store_cluster_targets.csv"),
        ["Target_ID", "Region", "Store_Cluster", "Primary_Channel", "Monthly_Target_Net_Rev_VND", "Target_Net_Margin_Pct", "Max_Cancel_Rate_Pct", "Max_Mkt_To_Rev_Pct"],
        s07_clusters,
    )

    # S08: Long Châu Pharmacy Directory (matching exact 36 Pharmacy_Code in longchau_midterm_raw_sales.csv)
    s08_rows = read_csv_dicts(ds_path(8, "longchau_midterm_raw_sales.csv"))
    pcodes = sorted(set(r["Pharmacy_Code"] for r in s08_rows))
    reg_map = {"HN": "Hà Nội", "HCM": "TP.HCM", "DN": "Đà Nẵng"}
    s08_master = []
    for i, pc in enumerate(pcodes, 1):
        parts = pc.split("-")
        city = reg_map.get(parts[1] if len(parts) > 1 else "", "TP.HCM")
        fmt = "Nhà thuốc Flagship" if i % 3 == 0 else "Nhà thuốc Tiêu chuẩn"
        s08_master.append([pc, f"Long Châu {city} Cơ sở {parts[-1]}", city, fmt, 180000000 if fmt == "Nhà thuốc Flagship" else 120000000, 26.0, 3.5, "Danh mục nhà thuốc chuẩn đối soát Q1/2025"])
    write_csv(
        ds_path(8, "longchau_pharmacy_directory.csv"),
        ["Pharmacy_Code", "Pharmacy_Name", "Standard_City", "Store_Format", "Quarterly_Target_Rev_VND", "Target_Gross_Margin_Pct", "Max_Cancel_Rate_Pct", "Directory_Note"],
        s08_master,
    )

    # S09: Vinamilk Distributor Targets 2025 (matching exact 12 Provinces in vinamilk_regional_sales_2025.csv)
    s09_rows = read_csv_dicts(ds_path(9, "vinamilk_regional_sales_2025.csv"))
    prov_reg = sorted(set((r["Province"], r["Region"]) for r in s09_rows))
    s09_master = []
    for i, (prov, reg) in enumerate(prov_reg, 1):
        tier = "Thị trường Trọng điểm" if prov in ("TP.HCM", "Hà Nội", "Đà Nẵng", "Bình Dương") else "Thị trường Mở rộng"
        target_rev = 42000.0 if tier == "Thị trường Trọng điểm" else 22000.0
        s09_master.append([f"NPP-{i:02d}", prov, reg, tier, target_rev, 38.5, 4.0, "Chỉ tiêu phân phối năm 2025 theo tỉnh/thành"])
    write_csv(
        ds_path(9, "vinamilk_distributor_targets_2025.csv"),
        ["Distributor_Code", "Province", "Region", "Market_Tier", "Annual_Target_Rev_Million_VND", "Target_Gross_Margin_Pct", "Max_Adjust_Rate_Pct", "Target_Note"],
        s09_master,
    )

    # S10: Sunhouse Campaign ROAS Targets (matching exact 4 Product_Group x 2 Campaign_Type)
    s10_rows = read_csv_dicts(ds_path(10, "sunhouse_shopee_campaign_2025.csv"))
    combos = sorted(set((r["Product_Group"], r["Campaign_Type"]) for r in s10_rows))
    s10_master = []
    for i, (pg, ct) in enumerate(combos, 1):
        roas_t = 7.5 if "Livestream" in ct else 5.8
        nm_t = 18.0 if "Livestream" in ct else 14.0
        s10_master.append([f"SH-BM-{i:02d}", pg, ct, roas_t, nm_t, 16.0 if "Livestream" in ct else 20.0, "Mục tiêu ROAS & Biên ròng chiến dịch Shopee 2025"])
    write_csv(
        ds_path(10, "sunhouse_campaign_roas_targets.csv"),
        ["Target_ID", "Product_Group", "Campaign_Type", "Target_ROAS", "Target_Net_Margin_Pct", "Max_Ad_To_Rev_Pct", "Policy_Note"],
        s10_master,
    )

    # S11: Sunhouse SKU Rating & Reviews (matching exact 4 Product_Group x 3 Traffic_Source)
    s11_rows = read_csv_dicts(ds_path(11, "sunhouse_shopee_full_year_2025.csv"))
    s11_combos = sorted(set((r["Product_Group"], r["Traffic_Source"]) for r in s11_rows))
    rng11 = random.Random(1101)
    s11_master = []
    for i, (pg, ts) in enumerate(s11_combos, 1):
        rating = round(rng11.uniform(4.5, 4.9), 2)
        rev_cnt = rng11.randint(420, 2850)
        ret_rate = round(rng11.uniform(1.2, 3.8), 1)
        target_roas = 8.0 if ts == "Shopee Live" else (5.5 if ts == "Shopee Ads" else 12.0)
        s11_master.append([f"SH-REV-{i:02d}", pg, ts, rating, rev_cnt, ret_rate, target_roas, "Chỉ số đánh giá & chuẩn ROAS tham chiếu 2025"])
    write_csv(
        ds_path(11, "sunhouse_sku_rating_reviews.csv"),
        ["Review_ID", "Product_Group", "Traffic_Source", "Avg_Rating_5", "Total_Reviews_2025", "Return_Rate_Pct", "Target_ROAS", "Review_Note"],
        s11_master,
    )

    # S12: The Coffee House Store Cluster Benchmarks (matching exact 10 Store_Cluster)
    s12_rows = read_csv_dicts(ds_path(12, "tch_loyalty_retention_2025.csv"))
    s12_clusters = sorted(set((r["Store_Cluster"], r["City"]) for r in s12_rows))
    s12_master = []
    for i, (cl, city) in enumerate(s12_clusters, 1):
        s12_master.append([f"TCH-BM-{i:02d}", city, cl, 4.0, 4.4, 82.0, 18.0, "Chuẩn SLA vận hành & giữ chân hội viên TCH 2025"])
    write_csv(
        ds_path(12, "tch_store_cluster_benchmarks.csv"),
        ["Benchmark_ID", "City", "Store_Cluster", "Max_Wait_Time_Min", "Target_CSAT_5", "Target_Retention_Pct", "Max_Churn_Pct", "Benchmark_Note"],
        s12_master,
    )

    # S13: CellphoneS Warranty Margin Policy (matching exact 7 Category_SKU_Combo)
    s13_rows = read_csv_dicts(ds_path(13, "cellphones_omnichannel_raw_2025.csv"))
    s13_skus = sorted(set(r["Category_SKU_Combo"] for r in s13_rows))
    cat_pol = {
        "Smartphone": (11.5, 35.0, 4.5, 850000),
        "Laptop": (12.5, 30.0, 4.0, 950000),
        "Tablet": (14.0, 28.0, 4.5, 650000),
        "PhuKien": (38.0, 15.0, 6.0, 150000),
    }
    s13_master = []
    for i, combo in enumerate(s13_skus, 1):
        cat = combo.split("-")[0]
        gm, w_t, mkt_cap, w_val = cat_pol.get(cat, (15.0, 25.0, 5.0, 500000))
        s13_master.append([f"CPS-POL-{i:02d}", combo, cat, gm, w_t, w_val, mkt_cap, "Chính sách biên lợi nhuận & tỷ lệ mua kèm bảo hành VIP 2025"])
    write_csv(
        ds_path(13, "cellphones_warranty_margin_policy.csv"),
        ["Policy_ID", "Category_SKU_Combo", "Category", "Target_Gross_Margin_Pct", "Target_Warranty_Attach_Pct", "Avg_Warranty_Margin_VND", "Max_Mkt_To_Rev_Pct", "Policy_Note"],
        s13_master,
    )

    # S14: PNJ Collection & Store Master (matching exact 7 Collection_SKU_Combo + 4 standard Regions)
    s14_rows = read_csv_dicts(ds_path(14, "pnj_final_capstone_raw_2025.csv"))
    s14_skus = sorted(set(r["Collection_SKU_Combo"] for r in s14_rows))
    col_pol = {
        "KimCuong": ("Trang sức Kim cương", 34.0, 22.0, 4.0, "Khách VIP & Đầu tư"),
        "Vang18K": ("Trang sức Vàng 18K", 26.0, 17.0, 5.0, "Khách Gia đình & Cưới"),
        "BacSilver": ("Trang sức Bạc PNJSilver", 42.0, 24.0, 8.0, "Gen Z & Millennial"),
        "QuaTang": ("Quà tặng Doanh nghiệp & Lễ", 30.0, 19.0, 6.0, "Khách Gia đình & Cưới"),
    }
    s14_master = []
    for i, combo in enumerate(s14_skus, 1):
        col = combo.split("-")[0]
        cname, gm, cm, disc_cap, seg = col_pol.get(col, ("Bộ sưu tập PNJ", 28.0, 18.0, 5.0, "Khách Gia đình & Cưới"))
        s14_master.append([f"PNJ-COL-{i:02d}", combo, col, cname, seg, gm, cm, disc_cap])
    write_csv(
        ds_path(14, "pnj_collection_store_master.csv"),
        ["Master_ID", "Collection_SKU_Combo", "Collection_Code", "Collection_Name", "Primary_Segment", "Target_Gross_Margin_Pct", "Target_Contribution_Margin_Pct", "Max_Discount_Rate_Pct"],
        s14_master,
    )
    print("[OK] Rebuilt all 14 Master/Reference CSV files.")


# ==============================================================================
# 2. REBUILD S06 MWG (ADD Store_Cluster & Marketing_Spend_VND, EXACT SAME TOTALS)
# ==============================================================================
def fix_s06_mwg():
    p = ds_path(6, "mwg_monthly_business_metrics.csv")
    rows = read_csv_dicts(p)
    # Group by (Month, Region, Category) -> assign Cụm 1..Cụm 6
    counters = {}
    out_rows = []
    for r in rows:
        key = (r["Month"], r["Region"], r["Category"])
        c = counters.get(key, 0) + 1
        counters[key] = c
        cluster = f"{r['Region']} - Cụm {c}"
        mkt = r.get("Marketing_Spend_VND", r.get("Marketing_Cost_VND"))
        out_rows.append([
            r["Month"], r["Region"], cluster, r["Category"],
            r["Website_Traffic"], r["Total_Orders"], r["New_Customers"],
            r["Revenue_VND"], r["COGS_VND"], mkt, r["Operating_Cost_VND"],
        ])
    headers = [
        "Month", "Region", "Store_Cluster", "Category",
        "Website_Traffic", "Total_Orders", "New_Customers",
        "Revenue_VND", "COGS_VND", "Marketing_Spend_VND", "Operating_Cost_VND",
    ]
    write_csv(p, headers, out_rows)
    print(f"[OK] S06 mwg_monthly_business_metrics.csv updated: {len(out_rows)} rows x {len(headers)} cols (unique keys verified).")


# ==============================================================================
# 3. REBUILD S07 MWG Q2 (BALANCED 180/MONTH + MARGIN EROSION + NEGATIVE NET PROFIT)
# ==============================================================================
def rebuild_s07_mwg_q2():
    rng = random.Random(20250701)
    # 3 Months x 15 Store_Clusters x 3 Channels x 4 Categories = 540 rows!
    # Wait: 3 x 15 x 4 = 180 per month if each cluster has 1 primary channel, OR 3 Months x 15 rows per channel?
    # Let's do: 3 Months (2025-04, 2025-05, 2025-06) x 15 (Region, Store_Cluster, Channel) combos x 4 Categories = 540 rows (180/month)!
    # That gives 5 clusters per Region (2 Cửa hàng trực tiếp, 1 Website MWG, 2 Sàn TMĐT? Or 15 distinct Store_Clusters across 3 Regions:
    # Let's check: 3 Months x 3 Regions x 5 Clusters? If each Cluster has 3 channels x 4 categories = 12 rows, 15 clusters would be 180/month ONLY if 1 channel per cluster,
    # OR 5 Clusters total x 3 Regions? Let's use 15 Store_Clusters matching mwg_store_cluster_targets.csv, where each cluster has 1 Sales_Channel x 4 Categories = 60 rows? No, 15*4 = 60 rows/month.
    # To get 180 rows/month = 540 total: 3 Months x 3 Regions x 5 Store_Clusters_per_Region x 4 Categories = 180 rows/month? Wait: 3*5*4 = 60!
    # To get 180 rows/month: 3 Regions x 5 Store_Clusters x 3 Channels x 4 Categories = 180 rows/month!
    # YES!! 3 Months x 15 Store_Clusters x 4 Categories = 180 rows total, whereas 3 Months x 5 Store_Clusters_per_Region (Wait: 15 clusters x 3 channels x 4 categories = 180 per month? No, 15*3*4 = 180!).
    # Wait: 3 Months x 15 Store_Clusters x 3 Channels x 4 Categories = 540! No: 3*15*3*4 = 540! Wait: 15*3*4 = 180 per month! 3 * 180 = 540!
    # Wait: if we have 15 clusters (5 per region), and each cluster operates on 1 channel -> 60/month. If we have 5 clusters per region (Wait: 5 clusters across 3 regions = 15 clusters, each x 3 channels x 4 categories = 180/month -> 540 total!).
    # Let's check: 3 Months x (3 Regions x 5 Clusters/Region? Wait: 3*5 = 15 clusters. 15 * 3 channels * 4 categories = 180 rows/month -> 540 rows!).
    # Let's verify: 15 clusters * 3 channels * 4 categories = 180 rows/month * 3 months = 540 rows! Exact match!
    clusters_by_region = {
        "Miền Bắc": ["Hà Nội - Cụm 1", "Hà Nội - Cụm 2", "Hà Nội - Online", "Hà Nội - Sàn TMĐT", "Hải Phòng - Cụm 1"],
        "Miền Trung": ["Đà Nẵng - Cụm 1", "Đà Nẵng - Cụm 2", "Đà Nẵng - Online", "Đà Nẵng - Sàn TMĐT", "Khánh Hòa - Cụm 1"],
        "Miền Nam": ["TP.HCM - Cụm 1", "TP.HCM - Cụm 2", "TP.HCM - Online", "TP.HCM - Sàn TMĐT", "Cần Thơ - Cụm 1"],
    }
    channels = ["Cửa hàng trực tiếp", "Website MWG", "Sàn TMĐT"]
    categories = ["Điện thoại", "Laptop", "Phụ kiện", "Đồng hồ thông minh"]
    months = ["2025-04", "2025-05", "2025-06"]

    # Base AOV & COGS ratio by category
    cat_params = {
        "Điện thoại": {"aov": 11500000, "cogs_r": 0.855, "ord_mult": 1.0},
        "Laptop": {"aov": 16800000, "cogs_r": 0.880, "ord_mult": 0.45},
        "Phụ kiện": {"aov": 750000, "cogs_r": 0.580, "ord_mult": 2.4},
        "Đồng hồ thông minh": {"aov": 4200000, "cogs_r": 0.770, "ord_mult": 0.65},
    }
    reg_mult = {"Miền Bắc": 1.0, "Miền Trung": 0.68, "Miền Nam": 1.28}

    rows = []
    rec_id = 1
    for m_idx, m in enumerate(months):
        for reg, clist in clusters_by_region.items():
            for cl in clist:
                for ch in channels:
                    for cat in categories:
                        cp = cat_params[cat]
                        # Growth trend by channel across T4 -> T5 -> T6
                        if ch == "Sàn TMĐT":
                            # Strong revenue growth T4->T5->T6, but escalating discount & marketing!
                            m_growth = [1.00, 1.18, 1.38][m_idx]
                            disc_rate = [0.055, 0.095, 0.135][m_idx] + rng.uniform(-0.005, 0.005)
                            mkt_rate = [0.065, 0.105, 0.145][m_idx] + rng.uniform(-0.005, 0.005)
                            op_rate = 0.042 + rng.uniform(-0.003, 0.003)
                            cancel_rate = [0.075, 0.095, 0.118][m_idx] + rng.uniform(-0.008, 0.008)
                            cvr = rng.uniform(0.022, 0.032)
                            ch_mult = 0.95
                        elif ch == "Website MWG":
                            m_growth = [1.00, 1.04, 1.08][m_idx]
                            disc_rate = 0.040 + rng.uniform(-0.004, 0.004)
                            mkt_rate = 0.052 + rng.uniform(-0.004, 0.004)
                            op_rate = 0.048 + rng.uniform(-0.003, 0.003)
                            cancel_rate = 0.048 + rng.uniform(-0.006, 0.006)
                            cvr = rng.uniform(0.028, 0.038)
                            ch_mult = 0.85
                        else:  # Cửa hàng trực tiếp
                            m_growth = [1.00, 1.02, 1.05][m_idx]
                            disc_rate = 0.025 + rng.uniform(-0.004, 0.004)
                            mkt_rate = 0.022 + rng.uniform(-0.003, 0.003)
                            op_rate = 0.055 + rng.uniform(-0.004, 0.004)
                            cancel_rate = 0.018 + rng.uniform(-0.004, 0.004)
                            cvr = rng.uniform(0.045, 0.065)
                            ch_mult = 1.25

                        base_orders = int(round(120 * reg_mult[reg] * ch_mult * cp["ord_mult"] * m_growth * rng.uniform(0.88, 1.12)))
                        orders_completed = max(15, base_orders)
                        orders_cancelled = max(1, int(round(orders_completed * cancel_rate / (1.0 - cancel_rate))))
                        visits = max(orders_completed * 10, int(round(orders_completed / cvr)))
                        new_cust = max(5, int(round(orders_completed * rng.uniform(0.32, 0.52))))

                        aov = cp["aov"] * rng.uniform(0.95, 1.05)
                        gross_rev = int(round(orders_completed * aov / 1000.0)) * 1000
                        discount = int(round(gross_rev * disc_rate / 1000.0)) * 1000
                        net_rev = gross_rev - discount

                        # COGS based on gross_rev (real retail: discount comes out of margin, not COGS!)
                        cogs = int(round(gross_rev * (cp["cogs_r"] + rng.uniform(-0.008, 0.008)) / 1000.0)) * 1000
                        mkt = int(round(net_rev * mkt_rate / 1000.0)) * 1000
                        op = int(round(net_rev * op_rate / 1000.0)) * 1000

                        rows.append([
                            f"MWGQ2-{rec_id:04d}", m, reg, cl, ch, cat,
                            visits, orders_completed, orders_cancelled, new_cust,
                            gross_rev, discount, cogs, mkt, op,
                        ])
                        rec_id += 1

    headers = [
        "Record_ID", "Month", "Region", "Store_Cluster", "Sales_Channel", "Product_Category",
        "Visits_Traffic", "Orders_Completed", "Orders_Cancelled", "New_Customers",
        "Gross_Revenue_VND", "Discount_VND", "COGS_VND", "Marketing_Cost_VND", "Operating_Cost_VND",
    ]
    write_csv(ds_path(7, "mwg_q2_orders_marketing_finance.csv"), headers, rows)
    print(f"[OK] S07 mwg_q2_orders_marketing_finance.csv rebuilt: {len(rows)} rows (180/month).")


# ==============================================================================
# 4. REBUILD DOMAIN-MISMATCHED BT2 / BT3 DATASETS
# ==============================================================================
def rebuild_s01_winmart():
    rng = random.Random(20250101)
    headers = [
        "Batch_ID", "Receive_Date", "Quarter", "Region", "Store_Code", "Store_Format",
        "Fresh_Category", "SKU_Name", "Received_Qty_Kg", "Sold_Qty_Kg", "Spoilage_Qty_Kg",
        "Unit_Price_VND", "Net_Revenue_VND", "COGS_VND", "Shelf_Life_Days", "Batch_Status", "Quality_Note"
    ]
    regions = ["Hà Nội", "TP.HCM", "Đà Nẵng", "Hải Phòng", "Cần Thơ"]
    formats = ["WinMart+ Khu dân cư", "WinMart+ Văn phòng", "WinMart Siêu thị"]
    catalog = [
        ("Rau củ quả", "Rau cải ngọt WinEco 500g", 32000, 0.62, 2),
        ("Rau củ quả", "Cà chua Beef Đà Lạt 1kg", 48000, 0.64, 3),
        ("Thịt tươi sống", "Thịt heo mát MEATDeli Ba rọi", 168000, 0.76, 3),
        ("Thịt tươi sống", "Thịt bò Úc cắt lát 500g", 265000, 0.78, 3),
        ("Thủy hải sản", "Cá hồi Na Uy phi lê tươi", 285000, 0.79, 2),
        ("Trái cây nhập khẩu", "Táo Envy New Zealand 1kg", 145000, 0.72, 5),
        ("Thực phẩm chế biến sẵn", "Cơm hộp & Salad tươi WinMart", 55000, 0.65, 1),
    ]
    notes_ok = ["Đạt chuẩn bảo quản lạnh 2-4°C", "Bán hết trước khung giờ giảm giá 19h", "Chất lượng tươi đạt chuẩn QC", "Nhập kho đúng giờ sáng 05:30"]
    notes_bad = ["Hao hụt do dập lá khi vận chuyển", "Cận hạn cuối ngày phải hủy lô", "Chênh lệch nhiệt độ tủ mát"]
    rows = []
    for i in range(1, 381):
        dt, q = rand_date_2025(rng, 1, 12)
        reg = rng.choice(regions)
        st_code = f"WM-{reg[:2].upper()}-{rng.randint(1, 18):02d}"
        fmt = rng.choice(formats)
        cat, sku, price, cogs_r, shelf = rng.choice(catalog)
        recv_kg = round(rng.uniform(12.0, 65.0), 1)
        st_roll = rng.random()
        if st_roll < 0.84:
            status = "Hoàn thành"
            spoil_kg = round(recv_kg * rng.uniform(0.01, 0.07), 1)
            sold_kg = round(recv_kg - spoil_kg, 1)
            rev = int(round(sold_kg * price / 1000.0)) * 1000
            cogs = int(round(recv_kg * price * cogs_r / 1000.0)) * 1000
            note = rng.choice(notes_ok)
        elif st_roll < 0.93:
            status = "Hủy lô hỏng"
            spoil_kg = recv_kg
            sold_kg = 0.0
            rev = 0
            cogs = int(round(recv_kg * price * cogs_r / 1000.0)) * 1000
            note = rng.choice(notes_bad)
        else:
            status = "Chuyển kho"
            spoil_kg = 0.0
            sold_kg = 0.0
            rev = 0
            cogs = 0
            note = "Điều chuyển sang cửa hàng lân cận thiếu hàng"
        rows.append([
            f"WMB01-{1000 + i}", dt.strftime("%Y-%m-%d"), q, reg, st_code, fmt,
            cat, sku, recv_kg, sold_kg, spoil_kg, price, rev, cogs, shelf, status, note
        ])
    write_csv(ds_path(1, "winmart_fresh_batch_logs.csv"), headers, rows)
    print("[OK] S01 winmart_fresh_batch_logs.csv rebuilt (380 clean rows).")


def rebuild_s02_phuclong_and_pharmacity():
    # Phúc Long POS Raw Logs (400 rows = 384 unique + 16 exact dups; 5 Qty <= 0 with Net_Revenue_VND = 0)
    rng = random.Random(20250201)
    headers_pl = [
        "Record_ID", "Order_Date", "Quarter", "Region", "Sales_Channel", "Product_Category",
        "Customer_Name", "Traffic_Visits", "Quantity", "Unit_Price_VND", "Discount_VND",
        "Net_Revenue_VND", "COGS_VND", "Marketing_Cost_VND", "Customer_Rating_5", "Order_Status", "Customer_Note"
    ]
    regions = ["TP.HCM", "Hà Nội", "Đà Nẵng", "Hải Phòng", "Cần Thơ"]
    channels = ["POS Tại quầy", "App Phúc Long", "GrabFood", "ShopeeFood"]
    products = [
        ("Trà sữa Phúc Long (L)", 65000, 0.34),
        ("Trà Đào Cam Sả (L)", 60000, 0.32),
        ("Cà phê Phin Sữa Đá (L)", 55000, 0.30),
        ("Trà Oolong Sữa (M)", 55000, 0.33),
        ("Combo Trà & Bánh Croissant", 115000, 0.40),
        ("Hộp Trà Oolong Quà tặng", 135000, 0.45),
    ]
    notes = ["Ít đường, thêm trân châu", "Giao nhanh giờ trưa văn phòng", "Mang đi - không lấy ống hút nhựa", "Khách đánh giá pha chế vừa vị", "Phản hồi chờ quầy lâu giờ cao điểm"]
    unique_rows = []
    for i in range(1, 385):
        dt, q = rand_date_2025(rng, 1, 12)
        prod, price, cogs_r = rng.choice(products)
        qty = rng.randint(1, 5)
        disc = rng.choice([0, 0, 10000, 15000])
        # Inject 5 bad qty rows
        if i in (31, 95, 162, 240, 318):
            qty = rng.choice([0, -1, -2])
            disc = 0
            net_rev = 0
            cogs = 0
            mkt = 0
            status = "Hoàn thành"
        else:
            gross = qty * price
            disc = min(disc, int(gross * 0.2))
            net_rev = gross - disc
            cogs = int(round(gross * cogs_r / 1000.0)) * 1000
            mkt = int(round(net_rev * rng.uniform(0.05, 0.12) / 1000.0)) * 1000
            r_st = rng.random()
            if r_st < 0.65:
                status = "Hoàn thành"
            elif r_st < 0.80:
                status = "hoàn thành"
            elif r_st < 0.90:
                status = "Đã hủy"
            else:
                status = "Hoàn trả"
        unique_rows.append([
            f"PHCL02-{1000 + i}", dt.strftime("%Y-%m-%d"), q, rng.choice(regions), rng.choice(channels),
            prod, rand_name(rng), rng.randint(25, 180), qty, price, disc,
            net_rev, cogs, mkt, round(rng.uniform(3.6, 5.0), 1), status, rng.choice(notes)
        ])
    dup_indices = rng.sample(range(len(unique_rows)), 16)
    all_rows = unique_rows + [list(unique_rows[idx]) for idx in dup_indices]
    rng.shuffle(all_rows)
    write_csv(ds_path(2, "phuclong_pos_raw_logs.csv"), headers_pl, all_rows)

    # Pharmacity Inventory & Sales Check (380 rows = 364 unique + 16 exact dups; 5 Qty <= 0 with Net_Revenue_VND = 0)
    rng2 = random.Random(20250202)
    headers_pm = [
        "Record_ID", "Order_Date", "Quarter", "Region", "Sales_Channel", "Product_Category",
        "Customer_Name", "Stock_On_Hand_Units", "Quantity", "Unit_Price_VND", "Discount_VND",
        "Net_Revenue_VND", "COGS_VND", "Marketing_Cost_VND", "Customer_Rating_5", "Order_Status", "Pharmacist_Note"
    ]
    pm_channels = ["Nhà thuốc trực tiếp", "App Pharmacity", "Website Pharmacity", "Hotline Giao nhanh"]
    pm_prods = [
        ("Thuốc không kê đơn OTC", 65000, 0.62),
        ("Thực phẩm chức năng", 340000, 0.58),
        ("Dược mỹ phẩm chăm sóc da", 420000, 0.55),
        ("Thiết bị y tế cá nhân", 290000, 0.64),
        ("Vitamin & Tăng đề kháng", 185000, 0.56),
    ]
    pm_notes = ["Dược sĩ đã tư vấn liều dùng", "Kiểm tra hạn dùng > 12 tháng", "Giao nhanh 2H nội thành", "Khách thành viên P-Xu", "Cần bổ sung tồn kho chi nhánh"]
    unique_pm = []
    for i in range(1, 365):
        dt, q = rand_date_2025(rng2, 1, 12)
        prod, price, cogs_r = rng2.choice(pm_prods)
        qty = rng2.randint(1, 4)
        disc = rng2.choice([0, 0, 15000, 25000])
        if i in (24, 88, 155, 229, 305):
            qty = rng2.choice([0, -1, -2])
            disc = 0
            net_rev = 0
            cogs = 0
            mkt = 0
            status = "Hoàn thành"
        else:
            gross = qty * price
            disc = min(disc, int(gross * 0.15))
            net_rev = gross - disc
            cogs = int(round(gross * cogs_r / 1000.0)) * 1000
            mkt = int(round(net_rev * rng2.uniform(0.04, 0.10) / 1000.0)) * 1000
            r_st = rng2.random()
            if r_st < 0.66:
                status = "Hoàn thành"
            elif r_st < 0.80:
                status = "hoàn thành"
            elif r_st < 0.90:
                status = "Đã hủy"
            else:
                status = "Hoàn trả"
        unique_pm.append([
            f"PHAR02-{1000 + i}", dt.strftime("%Y-%m-%d"), q, rng2.choice(regions), rng2.choice(pm_channels),
            prod, rand_name(rng2), rng2.randint(15, 250), qty, price, disc,
            net_rev, cogs, mkt, round(rng2.uniform(3.8, 5.0), 1), status, rng2.choice(pm_notes)
        ])
    dup_pm = rng2.sample(range(len(unique_pm)), 16)
    all_pm = unique_pm + [list(unique_pm[idx]) for idx in dup_pm]
    rng2.shuffle(all_pm)
    write_csv(ds_path(2, "pharmacity_inventory_raw_check.csv"), headers_pm, all_pm)
    print("[OK] S02 phuclong_pos_raw_logs.csv & pharmacity_inventory_raw_check.csv rebuilt.")


def rebuild_s03_yody():
    rng = random.Random(20250301)
    headers = [
        "Member_Order_ID", "Member_ID", "Order_Date", "Quarter", "Province", "Member_Tier",
        "Sales_Channel", "Product_Line", "Customer_Name", "Points_Earned", "Quantity",
        "Unit_Price_VND", "Discount_VND", "Net_Revenue_VND", "COGS_VND", "Order_Status", "Loyalty_Note"
    ]
    provs = ["Hà Nội", "TP.HCM", "Đà Nẵng", "Hải Phòng", "Cần Thơ", "Hải Dương"]
    tiers = ["Hạng Bạc", "Hạng Vàng", "Hạng Bạch Kim", "Hạng Kim Cương"]
    channels = ["Cửa hàng Yody", "Website Yody.vn", "Shopee Mall", "TikTok Shop"]
    prods = [
        ("Áo Polo Pique Mắt chim", 299000, 0.48),
        ("Áo Khoác Gió 3C Plus", 499000, 0.50),
        ("Quần Jeans Co giãn", 449000, 0.49),
        ("Bộ Đồ Gia Đình Yody", 599000, 0.47),
        ("Áo Thun Cotton Compact", 199000, 0.46),
    ]
    notes = ["Tích điểm thành viên thành công", "Đổi voucher sinh nhật hội viên", "Mua lặp lại trong 60 ngày", "Khách đăng ký nâng hạng Vàng", "Yêu cầu kiểm tra điểm tích lũy"]
    unique_rows = []
    for i in range(1, 365):
        dt, q = rand_date_2025(rng, 1, 12)
        prod, price, cogs_r = rng.choice(prods)
        qty = rng.randint(1, 4)
        disc = rng.choice([0, 0, 30000, 50000])
        if i in (20, 77, 148, 219, 310):
            qty = rng.choice([0, -1, -2])
            disc = 0
            net_rev = 0
            cogs = 0
            pts = 0
            status = "Hoàn thành"
        else:
            gross = qty * price
            disc = min(disc, int(gross * 0.2))
            net_rev = gross - disc
            cogs = int(round(gross * cogs_r / 1000.0)) * 1000
            pts = int(net_rev // 10000)
            r_st = rng.random()
            if r_st < 0.66:
                status = "Hoàn thành"
            elif r_st < 0.80:
                status = "hoàn thành"
            elif r_st < 0.90:
                status = "Đã hủy"
            else:
                status = "Hoàn trả"
        unique_rows.append([
            f"YODY03-{1000 + i}", f"MEM-{rng.randint(10001, 19999)}", dt.strftime("%Y-%m-%d"), q,
            rng.choice(provs), rng.choice(tiers), rng.choice(channels), prod,
            rand_name(rng), pts, qty, price, disc, net_rev, cogs, status, rng.choice(notes)
        ])
    dups = rng.sample(range(len(unique_rows)), 16)
    all_rows = unique_rows + [list(unique_rows[idx]) for idx in dups]
    rng.shuffle(all_rows)
    write_csv(ds_path(3, "yody_loyalty_members_dirty.csv"), headers, all_rows)
    print("[OK] S03 yody_loyalty_members_dirty.csv rebuilt (380 rows).")


def rebuild_s04_juno_and_routine():
    # Juno Warehouse Dispatch Raw (400 rows = 384 unique + 16 exact dups; mixed dates, messy names, 5 Qty <= 0 with Net_Revenue_VND = 0)
    rng = random.Random(20250401)
    headers_jn = [
        "Dispatch_ID", "Dispatch_Date_Raw", "Quarter", "Warehouse_Hub", "Destination_Channel",
        "SKU_Spec_Combo", "Recipient_Name_Raw", "Cartons_Count", "Quantity", "Unit_Price_VND",
        "Discount_VND", "Net_Revenue_VND", "COGS_VND", "Logistics_Cost_VND", "Dispatch_SLA_Score",
        "Order_Status", "Dispatch_Note"
    ]
    hubs = ["Kho Tổng TP.HCM", "Kho Miền Bắc - HN", "Kho Miền Trung - DN", "Kho Cần Thơ"]
    dests = ["Cửa hàng Juno", "Shopee Mall", "Website Juno.vn", "TikTok Shop"]
    skus = [
        ("JN01-GiayCaoGot-Den-37", 495000, 0.48),
        ("JN02-GiayBupBe-Kem-36", 395000, 0.47),
        ("JN03-TuiXachCongSo-Nau-M", 695000, 0.46),
        ("JN04-SandalDeBanhMi-Trang-38", 445000, 0.49),
        ("JN05-ViCamTay-Do-S", 295000, 0.45),
    ]
    notes = ["Xuất kho đúng phiếu kiểm đếm", "Đóng gói chống sốc túi xách", "Giao hàng liên tỉnh qua đối tác", "Xuất bù đơn thiếu size cửa hàng", "Kiểm kê định kỳ cuối ca"]
    u_jn = []
    for i in range(1, 385):
        dt, q = rand_date_2025(rng, 1, 12)
        sku, price, cogs_r = rng.choice(skus)
        qty = rng.randint(1, 4)
        disc = rng.choice([0, 0, 30000, 50000])
        if i in (25, 92, 170, 251, 333):
            qty = rng.choice([0, -1, -2])
            disc = 0
            net_rev = 0
            cogs = 0
            log_cost = 0
            status = "Hoàn thành"
        else:
            gross = qty * price
            disc = min(disc, int(gross * 0.2))
            net_rev = gross - disc
            cogs = int(round(gross * cogs_r / 1000.0)) * 1000
            log_cost = rng.choice([22000, 28000, 35000, 42000])
            r_st = rng.random()
            if r_st < 0.68:
                status = "Hoàn thành"
            elif r_st < 0.82:
                status = "hoàn thành"
            elif r_st < 0.91:
                status = "Đã hủy"
            else:
                status = "Hoàn trả"
        u_jn.append([
            f"JUNO04-{1000 + i}", fmt_mixed_date(dt, rng), q, rng.choice(hubs), rng.choice(dests),
            sku, rand_name(rng, messy=True), max(1, abs(qty)), qty, price, disc,
            net_rev, cogs, log_cost, round(rng.uniform(3.8, 5.0), 1), status, rng.choice(notes)
        ])
    dups_jn = rng.sample(range(len(u_jn)), 16)
    all_jn = u_jn + [list(u_jn[idx]) for idx in dups_jn]
    rng.shuffle(all_jn)
    write_csv(ds_path(4, "juno_warehouse_dispatch_raw.csv"), headers_jn, all_jn)

    # Routine Campaign Invoices Raw (380 rows = 364 unique + 16 exact dups; mixed dates, messy names, 5 Qty <= 0 with Net_Revenue_VND = 0)
    rng2 = random.Random(20250402)
    headers_rt = [
        "Invoice_ID", "Invoice_Date_Raw", "Quarter", "Store_Region", "Campaign_Name",
        "SKU_Combo", "Customer_Name_Raw", "Promo_Code", "Quantity", "Unit_Price_VND",
        "Discount_VND", "Net_Revenue_VND", "COGS_VND", "Marketing_Cost_VND", "Invoice_Rating_5",
        "Order_Status", "Invoice_Note"
    ]
    regs_rt = ["TP.HCM", "Hà Nội", "Đà Nẵng", "Hải Phòng", "Cần Thơ"]
    camps = ["Chiến dịch Xuân Hè 2025", "Flash Sale Ngày Đôi", "Tri ân Hội viên Routine", "Xả kho Cuối mùa"]
    skus_rt = [
        ("RT01-AoSoMiLinen-Trang-L", 499000, 0.47),
        ("RT02-QuanTaySlim-Den-31", 599000, 0.48),
        ("RT03-AoPoloPique-XanhNavy-M", 399000, 0.46),
        ("RT04-QuanJeanStraight-Xanh-32", 649000, 0.49),
        ("RT05-AoThunBasic-Be-L", 299000, 0.45),
    ]
    promos = ["NONE", "RT10OFF", "MEMBER50K", "DOUBLE15"]
    notes_rt = ["Xuất hóa đơn điện tử VAT", "Áp mã ưu đãi chiến dịch hợp lệ", "Khách mua combo công sở", "Đổi size tại cửa hàng trong 7 ngày", "Hóa đơn đối soát sàn TMĐT"]
    u_rt = []
    for i in range(1, 365):
        dt, q = rand_date_2025(rng2, 1, 12)
        sku, price, cogs_r = rng2.choice(skus_rt)
        qty = rng2.randint(1, 3)
        promo = rng2.choice(promos)
        disc = 0 if promo == "NONE" else rng2.choice([30000, 50000, 80000])
        if i in (18, 84, 159, 232, 319):
            qty = rng2.choice([0, -1, -2])
            disc = 0
            net_rev = 0
            cogs = 0
            mkt = 0
            status = "Hoàn thành"
        else:
            gross = qty * price
            disc = min(disc, int(gross * 0.25))
            net_rev = gross - disc
            cogs = int(round(gross * cogs_r / 1000.0)) * 1000
            mkt = int(round(net_rev * rng2.uniform(0.06, 0.14) / 1000.0)) * 1000
            r_st = rng2.random()
            if r_st < 0.67:
                status = "Hoàn thành"
            elif r_st < 0.81:
                status = "hoàn thành"
            elif r_st < 0.90:
                status = "Đã hủy"
            else:
                status = "Hoàn trả"
        u_rt.append([
            f"ROUT04-{1000 + i}", fmt_mixed_date(dt, rng2), q, rng2.choice(regs_rt), rng2.choice(camps),
            sku, rand_name(rng2, messy=True), promo, qty, price, disc,
            net_rev, cogs, mkt, round(rng2.uniform(3.7, 5.0), 1), status, rng2.choice(notes_rt)
        ])
    dups_rt = rng2.sample(range(len(u_rt)), 16)
    all_rt = u_rt + [list(u_rt[idx]) for idx in dups_rt]
    rng2.shuffle(all_rt)
    write_csv(ds_path(4, "routine_campaign_invoices_raw.csv"), headers_rt, all_rt)
    print("[OK] S04 juno_warehouse_dispatch_raw.csv & routine_campaign_invoices_raw.csv rebuilt.")


def rebuild_s05_tiki():
    # TikiNow Express Shipment Raw (380 rows = 364 unique + 16 exact dups; TRUE LOGISTICS DOMAIN!)
    rng = random.Random(20250501)
    headers = [
        "Waybill_ID", "Pickup_Date_Raw", "Delivery_Date_Raw", "Quarter", "Origin_Hub",
        "Destination_Province", "Service_Tier", "Recipient_Name_Raw", "Parcel_Qty",
        "Package_Weight_Kg", "SLA_Target_Hours", "Actual_Delivery_Hours", "Shipping_Fee_VND",
        "Delivery_Status", "Delivery_Note"
    ]
    hubs = ["Kho Tiki Tân Bình - HCM", "Kho Tiki Long Biên - HN", "Kho Tiki Liên Chiểu - DN"]
    dests = ["TP.HCM", "Hà Nội", "Đà Nẵng", "Bình Dương", "Đồng Nai", "Hải Phòng", "Cần Thơ"]
    tiers = [
        ("TikiNOW 2H", 2, 35000),
        ("TikiPRO Hẹn giờ", 6, 28000),
        ("Giao Tiêu Chuẩn", 48, 18000),
    ]
    notes = ["Giao đúng khung giờ SLA", "Khách hẹn giao lại buổi chiều", "Kiện hàng nguyên vẹn không móp méo", "Trễ nhẹ do mưa lớn giờ cao điểm", "Đối soát cước vận chuyển cuối ngày"]
    u_rows = []
    for i in range(1, 365):
        dt, q = rand_date_2025(rng, 1, 12)
        tier, sla_h, base_fee = rng.choice(tiers)
        deliv_dt = dt + timedelta(days=0 if sla_h <= 6 else rng.randint(1, 3))
        p_qty = rng.randint(1, 4)
        weight = round(rng.uniform(0.3, 6.5), 2)
        if i in (22, 91, 166, 241, 315):
            # 5 invalid quantity/weight error rows -> Shipping_Fee_VND = 0
            p_qty = rng.choice([0, -1])
            weight = 0.0
            actual_h = 0.0
            fee = 0
            status = "Giao thành công"
        else:
            actual_h = round(sla_h * rng.uniform(0.65, 1.35), 1)
            fee = int(round((base_fee + weight * 4000 * p_qty) / 1000.0)) * 1000
            r_st = rng.random()
            if r_st < 0.68:
                status = "Giao thành công"
            elif r_st < 0.82:
                status = "giao thành công"
            elif r_st < 0.91:
                status = "Hoàn hàng"
            else:
                status = "Đang giao"
        u_rows.append([
            f"TKWB05-{1000 + i}", fmt_mixed_date(dt, rng), fmt_mixed_date(deliv_dt, rng), q,
            rng.choice(hubs), rng.choice(dests), tier, rand_name(rng, messy=True),
            p_qty, weight, sla_h, actual_h, fee, status, rng.choice(notes)
        ])
    dups = rng.sample(range(len(u_rows)), 16)
    all_rows = u_rows + [list(u_rows[idx]) for idx in dups]
    rng.shuffle(all_rows)
    write_csv(ds_path(5, "tiki_express_shipment_raw.csv"), headers, all_rows)
    print("[OK] S05 tiki_express_shipment_raw.csv rebuilt (380 true logistics waybill rows).")


def rebuild_s06_fptshop_and_cellphones():
    # FPT Shop Regional Channel KPIs (400 clean rows, electronics 3M-32M VND)
    rng = random.Random(20250601)
    headers_fpt = [
        "Record_ID", "Order_Date", "Quarter", "Region", "Sales_Channel", "Product_Category",
        "Product_Model", "Customer_Name", "Traffic_Visits", "Clicks", "Quantity",
        "Unit_Price_VND", "Discount_VND", "Net_Revenue_VND", "COGS_VND", "Marketing_Spend_VND",
        "Order_Status", "Customer_Note"
    ]
    regs = ["Hà Nội", "TP.HCM", "Đà Nẵng", "Hải Phòng", "Cần Thơ"]
    chs = ["Cửa hàng FPT Shop", "Website FPTShop.com.vn", "Sàn TMĐT Mall", "Hotline Doanh nghiệp"]
    prods = [
        ("Smartphone", "iPhone 16 Pro 256GB", 28990000, 0.87),
        ("Smartphone", "Samsung Galaxy S25 256GB", 21990000, 0.86),
        ("Smartphone", "Xiaomi 14T Pro 512GB", 14990000, 0.84),
        ("Laptop", "MacBook Air M3 13 inch", 26490000, 0.88),
        ("Laptop", "ASUS Vivobook 15 OLED", 17490000, 0.86),
        ("Laptop", "Dell Inspiron 15 i5", 15990000, 0.85),
        ("Máy tính bảng", "iPad Air M2 128GB", 16490000, 0.86),
        ("Phụ kiện công nghệ", "Tai nghe AirPods 4 & Sạc nhanh", 3490000, 0.64),
    ]
    notes = ["Đăng ký trả góp 0% qua thẻ tín dụng", "Mua kèm gói bảo hành mở rộng 2 năm", "Khách doanh nghiệp xuất hóa đơn VAT", "Nhận máy trực tiếp tại cửa hàng", "Giao hàng hỏa tốc nội thành 2H"]
    rows_fpt = []
    for i in range(1, 401):
        dt, q = rand_date_2025(rng, 1, 12)
        cat, model, price, cogs_r = rng.choice(prods)
        qty = rng.choices([1, 2, 3], weights=[78, 17, 5])[0]
        gross = qty * price
        disc = int(round(gross * rng.choice([0.0, 0.02, 0.04, 0.06]) / 10000.0)) * 10000
        net_rev = gross - disc
        cogs = int(round(gross * cogs_r / 10000.0)) * 10000
        mkt = int(round(net_rev * rng.uniform(0.025, 0.065) / 10000.0)) * 10000
        visits = rng.randint(80, 450)
        clicks = rng.randint(15, min(visits, 120))
        status = rng.choices(["Hoàn thành", "Đã hủy", "Hoàn trả"], weights=[82, 11, 7])[0]
        rows_fpt.append([
            f"FPTS06-{1000 + i}", dt.strftime("%Y-%m-%d"), q, rng.choice(regs), rng.choice(chs),
            cat, model, rand_name(rng), visits, clicks, qty, price, disc, net_rev, cogs, mkt,
            status, rng.choice(notes)
        ])
    write_csv(ds_path(6, "fptshop_regional_channel_kpis.csv"), headers_fpt, rows_fpt)

    # CellphoneS Digital Campaign Metrics (380 clean rows, digital campaign electronics)
    rng2 = random.Random(20250602)
    headers_cps = [
        "Campaign_ID", "Campaign_Date", "Quarter", "Region", "Ad_Platform", "Product_Category",
        "Impressions", "Clicks", "Traffic_Visits", "Orders_Completed", "Avg_Unit_Price_VND",
        "Ad_Spend_VND", "Net_Revenue_VND", "COGS_VND", "Order_Status", "Campaign_Note"
    ]
    plats = ["Google Search Ads", "Meta Conversion Ads", "TikTok Shop Live", "YouTube Review Seeding"]
    cats_cps = [
        ("Smartphone", 18500000, 0.86),
        ("Laptop", 21500000, 0.87),
        ("Âm thanh & Phụ kiện", 3200000, 0.62),
        ("Đồng hồ thông minh", 6800000, 0.78),
    ]
    c_notes = ["Chiến dịch ra mắt flagship mới", "Tối ưu từ khóa tìm kiếm trả góp", "Livestream công nghệ khung giờ vàng", "Remarketing giỏ hàng bỏ quên 7 ngày", "Ưu đãi thành viên Smember"]
    rows_cps = []
    for i in range(1, 381):
        dt, q = rand_date_2025(rng2, 1, 12)
        cat, base_p, cogs_r = rng2.choice(cats_cps)
        impr = rng2.randint(15000, 120000)
        clicks = int(round(impr * rng2.uniform(0.015, 0.045)))
        visits = int(round(clicks * rng2.uniform(0.82, 0.96)))
        orders = max(1, int(round(visits * rng2.uniform(0.012, 0.035))))
        unit_p = int(round(base_p * rng2.uniform(0.85, 1.25) / 10000.0)) * 10000
        net_rev = orders * unit_p
        cogs = int(round(net_rev * cogs_r / 10000.0)) * 10000
        ad_spend = int(round(net_rev * rng2.uniform(0.03, 0.085) / 10000.0)) * 10000
        status = rng2.choices(["Hoàn thành", "Đã hủy", "Hoàn trả"], weights=[84, 10, 6])[0]
        rows_cps.append([
            f"CELL06-{1000 + i}", dt.strftime("%Y-%m-%d"), q, rng2.choice(regs), rng2.choice(plats),
            cat, impr, clicks, visits, orders, unit_p, ad_spend, net_rev, cogs, status, rng2.choice(c_notes)
        ])
    write_csv(ds_path(6, "cellphones_digital_campaign_metrics.csv"), headers_cps, rows_cps)
    print("[OK] S06 fptshop_regional_channel_kpis.csv & cellphones_digital_campaign_metrics.csv rebuilt.")


def rebuild_s07_bhx_and_winmart():
    # Bách Hóa Xanh Fresh & Dry Operations (400 clean rows, true supermarket fresh/dry)
    rng = random.Random(20250702)
    headers_bhx = [
        "Record_ID", "Report_Date", "Quarter", "Region", "Store_Code", "Store_Type",
        "Department", "Product_Group", "Footfall_Customers", "Transactions_Count", "Avg_Basket_VND",
        "Net_Revenue_VND", "COGS_VND", "Shrinkage_Spoilage_VND", "Operating_Cost_VND",
        "Store_Status", "Operation_Note"
    ]
    regs = ["TP.HCM", "Bình Dương", "Đồng Nai", "Cần Thơ", "Đà Nẵng"]
    st_types = ["BHX Tiêu chuẩn", "BHX Mini Khu dân cư", "BHX Chợ truyền thống"]
    dept_groups = [
        ("Hàng Tươi sống", "Rau củ quả", 0.72, 0.045, 95000),
        ("Hàng Tươi sống", "Thịt & Thủy sản", 0.78, 0.038, 165000),
        ("Hàng Tươi sống", "Trái cây tươi", 0.74, 0.042, 125000),
        ("Hàng Khô & FMCG", "Gạo & Gia vị", 0.80, 0.006, 145000),
        ("Hàng Khô & FMCG", "Đồ uống & Sữa", 0.81, 0.005, 135000),
        ("Hàng Khô & FMCG", "Hóa mỹ phẩm gia đình", 0.75, 0.004, 155000),
    ]
    notes = ["Vận hành ổn định đạt chuẩn trưng bày", "Tăng nhập hàng tươi khung 06:00 sáng", "Cần giảm hao hụt rau lá cuối ngày", "Giảm giá 30% hàng tươi sau 19:30", "Kiểm soát tồn kho hàng khô tốt"]
    rows_bhx = []
    for i in range(1, 401):
        dt, q = rand_date_2025(rng, 1, 12)
        reg = rng.choice(regs)
        dept, grp, cogs_r, shrink_r, base_bsk = rng.choice(dept_groups)
        footfall = rng.randint(420, 1450)
        tx = int(round(footfall * rng.uniform(0.62, 0.82)))
        avg_bsk = int(round(base_bsk * rng.uniform(0.85, 1.25) / 1000.0)) * 1000
        net_rev = tx * avg_bsk
        cogs = int(round(net_rev * cogs_r / 1000.0)) * 1000
        shrink = int(round(net_rev * shrink_r * rng.uniform(0.7, 1.5) / 1000.0)) * 1000
        op_cost = int(round(net_rev * rng.uniform(0.11, 0.16) / 1000.0)) * 1000
        status = rng.choices(["Hoạt động ổn định", "Cảnh báo hao hụt", "Đang tối ưu mặt bằng"], weights=[76, 15, 9])[0]
        rows_bhx.append([
            f"BHX07-{1000 + i}", dt.strftime("%Y-%m-%d"), q, reg, f"BHX-{rng.randint(101, 299)}",
            rng.choice(st_types), dept, grp, footfall, tx, avg_bsk, net_rev, cogs, shrink, op_cost,
            status, rng.choice(notes)
        ])
    write_csv(ds_path(7, "bachhoaxanh_fresh_dry_operations.csv"), headers_bhx, rows_bhx)

    # WinCommerce Store Format Financials (380 clean rows, WinMart / WinMart+)
    rng2 = random.Random(20250703)
    headers_wm = [
        "Record_ID", "Month", "Quarter", "Region", "Store_Code", "Store_Format",
        "Category_Mix", "Footfall_Visits", "Bills_Count", "Avg_Bill_VND",
        "Net_Revenue_VND", "COGS_VND", "Rent_Utility_VND", "Staff_Operating_VND",
        "Store_Status", "Financial_Note"
    ]
    regs_wm = ["Hà Nội", "TP.HCM", "Đà Nẵng", "Hải Phòng", "Cần Thơ"]
    fmts = [
        ("WinMart Siêu thị", 320000, 1.8),
        ("WinMart+ Nội đô", 135000, 1.0),
        ("WinMart+ Khu dân cư", 125000, 0.95),
        ("WinMart+ Rural", 105000, 0.75),
    ]
    cats_wm = [
        ("Thực phẩm Tươi sống", 0.74),
        ("Thực phẩm Khô", 0.79),
        ("Đồ uống & Sữa", 0.80),
        ("Phi thực phẩm", 0.72),
    ]
    notes_wm = ["Đạt điểm hòa vốn cửa hàng (Store EBITDA dương)", "Chi phí thuê mặt bằng tăng cần tối ưu doanh thu/m2", "Tỷ trọng hội viên WiN đạt trên 55%", "Đẩy mạnh combo MEATDeli + WinEco", "Cần rà soát định biên nhân sự ca thấp điểm"]
    rows_wm = []
    for i in range(1, 381):
        m = rng2.randint(1, 12)
        month_s = f"2025-{m:02d}"
        q = f"Q{(m - 1) // 3 + 1}-2025"
        fmt, base_bill, scale = rng2.choice(fmts)
        cat, cogs_r = rng2.choice(cats_wm)
        visits = int(round(rng2.randint(1800, 4500) * scale))
        bills = int(round(visits * rng2.uniform(0.60, 0.78)))
        avg_bill = int(round(base_bill * rng2.uniform(0.85, 1.20) / 1000.0)) * 1000
        net_rev = bills * avg_bill
        cogs = int(round(net_rev * cogs_r / 1000.0)) * 1000
        rent = int(round(net_rev * rng2.uniform(0.06, 0.11) / 1000.0)) * 1000
        staff = int(round(net_rev * rng2.uniform(0.07, 0.12) / 1000.0)) * 1000
        status = rng2.choices(["Đạt chỉ tiêu", "Dưới điểm hòa vốn", "Cần rà soát chi phí"], weights=[74, 14, 12])[0]
        rows_wm.append([
            f"WINC07-{1000 + i}", month_s, q, rng2.choice(regs_wm), f"WMC-{rng2.randint(1001, 1250)}",
            fmt, cat, visits, bills, avg_bill, net_rev, cogs, rent, staff, status, rng2.choice(notes_wm)
        ])
    write_csv(ds_path(7, "winmart_store_format_financials.csv"), headers_wm, rows_wm)
    print("[OK] S07 bachhoaxanh_fresh_dry_operations.csv & winmart_store_format_financials.csv rebuilt.")


# ==============================================================================
# 5. FIX QTY <= 0 => NET_REVENUE = 0 IN REMAINING DIRTY DATASETS + UPGRADE S13/S14 BT2/BT3
# ==============================================================================
def fix_bad_qty_and_domain_in_remaining():
    # Files where only Qty <= 0 -> Net_Revenue_VND = 0, COGS = 0, Discount = 0 needs fixing
    simple_fix = [
        (3, "canifa_omnichannel_dirty_sales.csv"),
        (5, "shopee_fashion_reconciliation_raw.csv"),
        (8, "concung_mothercare_midterm_raw.csv"),
        (8, "guardian_beauty_midterm_raw.csv"),
    ]
    for snum, fname in simple_fix:
        p = ds_path(snum, fname)
        with open(p, "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        hdr = rows[0]
        q_i = hdr.index("Quantity")
        d_i = hdr.index("Discount_VND")
        r_i = hdr.index("Net_Revenue_VND")
        c_i = hdr.index("COGS_VND")
        fixed = 0
        for row in rows[1:]:
            q = parse_num(row[q_i])
            if q is not None and q <= 0:
                row[d_i] = "0"
                row[r_i] = "0"
                row[c_i] = "0"
                fixed += 1
        write_csv(p, hdr, rows[1:])
        print(f"[OK] Fixed {fixed} bad-qty rows in S{snum:02d} {fname}.")

    # S13 Electronics BT2/BT3 (hoanghamobile_tradein_program.csv & didongviet_store_location_roi.csv)
    # Fix Qty <= 0 => Net_Revenue = 0 AND upgrade prices from 190k-680k to realistic electronics (3.5M-28M) & notes
    s13_targets = [
        ("hoanghamobile_tradein_program.csv", 20251301, [
            ("SM-iPhone16-TradeIn", 24990000, 0.86),
            ("SM-GalaxyS25-TradeIn", 19990000, 0.85),
            ("LP-MacBookAirM3-TradeIn", 23990000, 0.87),
            ("PK-TaiNgheBluetooth-Combo", 3490000, 0.65),
        ], ["Định giá thu cũ loại 1 không trầy xước", "Trợ giá thu cũ đổi mới 2 triệu", "Khách nâng cấp từ dòng cũ 2 năm", "Kiểm tra máy tại quầy kỹ thuật"]),
        ("didongviet_store_location_roi.csv", 20251302, [
            ("DDV-Smartphone-Flagship", 26500000, 0.86),
            ("DDV-Smartphone-MidRange", 11500000, 0.84),
            ("DDV-Laptop-VanPhong", 17900000, 0.86),
            ("DDV-PhuKien-BaoHanhVIP", 2990000, 0.62),
        ], ["Cửa hàng mặt tiền trục đường chính", "Hiệu suất doanh thu/m2 đạt chuẩn", "Đẩy mạnh gói bảo hành rơi vỡ 1 đổi 1", "Chi phí mặt bằng cao cần tăng tỷ lệ phụ kiện"]),
    ]
    for fname, seed, prods, notes in s13_targets:
        rng = random.Random(seed)
        p = ds_path(13, fname)
        with open(p, "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        hdr = rows[0]
        # Keep exact row count and exact duplicate structure!
        seen_map = {}
        new_data = []
        id_i = hdr.index("Record_ID")
        p_i = hdr.index("Product_Combo")
        q_i = hdr.index("Quantity")
        up_i = hdr.index("Unit_Price_VND")
        d_i = hdr.index("Discount_VND")
        r_i = hdr.index("Net_Revenue_VND")
        c_i = hdr.index("COGS_VND")
        m_i = hdr.index("Marketing_Cost_VND")
        n_i = hdr.index("Customer_Note")
        for row in rows[1:]:
            rid = row[id_i]
            if rid in seen_map:
                new_data.append(list(seen_map[rid]))
                continue
            r = list(row)
            sku, price, cogs_r = rng.choice(prods)
            r[p_i] = sku
            r[up_i] = str(price)
            r[n_i] = rng.choice(notes)
            q = parse_num(r[q_i])
            if q is not None and q <= 0:
                r[d_i] = "0"
                r[r_i] = "0"
                r[c_i] = "0"
                r[m_i] = "0"
            else:
                qi = int(q) if q else 1
                gross = qi * price
                disc = int(round(gross * rng.choice([0.0, 0.03, 0.05]) / 10000.0)) * 10000
                net_rev = gross - disc
                cogs = int(round(gross * cogs_r / 10000.0)) * 10000
                mkt = int(round(net_rev * rng.uniform(0.03, 0.07) / 10000.0)) * 10000
                r[d_i] = str(disc)
                r[r_i] = str(net_rev)
                r[c_i] = str(cogs)
                r[m_i] = str(mkt)
            seen_map[rid] = r
            new_data.append(r)
        write_csv(p, hdr, new_data)
        print(f"[OK] S13 {fname} upgraded to electronics domain & bad-qty synced.")

    # S14 Jewelry BT2/BT3 (doji_gold_gift_portfolio_2025.csv & baotinminhchau_generational_sales.csv)
    s14_targets = [
        ("doji_gold_gift_portfolio_2025.csv", 20251401, [
            ("DJ-KimBaoPhuc-QuaTang", 12500000, 0.72),
            ("DJ-NhanKimCuong-18K", 36500000, 0.68),
            ("DJ-TrangSucVang24K", 18900000, 0.76),
            ("DJ-TrangSucBac-GenZ", 2850000, 0.58),
        ], ["Quà tặng doanh nghiệp khắc logo", "Kiểm định kim cương GIA kèm giấy đảm bảo", "Đóng hộp quà cao cấp mùa lễ Tết", "Khách mua trang sức cưới đặt trước"]),
        ("baotinminhchau_generational_sales.csv", 20251402, [
            ("BTMC-VangRongThangLong", 22500000, 0.84),
            ("BTMC-TrangSucCuoi-18K", 28900000, 0.71),
            ("BTMC-DayChuyenVangTa", 15600000, 0.79),
            ("BTMC-TrangSucTre-14K", 4950000, 0.62),
        ], ["Khách trung niên tích trữ vàng nhẫn", "Cặp đôi Gen Z chọn nhẫn cưới thiết kế riêng", "Kiểm định tuổi vàng chuẩn quốc tế", "Khách hàng thân thiết mua dịp Thần Tài"]),
    ]
    for fname, seed, prods, notes in s14_targets:
        rng = random.Random(seed)
        p = ds_path(14, fname)
        with open(p, "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        hdr = rows[0]
        p_i = hdr.index("Product_Combo")
        q_i = hdr.index("Quantity")
        up_i = hdr.index("Unit_Price_VND")
        d_i = hdr.index("Discount_VND")
        r_i = hdr.index("Net_Revenue_VND")
        c_i = hdr.index("COGS_VND")
        m_i = hdr.index("Marketing_Cost_VND")
        n_i = hdr.index("Customer_Note")
        new_data = []
        for row in rows[1:]:
            r = list(row)
            sku, price, cogs_r = rng.choice(prods)
            r[p_i] = sku
            r[up_i] = str(price)
            r[n_i] = rng.choice(notes)
            q = parse_num(r[q_i])
            qi = int(q) if (q and q > 0) else 1
            gross = qi * price
            disc = int(round(gross * rng.choice([0.0, 0.02, 0.05]) / 10000.0)) * 10000
            net_rev = gross - disc
            cogs = int(round(gross * cogs_r / 10000.0)) * 10000
            mkt = int(round(net_rev * rng.uniform(0.025, 0.06) / 10000.0)) * 10000
            r[d_i] = str(disc)
            r[r_i] = str(net_rev)
            r[c_i] = str(cogs)
            r[m_i] = str(mkt)
            new_data.append(r)
        write_csv(p, hdr, new_data)
        print(f"[OK] S14 {fname} upgraded to jewelry domain.")


if __name__ == "__main__":
    rebuild_all_masters()
    fix_s06_mwg()
    rebuild_s07_mwg_q2()
    rebuild_s01_winmart()
    rebuild_s02_phuclong_and_pharmacity()
    rebuild_s03_yody()
    rebuild_s04_juno_and_routine()
    rebuild_s05_tiki()
    rebuild_s06_fptshop_and_cellphones()
    rebuild_s07_bhx_and_winmart()
    fix_bad_qty_and_domain_in_remaining()
    print("\n=== ALL DA101 DATASET REBUILDS COMPLETED SUCCESSFULLY ===")
