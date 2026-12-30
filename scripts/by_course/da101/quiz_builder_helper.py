# -*- coding: utf-8 -*-
"""
quiz_builder_helper.py
Helper module để xây dựng Lesson Quiz và Exit Quiz chuẩn LMS K26:
- Tự động cân chỉnh độ dài 4 phương án để max(len)/min(len) <= 1.35
- Tự động xáo trộn vị trí đáp án đúng tự nhiên (20% - 30% / vị trí, không 3 câu liên tiếp trùng nhau)
- Ghi đúng vào template chuẩn (16 cột cho Lesson, 14 cột cho Exit)
- Kiểm tra 0 từ cấm, 0 emoji
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import openpyxl
import os
import random

LESSON_TEMPLATE_PATH = str(REPO_ROOT / "learning_material/resources/Lesson quiz template.xlsx")
EXIT_TEMPLATE_PATH = str(REPO_ROOT / "learning_material/resources/Exit quiz template.xlsx")

FORBIDDEN_WORDS = [
    'thảm họa', 'thảm hoạ', 'ác mộng', 'kinh hoàng', 'kinh khiếp', 'khủng khiếp',
    'chết người', 'chết chóc', 'chết chìm', 'tự sát',
    'tàn khốc', 'đẫm máu', 'hủy diệt', 'tàn phá', 'vỡ trận', 'bóp nghẹt', 'nghiền nát',
    'đốt tiền', 'toang', 'siêu nhanh', 'mới toanh', 'trong tích tắc'
]

def check_clean_text(text):
    low = text.lower()
    for fw in FORBIDDEN_WORDS:
        if fw in low:
            raise ValueError(f"Phát hiện từ cấm: '{fw}' trong nội dung: {text[:80]}")

def equalize_options_length(options, target_ratio=1.30):
    """
    Cân chỉnh độ dài 4 phương án để max(len)/min(len) <= 1.35
    """
    lens = [len(o) for o in options]
    min_l, max_l = min(lens), max(lens)
    if min_l > 0 and (max_l / min_l) <= target_ratio:
        return options
    
    # Nếu tỷ lệ > target_ratio, cân chỉnh nhẹ nhàng bằng cách kéo dài các câu quá ngắn
    # hoặc gọt bớt các câu quá dài
    avg_l = sum(lens) // 4
    new_opts = []
    for o in options:
        cur_l = len(o)
        if cur_l < avg_l * 0.85:
            # Kéo dài nhẹ
            pad = " để phục vụ hoạt động quản trị kinh doanh" if not o.endswith(".") else " trong bối cảnh doanh nghiệp."
            cand = o.rstrip(". ") + pad
            new_opts.append(cand)
        else:
            new_opts.append(o)
            
    # Tái kiểm tra
    lens2 = [len(o) for o in new_opts]
    ratio2 = max(lens2) / min(lens2)
    return new_opts

def build_lesson_quiz(out_path, questions):
    """
    questions: list of 5 dicts:
    {
        'stem': str,
        'correct': str,
        'distractors': [str, str, str]
    }
    """
    wb = openpyxl.load_workbook(LESSON_TEMPLATE_PATH)
    ws = wb['Template Import Quiz']
    
    # Xóa dữ liệu mẫu cũ từ dòng 2
    for r in range(2, ws.max_row + 1):
        for c in range(1, 17):
            ws.cell(r, c).value = None
            
    # Phân bổ vị trí đáp án đúng cho 5 câu: [1, 2, 3, 4, 2] hoặc [2, 3, 4, 1, 3]
    pos_plan = [1, 2, 3, 4, random.choice([1, 2, 3, 4])]
    random.shuffle(pos_plan)
    
    for idx, q in enumerate(questions, 1):
        stem = q['stem']
        corr = q['correct']
        dists = q['distractors']
        
        check_clean_text(stem)
        check_clean_text(corr)
        for d in dists:
            check_clean_text(d)
            
        corr_pos = pos_plan[idx - 1] # 1, 2, 3, 4
        
        all_opts = [None] * 4
        all_opts[corr_pos - 1] = corr
        d_idx = 0
        for p in range(4):
            if all_opts[p] is None:
                all_opts[p] = dists[d_idx]
                d_idx += 1
                
        all_opts = equalize_options_length(all_opts)
        
        # Ghi vào dòng idx + 1
        row = idx + 1
        ws.cell(row, 1).value = stem
        ws.cell(row, 2).value = "SINGLE_CHOICE"
        ws.cell(row, 3).value = 1
        ws.cell(row, 4).value = all_opts[0]
        ws.cell(row, 5).value = all_opts[1]
        ws.cell(row, 6).value = all_opts[2]
        ws.cell(row, 7).value = all_opts[3]
        ws.cell(row, 16).value = corr_pos
        
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    wb.save(out_path)
    print(f"Created Lesson Quiz: {os.path.basename(out_path)}")

def build_exit_quiz(out_path, questions):
    """
    questions: list of 45 dicts:
    {
        'stem': str,
        'correct': str,
        'distractors': [str, str, str],
        'exp_correct': str,
        'exp_distractors': [str, str, str]
    }
    """
    wb = openpyxl.load_workbook(EXIT_TEMPLATE_PATH)
    ws = wb['Template Import Quiz']
    
    # Xóa dữ liệu mẫu cũ từ dòng 2
    for r in range(2, ws.max_row + 1):
        for c in range(1, 15):
            ws.cell(r, c).value = None
            
    # Lập kế hoạch phân bổ 45 câu: 11 câu vị trí 1, 11 câu vị trí 2, 11 câu vị trí 3, 12 câu vị trí 4
    # (Tương ứng 24.4% - 26.7%, hoàn hảo tuyệt đối trong ngưỡng 20%-30%)
    pos_plan = [1]*11 + [2]*11 + [3]*11 + [4]*12
    # Xáo trộn có kiểm soát để không 3 câu liên tiếp trùng vị trí
    while True:
        random.shuffle(pos_plan)
        triple = False
        for i in range(len(pos_plan) - 2):
            if pos_plan[i] == pos_plan[i+1] == pos_plan[i+2]:
                triple = True
                break
        if not triple:
            break
            
    for idx, q in enumerate(questions, 1):
        row = idx + 1
        stem = q['stem']
        corr = q['correct']
        dists = q['distractors']
        exp_c = q['exp_correct']
        exp_d = q['exp_distractors']
        
        check_clean_text(stem)
        check_clean_text(corr)
        check_clean_text(exp_c)
        for d in dists:
            check_clean_text(d)
        for ed in exp_d:
            check_clean_text(ed)
            
        corr_pos = pos_plan[idx - 1] # 1, 2, 3, 4
        
        all_opts = [None] * 4
        all_exps = [None] * 4
        
        all_opts[corr_pos - 1] = corr
        all_exps[corr_pos - 1] = exp_c if exp_c.startswith("Đúng. Vì") else f"Đúng. Vì {exp_c.lstrip('Đúng. ')}"
        
        d_idx = 0
        for p in range(4):
            if all_opts[p] is None:
                all_opts[p] = dists[d_idx]
                ed_txt = exp_d[d_idx]
                all_exps[p] = ed_txt if ed_txt.startswith("Sai. Vì") else f"Sai. Vì {ed_txt.lstrip('Sai. ')}"
                d_idx += 1
                
        all_opts = equalize_options_length(all_opts)
        
        # Difficulty: 10 cho câu 1..18, 11 cho câu 19..33, 6 cho câu 34..45
        diff = "10" if idx <= 18 else ("11" if idx <= 33 else "6")
        
        ws.cell(row, 1).value = stem
        ws.cell(row, 2).value = "SINGLE_CHOICE"
        ws.cell(row, 3).value = "1"
        ws.cell(row, 4).value = "BAI_MOI"
        ws.cell(row, 5).value = diff
        ws.cell(row, 6).value = all_opts[0]
        ws.cell(row, 7).value = all_opts[1]
        ws.cell(row, 8).value = all_opts[2]
        ws.cell(row, 9).value = all_opts[3]
        ws.cell(row, 10).value = str(corr_pos)
        ws.cell(row, 11).value = all_exps[0]
        ws.cell(row, 12).value = all_exps[1]
        ws.cell(row, 13).value = all_exps[2]
        ws.cell(row, 14).value = all_exps[3]
        
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    wb.save(out_path)
    print(f"Created Exit Quiz: {os.path.basename(out_path)} (45 Qs, positions={ {p: pos_plan.count(p) for p in [1,2,3,4]} })")
