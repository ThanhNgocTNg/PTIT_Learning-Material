# -*- coding: utf-8 -*-
"""
upgrade_s06_s15_datasets.py
================================================================================
Chuẩn hóa & Bổ sung toàn diện bộ Datasets + DATA_DICTIONARY.md cho Session 06 -> Session 15
môn DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent:
- Tạo mới 03 tệp CSV còn thiếu:
  1) S07: ghtk_tracking_scan_logs.csv (1,050 dòng minh họa Fan-out Trap)
  2) S14: viettelpost_transit_hubs.csv (25 kho/bưu cục trọng điểm)
  3) S15: masan_cross_selling_matrix.csv (25 cặp bán chéo hệ sinh thái Masan)
- Nâng cấp toàn bộ các CSV hiện hữu của S06 -> S15 đảm bảo khớp 100% tên cột, số kỳ
  (52 tuần ở S11, 365 ngày có dịp Tết ở S10, 60 ngày ở S14), bẫy dữ liệu kiểm thử
  (Data Quality S08, Circuit Breaker S09, Stress Test error_flag S15) và chỉ số tài chính
  cho CẢ 10 bài BTTH VÀ 150 bài BTVN!
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import random
import datetime
import pandas as pd

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
)


def s_ds_dir(prefix: str) -> str:
    for d in os.listdir(COURSE_DIR):
        if d.startswith(prefix):
            p = os.path.join(COURSE_DIR, d, "Datasets")
            os.makedirs(p, exist_ok=True)
            return p
    raise FileNotFoundError(prefix)


# ==============================================================================
# SESSION 06: TH TRUE MILK (PVM + OOS LOST SALES + MARGIN EROSION)
# ==============================================================================
def build_s06():
    ds = s_ds_dir("Session 06")
    rng = random.Random(202606)

    skus = [
        ("TH_SKU_01", "Sua tuoi tiet trung TH 180ml", "Sua tuoi tiet trung", 225000, 340000, 0.045, 12),
        ("TH_SKU_02", "Sua tuoi thanh trung TH 1L", "Sua tuoi thanh trung", 265000, 420000, 0.115, 1),
        ("TH_SKU_03", "Sua chua an TH TopKid", "Sua chua an", 175000, 285000, 0.052, 2),
        ("TH_SKU_04", "Sua hat cao cap TH Macca Oc Cho", "Sua hat cao cap", 310000, 520000, 0.065, 9),
        ("TH_SKU_05", "Sua tuoi tiet trung It Duong 110ml", "Sua tuoi tiet trung", 165000, 250000, 0.040, 12),
    ]
    # Add 20 supplementary SKUs so product master has 25 rows
    extra_cats = ["Sua tuoi tiet trung", "Sua tuoi thanh trung", "Sua chua an", "Sua hat cao cap"]
    full_skus = list(skus)
    for k in range(6, 26):
        cat = extra_cats[(k - 6) % 4]
        cost = rng.choice([180000, 210000, 250000, 290000])
        price = int(round(cost * rng.uniform(1.45, 1.68) / 5000.0) * 5000)
        oos = round(rng.uniform(0.09, 0.13) if cat == "Sua tuoi thanh trung" else rng.uniform(0.03, 0.07), 3)
        shelf = 1 if cat == "Sua tuoi thanh trung" else (2 if cat == "Sua chua an" else 9)
        full_skus.append((f"TH_SKU_{k:02d}", f"San pham TH {cat} {k:02d}", cat, cost, price, oos, shelf))

    pm_rows = []
    for sku, name, cat, cost, b_price, oos, shelf in full_skus:
        margin_pct = round((b_price - cost) / b_price * 100.0, 2)
        pm_rows.append({
            "SKU": sku,
            "Product_Name": name,
            "Category": cat,
            "Std_Cost": cost,
            "Base_Price": b_price,
            "Actual_Avg_Price": int(round(b_price * rng.uniform(0.97, 1.01) / 1000.0) * 1000),
            "Margin": margin_pct,
            "Target_Margin_Pct": round(margin_pct + 1.5, 2),
            "OOS_Rate": round(oos * 100.0, 2),
            "Shelf_Life_Months": shelf,
        })
    df_pm = pd.DataFrame(pm_rows)
    df_pm.to_csv(os.path.join(ds, "thtruemilk_product_master.csv"), index=False, encoding="utf-8")

    # 360 sales rows: 4 Regions x 3 Channels x 5 core SKUs x 6 periods/sub-areas = 360 rows
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Tay Nguyen"]
    channels = ["General Trade (GT)", "Modern Trade (MT)", "TH True Mart"]
    sales_rows = []
    rid = 0
    for sub_idx in range(1, 7):
        for reg in regions:
            for ch in channels:
                for sku, name, cat, cost, b_price, base_oos, _ in skus:
                    rid += 1
                    prior_vol = rng.randint(850, 2400)
                    # Southern MT pasteurized milk suffers severe OOS (>11%), dropping volume
                    if reg == "Mien Nam" and ch == "Modern Trade (MT)" and cat == "Sua tuoi thanh trung":
                        oos_pct = round(rng.uniform(10.5, 14.8), 2)
                        curr_vol = int(round(prior_vol * rng.uniform(0.74, 0.84)))
                        diag = "OOS_SUPPLY_BOTTLENECK"
                    elif ch == "Modern Trade (MT)":
                        oos_pct = round(rng.uniform(6.0, 9.5), 2)
                        curr_vol = int(round(prior_vol * rng.uniform(0.88, 0.96)))
                        diag = "COMPETITOR_PROMO_PRESSURE"
                    else:
                        oos_pct = round(base_oos * 100.0 * rng.uniform(0.8, 1.2), 2)
                        curr_vol = int(round(prior_vol * rng.uniform(0.96, 1.06)))
                        diag = "NORMAL_OPERATION"

                    prior_price = b_price
                    curr_price = int(round(b_price * rng.uniform(0.965, 1.005) / 1000.0) * 1000)

                    prior_rev_mil = round(prior_vol * prior_price / 1e6, 4)
                    curr_rev_mil = round(curr_vol * curr_price / 1e6, 4)
                    rev_var_mil = round(curr_rev_mil - prior_rev_mil, 4)

                    prior_gp_mil = round(prior_vol * (prior_price - cost) / 1e6, 4)
                    curr_gp_mil = round(curr_vol * (curr_price - cost * 1.02) / 1e6, 4)
                    gp_var_mil = round(curr_gp_mil - prior_gp_mil, 4)
                    promo_mil = round(curr_rev_mil * rng.uniform(0.03, 0.08), 4)
                    net_rev_mil = round(curr_rev_mil - promo_mil, 4)
                    actual_margin_pct = round(curr_gp_mil / curr_rev_mil * 100.0, 2) if curr_rev_mil > 0 else 0.0

                    sales_rows.append({
                        "Record_ID": f"TH_REC_{rid:04d}",
                        "Region": reg,
                        "Sales_Channel": ch,
                        "Product_SKU": sku,
                        "Product_Name": name,
                        "Category": cat,
                        "Prior_Volume": prior_vol,
                        "Current_Volume": curr_vol,
                        "Volume_Cases": curr_vol,
                        "Prior_Price": prior_price,
                        "Current_Price": curr_price,
                        "Prior_Revenue": prior_rev_mil,
                        "Current_Revenue": curr_rev_mil,
                        "Revenue_Variance": rev_var_mil,
                        "Target_Revenue_Mil": prior_rev_mil,
                        "Actual_Revenue_Mil": curr_rev_mil,
                        "OOS_Rate_Pct": oos_pct,
                        "Promo_Spend_Mil": promo_mil,
                        "Net_Revenue_Mil": net_rev_mil,
                        "Profit_Margin_Pct": actual_margin_pct,
                        "Actual_Margin_%": actual_margin_pct,
                        "GP_Variance": gp_var_mil,
                        "Diagnostic_Flag": diag,
                    })

    df_s = pd.DataFrame(sales_rows)
    # Calibrate exact Control Totals to match BTTH narrative: Prior = 100,000.00M (100.0 tỷ VNĐ), Current = 91,500.00M (91.5 tỷ VNĐ), Variance = -8,500.00M (-8.5 tỷ VNĐ)
    p_scale = 100000.0 / df_s["Prior_Revenue"].sum()
    c_scale = 91500.0 / df_s["Current_Revenue"].sum()
    df_s["Prior_Volume"] = (df_s["Prior_Volume"] * p_scale).round(0).astype(int)
    df_s["Current_Volume"] = (df_s["Current_Volume"] * c_scale).round(0).astype(int)
    df_s["Volume_Cases"] = df_s["Current_Volume"]
    df_s["Prior_Revenue"] = (df_s["Prior_Volume"] * df_s["Prior_Price"] / 1e6).round(4)
    df_s["Current_Revenue"] = (df_s["Current_Volume"] * df_s["Current_Price"] / 1e6).round(4)
    # Fine-tune row 0 residual so SUM(Prior_Revenue)==100000.0 and SUM(Current_Revenue)==91500.0 exact!
    df_s.loc[0, "Prior_Revenue"] = round(float(df_s.loc[0, "Prior_Revenue"]) + (100000.0 - df_s["Prior_Revenue"].sum()), 4)
    df_s.loc[0, "Current_Revenue"] = round(float(df_s.loc[0, "Current_Revenue"]) + (91500.0 - df_s["Current_Revenue"].sum()), 4)
    df_s["Revenue_Variance"] = (df_s["Current_Revenue"] - df_s["Prior_Revenue"]).round(4)
    df_s["Target_Revenue_Mil"] = df_s["Prior_Revenue"]
    df_s["Actual_Revenue_Mil"] = df_s["Current_Revenue"]
    df_s["Promo_Spend_Mil"] = (df_s["Promo_Spend_Mil"] * c_scale).round(4)
    df_s["Net_Revenue_Mil"] = (df_s["Current_Revenue"] - df_s["Promo_Spend_Mil"]).round(4)
    df_s["GP_Variance"] = (df_s["GP_Variance"] * c_scale).round(4)
    df_s.to_csv(os.path.join(ds, "thtruemilk_regional_sales.csv"), index=False, encoding="utf-8")

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ CHẨN ĐOÁN KINH DOANH (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 06: Thực hành xây dựng Business Diagnostic Agent
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Thực phẩm Sữa TH (TH True Milk)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`thtruemilk_regional_sales.csv`** | 360 dòng | CSV (UTF-8) | Kết quả kinh doanh theo 4 vùng (`Mien Bac`, `Mien Trung`, `Mien Nam`, `Tay Nguyen`), 3 kênh (`General Trade (GT)`, `Modern Trade (MT)`, `TH True Mart`) và 4 dòng sản phẩm chính, gồm đầy đủ sản lượng, đơn giá, doanh thu kỳ kế hoạch (`Prior_*`) vs thực tế (`Current_*`), tỷ lệ đứt hàng (`OOS_Rate_Pct`) và biến động lợi nhuận gộp (`GP_Variance`). |
| **`thtruemilk_product_master.csv`** | 25 dòng | CSV (UTF-8) | Danh mục sản phẩm chuẩn gồm giá vốn (`Std_Cost`), giá niêm yết (`Base_Price`), tỷ suất biên lợi nhuận (`Margin`, `Target_Margin_Pct`) và tỷ lệ đứt hàng chuẩn (`OOS_Rate`). |
| **`vinamilk_regional_channel_sales.csv`** | 60 dòng | CSV (UTF-8) | Dữ liệu tham chiếu đối sánh vùng & kênh ngành sữa. |
| **`vinamilk_supply_promo_factors.csv`** | 30 dòng | CSV (UTF-8) | Dữ liệu tham chiếu yếu tố cung ứng và ngân sách khuyến mãi thương mại. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `thtruemilk_regional_sales.csv` (360 dòng):**
  - Tổng Doanh thu kế hoạch / kỳ gốc (`SUM(Prior_Revenue)`): **{df_s['Prior_Revenue'].sum():,.2f} triệu VNĐ**
  - Tổng Doanh thu thực tế (`SUM(Current_Revenue)`): **{df_s['Current_Revenue'].sum():,.2f} triệu VNĐ**
  - Tổng Chênh lệch doanh thu (`SUM(Revenue_Variance)`): **{df_s['Revenue_Variance'].sum():+,.2f} triệu VNĐ**
  - Tổng Sản lượng thực tế (`SUM(Current_Volume)`): **{df_s['Current_Volume'].sum():,} thùng**
  - Tỷ lệ đứt hàng bình quân toàn mạng lưới (`MEAN(OOS_Rate_Pct)`): **{df_s['OOS_Rate_Pct'].mean():.2f}%**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print(f"[S06 OK] Prior={df_s['Prior_Revenue'].sum():,.2f}M, Curr={df_s['Current_Revenue'].sum():,.2f}M, Var={df_s['Revenue_Variance'].sum():+,.2f}M")


# ==============================================================================
# SESSION 07: GHTK (MULTI-SOURCE SCHEMA + FAN-OUT SCAN LOGS + COD CIRCUIT BREAKER)
# ==============================================================================
def build_s07():
    ds = s_ds_dir("Session 07")
    rng = random.Random(202607)

    df_m = pd.read_csv(os.path.join(ds, "ghtk_b2b_merchants.csv"))
    merchants = df_m["merchant_id"].tolist()
    hubs = ["HUB_HN_01", "HUB_HN_02", "HUB_DN_01", "HUB_HCM_01", "HUB_HCM_02", "HUB_CT_01"]

    orders = []
    scans = []
    cods = []
    scan_seq = 0
    base_dt = datetime.datetime(2024, 10, 1, 8, 0, 0)

    for i in range(1, 351):
        wid = f"GHTK_WB_{80000 + i}"
        mid = rng.choice(merchants)
        c_dt = base_dt + datetime.timedelta(hours=rng.randint(0, 480))
        wt = rng.choice([350, 500, 800, 1200, 2000, 3500])
        oh, dh = rng.sample(hubs, 2)
        cod_amt = rng.choice([0, 180000, 250000, 320000, 450000, 680000])
        ship_fee = 22000 + max(0, (wt - 500) // 500) * 5000 + (8000 if oh[:6] != dh[:6] else 0)
        status = rng.choices(["DELIVERED", "IN_TRANSIT", "RETURNED"], weights=[0.82, 0.11, 0.07])[0]

        orders.append({
            "waybill_id": wid,
            "merchant_id": mid,
            "creation_date": c_dt.strftime("%Y-%m-%d"),
            "weight_gram": wt,
            "origin_hub": oh,
            "destination_hub": dh,
            "cod_amount_vnd": cod_amt,
            "shipping_fee_vnd": ship_fee,
            "delivery_status": status,
        })

        # Generate 3 scan logs per waybill (total 1,050 rows -> demonstrates 3x Fan-out Trap!)
        events = [
            (oh, "PICKUP_SCANNED", 1),
            ("HUB_SORTING_CENTER", "TRANSIT_HUB_SCANNED", 9),
            (dh, "LAST_MILE_OUT_FOR_DELIVERY" if status != "DELIVERED" else "DELIVERED_POD_SCANNED", 22),
        ]
        for h_code, ev_name, add_h in events:
            scan_seq += 1
            scans.append({
                "scan_id": f"SCN_{scan_seq:05d}",
                "waybill_id": wid,
                "scan_timestamp": (c_dt + datetime.timedelta(hours=add_h)).strftime("%Y-%m-%d %H:%M:%S"),
                "hub_code": h_code,
                "scan_event": ev_name,
                "scanner_device_id": f"PDA_{rng.randint(101, 145)}",
            })

        # COD reconciliation: omit 16 orders (4.57% > 3% threshold!) from COD table to trigger Circuit Breaker!
        if i <= 334:
            mismatch = rng.random() < 0.04
            collected = cod_amt if (status == "DELIVERED" and not mismatch) else (max(0, cod_amt - 20000) if mismatch else 0)
            srv_fee = ship_fee
            cods.append({
                "waybill_id": wid,
                "reconciliation_date": (c_dt + datetime.timedelta(days=2)).strftime("%Y-%m-%d"),
                "cod_expected_vnd": cod_amt,
                "cod_collected_vnd": collected,
                "service_fee_vnd": srv_fee,
                "net_transfer_to_merchant_vnd": collected - srv_fee,
                "transfer_status": "TRANSFERRED" if status == "DELIVERED" and not mismatch else "HOLD_REVIEW",
                "mismatch_flag": "COD_DISCREPANCY" if mismatch else "MATCHED",
            })

    df_ord = pd.DataFrame(orders)
    df_scn = pd.DataFrame(scans)
    df_cod = pd.DataFrame(cods)
    df_ord.to_csv(os.path.join(ds, "ghtk_shipment_orders_batch.csv"), index=False, encoding="utf-8")
    df_scn.to_csv(os.path.join(ds, "ghtk_tracking_scan_logs.csv"), index=False, encoding="utf-8")
    df_cod.to_csv(os.path.join(ds, "ghtk_cod_reconciliation_batch.csv"), index=False, encoding="utf-8")

    # Upgrade ghtk_multi_source_schema_sample.csv (380 rows) with declared_cod_vnd & sync_status
    df_ms = pd.read_csv(os.path.join(ds, "ghtk_multi_source_schema_sample.csv"))
    sync_vals = []
    for idx_r in range(len(df_ms)):
        sync_vals.append(
            rng.choices(
                ["SYNC_OK", "SCHEMA_ERROR", "DUPLICATE_WEBHOOK", "TIMEOUT_PENDING"],
                weights=[0.86, 0.06, 0.04, 0.04],
            )[0]
        )
    df_ms["declared_cod_vnd"] = df_ms["cod_amount_vnd"]
    df_ms["sync_status"] = sync_vals
    for bad_idx in [11, 47, 93, 142, 198, 255, 310, 362]:
        if bad_idx < len(df_ms):
            df_ms.loc[bad_idx, "package_weight_gram"] = rng.choice([0, -200, -500])
            df_ms.loc[bad_idx, "sync_status"] = "SCHEMA_ERROR"
    cols_ms = [
        "order_ref", "partner_system_id", "creation_date", "sender_province", "receiver_province",
        "package_weight_gram", "declared_cod_vnd", "cod_amount_vnd", "shipping_fee_vnd",
        "sync_status", "delivery_status", "transit_days", "is_inter_provincial"
    ]
    df_ms = df_ms[cols_ms]
    df_ms.to_csv(os.path.join(ds, "ghtk_multi_source_schema_sample.csv"), index=False, encoding="utf-8")

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & LƯỢC ĐỒ TÍCH HỢP ĐA NGUỒN (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 07: Advanced Data Integration & Agentic Workflow
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`ghtk_shipment_orders_batch.csv`** | 350 dòng | CSV (UTF-8) | Bảng vận đơn gốc (1 dòng/vận đơn `waybill_id`), chứa `merchant_id`, trọng lượng, cước vận chuyển `shipping_fee_vnd` và tiền thu hộ `cod_amount_vnd`. |
| **`ghtk_tracking_scan_logs.csv`** | 1,050 dòng | CSV (UTF-8) | Bảng nhật ký quét mã bưu phẩm qua các kho trung chuyển (trung bình 3 sự kiện quét/`waybill_id`), phục vụ thực hành chống bẫy nhân dòng (Fan-out Trap). |
| **`ghtk_cod_reconciliation_batch.csv`** | 334 dòng | CSV (UTF-8) | Bảng đối soát tiền thu hộ COD (thiếu 16/350 vận đơn = 4.57% vượt ngưỡng 3% để kiểm thử Cầu chì Ngắt mạch Circuit Breaker). |
| **`ghtk_b2b_merchants.csv`** | 40 dòng | CSV (UTF-8) | Danh mục đối tác khách hàng doanh nghiệp B2B của GHTK (`merchant_id`). |
| **`ghtk_multi_source_schema_sample.csv`** | 380 dòng | CSV (UTF-8) | Dữ liệu đồng bộ vận đơn từ các hệ thống ERP đối tác, gồm `declared_cod_vnd`, `shipping_fee_vnd` và trạng thái đồng bộ `sync_status`. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `ghtk_shipment_orders_batch.csv` (350 vận đơn):**
  - Tổng cước vận chuyển chuẩn (`SUM(shipping_fee_vnd)`): **{df_ord['shipping_fee_vnd'].sum():,} VNĐ** *(Nếu nối trực tiếp không khử trùng lặp với `ghtk_tracking_scan_logs.csv` 1,050 dòng sẽ bị nhân gấp 3 lần thành {df_ord['shipping_fee_vnd'].sum()*3:,} VNĐ!)*
  - Tổng tiền thu hộ COD kỳ vọng (`SUM(cod_amount_vnd)`): **{df_ord['cod_amount_vnd'].sum():,} VNĐ**
  - Tỷ lệ vận đơn khuyết thông tin đối soát trong `ghtk_cod_reconciliation_batch.csv`: **16 / 350 đơn (4.57% > ngưỡng 3.0%)**
- **Tệp `ghtk_multi_source_schema_sample.csv` (380 dòng):**
  - Tổng giá trị COD khai báo (`SUM(declared_cod_vnd)`): **{df_ms['declared_cod_vnd'].sum():,} VNĐ**
  - Tổng phí vận chuyển (`SUM(shipping_fee_vnd)`): **{df_ms['shipping_fee_vnd'].sum():,} VNĐ**
  - Tỷ lệ đồng bộ thành công (`sync_status == 'SYNC_OK'`): **{(df_ms['sync_status']=='SYNC_OK').mean()*100:.2f}%**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print("[S07 OK] Built 5 GHTK tables incl. ghtk_tracking_scan_logs.csv (1,050 rows)")


# ==============================================================================
# SESSION 08: FPT LONG CHÂU (MIDTERM: DATA QUALITY TRAPS + EDA + PHARMACIST KPI)
# ==============================================================================
def build_s08():
    ds = s_ds_dir("Session 08")
    rng = random.Random(202608)

    df_pm = pd.read_csv(os.path.join(ds, "longchau_pharmacy_master.csv"))
    if "Pharmacy_Tier" in df_pm.columns and "Tier" not in df_pm.columns:
        df_pm["Tier"] = df_pm["Pharmacy_Tier"]
    df_pm["Operating_Months"] = [
        rng.randint(2, 5) if idx_p % 4 == 0 else rng.randint(8, 48)
        for idx_p in range(len(df_pm))
    ]
    df_pm["Monthly_Target_VND"] = [
        950000000 if t == "Flagship" else (650000000 if t == "Standard" else 420000000)
        for t in df_pm["Tier"]
    ]
    df_pm.to_csv(os.path.join(ds, "longchau_pharmacy_master.csv"), index=False, encoding="utf-8")

    stores = df_pm[["Store_ID", "Province"]].to_dict("records")
    pharmacists = [f"PHARM_{k:03d}" for k in range(1, 26)]
    cats = [
        ("Thuoc ke don tim mach & tieu duong", True, 185000),
        ("Khang sinh dieu tri", True, 125000),
        ("Thuc pham chuc nang & Vitamin", False, 320000),
        ("Duoc my pham cham soc da", False, 290000),
        ("Thiet bi y te gia dinh", False, 240000),
    ]

    rows = []
    base_d = datetime.date(2024, 10, 1)
    for i in range(1, 415):
        st = rng.choice(stores)
        cat_name, req_rx, base_p = rng.choice(cats)
        qty = rng.choices([1, 2, 3, 4, 5], weights=[0.42, 0.30, 0.15, 0.08, 0.05])[0]
        u_price = int(round(base_p * rng.uniform(0.85, 1.20) / 1000.0) * 1000)
        gross = qty * u_price
        disc = rng.choice([0, 0, 0, 10000, 20000, 30000]) if gross >= 250000 else 0
        tot = gross - disc
        rx_no = f"RX_BS_{50000 + i}" if req_rx else "NON_RX"
        age = rng.randint(19, 78)
        ph_id = rng.choice(pharmacists)

        # Inject controlled data quality anomalies for BTTH Task 1 & BTVN:
        if i in (12, 48, 95, 160):
            age = None  # Missing Customer_Age (4 rows)
        if i in (25, 110, 205, 310):
            ph_id = None  # Missing Pharmacist_ID (4 rows)
        if i in (33, 88, 144, 222, 290, 365):
            qty = -abs(qty)  # Negative quantity / unseparated return (6 rows)
            gross = qty * u_price
            disc = 0
            tot = gross
        if req_rx and i in (18, 64, 130, 195, 260, 340, 390):
            rx_no = None  # Prescription required but missing Doctor_Prescription_No!

        rows.append({
            "Prescription_ID": f"LC_RX_{10000 + i}",
            "Store_ID": st["Store_ID"],
            "Order_Date": (base_d + datetime.timedelta(days=rng.randint(0, 30))).strftime("%Y-%m-%d"),
            "Shift_Time": rng.choices(
                ["Ca sang (07h-11h)", "Ca chieu (14h-17h)", "Ca toi (18h-22h)"],
                weights=[0.36, 0.24, 0.40],
            )[0],
            "Province": st["Province"],
            "Medicine_Category": cat_name,
            "Is_Prescription_Required": req_rx,
            "Doctor_Prescription_No": rx_no,
            "Unit_Price": u_price,
            "Quantity": qty,
            "Gross_Amount": gross,
            "Discount_Amount": disc,
            "Total_Amount": tot,
            "Customer_Age": age,
            "Pharmacist_ID": ph_id,
            "Units_Sold": qty,
            "Unit_Price_VND": u_price,
            "Total_Amount_VND": tot,
        })

    # Inject 6 exact duplicate Prescription_ID rows -> total 420 rows
    for dup_i in [5, 40, 100, 180, 250, 330]:
        rows.append(dict(rows[dup_i]))

    df_lc = pd.DataFrame(rows)
    df_lc.to_csv(os.path.join(ds, "longchau_prescriptions_sales.csv"), index=False, encoding="utf-8")

    # Compute clean subset stats
    is_dup = df_lc.duplicated(subset=["Prescription_ID"], keep="first")
    missing_crit = df_lc["Customer_Age"].isna() | df_lc["Pharmacist_ID"].isna()
    bad_qty = df_lc["Quantity"] <= 0
    missing_rx = (df_lc["Is_Prescription_Required"] == True) & (df_lc["Doctor_Prescription_No"].isna())
    quarantine_mask = is_dup | missing_crit | bad_qty | missing_rx
    df_clean = df_lc[~quarantine_mask]

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & QUY TẮC KIỂM ĐỊNH DƯỢC PHẨM (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 08: Kiểm tra giữa môn – Advanced Data Agent
### Doanh nghiệp nghiên cứu: Chuỗi Nhà thuốc FPT Long Châu (FPT Retail)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`longchau_prescriptions_sales.csv`** | 420 dòng | CSV (UTF-8) | Giao dịch nhà thuốc Long Châu chứa các bẫy chất lượng dữ liệu thực tế (trùng mã đơn, thiếu tuổi/mã dược sĩ, số lượng âm, đơn thuốc kê đơn thiếu mã toa bác sĩ) phục vụ kiểm định Data Quality, EDA và đánh giá KPI dược sĩ. |
| **`longchau_pharmacy_master.csv`** | 35 dòng | CSV (UTF-8) | Danh mục chuẩn 35 nhà thuốc Long Châu gồm phân hạng `Tier`, địa bàn `Province` và chỉ tiêu tháng `Monthly_Target_VND`. |
| **`fpt_retail_midterm_raw_orders.csv`** | 65 dòng | CSV (UTF-8) | Dữ liệu đơn hàng bán lẻ đa chuỗi bổ trợ. |
| **`fpt_retail_store_inventory.csv`** | 70 dòng | CSV (UTF-8) | Dữ liệu vòng quay tồn kho và cảnh báo cận hạn sử dụng tại điểm bán. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `longchau_prescriptions_sales.csv` (420 bản ghi thô):**
  - Tổng số bản ghi đầu vào: **420 dòng**
  - Tổng số bản ghi vi phạm quy tắc chất lượng cần đưa vào vùng cách ly (`longchau_quarantine.csv`): **{int(quarantine_mask.sum())} dòng** *(gồm 6 dòng trùng `Prescription_ID`, {int(missing_crit.sum())} dòng khuyết `Customer_Age`/`Pharmacist_ID`, {int(bad_qty.sum())} dòng `Quantity <= 0`, và các đơn thuốc kê đơn thiếu `Doctor_Prescription_No`)*
  - Tổng số bản ghi sạch hợp lệ (`longchau_clean_sales.csv`): **{len(df_clean)} dòng**
  - Tổng doanh thu thực thu trên tập sạch (`SUM(Total_Amount)` của tập sạch): **{int(df_clean['Total_Amount'].sum()):,} VNĐ**
  - Giá trị đơn thuốc trung bình tập sạch (`MEAN(Total_Amount)`): **{df_clean['Total_Amount'].mean():,.0f} VNĐ**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print(f"[S08 OK] Total=420 rows, Quarantine={int(quarantine_mask.sum())}, Clean={len(df_clean)}")


# ==============================================================================
# SESSION 09: J&T EXPRESS (AUTOMATED PIPELINE + SLA + CIRCUIT BREAKER >4%)
# ==============================================================================
def build_s09():
    ds = s_ds_dir("Session 09")
    rng = random.Random(202609)

    df_hubs = pd.read_csv(os.path.join(ds, "jtexpress_hubs_master.csv"))
    if "Hub_Type" not in df_hubs.columns:
        df_hubs["Hub_Type"] = ["Mega_Sorting_Center" if c >= 25000 else "Regional_Hub" for c in df_hubs["Capacity_Parcels_Day"]]
    df_hubs.to_csv(os.path.join(ds, "jtexpress_hubs_master.csv"), index=False, encoding="utf-8")
    valid_hubs = df_hubs["Hub_ID"].tolist()

    df_tar = pd.read_csv(os.path.join(ds, "jtexpress_tariffs.csv"))
    df_tar["Base_Price"] = df_tar["Base_Price_VND"]
    df_tar["Next_500g_Price"] = df_tar["Next_500g_Price_VND"]
    sla_map_list = []
    zone_list = []
    for sc in df_tar["Service_Code"]:
        if "FAST" in str(sc).upper() or "EXP" in str(sc).upper() or sc in ("SRV_01", "SRV_02", "SRV_03"):
            sla_map_list.append(24)
            zone_list.append("Noi_Tinh_Nhanh")
        elif sc in ("SRV_04", "SRV_05", "SRV_06", "SRV_07", "SRV_08"):
            sla_map_list.append(48)
            zone_list.append("Noi_Vung_Tieu_Chuan")
        else:
            sla_map_list.append(72)
            zone_list.append("Lien_Vung_Tiet_Kiem")
    df_tar["Zone_Type"] = zone_list
    df_tar["SLA_Hours"] = sla_map_list
    df_tar.to_csv(os.path.join(ds, "jtexpress_tariffs.csv"), index=False, encoding="utf-8")
    tar_records = df_tar.to_dict("records")

    wb_rows = []
    for i in range(1, 451):
        t_rec = rng.choice(tar_records)
        oh, dh = rng.sample(valid_hubs, 2)
        wt = round(rng.uniform(0.3, 8.5), 2)
        extra_steps = max(0, int(((wt - t_rec["Base_Weight_Kg"]) * 2.0) + 0.999))
        std_fee = int(t_rec["Base_Price"] + extra_steps * t_rec["Next_500g_Price"])
        quoted_fee = std_fee
        anom = "VALID"

        # Inject 24 critical error rows (24/450 = 5.33% > 4% Circuit Breaker threshold!)
        if i <= 14:
            wt = round(rng.choice([0.0, -0.5, -1.2]), 2)  # Invalid weight <= 0 (14 rows)
            anom = "INVALID_WEIGHT_LE_ZERO"
        elif i <= 24:
            dh = "HUB_UNKNOWN_99"  # Orphan Destination_Hub (10 rows)
            anom = "ORPHAN_DESTINATION_HUB"
        elif i <= 36:
            quoted_fee = max(10000, std_fee - 15000)  # Tariff discrepancy (12 rows)
            anom = "TARIFF_UNDERCHARGED"

        sla_h = int(t_rec["SLA_Hours"])
        transit_h = round(sla_h * rng.uniform(0.55, 1.22), 1)
        sla_ok = "ON_TIME" if transit_h <= sla_h else "SLA_BREACHED"
        cod_amt = rng.choice([0, 150000, 280000, 420000, 650000])
        status = rng.choices(["DELIVERED", "IN_TRANSIT", "DELIVERY_FAILED"], weights=[0.84, 0.10, 0.06])[0]

        wb_rows.append({
            "Waybill_Number": f"JT_WB_{30000 + i}",
            "Origin_Hub": oh,
            "Destination_Hub": dh,
            "Service_Type": t_rec["Service_Code"],
            "Weight_Kg": wt,
            "COD_Amount": cod_amt,
            "COD_Amount_VND": cod_amt,
            "Shipping_Fee": quoted_fee,
            "Quoted_Freight_VND": quoted_fee,
            "Calculated_Standard_Freight_VND": std_fee,
            "Freight_Discrepancy_VND": quoted_fee - std_fee,
            "Transit_Time_Hours": transit_h,
            "Processing_Hours": transit_h,
            "SLA_Hours": sla_h,
            "SLA_Compliance": sla_ok,
            "Delivery_Status": status,
            "Anomaly_Flag": anom,
        })

    df_wb = pd.DataFrame(wb_rows)
    df_wb.to_csv(os.path.join(ds, "jtexpress_waybills_day1.csv"), index=False, encoding="utf-8")
    crit_cnt = ((df_wb["Weight_Kg"] <= 0) | (~df_wb["Destination_Hub"].isin(valid_hubs))).sum()

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ PIPELINE TỰ ĐỘNG (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 09: Thực hành xây dựng Automated Data Pipeline Agent
### Doanh nghiệp nghiên cứu: Chuyển phát nhanh J&T Express Việt Nam

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`jtexpress_waybills_day1.csv`** | 450 dòng | CSV (UTF-8) | Vận đơn giao nhận ngày gồm `Origin_Hub`, `Destination_Hub`, `Service_Type`, `Weight_Kg`, `COD_Amount`, `Shipping_Fee`, `Transit_Time_Hours`, `SLA_Hours`, `SLA_Compliance` và `Anomaly_Flag` (chứa 24/450 dòng = 5.33% lỗi trọng lượng `<= 0` hoặc sai mã bưu cục nhận để kích hoạt Cầu chì Ngắt mạch `> 4%`). |
| **`jtexpress_hubs_master.csv`** | 20 dòng | CSV (UTF-8) | Danh mục 20 kho trung chuyển & bưu cục J&T Express (`Hub_ID`, `Hub_Name`, `Province`, `Region`, `Hub_Type`, `Capacity_Parcels_Day`). |
| **`jtexpress_tariffs.csv`** | 15 dòng | CSV (UTF-8) | Bảng biểu cước chuẩn (`Service_Code`, `Service_Name`, `Zone_Type`, `Base_Weight_Kg`, `Base_Price`, `Next_500g_Price`, `SLA_Hours`). |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `jtexpress_waybills_day1.csv` (450 vận đơn):**
  - Tổng số vận đơn đầu vào: **450 dòng**
  - Số vận đơn vi phạm nghiêm trọng (`Weight_Kg <= 0` hoặc `Destination_Hub` không tồn tại trong `jtexpress_hubs_master.csv`): **{int(crit_cnt)} / 450 đơn ({crit_cnt/len(df_wb)*100:.2f}% > ngưỡng 4.0% → Kích hoạt Circuit Breaker)**
  - Tổng cước phí báo giá trên tập hợp lệ (`426` đơn hợp lệ khóa & trọng lượng): **{int(df_wb[df_wb['Weight_Kg']>0][df_wb['Destination_Hub'].isin(valid_hubs)]['Shipping_Fee'].sum()):,} VNĐ**
  - Tỷ lệ đạt chuẩn thời gian cam kết (`SLA_Compliance == 'ON_TIME'`): **{(df_wb['SLA_Compliance']=='ON_TIME').mean()*100:.2f}%**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print(f"[S09 OK] 450 waybills, critical circuit-breaker rows = {crit_cnt}/450 ({crit_cnt/450*100:.2f}%)")


# ==============================================================================
# SESSION 10: WINCOMMERCE (365-DAY DAILY DEMAND + 52-WEEK SEASONAL & TET SERIES)
# ==============================================================================
def build_s10():
    ds = s_ds_dir("Session 10")
    rng = random.Random(202610)

    # 1. wincommerce_pos_daily_demand.csv: 365 days (2024-01-01 .. 2024-12-30) across store clusters = 365 rows
    start_d = datetime.date(2024, 1, 1)
    clusters = [("WMT_HN_01", "Urban_Supermarket"), ("WMP_HCM_02", "Residential_MiniMart"), ("WMT_DN_03", "Suburban_Store")]
    daily_rows = []
    for d_i in range(365):
        cur_d = start_d + datetime.timedelta(days=d_i)
        st_id, clus = clusters[d_i % 3]
        is_wknd = 1 if cur_d.weekday() >= 5 else 0
        # Pre-Tet peak in late Jan / early Feb (2024-01-22 .. 2024-02-09)
        is_tet = 1 if (datetime.date(2024, 1, 22) <= cur_d <= datetime.date(2024, 2, 9)) else 0
        promo = 1 if (is_tet or (is_wknd and rng.random() < 0.45)) else 0
        u_price = 42000 if not promo else 38000
        base_u = 420 if clus == "Urban_Supermarket" else (280 if clus == "Residential_MiniMart" else 230)
        mult = (1.28 if is_wknd else 1.0) * (1.55 if is_tet else 1.0) * (1.12 if promo else 1.0)
        units = int(round(base_u * mult * rng.uniform(0.92, 1.08)))
        inv = max(0, int(round(units * rng.uniform(1.15, 1.65))))
        rev = units * u_price
        # Inject 5 missing daily_units_sold values for Step 1 interpolation practice
        if d_i in (45, 112, 198, 260, 315):
            units_val = None
            rev_val = None
        else:
            units_val = units
            rev_val = rev
        daily_rows.append({
            "date": cur_d.strftime("%Y-%m-%d"),
            "store_id": st_id,
            "store_cluster": clus,
            "daily_units_sold": units_val,
            "unit_price_vnd": u_price,
            "daily_revenue_vnd": rev_val,
            "inventory_units": inv,
            "promotion_active": promo,
            "stockout_sku_count": rng.randint(2, 8) if is_tet else rng.randint(0, 3),
            "is_weekend": is_wknd,
            "is_tet_peak": is_tet,
        })
    df_daily = pd.DataFrame(daily_rows)
    df_daily.to_csv(os.path.join(ds, "wincommerce_pos_daily_demand.csv"), index=False, encoding="utf-8")

    # 2. wincommerce_seasonal_sales_series.csv (416 rows: 52 weeks x 4 categories x 2 clusters)
    df_seas = pd.read_csv(os.path.join(ds, "wincommerce_seasonal_sales_series.csv"))
    df_seas["week_id"] = [f"W2024_{int(w):02d}" for w in df_seas["week_seq"]]
    # Holiday weeks: Tet weeks 4..6, Apr30 week 18, Sep2 week 36, Year-end weeks 51..52
    holiday_weeks = {4, 5, 6, 18, 36, 51, 52}
    df_seas["is_holiday_week"] = [1 if int(w) in holiday_weeks else 0 for w in df_seas["week_seq"]]
    df_seas["promotional_discount_pct"] = [
        round(rng.uniform(10.0, 20.0), 1) if (int(p) == 1 or int(w) in holiday_weeks) else 0.0
        for w, p in zip(df_seas["week_seq"], df_seas["promotion_active"])
    ]
    cols_s10 = [
        "week_id", "week_seq", "start_date", "category_name", "store_cluster",
        "actual_sales_volume", "price_index", "is_holiday_week",
        "promotional_discount_pct", "promotion_active", "seasonal_index"
    ]
    df_seas = df_seas[cols_s10]
    df_seas.to_csv(os.path.join(ds, "wincommerce_seasonal_sales_series.csv"), index=False, encoding="utf-8")

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ DỰ BÁO CHUỖI THỜI GIAN (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 10: Tư duy xây dựng Predictive & Decision Support Agent
### Doanh nghiệp nghiên cứu: Chuỗi Bán lẻ WinCommerce (WinMart / WinMart+)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`wincommerce_pos_daily_demand.csv`** | 365 dòng | CSV (UTF-8) | Chuỗi thời gian nhu cầu tiêu thụ theo ngày xuyên suốt năm 2024 (có 5 ngày khuyết dữ liệu cần nội suy, cột `inventory_units`, `unit_price_vnd`, `promotion_active`, `is_weekend`, và giai đoạn cao điểm giáp Tết `is_tet_peak`). |
| **`wincommerce_seasonal_sales_series.csv`** | 416 dòng | CSV (UTF-8) | Chuỗi doanh số 52 tuần × 4 ngành hàng × 2 cụm cửa hàng, gồm `week_id`, `actual_sales_volume`, `price_index`, `is_holiday_week`, `promotional_discount_pct` và `seasonal_index`. |
| **`wincommerce_store_cluster.csv`** | 40 dòng | CSV (UTF-8) | Danh mục phân cụm 40 điểm bán WinMart / WinMart+. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `wincommerce_seasonal_sales_series.csv` (416 dòng / 52 tuần):**
  - Tổng sản lượng tiêu thụ toàn chuỗi (`SUM(actual_sales_volume)`): **{int(df_seas['actual_sales_volume'].sum()):,} đơn vị**
  - Sản lượng trung bình tuần lễ/Tết (`is_holiday_week == 1`): **{df_seas[df_seas['is_holiday_week']==1]['actual_sales_volume'].mean():,.1f} đơn vị/dòng** vs tuần thường (`is_holiday_week == 0`): **{df_seas[df_seas['is_holiday_week']==0]['actual_sales_volume'].mean():,.1f} đơn vị/dòng**
- **Tệp `wincommerce_pos_daily_demand.csv` (365 ngày):**
  - Số dòng hợp lệ: **360 ngày** *(5 ngày khuyết `daily_units_sold` cần nội suy làm sạch)*
  - Tổng sản lượng bán của 360 ngày hợp lệ: **{int(df_daily['daily_units_sold'].dropna().sum()):,} đơn vị**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print("[S10 OK] Upgraded 365-day daily series (with Tet & missing days) + 416-row 52-week seasonal series")


# ==============================================================================
# SESSION 11: CO.OPMART (52 FULL WEEKS = 364 DAYS + NEWSVENDOR SALVAGE VALUE)
# ==============================================================================
def build_s11():
    ds = s_ds_dir("Session 11")
    rng = random.Random(202611)

    # 1. coopmart_fresh_inventory.csv (25 rows) with exact Cost_Price, Selling_Price, Salvage_Value
    df_inv = pd.read_csv(os.path.join(ds, "coopmart_fresh_inventory.csv"))
    # Normalize category names to clean Vietnamese without mismatch
    cat_map = {
        "Thit tuoi": "Thịt Tươi",
        "Hai san": "Thủy Hải Sản",
        "Rau cu": "Rau Củ",
        "Trai cay": "Trái Cây",
        "Nong san tuoi": "Nông Sản Tươi",
    }
    df_inv["Category"] = [cat_map.get(c, c) for c in df_inv["Category"]]
    df_inv["Cost_Price"] = df_inv["Cost_Price_Kg"]
    df_inv["Selling_Price"] = df_inv["Selling_Price_Kg"]
    df_inv["Salvage_Value"] = (df_inv["Cost_Price"] * 0.35).round(0).astype(int)
    cols_inv = [
        "Item_SKU", "Item_Name", "Category", "Shelf_Life_Days",
        "Cost_Price", "Selling_Price", "Salvage_Value",
        "Cost_Price_Kg", "Selling_Price_Kg", "Holding_Cost_Daily_Kg",
        "Stockout_Penalty_Kg", "Lead_Time_Days"
    ]
    df_inv = df_inv[cols_inv]
    df_inv.to_csv(os.path.join(ds, "coopmart_fresh_inventory.csv"), index=False, encoding="utf-8")

    # Pick 3 flagship SKUs representing the 3 core categories (Thịt Tươi, Thủy Hải Sản, Rau Củ) across 364 days (52 weeks!) = 1,092 rows!
    core_items = []
    for target_cat in ["Thịt Tươi", "Thủy Hải Sản", "Rau Củ"]:
        sub = df_inv[df_inv["Category"] == target_cat]
        if len(sub) > 0:
            core_items.append(sub.iloc[0].to_dict())
    while len(core_items) < 3:
        core_items.append(df_inv.iloc[len(core_items)].to_dict())

    stores = ["Co.opmart Cong Quynh", "Co.opmart Phan Van Tri", "Co.opmart Xa Lo Ha Noi"]
    start_d = datetime.date(2024, 1, 1)  # Monday -> 364 days = exact 52 weeks (Week 1 .. Week 52)!
    sales_rows = []
    for d_i in range(364):
        cur_d = start_d + datetime.timedelta(days=d_i)
        wk_num = (d_i // 7) + 1
        is_wknd = cur_d.weekday() >= 5
        is_hol = 1 if wk_num in (5, 6, 18, 36, 51, 52) else 0
        temp_c = round(27.5 + 3.5 * rng.uniform(-1.0, 1.0) + (2.5 if 14 <= wk_num <= 24 else 0.0), 1)
        st_name = stores[d_i % 3]

        for it in core_items:
            base_dem = 95.0 if it["Category"] == "Thịt Tươi" else (72.0 if it["Category"] == "Thủy Hải Sản" else 120.0)
            trend = 1.0 + 0.0025 * wk_num
            seas = (1.25 if is_wknd else 1.0) * (1.35 if is_hol else 1.0)
            actual_dem = round(base_dem * trend * seas * rng.uniform(0.88, 1.14), 1)
            order_stock = round(base_dem * trend * (1.20 if is_wknd else 1.02) * rng.uniform(0.92, 1.12), 1)

            sold = round(min(order_stock, actual_dem), 1)
            wastage = round(max(0.0, order_stock - actual_dem), 1)
            lost = round(max(0.0, actual_dem - order_stock), 1)
            stockout_occ = 1 if lost > 0 else 0

            c_p = float(it["Cost_Price"])
            s_p = float(it["Selling_Price"])
            sal_v = float(it["Salvage_Value"])
            net_profit = round(sold * (s_p - c_p) - wastage * (c_p - sal_v), 0)

            sales_rows.append({
                "Date": cur_d.strftime("%Y-%m-%d"),
                "Week_Number": wk_num,
                "Store_Name": st_name,
                "Item_SKU": it["Item_SKU"],
                "Item_Name": it["Item_Name"],
                "Category": it["Category"],
                "Unit_Price_VND": int(s_p),
                "Temperature_C": temp_c,
                "Is_Holiday": is_hol,
                "Order_Stock_Kg": order_stock,
                "Actual_Demand_Kg": actual_dem,
                "Sold_Kg": sold,
                "Wastage_Kg": wastage,
                "Stockout_Occurred": stockout_occ,
                "Lost_Sales_Kg": lost,
                "Net_Daily_Profit": int(net_profit),
            })

    df_s11 = pd.DataFrame(sales_rows)
    df_s11.to_csv(os.path.join(ds, "coopmart_fresh_daily_sales.csv"), index=False, encoding="utf-8")

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ DỰ BÁO TỒN KHO NEWSVENDOR 52 TUẦN (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 11: Thực hành xây dựng Predictive Analytics Agent
### Doanh nghiệp nghiên cứu: Hệ thống Siêu thị Co.opmart (Saigon Co.op)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`coopmart_fresh_daily_sales.csv`** | 1,092 dòng | CSV (UTF-8) | Chuỗi thời gian tiêu thụ thực phẩm tươi sống xuyên suốt **52 tuần (364 ngày × 3 nhóm hàng trọng điểm: `Thịt Tươi`, `Thủy Hải Sản`, `Rau Củ`)**, phục vụ chia Tập Huấn luyện 40 tuần đầu + Tập Kiểm thử 12 tuần cuối, tính SMA/WMA, tỷ lệ hủy hàng (`Wastage_Kg`) và thiếu hàng (`Lost_Sales_Kg`). |
| **`coopmart_fresh_inventory.csv`** | 25 dòng | CSV (UTF-8) | Thông số giá vốn (`Cost_Price`), giá bán (`Selling_Price`), giá trị thanh lý cuối ngày (`Salvage_Value`), hạn sử dụng (`Shelf_Life_Days`) và `Lead_Time_Days` phục vụ bài toán tối ưu Newsvendor ($C_o = \text{{Cost\_Price}} - \text{{Salvage\_Value}}$, $C_u = \text{{Selling\_Price}} - \text{{Cost\_Price}}$). |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `coopmart_fresh_daily_sales.csv` (1,092 dòng — đủ 52 tuần `Week_Number` từ 1 đến 52):**
  - Tổng lượng đặt hàng (`SUM(Order_Stock_Kg)`): **{df_s11['Order_Stock_Kg'].sum():,.1f} kg**
  - Tổng nhu cầu thực tế (`SUM(Actual_Demand_Kg)`): **{df_s11['Actual_Demand_Kg'].sum():,.1f} kg**
  - Tổng sản lượng bán thực tế (`SUM(Sold_Kg)`): **{df_s11['Sold_Kg'].sum():,.1f} kg**
  - Tổng lượng hàng hủy quá hạn (`SUM(Wastage_Kg)`): **{df_s11['Wastage_Kg'].sum():,.1f} kg**
  - Tổng sản lượng mất bán do hết hàng (`SUM(Lost_Sales_Kg)`): **{df_s11['Lost_Sales_Kg'].sum():,.1f} kg**
  - Tổng lợi nhuận ròng thực tế (`SUM(Net_Daily_Profit)`): **{int(df_s11['Net_Daily_Profit'].sum()):,} VNĐ**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print(f"[S11 OK] Built 52-week (1,092 rows) coopmart_fresh_daily_sales.csv + Salvage_Value in inventory")


# ==============================================================================
# SESSION 12: PNJ (EXECUTIVE KPI SNAPSHOT WITH GROSS PROFIT & VIP + STORE SALES)
# ==============================================================================
def build_s12():
    ds = s_ds_dir("Session 12")
    rng = random.Random(202612)

    df_snap = pd.read_csv(os.path.join(ds, "pnj_executive_kpi_snapshot.csv"))
    # Ensure TT_ThuongMai is present in sales_channel for BTVN token compatibility
    ch_vals = list(df_snap["sales_channel"])
    unique_chs = sorted(set(ch_vals))
    if "TT_ThuongMai" not in unique_chs and len(unique_chs) > 0:
        target_ch = unique_chs[0]
        df_snap["sales_channel"] = ["TT_ThuongMai" if c == target_ch else c for c in ch_vals]

    df_snap["gross_profit_bil"] = (
        df_snap["revenue_actual_bil"] * df_snap["gross_margin_actual_pct"] / 100.0
    ).round(4)
    df_snap["vip_customer_count"] = [
        max(15, int(round(rev * rng.uniform(28, 45)))) for rev in df_snap["revenue_actual_bil"]
    ]
    cols_snap = [
        "region_code", "sales_channel", "product_line", "month_period",
        "revenue_budget_bil", "revenue_actual_bil", "revenue_variance_bil",
        "gross_profit_bil", "gross_margin_budget_pct", "gross_margin_actual_pct",
        "vip_customer_count"
    ]
    df_snap = df_snap[cols_snap]
    df_snap.to_csv(os.path.join(ds, "pnj_executive_kpi_snapshot.csv"), index=False, encoding="utf-8")

    # Enrich pnj_store_sales.csv with operational KPI columns for BTTH Task 1
    df_st = pd.read_csv(os.path.join(ds, "pnj_store_sales.csv"))
    df_st["sales_staff_id"] = [f"PNJ_NV_{(i % 35) + 1:03d}" for i in range(len(df_st))]
    df_st["operating_cost_vnd"] = (df_st["net_revenue_vnd"] * 0.065).round(0).astype(int)
    df_st["showcase_inventory_qty"] = [rng.randint(18, 95) for _ in range(len(df_st))]
    df_st["consultation_leads"] = [rng.randint(1, 4) for _ in range(len(df_st))]
    df_st.to_csv(os.path.join(ds, "pnj_store_sales.csv"), index=False, encoding="utf-8")

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ BÁO CÁO QUẢN TRỊ ĐA TẦNG (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 12: Advanced Reporting & Decision Intelligence
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`pnj_store_sales.csv`** | 420 dòng | CSV (UTF-8) | Giao dịch bán lẻ đa chi nhánh PNJ gồm doanh thu thuần (`net_revenue_vnd`), giá vốn (`cogs_vnd`), lợi nhuận gộp (`gross_profit_vnd`), chi phí vận hành (`operating_cost_vnd`), nhân viên tư vấn (`sales_staff_id`) và tồn kho trưng bày (`showcase_inventory_qty`). |
| **`pnj_executive_kpi_snapshot.csv`** | 60 dòng | CSV (UTF-8) | Bảng tổng hợp KPI cấp điều hành theo vùng (`region_code`), kênh bán (`sales_channel`, gồm cả `TT_ThuongMai`), dòng sản phẩm (`product_line`), gồm `revenue_budget_bil`, `revenue_actual_bil`, `gross_profit_bil` và số lượng khách VIP (`vip_customer_count`). |
| **`pnj_product_margins.csv`** | 20 dòng | CSV (UTF-8) | Danh mục chuẩn biên lợi nhuận mục tiêu và giá trị hóa đơn trung bình theo dòng trang sức PNJ. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `pnj_executive_kpi_snapshot.csv` (60 dòng):**
  - Tổng Doanh thu kế hoạch (`SUM(revenue_budget_bil)`): **{df_snap['revenue_budget_bil'].sum():,.2f} tỷ VNĐ**
  - Tổng Doanh thu thực tế (`SUM(revenue_actual_bil)`): **{df_snap['revenue_actual_bil'].sum():,.2f} tỷ VNĐ**
  - Tổng Lợi nhuận gộp thực tế (`SUM(gross_profit_bil)`): **{df_snap['gross_profit_bil'].sum():,.2f} tỷ VNĐ**
  - Tổng lượng khách hàng VIP (`SUM(vip_customer_count)`): **{int(df_snap['vip_customer_count'].sum()):,} khách hàng**
- **Tệp `pnj_store_sales.csv` (420 giao dịch):**
  - Tổng Doanh thu thuần (`SUM(net_revenue_vnd)`): **{int(df_st['net_revenue_vnd'].sum()):,} VNĐ**
  - Tổng Lợi nhuận gộp (`SUM(gross_profit_vnd)`): **{int(df_st['gross_profit_vnd'].sum()):,} VNĐ**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print("[S12 OK] Upgraded pnj_executive_kpi_snapshot.csv + pnj_store_sales.csv")


# ==============================================================================
# SESSION 13: DOJI (AUTONOMOUS BI AGENT: TRANSACTIONS WITH COGS/GP + REGIONS)
# ==============================================================================
def build_s13():
    ds = s_ds_dir("Session 13")
    rng = random.Random(202613)

    df_tgt = pd.read_csv(os.path.join(ds, "doji_regional_target.csv"))
    reg_norm = {"Mien Bac": "North", "Mien Trung": "Central", "Mien Nam": "South"}
    df_tgt["Region"] = [reg_norm.get(r, r) if r in reg_norm else ("North" if "Bac" in str(r) or "Ha Noi" in str(r) else ("Central" if "Trung" in str(r) or "Da Nang" in str(r) else (r if r in ("North", "Central", "South") else "South"))) for r in df_tgt["Region"]]
    if "Store_Area_Sqm" not in df_tgt.columns:
        df_tgt["Store_Area_Sqm"] = [rng.choice([85, 110, 140, 180, 240]) for _ in range(len(df_tgt))]
    if "Target_Gross_Margin_Pct" not in df_tgt.columns:
        df_tgt["Target_Gross_Margin_Pct"] = [round(rng.uniform(16.5, 22.0), 1) for _ in range(len(df_tgt))]
    df_tgt.to_csv(os.path.join(ds, "doji_regional_target.csv"), index=False, encoding="utf-8")
    branches = df_tgt[["Branch_ID", "Branch_Name", "Region", "Monthly_Target_VND"]].to_dict("records")

    prod_lines = [
        ("Vang 24K", "Au_9999", 0.035, 84000000),
        ("Trang suc Kim cuong", "Diamond_18K", 0.285, 65000000),
        ("Trang suc Cuoi Wedding Land", "Gold_18K", 0.240, 32000000),
        ("Dong ho Cao cap", "Luxury_Watch", 0.220, 45000000),
    ]
    segments = ["VIP_Elite", "Wedding_Couple", "Investment_Buyer", "Walk_In_Retail"]
    reps = [f"DOJI_SR_{k:03d}" for k in range(1, 41)]

    tx_rows = []
    base_d = datetime.date(2024, 10, 1)
    for i in range(1, 451):
        br = branches[i % len(branches)]
        pline, gtype, base_m, unit_val = rng.choices(prod_lines, weights=[0.32, 0.28, 0.25, 0.15])[0]
        qty = rng.choices([1, 2, 3], weights=[0.72, 0.22, 0.06])[0]
        wt_luong = round(qty * rng.uniform(0.3, 2.0), 2) if gtype == "Au_9999" else round(qty * rng.uniform(0.1, 0.45), 2)
        tx_val = int(round(qty * unit_val * rng.uniform(0.75, 1.35) / 100000.0) * 100000)
        m_pct = round(base_m * 100.0 * rng.uniform(0.90, 1.10), 2)
        if i in (22, 118):
            m_pct = -1.50
        elif i in (75, 240):
            m_pct = 63.50
        gp = int(round(tx_val * m_pct / 100.0))
        cogs = tx_val - gp
        if i in (15, 48, 92, 145, 210, 275, 330, 395):
            sat = rng.choice([1.5, 2.0])
        elif i in (60, 175, 290, 410):
            sat = 3.0
        else:
            sat = round(rng.choices([3.5, 4.0, 4.5, 5.0], weights=[0.08, 0.22, 0.42, 0.28])[0], 1)

        tx_rows.append({
            "Transaction_ID": f"DOJI_TX_{50000 + i}",
            "Branch_ID": br["Branch_ID"],
            "Branch_Name": br["Branch_Name"],
            "Region": br["Region"],
            "Product_Line": pline,
            "Gold_Type": gtype,
            "Customer_Segment": rng.choice(segments),
            "Quantity_Pieces": qty,
            "Weight_Luong": wt_luong,
            "Price_Per_Luong_VND": 84000000,
            "Transaction_Value": tx_val,
            "Total_Amount_VND": tx_val,
            "COGS_VND": cogs,
            "Gross_Profit": gp,
            "Margin_Percentage": m_pct,
            "Sales_Rep_ID": rng.choice(reps),
            "Satisfaction_Score": sat,
            "Payment_Channel": rng.choice(["Bank_Transfer", "Credit_Card", "VNPay_QR", "Cash"]),
            "Transaction_Date": (base_d + datetime.timedelta(days=rng.randint(0, 29))).strftime("%Y-%m-%d"),
        })

    df_tx = pd.DataFrame(tx_rows)
    # Calibrate Monthly_Target_VND in regional_target & branch_scorecard so overall achievement is ~94.2%
    total_actual_rev = df_tx["Transaction_Value"].sum()
    desired_total_target = total_actual_rev / 0.942
    scale_t = desired_total_target / df_tgt["Monthly_Target_VND"].sum()
    df_tgt["Monthly_Target_VND"] = (df_tgt["Monthly_Target_VND"] * scale_t / 1000000.0).round(0).astype("int64") * 1000000
    df_tgt.to_csv(os.path.join(ds, "doji_regional_target.csv"), index=False, encoding="utf-8")

    # Rebuild doji_branch_scorecard.csv consistently from df_tx & df_tgt
    br_rev = df_tx.groupby("Branch_ID")["Transaction_Value"].sum().to_dict()
    sc_rows = []
    for _, brow in df_tgt.iterrows():
        bid = brow["Branch_ID"]
        t_rev = int(brow["Monthly_Target_VND"])
        a_rev = int(br_rev.get(bid, 0))
        ach = round(a_rev / t_rev * 100.0, 2) if t_rev > 0 else 0.0
        opex = int(brow["Monthly_Rent_VND"] + brow["Staff_Count"] * 14500000 + brow["Security_Insurance_Cost_VND"])
        opex_pct = round(opex / a_rev * 100.0, 2) if a_rev > 0 else 0.0
        grade = "A_Exceed" if ach >= 100.0 else ("B_OnTrack" if ach >= 90.0 else "C_Underperform")
        sc_rows.append({
            "Branch_ID": bid,
            "Branch_Name": brow["Branch_Name"],
            "Region": brow["Region"],
            "Target_Revenue_VND": t_rev,
            "Actual_Revenue_VND": a_rev,
            "Achievement_Pct": ach,
            "Operating_Expenses_VND": opex,
            "OPEX_to_Revenue_Pct": opex_pct,
            "Performance_Grade": grade,
        })
    df_sc = pd.DataFrame(sc_rows)
    df_tx.to_csv(os.path.join(ds, "doji_store_transactions.csv"), index=False, encoding="utf-8")
    df_sc.to_csv(os.path.join(ds, "doji_branch_scorecard.csv"), index=False, encoding="utf-8")

    overall_ach = df_tx["Transaction_Value"].sum() / df_tgt["Monthly_Target_VND"].sum() * 100.0
    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ AUTONOMOUS BI AGENT (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 13: Thực hành xây dựng Autonomous Business Intelligence Agent
### Doanh nghiệp nghiên cứu: Tập đoàn Vàng bạc Đá quý DOJI

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`doji_store_transactions.csv`** | 450 dòng | CSV (UTF-8) | Giao dịch bán lẻ tại 30 trung tâm kim hoàn DOJI trên 3 miền (`North`, `Central`, `South`) thuộc 4 nhóm hàng (`Vang 24K`, `Trang suc Kim cuong`, `Trang suc Cuoi Wedding Land`, `Dong ho Cao cap`), gồm đầy đủ `Transaction_Value`, `COGS_VND`, `Gross_Profit`, `Margin_Percentage`, `Customer_Segment`, `Sales_Rep_ID` và `Satisfaction_Score`. |
| **`doji_regional_target.csv`** | 30 dòng | CSV (UTF-8) | Chỉ tiêu doanh thu kế hoạch (`Monthly_Target_VND`), chi phí thuê mặt bằng, nhân sự và bảo hiểm của 30 chi nhánh DOJI. |
| **`doji_branch_scorecard.csv`** | 30 dòng | CSV (UTF-8) | Thẻ điểm tổng hợp hiệu suất chi nhánh (`Achievement_Pct`, `OPEX_to_Revenue_Pct`, `Performance_Grade`). |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `doji_store_transactions.csv` (450 giao dịch) & `doji_regional_target.csv` (30 chi nhánh):**
  - Tổng Doanh thu thực tế toàn chuỗi (`SUM(Transaction_Value)`): **{int(df_tx['Transaction_Value'].sum()):,} VNĐ**
  - Tổng Chỉ tiêu doanh thu kế hoạch (`SUM(Monthly_Target_VND)`): **{int(df_tgt['Monthly_Target_VND'].sum()):,} VNĐ** *(Tỷ lệ hoàn thành kế hoạch toàn chuỗi = **{overall_ach:.1f}%**)*
  - Tổng Lợi nhuận gộp toàn chuỗi (`SUM(Gross_Profit)`): **{int(df_tx['Gross_Profit'].sum()):,} VNĐ**
  - Biên lợi nhuận gộp bình quân gia quyền: **{df_tx['Gross_Profit'].sum()/df_tx['Transaction_Value'].sum()*100:.2f}%**
  - Điểm hài lòng trung bình (`MEAN(Satisfaction_Score)`): **{df_tx['Satisfaction_Score'].mean():.2f} / 5.0**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print(f"[S13 OK] DOJI 450 tx with COGS/GP, overall achievement = {overall_ach:.2f}%")


# ==============================================================================
# SESSION 14: VIETTEL POST (TRANSIT HUBS + 60-DAY VOLUME + MVP OPERATING COST)
# ==============================================================================
def build_s14():
    ds = s_ds_dir("Session 14")
    rng = random.Random(202614)

    # 1. NEW viettelpost_transit_hubs.csv (20 hubs)
    provinces = [
        ("VTP_HUB_01", "Kho Trung Chuyen Quang Minh", "Ha Noi", "North", "Mega_Hub", 12000, 18000, 95),
        ("VTP_HUB_02", "Buu Cuc Trung Tam Cau Giay", "Ha Noi", "North", "Delivery_Hub", 1800, 4200, 38),
        ("VTP_HUB_03", "Buu Cuc Hoang Mai", "Ha Noi", "North", "Delivery_Hub", 1600, 3800, 32),
        ("VTP_HUB_04", "Kho Trung Chuyen Hai Phong", "Hai Phong", "North", "Regional_Hub", 4500, 7500, 48),
        ("VTP_HUB_05", "Buu Cuc Bac Ninh", "Bac Ninh", "North", "Delivery_Hub", 1500, 3600, 30),
        ("VTP_HUB_06", "Kho Trung Chuyen Hoa Cam", "Da Nang", "Central", "Mega_Hub", 8500, 12500, 70),
        ("VTP_HUB_07", "Buu Cuc Hai Chau", "Da Nang", "Central", "Delivery_Hub", 1400, 3200, 28),
        ("VTP_HUB_08", "Buu Cuc Vinh Nghe An", "Nghe An", "Central", "Regional_Hub", 3200, 5200, 36),
        ("VTP_HUB_09", "Buu Cuc Nha Trang", "Khanh Hoa", "Central", "Delivery_Hub", 1500, 3400, 29),
        ("VTP_HUB_10", "Kho Trung Chuyen Tan Phu", "TP.HCM", "South", "Mega_Hub", 14000, 22000, 115),
    ]
    for h_i in range(11, 21):
        reg = ["North", "Central", "South"][h_i % 3]
        prov = "TP.HCM" if reg == "South" else ("Ha Noi" if reg == "North" else "Binh Dinh")
        provinces.append((f"VTP_HUB_{h_i:02d}", f"Buu Cuc Khu Vuc {h_i:02d}", prov, reg, "Delivery_Hub", 1500, 3500, 30))

    df_hubs = pd.DataFrame(provinces, columns=[
        "hub_id", "hub_name", "province", "region", "hub_type",
        "warehouse_area_m2", "daily_parcel_capacity", "active_couriers_count"
    ])
    df_hubs["unit_cost_per_parcel_vnd"] = [
        4200 if ht == "Mega_Hub" else (4800 if ht == "Regional_Hub" else 5500)
        for ht in df_hubs["hub_type"]
    ]
    df_hubs.to_csv(os.path.join(ds, "viettelpost_transit_hubs.csv"), index=False, encoding="utf-8")

    # 2. viettelpost_network_volume.csv: 600 rows = 60 days (2024-09-01 .. 2024-10-30) x 10 main hubs/routes
    df_routes = pd.read_csv(os.path.join(ds, "viettelpost_route_costs.csv"))
    routes_sample = df_routes.head(10).to_dict("records")
    start_d = datetime.date(2024, 9, 1)
    net_rows = []
    seq = 0
    for d_i in range(60):
        cur_d = start_d + datetime.timedelta(days=d_i)
        d_str = cur_d.strftime("%Y-%m-%d")
        is_super_sale = d_str in ("2024-09-09", "2024-10-10", "2024-10-20")
        for r_idx in range(10):
            seq += 1
            hub = provinces[r_idx]
            rt = routes_sample[r_idx]
            cap = hub[6]
            couriers = hub[7]

            # Make VTP_HUB_02 & VTP_HUB_10 suffer sustained bottleneck (>92% capacity & >6% late & >80 parcels/courier for 5+ consecutive days around days 18..25 & super sale)
            is_bottleneck = (r_idx in (1, 9) and (18 <= d_i <= 25)) or is_super_sale
            is_spare_hub = (r_idx in (2, 4)) and not is_super_sale
            util = rng.uniform(0.93, 1.08) if is_bottleneck else (rng.uniform(0.48, 0.57) if is_spare_hub else rng.uniform(0.64, 0.85))
            rec_parcels = int(round(cap * util))
            late_rate = rng.uniform(0.065, 0.115) if is_bottleneck else rng.uniform(0.012, 0.038)
            deliv_parcels = int(round(rec_parcels * rng.uniform(0.92, 0.98)))
            late_p = int(round(deliv_parcels * late_rate))
            ontime_p = deliv_parcels - late_p
            backlog_p = max(0, rec_parcels - deliv_parcels)

            wt_ton = round(rec_parcels * 0.0018, 2)
            fuel = int(round(rt["Base_Transport_Cost_VND"] * 0.55 * rng.uniform(0.95, 1.12) / 1000.0) * 1000)
            toll = int(rt["Toll_Fee_VND"])
            driver_alw = 850000
            tot_cost = fuel + toll + driver_alw
            std_sla = int(rt["Standard_SLA_Hours"])
            act_sla = round(std_sla * (rng.uniform(1.05, 1.28) if is_bottleneck else rng.uniform(0.75, 0.98)), 1)

            net_rows.append({
                "trip_id": f"VTP_TRP_{seq:04d}",
                "hub_id": hub[0],
                "route_id": rt["Route_ID"],
                "route_name": rt["Route_Name"],
                "trip_date": d_str,
                "active_couriers_count": couriers,
                "parcel_count": rec_parcels,
                "parcels_delivered": deliv_parcels,
                "parcels_backlog": backlog_p,
                "on_time_parcels": ontime_p,
                "late_parcels": late_p,
                "late_delivery_pct": round(late_p / deliv_parcels * 100.0, 2) if deliv_parcels > 0 else 0.0,
                "capacity_utilization_pct": round(rec_parcels / cap * 100.0, 2),
                "parcels_per_courier": round(deliv_parcels / couriers, 2),
                "total_weight_ton": wt_ton,
                "transport_mode": "Truck_8T" if cap >= 10000 else "Van_2T",
                "fuel_cost_vnd": fuel,
                "toll_fee_vnd": toll,
                "driver_allowance_vnd": driver_alw,
                "total_trip_cost_vnd": tot_cost,
                "standard_sla_hours": std_sla,
                "actual_transit_hours": act_sla,
                "is_on_time_sla": 0 if act_sla > std_sla else 1,
                "run_scenario": "SUPER_SALE_SPIKE" if is_super_sale else "NORMAL_DAY",
            })
    df_net = pd.DataFrame(net_rows)
    df_net.to_csv(os.path.join(ds, "viettelpost_network_volume.csv"), index=False, encoding="utf-8")

    # 3. Upgrade vtp_enterprise_analytics_mvp_data.csv (380 rows) with revenue_vnd, operating_cost_vnd, on_time_flag
    df_mvp = pd.read_csv(os.path.join(ds, "vtp_enterprise_analytics_mvp_data.csv"))
    df_mvp["revenue_vnd"] = df_mvp["freight_revenue_vnd"]
    df_mvp["operating_cost_vnd"] = [
        int(round(rev * (rng.uniform(1.06, 1.24) if idx_m % 20 == 0 else rng.uniform(0.62, 0.88)) / 500.0) * 500)
        for idx_m, rev in enumerate(df_mvp["revenue_vnd"])
    ]
    df_mvp["on_time_flag"] = [
        1 if "ON_TIME" in str(st).upper() else 0 for st in df_mvp["delivery_sla_status"]
    ]
    cols_mvp = [
        "tracking_no", "customer_segment", "service_type", "route_origin", "route_dest",
        "package_weight_kg", "revenue_vnd", "freight_revenue_vnd", "operating_cost_vnd",
        "on_time_flag", "delivery_sla_status", "customer_satisfaction_csat"
    ]
    df_mvp = df_mvp[cols_mvp]
    df_mvp.to_csv(os.path.join(ds, "vtp_enterprise_analytics_mvp_data.csv"), index=False, encoding="utf-8")

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ LOGISTICS ANALYTICS MVP (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 14: Thực hành phát triển Advanced Data Analytics Agent MVP
### Doanh nghiệp nghiên cứu: Tổng Công ty Cổ phần Bưu chính Viettel (Viettel Post)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`viettelpost_network_volume.csv`** | 600 dòng | CSV (UTF-8) | Dữ liệu vận hành **60 ngày** của 10 kho/bưu cục và tuyến trục trọng điểm (`hub_id`, `route_id`, `parcel_count`, `parcels_delivered`, `late_parcels`, `capacity_utilization_pct`, `parcels_per_courier`, `total_trip_cost_vnd`, gồm cả ngày thường và ngày Siêu Sale `SUPER_SALE_SPIKE`). |
| **`viettelpost_transit_hubs.csv`** | 20 dòng | CSV (UTF-8) | Danh mục các kho trung chuyển và bưu cục trọng điểm gồm diện tích kho (`warehouse_area_m2`), công suất ngày (`daily_parcel_capacity`) và quân số bưu tá (`active_couriers_count`). |
| **`viettelpost_route_costs.csv`** | 45 dòng | CSV (UTF-8) | Định mức chi phí cầu đường, chi phí vận tải cơ sở và chuẩn SLA của 45 tuyến vận chuyển. |
| **`vtp_enterprise_analytics_mvp_data.csv`** | 380 dòng | CSV (UTF-8) | Dữ liệu vận đơn cấp chi tiết gồm doanh thu (`revenue_vnd`), chi phí vận hành (`operating_cost_vnd`), cờ giao đúng hạn (`on_time_flag`) và điểm hài lòng (`customer_satisfaction_csat`). |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `viettelpost_network_volume.csv` (600 dòng — 60 ngày × 10 bưu cục/tuyến):**
  - Tổng sản lượng bưu kiện tiếp nhận (`SUM(parcel_count)`): **{int(df_net['parcel_count'].sum()):,} bưu kiện**
  - Tổng sản lượng giao thành công (`SUM(parcels_delivered)`): **{int(df_net['parcels_delivered'].sum()):,} bưu kiện**
  - Tỷ lệ giao đúng hẹn toàn mạng lưới (`SUM(on_time_parcels) / SUM(parcels_delivered)`): **{df_net['on_time_parcels'].sum()/df_net['parcels_delivered'].sum()*100:.2f}%**
  - Tổng chi phí vận chuyển chuyến (`SUM(total_trip_cost_vnd)`): **{int(df_net['total_trip_cost_vnd'].sum()):,} VNĐ**
- **Tệp `vtp_enterprise_analytics_mvp_data.csv` (380 vận đơn):**
  - Tổng doanh thu cước (`SUM(revenue_vnd)`): **{int(df_mvp['revenue_vnd'].sum()):,} VNĐ**
  - Tổng chi phí vận hành (`SUM(operating_cost_vnd)`): **{int(df_mvp['operating_cost_vnd'].sum()):,} VNĐ**
  - Tỷ lệ vận đơn đúng hạn (`MEAN(on_time_flag)`): **{df_mvp['on_time_flag'].mean()*100:.2f}%**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print("[S14 OK] Created viettelpost_transit_hubs.csv + 60-day network volume + MVP operating_cost_vnd")


# ==============================================================================
# SESSION 15: MASAN GROUP (CAPSTONE: CROSS-SELL MATRIX + WIN MEMBER AOV + STRESS TEST)
# ==============================================================================
def build_s15():
    ds = s_ds_dir("Session 15")
    rng = random.Random(202615)

    # 1. NEW masan_cross_selling_matrix.csv (20 brand pairs)
    pairs = [
        ("CS_01", "Omachi_Noodles", "MEATDeli_Pork", "Combo Bua An Dinh Duong Omachi + MEATDeli", 34.8, 42.5, 29.4, 68000),
        ("CS_02", "Omachi_Noodles", "Ponnie_Sausage", "Combo Bua An Tron Goi Omachi + Ponnie + Vinh Hao", 38.2, 45.0, 31.2, 55000),
        ("CS_03", "Chinsu_Condiments", "MEATDeli_Pork", "Combo Bep Viet Chinsu + Thit Mat MEATDeli", 41.5, 48.2, 33.0, 72000),
        ("CS_04", "WinMart_Fresh_Produce", "Chinsu_Condiments", "Combo Rau Thit Tuoi + Gia Vi Chinsu", 44.0, 51.0, 30.5, 49000),
        ("CS_05", "PhucLong_Tea", "WinMart_Bakery", "Combo Tra Sua Phuc Long + Banh Tuoi WinMart", 29.6, 39.4, 46.8, 42000),
        ("CS_06", "Vinacafe_Coffee", "WakeUp247_Energy", "Combo Tinh Tao Buoi Sang Vinacafe", 24.5, 36.0, 35.2, 38000),
        ("CS_07", "VinhHao_MineralWater", "Omachi_Noodles", "Combo Tien Loi Di Lam Vinh Hao + Omachi", 31.2, 40.8, 28.5, 32000),
        ("CS_08", "Kokomi_Noodles", "Chinsu_Condiments", "Combo Tiet Kiem Gia Dinh Kokomi + Nuoc Mam Nam Ngu", 36.4, 44.1, 26.8, 41000),
        ("CS_09", "MEATDeli_Pork", "Ponnie_Sausage", "Combo Dam Sach Cho Tre Nho MEATDeli + Ponnie", 27.8, 38.5, 32.4, 64000),
        ("CS_10", "Chante_HomeCare", "WinMart_PrivateLabel", "Combo Cham Soc Nha Cua Chante + WinMart Good", 22.4, 33.2, 34.0, 59000),
    ]
    for p_i in range(11, 21):
        b1, b2 = rng.sample(["Omachi_Noodles", "MEATDeli_Pork", "Chinsu_Condiments", "PhucLong_Tea", "Vinacafe_Coffee", "Ponnie_Sausage", "VinhHao_MineralWater"], 2)
        pairs.append((
            f"CS_{p_i:02d}", b1, b2, f"Goi Mua Kem {b1} & {b2}",
            round(rng.uniform(18.0, 35.0), 1), round(rng.uniform(28.0, 43.0), 1),
            round(rng.uniform(25.0, 38.0), 1), rng.choice([35000, 45000, 52000, 60000])
        ))
    df_cs = pd.DataFrame(pairs, columns=[
        "pair_id", "primary_brand", "cross_sell_brand", "combo_name",
        "basket_penetration_pct", "repeat_purchase_rate_pct",
        "gross_margin_contribution_pct", "avg_combo_uplift_vnd"
    ])
    df_cs.to_csv(os.path.join(ds, "masan_cross_selling_matrix.csv"), index=False, encoding="utf-8")

    # 2. Upgrade masan_consumer_ecosystem.csv (350 rows):
    # Calibrate WIN Member (is_win_member=1, 220 rows) AOV = 185,000 VND vs Non-Member (is_win_member=0, 130 rows) AOV = 120,000 VND (+54.2%),
    # repeat_orders_quarter +35% higher for WIN Members, plus region & order_date (incl. Central rainy months Sep-Nov with Chinsu_Condiments!)
    eco_rows = []
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Mien Tay"]
    brands = ["Omachi_Noodles", "MEATDeli_Pork", "Chinsu_Condiments", "PhucLong_Tea", "Vinacafe_Coffee", "Ponnie_Sausage", "VinhHao_MineralWater"]
    base_d = datetime.date(2024, 7, 1)
    for i in range(1, 351):
        is_win = 1 if i <= 220 else 0
        reg = regions[i % 4]
        cur_d = base_d + datetime.timedelta(days=rng.randint(0, 150))
        is_rainy_central = (reg == "Mien Trung" and cur_d.month in (9, 10, 11))
        brand = "Chinsu_Condiments" if (is_rainy_central and rng.random() < 0.55) else rng.choice(brands)
        has_mc = 1 if rng.random() < (0.82 if is_win else 0.62) else 0

        if is_win:
            items = rng.randint(4, 8)
            disc = rng.choice([10000, 15000, 20000])
            raw_checkout = int(round(rng.gauss(185000, 22000) / 1000.0) * 1000)
            pts = max(10, raw_checkout // 1000)
            rep_q = rng.choice([5, 6, 7, 8])  # avg ~6.5
        else:
            items = rng.randint(2, 5)
            disc = 0
            raw_checkout = int(round(rng.gauss(120000, 18000) / 1000.0) * 1000)
            pts = 0
            rep_q = rng.choice([4, 5, 5, 5])  # avg ~4.8 -> 6.5/4.8 = +35.4%!

        eco_rows.append({
            "order_id": f"MSN_ECO_{1000 + i}",
            "order_date": cur_d.strftime("%Y-%m-%d"),
            "region": reg,
            "store_type": rng.choice(["WinMart_Supermarket", "WinMart_Plus", "WIN_Life_Hub"]),
            "is_win_member": is_win,
            "consumer_brand": brand,
            "has_masan_consumer_item": has_mc,
            "cross_sell_bundle_id": rng.choice(["CS_01", "CS_02", "CS_03", "NONE"]),
            "cart_basket_size_items": items,
            "bundle_discount_vnd": disc,
            "discount_pct": round(disc / max(1, raw_checkout + disc) * 100.0, 1),
            "total_checkout_vnd": raw_checkout,
            "win_member_points_earned": pts,
            "repeat_orders_quarter": rep_q,
        })
    df_eco = pd.DataFrame(eco_rows)
    # Exact mean calibration to 185,000 VND and 120,000 VND!
    win_diff = int(round(185000 - df_eco.loc[df_eco["is_win_member"] == 1, "total_checkout_vnd"].mean()))
    non_diff = int(round(120000 - df_eco.loc[df_eco["is_win_member"] == 0, "total_checkout_vnd"].mean()))
    df_eco.loc[df_eco["is_win_member"] == 1, "total_checkout_vnd"] += win_diff
    df_eco.loc[df_eco["is_win_member"] == 0, "total_checkout_vnd"] += non_diff
    df_eco.to_csv(os.path.join(ds, "masan_consumer_ecosystem.csv"), index=False, encoding="utf-8")

    # 3. Upgrade masan_capstone_stress_test_sales.csv (480 rows) with store_or_hub_id, gross_revenue_vnd, cogs_vnd, logistics_cost_vnd, error_flag
    df_st = pd.read_csv(os.path.join(ds, "masan_capstone_stress_test_sales.csv"))
    df_st["store_or_hub_id"] = [f"MSN_LOC_{(i % 45) + 1:03d}" for i in range(len(df_st))]
    df_st["gross_revenue_vnd"] = df_st["stressed_revenue_vnd"]
    df_st["cogs_vnd"] = df_st["stressed_cogs_vnd"]
    df_st["logistics_cost_vnd"] = (df_st["gross_revenue_vnd"] * 0.058).round(0).astype("int64")

    err_flags = [0] * len(df_st)
    for idx_e in [10, 55, 130, 215, 340]:
        err_flags[idx_e] = 1  # 1 = NEGATIVE_REVENUE_TRAP
        df_st.loc[idx_e, "gross_revenue_vnd"] = -abs(int(df_st.loc[idx_e, "gross_revenue_vnd"]))
    for idx_e in [28, 92, 178, 264, 395]:
        err_flags[idx_e] = 2  # 2 = MISSING_STORE_HUB
        df_st.loc[idx_e, "store_or_hub_id"] = None
    for idx_e in [44, 150, 290, 410]:
        err_flags[idx_e] = 3  # 3 = EXTREME_LOGISTICS_SPIKE
        df_st.loc[idx_e, "logistics_cost_vnd"] = int(df_st.loc[idx_e, "gross_revenue_vnd"] * 0.48)
    df_st["error_flag"] = err_flags

    cols_st = [
        "stress_test_id", "scenario", "business_unit", "store_or_hub_id", "unit_name",
        "transaction_timestamp", "gross_revenue_vnd", "cogs_vnd", "logistics_cost_vnd",
        "base_revenue_vnd", "stressed_revenue_vnd", "stressed_cogs_vnd",
        "stressed_gross_profit_vnd", "stressed_margin_pct", "liquidity_risk_level", "error_flag"
    ]
    df_st = df_st[cols_st]
    df_st.to_csv(os.path.join(ds, "masan_capstone_stress_test_sales.csv"), index=False, encoding="utf-8")

    win_aov = df_eco[df_eco["is_win_member"] == 1]["total_checkout_vnd"].mean()
    non_aov = df_eco[df_eco["is_win_member"] == 0]["total_checkout_vnd"].mean()
    clean_st = df_st[df_st["error_flag"] == 0]

    dd = rf"""# TỪ ĐIỂN DỮ LIỆU ĐỒ ÁN TỔNG HỢP HỆ SINH THÁI POINT-OF-LIFE (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 15: Thực hành tổng hợp (Capstone Project)
