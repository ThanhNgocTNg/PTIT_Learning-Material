import json
import ssl
import sys
import time
import urllib.error
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6aad0965f00919310d3f11b7"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = (
    "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
    "eyJ1c2VySWQiOiI2YTU4NDBkZmNiODZhMGVkY2I5NTIyNzciLCJjbGllbnRJZCI6ImxtcyIsImtpbmQiOiJwYXQiLCJ0dGwiOjc3NzYwMDAsImp0aSI6ImE4YmNmMGI2LTg3MGQtNGM2MC05NjViLTFjMDRhYzEyYjEyNiIsImlhdCI6MTc5MDE1NjI1OCwiZXhwIjoxNzk3OTMyMjU4fQ."
    "LwMqTwV-mccyMechl9xzyjg-oBaB9zUYYzHNE0hPDbs"
)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE


def call_mcp(tool_name, arguments, retries=3):
  payload = {
      "jsonrpc": "2.0",
      "id": int(time.time() * 1000) % 1000000,
      "method": "tools/call",
      "params": {"name": tool_name, "arguments": arguments},
  }
  data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
  headers = {
      "Content-Type": "application/json",
      "Accept": "application/json, text/event-stream",
      "Authorization": f"Bearer {TOKEN}",
      "User-Agent": (
          "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML,"
          " like Gecko) Chrome/120.0.0.0 Safari/537.36"
      ),
  }

  for attempt in range(1, retries + 1):
    try:
      req = urllib.request.Request(
          MCP_URL, data=data_bytes, headers=headers, method="POST"
      )
      with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
        body = resp.read().decode("utf-8")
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
      print(
          f"  [Attempt {attempt}/{retries}] Error calling {tool_name}: {e}",
          file=sys.stderr,
      )
      if attempt < retries:
        time.sleep(2 * attempt)
      else:
        raise


def main():
  print("=== BẮT ĐẦU QUY TRÌNH TẢI KHUNG MÔN VÀ GẮN QUIZ SEL101 LÊN LMS ===")

  # 1. Load plan & payloads
  with open("sel101_lms_plan.json", "r", encoding="utf-8") as f:
    plan = json.load(f)
  with open("sel101_lesson_payloads.json", "r", encoding="utf-8") as f:
    payloads = json.load(f)

  print(
      f"Loaded plan: {len(plan)} sessions, payloads: {len(payloads)} lessons."
  )

  # 2. Check current outline
  print("Đang lấy course outline hiện tại trên LMS...")
  outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
  existing_sessions = {s["position"]: s for s in outline.get("sessions", [])}
  print(f"Số session hiện có trên LMS: {len(existing_sessions)}")

  session_id_map = {}
  lesson_id_map = {}

  for s in outline.get("sessions", []):
    session_id_map[s["position"]] = s["id"]
    for l in s.get("lessons", []):
      lesson_id_map[(s["position"], l["name"])] = l

  # 3. Create missing sessions and lessons
  for s_info in plan:
    pos = s_info["position"]
    s_name = s_info["name"]
    s_desc = s_info["description"]
    s_type_id = s_info["typeId"]

    if pos in session_id_map:
      s_id = session_id_map[pos]
      print(f"\n[Session {pos:02d}] Đã tồn tại (ID: {s_id}): {s_name}")
    else:
      print(f"\n[Session {pos:02d}] Đang tạo mới: {s_name}...")
      res = call_mcp(
          "lms_create_session",
          {
              "courseId": COURSE_ID,
              "name": s_name,
              "description": s_desc,
              "position": pos,
              "typeId": s_type_id,
          },
      )
      s_id = res["id"]
      session_id_map[pos] = s_id
      print(f"  -> Tạo thành công Session {pos:02d} ID: {s_id}")
      time.sleep(0.5)

    # Now lessons for this session
    for l_info in s_info["lessons"]:
      l_num = l_info["num"]
      l_name = l_info["name"]
      l_desc = l_info["desc"]
      key = f"S{pos:02d}_L{l_num:02d}"
      payload = payloads.get(key)

      if (pos, l_name) in lesson_id_map:
        l_obj = lesson_id_map[(pos, l_name)]
        l_id = l_obj["id"]
        has_reading = l_obj.get("hasReading", False)
        print(
            f"  - Lesson {l_num}: Đã tồn tại (ID: {l_id}), hasReading:"
            f" {has_reading}"
        )
      else:
        print(f"  - Lesson {l_num}: Đang tạo mới '{l_name}'...")
        res = call_mcp(
            "lms_create_lesson",
            {"sessionId": s_id, "name": l_name, "description": l_desc},
        )
        l_id = res["id"]
        has_reading = False
        lesson_id_map[(pos, l_name)] = {
            "id": l_id,
            "name": l_name,
            "hasReading": False,
        }
        print(f"    -> Tạo thành công Lesson {l_num} ID: {l_id}")
        time.sleep(0.5)

      # Now set reading & quiz questions
      if payload:
        print(
            f"    -> Đang upload Reading ({payload['reading_len']} chars) &"
            f" gán Quiz ({len(payload['questions'])} câu)..."
        )
        reading_args = {
            "lessonId": l_id,
            "content": payload["reading_content"],
            "format": "markdown",
            "questions": payload["questions"],
        }
        res_r = call_mcp("lms_set_lesson_reading", reading_args)
        q_count = (
            res_r.get("questionCount") if isinstance(res_r, dict) else "unknown"
        )
        c_len = (
            res_r.get("contentLength") if isinstance(res_r, dict) else "unknown"
        )
        print(
            f"    -> OK! Lesson ID: {l_id}, ContentLength: {c_len},"
            f" QuestionCount: {q_count}"
        )
        time.sleep(0.5)

  # 4. Final verification
  print("\n=== KIỂM TOÁN VÀ ĐỐI CHIẾU TOÀN DIỆN SAU KHI HOÀN TẤT ===")
  final_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
  total_s = len(final_outline.get("sessions", []))
  total_l = sum(len(s.get("lessons", [])) for s in final_outline.get("sessions", []))
  print(f"Tổng số buổi trên LMS: {total_s}/17")
  print(f"Tổng số bài học trên LMS: {total_l}/23")

  # Save outline to file
  with open("sel101_final_lms_outline.json", "w", encoding="utf-8") as f:
    json.dump(final_outline, f, ensure_ascii=False, indent=2)

  # Run course check
  check_res = call_mcp("lms_check_course", {"courseId": COURSE_ID})
  print("Kết quả lms_check_course:", json.dumps(check_res, ensure_ascii=False))


if __name__ == "__main__":
  main()
