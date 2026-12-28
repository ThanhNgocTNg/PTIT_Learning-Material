# -*- coding: utf-8 -*-
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'd:\Tài nguyên học tập\Feedback\extracted_sel101\feedback_btth.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

for it in items:
    print('='*70)
    print('SESSION:', it.get('SESSION'))
    print('='*70)
    print(it.get('FEEDBACK'))
    print()
