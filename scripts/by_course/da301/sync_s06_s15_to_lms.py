# -*- coding: utf-8 -*-
"""
sync_s06_s15_to_lms.py
================================================================================
Đồng bộ toàn bộ 10 BTTH + 150 BTVN đã chuẩn hóa của Session 06 -> Session 15
môn DA301 (Course ID: 6af53721cb04c964ce4d75f6) lên hệ thống LMS:
1. BTTH (10 buổi S06..S15):
   - Áp dụng clean_practical_lab() cắt bỏ hoàn toàn phần Rubric (## 8.) & nhãn thừa.
   - Buổi đã có practice block: gọi lms_update_practice (isRequired=True, submissionType=LINK).
   - Buổi chưa có practice block (Session 08): gọi lms_add_practice.
2. BTVN (150 bài = 10 buổi × 15 bài M1..M5 × BT1..BT3):
   - Khớp chính xác theo tiền tố tên buổi (Session 06 .. Session 15), tránh lệch index.
   - Bài đã có trên LMS: gọi lms_update_homework (ghi đè nội dung mới, không tạo trùng).
   - Bài chưa có trên LMS: gọi lms_add_homework.
3. Đối soát cuối cùng qua lms_get_course_outline.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import glob
import json
import time

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
)

sys.path.insert(0, os.path.join(ROOT, "scripts/by_course/da301"))
from step3_sync_all_btvn_to_lms import call_mcp, parse_btvn, COURSE_ID
from upload_all_da301_to_lms import clean_practical_lab


def main():
    print("=== BẮT ĐẦU ĐỒNG BỘ 10 BTTH + 150 BTVN (SESSION 06 -> 15) LÊN LMS ===", flush=True)
    outline_res = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    if not outline_res:
        raise RuntimeError("Không thể tải outline khóa học DA301 từ LMS!")

    outline = json.loads(outline_res["content"][0]["text"])
    lms_by_prefix = {
        s["name"][:10]: s
        for s in outline.get("sessions", [])
        if s.get("name", "").startswith("Session ")
    }

    pr_updated = 0
    pr_added = 0
    pr_failed = []

    hw_updated = 0
    hw_added = 0
    hw_failed = []

    for n in range(6, 16):
        pfx = f"Session {n:02d}"
        assert pfx in lms_by_prefix, f"Missing {pfx} on LMS!"
        s_lms = lms_by_prefix[pfx]
        session_id = s_lms["id"]
        s_dir = next(
            os.path.join(COURSE_DIR, d) for d in os.listdir(COURSE_DIR) if d.startswith(pfx)
        )

        print(f"\n--- [{pfx}] {s_lms['name']} (sessionId={session_id}) ---", flush=True)

        # ------------------------------------------------------------------
        # 1. ĐỒNG BỘ BTTH (lms_update_practice / lms_add_practice)
        # ------------------------------------------------------------------
        lab_path = os.path.join(s_dir, "BTTH", f"DA301_S{n:02d}_Practical_Lab.md")
        raw_lab = open(lab_path, encoding="utf-8").read()
        cleaned_lab = clean_practical_lab(raw_lab)
        assert "## 8. Tiêu chí đánh giá" not in cleaned_lab, f"Rubric not stripped in {lab_path}!"
        assert "drive.google.com" in cleaned_lab and "docs.google.com/spreadsheets" in cleaned_lab

        practices = s_lms.get("practices", [])
        if practices:
            pr_id = practices[0]["id"]
            pr_title = practices[0]["title"]
            res_p = call_mcp(
                "lms_update_practice",
                {
                    "blockId": pr_id,
                    "title": pr_title,
                    "content": cleaned_lab,
                    "format": "markdown",
                    "isRequired": True,
                    "submissionType": "LINK",
                },
            )
            if res_p:
                pr_updated += 1
                print(f"  + [BTTH UPDATED] blockId={pr_id} | '{pr_title}'", flush=True)
            else:
                pr_failed.append((pfx, "update_practice", pr_id))
                print(f"  ! [BTTH FAIL UPDATE] {pfx} blockId={pr_id}", flush=True)
        else:
            pr_title = f"Bài tập thực hành: {s_lms['name'].split('-', 1)[-1].strip()}"
            res_p = call_mcp(
                "lms_add_practice",
                {
                    "sessionId": session_id,
                    "title": pr_title,
                    "content": cleaned_lab,
                    "format": "markdown",
                    "isRequired": True,
                    "submissionType": "LINK",
                },
            )
            if res_p:
                pr_added += 1
                print(f"  + [BTTH ADDED] sessionId={session_id} | '{pr_title}'", flush=True)
            else:
                pr_failed.append((pfx, "add_practice", session_id))
                print(f"  ! [BTTH FAIL ADD] {pfx} sessionId={session_id}", flush=True)

        time.sleep(0.25)

        # ------------------------------------------------------------------
        # 2. ĐỒNG BỘ 15 BTVN (lms_update_homework / lms_add_homework)
        # ------------------------------------------------------------------
        existing_hw_map = {hw["title"].strip(): hw["id"] for hw in s_lms.get("homeworks", [])}
        btvn_files = sorted(glob.glob(os.path.join(s_dir, "BTVN", "*.md")))
        assert len(btvn_files) == 15

        s_upd = 0
        s_add = 0
        for bf in btvn_files:
            fname = os.path.basename(bf)
            parsed = parse_btvn(open(bf, encoding="utf-8").read(), fname)
            assert "| :---" not in parsed["gradingCriteria"], f"Table in Rubric of {fname}!"
            title = parsed["title"]

            if title in existing_hw_map:
                hw_id = existing_hw_map[title]
                res_hw = call_mcp("lms_update_homework", {"homeworkId": hw_id, **parsed})
                if res_hw:
                    hw_updated += 1
                    s_upd += 1
                else:
                    hw_failed.append((fname, "update_homework", hw_id))
                    print(f"  ! [BTVN FAIL UPDATE] {fname} ({hw_id})", flush=True)
            else:
                res_hw = call_mcp("lms_add_homework", {"sessionId": session_id, **parsed})
                if res_hw:
                    hw_added += 1
                    s_add += 1
                else:
                    hw_failed.append((fname, "add_homework", session_id))
                    print(f"  ! [BTVN FAIL ADD] {fname} ({session_id})", flush=True)

            time.sleep(0.20)

        print(f"  + [BTVN DONE] {pfx}: updated={s_upd}, added={s_add}", flush=True)

    print("\n======================================================================")
    print("TỔNG KẾT ĐỒNG BỘ LMS (SESSION 06 -> SESSION 15):")
    print(f"  • BTTH cập nhật (lms_update_practice): {pr_updated}")
    print(f"  • BTTH thêm mới (lms_add_practice):    {pr_added}")
    print(f"  • BTTH lỗi:                            {len(pr_failed)} {pr_failed}")
    print(f"  • BTVN cập nhật (lms_update_homework): {hw_updated}")
    print(f"  • BTVN thêm mới (lms_add_homework):    {hw_added}")
    print(f"  • BTVN lỗi:                            {len(hw_failed)} {hw_failed}")
    print("======================================================================")


if __name__ == "__main__":
    main()
