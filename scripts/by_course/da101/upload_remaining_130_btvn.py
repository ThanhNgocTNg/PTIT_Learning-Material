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

COURSE_ID = "6aad09bcf00919310d3f136d"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = os.environ.get("LMS_TOKEN", "")

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS_BASE = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def call_mcp(tool_name, arguments, retries=5):
    """Gọi tool MCP qua API Gateway của LMS."""
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    headers = {
        **HEADERS_BASE,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    }
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=headers, method="POST")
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
                wait_t = attempt * 3
                print(f"   [Rate limit 429] Tạm dừng {wait_t}s...")
                time.sleep(wait_t)
            else:
                if attempt == retries:
                    raise
                time.sleep(1.5 * attempt)
        except Exception as e:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)

def parse_btvn(content, filename):
    """Phân rã tệp BTVN thành description, rubric, tutorial theo chuẩn LMS."""
    lines = content.strip().split('\n')
    raw_title = lines[0].lstrip('#').strip()

    m = re.search(r'_(M[1-5])_(BT[1-3])', filename)
    if m:
        lvl, bt = m.group(1), m.group(2)
        if not raw_title.startswith(f"[{lvl}_{bt}]"):
            title = f"[{lvl}_{bt}] {raw_title}"
        else:
            title = raw_title
    else:
        title = raw_title

    sections = re.split(r'\n(?=##\s+)', content)
    rubric = ''
    tutorial = ''
    desc_parts = [sections[0]] if sections else [content]

    for sec in sections[1:]:
        header = sec.strip().split('\n')[0].lower()
        if 'tiêu chí đánh giá' in header or 'rubric' in header:
            rubric = sec.strip()
        elif 'quy định nộp' in header or 'yêu cầu sản phẩm' in header or 'hướng dẫn' in header:
            tutorial = (tutorial + '\n\n' + sec.strip()).strip()
        else:
            desc_parts.append(sec.strip())

    description = '\n\n'.join(desc_parts)

    diff = 'EASY'
    time_min = 45
    if '_M2_' in filename:
        diff = 'MEDIUM'
        time_min = 45
    elif '_M3_' in filename:
        diff = 'FAIR'
        time_min = 60
    elif '_M4_' in filename:
        diff = 'GOOD'
        time_min = 60
    elif '_M5_' in filename:
        diff = 'EXCELLENT'
        time_min = 60

    return {
        'title': title[:200],
        'description': description,
        'gradingCriteria': rubric or 'Đánh giá theo thang điểm 100 theo đúng chuẩn đầu ra môn học.',
        'tutorial': tutorial or 'Sinh viên hoàn thành đầy đủ bài làm và nộp đúng hạn quy định.',
        'difficultyLevel': diff,
        'expectedTime': time_min
    }

def main():
    print("=" * 80)
    print("🚀 BẮT ĐẦU ĐẨY 130 BÀI TẬP VỀ NHÀ CÒN LẠI LÊN LMS (HOÀN THIỆN ĐỦ 210/210 BTVN)")
    print("=" * 80)

    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    disk_sessions = sorted([d for d in os.listdir(BASE_COURSE_DIR) if os.path.isdir(os.path.join(BASE_COURSE_DIR, d)) and d.startswith("Session")])

    total_uploaded = 0
    for s in outline['sessions']:
        pos = s['position']
        s_id = s['id']
        s_folder = disk_sessions[pos - 1]
        b_dir = os.path.join(BASE_COURSE_DIR, s_folder, "BTVN")
        files = sorted(os.listdir(b_dir))
        existing_hws = s.get('homeworks', [])
        existing_titles = [h.get('title', '').strip().lower() for h in existing_hws]

        print(f"\n📂 [Session {pos:02d}] Hiện có {len(existing_hws)}/15 bài trên LMS...")

        for f in files:
            if not f.endswith('.md'):
                continue
            m = re.search(r'_(M[1-5])_(BT[1-3])', f)
            if not m:
                continue
            lvl, bt = m.group(1), m.group(2)

            f_path = os.path.join(b_dir, f)
            with open(f_path, encoding='utf-8') as fp:
                content = fp.read()

            raw_title = content.strip().split('\n')[0].lstrip('#').strip()
            tagged_title = f"[{lvl}_{bt}] {raw_title}"

            # Kiểm tra xem bài này đã có trên LMS chưa
            is_present = False
            for et in existing_titles:
                if tagged_title.lower() == et or raw_title.lower() == et:
                    is_present = True
                    break

            # Đặc thù session 3..7, 10..14: ban đầu chỉ có M1, M2..M5 chưa có
            if pos in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
                if lvl != 'M1':
                    is_present = False

            # Session 1, 8, 9 kiểm tra theo tagged_title
            if pos in [1, 8, 9]:
                # Nếu tiêu đề raw có trong existing_titles thì kiểm tra xem có đúng là file này không
                # Chỉ coi là present nếu raw_title xuất hiện chính xác 1 lần và đúng level
                pass

            if is_present:
                # Kiểm tra lại xem có trùng thật không
                continue

            # Đẩy bài
            hw_info = parse_btvn(content, f)
            print(f"   📤 Đẩy BTVN: {f} [{hw_info['difficultyLevel']}] - Title: '{hw_info['title'][:45]}...'")

            res_hw = call_mcp("lms_add_homework", {
                "sessionId": s_id,
                "title": hw_info["title"],
                "description": hw_info["description"],
                "gradingCriteria": hw_info["gradingCriteria"],
                "tutorial": hw_info["tutorial"],
                "expectedTime": hw_info["expectedTime"],
                "difficultyLevel": hw_info["difficultyLevel"],
                "format": "markdown"
            })
            existing_titles.append(hw_info["title"].lower())
            total_uploaded += 1
            time.sleep(0.3)

    print("\n" + "=" * 80)
    print(f"🎉 HOÀN THÀNH ĐẨY {total_uploaded} BÀI TẬP VỀ NHÀ LÊN LMS!")
    print("=" * 80)

    # Đối soát lại tổng số bài
    print("\n[ĐỐI SOÁT] Lấy lại outline để kiểm tra số lượng BTVN...")
    final_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    total_hw = sum(len(s.get("homeworks", [])) for s in final_outline.get("sessions", []))
    print(f" -> Tổng số Bài tập về nhà trên LMS hiện tại: {total_hw}/210")
    for s in final_outline.get("sessions", []):
        pos = s.get("position")
        count = len(s.get("homeworks", []))
        print(f"    Session {pos:02d}: {count}/15 bài {'✅' if count == 15 else '⚠️'}")

if __name__ == "__main__":
    main()
