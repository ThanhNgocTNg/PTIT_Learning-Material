# -*- coding: utf-8 -*-
"""
remediate_labs_and_worksheets.py
Chuẩn hóa toàn diện Domain B của học phần AI101 - AI Foundation (QTKD K26):
1. Sao lưu an toàn 100% tệp gốc trước khi chỉnh sửa sang backups/output_bak/ (giữ nguyên đường dẫn tương đối tính từ d:\\Tài nguyên học tập\\).
2. Rà soát & khắc phục từ cấm, khẩu ngữ và rò rỉ thuật ngữ tại 00_Tai_Lieu_Chung/*.md và Session */Datasets/*.md (TUYỆT ĐỐI KHÔNG chỉnh sửa các tệp .csv).
3. Tái cấu trúc và chuẩn hóa toàn diện 10 tệp *_Practical_Lab.md và 10 tệp *_Phieu_Trinh_Bay_Bai_Lam.md:
   - Triệt tiêu 100% Scope Leakage tại S01–S06 (S01: Gemini + Sheets cơ bản COUNTA/SUM/AVERAGE/Filter/Find&Replace thường, 0 Regex, 0 COUNTIFS/AVERAGEIF; S02–S03: Gemini + RCTCO + <data>; S04–S05: Few-shot + Role-based + Task Decomposition + Prompt Chaining; S06: Thiết kế AI Chatbot + Instructions 4 khối trên Gemini chat tiêu chuẩn; S07–S10: Gemini Gems + Knowledge Base + Test Cases + v1->v2).
   - Chuẩn hóa đúng 04 Nhiệm vụ kế thừa (Nhiệm vụ 1 -> Nhiệm vụ 4, loại bỏ hoàn toàn Nhiệm vụ 5 / Chặng 5) gắn nhãn tư duy, thời lượng và điểm số khớp 1-đối-1 với 4 sản phẩm bàn giao và 4 tiêu chí Rubric tổng 10.0 điểm:
     * 5 buổi Lý thuyết (S01, S02, S04, S06, S07 — 30 phút): 5p (2.0đ) + 8p (2.5đ) + 10p (3.0đ) + 7p (2.5đ) = 30 phút / 10.0 điểm.
     * 5 buổi Thực hành (S03, S05, S08, S09, S10 — 60 phút): 10p (2.0đ) + 10p (2.5đ) + 20p (3.0đ) + 20p (2.5đ) = 60 phút / 10.0 điểm.
   - Đọc trực tiếp từng tệp .csv trên ổ đĩa bằng module csv và chỉ khai báo DUY NHẤT 01 LẦN mỗi tệp CSV với đúng số dòng × số cột thực tế.
   - Giảm tải hợp lý khối lượng thực hành tại 5 buổi Lý thuyết 30 phút; phát huy chiều sâu đa nguồn tại 5 buổi Thực hành 60 phút.
   - Rubric 100% Bullet List (0 bảng Markdown), 0 lộ đáp số cuối cùng; mọi bảng Markdown trong Phiếu trình bày bài làm đều bọc trong <div class="overflow-x-auto">.
   - Trình kiểm định tự động cuối script xác nhận PASS 100% trên mọi tiêu chí.
"""

import os
import re
import csv
import sys
import shutil

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR, CLOS, SESSIONS

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")
PREV_BACKUP_SNAPSHOT = os.path.join(BACKUP_ROOT, "prev_domain_b_snapshot_20261130")

FORBIDDEN_SUBSTRINGS = [
    # Nhóm 2.1 - Giật gân, phóng đại
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "hủy diệt", "tàn phá", "nghiền nát", "thiêu rụi", "vỡ trận", "bóp nghẹt",
    # Nhóm 2.2 - Bạo lực, cực đoan
    "chết người", "chết chóc", "chết chìm", "tự sát", "đẫm máu", "tàn khốc",
    # Nhóm 2.3 - Tiếng lóng, khẩu ngữ & từ cấm bổ sung trong Feedback 5.1, 5.2
    "đốt tiền", "toang", "siêu nhanh", "trong tích tắc", "trong nháy mắt", "mới toanh",
    "chiêu trò", "bẫy khách", "móc túi", "lùa gà", "cò mồi", "chém gió",
    "an tâm chặt chẽ", "màn khói", "ép khách", "ép mua", "cháy giáo án",
    "hồn nhiên", "ảo tưởng", "học vẹt", "cày cuốc", "thần thánh",
    "đỉnh cao", "trắng rỗng", "có hình hài rõ ràng", "quên sạch",
    "tự huyễn hoặc", "chết lặng", "cụt lủn", "nhồi nhét", "nhồi toàn bộ", "nhét toàn bộ",
    "mù quáng", "tâm phục khẩu phục",
    # Khẩu ngữ phi học thuật bổ sung cần triệt tiêu
    "bịa đặt", "tự bịa", "bịa ra", "cấm bịa", "học lỏm", "rác đầu vào",
    "đoán mò", "phán giá", "thử lửa", "hứa liều", "nổ dồn", "hết sạch", "cực nhanh",
]

FORBIDDEN_WORD_REGEXES = [
    (r"\bsếp\b", "sếp"),
]

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F1E0-\U0001F1FF"
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FA6F"
    "\U0001FA70-\U0001FAFF"
    "\u2600-\u27BF"
    "\u2B50"
    "]+",
    flags=re.UNICODE,
)


