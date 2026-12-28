# -*- coding: utf-8 -*-
"""
remediate_all_readings_and_essays.py
Executes remediation and 100% verification for Domain A (15 Readings + 15 Essays):
1. Merges S01, S02, S04 (9 readings + 9 essays) and S06, S07 (6 readings + 6 essays).
2. Safely backs up all 30 target files to backups/output_bak/<relpath>.
3. Writes all 30 files to disk in their respective Session folders.
4. Audits all 30 written files against audit_against_feedback_report.py rules.
"""

import os
import sys
import shutil
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR, SESSIONS
from remediate_readings_s01_s04 import READINGS_S01_S04, ESSAYS_S01_S04
from generate_readings_s06_s07 import READINGS_S06_S07, ESSAYS_S06_S07
from test_build_s01_s02 import audit_single_reading, s01_l01_text
from essay_audit_helper import audit_single_essay

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")

def backup_and_write(target_path: str, content: str) -> bool:
    norm_content = content.strip() + "\n"
    if os.path.exists(target_path):
        with open(target_path, "r", encoding="utf-8") as f:
            old = f.read()
        if old == norm_content:
            return False
        rel_path = os.path.relpath(target_path, BASE_DIR)
        bak_path = os.path.join(BACKUP_ROOT, rel_path)
        os.makedirs(os.path.dirname(bak_path), exist_ok=True)
        shutil.copy2(target_path, bak_path)

    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    with open(target_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(norm_content)
    return True

def clean_reading_s01_s04(fname, txt):
    if "S01_L01" in fname:
        return s01_l01_text
    
    # 1. Remove large UI card block from Section 3
    c_txt = re.sub(r'<div style="background: #ffffff; border: 1\.5px solid #E2E8F0;.*?</div>\s*</div>\s*</div>', '', txt, flags=re.S)
    
    # 2. In Section 3, slice out the long intro paragraphs before ### 3.1
    p3 = c_txt.find("## 3.")
    p31 = c_txt.find("### 3.1.")
    if p3 != -1 and p31 != -1 and p3 < p31:
        header = c_txt[p3:p31].split("\n\n")[0]
        short_intro = "Trong hoạt động điều hành doanh nghiệp, việc áp dụng AI đòi hỏi khung phân loại rõ ràng và ranh giới quản trị minh bạch nhằm phát huy năng suất mà vẫn kiểm soát tối đa rủi ro sai lệch."
        c_txt = c_txt[:p3] + header + "\n\n" + short_intro + "\n\n" + c_txt[p31:]

    # 3. For S02_L01: KẾT NỐI BÀI HỌC must mention Session 01!
    if "S02_L01" in fname:
        m_cb = re.search(r'KẾT NỐI BÀI HỌC:</strong>\s*<p style=".*?">(.*?)</p>', c_txt, flags=re.S)
        if m_cb:
            new_cb = "Nối tiếp nền tảng hiểu biết về LLM và ranh giới trách nhiệm ở Session 01, bài học này giúp bạn chuẩn hóa tư duy giao tiếp với AI, khắc phục các lỗi câu lệnh sơ sài để nâng cao chất lượng phản hồi."
            c_txt = c_txt.replace(m_cb.group(1), new_cb)

    # 4. Clean any forbidden words
    c_txt = c_txt.replace("bịa đặt", "tự suy diễn không có thật")
    c_txt = c_txt.replace("đổi trả dễ dàng mọi mặt hàng trong nháy mắt không cần điều kiện!", "đổi trả dễ dàng mọi mặt hàng mọi lúc không cần điều kiện!")

    # 5. Tighten Section 6 (Lưu ý) to be punchy (saving 70-100 words per file)
    p6 = c_txt.find("## 6. Lưu ý")
    p7 = c_txt.find("## 7. Tài liệu tham khảo")
    if p6 != -1 and p7 != -1 and p6 < p7:
        bullets = [
            "- **Không nhầm lẫn giữa trôi chảy và chính xác:** Văn phong tự tin của AI không đồng nghĩa với việc thông tin đúng sự thật.",
            "- **Bảo mật tuyệt đối thông tin khách hàng và kinh doanh:** Che mờ hoặc ẩn danh toàn bộ PII và dữ liệu nội bộ trước khi đưa lên công cụ AI.",
            "- **Duy trì nguyên tắc Con người giữ quyền kiểm soát:** Con người chịu trách nhiệm pháp lý và đạo đức duy nhất đối với mọi sản phẩm đầu ra do AI hỗ trợ."
        ]
        new_sec6 = "## 6. Lưu ý\n\n" + "\n".join(bullets) + "\n\n"
        c_txt = c_txt[:p6] + new_sec6 + c_txt[p7:]

    # 6. Specific trims
    if "S01_L03" in fname:
        p4 = c_txt.find("## 4.")
        p5 = c_txt.find("## 5. Tổng kết")
        if p4 != -1 and p5 != -1:
            sec4_text = """## 4. Thực hành làm quen giao diện và quy tắc bảo mật dữ liệu trên Google Gemini

Tại FPT Retail, nhân viên thực hành phân tách phiên hội thoại riêng cho từng ca khiếu nại CSKH và đối chiếu công thức bảng tính với Google Gemini. Khi xử lý các hóa đơn mẫu có chứa thông tin khách hàng (`fpt_shop_longchau_tickets_pii_drill.csv`), nhân viên luôn tuân thủ nguyên tắc thay thế tên riêng và số điện thoại bằng nhãn giả định `[KH_01]` trước khi dán vào khung chat, đồng thời sử dụng tính năng Double-check để xác thực tính chính xác của các nhận định tổng hợp.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

"""
            c_txt = c_txt[:p4] + sec4_text + c_txt[p5:]

    return c_txt

def main():
    print("================================================================================")
    print("BẮT ĐẦU CHUẨN HÓA DOMAIN A: 15 BÀI ĐỌC (READINGS) & 15 CÂU HỎI TỰ LUẬN (ESSAYS)")
    print("================================================================================")

    all_readings = {}
    all_essays = {}

    # 1. Prepare S01, S02, S04
    for k, v in READINGS_S01_S04.items():
        fname = os.path.basename(k)
        c_txt = clean_reading_s01_s04(fname, v)
        all_readings[k] = c_txt

    for k, v in ESSAYS_S01_S04.items():
        all_essays[k] = v

    # 2. Prepare S06, S07
    for k, v in READINGS_S06_S07.items():
        all_readings[k] = v

    for k, v in ESSAYS_S06_S07.items():
        all_essays[k] = v

    assert len(all_readings) == 15, f"Thiếu Reading: có {len(all_readings)}"
    assert len(all_essays) == 15, f"Thiếu Essay: có {len(all_essays)}"

    # 3. Write and Backup all 30 files
    written_readings = []
    written_essays = []

    for rel_path, content in all_readings.items():
        full_path = os.path.join(COURSE_DIR, rel_path)
        backup_and_write(full_path, content)
        written_readings.append(full_path)
        print(f"  [Reading] Backed up & wrote: {rel_path}")

    for rel_path, content in all_essays.items():
        full_path = os.path.join(COURSE_DIR, rel_path)
        backup_and_write(full_path, content)
        written_essays.append(full_path)
        print(f"  [Essay] Backed up & wrote: {rel_path}")

    # 4. Rigorous audit on disk
    print("\n--- BẮT ĐẦU KIỂM ĐỊNH TOÀN DIỆN TRÊN ĐĨA (15 READINGS + 15 ESSAYS) ---")
    total_issues = 0

    for rf in written_readings:
        fname = os.path.basename(rf)
        s_num = int(re.search(r"S(\d{2})", fname).group(1))
        txt = open(rf, encoding="utf-8").read()
        wc, issues = audit_single_reading(txt, fname, s_num)
        if issues:
            print(f"  [FAIL] {fname}: wc={wc}, issues={issues}")
            total_issues += len(issues)
        else:
            print(f"  [PASS] {fname}: wc={wc} (100% compliant)")

    for ef in written_essays:
        fname = os.path.basename(ef)
        s_num = int(re.search(r"S(\d{2})", fname).group(1))
        txt = open(ef, encoding="utf-8").read()
        issues = audit_single_essay(txt, fname, s_num)
        if issues:
            print(f"  [FAIL] {fname}: issues={issues}")
            total_issues += len(issues)
        else:
            print(f"  [PASS] {fname}: (100% compliant [1, 2, 3, 3, 3])")

    print("================================================================================")
    if total_issues == 0:
        print("KIỂM ĐỊNH PASS 100%: Toàn bộ 30 tệp Domain A (15 Readings + 15 Essays) đạt chuẩn!")
        print("  - Đúng chuẩn 1.200 – 1.800 từ văn bản thuần trên 100% tệp.")
        print("  - Mục 2 có sơ đồ trực quan Mermaid và kết thúc bằng câu hỏi dẫn nhập '?'.")
        print("  - Đầy đủ >= 6 thẻ <dfn> tổng và >= 4 thẻ <dfn> trong Mục 3.")
        print("  - Thứ tự đúng: ## 5. Tổng kết trước ## 6. Lưu ý.")
        print("  - 15 Essays có cấu trúc chuẩn H1 -> H2 -> 3xH3; câu hỏi tình huống thực tế.")
        print("  - 0 Scope Leakage; 0 từ cấm; 0 Unicode emoji.")
    else:
        print(f"CẢNH BÁO: Còn tồn đọng {total_issues} lỗi cần xử lý!")
        sys.exit(1)
    print("================================================================================")

if __name__ == "__main__":
    main()
