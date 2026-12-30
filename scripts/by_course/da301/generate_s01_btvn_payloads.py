# -*- coding: utf-8 -*-
"""
Generate payloads for all 15 BTVN files of Session 01 môn DA301.
Maps each local file to its corresponding homeworkId on LMS.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import glob
import re
import json

LEVEL_MAP = {
    "M1": ("EASY", 45),
    "M2": ("MEDIUM", 45),
    "M3": ("FAIR", 60),
    "M4": ("GOOD", 60),
    "M5": ("EXCELLENT", 60),
}

# Mapping exact homeworkId on LMS from course outline
HW_MAPPING = {
    "DA301_S01_BTVN_M1_BT1.md": "6af69376ef91e6c526caedc8",
    "DA301_S01_BTVN_M1_BT2.md": "6b06335cf1392329f45f9a92",
    "DA301_S01_BTVN_M1_BT3.md": "6b06335cf1392329f45f9aa3",
    "DA301_S01_BTVN_M2_BT1.md": "6af69376ef91e6c526caedd7",
    "DA301_S01_BTVN_M2_BT2.md": "6b06335df1392329f45f9ab1",
    "DA301_S01_BTVN_M2_BT3.md": "6b06335df1392329f45f9ac0",
    "DA301_S01_BTVN_M3_BT1.md": "6af69377ef91e6c526caede5",
    "DA301_S01_BTVN_M3_BT2.md": "6b06335ef1392329f45f9ad9",
    "DA301_S01_BTVN_M3_BT3.md": "6b06335ef1392329f45f9af7",
    "DA301_S01_BTVN_M4_BT1.md": "6af69378ef91e6c526caedf4",
    "DA301_S01_BTVN_M4_BT2.md": "6b06335ff1392329f45f9b0c",
    "DA301_S01_BTVN_M4_BT3.md": "6b06335ff1392329f45f9b13",
    "DA301_S01_BTVN_M5_BT1.md": "6af69378ef91e6c526caedff",
    "DA301_S01_BTVN_M5_BT2.md": "6b06335ff1392329f45f9b22",
    "DA301_S01_BTVN_M5_BT3.md": "6b063360f1392329f45f9b3d",
}

def parse_btvn(content, filename):
    lines = content.strip().split('\n')
    title = lines[0].lstrip('#').strip()

    sections = re.split(r'\n(?=##\s+)', content)
    desc_parts = [sections[0]] if sections else [content]
    rubric = ''
    tutorial = ''

    for sec in sections[1:]:
        header = sec.strip().split('\n')[0].lower()
        if 'tiêu chí đánh giá' in header or 'rubric' in header:
            rubric = sec.strip()
        elif 'hướng dẫn nộp' in header or 'yêu cầu nộp' in header or 'hướng dẫn thực hiện và nộp' in header:
            tutorial = sec.strip()
        else:
            desc_parts.append(sec.strip())

    description = '\n\n'.join(desc_parts)

    m_match = re.search(r'_(M[1-5])_', filename)
    m_key = m_match.group(1) if m_match else "M1"
    diff, exp_time = LEVEL_MAP[m_key]

    hw_id = HW_MAPPING.get(filename)
    if not hw_id:
        raise ValueError(f"No homeworkId mapped for {filename}")

    return {
        "homeworkId": hw_id,
        "title": title[:200],
        "description": description,
        "tutorial": tutorial or "Sinh viên hoàn thành bài làm và nộp đúng thời hạn quy định trên hệ thống LMS.",
        "gradingCriteria": rubric or "Đánh giá theo thang điểm 10.0 theo đúng chuẩn đầu ra.",
        "difficultyLevel": diff,
        "expectedTime": exp_time,
        "format": "markdown"
    }

def main():
    base_dir = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 01 - Thiết kế hệ thống Agentic Data Analytics/BTVN")
    files = sorted(glob.glob(os.path.join(base_dir, "*.md")))

    payloads = {}
    for fpath in files:
        fname = os.path.basename(fpath)
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
        payload = parse_btvn(content, fname)
        payloads[fname] = payload
        print(f"Generated payload for {fname}: HW_ID={payload['homeworkId']} | Diff={payload['difficultyLevel']} | Time={payload['expectedTime']}m")

    out_path = str(REPO_ROOT / "scripts/by_course/da301/s01_btvn_payloads.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payloads, f, ensure_ascii=False, indent=2)
    print(f"\nSaved {len(payloads)} payloads to {out_path}")

if __name__ == "__main__":
    main()