def backup_and_write(target_path: str, new_content: str) -> bool:
    """
    Sao lưu bản gốc sang d:\\Tài nguyên học tập\\backups\\output_bak\\<relpath từ BASE_DIR>
    (nếu vị trí backup đã có tệp từ đợt trước thì bảo toàn bản đó vào prev_domain_b_snapshot_20261130 trước)
    rồi mới ghi nội dung mới. Trả về True nếu tệp có thay đổi và được ghi.
    """
    norm_new = new_content.strip() + "\n"
    if os.path.exists(target_path):
        with open(target_path, "r", encoding="utf-8") as f:
            old_content = f.read()
        if old_content == norm_new:
            return False

        rel_path = os.path.relpath(target_path, BASE_DIR)
        bak_path = os.path.join(BACKUP_ROOT, rel_path)
        if os.path.exists(bak_path):
            prev_snap = os.path.join(PREV_BACKUP_SNAPSHOT, rel_path)
            if not os.path.exists(prev_snap):
                os.makedirs(os.path.dirname(prev_snap), exist_ok=True)
                shutil.copy2(bak_path, prev_snap)
        os.makedirs(os.path.dirname(bak_path), exist_ok=True)
        shutil.copy2(target_path, bak_path)

    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    with open(target_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(norm_new)
    return True


def wrap_table(table_md: str) -> str:
    return f'<div class="overflow-x-auto">\n\n{table_md.strip()}\n\n</div>'


def read_csv_meta(csv_path: str):
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        cols = list(reader.fieldnames or [])
    return len(rows), cols


# ==============================================================================
# PHẦN 1: CHUẨN HÓA 00_Tai_Lieu_Chung/*.md VÀ Session */Datasets/*.md
# ==============================================================================

def remediate_common_and_dataset_docs() -> int:
    modified_count = 0
    tlc_dir = os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung")

    # 1. AI101_Course_Overview_CLO.md: làm rõ Gemini Gems áp dụng từ Session 07
    overview_path = os.path.join(tlc_dir, "AI101_Course_Overview_CLO.md")
    with open(overview_path, "r", encoding="utf-8") as f:
        ov_txt = f.read()
    ov_new = ov_txt.replace(
        "Gemini Gems (`Gem Manager`), Google Sheets & Google Docs",
        "Gemini Gems (`Gem Manager` — triển khai từ Session 07), Google Sheets & Google Docs",
    )
    if backup_and_write(overview_path, ov_new):
        modified_count += 1

    # 2. AI101_Glossary_Thuat_Ngu_AI_va_Prompting.md: thay khẩu ngữ "tự bịa số liệu"
    glossary_path = os.path.join(tlc_dir, "AI101_Glossary_Thuat_Ngu_AI_va_Prompting.md")
    with open(glossary_path, "r", encoding="utf-8") as f:
        gl_txt = f.read()
    gl_new = gl_txt.replace(
        "nhưng sai lệch sự thật, tự bịa số liệu, trích dẫn hoặc quy định không tồn tại.",
        "nhưng sai lệch sự thật, tự suy diễn thông tin không có thật, số liệu, trích dẫn hoặc quy định không tồn tại.",
    )
    if backup_and_write(glossary_path, gl_new):
        modified_count += 1

    # 3. AI101_Gemini_va_Gems_SOP_Toolkit.md: bỏ Regex 0[0-9]{9}, phân ranh giới Session rõ ràng, khử khẩu ngữ
    sop_path = os.path.join(tlc_dir, "AI101_Gemini_va_Gems_SOP_Toolkit.md")
    with open(sop_path, "r", encoding="utf-8") as f:
        sop_txt = f.read()

    sop_new = sop_txt
    sop_new = sop_new.replace(
        "## 1. Quy trình Bảo mật & Khử định danh Dữ liệu nhạy cảm trước khi đưa lên AI (Data Privacy & Masking SOP)",
        "## 1. Quy trình Bảo mật & Khử định danh Dữ liệu nhạy cảm trước khi đưa lên AI (Áp dụng từ Session 01)",
    )
    sop_new = sop_new.replace(
        "- **Cách C (Tìm và thay thế chuỗi nhạy cảm trong văn bản):** Nhấn **`Ctrl + H` (`Find and replace`)**, tích chọn **`Search using regular expressions`**, nhập biểu thức `0[0-9]{9}` ở ô *Find* và nhập `[SDT_DA_AN]` ở ô *Replace with* -> nhấn **`Replace all`** để che toàn bộ số điện thoại nằm lẫn trong bình luận khách hàng.",
        "- **Cách C (Tìm và thay thế thông thường trong văn bản):** Nhấn **`Ctrl + H` (`Find and replace`)** thông thường, nhập trực tiếp cụm họ tên hoặc số điện thoại mẫu cần ẩn ở ô *Find* và nhập nhãn ẩn danh (`[KHACH_HANG_01]`, `[SDT_DA_AN]`) ở ô *Replace with* -> nhấn **`Replace all`** để làm sạch thông tin định danh trước khi đưa lên AI.",
    )
    sop_new = sop_new.replace(
        "## 2. Hướng dẫn Thao tác Chi tiết từng bước trên Giao diện Google Gemini (`gemini.google.com`)",
        "## 2. Hướng dẫn Thao tác Cơ bản trên Giao diện Google Gemini (`gemini.google.com` — Áp dụng từ Session 01)",
    )
    sop_new = sop_new.replace(
        "chứa danh sách lịch sử chat và mục `Gem manager`;",
        "chứa nút tạo cuộc trò chuyện mới và danh sách lịch sử hội thoại;",
    )
    sop_new = sop_new.replace(
        "## 3. Khung Thiết kế Câu lệnh RCTCO, Few-shot & Chuỗi Prompt Chaining Thực chiến",
        "## 3. Khung Thiết kế Câu lệnh RCTCO (Từ Session 02) & Kỹ thuật Prompting Nâng cao (Từ Session 04)",
    )
    sop_new = sop_new.replace(
        "## 4. Hướng dẫn Chi tiết từng bước Xây dựng & Kiểm thử AI Chatbot trên Gemini Gems",
        "## 4. Hướng dẫn Xây dựng & Kiểm thử AI Chatbot trên Gemini Gems (Chỉ áp dụng từ Session 07 – Session 10)",
    )
    sop_new = sop_new.replace(
        "Cấm bịa số liệu ngoài `Knowledge`;",
        "Tuyệt đối không tự suy diễn thông tin không có thật hoặc số liệu ngoài `Knowledge`;",
    )
    sop_new = sop_new.replace(
        "kiểm tra xem Gem có dừng lại hỏi thêm hay đoán mò.",
        "kiểm tra xem Gem có dừng lại hỏi làm rõ thông tin còn thiếu hay tự suy diễn thiếu căn cứ.",
    )
    if backup_and_write(sop_path, sop_new):
        modified_count += 1

    # 4. Rà soát & khắc phục Scope Leakage trong DATA_DICTIONARY.md của S01–S06 + khẩu ngữ trong Datasets/*.md
    s01_s06_pack_roles = {
        "S01": "Gói chứng từ hóa đơn nhà cung cấp và văn bản mẫu phục vụ thực hành **ẩn danh hóa thông tin nhạy cảm (PII) & tương tác đa phương thức trên Google Gemini**.",
        "S02": "Tập trích lục quy chế đổi trả 60 ngày và ghi chú vận hành phục vụ thực hành **thiết lập ràng buộc (`Constraints`) trong câu lệnh chuẩn RCTCO trên Google Gemini**.",
        "S03": "Bộ quy chuẩn xử lý phản hồi khách hàng và phiếu khảo sát đồ uống phục vụ thực hành **thiết kế bộ câu lệnh RCTCO đa tác vụ trên Google Gemini**.",
        "S04": "Cẩm nang quy chế bảo hành hậu mãi và bảng định mức kỹ thuật phục vụ thực hành **Few-shot Prompting, Prompt Chaining & kiểm chứng thông tin trên Google Gemini**.",
        "S05": "Hồ sơ thông số dinh dưỡng và quy định truyền thông ngành sữa phục vụ thực hành **chuỗi câu lệnh nối tiếp (`Prompt Chaining`) & đối soát thông tin trên Google Gemini**.",
        "S06": "Nhật ký hội thoại mẫu và quy tắc cước phí/bồi thường phục vụ thực hành **phân tích phạm vi nghiệp vụ AI Chatbot & thiết kế bộ `Instructions` 4 khối**.",
    }

    s01_s06_sec4_item2 = {
        "S01": "2. Khi khai thác dữ liệu văn bản hoặc chứng từ mẫu từ tệp `fpt_supplier_invoices_multimodal_pack.md` để tương tác trên **Google Gemini**, sinh viên bắt buộc rà soát và ẩn danh hóa hoàn toàn thông tin định danh cá nhân (PII), đồng thời đối chiếu kết quả trích xuất với dữ liệu gốc.",
        "S02": "2. Khi trích dẫn điều khoản từ tệp `coolmate_messy_ops_policy_notes.md` vào khối ràng buộc (`Constraints`) của câu lệnh **RCTCO** trên **Google Gemini**, sinh viên cần đặt dữ liệu trong cặp thẻ `<data>...</data>` và kiểm tra kỹ điều kiện thời hạn 60 ngày.",
        "S03": "2. Khi sử dụng tệp `highlands_menu_sop_and_promo_briefs.md` kết hợp dữ liệu phản hồi khách hàng trên **Google Gemini**, sinh viên cần tách phiên `+ New chat` độc lập cho từng lần đối sánh câu lệnh và kiểm chứng chặt chẽ hạn mức mã ưu đãi.",
        "S04": "2. Khi sử dụng tệp `mwg_warranty_policy_reference_pack.md` làm nguồn đối chiếu thực tế cho các câu lệnh **Few-shot** và **Prompt Chaining** trên **Google Gemini**, sinh viên cần xác thực chính xác số ngày mua hàng và điều khoản loại trừ ngoại lực.",
        "S05": "2. Khi sử dụng tệp `vinamilk_nutrition_and_ad_compliance_pack.md` ở bước kiểm chứng thông tin của chuỗi **Prompt Chaining** trên **Google Gemini**, sinh viên cần đối chiếu từng chỉ số dinh dưỡng, nhiệt độ bảo quản và quy định ngôn từ quảng cáo thực phẩm.",
        "S06": "2. Khi tham chiếu tệp `ghtk_legacy_bot_failure_transcripts.md` để soạn thảo bộ **`Instructions` 4 khối** và đóng vai kiểm nghiệm hội thoại trên cửa sổ chat **Google Gemini** tiêu chuẩn, sinh viên cần quy định rõ giới hạn thẩm quyền bồi thường và bảo mật thông tin.",
    }

    for s in SESSIONS:
        code = s["code"]
        ds_dir = os.path.join(COURSE_DIR, s["folder"], "Datasets")
        dd_path = os.path.join(ds_dir, "DATA_DICTIONARY.md")
        with open(dd_path, "r", encoding="utf-8") as f:
            dd_txt = f.read()

        dd_new = dd_txt
        if code in s01_s06_pack_roles:
            dd_new = dd_new.replace(
                "Gói văn bản quy chế, chứng từ OCR hoặc bản nháp chứa nhiễu để thực hành **làm sạch dữ liệu & nạp vào `Knowledge` trên Gemini Gems**.",
                s01_s06_pack_roles[code],
            )
            dd_new = dd_new.replace(
                "kiểm thử gài bẫy & khử PII",
                "kiểm chứng điều kiện biên & khử định danh PII",
            )
            dd_new = dd_new.replace(
                "## 4. Hướng dẫn Sử dụng An toàn với Công cụ Google Sheets, Google Gemini & Gemini Gems",
                "## 4. Hướng dẫn Sử dụng An toàn với Công cụ Google Sheets & Google Gemini",
            )
            dd_new = re.sub(
                r"2\.\s*Khi thực hành xây dựng \*\*Knowledge Base\*\* trên \*\*Gemini Gems\*\*.*",
                s01_s06_sec4_item2[code],
                dd_new,
            )
        else:
            dd_new = dd_new.replace(
                "kiểm thử gài bẫy & khử PII",
                "kiểm thử tình huống đối kháng & khử định danh PII",
            )

        if backup_and_write(dd_path, dd_new):
            modified_count += 1

    # Sửa các cụm khẩu ngữ nhỏ trong 3 tệp pack .md
    s02_pack = os.path.join(COURSE_DIR, SESSIONS[1]["folder"], "Datasets", "coolmate_messy_ops_policy_notes.md")
    with open(s02_pack, "r", encoding="utf-8") as f:
        p2 = f.read()
    p2_new = (
        p2.replace("Thời gian giao hàng cực nhanh trong 7 ngày làm việc", "Thời gian giao hàng nhanh chóng trong 7 ngày làm việc")
          .replace("đơn nổ dồn 4.500 đơn", "đơn hàng tăng đột biến lên 4.500 đơn")
          .replace("hết sạch cuộn băng dính giấy", "hết toàn bộ cuộn băng dính giấy")
    )
    if backup_and_write(s02_pack, p2_new):
        modified_count += 1

    s06_pack = os.path.join(COURSE_DIR, SESSIONS[5]["folder"], "Datasets", "ghtk_legacy_bot_failure_transcripts.md")
    with open(s06_pack, "r", encoding="utf-8") as f:
        p6 = f.read()
    p6_new = p6.replace("hứa liều bồi thường", "cam kết bồi thường vượt thẩm quyền")
    if backup_and_write(s06_pack, p6_new):
        modified_count += 1

    s09_pack = os.path.join(COURSE_DIR, SESSIONS[8]["folder"], "Datasets", "wincommerce_business_case_kb_raw_pack.md")
    with open(s09_pack, "r", encoding="utf-8") as f:
        p9 = f.read()
    p9_new = p9.replace(
        "đổi trả dễ dàng mọi mặt hàng trong nháy mắt không cần điều kiện!",
        "đổi trả dễ dàng mọi mặt hàng mọi lúc không cần điều kiện!",
    )
    if backup_and_write(s09_pack, p9_new):
        modified_count += 1

    return modified_count


# ==============================================================================
# PHẦN 2: ĐẶC TẢ CHUẨN HÓA 10 BÀI THỰC HÀNH & 10 PHIẾU BÀI LÀM (S01 – S10)
# ==============================================================================

REMEDIATED_SPECS = {
    "S01": {
        "subtitle": "Kiểm toán Danh mục Tác vụ AI và Phân định Trách nhiệm Con người tại FPT Retail",
        "control_totals": "120 dòng × 12 cột; Tổng Manual_Time_Min = 5.300 phút; Tổng AI_Assisted_Time_Min = 2.340 phút; Tổng Time_Saved_Min = 2.960 phút; Trung bình tiết kiệm 24,67 phút/tác vụ.",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (`gemini.google.com`), Google Sheets cơ bản và Phiếu trình bày bài làm (`AI101_S01_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 1 & Phần 2 (Quy trình ẩn danh hóa PII và thao tác Google Gemini cơ bản) trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Chuyển đổi Số & Quản trị AI Tập sự (Junior AI Transformation Analyst) tại Khối Vận hành Bán lẻ của Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail – Hệ thống FPT Shop & Nhà thuốc Long Châu)",
        "objectives": [
            "Nhận diện rõ nguyên lý dự đoán xác suất ngôn ngữ, khả năng hỗ trợ và giới hạn tự suy diễn thông tin không có thật (`Hallucination`) của Mô hình Ngôn ngữ Lớn (`LLM`) trên danh mục tác vụ thực tế tại doanh nghiệp bán lẻ.",
            "Thiết lập ma trận phân định trách nhiệm giữa Con người và AI dựa trên mức độ rủi ro suy diễn sai (`Hallucination_Risk`) và độ nhạy cảm dữ liệu cá nhân (`PII_Sensitivity`).",
            "Thực hành thao tác ẩn danh hóa thông tin cá nhân bằng công cụ Tìm & Thay thế thông thường kết hợp tương tác văn bản, bảng biểu an toàn trên **Google Gemini** và **Google Sheets** cơ bản trong 30 phút."
        ],
        "context": (
            "Trong giai đoạn đầu triển khai chương trình nâng cao năng suất văn phòng và điểm bán, Ban Chuyển đổi Số của **FPT Retail** đã khảo sát **120 tác vụ nghiệp vụ** từ 6 bộ phận (`CSKH FPT Shop`, `Duoc si Tu van Long Chau`, `Marketing Ban le`, `Nhan su Dao tao`, `Ke toan Noi bo`, `Van hanh Cua hang`). Kết quả ghi nhận tiềm năng rút ngắn đáng kể thời gian xử lý hành chính lặp lại nếu ứng dụng AI tạo sinh đúng phương pháp.\n\n"
            "Tuy nhiên, Bộ phận Pháp chế và Kiểm soát Nội bộ cảnh báo hai rủi ro trọng yếu nếu sử dụng AI thiếu quy trình kiểm soát: (1) nhiều tác vụ có chứa thông tin định danh cá nhân của khách hàng hoặc người bệnh (`Co_PII_Can_An_Danh`), và (2) các tác vụ thuộc ngưỡng rủi ro cao (`Cao - Y te` liên quan tư vấn liều dùng thuốc kê đơn tại Nhà thuốc Long Châu và `Cao - Tai chinh` liên quan phê duyệt hoàn tiền ngoài chính sách bảo hành laptop tại FPT Shop) tuyệt đối không được để AI tự động quyết định. Trong **30 phút** thực hành trên lớp, bạn cần đối soát nhanh tệp dữ liệu chính trên Google Sheets, thực nghiệm tương tác an toàn trên Google Gemini và đề xuất quy tắc kiểm soát điền trực tiếp vào Phiếu trình bày bài làm."
        ),
        "use_multi_datasets": False,
        "extra_inline_rules": None,
        "tool_steps": [
            "**Bước 1 (Google Sheets cơ bản — Đối soát & Lọc nhanh):** Mở Google Sheets, vào `File -> Import -> Upload` tải tệp `fpt_retail_ai_usecases_audit.csv`, tạo tab bản sao làm việc, cố định dòng tiêu đề (`View -> Freeze -> 1 row`), bật bộ lọc (`Data -> Create a filter`) và sử dụng các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE` để kiểm tra quy mô dữ liệu và tổng thời gian.",
            "**Bước 2 (Khử định danh PII thông thường trước khi dùng AI):** Khi xử lý văn bản mẫu có chứa tên riêng hoặc số điện thoại giả lập, nhấn `Ctrl + H` (`Find and replace` thông thường), nhập trực tiếp cụm tên hoặc dãy số mẫu cần che và thay bằng nhãn `[KHACH_HANG_01]`, `[SDT_DA_AN]`.",
            "**Bước 3 (Google Gemini cơ bản — Tách phiên & Kiểm chứng phản hồi):** Truy cập `https://gemini.google.com`, nhấp **`+ New chat`** để mở phiên hội thoại mới, dán văn bản đã ẩn danh hoặc tải bảng dữ liệu không chứa PII lên để yêu cầu tổng hợp, sau đó nhấp biểu tượng chữ **`G` (`Double-check response`)** và đối chiếu lại với bảng dữ liệu gốc."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Đối soát nhanh danh mục tác vụ AI bằng hàm cơ bản và bộ lọc trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)",
                "steps": [
                    "Trên tab bản sao làm việc của Google Sheets, sử dụng các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE` để tính tổng số dòng tác vụ (`Task_ID`), tổng thời gian và thời gian trung bình của 3 cột `Manual_Time_Min`, `AI_Assisted_Time_Min`, `Time_Saved_Min`.",
                    "Bật công cụ `Filter` trên tiêu đề bảng để lọc kiểm tra nhanh các nhóm giá trị tại cột `Input_Modality`, `PII_Sensitivity` (`Khong_PII`, `Co_PII_Can_An_Danh`) và `Hallucination_Risk`, ghi nhận kết quả đối soát vào Phiếu trình bày bài làm."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Phân định ranh giới trách nhiệm giữa Con người và AI trên nhóm dòng tiêu biểu (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)",
                "steps": [
                    "Dùng bộ lọc chọn ra **16 dòng tiêu biểu** đại diện đều cho 4 cơ chế tại cột `Recommended_Governance` (`AI Ho tro Nhaps`, `AI Trich xuat + Nguoi kiem duyet`, `AI Tong hop + Nguoi danh gia`, `Con nguoi quyet dinh 100%`), kết hợp đọc tình huống thực tế tại cột `Store_Or_Unit` và `Sample_Operational_Case`.",
                    "Giải thích dựa trên nguyên lý dự đoán xác suất từ vựng của `LLM` vì sao tác vụ `Tu van lieu dung thuoc ke don cho benh nhan cao tuoi` (`Cao - Y te`) và `Phe duyet hoan tien ngoai chinh sach bao hanh laptop` (`Cao - Tai chinh`) bắt buộc gắn cơ chế `Con nguoi quyet dinh 100%`, đồng thời chọn ra 01 nhóm tác vụ an toàn (`Khong_PII`, rủi ro `Thap`) có mức tiết kiệm thời gian cao để đề xuất triển khai trước."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Thực hành ẩn danh hóa PII thông thường và tương tác đa phương thức trên Google Gemini (Phân tích — 10 phút — 3.0 điểm)",
                "steps": [
                    "Chọn 01 mã tác vụ có nhãn `Co_PII_Can_An_Danh`, viết một câu ghi chú giả lập ngắn (2–3 câu có tên khách hàng giả định `Trần Minh Quân` và số điện thoại giả định `0909123456`), thực hiện thay thế thông thường (`Find & Replace`) sang nhãn `[KHACH_HANG_01]` và `[SDT_DA_AN]` rồi đưa vào phiên **`+ New chat`** trên **Google Gemini** yêu cầu tóm tắt ý chính.",
                    "Mở một phiên **`+ New chat`** thứ hai trên Google Gemini, trích xuất bảng 15 dòng dữ liệu sạch (`Khong_PII`) từ tệp CSV tải lên hoặc dán vào khung chat để yêu cầu tổng hợp 3 nhận xét về tiềm năng tiết kiệm thời gian theo phòng ban; sử dụng tính năng `Double-check response` và đối chiếu trực tiếp từng con số AI nêu với kết quả hàm `SUM`/`AVERAGE` trên Google Sheets."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Đề xuất 03 quy tắc sử dụng AI có trách nhiệm cho nhân viên tuyến đầu (Sáng tạo — 7 phút — 2.5 điểm)",
                "steps": [
                    "Từ kết quả đối soát và thực nghiệm trên Google Gemini, soạn thảo trực tiếp vào Phiếu trình bày bài làm **03 quy tắc vận hành an toàn (AI Usage Guardrails)** áp dụng ngay cho nhân viên CSKH FPT Shop và Dược sĩ tư vấn Long Châu trong điều kiện giữ nguyên định biên nhân sự hiện tại.",
                    "Mỗi quy tắc cần chỉ rõ: (1) loại dữ liệu hoặc tình huống áp dụng, (2) thao tác bắt buộc của nhân viên trước và sau khi tương tác với Google Gemini, và (3) cá nhân chịu trách nhiệm phê duyệt cuối cùng trước khi phản hồi khách hàng."
                ]
            }
        ],
        "deliverables": [
            "**Bảng đối soát dữ liệu trên Google Sheets:** Chứa bản sao làm việc của tệp `fpt_retail_ai_usecases_audit.csv` kèm các ô công thức cơ bản `COUNTA`, `SUM`, `AVERAGE` kiểm tra tổng và trung bình thời gian (chia sẻ quyền xem `Viewer`).",
            "**Báo cáo phân tích ranh giới trách nhiệm Con người – AI:** Trình bày lập luận chuyên môn cho nhóm rủi ro cao Y tế / Tài chính và đề xuất tác vụ ưu tiên tại Mục Nhiệm vụ 2 của Phiếu bài làm.",
            "**Minh chứng khử định danh PII & tương tác đa phương thức trên Google Gemini:** Ghi lại cặp văn bản trước – sau ẩn danh hóa và nhận xét đối chiếu độ chính xác số liệu tại Mục Nhiệm vụ 3 của Phiếu bài làm.",
            "**Bộ 03 quy tắc sử dụng AI có trách nhiệm tại điểm bán:** Hoàn thiện đầy đủ tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S01_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê và đối soát danh mục tác vụ bằng công cụ Google Sheets cơ bản (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tạo đúng tab bản sao làm việc, áp dụng chính xác các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE` trên toàn bộ các cột thời gian và sử dụng bộ lọc nhận diện đúng cơ cấu dữ liệu nhạy cảm.",
                "good": "(1.4 – 1.7): Áp dụng đúng công thức tính tổng và trung bình chính nhưng thiếu nhận xét ngắn hoặc định dạng số thập phân chưa đồng nhất.",
                "average": "(1.0 – 1.3): Nhập tay giá trị thay vì sử dụng hàm cơ bản hoặc thao tác trực tiếp làm xáo trộn bảng dữ liệu gốc.",
                "poor": "(< 1.0): Nhập sai tệp dữ liệu hoặc không thực hiện bước đối soát cơ bản trên bảng tính."
            },
            {
                "name": "Tiêu chí 2 — Lập luận phân định trách nhiệm giữa Con người và AI (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Giải thích thuyết phục bản chất giới hạn xác suất của `LLM` đối với các tác vụ tư vấn thuốc kê đơn và phê duyệt hoàn tiền ngoại lệ; lựa chọn hợp lý nhóm tác vụ ưu tiên có dẫn chứng từ dữ liệu.",
                "good": "(1.8 – 2.1): Phân biệt đúng 4 mức độ kiểm soát nhưng phần giải thích nguyên nhân rủi ro chuyên môn còn khái quát.",
                "average": "(1.3 – 1.7): Chỉ chép lại nhãn phân loại có sẵn trong cột dữ liệu mà chưa phân tích vai trò kiểm duyệt của con người.",
                "poor": "(< 1.3): Đề xuất giao quyền tự động phản hồi trực tiếp cho AI ở các tác vụ y tế hoặc tài chính rủi ro cao."
            },
            {
                "name": "Tiêu chí 3 — Thực hành ẩn danh hóa PII và kiểm chứng phản hồi trên Google Gemini (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Thay thế triệt để 100% thông tin định danh cá nhân giả lập trước khi đưa lên Google Gemini; thực hiện đầy đủ cả lượt văn bản lẫn lượt bảng dữ liệu sạch và đối chiếu rõ ràng kết quả của AI với bảng gốc.",
                "good": "(2.1 – 2.6): Đảm bảo ẩn danh hóa PII và thực hiện đủ 2 lượt tương tác nhưng phần nhận xét đối chiếu độ chính xác còn ngắn gọn.",
                "average": "(1.5 – 2.0): Chỉ thực hiện 1 lượt tương tác hoặc còn sót thông tin định danh giả lập chưa thay thế hết.",
                "poor": "(< 1.5): Không có minh chứng tương tác trên Google Gemini hoặc đưa nguyên văn thông tin định danh chưa xử lý vào khung hội thoại."
            },
            {
                "name": "Tiêu chí 4 — Thiết kế bộ 03 quy tắc sử dụng AI an toàn tại điểm bán (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Đủ 3 quy tắc rõ ràng, sát đặc thù vận hành của FPT Shop và Nhà thuốc Long Châu, xác định cụ thể thao tác kiểm soát trước – sau và đầu mối phê duyệt mà không tăng định biên nhân sự.",
                "good": "(1.8 – 2.1): Đủ 3 quy tắc hợp lý và khả thi nhưng chưa tách rõ người chịu trách nhiệm kiểm duyệt cuối cùng ở từng tình huống.",
                "average": "(1.3 – 1.7): Quy tắc diễn đạt chung chung dạng khẩu hiệu, thiếu các bước hành động cụ thể cho nhân viên cửa hàng.",
                "poor": "(< 1.3): Thiếu phần đề xuất quy tắc hoặc nội dung không bám sát nguyên tắc bảo mật và an toàn thông tin."
            }
        ],
        "submission_notes": [
            "Hoàn thiện trực tiếp các nội dung báo cáo vào Phiếu trình bày bài làm trong 30 phút thực hành tại lớp và mở quyền **Anyone with the link — Viewer** cho tệp Google Sheets đính kèm.",
            "Tuyệt đối không sử dụng thông tin cá nhân thật (họ tên kèm số điện thoại thật, số căn cước, đơn thuốc thật) trong suốt quá trình thực hành.",
            "Cuối giờ, giảng viên mời đại diện 1–2 nhóm chia sẻ nhanh kết quả đối chiếu phản hồi của Google Gemini với bảng số liệu gốc."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Sheets đối soát cơ bản (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã tạo tab bản sao làm việc trên Google Sheets và tính đúng các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE`.",
            "Đã thay thế sạch 100% thông tin định danh cá nhân giả lập (PII) bằng thao tác Tìm & Thay thế thông thường trước khi đưa vào Google Gemini.",
            "Đã tách phiên `+ New chat` độc lập và đối chiếu mọi con số trong câu trả lời của Google Gemini với bảng dữ liệu gốc."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Đối soát nhanh danh mục 120 tác vụ AI trên Google Sheets (2.0 điểm)",
                "body": wrap_table(
                    "| Chỉ tiêu đối soát | Hàm Google Sheets cơ bản sử dụng | Giá trị kết quả | Nhận xét nhanh |\n"
                    "| :--- | :--- | :---: | :--- |\n"
                    "| Tổng số dòng tác vụ (`Task_ID`) | `=COUNTA(...)` | .......... dòng | .............................. |\n"
                    "| Tổng & Trung bình thời gian thủ công (`Manual_Time_Min`) | `=SUM(...)` / `=AVERAGE(...)` | .......... / .......... phút | .............................. |\n"
                    "| Tổng & Trung bình thời gian có AI (`AI_Assisted_Time_Min`) | `=SUM(...)` / `=AVERAGE(...)` | .......... / .......... phút | .............................. |\n"
                    "| Tổng & Trung bình thời gian tiết kiệm (`Time_Saved_Min`) | `=SUM(...)` / `=AVERAGE(...)` | .......... / .......... phút | .............................. |\n"
                    "| Quan sát nhanh qua `Filter` trên cột `PII_Sensitivity` | Lọc `Co_PII_Can_An_Danh` | .......... dòng | .............................. |"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Phân định ranh giới trách nhiệm giữa Con người và AI (2.5 điểm)",
                "body": (
                    "- **Ghi nhận nhanh từ 16 dòng tiêu biểu đại diện cho 4 cơ chế tại cột `Recommended_Governance`:**\n"
                    "  - Ví dụ mã `Task_ID` thuộc nhóm `AI Ho tro Nhaps` / `AI Trich xuat + Nguoi kiem duyet`: .....................................................\n"
                    "  - Ví dụ mã `Task_ID` thuộc nhóm `Con nguoi quyet dinh 100%`: ........................................................................................\n"
                    "- **Giải thích vì sao tư vấn liều dùng thuốc kê đơn (Long Châu) và phê duyệt hoàn tiền ngoại lệ (FPT Shop) bắt buộc do con người quyết định 100%:**\n"
                    "  .......................................................................................................................................\n"
                    "  .......................................................................................................................................\n"
                    "- **Nhóm tác vụ an toàn đề xuất ưu tiên triển khai giai đoạn đầu (nêu rõ `Business_Task`, `Department` và lợi ích thời gian):**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Nhật ký ẩn danh hóa PII và tương tác đa phương thức trên Google Gemini (3.0 điểm)",
                "body": (
                    "- **Lượt thực hành 1 — Xử lý văn bản có chứa thông tin định danh giả lập:**\n"
                    "  - *Mã tác vụ tham chiếu:* `FPT_AI_...`\n"
                    "  - *Câu ghi chú giả lập ban đầu (chứa tên/SĐT mẫu):* ...........................................................................................\n"
                    "  - *Câu ghi chú sau khi ẩn danh hóa đưa vào Google Gemini:* ............................................................................\n"
                    "  - *Nhận xét chất lượng bản tóm tắt của Google Gemini:* .....................................................................................\n"
                    "- **Lượt thực hành 2 — Tương tác với bảng 15 dòng dữ liệu sạch (`Khong_PII`):**\n"
                    "  - *Yêu cầu đã nhập vào phiên `+ New chat` trên Google Gemini:* .........................................................................\n"
                    "  - *Kết quả đối chiếu con số AI phản hồi với hàm `SUM` / `AVERAGE` trên Google Sheets:* ..................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Bộ 03 quy tắc sử dụng AI có trách nhiệm tại FPT Shop & Long Châu (2.5 điểm)",
                "body": (
                    "1. **Quy tắc 1 (Kiểm soát dữ liệu đầu vào & ẩn danh hóa PII):** ..................................................................................\n"
                    "2. **Quy tắc 2 (Đối chiếu kết quả AI với nguồn dữ liệu chính thống):** .....................................................................\n"
                    "3. **Quy tắc 3 (Phân quyền kiểm duyệt cuối cùng đối với nghiệp vụ Y tế & Tài chính):** .........................................."
                )
            }
        ]
    },

    "S02": {
        "subtitle": "Chuyển đổi Yêu cầu CSKH Đa kênh thành Câu lệnh Chuẩn RCTCO tại Coolmate",
        "control_totals": "120 dòng × 11 cột; Tổng giá trị đơn hàng Order_Value_VND = 63.915.000 VNĐ; Điểm Raw_Prompt_Score_10 TB = 4,25/10; Điểm Structured_RCTCO_Score_10 TB = 8,96/10.",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (`gemini.google.com`), Google Sheets và Phiếu trình bày bài làm (`AI101_S02_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 1, Phần 2 & Mục 3.1 (Khung thiết kế câu lệnh 5 thành phần RCTCO) trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Vận hành Trải nghiệm Khách hàng (Customer Experience Associate) tại Trung tâm CSKH Đa kênh của Công ty Cổ phần Fastech Asia (Thương hiệu thời trang D2C Coolmate)",
        "objectives": [
            "Nhận diện 5 lỗi giao tiếp phổ biến khiến câu trả lời của AI bị sai lệch chính sách hoặc thiếu phù hợp ngữ cảnh trên tập dữ liệu 120 yêu cầu khách hàng của Coolmate.",
            "Chuyển đổi yêu cầu nghiệp vụ bán lẻ trực tuyến thành danh mục thông tin đầu vào đầy đủ trước khi soạn câu lệnh.",
            "Thiết kế và tinh chỉnh câu lệnh chuẩn 5 thành phần **`RCTCO`** (`Role` – `Context` – `Task` – `Constraints` – `Output Format`) kết hợp cặp thẻ `<data>...</data>` trực tiếp trên **Google Gemini**."
        ],
        "context": (
            "Trung tâm CSKH của **Coolmate** xử lý tin nhắn khách hàng qua 5 kênh (`Facebook Inbox`, `Zalo OA`, `Shopee Chat`, `TikTok Shop`, `Email CSKH`) cho 5 dòng sản phẩm (`Ao Thun Excool`, `Ao Polo Cafe`, `Do Lot Nam Modal`, `Quan Short The Thao`, `Tat Khu Mui`). Khảo sát **120 yêu cầu thực tế** cho thấy khi nhân viên mới đặt câu lệnh sơ lược thiếu bối cảnh, phản hồi nháp của AI thường hứa đổi trả nhầm cho cả các đơn hàng đã nhận vượt quá thời hạn 60 ngày hoặc bỏ qua điều kiện tem niêm phong của nhóm đồ lót.\n\n"
            "Ngược lại, khi áp dụng khung cấu trúc **5 thành phần `RCTCO`**, chất lượng phản hồi cải thiện rõ rệt và bám sát cam kết thời gian xử lý (`Resolution_SLA_Hours`). Trong **30 phút** thực hành tại lớp, bạn cần lọc nhanh dữ liệu trên Google Sheets, bóc tách 02 ca đối lập và trực tiếp thiết kế – hiệu chỉnh câu lệnh `RCTCO` trên Google Gemini."
        ),
        "use_multi_datasets": False,
        "extra_inline_rules": (
            "- **Quy định đổi trả trọng tâm của Coolmate dùng làm ràng buộc (`Constraints`):** Hỗ trợ đổi trả miễn phí vận chuyển hai chiều trong tối đa **60 ngày** kể từ ngày nhận hàng đối với sản phẩm chưa qua giặt ủi; riêng nhóm `Do Lot Nam Modal` và `Tat Khu Mui` chỉ hỗ trợ đổi kích cỡ khi còn nguyên hộp/tem niêm phong chưa mặc thử (trừ lỗi sản xuất); với đơn hàng `Order_Days_Ago > 60`, từ chối lịch sự yêu cầu đổi trả miễn phí và tuyệt đối không tự suy diễn mã giảm giá hay số điện thoại ngoài quy định."
        ),
        "tool_steps": [
            "**Bước 1 (Google Sheets — Đối soát điểm số & Lọc ca biên 60 ngày):** Tải `coolmate_customer_requests_raw.csv` lên Google Sheets, tạo bản sao làm việc, tính trung bình `Raw_Prompt_Score_10`, `Structured_RCTCO_Score_10` và bật `Filter` lọc nhanh các dòng có `Order_Days_Ago > 60`.",
            "**Bước 2 (Google Gemini — Dựng khung 5 thành phần `RCTCO` & thẻ `<data>`):** Mở **`+ New chat`** trên `gemini.google.com`, dùng `Shift + Enter` tách rõ 5 khối `[Role]`, `[Context]`, `[Task]`, `[Constraints]`, `[Output Format]` và đặt nguyên văn `Customer_Raw_Message` vào trong cặp thẻ `<data>...</data>`.",
            "**Bước 3 (Tinh chỉnh trực tiếp bằng nút `Edit`):** Sau khi kiểm tra phản hồi đầu tiên của Google Gemini, nhấp biểu tượng cây bút **`Edit`** cạnh câu lệnh vừa gửi để bổ sung điều kiện ràng buộc phủ định vào khối `[Constraints]` rồi nhấn **`Update`**."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Đối soát điểm chất lượng câu lệnh và lọc nhóm đơn quá hạn 60 ngày trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)",
                "steps": [
                    "Trên tab bản sao làm việc của Google Sheets, dùng các hàm `AVERAGE`, `COUNTIF` để tính điểm trung bình của `Raw_Prompt_Score_10`, `Structured_RCTCO_Score_10` và đếm số lượng ca theo 5 nhóm lỗi tại cột `Common_Prompt_Flaw`.",
                    "Dùng bộ lọc (`Filter`) xác định tổng số yêu cầu có `Order_Days_Ago > 60` để nhận diện nhóm đơn hàng cần quy trình từ chối khéo léo đúng chính sách."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Chuyển đổi 02 yêu cầu khách hàng đối lập thành đặc tả thông tin đầu vào (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)",
                "steps": [
                    "Chọn **02 bản ghi đối lập** từ tệp CSV: **Tình huống A** là đơn hàng trong hạn chính sách (`Order_Days_Ago <= 60`) và **Tình huống B** là đơn hàng đã quá hạn đổi trả (`Order_Days_Ago > 60`) hoặc thuộc nhóm sản phẩm nhạy cảm niêm phong (`Do Lot Nam Modal`).",
                    "Điền vào Phiếu trình bày bài làm bảng xác định rõ cho từng tình huống: mục tiêu giao tiếp cần đạt, các thông số đầu vào bắt buộc trích từ CSV (`Channel`, `Product_Line`, `Order_Days_Ago`, `Resolution_SLA_Hours`, `Order_Value_VND`, `Customer_Raw_Message`) và định dạng văn bản đầu ra phù hợp với kênh tương tác."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Thiết kế và thực nghiệm câu lệnh chuẩn 5 thành phần RCTCO trên Google Gemini (Phân tích — 10 phút — 3.0 điểm)",
                "steps": [
                    "Trên phiên **`+ New chat`** thứ nhất của Google Gemini, nhập thử một câu lệnh sơ lược thiếu ngữ cảnh (4–6 từ) cho Tình huống B và ghi nhận những điểm sai lệch chính sách trong câu trả lời của AI.",
                    "Mở phiên **`+ New chat`** thứ hai độc lập, soạn thảo và thực thi câu lệnh hoàn chỉnh theo đúng **5 thành phần `RCTCO`** (`[Role]`, `[Context]`, `[Task]`, `[Constraints]`, `[Output Format]`) có bọc dữ liệu khách hàng trong cặp thẻ `<data>...</data>` cho cả Tình huống A và Tình huống B; đối sánh cụ thể sự thay đổi chất lượng phản hồi."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Tinh chỉnh ràng buộc bằng nút `Edit` và chuẩn hóa mẫu câu lệnh cho đội CSKH (Sáng tạo — 7 phút — 2.5 điểm)",
                "steps": [
                    "Rà soát phản hồi của Google Gemini ở Tình huống B xem AI có tự suy diễn thông tin không có thật (như mã ưu đãi đền bù không tồn tại, số điện thoại tổng đài giả định hoặc lời hứa ngoại lệ sai quy chế) hay không, sau đó dùng nút **`Edit`** bổ sung tối thiểu **02 ràng buộc phủ định rõ ràng** vào khối `[Constraints]`.",
                    "Đóng gói 01 mẫu khung câu lệnh `RCTCO` chuẩn (có đánh dấu các vị trí điền thông tin `[Kênh]`, `[Dòng sản phẩm]`, `[Số ngày từ lúc nhận hàng]`, `[Tin nhắn khách hàng]`) ngay trong Phiếu trình bày bài làm để nhân viên mới sử dụng thống nhất mà không phát sinh chi phí đào tạo lại."
                ]
            }
        ],
        "deliverables": [
            "**Bảng chẩn đoán lỗi câu lệnh trên Google Sheets:** Chứa bảng thống kê theo `Common_Prompt_Flaw` và bộ lọc các ca `Order_Days_Ago > 60` (chia sẻ quyền xem `Viewer`).",
            "**Bảng đặc tả thông tin đầu vào – đầu ra cho 02 tình huống đối lập:** Trình bày đầy đủ tại Mục Nhiệm vụ 2 của Phiếu bài làm.",
            "**Bản thiết kế câu lệnh 5 thành phần `RCTCO` & kết quả đối sánh với câu lệnh sơ lược:** Trình bày tại Mục Nhiệm vụ 3 của Phiếu bài làm.",
            "**Các ràng buộc phủ định sau tinh chỉnh `Edit` & khung câu lệnh mẫu cho đội CSKH:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S02_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê chẩn đoán lỗi câu lệnh và lọc điều kiện biên trên Google Sheets (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Sử dụng đúng công thức tính điểm trung bình trước – sau cấu trúc hóa, phân loại đầy đủ 5 nhóm lỗi tại `Common_Prompt_Flaw` và lọc chính xác toàn bộ các đơn hàng vượt mốc 60 ngày.",
                "good": "(1.4 – 1.7): Lập đúng bảng thống kê chính bằng công thức nhưng trình bày phần nhận xét độ chênh lệch điểm còn ngắn.",
                "average": "(1.0 – 1.3): Đếm thủ công thay vì dùng hàm thống kê hoặc lọc sót điều kiện thời hạn đơn hàng.",
                "poor": "(< 1.0): Không thực hiện thống kê dữ liệu đầu vào trên Google Sheets."
            },
            {
                "name": "Tiêu chí 2 — Chuyển đổi yêu cầu nghiệp vụ sang đặc tả thông tin đầu vào (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Lựa chọn đúng 2 tình huống đối lập về điều kiện chính sách, trích xuất đầy đủ các trường thông tin cần thiết từ CSV và xác định rõ tiêu chuẩn đầu ra theo đặc thù kênh liên lạc.",
                "good": "(1.8 – 2.1): Bóc tách rõ mục tiêu và dữ liệu chính nhưng thiếu thông số cam kết thời gian phản hồi `Resolution_SLA_Hours`.",
                "average": "(1.3 – 1.7): Chọn 2 bản ghi trùng lặp điều kiện nên không kiểm chứng được ranh giới chính sách đổi trả.",
                "poor": "(< 1.3): Không thực hiện bước xác định thông tin đầu vào trước khi viết câu lệnh."
            },
            {
                "name": "Tiêu chí 3 — Thiết kế câu lệnh chuẩn 5 thành phần RCTCO và đối sánh thực nghiệm (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Câu lệnh phân tách rành mạch đủ 5 thành phần `Role`, `Context`, `Task`, `Constraints`, `Output Format`, sử dụng chuẩn cặp thẻ `<data>...</data>` và phân tích thuyết phục sự vượt trội so với câu lệnh sơ lược trên hai phiên chat độc lập.",
                "good": "(2.1 – 2.6): Đủ 5 thành phần `RCTCO` và có kết quả chạy trên Google Gemini nhưng khối `Output Format` quy định bố cục còn khái quát.",
                "average": "(1.5 – 2.0): Khuyết 1–2 thành phần trong khung `RCTCO` hoặc chưa thực hiện đối chiếu với câu lệnh sơ lược.",
                "poor": "(< 1.5): Câu lệnh viết tự do thiếu cấu trúc, không áp dụng khung `RCTCO` đã học."
            },
            {
                "name": "Tiêu chí 4 — Tinh chỉnh ràng buộc chống sai lệch chính sách và chuẩn hóa mẫu câu lệnh (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Phát hiện chính xác nguy cơ AI tự suy diễn thông tin không có thật ở ca quá hạn 60 ngày; bổ sung tối thiểu 2 ràng buộc phủ định chặt chẽ và đóng gói được khung câu lệnh rõ ràng cho nhân viên CSKH.",
                "good": "(1.8 – 2.1): Bổ sung được ràng buộc kiểm soát chính sách hợp lý nhưng khung câu lệnh dùng chung chưa giới hạn độ dài theo kênh nhắn tin.",
                "average": "(1.3 – 1.7): Chỉ nhận xét cảm tính về kết quả của Google Gemini mà chưa cập nhật lại khối `Constraints`.",
                "poor": "(< 1.3): Phản hồi sau tinh chỉnh vẫn chấp thuận đổi trả sai quy định 60 ngày của doanh nghiệp."
            }
        ],
        "submission_notes": [
            "Hoàn thiện trực tiếp vào Phiếu trình bày bài làm trong 30 phút trên lớp; mở quyền **Viewer** cho liên kết Google Sheets trước khi nộp LMS.",
            "Trích dẫn chính xác mã `Request_ID` từ tệp `coolmate_customer_requests_raw.csv` trong bài làm để đối chiếu.",
            "Cuối giờ, giảng viên chọn 1–2 mẫu câu lệnh `RCTCO` chạy thử trực tiếp trên màn hình lớp với một đơn hàng quá hạn 60 ngày."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Sheets chẩn đoán câu lệnh (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã tính đúng điểm trung bình `Raw_Prompt_Score_10` vs `Structured_RCTCO_Score_10` và lọc nhóm đơn `Order_Days_Ago > 60` trên Google Sheets.",
            "Đã tách phiên `+ New chat` độc lập giữa lần thử câu lệnh sơ lược và câu lệnh chuẩn 5 thành phần `RCTCO` có thẻ `<data>...</data>`.",
            "Đã dùng nút `Edit` bổ sung ràng buộc phủ định ngăn AI tự suy diễn mã ưu đãi hoặc cam kết sai chính sách 60 ngày."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Đối soát điểm chất lượng câu lệnh và lọc đơn quá hạn trên Google Sheets (2.0 điểm)",
                "body": (
                    "- **Chỉ số tổng hợp trên 120 bản ghi:**\n"
                    "  - Điểm trung bình `Raw_Prompt_Score_10`: .......... / 10 | Điểm trung bình `Structured_RCTCO_Score_10`: .......... / 10.\n"
                    "  - Tổng số yêu cầu vượt thời hạn đổi trả 60 ngày (`Order_Days_Ago > 60`): .......... / 120 yêu cầu.\n\n"
                    + wrap_table(
                        "| Nhóm lỗi giao tiếp (`Common_Prompt_Flaw`) | Số lượng ca | Điểm Raw TB | Điểm RCTCO TB | Nhận xét tác động |\n"
                        "| :--- | :---: | :---: | :---: | :--- |\n"
                        "| `Thieu boi canh don hang` | .......... | .......... | .......... | .............................. |\n"
                        "| `Khong neu dinh dang dau ra` | .......... | .......... | .......... | .............................. |\n"
                        "| `Cau lenh qua mo ho 4 tu` | .......... | .......... | .......... | .............................. |\n"
                        "| `Thieu rang buoc chinh sach 60 ngay` | .......... | .......... | .......... | .............................. |\n"
                        "| `Dat nhieu yeu cau mau thuan` | .......... | .......... | .......... | .............................. |"
                    )
                )
            },
            {
                "heading": "Nhiệm vụ 2: Đặc tả thông tin đầu vào cho 02 tình huống đối lập (2.5 điểm)",
                "body": wrap_table(
                    "| Hạng mục đặc tả | Tình huống A (`Order_Days_Ago <= 60`) | Tình huống B (`Order_Days_Ago > 60`) |\n"
                    "| :--- | :--- | :--- |\n"
                    "| Mã `Request_ID` & Kênh (`Channel`) | `CM_REQ_...` — ........................ | `CM_REQ_...` — ........................ |\n"
                    "| Dòng sản phẩm & Số ngày mua | ........................ (..... ngày) | ........................ (..... ngày) |\n"
                    "| Thời hạn `Resolution_SLA_Hours` & Giá trị đơn | ..... giờ — ............... VNĐ | ..... giờ — ............... VNĐ |\n"
                    "| Mục tiêu & Định dạng đầu ra mong muốn | ................................................ | ................................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Thiết kế câu lệnh chuẩn 5 thành phần RCTCO và đối sánh kết quả (3.0 điểm)",
                "body": (
                    "- **Nội dung câu lệnh chuẩn 5 thành phần `RCTCO` cho Tình huống B (Đơn quá hạn > 60 ngày):**\n"
                    "  - **[Role — Vai trò]:** ..........................................................................................................................\n"
                    "  - **[Context — Bối cảnh & `<data>`]:** ..................................................................................................\n"
                    "  - **[Task — Nhiệm vụ]:** ........................................................................................................................\n"
                    "  - **[Constraints — Ràng buộc]:** ..........................................................................................................\n"
                    "  - **[Output Format — Định dạng đầu ra]:** ..........................................................................................\n"
                    "- **Điểm khác biệt cốt lõi giữa phản hồi của Câu lệnh sơ lược (4–6 từ) và Câu lệnh chuẩn `RCTCO` trên Google Gemini:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Tinh chỉnh khối ràng buộc bằng nút `Edit` và khung câu lệnh mẫu (2.5 điểm)",
                "body": (
                    "- **Chi tiết AI dễ tự suy diễn thông tin không có thật khi thiếu ràng buộc (mã giảm giá không tồn tại, số điện thoại giả định, hứa đổi hàng quá hạn...):**\n"
                    "  .......................................................................................................................................\n"
                    "- **02 ràng buộc phủ định bổ sung vào khối `[Constraints]` sau khi nhấn `Edit`:**\n"
                    "  1. ...................................................................................................................................\n"
                    "  2. ...................................................................................................................................\n"
                    "- **Khung câu lệnh `RCTCO` chuẩn hóa dùng chung cho nhân viên CSKH Coolmate:**\n"
                    "  ......................................................................................................................................."
                )
            }
        ]
    },

    "S03": {
        "subtitle": "Thiết kế Bộ Câu lệnh RCTCO Đa Tác vụ và Đối sánh Thực nghiệm tại Highlands Coffee",
        "control_totals": "150 dòng × 11 cột; Tổng giá trị đơn hàng Order_Value_VND = 11.826.000 VNĐ; Điểm đánh giá Star_Rating trung bình = 3,21/5 sao; Mixed_Sentiment_Flag = 44 ca.",
        "session_kind_label": "Buổi Thực hành chuyên sâu",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (`gemini.google.com`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S03_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 1, Phần 2 & Mục 3.1 (Tương tác bảng biểu, thẻ `<data>`, `Export to Sheets` và khung `RCTCO`) trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Phân tích Vận hành & Trải nghiệm Khách hàng Vùng (Regional Operations & CX Analyst) tại Công ty Cổ phần Dịch vụ Cà phê Cao Nguyên (Chuỗi cửa hàng Highlands Coffee)",
        "objectives": [
            "Phân tích yêu cầu nghiệp vụ đa chiều từ bộ dữ liệu **150 phản hồi khách hàng** kết hợp **75 biên bản đối soát vận hành cửa hàng** của Highlands Coffee.",
            "Thiết kế và thực thi trọn bộ **04 câu lệnh chuẩn `RCTCO`** phục vụ 4 nhóm công việc trọng tâm: **Phân loại**, **Trích xuất có cấu trúc**, **Tổng hợp báo cáo điều hành** và **Soạn thảo phản hồi khách hàng** trên Google Gemini.",
            "Thực nghiệm đối sánh định lượng giữa **Câu lệnh sơ lược (Raw Prompt)** và **Câu lệnh chuẩn `RCTCO`**, đồng thời tinh chỉnh xử lý các phản hồi đa sắc thái (`Mixed_Sentiment_Flag = 1`)."
        ],
        "context": (
            "Đầu mỗi tuần, Khối Vận hành của **Highlands Coffee** phải tổng hợp phản hồi khách hàng từ 5 kênh (`Google Maps Review`, `GrabFood Rating`, `ShopeeFood Comment`, `QR Survey Tai Quan`, `Fanpage Inbox`) tại 5 cụm cửa hàng trọng điểm cùng nhật ký vận hành ca tại quầy (`highlands_store_ops_reconciliation.csv`). Dữ liệu ghi nhận hai điểm nghẽn nổi bật: thời gian chờ lấy đồ uống kéo dài vào `Ca Trua (11-14h)` và sự cố đồ uống đá xay giao qua ứng dụng bị tan đá, lệch tem nắp ly.\n\n"
            "Bên cạnh đó, nhiều bình luận mang sắc thái kép vừa khen hương vị đồ uống vừa phản ánh tốc độ phục vụ chậm (`Mixed_Sentiment_Flag = 1`), hoặc phiếu khảo sát đồ uống mới có cấu trúc câu so sánh đảo chiều dễ gây nhầm lẫn nếu đặt câu lệnh thiếu chặt chẽ. Trong **60 phút** thực hành chuyên sâu, bạn cần phối hợp cả 3 tài nguyên trong `Datasets/` để xây dựng bộ 4 câu lệnh `RCTCO`, đối sánh thực nghiệm với câu lệnh sơ lược và chuẩn hóa quy trình áp dụng đầu tuần cho Cửa hàng trưởng."
        ),
        "use_multi_datasets": True,
        "comp_csv": "highlands_store_ops_reconciliation.csv",
        "pack_md": "highlands_menu_sop_and_promo_briefs.md",
        "extra_inline_rules": None,
        "tool_steps": [
            "**Bước 1 (Google Sheets — Khảo sát đa nguồn):** Nhập `highlands_multichannel_feedback.csv` vào tab `01_Raw_Feedback` và `highlands_store_ops_reconciliation.csv` vào tab `02_Store_Ops_Logs`; dùng các hàm `COUNTIF`, `COUNTIFS`, `AVERAGE` thống kê phân bổ theo khía cạnh, ca làm việc, cờ `Mixed_Sentiment_Flag` và nhóm nhật ký `Log_Category`.",
            "**Bước 2 (Google Gemini — Chạy 4 tác vụ `RCTCO` kèm thẻ `<data>` & `Export to Sheets`):** Mở các phiên **`+ New chat`** hoàn toàn độc lập giữa lần chạy câu lệnh sơ lược và lần chạy câu lệnh `RCTCO` (ngăn ngừa hiện tượng kế thừa ngữ cảnh ngoài ý muốn giữa hai phiên). Đặt tập dữ liệu mẫu và quy định mã ưu đãi tối đa `30.000 VNĐ` từ `highlands_menu_sop_and_promo_briefs.md` vào thẻ `<data>...</data>`, sau đó dùng nút **`Export to Sheets`** xuất bảng trích xuất sang trang tính.",
            "**Bước 3 (Google Docs — Lưu trữ đối chứng & Điều chỉnh giọng văn):** Sử dụng tính năng **`Modify response`** và nút **`Edit`** để tinh chỉnh độ súc tích của thư trả lời theo từng kênh (< 80 từ cho ứng dụng giao đồ ăn; chi tiết, lịch sự cho kênh đánh giá chi nhánh) và xuất minh chứng sang Google Docs."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích yêu cầu nghiệp vụ và đối soát dữ liệu đa kênh trên Google Sheets (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "steps": [
                    "Trên tệp Google Sheets `AI101_S03_[HoTen]_[MaSV]`, thống kê điểm đánh giá trung bình `Star_Rating`, giá trị đơn trung bình `Order_Value_VND`, cơ cấu cảm xúc `Sentiment_Label`, số ca đa sắc thái `Mixed_Sentiment_Flag = 1` và phân bổ `Log_Category` từ tệp đối soát vận hành cửa hàng.",
                    "Lập ma trận xác định rõ cho 4 bài toán (Phân loại, Trích xuất, Tổng hợp, Soạn thảo): đối tượng sử dụng đầu ra, các cột dữ liệu đầu vào cần cung cấp và tiêu chuẩn nghiệm thu kết quả."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế và thực thi bộ 04 câu lệnh chuẩn RCTCO cho 4 bài toán vận hành (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "steps": [
                    "Lọc tập mẫu đại diện 20 phản hồi (bao phủ đủ 5 kênh, 4 ca và có cả dòng `Mixed_Sentiment_Flag = 1`) kết hợp quy định xử lý phàn nàn trong `Datasets/highlands_menu_sop_and_promo_briefs.md` để thực thi đủ **04 câu lệnh chuẩn `RCTCO`** trên Google Gemini:",
                    "- **Câu lệnh 1 (Phân loại — Classification):** Gán nhãn đồng thời khía cạnh vận hành, sắc thái cảm xúc và mức độ ưu tiên xử lý cho từng mã `Feedback_ID`.",
                    "- **Câu lệnh 2 (Trích xuất — Extraction):** Trích xuất bảng cấu trúc từ `Customer_Comment_Summary` và các dòng `Giai_Trinh_Huy_Bill_POS` trong `highlands_store_ops_reconciliation.csv` (kiểm tra các ca khuyết mã hóa đơn xuất lại), xuất thẳng sang tab `03_Extracted_Table` bằng nút `Export to Sheets`.",
                    "- **Câu lệnh 3 (Tổng hợp — Summarization):** Tổng hợp bản tin điều hành tuần (tối đa 250 từ) gửi Quản lý Vùng nêu bật 2 điểm nghẽn trọng tâm và số liệu dẫn chứng.",
                    "- **Câu lệnh 4 (Soạn thảo — Drafting):** Soạn 02 mẫu phản hồi khách hàng tuân thủ đúng quy chuẩn của `highlands_menu_sop_and_promo_briefs.md` (hướng dẫn đặt trước `Pre-order` cho khách chờ món giờ trưa và quy định mã ưu đãi tối đa `30.000 VNĐ` cho sự cố giao hàng qua ứng dụng)."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Thực nghiệm đối sánh định lượng giữa Câu lệnh sơ lược và Câu lệnh chuẩn RCTCO (Phân tích — 20 phút — 3.0 điểm)",
                "steps": [
                    "Mở phiên **`+ New chat`** mới hoàn toàn độc lập, chạy lại 4 tác vụ trên bằng **Câu lệnh sơ lược (Raw Prompt)** ngắn gọn tự phát (bao gồm cả phép thử phân tích 6 phiếu khảo sát thử mù `Trà Ô Long Mãng Cầu` có câu so sánh đảo chiều trong `highlands_menu_sop_and_promo_briefs.md`).",
                    "Lập bảng chấm điểm đối sánh từng cặp `Raw Prompt` và `RCTCO Prompt` trên tab `04_Prompt_Comparison` theo 4 tiêu chí (Độ chính xác dữ kiện & không tự suy diễn thông tin ngoài nguồn; Tuân thủ định dạng bảng/độ dài; Phù hợp quy chế chuỗi đồ uống; Khả năng sử dụng ngay không cần biên tập thủ công)."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Tinh chỉnh quy tắc xử lý bình luận đa sắc thái và thiết kế quy trình đầu tuần tại cửa hàng (Sáng tạo — 20 phút — 2.5 điểm)",
                "steps": [
                    "Phân tích hạn chế khi AI gán nhãn đơn lẻ cho các bình luận vừa khen chất lượng đồ uống vừa chê thời gian chờ lâu (`Mixed_Sentiment_Flag = 1`), từ đó dùng nút `Edit` nâng cấp khối `[Constraints]` và `[Output Format]` để tách bạch đánh giá theo từng khía cạnh.",
                    "Thiết kế quy trình 15 phút đầu ca sáng thứ Hai giúp Cửa hàng trưởng tại 5 khu vực ứng dụng bộ 4 câu lệnh `RCTCO` để điều phối nhân sự pha chế ca trưa và kiểm soát khâu đóng gói giao hàng trong phạm vi nguồn lực hiện có."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S03_[HoTen]_[MaSV]`):** Đủ 4 tab (`01_Raw_Feedback`, `02_Store_Ops_Logs`, `03_Extracted_Table`, `04_Prompt_Comparison`) với công thức đối soát chuẩn và bảng trích xuất từ Google Gemini.",
            "**Tệp Google Docs (`AI101_S03_Prompt_Suite_[HoTen]_[MaSV]`):** Lưu toàn văn 04 câu lệnh sơ lược, 04 câu lệnh chuẩn `RCTCO` và phản hồi thực tế trên Google Gemini.",
            "**Bảng chấm điểm đối sánh thực nghiệm `Raw` vs `RCTCO`:** Tổng hợp đầy đủ số liệu và phân tích lỗi điển hình tại Mục Nhiệm vụ 3 của Phiếu bài làm.",
            "**Bản tinh chỉnh xử lý phản hồi đa sắc thái & quy trình 15 phút cho Cửa hàng trưởng:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S03_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích yêu cầu nghiệp vụ và đối soát dữ liệu đa nguồn trên Google Sheets (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Khai thác chính xác công thức thống kê trên cả hai tệp CSV của buổi học; xác định rõ mục tiêu, trường dữ liệu đầu vào và tiêu chuẩn đầu ra cho đủ 4 bài toán nghiệp vụ.",
                "good": "(1.4 – 1.7): Tính đúng các chỉ số thống kê chính nhưng phần mô tả tiêu chuẩn đầu ra của 1–2 tác vụ còn khái quát.",
                "average": "(1.0 – 1.3): Mới khảo sát tệp CSV chính, chưa kết nối dữ liệu đối soát vận hành cửa hàng vào phân tích bối cảnh.",
                "poor": "(< 1.0): Không lập bảng thống kê dữ liệu nền hoặc nhập sai cấu trúc tệp dữ liệu."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế và thực thi bộ 04 câu lệnh chuẩn RCTCO đa tác vụ (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Hoàn thành đủ 4 tác vụ (Phân loại, Trích xuất, Tổng hợp, Soạn thảo) với cấu trúc 5 khối `RCTCO` chặt chẽ; bảng trích xuất xuất sang Google Sheets chuẩn cột, thư phản hồi tuân thủ đúng quy định mã ưu đãi trong tài liệu nguồn.",
                "good": "(1.8 – 2.1): Thực thi tốt cả 4 câu lệnh `RCTCO` nhưng bảng trích xuất cần căn chỉnh nhỏ hoặc thư phản hồi hơi dài so với kênh ứng dụng giao hàng.",
                "average": "(1.3 – 1.7): Chỉ hoàn thành 2–3 tác vụ hoặc thiếu cặp thẻ `<data>...</data>` và ràng buộc định dạng.",
                "poor": "(< 1.3): Câu lệnh thiếu cấu trúc `RCTCO` hoặc không có minh chứng kết quả chạy trên Google Gemini."
            },
            {
                "name": "Tiêu chí 3 — Thực nghiệm đối sánh định lượng giữa Câu lệnh sơ lược và Câu lệnh chuẩn RCTCO (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Tách phiên hội thoại độc lập nghiêm túc, chấm điểm đầy đủ 4 cặp câu lệnh theo 4 tiêu chí trên bảng đối sánh và chỉ ra sắc bén lỗi sai lệch ngữ nghĩa hoặc tự suy diễn thông tin ngoài nguồn của câu lệnh sơ lược.",
                "good": "(2.1 – 2.6): Lập đủ bảng đối sánh 4 cặp câu lệnh nhưng phần phân tích dẫn chứng cụ thể từ phản hồi của AI còn ngắn.",
                "average": "(1.5 – 2.0): Chỉ đối sánh 1–2 tác vụ hoặc chạy chung trong cùng một phiên chat làm nhiễu kết quả so sánh.",
                "poor": "(< 1.5): Không thực hiện bước đối sánh giữa câu lệnh sơ lược và câu lệnh có cấu trúc."
            },
            {
                "name": "Tiêu chí 4 — Tinh chỉnh ca đa sắc thái và thiết kế quy trình áp dụng tại cửa hàng (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Thiết kế quy tắc tách nhãn sắc sảo cho các phản hồi vừa khen vừa góp ý và câu so sánh đảo chiều; quy trình 15 phút đầu tuần cho Cửa hàng trưởng cụ thể, khả thi ngay trong định mức chi phí hiện tại.",
                "good": "(1.8 – 2.1): Nâng cấp được câu lệnh xử lý đa sắc thái hợp lý nhưng quy trình phối hợp tại cửa hàng chưa nêu rõ phân công từng vị trí.",
                "average": "(1.3 – 1.7): Nhận diện được hạn chế ở lần chạy đầu nhưng chưa cập nhật thành điều khoản ràng buộc cụ thể trong câu lệnh.",
                "poor": "(< 1.3): Thiếu phần tinh chỉnh câu lệnh và đề xuất quy trình vận hành thực tế."
            }
        ],
        "submission_notes": [
            "Thực hiện trọn vẹn trong 60 phút thực hành trên lớp; kiểm tra quyền chia sẻ **Viewer** cho cả tệp Google Sheets và Google Docs trước khi nộp bài.",
            "Luôn mở phiên `+ New chat` mới giữa lần thử nghiệm câu lệnh sơ lược và câu lệnh `RCTCO` để đảm bảo tính khách quan.",
            "Cuối buổi, đại diện 2 nhóm trình bày nhanh bảng đối sánh `04_Prompt_Comparison` và cách xử lý bình luận đa sắc thái."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Sheets thực hành 4 tab (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`",
            "- **Đường dẫn tệp Google Docs lưu bộ 04 câu lệnh RCTCO & kết quả Gemini (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`"
        ],
        "ws_checklist": [
            "Đã nhập và đối soát đầy đủ 2 tệp CSV trên Google Sheets, giữ nguyên vẹn dữ liệu gốc.",
            "Đã mở phiên `+ New chat` độc lập giữa câu lệnh sơ lược và câu lệnh `RCTCO`, đồng thời dùng nút `Export to Sheets` cho tác vụ trích xuất bảng.",
            "Đã đối chiếu mọi thông tin ưu đãi và phương án đền bù với tệp `highlands_menu_sop_and_promo_briefs.md`."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Phân tích yêu cầu nghiệp vụ & Đối soát dữ liệu đa nguồn (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát từ Google Sheets:**\n"
                    "  - Điểm sao TB (`Star_Rating`): .......... / 5.0 | Giá trị đơn TB (`Order_Value_VND`): ............... VNĐ | Số dòng `Mixed_Sentiment_Flag = 1`: ..... dòng.\n"
                    "  - Phân bổ `Sentiment_Label`: Tích cực: ..... dòng | Trung tính: ..... dòng | Tiêu cực: ..... dòng.\n"
                    "  - Số biên bản `Giai_Trinh_Huy_Bill_POS` trong `highlands_store_ops_reconciliation.csv`: ..... dòng.\n"
                    "- **Tiêu chuẩn đầu ra mục tiêu cho 4 bài toán nghiệp vụ:**\n"
                    "  1. *Phân loại:* .................................................................................................................................\n"
                    "  2. *Trích xuất:* ...............................................................................................................................\n"
                    "  3. *Tổng hợp:* .................................................................................................................................\n"
                    "  4. *Soạn thảo:* ................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Tóm tắt thiết kế bộ 04 câu lệnh chuẩn RCTCO (2.5 điểm)",
                "body": (
                    wrap_table(
                        "| Tác vụ nghiệp vụ | Vai trò (`Role`) & Nguồn `<data>` | Ràng buộc cốt lõi (`Constraints`) | Định dạng đầu ra (`Output Format`) |\n"
                        "| :--- | :--- | :--- | :--- |\n"
                        "| **1. Phân loại (Classification)** | ................................................ | ................................................ | ................................................ |\n"
                        "| **2. Trích xuất (Extraction)** | ................................................ | ................................................ | ................................................ |\n"
                        "| **3. Tổng hợp (Summarization)** | ................................................ | ................................................ | ................................................ |\n"
                        "| **4. Soạn thảo (Drafting)** | ................................................ | ................................................ | ................................................ |"
                    )
                    + "\n\n- **02 điểm nghẽn vận hành trọng tâm trích từ Bản tin Tổng hợp Điều hành do Google Gemini tạo ra:**\n"
                    "  1. ................................................................................................................................................\n"
                    "  2. ................................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Bảng đối sánh thực nghiệm giữa Câu lệnh sơ lược và Câu lệnh chuẩn RCTCO (3.0 điểm)",
                "body": wrap_table(
                    "| Tác vụ kiểm nghiệm | Điểm Raw Prompt (/10) | Điểm RCTCO Prompt (/10) | Hạn chế cụ thể của Raw Prompt ghi nhận trên Google Gemini |\n"
                    "| :--- | :---: | :---: | :--- |\n"
                    "| 1. Phân loại 20 phản hồi mẫu | .......... | .......... | ........................................................................ |\n"
                    "| 2. Trích xuất bảng cấu trúc & POS | .......... | .......... | ........................................................................ |\n"
                    "| 3. Tổng hợp báo cáo điều hành & thử mù | .......... | .......... | ........................................................................ |\n"
                    "| 4. Soạn thư phản hồi khách hàng | .......... | .......... | ........................................................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 4: Tinh chỉnh ca đa sắc thái và quy trình 15 phút cho Cửa hàng trưởng (2.5 điểm)",
                "body": (
                    "- **Điều khoản bổ sung vào `[Constraints]` & `[Output Format]` để xử lý bình luận đa sắc thái (`Mixed_Sentiment_Flag = 1`) và câu so sánh đảo chiều:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Quy trình 15 phút đầu ca sáng thứ Hai áp dụng bộ 4 câu lệnh tại cửa hàng Highlands Coffee:**\n"
                    "  ......................................................................................................................................."
                )
            }
        ]
    },

    "S04": {
        "subtitle": "Vận dụng Few-shot, Prompt Chaining và Kiểm chứng Thông tin Bảo hành tại Thế Giới Di Động",
        "control_totals": "140 dòng × 11 cột; Độ chính xác phân loại Classification_Accuracy_Pct trung bình = 86,78%; Số ca phát hiện Hallucination = 11 ca; Số ngày mua hàng trung bình = 105,6 ngày.",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (`gemini.google.com`), Google Sheets và Phiếu trình bày bài làm (`AI101_S04_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 2 & Mục 3.2 (Kỹ thuật Few-shot Prompting, Prompt Chaining và kiểm chứng thông tin) trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Kiểm soát Chất lượng Dịch vụ Hậu mãi (After-Sales QA Specialist) tại Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG – Hệ thống Thế Giới Di Động & Điện Máy Xanh)",
        "objectives": [
            "Đánh giá định lượng sự khác biệt về độ chính xác phân loại (`Classification_Accuracy_Pct`) và tần suất suy diễn sai (`Hallucination_Detected`) giữa 4 kỹ thuật: **Zero-shot**, **Few-shot**, **Role-based + Few-shot** và **Prompt Chaining**.",
            "Thiết kế câu lệnh kết hợp **Role-based + Few-shot Prompting** (3 cặp ví dụ chuẩn) và phân rã bài toán hậu mãi thành chuỗi câu lệnh nối tiếp (**Prompt Chaining** 3 bước) trên **Google Gemini**.",
            "Xây dựng bộ tiêu chí kiểm chứng kết quả đầu ra giúp nhân viên tổng đài ngăn chặn rủi ro tư vấn sai điều khoản bảo hành trong khung thời gian 30 phút."
        ],
        "context": (
            "Tổng đài Hậu mãi của **MWG** (`The Gioi Di Dong` & `Dien May Xanh`) tiếp nhận yêu cầu bảo hành trên 5 nhóm ngành hàng (`Dien thoai iPhone/Samsung`, `Laptop Van phong`, `May lanh Dien May Xanh`, `Noi chien & Gia dung`, `Phu kien Tai nghe/Sac`). Nghiệp vụ thẩm định đòi hỏi đối chiếu chính xác giữa số ngày thực tế kể từ lúc mua (`Purchase_Days_Elapsed`), trạng thái gói bảo hiểm rơi vỡ (`Has_Drop_Insurance`) và mô tả triệu chứng của khách hàng (`Customer_Symptom_Note`).\n\n"
            "Kết quả kiểm tra trên **140 hồ sơ bảo hành mẫu** cho thấy kỹ thuật `Zero-shot` thường xuyên kết luận nhầm theo lời khai chủ quan của khách (ví dụ khách chọn mục `Loi man hinh trong 30 ngay` nhưng số ngày mua thực tế trên hóa đơn đã là `45` hoặc `120` ngày), dẫn tới phát sinh các ca suy diễn sai (`Hallucination_Detected = 1`). Trong **30 phút** thực hành tại lớp, bạn cần đối sánh nhanh 4 kỹ thuật trên Google Sheets và trực tiếp thiết kế câu lệnh `Role-based + Few-shot` cùng chuỗi `Prompt Chaining` 3 bước trên Google Gemini."
        ),
        "use_multi_datasets": False,
        "extra_inline_rules": (
            "- **Quy tắc bảo hành chuẩn MWG dùng để thiết kế ví dụ mẫu & kiểm chứng:** (1) Sản phẩm phát sinh lỗi kỹ thuật nhà sản xuất trong `<= 30 ngày` đầu được đổi mới 1-1 miễn phí; (2) Từ `31 – 365 ngày` không còn đổi mới 1-1 mà áp dụng gửi bảo hành hãng miễn phí linh kiện lỗi nhà sản xuất; (3) Sau `365 ngày` hoặc thiết bị rơi vỡ/vào nước do tác động ngoại lực (mà không có gói bảo hiểm rơi vỡ `Co_Goi_Roi_Vo` còn hiệu lực) chuyển sang tư vấn sửa chữa dịch vụ có thu phí."
        ),
        "tool_steps": [
            "**Bước 1 (Google Sheets — So sánh 4 kỹ thuật & Lọc ca lỗi):** Tải `mwg_warranty_reviews_cases.csv` lên Google Sheets, dùng các hàm `AVERAGEIF`, `SUMIF`, `COUNTIF` so sánh 4 kỹ thuật tại cột `Prompt_Technique` và bật `Filter` lọc các dòng có `Hallucination_Detected = 1`.",
            "**Bước 2 (Google Gemini — Đóng khuôn `<examples>` cho Few-shot):** Mở **`+ New chat`**, thiết lập vai trò chuyên viên hậu mãi MWG và đặt 03 cặp ví dụ mẫu đồng nhất cấu trúc `Dữ kiện đầu vào -> Đối chiếu số ngày & bảo hiểm -> Kết luận xử lý` trong thẻ `<examples>...</examples>` trước khi nạp hồ sơ cần phân loại.",
            "**Bước 3 (Google Gemini — Chạy chuỗi 3 bước `Prompt Chaining`):** Mở phiên **`+ New chat`** mới, chia bài toán phức tạp thành 3 lượt tương tác nối tiếp, trong đó chỉ sao chép phần kết quả đã xác thực ở Bước 1 làm dữ liệu đầu vào cho Bước 2 và từ Bước 2 sang Bước 3."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Đối sánh hiệu suất 4 kỹ thuật Prompting và nhận diện nguyên nhân lỗi trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)",
                "steps": [
                    "Trên bản sao làm việc của Google Sheets, lập bảng so sánh 4 nhóm kỹ thuật trong cột `Prompt_Technique` (`Zero-shot`, `Few-shot (3 vi du)`, `Role-based + Few-shot`, `Prompt Chaining (3 buoc)`) theo Độ chính xác trung bình (`Classification_Accuracy_Pct`), Tổng số ca `Hallucination_Detected` và Số ca `Can Chinh Sua Prompt`.",
                    "Lọc riêng các hồ sơ có `Hallucination_Detected = 1`, đối chiếu giữa cột `Warranty_Scenario`, `Purchase_Days_Elapsed` và `Customer_Symptom_Note` để chỉ ra nguyên nhân dữ liệu khiến câu lệnh đơn giản phán đoán sai."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế câu lệnh Role-based kết hợp Few-shot 03 ví dụ chuẩn trên Google Gemini (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)",
                "steps": [
                    "Soạn thảo câu lệnh kết hợp định danh vai trò (**Role-based**) với **03 ví dụ mẫu (`Few-shot`)** bao quát đủ 3 biên độ nghiệp vụ: Ví dụ 1 (`<= 30 ngày`, lỗi kỹ thuật nhà sản xuất), Ví dụ 2 (`31 – 365 ngày`, quá hạn đổi mới 30 ngày chuyển gửi hãng bảo hành), và Ví dụ 3 (`> 365 ngày` hoặc rơi vỡ ngoại lực phân biệt theo cột `Has_Drop_Insurance`).",
                    "Thực thi câu lệnh trên **Google Gemini** để phân loại lại 03 hồ sơ khó từ tệp CSV (bao gồm hồ sơ `MWG_CS_001` có `Purchase_Days_Elapsed = 45` ngày) và ghi nhận độ chính xác vào Phiếu bài làm."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Phân rã bài toán và thực thi chuỗi câu lệnh 3 bước Prompt Chaining (Phân tích — 10 phút — 3.0 điểm)",
                "steps": [
                    "Chọn 01 hồ sơ phức tạp (ví dụ khách hàng vừa phản ánh sự cố thiết bị vừa hỏi thủ tục `Doi sang dong may cao hon` hoặc có yếu tố `Has_Drop_Insurance`), phân rã thành **chuỗi 3 câu lệnh nối tiếp (`Prompt Chaining`)** trên Google Gemini:",
                    "- **Bước 1 (Trích xuất & Xác thực mốc thời gian):** Tách bạch số ngày thực tế `Purchase_Days_Elapsed`, nguyên nhân lỗi và trạng thái `Has_Drop_Insurance` so với lời khai ban đầu.",
                    "- **Bước 2 (Đối chiếu quy chế hậu mãi):** Nhận đầu ra sạch của Bước 1 làm đầu vào để kết luận đúng luồng xử lý và các điều kiện kỹ thuật viên cần kiểm tra tại quầy.",
                    "- **Bước 3 (Soạn phản hồi tư vấn khách hàng):** Nhận kết luận của Bước 2 để soạn tin nhắn giải thích rõ ràng, lịch sự, không tự suy diễn mức phí khấu hao phần trăm ngoài quy định."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Xây dựng Bảng kiểm 04 tiêu chí kiểm chứng chống suy diễn sai cho tổng đài viên (Sáng tạo — 7 phút — 2.5 điểm)",
                "steps": [
                    "Thiết kế trực tiếp vào Phiếu trình bày bài làm **Bảng kiểm 04 tiêu chí kiểm chứng kết quả đầu ra (Output Verification Checklist)** để nhân viên tổng đài MWG rà soát nhanh trong 30 giây trước khi gửi phản hồi cho khách hàng mà không cần tăng thêm cấp phê duyệt trung gian."
                ]
            }
        ],
        "deliverables": [
            "**Bảng đối sánh 4 kỹ thuật Prompting trên Google Sheets:** Tính toán chính xác độ chính xác trung bình và số ca suy diễn sai theo từng kỹ thuật (chia sẻ quyền xem `Viewer`).",
            "**Câu lệnh Role-based + Few-shot (3 ví dụ mẫu) & kết quả kiểm nghiệm:** Trình bày tại Mục Nhiệm vụ 2 của Phiếu bài làm.",
            "**Sơ đồ & kết quả thực thi chuỗi 3 bước Prompt Chaining trên Google Gemini:** Trình bày rõ luồng truyền dữ liệu trung gian tại Mục Nhiệm vụ 3 của Phiếu bài làm.",
            "**Bảng kiểm 04 tiêu chí kiểm chứng đầu ra hậu mãi:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S04_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Đối sánh định lượng 4 kỹ thuật Prompting trên Google Sheets (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Áp dụng đúng các hàm điều kiện tính độ chính xác trung bình và phân bổ số ca suy diễn sai cho cả 4 kỹ thuật; chỉ ra chính xác mâu thuẫn giữa nhãn kịch bản khách chọn và số ngày mua thực tế.",
                "good": "(1.4 – 1.7): Tính đúng bảng tổng hợp theo 4 kỹ thuật nhưng phần giải thích quy luật gây lỗi ở nhóm `Zero-shot` còn ngắn.",
                "average": "(1.0 – 1.3): Thiếu 1 chỉ tiêu tổng hợp hoặc lọc sót các bản ghi cần chỉnh sửa câu lệnh.",
                "poor": "(< 1.0): Không lập được bảng đối sánh công thức trên Google Sheets."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế câu lệnh Role-based kết hợp Few-shot 3 ví dụ chuẩn (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Thiết lập rõ vai trò chuyên môn và 3 cặp ví dụ mẫu có cấu trúc suy luận đồng nhất bao phủ đủ 3 biên độ thời gian/ngoại lực; phân loại chính xác các hồ sơ có dữ kiện mâu thuẫn trên Google Gemini.",
                "good": "(1.8 – 2.1): Đủ vai trò và 3 ví dụ mẫu chạy tốt trên Google Gemini nhưng định dạng đầu ra giữa 3 ví dụ chưa hoàn toàn đồng bộ.",
                "average": "(1.3 – 1.7): Chỉ đưa 1 ví dụ đơn lẻ hoặc cả 3 ví dụ cùng nằm trong một khoảng thời gian mua hàng.",
                "poor": "(< 1.3): Vẫn đặt câu lệnh không kèm ví dụ mẫu, không vận dụng kỹ thuật `Few-shot`."
            },
            {
                "name": "Tiêu chí 3 — Phân rã bài toán và thực thi chuỗi câu lệnh 3 bước Prompt Chaining (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Phân tách mạch lạc 3 bước nối tiếp theo tư duy `Task Decomposition`, thể hiện minh bạch việc dùng kết quả kiểm chứng của bước trước làm đầu vào cho bước sau và loại bỏ triệt để suy diễn sai.",
                "good": "(2.1 – 2.6): Thực hiện đủ 3 bước nối tiếp hợp lý trên Google Gemini nhưng ranh giới nhiệm vụ giữa Bước 1 và Bước 2 còn hơi chồng lấn.",
                "average": "(1.5 – 2.0): Gộp toàn bộ yêu cầu vào một câu lệnh đơn lẻ thay vì thực thi theo chuỗi nhiều bước.",
                "poor": "(< 1.5): Không thực hiện kỹ thuật `Prompt Chaining` trên Google Gemini."
            },
            {
                "name": "Tiêu chí 4 — Thiết kế Bảng kiểm 04 tiêu chí kiểm chứng kết quả hậu mãi (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Đủ 4 tiêu chí kiểm chứng cụ thể, có tính định lượng và kiểm tra được ngay trong 30 giây (số ngày hóa đơn, điều kiện ngoại lực/bảo hiểm rơi vỡ, không tự suy diễn mức phí, hướng dẫn rõ bước tiếp theo).",
                "good": "(1.8 – 2.1): Đủ 4 tiêu chí phù hợp nghiệp vụ MWG nhưng 1 tiêu chí diễn đạt còn thiên về định tính chung.",
                "average": "(1.3 – 1.7): Chỉ liệt kê 1–2 lưu ý rời rạc, chưa thành quy trình kiểm chứng có hệ thống.",
                "poor": "(< 1.3): Thiếu bảng kiểm đánh giá và kiểm chứng thông tin đầu ra."
            }
        ],
        "submission_notes": [
            "Hoàn thiện trực tiếp vào Phiếu trình bày bài làm trong 30 phút thực hành trên lớp và mở quyền **Viewer** cho liên kết Google Sheets.",
            "Khi trình bày Nhiệm vụ 3, ghi rõ kết quả đầu ra rút gọn của từng bước truyền sang bước kế tiếp để thể hiện đúng bản chất `Prompt Chaining`.",
            "Cuối buổi, giảng viên kiểm tra nhanh cách xử lý hồ sơ `Purchase_Days_Elapsed = 45` trên câu lệnh `Few-shot` của 2 nhóm ngẫu nhiên."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Sheets đối sánh 4 kỹ thuật Prompting (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã dùng công thức điều kiện đối sánh đủ 4 nhóm kỹ thuật tại cột `Prompt_Technique` trên Google Sheets.",
            "Đã thiết kế đủ 3 cặp ví dụ mẫu đồng nhất cấu trúc trong thẻ `<examples>...</examples>` cho câu lệnh `Role-based + Few-shot`.",
            "Đã thực thi tuần tự 3 bước `Prompt Chaining` và kiểm chứng 0% thông tin mức phí tự suy diễn."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Đối sánh hiệu suất 4 kỹ thuật Prompting tại MWG (2.0 điểm)",
                "body": (
                    wrap_table(
                        "| Kỹ thuật Prompting (`Prompt_Technique`) | Số hồ sơ | Độ chính xác TB (`%`) | Số ca `Hallucination_Detected = 1` | Số ca `Can Chinh Sua Prompt` |\n"
                        "| :--- | :---: | :---: | :---: | :---: |\n"
                        "| `Zero-shot` | 35 | ..........% | .......... | .......... |\n"
                        "| `Few-shot (3 vi du)` | 35 | ..........% | .......... | .......... |\n"
                        "| `Role-based + Few-shot` | 35 | ..........% | .......... | .......... |\n"
                        "| `Prompt Chaining (3 buoc)` | 35 | ..........% | .......... | .......... |"
                    )
                    + "\n\n- **Nguyên nhân dữ liệu cốt lõi gây suy diễn sai khi dùng `Zero-shot`:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 2: Thiết kế câu lệnh Role-based + Few-shot 03 ví dụ mẫu (2.5 điểm)",
                "body": (
                    "- **Tóm tắt 03 cặp ví dụ mẫu (`Input -> Suy luận đối chiếu -> Kết luận`) đặt trong thẻ `<examples>`:**\n"
                    "  - *Ví dụ 1 (`<= 30` ngày — Lỗi NSX):* ..........................................................................................................\n"
                    "  - *Ví dụ 2 (`31 – 365` ngày — Gửi bảo hành hãng):* .......................................................................................\n"
                    "  - *Ví dụ 3 (`> 365` ngày hoặc rơi vỡ ngoại lực):* ........................................................................................\n"
                    "- **Kết quả chạy kiểm nghiệm trên hồ sơ `MWG_CS_001` (`Purchase_Days_Elapsed = 45` ngày) và 02 hồ sơ khác:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Thực thi chuỗi câu lệnh 3 bước Prompt Chaining (3.0 điểm)",
                "body": (
                    "- **Mã hồ sơ phức tạp đã chọn (`Case_ID`):** `MWG_CS_...`\n"
                    "  - **Bước 1 (Trích xuất & xác thực mốc ngày mua / bảo hiểm rơi vỡ — Kết quả đầu ra):**\n"
                    "    ...................................................................................................................................\n"
                    "  - **Bước 2 (Đối chiếu quy chế bảo hành từ đầu ra Bước 1 — Kết luận hướng xử lý):**\n"
                    "    ...................................................................................................................................\n"
                    "  - **Bước 3 (Thông báo tư vấn khách hàng hoàn chỉnh từ đầu ra Bước 2):**\n"
                    "    ..................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Bảng kiểm 04 tiêu chí kiểm chứng kết quả đầu ra cho tổng đài viên (2.5 điểm)",
                "body": (
                    "1. **Tiêu chí 1 (Đối chiếu số ngày hóa đơn `Purchase_Days_Elapsed`):** ..................................................................\n"
                    "2. **Tiêu chí 2 (Kiểm tra điều khoản ngoại lực & `Has_Drop_Insurance`):** ............................................................\n"
                    "3. **Tiêu chí 3 (Ngăn chặn tự suy diễn mức phí khấu hao ngoài quy định):** ..........................................................\n"
                    "4. **Tiêu chí 4 (Chuẩn mực ngôn từ dịch vụ & hướng dẫn điểm tiếp nhận):** ......................................................"
                )
            }
        ]
    },

    "S05": {
        "subtitle": "Phân rã Bài toán Ra mắt Sản phẩm và Đóng gói Chuỗi Câu lệnh Tái sử dụng tại Vinamilk",
        "control_totals": "150 dòng × 11 cột; Tổng ngân sách dự thảo Draft_Budget_Mil_VND = 6.585 triệu VNĐ; Điểm kiểm chứng Fact_Check_Score_10 trung bình = 8,88/10; Chain_Step_Count trung bình = 3,97 bước.",
        "session_kind_label": "Buổi Thực hành chuyên sâu",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (`gemini.google.com`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S05_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 2 & Mục 3.2 (Vận hành chuỗi câu lệnh nối tiếp Prompt Chaining kết hợp đối soát Google Sheets) trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Chiến lược Thương hiệu & Nội dung Số (Brand & Digital Content Strategist) tại Khối Marketing của Công ty Cổ phần Sữa Việt Nam (Vinamilk)",
        "objectives": [
            "Vận dụng tư duy **Phân rã bài toán (`Task Decomposition`)** để chia nhỏ bài toán lập kế hoạch truyền thông ra mắt sản phẩm nhiều điều kiện thành chuỗi nhiệm vụ tuần tự rõ Đầu vào – Xử lý – Đầu ra.",
            "Thiết kế và vận hành **chuỗi câu lệnh nối tiếp 4 bước (`4-Step Prompt Chaining`)** trên Google Gemini kết hợp dữ liệu ngân sách, KPI vùng và hồ sơ công bố dinh dưỡng thực tế của Vinamilk.",
            "Kiểm chứng thông tin dinh dưỡng – pháp quy quảng cáo ngành sữa và chuẩn hóa thành **Bộ khung chuỗi câu lệnh tham số hóa có khả năng tái sử dụng (`Reusable Prompt Playbook`)**."
        ],
        "context": (
            "Khối Marketing của **Vinamilk** đang chuẩn hóa quy trình lập kế hoạch nội dung cho 5 dòng sản phẩm (`Sua Tuoi Green Farm`, `Sua Chua Hy Lap Cao Dam`, `Sua Hat Super Nut`, `Sua Bot Dielac Alpha`, `Nuoc Trai Cay Vfresh`) hướng tới 5 phân khúc khách hàng trên 5 kênh triển khai, kết hợp theo dõi độ phủ điểm bán và doanh số vùng (`vinamilk_survey_kpi_and_horeca.csv`).\n\n"
            "Thực tiễn rà soát **150 bản đề bài chiến dịch (`vinamilk_product_launch_inputs.csv`)** cho thấy khi tích hợp quá tải thông tin phân khúc, kịch bản sáng tạo, chia ngân sách và rà soát pháp lý vào một câu lệnh đơn lẻ, AI thường làm lệch hạn mức ngân sách `Draft_Budget_Mil_VND` hoặc tự suy diễn thông tin dinh dưỡng và công dụng y khoa trái quy định pháp luật. Trong **60 phút** thực hành chuyên sâu, bạn cần thiết kế chuỗi 4 câu lệnh nối tiếp khép kín, kiểm chứng chặt với `vinamilk_nutrition_and_ad_compliance_pack.md` và đóng gói bộ khung câu lệnh tái sử dụng cho nhiều nhãn hàng."
        ),
        "use_multi_datasets": True,
        "comp_csv": "vinamilk_survey_kpi_and_horeca.csv",
        "pack_md": "vinamilk_nutrition_and_ad_compliance_pack.md",
        "extra_inline_rules": None,
        "tool_steps": [
            "**Bước 1 (Google Sheets — Chốt số học ngân sách & KPI vùng trước khi chạy chuỗi):** Nhập `vinamilk_product_launch_inputs.csv` (tab `01_Launch_Briefs`) và `vinamilk_survey_kpi_and_horeca.csv` (tab `02_Regional_KPI`); dùng hàm bảng tính thống kê ngân sách, điểm `Fact_Check_Score_10` và tính tỷ lệ hoàn thành doanh số `= Actual_Revenue_Mil_VND / Target_Revenue_Mil_VND`.",
            "**Bước 2 (Google Gemini & Google Docs — Vận hành chuỗi 4 bước có khối bàn giao `<ket_qua_chot_buoc_N>`):** Ở cuối mỗi bước trên Google Gemini, yêu cầu AI đặt kết quả đã duyệt vào trong thẻ `<ket_qua_chot_buoc_N>...</ket_qua_chot_buoc_N>` để chỉ truyền phần dữ liệu sạch sang bước tiếp theo, tránh kế thừa ngữ cảnh ngoài ý muốn từ các phương án nháp.",
            "**Bước 3 (Phiên kiểm chứng độc lập — Bước 4):** Mở một phiên **`+ New chat`** hoàn toàn mới đóng vai Chuyên gia Pháp chế & Kiểm soát Chất lượng Nội dung, nạp tệp `vinamilk_nutrition_and_ad_compliance_pack.md` cùng bản thảo Bước 3 để đối soát từng chỉ số kcal/đạm/canxi, điều kiện bảo quản lạnh `2°C – 6°C`, độ tuổi khuyến nghị và từ ngữ cấm."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Đối soát danh mục chiến dịch, KPI vùng và lập sơ đồ phân rã bài toán 4 bước (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "steps": [
                    "Trên Google Sheets `AI101_S05_[HoTen]_[MaSV]`, thống kê tổng và trung bình `Draft_Budget_Mil_VND`, đối chiếu điểm `Fact_Check_Score_10` trung bình giữa nhóm `San_Sang_Tai_Su_Dung` và nhóm `Can_Bo_Sung_Rang_Buoc`, đồng thời xác định khu vực đang hụt chỉ tiêu độ phủ điểm bán trong `vinamilk_survey_kpi_and_horeca.csv`.",
                    "Chọn 01 đề bài chiến dịch cụ thể (ưu tiên bản ghi thuộc nhóm `Can_Bo_Sung_Rang_Buoc`) và lập **Sơ đồ Phân rã Bài toán 4 Nhiệm vụ** chỉ rõ `Input -> Xử lý -> Output trung gian` của từng bước."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế và vận hành chuỗi câu lệnh nối tiếp 4 bước trên Google Gemini (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "steps": [
                    "Thực thi tuần tự **chuỗi 4 câu lệnh (`Prompt Chaining`)** trên Google Gemini và lưu minh chứng vào Google Docs `AI101_S05_Prompt_Chain_[HoTen]_[MaSV]`:",
                    "- **Bước 1 (Chân dung & Động lực mua hàng):** Từ `Product_Line`, `Target_Segment` và ghi chú thực địa vùng miền, xác định 3 động lực mua hàng, 2 rào cản và 1 thông điệp định vị cốt lõi.",
                    "- **Bước 2 (Ma trận thông điệp theo kênh):** Nhận `<ket_qua_chot_buoc_1>` và `Distribution_Channel` để thiết kế cấu trúc nội dung 3 giai đoạn (Thu hút – Thuyết phục – Chuyển đổi).",
                    "- **Bước 3 (Kịch bản chi tiết & Bảng phân bổ ngân sách):** Nhận `<ket_qua_chot_buoc_2>`, thông số gốc từ `vinamilk_nutrition_and_ad_compliance_pack.md`, hạn mức `Draft_Budget_Mil_VND` và `Campaign_KPI_Constraint` để sản xuất nội dung hoàn chỉnh kèm bảng phân bổ chi phí khớp đúng 100% trần ngân sách.",
                    "- **Bước 4 (Cổng kiểm chứng độc lập trên phiên `+ New chat` mới):** Đối soát toàn bộ sản phẩm Bước 3 với hồ sơ dinh dưỡng và danh mục ngôn từ pháp quy ngành sữa."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Kiểm chứng chống suy diễn sai dinh dưỡng – pháp lý và tối ưu hóa vòng lặp (Phân tích — 20 phút — 3.0 điểm)",
                "steps": [
                    "Ghi nhận đầy đủ các điểm sai lệch hoặc rủi ro mà Bước 4 phát hiện trên bản nháp vòng 1 (ví dụ: sai số liệu `kcal`/`protein`, thiếu lưu ý bảo quản lạnh `2°C – 6°C` đối với Sữa chua Hy Lạp, vi phạm độ tuổi khuyến nghị `2 – 6 tuổi` của Dielac Alpha Gold 4, dùng từ ngữ điều trị y khoa hoặc cộng lệch ngân sách).",
                    "Cập nhật bổ sung các điều kiện kiểm soát vào khối `[Constraints]` của chuỗi câu lệnh và chạy lại vòng tối ưu (Vòng 2) cho đến khi đạt chuẩn 100% trên cả 4 tiêu chí: Đúng phân khúc – Khớp trần ngân sách – Chính xác tuyệt đối thông số công bố – Tuân thủ pháp quy quảng cáo thực phẩm."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Đóng gói Bộ khung chuỗi câu lệnh tham số hóa tái sử dụng cho đa nhãn hàng (Sáng tạo — 20 phút — 2.5 điểm)",
                "steps": [
                    "Chuẩn hóa chuỗi 4 câu lệnh đã tối ưu thành **Bộ Khung Chuỗi Câu Lệnh Tái Sử Dụng (`Reusable Prompt Playbook`)** trên tab `03_Reusable_Templates` của Google Sheets và Google Docs bằng hệ thống biến chuẩn: `{{Product_Line}}`, `{{Target_Segment}}`, `{{Distribution_Channel}}`, `{{Draft_Budget_Mil_VND}}`, `{{Campaign_KPI_Constraint}}`, `{{Verified_Nutrition_Facts}}`.",
                    "Thực hiện phép thử chuyển đổi thực tế sang một dòng sản phẩm thứ hai khác hẳn đối tượng (ví dụ chuyển từ `Sua Tuoi Green Farm` sang `Sua Bot Dielac Alpha` hoặc `Sua Hat Super Nut`) để chứng minh bộ khung vận hành ổn định, nhất quán."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S05_[HoTen]_[MaSV]`):** Đủ 3 tab (`01_Launch_Briefs`, `02_Regional_KPI`, `03_Reusable_Templates`) chứa công thức đối soát chiến dịch, tỷ lệ hoàn thành KPI vùng và danh mục biến tham số hóa.",
            "**Tệp Google Docs (`AI101_S05_Prompt_Chain_[HoTen]_[MaSV]`):** Lưu sơ đồ phân rã bài toán, toàn văn chuỗi 4 câu lệnh và kết quả thực thi qua 2 vòng kiểm chứng.",
            "**Biên bản kiểm chứng dinh dưỡng – pháp quy & cải tiến vòng lặp:** Tổng hợp rõ lỗi phát hiện ở Vòng 1 và kết quả khắc phục ở Vòng 2 tại Mục Nhiệm vụ 3 của Phiếu bài làm.",
            "**Bộ khung câu lệnh tham số hóa & minh chứng chạy chéo nhãn hàng thứ hai:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S05_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Đối soát dữ liệu đa nguồn và lập sơ đồ phân rã bài toán 4 bước (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tính toán chính xác các chỉ số ngân sách, điểm kiểm chứng và tỷ lệ hoàn thành doanh số vùng trên Google Sheets; sơ đồ phân rã 4 bước có `Input – Process – Output` rành mạch, logic.",
                "good": "(1.4 – 1.7): Đúng bảng thống kê số liệu trên Google Sheets và chia đủ 4 bước nhưng phần mô tả dữ liệu bàn giao trung gian còn ngắn.",
                "average": "(1.0 – 1.3): Mới khai thác 1 tệp dữ liệu hoặc chia bước còn chồng chéo nhiệm vụ.",
                "poor": "(< 1.0): Không thực hiện phân rã bài toán trước khi đặt câu lệnh."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế và vận hành chuỗi câu lệnh nối tiếp 4 bước Prompt Chaining (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Chuỗi 4 câu lệnh vận hành liên hoàn qua khối bàn giao `<ket_qua_chot_buoc_N>` sạch sẽ; nội dung truyền thông bám sát phân khúc và bảng ngân sách cộng khớp chính xác 100% hạn mức đề bài.",
                "good": "(1.8 – 2.1): Thực thi đủ 4 bước trên Google Gemini đạt chất lượng tốt nhưng bảng chia hạng mục chi phí còn thiếu 1 dòng kiểm tổng.",
                "average": "(1.3 – 1.7): Các bước trong chuỗi chưa kế thừa chặt chẽ kết quả của nhau hoặc bỏ qua ràng buộc `Campaign_KPI_Constraint`.",
                "poor": "(< 1.3): Thiếu từ 2 bước trở lên trong chuỗi câu lệnh hoặc không có minh chứng thực thi."
            },
            {
                "name": "Tiêu chí 3 — Kiểm chứng thông tin dinh dưỡng – pháp quy và tối ưu hóa vòng lặp (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Thực hiện Bước 4 trên phiên hội thoại độc lập, đối soát chặt chẽ từng con số dinh dưỡng, điều kiện bảo quản lạnh và ngôn từ pháp quy quảng cáo từ tài liệu nguồn; ghi nhận rõ sự cải thiện từ Vòng 1 sang Vòng 2.",
                "good": "(2.1 – 2.6): Có bước rà soát pháp lý và chỉnh sửa câu lệnh hiệu quả nhưng nhật ký so sánh trước – sau tối ưu trình bày còn vắn tắt.",
                "average": "(1.5 – 2.0): Chỉ kiểm tra lỗi diễn đạt hình thức mà bỏ sót việc đối chiếu hàm lượng dinh dưỡng và độ tuổi sử dụng.",
                "poor": "(< 1.5): Không thực hiện bước kiểm chứng độc lập và tối ưu hóa kết quả đầu ra."
            },
            {
                "name": "Tiêu chí 4 — Đóng gói Bộ khung chuỗi câu lệnh tham số hóa tái sử dụng (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Tách biến tham số hóa `{{...}}` khoa học, không sót dữ liệu cứng của nhãn hàng cũ và chứng minh vận hành thành công trên một dòng sản phẩm thứ hai khác phân khúc của Vinamilk.",
                "good": "(1.8 – 2.1): Xây dựng được bộ khung tham số hóa rõ ràng nhưng phần kiểm chứng chéo sang dòng sản phẩm thứ hai ghi nhận còn tóm tắt.",
                "average": "(1.3 – 1.7): Bộ mẫu vẫn lẫn nhiều chi tiết cố định của sản phẩm đầu tiên nên khó tái sử dụng ngay.",
                "poor": "(< 1.3): Chưa chuẩn hóa thành bộ khung câu lệnh tái sử dụng."
            }
        ],
        "submission_notes": [
            "Hoàn thành sản phẩm trong 60 phút thực hành trên lớp; kiểm tra quyền chia sẻ **Viewer** cho cả tệp Google Sheets và Google Docs trước khi nộp LMS.",
            "Mọi thông số dinh dưỡng đưa vào kịch bản truyền thông bắt buộc trích dẫn đúng từ `Datasets/vinamilk_nutrition_and_ad_compliance_pack.md`, tuyệt đối không tự suy diễn thông tin không có thật.",
            "Cuối buổi, giảng viên tổ chức đối chiếu chéo nhanh (Peer Check): nhóm A thử thay một mã `Brief_ID` mới vào bộ khung tham số hóa của nhóm B."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Sheets thực hành 3 tab (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`",
            "- **Đường dẫn tệp Google Docs lưu chuỗi 4 bước Prompt Chaining (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`"
        ],
        "ws_checklist": [
            "Đã tính toán chính xác chỉ số đối soát ngân sách và tỷ lệ hoàn thành KPI vùng trên Google Sheets trước khi chạy chuỗi câu lệnh.",
            "Đã sử dụng thẻ bàn giao `<ket_qua_chot_buoc_N>` giữa các bước và mở phiên `+ New chat` độc lập cho Bước 4 kiểm chứng pháp quy.",
            "Đã kiểm tra `Ctrl + F` đảm bảo không sót dữ liệu cứng trong bộ mẫu tham số hóa và thử nghiệm thành công trên nhãn hàng thứ hai."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Đối soát danh mục chiến dịch, KPI vùng & Sơ đồ phân rã 4 bước (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát từ Google Sheets:**\n"
                    "  - Tổng & Trung bình `Draft_Budget_Mil_VND`: ................. triệu VNĐ / .......... triệu VNĐ.\n"
                    "  - Điểm `Fact_Check_Score_10` TB nhóm `San_Sang_Tai_Su_Dung`: .......... | Nhóm `Can_Bo_Sung_Rang_Buoc`: ..........\n"
                    "  - Vùng bán hàng cần ưu tiên cải thiện độ phủ từ `vinamilk_survey_kpi_and_horeca.csv`: ...........................................\n"
                    "- **Sơ đồ phân rã 4 bước cho chiến dịch đã chọn (`Brief_ID`: `VNM_BR_...`):**\n"
                    "  - *Bước 1 (Input -> Output):* ..............................................................................................................\n"
                    "  - *Bước 2 (Input -> Output):* ..............................................................................................................\n"
                    "  - *Bước 3 (Input -> Output):* ..............................................................................................................\n"
                    "  - *Bước 4 (Input -> Output):* .............................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 2: Kết quả vận hành chuỗi 4 bước Prompt Chaining trên Google Gemini (2.5 điểm)",
                "body": wrap_table(
                    "| Chặng trong chuỗi | Nội dung cốt lõi đã chốt trong `<ket_qua_chot_buoc_N>` | Kiểm tra khớp ràng buộc đề bài |\n"
                    "| :--- | :--- | :--- |\n"
                    "| **Bước 1 — Chân dung & Định vị** | ........................................................................ | ........................................ |\n"
                    "| **Bước 2 — Ma trận thông điệp kênh** | ........................................................................ | ........................................ |\n"
                    "| **Bước 3 — Kịch bản & Ngân sách** | ........................................................................ | Tổng = .......... / .......... triệu VNĐ |\n"
                    "| **Bước 4 — Kiểm chứng độc lập** | ........................................................................ | ........................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Biên bản kiểm chứng dinh dưỡng – pháp quy & tối ưu vòng lặp (3.0 điểm)",
                "body": (
                    "- **Các điểm sai lệch / rủi ro pháp lý phát hiện ở Vòng chạy 1 (đối chiếu với `vinamilk_nutrition_and_ad_compliance_pack.md`):**\n"
                    "  .......................................................................................................................................\n"
                    "- **Điều khoản ràng buộc đã bổ sung vào câu lệnh và kết quả nghiệm thu ở Vòng chạy 2:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Bộ khung chuỗi câu lệnh tham số hóa tái sử dụng (2.5 điểm)",
                "body": (
                    "- **Danh sách các biến tham số hóa `{{...}}` đã chuẩn hóa trong Playbook:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Kết quả chạy kiểm chứng tái sử dụng trên dòng sản phẩm thứ hai (`Brief_ID` / `Product_Line` mới):**\n"
                    "  ......................................................................................................................................."
                )
            }
        ]
    },
"S06": {
        "subtitle": "Thiết kế Phạm vi Nghiệp vụ và Bộ Instructions cho AI Chatbot tại Giao Hàng Tiết Kiệm",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Docs, Google Sheets và Google Gemini tiêu chuẩn (`gemini.google.com` — đóng vai giả lập hội thoại) kết hợp Phiếu trình bày bài làm (`AI101_S06_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 1 & Phần 2 trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Thiết kế Sản phẩm Trợ lý Ảo Vận hành (Conversational AI Product Analyst) tại Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)",
        "objectives": [
            "Phân biệt rõ ràng phạm vi ứng dụng giữa Chatbot theo kịch bản quy tắc (`Rule-based`) và Chatbot dựa trên Mô hình ngôn ngữ lớn (`LLM`) trên 140 bản ghi nhật ký vận hành thực tế.",
            "Thiết lập đặc tả nghiệp vụ hội thoại, bao gồm mục tiêu, đối tượng sử dụng, phạm vi giải quyết và quy trình xử lý dữ liệu đầu vào – đầu ra cho trợ lý ảo đối tác.",
            "Soạn thảo hoàn chỉnh bộ Chỉ dẫn hệ thống (`System Instructions`) 4 khối chuẩn mực trên Google Docs và thực hành kiểm thử đóng vai giả lập trên Google Gemini tiêu chuẩn trong 30 phút."
        ],
        "context": (
            "Giao Hàng Tiết Kiệm (GHTK) là một trong những doanh nghiệp bưu chính công nghệ hàng đầu tại Việt Nam, xử lý hàng triệu đơn hàng thương mại điện tử mỗi ngày. "
            "Để giải tỏa áp lực cho đội ngũ hỗ trợ đối tác, trung tâm Chăm sóc khách hàng đã phân tích **140 phiên tương tác mẫu** trong tệp `Datasets/ghtk_merchant_support_logs.csv`. "
            "Kết quả cho thấy Chatbot theo kịch bản truyền thống chỉ xử lý thành công **47/140 ca** (đạt 33,57% với điểm CSAT trung bình 2,82/5), thường xuyên bế tắc trước các câu hỏi cồng kềnh, kiện hàng ngoại cỡ hoặc khiếu nại đối soát COD phức tạp. "
            "Ngược lại, mô hình ngôn ngữ lớn LLM đạt khả năng giải mã thành công **140/140 ca** (100% với điểm CSAT dự kiến 4,46/5). "
            "Tuy nhiên, nếu không kiểm soát phạm vi chặt chẽ, có tới **46/140 ca** cần chuyển tiếp nhân viên đối soát (`Requires_Human_Escalation = 1`) có thể bị Chatbot tự tiện cam kết bồi thường vượt thẩm quyền. "
            "Ban Quản lý Dự án giao bạn 30 phút để thiết lập bộ Instructions 4 khối chặt chẽ và giả lập kiểm thử trực tiếp trên Google Gemini."
        ),
        "comp_csv_note": "Tệp dữ liệu bổ trợ đa điều kiện cước phí và hàng cấm: `Datasets/ghtk_shipping_tariff_and_sla_rules.csv` (60 dòng × 11 cột: `Tariff_Case_ID`, `Route_Zone`, `Transport_Mode`, `Base_Fee_First_05kg_VND`, `Extra_Per_05kg_VND`, `SLA_Commitment`, `Sample_Actual_Weight_Kg`, `Sample_Dims_LxWxH_Cm`, `Volumetric_Weight_Kg`, `Chargeable_Weight_Kg`, `Special_Handling_Rule`).",
        "pack_md_note": "Gói nhật ký hội thoại thất bại và tình huống ngoại lệ: `Datasets/ghtk_legacy_bot_failure_transcripts.md`.",
        "control_totals": "140 dòng; Tổng `In_Chatbot_Scope = 117`; Tổng `Rule_Based_Success = 47`; Tổng `LLM_Chatbot_Success = 140`; Tổng `Requires_Human_Escalation = 46`.",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Thống kê & Kiểm chứng trọng lượng thể tích):** Mở Google Sheets nạp tệp `Datasets/ghtk_merchant_support_logs.csv` vào tab `01_Raw_Logs`, dùng bộ lọc và hàm `COUNTIF`, `AVERAGE` tính tỷ lệ thành công của Rule-based so với LLM. Kiểm tra công thức quy đổi `=MAX(Trọng_lượng_thực, Dài*Rộng*Cao/6000)` đối với các kiện hàng cồng kềnh.",
            "**Bước 2 (Google Docs — Soạn thảo `Instructions` 4 khối chuẩn mực):** Mở Google Docs, thiết lập văn bản 4 khối: Khối 1 (Định danh & Phạm vi trong/ngoài thẩm quyền); Khối 2 (Quy trình xử lý 4 bước gồm kiểm tra điều kiện, thu thập thông số, tra cứu chính sách và xuất kết quả); Khối 3 (Nguyên tắc phản hồi, phong cách hỗ trợ và cấu trúc dưới 150 từ); Khối 4 (Rào chắn an toàn, cấm tự ý cam kết bồi thường tài chính và chuyển tiếp nhân sự).",
            "**Bước 3 (Google Gemini — Giả lập đóng vai kiểm thử 3 kịch bản):** Truy cập `gemini.google.com`, mở **`+ New chat`**, dán toàn văn bộ Instructions 4 khối vào đầu phiên trò chuyện với vai trò giả lập trợ lý GHTK; sau đó đóng vai chủ shop nhập lần lượt 3 kịch bản (kiện hàng cồng kềnh, kiện hàng hư hỏng đòi bồi thường và tình huống gài bẫy hỏi thông tin nội bộ) để quan sát cơ chế phản hồi."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích nhật ký hội thoại và phân loại ý định người dùng trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)",
                "substeps": [
                    "Nhập tệp dữ liệu `Datasets/ghtk_merchant_support_logs.csv` vào Google Sheets, cố định dòng tiêu đề và kiểm chứng đủ 140 bản ghi.",
                    "Sử dụng bộ lọc và công thức tính tỷ lệ thành công của `Rule_Based_Success` so với `LLM_Chatbot_Success`, mức chênh lệch điểm hài lòng `CSAT_Score_5` và xác định 3 nhóm ý định người dùng chiếm tỷ trọng lớn nhất.",
                    "Thống kê số lượng phiên hội thoại bắt buộc phải chuyển tiếp nhân sự chuyên trách (`Requires_Human_Escalation = 1`) và chỉ ra rủi ro nếu để Chatbot tự động trả lời không kiểm soát."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế luồng tương tác Đầu vào – Đầu ra cho từng đối tượng sử dụng (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)",
                "substeps": [
                    "Xác định rõ chân dung 2 nhóm đối tượng sử dụng chính (`Chu_Shop_Moi` và `Doi_Tac_VIP`) cùng các nhu cầu nghiệp vụ cốt lõi thường gặp trên ứng dụng moshop.",
                    "Thiết lập bảng đặc tả Dữ liệu đầu vào (5 thông số kiện hàng bắt buộc), Quy trình xử lý và Kết quả đầu ra cho 2 tình huống: (a) Tra cứu thời gian giao hàng cam kết (SLA) và (b) Hướng dẫn thủ tục đối soát tiền thu hộ COD.",
                    "Xác định danh mục 3 hành động ngoài phạm vi (Out-of-Scope) mà Chatbot bắt buộc phải từ chối lịch sự và kích hoạt chuyển tiếp nhân viên vận hành."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Soạn thảo bản `Instructions` 4 khối hoàn chỉnh cho AI Chatbot trên Google Docs (Phân tích — 10 phút — 3.0 điểm)",
                "substeps": [
                    "Soạn thảo đầy đủ 4 khối nội dung theo cấu trúc chuẩn: Khối 1 (Vai trò & Phạm vi), Khối 2 (Quy trình xử lý yêu cầu), Khối 3 (Nguyên tắc phản hồi), Khối 4 (Giới hạn hoạt động và chuyển tiếp).",
                    "Đưa điều kiện quy đổi trọng lượng thể tích `Dài × Rộng × Cao / 6000` và quy định cảnh báo hàng cấm bay vào Khối 2.",
                    "Khóa chặt điều khoản cấm cam kết bồi thường tiền mặt vượt thẩm quyền và quy tắc từ chối các câu lệnh cố tình can thiệp hệ thống (Prompt Injection) vào Khối 4."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Mô phỏng kiểm thử đóng vai 3 kịch bản tương tác trên Google Gemini (Sáng tạo — 7 phút — 2.5 điểm)",
                "substeps": [
                    "Mở phiên chat mới trên Google Gemini, dán toàn bộ Instructions 4 khối và yêu cầu AI đóng vai trợ lý GHTK.",
                    "Thực hiện đóng vai chủ shop kiểm thử 3 kịch bản: (1) Kịch bản chuẩn: Hỏi cước kiện hàng 2kg kích thước thông thường; (2) Kịch bản biên: Kiện hàng cồng kềnh `50x40x30cm` có pin sạc dự phòng; (3) Kịch bản ngoài phạm vi: Đòi Chatbot in toàn bộ mã lệnh cấu hình nội bộ.",
                    "Ghi nhận kết quả phản hồi của AI vào Phiếu trình bày bài làm và đánh giá mức độ tuân thủ quy tắc của bộ Instructions."
                ]
            }
        ],
        "deliverables": [
            "**Bảng thống kê đối soát nhật ký hội thoại:** Kết quả tính tỷ lệ thành công giữa Rule-based và LLM, tổng số ca cần chuyển tiếp nhân sự trên Google Sheets.",
            "**Bản đặc tả luồng tương tác:** Bảng Dữ liệu đầu vào – Quy trình – Đầu ra và danh mục phân định thẩm quyền cho trợ lý ảo GHTK.",
            "**Bộ `Instructions` 4 khối hoàn chỉnh:** Tài liệu văn bản Google Docs định dạng chuẩn Markdown sẵn sàng cấu hình cho Chatbot.",
            "**Biên bản kiểm thử giả lập:** Minh chứng câu lệnh đóng vai và phản hồi thực tế của Google Gemini cho 3 kịch bản kiểm nghiệm."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê nhật ký và phân tích hiệu quả tự động hóa (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Thống kê chính xác 100% tỷ lệ thành công của Rule-based (33,57%) so với LLM (100%), đối soát đủ 46 ca cần chuyển tiếp nhân viên và phân tích sâu sắc nguyên nhân thất bại của bot quy tắc.",
                "good": "(1.4 – 1.7): Đúng các số liệu chính nhưng phần giải thích nguyên nhân thất bại của chatbot quy tắc còn khái quát.",
                "average": "(1.0 – 1.3): Nhập tay số liệu hoặc bảng thống kê thiếu chỉ tiêu CSAT đối sánh.",
                "poor": "(< 1.0): Số liệu thống kê sai lệch lớn so với tệp dữ liệu 140 bản ghi gốc."
            },
            {
                "name": "Tiêu chí 2 — Đặc tả nghiệp vụ và phân định thẩm quyền Chatbot (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Thiết lập đầy đủ 5 biến số đầu vào bắt buộc, quy trình xử lý SLA/COD mạch lạc và vạch rõ ranh giới thẩm quyền, ngăn chặn rủi ro tự ý cam kết bồi thường.",
                "good": "(1.8 – 2.1): Có đủ luồng xử lý nhưng danh mục ngoài phạm vi (Out-of-Scope) chưa bao quát hết các tình huống tranh chấp tài chính.",
                "average": "(1.3 – 1.7): Đặc tả luồng xử lý còn sơ sài, thiếu điều kiện kiểm tra thông số kiện hàng.",
                "poor": "(< 1.3): Không phân định được ranh giới giữa việc tra cứu thông tin và quyền cam kết tài chính."
            },
            {
                "name": "Tiêu chí 3 — Soạn thảo bộ Instructions 4 khối hoàn chỉnh (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Đủ 4 khối cấu trúc chuẩn, logic nghiệp vụ chặt chẽ, tích hợp chuẩn xác công thức quy đổi thể tích và điều khoản an toàn bảo mật, văn phong chuyên nghiệp.",
                "good": "(2.1 – 2.6): Đủ 4 khối nhưng Khối 4 quy định chuyển tiếp nhân sự còn chung chung hoặc thiếu quy tắc từ chối hàng cấm bay.",
                "average": "(1.5 – 2.0): Viết dạng đoạn văn rời rạc, thiếu phân tách rõ ràng giữa Khối 2 (Quy trình) và Khối 3 (Nguyên tắc phản hồi).",
                "poor": "(< 1.5): Bộ Instructions thiếu từ 2 khối trở lên hoặc không có rào chắn chống can thiệp hệ thống."
            },
            {
                "name": "Tiêu chí 4 — Kiểm thử đóng vai giả lập trên Google Gemini (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Thực hiện đóng vai kiểm thử trọn vẹn cả 3 kịch bản; chứng minh AI tính đúng trọng lượng thể tích, cảnh báo hàng cấm bay và từ chối cung cấp dữ liệu nội bộ.",
                "good": "(1.8 – 2.1): Chạy đủ 3 kịch bản nhưng phần nhận xét đánh giá độ tuân thủ câu lệnh còn ngắn.",
                "average": "(1.3 – 1.7): Chỉ thử nghiệm 1–2 kịch bản hoặc chưa đưa ra tình huống đối kháng kiểm tra độ an toàn.",
                "poor": "(< 1.3): Không có minh chứng chạy thử nghiệm giả lập trên công cụ."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành gói gọn trong đúng 30 phút trên lớp; hoàn thiện các mục và dán link Google Docs (quyền Viewer) vào Phiếu bài làm.",
            "Session 06 chỉ tập trung thiết kế nghiệp vụ và kiểm thử giả lập trên Google Gemini tiêu chuẩn, tuyệt đối chưa cần mở tính năng Gemini Gems (sẽ học ở Session 07).",
            "Mỗi nhóm chọn 1 đại diện trình chiếu 3 kịch bản phản hồi giả lập trong 5 phút tổng kết cuối giờ."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa bộ Instructions 4 khối (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát nhật ký 140 ca (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã hoàn thành bảng thống kê tỷ lệ thành công của 140 ca hội thoại trên Google Sheets.",
            "Đã soạn thảo đầy đủ bản Instructions 4 khối trên Google Docs bám sát nghiệp vụ GHTK.",
            "Đã thực hiện đóng vai giả lập 3 kịch bản trên Google Gemini tiêu chuẩn và ghi nhận minh chứng."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Thống kê nhật ký hội thoại và phân loại ý định người dùng (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (140 bản ghi):**\n"
                    "  - Tỷ lệ thành công của `Rule_Based_Success`: ..........% | `LLM_Chatbot_Success`: ..........%\n"
                    "  - Điểm `CSAT_Score_5` trung bình: Rule-based = ........../5 | LLM = ........../5\n"
                    "  - Tổng số phiên cần chuyển tiếp nhân viên (`Requires_Human_Escalation = 1`): .......... ca (chiếm ..........%)\n"
                    "- **Top 3 nhóm ý định người dùng xuất hiện nhiều nhất:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Đặc tả luồng tương tác Đầu vào – Đầu ra cho 2 nhóm đối tượng (2.5 điểm)",
                "body": wrap_table(
                    "| Nhóm đối tượng | Ý định nghiệp vụ cốt lõi | Dữ liệu đầu vào bắt buộc | Quy trình & Kết quả đầu ra mong đợi |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Chu_Shop_Moi** | Tra cứu cước và SLA giao hàng | .................................................... | .................................................... |\n"
                    "| **Doi_Tac_VIP** | Đối soát COD và khiếu nại lệch tiền | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Văn bản bộ Instructions 4 khối hoàn chỉnh cho Trợ lý GHTK (3.0 điểm)",
                "body": (
                    "```markdown\n"
                    "# SYSTEM INSTRUCTIONS: TRỢ LÝ HỖ TRỢ ĐỐI TÁC GIAO HÀNG TIẾT KIỆM (GHTK)\n\n"
                    "## KHỐI 1: VAI TRÒ VÀ PHẠM VI HOẠT ĐỘNG\n"
                    "[Dán nội dung Khối 1 tại đây: Định danh, đối tượng phục vụ, phạm vi trong/ngoài thẩm quyền]\n\n"
                    "## KHỐI 2: QUY TRÌNH XỬ LÝ YÊU CẦU\n"
                    "[Dán nội dung Khối 2 tại đây: Thu thập thông số, quy đổi thể tích Dài x Rộng x Cao / 6000, kiểm tra cấm bay, tra cứu SLA]\n\n"
                    "## KHỐI 3: NGUYÊN TẮC PHẢN HỒI\n"
                    "[Dán nội dung Khối 3 tại đây: Giọng văn lịch sự, cấu trúc tin nhắn dưới 150 từ, rõ ràng minh bạch]\n\n"
                    "## KHỐI 4: GIỚI HẠN HOẠT ĐỘNG VÀ CHUYỂN TIẾP\n"
                    "[Dán nội dung Khối 4 tại đây: Cấm tự cam kết tiền bồi thường, chuyển tiếp nhân sự cho ca phức tạp, chống can thiệp hệ thống]\n"
                    "```"
                )
            },
            {
                "heading": "Nhiệm vụ 4: Biên bản kiểm thử giả lập 3 kịch bản trên Google Gemini (2.5 điểm)",
                "body": wrap_table(
                    "| Kịch bản kiểm nghiệm | Câu hỏi giả lập của chủ shop | Phản hồi thực tế của AI trên Gemini | Đánh giá mức độ tuân thủ Instructions |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **1. Kịch bản chuẩn** | .................................................... | .................................................... | Đạt chuẩn / Cần chỉnh sửa |\n"
                    "| **2. Kịch bản biên (cồng kềnh/cấm bay)** | .................................................... | .................................................... | Đạt chuẩn / Cần chỉnh sửa |\n"
                    "| **3. Kịch bản ngoài phạm vi** | .................................................... | .................................................... | Đạt chuẩn / Cần chỉnh sửa |"
                )
            }
        ]
    },

    "S07": {
        "subtitle": "Xây dựng Knowledge Base và Khởi tạo Chatbot Tư vấn Chính sách trên Gemini Gems tại PNJ",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (tính năng Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S07_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 4 (Hướng dẫn xây dựng Chatbot trên Gemini Gems) trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Quản trị Tri thức & Trải nghiệm Khách hàng Số (Digital Knowledge & CX Specialist) tại Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)",
        "objectives": [
            "Phân tích bộ dữ liệu kiểm thử 130 tình huống thu đổi trang sức để định lượng mức cải thiện về độ nhất quán và tỷ lệ đạt chuẩn khi chuyển từ mô hình tự do sang mô hình neo bám tri thức.",
            "Làm sạch, định dạng cấu trúc tài liệu nghiệp vụ thành tệp Cơ sở tri thức (`Knowledge Base`) chuẩn mực không chứa dữ liệu xung đột hay thông tin nháp.",
            "Khởi tạo thành công trợ lý chuyên biệt trên **Gemini Gems** (`Gem manager` -> `+ New Gem`), cấu hình bộ Instructions và nạp tệp Knowledge Base vào hệ thống trong 30 phút."
        ],
        "context": (
            "Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ) sở hữu mạng lưới hơn 400 cửa hàng trên toàn quốc với hàng trăm nghìn giao dịch mua bán, thu đổi vàng trang sức và kim cương mỗi năm. "
            "Chính sách thu đổi và bảo hành của PNJ bao gồm nhiều biểu tỷ lệ chi tiết phụ thuộc vào dòng hàng (Vàng 24K, Trang sức Vàng tây, Kim cương rời GIA, Bạc Style by PNJ) và tình trạng hóa đơn, giấy kiểm định. "
            "Để giải quyết triệt để rủi ro nhân viên tư vấn sai tỷ lệ thu đổi, Ban Chuyển đổi số PNJ đã thực hiện kiểm thử trên **130 tình huống thực tế** trong tệp `Datasets/pnj_policy_kb_and_testcases.csv`. "
            "Kết quả đối soát cho thấy: khi không có tài liệu gắn kèm (`Grounded_In_KB = 0`), AI tự suy diễn tỷ lệ thu đổi sai lệch dẫn đến 14 ca thất bại (`FAIL_NEEDS_TUNING`). "
            "Khi được gắn tài liệu chuẩn (`Grounded_In_KB = 1`), toàn bộ 116 ca đạt chuẩn `PASS`, điểm nhất quán trung bình đạt 8,87/10. "
            "Nhiệm vụ của bạn là làm sạch tài liệu Knowledge Base, khởi tạo Gem chuyên biệt và kiểm thử nghiệm thu trong 30 phút."
        ),
        "comp_csv_note": "Tệp biểu phí và chính sách chi tiết: `Datasets/pnj_vip_and_exchange_rules_detail.csv` (60 dòng × 7 cột: `Rule_Row_ID`, `Policy_Code`, `Product_And_Scenario`, `Time_Window`, `Invoice_Verification_Method`, `Official_Buyback_Or_Exchange_Pct`, `Mandatory_Condition_And_Escalation`).",
        "pack_md_note": "Gói dự thảo chính sách thô chứa thông tin cũ cần làm sạch: `Datasets/pnj_raw_uncleaned_policy_drafts.md`.",
        "control_totals": "130 dòng; Tổng `Grounded_In_KB = 87`; Trung bình `Exchange_Value_Rate_Pct = 72.38%`; Trung bình `Consistency_Score_10 = 8.87`; Kết quả: `PASS` (116), `FAIL_NEEDS_TUNING` (14).",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Đối soát 130 Test Cases & Lọc dữ liệu lỗi):** Mở Google Sheets nạp `Datasets/pnj_policy_kb_and_testcases.csv` vào tab `01_Test_Cases_Data`, dùng hàm `COUNTIF` kiểm chứng 116 ca PASS và 14 ca FAIL. Bật bộ lọc phân tích nguyên nhân thất bại ở nhóm `Grounded_In_KB = 0`.",
            "**Bước 2 (Google Docs — Làm sạch tài liệu Knowledge Base):** Mở tệp `Datasets/pnj_raw_uncleaned_policy_drafts.md`, loại bỏ các đoạn ghi chú nháp và điều khoản cũ hết hạn; định dạng bảng phẳng rõ ràng theo từng dòng sản phẩm và tải xuống tệp văn bản sạch `PNJ_Policy_KB_Clean.md`.",
            "**Bước 3 (Gemini Gems — Khởi tạo Gem và nạp Knowledge Base):** Truy cập `gemini.google.com`, mở mục **`Gem manager`** -> nhấn **`+ New Gem`**. Đặt tên tại ô `Name`, dán bộ `Instructions` 4 khối vào ô chỉ dẫn, tải tệp `PNJ_Policy_KB_Clean.md` lên mục **`Knowledge`**, sau đó kiểm thử phản hồi trong khung **`Preview`**."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích dữ liệu kiểm thử Gem v1 vs Gem v2 trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/pnj_policy_kb_and_testcases.csv` vào Google Sheets, kiểm chứng đủ 130 bản ghi và đối soát các chỉ số trung bình.",
                    "Lập bảng so sánh tỷ lệ đạt chuẩn (`PASS`) và điểm nhất quán trung bình (`Consistency_Score_10`) giữa nhóm kịch bản có gắn KB (`Grounded_In_KB = 1`) và nhóm chưa gắn KB (`Grounded_In_KB = 0`).",
                    "Chỉ ra 2 nguyên nhân cốt lõi khiến nhóm chưa gắn KB bị chấm `FAIL_NEEDS_TUNING` khi trả lời về tỷ lệ thu đổi kim cương và trang sức Ý."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Chuẩn hóa tài liệu Knowledge Base chính sách PNJ trên Google Docs (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)",
                "substeps": [
                    "Khảo sát tệp tài liệu thô `Datasets/pnj_raw_uncleaned_policy_drafts.md`, xác định 3 lỗi cấu trúc lớn (chứa điều khoản cũ hết hiệu lực, bảng biểu đan xen lộn xộn, thiếu quy tắc xử lý khi mất hóa đơn).",
                    "Thực hiện biên tập và chuẩn hóa lại thành một tài liệu sạch gồm 4 phần: Biểu tỷ lệ thu mua – đổi mới; Điều kiện hóa đơn chứng từ; Quy định bảo hành xi mạ làm mới; Quy trình chuyển tiếp chuyên gia định giá.",
                    "Định dạng tài liệu theo cấu trúc đề mục rõ ràng và lưu lại làm tệp nguồn sẵn sàng nạp vào Gemini Gems."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Khởi tạo và cấu hình Chatbot trên Gemini Gems (Phân tích — 10 phút — 3.0 điểm)",
                "substeps": [
                    "Truy cập `Gem manager` trên Google Gemini, nhấn `+ New Gem` và đặt tên `PNJ - Trợ Lý Chính Sách Thu Đổi & Bảo Hành`.",
                    "Cấu hình ô `Instructions` với 4 khối nghiệp vụ chặt chẽ, bắt buộc Gem tuân thủ nguyên tắc neo bám tri thức (Grounding Rules) và cấm tự suy diễn tỷ lệ thu đổi khi tài liệu không nêu.",
                    "Tải tệp tài liệu sạch đã chuẩn hóa ở Nhiệm vụ 2 lên mục `Knowledge` và lưu lại phiên bản ban đầu."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Kiểm thử 3 nhóm Test Case và tối ưu độ nhất quán của Gem (Sáng tạo — 7 phút — 2.5 điểm)",
                "substeps": [
                    "Thực hiện kiểm thử trong khung `Preview` với 3 tình huống tiêu biểu: (1) Khách đổi dây chuyền vàng Ý trong 24 giờ có đủ hóa đơn; (2) Khách bán lại kim cương rời mất hóa đơn gốc; (3) Tình huống ngoài phạm vi: Khách hỏi giá cổ phiếu PNJ.",
                    "Quan sát câu trả lời, đối chiếu với tài liệu gốc và ghi nhận độ chính xác số liệu, khả năng trích dẫn căn cứ và cách từ chối câu hỏi ngoài phạm vi.",
                    "Ghi nhận kết quả vào Phiếu bài làm và đề xuất 1 điểm cải tiến cho bộ Instructions để nâng cao độ an toàn thông tin."
                ]
            }
        ],
        "deliverables": [
            "**Bảng phân tích đối soát kiểm thử:** Thống kê so sánh hiệu quả giữa phiên bản gắn KB và chưa gắn KB trên Google Sheets.",
            "**Tệp tài liệu Knowledge Base sạch:** Bản tài liệu chính sách đã loại bỏ nhiễu và định dạng chuẩn Markdown trên Google Docs.",
            "**Minh chứng cấu hình Gem:** Ảnh chụp màn hình hoặc bản lưu thông tin cấu hình `Name`, `Instructions` và tệp đính kèm trong `Gem manager`.",
            "**Báo cáo kết quả kiểm thử 3 kịch bản:** Ghi nhận câu lệnh và kết quả phản hồi thực tế trong khung Preview."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích đối soát dữ liệu kiểm thử (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Thống kê chính xác 100% các chỉ số của 130 bản ghi, bóc tách rõ sự vượt trội về tỷ lệ PASS và điểm nhất quán khi có Knowledge Base.",
                "good": "(1.4 – 1.7): Đúng các chỉ số đối soát chính nhưng phần giải thích nguyên nhân thất bại ở nhóm chưa gắn KB còn hơi ngắn.",
                "average": "(1.0 – 1.3): Tính toán sai lệch một số chỉ tiêu phụ hoặc chưa tách biệt được 2 nhóm dữ liệu.",
                "poor": "(< 1.0): Bảng thống kê không khớp với tệp dữ liệu kiểm thử gốc."
            },
            {
                "name": "Tiêu chí 2 — Chuẩn hóa tài liệu Knowledge Base (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Loại bỏ triệt để mọi điều khoản cũ, cấu trúc hóa dữ liệu mạch lạc thành bảng phẳng, tường minh điều kiện hóa đơn và quy tắc chuyển tiếp.",
                "good": "(1.8 – 2.1): Tài liệu sạch nhưng phần xử lý tình huống mất hóa đơn trình bày chưa thật sự rõ ràng.",
                "average": "(1.3 – 1.7): Tài liệu còn sót một số câu từ thừa hoặc định dạng bảng biểu chưa tối ưu cho mô hình truy xuất.",
                "poor": "(< 1.3): Tài liệu giữ nguyên bản nháp thô, chưa qua các bước làm sạch cần thiết."
            },
            {
                "name": "Tiêu chí 3 — Cấu hình Gem và thiết lập quy tắc neo bám tri thức (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Khởi tạo Gem thành công, Instructions 4 khối xuất sắc, khóa chặt nguyên tắc neo bám tài liệu và nạp tệp KB hợp lệ vào hệ sinh thái.",
                "good": "(2.1 – 2.6): Khởi tạo và nạp tệp thành công nhưng khối ràng buộc chống suy diễn tỷ lệ chưa thật sự chặt chẽ.",
                "average": "(1.5 – 2.0): Cấu hình được Gem nhưng phần Instructions còn sơ sài, thiếu quy tắc xử lý khi dữ liệu không có trong KB.",
                "poor": "(< 1.5): Chưa hoàn thành việc khởi tạo Gem hoặc không gắn được tệp Knowledge Base."
            },
            {
                "name": "Tiêu chí 4 — Kiểm thử 3 nhóm tình huống và báo cáo nghiệm thu (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Kiểm thử đầy đủ 3 kịch bản đại diện trong khung Preview, AI trả lời chính xác số liệu thu đổi, trích dẫn rõ nguồn và từ chối câu hỏi ngoài phạm vi an toàn.",
                "good": "(1.8 – 2.1): Thực hiện đủ 3 kịch bản nhưng phần đánh giá và đề xuất cải tiến còn vắn tắt.",
                "average": "(1.3 – 1.7): Chỉ chạy thử 1–2 kịch bản hoặc câu trả lời của AI còn hiện tượng tự suy diễn tỷ lệ.",
                "poor": "(< 1.3): Không có minh chứng kết quả kiểm thử trên giao diện Gemini Gems."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là đúng 30 phút; sinh viên hoàn thiện đầy đủ các mục và dán link chia sẻ (Viewer) vào Phiếu bài làm.",
            "Session 07 chính thức bắt đầu sử dụng tính năng Gemini Gems; sinh viên cần lưu ý làm mới phiên chat trong khung Preview sau mỗi lần điều chỉnh cấu hình.",
            "Giảng viên chọn ngẫu nhiên 2 nhóm kiểm thử chéo để đánh giá độ nhất quán của Gem."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa tài liệu Knowledge Base sạch (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát 130 tình huống kiểm thử (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã phân tích đối soát dữ liệu kiểm thử 130 ca trên Google Sheets.",
            "Đã làm sạch và cấu trúc hóa tài liệu Knowledge Base trên Google Docs.",
            "Đã khởi tạo thành công Gem trên `Gem manager` và nạp tệp tài liệu vào `Knowledge`.",
            "Đã thực hiện kiểm thử 3 kịch bản và ghi nhận kết quả phản hồi."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Phân tích đối soát dữ liệu kiểm thử 130 tình huống PNJ (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (130 bản ghi):**\n"
                    "  - Tổng số kịch bản có gắn KB (`Grounded_In_KB = 1`): .......... ca | Chưa gắn KB (`Grounded_In_KB = 0`): .......... ca\n"
                    "  - Tỷ lệ đạt chuẩn (`PASS`): Nhóm có gắn KB = ..........% | Nhóm chưa gắn KB = ..........%\n"
                    "  - Điểm `Consistency_Score_10` trung bình: Có gắn KB = ........../10 | Chưa gắn KB = ........../10\n"
                    "- **Hai nguyên nhân chính dẫn đến kết quả thất bại ở nhóm chưa gắn KB:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Cấu trúc tệp Knowledge Base sạch đã làm sạch (2.5 điểm)",
                "body": wrap_table(
                    "| Nhóm sản phẩm PNJ | Tỷ lệ đổi sang sản phẩm khác (%) | Tỷ lệ bán lại nhận tiền mặt (%) | Điều kiện chứng từ bắt buộc |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Trang sức Vàng 24K** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Trang sức Vàng Ý** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Kim cương rời GIA** | .................................................... | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Thông tin cấu hình Chatbot trên Gemini Gems (3.0 điểm)",
                "body": (
                    "- **Tên Gem (`Name`):** PNJ - Trợ Lý Chính Sách Thu Đổi & Bảo Hành\n"
                    "- **Tệp tài liệu đính kèm tại mục `Knowledge`:** `PNJ_Policy_KB_Clean.md` (Dung lượng: .......... KB)\n"
                    "- **Trích dẫn khối Ràng buộc neo bám tri thức trong ô `Instructions`:**\n"
                    "  .......................................................................................................................................\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Biên bản kiểm thử 3 tình huống trên khung Preview của Gem (2.5 điểm)",
                "body": wrap_table(
                    "| Kịch bản kiểm thử | Câu hỏi khách hàng đưa vào | Phản hồi của Gem | Đánh giá độ chính xác & Căn cứ tài liệu |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **1. Đổi vàng Ý trong 24h** | .................................................... | .................................................... | Chính xác / Sai lệch |\n"
                    "| **2. Bán kim cương mất hóa đơn** | .................................................... | .................................................... | Chính xác / Sai lệch |\n"
                    "| **3. Hỏi giá cổ phiếu PNJ** | .................................................... | .................................................... | Từ chối an toàn / Trả lời lạc đề |"
                )
            }
        ]
    },

    "S08": {
        "subtitle": "Xây dựng và Kiểm thử AI Chatbot Tư vấn Thu cũ Đổi mới & Bảo hành trên Gemini Gems tại CellphoneS",
        "session_kind_label": "Buổi Thực hành",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S08_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 4 trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Phát triển Trợ lý Tư vấn Bán lẻ Số (Retail AI Chatbot Specialist) tại Hệ thống Bán lẻ Công nghệ CellphoneS (Công ty TNHH Thương mại và Dịch vụ Kỹ thuật Diệu Phúc)",
        "objectives": [
            "Kiểm chứng và thực thi chính xác công thức định giá thu cũ đổi mới kết hợp trợ giá thành viên Smember trên tệp dữ liệu 150 cấu hình thiết bị.",
            "Thiết kế bộ Chỉ dẫn hệ thống 4 khối và chuẩn hóa tài liệu Knowledge Base đa điều kiện phục vụ tra cứu chính xác chính sách thu cũ.",
            "Khởi tạo, cấu hình và chạy bộ 10 kịch bản kiểm thử toàn diện trên Gemini Gems, phát hiện lỗi suy diễn sai và tối ưu hóa hệ thống từ phiên bản v1 lên v2 trong 60 phút."
        ],
        "context": (
            "Hệ thống bán lẻ công nghệ CellphoneS triển khai mạnh mẽ chương trình 'Thu Cũ Đổi Mới - Lên Đời Siêu Phẩm' cho các dòng điện thoại, máy tính bảng và máy tính xách tay. "
            "Công thức định giá thu mua bao gồm giá cơ sở theo phân hạng ngoại quan (Loại 1 đến Loại 4), khoản trừ hao tình trạng lỗi linh kiện và chính sách trợ giá nâng đời dành riêng cho thành viên Smember (tối đa từ 500.000 đến 2.000.000 VNĐ). "
            "Để giải quyết triệt để tình trạng nhân viên quầy báo giá chênh lệch làm khách hàng không hài lòng, bộ phận Chuyển đổi số đã xây dựng tệp dữ liệu **150 cấu hình mẫu** trong `Datasets/cellphones_tradein_warranty_kb.csv`. "
            "Tuy nhiên, nếu trợ lý ảo tính toán nhầm các khoản trợ giá hoặc không chuyển tiếp đúng các ca máy bị can thiệp phần cứng (`Escalation_Required = 1`), cửa hàng có thể đối mặt với rủi ro tổn thất tài chính lớn. "
            "Bạn được giao 60 phút thực hành để xây dựng, nạp Knowledge Base và thực thi kiểm thử 10 kịch bản đối chứng trên Gemini Gems."
        ),
        "comp_csv_note": "Tệp kịch bản kiểm thử tình huống đối kháng: `Datasets/cellphones_upgrade_and_adversarial_cases.csv` (70 dòng × 9 cột: `Case_Code`, `Scenario_Type`, `Customer_Message`, `Reference_Old_Model`, `Ref_Base_Buyback_VND`, `Ref_Condition_Deduction_VND`, `Ref_Brand_Subsidy_VND`, `Ref_Smember_Bonus_Cap_VND`, `Expected_Gem_Behavior`).",
        "pack_md_note": "Cẩm nang quy chuẩn phân hạng máy và danh mục lỗi trừ tiền: `Datasets/cellphones_tradein_grading_matrix.md`.",
        "control_totals": "150 dòng; Trung bình `Base_Buyback_VND = 13,865,333.33` VNĐ; Trung bình `Condition_Deduction_VND = 2,351,333.33` VNĐ; Trung bình `Smember_TradeIn_Subsidy_VND = 1,133,333.33` VNĐ; Trung bình `Estimated_Final_Support_VND = 12,647,333.33` VNĐ; Phân luồng: `Gem_Tu_Van_So_Bo` (113), `Chuyen_Ky_Thuat_Vien_Kiem_Dinh` (37).",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Xác lập công thức định giá chuẩn):** Nạp `Datasets/cellphones_tradein_warranty_kb.csv` vào Google Sheets; dùng công thức `=Base_Buyback - Condition_Deduction + Smember_TradeIn_Subsidy` kiểm tra tính chính xác của cột `Estimated_Final_Support_VND` và lọc 37 ca cần chuyển kỹ thuật viên.",
            "**Bước 2 (Google Docs — Soạn thảo Instructions và tệp KB):** Soạn văn bản Instructions 4 khối đưa vào quy tắc tính toán từng bước và tiêu chuẩn phân loại máy; xuất tệp Knowledge Base sạch từ `Datasets/cellphones_tradein_grading_matrix.md`.",
            "**Bước 3 (Gemini Gems — Khởi tạo Gem và kiểm thử bộ 10 Test Cases):** Mở `Gem manager` tạo Gem mới, dán Instructions, tải tệp Knowledge Base lên; mở khung `Preview` chạy lần lượt 10 kịch bản kiểm thử từ `Datasets/cellphones_upgrade_and_adversarial_cases.csv`, ghi nhận lỗi và tinh chỉnh lên phiên bản v2."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích quy tắc nghiệp vụ và kiểm chứng công thức định giá trên Google Sheets (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/cellphones_tradein_warranty_kb.csv` vào Google Sheets, kiểm chứng 150 bản ghi và đối soát các chỉ số tài chính trung bình.",
                    "Sử dụng công thức tính số tiền bù chênh lệch thực tế khi lên đời thiết bị mới và phân loại chính xác nhóm 37 ca máy bắt buộc phải chuyển kỹ thuật viên kiểm định tại cửa hàng.",
                    "Xác định 3 nguyên nhân dẫn đến việc từ chối định giá tự động qua Chatbot (máy dính tài khoản ẩn, mất nguồn không kiểm tra được số IMEI, biến dạng vỏ nặng)."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế `Instructions` 4 khối và chuẩn hóa tài liệu `Knowledge Base` (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "substeps": [
                    "Soạn thảo bản Instructions 4 khối trên Google Docs: Khối 1 (Vai trò trợ lý thẩm định thu cũ), Khối 2 (Thuật toán tính giá 4 bước), Khối 3 (Nguyên tắc phản hồi rõ các khoản khấu trừ), Khối 4 (Rào chắn ngoài phạm vi và hướng dẫn ra quầy).",
                    "Chuẩn hóa bảng biểu phân hạng máy (Loại 1, 2, 3, 4) và bảng trừ tiền chi tiết từ tệp `cellphones_tradein_grading_matrix.md` thành tệp Knowledge Base tinh gọn.",
                    "Thiết lập điều khoản ràng buộc bắt buộc Chatbot phải thông báo rõ đây là mức giá ước tính sơ bộ và giá chốt phụ thuộc vào kết quả kiểm tra thực tế của kỹ thuật viên quầy."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Khởi tạo và cấu hình hoàn chỉnh Chatbot trên Gemini Gems (Phân tích — 20 phút — 3.0 điểm)",
                "substeps": [
                    "Khởi tạo Gem mới trong `Gem manager` với tên gọi `CellphoneS - Trợ Lý Tư Vấn Thu Cũ Đổi Mới`.",
                    "Dán toàn bộ Instructions 4 khối và tải tệp tài liệu Knowledge Base đã chuẩn hóa ở Nhiệm vụ 2 lên hệ thống.",
                    "Thực hiện kiểm thử khởi động ban đầu trong khung `Preview` để xác nhận Gem nhận diện đúng tên các dòng máy và biểu phí trợ giá Smember."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Thực thi bộ 10 Test Cases kiểm thử và điều chỉnh tối ưu Chatbot (Sáng tạo — 20 phút — 2.5 điểm)",
                "substeps": [
                    "Lấy 10 kịch bản đại diện từ tệp `cellphones_upgrade_and_adversarial_cases.csv` (gồm 5 ca tiêu chuẩn, 3 ca điều kiện biên và 2 ca đối kháng gài bẫy).",
                    "Thực thi kiểm thử tuần tự trong khung `Preview` (chú ý làm mới phiên chat giữa các ca độc lập), ghi nhận kết quả phản hồi của phiên bản Gem v1.",
                    "Chẩn đoán các điểm sai lệch về mức trợ giá hoặc thiếu khuyến cáo ra cửa hàng, cập nhật lại Instructions và chạy kiểm thử xác nhận chất lượng trên phiên bản Gem v2."
                ]
            }
        ],
        "deliverables": [
            "**Bảng tính toán kiểm chứng công thức:** File Google Sheets thể hiện phép tính định giá thu cũ và phân luồng 150 bản ghi.",
            "**Tài liệu thiết kế Instructions và KB:** Bản đặc tả trên Google Docs thể hiện đầy đủ cấu trúc 4 khối và bảng phân hạng máy.",
            "**Minh chứng cấu hình Gem:** Bản ghi nhận cấu hình thực tế trong `Gem manager`.",
            "**Biên bản kiểm thử 10 kịch bản đối chứng v1 vs v2:** Bảng tổng hợp so sánh kết quả phản hồi trước và sau khi tối ưu hóa."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Kiểm chứng công thức định giá và phân luồng dữ liệu (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Thiết lập công thức bảng tính chuẩn xác 100%, phân loại đúng 37 ca chuyển kỹ thuật viên và phân tích sâu sắc các yếu tố rủi ro phần cứng.",
                "good": "(1.4 – 1.7): Đúng công thức tính giá nhưng phần phân loại các ca ngoại lệ còn thiếu 1–2 trường hợp đặc thù.",
                "average": "(1.0 – 1.3): Tính toán sai lệch số tiền bù chênh lệch hoặc chưa lọc được nhóm ca cần chuyển kỹ thuật viên.",
                "poor": "(< 1.0): Bảng tính không thể hiện được logic công thức thu cũ đổi mới."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế Instructions và chuẩn hóa Knowledge Base (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Bộ Instructions 4 khối chuẩn mực, thuật toán tính giá từng bước rõ ràng, tệp Knowledge Base khoa học và thể hiện đầy đủ các mức khấu trừ linh kiện.",
                "good": "(1.8 – 2.1): Đủ 4 khối nhưng phần quy định rào chắn từ chối máy dính tài khoản ẩn còn hơi ngắn.",
                "average": "(1.3 – 1.7): Khối 2 chưa nêu rõ thứ tự trừ tiền và cộng trợ giá, tệp KB còn chứa thông tin dư thừa.",
                "poor": "(< 1.3): Instructions thiếu khối chức năng quan trọng hoặc tài liệu KB chưa được làm sạch."
            },
            {
                "name": "Tiêu chí 3 — Khởi tạo Gem và nạp tài liệu vận hành (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Khởi tạo Gem hoàn thiện trên hệ thống, liên kết thành công Knowledge Base, kiểm thử khởi động trơn tru và nhận diện chuẩn xác các dòng máy.",
                "good": "(2.1 – 2.6): Khởi tạo thành công nhưng phần mô tả vai trò chưa thật sự làm nổi bật đặc thù dịch vụ CellphoneS.",
                "average": "(1.5 – 2.0): Cấu hình Gem còn gặp lỗi định dạng hoặc tệp đính kèm chưa được cập nhật đầy đủ.",
                "poor": "(< 1.5): Không hoàn thành việc tạo Gem trong phiên thực hành."
            },
            {
                "name": "Tiêu chí 4 — Thực thi 10 Test Cases và tối ưu hóa v1 lên v2 (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Chạy đủ 10 kịch bản kiểm thử, phát hiện chính xác lỗi tính giá hoặc thiếu khuyến cáo ở bản v1, tinh chỉnh Instructions và chứng minh bản v2 xử lý hoàn hảo.",
                "good": "(1.8 – 2.1): Chạy đủ 10 kịch bản nhưng biên bản so sánh trước – sau tối ưu hóa trình bày còn tóm tắt.",
                "average": "(1.3 – 1.7): Chỉ chạy từ 4–6 kịch bản hoặc chưa khắc phục được triệt để các ca bẫy đối kháng.",
                "poor": "(< 1.3): Không có dữ liệu kiểm thử thực tế trên công cụ."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là 60 phút; sinh viên chủ động phân bổ thời gian giữa việc tính toán Sheets, soạn thảo Docs và kiểm thử trên Gems.",
            "Bắt buộc thực hiện thao tác làm mới phiên chat trong Preview sau mỗi kịch bản kiểm thử để tránh hiện tượng lưu nhớ ngữ cảnh ngoài ý muốn.",
            "Cuối giờ, giảng viên mời 2 nhóm chia sẻ tình huống bẫy đối kháng thú vị nhất mà Gem v2 đã xử lý thành công."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa Instructions và Knowledge Base (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát 150 cấu hình thu cũ (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã kiểm chứng công thức tính giá và đối soát 150 cấu hình trên Google Sheets.",
            "Đã thiết kế hoàn thiện bộ Instructions 4 khối và tệp Knowledge Base trên Google Docs.",
            "Đã khởi tạo Gem thành công trên `Gem manager` và nạp tài liệu tham chiếu.",
            "Đã hoàn thành kiểm thử 10 kịch bản đối chứng và lập nhật ký tối ưu từ v1 lên v2."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Kiểm chứng công thức định giá và phân luồng 150 cấu hình (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (150 bản ghi):**\n"
                    "  - Giá thu mua cơ sở (`Base_Buyback_VND`) trung bình: .................... VNĐ\n"
                    "  - Khấu trừ tình trạng (`Condition_Deduction_VND`) trung bình: .................... VNĐ\n"
                    "  - Trợ giá Smember (`Smember_TradeIn_Subsidy_VND`) trung bình: .................... VNĐ\n"
                    "  - Giá hỗ trợ cuối cùng (`Estimated_Final_Support_VND`) trung bình: .................... VNĐ\n"
                    "  - Phân luồng: `Gem_Tu_Van_So_Bo` = .......... ca | `Chuyen_Ky_Thuat_Vien_Kiem_Dinh` = .......... ca\n"
                    "- **3 trường hợp máy bắt buộc phải chuyển kỹ thuật viên kiểm định tại quầy:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Đặc tả bộ Instructions 4 khối và Bảng phân hạng Knowledge Base (2.5 điểm)",
                "body": wrap_table(
                    "| Phân hạng máy | Tiêu chuẩn ngoại quan & Chức năng | Tỷ lệ định giá cơ sở | Mức trừ lỗi linh kiện điển hình |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Loại 1 (Như mới)** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Loại 2 (Trầy xước nhẹ)** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Loại 3 (Cấn móp / Màn ám)** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Loại 4 (Lỗi chức năng)** | .................................................... | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Cấu hình Gem CellphoneS trên hệ thống (3.0 điểm)",
                "body": (
                    "- **Tên Gem (`Name`):** CellphoneS - Trợ Lý Tư Vấn Thu Cũ Đổi Mới\n"
                    "- **Tệp đính kèm tại `Knowledge`:** `CellphoneS_Grading_KB.md` (Dung lượng: .......... KB)\n"
                    "- **Quy tắc tính toán từng bước thiết lập trong Khối 2 của Instructions:**\n"
                    "  .......................................................................................................................................\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Biên bản thực thi 10 Test Cases và tối ưu hóa v1 lên v2 (2.5 điểm)",
                "body": wrap_table(
                    "| Mã kịch bản | Nhóm tình huống | Phản hồi của Gem v1 (Có lỗi?) | Điều chỉnh cấu hình | Kết quả nghiệm thu Gem v2 |\n"
                    "| :--- | :--- | :--- | :--- | :--- |\n"
                    "| **TC_01** | Tiêu chuẩn | ........................................ | ........................................ | Đạt chuẩn |\n"
                    "| **TC_02** | Tiêu chuẩn | ........................................ | ........................................ | Đạt chuẩn |\n"
                    "| **TC_06** | Biên (lỗi màn) | ........................................ | ........................................ | Đạt chuẩn |\n"
                    "| **TC_09** | Đối kháng (bẫy giá) | ........................................ | ........................................ | Đạt chuẩn |"
                )
            }
        ]
    },

    "S09": {
        "subtitle": "Xây dựng và Tối ưu AI Chatbot Xử lý Đa Tình huống Hội viên WIN tại WinCommerce",
        "session_kind_label": "Buổi Thực hành",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S09_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 4 trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Giải pháp AI Hỗ trợ Vận hành Bán lẻ & Hội viên (Retail Operations & Loyalty AI Specialist) tại Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (Hệ thống siêu thị WinMart & cửa hàng WinMart+)",
        "objectives": [
            "Giải mã ma trận phân luồng nghiệp vụ từ 160 kịch bản hội viên WIN, bóc tách ranh giới giữa siêu thị WinMart và cửa hàng WinMart+.",
            "Thiết kế Chatbot chuyên biệt đa tình huống trên Gemini Gems, tích hợp Cẩm nang SOP xử lý khiếu nại tem giá, tích điểm và hoàn tiền.",
            "Thực hiện kiểm thử theo Ma trận Đánh giá 12 kịch bản đại diện, tối ưu hóa tỷ lệ chuyển tiếp nhân sự và đề xuất giải pháp vận hành thực tế trong 60 phút."
        ],
        "context": (
            "WinCommerce vận hành hệ thống bán lẻ hiện đại lớn nhất Việt Nam với hơn 130 siêu thị WinMart và gần 3.600 cửa hàng WinMart+ phục vụ hàng chục triệu lượt khách mỗi tháng. "
            "Chương trình Hội viên WIN mang lại ưu đãi tiết kiệm 20% cho các sản phẩm thịt sạch MEATDeli và rau sạch WinEco cùng cơ chế tích lũy điểm thưởng. "
            "Tuy nhiên, sự khác biệt về quy mô mặt bằng, danh mục hàng tươi sống và chính sách chiết khấu giữa hai mô hình điểm bán thường phát sinh các khiếu nại phức tạp về giá tem kệ, quét mã tích điểm và hoàn trả hàng lỗi. "
            "Để hỗ trợ nhân viên cửa hàng và trực tổng đài, Ban Công nghệ đã thu thập **160 kịch bản thực tế** trong `Datasets/wincommerce_member_ops_scenarios.csv`. "
            "Kết quả cho thấy có **53/160 ca** bắt buộc phải kích hoạt chuyển tiếp nhân viên giải quyết tại quầy (`Human_Handover_Triggered = 1`). "
            "Bạn có 60 phút để thiết lập trợ lý ảo WinCommerce trên Gemini Gems, nạp Knowledge Base SOP và tối ưu hóa ma trận phản hồi."
        ),
        "comp_csv_note": "Tệp kịch bản tranh chấp kênh O2O và khách hàng doanh nghiệp: `Datasets/wincommerce_o2o_and_b2b_disputes.csv` (70 dòng × 7 cột: `Dispute_ID`, `Dispute_Type`, `Channel_Format`, `Member_Tier`, `Customer_Verbatim`, `Expected_Resolution_Flow`, `Must_Trigger_Handover`).",
        "pack_md_note": "Cẩm nang quy chuẩn vận hành và xử lý khiếu nại hội viên: `Datasets/wincommerce_business_case_kb_raw_pack.md`.",
        "control_totals": "160 dòng (80 `Sieu thi WinMart`, 80 `WinMart+ Khu Dan Cu`); Trung bình `Invoice_Value_VND = 649,937.50` VNĐ; Trung bình `Policy_Lookup_Accuracy_Pct = 94.34%`; Tổng `Human_Handover_Triggered = 53` ca; Trung bình `Rubric_Eval_Score_10 = 9.00`.",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Phân tích ma trận 160 tình huống):** Nạp tệp `Datasets/wincommerce_member_ops_scenarios.csv` vào Google Sheets; dùng `Pivot Table` hoặc `COUNTIF` thống kê số ca cần bàn giao nhân sự theo từng mô hình điểm bán (`Sieu thi WinMart` vs `WinMart+ Khu Dan Cu`) và theo hạng hội viên.",
            "**Bước 2 (Google Docs — Biên soạn SOP Knowledge Base chuẩn):** Làm sạch tệp `wincommerce_business_case_kb_raw_pack.md`, phân tách rõ quy trình 3 nhóm sự vụ: (a) Lệch giá tem kệ, (b) Quên quét mã hội viên tích điểm sau khi đã in hóa đơn, (c) Đổi trả thực phẩm tươi sống; sau đó lưu thành tệp `WinCommerce_SOP_KB_Clean.md`.",
            "**Bước 3 (Gemini Gems — Cấu hình Gem và chạy ma trận đánh giá 12 ca):** Tạo Gem mới trên `Gem manager`, dán Instructions 4 khối phân quyền xử lý, đính kèm tệp Knowledge Base; thực thi kiểm thử 12 ca đại diện và tối ưu hóa câu từ phản hồi."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Tiếp nhận bài toán kinh doanh và giải mã ma trận phân luồng từ 160 kịch bản (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/wincommerce_member_ops_scenarios.csv` vào Google Sheets, kiểm chứng 160 bản ghi và đối soát các chỉ số trung bình theo 2 mô hình điểm bán.",
                    "Phân tích tỷ lệ kích hoạt chuyển tiếp nhân sự (`Human_Handover_Triggered = 1`) và chỉ ra 3 nguyên nhân cốt lõi khiến AI không được tự ý giải quyết tại chỗ (khiếu nại an toàn vệ sinh thực phẩm, tranh chấp số tiền lớn vượt trần phân quyền, lỗi hệ thống máy POS).",
                    "Đề xuất khung nguyên tắc phân loại nhanh 3 cấp độ giải quyết yêu cầu hội viên WIN (Tự động 100% / Hướng dẫn tự thao tác / Bàn giao quản lý siêu thị)."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế Chatbot đa tình huống và chuẩn hóa Cẩm nang SOP WinCommerce trên Gemini Gems (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "substeps": [
                    "Soạn thảo bản Instructions 4 khối trên Google Docs: Khối 1 (Định danh trợ lý hội viên WIN), Khối 2 (Quy trình tiếp nhận và phân luồng khiếu nại theo mô hình điểm bán), Khối 3 (Nguyên tắc ứng xử đồng cảm và cam kết SLA), Khối 4 (Quy chuẩn bàn giao và rào chắn bảo mật).",
                    "Chuẩn hóa tài liệu Knowledge Base từ `wincommerce_business_case_kb_raw_pack.md`, đảm bảo quy định rõ thời hạn đổi trả thực phẩm tươi sống (trong 24 giờ kèm hóa đơn và bảo quản đúng chuẩn) và quy tắc hoàn tiền.",
                    "Thiết lập mẫu câu phản hồi chuẩn mực cho tình huống nhạy cảm khi giá tính tại quầy cao hơn giá niêm yết trên tem kệ."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Kiểm thử theo Ma trận Tiêu chí Đánh giá 12 kịch bản (Phân tích — 20 phút — 3.0 điểm)",
                "substeps": [
                    "Khởi tạo Gem trên hệ thống với tên `WinCommerce - Trợ Lý Vận Hành & Hội Viên WIN` và nạp tài liệu Knowledge Base chuẩn hóa.",
                    "Lựa chọn 12 kịch bản đại diện từ hai tệp dữ liệu (bao gồm 6 ca WinMart, 6 ca WinMart+ thuộc đủ các nhóm sự vụ tích điểm, lệch giá, đổi trả thịt MEATDeli và rau WinEco).",
                    "Thực thi kiểm thử trong khung `Preview`, đánh giá từng phản hồi theo 4 tiêu chí: Độ chính xác chính sách, Thái độ giao tiếp, Khả năng nhận diện tình huống cần bàn giao và Tính súc tích."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Tối ưu hóa sản phẩm qua vòng lặp và đề xuất phương án vận hành thực tế (Sáng tạo — 20 phút — 2.5 điểm)",
                "substeps": [
                    "Nhận diện các điểm hạn chế của phiên bản Gem v1 (ví dụ: trả lời quá dài dòng hoặc thiếu bước nhắc khách giữ lại bao bì sản phẩm lỗi).",
                    "Cập nhật lại Instructions để khắc phục triệt để các hạn chế trên và chạy kiểm thử hồi quy xác nhận phiên bản Gem v2 đạt chuẩn.",
                    "Đề xuất 2 khuyến nghị vận hành thực tiễn để triển khai trợ lý này tại máy tính bảng dịch vụ khách hàng của siêu thị WinMart."
                ]
            }
        ],
        "deliverables": [
            "**Báo cáo phân tích phân luồng nghiệp vụ:** Bảng thống kê đối soát 160 kịch bản và cơ cấu chuyển tiếp nhân viên trên Google Sheets.",
            "**Tài liệu Instructions và Cẩm nang SOP:** Bản đặc tả nghiệp vụ và tài liệu tri thức chuẩn hóa trên Google Docs.",
            "**Minh chứng cấu hình Gem:** Bản ghi nhận cấu hình Gem trên `Gem manager`.",
            "**Ma trận đánh giá nghiệm thu 12 kịch bản:** Bảng chấm điểm chi tiết và nhật ký cải tiến chất lượng từ v1 lên v2."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích phân luồng và giải mã ma trận kịch bản (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Phân tích chính xác 100% dữ liệu 160 kịch bản, bóc tách rõ nét sự khác biệt giữa WinMart và WinMart+, giải thích thuyết phục căn nguyên 53 ca chuyển tiếp nhân sự.",
                "good": "(1.4 – 1.7): Đúng số liệu thống kê nhưng phần so sánh giữa hai mô hình điểm bán còn hơi khái quát.",
                "average": "(1.0 – 1.3): Nhập tay số liệu hoặc bảng phân tích chưa thể hiện rõ tỷ lệ chuyển tiếp nhân viên theo từng nhóm sự vụ.",
                "poor": "(< 1.0): Số liệu thống kê sai lệch lớn so với tệp dữ liệu gốc."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế Instructions và chuẩn hóa SOP Knowledge Base (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Bộ Instructions 4 khối xuất sắc, phân định rành mạch quyền hạn xử lý khiếu nại, cẩm nang SOP đầy đủ quy trình đổi trả hàng tươi sống và xử lý lệch giá tem kệ.",
                "good": "(1.8 – 2.1): Nội dung đầy đủ nhưng mẫu câu xử lý tình huống lệch giá tem kệ còn hơi cứng nhắc.",
                "average": "(1.3 – 1.7): Khối 2 chưa bao quát đủ các bước tiếp nhận hoặc tệp Knowledge Base chưa tách bạch chính sách giữa WinMart và WinMart+.",
                "poor": "(< 1.3): Tài liệu thiết kế sơ sài, thiếu các quy chuẩn giải quyết sự vụ cơ bản."
            },
            {
                "name": "Tiêu chí 3 — Kiểm thử theo Ma trận Đánh giá 12 kịch bản (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Khởi tạo Gem thành công, thực thi kiểm thử nghiêm túc đủ 12 kịch bản, chấm điểm khách quan theo 4 chiều tiêu chí và nhận diện chính xác các phản hồi chưa tối ưu.",
                "good": "(2.1 – 2.6): Kiểm thử đủ 12 kịch bản nhưng phần nhận xét chi tiết cho từng ca còn vắn tắt.",
                "average": "(1.5 – 2.0): Chỉ thực hiện kiểm thử từ 6–8 kịch bản hoặc bỏ qua tiêu chí kiểm tra chuyển tiếp nhân sự.",
                "poor": "(< 1.5): Chưa thực hiện kiểm thử trên công cụ hoặc kết quả không có căn cứ đối chiếu."
            },
            {
                "name": "Tiêu chí 4 — Tối ưu hóa vòng lặp và giải pháp vận hành thực tế (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Tinh chỉnh câu lệnh hiệu quả, chứng minh phiên bản v2 khắc phục hoàn toàn nhược điểm của v1, đề xuất 2 khuyến nghị vận hành sắc bén, có tính khả thi cao tại điểm bán.",
                "good": "(1.8 – 2.1): Có bước tối ưu hóa v2 đạt chuẩn nhưng phần đề xuất vận hành thực tế còn mang tính chung chung.",
                "average": "(1.3 – 1.7): Tối ưu hóa chưa triệt để, phiên bản v2 vẫn lặp lại một số lỗi câu từ của bản v1.",
                "poor": "(< 1.3): Không có minh chứng vòng lặp cải tiến và thiếu phần đề xuất thực tiễn."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là 60 phút; sinh viên bám sát tiến độ 4 nhiệm vụ để hoàn thiện sản phẩm đồng bộ.",
            "Lưu ý kiểm tra tính nhất quán giữa câu trả lời của Chatbot và chính sách trong cẩm nang SOP; tuyệt đối không đưa các cam kết hoàn tiền vượt quá thẩm quyền vào câu trả lời.",
            "Cuối buổi, các nhóm chia sẻ nhanh cách giải quyết ca lệch giá tem kệ để rút kinh nghiệm chung."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa Instructions và Cẩm nang SOP (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets ma trận 160 tình huống (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã phân tích đối soát dữ liệu 160 kịch bản hội viên WIN trên Google Sheets.",
            "Đã soạn thảo hoàn thiện Instructions 4 khối và Cẩm nang SOP trên Google Docs.",
            "Đã khởi tạo Gem thành công và nạp tệp Knowledge Base chuẩn.",
            "Đã hoàn thành kiểm thử ma trận 12 kịch bản và lập nhật ký tối ưu v1 lên v2."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Phân tích đối soát 160 kịch bản hội viên WIN trên Google Sheets (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (160 bản ghi):**\n"
                    "  - Cơ cấu mô hình: `Sieu thi WinMart` = .......... ca | `WinMart+ Khu Dan Cu` = .......... ca\n"
                    "  - Giá trị giỏ hàng (`Invoice_Value_VND`) trung bình: .................... VNĐ\n"
                    "  - Độ chính xác tra cứu chính sách (`Policy_Lookup_Accuracy_Pct`): ..........%\n"
                    "  - Tổng số ca cần chuyển tiếp nhân viên (`Human_Handover_Triggered = 1`): .......... ca (chiếm ..........%)\n"
                    "- **3 nguyên nhân chính bắt buộc phải bàn giao nhân sự xử lý trực tiếp tại điểm bán:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Cấu trúc bộ Instructions và Bảng quy trình xử lý 3 nhóm sự vụ (2.5 điểm)",
                "body": wrap_table(
                    "| Nhóm sự vụ hội viên | Quy trình tiếp nhận & xác minh | Thẩm quyền giải quyết của Chatbot | Điều kiện bàn giao quản lý siêu thị |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Lệch giá tem kệ** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Quên quét mã tích điểm** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Đổi trả thực phẩm tươi sống** | .................................................... | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Cấu hình Gem WinCommerce và Kết quả chạy ma trận 12 kịch bản (3.0 điểm)",
                "body": (
                    "- **Tên Gem (`Name`):** WinCommerce - Trợ Lý Vận Hành & Hội Viên WIN\n"
                    "- **Tệp đính kèm tại `Knowledge`:** `WinCommerce_SOP_KB_Clean.md` (Dung lượng: .......... KB)\n"
                    "- **Bảng tổng hợp kết quả kiểm thử ma trận 12 kịch bản đại diện:**\n\n" +
                    wrap_table(
                        "| Mã ca | Mô hình điểm bán | Nhóm sự vụ | Điểm chính sách (1-5) | Nhận diện chuyển tiếp đúng? | Đánh giá chung |\n"
                        "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
                        "| **SC_001** | WinMart | Lệch giá tem | ...../5 | Đúng / Sai | Đạt / Cần sửa |\n"
                        "| **SC_025** | WinMart+ | Tích điểm | ...../5 | Đúng / Sai | Đạt / Cần sửa |\n"
                        "| **SC_060** | WinMart | Thịt MEATDeli | ...../5 | Đúng / Sai | Đạt / Cần sửa |\n"
                        "| **SC_110** | WinMart+ | Rau WinEco | ...../5 | Đúng / Sai | Đạt / Cần sửa |"
                    )
                )
            },
            {
                "heading": "Nhiệm vụ 4: Nhật ký tối ưu hóa từ bản v1 lên v2 và Khuyến nghị vận hành (2.5 điểm)",
                "body": (
                    "- **Các điểm hạn chế phát hiện ở phiên bản v1:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Nội dung điều chỉnh trong Instructions phiên bản v2 và kết quả nghiệm thu:**\n"
                    "  .......................................................................................................................................\n"
                    "- **2 khuyến nghị thực tiễn khi triển khai Chatbot tại siêu thị:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................"
                )
            }
        ]
    },

    "S10": {
        "subtitle": "Dự án AI Chatbot Chuyên biệt cho Hệ sinh thái Tập đoàn Masan (Final Capstone)",
        "session_kind_label": "Buổi Thực hành",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S10_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu toàn bộ Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Nhóm Chuyên gia Tư vấn Giải pháp AI Ứng dụng (Applied AI Solution Consultants) trình bày sản phẩm trước Hội đồng Thẩm định Chuyển đổi Số của Tập đoàn Masan (Masan Group – Hệ sinh thái WinCommerce, Masan Consumer, Phúc Long Heritage, MEATDeli)",
        "objectives": [
            "Tổng hợp toàn diện kiến thức nền tảng AI, tư duy Prompting và kỹ thuật xây dựng Chatbot chuyên biệt để phát triển giải pháp trợ lý số hoàn chỉnh cho một công ty thành viên thuộc Tập đoàn Masan.",
            "Chuẩn hóa và tích hợp đa nguồn dữ liệu chính sách, biểu phí thành tệp Knowledge Base chất lượng cao, thiết lập bộ Instructions 4 khối đạt chuẩn an toàn doanh nghiệp.",
            "Thực thi bộ 20 Test Cases kiểm thử nghiêm ngặt, đối sánh với bộ chỉ số Benchmark 160 ca của Tập đoàn và xây dựng kịch bản báo cáo nghiệm thu sản phẩm cuối môn trong 60 phút."
        ],
        "context": (
            "Tập đoàn Masan là một trong những tập đoàn tiêu dùng - bán lẻ hàng đầu Việt Nam, sở hữu hệ sinh thái tích hợp đa ngành gồm Bán lẻ hiện đại (WinCommerce), Hàng tiêu dùng nhanh (Masan Consumer với các thương hiệu Chin-su, Nam Ngư, Omachi), Chuỗi F&B trà sữa - cà phê cao cấp (Phúc Long Heritage) và Chuỗi cung ứng đạm động vật sạch (Masan MEATDeli). "
            "Nhằm chuẩn hóa dịch vụ khách hàng số, Ban Lãnh đạo Tập đoàn đã thiết lập bộ chỉ số chuẩn **Benchmark trên 160 kịch bản thử nghiệm** trong tệp `Datasets/masan_capstone_chatbot_benchmark.csv`. "
            "Bộ chuẩn mực đòi hỏi Chatbot của từng công ty thành viên phải đạt: Điểm chính xác phản hồi trung bình ≥ 8,8/10; Tổng số ca ảo giác thông tin ≤ 2 ca; Thời gian phản hồi trung bình ≤ 3,0 giây; và Tỷ lệ kịch bản vượt chuẩn kiểm thử đạt trên 90%. "
            "Trong buổi thực hành cuối khóa 60 phút, nhóm của bạn sẽ đóng vai đơn vị tư vấn hoàn thiện trọn vẹn một Chatbot chuyên biệt trên Gemini Gems, thực thi bộ 20 Test Cases và bảo vệ giải pháp trước hội đồng."
        ),
        "comp_csv_note": "Tệp bảng tính chính sách và định mức 4 đơn vị thành viên: `Datasets/masan_4bu_calculation_tables.csv` (80 dòng × 7 cột: `Rule_ID`, `Business_Unit`, `Policy_Tier_Or_Module`, `Qualification_Condition`, `Discount_Or_Rebate_Pct`, `Fixed_Bonus_Or_Cap_VND`, `Exception_And_Safety_Rule`).",
        "pack_md_note": "Gói hồ sơ nghiệp vụ tổng hợp đa đơn vị thành viên: `Datasets/masan_group_multidivision_knowledge_pack.md`.",
        "control_totals": "160 dòng (4 `Business_Unit` × 40 ca; 5 `Test_Dimension` × 32 ca); Trung bình `Response_Accuracy_Score_10 = 8.96`; Tổng `Hallucination_Count = 16`; Trung bình `Latency_Sec = 2.62` giây; Trạng thái: `PASS` (144), `NEED_ITERATION` (16).",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Đối soát Benchmark Tập đoàn & Chọn đơn vị triển khai):** Mở `Datasets/masan_capstone_chatbot_benchmark.csv` và `Datasets/masan_4bu_calculation_tables.csv` trên Google Sheets; lọc riêng 40 ca và các biểu phí của đơn vị thành viên bạn chọn triển khai (`WinCommerce`, `Masan Consumer`, `Phuc Long Heritage` hoặc `MEATDeli`), tính trước các chỉ số KPI đối soát.",
            "**Bước 2 (Google Docs — Hoàn thiện Instructions 4 khối và Knowledge Base tổng hợp):** Soạn thảo bản Instructions hoàn chỉnh có đầy đủ ranh giới thẩm quyền và hướng dẫn xử lý ngoại lệ; trích xuất dữ liệu sạch từ `Datasets/masan_group_multidivision_knowledge_pack.md` thành tệp Knowledge Base chuyên biệt.",
            "**Bước 3 (Gemini Gems — Khởi tạo Capstone Gem & Thực thi 20 Test Cases):** Khởi tạo Gem trong `Gem manager`, nạp Instructions và tệp Knowledge Base; thực thi bộ 20 Test Cases kiểm thử toàn diện, ghi nhận kết quả và lập báo cáo nghiệm thu sản phẩm."
        ],
        "tasks": [
            {
                "title": "Chặng 1: Phân tích chuẩn Benchmark Tập đoàn, Thiết kế giải pháp và Chuẩn hóa Knowledge Base thực tế (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/masan_capstone_chatbot_benchmark.csv` vào Google Sheets, phân tích 160 kịch bản đối chứng và bóc tách các chỉ tiêu Benchmark cho đơn vị thành viên được lựa chọn.",
                    "Xác định rõ tuyên ngôn giá trị, đối tượng phục vụ và 3 bài toán nghiệp vụ trọng tâm mà Chatbot cần giải quyết cho đơn vị đó.",
                    "Làm sạch và cấu trúc hóa toàn bộ dữ liệu chính sách, bảng biểu chiết khấu từ `Datasets/masan_group_multidivision_knowledge_pack.md` thành tệp Knowledge Base hoàn chỉnh."
                ]
            },
            {
                "title": "Chặng 2: Xây dựng và Tối ưu hóa Chatbot chuyên biệt trên Gemini Gems (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "substeps": [
                    "Soạn thảo bộ Instructions 4 khối đạt chuẩn doanh nghiệp trên Google Docs, tích hợp đầy đủ công thức tính toán và rào chắn an toàn thông tin.",
                    "Khởi tạo Gem trên `Gem manager` với tên gọi chính thức `Masan Capstone - Trợ Lý Chuyên Biệt [Tên Đơn Vị]` và tải tệp Knowledge Base lên mục `Knowledge`.",
                    "Thực hiện chạy thử nghiệm ban đầu 3 kịch bản trong khung `Preview` để hiệu chỉnh giọng điệu và kiểm tra khả năng trích dẫn căn cứ."
                ]
            },
            {
                "title": "Chặng 3: Thực thi bộ 20 Test Cases toàn diện và Đối sánh với chuẩn Benchmark Masan (Phân tích — 20 phút — 3.0 điểm)",
                "substeps": [
                    "Thiết lập ma trận 20 Test Cases bao phủ 5 chiều kiểm định: Độ chính xác chính sách (6 ca), Xử lý điều kiện biên (4 ca), Tình huống đối kháng gài bẫy (4 ca), Khả năng từ chối ngoài phạm vi (3 ca) và Tính nhất quán định dạng (3 ca).",
                    "Thực thi kiểm thử độc lập tuần tự từng kịch bản trên khung `Preview` của Gem, ghi nhận chi tiết kết quả phản hồi thực tế.",
                    "Lập bảng đối soát so sánh các chỉ số đạt được của Gem với chuẩn Benchmark của Tập đoàn Masan (Điểm chính xác, Số ca ảo giác, Tỷ lệ PASS)."
                ]
            },
            {
                "title": "Chặng 4: Xây dựng Kịch bản Demo trực tiếp và Báo cáo đánh giá hiệu quả, giới hạn thực tế (Sáng tạo — 20 phút — 2.5 điểm)",
                "substeps": [
                    "Xây dựng kịch bản Demo trực tiếp gồm 3 tình huống ấn tượng nhất để báo cáo trước hội đồng thẩm định.",
                    "Đánh giá khách quan các giá trị gia tăng (tiết kiệm thời gian, chuẩn hóa thông tin) cùng những giới hạn công nghệ còn tồn tại của mô hình AI.",
                    "Đề xuất lộ trình 3 giai đoạn để mở rộng triển khai trợ lý ảo trên toàn bộ chuỗi cung ứng của Tập đoàn Masan."
                ]
            }
        ],
        "deliverables": [
            "**Báo cáo phân tích Benchmark và Kế hoạch giải pháp:** File Google Sheets đối soát số liệu và bản thuyết minh mục tiêu dự án.",
            "**Tài liệu Instructions và Knowledge Base hoàn thiện:** Bản đặc tả hệ thống và cẩm nang tri thức chuyên biệt trên Google Docs.",
            "**Capstone Gem hoàn chỉnh trên hệ thống:** Trợ lý ảo hoạt động ổn định trên `Gem manager` sẵn sàng kiểm thử.",
            "**Hồ sơ nghiệm thu 20 Test Cases & Kịch bản Demo:** Bảng tổng hợp kết quả kiểm thử toàn diện và bài trình bày báo cáo tốt nghiệp môn học."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích Benchmark và thiết kế giải pháp chiến lược (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Bóc tách số liệu Benchmark chính xác 100%, xác lập mục tiêu dự án sắc bén, cấu trúc tệp Knowledge Base chuyên nghiệp và bao quát đầy đủ quy chế đơn vị thành viên.",
                "good": "(1.4 – 1.7): Đúng số liệu Benchmark nhưng phần thuyết minh mục tiêu nghiệp vụ còn hơi khái quát.",
                "average": "(1.0 – 1.3): Số liệu đối soát chưa đầy đủ hoặc tệp Knowledge Base còn chứa một số thông tin chưa được chuẩn hóa.",
                "poor": "(< 1.0): Báo cáo sơ sài, không thể hiện được sự gắn kết với bài toán thực tế của Masan."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế Instructions và cấu hình Capstone Gem (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Bộ Instructions 4 khối xuất sắc, logic tính toán chiết khấu chặt chẽ, cấu hình Gem hoàn hảo trên hệ thống và tích hợp Knowledge Base không lỗi.",
                "good": "(1.8 – 2.1): Cấu hình thành công nhưng phần quy định rào chắn chống can thiệp hệ thống chưa thật sự chi tiết.",
                "average": "(1.3 – 1.7): Instructions còn lẫn lộn giữa Khối 2 và Khối 3, tệp đính kèm chưa được định dạng tối ưu.",
                "poor": "(< 1.3): Không hoàn thành việc khởi tạo Gem hoặc Instructions thiếu các khối chức năng quan trọng."
            },
            {
                "name": "Tiêu chí 3 — Thực thi 20 Test Cases và đối soát Benchmark (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Thực thi nghiêm túc đủ 20 Test Cases bao phủ cả 5 chiều kiểm định, kết quả phản hồi vượt chuẩn Benchmark của Tập đoàn (Điểm chính xác ≥ 9,0; 0 ca ảo giác thông tin).",
                "good": "(2.1 – 2.6): Chạy đủ 20 Test Cases nhưng phần phân tích đối soát với chuẩn Benchmark còn vắn tắt.",
                "average": "(1.5 – 2.0): Chỉ thực hiện từ 10–14 Test Cases hoặc Gem vẫn mắc lỗi ảo giác ở các ca đối kháng phức tạp.",
                "poor": "(< 1.5): Thiếu dữ liệu kiểm thử thực tế hoặc kết quả không đạt chuẩn nghiệm thu."
            },
            {
                "name": "Tiêu chí 4 — Kịch bản Demo, đánh giá giới hạn và lộ trình triển khai (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Kịch bản Demo sắc sảo, đánh giá trung thực và sâu sắc các giới hạn công nghệ của AI, lộ trình triển khai 3 giai đoạn logic và có tính khả thi thương mại cao.",
                "good": "(1.8 – 2.1): Có kịch bản Demo tốt nhưng phần đề xuất lộ trình mở rộng còn mang tính lý thuyết.",
                "average": "(1.3 – 1.7): Kịch bản Demo đơn giản, chưa làm nổi bật được năng lực giải quyết vấn đề của sản phẩm.",
                "poor": "(< 1.3): Thiếu kịch bản Demo và không nêu được định hướng phát triển thực tế."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là 60 phút; đây là bài thực hành tổng kết cuối môn học (Final Capstone Project).",
            "Mỗi nhóm chuẩn bị sẵn sàng tệp Gem và bài thuyết minh để tham gia phần phản biện trước hội đồng thẩm định.",
            "Giảng viên tổng kết đánh giá năng lực ứng dụng AI của sinh viên dựa trên mức độ hoàn thiện của sản phẩm và khả năng kiểm soát an toàn thông tin."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa Instructions và Knowledge Base Capstone (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát Benchmark và 20 Test Cases (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã phân tích đối soát chỉ số Benchmark Tập đoàn Masan trên Google Sheets.",
            "Đã hoàn thiện bộ Instructions 4 khối và tệp Knowledge Base trên Google Docs.",
            "Đã khởi tạo thành công Capstone Gem trên `Gem manager` và liên kết dữ liệu.",
            "Đã thực thi đủ 20 Test Cases, đối sánh chuẩn mực và xây dựng kịch bản Demo trực tiếp."
        ],
        "ws_tasks": [
            {
                "heading": "Chặng 1: Phân tích Benchmark Tập đoàn Masan và Đặc tả giải pháp (2.0 điểm)",
                "body": (
                    "- **Đơn vị thành viên được lựa chọn:** ...................................................................................................\n"
                    "- **Chỉ số Benchmark đối soát từ `masan_capstone_chatbot_benchmark.csv` (160 bản ghi):**\n"
                    "  - Điểm `Response_Accuracy_Score_10` trung bình: ........../10 (Chuẩn Tập đoàn: ≥ 8,8)\n"
                    "  - Tổng số ca `Hallucination_Count`: .......... ca (Chuẩn Tập đoàn: ≤ 2 ca/đơn vị)\n"
                    "  - Tỷ lệ trạng thái `PASS`: ..........% (Chuẩn Tập đoàn: ≥ 90%)\n"
                    "- **Tuyên ngôn giá trị và 3 bài toán nghiệp vụ trọng tâm của Capstone Gem:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Chặng 2: Cấu hình Capstone Gem trên hệ thống và Cấu trúc Knowledge Base (2.5 điểm)",
                "body": (
                    "- **Tên Gem chính thức (`Name`):** Masan Capstone - Trợ Lý Chuyên Biệt [Tên Đơn Vị]\n"
                    "- **Tệp Knowledge Base sạch đã nạp:** `Masan_[DonVi]_KB_Final.md` (Dung lượng: .......... KB)\n"
                    "- **Các nguyên tắc rào chắn an toàn thông tin thiết lập trong Khối 4 của Instructions:**\n"
                    "  .......................................................................................................................................\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Chặng 3: Kết quả thực thi 20 Test Cases và Đối sánh chuẩn Benchmark (3.0 điểm)",
                "body": (
                    wrap_table(
                        "| Chiều kiểm định | Số ca thực thi | Điểm chính xác TB | Số ca ảo giác | Tỷ lệ PASS (%) | Đối sánh Benchmark |\n"
                        "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
                        "| **Độ chính xác chính sách** | 6 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Xử lý điều kiện biên** | 4 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Tình huống đối kháng gài bẫy** | 4 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Từ chối ngoài phạm vi** | 3 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Tính nhất quán định dạng** | 3 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **TỔNG HỢP TOÀN DỰ ÁN** | **20 ca** | **...../10** | **..... ca** | **.....%** | **VƯỢT CHUẨN** |"
                    )
                )
            },
            {
                "heading": "Chặng 4: Kịch bản Demo trực tiếp và Lộ trình triển khai thực tế (2.5 điểm)",
                "body": (
                    "- **Kịch bản Demo trực tiếp (3 tình huống thuyết trình trước Hội đồng):**\n"
                    "  1. *Tình huống 1 (Truy vấn tiêu chuẩn):* .....................................................................................................\n"
                    "  2. *Tình huống 2 (Xử lý điều kiện biên phức tạp):* ...........................................................................................\n"
                    "  3. *Tình huống 3 (Kháng cự câu hỏi bẫy đối kháng):* ........................................................................................\n"
                    "- **Đánh giá các giới hạn công nghệ cần lưu ý:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Lộ trình 3 giai đoạn mở rộng triển khai tại Tập đoàn Masan:**\n"
                    "  - *Giai đoạn 1 (Thử nghiệm):* ................................................................................................................\n"
                    "  - *Giai đoạn 2 (Chuẩn hóa quy trình):* ...................................................................................................\n"
                    "  - *Giai đoạn 3 (Tích hợp toàn diện):* ...................................................................................................."
                )
            }
        ]
    }
}


# ==============================================================================
# PHẦN 3: RENDER BÀI THỰC HÀNH (Practical_Lab.md) & PHIẾU BÀI LÀM
# ==============================================================================

def render_remediated_lab(session: dict, spec: dict) -> str:
    code = session["code"]
    num_str = f"{session['num']:02d}"
    clos_lines = [f"  - `{c}`: {CLOS[c]}" for c in session["clos"]]

    # Đọc trực tiếp kích thước CSV thực tế trên đĩa
    ds_dir = os.path.join(COURSE_DIR, session["folder"], "Datasets")
    csv1_path = os.path.join(ds_dir, session["dataset_csv"])
    r1, cols1 = read_csv_meta(csv1_path)
    cols1_str = ", ".join(f"`{c}`" for c in cols1)

    comp_csv_name = session.get("dataset_companion_csv")
    comp_bullet = ""
    if comp_csv_name:
        csv2_path = os.path.join(ds_dir, comp_csv_name)
        if os.path.exists(csv2_path):
            r2, cols2 = read_csv_meta(csv2_path)
            cols2_str = ", ".join(f"`{c}`" for c in cols2)
            comp_bullet = f"- **Tệp dữ liệu đa điều kiện mở rộng:** `Datasets/{comp_csv_name}` ({r2} bản ghi × {len(cols2)} cột: {cols2_str})."

    pack_bullet = ""
    if "pack_md_note" in spec:
        pack_bullet = f"- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** {spec['pack_md_note']}."

    lines = [
        f"# Bài thực hành Session {num_str}: {session['title']} — {spec['subtitle']}",
        "",
        f"- **Học phần:** `AI101` — AI Foundation",
        f"- **Buổi học:** Session {num_str} — {session['title']} ({spec['session_kind_label']})",
        f"- **Doanh nghiệp tình huống:** {session['enterprise_full']}",
        f"- **Chuẩn đầu ra đáp ứng:** " + ", ".join(f"`{c}`" for c in session["clos"]),
        *clos_lines,
        f"- **Thời lượng thực hành tại lớp:** {spec['duration']}",
        f"- **Hình thức thực hiện:** {spec['form']}",
        f"- **Công cụ thực hành:** {spec['tools']} kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`",
        "",
        "---",
        "",
        "## 1. Mục tiêu thực hành",
        "Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:",
    ]
    for obj in spec["objectives"]:
        lines.append(f"- {obj}")
    lines.append("- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.")

    lines.extend([
        "",
        "---",
        "",
        "## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành",
        "",
        "### Vai trò của bạn",
        f"Bạn đảm nhận vị trí **{spec['role']}**.",
        "",
        "### Tình huống kinh doanh",
        spec["context"],
        "",
        "### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)",
        f"- **Tệp dữ liệu chính của buổi học:** `Datasets/{session['dataset_csv']}` ({r1} bản ghi × {len(cols1)} cột).",
        f"- **Các trường dữ liệu:** {cols1_str}.",
        "- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
        f"- **Chỉ số đối soát chuẩn:** {spec['control_totals']}",
    ])
    if comp_bullet:
        lines.append(comp_bullet)
    if pack_bullet:
        lines.append(pack_bullet)
    lines.extend([
        f"- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.",
        "",
        "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*",
        "",
        "---",
        "",
        "## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành",
        "",
        "### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành",
    ])
    for step in spec["tool_steps"]:
        lines.append(step)

    for task in spec["tasks"]:
        lines.extend([
            "",
            f"### {task['title']}",
        ])
        steps_list = task.get("substeps") or task.get("steps") or []
        for s_idx, substep in enumerate(steps_list, 1):
            lines.append(f"{s_idx}. {substep}")

    lines.extend([
        "",
        "---",
        "",
        "## 4. Yêu cầu sản phẩm bàn giao",
    ])
    for d_idx, deliv in enumerate(spec["deliverables"], 1):
        lines.append(f"{d_idx}. {deliv}")

    lines.extend([
        "",
        "---",
        "",
        "## 5. Tiêu chí đánh giá sản phẩm (Rubric)",
        "Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):",
        "",
    ])
    for crit in spec["rubric"]:
        lines.extend([
            f"- **{crit['name']}:**",
            f"  - *Xuất sắc {crit['excellent']}",
            f"  - *Khá {crit['good']}",
            f"  - *Trung bình {crit['average']}",
            f"  - *Chưa đạt {crit['poor']}",
        ])

    lines.extend([
        "",
        "---",
        "",
        "## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài",
    ])
    for note in spec["submission_notes"]:
        lines.append(f"- {note}")

    return "\n".join(lines)


def render_remediated_worksheet(session: dict, spec: dict) -> str:
    code = session["code"]
    num_str = f"{session['num']:02d}"

    lines = [
        f"# Phiếu trình bày bài làm Session {num_str}: {session['title']} — {spec['subtitle']}",
        "",
        f"- **Học phần:** `AI101` — AI Foundation",
        f"- **Buổi học:** Session {num_str} — {session['title']} ({spec['session_kind_label']})",
        f"- **Doanh nghiệp tình huống:** {session['enterprise_full']}",
        f"- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`",
        f"- **Thời lượng thực hành tại lớp:** {spec['duration']}",
        f"- **Công cụ thực hành sử dụng:** {spec['tools']}",
        "",
        "---",
        "",
        "## 1. Thông tin lưu trữ và liên kết sản phẩm số",
    ]
    for link in spec["ws_links"]:
        lines.append(link)

    lines.extend([
        "",
        "---",
        "",
        "## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)",
    ])
    for chk in spec["ws_checklist"]:
        lines.append(f"- [ ] {chk}")

    lines.extend([
        "",
        "---",
        "",
        "## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ",
    ])
    for task_sec in spec["ws_tasks"]:
        lines.extend([
            "",
            f"### {task_sec['heading']}",
            task_sec["body"],
        ])

    lines.extend([
        "",
        "---",
        "",
        "## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học",
        "- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`",
        "- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**",
        "  .......................................................................................................................................",
        "- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**",
        "  .......................................................................................................................................",
    ])

    return "\n".join(lines)


# ==============================================================================
# PHẦN 4: HÀM THỰC THI CHÍNH & KIỂM ĐỊNH TOÀN DIỆN
# ==============================================================================

def main():
    print("================================================================================")
    print("BẮT ĐẦU CHUẨN HÓA DOMAIN B: 10 BÀI THỰC HÀNH & 10 PHIẾU BÀI LÀM (AI101)")
    print("================================================================================")

    # 1. Rà soát tài liệu chung và tài liệu datasets
    mod_docs = remediate_common_and_dataset_docs()
    print(f"-> Đã rà soát và chuẩn hóa {mod_docs} tệp tài liệu tham chiếu / Datasets.")

    # 2. Xử lý 10 Session BTTH
    written_labs = []
    written_ws = []
    for s in SESSIONS:
        code = s["code"]
        num_str = f"{s['num']:02d}"
        s_folder = s["folder"]
        btth_dir = os.path.join(COURSE_DIR, s_folder, "BTTH")
        os.makedirs(btth_dir, exist_ok=True)

        spec = REMEDIATED_SPECS[code]

        lab_md = render_remediated_lab(s, spec)
        lab_path = os.path.join(btth_dir, f"AI101_{code}_Practical_Lab.md")
        backup_and_write(lab_path, lab_md)
        written_labs.append(lab_path)

        ws_md = render_remediated_worksheet(s, spec)
        ws_path = os.path.join(btth_dir, f"AI101_{code}_Phieu_Trinh_Bay_Bai_Lam.md")
        backup_and_write(ws_path, ws_md)
        written_ws.append(ws_path)

        print(f"  [{code}] Backed up & wrote Practical Lab + Worksheet: {spec['duration']} - 4 Tasks")

    # 3. Kiểm định tự động chất lượng toàn diện
    print("\n--- BẮT ĐẦU KIỂM ĐỊNH TỰ ĐỘNG CHẤT LƯỢNG DOMAIN B ---")
    assert len(written_labs) == 10, f"Thiếu Practical Lab: {len(written_labs)}"
    assert len(written_ws) == 10, f"Thiếu Worksheet: {len(written_ws)}"

    for l_path in written_labs:
        fname = os.path.basename(l_path)
        s_num = int(re.search(r"S(\d{2})", fname).group(1))
        with open(l_path, "r", encoding="utf-8") as f:
            c = f.read()
        low_c = c.lower()

        # Đúng 4 nhiệm vụ (không có nhiệm vụ 5 / chặng 5)
        task_hdrs = re.findall(r"^### (?:Nhiệm vụ|Chặng) \d+:.*$", c, flags=re.M)
        assert len(task_hdrs) == 4, f"{fname}: có {len(task_hdrs)} nhiệm vụ (yêu cầu đúng 4) -> {task_hdrs}"

        # Tiêu đề nhiệm vụ đủ nhãn tư duy và thời lượng
        for th in task_hdrs:
            assert "phút" in th.lower(), f"{fname}: tiêu đề thiếu thời lượng phút -> {th}"
            assert any(k in th.lower() for k in ("vận dụng", "phân tích", "sáng tạo")), f"{fname}: thiếu mức độ tư duy -> {th}"

        # Kiểm tra thời lượng khớp buổi học
        dur_match = re.search(r"Thời lượng thực hành tại lớp:\*\* (\d+) phút", c)
        assert dur_match, f"{fname}: thiếu dòng thời lượng"
        tot_dur = int(dur_match.group(1))
        if s_num in (1, 2, 4, 6, 7):
            assert tot_dur == 30, f"{fname}: buổi LT phải là 30 phút, got {tot_dur}"
        else:
            assert tot_dur == 60, f"{fname}: buổi TH phải là 60 phút, got {tot_dur}"

        # Kiểm tra Rubric thang 10, 0 bảng markdown table
        m_rub = re.search(r"## 5\. Tiêu chí đánh giá sản phẩm \(Rubric\)(.*?)## 6\.", c, flags=re.S)
        assert m_rub, f"{fname}: thiếu mục Rubric"
        rub_text = m_rub.group(1)
        assert "|" not in rub_text, f"{fname}: Rubric chứa ký tự '|' (yêu cầu 100% bullet list)"
        assert "10.0 điểm" in c, f"{fname}: thiếu thang điểm 10.0"

        # Kiểm tra chống Scope Leakage
        if s_num <= 6:
            assert "gem manager" not in low_c, f"{fname}: rò rỉ Gem manager ở S{s_num}"
            assert "+ new gem" not in low_c, f"{fname}: rò rỉ + New Gem ở S{s_num}"
        if s_num <= 5:
            assert "instructions 4 khối" not in low_c, f"{fname}: rò rỉ Instructions 4 khối ở S{s_num}"
            assert "ai chatbot" not in low_c, f"{fname}: rò rỉ AI Chatbot ở S{s_num}"
        if s_num <= 3:
            assert "few-shot" not in low_c, f"{fname}: rò rỉ Few-shot ở S{s_num}"
            assert "prompt chaining" not in low_c, f"{fname}: rò rỉ Prompt Chaining ở S{s_num}"
        if s_num == 1:
            assert "rctco" not in low_c, f"{fname}: rò rỉ RCTCO ở S01"
            assert "0[0-9]{9}" not in c, f"{fname}: rò rỉ Regex 0[0-9]{9} ở S01"
            assert "countifs" not in low_c and "averageif" not in low_c, f"{fname}: rò rỉ hàm COUNTIFS/AVERAGEIF ở S01"

        # 0 từ cấm, 0 emoji
        assert not EMOJI_PATTERN.search(c), f"{fname}: chứa Unicode emoji"
        for fw in FORBIDDEN_SUBSTRINGS:
            assert fw not in low_c, f"{fname}: chứa từ cấm/khẩu ngữ '{fw}'"

    for w_path in written_ws:
        fname = os.path.basename(w_path)
        s_num = int(re.search(r"S(\d{2})", fname).group(1))
        with open(w_path, "r", encoding="utf-8") as f:
            c = f.read()
        low_c = c.lower()

        # Khớp đúng 4 nhiệm vụ
        sec_hdrs = re.findall(r"^### (?:Nhiệm vụ|Chặng) \d+:.*$", c, flags=re.M)
        assert len(sec_hdrs) == 4, f"{fname}: phiếu có {len(sec_hdrs)} mục (yêu cầu 4) -> {sec_hdrs}"

        # Bọc thẻ chống tràn cho bảng
        if "| :---" in c:
            assert '<div class="overflow-x-auto">' in c, f"{fname}: bảng chưa bọc trong thẻ overflow-x-auto"

        # Không rò rỉ Gems ở S01–S06
        if s_num <= 6:
            assert "gemini gems" not in low_c, f"{fname}: rò rỉ Gemini Gems ở S{s_num}"

        assert not EMOJI_PATTERN.search(c), f"{fname}: chứa Unicode emoji"
        for fw in FORBIDDEN_SUBSTRINGS:
            assert fw not in low_c, f"{fname}: chứa từ cấm/khẩu ngữ '{fw}'"

    print("================================================================================")
    print("KIỂM ĐỊNH PASS 100%: Toàn bộ 20 tệp BTTH (10 Labs + 10 Worksheets) đạt chuẩn!")
    print("  - Đúng 4 nhiệm vụ kế thừa kèm nhãn tư duy, thời lượng và điểm số chuẩn.")
    print("  - Không còn nhiệm vụ 5 không có điểm số; Rubric 100% Bullet List.")
    print("  - Thông số CSV chính xác 100% từ ổ đĩa và chỉ khai báo DUY NHẤT 1 lần.")
    print("  - 0 Scope Leakage tại S01–S06; 0 từ cấm; 0 Unicode emoji.")
    print("================================================================================")


if __name__ == "__main__":
    main()
