import json
import os
from pathlib import Path
import re

VAULT_DIR = Path(r"d:\Tài nguyên học tập\learning_material\obsidian_vault")
VAULT_DIR.mkdir(parents=True, exist_ok=True)

# Create 00_K26_MASTER_PROGRAM_SSOT.md
directives_content = """# 00_K26_MASTER_PROGRAM_SSOT (Quy chuẩn Đào tạo)

> [!IMPORTANT] HƯỚNG DẪN DÀNH CHO AI AGENT
> Bất kỳ khi nào AI Agent (LLM) đọc được file này, Agent phải tuyệt đối tuân thủ các quy tắc sau khi sinh nội dung bài học, bài tập, hay tài liệu cho các môn học trong chương trình.

## 1. Định hướng Nghề nghiệp (Career Tracks)
Toàn bộ nội dung giảng dạy, ví dụ minh họa và bài tập thực hành phải hướng tới việc xây dựng năng lực cho **5 vị trí công việc cốt lõi** sau:
1. **Chuyên viên kinh doanh (Sales Specialist):** Kỹ năng chốt sale, B2B, B2C, tư vấn.
2. **Business Developer (BD):** Phát triển thị trường, đối tác, chiến lược tăng trưởng.
3. **Chuyên viên chuyển đổi số (Lark Builder/Applier):** Số hóa quy trình, thiết lập không gian làm việc số, ứng dụng Larksuite vào quản trị.
4. **Data Analyst (Thiên hướng AI):** Phân tích dữ liệu kinh doanh, BI, Dashboard, dự báo.
5. **AI Builder:** Xây dựng, tích hợp và triển khai các giải pháp AI/Agent cho doanh nghiệp để tăng hiệu suất.

## 2. Triết lý Đào tạo Doanh nghiệp (Project-Based Learning)
- **THỰC CHIẾN, KHÔNG HÀN LÂM:** Bỏ qua các định nghĩa dài dòng mang tính học thuật. Tập trung vào "Làm thế nào để ứng dụng nó trong công ty?".
- **HỌC QUA DỰ ÁN (PROJECT-BASED):** Mỗi kiến thức phải đi kèm với một case-study thực tế (ví dụ: Tối ưu quy trình chốt đơn cho chuỗi bán lẻ, Xây dựng AI Bot CSKH cho sàn TMĐT).
- **ỨNG DỤNG CÔNG CỤ:** Bắt buộc phải đưa các công cụ (Lark, ChatGPT, PowerBI, Excel, Antigravity) vào từng bước thực hành.

## 3. Tính Kế thừa và Liên kết (Prerequisites & Inheritance)
- Mỗi môn học không đứng độc lập mà nằm trong một chuỗi cung ứng tri thức.
- **KHÔNG DẠY LẠI LÝ THUYẾT (STRICT DEDUPLICATION):** Nếu môn học yêu cầu kiến thức từ các môn tiên quyết (được ghi trong phần Liên kết), Agent phải giả định học viên ĐÃ NẮM VỮNG lý thuyết đó. Tuyệt đối không định nghĩa lại hay dạy lại từ đầu.
- *(Ví dụ: Nếu sinh viên đã học vẽ quy trình BPMN ở môn "Quản trị vận hành", thì khi sang môn "Phân tích nghiệp vụ (BA)", Agent không được dạy lại BPMN là gì, mà phải yêu cầu sinh viên dùng luôn BPMN để phân tích bài toán mới).*
- Hệ thống phải luôn đẩy học viên vào trạng thái **ỨNG DỤNG** và **GIẢI QUYẾT VẤN ĐỀ** thay vì học lại lý thuyết cũ. Tái sử dụng bối cảnh dự án cũ để phát triển lên mức sâu hơn.

---
*Tags: #system #guidelines #prompts*
"""
with open(VAULT_DIR / "00_K26_MASTER_PROGRAM_SSOT.md", "w", encoding="utf-8") as f:
    f.write(directives_content)

# Load Excel data
with open("scratch_excel_data.json", "r", encoding="utf-8") as f:
    courses = json.load(f)

# Track courses by category and semester
courses_by_category = {}
courses_by_semester = {}
course_files = []

# Semester map to create directories
semesters = ["Học kỳ I", "Học kỳ II", "Học kỳ III", "Học kỳ IV", "Học kỳ V"]

for sem in semesters:
    (VAULT_DIR / sem).mkdir(exist_ok=True)
    courses_by_semester[sem] = []

