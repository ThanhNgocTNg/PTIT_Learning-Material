# -*- coding: utf-8 -*-
"""
upload_all_da301_to_lms.py
================================================================================
Kịch bản tự động hóa toàn diện đẩy toàn bộ học liệu DA301 lên hệ thống LMS:
1. Tạo 15 Buổi học (Sessions) chuẩn xác theo Khung chương trình (PM) & Thể loại.
2. Tạo 27 Bài học (Lessons) gồm 18 bài lý thuyết và 9 bài thực hành hướng dẫn.
3. Đồng bộ Bài đọc (Reading) & Câu hỏi tự luận (Essay questions: type=TEXT).
4. Tạo và gắn 18 Bộ đề Lesson Quiz (QLĐT) vào từng bài học.
5. Đẩy 15 Bài thực hành bắt buộc cấp buổi (lms_add_practice) đã làm sạch (bỏ Rubric & nhãn thừa).
6. Đẩy 75 Bài tập về nhà (lms_add_homework) phân cấp độ EASY -> EXCELLENT.
7. Đẩy 15 Đề Entrance Quiz & 15 Ngân hàng Exit Quiz 45 câu/buổi vào kho đề LMS.
8. Thẩm định toàn diện (lms_get_course_outline & lms_check_course).
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import json
import time
import re
import glob
import ssl
import uuid
import openpyxl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding='utf-8')

# CẤU HÌNH HỆ THỐNG
COURSE_ID = "6af53721cb04c964ce4d75f6"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
ADMIN_API = "https://lms-admin.rikkei.edu.vn/api/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

# MÃ LOẠI BUỔI HỌC TRÊN LMS
TYPE_LT = "6a9064fbbc483057c127f64a"        # Lý thuyết
TYPE_TH = "6ab4f9752fbc7e0fab03c9ae"        # THỰC HÀNH
TYPE_THI = "6a890e29a493e63f11a78e67"       # Thi Giữa Môn

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS_BASE = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

def call_mcp(tool_name, arguments, retries=5):
    """Gọi tool MCP qua API Gateway của LMS."""
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    headers = {
        **HEADERS_BASE,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    }
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=headers, method="POST")
            with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
                body = resp.read().decode('utf-8')
                parsed = json.loads(body)
                if "error" in parsed:
                    raise RuntimeError(f"MCP error: {parsed['error']}")
                result = parsed.get("result", {})
                content = result.get("content", [])
                if content and content[0].get("type") == "text":
                    raw_text = content[0].get("text", "")
                    try:
                        return json.loads(raw_text)
                    except:
                        return raw_text
                return result
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_t = attempt * 3
                print(f"   [Rate limit 429] Tạm dừng {wait_t}s...")
                time.sleep(wait_t)
            else:
                if attempt == retries:
                    raise
                time.sleep(1.5 * attempt)
        except Exception as e:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)

def parse_essay_file(filepath):
    """Trích xuất 3 câu hỏi tự luận thành format câu hỏi TEXT của LMS."""
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()

    parts = re.split(r'(?=###\s*Câu\s*\d)', text)
    q_blocks = []
    for idx, p in enumerate(parts[1:], 1):
        if '## HƯỚNG DẪN' in p:
            p = p.split('## HƯỚNG DẪN')[0]
        p = p.strip()
        if p.endswith('---'):
            p = p[:-3].strip()

        title_m = re.match(r'(###\s*Câu\s*\d:[^\n]+)', p)
        q_title = title_m.group(1).strip() if title_m else f"### Câu {idx}"

        q_m = re.search(r'(?:\*\*Câu hỏi:\*\*|Câu hỏi:|\*\*Câu hỏi\*\*)\s*(.+?)(?=(?:\*\*Câu trả lời:\*\*|Câu trả lời:|\*\*Câu trả lời\*\*|Model Answer|\Z))', p, re.DOTALL)
        q_text = q_m.group(1).strip() if q_m else ''

        a_m = re.search(r'(?:\*\*Câu trả lời:\*\*|Câu trả lời:|\*\*Câu trả lời\*\*|Model Answer:)\s*(.+)', p, re.DOTALL)
        a_text = a_m.group(1).strip() if a_m else ''

        q_blocks.append((q_title, q_text, a_text))

    lms_questions = []
    for t, q, a in q_blocks:
        lms_questions.append({
            "type": "TEXT",
            "points": 10.0,
            "content": f"{t}\n\n{q}",
            "options": [{
                "content": a,
                "isCorrect": True
            }]
        })
    return lms_questions

def clean_practical_lab(content):
    """Loại bỏ Rubric và các nhãn thừa theo đúng chỉ đạo của User."""
    # 1. Cắt bỏ hoàn toàn phần Rubric
    parts = re.split(r'\n(?=##\s+.*(?:tiêu chí đánh giá|rubric))', content, flags=re.IGNORECASE)
    cleaned = parts[0].strip()

    # 2. Xóa các chuỗi nhãn thừa như (4 TASKS BẮT BUỘC), (15 phút - 2.5 Điểm)
    cleaned = re.sub(r'##\s*\(\d+\s*TASKS\s*BẮT\s*BUỘC\)', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'\(\d+\s*TASKS\s*BẮT\s*BUỘC\)', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'###\s*\(\d+\s*phút\s*-\s*[\d\.]+\s*Điểm\)', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'\(\d+\s*phút\s*-\s*[\d\.]+\s*Điểm\)', '', cleaned, flags=re.IGNORECASE)
    return cleaned.strip()

def parse_btvn(content, filename):
    """Phân rã tệp BTVN thành các trường của LMS: description, rubric, tutorial."""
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
        elif 'hướng dẫn nộp' in header or 'yêu cầu nộp' in header:
            tutorial = sec.strip()
        else:
            desc_parts.append(sec.strip())

    description = '\n\n'.join(desc_parts)

    diff = 'EASY'
    time_min = 45
    if '_M2_' in filename:
        diff = 'MEDIUM'
        time_min = 45
    elif '_M3_' in filename:
        diff = 'FAIR'
        time_min = 60
    elif '_M4_' in filename:
        diff = 'GOOD'
        time_min = 60
    elif '_M5_' in filename:
        diff = 'EXCELLENT'
        time_min = 60

    return {
        'title': title[:200],
        'description': description,
        'gradingCriteria': rubric or 'Đánh giá theo thang điểm 100 theo đúng chuẩn đầu ra.',
        'tutorial': tutorial or 'Sinh viên hoàn thành bài làm và nộp đúng thời hạn quy định.',
        'difficultyLevel': diff,
        'expectedTime': time_min
    }

def parse_qldt_quiz(filepath):
    """Đọc file trắc nghiệm format QLĐT 4 cột dọc."""
    wb = openpyxl.load_workbook(filepath)
    ws = wb.active
    questions = []
    current_q = None
    for r in range(2, ws.max_row + 1):
        q_name = ws.cell(r, 1).value
        ans_name = ws.cell(r, 3).value
        is_corr = str(ws.cell(r, 4).value).strip().upper() in ['TRUE', '1']

        if q_name and str(q_name).strip():
            if current_q and len(current_q['options']) == 4:
                questions.append(current_q)
            current_q = {
                'content': str(q_name).strip(),
                'type': 'SINGLE_CHOICE',
                'points': 1,
                'options': []
            }

        if current_q and ans_name and str(ans_name).strip():
            current_q['options'].append({
                'content': str(ans_name).strip(),
                'isCorrect': is_corr
            })

    if current_q and len(current_q['options']) == 4:
        questions.append(current_q)
    return questions

def parse_exit_quiz(filepath):
    """Đọc file Exit Quiz format 12 cột phẳng (45 câu/ngân hàng)."""
    wb = openpyxl.load_workbook(filepath)
    ws = wb['Quiz_CuoiGio']
    questions = []
    for r in range(2, ws.max_row + 1):
        q_content = ws.cell(r, 1).value
        if not q_content:
            continue
        ans1 = str(ws.cell(r, 2).value or '')
        ans2 = str(ws.cell(r, 4).value or '')
        ans3 = str(ws.cell(r, 6).value or '')
        ans4 = str(ws.cell(r, 8).value or '')
        correct = int(ws.cell(r, 10).value)

        opts = [
            {'content': ans1, 'isCorrect': correct == 1},
            {'content': ans2, 'isCorrect': correct == 2},
            {'content': ans3, 'isCorrect': correct == 3},
            {'content': ans4, 'isCorrect': correct == 4}
        ]
        questions.append({
            'content': str(q_content).strip(),
            'type': 'SINGLE_CHOICE',
            'points': 1,
            'options': opts
        })
    return questions

def get_existing_quizzes():
    """Lấy danh sách Quiz DA301 đã tạo trên LMS để tránh tạo trùng."""
    quizzes = {}
    url = f"{STAFF_API}/quizzes?search=DA301&limit=200"
    req = urllib.request.Request(url, headers=HEADERS_BASE)
    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            for item in data.get('data', {}).get('items', []):
                quizzes[item.get('title')] = item.get('id')
    except Exception as e:
        print(f"  [Warning] Không thể lấy danh sách quiz: {e}")
    return quizzes

def create_quiz_on_lms(title, questions, existing_quizzes):
    """Tạo bộ đề Quiz trên LMS."""
    if title in existing_quizzes:
        return existing_quizzes[title]

    payload = {
        'title': title,
        'passThreshold': 100,
        'maxAttempts': 3,
        'questions': questions
    }
    url = f"{STAFF_API}/quizzes"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
        headers={**HEADERS_BASE, "Content-Type": "application/json"},
        method='POST'
    )
    for attempt in range(1, 4):
        try:
            with urllib.request.urlopen(req, context=ctx, timeout=45) as resp:
                res_data = json.loads(resp.read().decode('utf-8'))
                quiz_id = res_data.get('data', {}).get('id') or res_data.get('id')
                existing_quizzes[title] = quiz_id
                return quiz_id
        except Exception as e:
            if attempt == 3:
                print(f"  ❌ Lỗi tạo quiz '{title}': {e}")
                return None
            time.sleep(2)

def attach_quiz_to_lesson(lesson_id, quiz_id):
    """Gắn quizId vào Lesson."""
    payload = {"quizId": quiz_id}
    data_bytes = json.dumps(payload).encode('utf-8')
    for endpoint in [f"{STAFF_API}/lessons/{lesson_id}", f"{ADMIN_API}/lessons/{lesson_id}"]:
        try:
            req = urllib.request.Request(
                endpoint,
                data=data_bytes,
                headers={**HEADERS_BASE, "Content-Type": "application/json"},
                method="PUT"
            )
            with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
                return True
        except Exception:
            pass
    return False

# ĐỊNH NGHĨA 15 BUỔI HỌC VÀ BÀI HỌC THEO SYLLABUS
SESSION_CONFIGS = [
    {
        "pos": 1,
        "name": "Session 01 - Thiết kế hệ thống Agentic Data Analytics",
        "typeId": TYPE_LT,
        "desc": "Lesson 1: Kiến trúc Agentic Analytics và các mức độ tự động hóa phân tích dữ liệu. Lesson 2: Chuyển đổi Business Questions thành Analytical Tasks. Lesson 3: Thiết kế Analytics Workflow và chiến lược phối hợp Skills.",
        "is_theory": True,
        "lessons": [
            "Lesson 1: Kiến trúc Agentic Analytics và các mức độ tự động hóa phân tích dữ liệu",
            "Lesson 2: Chuyển đổi Business Questions thành Analytical Tasks",
            "Lesson 3: Thiết kế Analytics Workflow và chiến lược phối hợp Skills"
        ]
    },
    {
        "pos": 2,
        "name": "Session 02 - Thực hành xây dựng Data Quality & Preparation Agent",
        "typeId": TYPE_TH,
        "desc": "Xây dựng Agent tự động đánh giá chất lượng, làm sạch, chuẩn hóa và chuẩn bị dữ liệu.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành xây dựng Data Quality & Preparation Agent"
        ]
    },
    {
        "pos": 3,
        "name": "Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent",
        "typeId": TYPE_LT,
        "desc": "Lesson 1: Thiết kế EDA Workflow và lựa chọn phương pháp phân tích. Lesson 2: Tích hợp thống kê mô tả và phân tích mối quan hệ giữa các biến. Lesson 3: Phát triển Analytics Skills cho phát hiện bất thường và hình thành giả thuyết.",
        "is_theory": True,
        "lessons": [
            "Lesson 1: Thiết kế EDA Workflow và lựa chọn phương pháp phân tích",
            "Lesson 2: Tích hợp thống kê mô tả và phân tích mối quan hệ giữa các biến",
            "Lesson 3: Phát triển Analytics Skills cho phát hiện bất thường và hình thành giả thuyết"
        ]
    },
    {
        "pos": 4,
        "name": "Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent",
        "typeId": TYPE_TH,
        "desc": "Xây dựng Agent tự động EDA, thực hiện phân tích thống kê và hình thành nhận định ban đầu.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành xây dựng EDA & Statistical Analysis Agent"
        ]
    },
    {
        "pos": 5,
        "name": "Session 05 - Advanced Business Analytics & Diagnostic Reasoning",
        "typeId": TYPE_LT,
        "desc": "Lesson 1: Thiết kế KPI Framework và phân tích hiệu suất kinh doanh. Lesson 2: Diagnostic Analytics và phân tích các yếu tố ảnh hưởng. Lesson 3: Phát triển Skills phân tích nguyên nhân và tạo Actionable Insights.",
        "is_theory": True,
        "lessons": [
            "Lesson 1: Thiết kế KPI Framework và phân tích hiệu suất kinh doanh",
            "Lesson 2: Diagnostic Analytics và phân tích các yếu tố ảnh hưởng",
            "Lesson 3: Phát triển Skills phân tích nguyên nhân và tạo Actionable Insights"
        ]
    },
    {
        "pos": 6,
        "name": "Session 06 - Thực hành xây dựng Business Diagnostic Agent",
        "typeId": TYPE_TH,
        "desc": "Xây dựng Agent phân tích hiệu suất, nhận diện biến động và đề xuất giải pháp kinh doanh.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành xây dựng Business Diagnostic Agent"
        ]
    },
    {
        "pos": 7,
        "name": "Session 07 - Advanced Data Integration & Agentic Workflow",
        "typeId": TYPE_LT,
        "desc": "Lesson 1: Thiết kế Data Ingestion Workflow và tích hợp dữ liệu đa nguồn. Lesson 2: Kết hợp MCP, Tools và Skills trong quy trình xử lý dữ liệu. Lesson 3: Giám sát, quản lý lỗi và xử lý ngoại lệ trong Agentic Workflow.",
        "is_theory": True,
        "lessons": [
            "Lesson 1: Thiết kế Data Ingestion Workflow và tích hợp dữ liệu đa nguồn",
            "Lesson 2: Kết hợp MCP, Tools và Skills trong quy trình phân tích dữ liệu",
            "Lesson 3: Xây dựng cơ chế kiểm soát, xử lý lỗi và tự động hóa Data Pipeline"
        ]
    },
    {
        "pos": 8,
        "name": "Session 08 - Kiểm tra giữa môn – Advanced Data Agent",
        "typeId": TYPE_THI,
        "desc": "Kiểm tra thực hành tổng hợp Data Preparation, EDA và Diagnostic Analytics.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Đề thi và hướng dẫn thực hành kiểm tra giữa môn"
        ]
    },
    {
        "pos": 9,
        "name": "Session 09 - Thực hành xây dựng Automated Data Pipeline Agent",
        "typeId": TYPE_TH,
        "desc": "Xây dựng Agent tự động tích hợp, xử lý và cập nhật dữ liệu từ nhiều nguồn.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành xây dựng Automated Data Pipeline Agent"
        ]
    },
    {
        "pos": 10,
        "name": "Session 10 - Tư duy xây dựng Predictive & Decision Support Agent",
        "typeId": TYPE_LT,
        "desc": "Lesson 1: Thiết kế Predictive Analytics Workflow và lựa chọn phương pháp dự báo. Lesson 2: Phân tích kịch bản và mô phỏng các quyết định kinh doanh. Lesson 3: Thiết kế Decision Support Skills và đánh giá chất lượng dự báo.",
        "is_theory": True,
        "lessons": [
            "Lesson 1: Thiết kế Predictive Analytics Workflow và lựa chọn phương pháp dự báo",
            "Lesson 2: Phân tích kịch bản và mô phỏng các quyết định kinh doanh",
            "Lesson 3: Thiết kế Decision Support Skills và đánh giá chất lượng dự báo"
        ]
    },
    {
        "pos": 11,
        "name": "Session 11 - Thực hành xây dựng Predictive Analytics Agent",
        "typeId": TYPE_TH,
        "desc": "Xây dựng Agent dự báo chỉ số kinh doanh và đánh giá các kịch bản ra quyết định.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành xây dựng Predictive Analytics Agent"
        ]
    },
    {
        "pos": 12,
        "name": "Session 12 - Advanced Reporting & Decision Intelligence",
        "typeId": TYPE_LT,
        "desc": "Lesson 1: Thiết kế Automated BI Reporting Workflow. Lesson 2: Data Storytelling và Insight-driven Decision Making. Lesson 3: Đánh giá, giám sát và tối ưu hệ thống Data Analytics Agent.",
        "is_theory": True,
        "lessons": [
            "Lesson 1: Thiết kế Automated BI Reporting Workflow",
            "Lesson 2: Data Storytelling và Insight-driven Decision Making",
            "Lesson 3: Đánh giá, giám sát và tối ưu hệ thống Data Analytics Agent"
        ]
    },
    {
        "pos": 13,
        "name": "Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent",
        "typeId": TYPE_TH,
        "desc": "Xây dựng Agent tự động hóa quy trình phân tích và lập báo cáo quản trị doanh nghiệp.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành xây dựng Autonomous Business Intelligence Agent"
        ]
    },
    {
        "pos": 14,
        "name": "Session 14 - Thực hành phát triển Advanced Data Analytics Agent MVP",
        "typeId": TYPE_TH,
        "desc": "Phát triển và hoàn thiện hệ thống Data Analytics Agent giải quyết một bài toán dữ liệu doanh nghiệp.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành phát triển Advanced Data Analytics Agent MVP"
        ]
    },
    {
        "pos": 15,
        "name": "Session 15 - Thực hành tổng hợp",
        "typeId": TYPE_TH,
        "desc": "Demo hệ thống Data Analytics Agent, kiến trúc, Skills, Analytical Workflow và hiệu quả nghiệp vụ.",
        "is_theory": False,
        "lessons": [
            "Lesson 1: Hướng dẫn thực hành tổng hợp & Demo đồ án phân tích dữ liệu AI Agent"
        ]
    }
]

def main():
    print("=" * 80)
    print("🚀 BẮT ĐẦU QUY TRÌNH ĐẨY HỌC LIỆU MÔN DA301 LÊN HỆ THỐNG LMS")
    print("=" * 80)

    # 1. LẤY CẤU TRÚC HIỆN CÓ TRÊN LMS
    print("\n[BƯỚC 1] Lấy cấu trúc khóa học hiện tại trên LMS...")
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    existing_sessions = {s["position"]: s for s in outline.get("sessions", [])}
    print(f" -> Đã có {len(existing_sessions)}/15 Sessions trên LMS.")

    session_id_map = {}
    lesson_id_map = {}

    for pos, s in existing_sessions.items():
        session_id_map[pos] = s["id"]
        for l in s.get("lessons", []):
            lesson_id_map[(pos, l["name"])] = l["id"]

    # 2. TẠO CÁC SESSION CÒN THIẾU
    print("\n[BƯỚC 2] Rà soát và tạo đầy đủ 15 Sessions...")
    for cfg in SESSION_CONFIGS:
        pos = cfg["pos"]
        name = cfg["name"]
        desc = cfg["desc"]
        type_id = cfg["typeId"]

        if pos in session_id_map:
            print(f" -> Session {pos:02d}: Đã tồn tại (ID: {session_id_map[pos]})")
        else:
            print(f" -> Session {pos:02d}: Đang tạo mới '{name}'...")
            res = call_mcp("lms_create_session", {
                "courseId": COURSE_ID,
                "name": name,
                "description": desc,
                "position": pos,
                "typeId": type_id
            })
            s_id = res.get("id") or res.get("sessionId")
            session_id_map[pos] = s_id
            print(f"    ✅ Tạo thành công Session {pos:02d} ID: {s_id}")
            time.sleep(0.5)

    # Cập nhật lại outline sau khi tạo sessions
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    for s in outline.get("sessions", []):
        pos = s["position"]
        session_id_map[pos] = s["id"]
        for l in s.get("lessons", []):
            lesson_id_map[(pos, l["name"])] = l["id"]

    # 3. TẠO CÁC LESSON CHO TỪNG SESSION
    print("\n[BƯỚC 3] Rà soát và tạo đầy đủ 27 Lessons...")
    for cfg in SESSION_CONFIGS:
        pos = cfg["pos"]
        s_id = session_id_map[pos]
        for l_name in cfg["lessons"]:
            if (pos, l_name) in lesson_id_map:
                pass
            else:
                print(f" -> Tạo Lesson: S{pos:02d} - '{l_name}'...")
                res_l = call_mcp("lms_create_lesson", {
                    "sessionId": s_id,
                    "name": l_name
                })
                l_id = res_l.get("id")
                lesson_id_map[(pos, l_name)] = l_id
                print(f"    ✅ Tạo thành công Lesson ID: {l_id}")
                time.sleep(0.4)

    # 4. ĐỒNG BỘ BÀI ĐỌC & CÂU HỎI ESSAY (TEXT) VÀ BÀI THỰC HÀNH CẤP BÀI HỌC
    print("\n[BƯỚC 4] Đồng bộ Bài đọc & Câu hỏi Essay (type: TEXT) vào từng bài học...")
    disk_sessions = sorted([d for d in os.listdir(BASE_COURSE_DIR) if os.path.isdir(os.path.join(BASE_COURSE_DIR, d)) and d.startswith("Session")])

    for cfg in SESSION_CONFIGS:
        pos = cfg["pos"]
        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder)
        is_theory = cfg["is_theory"]

        if is_theory:
            # 3 Lessons lý thuyết
            for l_idx, l_name in enumerate(cfg["lessons"], 1):
                l_id = lesson_id_map.get((pos, l_name))
                r_file = os.path.join(s_dir, f"DA301_S{pos:02d}_L{l_idx:02d}_Reading.md")
                e_file = os.path.join(s_dir, f"DA301_S{pos:02d}_L{l_idx:02d}_Essay.md")

                with open(r_file, 'r', encoding='utf-8') as fp:
                    r_content = fp.read()
                essay_questions = parse_essay_file(e_file)

                print(f" -> Cập nhật Reading & 3 Essay S{pos:02d}_L{l_idx:02d} (Lesson ID: {l_id})...")
                res_r = call_mcp("lms_set_lesson_reading", {
                    "lessonId": l_id,
                    "content": r_content,
                    "format": "markdown",
                    "questions": essay_questions
                })
                time.sleep(0.4)
        else:
            # 1 Lesson thực hành
            l_name = cfg["lessons"][0]
            l_id = lesson_id_map.get((pos, l_name))
            p_file = os.path.join(s_dir, f"DA301_S{pos:02d}_Practical_Lab.md")
            with open(p_file, 'r', encoding='utf-8') as fp:
                p_content = clean_practical_lab(fp.read())

            print(f" -> Cập nhật Hướng dẫn Thực hành S{pos:02d}_L01 (Lesson ID: {l_id})...")
            res_r = call_mcp("lms_set_lesson_reading", {
                "lessonId": l_id,
                "content": p_content,
                "format": "markdown",
                "questions": []
            })
            time.sleep(0.4)

    # 5. TẠO VÀ GẮN 18 BỘ ĐỀ LESSON QUIZ
    print("\n[BƯỚC 5] Đẩy 18 Bộ đề Lesson Quiz và gán vào bài học...")
    existing_quizzes = get_existing_quizzes()
    print(f" -> Quizzes hiện có trên LMS: {len(existing_quizzes)}")

    for cfg in SESSION_CONFIGS:
        if not cfg["is_theory"]:
            continue
        pos = cfg["pos"]
        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder)

        for l_idx, l_name in enumerate(cfg["lessons"], 1):
            l_id = lesson_id_map.get((pos, l_name))
            q_file = os.path.join(s_dir, f"DA301_S{pos:02d}_L{l_idx:02d}_Quiz.xlsx")
            q_title = f"[DA301] S{pos:02d}_L{l_idx:02d} - Lesson Quiz"

            questions = parse_qldt_quiz(q_file)
            quiz_id = create_quiz_on_lms(q_title, questions, existing_quizzes)
            if quiz_id and l_id:
                attach_quiz_to_lesson(l_id, quiz_id)
                print(f"    ✅ Lesson S{pos:02d}_L{l_idx:02d}: Đã gắn Quiz ID {quiz_id}")
            time.sleep(0.3)

    # 6. ĐẨY 15 BÀI THỰC HÀNH CẤP BUỔI (lms_add_practice)
    print("\n[BƯỚC 6] Đẩy 15 Bài thực hành bắt buộc cấp buổi (lms_add_practice)...")
    # Lấy lại outline để kiểm tra practice đã tồn tại chưa
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    session_practices = {}
    session_homeworks = {}
    for s in outline.get("sessions", []):
        session_practices[s["position"]] = [p.get("title", "").strip().lower() for p in s.get("practices", [])]
        session_homeworks[s["position"]] = [h.get("title", "").strip().lower() for h in s.get("homeworks", [])]

    for cfg in SESSION_CONFIGS:
        pos = cfg["pos"]
        s_id = session_id_map[pos]
        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder)

        p_file = os.path.join(s_dir, f"DA301_S{pos:02d}_Practical_Lab.md")
        pr_title = f"Bài tập thực hành: {cfg['name'].split('-')[-1].strip()}"
        existing_prs = session_practices.get(pos, [])

        if any(pr_title.lower() in p or p in pr_title.lower() for p in existing_prs):
            print(f" -> Session {pos:02d}: Bài thực hành đã tồn tại, bỏ qua.")
        else:
            with open(p_file, 'r', encoding='utf-8') as fp:
                p_content = clean_practical_lab(fp.read())

            print(f" -> Session {pos:02d}: Đang đẩy Bài thực hành '{pr_title}'...")
            res_p = call_mcp("lms_add_practice", {
                "sessionId": s_id,
                "title": pr_title,
                "content": p_content,
                "format": "markdown",
                "submissionType": "LINK",
                "isRequired": True
            })
            print(f"    ✅ Đã đẩy Bài thực hành thành công!")
            time.sleep(0.5)

    # 7. ĐẨY 75 BÀI TẬP VỀ NHÀ (lms_add_homework)
    print("\n[BƯỚC 7] Đẩy 75 Bài tập về nhà (BTVN LMS - 5 bài/buổi)...")
    total_hw_uploaded = 0
    for cfg in SESSION_CONFIGS:
        pos = cfg["pos"]
        s_id = session_id_map[pos]
        s_folder = disk_sessions[pos - 1]
        btvn_dir = os.path.join(BASE_COURSE_DIR, s_folder, "BTVN")
        existing_hws = session_homeworks.get(pos, [])

        btvn_files = sorted(os.listdir(btvn_dir))
        print(f"\n📂 [Session {pos:02d}] Rà soát {len(btvn_files)} file BTVN...")

        for bf in btvn_files:
            if not bf.endswith(".md"):
                continue
            bf_path = os.path.join(btvn_dir, bf)
            with open(bf_path, 'r', encoding='utf-8') as fp:
                hw_raw = fp.read()

            hw_info = parse_btvn(hw_raw, bf)
            hw_title = hw_info["title"]

            # Kiểm tra xem bài đã tồn tại trên LMS chưa
            if any(hw_title[:30].lower() in h for h in existing_hws):
                print(f"   ⏭️ Bỏ qua (Đã có trên LMS): {bf} -> {hw_title[:50]}")
                continue

            print(f"   📤 Đẩy BTVN: {bf} [{hw_info['difficultyLevel']}] -> '{hw_title[:50]}'...")
            res_hw = call_mcp("lms_add_homework", {
                "sessionId": s_id,
                "title": hw_title,
                "description": hw_info["description"],
                "gradingCriteria": hw_info["gradingCriteria"],
                "tutorial": hw_info["tutorial"],
                "expectedTime": hw_info["expectedTime"],
                "difficultyLevel": hw_info["difficultyLevel"],
                "format": "markdown"
            })
            total_hw_uploaded += 1
            time.sleep(0.4)

    # 8. ĐẨY 15 BỘ ENTRANCE QUIZ & 15 NGÂN HÀNG EXIT QUIZ 45 CÂU
    print("\n[BƯỚC 8] Đẩy 15 Đề Entrance Quiz & 15 Ngân hàng Exit Quiz 45 câu vào kho đề LMS...")
    for cfg in SESSION_CONFIGS:
        pos = cfg["pos"]
        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder)

        # Entrance Quiz
        ent_file = os.path.join(s_dir, f"DA301_S{pos:02d}_Entrance_Quiz.xlsx")
        ent_title = f"[DA301] Session {pos:02d} - Entrance Quiz"
        if ent_title not in existing_quizzes:
            ent_questions = parse_qldt_quiz(ent_file)
            q_id = create_quiz_on_lms(ent_title, ent_questions, existing_quizzes)
            print(f" -> Session {pos:02d} Entrance Quiz: Tạo thành công ID {q_id} ({len(ent_questions)} câu)")
            time.sleep(0.3)

        # Exit Quiz (Ngân hàng 45 câu)
        exit_file = os.path.join(s_dir, f"DA301_S{pos:02d}_Exit_Quiz.xlsx")
        exit_title = f"[DA301] Session {pos:02d} - Exit Quiz (Ngân hàng 45 câu)"
        if exit_title not in existing_quizzes:
            exit_questions = parse_exit_quiz(exit_file)
            q_id = create_quiz_on_lms(exit_title, exit_questions, existing_quizzes)
            print(f" -> Session {pos:02d} Exit Quiz: Tạo thành công ID {q_id} ({len(exit_questions)} câu)")
            time.sleep(0.3)

    # 9. KIỂM TRA VÀ THẨM ĐỊNH TOÀN DIỆN HỌC LIỆU TRÊN LMS
    print("\n" + "=" * 80)
    print("🔍 [BƯỚC 9] KIỂM TOÁN VÀ ĐỐI CHIẾU TOÀN DIỆN HỌC LIỆU TRÊN LMS")
    print("=" * 80)

    final_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    total_sessions = len(final_outline.get("sessions", []))
    total_lessons = sum(len(s.get("lessons", [])) for s in final_outline.get("sessions", []))
    total_practices = sum(len(s.get("practices", [])) for s in final_outline.get("sessions", []))
    total_homeworks = sum(len(s.get("homeworks", [])) for s in final_outline.get("sessions", []))

    print(f"Tổng số Buổi học (Sessions) trên LMS : {total_sessions}/15")
    print(f"Tổng số Bài học (Lessons) trên LMS   : {total_lessons}/27")
    print(f"Tổng số Bài thực hành cấp buổi       : {total_practices}/15")
    print(f"Tổng số Bài tập về nhà (BTVN LMS)    : {total_homeworks}/75")

    # Kiểm tra bằng lms_check_course
    check_res = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    print("\nKết quả lms_check_course:")
    errors = check_res.get("errors", [])
    warnings = check_res.get("warnings", [])

    print(f" - Lỗi nghiêm trọng (Errors) : {len(errors)}")
    for e in errors:
        print(f"   ❌ {e.get('code')}: {e.get('message')}")

    print(f" - Cảnh báo (Warnings)      : {len(warnings)}")
    for w in warnings:
        print(f"   ⚠️ {w.get('code')}: {w.get('message')}")

    if not errors:
        print("\n🟢 KHÓA HỌC DA301 ĐÃ ĐƯỢC ĐỒNG BỘ LÊN LMS HOÀN TOÀN HỢP LỆ VÀ 0 LỖI!")
    else:
        print("\n🔴 CÒN LỖI CẦN XỬ LÝ TRÊN LMS!")

if __name__ == "__main__":
    main()

