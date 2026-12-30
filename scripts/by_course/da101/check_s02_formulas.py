from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import openpyxl
import glob

base = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 02 - Tổ chức và làm sạch dữ liệu")

print("=== 1. KIỂM TRA BÀI ĐỌC VÀ ESSAY ===")
for root, dirs, files in os.walk(os.path.join(base, "Bai_Doc")):
    for f in sorted(files):
        fp = os.path.join(root, f)
        with open(fp, encoding="utf-8") as p:
            c = p.read()
        lines = c.split("\n")
        print(f"\n--- {f} ---")
        for i, l in enumerate(lines, 1):
            if any(k in l.lower() for k in ["=count", "=sum", "=is", "=unique", "=min", "=max", "hàm =", "công thức ="]):
                print(f"  Line {i}: {l.strip()[:100]}")

print("\n=== 2. KIỂM TRA QUIZ EXCEL ===")
quiz_files = glob.glob(os.path.join(base, "Quiz", "*.xlsx"))
for qf in sorted(quiz_files):
    wb = openpyxl.load_workbook(qf, data_only=False)
    ws = wb["Template Import Quiz"]
    print(f"\n--- {os.path.basename(qf)} ---")
    for r in range(2, ws.max_row + 1):
        q = ws.cell(r, 1).value or ""
        opts = [str(ws.cell(r, c).value or "") for c in range(4, ws.max_column + 1)]
        row_str = q + " " + " ".join(opts)
        for term in ["hàm", "công thức", "=count", "=sum", "=is", "=unique", "=min", "=max"]:
            if term in row_str.lower():
                print(f"  Row {r}: found '{term}' -> Q: {q[:70]}...")
                break
