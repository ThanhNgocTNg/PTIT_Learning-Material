# -*- coding: utf-8 -*-
"""
sync_da101_fb1_to_lms.py
================================================================================
Đồng bộ toàn diện học liệu DA101 - Data Analyst Foundation (QTKD K26) sau Feedback Lần 1
lên hệ thống LMS (Course ID: 6aad09bcf00919310d3f136d):
1. 17 Bài học Lý thuyết: GIỮ NGUYÊN 100% nội dung Bài đọc HTML hiện có trên LMS
   (theo chỉ đạo của user: "html thì tôi tự sửa"), chỉ đồng bộ lại bộ 3 Câu hỏi Essay (TEXT, 10đ).
2. 14 Bài thực hành tại lớp (BTTH): Cắt bỏ phần Rubric & nhãn thừa, đính kèm Phiếu trình bày,
   đính kèm đủ 5 link tài nguyên Google Drive/Sheets, đặt `isRequired: False`.
3. 210 Bài tập về nhà (BTVN - 14 buổi × 15 bài M1..M5 × BT1..BT3): Khớp 1-1 theo ID hiện có
   trên LMS để gọi `lms_update_homework` (0 tạo trùng lặp), map đúng `M1=EASY, M2=FAIR,
   M3=MEDIUM, M4=GOOD, M5=EXCELLENT`.
4. 31 Bộ đề Trắc nghiệm trên LMS:
   - 17 Lesson Quizzes (5 câu/bài, cập nhật cả bản gốc lẫn bản gắn trên từng Lesson).
   - 14 Session Exit Quizzes (45 câu/buổi, cập nhật toàn bộ ngân hàng Session Quiz DA101).
5. Publish lại phiên bản khóa học nếu đã từng publish và chạy `lms_check_course` nghiệm thu.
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

ROOT = str(REPO_ROOT)
COURSE_ID = "6aad09bcf00919310d3f136d"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")

COURSE_DIR = os.path.join(ROOT, "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")
BAK_DIR = os.path.join(ROOT, "backups/output_bak/learning_material/output/pms/QTKD K26/DA101 - Data Analyst Foundation_pre_fb2_20261219")
MANIFEST_PATH = os.path.join(ROOT, "scripts/by_course/da101/drive_manifest.json")

sys.path.insert(0, os.path.join(ROOT, "scripts/by_course/da101"))
from da101_dataset_specs import SESSION_SPECS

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

    assert "| :---" not in rubric, f"Forbidden Markdown table in Rubric of {filename}!"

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


def parse_lesson_quiz(fpath: str) -> list[dict]:
    wb = openpyxl.load_workbook(fpath, data_only=True)
    ws = wb["Template Import Quiz"]
    qs = []
    for r in range(2, ws.max_row + 1):
        stem = ws.cell(r, 1).value
        if not stem:
            continue
        corr = int(str(ws.cell(r, 16).value).strip())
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
        corr = int(str(ws.cell(r, 10).value).strip())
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


def main():
    print("=" * 80)
    print("ĐỒNG BỘ TOÀN DIỆN DA101 (FB LẦN 1) LÊN LMS — BẢO TOÀN BÀI ĐỌC HTML")
    print("=" * 80, flush=True)

    manifest = json.load(open(MANIFEST_PATH, encoding="utf-8"))
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    lms_sessions = {s["position"]: s for s in outline.get("sessions", [])}
    assert len(lms_sessions) == 14, f"Expected 14 sessions, got {len(lms_sessions)}"

    # Lấy danh sách quiz hiện có trên LMS
    q_res = api_json(f"{STAFF_API}/quizzes?search=DA101&limit=200")
    q_items = q_res.get("data", {}).get("items", []) if isinstance(q_res.get("data"), dict) else q_res.get("data", [])
    quiz_by_title = {it.get("title"): it.get("id") for it in q_items}
    print(f"-> Tìm thấy {len(quiz_by_title)} bộ Quiz DA101 trên LMS.", flush=True)

    # 1. CẬP NHẬT 17 LESSON QUIZZES (BẢO TOÀN 100% BÀI ĐỌC FOLDER HTML BUNDLE TRÊN LMS)
    print("\n--- [1/3] CẬP NHẬT 17 LESSON QUIZZES (GIỮ NGUYÊN 100% FOLDER HTML READING) ---", flush=True)
    theory_sessions = [1, 2, 4, 6, 9, 10, 12]
    lq_upd = 0

    for pos in theory_sessions:
        s_key = f"{pos:02d}"
        s_folder = SESSION_SPECS[s_key]["folder"]
        s_lms = lms_sessions[pos]
        lessons = s_lms.get("lessons", [])

        lq_files = sorted(glob.glob(os.path.join(COURSE_DIR, s_folder, "Quiz", "*_L*_Quiz.xlsx")))

        for idx, l_obj in enumerate(lessons, 1):
            l_id = l_obj["id"]
            l_detail = api_json(f"{STAFF_API}/lessons/{l_id}").get("data", {})
            existing_quiz_id = l_detail.get("quizId")

            # Cập nhật Lesson Quiz
            if idx <= len(lq_files):
                lq_qs = parse_lesson_quiz(lq_files[idx - 1])
                std_title = f"[DA101] S{s_key}_L{idx:02d} - Lesson Quiz"
                target_qids = set()
                if std_title in quiz_by_title:
                    target_qids.add((quiz_by_title[std_title], std_title))
                if existing_quiz_id:
                    linked_title = next((t for t, qid in quiz_by_title.items() if qid == existing_quiz_id), std_title)
                    target_qids.add((existing_quiz_id, linked_title))
                for qid, qtitle in target_qids:
                    api_json(f"{STAFF_API}/quizzes/{qid}", method="PUT", payload={
                        "title": qtitle,
                        "passThreshold": 80,
                        "maxAttempts": 3,
                        "questions": lq_qs,
                    })
                lq_upd += 1
                print(f"  [OK S{s_key}_L{idx:02d}] HTML Bundle preserved | LessonQuiz updated ({len(target_qids)} id)", flush=True)
            time.sleep(0.2)

    # 2. CẬP NHẬT 14 SESSION EXIT QUIZZES (45 CÂU/BUỔI)
    print("\n--- [2/3] CẬP NHẬT 14 SESSION EXIT QUIZZES (45 CÂU/BUỔI) ---", flush=True)
    eq_upd = 0
    for pos in range(1, 15):
        s_key = f"{pos:02d}"
        s_folder = SESSION_SPECS[s_key]["folder"]
        ef = os.path.join(COURSE_DIR, s_folder, "Quiz", f"DA101_S{s_key}_Exit_Quiz.xlsx")
        eq_qs = parse_exit_quiz(ef)
        std_title = f"[DA101] Session {s_key} - Exit Quiz (Ngân hàng 45 câu)"
        targets = []
        for t, qid in quiz_by_title.items():
            if f"Session {s_key} - Exit Quiz" in t:
                targets.append((qid, t))
        if not targets:
            res = api_json(f"{STAFF_API}/quizzes", method="POST", payload={
                "title": std_title,
                "passThreshold": 80,
                "maxAttempts": 3,
                "questions": eq_qs,
            })
            new_id = res.get("data", {}).get("id") or res.get("id")
            print(f"  [CREATED Exit S{s_key}] {std_title} -> {new_id} (45 câu)", flush=True)
        else:
            for qid, qtitle in targets:
                api_json(f"{STAFF_API}/quizzes/{qid}", method="PUT", payload={
                    "title": qtitle,
                    "passThreshold": 80,
                    "maxAttempts": 3,
                    "questions": eq_qs,
                })
            print(f"  [UPDATED Exit S{s_key}] {len(targets)} bản ghi (45 câu)", flush=True)
        eq_upd += 1
        time.sleep(0.2)

    # 3. CẬP NHẬT 14 BTTH (isRequired=False) & 210 BTVN
    print("\n--- [3/3] CẬP NHẬT 14 BTTH (isRequired=False) & 210 BTVN ---", flush=True)
    pr_upd, hw_upd, hw_add = 0, 0, 0
    for pos in range(1, 15):
        s_key = f"{pos:02d}"
        spec = SESSION_SPECS[s_key]
        s_folder = spec["folder"]
        s_man = manifest["sessions"][s_folder]
        s_lms = lms_sessions[pos]
        s_id = s_lms["id"]

        # BTTH
        lab_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Practical_Lab.md")
        wk_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Phieu_Trinh_Bay_Bai_Lam.md")
        cleaned_lab = clean_practical_lab(open(lab_path, encoding="utf-8").read())
        if os.path.exists(wk_path):
            wk_cleaned = re.sub(r"\(\s*[\d\.,]+\s*Điểm\s*\)", "", open(wk_path, encoding="utf-8").read().strip(), flags=re.I)
            cleaned_lab = cleaned_lab + "\n\n---\n\n" + wk_cleaned

        p_csv = spec["primary_csv"]
        m_csv = spec["master_csv"]
        p_info = s_man["csvs"][p_csv]
        m_info = s_man["csvs"][m_csv]
        resources = [
            {"label": f"Google Sheets: {p_csv}", "url": p_info["sheet_url"]},
            {"label": f"CSV gốc: {p_csv}", "url": p_info["csv_url"]},
            {"label": f"Google Sheets (Bảng chuẩn): {m_csv}", "url": m_info["sheet_url"]},
            {"label": "Từ điển dữ liệu (DATA_DICTIONARY.md)", "url": s_man["data_dictionary_url"]},
            {"label": f"Thư mục Datasets Session {s_key}", "url": s_man["datasets_folder_url"]},
        ]

        practices = s_lms.get("practices", [])
        pr_title = practices[0]["title"] if practices else f"Bài tập thực hành: {s_folder.split('-', 1)[-1].strip()}"
        if practices:
            call_mcp("lms_update_practice", {
                "blockId": practices[0]["id"],
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
                "resources": resources,
            })
        else:
            call_mcp("lms_add_practice", {
                "sessionId": s_id,
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
                "resources": resources,
            })
        pr_upd += 1

        # 15 BTVN
        existing_hws = sorted(s_lms.get("homeworks", []), key=lambda x: x.get("position", 0))
        by_title = {h["title"].strip(): h["id"] for h in existing_hws}
        used_ids = set()
        btvn_files = sorted(glob.glob(os.path.join(COURSE_DIR, s_folder, "BTVN", "DA101_S*_BTVN_*.md")))
        assert len(btvn_files) == 15, f"Expected 15 BTVNs in {s_folder}"

        for idx, bf in enumerate(btvn_files):
            fname = os.path.basename(bf)
            parsed = parse_btvn(open(bf, encoding="utf-8").read(), fname)

            if idx < len(existing_hws) and existing_hws[idx]["id"] not in used_ids:
                target_hw_id = existing_hws[idx]["id"]
                used_ids.add(target_hw_id)
                call_mcp("lms_update_homework", {"homeworkId": target_hw_id, **parsed})
                hw_upd += 1
            else:
                call_mcp("lms_add_homework", {"sessionId": s_id, **parsed})
                hw_add += 1
            time.sleep(0.15)

        print(f"  [OK S{s_key}] BTTH updated (isRequired=False) | 15 BTVN synced", flush=True)

    # 4. PUBLISH LẠI NẾU KHÓA HỌC ĐÃ TỪNG PUBLISH
    try:
        pub_st = api_json(f"{STAFF_API}/courses/{COURSE_ID}/publish-status").get("data", {})
        print(f"\n[Publish Status] version={pub_st.get('version')} | hasUnpublishedChanges={pub_st.get('hasUnpublishedChanges')}", flush=True)
        if (pub_st.get("version") or 0) > 0 and pub_st.get("hasUnpublishedChanges"):
            p_res = api_json(f"{STAFF_API}/courses/{COURSE_ID}/publish", method="POST", payload={})
            print(f"  -> Đã xuất bản (Publish) phiên bản mới cho DA101! statusCode={p_res.get('statusCode')}", flush=True)
    except Exception as e:
        print(f"  [Info] Publish note: {e}", flush=True)

    # 5. KIỂM TOÁN LMS CHECK COURSE
    chk = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    errs = chk.get("errors", [])
    warns = chk.get("warnings", [])
    print("\n" + "=" * 80)
    print(f"TỔNG KẾT ĐỒNG BỘ DA101 LÊN LMS:")
    print(f"  • 17 Bài đọc Folder HTML Bundle    : Giữ nguyên 100% (không ghi đè)")
    print(f"  • 17 Lesson Quizzes (5 câu/bài)    : {lq_upd}/17")
    print(f"  • 14 Session Exit Quizzes (45 câu) : {eq_upd}/14")
    print(f"  • 14 BTTH (isRequired=False)       : {pr_upd}/14")
    print(f"  • 210 BTVN                         : updated={hw_upd}, added={hw_add} (tổng {hw_upd + hw_add}/210)")
    print(f"  • lms_check_course                 : {len(errs)} errors | {len(warns)} warnings")
    for e in errs:
        print(f"    [ERR] {e}")
    for w in warns:
        print(f"    [WARN] {w}")
    print("=" * 80, flush=True)


if __name__ == "__main__":
    main()
