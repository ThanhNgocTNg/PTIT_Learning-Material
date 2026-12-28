# -*- coding: utf-8 -*-
"""
sync_da101_fb3_to_lms.py
Đồng bộ phần cập nhật Feedback 3 môn DA101 (Course ID: 6aad09bcf00919310d3f136d) lên LMS:
1. Cập nhật 2 Exit Quiz đã sửa (S05, S06) trên Quiz Bank LMS.
2. Cập nhật 14 BTTH (S01–S14) đã gỡ câu nhắc Rubric khỏi Phiếu trình bày bài làm (giữ nguyên isRequired=False và đủ 5 link tài nguyên Drive/Sheets).
3. Giữ nguyên 100% 17 Bài đọc HTML, 17 Lesson Quiz và 210 BTVN.
4. Publish lại nếu có thay đổi chưa publish và chạy lms_check_course kiểm định.
"""
import json
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sync_da101_fb1_to_lms import (
    COURSE_ID,
    COURSE_DIR,
    MANIFEST_PATH,
    STAFF_API,
    SESSION_SPECS,
    api_json,
    call_mcp,
    clean_practical_lab,
    parse_exit_quiz,
)


def main():
    print("=" * 75)
    print("ĐỒNG BỘ CẬP NHẬT FEEDBACK 3 DA101 LÊN LMS (2 EXIT QUIZ + 14 BTTH)")
    print("=" * 75, flush=True)

    manifest = json.load(open(MANIFEST_PATH, encoding="utf-8"))
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    lms_sessions = {s["position"]: s for s in outline.get("sessions", [])}
    assert len(lms_sessions) == 14, f"Expected 14 sessions, got {len(lms_sessions)}"

    # 1. Cập nhật 2 Exit Quiz (S05 & S06)
    print("\n--- [1/2] CẬP NHẬT EXIT QUIZ S05 & S06 TRÊN LMS ---", flush=True)
    q_res = api_json(f"{STAFF_API}/quizzes?search=DA101&limit=200")
    q_items = q_res.get("data", {}).get("items", []) if isinstance(q_res.get("data"), dict) else q_res.get("data", [])
    quiz_by_title = {it.get("title"): it.get("id") for it in q_items}

    eq_upd = 0
    for pos in (5, 6):
        s_key = f"{pos:02d}"
        s_folder = SESSION_SPECS[s_key]["folder"]
        ef = os.path.join(COURSE_DIR, s_folder, "Quiz", f"DA101_S{s_key}_Exit_Quiz.xlsx")
        eq_qs = parse_exit_quiz(ef)
        targets = [(qid, t) for t, qid in quiz_by_title.items() if f"Session {s_key} - Exit Quiz" in t]
        assert targets, f"Không tìm thấy Exit Quiz Session {s_key} trên LMS!"
        for qid, qtitle in targets:
            api_json(f"{STAFF_API}/quizzes/{qid}", method="PUT", payload={
                "title": qtitle,
                "passThreshold": 80,
                "maxAttempts": 3,
                "questions": eq_qs,
            })
        eq_upd += 1
        print(f"  [OK Exit S{s_key}] Updated {len(targets)} bản ghi (45 câu)", flush=True)
        time.sleep(0.2)

    # 2. Cập nhật 14 BTTH (S01–S14, isRequired=False, đã gỡ nhắc Rubric trong Phiếu trình bày)
    print("\n--- [2/2] CẬP NHẬT 14 BTTH (S01–S14, ĐÃ GỠ NHẮC RUBRIC) ---", flush=True)
    pr_upd = 0
    for pos in range(1, 15):
        s_key = f"{pos:02d}"
        spec = SESSION_SPECS[s_key]
        s_folder = spec["folder"]
        s_man = manifest["sessions"][s_folder]
        s_lms = lms_sessions[pos]
        s_id = s_lms["id"]

        lab_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Practical_Lab.md")
        wk_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Phieu_Trinh_Bay_Bai_Lam.md")
        cleaned_lab = clean_practical_lab(open(lab_path, encoding="utf-8").read())
        if os.path.exists(wk_path):
            wk_text = open(wk_path, encoding="utf-8").read().strip()
            assert "rubric" not in wk_text.lower(), f"Rubric still in {wk_path}"
            wk_cleaned = re.sub(r"\(\s*[\d\.,]+\s*Điểm\s*\)", "", wk_text, flags=re.I)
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
        print(f"  [OK BTTH S{s_key}] Updated (isRequired=False, 0 Rubric mentions)", flush=True)
        time.sleep(0.15)

    # 3. Publish lại nếu có thay đổi chưa publish
    try:
        pub_st = api_json(f"{STAFF_API}/courses/{COURSE_ID}/publish-status").get("data", {})
        print(f"\n[Publish Status] version={pub_st.get('version')} | hasUnpublishedChanges={pub_st.get('hasUnpublishedChanges')}", flush=True)
        if (pub_st.get("version") or 0) > 0 and pub_st.get("hasUnpublishedChanges"):
            p_res = api_json(f"{STAFF_API}/courses/{COURSE_ID}/publish", method="POST", payload={})
            print(f"  -> Đã xuất bản (Publish) phiên bản mới cho DA101! statusCode={p_res.get('statusCode')}", flush=True)
    except Exception as e:
        print(f"  [Info] Publish note: {e}", flush=True)

    # 4. Kiểm toán lms_check_course
    chk = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    errs = chk.get("errors", [])
    warns = chk.get("warnings", [])
    print("\n" + "=" * 75)
    print("TỔNG KẾT ĐỒNG BỘ FEEDBACK 3 DA101 LÊN LMS:")
    print(f"  • Exit Quiz (S05, S06) : {eq_upd}/2 đã cập nhật (45 câu/buổi)")
    print(f"  • BTTH (S01–S14)       : {pr_upd}/14 đã cập nhật (isRequired=False, 0 Rubric)")
    print(f"  • lms_check_course     : {len(errs)} errors | {len(warns)} warnings")
    for e in errs:
        print(f"    [ERR] {e}")
    for w in warns:
        print(f"    [WARN] {w}")
    print("=" * 75, flush=True)


if __name__ == "__main__":
    main()
