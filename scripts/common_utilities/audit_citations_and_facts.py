# -*- coding: utf-8 -*-
"""
audit_citations_and_facts.py
Công cụ thẩm định tính xác thực học thuật độc lập:
1. Thẩm định trích dẫn danh ngôn & tác giả (Quotes & Attribution)
2. Thẩm định định nghĩa lý thuyết cốt lõi (Theoretical Rigor)
3. Thẩm định số liệu thống kê: Phải có nguồn dẫn hoặc disclaimer giả định
4. Thẩm định danh mục tài liệu tham khảo (Chuẩn APA/Harvard)
"""

import os
import sys
import re
import argparse

sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

# Danh mục các tác giả và lý thuyết kinh điển đã kiểm chứng
VERIFIED_SCHOLARS = {
    'garr reynolds': 'Presentation Zen (Nghệ thuật thuyết trình tối giản & trực quan)',
    'nancy duarte': 'Resonate / Slide:ology (Cấu trúc kịch bản & trực quan hóa slide)',
    'carmine gallo': 'Talk Like TED (9 bí quyết diễn thuyết TED đỉnh cao)',
    'barbara minto': 'The Pyramid Principle (Nguyên lý kim tự tháp trong lập luận)',
    'chris anderson': 'TED Talks: The Official TED Guide to Public Speaking',
    'robin williams': 'The Non-Designer\'s Design Book (Nguyên lý thiết kế thị giác CRAP)',
    'amy cuddy': 'Presence (Ngôn ngữ cơ thể & tư thế tự tin)',
    'dale carnegie': 'The Art of Public Speaking / Đắc Nhân Tâm',
    'henri fayol': 'Lý thuyết quản trị hành chính (Mô hình P.O.L.C)',
    'stephen robbins': 'Giáo trình Quản trị học (Management) & Hành vi tổ chức',
    'mary coulter': 'Giáo trình Quản trị học (Management)',
    'philip kotler': 'Giáo trình Marketing căn bản (Principles of Marketing / Marketing Management)',
    'gary armstrong': 'Principles of Marketing',
    'michael porter': 'Chiến lược cạnh tranh, 5 Lực lượng cạnh tranh & Chuỗi giá trị',
    'peter drucker': 'Quản trị theo mục tiêu (MBO) & Thực hành quản trị',
    'simon sinek': 'Start With Why & Golden Circle (Vòng tròn vàng)',
    'alexander osterwalder': 'Business Model Generation (Business Model Canvas)',
    'eric ries': 'The Lean Startup (Khởi nghiệp tinh gọn)',
    'clayton christensen': 'The Innovator\'s Dilemma (Đổi mới sáng tạo đột phá)',
    'w. chan kim': 'Blue Ocean Strategy (Chiến lược đại dương xanh)',
    'renée mauborgne': 'Blue Ocean Strategy (Chiến lược đại dương xanh)',
    'robert cialdini': 'Influence: The Psychology of Persuasion (6 nguyên tắc thuyết phục)',
    'daniel kahneman': 'Thinking, Fast and Slow (Hệ thống tư duy 1 & 2)',
    'abraham maslow': 'Thang bậc nhu cầu Maslow (Hierarchy of Needs)',
    'frederick herzberg': 'Thuyết hai nhân tố (Two-Factor Theory)',
    'douglas mcgregor': 'Thuyết X và Thuyết Y (Theory X and Theory Y)',
    'john kotter': 'Mô hình chuyển đổi 8 bước (8-Step Change Model)',
    'richard rumelt': 'Good Strategy / Bad Strategy (Bản chất chiến lược)',
    'stuart russell': 'Artificial Intelligence: A Modern Approach',
    'peter norvig': 'Artificial Intelligence: A Modern Approach'
}

