import pandas as pd
import sys
from pathlib import Path

excel_file = pd.ExcelFile(Path(__file__).resolve().parents[1] / 'documents' / 'SSK102 - Tin học ứng dụng.xlsx')
print('Sheets:', excel_file.sheet_names)

for sheet in excel_file.sheet_names:
    print(f"\n--- Sheet: {sheet} ---")
    df = pd.read_excel(excel_file, sheet_name=sheet)
    for idx, row in df.head(10).iterrows():
        print(f"Row {idx}: {row.to_dict()}")