### Doanh nghiệp nghiên cứu: Tập đoàn Masan (WinCommerce, Masan Consumer, Masan MEATLife, Phúc Long)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`masan_consumer_ecosystem.csv`** | 350 dòng | CSV (UTF-8) | Giao dịch giỏ hàng tích hợp hệ sinh thái Masan theo vùng (`region`), ngày (`order_date`), phân nhóm Hội viên WIN (`is_win_member = 1` vs khách thường `0`), tỷ lệ hiện diện sản phẩm Masan Consumer (`has_masan_consumer_item`) và tần suất mua lặp lại (`repeat_orders_quarter`). |
| **`masan_cross_selling_matrix.csv`** | 20 dòng | CSV (UTF-8) | Ma trận bán chéo giữa các thương hiệu chủ lực (Omachi, MEATDeli, Chinsu, Ponnie, Vĩnh Hảo, Phúc Long) gồm `basket_penetration_pct`, `repeat_purchase_rate_pct` và `gross_margin_contribution_pct`. |
| **`masan_synergy_metrics.csv`** | 40 dòng | CSV (UTF-8) | Chỉ số đo lường hiệu ứng hiệp lực doanh thu và tiết kiệm chi phí dùng chung trên 5 vùng miền. |
| **`masan_capstone_stress_test_sales.csv`** | 480 dòng | CSV (UTF-8) | Dữ liệu kiểm thử áp lực đa đơn vị kinh doanh (`business_unit`, `store_or_hub_id`, `gross_revenue_vnd`, `cogs_vnd`, `logistics_cost_vnd`) kèm 14 bản ghi bẫy dữ liệu (`error_flag != 0`: `1` = doanh thu âm, `2` = thiếu mã điểm bán/kho, `3` = chi phí kho vận đột biến; `0` = hợp lệ) để kiểm định cơ chế cách ly tự động. |
| **`masan_capstone_inventory_finance.csv`** | 20 dòng | CSV (UTF-8) | Chỉ số vốn lưu động, vòng quay tồn kho, dòng tiền hoạt động và biên lợi nhuận gộp mục tiêu theo từng khối kinh doanh. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `masan_consumer_ecosystem.csv` (350 giỏ hàng):**
  - Tổng doanh thu thanh toán (`SUM(total_checkout_vnd)`): **{int(df_eco['total_checkout_vnd'].sum()):,} VNĐ**
  - Giá trị giỏ hàng trung bình (AOV) của Hội viên WIN (`is_win_member == 1`, 220 đơn): **{win_aov:,.0f} VNĐ/đơn** vs Khách vãng lai (`is_win_member == 0`, 130 đơn): **{non_aov:,.0f} VNĐ/đơn** *(cao hơn **+{(win_aov/non_aov - 1)*100:.1f}%**)*
  - Tỷ lệ giỏ hàng có chứa sản phẩm Masan Consumer (`MEAN(has_masan_consumer_item)`): **{df_eco['has_masan_consumer_item'].mean()*100:.1f}%**
- **Tệp `masan_capstone_stress_test_sales.csv` (480 bản ghi):**
  - Số bản ghi hợp lệ (`error_flag == 0`): **{len(clean_st)} / 480 dòng** *(14 bản ghi bẫy lỗi `error_flag != 0` cần tách vào nhật ký cách ly)*
  - Tổng doanh thu gộp tập sạch (`SUM(gross_revenue_vnd)` của 466 dòng hợp lệ `error_flag == 0`): **{int(clean_st['gross_revenue_vnd'].sum()):,} VNĐ**
"""
    with open(os.path.join(ds, "DATA_DICTIONARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(dd)
    print(f"[S15 OK] WIN AOV={win_aov:,.0f} vs Non-WIN={non_aov:,.0f} (+{(win_aov/non_aov-1)*100:.1f}%), created masan_cross_selling_matrix.csv")


if __name__ == "__main__":
    build_s06()
    build_s07()
    build_s08()
    build_s09()
    build_s10()
    build_s11()
    build_s12()
    build_s13()
    build_s14()
    build_s15()
    print("\nHOÀN TẤT 100% NÂNG CẤP DATASETS & DATA_DICTIONARY CHO SESSION 06 -> SESSION 15!")
