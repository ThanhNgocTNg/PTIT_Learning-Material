# -*- coding: utf-8 -*-
"""
sync_ai101_to_lms.py
================================================================================
Đồng bộ trọn bộ 100% học liệu môn AI101 - AI Foundation (QTKD K26) lên LMS
(Course ID: 6aad09d3f00919310d3f1432):
- 10 Sessions (5 buổi Lý thuyết: S01, S02, S04, S06, S07 | 5 buổi Thực hành: S03, S05, S08, S09, S10)
- 15 Bài học Lý thuyết (3 bài/buổi LT) + 15 Bài đọc Markdown + 45 Câu hỏi Essay (TEXT, 10đ) + 15 Lesson Quiz (5 câu/bài)
- 5 Bài học Tài liệu hướng dẫn thực hành (Lesson 1 cho 5 buổi TH: DATA_DICTIONARY + SOP/Brief) để triệt tiêu SESSION_NO_LESSON
- 10 Session Exit Quizzes (45 câu/buổi) trên Quiz Bank LMS
- 10 BTTH (Practical_Lab cắt Rubric + Phieu_Trinh_Bay_Bai_Lam, isRequired=False, submissionType=LINK)
- 150 BTVN (10 buổi × 15 bài M1..M5 × BT1..BT3)
- Nghiệm thu cuối bằng lms_check_course.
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

MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp/hub"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")

COURSE_CODE = "AI101"
COURSE_ID = "6aad09d3f00919310d3f1432"
COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/AI101 - AI Foundation")

SESSION_TYPE_LT = "6a9064fbbc483057c127f64a"
SESSION_TYPE_TH = "6ab4f9752fbc7e0fab03c9ae"
THEORY_POSITIONS = {1, 2, 4, 6, 7}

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


def parse_lesson_quiz(fpath: str) -> list[dict]:
    wb = openpyxl.load_workbook(fpath, data_only=True)
    ws = wb["Template Import Quiz"]
    qs = []
    for r in range(2, ws.max_row + 1):
        stem = ws.cell(r, 1).value
        if not stem:
            continue
        corr = int(float(str(ws.cell(r, 16).value).strip()))
        qs.append({
            "content": str(stem).strip(),
            "type": "SINGLE_CHOICE",
            "points": 1,
            "options": [
                {"content": str(ws.cell(r, 4).value or "").strip(), "isCorrect": corr == 1},
                {"content": str(ws.cell(r, 5).value or "").strip(), "isCorrect": corr == 2},
                {"content": str(ws.cell(r, 6).value or "").strip(), "isCorrect": corr == 3},
                {"content": str(ws.cell(r, 7).value or "").strip(), "isCorrect": corr == 4},
            ],
        })
    assert len(qs) == 5, f"Expected 5 questions in {fpath}, got {len(qs)}"
    return qs


def parse_exit_quiz(fpath: str) -> list[dict]:
    wb = openpyxl.load_workbook(fpath, data_only=True)
    ws = wb["Template Import Quiz"]
    qs = []
    for r in range(2, ws.max_row + 1):
        stem = ws.cell(r, 1).value
        if not stem:
            continue
        corr = int(float(str(ws.cell(r, 10).value).strip()))
        qs.append({
            "content": str(stem).strip(),
            "type": "SINGLE_CHOICE",
            "points": 1,
            "options": [
                {"content": str(ws.cell(r, 6).value or "").strip(), "isCorrect": corr == 1},
                {"content": str(ws.cell(r, 7).value or "").strip(), "isCorrect": corr == 2},
                {"content": str(ws.cell(r, 8).value or "").strip(), "isCorrect": corr == 3},
                {"content": str(ws.cell(r, 9).value or "").strip(), "isCorrect": corr == 4},
            ],
        })
    assert len(qs) == 45, f"Expected 45 questions in {fpath}, got {len(qs)}"
    return qs


def clean_practical_lab(raw_md: str) -> str:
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

    assert "|---" not in rubric.replace(" ", "").replace(":", ""), f"Forbidden Markdown table in Rubric of {filename}!"

    if "_M1_" in filename:
        diff, exp_min = "EASY", 40
    elif "_M2_" in filename:
        diff, exp_min = "FAIR", 45
    elif "_M3_" in filename:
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


def main():
    print("=" * 80)
    print(f"ĐỒNG BỘ TRỌN BỘ MÔN {COURSE_CODE} (Course ID: {COURSE_ID}) LÊN LMS")
    print("=" * 80, flush=True)

    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    lms_sessions = {s["position"]: s for s in outline.get("sessions", [])}

    q_res = api_json(f"{STAFF_API}/quizzes?search={COURSE_CODE}&limit=200")
    q_items = q_res.get("data", {}).get("items", []) if isinstance(q_res.get("data"), dict) else q_res.get("data", [])
    existing_quizzes = {it.get("title"): it.get("id") for it in q_items}
    print(f"-> Hiện có {len(lms_sessions)} sessions & {len(existing_quizzes)} quizzes {COURSE_CODE} trên LMS.", flush=True)

    session_dirs = sorted([
        d for d in os.listdir(COURSE_DIR)
        if os.path.isdir(os.path.join(COURSE_DIR, d)) and d.startswith("Session ")
    ])
    assert len(session_dirs) == 10, f"Expected 10 session dirs, got {len(session_dirs)}"

    stats = {"sessions": 0, "lessons": 0, "readings": 0, "essays": 0, "l_quizzes": 0, "e_quizzes": 0, "practices": 0, "homeworks": 0}

    for pos, s_folder in enumerate(session_dirs, 1):
        s_path = os.path.join(COURSE_DIR, s_folder)
        s_key = f"{pos:02d}"
        is_theory = pos in THEORY_POSITIONS
        type_id = SESSION_TYPE_LT if is_theory else SESSION_TYPE_TH

        # 1. Tạo hoặc lấy Session
        if pos in lms_sessions:
            s_obj = lms_sessions[pos]
            s_id = s_obj["id"]
        else:
            res_s = call_mcp("lms_create_session", {
                "courseId": COURSE_ID,
                "name": s_folder,
                "description": f"Nội dung học tập và thực hành {s_folder} thuộc học phần {COURSE_CODE} - AI Foundation.",
                "position": pos,
                "typeId": type_id,
            })
            s_id = res_s.get("id") or res_s.get("sessionId")
            s_obj = {"id": s_id, "name": s_folder, "lessons": [], "practices": [], "homeworks": []}
            print(f"\n+ [CREATED Session {s_key}] id={s_id} | {s_folder}", flush=True)
            time.sleep(0.2)
        stats["sessions"] += 1

        existing_lessons = s_obj.get("lessons", [])

        # 2. Lessons + Reading + Essay + Lesson Quiz
        if is_theory:
            readings = sorted(glob.glob(os.path.join(s_path, "Bai_Doc", "*_Reading.md")))
            assert len(readings) == 3, f"Expected 3 readings in {s_folder}"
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
                    time.sleep(0.15)
                stats["lessons"] += 1

                e_file = r_file.replace("_Reading.md", "_Essay.md")
                essay_qs = parse_essay_file(e_file) if os.path.exists(e_file) else []
                call_mcp("lms_set_lesson_reading", {
                    "lessonId": l_id,
                    "content": r_content,
                    "format": "markdown",
                    "questions": essay_qs,
                })
                stats["readings"] += 1
                stats["essays"] += len(essay_qs)

                lq_file = os.path.join(s_path, "Quiz", f"{COURSE_CODE}_S{s_key}_L{l_idx:02d}_Quiz.xlsx")
                if os.path.exists(lq_file):
                    lq_qs = parse_lesson_quiz(lq_file)
                    lq_title = f"[{COURSE_CODE}] S{s_key}_L{l_idx:02d} - Lesson Quiz"
                    qid = upsert_quiz(lq_title, lq_qs, existing_quizzes)
                    api_json(f"{STAFF_API}/lessons/{l_id}", method="PUT", payload={"quizId": qid})
                    stats["l_quizzes"] += 1
                    print(f"  [OK S{s_key}_L{l_idx:02d}] Reading + {len(essay_qs)} Essay + LessonQuiz(5Q)", flush=True)
                time.sleep(0.15)
        else:
            # Buổi thực hành: tạo Lesson 1 chứa Tài liệu hướng dẫn & Từ điển dữ liệu thực hành
            ref_mds = sorted(glob.glob(os.path.join(s_path, "Datasets", "*.md")))
            ref_parts = [open(f, encoding="utf-8").read().strip() for f in ref_mds]
            ref_content = "\n\n---\n\n".join(ref_parts) if ref_parts else f"# Tài liệu hướng dẫn thực hành {s_folder}"
            l_title = f"Tài liệu hướng dẫn & Từ điển dữ liệu — {s_folder.split('-', 1)[-1].strip()}"
            if existing_lessons:
                l_id = existing_lessons[0]["id"]
            else:
                res_l = call_mcp("lms_create_lesson", {
                    "sessionId": s_id,
                    "name": l_title,
                    "position": 1,
                })
                l_id = res_l.get("id") or res_l.get("lessonId")
                time.sleep(0.15)
            call_mcp("lms_set_lesson_reading", {
                "lessonId": l_id,
                "content": ref_content,
                "format": "markdown",
                "questions": [],
            })
            stats["lessons"] += 1
            stats["readings"] += 1
            print(f"  [OK S{s_key}_L01 (TH)] Reference Handout & Data Dictionary ({len(ref_mds)} docs)", flush=True)

        # 3. Exit Quiz (45 câu) lên Quiz Bank LMS
        eq_file = os.path.join(s_path, "Quiz", f"{COURSE_CODE}_S{s_key}_Exit_Quiz.xlsx")
        if os.path.exists(eq_file):
            eq_qs = parse_exit_quiz(eq_file)
            eq_title = f"[{COURSE_CODE}] Session {s_key} - Exit Quiz (Ngân hàng 45 câu)"
            upsert_quiz(eq_title, eq_qs, existing_quizzes)
            stats["e_quizzes"] += 1
            print(f"  [OK Exit S{s_key}] 45Q upserted to Quiz Bank", flush=True)

        # 4. BTTH (isRequired=False)
        lab_path = os.path.join(s_path, "BTTH", f"{COURSE_CODE}_S{s_key}_Practical_Lab.md")
        wk_path = os.path.join(s_path, "BTTH", f"{COURSE_CODE}_S{s_key}_Phieu_Trinh_Bay_Bai_Lam.md")
        cleaned_lab = clean_practical_lab(open(lab_path, encoding="utf-8").read())
        if os.path.exists(wk_path):
            wk_cleaned = re.sub(r"\(\s*[\d\.,]+\s*Điểm\s*\)", "", open(wk_path, encoding="utf-8").read().strip(), flags=re.I)
            cleaned_lab = cleaned_lab + "\n\n---\n\n" + wk_cleaned

        practices = s_obj.get("practices", [])
        pr_title = practices[0]["title"] if practices else f"Bài tập thực hành: {s_folder.split('-', 1)[-1].strip()}"
        if practices:
            call_mcp("lms_update_practice", {
                "blockId": practices[0]["id"],
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
            })
        else:
            call_mcp("lms_add_practice", {
                "sessionId": s_id,
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
            })
        stats["practices"] += 1
        print(f"  [OK BTTH S{s_key}] isRequired=False", flush=True)

        # 5. 15 BTVN (M1..M5 × BT1..BT3)
        existing_hws = sorted(s_obj.get("homeworks", []), key=lambda x: x.get("position", 0))
        btvn_files = sorted(glob.glob(os.path.join(s_path, "BTVN", f"{COURSE_CODE}_S{s_key}_BTVN_*.md")))
        assert len(btvn_files) == 15, f"Expected 15 BTVNs in {s_folder}, got {len(btvn_files)}"

        for idx, bf in enumerate(btvn_files):
            parsed = parse_btvn(open(bf, encoding="utf-8").read(), os.path.basename(bf))
            if idx < len(existing_hws):
                call_mcp("lms_update_homework", {"homeworkId": existing_hws[idx]["id"], **parsed})
            else:
                call_mcp("lms_add_homework", {"sessionId": s_id, **parsed})
            stats["homeworks"] += 1
            time.sleep(0.1)
        print(f"  [OK BTVN S{s_key}] 15/15 synced", flush=True)

    # 6. Kiểm toán cuối bằng lms_check_course
    chk = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    errs = chk.get("errors", [])
    warns = chk.get("warnings", [])
    print("\n" + "=" * 80)
    print(f"TỔNG KẾT UPLOAD {COURSE_CODE} LÊN LMS (Course ID: {COURSE_ID}):")
    print(f"  • Sessions           : {stats['sessions']}/10")
    print(f"  • Lessons (LT + TH)  : {stats['lessons']}/20 (15 LT + 5 TH Reference)")
    print(f"  • Readings + Essays  : {stats['readings']} bài đọc | {stats['essays']} câu Essay")
    print(f"  • Lesson Quizzes     : {stats['l_quizzes']}/15 (5 câu/bài)")
    print(f"  • Exit Quizzes       : {stats['e_quizzes']}/10 (45 câu/buổi trên Quiz Bank)")
    print(f"  • BTTH               : {stats['practices']}/10 (isRequired=False)")
    print(f"  • BTVN               : {stats['homeworks']}/150")
    print(f"  • lms_check_course   : {len(errs)} errors | {len(warns)} warnings")
    for e in errs[:10]:
        print(f"    [ERR] {e}")
    for w in warns[:10]:
        print(f"    [WARN] {w}")
    print("=" * 80, flush=True)


if __name__ == "__main__":
    main()
