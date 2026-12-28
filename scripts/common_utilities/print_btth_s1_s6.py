import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
data = json.load(open(r"d:\Tài nguyên học tập\Feedback\extracted_sel101\feedback_btth.json", encoding="utf-8"))
for d in data[:6]:
    print("=" * 60)
    print("SESSION:", d.get("SESSION"))
    print("=" * 60)
    print(d.get("FEEDBACK"))
