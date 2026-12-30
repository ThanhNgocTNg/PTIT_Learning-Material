# -*- coding: utf-8 -*-
r"""
upload_all_mkt101_to_lms.py
================================================================================
Đồng bộ toàn diện 100% học liệu môn MKT101 - Digital Marketing (QTKD K26,
Syllabus Ver 2, Course ID: 6aad0997f00919310d3f12a2) lên hệ thống LMS:
1. Chuẩn hóa tên bài học Lý thuyết theo Syllabus Ver 2 (S01, S03, S05, S09, S11)
   và khởi tạo Bài đọc hướng dẫn (Lesson 1) cho 7 buổi Thực hành / Đánh giá
   (S02, S04, S06, S07, S08, S10, S12) để triệt tiêu lỗi SESSION_NO_LESSON.
2. Đẩy 12 Bài đọc lý thuyết kèm 36 Câu hỏi Essay (type=TEXT, points=10.0) +
   8 Tài liệu đọc / Handout / SOP / Rubric vào 20 bài học (lms_set_lesson_reading).
3. Đẩy 12 Bộ đề Lesson Quiz (16 cột phẳng, 5 câu/bài = 60 câu) và gắn vào 12 bài
   lý thuyết + Đẩy 12 Ngân hàng Exit Quiz (14 cột phẳng, 45 câu/buổi = 540 câu)
   lên kho đề LMS.
4. Làm sạch (cắt bỏ Rubric & nhãn điểm/tasks thừa) và đẩy đủ 12 Bài thực hành
   tại lớp (lms_add_practice / lms_update_practice, isRequired=False).
5. Đẩy đủ 180 Bài tập về nhà (lms_add_homework / lms_update_homework: 12 buổi x
   15 bài, phân tầng EASY, FAIR, MEDIUM, GOOD, EXCELLENT, 0 bảng trong Rubric).
6. Đối soát trực tiếp bằng lms_get_course_outline & lms_check_course.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import json
import time
import glob
import ssl
import openpyxl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding="utf-8")

COURSE_ID = "6aad0997f00919310d3f12a2"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MKT101 - Digital Marketing")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS_BASE = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
}


def call_mcp(tool_name: str, arguments: dict, retries: int = 5):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {
        **HEADERS_BASE,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=headers, method="POST")
            with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
                body = resp.read().decode("utf-8")
                parsed = json.loads(body)
                if "error" in parsed:
                    raise RuntimeError(f"MCP error on {tool_name}: {parsed['error']}")
                result = parsed.get("result", {})
                if result.get("isError"):
                    raise RuntimeError(f"MCP tool error on {tool_name}: {result}")
                content = result.get("content", [])
                if content and content[0].get("type") == "text":
                    raw_text = content[0].get("text", "")
                    try:
                        return json.loads(raw_text)
                    except Exception:
                        return raw_text
                return result
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_t = attempt * 3
                print(f"   [429 Rate Limit] Chờ {wait_t}s...", flush=True)
                time.sleep(wait_t)
            else:
                if attempt == retries:
                    raise
                time.sleep(1.5 * attempt)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)


def staff_put(rel_url: str, payload: dict, retries: int = 4):
    url = f"{STAFF_API}/{rel_url.lstrip('/')}"
    data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {**HEADERS_BASE, "Content-Type": "application/json"}
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, data=data_bytes, headers=headers, method="PUT")
            with urllib.request.urlopen(req, context=ctx, timeout=45) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(attempt * 3)
            elif attempt == retries:
                err_body = e.read().decode("utf-8", errors="replace")
                raise RuntimeError(f"PUT {url} failed HTTP {e.code}: {err_body}")
            else:
                time.sleep(1.5 * attempt)


def staff_post(rel_url: str, payload: dict, retries: int = 4):
    url = f"{STAFF_API}/{rel_url.lstrip('/')}"
    data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {**HEADERS_BASE, "Content-Type": "application/json"}
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, data=data_bytes, headers=headers, method="POST")
            with urllib.request.urlopen(req, context=ctx, timeout=45) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(attempt * 3)
            elif attempt == retries:
                err_body = e.read().decode("utf-8", errors="replace")
                raise RuntimeError(f"POST {url} failed HTTP {e.code}: {err_body}")
            else:
                time.sleep(1.5 * attempt)


def get_existing_mkt101_quizzes() -> dict:
    url = f"{STAFF_API}/quizzes?search=MKT101&limit=200"
    req = urllib.request.Request(url, headers=HEADERS_BASE, method="GET")
    quizzes = {}
    with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        items = data.get("data", {}).get("items", []) or data.get("items", []) or []
        for it in items:
            quizzes[it.get("title")] = it.get("id")
    return quizzes


def parse_essay_file(filepath: str) -> list:
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    # Strip <details>/<summary> wrapper tags while preserving answer text
    text = re.sub(r"</?details>", "", text, flags=re.I)
    text = re.sub(r"<summary>.*?</summary>", "", text, flags=re.I | re.S)
    parts = re.split(r"(?=^###\s*Câu\s*\d+)", text, flags=re.M)
    lms_questions = []
    for p in parts:
        p = p.strip()
        if not p.startswith("### Câu"):
            continue
        title_m = re.match(r"(###\s*Câu\s*\d+:[^\n]+)", p)
        q_title = title_m.group(1).strip() if title_m else "### Câu hỏi"
        q_m = re.search(r"\*\*Câu hỏi:\*\*\s*(.+?)(?=\*\*Câu trả lời:\*\*|\Z)", p, re.S)
        q_text = q_m.group(1).strip() if q_m else ""
        a_m = re.search(r"\*\*Câu trả lời:\*\*\s*(.+?)(?=\n---|\Z)", p, re.S)
        a_text = a_m.group(1).strip() if a_m else ""
        lms_questions.append({
            "type": "TEXT",
            "points": 10.0,
            "content": f"{q_title}\n\n{q_text}",
            "options": [{"content": a_text, "isCorrect": True}],
        })
    assert len(lms_questions) == 3, f"Expected 3 essay questions in {filepath}, got {len(lms_questions)}"
    return lms_questions


def clean_practical_lab(raw_md: str) -> str:
    """
    Per AGENTS.md Section 3:
    - Strip Rubric section completely when pushing to LMS
    - Strip redundant labels like (4 TASKS BẮT BUỘC), (15 phút - 2.5 Điểm), (2.5 điểm)
    - Preserve data disclaimer at bottom if present
    """
    disclaimer_m = re.search(r"(\*Ghi chú:.*?\*)\s*$", raw_md.strip(), flags=re.S)
    parts = re.split(r"\n(?=##\s+.*(?:tiêu chí đánh giá|rubric))", raw_md, flags=re.I)
    cleaned = parts[0].strip()
    cleaned = re.sub(r"\(\s*\d+\s*Tasks?\s*bắt\s*buộc\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\(\s*\d+\s*phút\s*-\s*[\d\.,]+\s*điểm\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\(\s*[\d\.,]+\s*điểm\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\n---\s*$", "", cleaned).strip()
    if disclaimer_m and disclaimer_m.group(1) not in cleaned:
        cleaned = cleaned + "\n\n---\n" + disclaimer_m.group(1)
    return cleaned


def parse_btvn(content: str, filename: str) -> dict:
    lines = content.strip().splitlines()
    title = lines[0].lstrip("#").strip()

    sections = re.split(r"\n(?=##\s+)", content)
    rubric = ""
    tutorial = ""
    desc_parts = [sections[0]] if sections else [content]

    for sec in sections[1:]:
        header = sec.strip().splitlines()[0].lower()
        if "tiêu chí đánh giá" in header or "rubric" in header:
            rubric = sec.strip()
        elif "yêu cầu sản phẩm" in header or "quy định nộp" in header or "hướng dẫn" in header:
            tutorial = (tutorial + "\n\n" + sec.strip()).strip()
        else:
            desc_parts.append(sec.strip())

    assert "|" not in rubric, f"Forbidden pipe '|' in Rubric of {filename}!"

    if "_M1_" in filename:
        diff, exp_min = "EASY", 40
    elif "_M2_" in filename:
        # M2 in MKT101 = VDNC - FAIR (45 phút)
        diff, exp_min = "FAIR", 45
    elif "_M3_" in filename:
        # M3 in MKT101 = PT - MEDIUM (50 phút)
        diff, exp_min = "MEDIUM", 50
    elif "_M4_" in filename:
        diff, exp_min = "GOOD", 55
    else:
        diff, exp_min = "EXCELLENT", 60

    return {
        "title": title[:200],
        "description": "\n\n".join(desc_parts),
        "gradingCriteria": rubric,
        "tutorial": tutorial,
        "difficultyLevel": diff,
        "expectedTime": exp_min,
        "format": "markdown",
    }


def parse_lesson_quiz(filepath: str) -> list:
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb["Template Import Quiz"]
    questions = []
    for r in range(2, 7):
        q_content = ws.cell(r, 1).value
        if not q_content:
            continue
        ic = str(ws.cell(r, 16).value or "").strip()
        opts = [
            {"content": str(ws.cell(r, 4).value or "").strip(), "isCorrect": ic == "1"},
            {"content": str(ws.cell(r, 5).value or "").strip(), "isCorrect": ic == "2"},
            {"content": str(ws.cell(r, 6).value or "").strip(), "isCorrect": ic == "3"},
            {"content": str(ws.cell(r, 7).value or "").strip(), "isCorrect": ic == "4"},
        ]
        questions.append({
            "content": str(q_content).strip(),
            "type": "SINGLE_CHOICE",
            "points": 1,
            "options": opts,
        })
    assert len(questions) == 5, f"Expected 5 Qs in {filepath}, got {len(questions)}"
    return questions


def parse_exit_quiz(filepath: str) -> list:
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb["Template Import Quiz"]
    questions = []
    for r in range(2, 47):
        q_content = ws.cell(r, 1).value
        if not q_content:
            continue
        ic = str(ws.cell(r, 10).value or "").strip()
        opts = [
            {"content": str(ws.cell(r, 6).value or "").strip(), "isCorrect": ic == "1"},
            {"content": str(ws.cell(r, 7).value or "").strip(), "isCorrect": ic == "2"},
            {"content": str(ws.cell(r, 8).value or "").strip(), "isCorrect": ic == "3"},
            {"content": str(ws.cell(r, 9).value or "").strip(), "isCorrect": ic == "4"},
        ]
        questions.append({
            "content": str(q_content).strip(),
            "type": "SINGLE_CHOICE",
            "points": 1,
            "options": opts,
        })
    assert len(questions) == 45, f"Expected 45 Qs in {filepath}, got {len(questions)}"
    return questions


def upsert_quiz_on_lms(title: str, questions: list, existing_quizzes: dict) -> str:
    if title in existing_quizzes:
        qid = existing_quizzes[title]
        staff_put(f"quizzes/{qid}", {
            "title": title,
            "passThreshold": 80,
            "maxAttempts": 3,
            "questions": questions,
        })
        return qid
    res = staff_post("quizzes", {
        "title": title,
        "passThreshold": 80,
        "maxAttempts": 3,
        "questions": questions,
    })
    qid = res.get("data", {}).get("id") or res.get("id")
    existing_quizzes[title] = qid
    return qid


THEORY_LESSON_TITLES = {
    (1, 1): "Lesson 1: Khái niệm, vai trò và hệ sinh thái Digital Marketing (POEM)",
    (1, 2): "Lesson 2: Hành trình khách hàng số và Điểm chạm (Touchpoint)",
    (3, 1): "Lesson 1: Phân khúc và lựa chọn Khách hàng mục tiêu trên môi trường số",
    (3, 2): "Lesson 2: Nhu cầu, Pain Point và Hành vi tìm kiếm thông tin trực tuyến",
    (5, 1): "Lesson 1: Thiết lập Mục tiêu Digital Marketing theo nguyên tắc SMART",
    (5, 2): "Lesson 2: Đề xuất giá trị (Value Proposition) và Phễu Marketing (TOFU - MOFU - BOFU)",
    (5, 3): "Lesson 3: Định vị thương hiệu số (Digital Positioning)",
    (9, 1): "Lesson 1: Vai trò Website và Tiêu chuẩn trải nghiệm cơ bản",
    (9, 2): "Lesson 2: Ý định tìm kiếm (Search Intent) và SEO On-page cơ bản",
    (9, 3): "Lesson 3: Thiết kế cấu trúc Landing Page định hướng chuyển đổi",
    (9, 4): "Lesson 4: Hướng dẫn kiểm toán SEO On-page và Wireframe Landing Page 5 khối",
    (11, 1): "Lesson 1: Hệ thống chỉ số đo lường cốt lõi trong Digital Marketing",
    (11, 2): "Lesson 2: Đọc dữ liệu cơ bản trên GA4 và Tối ưu theo Phễu",
}

PRACTICE_SESSION_LESSONS = {
    2: (
        "Lesson 1: Hướng dẫn thực hành Digital Marketing Audit (Similarweb & Meta Ad Library)",
        [
            "Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số/BTTH/SOP_01_Similarweb_Market_Research.md",
            r"00_Tai_Lieu_Chung\MKT101_Master_Project_Workbook_Guide.md",
        ],
    ),
    4: (
        "Lesson 1: Xây dựng Chân dung Khách hàng (Persona) và Bản đồ CJM 3 chặng",
        ["Session 04 - Xây dựng Customer Persona và Customer Journey/BTTH/CJM_Template_TheCoffeeHouse.md"],
    ),
    6: (
        "Lesson 1: Lựa chọn Kênh theo Phễu POEM và Cộng hưởng đa kênh (Channel Synergy)",
        ["Session 06 - Xây dựng chiến lược kênh Digital Marketing/BTTH/Handout_Channel_Mix_Attribution.md"],
    ),
    7: (
        "Lesson 1: Chiến lược Trụ cột Nội dung (Content Pillars) và Lịch biên tập 2 tuần",
        ["Session 07 - Xây dựng Content Strategy và Social Media Plan/BTTH/Content_Calendar_ShopeeFood_Template.md"],
    ),
    8: (
        "Lesson 1: Quy chế, Khung Slide 10-12 trang và Tiêu chí Bảo vệ Giữa kỳ",
        [
            "Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)/BTTH/Template_Midterm_Pitching_Slide_Deck.md",
            "Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)/BTTH/Rubric_Midterm_Project_Evaluation.md",
        ],
    ),
    10: (
        "Lesson 1: Thiết kế Kế hoạch Hành động 4 tuần (Action Plan) và Dự toán Ngân sách",
        ["Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)/BTTH/Digital_Marketing_Budget_Benchmark_Template.md"],
    ),
    12: (
        "Lesson 1: Quy chế rà soát 8 Tab Workbook và Tiêu chí Bảo vệ Đồ án Cuối kỳ",
        [
            "Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan/BTTH/Rubric_Final_Project_Defense.md",
            r"00_Tai_Lieu_Chung\MKT101_Digital_Marketing_Glossary.md",
        ],
    ),
}


def main():
    print("=" * 80, flush=True)
    print("BẮT ĐẦU ĐỒNG BỘ TOÀN BỘ HỌC LIỆU MKT101 LÊN HỆ THỐNG LMS", flush=True)
    print("=" * 80, flush=True)

    disk_sessions = sorted(
        d for d in os.listdir(COURSE_DIR)
        if os.path.isdir(os.path.join(COURSE_DIR, d)) and d.startswith("Session ")
    )
    assert len(disk_sessions) == 12, f"Expected 12 disk sessions, got {len(disk_sessions)}"

    # 1. LẤY OUTLINE & CHUẨN HÓA CẤU TRÚC BÀI HỌC (LESSONS)
    print("\n[BƯỚC 1] Tải cấu trúc khóa học và chuẩn hóa danh mục Bài học (Lessons)...", flush=True)
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    lms_sessions = {s["position"]: s for s in outline.get("sessions", [])}
    assert len(lms_sessions) == 12, f"Expected 12 LMS sessions, got {len(lms_sessions)}"

    # Create Lesson 1 for the 7 Practice/Assessment sessions if missing
    for s_pos, (l_title, _) in PRACTICE_SESSION_LESSONS.items():
        s_obj = lms_sessions[s_pos]
        if not s_obj.get("lessons"):
            res_cl = call_mcp("lms_create_lesson", {
                "sessionId": s_obj["id"],
                "name": l_title,
                "position": 1,
            })
            print(f"  + Created Lesson in Session {s_pos:02d}: '{l_title}' -> {res_cl}", flush=True)
            time.sleep(0.25)

    # Refresh outline after creating practice lessons
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    lms_sessions = {s["position"]: s for s in outline.get("sessions", [])}

    lesson_id_map = {}
    for s_pos, s_obj in lms_sessions.items():
        for l_idx, l_obj in enumerate(s_obj.get("lessons", []), 1):
            lesson_id_map[(s_pos, l_idx)] = l_obj["id"]
            target_name = THEORY_LESSON_TITLES.get((s_pos, l_idx))
            if target_name and l_obj["name"] != target_name:
                staff_put(f"lessons/{l_obj['id']}", {"name": target_name})
                print(f"  ~ Renamed S{s_pos:02d}_L{l_idx:02d}: '{target_name}'", flush=True)
                time.sleep(0.2)

    # 2. ĐỒNG BỘ 12 BÀI ĐỌC LÝ THUYẾT + 36 CÂU HỎI ESSAY & 8 TÀI LIỆU ĐỌC THỰC HÀNH
    print("\n[BƯỚC 2] Đồng bộ 12 Bài đọc lý thuyết (+36 câu Essay) & 8 Tài liệu đọc bổ trợ...", flush=True)
    theory_sessions = [1, 3, 5, 9, 11]
    reading_synced = 0

    for s_pos in theory_sessions:
        s_folder = disk_sessions[s_pos - 1]
        bai_doc_dir = os.path.join(COURSE_DIR, s_folder, "Bai_Doc")
        readings = sorted(glob.glob(os.path.join(bai_doc_dir, "*_Reading.md")))
        for l_idx, r_path in enumerate(readings, 1):
            l_id = lesson_id_map[(s_pos, l_idx)]
            e_path = r_path.replace("_Reading.md", "_Essay.md")
            r_content = open(r_path, encoding="utf-8").read()
            essay_qs = parse_essay_file(e_path)
            call_mcp("lms_set_lesson_reading", {
                "lessonId": l_id,
                "content": r_content,
                "format": "markdown",
                "questions": essay_qs,
            })
            reading_synced += 1
            print(f"  + [READING + 3 ESSAYS] S{s_pos:02d}_L{l_idx:02d} -> lessonId={l_id} ({len(r_content):,} chars)", flush=True)
            time.sleep(0.25)

    # Sync Session 09 Lesson 4 (Checklist & 5-Block Wireframe Handout)
    if (9, 4) in lesson_id_map:
        s09_l4_path = os.path.join(COURSE_DIR, disk_sessions[8], "BTTH", "Checklist_Website_SEO_LandingPage_5Blocks.md")
        s09_l4_content = open(s09_l4_path, encoding="utf-8").read()
        call_mcp("lms_set_lesson_reading", {
            "lessonId": lesson_id_map[(9, 4)],
            "content": s09_l4_content,
            "format": "markdown",
            "questions": [],
        })
        reading_synced += 1
        print(f"  + [HANDOUT READING] S09_L04 -> lessonId={lesson_id_map[(9, 4)]}", flush=True)

    # Sync 7 Practice/Assessment Session Readings
    for s_pos, (_, rel_files) in PRACTICE_SESSION_LESSONS.items():
        l_id = lesson_id_map[(s_pos, 1)]
        combined_md = "\n\n---\n\n".join(
            open(os.path.join(COURSE_DIR, rf), encoding="utf-8").read().strip()
            for rf in rel_files
        )
        call_mcp("lms_set_lesson_reading", {
            "lessonId": l_id,
            "content": combined_md,
            "format": "markdown",
            "questions": [],
        })
        reading_synced += 1
        print(f"  + [PRACTICE HANDOUT] S{s_pos:02d}_L01 -> lessonId={l_id} ({len(combined_md):,} chars)", flush=True)
        time.sleep(0.25)

    # 3. ĐỒNG BỘ 12 BỘ LESSON QUIZ (60 CÂU) & 12 NGÂN HÀNG EXIT QUIZ (540 CÂU)
    print("\n[BƯỚC 3] Đồng bộ 12 Lesson Quizzes (60 câu) & 12 Exit Quizzes (540 câu)...", flush=True)
    existing_quizzes = get_existing_mkt101_quizzes()
    lq_synced = 0
    eq_synced = 0

    for s_pos in theory_sessions:
        s_folder = disk_sessions[s_pos - 1]
        quiz_dir = os.path.join(COURSE_DIR, s_folder, "Quiz")
        l_files = sorted(glob.glob(os.path.join(quiz_dir, "*_L0*_Quiz.xlsx")))
        for l_idx, qf in enumerate(l_files, 1):
            q_title = f"[MKT101] S{s_pos:02d}_L{l_idx:02d} - Lesson Quiz"
            qs = parse_lesson_quiz(qf)
            qid = upsert_quiz_on_lms(q_title, qs, existing_quizzes)
            l_id = lesson_id_map[(s_pos, l_idx)]
            staff_put(f"lessons/{l_id}", {"quizId": qid})
            lq_synced += 1
            print(f"  + [LESSON QUIZ] '{q_title}' (quizId={qid}) -> attached to {l_id}", flush=True)
            time.sleep(0.25)

    for s_pos in range(1, 13):
        s_folder = disk_sessions[s_pos - 1]
        ef = os.path.join(COURSE_DIR, s_folder, "Quiz", f"MKT101_S{s_pos:02d}_Exit_Quiz.xlsx")
        e_title = f"[MKT101] Session {s_pos:02d} - Exit Quiz (Ngân hàng 45 câu)"
        eqs = parse_exit_quiz(ef)
        qid = upsert_quiz_on_lms(e_title, eqs, existing_quizzes)
        eq_synced += 1
        print(f"  + [EXIT QUIZ] '{e_title}' -> quizId={qid} (45 câu)", flush=True)
        time.sleep(0.25)

    # 4. ĐỒNG BỘ 12 BÀI THỰC HÀNH TẠI LỚP (BTTH - CẮT BỎ RUBRIC & NHÃN THỪA)
    print("\n[BƯỚC 4] Đồng bộ 12 Bài thực hành tại lớp (BTTH - đã cắt Rubric chuẩn LMS)...", flush=True)
    pr_synced = 0
    for s_pos in range(1, 13):
        s_obj = lms_sessions[s_pos]
        s_id = s_obj["id"]
        s_folder = disk_sessions[s_pos - 1]
        lab_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"MKT101_S{s_pos:02d}_Practical_Lab.md")
        wk_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"MKT101_S{s_pos:02d}_Phieu_Trinh_Bay_Bai_Lam.md")

        cleaned_lab = clean_practical_lab(open(lab_path, encoding="utf-8").read())
        assert "Tiêu chí đánh giá sản phẩm" not in cleaned_lab, f"Rubric leaked in {lab_path}"
        if os.path.exists(wk_path):
            wk_md = open(wk_path, encoding="utf-8").read().strip()
            cleaned_lab = cleaned_lab + "\n\n---\n\n" + wk_md

        pr_title = f"Bài tập thực hành: {s_folder.split('-', 1)[-1].strip()}"
        practices = s_obj.get("practices", [])
        if practices:
            pr_id = practices[0]["id"]
            call_mcp("lms_update_practice", {
                "blockId": pr_id,
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
            })
            print(f"  + [BTTH UPDATED] S{s_pos:02d} blockId={pr_id}", flush=True)
        else:
            call_mcp("lms_add_practice", {
                "sessionId": s_id,
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
            })
            print(f"  + [BTTH ADDED] S{s_pos:02d} sessionId={s_id} | '{pr_title}'", flush=True)
        pr_synced += 1
        time.sleep(0.25)

    # 5. ĐỒNG BỘ 180 BÀI TẬP VỀ NHÀ (12 BUỔI x 15 BÀI)
    print("\n[BƯỚC 5] Đồng bộ 180 Bài tập về nhà (BTVN LMS: M1..M5 x BT1..BT3)...", flush=True)
    hw_synced = 0
    for s_pos in range(1, 13):
        s_obj = lms_sessions[s_pos]
        s_id = s_obj["id"]
        s_folder = disk_sessions[s_pos - 1]
        existing_hw_map = {h["title"].strip(): h["id"] for h in s_obj.get("homeworks", [])}

        btvn_files = sorted(glob.glob(os.path.join(COURSE_DIR, s_folder, "BTVN", "MKT101_S*_BTVN_*.md")))
        assert len(btvn_files) == 15, f"Session {s_pos:02d} has {len(btvn_files)} BTVN files!"

        s_add, s_upd = 0, 0
        for bf in btvn_files:
            fname = os.path.basename(bf)
            parsed_hw = parse_btvn(open(bf, encoding="utf-8").read(), fname)
            t = parsed_hw["title"]
            if t in existing_hw_map:
                call_mcp("lms_update_homework", {"homeworkId": existing_hw_map[t], **parsed_hw})
                s_upd += 1
            else:
                call_mcp("lms_add_homework", {"sessionId": s_id, **parsed_hw})
                s_add += 1
            hw_synced += 1
            time.sleep(0.18)

        print(f"  + [BTVN S{s_pos:02d}] Hoàn tất 15/15 bài (added={s_add}, updated={s_upd})", flush=True)

    # 6. ĐỐI SOÁT TRỰC TIẾP TRÊN LMS
    print("\n" + "=" * 80, flush=True)
    print("[BƯỚC 6] ĐỐI SOÁT TRỰC TIẾP KẾT QUẢ TRÊN LMS", flush=True)
    print("=" * 80, flush=True)

    final_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    f_sessions = final_outline.get("sessions", [])
    tot_lessons = sum(len(s.get("lessons", [])) for s in f_sessions)
    tot_readings = sum(sum(1 for l in s.get("lessons", []) if l.get("hasReading")) for s in f_sessions)
    tot_practices = sum(len(s.get("practices", [])) for s in f_sessions)
    tot_homeworks = sum(len(s.get("homeworks", [])) for s in f_sessions)

    print(f"  • Tổng số Sessions trên LMS        : {len(f_sessions)}/12")
    print(f"  • Tổng số Lessons có Bài đọc       : {tot_readings}/{tot_lessons}")
    print(f"  • Tổng số Lesson Quizzes đã gắn    : {lq_synced}/12 (60 câu)")
    print(f"  • Tổng số Ngân hàng Exit Quizzes   : {eq_synced}/12 (540 câu)")
    print(f"  • Tổng số Bài thực hành (BTTH)     : {tot_practices}/12")
    print(f"  • Tổng số Bài tập về nhà (BTVN)    : {tot_homeworks}/180")

    chk = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    errs = chk.get("errors", [])
    warns = chk.get("warnings", [])
    non_approval_errs = [e for e in errs if e.get("code") != "LESSON_PENDING_APPROVAL"]
    approval_errs = [e for e in errs if e.get("code") == "LESSON_PENDING_APPROVAL"]

    print(f"  • Lỗi nội dung / cấu trúc học liệu : {len(non_approval_errs)}")
    for e in non_approval_errs:
        print(f"    ❌ {e}")
    print(f"  • Trạng thái chờ Admin duyệt web   : {len(approval_errs)} bài (LESSON_PENDING_APPROVAL - bình thường)")
    print(f"  • Cảnh báo (Warnings)              : {len(warns)}")
    for w in warns:
        print(f"    ⚠️ {w}")
    print("=" * 80, flush=True)


if __name__ == "__main__":
    main()
