import openpyxl, json

wb = openpyxl.load_workbook(r"d:\Tài nguyên học tập\learning_material\output\pms\SEL101 - Kỹ năng bán hàng\Session 01 - Tổng quan hoạt động bán hàng\SEL101_S01_L01_Quiz.xlsx", data_only=True)
ws = wb['Template Import Quiz']
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
print("Header:")
for idx, col in enumerate(header):
    print(f"Col {idx}: {col}")

print("\nRow 1:")
for idx, val in enumerate(rows[1]):
    print(f"Col {idx} ({header[idx]}): {val}")
