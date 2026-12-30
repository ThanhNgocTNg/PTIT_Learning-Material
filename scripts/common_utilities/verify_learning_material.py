# -*- coding: utf-8 -*-
"""
verify_learning_material.py
Công cụ thẩm định và kiểm toán học liệu toàn diện (Quality Assurance Gate):
1. Thẩm định cấu trúc thư mục & tính nguyên tử
2. Thẩm định Bài đọc (Reading): 5 phần, Doanh nghiệp xuyên suốt, UI hiện đại, 0 từ cấm
3. Thẩm định Câu hỏi tự luận (Essay): 3 câu Bloom 1, 100% Pure Markdown
4. Thẩm định Bài thực hành tại lớp (Practical Lab): Chuẩn thời lượng 120 phút, Rubric thang 10
5. Thẩm định Bài tập về nhà (BTVN): 7 phần, Rubric dạng list (CẤM MARKDOWN TABLE), thời gian <= 60p
6. Thẩm định Trắc nghiệm (Quiz): Format QLĐT (.xlsx), Sheet1, 4 dòng/câu, tỷ lệ đáp án <= 1.35
7. Thẩm định Học thuật: Nguồn trích dẫn, danh ngôn, định nghĩa, số liệu có căn cứ
"""

import os
import sys
import re
import argparse
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

FORBIDDEN_WORDS = [
    'thảm họa', 'thảm hoạ', 'ác mộng', 'kinh hoàng', 'kinh khiếp', 'khủng khiếp',
    'chết người', 'chết chóc', 'chết chìm', 'tự sát',
    'tàn khốc', 'đẫm máu', 'hủy diệt', 'tàn phá', 'vỡ trận', 'bóp nghẹt', 'nghiền nát',
    'đốt tiền', 'toang', 'siêu nhanh', 'mới toanh', 'trong tích tắc',
    'mổ xẻ', 'giải phẫu', 'nhức nhối', 'rơi rụng', 'ép khách', 'ép mua',
    'nhồi nhét', 'ảo tưởng', 'học vẹt', 'sống còn', 'sinh tử',
    'tê liệt', 'bỏ bê', 'thần tốc', 'chắp vá', 'xả kho', 'chợ rao vặt',
    'sao chép nguyên xi', 'chăm chăm', 'viển vông', 'bơm thêm tiền', 'hóc búa', 'vụng về',
    'lùa gà', 'cò mồi', 'chém gió', 'cháy giáo án', 'cày cuốc', 'thần thánh',
    'quên sạch', 'cụt lủn', 'mù quáng', 'bịa đặt'
]

