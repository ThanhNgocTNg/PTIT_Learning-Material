import sys

sys.stdout.reconfigure(encoding="utf-8")
p2 = r"d:\Tài nguyên học tập\learning_material\output\pms\SEL101 - Kỹ năng bán hàng\Session 02 - Thấu hiểu khách hàng\Thực hành\SEL101_S02_Practical_Lab.md"
with open(p2, encoding="utf-8") as f:
    print(f.read())
