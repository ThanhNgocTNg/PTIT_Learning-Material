# -*- coding: utf-8 -*-
"""
upgrade_da101_large_datasets.py
================================================================================
Nâng cấp toàn diện bộ Datasets quy mô lớn (56 tệp CSV + 14 DATA_DICTIONARY.md)
cho môn DA101 - Data Analyst Foundation (14 Sessions), đạt chuẩn quy mô & độ sâu
tương đương môn DA301 (~23,000+ dòng dữ liệu kinh doanh thực chiến):
- Giữ nguyên 100% tên cột, quy ước phân tách chuỗi (|, -) và các bẫy dữ liệu bẩn
  sư phạm của tệp Primary CSV ở từng Session, mở rộng quy mô lên 450 - 750 dòng.
- Bổ sung 14 tệp Master/Reference Dimension CSV (24 - 48 dòng/buổi).
- Bổ sung 28 tệp Enterprise Dataset B & C (380 - 440 dòng/tệp) phục vụ phân hóa
  độc lập 210 bài BTVN (BT1, BT2, BT3 x M1..M5).
- Xuất bản DATA_DICTIONARY.md chuẩn hóa kèm Control Totals chính xác tuyệt đối
  và lưu da101_dataset_stats.json để đồng bộ sang 14 BTTH + 210 BTVN.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import json
import random
import datetime
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation"
)
BAK_DIR = os.path.join(
    ROOT, "backups/output_bak/learning_material/output/pms/QTKD K26/DA101 - Data Analyst Foundation"
)
STATS_OUT = os.path.join(ROOT, "scripts/by_course/da101/da101_dataset_stats.json")

sys.path.insert(0, os.path.join(ROOT, "scripts/by_course/da101"))
from da101_dataset_specs import SESSION_SPECS

VN_LAST = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Phan", "Vũ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý", "Trịnh", "Đinh", "Võ"]
VN_MID = ["Văn", "Thị", "Minh", "Hoàng", "Quốc", "Thanh", "Ngọc", "Thu", "Đức", "Gia", "Tuấn", "Phương", "Hải", "Khánh", "Mai", "Anh", "Bảo"]
VN_FIRST = ["An", "Bình", "Chi", "Dũng", "Đạt", "Giang", "Hà", "Hưng", "Huyền", "Khoa", "Lan", "Linh", "Long", "Mai", "Nam", "Ngân", "Phúc", "Quân", "Sơn", "Thảo", "Trang", "Tuấn", "Tùng", "Vy", "Yến", "Kiệt", "Châu"]


def clean_name(rng: random.Random) -> str:
    return f"{rng.choice(VN_LAST)} {rng.choice(VN_MID)} {rng.choice(VN_FIRST)}"


def messy_name(rng: random.Random) -> str:
    l, m, f = rng.choice(VN_LAST), rng.choice(VN_MID), rng.choice(VN_FIRST)
    mode = rng.randint(0, 3)
    if mode == 0:
        return f"  {l.lower()}   {m.lower()}  {f.upper()} "
    elif mode == 1:
        return f"{l.upper()}  {m.lower()}   {f.lower()}  "
    elif mode == 2:
        return f" {l}   {m.upper()}  {f} "
    else:
        return f"  {l.upper()} {m.upper()}   {f.upper()} "


def fmt_mixed_date(dt: datetime.date, rng: random.Random) -> str:
    mode = rng.randint(0, 2)
    pad = " " if rng.random() < 0.25 else ""
    if mode == 0:
        return f"{pad}{dt.strftime('%Y-%m-%d')}{pad}"
    elif mode == 1:
        return f"{pad}{dt.strftime('%d/%m/%Y')}{pad}"
    else:
        return f"{pad}{dt.strftime('%m-%d-%Y')}{pad}"


def fmt_messy_vnd(val: int, rng: random.Random) -> str:
    s_dot = f"{val:,}".replace(",", ".")
    s_com = f"{val:,}"
    mode = rng.randint(0, 4)
    if mode == 0:
        return f"{s_dot} đ"
    elif mode == 1:
        return f"{s_dot}đ"
    elif mode == 2:
        return f"{s_com} VND"
    elif mode == 3:
        return f" {s_dot} VNĐ "
    else:
        return str(val)


def save_csv(df: pd.DataFrame, path: str):
    df.to_csv(path, index=False, encoding="utf-8-sig")


def parse_vnd_str(s: str) -> int:
    digits = re.sub(r"[^\d\-]", "", str(s or ""))
    return int(digits) if digits and digits != "-" else 0


def expand_primary_from_seed(s_key: str, rng: random.Random) -> tuple:
    """
    Expands each session's backed-up seed CSV to 450-750 rows while preserving
    100% of column names, value distributions, and exact auditable dirty-data trap counts!
    Returns (df_primary, audit_meta_dict).
    """
    spec = SESSION_SPECS[s_key]
    seed_path = os.path.join(BAK_DIR, spec["folder"], "Datasets", spec["primary_csv"])
    seed_df = pd.read_csv(seed_path, dtype=str, keep_default_na=False)
    cols = list(seed_df.columns)

    # 1. SESSION 01: Highlands Coffee (480 clean orders across March 2025)
    if s_key == "01":
        branches = [
            "HN - Phạm Ngọc Thạch", "HN - Cầu Giấy", "HN - Nguyễn Chí Thanh",
            "HN - Hồ Gươm", "HN - Times City", "HN - Mỹ Đình"
        ]
        menu = {
            "Cà phê Phin & Phindi": [("Phin Sữa Đá (M)", 39000), ("Bạc Xỉu Đá (M)", 39000), ("Phindi Hạnh Nhân (M)", 49000), ("Phindi Kem Sữa (M)", 49000)],
            "Trà": [("Trà Sen Vàng (M)", 55000), ("Trà Thạch Đào (M)", 55000), ("Trà Thanh Đào (M)", 55000), ("Trà Quả Mọng Anh Đào (M)", 59000)],
            "Freeze": [("Freeze Trà Xanh (M)", 65000), ("Caramel Phin Freeze (M)", 65000), ("Cookies & Cream (M)", 65000)],
            "Bánh ngọt": [("Bánh Tiramisu", 35000), ("Bánh Mousse Cacao", 35000), ("Bánh Phô Mai Chanh Dây", 35000), ("Bánh Mì Que Pate", 25000)],
        }
        shifts = ["Ca Sáng (07:00-11:30)", "Ca Trưa (11:30-16:00)", "Ca Tối (16:00-22:00)"]
        payments = ["Chuyển khoản QR", "Ví MoMo", "Thẻ ngân hàng", "Tiền mặt"]
        rows = []
        for i in range(1, 481):
            dt = datetime.date(2025, 3, 1) + datetime.timedelta(days=(i - 1) % 31)
            br = branches[(i - 1) % len(branches)]
            sh = rng.choices(shifts, weights=[38, 32, 30])[0]
            if sh.startswith("Ca Sáng"):
                cat = rng.choices(list(menu.keys()), weights=[55, 22, 8, 15])[0]
                ctype = rng.choices(["Khách văn phòng", "Sinh viên", "Khách vãng lai", "Nhóm bạn trẻ"], weights=[60, 15, 18, 7])[0]
                qty = rng.choices([1, 2, 3], weights=[62, 28, 10])[0]
            elif br == "HN - Cầu Giấy" and sh.startswith("Ca Tối"):
                cat = rng.choices(list(menu.keys()), weights=[12, 36, 38, 14])[0]
                ctype = rng.choices(["Sinh viên", "Nhóm bạn trẻ", "Khách văn phòng", "Khách vãng lai"], weights=[48, 36, 8, 8])[0]
                qty = rng.choices([2, 3, 4], weights=[35, 42, 23])[0]
            else:
                cat = rng.choices(list(menu.keys()), weights=[28, 34, 22, 16])[0]
                ctype = rng.choices(["Khách văn phòng", "Sinh viên", "Nhóm bạn trẻ", "Khách vãng lai"], weights=[35, 25, 25, 15])[0]
                qty = rng.choices([1, 2, 3], weights=[40, 42, 18])[0]
            pname, uprice = rng.choice(menu[cat])
            pay = rng.choices(payments, weights=[46, 24, 16, 14])[0]
            rows.append({
                "Order_ID": f"HL25-{i:04d}",
                "Order_Date": dt.strftime("%Y-%m-%d"),
                "Store_Branch": br,
                "Shift": sh,
                "Product_Category": cat,
                "Product_Name": pname,
                "Quantity": qty,
                "Unit_Price_VND": uprice,
                "Revenue_VND": qty * uprice,
                "Payment_Method": pay,
                "Customer_Type": ctype,
            })
        df = pd.DataFrame(rows, columns=cols)
        meta = {
            "total_rows": 480,
            "unique_orders": 480,
            "total_qty": int(df["Quantity"].sum()),
            "total_rev_vnd": int(df["Revenue_VND"].sum()),
            "note": "480 dòng giao dịch sạch (0 trùng lặp, 0 ô trống) tại 6 cửa hàng Highlands Coffee Hà Nội trong tháng 03/2025.",
        }
        return df, meta

    # 2. SESSION 02: Coolmate Basic Dirty (450 raw rows = 435 unique + 15 dupes)
    if s_key == "02":
        cats = [
            ("Áo thun thể thao", 199000),
            ("Quần Short thể thao", 249000),
            ("Combo 3 Quần lót nam", 299000),
            ("Áo Polo Café", 329000),
            ("Áo khoác gió", 449000),
        ]
        cities_messy = ["TP.HCM", "HCM", "Hồ Chí Minh", "Hà Nội", "HN", "Ha Noi", "Đà Nẵng", "Da Nang", "Hải Phòng", "Cần Thơ"]
        channels = ["Website Coolmate", "Shopee Mall", "TikTok Shop"]
        statuses = ["Hoàn thành", "hoàn thành", "Đang giao", "đang giao", "Đã hủy"]
        base_rows = []
        for i in range(1, 436):
            dt = datetime.date(2025, 3, 1) + datetime.timedelta(days=(i - 1) % 31)
            cat, price = cats[(i - 1) % len(cats)]
            base_rows.append({
                "Order_ID": f"CM25-{1000 + i}",
                "Order_Date": dt.strftime("%Y-%m-%d"),
                "Customer_Name": clean_name(rng),
                "City": rng.choice(cities_messy),
                "Channel": rng.choices(channels, weights=[40, 35, 25])[0],
                "Product_Category": cat,
                "Quantity": str(rng.choices([1, 2, 3, 4], weights=[45, 35, 15, 5])[0]),
                "Unit_Price_VND": str(price),
                "Order_Status": rng.choices(statuses, weights=[55, 15, 15, 5, 10])[0],
            })
        # Inject exact auditable dirty traps on distinct rows:
        # 5 missing City, 3 missing Order_Status (8 empty cells + 2 empty Quantity = 10 empty cells total)
        for idx in [10, 45, 90, 160, 240]:
            base_rows[idx]["City"] = ""
        for idx in [25, 130, 310]:
            base_rows[idx]["Order_Status"] = ""
        # 6 abnormal Quantity: 2 empty, 2 <=0 (-1, 0), 2 outlier (999, 120)
        base_rows[35]["Quantity"] = ""
        base_rows[185]["Quantity"] = ""
        base_rows[70]["Quantity"] = "0"
        base_rows[210]["Quantity"] = "-2"
        base_rows[280]["Quantity"] = "999"
        base_rows[350]["Quantity"] = "120"
        # 5 missing-zero Unit_Price_VND (e.g., 19900 instead of 199000)
        for idx in [15, 85, 175, 265, 395]:
            base_rows[idx]["Unit_Price_VND"] = str(int(base_rows[idx]["Unit_Price_VND"]) // 10)
        # Add 15 exact duplicate rows -> 435 + 15 = 450 rows
        dupes = [dict(base_rows[k * 20]) for k in range(15)]
        all_rows = base_rows + dupes
        rng.shuffle(all_rows)
        df = pd.DataFrame(all_rows, columns=cols)
        valid_rev = 0
        valid_cnt = 0
        price_lookup = dict(cats)
        for r in base_rows:
            q_s = r["Quantity"]
            if q_s and int(q_s) > 0 and int(q_s) <= 50:
                valid_cnt += 1
                valid_rev += int(q_s) * price_lookup[r["Product_Category"]]
        meta = {
            "total_rows": 450,
            "duplicate_rows": 15,
            "unique_orders": 435,
            "abnormal_qty_rows": 6,
            "missing_zero_price_rows": 5,
            "empty_city_rows": 5,
            "empty_status_rows": 3,
            "valid_orders_for_revenue": valid_cnt,
            "clean_valid_revenue_vnd": valid_rev,
            "note": "450 dòng thô (gồm 15 dòng trùng Order_ID -> 435 đơn duy nhất; 6 dòng Quantity lỗi/ngoại lai; 5 dòng đơn giá thiếu số 0; 5 ô trống City; 3 ô trống Order_Status).",
        }
        return df, meta

    # 3. SESSION 03: Coolmate Multichannel Dirty Audit (520 raw = 500 unique + 20 dupes)
    if s_key == "03":
        plines = [
            ("Áo thun thể thao", 199000),
            ("Quần Short thể thao", 249000),
            ("Combo 3 Quần lót nam", 299000),
            ("Áo Polo Café", 329000),
            ("Áo khoác gió", 449000),
        ]
        provs = ["SG", "HCM", "TP.HCM", "HN", "Hà Nội", "DN", "Đà Nẵng", "BD", "Bình Dương", "HP"]
        schans = ["Shopee Mall", "Shopee", "TikTok Shop", "TikTok", "Website", "Coolmate.me"]
        reasons = ["Sai kích cỡ", "Đổi ý không mua", "Giao hàng chậm", "Lỗi đường may"]
        base_rows = []
        for i in range(1, 501):
            dt = datetime.date(2025, 3, 1) + datetime.timedelta(days=(i - 1) % 31)
            pl, pr = plines[(i - 1) % len(plines)]
            st = rng.choices(["Hoàn thành", "hoàn thành", "Hoàn trả", "Đã hủy"], weights=[62, 12, 14, 12])[0]
            ret_r = rng.choice(reasons) if st in ("Hoàn trả", "Đã hủy") else ""
            base_rows.append({
                "Order_ID": f"CMQ1-{2000 + i}",
                "Order_Date": dt.strftime("%Y-%m-%d"),
                "Customer_ID": f"KH{3000 + ((i * 7) % 380):04d}",
                "Customer_Name": clean_name(rng),
                "Province": rng.choice(provs),
                "Sales_Channel": rng.choice(schans),
                "Product_Line": pl,
                "Quantity": str(rng.choices([1, 2, 3, 4], weights=[46, 34, 14, 6])[0]),
                "Unit_Price_VND": str(pr),
                "Shipping_Fee_VND": str(rng.choice([0, 18000, 22000, 28000, 32000])),
                "Order_Status": st,
                "Return_Reason": ret_r,
            })
        # Inject exact auditable traps:
        # 10 invalid blanks: 4 Province, 2 Sales_Channel, 2 Quantity, 2 Order_Status
        for idx in [12, 82, 192, 312]:
            base_rows[idx]["Province"] = ""
        for idx in [44, 244]:
            base_rows[idx]["Sales_Channel"] = ""
        for idx in [66, 266]:
            base_rows[idx]["Quantity"] = ""
        for idx in [98, 398]:
            base_rows[idx]["Order_Status"] = ""
            base_rows[idx]["Return_Reason"] = ""
        # 6 Quantity <=0 or >=100 (4 <=0, 2 >=100)
        for idx, val in [(30, "0"), (130, "-1"), (230, "-2"), (330, "0"), (155, "150"), (355, "220")]:
            base_rows[idx]["Quantity"] = val
        # 5 negative Shipping_Fee_VND
        for idx in [50, 150, 250, 350, 450]:
            base_rows[idx]["Shipping_Fee_VND"] = "-22000"
        # 6 logic conflict rows: Order_Status == 'Hoàn thành' but Return_Reason != ''
        for idx in [21, 101, 181, 261, 341, 421]:
            base_rows[idx]["Order_Status"] = "Hoàn thành"
            base_rows[idx]["Return_Reason"] = "Sai kích cỡ"
        dupes = [dict(base_rows[k * 22]) for k in range(20)]
        all_rows = base_rows + dupes
        rng.shuffle(all_rows)
        df = pd.DataFrame(all_rows, columns=cols)
        meta = {
            "total_rows": 520,
            "duplicate_rows": 20,
            "unique_orders": 500,
            "invalid_blank_cells": 10,
            "bad_qty_rows": 8,  # 2 blank + 4 <=0 + 2 >=100
            "neg_ship_rows": 5,
            "logic_conflict_rows": 6,
            "note": "520 dòng thô (gồm 20 dòng trùng Order_ID -> 500 đơn duy nhất; 10 ô rỗng bất hợp lệ; 4 dòng Quantity <= 0; 2 dòng Quantity >= 100; 5 dòng Shipping_Fee_VND < 0; 6 dòng mâu thuẫn Order_Status = Hoàn thành nhưng có Return_Reason).",
        }
        return df, meta

    # 4. SESSION 04: Biti's Hunter Advanced Cleaning (420 rows, 3 date formats, SKU-Color-Size, messy names & currency)
    if s_key == "04":
        skus = [
            ("HSM0061", "Xanh", 1350000),
            ("HSM0055", "Den", 1290000),
            ("HSM0055", "Xam", 1290000),
            ("HSW0089", "Trang", 999000),
            ("HSW0089", "Hong", 999000),
            ("HSM0072", "Cam", 1450000),
        ]
        sizes = [37, 38, 39, 40, 41, 42, 43]
        regions = ["Miền Bắc", "Miền Trung", "Miền Nam"]
        rows = []
        tot_net = 0
        tot_disc = 0
        for i in range(1, 421):
            m = rng.choices([1, 2, 3], weights=[42, 28, 30])[0]
            d = rng.randint(1, 28)
            dt = datetime.date(2025, m, d)
            sku, col, pr = skus[(i - 1) % len(skus)]
            sz = rng.choices(sizes, weights=[10, 14, 18, 22, 18, 12, 6])[0]
            reg = rng.choices(regions, weights=[36, 18, 46])[0]
            qty = rng.choices([1, 2, 3], weights=[68, 25, 7])[0]
            disc = rng.choice([0, 50000, 100000, 150000]) if m == 1 or rng.random() < 0.45 else 0
            tot_net += qty * pr - disc
            tot_disc += disc
            rows.append({
                "Transaction_ID": f"BH25-{3000 + i}",
                "Order_Date_Raw": fmt_mixed_date(dt, rng),
                "Product_Code_Combo": f"{sku}-{col}-{sz}",
                "Customer_Name_Raw": messy_name(rng),
                "Store_Region": reg,
                "Quantity": str(qty),
                "Unit_Price_Raw": fmt_messy_vnd(pr, rng),
                "Discount_Raw": fmt_messy_vnd(disc, rng),
            })
        df = pd.DataFrame(rows, columns=cols)
        meta = {
            "total_rows": 420,
            "unique_orders": 420,
            "total_pairs": int(df["Quantity"].astype(int).sum()),
            "total_discount_vnd": tot_disc,
            "total_net_revenue_vnd": tot_net,
            "note": "420 giao dịch Quý 1/2025 trộn 3 định dạng ngày (YYYY-MM-DD, DD/MM/YYYY, MM-DD-YYYY), cột gộp SKU-Màu-Size, tên khách hàng dư khoảng trắng và chuỗi tiền tệ chứa 'đ'/'VND'.",
        }
        return df, meta

    # 5. SESSION 05: Biti's Hunter End-to-End Pipeline (540 raw = 520 unique + 20 dupes, 12 invalid Quantity)
    if s_key == "05":
        specs = [
            ("HSM25", "HunterX", "Den", 1390000),
            ("HSM25", "HunterX", "Xam", 1390000),
            ("HSW25", "Street", "Trang", 999000),
            ("HSW25", "Street", "Kem", 999000),
            ("HSM25", "Core", "Xanh", 1150000),
            ("HSM25", "Running", "Cam", 1590000),
        ]
        chans = ["Shopee Mall", "Shopee", "web", "Website", "Cửa hàng", "cua hang", "Store"]
        locs = ["HN", "HCM", "DN", "HP", "CT"]
        base_rows = []
        for i in range(1, 521):
            m = rng.choices([1, 2, 3], weights=[44, 26, 30])[0]
            dt = datetime.date(2025, m, rng.randint(1, 28))
            sku, coll, col, pr = specs[(i - 1) % len(specs)]
            sz = rng.choice([38, 39, 40, 41, 42, 43])
            qty = rng.choices([1, 2, 3], weights=[65, 27, 8])[0]
            disc = rng.choice([0, 50000, 100000])
            st = rng.choices(["Hoàn thành", "hoàn thành", "Đã hủy", "da huy"], weights=[68, 16, 10, 6])[0]
            base_rows.append({
                "Order_ID": f"BHQ1-{4000 + i}",
                "Order_Date_Raw": fmt_mixed_date(dt, rng),
                "Channel_Raw": rng.choice(chans),
                "Customer_Full_Info": f"{messy_name(rng)} | {rng.choice(locs)}",
                "SKU_Spec_Combo": f"{sku}-{coll}-{col}-{sz}",
                "Quantity": str(qty),
                "Unit_Price_Raw": fmt_messy_vnd(pr, rng),
                "Promo_Discount_Raw": fmt_messy_vnd(disc, rng),
                "Order_Status_Raw": st,
            })
        # Inject exact 12 invalid Quantity rows (4 empty, 4 zero, 4 negative)
        bad_q = [(15, ""), (95, ""), (215, ""), (385, ""), (35, "0"), (145, "0"), (265, "0"), (415, "0"), (55, "-1"), (175, "-2"), (295, "-1"), (455, "-1")]
        for idx, val in bad_q:
            base_rows[idx]["Quantity"] = val
        dupes = [dict(base_rows[k * 24]) for k in range(20)]
        all_rows = base_rows + dupes
        rng.shuffle(all_rows)
        df = pd.DataFrame(all_rows, columns=cols)
        valid_rev = 0
        valid_orders = 0
        for r in base_rows:
            qs = r["Quantity"]
            st_clean = "Hoàn thành" if "hoàn" in r["Order_Status_Raw"].lower() else "Đã hủy"
            if qs and int(qs) > 0 and st_clean == "Hoàn thành":
                valid_orders += 1
                valid_rev += int(qs) * parse_vnd_str(r["Unit_Price_Raw"]) - parse_vnd_str(r["Promo_Discount_Raw"])
        meta = {
            "total_rows": 540,
            "duplicate_rows": 20,
            "unique_orders": 520,
            "invalid_qty_rows": 12,
            "valid_completed_orders": valid_orders,
            "valid_net_revenue_vnd": valid_rev,
            "note": "540 dòng thô (gồm 20 dòng trùng Order_ID -> 520 đơn duy nhất; 12 dòng Quantity lỗi [-1, -2, 0, rỗng] cần gắn cờ Valid_Flag).",
        }
        return df, meta

    # 6. SESSION 06: MWG Business Metrics (432 clean rows = 6 months x 3 regions x 4 categories x 6 store sub-clusters)
    if s_key == "06":
        months = [f"2025-0{m}" for m in range(1, 7)]
        regions = ["Miền Bắc", "Miền Trung", "Miền Nam"]
        # Profile: (aov, gross_margin_pct, mkt_pct, opex_pct, base_traffic, base_cvr)
        cat_prof = {
            "Điện thoại": (11500000, 0.145, 0.038, 0.062, 42000, 0.026),
            "Laptop": (17800000, 0.165, 0.042, 0.065, 18500, 0.021),
            "Đồng hồ thông minh": (3800000, 0.255, 0.048, 0.072, 21000, 0.028),
            "Phụ kiện": (480000, 0.420, 0.032, 0.085, 52000, 0.052),
        }
        reg_mult = {"Miền Nam": (1.28, 1.05), "Miền Bắc": (1.05, 1.00), "Miền Trung": (0.68, 0.76)}
        m_growth = [0.92, 0.96, 1.02, 1.06, 1.11, 1.18]
        rows = []
        for m_i, mo in enumerate(months):
            for reg in regions:
                rm_vol, rm_cvr = reg_mult[reg]
                for cat, (aov, gm, mkp, opp, b_traf, b_cvr) in cat_prof.items():
                    for sub in range(6):
                        traf = int(round(b_traf * rm_vol * m_growth[m_i] * rng.uniform(0.90, 1.10)))
                        cvr = b_cvr * rm_cvr * rng.uniform(0.93, 1.07)
                        orders = max(15, int(round(traf * cvr)))
                        new_cust = max(8, int(round(orders * (0.58 if cat == "Phụ kiện" else 0.42) * rng.uniform(0.92, 1.08))))
                        rev = int(round(orders * aov * rng.uniform(0.96, 1.04) / 1000.0) * 1000)
                        cogs = int(round(rev * (1.0 - gm) / 1000.0) * 1000)
                        mkt = int(round(rev * mkp * rng.uniform(0.94, 1.06) / 1000.0) * 1000)
                        opex = int(round(rev * opp * rng.uniform(0.95, 1.05) / 1000.0) * 1000)
                        rows.append({
                            "Month": mo,
                            "Region": reg,
                            "Category": cat,
                            "Website_Traffic": traf,
                            "Total_Orders": orders,
                            "New_Customers": new_cust,
                            "Revenue_VND": rev,
                            "COGS_VND": cogs,
                            "Marketing_Cost_VND": mkt,
                            "Operating_Cost_VND": opex,
                        })
        df = pd.DataFrame(rows, columns=cols)
        tot_rev = int(df["Revenue_VND"].sum())
        tot_gp = int((df["Revenue_VND"] - df["COGS_VND"]).sum())
        tot_np = int((df["Revenue_VND"] - df["COGS_VND"] - df["Marketing_Cost_VND"] - df["Operating_Cost_VND"]).sum())
        meta = {
            "total_rows": 432,
            "total_orders": int(df["Total_Orders"].sum()),
            "total_revenue_vnd": tot_rev,
            "total_gross_profit_vnd": tot_gp,
            "total_net_profit_vnd": tot_np,
            "note": "432 dòng dữ liệu sạch (6 tháng đầu năm 2025 x 3 khu vực x 4 ngành hàng x 6 cụm điểm bán MWG).",
        }
        return df, meta

    # 7. SESSION 07: MWG Q2 Multi-dimensional KPI Matrix (540 clean rows)
    if s_key == "07":
        months = ["2025-04", "2025-05", "2025-06"]
        regions = {
            "Miền Bắc": ["Cụm Nội thành Hà Nội", "Cụm Hải Phòng - Quảng Ninh", "Cụm Bắc Ninh - Thái Nguyên"],
            "Miền Trung": ["Cụm Đà Nẵng - Huế", "Cụm Nghệ An - Thanh Hóa", "Cụm Khánh Hòa - Bình Định"],
            "Miền Nam": ["Cụm Trung tâm TP.HCM", "Cụm Đông Nam Bộ", "Cụm Đồng bằng Sông Cửu Long"],
        }
        s_chans = ["Cửa hàng trực tiếp", "Website MWG", "Sàn TMĐT"]
        cats = {
            "Điện thoại": (10800000, 0.15, 0.035),
            "Laptop": (16900000, 0.17, 0.040),
            "Gia dụng thông minh": (2650000, 0.27, 0.048),
            "Phụ kiện số": (460000, 0.43, 0.030),
        }
        rows = []
        rid = 0
        # 3 months x 9 clusters x 3 channels x 4 categories = 324; repeat across 5 weeks/batches -> take 540 balanced rows (3 months x 9 clusters x 5 sub-batches x 4 cats with rotating channels = 540!)
        for mo in months:
            for reg, cl_list in regions.items():
                for cl in cl_list:
                    for ch in s_chans:
                        for cat, (aov, gm, disc_r) in cats.items():
                            # 1 or 2 sub-batches so 3*9*3*4 = 324 -> let's use 5 categories? No, keep exact categories from seed!
                            pass
        seed_cats = list(dict.fromkeys(seed_df["Product_Category"].tolist()))
        seed_chans = list(dict.fromkeys(seed_df["Sales_Channel"].tolist()))
        seed_clusters_by_reg = {}
        for _, sr in seed_df.iterrows():
            seed_clusters_by_reg.setdefault(sr["Region"], [])
            if sr["Store_Cluster"] not in seed_clusters_by_reg[sr["Region"]]:
                seed_clusters_by_reg[sr["Region"]].append(sr["Store_Cluster"])
        # Build 540 rows by cycling deterministic combinations across 15 weeks of Q2
        combos = []
        for mo in ["2025-04", "2025-05", "2025-06"]:
            for reg, cl_list in seed_clusters_by_reg.items():
                for cl in cl_list:
                    for ch in seed_chans:
                        for cat in seed_cats:
                            combos.append((mo, reg, cl, ch, cat))
        while len(combos) < 540:
            combos.extend(combos[: 540 - len(combos)])
        combos = combos[:540]
        for idx, (mo, reg, cl, ch, cat) in enumerate(combos, 1):
            is_acc = "Phụ kiện" in cat
            is_lap = "Laptop" in cat
            aov = 490000 if is_acc else (17200000 if is_lap else (3900000 if "Đồng hồ" in cat or "Gia dụng" in cat else 11200000))
            gm = 0.42 if is_acc else (0.168 if is_lap else 0.148)
            vis = rng.randint(4500, 26000)
            cvr = rng.uniform(0.035, 0.065) if ch == "Cửa hàng trực tiếp" else rng.uniform(0.018, 0.036)
            comp = max(12, int(round(vis * cvr)))
            canc_rate = rng.uniform(0.11, 0.18) if ch == "Sàn TMĐT" else rng.uniform(0.03, 0.07)
            canc = max(1, int(round(comp * canc_rate)))
            new_c = max(5, int(round(comp * rng.uniform(0.38, 0.62))))
            gross = int(round(comp * aov * rng.uniform(0.95, 1.05) / 1000.0) * 1000)
            disc = int(round(gross * (0.075 if ch == "Sàn TMĐT" else 0.035) / 1000.0) * 1000)
            net_r = gross - disc
            cogs = int(round(net_r * (1.0 - gm) / 1000.0) * 1000)
            mkt = int(round(net_r * (0.068 if ch == "Sàn TMĐT" else 0.038) / 1000.0) * 1000)
            opex = int(round(net_r * (0.072 if ch == "Cửa hàng trực tiếp" else 0.048) / 1000.0) * 1000)
            rows.append({
                "Record_ID": f"MWGQ2-{idx:04d}",
                "Month": mo,
                "Region": reg,
                "Store_Cluster": cl,
                "Sales_Channel": ch,
                "Product_Category": cat,
                "Visits_Traffic": vis,
                "Orders_Completed": comp,
                "Orders_Cancelled": canc,
                "New_Customers": new_c,
                "Gross_Revenue_VND": gross,
                "Discount_VND": disc,
                "COGS_VND": cogs,
                "Marketing_Cost_VND": mkt,
                "Operating_Cost_VND": opex,
            })
        df = pd.DataFrame(rows, columns=cols)
        meta = {
            "total_rows": 540,
            "total_completed_orders": int(df["Orders_Completed"].sum()),
            "total_gross_revenue_vnd": int(df["Gross_Revenue_VND"].sum()),
            "total_net_revenue_vnd": int((df["Gross_Revenue_VND"] - df["Discount_VND"]).sum()),
            "note": "540 bản ghi vận hành sạch Quý 2/2025 của MWG trên 3 kênh, 3 miền và các cụm cửa hàng.",
        }
        return df, meta

    # 8. SESSION 08: FPT Long Châu Midterm Raw (525 raw = 500 unique + 25 dupes, 15 invalid Quantity)
    if s_key == "08":
        sku_combos = list(dict.fromkeys(seed_df["SKU_Group_Combo"].tolist()))
        reg_raws = ["TP.HCM", "HCM", "Hà Nội", "HN", "Đà Nẵng", "DN"]
        chan_raws = ["Nhà thuốc", "nha thuoc", "App Long Châu", "app long chau", "Website LongChau", "LongChau.com"]
        price_map = {}
        for _, sr in seed_df.iterrows():
            p = parse_vnd_str(sr["Unit_Price_Raw"])
            c = parse_vnd_str(sr["COGS_Per_Unit_VND"])
            if p > 0 and c > 0:
                price_map[sr["SKU_Group_Combo"]] = (p, c)
        base_rows = []
        for i in range(1, 501):
            m = rng.choices([1, 2, 3], weights=[30, 33, 37])[0]
            dt = datetime.date(2025, m, rng.randint(1, 28))
            sk = sku_combos[(i - 1) % len(sku_combos)]
            u_pr, u_cogs = price_map.get(sk, (350000, 210000))
            rr = rng.choice(reg_raws)
            rc_tag = "HCM" if "HCM" in rr else ("HN" if "HN" in rr or "Hà" in rr else "DN")
            p_code = f"NT-{rc_tag}-{rng.randint(1, 12):02d}"
            # App Long Châu grows strongly from Month 1 -> Month 3
            if m == 3 and rng.random() < 0.46:
                ch = rng.choice(["App Long Châu", "app long chau"])
            else:
                ch = rng.choice(chan_raws)
            qty = rng.choices([1, 2, 3, 4], weights=[48, 32, 14, 6])[0]
            mkt = rng.choice([12000, 18000, 25000, 40000]) if "Nhà thuốc" not in ch and "nha thuoc" not in ch else rng.choice([5000, 10000, 15000])
            st = rng.choices(["Hoàn thành", "hoàn thành", "Đã hủy", "da huy"], weights=[68, 17, 10, 5])[0]
            base_rows.append({
                "Order_ID": f"LCQ1-{5000 + i}",
                "Order_Date_Raw": fmt_mixed_date(dt, rng),
                "Region_Raw": rr,
                "Pharmacy_Code": p_code,
                "Channel_Raw": ch,
                "SKU_Group_Combo": sk,
                "Customer_Name_Raw": messy_name(rng),
                "Quantity": str(qty),
                "Unit_Price_Raw": fmt_messy_vnd(u_pr, rng),
                "COGS_Per_Unit_VND": str(u_cogs),
                "Marketing_Cost_VND": str(mkt),
                "Order_Status_Raw": st,
            })
        # 15 invalid Quantity rows (5 empty, 5 zero, 5 negative)
        for idx, val in [(14, ""), (114, ""), (214, ""), (314, ""), (414, ""), (28, "0"), (128, "0"), (228, "0"), (328, "0"), (428, "0"), (42, "-1"), (142, "-2"), (242, "-1"), (342, "-1"), (442, "-2")]:
            base_rows[idx]["Quantity"] = val
        dupes = [dict(base_rows[k * 19]) for k in range(25)]
        all_rows = base_rows + dupes
        rng.shuffle(all_rows)
        df = pd.DataFrame(all_rows, columns=cols)
        valid_rev = 0
        valid_cnt = 0
        for r in base_rows:
            qs = r["Quantity"]
            if qs and int(qs) > 0 and "hoàn" in r["Order_Status_Raw"].lower():
                valid_cnt += 1
                valid_rev += int(qs) * parse_vnd_str(r["Unit_Price_Raw"])
        meta = {
            "total_rows": 525,
            "duplicate_rows": 25,
            "unique_orders": 500,
            "invalid_qty_rows": 15,
            "valid_completed_orders": valid_cnt,
            "valid_revenue_vnd": valid_rev,
            "note": "525 dòng thô Quý 1/2025 của FPT Long Châu (gồm 25 dòng trùng Order_ID -> 500 đơn duy nhất; 15 dòng Quantity lỗi [-1, -2, 0, rỗng]).",
        }
        return df, meta

    # 9. SESSION 09: Vinamilk Pivot Table (600 rows = 570 Hoàn thành + 30 Đã hủy/Điều chỉnh)
    if s_key == "09":
        reg_provs = {
            "Miền Nam": ["TP.HCM", "Bình Dương", "Đồng Nai", "Cần Thơ"],
            "Miền Bắc": ["Hà Nội", "Hải Phòng", "Quảng Ninh", "Bắc Ninh"],
            "Miền Trung": ["Đà Nẵng", "Nghệ An", "Khánh Hòa", "Thanh Hóa"],
        }
        chans = list(dict.fromkeys(seed_df["Channel"].tolist()))
        plines = {
            "Sữa tươi": (0.42, 0.31),
            "Sữa chua": (0.24, 0.36),
            "Sữa bột trẻ em": (0.20, 0.47),
            "Sữa hạt & Dinh dưỡng": (0.14, 0.41),
        }
        quarters = ["Q1-2025", "Q2-2025", "Q3-2025", "Q4-2025"]
        rows = []
        for i in range(1, 601):
            q_i = (i - 1) % 4
            qtr = quarters[q_i]
            reg = rng.choices(list(reg_provs.keys()), weights=[46, 34, 20])[0]
            prov = rng.choices(reg_provs[reg], weights=[48, 20, 18, 14])[0]
            ch = rng.choices(chans, weights=[50, 32, 18])[0]
            pl = rng.choices(list(plines.keys()), weights=[38, 25, 20, 17])[0]
            _, gm = plines[pl]
            # E-commerce surges strongly from Q1 to Q4, especially in Sữa bột trẻ em & Sữa hạt
            q_mult = 1.0 + q_i * (0.32 if "E-commerce" in ch else (0.08 if "MT" in ch else 0.04))
            if pl == "Sữa bột trẻ em" and q_i >= 2:
                q_mult *= 1.18
            base_cartons = rng.randint(380, 1450)
            if prov in ("TP.HCM", "Hà Nội"):
                base_cartons = int(base_cartons * 1.45)
            cartons = int(round(base_cartons * q_mult))
            price_per_carton_mil = 0.38 if pl == "Sữa tươi" else (0.34 if pl == "Sữa chua" else (1.15 if pl == "Sữa bột trẻ em" else 0.52))
            rev_mil = round(cartons * price_per_carton_mil * rng.uniform(0.96, 1.04), 2)
            gp_mil = round(rev_mil * gm * rng.uniform(0.97, 1.03), 2)
            st = "Đã hủy/Điều chỉnh" if i <= 30 else "Hoàn thành"
            rows.append({
                "Record_ID": f"VNM25-{i:04d}",
                "Quarter": qtr,
                "Region": reg,
                "Province": prov,
                "Channel": ch,
                "Product_Line": pl,
                "Units_Sold_Cartons": cartons,
                "Revenue_Million_VND": rev_mil,
                "Gross_Profit_Million_VND": gp_mil,
                "Order_Status": st,
            })
        rng.shuffle(rows)
        df = pd.DataFrame(rows, columns=cols)
        df_ok = df[df["Order_Status"] == "Hoàn thành"]
        meta = {
            "total_rows": 600,
            "completed_rows": 570,
            "cancelled_rows": 30,
            "completed_revenue_mil": round(float(df_ok["Revenue_Million_VND"].sum()), 2),
            "completed_gp_mil": round(float(df_ok["Gross_Profit_Million_VND"].sum()), 2),
            "note": "600 bản ghi doanh số năm 2025 của Vinamilk (gồm đúng 570 bản ghi 'Hoàn thành' và 30 bản ghi 'Đã hủy/Điều chỉnh' cần lọc qua Pivot Filter).",
        }
        return df, meta

    # 10. SESSION 10: Sunhouse Shopee Campaign Visualization (480 clean rows)
    if s_key == "10":
        pgroups = list(dict.fromkeys(seed_df["Product_Group"].tolist()))
        ctypes = list(dict.fromkeys(seed_df["Campaign_Type"].tolist()))
        months = [f"2025-{m:02d}" for m in range(1, 13)]
        rows = []
        # 12 months x 4 product groups x 10 campaign batches (cycling ctypes) = 480 rows
        for m_i, mo in enumerate(months, 1):
            s_mult = 1.45 if m_i in (1, 11, 12) else (1.22 if m_i in (9, 10) else 0.92)
            for pg in pgroups:
                for b in range(10):
                    ct = ctypes[b % len(ctypes)]
                    sess = int(round(rng.randint(8500, 24000) * s_mult))
                    cvr = rng.uniform(0.014, 0.024) if "Livestream" in ct else rng.uniform(0.008, 0.016)
                    ords = max(15, int(round(sess * cvr)))
                    aov_mil = 1.48 if "Nồi chiên" in pg else (1.72 if "Bếp" in pg or "Lọc" in pg else 0.78)
                    rev = round(ords * aov_mil * rng.uniform(0.95, 1.05), 1)
                    ad_r = rng.uniform(0.18, 0.23) if "Flash" in ct or "Ngày đôi" in ct else rng.uniform(0.09, 0.14)
                    ad = round(rev * ad_r, 1)
                    np_r = rng.uniform(0.09, 0.14) if "Flash" in ct or "Ngày đôi" in ct else rng.uniform(0.16, 0.22)
                    np_val = round(rev * np_r, 1)
                    rows.append({
                        "Month": mo,
                        "Product_Group": pg,
                        "Campaign_Type": ct,
                        "Sessions": sess,
                        "Orders": ords,
                        "Revenue_Million_VND": rev,
                        "Ad_Spend_Million_VND": ad,
                        "Net_Profit_Million_VND": np_val,
                    })
        df = pd.DataFrame(rows, columns=cols)
        meta = {
            "total_rows": 480,
            "total_orders": int(df["Orders"].sum()),
            "total_revenue_mil": round(float(df["Revenue_Million_VND"].sum()), 1),
            "total_ad_spend_mil": round(float(df["Ad_Spend_Million_VND"].sum()), 1),
            "total_net_profit_mil": round(float(df["Net_Profit_Million_VND"].sum()), 1),
            "note": "480 bản ghi chiến dịch Sunhouse Mall trên Shopee xuyên suốt 12 tháng năm 2025.",
        }
        return df, meta

    # 11. SESSION 11: Sunhouse Full Year Dashboard (576 clean rows = 12 months x 4 groups x 3 traffic sources x 4 weekly batches)
    if s_key == "11":
        pgroups = list(dict.fromkeys(seed_df["Product_Group"].tolist()))
        tsources = list(dict.fromkeys(seed_df["Traffic_Source"].tolist()))
        rows = []
        for m_i in range(1, 13):
            mo = f"2025-{m_i:02d}"
            qtr = f"Q{(m_i - 1) // 3 + 1}-2025"
            is_q4 = m_i >= 10
            vol_mult = 1.62 if is_q4 else (1.15 if m_i in (1, 6, 9) else 0.90)
            for pg in pgroups:
                for ts in tsources:
                    for wk in range(4):
                        imp = int(round(rng.randint(55000, 145000) * vol_mult))
                        ctr = rng.uniform(0.042, 0.068)
                        clk = int(round(imp * ctr))
                        cvr = rng.uniform(0.016, 0.028)
                        ords = max(12, int(round(clk * cvr)))
                        aov_mil = 1.46 if "Nồi chiên" in pg else (1.68 if "Bếp" in pg or "Máy lọc" in pg else 0.84)
                        rev = round(ords * aov_mil, 1)
                        cogs = round(rev * 0.61, 1)
                        # Q4 ad spend & platform promo fee surge, squeezing net margin
                        ad_pct = (0.205 if is_q4 else 0.145) if "Ads" in ts else ((0.115 if is_q4 else 0.085) if "Live" in ts else 0.052)
                        ad = round(rev * ad_pct, 1)
                        pfee = round(rev * (0.105 if is_q4 else 0.085), 1)
                        net_p = round(rev - cogs - ad - pfee, 1)
                        rows.append({
                            "Month": mo,
                            "Quarter": qtr,
                            "Product_Group": pg,
                            "Traffic_Source": ts,
                            "Impressions": imp,
                            "Clicks": clk,
                            "Orders": ords,
                            "Revenue_Million_VND": rev,
                            "COGS_Million_VND": cogs,
                            "Ad_Spend_Million_VND": ad,
                            "Platform_Fee_Million_VND": pfee,
                            "Net_Profit_Million_VND": net_p,
                        })
        df = pd.DataFrame(rows, columns=cols)
        meta = {
            "total_rows": 576,
            "total_orders": int(df["Orders"].sum()),
            "total_revenue_mil": round(float(df["Revenue_Million_VND"].sum()), 1),
            "total_net_profit_mil": round(float(df["Net_Profit_Million_VND"].sum()), 1),
            "note": "576 bản ghi vận hành cả năm 2025 (12 tháng x 4 nhóm hàng x 3 nguồn traffic x 4 tuần/tháng) của Sunhouse Mall.",
        }
        return df, meta

    # 12. SESSION 12: The Coffee House Loyalty & Retention Storytelling (540 clean rows)
    if s_key == "12":
        city_clusters = [
            ("TP.HCM", "Quận 1 - Văn phòng"),
            ("TP.HCM", "Quận 7 - Khu dân cư"),
            ("TP.HCM", "Thủ Đức - Đại học"),
            ("Hà Nội", "Cầu Giấy - Văn phòng"),
            ("Hà Nội", "Đống Đa - Đại học"),
            ("Đà Nẵng", "Hải Châu - Trung tâm"),
        ]
        slots = list(dict.fromkeys(seed_df["Peak_Time_Slot"].tolist()))
        tiers = list(dict.fromkeys(seed_df["Member_Tier"].tolist()))
        months = [f"2025-{m:02d}" for m in range(1, 11)]  # 10 months x 6 clusters x 3 slots x 3 tiers = 540 rows!
        # Wait: keep 6 months (2025-01..2025-06) if lab mentions '6 tháng đầu năm 2025 (2025-01 đến 2025-06)'!
        # YES! Lab S12 line 25 says: "Trong 6 tháng đầu năm 2025 (2025-01 đến 2025-06)"!
        # So 6 months x 10 city-clusters x 3 slots x 3 tiers = 540 rows! Perfect!!
        city_clusters_10 = [
            ("TP.HCM", "Quận 1 - Văn phòng"),
            ("TP.HCM", "Quận 3 - Văn phòng"),
            ("TP.HCM", "Quận 7 - Khu dân cư"),
            ("TP.HCM", "Bình Thạnh - Đại học"),
            ("TP.HCM", "Thủ Đức - Khu công nghệ"),
            ("Hà Nội", "Cầu Giấy - Văn phòng"),
            ("Hà Nội", "Hoàn Kiếm - Trung tâm"),
            ("Hà Nội", "Đống Đa - Đại học"),
            ("Đà Nẵng", "Hải Châu - Trung tâm"),
            ("Đà Nẵng", "Sơn Trà - Du lịch"),
        ]
        rows = []
        for m_i in range(1, 7):
            mo = f"2025-0{m_i}"
            for city, cl in city_clusters_10:
                is_office = "Văn phòng" in cl
                for sl in slots:
                    is_morning_peak = "Sáng" in sl
                    for tr in tiers:
                        is_new = "Mới" in tr
                        is_vip = "Vàng" in tr
                        act = rng.randint(750, 1550) if is_new else (rng.randint(380, 780) if is_vip else rng.randint(520, 1100))
                        # Office morning peak suffers rising wait time from M1->M6, hurting CSAT & New Member retention
                        if is_office and is_morning_peak:
                            wait = round(5.5 + m_i * 1.15 + rng.uniform(-0.3, 0.4), 1)
                        else:
                            wait = round(4.2 + rng.uniform(-0.4, 0.8), 1)
                        csat = round(max(2.9, min(4.9, 4.85 - max(0.0, wait - 4.5) * 0.22 + (0.15 if is_vip else 0.0))), 1)
                        base_ret = 91.5 if is_vip else (84.0 if not is_new else 76.0)
                        ret = round(max(48.0, min(95.5, base_ret - max(0.0, wait - 5.0) * (3.6 if is_new else 1.2) + rng.uniform(-1.2, 1.2))), 1)
                        churn = round(100.0 - ret, 1)
                        freq = 3.4 if is_vip else (2.1 if not is_new else 1.25)
                        rep_ord = int(round(act * freq * (ret / 85.0)))
                        aov = 94000 if is_vip else (72000 if not is_new else 58000)
                        rev_mil = round(rep_ord * aov / 1e6, 1)
                        rows.append({
                            "Month": mo,
                            "City": city,
                            "Store_Cluster": cl,
                            "Peak_Time_Slot": sl,
                            "Member_Tier": tr,
                            "Active_Members": act,
                            "Repeat_Orders": rep_ord,
                            "Avg_Order_Value_VND": aov,
                            "Revenue_Million_VND": rev_mil,
                            "Retention_Rate_Pct": ret,
                            "Churn_Rate_Pct": churn,
                            "Avg_Wait_Time_Min": wait,
                            "CSAT_Score_5": csat,
                        })
        df = pd.DataFrame(rows, columns=cols)
        meta = {
            "total_rows": 540,
            "total_repeat_orders": int(df["Repeat_Orders"].sum()),
            "total_revenue_mil": round(float(df["Revenue_Million_VND"].sum()), 1),
            "avg_wait_min": round(float(df["Avg_Wait_Time_Min"].mean()), 2),
            "note": "540 bản ghi sạch trong 6 tháng đầu năm 2025 (6 tháng x 10 cụm cửa hàng tại 3 thành phố x 3 khung giờ x 3 hạng thẻ hội viên The Coffee House).",
        }
        return df, meta

    # 13. SESSION 13: CellphoneS End-to-End Business Case (624 raw = 600 unique + 24 dupes, 12 invalid Quantity)
    if s_key == "13":
        sku_list = [
            ("Smartphone-IP16", 22500000, 0.85),
            ("Smartphone-S25", 19800000, 0.84),
            ("Laptop-MACM3", 27900000, 0.83),
            ("Laptop-ASUSVIVO", 15900000, 0.82),
            ("Tablet-IPAD", 13500000, 0.81),
            ("PhuKien-TAINGHE", 1650000, 0.58),
            ("PhuKien-SAC", 890000, 0.54),
        ]
        regs = ["TP.HCM", "HCM", "Hà Nội", "HN", "Đà Nẵng", "DN"]
        chans = ["Cửa hàng trực tiếp", "Cua hang", "Website & Online", "Online", "Sàn TMĐT", "Shopee"]
        segs = list(dict.fromkeys(seed_df["Customer_Segment"].tolist()))
        base_rows = []
        for i in range(1, 601):
            m = rng.randint(1, 6)
            dt = datetime.date(2025, m, rng.randint(1, 28))
            ch = rng.choice(chans)
            is_web = ch in ("Website & Online", "Online")
            is_store = ch in ("Cửa hàng trực tiếp", "Cua hang")
            # Q2 Website surges in Smartphone Flash Sale (thin margin, high MKT cost, low warranty attach)
            if m >= 4 and is_web:
                sk, pr, cogs_r = rng.choices(sku_list, weights=[34, 30, 10, 8, 8, 5, 5])[0]
                warr = rng.choices(["Yes", "No"], weights=[16, 84])[0]
                mkt_r = rng.uniform(0.068, 0.095)
            elif is_store:
                sk, pr, cogs_r = rng.choices(sku_list, weights=[20, 18, 14, 12, 12, 12, 12])[0]
                warr = rng.choices(["Yes", "No"], weights=[54, 46])[0]
                mkt_r = rng.uniform(0.022, 0.038)
            else:
                sk, pr, cogs_r = rng.choices(sku_list, weights=[24, 22, 12, 10, 10, 11, 11])[0]
                warr = rng.choices(["Yes", "No"], weights=[24, 76])[0]
                mkt_r = rng.uniform(0.048, 0.072)
            qty = rng.choices([1, 2, 3], weights=[70, 22, 8])[0]
            if warr == "Yes":
                cogs_r -= 0.045  # higher blended gross margin with extended warranty
            rev_line = qty * pr
            cogs_line = int(round(rev_line * cogs_r / 1000.0) * 1000)
            mkt_line = int(round(rev_line * mkt_r / 1000.0) * 1000)
            st = rng.choices(["Hoàn thành", "hoàn thành", "Đã hủy"], weights=[72, 16, 12])[0]
            base_rows.append({
                "Order_ID": f"CPS25-{6000 + i}",
                "Order_Date_Raw": fmt_mixed_date(dt, rng),
                "Region_Raw": rng.choice(regs),
                "Channel_Raw": ch,
                "Category_SKU_Combo": sk,
                "Customer_Segment": rng.choice(segs),
                "Quantity": str(qty),
                "Unit_Price_Raw": fmt_messy_vnd(pr, rng),
                "COGS_VND": str(cogs_line),
                "Marketing_Cost_VND": str(mkt_line),
                "Warranty_Attach": warr,
                "Order_Status_Raw": st,
            })
        # 12 invalid Quantity rows (4 negative, 4 zero, 4 empty)
        for idx, val in [(18, "-1"), (168, "-1"), (318, "-2"), (468, "-1"), (36, "0"), (186, "0"), (336, "0"), (486, "0"), (54, ""), (204, ""), (354, ""), (504, "")]:
            base_rows[idx]["Quantity"] = val
        dupes = [dict(base_rows[k * 23]) for k in range(24)]
        all_rows = base_rows + dupes
        rng.shuffle(all_rows)
        df = pd.DataFrame(all_rows, columns=cols)
        valid_rev = 0
        valid_cnt = 0
        for r in base_rows:
            qs = r["Quantity"]
            if qs and int(qs) > 0 and "hoàn" in r["Order_Status_Raw"].lower():
                valid_cnt += 1
                valid_rev += int(qs) * parse_vnd_str(r["Unit_Price_Raw"])
        meta = {
            "total_rows": 624,
            "duplicate_rows": 24,
            "unique_orders": 600,
            "invalid_qty_rows": 12,
            "valid_completed_orders": valid_cnt,
            "valid_revenue_vnd": valid_rev,
            "note": "624 dòng giao dịch thô 6 tháng đầu năm 2025 của CellphoneS (gồm 24 dòng trùng Order_ID -> 600 đơn duy nhất; 12 dòng Quantity lỗi [-1, -2, 0, rỗng]).",
        }
        return df, meta

    # 14. SESSION 14: PNJ Final Capstone (750 raw = 720 unique + 30 dupes, 16 invalid Quantity)
    if s_key == "14":
        colls = [
            ("KimCuong-KC01", 36500000, 0.58, "Khách VIP & Đầu tư"),
            ("KimCuong-KC02", 48000000, 0.56, "Khách VIP & Đầu tư"),
            ("Vang18K-VG01", 14200000, 0.72, "Khách Gia đình & Cưới"),
            ("Vang18K-VG02", 18500000, 0.71, "Khách Gia đình & Cưới"),
            ("BacSilver-BS03", 1850000, 0.52, "Gen Z & Millennial"),
            ("BacSilver-BS04", 2450000, 0.51, "Gen Z & Millennial"),
            ("QuaTang-QT04", 5800000, 0.64, "Khách Gia đình & Cưới"),
        ]
        regs_map = [
            ("TP.HCM", ["TP.HCM", "HCM"]),
            ("Hà Nội & Miền Bắc", ["Hà Nội & Miền Bắc", "HN"]),
            ("Miền Trung", ["Miền Trung", "Đà Nẵng"]),
            ("Miền Tây", ["Miền Tây", "Cần Thơ"]),
        ]
        base_rows = []
        for i in range(1, 721):
            m = rng.choices(
                list(range(1, 13)),
                weights=[13, 14, 7, 7, 5, 5, 5, 7, 7, 9, 10, 11],
            )[0]
            dt = datetime.date(2025, m, rng.randint(1, 28))
            reg_clean, reg_variants = rng.choices(regs_map, weights=[38, 30, 16, 16])[0]
            rr = rng.choice(reg_variants)
            # Miền Tây & Miền Trung have huge O2O gap (mostly store, very little online)
            if reg_clean in ("Miền Tây", "Miền Trung"):
                ch = rng.choices(["Cửa hàng PNJ", "cua hang pnj", "Website PNJ.com.vn", "Sàn TMĐT Mall"], weights=[68, 18, 9, 5])[0]
            else:
                ch = rng.choices(["Cửa hàng PNJ", "cua hang pnj", "Website PNJ.com.vn", "pnj.com.vn", "Sàn TMĐT Mall", "TMĐT"], weights=[38, 10, 18, 6, 20, 8])[0]
            is_tmdt = "TMĐT" in ch
            if is_tmdt:
                sk, pr, cogs_r, default_seg = rng.choices(colls, weights=[5, 3, 15, 12, 32, 23, 10])[0]
            else:
                sk, pr, cogs_r, default_seg = rng.choices(colls, weights=[20, 15, 20, 16, 10, 9, 10])[0]
            seg = default_seg if rng.random() < 0.75 else rng.choice(["Khách VIP & Đầu tư", "Gen Z & Millennial", "Khách Gia đình & Cưới"])
            qty = rng.choices([1, 2, 3], weights=[72, 21, 7])[0]
            gross = qty * pr
            # Off-peak months 5-7 on Sàn TMĐT Mall suffer heavy discount + high marketing burn
            if m in (5, 6, 7) and is_tmdt:
                disc = int(round(gross * rng.uniform(0.14, 0.20) / 10000.0) * 10000)
                mkt = int(round(gross * rng.uniform(0.15, 0.22) / 10000.0) * 10000)
            else:
                disc = int(round(gross * rng.uniform(0.02, 0.06) / 10000.0) * 10000)
                mkt = int(round(gross * rng.uniform(0.035, 0.075) / 10000.0) * 10000)
            cogs = int(round(gross * cogs_r / 10000.0) * 10000)
            st = rng.choices(["Hoàn thành", "hoàn thành", "Đã hủy"], weights=[73, 15, 12])[0]
            base_rows.append({
                "Order_ID": f"PNJ25-{7000 + i}",
                "Order_Date_Raw": fmt_mixed_date(dt, rng),
                "Region_Raw": rr,
                "Channel_Raw": ch,
                "Collection_SKU_Combo": sk,
                "Customer_Segment": seg,
                "Quantity": str(qty),
                "Unit_Price_Raw": fmt_messy_vnd(pr, rng),
                "Discount_VND": str(disc),
                "COGS_VND": str(cogs),
                "Marketing_Cost_VND": str(mkt),
                "Order_Status_Raw": st,
            })
        # 16 invalid Quantity rows: 5 negative (-1), 5 zero (0), 6 empty ("")
        bad_pnj = (
            [(20 + k * 90, "-1") for k in range(5)]
            + [(45 + k * 90, "0") for k in range(5)]
            + [(70 + k * 90, "") for k in range(6)]
        )
        for idx, val in bad_pnj:
            base_rows[idx]["Quantity"] = val
        dupes = [dict(base_rows[k * 22]) for k in range(30)]
        all_rows = base_rows + dupes
        rng.shuffle(all_rows)
        df = pd.DataFrame(all_rows, columns=cols)
        valid_net = 0
        valid_cnt = 0
        for r in base_rows:
            qs = r["Quantity"]
            if qs and int(qs) > 0 and "hoàn" in r["Order_Status_Raw"].lower():
                valid_cnt += 1
                gross = int(qs) * parse_vnd_str(r["Unit_Price_Raw"])
                valid_net += gross - int(r["Discount_VND"])
        meta = {
            "total_rows": 750,
            "duplicate_rows": 30,
            "unique_orders": 720,
            "invalid_qty_rows": 16,
            "empty_qty_rows": 6,
            "valid_completed_orders": valid_cnt,
            "valid_net_revenue_vnd": valid_net,
            "note": "750 dòng giao dịch thô cả năm 2025 của PNJ (gồm 30 dòng trùng Order_ID -> 720 đơn duy nhất; 16 dòng Quantity lỗi gồm 5 dòng âm, 5 dòng bằng 0 và 6 ô rỗng).",
        }
        return df, meta

    raise ValueError(f"Unknown session {s_key}")


def build_master_and_btvn_csvs(s_key: str, rng: random.Random) -> tuple:
    """
    Generates:
    - df_master (24-48 rows): Master reference table for BTTH & BT1
    - df_bt2 (380-440 rows): Full realistic dataset for BTVN BT2 (M1..M5)
    - df_bt3 (360-420 rows): Full realistic dataset for BTVN BT3 (M1..M5)
    """
    # Master Reference Table (30 rows universal structured dimension per session)
    spec = SESSION_SPECS[s_key]
    ent1, _ = spec["bt1_ent"]
    ent2, _ = spec["bt2_ent"]
    ent3, _ = spec["bt3_ent"]

    # Build bespoke Master Reference CSV per session
    m_rows = []
    regions = ["Miền Bắc", "Miền Trung", "Miền Nam"]
    for idx in range(1, 31):
        m_rows.append({
            "Ref_Code": f"REF-S{s_key}-{idx:02d}",
            "Enterprise": ent1,
            "Region": regions[(idx - 1) % 3],
            "Unit_Or_Category": f"Nhóm chuẩn {((idx - 1) % 5) + 1:02d}",
            "Standard_Benchmark_Value": (idx % 6 + 3) * 150000,
            "Target_Margin_Pct": round(18.0 + (idx % 7) * 3.5, 1),
            "Max_Error_Threshold_Pct": 2.0,
            "SLA_Target_Note": "Chuẩn đối soát vận hành 2025",
        })
    df_master = pd.DataFrame(m_rows)

    # Build Dataset B (BT2: 400 rows) & Dataset C (BT3: 380 rows) tailored to Session skill!
    is_cleaning_session = s_key in ("02", "03", "04", "05", "08", "13")
    is_advanced_str = s_key in ("04", "05", "08", "13", "14")

    def gen_enterprise_table(ent_name: str, prefix: str, n_rows: int, dirty: bool, adv_str: bool) -> pd.DataFrame:
        chans_clean = ["Cửa hàng Flagship", "Website Chính thức", "Shopee Mall", "TikTok Shop"]
        chans_messy = ["Cửa hàng Flagship", "cua hang", "Website Chính thức", "web", "Shopee Mall", "Shopee", "TikTok Shop"]
        regs_clean = ["Hà Nội", "TP.HCM", "Đà Nẵng", "Hải Phòng", "Cần Thơ"]
        regs_messy = ["Hà Nội", "HN", "TP.HCM", "HCM", "Đà Nẵng", "DN", "Hải Phòng", "Cần Thơ"]
        lines = [
            ("SP01-ChuLuc", "Dòng Chủ lực Cao cấp", 680000, 0.58),
            ("SP02-PhoThong", "Dòng Phổ thông Bán chạy", 350000, 0.64),
            ("SP03-MoiRaMat", "Dòng Mới Ra mắt 2025", 520000, 0.55),
            ("SP04-PhuKienCombo", "Nhóm Phụ kiện & Combo", 190000, 0.48),
        ]
        notes_pool = [
            "Khách hài lòng tốc độ phục vụ",
            "Phản hồi giao chậm giờ cao điểm",
            "Yêu cầu tư vấn đổi kích cỡ/quy cách",
            "Đặt mua lặp lại qua chương trình ưu đãi",
            "Cần kiểm tra đồng bộ mã khuyến mãi",
        ]
        base_n = n_rows - 16 if dirty else n_rows
        t_rows = []
        for i in range(1, base_n + 1):
            m = ((i - 1) % 12) + 1
            qtr = f"Q{(m - 1) // 3 + 1}-2025"
            dt = datetime.date(2025, m, rng.randint(1, 28))
            sk_code, sk_name, u_price, cogs_r = lines[(i - 1) % len(lines)]
            qty = rng.choices([1, 2, 3, 4, 5], weights=[40, 30, 16, 9, 5])[0]
            ch = rng.choice(chans_messy if dirty else chans_clean)
            rg = rng.choice(regs_messy if dirty else regs_clean)
            disc = rng.choice([0, 20000, 50000]) if rng.random() < 0.45 else 0
            gross = qty * u_price
            net_rev = gross - disc
            cogs = int(round(gross * cogs_r / 1000.0) * 1000)
            mkt = int(round(net_rev * rng.uniform(0.04, 0.14) / 1000.0) * 1000)
            visits = max(qty * 15, int(round(qty * rng.uniform(28, 75))))
            rating = round(rng.uniform(3.6, 5.0), 1)
            st = rng.choices(
                ["Hoàn thành", "hoàn thành", "Hoàn trả", "Đã hủy"] if dirty else ["Hoàn thành", "Hoàn trả", "Đã hủy"],
                weights=[68, 12, 10, 10] if dirty else [82, 9, 9],
            )[0]
            t_rows.append({
                "Record_ID": f"{prefix}-{1000 + i}",
                "Order_Date": fmt_mixed_date(dt, rng) if adv_str else dt.strftime("%Y-%m-%d"),
                "Quarter": qtr,
                "Region": rg,
                "Sales_Channel": ch,
                "Product_Combo": f"{sk_code}-{['SizeM', 'SizeL', 'TieuChuan'][i % 3]}" if adv_str else sk_name,
                "Customer_Name": messy_name(rng) if adv_str else clean_name(rng),
                "Traffic_Visits": visits,
                "Quantity": str(qty) if dirty else qty,
                "Unit_Price_VND": fmt_messy_vnd(u_price, rng) if adv_str else u_price,
                "Discount_VND": disc,
                "Net_Revenue_VND": net_rev,
                "COGS_VND": cogs,
                "Marketing_Cost_VND": mkt,
                "Customer_Rating_5": rating,
                "Order_Status": st,
                "Customer_Note": rng.choice(notes_pool),
            })
        if dirty:
            # Inject 6 blanks/bad quantities + 16 duplicate rows -> exact n_rows
            for idx, bad_q in [(12, ""), (72, ""), (132, "0"), (192, "-1"), (252, "-2"), (312, "0")]:
                t_rows[idx]["Quantity"] = bad_q
            for idx in [24, 104, 184, 264]:
                t_rows[idx]["Region"] = ""
            dupes = [dict(t_rows[k * 18]) for k in range(16)]
            t_rows.extend(dupes)
            rng.shuffle(t_rows)
        return pd.DataFrame(t_rows)

    p2 = re.sub(r"[^A-Z0-9]", "", ent2.upper())[:4] or f"B{s_key}"
    p3 = re.sub(r"[^A-Z0-9]", "", ent3.upper())[:4] or f"C{s_key}"
    df_bt2 = gen_enterprise_table(ent2, f"{p2}{s_key}", 400, is_cleaning_session, is_advanced_str)
    df_bt3 = gen_enterprise_table(ent3, f"{p3}{s_key}", 380, is_cleaning_session, is_advanced_str)
    return df_master, df_bt2, df_bt3


def write_data_dictionary(s_key: str, ds_dir: str, dfs: dict, primary_meta: dict) -> str:
    spec = SESSION_SPECS[s_key]
    p_name = spec["primary_csv"]
    m_name = spec["master_csv"]
    b2_name = spec["bt2_csv"]
    b3_name = spec["bt3_csv"]

    df_p, df_m, df_2, df_3 = dfs[p_name], dfs[m_name], dfs[b2_name], dfs[b3_name]

    def summarize_bt_df(cname: str, df_x: pd.DataFrame, ent_label: str) -> str:
        tot_r = len(df_x)
        uniq_r = df_x["Record_ID"].nunique()
        dupes = tot_r - uniq_r
        q_num = pd.to_numeric(df_x["Quantity"], errors="coerce")
        valid_mask = (q_num > 0) & (df_x["Order_Status"].str.lower().str.contains("hoàn thành", na=False))
        valid_cnt = int(valid_mask.sum())
        valid_net = int(pd.to_numeric(df_x.loc[valid_mask, "Net_Revenue_VND"], errors="coerce").fillna(0).sum())
        if dupes > 0:
            return (
                f"- **`{cname}` ({ent_label}):** Tổng **{tot_r:,} dòng thô** (gồm **{dupes} dòng trùng `Record_ID`** -> "
                f"**{uniq_r:,} bản ghi duy nhất**); số đơn `Hoàn thành` có `Quantity > 0` đạt **{valid_cnt:,} đơn**, "
                f"tổng `Net_Revenue_VND` hợp lệ = **{valid_net:,} VNĐ**."
            )
        return (
            f"- **`{cname}` ({ent_label}):** Tổng **{tot_r:,} dòng sạch** (`0` trùng lặp); "
            f"số đơn `Hoàn thành` đạt **{valid_cnt:,} đơn**, tổng `Net_Revenue_VND` = **{valid_net:,} VNĐ**."
        )

    p_ct_lines = [f"- **`{p_name}` ({spec['bt1_ent'][0]}):** {primary_meta['note']}"]
    for k, v in primary_meta.items():
        if k in ("note", "total_rows"):
            continue
        if isinstance(v, int):
            p_ct_lines.append(f"  - `{k}`: **{v:,}**")
        elif isinstance(v, float):
            p_ct_lines.append(f"  - `{k}`: **{v:,.2f}**")

    col_rows_p = "\n".join(
        f"| {idx} | `{c}` | `{str(df_p[c].iloc[0])[:38]}` | Trường dữ liệu nghiệp vụ chính phục vụ bài thực hành {spec['bt1_ent'][0]} |"
        for idx, c in enumerate(df_p.columns, 1)
    )
    col_rows_bt = "\n".join(
        f"| {idx} | `{c}` | `{str(df_2[c].iloc[0])[:38]}` | Trường dữ liệu chuẩn phục vụ phân tích BTVN (`{b2_name}`, `{b3_name}`) |"
        for idx, c in enumerate(df_2.columns, 1)
    )

    dd_md = f"""# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session {s_key}

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: {spec['folder']}
### Chuẩn đầu ra: {spec['clo']}

