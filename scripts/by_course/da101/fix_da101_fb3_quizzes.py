from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import glob
import shutil
import openpyxl

ROOT = str(REPO_ROOT)
BAK_ROOT = os.path.join(ROOT, "backups", "output_bak")
DA_DIR = os.path.join(ROOT, "Học liệu đầu ra", "QTKD K26", "DA101 - Data Analyst Foundation")

def backup_file(path):
    rel = os.path.relpath(path, ROOT)
    bak = os.path.join(BAK_ROOT, rel)
    os.makedirs(os.path.dirname(bak), exist_ok=True)
    shutil.copy2(path, bak)

# ==============================================================================
# 1. FIX DA101 S05 EXIT QUIZ (9 questions: Q12, Q20, Q23, Q24, Q26, Q34, Q39, Q44, Q45)
# ==============================================================================
S05_FIXES = {
    12: {
        "q": "Để ngăn nhân viên nhập liệu tiếp tục gõ sai trạng thái đơn hàng Biti's Hunter trong tương lai, bạn nên thiết lập tính năng nào trên cột `Status`?",
        "opts": [
            "Dùng Conditional formatting tô màu đỏ ô gõ sai nhưng vẫn cho phép nhân viên nhập tự do mọi ký tự vào cột Status",
            "Bật chế độ Protect sheet khóa toàn bộ cột Status khiến nhân viên nhập liệu không thể cập nhật trạng thái đơn mới",
            "Áp dụng bộ lọc Filter để ẩn tạm thời các dòng gõ sai chính tả mà không chặn nguồn lỗi ngay tại thời điểm nhập liệu",
            "Thiết lập Data validation với List of items gồm Hoàn thành, Đã hủy, Hoàn trả và bật chế độ từ chối nhập ngoài danh sách",
        ],
        "ans": 4,
        "exps": [
            "Sai. Vì Conditional formatting chỉ cảnh báo bằng màu sắc sau khi lỗi đã xảy ra, không ngăn được người dùng gõ sai ngay từ đầu.",
            "Sai. Vì khóa cứng toàn bộ cột Status bằng Protect sheet sẽ chặn luôn thao tác cập nhật trạng thái đơn hàng hợp lệ hằng ngày.",
            "Sai. Vì bộ lọc Filter chỉ ẩn dòng sai trên giao diện hiển thị, không ngăn nhân viên tiếp tục nhập dữ liệu sai định dạng.",
            "Đúng. Vì Data validation với danh sách chuẩn (List of items) và chế độ Reject input giúp khóa chặt giá trị hợp lệ ngay tại thời điểm nhập liệu.",
        ],
    },
    20: {
        "q": "Vì sao việc trực tiếp dùng lệnh Find & Replace để sửa lỗi trên tab `01_Raw_Data` mà không tạo bản sao lưu hay tab mới bị coi là vi phạm nguyên tắc quản trị dữ liệu?",
        "opts": [
            "Vì lệnh Find & Replace trên Google Sheets chỉ cho phép thay thế tối đa 100 ô đầu tiên nên sẽ bỏ sót các dòng ở cuối bảng",
            "Vì Find & Replace tự động chuyển toàn bộ kiểu dữ liệu số và ngày tháng trong trang tính sang định dạng văn bản thuần túy",
            "Vì thao tác sửa trực tiếp làm hỏng hoàn toàn các hàm Pivot Table đang liên kết ở những tệp Google Sheets hoàn toàn tách biệt",
            "Vì làm mất dữ liệu gốc nguyên bản (Single Source of Truth), khiến doanh nghiệp không thể đối soát hoặc khôi phục khi sai sót",
        ],
        "ans": 4,
        "exps": [
            "Sai. Vì Find & Replace xử lý toàn bộ phạm vi trang tính chứ không bị giới hạn ở 100 ô đầu tiên.",
            "Sai. Vì Find & Replace chỉ thay thế chuỗi ký tự khớp mẫu tìm kiếm, không tự động ép toàn bộ cột số hay ngày tháng thành văn bản.",
            "Sai. Vì các tệp Google Sheets tách biệt không bị hỏng Pivot Table bởi lệnh Find & Replace trên tệp độc lập này.",
            "Đúng. Vì chỉnh sửa trực tiếp trên `01_Raw_Data` phá hủy bản gốc nguyên trạng, làm mất căn cứ đối soát và không thể khôi phục khi thay thế nhầm.",
        ],
    },
    23: {
        "q": "Một chuyên viên tính tổng doanh thu bằng hàm `=SUM(D2:D128)` nhưng kết quả trả về `0`, dù mắt thường vẫn thấy có số tiền. Nguyên nhân gốc rễ là gì?",
        "opts": [
            "Các ô số tiền đang bị lưu ở dạng chuỗi văn bản (Text), nên hàm SUM tự động bỏ qua toàn bộ giá trị không phải kiểu số này",
            "Phạm vi `D2:D128` có chứa một vài ô trống (Blank) xen kẽ khiến hàm SUM dừng cộng dồn và trả về giá trị mặc định bằng 0",
            "Cột doanh thu đang bật bộ lọc Filter ẩn một phần dòng nên hàm SUM mặc định luôn trả về 0 khi phát hiện dữ liệu đang bị lọc",
            "Người dùng chưa định dạng ký hiệu tiền tệ VNĐ trên thanh công cụ nên hàm SUM chưa nhận diện được đây là cột chứa doanh thu",
        ],
        "ans": 1,
        "exps": [
            "Đúng. Vì hàm SUM chỉ cộng các giá trị kiểu Number; nếu số tiền bị lẫn ký tự lạ, khoảng trắng hoặc lưu dạng Text thì SUM bỏ qua và trả về 0.",
            "Sai. Vì hàm SUM tự động bỏ qua ô trống và vẫn cộng bình thường các ô chứa giá trị số hợp lệ còn lại trong vùng.",
            "Sai. Vì hàm SUM vẫn tính tổng cả các dòng đang bị ẩn bởi Filter, không bao giờ tự trả về 0 chỉ vì bảng đang bật lọc.",
            "Sai. Vì định dạng hiển thị tiền tệ không ảnh hưởng đến phép tính cộng miễn là giá trị lõi bên trong ô là kiểu Number.",
        ],
    },
    24: {
        "q": "Khi làm sạch danh sách khách hàng Biti's Hunter, bạn thấy 3 đơn ghi tên `Nguyễn Văn An`, `nguyen van an` và `Nguyễn V. An` cùng chung SĐT `0988123456`. Phân tích nào đúng?",
        "opts": [
            "Số điện thoại là khóa định danh tin cậy hơn họ tên; cần chuẩn hóa họ tên về bản ghi đầy đủ nhất để hợp nhất hồ sơ khách",
            "Nên gộp cả 3 đơn hàng thành một dòng giao dịch duy nhất và cộng dồn giá trị để tránh trùng tên khách hàng trên bảng sạch",
            "Nên xóa bỏ 2 đơn hàng viết không dấu và viết tắt vì dữ liệu không đồng nhất sẽ làm sai lệch báo cáo tổng doanh thu tháng",
            "Cần tách đây là 3 khách hàng độc lập dựa theo chuỗi họ tên khác nhau để phản ánh đúng số lượng người mua mới trong kỳ",
        ],
        "ans": 1,
        "exps": [
            "Đúng. Vì số điện thoại là định danh thực tế (Natural Key) ổn định hơn họ tên dễ biến thể; chuẩn hóa tên giúp đếm đúng khách hàng duy nhất.",
            "Sai. Vì 3 đơn phát sinh ở 3 lần mua khác nhau; gộp thành 1 dòng sẽ làm sai lệch tần suất mua hàng (Frequency) và giá trị đơn trung bình (AOV).",
            "Sai. Vì đây là giao dịch mua hàng thực tế của khách, xóa đơn sẽ gây thất thoát doanh thu và sai lệch số liệu bán hàng.",
            "Sai. Vì tách thành 3 khách khác nhau sẽ thổi phồng giả tạo số lượng khách hàng mới và làm sai tỷ lệ khách quay lại.",
        ],
    },
    26: {
        "q": "Một nhân sự dùng hàm `=SPLIT(A2, \"-\")` để tách cột địa chỉ nhưng một số dòng có 3 dấu gạch ngang, một số dòng lại có 4 dấu. Hiện tượng lỗi cấu trúc nào xảy ra?",
        "opts": [
            "Hàm SPLIT tự động bỏ qua dấu gạch ngang thứ tư và gộp toàn bộ phần chuỗi dư vào cột cuối cùng để giữ đều số cột",
            "Hàm SPLIT báo lỗi `#VALUE!` trên toàn bộ bảng tính và không trả về kết quả ở cả những dòng chỉ có 3 dấu gạch ngang",
            "Hàm SPLIT tự động lọc ẩn các dòng có 4 dấu gạch ngang sang một vùng tạm ở cuối bảng để tránh làm lệch cấu trúc cột",
            "Xảy ra lệch cột (Column Misalignment): các dòng 4 dấu gạch ngang tràn thêm cột khiến thông tin Tỉnh/Thành bị nhảy sai vị trí",
        ],
        "ans": 4,
        "exps": [
            "Sai. Vì hàm SPLIT tách theo mọi dấu phân cách tìm thấy chứ không tự gộp phần dư vào cột cuối.",
            "Sai. Vì các dòng có 3 dấu gạch ngang vẫn tách bình thường; chỉ xuất hiện lỗi `#REF!` nếu ô bên phải bị chiếm chỗ, không phải `#VALUE!` toàn bảng.",
            "Sai. Vì hàm SPLIT không có chức năng lọc hay di chuyển dòng xuống cuối bảng.",
            "Đúng. Vì số dấu phân cách không đồng nhất khiến số cột tràn ra khác nhau giữa các dòng, dẫn tới lệch cột (ví dụ cột Tỉnh nhảy sang cột kế bên).",
        ],
    },
    34: {
        "q": "Bạn thiết kế quy trình làm sạch dữ liệu chuẩn hóa 4 giai đoạn (Standard Data Pipeline) cho chuỗi bán lẻ Biti's Hunter. Thứ tự nào khoa học nhất?",
        "opts": [
            "Giai đoạn 1: Chuẩn hóa kiểu số; Giai đoạn 2: Đối soát tổng; Giai đoạn 3: Xóa trùng lặp; Giai đoạn 4: Sao lưu dữ liệu gốc",
            "Giai đoạn 1: Sao lưu & Khám phá lỗi; Giai đoạn 2: Xử lý trùng lặp & Chuỗi; Giai đoạn 3: Chuẩn hóa kiểu & Tách trường; Giai đoạn 4: Đối soát & Khóa sổ",
            "Giai đoạn 1: Tách cột bằng SPLIT; Giai đoạn 2: Lập Pivot Table; Giai đoạn 3: Xóa dòng trùng lặp; Giai đoạn 4: Kiểm tra khoảng trắng",
            "Giai đoạn 1: Đóng băng cột công thức; Giai đoạn 2: Sao lưu dữ liệu thô; Giai đoạn 3: Tính tổng kiểm soát; Giai đoạn 4: Chuẩn hóa ngày tháng",
        ],
        "ans": 2,
        "exps": [
            "Sai. Vì sao lưu dữ liệu gốc bắt buộc phải thực hiện đầu tiên trước mọi chỉnh sửa, còn đối soát tổng phải nằm ở bước cuối cùng.",
            "Đúng. Vì quy trình chuẩn đi từ bảo toàn bản gốc và chẩn đoán -> làm sạch cấu trúc dòng/chuỗi -> chuẩn hóa kiểu dữ liệu -> đối soát Control Totals và khóa sổ.",
            "Sai. Vì lập Pivot Table trước khi xóa trùng lặp và làm sạch khoảng trắng sẽ tạo ra kết quả tổng hợp sai lệch.",
            "Sai. Vì không thể đóng băng công thức hay tính tổng kiểm soát trước khi chuẩn hóa kiểu ngày tháng và xử lý lỗi dữ liệu.",
        ],
    },
    39: {
        "q": "Bạn cần thiết lập quy tắc cờ cảnh báo sớm giao dịch nghi ngờ gian lận (Fraud Detection Rule) cho Biti's Hunter trên trang tính. Tiêu chí kết hợp logic nào sắc bén nhất?",
        "opts": [
            "Cảnh báo mọi đơn hàng có giá trị cao hơn mức AOV trung bình của cửa hàng bất kể lịch sử mua sắm của khách hàng",
            "Cảnh báo toàn bộ các đơn hàng sử dụng hình thức thanh toán khi nhận hàng (COD) trên tất cả các kênh bán trực tuyến",
            "Cảnh báo mọi đơn hàng phát sinh vào khung giờ tối cuối tuần hoặc có áp dụng mã giảm giá khuyến mãi theo chiến dịch",
            "Gắn cờ khi cùng một số điện thoại hoặc tài khoản đặt trên 5 đơn COD liên tiếp trong vòng 10 phút với địa chỉ giao trùng lặp",
        ],
        "ans": 4,
        "exps": [
            "Sai. Vì khách hàng mua nhiều đôi giày cùng lúc hoặc mua dòng cao cấp là hành vi bình thường, dùng ngưỡng AOV sẽ gây báo động giả hàng loạt.",
            "Sai. Vì thanh toán COD chiếm tỷ trọng rất lớn trong bán lẻ tại Việt Nam, không thể quy kết mọi đơn COD đều là gian lận.",
            "Sai. Vì tối cuối tuần và đợt khuyến mãi là khung giờ mua sắm cao điểm tự nhiên của người tiêu dùng.",
            "Đúng. Vì tiêu chí kết hợp tần suất bất thường theo thời gian ngắn, cùng định danh SĐT/tài khoản và phương thức COD giúp khoanh vùng hành vi đặt ảo chính xác.",
        ],
    },
    44: {
        "q": "Khi tệp dữ liệu Biti's Hunter vượt 50.000 dòng khiến Google Sheets phản hồi chậm, giải pháp kỹ thuật nào nên ưu tiên triển khai?",
        "opts": [
            "Dán giá trị tĩnh (Paste Values) cho các cột đã làm sạch xong, hạn chế hàm dễ biến động và xóa bỏ dòng/cột trống dư thừa",
            "Tăng số lượng hàm `IMPORTRANGE` và `NOW()` trên mọi dòng để bảng tính liên tục làm mới dữ liệu theo thời gian thực",
            "Tách bảng dữ liệu thành hàng trăm tệp nhỏ theo từng ngày rồi liên kết ngược lại bằng hàng chục công thức lồng nhau",
            "Chuyển toàn bộ các cột số lượng và doanh thu sang định dạng văn bản (Plain Text) để trình duyệt bỏ qua bước tính toán",
        ],
        "ans": 1,
        "exps": [
            "Đúng. Vì Paste Values giảm tải việc tính toán lại hàng trăm nghìn công thức mỗi lần sửa ô, còn xóa dòng/cột trống giúp thu gọn bộ nhớ trang tính.",
            "Sai. Vì `IMPORTRANGE` và các hàm volatile như `NOW()` buộc Google Sheets tính toán lại liên tục, làm tệp càng chậm và dễ treo hơn.",
            "Sai. Vì chia nhỏ thành hàng trăm tệp rồi nối bằng công thức liên tệp làm tăng độ trễ đồng bộ và dễ phát sinh lỗi tham chiếu.",
            "Sai. Vì đổi cột số thành văn bản làm hỏng toàn bộ công thức SUM, AVERAGE và Pivot Table phục vụ phân tích sau này.",
        ],
    },
    45: {
        "q": "Bạn xây dựng bản 'Từ điển dữ liệu' (Data Dictionary) chuẩn mực bàn giao cho nhóm phân tích tiếp nhận tệp Biti's Hunter. Tài liệu này bắt buộc gồm những thành phần nào?",
        "opts": [
            "Danh sách chi tiết họ tên, số điện thoại và địa chỉ nhà riêng của toàn bộ khách hàng phát sinh giao dịch trong kỳ báo cáo",
            "Toàn bộ biểu đồ doanh thu theo tháng, bảng phân tích xu hướng bán hàng và kiến nghị ngân sách marketing cho quý tiếp theo",
            "Bản sao nguyên trạng 100% các dòng dữ liệu thô chưa làm sạch kèm danh sách mật khẩu đăng nhập hệ thống POS của cửa hàng",
            "Tên trường (Field Name), Kiểu dữ liệu (Data Type), Ý nghĩa nghiệp vụ, Quy tắc ràng buộc (Validation) và Nguồn dữ liệu",
        ],
        "ans": 4,
        "exps": [
            "Sai. Vì Data Dictionary mô tả cấu trúc siêu dữ liệu (metadata), không chứa dữ liệu cá nhân (PII) của từng khách hàng.",
            "Sai. Vì biểu đồ xu hướng và kiến nghị ngân sách thuộc phạm vi báo cáo phân tích (Dashboard/Report), không phải Từ điển dữ liệu.",
            "Sai. Vì chép toàn bộ dữ liệu thô và mật khẩu hệ thống vừa sai mục đích tài liệu kỹ thuật vừa vi phạm nghiêm trọng bảo mật.",
            "Đúng. Vì Data Dictionary chuẩn cần quy định rõ tên cột, kiểu dữ liệu, ý nghĩa kinh doanh, ràng buộc hợp lệ và nguồn gốc để người dùng hiểu thống nhất.",
        ],
    },
}