# Generate individual course notes
for course in courses:
    ma_mon = str(course.get("Mã môn", "")).strip()
    ten_mon = str(course.get("Học phần", "")).strip()
    hoc_ky = str(course.get("Học kỳ", "")).strip()
    phan_loai = str(course.get("Phân loại", "")).strip()
    thoi_gian = course.get("Thời gian đào tạo", 0)
    buoi_hoc = course.get("Buổi học", 0)
    cong_cu = str(course.get("Công cụ đào tạo", ""))
    pic = str(course.get("PIC", ""))
    note = str(course.get("Note", ""))
    
    if cong_cu == "nan": cong_cu = "Không đặc thù"
    if pic == "nan": pic = "Chưa phân công"
    if note == "nan": note = ""

    # Sanitize filename
    safe_title = re.sub(r'[\\/*?:"<>|]', "", f"{ma_mon} - {ten_mon}")
    file_name = f"{safe_title}.md"
    file_path = VAULT_DIR / hoc_ky / file_name

    # Determine prerequisites
    prereqs = []
    # Nếu là môn Dự án cuối kỳ, kế thừa TẤT CẢ các môn học trong cùng học kỳ đó
    if "Dự án" in phan_loai or "PRJ" in ma_mon or "OJT" in ma_mon:
        prereqs = courses_by_semester.get(hoc_ky, [])
        directive_note = "> **LƯU Ý DỰ ÁN CUỐI KỲ:** Đây là dự án Capstone/Tổng hợp của học kỳ. Agent PHẢI thiết kế đồ án sao cho sinh viên buộc phải ứng dụng TỔNG HỢP toàn bộ kiến thức của tất cả các môn học trước đó trong cùng học kỳ để giải quyết bài toán."
    else:
        prereqs = courses_by_category.get(phan_loai, [])
        directive_note = f"> **Yêu cầu riêng cho môn này:** Môn này thuộc nhánh **{phan_loai}**. Agent cần khai thác tối đa công cụ **{cong_cu}** vào bài giảng và bài tập thực hành."
    
    prereqs_links = [f"[[{p}]]" for p in prereqs]
    prereqs_str = ", ".join(prereqs_links) if prereqs_links else "Không có (Môn cơ sở)"

    # Add this course to trackers
    if phan_loai not in courses_by_category:
        courses_by_category[phan_loai] = []
    courses_by_category[phan_loai].append(safe_title)
    
    courses_by_semester[hoc_ky].append(safe_title)
    
    course_files.append((hoc_ky, safe_title))

    md_content = f"""# {ma_mon} - {ten_mon}

## 📊 Thông tin chung
- **Học kỳ:** {hoc_ky}
- **Phân loại nhánh:** [[{phan_loai}]]
- **Thời lượng:** {thoi_gian} giờ ({buoi_hoc} buổi)
- **Công cụ đào tạo:** {cong_cu}
- **Giảng viên phụ trách (PIC):** {pic}
- **Ghi chú chương trình:** {note}

---
## 🎯 Định hướng Đào tạo & AI Directives
![[00_K26_MASTER_PROGRAM_SSOT]]

{directive_note}

---
## 🔗 Liên kết & Kế thừa (Knowledge Graph)
- **Kiến thức kế thừa từ (Prerequisites):** {prereqs_str}

*(Các môn học kỳ sau trong cùng nhánh {phan_loai} sẽ tự động coi môn này là môn tiên quyết)*

---
*Tags: #course #{hoc_ky.replace(" ", "")} #K26*
"""
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(md_content)

# Create 00_Master_Curriculum_K26.md
master_content = """# 00_Master_Curriculum_K26
**Chương trình Cử nhân Quản trị Kinh doanh Số K26**

Chương trình đào tạo này được thiết kế dựa trên triết lý Project-based, tập trung giải quyết các bài toán thực tiễn của doanh nghiệp. Mọi Agent tham gia biên soạn học liệu phải đọc và tuân thủ các quy tắc trong [[00_K26_MASTER_PROGRAM_SSOT]].

## Lộ trình học tập (Roadmap)

"""
current_sem = ""
for sem, title in course_files:
    if sem != current_sem:
        master_content += f"\n### {sem}\n"
        current_sem = sem
    master_content += f"- [[{title}]]\n"

master_content += "\n---\n*Được tạo tự động bởi Antigravity Elearning Factory.*"

with open(VAULT_DIR / "00_Master_Curriculum_K26.md", "w", encoding="utf-8") as f:
    f.write(master_content)

print("Obsidian Vault successfully generated!")
