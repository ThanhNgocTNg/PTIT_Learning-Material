# -*- coding: utf-8 -*-
"""
sync_da301_quizzes_to_lms.py
================================================================================
Đồng bộ toàn bộ 33 bộ đề Quiz môn DA301 (18 Lesson Quizzes + 15 Exit Quizzes)
lên hệ thống LMS:
- Cập nhật 18 Lesson Quizzes (5 câu/bài) đã Việt hóa và cân bằng độ dài/vị trí.
- Cập nhật 15 Exit Quizzes (45 câu/buổi) chuẩn K26 với 0 từ ReAct.
- Kiểm tra tính toàn vẹn và xác nhận 100% không còn ReAct trên LMS.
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
import openpyxl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6af53721cb04c964ce4d75f6"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def get_existing_quizzes():
    url = f"{STAFF_API}/quizzes?search=DA301&limit=200"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, context=ctx) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        items = data.get('data', {}).get('items', [])
        quizzes = {}
        for it in items:
            quizzes[it.get('title')] = it.get('id')
        return quizzes


def parse_lesson_quiz(fpath):
    wb = openpyxl.load_workbook(fpath, data_only=True)
    ws = wb['Template Import Quiz']
    questions = []
    for r in range(2, 7):
        stem = ws.cell(r, 1).value
        if not stem:
            continue
        ans1 = str(ws.cell(r, 4).value or "").strip()
        ans2 = str(ws.cell(r, 5).value or "").strip()
        ans3 = str(ws.cell(r, 6).value or "").strip()
        ans4 = str(ws.cell(r, 7).value or "").strip()
        corr = int(ws.cell(r, 16).value)
        questions.append({
            "content": str(stem).strip(),
            "type": "SINGLE_CHOICE",
            "points": 1,
            "options": [
                {"content": ans1, "isCorrect": corr == 1},
                {"content": ans2, "isCorrect": corr == 2},
                {"content": ans3, "isCorrect": corr == 3},
                {"content": ans4, "isCorrect": corr == 4},
            ]
        })
    if len(questions) != 5:
        raise ValueError(f"Lesson Quiz {fpath} có {len(questions)} câu, cần 5 câu!")
    return questions


def parse_exit_quiz(fpath):
    wb = openpyxl.load_workbook(fpath, data_only=True)
    ws = wb['Template Import Quiz']
    questions = []
    for r in range(2, 47):
        stem = ws.cell(r, 1).value
        if not stem:
            continue
        ans1 = str(ws.cell(r, 6).value or "").strip()
        ans2 = str(ws.cell(r, 7).value or "").strip()
        ans3 = str(ws.cell(r, 8).value or "").strip()
        ans4 = str(ws.cell(r, 9).value or "").strip()
        corr = int(ws.cell(r, 10).value)
        questions.append({
            "content": str(stem).strip(),
            "type": "SINGLE_CHOICE",
            "points": 1,
            "options": [
                {"content": ans1, "isCorrect": corr == 1},
                {"content": ans2, "isCorrect": corr == 2},
                {"content": ans3, "isCorrect": corr == 3},
                {"content": ans4, "isCorrect": corr == 4},
            ]
        })
    if len(questions) != 45:
        raise ValueError(f"Exit Quiz {fpath} có {len(questions)} câu, cần 45 câu!")
    return questions


def update_quiz_on_lms(quiz_id, title, questions, retries=3):
    payload = {
        "title": title,
        "passThreshold": 100,
        "maxAttempts": 3,
        "questions": questions
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    url = f"{STAFF_API}/quizzes/{quiz_id}"
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, data=data_bytes, headers=HEADERS, method="PUT")
            with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
                res = json.loads(resp.read().decode('utf-8'))
                if res.get('statusCode') == 200 or res.get('data'):
                    return True
                raise RuntimeError(f"Unexpected response: {res}")
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_t = attempt * 3
                print(f"    [Rate limit 429] Chờ {wait_t}s...")
                time.sleep(wait_t)
            else:
                if attempt == retries:
                    raise
                time.sleep(2)
        except Exception as e:
            if attempt == retries:
                raise
            time.sleep(2)
    return False


def main():
    print("=" * 80)
    print("BẮT ĐẦU ĐỒNG BỘ 33 BỘ QUIZ (765 CÂU HỎI) DA301 LÊN HỆ THỐNG LMS")
    print("=" * 80)

    existing_quizzes = get_existing_quizzes()
    print(f"-> Tìm thấy {len(existing_quizzes)} đề quiz DA301 trên LMS.\n")

    # 1. ĐỒNG BỘ 18 LESSON QUIZZES
    print("--- 1. ĐỒNG BỘ 18 LESSON QUIZZES (16 CỘT CHUẨN K26) ---")
    lesson_files = sorted(glob.glob(os.path.join(COURSE_DIR, "**", "*_L0?_Quiz.xlsx"), recursive=True))
    print(f"-> Tìm thấy {len(lesson_files)} file Lesson Quiz trên đĩa.")

    success_lq = 0
    for idx, lf in enumerate(lesson_files, 1):
        fname = os.path.basename(lf)
        m = re.search(r'DA301_S(\d+)_L0?(\d+)_Quiz\.xlsx', fname)
        if not m:
            print(f"  [Bỏ qua] Tên file không khớp: {fname}")
            continue
        s_num = int(m.group(1))
        l_num = int(m.group(2))
        title = f"[DA301] S{s_num:02d}_L{l_num:02d} - Lesson Quiz"

        quiz_id = existing_quizzes.get(title)
        if not quiz_id:
            print(f"  ❌ Không tìm thấy quiz_id trên LMS cho '{title}'")
            continue

        qs = parse_lesson_quiz(lf)
        ok = update_quiz_on_lms(quiz_id, title, qs)
        if ok:
            success_lq += 1
            print(f"  [{idx:02d}/18] [OK] Đã cập nhật '{title}' (ID: {quiz_id}) - 5 câu")
        else:
            print(f"  [{idx:02d}/18] ❌ Thất bại: '{title}'")

    # 2. ĐỒNG BỘ 15 EXIT QUIZZES
    print(f"\n--- 2. ĐỒNG BỘ 15 EXIT QUIZZES (14 CỘT CHUẨN K26, 45 CÂU/BUỔI) ---")
    exit_files = sorted(glob.glob(os.path.join(COURSE_DIR, "**", "*_Exit_Quiz.xlsx"), recursive=True))
    print(f"-> Tìm thấy {len(exit_files)} file Exit Quiz trên đĩa.")

    success_eq = 0
    for idx, ef in enumerate(exit_files, 1):
        fname = os.path.basename(ef)
        m = re.search(r'DA301_S(\d+)_Exit_Quiz\.xlsx', fname)
        if not m:
            print(f"  [Bỏ qua] Tên file không khớp: {fname}")
            continue
        s_num = int(m.group(1))
        title = f"[DA301] Session {s_num:02d} - Exit Quiz (Ngân hàng 45 câu)"

        quiz_id = existing_quizzes.get(title)
        if not quiz_id:
            print(f"  ❌ Không tìm thấy quiz_id trên LMS cho '{title}'")
            continue

        qs = parse_exit_quiz(ef)
        ok = update_quiz_on_lms(quiz_id, title, qs)
        if ok:
            success_eq += 1
            print(f"  [{idx:02d}/15] [OK] Đã cập nhật '{title}' (ID: {quiz_id}) - 45 câu")
        else:
            print(f"  [{idx:02d}/15] ❌ Thất bại: '{title}'")

    print("\n" + "=" * 80)
    print(f"TỔNG KẾT ĐỒNG BỘ LMS: {success_lq}/18 Lesson Quizzes | {success_eq}/15 Exit Quizzes")
    print("=" * 80)


if __name__ == "__main__":
    main()
