# -*- coding: utf-8 -*-
"""
Chuyển đổi toàn bộ 23 file Lesson Quiz môn SEL101 sang Template LMS chuẩn:
File mẫu: d:\Tài nguyên học tập\learning_material\templates\quiz_lesson_template_LMS.xlsx
- Sheet: 'Template Import Quiz'
- Columns: ['question_content', 'type', 'points', 'answer_1', 'answer_2', 'answer_3', 'answer_4',
            'answer_5', 'answer_6', 'right_1', 'right_2', 'right_3', 'right_4', 'right_5', 'right_6', 'isCorrect']
- 1 dòng / 1 câu hỏi
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import openpyxl

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from generate_sel101_quizzes_part1 import quizzes_part1
from generate_sel101_quizzes_part2 import quizzes_part2

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến")

HEADERS = [
    'question_content', 'type', 'points',
    'answer_1', 'answer_2', 'answer_3', 'answer_4', 'answer_5', 'answer_6',
    'right_1', 'right_2', 'right_3', 'right_4', 'right_5', 'right_6',
    'isCorrect'
]

all_quizzes = {}
all_quizzes.update(quizzes_part1)
all_quizzes.update(quizzes_part2)

def generate_lms_quizzes():
    print("="*75)
    print("BẮT ĐẦU CHUYỂN ĐỔI 23 BỘ QUIZ LESSON MÔN SEL101 SANG TEMPLATE LMS")
    print("="*75)
    
    total_files = len(all_quizzes)
    total_questions = 0
    issues = []

    for (session_folder, file_name), questions in all_quizzes.items():
        folder_path = os.path.join(BASE_DIR, session_folder)
        os.makedirs(folder_path, exist_ok=True)
        file_path = os.path.join(folder_path, file_name)

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Template Import Quiz"

        # Ghi header
        for col_idx, col_name in enumerate(HEADERS, 1):
            ws.cell(row=1, column=col_idx, value=col_name)

        # Ghi từng câu hỏi (1 dòng / 1 câu)
        for q_idx, item in enumerate(questions):
            total_questions += 1
            row_idx = q_idx + 2
            q_text = item["q"]
            options = item["options"]

            if len(options) != 4:
                issues.append(f"{file_name} Q{q_idx+1}: Không có đúng 4 phương án")

            # Xác định đáp án đúng (1-based index)
            correct_index = None
            for opt_idx, (opt_text, is_correct) in enumerate(options):
                if is_correct:
                    correct_index = str(opt_idx + 1)
                    break

            if not correct_index:
                issues.append(f"{file_name} Q{q_idx+1}: Không tìm thấy đáp án đúng")

            # Ghi các cột
            ws.cell(row=row_idx, column=1, value=q_text)
            ws.cell(row=row_idx, column=2, value="SINGLE_CHOICE")
            ws.cell(row=row_idx, column=3, value=1)
            ws.cell(row=row_idx, column=4, value=options[0][0])
            ws.cell(row=row_idx, column=5, value=options[1][0])
            ws.cell(row=row_idx, column=6, value=options[2][0])
            ws.cell(row=row_idx, column=7, value=options[3][0])
            ws.cell(row=row_idx, column=8, value=None)
            ws.cell(row=row_idx, column=9, value=None)
            ws.cell(row=row_idx, column=10, value=None)
            ws.cell(row=row_idx, column=11, value=None)
            ws.cell(row=row_idx, column=12, value=None)
            ws.cell(row=row_idx, column=13, value=None)
            ws.cell(row=row_idx, column=14, value=None)
            ws.cell(row=row_idx, column=15, value=None)
            ws.cell(row=row_idx, column=16, value=correct_index)

        wb.save(file_path)
        print(f" Saved (LMS Template): {file_name} ({len(questions)} câu)")

    print("\n" + "="*75)
    print("KẾT QUẢ XUẤT TEMPLATE LMS:")
    print(f"Tổng số file: {total_files}/23")
    print(f"Tổng số câu hỏi: {total_questions}/115")
    if issues:
        print(f"Phát hiện {len(issues)} vấn đề:")
        for iss in issues:
            print("  - " + iss)
    else:
        print("ĐÃ XUẤT THÀNH CÔNG 100% FILE QUIZ THEO TEMPLATE LMS!")
    print("="*75)

if __name__ == "__main__":
    generate_lms_quizzes()
