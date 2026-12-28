import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
data = json.load(open(r"d:\Tài nguyên học tập\Feedback\extracted_sel101\feedback_bai_doc.json", encoding="utf-8"))
for d in data[:3]:
    print("KEY LIST:", list(d.keys()))
    for k, v in d.items():
        if v:
            print(f"  {k}: {str(v)[:100]}")
    print("-" * 50)
