# -*- coding: utf-8 -*-
"""
sync_updated_datasets_to_drive.py
================================================================================
Cập nhật in-place các tệp CSV và DATA_DICTIONARY.md đã thay đổi sau Feedback Lần 1
lên đúng File ID cũ trên Google Drive (giữ nguyên 100% URL Google Drive & Google Sheets
đã nhúng trong toàn bộ 14 BTTH và 210 BTVN).
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import filecmp
import json
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(ROOT, "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")
BAK_DIR = os.path.join(ROOT, "backups/output_bak/learning_material/output/pms/QTKD K26/DA101 - Data Analyst Foundation_pre_fb1_20261215")
MANIFEST_PATH = os.path.join(ROOT, "scripts/by_course/da101/drive_manifest.json")


def run_gdrive(args, retries=8):
    cmd = ["gdrive", "--ignore-sharing-checks"] + args
    for attempt in range(1, retries + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", shell=True)
        if res.returncode == 0:
            time.sleep(0.35)
            return res.stdout.strip()
        err = (res.stderr or res.stdout or "").strip()
        if attempt < retries:
            if any(k in err for k in ("rateLimitExceeded", "RATE_LIMIT_EXCEEDED", "Quota exceeded")):
                wait_s = 12.0 + attempt * 5.0
                print(f"  [RateLimit] Waiting {wait_s:.0f}s (retry {attempt}/{retries})...", flush=True)
                time.sleep(wait_s)
            else:
                time.sleep(1.5 * attempt)
        else:
            raise RuntimeError(f"gdrive failed ({args}): {err}")


def main():
    manifest = json.load(open(MANIFEST_PATH, encoding="utf-8"))
    upd_csv, upd_sheet, upd_dd, skipped = 0, 0, 0, 0

    for s_name, s_info in sorted(manifest["sessions"].items()):
        local_ds = os.path.join(COURSE_DIR, s_name, "Datasets")
        bak_ds = os.path.join(BAK_DIR, s_name, "Datasets")
        print(f"\n--- {s_name} ---", flush=True)

        # 1. DATA_DICTIONARY.md
        dd_local = os.path.join(local_ds, "DATA_DICTIONARY.md")
        dd_bak = os.path.join(bak_ds, "DATA_DICTIONARY.md")
        if os.path.exists(dd_local) and (not os.path.exists(dd_bak) or not filecmp.cmp(dd_local, dd_bak, shallow=False)):
            dd_id = s_info.get("data_dictionary_id")
            if dd_id:
                run_gdrive(["mutate", "update", dd_id, dd_local])
                upd_dd += 1
                print(f"  [OK DD] DATA_DICTIONARY.md -> {dd_id}", flush=True)

        # 2. Changed CSVs -> update raw CSV & Google Sheet in-place
        for fname, finfo in sorted(s_info.get("csvs", {}).items()):
            f_local = os.path.join(local_ds, fname)
            f_bak = os.path.join(bak_ds, fname)
            if not os.path.exists(f_local):
                continue
            if os.path.exists(f_bak) and filecmp.cmp(f_local, f_bak, shallow=False):
                skipped += 1
                continue

            csv_id = finfo.get("csv_id")
            sheet_id = finfo.get("sheet_id")
            if csv_id:
                run_gdrive(["mutate", "update", csv_id, f_local])
                upd_csv += 1
            if sheet_id:
                run_gdrive(["mutate", "update", sheet_id, f_local])
                upd_sheet += 1
            print(f"  [OK CSV+Sheet] {fname} -> csv={csv_id} | sheet={sheet_id}", flush=True)

    print(f"\n[DONE DRIVE SYNC] Updated: {upd_dd} DATA_DICTIONARY, {upd_csv} raw CSVs, {upd_sheet} Google Sheets | Unchanged skipped: {skipped} CSVs", flush=True)


if __name__ == "__main__":
    main()
