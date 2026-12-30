# -*- coding: utf-8 -*-
"""
generate_btvn_batch.py
Tạo 150 file Bài tập về nhà (BTVN) cho 10 Session còn lại của môn DA101:
Session 03, 04, 05, 06, 07, 10, 11, 12, 13, 14.
Mỗi Session gồm 15 bài = 5 mức độ Bloom (M1..M5) x 3 bài (BT1..BT3).
Tuân thủ 100% Tiêu chuẩn LMS:
- Đủ 7 mục H2 theo thứ tự
- Thời gian làm bài <= 60 phút
- Rubric 100% Bullet List (CẤM bảng Markdown Table)
- Kèm dòng *Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
- 0 từ cấm, 0 emoji Unicode
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

COURSE_ROOT = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

LEVEL_CONFIG = {
    "M1": ("Mức 1: Vận dụng cơ bản (VDCB) - EASY", "35 phút", "450 - 550 từ", 3),
    "M2": ("Mức 2: Phân tích (PT) - MEDIUM", "45 phút", "500 - 650 từ", 3),
    "M3": ("Mức 3: Vận dụng nâng cao (VDNC) - FAIR", "50 phút", "550 - 700 từ", 4),
    "M4": ("Mức 4: Sáng tạo (ST) - GOOD", "55 phút", "600 - 750 từ", 4),
    "M5": ("Mức 5: Thiết kế (TK) - EXCELLENT", "60 phút", "650 - 800 từ", 4),
}

SESSION_DATA = {
    "03": {
        "folder": "Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản",
        "title": "Thực hành thu thập và làm sạch dữ liệu cơ bản",
        "tech_focus": "Google Sheets, phát hiện và làm sạch lỗi dữ liệu cơ bản (Missing, Duplicates, Format, Validation)",
        "tasks_pool": [
            ("Coolmate", "Thương mại điện tử thời trang nam", "Chuyên viên Vận hành Dữ liệu", "Đơn hàng đa kênh Shopee/Website",
             "Ma_Don | Kenh | San_Pham | So_Luong | Doanh_Thu | Tinh_Trang",
             "CM-101 | Shopee | Ao Thun Cotton | 2 | 298000 | Hoan thanh\nCM-102 | Website | Quan Short Kaki | 1 | 249000 | Hoan thanh\nCM-103 | Shopee | Ao Polo Nam |  | 350000 | Dang giao\nCM-101 | Shopee | Ao Thun Cotton | 2 | 298000 | Hoan thanh\nCM-104 | TikTok | Tat Co Ngan | 5 | 125000 | Da huy\nCM-105 | Website | Ao Khoac Gio | -1 | 450000 | Hoan thanh\nCM-106 | Shopee | Ao Polo Nam | 2 | 700000 | Hoan thanh\nCM-107 | Website | Quan Lót Bamboo | 3 | 210000 | Hoan thanh",
             "Lọc dữ liệu rỗng và trùng lặp; dùng Remove Duplicates; thiết lập Data Validation chặn số lượng âm"),
            ("Canifa", "Bán lẻ thời trang gia đình", "Trợ lý Phân tích Bán lẻ", "Giao dịch cửa hàng và đặt hàng trực tuyến",
             "Ma_GD | Kenh | Loai_Khach | So_Mon | Tong_Tien | Ghi_Chu",
             "CNF-01 | Tai cho | Khach quen | 3 | 850000 | Giao dịch thanh cong\nCNF-02 | Online | Khach moi | 2 | 520000 | Giao hang nhanh\nCNF-03 | Tai cho | Khach quen |  | 450000 | Khong ghi ro so luong\nCNF-01 | Tai cho | Khach quen | 3 | 850000 | Giao dịch thanh cong\nCNF-04 | Online | Khach moi | 1 | 299000 | Da hoan tien\nCNF-05 | Tai cho | Khach vang lai | 4 | 1100000 | Khach hai long\nCNF-06 | Online | Khach quen | 2 | 680000 | Giao dịch thanh cong\nCNF-07 | Tai cho | Khach moi | 0 | 0 | Don huy tai quay",
             "Sắp xếp Sort và Filter theo loại khách; loại bỏ dòng trùng; dùng Conditional Formatting bôi đỏ đơn 0 đồng"),
            ("Yody", "Chuỗi thời trang công sở và thường ngày", "Chuyên viên Dữ liệu Khách hàng", "Dữ liệu khảo sát và tích điểm hội viên",
             "Ma_HV | Chi_Nhanh | Hang_Thanh_Vien | Diem_Tich | Doanh_So_Nam | Trang_Thai",
             "YD-001 | Ha Noi | Bac | 150 | 3500000 | Hoat dong\nYD-002 | Da Nang | Vang | 320 | 7800000 | Hoat dong\nYD-003 | TP HCM |  | 50 | 1200000 | Chua xac minh\nYD-001 | Ha Noi | Bac | 150 | 3500000 | Hoat dong\nYD-004 | Ha Noi | Kim Cuong | 550 | 14500000 | Hoat dong\nYD-005 | Hai Phong | Dong | -20 | 800000 | Loi ghi nhan\nYD-006 | TP HCM | Vang | 310 | 7200000 | Hoat dong\nYD-007 | Can Tho | Bac | 180 | 4100000 | Hoat dong",
             "Xác định bản ghi thiếu hạng thành viên; xử lý điểm âm bằng Data Validation; lọc danh sách hội viên VIP"),
        ]
    },
    "04": {
        "folder": "Session 04 - Làm sạch dữ liệu nâng cao",
        "title": "Làm sạch dữ liệu nâng cao",
        "tech_focus": "Google Sheets, hàm ngày tháng (DAY, MONTH, YEAR, DATEVALUE), tách cột (SPLIT, LEFT, RIGHT, MID) và chuẩn hóa văn bản (TRIM, UPPER, PROPER, VALUE, SUBSTITUTE)",
        "tasks_pool": [
            ("Biti's Hunter", "Sản xuất và bán lẻ giày thể thao", "Chuyên viên Phân tích Sản phẩm", "Nhật ký xuất kho và giao dịch SKU",
             "Ma_Chung_Tu | Chuoi_SKU_Phan_Loai | Ngay_Giao_Dich | Don_Gia_Niem_Yet | Ten_Khach_Hang",
             "BT-101 | BTH-DEN-41 | 15/03/2025 | 1.250.000 đ |   nguyen van an  \nBT-102 | BTH-TRANG-39 | 2025-03-16 | 1.150.000 đ | le thi bich  \nBT-103 | BTH-XAM-42 | 03-17-2025 | 1.350.000 đ | Tran Quoc Bao \nBT-104 | BTH-DO-40 | 18/03/2025 | 1.250.000 đ |   hoang thu ha\nBT-105 | BTH-DEN-42 | 2025/03/19 | 1.400.000 đ | VU MINH DUC \nBT-106 | BTH-TRANG-40 | 20/03/2025 | 1.150.000 đ | do thi mai",
             "Tách chuỗi SKU thành Ma_Dong, Mau_Sac, Size bằng SPLIT/MID; chuẩn hóa ngày sang YYYY-MM-DD; làm sạch họ tên bằng PROPER(TRIM); chuyển đơn giá sang số bằng VALUE(SUBSTITUTE)"),
            ("Juno", "Bán lẻ giày dép và túi xách nữ", "Trợ lý Dữ liệu Chuỗi cung ứng", "Quản lý tồn kho và mã quy cách",
             "Ma_Phieu | Ma_Hang_Quy_Cach | Ngay_Nhap_Kho | Gia_Nhap_Kho | Nguoi_Lap_Phieu",
             "JN-501 | TUI-DA-DEN-L | 10/02/2025 | 450.000 VND |  phan thanh tam \nJN-502 | GIAY-CAO-KEM-37 | 2025-02-12 | 380.000 VND | nguyen thi lan  \nJN-503 | VÍ-CAM-TAY-DO | 02/15/2025 | 220.000 VND | LE HOANG LONG\nJN-504 | TUI-DEO-NAU-M | 2025/02/18 | 490.000 VND |   tran ngoc anh \nJN-505 | GIAY-SANDAL-38 | 22/02/2025 | 320.000 VND | vu dinh cuong",
             "Tách nhóm hàng và kích cỡ bằng SPLIT; chuẩn hóa ngày với DATEVALUE; làm sạch khoảng trắng và viết hoa tên nhân viên; xử lý tiền tệ thành số thuần"),
            ("Routine", "Chuỗi thời trang nam phong cách tối giản", "Chuyên viên Dữ liệu Bán hàng", "Báo cáo doanh số chiến dịch",
             "Ma_Don | Ma_Vach_Chi_Tiet | Ngay_Xuat_Hoa_Don | Doanh_Thu_Ghi_Nhan | Ten_Nhan_Vien_Thu_Ngan",
             "RO-801 | SM-TRANG-COTTON-L | 01/04/2025 | 550.000 đ |   dang van tien\nRO-802 | QJ-XANH-SLIM-31 | 2025-04-03 | 680.000 đ | NGUYEN THU TRANG \nRO-803 | AT-DEN-BASIC-M | 04-05-2025 | 290.000 đ |  pham quoc huy  \nRO-804 | BL-XAM-FORM-XL | 2025/04/07 | 1.150.000 đ | doan thi mai\nRO-805 | QS-BE-KAKI-30 | 09/04/2025 | 420.000 đ |   bui van nam ",
             "Tách loại sản phẩm và kích thước; trích xuất năm/tháng/ngày bằng YEAR, MONTH, DAY; chuyển đổi số tiền thuần và chuẩn hóa danh xưng thu ngân"),
        ]
    },
    "05": {
        "folder": "Session 05 - Thực hành thu thập và làm sạch dữ liệu",
        "title": "Thực hành thu thập và làm sạch dữ liệu",
        "tech_focus": "Google Sheets, quy trình pipeline làm sạch dữ liệu thô tổng hợp (ngày tháng, văn bản, tiền tệ, tách ghép, kiểm toán trước/sau)",
        "tasks_pool": [
            ("Biti's Hunter", "Hệ thống phân phối thể thao toàn quốc", "Chuyên viên Kiểm toán Dữ liệu", "Dữ liệu thô xuất từ POS và sàn TMĐT",
             "Ma_Giao_Dich | Thong_Tin_SanPham | Thoi_Gian_Giao_Dich | Tien_Thanh_Toan | Ho_Ten_Khach",
             "GD-901 | BTH-DEN-42-HN | 05/01/2025 09:30 | 1.250.000 VND |  nguyen anh dung \nGD-902 | BTH-TRANG-39-HCM | 2025-01-06 14:15 | 1.150.000 VND | TRAN THI MAI  \nGD-903 | BTH-XAM-41-DN | 01-08-2025 18:45 | 1.350.000 VND |   le quoc viet\nGD-901 | BTH-DEN-42-HN | 05/01/2025 09:30 | 1.250.000 VND |  nguyen anh dung \nGD-904 | BTH-DO-40-HN | 2025/01/10 11:20 | 1.250.000 VND | pham hong phuc\nGD-905 | BTH-XANH-43-HCM | 12/01/2025 16:00 | 1.450.000 VND |  HOANG MINH TAM \nGD-906 | BTH-TRANG-41-HP | 2025-01-15 20:10 | -50.000 VND | vu dinh khoa",
             "Xây dựng pipeline 5 bước: Lọc trùng -> Tách mã sản phẩm và chi nhánh -> Chuẩn hóa ngày giờ -> Xử lý tiền tệ sang số và bôi đỏ số âm -> Viết hoa tên khách"),
            ("Shopee Việt Nam", "Sàn thương mại điện tử", "Chuyên viên Phân tích Dữ liệu Nhà bán hàng", "Báo cáo đối soát đơn hàng ngành thời trang",
             "Ma_Van_Don | Thong_Tin_Don | Ngay_Dat_Hang | Tien_Hang_Thu | Nguoi_Nhan",
             "SP-001 | SHP-AO-THUN-M-HN | 11/02/2025 | 185.000 đ |   luu van kien\nSP-002 | SHP-QUAN-JEAN-30-HCM | 2025-02-12 | 340.000 đ | NGUYEN THI HOA \nSP-003 | SHP-VAY-HOA-S-DN | 02-14-2025 | 290.000 đ |  tran my le  \nSP-001 | SHP-AO-THUN-M-HN | 11/02/2025 | 185.000 đ |   luu van kien\nSP-004 | SHP-AO-KHOAC-L-HP | 2025/02/16 | 520.000 đ | bui thai son\nSP-005 | SHP-SET-DO-M-HCM | 18/02/2025 | 0 đ |  dang thi nhat ",
             "Tách mã đơn và khu vực nhận; chuẩn hóa ngày thống nhất DD/MM/YYYY; chuyển chuỗi tiền sang Number; lập bảng đối soát đơn 0 đồng"),
            ("Tiki", "Sàn thương mại điện tử và logistics", "Điều phối viên Dữ liệu Chuỗi cung ứng", "Nhật ký vận chuyển đơn hàng hỏa tốc",
             "Ma_Kien | Ma_Chuyen_Tuyen | Ngay_Giao_Dukien | Chi_Phi_Ship | Tai_Xe_Phu_Trach",
             "TK-701 | HN-SG-EXP-01 | 03/03/2025 | 65.000 VND |  nguyen van tuan \nTK-702 | SG-DN-STD-02 | 2025-03-04 | 45.000 VND | TRAN DINH TRONG  \nTK-703 | HN-HP-FAST-01 | 03-06-2025 | 35.000 VND |  le thanh nghi \nTK-704 | SG-CT-EXP-03 | 2025/03/08 | 55.000 VND | pham quang huy\nTK-705 | HN-VT-STD-02 | 10/03/2025 | 70.000 VND |  HOANG DUC THINH",
             "Tách tuyến đường và gói vận chuyển; chuẩn hóa ngày giao; ép kiểu chi phí ship; đối chiếu hiệu suất tài xế"),
        ]
    },
    "06": {
        "folder": "Session 06 - Các chỉ số phân tích trong kinh doanh",
        "title": "Các chỉ số phân tích trong kinh doanh",
        "tech_focus": "Google Sheets, phân biệt Metric vs KPI, tính chỉ số Sales (Doanh thu, Đơn hàng, AOV), Finance (Chi phí, Lợi nhuận, Tỷ suất LN), Marketing (CVR, CAC) và hàm điều kiện SUMIF/SUMIFS/COUNTIFS",
        "tasks_pool": [
            ("Thế Giới Di Động (MWG)", "Chuỗi bán lẻ thiết bị di động và điện máy", "Chuyên viên Phân tích Hiệu quả Bán hàng", "Báo cáo chỉ số kinh doanh tháng theo ngành hàng",
             "Thang | Nganh_Hang | Luot_Khach | So_Don | Doanh_Thu_Trieu | Chi_Phi_Trieu | Ngan_Sach_MKT_Trieu",
             "Thang 1 | Smartphone | 12000 | 2400 | 24000 | 19200 | 1200\nThang 1 | Laptop | 4500 | 675 | 10125 | 8100 | 600\nThang 1 | Phu Kien | 18000 | 5400 | 2700 | 1620 | 300\nThang 2 | Smartphone | 11000 | 2090 | 20900 | 16720 | 1100\nThang 2 | Laptop | 5000 | 800 | 12000 | 9600 | 650\nThang 2 | Phu Kien | 16500 | 4620 | 2310 | 1386 | 280\nThang 3 | Smartphone | 13500 | 2835 | 28350 | 22680 | 1400\nThang 3 | Laptop | 4200 | 630 | 9450 | 7560 | 550\nThang 3 | Phu Kien | 19000 | 6080 | 3040 | 1824 | 320",
             "Tính AOV = Doanh_Thu / So_Don; tính Lợi nhuận = Doanh_Thu - Chi_Phi; tính Tỷ suất LN = Loi_Nhuan / Doanh_Thu; tính CVR = So_Don / Luot_Khach; tính CAC = MKT / So_Don; dùng SUMIFS tổng hợp theo từng ngành hàng"),
            ("FPT Shop", "Hệ thống bán lẻ công nghệ kỹ thuật số", "Trợ lý Giám đốc Kinh doanh", "Bảng theo dõi KPI chuỗi cửa hàng",
             "Khu_Vuc | Kenh_Ban | Khach_Ghe | Don_Thanh_Cong | Doanh_Thu_Tr | Gia_Von_Tr | Chi_Phi_MKT_Tr",
             "Mien Bac | Truc tiep | 15000 | 2700 | 29700 | 23760 | 900\nMien Bac | Online | 32000 | 3200 | 25600 | 20480 | 1600\nMien Trung | Truc tiep | 8500 | 1445 | 14450 | 11560 | 450\nMien Trung | Online | 18000 | 1620 | 11340 | 9072 | 800\nMien Nam | Truc tiep | 22000 | 4180 | 48070 | 38456 | 1300\nMien Nam | Online | 45000 | 4950 | 44550 | 35640 | 2200",
             "Tính AOV, CVR, CAC, Lợi nhuận gộp và Biên lợi nhuận theo kênh Trực tiếp vs Online; dùng SUMIF so sánh hiệu quả giữa 3 miền"),
            ("CellphoneS", "Chuỗi bán lẻ điện thoại và phụ kiện chính hãng", "Chuyên viên Đo lường Kênh Tiếp thị", "Dữ liệu chiến dịch tiếp thị số",
             "Chien_Dich | Kenh_Quang_Cao | Luot_Click | Don_Hang | Doanh_Thu_Tr | Chi_Phi_QC_Tr | Chi_Phi_Hang_Tr",
             "Mo Ban Flagship | Google Ads | 45000 | 2250 | 33750 | 2250 | 27000\nMo Ban Flagship | Meta Ads | 68000 | 2720 | 38080 | 2720 | 30464\nMo Ban Flagship | TikTok Ads | 95000 | 2850 | 25650 | 1900 | 20520\nBack to School | Google Ads | 38000 | 1520 | 22800 | 1520 | 18240\nBack to School | Meta Ads | 52000 | 1820 | 23660 | 1820 | 18928\nBack to School | TikTok Ads | 80000 | 2000 | 16000 | 1400 | 12800",
             "Tính CVR theo kênh click-to-order, chi phí trên mỗi đơn hàng CAC, tỷ suất ROI marketing = (Doanh_Thu - Chi_Phi_Hang - Chi_Phi_QC) / Chi_Phi_QC"),
        ]
    },
    "07": {
        "folder": "Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh",
        "title": "Thực hành tính toán các chỉ số phân tích kinh doanh",
        "tech_focus": "Google Sheets, xây dựng công thức tính toán chỉ số chuyên sâu, dùng SUMIFS, COUNTIFS, AVERAGEIFS, IFERROR và phân tích so sánh đánh giá",
        "tasks_pool": [
            ("Thế Giới Di Động (MWG)", "Bán lẻ chuỗi đa kênh", "Chuyên viên Phân tích Hiệu quả", "Dữ liệu tổng hợp Quý 2 theo cụm siêu thị",
             "Ma_Sieu_Thi | Vung | Nganh_Hang | So_Nhan_Vien | Don_Hang | Doanh_Thu_Tr | Chi_Phi_Tr",
             "MWG-01 | Ha Noi | Smartphone | 8 | 420 | 4620 | 3927\nMWG-01 | Ha Noi | Laptop | 4 | 95 | 1710 | 1453\nMWG-02 | Ha Noi | Smartphone | 10 | 510 | 5610 | 4768\nMWG-03 | TP HCM | Smartphone | 12 | 680 | 8160 | 6936\nMWG-03 | TP HCM | Laptop | 6 | 150 | 2850 | 2422\nMWG-04 | TP HCM | Phu Kien | 4 | 820 | 492 | 344\nMWG-05 | Da Nang | Smartphone | 6 | 290 | 3045 | 2588\nMWG-05 | Da Nang | Laptop | 3 | 70 | 1190 | 1011",
             "Dùng SUMIFS tính tổng doanh thu và lợi nhuận theo Vùng x Ngành hàng; dùng COUNTIFS đếm số cửa hàng đạt chuẩn; tính Doanh thu bình quân trên mỗi nhân viên"),
            ("Bách Hóa Xanh", "Chuỗi bán lẻ thực phẩm và hàng tiêu dùng", "Trợ lý Phân tích Chuỗi cung ứng", "Dữ liệu vận hành theo nhóm hàng tươi sống và đồ khô",
             "Cua_Hang | Tinh | Nhom_Hang | Ty_Le_Hao_Hut | So_Hoa_Don | Doanh_Thu_Tr | Gia_Von_Tr",
             "BHX-11 | Binh Duong | Thuc pham tuoi | 4.5% | 1850 | 1850 | 1480\nBHX-11 | Binh Duong | Hang tieu dung | 0.8% | 1420 | 2130 | 1640\nBHX-12 | TP HCM | Thuc pham tuoi | 5.2% | 2400 | 2640 | 2112\nBHX-12 | TP HCM | Hang tieu dung | 0.6% | 1950 | 3120 | 2371\nBHX-13 | Dong Nai | Thuc pham tuoi | 3.8% | 1600 | 1520 | 1216\nBHX-13 | Dong Nai | Hang tieu dung | 1.1% | 1250 | 1750 | 1347",
             "Tính biên lợi nhuận gộp từng nhóm; dùng AVERAGEIFS tính tỷ lệ hao hụt trung bình theo tỉnh; lập công thức IFERROR kiểm soát tính toán"),
            ("WinMart", "Hệ thống siêu thị và cửa hàng tiện ích", "Chuyên viên Kế hoạch Tài chính", "Hiệu quả kinh doanh theo mô hình WinMart và WinMart+",
             "Diem_Ban | Mo_Hinh | Khu_Vuc | Don_Hang | Doanh_Thu_Tr | Chi_Phi_Thue_Tr | Chi_Phi_Khac_Tr",
             "WM-01 | Sieu thi | Ha Noi | 4500 | 6750 | 450 | 600\nWM-02 | WinMart+ | Ha Noi | 1200 | 1440 | 60 | 90\nWM-03 | WinMart+ | Ha Noi | 1100 | 1320 | 55 | 85\nWM-04 | Sieu thi | TP HCM | 5800 | 9280 | 620 | 850\nWM-05 | WinMart+ | TP HCM | 1450 | 1885 | 75 | 110\nWM-06 | WinMart+ | TP HCM | 1300 | 1560 | 70 | 95",
             "So sánh hiệu quả tỷ suất lợi nhuận sau chi phí mặt bằng giữa Siêu thị lớn và Cửa hàng tiện ích; dùng SUMIFS và COUNTIFS tổng hợp"),
        ]
    },
    "10": {
        "folder": "Session 10 - Trực quan hoá dữ liệu",
        "title": "Trực quan hoá dữ liệu",
        "tech_focus": "Google Sheets, chọn dạng biểu đồ chuẩn (Column, Bar, Line, Pie/Donut), nguyên tắc Chart Junk, thiết lập và tùy chỉnh bằng Chart Editor",
        "tasks_pool": [
            ("Sunhouse Mall (Shopee)", "Gia dụng nhà bếp chính hãng", "Chuyên viên Trực quan hóa Dữ liệu", "Số liệu chiến dịch Mega Sale theo ngành hàng",
             "Thang | Nhom_SanPham | Doanh_Thu_Trieu | Chi_Phi_QC_Trieu | Ty_Le_Hoan_Tra",
             "Thang 1 | Noi chien khong dau | 1450 | 145 | 2.1%\nThang 1 | Chao chong dinh | 820 | 65 | 1.2%\nThang 1 | May loc nuoc | 2100 | 250 | 3.5%\nThang 2 | Noi chien khong dau | 1680 | 180 | 2.4%\nThang 2 | Chao chong dinh | 750 | 55 | 1.0%\nThang 2 | May loc nuoc | 1950 | 220 | 3.1%\nThang 3 | Noi chien khong dau | 2250 | 270 | 2.8%\nThang 3 | Chao chong dinh | 910 | 70 | 1.1%\nThang 3 | May loc nuoc | 2400 | 310 | 3.8%",
             "Lựa chọn biểu đồ Cột nhóm so sánh doanh thu; vẽ biểu đồ Đường thể hiện xu hướng; áp dụng nguyên tắc Action Title và bỏ Chart Junk"),
            ("Lock&Lock VN", "Đồ gia dụng và đời sống cao cấp", "Trợ lý Phân tích Thương hiệu", "Cơ cấu doanh số theo kênh phân phối",
             "Kenh_Phan_Phoi | Quy_1_Tr | Quy_2_Tr | Quy_3_Tr | Ty_Trong_Q3",
             "Cua hang Flagship | 4200 | 4500 | 4800 | 32.0%\nShopee Mall | 3800 | 4400 | 5100 | 34.0%\nLazada Mall | 2100 | 2200 | 2400 | 16.0%\nTikTok Shop | 950 | 1600 | 2700 | 18.0%",
             "Vẽ biểu đồ Thanh ngang (Bar chart) so sánh kênh; vẽ biểu đồ Tròn/Donut thể hiện cơ cấu Quý 3 (tối đa 4 lát cắt chuẩn mực); định dạng màu nhấn"),
            ("Kangaroo", "Thiết bị lọc nước và gia dụng", "Chuyên viên Báo cáo Điều hành", "Hiệu quả chiến dịch Hè và Thu",
             "Khu_Vuc | San_Pham_Chu_Luc | Doanh_Thu_Mua_He | Doanh_Thu_Mua_Thu | Tyle_Dat_KPI",
             "Mien Bac | May loc nuoc RO | 6500 | 5200 | 108%\nMien Bac | Quat lam mat | 4200 | 1800 | 95%\nMien Trung | May loc nuoc RO | 3800 | 3100 | 102%\nMien Trung | Quat lam mat | 2400 | 900 | 88%\nMien Nam | May loc nuoc RO | 5900 | 5400 | 105%\nMien Nam | Quat lam mat | 3100 | 2200 | 98%",
             "Thiết lập biểu đồ Cột chồng (Stacked Column) so sánh doanh thu 2 mùa; cấu hình màu sắc thương hiệu và bật Data Labels"),
        ]
    },
    "11": {
        "folder": "Session 11 - Thực hành trực quan hoá dữ liệu",
        "title": "Thực hành trực quan hoá dữ liệu",
        "tech_focus": "Google Sheets, phối hợp Pivot Table và nhiều dạng biểu đồ, bố trí trang báo cáo Dashboard 1 màn hình chuẩn mực",
        "tasks_pool": [
            ("Sunhouse Mall (Shopee)", "Gia dụng và thiết bị gia đình", "Trưởng nhóm Báo cáo Kinh doanh Số", "Toàn bộ dữ liệu 4 quý theo danh mục sản phẩm",
             "Quy | Danh_Muc | Don_Hang | Doanh_Thu_Tr | Chi_Phi_Tr | Rating_Sao",
             "Q1 | Noi chao | 5200 | 4160 | 3328 | 4.8\nQ1 | Thiet bi bep | 3100 | 6200 | 4960 | 4.7\nQ2 | Noi chao | 6100 | 4880 | 3904 | 4.8\nQ2 | Thiet bi bep | 3800 | 7600 | 6080 | 4.6\nQ3 | Noi chao | 5800 | 4640 | 3712 | 4.7\nQ3 | Thiet bi bep | 4200 | 8400 | 6720 | 4.6\nQ4 | Noi chao | 8400 | 6720 | 5376 | 4.9\nQ4 | Thiet bi bep | 5900 | 11800 | 9440 | 4.7",
             "Tạo Pivot Table tổng hợp theo Quý x Danh mục; vẽ biểu đồ Combo (Doanh thu cột + Rating đường); thiết kế Dashboard 1 màn hình có thẻ KPI"),
            ("Philips Gia Dụng", "Thiết bị điện tử tiêu dùng gia đình", "Chuyên viên Trực quan Bán lẻ", "Bảng theo dõi bán hàng Omni-channel",
             "Thang | Kenh | San_Pham | So_Luong | Doanh_So_Tr | Khach_Danh_Gia",
             "Thang 1 | Sieu thi | Noi com dien tu | 450 | 1125 | 4.8\nThang 1 | Online | Noi com dien tu | 620 | 1550 | 4.6\nThang 2 | Sieu thi | Noi com dien tu | 420 | 1050 | 4.7\nThang 2 | Online | Noi com dien tu | 710 | 1775 | 4.7\nThang 3 | Sieu thi | Noi com dien tu | 480 | 1200 | 4.8\nThang 3 | Online | Noi com dien tu | 890 | 2225 | 4.5",
             "Tạo bảng Pivot so sánh 2 kênh; vẽ biểu đồ Line thể hiện bước nhảy doanh số kênh Online; định dạng Dashboard sạch sẽ"),
            ("Tefal Việt Nam", "Đồ dùng nhà bếp cao cấp", "Trợ lý Phân tích Điều hành", "Báo cáo đóng góp doanh số chuỗi đại lý",
             "Dai_Ly | Khu_Vuc | Chi_Tieu_Quy | Doanh_So_Dat | Tyle_Hoan_Thanh",
             "Nguyen Kim | Toan quoc | 8000 | 8400 | 105%\nDien May Xanh | Toan quoc | 12000 | 13200 | 110%\nCho Lon | Mien Nam | 6500 | 6175 | 95%\nMediaMart | Mien Bac | 5500 | 5775 | 105%",
             "Vẽ biểu đồ Thanh so sánh tỷ lệ hoàn thành; làm nổi bật đại lý vượt chỉ tiêu bằng màu xanh lá; tổ chức layout báo cáo"),
        ]
    },
    "12": {
        "folder": "Session 12 - Kỹ năng kể chuyện với dữ liệu",
        "title": "Kỹ năng kể chuyện với dữ liệu",
        "tech_focus": "Google Sheets, cấu trúc Data Storytelling 4 phần (Context - Observation - Insight - Recommendation), kỹ thuật Action Title, tránh bẫy Correlation vs Causation",
        "tasks_pool": [
            ("The Coffee House", "Chuỗi cà phê và không gian trải nghiệm", "Chuyên viên Kể chuyện Dữ liệu", "Khảo sát tần suất quay lại của hội viên app The Coffee House",
             "Phan_Khuc | Luot_Hoi_Vien | Tan_Suat_Thang | AOV_Dong | Ty_Le_Roi_Bo",
             "Moi dang ky | 25000 | 1.4 | 48000 | 42%\nThanh vien Than thiet | 42000 | 3.8 | 62000 | 18%\nThanh vien VIP | 15000 | 8.5 | 85000 | 6%\nKhach mua tai quay | 68000 | 1.1 | 42000 | 65%",
             "Phân biệt Observation (khách tại quầy rời bỏ 65%) với Insight (thiếu ưu đãi tích điểm tức thì); viết bài thuyết trình 4 phần theo cấu trúc Bối cảnh - Phát hiện - Insight - Đề xuất"),
            ("Phúc Long", "Chuỗi trà và cà phê cao cấp", "Trợ lý Phân tích Chiến lược", "Hiệu quả ra mắt dòng sản phẩm Trà sữa Mới",
             "Khu_Vuc | Gio_Ban | Doanh_Thu_Tra | Doanh_Thu_CaPhe | So_Phan_Nan_Giao_Tre",
             "Trung tam Q1 | 07:00 - 10:00 | 8500000 | 18500000 | 4\nTrung tam Q1 | 12:00 - 15:00 | 24500000 | 6200000 | 18\nKhu van phong Q7 | 07:00 - 10:00 | 6200000 | 14200000 | 2\nKhu van phong Q7 | 12:00 - 15:00 | 19800000 | 5100000 | 15",
             "Phân tích mối quan hệ giữa giờ bán, doanh thu và phàn nàn giao trễ; tránh kết luận vội vàng; xây dựng câu chuyện thuyết phục giám đốc vận hành"),
            ("Katinat", "Chuỗi đồ uống phong cách giới trẻ", "Chuyên viên Phân tích Trải nghiệm Khách hàng", "Hành vi đặt hàng qua App giao đồ ăn",
             "Nen_Tang | Don_Giao_Thanh_Cong | AOV_Nghin | Ty_Le_Giam_Gia | Ty_Le_Mua_Lai_30Ngay",
             "ShopeeFood | 45000 | 85 | 22% | 28%\nGrabFood | 52000 | 92 | 18% | 34%\nBaemin/Khac | 12000 | 78 | 25% | 19%\nApp Katinat | 18000 | 110 | 10% | 52%",
             "Kể câu chuyện về sự khác biệt giữa kênh trung gian (khuyến mãi cao, trung thành thấp) và App chính chủ; đề xuất chiến lược phân bổ ngân sách marketing"),
        ]
    },
    "13": {
        "folder": "Session 13 - Thực hành giải quyết bài toán kinh doanh",
        "title": "Thực hành giải quyết bài toán kinh doanh",
        "tech_focus": "Google Sheets, quy trình phân tích bài toán kinh doanh end-to-end (Xác định câu hỏi -> Làm sạch -> Pivot Table -> Biểu đồ -> Data Storytelling)",
        "tasks_pool": [
            ("CellphoneS", "Bán lẻ công nghệ đa kênh", "Trưởng dự án Phân tích Dữ liệu", "Bài toán tối ưu hóa danh mục phụ kiện và dịch vụ bảo hành",
             "Ma_Don | Nhom_Phu_Kien | Kenh | Doanh_Thu_K | Chi_Phi_Hang_K | Bao_Hanh_Kem",
             "CP-01 | Tai nghe Bluetooth | Online | 850 | 510 | Co\nCP-02 | Cap sac nhanh | Truc tiep | 250 | 100 | Khong\nCP-03 | Op lung cao cap | Truc tiep | 180 | 60 | Khong\nCP-04 | Pin sac du phong | Online | 620 | 380 | Co\nCP-05 | Tai nghe Bluetooth | Truc tiep | 850 | 510 | Co\nCP-06 | Dong ho thong minh | Online | 2200 | 1650 | Co\nCP-07 | Cap sac nhanh | Online | 250 | 100 | Khong",
             "Thực hiện toàn bộ quy trình: lọc sạch dữ liệu thô; tạo Pivot Table so sánh lợi nhuận nhóm phụ kiện có/không bảo hành; vẽ biểu đồ; viết khuyến nghị"),
            ("Hoàng Hà Mobile", "Hệ thống điện thoại giá tốt", "Chuyên viên Phân tích Hoạt động", "Bài toán cạnh tranh giá và dịch vụ đổi máy cũ",
             "Chi_Nhanh | Dong_May | May_Cu_Thu_Doi | Doanh_Thu_May_Moi_Tr | Tro_Gia_Thu_Doi_Tr",
             "Ha Noi - Cau Giay | iPhone 15 Series | Co | 320 | 25\nHa Noi - Cau Giay | Android Flagship | Khong | 180 | 0\nTP HCM - Quan 10 | iPhone 15 Series | Co | 450 | 38\nTP HCM - Quan 10 | Android Flagship | Co | 210 | 18\nDa Nang | iPhone 15 Series | Khong | 190 | 0",
             "Đo lường tác động của chính sách 'Thu cũ đổi mới' lên doanh thu máy mới; lập bảng phân tích ROI trợ giá; đề xuất mở rộng chính sách"),
            ("Di Động Việt", "Hệ thống bán lẻ thiết bị số", "Trợ lý Điều hành Kinh doanh", "Bài toán chi phí vận hành cửa hàng mặt phố vs trung tâm thương mại",
             "Cua_Hang | Vi_Tri | Dien_Tich_m2 | Doanh_Thu_Thang_Tr | Tien_Thue_Thang_Tr | Luot_Khach",
             "DDV-01 | Mat pho lon | 120 | 1850 | 150 | 3200\nDDV-02 | Trung tam thuong mai | 80 | 1420 | 180 | 4500\nDDV-03 | Mat pho quan | 90 | 980 | 75 | 1900\nDDV-04 | Trung tam thuong mai | 100 | 1950 | 220 | 5800",
             "Tính doanh thu trên mỗi m2 diện tích; tính chi phí thuê trên mỗi lượt khách; xác định mô hình mặt bằng sinh lời vượt trội"),
        ]
    },
    "14": {
        "folder": "Session 14 - Thuyết trình",
        "title": "Thuyết trình",
        "tech_focus": "Google Sheets, hoàn thiện báo cáo phân tích tổng thể cuối môn, đóng gói Executive Summary, bảo vệ đề xuất và kế hoạch hành động",
        "tasks_pool": [
            ("PNJ (Vàng bạc Đá quý Phú Nhuận)", "Bán lẻ trang sức cao cấp", "Trưởng nhóm Phân tích Bán lẻ", "Báo cáo điều hành kết quả mùa cưới và mùa lễ hội",
             "Bo_Suu_Tap | Khu_Vuc | Kenh_Ban | Doanh_Thu_Ty | Bien_Loi_Nhuan | Khach_Moi_Pct",
             "Trang suc Cuoi Vang | Mien Bac | Truc tiep | 18.5 | 28.5% | 35%\nTrang suc Cuoi Vang | Mien Nam | Truc tiep | 26.2 | 29.0% | 42%\nTrang suc Kim cuong | Mien Bac | Truc tiep | 32.0 | 36.5% | 22%\nTrang suc Kim cuong | Mien Nam | Truc tiep | 44.5 | 37.2% | 28%\nTrang suc Bac Style | Toan quoc | Online | 8.9 | 45.0% | 68%\nTrang suc Vang Y | Mien Nam | Truc tiep | 15.4 | 31.0% | 25%",
             "Tổng hợp toàn bộ chỉ số; thiết kế Dashboard điều hành 4 biểu đồ; viết báo cáo Executive Summary 1 trang cho Ban Tổng Giám đốc; bảo vệ giải pháp"),
            ("DOJI", "Tập đoàn Vàng bạc Đá quý", "Chuyên viên Kế hoạch Chiến lược", "Báo cáo tối ưu danh mục sản phẩm quà tặng vàng",
             "Dong_San_Pham | Kenh | Khach_Hang | Doanh_Thu_Ty | Chi_Phi_SX_Ty | Chi_Phi_MKT_Ty",
             "Vang mieng ep vi | Truc tiep | Dai chung | 85.0 | 83.2 | 0.5\nQua tang my nghe mạ vang | Doanh nghiep | B2B | 24.5 | 15.8 | 1.8\nTrang suc da mau | Truc tiep | Trung luu | 38.0 | 24.0 | 3.2\nTrang suc kim cuong | Truc tiep | Thuong luu | 52.0 | 33.5 | 4.5",
             "Đánh giá đóng góp lợi nhuận từng dòng sản phẩm; phân tích hiệu quả kênh B2B vs B2C; chuẩn bị cấu trúc slide thuyết trình phản biện"),
            ("Bảo Tín Minh Châu", "Thương hiệu vàng truyền thống và hiện đại", "Trợ lý Phân tích Thị trường", "Báo cáo số hóa quy trình tiếp cận khách hàng trẻ",
             "Nhom_Tuoi | Kenh_Tiep_Can | San_Pham_Quan_Tam | Doanh_Thu_Ty | Ty_Le_Chuyen_Doi",
             "18 - 25 | TikTok / Mạng xã hội | Nhan bac & Vang nhe | 6.8 | 2.8%\n26 - 35 | Google / Website | Nhan cuoi & Vang tich luy | 28.5 | 4.5%\n36 - 50 | Cua hang truyen thong | Vang mieng & Trang suc vang ta | 65.0 | 18.2%\nTren 50 | Truyen mieng / Nguoi quen | Vang nhan tron tron | 42.0 | 25.0%",
             "Phân tích sự dịch chuyển hành vi giữa các thế hệ; xây dựng kịch bản thuyết trình đề xuất chiến lược tiếp cận nhóm khách hàng trẻ"),
        ]
    }
}

BTVN_TEMPLATE = """# Bài tập về nhà: {task_title}

