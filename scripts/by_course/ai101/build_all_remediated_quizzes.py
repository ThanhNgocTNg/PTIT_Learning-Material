# -*- coding: utf-8 -*-
"""
build_all_remediated_quizzes.py
================================================================================
Master Builder & Zero-Violation Psychometric Validator for ALL 25 AI101 Quizzes:
  - 15 Lesson Quizzes (5 questions each = 75 questions, 16 flat columns)
  - 10 Exit Quizzes (45 questions each = 450 questions, 14 flat columns)
Total: 525 questions strictly adhering to:
  - AI101_NHAN_XET_TON_DONG.md
  - QUY_CHUAN_TU_NGU_HOC_THUAT.md
  - AGENTS.md (no entrance quizzes, strict templates, distinct per-option explanations, max/min <= 1.35)
================================================================================
"""
import os
import sys
import re
import copy
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import (
    build_lesson_quiz,
    build_exit_quiz,
    LESSON_TEMPLATE,
    EXIT_TEMPLATE,
    COURSE_DIR,
    BASE_DIR,
    BACKUP_ROOT,
)
from audit_against_feedback_report import STRICT_FORBIDDEN_WORDS, ABSURD_QUIZ_DISTRACTOR_PATTERNS

# Import data sources
from remediated_quiz_data_s01_s05 import (
    REMEDIATED_LESSON_QUIZZES,
    REMEDIATED_EXIT_S01,
    REMEDIATED_EXIT_S02,
)
import remediated_quiz_data_s06_s10 as d_s06_s10
import exit_s01_s05_data_s03 as d_s03
import exit_s01_s05_data_s04 as d_s04
import exit_s01_s05_data_s05 as d_s05
import exit_s06_s10_s08 as d_s08
import exit_s06_s10_s09 as d_s09
import exit_s06_s10_s10 as d_s10


def clean_text_replacements(text: str) -> str:
    # 1. Bịa đặt -> tự suy diễn
    text = re.sub(r"\bbịa đặt\b", "tự suy diễn", text, flags=re.I)
    text = re.sub(r"\bBịa đặt\b", "Tự suy diễn", text)
    # 2. Nhồi nhét -> dồn nén quá mức
    text = re.sub(r"\bnhồi nhét\b", "dồn nén quá mức", text, flags=re.I)
    text = re.sub(r"\bNhồi nhét\b", "Dồn nén quá mức", text)
    text = re.sub(r"\bnhồi thêm\b", "chèn thêm", text, flags=re.I)
    # 3. Mù quáng -> thiếu kiểm chứng thực tế
    text = re.sub(r"\bmù quáng\b", "thiếu kiểm chứng thực tế", text, flags=re.I)
    text = re.sub(r"\bMù quáng\b", "Thiếu kiểm chứng thực tế", text)
    # 4. Cụt lủn -> quá ngắn gọn sơ sài
    text = re.sub(r"\bcụt lủn\b", "quá ngắn gọn sơ sài", text, flags=re.I)
    text = re.sub(r"\bCụt lủn\b", "Quá ngắn gọn sơ sài", text)
    # 5. Học vẹt -> suy luận máy móc
    text = re.sub(r"\bhọc vẹt\b", "suy luận máy móc", text, flags=re.I)
    text = re.sub(r"\bHọc vẹt\b", "Suy luận máy móc", text)
    # 6. Ép khách / ép mua -> áp đặt khách hàng / thúc đẩy mua
    text = re.sub(r"\bép khách\b", "áp đặt khách hàng", text, flags=re.I)
    text = re.sub(r"\bÉp khách\b", "Áp đặt khách hàng", text)
    text = re.sub(r"\bép mua\b", "thúc đẩy mua", text, flags=re.I)
    text = re.sub(r"\bÉp mua\b", "Thúc đẩy mua", text)
    # 7. Quên sạch -> mất hoàn toàn
    text = re.sub(r"\bquên sạch\b", "mất hoàn toàn", text, flags=re.I)
    text = re.sub(r"\bQuên sạch\b", "Mất hoàn toàn", text)
    # 8. Sếp -> cấp trên
    text = re.sub(r"\bsếp\b", "cấp trên", text, flags=re.I)
    text = re.sub(r"\bSếp\b", "Cấp trên", text)
    # 9. Cãi tay đôi -> tranh cãi gay gắt
    text = re.sub(r"\bcãi tay đôi\b", "tranh cãi gay gắt", text, flags=re.I)
    text = re.sub(r"\bCãi tay đôi\b", "Tranh cãi gay gắt", text)
    return text


