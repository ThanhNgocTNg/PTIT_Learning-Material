from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import openpyxl, json

wb = openpyxl.load_workbook(str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến/Session 01 - Tổng quan hoạt động bán hàng/Quiz/SEL101_S01_L01_Quiz.xlsx"), data_only=True)
ws = wb['Template Import Quiz']
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
print("Header:")
for idx, col in enumerate(header):
    print(f"Col {idx}: {col}")

print("\nRow 1:")
for idx, val in enumerate(rows[1]):
    print(f"Col {idx} ({header[idx]}): {val}")
