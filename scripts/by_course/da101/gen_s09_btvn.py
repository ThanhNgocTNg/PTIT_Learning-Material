# -*- coding: utf-8 -*-
"""Generate 15 BTVN files for DA101 Session 09 - Bảng tổng hợp (Pivot table)."""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

OUT_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 09 - Bảng tổng hợp (Pivot table)/BTVN")
SESSION_LABEL = "Session 09 - Bảng tổng hợp (Pivot table)"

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
        "title": "Xây dựng Pivot Table tổng hợp doanh thu theo vùng miền tại Vinamilk",
        "context": (
            "Vinamilk phân phối đa dạng danh mục sữa tươi, sữa chua và sữa bột qua hàng trăm nghìn điểm bán khắp 3 miền. "
            "Hằng tháng, phòng Kinh doanh vùng cần tổng hợp nhanh doanh số và số lượng đơn hàng nhập sỉ theo từng khu vực "
            "để theo dõi tiến độ phân phối mà không phải viết nhiều công thức thủ công."
        ),
        "situation": (
            "Trong vai trò Thực tập sinh Phân tích Dữ liệu Kinh doanh tại Vinamilk, bạn nhận được bảng đơn hàng đại lý "
            "tháng 03/2025. Quản lý vùng yêu cầu bạn dựng ngay 01 Pivot Table trên Google Sheets tổng hợp Tổng doanh thu, "
            "Số đơn hàng và Doanh thu trung bình mỗi đơn theo từng vùng miền, sắp xếp giảm dần theo doanh thu."
        ),
        "data_intro": "Bảng dữ liệu đơn hàng phân phối tháng 03/2025 của Vinamilk (đơn vị doanh thu: triệu VNĐ):",
        "table": """| Ma_Don | Ngay_Don | Vung_Mien | Nganh_Hang | San_Luong_Thung | Doanh_Thu_Tr |
| :--- | :--- | :--- | :--- | :---: | :---: |
| VNM-01 | 02/03/2025 | Miền Nam | Sữa tươi | 240 | 84.0 |
| VNM-02 | 04/03/2025 | Miền Bắc | Sữa chua | 180 | 54.0 |
| VNM-03 | 06/03/2025 | Miền Nam | Sữa bột | 90 | 126.0 |
| VNM-04 | 08/03/2025 | Miền Trung | Sữa tươi | 150 | 52.5 |
| VNM-05 | 11/03/2025 | Miền Bắc | Sữa tươi | 210 | 73.5 |
| VNM-06 | 14/03/2025 | Miền Nam | Sữa chua | 200 | 60.0 |
| VNM-07 | 18/03/2025 | Miền Trung | Sữa bột | 50 | 70.0 |
| VNM-08 | 21/03/2025 | Miền Bắc | Sữa bột | 80 | 112.0 |
| VNM-09 | 25/03/2025 | Miền Trung | Sữa chua | 120 | 36.0 |""",
        "tasks": [
            "Tạo 01 Pivot Table mới trên Google Sheets từ bảng dữ liệu trên với cấu hình chuẩn: `Rows` = `Vung_Mien`, `Values` gồm 3 trường: `Doanh_Thu_Tr` (`SUM`), `Ma_Don` (`COUNTA`), và `Doanh_Thu_Tr` (`AVERAGE`); thiết lập `Sort by: SUM of Doanh_Thu_Tr` theo thứ tự giảm dần (`Descending`).",
            "Bổ sung thêm 01 cột `Doanh_Thu_Tr` trong mục `Values` với tùy chọn `Show as: % of grand total` để xác định chính xác tỷ trọng đóng góp doanh thu của từng vùng miền.",
            "Viết nhận định ngắn (4–6 câu) nêu rõ vùng dẫn đầu, vùng có giá trị đơn bình quân thấp nhất và gợi ý 1 hướng mở rộng sản lượng cho vùng còn dư địa."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Sales`, `02_Pivot_Region`) kèm 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo ghi rõ cấu hình các vùng `Rows`/`Values`/`Sort`, bảng kết quả Pivot Table và nhận định ngắn."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập đúng cấu trúc Pivot Table trên Google Sheets (3.5 điểm)", [
                "Cấu hình chính xác `Rows = Vung_Mien`, `Values` đủ 4 trường (`SUM`, `COUNTA`, `AVERAGE`, `% of grand total`) và bật `Show totals` (2.5 điểm).",
                "Sắp xếp chuẩn theo `SUM of Doanh_Thu_Tr` giảm dần (`Descending`) không làm hỏng dữ liệu nguồn (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tổng hợp số liệu chính xác tuyệt đối (4.0 điểm)", [
                "Tính đúng `Grand Total`: 668,0 triệu VNĐ trên 9 đơn hàng, bình quân 74,2 triệu VNĐ/đơn (1.5 điểm).",
                "Tính đúng từng vùng: `Miền Nam` 270,0 triệu (40,4%, 3 đơn, TB 90,0 triệu/đơn); `Miền Bắc` 239,5 triệu (35,9%, 3 đơn, TB 79,8 triệu/đơn); `Miền Trung` 158,5 triệu (23,7%, 3 đơn, TB 52,8 triệu/đơn) (2.5 điểm)."
            ]),
            ("Tiêu chí 3: Nhận định quản trị và hình thức trình bày (2.5 điểm)", [
                "Chỉ đúng `Miền Nam` dẫn đầu với 40,4% tổng doanh thu nhờ đơn `Sữa bột` giá trị cao, còn `Miền Trung` có giá trị đơn bình quân thấp nhất (52,8 triệu/đơn) (1.5 điểm).",
                "Độ dài 450 – 550 từ, trình bày sạch sẽ, đúng thuật ngữ Pivot Table Google Sheets (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M1", "bt": "BT2", "time": "35 phút",
        "title": "Lập Pivot Table thống kê sản lượng cửa hàng TH true mart tại TH True Milk",
        "context": (
            "Chuỗi cửa hàng bán lẻ TH true mart là kênh trực tiếp đưa sữa tươi sạch, sữa hạt và kem tự nhiên của TH True Milk "
            "đến tay người tiêu dùng đô thị. Quản lý chuỗi cần báo cáo nhanh tổng doanh thu và số hóa đơn theo từng nhóm sản phẩm "
            "trong tuần lễ khuyến mãi đầu tháng."
        ),
        "situation": (
            "Trong vai trò Cộng tác viên Dữ liệu tại hệ thống TH true mart, bạn nhận bảng thống kê giao dịch từ 3 cửa hàng "
            "tại Hà Nội. Thay vì gõ công thức `SUMIF`/`COUNTIF` rời rạc cho từng nhóm hàng, bạn cần dùng Pivot Table để tổng hợp "
            "nhanh sản lượng, doanh thu và tỷ trọng đóng góp của 4 dòng sản phẩm."
        ),
        "data_intro": "Bảng dữ liệu bán hàng tuần 1 tháng 04/2025 tại 3 cửa hàng TH true mart Hà Nội:",
        "table": """| Ma_Phieu | Cua_Hang | Dong_San_Pham | So_Luong_SP | Doanh_Thu_NghinVND |
| :--- | :--- | :--- | :---: | :---: |
| TH-101 | TH_DongDa | Sữa tươi tiệt trùng | 120 | 4200 |
| TH-102 | TH_CauGiay | Sữa hạt TH true NUT | 65 | 3250 |
| TH-103 | TH_BaDinh | Sữa chua ăn | 140 | 2800 |
| TH-104 | TH_DongDa | Sữa hạt TH true NUT | 80 | 4000 |
| TH-105 | TH_CauGiay | Sữa tươi tiệt trùng | 150 | 5250 |
| TH-106 | TH_BaDinh | Đồ uống thảo dược | 75 | 1875 |
| TH-107 | TH_DongDa | Sữa chua ăn | 110 | 2200 |
| TH-108 | TH_CauGiay | Đồ uống thảo dược | 60 | 1500 |
| TH-109 | TH_BaDinh | Sữa tươi tiệt trùng | 130 | 4550 |
| TH-110 | TH_CauGiay | Sữa hạt TH true NUT | 55 | 2750 |""",
        "tasks": [
            "Dựng 01 Pivot Table trên Google Sheets với `Rows = Dong_San_Pham`, `Values` gồm: `So_Luong_SP` (`SUM`), `Doanh_Thu_NghinVND` (`SUM`), `Doanh_Thu_NghinVND` (`Show as: % of grand total`) và `Ma_Phieu` (`COUNTA`), sắp xếp giảm dần theo `SUM of Doanh_Thu_NghinVND`.",
            "Tạo thêm 01 Pivot Table thứ hai ngay bên dưới với `Rows = Cua_Hang`, `Values = Doanh_Thu_NghinVND` (`SUM` và `% of grand total`) để xếp hạng hiệu suất 3 cửa hàng.",
            "Rút ra nhận định ngắn so sánh dòng sản phẩm chủ lực (doanh thu cao nhất) với dòng sản phẩm đóng góp thấp nhất và đề xuất 1 gợi ý trưng bày chéo tại cửa hàng có doanh thu cao nhất."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_POS`, `02_Pivot_Summary`) kèm 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo thể hiện rõ cấu hình cả 2 Pivot Table, kết quả tổng hợp và đề xuất thực tiễn."
        ),
        "rubric": [
            ("Tiêu chí 1: Cấu hình chính xác 2 Pivot Table trên Google Sheets (3.5 điểm)", [
                "Pivot Table 1 cấu hình chuẩn `Rows = Dong_San_Pham`, đủ 4 cột `Values` và sắp xếp giảm dần theo tổng doanh thu (2.0 điểm).",
                "Pivot Table 2 cấu hình chuẩn `Rows = Cua_Hang`, thể hiện đúng tổng doanh thu và `% of grand total` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tính toán tổng hợp chính xác (4.0 điểm)", [
                "Tổng toàn bảng đạt 32.375 nghìn VNĐ (985 sản phẩm, 10 phiếu): `Sữa tươi tiệt trùng` 14.000 nghìn (43,2%, 400 SP); `Sữa hạt TH true NUT` 10.000 nghìn (30,9%, 200 SP); `Sữa chua ăn` 5.000 nghìn (15,4%, 250 SP); `Đồ uống thảo dược` 3.375 nghìn (10,4%, 135 SP) (2.5 điểm).",
                "Xếp hạng 3 cửa hàng chuẩn xác: `TH_CauGiay` 12.750 nghìn (39,4%), `TH_DongDa` 10.400 nghìn (32,1%), `TH_BaDinh` 9.225 nghìn (28,5%) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Nhận định sản phẩm và trình bày chuẩn mực (2.5 điểm)", [
                "Chỉ rõ hai dòng `Sữa tươi tiệt trùng` và `Sữa hạt TH true NUT` chiếm tới 74,1% tổng doanh thu; đề xuất đặt mẫu dùng thử `Đồ uống thảo dược` cạnh quầy thanh toán tại `TH_CauGiay` (1.5 điểm).",
                "Độ dài 450 – 550 từ, bố cục sáng rõ, không lỗi chính tả hay thuật ngữ (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M1", "bt": "BT3", "time": "40 phút",
        "title": "Tổng hợp sản lượng phân phối gia vị và thực phẩm tiện lợi bằng Pivot Table tại Masan Consumer",
        "context": (
            "Masan Consumer sở hữu các thương hiệu hàng tiêu dùng nhanh quen thuộc như nước mắm Nam Ngư, tương ớt Chin-su, "
            "mì Omachi và nước tăng lực Wake-up 247. Bộ phận hỗ trợ bán hàng cần tổng hợp nhanh số lượng thùng xuất kho "
            "và doanh số theo từng nhãn hàng từ dữ liệu giao hàng tuần của nhà phân phối."
        ),
        "situation": (
            "Với vai trò Thực tập sinh Dữ liệu Bán hàng tại Masan Consumer, bạn tiếp nhận bảng phiếu xuất kho tuần 2 tháng 03/2025 "
            "của 3 tỉnh Bắc Trung Bộ. Trưởng nhóm yêu cầu bạn dùng Pivot Table để tổng hợp doanh số theo Nhãn hàng, lọc riêng "
            "các đơn đã giao (`Đã giao`) bằng vùng `Filters` trong Pivot Table và xác định nhãn hàng dẫn đầu."
        ),
        "data_intro": "Bảng dữ liệu phiếu xuất kho tuần 2 tháng 03/2025 tại nhà phân phối khu vực Bắc Trung Bộ của Masan Consumer:",
        "table": """| Ma_Xuat | Tinh | Nhan_Hang | So_Thung | Doanh_So_Tr | Trang_Thai |
| :--- | :--- | :--- | :---: | :---: | :--- |
| MSC-01 | Nghệ An | Chin-su | 180 | 64.8 | Đã giao |
| MSC-02 | Thanh Hóa | Omachi | 220 | 55.0 | Đã giao |
| MSC-03 | Hà Tĩnh | Nam Ngư | 150 | 48.0 | Đã giao |
| MSC-04 | Nghệ An | Wake-up 247 | 140 | 30.8 | Đang giao |
| MSC-05 | Thanh Hóa | Chin-su | 200 | 72.0 | Đã giao |
| MSC-06 | Hà Tĩnh | Omachi | 130 | 32.5 | Đã giao |
| MSC-07 | Nghệ An | Nam Ngư | 190 | 60.8 | Đã giao |
| MSC-08 | Thanh Hóa | Wake-up 247 | 160 | 35.2 | Đã giao |
| MSC-09 | Hà Tĩnh | Chin-su | 110 | 39.6 | Hủy phiếu |
| MSC-10 | Nghệ An | Omachi | 170 | 42.5 | Đã giao |""",
        "tasks": [
            "Xây dựng Pivot Table trên Google Sheets với `Rows = Nhan_Hang`, `Filters = Trang_Thai` (chỉ chọn giá trị `Đã giao`), `Values` gồm `So_Thung` (`SUM`), `Doanh_So_Tr` (`SUM`), `Doanh_So_Tr` (`Show as: % of grand total`) và `Ma_Xuat` (`COUNTA`), sắp xếp giảm dần theo tổng doanh số.",
            "Giải thích vì sao việc đặt `Trang_Thai` vào mục `Filters` của Pivot Table an toàn và linh hoạt hơn so với việc xóa thủ công 2 dòng `Đang giao` và `Hủy phiếu` trong bảng dữ liệu gốc.",
            "Nêu nhận định ngắn về mức độ tập trung doanh số ở nhóm nhãn hàng gia vị (`Chin-su`, `Nam Ngư`) so với nhóm thực phẩm/đồ uống và đề xuất theo dõi tiến độ đơn `MSC-04`."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Dispatch`, `02_Pivot_Brand`) và 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo ghi rõ cấu hình `Filters`, bảng kết quả sau lọc và giải thích nguyên tắc bảo toàn dữ liệu gốc."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập chính xác Pivot Table kèm bộ lọc Filters (3.5 điểm)", [
                "Cấu hình đúng `Rows = Nhan_Hang`, `Filters = Trang_Thai` (chỉ tích `Đã giao`), giữ nguyên bảng gốc không xóa dòng (2.0 điểm).",
                "Thiết lập đủ 4 cột `Values` và sắp xếp giảm dần theo `SUM of Doanh_So_Tr` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Số liệu tổng hợp sau lọc chính xác tuyệt đối (4.0 điểm)", [
                "Tổng doanh số `Đã giao` đạt 410,8 triệu VNĐ trên 8 phiếu (1.400 thùng), loại đúng `MSC-04` (Đang giao) và `MSC-09` (Hủy phiếu) (1.5 điểm).",
                "Kết quả từng nhãn hàng: `Chin-su` 136,8 triệu (33,3%, 380 thùng, 2 phiếu); `Omachi` 130,0 triệu (31,6%, 520 thùng, 3 phiếu); `Nam Ngư` 108,8 triệu (26,5%, 340 thùng, 2 phiếu); `Wake-up 247` 35,2 triệu (8,6%, 160 thùng, 1 phiếu) (2.5 điểm)."
            ]),
            ("Tiêu chí 3: Giải thích nguyên tắc dữ liệu và nhận định kinh doanh (2.5 điểm)", [
                "Giải thích đúng lợi ích của `Filters` (bảo toàn 100% tính nguyên bản của Raw Data, dễ dàng đổi bộ lọc sang `Hủy phiếu`/`Đang giao` để đối soát) và chỉ rõ nhóm gia vị (`Chin-su` + `Nam Ngư`) chiếm 59,8% doanh số (1.5 điểm).",
                "Trình bày sạch đẹp, đủ 450 – 550 từ, đúng chuẩn văn phong học thuật (1.0 điểm)."
            ])
        ]
    },
    # ===================== M2 (PT - MEDIUM) =====================
    {
        "level": "M2", "bt": "BT1", "time": "45 phút",
        "title": "Phân tích cơ cấu doanh thu 2 chiều Kênh phân phối và Ngành hàng bằng Pivot Table tại Vinamilk",
        "context": (
            "Vinamilk phân phối sản phẩm qua 3 kênh chính: Kênh truyền thống (GT - tạp hóa/chợ), Kênh hiện đại (MT - siêu thị/chuỗi bán lẻ) "
            "và Kênh Thương mại điện tử (TMĐT). Tỷ trọng từng ngành hàng ở mỗi kênh có sự phân hóa rõ rệt theo thói quen mua sắm của người tiêu dùng."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích Thương mại tại Vinamilk, bạn được giao phân tích bảng doanh thu quý I/2025 "
            "của khu vực Đồng bằng Sông Hồng để xác định ngành hàng nào phụ thuộc lớn vào kênh GT và ngành hàng nào đang tăng tốc "
            "tốt trên kênh MT/TMĐT thông qua Pivot Table 2 chiều (`Rows` × `Columns`)."
        ),
        "data_intro": "Bảng dữ liệu doanh thu theo Kênh phân phối và Ngành hàng quý I/2025 tại Vinamilk khu vực ĐBSH (đơn vị: tỷ VNĐ):",
        "table": """| Ma_BC | Thang | Kenh_Ban | Nganh_Hang | Doanh_Thu_Ty | Loi_Nhuan_Gop_Ty |
| :--- | :---: | :--- | :--- | :---: | :---: |
| Q1-01 | T01 | Kênh GT | Sữa tươi | 28.0 | 10.64 |
| Q1-02 | T01 | Kênh GT | Sữa chua | 16.0 | 6.88 |
| Q1-03 | T01 | Kênh MT | Sữa tươi | 18.0 | 6.48 |
| Q1-04 | T01 | Kênh MT | Sữa thực vật | 9.0 | 4.14 |
| Q1-05 | T01 | TMĐT | Sữa bột | 11.0 | 5.28 |
| Q1-06 | T02 | Kênh GT | Sữa tươi | 26.0 | 9.88 |
| Q1-07 | T02 | Kênh GT | Sữa bột | 14.0 | 6.44 |
| Q1-08 | T02 | Kênh MT | Sữa chua | 15.0 | 6.15 |
| Q1-09 | T02 | TMĐT | Sữa thực vật | 8.0 | 3.68 |
| Q1-10 | T03 | Kênh MT | Sữa bột | 17.0 | 7.82 |
| Q1-11 | T03 | TMĐT | Sữa tươi | 7.0 | 2.52 |
| Q1-12 | T03 | Kênh GT | Sữa thực vật | 5.0 | 2.20 |""",
        "tasks": [
            "Xây dựng Pivot Table 2 chiều thứ nhất trên Google Sheets: `Rows = Nganh_Hang`, `Columns = Kenh_Ban`, `Values = Doanh_Thu_Ty` (`SUM`), để quan sát giá trị doanh thu tuyệt đối từng ô giao cắt giữa ngành hàng và kênh bán.",
            "Xây dựng Pivot Table 2 chiều thứ hai cùng cấu trúc nhưng đổi hiển thị sang `Show as: % of row` (tỷ trọng kênh trong từng ngành hàng) và giải thích sự khác biệt về ý nghĩa phân tích giữa `% of row` và `% of column`.",
            "Phân tích cơ cấu phân bổ kênh của 4 ngành hàng (chỉ ra ngành hàng phụ thuộc cao nhất vào `Kênh GT` và ngành hàng có tỷ trọng `TMĐT` cao nhất) và đề xuất 2 hành động tối ưu kênh phân phối cho quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Channel`, `02_Pivot_2D_Value`, `03_Pivot_2D_PctRow`) và 01 báo cáo phân tích Markdown (500 – 600 từ).\n"
            "- Báo cáo bao gồm ma trận kết quả tuyệt đối & `% of row`, giải thích kỹ thuật và phân tích chiến lược kênh."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập đúng Pivot Table 2 chiều và phân biệt % of row / % of column (3.5 điểm)", [
                "Cấu hình chính xác cả 2 Pivot Table (`Rows = Nganh_Hang`, `Columns = Kenh_Ban`, `SUM` và `% of row`) (2.0 điểm).",
                "Phân biệt chuẩn: `% of row` trả lời câu hỏi 'Trong doanh thu 1 ngành hàng, mỗi kênh chiếm bao nhiêu %?' (tổng hàng = 100%), còn `% of column` trả lời 'Trong tổng doanh thu 1 kênh, mỗi ngành hàng chiếm bao nhiêu %?' (tổng cột = 100%) (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả ma trận 2 chiều chính xác tuyệt đối (3.5 điểm)", [
                "Tính đúng tổng doanh thu toàn bảng 174,0 tỷ VNĐ: `Kênh GT` 89,0 tỷ (51,1%), `Kênh MT` 59,0 tỷ (33,9%), `TMĐT` 26,0 tỷ (14,9%) (1.5 điểm).",
                "Tính đúng tỷ trọng `% of row` theo ngành: `Sữa tươi` tổng 79,0 tỷ (`GT` 68,4%, `MT` 22,8%, `TMĐT` 8,9%); `Sữa bột` tổng 42,0 tỷ (`MT` 40,5%, `GT` 33,3%, `TMĐT` 26,2%); `Sữa chua` tổng 31,0 tỷ (`GT` 51,6%, `MT` 48,4%, `TMĐT` 0%); `Sữa thực vật` tổng 22,0 tỷ (`MT` 40,9%, `TMĐT` 36,4%, `GT` 22,7%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích chiến lược kênh và trình bày (3.0 điểm)", [
                "Chỉ đúng `Sữa tươi` phụ thuộc mạnh vào `Kênh GT` (68,4%), `Sữa thực vật` có tỷ trọng `TMĐT` cao nhất (36,4%), còn `Sữa chua` chưa ghi nhận doanh số `TMĐT` (0%) do rào cản bảo quản lạnh (2.0 điểm).",
                "Đề xuất 2 giải pháp thực tế (giao nhanh lạnh nội đô cho Sữa chua qua đối tác e-Commerce, đẩy gói combo Sữa thực vật trên MT/TMĐT), báo cáo đủ 500 – 600 từ (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M2", "bt": "BT2", "time": "45 phút",
        "title": "So sánh hiệu suất bán hàng theo khung giờ và nhóm khách bằng Pivot Table tại TH True Milk",
        "context": (
            "Hệ thống TH true mart ghi nhận biến động mạnh về lưu lượng mua sắm giữa các khung giờ trong ngày (Sáng, Trưa, Chiều tối) "
            "cũng như sự khác biệt rõ rệt về giá trị hóa đơn giữa khách hàng thành viên TH và khách vãng lai."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Vận hành Bán lẻ tại TH True Milk, bạn cần phân tích dữ liệu giao dịch tuần mẫu "
            "của cụm cửa hàng TP.HCM bằng Pivot Table 2 chiều để làm rõ khung giờ nào mang lại doanh thu lớn nhất, khung giờ nào "
            "đang có giá trị hóa đơn trung bình (`AVERAGE`) thấp cần kích cầu."
        ),
        "data_intro": "Bảng dữ liệu giao dịch theo Khung giờ và Nhóm khách hàng tuần 2 tháng 04/2025 tại cụm TH true mart TP.HCM:",
        "table": """| Ma_HD | Khung_Gio | Nhom_Khach | So_Mon | Gia_Tri_HD_NghinVND |
| :--- | :--- | :--- | :---: | :---: |
| TM-01 | Sáng (7h-11h) | Thành viên | 4 | 340 |
| TM-02 | Sáng (7h-11h) | Vãng lai | 2 | 145 |
| TM-03 | Trưa (11h-15h) | Vãng lai | 2 | 120 |
| TM-04 | Chiều tối (15h-21h) | Thành viên | 5 | 460 |
| TM-05 | Chiều tối (15h-21h) | Vãng lai | 3 | 230 |
| TM-06 | Sáng (7h-11h) | Thành viên | 4 | 380 |
| TM-07 | Trưa (11h-15h) | Thành viên | 3 | 240 |
| TM-08 | Chiều tối (15h-21h) | Thành viên | 6 | 520 |
| TM-09 | Trưa (11h-15h) | Vãng lai | 1 | 90 |
| TM-10 | Chiều tối (15h-21h) | Vãng lai | 3 | 250 |
| TM-11 | Sáng (7h-11h) | Vãng lai | 2 | 155 |
| TM-12 | Chiều tối (15h-21h) | Thành viên | 5 | 490 |""",
        "tasks": [
            "Tạo Pivot Table 2 chiều với `Rows = Khung_Gio`, `Columns = Nhom_Khach`, `Values` gồm `Gia_Tri_HD_NghinVND` (`SUM`) và `Ma_HD` (`COUNTA`) để đo quy mô doanh thu và số lượt mua ở từng ô giao cắt.",
            "Tạo Pivot Table 2 chiều thứ hai với `Rows = Khung_Gio`, `Columns = Nhom_Khach`, `Values = Gia_Tri_HD_NghinVND` (`AVERAGE`) kết hợp `So_Mon` (`AVERAGE`) nhằm phân tích chất lượng giỏ hàng (AOV và số món/đơn).",
            "Phân tích sự chênh lệch doanh thu và AOV giữa 3 khung giờ và 2 nhóm khách hàng, từ đó đề xuất 2 chương trình kích cầu phù hợp cho khung giờ thấp điểm `Trưa (11h-15h)`."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Traffic`, `02_Pivot_SumCount`, `03_Pivot_AOV`) kèm 01 báo cáo Markdown (500 – 600 từ).\n"
            "- Báo cáo bao gồm kết quả 2 ma trận Pivot Table, phân tích hành vi theo khung giờ và 2 đề xuất kích cầu."
        ),
        "rubric": [
            ("Tiêu chí 1: Cấu hình chính xác 2 Pivot Table đa chỉ số (3.5 điểm)", [
                "Pivot Table 1 thiết lập chuẩn `Rows = Khung_Gio`, `Columns = Nhom_Khach`, `SUM` và `COUNTA` (2.0 điểm).",
                "Pivot Table 2 dùng đúng phương thức tổng hợp `AVERAGE` cho cả giá trị hóa đơn và số món mỗi đơn (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tổng hợp số liệu chính xác tuyệt đối (3.5 điểm)", [
                "Tổng doanh thu 3.420 nghìn VNĐ (12 đơn): `Chiều tối` dẫn đầu 1.950 nghìn (57,0%, 5 đơn, AOV 390 nghìn); `Sáng` 1.020 nghìn (29,8%, 4 đơn, AOV 255 nghìn); `Trưa` 450 nghìn (13,2%, 3 đơn, AOV 150 nghìn) (2.0 điểm).",
                "Phân hóa nhóm khách chính xác: `Thành viên` đạt 2.430 nghìn trên 6 đơn (71,1% tổng doanh thu, AOV 405 nghìn, TB 4,5 món/đơn); `Vãng lai` đạt 990 nghìn trên 6 đơn (28,9%, AOV 165 nghìn, TB 2,2 món/đơn) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích hành vi mua sắm và đề xuất kích cầu (3.0 điểm)", [
                "Phân tích sắc nét khoảng cách: khách `Thành viên` khung `Chiều tối` tạo tới 1.470 nghìn (43,0% tổng doanh thu cả ngày, AOV 490 nghìn), trong khi khung `Trưa` chủ yếu là khách vãng lai mua lẻ 1–2 món (2.0 điểm).",
                "Đề xuất 2 chương trình thực tế cho giờ trưa (combo bữa trưa sữa chua + sữa hạt cho dân văn phòng, ưu đãi tích điểm nhân đôi khung 11h–15h), báo cáo đủ 500 – 600 từ (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M2", "bt": "BT3", "time": "45 phút",
        "title": "Phân tích mức độ hoàn thành doanh số theo vùng và kênh bằng Pivot Table tại Masan Consumer",
        "context": (
            "Masan Consumer quản trị hiệu quả đội ngũ phân phối thông qua so sánh doanh số thực đạt với chỉ tiêu kế hoạch "
            "ở cả hai kênh: Tạp hóa truyền thống (GT) và Chuỗi siêu thị/cửa hàng tiện lợi (MT). Việc nhìn tổng chung toàn quốc "
            "thường che khuất tình trạng kênh này vượt chỉ tiêu nhưng kênh kia hụt kế hoạch ở từng vùng."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Kinh doanh tại Masan Consumer, bạn nhận bảng dữ liệu bán hàng tháng 03/2025 "
            "của 3 vùng (Bắc, Trung, Nam). Bạn cần dùng Pivot Table 2 chiều kết hợp `Show as: % of column` và bộ lọc để bóc tách "
            "chính xác cơ cấu đóng góp và khoảng cách đạt chỉ tiêu giữa 2 kênh."
        ),
        "data_intro": "Bảng dữ liệu doanh số thực tế và kế hoạch tháng 03/2025 của Masan Consumer (đơn vị: tỷ VNĐ):",
        "table": """| Ma_Vung_Kenh | Vung | Kenh | Nganh_Hang | Thuc_Dat_Ty | Ke_Hoach_Ty | Chenh_Lech_Ty |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| MB-GT-1 | Miền Bắc | GT | Gia vị | 42.0 | 40.0 | 2.0 |
| MB-GT-2 | Miền Bắc | GT | Thực phẩm tiện lợi | 31.0 | 34.0 | -3.0 |
| MB-MT-1 | Miền Bắc | MT | Gia vị | 19.0 | 18.0 | 1.0 |
| MB-MT-2 | Miền Bắc | MT | Đồ uống | 14.0 | 16.0 | -2.0 |
| MT-GT-1 | Miền Trung | GT | Gia vị | 24.0 | 25.0 | -1.0 |
| MT-GT-2 | Miền Trung | GT | Thực phẩm tiện lợi | 18.0 | 20.0 | -2.0 |
| MT-MT-1 | Miền Trung | MT | Đồ uống | 11.0 | 10.0 | 1.0 |
| MN-GT-1 | Miền Nam | GT | Gia vị | 48.0 | 45.0 | 3.0 |
| MN-GT-2 | Miền Nam | GT | Thực phẩm tiện lợi | 36.0 | 35.0 | 1.0 |
| MN-MT-1 | Miền Nam | MT | Gia vị | 27.0 | 24.0 | 3.0 |
| MN-MT-2 | Miền Nam | MT | Đồ uống | 22.0 | 20.0 | 2.0 |""",
        "tasks": [
            "Xây dựng Pivot Table 2 chiều trên Google Sheets với `Rows = Vung`, `Columns = Kenh`, `Values` gồm `Thuc_Dat_Ty` (`SUM`), `Ke_Hoach_Ty` (`SUM`) và `Chenh_Lech_Ty` (`SUM`) để xác định vùng/kênh nào vượt hoặc hụt kế hoạch.",
            "Tạo Pivot Table thứ hai với `Rows = Nganh_Hang`, `Columns = Kenh`, `Values = Thuc_Dat_Ty` (`Show as: % of column`) để phân tích sự khác biệt cấu trúc danh mục sản phẩm giữa kênh `GT` và kênh `MT`.",
            "Phân tích nguyên nhân khiến tổng toàn quốc vượt kế hoạch (+5,0 tỷ) nhưng `Miền Bắc` và `Miền Trung` lại hụt chỉ tiêu ở một số phân khúc, từ đó nêu 2 kiến nghị điều hành cho tháng 04/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Target`, `02_Pivot_Region_Channel`, `03_Pivot_Category_Mix`) kèm 01 báo cáo Markdown (500 – 600 từ).\n"
            "- Báo cáo thể hiện rõ bảng chênh lệch thực đạt/kế hoạch, bảng `% of column` và phân tích điều hành."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập chính xác 2 Pivot Table phân tích đa chiều (3.5 điểm)", [
                "Pivot Table 1 cấu hình chuẩn `Rows = Vung`, `Columns = Kenh`, tổng hợp đồng thời `Thuc_Dat_Ty`, `Ke_Hoach_Ty` và `Chenh_Lech_Ty` (2.0 điểm).",
                "Pivot Table 2 dùng đúng `Show as: % of column` theo `Rows = Nganh_Hang`, `Columns = Kenh` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tổng hợp số liệu chính xác tuyệt đối (3.5 điểm)", [
                "Tổng toàn quốc đạt 292,0 tỷ / kế hoạch 287,0 tỷ (vượt +5,0 tỷ, đạt 101,7%): `Miền Nam` vượt +9,0 tỷ (133,0/124,0); `Miền Bắc` hụt -2,0 tỷ (106,0/108,0); `Miền Trung` hụt -2,0 tỷ (53,0/55,0) (2.0 điểm).",
                "Cơ cấu `% of column` chuẩn xác: trong kênh `GT` (199,0 tỷ), `Gia vị` chiếm 57,3% (114,0 tỷ) và `Thực phẩm tiện lợi` chiếm 42,7% (85,0 tỷ); trong kênh `MT` (93,0 tỷ), `Đồ uống` chiếm 50,5% (47,0 tỷ) và `Gia vị` chiếm 49,5% (46,0 tỷ) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích độ lệch ẩn sau tổng chung và kiến nghị (3.0 điểm)", [
                "Chỉ rõ thành tích vượt +9,0 tỷ của `Miền Nam` đã che khuất mức hụt -5,0 tỷ của nhóm `Thực phẩm tiện lợi` tại `Miền Bắc` (-3,0 tỷ) và `Miền Trung` (-2,0 tỷ) cùng `Đồ uống MT Miền Bắc` (-2,0 tỷ) (2.0 điểm).",
                "Đề xuất 2 hành động trọng tâm cho nhóm hàng hụt kế hoạch ở Bắc & Trung, trình bày chặt chẽ đúng 500 – 600 từ (1.0 điểm)."
            ])
        ]
    },
    # ===================== M3 (VDNC - FAIR) =====================
    {
        "level": "M3", "bt": "BT1", "time": "50 phút",
        "title": "Ứng dụng Calculated Field và bộ lọc điều kiện trong Pivot Table để phân tích biên lợi nhuận tại Vinamilk",
        "context": (
            "Khi đánh giá hiệu quả danh mục sản phẩm sữa, Ban Giám đốc Vinamilk không chỉ nhìn vào tổng doanh thu mà còn quan tâm "
            "đến Biên lợi nhuận gộp (`Gross Margin %`) và Giá bán bình quân mỗi thùng. Việc tính các tỷ số này sai cách (ví dụ "
            "lấy `AVERAGE` trên cột phần trăm từng dòng) sẽ tạo ra sai số trọng số nghiêm trọng."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Tài chính Thương mại tại Vinamilk, bạn nhận bộ dữ liệu giao hàng quý I/2025 "
            "gồm 12 lô phân phối theo sản phẩm và kênh bán. Bạn cần sử dụng tính năng `Calculated Field` (Trường tính toán) "
            "và `Filter by condition` ngay trong Pivot Table của Google Sheets để tính chính xác biên lợi nhuận gộp có trọng số "
            "và lọc ra các dòng sản phẩm có biên lợi nhuận dưới ngưỡng mục tiêu 35%."
        ),
        "data_intro": "Bảng dữ liệu doanh thu, giá vốn và chiết khấu thương mại quý I/2025 tại Vinamilk (đơn vị tiền: triệu VNĐ):",
        "table": """| Ma_Lo | Thang | Nhom_SP | Kenh | So_Thung | Doanh_Thu_Thuan | Gia_Von | Chi_Phi_Chiet_Khau |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| VL-01 | T01 | Sữa tươi 100% | GT | 1200 | 420 | 268.8 | 21.0 |
| VL-02 | T01 | Sữa tươi 100% | MT | 900 | 306 | 201.6 | 24.5 |
| VL-03 | T01 | Sữa chua ăn | GT | 1000 | 300 | 177.0 | 15.0 |
| VL-04 | T01 | Sữa bột trẻ em | MT | 300 | 450 | 238.5 | 27.0 |
| VL-05 | T02 | Sữa tươi 100% | GT | 1100 | 385 | 246.4 | 19.2 |
| VL-06 | T02 | Sữa thực vật | MT | 600 | 270 | 148.5 | 18.9 |
| VL-07 | T02 | Sữa chua uống | GT | 950 | 285 | 193.8 | 14.3 |
| VL-08 | T02 | Sữa bột trẻ em | GT | 250 | 375 | 198.8 | 15.0 |
| VL-09 | T03 | Sữa thực vật | TMĐT | 500 | 230 | 124.2 | 27.6 |
| VL-10 | T03 | Sữa chua uống | MT | 850 | 246.5 | 173.4 | 19.7 |
| VL-11 | T03 | Sữa chua ăn | MT | 800 | 232 | 141.6 | 18.6 |
| VL-12 | T03 | Sữa tươi 100% | TMĐT | 400 | 136 | 89.6 | 16.3 |""",
        "tasks": [
            "Tạo Pivot Table chính trên Google Sheets với `Rows = Nhom_SP`, `Values` gồm `Doanh_Thu_Thuan` (`SUM`), `Gia_Von` (`SUM`), `So_Thung` (`SUM`) và thêm 2 `Calculated Field` (Summarize by: `Custom`): `Bien_Gop_Pct = (SUM(Doanh_Thu_Thuan)-SUM(Gia_Von))/SUM(Doanh_Thu_Thuan)` và `Gia_BQ_Thung = SUM(Doanh_Thu_Thuan)/SUM(So_Thung)`.",
            "Giải thích bằng ví dụ số liệu cụ thể tại sao phải dùng `Calculated Field` (`SUM/SUM`) trong Pivot Table thay vì tạo cột `Bien_Gop` ở bảng gốc rồi dùng `AVERAGE` trong Pivot Table.",
            "Tạo Pivot Table thứ hai theo `Rows = Nhom_SP` + `Kenh` và dùng `Filter by condition` (hoặc sắp xếp) xác định những tổ hợp `Nhóm SP – Kênh` có `Bien_Gop_Pct < 35%` hoặc tỷ lệ chiết khấu (`SUM(Chi_Phi_Chiet_Khau)/SUM(Doanh_Thu_Thuan)`) vượt quá `8%`.",
            "Đề xuất 3 giải pháp điều chỉnh chính sách giá/chiết khấu thương mại nhằm cải thiện biên lợi nhuận cho nhóm sản phẩm dưới ngưỡng 35% trong quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Margin`, `02_Pivot_CalcField`, `03_Pivot_Alert`) kèm 01 báo cáo phân tích Markdown (600 – 700 từ).\n"
            "- Báo cáo trình bày rõ cú pháp 2 `Calculated Field`, bảng biên gộp có trọng số theo 5 nhóm SP và 3 kiến nghị thương mại."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập đúng Calculated Field với Summarize by Custom (3.0 điểm)", [
                "Viết chính xác công thức `Calculated Field` cho `Bien_Gop_Pct` (`=(SUM(Doanh_Thu_Thuan)-SUM(Gia_Von))/SUM(Doanh_Thu_Thuan)`) và `Gia_BQ_Thung` (`=SUM(Doanh_Thu_Thuan)/SUM(So_Thung)`) chọn `Summarize by: Custom` (2.0 điểm).",
                "Giải thích thuyết phục nguyên lý trung bình có trọng số (`Weighted Average`), tránh sai lệch do các lô hàng có quy mô doanh thu khác nhau (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tổng hợp biên lợi nhuận và cảnh báo chính xác (3.5 điểm)", [
                "Tính đúng kết quả 5 nhóm sản phẩm (tổng DT 3.635,5 triệu, tổng GV 2.202,2 triệu, biên gộp chung 39,4%): `Sữa bột trẻ em` 47,0% (1,50 tr/thùng); `Sữa thực vật` 45,5% (0,455 tr/thùng); `Sữa chua ăn` 40,1% (0,296 tr/thùng); `Sữa tươi 100%` 35,3% (0,346 tr/thùng); `Sữa chua uống` 30,9% (0,295 tr/thùng) (2.0 điểm).",
                "Nhận diện đúng các tổ hợp dưới ngưỡng hoặc chiết khấu cao: `Sữa chua uống – MT` (biên gộp 29,7%, chiết khấu 8,0%), `Sữa chua uống – GT` (biên gộp 32,0%), `Sữa tươi 100% – MT` (biên gộp 34,1%, chiết khấu 8,0%), `Sữa tươi 100% – TMĐT` (biên gộp 34,1%, chiết khấu 12,0%) và `Sữa thực vật – TMĐT` (chiết khấu 12,0%) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích thương mại và đề xuất hành động (2.5 điểm)", [
                "Chỉ rõ `Sữa chua uống` là nhóm duy nhất có biên gộp toàn ngành dưới 35% (30,9%) và kênh `TMĐT` đang chịu tỷ lệ chiết khấu tới 12% làm thu hẹp biên ròng (1.5 điểm).",
                "Đề xuất đủ 3 giải pháp thực tiễn (đóng gói lốc lớn tăng giá bán ròng/thùng, chuyển chiết khấu tiền mặt trên TMĐT sang quà tặng kèm, kiểm soát trần chiết khấu MT <= 7%) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Cấu trúc báo cáo và văn phong (1.0 điểm)", [
                "Độ dài 600 – 700 từ, số liệu khớp 100% giữa Pivot Table và báo cáo Markdown (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M3", "bt": "BT2", "time": "50 phút",
        "title": "Nhóm ngày tháng và phân tích xu hướng mùa vụ bằng Pivot Table tại TH True Milk",
        "context": (
            "Tiêu thụ các sản phẩm sữa giải khát, kem và sữa tươi của TH True Milk chịu tác động rõ rệt của yếu tố thời tiết "
            "và mùa vụ tựu trường giữa các quý trong năm. Bộ phận Kế hoạch Cung ứng cần gom dữ liệu bán hàng theo ngày thành "
            "tổng hợp theo Quý/Tháng trên Pivot Table để dự báo năng lực sản xuất và phân bổ kho lạnh."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Kế hoạch tại TH True Milk, bạn được bàn giao bảng dữ liệu đơn hàng theo ngày "
            "trải dài từ tháng 01 đến tháng 09/2025. Thay vì phải tạo thêm các cột công thức `MONTH`/`QUARTER` thủ công, "
            "bạn cần vận dụng tính năng `Create pivot date group` trên Google Sheets để nhóm thời gian theo Quý và so sánh "
            "biến động giữa 3 nhóm sản phẩm."
        ),
        "data_intro": "Bảng dữ liệu giao hàng theo ngày (01/2025 – 09/2025) khu vực miền Bắc của TH True Milk (đơn vị doanh thu: triệu VNĐ):",
        "table": """| Ma_Don | Ngay_Giao | Nhom_SP | Khu_Vuc | San_Luong_Thung | Doanh_Thu_Tr |
| :--- | :--- | :--- | :--- | :---: | :---: |
| TH-01 | 15/01/2025 | Sữa tươi | Hà Nội | 800 | 280 |
| TH-02 | 20/02/2025 | Kem & Sữa chua | Hà Nội | 320 | 128 |
| TH-03 | 12/03/2025 | Nước trái cây | Hải Phòng | 400 | 120 |
| TH-04 | 18/04/2025 | Sữa tươi | Hà Nội | 880 | 308 |
| TH-05 | 10/05/2025 | Kem & Sữa chua | Hải Phòng | 650 | 260 |
| TH-06 | 22/06/2025 | Nước trái cây | Hà Nội | 780 | 234 |
| TH-07 | 08/07/2025 | Kem & Sữa chua | Hà Nội | 740 | 296 |
| TH-08 | 19/08/2025 | Nước trái cây | Hải Phòng | 720 | 216 |
| TH-09 | 05/09/2025 | Sữa tươi | Hà Nội | 1050 | 367.5 |
| TH-10 | 14/02/2025 | Sữa tươi | Hải Phòng | 600 | 210 |
| TH-11 | 25/05/2025 | Sữa tươi | Hải Phòng | 700 | 245 |
| TH-12 | 12/09/2025 | Sữa tươi | Hải Phòng | 820 | 287 |""",
        "tasks": [
            "Tạo Pivot Table với `Rows = Ngay_Giao`, sử dụng chuột phải -> `Create pivot date group` -> `Year-Quarter` (nhóm theo Quý), đặt `Columns = Nhom_SP` và `Values = Doanh_Thu_Tr` (`SUM`) để quan sát diễn biến doanh thu Q1, Q2, Q3/2025 của từng nhóm sản phẩm.",
            "Tạo bảng tính tăng trưởng theo quý kế tiếp ngay cạnh Pivot Table (`QoQ Growth % = (Q_sau - Q_truoc) / Q_truoc`) và dùng Pivot Table thứ hai thiết lập `Show as: % of column` theo `Year-Quarter` để xem cơ cấu phân bổ doanh thu của mỗi nhóm hàng qua 3 quý.",
            "Phân tích đặc tính mùa vụ khác biệt giữa `Sữa tươi` (bùng nổ vào mùa tựu trường Q3), `Kem & Sữa chua` và `Nước trái cây` (tăng mạnh vào cao điểm nắng nóng Q2–Q3 so với Q1 mùa lạnh).",
            "Đề xuất 3 khuyến nghị kế hoạch sản xuất và tồn kho kho lạnh cho giai đoạn chuyển mùa Q3 sang Q4/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Daily`, `02_Pivot_Quarter`, `03_Seasonality_Mix`) kèm 01 báo cáo Markdown (600 – 700 từ).\n"
            "- Báo cáo bao gồm hướng dẫn thao tác `Create pivot date group`, bảng tăng trưởng QoQ theo nhóm hàng và 3 kiến nghị chuỗi cung ứng."
        ),
        "rubric": [
            ("Tiêu chí 1: Sử dụng đúng tính năng Create pivot date group trên Google Sheets (2.5 điểm)", [
                "Nhóm đúng trường `Ngay_Giao` thành 3 kỳ `2025-Q1`, `2025-Q2`, `2025-Q3` bằng `Create pivot date group -> Year-Quarter` (yêu cầu cột ngày đúng định dạng Date) (1.5 điểm).",
                "Kết hợp chuẩn `Columns = Nhom_SP` và tạo Pivot Table phụ hiển thị `% of column` (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tổng hợp theo quý và tính tăng trưởng QoQ chính xác (3.5 điểm)", [
                "Tính đúng tổng doanh thu 3 quý = 2.951,5 triệu VNĐ: `Q1` đạt 738,0 triệu; `Q2` đạt 1.047,0 triệu (+41,9% QoQ); `Q3` đạt 1.166,5 triệu (+11,4% QoQ) (2.0 điểm).",
                "Tính đúng từng nhóm hàng qua 3 quý: `Sữa tươi` (Q1: 490,0 -> Q2: 553,0 [+12,9%] -> Q3: 654,5 [+18,4%]); `Kem & Sữa chua` (Q1: 128,0 -> Q2: 260,0 [+103,1%] -> Q3: 296,0 [+13,8%]); `Nước trái cây` (Q1: 120,0 -> Q2: 234,0 [+95,0%] -> Q3: 216,0 [-7,7%]) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích mùa vụ và kiến nghị chuỗi cung ứng (3.0 điểm)", [
                "Lý giải sắc bén hai nhịp mùa vụ: nhóm đồ lạnh/giải khát (`Kem & Sữa chua`, `Nước trái cây`) tăng gấp đôi từ Q1 sang Q2 (+103,1% và +95,0%), còn `Sữa tươi` giữ nền ổn định và bật tăng mạnh ở Q3 (+18,4%) trùng mùa tựu trường tháng 09 (1.5 điểm).",
                "Đề xuất 3 hành động cụ thể cho Q4 (giảm dần tồn kho lạnh kem/nước giải khát từ cuối tháng 09, duy trì công suất cao cho Sữa tươi học đường, ưu đãi giữ cầu mùa lạnh) (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và tính nhất quán số liệu (1.0 điểm)", [
                "Đúng dung lượng 600 – 700 từ, số liệu nhất quán 100% giữa Pivot Table và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M3", "bt": "BT3", "time": "55 phút",
        "title": "Xây dựng Pivot Table đa cấp phân tích hiệu quả chiết khấu theo nhà phân phối tại Masan Consumer",
        "context": (
            "Hệ thống phân phối của Masan Consumer bao gồm các nhà phân phối cấp 1 (NPP) phụ trách từng tỉnh thành. "
            "Hàng quý, phòng Quản trị Thương mại (Trade Marketing) cần rà soát mối quan hệ giữa tỷ lệ chiết khấu hỗ trợ "
            "và doanh thu ròng trên từng NPP để ngăn ngừa tình trạng chi chiết khấu cao nhưng doanh số không tương xứng."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích Trade Marketing tại Masan Consumer, bạn nhận bảng giao dịch xuất hàng "
            "quý I/2025 của 4 NPP tại miền Tây. Bạn cần xây dựng Pivot Table đa cấp (`Rows`: `Ten_NPP` -> `Nganh_Hang`), "
            "tích hợp `Calculated Field` tính tỷ lệ chiết khấu thực tế và doanh thu ròng bình quân/đơn để phát hiện NPP "
            "vượt định mức chiết khấu 6%."
        ),
        "data_intro": "Bảng dữ liệu xuất hàng quý I/2025 cho 4 NPP miền Tây của Masan Consumer (đơn vị tiền: triệu VNĐ):",
        "table": """| Ma_HD | Ten_NPP | Tinh | Nganh_Hang | Doanh_Thu_Goc | Chiet_Khau_TM | Gia_Von |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| MT-01 | NPP Mekong Food | Cần Thơ | Gia vị | 620 | 31.0 | 372.0 |
| MT-02 | NPP Mekong Food | Cần Thơ | Mì ăn liền | 480 | 28.8 | 312.0 |
| MT-03 | NPP Mekong Food | Cần Thơ | Đồ uống | 300 | 15.0 | 186.0 |
| MT-04 | NPP Hậu Giang Xanh | Hậu Giang | Gia vị | 340 | 27.2 | 204.0 |
| MT-05 | NPP Hậu Giang Xanh | Hậu Giang | Mì ăn liền | 290 | 26.1 | 188.5 |
| MT-06 | NPP Hậu Giang Xanh | Hậu Giang | Đồ uống | 210 | 14.7 | 130.2 |
| MT-07 | NPP An Giang Mart | An Giang | Gia vị | 510 | 25.5 | 306.0 |
| MT-08 | NPP An Giang Mart | An Giang | Mì ăn liền | 420 | 21.0 | 273.0 |
| MT-09 | NPP An Giang Mart | An Giang | Đồ uống | 270 | 13.5 | 167.4 |
| MT-10 | NPP Tiền Giang Plus | Tiền Giang | Gia vị | 460 | 32.2 | 276.0 |
| MT-11 | NPP Tiền Giang Plus | Tiền Giang | Mì ăn liền | 380 | 30.4 | 247.0 |
| MT-12 | NPP Tiền Giang Plus | Tiền Giang | Đồ uống | 250 | 17.5 | 155.0 |""",
        "tasks": [
            "Xây dựng Pivot Table đa cấp (Nested Rows) với `Rows` gồm cấp 1 `Ten_NPP` và cấp 2 `Nganh_Hang`, bật `Show totals` cho cả cấp 1 và tổng cộng; `Values` gồm `Doanh_Thu_Goc` (`SUM`), `Chiet_Khau_TM` (`SUM`) và 3 `Calculated Field` (`Summarize by: Custom`): `Doanh_Thu_Rong = SUM(Doanh_Thu_Goc)-SUM(Chiet_Khau_TM)`, `Ty_Le_CK = SUM(Chiet_Khau_TM)/SUM(Doanh_Thu_Goc)`, và `Bien_Gop_Rong = (SUM(Doanh_Thu_Goc)-SUM(Chiet_Khau_TM)-SUM(Gia_Von))/(SUM(Doanh_Thu_Goc)-SUM(Chiet_Khau_TM))`.",
            "Sắp xếp cấp `Ten_NPP` theo `Doanh_Thu_Rong` giảm dần và xác định chính xác các NPP có `Ty_Le_CK > 6,0%` (vượt trần ngân sách Trade Marketing).",
            "So sánh hiệu quả thương mại giữa `NPP Mekong Food` / `NPP An Giang Mart` với `NPP Hậu Giang Xanh` / `NPP Tiền Giang Plus`, lý giải tác động của tỷ lệ chiết khấu vượt trần lên biên lợi nhuận gộp ròng.",
            "Đề xuất cơ chế chiết khấu bậc thang (Tiered Rebate) gắn với chỉ tiêu doanh số và tỷ trọng nhóm `Gia vị` để kiểm soát trần chiết khấu toàn vùng dưới 6% trong quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_NPP`, `02_Pivot_Nested_NPP`) và 01 báo cáo phân tích Markdown (600 – 700 từ).\n"
            "- Báo cáo bao gồm cú pháp 3 `Calculated Field`, bảng tổng hợp 4 NPP và thiết kế chính sách chiết khấu bậc thang."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập Pivot Table đa cấp và 3 Calculated Field chuẩn xác (3.0 điểm)", [
                "Cấu hình đúng 2 tầng `Rows` (`Ten_NPP` -> `Nganh_Hang`) kèm tổng phụ `Show totals` và sắp xếp giảm dần theo `Doanh_Thu_Rong` (1.5 điểm).",
                "Viết tường minh 3 `Calculated Field` (`Doanh_Thu_Rong`, `Ty_Le_CK`, `Bien_Gop_Rong`) chọn `Summarize by: Custom` không sai trọng số (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tổng hợp 4 NPP chính xác tuyệt đối (3.5 điểm)", [
                "Tổng vùng: DT gốc 4.530,0 triệu, Chiết khấu 282,9 triệu (6,25%), DT ròng 4.247,1 triệu, Biên gộp ròng 33,7% (1.5 điểm).",
                "Kết quả từng NPP: `NPP Mekong Food` (DT ròng 1.325,2tr, CK 5,34%, Biên 34,3%); `NPP An Giang Mart` (DT ròng 1.140,0tr, CK 5,00%, Biên 34,5%); `NPP Tiền Giang Plus` (DT ròng 1.009,9tr, CK 7,35%, Biên 32,9%); `NPP Hậu Giang Xanh` (DT ròng 772,0tr, CK 8,10%, Biên 32,3%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích chênh lệch và thiết kế chính sách chiết khấu mới (2.5 điểm)", [
                "Chỉ đúng 2 NPP vượt trần 6% là `NPP Hậu Giang Xanh` (8,10%, cao nhất ở Mì ăn liền 9,0%) và `NPP Tiền Giang Plus` (7,35%), kéo tỷ lệ chiết khấu chung cả vùng lên 6,25% (1.5 điểm).",
                "Đề xuất khung chiết khấu bậc thang gắn KPI doanh thu ròng (ví dụ: chiết khấu nền 4,5%, thưởng thêm 1,5% chỉ khi đạt >= 100% kế hoạch và giữ tỷ trọng Gia vị >= 45%) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Hình thức trình bày và tính nhất quán (1.0 điểm)", [
                "Đúng dung lượng 600 – 700 từ, số liệu khớp tuyệt đối giữa Pivot Table và báo cáo (1.0 điểm)."
            ])
        ]
    },
    # ===================== M4 (ST - GOOD) =====================
    {
        "level": "M4", "bt": "BT1", "time": "55 phút",
        "title": "Xây dựng bộ Pivot Table đa góc nhìn và đề xuất tối ưu danh mục sữa tại Vinamilk",
        "context": (
            "Năm 2025, Vinamilk đẩy mạnh tái định vị danh mục sản phẩm nhằm tăng tỷ trọng các dòng có biên lợi nhuận cao "
            "(sữa thực vật, sữa hữu cơ, sữa chua Hy Lạp) đồng thời duy trì độ phủ của nhóm sản phẩm chủ lực (sữa tươi, sữa đặc). "
            "Giám đốc Nhãn hàng cần một bộ phân tích đa góc nhìn bằng Pivot Table để so sánh tốc độ tăng trưởng và hiệu quả sinh lời."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích Chiến lược Danh mục tại Vinamilk, bạn tiếp nhận bảng dữ liệu so sánh "
            "bán hàng Quý I/2024 và Quý I/2025 của 5 dòng sản phẩm tại 2 thị trường lớn (TP.HCM và Hà Nội). Bạn cần sáng tạo "
            "bộ 3 Pivot Table bổ trợ lẫn nhau (theo Năm, theo Thị trường, theo Biên đóng góp) để phân nhóm danh mục theo tư duy "
            "ma trận tăng trưởng – sinh lời và kiến nghị phân bổ ngân sách marketing quý II."
        ),
        "data_intro": "Bảng dữ liệu bán hàng so sánh Q1/2024 và Q1/2025 của 5 dòng sản phẩm Vinamilk (đơn vị: tỷ VNĐ):",
        "table": """| Ma_BG | Nam | Thi_Truong | Dong_SP | Doanh_Thu_Ty | Loi_Nhuan_Gop_Ty | Chi_Phi_MKT_Ty |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: |
| V-01 | 2024 | TP.HCM | Sữa tươi 100% | 85.0 | 30.6 | 6.8 |
| V-02 | 2024 | Hà Nội | Sữa tươi 100% | 75.0 | 27.0 | 6.0 |
| V-03 | 2024 | TP.HCM | Sữa đặc Ông Thọ | 64.0 | 23.0 | 3.2 |
| V-04 | 2024 | Hà Nội | Sữa đặc Ông Thọ | 56.0 | 20.2 | 2.8 |
| V-05 | 2024 | TP.HCM | Sữa thực vật | 18.0 | 8.3 | 3.6 |
| V-06 | 2024 | Hà Nội | Sữa thực vật | 12.0 | 5.5 | 2.4 |
| V-07 | 2024 | TP.HCM | Sữa hữu cơ Organic | 20.0 | 9.6 | 3.0 |
| V-08 | 2024 | Hà Nội | Sữa hữu cơ Organic | 15.0 | 7.2 | 2.3 |
| V-09 | 2024 | TP.HCM | Sữa chua ăn | 45.0 | 18.0 | 4.5 |
| V-10 | 2024 | Hà Nội | Sữa chua ăn | 40.0 | 16.0 | 4.0 |
| V-11 | 2025 | TP.HCM | Sữa tươi 100% | 91.0 | 32.8 | 7.3 |
| V-12 | 2025 | Hà Nội | Sữa tươi 100% | 79.0 | 28.4 | 6.3 |
| V-13 | 2025 | TP.HCM | Sữa đặc Ông Thọ | 65.0 | 23.4 | 3.3 |
| V-14 | 2025 | Hà Nội | Sữa đặc Ông Thọ | 57.0 | 20.5 | 2.9 |
| V-15 | 2025 | TP.HCM | Sữa thực vật | 26.0 | 12.2 | 4.7 |
| V-16 | 2025 | Hà Nội | Sữa thực vật | 19.0 | 8.9 | 3.4 |
| V-17 | 2025 | TP.HCM | Sữa hữu cơ Organic | 25.0 | 12.3 | 3.5 |
| V-18 | 2025 | Hà Nội | Sữa hữu cơ Organic | 20.0 | 9.8 | 2.8 |
| V-19 | 2025 | TP.HCM | Sữa chua ăn | 44.0 | 17.6 | 4.8 |
| V-20 | 2025 | Hà Nội | Sữa chua ăn | 38.0 | 15.2 | 4.2 |""",
        "tasks": [
            "Xây dựng Pivot Table 1 (`Rows = Dong_SP`, `Columns = Nam`, `Values = Doanh_Thu_Ty` dạng `SUM`) kèm cột công thức ngoài tính Tăng trưởng YoY (`(2025 - 2024) / 2024`) cho 5 dòng sản phẩm.",
            "Xây dựng Pivot Table 2 lọc riêng `Nam = 2025`, `Rows = Dong_SP`, sử dụng 2 `Calculated Field` (`Summarize by: Custom`): `Bien_Gop_2025 = SUM(Loi_Nhuan_Gop_Ty)/SUM(Doanh_Thu_Ty)` và `Bien_Sau_MKT_2025 = (SUM(Loi_Nhuan_Gop_Ty)-SUM(Chi_Phi_MKT_Ty))/SUM(Doanh_Thu_Ty)`.",
            "Xây dựng Pivot Table 3 (`Rows = Thi_Truong`, `Columns = Nam`, `Values = Doanh_Thu_Ty` và `Loi_Nhuan_Gop_Ty`) để so sánh động lực tăng trưởng giữa TP.HCM và Hà Nội.",
            "Phân loại 5 dòng sản phẩm vào 3 nhóm chiến lược (`Ngôi sao tăng trưởng`, `Bò sữa tạo tiền mặt`, `Cần làm mới`) dựa trên 2 trục Tăng trưởng YoY và Biên sau MKT, đồng thời sáng tạo phương án tái phân bổ 10% ngân sách MKT trong quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Portfolio`, `02_Pivot_YoY`, `03_Pivot_Margin2025`, `04_Pivot_Market`) và 01 báo cáo chiến lược Markdown (650 – 750 từ).\n"
            "- Báo cáo bao gồm đầy đủ kết quả 3 Pivot Table, ma trận phân nhóm 5 dòng SP và phương án tái phân bổ ngân sách MKT."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết kế đồng bộ bộ 3 Pivot Table đa góc nhìn (3.0 điểm)", [
                "Cấu hình đúng 3 Pivot Table tách biệt góc nhìn: so sánh năm YoY, biên đóng góp 2025 có `Calculated Field` (`Custom`), và đối chiếu 2 thị trường (2.0 điểm).",
                "Áp dụng đúng `Filters = Nam (2025)` trên Pivot Table 2 không làm ảnh hưởng dữ liệu gốc (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác YoY và Biên sau MKT 2025 (3.5 điểm)", [
                "Tính đúng tổng doanh thu: 2024 đạt 430,0 tỷ -> 2025 đạt 464,0 tỷ (+7,9% YoY); TP.HCM tăng từ 232,0 lên 251,0 tỷ (+8,2%); Hà Nội tăng từ 198,0 lên 213,0 tỷ (+7,6%) (1.5 điểm).",
                "Tính chuẩn 5 dòng SP (YoY | Biên gộp 2025 | Biên sau MKT 2025): `Sữa thực vật` (+50,0% | 46,9% | 28,9%); `Sữa hữu cơ Organic` (+28,6% | 49,1% | 35,1%); `Sữa tươi 100%` (+6,3% | 36,0% | 28,0%); `Sữa đặc Ông Thọ` (+1,7% | 36,0% | 30,9%); `Sữa chua ăn` (-3,5% | 40,0% | 29,0%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân nhóm chiến lược và sáng tạo phân bổ ngân sách MKT (2.5 điểm)", [
                "Phân loại hợp lý dựa trên số liệu: `Ngôi sao tăng trưởng` (`Sữa hữu cơ Organic`, `Sữa thực vật`); `Bò sữa tạo tiền mặt` (`Sữa đặc Ông Thọ` có biên sau MKT 30,9% với chi phí MKT thấp 5,1%, cùng `Sữa tươi 100%`); `Cần làm mới` (`Sữa chua ăn` suy giảm -3,5% dù tăng chi phí MKT từ 8,5 lên 9,0 tỷ) (1.5 điểm).",
                "Đề xuất tái phân bổ ngân sách MKT sắc bén (giảm chi phí MKT kém hiệu quả ở `Sữa chua ăn` cũ để đầu tư đổi mới hương vị/bao bì và đẩy mạnh `Sữa hữu cơ Organic` có biên sau MKT cao nhất 35,1%) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và tính nhất quán số liệu (1.0 điểm)", [
                "Đạt 650 – 750 từ, lập luận súc tích, số liệu khớp 100% giữa các Pivot Table và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M4", "bt": "BT2", "time": "55 phút",
        "title": "Phân tích hiệu suất cụm cửa hàng và năng suất diện tích bằng Pivot Table tại TH True Milk",
        "context": (
            "Khi mở rộng mạng lưới TH true mart trên toàn quốc, TH True Milk không chỉ đánh giá doanh thu tuyệt đối mà còn "
            "đo lường Doanh thu trên mỗi mét vuông (`Revenue per sqm`) và Chi phí mặt bằng trên Doanh thu (`Rent-to-Sales %`) "
            "theo mô hình cửa hàng (Flagship mặt phố lớn vs Chuẩn khu dân cư vs Kiosk chung cư)."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Phát triển Mạng lưới tại TH True Milk, bạn tiếp nhận dữ liệu quý I/2025 của "
            "12 cửa hàng thuộc 3 mô hình tại Hà Nội và TP.HCM. Bạn cần xây dựng hệ thống Pivot Table kết hợp `Calculated Field` "
            "để tìm ra mô hình cửa hàng mang lại hiệu suất trên mỗi mét vuông và tỷ suất lợi nhuận cửa hàng tốt nhất cho kế hoạch "
            "mở mới 20 điểm bán trong nửa cuối năm 2025."
        ),
        "data_intro": "Bảng dữ liệu vận hành quý I/2025 của 12 cửa hàng TH true mart (đơn vị tiền: triệu VNĐ):",
        "table": """| Ma_CH | Thanh_Pho | Mo_Hinh | Dien_Tich_m2 | Doanh_Thu_Tr | Loi_Nhuan_Gop_Tr | Chi_Phi_Thue_Tr | Chi_Phi_VH_Tr |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| TH-HN1 | Hà Nội | Flagship | 120 | 2160 | 756 | 270 | 240 |
| TH-HN2 | Hà Nội | Khu dân cư | 65 | 1430 | 500.5 | 120 | 165 |
| TH-HN3 | Hà Nội | Khu dân cư | 60 | 1350 | 472.5 | 114 | 155 |
| TH-HN4 | Hà Nội | Kiosk chung cư | 35 | 945 | 340.2 | 66 | 105 |
| TH-HN5 | Hà Nội | Kiosk chung cư | 30 | 840 | 302.4 | 60 | 95 |
| TH-HN6 | Hà Nội | Flagship | 110 | 1870 | 654.5 | 255 | 225 |
| TH-SG1 | TP.HCM | Flagship | 130 | 2470 | 864.5 | 330 | 270 |
| TH-SG2 | TP.HCM | Khu dân cư | 70 | 1610 | 563.5 | 144 | 180 |
| TH-SG3 | TP.HCM | Khu dân cư | 65 | 1520 | 532.0 | 138 | 172 |
| TH-SG4 | TP.HCM | Kiosk chung cư | 35 | 1015 | 365.4 | 75 | 110 |
| TH-SG5 | TP.HCM | Kiosk chung cư | 32 | 928 | 334.1 | 69 | 102 |
| TH-SG6 | TP.HCM | Flagship | 115 | 2070 | 724.5 | 300 | 250 |""",
        "tasks": [
            "Xây dựng Pivot Table 1 (`Rows = Mo_Hinh`) tổng hợp `Ma_CH` (`COUNTA`), `Dien_Tich_m2` (`SUM`), `Doanh_Thu_Tr` (`SUM`) cùng 3 `Calculated Field` (`Custom`): `DT_Tren_m2 = SUM(Doanh_Thu_Tr)/SUM(Dien_Tich_m2)`, `Ty_Le_Thue_DT = SUM(Chi_Phi_Thue_Tr)/SUM(Doanh_Thu_Tr)`, và `Bien_LN_CH = (SUM(Loi_Nhuan_Gop_Tr)-SUM(Chi_Phi_Thue_Tr)-SUM(Chi_Phi_VH_Tr))/SUM(Doanh_Thu_Tr)`.",
            "Xây dựng Pivot Table 2 (2 chiều: `Rows = Mo_Hinh`, `Columns = Thanh_Pho`, `Values = Bien_LN_CH` và `DT_Tren_m2`) để đối chiếu hiệu quả từng mô hình giữa Hà Nội và TP.HCM.",
            "Phân tích nghịch lý giữa quy mô doanh thu (`Flagship` cao nhất) và hiệu suất sinh lời trên diện tích (`Kiosk chung cư` vượt trội về `DT_Tren_m2` và `Bien_LN_CH`).",
            "Sáng tạo phương án phân bổ kế hoạch mở mới 20 cửa hàng trong nửa cuối năm 2025 theo tỷ lệ 3 mô hình và 2 thành phố, kèm lập luận định lượng về tối ưu vốn đầu tư mặt bằng."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Stores`, `02_Pivot_Model_KPI`, `03_Pivot_City_Model`) và 01 báo cáo đề xuất Markdown (650 – 750 từ).\n"
            "- Báo cáo bao gồm công thức 3 `Calculated Field`, bảng so sánh 3 mô hình theo 2 thành phố và kế hoạch mở rộng 20 cửa hàng."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập chính xác 2 Pivot Table và 3 Calculated Field (3.0 điểm)", [
                "Viết chuẩn 3 `Calculated Field` (`DT_Tren_m2`, `Ty_Le_Thue_DT`, `Bien_LN_CH`) chọn `Summarize by: Custom` (2.0 điểm).",
                "Cấu hình đúng Pivot Table 2 chiều so sánh `Mo_Hinh` × `Thanh_Pho` (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả chỉ số hiệu suất 3 mô hình chính xác (3.5 điểm)", [
                "Tính đúng kết quả 3 mô hình: `Kiosk chung cư` (4 CH, DT 3.728tr, 28,2 tr/m2, Thuê/DT 7,2%, Biên LN CH 17,7%); `Khu dân cư` (4 CH, DT 5.910tr, 22,7 tr/m2, Thuê/DT 8,7%, Biên LN CH 14,9%); `Flagship` (4 CH, DT 8.570tr, 18,0 tr/m2, Thuê/DT 13,5%, Biên LN CH 10,0%) (2.5 điểm).",
                "Chỉ đúng chênh lệch giữa 2 thành phố: TP.HCM đạt doanh thu/m2 cao hơn nhưng chịu `Ty_Le_Thue_DT` cao hơn ở nhóm `Flagship` (13,9% tại TP.HCM vs 13,0% tại Hà Nội) (1.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích nghịch lý và sáng tạo phương án mở rộng 20 cửa hàng (2.5 điểm)", [
                "Phân tích sắc bén: `Flagship` tạo doanh số lớn nhất và làm nhiệm vụ nhận diện thương hiệu, nhưng `Kiosk chung cư` tạo hiệu suất vốn và diện tích vượt trội (DT/m2 gấp 1,57 lần và biên LN cao hơn +7,6 điểm % so với `Flagship`) (1.5 điểm).",
                "Đề xuất cơ cấu mở mới 20 cửa hàng hợp lý (ví dụ: 11–12 `Kiosk chung cư`, 6–7 `Khu dân cư`, chỉ 1–2 `Flagship` vị trí chiến lược) có căn cứ số liệu thuyết phục (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày chuẩn mực và nhất quán (1.0 điểm)", [
                "Độ dài 650 – 750 từ, bố cục rõ ràng, nhất quán 100% số liệu (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M4", "bt": "BT3", "time": "60 phút",
        "title": "Phân tích hiệu suất danh mục SKU theo nguyên lý Pareto 80/20 bằng Pivot Table tại Masan Consumer",
        "context": (
            "Masan Consumer quản lý hàng trăm mã sản phẩm (SKU) trải dài từ gia vị, thực phẩm tiện lợi đến đồ uống. "
            "Quản trị tồn kho hiệu quả đòi hỏi nhận diện nhóm SKU nòng cốt (tạo ra ~80% doanh thu) và nhóm SKU đuôi dài "
            "bán chậm có chi phí lưu kho cao để tối ưu hóa sản xuất."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Danh mục (Category Analyst) tại Masan Consumer, bạn nhận bảng dữ liệu bán hàng "
            "quý I/2025 gồm 14 bản ghi giao dịch của 10 mã SKU tại 2 kênh (GT và MT). Bạn cần dựng Pivot Table tổng hợp theo "
            "`Ma_SKU`, sắp xếp giảm dần theo doanh thu, kết hợp cột tính tỷ trọng tích lũy (Cumulative %) để phân nhóm ABC "
            "và sáng tạo chiến lược tối ưu tồn kho cho nhóm C."
        ),
        "data_intro": "Bảng dữ liệu bán hàng quý I/2025 của 10 mã SKU tiêu biểu tại Masan Consumer (đơn vị doanh thu: tỷ VNĐ):",
        "table": """| Ma_GD | Ma_SKU | Ten_SKU | Kenh | Doanh_Thu_Ty | Loi_Nhuan_Gop_Ty | So_Ngay_Ton_Kho |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| G01 | SKU-01 | Nước mắm Nam Ngư 750ml | GT | 38.0 | 15.2 | 18 |
| G02 | SKU-01 | Nước mắm Nam Ngư 750ml | MT | 14.0 | 5.3 | 22 |
| G03 | SKU-02 | Tương ớt Chin-su 500g | GT | 30.0 | 12.6 | 20 |
| G04 | SKU-02 | Tương ớt Chin-su 500g | MT | 12.0 | 4.8 | 24 |
| G05 | SKU-03 | Mì Omachi Xốt Bò Hầm | GT | 28.0 | 9.8 | 19 |
| G06 | SKU-03 | Mì Omachi Xốt Bò Hầm | MT | 10.0 | 3.4 | 21 |
| G07 | SKU-04 | Nước tăng lực Wake-up 247 | GT | 22.0 | 8.4 | 25 |
| G08 | SKU-05 | Mì Kokomi Đại | GT | 16.0 | 5.1 | 28 |
| G09 | SKU-06 | Nước tương Tam Thái Tử | GT | 10.0 | 3.6 | 32 |
| G10 | SKU-07 | Phở Story Bò | MT | 6.0 | 2.1 | 48 |
| G11 | SKU-08 | Tương cà Chin-su 250g | MT | 5.0 | 1.8 | 52 |
| G12 | SKU-09 | Cháo B'fast Thập Cẩm | MT | 4.0 | 1.3 | 65 |
| G13 | SKU-10 | Sốt ướp thịt đặc biệt | MT | 3.0 | 1.1 | 74 |
| G14 | SKU-04 | Nước tăng lực Wake-up 247 | MT | 2.0 | 0.7 | 30 |""",
        "tasks": [
            "Dựng Pivot Table trên Google Sheets với `Rows = Ten_SKU`, `Values` gồm `Doanh_Thu_Ty` (`SUM`), `Doanh_Thu_Ty` (`Show as: % of grand total`), `Loi_Nhuan_Gop_Ty` (`SUM`), `So_Ngay_Ton_Kho` (`AVERAGE`), sắp xếp giảm dần theo `SUM of Doanh_Thu_Ty`.",
            "Bên cạnh Pivot Table, tạo 2 cột phân tích ABC: `Ty_Trong_Tich_Luy` (`=SUM($C$2:C2)`) và `Phan_Nhom_ABC` dùng hàm `IF` (`<= 75%` là Nhóm A; `75% – 92%` là Nhóm B; `> 92%` là Nhóm C).",
            "Dựng Pivot Table phụ theo `Rows = Kenh` để đối chiếu số lượng mã SKU, tổng doanh thu và số ngày tồn kho trung bình giữa kênh `GT` và `MT`, phát hiện nguyên nhân khiến nhóm SKU đuôi dài tập trung nhiều ở kênh `MT`.",
            "Sáng tạo chiến lược quản trị tồn kho và phân phối riêng cho từng nhóm A, B, C (chính sách dự trữ an toàn cho nhóm A, chiến dịch bán kèm hoặc tinh gọn danh mục đối với nhóm C có tồn kho > 60 ngày)."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_SKU`, `02_Pivot_Pareto_ABC`, `03_Pivot_Channel_Inv`) kèm 01 báo cáo Markdown (650 – 750 từ).\n"
            "- Báo cáo bao gồm bảng xếp hạng Pareto 10 SKU, công thức tích lũy & phân loại ABC và chiến lược tối ưu 3 nhóm SKU."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết lập chuẩn Pivot Table Pareto và công thức phân nhóm ABC (3.0 điểm)", [
                "Cấu hình Pivot Table đúng 4 cột `Values` (`SUM`, `% of grand total`, `SUM`, `AVERAGE`) và sắp xếp giảm dần theo doanh thu (1.5 điểm).",
                "Viết chính xác công thức tích lũy `=SUM($C$2:C2)` (khóa đầu vùng `$C$2`) và công thức `IF` phân 3 nhóm A/B/C (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả xếp hạng Pareto và phân nhóm ABC chính xác (3.5 điểm)", [
                "Tổng doanh thu 10 SKU = 200,0 tỷ VNĐ: Top 4 SKU đạt 156,0 tỷ (78,0%): `Nam Ngư 750ml` 52,0 tỷ (26,0%), `Chin-su 500g` 42,0 tỷ (21,0%, lũy kế 47,0%), `Omachi Bò Hầm` 38,0 tỷ (19,0%, lũy kế 66,0%) thuộc Nhóm A; `Wake-up 247` 24,0 tỷ (12,0%, lũy kế 78,0%), `Kokomi Đại` 16,0 tỷ (8,0%, lũy kế 86,0%), `Tam Thái Tử` 10,0 tỷ (5,0%, lũy kế 91,0%) thuộc Nhóm B (2.0 điểm).",
                "Nhóm C gồm 4 SKU (`Phở Story` 6,0 tỷ, `Tương cà` 5,0 tỷ, `Cháo B'fast` 4,0 tỷ, `Sốt ướp thịt` 3,0 tỷ) chỉ chiếm 9,0% tổng doanh thu (18,0 tỷ) nhưng có số ngày tồn kho rất cao từ 48 đến 74 ngày (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích tồn kho theo kênh và sáng tạo giải pháp ABC (2.5 điểm)", [
                "Chỉ rõ cả 4 SKU Nhóm C đều chỉ bán ở kênh `MT` với vòng quay chậm (tồn kho TB 59,8 ngày so với 20,8 ngày của Nhóm A) (1.5 điểm).",
                "Đề xuất giải pháp khác biệt cho 3 nhóm (Nhóm A cam kết độ phủ & không đứt hàng; Nhóm B đẩy khuyến mãi theo mùa; Nhóm C bán combo cùng Nam Ngư/Chin-su hoặc rà soát cắt giảm SKU tồn > 65 ngày) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và tính nhất quán số liệu (1.0 điểm)", [
                "Đạt 650 – 750 từ, số liệu khớp tuyệt đối giữa Pivot Table và báo cáo (1.0 điểm)."
            ])
        ]
    },
    # ===================== M5 (TK - EXCELLENT) =====================
    {
        "level": "M5", "bt": "BT1", "time": "60 phút",
        "title": "Thiết kế hệ thống báo cáo điều hành đa chiều dùng Pivot Table và Slicer tại Vinamilk",
        "context": (
            "Ban Giám đốc Kinh doanh Vinamilk cần một trang báo cáo tổng hợp tương tác trên Google Sheets cho phép "
            "lọc nhanh cùng lúc nhiều bảng Pivot Table theo Khu vực, Kênh bán hoặc Quý mà không cần mở lại cửa sổ "
            "`Pivot table editor` chỉnh sửa từng bảng thủ công trong cuộc họp giao ban."
        ),
        "situation": (
            "Với vai trò Trưởng nhóm Phân tích Dữ liệu Thương mại tại Vinamilk, bạn được giao thiết kế trọn gói Hệ thống "
            "Báo cáo Tổng hợp Điều hành (Interactive Pivot Hub) trên Google Sheets từ bộ dữ liệu bán hàng 6 tháng đầu năm 2025, "
            "tích hợp 3 Pivot Table liên kết, 2 bộ lọc tương tác (`Slicer`) và các chỉ số `Calculated Field` phục vụ họp Ban Giám đốc."
        ),
        "data_intro": "Bảng dữ liệu bán hàng 6 tháng đầu năm 2025 tại Vinamilk (đơn vị tiền: tỷ VNĐ):",
        "table": """| Ma_BG | Quy | Vung | Kenh | Nganh_Hang | Doanh_Thu_Ty | Gia_Von_Ty | Chi_Phi_BH_Ty | Ke_Hoach_DT_Ty |
| :--- | :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| H1-01 | Q1 | Miền Bắc | GT | Sữa tươi | 48.0 | 30.7 | 4.8 | 46.0 |
| H1-02 | Q1 | Miền Bắc | MT | Sữa chua | 26.0 | 15.6 | 3.1 | 28.0 |
| H1-03 | Q1 | Miền Nam | GT | Sữa tươi | 58.0 | 37.1 | 5.8 | 55.0 |
| H1-04 | Q1 | Miền Nam | MT | Sữa bột | 34.0 | 18.0 | 4.1 | 32.0 |
| H1-05 | Q1 | Miền Nam | TMĐT | Sữa thực vật | 16.0 | 8.6 | 2.6 | 15.0 |
| H1-06 | Q1 | Miền Trung | GT | Sữa tươi | 24.0 | 15.4 | 2.6 | 25.0 |
| H1-07 | Q2 | Miền Bắc | GT | Sữa tươi | 52.0 | 33.3 | 5.2 | 50.0 |
| H1-08 | Q2 | Miền Bắc | MT | Sữa chua | 31.0 | 18.6 | 3.7 | 30.0 |
| H1-09 | Q2 | Miền Bắc | TMĐT | Sữa thực vật | 14.0 | 7.6 | 2.4 | 13.0 |
| H1-10 | Q2 | Miền Nam | GT | Sữa tươi | 64.0 | 41.0 | 6.4 | 60.0 |
| H1-11 | Q2 | Miền Nam | MT | Sữa bột | 38.0 | 20.1 | 4.6 | 36.0 |
| H1-12 | Q2 | Miền Nam | TMĐT | Sữa thực vật | 21.0 | 11.3 | 3.4 | 18.0 |
| H1-13 | Q2 | Miền Trung | GT | Sữa tươi | 27.0 | 17.3 | 3.0 | 28.0 |
| H1-14 | Q2 | Miền Trung | MT | Sữa chua | 15.0 | 9.0 | 1.8 | 16.0 |""",
        "tasks": [
            "Thiết kế kiến trúc 3 tab chuẩn (`01_Raw_H1_2025`, `02_Pivot_Engine`, `03_Executive_Pivot_Hub`) trên Google Sheets; trên tab `03_Executive_Pivot_Hub`, bố trí 3 Pivot Table dùng chung dải dữ liệu nguồn `01_Raw_H1_2025!A1:I15`: (1) Hiệu suất theo `Vung` (gồm `SUM` DT, `SUM` KH, `Calculated Field`: `Ty_Le_Dat_KH`, `Bien_LN_Rong_BH`), (2) Ma trận 2 chiều `Nganh_Hang` × `Kenh` (`SUM` DT và `% of grand total`), và (3) So sánh theo `Quy` (`Q1` vs `Q2`).",
            "Chèn 02 `Slicer` (`Data -> Add a slicer`) trên tab `03_Executive_Pivot_Hub` lọc theo `Vung` và `Kenh`, kiểm chứng tính đồng bộ khi chọn lọc đồng thời 1 vùng/kênh làm thay đổi tức thời cả 3 Pivot Table.",
            "Tính toán và tổng hợp đầy đủ bức tranh toàn cảnh 6 tháng đầu năm 2025 (tổng doanh thu, tỷ lệ hoàn thành kế hoạch, biên lợi nhuận sau chi phí bán hàng và tốc độ tăng trưởng Q2 so với Q1) cũng như tình trạng từng vùng.",
            "Soạn thảo Hướng dẫn sử dụng nhanh (Quick User Guide — 4 bước thao tác Slicer cho Ban Giám đốc) và đề xuất 3 quyết định điều hành cho 6 tháng cuối năm 2025 dựa trên kết quả phân tích."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets hoàn chỉnh 3 tab (đã gắn 2 `Slicer` hoạt động đồng bộ) và 01 tài liệu thiết kế hệ thống Markdown (700 – 800 từ).\n"
            "- Tài liệu trình bày rõ kiến trúc 3 tab, công thức `Calculated Field`, bảng kết quả 6 tháng, hướng dẫn Slicer và 3 quyết định điều hành."
        ),
        "rubric": [
            ("Tiêu chí 1: Kiến trúc Pivot Hub và tích hợp Slicer đồng bộ (3.0 điểm)", [
                "Thiết kế gọn gàng 3 tab, 3 Pivot Table đặt không chồng lấn vùng mở rộng và cùng trỏ về `01_Raw_H1_2025!A1:I15` (1.5 điểm).",
                "Gắn đúng 2 `Slicer` (`Vung`, `Kenh`) điều khiển đồng thời toàn bộ 3 Pivot Table kèm `Calculated Field` (`Custom`) chuẩn cú pháp: `Ty_Le_Dat_KH = SUM(Doanh_Thu_Ty)/SUM(Ke_Hoach_DT_Ty)` và `Bien_LN_Rong_BH = (SUM(Doanh_Thu_Ty)-SUM(Gia_Von_Ty)-SUM(Chi_Phi_BH_Ty))/SUM(Doanh_Thu_Ty)` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Số liệu tổng hợp 6 tháng đầu năm chính xác tuyệt đối (3.5 điểm)", [
                "Tổng H1/2025 đạt 468,0 tỷ / kế hoạch 452,0 tỷ (đạt 103,5%), tổng giá vốn 283,6 tỷ, chi phí BH 53,5 tỷ -> Lợi nhuận sau CPBH 130,9 tỷ (Biên 28,0%); Q1 đạt 206,0 tỷ -> Q2 đạt 262,0 tỷ (+27,2% QoQ) (2.0 điểm).",
                "Kết quả từng vùng chính xác: `Miền Nam` 231,0 / 216,0 tỷ (106,9%, biên sau BH 29,4%); `Miền Bắc` 171,0 / 167,0 tỷ (102,4%, biên sau BH 26,9%); `Miền Trung` 66,0 / 69,0 tỷ (95,7%, biên 25,6% — vùng duy nhất hụt kế hoạch) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Tài liệu hướng dẫn Slicer và đề xuất điều hành H2/2025 (2.5 điểm)", [
                "Hướng dẫn thao tác `Slicer` trực quan, dễ dùng cho lãnh đạo không chuyên công cụ dữ liệu (1.0 điểm).",
                "Đưa ra 3 quyết định điều hành sắc nét: tập trung hỗ trợ thương mại vực dậy `Miền Trung` (hụt -3,0 tỷ), nhân rộng mô hình tăng trưởng `Sữa thực vật TMĐT` (+118,8% Q2 vs Q1) và giữ vững `Sữa bột MT` có biên gộp 47,1% (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Cấu trúc tài liệu thiết kế và văn phong (1.0 điểm)", [
                "Đạt 700 – 800 từ, số liệu khớp tuyệt đối, trình bày chuẩn mực doanh nghiệp (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M5", "bt": "BT2", "time": "60 phút",
        "title": "Thiết kế hệ thống phân tích bán hàng đa tầng và theo dõi khách hàng thân thiết bằng Pivot Table tại TH True Milk",
        "context": (
            "Để nâng cao giá trị vòng đời khách hàng trên chuỗi TH true mart và kênh giao sữa tận nhà (TH Home Delivery), "
            "TH True Milk cần một hệ thống Pivot Table tổng hợp đồng thời hiệu suất kênh giao hàng, cơ cấu hạng thẻ thành viên "
            "và tỷ lệ sử dụng mã ưu đãi theo khu vực."
        ),
        "situation": (
            "Đóng vai Trưởng nhóm Phân tích CRM tại TH True Milk, bạn cần thiết kế trọn bộ mô hình Pivot Table 4 góc nhìn "
            "kèm `Slicer` trên Google Sheets từ dữ liệu 14 đơn hàng mẫu quý I/2025 nhằm giúp Giám đốc Thương mại trả lời "
            "cùng lúc 3 câu hỏi: Kênh nào có AOV cao nhất? Hạng thẻ nào sinh lời ròng tốt nhất? Và có hiện tượng lạm dụng mã giảm giá "
            "ở khu vực nào không?"
        ),
        "data_intro": "Bảng dữ liệu giao dịch khách hàng quý I/2025 tại hệ thống TH True Milk (đơn vị tiền: nghìn VNĐ):",
        "table": """| Ma_HD | Khu_Vuc | Kenh | Hang_The | Doanh_Thu_Goc | Giam_Gia_Voucher | Gia_Von |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| C-01 | Hà Nội | Cửa hàng | Kim Cương | 820 | 82 | 492 |
| C-02 | Hà Nội | Home Delivery | Kim Cương | 1150 | 115 | 690 |
| C-03 | Hà Nội | Cửa hàng | Vàng | 540 | 43 | 335 |
| C-04 | Hà Nội | Home Delivery | Vàng | 680 | 68 | 422 |
| C-05 | Hà Nội | Cửa hàng | Tiêu chuẩn | 290 | 15 | 185 |
| C-06 | TP.HCM | Cửa hàng | Kim Cương | 890 | 89 | 534 |
| C-07 | TP.HCM | Home Delivery | Kim Cương | 1240 | 124 | 744 |
| C-08 | TP.HCM | Cửa hàng | Vàng | 580 | 46 | 360 |
| C-09 | TP.HCM | Home Delivery | Vàng | 760 | 91 | 471 |
| C-10 | TP.HCM | Home Delivery | Tiêu chuẩn | 420 | 63 | 269 |
| C-11 | Đà Nẵng | Cửa hàng | Vàng | 460 | 37 | 285 |
| C-12 | Đà Nẵng | Home Delivery | Tiêu chuẩn | 380 | 61 | 243 |
| C-13 | TP.HCM | Cửa hàng | Tiêu chuẩn | 310 | 16 | 198 |
| C-14 | Hà Nội | Home Delivery | Tiêu chuẩn | 400 | 60 | 256 |""",
        "tasks": [
            "Thiết kế cấu trúc 3 tab Google Sheets (`01_Raw_CRM`, `02_Pivot_Analysis`, `03_CRM_Control_Room`) với 3 Pivot Table liên kết + 1 `Slicer` lọc theo `Khu_Vuc`: (1) Theo `Hang_The` tính số đơn (`COUNTA`), DT gốc (`SUM`), `Calculated Field`: `DT_Thuan = SUM(Doanh_Thu_Goc)-SUM(Giam_Gia_Voucher)`, `Ty_Le_Voucher = SUM(Giam_Gia_Voucher)/SUM(Doanh_Thu_Goc)`, `Bien_Rong = (SUM(Doanh_Thu_Goc)-SUM(Giam_Gia_Voucher)-SUM(Gia_Von))/(SUM(Doanh_Thu_Goc)-SUM(Giam_Gia_Voucher))`; (2) 2 chiều `Kenh` × `Hang_The` tính `AOV_Thuan = (SUM(Doanh_Thu_Goc)-SUM(Giam_Gia_Voucher))/COUNTA(Ma_HD)`; (3) Theo `Khu_Vuc` × `Kenh` theo dõi `Ty_Le_Voucher`.",
            "Phát hiện chính xác phân khúc có tỷ lệ dùng voucher bất thường (`>= 15%`) dựa trên Pivot Table 3 và phân tích tác động bào mòn biên lợi nhuận ròng của phân khúc đó.",
            "So sánh hiệu quả toàn diện giữa kênh `Home Delivery` và `Cửa hàng` trên cả 2 tiêu chí: quy mô AOV thuần và tỷ suất biên ròng.",
            "Thiết kế Quy chuẩn Kiểm soát Mã ưu đãi (Voucher Governance Rules) gắn vào hệ thống CRM cho quý II/2025 (quy định trần chiết khấu theo hạng thẻ, ngưỡng đơn tối thiểu trên `Home Delivery` và cơ chế rà soát Pivot Table hàng tuần)."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets 3 tab (có `Slicer` và 4 `Calculated Field` hoạt động chuẩn) kèm 01 đề án thiết kế Markdown (700 – 800 từ).\n"
            "- Đề án trình bày rõ kiến trúc 3 Pivot Table, số liệu đối chứng 3 hạng thẻ & 2 kênh, điểm bất thường voucher và bộ quy chuẩn CRM."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết kế hệ thống Pivot Table CRM và Calculated Field chuẩn mực (3.0 điểm)", [
                "Tổ chức 3 tab khoa học, chèn `Slicer` lọc `Khu_Vuc` điều khiển đồng bộ cả 3 Pivot Table (1.5 điểm).",
                "Viết chính xác 4 `Calculated Field` (`DT_Thuan`, `Ty_Le_Voucher`, `Bien_Rong`, `AOV_Thuan`) chọn `Summarize by: Custom` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Số liệu tổng hợp 3 hạng thẻ, 2 kênh và 3 khu vực chính xác (3.5 điểm)", [
                "Tính đúng kết quả 3 hạng thẻ (tổng DT gốc 8.920 nghìn, Voucher 910 nghìn [10,2%], DT thuần 8.010 nghìn, Biên ròng 31,5%): `Kim Cương` (4 đơn, DT thuần 3.690 nghìn, AOV thuần 922,5 nghìn, Voucher 10,0%, Biên ròng 33,3%); `Vàng` (5 đơn, DT thuần 2.735 nghìn, AOV thuần 547,0 nghìn, Voucher 9,4%, Biên ròng 31,5%); `Tiêu chuẩn` (5 đơn, DT thuần 1.585 nghìn, AOV thuần 317,0 nghìn, Voucher 11,9%, Biên ròng 27,4%) (2.0 điểm).",
                "Phát hiện chuẩn phân khúc voucher bất thường: nhóm `Tiêu chuẩn` trên kênh `Home Delivery` ở cả 3 khu vực đều có tỷ lệ voucher 15,0%–16,1% (`C-10`: 15,0%, `C-12`: 16,1%, `C-14`: 15,0%), kéo biên ròng xuống chỉ còn ~24–25% (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích kênh và thiết kế Quy chuẩn Kiểm soát Voucher (2.5 điểm)", [
                "Chỉ rõ `Home Delivery` tạo AOV thuần cao hơn hẳn `Cửa hàng` (635,4 nghìn vs 508,9 nghìn) nhưng chịu tỷ lệ voucher cao hơn nhiều (11,6% vs 8,4%) (1.0 điểm).",
                "Thiết kế bộ quy chuẩn kiểm soát sắc bén: giới hạn trần voucher hạng `Tiêu chuẩn` tối đa 10% kèm ngưỡng đơn tối thiểu 500 nghìn trên `Home Delivery`, ưu tiên voucher đổi sản phẩm dùng thử thay vì trừ tiền mặt (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Cấu trúc đề án và văn phong chuyên nghiệp (1.0 điểm)", [
                "Đủ 700 – 800 từ, số liệu đồng nhất 100% giữa bảng tính và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M5", "bt": "BT3", "time": "60 phút",
        "title": "Thiết kế hệ thống Pivot Table tổng hợp quản trị kênh phân phối và hiệu quả khuyến mãi tại Masan Consumer",
        "context": (
            "Masan Consumer đầu tư hàng trăm tỷ đồng mỗi năm cho các hoạt động khuyến mãi thương mại (Trade Promotion) "
            "nhằm thúc đẩy doanh số bán ra tại điểm bán. Tuy nhiên, nếu không có hệ thống tổng hợp đa chiều bằng Pivot Table, "
            "Ban Lãnh đạo khó đánh giá được tỷ suất sinh lời trên chi phí khuyến mãi (Promo ROI) theo từng nhóm sản phẩm và vùng địa lý."
        ),
        "situation": (
            "Với vai trò Chuyên gia Phân tích Thương mại tại Masan Consumer, bạn được giao kiến trúc trọn gói 01 file Google Sheets "
            "quản trị hiệu quả Trade Promotion quý I/2025 gồm 3 Pivot Table liên kết `Slicer`, tự động tính `Promo ROI` và `Tỷ lệ chi phí KM/Doanh thu`, "
            "đồng thời xây dựng chuẩn đánh giá xếp hạng chương trình để quyết định duy trì hay dừng triển khai trong quý II."
        ),
        "data_intro": "Bảng dữ liệu kết quả các đợt Trade Promotion quý I/2025 của Masan Consumer (đơn vị tiền: tỷ VNĐ; `DT_Tang_Them_Ty` là doanh thu tăng thêm đo lường so với nền bán chuẩn):",
        "table": """| Ma_Dot | Vung | Nganh_Hang | Loai_KM | Tong_DT_Ty | DT_Tang_Them_Ty | Bien_Gop_Goc | Chi_Phi_KM_Ty |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| TP-01 | Miền Bắc | Gia vị | Tặng kèm sản phẩm | 45.0 | 12.0 | 42% | 3.2 |
| TP-02 | Miền Bắc | Mì ăn liền | Giảm giá trực tiếp | 38.0 | 7.5 | 35% | 3.4 |
| TP-03 | Miền Bắc | Đồ uống | Trưng bày điểm bán | 24.0 | 6.8 | 38% | 1.8 |
| TP-04 | Miền Trung | Gia vị | Tặng kèm sản phẩm | 26.0 | 7.2 | 42% | 1.9 |
| TP-05 | Miền Trung | Mì ăn liền | Giảm giá trực tiếp | 21.0 | 3.6 | 35% | 2.1 |
| TP-06 | Miền Trung | Đồ uống | Trưng bày điểm bán | 15.0 | 4.0 | 38% | 1.1 |
| TP-07 | Miền Nam | Gia vị | Tặng kèm sản phẩm | 56.0 | 16.5 | 42% | 4.0 |
| TP-08 | Miền Nam | Mì ăn liền | Giảm giá trực tiếp | 44.0 | 8.4 | 35% | 3.8 |
| TP-09 | Miền Nam | Đồ uống | Trưng bày điểm bán | 32.0 | 9.6 | 38% | 2.4 |
| TP-10 | Miền Nam | Gia vị | Giảm giá trực tiếp | 30.0 | 5.2 | 42% | 2.7 |
| TP-11 | Miền Bắc | Gia vị | Trưng bày điểm bán | 28.0 | 7.8 | 42% | 2.0 |
| TP-12 | Miền Trung | Đồ uống | Tặng kèm sản phẩm | 17.0 | 4.8 | 38% | 1.3 |""",
        "tasks": [
            "Tạo thêm 1 cột phụ trên bảng dữ liệu sạch: `LN_Gop_Tang_Them_Ty = DT_Tang_Them_Ty * Bien_Gop_Goc` (lợi nhuận gộp tăng thêm do khuyến mãi mang lại), sau đó thiết kế hệ thống 3 Pivot Table trên tab `02_Promo_Pivot_Hub` gắn 2 `Slicer` (`Vung` và `Nganh_Hang`): (1) Theo `Loai_KM` tích hợp 2 `Calculated Field` (`Custom`): `Promo_ROI = (SUM(LN_Gop_Tang_Them_Ty) - SUM(Chi_Phi_KM_Ty)) / SUM(Chi_Phi_KM_Ty)` và `Ty_Le_CP_KM = SUM(Chi_Phi_KM_Ty) / SUM(Tong_DT_Ty)`; (2) 2 chiều `Vung` × `Loai_KM` hiển thị `Promo_ROI`; (3) Theo `Nganh_Hang` hiển thị `Tong_DT_Ty`, `Chi_Phi_KM_Ty` và `Promo_ROI`.",
            "Xác định loại hình khuyến mãi nào đang tạo ra `Promo ROI` dương cao nhất và loại hình nào có `Promo ROI` âm (lỗ khuyến mãi — chi phí bỏ ra lớn hơn lợi nhuận gộp tăng thêm).",
            "Phân tích nguyên nhân thương mại lý giải vì sao `Giảm giá trực tiếp` cho hiệu quả kém nhất ở cả 3 vùng trong khi `Tặng kèm sản phẩm` và `Trưng bày điểm bán` đạt ROI cao.",
            "Thiết kế Bộ Tiêu chuẩn Phê duyệt Khuyến mãi (Trade Promotion Governance Framework) áp dụng từ quý II/2025 quy định ngưỡng `Promo ROI` tối thiểu, cơ chế cắt giảm hình thức lỗ và quy trình nghiệm thu hậu khuyến mãi bằng Pivot Table."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Promo`, `02_Promo_Pivot_Hub`) có đủ 2 `Slicer` & 2 `Calculated Field` và 01 đề án quản trị Markdown (700 – 800 từ).\n"
            "- Đề án bao gồm bảng `Promo ROI` theo 3 loại hình & 3 vùng, phân tích cơ chế thương mại và khung phê duyệt quý II."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết kế cột trung gian, 3 Pivot Table, Calculated Field và Slicer chuẩn xác (3.0 điểm)", [
                "Tính đúng cột `LN_Gop_Tang_Them_Ty = F2*G2` trên bảng dữ liệu và cấu hình 3 Pivot Table dùng chung nguồn dữ liệu + 2 `Slicer` (`Vung`, `Nganh_Hang`) hoạt động đồng bộ (1.5 điểm).",
                "Viết chính xác `Calculated Field` (`Custom`): `Promo_ROI = (SUM(LN_Gop_Tang_Them_Ty)-SUM(Chi_Phi_KM_Ty))/SUM(Chi_Phi_KM_Ty)` và `Ty_Le_CP_KM = SUM(Chi_Phi_KM_Ty)/SUM(Tong_DT_Ty)` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Kết quả tính Promo ROI chính xác tuyệt đối (3.5 điểm)", [
                "Tổng toàn quốc: Tổng DT 376,0 tỷ, DT tăng thêm 93,4 tỷ, LN gộp tăng thêm 36,855 tỷ, CP KM 29,7 tỷ -> `Promo ROI` chung = +24,1%, `Ty_Le_CP_KM` = 7,90% (1.5 điểm).",
                "Kết quả chuẩn theo 3 loại KM: `Tặng kèm sản phẩm` (LN tăng thêm 16,818 tỷ / CP 10,4 tỷ -> ROI +61,7%); `Trưng bày điểm bán` (LN tăng thêm 11,028 tỷ / CP 7,3 tỷ -> ROI +51,1%); `Giảm giá trực tiếp` (LN tăng thêm 9,009 tỷ / CP 12,0 tỷ -> ROI -24,9%, lỗ ở tất cả các đợt từ -19,1% đến -40,0%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích cơ chế thương mại và thiết kế Khung phê duyệt Q2 (2.5 điểm)", [
                "Phân tích sắc nét: `Giảm giá trực tiếp` ăn mòn trực tiếp biên giá và khuyến khích khách cũ tích trữ thay vì mở rộng nhu cầu mới (đặc biệt trên `Mì ăn liền` có biên gốc chỉ 35%), trong khi `Tặng kèm` và `Trưng bày` giúp tăng sản lượng mua thực chất (1.5 điểm).",
                "Xây dựng Khung phê duyệt Q2 cụ thể (ngưỡng duyệt `Promo ROI >= +20%`, chuyển 70% ngân sách `Giảm giá trực tiếp` sang `Tặng kèm`/`Trưng bày`, bắt buộc chạy báo cáo Pivot hậu kiểm trong 7 ngày sau kết thúc đợt) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày tài liệu thiết kế và nhất quán số liệu (1.0 điểm)", [
                "Đạt 700 – 800 từ, số liệu khớp 100% giữa Google Sheets và văn bản đề án (1.0 điểm)."
            ])
        ]
    },
]

def render_md(ex):
    code = f"DA101_S09_BTVN_{ex['level']}_{ex['bt']}"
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
        fname = f"DA101_S09_BTVN_{ex['level']}_{ex['bt']}.md"
        fp = os.path.join(OUT_DIR, fname)
        with open(fp, "w", encoding="utf-8", newline="\n") as f:
            f.write(render_md(ex))
    print(f"Generated {len(EXERCISES)} files in {OUT_DIR}")

if __name__ == "__main__":
    main()