def clean_question_tuple(diff, q, ans, exp):
    q_clean = clean_text_replacements(q)
    ans_clean = [clean_text_replacements(a) for a in ans]
    exp_clean = [clean_text_replacements(e) for e in exp]
    return (diff, q_clean, ans_clean, exp_clean)


def prepare_exit_s02():
    raw = copy.deepcopy(REMEDIATED_EXIT_S02)
    qlist = []
    for idx, (diff, q, ans, exp) in enumerate(raw, 1):
        if idx == 36:
            ans[0] = "Xây khung câu lệnh điền khuyết chuẩn hóa sẵn Role thương hiệu, Constraints bảo mật và Output Format, nhân viên chỉ cần điền Context đơn hàng và Task cụ thể."
        qlist.append(clean_question_tuple(diff, q, ans, exp))
    return qlist


def prepare_exit_s03():
    qlist = []
    for diff, q, ans, exp in d_s03.QUESTIONS_S03:
        qlist.append(clean_question_tuple(diff, q, ans, exp))
    return qlist


def prepare_exit_s04():
    qlist = []
    for diff, q, ans, exp in d_s04.QUESTIONS_S04:
        qlist.append(clean_question_tuple(diff, q, ans, exp))
    return qlist


def prepare_exit_s05():
    raw = copy.deepcopy(d_s05.QUESTIONS_S05)
    qlist = []
    for idx, (diff, q, ans, exp) in enumerate(raw, 1):
        if idx == 30:
            ans[0] = "Khuyến khích AI tự suy diễn điểm thu gom ngoài danh sách thí điểm, khiến khách mang vỏ hộp tới nơi không có thùng nhận tái chế."
        qlist.append(clean_question_tuple(diff, q, ans, exp))
    return qlist


def prepare_exit_s08():
    raw = copy.deepcopy(d_s08.QUESTIONS_S08)
    qlist = []
    for idx, (diff, q, ans, exp) in enumerate(raw, 1):
        # Q24 replacement (realistic retail distractors)
        if idx == 24:
            ans[0] = "Thiếu điều kiện gốc xác nhận sản phẩm phải được mua trên hệ thống CellphoneS (có hóa đơn/lịch sử mua hàng hợp lệ tại hệ thống)"
            ans[1] = "Thiếu quy định khách hàng bắt buộc phải xuất trình thẻ hội viên VIP hạng Kim cương phát hành trên ứng dụng thì mới được hỗ trợ"
            ans[2] = "Thiếu điều khoản yêu cầu khách phải mua thêm gói bảo hành rơi vỡ mở rộng tại thời điểm mua mới được áp dụng chính sách đổi máy"
            ans[3] = "Thiếu bước kiểm tra số chu kỳ sạc pin trên thiết bị phải dưới mười lần thì kỹ thuật viên mới được phép lập biên bản đổi trả mới"
            exp[0] = "Đúng. Vì chính sách 1 đổi 1 trong 30 ngày của nhà bán lẻ chỉ áp dụng cho thiết bị xuất bán từ chính hệ thống CellphoneS; bỏ quên điều kiện xuất xứ mua hàng là lỗi lớn."
            exp[1] = "Sai. Vì quyền lợi đổi trả lỗi kỹ thuật áp dụng công bằng cho toàn bộ người mua hợp lệ, không phân biệt hạng thẻ thành viên VIP."
            exp[2] = "Sai. Vì chính sách 30 ngày đổi mới do lỗi nhà sản xuất là chế độ bảo hành mặc định có sẵn, không bắt buộc mua thêm bảo hành rơi vỡ."
            exp[3] = "Sai. Vì lỗi liệt cảm ứng màn hình là lỗi phần cứng do nhà sản xuất, không căn cứ vào số chu kỳ sạc pin của máy."
        # Q31 replacement
        elif idx == 31:
            ans[2] = "Tác giả viết Instructions dễ mắc định kiến chủ quan nên thường vô tình bỏ qua các kịch bản ngoại lệ do chính mình chưa lường hết"
            exp[2] = "Sai. Vì tác giả Instructions dễ bỏ sót các cách hỏi bất thường của người dùng ngoài luồng tư duy quen thuộc của mình."
        elif idx == 40:
            exp[3] = "Sai. Vì xóa đập đi xây lại vội vàng thiếu kiểm chứng sẽ làm mất các cấu hình đã chạy tốt và tốn gấp nhiều lần thời gian."
        qlist.append(clean_question_tuple(diff, q, ans, exp))
    return qlist


