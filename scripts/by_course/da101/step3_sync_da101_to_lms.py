# -*- coding: utf-8 -*-
"""
step3_sync_da101_to_lms.py
================================================================================
Đồng bộ toàn bộ 14 BTTH + 210 BTVN đã nâng cấp bộ dữ liệu lớn & gắn link
Google Drive / Google Sheets của môn DA101 - Data Analyst Foundation
(Course ID: 6aad09bcf00919310d3f136d) lên hệ thống LMS:
1. BTTH (14 buổi Session 01 .. Session 14):
   - Cắt bỏ hoàn toàn phần Rubric (## 5. Tiêu chí đánh giá...) và các nhãn điểm thừa.
   - Đính kèm Phiếu trình bày bài làm đã chuẩn hóa.
   - Gắn trực tiếp danh sách tài nguyên đính kèm (`resources`: link Google Sheets,
     link CSV gốc, link DATA_DICTIONARY.md) VÀ link trực tiếp trong đề bài.
   - Đặt `isRequired: False` (không bắt buộc) theo đúng quy chuẩn LMS mới nhất.
2. BTVN (210 bài = 14 buổi x 15 bài M1..M5 x BT1..BT3):
   - Khớp 1-1 với 15 bài BTVN hiện có của từng buổi trên LMS (theo tiêu đề hoặc
     vị trí 1..15) để gọi `lms_update_homework` ghi đè sạch sẽ, tuyệt đối KHÔNG
     tạo bản ghi trùng lặp.
   - Map chuẩn mức độ Bloom: M1=EASY, M2=FAIR, M3=MEDIUM, M4=GOOD, M5=EXCELLENT.
3. Kiểm tra trạng thái Publish của khóa học DA101 và xuất bản snapshot mới nếu
   khóa học đã có bản publish.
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
import ssl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_ID = "6aad09bcf00919310d3f136d"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")

COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation"
)
BAK_DIR = os.path.join(
    ROOT, "backups/output_bak/learning_material/output/pms/QTKD K26/DA101 - Data Analyst Foundation"
)
MANIFEST_PATH = os.path.join(ROOT, "scripts/by_course/da101/drive_manifest.json")

sys.path.insert(0, os.path.join(ROOT, "scripts/by_course/da101"))
from da101_dataset_specs import SESSION_SPECS

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS_BASE = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
}


def call_mcp(tool_name: str, arguments: dict, retries: int = 6):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {
        **HEADERS_BASE,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=headers, method="POST")
            with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
                body = resp.read().decode("utf-8")
                parsed = json.loads(body)
                if "error" in parsed:
                    raise RuntimeError(f"MCP error on {tool_name}: {parsed['error']}")
                result = parsed.get("result", {})
                if result.get("isError"):
                    raise RuntimeError(f"MCP tool error on {tool_name}: {result}")
                content = result.get("content", [])
                if content and content[0].get("type") == "text":
                    raw_text = content[0].get("text", "")
                    try:
                        return json.loads(raw_text)
                    except Exception:
                        return raw_text
                return result
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_t = attempt * 4
                print(f"   [429 Rate Limit] Chờ {wait_t}s...", flush=True)
                time.sleep(wait_t)
            elif attempt == retries:
                raise
            else:
                time.sleep(1.5 * attempt)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)


def clean_practical_lab(raw_md: str) -> str:
    """Strip Rubric section and score/task-count labels per AGENTS.md."""
    parts = re.split(r"\n(?=##\s+\d*\.?\s*(?:tiêu chí đánh giá|rubric))", raw_md, flags=re.I)
    cleaned = parts[0].strip()
    cleaned = re.sub(r"\(\s*\d+\s*Tasks?\s*bắt\s*buộc\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\(\s*\d+\s*phút\s*[—\-]\s*[^)\n]*?\d+%\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\(\s*[\d\.,]+\s*Điểm\s*\)", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\n---\s*$", "", cleaned).strip()
    return cleaned


def parse_btvn(content: str, filename: str) -> dict:
    lines = content.strip().splitlines()
    title = lines[0].lstrip("#").strip()

    sections = re.split(r"\n(?=##\s+)", content)
    rubric = ""
    tutorial = ""
    desc_parts = [sections[0]] if sections else [content]

    for sec in sections[1:]:
        header = sec.strip().splitlines()[0].lower()
        if "tiêu chí đánh giá" in header or "rubric" in header:
            rubric = sec.strip()
        elif "yêu cầu sản phẩm" in header or "quy định nộp" in header or "hướng dẫn" in header:
            tutorial = (tutorial + "\n\n" + sec.strip()).strip()
        else:
            desc_parts.append(sec.strip())

    assert "| :---" not in rubric, f"Forbidden Markdown table in Rubric of {filename}!"
    assert "docs.google.com/spreadsheets" in content, f"Missing Google Sheets link in {filename}!"

    if "_M1_" in filename:
        diff, exp_min = "EASY", 40
    elif "_M2_" in filename:
        diff, exp_min = "FAIR", 45
    elif "_M3_" in filename:
        diff, exp_min = "MEDIUM", 50
    elif "_M4_" in filename:
        diff, exp_min = "GOOD", 55
    else:
        diff, exp_min = "EXCELLENT", 60

    return {
        "title": title[:200],
        "description": "\n\n".join(desc_parts),
        "gradingCriteria": rubric,
        "tutorial": tutorial,
        "difficultyLevel": diff,
        "expectedTime": exp_min,
        "format": "markdown",
    }


def main():
    manifest = json.load(open(MANIFEST_PATH, encoding="utf-8"))
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    lms_sessions = {s["position"]: s for s in outline.get("sessions", [])}
    assert len(lms_sessions) == 14, f"Expected 14 sessions on LMS, got {len(lms_sessions)}"

    pr_upd, pr_add = 0, 0
    hw_upd, hw_add = 0, 0

    for s_pos in range(1, 15):
        s_key = f"{s_pos:02d}"
        spec = SESSION_SPECS[s_key]
        s_folder = spec["folder"]
        s_man = manifest["sessions"][s_folder]
        s_lms = lms_sessions[s_pos]
        s_id = s_lms["id"]

        print(f"\n--- [Session {s_key}] {s_lms['name']} (id={s_id}) ---", flush=True)

        # 1. ĐỒNG BỘ BTTH (isRequired=False + resources đính kèm Google Sheets/Drive)
        lab_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Practical_Lab.md")
        wk_path = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Phieu_Trinh_Bay_Bai_Lam.md")

        cleaned_lab = clean_practical_lab(open(lab_path, encoding="utf-8").read())
        assert "Tiêu chí đánh giá sản phẩm" not in cleaned_lab, f"Rubric leaked in {lab_path}"
        assert "docs.google.com/spreadsheets" in cleaned_lab, f"Missing Sheets link in {lab_path}"
        if os.path.exists(wk_path):
            wk_cleaned = re.sub(r"\(\s*[\d\.,]+\s*Điểm\s*\)", "", open(wk_path, encoding="utf-8").read().strip(), flags=re.I)
            cleaned_lab = cleaned_lab + "\n\n---\n\n" + wk_cleaned

        p_csv = spec["primary_csv"]
        m_csv = spec["master_csv"]
        p_info = s_man["csvs"][p_csv]
        m_info = s_man["csvs"][m_csv]
        resources = [
            {"label": f"Google Sheets: {p_csv}", "url": p_info["sheet_url"]},
            {"label": f"CSV gốc: {p_csv}", "url": p_info["csv_url"]},
            {"label": f"Google Sheets (Bảng chuẩn): {m_csv}", "url": m_info["sheet_url"]},
            {"label": "Từ điển dữ liệu (DATA_DICTIONARY.md)", "url": s_man["data_dictionary_url"]},
            {"label": f"Thư mục Datasets Session {s_key}", "url": s_man["datasets_folder_url"]},
        ]

        practices = s_lms.get("practices", [])
        pr_title = practices[0]["title"] if practices else f"Bài tập thực hành: {s_folder.split('-', 1)[-1].strip()}"
        if practices:
            pr_id = practices[0]["id"]
            call_mcp("lms_update_practice", {
                "blockId": pr_id,
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
                "resources": resources,
            })
            pr_upd += 1
            print(f"  + [BTTH UPDATED] blockId={pr_id} (isRequired=False, 5 Drive resources)", flush=True)
        else:
            call_mcp("lms_add_practice", {
                "sessionId": s_id,
                "title": pr_title,
                "content": cleaned_lab,
                "format": "markdown",
                "isRequired": False,
                "submissionType": "LINK",
                "resources": resources,
            })
            pr_add += 1
            print(f"  + [BTTH ADDED] sessionId={s_id} (isRequired=False, 5 Drive resources)", flush=True)
        time.sleep(0.25)

        # 2. ĐỒNG BỘ 15 BTVN (Khớp 1-1 không tạo trùng)
        existing_hws = sorted(s_lms.get("homeworks", []), key=lambda x: x.get("position", 0))
        by_title = {h["title"].strip(): h["id"] for h in existing_hws}
        used_ids = set()

        btvn_files = sorted(glob.glob(os.path.join(COURSE_DIR, s_folder, "BTVN", "DA101_S*_BTVN_*.md")))
        assert len(btvn_files) == 15, f"Expected 15 BTVNs in {s_folder}, got {len(btvn_files)}"

        s_u, s_a = 0, 0
        for idx, bf in enumerate(btvn_files):
            fname = os.path.basename(bf)
            parsed = parse_btvn(open(bf, encoding="utf-8").read(), fname)
            t = parsed["title"]
            bak_bf = os.path.join(BAK_DIR, s_folder, "BTVN", fname)
            old_t = open(bak_bf, encoding="utf-8").readline().lstrip("#").strip() if os.path.exists(bak_bf) else ""

            target_hw_id = None
            if t in by_title and by_title[t] not in used_ids:
                target_hw_id = by_title[t]
            elif old_t and old_t in by_title and by_title[old_t] not in used_ids:
                target_hw_id = by_title[old_t]
            elif idx < len(existing_hws) and existing_hws[idx]["id"] not in used_ids:
                target_hw_id = existing_hws[idx]["id"]

            if target_hw_id:
                used_ids.add(target_hw_id)
                call_mcp("lms_update_homework", {"homeworkId": target_hw_id, **parsed})
                hw_upd += 1
                s_u += 1
            else:
                call_mcp("lms_add_homework", {"sessionId": s_id, **parsed})
                hw_add += 1
                s_a += 1
            time.sleep(0.18)

        print(f"  + [BTVN S{s_key}] Hoàn tất 15/15 bài (updated={s_u}, added={s_a})", flush=True)

    # 3. Kiểm tra publish-status của DA101 và re-publish nếu khóa đã từng publish
    try:
        req = urllib.request.Request(f"{STAFF_API}/courses/{COURSE_ID}/publish-status", headers=HEADERS_BASE)
        pub_st = json.loads(urllib.request.urlopen(req, context=ctx, timeout=15).read().decode("utf-8")).get("data", {})
        print(f"\n[Publish Status DA101] version={pub_st.get('version')} | hasUnpublishedChanges={pub_st.get('hasUnpublishedChanges')}", flush=True)
        if (pub_st.get("version") or 0) > 0 and pub_st.get("hasUnpublishedChanges"):
            p_req = urllib.request.Request(
                f"{STAFF_API}/courses/{COURSE_ID}/publish",
                data=b"{}",
                headers={**HEADERS_BASE, "Content-Type": "application/json"},
                method="POST",
            )
            p_res = json.loads(urllib.request.urlopen(p_req, context=ctx, timeout=30).read().decode("utf-8"))
            print(f"  -> Đã xuất bản (Publish) phiên bản mới cho DA101! statusCode={p_res.get('statusCode')}", flush=True)
    except Exception as e:
        print(f"  [Info] Publish check note: {e}", flush=True)

    print("\n" + "=" * 75)
    print(f"HOÀN TẤT ĐỒNG BỘ DA101 LÊN LMS:")
    print(f"  • BTTH : updated={pr_upd}, added={pr_add} (tổng {pr_upd + pr_add}/14, isRequired=False)")
    print(f"  • BTVN : updated={hw_upd}, added={hw_add} (tổng {hw_upd + hw_add}/210)")
    print("=" * 75, flush=True)


if __name__ == "__main__":
    main()
