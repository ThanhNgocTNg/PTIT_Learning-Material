from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import urllib.request
import json
import ssl
import sys
import os
import re
import time

sys.stdout.reconfigure(encoding='utf-8')

TOKEN = os.environ.get("LMS_TOKEN", "")
URL = 'https://lmsapi.rikkeiedu.com/v1/mcp'
COURSE_ID = '6a98e37917c71a5181521502'
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MAN101 - Quản trị học")

# Session ID mapping on LMS
SESSION_MAP = {
    1: "6ab4ef922f8b9a2147a1720b",
    2: "6ab4efb02f8b9a2147a172d0",
    3: "6ab4efb22f8b9a2147a172dd",
    4: "6ab4efb82f8b9a2147a172f8",
    5: "6ab4efbf2f8b9a2147a1730b",
    6: "6ab4efc02f8b9a2147a17314",
    7: "6ab4efd52f8b9a2147a17336",
    8: "6ab4efd62f8b9a2147a1733f",
    9: "6ab4efd72f8b9a2147a17347",
    10: "6ab4efd82f8b9a2147a17353",
    11: "6ab4efd92f8b9a2147a1735b",
}

# The test homework created in Session 1 to be overwritten
TEST_HW_ID = "6ab4f0852f8b9a2147a1959b"

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def call_mcp(method, params, retries=3):
    payload = {
        'jsonrpc': '2.0',
        'id': int(time.time() * 1000) % 1000000,
        'method': 'tools/call',
        'params': {
            'name': method,
            'arguments': params
        }
    }
    req = urllib.request.Request(
        URL,
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'Authorization': f'Bearer {TOKEN}',
            'Content-Type': 'application/json',
            'Accept': 'application/json, text/event-stream',
            'User-Agent': 'Mozilla/5.0'
        },
        method='POST'
    )
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=35, context=ctx) as res:
                return json.loads(res.read().decode('utf-8'))
        except Exception as e:
            print(f"    [Attempt {attempt+1}/{retries}] Error calling {method}: {e}")
            if attempt < retries - 1:
                time.sleep(2)
            else:
                raise e

def get_difficulty(filename):
    if '_VDCB_' in filename:
        return 'EASY'
    elif '_PT_' in filename:
        return 'MEDIUM'
    elif '_VDNC_' in filename:
        return 'FAIR'
    elif '_ST_' in filename:
        return 'GOOD'
    elif '_TK_' in filename:
        return 'EXCELLENT'
    raise ValueError(f"Cannot determine difficulty for {filename}")

def parse_btvn(filepath):
    filename = os.path.basename(filepath)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Title
    lines = content.strip().splitlines()
    first_line = lines[0].strip() if lines else ""
    if first_line.startswith('#'):
        title = first_line.lstrip('#').strip()
    else:
        title = os.path.splitext(filename)[0]
    
    if len(title) > 200:
        title = title[:197] + "..."
    
    diff = get_difficulty(filename)
    
    time_match = re.search(r'Thời gian làm bài dự kiến:\*{0,2}\s*(\d+)\s*phút', content, re.IGNORECASE)
    if time_match:
        expected_time = int(time_match.group(1))
    else:
        defaults = {'EASY': 30, 'MEDIUM': 45, 'FAIR': 45, 'GOOD': 60, 'EXCELLENT': 60}
        expected_time = defaults.get(diff, 45)
    
    desc = ""
    tut = ""
    grading = ""
    
    if '## 7. Tiêu chí đánh giá sản phẩm (Rubric)' in content:
        p_rubric = content.split('## 7. Tiêu chí đánh giá sản phẩm (Rubric)')
        before_rubric = p_rubric[0]
        grading = "## Tiêu chí đánh giá sản phẩm (Rubric)\n" + p_rubric[1].strip()
        
        if '## 6. Yêu cầu sản phẩm đầu ra' in before_rubric:
            p_output = before_rubric.split('## 6. Yêu cầu sản phẩm đầu ra')
            desc = p_output[0].strip()
            tut = "## Yêu cầu sản phẩm đầu ra\n" + p_output[1].strip()
        else:
            desc = before_rubric.strip()
    elif '## 🤖 Hướng dẫn chấm bài bằng AI' in content:
        p_ai = content.split('## 🤖 Hướng dẫn chấm bài bằng AI')
        desc = p_ai[0].strip()
        grading = "## Hướng dẫn chấm bài bằng AI (Rubric)\n" + p_ai[1].strip()
    else:
        desc = content.strip()
        
    return {
        'filename': filename,
        'title': title,
        'difficultyLevel': diff,
        'expectedTime': expected_time,
        'description': desc,
        'tutorial': tut,
        'gradingCriteria': grading
    }