## 1. Thông tin bài tập
- **Mã bài tập:** {exercise_code}
- **Học phần:** DA101 - Data Analyst Foundation
- **Session:** {session_folder}
- **Mức độ:** {level_label}
- **Thời gian làm bài dự kiến:** {duration}
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
{enterprise} ({industry}) là một trong những thương hiệu tiêu biểu trên thị trường Việt Nam hiện nay. Để duy trì hiệu quả hoạt động và nâng cao năng lực cạnh tranh trong kỷ nguyên số, doanh nghiệp liên tục theo dõi và phân tích các chỉ số vận hành thông qua công cụ Google Sheets.

## 3. Tình huống
Trong vai trò {role} tại {enterprise}, bạn được giao xử lý bài toán: {situation_desc}. Bài toán đòi hỏi bạn phải vận dụng các kỹ thuật phân tích dữ liệu trên Google Sheets để làm sạch, tính toán, rút ra kết luận logic và đề xuất hành động thực tiễn cho bộ phận quản lý.

## 4. Dữ liệu / Thông tin đầu vào
Bảng số liệu hoạt động thực tế tại {enterprise} phục vụ bài tập (sao chép trực tiếp vào trang tính Google Sheets để xử lý):

| {table_header} |
| {table_divider} |
{table_rows}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
{task_items}

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo Markdown (dung lượng **{word_count}**) đính kèm liên kết Google Sheets (thiết lập quyền xem *Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm gồm 3 phần:**
  1. Bảng số liệu đã được tổ chức/tính toán/làm sạch hoàn chỉnh trên Google Sheets.
  2. Báo cáo phân tích trả lời đầy đủ {num_tasks} nhiệm vụ được giao kèm công thức và số liệu minh chứng.
  3. Nhận xét đánh giá chuyên môn và đề xuất giải pháp hành động cụ thể cho ban quản lý doanh nghiệp.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%).

