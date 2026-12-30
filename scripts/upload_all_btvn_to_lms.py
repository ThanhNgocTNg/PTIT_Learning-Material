from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[1]

import urllib.request
import urllib.error
import json
import glob
import time
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://lmsapi.rikkeiedu.com/v1/mcp"
headers = {
    "Authorization": f"Bearer {os.environ.get('LMS_TOKEN', '')}",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def mcp_call(tool_name, arguments, max_retries=3):
    body = json.dumps({
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }).encode("utf-8")
    
    for attempt in range(1, max_retries + 1):
        try:
            req = urllib.request.Request(url, data=body, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=30) as resp:
                resp_json = json.loads(resp.read().decode("utf-8"))
                if "result" in resp_json and not resp_json.get("result", {}).get("isError"):
                    return resp_json["result"]
                else:
                    print(f"  [Attempt {attempt}] MCP result error: {resp_json}")
        except Exception as e:
            print(f"  [Attempt {attempt}] Network/HTTP error: {e}")
        time.sleep(1.5)
    return None

# Step 1: Get Course Outline
course_id = "6aad0965f00919310d3f11b7"
print(f"Fetching course outline for {course_id}...")
res = mcp_call("lms_get_course_outline", {"courseId": course_id})
if not res:
    print("Failed to get course outline!")
    sys.exit(1)

outline = json.loads(res["content"][0]["text"])
sessions = outline["sessions"]
print(f"Found {len(sessions)} sessions on LMS.")

# Map session position to session object
session_map = {}
for s in sessions:
    pos = s.get("position", 0)
    session_map[pos] = {
        "id": s["id"],
        "title": s.get("title", ""),
        "existing_hw_titles": [h.get("title", "").strip().lower() for h in s.get("homeworks", [])]
    }

base_path = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến")

total_uploaded = 0
total_skipped = 0
total_failed = 0

for pos in range(1, 18):
    s_info = session_map.get(pos)
    if not s_info:
        print(f"Session {pos:02d} not found in outline!")
        continue
        
    s_id = s_info["id"]
    existing_titles = s_info["existing_hw_titles"]
    
    s_dirs = glob.glob(os.path.join(base_path, f"Session {pos:02d}*"))
    if not s_dirs:
        print(f"Session {pos:02d} folder not found on disk!")
        continue
        
    btvn_dir = os.path.join(s_dirs[0], "BTVN")
    if not os.path.exists(btvn_dir):
        print(f"BTVN folder not found for Session {pos:02d}!")
        continue
        
    files = sorted(os.listdir(btvn_dir))
    print(f"\n==========================================")
    print(f"Processing Session {pos:02d} ({len(existing_titles)} existing HWs on LMS, {len(files)} files on disk)")
    print(f"==========================================")
    
    for f in files:
        if not f.endswith(".md"):
            continue
            
        file_path = os.path.join(btvn_dir, f)
        with open(file_path, "r", encoding="utf-8") as fp:
            content = fp.read()
            
        lines = content.strip().split("\n")
        raw_title = lines[0].lstrip("#").strip()
        
        # Check if already uploaded
        # Normalize title for matching
        norm_title = raw_title.lower()
        # Also check core title (after colon)
        core_title = norm_title.split(":", 1)[1].strip() if ":" in norm_title else norm_title
        
        is_already_uploaded = False
        for et in existing_titles:
            et_core = et.split(":", 1)[1].strip() if ":" in et else et
            if core_title[:30] in et_core or et_core[:30] in core_title:
                is_already_uploaded = True
                break
                
        if is_already_uploaded:
            print(f"  [SKIPPED - Already on LMS]: {f} -> {raw_title[:60]}")
            total_skipped += 1
            continue
            
        # Parse sections
        sections = re.split(r"\n##\s+", content)
        description_parts = []
        tutorial = ""
        grading_criteria = ""
        expected_time = 45
        
        for sec in sections:
            sec_clean = sec.strip()
            sec_header = sec_clean.split("\n")[0].strip().lower()
            if "thông tin bài tập" in sec_header:
                time_m = re.search(r"(\d+)\s*phút", sec_clean)
                if time_m:
                    expected_time = int(time_m.group(1))
            elif any(k in sec_header for k in ["bối cảnh", "tình huống", "dữ liệu", "nhiệm vụ"]):
                description_parts.append("## " + sec_clean)
            elif any(k in sec_header for k in ["sản phẩm đầu ra", "hướng dẫn nộp"]):
                tutorial = "## " + sec_clean
            elif any(k in sec_header for k in ["tiêu chí đánh giá", "rubric"]):
                grading_criteria = "## " + sec_clean
                
        if not description_parts:
            description = content
        else:
            description = "\n\n".join(description_parts)
            
        diff_level = "EASY"
        if "_PT_" in f:
            diff_level = "MEDIUM"
            if expected_time < 45: expected_time = 45
        elif "_VDNC_" in f:
            diff_level = "FAIR"
            if expected_time < 45: expected_time = 45
        elif "_ST_" in f:
            diff_level = "GOOD"
            if expected_time < 60: expected_time = 60
        elif "_TK_" in f:
            diff_level = "EXCELLENT"
            if expected_time < 60: expected_time = 60
        else:
            diff_level = "EASY"
            if expected_time < 30: expected_time = 30
            
        payload = {
            "sessionId": s_id,
            "title": raw_title[:200],
            "description": description,
            "difficultyLevel": diff_level,
            "expectedTime": expected_time,
            "gradingCriteria": grading_criteria if grading_criteria else "Theo thang điểm 10 quy định tại đề bài.",
            "tutorial": tutorial if tutorial else "Nộp bài trực tiếp qua hệ thống LMS trước thời hạn quy định."
        }
        
        print(f"  Uploading: {f} ({diff_level}, {expected_time}m)...", end=" ", flush=True)
        resp = mcp_call("lms_add_homework", payload)
        if resp:
            print("OK")
            total_uploaded += 1
            existing_titles.append(norm_title)
        else:
            print("FAILED")
            total_failed += 1
            
        time.sleep(0.4)

print("\n==========================================")
print(f"UPLOAD COMPLETED!")
print(f"Total uploaded: {total_uploaded}")
print(f"Total skipped: {total_skipped}")
print(f"Total failed: {total_failed}")
print("==========================================")

