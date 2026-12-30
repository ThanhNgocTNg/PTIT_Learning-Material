# -*- coding: utf-8 -*-
"""
generate_worksheets.py
Tạo 14 file Phiếu trình bày bài làm thực hành (DA101_SXX_Phieu_Trinh_Bay_Bai_Lam.md)
cho toàn bộ 14 Session của học phần DA101 - Data Analyst Foundation.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

COURSE_ROOT = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

SESSIONS = [
    ("Session 01 - Tổng quan về phân tích dữ liệu", "Highlands Coffee", "Phân biệt Data - Information - Insight và quy trình 4 bước"),
    ("Session 02 - Tổ chức và làm sạch dữ liệu", "Coolmate", "Tổ chức bảng dữ liệu chuẩn & Xử lý lỗi cơ bản trên Google Sheets"),
    ("Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản", "Coolmate", "Thực hành phát hiện và làm sạch bảng dữ liệu đa kênh"),
    ("Session 04 - Làm sạch dữ liệu nâng cao", "Biti's Hunter", "Xử lý lỗi ngày tháng, tách ghép chuỗi và chuẩn hóa văn bản/số"),
    ("Session 05 - Thực hành thu thập và làm sạch dữ liệu", "Biti's Hunter", "Pipeline làm sạch dữ liệu thô toàn diện"),
    ("Session 06 - Các chỉ số phân tích trong kinh doanh", "Thế Giới Di Động (MWG)", "Tính toán các chỉ số kinh doanh cốt lõi (Sales, Finance, Marketing)"),
    ("Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh", "Thế Giới Di Động (MWG)", "Xây dựng bảng tổng hợp chỉ số bằng hàm điều kiện SUMIFS/COUNTIFS"),
    ("Session 08 - Kiểm tra giữa môn", "FPT Long Châu", "Bài kiểm tra thực hành giữa môn: Làm sạch & Phân tích chỉ số"),
    ("Session 09 - Bảng tổng hợp (Pivot table)", "Vinamilk", "Phân tích dữ liệu đa chiều bằng Pivot Table trên Google Sheets"),
    ("Session 10 - Trực quan hoá dữ liệu", "Sunhouse Mall (Shopee)", "Thiết kế biểu đồ chuẩn mực bằng Chart Editor"),
    ("Session 11 - Thực hành trực quan hoá dữ liệu", "Sunhouse Mall (Shopee)", "Xây dựng Dashboard trực quan hóa hiệu quả kinh doanh"),
    ("Session 12 - Kỹ năng kể chuyện với dữ liệu", "The Coffee House", "Chuyển hóa kết quả phân tích thành Data Storytelling 4 phần"),
    ("Session 13 - Thực hành giải quyết bài toán kinh doanh", "CellphoneS", "Giải quyết trọn vẹn bài toán kinh doanh từ dữ liệu thô đến giải pháp"),
    ("Session 14 - Thuyết trình", "PNJ", "Báo cáo thực hành cuối môn & Thuyết trình đề xuất kinh doanh"),
]

TEMPLATE = """# PHIẾU BÀI LÀM THỰC HÀNH TẠI LỚP (PRACTICAL LAB REPORT)
## Học phần: DA101 - Data Analyst Foundation

---

### THÔNG TIN SINH VIÊN / NHÓM THỰC HIỆN
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 - PTIT x Rikkei Education
- **Session:** {session_num} - {session_title}
- **Doanh nghiệp tình huống:** {enterprise}
- **Đường dẫn tệp Google Sheets thực hành (Chế độ Viewer / Commenter):**  
  `https://docs.google.com/spreadsheets/d/...`

---

### PHẦN 1: BÁO CÁO THỰC THI CHUỖI NHIỆM VỤ (TASKS EXECUTION)

#### 🎯 Task 1: Tiếp nhận và Đánh giá Hiện trạng Dữ liệu (2.0 Điểm)
- **Cấu trúc bảng dữ liệu gốc:**
  - Tổng số dòng: .......... bản ghi (Record)
  - Tổng số cột: .......... trường dữ liệu (Field)
