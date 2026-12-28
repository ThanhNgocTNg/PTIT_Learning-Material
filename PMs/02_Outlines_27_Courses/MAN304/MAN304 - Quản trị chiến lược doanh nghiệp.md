# -*- coding: utf-8 -*-
"""
Master Audit Script for BI301 Quizzi Explanations.
Audits all 80 files (40 files in Quizzi/ and 40 files in Session 01-20/):
- 20 Exit Quizzes x 45 questions = 900 questions (3,600 explanations)
- 20 Entrance Quizzes x 10 questions = 200 questions (800 explanations)
Total: 1,100 questions / 4,400 explanations per location.

Verifies:
1. Column structure (12 columns in sheet 'Template')
2. Non-empty questions and 4 options
3. isCorrect in [1, 2, 3, 4]
4. difficulty in ['Easy', 'Medium', 'Hard']
5. category in ['Bài Cũ', 'Bài mới']
6. No empty explanation cells
7. No bare 'Chính xác' / 'Chưa chính xác' placeholders
8. Explanations start with 'Chính xác vì' or 'Chưa chính xác vì'
9. 0 forbidden words (GEMINI.md Rule 8)
10. Exact sync between Quizzi/ and Session folders
"""
import openpyxl, os, sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"d:\Tài nguyên học tập\learning_material\output\pms\BI301 - Business Intelligent"
QUIZZI_DIR = os.path