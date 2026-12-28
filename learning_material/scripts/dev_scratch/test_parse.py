import sys
import json
import os

from cli.curriculum_parser import parse_all_sessions

file_path = 'documents/MAN101 - Quản trị học.xlsx'
sessions = parse_all_sessions(file_path)

with open('scratch_test.json', 'w', encoding='utf-8') as f:
    json.dump(sessions, f, ensure_ascii=False, indent=2)
    
with open('scratch_rows.txt', 'w', encoding='utf-8') as f:
    f.write(f"Parsed {len(sessions)} sessions.\n")
    for i, s in enumerate(sessions):
        f.write(f"Session {i+1}: {s['title']} ({len(s['lessons'])} lessons)\n")
