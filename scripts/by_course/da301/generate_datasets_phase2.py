# -*- coding: utf-8 -*-
"""
generate_datasets_phase2.py
================================================================================
Sinh bộ dữ liệu chuẩn hóa, giàu tính thực tế và đủ phức tạp cho:
- Session 07: GHTK (Advanced Data Integration & Multi-source Schema)
- Session 08: FPT Long Châu (Midterm Practical Exam - Healthcare Retail)
- Session 09: J&T Express & GHTK (Automated Data Pipeline & Logistics)
- Session 10: WinCommerce (Time Series Demand Forecasting & Clustering)
- Session 11: Co.opmart (Fresh Food Inventory Optimization & EOQ/ROP)
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import random
import datetime
import pandas as pd
import numpy as np

random.seed(42)
np.random.seed(42)

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

# ==============================================================================
# SESSION 07: GHTK - DATA INTEGRATION & MULTI-SOURCE SCHEMA
# ==============================================================================
def generate_session_07():
    ds_dir = os.path.join(BASE_DIR, "Session 07 - Advanced Data Integration & Agentic Workflow", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. ghtk_b2b_merchants.csv (40 merchants)
    industries = ["Fashion & Apparel", "Consumer Electronics", "Cosmetics & Beauty", "Home & Living", "FMCG Food"]
    merchants = []
    for i in range(1, 41):
        mid = f"MCH_{1000 + i}"
        mname = f"Shop Đối Tác {i} Online"
        ind = industries[(i - 1) % len(industries)]
        tier = "VIP_Diamond" if i <= 8 else ("Gold" if i <= 20 else "Standard")
        merchants.append({
            "merchant_id": mid,
            "merchant_name": mname,
            "industry": ind,
            "contract_tier": tier,
            "api_webhook_url": f"https://api.merchant{i}.vn/ghtk-webhook",
            "daily_order_quota": random.randint(50, 1500),
            "discount_rate_pct": 15.0 if tier == "VIP_Diamond" else (10.0 if tier == "Gold" else 5.0)
        })
    df_merchants = pd.DataFrame(merchants)
    df_merchants.to_csv(os.path.join(ds_dir, "ghtk_b2b_merchants.csv"), index=False, encoding="utf-8")
    
    # 2. ghtk_multi_source_schema_sample.csv (380 rows)
    provinces = ["Ha Noi", "TP Ho Chi Minh", "Da Nang", "Hai Phong", "Can Tho", "Binh Duong", "Dong Nai", "Nghe An"]
    sources = ["SHOPEE_OPENAPI", "TIKTOK_SHOP_SYNC", "LAZADA_CONNECTOR", "DIRECT_ERP_B2B"]
    statuses = ["DELIVERED_SUCCESS", "DELIVERED_SUCCESS", "DELIVERED_SUCCESS", "RETURNING_SENDER", "IN_TRANSIT"]
    
    multi_sources = []
    base_date = datetime.date(2024, 10, 1)
    for i in range(1, 381):
        oref = f"GHTK_REF_{20000 + i}"
        p_sys = random.choice(sources)
        s_prov = random.choice(provinces)
        r_prov = random.choice([p for p in provinces if p != s_prov] + [s_prov])
        weight_g = int(random.choices([250, 500, 1200, 2500, 4800], weights=[0.40, 0.30, 0.15, 0.10, 0.05])[0])
        cod = int(random.choice([0, 150000, 280000, 450000, 850000, 1500000]))
        fee = int(22000 + (weight_g / 500.0) * 4500 + (12000 if s_prov != r_prov else 0))
        status = random.choice(statuses)
        transit_days = random.randint(1, 4) if status == "DELIVERED_SUCCESS" else random.randint(3, 7)
        c_date = base_date + datetime.timedelta(days=random.randint(0, 30))
        
        multi_sources.append({
            "order_ref": oref,
            "partner_system_id": p_sys,
            "creation_date": c_date.strftime("%Y-%m-%d"),
            "sender_province": s_prov,
            "receiver_province": r_prov,
            "package_weight_gram": weight_g,
            "cod_amount_vnd": cod,
            "shipping_fee_vnd": fee,
            "delivery_status": status,
            "transit_days": transit_days,
            "is_inter_provincial": 1 if s_prov != r_prov else 0
        })
    df_multi = pd.DataFrame(multi_sources)
    df_multi.to_csv(os.path.join(ds_dir, "ghtk_multi_source_schema_sample.csv"), index=False, encoding="utf-8")
    
    # 3. ghtk_shipment_orders_batch.csv & ghtk_cod_reconciliation_batch.csv (350 rows matching)
    shipments = []
    reconciliations = []
    for i in range(1, 351):
        wid = f"WB_GHTK_{50000 + i}"
        m_id = random.choice(df_merchants["merchant_id"].tolist())
        c_date = base_date + datetime.timedelta(days=random.randint(0, 25))
        w_g = random.randint(200, 3500)
        orig = random.choice(["Hub_HaNoi_BacTuLiem", "Hub_HCM_TanBinh", "Hub_DaNang_LienChieu"])
        dest = random.choice(["Hub_HCM_TanBinh", "Hub_HaNoi_BacTuLiem", "Hub_CanTho_NinhKieu", "Hub_HaiPhong_LeChan"])
        cod_vnd = int(random.choice([0, 180000, 320000, 560000, 1200000]))
        status = random.choices(["COMPLETED", "RETURNED", "PENDING"], weights=[0.85, 0.10, 0.05])[0]
        
        shipments.append({
            "waybill_id": wid,
            "merchant_id": m_id,
            "creation_date": c_date.strftime("%Y-%m-%d"),
            "weight_gram": w_g,
            "origin_hub": orig,
            "destination_hub": dest,
            "cod_amount_vnd": cod_vnd,
            "delivery_status": status
        })
        
        # Reconciliation: Intentional mismatch on ~12 records for agent to identify
        recon_date = (c_date + datetime.timedelta(days=random.randint(2, 5))).strftime("%Y-%m-%d")
        fee_vnd = int(25000 + (w_g / 1000.0) * 8000)
        coll_vnd = cod_vnd
        mismatch_flag = "NORMAL"
        if i in [14, 45, 92, 138, 185, 220, 265, 310]:
            coll_vnd = cod_vnd - random.choice([20000, 50000, 100000]) # Short collection mismatch
            mismatch_flag = "MISMATCH_COD_AMOUNT"
        elif i in [33, 115, 204, 290]:
            fee_vnd = fee_vnd + 15000 # Fee discrepancy
            mismatch_flag = "MISMATCH_FEE_CALCULATION"
            
        reconciliations.append({
            "waybill_id": wid,
            "reconciliation_date": recon_date,
            "cod_expected_vnd": cod_vnd,
            "cod_collected_vnd": coll_vnd if status == "COMPLETED" else 0,
            "service_fee_vnd": fee_vnd,
            "net_transfer_to_merchant_vnd": (coll_vnd - fee_vnd) if status == "COMPLETED" else -fee_vnd,
            "transfer_status": "TRANSFERRED" if status == "COMPLETED" and mismatch_flag == "NORMAL" else "HELD_FOR_REVIEW",
            "mismatch_flag": mismatch_flag
        })
    df_ship = pd.DataFrame(shipments)
    df_ship.to_csv(os.path.join(ds_dir, "ghtk_shipment_orders_batch.csv"), index=False, encoding="utf-8")
    df_recon = pd.DataFrame(reconciliations)
    df_recon.to_csv(os.path.join(ds_dir, "ghtk_cod_reconciliation_batch.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & QUY TẮC ĐỐI SOÁT (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 07: Advanced Data Integration & Agentic Workflow
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`ghtk_multi_source_schema_sample.csv`** | 380 dòng | CSV (UTF-8) | Dữ liệu giao hàng đa nguồn (Shopee, TikTok Shop, Lazada, B2B) có cấu trúc trường dị biệt cần tích hợp chuẩn hóa. |
| **`ghtk_b2b_merchants.csv`** | 40 dòng | CSV (UTF-8) | Danh mục khách hàng doanh nghiệp B2B (phân hạng VIP, hạn mức gửi hàng ngày, chiết khấu). |
| **`ghtk_shipment_orders_batch.csv`** | 350 dòng | CSV (UTF-8) | Vận đơn giao hàng phát sinh thực tế trong tuần của GHTK. |
| **`ghtk_cod_reconciliation_batch.csv`** | 350 dòng | CSV (UTF-8) | Dữ liệu đối soát thanh toán tiền thu hộ COD có chứa 12 bản ghi lệch tiền cố ý để Agent kiểm toán. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `ghtk_shipment_orders_batch.csv` (350 vận đơn):**
  - Tổng tiền COD phải thu kỳ vọng: **{df_ship['cod_amount_vnd'].sum():,} VNĐ**
  - Tỷ lệ giao thành công: **{round((df_ship['delivery_status']=='COMPLETED').mean()*100, 1)}%**
- **Tệp `ghtk_cod_reconciliation_batch.csv` (350 bản ghi):**
  - Số bản ghi khớp chuẩn 100% (NORMAL): **{sum(df_recon['mismatch_flag']=='NORMAL')} bản ghi**
  - Số bản ghi phát hiện bất thường cần giữ lại xử lý (HELD_FOR_REVIEW): **{sum(df_recon['mismatch_flag']!='NORMAL')} bản ghi** (8 bản ghi lệch tiền COD thu hộ, 4 bản ghi tính sai cước phí).
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 07 Datasets generated successfully.")

# ==============================================================================
# SESSION 08: FPT LONG CHÂU - MIDTERM PRACTICAL EXAM
# ==============================================================================
def generate_session_08():
    ds_dir = os.path.join(BASE_DIR, "Session 08 - Kiểm tra giữa môn – Advanced Data Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. longchau_pharmacy_master.csv (35 pharmacies)
    provinces = ["Ha Noi", "TP Ho Chi Minh", "Da Nang", "Hai Phong", "Can Tho", "Binh Duong", "Dong Nai", "Thua Thien Hue"]
    stores = []
    for i in range(1, 36):
        sid = f"LC_STR_{i:03d}"
        prov = provinces[(i - 1) % len(provinces)]
        tier = "Tier_1_Hospital_Gate" if i <= 10 else ("Tier_2_Urban_High_Density" if i <= 25 else "Tier_3_Suburban")
        stores.append({
            "Store_ID": sid,
            "Store_Name": f"Nha thuoc FPT Long Chau {prov} {i}",
            "Store_Address": f"So {i*12} Duong Tran Phu, {prov}",
            "Province": prov,
            "Pharmacy_Tier": tier,
            "Pharmacist_In_Charge": f"Duoc si CK1 {chr(65 + (i % 26))}",
            "GPP_Certificate_No": f"GPP_2024_{100 + i}",
            "Open_Year": 2019 + (i % 5)
        })
    df_stores = pd.DataFrame(stores)
    df_stores.to_csv(os.path.join(ds_dir, "longchau_pharmacy_master.csv"), index=False, encoding="utf-8")
    
    # 2. longchau_prescriptions_sales.csv (420 rows)
    med_cats = [
        ("Thuoc Khang Sinh", 1, 145000),
        ("Thuoc Tim Mach - Huyet Ap", 1, 320000),
        ("Thuoc Tieu Duong", 1, 280000),
        ("Thuc Pham Chuc Nang & Vitamin", 0, 450000),
        ("Thuoc Giam Dau - Ha Sot", 0, 45000),
        ("Dung Cu & Thiet Bi Y Te", 0, 185000)
    ]
    sales = []
    base_date = datetime.date(2024, 10, 1)
    
    for i in range(1, 421):
        pid = f"RX_{20000 + i}"
        s_obj = random.choice(stores)
        sid = s_obj["Store_ID"]
        prov = s_obj["Province"]
        cat_info = random.choice(med_cats)
        cat_name, is_rx, avg_p = cat_info
        
        qty = random.choices([1, 2, 3, 5], weights=[0.60, 0.25, 0.10, 0.05])[0]
        u_price = int(random.gauss(avg_p, avg_p * 0.15))
        tot_vnd = qty * u_price
        c_date = (base_date + datetime.timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
        
        # Doctor prescription required compliance check
        doc_no = f"DOC_BV_{random.randint(100, 999)}" if is_rx else "OTC_DIRECT"
        
        # Intentional Compliance Anomaly: 8 records where is_rx == 1 but doc_no is missing
        if is_rx and i in [22, 65, 114, 178, 230, 295, 340, 395]:
            doc_no = "MISSING_PRESCRIPTION"
            
        sales.append({
            "Prescription_ID": pid,
            "Store_ID": sid,
            "Order_Date": c_date,
            "Province": prov,
            "Medicine_Category": cat_name,
            "Is_Prescription_Required": is_rx,
            "Doctor_Prescription_No": doc_no,
            "Customer_Age": random.randint(18, 82),
            "Units_Sold": qty,
            "Unit_Price_VND": u_price,
            "Total_Amount_VND": tot_vnd,
            "Pharmacist_ID": f"PHARM_{random.randint(101, 140)}"
        })
    df_sales = pd.DataFrame(sales)
    df_sales.to_csv(os.path.join(ds_dir, "longchau_prescriptions_sales.csv"), index=False, encoding="utf-8")
    
    # 3. fpt_retail_store_inventory.csv (90 rows)
    inv_records = []
    for s in stores:
        for brand in ["FPT_Shop", "FPT_Long_Chau"]:
            inv_val = round(random.uniform(850.0, 4500.0), 1)
            turnover_days = round(random.uniform(22.0, 68.0), 1)
            expired_sku = random.randint(0, 15) if brand == "FPT_Long_Chau" else 0
            inv_records.append({
                "store_code": s["Store_ID"],
                "brand": brand,
                "inventory_value_mil": inv_val,
                "stock_turnover_days": turnover_days,
                "expired_risk_sku_count": expired_sku,
                "reorder_alert": "YES" if turnover_days > 55.0 or expired_sku > 8 else "NO"
            })
    df_inv = pd.DataFrame(inv_records)
    df_inv.to_csv(os.path.join(ds_dir, "fpt_retail_store_inventory.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ ĐỀ THI GIỮA MÔN (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 08: Kiểm tra giữa môn – Advanced Data Agent
### Doanh nghiệp nghiên cứu: Chuỗi Nhà thuốc FPT Long Châu (FPT Retail)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`longchau_prescriptions_sales.csv`** | 420 dòng | CSV (UTF-8) | Dữ liệu bán lẻ dược phẩm chi tiết có chỉ định toa thuốc y tế (Rx) và thuốc không kê toa (OTC). |
| **`longchau_pharmacy_master.csv`** | 35 dòng | CSV (UTF-8) | Danh mục chuẩn 35 nhà thuốc FPT Long Châu phân theo 3 phân hạng địa điểm (Tier). |
| **`fpt_retail_store_inventory.csv`** | 70 dòng | CSV (UTF-8) | Báo cáo luân chuyển tồn kho và cảnh báo thuốc cận hạn dùng của chuỗi bán lẻ. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `longchau_prescriptions_sales.csv` (420 đơn):**
  - Tổng doanh số bán thuốc toàn chuỗi: **{df_sales['Total_Amount_VND'].sum():,} VNĐ**
  - Tỷ trọng doanh thu nhóm thuốc kê đơn (Rx): **{round((df_sales[df_sales['Is_Prescription_Required']==1]['Total_Amount_VND'].sum() / df_sales['Total_Amount_VND'].sum())*100, 1)}%**
  - Số đơn thuốc kê đơn vi phạm thiếu mã bác sĩ (`MISSING_PRESCRIPTION`): **8 đơn hàng vi phạm cần cách ly kiểm toán y tế**.
- **Tệp `longchau_pharmacy_master.csv` (35 nhà thuốc):**
  - Phân bổ theo Tier: Tier 1 (Cổng bệnh viện lớn - 10 điểm), Tier 2 (Khu dân cư nội đô - 15 điểm), Tier 3 (Ngoại thành - 10 điểm).
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 08 Datasets generated successfully.")

# ==============================================================================
# SESSION 09: J&T EXPRESS - PIPELINE & TARIFF AUTOMATION
# ==============================================================================
def generate_session_09():
    ds_dir = os.path.join(BASE_DIR, "Session 09 - Thực hành xây dựng Automated Data Pipeline Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. jtexpress_hubs_master.csv (20 hubs)
    hubs = [
        ("HUB_HN_01", "Mega Hub Ha Noi Me Linh", "Ha Noi", "Mien Bac", 250000),
        ("HUB_HN_02", "Transit Hub Ha Noi Gia Lam", "Ha Noi", "Mien Bac", 120000),
        ("HUB_HP_01", "Hub Hai Phong An Duong", "Hai Phong", "Mien Bac", 80000),
        ("HUB_DN_01", "Mega Hub Da Nang Hoa Cam", "Da Nang", "Mien Trung", 160000),
        ("HUB_HUE_01", "Hub Thua Thien Hue Huong Thuy", "Thua Thien Hue", "Mien Trung", 60000),
        ("HUB_HCM_01", "Mega Hub TP.HCM Cu Chi", "TP Ho Chi Minh", "Mien Nam", 320000),
        ("HUB_HCM_02", "Transit Hub TP.HCM Tan Binh", "TP Ho Chi Minh", "Mien Nam", 180000),
        ("HUB_BD_01", "Hub Binh Duong Song Than", "Binh Duong", "Mien Nam", 140000),
        ("HUB_CT_01", "Hub Can Tho Tra Noc", "Can Tho", "Mien Tay", 95000),
        ("HUB_DL_01", "Hub Dak Lak Buon Ma Thuot", "Dak Lak", "Tay Nguyen", 70000)
    ]
    for h_idx in range(11, 21):
        hubs.append((f"HUB_SUB_{h_idx:02d}", f"Hub Trung Chuyen {h_idx}", "Vung Ve Tinh", "Lien Vung", 50000))
    df_hubs = pd.DataFrame(hubs, columns=["Hub_ID", "Hub_Name", "Province", "Region", "Capacity_Parcels_Day"])
    df_hubs.to_csv(os.path.join(ds_dir, "jtexpress_hubs_master.csv"), index=False, encoding="utf-8")
    
    # 2. jtexpress_tariffs.csv (15 tariff rules)
    tariffs = [
        ("TF_NOI_TINH", "Noi Tinh Tieu Chuan", 0.0, 2.0, 16500, 3000),
        ("TF_NOI_VUNG", "Lien Tinh Noi Vung", 0.0, 2.0, 26000, 4500),
        ("TF_LIEN_VUNG", "Lien Vung Chuyen Phat Nhanh", 0.0, 2.0, 34000, 7000),
        ("TF_HOA_TOC", "Hoa Toc Duong Hang Khong", 0.0, 1.0, 45000, 12000),
        ("TF_TIET_KIEM", "Duong Bo Tiet Kiem", 0.0, 5.0, 38000, 3500)
    ]
    for t_i in range(6, 16):
        tariffs.append((f"TF_SPECIAL_{t_i:02d}", f"Bieu cuoc dac thu {t_i}", 0.0, 2.0, 28000, 5000))
    df_tariffs = pd.DataFrame(tariffs, columns=["Service_Code", "Service_Name", "Min_Weight_Kg", "Base_Weight_Kg", "Base_Price_VND", "Next_500g_Price_VND"])
    df_tariffs.to_csv(os.path.join(ds_dir, "jtexpress_tariffs.csv"), index=False, encoding="utf-8")
    
    # 3. jtexpress_waybills_day1.csv (450 waybills)
    waybills = []
    base_date = datetime.date(2024, 10, 15)
    for i in range(1, 451):
        wno = f"JT{20241015}{10000 + i}"
        o_hub = random.choice(hubs[:5])[0]
        d_hub = random.choice(hubs[3:])[0]
        stype = random.choice(["TF_NOI_TINH", "TF_NOI_VUNG", "TF_LIEN_VUNG", "TF_HOA_TOC"])
        w_kg = round(random.choices([0.4, 1.2, 2.5, 4.8, 8.5], weights=[0.45, 0.30, 0.15, 0.07, 0.03])[0], 2)
        cod = int(random.choice([0, 120000, 240000, 480000, 950000]))
        
        # Calculate theoretical tariff
        t_row = [t for t in tariffs if t[0] == stype][0]
        base_w, base_p, extra_p = t_row[3], t_row[4], t_row[5]
        extra_w = max(0.0, w_kg - base_w)
        extra_units = int(np.ceil(extra_w / 0.5))
        calc_freight = int(base_p + extra_units * extra_p)
        
        # In 8 records, introduce calculation glitch in manual quoted freight
        quoted_freight = calc_freight
        anomaly_flag = "VALID"
        if i in [18, 54, 112, 180, 245, 310, 385, 430]:
            quoted_freight = calc_freight - 10000 # Undercharged
            anomaly_flag = "TARIFF_UNDERCHARGED"
            
        proc_hours = round(random.uniform(4.5, 36.0), 1)
        status = "DELIVERED" if proc_hours <= 24.0 else "DELAYED"
        
        waybills.append({
            "Waybill_Number": wno,
            "Origin_Hub": o_hub,
            "Destination_Hub": d_hub,
            "Service_Type": stype,
            "Weight_Kg": w_kg,
            "COD_Amount_VND": cod,
            "Quoted_Freight_VND": quoted_freight,
            "Calculated_Standard_Freight_VND": calc_freight,
            "Freight_Discrepancy_VND": quoted_freight - calc_freight,
            "Processing_Hours": proc_hours,
            "Delivery_Status": status,
            "Anomaly_Flag": anomaly_flag
        })
    df_wb = pd.DataFrame(waybills)
    df_wb.to_csv(os.path.join(ds_dir, "jtexpress_waybills_day1.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ PIPELINE (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 09: Thực hành xây dựng Automated Data Pipeline Agent
### Doanh nghiệp nghiên cứu: J&T Express Việt Nam

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`jtexpress_waybills_day1.csv`** | 450 dòng | CSV (UTF-8) | Dữ liệu vận đơn phát sinh trong ngày có gắn trọng lượng, cước báo giá và thời gian luân chuyển qua Hub. |
| **`jtexpress_hubs_master.csv`** | 20 dòng | CSV (UTF-8) | Danh mục các trung tâm chia chọn hàng hóa (Hub) và công suất xử lý bưu kiện mỗi ngày. |
| **`jtexpress_tariffs.csv`** | 15 dòng | CSV (UTF-8) | Bảng cước quy chuẩn theo loại dịch vụ, trọng lượng cơ bản và đơn giá mỗi 500g vượt mức. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `jtexpress_waybills_day1.csv` (450 vận đơn):**
  - Tổng cước phí chuẩn tính toán (`SUM(Calculated_Standard_Freight_VND)`): **{df_wb['Calculated_Standard_Freight_VND'].sum():,} VNĐ**
  - Tổng cước thực tế báo giá (`SUM(Quoted_Freight_VND)`): **{df_wb['Quoted_Freight_VND'].sum():,} VNĐ**
  - Mức thất thoát cước phí do lỗi nhập liệu/báo sai cước: **{abs(df_wb[df_wb['Anomaly_Flag']=='TARIFF_UNDERCHARGED']['Freight_Discrepancy_VND'].sum()):,} VNĐ** (8 vận đơn tính thiếu cước).
  - Tỷ lệ giao hàng đúng hạn cam kết SLA ($\le 24h$): **{round((df_wb['Delivery_Status']=='DELIVERED').mean()*100, 1)}%**.
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 09 Datasets generated successfully.")

# ==============================================================================
# SESSION 10: WINCOMMERCE - TIME SERIES DEMAND FORECASTING
# ==============================================================================
def generate_session_10():
    ds_dir = os.path.join(BASE_DIR, "Session 10 - Tư duy xây dựng Predictive & Decision Support Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. wincommerce_store_cluster.csv (40 stores)
    clusters = ["Urban_High_Density", "Suburban_Residential", "Office_Express_CBD", "Rural_Township"]
    stores = []
    for i in range(1, 41):
        cid = clusters[(i - 1) % len(clusters)]
        stores.append({
            "store_id": f"WCM_STR_{i:03d}",
            "store_name": f"WinMart+ Diem Ban {i}",
            "store_cluster": cid,
            "floor_area_m2": random.choice([85, 120, 150, 220]),
            "skus_count": random.randint(1800, 3200),
            "avg_daily_footfall": random.randint(250, 1100)
        })
    df_wcm_stores = pd.DataFrame(stores)
    df_wcm_stores.to_csv(os.path.join(ds_dir, "wincommerce_store_cluster.csv"), index=False, encoding="utf-8")
    
    # 2. wincommerce_seasonal_sales_series.csv (360 rows: 52 weeks x 4 categories x 4 clusters sample)
    cats = ["Thuc pham tuoi song", "Thuc pham che bien", "Hoa my pham & Cham soc nha", "Do uong & Banh keo"]
    base_demands = {
        "Thuc pham tuoi song": 4200,
        "Thuc pham che bien": 3500,
        "Hoa my pham & Cham soc nha": 2100,
        "Do uong & Banh keo": 2800
    }
    
    series_rows = []
    base_date = datetime.date(2023, 10, 1)
    
    for w in range(1, 53):
        w_start = (base_date + datetime.timedelta(weeks=w-1)).strftime("%Y-%m-%d")
        # Seasonality factor: Tet peak at week 15-18, Summer peak at week 34-38
        if 15 <= w <= 18:
            season_idx = 1.35
        elif 34 <= w <= 38:
            season_idx = 1.15
        elif 40 <= w <= 44:
            season_idx = 0.92
        else:
            season_idx = 1.00
            
        for cat in cats:
            for cluster in ["Urban_High_Density", "Suburban_Residential"]:
                b_dem = base_demands[cat]
                cluster_mul = 1.25 if cluster == "Urban_High_Density" else 1.00
                noise = random.gauss(0, 120)
                actual_vol = int((b_dem * season_idx * cluster_mul) + noise)
                price_idx = round(100.0 + (w * 0.12) + random.uniform(-1.5, 1.5), 1)
                promo = 1 if (w % 4 == 0 or season_idx > 1.2) else 0
                
                series_rows.append({
                    "week_seq": w,
                    "start_date": w_start,
                    "category_name": cat,
                    "store_cluster": cluster,
                    "actual_sales_volume": actual_vol,
                    "price_index": price_idx,
                    "promotion_active": promo,
                    "seasonal_index": season_idx
                })
    df_series = pd.DataFrame(series_rows)
    df_series.to_csv(os.path.join(ds_dir, "wincommerce_seasonal_sales_series.csv"), index=False, encoding="utf-8")
    
    # 3. wincommerce_pos_daily_demand.csv (350 rows)
    pos_demands = []
    for day in range(1, 36):
        d_str = (datetime.date(2024, 10, 1) + datetime.timedelta(days=day-1)).strftime("%Y-%m-%d")
        for s in stores[:10]:
            pos_demands.append({
                "date": d_str,
                "store_id": s["store_id"],
                "store_cluster": s["store_cluster"],
                "daily_units_sold": int(random.gauss(650, 80)),
                "daily_revenue_vnd": int(random.gauss(24500000, 3500000)),
                "stockout_sku_count": random.randint(2, 14),
                "is_weekend": 1 if datetime.date.fromisoformat(d_str).weekday() >= 5 else 0
            })
    df_pos_dem = pd.DataFrame(pos_demands)
    df_pos_dem.to_csv(os.path.join(ds_dir, "wincommerce_pos_daily_demand.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ DỰ BÁO CHUỖI THỜI GIAN (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 10: Tư duy xây dựng Predictive & Decision Support Agent
### Doanh nghiệp nghiên cứu: Chuỗi Siêu thị WinCommerce (WinMart / WinMart+)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`wincommerce_seasonal_sales_series.csv`** | 416 dòng | CSV (UTF-8) | Chuỗi thời gian bán hàng 52 tuần theo 4 ngành hàng chính có yếu tố mùa vụ (Tết, Hè). |
| **`wincommerce_store_cluster.csv`** | 40 dòng | CSV (UTF-8) | Phân cụm 40 điểm bán WinMart+ phục vụ phân tầng nhu cầu (Clustering). |
| **`wincommerce_pos_daily_demand.csv`** | 350 dòng | CSV (UTF-8) | Dữ liệu tiêu thụ hàng ngày tại 10 điểm bán phục vụ kiểm định mô hình dự báo ngắn hạn. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `wincommerce_seasonal_sales_series.csv` (416 bản ghi tuần):**
  - Tổng sản lượng tiêu thụ toàn chuỗi 52 tuần: **{df_series['actual_sales_volume'].sum():,} sản phẩm**
  - Sản lượng bình quân mỗi tuần/ngành hàng: **{df_series['actual_sales_volume'].mean():,.0f} sản phẩm**
  - Đỉnh mùa vụ Tết (Tuần 15 - 18): Chỉ số mùa vụ đạt $1.35$ (tăng 35% so với mức cơ sở).
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 10 Datasets generated successfully.")

# ==============================================================================
# SESSION 11: CO.OPMART - FRESH FOOD INVENTORY & EOQ/ROP
# ==============================================================================
def generate_session_11():
    ds_dir = os.path.join(BASE_DIR, "Session 11 - Thực hành xây dựng Predictive Analytics Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. coopmart_fresh_inventory.csv (25 fresh items)
    items = [
        ("SKU_FRESH_01", "Thit heo ba roi Vissan", "Thit tuoi", 3, 115000, 155000, 2500, 45000, 1),
        ("SKU_FRESH_02", "Thit bo uc phi le", "Thit tuoi", 4, 185000, 260000, 3500, 80000, 2),
        ("SKU_FRESH_03", "Ca hoi Nauy tuoi nguyen con", "Hai san", 2, 280000, 390000, 6000, 120000, 2),
        ("SKU_FRESH_04", "Tom su tuoi song", "Hai san", 2, 210000, 295000, 5000, 90000, 1),
        ("SKU_FRESH_05", "Rau cai ngot Co.op Organic", "Rau cu", 2, 18000, 28000, 800, 12000, 1),
        ("SKU_FRESH_06", "Rau muong nuoc VietGAP", "Rau cu", 2, 12000, 18000, 600, 8000, 1),
        ("SKU_FRESH_07", "Ca chua bi Da Lat", "Rau cu", 5, 24000, 36000, 1000, 15000, 2),
        ("SKU_FRESH_08", "Cam sanh Tien Giang loai 1", "Trai cay", 7, 22000, 34000, 800, 14000, 2),
        ("SKU_FRESH_09", "Xoai cat Hoa Loc chin cay", "Trai cay", 4, 48000, 75000, 1800, 30000, 2),
        ("SKU_FRESH_10", "Dua hau khong hat Mat Troi Do", "Trai cay", 8, 16000, 25000, 700, 10000, 2)
    ]
    for k in range(11, 26):
        items.append((f"SKU_FRESH_{k:02d}", f"Thuc pham tuoi song loai {k}", "Nong san tuoi", 4, 30000, 45000, 1200, 18000, 2))
    df_items = pd.DataFrame(items, columns=["Item_SKU", "Item_Name", "Category", "Shelf_Life_Days", "Cost_Price_Kg", "Selling_Price_Kg", "Holding_Cost_Daily_Kg", "Stockout_Penalty_Kg", "Lead_Time_Days"])
    df_items.to_csv(os.path.join(ds_dir, "coopmart_fresh_inventory.csv"), index=False, encoding="utf-8")
    
    # 2. coopmart_fresh_daily_sales.csv (420 rows: 28 days x 15 items)
    sales = []
    base_date = datetime.date(2024, 10, 1)
    stores = ["Co.opmart Cong Quynh", "Co.opmart Nguyen Dinh Chieu", "Co.opmart Ha Noi", "Co.opmart Da Nang"]
    
    for day in range(1, 29):
        c_date = (base_date + datetime.timedelta(days=day-1)).strftime("%Y-%m-%d")
        for it in items[:15]:
            sku, iname, cat, shelf, cost, price, hold_c, penalty, lead = it
            open_stock = random.randint(40, 180)
            rec_stock = random.choice([0, 50, 100]) if day % 2 == 1 else 0
            sold = min(open_stock + rec_stock, int(random.gauss(65, 18)))
            
            # Spoilage rule: fresh items spoil if shelf life exceeded or unsold after 2-3 days
            spoil_rate = 0.08 if cat in ["Thit tuoi", "Hai san"] else (0.12 if cat == "Rau cu" else 0.04)
            rem = open_stock + rec_stock - sold
            spoiled = int(rem * spoil_rate) if rem > 10 else 0
            close_stock = max(0, rem - spoiled)
            stockout_hrs = round(random.uniform(0.5, 4.0), 1) if close_stock == 0 else 0.0
            lost_sales = int(stockout_hrs * random.uniform(4.0, 10.0)) if close_stock == 0 else 0
            
            sales.append({
                "Date": c_date,
                "Store_Name": random.choice(stores),
                "Item_SKU": sku,
                "Item_Name": iname,
                "Category": cat,
                "Opening_Stock_Kg": open_stock,
                "Received_Kg": rec_stock,
                "Sold_Kg": sold,
                "Spoiled_Wasted_Kg": spoiled,
                "Closing_Stock_Kg": close_stock,
                "Stockout_Hours": stockout_hrs,
                "Lost_Sales_Est_Kg": lost_sales
            })
    df_fresh_sales = pd.DataFrame(sales)
    df_fresh_sales.to_csv(os.path.join(ds_dir, "coopmart_fresh_daily_sales.csv"), index=False, encoding="utf-8")
    
    # 3. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ TỐI ƯU TỒN KHO (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 11: Thực hành xây dựng Predictive Analytics Agent
### Doanh nghiệp nghiên cứu: Hệ thống Siêu thị Co.opmart (Saigon Co.op)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`coopmart_fresh_daily_sales.csv`** | 420 dòng | CSV (UTF-8) | Nhật ký luân chuyển hàng tươi sống 28 ngày (tồn đầu, nhập hàng, bán ra, hao hụt hủy hàng và mất cơ hội bán do đứt hàng). |
| **`coopmart_fresh_inventory.csv`** | 25 dòng | CSV (UTF-8) | Danh mục chuẩn 25 SKU nông sản tươi sống, hạn sử dụng ngắn ngày, chi phí bảo quản lạnh và tổn thất thiếu hàng. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `coopmart_fresh_daily_sales.csv` (420 bản ghi):**
  - Tổng sản lượng tiêu thụ thành công (`SUM(Sold_Kg)`): **{df_fresh_sales['Sold_Kg'].sum():,} Kg**
  - Tổng khối lượng thực phẩm hư hỏng hủy bỏ (`SUM(Spoiled_Wasted_Kg)`): **{df_fresh_sales['Spoiled_Wasted_Kg'].sum():,} Kg** (Tỷ lệ hủy trung bình: **{round(df_fresh_sales['Spoiled_Wasted_Kg'].sum() / (df_fresh_sales['Sold_Kg'].sum() + df_fresh_sales['Spoiled_Wasted_Kg'].sum()) * 100, 2)}%**).
  - Tổng thời gian đứt hàng tích lũy: **{df_fresh_sales['Stockout_Hours'].sum():.1f} giờ**, gây thất thoát ước tính: **{df_fresh_sales['Lost_Sales_Est_Kg'].sum():,} Kg**.
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 11 Datasets generated successfully.")

if __name__ == "__main__":
    print("Bắt đầu sinh bộ dữ liệu Phase 2 (Session 07 đến Session 11)...")
    generate_session_07()
    generate_session_08()
    generate_session_09()
    generate_session_10()
    generate_session_11()
    print("Hoàn tất sinh bộ dữ liệu Phase 2!")
