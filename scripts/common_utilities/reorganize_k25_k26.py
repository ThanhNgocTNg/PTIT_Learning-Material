# -*- coding: utf-8 -*-
"""
reorganize_k25_k26.py
Phân loại thêm 1 cấp thư mục QTKD K25 và QTKD K26 cho:
1. Học liệu đầu ra/
2. Khung chương trình/01_Course_PMs/
Đảm bảo an toàn 100%, bảo toàn dữ liệu, không xóa bất kỳ file nào.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import os
import sys
import shutil

sys.stdout.reconfigure(encoding='utf-8')

BASE_PMS = str(REPO_ROOT / "Khung chương trình/01_Course_PMs")
BASE_OUT = str(REPO_ROOT / "Học liệu đầu ra")

# 1. Định nghĩa phân loại PMs
PMS_K25 = ["SKL104 - Kỹ năng thuyết trình (K25).xlsx"]
PMS_K26 = [
    "AI301 - AI Agent.xlsx",
    "MAN101 - Quản trị học.xlsx",
    "MKT101 - Digital Marketing.xlsx",
    "SEL101 - Kỹ năng bán hàng thực chiến.xlsx",
    "SSK101 - Kỹ năng Học tập chủ động & Phát triển bản thân.xlsx",
    "SSK102 - Tin học ứng dụng.xlsx",
    "SSK103 - Tư duy phân tích.xlsx"
]

# 2. Định nghĩa phân loại Output Courses
OUT_K25 = ["SKL104 - Kỹ năng thuyết trình"]
OUT_K26 = [
    "AI101 - AI Foundation",
    "AI301 - AI Agent",
    "BI301 - Business Intelligent",
    "DA101 - Data Analyst Foundation",
    "MAN101 - Quản trị học",
    "MKT101 - Digital Marketing",
    "SEL101 - Kỹ năng bán hàng thực chiến",
    "SSK101 - Kỹ năng Học tập chủ động & Phát triển bản thân",
    "SSK102 - Tin học ứng dụng",
    "SSK103 - Tư duy phân tích"
]

def count_files(directory):
    total = 0
    for root, dirs, files in os.walk(directory):
        total += len(files)
    return total

def main():
    print("=== BẮT ĐẦU PHÂN LOẠI CẤP THƯ MỤC QTKD K25 VÀ QTKD K26 ===")
    
    # Tạo thư mục đích trong Khung chương trình/01_Course_PMs
    pms_k25_dir = os.path.join(BASE_PMS, "QTKD K25")
    pms_k26_dir = os.path.join(BASE_PMS, "QTKD K26")
    os.makedirs(pms_k25_dir, exist_ok=True)
    os.makedirs(pms_k26_dir, exist_ok=True)
    
    # Tạo thư mục đích trong Học liệu đầu ra
    out_k25_dir = os.path.join(BASE_OUT, "QTKD K25")
    out_k26_dir = os.path.join(BASE_OUT, "QTKD K26")
    os.makedirs(out_k25_dir, exist_ok=True)
    os.makedirs(out_k26_dir, exist_ok=True)
    
    # Di chuyển PMs K25
    print("\n--- Di chuyển PMs vào QTKD K25 & QTKD K26 ---")
    for fname in PMS_K25:
        src = os.path.join(BASE_PMS, fname)
        dst = os.path.join(pms_k25_dir, fname)
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f" -> Đã chuyển vào QTKD K25: {fname}")
            
    for fname in PMS_K26:
        src = os.path.join(BASE_PMS, fname)
        dst = os.path.join(pms_k26_dir, fname)
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f" -> Đã chuyển vào QTKD K26: {fname}")
            
    # Di chuyển Output Courses
    print("\n--- Di chuyển Học liệu Output vào QTKD K25 & QTKD K26 ---")
    for dname in OUT_K25:
        src = os.path.join(BASE_OUT, dname)
        dst = os.path.join(out_k25_dir, dname)
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f" -> Đã chuyển vào QTKD K25: {dname}")
            
    for dname in OUT_K26:
        src = os.path.join(BASE_OUT, dname)
        dst = os.path.join(out_k26_dir, dname)
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f" -> Đã chuyển vào QTKD K26: {dname}")
            
    print("\n=== HOÀN TẤT DI CHUYỂN ===")

if __name__ == "__main__":
    main()
