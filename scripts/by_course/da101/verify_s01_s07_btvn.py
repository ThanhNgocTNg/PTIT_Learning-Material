# -*- coding: utf-8 -*-
"""
Kiểm toán tự động toàn diện 105 tệp BTVN (Session 01 - Session 07) môn DA101 (QTKD K26):
1. Đủ 105 tệp và đủ 7 phần (## 1 .. ## 7), khai báo CLO, ghi chú dữ liệu giả định, kết thúc trọn vẹn bằng dấu chấm.
2. 0 bảng Markdown Table (|---|) trong Mục 7 (Rubric), đủ 5 mức chất lượng (Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém).
3. Zero Scope Leakage:
   - S01: 0 hàm (SUMIF, SUMIFS, COUNTIF, COUNTIFS, AVERAGEIFS, IFERROR, =IF(, VLOOKUP, PIVOT, PERCENTILE, what-if, SOP).
   - S02-S05: 0 hàm S06+ (SUMIF, SUMIFS, COUNTIF, COUNTIFS, AVERAGEIFS, IFERROR, VLOOKUP, PIVOT, PERCENTILE, what-if, SOP).
   - S06-S07: 0 kiến thức ngoài phạm vi (VLOOKUP, PIVOT, PERCENTILE, what-if, SOP).
4. 100% khớp Control Totals thực chứng từ da101_control_totals.json.
5. 0 từ cấm học thuật (QUY_CHUAN_TU_NGU_HOC_THUAT.md), 0 Text Emoji Unicode.
6. 0 lỗi lệch bối cảnh thời gian ("Tuần đầu Quý 1/2025") và 0 lỗi yêu cầu cột không tồn tại (vd Kênh bán hàng ở Highlands S01, Biti's S04, MWG S06).
7. Khối lượng từ báo cáo đúng quy định (M1-M2: 200-400 từ; M3-M5: 350-500 từ).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import os
import re
import glob

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra", "QTKD K26", "DA101 - Data Analyst Foundation"
)
CT_PATH = os.path.join(ROOT, "scripts", "by_course", "da101", "da101_control_totals.json")

FORBIDDEN_WORDS = [
    "thảm họa", "ác mộng", "chết người", "tự sát", "đẫm máu", "đốt tiền",
    "vỡ trận", "toang", "mổ xẻ", "giải phẫu", "nhức nhối", "rơi rụng",
    "ép khách", "nhồi nhét", "ảo tưởng", "học vẹt", "mới toanh", "sống còn",
    "sinh tử", "tê liệt", "bỏ bê", "thần tốc", "chắp vá", "xả kho",
    "chợ rao vặt", "chăm chăm", "viển vông", "bơm thêm tiền", "hóc búa", "vụng về",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "]+",
    flags=re.UNICODE,
)


def fmt_vn(n):
    return f"{int(round(n)):,}".replace(",", ".")


def audit():
    with open(CT_PATH, encoding="utf-8") as f:
        ct = json.load(f)

    errors = []
    checked = 0

    for s in range(1, 8):
        s_dirs = glob.glob(os.path.join(COURSE_DIR, f"Session 0{s}*"))
        if not s_dirs:
            errors.append(f"Missing folder for Session 0{s}")
            continue
        btvn_dir = os.path.join(s_dirs[0], "BTVN")
        s_datasets = {d["role"]: d for d in ct["sessions"][f"Session_0{s}"]}
        role_map = {1: "BTTH_MAIN", 2: "BTVN_BT2", 3: "BTVN_BT3"}

        for lvl in range(1, 6):
            for bt in range(1, 4):
                code = f"DA101_S0{s}_BTVN_M{lvl}_BT{bt}"
                fpath = os.path.join(btvn_dir, f"{code}.md")
                if not os.path.isfile(fpath):
                    errors.append(f"{code}: FILE MISSING")
                    continue
                checked += 1
                with open(fpath, encoding="utf-8") as f:
                    text = f.read()
                low = text.lower()

                # 1. Check 7 sections & integrity
                for sec in ["## 1. Thông tin bài tập", "## 2. Bối cảnh", "## 3. Tình huống",
                            "## 4. Dữ liệu / Thông tin đầu vào", "## 5. Nhiệm vụ thực hành",
                            "## 6. Yêu cầu sản phẩm đầu ra", "## 7. Tiêu chí đánh giá sản phẩm (Rubric)"]:
                    if sec not in text:
                        errors.append(f"{code}: Missing section {sec}")
                if "Chuẩn đầu ra (CLO):" not in text:
                    errors.append(f"{code}: Missing CLO")
                if "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*" not in text:
                    errors.append(f"{code}: Missing fictional data note")
                if not text.rstrip().endswith("."):
                    errors.append(f"{code}: Does not end with period")

                # 2. Check Rubric (Section 7): 0 markdown tables, 5 levels
                sec7 = text.split("## 7. Tiêu chí đánh giá sản phẩm (Rubric)")[-1]
                if "|---" in sec7 or "| :---" in sec7 or "\n|" in sec7:
                    errors.append(f"{code}: Markdown table detected in Rubric!")
                for lv_lbl in ["*Xuất sắc", "*Giỏi", "*Khá", "*Trung bình", "*Yếu/Kém"]:
                    if sec7.count(lv_lbl) < 4:
                        errors.append(f"{code}: Rubric missing level {lv_lbl} in one or more criteria")

                # 3. Scope leakage check
                if s == 1:
                    for kw in ["SUMIF", "SUMIFS", "COUNTIF", "COUNTIFS", "AVERAGEIFS", "IFERROR", "=IF(", "VLOOKUP", "Pivot Table", "PERCENTILE", "what-if", "SOP"]:
                        if kw.lower() in low:
                            errors.append(f"{code}: S01 scope leak -> {kw}")
                elif s in (2, 3, 4, 5):
                    for kw in ["SUMIF", "SUMIFS", "COUNTIF", "COUNTIFS", "AVERAGEIFS", "IFERROR", "VLOOKUP", "Pivot Table", "PERCENTILE", "what-if", "SOP"]:
                        if kw.lower() in low:
                            errors.append(f"{code}: S0{s} scope leak -> {kw}")
                else:
                    for kw in ["VLOOKUP", "Pivot Table", "PERCENTILE", "what-if", "SOP"]:
                        if kw.lower() in low:
                            errors.append(f"{code}: S0{s} scope leak -> {kw}")

                # 4. Control Totals exact match
                ds = s_datasets[role_map[bt]]
                rev_str = fmt_vn(ds["valid_net_revenue_vnd"])
                ord_str = fmt_vn(ds["valid_completed_orders"])
                if rev_str not in text:
                    errors.append(f"{code}: Missing revenue Control Total {rev_str}")
                if s != 7 or bt == 1:
                    if ord_str not in text:
                        errors.append(f"{code}: Missing order count Control Total {ord_str}")
                if ds.get("gross_profit_vnd"):
                    gp_str = fmt_vn(ds["gross_profit_vnd"])
                    if gp_str not in text:
                        errors.append(f"{code}: Missing Gross Profit Control Total {gp_str}")
                if ds.get("net_profit_vnd"):
                    np_str = fmt_vn(ds["net_profit_vnd"])
                    if np_str not in text:
                        errors.append(f"{code}: Missing Net Profit Control Total {np_str}")
                if s == 7 and bt == 1 and "157" not in text:
                    errors.append(f"{code}: Missing 157 negative net profit rows")

                # 5. Forbidden words & Unicode emoji
                for fw in FORBIDDEN_WORDS:
                    if fw in low:
                        errors.append(f"{code}: Forbidden word '{fw}'")
                if EMOJI_RE.search(text):
                    errors.append(f"{code}: Unicode emoji detected")

                # 6. Generic time boilerplate, duplicate words & missing-column checks
                if "Tuần đầu Quý 1/2025" in text:
                    errors.append(f"{code}: Old generic 'Tuần đầu Quý 1/2025' found")
                if "thực hành thực hành" in low:
                    errors.append(f"{code}: Duplicate phrase 'thực hành thực hành' found")
                if (s, bt) in ((1, 1), (4, 1), (6, 1)) and "kênh bán hàng" in low:
                    errors.append(f"{code}: Mentions non-existent 'Kênh bán hàng' column!")

                # 7. Word-count guideline check
                if lvl in (1, 2):
                    if "200 – 300 từ" not in text and "250 – 400 từ" not in text:
                        errors.append(f"{code}: M{lvl} report word count not reduced to 200-400 words")
                else:
                    if "350 – 450 từ" not in text and "350 – 500 từ" not in text and "400 – 500 từ" not in text:
                        errors.append(f"{code}: M{lvl} report word count not in 350-500 words")

    print(f"Audited {checked}/105 BTVN files.")
    print(f"Total errors: {len(errors)}")
    for e in errors[:30]:
        print("  [FAIL]", e)
    if not errors and checked == 105:
        print("ALL 105 BTVN FILES PASSED 100% AUDIT CHECKS!")


if __name__ == "__main__":
    audit()
