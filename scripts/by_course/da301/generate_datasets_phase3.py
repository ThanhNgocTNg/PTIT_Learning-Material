# -*- coding: utf-8 -*-
"""
generate_datasets_phase3.py
================================================================================
Sinh bộ dữ liệu chuẩn hóa, giàu tính thực tế và đủ phức tạp cho:
- Session 12: PNJ (Executive KPI Snapshot & Variance Analysis)
- Session 13: DOJI & PNJ (Autonomous Business Intelligence Agent)
- Session 14: Viettel Post (Advanced Logistics Analytics Agent MVP)
- Session 15: Masan Group (Capstone Stress Test & Ecosystem Synergy)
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
# SESSION 12: PNJ - EXECUTIVE KPI & REPORTING INTELLIGENCE
# ==============================================================================
def generate_session_12():
    ds_dir = os.path.join(BASE_DIR, "Session 12 - Advanced Reporting & Decision Intelligence", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. pnj_product_margins.csv (20 items)
    prod_lines = [
        ("PL_GOLD_24K", "Vang Mieng & Nhan Tron Tron 24K", "Vang Tai Chinh", 1.8, 8200000),
        ("PL_JEWEL_18K", "Trang Suc Vang 18K Y & Kim Cuong", "Trang Suc Cao Cap", 28.5, 18500000),
        ("PL_JEWEL_14K", "Trang Suc Vang 14K Thoi Trang", "Trang Suc Pho Thong", 34.0, 9200000),
        ("PL_DIAMOND", "Kim Cuong Roi & Da Quy GIA", "Da Quy & Kim Cuong", 22.0, 45000000),
        ("PL_SILVER", "Trang Suc Bac PNJSilver", "Trang Suc Bac", 45.0, 850000),
        ("PL_WATCH", "Dong Ho Thuy Si Chinh Hang", "Dong Ho Cao Cap", 32.0, 12000000)
    ]
    for idx in range(7, 21):
        prod_lines.append((f"PL_SPECIAL_{idx:02d}", f"Dong san pham dac biet PNJ {idx}", "Trang Suc My Nghe", 25.0, 15000000))
    df_margins = pd.DataFrame(prod_lines, columns=["Product_Line_Code", "Product_Line_Name", "Category_Group", "Target_Gross_Margin_Pct", "Avg_Ticket_VND"])
    df_margins.to_csv(os.path.join(ds_dir, "pnj_product_margins.csv"), index=False, encoding="utf-8")
    
    # 2. pnj_store_sales.csv (420 rows)
    stores = [f"PNJ_STR_{i:03d}" for i in range(1, 26)]
    channels = ["Flagship_Store", "Mall_Store", "Street_Store", "Online_Ecom", "B2B_Wholesale"]
    sales_rows = []
    base_date = datetime.date(2024, 10, 1)
    
    for i in range(1, 421):
        tx_id = f"PNJ_TX_{10000 + i}"
        sid = random.choice(stores)
        p_info = random.choice(prod_lines[:6])
        p_code, p_name, p_cat, std_margin, avg_price = p_info
        
        weight_chi = round(random.uniform(0.5, 5.0), 2) if "Vang" in p_name else 0.0
        labor_fee = int(random.choice([250000, 450000, 800000, 1500000])) if "Trang Suc" in p_name else 0
        gem_cost = int(random.uniform(2000000, 25000000)) if "Kim Cuong" in p_name else 0
        
        gross_rev = int(random.gauss(avg_price, avg_price * 0.20))
        discount = int(gross_rev * random.choice([0, 0, 0, 0.05, 0.08, 0.10]))
        net_rev = gross_rev - discount
        
        # COGS calculation based on product margin
        margin_pct = std_margin + random.uniform(-2.5, 2.5)
        cogs = int(net_rev * (1.0 - margin_pct / 100.0))
        gross_profit = net_rev - cogs
        actual_margin_pct = round(gross_profit / net_rev * 100, 2)
        
        c_date = (base_date + datetime.timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
        
        sales_rows.append({
            "transaction_id": tx_id,
            "store_id": sid,
            "channel": random.choice(channels),
            "transaction_date": c_date,
            "product_line": p_code,
            "product_name": p_name,
            "metal_weight_chi": weight_chi,
            "labor_fee_vnd": labor_fee,
            "gem_cost_vnd": gem_cost,
            "gross_revenue_vnd": gross_rev,
            "discount_vnd": discount,
            "net_revenue_vnd": net_rev,
            "cogs_vnd": cogs,
            "gross_profit_vnd": gross_profit,
            "gross_margin_pct": actual_margin_pct
        })
    df_pnj_sales = pd.DataFrame(sales_rows)
    df_pnj_sales.to_csv(os.path.join(ds_dir, "pnj_store_sales.csv"), index=False, encoding="utf-8")
    
    # 3. pnj_executive_kpi_snapshot.csv (120 rows)
    kpis = []
    for reg in ["Mien Bac", "Mien Trung", "Mien Nam", "Mien Tay", "Tay Nguyen"]:
        for ch in ["Retail_Stores", "E_Commerce", "Wholesale"]:
            for pl in ["Vang Tai Chinh", "Trang Suc Vang", "Da Quy & Kim Cuong", "PNJSilver"]:
                b_rev = round(random.uniform(15.0, 65.0), 2)
                # Actual variance: Jewelry high margin, gold bullion low margin
                act_rev = round(b_rev * random.uniform(0.92, 1.08), 2)
                b_margin = 2.0 if pl == "Vang Tai Chinh" else (30.0 if pl == "Trang Suc Vang" else 22.0)
                act_margin = round(b_margin + random.uniform(-1.5, 1.8), 2)
                kpis.append({
                    "region_code": reg,
                    "sales_channel": ch,
                    "product_line": pl,
                    "month_period": "2024-10",
                    "revenue_budget_bil": b_rev,
                    "revenue_actual_bil": act_rev,
                    "revenue_variance_bil": round(act_rev - b_rev, 2),
                    "gross_margin_budget_pct": b_margin,
                    "gross_margin_actual_pct": act_margin
                })
    df_kpi = pd.DataFrame(kpis)
    df_kpi.to_csv(os.path.join(ds_dir, "pnj_executive_kpi_snapshot.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ BÁO CÁO ĐIỀU HÀNH (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 12: Advanced Reporting & Decision Intelligence
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`pnj_store_sales.csv`** | 420 dòng | CSV (UTF-8) | Dữ liệu giao dịch vàng bạc đá quý chi tiết theo đơn (trọng lượng chỉ vàng, tiền công chế tác, giá vốn đá quý, doanh thu thuần và biên lợi nhuận gộp). |
| **`pnj_executive_kpi_snapshot.csv`** | 60 dòng | CSV (UTF-8) | Báo cáo KPI cấp lãnh đạo so sánh kế hoạch vs thực tế theo 5 vùng và 3 kênh bán. |
| **`pnj_product_margins.csv`** | 20 dòng | CSV (UTF-8) | Bảng tỷ suất biên lợi nhuận định mức theo phân khúc sản phẩm PNJ. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `pnj_store_sales.csv` (420 giao dịch):**
  - Tổng Doanh thu thuần (`SUM(net_revenue_vnd)`): **{df_pnj_sales['net_revenue_vnd'].sum():,} VNĐ**
  - Tổng Giá vốn hàng bán (`SUM(cogs_vnd)`): **{df_pnj_sales['cogs_vnd'].sum():,} VNĐ**
  - Tổng Lợi nhuận gộp (`SUM(gross_profit_vnd)`): **{df_pnj_sales['gross_profit_vnd'].sum():,} VNĐ**
  - Biên lợi nhuận gộp bình quân toàn chuỗi: **{round(df_pnj_sales['gross_profit_vnd'].sum() / df_pnj_sales['net_revenue_vnd'].sum() * 100, 2)}%** (Phân hóa mạnh: Vàng 24K ~1.8%, Trang sức kim cương ~25-32%).
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 12 Datasets generated successfully.")

# ==============================================================================
# SESSION 13: DOJI & PNJ - AUTONOMOUS BI & BRANCH SCORECARD
# ==============================================================================
def generate_session_13():
    ds_dir = os.path.join(BASE_DIR, "Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. doji_regional_target.csv (30 branches)
    branches = []
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Tay Nguyen", "Mien Tay"]
    provinces = ["Ha Noi", "Hai Phong", "Da Nang", "Hue", "TP Ho Chi Minh", "Can Tho", "Dak Lak"]
    
    for i in range(1, 31):
        bid = f"DOJI_BR_{i:03d}"
        bname = f"Trung tam Vang bac Trang suc DOJI {i}"
        reg = regions[(i - 1) % len(regions)]
        prov = provinces[(i - 1) % len(provinces)]
        tier = "Flagship_Tower" if i <= 5 else ("Hub_Center" if i <= 15 else "Standard_Branch")
        tgt_vnd = int(random.uniform(25000000000, 95000000000) if tier == "Flagship_Tower" else random.uniform(8000000000, 32000000000))
        rent_vnd = int(random.uniform(80000000, 350000000))
        staff_cnt = random.randint(12, 45)
        
        branches.append({
            "Branch_ID": bid,
            "Branch_Name": bname,
            "Region": reg,
            "Province": prov,
            "Store_Tier": tier,
            "Monthly_Target_VND": tgt_vnd,
            "Monthly_Rent_VND": rent_vnd,
            "Staff_Count": staff_cnt,
            "Security_Insurance_Cost_VND": int(rent_vnd * 0.25)
        })
    df_branches = pd.DataFrame(branches)
    df_branches.to_csv(os.path.join(ds_dir, "doji_regional_target.csv"), index=False, encoding="utf-8")
    
    # 2. doji_store_transactions.csv (450 rows)
    doji_txs = []
    base_date = datetime.date(2024, 10, 1)
    gold_types = [
        ("Vang SJC 9999", "Vang Mieng", 82000000),
        ("Au Vang Phuc Long 9999", "Vang My Nghe", 83500000),
        ("Trang Suc Kim Cuong Diamond House", "Kim Cuong", 48000000),
        ("Nhan Cuoi Wedding Land", "Nhan Cuoi", 16000000),
        ("Trang Suc Da Mau Gemstone", "Trang Suc", 22000000)
    ]
    
    for i in range(1, 451):
        tx_id = f"DOJI_TX_{20000 + i}"
        b_obj = random.choice(branches)
        bid = b_obj["Branch_ID"]
        bname = b_obj["Branch_Name"]
        reg = b_obj["Region"]
        
        g_info = random.choice(gold_types)
        g_name, g_line, base_p = g_info
        
        weight_luong = round(random.choices([0.1, 0.2, 0.5, 1.0, 2.0, 5.0], weights=[0.25, 0.25, 0.25, 0.15, 0.07, 0.03])[0], 2)
        pcs = random.randint(1, 3)
        price_per_luong = int(base_p + random.gauss(0, 500000))
        tot_amount = int(weight_luong * price_per_luong) if "Vang" in g_line else int(base_p * pcs)
        c_date = (base_date + datetime.timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
        
        doji_txs.append({
            "Transaction_ID": tx_id,
            "Branch_ID": bid,
            "Branch_Name": bname,
            "Region": reg,
            "Product_Line": g_line,
            "Gold_Type": g_name,
            "Quantity_Pieces": pcs,
            "Weight_Luong": weight_luong,
            "Price_Per_Luong_VND": price_per_luong,
            "Total_Amount_VND": tot_amount,
            "Payment_Channel": random.choice(["Direct_Bank_Transfer", "POS_Card", "Cash_Vault", "Gold_Deposit"]),
            "Transaction_Date": c_date
        })
    df_doji_tx = pd.DataFrame(doji_txs)
    df_doji_tx.to_csv(os.path.join(ds_dir, "doji_store_transactions.csv"), index=False, encoding="utf-8")
    
    # 3. doji_branch_scorecard.csv (30 rows summary)
    scorecards = []
    for b in branches:
        bid = b["Branch_ID"]
        b_txs = df_doji_tx[df_doji_tx["Branch_ID"] == bid]
        actual_rev = b_txs["Total_Amount_VND"].sum() if len(b_txs) > 0 else int(b["Monthly_Target_VND"] * random.uniform(0.85, 1.05))
        tgt = b["Monthly_Target_VND"]
        achieve = round(actual_rev / tgt * 100, 2)
        opex = b["Monthly_Rent_VND"] + b["Staff_Count"] * 18000000 + b["Security_Insurance_Cost_VND"]
        scorecards.append({
            "Branch_ID": bid,
            "Branch_Name": b["Branch_Name"],
            "Region": b["Region"],
            "Target_Revenue_VND": tgt,
            "Actual_Revenue_VND": actual_rev,
            "Achievement_Pct": achieve,
            "Operating_Expenses_VND": opex,
            "OPEX_to_Revenue_Pct": round(opex / actual_rev * 100, 2) if actual_rev > 0 else 0,
            "Performance_Grade": "A_EXCELLENT" if achieve >= 100 else ("B_GOOD" if achieve >= 90 else "C_NEEDS_IMPROVEMENT")
        })
    df_score = pd.DataFrame(scorecards)
    df_score.to_csv(os.path.join(ds_dir, "doji_branch_scorecard.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ AUTONOMOUS BI (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 13: Thực hành xây dựng Autonomous Business Intelligence Agent
### Doanh nghiệp nghiên cứu: Tập đoàn Vàng bạc Đá quý DOJI (DOJI Gold & Gems Group)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`doji_store_transactions.csv`** | 450 dòng | CSV (UTF-8) | Dữ liệu giao dịch vàng miếng tích trữ và trang sức DOJI (trọng lượng lượng vàng, giá vàng niêm yết theo phiên, kênh thanh toán). |
| **`doji_regional_target.csv`** | 30 dòng | CSV (UTF-8) | Danh mục 30 trung tâm kinh doanh DOJI, chỉ tiêu doanh thu, chi phí thuê mặt bằng và chi phí bảo an. |
| **`doji_branch_scorecard.csv`** | 30 dòng | CSV (UTF-8) | Thẻ điểm đánh giá hiệu quả chi nhánh phục vụ Agent phân hạng tự hành (Autonomous Multi-Agent Evaluation). |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `doji_store_transactions.csv` (450 giao dịch):**
  - Tổng giá trị giao dịch phát sinh: **{df_doji_tx['Total_Amount_VND'].sum():,} VNĐ**
  - Tổng khối lượng vàng giao dịch: **{df_doji_tx['Weight_Luong'].sum():.2f} lượng vàng SJC/DOJI**
- **Tệp `doji_regional_target.csv` (30 chi nhánh):**
  - Tổng chỉ tiêu kế hoạch tháng toàn hệ thống: **{df_branches['Monthly_Target_VND'].sum():,} VNĐ**
  - Tổng chi phí mặt bằng cố định hàng tháng: **{df_branches['Monthly_Rent_VND'].sum():,} VNĐ**
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 13 Datasets generated successfully.")

# ==============================================================================
# SESSION 14: VIETTEL POST - ENTERPRISE ANALYTICS MVP
# ==============================================================================
def generate_session_14():
    ds_dir = os.path.join(BASE_DIR, "Session 14 - Thực hành phát triển Advanced Data Analytics Agent MVP", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. viettelpost_route_costs.csv (45 main routes)
    routes = [
        ("RT_HN_HCM", "Ha Noi - TP Ho Chi Minh", "Truc Bac Nam", 1720, 36.0, 1850000, 3200000),
        ("RT_HN_DN", "Ha Noi - Da Nang", "Truc Bac Trung", 760, 18.0, 950000, 1950000),
        ("RT_HCM_DN", "TP Ho Chi Minh - Da Nang", "Truc Nam Trung", 960, 22.0, 1150000, 2200000),
        ("RT_HN_HP", "Ha Noi - Hai Phong", "Lien Tinh Phia Bac", 120, 3.5, 280000, 650000),
        ("RT_HCM_CT", "TP Ho Chi Minh - Can Tho", "Tuyen Mien Tay", 165, 4.0, 320000, 750000),
        ("RT_HCM_BD", "TP Ho Chi Minh - Binh Duong", "Noi Vung Dong Nam Bo", 45, 1.5, 80000, 350000),
        ("RT_HN_TN", "Ha Noi - Thai Nguyen", "Lien Tinh Trung Du", 85, 2.0, 120000, 480000),
        ("RT_DN_HUE", "Da Nang - Thua Thien Hue", "Duyen Hai Mien Trung", 100, 2.5, 150000, 520000),
        ("RT_HCM_DL", "TP Ho Chi Minh - Dak Lak", "Tuyen Tay Nguyen", 350, 9.0, 450000, 1200000)
    ]
    for r_i in range(10, 46):
        routes.append((f"RT_SECONDARY_{r_i:02d}", f"Tuyen van chuyen phu {r_i}", "Tuyen Nhanh", random.randint(100, 800), round(random.uniform(3.0, 20.0), 1), random.randint(150000, 900000), random.randint(500000, 2200000)))
    df_routes = pd.DataFrame(routes, columns=["Route_ID", "Route_Name", "Route_Type", "Distance_Km", "Standard_SLA_Hours", "Toll_Fee_VND", "Base_Transport_Cost_VND"])
    df_routes.to_csv(os.path.join(ds_dir, "viettelpost_route_costs.csv"), index=False, encoding="utf-8")
    
    # 2. viettelpost_network_volume.csv (460 rows: trips & transport batches)
    transports = []
    base_date = datetime.date(2024, 10, 1)
    
    for i in range(1, 461):
        trip_id = f"VTP_TRIP_{10000 + i}"
        r_info = random.choice(routes[:9])
        rid, rname, rtype, dist, sla_h, toll, base_cost = r_info
        
        weight_ton = round(random.uniform(3.5, 18.5), 2)
        parcels = int(weight_ton * random.randint(450, 650))
        fuel_cost = int(dist * 7500 * (weight_ton / 10.0))
        allowance = int(random.uniform(500000, 1800000))
        tot_cost = base_cost + toll + fuel_cost + allowance
        
        actual_h = round(sla_h * random.uniform(0.88, 1.25), 1)
        on_time = 1 if actual_h <= sla_h else 0
        c_date = (base_date + datetime.timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
        
        transports.append({
            "trip_id": trip_id,
            "route_id": rid,
            "route_name": rname,
            "trip_date": c_date,
            "parcel_count": parcels,
            "total_weight_ton": weight_ton,
            "transport_mode": "Linehaul_Heavy_Truck" if dist > 300 else "Intercity_Medium_Truck",
            "fuel_cost_vnd": fuel_cost,
            "toll_fee_vnd": toll,
            "driver_allowance_vnd": allowance,
            "total_trip_cost_vnd": tot_cost,
            "standard_sla_hours": sla_h,
            "actual_transit_hours": actual_h,
            "is_on_time_sla": on_time
        })
    df_vtp_net = pd.DataFrame(transports)
    df_vtp_net.to_csv(os.path.join(ds_dir, "viettelpost_network_volume.csv"), index=False, encoding="utf-8")
    
    # 3. vtp_enterprise_analytics_mvp_data.csv (380 rows)
    vtp_mvp = []
    for i in range(1, 381):
        vtp_mvp.append({
            "tracking_no": f"VTP{202410}{20000 + i}",
            "customer_segment": random.choice(["Ecom_Top_Merchant", "Corporate_B2B", "SME_Retail", "Cross_Border"]),
            "service_type": random.choice(["VTP_Fast", "VTP_Express_SLA", "VTP_Economy_Freight", "VTP_Document"]),
            "route_origin": random.choice(["Ha Noi", "TP Ho Chi Minh", "Da Nang", "Hai Phong"]),
            "route_dest": random.choice(["Can Tho", "Dak Lak", "Nghe An", "Binh Duong", "Quang Ninh"]),
            "package_weight_kg": round(random.uniform(0.5, 25.0), 2),
            "freight_revenue_vnd": int(random.gauss(85000, 35000)),
            "delivery_sla_status": random.choices(["ON_TIME", "DELAYED_WEATHER", "DELAYED_HUB_CONGESTION"], weights=[0.88, 0.07, 0.05])[0],
            "customer_satisfaction_csat": random.choices([5, 4, 3, 2, 1], weights=[0.65, 0.22, 0.07, 0.04, 0.02])[0]
        })
    df_mvp = pd.DataFrame(vtp_mvp)
    df_mvp.to_csv(os.path.join(ds_dir, "vtp_enterprise_analytics_mvp_data.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ MVP LOGISTICS (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 14: Thực hành phát triển Advanced Data Analytics Agent MVP
### Doanh nghiệp nghiên cứu: Tổng Công ty Cổ phần Bưu chính Viettel (Viettel Post)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`viettelpost_network_volume.csv`** | 460 dòng | CSV (UTF-8) | Dữ liệu các chuyến xe luân chuyển đường trục (Linehaul) và liên tỉnh (sản lượng bưu kiện, trọng tải, chi phí nhiên liệu, phí cầu đường BOT và tỷ lệ đạt chuẩn SLA). |
| **`viettelpost_route_costs.csv`** | 45 dòng | CSV (UTF-8) | Danh mục định mức cước và chi phí tiêu chuẩn trên 45 tuyến huyết mạch của Viettel Post. |
| **`vtp_enterprise_analytics_mvp_data.csv`** | 380 dòng | CSV (UTF-8) | Bảng theo dõi vận đơn khách hàng doanh nghiệp phục vụ đóng gói ứng dụng MVP phân tích hiệu suất giao hàng. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `viettelpost_network_volume.csv` (460 chuyến xe):**
  - Tổng sản lượng bưu kiện luân chuyển: **{df_vtp_net['parcel_count'].sum():,} kiện hàng**
  - Tổng trọng tải vận chuyển: **{df_vtp_net['total_weight_ton'].sum():,.2f} tấn**
  - Tổng chi phí vận hành mạng lưới: **{df_vtp_net['total_trip_cost_vnd'].sum():,} VNĐ**
  - Tỷ lệ giao hàng đường trục đúng chuẩn cam kết SLA: **{round(df_vtp_net['is_on_time_sla'].mean() * 100, 2)}%**
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 14 Datasets generated successfully.")

# ==============================================================================
# SESSION 15: MASAN GROUP - CAPSTONE STRESS TESTING & ECOSYSTEM SYNERGY
# ==============================================================================
def generate_session_15():
    ds_dir = os.path.join(BASE_DIR, "Session 15 - Thực hành tổng hợp", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. masan_capstone_inventory_finance.csv (20 BUs)
    bus = [
        ("BU_CHINSU", "Masan Consumer - Gia vi Chinsu Nam Ngu", 850.0, 12.5, 1250.0, 48.5),
        ("BU_OMACHI", "Masan Consumer - Mi Omachi & Kokomi", 620.0, 14.8, 890.0, 42.0),
        ("BU_VINACAFE", "Vinacafe Bien Hoa & Wake-up 247", 380.0, 9.2, 450.0, 38.5),
        ("BU_MEATDELI", "Masan MEATLife - Thit mat MEATDeli", 450.0, 28.0, 310.0, 26.0),
        ("BU_WINMART", "WinCommerce - Chuoi Sieu thi WinMart", 1850.0, 8.5, 950.0, 22.5),
        ("BU_WINMART_PLUS", "WinCommerce - Chuoi WinMart+ Cua hang", 2400.0, 10.2, 1420.0, 24.0),
        ("BU_PHUCLONG", "Phuc Long Heritage - Tra & Ca phe", 280.0, 16.5, 340.0, 62.0),
        ("BU_MHT", "Masan High-Tech Materials", 3200.0, 4.2, 650.0, 18.0)
    ]
    for b_i in range(9, 21):
        bus.append((f"BU_VENTURE_{b_i:02d}", f"Don vi kinh doanh lien ket {b_i}", random.uniform(300.0, 1200.0), round(random.uniform(6.0, 18.0), 1), random.uniform(200.0, 800.0), round(random.uniform(25.0, 50.0), 1)))
    df_inv_fin = pd.DataFrame(bus, columns=["business_unit", "unit_name", "working_capital_bil", "inventory_turnover", "cash_flow_from_ops_bil", "gross_margin_target_pct"])
    df_inv_fin.to_csv(os.path.join(ds_dir, "masan_capstone_inventory_finance.csv"), index=False, encoding="utf-8")
    
    # 2. masan_capstone_stress_test_sales.csv (480 rows across 3 stress test scenarios)
    scenarios = ["Base_Case_Normal", "Moderate_Inflation_Shock", "Severe_Supply_Disruption"]
    stress_sales = []
    base_date = datetime.date(2024, 10, 1)
    
    for i in range(1, 481):
        st_id = f"STRESS_{10000 + i}"
        scen = scenarios[(i - 1) % len(scenarios)]
        bu_info = random.choice(bus[:7])
        b_code, b_name, wc, inv_turn, cfo, margin = bu_info
        
        # Base revenue: 100M - 800M per record
        base_rev = int(random.uniform(120000000, 850000000))
        
        # Apply shock impacts
        if scen == "Moderate_Inflation_Shock":
            shock_rev = int(base_rev * random.uniform(0.85, 0.92))
            cogs_multiplier = 1.08 # Inflation increases COGS
        elif scen == "Severe_Supply_Disruption":
            shock_rev = int(base_rev * random.uniform(0.68, 0.80))
            cogs_multiplier = 1.18 # Heavy logistics & supply costs
        else:
            shock_rev = base_rev
            cogs_multiplier = 1.00
            
        std_cogs = int(shock_rev * (1.0 - margin / 100.0))
        stressed_cogs = min(shock_rev, int(std_cogs * cogs_multiplier))
        stressed_gp = shock_rev - stressed_cogs
        stressed_margin_pct = round(stressed_gp / shock_rev * 100, 2)
        
        c_date = (base_date + datetime.timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
        
        stress_sales.append({
            "stress_test_id": st_id,
            "scenario": scen,
            "business_unit": b_code,
            "unit_name": b_name,
            "transaction_timestamp": f"{c_date} 12:00:00",
            "base_revenue_vnd": base_rev,
            "stressed_revenue_vnd": shock_rev,
            "stressed_cogs_vnd": stressed_cogs,
            "stressed_gross_profit_vnd": stressed_gp,
            "stressed_margin_pct": stressed_margin_pct,
            "liquidity_risk_level": "HIGH" if stressed_margin_pct < 12.0 else ("MEDIUM" if stressed_margin_pct < 22.0 else "SAFE")
        })
    df_stress = pd.DataFrame(stress_sales)
    df_stress.to_csv(os.path.join(ds_dir, "masan_capstone_stress_test_sales.csv"), index=False, encoding="utf-8")
    
    # 3. masan_consumer_ecosystem.csv (350 rows)
    eco_records = []
    for i in range(1, 351):
        eco_records.append({
            "order_id": f"MASAN_ECO_{30000 + i}",
            "store_type": random.choice(["WinMart_Supermarket", "WinMart_Plus", "PhucLong_Kiosk_In_WinMart"]),
            "consumer_brand": random.choice(["Chinsu_Condiments", "Omachi_Noodles", "MEATDeli_Pork", "Vinacafe_Coffee", "PhucLong_Tea"]),
            "cross_sell_bundle_id": f"BUNDLE_{random.randint(101, 120)}",
            "cart_basket_size_items": random.randint(2, 12),
            "bundle_discount_vnd": random.choice([0, 15000, 25000, 45000]),
            "total_checkout_vnd": int(random.gauss(385000, 95000)),
            "win_member_points_earned": random.randint(15, 85)
        })
    df_eco = pd.DataFrame(eco_records)
    df_eco.to_csv(os.path.join(ds_dir, "masan_consumer_ecosystem.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ DỰ ÁN CAPSTONE (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 15: Thực hành tổng hợp
### Doanh nghiệp nghiên cứu: Tập đoàn Masan (Masan Group - Hợp lực Masan Consumer & WinCommerce)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`masan_capstone_stress_test_sales.csv`** | 480 dòng | CSV (UTF-8) | Dữ liệu kiểm thử sức chống chịu tài chính (Stress Testing) qua 3 kịch bản thị trường (Cơ sở, Lạm phát vừa, Đứt gãy chuỗi cung ứng nghiêm trọng). |
| **`masan_capstone_inventory_finance.csv`** | 20 dòng | CSV (UTF-8) | Báo cáo tài chính quản trị và vòng quay tồn kho của các đơn vị kinh doanh thuộc Tập đoàn Masan. |
| **`masan_consumer_ecosystem.csv`** | 350 dòng | CSV (UTF-8) | Dữ liệu bán chéo (Cross-selling) và hiệp lực hệ sinh thái giữa chuỗi bán lẻ WinCommerce và hàng tiêu dùng Masan. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `masan_capstone_stress_test_sales.csv` (480 lượt stress test):**
  - Tổng Doanh thu cơ sở (Base Revenue): **{df_stress['base_revenue_vnd'].sum():,} VNĐ**
  - Tổng Doanh thu sau cú sốc (Stressed Revenue): **{df_stress['stressed_revenue_vnd'].sum():,} VNĐ**
  - Mức sụt giảm doanh thu toàn tập đoàn: **{(df_stress['base_revenue_vnd'].sum() - df_stress['stressed_revenue_vnd'].sum()):,} VNĐ** (Mức suy giảm bình quân qua các kịch bản: **{round((df_stress['base_revenue_vnd'].sum() - df_stress['stressed_revenue_vnd'].sum()) / df_stress['base_revenue_vnd'].sum() * 100, 2)}%**).
  - Tỷ lệ giao dịch rơi vào rủi ro thanh khoản cao (`HIGH` Liquidity Risk): **{round((df_stress['liquidity_risk_level']=='HIGH').mean()*100, 1)}%**.
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 15 Datasets generated successfully.")

if __name__ == "__main__":
    print("Bắt đầu sinh bộ dữ liệu Phase 3 (Session 12 đến Session 15)...")
    generate_session_12()
    generate_session_13()
    generate_session_14()
    generate_session_15()
    print("Hoàn tất sinh bộ dữ liệu Phase 3!")
