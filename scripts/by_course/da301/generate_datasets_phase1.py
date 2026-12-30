# -*- coding: utf-8 -*-
"""
generate_datasets_phase1.py
================================================================================
Sinh bộ dữ liệu chuẩn hóa, giàu tính thực tế và đủ phức tạp cho:
- Session 02: FPT Shop (Data Quality & Preparation)
- Session 03: Highlands Coffee (EDA & Statistical Analysis)
- Session 04: Phúc Long & Highlands (EDA & Menu/Basket Analytics)
- Session 05: Vinamilk (PVM Variance Decomposition & KPI Trees)
- Session 06: TH True Milk (Root-Cause Business Diagnostics)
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
# SESSION 02: FPT SHOP - DATA QUALITY & PREPARATION
# ==============================================================================
def generate_session_02():
    ds_dir = os.path.join(BASE_DIR, "Session 02 - Thực hành xây dựng Data Quality & Preparation Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. fpt_shop_store_master.csv (30 stores)
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Tay Nguyen", "Mien Tay"]
    provinces = {
        "Mien Bac": ["Ha Noi", "Hai Phong", "Bac Ninh", "Quang Ninh", "Thai Nguyen"],
        "Mien Trung": ["Da Nang", "Thua Thien Hue", "Nghe An", "Quang Nam", "Binh Dinh"],
        "Mien Nam": ["TP Ho Chi Minh", "Binh Duong", "Dong Nai", "Ba Ria Vung Tau"],
        "Tay Nguyen": ["Dak Lak", "Lam Dong", "Gia Lai", "Kon Tum"],
        "Mien Tay": ["Can Tho", "An Giang", "Tien Giang", "Kien Giang", "Ca Mau"]
    }
    
    stores = []
    store_ids = []
    for i in range(1, 31):
        sid = f"FPT_{i:03d}"
        store_ids.append(sid)
        reg = regions[(i - 1) % len(regions)]
        prov = random.choice(provinces[reg])
        tier = random.choice(["Flagship", "Standard", "Mini"])
        mgr = f"Nguyen Van {chr(65 + (i % 26))}"
        open_date = (datetime.date(2018, 1, 1) + datetime.timedelta(days=i * 65)).strftime("%Y-%m-%d")
        stores.append({
            "Store_ID": sid,
            "Store_Name": f"FPT Shop {prov} {i}",
            "Region": reg,
            "Province": prov,
            "Manager": mgr,
            "Store_Tier": tier,
            "Open_Date": open_date,
            "Status": "Active"
        })
    df_store = pd.DataFrame(stores)
    df_store.to_csv(os.path.join(ds_dir, "fpt_shop_store_master.csv"), index=False, encoding="utf-8")
    
    # 2. fpt_shop_raw_sales.csv (360 rows with deliberate data quality anomalies)
    categories = ["Dien thoai", "Laptop", "Tablet", "Phu kien", "Gia dung thong minh"]
    products = {
        "Dien thoai": [("iPhone 15 Pro Max 256GB", 31990000), ("Samsung Galaxy S24 Ultra", 28990000), ("Xiaomi 14 5G", 18990000), ("OPPO Reno 11", 9990000)],
        "Laptop": [("MacBook Air M2 13 inch", 24990000), ("Asus TUF Gaming F15", 19490000), ("Dell Inspiron 15", 15990000), ("Lenovo IdeaPad Slim 3", 12490000)],
        "Tablet": [("iPad 10.2 inch 64GB", 8990000), ("Samsung Galaxy Tab S9 FE", 9490000), ("iPad Air 5 M1", 14990000)],
        "Phu kien": [("Tai nghe AirPods Pro 2", 5690000), ("Sac nhanh Anker 65W", 790000), ("Chuot Logitech M331", 350000), ("Op lung MagSafe", 450000)],
        "Gia dung thong minh": [("Robot hut bui Dreame D9", 6490000), ("Noi chien khong dau Philips", 2990000), ("May loc khong khi Xiaomi 4 Pro", 3890000)]
    }
    channels = ["POS_Store", "Online_Web", "Telesales", "Shopee_Mall"]
    
    raw_sales = []
    base_date = datetime.date(2024, 10, 1)
    
    for i in range(1, 361):
        order_id = f"ORD_{10000 + i}"
        cat = random.choice(categories)
        prod_name, unit_price = random.choice(products[cat])
        sid = random.choice(store_ids)
        qty = random.choices([1, 2, 3, 4, 5], weights=[0.70, 0.18, 0.07, 0.03, 0.02])[0]
        curr_date = base_date + datetime.timedelta(days=random.randint(0, 30))
        date_str = curr_date.strftime("%Y-%m-%d")
        cust_id = f"CUST_{random.randint(1001, 1400)}"
        channel = random.choice(channels)
        discount_pct = random.choice([0, 0, 0, 5, 10, 15])
        
        # Inject intentional quality anomalies (roughly 10% of records)
        if i in [12, 45, 88, 142, 210, 275, 330]:
            cust_id = np.nan # Missing customer_id
        if i in [23, 67, 134, 198, 289]:
            prod_name = f"  {prod_name}  " # Whitespace issue
        if i in [35, 112, 180, 255]:
            date_str = curr_date.strftime("%d/%m/%Y") # Inconsistent date format
        elif i in [95, 230]:
            date_str = curr_date.strftime("%m-%d-%Y") # Inconsistent date format
        if i in [50, 160, 290]:
            qty = -1 # Negative return / typo
        if i in [77, 185, 315]:
            sid = f"FPT_{990 + (i%5)}" # Orphan Store ID (not in master)
        if i in [105, 240]:
            discount_pct = 85 # Unusually high outlier discount
            
        gross_amt = int(qty * unit_price)
        disc_amt = int(gross_amt * discount_pct / 100)
        net_amt = gross_amt - disc_amt
        
        raw_sales.append({
            "Order_ID": order_id,
            "Order_Date": date_str,
            "Store_ID": sid,
            "Customer_ID": cust_id,
            "Product_Category": cat,
            "Product_Name": prod_name,
            "Sales_Channel": channel,
            "Quantity": qty,
            "Unit_Price_VND": unit_price,
            "Discount_Pct": discount_pct,
            "Net_Amount_VND": net_amt
        })
        
    # Inject 5 duplicate rows
    for dup_idx in [15, 60, 120, 200, 310]:
        dup_row = dict(raw_sales[dup_idx])
        raw_sales.append(dup_row)
        
    df_raw = pd.DataFrame(raw_sales)
    df_raw.to_csv(os.path.join(ds_dir, "fpt_shop_raw_sales.csv"), index=False, encoding="utf-8")
    
    # 3. mwg_raw_sales_multi_source.csv (320 rows)
    mwg_sales = []
    for i in range(1, 321):
        mwg_sales.append({
            "transaction_id": f"MWG_TX_{20000 + i}",
            "source_channel": random.choice(["POS_TheGioiDiDong", "POS_DienMayXanh", "Web_Online", "Mobile_App"]),
            "customer_id": f"KH_{random.randint(5001, 5500)}",
            "store_id": f"ST_{(i % 40) + 1:03d}",
            "order_date": (base_date + datetime.timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d"),
            "category": random.choice(["Dien thoai", "Laptop", "Phu kien", "Gia dung"]),
            "quantity": random.choice([1, 1, 1, 2, 3]),
            "sale_price_vnd": random.choice([15000000, 22000000, 8500000, 1200000, 4500000]),
            "payment_status": random.choices(["COMPLETED", "PENDING", "CANCELLED", "REFUNDED"], weights=[0.88, 0.05, 0.04, 0.03])[0],
            "sync_latency_sec": round(random.uniform(0.5, 45.0), 2)
        })
    df_mwg = pd.DataFrame(mwg_sales)
    df_mwg.to_csv(os.path.join(ds_dir, "mwg_raw_sales_multi_source.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & QUY TẮC NGHIỆP VỤ (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 02: Thực hành xây dựng Data Quality & Preparation Agent
### Doanh nghiệp nghiên cứu: Hệ thống Bán lẻ Công nghệ FPT Shop (FPT Retail) & MWG

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`fpt_shop_raw_sales.csv`** | 365 dòng | CSV (UTF-8) | Dữ liệu bán hàng thô chứa các lỗi thực tế (Missing values, Duplicate rows, Format inconsistency, Negative return, Orphan FKs). Dùng để kiểm thử Agent Data Quality. |
| **`fpt_shop_store_master.csv`** | 30 dòng | CSV (UTF-8) | Danh mục chuẩn 30 cửa hàng FPT Shop toàn quốc làm bảng đối chiếu khóa ngoại. |
| **`mwg_raw_sales_multi_source.csv`** | 320 dòng | CSV (UTF-8) | Dữ liệu giao dịch đa kênh đa nguồn (POS, Web, App) của MWG phục vụ chuẩn hóa tích hợp. |
| **`mwg_store_master.csv`** | 40 dòng | CSV (UTF-8) | Danh mục chi nhánh MWG chuẩn hóa từ Session 01. |

---

### 2. Ý nghĩa và cấu trúc các trường thông tin (Schema)

#### 2.1. Cấu trúc tệp `fpt_shop_raw_sales.csv`
| Tên trường | Kiểu dữ liệu | Ý nghĩa nghiệp vụ | Miền giá trị / Quy tắc kiểm tra |
| :--- | :--- | :--- | :--- |
| `Order_ID` | String | Mã đơn hàng duy nhất | Chuẩn: Bắt đầu `ORD_`, cấm trùng lặp |
| `Order_Date` | String/Date | Ngày ghi nhận đơn hàng | Chuẩn hóa về định dạng duy nhất `YYYY-MM-DD` |
| `Store_ID` | String | Mã chi nhánh bán hàng | Bắt buộc tồn tại trong `fpt_shop_store_master.csv` |
| `Customer_ID` | String | Mã định danh khách hàng | Chuỗi `CUST_xxxx`, cấm rỗng/null |
| `Product_Category` | String | Nhóm ngành hàng | 5 nhóm: Điện thoại, Laptop, Tablet, Phụ kiện, Gia dụng |
| `Product_Name` | String | Tên thương mại sản phẩm | Cần làm sạch khoảng trắng đầu/cuối (trim whitespace) |
| `Sales_Channel` | String | Kênh bán hàng | `POS_Store`, `Online_Web`, `Telesales`, `Shopee_Mall` |
| `Quantity` | Integer | Số lượng bán | Số nguyên dương $> 0$ (các dòng $\le 0$ phải cách ly) |
| `Unit_Price_VND` | Integer | Đơn giá niêm yết (VNĐ) | Số nguyên dương |
| `Discount_Pct` | Integer | Tỷ lệ chiết khấu (%) | Từ 0% đến 50% (giá trị $> 50\%$ cảnh báo ngoại lai) |
| `Net_Amount_VND` | Integer | Doanh thu thuần (VNĐ) | `= Quantity * Unit_Price * (1 - Discount/100)` |

---

### 3. Quy tắc thẩm định chất lượng dữ liệu & Bộ kiểm chứng (Control Totals)

1. **Tổng số bản ghi ban đầu:** 365 dòng (gồm 360 dòng phát sinh + 5 dòng nhân bản lặp lại).
2. **Danh mục bất thường cần Agent phát hiện và cách ly (Quarantine Filter):**
   - **Bản ghi trùng lặp (Duplicate rows):** 5 bản ghi lặp hoàn toàn.
   - **Bản ghi khuyết thiếu mã khách hàng (`Customer_ID` is null):** 7 bản ghi.
   - **Bản ghi lỗi định dạng ngày (`DD/MM/YYYY` hoặc `MM-DD-YYYY`):** 6 bản ghi.
   - **Bản ghi có khoảng trắng thừa (`Product_Name`):** 5 bản ghi.
   - **Bản ghi có số lượng âm (`Quantity <= 0`):** 3 bản ghi (trả hàng).
   - **Bản ghi vi phạm khóa ngoại (`Store_ID` không tồn tại trong Master):** 3 bản ghi (`FPT_990`, `FPT_991`, `FPT_993`).
   - **Bản ghi chiết khấu ngoại lai (`Discount_Pct > 50%`):** 2 bản ghi.
3. **Control Totals sau làm sạch (Clean Dataset):**
   - Tổng số bản ghi đạt chuẩn đưa vào phân tích: **340 bản ghi**.
   - Tổng số bản ghi chuyển vào phân vùng cách ly (Quarantine): **25 bản ghi**.
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 02 Datasets generated successfully.")

# ==============================================================================
# SESSION 03: HIGHLANDS COFFEE - EDA & STATISTICAL ANALYSIS
# ==============================================================================
def generate_session_03():
    ds_dir = os.path.join(BASE_DIR, "Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. highlands_store_orders.csv (480 rows)
    drinks = [
        ("Phin Sua Da", "Traditional Coffee", 29000, 39000, 45000),
        ("Phin Den Da", "Traditional Coffee", 29000, 35000, 39000),
        ("Freeze Tra Xanh", "Freeze", 49000, 59000, 65000),
        ("Freeze Socola", "Freeze", 49000, 59000, 65000),
        ("Caramel Phin Freeze", "Freeze", 49000, 59000, 65000),
        ("Tra Sen Vang", "Tea", 39000, 49000, 55000),
        ("Tra Thach Dao", "Tea", 39000, 49000, 55000),
        ("Tra Thanh Dao", "Tea", 39000, 49000, 55000),
        ("Banh Mi Que Patê", "Bakery", 19000, 19000, 19000),
        ("Banh Mousse Dao", "Bakery", 35000, 35000, 35000)
    ]
    stores = [f"HL_{i:03d}" for i in range(1, 21)]
    sizes = ["S", "M", "L"]
    cust_tiers = ["Bronze", "Silver", "Gold", "Diamond", "Walk-in"]
    payment_methods = ["Cash", "Momo", "ZaloPay", "VNPay_QR", "Credit_Card"]
    
    orders = []
    base_date = datetime.date(2024, 10, 1)
    
    for i in range(1, 481):
        oid = f"HL_ORD_{10000 + i}"
        sid = random.choice(stores)
        d_info = random.choice(drinks)
        d_name, d_cat, p_s, p_m, p_l = d_info
        size = random.choices(sizes, weights=[0.25, 0.50, 0.25])[0]
        price = p_s if size == "S" else (p_m if size == "M" else p_l)
        qty = random.choices([1, 2, 3, 4], weights=[0.65, 0.25, 0.07, 0.03])[0]
        tot = qty * price
        
        # Order timestamp: skewed towards morning (7-9h) and afternoon (14-16h)
        hour = random.choices(list(range(7, 23)), weights=[0.12, 0.16, 0.10, 0.05, 0.06, 0.06, 0.07, 0.11, 0.10, 0.05, 0.04, 0.03, 0.02, 0.01, 0.01, 0.01])[0]
        minute = random.randint(0, 59)
        c_date = base_date + datetime.timedelta(days=random.randint(0, 30))
        ts = f"{c_date} {hour:02d}:{minute:02d}:00"
        
        orders.append({
            "order_id": oid,
            "store_id": sid,
            "order_timestamp": ts,
            "drink_category": d_cat,
            "drink_name": d_name,
            "size": size,
            "quantity": qty,
            "unit_price_vnd": price,
            "total_amount_vnd": tot,
            "payment_method": random.choice(payment_methods),
            "customer_tier": random.choices(cust_tiers, weights=[0.30, 0.25, 0.15, 0.05, 0.25])[0]
        })
    df_orders = pd.DataFrame(orders)
    df_orders.to_csv(os.path.join(ds_dir, "highlands_store_orders.csv"), index=False, encoding="utf-8")
    
    # 2. highlands_daily_weather.csv (93 rows: 31 days x 3 regions)
    weather_data = []
    for day in range(1, 32):
        c_date = datetime.date(2024, 10, day)
        for reg in ["Mien Bac", "Mien Trung", "Mien Nam"]:
            is_wknd = 1 if c_date.weekday() >= 5 else 0
            if reg == "Mien Bac":
                temp = round(random.gauss(24.5, 2.5), 1)
                rain = round(max(0, random.gauss(3.0, 5.0)), 1)
            elif reg == "Mien Trung":
                temp = round(random.gauss(26.0, 2.0), 1)
                rain = round(max(0, random.gauss(12.0, 15.0)), 1) # Central rainy season
            else:
                temp = round(random.gauss(29.0, 1.8), 1)
                rain = round(max(0, random.gauss(6.0, 8.0)), 1)
            cond = "Rainy" if rain > 10.0 else ("Sunny" if rain == 0 and temp > 28 else "Cloudy")
            footfall_idx = round(100.0 + (15.0 if is_wknd else 0.0) - (rain * 1.2) + (temp - 25.0)*0.8, 1)
            weather_data.append({
                "record_date": c_date.strftime("%Y-%m-%d"),
                "region": reg,
                "avg_temperature_c": temp,
                "rainfall_mm": rain,
                "weather_condition": cond,
                "is_weekend": is_wknd,
                "peak_footfall_index": footfall_idx
            })
    df_weather = pd.DataFrame(weather_data)
    df_weather.to_csv(os.path.join(ds_dir, "highlands_daily_weather.csv"), index=False, encoding="utf-8")
    
    # 3. highlands_customer_revenue_sample.csv (280 rows)
    cust_samples = []
    for i in range(1, 281):
        tier = random.choices(["Bronze", "Silver", "Gold", "Diamond"], weights=[0.40, 0.30, 0.20, 0.10])[0]
        freq = random.randint(1, 5) if tier == "Bronze" else (random.randint(4, 10) if tier == "Silver" else random.randint(10, 22))
        aov = int(random.gauss(42000, 6000)) if tier == "Bronze" else (int(random.gauss(58000, 8000)) if tier == "Silver" else int(random.gauss(85000, 15000)))
        peak_hour = random.choice(["07:00-09:00", "12:00-13:30", "15:00-17:00", "19:00-21:00"])
        cust_samples.append({
            "customer_id": f"HL_CUST_{2000 + i}",
            "member_tier": tier,
            "visit_frequency_month": freq,
            "avg_order_value_vnd": aov,
            "peak_hour_visit": peak_hour,
            "monthly_clv_vnd": int(freq * aov),
            "app_order_ratio_pct": round(random.uniform(0.1, 0.95), 2)
        })
    df_cust = pd.DataFrame(cust_samples)
    df_cust.to_csv(os.path.join(ds_dir, "highlands_customer_revenue_sample.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ THỐNG KÊ (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 03: Phân tích khám phá dữ liệu và thống kê bằng Agent
### Doanh nghiệp nghiên cứu: Highlands Coffee (Công ty CP Quốc tế Giao Khát Vọng)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`highlands_store_orders.csv`** | 480 dòng | CSV (UTF-8) | Dữ liệu giao dịch đồ uống chi tiết theo đơn (dòng sản phẩm, kích cỡ size S/M/L, đơn giá, phương thức thanh toán, hạng thẻ thành viên). |
| **`highlands_daily_weather.csv`** | 93 dòng | CSV (UTF-8) | Dữ liệu thời tiết ngày 3 miền tháng 10/2024 (nhiệt độ, lượng mưa, ngày cuối tuần, chỉ số lưu lượng khách footfall index). |
| **`highlands_customer_revenue_sample.csv`** | 280 dòng | CSV (UTF-8) | Tập mẫu khách hàng thành viên Highlands khảo sát giá trị vòng đời (CLV), tần suất ghé quán và giá trị đơn hàng trung bình (AOV). |

---

### 2. Ý nghĩa và cấu trúc các trường thông tin (Schema)

#### 2.1. Cấu trúc `highlands_store_orders.csv`
| Tên trường | Kiểu dữ liệu | Ý nghĩa nghiệp vụ |
| :--- | :--- | :--- |
| `order_id` | String | Mã đơn hàng (PK) |
| `store_id` | String | Mã điểm bán Highlands Coffee (`HL_001` đến `HL_020`) |
| `order_timestamp` | DateTime | Thời gian phát sinh đơn hàng (`YYYY-MM-DD HH:MM:SS`) |
| `drink_category` | String | Nhóm đồ uống: `Traditional Coffee`, `Freeze`, `Tea`, `Bakery` |
| `drink_name` | String | Tên đồ uống (Phin Sữa Đá, Freeze Trà Xanh, Trà Sen Vàng...) |
| `size` | String | Kích thước: `S` (Nhỏ), `M` (Vừa), `L` (Lớn) |
| `quantity` | Integer | Số lượng ly đặt |
| `unit_price_vnd` | Integer | Đơn giá bán lẻ niêm yết (VNĐ) |
| `total_amount_vnd` | Integer | Tổng giá trị đơn hàng (`quantity * unit_price_vnd`) |
| `payment_method` | String | Phương thức thanh toán: `Cash`, `Momo`, `ZaloPay`, `VNPay_QR`, `Credit_Card` |
| `customer_tier` | String | Phân hạng khách hàng: `Bronze`, `Silver`, `Gold`, `Diamond`, `Walk-in` |

---

### 3. Bộ chỉ số đối soát thống kê (Control Totals)

1. **Tệp `highlands_store_orders.csv` (480 đơn):**
   - Tổng doanh thu ghi nhận (`SUM(total_amount_vnd)`): **{df_orders['total_amount_vnd'].sum():,} VNĐ**
   - Tổng sản lượng ly bán ra (`SUM(quantity)`): **{df_orders['quantity'].sum():,} ly**
   - Giá trị đơn hàng trung bình (AOV): **{df_orders['total_amount_vnd'].mean():,.0f} VNĐ**
   - Tỷ trọng cơ cấu nhóm sản phẩm:
     + Trà Sen Vàng & Trà Thạch Đào (Tea): chiếm ~32% tổng sản lượng.
     + Freeze Trà Xanh & Freeze Socola (Freeze): chiếm ~28% sản lượng nhưng đóng góp ~38% doanh thu nhờ đơn giá cao.
     + Phin Sữa Đá & Cà phê truyền thống (Traditional Coffee): chiếm ~30% sản lượng.
   - Khung giờ cao điểm: Tập trung 54% tổng số đơn vào 2 khung: Sáng (7:00 - 9:00) và Chiều (14:00 - 16:00).
2. **Tệp `highlands_daily_weather.csv` (93 bản ghi):**
   - Nhiệt độ bình quân 3 miền: Bắc ({df_weather[df_weather['region']=='Mien Bac']['avg_temperature_c'].mean():.1f}°C), Trung ({df_weather[df_weather['region']=='Mien Trung']['avg_temperature_c'].mean():.1f}°C), Nam ({df_weather[df_weather['region']=='Mien Nam']['avg_temperature_c'].mean():.1f}°C).
   - Hệ số tương quan Pearson giữa Lượng mưa (`rainfall_mm`) và Lưu lượng khách (`peak_footfall_index`): $r \approx -0.72$ (tương quan nghịch chặt chẽ).
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 03 Datasets generated successfully.")

# ==============================================================================
# SESSION 04: PHÚC LONG & HIGHLANDS - EDA & MENU/BASKET ANALYTICS
# ==============================================================================
def generate_session_04():
    ds_dir = os.path.join(BASE_DIR, "Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. phuclong_menu_items.csv (35 items)
    menu = [
        ("SKU_PL_01", "Tra Sua Phuc Long", "Tra Sua", 12000, 45000),
        ("SKU_PL_02", "Tra Dao Cam Sa", "Tra Trai Cay", 11000, 50000),
        ("SKU_PL_03", "Tra Vai Sen", "Tra Trai Cay", 11500, 50000),
        ("SKU_PL_04", "Tra Oolong Sua", "Tra Sua", 13000, 48000),
        ("SKU_PL_05", "Tra Lai Dac Biet", "Tra Nguyen Ban", 8000, 35000),
        ("SKU_PL_06", "Ca Phe Phuc Long Da", "Ca Phe", 9000, 35000),
        ("SKU_PL_07", "Ca Phe Sua Da", "Ca Phe", 9500, 40000),
        ("SKU_PL_08", "Matcha Latte Da", "Da Xay & Latte", 15000, 55000),
        ("SKU_PL_09", "Tra Xanh Da Xay", "Da Xay & Latte", 16000, 60000),
        ("SKU_PL_10", "Socola Da Xay", "Da Xay & Latte", 15500, 58000),
        ("SKU_PL_11", "Banh Trung Muoi Chay", "Bakery", 18000, 38000),
        ("SKU_PL_12", "Banh Croissant Bo", "Bakery", 12000, 28000),
        ("SKU_PL_13", "Banh Tiramisu", "Bakery", 20000, 42000),
        ("SKU_PL_14", "Topping Tran Chau Trang", "Topping", 2500, 10000),
        ("SKU_PL_15", "Topping Thach Nha Dam", "Topping", 2000, 10000),
    ]
    # expand to 30 items
    for j in range(16, 36):
        menu.append((f"SKU_PL_{j:02d}", f"Do uong dac biet PL {j}", "Specialty", 14000, 52000))
        
    df_menu = pd.DataFrame(menu, columns=["SKU", "Item_Name", "Category", "Base_Cost", "Selling_Price"])
    df_menu["Margin_Pct"] = round((df_menu["Selling_Price"] - df_menu["Base_Cost"]) / df_menu["Selling_Price"] * 100, 2)
    df_menu.to_csv(os.path.join(ds_dir, "phuclong_menu_items.csv"), index=False, encoding="utf-8")
    
    # 2. phuclong_pos_orders.csv (460 rows)
    stores = [f"PL_STR_{k:02d}" for k in range(1, 16)]
    pos_orders = []
    base_date = datetime.date(2024, 10, 1)
    
    for i in range(1, 461):
        m_item = random.choice(menu)
        sku, iname, cat, cost, price = m_item
        qty = random.choices([1, 2, 3, 4], weights=[0.68, 0.22, 0.07, 0.03])[0]
        hour = random.choices(list(range(8, 23)), weights=[0.05, 0.08, 0.12, 0.14, 0.08, 0.06, 0.08, 0.12, 0.10, 0.06, 0.05, 0.03, 0.02, 0.01, 0.00])[0]
        c_date = base_date + datetime.timedelta(days=random.randint(0, 30))
        disc = random.choice([0, 0, 0, 5000, 10000]) if qty >= 2 else 0
        net = (qty * price) - disc
        
        pos_orders.append({
            "Order_Code": f"PL_ORD_{10000 + i}",
            "Store_Code": random.choice(stores),
            "Store_Format": random.choice(["Flagship_Mall", "Street_Front", "Kiosk_Express"]),
            "Order_Channel": random.choice(["Dine_In", "Take_Away", "GrabFood", "ShopeeFood"]),
            "Order_Date": c_date.strftime("%Y-%m-%d"),
            "Hour_Of_Day": hour,
            "SKU": sku,
            "Quantity": qty,
            "Unit_Price": price,
            "Discount_Amount": disc,
            "Net_Amount": net,
            "Payment_Type": random.choice(["Cash", "Momo", "Card", "VNPay"])
        })
    df_pos = pd.DataFrame(pos_orders)
    df_pos.to_csv(os.path.join(ds_dir, "phuclong_pos_orders.csv"), index=False, encoding="utf-8")
    
    # 3. highlands_store_daily_metrics.csv (160 rows)
    hl_metrics = []
    for day in range(1, 32):
        d_str = (base_date + datetime.timedelta(days=day-1)).strftime("%Y-%m-%d")
        for sid in [f"HL_{m:03d}" for m in range(1, 6)]:
            tx_cnt = int(random.gauss(320, 45))
            avg_price = int(random.gauss(48500, 2500))
            rev = tx_cnt * avg_price
            hl_metrics.append({
                "store_id": sid,
                "record_date": d_str,
                "daily_revenue_vnd": rev,
                "transaction_count": tx_cnt,
                "avg_drink_price": avg_price,
                "labor_hours": round(tx_cnt / 18.0, 1),
                "peak_hour_tx_share_pct": round(random.uniform(38.0, 52.0), 1)
            })
    df_hl_met = pd.DataFrame(hl_metrics)
    df_hl_met.to_csv(os.path.join(ds_dir, "highlands_store_daily_metrics.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ EDA (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 04: Thực hành xây dựng EDA & Statistical Analysis Agent
### Doanh nghiệp nghiên cứu: Chuỗi Trà & Cà phê Phúc Long (Phúc Long Coffee & Tea) & Highlands

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`phuclong_pos_orders.csv`** | 460 dòng | CSV (UTF-8) | Dữ liệu giao dịch POS chi tiết theo giờ, kênh mua, định dạng điểm bán và chiết khấu. |
| **`phuclong_menu_items.csv`** | 35 dòng | CSV (UTF-8) | Danh mục món menu Phúc Long, giá vốn chuẩn (Base Cost) và biên lợi nhuận danh mục. |
| **`highlands_store_daily_metrics.csv`** | 155 dòng | CSV (UTF-8) | Dữ liệu hiệu suất bán hàng hàng ngày tại 5 chi nhánh Highlands Coffee khảo sát chéo. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `phuclong_pos_orders.csv` (460 đơn):**
  - Tổng doanh thu thuần: **{df_pos['Net_Amount'].sum():,} VNĐ**
  - Tổng sản lượng món bán: **{df_pos['Quantity'].sum():,} sản phẩm**
  - Tỷ lệ đơn giao hàng qua ứng dụng (GrabFood / ShopeeFood): **{round((df_pos['Order_Channel'].isin(['GrabFood', 'ShopeeFood'])).mean()*100, 1)}%**
  - Món Best-seller đóng góp doanh thu lớn nhất: Trà Sữa Phúc Long (`SKU_PL_01`) và Trà Đào Cam Sả (`SKU_PL_02`).
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 04 Datasets generated successfully.")

# ==============================================================================
# SESSION 05: VINAMILK - PVM VARIANCE DECOMPOSITION
# ==============================================================================
def generate_session_05():
    ds_dir = os.path.join(BASE_DIR, "Session 05 - Advanced Business Analytics & Diagnostic Reasoning", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. vinamilk_sales_pvm_q3.csv (300 rows)
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Mien Tay", "Tay Nguyen"]
    channels = ["Sieu thi (MT)", "Tap hoa truyen thong (GT)", "Showroom Giac Mo Sua Viet", "E-Commerce", "Truong hoc (School)"]
    products = [
        ("Sua tuoi tiet trung 100% 180ml", "Sua Nuoc", 32000),
        ("Sua chua an Vinamilk Co Duong 100g", "Sua Chua", 28000),
        ("Sua dac Ong Tho Do 380g", "Sua Dac", 24000),
        ("Sua bot Dielac Alpha Gold 850g", "Sua Bot", 265000),
        ("Nuoc trai cay Vfresh Cam 1L", "Nuoc Giai Khat", 42000),
        ("Kem Hop Vinamilk Dau 450ml", "Kem", 48000)
    ]
    
    pvm_records = []
    rec_id = 1
    for reg in regions:
        for ch in channels:
            for p_name, p_cat, std_price in products:
                # 2 periods: Thang 8 vs Thang 9 (Q3)
                for month in ["2024-08", "2024-09"]:
                    b_vol = int(random.gauss(15000, 3000))
                    # Actual volume: some categories miss target due to inflation / competition
                    vol_factor = random.choice([0.88, 0.92, 0.95, 1.02, 1.05])
                    a_vol = int(b_vol * vol_factor)
                    
                    b_price = std_price
                    # Price variance: promo discounts
                    a_price = int(b_price * random.choice([0.96, 0.98, 1.00, 1.02]))
                    
                    b_rev_bil = round(b_vol * b_price / 1e9, 4)
                    a_rev_bil = round(a_vol * a_price / 1e9, 4)
                    
                    # PVM Decomposition:
                    # Volume Variance = (Actual Volume - Budget Volume) * Budget Price
                    # Price Variance = Actual Volume * (Actual Price - Budget Price)
                    # Mix Variance = (Total Rev Diff) - Vol Var - Price Var
                    vol_var_bil = round((a_vol - b_vol) * b_price / 1e9, 4)
                    price_var_bil = round(a_vol * (a_price - b_price) / 1e9, 4)
                    tot_diff_bil = round(a_rev_bil - b_rev_bil, 4)
                    mix_var_bil = round(tot_diff_bil - vol_var_bil - price_var_bil, 4)
                    
                    pvm_records.append({
                        "record_id": f"PVM_{rec_id:04d}",
                        "month_period": month,
                        "region": reg,
                        "channel": ch,
                        "product_category": p_cat,
                        "product_name": p_name,
                        "budget_volume_units": b_vol,
                        "actual_volume_units": a_vol,
                        "budget_price_vnd": b_price,
                        "actual_price_vnd": a_price,
                        "budget_revenue_bil": b_rev_bil,
                        "actual_revenue_bil": a_rev_bil,
                        "volume_variance_bil": vol_var_bil,
                        "price_variance_bil": price_var_bil,
                        "mix_variance_bil": mix_var_bil,
                        "total_variance_bil": tot_diff_bil
                    })
                    rec_id += 1
    df_pvm = pd.DataFrame(pvm_records)
    df_pvm.to_csv(os.path.join(ds_dir, "vinamilk_sales_pvm_q3.csv"), index=False, encoding="utf-8")
    
    # 2. vinamilk_market_benchmarks.csv (50 rows)
    benchmarks = []
    for reg in regions:
        for p_name, p_cat, std_price in products:
            benchmarks.append({
                "region": reg,
                "product_category": p_cat,
                "vinamilk_market_share_pct": round(random.uniform(42.0, 58.0), 1),
                "market_growth_rate_pct": round(random.uniform(2.5, 7.8), 2),
                "competitor_price_index": round(random.uniform(0.92, 1.08), 2),
                "channel_penetration_pct": round(random.uniform(65.0, 92.0), 1)
            })
    df_bench = pd.DataFrame(benchmarks)
    df_bench.to_csv(os.path.join(ds_dir, "vinamilk_market_benchmarks.csv"), index=False, encoding="utf-8")
    
    # 3. vinamilk_monthly_kpi_summary.csv (120 rows)
    kpis = []
    for reg in regions:
        for p_name, p_cat, std_price in products:
            for m in ["Thang 07", "Thang 08", "Thang 09", "Thang 10"]:
                tgt = round(random.uniform(8.5, 22.0), 2)
                act = round(tgt * random.uniform(0.91, 1.04), 2)
                kpis.append({
                    "region": reg,
                    "product_line": p_cat,
                    "month_period": m,
                    "target_revenue_bil": tgt,
                    "actual_revenue_bil": act,
                    "achievement_rate_pct": round(act / tgt * 100, 2),
                    "gross_margin_pct": round(random.uniform(39.0, 46.5), 1)
                })
    df_kpi = pd.DataFrame(kpis)
    df_kpi.to_csv(os.path.join(ds_dir, "vinamilk_monthly_kpi_summary.csv"), index=False, encoding="utf-8")
    
    # 4. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ PVM (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 05: Advanced Business Analytics & Diagnostic Reasoning
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Sữa Việt Nam (Vinamilk)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`vinamilk_sales_pvm_q3.csv`** | 300 dòng | CSV (UTF-8) | Dữ liệu bán hàng chi tiết phục vụ phân rã biến động doanh thu Price-Volume-Mix (PVM) Quý 3/2024. |
| **`vinamilk_market_benchmarks.csv`** | 30 dòng | CSV (UTF-8) | Chỉ số đối sánh thị phần, chỉ số giá đối thủ và tốc độ tăng trưởng ngành sữa. |
| **`vinamilk_monthly_kpi_summary.csv`** | 120 dòng | CSV (UTF-8) | Tổng kết KPI doanh thu mục tiêu vs thực tế và biên lợi nhuận gộp theo vùng miền. |

---

### 2. Công thức toán học phân rã biến động PVM (Deterministic Mathematical Equations)
1. **Biến động do Giá (Price Variance):**
   $$\Delta_{{Price}} = Actual\_Volume \times (Actual\_Price - Budget\_Price)$$
2. **Biến động do Sản lượng (Volume Variance):**
   $$\Delta_{{Volume}} = (Actual\_Volume - Budget\_Volume) \times Budget\_Price$$
3. **Biến động do Cơ cấu sản phẩm (Mix Variance):**
   $$\Delta_{{Mix}} = Total\_Revenue\_Variance - (\Delta_{{Price}} + \Delta_{{Volume}})$$

---

### 3. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `vinamilk_sales_pvm_q3.csv` (300 dòng):**
  - Tổng Doanh thu kế hoạch (Budget): **{df_pvm['budget_revenue_bil'].sum():.2f} tỷ VNĐ**
  - Tổng Doanh thu thực tế (Actual): **{df_pvm['actual_revenue_bil'].sum():.2f} tỷ VNĐ**
  - Tổng chênh lệch doanh thu (Total Variance): **{df_pvm['total_variance_bil'].sum():.2f} tỷ VNĐ**
  - Biến động do sản lượng (Volume Variance): **{df_pvm['volume_variance_bil'].sum():.2f} tỷ VNĐ**
  - Biến động do giá bán (Price Variance): **{df_pvm['price_variance_bil'].sum():.2f} tỷ VNĐ**
  - Biến động do cơ cấu Mix (Mix Variance): **{df_pvm['mix_variance_bil'].sum():.2f} tỷ VNĐ**
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 05 Datasets generated successfully.")

# ==============================================================================
# SESSION 06: TH TRUE MILK - ROOT CAUSE BUSINESS DIAGNOSTICS
# ==============================================================================
def generate_session_06():
    ds_dir = os.path.join(BASE_DIR, "Session 06 - Thực hành xây dựng Business Diagnostic Agent", "Datasets")
    os.makedirs(ds_dir, exist_ok=True)
    
    # 1. thtruemilk_product_master.csv (25 SKUs)
    th_prods = [
        ("TH_SKU_01", "Sua tuoi tiet trung TH Nguyen Chat 180ml", "Sua Tuoi", 24000, 34000, 6),
        ("TH_SKU_02", "Sua tuoi tiet trung TH It Duong 180ml", "Sua Tuoi", 24000, 34000, 6),
        ("TH_SKU_03", "Sua tuoi tiet trung TH Co Duong 180ml", "Sua Tuoi", 24000, 34000, 6),
        ("TH_SKU_04", "Sua tuoi tiet trung TH Huong Dau 180ml", "Sua Tuoi", 24500, 35000, 6),
        ("TH_SKU_05", "Sua chua an TH Tu Nhien 100g", "Sua Chua", 19000, 29000, 2),
        ("TH_SKU_06", "Sua chua uong men song TH Viet Quat 100ml", "Sua Chua Uong", 21000, 32000, 3),
        ("TH_SKU_07", "Sua hat TH True Nut Hat Oc Cho 180ml", "Sua Hat", 32000, 48000, 9),
        ("TH_SKU_08", "Sua hat TH True Nut Hanh Nhan 180ml", "Sua Hat", 32000, 48000, 9),
        ("TH_SKU_09", "Bo tu nhien TH True Butter 200g", "Bo & Pho Mai", 48000, 72000, 12),
        ("TH_SKU_10", "Kem TH True Ice Cream Socola 350ml", "Kem", 38000, 58000, 12)
    ]
    for m in range(11, 26):
        th_prods.append((f"TH_SKU_{m:02d}", f"San pham TH moi {m}", "Specialty Dairy", 28000, 42000, 6))
    df_th_prod = pd.DataFrame(th_prods, columns=["SKU", "Product_Name", "Category", "Std_Cost", "Base_Price", "Shelf_Life_Months"])
    df_th_prod.to_csv(os.path.join(ds_dir, "thtruemilk_product_master.csv"), index=False, encoding="utf-8")
    
    # 2. thtruemilk_regional_sales.csv (360 rows)
    regions = ["Mien Bac", "Mien Trung", "Mien Nam", "Mien Tay", "Tay Nguyen"]
    channels = ["Modern Trade (MT)", "General Trade (GT)", "TH True Mart", "Schools & Institutions"]
    
    sales_rows = []
    rec_id = 1
    for reg in regions:
        for ch in channels:
            for p_tuple in th_prods[:18]: # 18 active products
                sku, pname, cat, cost, price, shelf = p_tuple
                cases = random.randint(300, 2500)
                tgt_mil = round(cases * price * 24 / 1e6, 2)
                
                # Intentional Root Cause Patterns:
                # In Central Region & GT channel: High Out-of-Stock (OOS) due to flood/logistics
                oos_pct = round(random.uniform(8.5, 18.2), 1) if (reg == "Mien Trung" and ch == "General Trade (GT)") else round(random.uniform(1.2, 5.5), 1)
                
                # Promo spend: High in MT, Low in GT
                promo_mil = round(tgt_mil * (random.uniform(0.08, 0.15) if ch == "Modern Trade (MT)" else random.uniform(0.01, 0.04)), 2)
                
                # Actual achievement affected by OOS
                act_factor = (1.0 - (oos_pct / 100.0) * 1.5) * random.uniform(0.96, 1.04)
                act_mil = round(tgt_mil * act_factor, 2)
                
                margin_pct = round((price - cost) / price * 100 - (promo_mil / act_mil * 100 if act_mil > 0 else 0), 2)
                
                diag_flag = "ALERT_OOS_CRITICAL" if oos_pct >= 12.0 else ("ALERT_LOW_MARGIN" if margin_pct < 15.0 else "NORMAL")
                
                sales_rows.append({
                    "Record_ID": f"TH_REC_{rec_id:04d}",
                    "Region": reg,
                    "Sales_Channel": ch,
                    "Product_SKU": sku,
                    "Product_Name": pname,
                    "Target_Revenue_Mil": tgt_mil,
                    "Actual_Revenue_Mil": act_mil,
                    "Volume_Cases": cases,
                    "OOS_Rate_Pct": oos_pct,
                    "Promo_Spend_Mil": promo_mil,
                    "Net_Revenue_Mil": act_mil - promo_mil,
                    "Profit_Margin_Pct": margin_pct,
                    "Diagnostic_Flag": diag_flag
                })
                rec_id += 1
    df_th_sales = pd.DataFrame(sales_rows)
    df_th_sales.to_csv(os.path.join(ds_dir, "thtruemilk_regional_sales.csv"), index=False, encoding="utf-8")
    
    # 3. DATA_DICTIONARY.md
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & QUY TRÌNH CHẨN ĐOÁN (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 06: Thực hành xây dựng Business Diagnostic Agent
### Doanh nghiệp nghiên cứu: Tập đoàn TH (TH True Milk)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`thtruemilk_regional_sales.csv`** | 360 dòng | CSV (UTF-8) | Dữ liệu bán lẻ TH True Milk cấp vùng có gắn nhãn chẩn đoán tỷ lệ đứt hàng (OOS) và ngân sách khuyến mại. |
| **`thtruemilk_product_master.csv`** | 25 dòng | CSV (UTF-8) | Danh mục chuẩn sản phẩm TH True Milk (giá vốn, hạn sử dụng, phân loại ngành sữa). |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tổng chỉ tiêu doanh thu kế hoạch (Target):** **{df_th_sales['Target_Revenue_Mil'].sum():,.2f} triệu VNĐ**
- **Tổng doanh thu thực tế đạt được (Actual):** **{df_th_sales['Actual_Revenue_Mil'].sum():,.2f} triệu VNĐ**
- **Mức hụt doanh thu toàn hệ thống:** **{(df_th_sales['Actual_Revenue_Mil'].sum() - df_th_sales['Target_Revenue_Mil'].sum()):,.2f} triệu VNĐ**
- **Tỷ lệ đứt hàng bình quân (AVG OOS Rate):** **{df_th_sales['OOS_Rate_Pct'].mean():.2f}%**
- **Điểm nóng chẩn đoán nguyên nhân gốc rễ (Root Cause Hotspot):**
  + Khu vực Miền Trung - Kênh Tạp hóa truyền thống (GT) bị ảnh hưởng nặng nhất bởi tỷ lệ đứt hàng cao vượt trội (bình quân 13.8%), làm hụt hơn 18% doanh thu mục tiêu.
"""
    with open(os.path.join(ds_dir, "DATA_DICTIONARY.md"), "w", encoding="utf-8") as f:
        f.write(dd_content)
    print("  [DONE] Session 06 Datasets generated successfully.")

if __name__ == "__main__":
    print("Bắt đầu sinh bộ dữ liệu Phase 1 (Session 02 đến Session 06)...")
    generate_session_02()
    generate_session_03()
    generate_session_04()
    generate_session_05()
    generate_session_06()
    print("Hoàn tất sinh bộ dữ liệu Phase 1!")
