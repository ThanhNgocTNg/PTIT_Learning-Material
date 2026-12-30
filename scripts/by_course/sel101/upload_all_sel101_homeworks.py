from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import urllib.request, ssl, sys, os, json, glob, re, time

sys.stdout.reconfigure(encoding='utf-8')
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

TOKEN = os.environ.get("LMS_TOKEN", "")
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
COURSE_ID = "6aad0965f00919310d3f11b7"
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến")

headers_base = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0"
}

def call_mcp(tool_name, arguments, retries=3):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')

    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=headers_base, method="POST")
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
                    except:
                        return raw_text
                return result
        except Exception as e:
            print(f"  [Thử lại {attempt}/{retries}] Lỗi gọi {tool_name}: {e}", file=sys.stderr)
            if attempt < retries:
                time.sleep(2 * attempt)
            else:
                raise

order_map = [
    ('VDCB', 'BT1', 'EASY'), ('VDCB', 'BT2', 'EASY'), ('VDCB', 'BT3', 'EASY'),
    ('PT', 'BT1', 'MEDIUM'), ('PT', 'BT2', 'MEDIUM'), ('PT', 'BT3', 'MEDIUM'),
    ('VDNC', 'BT1', 'FAIR'), ('VDNC', 'BT2', 'FAIR'), ('VDNC', 'BT3', 'FAIR'),
    ('ST', 'BT1', 'GOOD'), ('ST', 'BT2', 'GOOD'), ('ST', 'BT3', 'GOOD'),
    ('TK', 'BT1', 'EXCELLENT'), ('TK', 'BT2', 'EXCELLENT'), ('TK', 'BT3', 'EXCELLENT')
]

def main():
    print("=" * 80)
    print("=== TẢI TOÀN BỘ BÀI TẬP VỀ NHÀ (BTVN) LÊN LMS CHO MÔN SEL101 ===")
    print("=" * 80)

    # 1. Fetch current outline from LMS
    print("\n[Bước 1] Lấy cấu trúc khóa học hiện tại trên LMS...")
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    sessions = outline.get("sessions", [])
    print(f"Đã tìm thấy {len(sessions)} Session trên LMS.")

    session_map = {s["position"]: s for s in sessions}

    total_homeworks_uploaded = 0
    total_skipped = 0

    # Iterate through all sessions 1 to 17
    for pos in range(1, 18):
        if pos not in session_map:
            print(f"\n[CẢNH BÁO] Session {pos:02d} không tồn tại trên LMS!")
            continue

        sess = session_map[pos]
        s_id = sess["id"]
        s_name = sess["name"]

        print(f"\n" + "-" * 70)
        print(f"=== [Session {pos:02d}] {s_name} (ID: {s_id}) ===")
        print("-" * 70)

        # Get existing homeworks for this session
        existing_hws = {h.get("title"): h for h in sess.get("homeworks", [])}
        print(f"  Số BTVN hiện có trên LMS: {len(existing_hws)}")

        # Find session folder
        folders = glob.glob(os.path.join(BASE_DIR, f"Session {pos:02d}*"))
        if not folders:
            print(f"  [LỖI] Không tìm thấy thư mục cục bộ cho Session {pos:02d}!")
            continue

        sess_folder = folders[0]
        btvn_folder = os.path.join(sess_folder, "BTVN")
        if not os.path.exists(btvn_folder):
            print(f"  [LỖI] Không tìm thấy thư mục BTVN trong Session {pos:02d}!")
            continue

        btvn_files = glob.glob(os.path.join(btvn_folder, "*BTVN*.md"))

        for idx, (lvl, bt, diff) in enumerate(order_map, 1):
            matched = [f for f in btvn_files if f"_{lvl}_{bt}.md" in f]
            if not matched:
                print(f"  [LỖI] Không tìm thấy file BTVN cho {lvl}_{bt}!")
                continue

            hw_file = matched[0]
            with open(hw_file, 'r', encoding='utf-8') as fp:
                hw_content = fp.read()

            first_line = hw_content.strip().split('\n')[0]
            clean_title = first_line.replace('# Bài tập về nhà:', '').strip()
            lms_title = f"Bài tập {idx} - {clean_title}"

            # Check if this homework title already exists
            if any(lms_title.lower() == existing_title.lower() or f"bài tập {idx} -" in existing_title.lower() for existing_title in existing_hws):
                print(f"  [ĐÃ CÓ] Bài tập {idx:02d} đã tồn tại: '{lms_title}' -> Bỏ qua.")
                total_skipped += 1
                continue

            # Split description and gradingCriteria (Section 7)
            if '## 7. Tiêu chí đánh giá' in hw_content:
                parts = hw_content.split('## 7. Tiêu chí đánh giá')
                description = parts[0].strip()
                grading_criteria = '## 7. Tiêu chí đánh giá' + parts[1].strip()
            else:
                description = hw_content
                grading_criteria = ""

            time_m = re.search(r'Thời gian làm bài dự kiến:\*?\*?\s*(\d+)', hw_content)
            expected_time = int(time_m.group(1)) if time_m else (45 if diff in ['EASY', 'MEDIUM'] else 60)

            print(f"  -> Tải Bài tập {idx:02d} [{diff:9s}]: '{lms_title}' ({expected_time}p)...")
            call_mcp("lms_add_homework", {
                "sessionId": s_id,
                "title": lms_title,
                "description": description,
                "gradingCriteria": grading_criteria,
                "difficultyLevel": diff,
                "expectedTime": expected_time,
                "format": "markdown"
            })
            total_homeworks_uploaded += 1
            time.sleep(0.3)

    # 3. Final Verification
    print("\n" + "=" * 80)
    print("=== TIẾN HÀNH KIỂM TOÁN VÀ ĐỐI CHIẾU DỮ LIỆU SAU KHI TẢI ===")
    print("=" * 80)

    final_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    final_sessions = final_outline.get("sessions", [])

    total_final_hws = 0
    all_passed = True

    for s in final_sessions:
        hws = s.get("homeworks", [])
        cnt = len(hws)
        total_final_hws += cnt
        pos = s.get("position")
        s_name = s.get("name")
        status = "OK (15 bài)" if cnt == 15 else f"THIẾU ({cnt}/15 bài)"
        print(f"  Session {pos:02d} | {s_name}: {status}")
        if cnt != 15:
            all_passed = False

    print("=" * 80)
    print(f"TỔNG SỐ BTVN TRÊN LMS: {total_final_hws}/255 bài tập.")
    print(f"- Số bài tải mới thành công: {total_homeworks_uploaded}")
    print(f"- Số bài đã có từ trước: {total_skipped}")
    if all_passed and total_final_hws == 255:
        print("HOÀN THÀNH 100% - TẤT CẢ 17 BUỔI ĐỀU ĐÃ CÓ ĐỦ 15 BÀI TẬP VỀ NHÀ!")
    else:
        print("CẢNH BÁO: CẦN KIỂM TRA LẠI MỘT SỐ BUỔI CHƯA ĐỦ 15 BÀI TẬP!")
    print("=" * 80)

if __name__ == "__main__":
    main()
