# -*- coding: utf-8 -*-
"""
upload_skl104_skl105_to_lms.py
================================================================================
Đồng bộ toàn diện 100% học liệu 2 môn Kỹ năng mềm lên hệ thống LMS:
1. SKL104 - Kỹ năng thuyết trình (Course ID: 6b10d713c2d761576a1d55b9)
2. SKL105 - Kỹ năng học tập suốt đời (Course ID: 6b10d741c2d761576a1d7257)

Mỗi môn gồm:
- 4 Sessions (typeId: 6a9064fbbc483057c127f64a - Lý thuyết)
- 8 Lessons (2 bài/buổi) + 8 Bài đọc Markdown + 24 Câu hỏi Essay (TEXT, 10đ)
- 8 Lesson Quizzes (5 câu/bài) tạo và gắn trực tiếp vào từng Lesson
- 4 Session Exit Quizzes (10 câu/buổi) tạo lên kho đề LMS
- 4 Bài thực hành tại lớp (BTTH: cắt bỏ Rubric & nhãn thừa, isRequired=False)
- 4 Bài tập về nhà (BTVN: đủ description, gradingCriteria, tutorial)
- Kiểm toán cuối bằng lms_get_course_outline & lms_check_course.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import glob
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")
SESSION_TYPE_LT = "6a9064fbbc483057c127f64a"

COURSES = [
    (
        "SKL104",
        "6b10d713c2d761576a1d55b9",
        str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/SKL104 - Kỹ năng thuyết trình"),
    ),
    (
        "SKL105",
        "6b10d741c2d761576a1d7257",
        str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/SKL105 - Kỹ năng học tập suốt đời"),
    ),
]

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS_BASE = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
}


def api_json(url: str, method: str = "GET", payload: dict | None = None, retries: int = 5):
    data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    headers = dict(HEADERS_BASE)
    if payload is not None:
        headers["Content-Type"] = "application/json"
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)
            with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_t = attempt * 4
                print(f"   [429] Chờ {wait_t}s...", flush=True)
                time.sleep(wait_t)
            elif attempt == retries:
                raise RuntimeError(f"HTTP {e.code} on {method} {url}: {e.read().decode('utf-8', 'ignore')}")
            else:
                time.sleep(1.5 * attempt)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)


def call_mcp(tool_name: str, arguments: dict, retries: int = 6):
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
                parsed = json.loads(resp.read().decode("utf-8"))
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
                wait_t = attempt * 4
                print(f"   [429] Chờ {wait_t}s...", flush=True)
                time.sleep(wait_t)
            elif attempt == retries:
                raise
            else:
                time.sleep(1.5 * attempt)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)


def parse_essay_file(filepath: str) -> list[dict]:
    text = open(filepath, encoding="utf-8").read()
    parts = re.split(r"(?=###\s*Câu\s*\d)", text)
    lms_questions = []
    for p in parts[1:]:
        p = p.strip()
        title_m = re.match(r"(###\s*Câu\s*\d+[^\n]*)", p)
        q_title = title_m.group(1).strip() if title_m else "### Câu hỏi"
        q_m = re.search(r"\*\*Câu hỏi:\*\*\s*(.+?)(?=\*\*Câu trả lời:\*\*|\Z)", p, re.DOTALL)
        q_text = q_m.group(1).strip() if q_m else ""
        a_m = re.search(r"\*\*Câu trả lời:\*\*\s*(.+)", p, re.DOTALL)
        a_text = a_m.group(1).strip() if a_m else ""
        if q_text and a_text:
            lms_questions.append({
                "type": "TEXT",
                "points": 10.0,
                "content": f"{q_title}\n\n{q_text}",
                "options": [{"content": a_text, "isCorrect": True}],
            })
    return lms_questions


def parse_qldt_4row_quiz(filepath: str) -> list[dict]:
    """Đọc tệp Quiz định dạng QLĐT 4 dòng/câu (questionName, point, answerName, isCorrect)."""
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb[wb.sheetnames[0]]
    questions = []
    cur_q = None
    for r in range(2, ws.max_row + 1):
        q_name = ws.cell(r, 1).value
        ans_name = ws.cell(r, 3).value
        is_corr = ws.cell(r, 4).value
        if q_name is not None and str(q_name).strip():
            if cur_q:
                questions.append(cur_q)
            q_clean = re.sub(r"^Câu\s*\d+\s*[:\.]\s*", "", str(q_name).strip(), flags=re.I)
            cur_q = {
                "content": q_clean,
                "type": "SINGLE_CHOICE",
                "points": 1,
                "options": [],
            }
        if cur_q is not None and ans_name is not None and str(ans_name).strip():
            corr_flag = str(is_corr).strip().upper() in ("TRUE", "1", "YES")
            cur_q["options"].append({
                "content": str(ans_name).strip(),
                "isCorrect": corr_flag,
            })
    if cur_q:
        questions.append(cur_q)

    for idx, q in enumerate(questions, 1):
        assert len(q["options"]) == 4, f"{filepath} Q{idx}: expected 4 options, got {len(q['options'])}"
        assert sum(1 for o in q["options"] if o["isCorrect"]) == 1, f"{filepath} Q{idx}: expected 1 correct option"
    return questions


def clean_practical_lab(raw_md: str) -> str:
    """Cắt bỏ phần Rubric và nhãn thừa theo chuẩn LMS (AGENTS.md)."""
    parts = re.split(r"\n(?=##\s+\d*\.?\s*(?:tiêu chí đánh giá|rubric))", raw_md, flags=re.I)
    cleaned = parts[0].strip()
    cleaned = re.sub(r"\(\s*\d+\s*Tasks?\s*bắt\s*buộc\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\(\s*\d+\s*phút\s*[—\-]\s*[^)\n]*?\d+%\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\(\s*[\d\.,]+\s*Điểm\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\n---\s*$", "", cleaned).strip()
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

    assert "| :---" not in rubric, f"Forbidden Markdown table in Rubric of {filename}!"

    time_m = re.search(r"(\d+)\s*phút", content)
    exp_min = int(time_m.group(1)) if time_m else 45

    return {
        "title": title[:200],
        "description": "\n\n".join(desc_parts),
        "gradingCriteria": rubric or "Đánh giá theo tiêu chí chuẩn đầu ra môn học.",
        "tutorial": tutorial or "Sinh viên hoàn thành bài tập cá nhân và nộp đúng hạn.",
        "difficultyLevel": "MEDIUM",
        "expectedTime": exp_min,
        "format": "markdown",
    }


def upsert_quiz(title: str, questions: list[dict], existing_quizzes: dict) -> str:
    payload = {
        "title": title,
        "passThreshold": 80,
        "maxAttempts": 3,
        "questions": questions,
    }
    if title in existing_quizzes:
        qid = existing_quizzes[title]
        api_json(f"{STAFF_API}/quizzes/{qid}", method="PUT", payload=payload)
        return qid
    res = api_json(f"{STAFF_API}/quizzes", method="POST", payload=payload)
    qid = res.get("data", {}).get("id") or res.get("id")
    existing_quizzes[title] = qid
    return qid


def sync_course(code: str, course_id: str, course_dir: str):
    print("\n" + "=" * 80)
    print(f"ĐỒNG BỘ MÔN {code} (Course ID: {course_id}) LÊN HỆ THỐNG LMS")
    print("=" * 80, flush=True)

    outline = call_mcp("lms_get_course_outline", {"courseId": course_id})
    lms_sessions = {s["position"]: s for s in outline.get("sessions", [])}

    q_res = api_json(f"{STAFF_API}/quizzes?search={code}&limit=200")
    q_items = q_res.get("data", {}).get("items", []) if isinstance(q_res.get("data"), dict) else q_res.get("data", [])
    existing_quizzes = {it.get("title"): it.get("id") for it in q_items}

    session_dirs = sorted([
        d for d in os.listdir(course_dir)
        if os.path.isdir(os.path.join(course_dir, d)) and d.startswith("Session ")
    ])

    stats = {"sessions": 0, "lessons": 0, "readings": 0, "l_quizzes": 0, "e_quizzes": 0, "practices": 0, "homeworks": 0}

    for pos, s_folder in enumerate(session_dirs, 1):
        s_path = os.path.join(course_dir, s_folder)
        s_key = f"{pos:02d}"

        # 1. Tạo hoặc lấy Session
        if pos in lms_sessions:
            s_obj = lms_sessions[pos]
            s_id = s_obj["id"]
        else:
            res_s = call_mcp("lms_create_session", {
                "courseId": course_id,
                "name": s_folder,
                "description": f"Nội dung học tập và thực hành {s_folder} thuộc học phần {code}.",
                "position": pos,
                "typeId": SESSION_TYPE_LT,
            })
            s_id = res_s.get("id") or res_s.get("sessionId")
            s_obj = {"id": s_id, "name": s_folder, "lessons": [], "practices": [], "homeworks": []}
            print(f"  + [CREATED Session {s_key}] id={s_id} | {s_folder}", flush=True)
            time.sleep(0.25)
        stats["sessions"] += 1

        # 2. Tạo/Cập nhật Lessons + Reading + Essay + Lesson Quiz
        readings = sorted(glob.glob(os.path.join(s_path, "Bai_Doc", "*_Reading.md")))
        existing_lessons = s_obj.get("lessons", [])

        for l_idx, r_file in enumerate(readings, 1):
            r_content = open(r_file, encoding="utf-8").read()
            l_title = r_content.splitlines()[0].lstrip("#").strip()

            if l_idx <= len(existing_lessons):
                l_id = existing_lessons[l_idx - 1]["id"]
            else:
                res_l = call_mcp("lms_create_lesson", {
                    "sessionId": s_id,
                    "name": l_title,
                    "position": l_idx,
                })
                l_id = res_l.get("id") or res_l.get("lessonId")
                print(f"    + [CREATED Lesson S{s_key}_L{l_idx:02d}] id={l_id} | {l_title}", flush=True)
                time.sleep(0.2)
            stats["lessons"] += 1

            # Reading + Essay
            e_file = r_file.replace("_Reading.md", "_Essay.md")
            essay_qs = parse_essay_file(e_file) if os.path.exists(e_file) else []
            call_mcp("lms_set_lesson_reading", {
                "lessonId": l_id,
                "content": r_content,
                "format": "markdown",
                "questions": essay_qs,
            })
            stats["readings"] += 1

            # Lesson Quiz (5 câu) & gắn vào Lesson
            lq_file = os.path.join(s_path, "Quiz", f"{code}_S{s_key}_L{l_idx:02d}_Quiz.xlsx")
            if os.path.exists(lq_file):
                lq_qs = parse_qldt_4row_quiz(lq_file)
                lq_title = f"[{code}] S{s_key}_L{l_idx:02d} - Lesson Quiz"
                qid = upsert_quiz(lq_title, lq_qs, existing_quizzes)
                api_json(f"{STAFF_API}/lessons/{l_id}", method="PUT", payload={"quizId": qid})
                stats["l_quizzes"] += 1
                print(f"      [OK S{s_key}_L{l_idx:02d}] Reading + {len(essay_qs)} Essay + LessonQuiz({len(lq_qs)}Q, id={qid})", flush=True)
            time.sleep(0.2)

        # 3. Session Exit Quiz (10 câu) lên kho đề LMS
        eq_file = os.path.join(s_path, "Quiz", f"{code}_S{s_key}_Exit_Quiz.xlsx")
        if os.path.exists(eq_file):
            eq_qs = parse_qldt_4row_quiz(eq_file)
            eq_title = f"[{code}] Session {s_key} - Exit Quiz"
            eq_id = upsert_quiz(eq_title, eq_qs, existing_quizzes)
            stats["e_quizzes"] += 1
            print(f"    [OK Exit Quiz S{s_key}] {eq_title} ({len(eq_qs)}Q, id={eq_id})", flush=True)

        # 4. Bài thực hành tại lớp (BTTH - isRequired=False, cắt Rubric)
        lab_files = sorted(glob.glob(os.path.join(s_path, "BTTH", "*_Practical_Lab.md")))
        if lab_files:
            cleaned_lab = clean_practical_lab(open(lab_files[0], encoding="utf-8").read())
            pr_title = f"Bài tập thực hành: {s_folder.split('-', 1)[-1].strip()}"
            practices = s_obj.get("practices", [])
            if practices:
                call_mcp("lms_update_practice", {
                    "blockId": practices[0]["id"],
                    "title": pr_title,
                    "content": cleaned_lab,
                    "format": "markdown",
                    "submissionType": "LINK",
                    "isRequired": False,
                })
            else:
                call_mcp("lms_add_practice", {
                    "sessionId": s_id,
                    "title": pr_title,
                    "content": cleaned_lab,
                    "format": "markdown",
                    "submissionType": "LINK",
                    "isRequired": False,
                })
            stats["practices"] += 1
            print(f"    [OK BTTH S{s_key}] {pr_title} (isRequired=False)", flush=True)

        # 5. Bài tập về nhà (BTVN)
        btvn_files = sorted(glob.glob(os.path.join(s_path, "BTVN", "*.md")))
        existing_hws = s_obj.get("homeworks", [])
        for h_idx, bf in enumerate(btvn_files):
            parsed = parse_btvn(open(bf, encoding="utf-8").read(), os.path.basename(bf))
            if h_idx < len(existing_hws):
                call_mcp("lms_update_homework", {"homeworkId": existing_hws[h_idx]["id"], **parsed})
            else:
                call_mcp("lms_add_homework", {"sessionId": s_id, **parsed})
            stats["homeworks"] += 1
            print(f"    [OK BTVN S{s_key}] {parsed['title'][:65]}", flush=True)
            time.sleep(0.2)

    # 6. Đối soát lms_get_course_outline & lms_check_course
    final_outline = call_mcp("lms_get_course_outline", {"courseId": course_id})
    chk = call_mcp("lms_check_course", {"courseId": course_id})
    errs = chk.get("errors", [])
    warns = chk.get("warnings", [])
    print(f"\n--- TỔNG KẾT {code} TRÊN LMS ---")
    print(f"  Sessions: {len(final_outline.get('sessions', []))}/4 | Lessons: {sum(len(s.get('lessons',[])) for s in final_outline.get('sessions',[]))}/8")
    print(f"  Readings: {stats['readings']}/8 | Lesson Quizzes: {stats['l_quizzes']}/8 | Exit Quizzes: {stats['e_quizzes']}/4")
    print(f"  BTTH (isRequired=False): {sum(len(s.get('practices',[])) for s in final_outline.get('sessions',[]))}/4 | BTVN: {sum(len(s.get('homeworks',[])) for s in final_outline.get('sessions',[]))}/4")
    print(f"  lms_check_course: {len(errs)} errors | {len(warns)} warnings")
    for e in errs:
        print(f"    [ERR] {e.get('code')}: {e.get('message')}")
    for w in warns:
        print(f"    [WARN] {w.get('code')}: {w.get('message')}")


def main():
    for code, cid, cdir in COURSES:
        sync_course(code, cid, cdir)
    print("\n[DONE] Hoàn tất đẩy trọn bộ SKL104 và SKL105 lên LMS!")


if __name__ == "__main__":
    main()
