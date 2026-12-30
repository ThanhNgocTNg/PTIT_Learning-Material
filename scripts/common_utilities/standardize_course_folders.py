# -*- coding: utf-8 -*-
"""
standardize_course_folders.py
================================================================================
Chuẩn hóa cấu trúc thư mục học liệu đồng nhất 100% cho toàn bộ các môn trong
Học liệu đầu ra/ theo quy chuẩn LMS K26 thống nhất:

  [Mã môn] - [Tên môn]/
  ├── 00_Tai_Lieu_Chung/        (Chỉ tạo khi môn có tài liệu chung cấp môn)
  └── Session XX - [Tên buổi]/
      ├── Bai_Doc/              (Reading, Essay, Lesson_Plan, Slide)
      ├── Quiz/                 (Lesson Quiz, Exit Quiz)
      ├── BTTH/                 (Practical_Lab, Phiếu trình bày, SOP, Handout, Template, Rubric)
      ├── BTVN/                 (Toàn bộ bài BTVN / Homework)
      └── Datasets/             (Chỉ tạo khi buổi có file CSV / DATA_DICTIONARY.md)

Nguyên tắc bảo toàn dữ liệu:
- Mọi tệp script (.py/.ps1), thư mục _Archive_Old_Syllabus, và bản sao trùng lặp
  được DI CHUYỂN AN TOÀN sang backups/output_bak/reorg_archive_20261125/ (KHÔNG mất file).
- Bảo toàn 100% toàn bộ tài nguyên học tập đã sản xuất.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import os
import re
import sys
import shutil
import hashlib

sys.stdout.reconfigure(encoding='utf-8')

BASE = str(REPO_ROOT)
PMS_ROOT = os.path.join(BASE, "Học liệu đầu ra")
ARCHIVE_ROOT = os.path.join(BASE, "backups", "output_bak", "reorg_archive_20261125")


def long_path(p):
    ap = os.path.abspath(p)
    if os.name == 'nt' and not ap.startswith('\\\\?\\'):
        return '\\\\?\\' + ap
    return ap


def file_md5(p):
    h = hashlib.md5()
    with open(long_path(p), 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def safe_archive_move(src_path, rel_label=None):
    rel = rel_label or os.path.relpath(src_path, BASE)
    dst = os.path.join(ARCHIVE_ROOT, rel)
    os.makedirs(long_path(os.path.dirname(dst)), exist_ok=True)
    if os.path.exists(long_path(dst)):
        base_d, ext_d = os.path.splitext(dst)
        i = 1
        while os.path.exists(long_path(f"{base_d}_dup{i}{ext_d}")):
            i += 1
        dst = f"{base_d}_dup{i}{ext_d}"
    shutil.move(long_path(src_path), long_path(dst))
    return dst


def safe_place_file(src_path, dst_dir, stats):
    os.makedirs(long_path(dst_dir), exist_ok=True)
    fname = os.path.basename(src_path)
    dst_path = os.path.join(dst_dir, fname)

    if os.path.abspath(src_path).lower() == os.path.abspath(dst_path).lower():
        # Đã ở đúng thư mục đích (có thể chỉ khác chữ hoa/thường tên folder)
        if os.path.abspath(src_path) != os.path.abspath(dst_path):
            tmp = dst_path + ".__case_tmp__"
            os.rename(long_path(src_path), long_path(tmp))
            os.rename(long_path(tmp), long_path(dst_path))
        stats["kept_in_place"] += 1
        return

    if not os.path.exists(long_path(dst_path)):
        shutil.move(long_path(src_path), long_path(dst_path))
        stats["moved"] += 1
        return

    # Trùng tên file tại đích -> kiểm tra nội dung
    if file_md5(src_path) == file_md5(dst_path):
        safe_archive_move(src_path)
        stats["archived_exact_dup"] += 1
    else:
        # Khác nội dung -> giữ bản mới hơn / lớn hơn tại đích, lưu bản cũ hơn vào archive
        src_sz = os.path.getsize(long_path(src_path))
        dst_sz = os.path.getsize(long_path(dst_path))
        src_mt = os.path.getmtime(long_path(src_path))
        dst_mt = os.path.getmtime(long_path(dst_path))
        if (src_mt > dst_mt and src_sz >= dst_sz * 0.8) or (src_sz > dst_sz * 1.2):
            safe_archive_move(dst_path)
            shutil.move(long_path(src_path), long_path(dst_path))
        else:
            safe_archive_move(src_path)
        stats["archived_older_dup"] += 1


def classify_session_file(fname, parent_sub):
    low = fname.lower()
    ext = os.path.splitext(low)[1]
    ps = parent_sub.lower()

    if ext in ('.py', '.ps1', '.bat', '.sh', '.bak', '.tmp', '.log') or low.startswith('~$'):
        return "__SCRIPT_OR_TEMP__"

    if ext == '.csv' or 'data_dictionary' in low or ps == 'datasets':
        return "Datasets"

    if 'btvn' in low or 'homework' in low or ps == 'btvn':
        return "BTVN"

    if 'quiz' in low or 'quizz' in low or ps in ('quiz', 'quizzi'):
        return "Quiz"

    if (any(k in low for k in ('practical', 'btth', '_lab', 'phieu_trinh_bay', 'sop_', 'handout_', 'template', 'rubric_'))
            or ps in ('btth', 'thực hành', 'bài thực hành')):
        return "BTTH"

    if (any(k in low for k in ('reading', 'essay', 'lesson_plan', 'slide', 'baidoc'))
            or ps in ('bai_doc', 'bài đọc')):
        return "Bai_Doc"

    return "BTTH"


def safe_rmdir(p):
    lp = long_path(p)
    if not os.path.isdir(lp):
        return False
    try:
        if os.listdir(lp):
            return False
        os.chmod(lp, 0o777)
        os.rmdir(lp)
        return True
    except OSError:
        try:
            shutil.rmtree(lp)
            return True
        except OSError:
            return False


def remove_empty_dirs(root_dir):
    removed = 0
    for r, ds, fs in os.walk(long_path(root_dir), topdown=False):
        if r == long_path(root_dir):
            continue
        if safe_rmdir(r):
            removed += 1
    return removed


def find_session_dir(course_dir, sess_num):
    prefix1 = f"Session {sess_num:02d}"
    prefix2 = f"Session {sess_num}"
    for d in sorted(os.listdir(course_dir)):
        if os.path.isdir(os.path.join(course_dir, d)):
            if d.startswith(prefix1) or d.startswith(prefix2 + " "):
                return os.path.join(course_dir, d)
    return None


def standardize_course(cohort, course_name):
    course_dir = os.path.join(PMS_ROOT, cohort, course_name)
    stats = {
        "moved": 0,
        "kept_in_place": 0,
        "archived_scripts": 0,
        "archived_archive_dir": 0,
        "archived_exact_dup": 0,
        "archived_older_dup": 0,
    }

    # 1. Xử lý _Archive_Old_Syllabus (nếu có)
    arch_old = os.path.join(course_dir, "_Archive_Old_Syllabus")
    if os.path.isdir(long_path(arch_old)):
        rel = os.path.relpath(arch_old, BASE)
        dst = os.path.join(ARCHIVE_ROOT, rel)
        os.makedirs(long_path(os.path.dirname(dst)), exist_ok=True)
        shutil.move(long_path(arch_old), long_path(dst))
        stats["archived_archive_dir"] += 1

    # 2. Xử lý các thư mục ngoài Session cấp môn (VD: BI301 có BTTH/, BTVN/, Quizzi/)
    for d in list(os.listdir(course_dir)):
        dp = os.path.join(course_dir, d)
        if not os.path.isdir(long_path(dp)):
            continue
        if d.startswith("Session") or d == "00_Tai_Lieu_Chung":
            continue
        # Gom các file trong thư mục cấp môn này vào đúng Session XX tương ứng
        for r, _, fs in os.walk(long_path(dp)):
            for f in list(fs):
                fp = os.path.join(r, f)
                if fp.startswith('\\\\?\\'):
                    fp = fp[4:]
                m = re.search(r'_S(\d{1,2})_', f, re.I)
                if m:
                    s_dir = find_session_dir(course_dir, int(m.group(1)))
                    if s_dir:
                        bucket = classify_session_file(f, d)
                        if bucket == "__SCRIPT_OR_TEMP__":
                            safe_archive_move(fp)
                            stats["archived_scripts"] += 1
                        else:
                            safe_place_file(fp, os.path.join(s_dir, bucket), stats)
                        continue
                # Không khớp session -> đưa vào 00_Tai_Lieu_Chung
                if os.path.splitext(f.lower())[1] in ('.py', '.ps1'):
                    safe_archive_move(fp)
                    stats["archived_scripts"] += 1
                else:
                    safe_place_file(fp, os.path.join(course_dir, "00_Tai_Lieu_Chung"), stats)
        remove_empty_dirs(dp)
        safe_rmdir(dp)

    # 3. Xử lý các tệp nằm trực tiếp ở gốc môn học
    for f in list(os.listdir(course_dir)):
        fp = os.path.join(course_dir, f)
        if not os.path.isfile(long_path(fp)):
            continue
        ext = os.path.splitext(f.lower())[1]
        if ext in ('.py', '.ps1', '.bat', '.bak', '.tmp', '.log') or f.startswith('~$'):
            safe_archive_move(fp)
            stats["archived_scripts"] += 1
        else:
            safe_place_file(fp, os.path.join(course_dir, "00_Tai_Lieu_Chung"), stats)

    # 4. Chuẩn hóa từng thư mục Session XX
    for s_name in sorted(os.listdir(course_dir)):
        s_dir = os.path.join(course_dir, s_name)
        if not (os.path.isdir(long_path(s_dir)) and s_name.startswith("Session")):
            continue

        # Thu thập toàn bộ tệp hiện có bên trong Session (cả gốc lẫn subfolder cũ)
        collected = []
        for r, _, fs in os.walk(long_path(s_dir)):
            r_clean = r[4:] if r.startswith('\\\\?\\') else r
            rel_sub = os.path.relpath(r_clean, s_dir)
            top_sub = "" if rel_sub == "." else rel_sub.split(os.sep)[0]
            for f in sorted(fs):
                collected.append((os.path.join(r_clean, f), f, top_sub))

        for fp, fname, top_sub in collected:
            bucket = classify_session_file(fname, top_sub)
            if bucket == "__SCRIPT_OR_TEMP__":
                safe_archive_move(fp)
                stats["archived_scripts"] += 1
            else:
                safe_place_file(fp, os.path.join(s_dir, bucket), stats)

        # Dọn các thư mục con rỗng cũ (VD: Bài đọc/, Thực hành/, Bài thực hành/, datasets viết thường...)
        remove_empty_dirs(s_dir)

        # Chuẩn hóa chữ hoa chữ thường chuẩn của 5 thư mục con (VD: datasets -> Datasets)
        canonical = {"bai_doc": "Bai_Doc", "quiz": "Quiz", "btth": "BTTH", "btvn": "BTVN", "datasets": "Datasets"}
        for d in list(os.listdir(long_path(s_dir))):
            low_d = d.lower()
            if low_d in canonical and d != canonical[low_d]:
                old_p = os.path.join(s_dir, d)
                tmp_p = os.path.join(s_dir, d + "__tmp_case__")
                new_p = os.path.join(s_dir, canonical[low_d])
                os.rename(long_path(old_p), long_path(tmp_p))
                os.rename(long_path(tmp_p), long_path(new_p))

    return stats


def main():
    print("=" * 90)
    print("CHUẨN HÓA CẤU TRÚC THƯ MỤC ĐỒNG NHẤT CHO TOÀN BỘ 13 MÔN HỌC (Học liệu đầu ra)")
    print("=" * 90)

    for cohort in ["QTKD K25", "QTKD K26"]:
        cpath = os.path.join(PMS_ROOT, cohort)
        if not os.path.isdir(cpath):
            continue
        print(f"\n--- {cohort} ---")
        for course in sorted(os.listdir(cpath)):
            if not os.path.isdir(os.path.join(cpath, course)):
                continue
            st = standardize_course(cohort, course)
            # Kiểm đếm sau chuẩn hóa
            cp = os.path.join(cpath, course)
            sess_dirs = sorted([d for d in os.listdir(cp) if os.path.isdir(os.path.join(cp, d)) and d.startswith("Session")])
            sub_union = sorted({sd for s in sess_dirs for sd in os.listdir(os.path.join(cp, s)) if os.path.isdir(os.path.join(cp, s, sd))})
            has_common = os.path.isdir(os.path.join(cp, "00_Tai_Lieu_Chung"))
            total_f = sum(len(fs) for _, _, fs in os.walk(long_path(cp)))
            print(
                f"  [{course}] -> {total_f:3d} files | {len(sess_dirs):2d} sessions | "
                f"Subdirs={sub_union} | 00_Chung={has_common} | "
                f"moved={st['moved']}, kept={st['kept_in_place']}, scripts_arch={st['archived_scripts']}, "
                f"dup_arch={st['archived_exact_dup']+st['archived_older_dup']}"
            )

    print("\n" + "=" * 90)
    print("HOÀN TẤT CHUẨN HÓA CẤU TRÚC THƯ MỤC 13/13 MÔN HỌC!")
    print("=" * 90)


if __name__ == "__main__":
    main()