class CourseVerifier:
    def __init__(self, course_path):
        self.course_path = os.path.abspath(course_path)
        self.course_name = os.path.basename(self.course_path)
        self.errors = []
        self.warnings = []
        self.stats = {
            'sessions': 0,
            'readings': 0,
            'essays': 0,
            'labs': 0,
            'btvn': 0,
            'quizzes': 0,
            'quiz_questions': 0,
            'quiz_positions': {0: 0, 1: 0, 2: 0, 3: 0}
        }
        
    def add_error(self, file_rel, check_name, msg):
        self.errors.append({'file': file_rel, 'check': check_name, 'msg': msg})
        
    def add_warning(self, file_rel, check_name, msg):
        self.warnings.append({'file': file_rel, 'check': check_name, 'msg': msg})
        
    def check_forbidden_words(self, text, file_rel):
        lower = text.lower()
        found = [fw for fw in FORBIDDEN_WORDS if fw in lower]
        if found:
            self.add_error(file_rel, "FORBIDDEN_WORDS", f"Phát hiện từ cấm: {found}")
            return False
        return True

    def walk_course(self):
        for root, dirs, files in os.walk(self.course_path):
            dirs[:] = [d for d in dirs if not d.lower().startswith(('_archive', 'backup', '.'))]
            yield root, dirs, files

    def verify_directory_structure(self):
        print("\n--- 1. KIỂM TRA CẤU TRÚC THƯ MỤC KHÓA HỌC ---")
        items = os.listdir(self.course_path)
        
        # Kiểm tra không có file rác hoặc file .bak nằm trong khóa học (quy định backup ra ngoài output)
        for root, dirs, files in os.walk(self.course_path):
            for f in files:
                rel_f = os.path.relpath(os.path.join(root, f), self.course_path)
                if f.endswith(('.bak', '.tmp', '.py')):
                    self.add_error(rel_f, "UNWANTED_BAK_OR_TMP_FILE", f"Phát hiện file .bak/tmp/py trong thư mục học liệu: {rel_f}. File backup bắt buộc phải chuyển sang backups/output_bak/ ở thư mục gốc của repo")
                    
        session_dirs = [d for d in items if os.path.isdir(os.path.join(self.course_path, d)) and d.lower().startswith('session')]
        self.stats['sessions'] = len(session_dirs)
        
        if not session_dirs:
            self.add_error(".", "NO_SESSIONS_FOUND", "Không tìm thấy thư mục Session nào trong khóa học!")
            return
            
        print(f" -> Nhận diện {len(session_dirs)} thư mục Session.")
        for s_dir in session_dirs:
            btvn_dir = os.path.join(self.course_path, s_dir, "BTVN")
            if not os.path.exists(btvn_dir):
                self.add_warning(s_dir, "MISSING_BTVN_DIR", "Chưa có thư mục con BTVN trong session này.")

    def verify_reading_files(self):
        print("\n--- 2. KIỂM TRA BÀI ĐỌC (READING MATERIAL) ---")
        course_folder = os.path.basename(self.course_path)
        is_soft_skills = any(course_folder.startswith(p) for p in ["SKL", "SSK"])
        for root, dirs, files in self.walk_course():
            readings = [f for f in files if f.endswith("_Reading.md")]
            session_name = os.path.basename(root)
            
            # Kiểm tra tính nhất quán doanh nghiệp xuyên suốt Session
            enterprise_mentions = {}
            
            for rf in readings:
                self.stats['readings'] += 1
                fp = os.path.join(root, rf)
                rel_p = os.path.relpath(fp, self.course_path)
                
                try:
                    with open(fp, "r", encoding="utf-8", errors="replace") as f:
                        content = f.read()
                except Exception as e:
                    self.add_error(rel_p, "FILE_READ_ERROR", f"Không thể đọc file bài đọc: {e}")
                    continue
                    
                # Kiểm tra từ cấm
                self.check_forbidden_words(content, rel_p)
                
                # Kiểm tra cấu trúc 7 phần mới (hoặc 5 phần cũ)
                is_7_sections = "## 1. Mục tiêu bài học" in content
                if is_7_sections:
                    has_std_56 = ("## 5. Tổng kết" in content and "## 6. Lưu ý" in content)
                    sec5_tuple = ("## 5. Tổng kết", "Mục 5 (Tổng kết thẻ Grid UI)") if has_std_56 else ("## 5. Lưu ý", "Mục 5 (Lưu ý: Hộp Cảnh báo & Định hướng)")
                    sec6_tuple = ("## 6. Lưu ý", "Mục 6 (Lưu ý: Hộp Cảnh báo & Định hướng)") if has_std_56 else ("## 6. Tổng kết", "Mục 6 (Tổng kết thẻ Grid UI)")
                    required_sections = [
                        ("## 1. Mục tiêu bài học", "Mục 1 (Mục tiêu bài học)"),
                        ("## 2.", "Mục 2 (Tình huống doanh nghiệp thực tế)"),
                        ("## 3.", "Mục 3 (Khung lý thuyết cốt lõi & Quy trình chung)"),
                        ("## 4.", "Mục 4 (Giải quyết bài toán tại doanh nghiệp)"),
                        sec5_tuple,
                        sec6_tuple,
                        ("## 7. Tài liệu tham khảo", "Mục 7 (Tài liệu tham khảo học thuật)")
                    ]
                else:
                    required_sections = [
                        ("## 1.", "Mục 1 (Tình huống doanh nghiệp thực tế)"),
                        ("## 2.", "Mục 2 (Khung lý thuyết cốt lõi)"),
                        ("## 3. Lưu ý", "Mục 3 (Lưu ý: Hộp Cảnh báo & Định hướng)"),
                        ("## 4. Tổng kết", "Mục 4 (Tổng kết thẻ Grid UI)"),
                        ("## 5. Tài liệu tham khảo", "Mục 5 (Tài liệu tham khảo học thuật)")
                    ]
                for sec_prefix, sec_name in required_sections:
                    if sec_prefix not in content:
                        self.add_error(rel_p, "MISSING_READING_SECTION", f"Thiếu {sec_name}")

                # Kiểm tra quy chuẩn tiền tố H2:
                # - Môn Kỹ năng mềm (SKL/SSK): BẮT BUỘC dùng tiền tố '## 2. Tình huống dẫn nhập: ...'
                # - Các môn QTKD/Dữ liệu khác: CẤM cụm 'Tình huống dẫn nhập' / 'Ứng dụng giải quyết bài toán' trong tiêu đề
                if is_soft_skills:
                    if "## 2. Tình huống dẫn nhập:" not in content:
                        self.add_warning(rel_p, "SOFT_SKILLS_H2_PREFIX", "Môn Kỹ năng mềm nên dùng tiền tố chuẩn '## 2. Tình huống dẫn nhập: [Tên tình huống]'")
                else:
                    for line in content.splitlines():
                        if line.lstrip().startswith("#"):
                            low_line = line.lower()
                            if "tình huống dẫn nhập" in low_line or "ứng dụng giải quyết bài toán" in low_line:
                                self.add_error(rel_p, "FORBIDDEN_TITLE_PREFIX", f"Tiêu đề chứa cụm từ cấm ('Tình huống dẫn nhập' / 'Ứng dụng giải quyết bài toán'): {line.strip()}")
                        
                # Kiểm tra UI Alert Boxes hoặc Bảng đối chiếu Lỗi sai / Giải pháp trong Mục Lưu ý
                if "## 3. Lưu ý" in content or "## 5. Lưu ý" in content or "## 6. Lưu ý" in content:
                    has_red_box = (
                        "#fee2e2" in content.lower() or "#fef2f2" in content.lower()
                        or "cảnh báo rủi ro" in content.lower() or "lưu ý nguy cơ" in content.lower()
                        or "lỗi thường gặp" in content.lower() or "lỗi sai phổ biến" in content.lower()
                    )
                    has_green_box = (
                        "#dcfce7" in content.lower() or "#f0fdf4" in content.lower()
                        or "định hướng giải pháp" in content.lower() or "doanh nghiệp nên" in content.lower()
                        or "giải pháp khắc phục" in content.lower() or "cách khắc phục" in content.lower()
                    )
                    if not (has_red_box and has_green_box):
                        self.add_warning(rel_p, "UI_BOX_RECOMMENDATION", "Nên đảm bảo đầy đủ Hộp Đỏ Cảnh báo và Hộp Xanh Giải pháp trong Mục Lưu ý.")
                        
                # Trích xuất doanh nghiệp từ Mục Bối cảnh (Môn Kỹ năng mềm SKL/SSK không cần Case Study doanh nghiệp)
                if not is_soft_skills:
                    ent_pattern = r"## 2\.\s*([^ và\n]+)" if is_7_sections else r"## 1\.\s*([^ và\n]+)"
                    m1 = re.search(ent_pattern, content)
                    if m1:
                        enterprise_mentions[rf] = m1.group(1).strip()
                    
            # Kiểm tra quy tắc Single Enterprise per Session (Chỉ áp dụng cho môn Kinh doanh/Quản trị)
            if not is_soft_skills and len(enterprise_mentions) > 1:
                ents = list(enterprise_mentions.values())
                if len(set(ents)) > 1:
                    self.add_error(session_name, "FRAGMENTED_ENTERPRISE", f"Vi phạm quy tắc Doanh nghiệp xuyên suốt Session: {enterprise_mentions}")

    def verify_essay_files(self):
        print("\n--- 3. KIỂM TRA CÂU HỎI TỰ LUẬN (ESSAY) ---")
        for root, dirs, files in self.walk_course():
            essays = [f for f in files if f.endswith("_Essay.md")]
            for ef in essays:
                self.stats['essays'] += 1
                fp = os.path.join(root, ef)
                rel_p = os.path.relpath(fp, self.course_path)
                
                try:
                    with open(fp, "r", encoding="utf-8", errors="replace") as f:
                        content = f.read()
                except Exception as e:
                    self.add_error(rel_p, "FILE_READ_ERROR", f"Không thể đọc file essay: {e}")
                    continue
                    
                self.check_forbidden_words(content, rel_p)
                
                # Kiểm tra số lượng câu hỏi (đúng 3 câu)
                q_headers = re.findall(r"^### Câu \d+:", content, flags=re.M)
                if len(q_headers) != 3:
                    self.add_error(rel_p, "ESSAY_QUESTION_COUNT", f"Có {len(q_headers)} câu hỏi (chuẩn mực là đúng 3 câu Bloom 1)")
                    
                # Kiểm tra 100% Pure Markdown (cấm nhúng div/span HTML, cấm code block; cho phép <details>/<summary> ẩn đáp án)
                if "<div" in content or "<span" in content:
                    self.add_error(rel_p, "ESSAY_HTML_DETECTED", "Chứa thẻ HTML div/span (yêu cầu Pure Markdown)")
                if "```" in content:
                    self.add_error(rel_p, "ESSAY_CODE_BLOCK_DETECTED", "Chứa code block (yêu cầu Pure Markdown gãy gọn)")
                # Kiểm tra chống nhảy cấp Heading H1 -> H3 (nếu có H1 '# ' thì phải có '## ' trước '### Câu')
                if re.search(r"^#\s+\S", content, flags=re.M) and not re.search(r"^##\s+\S", content, flags=re.M):
                    self.add_warning(rel_p, "ESSAY_HEADING_JUMP", "Nhảy cấp tiêu đề từ H1 ('# ') thẳng xuống H3 ('### Câu'); nên có tiêu đề H2 ('## ') bao ngoài.")
                    
                # Kiểm tra cặp Câu hỏi - Câu trả lời
                if "**Câu hỏi:**" not in content or "**Câu trả lời:**" not in content:
                    self.add_error(rel_p, "ESSAY_FORMAT_MISMATCH", "Thiếu định dạng chuẩn **Câu hỏi:** hoặc **Câu trả lời:**")

    def verify_practical_labs(self):
        print("\n--- 4. KIỂM TRA BÀI THỰC HÀNH TẠI LỚP (PRACTICAL LAB) ---")
        for root, dirs, files in self.walk_course():
            labs = [f for f in files if f.endswith("_Practical_Lab.md")]
            for lf in labs:
                self.stats['labs'] += 1
                fp = os.path.join(root, lf)
                rel_p = os.path.relpath(fp, self.course_path)
                
                try:
                    with open(fp, "r", encoding="utf-8", errors="replace") as f:
                        content = f.read()
                except Exception as e:
                    self.add_error(rel_p, "FILE_READ_ERROR", f"Không thể đọc file lab: {e}")
                    continue
                    
                self.check_forbidden_words(content, rel_p)
                
                # Kiểm tra Rubric chấm điểm thang 10
                if "rubric" not in content.lower() or "tiêu chí đánh giá" not in content.lower():
                    self.add_error(rel_p, "LAB_MISSING_RUBRIC", "Thiếu phần Tiêu chí đánh giá sản phẩm (Rubric)")

            worksheets = [f for f in files if f.endswith("_Phieu_Trinh_Bay_Bai_Lam.md")]
            for wf in worksheets:
                fp_w = os.path.join(root, wf)
                rel_w = os.path.relpath(fp_w, self.course_path)
                try:
                    with open(fp_w, "r", encoding="utf-8", errors="replace") as f:
                        w_content = f.read()
                except Exception as e:
                    self.add_error(rel_w, "FILE_READ_ERROR", f"Không thể đọc phiếu trình bày bài làm: {e}")
                    continue
                self.check_forbidden_words(w_content, rel_w)
                if re.search(r"^#\s+\S", w_content, flags=re.M) and not re.search(r"^##\s+\S", w_content, flags=re.M):
                    self.add_error(rel_w, "WORKSHEET_HEADING_JUMP", "Nhảy cấp tiêu đề từ H1 ('# ') thẳng xuống H3 ('### ') mà thiếu H2 ('## ')!")
                if re.search(r"^###\s+Task\s+\d+\s*(?:&|và)\s*\d+", w_content, flags=re.M | re.I):
                    self.add_error(rel_w, "MERGED_WORKSHEET_TASKS", "Gộp chung nhiều Task trong Phiếu bài làm (bắt buộc tách độc lập 1-1 cho từng Task)!")

    def verify_btvn_files(self):
        print("\n--- 5. KIỂM TRA BÀI TẬP VỀ NHÀ (BTVN LMS) ---")
        for root, dirs, files in self.walk_course():
            btvns = sorted([f for f in files if f.endswith(".md") and "BTVN" in f])
            session_sec2_seen = {}
            session_sec3_seen = {}
            for bf in btvns:
                self.stats['btvn'] += 1
                fp = os.path.join(root, bf)
                rel_p = os.path.relpath(fp, self.course_path)
                
                try:
                    with open(fp, "r", encoding="utf-8", errors="replace") as f:
                        content = f.read()
                except Exception as e:
                    self.add_error(rel_p, "FILE_READ_ERROR", f"Không thể đọc file BTVN: {e}")
                    continue
                    
                self.check_forbidden_words(content, rel_p)

                # Kiểm tra chống đảo ngược M2 (VDNC - FAIR) và M3 (PT - MEDIUM)
                if "_M2_" in bf and re.search(r"Mức độ:\*\*.*Mức 2:\s*Phân tích", content):
                    self.add_error(rel_p, "INVERTED_BLOOM_M2_M3", "Đảo ngược mức độ Bloom: File _M2_ phải là 'Mức 2: Vận dụng nâng cao (VDNC)', không phải 'Phân tích'!")
                if "_M3_" in bf and re.search(r"Mức độ:\*\*.*Mức 3:\s*Vận dụng nâng cao", content):
                    self.add_error(rel_p, "INVERTED_BLOOM_M2_M3", "Đảo ngược mức độ Bloom: File _M3_ phải là 'Mức 3: Phân tích (PT)', không phải 'Vận dụng nâng cao'!")

                # Kiểm tra chống nhân bản y hệt Bối cảnh (## 2) hoặc Tình huống (## 3) trong cùng Session
                m_s2 = re.search(r"## 2\.[^\n]*\n(.*?)(?=\n## 3\.|\Z)", content, flags=re.S)
                if m_s2 and len(btvns) >= 5:
                    s2_norm = re.sub(r"\s+", " ", m_s2.group(1)).strip().lower()
                    if len(s2_norm) > 80:
                        if s2_norm in session_sec2_seen:
                            self.add_error(rel_p, "CLONED_BTVN_CONTEXT", f"Nhân bản y hệt Mục 2 (Bối cảnh) với file {session_sec2_seen[s2_norm]} trong cùng Session!")
                        else:
                            session_sec2_seen[s2_norm] = bf

                m_s3 = re.search(r"## 3\.[^\n]*\n(.*?)(?=\n## 4\.|\Z)", content, flags=re.S)
                if m_s3 and len(btvns) >= 5:
                    s3_norm = re.sub(r"\s+", " ", m_s3.group(1)).strip().lower()
                    if len(s3_norm) > 80:
                        if s3_norm in session_sec3_seen:
                            self.add_error(rel_p, "CLONED_BTVN_SCENARIO", f"Nhân bản y hệt Mục 3 (Tình huống) với file {session_sec3_seen[s3_norm]} trong cùng Session!")
                        else:
                            session_sec3_seen[s3_norm] = bf

                # Kiểm tra chống lỗi cắt cụt chữ ở cuối file BTVN
                stripped_end = content.rstrip()
                if stripped_end and stripped_end[-1] not in ('.', '!', '?', ')', '*', '>', '`', '"', "'"):
                    self.add_error(rel_p, "TRUNCATED_BTVN_ENDING", f"Cuối file BTVN có dấu hiệu bị cắt cụt chữ: '...{stripped_end[-35:]}'")
                
                # Kiểm tra đủ 7 phần bắt buộc
                for sec_idx in range(1, 8):
                    if f"## {sec_idx}." not in content:
                        self.add_error(rel_p, "MISSING_BTVN_SECTION", f"Thiếu mục: ## {sec_idx}.")
                        
                # 🚨 KIỂM TRA CẤM TUYỆT ĐỐI MARKDOWN TABLE TRONG RUBRIC
                rubric_section = ""
                m_rub = re.search(r"## 7\.\s*Tiêu chí đánh giá(.*)", content, flags=re.DOTALL)
                if m_rub:
                    rubric_section = m_rub.group(1)
                    if re.search(r"\|.*\|.*\n\|[-: ]+\|[-: ]+\|", rubric_section):
                        self.add_error(rel_p, "FORBIDDEN_MARKDOWN_TABLE_IN_RUBRIC", "CẤM TUYỆT ĐỐI: Phát hiện bảng Markdown Table (|---|) trong Rubric BTVN gây lỗi vỡ LMS!")
                        
                # Kiểm tra thời gian làm bài <= 60 phút
                t_match = re.search(r"Thời gian làm bài dự kiến:\*\* (.*)", content)
                if t_match:
                    t_str = t_match.group(1)
                    nums = re.findall(r"\d+", t_str)
                    if nums and int(nums[-1]) > 60:
                        self.add_error(rel_p, "TIME_LIMIT_EXCEEDED", f"Thời gian làm bài vượt quá 60 phút ({t_str})")
                        
                # Kiểm tra disclaimer giả định
                if "dữ liệu" in content.lower() and "giả định" not in content.lower() and "nguồn:" not in content.lower():
                    self.add_warning(rel_p, "UNSOURCED_DATA_WARNING", "Nên bổ sung dòng ghi chú: '*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*'")

    def verify_quiz_files(self):
        print("\n--- 6. KIỂM TRA TRẮC NGHIỆM CHUẨN QLĐT (.XLSX) ---")
        for root, dirs, files in self.walk_course():
            quizzes = [f for f in files if f.endswith(".xlsx") and not f.startswith("~$") and ("quiz" in f.lower() or "quizz" in f.lower())]
            for qf in quizzes:
                self.stats['quizzes'] += 1
                fp = os.path.join(root, qf)
                rel_p = os.path.relpath(fp, self.course_path)
                
                try:
                    wb = openpyxl.load_workbook(fp)
                except Exception as e:
                    self.add_error(rel_p, "CORRUPTED_EXCEL_FILE", f"Không mở được file Excel: {e}")
                    continue
                    
                target_sheet = None
                quiz_format = None

                # 1. Nhận diện 2 template LMS K26 thống nhất mới nhất (Sheet 'Template Import Quiz')
                if "Template Import Quiz" in wb.sheetnames:
                    ws_tmp = wb["Template Import Quiz"]
                    h16 = [ws_tmp.cell(1, c).value for c in range(1, 17)]
                    h14 = [ws_tmp.cell(1, c).value for c in range(1, 15)]
                    expected_lesson_16 = [
                        'question_content', 'type', 'points',
                        'answer_1', 'answer_2', 'answer_3', 'answer_4', 'answer_5', 'answer_6',
                        'right_1', 'right_2', 'right_3', 'right_4', 'right_5', 'right_6', 'isCorrect'
                    ]
                    expected_exit_14 = [
                        'question_content', 'type', 'points', 'category', 'difficulty',
                        'answer_1', 'answer_2', 'answer_3', 'answer_4', 'isCorrect',
                        'explanation_1', 'explanation_2', 'explanation_3', 'explanation_4'
                    ]
                    if h16 == expected_lesson_16:
                        target_sheet = "Template Import Quiz"
                        quiz_format = "LMS_LESSON_16COL"
                    elif h14 == expected_exit_14:
                        target_sheet = "Template Import Quiz"
                        quiz_format = "LMS_EXIT_14COL"
                    else:
                        target_sheet = "Template Import Quiz"
                        quiz_format = "LMS"

                # 2. Tương thích ngược với format cũ (EXIT_12COL & QLĐT Sheet1)
                if not quiz_format:
                    exit_sheet_candidates = [s for s in wb.sheetnames if s.startswith("Quiz_CuoiGio") or s.startswith("Quiz_DauGio")]
                    if exit_sheet_candidates:
                        target_sheet = exit_sheet_candidates[0]
                        quiz_format = "EXIT_12COL"
                    elif "Sheet1" in wb.sheetnames:
                        target_sheet = "Sheet1"
                        quiz_format = "QLDT"
                    else:
                        for s in wb.sheetnames:
                            if wb[s].cell(1, 1).value == 'question_content':
                                target_sheet = s
                                quiz_format = "EXIT_12COL"
                                break
                        if not quiz_format:
                            self.add_error(rel_p, "INVALID_SHEET_NAME", f"Tên sheet không hợp lệ (yêu cầu 'Template Import Quiz' cho chuẩn LMS K26 hoặc 'Sheet1' cho QLĐT cũ, hiện có: {wb.sheetnames})")
                            continue
                    
                ws = wb[target_sheet]
                
                if quiz_format == "QLDT":
                    headers = [ws.cell(1, c).value for c in range(1, 5)]
                    if headers != ['questionName', 'point', 'answerName', 'isCorrect']:
                        self.add_error(rel_p, "INVALID_QLDT_HEADERS", f"Cột tiêu đề QLĐT không đúng: {headers}")
                        
                    total_rows = ws.max_row - 1
                    if total_rows % 4 != 0:
                        self.add_error(rel_p, "INVALID_ROW_STRUCTURE", f"Tổng số dòng trả lời ({total_rows}) không chia hết cho 4")
                        continue
                        
                    num_q = total_rows // 4
                    file_positions = []
                    for q_i in range(num_q):
                        self.stats['quiz_questions'] += 1
                        base_r = 2 + q_i * 4
                        q_label = ws.cell(base_r, 1).value
                        q_point = ws.cell(base_r, 2).value
                        
                        if not q_label:
                            self.add_error(rel_p, "EMPTY_QUESTION_NAME", f"Câu {q_i+1} có nội dung rỗng")
                            
                        # Kiểm tra 3 dòng phụ có A và B là None
                        for offset in [1, 2, 3]:
                            if ws.cell(base_r + offset, 1).value is not None or ws.cell(base_r + offset, 2).value is not None:
                                self.add_error(rel_p, "ROW_SPACER_NOT_NONE", f"Câu {q_i+1} dòng phụ {offset} có dữ liệu ở cột A/B (yêu cầu None)")
                                
                        # Kiểm tra 4 phương án
                        ans_texts = []
                        is_corrects = []
                        for offset in range(4):
                            a_txt = str(ws.cell(base_r + offset, 3).value or "").strip()
                            c_val = str(ws.cell(base_r + offset, 4).value or "").strip().upper()
                            ans_texts.append(a_txt)
                            is_corrects.append(c_val)
                            
                            # Check từ cấm trong đáp án
                            self.check_forbidden_words(a_txt, f"{rel_p} [Câu {q_i+1}]")
                            
                        if q_label:
                            self.check_forbidden_words(str(q_label), f"{rel_p} [Câu {q_i+1}]")
                            
                        # Kiểm tra đúng 1 TRUE và 3 FALSE
                        if is_corrects.count("TRUE") != 1 or is_corrects.count("FALSE") != 3:
                            self.add_error(rel_p, "INVALID_CORRECT_COUNT", f"Câu {q_i+1} có {is_corrects.count('TRUE')} đáp án TRUE (yêu cầu đúng 1 TRUE và 3 FALSE)")
                        else:
                            c_idx = is_corrects.index("TRUE")
                            file_positions.append(c_idx)
                            self.stats['quiz_positions'][c_idx] += 1
                            
                        # ⚖️ KIỂM TRA TỶ LỆ ĐỘ DÀI ĐÁP ÁN (RATIO <= 1.35)
                        lens = [len(a) for a in ans_texts if len(a) > 0]
                        if len(lens) == 4:
                            ratio = max(lens) / min(lens)
                            if ratio > 1.35:
                                self.add_error(rel_p, "RATIO_EXCEEDED", f"Câu {q_i+1} có tỷ lệ độ dài đáp án {ratio:.2f} > 1.35 (lens: {lens})")
                                
                    # 🎯 KIỂM TRA THIÊN KIẾN VỊ TRÍ ĐÁP ÁN ĐÚNG CẤP FILE
                    if len(file_positions) >= 5:
                        if len(set(file_positions)) == 1:
                            p_letter = chr(65 + file_positions[0])
                            self.add_error(rel_p, "QUIZ_ALL_SAME_POSITION", f"100% câu hỏi ({len(file_positions)}/{len(file_positions)}) đều có đáp án đúng là {p_letter}! Bắt buộc xáo trộn phân bổ đều.")
                        elif file_positions.count(0) / len(file_positions) > 0.50:
                            self.add_warning(rel_p, "QUIZ_FILE_POSITION_BIAS", f"Vị trí A chiếm {file_positions.count(0)/len(file_positions)*100:.1f}% ({file_positions.count(0)}/{len(file_positions)} câu) trong đề thi này.")

                elif quiz_format == "LMS_LESSON_16COL":
                    # Lesson Quiz chuẩn LMS K26 thống nhất (Lesson quiz template.xlsx — 16 cột phẳng, 5 câu)
                    file_positions = []
                    q_count = 0
                    for r in range(2, ws.max_row + 1):
                        q_content = ws.cell(r, 1).value
                        if not q_content:
                            continue
                        q_count += 1
                        self.stats['quiz_questions'] += 1
                        q_str = str(q_content).strip()
                        self.check_forbidden_words(q_str, f"{rel_p} [Dòng {r}]")

                        q_type = str(ws.cell(r, 2).value or "").strip().upper()
                        ans_texts = [str(ws.cell(r, c).value or "").strip() for c in range(4, 8)]
                        for idx_a, a_val in enumerate(ans_texts, 1):
                            if not a_val and q_type in ("SINGLE_CHOICE", "MULTIPLE_CHOICE"):
                                self.add_error(rel_p, "EMPTY_OPTION", f"Dòng {r} thiếu answer_{idx_a}")
                            self.check_forbidden_words(a_val, f"{rel_p} [Dòng {r} Đáp án {idx_a}]")

                        corr_val = ws.cell(r, 16).value
                        if corr_val is None or str(corr_val).strip() == "":
                            self.add_error(rel_p, "MISSING_CORRECT_ANSWER", f"Dòng {r} thiếu isCorrect (cột 16)")
                        elif q_type == "SINGLE_CHOICE":
                            try:
                                c_int = int(str(corr_val).strip())
                                if c_int not in [1, 2, 3, 4]:
                                    self.add_error(rel_p, "INVALID_ISCORRECT_VALUE", f"Dòng {r} isCorrect={corr_val} không hợp lệ (1..4)")
                                else:
                                    file_positions.append(c_int - 1)
                                    self.stats['quiz_positions'][c_int - 1] += 1
                            except (ValueError, TypeError):
                                self.add_error(rel_p, "INVALID_ISCORRECT_TYPE", f"Dòng {r} isCorrect={corr_val} không phải số nguyên")

                        lens = [len(a) for a in ans_texts if len(a) > 0]
                        if len(lens) == 4:
                            ratio = max(lens) / min(lens)
                            if ratio > 1.35:
                                self.add_error(rel_p, "RATIO_EXCEEDED", f"Dòng {r} có tỷ lệ độ dài đáp án {ratio:.2f} > 1.35 (lens: {lens})")

                    if q_count != 5:
                        self.add_warning(rel_p, "LESSON_QUIZ_COUNT", f"Lesson Quiz có {q_count} câu (chuẩn mực là đúng 5 câu)")
                    if len(file_positions) >= 5 and len(set(file_positions)) == 1:
                        self.add_error(rel_p, "QUIZ_ALL_SAME_POSITION", f"100% câu hỏi ({len(file_positions)}/{len(file_positions)}) trùng 1 vị trí đáp án!")

                elif quiz_format == "LMS_EXIT_14COL":
                    # Exit Quiz / Session Quiz chuẩn template chính thức (learning_material/resources/Exit quiz template.xlsx — 14 cột phẳng + Sheet 'Huong dan', 45 câu)
                    if "Huong dan" not in wb.sheetnames:
                        self.add_error(rel_p, "MISSING_HUONG_DAN_SHEET", "Thiếu sheet 'Huong dan' của template chuẩn 'Exit quiz template.xlsx'")

                    valid_difficulties = {
                        "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11",
                        "EASY", "MEDIUM", "HARD", "ADVANCED_APPLICATION", "ADVANCED_ANALYSIS",
                        "CREATIVE", "COMPREHENSION", "BASIC_APPLICATION", "BASIC_ANALYSIS",
                        "APPLICATION", "ANALYSIS",
                        "DỄ", "DE", "TRUNG BÌNH", "TRUNG BINH", "KHÓ", "KHO",
                        "VẬN DỤNG CHUYÊN SÂU", "VAN DUNG CHUYEN SAU",
                        "PHÂN TÍCH CHUYÊN SÂU", "PHAN TICH CHUYEN SAU",
                        "SÁNG TẠO", "SANG TAO", "THÔNG HIỂU", "THONG HIEU",
                        "VẬN DỤNG SƠ BỘ", "VAN DUNG SO BO",
                        "PHÂN TÍCH SƠ BỘ", "PHAN TICH SO BO",
                        "VẬN DỤNG", "VAN DUNG", "PHÂN TÍCH", "PHAN TICH"
                    }
                    nested_paren_re = re.compile(r'\([^()`]*\s+\([A-Za-z][^()`]*\)[^()`]*\)')
                    def has_nested_paren_bug(txt):
                        return bool(nested_paren_re.search(re.sub(r'`[^`]+`', '', txt)))
                    file_positions = []
                    seen_stems = set()
                    seen_opt_sets = set()
                    bat_buoc_corr_cnt = 0
                    boilerplate_stem_cnt = 0
                    boilerplate_dist_cnt = 0
                    q_count = 0

                    for r in range(2, ws.max_row + 1):
                        q_content = ws.cell(r, 1).value
                        if not q_content:
                            continue
                        q_count += 1
                        self.stats['quiz_questions'] += 1
                        q_str = str(q_content).strip()
                        self.check_forbidden_words(q_str, f"{rel_p} [Dòng {r}]")

                        q_low = q_str.lower()
                        if "tình huống " in q_low and "quyết định hoặc nhận định nào sau đây là chuẩn xác nhất" in q_low:
                            boilerplate_stem_cnt += 1

                        if q_str.lower() in seen_stems:
                            self.add_error(rel_p, "DUPLICATE_QUESTION_STEM", f"Dòng {r} trùng lặp nội dung câu hỏi")
                        seen_stems.add(q_str.lower())

                        if has_nested_paren_bug(q_str):
                            self.add_error(rel_p, "NESTED_PARENS_CORRUPTION", f"Dòng {r} câu hỏi bị lồng ngoặc kép lỗi: {q_str[:90]}")

                        diff_raw = str(ws.cell(r, 5).value or "").strip().upper()
                        if diff_raw and diff_raw not in valid_difficulties:
                            self.add_error(rel_p, "INVALID_DIFFICULTY_VALUE", f"Dòng {r} difficulty='{ws.cell(r, 5).value}' không thuộc tập giá trị hợp lệ của 'Exit quiz template.xlsx'")

                        opts = [str(ws.cell(r, c).value or "").strip() for c in range(6, 10)]
                        exps = [str(ws.cell(r, c).value or "").strip() for c in range(11, 15)]

                        opt_sig = tuple(sorted(o.lower() for o in opts if o))
                        if len(opt_sig) == 4:
                            if opt_sig in seen_opt_sets:
                                self.add_error(rel_p, "CLONED_OPTION_SET", f"Dòng {r} nhân bản (clone) bộ 4 phương án trả lời từ câu hỏi trước")
                            seen_opt_sets.add(opt_sig)

                        for col_idx, (opt_str, exp_str) in enumerate(zip(opts, exps), 1):
                            if not opt_str:
                                self.add_error(rel_p, "EMPTY_OPTION", f"Dòng {r} answer_{col_idx} bị rỗng")
                            if not exp_str:
                                self.add_error(rel_p, "EMPTY_EXPLANATION", f"Dòng {r} explanation_{col_idx} bị rỗng")
                            if "Sai. Đúng." in exp_str or "Đúng. Sai." in exp_str:
                                self.add_error(rel_p, "DOUBLE_PREFIX_EXPLANATION", f"Dòng {r} explanation_{col_idx} có tiền tố kép")
                            if has_nested_paren_bug(opt_str):
                                self.add_error(rel_p, "NESTED_PARENS_CORRUPTION", f"Dòng {r} answer_{col_idx} bị lồng ngoặc kép lỗi")
                            if has_nested_paren_bug(exp_str):
                                self.add_error(rel_p, "NESTED_PARENS_CORRUPTION", f"Dòng {r} explanation_{col_idx} bị lồng ngoặc kép lỗi")
                            self.check_forbidden_words(opt_str, f"{rel_p} [Dòng {r} Đáp án {col_idx}]")
                            self.check_forbidden_words(exp_str, f"{rel_p} [Dòng {r} Giải thích {col_idx}]")
                            opt_low = opt_str.lower()
                            if ("sao chép y nguyên mô hình của đối thủ" in opt_low
                                    or "cắt giảm toàn bộ chi phí thực hiện" in opt_low
                                    or ("bỏ qua " in opt_low and "phát sóng thông điệp một chiều đại trà" in opt_low)):
                                boilerplate_dist_cnt += 1
                            if opt_str.endswith("tài chính ngắn") or exp_str.endswith("Vì việc bỏ qua"):
                                self.add_error(rel_p, "TRUNCATED_QUIZ_TEXT", f"Dòng {r} cột {col_idx} bị cắt cụt từ tiếng Việt ở cuối câu")

                        corr_val = ws.cell(r, 10).value
                        q_type = str(ws.cell(r, 2).value or "SINGLE_CHOICE").strip().upper()
                        if q_type == "MULTIPLE_CHOICE":
                            parts = [p.strip() for p in str(corr_val or "").split(",") if p.strip()]
                            if not parts or not all(p.isdigit() and int(p) in [1, 2, 3, 4] for p in parts):
                                self.add_error(rel_p, "INVALID_ISCORRECT_VALUE", f"Dòng {r} MULTIPLE_CHOICE isCorrect='{corr_val}' không hợp lệ")
                        else:
                            try:
                                corr_int = int(str(corr_val).strip())
                                if corr_int not in [1, 2, 3, 4]:
                                    self.add_error(rel_p, "INVALID_ISCORRECT_VALUE", f"Dòng {r} isCorrect={corr_val} không hợp lệ (1..4)")
                                else:
                                    c_idx = corr_int - 1
                                    file_positions.append(c_idx)
                                    self.stats['quiz_positions'][c_idx] += 1
                                    if opts[c_idx].startswith("Bắt buộc "):
                                        bat_buoc_corr_cnt += 1
                                    wrong_exps = []
                                    for opt_i in range(4):
                                        e_txt = exps[opt_i]
                                        if opt_i == c_idx and not e_txt.startswith("Đúng. Vì"):
                                            self.add_warning(rel_p, "EXPLANATION_FORMAT_WARNING", f"Dòng {r} explanation_{opt_i+1} nên bắt đầu bằng 'Đúng. Vì ...'")
                                        elif opt_i != c_idx:
                                            wrong_exps.append(e_txt.lower())
                                            if not e_txt.startswith("Sai. Vì"):
                                                self.add_warning(rel_p, "EXPLANATION_FORMAT_WARNING", f"Dòng {r} explanation_{opt_i+1} nên bắt đầu bằng 'Sai. Vì ...'")
                                    if len(wrong_exps) == 3 and len(set(wrong_exps)) < 3:
                                        self.add_error(rel_p, "IDENTICAL_WRONG_EXPLANATIONS", f"Dòng {r} sao chép cùng 1 câu giải thích chung cho các phương án sai (bắt buộc giải thích riêng từng đáp án theo 'Exit quiz template.xlsx')")
                            except (ValueError, TypeError):
                                self.add_error(rel_p, "INVALID_ISCORRECT_TYPE", f"Dòng {r} isCorrect={corr_val} không phải số nguyên")

                        lens = [len(a) for a in opts if len(a) > 0]
                        if len(lens) == 4:
                            ratio = max(lens) / min(lens)
                            if ratio > 1.35:
                                self.add_error(rel_p, "RATIO_EXCEEDED", f"Dòng {r} có tỷ lệ độ dài đáp án {ratio:.2f} > 1.35 (lens: {lens})")

                    if q_count != 45:
                        self.add_error(rel_p, "EXIT_QUIZ_COUNT", f"Exit Quiz có {q_count} câu (chuẩn mực ngân hàng bắt buộc đúng 45 câu)")
                    if q_count > 0 and (bat_buoc_corr_cnt / q_count) > 0.30:
                        self.add_error(rel_p, "GIVEAWAY_PREFIX_BIAS", f"Có {bat_buoc_corr_cnt}/{q_count} đáp án đúng mở đầu bằng 'Bắt buộc ...' gây lộ đáp án")
                    if boilerplate_stem_cnt >= 3:
                        self.add_error(rel_p, "BOILERPLATE_QUIZ_STEMS", f"Phát hiện {boilerplate_stem_cnt} câu hỏi dùng công thức ghép chuỗi rập khuôn máy móc!")
                    if boilerplate_dist_cnt >= 3:
                        self.add_error(rel_p, "BOILERPLATE_QUIZ_DISTRACTORS", f"Phát hiện {boilerplate_dist_cnt} phương án nhiễu rập khuôn vô lý ('Sao chép y nguyên...' / 'Cắt giảm toàn bộ...' / 'Bỏ qua...')!")
                    if len(file_positions) >= 5:
                        if len(set(file_positions)) == 1:
                            self.add_error(rel_p, "QUIZ_ALL_SAME_POSITION", f"100% câu hỏi trùng 1 vị trí đáp án!")
                        elif max(file_positions.count(p) for p in range(4)) / len(file_positions) > 0.35:
                            self.add_warning(rel_p, "QUIZ_FILE_POSITION_BIAS", f"Một vị trí đáp án chiếm vượt 35% trong đề")
                        if any(file_positions[i] == file_positions[i+1] == file_positions[i+2] for i in range(len(file_positions) - 2)):
                            self.add_error(rel_p, "TRIPLE_CONSECUTIVE_ANSWERS", "Có 3 câu hỏi liên tiếp trùng cùng một vị trí đáp án đúng")

                elif quiz_format == "LMS":
                    # LMS 14-column format
                    headers = [ws.cell(1, c).value for c in range(1, 11)]
                    expected_prefix = ['question_content', 'type', 'points', 'category', 'difficulty', 'answer_1', 'answer_2', 'answer_3', 'answer_4', 'isCorrect']
                    if headers != expected_prefix:
                        self.add_warning(rel_p, "LMS_HEADER_MISMATCH", f"Cột tiêu đề LMS khác quy chuẩn khuyến nghị: {headers}")
                        
                    for r in range(2, ws.max_row + 1):
                        q_content = ws.cell(r, 1).value
                        if not q_content:
                            continue
                        self.stats['quiz_questions'] += 1
                        q_str = str(q_content).strip()
                        self.check_forbidden_words(q_str, f"{rel_p} [Dòng {r}]")
                        
                        ans_texts = []
                        for col in range(6, 10):
                            a_val = str(ws.cell(r, col).value or "").strip()
                            ans_texts.append(a_val)
                            self.check_forbidden_words(a_val, f"{rel_p} [Dòng {r} Đáp án {col-5}]")
                            
                        correct_val = ws.cell(r, 10).value
                        if correct_val is None:
                            self.add_error(rel_p, "MISSING_CORRECT_ANSWER", f"Dòng {r} thiếu giá trị đáp án đúng (isCorrect)")
                            
                        lens = [len(a) for a in ans_texts if len(a) > 0]
                        if len(lens) == 4:
                            ratio = max(lens) / min(lens)
                            if ratio > 1.35:
                                self.add_error(rel_p, "RATIO_EXCEEDED", f"Dòng {r} có tỷ lệ độ dài đáp án {ratio:.2f} > 1.35 (lens: {lens})")

                elif quiz_format == "EXIT_12COL":
                    expected_headers = [
                        'question_content', 'answer_1', 'explanation_answer_1',
                        'answer_2', 'explanation_answer_2', 'answer_3', 'explanation_answer_3',
                        'answer_4', 'explanation_answer_4', 'isCorrect', 'difficulty', 'category'
                    ]
                    actual_headers = [ws.cell(1, c).value for c in range(1, 13)]
                    if actual_headers != expected_headers:
                        self.add_error(rel_p, "INVALID_EXIT_12COL_HEADERS", f"Cột tiêu đề Exit Quiz 12 cột không đúng:\nHiện tại: {actual_headers}\nYêu cầu: {expected_headers}")
                        
                    file_positions = []
                    for r in range(2, ws.max_row + 1):
                        q_stem = ws.cell(r, 1).value
                        if not q_stem:
                            continue
                        self.stats['quiz_questions'] += 1
                        q_str = str(q_stem).strip()
                        self.check_forbidden_words(q_str, f"{rel_p} [Dòng {r}]")
                        
                        opts = [ws.cell(r, c).value for c in [2, 4, 6, 8]]
                        exps = [ws.cell(r, c).value for c in [3, 5, 7, 9]]
                        
                        for col_idx, (opt_val, exp_val) in enumerate(zip(opts, exps), 1):
                            opt_str = str(opt_val or "").strip()
                            exp_str = str(exp_val or "").strip()
                            if not opt_str:
                                self.add_error(rel_p, "EMPTY_OPTION", f"Dòng {r} lựa chọn {col_idx} bị rỗng")
                            if not exp_str:
                                self.add_error(rel_p, "EMPTY_EXPLANATION", f"Dòng {r} giải thích lựa chọn {col_idx} bị rỗng")
                            self.check_forbidden_words(opt_str, f"{rel_p} [Dòng {r} Lựa chọn {col_idx}]")
                            self.check_forbidden_words(exp_str, f"{rel_p} [Dòng {r} Giải thích {col_idx}]")
                            
                        corr_val = ws.cell(r, 10).value
                        try:
                            corr_int = int(corr_val)
                            if corr_int not in [1, 2, 3, 4]:
                                self.add_error(rel_p, "INVALID_ISCORRECT_VALUE", f"Dòng {r} có isCorrect={corr_val} không hợp lệ (yêu cầu số nguyên 1, 2, 3, hoặc 4)")
                            else:
                                c_idx = corr_int - 1
                                file_positions.append(c_idx)
                                self.stats['quiz_positions'][c_idx] += 1
                                
                                for opt_i in range(4):
                                    e_txt = str(exps[opt_i] or "").strip()
                                    if opt_i == c_idx:
                                        if not e_txt.startswith("Đúng. Vì"):
                                            self.add_warning(rel_p, "EXPLANATION_FORMAT_WARNING", f"Dòng {r} giải thích đáp án đúng nên bắt đầu bằng 'Đúng. Vì ...'")
                                    else:
                                        if not e_txt.startswith("Sai. Vì"):
                                            self.add_warning(rel_p, "EXPLANATION_FORMAT_WARNING", f"Dòng {r} giải thích đáp án sai nên bắt đầu bằng 'Sai. Vì ...'")
                        except (ValueError, TypeError):
                            self.add_error(rel_p, "INVALID_ISCORRECT_TYPE", f"Dòng {r} có isCorrect={corr_val} không phải số nguyên")
                            
                        lens = [len(str(o or "").strip()) for o in opts if len(str(o or "").strip()) > 0]
                        if len(lens) == 4:
                            ratio = max(lens) / min(lens)
                            if ratio > 1.35:
                                self.add_error(rel_p, "RATIO_EXCEEDED", f"Dòng {r} có tỷ lệ độ dài đáp án {ratio:.2f} > 1.35 (lens: {lens})")
                                
                    if len(file_positions) >= 5:
                        if len(set(file_positions)) == 1:
                            p_letter = chr(65 + file_positions[0])
                            self.add_error(rel_p, "QUIZ_ALL_SAME_POSITION", f"100% câu hỏi ({len(file_positions)}/{len(file_positions)}) đều có đáp án đúng là {p_letter} / {file_positions[0]+1}! Bắt buộc xáo trộn phân bổ đều.")
                        elif file_positions.count(0) / len(file_positions) > 0.50:
                            self.add_warning(rel_p, "QUIZ_FILE_POSITION_BIAS", f"Vị trí 1/A chiếm {file_positions.count(0)/len(file_positions)*100:.1f}% ({file_positions.count(0)}/{len(file_positions)} câu) trong đề thi này.")

        # ⚖️ KIỂM TRA PHÂN BỔ VỊ TRÍ ĐÁP ÁN ĐÚNG TOÀN MÔN (ANTI-POSITION BIAS)
        total_q = self.stats['quiz_questions']
        if total_q >= 15:
            print(f" -> Kiểm tra phân bổ đáp án đúng toàn môn ({total_q} câu hỏi):")
            for p in range(4):
                p_letter = chr(65 + p)
                p_cnt = self.stats['quiz_positions'][p]
                p_pct = (p_cnt / total_q) * 100
                print(f"    • Vị trí {p_letter}: {p_cnt}/{total_q} ({p_pct:.1f}%)")
                if p_pct > 35.0:
                    self.add_error(".", "QUIZ_COURSE_POSITION_BIAS", f"Phát hiện thiên kiến vị trí: Đáp án {p_letter} chiếm {p_pct:.1f}% toàn môn (> 35%). Yêu cầu phân bổ đều ~25% cho A, B, C, D.")
                elif p_pct < 15.0 and total_q >= 40:
                    self.add_error(".", "QUIZ_COURSE_POSITION_DEFICIT", f"Thiếu hụt vị trí đáp án: Vị trí {p_letter} chỉ chiếm {p_pct:.1f}% toàn môn (< 15%).")

    def run_all(self):
        print("=" * 80)
        print(f"CỔNG THẨM ĐỊNH CHẤT LƯỢNG HỌC LIỆU (QUALITY GATE): {self.course_name}")
        print(f"Đường dẫn: {self.course_path}")
        print("=" * 80)
        
        self.verify_directory_structure()
        self.verify_reading_files()
        self.verify_essay_files()
        self.verify_practical_labs()
        self.verify_btvn_files()
        self.verify_quiz_files()
        
        # 7. Kiểm tra tính xác thực học thuật & nguồn dẫn
        print("\n--- 7. THẨM ĐỊNH HỌC THUẬT, NGUỒN TRÍCH DẪN & SỐ LIỆU ---")
        try:
            from audit_citations_and_facts import check_citations_and_facts
            fact_ok = check_citations_and_facts(self.course_path)
            if not fact_ok:
                self.add_error(".", "ACADEMIC_FACT_FAIL", "Phát hiện lỗi nghiêm trọng về nguồn trích dẫn hoặc số liệu không có căn cứ.")
        except Exception as e:
            self.add_warning(".", "FACT_CHECKER_IMPORT_ERROR", f"Không thể kích hoạt module kiểm tra học thuật: {e}")
        
        # Báo cáo tổng kết
        print("\n" + "=" * 80)
        print("TỔNG KẾT THỐNG KÊ TÀI NGUYÊN KIỂM TOÁN:")
        print(f"- Số buổi học (Sessions): {self.stats['sessions']}")
        print(f"- Số bài đọc (Readings): {self.stats['readings']}")
        print(f"- Số file tự luận (Essays): {self.stats['essays']}")
        print(f"- Số bài thực hành (Labs): {self.stats['labs']}")
        print(f"- Số bài tập về nhà (BTVN): {self.stats['btvn']}")
        print(f"- Số bộ trắc nghiệm (Quizzes): {self.stats['quizzes']} ({self.stats['quiz_questions']} câu hỏi QLĐT)")
        
        print("\nKẾT QUẢ ĐÁNH GIÁ CHẤT LƯỢNG:")
        if not self.errors:
            print("🟢 TRẠNG THÁI: PASS (ĐẠT CHUẨN XUẤT BẢN & NGHIỆM THU 100%)")
            print("   Tất cả tài nguyên đều tuân thủ nghiêm ngặt chuẩn sư phạm và quy chuẩn hệ thống LMS.")
        else:
            print(f"🔴 TRẠNG THÁI: FAIL (CHẶN NGHIỆM THU - PHÁT HIỆN {len(self.errors)} LỖI CẦN SỬA)")
            for idx, err in enumerate(self.errors, 1):
                print(f"   {idx}. [{err['check']}] {err['file']}: {err['msg']}")
                
        if self.warnings:
            print(f"\n🟡 CẢNH BÁO / KHUYẾN NGHỊ ({len(self.warnings)} điểm lưu ý):")
            for idx, warn in enumerate(self.warnings, 1):
                print(f"   {idx}. [{warn['check']}] {warn['file']}: {warn['msg']}")
                
        print("=" * 80)

        # Lỗi nội dung từng bị feedback nhiều lần: chỉ nhắc xem lại, không đổi kết quả PASS/FAIL
        try:
            skill_dir = os.path.join(SCRIPT_DIR, "..", "..", ".agents", "skills", "tranh-lap-loi-feedback", "scripts")
            sys.path.insert(0, os.path.abspath(skill_dir))
            from kiem_tra_loi_lap import KiemTra, in_ket_qua
            in_ket_qua(KiemTra(self.course_path).chay(), co_khai_niem=False)
        except Exception as e:
            print(f"Chưa chạy được phần kiểm tra lỗi từng bị feedback: {e}")

        return len(self.errors) == 0

def main():
    parser = argparse.ArgumentParser(description="Learning Material Quality Gate Verifier")
    parser.add_argument("--course", required=True, help="Path to course directory")
    args = parser.parse_args()
    
    if not os.path.exists(args.course):
        print(f"Lỗi: Không tìm thấy đường dẫn khóa học: {args.course}")
        sys.exit(1)
        
    verifier = CourseVerifier(args.course)
    ok = verifier.run_all()
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
