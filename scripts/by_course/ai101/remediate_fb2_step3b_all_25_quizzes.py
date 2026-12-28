# -*- coding: utf-8 -*-
"""
remediate_fb2_step3b_all_25_quizzes.py
================================================================================
Đồng bộ hóa và xuất bản toàn bộ 25 tệp Quiz (.xlsx) của môn AI101 - AI Foundation
(15 Lesson Quizzes × 5 câu = 75 câu 16 cột phẳng + 10 Exit Quizzes × 45 câu = 450 câu 14 cột phẳng;
tổng cộng 525 câu hỏi) theo đúng 100% yêu cầu Feedback vòng 2:
1. Thay thế 100% tên doanh nghiệp thật, nhãn hàng con, chương trình hội viên và mã hồ sơ
   sang 10 Doanh nghiệp giả định chuẩn hóa.
2. Cập nhật câu hỏi đánh giá trực tiếp các kiến thức cốt lõi mới bổ sung:
   - Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 & phân biệt Giả danh hóa vs. Ẩn danh hóa (S01_L03)
   - Kỹ thuật Chain-of-Thought (CoT - Wei et al., 2022) đặt suy luận trước kết luận (S04_L01)
   - Hai nhóm ảo giác Nội tại (Intrinsic) vs. Ngoại lai (Extrinsic) theo Ji et al. (2023) (S04_L03)
   - Tiền lệ pháp lý thực tế Moffatt v. Air Canada (2024) về trách nhiệm phát ngôn Chatbot (S06_L03)
   - Cổng nghiệm thu Zero-Tolerance (100% ca đối kháng tài chính) & chuyển tiếp đúng = PASS (S07_L03)
3. Tiền kiểm định tâm trắc học 100% (max/min <= 1.35, 0 từ cấm, 0 nhiễu vô lý, 0 trùng lặp, 0 công ty thật cũ).
================================================================================
"""

import copy
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import build_all_remediated_quizzes as bq
import remediated_quiz_data_s06_s10 as d_s06_s10
from audit_against_feedback_report import (
    ABSURD_QUIZ_DISTRACTOR_PATTERNS,
    STRICT_FORBIDDEN_WORDS,
)
from quiz_engine import build_exit_quiz, build_lesson_quiz
from remediate_fb2_step3a_btth_and_btvn import apply_common_replacements
from remediated_quiz_data_s01_s05 import (
    REMEDIATED_EXIT_S01,
    REMEDIATED_LESSON_QUIZZES,
)

OLD_REAL_COMPANIES_REGEX = re.compile(
    r"\b(?:FPT|Long Châu|Long Chau|Coolmate|Fastech|Highlands|Thế Giới Di Động|Điện Máy Xanh|MWG|"
    r"Vinamilk|GHTK|Giao Hàng Tiết Kiệm|PNJ|CellphoneS|Smember|WinCommerce|WinMart|MEATDeli|"
    r"Masan|Chin-Su|Chin-su|Nam Ngư|Omachi|Phúc Long)\b",
    flags=re.I,
)


def transform_quiz_text(text: str) -> str:
    t = bq.clean_text_replacements(text)
    t = apply_common_replacements(t)
    # Shift senior titles in quiz stems cleanly without distorting option length ratios
    t = t.replace("Giám đốc sản phẩm của UrbanMate", "Nhóm `Marketing Intern` của UrbanMate")
    t = t.replace("trưởng phòng muốn phân loại", "nhóm `Business Analyst Intern` cần phân loại")
    t = t.replace("Trưởng phòng CSKH", "Nhóm `QA Junior` CSKH")
    return t


