import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
base = r"d:\Tài nguyên học tập\learning_material\output\pms\SEL101 - Kỹ năng bán hàng"
for root, dirs, files in os.walk(base):
    for f in files:
        if any(f.endswith(ext) for ext in [".md", ".html"]):
            if "Reading" in f or "Essay" in f:
                rel = os.path.relpath(os.path.join(root, f), base)
                print(rel)
