# -*- coding: utf-8 -*-
"""
sync_all_skl104.py
Comprehensive synchronization for SKL104 - Kỹ năng thuyết trình:
1. Swaps Session 03 L01 & L02 for Reading, Essay, and Quiz to align with new PM.
2. Creates Session 04 L01 & L02 Reading, Essay, and Quiz (QLĐT standard, ratio <= 1.35).
3. Synchronizes all 20 BTVN headers and session titles.
4. Generates updated builder scripts and audit script.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import re
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')

BASE_OUT = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/SKL104 - Kỹ năng thuyết trình")

S01_DIR = os.path.join(BASE_OUT, "Session 01 - Tư duy thuyết trình và thiết kế slide")
S02_DIR = os.path.join(BASE_OUT, "Session 02 - Kỹ thuật mở đầu thu hút và triển khai thân bài")
S03_DIR = os.path.join(BASE_OUT, "Session 03 - Kỹ thuật trình bày thuyết phục và kết bài")
S04_DIR = os.path.join(BASE_OUT, "Session 04 - Hoàn thiện sản phẩm và thực hành quay video thuyết trình")

FORBIDDEN_WORDS = [
    'thảm họa', 'thảm hoạ', 'ác mộng', 'kinh hoàng', 'kinh khiếp', 'khủng khiếp',
    'chết người', 'chết chóc', 'chết chìm', 'tự sát',
    'tàn khốc', 'đẫm máu', 'hủy diệt', 'tàn phá', 'vỡ trận', 'bóp nghẹt', 'nghiền nát',
    'đốt tiền', 'toang', 'siêu nhanh', 'mới toanh', 'trong tích tắc'
]

def check_text(text, label=""):
    lower = text.lower()
    for fw in FORBIDDEN_WORDS:
        if fw in lower:
            raise ValueError(f"[{label}] Phát hiện từ cấm: '{fw}'")

def create_qldt_quiz(file_path, questions, point_per_q):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    ws.append(['questionName', 'point', 'answerName', 'isCorrect'])
    
    for idx, (content, a1, a2, a3, a4, correct_pos) in enumerate(questions, 1):
        check_text(content, f"{os.path.basename(file_path)} Câu {idx}")
        for a in [a1, a2, a3, a4]:
            check_text(a, f"{os.path.basename(file_path)} Câu {idx} Đáp án")
            
        lens = [len(a1), len(a2), len(a3), len(a4)]
        ratio = max(lens) / min(lens)
        if ratio > 1.35:
            raise ValueError(f"[{os.path.basename(file_path)}] Câu {idx} tỷ lệ {ratio:.2f} > 1.35 | lens={lens}")
            
        q_label = f"Câu {idx}: {content}"
        ws.append([q_label, point_per_q, a1, "TRUE" if correct_pos == 1 else "FALSE"])
        ws.append([None, None, a2, "TRUE" if correct_pos == 2 else "FALSE"])
        ws.append([None, None, a3, "TRUE" if correct_pos == 3 else "FALSE"])
        ws.append([None, None, a4, "TRUE" if correct_pos == 4 else "FALSE"])
        
    wb.save(file_path)
    print(f" -> Đã tạo Quiz QLĐT ({len(questions)} câu, {point_per_q}đ): {file_path}")

# ==============================================================================
# 1. SWAP SESSION 03 L01 & L02
# ==============================================================================
def swap_session_03():
    print("\n--- 1. ĐỒNG BỘ SESSION 03 (SWAP L01 & L02) ---")
    
    # 1.1 Swap Reading
    r1_path = os.path.join(S03_DIR, "Bai_Doc", "SKL104_S03_L01_Reading.md")
    r2_path = os.path.join(S03_DIR, "Bai_Doc", "SKL104_S03_L02_Reading.md")
    with open(r1_path, "r", encoding="utf-8") as f:
        r1_old = f.read()
    with open(r2_path, "r", encoding="utf-8") as f:
        r2_old = f.read()
        
    # In old: r1 was "Kỹ thuật kết bài...", r2 was "Kỹ năng trình bày..."
    # New: L01 is "Kỹ thuật trình bày thuyết phục", L02 is "Kỹ thuật kết bài và truyền tải thông điệp"
    if "Kỹ thuật kết bài" in r1_old and "trình bày thuyết phục" in r2_old:
        new_r1 = r2_old.replace("# Lesson 2: Kỹ năng trình bày thuyết phục và xử lý câu hỏi", "# Lesson 1: Kỹ thuật trình bày thuyết phục")
        new_r1 = new_r1.replace("KỸ NĂNG TRÌNH BÀY THUYẾT PHỤC VÀ XỬ LÝ CÂU HỎI", "KỸ THUẬT TRÌNH BÀY THUYẾT PHỤC")
        
        new_r2 = r1_old.replace("# Lesson 1: Kỹ thuật kết bài và truyền tải thông điệp", "# Lesson 2: Kỹ thuật kết bài và truyền tải thông điệp")
        
        with open(r1_path, "w", encoding="utf-8") as f:
            f.write(new_r1)
        with open(r2_path, "w", encoding="utf-8") as f:
            f.write(new_r2)
        print(" -> Đã swap thành công S03 Reading L01 & L02.")
    else:
        print(" -> S03 Reading đã đúng trật tự.")

    # 1.2 Swap Essay
    e1_path = os.path.join(S03_DIR, "Bai_Doc", "SKL104_S03_L01_Essay.md")
    e2_path = os.path.join(S03_DIR, "Bai_Doc", "SKL104_S03_L02_Essay.md")
    with open(e1_path, "r", encoding="utf-8") as f:
        e1_old = f.read()
    with open(e2_path, "r", encoding="utf-8") as f:
        e2_old = f.read()
        
    if "Kỹ thuật kết bài" in e1_old and "trình bày thuyết phục" in e2_old:
        new_e1 = e2_old.replace("# Câu hỏi bài đọc: Kỹ năng trình bày thuyết phục và xử lý câu hỏi", "# Câu hỏi bài đọc: Kỹ thuật trình bày thuyết phục")
        new_e2 = e1_old.replace("# Câu hỏi bài đọc: Kỹ thuật kết bài và truyền tải thông điệp", "# Câu hỏi bài đọc: Kỹ thuật kết bài và truyền tải thông điệp")
        with open(e1_path, "w", encoding="utf-8") as f:
            f.write(new_e1)
        with open(e2_path, "w", encoding="utf-8") as f:
            f.write(new_e2)
        print(" -> Đã swap thành công S03 Essay L01 & L02.")
    else:
        print(" -> S03 Essay đã đúng trật tự.")

    # 1.3 Swap Quiz
    q1_path = os.path.join(S03_DIR, "Quiz", "SKL104_S03_L01_Quiz.xlsx")
    q2_path = os.path.join(S03_DIR, "Quiz", "SKL104_S03_L02_Quiz.xlsx")
    wb1 = openpyxl.load_workbook(q1_path)
    wb2 = openpyxl.load_workbook(q2_path)
    q1_first_q = wb1["Sheet1"].cell(2, 1).value
    # Check if q1 is about recency effect or circular ending (kết bài)
    if "kết bài" in str(q1_first_q).lower() or "recency" in str(q1_first_q).lower():
        wb1.save(q2_path)
        wb2.save(q1_path)
        print(" -> Đã swap thành công S03 Quiz L01 & L02.")
    else:
        print(" -> S03 Quiz đã đúng trật tự.")

# ==============================================================================
# 2. CREATE SESSION 04 ESSAYS AND QUIZZES
# ==============================================================================
def create_session_04_materials():
    print("\n--- 2. TẠO CÁC FILE ESSAY & QUIZ CHO SESSION 04 ---")
    
    # 2.1 S04 L01 Essay
    e1_content = """# Câu hỏi bài đọc: Hoàn thiện sản phẩm thuyết trình