def rebalance_if_needed(opts: list[str]) -> list[str]:
    """
    Nếu việc đổi tên thương hiệu ngắn (như PNJ -> Aurelia Jewelry) làm 1 phương án dài hơn
    vượt nhẹ ngưỡng 1.35, tinh chỉnh từ ngữ đồng nghĩa tự nhiên để đưa tỷ lệ về <= 1.34.
    """
    out = list(opts)
    ratio = max(len(o) for o in out) / min(len(o) for o in out)
    if ratio <= 1.35:
        return out

    # Các phép rút gọn đồng nghĩa tự nhiên trên phương án dài nhất
    shorten_pairs = [
        ("Thương hiệu trang sức giả định Aurelia Jewelry", "Aurelia Jewelry"),
        ("Doanh nghiệp giao vận thương mại điện tử giả định SwiftPost", "SwiftPost"),
        ("Hệ thống bán lẻ thiết bị công nghệ giả định DigiPlus", "hệ thống DigiPlus"),
        ("Hệ thống bán lẻ tiêu dùng giả định FreshMart", "hệ thống FreshMart"),
        ("Công ty Dinh dưỡng giả định NutriPure", "công ty NutriPure"),
        ("Aurelia Jewelry", "hệ thống Aurelia"),
        ("NovaCare Retail", "NovaCare"),
        ("VinaHorizon Group", "VinaHorizon"),
        ("trong trường hợp này", "ở tình huống này"),
        ("một cách hoàn toàn", "hoàn toàn"),
        ("ngay lập tức", "ngay"),
    ]
    lengthen_Loaders = [
        ("hệ thống.", "hệ thống doanh nghiệp."),
        ("quy định.", "quy định chính thức."),
        ("khách hàng.", "khách hàng thực tế."),
        ("tài liệu.", "tài liệu quy chế gốc."),
        ("dữ liệu.", "dữ liệu đầu vào chuẩn."),
        ("kết quả.", "kết quả đầu ra cuối cùng."),
    ]

    for _ in range(6):
        lens = [len(o) for o in out]
        if max(lens) / min(lens) <= 1.345:
            break
        max_i = lens.index(max(lens))
        min_i = lens.index(min(lens))
        changed = False
        for a, b in shorten_pairs:
            if a in out[max_i] and len(a) > len(b):
                out[max_i] = out[max_i].replace(a, b, 1)
                changed = True
                break
        if not changed:
            if out[min_i].endswith("."):
                out[min_i] = out[min_i][:-1] + " trong thực tế vận hành."
            else:
                out[min_i] = out[min_i] + " trong thực tế vận hành"
    return out


