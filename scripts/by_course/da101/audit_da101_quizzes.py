from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, glob, re, openpyxl
from collections import Counter

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

EXPECTED_LESSON_HEADERS = [
    'question_content', 'type', 'points',
    'answer_1', 'answer_2', 'answer_3', 'answer_4', 'answer_5', 'answer_6',
    'right_1', 'right_2', 'right_3', 'right_4', 'right_5', 'right_6', 'isCorrect'
]
EXPECTED_EXIT_HEADERS = [
    'question_content', 'type', 'points', 'category', 'difficulty',
    'answer_1', 'answer_2', 'answer_3', 'answer_4', 'isCorrect',
    'explanation_1', 'explanation_2', 'explanation_3', 'explanation_4'
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\U00002702-\U000027B0"
    "\U00002600-\U000026FF"
    "]+", flags=re.UNICODE
)

FORBIDDEN_WORDS = [
    'đột phá', 'bùng nổ', 'tối thượng', 'thần thánh', 'bí kíp', 'tuyệt chiêu',
    'siêu đỉnh', 'hết nước chấm', 'chân ái', 'đỉnh cao', 'vô đối', 'bá đạo',
    'xịn sò', 'cực phẩm', 'khủng khiếp'
]

def audit_all():
    files = sorted(glob.glob(os.path.join(BASE, 'Session *', 'Quiz', '*.xlsx')))
    print(f"Auditing {len(files)} files...\n")
    total_issues = 0
    for f in files:
        rel = os.path.relpath(f, BASE)
        is_exit = '_Exit_Quiz.xlsx' in os.path.basename(f)
        wb = openpyxl.load_workbook(f, data_only=True)
        issues = []
        if 'Template Import Quiz' not in wb.sheetnames:
            issues.append(f"Missing 'Template Import Quiz' sheet (has {wb.sheetnames})")
            continue
        if is_exit and 'Huong dan' not in wb.sheetnames:
            issues.append(f"Missing 'Huong dan' sheet (has {wb.sheetnames})")
        ws = wb['Template Import Quiz']
        rows = list(ws.iter_rows(values_only=True))
        headers = [str(c).strip() if c is not None else '' for c in rows[0]]
        # trim trailing empty headers
        while headers and headers[-1] == '':
            headers.pop()
        exp_h = EXPECTED_EXIT_HEADERS if is_exit else EXPECTED_LESSON_HEADERS
        if headers != exp_h:
            issues.append(f"Header mismatch: got {headers}")
        data_rows = [r for r in rows[1:] if any(c is not None and str(c).strip() != '' for c in r)]
        exp_n = 45 if is_exit else 5
        if len(data_rows) != exp_n:
            issues.append(f"Row count {len(data_rows)} != {exp_n}")

        ans_dist = Counter()
        diff_dist = Counter()
        cat_dist = Counter()
        prev_ans = []
        consec_3 = []

        for idx, r in enumerate(data_rows, 1):
            q = str(r[0] or '').strip()
            qtype = str(r[1] or '').strip()
            pts = r[2]
            if is_exit:
                cat = str(r[3] or '').strip()
                diff = str(r[4] or '').strip()
                answers = [str(r[5+i] or '').strip() for i in range(4)]
                isc = str(r[9] or '').strip()
                expls = [str(r[10+i] or '').strip() for i in range(4)]
                cat_dist[cat] += 1
                diff_dist[diff] += 1
            else:
                answers = [str(r[3+i] or '').strip() for i in range(4)]
                isc = str(r[15] or '').strip()
                expls = []

            if not q:
                issues.append(f"Q{idx}: empty question")
            if qtype != 'SINGLE_CHOICE':
                issues.append(f"Q{idx}: type={qtype}")
            if isc not in {'1', '2', '3', '4'}:
                issues.append(f"Q{idx}: invalid isCorrect={isc}")
            else:
                ans_dist[isc] += 1
                if len(prev_ans) >= 2 and prev_ans[-1] == isc and prev_ans[-2] == isc:
                    consec_3.append(idx)
                prev_ans.append(isc)

            # Check answer lengths
            lens = [len(a) for a in answers]
            if min(lens) == 0:
                issues.append(f"Q{idx}: empty answer")
            else:
                ratio = max(lens) / min(lens)
                if ratio > 1.35:
                    issues.append(f"Q{idx}: length ratio {ratio:.2f} > 1.35 ({lens})")

            # Check emoji & forbidden words
            all_text = " ".join([q] + answers + expls)
            if EMOJI_RE.search(all_text):
                issues.append(f"Q{idx}: emoji detected")
            low = all_text.lower()
            for fw in FORBIDDEN_WORDS:
                if fw in low:
                    issues.append(f"Q{idx}: forbidden word '{fw}'")

            # Check explanations for Exit Quiz
            if is_exit:
                if len(set(expls)) < 4:
                    issues.append(f"Q{idx}: duplicate explanations")
                for ei, ex in enumerate(expls, 1):
                    if not ex:
                        issues.append(f"Q{idx}: empty explanation_{ei}")
                    if re.search(r'(Sai\.\s*Đúng\.|Đúng\.\s*Sai\.)', ex, re.I):
                        issues.append(f"Q{idx}: double prefix in explanation_{ei}")
                    if isc in {'1','2','3','4'}:
                        if str(ei) == isc and not ex.startswith('Đúng'):
                            issues.append(f"Q{idx}: correct explanation_{ei} does not start with 'Đúng': {ex[:40]}")
                        if str(ei) != isc and not ex.startswith('Sai'):
                            issues.append(f"Q{idx}: wrong explanation_{ei} does not start with 'Sai': {ex[:40]}")

            # Check long stem in lesson quiz
            if not is_exit and len(q) > 210:
                issues.append(f"Q{idx}: long lesson stem ({len(q)} chars)")

        if consec_3:
            issues.append(f"3+ consecutive same answers at Q{consec_3}")
        if is_exit:
            if dict(diff_dist) != {'10': 18, '11': 15, '6': 12}:
                issues.append(f"Difficulty dist mismatch: {dict(diff_dist)}")
            if dict(cat_dist) != {'BAI_MOI': 45}:
                issues.append(f"Category dist mismatch: {dict(cat_dist)}")
            for k in ['1', '2', '3', '4']:
                pct = ans_dist[k] / 45 * 100
                if pct < 18 or pct > 33.4:
                    issues.append(f"Unbalanced answer dist: {dict(ans_dist)}")
                    break

        if issues:
            total_issues += len(issues)
            print(f"[ISSUES] {rel} ({len(issues)} issues)")
            for iss in issues:
                print(f"   - {iss}")
        else:
            print(f"[OK] {rel} | dist={dict(sorted(ans_dist.items()))}")

    print(f"\nTotal technical issues found: {total_issues}")

if __name__ == '__main__':
    audit_all()
