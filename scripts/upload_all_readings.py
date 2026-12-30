from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[1]

import urllib.request
import urllib.error
import json
import time
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://lmsapi.rikkeiedu.com/v1/mcp"
headers = {
    "Authorization": f"Bearer {os.environ.get('LMS_TOKEN', '')}",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

payload_dir = str(REPO_ROOT / "scripts/lms_payloads/readings")
all_files = sorted(os.listdir(payload_dir))

skip_files = {"S01_L01.json", "S01_L02.json"}

results = {
    "success": [],
    "failed": []
}

for fname in all_files:
    if not fname.endswith(".json"):
        continue
    if fname in skip_files:
        print(f"Skipping already uploaded: {fname}")
        results["success"].append({"file": fname, "note": "previously uploaded"})
        continue
        
    fpath = os.path.join(payload_dir, fname)
    with open(fpath, "r", encoding="utf-8") as f:
        args = json.load(f)
        
    lesson_id = args.get("lessonId")
    content_len = len(args.get("content", ""))
    q_len = len(args.get("questions", []))
    print(f"Uploading {fname} (lessonId={lesson_id}, chars={content_len}, questions={q_len})...", end=" ", flush=True)
    
    body = json.dumps({
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {
            "name": "lms_set_lesson_reading",
            "arguments": args
        }
    }).encode("utf-8")
    
    uploaded = False
    for attempt in range(1, 4):
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                resp_text = resp.read().decode("utf-8")
                resp_json = json.loads(resp_text)
                if "result" in resp_json and not resp_json.get("result", {}).get("isError"):
                    print(f"SUCCESS [Attempt {attempt}]")
                    results["success"].append({"file": fname, "lessonId": lesson_id, "response": resp_json["result"]})
                    uploaded = True
                    break
                else:
                    print(f"FAIL [Attempt {attempt}] -> {resp_text[:200]}")
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="ignore")[:200]
            print(f"HTTPError {e.code} [Attempt {attempt}]: {err_body}")
        except Exception as e:
            print(f"Error [Attempt {attempt}]: {e}")
            
        time.sleep(2)
        
    if not uploaded:
        results["failed"].append({"file": fname, "lessonId": lesson_id})
        
    time.sleep(1)

print("\n=== UPLOAD SUMMARY ===")
print(f"Total Success: {len(results['success'])}")
print(f"Total Failed: {len(results['failed'])}")

with open(str(REPO_ROOT / "scripts/upload_readings_result.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("Saved results to scripts/upload_readings_result.json")