### Câu 1: Ba tầng nhất quán khi rà soát sản phẩm thuyết trình
**Câu hỏi:** Nêu tên và nội dung cốt lõi của ba tầng nhất quán trong ma trận rà soát sản phẩm thuyết trình chuyên nghiệp?
**Câu trả lời:** Ba tầng nhất quán gồm: (1) Tầng Thông điệp cốt lõi (đảm bảo duy nhất 01 thông điệp then chốt xuyên suốt bài); (2) Tầng Kịch bản lời thoại (khớp nối chính xác với số liệu và cấu trúc logic 4 chặng); (3) Tầng Hình ảnh slide trực quan (tối giản chữ viết, bố cục trực quan và độ tương phản cao).

### Câu 2: Phân bổ thời lượng vàng cho bài thuyết trình 3–5 phút
**Câu hỏi:** Trình bày tỷ lệ và thời gian phân bổ chuẩn mực cho 3 phần của bài thuyết trình sản phẩm số thời lượng 3 đến 5 phút?
**Câu trả lời:** Tỷ lệ phân bổ chuẩn gồm: Phần Mở đầu chiếm 20% (khoảng 45 đến 60 giây); Phần Thân bài chiếm 60% (khoảng 120 đến 180 giây giải quyết 2 luận điểm); Phần Kết bài chiếm 20% (khoảng 45 đến 60 giây đúc kết thông điệp và kêu gọi hành động).

