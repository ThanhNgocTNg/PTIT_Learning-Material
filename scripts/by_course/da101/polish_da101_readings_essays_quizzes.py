# -*- coding: utf-8 -*-
"""
polish_da101_readings_essays_quizzes.py
Chuẩn hóa từ vựng học thuật (loại bỏ các từ khẩu ngữ mới cập nhật trong bộ từ cấm)
trong 5 file Reading.md, 11 file Exit_Quiz.xlsx và bổ sung tiêu đề H2 cho 17 file Essay.md
của môn DA101 (toàn bộ file gốc đã được sao lưu đầy đủ tại backups/output_bak/).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import glob
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

REPLACEMENTS = [
    ("làm tê liệt khả năng", "làm gián đoạn khả năng"),
    ("hoàn toàn bị tê liệt", "hoàn toàn bị vô hiệu hóa"),
    ("gây tê liệt thị giác", "gây quá tải thị giác"),
    ("gây tê liệt giao diện", "gây quá tải giao diện"),
    ("gây tê liệt việc", "gây đình trệ việc"),
    ("làm tê liệt các phép tính", "làm sai lệch các phép tính"),
    ("làm tê liệt vận hành", "làm đình trệ vận hành"),
    ("làm tê liệt hoạt động", "làm ngưng trệ hoạt động"),
    ("tê liệt", "đình trệ"),
    ("'giải phẫu' và làm sạch", "bóc tách và làm sạch"),
    ("giải phẫu", "bóc tách"),
    ("phải nhồi nhét hàng chục", "phải đưa dồn dập hàng chục"),
    ("nhồi nhét thêm phụ lục", "đưa dàn trải thêm phụ lục"),
    ("nhồi nhét 500 chỉ số", "đưa dàn trải 500 chỉ số"),
    ("nhồi nhét 100 bảng số thô", "đưa dàn trải 100 bảng số thô"),
    ("nhồi nhét quá nhiều biểu đồ", "chèn quá nhiều biểu đồ"),
    ("nhồi nhét đoạn văn dài", "chèn nguyên đoạn văn dài"),
    ("nhồi nhét", "đưa dàn trải"),
    ("cú pháp sống còn", "cú pháp cốt lõi"),
    ("vai trò sống còn", "vai trò thiết yếu"),
    ("kinh doanh sống còn", "kinh doanh cốt lõi"),
    ("ý nghĩa sống còn", "ý nghĩa quyết định"),
    ("trục phân tích sống còn", "trục phân tích thiết yếu"),
    ("sống còn", "thiết yếu"),
    ("tự ý bịa đặt", "tự ý điền khống"),
    ("thông tin bịa đặt", "thông tin suy diễn"),
    ("là bịa đặt phi lý", "là suy diễn phi lý"),
    ("bịa đặt dữ liệu giả", "tự tạo dữ liệu giả"),
    ("bịa đặt", "suy diễn vô căn cứ"),
    ("xóa mù quáng", "xóa thiếu kiểm chứng"),
    ("mù quáng", "thiếu kiểm chứng"),
    ("phát triển thần tốc", "phát triển vượt bậc"),
    ("ép khách mua", "gây áp lực để khách hàng mua"),
    ("bị ép mua", "bị bắt buộc mua"),
    ("cam kết ép mua", "cam kết bắt buộc mua"),
    ("ép mua", "bắt buộc mua"),
    ("bỏ bê hoàn toàn", "lơ là hoàn toàn"),
    ("đợt xả kho", "đợt thanh lý tồn kho"),
    ("đơn hàng xả kho", "đơn hàng thanh lý"),
    ("giảm giá xả kho", "giảm giá thanh lý"),
    ("xả kho", "thanh lý"),
]


def apply_replacements(text: str) -> str:
    out = text
    for old, new in REPLACEMENTS:
        out = out.replace(old, new)
        out = out.replace(old.capitalize(), new.capitalize())
    return out


def main():
    md_fixed = 0
    for md in sorted(glob.glob(os.path.join(COURSE_DIR, "Session *", "Bai_Doc", "*_Reading.md"))):
        orig = open(md, encoding="utf-8").read()
        updated = apply_replacements(orig)
        if updated != orig:
            with open(md, "w", encoding="utf-8") as f:
                f.write(updated)
            md_fixed += 1

    essay_fixed = 0
    for es in sorted(glob.glob(os.path.join(COURSE_DIR, "Session *", "Bai_Doc", "*_Essay.md"))):
        orig = open(es, encoding="utf-8").read()
        if "\n## " not in orig and "\n### Câu " in orig:
            updated = orig.replace("\n### Câu 1", "\n## Danh sách câu hỏi tự luận\n\n### Câu 1", 1)
            with open(es, "w", encoding="utf-8") as f:
                f.write(updated)
            essay_fixed += 1

    xlsx_fixed = 0
    for xlsx in sorted(glob.glob(os.path.join(COURSE_DIR, "Session *", "Quiz", "*.xlsx"))):
        wb = openpyxl.load_workbook(xlsx)
        ws = wb["Template Import Quiz"]
        changed = False
        for r in range(2, ws.max_row + 1):
            for c in range(1, ws.max_column + 1):
                val = ws.cell(r, c).value
                if isinstance(val, str):
                    new_val = apply_replacements(val)
                    if new_val != val:
                        ws.cell(r, c).value = new_val
                        changed = True
        if changed:
            wb.save(xlsx)
            xlsx_fixed += 1

    print(f"[OK] Đã chuẩn hóa học thuật: {md_fixed} Reading.md, {essay_fixed} Essay.md, {xlsx_fixed} Quiz.xlsx")


if __name__ == "__main__":
    main()
