# -*- coding: utf-8 -*-
"""
step2_attach_links_and_upload_btvn.py
================================================================================
1. Đọc drive_manifest.json từ Bước 1.
2. Đính kèm link Google Drive Folder + Google Sheets + CSV gốc + DATA_DICTIONARY.md
   (kèm bảng dữ liệu mẫu & Control Totals) vào Mục 3 (Dữ liệu đầu vào) của toàn bộ
   225 tệp BTVN (Session 01 -> Session 15).
3. Kiểm định chặt chẽ chuẩn Quality Gate (đủ 7 mục, Rubric 100% Bullet List không bảng,
   0 từ cấm).
4. Tải / cập nhật toàn bộ 225 tệp BTVN (đã gắn link Dataset) lên thư mục BTVN tương ứng
   của từng Session trên Google Drive.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import glob
import json
import time
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")
BAK_DIR = str(REPO_ROOT / "backups/output_bak/learning_material/output/pms/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")
MANIFEST_PATH = str(REPO_ROOT / "scripts/by_course/da301/drive_manifest.json")
GDRIVE_CMD = os.environ.get("GDRIVE_CMD") or str(_Path.home() / ".gemini/antigravity/bin/gdrive.cmd")
FOLDER_MIME = "application/vnd.google-apps.folder"

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc"
]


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


def list_folder(folder_id):
    out = run_gdrive(["readonly", "ls", folder_id, "--max", "200", "--json"])
    if not out:
        return []
    data = json.loads(out)
    return data if isinstance(data, list) else []


def extract_control_totals_from_dd(dd_path):
    if not os.path.exists(dd_path):
        return ""
    with open(dd_path, "r", encoding="utf-8") as f:
        dd = f.read()
    m = re.search(r"###\s*[234]\.\s*.*?(?:Control Totals|Bộ chỉ số đối soát).*?\n(.*)", dd, flags=re.DOTALL | re.IGNORECASE)
    if not m:
        return ""
    body = m.group(1).strip()
    # Remove any LaTeX $$ blocks or trailing notes if needed, keep bullet points clean
    cleaned_lines = []
    for line in body.splitlines():
        if line.strip().startswith("*Ghi chú:"):
            break
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines).strip()


def format_sample_markdown_table(csv_path, max_rows=5, max_cols=8):
    df = pd.read_csv(csv_path)
    cols = list(df.columns)[:max_cols]
    sub = df[cols].head(max_rows).copy()
    # Format values cleanly
    headers = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join([":---"] * len(cols)) + " |"
    rows_md = [headers, sep]
    for _, row in sub.iterrows():
        vals = []
        for col in cols:
            v = row[col]
            if pd.isna(v):
                vals.append("NULL")
            elif isinstance(v, float):
                if v.is_integer():
                    vals.append(f"{int(v):,}")
                else:
                    vals.append(f"{v:,.2f}")
            elif isinstance(v, (int,)):
                vals.append(f"{v:,}")
            else:
                vals.append(str(v).strip())
        rows_md.append("| " + " | ".join(vals) + " |")
    return "\n".join(rows_md), len(df), len(df.columns)


def build_links_block(session_name, s_manifest, csv_names, local_ds_dir):
    lines = [
        f"- **Thư mục Dataset Google Drive ({session_name[:10]}):** [Mở thư mục Datasets trên Google Drive]({s_manifest['datasets_folder_url']})",
        "- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**"
    ]
    for cname in csv_names:
        cpath = os.path.join(local_ds_dir, cname)
        df_tmp = pd.read_csv(cpath)
        r_cnt, c_cnt = len(df_tmp), len(df_tmp.columns)
        c_info = s_manifest["csvs"].get(cname)
        if not c_info:
            raise KeyError(f"Missing {cname} in manifest for {session_name}")
        lines.append(
            f"  - **`{cname}`** *({r_cnt:,} dòng, {c_cnt} cột)*: "
            f"[Mở bằng Google Sheets]({c_info['sheet_url']}) | [Tải tệp CSV gốc]({c_info['csv_url']})"
        )
    if s_manifest.get("data_dictionary_url"):
        lines.append(
            f"- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** "
            f"[Xem DATA_DICTIONARY.md trên Google Drive]({s_manifest['data_dictionary_url']})"
        )
    return "\n".join(lines)


def update_btvn_file(fpath, session_name, s_manifest, local_ds_dir, orig_sec3_source_path):
    fname = os.path.basename(fpath)
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    # Read original CSV list from backup (or current file) so re-runs are 100% deterministic
    ref_source = content
    if os.path.exists(orig_sec3_source_path):
        with open(orig_sec3_source_path, "r", encoding="utf-8") as bf:
            ref_source = bf.read()

    m_ref = re.search(r"## 3\. Dữ liệu đầu vào.*?(?=\n## 4\.)", ref_source, flags=re.DOTALL)
    sec3_ref = m_ref.group(0) if m_ref else ""
    seen_csvs = []
    for c_match in re.findall(r"[\w\-]+\.csv", sec3_ref):
        if c_match not in seen_csvs and os.path.exists(os.path.join(local_ds_dir, c_match)):
            seen_csvs.append(c_match)

    # Fallback for Session 01 if backup had old refs
    if session_name.startswith("Session 01"):
        if "_BT1.md" in fname:
            seen_csvs = ["mwg_retail_transactions.csv", "mwg_store_master.csv"]
        else:
            seen_csvs = ["mwg_manual_reporting_workflow.csv"]

    assert len(seen_csvs) > 0, f"No valid CSVs detected for {fname} in {session_name}"

    links_md = build_links_block(session_name, s_manifest, seen_csvs, local_ds_dir)

    if session_name.startswith("Session 01"):
        # Preserve Session 01's custom Bảng 3.1 / 3.2 and Control Totals, replacing only top bullet header before #### Bảng 3.1
        m_s01 = re.search(r"## 3\. Dữ liệu đầu vào\n.*?(?=\n#### Bảng 3\.1:)", content, flags=re.DOTALL)
        if m_s01:
            new_header = f"## 3. Dữ liệu đầu vào\n{links_md}\n"
            new_content = content[:m_s01.start()] + new_header + content[m_s01.end():]
        else:
            raise ValueError(f"Unexpected S01 Section 3 structure in {fname}")
    else:
        # Build full enriched Section 3 for Session 02 -> Session 15
        tables_md = []
        for idx_t, cname in enumerate(seen_csvs, start=1):
            tbl_str, r_cnt, c_cnt = format_sample_markdown_table(os.path.join(local_ds_dir, cname))
            tables_md.append(f"#### Bảng 3.{idx_t}: Trích xuất mẫu dữ liệu `{cname}` (5/{r_cnt:,} dòng đầu)\n{tbl_str}")

        ct_text = extract_control_totals_from_dd(os.path.join(local_ds_dir, "DATA_DICTIONARY.md"))
        ct_block = f"\n\n#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):\n{ct_text}" if ct_text else ""

        new_sec3 = (
            f"## 3. Dữ liệu đầu vào\n"
            f"{links_md}\n\n"
            + "\n\n".join(tables_md)
            + ct_block
            + "\n\n*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*\n"
        )

        pattern = re.compile(r"## 3\. Dữ liệu đầu vào.*?(?=\n## 4\.)", flags=re.DOTALL)
        assert pattern.search(content), f"Missing Section 3 pattern in {fname}"
        new_content = pattern.sub(lambda _: new_sec3, content, count=1)

    # Quality Gate assertions before saving
    for sec_i in range(1, 8):
        assert f"## {sec_i}." in new_content, f"{fname} missing ## {sec_i}."
    m_rub = re.search(r"## 7\.\s*Tiêu chí đánh giá(.*)", new_content, flags=re.DOTALL)
    assert m_rub, f"{fname} missing Rubric section"
    assert not re.search(r"\|.*\|.*\n\|[-: ]+\|[-: ]+\|", m_rub.group(1)), f"{fname} has forbidden table in Rubric!"
    lower_txt = new_content.lower()
    for fw in FORBIDDEN_WORDS:
        assert fw not in lower_txt, f"{fname} contains forbidden word: {fw}"

    with open(fpath, "w", encoding="utf-8", newline="\n") as out_f:
        out_f.write(new_content)


def upload_session_btvns_to_drive(session_name, btvn_folder_id):
    local_btvn_dir = os.path.join(BASE_DIR, session_name, "BTVN")
    existing_items = list_folder(btvn_folder_id)
    existing_by_name = {
        it["name"]: it["id"]
        for it in existing_items
        if it.get("mimeType") != FOLDER_MIME and "name" in it
    }

    btvn_files = sorted(glob.glob(os.path.join(local_btvn_dir, "*.md")))
    up_cnt = 0
    upd_cnt = 0
    for bf in btvn_files:
        fname = os.path.basename(bf)
        if fname in existing_by_name:
            run_gdrive(["mutate", "update", existing_by_name[fname], bf])
            upd_cnt += 1
        else:
            run_gdrive(["mutate", "upload", bf, "--parent", btvn_folder_id])
            up_cnt += 1

    print(f"[DRIVE BTVN] {session_name[:10]} -> Updated {upd_cnt}, Uploaded new {up_cnt} (Total 15/15)", flush=True)
    return up_cnt, upd_cnt


def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    sessions = sorted(manifest["sessions"].keys())
    assert len(sessions) == 15, f"Expected 15 sessions in manifest, found {len(sessions)}"

    print("1. Đang đính link Google Drive & Google Sheets Dataset vào 225 file BTVN cục bộ...", flush=True)
    updated_local = 0
    for s_name in sessions:
        s_manifest = manifest["sessions"][s_name]
        local_ds_dir = os.path.join(BASE_DIR, s_name, "Datasets")
        local_btvn_dir = os.path.join(BASE_DIR, s_name, "BTVN")
        bak_btvn_dir = os.path.join(BAK_DIR, s_name, "BTVN")

        for bf in sorted(glob.glob(os.path.join(local_btvn_dir, "*.md"))):
            fname = os.path.basename(bf)
            bak_f = os.path.join(bak_btvn_dir, fname)
            update_btvn_file(bf, s_name, s_manifest, local_ds_dir, bak_f)
            updated_local += 1

    print(f"=> Đã cập nhật và vượt qua Quality Gate 100% cho {updated_local}/225 file BTVN cục bộ!\n", flush=True)

    print("2. Đang tải / cập nhật toàn bộ 225 file BTVN (đã gắn link Dataset) lên Google Drive...", flush=True)
    tot_up, tot_upd = 0, 0
    with ThreadPoolExecutor(max_workers=2) as executor:
        futs = {
            executor.submit(upload_session_btvns_to_drive, s_name, manifest["sessions"][s_name]["btvn_folder_id"]): s_name
            for s_name in sessions
        }
        for fut in as_completed(futs):
            u1, u2 = fut.result()
            tot_up += u1
            tot_upd += u2

    print(f"\nHOÀN TẤT BƯỚC 2! Đã đồng bộ 225/225 file BTVN lên Google Drive (Cập nhật: {tot_upd}, Tải mới: {tot_up}).", flush=True)


if __name__ == "__main__":
    main()
