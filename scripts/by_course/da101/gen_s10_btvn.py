# -*- coding: utf-8 -*-
"""Generate 15 BTVN files for DA101 Session 10 - Trực quan hoá dữ liệu."""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

OUT_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 10 - Trực quan hoá dữ liệu/BTVN")
SESSION_LABEL = "Session 10 - Trực quan hoá dữ liệu"

LEVEL_META = {
    "M1": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
    "M2": "Mức 2: Phân tích (PT) - MEDIUM",
    "M3": "Mức 3: Vận dụng nâng cao (VDNC) - FAIR",
    "M4": "Mức 4: Sáng tạo (ST) - GOOD",
    "M5": "Mức 5: Thiết kế (TK) - EXCELLENT",
}

EXERCISES = [
    # ===================== M1 (VDCB - EASY) =====================
    {
        "level": "M1", "bt": "BT1", "time": "35 phút",
        "title": "Lựa chọn và thiết lập biểu đồ so sánh doanh thu ngành hàng bằng Chart Editor tại Sunhouse",
        "context": (
            "Tập đoàn Sunhouse kinh doanh đa dạng thiết bị nhà bếp và điện gia dụng trên Shopee Mall, Lazada Mall và hệ thống "
            "siêu thị điện máy toàn quốc. Trong cuộc họp tuần, quản lý thương mại điện tử muốn nhìn nhanh thứ hạng doanh thu "
            "của 6 dòng sản phẩm chủ lực mà không phải đọc từng con số trong bảng thô."
        ),
        "situation": (
            "Với vai trò Thực tập sinh Phân tích Dữ liệu tại Sunhouse, bạn được giao chọn loại biểu đồ tối ưu nhất và thiết lập "
            "trên `Chart Editor` của Google Sheets cho dữ liệu doanh thu tháng 03/2025 của 6 dòng sản phẩm gia dụng, đảm bảo "
            "biểu đồ sạch, dễ đọc và không gây nhiễu thị giác."
        ),
        "data_intro": "Bảng tổng hợp doanh thu và số lượng bán ra tháng 03/2025 của 6 dòng sản phẩm trên gian hàng Sunhouse Mall:",
        "table": """| Dong_San_Pham | So_Luong_Ban | Doanh_Thu_TrVND | Ty_Trong_DT |
| :--- | :---: | :---: | :---: |
| Nồi chiên không dầu | 1450 | 2610 | 32.6% |
| Bếp từ đôi | 420 | 1890 | 23.6% |
| Bộ nồi inox đáy từ | 1600 | 1440 | 18.0% |
| Máy lọc nước RO | 260 | 1170 | 14.6% |
| Ấm siêu tốc | 2200 | 550 | 6.9% |
| Máy xay sinh tố | 580 | 348 | 4.3% |""",
        "tasks": [
            "Giải thích lý do chọn `Horizontal Bar Chart` (Biểu đồ thanh ngang) hoặc `Column Chart` (Biểu đồ cột đứng) thay vì `Pie Chart` cho bảng 6 dòng sản phẩm trên (tên dòng sản phẩm dài, cần so sánh thứ hạng chính xác).",
            "Thiết lập biểu đồ thanh ngang trên `Chart Editor` Google Sheets (sắp xếp dữ liệu giảm dần theo `Doanh_Thu_TrVND`): bật `Data labels` (nhãn giá trị trực tiếp), tắt `Legend` thừa (vì chỉ có 1 chuỗi dữ liệu), đặt trục giá trị bắt đầu từ `0`, ẩn bớt đường lưới (`Gridlines`) rườm rà và đặt tiêu đề rõ nghĩa kèm đơn vị.",
            "Viết nhận định ngắn (4–6 câu) tóm tắt quy mô Top 2 dòng sản phẩm chủ lực so với nhóm cuối bảng."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Data_Chart` chứa bảng dữ liệu và biểu đồ chuẩn `Chart Editor`) kèm 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo trình bày rõ lập luận chọn loại biểu đồ, danh sách tùy chỉnh trong `Customize` của `Chart Editor` và nhận định ngắn."
        ),
        "rubric": [
            ("Tiêu chí 1: Lập luận chọn đúng loại biểu đồ theo mục tiêu so sánh (3.0 điểm)", [
                "Chọn chuẩn `Horizontal Bar Chart` (ưu tiên hàng đầu vì nhãn tiếng Việt dài không bị nghiêng chữ) hoặc `Column Chart` và chỉ đúng hạn chế của `Pie Chart` khi vượt quá 5 nhóm (3.0 điểm)."
            ]),
            ("Tiêu chí 2: Thao tác chuẩn mực trên Chart Editor và chống nhiễu (4.5 điểm)", [
                "Sắp xếp dữ liệu giảm dần từ `Nồi chiên không dầu` (2.610 tr) xuống `Máy xay sinh tố` (348 tr) trước khi vẽ (1.5 điểm).",
                "Áp dụng đủ 4 thao tác `Customize`: bật `Series -> Data labels`, tắt `Legend -> Position: None`, đặt trục giá trị `Min = 0`, bỏ hiệu ứng 3D và viết tiêu đề có đơn vị (triệu VNĐ) (3.0 điểm)."
            ]),
            ("Tiêu chí 3: Nhận định số liệu và trình bày chuẩn mực (2.5 điểm)", [
                "Chỉ đúng Top 2 (`Nồi chiên không dầu` 2.610 tr + `Bếp từ đôi` 1.890 tr = 4.500 tr) chiếm 56,2% tổng doanh thu 8.008 tr và gấp 7,5 lần `Máy xay sinh tố` (1.5 điểm).",
                "Đúng dung lượng 450 – 550 từ, trình bày khoa học, 100% văn phong học thuật (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M1", "bt": "BT2", "time": "35 phút",
        "title": "Xây dựng biểu đồ đường theo dõi xu hướng doanh thu theo tháng tại Lock&Lock Việt Nam",
        "context": (
            "Lock&Lock Việt Nam phân phối bình giữ nhiệt, hộp bảo quản thực phẩm và đồ gia dụng cao cấp qua hệ thống showroom "
            "trung tâm thương mại và các sàn TMĐT. Doanh số biến động mạnh vào các đợt cao điểm mua sắm như Tết Nguyên Đán, "
            "tựu trường tháng 08 và mùa lễ hội cuối năm."
        ),
        "situation": (
            "Với vai trò Thực tập sinh Dữ liệu tại Lock&Lock Việt Nam, bạn nhận bảng doanh thu 6 tháng đầu năm 2025 của "
            "2 kênh Showroom và TMĐT. Quản lý muốn trực quan hóa diễn biến liên tục theo thời gian để thấy rõ xu hướng tăng trưởng "
            "và thời điểm kênh TMĐT vượt qua kênh Showroom."
        ),
        "data_intro": "Bảng dữ liệu doanh thu 6 tháng đầu năm 2025 của Lock&Lock Việt Nam (đơn vị: tỷ VNĐ):",
        "table": """| Thang | Showroom_TyVND | TMDT_TyVND | Tong_Doanh_Thu_TyVND |
| :--- | :---: | :---: | :---: |
| T01/2025 | 14.5 | 11.2 | 25.7 |
| T02/2025 | 11.8 | 10.6 | 22.4 |
| T03/2025 | 12.6 | 12.9 | 25.5 |
| T04/2025 | 13.0 | 14.4 | 27.4 |
| T05/2025 | 13.4 | 16.2 | 29.6 |
| T06/2025 | 13.8 | 18.5 | 32.3 |""",
        "tasks": [
            "Giải thích vì sao `Line Chart` (Biểu đồ đường) phù hợp hơn `Column Chart` hay `Pie Chart` để biểu diễn chuỗi thời gian 6 tháng liên tiếp của 2 kênh bán hàng.",
            "Thiết lập 01 `Line Chart` trên `Chart Editor` với trục X là `Thang`, 2 chuỗi đường là `Showroom_TyVND` và `TMDT_TyVND` (không vẽ kèm `Tong_Doanh_Thu_TyVND` để tránh loãng tỷ lệ): chọn 2 màu tương phản rõ (xám trung tính cho Showroom, xanh đậm nhấn cho TMĐT), đặt độ dày nét `3px`, bật điểm đánh dấu (`Point size: 7px`), bật `Data labels` và giữ trục Y bắt đầu từ `0`.",
            "Viết nhận định ngắn chỉ ra điểm giao cắt bước ngoặt (tháng 03/2025) và tốc độ tăng trưởng từ T01 đến T06 của từng kênh."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Trend_Chart`) kèm 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo bao gồm lập luận chọn `Line Chart`, các thông số tùy chỉnh `Chart Editor` và phân tích xu hướng 6 tháng."
        ),
        "rubric": [
            ("Tiêu chí 1: Chọn đúng biểu đồ đường và tách chuỗi hợp lý (3.0 điểm)", [
                "Chọn chuẩn `Line Chart` cho dữ liệu chuỗi thời gian liên tục và giải thích hợp lý lý do không gộp cột `Tong_Doanh_Thu_TyVND` chung vào cùng biểu đồ 2 kênh (3.0 điểm)."
            ]),
            ("Tiêu chí 2: Tùy chỉnh Chart Editor sạch đẹp và chống nhiễu (4.5 điểm)", [
                "Thiết lập chuẩn trục X = `Thang`, 2 đường dữ liệu phân biệt bằng màu nhấn thương hiệu (`TMDT_TyVND`) và màu trung tính (`Showroom_TyVND`), `Line thickness = 3px`, `Point size = 7px` (2.5 điểm).",
                "Bật `Data labels`, trục Y bắt đầu từ `0`, đặt `Legend` ở phía trên (`Top`) để mở rộng chiều ngang vùng đồ thị và đặt tiêu đề mang thông tin rõ ràng (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Đọc đúng xu hướng số liệu và trình bày (2.5 điểm)", [
                "Chỉ đúng tháng `T03/2025` là điểm giao cắt khi TMĐT (12,9 tỷ) chính thức vượt Showroom (12,6 tỷ), và đến `T06/2025` TMĐT tăng +65,2% so với T01 (11,2 -> 18,5 tỷ) trong khi Showroom giảm nhẹ -4,8% (14,5 -> 13,8 tỷ) (1.5 điểm).",
                "Đúng dung lượng 450 – 550 từ, rõ ràng, chuẩn văn phong học thuật (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M1", "bt": "BT3", "time": "40 phút",
        "title": "Thiết kế biểu đồ cơ cấu Donut Chart phân tích tỷ trọng kênh bán máy lọc nước tại Kangaroo",
        "context": (
            "Tập đoàn Kangaroo dẫn đầu thị trường máy lọc nước RO và thiết bị gia dụng tại Việt Nam, phân phối qua 4 nhóm kênh "
            "chính: Siêu thị điện máy, Đại lý tỉnh, Thương mại điện tử và Dự án B2B. Bộ phận bán hàng muốn có một biểu đồ trực quan "
            "thể hiện tỷ trọng đóng góp của 4 kênh trong tổng doanh thu quý I/2025."
        ),
        "situation": (
            "Là Thực tập sinh Phân tích Kinh doanh tại Kangaroo, bạn được giao trực quan hóa cơ cấu doanh thu theo 4 kênh bán "
            "bằng `Donut Chart` (hoặc `Pie Chart`) trên Google Sheets, tuân thủ chặt chẽ các quy tắc chống nhiễu (số lát <= 5, "
            "không dùng 3D, sắp xếp lát theo chiều kim đồng hồ từ lớn đến nhỏ)."
        ),
        "data_intro": "Bảng cơ cấu doanh thu quý I/2025 ngành hàng máy lọc nước Kangaroo (đơn vị: tỷ VNĐ):",
        "table": """| Kenh_Phan_Phoi | Doanh_Thu_TyVND | Ty_Trong_Pct |
| :--- | :---: | :---: |
| Siêu thị điện máy | 62.4 | 48.0% |
| Đại lý tỉnh | 36.4 | 28.0% |
| Thương mại điện tử | 20.8 | 16.0% |
| Dự án B2B | 10.4 | 8.0% |""",
        "tasks": [
            "Kiểm tra 3 điều kiện cho phép sử dụng `Donut Chart` / `Pie Chart` trên bộ dữ liệu này (số nhóm <= 5, tổng các phần bằng 100%, không có giá trị âm) và giải thích khi nào KHÔNG được dùng biểu đồ tròn.",
            "Thiết lập 01 `Donut Chart` trên `Chart Editor` Google Sheets (`Chart type -> Doughnut chart`, `Pie hole: 50%`): tắt hiệu ứng 3D, chọn `Slice label: Percentage`, dùng 1 màu nhấn đậm cho kênh lớn nhất (`Siêu thị điện máy`) và thang màu nhạt dần cho 3 kênh còn lại, đặt tiêu đề có ghi rõ tổng doanh thu (130,0 tỷ VNĐ).",
            "Viết nhận định ngắn đánh giá mức độ tập trung vào kênh bán lẻ truyền thống (`Siêu thị điện máy` + `Đại lý tỉnh`) và tiềm năng mở rộng của kênh TMĐT và B2B."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Channel_Donut`) kèm 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo nêu rõ 3 điều kiện dùng `Donut Chart`, các bước tùy chỉnh `Chart Editor` và nhận xét cơ cấu kênh."
        ),
        "rubric": [
            ("Tiêu chí 1: Nắm vững điều kiện sử dụng biểu đồ tròn/Donut (3.0 điểm)", [
                "Nêu đúng 3 điều kiện áp dụng `Donut Chart` (4 nhóm <= 5 nhóm, tổng tỷ trọng = 100%, tất cả giá trị dương) và chỉ rõ không dùng khi có trên 5 nhóm hoặc các tỷ trọng quá gần nhau khó phân biệt góc (3.0 điểm)."
            ]),
            ("Tiêu chí 2: Thiết lập Donut Chart chuẩn thẩm mỹ và không nhiễu trên Chart Editor (4.5 điểm)", [
                "Chọn đúng `Doughnut chart` (`Pie hole: 50%`), tắt 3D, sắp xếp lát từ lớn đến nhỏ bắt đầu từ vị trí 12 giờ (2.0 điểm).",
                "Hiển thị `Slice label: Percentage` (48,0%, 28,0%, 16,0%, 8,0%), sử dụng phân cấp màu nhấn rõ ràng và ghi tổng doanh thu `130,0 tỷ VNĐ` trong tiêu đề hoặc chú thích (2.5 điểm)."
            ]),
            ("Tiêu chí 3: Nhận định cơ cấu kênh và hình thức trình bày (2.5 điểm)", [
                "Chỉ đúng 2 kênh truyền thống (`Siêu thị điện máy` 48% + `Đại lý tỉnh` 28%) chiếm tới 76% doanh thu, trong khi `TMĐT` (16%) và `B2B` (8%) còn nhiều dư địa tăng trưởng (1.5 điểm).",
                "Đúng dung lượng 450 – 550 từ, diễn đạt súc tích, chuẩn học thuật (1.0 điểm)."
            ])
        ]
    },
    # ===================== M2 (PT - MEDIUM) =====================
    {
        "level": "M2", "bt": "BT1", "time": "45 phút",
        "title": "Kiểm toán và sửa lỗi biểu đồ gây nhiễu trong báo cáo chiến dịch tại Sunhouse",
        "context": (
            "Sau chiến dịch siêu sale 3.3 và 4.4 trên Shopee Mall, nhóm vận hành gian hàng Sunhouse gửi lên Ban Giám đốc "
            "hai biểu đồ được tạo nhanh từ Google Sheets: (1) Biểu đồ tròn 3D hiển thị doanh thu của 9 mã sản phẩm (SKU), và "
            "(2) Biểu đồ cột so sánh tỷ lệ chuyển đổi (CVR) giữa 4 tuần nhưng cắt trục tung bắt đầu từ 3,0% đến 4,2% khiến tuần 4 "
            "trông cao gấp 4 lần tuần 1 dù thực tế chỉ chênh lệch nhỏ."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Dữ liệu tại Sunhouse, bạn được Giám đốc e-Commerce yêu cầu kiểm toán, chỉ rõ "
            "các lỗi bóp méo thông tin trong 2 biểu đồ cũ và thiết kế lại 2 biểu đồ chuẩn mực, trung thực trên `Chart Editor`."
        ),
        "data_intro": "Bảng dữ liệu 2 tập số liệu gốc của chiến dịch Sunhouse Shopee Mall tháng 03–04/2025 (Bảng A: 9 SKU theo doanh thu triệu VNĐ; Bảng B: Tỷ lệ chuyển đổi CVR 4 tuần):",
        "table": """| Ma_SKU | Ten_SKU_BangA | Doanh_Thu_TrVND | Tuan_BangB | Luot_Truy_Cap | Don_Hang | CVR_Pct |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| SH-01 | Nồi chiên SHD4026 | 420 | Tuần 1 | 25000 | 825 | 3.3% |
| SH-02 | Bếp từ đôi SHB9101 | 380 | Tuần 2 | 28000 | 980 | 3.5% |
| SH-03 | Bộ nồi inox SHG2503 | 290 | Tuần 3 | 31000 | 1147 | 3.7% |
| SH-04 | Máy lọc nước SHA8858 | 250 | Tuần 4 | 35000 | 1400 | 4.0% |
| SH-05 | Ấm siêu tốc SHD1182 | 160 | - | - | - | - |
| SH-06 | Quạt điều hòa SHD7727 | 145 | - | - | - | - |
| SH-07 | Nồi cơm điện SHD8606 | 125 | - | - | - | - |
| SH-08 | Chảo chống dính CT26 | 95 | - | - | - | - |
| SH-09 | Máy ép chậm SHD5512 | 85 | - | - | - | - |""",
        "tasks": [
            "Phân tích chi tiết 4 lỗi thiết kế và bóp méo thị giác của 2 biểu đồ cũ (biểu đồ tròn quá 5 nhóm -> 9 lát rối mắt; hiệu ứng 3D làm sai lệch diện tích góc nhìn; cắt trục tung Y từ 3,0% trên biểu đồ cột gây ảo giác tăng gấp 4 lần thực tế chỉ là +0,7 điểm % hay +21,2% tương đối; thiếu sắp xếp và màu nhấn).",
            "Thiết kế lại 2 biểu đồ chuẩn mực trên `Chart Editor` Google Sheets: Biểu đồ 1 dùng `Horizontal Bar Chart` sắp xếp giảm dần 9 SKU (tô màu nhấn Top 3 chiếm 55,9% tổng doanh thu, 6 SKU còn lại màu xám nhạt); Biểu đồ 2 dùng `Line Chart` hoặc `Column Chart` với trục tung Y bắt đầu từ `0%` (tối đa `5%`), gắn nhãn giá trị trực tiếp (`3,3%`, `3,5%`, `3,7%`, `4,0%`).",
            "So sánh tác động ra quyết định quản trị giữa việc đọc biểu đồ bị cắt trục so với biểu đồ trung thực và nêu 3 nguyên tắc vàng kiểm duyệt biểu đồ trước khi gửi Ban Giám đốc."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Data`, `02_Redesigned_Charts`) kèm 01 báo cáo kiểm toán Markdown (500 – 600 từ).\n"
            "- Báo cáo phân tích rõ 4 lỗi biểu đồ cũ, mô tả cấu hình 2 biểu đồ mới và bộ 3 nguyên tắc kiểm duyệt."
        ),
        "rubric": [
            ("Tiêu chí 1: Nhận diện và phân tích sắc bén 4 lỗi trực quan hóa (3.5 điểm)", [
                "Chỉ đúng tác hại của Pie 3D với 9 SKU (khó so sánh góc 145 tr vs 125 tr vs 95 tr, phối cảnh 3D phóng đại lát phía trước) (1.5 điểm).",
                "Phân tích chính xác hiệu ứng cắt trục Y (truncated Y-axis) trên Column Chart: chiều cao cột tuần 4 `(4.0-3.0)=1.0` trông gấp 3,33 lần tuần 1 `(3.3-3.0)=0.3`, dù thực tế CVR chỉ tăng từ `3,3%` lên `4,0%` (+21,2% tương đối) (2.0 điểm)."
            ]),
            ("Tiêu chí 2: Thiết kế lại 2 biểu đồ chuẩn mực trên Chart Editor (4.0 điểm)", [
                "Biểu đồ 1: `Horizontal Bar Chart` sắp xếp giảm dần đủ 9 SKU (tổng 1.950 tr), tô màu nhấn đúng Top 3 (`SH-01`, `SH-02`, `SH-03` = 1.090 tr, chiếm 55,9%), bật `Data labels`, tắt `Legend` thừa (2.0 điểm).",
                "Biểu đồ 2: Trục tung Y bắt đầu chuẩn từ `0%` (`Min = 0`), nhãn giá trị đầy đủ, bỏ 3D và đường lưới phụ gây rối (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Bộ nguyên tắc kiểm duyệt và chất lượng trình bày (2.5 điểm)", [
                "Nêu 3 nguyên tắc kiểm duyệt có tính ứng dụng cao (Trục Y biểu đồ cột luôn bằng 0; Tối đa 5 lát cho Pie/Donut & cấm 3D; Tỷ lệ mực-dữ liệu tối ưu + màu nhấn có chủ đích) (1.5 điểm).",
                "Đúng dung lượng 500 – 600 từ, lập luận chặt chẽ, văn phong học thuật (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M2", "bt": "BT2", "time": "45 phút",
        "title": "Trực quan hóa cơ cấu đóng góp theo kênh bằng Stacked Column Chart tại Lock&Lock Việt Nam",
        "context": (
            "Lock&Lock Việt Nam theo dõi đồng thời tổng quy mô doanh thu và tỷ trọng đóng góp của 3 nhóm sản phẩm "
            "(Bình giữ nhiệt, Hộp bảo quản thực phẩm, Điện gia dụng nhỏ) qua 4 quý năm 2024. Việc dùng 4 biểu đồ tròn rời rạc "
            "cho 4 quý khiến người xem không nhìn thấy được sự thay đổi cả về quy mô tuyệt đối lẫn tỷ trọng theo thời gian."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích Kinh doanh tại Lock&Lock Việt Nam, bạn cần chuyển đổi bảng dữ liệu 4 quý "
            "thành 02 biểu đồ cột chồng (`Stacked Column Chart` và `100% Stacked Column Chart`) trên `Chart Editor` để làm rõ "
            "đâu là động lực tăng trưởng quy mô và nhóm hàng nào đang mở rộng thị phần nội bộ."
        ),
        "data_intro": "Bảng dữ liệu doanh thu 4 quý năm 2024 theo 3 nhóm sản phẩm tại Lock&Lock Việt Nam (đơn vị: tỷ VNĐ):",
        "table": """| Quy | Binh_Giu_Nhiet | Hop_Bao_Quan | Dien_Gia_Dung_Nho | Tong_Quy |
| :--- | :---: | :---: | :---: | :---: |
| Q1/2024 | 18.0 | 14.0 | 8.0 | 40.0 |
| Q2/2024 | 22.5 | 15.0 | 12.5 | 50.0 |
| Q3/2024 | 27.0 | 15.6 | 17.4 | 60.0 |
| Q4/2024 | 31.5 | 16.0 | 27.5 | 75.0 |""",
        "tasks": [
            "Giải thích sự khác biệt về mục đích truyền đạt giữa `Stacked Column Chart` (so sánh đồng thời tổng quy mô từng quý và đóng góp tuyệt đối) và `100% Stacked Column Chart` (tập trung so sánh sự dịch chuyển cơ cấu tỷ trọng %).",
            "Thiết lập cả 2 biểu đồ trên `Chart Editor` Google Sheets (chỉ chọn 3 cột nhóm sản phẩm, không đưa cột `Tong_Quy` vào chuỗi xếp chồng): đồng bộ bảng màu 3 nhóm trên cả 2 biểu đồ, đặt `Legend` phía trên, bật `Data labels` và tinh giản đường lưới.",
            "Phân tích sự chuyển dịch cơ cấu rõ nét nhất từ Q1 sang Q4/2024 và đề xuất 2 ưu tiên chuẩn bị nguồn hàng cho năm 2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Stacked_Charts`) chứa đồng bộ 2 biểu đồ và 01 báo cáo Markdown (500 – 600 từ).\n"
            "- Báo cáo gồm so sánh kỹ thuật 2 dạng cột chồng, bảng tỷ trọng % theo quý và phân tích chuyển dịch danh mục."
        ),
        "rubric": [
            ("Tiêu chí 1: Phân biệt chính xác 2 loại biểu đồ cột chồng và tránh lỗi gộp tổng (3.0 điểm)", [
                "Giải thích đúng công năng của `Stacked Column` (quy mô tổng tăng từ 40 lên 75 tỷ) và `100% Stacked Column` (tỷ trọng `Điện gia dụng nhỏ` tăng từ 20,0% lên 36,7%) (2.0 điểm).",
                "Không chọn nhầm cột `Tong_Quy` vào chuỗi vẽ biểu đồ (lỗi nhân đôi chiều cao cột) (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Thiết lập thẩm mỹ đồng bộ trên Chart Editor (4.0 điểm)", [
                "Vẽ chuẩn cả 2 biểu đồ (`Stacking: Standard` và `Stacking: 100%`), giữ đồng nhất 3 màu cho 3 nhóm sản phẩm trên cả 2 biểu đồ (2.0 điểm).",
                "Bật `Data labels`, đặt `Legend` gọn phía trên, trục Y bắt đầu từ `0`, tiêu đề có thông điệp rõ ràng (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích chuyển dịch số liệu và đề xuất nguồn hàng (3.0 điểm)", [
                "Tính và phân tích chính xác: tổng doanh thu tăng +87,5% (40 -> 75 tỷ), trong đó `Điện gia dụng nhỏ` tăng nhanh nhất +243,8% (8 -> 27,5 tỷ, tỷ trọng nhảy từ 20,0% lên 36,7%), trong khi `Hộp bảo quản` tăng chậm (+14,3%, tỷ trọng giảm từ 35,0% xuống 21,3%) (2.0 điểm).",
                "Đề xuất kế hoạch nhập hàng và trưng bày năm 2025 sát số liệu, báo cáo đúng 500 – 600 từ (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M2", "bt": "BT3", "time": "45 phút",
        "title": "So sánh hiệu suất bán hàng đa vùng bằng Clustered Column Chart tại Kangaroo",
        "context": (
            "Kangaroo cần đối chiếu doanh số giữa 2 nhóm sản phẩm chủ lực (Máy lọc nước RO và Quạt điều hòa/Làm mát) "
            "tại 4 khu vực thị trường (Miền Bắc, Miền Trung, Đông Nam Bộ, Tây Nam Bộ) trong nửa đầu năm 2025 để phân bổ "
            "đúng ngân sách trưng bày mùa nắng nóng."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Thị trường tại Kangaroo, bạn nhận được bảng doanh số 4 vùng và cần sử dụng "
            "`Clustered Column Chart` (Biểu đồ cột nhóm) trên Google Sheets để đặt cạnh nhau hai dòng sản phẩm trong từng vùng, "
            "qua đó làm nổi bật sự khác biệt nhu cầu theo đặc thù khí hậu và nguồn nước."
        ),
        "data_intro": "Bảng doanh số nửa đầu năm 2025 của 2 nhóm sản phẩm chủ lực Kangaroo tại 4 khu vực (đơn vị: tỷ VNĐ):",
        "table": """| Khu_Vuc | May_Loc_Nuoc_RO | Quat_Dieu_Hoa | Chenh_Lech_TyVND |
| :--- | :---: | :---: | :---: |
| Miền Bắc | 58.0 | 32.0 | 26.0 |
| Đông Nam Bộ | 46.0 | 44.0 | 2.0 |
| Miền Trung | 31.0 | 39.0 | -8.0 |
| Tây Nam Bộ | 38.0 | 25.0 | 13.0 |""",
        "tasks": [
            "Giải thích lý do chọn `Clustered Column Chart` (cột ghép cặp theo từng khu vực) thay vì `Line Chart` (vì trục X là khu vực địa lý rời rạc, không phải chuỗi thời gian) hay `Pie Chart`.",
            "Thiết lập `Clustered Column Chart` trên `Chart Editor` (trục X = `Khu_Vuc`, 2 chuỗi = `May_Loc_Nuoc_RO` và `Quat_Dieu_Hoa`, không đưa cột `Chenh_Lech_TyVND` vào): chọn cặp màu tương phản hài hòa (xanh dương cho Máy lọc nước, cam ấm cho Quạt điều hòa), bật `Data labels`, trục Y từ `0`, tinh gọn đường lưới và viết tiêu đề nêu rõ phát hiện chính.",
            "Phân tích đặc điểm nhu cầu từng vùng (đặc biệt sự đảo chiều tại `Miền Trung` và cân bằng tại `Đông Nam Bộ`) để đề xuất phân bổ ngân sách marketing điểm bán theo vùng."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Regional_Clustered`) kèm 01 báo cáo phân tích Markdown (500 – 600 từ).\n"
            "- Báo cáo bao gồm lập luận chọn biểu đồ cột nhóm, cấu hình `Chart Editor` và phân tích chiến lược vùng."
        ),
        "rubric": [
            ("Tiêu chí 1: Chọn đúng Clustered Column Chart và phản biện sai lầm dùng Line Chart (3.0 điểm)", [
                "Giải thích chuẩn mực vì sao không dùng `Line Chart` cho biến phân loại địa lý (`Khu_Vuc`) vì đường nối tạo ảo giác liên tục không có thật (1.5 điểm).",
                "Chọn chuẩn `Clustered Column Chart` và loại cột `Chenh_Lech_TyVND` khỏi dải vẽ để giữ 2 cột so sánh trực diện (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tùy chỉnh Chart Editor trực quan và sạch sẽ (4.0 điểm)", [
                "Phối màu có tính liên tưởng sản phẩm (xanh dương – lọc nước, cam – làm mát), đặt trục Y `Min = 0`, bật `Data labels` rõ nét (2.5 điểm).",
                "Đặt `Legend` phía trên, giảm độ đậm `Gridlines`, tiêu đề rõ nghĩa kèm đơn vị `tỷ VNĐ` (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích nhu cầu vùng và đề xuất marketing (3.0 điểm)", [
                "Chỉ đúng `Miền Bắc` dẫn đầu Máy lọc nước (58,0 tỷ, gấp 1,81 lần Quạt điều hòa), `Miền Trung` là vùng duy nhất Quạt điều hòa (39,0 tỷ) vượt Máy lọc nước (31,0 tỷ), và `Đông Nam Bộ` cân bằng ở quy mô cao (46 vs 44 tỷ) (2.0 điểm).",
                "Đề xuất phân bổ ngân sách truyền thông mùa nắng nóng tập trung mạnh cho Quạt điều hòa ở `Miền Trung` & `Đông Nam Bộ`, còn `Miền Bắc` & `Tây Nam Bộ` ưu tiên chiến dịch lọc nước sạch/nhiễm mặn; báo cáo đủ 500 – 600 từ (1.0 điểm)."
            ])
        ]
    },
    # ===================== M3 (VDNC - FAIR) =====================
    {
        "level": "M3", "bt": "BT1", "time": "50 phút",
        "title": "Xây dựng Combo Chart hai trục tung từ Pivot Table đánh giá doanh thu và biên lợi nhuận tại Sunhouse",
        "context": (
            "Trên sàn Shopee Mall, Sunhouse thường xuyên tham gia các đợt Mega Sale (3.3, 4.4, 5.5, 6.6). Doanh số các tháng "
            "Mega Sale tăng vọt nhờ trợ giá và voucher lớn, nhưng biên lợi nhuận gộp lại có xu hướng bị nén xuống. Ban Lãnh đạo "
            "cần một biểu đồ kết hợp (`Combo Chart`) thể hiện đồng thời quy mô doanh thu (tỷ VNĐ) và tỷ suất biên lợi nhuận (%)."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích Thương mại Điện tử tại Sunhouse, bạn nhận bảng giao dịch 12 chiến dịch từ "
            "tháng 01 đến tháng 06/2025. Bạn cần tạo Pivot Table tổng hợp theo tháng (kèm `Calculated Field` tính Biên gộp %), "
            "sau đó vẽ `Combo Chart` 2 trục tung trực tiếp trên `Chart Editor` (Cột = Doanh thu, Đường = Biên lợi nhuận gộp %)."
        ),
        "data_intro": "Bảng dữ liệu 12 đợt chiến dịch Shopee Mall nửa đầu năm 2025 tại Sunhouse (đơn vị tiền: triệu VNĐ):",
        "table": """| Ma_Dot | Thang | Loai_Chien_Dich | Doanh_Thu_Tr | Loi_Nhuan_Gop_Tr |
| :--- | :---: | :--- | :---: | :---: |
| C01 | T01 | Ngày thường | 1200 | 420 |
| C02 | T01 | Sale giữa tháng | 900 | 288 |
| C03 | T02 | Ngày thường | 1100 | 385 |
| C04 | T02 | Sale giữa tháng | 800 | 256 |
| C05 | T03 | Ngày thường | 1150 | 402.5 |
| C06 | T03 | Mega Sale 3.3 | 2350 | 611 |
| C07 | T04 | Ngày thường | 1250 | 437.5 |
| C08 | T04 | Mega Sale 4.4 | 1950 | 526.5 |
| C09 | T05 | Ngày thường | 1300 | 455 |
| C10 | T05 | Mega Sale 5.5 | 2100 | 546 |
| C11 | T06 | Ngày thường | 1350 | 472.5 |
| C12 | T06 | Mega Sale 6.6 | 2850 | 684 |""",
        "tasks": [
            "Dựng Pivot Table theo `Rows = Thang`, `Values` gồm `Doanh_Thu_Tr` (`SUM`) và `Calculated Field` `Bien_Gop_Pct = SUM(Loi_Nhuan_Gop_Tr)/SUM(Doanh_Thu_Tr)` (`Custom`), sắp xếp theo thứ tự `T01` -> `T06`.",
            "Từ Pivot Table trên, tạo 01 `Combo Chart` trên `Chart Editor`: thiết lập `Doanh_Thu_Tr` là `Columns` gắn `Left axis` (bắt đầu từ `0`), thiết lập `Bien_Gop_Pct` là `Line` gắn `Right axis` (khoảng `0%` đến `40%`), bật `Data labels` cho cả 2 chuỗi và áp dụng màu nhấn phân tách rõ cột (xanh nhạt/xám) với đường (đỏ cam nổi bật).",
            "Giải thích lý do bắt buộc dùng 2 trục tung (`Left axis` và `Right axis`) trong trường hợp này và nêu lưu ý khi đọc biểu đồ 2 trục để tránh hiểu nhầm thị giác.",
            "Phân tích nghịch lý giữa tháng cao điểm doanh thu (`T06`: 4.200 triệu) với sự sụt giảm của biên lợi nhuận gộp (`33,7%` ở T01–T02 xuống còn `27,5%` ở T06), từ đó đề xuất giải pháp cân bằng biên lợi nhuận cho đợt Mega Sale 7.7."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Campaign`, `02_Pivot_ComboChart`) kèm 01 báo cáo phân tích Markdown (600 – 700 từ).\n"
            "- Báo cáo bao gồm cấu hình Pivot + `Combo Chart` 2 trục tung, bảng số liệu 6 tháng và khuyến nghị tối ưu Mega Sale."
        ),
        "rubric": [
            ("Tiêu chí 1: Kết nối chuẩn xác Pivot Table (có Calculated Field) sang Combo Chart (3.0 điểm)", [
                "Dựng Pivot Table tính đúng `Bien_Gop_Pct` bằng `Calculated Field` (`Custom`) không sai trọng số (1.5 điểm).",
                "Vẽ `Combo Chart` trực tiếp từ vùng Pivot Table, thiết lập chuẩn `Doanh_Thu_Tr` = Columns (`Left axis`) và `Bien_Gop_Pct` = Line (`Right axis`) (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tùy chỉnh thẩm mỹ Chart Editor và tính chính xác số liệu 6 tháng (3.5 điểm)", [
                "Tính chuẩn số liệu 6 tháng: `T01` (2.100 tr | 33,7%), `T02` (1.900 tr | 33,7%), `T03` (3.500 tr | 29,0%), `T04` (3.200 tr | 30,1%), `T05` (3.400 tr | 29,4%), `T06` (4.200 tr | 27,5%) (2.0 điểm).",
                "Gắn nhãn trục rõ ràng kèm đơn vị cho cả 2 trục (`Triệu VNĐ` bên trái, `%` bên phải), màu nhãn khớp màu chuỗi dữ liệu, đặt `Min = 0` và bỏ các đường lưới rối mắt (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích nghịch lý Doanh thu – Biên gộp và giải pháp (2.5 điểm)", [
                "Giải thích đúng bản chất 2 đơn vị đo khác nhau (triệu VNĐ vs %) bắt buộc dùng trục kép, đồng thời chỉ ra dù biên giảm xuống 27,5% ở `T06`, tổng tiền lãi gộp vẫn đạt đỉnh 1.156,5 triệu nhờ quy mô doanh thu tăng gấp đôi T01 (1.5 điểm).",
                "Đề xuất giải pháp nâng biên Mega Sale 7.7 (bán combo nồi chiên + phụ kiện biên cao, giới hạn mã giảm sâu chỉ cho SKU tồn lâu) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày chuẩn mực và nhất quán (1.0 điểm)", [
                "Đạt 600 – 700 từ, số liệu nhất quán 100% giữa Pivot Table, biểu đồ và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M3", "bt": "BT2", "time": "50 phút",
        "title": "Thiết kế biểu đồ nhấn trọng tâm (Spotlight Bar Chart) từ Pivot Table phân tích chi nhánh tại Lock&Lock Việt Nam",
        "context": (
            "Lock&Lock Việt Nam vận hành mạng lưới showroom tại các trung tâm thương mại lớn ở Hà Nội, TP.HCM và Đà Nẵng. "
            "Khi trình bày hiệu suất 8 showroom trong cuộc họp Ban Giám đốc, một biểu đồ cột đầy đủ 8 màu sặc sỡ khác nhau "
            "khiến lãnh đạo mất tập trung và khó nhận ra ngay 2 showroom đang dưới ngưỡng hoàn thành kế hoạch 85%."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích Bán lẻ tại Lock&Lock Việt Nam, bạn cần dựng Pivot Table tổng hợp tỷ lệ hoàn thành "
            "kế hoạch của 8 showroom quý I/2025, sau đó áp dụng kỹ thuật màu nhấn chiến lược (`Spotlight Color` — dùng kỹ thuật "
            "tách chuỗi hoặc định dạng điểm màu trong `Chart Editor`) để làm nổi bật tức thì 2 showroom cần hỗ trợ."
        ),
        "data_intro": "Bảng dữ liệu doanh thu thực tế và chỉ tiêu kế hoạch quý I/2025 của 8 showroom Lock&Lock Việt Nam (đơn vị: tỷ VNĐ):",
        "table": """| Ma_SR | Ten_Showroom | Thanh_Pho | Thuc_Dat_Ty | Ke_Hoach_Ty |
| :--- | :--- | :--- | :---: | :---: |
| LL-01 | Vincom Đồng Khởi | TP.HCM | 9.6 | 8.5 |
| LL-02 | Aeon Mall Tân Phú | TP.HCM | 8.8 | 8.0 |
| LL-03 | Royal City | Hà Nội | 7.6 | 7.5 |
| LL-04 | Times City | Hà Nội | 6.8 | 7.0 |
| LL-05 | Crescent Mall | TP.HCM | 6.2 | 6.5 |
| LL-06 | Lotte Mall West Lake | Hà Nội | 7.4 | 7.0 |
| LL-07 | Vincom Đà Nẵng | Đà Nẵng | 4.0 | 5.0 |
| LL-08 | Giga Mall Thủ Đức | TP.HCM | 4.6 | 6.0 |""",
        "tasks": [
            "Tạo Pivot Table tổng hợp theo `Ten_Showroom` kèm `Calculated Field` `Ty_Le_Dat_KH = SUM(Thuc_Dat_Ty)/SUM(Ke_Hoach_Ty)` (`Custom`), sắp xếp giảm dần từ cao nhất đến thấp nhất.",
            "Tạo biểu đồ `Horizontal Bar Chart` với kỹ thuật màu nhấn `Spotlight`: định dạng riêng điểm dữ liệu (`Customize -> Series -> Format data point`) tô màu đỏ cam nổi bật cho 2 showroom dưới ngưỡng `85%` (`Vincom Đà Nẵng` và `Giga Mall Thủ Đức`), tô màu xanh đậm cho nhóm vượt `100%` và màu xám nhạt cho nhóm cận chuẩn (`85% – 99%`).",
            "Bổ sung 1 cột tham chiếu `Muc_Tieu = 100%` (hoặc chú thích ngưỡng 85%/100% trong tiêu đề phụ), bật `Data labels` dạng phần trăm, tắt `Legend` thừa và viết tiêu đề chủ động mang thông điệp (Action Title).",
            "Phân tích mức độ chênh lệch giữa nhóm dẫn đầu (`Vincom Đồng Khởi`, `Aeon Mall Tân Phú`) và 2 điểm yếu (`Giga Mall Thủ Đức`, `Vincom Đà Nẵng`), đề xuất 2 hành động khắc phục cho quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Showroom`, `02_Pivot_SpotlightChart`) kèm 01 báo cáo Markdown (600 – 700 từ).\n"
            "- Báo cáo mô tả rõ kỹ thuật `Format data point` tô màu nhấn, bảng xếp hạng 8 showroom và đề xuất quản trị."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập Pivot Table và sắp xếp thứ hạng chính xác (2.5 điểm)", [
                "Tính đúng `Ty_Le_Dat_KH` cho cả 8 showroom bằng `Calculated Field` và sắp xếp giảm dần chuẩn xác (1.5 điểm).",
                "Kết quả chuẩn: `Vincom Đồng Khởi` (112,9%), `Aeon Mall Tân Phú` (110,0%), `Lotte Mall West Lake` (105,7%), `Royal City` (101,3%), `Times City` (97,1%), `Crescent Mall` (95,4%), `Vincom Đà Nẵng` (80,0%), `Giga Mall Thủ Đức` (76,7%) (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Ứng dụng chuẩn mực kỹ thuật màu nhấn Spotlight trên Chart Editor (4.0 điểm)", [
                "Dùng `Horizontal Bar Chart` không bị nghiêng chữ nhãn showroom, bật `Data labels` phần trăm và trục giá trị bắt đầu từ `0%` (1.5 điểm).",
                "Thực hiện đúng kỹ thuật `Format data point` phân tầng màu sắc có chủ đích (đỏ cam nổi bật cho 2 showroom `< 85%`, xám trung tính cho nhóm giữa, xanh nhấn cho nhóm vượt chỉ tiêu), tiêu đề biểu đồ mang thông điệp hành động rõ ràng (2.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích hiệu suất và đề xuất hành động (2.5 điểm)", [
                "Chỉ đúng toàn hệ thống đạt 55,0 / 55,5 tỷ (99,1%), trong đó riêng 2 showroom dưới chuẩn (`Giga Mall Thủ Đức` hụt -1,4 tỷ và `Vincom Đà Nẵng` hụt -1,0 tỷ) kéo hụt tổng cộng -2,4 tỷ (1.5 điểm).",
                "Đề xuất 2 hành động thực tế cho 2 showroom yếu (khảo sát lưu lượng & điều chỉnh cơ cấu hàng giá mềm cho Thủ Đức, đẩy chiến dịch du lịch & khách địa phương tại Đà Nẵng) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và tính nhất quán (1.0 điểm)", [
                "Đúng dung lượng 600 – 700 từ, số liệu khớp tuyệt đối giữa Pivot Table, biểu đồ và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M3", "bt": "BT3", "time": "55 phút",
        "title": "Trực quan hóa phân bổ đơn hàng theo khung giá và chi phí bảo hành từ Pivot Table tại Kangaroo",
        "context": (
            "Kangaroo cung cấp nhiều phân khúc máy lọc nước từ phổ thông (dưới 5 triệu) đến cao cấp Hydrogen Ion kiềm (trên 12 triệu). "
            "Tuy nhiên, bộ phận Dịch vụ Hậu mãi ghi nhận tỷ lệ yêu cầu bảo hành kỹ thuật trong 6 tháng đầu không đồng đều giữa các phân khúc "
            "và cần biểu đồ trực quan hóa để báo cáo Ban Kỹ thuật – Kinh doanh."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Dữ liệu Sản phẩm tại Kangaroo, bạn tiếp nhận bảng dữ liệu bán hàng và bảo hành "
            "quý I/2025 của 10 model thuộc 4 phân khúc giá. Bạn cần tổng hợp bằng Pivot Table và thiết kế `Combo Chart` kết hợp "
            "Cột (Sản lượng bán ra) với Đường (Tỷ lệ phát sinh bảo hành %) để phát hiện phân khúc có rủi ro chất lượng cao."
        ),
        "data_intro": "Bảng dữ liệu sản lượng bán và lượt bảo hành quý I/2025 của 10 model máy lọc nước Kangaroo:",
        "table": """| Model | Phan_Khuc_Gia | So_Luong_Ban | Luot_Bao_Hanh | Chi_Phi_BH_TrVND |
| :--- | :--- | :---: | :---: | :---: |
| KG-100A | Phổ thông (<5tr) | 1800 | 126 | 189 |
| KG-100B | Phổ thông (<5tr) | 1400 | 98 | 147 |
| KG-200A | Trung cấp (5-8tr) | 1500 | 54 | 97.2 |
| KG-200B | Trung cấp (5-8tr) | 1300 | 44 | 79.2 |
| KG-200C | Trung cấp (5-8tr) | 1200 | 42 | 75.6 |
| KG-300A | Cận cao cấp (8-12tr) | 900 | 27 | 59.4 |
| KG-300B | Cận cao cấp (8-12tr) | 700 | 19 | 41.8 |
| KG-400A | Cao cấp (>12tr) | 450 | 18 | 54.0 |
| KG-400B | Cao cấp (>12tr) | 350 | 16 | 48.0 |
| KG-400C | Cao cấp (>12tr) | 200 | 10 | 30.0 |""",
        "tasks": [
            "Dựng Pivot Table theo `Rows = Phan_Khuc_Gia` (sắp xếp theo trật tự phân khúc giá tăng dần), tổng hợp `So_Luong_Ban` (`SUM`), `Luot_Bao_Hanh` (`SUM`), `Chi_Phi_BH_TrVND` (`SUM`) và 2 `Calculated Field` (`Custom`): `Ty_Le_BH = SUM(Luot_Bao_Hanh)/SUM(So_Luong_Ban)` và `CP_BH_Moi_May = SUM(Chi_Phi_BH_TrVND)*1000/SUM(So_Luong_Ban)` (nghìn VNĐ/máy bán ra).",
            "Thiết kế `Combo Chart` từ Pivot Table trên `Chart Editor`: Cột = `So_Luong_Ban` (`Left axis`), Đường = `Ty_Le_BH` (`Right axis`, định dạng %), tô nhấn phân khúc có tỷ lệ bảo hành cao nhất, gắn nhãn giá trị trực tiếp và đặt tiêu đề mô tả rõ phát hiện chính.",
            "Phân tích hình thái chữ U bất thường của tỷ lệ bảo hành: rất cao ở `Phổ thông (<5tr)`, thấp nhất ở `Trung cấp` & `Cận cao cấp`, nhưng lại bật tăng trở lại ở `Cao cấp (>12tr)` kèm chi phí bảo hành bình quân mỗi máy cao nhất.",
            "Đề xuất 3 hành động phối hợp giữa Kiểm soát chất lượng (QA) và Dịch vụ lắp đặt để hạ tỷ lệ bảo hành của phân khúc `Phổ thông` và `Cao cấp` dưới ngưỡng 3,5% trong quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Warranty`, `02_Pivot_Combo_QA`) kèm 01 báo cáo Markdown (600 – 700 từ).\n"
            "- Báo cáo bao gồm công thức `Calculated Field`, cấu hình `Combo Chart`, bảng số liệu 4 phân khúc và 3 giải pháp QA."
        ),
        "rubric": [
            ("Tiêu chí 1: Dựng Pivot Table và Calculated Field chính xác (2.5 điểm)", [
                "Tính chuẩn `Ty_Le_BH` (`=SUM(Luot_Bao_Hanh)/SUM(So_Luong_Ban)`) và `CP_BH_Moi_May` (`Custom`), sắp xếp đúng thứ tự phân khúc giá từ thấp đến cao (1.5 điểm).",
                "Kết quả chuẩn: `Phổ thông` (3.200 máy, 224 lượt, 7,00%, 105,0 nghìn/máy); `Trung cấp` (4.000 máy, 140 lượt, 3,50%, 63,0 nghìn/máy); `Cận cao cấp` (1.600 máy, 46 lượt, 2,88%, 63,3 nghìn/máy); `Cao cấp` (1.000 máy, 44 lượt, 4,40%, 132,0 nghìn/máy) (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Thiết kế Combo Chart 2 trục tung chuẩn mực trên Chart Editor (3.5 điểm)", [
                "Trục trái = `So_Luong_Ban` (`Min = 0`), Trục phải = `Ty_Le_BH` (`Min = 0%`, `Max = 8%`), hiển thị rõ đường cong chữ U của tỷ lệ bảo hành (2.0 điểm).",
                "Bật `Data labels`, tinh gọn đường lưới, phối màu phân biệt rõ cột và đường, đặt tiêu đề mang thông điệp (Action Title) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích kỹ thuật – kinh doanh và giải pháp hạ tỷ lệ bảo hành (3.0 điểm)", [
                "Chỉ đúng nghịch lý chữ U: `Phổ thông` chiếm 49,3% tổng số lượt bảo hành (224/454 lượt) với tỷ lệ 7,0%, còn `Cao cấp` tuy chỉ bán 1.000 máy nhưng tỷ lệ bảo hành bật lên 4,4% và chi phí bảo hành/máy cao nhất toàn hãng (132 nghìn/máy — gấp 2,1 lần Trung cấp) (1.5 điểm).",
                "Đưa ra 3 giải pháp thực tiễn (siết kiểm tra linh kiện đầu vào cho dòng Phổ thông, chuẩn hóa checklist lắp đặt điện phân/áp lực nước cho dòng Ion kiềm Cao cấp, cảnh báo tự động model có tỷ lệ BH > 4%) (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và tính nhất quán số liệu (1.0 điểm)", [
                "Đạt 600 – 700 từ, số liệu khớp 100% giữa bảng tính, biểu đồ và báo cáo (1.0 điểm)."
            ])
        ]
    },
    # ===================== M4 (ST - GOOD) =====================
    {
        "level": "M4", "bt": "BT1", "time": "55 phút",
        "title": "Xây dựng bộ 3 biểu đồ bổ trợ phân tích hiệu quả quảng cáo và doanh thu Shopee Mall tại Sunhouse",
        "context": (
            "Một biểu đồ đơn lẻ hiếm khi trả lời đủ các góc độ của một chiến dịch thương mại điện tử. Để đánh giá toàn diện "
            "quý I/2025 của gian hàng Sunhouse trên Shopee Mall, Giám đốc Kinh doanh cần nhìn đồng thời 3 lớp thông tin: "
            "(1) Xu hướng doanh thu & chi phí quảng cáo theo tháng, (2) Cơ cấu tỷ trọng doanh thu theo nguồn lưu lượng, và "
            "(3) Xếp hạng ROAS từng nhóm sản phẩm."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Trực quan hóa Dữ liệu tại Sunhouse, bạn tiếp nhận bảng dữ liệu tổng hợp quý I/2025 "
            "và cần sáng tạo bộ 3 biểu đồ bổ trợ chặt chẽ cho nhau (cùng một hệ bảng màu thương hiệu đỏ Sunhouse – xám trung tính – xanh navy) "
            "giúp lãnh đạo ra quyết định phân bổ ngân sách quảng cáo quý II trong vòng 3 phút đọc."
        ),
        "data_intro": "Bảng dữ liệu 2 chiều chiến dịch Sunhouse Shopee Mall quý I/2025 (đơn vị tiền: triệu VNĐ):",
        "table": """| Thang | Nhom_SP | Nguon_Traffic | Chi_Phi_Ads | Doanh_Thu |
| :--- | :--- | :--- | :---: | :---: |
| T01 | Nồi chiên không dầu | Shopee Ads | 180 | 1080 |
| T01 | Bếp từ & Gia dụng lớn | Shopee Live | 140 | 770 |
| T01 | Bộ nồi & Chảo | Tự nhiên (Organic) | 0 | 650 |
| T02 | Nồi chiên không dầu | Shopee Ads | 210 | 1155 |
| T02 | Bếp từ & Gia dụng lớn | Shopee Live | 160 | 960 |
| T02 | Bộ nồi & Chảo | Tự nhiên (Organic) | 0 | 685 |
| T03 | Nồi chiên không dầu | Shopee Ads | 260 | 1300 |
| T03 | Bếp từ & Gia dụng lớn | Shopee Live | 220 | 1540 |
| T03 | Bộ nồi & Chảo | Tự nhiên (Organic) | 0 | 760 |
| T03 | Máy lọc nước | Affiliate KOC | 150 | 1050 |""",
        "tasks": [
            "Tạo 3 bảng tổng hợp trung gian (bằng Pivot Table) từ bảng dữ liệu gốc: (1) Theo `Thang` (Tổng Doanh thu, Tổng Chi phí Ads, `Ads/DT %`), (2) Theo `Nguon_Traffic` (Tổng Doanh thu và `% of grand total`), và (3) Theo `Nhom_SP` có chi phí Ads (Tính `ROAS = SUM(Doanh_Thu)/SUM(Chi_Phi_Ads)`).",
            "Thiết kế bộ 3 biểu đồ bổ trợ đồng bộ ngôn ngữ thị giác trên Google Sheets: Biểu đồ 1 (`Combo Chart`: Cột Doanh thu + Đường `Ads/DT %` theo tháng); Biểu đồ 2 (`Donut Chart`: Cơ cấu 4 nguồn Traffic); Biểu đồ 3 (`Horizontal Bar Chart`: Xếp hạng `ROAS` của 3 nhóm có chạy quảng cáo kèm màu nhấn cho nhóm ROAS cao nhất).",
            "Kiểm tra tính nhất quán thị giác giữa 3 biểu đồ (cùng font chữ, cùng bảng màu tối đa 3 sắc độ, tiêu đề chủ động đồng dạng, không lặp lại chú thích thừa).",
            "Tổng hợp câu chuyện dữ liệu rút ra từ 3 biểu đồ (xu hướng hiệu suất giảm nhẹ ở `Shopee Ads` vs sự bứt phá của `Shopee Live` và `Affiliate KOC`) và đề xuất phân bổ ngân sách quảng cáo quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Shopee`, `02_Pivots`, `03_Three_Charts_Suite`) kèm 01 báo cáo Markdown (650 – 750 từ).\n"
            "- Báo cáo trình bày rõ kiến trúc 3 biểu đồ bổ trợ, quy chuẩn màu sắc đồng bộ, số liệu đối chiếu và khuyến nghị ngân sách Q2."
        ),
        "rubric": [
            ("Tiêu chí 1: Tạo đúng 3 bảng Pivot Table nguồn cho 3 góc nhìn (2.5 điểm)", [
                "Tính đúng kết quả 3 bảng tổng hợp: Theo tháng `T01` (DT 2.500 | Ads 320 | 12,8%), `T02` (DT 2.800 | Ads 370 | 13,2%), `T03` (DT 4.650 | Ads 630 | 13,5%); Tổng Q1 = 9.950 tr (1.5 điểm).",
                "Tính chuẩn cơ cấu Traffic: `Shopee Ads` 3.535 tr (35,5%), `Shopee Live` 3.270 tr (32,9%), `Organic` 2.095 tr (21,1%), `Affiliate KOC` 1.050 tr (10,6%); và `ROAS` 3 nhóm có Ads: `Affiliate KOC - Máy lọc nước` 7,00x, `Shopee Live - Bếp từ` 6,29x, `Shopee Ads - Nồi chiên` 5,44x (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Thiết kế bộ 3 biểu đồ bổ trợ đồng bộ và không nhiễu (3.5 điểm)", [
                "Chọn đúng 3 loại biểu đồ tương ứng 3 mục tiêu (`Combo Chart`, `Donut Chart`, `Horizontal Bar Chart`) không dùng lẫn lộn (1.5 điểm).",
                "Đồng bộ hệ màu (tối đa 3 màu chủ đạo), trục giá trị chuẩn từ `0`, bật `Data labels`, tiêu đề chủ động thể hiện rõ insight trên từng biểu đồ (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích tổng hợp và đề xuất phân bổ ngân sách Q2 (3.0 điểm)", [
                "Kết nối mạch lạc phát hiện từ cả 3 biểu đồ: `Shopee Ads` trên Nồi chiên đang có xu hướng giảm dần ROAS (T01: 6,0x -> T02: 5,5x -> T03: 5,0x), ngược lại `Shopee Live` tăng hiệu suất mạnh (5,5x -> 6,0x -> 7,0x) và `Affiliate KOC` đạt đỉnh 7,0x ngay tháng đầu triển khai (1.5 điểm).",
                "Đề xuất tái phân bổ ngân sách Q2 cụ thể (giữ trần `Ads/DT <= 13%`, chuyển dịch 20% ngân sách từ `Shopee Ads` sang mở rộng `Shopee Live` và `Affiliate KOC`) (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày chuẩn mực và nhất quán (1.0 điểm)", [
                "Đạt 650 – 750 từ, bố cục thuyết phục, số liệu khớp 100% giữa bảng tính và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M4", "bt": "BT2", "time": "55 phút",
        "title": "Sáng tạo hệ thống biểu đồ phân tích phễu chuyển đổi và tỷ lệ quay lại tại Lock&Lock Việt Nam",
        "context": (
            "Để giảm sự phụ thuộc vào chi phí quảng cáo thu hút khách mới, Lock&Lock Việt Nam phát triển mạnh chương trình "
            "Thành viên Online (Lock&Lock Membership). Phòng Marketing cần trực quan hóa đồng thời hành trình chuyển đổi từ "
            "lượt truy cập thành khách mua lặp lại (Phễu mua hàng) và sự khác biệt giá trị đơn hàng giữa khách mới với khách cũ."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Trải nghiệm Khách hàng tại Lock&Lock Việt Nam, bạn nhận bảng dữ liệu hành trình "
            "khách hàng quý I/2025 trên 3 kênh số (Website chính hãng, Shopee Mall, TikTok Shop). Google Sheets không có sẵn "
            "biểu đồ phễu nâng cao tinh chỉnh đẹp, do đó bạn cần sáng tạo cách biểu diễn bằng `Horizontal Bar Chart` / `Stacked Bar` "
            "kết hợp `Clustered Column Chart` để bóc tách điểm rơi lớn nhất trên từng kênh."
        ),
        "data_intro": "Bảng dữ liệu phễu chuyển đổi và mua lặp lại quý I/2025 trên 3 kênh số Lock&Lock Việt Nam:",
        "table": """| Kenh_So | Luot_Xem_SP | Them_Gio_Hang | Dat_Hang_Thanh_Cong | Mua_Lap_Lai_90Ngay | AOV_Khach_Moi_Nghin | AOV_Khach_Cu_Nghin |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Website chính hãng | 80000 | 9600 | 2880 | 1152 | 680 | 920 |
| Shopee Mall | 250000 | 35000 | 10500 | 2625 | 490 | 610 |
| TikTok Shop | 320000 | 28800 | 7680 | 1152 | 380 | 440 |""",
        "tasks": [
            "Tính bảng chỉ số chuyển đổi từng chặng cho 3 kênh trên Google Sheets: `Ty_Le_Them_Gio = Them_Gio_Hang / Luot_Xem_SP`, `Ty_Le_Chot_Don = Dat_Hang_Thanh_Cong / Them_Gio_Hang`, `CVR_Tong = Dat_Hang_Thanh_Cong / Luot_Xem_SP`, và `Ty_Le_Lap_Lai = Mua_Lap_Lai_90Ngay / Dat_Hang_Thanh_Cong`.",
            "Sáng tạo bộ 3 biểu đồ chuẩn mực trên `Chart Editor`: Biểu đồ 1 (`Clustered Bar Chart` so sánh tỷ lệ chuyển đổi 3 chặng giữa 3 kênh); Biểu đồ 2 (`Horizontal Bar Chart` màu nhấn Spotlight so sánh `Ty_Le_Lap_Lai` 90 ngày); Biểu đồ 3 (`Clustered Column Chart` so sánh `AOV_Khach_Moi` vs `AOV_Khach_Cu` trên 3 kênh).",
            "Chỉ ra chính xác điểm nghẽn chuyển đổi (Drop-off bottleneck) lớn nhất của từng kênh (đặc biệt trên `TikTok Shop` có lượt xem lớn nhất nhưng tỷ lệ thêm giỏ và mua lặp lại thấp nhất).",
            "Sáng tạo 3 giải pháp chuyển hóa khách hàng 1 lần từ `TikTok Shop` và `Shopee Mall` sang hệ sinh thái thành viên `Website chính hãng` có tỷ lệ lặp lại 40% và AOV cao nhất."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Funnel_Metrics`, `02_Visual_Suite`) kèm 01 báo cáo phân tích Markdown (650 – 750 từ).\n"
            "- Báo cáo gồm bảng chỉ số phễu 3 kênh, giải thích thiết kế 3 biểu đồ và 3 sáng kiến giữ chân khách hàng."
        ),
        "rubric": [
            ("Tiêu chí 1: Tính toán chính xác các tỷ lệ chuyển đổi phễu 3 kênh (2.5 điểm)", [
                "Tính đúng các tỷ lệ: `Website` (Thêm giỏ 12,0% | Chốt đơn 30,0% | CVR tổng 3,60% | Lặp lại 40,0%); `Shopee Mall` (Thêm giỏ 14,0% | Chốt đơn 30,0% | CVR tổng 4,20% | Lặp lại 25,0%); `TikTok Shop` (Thêm giỏ 9,0% | Chốt đơn 26,7% | CVR tổng 2,40% | Lặp lại 15,0%) (2.5 điểm)."
            ]),
            ("Tiêu chí 2: Sáng tạo bộ 3 biểu đồ sắc nét, đồng bộ và dễ đọc trên Chart Editor (3.5 điểm)", [
                "Thiết kế đúng 3 biểu đồ phù hợp mục tiêu so sánh tỷ lệ phễu, tỷ lệ giữ chân và chênh lệch AOV mới/cũ (2.0 điểm).",
                "Giữ thống nhất mã màu đại diện cho 3 kênh trên toàn bộ biểu đồ, đặt trục giá trị từ `0`, bật `Data labels` rõ nét và dùng tiêu đề chủ động (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Chẩn đoán điểm nghẽn và sáng tạo chiến lược giữ chân (3.0 điểm)", [
                "Chỉ đúng hai đặc trưng nổi bật: `Shopee Mall` đạt hiệu suất chốt đơn đầu vào cao nhất (CVR 4,20%), nhưng `Website chính hãng` vượt trội hoàn toàn về chất lượng vòng đời khách hàng (lặp lại 40,0% gấp 2,67 lần TikTok Shop và AOV khách cũ 920 nghìn gấp 2,09 lần TikTok Shop) (1.5 điểm).",
                "Đề xuất 3 sáng kiến chuyển hóa đa kênh khả thi (thẻ QR kích hoạt bảo hành & tích điểm thành viên kèm theo đơn TikTok/Shopee, ưu đãi độc quyền trên Website cho lần mua thứ 2, tối ưu nội dung trang sản phẩm TikTok để nâng tỷ lệ thêm giỏ từ 9% lên 12%) (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và tính nhất quán số liệu (1.0 điểm)", [
                "Đạt 650 – 750 từ, số liệu khớp 100% giữa bảng tính và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M4", "bt": "BT3", "time": "60 phút",
        "title": "Xây dựng bộ biểu đồ so sánh kế hoạch và thực tế (Variance Visualization) tại Kangaroo",
        "context": (
            "Trong báo cáo quản trị bán hàng, Ban Giám đốc Kangaroo thường xuyên cần nhìn tức thì mức chênh lệch âm/dương "
            "(Variance) giữa Doanh thu thực đạt và Kế hoạch của từng nhóm sản phẩm gia dụng để nhanh chóng phân biệt nhóm "
            "vượt chỉ tiêu với nhóm hụt kế hoạch."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Kinh doanh tại Kangaroo, bạn tiếp nhận bảng so sánh Thực đạt vs Kế hoạch "
            "6 tháng đầu năm 2025 của 7 ngành hàng. Thay vì vẽ bảng số dài hay 14 cột đứng rối mắt, bạn cần sáng tạo bộ 2 biểu đồ "
            "bổ trợ: (1) Biểu đồ cột so sánh Thực đạt vs Kế hoạch có sắp xếp, và (2) Biểu đồ thanh ngang phân kỳ (`Diverging Bar Chart`) "
            "biểu diễn trực tiếp mức chênh lệch dương (xanh) và âm (đỏ) bằng kỹ thuật tách 2 cột dữ liệu trên Google Sheets."
        ),
        "data_intro": "Bảng dữ liệu thực đạt và kế hoạch 6 tháng đầu năm 2025 của 7 ngành hàng tại Kangaroo (đơn vị: tỷ VNĐ):",
        "table": """| Nganh_Hang | Ke_Hoach_Ty | Thuc_Dat_Ty |
| :--- | :---: | :---: |
| Máy lọc nước Hydrogen | 120.0 | 138.0 |
| Cây nước nóng lạnh | 48.0 | 54.0 |
| Quạt điều hòa | 65.0 | 69.5 |
| Nồi chiên & Thiết bị bếp | 52.0 | 50.0 |
| Bình nước nóng | 45.0 | 38.5 |
| Máy lọc không khí | 34.0 | 26.0 |
| Tủ đông & Điện lạnh | 56.0 | 44.0 |""",
        "tasks": [
            "Tính các cột phân tích độ lệch trên Google Sheets: `Chenh_Lech_Ty = Thuc_Dat_Ty - Ke_Hoach_Ty`, `Ty_Le_Dat_KH = Thuc_Dat_Ty / Ke_Hoach_Ty`, và tách 2 cột vẽ biểu đồ phân kỳ bằng hàm `IF`: `Vuot_KH = IF(D2>0, D2, 0)` và `Hut_KH = IF(D2<0, D2, 0)` (sắp xếp bảng giảm dần theo `Chenh_Lech_Ty`).",
            "Thiết lập Biểu đồ 1 (`Stacked Bar Chart` dùng 2 cột `Vuot_KH` màu xanh dương và `Hut_KH` màu đỏ cam) tạo thành `Diverging Bar Chart` phân tách trực quan qua trục gốc `0`, bật `Data labels` và bỏ đường lưới ngang thừa.",
            "Thiết lập Biểu đồ 2 (`Clustered Bar Chart` so sánh `Ke_Hoach_Ty` màu xám nhạt với `Thuc_Dat_Ty` màu xanh navy) để lãnh đạo đối chiếu quy mô tuyệt đối bên cạnh độ lệch tương đối.",
            "Phân tích bức tranh chênh lệch tổng thể (Tổng toàn hãng đạt 100% kế hoạch nhưng phân hóa cực mạnh giữa 3 ngành vượt +28,5 tỷ và 4 ngành hụt -28,5 tỷ) và đề xuất 3 hành động trọng tâm cho 6 tháng cuối năm 2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Variance_Calc`, `02_Diverging_Charts`) và 01 báo cáo phân tích Markdown (650 – 750 từ).\n"
            "- Báo cáo trình bày rõ kỹ thuật tạo `Diverging Bar Chart` trên Google Sheets, kết quả 7 ngành hàng và 3 giải pháp H2/2025."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập công thức tách chuỗi Diverging chính xác (2.5 điểm)", [
                "Tính đúng chênh lệch từng ngành và tổng toàn hãng (KH 420,0 tỷ | Thực đạt 420,0 tỷ | Chênh lệch 0,0 tỷ | Đạt 100,0%): 3 ngành vượt (`Máy lọc nước Hydrogen` +18,0 tỷ [115,0%], `Cây nước nóng lạnh` +6,0 tỷ [112,5%], `Quạt điều hòa` +4,5 tỷ [106,9%]) và 4 ngành hụt (`Nồi chiên & Bếp` -2,0 tỷ [96,2%], `Bình nước nóng` -6,5 tỷ [85,6%], `Máy lọc không khí` -8,0 tỷ [76,5%], `Tủ đông & Điện lạnh` -12,0 tỷ [78,6%]) (1.5 điểm).",
                "Viết chuẩn 2 công thức `=IF(D2>0, D2, 0)` và `=IF(D2<0, D2, 0)` cùng sắp xếp giảm dần theo `Chenh_Lech_Ty` (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Sáng tạo biểu đồ Diverging Bar Chart và Clustered Bar chuẩn mực (3.5 điểm)", [
                "Dựng thành công `Diverging Bar Chart` qua trục `0` với màu xanh cho phần dương và màu đỏ cam cho phần âm, bật `Data labels` hiển thị rõ dấu `+`/`-` (2.0 điểm).",
                "Dựng đồng bộ `Clustered Bar Chart` với màu xám cho Kế hoạch (làm nền tham chiếu) và xanh đậm cho Thực đạt, không nhiễu thị giác (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích sự bù trừ ẩn sau con số 100% và giải pháp H2 (3.0 điểm)", [
                "Phát hiện sắc nét nghịch lý 'đạt 100% kế hoạch nhưng mất cân bằng nghiêm trọng': `Máy lọc nước Hydrogen` (+18,0 tỷ) đang gánh phần hụt rất lớn của `Tủ đông & Điện lạnh` (-12,0 tỷ) và `Máy lọc không khí` (-8,0 tỷ) (1.5 điểm).",
                "Đề xuất 3 hành động cho H2/2025 sát đặc thù mùa vụ (đẩy mạnh `Bình nước nóng` và `Máy lọc không khí` vào mùa thu đông miền Bắc, rà soát lại chính sách giá/kênh cho `Tủ đông`) (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày khoa học và nhất quán (1.0 điểm)", [
                "Độ dài 650 – 750 từ, số liệu khớp tuyệt đối giữa bảng tính, 2 biểu đồ và báo cáo (1.0 điểm)."
            ])
        ]
    },
    # ===================== M5 (TK - EXCELLENT) =====================
    {
        "level": "M5", "bt": "BT1", "time": "60 phút",
        "title": "Thiết kế bộ quy chuẩn trực quan hóa dữ liệu (Chart Style Guide) và 4 biểu đồ mẫu tại Sunhouse",
        "context": (
            "Tại Tập đoàn Sunhouse, mỗi phòng ban (Kinh doanh đại lý, TMĐT, Marketing, Chuỗi cung ứng) đang tự thiết kế biểu đồ "
            "trên Google Sheets theo sở thích cá nhân: phòng dùng biểu đồ 3D nhiều màu rực rỡ, phòng cắt trục tung, phòng thiếu đơn vị đo. "
            "Ban Giám đốc yêu cầu xây dựng một Bộ Quy chuẩn Trực quan hóa Dữ liệu (Chart Style Guide) dùng chung toàn doanh nghiệp."
        ),
        "situation": (
            "Với vai trò Trưởng nhóm Phân tích Dữ liệu tại Sunhouse, bạn được giao thiết kế Bộ Quy chuẩn `Chart Style Guide` "
            "trên Google Sheets kèm 04 biểu đồ nguyên mẫu chuẩn hóa (từ bộ dữ liệu kinh doanh H1/2025) minh họa đầy đủ 4 mục tiêu "
            "trực quan hóa cốt lõi: So sánh, Xu hướng, Cơ cấu và Tương quan/Đa trục."
        ),
        "data_intro": "Bảng dữ liệu kinh doanh mẫu H1/2025 của Sunhouse phục vụ xây dựng 4 biểu đồ nguyên mẫu (đơn vị doanh thu: tỷ VNĐ):",
        "table": """| Thang | Kenh | Nganh_Hang | Doanh_Thu_Ty | Chi_Phi_MKT_Ty | Loi_Nhuan_Gop_Ty |
| :--- | :--- | :--- | :---: | :---: | :---: |
| T01 | Đại lý tỉnh | Thiết bị bếp | 32.0 | 2.6 | 10.2 |
| T02 | Siêu thị ĐM | Thiết bị bếp | 28.0 | 2.8 | 8.7 |
| T03 | Sàn TMĐT | Gia dụng nhỏ | 24.0 | 3.6 | 8.2 |
| T04 | Đại lý tỉnh | Điện lạnh & Lọc nước | 35.0 | 2.8 | 12.6 |
| T05 | Siêu thị ĐM | Điện lạnh & Lọc nước | 38.0 | 3.4 | 13.3 |
| T06 | Sàn TMĐT | Thiết bị bếp | 30.0 | 4.2 | 9.9 |
| T01 | Sàn TMĐT | Gia dụng nhỏ | 18.0 | 2.7 | 6.1 |
| T02 | Đại lý tỉnh | Gia dụng nhỏ | 22.0 | 1.8 | 7.3 |
| T03 | Siêu thị ĐM | Điện lạnh & Lọc nước | 31.0 | 2.8 | 10.9 |
| T04 | Sàn TMĐT | Thiết bị bếp | 25.0 | 3.5 | 8.3 |
| T05 | Đại lý tỉnh | Thiết bị bếp | 34.0 | 2.7 | 11.2 |
| T06 | Siêu thị ĐM | Gia dụng nhỏ | 26.0 | 2.6 | 8.6 |""",
        "tasks": [
            "Thiết kế Bộ Quy chuẩn Trực quan hóa (`Sunhouse Chart Style Guide`) gồm 5 quy tắc bắt buộc: (1) Ma trận chọn loại biểu đồ theo mục tiêu, (2) Hệ bảng màu thương hiệu 3 cấp độ (Màu nhấn chính đỏ Sunhouse `#C8102E`, màu phụ xanh đậm `#1E3A5F`, màu nền trung tính xám `#CBD5E1`), (3) Quy ước Typography & Tiêu đề chủ động (Action Title + Subtitle ghi đơn vị & nguồn), (4) Quy ước Trục & Nhãn dữ liệu (`Min = 0` cho cột/thanh, bỏ 3D, tắt lưới phụ), và (5) Danh mục 5 lỗi bị cấm tuyệt đối.",
            "Tạo 4 bảng Pivot Table nguồn sạch trên tab `02_Pivot_Source` tổng hợp theo: `Thang`, `Kenh`, `Nganh_Hang` và Ma trận `Kenh × Nganh_Hang`.",
            "Xây dựng 04 biểu đồ nguyên mẫu tuân thủ 100% Style Guide trên tab `03_Template_Charts`: (1) `Combo Chart` (Xu hướng Doanh thu & Biên gộp % theo 6 tháng), (2) `Horizontal Bar Chart` (So sánh Doanh thu 3 ngành hàng có màu nhấn ngành dẫn đầu), (3) `Donut Chart` (Cơ cấu tỷ trọng 3 kênh bán), và (4) `100% Stacked Bar Chart` (Cơ cấu ngành hàng trong từng kênh).",
            "Thiết lập Danh sách kiểm tra tự đánh giá (Chart QA Checklist 8 điểm) giúp mọi nhân viên Sunhouse kiểm định biểu đồ trong 60 giây trước khi gửi báo cáo lên Ban Giám đốc."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_H1`, `02_Pivot_Source`, `03_Template_Charts`) kèm 01 Tài liệu Quy chuẩn `Chart Style Guide` định dạng Markdown (700 – 800 từ).\n"
            "- Tài liệu trình bày đủ 5 quy tắc chuẩn, số liệu đối chiếu của 4 biểu đồ mẫu và Chart QA Checklist 8 điểm."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết kế Bộ Quy chuẩn Chart Style Guide toàn diện và khả thi (3.0 điểm)", [
                "Xây dựng đầy đủ 5 phần quy chuẩn rõ mã màu HEX thương hiệu, nguyên tắc Typography, ma trận chọn biểu đồ và 5 điều cấm tuyệt đối (3D, cắt trục cột, Pie > 5 lát, màu cầu vồng, thiếu đơn vị) (3.0 điểm)."
            ]),
            ("Tiêu chí 2: Dựng chính xác 4 bảng Pivot Table nguồn và 4 biểu đồ nguyên mẫu (3.5 điểm)", [
                "Tính chuẩn số liệu tổng H1 = 343,0 tỷ VNĐ (Lợi nhuận gộp 115,3 tỷ, Biên gộp chung 33,6%): theo Kênh (`Đại lý tỉnh` 123,0 tỷ [35,9%], `Siêu thị ĐM` 123,0 tỷ [35,9%], `Sàn TMĐT` 97,0 tỷ [28,3%]); theo Ngành (`Thiết bị bếp` 149,0 tỷ [43,4%], `Điện lạnh & Lọc nước` 104,0 tỷ [30,3%], `Gia dụng nhỏ` 90,0 tỷ [26,2%]); theo Tháng (`T01` 50 -> `T02` 50 -> `T03` 55 -> `T04` 60 -> `T05` 72 -> `T06` 56 tỷ) (1.5 điểm).",
                "Cả 4 biểu đồ nguyên mẫu trên `03_Template_Charts` tuân thủ tuyệt đối bảng màu HEX, trục Y chuẩn, bật `Data labels` và có Action Title sắc bén (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Xây dựng Chart QA Checklist 8 điểm có giá trị áp dụng thực tế (2.5 điểm)", [
                "Checklist bao quát đủ 4 nhóm kiểm tra: Tính trung thực số liệu, Sự phù hợp loại biểu đồ, Mức độ tối giản chống nhiễu và Thông điệp tiêu đề (2.5 điểm)."
            ]),
            ("Tiêu chí 4: Cấu trúc tài liệu thiết kế và văn phong (1.0 điểm)", [
                "Đạt 700 – 800 từ, mạch lạc, chuyên nghiệp, khớp 100% giữa tài liệu và file Google Sheets (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M5", "bt": "BT2", "time": "60 phút",
        "title": "Thiết kế hệ thống biểu đồ theo dõi sức khỏe thương hiệu và trải nghiệm khách hàng tại Lock&Lock Việt Nam",
        "context": (
            "Lock&Lock Việt Nam định vị ở phân khúc gia dụng cao cấp nên bên cạnh doanh thu, Ban Lãnh đạo đặc biệt theo dõi "
            "các chỉ số trải nghiệm khách hàng như điểm đánh giá sao trung bình (Rating 1–5), tỷ lệ phản hồi tiêu cực (<= 2 sao) "
            "và tỷ lệ đổi trả hàng lỗi theo từng nhóm sản phẩm trên các kênh bán lẻ."
        ),
        "situation": (
            "Với vai trò Chuyên gia Trực quan hóa Dữ liệu tại Lock&Lock Việt Nam, bạn được giao thiết kế hệ thống 4 biểu đồ "
            "chuyên sâu trên Google Sheets từ bộ dữ liệu chất lượng & trải nghiệm Q1/2025 để tìm mối liên hệ giữa tỷ lệ hàng lỗi, "
            "điểm đánh giá sao và tác động tới doanh thu từng nhóm sản phẩm."
        ),
        "data_intro": "Bảng dữ liệu trải nghiệm khách hàng và tỷ lệ lỗi quý I/2025 của 6 dòng sản phẩm Lock&Lock Việt Nam:",
        "table": """| Dong_SP | So_Don_Ban | Doanh_Thu_Ty | Ty_Le_Doi_Tra_Pct | Diem_Sao_TB | Ty_Le_Danh_Gia_1_2_Sao |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Bình giữ nhiệt | 18500 | 11.1 | 0.8% | 4.9 | 1.1% |
| Hộp thủy tinh chịu nhiệt | 14200 | 8.5 | 2.6% | 4.6 | 4.2% |
| Hộp nhựa thực phẩm | 22000 | 7.7 | 0.6% | 4.9 | 0.9% |
| Nồi chiên không dầu | 4800 | 9.6 | 4.5% | 4.2 | 8.5% |
| Máy hút bụi cầm tay | 3100 | 5.6 | 5.8% | 4.0 | 11.2% |
| Bếp điện & Nồi lẩu | 5400 | 6.5 | 3.1% | 4.5 | 5.4% |""",
        "tasks": [
            "Thiết kế kiến trúc 3 tab (`01_Raw_CX`, `02_CX_Metrics`, `03_CX_Visual_Board`) trên Google Sheets, bổ sung cột `Gia_Tri_Hang_Doi_Tra_Tr = Doanh_Thu_Ty * 1000 * Ty_Le_Doi_Tra_Pct` để định lượng tổn thất tài chính do đổi trả.",
            "Xây dựng bộ 4 biểu đồ chuẩn mực trên `Chart Editor`: (1) `Scatter Chart` (Biểu đồ phân tán: Trục X = `Ty_Le_Doi_Tra_Pct`, Trục Y = `Diem_Sao_TB`, bật `Trendline` tuyến tính để trực quan hóa mối tương quan nghịch chặt chẽ); (2) `Horizontal Bar Chart` màu nhấn Spotlight xếp hạng `Gia_Tri_Hang_Doi_Tra_Tr` (làm nổi bật 2 nhóm tổn thất lớn nhất); (3) `Combo Chart` (Cột = `Doanh_Thu_Ty`, Đường = `Ty_Le_Danh_Gia_1_2_Sao`); và (4) `Clustered Bar Chart` đối chiếu tỷ lệ đổi trả với ngưỡng chuẩn ngành `2,0%`.",
            "Giải thích lý do chọn `Scatter Chart` có đường xu hướng (`Trendline`) cho câu hỏi tương quan và cảnh báo người đọc không nhầm lẫn quy mô đơn hàng lớn (`Hộp nhựa thực phẩm`) với rủi ro chất lượng cao (`Máy hút bụi cầm tay`, `Nồi chiên không dầu`).",
            "Đề xuất bộ quy chuẩn theo dõi trực quan hóa trải nghiệm khách hàng hàng tháng (CX Visual Governance) và 3 hành động ưu tiên xử lý lỗi đóng gói/kỹ thuật cho nhóm điện gia dụng."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets 3 tab (đủ 4 biểu đồ chuẩn `Chart Editor`) kèm 01 tài liệu thiết kế hệ thống Markdown (700 – 800 từ).\n"
            "- Tài liệu trình bày rõ bảng tổn thất đổi trả, cấu hình 4 biểu đồ (đặc biệt `Scatter Chart` + `Trendline`) và kế hoạch cải thiện chất lượng."
        ),
        "rubric": [
            ("Tiêu chí 1: Tính toán chuẩn xác tổn thất đổi trả và kiến trúc 3 tab (2.5 điểm)", [
                "Tính đúng `Gia_Tri_Hang_Doi_Tra_Tr` cho 6 dòng SP (tổng tổn thất 1.320,8 triệu VNĐ trên tổng doanh thu 49,0 tỷ): `Nồi chiên không dầu` 432,0 tr (cao nhất), `Máy hút bụi cầm tay` 324,8 tr, `Hộp thủy tinh` 221,0 tr, `Bếp điện & Nồi lẩu` 201,5 tr, `Bình giữ nhiệt` 88,8 tr, `Hộp nhựa` 46,2 tr (1.5 điểm).",
                "Tổ chức 3 tab mạch lạc, tách biệt dữ liệu gốc – tính toán – bảng biểu đồ (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Thiết kế xuất sắc 4 biểu đồ chuyên sâu (gồm Scatter Chart + Trendline) (3.5 điểm)", [
                "Thiết lập chuẩn `Scatter Chart` (X = `Ty_Le_Doi_Tra_Pct`, Y = `Diem_Sao_TB`, bật `Customize -> Series -> Trendline: Linear` và `Show R^2`) cho thấy mối tương quan nghịch rất mạnh (2.0 điểm).",
                "3 biểu đồ còn lại (`Spotlight Horizontal Bar`, `Combo Chart`, `Clustered Bar`) đồng bộ bảng màu, nhãn rõ ràng, không nhiễu, trục cột từ `0` và tiêu đề mang thông điệp (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích chiều sâu chất lượng và thiết kế CX Visual Governance (3.0 điểm)", [
                "Chỉ đúng nghịch lý: 2 dòng điện gia dụng (`Nồi chiên không dầu` và `Máy hút bụi`) chỉ chiếm 31,0% doanh thu (15,2/49,0 tỷ) nhưng gây ra tới 57,6% tổng giá trị đổi trả (756,8/1.314,3 triệu VNĐ) và kéo điểm sao xuống 4,0–4,2 sao (1.5 điểm).",
                "Xây dựng quy chuẩn giám sát CX hàng tháng (ngưỡng cảnh báo đỏ khi đổi trả > 3% hoặc đánh giá <= 2 sao vượt 5%) cùng 3 hành động xử lý (đóng gói chống sốc riêng cho `Hộp thủy tinh`, kiểm định nhiệt độ/bo mạch cho `Nồi chiên` & `Máy hút bụi`, video hướng dẫn sử dụng gắn mã QR) (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày tài liệu thiết kế và nhất quán số liệu (1.0 điểm)", [
                "Đạt 700 – 800 từ, số liệu nhất quán tuyệt đối giữa Google Sheets và văn bản báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M5", "bt": "BT3", "time": "60 phút",
        "title": "Thiết kế bộ biểu đồ quản trị mạng lưới đại lý và tốc độ tăng trưởng vùng tại Kangaroo",
        "context": (
            "Mạng lưới hơn 40.000 điểm bán và đại lý của Kangaroo có sự phân hóa lớn về quy mô doanh thu và tốc độ tăng trưởng "
            "giữa các tỉnh/thành. Ban Giám đốc Kinh doanh muốn trực quan hóa toàn cảnh 10 thị trường trọng điểm nhằm xác định "
            "các thị trường tăng trưởng bứt phá, thị trường lớn đang chững lại và thị trường nhỏ cần kích cầu."
        ),
        "situation": (
            "Với vai trò Trưởng nhóm Phân tích Trực quan hóa tại Kangaroo, bạn được giao thiết kế trọn bộ 4 biểu đồ trên "
            "Google Sheets cho 10 tỉnh/thành trọng điểm năm 2024–2025, trong đó điểm nhấn là `Scatter Chart` phân chia 4 góc phần tư "
            "(Quy mô Doanh thu 2025 vs Tốc độ Tăng trưởng YoY %) giúp lãnh đạo phân bổ ngân sách hỗ trợ đại lý khoa học."
        ),
        "data_intro": "Bảng dữ liệu doanh thu 10 thị trường trọng điểm của Kangaroo năm 2024 và 2025 (đơn vị: tỷ VNĐ; quy mô trung bình 2025 = 42,0 tỷ, tăng trưởng trung bình = +12,0%):",
        "table": """| Tinh_Thanh | Vung | Doanh_Thu_2024 | Doanh_Thu_2025 | So_Dai_Ly_Active |
| :--- | :--- | :---: | :---: | :---: |
| Hà Nội | Miền Bắc | 78.0 | 84.0 | 420 |
| TP.HCM | Miền Nam | 70.0 | 85.4 | 390 |
| Hải Phòng | Miền Bắc | 36.0 | 43.2 | 190 |
| Đà Nẵng | Miền Trung | 32.0 | 38.4 | 165 |
| Bình Dương | Miền Nam | 40.0 | 50.0 | 210 |
| Đồng Nai | Miền Nam | 38.0 | 45.6 | 195 |
| Nghệ An | Miền Trung | 28.0 | 26.6 | 170 |
| Thanh Hóa | Miền Trung | 30.0 | 30.6 | 180 |
| Cần Thơ | Miền Nam | 24.0 | 28.8 | 135 |
| Bắc Ninh | Miền Bắc | 22.0 | 27.5 | 115 |""",
        "tasks": [
            "Tính toán trên tab `02_Market_Metrics`: `Tang_Truong_YoY = (Doanh_Thu_2025 - Doanh_Thu_2024)/Doanh_Thu_2024`, `DT_Moi_Dai_Ly = Doanh_Thu_2025 * 1000 / So_Dai_Ly_Active` (triệu VNĐ/đại lý) và phân loại 4 góc phần tư so với ngưỡng chuẩn (`DT 2025 >= 42 tỷ` và `YoY >= 12%`).",
            "Thiết kế bộ 4 biểu đồ chuẩn mực trên tab `03_Market_Charts`: (1) `Scatter Chart` (Trục X = `Doanh_Thu_2025`, Trục Y = `Tang_Truong_YoY`, gắn nhãn từng tỉnh thành để nhận diện 4 nhóm thị trường); (2) `Clustered Bar Chart` so sánh 2024 vs 2025 theo 3 `Vung` (từ Pivot Table); (3) `Horizontal Bar Chart` màu nhấn Spotlight xếp hạng `DT_Moi_Dai_Ly` của 10 tỉnh; và (4) `Diverging Bar Chart` biểu diễn tốc độ tăng trưởng YoY % (nổi bật `Nghệ An` tăng trưởng âm `-5,0%`).",
            "Phân tích bức tranh phân hóa giữa 4 góc phần tư thị trường (đặc biệt chỉ ra `Hà Nội` có quy mô lớn nhưng tăng trưởng chậm lại `+7,7%`, trong khi `Bình Dương`, `TP.HCM`, `Bắc Ninh` bứt phá trên `+22%`, còn `Nghệ An` suy giảm `-5,0%`).",
            "Thiết kế khung phân bổ nguồn lực bán hàng và hỗ trợ đại lý năm 2026 cho từng góc phần tư, kèm quy tắc cập nhật tự động bộ biểu đồ hàng quý trên Google Sheets."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets 3 tab (gồm Pivot Table vùng và đủ 4 biểu đồ chuẩn `Chart Editor`) kèm 01 đề án phân tích trực quan Markdown (700 – 800 từ).\n"
            "- Đề án bao gồm bảng phân loại 4 góc phần tư 10 tỉnh, mô tả thiết kế 4 biểu đồ và khung phân bổ nguồn lực đại lý 2026."
        ),
        "rubric": [
            ("Tiêu chí 1: Tính toán chỉ số tăng trưởng và năng suất đại lý chính xác (2.5 điểm)", [
                "Tính đúng tổng 10 thị trường: 2024 đạt 398,0 tỷ -> 2025 đạt 460,1 tỷ (+15,6% YoY) trên 2.170 đại lý (1.0 điểm).",
                "Tính chuẩn YoY và phân nhóm 4 góc phần tư: `Ngôi sao (DT>=42 & YoY>=12%)`: `TP.HCM` (+22,0%), `Bình Dương` (+25,0%), `Hải Phòng` (+20,0%), `Đồng Nai` (+20,0%); `Trụ cột trưởng thành (DT>=42 & YoY<12%)`: `Hà Nội` (+7,7%); `Tiềm năng tăng tốc (DT<42 & YoY>=12%)`: `Bắc Ninh` (+25,0%, năng suất cao nhất 239,1 tr/đại lý), `Đà Nẵng` (+20,0%), `Cần Thơ` (+20,0%); `Cần chấn chỉnh (DT<42 & YoY<12%)`: `Thanh Hóa` (+2,0%), `Nghệ An` (-5,0%, năng suất thấp nhất 156,5 tr/đại lý) (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Thiết kế xuất sắc 4 biểu đồ bổ trợ trên Chart Editor (3.5 điểm)", [
                "Thiết lập chuẩn `Scatter Chart` phân bổ 10 thị trường với nhãn rõ ràng, kèm `Clustered Bar` 3 vùng (từ Pivot Table), `Spotlight Horizontal Bar` năng suất đại lý và `Diverging Bar` YoY làm nổi bật thanh âm `Nghệ An` (-5,0%) (2.5 điểm).",
                "Bảo đảm đồng bộ bảng màu, không có hiệu ứng 3D/nhiễu lưới, tiêu đề chủ động truyền tải rõ kết luận trên cả 4 biểu đồ (1.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích 4 góc phần tư và khung phân bổ nguồn lực đại lý (3.0 điểm)", [
                "Lý giải sắc bén sự chênh lệch vùng: `Miền Nam` (+21,9%) và `Miền Bắc` (+13,8%) tăng tốt, riêng `Miền Trung` chỉ tăng +6,2% do bị kéo lùi bởi `Nghệ An` (-5,0%) và `Thanh Hóa` (+2,0%) (1.5 điểm).",
                "Đề xuất chiến lược riêng cho từng góc phần tư (tăng đầu tư mở rộng cho `Bắc Ninh`/`Cần Thơ`, đổi mới dòng cao cấp tại `Hà Nội` để phá ngưỡng bão hòa, tái cấu trúc chính sách đại lý tại `Nghệ An`) và quy trình làm mới dữ liệu quý (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày đề án và tính nhất quán số liệu (1.0 điểm)", [
                "Đạt 700 – 800 từ, số liệu khớp 100% giữa bảng tính, 4 biểu đồ và văn bản (1.0 điểm)."
            ])
        ]
    },
]

def render_md(ex):
    code = f"DA101_S10_BTVN_{ex['level']}_{ex['bt']}"
    level_str = LEVEL_META[ex["level"]]
    tasks_md = "\n".join(f"{i}. {t}" for i, t in enumerate(ex["tasks"], 1))
    rubric_lines = []
    for crit_title, subs in ex["rubric"]:
        rubric_lines.append(f"- **{crit_title}**")
        for s in subs:
            rubric_lines.append(f"  - {s}")
    rubric_md = "\n".join(rubric_lines)
    return f"""# Bài tập về nhà: {ex['title']}

## 1. Thông tin bài tập
- **Mã bài tập:** {code}
- **Học phần:** DA101 - Data Analyst Foundation
- **Session:** {SESSION_LABEL}
- **Mức độ:** {level_str}
- **Thời gian làm bài dự kiến:** {ex['time']}
- **Hình thức thực hiện:** Cá nhân

---

## 2. Bối cảnh
{ex['context']}

---

## 3. Tình huống
{ex['situation']}

---

## 4. Dữ liệu / Thông tin đầu vào
{ex['data_intro']}

{ex['table']}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 5. Nhiệm vụ thực hành
{tasks_md}

---

## 6. Yêu cầu sản phẩm đầu ra
{ex['output']}

---

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
{rubric_md}
"""

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for ex in EXERCISES:
        fname = f"DA101_S10_BTVN_{ex['level']}_{ex['bt']}.md"
        fp = os.path.join(OUT_DIR, fname)
        with open(fp, "w", encoding="utf-8", newline="\n") as f:
            f.write(render_md(ex))
    print(f"Generated {len(EXERCISES)} files in {OUT_DIR}")

if __name__ == "__main__":
    main()
