import pandas as pd
import json
import sys
from pathlib import Path

excel_path = Path(__file__).resolve().parents[2] / "obsidian_vault" / "Chương trình Cử nhân Quản trị kinh doanh số K26.xlsx"
try:
    df = pd.read_excel(excel_path)
    output = df.to_dict(orient="records")
    with open("scratch_excel_data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print("Successfully parsed Excel file to scratch/excel_data.json")
except Exception as e:
    print(f"Error parsing Excel: {e}")
