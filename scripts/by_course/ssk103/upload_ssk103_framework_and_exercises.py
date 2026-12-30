# -*- coding: utf-8 -*-
"""
Script to create the complete SSK103 course framework (Sessions and Lessons)
and upload all Practical Labs (BTTH) and Homework Suites (BTVN)
to course SSK103 (courseId: 6aad0fc1f00919310d3f19cb) on LMS via MCP API.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import urllib.request
import json
import ssl
import sys
import os
import time

sys.stdout.reconfigure(encoding='utf-8')

TOKEN = os.environ.get("LMS_TOKEN", "")
URL = 'https://lmsapi.rikkeiedu.com/v1/mcp'
COURSE_ID = '6aad0fc1f00919310d3f19cb'
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SSK103 - Tư duy phân tích")

SESSIONS = [
    {
        "num": "01",
        "dir": "Session 01 - Tổng quan về tư duy phân tích",
        "name": "Session 01 - Tổng quan về tư duy phân tích",
        "desc": "Tổng quan về tư duy phân tích, chuyển đổi từ tư duy cảm tính sang tư duy phân tích có cấu trúc, phân biệt Hiện tượng - Vấn đề - Nguyên nhân, áp dụng 5W1H và thiết lập Problem Statement chuẩn mực.",
        "lessons": [
            "Lesson 1: Tư duy phân tích và vai trò trong học tập, công việc và ra quyết định",
            "Lesson 2: Nhận diện vấn đề và làm rõ vấn đề"
        ]
    },
    {
        "num": "02",
        "dir": "Session 02 - Phân tích vấn đề và phương pháp khai thác nguyên nhân gốc rễ",
        "name": "Session 02 - Phân tích vấn đề và phương pháp khai thác nguyên nhân gốc rễ",
        "desc": "Phân rã vấn đề theo nguyên tắc MECE, xây dựng Cây vấn đề (Issue Tree), kiểm định giả thuyết và ứng dụng phương pháp 5 Whys để xác định nguyên nhân gốc rễ (Root Cause).",
        "lessons": [
            "Lesson 1: Phân rã vấn đề thành các thành phần và xác định mối quan hệ giữa các yếu tố",
            "Lesson 2: Phân tích nguyên nhân và tìm nguyên nhân gốc (root cause)"
        ]
    },
    {
        "num": "03",
        "dir": "Session 03 - Phân tích thông tin, bằng chứng và lập luận",
        "name": "Session 03 - Phân tích thông tin, bằng chứng và lập luận",
        "desc": "Phân biệt Sự thật - Dữ liệu - Giả định - Kết luận, bóc tách tiền đề ngầm định, xây dựng Ma trận bằng chứng (Evidence Matrix) và cấu trúc lập luận theo mô hình CER/Toulmin.",
        "lessons": [
            "Lesson 1: Phân biệt dữ kiện, thông tin, giả định và kết luận",
            "Lesson 2: Đánh giá bằng chứng và xây dựng lập luận"
        ]
    },
    {
        "num": "04",
        "dir": "Session 04 - Tổng hợp kết quả phân tích và ra quyết định",
        "name": "Session 04 - Tổng hợp kết quả phân tích và ra quyết định",
        "desc": "Tổng hợp kết quả phân tích vào Problem-Solving Canvas, thiết kế 2-3 phương án chiến lược độc lập (Rule of Three), xây dựng Lưu đồ quy trình (Flowchart), áp dụng Ma trận Quyết định có trọng số (MCDA), kiểm tra độ nhạy và thiết lập Kế hoạch dự phòng có ngưỡng kích hoạt Trigger Point.",
        "lessons": [
            "Lesson 1: Tổng hợp kết quả phân tích và xây dựng phương án giải quyết vấn đề",
            "Lesson 2: Đánh giá phương án và ra quyết định"
        ]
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
            with urllib.request.urlopen(req, timeout=35, context=ctx) as resp:
                res = json.loads(resp.read().decode('utf-8'))
                return res
        except Exception as e:
            print(f"  [Attempt {attempt+1}/{retries}] Error calling {method}: {e}")
            if attempt < retries - 1:
                time.sleep(2)
            else:
                raise e

def upload_session(cfg):
    num = cfg["num"]
    name = cfg["name"]
    desc = cfg["desc"]
    lessons = cfg["lessons"]
    
    print(f"\n=======================================================")
    print(f"🚀 TẠO VÀ ĐẨY HỌC LIỆU: {name}")
    print(f"=======================================================")
    
    # 1. Create Session
    res_session = call_mcp('lms_create_session', {
        'courseId': COURSE_ID,
        'name': name,
        'position': int(num),
        'description': desc
    })
    session_text = res_session.get('result', {}).get('content', [{}])[0].get('text', '')
    session_data = json.loads(session_text) if session_text else {}
    session_id = session_data.get('id') or session_data.get('sessionId')
    print(f"✅ Đã tạo Buổi học trên LMS: {name} (ID: {session_id})")
    time.sleep(0.6)
    
    # 2. Create Lessons
    if lessons:
        print(f"📖 Đang tạo {len(lessons)} bài học...")
        for l_name in lessons:
            res_l = call_mcp('lms_create_lesson', {
                'sessionId': session_id,
                'name': l_name
            })
            print(f"  - Bài học: '{l_name}' đã tạo.")
            time.sleep(0.5)
    
    # 3. Add Practical Lab (BTTH)
    session_dir = os.path.join(BASE_DIR, cfg["dir"])
    lab_path = os.path.join(session_dir, "BTTH", f"SSK103_S{num}_Practical_Lab.md")
    if os.path.exists(lab_path):
        with open(lab_path, 'r', encoding='utf-8') as f:
            lab_content = f.read()
        res_pr = call_mcp('lms_add_practice', {
            'sessionId': session_id,
            'title': f"Bài tập thực hành tại lớp - Session {num}: {name.split(' - ')[-1]}",
            'content': lab_content,
            'format': 'markdown',
            'submissionType': 'LINK',
            'isRequired': True
        })
        print(f"🧪 Đã đẩy Bài tập Thực hành (BTTH): {len(lab_content)} ký tự.")
    else:
        print(f"⚠️ Không tìm thấy file BTTH: {lab_path}")
    time.sleep(0.6)
    
    # 4. Add Homework (BTVN)
    hw_path = os.path.join(session_dir, "BTVN", f"SSK103_S{num}_Homework.md")
    if os.path.exists(hw_path):
        with open(hw_path, 'r', encoding='utf-8') as f:
            hw_content = f.read()
        
        # Split into description, rubric, tutorial
        p1 = hw_content.split('## ⚖️ 4. RUBRIC CHẤM ĐIỂM CHI TIẾT (DẠNG TEXT THUẦN)')
        hw_desc = p1[0].strip()
        rest = p1[1] if len(p1) > 1 else ""
        
        rubric = ""
        tut = ""
        if rest:
            if '## 💡 5. HƯỚNG DẪN GIẢI MẪU (MODEL GUIDELINES)' in rest:
                p2 = rest.split('## 💡 5. HƯỚNG DẪN GIẢI MẪU (MODEL GUIDELINES)')
                rubric = "## 4. RUBRIC CHẤM ĐIỂM CHI TIẾT\n" + p2[0].strip()
                tut = "## 5. HƯỚNG DẪN GIẢI MẪU & NỘP BÀI\n" + p2[1].strip()
            else:
                rubric = "## 4. RUBRIC CHẤM ĐIỂM CHI TIẾT\n" + rest.strip()
        
        res_hw = call_mcp('lms_add_homework', {
            'sessionId': session_id,
            'title': f"Bài tập về nhà - Session {num}: {name.split(' - ')[-1]}",
            'description': hw_desc,
            'gradingCriteria': rubric if rubric else "Đánh giá theo thang điểm 100",
            'tutorial': tut if tut else "Hoàn thành bài tập theo hướng dẫn và nộp link Google Docs",
            'expectedTime': 120,
            'difficultyLevel': 'GOOD',
            'format': 'markdown'
        })
        print(f"🏠 Đã đẩy Bài tập Về nhà (BTVN): {len(hw_content)} ký tự.")
    else:
        print(f"⚠️ Không tìm thấy file BTVN: {hw_path}")
    time.sleep(0.8)

def main():
    print("================================================================")
    print("KHỞI CHẠY TẠO KHUNG VÀ ĐẨY BTTH, BTVN CHO MÔN SSK103 LÊN LMS")
    print("Môn học: SSK103 - Tư duy phân tích")
    print("Course ID:", COURSE_ID)
    print("================================================================")
    
    # Check current outline first
    outline_res = call_mcp('lms_get_course_outline', {'courseId': COURSE_ID})
    outline_text = outline_res.get('result', {}).get('content', [{}])[0].get('text', '')
    outline_data = json.loads(outline_text) if outline_text else {}
    existing_sessions = outline_data.get('sessions', [])
    print(f"Số lượng buổi học hiện tại trên LMS: {len(existing_sessions)}")
    
    if len(existing_sessions) > 0:
        print("⚠️ CẢNH BÁO: Môn học đã có buổi học trên LMS. Kiểm tra danh sách:")
        for s in existing_sessions:
            print(f"  - {s.get('name')} (ID: {s.get('id')})")
        print("Dừng để tránh tạo trùng.")
        return
    
    for cfg in SESSIONS:
        upload_session(cfg)
        time.sleep(0.5)
    
    print("\n========================================================")
    print("KIỂM TRA LẠI KHUNG MÔN HỌC SAU KHI TẠO XONG:")
    print("========================================================")
    final_res = call_mcp('lms_get_course_outline', {'courseId': COURSE_ID})
    final_text = final_res.get('result', {}).get('content', [{}])[0].get('text', '')
    final_data = json.loads(final_text) if final_text else {}
    final_sessions = final_data.get('sessions', [])
    print(f"Tổng số buổi học đã tạo: {len(final_sessions)}")
    for s in final_sessions:
        print(f"\n📌 {s.get('name')} (ID: {s.get('id')})")
        print(f"   - Bài học ({len(s.get('lessons', []))}):")
        for l in s.get('lessons', []):
            print(f"     • {l.get('name')} (ID: {l.get('id')})")
        print(f"   - Thực hành ({len(s.get('practices', []))}):")
        for p in s.get('practices', []):
            print(f"     • {p.get('title')} (ID: {p.get('id')})")
        print(f"   - BTVN ({len(s.get('homeworks', []))}):")
        for h in s.get('homeworks', []):
            print(f"     • {h.get('title')} (ID: {h.get('id')})")
    
    print("\n🎉 HOÀN TẤT 100% QUÁ TRÌNH TẠO KHUNG VÀ ĐẨY BTTH, BTVN LÊN LMS!")

if __name__ == "__main__":
    main()