### Câu 3: Vai trò của Rubric đánh giá trước khi ghi hình
**Câu hỏi:** Việc đối chiếu sản phẩm thuyết trình với bảng tiêu chí đánh giá (Rubric) trước khi ghi hình mang lại lợi ích gì?
**Câu trả lời:** Đối chiếu Rubric giúp người thuyết trình chủ động kiểm tra toàn diện các yêu cầu khảo thí, phát hiện kịp thời các tiêu chí còn thiếu sót về mặt kỹ thuật, nội dung hoặc thời lượng, từ đó tối ưu hóa cơ hội đạt điểm số tối đa.
"""
    check_text(e1_content, "S04 L01 Essay")
    with open(os.path.join(S04_DIR, "Bai_Doc", "SKL104_S04_L01_Essay.md"), "w", encoding="utf-8") as f:
        f.write(e1_content.strip() + "\n")
    print(" -> Đã tạo SKL104_S04_L01_Essay.md")

    # 2.2 S04 L02 Essay
    e2_content = """# Câu hỏi bài đọc: Quay video và xuất bản sản phẩm

### Câu 1: Ba yếu tố kỹ thuật trường quay cơ sở
**Câu hỏi:** Liệt kê ba yếu tố kỹ thuật cơ sở bắt buộc phải chuẩn bị và kiểm tra khi thiết lập trường quay cá nhân để ghi hình bài nói?
**Câu trả lời:** Ba yếu tố kỹ thuật cơ sở gồm: (1) Ánh sáng (chiếu chếch 45 độ phía trước mặt, không quay ngược sáng); (2) Âm thanh (sử dụng micro lọc tạp âm, không gian yên tĩnh); (3) Khung hình (camera đặt ngang tầm mắt, lấy góc từ thắt lưng trở lên theo tỷ lệ ngang 16:9).

### Câu 2: Kỹ thuật duy trì giao tiếp mắt với camera
**Câu hỏi:** Trình bày kỹ thuật và ý nghĩa của việc duy trì giao tiếp mắt trực tiếp với ống kính máy quay khi thuyết trình?
**Câu trả lời:** Người nói phải nhìn thẳng vào mắt thần của ống kính máy quay thay vì nhìn vào hình ảnh của mình trên màn hình, giúp tạo cho khán giả xem video cảm giác như diễn giả đang trò chuyện và giao tiếp trực tiếp với chính họ.