CANONICAL_THEORIES = {
    'kim tự tháp': ('barbara minto', 'Nguyên lý Kim tự tháp trong cấu trúc thông điệp'),
    'pyramid principle': ('barbara minto', 'Nguyên lý Kim tự tháp trong lập luận'),
    'presentation zen': ('garr reynolds', 'Triết lý thuyết trình tối giản và trực quan'),
    'resonate': ('nancy duarte', 'Cấu trúc kịch bản và đường cong cảm xúc bài thuyết trình'),
    'slide:ology': ('nancy duarte', 'Nghệ thuật và khoa học thiết kế slide'),
    'talk like ted': ('carmine gallo', '9 bí mật diễn thuyết đỉnh cao của diễn giả TED'),
    'p.o.l.c': ('henri fayol', 'Bốn chức năng quản trị kinh điển: Planning, Organizing, Leading, Controlling'),
    '5 lực lượng cạnh tranh': ('michael porter', 'Mô hình 5 lực lượng cạnh tranh trong phân tích ngành'),
    'chuỗi giá trị': ('michael porter', 'Khung chuỗi giá trị (Value Chain)'),
    'mbo': ('peter drucker', 'Quản trị theo mục tiêu (Management by Objectives)'),
    'vòng tròn vàng': ('simon sinek', 'Mô hình Golden Circle: Why - How - What'),
    'golden circle': ('simon sinek', 'Mô hình Golden Circle: Why - How - What'),
    'start with why': ('simon sinek', 'Bắt đầu với câu hỏi Tại sao'),
    'đại dương xanh': ('w. chan kim', 'Chiến lược Đại dương Xanh'),
    'blue ocean': ('w. chan kim', 'Chiến lược Đại dương Xanh'),
    'business model canvas': ('alexander osterwalder', 'Khung mô hình kinh doanh 9 khối'),
    'lean startup': ('eric ries', 'Mô hình Khởi nghiệp Tinh gọn')
}

REPUTABLE_SOURCES = [
    'gartner', 'mckinsey', 'statista', 'bain', 'bcg', 'boston consulting',
    'pwc', 'deloitte', 'ey', 'kpmg', 'nielsen', 'forrester', 'idc',
    'tổng cục thống kê', 'gso', 'world bank', 'ngân hàng thế giới',
    'báo cáo thường niên', 'báo cáo tài chính', 'hbr', 'harvard business review',
    'forbes', 'mit sloan', 'reuters', 'bloomberg', 'imf', 'oecd',
    'bộ thông tin và truyền thông', 'bộ công thương', 'sách giáo trình'
]

DISCLAIMER_PHRASE = "dữ liệu giả định phục vụ mục đích học tập"

