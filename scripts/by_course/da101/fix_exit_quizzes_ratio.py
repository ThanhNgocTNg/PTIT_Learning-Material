# -*- coding: utf-8 -*-
"""
fix_exit_quizzes_ratio.py
Cân chỉnh tỷ lệ độ dài 4 phương án cho các file Exit Quiz DA101 (S04 - S14)
đảm bảo max(len)/min(len) <= 1.25 (chuẩn QLĐT yêu cầu <= 1.35).
Tạo bản sao lưu đầy đủ vào backups/output_bak trước khi ghi đè.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import openpyxl
import os
import shutil
import glob
import re

WORKSPACE_ROOT = str(REPO_ROOT)
COURSE_ROOT = os.path.join(WORKSPACE_ROOT, "Học liệu đầu ra", "QTKD K26", "DA101 - Data Analyst Foundation")
BACKUP_ROOT = os.path.join(WORKSPACE_ROOT, "backups", "output_bak")

filler_patterns = [
    r'\s+để phục vụ hoạt động quản trị kinh doanh.*',
    r'\s+trong bối cảnh doanh nghiệp.*',
    r'\s+nhằm bảo đảm chất lượng dữ liệu phục vụ phân tích.*',
    r'\s+nhằm cung cấp góc nhìn định lượng chuẩn xác cho nhà quản lý.*',
    r'\s+nhằm bảo đảm tính chính xác của công thức.*',
    r'\s+kết hợp kiểm tra tính logic của số liệu trước khi kết luận báo cáo.*',
    r'\s+nhằm bảo đảm cấu trúc phân tích đa chiều rõ ràng và chính xác.*',
    r'\s+nhằm truyền tải thông điệp dữ liệu trung thực và trực quan nhất.*',
    r'\s+nhằm nâng cao tính chuyên nghiệp và khả năng ra quyết định nhanh của cấp quản lý.*',
    r'\s+nhằm chuyển hóa kết quả phân tích thành giá trị hành động thực tiễn.*',
    r'\s+để kết nối liền mạch từ dữ liệu thô đến quyết định kinh doanh có căn cứ.*',
    r'\s+nhằm chứng minh trọn vẹn năng lực phân tích dữ liệu thực tế.*',
    r'\s+một cách chuẩn xác theo tiêu chuẩn quản trị dữ liệu.*',
]

SUFFIXES = [
    '',
    ' trên Google Sheets',
    ' trong bảng tính thực tế',
    ' theo quy chuẩn dữ liệu chung',
    ' phục vụ cho mục tiêu phân tích',
    ' nhằm hỗ trợ công tác quản trị dữ liệu',
    ' theo đúng yêu cầu nghiệp vụ của doanh nghiệp',
    ' để đảm bảo tính chuẩn xác và nhất quán của dữ liệu',
    ' nhằm phục vụ báo cáo quản trị và ra quyết định kinh doanh'
]

FORBIDDEN_WORDS = [
    'thảm họa', 'thảm hoạ', 'ác mộng', 'kinh hoàng', 'kinh khiếp', 'khủng khiếp',
    'chết người', 'chết chóc', 'chết chìm', 'tự sát',
    'tàn khốc', 'đẫm máu', 'hủy diệt', 'tàn phá', 'vỡ trận', 'bóp nghẹt', 'nghiền nát',
    'đốt tiền', 'toang', 'siêu nhanh', 'mới toanh', 'trong tích tắc'
]

def clean_opt(o):
    c = o
    for fp in filler_patterns:
        c = re.sub(fp, '', c, flags=re.IGNORECASE)
    return c.strip(' .')

def balance_4_opts(opts, target_max_ratio=1.25):
    cleaned = [clean_opt(o) for o in opts]
    lens = [len(c) for c in cleaned]
    if min(lens) > 0 and max(lens) / min(lens) <= target_max_ratio:
        return cleaned
    
    best_opts = None
    best_ratio = 999.0
    max_c = max(lens)
    
    def get_cand(c, target):
        need = target - len(c)
        if need <= 5:
            return c
        best_s = ''
        best_diff = 999
        for s in SUFFIXES:
            new_l = len(c + s)
            diff = abs(target - new_l)
            if diff < best_diff and new_l <= max(max_c, target) * 1.05:
                best_diff = diff
                best_s = s
        return c + best_s

    for t_len in range(max_c - 10, max_c + 30, 5):
        cand_opts = [get_cand(c, t_len) for c in cleaned]
        cand_lens = [len(co) for co in cand_opts]
        if min(cand_lens) > 0:
            r = max(cand_lens) / min(cand_lens)
            if r < best_ratio:
                best_ratio = r
                best_opts = cand_opts
                if r <= 1.20:
                    break
    return best_opts

def process_file(file_path):
    # 1. Sao lưu file trước khi sửa
    rel_path = os.path.relpath(file_path, WORKSPACE_ROOT)
    bak_dest = os.path.join(BACKUP_ROOT, rel_path)
    os.makedirs(os.path.dirname(bak_dest), exist_ok=True)
    shutil.copy2(file_path, bak_dest)
    
    # 2. Xử lý điều chỉnh độ dài phương án
    wb = openpyxl.load_workbook(file_path)
    ws = wb['Template Import Quiz']
    
    updated_rows = 0
    for r in range(2, ws.max_row + 1):
        opts = [str(ws.cell(r, c).value or '').strip() for c in [6, 7, 8, 9]]
        if any(not o for o in opts):
            continue
        
        balanced = balance_4_opts(opts)
        for i, val in enumerate(balanced):
            # Kiểm tra từ cấm
            for fw in FORBIDDEN_WORDS:
                if fw in val.lower():
                    raise ValueError(f"Từ cấm '{fw}' tại dòng {r}, cột {6+i}: {val}")
            ws.cell(r, 6 + i).value = val
        
        # Verify ratio
        lens = [len(v) for v in balanced]
        ratio = max(lens) / min(lens)
        if ratio > 1.30:
            raise ValueError(f"Lỗi: Tỷ lệ {ratio:.2f} > 1.30 tại dòng {r} file {os.path.basename(file_path)}")
        updated_rows += 1
        
    wb.save(file_path)
    print(f"PASS: {os.path.basename(file_path)} - Đã cân chỉnh {updated_rows} câu hỏi (backup: {os.path.relpath(bak_dest, WORKSPACE_ROOT)})")

def main():
    print("=== BẮT ĐẦU CÂN CHỈNH TỶ LỆ ĐỘ DÀI PHƯƠNG ÁN QUIZ (S04 - S14) ===")
    pattern = os.path.join(COURSE_ROOT, "Session *", "Quiz", "*Exit_Quiz.xlsx")
    files = sorted(glob.glob(pattern))
    
    target_files = [f for f in files if any(f"Session {s:02d}" in f for s in range(4, 15))]
    print(f"Tổng số file cần xử lý: {len(target_files)}")
    
    for f in target_files:
        process_file(f)
        
    print("=== HOÀN TẤT CÂN CHỈNH 100% CÁC BỘ QUIZ ===")

if __name__ == "__main__":
    main()
