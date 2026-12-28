# -*- coding: utf-8 -*-
import os
import re

base = r'learning_material\output\pms\QTKD K26\DA101 - Data Analyst Foundation'

readings = []
for root, dirs, files in os.walk(base):
    for f in sorted(files):
        if f.endswith('_Reading.md'):
            fpath = os.path.join(root, f)
            with open(fpath, 'r', encoding='utf-8') as fp:
                txt = fp.read()
            words = len(txt.split())
            tables = len(re.findall(r'\n\|[^\n]+\|\n\|[\s:-|]+\|\n', txt))
            div_tables = len(re.findall(r'<div class=["\']overflow-x-auto["\']>\s*\n\s*\|', txt))
            dfn_count = len(re.findall(r'<dfn\b', txt))
            readings.append((f, words, tables, div_tables, dfn_count))

for r in readings:
    print(f'{r[0]}: words={r[1]}, tables={r[2]}, div_tables={r[3]}, dfn={r[4]}')
