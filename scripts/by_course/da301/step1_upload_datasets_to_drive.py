# -*- coding: utf-8 -*-
"""
step1_upload_datasets_to_drive.py
================================================================================
Tải toàn bộ bộ Dataset (CSV gốc + Google Sheets + DATA_DICTIONARY.md) của 15 Sessions
môn DA301 lên Google Drive (Root folder: 1PERn2pDLKlYY46qstOKGDLcRgVAHPEe_).
Tạo thêm shortcut tập trung tại thư mục Dataset tổng (11jSg12GMkYySibu9CvxJuFmaf6h6pP4D).
Lưu toàn bộ ID & URL ra drive_manifest.json để bước 2 đính vào 225 file BTVN.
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
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")
DRIVE_ROOT_ID = "1PERn2pDLKlYY46qstOKGDLcRgVAHPEe_"
TOP_DATASET_FOLDER_ID = "11jSg12GMkYySibu9CvxJuFmaf6h6pP4D"
GDRIVE_CMD = os.environ.get("GDRIVE_CMD") or str(_Path.home() / ".gemini/antigravity/bin/gdrive.cmd")
MANIFEST_OUT = str(REPO_ROOT / "scripts/by_course/da301/drive_manifest.json")

SHEET_MIME = "application/vnd.google-apps.spreadsheet"
FOLDER_MIME = "application/vnd.google-apps.folder"
SHORTCUT_MIME = "application/vnd.google-apps.shortcut"


RECENT_CUTOFF = "2026-11-27T03:35:00"


def run_gdrive(args, retries=8):
    cmd = [GDRIVE_CMD] + args
    for attempt in range(1, retries + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode == 0:
            time.sleep(0.35)
            return res.stdout.strip()
        err = (res.stderr or res.stdout or "").strip()
        if attempt < retries:
            if "rateLimitExceeded" in err or "RATE_LIMIT_EXCEEDED" in err or "Quota exceeded" in err:
                time.sleep(15.0 + attempt * 5.0)
            else:
                time.sleep(2.0 * attempt)
        else:
            raise RuntimeError(f"gdrive failed ({args}): {err}")


def parse_id_from_output(out_text):
    # Matches (ID: xxxxx) or JSON {"id": "..."}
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


def list_folder(folder_id):
    out = run_gdrive(["readonly", "ls", folder_id, "--max", "200", "--json"])
    if not out:
        return []
    data = json.loads(out)
    return data if isinstance(data, list) else []


def ensure_subfolder(parent_id, existing_items, target_name):
    for it in existing_items:
        if it.get("mimeType") == FOLDER_MIME and it.get("name", "").lower() == target_name.lower():
            return it["id"]
    out = run_gdrive(["mutate", "mkdir", target_name, "--parent", parent_id])
    return parse_id_from_output(out)


def process_session(session_name, session_drive_id):
    local_ds_dir = os.path.join(BASE_DIR, session_name, "Datasets")
    sub_items = list_folder(session_drive_id)

    datasets_folder_id = ensure_subfolder(session_drive_id, sub_items, "datasets")
    btvn_folder_id = ensure_subfolder(session_drive_id, sub_items, "BTVN")

    ds_items = list_folder(datasets_folder_id)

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

    session_info = {
        "session_folder_id": session_drive_id,
        "session_folder_url": f"https://drive.google.com/drive/folders/{session_drive_id}",
        "datasets_folder_id": datasets_folder_id,
        "datasets_folder_url": f"https://drive.google.com/drive/folders/{datasets_folder_id}",
        "btvn_folder_id": btvn_folder_id,
        "btvn_folder_url": f"https://drive.google.com/drive/folders/{btvn_folder_id}",
        "data_dictionary_id": "",
        "data_dictionary_url": "",
        "csvs": {}
    }

    local_files = sorted(os.listdir(local_ds_dir))
    for fname in local_files:
        fpath = os.path.join(local_ds_dir, fname)
        if not os.path.isfile(fpath):
            continue

        if fname == "DATA_DICTIONARY.md":
            if fname in raw_by_name:
                dd_id = raw_by_name[fname]["id"]
                if raw_by_name[fname].get("modifiedTime", "") < RECENT_CUTOFF:
                    run_gdrive(["mutate", "update", dd_id, fpath])
            else:
                out = run_gdrive(["mutate", "upload", fpath, "--parent", datasets_folder_id])
                dd_id = parse_id_from_output(out)
            session_info["data_dictionary_id"] = dd_id
            session_info["data_dictionary_url"] = f"https://drive.google.com/file/d/{dd_id}/view"

        elif fname.lower().endswith(".csv"):
            stem = fname[:-4]
            # 1. Raw CSV upload or update
            if fname in raw_by_name:
                csv_id = raw_by_name[fname]["id"]
                if raw_by_name[fname].get("modifiedTime", "") < RECENT_CUTOFF:
                    run_gdrive(["mutate", "update", csv_id, fpath])
            else:
                out = run_gdrive(["mutate", "upload", fpath, "--parent", datasets_folder_id])
                csv_id = parse_id_from_output(out)

            # 2. Google Sheets upload or update
            if stem in sheet_by_stem:
                sh_item = sheet_by_stem[stem]
                sheet_id = sh_item["id"]
                if sh_item.get("modifiedTime", "") < RECENT_CUTOFF:
                    run_gdrive(["mutate", "update", sheet_id, fpath, "--mime-type", SHEET_MIME])
                if sh_item.get("name") != stem:
                    run_gdrive(["mutate", "rename", sheet_id, stem])
            else:
                out = run_gdrive(["mutate", "upload", fpath, "--mime-type", SHEET_MIME, "--parent", datasets_folder_id])
                sheet_id = parse_id_from_output(out)
                run_gdrive(["mutate", "rename", sheet_id, stem])

            session_info["csvs"][fname] = {
                "csv_id": csv_id,
                "csv_url": f"https://drive.google.com/file/d/{csv_id}/view",
                "sheet_id": sheet_id,
                "sheet_url": f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit"
            }

    print(f"[OK] {session_name[:10]} -> Uploaded/Updated {len(session_info['csvs'])} CSVs + Sheets + Data Dictionary", flush=True)
    return session_name, session_info


def main():
    print("Đang quét danh mục thư mục gốc DA301 trên Google Drive...", flush=True)
    root_items = list_folder(DRIVE_ROOT_ID)
    drive_sessions = {}
    for it in root_items:
        if it.get("mimeType") == FOLDER_MIME and it.get("name", "").startswith("Session"):
            m = re.match(r"Session\s+(\d+)", it["name"])
            if m:
                drive_sessions[int(m.group(1))] = it

    local_sessions = sorted([
        d for d in os.listdir(BASE_DIR)
        if os.path.isdir(os.path.join(BASE_DIR, d)) and d.startswith("Session")
    ])
    assert len(local_sessions) == 15, f"Expected 15 local sessions, got {len(local_sessions)}"

    manifest = {
        "drive_root_id": DRIVE_ROOT_ID,
        "drive_root_url": f"https://drive.google.com/drive/folders/{DRIVE_ROOT_ID}",
        "top_dataset_folder_id": TOP_DATASET_FOLDER_ID,
        "top_dataset_folder_url": f"https://drive.google.com/drive/folders/{TOP_DATASET_FOLDER_ID}",
        "sessions": {}
    }

    tasks = []
    for s_name in local_sessions:
        s_num = int(re.match(r"Session\s+(\d+)", s_name).group(1))
        if s_num in drive_sessions:
            s_drive_id = drive_sessions[s_num]["id"]
        else:
            out = run_gdrive(["mutate", "mkdir", s_name, "--parent", DRIVE_ROOT_ID])
            s_drive_id = parse_id_from_output(out)
        tasks.append((s_name, s_drive_id))

    print(f"Bắt đầu tải song song bộ Dataset của {len(tasks)} Sessions lên Google Drive...", flush=True)
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = {executor.submit(process_session, s_name, s_id): s_name for s_name, s_id in tasks}
        for fut in as_completed(futures):
            s_name, s_info = fut.result()
            manifest["sessions"][s_name] = s_info

    # Sort sessions in manifest
    manifest["sessions"] = dict(sorted(manifest["sessions"].items(), key=lambda x: x[0]))

    # Create shortcuts in top-level Dataset folder (11jSg12GMkYySibu9CvxJuFmaf6h6pP4D)
    print("\nĐang tạo lối tắt (Shortcuts) tập trung trong thư mục 'Dataset' gốc...", flush=True)
    existing_top_ds = {it.get("name", ""): it for it in list_folder(TOP_DATASET_FOLDER_ID)}
    for s_name, s_info in manifest["sessions"].items():
        shortcut_title = f"{s_name} - Datasets"
        if shortcut_title not in existing_top_ds:
            out = run_gdrive(["mutate", "create-shortcut", s_info["datasets_folder_id"], TOP_DATASET_FOLDER_ID])
            sc_id = parse_id_from_output(out)
            run_gdrive(["mutate", "rename", sc_id, shortcut_title])
            print(f"  + Shortcut: {shortcut_title}", flush=True)

    with open(MANIFEST_OUT, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    total_csvs = sum(len(v["csvs"]) for v in manifest["sessions"].values())
    print(f"\nHOÀN TẤT BƯỚC 1! Đã đồng bộ {total_csvs} CSV + {total_csvs} Google Sheets + 15 DATA_DICTIONARY.md lên Drive.")
    print(f"Đã lưu manifest tại: {MANIFEST_OUT}", flush=True)


if __name__ == "__main__":
    main()
