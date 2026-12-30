from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

with open(str(REPO_ROOT / "scripts/by_course/ai101/append_s07.py"), "r", encoding="utf-8") as f:
    code = f.read()

code = code.replace("ESSAYS_S07_S07 = {}", "# ESSAYS")

with open(str(REPO_ROOT / "scripts/by_course/ai101/append_s07.py"), "w", encoding="utf-8") as f:
    f.write(code)

print("Fixed bare braces in append_s07.py")