- **Hiện trạng các lỗi dữ liệu / Điểm nghẽn nhận diện được:**
  1. .........................................................................................................................
  2. .........................................................................................................................
  3. .........................................................................................................................
- **Tên sheet lưu trữ trên Google Sheets:** `01_Raw_Data`

#### 🎯 Task 2: Thao tác Kỹ thuật trên Google Sheets (3.0 Điểm)
- **Các tính năng / Hàm công thức đã áp dụng:**
  - Tính năng thao tác: .................................................................................................
  - Công thức xử lý chính:  
    `=................................................................................................................`  
    `=................................................................................................................`
- **Tên sheet dữ liệu sạch sau xử lý:** `02_Clean_Data`
- **Tóm tắt kết quả xử lý:** ....................................................................................................

#### 🎯 Task 3: Tổng hợp, Phân tích & Trực quan hóa (3.0 Điểm)
- **Tên sheet tổng hợp / Pivot Table:** `03_Analysis_Pivot` (hoặc `03_Metrics_Calculation`)
- **Bảng tóm tắt các chỉ số / Kết quả chính:**

| Chiều phân tích / Chỉ số | Giá trị đạt được | Tỷ trọng / Tăng trưởng | Nhận xét nhanh |
| :--- | :---: | :---: | :--- |
| Nhóm 1: ....................................... | .................... | ..........% | ......................................................... |
| Nhóm 2: ....................................... | .................... | ..........% | ......................................................... |
| Nhóm 3: ....................................... | .................... | ..........% | ......................................................... |

- **Dạng biểu đồ đã xây dựng:** .............................................................................................
- **Tiêu đề hành động của biểu đồ (Action Title):**  
  `".................................................................................................................................."`

#### 🎯 Task 4: Phát hiện Insight & Đề xuất Hành động Kinh doanh (2.0 Điểm)
- **Observation (Quan sát bề mặt):**  
  .......................................................................................................................................
- **Insight (Nguyên nhân cốt lõi đằng sau số liệu):**  
  .......................................................................................................................................
- **Recommendation (Đề xuất giải pháp cụ thể):**
  - *Hành động cụ thể:* ....................................................................................................
  - *Bộ phận thực thi & Thời hạn:* ...................................................................................
  - *Tác động kinh doanh dự kiến:* ...................................................................................

---

### PHẦN 2: TỰ ĐÁNH GIÁ THEO TIÊU CHÍ RUBRIC (SELF-ASSESSMENT)

- **Mức độ hoàn thành bài thực hành:** [ ] Dưới 50% | [ ] 50% - 79% | [ ] 80% - 100%
- **Khó khăn kỹ thuật lớn nhất gặp phải trong buổi học:**  
  .......................................................................................................................................
- **Điểm tự chấm dự kiến:** .......... / 10.0 Điểm.

*Ghi chú: Sinh viên hoàn thiện phiếu này và nộp kèm liên kết Google Sheets theo đúng thời hạn quy định trên hệ thống LMS.*
"""

def main():
    created = 0
    for idx, (folder_name, ent, topic) in enumerate(SESSIONS, 1):
        s_num = f"{idx:02d}"
        session_title = folder_name.split(" - ")[1]
        out_dir = os.path.join(COURSE_ROOT, folder_name, "BTTH")
        os.makedirs(out_dir, exist_ok=True)
        file_path = os.path.join(out_dir, f"DA101_S{s_num}_Phieu_Trinh_Bay_Bai_Lam.md")
        
        content = TEMPLATE.format(
            session_num=s_num,
            session_title=session_title,
            enterprise=ent,
            topic=topic
        )
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        created += 1
        print(f"Created: {os.path.basename(file_path)}")
    print(f"Total worksheets created: {created}")

if __name__ == "__main__":
    main()
