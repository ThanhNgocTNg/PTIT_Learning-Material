with open(r"d:\Tài nguyên học tập\scripts\by_course\ai101\append_s07.py", "r", encoding="utf-8") as f:
    code = f.read()

code = code.replace("ESSAYS_S07_S07 = {}", "# ESSAYS")

with open(r"d:\Tài nguyên học tập\scripts\by_course\ai101\append_s07.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Fixed bare braces in append_s07.py")
