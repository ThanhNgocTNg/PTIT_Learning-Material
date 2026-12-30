from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import csv
import random

random.seed(42)

dir_datasets = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 01 - Thiết kế hệ thống Agentic Data Analytics/Datasets")
p_workflow = os.path.join(dir_datasets, 'mwg_manual_reporting_workflow.csv')

stores = []
with open(p_workflow, encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for r in reader:
        stores.append(r)

province_map = {
    'Mien Bac': ['Ha Noi', 'Hai Phong', 'Bac Ninh', 'Quang Ninh'],
    'Mien Trung': ['Da Nang', 'Hue', 'Quang Nam', 'Khanh Hoa'],
    'Mien Nam': ['TP.HCM', 'Binh Duong', 'Dong Nai', 'Ba Ria - Vung Tau'],
    'Tay Nguyen': ['Dak Lak', 'Gia Lai', 'Lam Dong', 'Kon Tum'],
    'Mien Tay': ['Can Tho', 'An Giang', 'Kien Giang', 'Tien Giang']
}

formats = ['The Gioi Di Dong', 'Dien May Xanh', 'TopZone', 'Superstore']
sizes = [150, 250, 350, 500]
years = [2018, 2019, 2020, 2021, 2022, 2023]

# 1. Tạo mwg_store_master.csv
store_master_rows = []
for idx, s in enumerate(stores):
    sid = s['store_id']
    sname = s['store_name']
    region = s['region']
    prov_list = province_map.get(region, ['TP.HCM'])
    prov = prov_list[idx % len(prov_list)]
    sformat = formats[idx % len(formats)]
    ssize = sizes[idx % len(sizes)]
    syear = years[idx % len(years)]
    store_master_rows.append({
        'store_id': sid,
        'store_name': sname,
        'region': region,
        'province': prov,
        'store_format': sformat,
        'store_size_m2': ssize,
        'open_year': syear
    })

p_store_master = os.path.join(dir_datasets, 'mwg_store_master.csv')
with open(p_store_master, 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['store_id', 'store_name', 'region', 'province', 'store_format', 'store_size_m2', 'open_year'])
    writer.writeheader()
    writer.writerows(store_master_rows)
print(f'✅ Created mwg_store_master.csv with {len(store_master_rows)} rows.')

# 2. Tạo mwg_retail_transactions.csv
# 150 giao dịch trong tuần từ 2024-10-14 đến 2024-10-20
# Các ngành hàng: Dien thoai, Laptop, Phu kien, Dien gia dung, Dong ho
cat_price_ranges = {
    'Dien thoai': {'unit_price': (12000000, 32000000), 'margin_range': (0.09, 0.14)},
    'Laptop': {'unit_price': (14000000, 28000000), 'margin_range': (0.12, 0.16)},
    'Phu kien': {'unit_price': (150000, 1200000), 'margin_range': (0.28, 0.38)},
    'Dien gia dung': {'unit_price': (1500000, 8500000), 'margin_range': (0.17, 0.22)},
    'Dong ho': {'unit_price': (800000, 6500000), 'margin_range': (0.22, 0.28)},
}

channels = ['POS_Store', 'Online_Web', 'App_Mobile']
dates = [f'2024-10-{d:02d}' for d in range(14, 21)]

tx_rows = []
tx_id_start = 1001

# Đảm bảo mỗi store có từ 3-5 giao dịch
for i in range(150):
    tx_id = f'TX_{tx_id_start + i}'
    store_obj = store_master_rows[i % len(store_master_rows)]
    sid = store_obj['store_id']
    s_region = store_obj['region']
    
    # Ngày trong tuần
    odate = dates[i % len(dates)]
    channel = random.choices(channels, weights=[0.55, 0.30, 0.15])[0]
    
    # Ngành hàng
    cat = random.choices(
        ['Dien thoai', 'Laptop', 'Phu kien', 'Dien gia dung', 'Dong ho'],
        weights=[0.35, 0.25, 0.20, 0.10, 0.10]
    )[0]
    
    unit_p_min, unit_p_max = cat_price_ranges[cat]['unit_price']
    unit_price = round(random.randint(unit_p_min, unit_p_max) / 10000) * 10000
    
    # Số lượng
    if cat in ['Phu kien']:
        qty = random.randint(1, 4)
    elif cat in ['Dien thoai', 'Laptop']:
        qty = random.choices([1, 2], weights=[0.9, 0.1])[0]
    else:
        qty = random.randint(1, 2)
        
    gross = unit_price * qty
    
    # Chiết khấu
    discount_pct = random.choices([0.0, 0.03, 0.05, 0.08, 0.10], weights=[0.4, 0.25, 0.2, 0.1, 0.05])[0]
    # Cụm chi nhánh Miền Trung (ST_001, ST_006, ST_011) cho chiết khấu cao hơn để biên lợi nhuận < 12%
    if sid in ['ST_001', 'ST_006', 'ST_011', 'ST_016'] and cat in ['Dien thoai', 'Laptop']:
        discount_pct = 0.12
        
    discount = round((gross * discount_pct) / 10000) * 10000
    net = gross - discount
    
    # Biên lợi nhuận gốc
    base_margin = random.uniform(*cat_price_ranges[cat]['margin_range'])
    if sid in ['ST_001', 'ST_006', 'ST_011', 'ST_016']:
        # Kéo biên lợi nhuận dưới 12% phục vụ bài toán cảnh báo đỏ
        base_margin = random.uniform(0.08, 0.115)
        
    cogs = round((net * (1 - base_margin)) / 10000) * 10000
    profit = net - cogs
    margin_pct = round((profit / net) * 100, 2)
    
    tx_rows.append({
        'transaction_id': tx_id,
        'store_id': sid,
        'transaction_date': odate,
        'category': cat,
        'channel': channel,
        'units_sold': qty,
        'gross_revenue_vnd': gross,
        'discount_vnd': discount,
        'net_revenue_vnd': net,
        'cogs_vnd': cogs,
        'gross_profit_vnd': profit,
        'gross_margin_pct': margin_pct
    })

p_tx = os.path.join(dir_datasets, 'mwg_retail_transactions.csv')
with open(p_tx, 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=[
        'transaction_id', 'store_id', 'transaction_date', 'category', 'channel',
        'units_sold', 'gross_revenue_vnd', 'discount_vnd', 'net_revenue_vnd',
        'cogs_vnd', 'gross_profit_vnd', 'gross_margin_pct'
    ])
    writer.writeheader()
    writer.writerows(tx_rows)
print(f'✅ Created mwg_retail_transactions.csv with {len(tx_rows)} rows.')

# Tính toán các chỉ số tổng hợp
total_net = sum(r['net_revenue_vnd'] for r in tx_rows)
total_cogs = sum(r['cogs_vnd'] for r in tx_rows)
total_profit = sum(r['gross_profit_vnd'] for r in tx_rows)
avg_margin = (total_profit / total_net) * 100
total_units = sum(r['units_sold'] for r in tx_rows)

print('\n=== CONTROL TOTALS CỦA mwg_retail_transactions.csv ===')
print(f'Tổng số bản ghi: {len(tx_rows)}')
print(f'Tổng Doanh thu thuần: {total_net:,.0f} VND')
print(f'Tổng Giá vốn (COGS): {total_cogs:,.0f} VND')
print(f'Tổng Lợi nhuận gộp: {total_profit:,.0f} VND')
print(f'Biên lợi nhuận gộp trung bình: {avg_margin:.2f}%')
print(f'Tổng số sản phẩm bán ra: {total_units:,} units')

cat_summary = {}
for r in tx_rows:
    c = r['category']
    if c not in cat_summary:
        cat_summary[c] = {'net': 0, 'cogs': 0, 'profit': 0, 'units': 0}
    cat_summary[c]['net'] += r['net_revenue_vnd']
    cat_summary[c]['cogs'] += r['cogs_vnd']
    cat_summary[c]['profit'] += r['gross_profit_vnd']
    cat_summary[c]['units'] += r['units_sold']

print('\n=== THEO NGÀNH HÀNG ===')
for c, vals in cat_summary.items():
    m = (vals['profit'] / vals['net']) * 100
    print(f" - {c:15s}: Net={vals['net']:>13,d} VND | COGS={vals['cogs']:>13,d} VND | Profit={vals['profit']:>11,d} VND | Margin={m:6.2f}%")
