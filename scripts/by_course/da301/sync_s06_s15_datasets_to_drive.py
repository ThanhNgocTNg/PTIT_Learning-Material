# -*- coding: utf-8 -*-
"""
sync_s06_s15_datasets_to_drive.py
================================================================================
Đồng bộ toàn bộ Datasets (CSV + Google Sheets + DATA_DICTIONARY.md) đã nâng cấp
của Session 06 -> Session 15 lên Google Drive và cập nhật drive_manifest.json.
KHÔNG ĐẨY LÊN LMS.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import json
import time
import glob
import subprocess

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
)
MANIFEST_PATH = os.path.join(ROOT, "scripts/by_course/da301/drive_manifest.json")
import shutil
GDRIVE_CMD = shutil.which("gdrive.cmd") or shutil.which("gdrive") or "gdrive.cmd"

SHEET_MIME = "application/vnd.google-apps.spreadsheet"
FOLDER_MIME = "application/vnd.google-apps.folder"

MODIFIED_CSVS = {
    "Session 06": {"thtruemilk_product_master.csv", "thtruemilk_regional_sales.csv"},
    "Session 07": {
        "ghtk_shipment_orders_batch.csv",
        "ghtk_tracking_scan_logs.csv",
        "ghtk_cod_reconciliation_batch.csv",
        "ghtk_multi_source_schema_sample.csv",
    },
    "Session 08": {"longchau_pharmacy_master.csv", "longchau_prescriptions_sales.csv"},
    "Session 09": {"jtexpress_hubs_master.csv", "jtexpress_tariffs.csv", "jtexpress_waybills_day1.csv"},
    "Session 10": {"wincommerce_pos_daily_demand.csv", "wincommerce_seasonal_sales_series.csv"},
    "Session 11": {"coopmart_fresh_inventory.csv", "coopmart_fresh_daily_sales.csv"},
    "Session 12": {"pnj_executive_kpi_snapshot.csv", "pnj_store_sales.csv"},
    "Session 13": {"doji_regional_target.csv", "doji_store_transactions.csv", "doji_branch_scorecard.csv"},
    "Session 14": {
        "viettelpost_transit_hubs.csv",
        "viettelpost_network_volume.csv",
        "vtp_enterprise_analytics_mvp_data.csv",
    },
    "Session 15": {
        "masan_cross_selling_matrix.csv",
        "masan_consumer_ecosystem.csv",
        "masan_capstone_stress_test_sales.csv",
    },
}


def run_gdrive(args, retries=8):
    cmd = [GDRIVE_CMD] + args
    for attempt in range(1, retries + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode == 0:
            time.sleep(0.30)
            return res.stdout.strip()
        err = (res.stderr or res.stdout or "").strip()
        if attempt < retries:
            if "rateLimitExceeded" in err or "RATE_LIMIT_EXCEEDED" in err or "Quota exceeded" in err:
                time.sleep(8.0 + attempt * 4.0)
            else:
                time.sleep(1.5 * attempt)
        else:
            raise RuntimeError(f"gdrive failed ({args}): {err}")


def parse_id(out_text: str) -> str:
    m = re.search(r"\(ID:\s*([A-Za-z0-9_\-]+)\)", out_text)
    if m:
        return m.group(1)
    data = json.loads(out_text)
    if isinstance(data, dict) and "id" in data:
        return data["id"]
    raise ValueError(f"Cannot parse Drive ID from: {out_text}")


def list_folder(folder_id: str) -> list:
    out = run_gdrive(["readonly", "ls", folder_id, "--max", "200", "--json"])
    return json.loads(out) if out else []


def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    session_keys = sorted([k for k in manifest["sessions"].keys() if any(k.startswith(f"Session {n:02d}") for n in range(6, 16))])

    for s_name in session_keys:
        s_prefix = s_name[:10]
        print(f"\n=== ĐỒNG BỘ GOOGLE DRIVE DATASETS: {s_name} ===", flush=True)
        s_info = manifest["sessions"][s_name]
        ds_folder_id = s_info["datasets_folder_id"]
        local_ds_dir = os.path.join(COURSE_DIR, s_name, "Datasets")

        ds_items = list_folder(ds_folder_id)
        raw_by_name = {}
        sheet_by_stem = {}
        for it in ds_items:
            nm = it.get("name", "")
            mt = it.get("mimeType", "")
            if mt == SHEET_MIME:
                stem = nm[:-4] if nm.lower().endswith(".csv") else nm
                sheet_by_stem[stem] = it
            elif mt != FOLDER_MIME:
                raw_by_name[nm] = it

        # 1. Update DATA_DICTIONARY.md
        dd_path = os.path.join(local_ds_dir, "DATA_DICTIONARY.md")
        if "DATA_DICTIONARY.md" in raw_by_name:
            dd_id = raw_by_name["DATA_DICTIONARY.md"]["id"]
            run_gdrive(["mutate", "update", dd_id, dd_path])
        else:
            out = run_gdrive(["mutate", "upload", dd_path, "--parent", ds_folder_id])
            dd_id = parse_id(out)
        s_info["data_dictionary_id"] = dd_id
        s_info["data_dictionary_url"] = f"https://drive.google.com/file/d/{dd_id}/view"
        print(f"  + DATA_DICTIONARY.md -> {dd_id}", flush=True)

        # 2. Sync modified or missing CSVs
        target_set = MODIFIED_CSVS.get(s_prefix, set())
        for local_csv in sorted(glob.glob(os.path.join(local_ds_dir, "*.csv"))):
            fname = os.path.basename(local_csv)
            stem = fname[:-4]
            need_sync = (fname in target_set) or (fname not in s_info.get("csvs", {}))
            if not need_sync:
                continue

            if fname in raw_by_name:
                csv_id = raw_by_name[fname]["id"]
                run_gdrive(["mutate", "update", csv_id, local_csv])
            else:
                out = run_gdrive(["mutate", "upload", local_csv, "--parent", ds_folder_id])
                csv_id = parse_id(out)

            if stem in sheet_by_stem:
                sheet_id = sheet_by_stem[stem]["id"]
                run_gdrive(["mutate", "update", sheet_id, local_csv, "--mime-type", SHEET_MIME])
                if sheet_by_stem[stem].get("name") != stem:
                    run_gdrive(["mutate", "rename", sheet_id, stem])
            else:
                out = run_gdrive(["mutate", "upload", local_csv, "--mime-type", SHEET_MIME, "--parent", ds_folder_id])
                sheet_id = parse_id(out)
                run_gdrive(["mutate", "rename", sheet_id, stem])

            s_info.setdefault("csvs", {})[fname] = {
                "csv_id": csv_id,
                "csv_url": f"https://drive.google.com/file/d/{csv_id}/view",
                "sheet_id": sheet_id,
                "sheet_url": f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit",
            }
            print(f"  + {fname} -> CSV={csv_id} | Sheet={sheet_id}", flush=True)

        s_info["csvs"] = dict(sorted(s_info["csvs"].items(), key=lambda x: x[0]))
        with open(MANIFEST_PATH, "w", encoding="utf-8", newline="\n") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)

    print("\nHOÀN TẤT 100% ĐỒNG BỘ DATASETS S06-S15 LÊN GOOGLE DRIVE & GOOGLE SHEETS!", flush=True)


if __name__ == "__main__":
    main()
