# -*- coding: utf-8 -*-
"""
upload_btvn_extra_to_lms.py
================================================================================
Đẩy bổ sung 150 Bài tập về nhà mới (BT2 & BT3 cho 5 mức độ M1..M5 x 15 Sessions)
lên hệ thống LMS cho môn DA301 (Course ID: 6af53721cb04c964ce4d75f6)
để mỗi buổi học đạt đủ chuẩn 15 BTVN (3 EASY, 3 MEDIUM, 3 FAIR, 3 GOOD, 3 EXCELLENT),
tổng cộng 225 BTVN toàn môn.

Tính năng an toàn:
- Kiểm tra lms_get_course_outline trước khi đẩy (Idempotent: tuyệt đối không tạo trùng).
- Tự động thử lại khi gặp giới hạn tốc độ (HTTP 429) hoặc lỗi mạng tạm thời.
- Đối soát xác nhận lại 15/15 buổi sau khi hoàn tất.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import re
import json
import time
import ssl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6af53721cb04c964ce4d75f6"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = os.environ.get("LMS_TOKEN", "")

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

LEVEL_MAP = {
    "M1": ("EASY", 45),
    "M2": ("MEDIUM", 45),
    "M3": ("FAIR", 60),
    "M4": ("GOOD", 60),
    "M5": ("EXCELLENT", 60),
}


def call_mcp(tool_name, arguments, retries=6):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=HEADERS, method="POST")
            with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
                body = resp.read().decode('utf-8')
                parsed = json.loads(body)
                if "error" in parsed:
                    raise RuntimeError(f"MCP error: {parsed['error']}")
                result = parsed.get("result", {})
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
                print(f"   [Rate limit 429] Tạm dừng {wait_t}s...", flush=True)
                time.sleep(wait_t)
            else:
                if attempt == retries:
                    raise
                time.sleep(2 * attempt)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(2 * attempt)


def parse_btvn(content, filename):
    lines = content.strip().split('\n')
    title = lines[0].lstrip('#').strip()

    sections = re.split(r'\n(?=##\s+)', content)
    desc_parts = [sections[0]] if sections else [content]
    rubric = ''
    tutorial = ''

    for sec in sections[1:]:
        header = sec.strip().split('\n')[0].lower()
        if 'tiêu chí đánh giá' in header or 'rubric' in header:
            rubric = sec.strip()
        elif 'hướng dẫn nộp' in header or 'yêu cầu nộp' in header or 'hướng dẫn thực hiện và nộp' in header:
            tutorial = sec.strip()
        else:
            desc_parts.append(sec.strip())

    description = '\n\n'.join(desc_parts)

    m_match = re.search(r'_(M[1-5])_', filename)
    m_key = m_match.group(1) if m_match else "M1"
    diff, exp_time = LEVEL_MAP[m_key]

    return {
        "title": title[:200],
        "description": description,
        "tutorial": tutorial or "Sinh viên hoàn thành bài làm và nộp đúng thời hạn quy định trên hệ thống LMS.",
        "gradingCriteria": rubric or "Đánh giá theo thang điểm 10.0 theo đúng chuẩn đầu ra.",
        "difficultyLevel": diff,
        "expectedTime": exp_time,
        "format": "markdown"
    }


def main():
    print("=" * 80, flush=True)
    print(f"BẮT ĐẦU ĐẨY BỔ SUNG 150 BTVN LÊN LMS CHO MÔN DA301 (COURSE ID: {COURSE_ID})", flush=True)
    print("=" * 80, flush=True)

    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    sessions = sorted(outline.get("sessions", []), key=lambda x: x.get("position", 0))
    print(f" -> Đã tải cấu trúc {len(sessions)} buổi học từ LMS.", flush=True)

    disk_sessions = sorted([
        d for d in os.listdir(BASE_COURSE_DIR)
        if os.path.isdir(os.path.join(BASE_COURSE_DIR, d)) and d.startswith("Session")
    ])
    assert len(disk_sessions) == 15, f"Kỳ vọng 15 thư mục Session, thấy {len(disk_sessions)}"

    uploaded_count = 0
    skipped_count = 0

    target_pairs = [
        ("M1", "BT2"), ("M1", "BT3"),
        ("M2", "BT2"), ("M2", "BT3"),
        ("M3", "BT2"), ("M3", "BT3"),
        ("M4", "BT2"), ("M4", "BT3"),
        ("M5", "BT2"), ("M5", "BT3"),
    ]

    for s in sessions:
        pos = s["position"]
        s_id = s["id"]
        s_folder = disk_sessions[pos - 1]
        btvn_dir = os.path.join(BASE_COURSE_DIR, s_folder, "BTVN")

        existing_titles = {h.get("title", "").strip().lower() for h in s.get("homeworks", [])}
        print(f"\n[Session {pos:02d}] Hiện có {len(existing_titles)} BTVN trên LMS (Session ID: {s_id})", flush=True)

        for level, bt in target_pairs:
            fname = f"DA301_S{pos:02d}_BTVN_{level}_{bt}.md"
            fpath = os.path.join(btvn_dir, fname)
            if not os.path.exists(fpath):
                raise FileNotFoundError(f"Thiếu file {fpath}")

            with open(fpath, "r", encoding="utf-8") as fp:
                raw = fp.read()

            hw = parse_btvn(raw, fname)
            t_low = hw["title"].strip().lower()

            if t_low in existing_titles:
                print(f"   [SKIP] Đã có trên LMS: {fname}", flush=True)
                skipped_count += 1
                continue

            res = call_mcp("lms_add_homework", {
                "sessionId": s_id,
                "title": hw["title"],
                "description": hw["description"],
                "tutorial": hw["tutorial"],
                "gradingCriteria": hw["gradingCriteria"],
                "difficultyLevel": hw["difficultyLevel"],
                "expectedTime": hw["expectedTime"],
                "format": "markdown"
            })
            hw_id = res.get("id", res.get("homeworkId", "OK")) if isinstance(res, dict) else "OK"
            print(f"   [OK] {fname} [{hw['difficultyLevel']}/{hw['expectedTime']}p] -> {hw_id}", flush=True)
            existing_titles.add(t_low)
            uploaded_count += 1
            time.sleep(0.25)

    print("\n" + "=" * 80, flush=True)
    print(f"HOÀN TẤT ĐẨY BỔ SUNG: Đã thêm mới {uploaded_count} bài | Bỏ qua (đã có) {skipped_count} bài.", flush=True)
    print("ĐANG KIỂM TRA ĐỐI SOÁT LẠI TOÀN BỘ 15 BUỔI TRÊN LMS...", flush=True)
    print("=" * 80, flush=True)

    verify = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    v_sessions = sorted(verify.get("sessions", []), key=lambda x: x.get("position", 0))
    total_hws = 0
    all_15 = True
    for s in v_sessions:
        cnt = len(s.get("homeworks", []))
        total_hws += cnt
        status = "PASS (15/15)" if cnt == 15 else f"WARN ({cnt}/15)"
        if cnt != 15:
            all_15 = False
        print(f"  Session {s['position']:02d}: {cnt} BTVN trên LMS -> {status}", flush=True)

    print("-" * 80, flush=True)
    print(f"TỔNG SỐ BTVN MÔN DA301 TRÊN LMS: {total_hws}/225 | KẾT QUẢ: {'PASS 100%' if all_15 else 'CHƯA ĐỦ'}", flush=True)
    print("=" * 80, flush=True)


if __name__ == "__main__":
    main()
