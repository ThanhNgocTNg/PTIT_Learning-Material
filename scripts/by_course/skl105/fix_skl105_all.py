# -*- coding: utf-8 -*-
r"""
Script to resolve all residual errors in course SKL105
Based on D:\Review Learning Material\Nội dung verify\SKL105_NHAN_XET_LOI_TON_DONG.md
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import openpyxl

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/SKL105 - Kỹ năng học tập suốt đời")

def update_file(rel_path, replacements):
    fpath = os.path.join(BASE, rel_path)
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    for old, new in replacements:
        if old not in new_content:
            print(f'[WARN] Pattern not found in {rel_path}:\n  Old: {old[:60]}...')
        else:
            new_content = new_content.replace(old, new)
            print(f'[OK] Replaced in {rel_path}:\n  Old: {old[:50]}...\n  New: {new[:50]}...')
            
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(new_content)

def fix_markdowns():
    print('=== FIXING MARKDOWN FILES ===')

    # 1. S01_L01_Reading.md
    old_levels = """- **Mức 1 (Mới biết tên):** Chỉ mới nghe nói hoặc đọc định nghĩa, chưa từng thao tác thực tế.
- **Mức 2 (Làm theo hướng dẫn):** Thực hiện được các bước cơ bản khi có người chỉ dẫn hoặc nhìn theo tài liệu mẫu.
- **Mức 3 (Làm chủ độc lập):** Tự mình hoàn thành trọn vẹn nhiệm vụ và tạo ra sản phẩm đạt chuẩn mà không cần trợ giúp.
- **Mức 4 (Thành thạo nâng cao):** Xử lý được các tình huống phức tạp, tối ưu hóa quy trình và hướng dẫn lại được cho người khác.
- **Mức 5 (Chuyên gia):** Sáng tạo phương pháp mới và dẫn dắt tiêu chuẩn chuyên môn."""

    new_levels = """- **Mức 1 (Chưa biết):** Chưa biết hoặc chưa từng thực hiện.