def prepare_exit_s09():
    raw = copy.deepcopy(d_s09.QUESTIONS_S09)
    qlist = []
    for idx, (diff, q, ans, exp) in enumerate(raw, 1):
        # Q17 replacement (paperwork distractor)
        if idx == 17:
            ans[2] = "Bản sao kê chi tiết toàn bộ lịch sử biến động số dư tài khoản ngân hàng cá nhân trong ba năm liên tiếp của người mua hàng"
            exp[2] = "Sai. Vì sao kê tài khoản cá nhân ba năm là dữ liệu tài chính nhạy cảm không cần thiết cho việc đối soát trừ tiền giao dịch."
        # Q41 replacement (Latin distractor)
        elif idx == 41:
            ans[2] = "Vòng 1 chỉ kiểm tra tốc độ trả lời trên một máy tính; Vòng 2 ngắt kết nối mạng Internet để đo khả năng ghi nhớ thông tin ngoại tuyến"
            exp[2] = "Sai. Vì trợ lý AI vận hành trên nền tảng đám mây nên ngắt mạng ngoại tuyến không phản ánh đúng điều kiện kiểm thử thực tế."
        # Q44 replacement (poem distractor)
        elif idx == 44:
            ans[3] = "Tổng số lượt tải ứng dụng mới của người dùng tại các vùng nông thôn trong suốt thời gian diễn ra chiến dịch tiếp thị mùa vụ hè"
            exp[3] = "Sai. Vì số lượt tải ứng dụng thuộc về chỉ số tiếp thị tăng trưởng người dùng, không phản ánh chất lượng giải quyết vấn đề của chatbot."
        qlist.append(clean_question_tuple(diff, q, ans, exp))
    return qlist


def prepare_exit_s10():
    raw = copy.deepcopy(d_s10.QUESTIONS_S10)
    qlist = []
    for idx, (diff, q, ans, exp) in enumerate(raw, 1):
        if idx == 32:
            q = "Tại sao trong bảng tiêu chí nghiệm thu Final Project, lỗi 'Tự suy diễn con số khuyến mãi hoặc cam kết bồi thường ngoài tài liệu' thường bị tính là lỗi nghiêm trọng (Critical Fail)?"
            ans[0] = "Văn phong lịch sự khiến khách hàng tin con số sai lệch là thật, dẫn đến khiếu nại tài chính và làm giảm uy tín thương hiệu"
            ans[1] = "Vì các mô hình ngôn ngữ lớn không bao giờ có khả năng soạn thảo được lời chào hỏi giao tiếp lịch sự bằng tiếng Việt chuẩn mực"
            ans[2] = "Vì khách hàng đi siêu thị chỉ muốn nhận những câu phản hồi ngắn gọn cộc lốc mà không cần giải thích chi tiết nguồn gốc quy định"
            ans[3] = "Vì mọi lỗi sai chính tả dấu hỏi ngã đều gây thiệt hại tài chính lớn hơn gấp mười lần so với việc báo sai mức tiền đền bù"
        qlist.append(clean_question_tuple(diff, q, ans, exp))
    return qlist


