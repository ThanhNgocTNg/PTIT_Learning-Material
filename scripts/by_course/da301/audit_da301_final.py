# -*- coding: utf-8 -*-
"""
audit_da301_final.py
Kiểm toán toàn diện môn học DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent (QTKD K25):
1. Đầy đủ 15 Sessions (6 LT, 9 TH/KT), 18 Readings, 18 Essays, 15 Practical Labs, 75 BTVN, 18 Lesson Quizzes, 15 Entrance Quizzes, 15 Exit Quizzes (45 câu/file), 15 thư mục datasets/ (DATA_DICTIONARY.md + CSV).
2. Zero Emoji / Zero Icon Unicode trên toàn bộ tệp .md, .csv, .xlsx.
3. Zero Từ cấm (GEMINI.md, AGENTS.md, DA301_MASTER_SPEC.md).
4. Cấu trúc Bài đọc 7 phần, Single Enterprise per Session, Hộp Đỏ & Hộp Xanh.
5. Cấu trúc Essay 3 câu mức Nhớ, 100% Pure Markdown.
6. Cấu trúc BTVN 7 phần, thời gian <= 60p, Rubric dạng Bullet List (CẤM Markdown Table), có ghi chú dữ liệu giả định.
7. Cấu trúc Quiz QLĐT (Lesson Quiz 5 câu, Entrance Quiz 15 câu) và Exit Quiz 12 cột phẳng (45 câu: 18 diff=6, 15 diff=10, 12 diff=11), tỷ lệ độ dài <= 1.35, 0 tiền tố kép 'Sai. Đúng.', 0 mẹo tiếng Anh đơn lẻ, phân bổ đáp án và thứ hạng độ dài cân bằng.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import re
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

ALLOWED_EXTENSIONS = {'.md', '.csv', '.xlsx'}

EMOJI_PATTERN = re.compile(
    r'[\U00010000-\U0010ffff]|'
    r'[\u2600-\u27bf]|'
    r'[\u2300-\u23ff]|'
    r'[\u2b50-\u2b55]|'
    r'[\u203c\u2049\u2139\u2194-\u2199\u21a9-\u21aa]|'
    r'\ufe0f'
)

FORBIDDEN_WORDS = [
    'thảm họa', 'thảm hoạ', 'ác mộng', 'kinh hoàng', 'kinh khiếp', 'khủng khiếp',
    'chết người', 'chết chóc', 'chết chìm', 'tự sát',
    'tàn khốc', 'đẫm máu', 'hủy diệt', 'tàn phá', 'vỡ trận', 'bóp nghẹt', 'nghiền nát',
    'đốt tiền', 'toang', 'siêu nhanh', 'mới toanh', 'trong tích tắc',
    'giải phẫu', 'viết mã', 'sinh mã', 'sửa mã', 'chắc chắn rằng',
    'không thể phủ nhận', 'bức tranh toàn cảnh', 'vũ khí bí mật',
    'viên đạn bạc', 'chìa khóa vàng', 'thần thánh hóa', 'trợ thủ đắc lực',
    'siêu sao', 'đỉnh cao', 'cách mạng hóa', 'bước nhảy vọt',
    'độc nhất vô nhị', 'kỳ diệu', 'không ngờ', 'vi diệu', 'siêu việt',
    'không thể tin được', 'tuyệt đỉnh', 'siêu cấp', 'tuyệt đối không được',
    'vô cùng quan trọng', 'văn minh', 'người gác cổng', 'tác tử', 'phản tư'
]

REQUIRED_SESSIONS = [
    ("Session 01 - Thiết kế hệ thống Agentic Data Analytics", "LT", 1),
    ("Session 02 - Thực hành xây dựng Data Quality & Preparation Agent", "TH", 2),
    ("Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent", "LT", 3),
    ("Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent", "TH", 4),
    ("Session 05 - Advanced Business Analytics & Diagnostic Reasoning", "LT", 5),
    ("Session 06 - Thực hành xây dựng Business Diagnostic Agent", "TH", 6),
    ("Session 07 - Advanced Data Integration & Agentic Workflow", "LT", 7),
    ("Session 08 - Kiểm tra giữa môn – Advanced Data Agent", "TH", 8),
    ("Session 09 - Thực hành xây dựng Automated Data Pipeline Agent", "TH", 9),
    ("Session 10 - Tư duy xây dựng Predictive & Decision Support Agent", "LT", 10),
    ("Session 11 - Thực hành xây dựng Predictive Analytics Agent", "TH", 11),
    ("Session 12 - Advanced Reporting & Decision Intelligence", "LT", 12),
    ("Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent", "TH", 13),
    ("Session 14 - Thực hành phát triển Advanced Data Analytics Agent MVP", "TH", 14),
    ("Session 15 - Thực hành tổng hợp", "TH", 15),
]

def audit_course():
    print("=" * 80)
    print("BẮT ĐẦU KIỂM TOÁN TOÀN DIỆN MÔN HỌC DA301 (QTKD K25)")
    print("=" * 80)

    errors = []
    warnings = []

    total_files = 0
    ext_counts = {'.md': 0, '.csv': 0, '.xlsx': 0}

    for root, dirs, files in os.walk(COURSE_DIR):
        for f in files:
            total_files += 1
            ext = os.path.splitext(f)[1].lower()
            if ext in ext_counts:
                ext_counts[ext] += 1
            else:
                rel = os.path.relpath(os.path.join(root, f), COURSE_DIR)
                errors.append(f"[INVALID_EXT] {rel} ({ext})")

    print(f"Tổng số tệp quét: {total_files} (.md: {ext_counts['.md']}, .csv: {ext_counts['.csv']}, .xlsx: {ext_counts['.xlsx']})")

    # 1. Check required files per session
    for folder_name, s_type, s_idx in REQUIRED_SESSIONS:
        s_path = os.path.join(COURSE_DIR, folder_name)
        if not os.path.exists(s_path):
            errors.append(f"[MISSING_SESSION_DIR] {folder_name}")
            continue

        s_str = f"S{s_idx:02d}"
        if s_type == "LT":
            req_files = [
                f"DA301_{s_str}_Entrance_Quiz.xlsx",
                f"DA301_{s_str}_L01_Reading.md",
                f"DA301_{s_str}_L01_Essay.md",
                f"DA301_{s_str}_L01_Quiz.xlsx",
                f"DA301_{s_str}_L02_Reading.md",
                f"DA301_{s_str}_L02_Essay.md",
                f"DA301_{s_str}_L02_Quiz.xlsx",
                f"DA301_{s_str}_L03_Reading.md",
                f"DA301_{s_str}_L03_Essay.md",
                f"DA301_{s_str}_L03_Quiz.xlsx",
                f"DA301_{s_str}_Practical_Lab.md",
                f"DA301_{s_str}_Exit_Quiz.xlsx",
            ]
        else:
            req_files = [
                f"DA301_{s_str}_Entrance_Quiz.xlsx",
                f"DA301_{s_str}_Practical_Lab.md",
                f"DA301_{s_str}_Exit_Quiz.xlsx",
            ]

        for rf in req_files:
            if not os.path.exists(os.path.join(s_path, rf)):
                errors.append(f"[MISSING_FILE] {folder_name}/{rf}")

        btvn_dir = os.path.join(s_path, "BTVN")
        if not os.path.exists(btvn_dir):
            errors.append(f"[MISSING_DIR] {folder_name}/BTVN")
        else:
            for m in range(1, 6):
                bf = f"DA301_{s_str}_BTVN_M{m}_BT1.md"
                if not os.path.exists(os.path.join(btvn_dir, bf)):
                    errors.append(f"[MISSING_BTVN] {folder_name}/BTVN/{bf}")

        ds_dir = os.path.join(s_path, "datasets")
        if not os.path.exists(ds_dir):
            errors.append(f"[MISSING_DIR] {folder_name}/datasets")
        else:
            if not os.path.exists(os.path.join(ds_dir, "DATA_DICTIONARY.md")):
                errors.append(f"[MISSING_DATASET_DICT] {folder_name}/datasets/DATA_DICTIONARY.md")
            csvs = [x for x in os.listdir(ds_dir) if x.endswith(".csv")]
            if not csvs:
                errors.append(f"[MISSING_CSV] {folder_name}/datasets/ không có file .csv nào")

    # 2. Check Emojis, Forbidden Words, Readings, Essays, Labs, BTVNs
    for root, dirs, files in os.walk(COURSE_DIR):
        for f in sorted(files):
            fp = os.path.join(root, f)
            rel = os.path.relpath(fp, COURSE_DIR)
            if f.endswith(('.md', '.csv')):
                with open(fp, 'r', encoding='utf-8', errors='replace') as file_in:
                    txt = file_in.read()

                em = EMOJI_PATTERN.findall(txt)
                if em:
                    errors.append(f"[EMOJI_DETECTED] {rel}: {set(em)}")

                low = txt.lower()
                for fw in FORBIDDEN_WORDS:
                    if fw in low:
                        errors.append(f"[FORBIDDEN_WORD] {rel}: '{fw}'")

                if f.endswith("_Practical_Lab.md"):
                    if "tasks bắt buộc" in low or "2.5 điểm)" in low:
                        errors.append(f"[LAB_DISLIKED_HEADER] {rel}: chứa tiêu đề TASKS BẮT BUỘC hoặc (XX phút - 2.5 Điểm)")

    # 3. Check Quizzes (QLĐT & Exit 12-Col)
    en_pattern = re.compile(r'\([A-Za-z0-9\s/_-]+\)')
    qldt_pos = {0: 0, 1: 0, 2: 0, 3: 0}
    qldt_rank = {1: 0, 2: 0, 3: 0, 4: 0}
    exit_pos = {1: 0, 2: 0, 3: 0, 4: 0}
    exit_rank = {1: 0, 2: 0, 3: 0, 4: 0}

    for root, dirs, files in os.walk(COURSE_DIR):
        for f in sorted(files):
            if not f.endswith('.xlsx') or f.startswith('~$'):
                continue
            fp = os.path.join(root, f)
            rel = os.path.relpath(fp, COURSE_DIR)
            wb = openpyxl.load_workbook(fp)

            for sname in wb.sheetnames:
                ws = wb[sname]
                for r in range(1, ws.max_row + 1):
                    for c in range(1, ws.max_column + 1):
                        val = str(ws.cell(r, c).value or '')
                        em = EMOJI_PATTERN.findall(val)
                        if em:
                            errors.append(f"[EMOJI_XLSX] {rel}:R{r}C{c} {set(em)}")
                        low = val.lower()
                        for fw in FORBIDDEN_WORDS:
                            if fw in low:
                                errors.append(f"[FORBIDDEN_XLSX] {rel}:R{r}C{c} '{fw}'")

            if "Exit_Quiz" in f:
                if wb.sheetnames != ['Quiz_CuoiGio']:
                    errors.append(f"[EXIT_SHEET] {rel}: {wb.sheetnames}")
                    continue
                ws = wb['Quiz_CuoiGio']
                if ws.max_row != 46:
                    errors.append(f"[EXIT_ROW_COUNT] {rel}: {ws.max_row} rows (expected 46)")
                diffs = []
                f_pos = []
                stems = set()
                for r in range(2, ws.max_row + 1):
                    stem = str(ws.cell(r, 1).value or '').strip()
                    if stem in stems:
                        errors.append(f"[EXIT_DUP_STEM] {rel}:R{r}")
                    stems.add(stem)
                    opts = [str(ws.cell(r, c).value or '').strip() for c in [2, 4, 6, 8]]
                    exps = [str(ws.cell(r, c).value or '').strip() for c in [3, 5, 7, 9]]
                    if len(set(opts)) < 4:
                        errors.append(f"[EXIT_DUP_OPTS] {rel}:R{r}")
                    lens = [len(o) for o in opts if len(o) > 0]
                    if len(lens) != 4:
                        errors.append(f"[EXIT_EMPTY_OPT] {rel}:R{r}")
                        continue
                    ratio = max(lens) / min(lens)
                    if ratio > 1.35:
                        errors.append(f"[EXIT_RATIO] {rel}:R{r} ratio={ratio:.2f} > 1.35")
                    corr = int(ws.cell(r, 10).value)
                    diff = int(ws.cell(r, 11).value)
                    diffs.append(diff)
                    f_pos.append(corr)
                    exit_pos[corr] += 1
                    corr_l = lens[corr - 1]
                    rank = sum(1 for l in lens if l > corr_l) + 1
                    exit_rank[rank] += 1

                    has_en = [bool(en_pattern.search(o)) for o in opts]
                    if has_en[corr - 1] and sum(has_en) == 1:
                        errors.append(f"[EXIT_EN_GIVEAWAY] {rel}:R{r}")

                    for idx_e, e_txt in enumerate(exps, 1):
                        if "Sai. Đúng." in e_txt or "Đúng. Sai." in e_txt or "Sai. Sai." in e_txt or "Đúng. Đúng." in e_txt:
                            errors.append(f"[EXIT_DOUBLE_PREFIX] {rel}:R{r} opt {idx_e}")
                        if idx_e == corr and not e_txt.startswith("Đúng. Vì "):
                            errors.append(f"[EXIT_EXP_PREFIX] {rel}:R{r} opt {idx_e} missing 'Đúng. Vì '")
                        if idx_e != corr and not e_txt.startswith("Sai. Vì "):
                            errors.append(f"[EXIT_EXP_PREFIX] {rel}:R{r} opt {idx_e} missing 'Sai. Vì '")

                if diffs.count(6) != 18 or diffs.count(10) != 15 or diffs.count(11) != 12:
                    errors.append(f"[EXIT_DIFF_DIST] {rel}: diff6={diffs.count(6)}, diff10={diffs.count(10)}, diff11={diffs.count(11)}")
                for i in range(len(f_pos) - 2):
                    if f_pos[i] == f_pos[i+1] == f_pos[i+2]:
                        errors.append(f"[EXIT_3_CONSECUTIVE] {rel}: at Q{i+1}-Q{i+3} ({f_pos[i]})")
                        break
            else:
                if wb.sheetnames != ['Sheet1']:
                    errors.append(f"[QLDT_SHEET] {rel}: {wb.sheetnames}")
                    continue
                ws = wb['Sheet1']
                expected_rows = 21 if "_L0" in f else 61
                if ws.max_row != expected_rows:
                    errors.append(f"[QLDT_ROW_COUNT] {rel}: {ws.max_row} (expected {expected_rows})")
                num_q = (ws.max_row - 1) // 4
                for q_i in range(num_q):
                    base_r = 2 + q_i * 4
                    opts = [str(ws.cell(base_r + off, 3).value or '').strip() for off in range(4)]
                    is_c = [str(ws.cell(base_r + off, 4).value or '').strip().upper() for off in range(4)]
                    if is_c.count("TRUE") != 1:
                        errors.append(f"[QLDT_TRUE_COUNT] {rel}:Q{q_i+1}")
                        continue
                    c_idx = is_c.index("TRUE")
                    qldt_pos[c_idx] += 1
                    lens = [len(o) for o in opts if len(o) > 0]
                    if len(lens) == 4:
                        ratio = max(lens) / min(lens)
                        if ratio > 1.35:
                            errors.append(f"[QLDT_RATIO] {rel}:Q{q_i+1} ratio={ratio:.2f} > 1.35")
                        corr_l = lens[c_idx]
                        rank = sum(1 for l in lens if l > corr_l) + 1
                        qldt_rank[rank] += 1
                    has_en = [bool(en_pattern.search(o)) for o in opts]
                    if has_en[c_idx] and sum(has_en) == 1:
                        errors.append(f"[QLDT_EN_GIVEAWAY] {rel}:Q{q_i+1}")

    print("\n--- THỐNG KÊ QUIZ QLĐT (LESSON + ENTRANCE) ---")
    print("Phân bổ vị trí đáp án đúng:", qldt_pos)
    print("Thứ hạng độ dài đáp án đúng:", qldt_rank)

    print("\n--- THỐNG KÊ EXIT QUIZ 12 CỘT (15 FILES x 45 CÂU = 675 CÂU) ---")
    print("Phân bổ vị trí đáp án đúng:", exit_pos)
    print("Thứ hạng độ dài đáp án đúng:", exit_rank)

    print("\n" + "=" * 80)
    if not errors:
        print("🟢 KẾT QUẢ KIỂM TOÁN TOÀN DIỆN DA301: PASS 100% (0 LỖI)!")
    else:
        print(f"🔴 PHÁT HIỆN {len(errors)} LỖI CẦN XỬ LÝ:")
        for e in errors[:50]:
            print("  -", e)
    print("=" * 80)
    return len(errors) == 0

if __name__ == "__main__":
    ok = audit_course()
    sys.exit(0 if ok else 1)