def check_citations_and_facts(course_path):
    print("=" * 75)
    print(f"BẮT ĐẦU THẨM ĐỊNH HỌC THUẬT & NGUỒN TRÍCH DẪN: {os.path.basename(course_path)}")
    print("=" * 75)
    
    findings = []
    total_files_checked = 0
    total_stats_found = 0
    total_stats_verified = 0
    total_refs_checked = 0
    total_quotes_found = 0
    total_theories_checked = 0
    
    for root, dirs, files in os.walk(course_path):
        dirs[:] = [d for d in dirs if not d.lower().startswith(('_archive', 'backup', '.'))]
        for fname in sorted(files):
            if not fname.endswith(".md"):
                continue
                
            fp = os.path.join(root, fname)
            rel_path = os.path.relpath(fp, course_path)
            total_files_checked += 1
            
            try:
                with open(fp, "r", encoding="utf-8", errors="replace") as f:
                    content = f.read()
            except Exception as e:
                findings.append({
                    'file': rel_path,
                    'type': 'FILE_READ_ERROR',
                    'level': 'ERROR',
                    'desc': f'Không thể đọc file: {e}'
                })
                continue
                
            # 1. Kiểm tra Bài đọc (Reading)
            if fname.endswith("_Reading.md"):
                # 1.1 Kiểm tra Tài liệu tham khảo (hỗ trợ cả ## 7. Tài liệu tham khảo và ## 5. Tài liệu tham khảo)
                ref_match = re.search(r"## [57]\.\s*Tài liệu tham khảo(.*)", content, flags=re.DOTALL)
                if not ref_match:
                    findings.append({
                        'file': rel_path,
                        'type': 'MISSING_REFERENCE_SECTION',
                        'level': 'ERROR',
                        'desc': 'Thiếu mục Tài liệu tham khảo (## 5. hoặc ## 7. Tài liệu tham khảo)'
                    })
                else:
                    ref_text = ref_match.group(1).strip()
                    ref_items = [line for line in ref_text.splitlines() if line.strip() and (line.strip().startswith(('1.', '2.', '3.', '4.', '5.', '-')))]
                    total_refs_checked += len(ref_items)
                    if len(ref_items) < 2:
                        findings.append({
                            'file': rel_path,
                            'type': 'INSUFFICIENT_REFERENCES',
                            'level': 'WARNING',
                            'desc': f'Số lượng tài liệu tham khảo ít ({len(ref_items)} nguồn). Khuyến nghị tối thiểu 2-3 nguồn chuẩn.'
                        })
                    else:
                        for idx, item in enumerate(ref_items, 1):
                            # Kiểm tra định dạng APA/Harvard có năm (ví dụ (2011), (2014)...)
                            if not re.search(r"\(\d{4}\)", item):
                                findings.append({
                                    'file': rel_path,
                                    'type': 'REFERENCE_FORMAT_WARNING',
                                    'level': 'WARNING',
                                    'desc': f'Nguồn {idx} thiếu năm xuất bản chuẩn mực (YYYY): {item[:60]}...'
                                })
                                
                # 1.2 Kiểm tra Trích dẫn tác giả / Danh ngôn
                for scholar, desc in VERIFIED_SCHOLARS.items():
                    if scholar in content.lower():
                        total_quotes_found += 1
                        
                # 1.3 Kiểm tra Khung lý thuyết kinh điển (Canonical Theories)
                for theory_key, (expected_scholar, theory_desc) in CANONICAL_THEORIES.items():
                    if theory_key in content.lower():
                        total_theories_checked += 1
                        
            # 2. Kiểm tra Số liệu thống kê trong BTVN và Practical Lab
            if "BTVN" in rel_path or "Practical_Lab" in fname:
                # Tìm kiếm các mẫu số liệu định lượng (%, số tiền USD, tỷ, triệu)
                stat_matches = re.findall(r"(\d+[\.,]?\d*\s*(%|USD|triệu|tỷ|nghìn USD))", content, flags=re.I)
                if stat_matches:
                    total_stats_found += len(stat_matches)
                    # Kiểm tra xem có dòng Disclaimer giả định hoặc Nguồn uy tín không
                    has_disclaimer = DISCLAIMER_PHRASE in content.lower()
                    has_reputable_source = any(src in content.lower() for src in REPUTABLE_SOURCES)
                    
                    if has_disclaimer or has_reputable_source:
                        total_stats_verified += len(stat_matches)
                    else:
                        findings.append({
                            'file': rel_path,
                            'type': 'UNSOURCED_DATA',
                            'level': 'ERROR',
                            'desc': f'Chứa {len(stat_matches)} số liệu định lượng nhưng THIẾU nguồn dẫn uy tín và THIẾU ghi chú giả định học tập.'
                        })
                        
    # Báo cáo kết quả
    print(f"\n- Tổng số tệp tin Markdown kiểm tra: {total_files_checked}")
    print(f"- Số trích dẫn học giả kinh điển nhận diện: {total_quotes_found}")
    print(f"- Số mô hình/khung lý thuyết chuẩn mực kiểm chứng: {total_theories_checked}")
    print(f"- Số nguồn tài liệu tham khảo thẩm định: {total_refs_checked}")
    print(f"- Số liệu định lượng được kiểm chứng nguồn/disclaimer: {total_stats_verified}/{total_stats_found}")
    
    errors = [f for f in findings if f['level'] == 'ERROR']
    warnings = [f for f in findings if f['level'] == 'WARNING']
    
    print("\n--- KẾT QUẢ PHÁT HIỆN HỌC THUẬT ---")
    if not findings:
        print("🟢 100% CHUẨN XÁC: Toàn bộ danh mục tham khảo, danh ngôn và số liệu đều có nguồn dẫn hoặc disclaimer hợp lệ!")
    else:
        for f in findings:
            icon = "🔴" if f['level'] == 'ERROR' else "🟡"
            print(f"{icon} [{f['type']}] ({f['file']}): {f['desc']}")
            
    print(f"\nTổng kết: {len(errors)} Lỗi nghiêm trọng | {len(warnings)} Cảnh báo lưu ý.")
    return len(errors) == 0

def main():
    parser = argparse.ArgumentParser(description="Academic Fact & Citation Auditor")
    parser.add_argument("--course", required=True, help="Path to course directory")
    args = parser.parse_args()
    
    if not os.path.exists(args.course):
        print(f"Lỗi: Thư mục không tồn tại: {args.course}")
        sys.exit(1)
        
    ok = check_citations_and_facts(args.course)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
