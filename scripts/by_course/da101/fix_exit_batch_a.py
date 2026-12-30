from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, openpyxl

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def update_exit_quiz(rel_path, updates):
    """updates: dict mapping 1-based q_idx -> dict of optional keys: q, a1..a4, isCorrect, e1..e4"""
    path = os.path.join(BASE, rel_path)
    wb = openpyxl.load_workbook(path)
    ws = wb['Template Import Quiz']
    for q_idx, u in updates.items():
        row = q_idx + 1
        if 'q' in u:
            ws.cell(row=row, column=1, value=u['q'])
        for i in range(1, 5):
            if f'a{i}' in u:
                ws.cell(row=row, column=5 + i, value=u[f'a{i}'])
            if f'e{i}' in u:
                ws.cell(row=row, column=10 + i, value=u[f'e{i}'])
        if 'isCorrect' in u:
            ws.cell(row=row, column=10, value=u['isCorrect'])
    wb.save(path)
    print(f"Updated {rel_path}")

def main():
    # ==================== S01 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 01 - Tổng quan về phân tích dữ liệu/Quiz/DA101_S01_Exit_Quiz.xlsx",
        {
            # Replace Q4 (remove Nominal/Ordinal, Discrete/Continuous -> use 3 basic pairs: Định tính/Định lượng, Có cấu trúc/Phi cấu trúc, Sơ cấp/Thứ cấp)
            4: {
                'q': "Một công ty thương mại điện tử lưu bảng khách hàng gồm các cột: Mã KH, Tuổi, Hạng thành viên (Bạc/Vàng/Kim cương), Tổng chi tiêu. Cặp phân loại đúng cho 'Tuổi' và 'Hạng thành viên' là gì?",
                'a1': "Tuổi là dữ liệu sơ cấp; Hạng thành viên là dữ liệu phi cấu trúc",
                'e1': "Sai. Vì cả hai cột đều nằm trong bảng có cấu trúc và không phân loại theo nguồn thu thập trong ngữ cảnh này.",
                'a2': "Tuổi là dữ liệu định tính; Hạng thành viên là dữ liệu định lượng",
                'e2': "Sai. Vì Tuổi đo bằng con số nên là định lượng, còn Hạng thành viên là nhãn phân loại nên là định tính.",
                'a3': "Tuổi là dữ liệu phi cấu trúc; Hạng thành viên là dữ liệu thứ cấp",
                'e3': "Sai. Vì cả hai cột đều nằm gọn trong bảng dữ liệu có cấu trúc cố định theo hàng và cột.",
                'a4': "Tuổi là dữ liệu định lượng; Hạng thành viên là dữ liệu định tính",
                'e4': "Đúng. Vì Tuổi biểu diễn bằng con số có thể tính toán thống kê, còn Hạng thành viên là nhãn phân loại không cộng trừ trực tiếp.",
                'isCorrect': 4,
            },
            # Replace Q5 (remove Nominal/Ordinal/Continuous/Discrete)
            5: {
                'q': "Trong hồ sơ đơn hàng của hãng thời trang trực tuyến, cột 'Thành phố giao hàng' chứa các nhãn Hà Nội, Đà Nẵng, Cần Thơ dùng để phân nhóm địa lý. Đây là nhóm dữ liệu nào?",
                'a1': "Dữ liệu định tính có cấu trúc, dùng để phân loại nhóm khu vực",
                'e1': "Đúng. Vì tên thành phố là nhãn phân loại không tính toán số học (định tính) và được lưu gọn trong cột bảng (có cấu trúc).",
                'a2': "Dữ liệu định lượng có cấu trúc, dùng để tính trung bình cộng vùng",
                'e2': "Sai. Vì tên địa danh không phải con số định lượng nên không thể áp dụng phép tính trung bình cộng.",
                'a3': "Dữ liệu định tính phi cấu trúc, không thể lưu trong bảng tính",
                'e3': "Sai. Vì cột Thành phố giao hàng đã được lưu ngăn nắp theo từng ô trong bảng dữ liệu có cấu trúc.",
                'a4': "Dữ liệu thứ cấp phi cấu trúc, thu thập từ bài viết mạng xã hội",
                'e4': "Sai. Vì dữ liệu đơn hàng xuất từ hệ thống nội bộ doanh nghiệp là dữ liệu sơ cấp có cấu trúc.",
                'isCorrect': 1,
            },
            # Replace Q7 (remove JSON/XML semi-structured -> structured vs unstructured)
            7: {
                'q': "Bộ phận Chăm sóc khách hàng lưu đồng thời bảng lịch sử đơn hàng (hàng–cột cố định) và thư mục chứa hàng nghìn đoạn ghi âm cuộc gọi khiếu nại. Cách phân loại chính xác nhất là gì?",
                'a1': "Lịch sử đơn hàng là dữ liệu định tính; ghi âm cuộc gọi là định lượng",
                'e1': "Sai. Vì bảng đơn hàng chứa nhiều trường định lượng như giá trị đơn, còn ghi âm cuộc gọi không phải dữ liệu định lượng.",
                'a2': "Cả hai đều là dữ liệu có cấu trúc vì đều được lưu trên máy chủ công ty",
                'e2': "Sai. Vì việc lưu chung máy chủ không biến tệp âm thanh tự do thành bảng có hàng và cột cố định.",
                'a3': "Lịch sử đơn hàng là dữ liệu thứ cấp; ghi âm cuộc gọi là dữ liệu sơ cấp",
                'e3': "Sai. Vì cả hai nguồn đều do chính doanh nghiệp trực tiếp thu thập trong quá trình vận hành nên đều là dữ liệu sơ cấp.",
                'a4': "Lịch sử đơn hàng là có cấu trúc; ghi âm cuộc gọi là phi cấu trúc",
                'e4': "Đúng. Vì bảng đơn hàng tổ chức chặt theo hàng–cột (có cấu trúc), còn tệp âm thanh tự do không theo lược đồ bảng (phi cấu trúc).",
                'isCorrect': 4,
            },
            # Sync Q10, Q11 to 5-step process
            10: {
                'q': "Một công ty logistics đối mặt tình trạng giao hàng trễ hẹn tăng mạnh. Để bắt đầu quy trình phân tích 5 bước chuẩn xác, câu hỏi phân tích nào sau đây đúng trọng tâm nhất?",
            },
            11: {
                'q': "Chuyên viên phân tích đối chiếu cột 'Số lượng' và phát hiện 35 dòng có giá trị âm (-2, -5) cùng nhiều tên tỉnh viết tắt lộn xộn. Công việc xử lý các lỗi này nằm ở bước nào trong quy trình 5 bước?",
            },
            # Replace Q14 (remove Discrete/Continuous -> Primary vs Secondary + Internal vs External)
            14: {
                'q': "Để lập kế hoạch mở thêm chi nhánh trà sữa tại Đà Nẵng, nhóm phân tích cần kết hợp dữ liệu doanh thu POS nội bộ với báo cáo mật độ dân cư từ Tổng cục Thống kê. Hai nguồn này lần lượt thuộc nhóm nào?",
                'a1': "Doanh thu POS là dữ liệu sơ cấp; báo cáo dân cư là dữ liệu thứ cấp",
                'e1': "Đúng. Vì doanh thu POS do chính doanh nghiệp ghi nhận trực tiếp (sơ cấp), còn báo cáo dân cư là số liệu công bố sẵn từ bên ngoài (thứ cấp).",
                'a2': "Doanh thu POS là dữ liệu thứ cấp; báo cáo dân cư là dữ liệu sơ cấp",
                'e2': "Sai. Vì bị đảo ngược khái niệm giữa dữ liệu tự thu thập trực tiếp và dữ liệu có sẵn do tổ chức khác công bố.",
                'a3': "Cả hai đều là dữ liệu phi cấu trúc vì đến từ hai hệ thống khác nhau",
                'e3': "Sai. Vì bảng giao dịch POS và bảng thống kê dân cư đều là dữ liệu có cấu trúc dạng hàng–cột.",
                'a4': "Cả hai đều là dữ liệu định tính vì đều dùng để đánh giá địa điểm mở",
                'e4': "Sai. Vì doanh thu và mật độ dân cư đều là số liệu đo lường định lượng, không phải dữ liệu định tính.",
                'isCorrect': 1,
            },
            # Sync Q17 to 5-step process
            17: {
                'q': "Trong bước Trình bày & Đề xuất của quy trình phân tích 5 bước, chuyên viên chuẩn bị báo cáo cho Giám đốc Vận hành (ít thời gian, cần ra quyết định ngay). Cách tổ chức nội dung nào hiệu quả nhất?",
            },
            # Revise Q21 (remove non-response bias term -> direct explanation)
            21: {
                'e1': "Sai. Vì mức thiếu tới 65% làm mất tính đại diện của mẫu khảo sát, dễ gây sai lệch nghiêm trọng khi phân khúc khách hàng.",
            },
            # Revise Q25 (remove AOV term -> giá trị bình quân mỗi đơn hàng)
            25: {
                'e3': "Sai. Vì lỗi trùng lặp làm tăng ảo số đơn chứ không làm giảm, và sự khác biệt giá trị bình quân mỗi đơn hàng có thể do cơ cấu sản phẩm.",
            },
            # Revise Q26 (remove biến định tính định danh & XML -> dữ liệu định tính dùng để phân nhóm)
            26: {
                'q': "Khi kiểm tra dữ liệu khách hàng đăng ký thẻ thành viên, chuyên viên thấy đồng nghiệp lấy cột 'Mã vùng' (10, 20, 30, 40) để tính giá trị trung bình cộng. Sai lầm phân tích nào đã xảy ra?",
                'a1': "Nhầm lẫn giữa dữ liệu có cấu trúc với dữ liệu phi cấu trúc tự do",
                'e1': "Sai. Vì dữ liệu nằm trong bảng cột rõ ràng và không liên quan đến dữ liệu phi cấu trúc.",
                'a2': "Áp dụng phép tính định lượng lên dữ liệu định tính dùng để phân nhóm",
                'e2': "Đúng. Vì Mã vùng (10, 20, 30, 40) chỉ là nhãn định tính đại diện cho từng khu vực, tính trung bình cộng các mã này hoàn toàn vô nghĩa.",
                'a3': "Thiếu bước thu thập dữ liệu sơ cấp từ nhóm khách hàng mới đăng ký",
                'e3': "Sai. Vì dữ liệu đã được thu thập sẵn trong hệ thống đăng ký, lỗi phát sinh ở bước lựa chọn phép tính phân tích.",
                'a4': "Dùng sai định dạng ngày tháng khi chuyển đổi dữ liệu sang bảng tính",
                'e4': "Sai. Vì cột Mã vùng không liên quan đến kiểu dữ liệu ngày tháng hay thời gian.",
                'isCorrect': 2,
            },
            # Replace Q28 (remove Correlation/Causation from S12 -> GIGO / missing data verification before decision)
            28: {
                'q': "Nhóm phân tích chuỗi F&B thấy doanh thu tháng 9 tăng 30% so với tháng 8 nên vội đề xuất tăng gấp đôi ngân sách quảng cáo, nhưng chưa phát hiện bảng giao dịch có hơn 20% hóa đơn bị ghi nhận trùng. Sai lầm cốt lõi ở đây là gì?",
                'a1': "Vi phạm nguyên tắc GIGO khi ra quyết định trên dữ liệu chưa làm sạch",
                'e1': "Đúng. Vì bỏ qua bước làm sạch khiến dữ liệu trùng tạo tăng trưởng ảo; phân tích trên dữ liệu 'rác' dẫn đến quyết định đầu tư sai lầm (GIGO).",
                'a2': "Trộn lẫn dữ liệu nội bộ của cửa hàng với dữ liệu thứ cấp từ đối thủ",
                'e2': "Sai. Vì số liệu đều xuất phát từ hệ thống giao dịch nội bộ của chuỗi F&B, không trộn lẫn nguồn bên ngoài.",
                'a3': "Thiếu biểu đồ màu sắc bắt mắt khi trình bày báo cáo cho ban lãnh đạo",
                'e3': "Sai. Vì hình thức biểu đồ đẹp không thể khắc phục sai lệch nghiêm trọng do số liệu gốc bị trùng lặp.",
                'a4': "Dùng sai dữ liệu định lượng thay vì thu thập thêm dữ liệu định tính",
                'e4': "Sai. Vì doanh thu là dữ liệu định lượng phù hợp; vấn đề cốt lõi nằm ở chất lượng dữ liệu chưa được làm sạch.",
                'isCorrect': 1,
            },
            # Sync Q32 to 5-step process
            32: {
                'q': "Một doanh nghiệp bán lẻ áp dụng quy trình 5 bước để phân tích hiệu quả chương trình khách hàng thân thiết, nhưng sau khi trình bày kết quả, ban lãnh đạo nảy sinh câu hỏi mới về nhóm khách ngủ đông 90 ngày. Điều này phản ánh đặc tính nào?",
                'a4': "Quy trình 5 bước đã thất bại hoàn toàn vì không trả lời hết mọi vấn đề",
            },
            # Revise Q39 (remove thiên kiến sống sót -> direct explanation)
            39: {
                'q': "Một doanh nghiệp giáo dục trực tuyến muốn thiết kế khảo sát sơ cấp đánh giá mức độ hài lòng khóa học sao cho hạn chế sai lệch mẫu và giảm lỗi làm sạch dữ liệu về sau. Thiết kế nào tối ưu nhất?",
                'e1': "Sai. Vì chỉ hỏi nhóm điểm cao tạo sai lệch chọn mẫu nghiêm trọng, bỏ sót nguyên nhân khiến nhóm học viên khác bỏ dở.",
                'e2': "Đúng. Vì thu thập phản hồi từ cả học viên hoàn thành lẫn bỏ dở giúp tránh chỉ nhìn thấy nhóm hài lòng, còn thang điểm cố định giúp dữ liệu sạch, dễ phân tích.",
            },
            # Sync Q42 to 5-step process
            42: {
                'q': "Nhóm của bạn phải xây dựng quy trình 5 bước cho một dự án phân tích mới chỉ có thời hạn 5 ngày làm việc. Cách phân bổ kế hoạch làm việc nào thực tế và giảm thiểu rủi ro làm lại cao nhất?",
            },
            # Revise Q44 (replace Data Dictionary -> danh mục mô tả các cột dữ liệu / quy chuẩn thu thập thống nhất)
            44: {
                'a4': "Ban hành quy chuẩn thu thập thống nhất về tên cột, đơn vị và định dạng",
                'e4': "Đúng. Vì ban hành danh mục mô tả các cột dữ liệu và quy chuẩn nhập liệu thống nhất giúp giải quyết tận gốc sự không nhất quán giữa các phòng ban.",
            },
        }
    )

    # ==================== S02 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 02 - Tổ chức và làm sạch dữ liệu/Quiz/DA101_S02_Exit_Quiz.xlsx",
        {
            # Q1: focus on duplicating Raw_Data & checking Locale instead of Import dialog option
            1: {
                'q': "Khi vừa nhập tệp `coolmate_raw_orders.csv` có nhiều lỗi định dạng ngày và số vào Google Sheets, thao tác bắt buộc đầu tiên trước khi chỉnh sửa bất kỳ ô dữ liệu nào là gì?",
                'a1': "Giữ nguyên tab 01_Raw_Data, nhân bản sang 02_Clean_Data và kiểm tra Locale",
                'e1': "Đúng. Vì giữ nguyên tab gốc giúp luôn có bản đối soát khi sai sót, còn kiểm tra Locale ngăn bảng tính hiểu nhầm ngày DD/MM thành MM/DD.",
                'a2': "Sửa trực tiếp trên tab gốc rồi xóa tệp CSV để tiết kiệm bộ nhớ lưu trữ",
                'e2': "Sai. Vì sửa trực tiếp trên dữ liệu gốc làm mất khả năng đối chiếu và khôi phục khi thao tác nhầm.",
                'a3': "Gộp 3 dòng đầu làm tiêu đề trang trí rồi chèn ngay dòng tổng ở cuối bảng",
                'e3': "Sai. Vì gộp ô và chèn dòng tổng làm hỏng cấu trúc bảng phẳng, gây lỗi khi chạy Sort, Filter hay Pivot Table.",
                'a4': "Chuyển toàn bộ cột số tiền sang định dạng Plain text để không bị đổi số",
                'e4': "Sai. Vì chuyển cột tiền sang văn bản khiến các phép tính tổng và thống kê không thể cộng được giá trị số.",
                'isCorrect': 1,
            },
            # Q36: remove =COUNTIF(...)>1 from explanation_3
            36: {
                'e3': "Đúng. Vì thiết lập các quy tắc Conditional Formatting có sẵn (như Is empty cho ô trống, Less than 0 cho số âm) kèm mã màu phân biệt giúp nhận diện trực quan nhanh các lỗi cần xử lý.",
            },
            # Q39: Data Cleaning Log -> Data Audit Log
            39: {
                'a4': "Tạo bảng nhật ký Data Audit Log ghi rõ loại lỗi, số lượng, cách xử lý và lý do",
                'e4': "Đúng. Vì Data Audit Log đảm bảo tính minh bạch, khả năng kiểm toán và giúp lãnh đạo hiểu rõ giới hạn độ tin cậy của dữ liệu.",
            },
            # Q41: clarify Protect sheet purpose is protecting Raw_Data
            41: {
                'e2': "Đúng. Vì bảo vệ tab `01_Raw_Data` bằng tính năng khóa chỉnh sửa (Protect sheet) thực thi trực tiếp nguyên tắc bảo toàn dữ liệu gốc, ngăn thành viên trong nhóm vô tình ghi đè.",
            },
        }
    )

    # ==================== S03 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản/Quiz/DA101_S03_Exit_Quiz.xlsx",
        {
            # Q1: shift focus from Import dialog details to preserving 01_Raw_Data and duplicating 02_Clean_Data
            1: {
                'q': "Khi tiếp nhận bảng dữ liệu đơn hàng đa kênh `coolmate_multichannel_orders_dirty.csv` đã tải lên Google Sheets để bắt đầu buổi thực hành làm sạch, bước tổ chức trang tính nào phải làm đầu tiên?",
                'a1': "Sửa trực tiếp các lỗi chính tả trên tab gốc để tiết kiệm thời gian thao tác",
                'e1': "Sai. Vì sửa trực tiếp trên dữ liệu gốc sẽ phá hủy bản đối chứng ban đầu, không thể kiểm tra lại khi xảy ra sai sót.",
                'a2': "Đổi tên bảng sang tab mới rồi xóa bỏ toàn bộ các dòng có ô trống bất kỳ",
                'e2': "Sai. Vì không được xóa hàng loạt dòng trống khi chưa phân biệt ô trống hợp lệ (như mã giảm giá) với dữ liệu thiếu bắt buộc.",
                'a3': "Giữ nguyên tab 01_Raw_Data và nhân bản sang tab 02_Clean_Data để xử lý",
                'e3': "Đúng. Vì tách riêng tab dữ liệu gốc nguyên bản và tab làm sạch giúp bảo toàn nguồn đối soát xuyên suốt quá trình xử lý.",
                'a4': "Gộp các ô tiêu đề ở dòng 1 và dòng 2 cho đẹp mắt trước khi bật bộ lọc",
                'e4': "Sai. Vì gộp ô tiêu đề phá vỡ cấu trúc bảng phẳng, gây lỗi ngay khi dùng Filter và Sort.",
                'isCorrect': 3,
            },
            # Q9: replace COUNTBLANK with Filter (Blanks) or Conditional Formatting (Is empty)
            9: {
                'q': "Bạn cần kiểm tra nhanh xem bảng `02_Clean_Data` sau khi làm sạch còn ô trống nào ở cột bắt buộc `Order_ID` (`A2:A1500`) hay không bằng công cụ trực quan đã học. Cách nào chính xác nhất?",
                'a1': "Đổi định dạng cột Order_ID sang Number để các ô trống tự hiện lỗi đỏ",
                'e1': "Sai. Vì đổi định dạng sang Number không đánh dấu ô trống và còn làm hỏng định dạng mã đơn dạng chuỗi.",
                'a2': "Bật Filter kiểm tra mục (Blanks) hoặc dùng Conditional Formatting (Is empty)",
                'e2': "Đúng. Vì Filter lọc riêng `(Blanks)` hoặc Conditional Formatting với quy tắc `Is empty` giúp phát hiện tức thì 100% ô trống ở cột bắt buộc.",
                'a3': "Dùng Remove duplicates trên cột A để tự động xóa toàn bộ các ô đang trống",
                'e3': "Sai. Vì Remove duplicates chỉ giữ lại một ô trống đầu tiên và còn xóa nhầm các mã đơn hợp lệ có nhiều dòng sản phẩm.",
                'a4': "Cuộn chuột nhìn lướt 50 dòng đầu tiên trên màn hình để xác nhận đã đủ dữ liệu",
                'e4': "Sai. Vì nhìn lướt bằng mắt thường dễ bỏ sót các ô trống nằm sâu ở giữa hoặc cuối bảng 1.500 dòng.",
                'isCorrect': 2,
            },
            # Q10: remove COUNTA, use Filter / Conditional Formatting (Is empty)
            10: {
                'a3': "Mở phễu Filter xác nhận chỉ có `(Blanks)` hoặc tô màu bằng `Is empty`",
                'e3': "Đúng. Vì danh sách Filter chỉ có duy nhất `(Blanks)` hoặc Conditional Formatting `Is empty` phủ kín cột xác nhận tuyệt đối không có dữ liệu ẩn bên dưới.",
            },
            # Q13: replace COUNTUNIQUE with Remove duplicates notification
            13: {
                'q': "Trong buổi thực hành, sau khi chạy `Data -> Data cleanup -> Remove duplicates` trên toàn bộ bảng 800 dòng để loại bỏ bản ghi trùng hoàn toàn, làm thế nào ghi nhận chính xác số dòng đã bị xóa vào báo cáo?",
                'a1': "Tự ước lượng khoảng 5% tổng số dòng ban đầu rồi điền vào báo cáo",
                'e1': "Sai. Vì mọi con số trong báo cáo làm sạch dữ liệu phải đối chiếu chính xác tuyệt đối, không được ước lượng cảm tính.",
                'a2': "Đếm thủ công bằng mắt từng dòng từ đầu đến cuối trang tính sau khi xóa",
                'e2': "Sai. Vì đếm thủ công trên bảng 800 dòng vừa mất thời gian vừa rất dễ đếm sót hoặc nhầm lẫn.",
                'a3': "Đọc hộp thoại thông báo số dòng trùng đã xóa và số dòng duy nhất còn lại",
                'e3': "Đúng. Vì ngay sau khi chạy `Remove duplicates`, Google Sheets hiển thị thông báo chính xác số bản ghi trùng đã xóa và số bản ghi duy nhất giữ lại.",
                'a4': "Tắt bộ lọc Filter rồi bấm sắp xếp Z->A để hệ thống tự hiện số dòng xóa",
                'e4': "Sai. Vì thao tác sắp xếp chỉ đổi thứ tự hiển thị dòng chứ không báo cáo số lượng bản ghi đã bị loại bỏ.",
                'isCorrect': 3,
            },
            # Q15: replace custom formula =D2<C2 with Conditional Formatting (Is empty) + Format -> Number -> Date
            15: {
                'q': "Cột `Ngay_Dat_Hang` (cột C) trong bảng đơn hàng vừa có vài ô bị bỏ trống, vừa có các ô ngày bị hiển thị thành số lạ như `45780`. Chuỗi thao tác trực quan nào giúp phát hiện ô trống và khôi phục hiển thị ngày chuẩn?",
                'a1': "Xóa cột C và gõ lại ngày hiện tại cho toàn bộ 500 đơn hàng trong bảng",
                'e1': "Sai. Vì thay toàn bộ bằng ngày hiện tại làm sai lệch hoàn toàn lịch sử thời gian đặt hàng của doanh nghiệp.",
                'a2': "Đổi định dạng cột C sang Plain text để số `45780` tự chuyển thành ngày",
                'e2': "Sai. Vì Plain text chỉ biến số `45780` thành chuỗi chữ `'45780'` chứ không khôi phục định dạng ngày tháng.",
                'a3': "Dùng Find and Replace tìm số `45780` và thay thế bằng chữ `'Trống'`",
                'e3': "Sai. Vì `45780` là giá trị ngày hợp lệ lưu dạng số thứ tự, thay bằng chữ sẽ phá hỏng dữ liệu ngày thật.",
                'a4': "Dùng Conditional Formatting (Is empty) tìm ô trống và Format -> Number -> Date",
                'e4': "Đúng. Vì `Is empty` tô nổi bật mọi ô thiếu ngày để rà soát, còn `Format -> Number -> Date` khôi phục ngay hiển thị ngày chuẩn từ số thứ tự.",
                'isCorrect': 4,
            },
            # Q19: remove COUNTUNIQUE from stem and options
            19: {
                'q': "Trong buổi thực hành, sinh viên A chạy `Remove duplicates` chọn toàn bộ 9 cột trên bảng 600 dòng và báo cáo 'Đã hết trùng lặp'. Tuy nhiên, khi sắp xếp theo `Order_ID` và kiểm tra lại vẫn thấy 14 cặp dòng trùng mã `Order_ID`. Nguyên nhân hợp lý nhất là gì?",
                'a1': "Công cụ `Remove duplicates` chỉ xóa tối đa 20 dòng trong mỗi lần chạy",
                'e1': "Sai. Vì Remove duplicates không giới hạn 20 dòng; nó xử lý toàn bộ vùng dữ liệu được chọn.",
                'a2': "Công cụ `Sort` tự động tạo thêm 14 bản sao mới khi sắp xếp bảng tính",
                'e2': "Sai. Vì Sort chỉ thay đổi thứ tự hiển thị các dòng hiện có, không bao giờ tự nhân bản thêm dữ liệu.",
                'a3': "Dòng tiêu đề ở hàng 1 đã bị lặp lại tới 14 lần trong quá trình nhập",
                'e3': "Sai. Vì lỗi phát sinh trên các mã `Order_ID` giao dịch cụ thể chứ không phải lặp dòng tiêu đề.",
                'a4': "Các dòng trùng `Order_ID` nhưng khác giá trị ở ít nhất 1 cột khác nên chưa xóa",
                'e4': "Đúng. Vì khi chọn tất cả 9 cột, chỉ dòng giống hệt cả 9 cột mới bị xóa; các dòng cùng `Order_ID` nhưng khác sản phẩm, trạng thái hoặc lỗi nhập lệch 1 ô vẫn còn lại.",
                'isCorrect': 4,
            },
            # Q20: remove SUBTOTAL and SUMIF from explanation_3
            20: {
                'e3': "Đúng. Vì `SUM` luôn cộng toàn bộ giá trị trong vùng `F2:F401`, kể cả những dòng đang bị Filter ẩn đi chứ không chỉ cộng riêng 320 dòng đang hiển thị.",
            },
            # Q34: replace COUNTBLANK & COUNTUNIQUE with Kiểm tra trùng lặp & Status Bar
            34: {
                'a2': "Kiểm bảng phẳng -> Soi nhãn/Blanks trong Filter -> Kiểm tra trùng lặp & Status Bar -> Soi Min/Max",
                'e2': "Đúng. Vì 4 bước này quét trọn 4 trụ cột chất lượng dữ liệu: cấu trúc bảng, tính nhất quán danh mục, độ đầy đủ/trùng lặp (kết hợp đối chiếu Status Bar) và tính hợp lệ miền giá trị số.",
            },
            # Q40: replace custom formula =$G2="Đã hủy" with Text is exactly + Filter
            40: {
                'q': "Trong thực hành kiểm tra bảng đơn hàng 2.000 dòng, bạn muốn làm nổi bật tất cả các ô ở cột Trạng thái (cột G) có giá trị `'Đã hủy'` rồi tách riêng danh sách các đơn hủy này để báo cáo. Cách thực hiện chuẩn bằng công cụ có sẵn là gì?",
                'a1': "Đặt Conditional Formatting quy tắc `Text is exactly` là `Đã hủy`, rồi dùng Filter lọc riêng",
                'e1': "Đúng. Vì quy tắc có sẵn `Text is exactly` tô màu chính xác ô `'Đã hủy'` không cần viết công thức, kết hợp Filter giúp tách nhanh danh sách đơn hủy.",
                'a2': "Dùng `Find and Replace` xóa sạch toàn bộ chữ `'Đã hủy'` rồi lọc lấy các ô trống",
                'e2': "Sai. Vì xóa chữ `'Đã hủy'` làm hỏng dữ liệu trạng thái gốc và gây nhầm lẫn với các ô bị thiếu dữ liệu thật sự.",
                'a3': "Dùng `Remove duplicates` trên cột G để giữ lại đúng một dòng có trạng thái `'Đã hủy'`",
                'e3': "Sai. Vì Remove duplicates sẽ xóa mất toàn bộ các đơn hàng bị hủy khác, gây mất dữ liệu báo cáo nghiêm trọng.",
                'a4': "Bôi đen từng dòng đơn hủy bằng mắt thường rồi tô màu nền thủ công từ dòng 2 đến 2000",
                'e4': "Sai. Vì kiểm tra và tô màu thủ công 2.000 dòng cực kỳ tốn thời gian và rất dễ bỏ sót đơn hủy.",
                'isCorrect': 1,
            },
            # Q42: replace custom formula COUNTIF Data Validation with Dropdown (from a range) linked to Danh_Muc_Chuan + Reject the input
            42: {
                'q': "Một cửa hàng muốn kiểm soát cột `Kho_Xuat` (`E2:E1000`) sao cho nhân viên chỉ được chọn đúng các kho hợp lệ trong danh sách chuẩn đặt tại tab `Danh_Muc_Chuan` và bị chặn ngay nếu gõ sai tên kho. Thiết lập Data Validation nào chuẩn nhất?",
                'a1': "Chọn Dropdown (from a range) trỏ tới tab `Danh_Muc_Chuan` và bật `Reject the input`",
                'e1': "Đúng. Vì liên kết Dropdown từ vùng `Danh_Muc_Chuan` giúp đồng bộ danh mục tự động, còn `Reject the input` chặn đứng mọi giá trị gõ sai chuẩn.",
                'a2': "Chọn Dropdown (from a range) trỏ tới tab `Danh_Muc_Chuan` và bật `Show a warning`",
                'e2': "Sai. Vì `Show a warning` chỉ hiện cảnh báo nhỏ nhưng vẫn cho phép nhân viên lưu giá trị sai vào bảng dữ liệu.",
                'a3': "Dùng Conditional Formatting tô màu đỏ ô gõ sai mà không cài đặt Data Validation",
                'e3': "Sai. Vì Conditional Formatting chỉ đổi màu sau khi lỗi đã xảy ra, không ngăn chặn được việc nhập sai ngay từ đầu.",
                'a4': "Gõ tay danh sách kho vào phần ghi chú ô E1 để nhân viên tự đọc và nhập theo",
                'e4': "Sai. Vì ghi chú thủ công không tạo rào chắn kiểm soát, nhân viên vẫn dễ gõ sai chính tả hoặc viết tắt tùy ý.",
                'isCorrect': 1,
            },
        }
    )

    # ==================== S04 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 04 - Làm sạch dữ liệu nâng cao/Quiz/DA101_S04_Exit_Quiz.xlsx",
        {
            # Q14: fix circular dependency B2 -> A2 in stem and all 4 options
            14: {
                'q': "Cột `So_Luong_Tho` tại ô `A2` chứa chuỗi kèm đơn vị như `'12 đôi'`, `'5 đôi'`, `'20 đôi'`. Để lấy đúng con số kiểu Number tại ô `B2` phục vụ tính tổng tồn kho, công thức gọn và chuẩn xác nhất là gì?",
                'a1': "Công thức `=VALUE(TRIM(SUBSTITUTE(A2, \"đôi\", \"\")))` trả về số nguyên chuẩn",
                'e1': "Đúng. Vì `SUBSTITUTE` bỏ chữ `'đôi'` tại ô nguồn `A2`, `TRIM` dọn dấu cách thừa và `VALUE` chuyển chắc chắn chuỗi `'12'` hay `'5'` về số nguyên, không gây lỗi tham chiếu vòng.",
                'a2': "Công thức `=DAY(A2)` để trích xuất phần số đứng trước chữ `'đôi'` trong ô",
                'e2': "Sai. Vì hàm `DAY` chỉ hoạt động với dữ liệu ngày tháng hợp lệ, áp dụng lên `'12 đôi'` sẽ báo lỗi `#VALUE!`.",
                'a3': "Công thức `=UPPER(A2)` để xóa đơn vị chữ thường `'đôi'` khỏi ô số lượng",
                'e3': "Sai. Vì `UPPER` chỉ biến `'đôi'` thành `'ĐÔI'`, không hề xóa chữ hay đổi về kiểu số.",
                'a4': "Công thức `=LEFT(A2, 2)` vì mọi đơn hàng đều có đúng 2 chữ số số lượng",
                'e4': "Sai. Vì với `'5 đôi'`, `LEFT(A2, 2)` trả về `'5 '` (chuỗi có dấu cách), còn với `'120 đôi'` lại cắt mất chữ số `0` thành `'12'`.",
                'isCorrect': 1,
            },
            # Q20: shorten stem, remove SPLIT confusion, remove VLOOKUP in explanation_2
            20: {
                'q': "Khi trích xuất 2 ký tự cuối từ mã giày `'BTH-NAM-42'` ở ô `A2` bằng công thức `=RIGHT(A2, 2)`, kết quả hiển thị căn lề trái là `'42'`. Điều gì xảy ra nếu đem so sánh trực tiếp `=RIGHT(A2, 2)=42`?",
                'e2': "Sai. Vì trong phép so sánh `=`, chuỗi văn bản `\"42\"` khác kiểu hoàn toàn với số nguyên `42` nên công thức luôn trả về `FALSE`.",
            },
            # Q29: replace CHAR(160) with Timestamp -> Date using =INT(A2) + Date format
            29: {
                'q': "Cột `Thoi_Gian_Dat` tại ô `A2` lưu dấu thời gian chuẩn (Timestamp) là `2024-08-25 14:32:10`. Khi muốn tách lấy phần ngày thuần `2024-08-25` (loại bỏ phần giờ phút giây) để nhóm đơn theo ngày, công thức và thao tác chuẩn nhất là gì?",
                'a1': "Chỉ đổi định dạng Format -> Number -> Date trên cột gốc mà không tách phần giờ",
                'e1': "Sai. Vì chỉ đổi hiển thị không xóa phần thập phân giờ–phút–giây bên trong ô, khiến các đơn cùng ngày nhưng khác giờ không gom chung nhóm được.",
                'a2': "Dùng công thức `=TRIM(A2)` để tự động cắt bỏ phần giờ phút giây ở cuối ô",
                'e2': "Sai. Vì `TRIM` chỉ xóa khoảng trắng thừa trong văn bản và sẽ biến giá trị ngày giờ sang kiểu chuỗi, không tách được phần ngày chuẩn.",
                'a3': "Dùng công thức `=INT(A2)` lấy phần nguyên số ngày rồi định dạng lại kiểu Date",
                'e3': "Đúng. Vì Google Sheets lưu ngày là phần nguyên và giờ là phần thập phân; `=INT(A2)` bỏ gọn phần giờ, sau đó áp định dạng Date cho ra ngày thuần chính xác.",
                'a4': "Dùng công thức `=VALUE(A2)` để tự động làm tròn bỏ toàn bộ phần giờ phút giây",
                'e4': "Sai. Vì `VALUE(A2)` vẫn giữ nguyên cả phần nguyên lẫn phần thập phân giờ–phút–giây của dấu thời gian gốc.",
                'isCorrect': 3,
            },
            # Q33: fix explanation_1 '20' -> '/2'
            33: {
                'e1': "Đúng. Vì với `'5/8/2025'`, `LEFT(A2,2)` cắt ra `'5/'` và `MID(A2,4,2)` cắt ra `'/2'`, gây lỗi `#VALUE!` hoặc ngày sai; nên dùng `SPLIT(A2, \"/\")` để lấy động 3 phần bất kể 1 hay 2 chữ số.",
            },
            # Q40: clarify SPLIT creates 3-element array and INDEX(..., 2) picks 2nd element
            40: {
                'e4': "Đúng. Vì `SPLIT(A2, \"-\")` tách chuỗi thành mảng 3 phần tử trong bộ nhớ, sau đó `INDEX(..., 2)` lấy đúng phần tử thứ 2 vào duy nhất 1 ô, tránh tràn mảng gây lỗi `#REF!`.",
            },
        }
    )

if __name__ == '__main__':
    main()
