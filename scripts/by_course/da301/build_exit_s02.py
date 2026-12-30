# -*- coding: utf-8 -*-
"""
build_exit_s02.py
Biên soạn Ngân hàng Exit Quiz (45 câu độc lập, 14 cột phẳng) cho Session 02:
Thực hành xây dựng Data Quality & Preparation Agent - Doanh nghiệp: FPT Shop (FPT Retail).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from da301_quiz_helper import save_exit_quiz_14col

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")
OUT_PATH = os.path.join(
    COURSE_DIR,
    "Session 02 - Thực hành xây dựng Data Quality & Preparation Agent",
    "Quiz",
    "DA301_S02_Exit_Quiz.xlsx",
)

QUESTIONS = [
    # =========================================================================
    # CÂU 1 - 18: VẬN DỤNG (difficulty = 10)
    # =========================================================================
    {
        "stem": "Khi chạy kỹ năng hồ sơ hóa dữ liệu (Data Profiling) trên tệp `fpt_shop_raw_sales.csv` gồm 60 bản ghi giao dịch tại FPT Shop, AI Agent đếm được cột `Customer_ID` có 6 ô bị bỏ trống và cột `Payment_Method` có 3 ô bị bỏ trống. Tỷ lệ khuyết thiếu (Missing Rate) và điểm Tính hoàn chỉnh (Completeness) của cột `Customer_ID` lần lượt là bao nhiêu?",
        "correct": "Tỷ lệ khuyết thiếu là 10,0% và điểm tính hoàn chỉnh của cột đạt mức 90,0%",
        "distractors": [
            "Tỷ lệ khuyết thiếu là 15,0% và điểm tính hoàn chỉnh của cột đạt mức 85,0%",
            "Tỷ lệ khuyết thiếu là 5,0% và điểm tính hoàn chỉnh của cột đạt mức 95,0%",
            "Tỷ lệ khuyết thiếu là 6,0% và điểm tính hoàn chỉnh của cột đạt mức 94,0%",
        ],
        "exp_correct": "Đúng. Vì trên tổng 60 dòng, cột `Customer_ID` trống 6 ô nên tỷ lệ khuyết bằng `(6 / 60) * 100% = 10,0%`, suy ra tính hoàn chỉnh đạt `100% - 10,0% = 90,0%`.",
        "exp_distractors": [
            "Sai. Vì con số 15,0% là do cộng gộp nhầm cả 6 ô trống của `Customer_ID` với 3 ô trống của `Payment_Method` thành 9/60.",
            "Sai. Vì 5,0% (3/60) là tỷ lệ khuyết thiếu của cột `Payment_Method` chứ không phải của cột `Customer_ID`.",
            "Sai. Vì lấy trực tiếp số đếm 6 ô gán thành 6,0% (tương ứng mẫu số 100 dòng) mà quên chia cho quy mô thực tế 60 dòng.",
        ],
    },
    {
        "stem": "Sau khi hoàn tất quy trình làm sạch và cách ly dị biệt cho tệp dữ liệu bán hàng thô gồm 60 dòng tại FPT Shop, AI Agent xuất bản tệp `fpt_shop_clean_sales.csv` chứa 48 bản ghi đạt chuẩn 100%. Chỉ số Tỷ lệ thu hồi dữ liệu sạch (Clean Data Yield Rate) của phiên xử lý này đạt bao nhiêu?",
        "correct": "Đạt mức 80,0% dựa trên tỷ số giữa 48 dòng sạch và tổng 60 dòng thô ban đầu",
        "distractors": [
            "Đạt mức 20,0% dựa trên tỷ số giữa 12 dòng bị loại và tổng 60 dòng ban đầu",
            "Đạt mức 75,0% do lấy hiệu số dòng sạch trừ dòng lỗi rồi chia cho tổng dòng",
            "Đạt mức 125,0% do đảo ngược mẫu số lấy tổng số dòng thô chia cho dòng sạch",
        ],
        "exp_correct": "Đúng. Vì tỷ lệ thu hồi dữ liệu sạch (Clean Data Yield Rate) bằng số dòng sạch chia tổng số dòng ban đầu: `(48 / 60) * 100% = 80,0%`.",
        "exp_distractors": [
            "Sai. Vì 20,0% (12/60) là tỷ lệ bản ghi bị đưa vào diện cách ly hoặc khử trùng lặp chứ không phải tỷ lệ thu hồi sạch.",
            "Sai. Vì lấy `(48 - 12) / 60 = 60%` hoặc tính nhầm tỷ lệ chênh lệch không phản ánh đúng công thức thu hồi dữ liệu chuẩn.",
            "Sai. Vì tỷ lệ thu hồi dữ liệu sạch không bao giờ vượt quá 100%; phép chia `60 / 48` bị đảo ngược tử số và mẫu số.",
        ],
    },
    {
        "stem": "Trong tệp `fpt_shop_raw_sales.csv`, dòng đơn hàng `ORD_1012` tại FPT Shop Quận 1 ghi nhận trường `Order_Date` là `'25/11/2026'` theo thói quen nhập ngày Việt Nam. Khi AI Agent thực thi hàm chuẩn hóa thời gian về chuẩn quốc tế ISO 8601, giá trị đầu ra hợp lệ của trường này phải là gì?",
        "correct": "Chuyển đổi chính xác thành chuỗi ngày `'2026-11-25'` theo cấu trúc năm tháng ngày",
        "distractors": [
            "Chuyển đổi thành chuỗi ngày `'2026-25-11'` do giữ nguyên vị trí ngày đứng ở giữa",
            "Chuyển đổi thành chuỗi ngày `'11/25/2026'` theo quy ước tháng trước ngày sau của Mỹ",
            "Giữ nguyên chuỗi `'25/11/2026'` và chỉ xóa bỏ các ký tự gạch chéo thành `'25112026'`",
        ],
        "exp_correct": "Đúng. Vì chuẩn quốc tế ISO 8601 quy định định dạng duy nhất `YYYY-MM-DD`, nên ngày 25 tháng 11 năm 2026 được chuẩn hóa thành `'2026-11-25'`.",
        "exp_distractors": [
            "Sai. Vì `'2026-25-11'` đặt số 25 vào vị trí tháng (vượt quá 12 tháng), gây lỗi kiểu thời gian ngay lập tức.",
            "Sai. Vì `'11/25/2026'` là định dạng địa phương kiểu Mỹ, không phải chuẩn ISO 8601 quy định trong từ điển dữ liệu FPT Shop.",
            "Sai. Vì chuỗi số liền `'25112026'` làm mất dấu phân tách chuẩn và không sắp xếp được theo thứ tự thời gian từ năm đến ngày.",
        ],
    },
    {
        "stem": "Khi quét cột `Product_Category` của FPT Shop, AI Agent phát hiện các giá trị phân mảnh gồm `'DT'`, `'Dien thoai'`, `'SmartPhone'` và `'  dien thoai  '`. Theo bảng ánh xạ chuẩn hóa danh mục trong từ điển dữ liệu, toàn bộ các biến thể này phải được đồng nhất về giá trị chuẩn nào?",
        "correct": "Cắt sạch khoảng trắng thừa hai đầu và ánh xạ đồng nhất về nhãn `'Smartphone'`",
        "distractors": [
            "Giữ nguyên cả bốn biến thể để bảo toàn thói quen gõ tắt của từng thu ngân quầy",
            "Ánh xạ toàn bộ các biến thể điện thoại sang nhóm danh mục chung là `'Phụ kiện'`",
            "Đưa hết các bản ghi viết tắt `'DT'` sang tệp cách ly lỗi vì không thể nhận diện",
        ],
        "exp_correct": "Đúng. Vì quy tắc chuẩn hóa danh mục tại FPT Shop quy định cắt khoảng trắng thừa (Whitespace) và gom mọi biến thể `'DT'`, `'Dien thoai'`, `'SmartPhone'` về nhãn chuẩn `'Smartphone'`.",
        "exp_distractors": [
            "Sai. Vì giữ nguyên 4 biến thể sẽ khiến bước tổng hợp doanh thu theo ngành hàng bị chia nhỏ thành 4 dòng rời rạc.",
            "Sai. Vì gộp điện thoại vào danh mục `'Phụ kiện'` làm sai lệch hoàn toàn cơ cấu doanh thu và biên lợi nhuận ngành hàng.",
            "Sai. Vì `'DT'` là từ viết tắt phổ biến đã có trong từ điển ánh xạ nên hoàn toàn chuẩn hóa được, không cần cách ly.",
        ],
    },
    {
        "stem": "Một loạt giao dịch bán hàng tại FPT Shop Đà Nẵng có cột `Product_Category` ghi nhận lần lượt là `'TB'`, `'May tinh bang'` và `' iPad '`. Để đảm bảo tính nhất quán (Consistency) trước khi ghép nối báo cáo ngành hàng, hàm tiền xử lý của AI Agent cần biến đổi các giá trị này như thế nào?",
        "correct": "Chuẩn hóa toàn bộ ba biến thể trên về đúng một tên danh mục chuẩn là `'Tablet'`",
        "distractors": [
            "Tách riêng `'iPad'` thành một ngành hàng mới và gộp `'TB'` vào ngành `'Laptop'`",
            "Chuyển toàn bộ về chữ viết tắt `'TB'` nhằm tiết kiệm dung lượng lưu trữ tệp CSV",
            "Xóa trắng nội dung ô danh mục của các dòng này để chuyên viên tự điền lại bằng tay",
        ],
        "exp_correct": "Đúng. Vì theo từ điển dữ liệu FPT Shop, miền giá trị hợp lệ của `Product_Category` gồm 4 nhóm chuẩn, trong đó `'TB'`, `'May tinh bang'` và `'iPad'` đều thuộc `'Tablet'`.",
        "exp_distractors": [
            "Sai. Vì `'iPad'` là dòng máy tính bảng chứ không phải ngành hàng độc lập ngoài 4 nhóm chuẩn, và `'TB'` không phải `'Laptop'`.",
            "Sai. Vì `'TB'` là mã gõ tắt không nằm trong tập giá trị chuẩn quy định của bảng danh mục sản phẩm.",
            "Sai. Vì xóa trắng giá trị đang nhận diện rõ nghĩa sẽ tự gây ra lỗi khuyết thiếu dữ liệu không đáng có.",
        ],
    },
    {
        "stem": "Trong tệp thô của FPT Shop, nhiều dòng có trường `Unit_Price` bị lưu dưới dạng chuỗi văn bản như `'22,990,000 VNĐ'` hoặc `' 18,490,000 '`. Để tính thành tiền chính xác trong môi trường cô lập (Sandbox), bước làm sạch kiểu dữ liệu phải thực hiện thao tác nào?",
        "correct": "Loại bỏ ký tự chữ, dấu phẩy phân cách và khoảng trắng rồi ép kiểu về số nguyên dương",
        "distractors": [
            "Nhân trực tiếp chuỗi văn bản `'22,990,000 VNĐ'` với cột số lượng mà không cần ép kiểu",
            "Cắt bỏ sáu chữ số cuối sau dấu phẩy đầu tiên khiến giá trị chỉ còn lại số hai mươi hai",
            "Thay thế mọi chuỗi có chứa chữ `'VNĐ'` bằng giá trị bằng không để tránh lỗi biên dịch",
        ],
        "exp_correct": "Đúng. Vì phải tước bỏ ký hiệu tiền tệ `'VNĐ'`, dấu phẩy ngăn cách hàng nghìn và khoảng trắng thừa trước khi chuyển đổi thành số nguyên `22990000`.",
        "exp_distractors": [
            "Sai. Vì trong ngôn ngữ lập trình, nhân chuỗi ký tự với số nguyên sẽ lặp lại chuỗi văn bản hoặc báo lỗi kiểu dữ liệu chứ không ra tích số học.",
            "Sai. Vì cắt bỏ phần đuôi sau dấu phẩy làm mất đơn vị triệu đồng và sai lệch nghiêm trọng đơn giá niêm yết.",
            "Sai. Vì gán đơn giá hợp lệ về 0 sẽ xóa sổ hoàn toàn doanh thu thực tế của các giao dịch đó.",
        ],
    },
    {
        "stem": "Quét tệp `fpt_shop_raw_sales.csv`, AI Agent phát hiện đơn hàng `ORD_1028` có `Quantity = -3` và `Unit_Price = 15990000`. Theo quy tắc kiểm định và danh mục mã lỗi phân vùng cách ly của FPT Shop, bản ghi này phải được xử lý ra sao?",
        "correct": "Tách sang tệp `fpt_shop_quarantine_records.csv` và gắn mã lỗi `ERR_02_INVALID_NUMERIC`",
        "distractors": [
            "Xóa vĩnh viễn dòng `ORD_1028` khỏi tệp gốc để bảng doanh thu không bị trừ số âm",
            "Tự động đổi `-3` thành `+3` rồi đưa thẳng vào tệp dữ liệu sạch `fpt_shop_clean_sales.csv`",
            "Giữ nguyên số lượng `-3` trong tệp sạch vì coi như khoản chiết khấu trực tiếp tại quầy",
        ],
        "exp_correct": "Đúng. Vì số lượng mua âm (`Quantity <= 0`) vi phạm tính hợp lệ số học; theo chính sách không xóa dữ liệu (Zero-Deletion), phải tách sang tệp cách ly kèm mã `ERR_02_INVALID_NUMERIC`.",
        "exp_distractors": [
            "Sai. Vì xóa vĩnh viễn bản ghi vi phạm nghiêm ngặt chính sách không xóa dữ liệu và làm mất dấu vết đơn hoàn trả nhập sai.",
            "Sai. Vì tự ý đổi dấu âm sang dương có thể biến một phiếu trả hàng thành doanh thu bán mới khống.",
            "Sai. Vì để số lượng âm lọt vào tệp sạch sẽ làm sai lệch tổng sản lượng bán lẻ và giá trị trung bình đơn hàng.",
        ],
    },
    {
        "stem": "Trên kênh bán lẻ cá nhân của FPT Shop, xuất hiện đơn hàng `ORD_1044` đặt mua 120 chiếc máy tính xách tay với tổng giá trị 2,4 tỷ đồng trong một lần quẹt thẻ. Dựa theo quy tắc nghiệp vụ và từ điển mã lỗi, AI Agent cần xử lý dòng giao dịch này theo hướng nào?",
        "correct": "Chuyển sang phân vùng cách ly với mã `ERR_03_EXTREME_OUTLIER` để xác minh đơn B2B hay gõ nhầm",
        "distractors": [
            "Đưa thẳng vào báo cáo bán lẻ cá nhân thông thường mà không cần gắn bất kỳ nhãn cảnh báo nào",
            "Tự động chia số lượng 120 cho 10 thành 12 chiếc vì mặc định thu ngân đã gõ thừa một số không",
            "Hủy ngay giao dịch thanh toán của khách trên cổng ngân hàng vì vượt trần năm mươi sản phẩm",
        ],
        "exp_correct": "Đúng. Vì đơn lẻ vượt 50 sản phẩm và vượt 150 triệu đồng thuộc diện dị biệt cực đoan (`ERR_03_EXTREME_OUTLIER`), cần cách ly để đối soát xem là đơn sỉ B2B thật hay lỗi gõ thừa số 0.",
        "exp_distractors": [
            "Sai. Vì trộn lẫn đơn 2,4 tỷ đồng vào tập bán lẻ cá nhân sẽ kéo lệch nghiêm trọng trung bình doanh thu cửa hàng.",
            "Sai. Vì tự ý sửa giảm số lượng khi chưa đối chiếu hóa đơn thật sẽ làm hụt mất 90% doanh thu nếu đây là hợp đồng B2B hợp lệ.",
            "Sai. Vì AI Agent phân tích dữ liệu chỉ cách ly bản ghi báo cáo để kiểm tra chứ không can thiệp hủy giao dịch ngân hàng.",
        ],
    },
    {
        "stem": "Khi thực hiện đối chiếu khóa ngoại giữa tệp giao dịch `fpt_shop_raw_sales.csv` và bảng danh mục chuẩn `fpt_shop_store_master.csv` (gồm các mã từ `FPT_001` đến `FPT_015`), AI Agent phát hiện hai đơn hàng mang mã cửa hàng `FPT_088`. Cách xử lý chuẩn xác nhất là gì?",
        "correct": "Đưa hai đơn hàng này vào tệp cách ly kèm mã lỗi `ERR_04_ORPHAN_STORE` do sai khóa ngoại",
        "distractors": [
            "Tự động thêm mới dòng cửa hàng `FPT_088` với tên rỗng vào bảng danh mục chuẩn cửa hàng",
            "Cộng dồn doanh thu hai đơn này vào cửa hàng `FPT_008` vì có chữ số tám gần giống nhau",
            "Giữ nguyên mã `FPT_088` trong tệp sạch và bỏ qua bước liên kết vùng miền địa lý báo cáo",
        ],
        "exp_correct": "Đúng. Vì mã `FPT_088` không tồn tại trong `fpt_shop_store_master.csv`, thuộc lỗi bản ghi mồ côi vi phạm toàn vẹn tham chiếu nên phải gắn nhãn `ERR_04_ORPHAN_STORE`.",
        "exp_distractors": [
            "Sai. Vì bảng danh mục chuẩn (Master Data) chỉ do bộ phận quản trị hệ thống cập nhật chính thức, AI không được tự tạo chi nhánh ma.",
            "Sai. Vì đoán mò mã cửa hàng theo ký tự gần giống làm ghi nhận sai doanh thu và thưởng KPI giữa các quản lý chi nhánh.",
            "Sai. Vì giữ khóa ngoại không hợp lệ trong tệp sạch sẽ làm hụt doanh thu khi nhóm báo cáo theo vùng miền (`North`, `Central`, `South`).",
        ],
    },
    {
        "stem": "Trong phần Đối soát toàn vẹn số học (Data Sanity Check) cuối buổi thực hành tại FPT Shop, tệp gốc có 60 dòng, trong đó có 3 dòng bản sao trùng mã đơn bị loại về tệp nhật ký lỗi, 9 dòng vi phạm quy tắc khác nằm ở tệp cách ly. Tệp sạch `fpt_shop_clean_sales.csv` phải có đúng bao nhiêu dòng để phương trình cân bằng dòng khớp 100%?",
        "correct": "Có đúng 48 dòng sạch sao cho tổng dòng sạch cộng tổng dòng cách ly bằng đúng 60 dòng gốc",
        "distractors": [
            "Có đúng 51 dòng sạch vì ba dòng bản sao trùng mã đơn vẫn được giữ lại trong tệp sạch",
            "Có đúng 60 dòng sạch vì mọi tệp đầu ra đều phải giữ nguyên số lượng bản ghi như tệp thô",
            "Có đúng 39 dòng sạch do trừ hai lần nhóm chín dòng vi phạm quy tắc nghiệp vụ bán lẻ",
        ],
        "exp_correct": "Đúng. Vì phương trình bảo toàn dòng yêu cầu giải trình đầy đủ: `60 dòng gốc = 48 dòng sạch + (3 dòng trùng + 9 dòng lỗi cách ly) = 60 dòng`.",
        "exp_distractors": [
            "Sai. Vì giữ lại 3 dòng bản sao trùng mã đơn trong tệp sạch vi phạm trục tính duy nhất (Uniqueness) và làm tính đúp doanh thu.",
            "Sai. Vì nếu tệp sạch vẫn còn nguyên 60 dòng nghĩa là toàn bộ các dòng lỗi âm và trùng lặp chưa hề được tách lọc.",
            "Sai. Vì `60 - 3 - 9 = 48` dòng chứ không phải trừ kép thành 39 dòng làm thất thoát 9 giao dịch hợp lệ.",
        ],
    },
    {
        "stem": "Khi kiểm định 5 trục chất lượng dữ liệu tại FPT Shop, chuyên viên phát hiện dòng `ORD_1033` có cột `Quantity` chứa chuỗi chữ `'ba chiếc'` thay vì số nguyên, khiến phép nhân doanh thu báo lỗi. Dòng dữ liệu này đã vi phạm trực tiếp trục chất lượng nào?",
        "correct": "Vi phạm trục Tính hợp lệ do giá trị nhập vào sai kiểu dữ liệu số nguyên quy định",
        "distractors": [
            "Vi phạm trục Tính duy nhất do khóa chính mã đơn hàng xuất hiện nhiều hơn một lần",
            "Vi phạm trục Tính hoàn chỉnh do ô dữ liệu số lượng bị bỏ trống hoàn toàn không có ký tự",
            "Vi phạm trục Tính kịp thời do giao dịch được đồng bộ về kho dữ liệu trễ hơn lịch trình",
        ],
        "exp_correct": "Đúng. Vì trục Tính hợp lệ (Validity) kiểm tra dữ liệu có tuân thủ đúng kiểu dữ liệu (Integer) và miền giá trị quy định hay không; chữ `'ba chiếc'` sai kiểu số.",
        "exp_distractors": [
            "Sai. Vì Tính duy nhất chỉ xét sự trùng lặp khóa bản ghi, không xét lỗi nhập chữ vào cột kiểu số.",
            "Sai. Vì ô `Quantity` có chứa chuỗi `'ba chiếc'` chứ không phải ô rỗng (Null/Empty) của trục Tính hoàn chỉnh.",
            "Sai. Vì lỗi gõ chữ thay vì gõ số là sai quy cách định dạng tại quầy, không liên quan đến độ trễ thời gian đồng bộ.",
        ],
    },
    {
        "stem": "Do sự cố nghẽn đường truyền đồng bộ từ máy POS chi nhánh FPT Shop Cầu Giấy về máy chủ trung tâm, đơn hàng `ORD_1019` của cùng một khách mua 1 điện thoại bị ghi lặp thành 2 dòng giống hệt nhau cả 8 cột. Sự cố này vi phạm trục chất lượng dữ liệu nào và xử lý ra sao?",
        "correct": "Vi phạm trục Tính duy nhất; giữ lại một bản ghi gốc hợp lệ và tách bản sao sang tệp cách ly",
        "distractors": [
            "Vi phạm trục Tính hoàn chỉnh; xóa bỏ cả hai dòng giao dịch khỏi toàn bộ báo cáo doanh thu",
            "Vi phạm trục Tính nhất quán; cộng gộp số lượng hai dòng thành một đơn mua hai điện thoại",
            "Không vi phạm trục nào; giữ nguyên cả hai dòng để ghi nhận thành tích gấp đôi cho cửa hàng",
        ],
        "exp_correct": "Đúng. Vì khóa `Order_ID` yêu cầu duy nhất (Unique); khi đồng bộ lặp 2 dòng y hệt, cần giữ 1 dòng chuẩn ở tệp sạch và đưa dòng lặp sang tệp cách ly gắn mã `ERR_01_DUPLICATE`.",
        "exp_distractors": [
            "Sai. Vì xóa cả hai dòng sẽ làm mất luôn 1 đơn hàng thật sự đã thu tiền hợp lệ của khách tại chi nhánh Cầu Giấy.",
            "Sai. Vì đây là lỗi gửi lặp gói tin của cùng một hóa đơn chứ khách không mua 2 máy, cộng gộp sẽ làm tăng khống doanh thu.",
            "Sai. Vì giữ nguyên bản ghi trùng lặp sẽ thổi phồng giả tạo sản lượng tiêu thụ và làm lệch tồn kho sổ sách.",
        ],
    },
    {
        "stem": "Tại Nhiệm vụ 2 ở FPT Shop, giảng viên yêu cầu bắt buộc AI Agent phải in ra bảng đối chiếu Trước - Sau (Before - After Transformation) cho 10 dòng dữ liệu mẫu sau khi chạy hàm chuẩn hóa ngày tháng và danh mục. Mục đích cốt lõi của bước kiểm chứng trực quan này là gì?",
        "correct": "Giúp chuyên viên xác nhận hàm biến đổi ánh xạ đúng ngữ nghĩa và không làm hỏng giá trị gốc",
        "distractors": [
            "Thay thế hoàn toàn việc xuất bản tệp dữ liệu sạch 48 dòng ở bước bàn giao cuối cùng",
            "Làm tăng dung lượng văn bản nhật ký để đạt điểm tối đa về độ dài phiếu trình bày bài làm",
            "Cho phép chuyên viên chỉ cần làm sạch đúng 10 dòng mẫu đó rồi bỏ mặc 50 dòng còn lại",
        ],
        "exp_correct": "Đúng. Vì đối chiếu song song cột cũ và cột mới trên 10 dòng mẫu giúp con người phát hiện ngay nếu quy tắc ánh xạ bị đảo tháng-ngày hoặc gán nhầm nhóm sản phẩm.",
        "exp_distractors": [
            "Sai. Vì bảng 10 dòng chỉ phục vụ kiểm tra mẫu (Spot-check), hệ thống vẫn phải áp dụng chuẩn hóa lên toàn bộ tập dữ liệu để xuất tệp sạch.",
            "Sai. Vì mục tiêu của bảng đối chiếu là kiểm soát chất lượng biến đổi dữ liệu chứ không phải kéo dài hình thức báo cáo.",
            "Sai. Vì hàm làm sạch chạy tự động trên toàn bộ 60 dòng trong môi trường cô lập chứ không dừng lại ở 10 dòng hiển thị.",
        ],
    },
    {
        "stem": "Khi quét tệp `fpt_shop_raw_sales.csv`, AI Agent gặp dòng giao dịch `ORD_1051` có đầy đủ tên sản phẩm và số tiền nhưng ô mã cửa hàng `Store_ID` hoàn toàn trống rỗng. Theo quy tắc từ điển dữ liệu của FPT Shop, hướng xử lý đúng chuẩn cho bản ghi này là gì?",
        "correct": "Cách ly sang tệp `fpt_shop_quarantine_records.csv` kèm mã `ERR_05_MISSING_MANDATORY` để tra soát",
        "distractors": [
            "Điền tự động mã cửa hàng có doanh số thấp nhất tháng vào ô trống để hỗ trợ chi nhánh đó",
            "Điền chuỗi `'Khách vãng lai'` vào cột `Store_ID` rồi cho phép đi thẳng vào tệp dữ liệu sạch",
            "Xóa bỏ toàn bộ cột `Store_ID` của cả 60 dòng để tệp dữ liệu không còn bất kỳ ô trống nào",
        ],
        "exp_correct": "Đúng. Vì `Store_ID` là khóa ngoại bắt buộc để hạch toán doanh thu theo chi nhánh và vùng miền; bị khuyết phải cách ly với mã `ERR_05_MISSING_MANDATORY`.",
        "exp_distractors": [
            "Sai. Vì gán tùy tiện giao dịch vào một cửa hàng bất kỳ sẽ làm sai lệch báo cáo đánh giá hiệu quả quản lý chi nhánh.",
            "Sai. Vì `'Khách vãng lai'` chỉ áp dụng cho mã khách hàng không đăng ký thành viên, không thể điền vào cột mã cửa hàng `Store_ID`.",
            "Sai. Vì xóa cả cột `Store_ID` sẽ phá hủy hoàn toàn khả năng phân tích doanh thu theo cửa hàng và khu vực địa lý.",
        ],
    },
    {
        "stem": "Tại FPT Shop, nhiều khách hàng mua cáp sạc thanh toán tiền mặt nhanh tại quầy và từ chối cung cấp số điện thoại thành viên khiến cột `Customer_ID` để trống, trong khi `Order_ID`, `Store_ID`, `Quantity` và `Unit_Price` đều đầy đủ hợp lệ. Cách xử lý nghiệp vụ tinh tế nhất cho trường hợp này là gì?",
        "correct": "Điền mã định danh chuẩn `'GUEST_WALKIN'` cho khách lẻ vãng lai để giữ lại doanh thu hợp lệ",
        "distractors": [
            "Loại bỏ toàn bộ các hóa đơn khách không đọc số điện thoại ra khỏi doanh thu chuỗi cửa hàng",
            "Lấy mã khách hàng của dòng ngay phía trên sao chép xuống cho dòng khách mua lẻ phía dưới",
            "Bắt buộc thu ngân tự bịa ra một mã khách hàng thân thiết giả định để điền lấp vào ô trống",
        ],
        "exp_correct": "Đúng. Vì trong bán lẻ thực tế khách vãng lai không có thẻ thành viên là hoàn toàn hợp lệ; gán nhãn chuẩn `'GUEST_WALKIN'` vừa xử lý sạch ô rỗng vừa bảo toàn 100% doanh thu.",
        "exp_distractors": [
            "Sai. Vì loại bỏ hóa đơn khách vãng lai sẽ làm hụt mất tỷ trọng lớn doanh thu bán phụ kiện thu tiền thật tại quầy.",
            "Sai. Vì sao chép mã khách dòng trên xuống (Forward Fill) làm cộng dồn sai lịch sử mua sắm cho một hội viên không liên quan.",
            "Sai. Vì tạo mã hội viên giả làm ô nhiễm cơ sở dữ liệu chăm sóc khách hàng CRM của FPT Shop.",
        ],
    },
    {
        "stem": "Bảng danh mục `fpt_shop_store_master.csv` ghi nhận chi nhánh `FPT_014` có trạng thái `Status = 'Inactive'` do đã đóng cửa trả mặt bằng từ quý trước, nhưng trong tệp bán hàng tuần này vẫn xuất hiện 2 đơn hàng ghi nhận tại `FPT_014`. AI Agent cần xử lý tình huống này như thế nào?",
        "correct": "Đưa 2 đơn hàng vào diện cảnh báo cách ly để kiểm tra lỗi cấu hình mã quầy thu ngân",
        "distractors": [
            "Tự động đổi trạng thái `FPT_014` trong bảng danh mục gốc từ đóng cửa sang đang hoạt động",
            "Chấp nhận bình thường vào tệp sạch vì mã `FPT_014` vẫn nằm trong cột khóa chính bảng danh mục",
            "Xóa bỏ dòng `FPT_014` khỏi tệp `fpt_shop_store_master.csv` để lần sau không báo cảnh báo nữa",
        ],
        "exp_correct": "Đúng. Vì phát sinh giao dịch mới tại một chi nhánh đã ngừng hoạt động (`Inactive`) là bất thường nghiệp vụ (thường do máy POS chuyển sang quầy mới chưa đổi mã), cần cách ly xác minh.",
        "exp_distractors": [
            "Sai. Vì AI Agent không được tự ý sửa đổi trạng thái hoạt động của cửa hàng trên dữ liệu danh mục chuẩn (Master Data).",
            "Sai. Vì chỉ kiểm tra sự tồn tại của mã mà bỏ qua điều kiện `Status = 'Active'` sẽ ghi nhận doanh thu lên chi nhánh đã đóng cửa.",
            "Sai. Vì xóa chi nhánh cũ khỏi bảng danh mục chuẩn làm hỏng toàn bộ dữ liệu đối chiếu lịch sử các quý trước.",
        ],
    },
    {
        "stem": "Để báo cáo quy mô tài chính cần đối soát gấp cho Giám đốc Vận hành FPT Shop, chuyên viên yêu cầu AI Agent thống kê tệp `fpt_shop_quarantine_records.csv` đối với các dòng dương hợp lệ về số học nhưng bị cách ly do nghi đơn sỉ hoặc sai mã quầy: gồm 1 đơn 180 triệu đồng và 2 đơn sai mã quầy mỗi đơn 25 triệu đồng. Tổng giá trị doanh thu treo chờ xác minh của nhóm này là bao nhiêu?",
        "correct": "Tổng cộng 230 triệu đồng doanh thu tạm treo đang chờ bộ phận cửa hàng xác minh chứng từ",
        "distractors": [
            "Tổng cộng 180 triệu đồng vì các đơn sai mã cửa hàng mặc nhiên bị hủy bỏ giá trị về không",
            "Tổng cộng 205 triệu đồng do chỉ tính một đơn sai mã cửa hàng đại diện duy nhất trong bảng",
            "Tổng cộng 0 đồng vì mọi bản ghi đã đưa vào tệp cách ly đều không còn giá trị đối soát",
        ],
        "exp_correct": "Đúng. Vì tổng giá trị các giao dịch dương đang tạm treo chờ đối soát bằng `180 + (2 * 25) = 230` triệu đồng, giúp lãnh đạo thấy rõ tác động tài chính cần xử lý sớm.",
        "exp_distractors": [
            "Sai. Vì đơn sai mã quầy vẫn là giao dịch thu tiền thật cần điều chỉnh lại đúng mã chi nhánh chứ không phải bằng 0.",
            "Sai. Vì có 2 đơn sai mã quầy độc lập mỗi đơn 25 triệu đồng (tổng 50 triệu đồng), bỏ sót 1 đơn làm sai lệch số đối soát.",
            "Sai. Vì mục đích chính của tệp cách ly là bảo toàn và lượng hóa giá trị chờ xác minh chứ không phải xóa bỏ về 0.",
        ],
    },
    {
        "stem": "Trước khi viết hàm chuẩn hóa cột hình thức thanh toán `Payment_Method` tại FPT Shop, chuyên viên yêu cầu AI Agent chạy lệnh liệt kê tập giá trị duy nhất kèm tần suất xuất hiện (Value Counts) trong môi trường cô lập. Bước thao tác này mang lại tác dụng trực tiếp gì?",
        "correct": "Phát hiện đầy đủ mọi cách gõ biến thể, lỗi chính tả và số ô rỗng để lập từ điển ánh xạ trọn vẹn",
        "distractors": [
            "Tự động sửa xong toàn bộ lỗi chính tả trong cột thanh toán mà không cần viết thêm quy tắc",
            "Sắp xếp lại thứ tự các đơn hàng theo giá tiền giảm dần để lọc ra nhóm khách hàng cao cấp",
            "Thay thế hoàn toàn bước kiểm tra trùng lặp mã đơn hàng `Order_ID` ở trục tính duy nhất",
        ],
        "exp_correct": "Đúng. Vì liệt kê toàn bộ giá trị duy nhất và tần suất giúp chuyên viên nhìn thấy hết các biến thể thực tế (như `'QR'`, `'Chuyen khoan'`, `'COD'`) mà không bỏ sót trường hợp ngoại lệ khi viết bảng ánh xạ.",
        "exp_distractors": [
            "Sai. Vì lệnh đếm tần suất giá trị duy nhất chỉ là bước đọc khảo sát (Profiling), chưa thực hiện thao tác biến đổi dữ liệu.",
            "Sai. Vì đếm tần suất trên cột phân loại `Payment_Method` không sắp xếp giá trị tiền tệ của đơn hàng.",
            "Sai. Vì cột `Payment_Method` chỉ có vài phương thức lặp lại tự nhiên, không liên quan đến kiểm tra khóa chính `Order_ID`.",
        ],
    },
    # =========================================================================
    # CÂU 19 - 33: PHÂN TÍCH & CHẨN ĐOÁN (difficulty = 11)
    # =========================================================================
    {
        "stem": "Trong tệp thô của FPT Shop, ngày giao dịch `'05/10/2026'` (ngày 5 tháng 10) bị hàm chuyển đổi mặc định hiểu nhầm theo chuẩn Mỹ thành `'2026-05-10'` (ngày 10 tháng 5), trong khi ngày `'25/10/2026'` lại báo lỗi `ParserError`. Nguyên nhân gốc rễ của hiện tượng bất nhất nguy hiểm này là gì?",
        "correct": "Hàm đọc ngày tự suy đoán tháng đứng trước ngày khi số đầu nhỏ hơn hoặc bằng mười hai",
        "distractors": [
            "Tệp CSV không cho phép lưu trữ các ngày giao dịch rơi vào nửa đầu của tháng mười hàng năm",
            "Chuẩn quốc tế ISO 8601 quy định bắt buộc đổi chỗ tháng mười thành tháng năm khi lưu trữ",
            "Môi trường tính toán cô lập bị lỗi phần cứng bộ nhớ khi gặp các con số chia hết cho năm",
        ],
        "exp_correct": "Đúng. Vì khi không chỉ định rõ tham số định dạng nguồn (`dayfirst` hoặc tách chuỗi tường minh), trình phân tích mặc định `MM/DD/YYYY` cho các số `<= 12` làm nhảy sai tháng âm thầm.",
        "exp_distractors": [
            "Sai. Vì định dạng CSV lưu văn bản thuần túy, hoàn toàn không có bất kỳ giới hạn nào về ngày trong tháng.",
            "Sai. Vì chuẩn ISO 8601 chỉ quy định thứ tự hiển thị `YYYY-MM-DD`, tuyệt đối không làm biến đổi tháng 10 thành tháng 5.",
            "Sai. Vì đây là lỗi logic phân tích cú pháp ngày tháng kinh điển trong xử lý dữ liệu đa định dạng, không phải lỗi phần cứng.",
        ],
    },
    {
        "stem": "Sau khi chạy báo cáo tổng hợp doanh thu theo `Product_Category` tại FPT Shop, sinh viên ngạc nhiên thấy trên bảng kết quả xuất hiện hai dòng cùng tên hiển thị là `'Laptop'` với hai mức doanh thu tách rời nhau. Chẩn đoán kỹ thuật nào giải thích chính xác nhất hiện tượng này?",
        "correct": "Một nhóm bản ghi còn dính khoảng trắng thừa hoặc ký tự ẩn ở cuối chuỗi chưa được cắt sạch",
        "distractors": [
            "Hàm tính tổng nhóm trong môi trường cô lập tự động chia đôi mọi ngành hàng có doanh thu lớn",
            "Tệp danh mục cửa hàng `fpt_shop_store_master.csv` bị thiếu cột tên người quản lý chi nhánh",
            "Các đơn hàng thanh toán bằng thẻ tín dụng luôn bị tách thành một dòng ngành hàng trùng tên",
        ],
        "exp_correct": "Đúng. Vì chuỗi `'Laptop'` và `'Laptop '` (có khoảng trắng cuối) nhìn bằng mắt thường giống nhau nhưng máy tính coi là 2 khóa phân nhóm khác biệt nếu quên gọi hàm cắt khoảng trắng (`strip`).",
        "exp_distractors": [
            "Sai. Vì phép gom nhóm (`groupby`) tất định luôn gộp chung 100% các chuỗi giống hệt nhau từng ký tự, không bao giờ tự tách đôi.",
            "Sai. Vì cột quản lý chi nhánh không tham gia vào khóa gom nhóm theo `Product_Category`.",
            "Sai. Vì nếu chỉ nhóm theo duy nhất cột `Product_Category` thì phương thức thanh toán không thể làm tách dòng ngành hàng.",
        ],
    },
    {
        "stem": "Thấy 4 đơn hàng trong `fpt_shop_raw_sales.csv` có số lượng mua từ 60 đến 100 chiếc máy tính bảng vượt ngưỡng bán lẻ thông thường, một sinh viên viết lệnh xóa vĩnh viễn cả 4 dòng này để biểu đồ đẹp hơn. Hệ lụy kinh doanh nghiêm trọng nhất đối với FPT Shop là gì?",
        "correct": "Đánh mất dấu vết các hợp đồng bán sỉ doanh nghiệp B2B và làm hụt lớn doanh thu thực tế",
        "distractors": [
            "Làm tăng giả tạo tỷ lệ khuyết thiếu của cột phương thức thanh toán trong tệp dữ liệu sạch",
            "Khiến toàn bộ 15 cửa hàng trong bảng danh mục chuẩn bị chuyển sang trạng thái đóng cửa",
            "Giúp báo cáo doanh thu toàn công ty khớp chính xác hơn với sổ phụ ngân hàng cuối tháng",
        ],
        "exp_correct": "Đúng. Vì tại FPT Shop thường phát sinh các đơn trường học hoặc doanh nghiệp mua lô lớn (B2B); xóa bỏ thay vì tách sang tệp cách ly kiểm tra sẽ làm mất hàng tỷ đồng doanh thu thật.",
        "exp_distractors": [
            "Sai. Vì xóa nguyên cả dòng bản ghi không tạo thêm ô trống trên cột `Payment_Method` của các dòng còn lại.",
            "Sai. Vì thao tác lọc xóa trên bảng giao dịch không làm thay đổi cột `Status` trong tệp `fpt_shop_store_master.csv`.",
            "Sai. Vì tiền khách B2B đã chuyển vào ngân hàng mà xóa đơn trên báo cáo sẽ gây lệch nghiêm trọng với sổ phụ kế toán.",
        ],
    },
    {
        "stem": "Để xử lý nhanh 3 dòng bị khuyết giá bán `Unit_Price` tại FPT Shop, một chuyên viên dùng giá trị trung bình cộng `Unit_Price` của toàn bộ tệp (khoảng 14,5 triệu đồng) điền lấp vào cả 3 ô trống, bất kể trong đó có 2 đơn thuộc ngành `'Phụ kiện'` (cáp sạc, ốp lưng). Sai lầm nghiêm trọng của cách làm này là gì?",
        "correct": "Gán đơn giá hàng chục triệu đồng cho phụ kiện giá rẻ làm bóp méo nghiêm trọng doanh thu ngành",
        "distractors": [
            "Làm giảm tổng doanh thu của ngành hàng Phụ kiện xuống thấp hơn mức thực tế tại cửa hàng",
            "Vi phạm định dạng chuẩn ngày tháng ISO 8601 của các dòng giao dịch khác trong cùng tệp",
            "Là phương pháp điền khuyết chuẩn mực nhất vì trung bình cộng luôn đại diện tốt cho mọi nhóm",
        ],
        "exp_correct": "Đúng. Vì phụ kiện cáp sạc chỉ vài trăm nghìn đồng trong khi trung bình toàn tệp bị kéo cao bởi điện thoại và máy tính xách tay; điền trung bình chung làm phồng ảo doanh thu phụ kiện gấp hàng chục lần.",
        "exp_distractors": [
            "Sai. Vì gán mức 14,5 triệu đồng cho cáp sạc làm thổi phồng cực mạnh chứ không phải làm giảm doanh thu phụ kiện.",
            "Sai. Vì điền giá trị vào cột `Unit_Price` không tác động sang định dạng chuỗi của cột `Order_Date`.",
            "Sai. Vì dữ liệu đa danh mục có biên độ giá chênh lệch lớn nghiêm cấm nội suy bằng trung bình cộng gộp toàn cục.",
        ],
    },
    {
        "stem": "Khi khử trùng lặp dữ liệu cho FPT Shop, thay vì kiểm tra trùng trên khóa đơn hàng `Order_ID`, một sinh viên lại cấu hình lệnh loại bỏ trùng lặp theo cột mã khách hàng `Customer_ID` và chỉ giữ lại dòng đầu tiên. Sai sót logic này gây hậu quả gì?",
        "correct": "Loại bỏ nhầm toàn bộ các đơn mua hàng lặp lại hợp lệ trong tháng của nhóm khách hàng thân thiết",
        "distractors": [
            "Giữ lại nguyên vẹn mọi dòng bản sao lỗi đồng bộ có cùng mã đơn hàng `Order_ID` trong tệp",
            "Chỉ xóa các dòng có mã khách hàng bị trống mà không ảnh hưởng tới khách hàng thành viên",
            "Giúp tính toán chính xác hơn tần suất quay lại mua sắm nhiều lần của từng khách hàng VIP",
        ],
        "exp_correct": "Đúng. Vì một khách hàng thân thiết (`Customer_ID`) hoàn toàn có thể mua nhiều đơn hàng khác nhau (`Order_ID` khác nhau) trong tháng; khử trùng theo `Customer_ID` sẽ xóa sạch lịch sử mua lần 2, lần 3 của họ.",
        "exp_distractors": [
            "Sai. Vì các dòng lặp mã đơn cũng có chung `Customer_ID` nên bị xóa theo, nhưng cái giá phải trả là xóa nhầm luôn các đơn mua mới hợp lệ.",
            "Sai. Vì ngay cả các mã `Customer_ID` hợp lệ xuất hiện từ lần thứ hai trở đi đều bị cắt bỏ không thương tiếc.",
            "Sai. Vì sau khi khử trùng theo `Customer_ID`, mỗi khách chỉ còn tối đa 1 dòng duy nhất nên tần suất mua đều bị ép sai về 1.",
        ],
    },
    {
        "stem": "Giả sử trong tệp `fpt_shop_raw_sales.csv` có 5 dòng ghi nhận `Quantity` mang số âm (từ `-1` đến `-4`) do thu ngân nhập chung phiếu trả hàng vào bảng bán hàng, và AI Agent không tách lọc mà cộng thẳng vào tổng sản lượng tiêu thụ. Chỉ số nào sẽ bị sai lệch và dẫn tới rủi ro gì?",
        "correct": "Sản lượng bán gộp và tồn kho bị lệch chuẩn, đồng thời không đo lường riêng được tỷ lệ hoàn trả",
        "distractors": [
            "Các số âm khi nhân với đơn giá dương sẽ tự động chuyển thành số dương nên tổng tiền vẫn đúng",
            "Chỉ làm thay đổi tên danh mục sản phẩm sang chữ in hoa mà không ảnh hưởng tới tổng doanh số",
            "Làm cho tỷ lệ thu hồi dữ liệu sạch giảm xuống bằng không phần trăm ngay lập tức khi chạy",
        ],
        "exp_correct": "Đúng. Vì trong chuẩn dữ liệu FPT Shop, cột `Quantity` bán lẻ yêu cầu `> 0`; trộn lẫn dòng âm chưa xác minh làm che khuất tỷ lệ hàng trả lại và gây nhiễu thống kê quy mô đơn hàng.",
        "exp_distractors": [
            "Sai. Vì số âm nhân với đơn giá dương chắc chắn ra thành tiền âm chứ không thể tự biến thành số dương.",
            "Sai. Vì phép cộng số lượng âm tác động trực tiếp vào sản lượng và doanh thu chứ không liên quan tới chữ hoa danh mục.",
            "Sai. Vì không tách lọc khiến các dòng lỗi lọt hết vào tệp đích (tỷ lệ thu hồi ảo 100%) chứ không giảm về 0%.",
        ],
    },
    {
        "stem": "Để ghép thêm thông tin miền địa lý `Region` từ `fpt_shop_store_master.csv` vào bảng giao dịch của FPT Shop, chuyên viên dùng phép kết nối trong (Inner Join) ngay từ đầu mà không kiểm tra khóa ngoại trước. Rủi ro kiểm toán nguy hiểm nhất của thao tác này là gì?",
        "correct": "Các giao dịch mang mã cửa hàng lạ hoặc trống bị biến mất âm thầm mà không để lại dấu vết cách ly",
        "distractors": [
            "Toàn bộ 15 cửa hàng trong bảng danh mục chuẩn bị nhân bản thành sáu mươi cửa hàng trùng lặp",
            "Phép kết nối trong luôn giữ lại đầy đủ các dòng khuyết mã cửa hàng và điền tự động miền Bắc",
            "Làm đảo lộn định dạng ngày tháng đã chuẩn hóa về ngược lại định dạng ngày tháng năm ban đầu",
        ],
        "exp_correct": "Đúng. Vì phép kết nối trong (Inner Join) chỉ giữ các dòng khớp khóa ở cả hai bảng; mọi đơn hàng mồ côi (`ERR_04_ORPHAN_STORE`) hoặc trống `Store_ID` sẽ bị rơi mất ngầm, vi phạm phương trình bảo toàn dòng.",
        "exp_distractors": [
            "Sai. Vì nối bảng giao dịch với bảng danh mục chuẩn chỉ gắn thêm cột `Region` vào dòng giao dịch chứ không sửa bảng gốc (Master Data).",
            "Sai. Vì giữ lại dòng bên trái không khớp khóa là tính chất của phép nối trái (Left Join), không phải phép nối trong (Inner Join).",
            "Sai. Vì phép nối theo khóa `Store_ID` hoàn toàn không biến đổi giá trị của cột ngày tháng `Order_Date`.",
        ],
    },
    {
        "stem": "Một dòng dữ liệu tại FPT Shop có cột `Unit_Price` lưu chuỗi `'19.990.000'` (dùng dấu chấm ngăn cách hàng nghìn theo thói quen Việt Nam). Nếu kịch bản xử lý chỉ xóa dấu chấm thứ hai hoặc ép kiểu số thực không đúng cách khiến giá trị biến thành `19.99` đồng, chốt kiểm tra nào sẽ bắt giữ được lỗi này?",
        "correct": "Chốt kiểm tra miền giá trị hợp lý phát hiện đơn giá điện thoại thấp phi thực tế dưới ngưỡng sàn",
        "distractors": [
            "Chốt kiểm tra tính duy nhất khóa chính phát hiện hai mã đơn hàng bị trùng nhau trên hệ thống",
            "Chốt kiểm tra định dạng thời gian phát hiện năm giao dịch nằm ngoài phạm vi năm tài chính",
            "Chốt kiểm tra tính hoàn chỉnh phát hiện ô đơn giá bị rỗng hoàn toàn không chứa chữ số nào",
        ],
        "exp_correct": "Đúng. Vì con số `19.99` vẫn là kiểu số dương và không rỗng, chỉ có chốt kiểm tra tính hợp lý theo ngưỡng miền giá trị nghiệp vụ (Sanity / Range Validity Check, ví dụ đơn giá bán lẻ >= 50.000 VNĐ) mới bắt được.",
        "exp_distractors": [
            "Sai. Vì lỗi biến đổi sai đơn giá không làm trùng mã đơn hàng `Order_ID` nên chốt tính duy nhất không phát hiện được.",
            "Sai. Vì sai lệch nằm ở cột tiền tệ `Unit_Price` chứ không nằm ở cột thời gian `Order_Date`.",
            "Sai. Vì ô dữ liệu đang mang giá trị số `19.99` khác rỗng nên chốt kiểm tra khuyết thiếu sẽ báo đạt.",
        ],
    },
    {
        "stem": "Nhằm đạt chỉ tiêu tỷ lệ thu hồi dữ liệu sạch 100% trong bài báo cáo FPT Shop, một nhóm sinh viên viết quy tắc cho AI Agent tự động đổi mọi mã cửa hàng không hợp lệ (`FPT_099`) về chi nhánh trụ sở `FPT_001`. Hãy đánh giá tác hại của cách xử lý này?",
        "correct": "Ngụy tạo chất lượng dữ liệu, làm phồng ảo doanh số `FPT_001` và che lấp lỗi đồng bộ tại nguồn",
        "distractors": [
            "Là sáng kiến tối ưu vì giúp báo cáo vùng miền không bị thiếu hụt bất kỳ đồng doanh thu nào",
            "Chỉ gây sai lệch nhỏ về số lượng đơn hàng nhưng biên lợi nhuận từng chi nhánh vẫn đúng chuẩn",
            "Làm cho tệp `fpt_shop_clean_sales.csv` không thể mở được bằng các phần mềm bảng tính thông dụng",
        ],
        "exp_correct": "Đúng. Vì gán bừa đơn mồ côi vào `FPT_001` làm sai lệch hoàn toàn KPI đánh giá chi nhánh `FPT_001`, đồng thời bộ phận kỹ thuật không biết quầy nào đang cấu hình sai mã `FPT_099` để sửa.",
        "exp_distractors": [
            "Sai. Vì nếu đơn hàng thực chất phát sinh ở miền Nam mà gán vào `FPT_001` ở miền Bắc thì báo cáo vùng miền bị sai lệch nghiêm trọng.",
            "Sai. Vì cộng dồn doanh thu sai chi nhánh sẽ làm méo mó toàn bộ doanh thu lẫn lợi nhuận tuyệt đối của chi nhánh đó.",
            "Sai. Vì giá trị `'FPT_001'` là chuỗi ký tự bình thường, không gây bất kỳ lỗi mở tệp CSV hay bảng tính nào.",
        ],
    },
    {
        "stem": "Khi kiểm tra kết quả chạy hàm chuẩn hóa danh mục tại FPT Shop, chuyên viên thấy Tỷ lệ thu hồi dữ liệu sạch tụt xuống chỉ còn 45% vì hàng loạt dòng `'smartPhone'`, `'LAPTOP'`, `'phu Kien'` bị đẩy sang diện không nhận diện được. Lỗi kỹ thuật trong từ điển ánh xạ là gì?",
        "correct": "So khớp chuỗi phân biệt cứng chữ hoa chữ thường mà quên chuẩn hóa chữ thường trước khi tra từ điển",
        "distractors": [
            "Bảng từ điển dữ liệu của FPT Shop cấm kinh doanh các mặt hàng máy tính xách tay và phụ kiện",
            "Tệp dữ liệu thô bị hỏng mã hóa phông chữ tiếng Việt khiến mọi ký tự biến thành dấu chấm hỏi",
            "Hàm đọc tệp CSV chỉ đọc được tối đa hai mươi bảy dòng đầu tiên rồi tự động dừng chương trình",
        ],
        "exp_correct": "Đúng. Vì nhân viên nhập tự do rất nhiều kiểu viết hoa thường (`'LAPTOP'`, `'smartPhone'`); nếu không chuyển chuỗi về chữ thường (`lower()`) và cắt khoảng trắng trước khi ánh xạ thì từ điển tĩnh sẽ trượt khớp.",
        "exp_distractors": [
            "Sai. Vì cả `'Laptop'` và `'Phụ kiện'` đều nằm trong 4 danh mục kinh doanh chính thức của FPT Shop.",
            "Sai. Vì các từ `'LAPTOP'` hay `'smartPhone'` là ký tự chữ cái không dấu, không phải lỗi hỏng bảng mã tiếng Việt.",
            "Sai. Vì các dòng trượt khớp được đẩy sang diện không nhận diện được chứng tỏ chương trình đã đọc hết cả 60 dòng.",
        ],
    },
    {
        "stem": "Trong bước kiểm định tính hoàn chỉnh trên cột `Payment_Method` tại FPT Shop, hàm kiểm tra rỗng mặc định báo tỷ lệ khuyết bằng `0%`, nhưng khi mở tệp ra xem thì có tới 5 dòng chứa các chuỗi `'N/A'`, `'---'`, `'Chưa rõ'` và `'null'`. Bài học chẩn đoán rút ra ở đây là gì?",
        "correct": "Phải định nghĩa danh sách các chuỗi ký tự giả rỗng để quy đổi về giá trị khuyết chuẩn trước khi đếm",
        "distractors": [
            "Các chuỗi `'---'` và `'Chưa rõ'` là những phương thức thanh toán điện tử mới hợp lệ tại cửa hàng",
            "Hàm đếm giá trị rỗng trong môi trường cô lập luôn hoạt động sai trên mọi tệp định dạng CSV",
            "Không cần xử lý các chuỗi này vì cột phương thức thanh toán không bao giờ dùng trong phân tích",
        ],
        "exp_correct": "Đúng. Vì trên thực tế dữ liệu bẩn thường biểu diễn sự thiếu thông tin bằng chuỗi văn bản đại diện (`'N/A'`, `'---'`, `'Chưa rõ'`); nếu không quy chuẩn về `Null` trước khi đếm sẽ bỏ lọt dữ liệu khuyết.",
        "exp_distractors": [
            "Sai. Vì từ điển FPT Shop chỉ chấp nhận 4 hình thức thanh toán chuẩn (QR, Thẻ tín dụng, COD, Ví ShopeePay), `'---'` là dữ liệu khuyết.",
            "Sai. Vì hàm đếm hoạt động đúng bản chất kỹ thuật, lỗi nằm ở người lập trình chưa khai báo tập ký hiệu khuyết mở rộng.",
            "Sai. Vì `Payment_Method` là trường quan trọng để đối soát dòng tiền công nợ cổng thanh toán và thu hộ COD.",
        ],
    },
    {
        "stem": "Khi chấm bài thực hành của một nhóm sinh viên xử lý dữ liệu FPT Shop, giảng viên kiểm tra thư mục dự án và phát hiện tệp gốc `fpt_shop_raw_sales.csv` chỉ còn 48 dòng đã biến đổi thay vì 60 dòng nguyên bản ban đầu. Nhóm sinh viên này đã mắc lỗi vận hành nghiêm trọng nào?",
        "correct": "Ghi đè trực tiếp kết quả làm sạch lên tệp dữ liệu nguồn làm mất bản gốc đối soát kiểm toán",
        "distractors": [
            "Tuân thủ đúng quy trình tối ưu hóa dung lượng ổ cứng bằng cách xóa tệp thô sau khi làm sạch",
            "Thiết lập đúng tên tệp xuất bản theo yêu cầu của Báo cáo kiểm toán chất lượng dữ liệu",
            "Áp dụng thành công cơ chế bảo vệ chỉ đọc đối với toàn bộ các tệp dữ liệu đầu vào của buổi học",
        ],
        "exp_correct": "Đúng. Vì tệp nguồn `fpt_shop_raw_sales.csv` phải được giữ nguyên vẹn bất biến (Read-only), kết quả sạch bắt buộc xuất sang tệp mới `fpt_shop_clean_sales.csv` để đảm bảo khả năng truy vết.",
        "exp_distractors": [
            "Sai. Vì xóa hoặc ghi đè tệp thô vi phạm trực tiếp chính sách bảo toàn dữ liệu và làm mất cơ sở kiểm tra lại khi phát hiện lỗi.",
            "Sai. Vì tên tệp đầu ra quy định rõ là `fpt_shop_clean_sales.csv`, không phải ghi đè lên `fpt_shop_raw_sales.csv`.",
            "Sai. Vì nếu áp dụng đúng cơ chế chỉ đọc (Read-only) thì tệp nguồn 60 dòng không bao giờ bị ghi đè mất 12 dòng.",
        ],
    },
    {
        "stem": "Một sinh viên thiết kế bộ lọc tách dữ liệu FPT Shop gồm 60 dòng gốc, kết quả thu được 47 dòng trong `fpt_shop_clean_sales.csv` và 16 dòng trong `fpt_shop_quarantine_records.csv` (tổng cộng 63 dòng, dư 3 dòng so với tệp gốc). Nguyên nhân lỗi logic phổ biến nhất gây ra hiện tượng dôi dòng này là gì?",
        "correct": "Có 3 dòng vi phạm đồng thời hai quy tắc lỗi nên bị chép lặp hai lần vào bảng dữ liệu cách ly",
        "distractors": [
            "Tệp danh mục 15 cửa hàng tự động cộng dồn thêm ba dòng vào tệp dữ liệu cách ly cuối cùng",
            "Tỷ lệ thu hồi dữ liệu sạch vượt trên 100% nhờ AI Agent tự khôi phục các giao dịch bị thiếu",
            "Phép chuẩn hóa ngày tháng sang chuẩn ISO 8601 làm tách một ngày thành hai dòng năm và tháng",
        ],
        "exp_correct": "Đúng. Vì nếu viết các khối lệnh lọc lỗi độc lập nối tiếp nhau (ví dụ vừa thiếu `Store_ID` vừa có `Quantity < 0`) và nối đuôi vào bảng cách ly mà không gom mã lỗi trên cùng 1 dòng, bản ghi đó sẽ bị nhân đôi.",
        "exp_distractors": [
            "Sai. Vì bảng danh mục cửa hàng có 15 dòng, không có cơ chế tự chép ngẫu nhiên 3 dòng sang bảng giao dịch cách ly.",
            "Sai. Vì tệp sạch chỉ có 47/60 dòng (78,3%), sự dôi dư nằm ở việc nhân bản dòng trong tệp cách ly chứ không phải khôi phục đơn.",
            "Sai. Vì chuẩn hóa định dạng chuỗi trên 1 ô `Order_Date` luôn giữ tỉ lệ 1 đổi 1 theo dòng, không sinh thêm bản ghi.",
        ],
    },
    {
        "stem": "Trong bảng cách ly `ERR_03_EXTREME_OUTLIER` của FPT Shop có 2 dòng: Dòng A mua 70 chiếc tai nghe thanh toán chuyển khoản kèm ghi chú mã hợp đồng công ty phần mềm; Dòng B mua 500 chiếc điện thoại cao cấp trị giá 15 tỷ đồng bởi khách vãng lai trả tiền mặt COD tại quầy nhỏ. Phân tích nghiệp vụ nào đúng đắn nhất?",
        "correct": "Dòng A có dấu hiệu đơn B2B thật cần hạch toán kênh sỉ; Dòng B khả năng cao thu ngân gõ thừa số không",
        "distractors": [
            "Cả hai dòng A và B chắc chắn đều là lỗi gõ nhầm của thu ngân nên cần xóa bỏ ngay lập tức",
            "Cả hai dòng A và B đều là giao dịch bán lẻ cá nhân bình thường nên gộp thẳng vào tính AOV quầy",
            "Dòng B trả tiền mặt 15 tỷ đồng tại quầy nhỏ đáng tin cậy hơn dòng A thanh toán chuyển khoản",
        ],
        "exp_correct": "Đúng. Vì 70 tai nghe chuyển khoản doanh nghiệp hoàn toàn hợp lý với đơn quà tặng B2B, trong khi khách vãng lai trả tiền mặt COD 15 tỷ đồng cho 500 máy tại quầy lẻ là phi thực tế (dễ do gõ `5` thành `500` hoặc gõ nhầm mã vạch vào ô số lượng).",
        "exp_distractors": [
            "Sai. Vì đánh đồng và xóa bỏ dòng A sẽ làm mất hợp đồng bán sỉ doanh nghiệp có chứng từ chuyển khoản hợp lệ.",
            "Sai. Vì gộp đơn sỉ 70 chiếc và đơn nghi lỗi 500 chiếc vào giỏ bán lẻ cá nhân sẽ phá hỏng hoàn toàn phân phối thống kê AOV.",
            "Sai. Vì giao dịch tiền mặt COD 15 tỷ đồng không định danh khách hàng tại quầy bán lẻ nhỏ có rủi ro sai sót nhập liệu cực cao.",
        ],
    },
    {
        "stem": "Mỗi ngày AI Agent quản trị chất lượng dữ liệu (Data Quality Agent) đều giúp FPT Shop lọc sạch 15% bản ghi lỗi nhập tay từ các cửa hàng trước khi lên báo cáo BI, nhưng suốt 3 tháng tỷ lệ lỗi đầu vào ở tệp thô vẫn đứng nguyên ở mức 15% không hề giảm. Đánh giá nào chỉ ra đúng hạn chế quản trị của hiện trạng này?",
        "correct": "Chỉ chữa phần ngọn ở khâu hậu kỳ mà thiếu giải pháp khóa ràng buộc kiểm tra ngay tại phần mềm POS",
        "distractors": [
            "Tỷ lệ lỗi 15% cố định chứng tỏ hệ thống thu thập dữ liệu tại nguồn đã đạt mức hoàn hảo tối đa",
            "Cần tắt bỏ AI Agent làm sạch để ép Ban Giám đốc tự đọc trực tiếp các con số doanh thu bị lỗi",
            "Doanh nghiệp chỉ cần đổi tên tệp báo cáo đầu ra mỗi tháng là tỷ lệ lỗi nhập liệu sẽ tự giảm",
        ],
        "exp_correct": "Đúng. Vì làm sạch hậu kỳ chỉ giúp chặn rác vào báo cáo nhưng vẫn tốn công đối soát 15% đơn treo mỗi ngày; muốn giảm lỗi tận gốc phải triển khai kiểm soát nhập liệu tại nguồn (Validation on Input) trên máy POS.",
        "exp_distractors": [
            "Sai. Vì cứ 100 đơn lại có 15 đơn lỗi phải cách ly tra soát là mức thất thoát hiệu suất vận hành rất cao, không thể gọi là hoàn hảo.",
            "Sai. Vì tắt chốt chặn làm sạch sẽ làm sai lệch tức thì toàn bộ báo cáo điều hành của chuỗi 800 cửa hàng.",
            "Sai. Vì đổi tên tệp đầu ra hoàn toàn không tác động gì đến hành vi nhập liệu của nhân viên thu ngân tại quầy.",
        ],
    },
    # =========================================================================
    # CÂU 34 - 45: SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6)
    # =========================================================================
    {
        "stem": "Khi thiết kế kiến trúc luồng dữ liệu cho hệ thống AI Agent chuẩn bị và kiểm soát chất lượng dữ liệu (Data Quality & Preparation) tại FPT Shop, sơ đồ phân nhánh nào đảm bảo đồng thời độ tinh khiết 100% cho báo cáo BI và tuân thủ tuyệt đối chính sách không xóa dữ liệu (Zero-Deletion Policy)?",
        "correct": "Đọc chỉ đọc tệp thô, chuẩn hóa trên bộ nhớ rồi rẽ thành tệp sạch đạt chuẩn và tệp cách ly gắn mã lỗi",
        "distractors": [
            "Mở trực tiếp tệp thô, xóa bỏ mọi dòng nghi ngờ lỗi rồi lưu đè lại trên đúng đường dẫn ban đầu",
            "Đẩy toàn bộ 60 dòng thô chưa qua kiểm tra vào thẳng báo cáo BI rồi ghi chú nhỏ ở chân trang",
            "Chỉ trích xuất các dòng lỗi ra tệp cách ly còn tệp dữ liệu sạch thì để người dùng tự gõ lại tay",
        ],
        "exp_correct": "Đúng. Vì kiến trúc hai nhánh độc lập (Dual-Branch Output) bảo toàn nguyên trạng tệp thô gốc, cung cấp tệp sạch tinh khiết cho BI và lưu trọn vẹn các dòng dị biệt kèm mã lỗi ở tệp cách ly để hậu kiểm.",
        "exp_distractors": [
            "Sai. Vì xóa dòng và ghi đè tệp gốc vi phạm trực tiếp nguyên tắc không xóa dữ liệu (Zero-Deletion) và xóa sạch dấu vết kiểm toán.",
            "Sai. Vì đưa dữ liệu bẩn thẳng lên BI sẽ làm sai lệch toàn bộ chỉ số doanh thu và dẫn tới quyết định điều hành sai.",
            "Sai. Vì bắt con người gõ lại tay hàng chục nghìn giao dịch sạch mỗi ngày đi ngược hoàn toàn mục tiêu tự động hóa bằng AI Agent.",
        ],
    },
    {
        "stem": "Trong thực tế tại FPT Shop, một dòng giao dịch có thể mắc đồng thời 2 lỗi: vừa trống `Store_ID` (`ERR_05_MISSING_MANDATORY`), vừa có `Quantity = -2` (`ERR_02_INVALID_NUMERIC`). Bạn nên thiết kế cấu trúc ghi nhận trên tệp `fpt_shop_quarantine_records.csv` như thế nào để không làm dôi tổng số dòng đối soát?",
        "correct": "Giữ duy nhất một dòng cho bản ghi đó, nối chuỗi danh sách tất cả mã lỗi phát hiện cách nhau dấu chấm phẩy",
        "distractors": [
            "Nhân bản bản ghi đó thành hai dòng riêng biệt trong tệp cách ly tương ứng với từng mã lỗi đơn lẻ",
            "Chỉ giữ lại lỗi cuối cùng quét thấy và xóa bỏ hoàn toàn thông tin về lỗi khuyết mã cửa hàng trước đó",
            "Đưa một bản sao vào tệp dữ liệu sạch và một bản sao vào tệp dữ liệu cách ly để chia đều rủi ro",
        ],
        "exp_correct": "Đúng. Vì giữ 1 dòng duy nhất trên mỗi bản ghi lỗi và gộp tất cả mã vi phạm vào cột `Error_Code` (ví dụ `'ERR_02_INVALID_NUMERIC; ERR_05_MISSING_MANDATORY'`) giúp bảo toàn phương trình cân bằng dòng 100% mà vẫn liệt kê đủ mọi lỗi cần sửa.",
        "exp_distractors": [
            "Sai. Vì nhân bản thành 2 dòng sẽ làm tổng `Dòng sạch + Dòng cách ly > Dòng gốc`, phá vỡ chốt đối soát số lượng bản ghi.",
            "Sai. Vì ghi đè mất lỗi trước khiến bộ phận vận hành sửa xong lỗi số âm đẩy lại vẫn bị vướng tiếp lỗi trống mã cửa hàng.",
            "Sai. Vì bản ghi đã vi phạm lỗi nghiêm trọng nghiêm cấm xuất hiện trong tệp dữ liệu sạch.",
        ],
    },
    {
        "stem": "Để xử lý triệt để cột `Order_Date` bị trộn lẫn nhiều kiểu nhập (`'25/11/2026'`, `'2026-11-25'`, `'31/02/2026'`) tại FPT Shop mà không xảy ra lỗi đảo ngược ngày tháng âm thầm, thiết kế hàm chuẩn hóa nào trong môi trường cô lập (Sandbox) an toàn nhất?",
        "correct": "Phân tách theo mẫu biểu thức chính quy từng định dạng rõ ràng, kiểm tra lịch thực tế và cách ly ngày vô lý",
        "distractors": [
            "Dùng hàm ép kiểu tự động đoán mò không tham số và tự động đổi ngày 31 tháng 2 thành ngày 3 tháng 3",
            "Cắt lấy bốn ký tự cuối cùng của mọi chuỗi làm năm giao dịch và gán mặc định tất cả về ngày mùng một",
            "Chuyển toàn bộ cột ngày tháng sang kiểu văn bản tự do không kiểm tra lịch để không bao giờ báo lỗi",
        ],
        "exp_correct": "Đúng. Vì khớp mẫu tường minh (`^\\d{4}-\\d{2}-\\d{2}$` tách riêng với `^\\d{2}/\\d{2}/\\d{4}$`) kết hợp kiểm tra lịch hợp lệ giúp chuyển chuẩn xác về ISO 8601 và bắt giữ ngay ngày không tồn tại như `31/02/2026`.",
        "exp_distractors": [
            "Sai. Vì đoán mò dễ đảo nhầm ngày-tháng khi ngày `<= 12`, và tự dịch ngày `31/02` sang tháng 3 làm sai lệch kỳ kế toán tháng 2.",
            "Sai. Vì bốn ký tự cuối của `'2026-11-25'` là `'-25'` chứ không phải năm, và gán bừa ngày mùng 1 làm hỏng phân tích theo ngày.",
            "Sai. Vì để nguyên văn bản hỗn loạn khiến BI không thể sắp xếp chuỗi thời gian hay nhóm doanh thu theo tuần, tháng.",
        ],
    },
    {
        "stem": "Khi FPT Shop mở rộng thêm ngành hàng Điện máy gia dụng, nhân viên thu ngân bắt đầu gõ thêm các từ viết tắt mới chưa có trong kịch bản cũ. Thiết kế kiến trúc chuẩn hóa danh mục nào giúp hệ thống dễ bảo trì và an toàn nhất?",
        "correct": "Tách bảng ánh xạ ra tệp cấu hình riêng, chuẩn hóa chữ thường và gắn cờ cảnh báo mọi nhãn lạ chưa khai báo",
        "distractors": [
            "Nhúng cứng hàng trăm câu lệnh rẽ nhánh sâu trong mã nguồn và ép mọi nhãn lạ thành nhóm `'Phụ kiện'`",
            "Để mô hình ngôn ngữ tự do dịch ngẫu hứng tên danh mục mới mỗi ngày không cần qua bảng quy chuẩn",
            "Tắt bỏ hoàn toàn bước kiểm tra tính nhất quán danh mục mỗi khi công ty kinh doanh thêm sản phẩm mới",
        ],
        "exp_correct": "Đúng. Vì lưu từ điển ánh xạ tách biệt giúp quản trị viên cập nhật từ khóa mới nhanh chóng, đồng thời gắn cờ nhãn lạ (Unmapped Value) ngăn chặn việc gộp sai sản phẩm mới vào danh mục cũ.",
        "exp_distractors": [
            "Sai. Vì ép nhãn lạ của Điện máy gia dụng vào `'Phụ kiện'` làm sai lệch nghiêm trọng doanh số cả hai ngành hàng.",
            "Sai. Vì để AI tự đặt tên không qua danh mục chuẩn hôm nay có thể sinh `'Gia dụng'`, ngày mai sinh `'Đồ điện'`, tái diễn phân mảnh.",
            "Sai. Vì tắt kiểm soát tính nhất quán sẽ kéo toàn bộ báo cáo quay lại tình trạng hỗn loạn tên danh mục ban đầu.",
        ],
    },
    {
        "stem": "Giám đốc Vận hành FPT Shop muốn theo dõi chất lượng dữ liệu hàng tuần của 3 miền Bắc, Trung, Nam thông qua một Bảng Điểm Sức khỏe Dữ liệu (Data Health Scorecard) tổng hợp. Thiết kế bộ chỉ số đo lường nào phản ánh khách quan và toàn diện nhất?",
        "correct": "Đo lường tỷ lệ đạt chuẩn riêng trên từng trục hoàn chỉnh, duy nhất, hợp lệ, nhất quán, kịp thời kèm điểm tổng",
        "distractors": [
            "Chỉ đếm tổng dung lượng lưu trữ của tệp CSV gửi về mỗi miền, miền nào tệp nặng hơn thì điểm cao hơn",
            "Chỉ chấm điểm duy nhất dựa trên tốc độ gửi tệp lúc bảy giờ sáng mà bỏ qua kiểm tra nội dung bên trong",
            "Lấy doanh thu bán hàng chia cho số lượng cửa hàng để làm điểm đánh giá chất lượng dữ liệu của miền",
        ],
        "exp_correct": "Đúng. Vì chấm điểm tách bạch cả 5 trục chất lượng kèm chỉ số tổng hợp giúp lãnh đạo nhìn ngay miền nào đang yếu ở khâu nhập khuyết, miền nào đang bị lỗi đồng bộ trùng đơn để chấn chỉnh trúng đích.",
        "exp_distractors": [
            "Sai. Vì tệp dung lượng lớn có thể chứa đầy bản ghi trùng lặp hoặc khoảng trắng rác chứ không phản ánh độ sạch dữ liệu.",
            "Sai. Vì gửi đúng giờ nhưng bên trong sai định dạng ngày và âm đơn giá thì vẫn gây hại nghiêm trọng cho hệ thống BI.",
            "Sai. Vì doanh thu bình quân cửa hàng là KPI hiệu suất kinh doanh, hoàn toàn không phải thước đo chất lượng dữ liệu.",
        ],
    },
    {
        "stem": "Trong Báo cáo kiểm toán gửi Ban Giám đốc FPT Shop, bạn cần đề xuất 3 giải pháp Kiểm soát dữ liệu tại nguồn (Validation on Input) trên phần mềm POS tại 800 cửa hàng để triệt tiêu lỗi ngay từ lúc thu ngân thao tác. Bộ giải pháp nào thiết thực và hiệu quả nhất?",
        "correct": "Dùng danh sách chọn cố định cho danh mục và thanh toán, khóa nhập số âm bán lẻ và dùng bộ chọn lịch chuẩn",
        "distractors": [
            "Cho phép thu ngân tiếp tục gõ văn bản tự do ở mọi ô rồi cuối tháng cử nhân sự ngồi sửa lại từng dòng",
            "Gỡ bỏ toàn bộ bàn phím và máy quét mã vạch tại quầy để nhân viên ghi chép hóa đơn vào sổ tay giấy",
            "Tự động ẩn hết các thông báo lỗi trên màn hình thu ngân để giao dịch thanh toán luôn diễn ra nhanh nhất",
        ],
        "exp_correct": "Đúng. Vì thay ô gõ tay bằng danh sách thả xuống (Dropdown), chặn miền giá trị `Quantity > 0` cho luồng bán hàng và dùng bộ chọn lịch chuẩn ISO 8601 sẽ chặn đứng lỗi sai danh mục, số âm và loạn định dạng ngày ngay từ gốc.",
        "exp_distractors": [
            "Sai. Vì giữ nguyên ô nhập tự do không ràng buộc chính là căn nguyên sinh ra dữ liệu bẩn lặp đi lặp lại mỗi ngày.",
            "Sai. Vì quay về ghi sổ giấy thủ công làm tê liệt tốc độ bán hàng chuỗi hiện đại và càng tăng sai sót khi nhập lại.",
            "Sai. Vì ẩn cảnh báo lỗi tại quầy đồng nghĩa với việc thả nổi dữ liệu rác tràn thẳng vào cơ sở dữ liệu trung tâm.",
        ],
    },
    {
        "stem": "Sau khi AI Agent xuất tệp cách ly `fpt_shop_quarantine_records.csv` mỗi sáng tại FPT Shop, nếu chỉ lưu tệp đó trong thư mục mà không có quy trình xử lý tiếp theo thì doanh thu treo sẽ tích tụ dần. Quy trình vận hành khép kín (Closed-loop Remediation) nào nên được thiết lập?",
        "correct": "Gửi tự động danh sách đơn lỗi theo từng mã chi nhánh cho quản lý quầy xác nhận chứng từ và nạp bù kỳ sau",
        "distractors": [
            "Thiết lập lịch tự động xóa trắng tệp cách ly vào mỗi tối Chủ nhật hàng tuần cho nhẹ bộ nhớ hệ thống",
            "Giao cho thực tập sinh phòng dữ liệu tự đoán và sửa lại toàn bộ các dòng cách ly không cần hỏi cửa hàng",
            "Cộng dồn toàn bộ tệp cách ly vào một khoản mục doanh thu khác không phân loại vào ngày cuối cùng của năm",
        ],
        "exp_correct": "Đúng. Vì kết nối tệp cách ly với bảng `fpt_shop_store_master.csv` để gửi đúng danh sách cần đối chiếu cho từng `Manager` chi nhánh giúp xác minh chứng từ gốc nhanh chóng và hạch toán bù chính xác.",
        "exp_distractors": [
            "Sai. Vì xóa trắng tệp cách ly hàng tuần vi phạm chính sách bảo toàn dữ liệu và làm mất vĩnh viễn các giao dịch chưa đối soát.",
            "Sai. Vì nhân sự trung tâm không cầm hóa đơn vật lý tại quầy nên tự đoán sửa sẽ sai bản chất nghiệp vụ thực tế.",
            "Sai. Vì treo dồn cả năm rồi hạch toán mù làm sai lệch toàn bộ báo cáo quản trị tháng/quý và báo cáo thuế.",
        ],
    },
    {
        "stem": "Trước khi cho phép luồng tự động đẩy tệp `fpt_shop_clean_sales.csv` vào kho dữ liệu BI chính thức của FPT Shop, bạn cần thiết kế một cổng kiểm thử tự động (Automated Quality Gate) gồm những điều kiện bắt buộc đạt 100% nào?",
        "correct": "Không khuyết trường bắt buộc, không trùng `Order_ID`, ngày chuẩn ISO, khớp khóa cửa hàng và cân bằng tổng dòng",
        "distractors": [
            "Chỉ cần tệp có dung lượng lớn hơn không kilôbai và tên tệp có chứa cụm từ tiếng Anh của thương hiệu",
            "Cho phép tối đa mười phần trăm dòng âm đơn giá miễn là tổng doanh thu cộng lại vẫn mang giá trị dương",
            "Yêu cầu số lượng đơn hàng của cả mười lăm cửa hàng phải bằng nhau tuyệt đối trong mọi ngày bán lẻ",
        ],
        "exp_correct": "Đúng. Vì bộ 5 điều kiện nghiệm thu này khóa chặt toàn bộ 5 trục chất lượng dữ liệu cùng phương trình đối soát dòng, đảm bảo không một bản ghi bẩn nào lọt lên BI.",
        "exp_distractors": [
            "Sai. Vì kiểm tra tên tệp và dung lượng khác rỗng quá sơ sài, hoàn toàn bỏ lọt dữ liệu trùng lặp và sai định dạng bên trong.",
            "Sai. Vì tệp dữ liệu sạch đạt chuẩn yêu cầu 0% dòng âm bất hợp lệ chứ không chấp nhận dung sai 10% rác.",
            "Sai. Vì sức mua thực tế giữa các cửa hàng luôn khác nhau tự nhiên, ép bằng nhau là điều kiện phi lý về kinh doanh.",
        ],
    },
    {
        "stem": "Qua phân tích tệp cách ly tại FPT Shop, bạn nhận thấy các đơn hàng trên 50 sản phẩm thực chất gồm nhiều hợp đồng bán sỉ cho trường học và ngân hàng rất giá trị. Thiết kế cải tiến luồng phân loại dữ liệu nào giúp khai thác tốt nhất nhóm giao dịch này?",
        "correct": "Bổ sung cờ phân kênh `B2C` và `B2B` có đối chiếu mã số thuế để tách luồng thống kê riêng mà vẫn cộng tổng chuỗi",
        "distractors": [
            "Cấm các cửa hàng FPT Shop nhận đơn hàng doanh nghiệp trên năm mươi máy để giữ ổn định chỉ số trung bình",
            "Chia nhỏ một hợp đồng mua một trăm máy của doanh nghiệp thành một trăm hóa đơn khách lẻ ảo khác nhau",
            "Tiếp tục nhốt vĩnh viễn mọi hợp đồng bán sỉ trong tệp lỗi và không bao giờ ghi nhận vào doanh thu công ty",
        ],
        "exp_correct": "Đúng. Vì gắn nhãn phân kênh (`Order_Type`: `B2C` vs `B2B` đã xác thực) giúp phân tích hành vi khách lẻ cá nhân không bị nhiễu ngoại lai, đồng thời báo cáo tài chính toàn công ty vẫn ghi nhận đủ 100% doanh thu sỉ.",
        "exp_distractors": [
            "Sai. Vì từ chối khách hàng doanh nghiệp mua số lượng lớn vì lý do thống kê là quyết định gây thiệt hại thương mại vô lý.",
            "Sai. Vì xé nhỏ hợp đồng thành 100 đơn khách lẻ giả làm sai lệch chứng từ hóa đơn thuế và làm méo số lượng khách thực.",
            "Sai. Vì giữ vĩnh viễn trong tệp lỗi khiến báo cáo doanh thu công ty bị thiếu hụt nghiêm trọng mảng kinh doanh B2B.",
        ],
    },
    {
        "stem": "Khi biên soạn tệp Báo cáo Kiểm toán Chất lượng Dữ liệu `fpt_shop_data_quality_report.md` gửi Giám đốc Vận hành FPT Shop theo nguyên tắc kim tự tháp Minto, bố cục trình bày nào giúp lãnh đạo nắm bắt trọng tâm và ra quyết định nhanh nhất?",
        "correct": "Mở đầu bằng tỷ lệ thu hồi sạch và quy mô tiền treo cần xử lý, tiếp theo phân tích 5 trục lỗi và 3 giải pháp nguồn",
        "distractors": [
            "Mở đầu bằng việc liệt kê toàn bộ sáu mươi dòng dữ liệu thô nguyên bản rồi để lãnh đạo tự đếm số dòng lỗi",
            "Dành bốn trang đầu giải thích cú pháp ngôn ngữ lập trình rồi đặt một dòng kiến nghị ngắn ở cuối trang năm",
            "Chỉ trình bày biểu đồ màu sắc không kèm con số tỷ lệ phần trăm hay số lượng bản ghi cách ly cụ thể",
        ],
        "exp_correct": "Đúng. Vì cấu trúc Minto đưa thông điệp điều hành tổng quát (Yield Rate %, tổng giá trị đơn cách ly) lên trên cùng, sau đó mới đi vào bằng chứng phân rã theo 5 trục lỗi và lộ trình khắc phục tại nguồn.",
        "exp_distractors": [
            "Sai. Vì đổ bảng dữ liệu thô ngay đầu trang vi phạm nguyên tắc tổng hợp thông tin quản trị cấp điều hành.",
            "Sai. Vì Giám đốc Vận hành quan tâm tới rủi ro kinh doanh và giải pháp quy trình chứ không đọc cú pháp câu lệnh kỹ thuật.",
            "Sai. Vì báo cáo kiểm toán chất lượng dữ liệu bắt buộc phải có số liệu định lượng chính xác làm căn cứ đối soát.",
        ],
    },
    {
        "stem": "Để vừa làm giàu thông tin vùng miền (`Region`, `Manager`) từ `fpt_shop_store_master.csv` cho dữ liệu bán hàng FPT Shop, vừa không làm rơi mất bất kỳ bản ghi nào phục vụ kiểm toán, chiến lược kết nối bảng (Join Strategy) nào nên được thiết kế?",
        "correct": "Dùng phép nối trái từ bảng giao dịch sang bảng cửa hàng, sau đó tách các dòng không khớp khóa hoặc ngừng hoạt động",
        "distractors": [
            "Dùng phép nối trong loại bỏ ngầm mọi dòng lệch khóa ngay khi đọc tệp mà không lưu lại nhật ký kiểm tra",
            "Dùng phép tích Đề-các ghép mọi đơn hàng với tất cả mười lăm cửa hàng để nhân mười lăm lần số bản ghi",
            "Không thực hiện kết nối hai bảng mà yêu cầu nhân viên tự nhớ thuộc lòng vùng miền của tám trăm cửa hàng",
        ],
        "exp_correct": "Đúng. Vì phép nối trái (Left Join) giữ nguyên 100% số dòng giao dịch gốc; những dòng có cột `Region` rỗng sau khi nối chính là mã cửa hàng mồ côi (`ERR_04_ORPHAN_STORE`), dễ dàng tách sang tệp cách ly đầy đủ.",
        "exp_distractors": [
            "Sai. Vì phép nối trong (Inner Join) làm biến mất không dấu vết các đơn sai mã quầy, vi phạm quy tắc bảo toàn dòng kiểm toán.",
            "Sai. Vì tích chéo (Cross Join) nhân bội số dòng sai quy tắc quan hệ khóa ngoại và làm nổ tung tổng doanh thu gấp 15 lần.",
            "Sai. Vì không kết nối bảng danh mục chuẩn sẽ không thể tổng hợp tự động báo cáo hiệu suất theo miền và quản lý vùng.",
        ],
    },
    {
        "stem": "Phòng Kiểm toán Nội bộ FPT Retail yêu cầu mọi thao tác chuẩn hóa tự động của AI Agent (như đổi `'DT'` thành `'Smartphone'` hay đổi `'25/11/2026'` thành `'2026-11-25'`) đều phải giải trình được khi hậu kiểm. Thiết kế nhật ký biến đổi (Transformation Audit Log) nào đáp ứng tốt nhất yêu cầu này?",
        "correct": "Xuất tệp nhật ký cấu trúc ghi rõ mã đơn, tên cột, giá trị gốc, giá trị sau chuẩn hóa và tên quy tắc áp dụng",
        "distractors": [
            "Không lưu nhật ký chi tiết mà chỉ ghi một câu thông báo chung rằng dữ liệu hôm nay đã được làm sạch xong",
            "Xóa toàn bộ lịch sử chạy trong môi trường cô lập ngay sau khi xuất tệp sạch để tiết kiệm tài nguyên máy",
            "Yêu cầu chuyên viên chụp ảnh màn hình bằng điện thoại cá nhân cho từng dòng một trong lúc chương trình chạy",
        ],
        "exp_correct": "Đúng. Vì nhật ký truy vết (Lineage Log) lưu cặp `[Order_ID, Column, Old_Value, New_Value, Rule_ID]` giúp kiểm toán viên tra cứu ngược chính xác 100% lịch sử biến đổi của bất kỳ ô dữ liệu nào.",
        "exp_distractors": [
            "Sai. Vì một dòng thông báo chung chung không cung cấp bất kỳ bằng chứng truy vết cụ thể nào khi cần đối chiếu tranh chấp.",
            "Sai. Vì xóa sạch nhật ký thực thi làm mất hoàn toàn bằng chứng kiểm toán độc lập của hệ thống tự động.",
            "Sai. Vì chụp ảnh thủ công từng dòng không thể mở rộng cho hàng chục nghìn giao dịch mỗi ngày tại chuỗi 800 cửa hàng.",
        ],
    },
]


if __name__ == "__main__":
    print("Đang xuất bản Exit Quiz Session 02 (FPT Shop)...")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS, seed=102)
