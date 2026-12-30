# -*- coding: utf-8 -*-
"""
Script to upload Reading Material and Reading Questions (Câu hỏi bài đọc)
to all 8 lessons of course SSK103 on LMS via MCP API.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import urllib.request
import json
import ssl
import sys
import os
import re
import time

sys.stdout.reconfigure(encoding='utf-8')

TOKEN = os.environ.get("LMS_TOKEN", "")
URL = 'https://lmsapi.rikkeiedu.com/v1/mcp'
COURSE_ID = '6aad0fc1f00919310d3f19cb'
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SSK103 - Tư duy phân tích")

LESSONS_MAP = [
    {
        "snum": "01",
        "lnum": "01",
        "sdir": "Session 01 - Tổng quan về tư duy phân tích",
        "lname_match": "Lesson 1",
        "rfile": "SSK103_S01_L01_Reading.md",
        "efile": "SSK103_S01_L01_Essay.md"
    },
    {
        "snum": "01",
        "lnum": "02",
        "sdir": "Session 01 - Tổng quan về tư duy phân tích",
        "lname_match": "Lesson 2",
        "rfile": "SSK103_S01_L02_Reading.md",
        "efile": "SSK103_S01_L02_Essay.md"
    },
    {
        "snum": "02",
        "lnum": "01",
        "sdir": "Session 02 - Phân tích vấn đề và phương pháp khai thác nguyên nhân gốc rễ",
        "lname_match": "Lesson 1",
        "rfile": "SSK103_S02_L01_Reading.md",
        "efile": "SSK103_S02_L01_Essay.md"
    },
    {
        "snum": "02",
        "lnum": "02",
        "sdir": "Session 02 - Phân tích vấn đề và phương pháp khai thác nguyên nhân gốc rễ",
        "lname_match": "Lesson 2",
        "rfile": "SSK103_S02_L02_Reading.md",
        "efile": "SSK103_S02_L02_Essay.md"
    },
    {
        "snum": "03",
        "lnum": "01",
        "sdir": "Session 03 - Phân tích thông tin, bằng chứng và lập luận",
        "lname_match": "Lesson 1",
        "rfile": "SSK103_S03_L01_Reading.md",
        "efile": "SSK103_S03_L01_Essay.md"
    },
    {
        "snum": "03",
        "lnum": "02",
        "sdir": "Session 03 - Phân tích thông tin, bằng chứng và lập luận",
        "lname_match": "Lesson 2",
        "rfile": "SSK103_S03_L02_Reading.md",
        "efile": "SSK103_S03_L02_Essay.md"
    },
    {
        "snum": "04",
        "lnum": "01",
        "sdir": "Session 04 - Tổng hợp kết quả phân tích và ra quyết định",
        "lname_match": "Lesson 1",
        "rfile": "SSK103_S04_L01_Reading.md",
        "efile": "SSK103_S04_L01_Essay.md"
    },
    {
        "snum": "04",
        "lnum": "02",
        "sdir": "Session 04 - Tổng hợp kết quả phân tích và ra quyết định",
        "lname_match": "Lesson 2",
        "rfile": "SSK103_S04_L02_Reading.md",
        "efile": "SSK103_S04_L02_Essay.md"
    }
]

def call_mcp(method, params, retries=3):
    payload = {
        'jsonrpc': '2.0',
        'id': int(time.time() * 1000) % 1000000,
        'method': 'tools/call',
        'params': {
            'name': method,
            'arguments': params
        }
    }
    data_bytes = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        URL,
        data=data_bytes,
        headers={
            'Authorization': f'Bearer {TOKEN}',
            'Content-Type': 'application/json',
            'Accept': 'application/json, text/event-stream',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        },
        method='POST'
    )
    ctx = ssl.create_default_context()
    
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=45, context=ctx) as resp:
                res = json.loads(resp.read().decode('utf-8'))
                return res
        except Exception as e:
            print(f"  [Attempt {attempt+1}/{retries}] Error calling {method}: {e}")
            if attempt < retries - 1:
                time.sleep(2)
            else:
                raise e

def parse_essay_questions(essay_text):
    matches = list(re.finditer(r'###\s+Câu\s+(\d+)[^\n]*', essay_text))
    questions = []
    for i, m in enumerate(matches):
        start_idx = m.start()
        end_idx = matches[i+1].start() if i+1 < len(matches) else len(essay_text)
        q_block = essay_text[start_idx:end_idx]
        if '## ⚖️ HƯỚNG DẪN TỰ ĐÁNH GIÁ' in q_block:
            q_block = q_block.split('## ⚖️ HƯỚNG DẪN TỰ ĐÁNH GIÁ')[0]
        q_block = q_block.strip().rstrip('-').strip()
        pts_match = re.search(r'Thang điểm:\s*(\d+)\s*Điểm', q_block)
        points = int(pts_match.group(1)) if pts_match else (30 if i == 0 else 35)
        questions.append({
            'content': q_block,
            'type': 'TEXT',
            'points': points
        })
    return questions

def main():
    print("================================================================")
    print("BẮT ĐẦU ĐẨY BÀI ĐỌC VÀ CÂU HỎI BÀI ĐỌC CHO 8 LESSON MÔN SSK103")
    print("================================================================")
    
    # 1. Fetch current outline to get lesson IDs
    res = call_mcp('lms_get_course_outline', {'courseId': COURSE_ID})
    otext = res.get('result', {}).get('content', [{}])[0].get('text', '')
    odata = json.loads(otext) if otext else {}
    
    lesson_id_lookup = {}
    for s_idx, s in enumerate(odata.get('sessions', []), 1):
        s_num_str = f"{s_idx:02d}"
        for l_idx, l in enumerate(s.get('lessons', []), 1):
            l_num_str = f"{l_idx:02d}"
            key = f"S{s_num_str}_L{l_num_str}"
            lesson_id_lookup[key] = {
                'id': l.get('id'),
                'name': l.get('name'),
                'session_name': s.get('name')
            }
            
    print(f"Đã tìm thấy {len(lesson_id_lookup)} bài học trên LMS:")
    for k, v in lesson_id_lookup.items():
        print(f"  - {k}: {v['name']} (ID: {v['id']})")
        
    # 2. Iterate and upload reading + questions
    success_count = 0
    for item in LESSONS_MAP:
        key = f"S{item['snum']}_L{item['lnum']}"
        l_info = lesson_id_lookup.get(key)
        if not l_info:
            print(f"❌ Không tìm thấy lessonId cho {key}")
            continue
            
        lid = l_info['id']
        rpath = os.path.join(BASE_DIR, item['sdir'], 'Bai_Doc', item['rfile'])
        epath = os.path.join(BASE_DIR, item['sdir'], 'Bai_Doc', item['efile'])
        
        if not os.path.exists(rpath):
            print(f"❌ Không tìm thấy file bài đọc: {rpath}")
            continue
        if not os.path.exists(epath):
            print(f"❌ Không tìm thấy file câu hỏi bài đọc: {epath}")
            continue
            
        with open(rpath, 'r', encoding='utf-8') as rf:
            r_content = rf.read()
            
        with open(epath, 'r', encoding='utf-8') as ef:
            e_content = ef.read()
            
        questions = parse_essay_questions(e_content)
        
        print(f"\n🚀 Đang đẩy Bài đọc & Câu hỏi cho {key}: {l_info['name']}")
        print(f"   • Độ dài bài đọc: {len(r_content)} ký tự")
        print(f"   • Số câu hỏi bài đọc: {len(questions)} câu ({sum(q['points'] for q in questions)} điểm)")
        
        up_res = call_mcp('lms_set_lesson_reading', {
            'lessonId': lid,
            'content': r_content,
            'format': 'markdown',
            'questions': questions
        })
        
        res_text = up_res.get('result', {}).get('content', [{}])[0].get('text', '')
        print(f"   ✅ Kết quả: {res_text}")
        success_count += 1
        time.sleep(0.8)
        
    print(f"\n🎉 HOÀN TẤT ĐẨY BÀI ĐỌC & CÂU HỎI BÀI ĐỌC CHO {success_count}/8 LESSONS MÔN SSK103!")

if __name__ == "__main__":
    main()