def main():
    print("=" * 80)
    print("XÂY DỰNG VÀ XUẤT BẢN TOÀN BỘ 25 QUIZ MÔN AI101 (15 LESSON + 10 EXIT QUIZZES)")
    print("=" * 80)

    # --------------------------------------------------------------------------
    # 1. Gather all 15 Lesson Quizzes
    # --------------------------------------------------------------------------
    lesson_quizzes = {}
    for (s, l), (rel, seed, qlist) in REMEDIATED_LESSON_QUIZZES.items():
        lesson_quizzes[(s, l)] = (rel, seed, qlist)

    s06_s07_lesson_defs = [
        (("S06", "L01"), r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_L01_Quiz.xlsx", 601, d_s06_s10.S06_L01_QUIZ),
        (("S06", "L02"), r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_L02_Quiz.xlsx", 602, d_s06_s10.S06_L02_QUIZ),
        (("S06", "L03"), r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_L03_Quiz.xlsx", 603, d_s06_s10.S06_L03_QUIZ),
        (("S07", "L01"), r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_L01_Quiz.xlsx", 701, d_s06_s10.S07_L01_QUIZ),
        (("S07", "L02"), r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_L02_Quiz.xlsx", 702, d_s06_s10.S07_L02_QUIZ),
        (("S07", "L03"), r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_L03_Quiz.xlsx", 703, d_s06_s10.S07_L03_QUIZ),
    ]
    for key, rel, seed, qlist in s06_s07_lesson_defs:
        lesson_quizzes[key] = (rel, seed, qlist)

    assert len(lesson_quizzes) == 15, f"Expected 15 lesson quizzes, got {len(lesson_quizzes)}"

    # --------------------------------------------------------------------------
    # 2. Gather all 10 Exit Quizzes
    # --------------------------------------------------------------------------
    exit_quizzes = [
        ("S01", r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_Exit_Quiz.xlsx", REMEDIATED_EXIT_S01, (12, 11, 11, 11), 101),
        ("S02", r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_Exit_Quiz.xlsx", prepare_exit_s02(), (11, 12, 11, 11), 202),
        ("S03", r"Session 03 - Thực hành Prompting cơ bản\Quiz\AI101_S03_Exit_Quiz.xlsx", prepare_exit_s03(), (11, 11, 12, 11), 303),
        ("S04", r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_Exit_Quiz.xlsx", prepare_exit_s04(), (11, 11, 11, 12), 404),
        ("S05", r"Session 05 - Thực hành Prompting nâng cao\Quiz\AI101_S05_Exit_Quiz.xlsx", prepare_exit_s05(), (11, 12, 11, 11), 505),
        ("S06", r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_Exit_Quiz.xlsx", d_s06_s10.QUESTIONS_S06, (11, 11, 12, 11), 606),
        ("S07", r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_Exit_Quiz.xlsx", d_s06_s10.QUESTIONS_S07, (11, 11, 11, 12), 707),
        ("S08", r"Session 08 - Thực hành xây dựng AI Chatbot cơ bản\Quiz\AI101_S08_Exit_Quiz.xlsx", prepare_exit_s08(), (12, 11, 11, 11), 808),
        ("S09", r"Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot\Quiz\AI101_S09_Exit_Quiz.xlsx", prepare_exit_s09(), (11, 12, 11, 11), 909),
        ("S10", r"Session 10 - Thực hành cuối môn\Quiz\AI101_S10_Exit_Quiz.xlsx", prepare_exit_s10(), (11, 11, 12, 11), 1010),
    ]
    assert len(exit_quizzes) == 10, f"Expected 10 exit quizzes, got {len(exit_quizzes)}"

    # --------------------------------------------------------------------------
    # 3. Pre-flight in-memory validation of ALL 525 questions
    # --------------------------------------------------------------------------
    print("\n--- BƯỚC 1: TIỀN KIỂM ĐỊNH TÂM TRẮC HỌC IN-MEMORY TRÊN TOÀN BỘ 525 CÂU HỎI ---")
    preflight_errors = []

    # Check 15 Lesson Quizzes
    for (s, l), (rel, seed, qlist) in lesson_quizzes.items():
        assert len(qlist) == 5, f"{s}_{l}: expected 5 questions"
        for qidx, (stem, opts) in enumerate(qlist, 1):
            txt = stem + " " + " ".join(opts)
            for fw in STRICT_FORBIDDEN_WORDS:
                if re.search(r"\b" + re.escape(fw) + r"\b", txt, re.I):
                    preflight_errors.append(f"Lesson {s}_{l} Q{qidx}: forbidden word '{fw}'")
            for pat in ABSURD_QUIZ_DISTRACTOR_PATTERNS:
                for opt in opts:
                    if re.search(pat, opt, re.I):
                        preflight_errors.append(f"Lesson {s}_{l} Q{qidx}: absurd pattern '{pat}' in opt '{opt}'")
            ratio = max(len(o) for o in opts) / min(len(o) for o in opts)
            if ratio > 1.35:
                preflight_errors.append(f"Lesson {s}_{l} Q{qidx}: ratio {ratio:.3f} > 1.35")

    # Check 10 Exit Quizzes
    all_exit_stems = set()
    for s_name, rel, qlist, counts, seed in exit_quizzes:
        assert len(qlist) == 45, f"{s_name}: expected 45 questions"
        for qidx, (diff, q, ans, exp) in enumerate(qlist, 1):
            # Check unique question stems
            stem_norm = re.sub(r"\s+", " ", q.strip().lower())
            if stem_norm in all_exit_stems:
                preflight_errors.append(f"Exit {s_name} Q{qidx}: duplicate stem across course")
            all_exit_stems.add(stem_norm)

            txt = q + " " + " ".join(ans) + " " + " ".join(exp)
            for fw in STRICT_FORBIDDEN_WORDS:
                if re.search(r"\b" + re.escape(fw) + r"\b", txt, re.I):
                    preflight_errors.append(f"Exit {s_name} Q{qidx}: forbidden word '{fw}'")
            for pat in ABSURD_QUIZ_DISTRACTOR_PATTERNS:
                for opt in ans:
                    if re.search(pat, opt, re.I):
                        preflight_errors.append(f"Exit {s_name} Q{qidx}: absurd pattern '{pat}' in opt '{opt}'")
            ratio = max(len(a) for a in ans) / min(len(a) for a in ans)
            if ratio > 1.35:
                preflight_errors.append(f"Exit {s_name} Q{qidx}: ratio {ratio:.3f} > 1.35")

    if preflight_errors:
        print(f"CẢNH BÁO TIỀN KIỂM ĐỊNH: Phát hiện {len(preflight_errors)} lỗi:")
        for err in preflight_errors[:20]:
            print("  -", err)
        if len(preflight_errors) > 20:
            print(f"  ... và {len(preflight_errors) - 20} lỗi khác.")
        sys.exit(1)
    else:
        print("  -> TIỀN KIỂM ĐỊNH PASS 100%: 525 câu hỏi sạch hoàn toàn, 0 từ cấm, 0 nhiễu vô lý, tỷ lệ <= 1.35!")

    # --------------------------------------------------------------------------
    # 4. Build and Write All 25 Quizzes
    # --------------------------------------------------------------------------
    print("\n--- BƯỚC 2: XUẤT BẢN TOÀN BỘ 25 TỆP .XLSX LÊN HỆ THỐNG LMS ---")

    # 15 Lesson Quizzes
    print("  [1/2] Đang xây dựng 15 Lesson Quizzes (16 cột phẳng, xóa sạch cột 8..15)...")
    for (s, l), (rel, seed, qlist) in sorted(lesson_quizzes.items()):
        out_path, pos_cnt = build_lesson_quiz(rel, qlist, seed=seed)
        print(f"    - {s}_{l} Quiz: {pos_cnt} -> {rel}")

    # 10 Exit Quizzes
    print("\n  [2/2] Đang xây dựng 10 Exit Quizzes (14 cột phẳng, 45 câu độc lập, 2 sheet)...")
    for s_name, rel, qlist, counts, seed in exit_quizzes:
        out_path, pos_cnt = build_exit_quiz(rel, qlist, counts=counts, seed=seed)
        print(f"    - {s_name} Exit Quiz (45 câu): {pos_cnt} -> {rel}")

    print("\n" + "=" * 80)
    print("HOÀN TẤT XUẤT BẢN 25 QUIZ CHUẨN LMS CHO MÔN AI101!")
    print("=" * 80)


if __name__ == "__main__":
    main()
