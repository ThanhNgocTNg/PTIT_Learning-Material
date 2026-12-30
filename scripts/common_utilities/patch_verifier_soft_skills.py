from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import sys

sys.stdout.reconfigure(encoding='utf-8')

p = str(REPO_ROOT / "scripts/common_utilities/verify_learning_material.py")
with open(p, 'r', encoding='utf-8') as f:
    c = f.read()

target = """                # Trích xuất doanh nghiệp từ Mục 1
                m1 = re.search(r"## 1\.\s*([^ và\\n]+)", content)
                if m1:
                    enterprise_mentions[rf] = m1.group(1).strip()
                    
            # Kiểm tra quy tắc Single Enterprise per Session
            if len(enterprise_mentions) > 1:
                ents = list(enterprise_mentions.values())
                if len(set(ents)) > 1:
                    self.add_error(session_name, "FRAGMENTED_ENTERPRISE", f"Vi phạm quy tắc Doanh nghiệp xuyên suốt Session: {enterprise_mentions}")"""

replacement = """                # Trích xuất doanh nghiệp từ Mục 1 (Môn Kỹ năng mềm SKL/SSK không cần Case Study doanh nghiệp)
                course_folder = os.path.basename(self.course_path)
                is_soft_skills = any(course_folder.startswith(p) for p in ["SKL", "SSK"])
                if not is_soft_skills:
                    m1 = re.search(r"## 1\.\s*([^ và\\n]+)", content)
                    if m1:
                        enterprise_mentions[rf] = m1.group(1).strip()
                    
            # Kiểm tra quy tắc Single Enterprise per Session (Chỉ áp dụng cho môn Kinh doanh/Quản trị)
            if not is_soft_skills and len(enterprise_mentions) > 1:
                ents = list(enterprise_mentions.values())
                if len(set(ents)) > 1:
                    self.add_error(session_name, "FRAGMENTED_ENTERPRISE", f"Vi phạm quy tắc Doanh nghiệp xuyên suốt Session: {enterprise_mentions}")"""

if target in c:
    c = c.replace(target, replacement)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(c)
    print("Updated verify_learning_material.py successfully!")
else:
    print("Target not found, let's inspect...")

