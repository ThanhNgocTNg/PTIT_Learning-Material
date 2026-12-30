# -*- coding: utf-8 -*-
"""
backup_and_clean_btth_da301.py
1. Sao lưu toàn bộ 48 file Quiz (.xlsx) + 30 file BTTH (.md) của DA301 vào backups/output_bak/.
2. Di chuyển (archive, không xóa) 15 file Entrance_Quiz.xlsx sang backups/output_bak/.../DA301_Entrance_Quizzes_Archived_20261125/.
3. Việt hóa triệt để cụm ReAct / ReAct Loop / ReAct trace trong 15 file Practical_Lab.md và 15 file Phieu_Trinh_Bay_Bai_Lam.md.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import glob
import shutil
import re

WORKSPACE_ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    WORKSPACE_ROOT,
    "Học liệu đầu ra", "QTKD K25",
    "DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
)
BACKUP_BASE = os.path.join(
    WORKSPACE_ROOT,
    "backups", "output_bak", "learning_material", "output", "pms", "QTKD K25"
)
PRE_BACKUP_DIR = os.path.join(BACKUP_BASE, "DA301_pre_quiz_vietnamese_k26_20261125")
ENTRANCE_ARCHIVE_DIR = os.path.join(BACKUP_BASE, "DA301_Entrance_Quizzes_Archived_20261125")


def main():
    print("=== BƯỚC 1: SAO LƯU TOÀN BỘ FILE QUIZ & BTTH TRƯỚC KHI CHỈNH SỬA ===")
    quiz_files = sorted(glob.glob(os.path.join(COURSE_DIR, "**", "*.xlsx"), recursive=True))
    btth_files = sorted(glob.glob(os.path.join(COURSE_DIR, "**", "BTTH", "*.md"), recursive=True))

    for fp in quiz_files + btth_files:
        rel = os.path.relpath(fp, COURSE_DIR)
        dest = os.path.join(PRE_BACKUP_DIR, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copy2(fp, dest)

    print(f" -> Đã sao lưu an toàn {len(quiz_files)} file Quiz (.xlsx) và {len(btth_files)} file BTTH (.md) tại:\n    {PRE_BACKUP_DIR}")

    print("\n=== BƯỚC 2: CẤT TRỮ 15 FILE ENTRANCE QUIZ CŨ VÀO THƯ MỤC BACKUP ===")
    entrance_files = sorted(glob.glob(os.path.join(COURSE_DIR, "**", "*_Entrance_Quiz.xlsx"), recursive=True))
    moved_cnt = 0
    for ef in entrance_files:
        rel = os.path.relpath(ef, COURSE_DIR)
        dest = os.path.join(ENTRANCE_ARCHIVE_DIR, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.move(ef, dest)
        moved_cnt += 1
    print(f" -> Đã di chuyển an toàn {moved_cnt} file Entrance Quiz vào:\n    {ENTRANCE_ARCHIVE_DIR}")

    print("\n=== BƯỚC 3: THAY THẾ CỤM 'ReAct' TRONG 30 FILE BTTH & PHIẾU BÀI LÀM ===")
    replacements = [
        (
            "Đánh giá phản hồi & Kiểm chứng ReAct Loop (Thought - Action - Observation):",
            "Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát):"
        ),
        (
            "Tệp tóm tắt / Log ReAct trace / Mã nguồn Python sandbox:",
            "Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán:"
        ),
        (
            "Làm chủ cơ chế ReAct Loop (Thought - Action - Observation) và kích hoạt công cụ tính toán số học độc lập trong Sandbox.",
            "Làm chủ chu trình lập kế hoạch, suy luận và thực thi từng bước kết hợp kích hoạt công cụ tính toán số học độc lập trong môi trường cô lập (Sandbox)."
        ),
        (
            "ảnh chụp màn hình tương tác ReAct trace hoặc báo cáo Markdown / mã nguồn Python sandbox",
            "ảnh chụp màn hình nhật ký tiến trình thực thi (Execution Trace) hoặc báo cáo Markdown / tệp kịch bản tính toán trong môi trường cô lập (Sandbox)"
        ),
        (
            "Tệp báo cáo phân tích hoặc nhật ký ReAct trace / mã nguồn Python do Agent sinh ra.",
            "Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra."
        ),
        (
            "tự động lập kế hoạch ReAct nhiều bước và xuất bản vết thực thi (Execution Trace) chi tiết.",
            "tự động lập kế hoạch điều phối nhiều bước và xuất bản nhật ký tiến trình thực thi (Execution Trace) chi tiết."
        ),
    ]

    updated_btth = 0
    remaining_react = []
    for bf in btth_files:
        with open(bf, "r", encoding="utf-8") as f:
            orig = f.read()
        new_txt = orig
        for old_s, new_s in replacements:
            new_txt = new_txt.replace(old_s, new_s)
        # Fallback regex if any minor spacing variant of ReAct exists
        new_txt = re.sub(r"\bReAct\s+Loop\b", "chu trình suy luận và thực thi", new_txt)
        new_txt = re.sub(r"\bReAct\s+trace\b", "nhật ký tiến trình thực thi (Execution Trace)", new_txt, flags=re.IGNORECASE)
        new_txt = re.sub(r"\bReAct\b", "suy luận và thực thi", new_txt)

        if new_txt != orig:
            with open(bf, "w", encoding="utf-8") as f:
                f.write(new_txt)
            updated_btth += 1

        if "react" in new_txt.lower():
            remaining_react.append(os.path.basename(bf))

    print(f" -> Đã cập nhật {updated_btth}/{len(btth_files)} file BTTH/Phiếu bài làm.")
    print(f" -> Số file BTTH còn chứa chữ 'ReAct': {len(remaining_react)}")


if __name__ == "__main__":
    main()
