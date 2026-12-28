# -*- coding: utf-8 -*-
with open(r'd:\Tài nguyên học tập\scripts\by_course\ai101\remediate_labs_and_worksheets.py', encoding='utf-8') as f:
    text = f.read()

import re
pos_s01 = text.find('"S01": {')
pos_s02 = text.find('"S02": {')
print("S01 spec snippet:")
print(text[pos_s01:pos_s01+1500])
