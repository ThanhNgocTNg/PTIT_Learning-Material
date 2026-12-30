from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import sys
sys.stdout.reconfigure(encoding='utf-8')

target_file = str(REPO_ROOT / "scripts/common_utilities/verify_learning_material.py")
with open(target_file, 'r', encoding='utf-8') as f:
    c = f.read()

# Replace method start
c = c.replace(
    '    def verify_reading_files(self):\n        print("\\n--- 2. KIỂM TRA BÀI ĐỌC (READING MATERIAL) ---")\n        for root, dirs, files in self.walk_course():',
    '    def verify_reading_files(self):\n        print("\\n--- 2. KIỂM TRA BÀI ĐỌC (READING MATERIAL) ---")\n        course_folder = os.path.basename(self.course_path)\n        is_soft_skills = any(course_folder.startswith(p) for p in ["SKL", "SSK"])\n        for root, dirs, files in self.walk_course():'
)

# Remove inner repeated definitions
inner_part = '                # Trích xuất doanh nghiệp từ Mục 1 (Môn Kỹ năng mềm SKL/SSK không cần Case Study doanh nghiệp)\n                course_folder = os.path.basename(self.course_path)\n                is_soft_skills = any(course_folder.startswith(p) for p in ["SKL", "SSK"])\n                if not is_soft_skills:'
inner_replace = '                # Trích xuất doanh nghiệp từ Mục 1 (Môn Kỹ năng mềm SKL/SSK không cần Case Study doanh nghiệp)\n                if not is_soft_skills:'
c = c.replace(inner_part, inner_replace)

with open(target_file, 'w', encoding='utf-8') as f:
    f.write(c)

print("Patch applied successfully.")

