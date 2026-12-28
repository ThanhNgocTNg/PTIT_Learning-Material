# -*- coding: utf-8 -*-
"""Generate 15 bespoke BTVN files for DA101 Session 02."""

from btvn_common import write_session_btvn

SESSION_FOLDER = "Session 02 - Tổ chức và làm sạch dữ liệu"
SESSION_NUM = "02"
SESSION_NAME = "Tổ chức và làm sạch dữ liệu"

ITEMS = [
    # ==================== M1 ====================
    {
        "level": "M1",
        "bt": "BT1",
        "time_min": 35,
        "title": "Nhận diện cấu trúc bảng chuẩn và làm sạch lỗi cơ bản đơn hàng tại Coolmate",
        "context": (
            "Coolmate vận hành kho vận tập trung tại Hà Nội và TP.HCM với hàng nghìn đơn hàng thời trang nam mỗi ngày. "
            "Trước khi tính tổng doanh thu tuần trên Google Sheets, nhân viên mới thường xuất dữ liệu thô từ nhiều tệp ghép tay dẫn đến trùng mã đơn, sai chính tả tên kênh và định dạng số lẫn văn bản."
        ),
        "situation": (
            "Bạn là Thực tập sinh Phân tích Dữ liệu tại Coolmate. Quản lý vận hành vừa gửi một bảng 12 dòng ghi nhận đơn hàng dòng quần short thể thao nhưng hàm `=SUM()` báo kết quả sai lệch so với thực tế. Bạn cần kiểm tra cấu trúc Header - Record - Field và xử lý các lỗi cơ bản ngay trên Google Sheets."
        ),
        "data_intro": (
            "Bảng 12 dòng đơn hàng thô mẫu của Coolmate (copy nguyên bản vào Google Sheets để nhận diện và làm sạch):"
        ),
        "data_table": """| Ma_Don | Ngay_Dat | Kenh_Ban | So_Luong | Don_Gia_VND | Trang_Thai |
| :--- | :--- | :--- | :---: | :--- | :--- |
| CM-201 | 2025-03-10 | Shopee | 2 | 199000 | Hoan thanh |
| CM-202 | 2025-03-10 | shopee | 1 | 199000 | Hoan thanh |
| CM-203 | 2025-03-11 | Website | 3 | 199.000 VND | Hoan thanh |
| CM-204 | 2025-03-11 | TikTok Shop | 2 | 199000 | Hoan thanh |
| CM-204 | 2025-03-11 | TikTok Shop | 2 | 199000 | Hoan thanh |
| CM-205 | 2025-03-12 | web site | 1 | 199000 | Dang giao |
| CM-206 | 2025-03-12 | Shopee |  | 199000 | Hoan thanh |
| CM-207 | 2025-03-13 | Tiktok shop | 2 | 199000 | Hoan thanh |
| CM-208 | 2025-03-13 | Website | 4 | 199000 | Huy |
| CM-209 | 2025-03-14 | Shopee | 1 | 199000 | Hoan thanh |
| CM-209 | 2025-03-14 | Shopee | 1 | 199000 | Hoan thanh |
| CM-210 | 2025-03-14 | Website | 2 | 199000 | Hoan thanh |""",
        "tasks": [
            "Sao chép bảng vào Google Sheets trên sheet `01_Raw_Data`, xác định rõ số lượng **Header (tiêu đề cột)**, **Field (trường)**, **Record (bản ghi)** và định nghĩa kiểu dữ liệu chuẩn (Text, Date, Number, Currency) cho từng cột.",
            "Tạo bản sao sang sheet `02_Clean_Data` và thực hiện đầy đủ các thao tác làm sạch cơ bản: loại bỏ bản ghi trùng lặp bằng `Data -> Data cleanup -> Remove duplicates`, chuẩn hóa cột `Kenh_Ban` về 3 giá trị chuẩn (`Shopee`, `Website`, `TikTok Shop`) bằng `Find and replace` (`Ctrl+H`), chuyển ô `199.000 VND` về dạng số nguyên `199000`, và ghi nhận rõ cách xử lý ô trống ở dòng `CM-206`.",
            "Thêm cột `Thanh_Tien_VND` (`=D2*E2`), định dạng tiền tệ (`Format -> Number -> Number`) và áp dụng `Sort range` theo `Ngay_Dat` tăng dần; đối chiếu tổng số dòng và tổng doanh thu giữa bản thô và bản sạch."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm 2 sheet `01_Raw_Data` và `02_Clean_Data`).\n"
            "- **Cấu trúc báo cáo:** (1) Phân tích cấu trúc Header/Record/Field và kiểu dữ liệu 6 cột; (2) Nhật ký các lỗi đã phát hiện và thao tác làm sạch tương ứng; (3) Bảng đối chiếu tổng kiểm soát trước và sau làm sạch."
        ),
        "rubric": [
            {
                "name": "Nhận diện đúng cấu trúc bảng và kiểu dữ liệu chuẩn",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Xác định đúng 1 dòng Header, 6 Field, 12 Record thô (giảm còn 10 Record duy nhất sau khử trùng) (1.0 điểm).",
                    "Gán đúng kiểu dữ liệu chuẩn: `Ma_Don`, `Kenh_Ban`, `Trang_Thai` (Text); `Ngay_Dat` (Date); `So_Luong` (Number); `Don_Gia_VND` (Currency/Number) (1.5 điểm)."
                ],
            },
            {
                "name": "Thực hiện chuẩn xác các thao tác làm sạch cơ bản trên Google Sheets",
                "percent": 40,
                "points": 4.0,
                "details": [
                    "Dùng `Remove duplicates` loại bỏ chính xác 2 bản ghi trùng hoàn toàn (`CM-204` và `CM-209`) (1.5 điểm).",
                    "Dùng `Find and replace` chuẩn hóa chính xác `shopee` -> `Shopee`, `web site` -> `Website`, `Tiktok shop` -> `TikTok Shop`, và đưa `199.000 VND` ở `CM-203` về số `199000` (1.5 điểm).",
                    "Phát hiện ô trống `So_Luong` tại `CM-206` và nêu phương án xử lý minh bạch (đánh dấu cần xác minh kho / loại khỏi tính tổng tạm thời thay vì tự ý điền số bất kỳ) (1.0 điểm)."
                ],
            },
            {
                "name": "Tính toán đối chiếu và sắp xếp bảng sạch",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thiết lập đúng công thức `=D2*E2` cho cột `Thanh_Tien_VND` và dùng `=SUM()` kiểm chứng doanh thu sạch không còn bị tính trùng hay bỏ sót dòng `CM-203` (1.5 điểm).",
                    "Giữ nguyên `01_Raw_Data` không chỉnh sửa, thực hiện sắp xếp tăng dần theo `Ngay_Dat` trên `02_Clean_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và liên kết Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Đạt 450 - 600 từ, trình bày mạch lạc, không chứa từ ngữ cảm tính (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, đủ 2 sheet với định dạng số/ngày gọn gàng (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M1",
        "bt": "BT2",
        "time_min": 40,
        "title": "Chuẩn hóa danh mục đồ uống và xử lý lỗi nhập liệu POS tại The Coffee House",
        "context": (
            "The Coffee House khai thác hệ thống cửa hàng cà phê kết hợp ứng dụng đặt món giao tận nơi tại các thành phố lớn. "
            "Khi thử nghiệm thực đơn trà trái cây mới tại 3 chi nhánh quận Cầu Giấy và Đống Đa, nhân viên thu ngân nhập tay tên nhóm món và mã giảm giá vào bảng theo dõi nhanh gây ra nhiều lỗi đồng nhất."
        ),
        "situation": (
            "Bạn là Trợ lý phân tích dữ liệu vận hành tại The Coffee House. Quản lý khu vực cần báo cáo nhanh sản lượng món bán ra trong ngày nhưng bộ lọc (`Filter`) hiện đang tách cùng một sản phẩm thành nhiều dòng khác nhau do viết hoa/thường và ghi sai đơn vị."
        ),
        "data_intro": (
            "Bảng 12 giao dịch mẫu thử nghiệm thực đơn mới tại The Coffee House ngày 20/03/2025 (copy vào Google Sheets):"
        ),
        "data_table": """| Ma_GD | Chi_Nhanh | Ten_Mon | Size | So_Ly | Don_Gia_VND | Hinh_Thuc_TT |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| TCH-01 | Cau Giay | Tra Dao Cam Sa | M | 2 | 49000 | Chuyen khoan |
| TCH-02 | cau giay | tra dao cam sa | L | 1 | 59000 | Tien mat |
| TCH-03 | Dong Da | CloudFee Hanh Nhan | M | 2 | 49000 | Vi MoMo |
| TCH-04 | Dong Da | CloudFee Hanh Nhan | M | 2 | 49000 | Vi MoMo |
| TCH-05 | Cau Giay | Tra O Long Tu Quy | L | 1 | 55.000 d | Chuyen khoan |
| TCH-06 | Ba Dinh | Tra Dao Cam Sa | M | 3 | 49000 | CK |
| TCH-07 | Ba Dinh | Tra O Long Tu Quy | M | 2 | 45000 | Tien mat |
| TCH-08 | Dong Da | CloudFee Hanh Nhan | L |  | 59000 | Vi MoMo |
| TCH-09 | Cau Giay | Tra Dao Cam Sa | M | 1 | 49000 | Chuyen khoan |
| TCH-10 | Ba Dinh | tra o long tu quy | L | 2 | 55000 | Vi MoMo |
| TCH-11 | Dong Da | Tra Dao Cam Sa | L | 1 | 59000 | Tien mat |
| TCH-11 | Dong Da | Tra Dao Cam Sa | L | 1 | 59000 | Tien mat |""",
        "tasks": [
            "Nhập dữ liệu vào sheet `01_Raw_Data` trên Google Sheets, kiểm kê đầy đủ từng loại lỗi thuộc **5 nhóm lỗi dữ liệu cơ bản** có mặt trong bảng (trùng lặp, thiếu dữ liệu, sai kiểu dữ liệu, không đồng nhất văn bản) kèm số thứ tự dòng/mã `Ma_GD` cụ thể.",
            "Sao chép sang sheet `02_Clean_Data` và thực hiện làm sạch bằng công cụ tích hợp: `Remove duplicates` cho bản ghi trùng, `Find and replace` để thống nhất `Chi_Nhanh` (`Cau Giay`, `Dong Da`, `Ba Dinh`), `Ten_Mon` và `Hinh_Thuc_TT` (`CK` -> `Chuyen khoan`), sửa lỗi text tiền tệ `55.000 d` thành số `55000`.",
            "Bật `Create a filter` trên `02_Clean_Data`, bổ sung cột `Doanh_Thu_VND` (`=E2*F2`), dùng bộ lọc kiểm tra danh sách giá trị duy nhất của cột `Ten_Mon` và `Hinh_Thuc_TT` sau làm sạch, rồi tính tổng số ly và tổng doanh thu bằng `=SUM()`."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data` và `02_Clean_Data`).\n"
            "- **Cấu trúc báo cáo:** (1) Danh mục kiểm kê lỗi theo 5 nhóm lỗi cơ bản; (2) Quy trình thao tác làm sạch trên Google Sheets; (3) Kết quả kiểm chứng sau làm sạch (số bản ghi, giá trị duy nhất khi lọc, tổng ly và doanh thu)."
        ),
        "rubric": [
            {
                "name": "Kiểm kê chính xác các lỗi theo 5 nhóm lỗi cơ bản",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Phát hiện đủ 2 dòng trùng (`TCH-04`, `TCH-11`), 1 ô thiếu dữ liệu (`So_Ly` ở `TCH-08`), 1 lỗi sai kiểu dữ liệu (`55.000 d` ở `TCH-05`) (1.5 điểm).",
                    "Chỉ ra đủ các lỗi không đồng nhất danh mục: `cau giay` (`TCH-02`), `tra dao cam sa` (`TCH-02`), `tra o long tu quy` (`TCH-10`), `CK` (`TCH-06`) (1.5 điểm)."
                ],
            },
            {
                "name": "Thực hiện thao tác làm sạch đúng chuẩn trên Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Giữ nguyên `01_Raw_Data`, loại đúng 2 dòng trùng trên `02_Clean_Data` còn 10 bản ghi duy nhất (1.5 điểm).",
                    "Chuẩn hóa triệt để `Chi_Nhanh` còn đúng 3 giá trị, `Ten_Mon` còn đúng 3 giá trị, `Hinh_Thuc_TT` còn đúng 3 giá trị và đưa `55000` về định dạng số (2.0 điểm)."
                ],
            },
            {
                "name": "Tính toán doanh thu và kiểm chứng bằng Filter",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Lập công thức `=E2*F2` cho cột `Doanh_Thu_VND` và dùng `=SUM()` tính đúng tổng doanh thu 9 dòng đủ số liệu (806.000 VND trên 16 ly; nêu rõ xử lý dòng `TCH-08` thiếu `So_Ly`) (1.5 điểm).",
                    "Bật `Filter` xác nhận không còn nhãn thừa khi xổ danh sách lọc (1.0 điểm)."
                ],
            },
            {
                "name": "Quy chuẩn báo cáo và trình bày bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, diễn đạt rõ ràng, khách quan (0.5 điểm).",
                    "Link Google Sheets truy cập được, đủ 2 sheet sạch sẽ (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M1",
        "bt": "BT3",
        "time_min": 35,
        "title": "Kiểm tra kiểu dữ liệu và làm sạch danh sách tồn kho mỹ phẩm tại Guardian Việt Nam",
        "context": (
            "Guardian Việt Nam là chuỗi bán lẻ sản phẩm chăm sóc sức khỏe và sắc đẹp có hơn 100 cửa hàng tại các đô thị lớn. "
            "Hàng tuần nhân viên cửa hàng tổng hợp bảng kiểm kê nhanh nhóm sản phẩm chống nắng và sữa rửa mặt gửi về bộ phận cung ứng."
        ),
        "situation": (
            "Bạn là Thực tập sinh Phân tích Dữ liệu tại Guardian Việt Nam. Bảng kiểm kê 12 dòng từ một cửa hàng tại Quận 3 bị lẫn đơn vị chữ vào cột số lượng, trùng mã SKU và thiếu đơn giá ở một sản phẩm, khiến bảng tổng giá trị tồn kho không tính được."
        ),
        "data_intro": (
            "Bảng kiểm kê tồn kho mẫu 12 dòng tại cửa hàng Guardian Quận 3 ngày 22/03/2025:"
        ),
        "data_table": """| Ma_SKU | Nhom_SP | Ten_San_Pham | Ton_Kho | Don_Gia_Ban_VND | Han_Su_Dung |
| :--- | :--- | :--- | :--- | :---: | :--- |
| GD-101 | Chong nang | Kem chong nang Anessa | 24 | 495000 | 2026-08-15 |
| GD-102 | Sua rua mat | Sua rua mat Cerave 236ml | 35 | 330000 | 2026-11-20 |
| GD-103 | chong nang | Kem chong nang La Roche | 18 chai | 460000 | 2026-06-30 |
| GD-104 | Tay trang | Nuoc tay trang Bioderma | 42 | 385000 | 2026-09-10 |
| GD-104 | Tay trang | Nuoc tay trang Bioderma | 42 | 385000 | 2026-09-10 |
| GD-105 | Sua rua mat | Sua rua mat Simple | 50 | 145000 | 2026-12-01 |
| GD-106 | Tay trang | Nuoc tay trang Garnier | 28 |  | 2026-07-25 |
| GD-107 | Duong am | Kem duong am Neutrogena | 15 | 310000 | 2026-10-12 |
| GD-108 | sua rua mat | Sua rua mat Cetaphil | 30 | 290000 | 2027-01-15 |
| GD-109 | Duong am | Gel duong am Clinique | 12 | 520000 | 2026-05-18 |
| GD-109 | Duong am | Gel duong am Clinique | 12 | 520000 | 2026-05-18 |
| GD-110 | Chong nang | Kem chong nang Skin1004 | 22 | 320000 | 2026-09-30 |""",
        "tasks": [
            "Đưa bảng dữ liệu vào sheet `01_Raw_Data` trên Google Sheets, xác định chuẩn kiểu dữ liệu cho 6 cột và giải thích vì sao ô `18 chai` ở `GD-103` gây lỗi `#VALUE!` khi nhân tính giá trị tồn kho.",
            "Tạo sheet `02_Clean_Data` để thực hiện làm sạch: dùng `Remove duplicates` xóa dòng trùng lặp, dùng `Find and replace` chuẩn hóa cột `Nhom_SP` về đúng 4 nhóm chuẩn (`Chong nang`, `Sua rua mat`, `Tay trang`, `Duong am`), tách chữ ` chai` ra khỏi ô `18 chai` để đưa về số nguyên `18`, và định dạng cột `Han_Su_Dung` về chuẩn `YYYY-MM-DD`.",
            "Thêm cột `Gia_Tri_Ton_VND` (`=D2*E2`), sắp xếp bảng theo `Han_Su_Dung` tăng dần (hàng gần hạn lên đầu) bằng `Sort range` và lập bảng đối chiếu kết quả trước - sau làm sạch (ghi rõ cách xử lý dòng `GD-106` thiếu `Don_Gia_Ban_VND`)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data` và `02_Clean_Data`).\n"
            "- **Cấu trúc báo cáo:** (1) Đánh giá kiểu dữ liệu và nguyên nhân lỗi `#VALUE!`; (2) Chi tiết các thao tác làm sạch đã thực hiện; (3) Kết quả sắp xếp theo hạn sử dụng và tổng giá trị tồn kho kiểm chứng."
        ),
        "rubric": [
            {
                "name": "Phân tích kiểu dữ liệu và nguyên nhân lỗi tính toán",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Gán đúng kiểu dữ liệu cho 6 cột (`Ma_SKU`, `Nhom_SP`, `Ten_San_Pham`: Text; `Ton_Kho`: Number; `Don_Gia_Ban_VND`: Currency/Number; `Han_Su_Dung`: Date) (1.5 điểm).",
                    "Giải thích đúng bản chất ô `18 chai` bị Google Sheets hiểu là chuỗi văn bản (Text) nên phép nhân `=D4*E4` trả về `#VALUE!` hoặc bị hàm `=SUM()` bỏ qua (1.0 điểm)."
                ],
            },
            {
                "name": "Xử lý chính xác các lỗi dữ liệu cơ bản trên Google Sheets",
                "percent": 40,
                "points": 4.0,
                "details": [
                    "Loại bỏ chính xác 2 bản ghi trùng lặp (`GD-104` và `GD-109`), giữ lại đúng 10 SKU duy nhất (1.5 điểm).",
                    "Chuẩn hóa đủ 4 nhãn cột `Nhom_SP` (`chong nang` -> `Chong nang`, `sua rua mat` -> `Sua rua mat`) và chuyển `18 chai` thành số `18` (1.5 điểm).",
                    "Phát hiện ô trống `Don_Gia_Ban_VND` ở `GD-106` và nêu quy trình xử lý đúng (gắn cờ chờ đối chiếu bảng giá niêm yết, không điền số ước đoán) (1.0 điểm)."
                ],
            },
            {
                "name": "Tính toán tồn kho và sắp xếp theo hạn sử dụng",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Áp dụng đúng công thức `=D2*E2` và `=SUM()` tính tổng giá trị tồn của 9 mã đầy đủ giá đạt 76.290.000 VND (tổng 248 sản phẩm có giá, cộng 28 sản phẩm `GD-106` chờ cập nhật giá) (1.5 điểm).",
                    "Sắp xếp chính xác theo `Han_Su_Dung` tăng dần, chỉ ra `GD-109` (`2026-05-18`) và `GD-103` (`2026-06-30`) là 2 mã gần hạn nhất cần ưu tiên đẩy bán (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, mạch lạc, đúng thuật ngữ (0.5 điểm).",
                    "Link Google Sheets truy cập được, đủ 2 sheet rõ ràng (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M2 ====================
    {
        "level": "M2",
        "bt": "BT1",
        "time_min": 45,
        "title": "Kiểm toán 5 nhóm lỗi dữ liệu và phát hiện ngoại lệ bằng Conditional Formatting tại Biti's Hunter",
        "context": (
            "Biti's Hunter phân phối các dòng giày thể thao qua hệ thống cửa hàng tiếp thị, đại lý và sàn thương mại điện tử. "
            "Sau đợt khuyến mãi đầu năm, bộ phận phân tích nhận được bảng tổng hợp 14 giao dịch đại lý nhưng phát hiện doanh thu trung bình tăng vọt bất thường dù sản lượng bán thực tế không đổi."
        ),
        "situation": (
            "Bạn là Chuyên viên kiểm soát dữ liệu tập sự tại Biti's Hunter. Trưởng nhóm yêu cầu bạn kiểm toán toàn bộ 5 nhóm lỗi cơ bản trong bảng dữ liệu, đặc biệt sử dụng **Filter** và **Conditional Formatting** để khoanh vùng các giá trị ngoại lệ (Outlier) và đánh giá mức độ sai lệch tài chính nếu không làm sạch trước khi báo cáo."
        ),
        "data_intro": (
            "Bảng 14 bản ghi giao dịch giày Biti's Hunter từ nhóm đại lý miền Nam trong tuần 3 tháng 03/2025:"
        ),
        "data_table": """| Ma_HD | Khu_Vuc | Dong_San_Pham | So_Doi | Don_Gia_VND | Chiet_Khau_Pct | Ghi_Chu |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| BH-301 | TP.HCM | Hunter X | 5 | 950000 | 10% | Dai ly cap 1 |
| BH-302 | TP.HCM | Hunter Street | 4 | 750000 | 10% | Dai ly cap 1 |
| BH-303 | Binh Duong | Hunter X | 6 | 9500000 | 10% | Nghi ngo go thua so 0 |
| BH-304 | Dong Nai | hunter street | 3 | 750000 | 5% | Dai ly cap 2 |
| BH-305 | TP.HCM | Hunter Core | 5 | 680000 | 10% | Dai ly cap 1 |
| BH-305 | TP.HCM | Hunter Core | 5 | 680000 | 10% | Dai ly cap 1 |
| BH-306 | Can Tho | Hunter X | -2 | 950000 | 5% | Loi nhap so am |
| BH-307 | Binh Duong | Hunter Core | 4 | 680.000 d | 5% | Dai ly cap 2 |
| BH-308 | TP.HCM | Hunter Street |  | 750000 | 10% | Thieu so luong |
| BH-309 | Dong Nai | Hunter X | 5 | 950000 | 10% | Dai ly cap 1 |
| BH-310 | Can Tho | Hunter Core | 6 | 680000 | 150% | Loi chiet khau > 100% |
| BH-311 | TP.HCM | Hunter X | 4 | 950000 | 10% | Dai ly cap 1 |
| BH-312 | Binh Duong | HUNTER X | 3 | 950000 | 5% | Dai ly cap 2 |
| BH-313 | Dong Nai | Hunter Street | 5 | 750000 | 10% | Dai ly cap 1 |""",
        "tasks": [
            "Sao chép bảng vào sheet `01_Raw_Data` trên Google Sheets và thiết lập bộ quy tắc **Conditional Formatting** để tự động tô màu cảnh báo 4 tình huống lỗi: ô trống (`Is empty`), `So_Doi <= 0`, `Don_Gia_VND > 2000000`, và `Chiet_Khau_Pct > 50%`.",
            "Lập bảng kiểm toán phân loại toàn bộ lỗi phát hiện được vào đủ **5 nhóm lỗi cơ bản** (thiếu dữ liệu, trùng lặp, sai kiểu dữ liệu, ngoại lệ/outlier, không đồng nhất chữ viết) và định lượng mức sai lệch doanh thu mà riêng 2 lỗi ngoại lệ (`BH-303` và `BH-310`) gây ra.",
            "Tạo sheet `02_Clean_Data`, xử lý các lỗi chắc chắn (xóa trùng `BH-305`, chuẩn hóa `Dong_San_Pham`, sửa kiểu dữ liệu `BH-307`) và đề xuất quy tắc xử lý minh bạch cho 3 bản ghi bất thường (`BH-303`, `BH-306`, `BH-310`) cùng dòng thiếu dữ liệu (`BH-308`)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo kiểm toán Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data` có Conditional Formatting và `02_Clean_Data`).\n"
            "- **Cấu trúc báo cáo:** (1) Bảng kiểm toán đủ 5 nhóm lỗi; (2) Định lượng tác động sai lệch doanh thu của lỗi ngoại lệ và trùng lặp; (3) Quy tắc xử lý bản ghi bất thường và kết quả trên `02_Clean_Data`."
        ),
        "rubric": [
            {
                "name": "Thiết lập Conditional Formatting khoanh vùng lỗi chính xác",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Cài đặt đủ 4 quy tắc Conditional Formatting trên `01_Raw_Data` làm nổi bật đúng ô trống (`BH-308`), số âm (`BH-306`: `-2`), đơn giá bất thường (`BH-303`: `9500000`), và chiết khấu vô lý (`BH-310`: `150%`) (1.5 điểm).",
                    "Áp dụng thêm bộ lọc `Filter` kiểm chứng số nhãn trùng ý nghĩa ở cột `Dong_San_Pham` (1.0 điểm)."
                ],
            },
            {
                "name": "Phân loại đủ 5 nhóm lỗi và định lượng tác động tài chính",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Phân loại chính xác 100% các mã lỗi vào đúng 5 nhóm: Thiếu (`BH-308`), Trùng (`BH-305`), Sai kiểu (`BH-307`), Ngoại lệ (`BH-303`, `BH-306`, `BH-310`), Không đồng nhất (`BH-304`, `BH-312`) (2.0 điểm).",
                    "Tính rõ sai lệch: riêng lỗi gõ thừa số 0 tại `BH-303` (`6 * 9.500.000 * 0,9 = 51.300.000` thay vì `5.130.000`) đã thổi phồng doanh thu thêm 46.170.000 VND; lỗi `150%` tại `BH-310` tạo ra doanh thu âm `-2.040.000` VND (1.5 điểm)."
                ],
            },
            {
                "name": "Xử lý sạch dữ liệu và biện luận phương án cho ca ngoại lệ",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Hoàn thành làm sạch chuẩn trên `02_Clean_Data` (công thức doanh thu sau chiết khấu `=D2*E2*(1-F2)` hoạt động đúng) (1.5 điểm).",
                    "Đưa ra quy trình xử lý ngoại lệ chuyên nghiệp: tách/gắn cờ xác minh chứng từ gốc với đại lý trước khi sửa `9.500.000 -> 950.000` hay `150% -> 15%`, không âm thầm xóa hay sửa tùy tiện (1.5 điểm)."
                ],
            },
            {
                "name": "Quy chuẩn báo cáo và liên kết Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, phân tích sắc nét, văn phong học thuật (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, giữ nguyên quy tắc Conditional Formatting (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M2",
        "bt": "BT2",
        "time_min": 40,
        "title": "Phân tích lỗi chất lượng dữ liệu bảo hành thiết bị bằng Filter và Conditional Formatting tại Thế Giới Di Động",
        "context": (
            "Thế Giới Di Động tiếp nhận hàng chục nghìn lượt kiểm tra và bảo hành điện thoại, laptop mỗi tháng tại các trung tâm dịch vụ trên toàn quốc. "
            "Dữ liệu thời gian xử lý bảo hành (ngày) và chi phí linh kiện là căn cứ quan trọng để đánh giá chất lượng phục vụ sau bán hàng."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dịch vụ sau bán hàng tại Thế Giới Di Động. Bảng ghi nhận 13 phiếu bảo hành tuần đầu tháng 03/2025 đang cho kết quả thời gian xử lý trung bình là 19,5 ngày — cao bất thường so với cam kết 5 ngày. Bạn cần dùng các công cụ kiểm soát lỗi cơ bản trên Google Sheets để chứng minh sai lệch đến từ dữ liệu bẩn."
        ),
        "data_intro": (
            "Bảng 13 phiếu bảo hành mẫu xuất từ hệ thống tiếp nhận chi nhánh khu vực Miền Trung:"
        ),
        "data_table": """| Ma_Phieu | Loai_Thiet_Bi | Hang_SX | So_Ngay_Xu_Ly | Chi_Phi_Linh_Kien_VND | Trang_Thai_BH |
| :--- | :--- | :--- | :---: | :--- | :--- |
| TGD-01 | Dien thoai | Samsung | 3 | 0 | Hoan tat |
| TGD-02 | Laptop | Asus | 5 | 1200000 | Hoan tat |
| TGD-03 | Dien thoai | apple | 4 | 0 | Hoan tat |
| TGD-04 | Dien thoai | Samsung | 180 | 450000 | Hoan tat |
| TGD-05 | Laptop | Dell | 6 | 1.850.000 VND | Hoan tat |
| TGD-06 | May tinh bang | Apple | 4 | 0 | Hoan tat |
| TGD-06 | May tinh bang | Apple | 4 | 0 | Hoan tat |
| TGD-07 | Dien thoai | Xiaomi | -3 | 320000 | Hoan tat |
| TGD-08 | Laptop | asus |  | 950000 | Dang xu ly |
| TGD-09 | Dien thoai | Apple | 5 | 0 | Hoan tat |
| TGD-10 | Dien thoai | SAMSUNG | 4 | 600000 | Hoan tat |
| TGD-11 | Laptop | Dell | 7 | 0 | Hoan tat |
| TGD-12 | May tinh bang | Samsung | 5 | 250000 | hoan tat |""",
        "tasks": [
            "Đưa bảng vào sheet `01_Raw_Data` trên Google Sheets, cài đặt **Conditional Formatting** đánh dấu các ô bất thường (`So_Ngay_Xu_Ly <= 0`, `So_Ngay_Xu_Ly > 30`, ô trống `Is empty`) và dùng `Filter` để liệt kê toàn bộ lỗi thuộc 5 nhóm lỗi cơ bản.",
            "Tính `=AVERAGE(D2:D14)` trên bảng thô và so sánh với giá trị trung bình sau khi làm sạch trên sheet `02_Clean_Data` (đã loại trùng `TGD-06`, chuẩn hóa `Hang_SX` và `Trang_Thai_BH`, sửa kiểu dữ liệu `TGD-05`, và tách/xử lý 2 giá trị ngoại lệ `TGD-04 = 180`, `TGD-07 = -3`).",
            "Đánh giá tác động của từng nhóm lỗi đến uy tín báo cáo dịch vụ bảo hành và đề xuất 2 quy tắc kiểm soát nhập liệu (`Data Validation`) nên bật ngay trên bảng tiếp nhận."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) kèm đường dẫn Google Sheets (chế độ xem, gồm `01_Raw_Data` và `02_Clean_Data`).\n"
            "- **Cấu trúc 3 phần:** (1) Bảng kiểm kê 5 nhóm lỗi bằng Filter & Conditional Formatting; (2) So sánh chỉ số trung bình `So_Ngay_Xu_Ly` và tổng `Chi_Phi_Linh_Kien_VND` trước - sau làm sạch; (3) Đánh giá tác động và đề xuất quy tắc phòng ngừa lỗi."
        ),
        "rubric": [
            {
                "name": "Phát hiện đủ 5 nhóm lỗi bằng Filter và Conditional Formatting",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Cài đặt đúng Conditional Formatting trên `01_Raw_Data` tô sáng `TGD-04` (`180`), `TGD-07` (`-3`) và ô trống `TGD-08` (1.5 điểm).",
                    "Liệt kê đủ 5 nhóm lỗi: Trùng (`TGD-06`), Thiếu (`TGD-08`), Sai kiểu (`1.850.000 VND` ở `TGD-05`), Ngoại lệ (`TGD-04`, `TGD-07`), Không đồng nhất (`apple`, `asus`, `SAMSUNG`, `hoan tat`) (1.5 điểm)."
                ],
            },
            {
                "name": "So sánh định lượng trước và sau làm sạch trên Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Tính chính xác `=AVERAGE()` cột `So_Ngay_Xu_Ly` trên dữ liệu thô (12 ô có số -> 225/12 = 18,75 ngày) so với dữ liệu sạch hợp lệ (9 phiếu hoàn tất bình thường không tính trùng và ngoại lệ -> 43/9 = 4,78 ngày, hoàn toàn đạt cam kết <= 5 ngày) (2.0 điểm).",
                    "Tính đúng tổng chi phí linh kiện sạch sau khi sửa `TGD-05` từ text sang số `1850000` (1.5 điểm)."
                ],
            },
            {
                "name": "Phân tích tác động quản trị và đề xuất Data Validation",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Chứng minh rõ 1 bản ghi ngoại lệ duy nhất (`180` ngày) có thể làm méo lệch gấp gần 4 lần chỉ số trung bình toàn chi nhánh (1.5 điểm).",
                    "Đề xuất 2 quy tắc Data Validation cụ thể (danh sách thả xuống cho `Hang_SX`/`Trang_Thai_BH`, ràng buộc số nguyên `Between 1 and 30` cho `So_Ngay_Xu_Ly`) (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và liên kết Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Đúng dung lượng 450 - 600 từ, diễn đạt khoa học (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, công thức `=AVERAGE()` và `=SUM()` hiển thị minh bạch (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M2",
        "bt": "BT3",
        "time_min": 45,
        "title": "Kiểm toán dữ liệu thành viên và phát hiện bất thường điểm tích lũy tại Con Cưng",
        "context": (
            "Con Cưng là chuỗi bán lẻ mẹ và bé lớn nhất Việt Nam với hơn 700 cửa hàng và hệ thống khách hàng thành viên tích điểm đổi quà. "
            "Độ chính xác của bảng dữ liệu thành viên giúp bộ phận CRM phân hạng khách hàng (Bạc, Vàng, Kim Cương) đúng đối tượng để tránh thất thoát chi phí ưu đãi."
        ),
        "situation": (
            "Bạn là Chuyên viên kiểm soát chất lượng dữ liệu CRM tại Con Cưng. Trước kỳ xét hạng thành viên quý 2/2025, bảng mẫu 14 khách hàng khu vực Đồng Nai xuất hiện nhiều điểm tích lũy bất thường, sai chuẩn hạng và trùng mã khách hàng. Bạn cần kiểm toán và làm sạch bảng dữ liệu trên Google Sheets."
        ),
        "data_intro": (
            "Bảng 14 bản ghi khách hàng thành viên mẫu trích từ hệ thống CRM cửa hàng Con Cưng:"
        ),
        "data_table": """| Ma_KH | Nhom_San_Pham_Chinh | So_Don_Quy_1 | Tong_Chi_Tieu_VND | Diem_Tich_Luy | Hang_Hien_Tai |
| :--- | :--- | :---: | :--- | :---: | :--- |
| CC-501 | Sua bot | 6 | 4800000 | 480 | Vang |
| CC-502 | Ta bim | 8 | 3200000 | 320 | Bac |
| CC-503 | sua bot | 5 | 4.100.000 d | 410 | Vang |
| CC-504 | Thoi trang be | 4 | 1600000 | 160 | Bac |
| CC-504 | Thoi trang be | 4 | 1600000 | 160 | Bac |
| CC-505 | Sua bot | 12 | 9600000 | 9600 | Kim Cuong |
| CC-506 | Ta bim | 3 | 1200000 | -120 | Bac |
| CC-507 | Do choi | 2 |  | 90 | Bac |
| CC-508 | Sua bot | 9 | 7200000 | 720 | Kim cuong |
| CC-509 | TA BIM | 7 | 2800000 | 280 | Bac |
| CC-510 | Thoi trang be | 0 | 500000 | 50 | Bac |
| CC-511 | Sua bot | 6 | 4500000 | 450 | Vang |
| CC-512 | Ta bim | 5 | 2100000 | 210 | bac |
| CC-513 | Do choi | 4 | 1900000 | 190 | Bac |""",
        "tasks": [
            "Đưa bảng vào sheet `01_Raw_Data`, thiết lập **Conditional Formatting** phát hiện ô trống, `Diem_Tich_Luy < 0`, `So_Don_Quy_1 = 0`, và kiểm tra quy luật tích điểm (`1 điểm = 10.000 VND`) bằng cột phụ `Diem_Kiem_Tra` (`=D2/10000`) để phát hiện bản ghi ngoại lệ về điểm.",
            "Phân loại toàn bộ lỗi phát hiện được theo đủ **5 nhóm lỗi cơ bản** và giải thích tác động kinh doanh nếu để lọt lỗi `CC-505` (điểm gấp 10 lần thực tế) và `CC-510` (0 đơn nhưng có chi tiêu 500.000 VND).",
            "Hoàn thiện sheet `02_Clean_Data` (khử trùng `CC-504`, chuẩn hóa `Nhom_San_Pham_Chinh` và `Hang_Hien_Tai`, chuyển `4.100.000 d` sang số `4100000`, gắn cột `Trang_Thai_Kiem_Duyet` tách riêng các bản ghi cần xác minh `CC-505`, `CC-506`, `CC-507`, `CC-510`)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo kiểm toán Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data` và `02_Clean_Data`).\n"
            "- **Cấu trúc 3 phần:** (1) Kết quả kiểm toán 5 nhóm lỗi bằng Conditional Formatting và cột kiểm tra logic; (2) Phân tích tác động tài chính - CRM của lỗi ngoại lệ; (3) Kết quả làm sạch và phân loại trạng thái kiểm duyệt trên `02_Clean_Data`."
        ),
        "rubric": [
            {
                "name": "Ứng dụng Conditional Formatting và kiểm tra logic tích điểm",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Cài đặt đúng Conditional Formatting đánh dấu ô trống (`CC-507`), điểm âm (`CC-506`: `-120`) và `So_Don_Quy_1 = 0` (`CC-510`) (1.5 điểm).",
                    "Tạo cột phụ `=D2/10000` (hoặc `=E2-D2/10000`) phát hiện chính xác lỗi nhân 10 điểm tại `CC-505` (`9600` điểm thay vì `960` điểm) và lỗi chuỗi văn bản tại `CC-503` (1.5 điểm)."
                ],
            },
            {
                "name": "Phân loại đầy đủ 5 nhóm lỗi cơ bản và phân tích rủi ro CRM",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Xếp đúng toàn bộ bản ghi lỗi vào 5 nhóm: Trùng lặp (`CC-504`), Thiếu (`CC-507`), Sai kiểu (`CC-503`), Ngoại lệ/Mâu thuẫn logic (`CC-505`, `CC-506`, `CC-510`), Không đồng nhất (`sua bot`, `TA BIM`, `Kim cuong`, `bac`) (2.0 điểm).",
                    "Chỉ rõ rủi ro thất thoát ngân sách quà tặng/voucher hạng Kim Cương nếu không chặn lỗi `CC-505` và lỗi mất quyền lợi khách hàng nếu giữ điểm âm `CC-506` (1.5 điểm)."
                ],
            },
            {
                "name": "Làm sạch bảng và thiết lập cột kiểm duyệt trên 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Loại đúng 1 bản ghi trùng `CC-504` (còn 13 khách hàng duy nhất), chuẩn hóa 100% nhãn `Nhom_San_Pham_Chinh` và `Hang_Hien_Tai`, chuyển `4100000` thành số (1.5 điểm).",
                    "Thiết lập cột `Trang_Thai_Kiem_Duyet` đánh dấu minh bạch `Hop le` vs `Can xac minh` cho 4 bản ghi bất thường (1.0 điểm)."
                ],
            },
            {
                "name": "Quy chuẩn báo cáo và bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Đạt 450 - 600 từ, lập luận rõ ràng, chuyên nghiệp (0.5 điểm).",
                    "Link Google Sheets truy cập hợp lệ, đủ 2 sheet có định dạng chuẩn (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M3 ====================
    {
        "level": "M3",
        "bt": "BT1",
        "time_min": 50,
        "title": "Tái cấu trúc bảng báo cáo vi phạm nguyên tắc Tidy Data và thiết lập Data Validation tại Routine",
        "context": (
            "Routine là thương hiệu thời trang nam nữ hiện đại tại Việt Nam với hơn 30 cửa hàng tại các trung tâm thương mại lớn. "
            "Các cửa hàng trưởng hiện gửi báo cáo doanh thu tuần dưới dạng bảng trình bày đẹp mắt để in ấn (gộp ô tiêu đề, chèn dòng tổng phụ từng nhóm hàng xen giữa dữ liệu), khiến bộ phận phân tích không thể lọc hay tính toán tự động trên Google Sheets."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Dữ liệu tại Routine. Phòng Kinh doanh gửi cho bạn bảng báo cáo tuần từ cửa hàng Vincom Bà Triệu đang vi phạm nghiêm trọng nguyên tắc bảng chuẩn (Tidy Data) đồng thời chứa nhiều lỗi nhập liệu cơ bản. Bạn phải tái cấu trúc thành bảng chuẩn, làm sạch triệt để và cài đặt bộ khóa chống lỗi."
        ),
        "data_intro": (
            "Bảng báo cáo tuần dạng phi chuẩn (có dòng phân nhóm xen kẽ, dòng tổng phụ, thiếu giá trị lặp lại và lỗi dữ liệu) của cửa hàng Routine Vincom Bà Triệu:"
        ),
        "data_table": """| Nhom_Hoac_Ma | Ten_SP_Hoac_Muc | Size | So_Luong | Don_Gia_VND | Kenh_Ban |
| :--- | :--- | :---: | :---: | :--- | :--- |
| NHOM: AO SO MI |  |  |  |  |  |
| RT-01 | So mi Linen trang | L | 4 | 520000 | Tai quay |
| RT-02 | So mi Oxford xanh | M | 3 | 490.000 d | tai quay |
| RT-02 | So mi Oxford xanh | M | 3 | 490.000 d | tai quay |
| RT-03 | So mi Cuban den | XL | 2 | 550000 | Zalo OA |
| TONG AO SO MI |  |  | 12 |  |  |
| NHOM: QUAN AU |  |  |  |  |  |
| RT-04 | Quan au Slimfit xam | 31 | 5 | 620000 | Tai quay |
| RT-05 | Quan au Relaxed den | 32 | -1 | 650000 | Zalo OA |
| RT-06 | Quan au Sidetab be | 30 | 3 | 680000 | zalo oa |
| RT-07 | Quan au Slimfit navy | 31 |  | 620000 | Tai quay |
| TONG QUAN AU |  |  | 7 |  |  |""",
        "tasks": [
            "Phân tích ít nhất **4 vi phạm nguyên tắc bảng chuẩn (Tidy Data)** trong bảng dữ liệu gốc (dòng tiêu đề nhóm xen giữa bản ghi, dòng tổng phụ `TONG AO SO MI`/`TONG QUAN AU` làm nhân đôi giá trị khi cộng, cột đầu trộn 2 thuộc tính `Nhom_Hang` và `Ma_SP`, dữ liệu sai kiểu).",
            "Tái cấu trúc bảng từ sheet `01_Raw_Data` sang sheet `02_Clean_Data` theo đúng chuẩn bảng phân tích: tách riêng 1 cột `Nhom_Hang` (`Ao so mi`, `Quan au`) điền đầy đủ cho từng bản ghi, xóa bỏ các dòng tiêu đề nhóm và dòng tổng phụ xen kẽ, giữ đúng 1 dòng Header duy nhất.",
            "Xử lý toàn bộ lỗi cơ bản trên `02_Clean_Data` (dùng `Remove duplicates` xóa trùng `RT-02`, chuẩn hóa `Kenh_Ban` về `Tai quay` / `Zalo OA`, chuyển `490.000 d` về số `490000`, gắn cột `Ghi_Chu_QA` xử lý ngoại lệ `RT-05 = -1` và ô trống `RT-07`), thêm cột `Doanh_Thu_VND` (`=E2*F2`).",
            "Thiết lập **Data Validation** (danh sách thả xuống cho `Nhom_Hang`, `Kenh_Ban`; ràng buộc số nguyên `> 0` cho `So_Luong` và `>= 100000` cho `Don_Gia_VND`) kết hợp **Conditional Formatting** trên sheet `02_Clean_Data` để ngăn lỗi tái diễn ở các tuần sau."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**600 - 800 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data` và `02_Clean_Data` đã cài Data Validation và Conditional Formatting).\n"
            "- **Cấu trúc 4 mục:** (1) Chẩn đoán 4 vi phạm nguyên tắc Tidy Data; (2) Thiết kế bảng chuẩn mới và nhật ký tái cấu trúc; (3) Kết quả làm sạch và đối chiếu doanh thu; (4) Bộ quy tắc Data Validation & Conditional Formatting phòng ngừa lỗi."
        ),
        "rubric": [
            {
                "name": "Chẩn đoán chính xác các vi phạm nguyên tắc bảng chuẩn Tidy Data",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Chỉ ra đủ 4 lỗi cấu trúc cốt lõi: chèn dòng tiêu đề nhóm (`NHOM:...`), chèn dòng tổng phụ (`TONG...`) gây cộng đúp, trộn 2 thuộc tính vào chung cột 1, và lẫn đơn vị text trong cột giá (1.5 điểm).",
                    "Giải thích rõ tác hại khi chạy `Sort`, `Filter` hoặc `=SUM()` trên bảng phi chuẩn (0.5 điểm)."
                ],
            },
            {
                "name": "Tái cấu trúc bảng chuẩn Tidy Data trên 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thiết kế đúng 1 dòng Header sạch gồm các cột độc lập (`Ma_SP`, `Nhom_Hang`, `Ten_SP`, `Size`, `So_Luong`, `Don_Gia_VND`, `Kenh_Ban`, `Doanh_Thu_VND`, `Ghi_Chu_QA`) (1.5 điểm).",
                    "Xóa sạch 4 dòng rác cấu trúc (`NHOM:...`, `TONG...`), đảm bảo mỗi dòng là đúng 1 bản ghi sản phẩm hoàn chỉnh (1.0 điểm)."
                ],
            },
            {
                "name": "Làm sạch toàn diện 5 nhóm lỗi và kiểm chứng tính toán",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Loại bỏ đúng dòng trùng `RT-02` (còn 7 bản ghi duy nhất `RT-01`..`RT-07`), chuẩn hóa `Kenh_Ban` còn đúng 2 giá trị (`Tai quay`, `Zalo OA`), chuyển `490000` thành số nguyên (1.5 điểm).",
                    "Phát hiện và tách minh bạch 2 bản ghi cần xác minh (`RT-05` có `So_Luong = -1` có thể là hàng trả lại bị nhập chung bảng bán; `RT-07` thiếu số lượng), tính chính xác tổng doanh thu 5 bản ghi hợp lệ (`9.790.000 VND`) bằng công thức `=E2*F2` và `=SUM()` (1.5 điểm)."
                ],
            },
            {
                "name": "Cài đặt Data Validation, Conditional Formatting và chuẩn báo cáo",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Cài đặt thực tế trên `02_Clean_Data` đầy đủ 4 quy tắc Data Validation (`Dropdown` cho `Nhom_Hang`, `Kenh_Ban`; `Number > 0` cho `So_Luong`; `Number >= 100000` cho `Don_Gia_VND`) và Conditional Formatting cảnh báo ô trống/bất thường (2.0 điểm).",
                    "Báo cáo đạt 600 - 800 từ, bố cục rõ ràng, link Google Sheets truy cập tốt (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M3",
        "bt": "BT2",
        "time_min": 50,
        "title": "Tái cấu trúc dữ liệu xuất kho thuốc kê đơn và chuẩn hóa kiểm soát lỗi tại FPT Long Châu",
        "context": (
            "FPT Long Châu vận hành hơn 1.800 nhà thuốc trên toàn quốc với yêu cầu cực kỳ nghiêm ngặt về độ chính xác dữ liệu thuốc, số lượng hộp, nhóm điều trị và hạn dùng. "
            "Một số nhà thuốc mới khai trương vẫn tổng hợp báo cáo nhóm thuốc bán chạy cuối ngày bằng cách chèn dòng tiêu đề nhóm và gõ tay đơn vị tính dẫn đến sai lệch khi tổng hợp toàn cụm."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích vận hành chuỗi tại FPT Long Châu. Bảng tổng hợp bán hàng ngày 25/03/2025 của một nhà thuốc tại Cần Thơ đang có dòng tổng phụ xen giữa, trùng mã thuốc, thiếu số lượng và ngoại lệ giá bán. Bạn cần tái cấu trúc bảng chuẩn, làm sạch và khóa quy tắc nhập liệu trên Google Sheets."
        ),
        "data_intro": (
            "Bảng dữ liệu bán hàng phi chuẩn trích từ tệp gửi tay của nhà thuốc FPT Long Châu chi nhánh Ninh Kiều:"
        ),
        "data_table": """| Ma_Hoac_Nhom | Ten_San_Pham | Don_Vi | So_Luong_Ban | Don_Gia_VND | Loai_Khach |
| :--- | :--- | :---: | :---: | :--- | :--- |
| --- NHOM TIM MACH --- |  |  |  |  |  |
| LC-101 | Amlodipine 5mg | Hop | 18 | 45000 | Co don |
| LC-102 | Losartan 50mg | hop | 14 | 62.000 VND | Co don |
| LC-102 | Losartan 50mg | hop | 14 | 62.000 VND | Co don |
| LC-103 | Atorvastatin 20mg | Hop | 12 | 850000 | Co don |
| CONG NHOM TIM MACH |  |  | 58 |  |  |
| --- NHOM VITAMIN --- |  |  |  |  |  |
| LC-201 | Vitamin C 500mg | Chai | 25 | 95000 | Tu mua |
| LC-202 | Omega 3 Fish Oil | chai | 16 | 320000 | tu mua |
| LC-203 | Kem Zinc 15mg | Hop |  | 110000 | Tu mua |
| LC-204 | Canxi D3 | Chai | -4 | 215000 | Tu mua |
| CONG NHOM VITAMIN |  |  | 37 |  |  |""",
        "tasks": [
            "Phân tích đầy đủ các vi phạm chuẩn tổ chức bảng (Tidy Data) và kiểm kê đủ **5 nhóm lỗi cơ bản** xuất hiện trong bảng gốc trên sheet `01_Raw_Data`.",
            "Tái cấu trúc sang sheet `02_Clean_Data` thành bảng chuẩn 1 dòng Header gồm các cột `Ma_Thuoc`, `Nhom_Dieu_Tri`, `Ten_San_Pham`, `Don_Vi`, `So_Luong_Ban`, `Don_Gia_VND`, `Loai_Khach`, loại bỏ hoàn toàn 4 dòng phân nhóm và cộng nhóm xen kẽ.",
            "Thực hiện làm sạch toàn diện trên `02_Clean_Data` (xóa trùng `LC-102`, chuẩn hóa `Don_Vi` thành `Hop`/`Chai`, `Loai_Khach` thành `Co don`/`Tu mua`, chuyển `62.000 VND` sang số `62000`, khoanh vùng và ghi chú xử lý ngoại lệ `LC-103 = 850000`, số âm `LC-204 = -4` và ô trống `LC-203`), tính cột `Doanh_Thu_VND` (`=E2*F2`).",
            "Thiết lập **Data Validation** cho 5 trường dữ liệu (`Nhom_Dieu_Tri`, `Don_Vi`, `Loai_Khach` dạng Dropdown; `So_Luong_Ban > 0`; `Don_Gia_VND` trong khoảng hợp lý) cùng **Conditional Formatting** cảnh báo ô trống và đơn giá cao bất thường (`> 500000`)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**600 - 800 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data` và `02_Clean_Data`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân tích vi phạm Tidy Data & 5 nhóm lỗi cơ bản; (2) Quy trình tái cấu trúc bảng chuẩn; (3) Kết quả làm sạch và đối chiếu tổng kiểm soát; (4) Đặc tả bộ khóa Data Validation và Conditional Formatting."
        ),
        "rubric": [
            {
                "name": "Phân tích vi phạm cấu trúc bảng và kiểm kê đủ 5 nhóm lỗi",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Nhận diện đúng 4 dòng phá vỡ cấu trúc bảng (`--- NHOM... ---`, `CONG NHOM...`) và lỗi ghép 2 thuộc tính vào cột 1 (1.0 điểm).",
                    "Kiểm kê đủ 5 nhóm lỗi: Trùng (`LC-102`), Thiếu (`LC-203`), Sai kiểu (`62.000 VND` ở `LC-102`), Ngoại lệ (`LC-103` giá 850.000 nghi gõ thừa số 0 so với 85.000; `LC-204` số lượng `-4`), Không đồng nhất (`hop`, `chai`, `tu mua`) (1.0 điểm)."
                ],
            },
            {
                "name": "Tái cấu trúc bảng chuẩn Tidy Data trên Google Sheets",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Sheet `02_Clean_Data` có đúng 1 dòng Header chuẩn, tách rõ cột `Nhom_Dieu_Tri` (`Tim mach`, `Vitamin`), xóa sạch các dòng tiêu đề và cộng nhóm xen kẽ (1.5 điểm).",
                    "Giữ nguyên vẹn `01_Raw_Data` phục vụ truy vết kiểm toán (1.0 điểm)."
                ],
            },
            {
                "name": "Làm sạch dữ liệu và đối chiếu tổng kiểm soát",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Khử trùng `LC-102` còn đúng 7 bản ghi thuốc duy nhất, chuẩn hóa 100% nhãn chữ và định dạng số `62000` (1.5 điểm).",
                    "Tính chính xác cột `Doanh_Thu_VND` (`=E2*F2`) cho các dòng hợp lệ (4 dòng sạch hoàn toàn đạt 9.173.000 VND) và gắn cờ tách riêng 3 bản ghi bất thường (`LC-103`, `LC-203`, `LC-204`) chờ đối chiếu POS dược phẩm (1.5 điểm)."
                ],
            },
            {
                "name": "Cài đặt Data Validation, Conditional Formatting và chất lượng báo cáo",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Cài đặt thực tế đủ 5 quy tắc Data Validation và Conditional Formatting cảnh báo lỗi trực quan trên `02_Clean_Data` (2.0 điểm).",
                    "Báo cáo 600 - 800 từ, văn phong học thuật trung tính, link Google Sheets mở xem tốt (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M3",
        "bt": "BT3",
        "time_min": 55,
        "title": "Chuẩn hóa bảng doanh số phát hành sách đa nhóm và khóa quy tắc nhập liệu tại Fahasa",
        "context": (
            "Fahasa sở hữu hơn 120 nhà sách toàn quốc kết hợp sàn thương mại điện tử Fahasa.com với danh mục hàng trăm nghìn đầu sách và văn phòng phẩm. "
            "Vào mùa tựu trường và hội sách tháng 3, các nhà sách gửi bảng tổng hợp bán nhanh theo nhiều mẫu trình bày khác nhau làm chậm tiến độ điều chuyển sách bổ sung."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dữ liệu ngành hàng tại Fahasa. Bảng báo cáo doanh số hội sách tháng 3 tại Nhà sách Nguyễn Huệ đang trộn dòng phân nhóm thể loại, dòng tổng phụ, lẫn định dạng chữ vào giá bìa và chứa lỗi trùng lặp, số âm, ô trống. Bạn cần tái cấu trúc bảng chuẩn, làm sạch và cài bộ phòng ngừa lỗi trên Google Sheets."
        ),
        "data_intro": (
            "Bảng báo cáo doanh số hội sách dạng phi chuẩn của Nhà sách Fahasa Nguyễn Huệ:"
        ),
        "data_table": """| Ma_Hoac_The_Loai | Ten_Sach | NXB | So_Cuon | Gia_Bia_VND | Kenh_Ban |
| :--- | :--- | :--- | :---: | :--- | :--- |
| THE LOAI: KINH TE |  |  |  |  |  |
| FH-01 | Tam Ly Hoc Ve Tien | NXB Dan Tri | 45 | 189000 | Nha sach |
| FH-02 | Cha Giau Cha Ngheo | NXB Tre | 38 | 115.000 d | nha sach |
| FH-02 | Cha Giau Cha Ngheo | NXB Tre | 38 | 115.000 d | nha sach |
| FH-03 | Nha Dau Tu Thong Minh | NXB The Gioi | 15 | 3990000 | Fahasa.com |
| TONG KINH TE |  |  | 136 |  |  |
| THE LOAI: KY NANG |  |  |  |  |  |
| FH-04 | Dac Nhan Tam | NXB Tong Hop | 62 | 86000 | Nha sach |
| FH-05 | Thoi Quen Nguyen Tu | NXB The Gioi | 54 | 189000 | fahasa.com |
| FH-06 | Tu Duy Nhanh Va Cham | NXB The Gioi |  | 269000 | Fahasa.com |
| FH-07 | Nguoi Nam Cham | NXB Lao Dong | -5 | 79000 | Nha sach |
| TONG KY NANG |  |  | 111 |  |  |""",
        "tasks": [
            "Chỉ ra chi tiết **4 lỗi vi phạm cấu trúc bảng chuẩn (Tidy Data)** và lập danh mục đủ **5 nhóm lỗi cơ bản** có mặt trong bảng gốc trên sheet `01_Raw_Data`.",
            "Tái cấu trúc bảng sang sheet `02_Clean_Data` với 1 dòng Header duy nhất gồm các cột `Ma_Sach`, `The_Loai`, `Ten_Sach`, `NXB`, `So_Cuon`, `Gia_Bia_VND`, `Kenh_Ban`, xóa bỏ hoàn toàn các dòng phân nhóm và tổng phụ.",
            "Thực hiện làm sạch toàn diện trên `02_Clean_Data` (`Remove duplicates` xóa trùng `FH-02`, chuẩn hóa `Kenh_Ban` thành `Nha sach`/`Fahasa.com`, sửa `115.000 d` thành `115000`, khoanh vùng `FH-03` giá `3.990.000` nghi thừa số 0 so với `399.000`, `FH-06` ô trống và `FH-07` số âm `-5`) và tính cột `Doanh_Thu_VND` (`=E2*F2`).",
            "Cài đặt **Data Validation** (Dropdown cho `The_Loai`, `Kenh_Ban`; số nguyên `> 0` cho `So_Cuon`; số từ `20000` đến `1000000` cho `Gia_Bia_VND`) và **Conditional Formatting** tự động cảnh báo dữ liệu thiếu hoặc ngoài ngưỡng."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**600 - 800 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data` và `02_Clean_Data`).\n"
            "- **Cấu trúc 4 mục:** (1) Kiểm toán lỗi cấu trúc Tidy Data và 5 nhóm lỗi cơ bản; (2) Quá trình tái cấu trúc bảng chuẩn; (3) Kết quả làm sạch và đối chiếu doanh số; (4) Bộ quy tắc Data Validation & Conditional Formatting."
        ),
        "rubric": [
            {
                "name": "Kiểm toán lỗi cấu trúc Tidy Data và 5 nhóm lỗi cơ bản",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phát hiện đủ 4 dòng phá vỡ bảng chuẩn (`THE LOAI:...`, `TONG...`) và lỗi gộp 2 biến `The_Loai` + `Ma_Sach` vào cùng cột 1 (1.0 điểm).",
                    "Phân loại chính xác 5 nhóm lỗi: Trùng (`FH-02`), Thiếu (`FH-06`), Sai kiểu (`115.000 d` ở `FH-02`), Ngoại lệ (`FH-03 = 3990000`, `FH-07 = -5`), Không đồng nhất (`nha sach`, `fahasa.com`) (1.0 điểm)."
                ],
            },
            {
                "name": "Tái cấu trúc bảng chuẩn Tidy Data trên 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tạo đúng 1 dòng Header chuẩn gồm các trường nguyên tử, điền đủ cột `The_Loai` (`Kinh te`, `Ky nang`) cho từng dòng bản ghi (1.5 điểm).",
                    "Giữ nguyên `01_Raw_Data` làm dữ liệu gốc đối chiếu (1.0 điểm)."
                ],
            },
            {
                "name": "Thực thi làm sạch và đối chiếu doanh thu kiểm soát",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Loại đúng 1 dòng trùng `FH-02`, chuẩn hóa 100% nhãn `Kenh_Ban`, đưa `115000` về số nguyên (1.5 điểm).",
                    "Tính đúng cột `Doanh_Thu_VND` (`=E2*F2`) cho 4 đầu sách sạch hoàn toàn (`FH-01`, `FH-02`, `FH-04`, `FH-05` tổng 28.413.000 VND) và gắn cột `Trang_Thai_QA` tách rõ 3 mã bất thường (`FH-03`, `FH-06`, `FH-07`) chờ xác nhận chứng từ (1.5 điểm)."
                ],
            },
            {
                "name": "Thiết lập bộ khóa chống lỗi và quy chuẩn trình bày",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Cài đặt hoàn chỉnh Data Validation và Conditional Formatting trực tiếp trên `02_Clean_Data` (2.0 điểm).",
                    "Dung lượng 600 - 800 từ, lập luận sắc nét, link Google Sheets truy cập ổn định (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M4 ====================
    {
        "level": "M4",
        "bt": "BT1",
        "time_min": 55,
        "title": "Xây dựng quy tắc xử lý ngoại lệ và biểu mẫu nhập liệu chống lỗi giao dịch trang sức tại PNJ",
        "context": (
            "Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ) vận hành hơn 400 cửa hàng trang sức trên toàn quốc với dải giá sản phẩm rất rộng, từ trang sức bạc dưới 1 triệu đồng đến trang sức kim cương trị giá hàng trăm triệu đồng. "
            "Đặc thù giá trị đơn hàng chênh lệch lớn khiến việc phân biệt giữa 'giao dịch kim cương giá trị cao thật sự' và 'lỗi gõ thừa số 0' trở thành thách thức lớn khi làm sạch dữ liệu."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm soát Dữ liệu (Data Quality Analyst) tại PNJ. Bảng tổng hợp 14 giao dịch mẫu từ 3 cửa hàng khu vực miền Tây có nhiều bản ghi biên độ lớn, thiếu thông tin và trùng lặp bán phần (cùng mã khách, cùng ngày nhưng khác trạng thái). Nếu áp dụng quy tắc lọc ngoại lệ cứng nhắc, bạn có thể vô tình xóa nhầm đơn kim cương giá trị cao. Bạn cần xây dựng bộ quy tắc ra quyết định minh bạch."
        ),
        "data_intro": (
            "Bảng 14 bản ghi giao dịch trang sức mẫu trích từ báo cáo tuần cụm cửa hàng PNJ Miền Tây:"
        ),
        "data_table": """| Ma_GD | Cua_Hang | Dong_Trang_Suc | Trong_Luong_Chi | Gia_Tri_VND | Loai_KH | Trang_Thai |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| PNJ-01 | Can Tho 1 | Trang suc Bac | 1.2 | 950000 | Moi | Hoan tat |
| PNJ-02 | Can Tho 1 | Trang suc Bac | 1.5 | 12500000 | Moi | Hoan tat |
| PNJ-03 | Can Tho 2 | Vang 18K | 2.1 | 18500000 | Thanh vien | Hoan tat |
| PNJ-04 | Long Xuyen | Kim Cuong | 1.8 | 145000000 | VIP | Hoan tat |
| PNJ-05 | Can Tho 1 | vang 18k | 1.4 | 12.600.000 d | Thanh vien | Hoan tat |
| PNJ-06 | Can Tho 2 | Trang suc Bac | 1.0 | 820000 | Moi | Huy |
| PNJ-06 | Can Tho 2 | Trang suc Bac | 1.0 | 820000 | Moi | Hoan tat |
| PNJ-07 | Long Xuyen | Vang 18K | 2.5 | 22000000 | Thanh vien | Hoan tat |
| PNJ-07 | Long Xuyen | Vang 18K | 2.5 | 22000000 | Thanh vien | Hoan tat |
| PNJ-08 | Can Tho 1 | Kim Cuong | 2.2 | 198000000 | VIP | Hoan tat |
| PNJ-09 | Long Xuyen | Trang suc Bac |  | 1150000 | Moi | Hoan tat |
| PNJ-10 | Can Tho 2 | Vang 18K | 0 | 15400000 | Thanh vien | Hoan tat |
| PNJ-11 | Can Tho 1 | Vang 24K | 3.0 | 26500000 | vip | Hoan tat |
| PNJ-12 | Long Xuyen | Trang suc Bac | 1.3 | -980000 | Moi | Hoan tat |""",
        "tasks": [
            "Đưa bảng vào `01_Raw_Data` trên Google Sheets, phân tích nguyên nhân gốc rễ phát sinh từng lỗi và phân biệt rõ hai nhóm bản ghi giá trị lớn: **Ngoại lệ thật sự hợp lệ theo nghiệp vụ** (`PNJ-04`, `PNJ-08` dòng `Kim Cuong`) vs **Ngoại lệ do lỗi nhập liệu** (`PNJ-02` dòng `Trang suc Bac` giá `12.500.000`, `PNJ-12` giá âm, `PNJ-10` trọng lượng `0`).",
            "Phân tích sự khác biệt giữa **Trùng lặp hoàn toàn** (`PNJ-07`) và **Trùng mã đơn nhưng khác trạng thái** (`PNJ-06`: 1 dòng `Huy`, 1 dòng `Hoan tat`) — giải thích vì sao dùng `Remove duplicates` theo duy nhất cột `Ma_GD` sẽ gây rủi ro mất dấu vết nghiệp vụ.",
            "Thiết kế **Ma trận quy tắc xử lý ngoại lệ và giá trị thiếu** (quy định ngưỡng giá theo từng `Dong_Trang_Suc` thay vì một ngưỡng chung cho cả bảng; quy tắc giữ/gắn cờ/xóa cho `PNJ-02`, `PNJ-06`, `PNJ-09`, `PNJ-10`, `PNJ-12`) và triển khai bảng sạch hoàn chỉnh trên `02_Clean_Data`.",
            "Xây dựng sheet `03_Input_Template` là biểu mẫu nhập liệu chống lỗi cho cửa hàng trưởng PNJ sử dụng **Data Validation** (danh sách chuẩn cho `Cua_Hang`, `Dong_Trang_Suc`, `Loai_KH`, `Trang_Thai`; số dương cho `Trong_Luong_Chi` và `Gia_Tri_VND`) kèm **Conditional Formatting** cảnh báo chéo (ví dụ tô đỏ nếu `Dong_Trang_Suc = Trang suc Bac` mà `Gia_Tri_VND > 5.000.000`)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo chuyên sâu Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_Input_Template`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân tích ranh giới ngoại lệ nghiệp vụ vs lỗi nhập liệu; (2) Phân tích trùng lặp toàn phần vs bán phần; (3) Ma trận quy tắc xử lý và kết quả `02_Clean_Data`; (4) Thiết kế biểu mẫu chống lỗi `03_Input_Template`."
        ),
        "rubric": [
            {
                "name": "Phân định chính xác ngoại lệ nghiệp vụ và lỗi dữ liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Bảo vệ đúng 2 giao dịch hợp lệ giá trị lớn `PNJ-04` (145 triệu) và `PNJ-08` (198 triệu) thuộc dòng `Kim Cuong` (không xóa nhầm là outlier) (1.5 điểm).",
                    "Khoanh vùng đúng lỗi `PNJ-02` (`Trang suc Bac` 1,5 chỉ nhưng giá 12.500.000 nghi thừa số 0 so với 1.250.000), `PNJ-10` (Vàng 18K nhưng trọng lượng `0`), `PNJ-12` (giá âm) (1.0 điểm)."
                ],
            },
            {
                "name": "Xử lý tinh tế trùng lặp bán phần và lỗi cơ bản trên 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Phân tích đúng `PNJ-07` là trùng hoàn toàn (xóa 1 dòng) còn `PNJ-06` là trùng mã nhưng khác trạng thái (`Huy` vs `Hoan tat` — cần kiểm chứng lịch sử tạo lại đơn hoặc tách cờ xác minh) (1.5 điểm).",
                    "Chuẩn hóa sạch `vang 18k` -> `Vang 18K`, `vip` -> `VIP`, chuyển `12.600.000 d` thành số `12600000` trên `02_Clean_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Tính sáng tạo và chặt chẽ của Ma trận quy tắc xử lý",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Đề xuất ngưỡng kiểm tra phân tầng theo từng dòng sản phẩm (ví dụ: Bạc `200k - 5tr`, Vàng 18K/24K `3tr - 80tr`, Kim Cương `15tr - 500tr`) thay vì 1 ngưỡng cứng duy nhất (1.5 điểm).",
                    "Quy định rõ nguyên tắc xử lý giá trị thiếu `PNJ-09` (giữ bản ghi doanh thu nhưng gắn cờ bổ sung trọng lượng từ mã SKU) (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế biểu mẫu chống lỗi 03_Input_Template và hình thức",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Sheet `03_Input_Template` cài đặt đủ Data Validation chuẩn và công thức Conditional Formatting tùy chỉnh (Custom formula) dạng `=AND($C2=\"Trang suc Bac\", $E2>5000000)` để cảnh báo chéo (2.0 điểm).",
                    "Báo cáo đạt 600 - 800 từ, diễn đạt thuyết phục, link Google Sheets đủ 3 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M4",
        "bt": "BT2",
        "time_min": 55,
        "title": "Xây dựng bộ quy tắc làm sạch dữ liệu bảo hành và khiếu nại đại lý điện gia dụng tại Sunhouse",
        "context": (
            "Sunhouse là thương hiệu đồ gia dụng và điện gia dụng phổ biến tại Việt Nam với danh mục nồi chiên không dầu, bếp từ, máy lọc nước phân phối qua hệ thống siêu thị điện máy và đại lý toàn quốc. "
            "Hàng tháng các trung tâm bảo hành ủy quyền gửi dữ liệu linh kiện thay thế và số lượng lỗi sản phẩm về nhà máy để đánh giá chất lượng lô hàng."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Chất lượng Dữ liệu tại Sunhouse. Bảng tổng hợp 14 dòng báo cáo lỗi sản phẩm tháng 03/2025 từ các trạm bảo hành chứa cả dữ liệu hợp lệ của các đại lý lớn lẫn lỗi nhập liệu nghiêm trọng (số lượng lỗi lớn hơn số lượng bán, mã lô bị thiếu, đơn vị tiền lẫn ký tự). Bạn cần xây dựng bộ quy tắc xử lý phân biệt rõ và biểu mẫu nhập liệu chống sai sót."
        ),
        "data_intro": (
            "Bảng 14 bản ghi tổng hợp bảo hành mẫu từ các trạm bảo hành ủy quyền Sunhouse tháng 03/2025:"
        ),
        "data_table": """| Ma_Tram | Khu_Vuc | Nhom_San_Pham | So_Luong_Ban_Lo | So_Ca_Bao_Hanh | Chi_Phi_Sua_VND | Trang_Thai_Xac_Nhan |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| SH-HN1 | Mien Bac | Noi chien khong dau | 1200 | 18 | 4500000 | Da duyet |
| SH-HN2 | Mien Bac | Bep tu doi | 850 | 14 | 6300000 | Da duyet |
| SH-HP1 | Mien Bac | May loc nuoc | 600 | 720 | 9200000 | Cho duyet |
| SH-DN1 | Mien Trung | noi chien khong dau | 500 | 9 | 2.150.000 VND | Da duyet |
| SH-DN1 | Mien Trung | noi chien khong dau | 500 | 9 | 2.150.000 VND | Da duyet |
| SH-HCM1 | Mien Nam | May loc nuoc | 3500 | 65 | 29250000 | Da duyet |
| SH-HCM2 | Mien Nam | Bep tu doi | 1400 | 22 | 9900000 | da duyet |
| SH-HCM2 | Mien Nam | Bep tu doi | 1400 | 22 | 11200000 | Cho duyet |
| SH-BD1 | Mien Nam | Noi chien khong dau | 900 | -12 | 3100000 | Cho duyet |
| SH-CT1 | Mien Nam | May loc nuoc | 750 |  | 4800000 | Cho duyet |
| SH-NA1 | Mien Trung | Bep tu doi | 420 | 8 | 3600000 | Da duyet |
| SH-HN1 | Mien Bac | May loc nuoc | 1100 | 21 | 9450000 | Da duyet |
| SH-HCM1 | Mien Nam | Noi chien khong dau | 2800 | 42 | 10500000 | Da duyet |
| SH-DN2 | Mien Trung | BEP TU DOI | 650 | 11 | 4950000 | Da duyet |""",
        "tasks": [
            "Đưa bảng vào `01_Raw_Data` trên Google Sheets, tạo cột kiểm tra logic `Ty_Le_Loi_Pct` (`=E2/D2`) để phân biệt **trạm quy mô lớn hợp lệ** (`SH-HCM1` có 65 ca nhưng trên 3.500 máy bán -> tỷ lệ chỉ 1,86%) với **lỗi phi logic** (`SH-HP1` báo 720 ca bảo hành trên chỉ 600 máy bán -> 120%).",
            "Phân tích trường hợp trùng bán phần `SH-HCM2` (cùng trạm, cùng nhóm `Bep tu doi`, cùng 22 ca nhưng 1 dòng chi phí `9.900.000` `Da duyet` và 1 dòng `11.200.000` `Cho duyet`) so với trùng hoàn toàn `SH-DN1`, chỉ ra rủi ro nếu xóa trùng máy móc.",
            "Xây dựng **Bộ quy tắc quyết định làm sạch dữ liệu** (xử lý 5 nhóm lỗi, giữ/cô lập các bản ghi vi phạm logic `SH-HP1`, `SH-BD1`, `SH-CT1`, `SH-HCM2`) và thực thi bảng sạch trên sheet `02_Clean_Data` kèm tổng kiểm soát chi phí bảo hành hợp lệ.",
            "Thiết kế sheet `03_Input_Template` với **Data Validation** (Dropdown cho `Khu_Vuc`, `Nhom_San_Pham`, `Trang_Thai_Xac_Nhan`; số nguyên `>= 0` cho `So_Ca_Bao_Hanh`) và **Conditional Formatting Custom Formula** tự động tô đỏ khi `=E2>D2` (số ca bảo hành vượt số lượng bán) hoặc ô trống."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo phân tích Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_Input_Template`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân tích ngoại lệ quy mô lớn vs lỗi phi logic; (2) Phân tích trùng bán phần vs trùng hoàn toàn; (3) Quy tắc làm sạch và đối chiếu trên `02_Clean_Data`; (4) Thiết kế biểu mẫu chống lỗi `03_Input_Template`."
        ),
        "rubric": [
            {
                "name": "Phát hiện đúng lỗi phi logic và bảo vệ dữ liệu lớn hợp lệ",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính cột `=E2/D2` chứng minh `SH-HCM1` (65 ca / 3.500 máy = 1,86%) là dữ liệu sạch hợp lệ của trạm lớn, không phải outlier lỗi (1.5 điểm).",
                    "Khoanh vùng chính xác `SH-HP1` (tỷ lệ lỗi 120% vô lý), `SH-BD1` (số ca âm `-12`) và `SH-CT1` (thiếu số ca bảo hành) (1.0 điểm)."
                ],
            },
            {
                "name": "Phân tích và xử lý chuẩn trùng lặp bán phần vs toàn phần",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Loại bỏ đúng 1 dòng trùng hoàn toàn `SH-DN1`, chuẩn hóa `noi chien khong dau`, `BEP TU DOI`, `da duyet` và chuyển `2.150.000 VND` sang số `2150000` (1.5 điểm).",
                    "Giải thích thuyết phục cách xử lý bản ghi xung đột `SH-HCM2` (giữ bản ghi `Da duyet` hoặc gắn cờ kiểm toán với kế toán trước khi chốt chi phí thay vì gộp cả 2 dòng làm đội chi phí thêm 11,2 triệu) (1.0 điểm)."
                ],
            },
            {
                "name": "Bộ quy tắc quyết định làm sạch và đối chiếu số liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Trình bày quy tắc minh bạch về 3 hành động (Chuẩn hóa tự động / Cô lập xác minh / Loại bỏ trùng hoàn toàn) (1.5 điểm).",
                    "Tính chính xác tổng chi phí bảo hành các bản ghi đã duyệt sạch trên `02_Clean_Data` bằng `=SUM()` (1.0 điểm)."
                ],
            },
            {
                "name": "Biểu mẫu chống lỗi 03_Input_Template và quy chuẩn tài liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Cài đặt thực tế đủ Data Validation và Conditional Formatting Custom Formula (`=E2>D2`, `=E2<0`, `Is empty`) trên `03_Input_Template` (2.0 điểm).",
                    "Dung lượng 600 - 800 từ, trình bày chặt chẽ, link Google Sheets đủ 3 sheet truy cập tốt (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M4",
        "bt": "BT3",
        "time_min": 60,
        "title": "Xây dựng cơ chế phát hiện dữ liệu bất thường và chuẩn hóa nhập liệu đối soát nhà bán tại Tiki",
        "context": (
            "Tiki vận hành mô hình sàn thương mại điện tử kết hợp kho giao nhanh TikiNOW (FBT - Fulfillment by Tiki). "
            "Hàng tuần đội vận hành sàn tổng hợp bảng đối soát phí dịch vụ, số đơn hoàn và giá trị đơn của các nhà bán (Seller) để quyết toán công nợ."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm soát Dữ liệu Đối soát tại Tiki. Bảng mẫu 14 dòng quyết toán tuần từ bộ phận hỗ trợ Seller có nhiều lỗi lẫn lộn: phí sàn nhập sai đơn vị, trùng mã Seller nhưng khác ngày cập nhật, số đơn hoàn lớn hơn số đơn giao, và nhà bán quy mô lớn bị nhân viên mới hiểu nhầm là dữ liệu lỗi. Bạn cần giải trình, làm sạch và xây dựng biểu mẫu chống lỗi."
        ),
        "data_intro": (
            "Bảng 14 dòng đối soát mẫu của các nhà bán hàng trên Tiki tuần 3 tháng 03/2025:"
        ),
        "data_table": """| Ma_Seller | Nganh_Hang | Tong_Don_Giao | Don_Hoan | Doanh_So_VND | Phi_San_Pct | Trang_Thai_Doi_Soat |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| TK-S01 | Sach | 620 | 12 | 93000000 | 8% | Chot |
| TK-S02 | Dien tu | 480 | 15 | 1440000000 | 6% | Chot |
| TK-S03 | My pham | 310 | 350 | 124000000 | 10% | Tam tinh |
| TK-S04 | Gia dung | 240 | 10 | 168.000.000 d | 9% | Chot |
| TK-S04 | Gia dung | 240 | 10 | 168.000.000 d | 9% | Chot |
| TK-S05 | sach | 190 | 5 | 28500000 | 8% | chot |
| TK-S06 | My pham | 410 | 18 | 164000000 | 95% | Tam tinh |
| TK-S07 | Dien tu | 150 | 4 | 420000000 | 6% | Chot |
| TK-S07 | Dien tu | 150 | 6 | 420000000 | 6% | Tam tinh |
| TK-S08 | Gia dung | 280 | -8 | 196000000 | 9% | Tam tinh |
| TK-S09 | Me va be | 340 |  | 187000000 | 8% | Chot |
| TK-S10 | MY PHAM | 295 | 14 | 118000000 | 10% | Chot |
| TK-S11 | Sach | 450 | 9 | 67500000 | 8% | Chot |
| TK-S12 | Gia dung | 185 | 7 | 129500000 | 9% | Chot |""",
        "tasks": [
            "Nhập bảng vào `01_Raw_Data` trên Google Sheets, tạo cột kiểm tra `Gia_Tri_TB_Don` (`=E2/C2`) và `Ty_Le_Hoan` (`=D2/C2`) để chứng minh `TK-S02` (doanh số 1,44 tỷ VND, 3 triệu/đơn ngành `Dien tu`) là **dữ liệu lớn hợp lệ**, đồng thời bóc tách chính xác 4 bản ghi lỗi nghiêm trọng (`TK-S03`, `TK-S06`, `TK-S08`, `TK-S09`).",
            "Phân biệt cách xử lý giữa bản ghi trùng hoàn toàn (`TK-S04`) và bản ghi trùng mã Seller nhưng khác số đơn hoàn và trạng thái (`TK-S07`: 4 đơn hoàn `Chot` vs 6 đơn hoàn `Tam tinh`).",
            "Xây dựng **Bộ quy tắc xử lý lỗi và ngoại lệ quyết toán** rồi triển khai làm sạch trên `02_Clean_Data` (thêm cột `Phi_San_VND` = `=E2*F2` và cột `Trang_Thai_QA` tách rõ `Hop le` vs `Co lap doi soat`).",
            "Thiết kế sheet `03_Input_Template` làm mẫu nhập liệu đối soát chống lỗi bằng **Data Validation** (Dropdown chuẩn `Nganh_Hang`, `Trang_Thai_Doi_Soat`; ràng buộc `Phi_San_Pct` trong khoảng `2% - 20%`) kết hợp **Conditional Formatting** tự động tô đỏ khi `=D2>C2`, `=D2<0` hoặc ô trống."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo chuyên sâu Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_Input_Template`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân định ngoại lệ hợp lệ vs lỗi đối soát; (2) Phân tích trùng toàn phần và trùng xung đột `TK-S07`; (3) Quy tắc làm sạch và tổng hợp phí sàn trên `02_Clean_Data`; (4) Thiết kế biểu mẫu chống lỗi `03_Input_Template`."
        ),
        "rubric": [
            {
                "name": "Phân định chuẩn ngoại lệ nghiệp vụ và lỗi phi logic",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Dùng `=E2/C2` chứng minh `TK-S02` (3.000.000 VND/đơn điện tử) là bình thường, không xóa nhầm (1.5 điểm).",
                    "Khoanh vùng đủ lỗi phi logic: `TK-S03` (`Don_Hoan = 350 > Tong_Don_Giao = 310`), `TK-S06` (`Phi_San_Pct = 95%` nghi gõ nhầm từ `9,5%`), `TK-S08` (`Don_Hoan = -8`), `TK-S09` (trống `Don_Hoan`) (1.0 điểm)."
                ],
            },
            {
                "name": "Xử lý chính xác trùng lặp và chuẩn hóa trên 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Loại đúng 1 dòng trùng hoàn toàn `TK-S04`, chuẩn hóa `sach`/`MY PHAM`/`chot`, chuyển `168.000.000 d` thành số `168000000` (1.5 điểm).",
                    "Giải trình rõ phương án xử lý xung đột `TK-S07` (xác minh thời điểm cập nhật giữa bản `Chot` và `Tam tinh`, tuyệt đối không cộng dồn doanh số 2 lần gây đội 420 triệu) (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng quy tắc quyết toán và tính toán phí sàn",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác cột `Phi_San_VND` (`=E2*F2`) cho các bản ghi hợp lệ và chỉ ra nếu giữ nguyên `TK-S06 = 95%` sẽ tính sai phí sàn lên 155,8 triệu thay vì ~15,58 triệu (1.5 điểm).",
                    "Xây dựng bộ quy tắc phân tầng xử lý minh bạch giữa lỗi kỹ thuật và lỗi cần Seller đối soát lại (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế 03_Input_Template và quy chuẩn trình bày",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Cài đặt thực tế đủ Data Validation và Conditional Formatting Custom Formula (`=D2>C2`, `=D2<0`, `=F2>0.2`) trên `03_Input_Template` (2.0 điểm).",
                    "Báo cáo đạt 600 - 800 từ, văn phong học thuật, link Google Sheets đủ 3 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M5 ====================
    {
        "level": "M5",
        "bt": "BT1",
        "time_min": 60,
        "title": "Thiết kế bộ tiêu chuẩn tổ chức bảng dữ liệu và SOP kiểm soát chất lượng đầu vào tại Shopee Việt Nam",
        "context": (
            "Đội ngũ Quản lý ngành hàng (Category Management) tại Shopee Việt Nam thường xuyên thu thập bảng đăng ký chương trình Flash Sale từ hàng chục thương hiệu đối tác (Brand Mall) qua Google Sheets dùng chung. "
            "Do mỗi thương hiệu điền một kiểu (gộp ô, sai tên ngành hàng, gõ lẫn chữ `VND`, mức giảm giá sai quy định), đội ngũ mất hàng giờ làm sạch thủ công trước mỗi đợt siêu sale ngày đôi."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Vận hành Dữ liệu Ngành hàng tại Shopee Việt Nam. Quản lý cấp cao yêu cầu bạn thiết kế trọn bộ **Data Hygiene SOP & Google Sheets Validation System** bao gồm Từ điển dữ liệu (Data Dictionary), bảng mẫu nhập liệu đã khóa chuẩn Data Validation + Conditional Formatting và Checklist nghiệm thu đầu vào dựa trên bộ mẫu lỗi thực tế."
        ),
        "data_intro": (
            "Bảng 10 dòng mẫu lỗi phổ biến trích từ tệp đăng ký Flash Sale 4.4 của các thương hiệu gửi về đội Category:"
        ),
        "data_table": """| Ma_Brand | Nganh_Hang | Ma_SKU | Gia_Goc_VND | Gia_FlashSale_VND | So_Luong_Cam_Ket | Khung_Gio_Sale |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| BR-01 | Thoi trang | SKU-101 | 350000 | 249000 | 500 | 00:00 - 02:00 |
| BR-02 | thoi trang | SKU-102 | 420.000 d | 299000 | 300 | 00h-02h |
| BR-03 | My pham | SKU-103 | 280000 | 320000 | 400 | 12:00 - 14:00 |
| BR-03 | My pham | SKU-103 | 280000 | 320000 | 400 | 12:00 - 14:00 |
| BR-04 | Dien tu | SKU-104 | 1500000 | 1190000 |  | 20:00 - 22:00 |
| BR-05 | Gia dung | SKU-105 | 890000 | 89000 | 250 | 12:00 - 14:00 |
| BR-06 | My pham | SKU-106 | 450000 | 315000 | -100 | 20:00 - 22:00 |
| BR-07 | GIA DUNG | SKU-107 | 650000 | 499000 | 200 | 00:00 - 02:00 |
| BR-08 | Dien tu | SKU-108 | 2400000 | 1990000 | 150 | 12:00 - 14:00 |
| BR-09 | Thoi trang | SKU-109 | 290000 | 219000 | 350 | 20h - 22h |""",
        "tasks": [
            "Nhập bảng mẫu vào `01_Raw_Issues` và kiểm toán toàn bộ 5 nhóm lỗi + lỗi logic nghiệp vụ Flash Sale (`Gia_FlashSale_VND >= Gia_Goc_VND` ở `BR-03`; mức giảm 90% bất thường `89.000` trên `890.000` ở `BR-05` nghi gõ thiếu số 0).",
            "Thiết kế **Từ điển dữ liệu chuẩn (Data Dictionary)** trên sheet `02_Data_Dictionary` cho toàn bộ 7 cột bắt buộc + 1 cột tính toán `Ty_Le_Giam_Pct` (`=(D2-E2)/D2`), nêu rõ: Tên cột chuẩn, Kiểu dữ liệu, Quy tắc định dạng, Miền giá trị hợp lệ và Loại ràng buộc Google Sheets.",
            "Thiết kế **Hệ thống biểu mẫu nhập liệu chống lỗi** trên sheet `03_FlashSale_Template` (áp dụng đủ Data Validation cho `Nganh_Hang`, `Khung_Gio_Sale`, `Gia_Goc_VND > 0`, `So_Luong_Cam_Ket >= 50`, cùng Conditional Formatting Custom Formula tô đỏ khi `=E2>=D2`, `=(D2-E2)/D2>0.7`, `=F2<50` hoặc ô trống) và nhập lại dữ liệu mẫu đã làm sạch để kiểm thử.",
            "Soạn thảo **Checklist nghiệm thu dữ liệu sạch 6 bước (Data Hygiene SOP)** cho nhân sự ngành hàng trước khi chốt danh sách lên sàn."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu SOP thiết kế dạng Markdown (**650 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Issues`, `02_Data_Dictionary`, `03_FlashSale_Template`).\n"
            "- **Cấu trúc 4 mục:** (1) Kiểm toán lỗi thực tế từ mẫu Flash Sale; (2) Data Dictionary chuẩn hóa 8 trường; (3) Cấu hình hệ thống Data Validation & Conditional Formatting trên `03_FlashSale_Template`; (4) Checklist SOP nghiệm thu 6 bước."
        ),
        "rubric": [
            {
                "name": "Kiểm toán đầy đủ lỗi kỹ thuật và lỗi nghiệp vụ Flash Sale",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phát hiện đủ trùng lặp (`BR-03`), thiếu (`BR-04`), sai kiểu (`420.000 d` ở `BR-02`), không đồng nhất (`thoi trang`, `GIA DUNG`, `00h-02h`, `20h - 22h`), số âm (`BR-06`) (1.0 điểm).",
                    "Nhận diện sắc bén 2 lỗi nghiệp vụ Flash Sale: giá sale cao hơn giá gốc (`BR-03`: 320k > 280k) và giá sale giảm 90% nghi gõ thiếu số 0 (`BR-05`: 89k vs 890k) (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng Từ điển dữ liệu (02_Data_Dictionary)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Định nghĩa chuẩn xác và đầy đủ cả 8 trường (7 trường đầu vào + `Ty_Le_Giam_Pct = (D2-E2)/D2`) với kiểu dữ liệu, ví dụ chuẩn và quy tắc kiểm soát (1.5 điểm).",
                    "Chuẩn hóa danh mục đóng (Controlled Vocabulary) cho `Nganh_Hang` (4 giá trị) và `Khung_Gio_Sale` (3 khung giờ chuẩn `00:00 - 02:00`, `12:00 - 14:00`, `20:00 - 22:00`) (1.0 điểm)."
                ],
            },
            {
                "name": "Hệ thống Data Validation & Conditional Formatting trên 03_FlashSale_Template",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Cài đặt thực tế đầy đủ Data Validation trên `03_FlashSale_Template` và có dữ liệu sạch kiểm thử chạy đúng công thức `=(D2-E2)/D2` (1.5 điểm).",
                    "Cài đặt chính xác Conditional Formatting Custom Formula cảnh báo tự động cho `=E2>=D2` (giá sale >= giá gốc) và `=(D2-E2)/D2>0.7` (giảm quá 70% cần duyệt tay) (1.5 điểm)."
                ],
            },
            {
                "name": "Checklist SOP 6 bước và chuẩn mực tài liệu thiết kế",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "SOP 6 bước logic, có thể chuyển giao cho nhân sự mới áp dụng ngay (Kiểm tra cấu trúc -> Khử trùng -> Chuẩn hóa danh mục -> Kiểm tra định dạng số -> Rà soát cảnh báo logic giá -> Ký duyệt chốt danh sách) (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, trình bày sạch sẽ, link Google Sheets đủ 3 sheet hoạt động chuẩn (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M5",
        "bt": "BT2",
        "time_min": 60,
        "title": "Thiết kế hệ thống chuẩn hóa dữ liệu đơn đặt hàng nhà phân phối khu vực tại Vinamilk",
        "context": (
            "Vinamilk phân phối hàng trăm mã sản phẩm sữa và dinh dưỡng qua mạng lưới hàng trăm nhà phân phối (NPP) trên cả nước. "
            "Trong các đợt điều chỉnh kế hoạch giao hàng đột xuất, các giám sát bán hàng vùng thu thập phiếu đặt bổ sung từ NPP bằng bảng tính tự do, gây ra tình trạng trùng mã đơn, lệch đơn vị thùng/lốc và sai kiểu ngày giao."
        ),
        "situation": (
            "Bạn là Chuyên viên Thiết kế Chuẩn Dữ liệu Cung ứng tại Vinamilk. Giám đốc Vận hành Vùng yêu cầu bạn thiết kế một **Bộ tiêu chuẩn tổ chức bảng dữ liệu & Hệ thống kiểm soát chất lượng đầu vào** trên Google Sheets dùng chung cho 20 NPP miền Bắc để loại bỏ hoàn toàn các lỗi nhập liệu trước khi đẩy vào lịch xe vận tải."
        ),
        "data_intro": (
            "Bảng 10 dòng đặt hàng bổ sung mẫu có lỗi phổ biến thu thập từ các NPP Vinamilk khu vực Miền Bắc:"
        ),
        "data_table": """| Ma_Don_NPP | Ma_NPP | Nhom_SP | Don_Vi_Tinh | So_Luong | Don_Gia_Thung_VND | Ngay_Giao_Yeu_Cau |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| VM-01 | NPP-HN01 | Sua tuoi | Thung | 120 | 380000 | 2025-03-28 |
| VM-02 | NPP-HN02 | sua tuoi | thung | 95 | 380.000 d | 2025-03-28 |
| VM-03 | NPP-HP01 | Sua chua | Loc | 400 | 260000 | 2025-03-29 |
| VM-04 | NPP-QN01 | Sua bot | Thung | 45 | 2850000 | 2025-03-29 |
| VM-04 | NPP-QN01 | Sua bot | Thung | 45 | 2850000 | 2025-03-29 |
| VM-05 | NPP-BN01 | Sua dac | Thung | -30 | 920000 | 2025-03-30 |
| VM-06 | NPP-HN01 | SUA CHUA | Thung |  | 260000 | 2025-03-30 |
| VM-07 | NPP-HP01 | Sua tuoi | Thung | 15000 | 380000 | 2025-03-31 |
| VM-08 | NPP-QN01 | Sua dac | Thung | 60 | 920000 | 2024-03-31 |
| VM-09 | NPP-BN01 | Sua bot | Thung | 35 | 2850000 | 2025-03-31 |""",
        "tasks": [
            "Nhập dữ liệu mẫu vào `01_Raw_Sample`, kiểm toán đầy đủ các lỗi cơ bản và lỗi nghiệp vụ cung ứng (đặc biệt lỗi sai đơn vị `Loc` nhưng vẫn ghép chung cột `Don_Gia_Thung_VND` ở `VM-03`, lỗi năm cũ `2024-03-31` ở `VM-08` và lỗi ngoại lệ `15000` thùng ở `VM-07`).",
            "Thiết kế **Data Dictionary** chuẩn hóa trên sheet `02_Data_Dictionary` cho 7 cột gốc + 1 cột `Gia_Tri_Don_VND` (`=E2*F2`), khóa cứng đơn vị quy chuẩn về duy nhất `Thung` để loại bỏ rủi ro nhầm lẫn giữa Thùng và Lốc.",
            "Xây dựng **Biểu mẫu đặt hàng chống lỗi** trên sheet `03_Order_Template` áp dụng Data Validation (`Nhom_SP`, `Don_Vi_Tinh = Thung`, `So_Luong` từ `1` đến `1000`, `Ngay_Giao_Yeu_Cau` là `Valid date` năm 2025) và Conditional Formatting cảnh báo lỗi (`So_Luong > 500`, ô trống, ngày giao trong quá khứ), kèm bộ dữ liệu đã làm sạch kiểm thử.",
            "Soạn thảo **SOP Quy trình nghiệm thu bảng đặt hàng 6 bước** trước khi chuyển sang bộ phận điều phối xe tải."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu thiết kế SOP Markdown (**650 - 800 từ**) kèm link Google Sheets gồm 3 sheet (`01_Raw_Sample`, `02_Data_Dictionary`, `03_Order_Template`).\n"
            "- **Cấu trúc 4 phần:** (1) Kiểm toán lỗi dữ liệu và rủi ro vận tải; (2) Data Dictionary 8 trường chuẩn hóa; (3) Cấu hình Data Validation & Conditional Formatting trên `03_Order_Template`; (4) SOP nghiệm thu 6 bước cho giám sát vùng."
        ),
        "rubric": [
            {
                "name": "Kiểm toán sắc bén lỗi kỹ thuật và lỗi nghiệp vụ cung ứng",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phát hiện đủ trùng lặp (`VM-04`), thiếu (`VM-06`), sai kiểu (`380.000 d` ở `VM-02`), không đồng nhất (`sua tuoi`, `SUA CHUA`, `thung`), số âm (`VM-05`) (1.0 điểm).",
                    "Phát hiện đúng 3 lỗi nghiệp vụ nghiêm trọng: lệch đơn vị `Loc` vs `Don_Gia_Thung_VND` (`VM-03`), ngoại lệ tải trọng `15.000` thùng vượt năng lực kho NPP (`VM-07`) và sai năm `2024-03-31` (`VM-08`) (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế Từ điển dữ liệu chuẩn hóa (02_Data_Dictionary)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Định nghĩa rõ 8 trường dữ liệu gồm Kiểu dữ liệu, Quy ước đơn vị bắt buộc (`Thung`), Miền giá trị và Cú pháp công thức `=E2*F2` (1.5 điểm).",
                    "Giải thích rõ lý do quy chuẩn 1 đơn vị đo lường duy nhất theo nguyên tắc Tidy Data để bảo vệ độ chính xác của phép nhân và tổng hợp (1.0 điểm)."
                ],
            },
            {
                "name": "Triển khai hệ thống Validation & Conditional Formatting trên 03_Order_Template",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Cài đặt thực tế đủ Data Validation trên `03_Order_Template` và làm sạch mẫu dữ liệu kiểm thử đúng công thức `=E2*F2` (1.5 điểm).",
                    "Cài đặt Conditional Formatting tự động tô cảnh báo cho `So_Luong > 500`, `So_Luong <= 0`, ô trống và `Ngay_Giao_Yeu_Cau < DATE(2025,1,1)` (1.5 điểm)."
                ],
            },
            {
                "name": "Chất lượng SOP nghiệm thu 6 bước và hình thức tài liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "SOP 6 bước cụ thể, phân định rõ trách nhiệm NPP, Giám sát vùng và Điều phối vận tải, kèm tiêu chí đạt chuẩn 0 lỗi trước khi chốt xe (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, văn phong học thuật, link Google Sheets đủ 3 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M5",
        "bt": "BT3",
        "time_min": 60,
        "title": "Thiết kế bộ quy chuẩn tổ chức bảng dữ liệu chi phí nguyên liệu chuỗi nhà hàng tại Pizza 4P's",
        "context": (
            "Pizza 4P's vận hành hơn 30 nhà hàng phong cách Nhật - Ý tại Việt Nam với tiêu chuẩn kiểm soát chất lượng nguyên liệu tươi (phô mai tự sản xuất, rau hữu cơ Đà Lạt, bột mì nhập khẩu) rất khắt khe. "
            "Hàng tuần bếp trưởng các chi nhánh nhập nhật ký nhập - hao hụt nguyên liệu lên Google Sheets để bộ phận tài chính tính tỷ lệ chi phí thực phẩm (Food Cost)."
        ),
        "situation": (
            "Bạn là Chuyên viên Thiết kế Hệ thống Dữ liệu Vận hành F&B tại Pizza 4P's. Bảng nhập liệu hiện tại thường xuyên bị lệch đơn vị (`kg` vs `gram`), gõ sai tên nhóm nguyên liệu, trùng phiếu nhập và ghi âm số lượng hao hụt khiến báo cáo Food Cost toàn chuỗi sai lệch. Bạn cần thiết kế trọn bộ Data Dictionary, Template chống lỗi và SOP nghiệm thu."
        ),
        "data_intro": (
            "Bảng 10 dòng mẫu lỗi phổ biến trích từ nhật ký nguyên liệu tuần 3 tháng 03/2025 tại 3 nhà hàng Pizza 4P's:"
        ),
        "data_table": """| Ma_Phieu | Nha_Hang | Nhom_NL | Ten_Nguyen_Lieu | Don_Vi | Nhap_Trong_Tuan | Hao_Hut | Don_Gia_VND |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| P4P-01 | Trang Tien | Pho mai | Burrata tuoi | Kg | 45 | 2.5 | 420000 |
| P4P-02 | Trang Tien | pho mai | Mozzarella | kg | 60 | 3.0 | 310.000 d |
| P4P-03 | Xuan Thuy | Rau huu co | Rau Rocket Da Lat | Gram | 25000 | 1800 | 180000 |
| P4P-04 | Ben Thanh | Bot mi | Bot mi Y Caputo | Kg | 120 | 1.5 | 65000 |
| P4P-04 | Ben Thanh | Bot mi | Bot mi Y Caputo | Kg | 120 | 1.5 | 65000 |
| P4P-05 | Xuan Thuy | Hai san | Tom su tuoi | Kg | 35 | -2.0 | 380000 |
| P4P-06 | Ben Thanh | RAU HUU CO | Ca chua bi | Kg | 40 | 48 | 75000 |
| P4P-07 | Trang Tien | Hai san | Ca hoi phi le | Kg | 28 |  | 520000 |
| P4P-08 | Xuan Thuy | Pho mai | Burrata tuoi | Kg | 50 | 2.0 | 420000 |
| P4P-09 | Ben Thanh | Bot mi | Bot mi Y Caputo | Kg | 95 | 1.0 | 65000 |""",
        "tasks": [
            "Đưa bảng vào `01_Raw_Issues`, kiểm toán đủ 5 nhóm lỗi cơ bản và 2 lỗi nghiệp vụ nghiêm trọng của ngành F&B: lệch hệ đơn vị (`P4P-03` ghi `25000 Gram` nhưng `Don_Gia_VND = 180000` là giá theo `Kg`) và hao hụt vượt nhập (`P4P-06` hao hụt `48 Kg` trên tổng nhập `40 Kg`).",
            "Thiết kế **Từ điển dữ liệu (Data Dictionary)** trên sheet `02_Data_Dictionary` cho 8 trường gốc + 2 trường tính toán (`Ty_Le_Hao_Hut = G2/F2` và `Gia_Tri_Hao_Hut_VND = G2*H2`), quy chuẩn duy nhất đơn vị `Kg` và định rõ miền giá trị hợp lệ.",
            "Xây dựng **Biểu mẫu nhập liệu chống lỗi** trên sheet `03_Kitchen_Template` sử dụng Data Validation (Dropdown cho `Nha_Hang`, `Nhom_NL`, `Don_Vi = Kg`; số `>= 0` cho `Nhap_Trong_Tuan` và `Hao_Hut`) và Conditional Formatting Custom Formula tô đỏ khi `=G2>F2` (hao hụt > nhập), `=G2/F2>0.15` (tỷ lệ hao hụt > 15% cần giải trình) hoặc ô trống; nhập dữ liệu sạch đã quy đổi `25000 Gram -> 25 Kg` để kiểm thử.",
            "Soạn thảo **SOP Kiểm soát chất lượng nhật ký nguyên liệu 6 bước** giúp bếp trưởng và kế toán chi phí đối soát chính xác vào cuối mỗi chủ nhật."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu SOP thiết kế Markdown (**650 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Issues`, `02_Data_Dictionary`, `03_Kitchen_Template`).\n"
            "- **Cấu trúc 4 mục:** (1) Kiểm toán lỗi dữ liệu và rủi ro sai lệch Food Cost; (2) Data Dictionary 10 trường chuẩn hóa; (3) Cấu hình Validation & Conditional Formatting trên `03_Kitchen_Template`; (4) SOP kiểm soát cuối tuần 6 bước."
        ),
        "rubric": [
            {
                "name": "Kiểm toán đầy đủ 5 nhóm lỗi và lỗi nghiệp vụ F&B",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phát hiện đủ trùng (`P4P-04`), thiếu (`P4P-07`), sai kiểu (`310.000 d` ở `P4P-02`), không đồng nhất (`pho mai`, `kg`, `RAU HUU CO`), số âm (`P4P-05`) (1.0 điểm).",
                    "Chỉ ra chính xác tác hại tài chính của lỗi lệch đơn vị `P4P-03` (`1800 * 180.000 = 324.000.000 VND` thay vì `1,8 Kg * 180.000 = 324.000 VND` — lệch 1.000 lần) và lỗi phi logic `P4P-06` (`48 > 40`) (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế Data Dictionary 10 trường trên 02_Data_Dictionary",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Đặc tả rõ 8 trường gốc + 2 trường tính toán (`=G2/F2`, `=G2*H2`) kèm kiểu dữ liệu, đơn vị chuẩn duy nhất `Kg` và quy tắc nhập liệu (1.5 điểm).",
                    "Nêu rõ ngưỡng cảnh báo hao hụt ngành F&B (<= 15% cho rau củ tươi/phô mai tươi) (1.0 điểm)."
                ],
            },
            {
                "name": "Triển khai 03_Kitchen_Template với Validation và Conditional Formatting",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Cài đặt thực tế đủ Data Validation và dữ liệu kiểm thử sạch (quy đổi đúng `P4P-03`: nhập `25 Kg`, hao hụt `1,8 Kg`) tính đúng công thức `=G2/F2` và `=G2*H2` (1.5 điểm).",
                    "Cài đặt đúng Conditional Formatting Custom Formula (`=G2>F2`, `=G2/F2>0.15`, `=G2<0`, ô trống) (1.5 điểm)."
                ],
            },
            {
                "name": "Chất lượng SOP 6 bước và hình thức trình bày",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "SOP 6 bước rõ vai trò Bếp trưởng - Kế toán kho - Data Analyst, quy định mốc khóa sổ và xử lý bản ghi cô lập (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, diễn đạt chặt chẽ, link Google Sheets đủ 3 sheet truy cập ổn định (0.5 điểm)."
                ],
            },
        ],
    },
]

if __name__ == "__main__":
    write_session_btvn(SESSION_FOLDER, SESSION_NUM, SESSION_NAME, ITEMS)