# ==============================================================================
# 2. FIX DA101 S06 EXIT QUIZ (5 questions: Q15, Q17, Q21, Q42, Q45)
# ==============================================================================
S06_FIXES = {
    15: {
        "q": "Trong mô hình quản trị giản lược tại một cửa hàng Thế Giới Di Động (giả định chưa tính thuế và chi phí tài chính khác), Lợi nhuận gộp là `1,6 tỷ đồng` và Chi phí vận hành (OPEX) là `1,1 tỷ đồng`. Lợi nhuận thuần ước tính là bao nhiêu?",
        "opts": [
            "Lợi nhuận thuần ước tính đạt 500 triệu đồng (bằng Lợi nhuận gộp trừ Chi phí vận hành trong mô hình giản lược)",
            "Lợi nhuận thuần ước tính đạt 1,1 tỷ đồng vì lợi nhuận thuần được xác định bằng đúng tổng chi phí vận hành",
            "Lợi nhuận thuần ước tính đạt 1,6 tỷ đồng vì chi phí vận hành cửa hàng được hạch toán tách riêng khỏi lợi nhuận",
            "Lợi nhuận thuần ước tính đạt 2,7 tỷ đồng (bằng Lợi nhuận gộp cộng thêm tổng Chi phí vận hành phát sinh trong kỳ)",
        ],
        "ans": 1,
        "exps": [
            "Đúng. Vì trong mô hình giản lược (bỏ qua thuế TNDN và chi phí tài chính khác), Lợi nhuận thuần = Lợi nhuận gộp − OPEX = 1,6 − 1,1 = 0,5 tỷ đồng (500 triệu đồng).",
            "Sai. Vì 1,1 tỷ đồng là tổng chi phí vận hành (OPEX), không phải phần lợi nhuận còn lại của cửa hàng.",
            "Sai. Vì 1,6 tỷ đồng là Lợi nhuận gộp (chưa trừ OPEX); đánh giá hiệu quả cửa hàng bắt buộc phải trừ chi phí vận hành phát sinh.",
            "Sai. Vì chi phí vận hành là khoản chi ra làm giảm lợi nhuận, không thể cộng dồn vào lợi nhuận gộp.",
        ],
    },
    17: {
        "q": "Tại Thế Giới Di Động, sự khác biệt căn bản giữa **Biên lợi nhuận gộp (Gross Margin)** và **Biên lợi nhuận thuần (Net Margin)** được thể hiện ở điểm nào?",
        "opts": [
            "Biên lợi nhuận gộp chỉ trừ giá vốn hàng bán, còn Biên lợi nhuận thuần trừ tiếp chi phí vận hành, quản lý, tài chính và thuế",
            "Biên lợi nhuận gộp được đo bằng đơn vị tiền tệ (VNĐ), còn Biên lợi nhuận thuần được đo bằng tỷ lệ phần trăm trên tổng đơn",
            "Biên lợi nhuận gộp luôn nhỏ hơn Biên lợi nhuận thuần vì giá vốn hàng bán chiếm tỷ trọng nhỏ hơn tổng chi phí vận hành",
            "Hai chỉ số này có cùng công thức tính theo doanh thu và chỉ khác tên gọi khi trình bày ở bộ phận kinh doanh hoặc kế toán",
        ],
        "ans": 1,
        "exps": [
            "Đúng. Vì Gross Margin chỉ trừ COGS khỏi doanh thu thuần, còn Net Margin phản ánh phần lợi nhuận sau cùng khi đã trừ thêm toàn bộ OPEX, chi phí tài chính và thuế.",
            "Sai. Vì cả Gross Margin và Net Margin đều là tỷ lệ phần trăm (%) tính trên Doanh thu thuần.",
            "Sai. Vì lợi nhuận gộp luôn lớn hơn hoặc bằng lợi nhuận thuần (do chưa trừ thêm chi phí vận hành và thuế), nên Gross Margin lớn hơn Net Margin.",
            "Sai. Vì hai chỉ số đo lường hai tầng hiệu quả lợi nhuận khác nhau trên Báo cáo kết quả kinh doanh.",
        ],
    },
    21: {
        "q": "Tại sao đối với đội ngũ vận hành giao nhận của Thế Giới Di Động, `Fulfillment Rate` (Tỷ lệ hoàn tất đơn) được xem là **KPI**, còn `Pageviews` (Lượt xem trang) chỉ là **Metric** theo dõi?",
        "opts": [
            "Vì Pageviews chỉ phản ánh lưu lượng truy cập bề mặt, còn Fulfillment Rate đo trực tiếp năng lực hoàn tất đơn và hạn chế thất thoát doanh thu",
            "Vì Pageviews là chỉ số cũ không còn được hệ thống báo cáo hỗ trợ, còn Fulfillment Rate là chỉ số mới bắt buộc theo quy định",
            "Vì Pageviews chỉ thống kê được theo quý trên báo cáo tài chính, còn Fulfillment Rate luôn tự động cập nhật theo từng giây",
            "Vì Pageviews chỉ áp dụng cho các gian hàng sàn thương mại điện tử, còn Fulfillment Rate chỉ áp dụng cho cửa hàng truyền thống",
        ],
        "ans": 1,
        "exps": [
            "Đúng. Vì KPI phải gắn trực tiếp với mục tiêu trọng yếu của bộ phận: Fulfillment Rate phản ánh năng lực hoàn tất giao hàng thành công, qua đó bảo vệ doanh thu thực nhận, còn Pageviews chỉ là chỉ số hoạt động bề mặt.",
            "Sai. Vì Pageviews vẫn là một Metric phổ biến trong phân tích web, chỉ là không phải chỉ tiêu trọng yếu của đội ngũ giao nhận.",
            "Sai. Vì Pageviews có thể đo theo thời gian thực; sự khác biệt giữa Metric và KPI nằm ở mức độ gắn kết với mục tiêu cốt lõi.",
            "Sai. Vì cả hai chỉ số đều áp dụng rộng rãi cho hoạt động bán hàng đa kênh (omnichannel) và thương mại điện tử.",
        ],
    },
    42: {
        "q": "Khi thiết kế Dashboard điều hành tài chính 1 trang (One-Page Executive Dashboard) cho Ban Giám đốc MWG, cách phân cấp thị giác nào dẫn dắt quyết định hiệu quả nhất?",
        "opts": [
            "Tầng 1: 4 thẻ KPI (Doanh thu, Lãi gộp, Net Margin, Tỷ lệ hoàn tất); Tầng 2: Xu hướng & Cơ cấu; Tầng 3: 5 điểm nóng hành động",
            "Tầng 1: Bảng chi tiết toàn bộ 10.000 dòng đơn hàng phát sinh; Tầng 2: Các thẻ KPI tổng hợp; Tầng 3: Ghi chú giải thích công thức",
            "Tầng 1: Biểu đồ tròn 3D hiển thị 25 ngành hàng cùng lúc; Tầng 2: Danh sách nhân sự bán hàng; Tầng 3: Bảng mã SKU chi tiết",
            "Tầng 1: Chỉ đặt một con số Doanh thu tổng không kèm kỳ so sánh; Tầng 2: Bỏ trống toàn bộ; Tầng 3: Chèn ảnh chụp màn hình bảng tính",
        ],
        "ans": 1,
        "exps": [
            "Đúng. Vì kiến trúc Executive Dashboard chuẩn đi từ trên xuống: 4 thẻ KPI trọng yếu (tổng quan 30 giây) -> xu hướng và cơ cấu (bối cảnh) -> 5 điểm nóng hành động (ra quyết định).",
            "Sai. Vì đưa bảng thô 10.000 dòng lên tầng trên cùng gây quá tải thông tin và làm mất khả năng nắm bắt nhanh của lãnh đạo.",
            "Sai. Vì biểu đồ tròn 3D với 25 lát cắt gây méo tỷ lệ thị giác và không thể hiện được bức tranh tài chính cốt lõi.",
            "Sai. Vì một con số đơn lẻ thiếu kỳ so sánh và thiếu phân rã bối cảnh không đủ cơ sở để Ban Giám đốc ra quyết định.",
        ],
    },
    45: {
        "q": "Khi đánh giá hiệu quả chiến dịch quảng cáo ngành hàng Gia dụng tại Thế Giới Di Động, điều kiện tối thiểu nào giữa `CPA`, `AOV` và `Biên lợi nhuận gộp` giúp đơn hàng bù đắp được chi phí quảng cáo?",
        "opts": [
            "Giá trị đơn hàng trung bình (AOV) lớn hơn Chi phí trên mỗi đơn (CPA) là đã đủ khẳng định chiến dịch có lãi ròng",
            "Tỷ lệ chuyển đổi (CVR) đạt trên 5% là đủ bảo đảm chiến dịch hòa vốn bất kể chi phí quảng cáo và biên lợi nhuận",
            "Tổng doanh thu tăng trưởng dương so với tháng trước (MoM > 0%) là đủ khẳng định mỗi đơn hàng đều đang sinh lời",
            "Lợi nhuận gộp mỗi đơn (`AOV × Biên lợi nhuận gộp`) phải lớn hơn `CPA` (chưa tính OPEX, mới là ngưỡng bù chi phí quảng cáo)",
        ],
        "ans": 4,
        "exps": [
            "Sai. Vì AOV chưa trừ giá vốn hàng bán (COGS); nếu AOV > CPA nhưng lợi nhuận gộp trên mỗi đơn nhỏ hơn CPA thì vẫn lỗ ngay từ khâu quảng cáo.",
            "Sai. Vì CVR cao nhưng CPA quá đắt hoặc biên lãi gộp quá mỏng vẫn khiến chiến dịch lỗ sau chi phí quảng cáo.",
            "Sai. Vì doanh thu tăng trưởng theo tháng có thể đến từ việc đốt ngân sách quảng cáo vượt quá lợi nhuận gộp thu về.",
            "Đúng. Vì `AOV × Biên lợi nhuận gộp > CPA` là điều kiện cần tối thiểu để đơn hàng bù đắp được chi phí quảng cáo; để có lãi ròng thực sự, phần dư này còn phải bù thêm chi phí vận hành (OPEX).",
        ],
    },
}

def apply_quiz_fixes(sess_prefix, fixes):
    path = glob.glob(os.path.join(DA_DIR, f"Session {sess_prefix}*", "Quiz", f"DA101_S{sess_prefix}_Exit_Quiz.xlsx"))[0]
    backup_file(path)
    wb = openpyxl.load_workbook(path)
    ws = wb["Template Import Quiz"]
    for qn, item in fixes.items():
        r = qn + 1
        ws.cell(r, 1).value = item["q"]
        for i in range(4):
            ws.cell(r, 6 + i).value = item["opts"][i]
            ws.cell(r, 11 + i).value = item["exps"][i]
        ws.cell(r, 10).value = int(item["ans"])
    wb.save(path)
    print(f"Updated {os.path.basename(path)}: {len(fixes)} questions fixed.")

apply_quiz_fixes("05", S05_FIXES)
apply_quiz_fixes("06", S06_FIXES)