def main():
    print("================================================================")
    print("🚀 BẮT ĐẦU UPLOAD BÀI TẬP VỀ NHÀ (BTVN) LÊN KHUNG MÔN MAN101")
    print("================================================================")
    
    total_uploaded = 0
    total_updated = 0
    test_hw_consumed = False
    
    for sess_num in range(1, 12):
        sess_id = SESSION_MAP[sess_num]
        s_folder = f"Session {sess_num:02d}"
        matches = [d for d in os.listdir(BASE_DIR) if d.startswith(s_folder)]
        if not matches:
            print(f"❌ Không tìm thấy thư mục cho {s_folder}")
            continue
        
        sess_folder_name = matches[0]
        sess_dir = os.path.join(BASE_DIR, sess_folder_name, "BTVN")
        if not os.path.exists(sess_dir):
            print(f"❌ Không tìm thấy thư mục BTVN trong {sess_folder_name}")
            continue
        
        # Sort files in logical order: VDCB -> PT -> VDNC -> ST -> TK
        order = {'VDCB': 1, 'PT': 2, 'VDNC': 3, 'ST': 4, 'TK': 5}
        files = sorted(
            [f for f in os.listdir(sess_dir) if f.endswith('.md')],
            key=lambda fn: (order.get(fn.split('_')[2], 99) if len(fn.split('_')) > 2 else 99, fn)
        )
        
        print(f"\n📂 [{sess_num}/11] {sess_folder_name}")
        print(f"   Session ID: {sess_id} | Tổng số BTVN: {len(files)}")
        
        sess_uploaded = 0
        for f in files:
            fp = os.path.join(sess_dir, f)
            parsed = parse_btvn(fp)
            
            # Prepare arguments
            args = {
                'title': parsed['title'],
                'description': parsed['description'],
                'difficultyLevel': parsed['difficultyLevel'],
                'expectedTime': parsed['expectedTime'],
                'format': 'markdown'
            }
            if parsed['tutorial']:
                args['tutorial'] = parsed['tutorial']
            if parsed['gradingCriteria']:
                args['gradingCriteria'] = parsed['gradingCriteria']
            
            # If Session 1 and test homework not consumed, update it
            if sess_num == 1 and not test_hw_consumed:
                update_args = dict(args)
                update_args['homeworkId'] = TEST_HW_ID
                res = call_mcp('lms_update_homework', update_args)
                test_hw_consumed = True
                total_updated += 1
                sess_uploaded += 1
                print(f"   [1/{len(files)}] 🔄 Ghi đè test HW -> {parsed['filename']} ({parsed['difficultyLevel']})")
            else:
                add_args = dict(args)
                add_args['sessionId'] = sess_id
                res = call_mcp('lms_add_homework', add_args)
                sess_uploaded += 1
                total_uploaded += 1
                print(f"   [{sess_uploaded}/{len(files)}] ➕ Uploaded {parsed['filename']} ({parsed['difficultyLevel']})")
                
            time.sleep(0.25)
            
        print(f"   ✅ Hoàn thành Session {sess_num}: {sess_uploaded} BTVN")

    print("\n================================================================")
    print(f"🎉 HOÀN TẤT TẤT CẢ: {total_uploaded + total_updated} BTVN ĐÃ ĐƯỢC UP LÊN LMS")
    print(f"   - Tạo mới: {total_uploaded}")
    print(f"   - Ghi đè bài test: {total_updated}")
    print("================================================================")

if __name__ == '__main__':
    main()