- **Thao tác kỹ thuật và công thức trên Google Sheets (35% - 3.5 điểm):**
  - Vận dụng đúng và chính xác các tính năng/công thức theo yêu cầu bài học (như hàm lọc, làm sạch chuỗi, ngày tháng, hàm điều kiện, bảng Pivot Table hoặc biểu đồ) (2.0 điểm).
  - Bảng tính Google Sheets được tổ chức khoa học, có khóa cố định vùng tham chiếu khi cần, không phát sinh lỗi công thức (#REF!, #VALUE!, #DIV/0!) (1.5 điểm).
- **Độ chính xác và tính đầy đủ của kết quả phân tích (35% - 3.5 điểm):**
  - Tính toán và tổng hợp chính xác 100% các giá trị số liệu nghiệp vụ theo từng nhiệm vụ được giao (2.0 điểm).
  - Có đối chiếu, so sánh đa chiều giữa các nhóm/kênh/thời kỳ để làm nổi bật sự khác biệt và xu hướng (1.5 điểm).
- **Chất lượng nhận định và tính thực tiễn của đề xuất (20% - 2.0 điểm):**
  - Nhận định chỉ rõ nguyên nhân cốt lõi đằng sau số liệu (Insight), phân biệt rõ với việc chỉ đọc lại các con số bề mặt (Observation) (1.0 điểm).
  - Đề xuất giải pháp hành động bám sát thực tế bối cảnh {enterprise}, có tính khả thi và đo lường được (1.0 điểm).
- **Hình thức trình bày và văn phong học thuật (10% - 1.0 điểm):**
  - Đạt chuẩn dung lượng quy định ({word_count}), bố cục mạch lạc, không mắc lỗi chính tả hay định dạng (0.5 điểm).
  - Liên kết Google Sheets hợp lệ, mở xem được, có đặt tên trang tính (sheet) rõ ràng theo từng bước (0.5 điểm).
"""

def generate_task_items(session_key, level_key, ent, focus_note, num_tasks):
    items = []
    if num_tasks == 3:
        items.append(f"1. Sao chép bảng dữ liệu vào Google Sheets (tab `01_Raw_Data`), kiểm tra cấu trúc bảng và thực hiện thao tác kỹ thuật nền tảng: {focus_note.split(';')[0]}.")
        items.append(f"2. Áp dụng các công thức / tính năng Google Sheets cần thiết để xử lý và tổng hợp số liệu theo yêu cầu quản trị của {ent}; kiểm tra tính toàn vẹn của kết quả.")
        items.append(f"3. Dựa trên kết quả tính toán, rút ra ít nhất 02 nhận định then chốt về xu hướng hoặc điểm bất thường; đề xuất 01 giải pháp hành động thực tế cho ban quản lý {ent}.")
    else:
        items.append(f"1. Tiếp nhận dữ liệu, sao chép vào Google Sheets (tab `01_Raw_Data`) và nhân bản sang tab xử lý; thiết lập môi trường bảng tính chuẩn mực (cố định tiêu đề, kiểm tra định dạng dữ liệu).")
        items.append(f"2. Thực thi chuỗi thao tác kỹ thuật và công thức trọng tâm: {focus_note}; tạo các cột chỉ số/bảng tổng hợp trung gian phục vụ phân tích.")
        items.append(f"3. Phân tích đối chiếu chuyên sâu kết quả đạt được giữa các nhóm/kênh/thời kỳ; chỉ ra điểm nghẽn vận hành hoặc cơ hội kinh doanh nổi bật.")
        items.append(f"4. Đóng gói sản phẩm phân tích thành khuyến nghị quản trị 4 phần (Bối cảnh - Phát hiện - Insight - Đề xuất giải pháp kèm kế hoạch hành động 30 ngày) cho {ent}.")
    return "\n".join(items)

def main():
    total_created = 0
    for s_key, s_info in SESSION_DATA.items():
        s_folder = s_info["folder"]
        out_dir = os.path.join(COURSE_ROOT, s_folder, "BTVN")
        os.makedirs(out_dir, exist_ok=True)
        
        pools = s_info["tasks_pool"]
        
        for m_idx, m_key in enumerate(["M1", "M2", "M3", "M4", "M5"], 1):
            level_label, duration, word_count, num_tasks = LEVEL_CONFIG[m_key]
            
            for bt_idx, bt_key in enumerate(["BT1", "BT2", "BT3"]):
                pool_item = pools[bt_idx % len(pools)]
                ent, ind, role, sit_desc, raw_header, raw_rows, focus_note = pool_item
                
                ex_code = f"DA101_S{s_key}_BTVN_{m_key}_{bt_key}"
                file_name = f"{ex_code}.md"
                file_path = os.path.join(out_dir, file_name)
                
                header_cols = [c.strip() for c in raw_header.split("|")]
                div_cols = [":---" if i == 0 else ":---:" for i in range(len(header_cols))]
                table_header = " | ".join(header_cols)
                table_divider = " | ".join(div_cols)
                
                table_lines = []
                for row_line in raw_rows.strip().split("\n"):
                    if row_line.strip():
                        r_cols = [c.strip() for c in row_line.split("|")]
                        table_lines.append("| " + " | ".join(r_cols) + " |")
                table_rows = "\n".join(table_lines)
                
                task_title = f"{focus_note.split(';')[0]} tại {ent}"
                task_items = generate_task_items(s_key, m_key, ent, focus_note, num_tasks)
                
                content = BTVN_TEMPLATE.format(
                    task_title=task_title,
                    exercise_code=ex_code,
                    session_folder=s_folder,
                    level_label=level_label,
                    duration=duration,
                    word_count=word_count,
                    enterprise=ent,
                    industry=ind,
                    role=role,
                    situation_desc=sit_desc,
                    table_header=table_header,
                    table_divider=table_divider,
                    table_rows=table_rows,
                    task_items=task_items,
                    num_tasks=num_tasks
                )
                
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content.strip() + "\n")
                total_created += 1
                
        print(f"Session {s_key}: Generated 15 BTVN files successfully.")
        
    print(f"\nTotal BTVN files generated: {total_created}")

if __name__ == "__main__":
    main()
