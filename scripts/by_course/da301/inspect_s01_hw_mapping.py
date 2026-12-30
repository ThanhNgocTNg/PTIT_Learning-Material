# -*- coding: utf-8 -*-

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import glob
import os
import re

with open(r'C:\Users\Admin\.gemini\antigravity\brain\e5246745-1103-4063-88ec-6e7da118a21c\.system_generated\steps\6268\output.txt', 'r', encoding='utf-8') as f:
    data = json.load(f)

s = data['sessions'][1] # Session 01
print(f"Session on LMS: {s['name']} (ID: {s['id']})")
print(f"Total homeworks on LMS: {len(s['homeworks'])}")

local_files = sorted(glob.glob(str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 01 - Thiết kế hệ thống Agentic Data Analytics/BTVN/*.md")))

local_map = {}
for lf in local_files:
    fname = os.path.basename(lf)
    with open(lf, 'r', encoding='utf-8') as fp:
        c = fp.read()
    m = re.search(r'^#\s*(.*?)$', c, re.MULTILINE)
    title = m.group(1).strip() if m else ''
    local_map[title] = lf

print("\n--- MAPPING LOCAL TO LMS ---")
matched = 0
unmatched = []

for h in s['homeworks']:
    hid = h['id']
    htitle = h['title'].strip()
    if htitle in local_map:
        matched += 1
        print(f"MATCH: {hid} <==> {os.path.basename(local_map[htitle])}")
    else:
        # Try finding partial match
        found = False
        for ltitle, lpath in local_map.items():
            if ltitle.lower() == htitle.lower() or htitle in ltitle or ltitle in htitle:
                matched += 1
                print(f"PARTIAL MATCH: {hid} <==> {os.path.basename(lpath)} (LMS: '{htitle}' vs Local: '{ltitle}')")
                found = True
                break
        if not found:
            unmatched.append((hid, htitle))

print(f"\nTotal matched: {matched}/15")
if unmatched:
    print("Unmatched:", unmatched)
