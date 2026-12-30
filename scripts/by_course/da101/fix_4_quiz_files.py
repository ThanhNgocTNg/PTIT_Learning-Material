from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import openpyxl, os, shutil

backup_base = str(REPO_ROOT / "backups/output_bak")
files = [
    {
        'path': str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 02 - Tổ chức và làm sạch dữ liệu/Quiz/DA101_S02_L03_Quiz.xlsx"),
        'row': 4,
        'opts': [
            'Sử dụng công thức =COUNTIF($A$2:$A$500, A2)=1 áp dụng cho vùng dữ liệu A2:A500',
            'Sử dụng công thức =COUNTIF($A$2:$A$500, A2)>1 áp dụng cho vùng dữ liệu A2:A500',
            'Sử dụng công thức =SUMIF($A$2:$A$500, A2)>1 áp dụng cho toàn bộ vùng cột A2:A500',
            'Sử dụng công thức =VLOOKUP(A2, $A$2:$A$500, 1, 0) áp dụng cho vùng dữ liệu A2:A500'
        ]
    },
    {
        'path': str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_L01_Quiz.xlsx"),
        'row': 6,
        'opts': [
            '(Doanh thu tháng này trừ Doanh thu tháng trước) chia Doanh thu tháng trước nhân một trăm phần trăm',
            '(Doanh thu tháng này trừ Doanh thu tháng trước) chia Doanh thu tháng này nhân một trăm phần trăm',
            '(Doanh thu tháng này cộng Doanh thu tháng trước) chia Doanh thu tháng trước nhân một trăm phần trăm',
            '(Doanh thu tháng này chia Doanh thu tháng trước) chia Doanh thu tháng này nhân một trăm phần trăm'
        ]
    },
    {
        'path': str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_L02_Quiz.xlsx"),
        'row': 3,
        'opts': [
            'Lấy Doanh thu thuần trừ đi Chi phí bán hàng rồi chia cho Doanh thu thuần nhân một trăm phần trăm',
            'Lấy Lợi nhuận ròng chia cho Doanh thu thuần rồi nhân với tỷ lệ một trăm phần trăm của doanh nghiệp',
            'Lấy Lợi nhuận gộp chia cho Doanh thu thuần rồi nhân với tỷ lệ một trăm phần trăm của doanh nghiệp',
            'Lấy Lợi nhuận gộp chia cho Giá vốn hàng bán rồi nhân với tỷ lệ một trăm phần trăm của doanh nghiệp'
        ]
    },
    {
        'path': str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_L03_Quiz.xlsx"),
        'row': 4,
        'opts': [
            'Cú pháp =COUNTIFS(B2:B500 = "Hà Nội", D2:D500 >= 500000) viết các biểu thức logic không dấu ngoặc kép',
            'Cú pháp =COUNTIF(B2:B500, "Hà Nội", D2:D500, ">=500000") lồng hai tiêu chí vào trong hàm đơn điều kiện',
            'Cú pháp =SUMIFS(B2:B500, "Hà Nội", D2:D500, ">=500000") dùng hàm tính tổng thay thế cho hàm đếm dữ liệu',
            'Cú pháp =COUNTIFS(B2:B500, "Hà Nội", D2:D500, ">=500000") với chuỗi toán tử so sánh đặt trong dấu ngoặc kép'
        ]
    }
]

for item in files:
    src = item['path']
    wb = openpyxl.load_workbook(src)
    sheet_name = 'Template Import Quiz' if 'Template Import Quiz' in wb.sheetnames else wb.sheetnames[0]
    ws = wb[sheet_name]
    r = item['row']
    for idx, opt in enumerate(item['opts'], start=4):
        ws.cell(r, idx, opt)
    wb.save(src)
    print(f'Updated {src} row {r}')

print('All 4 files updated successfully!')
