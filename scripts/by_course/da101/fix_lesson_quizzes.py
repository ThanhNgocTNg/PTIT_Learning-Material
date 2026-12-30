from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, openpyxl

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def update_lesson_quiz(rel_path, updates):
    """updates: dict mapping 1-based q_idx -> dict of optional keys: q, a1, a2, a3, a4, isCorrect"""
    path = os.path.join(BASE, rel_path)
    wb = openpyxl.load_workbook(path)
    ws = wb['Template Import Quiz']
    for q_idx, u in updates.items():
        row = q_idx + 1  # row 1 is header
        if 'q' in u:
            ws.cell(row=row, column=1, value=u['q'])
        for i in range(1, 5):
            k = f'a{i}'
            if k in u:
                ws.cell(row=row, column=3 + i, value=u[k])
        if 'isCorrect' in u:
            ws.cell(row=row, column=16, value=u['isCorrect'])
    wb.save(path)
    print(f"Updated {rel_path}")

def main():
    # 1. S01_L01:
    # - Reduce duplication Q1 & Q4 (Q1: Data-Information-Insight; Q4: Vai trò phân tích dữ liệu hỗ trợ ra quyết định, replace currency conversion distractor with raw data vs info confusion)
    # - Q2: remove out-of-scope terms (dữ liệu định danh, bán cấu trúc, định lượng liên tục), use S01 terms (có cấu trúc/phi cấu trúc, định tính/định lượng, sơ cấp/thứ cấp)
    # - Q3: improve distractors (include behavior-only without motive)
    # - Q5: replace sampling bias with business data source mapping (lập bản đồ nguồn dữ liệu kinh doanh)
    # - Keep all stems <= 200 chars, ratio <= 1.35
    update_lesson_quiz(
        "Session 01 - Tổng quan về phân tích dữ liệu/Quiz/DA101_S01_L01_Quiz.xlsx",
        {
            1: {
                'q': "Highlands Coffee ghi nhận giao dịch '14:25, 65000, Phin Sữa Đá' từ POS, tổng hợp doanh thu 14h–17h giảm 22% và phát hiện do thiếu combo văn phòng. Ba lớp giá trị tương ứng là gì?",
            },
            2: {
                'q': "Một chuỗi cà phê cần phân loại bảng lịch sử giao dịch POS lưu dạng hàng–cột và tập hàng nghìn bình luận tự do trên Google Maps. Cặp phân loại đúng nhất là gì?",
                'a1': "Giao dịch POS là dữ liệu có cấu trúc; bình luận khách hàng là phi cấu trúc",
                'a2': "Giao dịch POS là dữ liệu định tính; bình luận khách hàng là dữ liệu định lượng",
                'a3': "Giao dịch POS là dữ liệu phi cấu trúc; bình luận khách hàng là có cấu trúc",
                'a4': "Giao dịch POS là dữ liệu thứ cấp; bình luận khách hàng là dữ liệu định lượng",
                'isCorrect': 1,
            },
            3: {
                'q': "Chuỗi trà sữa muốn tìm hiểu lý do khách rời bỏ ứng dụng đặt đồ uống sau 7 ngày cài đặt. Cách thu thập dữ liệu sơ cấp nào nắm bắt đủ cả hành vi lẫn động cơ?",
                'a1': "Chỉ xem nhật ký lượt mở ứng dụng mà không hỏi lý do khách ngừng đặt hàng",
                'a2': "Mua báo cáo tổng quan ngành đồ uống từ đơn vị nghiên cứu thị trường bên ngoài",
                'a3': "Kết hợp nhật ký hành vi trên ứng dụng cùng khảo sát ngắn nhóm khách rời bỏ",
                'a4': "Tổng hợp các bài viết báo chí về xu hướng tiêu dùng đồ uống của giới trẻ",
                'isCorrect': 3,
            },
            4: {
                'q': "Vì sao báo cáo 'Doanh thu tháng 8 đạt 1,18 tỷ đồng, giảm 9% so với tháng 7' mới dừng ở Thông tin (Information) chứ chưa giúp lãnh đạo ra quyết định ngay?",
                'a1': "Báo cáo vẫn đang là dữ liệu thô rời rạc chưa qua bước tổng hợp ban đầu nào",
                'a2': "Báo cáo chưa dùng dữ liệu sơ cấp từ khảo sát nên số liệu doanh thu không đúng",
                'a3': "Báo cáo dùng dữ liệu nội bộ nên không phản ánh được biến động thực tế của quán",
                'a4': "Báo cáo mới mô tả biến động bề mặt, chưa chỉ rõ nguyên nhân gốc và hành động",
                'isCorrect': 4,
            },
            5: {
                'q': "Khi lập bản đồ nguồn dữ liệu để giải quyết bài toán giảm tỷ lệ hủy đơn giao hàng, sau khi xác định mục tiêu kinh doanh, chuyên viên cần làm gì tiếp theo?",
                'a1': "Mua ngay báo cáo ngành từ bên ngoài trước khi kiểm tra dữ liệu nội bộ công ty",
                'a2': "Thu thập toàn bộ bảng dữ liệu mọi phòng ban dù không liên quan đến giao hàng",
                'a3': "Liệt kê hệ thống đang lưu dữ liệu đơn hàng, vận chuyển và phản hồi khách hàng",
                'a4': "Xóa bỏ mọi dữ liệu định tính dạng văn bản vì chỉ phân tích được dữ liệu số",
                'isCorrect': 3,
            },
        }
    )

    # 2. S01_L02: sync 5-step process & shorten Q3, Q4, Q5
    update_lesson_quiz(
        "Session 01 - Tổng quan về phân tích dữ liệu/Quiz/DA101_S01_L02_Quiz.xlsx",
        {
            1: {
                'q': "Trong quy trình phân tích dữ liệu 5 bước (Xác định vấn đề, Thu thập, Làm sạch, Phân tích, Trình bày & Đề xuất), vai trò cốt lõi của bước đầu tiên là gì?",
            },
            3: {
                'q': "Xuất 12.000 dòng giao dịch POS, chuyên viên thấy nhiều mã hóa đơn trùng và sai định dạng ngày. Theo quy trình 5 bước, cần làm gì ngay trước khi tính doanh thu?",
            },
            4: {
                'q': "Chuyên viên làm sạch dữ liệu và tính 25 chỉ số, nhưng khi báo cáo Giám đốc lại chỉ chiếu bảng số thô mà không có khuyến nghị. Bước nào trong quy trình 5 bước đã thất bại?",
            },
            5: {
                'q': "Nhóm nhận bài toán giảm tỷ lệ hủy đơn nội thành quý 3 nhưng lại mất 2 tuần thu thập chi phí thuê mặt bằng và đánh giá nhân sự kho. Rủi ro lớn nhất là gì?",
            },
        }
    )

    # 3. S02_L01: shorten Q1 and Q4
    update_lesson_quiz(
        "Session 02 - Tổ chức và làm sạch dữ liệu/Quiz/DA101_S02_L01_Quiz.xlsx",
        {
            1: {
                'q': "Trong bảng đơn hàng chuẩn trên Google Sheets, mỗi dòng là một đơn hàng, mỗi cột là một thuộc tính (Ngày đặt, Kênh bán, Doanh thu). Ba thành phần cấu trúc tương ứng là gì?",
            },
            4: {
                'q': "Bảng bán hàng gộp ô (Merge cells) ở cột 'Khu vực' và chèn dòng 'Tổng miền' xen giữa bảng. Khi áp dụng Sort hoặc Pivot Table, lỗi cấu trúc nào sẽ phát sinh?",
            },
        }
    )

    # 4. S02_L02: fix Q3 (5 nhóm lỗi -> 4 nhóm lỗi), shorten Q1 and Q5
    update_lesson_quiz(
        "Session 02 - Tổ chức và làm sạch dữ liệu/Quiz/DA101_S02_L02_Quiz.xlsx",
        {
            1: {
                'q': "Khi kiểm tra dữ liệu đơn hàng, các giá trị 'HN', 'Ha Noi', 'Hà Nội' và 'ha noi' cùng xuất hiện ở cột Tỉnh/Thành. Đây là biểu hiện của nhóm lỗi nào?",
            },
            3: {
                'q': "Cột 'Số lượng mua' xuất hiện giá trị `-3`, còn cột 'Tuổi khách hàng' xuất hiện giá trị `215`. Hai sai sót này thuộc nhóm lỗi dữ liệu nào trong 4 nhóm lỗi phổ biến?",
            },
            5: {
                'q': "Hai dòng có cùng mã `Order_ID = DH099`, nhưng dòng 1 là Áo Polo (299.000đ) và dòng 2 là Quần Short (249.000đ). Nếu vội xóa dòng 2 vì nghĩ là trùng lặp, sai lầm gì xảy ra?",
            },
        }
    )

    # 5. S02_L03: replace Q3 (was ### from L02) with Conditional Formatting; shorten Q2 and Q5
    update_lesson_quiz(
        "Session 02 - Tổ chức và làm sạch dữ liệu/Quiz/DA101_S02_L03_Quiz.xlsx",
        {
            2: {
                'q': "Khi đổi 'HN' thành 'Hà Nội' ở cột Thành phố bằng `Find and Replace (Ctrl + H)`, cần tích chọn tùy chọn nào để tránh sửa nhầm từ 'TNHH' hay 'KHN01'?",
            },
            3: {
                'q': "Để tự động tô màu đỏ các ô trống ở cột 'Số điện thoại' và các ô giá trị âm ở cột 'Số lượng' nhằm kiểm tra nhanh dữ liệu lỗi, công cụ Google Sheets nào phù hợp nhất?",
                'a1': "Dùng Remove Duplicates để tự động tô màu cảnh báo các ô dữ liệu lỗi",
                'a2': "Dùng Conditional Formatting thiết lập quy tắc Is empty và Less than 0",
                'a3': "Dùng Find and Replace để tìm các ô trống rồi đổi màu nền từng ô một",
                'a4': "Dùng Sort range để đẩy toàn bộ ô trống lên đầu rồi tô màu thủ công",
                'isCorrect': 2,
            },
            5: {
                'q': "Khi chạy `Remove duplicates` trên bảng 8 cột (có `Order_ID` và `Product_SKU`), tích chọn 'Select all' khác gì so với chỉ tích chọn duy nhất cột `Order_ID`?",
            },
        }
    )

    # 6. S04_L01: fix Q1 distractor =TEXT(A2) -> =TEXT(A2, "dd"); shorten Q1, Q2, Q4, Q5
    update_lesson_quiz(
        "Session 04 - Làm sạch dữ liệu nâng cao/Quiz/DA101_S04_L01_Quiz.xlsx",
        {
            1: {
                'q': "Trong Google Sheets, ngày hợp lệ `15/03/2025` được lưu dạng số thứ tự (serial number). Bộ ba hàm nào trích xuất lần lượt ngày, tháng và năm từ ô `A2`?",
                'a1': "Hàm `=VALUE(A2)`, hàm `=TEXT(A2, \"dd\")` và hàm `=TODAY()`",
            },
            2: {
                'q': "Cột `Ngay_Ban` chứa chuỗi ISO `'2025-04-18'` đang căn lề trái nên không nhóm được theo tháng. Công thức nào chuyển trực tiếp ô `A2` sang giá trị ngày chuẩn?",
            },
            4: {
                'q': "Trong tệp có Locale `United States`, ô `A2` chứa `'25/04/2025'` căn lề trái và công thức `=MONTH(A2)` báo lỗi `#VALUE!`. Nguyên nhân gốc rễ là gì?",
            },
            5: {
                'q': "Nửa đầu cột `Ngay_Ban` ở định dạng `DD/MM/YYYY`, nửa sau ở `MM/DD/YYYY` khiến ngày `06/08/2025` bị lẫn tháng 6 và tháng 8. Cách kiểm soát an toàn nhất là gì?",
            },
        }
    )

    # 7. S04_L02: shorten Q4
    update_lesson_quiz(
        "Session 04 - Làm sạch dữ liệu nâng cao/Quiz/DA101_S04_L02_Quiz.xlsx",
        {
            4: {
                'q': "Viết `=SPLIT(A2, \"-\")` tại ô `B2` để tách `BT-HN-42` ra `B2:D2` nhưng gặp lỗi `#REF! Array result was not expanded because it would overwrite data in C2`. Nguyên nhân là gì?",
            },
        }
    )

    # 8. S04_L03: shorten Q4 slightly
    update_lesson_quiz(
        "Session 04 - Làm sạch dữ liệu nâng cao/Quiz/DA101_S04_L03_Quiz.xlsx",
        {
            4: {
                'q': "Sau khi dùng cột phụ `E` viết `=PROPER(TRIM(A2))` làm sạch cột `A`, sinh viên xóa ngay cột `A` mà chưa `Paste values only`. Chuyện gì xảy ra ở cột `E`?",
            },
        }
    )

    # 9. S06_L03: Q1 'Shopee' -> "Shopee" in all 4 options; Q5 Structural Analysis -> Composition Analysis
    update_lesson_quiz(
        "Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_L03_Quiz.xlsx",
        {
            1: {
                'a1': 'Sử dụng cú pháp hàm =SUMIFS(C2:C500, "Shopee", E2:E500) với vùng điều kiện đặt trước vùng tính tổng',
                'a2': 'Sử dụng cú pháp hàm =SUMIF(C2:C500, "Shopee", E2:E500) để tính tổng có một điều kiện tiêu chí xác định',
                'a3': 'Sử dụng cú pháp hàm =COUNTIF(C2:C500, "Shopee", E2:E500) để vừa đếm đơn hàng vừa cộng dồn tiền bán',
                'a4': 'Sử dụng cú pháp hàm =SUM(C2:C500 = "Shopee" * E2:E500) mà không cần bọc trong công thức mảng Array',
            },
            5: {
                'q': "Tư duy phân tích cơ cấu (Composition Analysis) trong kinh doanh giúp nhà quản trị trả lời câu hỏi cốt lõi nào sau đây?",
            },
        }
    )

if __name__ == '__main__':
    main()