- **Mức 2 (Cơ bản):** Biết khái niệm cơ bản, cần hướng dẫn chi tiết khi thực hiện.
- **Mức 3 (Làm được cơ bản):** Thực hiện được nhiệm vụ cơ bản theo quy trình chuẩn.
- **Mức 4 (Làm độc lập):** Thực hiện độc lập, chủ động xử lý tình huống phát sinh.
- **Mức 5 (Thành thạo & Hướng dẫn):** Thực hiện thành thạo và có thể giải thích, hướng dẫn lại cho người khác."""

    old_row_102 = '| **Tự chấm điểm năng lực bản thân quá cao so với thực tế** | Nhầm lẫn giữa việc "nghe giảng thấy hiểu" với việc "tự tay làm được độc lập" | Chỉ chấm từ Mức 3 trở lên khi đã có ít nhất 01 sản phẩm thực tế do chính tay mình hoàn thành trọn vẹn |'
    new_row_102 = '| **Tự chấm điểm năng lực bản thân quá cao so với thực tế** | Nhầm lẫn giữa việc "nghe giảng thấy hiểu" với việc "tự tay làm được cơ bản" | Chỉ chấm từ Mức 3 trở lên khi tự mình thực hiện được nhiệm vụ cơ bản theo quy trình chuẩn mà không phụ thuộc vào người khác hướng dẫn từng bước |'

    update_file("Session 01 - Học đúng thứ cần học/Bai_Doc/SKL105_S01_L01_Reading.md", [
        ('### 1.1. Khái niệm và Công thức xác định khoảng cách năng lực', '### 3.1. Khái niệm và Công thức xác định khoảng cách năng lực'),
        ('### 1.2. Công thức xác định khoảng cách năng lực thực tế', '### 3.2. Công thức xác định khoảng cách năng lực thực tế'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Nhận diện năng lực & Khoảng cách phát triển', 'Nội dung cần ghi nhớ: Nhận diện năng lực & Khoảng cách phát triển'),
        (old_levels, new_levels),
        (old_row_102, new_row_102)
    ])

    # 2. S01_L02_Reading.md
    update_file("Session 01 - Học đúng thứ cần học/Bai_Doc/SKL105_S01_L02_Reading.md", [
        ('### 2.1. Công thức mục tiêu học tập chuẩn', '### 3.1. Công thức mục tiêu học tập chuẩn'),
        ('### 2.2. Nguyên tắc ưu tiên và xây dựng lộ trình', '### 3.2. Nguyên tắc ưu tiên và xây dựng lộ trình'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Xác định mục tiêu & Lộ trình học tập', 'Nội dung cần ghi nhớ: Xác định mục tiêu & Lộ trình học tập')
    ])

    # 3. S02_L01_Reading.md
    update_file("Session 02 - Học thông minh/Bai_Doc/SKL105_S02_L01_Reading.md", [
        ('### 1.1. Kỹ thuật Active Recall & Spaced Repetition', '### 3.1. Kỹ thuật Active Recall & Spaced Repetition'),
        ('### 1.2. Kỹ thuật Feynman (Feynman Technique)', '### 3.2. Kỹ thuật Feynman (Feynman Technique)'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Phương pháp học chủ động & Ghi nhớ dài hạn', 'Nội dung cần ghi nhớ: Phương pháp học chủ động & Ghi nhớ dài hạn'),
        ('gấp sách lại là quên sạch', 'gấp sách lại là suy giảm ghi nhớ'),
        ('sau đó bắt buộc gấp sách lại và dùng giấy trắng', 'sau đó chủ động gấp sách lại và dùng giấy trắng'),
        ('đọc vẹt nguyên văn thuật ngữ trong sách', 'nhắc lại máy móc nguyên văn thuật ngữ trong sách')
    ])

    # 4. S02_L02_Reading.md
    update_file("Session 02 - Học thông minh/Bai_Doc/SKL105_S02_L02_Reading.md", [
        ('### 1.1. Luyện tập có chủ đích', '### 3.1. Luyện tập có chủ đích'),
        ('### 1.2. Quy trình tự học 6 bước', '### 3.2. Quy trình tự học 6 bước'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Luyện tập có chủ đích & Quy trình tự học 6 bước', 'Nội dung cần ghi nhớ: Luyện tập có chủ đích & Quy trình tự học 6 bước')
    ])

    # 5. S03_L01_Reading.md
    update_file("Session 03 - Vận dụng kiến thức thành năng lực/Bai_Doc/SKL105_S03_L01_Reading.md", [
        ('### 1.1. Công thức học qua thực hành', '### 3.1. Công thức học qua thực hành'),
        ('### 1.2. Giải quyết vấn đề và đóng gói sản phẩm', '### 3.2. Giải quyết vấn đề và đóng gói sản phẩm'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Học qua thực hành & Giải quyết vấn đề', 'Nội dung cần ghi nhớ: Học qua thực hành & Giải quyết vấn đề')
    ])

    # 6. S03_L02_Reading.md
    update_file("Session 03 - Vận dụng kiến thức thành năng lực/Bai_Doc/SKL105_S03_L02_Reading.md", [
        ('### 1.1. Vòng lặp cải thiện liên tục', '### 3.1. Vòng lặp cải thiện liên tục'),
        ('### 1.2. Nguyên tắc và Kỹ thuật ứng dụng AI trong tự học', '### 3.2. Nguyên tắc và Kỹ thuật ứng dụng AI trong tự học'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Phản hồi, cải tiến & Ứng dụng AI trong tự học', 'Nội dung cần ghi nhớ: Phản hồi, cải tiến & Ứng dụng AI trong tự học'),
        ('Long chết lặng vì không biết rằng công cụ AI đã tự động sinh ra', 'Long lúng túng và bối rối vì không biết rằng công cụ AI đã tự động sinh ra')
    ])

    # 7. S04_L01_Reading.md
    update_file("Session 04 - Xây dựng năng lực học tập suốt đời/Bai_Doc/SKL105_S04_L01_Reading.md", [
        ('### 1.1. Phân tích Bản đồ năng lực nghề nghiệp', '### 3.1. Phân tích Bản đồ năng lực nghề nghiệp'),
        ('### 1.2. Xây dựng Hệ thống quản lý tri thức cá nhân (PKM)', '### 3.2. Xây dựng Hệ thống quản lý tri thức cá nhân (PKM)'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Định hướng năng lực nghề nghiệp & Hệ thống tự học', 'Nội dung cần ghi nhớ: Định hướng năng lực nghề nghiệp & Hệ thống tự học')
    ])

    # 8. S04_L02_Reading.md
    update_file("Session 04 - Xây dựng năng lực học tập suốt đời/Bai_Doc/SKL105_S04_L02_Reading.md", [
        ('### 1.1. Thiết lập kế hoạch 90 ngày', '### 3.1. Thiết lập kế hoạch 90 ngày'),
        ('### 1.2. Tiêu chí tự đánh giá và nghiệm thu', '### 3.2. Tiêu chí tự đánh giá và nghiệm thu'),
        ('## 6. Tổng kết', '## 6. Nội dung cần ghi nhớ'),
        ('Tóm tắt cốt lõi: Xây dựng kế hoạch phát triển năng lực trong 90 ngày', 'Nội dung cần ghi nhớ: Xây dựng kế hoạch phát triển năng lực trong 90 ngày'),
        ('| Thành phần bắt buộc | Câu hỏi định hướng thiết lập |', '| Thành phần cốt lõi | Câu hỏi định hướng thiết lập |')
    ])

    # 9. Essays
    update_file("Session 01 - Học đúng thứ cần học/Bai_Doc/SKL105_S01_L01_Essay.md", [
        ('Ba trụ cột của mô hình ASK gồm: Kiến thức (hiểu biết nguyên lý chuyên môn), Kỹ năng (khả năng thao tác thực thi công việc) và Thái độ (tinh thần trách nhiệm, chủ động, cầu thị).',
         'Ba trụ cột của mô hình ASK gồm: Thái độ (tinh thần trách nhiệm, chủ động, cầu thị), Kỹ năng (khả năng thao tác thực thi công việc) và Kiến thức (hiểu biết nguyên lý chuyên môn).')
    ])

    update_file("Session 01 - Học đúng thứ cần học/Bai_Doc/SKL105_S01_L02_Essay.md", [
        ('3 thành tố bắt buộc', '3 thành tố cốt lõi'),
        ('Ba thành tố bắt buộc gồm:', 'Ba thành tố cốt lõi gồm:')
    ])

    update_file("Session 02 - Học thông minh/Bai_Doc/SKL105_S02_L02_Essay.md", [
        ('người học bắt buộc phải thực hành độc lập', 'người học cần chủ động thực hành độc lập')
    ])

    update_file("Session 04 - Xây dựng năng lực học tập suốt đời/Bai_Doc/SKL105_S04_L02_Essay.md", [
        ('Sáu thành phần bắt buộc của Bản kế hoạch phát triển năng lực 90 ngày', 'Sáu thành phần cốt lõi của Bản kế hoạch phát triển năng lực 90 ngày'),
        ('6 thành phần bắt buộc phải có khi thiết lập', '6 thành phần cốt lõi cần có khi thiết lập'),
        ('Sáu thành phần bắt buộc gồm:', 'Sáu thành phần cốt lõi gồm:')
    ])

    # 10. Practical Labs
    update_file("Session 01 - Học đúng thứ cần học/BTTH/SKL105_S01_Practical_Lab.md", [
        ('không tự huyễn hoặc.', 'đảm bảo tính khách quan và trung thực.'),
        ('hoàn thiện 100% Cột mốc 1', 'hoàn thiện trọn vẹn Cột mốc 1')
    ])

    update_file("Session 03 - Vận dụng kiến thức thành năng lực/BTTH/SKL105_S03_Practical_Lab.md", [
        ('- Phát hiện các điểm mù logic và ít nhất 01 điểm ảo giác hoặc thiếu căn cứ của công cụ số, thực hành vòng lặp cải tiến sản phẩm.',
         '- Rèn luyện tư duy phản biện thông qua việc kiểm chứng độc lập các nhận định của công cụ số với tài liệu gốc và thực hành vòng lặp cải tiến sản phẩm.'),
        ('- Biên bản ghi nhận ít nhất 01 điểm kiểm chứng lỗi sai và hướng điều chỉnh sản phẩm.',
         '- Biên bản ghi nhận kết quả kiểm chứng ít nhất 01 nhận định (kết luận chính xác / sai lệch / thiếu căn cứ kèm trích dẫn tài liệu gốc) và phương án điều chỉnh sản phẩm.'),
        ('- Tự đối chiếu với tài liệu gốc, chỉ ra được điểm sai lệch của công nghệ và đề xuất phương án sửa chuẩn xác.',
         '- Tự đối chiếu với tài liệu học thuật gốc, đánh giá và kết luận xác đáng tính đúng/sai/thiếu căn cứ của nhận định được phản hồi, đồng thời đề xuất phương án cải tiến sản phẩm phù hợp.')
    ])

    # 11. BTVN
    update_file("Session 01 - Học đúng thứ cần học/BTVN/SKL105_S01_BTVN.md", [
        ('hoàn thiện 100% Cột mốc 1', 'hoàn thiện toàn diện Cột mốc 1'),
        ('- Đầy đủ 100% ba thành tố: Kết quả đầu ra, Tiêu chuẩn nghiệm thu đo lường được và Thời hạn xác định',
         '- Đầy đủ cả ba thành tố: Kết quả đầu ra, Tiêu chuẩn nghiệm thu đo lường được và Thời hạn xác định'),
        ('- Phân tầng chính xác từ Nền tảng đến Kỹ năng cốt lõi và Công cụ, không đảo ngược thứ tự',
         '- Phân tầng chính xác từ Nền tảng đến Kỹ năng cốt lõi và Công cụ, không đảo ngược thứ tự; trường hợp danh mục mục tiêu không phân bổ đủ 3 tầng thì có giải thích nguyên nhân rõ ràng, thuyết phục.'),
        ('nguyên liệu đầu vào bắt buộc để bạn', 'dữ liệu đầu vào cần thiết để bạn')
    ])

    update_file("Session 02 - Học thông minh/BTVN/SKL105_S02_BTVN.md", [
        ('hoàn thiện 100% Cột mốc 2', 'hoàn thiện toàn diện Cột mốc 2'),
        ('tránh tình trạng "học vẹt" trước kỳ thi rồi quên sạch sau đó.', 'tránh tình trạng ghi nhớ máy móc trước kỳ thi rồi suy giảm trí nhớ sau đó.'),
        ('loại bỏ bẫy đọc vẹt sách vở', 'loại bỏ bẫy tiếp thu thụ động sách vở')
    ])

    update_file("Session 03 - Vận dụng kiến thức thành năng lực/BTVN/SKL105_S03_BTVN.md", [
        ('hoàn thiện 100% Cột mốc 3', 'hoàn thiện toàn diện Cột mốc 3')
    ])

    update_file("Session 04 - Xây dựng năng lực học tập suốt đời/BTVN/SKL105_S04_BTVN.md", [
        ('100% là hành vi hoặc kết quả quan sát được.', 'hoàn toàn là hành vi hoặc kết quả quan sát được.')
    ])

def fix_quizzes():
    print('\n=== FIXING EXCEL QUIZZES ===')

    # 1. SKL105_S01_L01_Quiz.xlsx (R19C3: ảo tưởng -> ngộ nhận)
    p = os.path.join(BASE, "Session 01 - Học đúng thứ cần học/Quiz/SKL105_S01_L01_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    if 'Ảo tưởng' in str(ws.cell(19, 3).value):
        ws.cell(19, 3).value = 'Ngộ nhận rằng mình đã hiểu sâu chỉ vì nhìn quen mặt chữ viết'
        print(f'[OK] S01_L01_Quiz R19C3 updated: {ws.cell(19, 3).value}')
    wb.save(p)

    # 2. SKL105_S01_L02_Quiz.xlsx
    p = os.path.join(BASE, "Session 01 - Học đúng thứ cần học/Quiz/SKL105_S01_L02_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R2C1: bắt buộc -> cốt lõi
    ws.cell(2, 1).value = 'Câu 1: Ba thành tố cốt lõi cấu thành nên một mục tiêu học tập có tính hành động cao là gì?'
    # R14-R17: 80/20 -> Thứ tự ưu tiên 3 tầng
    ws.cell(14, 1).value = 'Câu 4: Trong nguyên tắc sắp xếp lộ trình học tập ba tầng, thứ tự ưu tiên đúng từ gốc rễ là gì?'
    ws.cell(14, 3).value = 'Công cụ ứng dụng → Kỹ năng cốt lõi → Kiến thức nền tảng'
    ws.cell(14, 4).value = 'FALSE'
    ws.cell(15, 3).value = 'Kiến thức nền tảng → Kỹ năng cốt lõi → Công cụ ứng dụng'
    ws.cell(15, 4).value = 'TRUE'
    ws.cell(16, 3).value = 'Kỹ năng cốt lõi → Công cụ ứng dụng → Kiến thức nền tảng'
    ws.cell(16, 4).value = 'FALSE'
    ws.cell(17, 3).value = 'Công cụ ứng dụng → Kiến thức nền tảng → Kỹ năng cốt lõi'
    ws.cell(17, 4).value = 'FALSE'
    wb.save(p)
    print('[OK] S01_L02_Quiz updated.')

    # 3. SKL105_S01_Exit_Quiz.xlsx
    p = os.path.join(BASE, "Session 01 - Học đúng thứ cần học/Quiz/SKL105_S01_Exit_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R22C1: ảo tưởng nhận thức -> ngộ nhận về năng lực hiểu biết
    ws.cell(22, 1).value = 'Câu 6: Tại sao việc chỉ đọc tài liệu mà không thực hành lại tạo ra sự ngộ nhận về năng lực hiểu biết?'
    # R34-R37: Nguyên lý đòn bẩy -> Tiêu chí ưu tiên mục tiêu học tập theo JD
    ws.cell(34, 1).value = 'Câu 9: Khi phân tích yêu cầu tuyển dụng, sinh viên nên ưu tiên lựa chọn mục tiêu học tập dựa trên nguyên tắc nào?'
    ws.cell(34, 3).value = 'Tìm kiếm kỹ năng có khoảng cách lớn nhất và đóng vai trò nền tảng tiên quyết'
    ws.cell(34, 4).value = 'TRUE'
    ws.cell(35, 3).value = 'Lựa chọn kỹ năng dễ nhất để nhanh chóng đạt được cảm giác hoàn thành bài học'
    ws.cell(35, 4).value = 'FALSE'
    ws.cell(36, 3).value = 'Chỉ chọn học các công cụ phần mềm mới nhất mà bỏ qua kiến thức nền tảng nghiệp vụ'
    ws.cell(36, 4).value = 'FALSE'
    ws.cell(37, 3).value = 'Học dàn trải tất cả các kỹ năng cùng một lúc để sớm tích lũy được nhiều chứng chỉ'
    ws.cell(37, 4).value = 'FALSE'
    wb.save(p)
    print('[OK] S01_Exit_Quiz updated.')

    # 4. SKL105_S02_L02_Quiz.xlsx
    p = os.path.join(BASE, "Session 02 - Học thông minh/Quiz/SKL105_S02_L02_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R6-R9: Vùng phát triển gần -> Vùng học tập tối ưu (thử thách vừa sức)
    ws.cell(6, 1).value = 'Câu 2: Trong luyện tập có chủ đích, "Vùng học tập tối ưu" (thử thách vừa sức) được hiểu như thế nào?'
    ws.cell(6, 3).value = 'Vùng mà người học có thể làm mọi việc dễ dàng mà không cần phải cố gắng'
    ws.cell(7, 3).value = 'Vùng quá khó khiến người học hoàn toàn bế tắc và rơi vào trạng thái nản lòng'
    ws.cell(8, 3).value = 'Vùng nằm ngay ngoài vùng an toàn, có thử thách vừa sức và giải quyết được'
    ws.cell(9, 3).value = 'Vùng mà người học chỉ cần nhìn người khác làm mẫu là tự khắc làm theo được'
    # R18C1: bắt buộc -> cần thiết nhất
    ws.cell(18, 1).value = 'Câu 5: Điều kiện môi trường nào là cần thiết nhất để thực hiện một buổi rèn luyện có chủ đích?'
    wb.save(p)
    print('[OK] S02_L02_Quiz updated.')

    # 5. SKL105_S03_L01_Quiz.xlsx
    p = os.path.join(BASE, "Session 03 - Vận dụng kiến thức thành năng lực/Quiz/SKL105_S03_L01_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R14-R17: MVP -> Phiên bản nháp đầu tiên hoàn chỉnh
    ws.cell(14, 1).value = 'Câu 4: Khi học qua thực hành, việc đóng gói "phiên bản nháp đầu tiên hoàn chỉnh" có ý nghĩa gì?'
    ws.cell(14, 3).value = 'Chỉ làm những phần việc dễ dàng và bỏ qua các yêu cầu kỹ thuật phức tạp'
    ws.cell(15, 3).value = 'Chờ đợi đến khi tích lũy đầy đủ mọi kiến thức lý thuyết mới bắt đầu làm việc'
    ws.cell(16, 3).value = 'Tạo ra sản phẩm thực tế ban đầu hoàn chỉnh để nhận phản hồi và nâng cấp dần'
    ws.cell(16, 4).value = 'TRUE'
    ws.cell(17, 3).value = 'Sao chép nguyên văn một sản phẩm có sẵn trên mạng để tiết kiệm thời gian'
    # R18-R21: Kolb -> Công thức học qua thực hành 5 chặng
    ws.cell(18, 1).value = 'Câu 5: Trong công thức học qua thực hành 5 chặng, điều gì giúp kiến thức thực sự chuyển hóa thành năng lực?'
    ws.cell(18, 3).value = 'Việc chỉ tiếp thu lý thuyết trừu tượng và ghi nhớ định nghĩa trong sách vở'
    ws.cell(18, 4).value = 'FALSE'
    ws.cell(19, 3).value = 'Đi qua trọn vẹn chu trình từ tiếp nhận lý thuyết, thực hành đóng gói sản phẩm đến kiểm chứng và cải thiện'
    ws.cell(19, 4).value = 'TRUE'
    ws.cell(20, 3).value = 'Sinh viên chỉ cần quan sát người khác thao tác là có thể thành thạo kỹ năng'
    ws.cell(20, 4).value = 'FALSE'
    ws.cell(21, 3).value = 'Lý thuyết kinh doanh không bao giờ có thể áp dụng được vào trong thực tiễn'
    ws.cell(21, 4).value = 'FALSE'
    wb.save(p)
    print('[OK] S03_L01_Quiz updated.')

    # 6. SKL105_S03_L02_Quiz.xlsx
    p = os.path.join(BASE, "Session 03 - Vận dụng kiến thức thành năng lực/Quiz/SKL105_S03_L02_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R16C3: học vẹt nhanh -> ghi nhớ máy móc nhanh
    if 'học vẹt' in str(ws.cell(16, 3).value):
        ws.cell(16, 3).value = 'Người tóm tắt toàn bộ sách vở thành vài gạch đầu dòng để ghi nhớ máy móc nhanh'
        print(f'[OK] S03_L02_Quiz R16C3 updated: {ws.cell(16, 3).value}')
    wb.save(p)

    # 7. SKL105_S03_Exit_Quiz.xlsx
    p = os.path.join(BASE, "Session 03 - Vận dụng kiến thức thành năng lực/Quiz/SKL105_S03_Exit_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R22C1: MVP -> phiên bản nháp đầu tiên hoàn chỉnh
    ws.cell(22, 1).value = 'Câu 6: Tại sao việc đóng gói phiên bản nháp đầu tiên hoàn chỉnh lại quan trọng đối với người tự học?'
    # R34-R37: Kolb -> Vòng lặp cải tiến liên tục
    ws.cell(34, 1).value = 'Câu 9: Trong vòng lặp cải tiến liên tục, hành động nào giúp người học thực sự nâng tầm chất lượng sản phẩm?'
    ws.cell(34, 3).value = 'Liên tục tham gia các buổi hội thảo trực tuyến mà không áp dụng vào thực tế'
    ws.cell(34, 4).value = 'FALSE'
    ws.cell(35, 3).value = 'Chủ động phân tích nguyên nhân gốc rễ của phản hồi và thử nghiệm điều chỉnh sản phẩm'
    ws.cell(35, 4).value = 'TRUE'
    ws.cell(36, 3).value = 'Chỉ tập trung vào việc đọc thêm sách lý thuyết mà không bao giờ sửa bản nháp'
    ws.cell(36, 4).value = 'FALSE'
    ws.cell(37, 3).value = 'Lắng nghe phản biện của người khác nhưng vẫn giữ nguyên sản phẩm ban đầu'
    ws.cell(37, 4).value = 'FALSE'
    wb.save(p)
    print('[OK] S03_Exit_Quiz updated.')

    # 8. SKL105_S04_L01_Quiz.xlsx
    p = os.path.join(BASE, "Session 04 - Xây dựng năng lực học tập suốt đời/Quiz/SKL105_S04_L01_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R2-R5: Chu kỳ bán rã -> Chu kỳ thay đổi công cụ phần mềm (sau mỗi 2-3 năm)
    ws.cell(2, 1).value = 'Câu 1: Trong kỷ nguyên chuyển đổi số, các công cụ và phần mềm làm việc thường có xu hướng thay đổi theo chu kỳ nào?'
    ws.cell(2, 3).value = 'Kéo dài ổn định từ mười đến mười lăm năm mà hầu như không cần thay đổi gì'
    ws.cell(2, 4).value = 'FALSE'
    ws.cell(3, 3).value = 'Kéo dài khoảng bảy đến mười năm trước khi có sự nâng cấp tính năng phần mềm'
    ws.cell(3, 4).value = 'FALSE'
    ws.cell(4, 3).value = 'Kéo dài khoảng năm đến bảy năm tùy thuộc vào từng quy mô doanh nghiệp cụ thể'
    ws.cell(4, 4).value = 'FALSE'
    ws.cell(5, 3).value = 'Thay đổi nhanh chóng sau mỗi 2 đến 3 năm đòi hỏi người đi làm phải liên tục cập nhật'
    ws.cell(5, 4).value = 'TRUE'
    wb.save(p)
    print('[OK] S04_L01_Quiz updated.')

    # 9. SKL105_S04_L02_Quiz.xlsx
    p = os.path.join(BASE, "Session 04 - Xây dựng năng lực học tập suốt đời/Quiz/SKL105_S04_L02_Quiz.xlsx")
    wb = openpyxl.load_workbook(p)
    ws = wb.active
    # R10-R13: 1-2 mục tiêu -> Giới hạn tối đa 02-03 nguồn tài liệu chất lượng cao nhất
    ws.cell(10, 1).value = 'Câu 3: Trong thành phần "Nguồn tài nguyên" của kế hoạch 90 ngày, người học được khuyến nghị giới hạn như thế nào?'
    ws.cell(10, 3).value = 'Nên thu thập từ năm đến bảy giáo trình và khóa học khác nhau để tích trữ tài liệu'
    ws.cell(10, 4).value = 'FALSE'
    ws.cell(11, 3).value = 'Càng nhiều nguồn tài liệu tải về càng tốt để bao quát toàn bộ mọi kiến thức trên mạng'
    ws.cell(11, 4).value = 'FALSE'
    ws.cell(12, 3).value = 'Chỉ cần tìm kiếm tài liệu ngẫu nhiên trên mạng xã hội bất cứ khi nào rảnh rỗi'
    ws.cell(12, 4).value = 'FALSE'
    ws.cell(13, 3).value = 'Giới hạn tối đa từ 02 đến 03 nguồn tài liệu chất lượng cao nhất và chốt khung giờ cố định'
    ws.cell(13, 4).value = 'TRUE'
    # R18-R21: 15%-20% dự phòng -> Tỷ lệ kỷ luật thực thi hàng tuần mức Xuất sắc (80% - 100%)
    ws.cell(18, 1).value = 'Câu 5: Trong bảng tiêu chí tự nghiệm thu kế hoạch 90 ngày, tỷ lệ kỷ luật thực thi hàng tuần ở mức Xuất sắc là bao nhiêu?'
    ws.cell(18, 3).value = 'Hoàn thành từ 80% đến 100% các phiên tự học theo lịch tuần đã cam kết'
    ws.cell(18, 4).value = 'TRUE'
    ws.cell(19, 3).value = 'Chỉ cần hoàn thành dưới 50% số giờ học đã cam kết mà không cần rà soát tuần'
    ws.cell(19, 4).value = 'FALSE'
    ws.cell(20, 3).value = 'Đạt tỷ lệ từ 30% đến 40% số buổi và phụ thuộc vào cảm hứng học tập ngẫu hứng'
    ws.cell(20, 4).value = 'FALSE'
    ws.cell(21, 3).value = 'Duy trì khoảng 50% đến 70% số buổi nhưng không cần rà soát định kỳ cuối tuần'
    ws.cell(21, 4).value = 'FALSE'
    wb.save(p)
    print('[OK] S04_L02_Quiz updated.')

if __name__ == '__main__':
    fix_markdowns()
    fix_quizzes()
    print('\n=== ALL SKL105 FIXES APPLIED SUCCESSFULLY ===')