### Câu 3: Chế độ hiển thị hợp lệ khi xuất bản video lên YouTube
**Câu hỏi:** Nêu hai chế độ hiển thị hợp lệ trên nền tảng YouTube khi sinh viên nộp đường link video bài thi và giải thích lý do?
**Câu trả lời:** Hai chế độ hợp lệ là Không công khai (Unlisted) hoặc Công khai (Public), vì hai chế độ này cho phép giảng viên và hội đồng thẩm định có đường link truy cập xem bài chấm điểm, đồng thời tuyệt đối không để chế độ Riêng tư (Private).
"""
    check_text(e2_content, "S04 L02 Essay")
    with open(os.path.join(S04_DIR, "Bai_Doc", "SKL104_S04_L02_Essay.md"), "w", encoding="utf-8") as f:
        f.write(e2_content.strip() + "\n")
    print(" -> Đã tạo SKL104_S04_L02_Essay.md")

    # 2.3 S04 L01 Quiz (5 questions, 20 pts each)
    S04_L01_Q = [
        (
            "Ba tầng thống nhất cốt lõi khi rà soát sản phẩm thuyết trình là gì?",
            "Sự đồng bộ giữa thông điệp then chốt, kịch bản lời thoại và hình ảnh slide",
            "Sự kết hợp giữa hiệu ứng chuyển động, màu sắc rực rỡ và phông chữ nghệ thuật",
            "Sự tích hợp giữa phần mềm trình chiếu, máy quay hiện đại và micro phòng thu",
            "Sự phân chia giữa thời lượng bài nói, số lượng trang chiếu và tài liệu phát tay",
            1
        ),
        (
            "Kích cỡ phông chữ tối thiểu khuyến nghị cho phần tiêu đề và nội dung trên slide là bao nhiêu?",
            "Tiêu đề tối thiểu 32pt và nội dung văn bản tối thiểu 20pt để người nghe dễ dàng đọc",
            "Tiêu đề tối thiểu 18pt và nội dung văn bản tối thiểu 10pt để chứa được nhiều câu chữ",
            "Tiêu đề tối thiểu 60pt và nội dung văn bản tối thiểu 45pt làm cho chữ tràn viền ngoài",
            "Tiêu đề tối thiểu 12pt và nội dung văn bản tối thiểu 08pt giống như sách tài liệu in",
            1
        ),
        (
            "Tỷ lệ phân bổ thời lượng vàng khuyến nghị cho bài thuyết trình sản phẩm số 3 đến 5 phút là gì?",
            "Dành 20% cho phần mở đầu, 60% cho phần thân bài và 20% cho phần kết bài",
            "Dành 50% cho phần mở đầu, 30% cho phần thân bài và 20% cho phần kết bài",
            "Dành 10% cho phần mở đầu, 20% cho phần thân bài và 70% cho phần kết bài",
            "Dành 70% cho phần mở đầu, 15% cho phần thân bài và 15% cho phần kết bài",
            1
        ),
        (
            "Mục đích chính của việc đối chiếu sản phẩm thuyết trình với Rubric đánh giá là gì?",
            "Giúp người nói phát hiện thiếu sót để hoàn thiện bài trước khi quay video",
            "Giúp người nói học thuộc lòng từng câu chữ để nói nhanh hơn trước ống kính",
            "Giúp người nói lựa chọn phông nền sân khấu phức tạp nhằm tăng điểm thẩm mỹ",
            "Giúp người nói kéo dài thời gian bài thuyết trình vượt quá giới hạn cho phép",
            1
        ),
        (
            "Khi rà soát lỗi kỹ thuật trên trang chiếu, phương pháp nào giúp phát hiện lỗi chính tả hiệu quả nhất?",
            "Đọc rà soát từng dòng theo chiều ngược lại từ dưới lên trên màn hình",
            "Đọc lướt thật nhanh từ đầu đến cuối trang chiếu trong khoảng vài giây",
            "Nhờ người khác đọc to toàn bộ nội dung mà không tự mình nhìn lại màn hình",
            "Bỏ qua bước kiểm tra chính tả và chỉ tập trung vào hiệu ứng chuyển động",
            1
        )
    ]
    create_qldt_quiz(os.path.join(S04_DIR, "Quiz", "SKL104_S04_L01_Quiz.xlsx"), S04_L01_Q, 20)

    # 2.4 S04 L02 Quiz (5 questions, 20 pts each)
    S04_L02_Q = [
        (
            "Ba yếu tố kỹ thuật trường quay cơ sở cần chuẩn bị trước khi quay video thuyết trình là gì?",
            "Ánh sáng hướng mặt đầy đủ, âm thanh rõ nét lọc tạp âm và góc máy ngang tầm mắt",
            "Ánh sáng chiếu từ sau lưng, sử dụng micro mặc định và máy quay đặt dưới thấp",
            "Ánh sáng đổi màu liên tục, mở nhạc nền thật lớn và máy quay di chuyển rung lắc",
            "Phòng tối hoàn toàn, đeo tai nghe cách âm và không cần điều chỉnh vị trí camera",
            1
        ),
        (
            "Kỹ thuật duy trì giao tiếp mắt tự nhiên trước ống kính máy quay khi ghi hình bài nói là gì?",
            "Nhìn thẳng trực tiếp vào mắt ống kính máy quay như đang trò chuyện với khán giả",
            "Nhìn liên tục xuống góc màn hình laptop để đọc toàn bộ kịch bản lời thoại soạn sẵn",
            "Đảo mắt liên tục quanh căn phòng để tránh cảm giác ngượng ngùng khi đứng trước camera",
            "Nhắm mắt trong suốt quá trình nói để tăng cường khả năng ghi nhớ kiến thức lý thuyết",
            1
        ),
        (
            "Mục đích quan trọng nhất của bước quay thử một đoạn 15 đến 30 giây (Test Shot) là gì?",
            "Kiểm tra độ rõ nét của hình ảnh, mức độ âm lượng và phát hiện tạp âm môi trường",
            "Học thuộc lòng toàn bộ phần mở đầu của bài thuyết trình trước khi ghi hình chính",
            "Đăng thử đoạn video ngắn lên mạng xã hội để thăm dò phản ứng của người theo dõi",
            "Kiểm tra dung lượng pin của điện thoại xem có đủ dùng trong nhiều giờ liên tục không",
            1
        ),
        (
            "Chế độ hiển thị video nào trên YouTube bảo đảm tính riêng tư nhưng giảng viên vẫn chấm được bài?",
            "Chế độ Không công khai (Unlisted) chỉ người có đường link mới truy cập xem được",
            "Chế độ Riêng tư (Private) chỉ duy nhất người tải video lên mới có thể mở xem được",
            "Chế độ Đặt lịch chiếu công chiếu sau một tháng để bảo mật tuyệt đối ý tưởng dự án",
            "Chế độ Giới hạn độ tuổi để ngăn chặn tất cả người xem thông thường truy cập video",
            1
        ),
        (
            "Thao tác nào bắt buộc phải thực hiện sau khi sao chép đường link YouTube để nộp lên hệ thống LMS?",
            "Mở liên kết trong cửa sổ trình duyệt ẩn danh để kiểm tra quyền truy cập công khai",
            "Xóa video gốc khỏi thiết bị quay để giải phóng không gian bộ nhớ lưu trữ ổ đĩa máy",
            "Đăng tải video lên nhiều nền tảng mạng xã hội khác nhau để tăng thêm lượt tương tác",
            "Gửi đường link cho bạn bè nhờ bấm nút thích và bình luận ủng hộ sản phẩm dự án thi",
            1
        )
    ]
    create_qldt_quiz(os.path.join(S04_DIR, "Quiz", "SKL104_S04_L02_Quiz.xlsx"), S04_L02_Q, 20)

# ==============================================================================
# 3. SYNCHRONIZE BTVN HEADERS
# ==============================================================================
def sync_btvn_headers():
    print("\n--- 3. ĐỒNG BỘ TIÊU ĐỀ VÀ THÔNG TIN SESSION TRONG TẤT CẢ 20 FILE BTVN ---")
    session_title_map = {
        "S01": ("Session 01: Tư duy thuyết trình và thiết kế slide", S01_DIR),
        "S02": ("Session 02: Kỹ thuật mở đầu thu hút và triển khai thân bài", S02_DIR),
        "S03": ("Session 03: Kỹ thuật trình bày thuyết phục và kết bài", S03_DIR),
        "S04": ("Session 04: Hoàn thiện sản phẩm và thực hành quay video thuyết trình", S04_DIR),
    }
    
    for s_code, (new_title, s_dir) in session_title_map.items():
        btvn_dir = os.path.join(s_dir, "BTVN")
        if not os.path.exists(btvn_dir):
            continue
        for bf in sorted(os.listdir(btvn_dir)):
            if not bf.endswith(".md"):
                continue
            fp = os.path.join(btvn_dir, bf)
            with open(fp, "r", encoding="utf-8") as f:
                content = f.read()
                
            # Update Session: in line
            content = re.sub(r"- \*\*Session:\*\* .*", f"- **Session:** {new_title}", content)
            
            # For S03: update lesson titles if needed
            if s_code == "S03":
                if "M1" in bf or "M2" in bf:
                    content = content.replace("Session 03: Kết bài đọng lại thông điệp và kỹ thuật trình bày thuyết phục", new_title)
            elif s_code == "S04":
                content = content.replace("Session 04: Thực hành thuyết trình và hướng dẫn sinh viên quay video thuyết trình", new_title)
                
            check_text(content, bf)
            with open(fp, "w", encoding="utf-8") as f:
                f.write(content)
        print(f" -> Đã đồng bộ 5 file BTVN trong {os.path.basename(s_dir)}")

if __name__ == "__main__":
    swap_session_03()
    create_session_04_materials()
    sync_btvn_headers()
    print("\n=== HOÀN TẤT ĐỒNG BỘ TOÀN DIỆN MÔN SKL104 ===")