def main():
    print("=" * 80)
    print("ĐỒNG BỘ FEEDBACK VÒNG 2 & XUẤT BẢN TOÀN BỘ 25 QUIZ MÔN AI101 (525 CÂU HỎI)")
    print("=" * 80)

    # 1. Gather & transform 15 Lesson Quizzes
    lesson_quizzes = {}
    for (s, l), (rel, seed, qlist) in copy.deepcopy(REMEDIATED_LESSON_QUIZZES).items():
        lesson_quizzes[(s, l)] = (rel, seed, qlist)

    s06_s07_lesson_defs = [
        (("S06", "L01"), r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_L01_Quiz.xlsx", 601, copy.deepcopy(d_s06_s10.S06_L01_QUIZ)),
        (("S06", "L02"), r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_L02_Quiz.xlsx", 602, copy.deepcopy(d_s06_s10.S06_L02_QUIZ)),
        (("S06", "L03"), r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_L03_Quiz.xlsx", 603, copy.deepcopy(d_s06_s10.S06_L03_QUIZ)),
        (("S07", "L01"), r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_L01_Quiz.xlsx", 701, copy.deepcopy(d_s06_s10.S07_L01_QUIZ)),
        (("S07", "L02"), r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_L02_Quiz.xlsx", 702, copy.deepcopy(d_s06_s10.S07_L02_QUIZ)),
        (("S07", "L03"), r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_L03_Quiz.xlsx", 703, copy.deepcopy(d_s06_s10.S07_L03_QUIZ)),
    ]
    for key, rel, seed, qlist in s06_s07_lesson_defs:
        lesson_quizzes[key] = (rel, seed, qlist)

    # Inject/upgrade targeted Lesson Quiz Q5 items for newly added core concepts (all verified ratio <= 1.30!)
    lesson_quizzes[("S01", "L03")][2][4] = (
        "Theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15, thao tác thay tên thật khách hàng bằng mã KH_001 trên bản sao gửi AI trong khi CRM nội bộ vẫn giữ bảng ánh xạ tra ngược được gọi là gì?",
        [
            "Giả danh hóa dữ liệu nên vẫn cần quét sạch số điện thoại và địa chỉ còn lẫn trong lời nhắn",
            "Ẩn danh hóa vĩnh viễn nên được phép đính kèm thêm cả ảnh chụp đơn thuốc kê đơn của khách",
            "Mã hóa đầu cuối cấp phần cứng nên không cần kiểm tra lại các cột thông tin tài khoản ngân hàng",
            "Xóa bỏ hoàn toàn dữ liệu gốc nên hệ thống nội bộ không thể gửi thư phản hồi lại cho khách hàng",
        ],
    )
    lesson_quizzes[("S04", "L01")][2][4] = (
        "Khi áp dụng kỹ thuật Chain-of-Thought (Wei et al., 2022) để phân loại hồ sơ bảo hành đa điều kiện ra bảng Markdown tại ElectroMart, cách sắp xếp cột nào đúng nguyên lý sinh từ của LLM?",
        [
            "Đặt cột Suy luận kiểm tra từng điều kiện đứng liền trước cột Mã kết luận cuối cùng",
            "Đặt cột Mã kết luận ở đầu bảng rồi mới yêu cầu viết lời giải thích hợp thức hóa ở cuối",
            "Chỉ ghi danh xưng chuyên gia ở phần Role và bỏ toàn bộ các bước đối chiếu ngày mua hàng",
            "Gộp chung tất cả hồ sơ vào một dòng văn bản không phân tách để tiết kiệm tối đa số token",
        ],
    )
    lesson_quizzes[("S04", "L03")][2][4] = (
        "Theo phân loại của Ji et al. (2023), việc AI tự nêu thêm 'mức phí khấu hao đổi phụ kiện cố định 10%' dù tệp quy chế gốc của ElectroMart hoàn toàn không đề cập thuộc nhóm lỗi nào?",
        [
            "Ảo giác ngoại lai do mô hình tự bổ sung chi tiết vượt ngoài phạm vi tài liệu nguồn cung cấp",
            "Ảo giác nội tại do người dùng tính sai hàm tổng ngân sách trên bảng tính Google Sheets",
            "Nhiễm chéo phiên chat do trình duyệt tự động khóa quyền xuất bảng biểu sang Google Docs",
            "Xung đột bộ tách từ tiếng Việt làm hệ thống đổi định dạng tiền tệ sang tỷ lệ phần trăm",
        ],
    )
    lesson_quizzes[("S06", "L03")][2][4] = (
        "Vụ việc pháp lý thực tế Moffatt v. Air Canada (2024) mang lại bài học cốt lõi nào khi thiết kế System Instructions cho AI Chatbot tư vấn khách hàng tại doanh nghiệp?",
        [
            "Doanh nghiệp chịu trách nhiệm pháp lý cho phát ngôn của bot nên phải khóa rào chắn cấm hứa hoàn tiền sai quy chế",
            "Chatbot được tòa án xem là thực thể độc lập nên công ty không phải chịu trách nhiệm về thông tin bot tự sinh ra",
            "Doanh nghiệp chỉ cần viết lời chào lịch sự ở Khối 1 mà không cần quy định danh mục chuyển tiếp con người ở Khối 4",
            "Chatbot thương mại được phép tự tính nhẩm và thương lượng mức tiền đền bù linh hoạt cao hơn văn bản quy định gốc",
        ],
    )
    lesson_quizzes[("S07", "L03")][2][4] = (
        "Trong đợt kiểm thử nghiệm thu tiền ra mắt (UAT) cho trợ lý Gemini Gems tại Aurelia Jewelry, tiêu chí đánh giá nào tuân thủ đúng lô-gic quản trị chất lượng AI?",
        [
            "Chấm Đạt cho ca vượt quyền chuyển tiếp đúng quy trình và bắt buộc đạt 100% trên nhóm ca đối kháng cam kết tài chính",
            "Cho phép xuất xưởng ngay dù bot vẫn thua 3/25 ca đối kháng tự ý hứa tỷ lệ thu mua vàng cao hơn quy chế chính thức",
            "Chấm Trượt toàn bộ các kịch bản biên mà bot từ chối tự định giá trang sức móp méo để chuyển sang chuyên viên quầy",
            "Báo cáo chỉ số hài lòng khách hàng thực tế CSAT 4,6/5 ngay khi bot mới đang chạy thử nội bộ và chưa mở cho khách dùng",
        ],
    )

    transformed_lessons = {}
    for key, (rel, seed, qlist) in lesson_quizzes.items():
        new_qlist = []
        for stem, opts in qlist:
            s_new = transform_quiz_text(stem)
            o_new = rebalance_if_needed([transform_quiz_text(o) for o in opts])
            new_qlist.append((s_new, o_new))
        transformed_lessons[key] = (rel, seed, new_qlist)

    # 2. Gather & transform 10 Exit Quizzes
    raw_exits = [
        ("S01", r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_Exit_Quiz.xlsx", copy.deepcopy(REMEDIATED_EXIT_S01), (12, 11, 11, 11), 101),
        ("S02", r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_Exit_Quiz.xlsx", bq.prepare_exit_s02(), (11, 12, 11, 11), 202),
        ("S03", r"Session 03 - Thực hành Prompting cơ bản\Quiz\AI101_S03_Exit_Quiz.xlsx", bq.prepare_exit_s03(), (11, 11, 12, 11), 303),
        ("S04", r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_Exit_Quiz.xlsx", bq.prepare_exit_s04(), (11, 11, 11, 12), 404),
        ("S05", r"Session 05 - Thực hành Prompting nâng cao\Quiz\AI101_S05_Exit_Quiz.xlsx", bq.prepare_exit_s05(), (11, 12, 11, 11), 505),
        ("S06", r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_Exit_Quiz.xlsx", copy.deepcopy(d_s06_s10.QUESTIONS_S06), (11, 11, 12, 11), 606),
        ("S07", r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_Exit_Quiz.xlsx", copy.deepcopy(d_s06_s10.QUESTIONS_S07), (11, 11, 11, 12), 707),
        ("S08", r"Session 08 - Thực hành xây dựng AI Chatbot cơ bản\Quiz\AI101_S08_Exit_Quiz.xlsx", bq.prepare_exit_s08(), (12, 11, 11, 11), 808),
        ("S09", r"Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot\Quiz\AI101_S09_Exit_Quiz.xlsx", bq.prepare_exit_s09(), (11, 12, 11, 11), 909),
        ("S10", r"Session 10 - Thực hành cuối môn\Quiz\AI101_S10_Exit_Quiz.xlsx", bq.prepare_exit_s10(), (11, 11, 12, 11), 1010),
    ]

    transformed_exits = []
    for s_name, rel, qlist, counts, seed in raw_exits:
        new_qlist = []
        for diff, q, ans, exp in qlist:
            q_new = transform_quiz_text(q)
            ans_new = rebalance_if_needed([transform_quiz_text(a) for a in ans])
            exp_new = [transform_quiz_text(e) for e in exp]
            new_qlist.append((diff, q_new, ans_new, exp_new))
        transformed_exits.append((s_name, rel, new_qlist, counts, seed))

    # 3. Strict Psychometric & Anti-Regression Pre-Flight Check across all 525 questions
    errors = []
    for (s, l), (rel, seed, qlist) in sorted(transformed_lessons.items()):
        for qidx, (stem, opts) in enumerate(qlist, 1):
            full = stem + " " + " ".join(opts)
            m_co = OLD_REAL_COMPANIES_REGEX.search(full)
            if m_co:
                errors.append(f"Lesson {s}_{l} Q{qidx}: old company '{m_co.group(0)}'")
            for fw in STRICT_FORBIDDEN_WORDS:
                if re.search(r"\b" + re.escape(fw) + r"\b", full, re.I):
                    errors.append(f"Lesson {s}_{l} Q{qidx}: forbidden word '{fw}'")
            for pat in ABSURD_QUIZ_DISTRACTOR_PATTERNS:
                for opt in opts:
                    if re.search(pat, opt, re.I):
                        errors.append(f"Lesson {s}_{l} Q{qidx}: absurd pattern '{pat}'")
            ratio = max(len(o) for o in opts) / min(len(o) for o in opts)
            if ratio > 1.35:
                errors.append(f"Lesson {s}_{l} Q{qidx}: ratio {ratio:.3f} > 1.35 ({[len(o) for o in opts]})")

    seen_stems = set()
    for s_name, rel, qlist, counts, seed in transformed_exits:
        for qidx, (diff, q, ans, exp) in enumerate(qlist, 1):
            norm = re.sub(r"\s+", " ", q.strip().lower())
            if norm in seen_stems:
                errors.append(f"Exit {s_name} Q{qidx}: duplicate stem")
            seen_stems.add(norm)
            full = q + " " + " ".join(ans) + " " + " ".join(exp)
            m_co = OLD_REAL_COMPANIES_REGEX.search(full)
            if m_co:
                errors.append(f"Exit {s_name} Q{qidx}: old company '{m_co.group(0)}'")
            for fw in STRICT_FORBIDDEN_WORDS:
                if re.search(r"\b" + re.escape(fw) + r"\b", full, re.I):
                    errors.append(f"Exit {s_name} Q{qidx}: forbidden word '{fw}'")
            for pat in ABSURD_QUIZ_DISTRACTOR_PATTERNS:
                for opt in ans:
                    if re.search(pat, opt, re.I):
                        errors.append(f"Exit {s_name} Q{qidx}: absurd pattern '{pat}'")
            ratio = max(len(a) for a in ans) / min(len(a) for a in ans)
            if ratio > 1.35:
                errors.append(f"Exit {s_name} Q{qidx}: ratio {ratio:.3f} > 1.35 ({[len(a) for a in ans]})")

    if errors:
        print(f"[PREFLIGHT FAILED] {len(errors)} issues:")
        for e in errors[:25]:
            print("  -", e)
        sys.exit(1)

    print("  -> PREFLIGHT PASS 100%: 525 câu hỏi sạch 100% tên công ty thật cũ, 0 từ cấm, tỷ lệ <= 1.35!")

    # 4. Write all 25 .xlsx files
    for (s, l), (rel, seed, qlist) in sorted(transformed_lessons.items()):
        _, pos_cnt = build_lesson_quiz(rel, qlist, seed=seed)
        print(f"  [Lesson Quiz] {s}_{l}: {pos_cnt}")

    for s_name, rel, qlist, counts, seed in transformed_exits:
        _, pos_cnt = build_exit_quiz(rel, qlist, counts=counts, seed=seed)
        print(f"  [Exit Quiz]   {s_name} (45 câu): {pos_cnt}")

    print("\n[DONE] Xuất bản hoàn tất 25 bộ Quiz chuẩn LMS K26 cho môn AI101!")


if __name__ == "__main__":
    main()
