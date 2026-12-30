# -*- coding: utf-8 -*-
"""Generate 15 BTVN files for DA101 Session 08 - Kiểm tra giữa môn."""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

OUT_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 08 - Kiểm tra giữa môn/BTVN")
SESSION_LABEL = "Session 08 - Kiểm tra giữa môn"

LEVEL_META = {
    "M1": ("Mức 1: Vận dụng cơ bản (VDCB) - EASY", "35 phút"),
    "M2": ("Mức 2: Phân tích (PT) - MEDIUM", "45 phút"),
    "M3": ("Mức 3: Vận dụng nâng cao (VDNC) - FAIR", "50 phút"),
    "M4": ("Mức 4: Sáng tạo (ST) - GOOD", "55 phút"),
    "M5": ("Mức 5: Thiết kế (TK) - EXCELLENT", "60 phút"),
}

EXERCISES = [
    # ===================== M1 (VDCB - EASY) =====================
    {
        "level": "M1", "bt": "BT1", "time": "35 phút",
        "title": "Làm sạch nhật ký bán thuốc và tính doanh thu theo nhóm hàng tại FPT Long Châu",
        "context": (
            "Hệ thống nhà thuốc FPT Long Châu vận hành hơn 1.800 điểm bán trên toàn quốc, cung cấp dược phẩm kê đơn, "
            "thuốc không kê đơn (OTC) và thực phẩm bảo vệ sức khỏe (TPCN). Cuối tuần, bộ phận vận hành khu vực TP.HCM "
            "xuất dữ liệu giao dịch từ phần mềm POS lên Google Sheets để tổng hợp doanh thu và giá trị đơn hàng trung bình (AOV)."
        ),
        "situation": (
            "Trong vai trò Thực tập sinh Phân tích Dữ liệu tại FPT Long Châu, bạn tiếp nhận bảng dữ liệu bán lẻ trích xuất "
            "từ 3 cửa hàng quận Cầu Giấy và quận 3. Tuy nhiên, dữ liệu thô đang gặp lỗi dư khoảng trắng, viết hoa/thường "
            "không đồng nhất ở tên nhóm hàng, bản ghi trùng mã hóa đơn và sai định dạng ngày bán, khiến công thức tổng hợp bị sai lệch."
        ),
        "data_intro": "Bảng dữ liệu giao dịch thô trích xuất trong tuần 2 tháng 03/2025 tại 3 cửa hàng FPT Long Châu:",
        "table": """| Ma_HD | Ngay_Ban | Cua_Hang | Nhom_Hang | So_Luong | Don_Gia_VND | Trang_Thai |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| LC-1001 | 10/03/2025 | LC_Q3_01 | thuốc otc | 2 | 145000 | Hoàn tất |
| LC-1002 | 10/03/2025 | LC_Q3_01 |   TPCN  | 1 | 520000 | Hoàn tất |
| LC-1002 | 10/03/2025 | LC_Q3_01 |   TPCN  | 1 | 520000 | Hoàn tất |
| LC-1003 | 2025-03-11 | LC_CG_02 | Thuốc OTC | 3 | 90000 | Hoàn tất |
| LC-1004 | 11/03/2025 | LC_CG_02 | Dược mỹ phẩm | 1 | 380000 | Hủy đơn |
| LC-1005 | 12/03/2025 | LC_Q3_02 |  thuốc otc | 4 | 120000 | Hoàn tất |
| LC-1006 | 12/03/2025 | LC_Q3_01 | tpcn | 2 | 460000 | Hoàn tất |
| LC-1007 | 13/03/2025 | LC_CG_02 | Dược Mỹ Phẩm | 2 | 410000 | Hoàn tất |
| LC-1008 | 14/03/2025 | LC_Q3_02 | TPCN | 1 | 650000 | Hoàn tất |""",
        "tasks": [
            "Xác định toàn bộ 4 nhóm lỗi dữ liệu có trong bảng trên và mô tả quy trình làm sạch trên Google Sheets (dùng `TRIM`, `PROPER`/`UPPER`, chức năng `Remove Duplicates` và chuẩn hóa ngày `DD/MM/YYYY`).",
            "Tạo cột `Doanh_Thu` (`=So_Luong*Don_Gia_VND`), sau đó áp dụng hàm `SUMIFS` và `COUNTIFS` để tính Tổng doanh thu thực thu, Số hóa đơn hợp lệ (chỉ tính `Trang_Thai = \"Hoàn tất\"`) và Giá trị đơn hàng trung bình (AOV) cho từng nhóm hàng (`Thuốc OTC`, `TPCN`, `Dược mỹ phẩm`).",
            "Viết nhận định ngắn (4–6 câu) chỉ ra nhóm hàng đóng góp doanh thu cao nhất, nhóm hàng có AOV cao nhất và nêu 1 đề xuất trưng bày/tư vấn tại quầy cho quản lý cửa hàng."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (gồm 2 tab: `01_Raw_Data`, `02_Clean_Metrics`) kèm 01 báo cáo ngắn định dạng Markdown (450 – 550 từ).\n"
            "- Nội dung báo cáo gồm: Danh mục lỗi dữ liệu đã xử lý, bảng kết quả chỉ số theo nhóm hàng kèm công thức đã dùng và đoạn nhận định quản trị."
        ),
        "rubric": [
            ("Tiêu chí 1: Nhận diện và làm sạch dữ liệu chính xác (3.5 điểm)", [
                "Phát hiện đúng 4 lỗi: trùng mã `LC-1002`, dư khoảng trắng và lệch hoa/thường ở `Nhom_Hang`, lệch định dạng ngày `2025-03-11` tại `LC-1003` và cần lọc bỏ đơn `Hủy đơn` (`LC-1004`) khi tính thực thu (2.0 điểm).",
                "Áp dụng đúng công thức `=TRIM(...)`, chuẩn hóa tên nhóm hàng đồng nhất và loại đúng 1 dòng trùng lặp còn 8 hóa đơn duy nhất (7 hóa đơn `Hoàn tất`) (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác Metrics kinh doanh bằng hàm điều kiện (4.0 điểm)", [
                "Viết đúng cú pháp `=SUMIFS(G2:G9, D2:D9, \"TPCN\", H2:H9, \"Hoàn tất\")` và `=COUNTIFS(D2:D9, \"TPCN\", H2:H9, \"Hoàn tất\")` cho đủ 3 nhóm hàng (2.5 điểm).",
                "Tính đúng kết quả: Tổng doanh thu thực thu 3.950.000 VNĐ (`TPCN`: 2.090.000 VNĐ / 3 đơn / AOV 696.667 VNĐ; `Thuốc OTC`: 1.040.000 VNĐ / 3 đơn / AOV 346.667 VNĐ; `Dược mỹ phẩm`: 820.000 VNĐ / 1 đơn / AOV 820.000 VNĐ) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Nhận định quản trị và trình bày chuẩn mực (2.5 điểm)", [
                "Chỉ đúng `TPCN` dẫn đầu doanh thu (52,9% tổng thực thu) và `Dược mỹ phẩm` có AOV cao nhất nhưng số đơn còn thấp, đưa ra 1 gợi ý tư vấn bán kèm hợp lý (1.5 điểm).",
                "Báo cáo đủ dung lượng 450 – 550 từ, trình bày mạch lạc, không lỗi chính tả, tuân thủ văn phong học thuật (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M1", "bt": "BT2", "time": "35 phút",
        "title": "Chuẩn hóa dữ liệu đơn hàng giao nhanh và tính chỉ số bán hàng tại Pharmacity",
        "context": (
            "Pharmacity phát triển mạnh kênh đặt hàng trực tuyến qua ứng dụng di động và dịch vụ giao thuốc nhanh trong 2 giờ "
            "tại Hà Nội và TP.HCM. Mỗi tuần, đội ngũ vận hành e-Commerce cần rà soát số liệu đơn giao nhanh để kiểm tra tỷ lệ "
            "giao thành công và giá trị trung bình giỏ hàng."
        ),
        "situation": (
            "Với vai trò Nhân viên Hỗ trợ Phân tích Dữ liệu tại Pharmacity, bạn nhận được bảng xuất đơn hàng giao nhanh trong "
            "3 ngày đầu tháng 04/2025. File dữ liệu xuất hiện tình trạng ghi lẫn đơn vị tiền tệ (`đ`, dấu chấm/phẩy không thống nhất), "
            "tên thành phố viết tắt lẫn lộn (`HCM`, `TP.HCM`, `hcm `) và có đơn hàng bị trùng lặp mã."
        ),
        "data_intro": "Bảng dữ liệu đơn hàng giao nhanh 2 giờ trích xuất tại Pharmacity (01–03/04/2025):",
        "table": """| Ma_Don | Ngay_Dat | Thanh_Pho | Kenh_Dat | Gia_Tri_Don | Phi_Ship_VND | Trang_Thai |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| PMC-201 | 01/04/2025 | TP.HCM | App | 320000 | 18000 | Thành công |
| PMC-202 | 01/04/2025 | hcm  | Website | 450.000đ | 20000 | Thành công |
| PMC-203 | 01/04/2025 | Hà Nội | App | 280000 | 15000 | Thành công |
| PMC-204 | 02/04/2025 | HN | App | 510,000 | 15000 | Hoàn hủy |
| PMC-205 | 02/04/2025 | TP.HCM | Website | 610000 | 20000 | Thành công |
| PMC-205 | 02/04/2025 | TP.HCM | Website | 610000 | 20000 | Thành công |
| PMC-206 | 03/04/2025 | hà nội | App | 390000 | 15000 | Thành công |
| PMC-207 | 03/04/2025 | HCM | App | 240000 | 18000 | Thành công |
| PMC-208 | 03/04/2025 | Hà Nội | Website | 530000 | 15000 | Thành công |""",
        "tasks": [
            "Liệt kê các lỗi chất lượng dữ liệu trong bảng trên và thực hiện làm sạch trên Google Sheets: loại trùng mã `PMC-205`, chuẩn hóa `Thanh_Pho` về đúng 2 giá trị (`TP.HCM`, `Hà Nội`) bằng `TRIM`/`IF` hoặc Find & Replace, và chuyển `Gia_Tri_Don` về dạng số nguyên chuẩn bằng `VALUE`/`SUBSTITUTE`.",
            "Sử dụng `SUMIFS`, `COUNTIFS` và `AVERAGEIFS` tính Tổng doanh thu thực thu, Số đơn thành công, Tỷ lệ giao thành công (`Số đơn thành công / Tổng số đơn duy nhất`) và Giá trị đơn trung bình (AOV) theo từng thành phố (`TP.HCM` và `Hà Nội`).",
            "Viết nhận xét ngắn gọn so sánh hiệu suất kênh giao nhanh giữa hai thành phố và đề xuất 1 cải tiến quy trình nhập liệu trên hệ thống đặt hàng."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (2 tab: `01_Raw_Data`, `02_Clean_Summary`) và 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo thể hiện rõ bước làm sạch, công thức tính toán từng chỉ số và nhận xét vận hành thực tế."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch và chuẩn hóa kiểu dữ liệu số (3.5 điểm)", [
                "Xử lý chính xác giá trị chuỗi `450.000đ` và `510,000` về định dạng số bằng `=VALUE(SUBSTITUTE(SUBSTITUTE(E3,\".\",\"\"),\"đ\",\"\"))` hoặc thao tác tương đương (1.5 điểm).",
                "Loại đúng 1 dòng trùng lặp `PMC-205` (còn 8 đơn duy nhất) và chuẩn hóa hoàn chỉnh cột `Thanh_Pho` thành `TP.HCM` và `Hà Nội` (2.0 điểm)."
            ]),
            ("Tiêu chí 2: Áp dụng đúng công thức Metrics điều kiện (4.0 điểm)", [
                "Viết chuẩn hàm `=SUMIFS(...)`, `=COUNTIFS(...)` và `=AVERAGEIFS(...)` có ràng buộc `Trang_Thai = \"Thành công\"` (2.5 điểm).",
                "Tính đúng kết quả: `TP.HCM` đạt 1.620.000 VNĐ (4 đơn thành công, tỷ lệ thành công 100%, AOV 405.000 VNĐ); `Hà Nội` đạt 1.200.000 VNĐ (3/4 đơn thành công, tỷ lệ 75%, AOV 400.000 VNĐ) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Nhận định so sánh và chuẩn mực trình bày (2.5 điểm)", [
                "So sánh đúng quy mô doanh thu và tỷ lệ hoàn hủy giữa 2 thị trường, đề xuất giải pháp khóa danh mục tỉnh/thành bằng Data Validation (1.5 điểm).",
                "Báo cáo rõ ràng, đúng dung lượng 450 – 550 từ, không mắc lỗi thuật ngữ và chính tả (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M1", "bt": "BT3", "time": "40 phút",
        "title": "Kiểm tra tồn kho và tính doanh thu nhóm sản phẩm thiết yếu tại Nhà thuốc An Khang",
        "context": (
            "Nhà thuốc An Khang (thuộc Tập đoàn Thế Giới Di Động - MWG) tập trung tối ưu hóa hiệu quả kinh doanh trên từng "
            "mét vuông cửa hàng thông qua kiểm soát chặt danh mục thuốc thiết yếu và sản phẩm chăm sóc cá nhân. Quản lý khu vực "
            "cần nắm nhanh doanh số theo ca làm việc và trạng thái tồn kho an toàn."
        ),
        "situation": (
            "Bạn là Cộng tác viên Dữ liệu tại văn phòng khu vực Nhà thuốc An Khang. Bảng theo dõi bán hàng ngày 15/03/2025 "
            "từ 2 cửa hàng tại Bình Dương bị ghi lỗi khoảng trắng thừa ở tên ca làm việc, có dòng thiếu đơn giá bán và xuất hiện "
            "mã SKU ghi thường/hoa lẫn lộn khiến hàm `SUMIFS` trả về 0."
        ),
        "data_intro": "Bảng dữ liệu bán hàng ngày 15/03/2025 tại cụm cửa hàng Nhà thuốc An Khang (Bình Dương):",
        "table": """| Ma_GD | Ca_Lam_Viec | Ma_SKU | Danh_Muc | So_Luong | Don_Gia_VND | Gia_Von_VND |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| AK-501 | Ca Sáng | sku-01 | Vitamin | 5 | 110000 | 72000 |
| AK-502 |  Ca sáng  | SKU-02 | Khẩu trang & Y tế | 10 | 45000 | 28000 |
| AK-503 | Ca Chiều | SKU-01 | Vitamin | 4 | 110000 | 72000 |
| AK-504 | Ca Chiều | SKU-03 | Thuốc cảm cúm | 6 |  | 40000 |
| AK-505 | Ca Tối | sku-02 | Khẩu trang & Y tế | 8 | 45000 | 28000 |
| AK-506 | Ca sáng | SKU-03 | Thuốc cảm cúm | 5 | 65000 | 40000 |
| AK-507 | Ca Tối | SKU-01 | Vitamin | 3 | 110000 | 72000 |
| AK-508 | Ca Chiều | SKU-02 | Khẩu trang & Y tế | 7 | 45000 | 28000 |""",
        "tasks": [
            "Nhận diện các lỗi dữ liệu trong bảng (`Ca_Lam_Viec`, `Ma_SKU`, ô trống `Don_Gia_VND` ở `AK-504`), giải thích cách xử lý hợp lý cho ô trống dựa trên đơn giá cùng `SKU-03` ở dòng `AK-506` (65.000 VNĐ) và áp dụng `TRIM`, `PROPER`, `UPPER` để chuẩn hóa toàn bảng.",
            "Tạo cột `Doanh_Thu` (`=So_Luong*Don_Gia_VND`) và `Loi_Nhuan_Gop` (`=So_Luong*(Don_Gia_VND-Gia_Von_VND)`), sau đó dùng `SUMIFS` và `COUNTIFS` tính Tổng doanh thu, Tổng lợi nhuận gộp và Tỷ suất biên lợi nhuận gộp (`Loi_Nhuan_Gop / Doanh_Thu`) theo từng ca làm việc (`Ca Sáng`, `Ca Chiều`, `Ca Tối`).",
            "Rút ra nhận định ngắn về khung ca làm việc tạo ra doanh thu và biên lợi nhuận tốt nhất để đề xuất bố trí nhân sự dược sĩ hợp lý."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Data`, `02_Clean_KPI`) kèm 01 báo cáo Markdown (450 – 550 từ).\n"
            "- Báo cáo trình bày rõ quy tắc điền giá trị thiếu có căn cứ, bảng tổng hợp theo ca kèm công thức và nhận xét ngắn."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch và xử lý dữ liệu thiếu đúng nghiệp vụ (3.5 điểm)", [
                "Chuẩn hóa chính xác `Ca_Lam_Viec` bằng `=PROPER(TRIM(B2))` thành 3 ca đồng nhất và `Ma_SKU` bằng `=UPPER(TRIM(C2))` (2.0 điểm).",
                "Xử lý có căn cứ ô trống `Don_Gia_VND` của `AK-504` bằng cách tham chiếu đơn giá chuẩn của `SKU-03` là 65.000 VNĐ (không xóa oan dòng giao dịch hợp lệ) (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác Metrics bằng hàm điều kiện (4.0 điểm)", [
                "Áp dụng đúng `=SUMIFS(...)` cho Doanh thu và Lợi nhuận gộp theo từng ca, tính đúng `Bien_Gop = Loi_Nhuan_Gop / Doanh_Thu` (2.0 điểm).",
                "Kết quả chuẩn xác: `Ca Sáng` doanh thu 1.325.000 VNĐ (lợi nhuận gộp 485.000 VNĐ, biên 36,6%); `Ca Chiều` doanh thu 1.145.000 VNĐ (lợi nhuận gộp 421.000 VNĐ, biên 36,8%); `Ca Tối` doanh thu 690.000 VNĐ (lợi nhuận gộp 250.000 VNĐ, biên 36,2%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Nhận định nhân sự và hình thức trình bày (2.5 điểm)", [
                "Chỉ rõ `Ca Sáng` dẫn đầu doanh thu (41,9% cả ngày) trong khi `Ca Tối` thấp nhất, đề xuất bố trí nhân sự phù hợp lưu lượng khách (1.5 điểm).",
                "Trình bày khoa học, đúng độ dài 450 – 550 từ, đảm bảo văn phong phân tích dữ liệu (1.0 điểm)."
            ])
        ]
    },
    # ===================== M2 (PT - MEDIUM) =====================
    {
        "level": "M2", "bt": "BT1", "time": "45 phút",
        "title": "Tách chuỗi dữ liệu và phân tích hiệu suất kênh bán tại FPT Long Châu",
        "context": (
            "Bên cạnh bán hàng trực tiếp tại quầy thuốc, FPT Long Châu đẩy mạnh đặt thuốc qua Zalo OA, ứng dụng Long Châu "
            "và Hotline tư vấn dược sĩ. Ban Quản trị cần so sánh biên lợi nhuận gộp và tỷ lệ hủy đơn giữa kênh Tại quầy "
            "và kênh Trực tuyến để đánh giá chi phí vận hành giao nhận."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Dữ liệu sơ cấp tại FPT Long Châu, bạn nhận được bảng trích xuất bán hàng "
            "quý I/2025 nhưng cột `Ma_Kenh_ChiNhanh` đang bị gộp chung nhiều thông tin dạng `ONLINE-HN-Q1` và cột "
            "`Chi_Phi_Giao` xuất hiện ký tự `N/A` cho đơn mua tại quầy khiến hàm tính tổng báo lỗi `#VALUE!`."
        ),
        "data_intro": "Bảng dữ liệu bán hàng đa kênh trích xuất tháng 02/2025 tại FPT Long Châu (đơn vị: VNĐ):",
        "table": """| Ma_Don | Ma_Kenh_ChiNhanh | Nhom_SP | Doanh_Thu | Gia_Von | Chi_Phi_Giao | Trang_Thai |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| HD01 | QUAY-HCM-01 | Thuốc kê đơn | 850000 | 646000 | N/A | Hoàn tất |
| HD02 | ONLINE-HCM-01 | TPCN | 1200000 | 780000 | 28000 | Hoàn tất |
| HD03 | ONLINE-HN-02 | TPCN | 960000 | 624000 | 25000 | Hoàn tất |
| HD04 | QUAY-HN-02 | Thuốc OTC | 420000 | 285600 | N/A | Hoàn tất |
| HD05 | ONLINE-HCM-01 | Dược mỹ phẩm | 740000 | 481000 | 30000 | Hủy đơn |
| HD06 | QUAY-HCM-01 | TPCN | 1150000 | 747500 | N/A | Hoàn tất |
| HD07 | ONLINE-HN-02 | Dược mỹ phẩm | 680000 | 442000 | 25000 | Hoàn tất |
| HD08 | ONLINE-HCM-01 | Thuốc OTC | 310000 | 210800 | 28000 | Hoàn tất |
| HD09 | QUAY-HN-02 | Thuốc kê đơn | 920000 | 699200 | N/A | Hoàn tất |
| HD10 | ONLINE-HN-02 | TPCN | 880000 | 572000 | 25000 | Hủy đơn |""",
        "tasks": [
            "Dùng hàm `SPLIT(B2, \"-\")` tách cột `Ma_Kenh_ChiNhanh` thành 3 cột độc lập (`Kenh_Ban`, `Khu_Vuc`, `Ma_CH`), đồng thời xử lý giá trị `N/A` ở cột `Chi_Phi_Giao` thành `0` bằng `IF` hoặc `IFERROR(VALUE(...), 0)` để tính `Loi_Nhuan_Rong_Don = Doanh_Thu - Gia_Von - Chi_Phi_Giao`.",
            "Sử dụng `SUMIFS` và `COUNTIFS` xây dựng bảng so sánh giữa 2 kênh (`QUAY` và `ONLINE`) với 5 chỉ số: Số đơn hoàn tất, Tỷ lệ hủy đơn (%), Doanh thu thực thu, Biên lợi nhuận gộp (%) và Biên đóng góp sau phí giao hàng (%).",
            "Phân tích nguyên nhân khiến kênh `ONLINE` dù có tỷ trọng TPCN cao nhưng hiệu quả ròng lại chịu áp lực từ phí giao hàng và tỷ lệ hủy đơn, từ đó đề xuất 2 giải pháp vận hành cụ thể."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw`, `02_Clean_Split`, `03_Channel_Metrics`) kèm 01 báo cáo phân tích Markdown (500 – 600 từ).\n"
            "- Báo cáo gồm: Mô tả công thức tách chuỗi và xử lý `N/A`, bảng đối chiếu 5 chỉ số giữa 2 kênh và phần phân tích nguyên nhân – kiến nghị."
        ),
        "rubric": [
            ("Tiêu chí 1: Tách chuỗi và xử lý lỗi kiểu dữ liệu nâng cao (3.0 điểm)", [
                "Tách chính xác `Ma_Kenh_ChiNhanh` bằng `=SPLIT(B2, \"-\")` thành 3 cột rõ ràng không ghi đè dữ liệu kế bên (1.5 điểm).",
                "Chuyển đổi chuẩn xác `N/A` sang `0` bằng `=IF(F2=\"N/A\", 0, VALUE(F2))` hoặc `=IFERROR(VALUE(F2), 0)` đảm bảo không phát sinh lỗi `#VALUE!` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác 5 chỉ số so sánh theo kênh (4.0 điểm)", [
                "Viết đúng các công thức `SUMIFS`, `COUNTIFS` lọc đồng thời theo `Kenh_Ban` và `Trang_Thai = \"Hoàn tất\"` (2.0 điểm).",
                "Tính đúng các giá trị cốt lõi: `QUAY` có 4/4 đơn hoàn tất (hủy 0%), doanh thu 3.340.000 VNĐ, biên gộp 28,8%, biên sau ship 28,8%; `ONLINE` có 4/6 đơn hoàn tất (hủy 33,3%), doanh thu 3.150.000 VNĐ, biên gộp 34,7%, biên sau ship 31,3% (tính chi phí ship 106.000 VNĐ trên đơn hoàn tất) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích đánh đổi và giải pháp thực tiễn (3.0 điểm)", [
                "Phân tích sắc bén nghịch lý: `ONLINE` có biên gộp cao hơn (+5,9 điểm %) nhờ bán nhiều `TPCN`, nhưng tỷ lệ hủy đơn 33,3% và phí giao hàng làm bào mòn 3,4 điểm % biên lợi nhuận (2.0 điểm).",
                "Đề xuất 2 giải pháp khả thi (ngưỡng miễn phí giao hàng tối ưu AOV, xác nhận đơn tự động qua Zalo OA để giảm hủy đơn) và trình bày mạch lạc đúng 500 – 600 từ (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M2", "bt": "BT2", "time": "45 phút",
        "title": "Làm sạch dữ liệu chương trình thành viên và phân tích tỷ lệ mua lặp lại tại Pharmacity",
        "context": (
            "Chương trình khách hàng thân thiết ExtraCare của Pharmacity đóng góp phần lớn doanh thu định kỳ ở nhóm hàng "
            "chăm sóc sức khỏe và sắc đẹp. Bộ phận CRM muốn phân tích sự khác biệt về giá trị giỏ hàng (AOV) và mức sử dụng "
            "ưu đãi giữa khách hàng thành viên và khách vãng lai."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích CRM tại Pharmacity, bạn nhận được bảng giao dịch tuần đầu tháng 04/2025. "
            "Dữ liệu đang gặp lỗi: số điện thoại khách hàng bị thiếu số `0` ở đầu hoặc lẫn dấu cách, cột `Hang_Thanh_Vien` "
            "ghi không thống nhất (`vang`, `Vàng `, `Vang_Extra`, `Khách lẻ`) và có đơn hàng bị nhập âm số tiền chiết khấu."
        ),
        "data_intro": "Bảng dữ liệu giao dịch khách hàng tuần 1 tháng 04/2025 tại cụm nhà thuốc Pharmacity TP.HCM:",
        "table": """| Ma_HD | SDT_Khach | Hang_Thanh_Vien | Doanh_Thu_Goc | Chiet_Khau_VND | Loai_Khach |
| :--- | :--- | :--- | :---: | :---: | :--- |
| P-301 | 0903 112 233 |  Vàng | 640000 | 64000 | Cũ |
| P-302 | 912445566 | Khách lẻ | 210000 | 0 | Mới |
| P-303 | 0903112233 | vang | 520000 | 52000 | Cũ |
| P-304 | 0988 776 655 | Bạc | 380000 | -19000 | Cũ |
| P-305 | 909554433 | khách lẻ | 190000 | 0 | Mới |
| P-306 | 0988776655 |  bạc  | 410000 | 20500 | Cũ |
| P-307 | 0903112233 | Vàng | 710000 | 71000 | Cũ |
| P-308 | 0933 221 100 | Bạc | 350000 | 17500 | Mới |
| P-309 | 0977889900 | Khách lẻ | 240000 | 0 | Mới |
| P-310 | 0908 665 544 | Vàng | 590000 | 59000 | Cũ |""",
        "tasks": [
            "Thực hiện chuẩn hóa cột `SDT_Khach` thành chuỗi 10 chữ số bắt đầu bằng `0` (dùng `SUBSTITUTE` xóa dấu cách kết hợp `IF(LEN(...)=9, \"0\"&..., ...)`), chuẩn hóa `Hang_Thanh_Vien` về 3 nhóm (`Vàng`, `Bạc`, `Khách lẻ`) và dùng hàm `ABS` xử lý giá trị âm `-19000` tại `P-304` trước khi tính `Doanh_Thu_Thuan = Doanh_Thu_Goc - Chiet_Khau_VND`.",
            "Dùng `SUMIFS`, `COUNTIFS` và `AVERAGEIFS` tính cho từng hạng khách hàng: Tổng doanh thu thuần, Số hóa đơn, AOV thuần và Tỷ lệ chiết khấu bình quân (`Tổng chiết khấu / Tổng doanh thu gốc`). Đồng thời dùng `COUNTUNIQUE` xác định số khách hàng thực tế theo `SDT_Khach` sau khi chuẩn hóa.",
            "Phân tích mức độ chênh lệch AOV và tần suất mua sắm giữa hạng `Vàng`, `Bạc` và `Khách lẻ`, từ đó chỉ ra ý nghĩa kinh doanh của việc nâng hạng khách từ `Bạc` lên `Vàng`."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_CRM`, `02_Clean_CRM`, `03_Loyalty_Metrics`) và 01 báo cáo phân tích Markdown (500 – 600 từ).\n"
            "- Báo cáo bao gồm: Quy tắc làm sạch số điện thoại và số liệu âm, bảng kết quả theo hạng thành viên và phân tích chiến lược CRM."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch định danh khách hàng và lỗi dấu âm (3.5 điểm)", [
                "Chuẩn hóa đúng `SDT_Khach` bằng `=IF(LEN(SUBSTITUTE(B2,\" \",\"\"))=9, \"0\"&SUBSTITUTE(B2,\" \",\"\"), SUBSTITUTE(B2,\" \",\"\"))` giúp gộp chính xác khách hàng `0903112233` (3 đơn) và `0988776655` (2 đơn), tổng còn 7 khách hàng duy nhất (2.0 điểm).",
                "Chuẩn hóa `Hang_Thanh_Vien` bằng `=PROPER(TRIM(C2))` và xử lý `-19000` bằng `=ABS(E5)` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác bộ chỉ số CRM (4.0 điểm)", [
                "Dùng đúng `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` và `COUNTUNIQUE` trên dữ liệu đã làm sạch (2.0 điểm).",
                "Tính đúng số liệu: `Vàng` (4 đơn, doanh thu thuần 2.214.000 VNĐ, AOV thuần 553.500 VNĐ, chiết khấu 10,0%); `Bạc` (3 đơn, doanh thu thuần 1.083.000 VNĐ, AOV thuần 361.000 VNĐ, chiết khấu 5,0%); `Khách lẻ` (3 đơn, doanh thu thuần 640.000 VNĐ, AOV thuần 213.333 VNĐ, chiết khấu 0%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích chiều sâu hành vi khách hàng và trình bày (2.5 điểm)", [
                "Chỉ rõ dù chịu chiết khấu 10%, AOV thuần của hạng `Vàng` vẫn gấp 2,59 lần `Khách lẻ` và có tần suất lặp lại cao (3 đơn từ cùng 1 khách hàng `0903112233`) (1.5 điểm).",
                "Trình bày khoa học, đủ 500 – 600 từ, văn phong trung tính học thuật (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M2", "bt": "BT3", "time": "45 phút",
        "title": "Chuẩn hóa báo cáo chi phí quảng cáo và đánh giá ROAS tại Nhà thuốc An Khang",
        "context": (
            "Nhằm tăng nhận diện thương hiệu tại các quận mới mở cửa hàng, Nhà thuốc An Khang triển khai các chiến dịch "
            "quảng cáo số trên Facebook Ads, Google Search và TikTok Ads. Phòng Marketing cần đối soát hiệu quả chi tiêu "
            "quảng cáo so với doanh thu đơn hàng phát sinh."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Hiệu suất Marketing tại Nhà thuốc An Khang, bạn được bàn giao bảng theo dõi "
            "chiến dịch tháng 03/2025. Tuy nhiên, mã chiến dịch đang gộp nền tảng và khu vực (`FB_HCM_T3`), cột ngân sách "
            "bị nhập lẫn chữ `tr` (triệu đồng) và VNĐ, đồng thời có một chiến dịch chưa phát sinh đơn hàng khiến công thức "
            "tính CAC (Chi phí thu hút 1 đơn hàng) phát sinh lỗi `#DIV/0!`."
        ),
        "data_intro": "Bảng dữ liệu chiến dịch quảng cáo số tháng 03/2025 của Nhà thuốc An Khang:",
        "table": """| Ma_Chien_Dich | NenTang_KhuVuc | Chi_Phi_Quang_Cao | Luot_Click | So_Don_Hang | Doanh_Thu_VND |
| :--- | :--- | :--- | :---: | :---: | :---: |
| CMP-01 | FB_HCM | 12000000 | 4800 | 160 | 54400000 |
| CMP-02 | GG_HCM | 15tr | 3200 | 210 | 88200000 |
| CMP-03 | TT_HCM | 10000000 | 6500 | 80 | 22400000 |
| CMP-04 | FB_HN | 11000000 | 4400 | 140 | 46200000 |
| CMP-05 | GG_HN | 14tr | 2900 | 195 | 79950000 |
| CMP-06 | TT_HN | 8000000 | 5100 | 0 | 0 |
| CMP-07 | FB_DN | 6000000 | 2600 | 75 | 24000000 |
| CMP-08 | GG_DN | 7000000 | 1650 | 95 | 37050000 |""",
        "tasks": [
            "Tách cột `NenTang_KhuVuc` bằng `SPLIT(B2, \"_\")` thành `Nen_Tang` và `Khu_Vuc`; chuẩn hóa cột `Chi_Phi_Quang_Cao` về đơn vị VNĐ (xử lý `15tr`, `14tr` bằng `IF`/`REGEXMATCH`/`SUBSTITUTE` nhân `1000000`) và dùng `IFERROR` tính các cột chỉ số từng dòng: `CPC = Chi_Phi / Luot_Click`, `CVR = So_Don_Hang / Luot_Click`, `CAC = Chi_Phi / So_Don_Hang` và `ROAS = Doanh_Thu / Chi_Phi`.",
            "Áp dụng `SUMIFS` tổng hợp theo từng `Nen_Tang` (`FB`, `GG`, `TT`): Tổng chi phí quảng cáo, Tổng doanh thu, Tổng số đơn hàng, từ đó tính ROAS tổng hợp (`Tổng doanh thu / Tổng chi phí`) và CAC bình quân của từng nền tảng.",
            "Phân tích hiệu quả tương đối giữa Google Search (`GG`), Facebook (`FB`) và TikTok (`TT`), chỉ ra rủi ro tại `CMP-06` và đề xuất phương án tái phân bổ ngân sách cho tháng 04/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (tab `01_Raw_Ads`, `02_Clean_Ads`, `03_Channel_ROAS`) kèm 01 báo cáo phân tích Markdown (500 – 600 từ).\n"
            "- Báo cáo trình bày rõ cách chuẩn hóa đơn vị tiền tệ, bảng so sánh KPI theo nền tảng và kiến nghị tối ưu ngân sách."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch chuỗi, đơn vị tiền tệ và bẫy lỗi chia cho 0 (3.5 điểm)", [
                "Tách đúng `Nen_Tang` và `Khu_Vuc` bằng `=SPLIT(B2, \"_\")` (1.0 điểm).",
                "Quy đổi chuẩn `15tr` -> `15000000` và `14tr` -> `14000000` bằng công thức (ví dụ `=IF(ISNUMBER(SEARCH(\"tr\",C2)), VALUE(SUBSTITUTE(C2,\"tr\",\"\"))*1000000, VALUE(C2))`) (1.5 điểm).",
                "Áp dụng `=IFERROR(Chi_Phi/So_Don_Hang, \"Chưa có đơn\")` hoặc `0` cho `CMP-06` để triệt tiêu lỗi `#DIV/0!` (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác ROAS và CAC tổng hợp bằng SUMIFS (4.0 điểm)", [
                "Tính ROAS tổng hợp bằng tỷ số `=SUMIFS(Doanh_Thu)/SUMIFS(Chi_Phi)` (không lấy trung bình cộng đơn giản của cột ROAS từng dòng) (2.0 điểm).",
                "Kết quả chuẩn: `GG` (Chi phí 36 triệu, Doanh thu 205,2 triệu, ROAS 5,70x, CAC 72.000 VNĐ); `FB` (Chi phí 29 triệu, Doanh thu 124,6 triệu, ROAS 4,30x, CAC 77.333 VNĐ); `TT` (Chi phí 18 triệu, Doanh thu 22,4 triệu, ROAS 1,24x, CAC 225.000 VNĐ) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích hiệu quả kênh và khuyến nghị hành động (2.5 điểm)", [
                "Chỉ đúng `GG` đạt hiệu suất chuyển đổi và ROAS cao nhất nhờ đúng ý định tìm mua thuốc, trong khi `TT` có CPC rẻ nhưng CVR thấp và `CMP-06` chi 8 triệu nhưng 0 đơn hàng (1.5 điểm).",
                "Đề xuất tạm dừng/kiểm tra lại phễu đích của `TT_HN` và chuyển dịch ngân sách sang `GG` & nhóm sản phẩm phù hợp, trình bày đúng 500 – 600 từ (1.0 điểm)."
            ])
        ]
    },
    # ===================== M3 (VDNC - FAIR) =====================
    {
        "level": "M3", "bt": "BT1", "time": "50 phút",
        "title": "Xử lý bộ dữ liệu bán lẻ đa lỗi và đánh giá hiệu suất chi nhánh tại FPT Long Châu",
        "context": (
            "Trong kỳ đánh giá giữa quý II/2025, FPT Long Châu tiến hành rà soát hiệu suất của cụm 3 nhà thuốc trọng điểm "
            "tại miền Trung nhằm quyết định mức thưởng KPI cho dược sĩ trưởng và điều chỉnh danh mục dự trữ hàng hóa."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Dữ liệu vận hành tại FPT Long Châu, bạn nhận được file nhật ký bán hàng tổng hợp "
            "từ 3 cửa hàng (`LC_DN01`, `LC_DN02`, `LC_HUE01`). Dữ liệu tồn tại đồng thời 5 lỗi nghiêm trọng: bản ghi trùng lặp, "
            "định dạng ngày không đồng nhất (`DD/MM/YYYY` và `YYYY/MM/DD`), tên danh mục viết lệch, 01 giá trị ngoại lai do nhập "
            "thừa số `0` ở số lượng (`100` hộp thay vì `10` hộp theo hóa đơn đối soát thực tế) và 01 ô giá vốn bị trống."
        ),
        "data_intro": "Bảng dữ liệu bán hàng thô cụm miền Trung tháng 04/2025 tại FPT Long Châu (đơn giá thực tế của hộp Vitamin C mã VIT-C là 180.000 VNĐ, giá vốn chuẩn 115.000 VNĐ/hộp):",
        "table": """| Ma_HD | Ngay_Ban | Chi_Nhanh | Danh_Muc | So_Luong | Don_Gia_VND | Gia_Von_DonVi | Trang_Thai |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| MT-01 | 02/04/2025 | LC_DN01 |  tpcn | 6 | 420000 | 260000 | Hoàn tất |
| MT-02 | 2025/04/02 | LC_DN01 | Thuốc OTC | 100 | 180000 | 115000 | Hoàn tất |
| MT-03 | 03/04/2025 | LC_DN02 | TPCN | 5 | 420000 | 260000 | Hoàn tất |
| MT-03 | 03/04/2025 | LC_DN02 | TPCN | 5 | 420000 | 260000 | Hoàn tất |
| MT-04 | 04/04/2025 | LC_HUE01 | Dược mỹ phẩm | 4 | 550000 | 350000 | Hoàn tất |
| MT-05 | 05/04/2025 | LC_DN02 | Thuốc otc | 12 | 180000 |  | Hoàn tất |
| MT-06 | 05/04/2025 | LC_DN01 | Dược mỹ phẩm | 3 | 550000 | 350000 | Hủy đơn |
| MT-07 | 2025/04/06 | LC_HUE01 | TPCN | 7 | 420000 | 260000 | Hoàn tất |
| MT-08 | 07/04/2025 | LC_DN02 | Dược mỹ phẩm | 5 | 550000 | 350000 | Hoàn tất |
| MT-09 | 08/04/2025 | LC_HUE01 | Thuốc OTC | 8 | 180000 | 115000 | Hoàn tất |
| MT-10 | 09/04/2025 | LC_DN01 | TPCN | 4 | 420000 | 260000 | Hoàn tất |""",
        "tasks": [
            "Lập nhật ký kiểm toán dữ liệu (Data Cleaning Log) ghi nhận đầy đủ 5 nhóm lỗi (trùng `MT-03`, sai định dạng ngày `MT-02`/`MT-07`, chuẩn hóa `Danh_Muc`, điền giá vốn thiếu ở `MT-05` = 115.000 VNĐ, điều chỉnh ngoại lai `MT-02` từ 100 về 10 hộp) và giải thích mức độ sai lệch doanh thu nếu không xử lý ngoại lai `MT-02`.",
            "Xây dựng bảng tổng hợp Metrics đa điều kiện trên Google Sheets sử dụng `SUMIFS` và `COUNTIFS` theo ma trận 3 Chi nhánh × 3 Danh mục, tính Doanh thu thuần, Lợi nhuận gộp và Biên lợi nhuận gộp (%) cho từng chi nhánh (chỉ tính `Hoàn tất`).",
            "Xếp hạng hiệu suất 3 chi nhánh (`LC_DN01`, `LC_DN02`, `LC_HUE01`) theo 3 tiêu chí: Tổng doanh thu thực thu, Tổng lợi nhuận gộp và Tỷ lệ hủy đơn, phân tích sự khác biệt cơ cấu sản phẩm tạo nên kết quả chênh lệch.",
            "Đề xuất 3 hành động quản trị cụ thể cho cụm miền Trung (1 hành động kiểm soát nhập liệu tại `LC_DN01`, 1 hành động tăng trưởng danh mục lợi nhuận cao, 1 chỉ tiêu kiểm soát hủy đơn)."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_Data`, `02_Clean_Data`, `03_Branch_KPI`) kèm 01 báo cáo phân tích Markdown (600 – 700 từ).\n"
            "- Báo cáo bao gồm: Nhật ký kiểm toán 5 lỗi, bảng so sánh trước/sau xử lý ngoại lai, ma trận KPI chi nhánh và 3 khuyến nghị hành động."
        ),
        "rubric": [
            ("Tiêu chí 1: Kiểm toán và làm sạch toàn diện 5 nhóm lỗi (3.0 điểm)", [
                "Xử lý chuẩn xác đủ 5 lỗi (xóa trùng `MT-03`, chuẩn hóa ngày, chuẩn hóa danh mục `TPCN`/`Thuốc OTC`/`Dược mỹ phẩm`, điền giá vốn `MT-05` = 115.000 VNĐ, sửa `MT-02` từ 100 thành 10) (2.0 điểm).",
                "Định lượng đúng mức sai lệch nếu bỏ sót lỗi ngoại lai `MT-02`: doanh thu bị thổi phồng thêm 16.200.000 VNĐ (90 hộp × 180.000 VNĐ), làm méo hoàn toàn xếp hạng chi nhánh (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Xây dựng ma trận KPI đa điều kiện bằng SUMIFS/COUNTIFS (3.5 điểm)", [
                "Áp dụng đúng công thức `SUMIFS` với 3 điều kiện đồng thời (`Chi_Nhanh`, `Danh_Muc`, `Trang_Thai=\"Hoàn tất\"`) và khóa địa chỉ tuyệt đối `$` hợp lý (1.5 điểm).",
                "Tính chính xác kết quả thực thu: `LC_DN01` doanh thu 6.000.000 VNĐ (lợi nhuận gộp 2.250.000 VNĐ, biên 37,5%, hủy 1/4 đơn = 25%); `LC_DN02` doanh thu 7.010.000 VNĐ (lợi nhuận gộp 2.580.000 VNĐ, biên 36,8%, hủy 0%); `LC_HUE01` doanh thu 6.580.000 VNĐ (lợi nhuận gộp 2.440.000 VNĐ, biên 37,1%, hủy 0%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích cơ cấu và đề xuất quản trị thực tiễn (2.5 điểm)", [
                "Chỉ rõ `LC_DN02` dẫn đầu cả doanh thu và lợi nhuận gộp nhờ bán cân bằng cả 3 nhóm hàng và không có đơn hủy, trong khi `LC_DN01` mất 1.650.000 VNĐ doanh thu Dược mỹ phẩm do hủy đơn (1.5 điểm).",
                "Đưa ra đủ 3 hành động khả thi, có gắn quy tắc Data Validation giới hạn số lượng bán lẻ bất thường (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Cấu trúc báo cáo và văn phong (1.0 điểm)", [
                "Trình bày mạch lạc, đủ 600 – 700 từ, số liệu nhất quán giữa Google Sheets và báo cáo Markdown (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M3", "bt": "BT2", "time": "50 phút",
        "title": "Làm sạch dữ liệu tồn kho cận date và đánh giá rủi ro hao hụt tại Pharmacity",
        "context": (
            "Đặc thù ngành bán lẻ dược phẩm là kiểm soát hạn sử dụng (Expiry Date) của từng lô hàng. Nếu hàng cận date "
            "(còn dưới 90 ngày tính từ ngày kiểm kê) không được đẩy bán kịp thời bằng chương trình giảm giá, doanh nghiệp "
            "sẽ phải trích lập hủy hàng, trực tiếp làm giảm lợi nhuận hoạt động."
        ),
        "situation": (
            "Trong vai trò Chuyên viên Phân tích Chuỗi cung ứng tại Pharmacity, bạn nhận bảng tồn kho kiểm kê ngày 01/04/2025 "
            "từ kho vùng Đông Nam Bộ. Bảng dữ liệu đang bị trộn định dạng ngày hết hạn (`YYYY-MM-DD`, `DD/MM/YYYY`), mã kho "
            "và nhóm sản phẩm bị ghép chuỗi (`KHO_BD|TPCN`), có lô bị lặp dòng và có lô ghi sai số lượng tồn âm do lỗi đồng bộ POS."
        ),
        "data_intro": "Bảng dữ liệu kiểm kê tồn kho ngày 01/04/2025 (Ngày tham chiếu kiểm kê: `01/04/2025`, giá trị tồn tính theo Giá vốn):",
        "table": """| Ma_Lo | Kho_NhomHang | Ten_San_Pham | Han_Su_Dung | Ton_Kho_Hop | Gia_Von_VND |
| :--- | :--- | :--- | :--- | :---: | :---: |
| L-801 | KHO_HCM|TPCN | Dầu cá Omega-3 | 15/06/2025 | 120 | 240000 |
| L-802 | KHO_HCM|OTC | Siro ho thảo dược | 2025-05-20 | 200 | 65000 |
| L-803 | KHO_BD|TPCN | Men vi sinh gói | 25/09/2025 | 150 | 180000 |
| L-803 | KHO_BD|TPCN | Men vi sinh gói | 25/09/2025 | 150 | 180000 |
| L-804 | KHO_BD|DMP | Kem chống nắng SPF50 | 10/06/2025 | 90 | 210000 |
| L-805 | KHO_HCM|DMP | Sữa rửa mặt dịu nhẹ | 2025-11-30 | 140 | 130000 |
| L-806 | KHO_DN|OTC | Viên ngậm vitamin C | 28/05/2025 | -35 | 40000 |
| L-807 | KHO_DN|TPCN | Canxi hữu cơ | 20/08/2025 | 110 | 220000 |
| L-808 | KHO_HCM|TPCN | Collagen nước | 05/06/2025 | 80 | 320000 |
| L-809 | KHO_BD|OTC | Dung dịch sát khuẩn | 2025-12-15 | 250 | 35000 |""",
        "tasks": [
            "Tách cột `Kho_NhomHang` bằng `SPLIT(B2, \"|\")`, xóa dòng trùng lặp `L-803`, chuẩn hóa cột `Han_Su_Dung` về định dạng ngày thống nhất và lập quy tắc xử lý dòng tồn kho âm `L-806` (`-35` hộp -> tách riêng vào nhóm `Cần đối soát kiểm kê`, không tính vào tổng giá trị tồn hợp lệ).",
            "Tính cột `So_Ngay_Con_Lai = Han_Su_Dung - DATE(2025,4,1)`, phân loại trạng thái bằng hàm `IF`: `< 90` ngày là `Cận date (Rủi ro cao)`, từ `90` đến `180` ngày là `Theo dõi`, `> 180` ngày là `An toàn`, và tính cột `Gia_Tri_Ton = Ton_Kho_Hop * Gia_Von_VND`.",
            "Sử dụng `SUMIFS` và `COUNTIFS` tổng hợp Tổng giá trị tồn kho hợp lệ, Giá trị tồn `Cận date` và Tỷ trọng giá trị `Cận date` (%) theo từng Kho (`KHO_HCM`, `KHO_BD`, `KHO_DN`) và theo từng Nhóm hàng (`TPCN`, `OTC`, `DMP`).",
            "Đề xuất 3 giải pháp xả tồn cận date có trọng tâm (ưu tiên nhóm hàng và kho chiếm tỷ trọng rủi ro cao nhất) nhằm giảm thiểu tổn thất hủy hàng trong quý II/2025."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_Inventory`, `02_Clean_Expiry`, `03_Risk_Metrics`) và 01 báo cáo Markdown (600 – 700 từ).\n"
            "- Báo cáo bao gồm: Quy tắc làm sạch tồn kho âm & ngày tháng, bảng tỷ trọng cận date theo kho và nhóm hàng, kèm kế hoạch xử lý tồn kho."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch đa lỗi và phân loại hạn sử dụng bằng hàm ngày tháng (3.0 điểm)", [
                "Tách chuỗi bằng `=SPLIT(B2, \"|\")`, xóa trùng `L-803`, chuẩn hóa ngày và cô lập đúng bản ghi lỗi tồn âm `L-806` khỏi tập tính toán hợp lệ (1.5 điểm).",
                "Tính đúng `So_Ngay_Con_Lai` và phân loại chuẩn bằng hàm `=IF(G2<90, \"Cận date\", IF(G2<=180, \"Theo dõi\", \"An toàn\"))`: 4 lô `Cận date` (`L-801`: 75 ngày, `L-802`: 49 ngày, `L-804`: 70 ngày, `L-808`: 65 ngày) (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác Metrics rủi ro tồn kho bằng SUMIFS (3.5 điểm)", [
                "Áp dụng chuẩn công thức `SUMIFS` đa điều kiện cho từng Kho và Nhóm hàng (1.5 điểm).",
                "Tính đúng giá trị tồn hợp lệ tổng cộng 164.450.000 VNĐ, trong đó tổng `Cận date` là 86.300.000 VNĐ (52,5%): `KHO_HCM` chiếm 67.400.000 VNĐ cận date / 85.600.000 VNĐ (78,7%); `KHO_BD` chiếm 18.900.000 VNĐ / 54.650.000 VNĐ (34,6%); `KHO_DN` 0 VNĐ cận date hợp lệ (nhưng cần kiểm kê gấp lô `L-806`) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích trọng tâm rủi ro và giải pháp thực tiễn (2.5 điểm)", [
                "Chỉ đúng `KHO_HCM` và nhóm `TPCN` (`L-801`, `L-808` trị giá 54.400.000 VNĐ) là tâm điểm rủi ro chiếm hơn 63% tổng giá trị cận date (1.5 điểm).",
                "Đề xuất giải pháp sát thực tế: đẩy combo giảm giá 15–25% cho `Omega-3` & `Collagen`, luân chuyển hàng từ `KHO_HCM` sang các điểm bán lưu lượng cao, thiết lập cảnh báo sớm mốc 120 ngày (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Hình thức và tính nhất quán số liệu (1.0 điểm)", [
                "Báo cáo dài 600 – 700 từ, lập luận chặt chẽ, số liệu khớp 100% với bảng tính Google Sheets (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M3", "bt": "BT3", "time": "55 phút",
        "title": "Làm sạch dữ liệu giao dịch và phân tích hiệu suất năng suất nhân sự tại Nhà thuốc An Khang",
        "context": (
            "Để nâng cao doanh thu bình quân mỗi cửa hàng trong giai đoạn tái cấu trúc mạng lưới, Nhà thuốc An Khang áp dụng "
            "chính sách đo lường năng suất bán hàng theo từng dược sĩ tư vấn (Doanh thu/Ca, AOV và Tỷ lệ bán kèm TPCN)."
        ),
        "situation": (
            "Là Chuyên viên Phân tích Vận hành tại Nhà thuốc An Khang, bạn tổng hợp dữ liệu bán hàng tuần 3 tháng 03/2025 "
            "của 4 dược sĩ tại cửa hàng mẫu quận Bình Thạnh. File trích xuất gặp lỗi: tên dược sĩ chứa ký tự ẩn/khoảng trắng "
            "và viết lẫn không dấu (`Nguyen Lan`, `Nguyễn Lan `), có 2 dòng trùng mã giao dịch, cột `Gia_Tri_Giam` bị để trống "
            "ở các đơn không khuyến mãi và có 1 dòng ghi nhận trạng thái `Trả hàng` cần tách bạch khỏi doanh thu thuần."
        ),
        "data_intro": "Bảng dữ liệu giao dịch theo dược sĩ tư vấn tuần 3 tháng 03/2025 tại Nhà thuốc An Khang:",
        "table": """| Ma_HD | Duoc_Si | So_Ca_Tuan | Nhom_SP | Doanh_Thu_Goc | Gia_Tri_Giam | Trang_Thai |
| :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| AK-901 | Nguyễn Lan  | 6 | TPCN | 1450000 | 145000 | Hoàn tất |
| AK-902 | Tran Minh | 6 | Thuốc OTC | 620000 |  | Hoàn tất |
| AK-903 |  nguyen lan | 6 | Dược mỹ phẩm | 980000 | 98000 | Hoàn tất |
| AK-904 | Lê Thảo | 5 | TPCN | 1600000 | 160000 | Hoàn tất |
| AK-904 | Lê Thảo | 5 | TPCN | 1600000 | 160000 | Hoàn tất |
| AK-905 | Trần Minh | 6 | TPCN | 840000 | 84000 | Trả hàng |
| AK-906 | Phạm Huy | 5 | Thuốc OTC | 710000 |  | Hoàn tất |
| AK-907 | Lê Thảo | 5 | Dược mỹ phẩm | 890000 | 44500 | Hoàn tất |
| AK-908 | Phạm Huy | 5 | TPCN | 1120000 | 112000 | Hoàn tất |
| AK-909 | Nguyễn Lan | 6 | Thuốc OTC | 540000 |  | Hoàn tất |
| AK-910 | Trần Minh | 6 | Thuốc OTC | 680000 | 34000 | Hoàn tất |
| AK-911 | Phạm Huy | 5 | Thuốc OTC | 590000 |  | Hoàn tất |""",
        "tasks": [
            "Làm sạch toàn diện bảng dữ liệu trên Google Sheets: loại bỏ dòng trùng `AK-904`, chuẩn hóa `Duoc_Si` về 4 tên có dấu thống nhất (`Nguyễn Lan`, `Trần Minh`, `Lê Thảo`, `Phạm Huy`), thay ô trống ở `Gia_Tri_Giam` bằng `0` (`IF(ISBLANK(...),0,...)`) và tính `Doanh_Thu_Thuan = Doanh_Thu_Goc - Gia_Tri_Giam`.",
            "Dùng `SUMIFS` và `COUNTIFS` tính bảng KPI năng suất cho từng dược sĩ (chỉ tính `Hoàn tất`): Tổng doanh thu thuần, Số đơn hợp lệ, AOV thuần, Doanh thu thuần bình quân/Ca (`Tong_Doanh_Thu_Thuan / So_Ca_Tuan`) và Tỷ trọng doanh thu `TPCN` (%).",
            "So sánh năng suất giữa 4 dược sĩ, lý giải vì sao `Lê Thảo` làm ít ca hơn nhưng đạt doanh thu/ca cao hơn `Trần Minh` và phân tích tác động của đơn trả hàng `AK-905` đến hiệu suất của `Trần Minh`.",
            "Đề xuất kế hoạch đào tạo kèm cặp (Coaching) và bộ chỉ tiêu KPI thưởng tháng 04/2025 cân bằng giữa doanh số và kiểm soát tỷ lệ trả hàng."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_Staff`, `02_Clean_Staff`, `03_Staff_KPI`) và 01 báo cáo Markdown (600 – 700 từ).\n"
            "- Báo cáo bao gồm: Quy trình làm sạch tên tiếng Việt không đồng nhất, bảng KPI 4 dược sĩ kèm công thức và đề xuất quản trị nhân sự."
        ),
        "rubric": [
            ("Tiêu chí 1: Chuẩn hóa dữ liệu nhân sự và xử lý trùng lặp/ô trống (3.0 điểm)", [
                "Loại đúng 1 dòng trùng `AK-904` (còn 11 dòng), chuẩn hóa hoàn chỉnh 4 tên dược sĩ có dấu (`nguyen lan` -> `Nguyễn Lan`, `Tran Minh` -> `Trần Minh`) và chuyển ô trống `Gia_Tri_Giam` thành `0` (2.0 điểm).",
                "Tách bạch chính xác đơn `Trả hàng` (`AK-905`) không cộng vào doanh thu thực thu (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác bộ chỉ số năng suất nhân sự (3.5 điểm)", [
                "Viết chuẩn công thức `SUMIFS`/`COUNTIFS` với điều kiện kép (`Duoc_Si`, `Trang_Thai=\"Hoàn tất\"`) và công thức tỷ trọng `TPCN` (1.5 điểm).",
                "Kết quả chuẩn: `Nguyễn Lan` (2.727.000 VNĐ, 3 đơn, 454.500 VNĐ/ca, TPCN 47,9%); `Lê Thảo` (2.285.500 VNĐ, 2 đơn, 457.100 VNĐ/ca, TPCN 63,0%); `Phạm Huy` (2.308.000 VNĐ, 3 đơn, 461.600 VNĐ/ca, TPCN 43,7%); `Trần Minh` (1.266.000 VNĐ, 2 đơn, 211.000 VNĐ/ca, TPCN 0%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích chênh lệch năng suất và đề xuất quản trị (2.5 điểm)", [
                "Phân tích sắc nét khoảng cách hiệu suất: `Phạm Huy` và `Lê Thảo` dẫn đầu doanh thu/ca nhờ tỷ trọng `TPCN`/`Dược mỹ phẩm` cao, còn `Trần Minh` bị tụt sâu vì mất đơn `TPCN` duy nhất (`AK-905` trả hàng) (1.5 điểm).",
                "Đề xuất chương trình kèm cặp kỹ năng tư vấn `TPCN` và áp dụng ngưỡng kiểm soát tỷ lệ trả hàng `< 5%` trong cơ chế thưởng (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và văn phong chuyên nghiệp (1.0 điểm)", [
                "Đúng dung lượng 600 – 700 từ, bố cục sáng rõ, không có lỗi trình bày hoặc từ ngữ cảm tính (1.0 điểm)."
            ])
        ]
    },
    # ===================== M4 (ST - GOOD) =====================
    {
        "level": "M4", "bt": "BT1", "time": "55 phút",
        "title": "Phân tích hiệu quả chiến dịch khuyến mãi hội viên và tối ưu biên đóng góp tại FPT Long Châu",
        "context": (
            "Trong tháng 03/2025, FPT Long Châu triển khai đồng thời 3 cơ chế ưu đãi cho hội viên: Giảm trực tiếp 15% cho "
            "nhóm TPCN, Mua 2 tặng Voucher 100.000 VNĐ cho Dược mỹ phẩm và Miễn phí giao hàng cho đơn OTC từ 300.000 VNĐ. "
            "Ban Giám đốc muốn đánh giá chương trình nào thực sự mang lại lợi nhuận đóng góp dương sau khi trừ toàn bộ chi phí ưu đãi."
        ),
        "situation": (
            "Với vai trò Chuyên viên Phân tích Kinh doanh (Business Analyst) tại FPT Long Châu, bạn tiếp nhận bảng dữ liệu "
            "chiến dịch gồm 12 bản ghi tổng hợp theo cửa hàng và cơ chế ưu đãi. Dữ liệu có lẫn bản ghi lỗi nhập mã ưu đãi "
            "không chuẩn, thiếu tính toán chi phí thực tế của voucher đã quy đổi và chưa trừ phí giao hàng tài trợ, dẫn đến "
            "báo cáo sơ bộ của phòng Marketing đang đánh giá quá lạc quan hiệu quả chương trình."
        ),
        "data_intro": "Bảng dữ liệu kết quả 3 cơ chế ưu đãi tháng 03/2025 tại khu vực miền Nam FPT Long Châu (đơn vị tiền: nghìn VNĐ):",
        "table": """| Ma_Campaign | Co_Che_Uu_Dai | Khu_Vuc | So_Don | Doanh_Thu_Goc | Gia_Von | Chi_Phi_GiamGia_Voucher | Phi_Ship_TaiTro | Khach_Moi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| KM-01 |  Giam_15_TPCN | HCM_TrungTam | 180 | 126000 | 78120 | 18900 | 0 | 45 |
| KM-02 | giam_15_tpcn | HCM_NgoaiThanh | 140 | 91000 | 56420 | 13650 | 0 | 32 |
| KM-03 | Voucher_100K_DMP | HCM_TrungTam | 110 | 88000 | 54560 | 11000 | 0 | 38 |
| KM-04 | Voucher_100K_DMP | HCM_NgoaiThanh | 95 | 71250 | 44175 | 9500 | 0 | 25 |
| KM-05 | Freeship_OTC | HCM_TrungTam | 240 | 84000 | 57960 | 0 | 7200 | 96 |
| KM-06 |  freeship_otc | HCM_NgoaiThanh | 210 | 69300 | 47817 | 0 | 8400 | 74 |
| KM-07 | Giam_15_TPCN | BinhDuong | 100 | 68000 | 42160 | 10200 | 0 | 24 |
| KM-08 | Voucher_100K_DMP | BinhDuong | 80 | 60000 | 37200 | 8000 | 0 | 21 |
| KM-09 | Freeship_OTC | BinhDuong | 150 | 48000 | 33120 | 0 | 6000 | 52 |
| KM-10 | Giam_15_TPCN | HCM_TrungTam | 180 | 126000 | 78120 | 18900 | 0 | 45 |""",
        "tasks": [
            "Làm sạch dữ liệu trên Google Sheets: xóa dòng trùng `KM-10`, chuẩn hóa cột `Co_Che_Uu_Dai` về đúng 3 mã chuẩn (`Giam_15_TPCN`, `Voucher_100K_DMP`, `Freeship_OTC`) và tạo 3 cột chỉ số tài chính dòng: `Doanh_Thu_Thuan = Doanh_Thu_Goc - Chi_Phi_GiamGia_Voucher`, `Loi_Nhuan_Dong_Gop = Doanh_Thu_Thuan - Gia_Von - Phi_Ship_TaiTro` và `Bien_Dong_Gop = Loi_Nhuan_Dong_Gop / Doanh_Thu_Thuan`.",
            "Dùng `SUMIFS` lập bảng tổng hợp hiệu quả theo 3 cơ chế ưu đãi gồm 6 chỉ số: Tổng đơn hàng, Tổng doanh thu thuần, Tổng chi phí ưu đãi (Giảm giá + Voucher + Ship tài trợ), Lợi nhuận đóng góp, Biên đóng góp (%) và Chi phí thu hút 1 khách mới (`Tổng chi phí ưu đãi / Tổng khách mới`).",
            "Đánh giá sự đánh đổi (Trade-off) giữa mục tiêu lợi nhuận ngắn hạn và mục tiêu thu hút khách hàng mới của từng cơ chế, chỉ ra sự khác biệt hiệu quả giữa `HCM_TrungTam` và `BinhDuong`/`HCM_NgoaiThanh`.",
            "Sáng tạo phương án tái thiết kế gói ưu đãi cho quý II/2025 (kết hợp điều kiện ngưỡng đơn hàng tối thiểu hoặc phân bổ lại tỷ trọng ngân sách ưu đãi theo vùng) kèm ước tính định lượng tác động lên biên đóng góp."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_Promo`, `02_Clean_Promo`, `03_Promo_ROI`) và 01 báo cáo chiến lược Markdown (650 – 750 từ).\n"
            "- Báo cáo có đầy đủ bảng đối chiếu 6 KPI theo cơ chế ưu đãi, phân tích đánh đổi và kịch bản tối ưu quý II."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch và thiết lập công thức lợi nhuận đóng góp chuẩn xác (2.5 điểm)", [
                "Loại đúng bản ghi trùng `KM-10` (còn 9 dòng hợp lệ) và chuẩn hóa hoàn chỉnh 3 mã ưu đãi (1.0 điểm).",
                "Thiết lập đúng công thức `Doanh_Thu_Thuan`, `Loi_Nhuan_Dong_Gop` và `Bien_Dong_Gop` trên toàn bộ bảng sạch (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tổng hợp 6 KPI chiến dịch bằng SUMIFS chính xác (3.5 điểm)", [
                "Dùng `=SUMIFS(...)` chuẩn cú pháp và tính tỷ số tổng hợp (không trung bình cộng tỷ lệ) cho đủ 3 cơ chế ưu đãi (1.5 điểm).",
                "Kết quả chuẩn (nghìn VNĐ): `Giam_15_TPCN` (420 đơn, DT thuần 242.250, CP ưu đãi 42.750, LN đóng góp 65.550, Biên 27,1%, CP/khách mới 423,3 nghìn); `Voucher_100K_DMP` (285 đơn, DT thuần 190.750, CP ưu đãi 28.500, LN đóng góp 54.815, Biên 28,7%, CP/khách mới 339,3 nghìn); `Freeship_OTC` (600 đơn, DT thuần 201.300, CP ưu đãi 21.600, LN đóng góp 40.803, Biên 20,3%, CP/khách mới 97,3 nghìn) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích đánh đổi và sáng tạo kịch bản tối ưu quý II (3.0 điểm)", [
                "Phân tích thấu đáo sự đánh đổi: `Voucher_100K_DMP` đạt biên đóng góp cao nhất (28,7%), trong khi `Freeship_OTC` có chi phí kéo khách mới rẻ nhất (97,3 nghìn/khách) nhưng chịu phí giao hàng cao hơn ở ngoại thành/Bình Dương (1.5 điểm).",
                "Sáng tạo gói ưu đãi phân tầng theo vùng (nâng ngưỡng freeship tại Bình Dương/ngoại thành từ 300K lên 400K, chuyển giảm giá trực tiếp 15% TPCN thành giảm 10% + tặng voucher mua lần sau) có ước tính cải thiện định lượng rõ ràng (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày và tính chặt chẽ học thuật (1.0 điểm)", [
                "Đạt dung lượng 650 – 750 từ, bố cục sắc bén, số liệu đồng nhất 100% giữa bảng tính và báo cáo (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M4", "bt": "BT2", "time": "55 phút",
        "title": "Xây dựng mô hình chuẩn hóa dữ liệu đa kênh và tối ưu cơ cấu đơn hàng tại Pharmacity",
        "context": (
            "Pharmacity đang đồng bộ hoạt động bán hàng giữa 3 kênh: Cửa hàng vật lý (Offline), Ứng dụng riêng (App PMC) "
            "và Sàn thương mại điện tử (Shopee Mall / LazMall). Sàn TMĐT mang lại lượng đơn lớn nhưng phải chịu phí sàn "
            "và phí đồng tài trợ voucher, tạo áp lực đáng kể lên biên lợi nhuận hoạt động."
        ),
        "situation": (
            "Là Chuyên viên Phân tích Thương mại tại Pharmacity, bạn cần tổng hợp dữ liệu 10 nhóm giao dịch theo kênh và "
            "ngành hàng trong tháng 03/2025 để trả lời câu hỏi của Giám đốc Tài chính: Kênh nào đang tạo ra lợi nhuận thực tế "
            "cao nhất sau khi trừ chiết khấu và phí sàn, và doanh nghiệp nên điều chỉnh danh mục bán trên từng kênh ra sao?"
        ),
        "data_intro": "Bảng dữ liệu bán hàng đa kênh tháng 03/2025 tại Pharmacity (phí sàn TMĐT áp dụng là 11% trên Doanh thu sau chiết khấu; App PMC phí cổng thanh toán 1,5%; Offline 0%; đơn vị tiền: triệu VNĐ):",
        "table": """| Ma_Dong | Kenh_NganhHang | So_Don | Doanh_Thu_Goc | Ty_Le_Chiet_Khau | Ty_Le_Gia_Von | Ty_Le_Hoan_Huy |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| S1 | Offline - Thuốc | 1200 | 420.0 | 2% | 68% | 1.0% |
| S2 | Offline - TPCN | 850 | 510.0 | 5% | 60% | 1.5% |
| S3 | Offline - Chăm sóc cá nhân | 950 | 285.0 | 4% | 64% | 1.0% |
| S4 | App PMC - Thuốc | 520 | 192.4 | 4% | 68% | 4.0% |
| S5 | App PMC - TPCN | 640 | 416.0 | 8% | 60% | 5.0% |
| S6 | App PMC - Chăm sóc cá nhân | 480 | 158.4 | 7% | 64% | 4.5% |
| S7 | Sàn TMĐT - TPCN | 1100 | 660.0 | 14% | 60% | 10.0% |
| S8 | Sàn TMĐT - Chăm sóc cá nhân | 1450 | 435.0 | 16% | 64% | 12.0% |
| S9 |  app pmc - tpcn | 640 | 416.0 | 8% | 60% | 5.0% |
| S10 | Sàn TMĐT - Mẹ & Bé | 700 | 280.0 | 12% | 66% | 9.0% |""",
        "tasks": [
            "Làm sạch bảng dữ liệu: phát hiện và xóa bản ghi trùng lặp ẩn `S9` (trùng với `S5` sau khi chuẩn hóa chữ hoa/thường), tách cột `Kenh_NganhHang` thành `Kenh` và `Nganh_Hang` bằng `SPLIT(B2, \" - \")` kết hợp `TRIM`.",
            "Xây dựng công thức tính các chỉ số tài chính ròng cho từng dòng: `Doanh_Thu_Thuc_Thu = Doanh_Thu_Goc * (1 - Ty_Le_Hoan_Huy) * (1 - Ty_Le_Chiet_Khau)`, `Gia_Von_Thuc = Doanh_Thu_Goc * (1 - Ty_Le_Hoan_Huy) * Ty_Le_Gia_Von`, `Phi_Kenh` (dùng hàm `IF` lồng nhau theo tỷ lệ 11% / 1,5% / 0% trên `Doanh_Thu_Thuc_Thu`), và `Loi_Nhuan_Rong_Kenh = Doanh_Thu_Thuc_Thu - Gia_Von_Thuc - Phi_Kenh`.",
            "Sử dụng `SUMIFS` lập bảng tổng hợp so sánh 3 kênh (`Offline`, `App PMC`, `Sàn TMĐT`) về: Doanh thu gốc, Doanh thu thực thu, Tổng chi phí kênh & chiết khấu, Lợi nhuận ròng kênh và Biên lợi nhuận ròng kênh (%).",
            "Sáng tạo chiến lược phân vai danh mục sản phẩm cho 3 kênh (Product Assortment Strategy) kèm tính toán giả định mức cải thiện lợi nhuận nếu dịch chuyển 20% đơn `TPCN` từ `Sàn TMĐT` sang `App PMC`."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_Omni`, `02_Clean_Calc`, `03_Channel_Strategy`) kèm 01 báo cáo Markdown (650 – 750 từ).\n"
            "- Báo cáo bao gồm: Lập luận loại bỏ dòng trùng ẩn `S9`, bảng P&L theo kênh và mô phỏng định lượng dịch chuyển kênh."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch bản ghi trùng ẩn và tách chuỗi chính xác (2.5 điểm)", [
                "Phát hiện và loại bỏ dòng `S9` (`app pmc - tpcn` trùng hoàn toàn số liệu `S5` sau `TRIM`/`PROPER`) và tách chuẩn `Kenh` – `Nganh_Hang` bằng `SPLIT` (1.5 điểm).",
                "Thiết lập chuẩn công thức `IF` tính `Phi_Kenh` theo đúng mức 11% (`Sàn TMĐT`), 1,5% (`App PMC`) và 0% (`Offline`) (1.0 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác P&L đa kênh bằng SUMIFS (3.5 điểm)", [
                "Viết đúng công thức `Doanh_Thu_Thuc_Thu`, `Gia_Von_Thuc`, `Loi_Nhuan_Rong_Kenh` phản ánh đúng ảnh hưởng của hoàn hủy và chiết khấu (1.5 điểm).",
                "Kết quả tổng hợp 3 kênh chính xác (triệu VNĐ): `Offline` (DT thực thu 1.155,6; LN ròng 390,9; Biên ròng 33,8%); `App PMC` (DT thực thu 681,6; LN ròng 211,8; Biên ròng 31,1%); `Sàn TMĐT` (DT thực thu 1.056,6; LN ròng 170,8; Biên ròng 16,2%) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích chiến lược kênh và mô phỏng định lượng (3.0 điểm)", [
                "Chỉ rõ `Sàn TMĐT` có doanh thu thực thu gần bằng `Offline` nhưng biên lợi nhuận ròng chưa bằng một nửa (16,2% so với 33,8%) do chịu đồng thời chiết khấu cao, hoàn hủy 9–12% và phí sàn 11% (1.5 điểm).",
                "Xây dựng chiến lược phân vai 3 kênh hợp lý (Sàn TMĐT làm phễu kéo khách mới bằng combo dùng thử; App PMC nuôi dưỡng khách mua lặp lại TPCN) kèm ước tính tăng lợi nhuận khi dịch chuyển 20% đơn TPCN sang App PMC (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày khoa học và nhất quán số liệu (1.0 điểm)", [
                "Độ dài 650 – 750 từ, trình bày sạch đẹp, 100% thống nhất công thức và số liệu (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M4", "bt": "BT3", "time": "60 phút",
        "title": "Chuẩn hóa dữ liệu điểm bán và phân tích điểm hòa vốn chi nhánh tại Nhà thuốc An Khang",
        "context": (
            "Trong lộ trình nâng cao hiệu quả từng điểm bán năm 2025, Nhà thuốc An Khang thực hiện rà soát định kỳ "
            "cấu trúc chi phí cố định (thuê mặt bằng, lương nhân sự, điện nước) và biên lợi nhuận gộp của các cửa hàng "
            "để phân loại nhóm cửa hàng có lãi, cận hòa vốn và dưới điểm hòa vốn."
        ),
        "situation": (
            "Đóng vai Chuyên viên Phân tích Tài chính Vận hành tại Nhà thuốc An Khang, bạn được giao kiểm tra bảng dữ liệu "
            "hoạt động tháng 03/2025 của 10 cửa hàng khu vực Tây Nam Bộ. Bảng dữ liệu đang bị sai định dạng chuỗi ở cột doanh thu "
            "(lẫn chữ `tr`), có 1 cửa hàng bị thiếu chi phí thuê mặt bằng (được xác nhận bằng mức trung bình cùng phân hạng mặt bằng "
            "`Hạng B` là 38 triệu VNĐ) và chưa có công thức tính Doanh thu hòa vốn (`Chi phí cố định / Biên lợi nhuận gộp`)."
        ),
        "data_intro": "Bảng dữ liệu doanh thu và chi phí vận hành tháng 03/2025 của 10 cửa hàng Nhà thuốc An Khang (đơn vị: triệu VNĐ):",
        "table": """| Ma_CH | Tinh_Thanh | Hang_Mat_Bang | Doanh_Thu | Gia_Von | Chi_Phi_MatBang | Chi_Phi_NhanSu_Khac |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| AK-CT01 | Cần Thơ | Hạng A | 460 | 308.2 | 55 | 62 |
| AK-CT02 | cần thơ | Hạng B | 310tr | 210.8 | 38 | 48 |
| AK-LA01 | Long An | Hạng B | 275 | 189.8 | 36 | 45 |
| AK-LA02 | Long An | Hạng C | 195 | 132.6 | 24 | 38 |
| AK-TG01 | Tiền Giang | Hạng B | 340 | 227.8 |  | 50 |
| AK-TG02 | Tiền Giang | Hạng C | 220tr | 147.4 | 25 | 40 |
| AK-AG01 | An Giang | Hạng A | 410 | 278.8 | 52 | 60 |
| AK-AG02 | An Giang | Hạng C | 175 | 120.8 | 23 | 39 |
| AK-VL01 | Vĩnh Long | Hạng B | 290 | 194.3 | 40 | 47 |
| AK-VL02 | vĩnh long | Hạng C | 245 | 161.7 | 24 | 41 |""",
        "tasks": [
            "Làm sạch dữ liệu trên Google Sheets: chuẩn hóa `Tinh_Thanh` bằng `PROPER(TRIM(...))`, chuyển cột `Doanh_Thu` có hậu tố `tr` thành số chuẩn, và điền giá trị thiếu `Chi_Phi_MatBang` tại `AK-TG01` bằng `AVERAGEIFS` của các cửa hàng `Hạng B` (`=AVERAGEIFS(F2:F11, C2:C11, \"Hạng B\", F2:F11, \">0\")` = 38 triệu VNĐ).",
            "Thiết lập công thức tính cho từng cửa hàng: `Loi_Nhuan_Gop = Doanh_Thu - Gia_Von`, `Bien_Gop = Loi_Nhuan_Gop / Doanh_Thu`, `Tong_Chi_Phi_CD = Chi_Phi_MatBang + Chi_Phi_NhanSu_Khac`, `Loi_Nhuan_HD = Loi_Nhuan_Gop - Tong_Chi_Phi_CD`, `Doanh_Thu_Hoa_Von = Tong_Chi_Phi_CD / Bien_Gop` và phân loại bằng `IF` thành 3 trạng thái (`Có lãi tốt`: LN >= 15tr; `Cận hòa vốn`: 0 <= LN < 15tr; `Dưới hòa vốn`: LN < 0).",
            "Dùng `SUMIFS` và `COUNTIFS` lập bảng tổng hợp theo `Hang_Mat_Bang` (`Hạng A`, `Hạng B`, `Hạng C`): Số cửa hàng, Số cửa hàng có lãi, Tổng doanh thu, Tổng lợi nhuận hoạt động và Biên lợi nhuận hoạt động (%).",
            "Phân tích nguyên nhân thua lỗ của nhóm cửa hàng dưới điểm hòa vốn (`AK-LA02`, `AK-AG02`, `AK-CT02` nếu có) và sáng tạo 3 nhóm giải pháp cụ thể theo từng phân khúc cửa hàng (tăng biên gộp bằng cơ cấu TPCN, đàm phán mặt bằng, hoặc điều chuyển nhân sự)."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_Store`, `02_Clean_BreakEven`, `03_Tier_Summary`) kèm 01 báo cáo tài chính Markdown (650 – 750 từ).\n"
            "- Báo cáo bao gồm: Quy tắc điền dữ liệu thiếu bằng `AVERAGEIFS`, bảng điểm hòa vốn từng cửa hàng và kế hoạch hành động theo phân hạng."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch và điền khuyết dữ liệu có phương pháp (2.5 điểm)", [
                "Chuẩn hóa `Tinh_Thanh` và chuyển `310tr`, `220tr` thành số chuẩn không lỗi (1.0 điểm).",
                "Áp dụng đúng `=AVERAGEIFS(F2:F11, C2:C11, \"Hạng B\", F2:F11, \">0\")` ra đúng 38 triệu VNĐ cho `AK-TG01` (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác Điểm hòa vốn và tổng hợp theo Hạng mặt bằng (3.5 điểm)", [
                "Viết chuẩn công thức `Doanh_Thu_Hoa_Von = Tong_Chi_Phi_CD / Bien_Gop` và hàm `IF` phân loại 3 nhóm trạng thái (1.5 điểm).",
                "Tính chính xác kết quả lợi nhuận hoạt động từng cửa hàng: nhóm `Có lãi tốt` gồm `AK-CT01` (+34,8tr), `AK-TG01` (+24,2tr), `AK-AG01` (+19,2tr), `AK-VL02` (+18,3tr); nhóm `Cận hòa vốn` gồm `AK-CT02` (+13,2tr), `AK-VL01` (+8,7tr), `AK-TG02` (+7,6tr), `AK-LA01` (+4,2tr), `AK-LA02` (+0,4tr); nhóm `Dưới hòa vốn` gồm `AK-AG02` (-7,8tr, cần đạt doanh thu hòa vốn 200,2tr) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Phân tích cấu trúc chi phí và sáng tạo giải pháp điểm bán (3.0 điểm)", [
                "Đánh giá đúng hiệu quả vượt trội của `Hạng A` (+54,0tr LN từ 2 cửa hàng) và phân hóa mạnh ở `Hạng C` (`AK-VL02` lãi 18,3tr nhờ biên gộp 34% trong khi `AK-AG02` lỗ 7,8tr vì doanh thu thấp và biên gộp chỉ 31%) (1.5 điểm).",
                "Đề xuất lộ trình 3 nhóm giải pháp định lượng cho `AK-AG02` và `AK-LA02` (nâng biên gộp thêm 3% để hạ điểm hòa vốn xuống ~182tr và tối ưu lịch trực giảm chi phí nhân sự) (1.5 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày chuẩn mực và logic (1.0 điểm)", [
                "Đủ 650 – 750 từ, trình bày chặt chẽ, nhất quán số liệu giữa bảng tính và báo cáo (1.0 điểm)."
            ])
        ]
    },
    # ===================== M5 (TK - EXCELLENT) =====================
    {
        "level": "M5", "bt": "BT1", "time": "60 phút",
        "title": "Thiết kế hệ thống kiểm toán dữ liệu và bảng điều khiển KPI giữa kỳ tại FPT Long Châu",
        "context": (
            "Nhằm chuẩn hóa quy trình báo cáo dữ liệu định kỳ trên toàn hệ thống nhà thuốc FPT Long Châu, Phòng Phân tích "
            "Dữ liệu cần xây dựng một bộ khuôn mẫu kiểm soát chất lượng dữ liệu đầu vào (Data Quality Gate) kết hợp bảng "
            "tổng hợp chỉ số kinh doanh tự động trên Google Sheets trước khi chuyển sang giai đoạn xây dựng Pivot Table và Dashboard."
        ),
        "situation": (
            "Với vai trò Trưởng nhóm Phân tích Dữ liệu tập sự tại FPT Long Châu, bạn được giao thiết kế trọn gói cấu trúc "
            "file Google Sheets chuẩn hóa gồm 4 tab cho bộ dữ liệu bán hàng mẫu quý I/2025 của 4 khu vực. File hiện tại "
            "chưa có quy chuẩn kiểm tra lỗi tự động khiến mỗi tuần nhân sự mất 3 giờ dò tìm thủ công đơn trùng, giá âm, "
            "mã chi nhánh sai cú pháp và sự chênh lệch giữa doanh thu kế toán với doanh thu POS."
        ),
        "data_intro": "Bảng dữ liệu mẫu trích xuất từ hệ thống POS quý I/2025 cần đưa vào hệ thống kiểm toán FPT Long Châu (chỉ tiêu KPI mục tiêu quý: Biên gộp >= 33%, Tỷ lệ hoàn hủy <= 5%, AOV >= 400.000 VNĐ):",
        "table": """| Ma_HD | Ngay_GD | Ma_CH_Vung | Nhom_Hang | So_Luong | Don_Gia_VND | Gia_Von_DV | Trang_Thai |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| Q1-001 | 15/01/2025 | MB_HN01 | TPCN | 2 | 480000 | 300000 | Hoàn tất |
| Q1-002 | 2025-01-18 | MB_HN01 | thuốc otc | 3 | 120000 | 82000 | Hoàn tất |
| Q1-003 | 22/01/2025 | MN_HCM01 | Dược mỹ phẩm | 2 | 520000 | 330000 | Hoàn tất |
| Q1-004 | 05/02/2025 | MN_HCM01 | TPCN | -2 | 480000 | 300000 | Hoàn tất |
| Q1-005 | 12/02/2025 | MT_DN01 | TPCN | 1 | 620000 | 390000 | Hủy đơn |
| Q1-006 | 19/02/2025 | MT_DN01 | Thuốc OTC | 4 | 110000 | 75000 | Hoàn tất |
| Q1-007 | 25/02/2025 | MK_CT01 | Dược mỹ phẩm | 1 | 540000 | 345000 | Hoàn tất |
| Q1-007 | 25/02/2025 | MK_CT01 | Dược mỹ phẩm | 1 | 540000 | 345000 | Hoàn tất |
| Q1-008 | 04/03/2025 | MN_HCM01 | TPCN | 3 | 500000 | 310000 | Hoàn tất |
| Q1-009 | 11/03/2025 | MB_HN01 | Dược mỹ phẩm | 2 | 490000 | 315000 | Hoàn tất |
| Q1-010 | 18/03/2025 | MK_CT01 |  tpcn | 2 | 460000 | 290000 | Hoàn tất |
| Q1-011 | 24/03/2025 | MT_DN01 | TPCN | 2 | 510000 | 320000 | Hoàn tất |""",
        "tasks": [
            "Thiết kế kiến trúc 4 tab Google Sheets chuẩn doanh nghiệp (`01_Raw_Data`, `02_Data_Audit_Gate`, `03_Clean_Data`, `04_Master_KPI_Summary`) và viết bộ 4 công thức cờ cảnh báo lỗi tự động trên tab `02_Data_Audit_Gate` (cờ trùng mã bằng `COUNTIF($A$2:$A$13, A2)>1`, cờ số lượng âm `E2<=0`, cờ lệch ngày, cờ chuỗi chưa chuẩn).",
            "Thực hiện làm sạch trọn bộ dữ liệu sang tab `03_Clean_Data` (loại trùng `Q1-007`, tách cột `Vung` và `Ma_CH` từ `Ma_CH_Vung` bằng `SPLIT`, xử lý đơn số lượng âm `Q1-004` thành trạng thái `Lỗi nhập liệu - Loại trừ`, chuẩn hóa `Nhom_Hang`).",
            "Thiết kế tab `04_Master_KPI_Summary` dùng `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` và `IF` đánh giá tự động Đạt / Không đạt (`PASS`/`FAIL`) cho 4 vùng (`MB`, `MN`, `MT`, `MK`) so với 3 ngưỡng KPI mục tiêu quý (Biên gộp >= 33%, Hủy đơn <= 5%, AOV >= 400.000 VNĐ).",
            "Soạn thảo Quy trình vận hành chuẩn (SOP) ngắn gồm 5 bước kiểm soát chất lượng dữ liệu hàng tuần để bàn giao cho nhân sự vận hành 4 vùng thực thi đồng nhất."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets hoàn chỉnh 4 tab kèm 01 tài liệu thiết kế hệ thống & SOP định dạng Markdown (700 – 800 từ).\n"
            "- Tài liệu trình bày rõ sơ đồ luồng 4 tab, công thức 4 cờ kiểm toán, bảng đánh giá KPI `PASS`/`FAIL` theo vùng và SOP 5 bước."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết kế kiến trúc 4 tab và bộ công thức cờ kiểm toán tự động (3.0 điểm)", [
                "Phân tách khoa học 4 tab bảo đảm nguyên tắc không bao giờ ghi đè `01_Raw_Data` (1.0 điểm).",
                "Viết tường minh đủ 4 công thức cờ kiểm toán tự động: `=IF(COUNTIF($A$2:$A$13,A2)>1,\"TRUNG_MA\",\"OK\")`, `=IF(E2<=0,\"SO_LUONG_AM\",\"OK\")`, kiểm tra ngày bằng `ISDATE`/`ISNUMBER`, kiểm tra chuẩn tên hàng bằng `EXACT(D2, TRIM(D2))` (2.0 điểm)."
            ]),
            ("Tiêu chí 2: Làm sạch triệt để và tổng hợp Master KPI chính xác (3.5 điểm)", [
                "Xử lý chính xác 10 bản ghi hợp lệ sau loại trùng `Q1-007` và cô lập bản ghi âm `Q1-004`, tách chuẩn 4 vùng `MB`, `MN`, `MT`, `MK` bằng `SPLIT` (1.5 điểm).",
                "Tính đúng kết quả 4 vùng và gắn cờ `PASS`/`FAIL` bằng `IF`: `MB` (DT 2.300.000, Biên gộp 35,8%, Hủy 0%, AOV 766.667 -> Đạt 3/3); `MN` (DT 2.540.000, Biên gộp 37,4%, Hủy 0%, AOV 1.270.000 -> Đạt 3/3); `MT` (DT 1.460.000, Biên gộp 35,6%, Hủy 33,3%, AOV 730.000 -> Không đạt tỷ lệ hủy); `MK` (DT 1.460.000, Biên gộp 36,6%, Hủy 0%, AOV 730.000 -> Đạt 3/3) (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Thiết kế SOP kiểm soát chất lượng dữ liệu khả thi (2.5 điểm)", [
                "Xây dựng SOP 5 bước rõ vai trò, tần suất, quy tắc xử lý ngoại lệ và cơ chế khóa Data Validation ngay từ khâu nhập liệu (1.5 điểm).",
                "Đề xuất cải tiến cụ thể cho vùng `MT` (kiểm soát tỷ lệ hủy đơn 33,3%) và vùng `MN` (kiểm tra lỗi nhập số âm POS tại `MN_HCM01`) (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Cấu trúc tài liệu thiết kế và chuẩn mực học thuật (1.0 điểm)", [
                "Độ dài 700 – 800 từ, diễn đạt chặt chẽ, chuyên nghiệp, khớp 100% giữa Google Sheets và văn bản SOP (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M5", "bt": "BT2", "time": "60 phút",
        "title": "Thiết kế bộ công cụ đối soát đơn hàng đa sàn và kiểm soát thất thoát tại Pharmacity",
        "context": (
            "Khi mở rộng bán hàng trên ứng dụng riêng và các sàn thương mại điện tử, Pharmacity phải đối soát hàng nghìn "
            "đơn hàng mỗi tuần giữa dữ liệu ghi nhận từ hệ thống quản lý đơn hàng (OMS) và dữ liệu thực thu từ đơn vị vận chuyển/sàn. "
            "Sai lệch không được phát hiện kịp thời sẽ gây thất thoát dòng tiền và sai báo cáo doanh thu."
        ),
        "situation": (
            "Với vai trò Trưởng nhóm Phân tích Vận hành e-Commerce tại Pharmacity, bạn được giao thiết kế quy trình và bảng tính "
            "đối soát tự động trên Google Sheets nhằm phát hiện chênh lệch tiền thu hộ (COD), đơn giao thất bại chưa hoàn kho "
            "và tính toán bộ KPI sức khỏe đối soát cho tháng 03/2025."
        ),
        "data_intro": "Bảng dữ liệu tổng hợp đơn hàng e-Commerce cần đối soát tháng 03/2025 tại Pharmacity (đơn vị: VNĐ):",
        "table": """| Ma_Don | Kenh_Ban | Gia_Tri_OMS | Tien_Thuc_Thu | Phi_San_VC | Trang_Thai_Giao | Da_Hoan_Kho |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| EC-101 | Shopee Mall | 540000 | 480600 | 59400 | Thành công | Không áp dụng |
| EC-102 | App PMC | 420000 | 405000 | 15000 | Thành công | Không áp dụng |
| EC-103 | LazMall | 680000 | 550000 | 74800 | Thành công | Không áp dụng |
| EC-104 | shopee mall | 390000 | 0 | 22000 | Hoàn hàng | Có |
| EC-105 | App PMC | 510000 | 0 | 18000 | Hoàn hàng | Chưa |
| EC-106 | Shopee Mall | 720000 | 640800 | 79200 | Thành công | Không áp dụng |
| EC-107 | LazMall | 450000 | 0 | 25000 | Hoàn hàng | Chưa |
| EC-108 |  App PMC  | 360000 | 345000 | 15000 | Thành công | Không áp dụng |
| EC-109 | Shopee Mall | 610000 | 510000 | 67100 | Thành công | Không áp dụng |
| EC-110 | LazMall | 530000 | 471700 | 58300 | Thành công | Không áp dụng |
| EC-106 | Shopee Mall | 720000 | 640800 | 79200 | Thành công | Không áp dụng |""",
        "tasks": [
            "Thiết kế kiến trúc bảng tính đối soát 3 tab (`01_Raw_Reconcile`, `02_Audit_Engine`, `03_Executive_Control`) trên Google Sheets; làm sạch dòng trùng `EC-106` và chuẩn hóa `Kenh_Ban` về 3 giá trị (`Shopee Mall`, `LazMall`, `App PMC`).",
            "Viết công thức tự động trên tab `02_Audit_Engine`: tính `Tien_Du_Kien_Thu = IF(F2=\"Thành công\", C2 - E2, 0)`, `Chenh_Lech_Thieu = Tien_Du_Kien_Thu - D2` và cột `Canh_Bao_Rui_Ro` bằng hàm `IF`/`AND` gắn nhãn 3 trạng thái: `Lệch tiền COD` (nếu `Chenh_Lech_Thieu > 0`), `Rủi ro thất thoát hàng hoàn` (nếu `Trang_Thai_Giao=\"Hoàn hàng\"` và `Da_Hoan_Kho=\"Chưa\"`), ngược lại `Khớp chuẩn`.",
            "Xây dựng tab `03_Executive_Control` dùng `SUMIFS` và `COUNTIFS` tổng hợp theo từng kênh: Tổng giá trị OMS thành công, Tổng tiền thực thu, Tổng tiền lệch thiếu cần truy thu, Tổng giá trị hàng hoàn chưa về kho và Tỷ lệ đối soát khớp chuẩn (%).",
            "Thiết kế quy trình đối soát định kỳ (Reconciliation SOP) và cơ chế phân quyền xử lý cảnh báo giữa 3 bộ phận (Kế toán công nợ, Vận hành kho, Quản lý sàn) để kéo tỷ lệ thất thoát về 0%."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets 3 tab kèm 01 đề án thiết kế hệ thống đối soát định dạng Markdown (700 – 800 từ).\n"
            "- Đề án gồm: Kiến trúc 3 tab, bộ công thức gắn cờ rủi ro, bảng tổng hợp tiền lệch & hàng hoàn theo kênh và SOP phối hợp 3 bộ phận."
        ),
        "rubric": [
            ("Tiêu chí 1: Thiết kế cấu trúc đối soát và làm sạch dữ liệu chuẩn xác (2.5 điểm)", [
                "Loại đúng 1 dòng trùng `EC-106` (còn 10 đơn duy nhất) và chuẩn hóa hoàn chỉnh tên 3 kênh bán hàng (1.0 điểm).",
                "Thiết kế kiến trúc 3 tab tách biệt dữ liệu gốc – động cơ kiểm toán – bảng điều khiển quản trị (1.5 điểm)."
            ]),
            ("Tiêu chí 2: Công thức động cơ kiểm toán và kết quả tổng hợp chuẩn xác (4.0 điểm)", [
                "Viết tường minh công thức `=IF(F2=\"Thành công\", C2-E2, 0)`, `Chenh_Lech_Thieu` và công thức phân loại `=IF(I2>0, \"Lệch tiền COD\", IF(AND(F2=\"Hoàn hàng\", G2=\"Chưa\"), \"Rủi ro thất thoát hàng hoàn\", \"Khớp chuẩn\"))` (2.0 điểm).",
                "Phát hiện và tính đúng tổng sai lệch: 2 đơn `Lệch tiền COD` (`EC-103` thiếu 55.200 VNĐ trên `LazMall`, `EC-109` thiếu 32.900 VNĐ trên `Shopee Mall`, tổng lệch tiền 88.100 VNĐ); 2 đơn `Rủi ro thất thoát hàng hoàn` (`EC-105` trị giá 510.000 VNĐ trên `App PMC`, `EC-107` trị giá 450.000 VNĐ trên `LazMall`, tổng hàng treo 960.000 VNĐ); tỷ lệ khớp chuẩn toàn tập là 6/10 đơn = 60% (2.0 điểm)."
            ]),
            ("Tiêu chí 3: Thiết kế SOP liên phòng ban có tính thực thi cao (2.5 điểm)", [
                "Phân định rõ trách nhiệm và SLA xử lý cho Kế toán công nợ (khiếu nại sàn trong 48h), Kho (xác nhận nhập hoàn trong 24h) và Quản lý sàn (1.5 điểm).",
                "Đưa ra 3 chỉ tiêu KPI kiểm soát đối soát định kỳ hàng tuần (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Tính nhất quán và văn phong tài liệu thiết kế (1.0 điểm)", [
                "Đúng dung lượng 700 – 800 từ, mạch lạc, không lỗi công thức và 100% văn phong học thuật (1.0 điểm)."
            ])
        ]
    },
    {
        "level": "M5", "bt": "BT3", "time": "60 phút",
        "title": "Thiết kế hệ thống chấm điểm sức khỏe cửa hàng và cảnh báo KPI giữa kỳ tại Nhà thuốc An Khang",
        "context": (
            "Để quản trị đồng bộ hàng trăm điểm bán trên toàn quốc, Nhà thuốc An Khang cần một mô hình chấm điểm tổng hợp "
            "(Store Health Score) trên Google Sheets kết hợp dữ liệu làm sạch từ nhiều nguồn: doanh thu, biên lợi nhuận gộp, "
            "tỷ lệ hủy đơn và tốc độ xoay vòng hàng tồn kho."
        ),
        "situation": (
            "Trong vai trò Chuyên gia Phân tích Vận hành tại Nhà thuốc An Khang, bạn được giao thiết kế toàn diện Bảng chấm điểm "
            "Sức khỏe Cửa hàng (thang 100 điểm) cho cụm 8 nhà thuốc khu vực Đông Nam Bộ trong quý I/2025, đồng thời làm sạch các "
            "lỗi định dạng tồn đọng trong bảng thô để Ban Giám đốc xếp hạng chính xác 3 nhóm: `Xuất sắc`, `Đạt chuẩn` và `Cần tái cấu trúc`."
        ),
        "data_intro": "Bảng dữ liệu hoạt động quý I/2025 của 8 cửa hàng Nhà thuốc An Khang (trọng số điểm đề xuất: Đạt kế hoạch doanh thu 40%, Biên lợi nhuận gộp 30%, Kiểm soát hoàn hủy 15%, Vòng quay tồn kho 15%):",
        "table": """| Ma_CH | Khu_Vuc | Doanh_Thu_Thuc_Tr | Ke_Hoach_DT_Tr | Bien_Gop_Pct | Ty_Le_Huy_Pct | Vong_Quay_Ton |
| :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| AK-01 | TP.HCM | 1380 | 1300 | 35.5% | 1.8% | 6.2 |
| AK-02 |  tp.hcm | 1120tr | 1250 | 31.0% | 4.5% | 4.8 |
| AK-03 | Bình Dương | 960 | 900 | 34.2% | 2.1% | 5.9 |
| AK-04 | Đồng Nai | 820 | 950 | 29.8% | 6.2% | 3.7 |
| AK-05 | TP.HCM | 1490 | 1400 | 36.0% | 1.5% | 6.8 |
| AK-06 | bình dương | 890tr | 920 | 33.4% | 2.9% | 5.4 |
| AK-07 | Đồng Nai | 760 | 900 | 28.5% | 7.1% | 3.4 |
| AK-08 | Bà Rịa - VT | 910 | 880 | 34.8% | 2.4% | 5.7 |""",
        "tasks": [
            "Làm sạch dữ liệu trên Google Sheets (`02_Clean_Store_Data`): chuẩn hóa `Khu_Vuc` (`TP.HCM`, `Bình Dương`, `Đồng Nai`, `Bà Rịa - VT`), chuyển `1120tr`, `890tr` thành số chuẩn và tạo cột `Ty_Le_Dat_KH = Doanh_Thu_Thuc_Tr / Ke_Hoach_DT_Tr`.",
            "Thiết kế bộ công thức chấm điểm minh bạch (thang 100 điểm) cho từng tiêu chí bằng hàm `IF`/`MIN`: Điểm Doanh thu (`=MIN(40, Ty_Le_Dat_KH*40)`), Điểm Biên gộp (`=IF(E2>=35%,30, IF(E2>=32%,24, IF(E2>=30%,18,10)))`), Điểm Hoàn hủy (`=IF(F2<=2%,15, IF(F2<=4%,10, IF(F2<=6%,5,0)))`), Điểm Vòng quay tồn (`=IF(G2>=6,15, IF(G2>=5,12, IF(G2>=4,8,4)))`), từ đó tính `Tong_Diem` và phân hạng (`>=85`: `Xuất sắc`; `70–84.9`: `Đạt chuẩn`; `<70`: `Cần tái cấu trúc`).",
            "Dùng `SUMIFS`, `AVERAGEIFS` và `COUNTIFS` tổng hợp bảng điều hành theo `Khu_Vuc`: Số cửa hàng, Tổng doanh thu thực hiện, Tỷ lệ đạt kế hoạch chung (`SUMIFS(Thuc)/SUMIFS(KH)`), Điểm sức khỏe trung bình và Số cửa hàng thuộc nhóm `Cần tái cấu trúc`.",
            "Xây dựng kế hoạch hành động phục hồi 60 ngày cho khu vực có điểm sức khỏe thấp nhất (`Đồng Nai`) kèm cơ chế theo dõi dữ liệu hàng tuần trên Google Sheets."
        ],
        "output": (
            "- Hình thức nộp: 01 file Google Sheets (3 tab: `01_Raw_Data`, `02_Scorecard_Engine`, `03_Regional_Summary`) và 01 tài liệu thiết kế mô hình Markdown (700 – 800 từ).\n"
            "- Tài liệu trình bày rõ bảng công thức chấm điểm, kết quả xếp hạng 8 cửa hàng, bảng tổng hợp 4 khu vực và kế hoạch phục hồi 60 ngày."
        ),
        "rubric": [
            ("Tiêu chí 1: Làm sạch dữ liệu và thiết kế công thức Scorecard minh bạch (3.0 điểm)", [
                "Chuẩn hóa chính xác `Khu_Vuc` và chuyển đổi dữ liệu chuỗi `tr` sang số nguyên không lỗi (1.0 điểm).",
                "Viết tường minh toàn bộ 4 công thức chấm điểm thành phần, công thức tổng điểm và phân hạng 3 nhóm bằng hàm `IF`/`MIN` (2.0 điểm)."
            ]),
            ("Tiêu chí 2: Tính toán chính xác điểm từng cửa hàng và tổng hợp khu vực (3.5 điểm)", [
                "Tính đúng điểm và xếp hạng 8 cửa hàng: nhóm `Xuất sắc` (`AK-05`: 100,0đ; `AK-01`: 100,0đ; `AK-03`: 86,0đ; `AK-08`: 86,0đ); nhóm `Đạt chuẩn` (`AK-06`: 84,7đ); nhóm `Cần tái cấu trúc` (`AK-02`: 66,8đ; `AK-04`: 48,5đ; `AK-07`: 47,8đ) (2.0 điểm).",
                "Dùng `SUMIFS`/`AVERAGEIFS`/`COUNTIFS` tổng hợp đúng 4 khu vực, chỉ rõ `Đồng Nai` có tỷ lệ đạt kế hoạch thấp nhất (85,4%, điểm TB 48,2đ, 2/2 cửa hàng cần tái cấu trúc) (1.5 điểm)."
            ]),
            ("Tiêu chí 3: Kế hoạch phục hồi khu vực Đồng Nai và cơ chế giám sát (2.5 điểm)", [
                "Chẩn đoán đúng 3 điểm nghẽn đồng thời tại `Đồng Nai` (`AK-04`, `AK-07`): tỷ lệ hủy cao (6,2%–7,1%), biên gộp thấp (<30%) và vòng quay tồn kho chậm (<4 vòng) (1.5 điểm).",
                "Đề xuất lộ trình 60 ngày có mục tiêu định lượng rõ ràng và lịch rà soát tuần trên Google Sheets (1.0 điểm)."
            ]),
            ("Tiêu chí 4: Trình bày chuẩn mực và nhất quán (1.0 điểm)", [
                "Đạt 700 – 800 từ, bố cục thuyết phục, số liệu khớp tuyệt đối giữa bảng tính và báo cáo (1.0 điểm)."
            ])
        ]
    },
]

def render_md(ex):
    code = f"DA101_S08_BTVN_{ex['level']}_{ex['bt']}"
    level_str = LEVEL_META[ex["level"]][0]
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
        fname = f"DA101_S08_BTVN_{ex['level']}_{ex['bt']}.md"
        fp = os.path.join(OUT_DIR, fname)
        with open(fp, "w", encoding="utf-8", newline="\n") as f:
            f.write(render_md(ex))
    print(f"Generated {len(EXERCISES)} files in {OUT_DIR}")

if __name__ == "__main__":
    main()
