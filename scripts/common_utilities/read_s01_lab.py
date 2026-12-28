import sys

sys.stdout.reconfigure(encoding="utf-8")
p1 = r"d:\Tài nguyên học tập\learning_material\output\pms\SEL101 - Kỹ năng bán hàng\Session 01 - Tổng quan hoạt động bán hàng\Thực hành\SEL101_S01_Practical_Lab.md"
with open(p1, encoding="utf-8") as f:
    print(f.read())
