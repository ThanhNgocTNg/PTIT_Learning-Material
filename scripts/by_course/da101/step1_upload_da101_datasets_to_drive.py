# -*- coding: utf-8 -*-
"""
step1_upload_da101_datasets_to_drive.py
================================================================================
1. Mở quyền truy cập công khai (anyoneWithLink = reader) cho thư mục gốc DA101
   (ID: 1uxsq2l0MKB2W9tMEDktqI0yifoaMGCS-) trên Google Drive để toàn bộ các thư mục
   con, Google Sheets, CSV gốc và DATA_DICTIONARY.md kế thừa quyền xem cho sinh viên.
2. Tạo 14 thư mục Session 01..14/datasets (cùng thư mục Dataset tổng hợp shortcut).
3. Tải lên toàn bộ 56 tệp CSV gốc + 56 tệp Google Sheets chuyển đổi trực tiếp +
   14 tệp DATA_DICTIONARY.md.
4. Lưu incremental vào scripts/by_course/da101/drive_manifest.json (tự động retry
   khi gặp giới hạn quota phút của Google Drive).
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
import subprocess

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation"
)
DRIVE_ROOT_ID = "1uxsq2l0MKB2W9tMEDktqI0yifoaMGCS-"
GDRIVE_CMD = os.environ.get("GDRIVE_CMD") or str(_Path.home() / ".gemini/antigravity/bin/gdrive.cmd")
MANIFEST_OUT = os.path.join(ROOT, "scripts/by_course/da101/drive_manifest.json")

SHEET_MIME = "application/vnd.google-apps.spreadsheet"
FOLDER_MIME = "application/vnd.google-apps.folder"


def run_gdrive(args, retries=12, ignore_sharing=True):
    flags = ["--ignore-sharing-checks"] if ignore_sharing else []
    cmd = [GDRIVE_CMD] + flags + args
    for attempt in range(1, retries + 1):
        res = subprocess.run(
            cmd, capture_output=True, text=True, encoding="utf-8", errors="replace"
        )
        if res.returncode == 0:
            time.sleep(0.35)
            return res.stdout.strip()
        err = (res.stderr or res.stdout or "").strip()
        if attempt < retries:
            if any(k in err for k in ("rateLimitExceeded", "RATE_LIMIT_EXCEEDED", "Quota exceeded")):
                wait_s = 15.0 + attempt * 6.0
                print(f"  [Drive RateLimit] Waiting {wait_s:.0f}s before retry {attempt}/{retries}...", flush=True)
                time.sleep(wait_s)
            else:
                time.sleep(2.0 * attempt)
        else:
            raise RuntimeError(f"gdrive failed ({args}): {err}")


def parse_id(out_text: str) -> str:
    m = re.search(r"\(ID:\s*([A-Za-z0-9_\-]+)\)", out_text)
    if m:
        return m.group(1)
    try:
        data = json.loads(out_text)
        if isinstance(data, dict) and "id" in data:
            return data["id"]
    except Exception:
        pass
    raise ValueError(f"Cannot parse Drive ID from output: {out_text}")


def list_folder(folder_id: str) -> list:
    out = run_gdrive(["readonly", "ls", folder_id, "--max", "200", "--json"])
    if not out:
        return []
    data = json.loads(out)
    return data if isinstance(data, list) else []


def ensure_subfolder(parent_id: str, existing_items: list, target_name: str) -> str:
    for it in existing_items:
        if it.get("mimeType") == FOLDER_MIME and it.get("name", "").strip().lower() == target_name.strip().lower():
            return it["id"]
    out = run_gdrive(["mutate", "mkdir", target_name, "--parent", parent_id, "--json"])
    fid = parse_id(out)
    existing_items.append({"id": fid, "name": target_name, "mimeType": FOLDER_MIME})
    return fid


def save_manifest(manifest: dict):
    with open(MANIFEST_OUT, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)


def main():
    manifest = {}
    if os.path.exists(MANIFEST_OUT):
        try:
            manifest = json.load(open(MANIFEST_OUT, encoding="utf-8"))
        except Exception:
            manifest = {}

    manifest["drive_root_id"] = DRIVE_ROOT_ID
    manifest["drive_root_url"] = f"https://drive.google.com/drive/folders/{DRIVE_ROOT_ID}"
    manifest.setdefault("sessions", {})

    print("1. Mở quyền truy cập công khai (anyone reader) cho thư mục gốc DA101...", flush=True)
    info_raw = run_gdrive(["readonly", "info", DRIVE_ROOT_ID, "--json"], ignore_sharing=False)
    info_obj = json.loads(info_raw)
    perms = info_obj.get("permissions", [])
    if not any(p.get("type") == "anyone" for p in perms):
        run_gdrive(["mutate", "share", DRIVE_ROOT_ID, "--type", "anyone", "--role", "reader", "--notify=false"], ignore_sharing=False)
        print("   -> Đã bật chia sẻ công khai (Anyone with the link - Reader) cho DA101!", flush=True)
    else:
        print("   -> Thư mục DA101 đã có quyền chia sẻ công khai!", flush=True)

    root_items = list_folder(DRIVE_ROOT_ID)
    top_ds_id = ensure_subfolder(DRIVE_ROOT_ID, root_items, "Dataset")
    manifest["top_dataset_folder_id"] = top_ds_id
    manifest["top_dataset_folder_url"] = f"https://drive.google.com/drive/folders/{top_ds_id}"
    save_manifest(manifest)

    local_sessions = sorted([
        d for d in os.listdir(COURSE_DIR)
        if os.path.isdir(os.path.join(COURSE_DIR, d)) and d.startswith("Session ")
    ])
    assert len(local_sessions) == 14, f"Expected 14 sessions, got {len(local_sessions)}"

    for s_name in local_sessions:
        print(f"\n--- Xử lý {s_name} ---", flush=True)
        s_folder_id = ensure_subfolder(DRIVE_ROOT_ID, root_items, s_name)
        s_sub_items = list_folder(s_folder_id)
        ds_folder_id = ensure_subfolder(s_folder_id, s_sub_items, "datasets")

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

        s_info = manifest["sessions"].get(s_name, {})
        s_info.update({
            "session_folder_id": s_folder_id,
            "session_folder_url": f"https://drive.google.com/drive/folders/{s_folder_id}",
            "datasets_folder_id": ds_folder_id,
            "datasets_folder_url": f"https://drive.google.com/drive/folders/{ds_folder_id}",
        })
        s_info.setdefault("csvs", {})

        local_ds_dir = os.path.join(COURSE_DIR, s_name, "Datasets")
        for fname in sorted(os.listdir(local_ds_dir)):
            fpath = os.path.join(local_ds_dir, fname)
            if not os.path.isfile(fpath):
                continue

            if fname == "DATA_DICTIONARY.md":
                if fname in raw_by_name:
                    dd_id = raw_by_name[fname]["id"]
                    run_gdrive(["mutate", "update", dd_id, fpath])
                else:
                    out = run_gdrive(["mutate", "upload", fpath, "--parent", ds_folder_id, "--json"])
                    dd_id = parse_id(out)
                s_info["data_dictionary_id"] = dd_id
                s_info["data_dictionary_url"] = f"https://drive.google.com/file/d/{dd_id}/view"
                print(f"  + DATA_DICTIONARY.md -> {dd_id}", flush=True)

            elif fname.lower().endswith(".csv"):
                stem = fname[:-4]
                # 1. Raw CSV
                if fname in raw_by_name:
                    csv_id = raw_by_name[fname]["id"]
                else:
                    out = run_gdrive(["mutate", "upload", fpath, "--parent", ds_folder_id, "--json"])
                    csv_id = parse_id(out)

                # 2. Google Sheets
                if stem in sheet_by_stem:
                    sheet_id = sheet_by_stem[stem]["id"]
                else:
                    out = run_gdrive(["mutate", "upload", fpath, "--mime-type", SHEET_MIME, "--parent", ds_folder_id, "--json"])
                    sheet_id = parse_id(out)
                    # Clean `.csv` suffix on Google Sheet name if gdrive kept it
                    run_gdrive(["mutate", "rename", sheet_id, stem])

                s_info["csvs"][fname] = {
                    "csv_id": csv_id,
                    "csv_url": f"https://drive.google.com/file/d/{csv_id}/view",
                    "sheet_id": sheet_id,
                    "sheet_url": f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit",
                }
                print(f"  + {fname} -> CSV={csv_id} | Sheet={sheet_id}", flush=True)
                manifest["sessions"][s_name] = s_info
                save_manifest(manifest)

        manifest["sessions"][s_name] = s_info
        save_manifest(manifest)

    # Also create shortcuts for all 14 session dataset folders inside top-level Dataset folder
    top_items = list_folder(top_ds_id)
    existing_sc = {it.get("name", "") for it in top_items}
    for s_name in local_sessions:
        sc_name = f"{s_name[:10]} - Datasets"
        if sc_name not in existing_sc:
            target_ds_id = manifest["sessions"][s_name]["datasets_folder_id"]
            sc_out = run_gdrive(["mutate", "create-shortcut", target_ds_id, top_ds_id, "--json"])
            sc_id = parse_id(sc_out)
            run_gdrive(["mutate", "rename", sc_id, sc_name])

    print("\n=== HOÀN TẤT TẢI LÊN 100% BỘ DATASETS DA101 LÊN GOOGLE DRIVE ===", flush=True)


if __name__ == "__main__":
    main()