---

### 1. Danh mục bộ dữ liệu quy mô lớn trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`{p_name}`** | {spec['bt1_ent'][0]} | **{len(df_p):,} dòng × {len(df_p.columns)} cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm bài tập về nhà `BT1` (`M1..M5`) |
| **`{m_name}`** | {spec['bt1_ent'][0]} | **{len(df_m):,} dòng × {len(df_m.columns)} cột** | Bảng danh mục tham chiếu chuẩn (`Master / Benchmark`) cho `BTTH` & `BT1` |
| **`{b2_name}`** | {spec['bt2_ent'][0]} | **{len(df_2):,} dòng × {len(df_2.columns)} cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`{b3_name}`** | {spec['bt3_ent'][0]} | **{len(df_3):,} dòng × {len(df_3.columns)} cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`{p_name}`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
{col_rows_p}

</div>

---

### 3. Đặc tả cấu trúc trường dữ liệu bộ BTVN mở rộng (`{b2_name}` & `{b3_name}`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
{col_rows_bt}

</div>

---

### 4. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals)
{chr(10).join(p_ct_lines)}
- **`{m_name}` (Bảng tham chiếu chuẩn):** Tổng **{len(df_m):,} dòng danh mục chuẩn** (`Ref_Code` từ `REF-S{s_key}-01` đến `REF-S{s_key}-{len(df_m):02d}`).
{summarize_bt_df(b2_name, df_2, spec['bt2_ent'][0])}
{summarize_bt_df(b3_name, df_3, spec['bt3_ent'][0])}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
"""
    dd_path = os.path.join(ds_dir, "DATA_DICTIONARY.md")
    with open(dd_path, "w", encoding="utf-8") as f:
        f.write(dd_md)
    return dd_md


def main():
    all_stats = {}
    tot_csvs = 0
    tot_rows = 0

    for s_key in sorted(SESSION_SPECS.keys()):
        spec = SESSION_SPECS[s_key]
        rng = random.Random(2026100 + int(s_key))
        ds_dir = os.path.join(COURSE_DIR, spec["folder"], "Datasets")
        os.makedirs(ds_dir, exist_ok=True)

        df_p, p_meta = expand_primary_from_seed(s_key, rng)
        df_m, df_2, df_3 = build_master_and_btvn_csvs(s_key, rng)

        dfs = {
            spec["primary_csv"]: df_p,
            spec["master_csv"]: df_m,
            spec["bt2_csv"]: df_2,
            spec["bt3_csv"]: df_3,
        }
        for cname, df_obj in dfs.items():
            save_csv(df_obj, os.path.join(ds_dir, cname))
            tot_csvs += 1
            tot_rows += len(df_obj)

        write_data_dictionary(s_key, ds_dir, dfs, p_meta)

        # Compute summary stats for BT2 & BT3 as well
        def calc_bt_meta(df_x):
            tot_r = len(df_x)
            uniq_r = int(df_x["Record_ID"].nunique())
            q_num = pd.to_numeric(df_x["Quantity"], errors="coerce")
            valid_mask = (q_num > 0) & (df_x["Order_Status"].str.lower().str.contains("hoàn thành", na=False))
            return {
                "total_rows": tot_r,
                "duplicate_rows": tot_r - uniq_r,
                "unique_records": uniq_r,
                "valid_completed_orders": int(valid_mask.sum()),
                "valid_net_revenue_vnd": int(pd.to_numeric(df_x.loc[valid_mask, "Net_Revenue_VND"], errors="coerce").fillna(0).sum()),
            }

        all_stats[s_key] = {
            "folder": spec["folder"],
            "primary_csv": spec["primary_csv"],
            "master_csv": spec["master_csv"],
            "bt2_csv": spec["bt2_csv"],
            "bt3_csv": spec["bt3_csv"],
            "primary_meta": p_meta,
            "master_rows": len(df_m),
            "bt2_meta": calc_bt_meta(df_2),
            "bt3_meta": calc_bt_meta(df_3),
        }
        s_rows = sum(len(x) for x in dfs.values())
        print(
            f"[S{s_key}] Generated 4 CSVs ({s_rows:,} rows): "
            f"{spec['primary_csv']}({len(df_p)}), {spec['master_csv']}({len(df_m)}), "
            f"{spec['bt2_csv']}({len(df_2)}), {spec['bt3_csv']}({len(df_3)})",
            flush=True,
        )

    with open(STATS_OUT, "w", encoding="utf-8") as f:
        json.dump(all_stats, f, ensure_ascii=False, indent=2)

    print(f"\n=== DONE: Generated {tot_csvs} CSVs ({tot_rows:,} total rows) + 14 DATA_DICTIONARY.md ===", flush=True)


if __name__ == "__main__":
    main()
