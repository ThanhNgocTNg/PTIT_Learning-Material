from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, openpyxl

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def update_exit_quiz(rel_path, updates):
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
    # ==================== S05 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 05 - Thực hành thu thập và làm sạch dữ liệu/Quiz/DA101_S05_Exit_Quiz.xlsx",
        {
            4: {
                'e2': "Đúng. Vì UPPER chuyển toàn bộ ký tự trong chuỗi thành chữ in hoa, kết hợp TRIM giúp mã SKU đồng nhất tuyệt đối khi nhóm dữ liệu và đối chiếu mã.",
            },
            8: {
                'q': "Cột `Customer_Contact` tại ô `E2` chứa chuỗi cố định ngăn cách bằng dấu gạch ngang: `Nguyễn An - 0988123456 - Hà Nội`. Công thức đã học nào tách nhanh chuỗi này thành 3 cột riêng biệt?",
                'a1': "Sử dụng hàm `=SPLIT(E2, \" - \")` để tách tự động họ tên, số điện thoại và địa chỉ sang 3 cột liền kề",
                'e1': "Đúng. Vì hàm `SPLIT` tách chuỗi theo ký tự phân cách `\" - \"` sang 3 cột riêng biệt, sau đó chỉ cần bọc `TRIM` nếu còn khoảng trắng thừa.",
                'a2': "Sử dụng hàm `=RIGHT(E2, 10)` để cắt lấy 10 ký tự cuối cùng nằm ở phía bên phải của chuỗi liên hệ",
                'e2': "Sai. Vì `RIGHT(E2, 10)` sẽ cắt phải phần địa chỉ `' - Hà Nội'` ở cuối chuỗi chứ không phải số điện thoại.",
                'a3': "Sử dụng hàm `=LEFT(E2, 10)` để cắt lấy 10 ký tự đầu tiên nằm ở phía bên trái của chuỗi liên hệ",
                'e3': "Sai. Vì `LEFT(E2, 10)` chỉ cắt phần họ tên khách hàng ở đầu chuỗi chứ không tách được 3 thành phần.",
                'a4': "Sử dụng hàm `=PROPER(E2)` để tự động chia chuỗi văn bản gốc thành 3 cột độc lập trên bảng tính",
                'e4': "Sai. Vì `PROPER` chỉ viết hoa chữ cái đầu mỗi từ trong cùng một ô, không có chức năng tách cột.",
                'isCorrect': 1,
            },
            10: {
                'q': "Để đối soát nhanh xem quá trình làm sạch có làm thất thoát dòng dữ liệu hợp lệ nào ngoài ý muốn hay không giữa tab `01_Raw_Data` và `02_Clean_Data`, thao tác nào chuẩn xác nhất?",
                'a1': "Bôi đen cột `Order_ID` xem Count trên Status Bar ở hai tab và đối chiếu số dòng trùng đã xóa",
                'e1': "Đúng. Vì đối chiếu Count trên Status Bar giữa hai tab với đúng số bản ghi trùng/rác đã ghi trong Data Audit Log giúp phát hiện ngay mọi thất thoát dòng.",
                'a2': "Nhìn lướt 20 dòng đầu tiên ở cả hai tab thấy giống nhau rồi kết luận không mất dòng dữ liệu nào",
                'e2': "Sai. Vì chỉ nhìn 20 dòng đầu hoàn toàn không thể kiểm chứng sự toàn vẹn của hàng nghìn dòng phía dưới.",
                'a3': "Dùng hàm `=SUM(A2:A)` cộng toàn bộ mã đơn hàng ở hai tab rồi so sánh kết quả tổng hai con số",
                'e3': "Sai. Vì mã đơn hàng dạng văn bản không thể cộng bằng `SUM` (kết quả luôn trả về 0 ở cả hai tab).",
                'a4': "Xóa tab `01_Raw_Data` ngay sau khi làm sạch xong để tránh phải mất công đối chiếu chênh lệch dòng",
                'e4': "Sai. Vì xóa tab gốc làm mất hoàn toàn bằng chứng đối soát và vi phạm nguyên tắc bảo toàn dữ liệu nguyên bản.",
                'isCorrect': 1,
            },
            11: {
                'q': "Trên bảng dữ liệu xuất thô của Biti's Hunter, cột `Order_Note` có nhiều ô để trống vì khách không ghi chú gì thêm. Cách xử lý chuẩn mực nhất đối với các ô trống này là gì?",
                'a1': "Điền ngẫu nhiên tên chi nhánh bán hàng vào các ô trống để bảng tính trông đầy đặn, không còn ô rỗng",
                'e1': "Sai. Vì tự ý điền thông tin không đúng bản chất cột vi phạm tính trung thực của dữ liệu phân tích.",
                'a2': "Xóa bỏ toàn bộ các dòng đơn hàng có ô ghi chú bị để trống khỏi bảng dữ liệu kinh doanh của doanh nghiệp",
                'e2': "Sai. Vì khách không để lại ghi chú là ô trống hợp lệ; xóa các dòng này sẽ làm thất thoát doanh thu thực tế.",
                'a3': "Giữ nguyên dòng đơn hàng hợp lệ, có thể lọc `(Blanks)` và điền nhãn `'Không có ghi chú'` nếu cần chuẩn hóa",
                'e3': "Đúng. Vì trống ghi chú là trạng thái hợp lệ (không phải lỗi thiếu dữ liệu bắt buộc); giữ nguyên đơn hàng và gắn nhãn rõ ràng đảm bảo tính toàn vẹn.",
                'a4': "Tô màu đỏ cảnh báo từng ô trống bằng tay để quản lý tự điền nội dung ghi chú giả định vào cuối tuần",
                'e4': "Sai. Vì không được bịa đặt ghi chú khách hàng và việc tô màu thủ công không giải quyết vấn đề chuẩn hóa.",
                'isCorrect': 3,
            },
            14: {
                'a3': "Dùng `TRIM` kết hợp `PROPER`, rồi dùng `Find & Replace` (`Match entire cell contents`) quy về `'Hà Nội'`",
                'e3': "Đúng. Vì chuẩn hóa khoảng trắng bằng `TRIM`, chữ hoa bằng `PROPER`, sau đó thay thế có kiểm soát bằng `Find & Replace` (`Match entire cell contents`) giúp quy đổi triệt để mà không sửa nhầm chuỗi khác.",
            },
            15: {
                'q': "Khi xuất dữ liệu giá bán Biti's Hunter từ phần mềm cũ, ô `D2` chứa chuỗi `'1.250.000 VNĐ '` căn lề trái nên hàm `SUM` bỏ qua. Công thức lồng hàm nào chuyển chuẩn ô `D2` sang kiểu số?",
                'a1': "Dùng công thức `=PROPER(D2)` để xóa chữ `'VNĐ'` và tự động đổi chuỗi giá bán sang định dạng số",
                'e1': "Sai. Vì `PROPER` chỉ viết hoa chữ cái đầu mỗi từ, không xóa được chữ `'VNĐ'` hay chuyển sang kiểu số.",
                'a2': "Dùng công thức `=TRIM(D2)` là đủ để Google Sheets tự động loại bỏ chữ `'VNĐ'` và dấu chấm ngăn cách",
                'e2': "Sai. Vì `TRIM` chỉ xóa khoảng trắng thừa đầu/cuối và giữa các từ, không xóa được chữ `'VNĐ'` hay dấu chấm.",
                'a3': "Dùng công thức `=DATEVALUE(D2)` để ép kiểu chuỗi giá bán sang số thứ tự phục vụ cộng tổng doanh thu",
                'e3': "Sai. Vì `DATEVALUE` chỉ dùng cho chuỗi ngày tháng, áp dụng lên giá tiền sẽ báo lỗi `#VALUE!`.",
                'a4': "Dùng `=VALUE(TRIM(SUBSTITUTE(SUBSTITUTE(D2, \".\", \"\"), \"VNĐ\", \"\")))` để loại ký tự rác và ép số",
                'e4': "Đúng. Vì `SUBSTITUTE` xóa lần lượt dấu chấm và chữ `'VNĐ'`, `TRIM` dọn dấu cách thừa, và `VALUE` ép chuỗi số sạch sang kiểu Number chuẩn.",
                'isCorrect': 4,
            },
            19: {
                'a1': "Quy trình làm sạch đã thất bại vì theo nguyên tắc kế toán, tổng số tiền sau làm sạch luôn phải tăng lên",
            },
            21: {
                'q': "Khi kiểm tra cột `Thanh_Tien` sau khi gộp dữ liệu Biti's Hunter, bạn thấy một số ô căn lề phải (`850000`) còn một số ô căn lề trái (`850000đ`). Tác hại trực tiếp nếu không xử lý sự khác biệt kiểu dữ liệu này là gì?",
                'a1': "Không có tác hại nào vì Google Sheets luôn tự động cộng gộp cả chuỗi văn bản lẫn số trong hàm `SUM`",
                'e1': "Sai. Vì hàm `SUM` bỏ qua hoàn toàn các ô đang lưu dưới dạng văn bản (căn lề trái), dẫn đến thiếu hụt tổng doanh thu.",
                'a2': "Các ô căn lề trái bị hiểu là văn bản nên hàm `SUM` bỏ qua, làm tổng doanh thu tính ra bị thấp hơn thực tế",
                'e2': "Đúng. Vì căn lề trái là dấu hiệu mặc định của kiểu Text; các hàm tính tổng số học sẽ bỏ qua ô Text, gây sai lệch nghiêm trọng báo cáo doanh thu.",
                'a3': "Các ô căn lề phải bị lỗi định dạng nên bảng tính tự động khóa không cho phép chạy công cụ Filter",
                'e3': "Sai. Vì căn lề phải là dấu hiệu chuẩn của kiểu số (Number) hợp lệ và không hề khóa công cụ Filter.",
                'a4': "Google Sheets tự động xóa vĩnh viễn toàn bộ các dòng chứa ô căn lề trái ngay khi lưu trang tính",
                'e4': "Sai. Vì Google Sheets không tự ý xóa dòng dữ liệu; dữ liệu sai kiểu vẫn tồn tại âm thầm và gây sai kết quả tính toán.",
                'isCorrect': 2,
            },
            31: {
                'a1': "Sử dụng biểu thức logic Boolean `=B2*C2<>D2` để trả về `TRUE` ngay tại các dòng có thành tiền bị lệch",
                'e1': "Đúng. Vì nguyên tắc cơ bản là `Đơn giá × Số lượng = Thành tiền`; biểu thức Boolean `=B2*C2<>D2` trả về `TRUE` ngay tại dòng sai lệch, rất dễ dùng Filter lọc ra kiểm tra.",
                'a2': "Sử dụng biểu thức logic Boolean `=B2/C2=D2` để kiểm tra phép chia giữa đơn giá và số lượng mua hàng",
                'e2': "Sai. Vì phép chia không phản ánh quan hệ tính thành tiền của đơn hàng.",
                'a3': "Sử dụng biểu thức logic Boolean `=B2+C2=D2` để kiểm tra phép cộng giữa đơn giá và số lượng mua hàng",
                'e3': "Sai. Vì đơn giá nhân với số lượng mới ra thành tiền, không thể dùng phép cộng.",
                'a4': "Sử dụng biểu thức logic Boolean `=D2>0` để kiểm tra riêng cột thành tiền mà không đối chiếu hai cột kia",
                'e4': "Sai. Vì chỉ kiểm tra `D2>0` sẽ bỏ sót toàn bộ các dòng bị tính sai lệch so với đơn giá và số lượng thực tế.",
                'isCorrect': 1,
            },
            35: {
                'q': "Để thiết lập quy trình kiểm soát chất lượng dữ liệu (Data Quality Audit) trước khi bàn giao tab `02_Clean_Data` của Biti's Hunter, bộ 3 bước đối soát nào đảm bảo độ tin cậy cao nhất?",
                'a1': "Đối chiếu số dòng (Status Bar), đối chiếu tổng doanh thu hợp lệ và dùng Filter rà sạch lỗi `#VALUE!`/`#REF!`",
                'e1': "Đúng. Vì 3 bước này kiểm soát đủ 3 trụ cột: tính toàn vẹn bản ghi, tính toàn vẹn số tiền so với Data Audit Log và không còn lỗi công thức tồn đọng.",
                'a2': "Kiểm tra cỡ chữ tiêu đề, căn giữa toàn bộ bảng tính và đổi màu nền xen kẽ cho tất cả các dòng dữ liệu",
                'e2': "Sai. Vì hình thức trình bày không giúp phát hiện lỗi mất dòng, sai kiểu dữ liệu hay lỗi công thức.",
                'a3': "Xóa bỏ tab `01_Raw_Data`, gộp ô tiêu đề cho gọn mắt và chèn thêm dòng tổng cộng vào giữa bảng dữ liệu",
                'e3': "Sai. Vì cả 3 thao tác này đều phá vỡ cấu trúc bảng phẳng chuẩn và làm mất nguồn dữ liệu gốc để đối chiếu.",
                'a4': "Chuyển toàn bộ các cột ngày tháng và số tiền sang kiểu `Plain text` để bảng không bao giờ hiện lỗi công thức",
                'e4': "Sai. Vì chuyển ngày và tiền sang văn bản sẽ làm tê liệt mọi phép tính tổng và nhóm thời gian về sau.",
                'isCorrect': 1,
            },
            36: {
                'q': "Bạn muốn viết một công thức lồng hàm chuẩn đã học để chuyển đổi ô tiền tệ hỗn hợp `'  1.250.000 đ '` tại ô `D2` thành số nguyên `1250000` phục vụ tính tổng. Công thức nào chính xác nhất?",
                'a1': "Dùng `=TRIM(D2)` rồi bấm căn lề phải trên thanh công cụ để biến chuỗi văn bản thành số nguyên chuẩn",
                'e1': "Sai. Vì căn lề phải thủ công chỉ thay đổi vị trí hiển thị chứ không chuyển đổi kiểu Text sang Number.",
                'a2': "Dùng `=PROPER(SUBSTITUTE(D2, \"đ\", \"\"))` để loại bỏ chữ `'đ'` và đổi chuỗi về định dạng số học",
                'e2': "Sai. Vì `PROPER` trả về chuỗi văn bản và dấu chấm phân cách hàng nghìn vẫn chưa được xử lý để ép kiểu số.",
                'a3': "Dùng `=LEFT(D2, 9)` để cắt lấy phần số ở đầu chuỗi rồi định dạng lại cột sang kiểu tiền tệ Currency",
                'e3': "Sai. Vì độ dài số tiền thay đổi theo từng đơn hàng và hàm `LEFT` vẫn trả về chuỗi văn bản chứ không phải số.",
                'a4': "Dùng `=VALUE(TRIM(SUBSTITUTE(SUBSTITUTE(D2, \".\", \"\"), \"đ\", \"\")))` rồi định dạng lại kiểu số chuẩn",
                'e4': "Đúng. Vì hai hàm `SUBSTITUTE` lồng nhau xóa sạch dấu chấm và chữ `'đ'`, `TRIM` xóa khoảng trắng thừa, và `VALUE` chuyển chắc chắn sang số nguyên `1250000`.",
                'isCorrect': 4,
            },
            37: {
                'q': "Bảng báo cáo doanh số cũ của Biti's Hunter đang ở dạng bảng chéo (Cột dọc là Tên sản phẩm; các cột ngang là Tháng 1, Tháng 2, Tháng 3). Để tổ chức lại theo chuẩn Tidy Data phục vụ phân tích lâu dài, cấu trúc cột nào là đúng?",
                'a1': "Tạo thêm 12 tab riêng lẻ cho 12 tháng rồi giữ nguyên cấu trúc bảng chéo trên từng tab để dễ theo dõi",
                'e1': "Sai. Vì chia nhỏ thành 12 tab bảng chéo gây phân mảnh dữ liệu và không thể tổng hợp xuyên suốt cả năm.",
                'a2': "Gộp ô theo từng quý ở dòng tiêu đề bảng chéo rồi chèn thêm dòng tổng cộng sau mỗi nhóm sản phẩm",
                'e2': "Sai. Vì gộp ô và chèn dòng tổng phá hủy hoàn toàn cấu trúc bảng dữ liệu phẳng, gây lỗi khi lọc và phân tích.",
                'a3': "Giữ nguyên bảng chéo vì đây là cấu trúc bảng duy nhất được dùng để lưu trữ dữ liệu thô chuẩn mực",
                'e3': "Sai. Vì bảng chéo (Wide format) chỉ phù hợp làm báo cáo đọc nhanh, không phải cấu trúc Tidy Data để phân tích.",
                'a4': "Tổ chức lại thành bảng dọc 3 cột: `Ten_San_Pham`, `Thang`, `So_Luong` (mỗi thuộc tính 1 cột, mỗi quan sát 1 dòng)",
                'e4': "Đúng. Vì chuẩn Tidy Data quy định mỗi biến/thuộc tính nằm trên một cột riêng và mỗi bản ghi quan sát nằm trên một dòng, giúp dễ dàng lọc, tính toán và mở rộng theo tháng mới.",
                'isCorrect': 4,
            },
            40: {
                'q': "Khi nhập liệu thủ công tên sản phẩm, nhân viên thường gõ biến thể tùy tiện (`Hunter X`, `H-X`, `hunter x`). Giải pháp kết hợp nào giúp làm sạch dữ liệu cũ và ngăn tái diễn lỗi về sau?",
                'a1': "Chỉ nhắc nhở miệng nhân viên cẩn thận hơn mỗi tuần mà không thay đổi cấu trúc trang tính nhập liệu",
                'e1': "Sai. Vì nhắc nhở cảm tính không tạo rào chắn kỹ thuật nên lỗi viết tắt và gõ sai chính tả vẫn liên tục tái diễn.",
                'a2': "Để nguyên toàn bộ các biến thể viết tắt vì khi tổng hợp báo cáo hệ thống sẽ tự hiểu là cùng một mẫu giày",
                'e2': "Sai. Vì Google Sheets phân biệt từng chuỗi khác nhau, khiến cùng một sản phẩm bị tách thành nhiều dòng rời rạc.",
                'a3': "Làm sạch bằng `TRIM`/`Find & Replace` (`Match entire cell`), rồi khóa cột bằng `Data Validation` Dropdown (`Reject`)",
                'e3': "Đúng. Vì `TRIM` + `Find & Replace` chuẩn hóa triệt để dữ liệu cũ, còn `Data Validation` kết hợp `Reject the input` chặn đứng mọi biến thể nhập sai trong tương lai.",
                'a4': "Dùng công cụ `Remove duplicates` trên cột Tên sản phẩm để giữ lại đúng một dòng cho mỗi cách viết tắt",
                'e4': "Sai. Vì `Remove duplicates` trên cột tên sản phẩm sẽ xóa mất gần hết các đơn hàng hợp lệ khác.",
                'isCorrect': 3,
            },
            41: {
                'q': "Biti's Hunter xuất dữ liệu bán hàng từ 3 sàn (Shopee, Lazada, TikTok Shop) với tên cột và định dạng ngày khác nhau. Cách tổ chức chuẩn hóa nào đảm bảo ghép chung an toàn vào bảng `02_Clean_Data`?",
                'a1': "Dán nối tiếp nguyên trạng cả 3 tệp vào cùng một tab dù thứ tự cột và định dạng ngày đang lệch nhau",
                'e1': "Sai. Vì dán nối tiếp khi lệch thứ tự cột sẽ làm trộn lẫn dữ liệu giữa các trường (ví dụ ngày bị đẩy sang cột giá).",
                'a2': "Chuẩn hóa tên cột, thứ tự cột, định dạng ngày/số riêng từng nguồn, thêm cột `Kenh_Ban` rồi dán giá trị gộp lại",
                'e2': "Đúng. Vì đồng bộ lược đồ cột và kiểu dữ liệu trước khi hợp nhất, đồng thời gắn nhãn `Kenh_Ban` giúp bảng tổng sạch, đầy đủ nguồn gốc và không mất thông tin.",
                'a3': "Chỉ phân tích riêng dữ liệu sàn Shopee và loại bỏ dữ liệu Lazada, TikTok Shop để đỡ phải chuẩn hóa cột",
                'e3': "Sai. Vì bỏ dữ liệu hai sàn lớn làm thiếu hụt phần lớn doanh thu và bóp méo bức tranh bán hàng đa kênh.",
                'a4': "Gộp cả 3 tệp thành một chuỗi văn bản dài trong cùng một cột A rồi dùng Filter tìm kiếm theo từ khóa",
                'e4': "Sai. Vì dồn tất cả vào một cột phá hủy hoàn toàn cấu trúc bảng dữ liệu có cấu trúc dạng hàng–cột.",
                'isCorrect': 2,
            },
        }
    )

    # ==================== S06 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_Exit_Quiz.xlsx",
        {
            16: {
                'q': "Để tính giá trị đơn hàng trung bình (AOV) của riêng các đơn hàng thuộc kênh `Online` (cột C) có trạng thái `Hoàn thành` (cột E) với giá trị tiền ở cột D, công thức hàm nào chính xác nhất?",
                'a1': "Sử dụng hàm `=AVERAGEIFS(C2:C, \"Online\", E2:E, \"Hoàn thành\", D2:D)` đặt cột tính trung bình ở cuối",
                'e1': "Sai. Vì trong `AVERAGEIFS`, vùng tính trung bình (`average_range`) bắt buộc phải đặt ở đối số đầu tiên, không phải cuối cùng.",
                'a2': "Sử dụng hàm `=COUNTIFS(C2:C, \"Online\", E2:E, \"Hoàn thành\")` để tính trực tiếp giá trị đơn trung bình",
                'e2': "Sai. Vì `COUNTIFS` chỉ đếm số lượng đơn hàng thỏa điều kiện, không tính được giá trị tiền trung bình mỗi đơn.",
                'a3': "Sử dụng hàm `=SUMIFS(D2:D, C2:C, \"Online\", E2:E, \"Hoàn thành\")` mà không cần chia cho số lượng đơn",
                'e3': "Sai. Vì `SUMIFS` chỉ tính tổng doanh thu; muốn ra AOV phải dùng `AVERAGEIFS` hoặc lấy `SUMIFS` chia cho `COUNTIFS`.",
                'a4': "Sử dụng hàm `=AVERAGEIFS(D2:D, C2:C, \"Online\", E2:E, \"Hoàn thành\")` với cột tiền đặt ở đối số đầu tiên",
                'e4': "Đúng. Vì `AVERAGEIFS(average_range, criteria_range1, criterion1, ...)` đặt vùng tính trung bình ở đầu và trả về chính xác AOV của nhóm đơn thỏa đồng thời nhiều điều kiện.",
                'isCorrect': 4,
            },
            23: {
                'e1': "Sai. Vì giảm giá bán trực tiếp làm bào mòn biên lợi nhuận trên mỗi sản phẩm, không thể tự tăng lợi nhuận nếu sản lượng không tăng trưởng đủ mạnh.",
            },
            28: {
                'q': "Một quản lý chi nhánh chỉ chạy theo mục tiêu tăng `Tổng doanh thu (Gross Revenue)` bằng cách liên tục giảm giá sâu mà bỏ qua `Biên lợi nhuận ròng (Net Profit Margin)`. Hậu quả quản trị dài hạn là gì?",
                'a1': "Chi nhánh tự động tối ưu hóa được chi phí vận hành vì doanh số càng cao thì biên lợi nhuận ròng càng tăng",
                'e1': "Sai. Vì giảm giá sâu làm co hẹp biên lãi gộp trong khi chi phí vận hành vẫn phát sinh, dễ kéo biên lợi nhuận ròng xuống âm.",
                'a2': "Không có hậu quả nào vì Tổng doanh thu luôn là thước đo duy nhất phản ánh sức khỏe tài chính bền vững",
                'e2': "Sai. Vì doanh thu chỉ phản ánh quy mô bán ra, không thể hiện doanh nghiệp thực sự giữ lại được bao nhiêu lợi nhuận sau chi phí.",
                'a3': "Doanh nghiệp sẽ thu hút được nhóm khách hàng sẵn sàng mua nguyên giá nhiều hơn sau khi chương trình kết thúc",
                'e3': "Sai. Vì giảm giá liên tục tạo thói quen chờ khuyến mãi, làm khách hàng ngần ngại mua khi giá quay về niêm yết.",
                'a4': "Rơi vào tăng trưởng ảo: doanh thu mở rộng nhưng lợi nhuận bị bào mòn, thậm chí bán càng nhiều càng lỗ ròng",
                'e4': "Đúng. Vì nếu biên lợi nhuận gộp sau giảm giá không đủ bù chi phí tiếp thị và vận hành (OPEX), chi nhánh sẽ chịu lỗ ròng dù doanh thu bề mặt tăng mạnh.",
                'isCorrect': 4,
            },
            32: {
                'q': "So sánh hai chiến dịch quảng cáo thu hút khách hàng mới của Thế Giới Di Động: Kênh 1 chi `50 triệu` mang về `100 khách mới` (`ROAS = 3,2x`); Kênh 2 chi `60 triệu` mang về `200 khách mới` (`ROAS = 4,5x`). Nhận định nào chính xác?",
                'a1': "Kênh 1 hiệu quả hơn vì tổng ngân sách chi tiêu 50 triệu thấp hơn mức 60 triệu của Kênh 2",
                'e1': "Sai. Vì chỉ nhìn tổng chi tiêu tuyệt đối mà bỏ qua số khách hàng mới và doanh thu tạo ra sẽ đánh giá sai hiệu suất.",
                'a2': "Kênh 2 hiệu quả hơn: CAC đạt 300.000 đ/khách (rẻ hơn 500.000 đ của Kênh 1) và ROAS 4,5x cũng vượt trội",
                'e2': "Đúng. Vì CAC Kênh 1 = 50 triệu / 100 = 500.000 đ, còn CAC Kênh 2 = 60 triệu / 200 = 300.000 đ; đồng thời ROAS Kênh 2 (4,5x) cao hơn Kênh 1 (3,2x).",
                'a3': "Kênh 1 hiệu quả hơn vì chi phí trên mỗi khách hàng mới cao hơn chứng tỏ chất lượng quảng cáo tốt hơn",
                'e3': "Sai. Vì CAC cao hơn trong khi ROAS lại thấp hơn phản ánh Kênh 1 đang kém hiệu quả hơn trên cả hai tiêu chí.",
                'a4': "Hai kênh có hiệu quả tương đương nhau vì chênh lệch ngân sách quảng cáo chỉ là 10 triệu đồng",
                'e4': "Sai. Vì chênh lệch CAC tới 200.000 đ/khách và ROAS chênh 1,3x cho thấy Kênh 2 tối ưu hơn rõ rệt.",
                'isCorrect': 2,
            },
            35: {
                'a4': "Áp dụng nguyên tắc tinh gọn: giới hạn 3–5 KPI cốt lõi có tính hành động cao và gắn chặt với mục tiêu quý",
                'e4': "Đúng. Vì theo chuẩn thiết kế báo cáo điều hành, mỗi mục tiêu chỉ nên tập trung 3–5 KPI then chốt đạt chuẩn SMART và có tính hành động cao, tránh gây nhiễu loạn thông tin.",
            },
            39: {
                'a3': "Tính cột `% Đạt kế hoạch = Thực tế / Mục tiêu` và cài Conditional Formatting tô màu đỏ cho các ô `< 80%`",
                'e3': "Đúng. Vì tính tỷ lệ hoàn thành kế hoạch kết hợp Conditional Formatting tô đỏ ngưỡng `< 80%` giúp Ban Quản lý vùng nhận diện tức thì chi nhánh cần hỗ trợ ngay trong tuần.",
            },
            43: {
                'q': "Để tăng trưởng doanh thu tại Thế Giới Di Động mà không cần tăng chi phí tiếp thị thu hút khách mới, Trưởng nhóm Phân tích đề xuất đẩy mạnh bán kèm phụ kiện (bao da, sạc dự phòng) trên mỗi hóa đơn điện thoại. Cặp chỉ số nào đo trực tiếp hiệu quả chiến lược này?",
                'a1': "Chỉ số Tỷ lệ hủy đơn hàng (Cancellation Rate) và Tổng chi phí thuê mặt bằng hàng tháng của siêu thị",
                'e1': "Sai. Vì tỷ lệ hủy đơn và chi phí mặt bằng không đo trực tiếp hiệu quả việc khách mua thêm phụ kiện trên mỗi hóa đơn.",
                'a2': "Chỉ số Tổng lượt truy cập website (Traffic) và Tổng số người theo dõi fanpage trên mạng xã hội",
                'e2': "Sai. Vì lượt truy cập và lượt theo dõi là chỉ số bề mặt, không phản ánh giá trị giỏ hàng hay biên lợi nhuận tăng thêm.",
                'a3': "Chỉ số Tổng ngân sách quảng cáo (Ad Spend) và Tỷ lệ nhấp chuột (CTR) của các chiến dịch hiển thị",
                'e3': "Sai. Vì ngân sách quảng cáo và CTR đo hiệu quả thu hút lưu lượng, không đo hiệu quả bán kèm tại điểm bán.",
                'a4': "Chỉ số Giá trị đơn hàng trung bình (AOV) và Biên lợi nhuận gộp (Gross Profit Margin) trên mỗi đơn",
                'e4': "Đúng. Vì bán kèm phụ kiện (biên lãi cao) trên cùng một hóa đơn làm tăng trực tiếp giá trị giỏ hàng (AOV) và kéo Biên lợi nhuận gộp của toàn đơn hàng đi lên.",
                'isCorrect': 4,
            },
            45: {
                'q': "Khi đánh giá một chiến dịch thu hút khách hàng mới cho ngành hàng Gia dụng tại Thế Giới Di Động, điều kiện tối thiểu nào giữa `CAC`, `AOV` và `Biên lợi nhuận gộp` đảm bảo chiến dịch có lãi ngay từ đơn đầu tiên?",
                'a1': "Chỉ cần Giá trị đơn hàng trung bình (AOV) lớn hơn Chi phí thu hút khách hàng (CAC) là chắc chắn có lãi",
                'e1': "Sai. Vì AOV chưa trừ giá vốn hàng bán (COGS); nếu AOV > CAC nhưng lãi gộp trên mỗi đơn vẫn nhỏ hơn CAC thì vẫn lỗ.",
                'a2': "Chỉ cần Tỷ lệ chuyển đổi (CVR) đạt trên 5% thì chiến dịch chắc chắn hòa vốn bất kể chi phí quảng cáo",
                'e2': "Sai. Vì CVR cao nhưng chi phí quảng cáo quá đắt hoặc biên lãi quá mỏng vẫn dẫn tới lỗ ròng.",
                'a3': "Chỉ cần Tổng doanh thu tăng trưởng dương so với tháng trước (MoM > 0%) là chiến dịch đã sinh lời bền vững",
                'e3': "Sai. Vì tăng trưởng doanh thu MoM không phản ánh chi phí bỏ ra để có được doanh thu đó có vượt quá lãi gộp hay không.",
                'a4': "Lợi nhuận gộp trên mỗi đơn hàng (`AOV × Biên lợi nhuận gộp`) phải lớn hơn Chi phí thu hút khách hàng (`CAC`)",
                'e4': "Đúng. Vì lợi nhuận gộp thực thu từ đơn đầu (`AOV × Gross Margin`) phải vượt qua chi phí `CAC` (và hướng tới bù đắp OPEX) mới đảm bảo đơn hàng không bị lỗ ngay từ khâu thu hút.",
                'isCorrect': 4,
            },
        }
    )

    # ==================== S07 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh/Quiz/DA101_S07_Exit_Quiz.xlsx",
        {
            # Q14: remove Data Bars -> Color scale in Conditional Formatting
            14: {
                'q': "Tính năng trực quan hóa có sẵn nào trong Google Sheets giúp tô dải màu đậm–nhạt dần (Color scale) ngay trên cột Biên lợi nhuận gộp để so sánh nhanh hiệu quả giữa các ngành hàng?",
                'a1': "Chọn cột dữ liệu, vào `Format -> Conditional formatting` và chọn thẻ `Color scale` thiết lập thang màu",
                'e1': "Đúng. Vì `Color scale` trong Conditional Formatting của Google Sheets tự động đổ sắc độ màu theo giá trị số, giúp nhận diện nhanh ngành hàng lãi cao hay thấp.",
                'a2': "Chọn cột dữ liệu rồi đổi toàn bộ phông chữ sang in nghiêng đậm và tăng cỡ chữ lên mức tối đa",
                'e2': "Sai. Vì đổi kiểu chữ hay cỡ chữ áp dụng đồng loạt cho mọi ô, không phản ánh sự chênh lệch giá trị giữa các ngành.",
                'a3': "Chuyển cột Biên lợi nhuận gộp sang định dạng `Plain text` để các số lớn tự động đổi sang màu xanh lá",
                'e3': "Sai. Vì `Plain text` làm mất kiểu số và không có cơ chế tự động tô màu theo độ lớn giá trị.",
                'a4': "Dùng công cụ `Sort range` sắp xếp riêng cột Biên lợi nhuận gộp mà không chọn các cột tên ngành hàng",
                'e4': "Sai. Vì sắp xếp riêng một cột sẽ làm lệch hoàn toàn dữ liệu giữa tên ngành hàng và biên lợi nhuận tương ứng.",
                'isCorrect': 1,
            },
            # Q26: replace Pivot Table (S09) with SUMIF vs SUMIFS + IFERROR
            26: {
                'q': "Khi xây dựng Bảng 1 — Hiệu quả Doanh thu theo đồng thời cả Kênh bán (cột C) và Ngành hàng (cột D) trên dữ liệu MWG, vì sao phải dùng `SUMIFS` thay vì `SUMIF` và cần lưu ý gì về thứ tự đối số?",
                'a1': "`SUMIFS` xử lý được nhiều điều kiện đồng thời và bắt buộc đặt vùng tính tổng (`sum_range`) ở đối số đầu tiên",
                'e1': "Đúng. Vì `SUMIF` chỉ lọc được 1 điều kiện; `SUMIFS` hỗ trợ nhiều cặp điều kiện (Kênh + Ngành) và yêu cầu đặt `sum_range` ở vị trí đầu tiên.",
                'a2': "`SUMIFS` chạy nhanh hơn nhưng bắt buộc đặt vùng tính tổng (`sum_range`) ở vị trí đối số cuối cùng giống `SUMIF`",
                'e2': "Sai. Vì đặt `sum_range` ở cuối cùng là cú pháp của `SUMIF`, nếu áp dụng cho `SUMIFS` sẽ gây lỗi tính toán.",
                'a3': "`SUMIF` và `SUMIFS` có thứ tự đối số hoàn toàn giống hệt nhau, chỉ khác ở việc `SUMIFS` tự động bỏ qua lỗi `#DIV/0!`",
                'e3': "Sai. Vì thứ tự đối số của hai hàm khác nhau và `SUMIFS` không có chức năng bẫy lỗi chia cho 0 như `IFERROR`.",
                'a4': "`SUMIFS` chỉ tính được tổng khi tất cả các điều kiện đều là giá trị số nguyên, không nhận điều kiện dạng văn bản",
                'e4': "Sai. Vì `SUMIFS` hỗ trợ hoàn toàn điều kiện văn bản như `\"Online\"`, `\"Điện thoại\"` cũng như điều kiện số học.",
                'isCorrect': 1,
            },
            # Q27: replace Median (out of scope) with separating B2B outlier orders before computing AOV
            27: {
                'q': "Trong bảng tính thực hành MWG, AOV ngành Điện tử bị kéo vọt từ `4,2 triệu` lên `9,8 triệu` do lẫn 2 đơn mua sỉ màn hình hội trường trị giá `300 triệu`. Cách xử lý phân tích nào chuẩn xác nhất?",
                'a1': "Xóa vĩnh viễn 2 đơn hàng 300 triệu khỏi bảng dữ liệu gốc để tổng doanh thu và AOV đều đẹp mắt hơn",
                'e1': "Sai. Vì 2 đơn hàng 300 triệu là doanh thu thật của doanh nghiệp; xóa bỏ sẽ làm thất thoát 600 triệu trong báo cáo tài chính.",
                'a2': "Giữ nguyên gộp chung và báo cáo rằng khách hàng lẻ trung bình đang chi gần 10 triệu mỗi lần mua sắm",
                'e2': "Sai. Vì kết luận như vậy làm lãnh đạo hiểu sai hoàn toàn sức mua thực tế của tệp khách hàng bán lẻ phổ thông.",
                'a3': "Tách riêng phân khúc bán sỉ B2B và bán lẻ B2C khi tính AOV bằng `AVERAGEIFS` (hoặc `SUMIFS/COUNTIFS`)",
                'e3': "Đúng. Vì giữ nguyên toàn bộ doanh thu trong tổng chung nhưng tách riêng phân khúc B2B và B2C khi tính AOV giúp phản ánh trung thực hành vi của từng nhóm khách.",
                'a4': "Chia đôi giá trị của 2 đơn hàng 300 triệu thành 4 đơn nhỏ hơn để hạ thấp chỉ số AOV xuống gần mức cũ",
                'e4': "Sai. Vì tự ý chỉnh sửa số lượng và giá trị đơn hàng thật là hành vi làm sai lệch dữ liệu kế toán.",
                'isCorrect': 3,
            },
            # Q36: replace ARRAYFORMULA with absolute range locking ($) + IFERROR
            36: {
                'q': "Khi viết công thức `=SUMIFS(Data!$G$2:$G$500, Data!$C$2:$C$500, A2)` tại ô `B2` để tính doanh thu theo từng kênh rồi sao chép xuống `B3:B6`, vì sao bắt buộc phải dùng dấu `$` cố định vùng dữ liệu nguồn?",
                'a1': "Dấu `$` giúp chuyển đổi tự động định dạng số tiền sang đơn vị tiền tệ đô la Mỹ trong kết quả trả về",
                'e1': "Sai. Vì dấu `$` trong công thức bảng tính dùng để khóa tham chiếu tuyệt đối hàng/cột, không liên quan đến đơn vị tiền tệ.",
                'a2': "Khóa cố định vùng `Data!$G$2:$G$500` và `Data!$C$2:$C$500` để không bị trượt vùng khi kéo công thức xuống dưới",
                'e2': "Đúng. Vì nếu thiếu dấu `$`, khi kéo xuống `B3`, vùng nguồn bị trượt thành `G3:G501` làm bỏ sót dữ liệu dòng đầu và gây sai lệch kết quả.",
                'a3': "Khóa cố định vùng nguồn để Google Sheets tự động bẫy lỗi `#DIV/0!` mà không cần dùng thêm hàm `IFERROR`",
                'e3': "Sai. Vì khóa tham chiếu tuyệt đối không có tác dụng bẫy lỗi chia cho 0; vẫn cần hàm `IFERROR` cho phép chia.",
                'a4': "Dấu `$` chỉ cần thiết cho hàm `COUNTIFS`, còn hàm `SUMIFS` luôn tự động khóa vùng dữ liệu khi kéo công thức",
                'e4': "Sai. Vì Google Sheets mặc định dùng tham chiếu tương đối cho mọi hàm nếu người dùng không chủ động khóa bằng `$`.",
                'isCorrect': 2,
            },
            # Q37: replace What-If Sensitivity Matrix with Variance Analysis (% Achievement & Absolute Variance)
            37: {
                'q': "Để đánh giá đồng thời hiệu suất thực hiện kế hoạch của 5 chi nhánh MWG có quy mô mục tiêu rất khác nhau (từ 2 tỷ đến 15 tỷ đồng), cách kết hợp chỉ số phương sai nào đầy đủ và công bằng nhất?",
                'a1': "Chỉ so sánh Phương sai tuyệt đối (`Thực tế - Mục tiêu`) vì số tiền chênh lệch lớn luôn đồng nghĩa hiệu suất cao",
                'e1': "Sai. Vì chi nhánh quy mô 15 tỷ chỉ cần vượt 3% đã lệch +450 triệu, trong khi chi nhánh 2 tỷ vượt 20% chỉ lệch +400 triệu.",
                'a2': "Chỉ so sánh Tỷ lệ hoàn thành (`% Achievement`) và bỏ qua quy mô doanh thu thực tế của từng chi nhánh",
                'e2': "Sai. Vì chỉ nhìn phần trăm sẽ không thấy được tác động tuyệt đối bằng tiền lên tổng doanh thu toàn chuỗi.",
                'a3': "Kết hợp cả `% Achievement = Thực tế / Mục tiêu` (đo hiệu suất) và `Variance = Thực tế - Mục tiêu` (đo tác động tiền)",
                'e3': "Đúng. Vì kết hợp chỉ số tỷ lệ (`% Achievement`) với chỉ số tuyệt đối (`Variance`) giúp ban lãnh đạo vừa xếp hạng công bằng hiệu suất, vừa biết rõ tác động tài chính thực tế.",
                'a4': "Lấy tổng doanh thu toàn chuỗi chia đều cho 5 chi nhánh rồi so sánh ngược lại với mục tiêu từng nơi",
                'e4': "Sai. Vì chia đều doanh thu làm xóa nhòa hoàn toàn sự khác biệt hiệu quả thực tế giữa các chi nhánh.",
                'isCorrect': 3,
            },
            # Q39: replace Store Health Composite Score + absurd distractors
            39: {
                'q': "Để đánh giá toàn diện sức khỏe kinh doanh của một chi nhánh Điện máy Xanh dựa trên 3 bảng thực hành đã học, bộ chỉ số cân bằng nào tránh được góc nhìn phiến diện?",
                'a1': "Chỉ theo dõi Tổng lượt truy cập website (Traffic) và Số lượng đơn hàng phát sinh trước khi trừ đơn hủy",
                'e1': "Sai. Vì Traffic và đơn hàng gộp chưa phản ánh doanh thu thực thu, tỷ lệ hủy đơn hay khả năng sinh lời ròng.",
                'a2': "Chỉ theo dõi Doanh thu gộp (Gross Revenue) và Giá trị đơn hàng trung bình (AOV) trong tháng hiện tại",
                'e2': "Sai. Vì chỉ xem doanh thu và AOV sẽ bỏ qua hoàn toàn chi phí giá vốn, chi phí quảng cáo và lợi nhuận thực tế.",
                'a3': "Kết hợp Doanh thu thuần & AOV (Bán hàng), CVR/CAC/ROAS (Marketing) và Biên lợi nhuận gộp/ròng (Tài chính)",
                'e3': "Đúng. Vì kết hợp đủ 3 nhóm chỉ số Bán hàng, Marketing và Tài chính giúp đánh giá cân bằng cả quy mô tăng trưởng, hiệu quả thu hút khách và khả năng sinh lời bền vững.",
                'a4': "Chỉ theo dõi Chi phí vận hành (OPEX) và Chi phí quảng cáo (Ad Spend) để tìm cách cắt giảm xuống mức thấp nhất",
                'e4': "Sai. Vì cắt giảm chi phí cực đoan mà không theo dõi doanh thu và lợi nhuận có thể làm suy giảm sức bán nghiêm trọng.",
                'isCorrect': 3,
            },
            # Q40: replace Pareto 80/20 with Composition Analysis using locked total
            40: {
                'q': "Trong Bảng 1 thực hành MWG, bạn có cột Doanh thu thuần của 6 ngành hàng ở `B2:B7` và ô Tổng cộng ở `B8`. Công thức chuẩn tại ô `C2` để tính tỷ trọng đóng góp (%) của từng ngành hàng khi kéo xuống `C7` là gì?",
                'a1': "Viết `=B2/B8` rồi kéo xuống `C7` để Google Sheets tự động giữ nguyên mẫu số tại ô tổng `B8`",
                'e1': "Sai. Vì thiếu dấu `$` ở mẫu số, khi kéo xuống `C3` công thức trượt thành `=B3/B9` (ô trống) gây ngay lỗi `#DIV/0!`.",
                'a2': "Viết `=IFERROR(B2/$B$8, 0)` rồi định dạng kiểu phần trăm (`%`) và kéo công thức xuống `C7`",
                'e2': "Đúng. Vì khóa tuyệt đối mẫu số `$B$8` đảm bảo mọi ngành đều chia đúng cho Tổng doanh thu, còn bọc `IFERROR(..., 0)` phòng ngừa lỗi nếu tổng bằng 0.",
                'a3': "Viết `=IFERROR($B$2/B8, 0)` rồi định dạng kiểu phần trăm (`%`) và kéo công thức xuống `C7`",
                'e3': "Sai. Vì khóa nhầm tử số `$B$2` và thả lỏng mẫu số `B8` sẽ làm công thức báo lỗi `#DIV/0!` ngay từ dòng `C3`.",
                'a4': "Viết `=SUM(B2:B7)/B8` tại mọi dòng từ `C2` đến `C7` để đảm bảo tổng tỷ trọng luôn bằng `100%`",
                'e4': "Sai. Vì `SUM(B2:B7)/B8` luôn trả về `100%` ở mọi dòng, không tính được tỷ trọng riêng của từng ngành hàng.",
                'isCorrect': 2,
            },
            # Q41: replace =IF(...) with Gross Profit calculation + Conditional Formatting (Less than 0)
            41: {
                'q': "Bạn muốn phát hiện nhanh mọi đơn hàng bị bán lỗ gộp (Doanh thu thuần nhỏ hơn Giá vốn COGS do áp mã giảm giá quá sâu) trên bảng dữ liệu sạch MWG bằng công cụ đã học. Cách thiết lập nào chuẩn xác và trực quan nhất?",
                'a1': "Tăng giá bán niêm yết của toàn bộ sản phẩm trong bảng gốc lên 20% để không còn dòng nào bị âm lãi gộp",
                'e1': "Sai. Vì tự ý sửa giá bán trong dữ liệu lịch sử làm sai lệch sự thật kinh doanh và che giấu lỗ hổng chính sách khuyến mãi.",
                'a2': "Lọc các đơn hàng có cột Giảm giá bằng 0 vì chỉ những đơn không giảm giá mới có nguy cơ phát sinh lỗ gộp",
                'e2': "Sai. Vì đơn hàng bị áp chiết khấu sâu mới là nguyên nhân phổ biến kéo Doanh thu thuần xuống thấp hơn Giá vốn COGS.",
                'a3': "Tính cột `Gross_Profit = Net_Revenue - COGS`, áp dụng Conditional Formatting `Less than 0` tô đỏ và dùng Filter lọc",
                'e3': "Đúng. Vì tính trực tiếp `Gross_Profit` kết hợp quy tắc `Less than 0` tự động đánh dấu mọi đơn bán dưới giá vốn, giúp dễ dàng lọc ra phân tích nguyên nhân.",
                'a4': "Xóa bỏ hoàn toàn các đơn hàng có `Gross_Profit < 0` khỏi bảng dữ liệu để báo cáo biên lợi nhuận tháng đạt chỉ tiêu",
                'e4': "Sai. Vì xóa đơn hàng bị lỗ là hành vi gian lận số liệu, khiến ban lãnh đạo không biết lỗ hổng khuyến mãi để khắc phục.",
                'isCorrect': 3,
            },
            # Q42: replace 4-quadrant matrix with ROAS vs CAC/CPA & Gross Margin evaluation
            42: {
                'q': "Khi đánh giá đồng thời 10 chiến dịch quảng cáo ở Bảng 2 thực hành MWG để quyết định tăng hay cắt ngân sách, vì sao không nên chỉ dựa vào `ROAS` mà cần đối chiếu thêm `CAC` và `Biên lợi nhuận gộp`?",
                'a1': "Vì `ROAS` chỉ tính được cho kênh Facebook Ads, còn Google Ads bắt buộc phải đo bằng `CAC` và `Biên gộp`",
                'e1': "Sai. Vì `ROAS` áp dụng được cho mọi kênh quảng cáo có đo lường chi phí và doanh thu tạo ra.",
                'a2': "Vì cùng một mức `ROAS`, ngành biên lãi mỏng có thể vẫn lỗ ròng, và `CAC` giúp kiểm tra chi phí gom khách mới có hợp lý không",
                'e2': "Đúng. Vì `ROAS` chỉ đo doanh thu trên chi phí quảng cáo; đối chiếu `Biên lợi nhuận gộp` xác định điểm hòa vốn thực sự, còn `CAC` kiểm soát hiệu quả thu hút khách mới.",
                'a3': "Vì `ROAS` và `CAC` luôn biến động ngược chiều nhau theo tỷ lệ cố định nên chỉ cần tính một chỉ số là suy ra chỉ số kia",
                'e3': "Sai. Vì một kênh bán sản phẩm giá cao có thể có đồng thời cả `CAC` cao lẫn `ROAS` cao, không biến động theo tỷ lệ cố định.",
                'a4': "Vì `Biên lợi nhuận gộp` luôn cố định 30% cho mọi ngành hàng nên đối chiếu thêm chỉ nhằm tăng độ dài cho bảng báo cáo",
                'e4': "Sai. Vì biên lợi nhuận gộp chênh lệch rất lớn giữa các ngành hàng (ví dụ Điện thoại biên mỏng hơn nhiều so với Phụ kiện).",
                'isCorrect': 2,
            },
            # Q43: replace absurd distractors (tuổi giám đốc, ngày nghỉ lễ)
            43: {
                'q': "Đến hết ngày thứ 20 của tháng có 30 ngày, bạn muốn tính Doanh thu dự phóng cả tháng (Run-rate) để so sánh với Mục tiêu tháng nhằm biết chi nhánh đang chạy nhanh hay chậm hơn tiến độ. Công thức nào chính xác?",
                'a1': "Lấy Doanh thu lũy kế 20 ngày so sánh trực tiếp với Mục tiêu cả tháng 30 ngày mà không cần quy đổi tiến độ",
                'e1': "Sai. Vì so sánh số liệu 20 ngày với mục tiêu 30 ngày là khập khiễng thời kỳ, luôn làm kết quả bị đánh giá thấp hơn tiến độ thực.",
                'a2': "Lấy Mục tiêu cả tháng chia cho 20 ngày rồi nhân với 30 ngày để xem mức chênh lệch so với doanh thu tháng trước",
                'e2': "Sai. Vì phép tính này chỉ phóng đại con số Mục tiêu lên 1,5 lần, không sử dụng dữ liệu Doanh thu thực tế 20 ngày.",
                'a3': "Lấy Doanh thu lũy kế 20 ngày nhân thêm 20% cố định rồi đối chiếu với tổng doanh thu cùng kỳ năm ngoái",
                'e3': "Sai. Vì còn 10 ngày (tức 50% của 20 ngày đã qua), việc cộng thêm 20% cố định là sai logic tiến độ thời gian.",
                'a4': "Tính `Dự phóng cả tháng = (Doanh thu lũy kế 20 ngày / 20) × 30` rồi đối chiếu trực tiếp với Mục tiêu cả tháng",
                'e4': "Đúng. Vì lấy tốc độ bình quân mỗi ngày (`Lũy kế 20 ngày / 20`) nhân với `30 ngày` cho ra mức dự phóng cả tháng, giúp so sánh công bằng với Mục tiêu tháng.",
                'isCorrect': 4,
            },
            # Q44: replace absurd distractors (máy bay giấy, đổi màu hồng)
            44: {
                'q': "Quy trình kiểm tra chéo 3 lớp (Cross-check Validation) nào bắt buộc phải thực hiện trước khi nộp bản báo cáo thực hành tính toán chỉ số kinh doanh MWG?",
                'a1': "Chỉ kiểm tra nhanh xem bảng tính đã đổi phông chữ đẹp, căn giữa tiêu đề và tô màu viền đầy đủ hay chưa",
                'e1': "Sai. Vì hình thức trình bày không đảm bảo tính đúng đắn của công thức hay sự khớp nối số liệu giữa các bảng.",
                'a2': "Lớp 1: Khớp tổng số liệu giữa các bảng; Lớp 2: Kiểm biên độ logic nghiệp vụ; Lớp 3: Sạch lỗi `#DIV/0!`/`#VALUE!` và chuẩn định dạng",
                'e2': "Đúng. Vì 3 lớp kiểm tra này khóa chặt độ chính xác toán học, tính hợp lý nghiệp vụ (CVR <= 100%, doanh thu không âm vô lý) và chất lượng hiển thị kỹ thuật.",
                'a3': "Chỉ kiểm tra duy nhất công thức ở dòng đầu tiên của mỗi bảng rồi mặc định các dòng kéo công thức bên dưới đều đúng",
                'e3': "Sai. Vì lỗi thiếu dấu `$` khóa tham chiếu chỉ bộc lộ từ dòng thứ 2 trở đi; chỉ kiểm tra dòng đầu sẽ bỏ sót toàn bộ lỗi trượt vùng.",
                'a4': "Xóa bỏ toàn bộ công thức `SUMIFS`/`COUNTIFS` rồi gõ tay lại các con số tĩnh để tệp nhẹ hơn và không bao giờ báo lỗi",
                'e4': "Sai. Vì thay công thức bằng số gõ tay phá hủy tính tự động cập nhật và khả năng kiểm toán lại phép tính.",
                'isCorrect': 2,
            },
            # Q45: replace absurd distractors (đòi tăng lương, chuyện cười)
            45: {
                'q': "Khi viết phần tóm tắt nhận định định lượng ở cuối bài thực hành cho Ban Giám đốc MWG, cấu trúc 3 phần ngắn gọn nào mang lại giá trị hỗ trợ ra quyết định cao nhất?",
                'a1': "Phần 1: Nêu phát hiện có số liệu định lượng cụ thể; Phần 2: Giải thích nguyên nhân chính; Phần 3: Đề xuất hành động khả thi",
                'e1': "Đúng. Vì cấu trúc 3 phần (Phát hiện định lượng -> Nguyên nhân chính -> Đề xuất hành động cụ thể) giúp lãnh đạo nắm ngay vấn đề và quyết định phương án xử lý.",
                'a2': "Phần 1: Chép lại toàn bộ bảng dữ liệu thô 1.000 dòng; Phần 2: Liệt kê mọi công thức đã dùng; Phần 3: Kết luận ngắn gọn",
                'e2': "Sai. Vì đưa bảng thô và danh sách công thức vào phần tóm tắt điều hành gây quá tải thông tin, không trả lời câu hỏi kinh doanh.",
                'a3': "Phần 1: Chỉ nêu nhận xét chung như 'Doanh thu tốt'; Phần 2: Không trích dẫn số liệu; Phần 3: Đề nghị tăng ngân sách toàn bộ",
                'e3': "Sai. Vì nhận xét cảm tính thiếu số liệu minh chứng và đề xuất dàn trải không có cơ sở định lượng để lãnh đạo phê duyệt.",
                'a4': "Phần 1: Mô tả chi tiết các lỗi chính tả lúc làm sạch; Phần 2: Kể lại thứ tự các bước bấm nút; Phần 3: Chưa đưa đề xuất",
                'e4': "Sai. Vì quy trình làm sạch kỹ thuật chỉ nên đặt ở phụ lục; lãnh đạo cần thấy kết quả phân tích chỉ số và khuyến nghị kinh doanh.",
                'isCorrect': 1,
            },
        }
    )

    # ==================== S08 EXIT QUIZ ====================
    update_exit_quiz(
        "Session 08 - Kiểm tra giữa môn/Quiz/DA101_S08_Exit_Quiz.xlsx",
        {
            44: {
                'q': "Để tối ưu quy trình 5 bước phân tích dữ liệu (Xác định vấn đề → Thu thập → Làm sạch → Phân tích & Tính chỉ số → Trình bày & Đề xuất) cho bài kiểm tra giữa kỳ 90 phút, cách phân bổ tư duy nào tránh lãng phí thời gian nhất?",
            },
        }
    )

if __name__ == '__main__':
    main()
