# -*- coding: utf-8 -*-
"""Generate 15 bespoke BTVN files for DA101 Session 01."""

from btvn_common import write_session_btvn

SESSION_FOLDER = "Session 01 - Tổng quan về phân tích dữ liệu"
SESSION_NUM = "01"
SESSION_NAME = "Tổng quan về phân tích dữ liệu"

ITEMS = [
    # ==================== M1 ====================
    {
        "level": "M1",
        "bt": "BT1",
        "time_min": 35,
        "title": "Phân biệt Data, Information và Insight từ nhật ký bán hàng tại Highlands Coffee",
        "context": (
            "Highlands Coffee vận hành hơn 700 cửa hàng tại Việt Nam với hệ thống máy bán hàng POS ghi nhận từng hóa đơn theo khung giờ, nhóm đồ uống và hình thức dùng tại chỗ hay mang đi. "
            "Tại chi nhánh Cầu Giấy (Hà Nội), quản lý cửa hàng nhận thấy doanh thu khung giờ chiều có dấu hiệu biến động nhưng đội ngũ mới chỉ lưu lại danh sách giao dịch thô chưa qua phân loại."
        ),
        "situation": (
            "Bạn là Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern) được quản lý chi nhánh Highlands Coffee Cầu Giấy giao kiểm tra bảng nhật ký 10 giao dịch mẫu trong ngày thứ Năm. "
            "Quản lý đang nhầm lẫn giữa các con số giao dịch rời rạc (Data), thông tin đã tổng hợp (Information) và nhận định hành động (Insight), dẫn đến việc phân bổ nhân sự pha chế chưa hợp lý."
        ),
        "data_intro": (
            "Bảng nhật ký giao dịch mẫu trích xuất từ hệ thống POS chi nhánh Highlands Coffee Cầu Giấy ngày 13/03/2025 (sao chép trực tiếp vào Google Sheets để phân loại và sắp xếp):"
        ),
        "data_table": """| Ma_HD | Khung_Gio | Nhom_San_Pham | Kenh_Ban | So_Ly | Doanh_Thu_VND | Ghi_Chu_Khach_Hang |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| HL-001 | 07:30 - 09:00 | Phin Sua Da | Tai cho | 2 | 78000 | Phuc vu nhanh |
| HL-002 | 07:30 - 09:00 | Freeze Tra Xanh | Mang di | 1 | 55000 | Hoi ngot |
| HL-003 | 12:00 - 14:00 | Tra Sen Vang | Giao hang App | 3 | 165000 | Cho giao hang lau 25 phut |
| HL-004 | 12:00 - 14:00 | Phin Sua Da | Giao hang App | 2 | 78000 | Giao tre, da tan nhieu |
| HL-005 | 14:00 - 16:00 | Freeze Tra Xanh | Tai cho | 2 | 110000 | Khong gian yen tinh |
| HL-006 | 14:00 - 16:00 | Tra Sen Vang | Giao hang App | 4 | 220000 | Thieu ong hut giay |
| HL-007 | 16:00 - 18:00 | Phin Sua Da | Mang di | 1 | 39000 | Nhanh gon |
| HL-008 | 16:00 - 18:00 | Freeze Tra Xanh | Giao hang App | 3 | 165000 | Giao cham gio cao diem |
| HL-009 | 18:00 - 20:00 | Tra Sen Vang | Tai cho | 2 | 110000 | Nhan vien than thien |
| HL-010 | 18:00 - 20:00 | Phin Sua Da | Tai cho | 1 | 39000 | Ban sach se |""",
        "tasks": [
            "Sao chép bảng dữ liệu vào Google Sheets (đặt tên sheet `01_Data_POS`), thực hiện phân loại từng cột theo hai tiêu chí: **dữ liệu định lượng / định tính** và **có cấu trúc / phi cấu trúc**, đồng thời xác định nguồn dữ liệu (sơ cấp nội bộ hay thứ cấp).",
            "Sử dụng tính năng sắp xếp (`Data -> Sort range`) theo cột `Kenh_Ban` và `Doanh_Thu_VND` kết hợp hàm cơ bản (`=SUM()`, `=COUNT()`) để chuyển hóa dữ liệu thô thành ít nhất **3 phát biểu Information** (tổng doanh thu, tổng số ly, tỷ trọng doanh thu theo kênh `Giao hang App`).",
            "Từ các phát biểu Information và cột `Ghi_Chu_Khach_Hang`, rút ra **2 Insight ban đầu** về điểm nghẽn vận hành và xác định rõ **Bước 1 (Xác định vấn đề kinh doanh)** nếu triển khai quy trình phân tích dữ liệu 4 bước cho chi nhánh."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (dung lượng **450 - 600 từ**) đính kèm liên kết Google Sheets (chế độ *Anyone with the link - Viewer*).\n"
            "- **Cấu trúc báo cáo gồm 3 mục:** (1) Bảng phân loại 7 cột dữ liệu và nguồn thu thập; (2) 3 phát biểu Information kèm kết quả tính toán từ Google Sheets; (3) 2 Insight ban đầu và câu hỏi vấn đề kinh doanh cho Bước 1."
        ),
        "rubric": [
            {
                "name": "Phân loại chính xác kiểu dữ liệu và nguồn thu thập",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Phân biệt đúng 2 cột định lượng (`So_Ly`, `Doanh_Thu_VND`) và 5 cột định tính (`Ma_HD`, `Khung_Gio`, `Nhom_San_Pham`, `Kenh_Ban`, `Ghi_Chu_Khach_Hang`) (1.5 điểm).",
                    "Nhận diện đúng cột `Ghi_Chu_Khach_Hang` là dữ liệu phi cấu trúc dạng văn bản tự do và nguồn dữ liệu là dữ liệu sơ cấp nội bộ từ hệ thống POS (1.5 điểm)."
                ],
            },
            {
                "name": "Chuyển hóa Data thành Information bằng Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Tính chính xác tổng doanh thu bằng `=SUM(F2:F11)` đạt 1.059.000 VND và tổng số ly bằng `=SUM(E2:E11)` đạt 21 ly (1.5 điểm).",
                    "Tổng hợp đúng nhóm đơn `Giao hang App` gồm 4 đơn (12 ly, doanh thu 628.000 VND, chiếm 59,3% tổng doanh thu) sau khi sắp xếp bảng trên Google Sheets (2.0 điểm)."
                ],
            },
            {
                "name": "Rút ra Insight ban đầu và định nghĩa câu hỏi kinh doanh Bước 1",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Kết nối được dữ liệu định lượng (kênh App chiếm gần 60% doanh thu) với dữ liệu định tính (phàn nàn giao chậm, tan đá, thiếu ống hút ở khung 12:00-18:00) để hình thành Insight có giá trị hành động (1.5 điểm).",
                    "Đặt câu hỏi kinh doanh ở Bước 1 cụ thể, đo lường được (không chung chung kiểu 'làm sao bán chạy hơn') (1.0 điểm)."
                ],
            },
            {
                "name": "Trình bày báo cáo và tổ chức Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Đạt chuẩn dung lượng 450 - 600 từ, văn phong học thuật trung tính, không mắc lỗi chính tả (0.5 điểm).",
                    "Link Google Sheets mở xem được, bảng dữ liệu trình bày rõ ràng, có cột tính toán minh bạch (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M1",
        "bt": "BT2",
        "time_min": 40,
        "title": "Phân loại dữ liệu đơn hàng và xác định nguồn thu thập tại Coolmate",
        "context": (
            "Coolmate là thương hiệu thời trang nam bán trực tiếp đến người tiêu dùng (D2C) tại Việt Nam, bán hàng chủ yếu qua Website riêng, Shopee Mall và TikTok Shop. "
            "Mỗi ngày bộ phận Thương mại điện tử thu về hàng nghìn dòng thông tin về đơn hàng, phản hồi kích cỡ và lượt truy cập trang sản phẩm."
        ),
        "situation": (
            "Bạn là Nhân viên hỗ trợ vận hành dữ liệu tại Coolmate. Trưởng nhóm Bán hàng vừa xuất một bảng 10 đơn hàng dòng Áo thun Cotton Compact và yêu cầu bạn làm rõ đâu là dữ liệu thô (Data), đâu là thông tin tổng hợp (Information), đồng thời phân loại nguồn dữ liệu để chuẩn bị cho buổi họp tuần."
        ),
        "data_intro": (
            "Bảng 10 đơn hàng mẫu dòng Áo thun Cotton Compact của Coolmate trong tuần 1 tháng 04/2025 (copy vào Google Sheets để xử lý):"
        ),
        "data_table": """| Ma_Don | Kenh_Ban | Size | So_Luong | Gia_Tri_Don_VND | Trang_Thai | Ly_Do_Doi_Tra |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| CM-101 | Website | L | 2 | 398000 | Hoan thanh | Khong |
| CM-102 | Shopee Mall | M | 1 | 199000 | Hoan thanh | Khong |
| CM-103 | TikTok Shop | XL | 2 | 398000 | Yeu cau doi size | Ao hoi rong vai |
| CM-104 | Website | L | 3 | 597000 | Hoan thanh | Khong |
| CM-105 | TikTok Shop | M | 1 | 199000 | Yeu cau doi size | Form dai hon bang size |
| CM-106 | Shopee Mall | L | 2 | 398000 | Hoan thanh | Khong |
| CM-107 | TikTok Shop | XL | 1 | 199000 | Yeu cau doi size | Nham size khi xem livestream |
| CM-108 | Website | M | 2 | 398000 | Hoan thanh | Khong |
| CM-109 | Shopee Mall | XL | 1 | 199000 | Huy don | Doi y khong mua |
| CM-110 | TikTok Shop | L | 2 | 398000 | Hoan thanh | Khong |""",
        "tasks": [
            "Nhập bảng dữ liệu vào Google Sheets (`01_Coolmate_Orders`), phân loại 7 cột theo nhóm **định lượng / định tính** và **có cấu trúc / phi cấu trúc**, đồng thời chỉ rõ dữ liệu đến từ hệ thống nội bộ (Website OMS) hay nền tảng bên thứ ba (sàn TMĐT).",
            "Sắp xếp dữ liệu theo `Kenh_Ban` và `Trang_Thai`, sử dụng hàm `=SUM()`, `=COUNTA()` để lập **3 phát biểu Information** mô tả quy mô đơn hàng, tổng giá trị giao dịch và tỷ lệ đơn phát sinh `Yeu cau doi size`.",
            "Chuyển hóa 3 phát biểu Information trên thành **2 Insight ban đầu** giải thích vì sao kênh `TikTok Shop` có tỷ lệ đổi size cao và nêu rõ nội dung cần làm ở Bước 1 và Bước 2 của quy trình phân tích 4 bước."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 file báo cáo Markdown (**450 - 600 từ**) kèm đường dẫn Google Sheets ở chế độ xem.\n"
            "- **Nội dung bắt buộc:** (1) Bảng phân loại kiểu dữ liệu và nguồn dữ liệu; (2) Kết quả tính toán Information từ Google Sheets; (3) 2 Insight ban đầu và phạm vi Bước 1 - Bước 2 quy trình phân tích."
        ),
        "rubric": [
            {
                "name": "Phân loại kiểu dữ liệu và nguồn thu thập",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Xác định đúng `So_Luong`, `Gia_Tri_Don_VND` là định lượng; `Ma_Don`, `Kenh_Ban`, `Size`, `Trang_Thai`, `Ly_Do_Doi_Tra` là định tính (1.5 điểm).",
                    "Phân biệt được dữ liệu giao dịch sơ cấp từ Website nội bộ với dữ liệu xuất từ sàn TMĐT (Shopee Mall, TikTok Shop) và nhận diện `Ly_Do_Doi_Tra` là văn bản phi cấu trúc (1.5 điểm)."
                ],
            },
            {
                "name": "Tổng hợp Information chính xác trên Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Dùng `=COUNTA(A2:A11)` xác nhận 10 đơn hàng và `=SUM(E2:E11)` tính tổng giá trị đơn là 3.383.000 VND (1.5 điểm).",
                    "Xác định chính xác 3/10 đơn (30%) có trạng thái `Yeu cau doi size` và 100% số đơn đổi size này tập trung ở kênh `TikTok Shop` (3/4 đơn của kênh, tương đương 75%) (2.0 điểm)."
                ],
            },
            {
                "name": "Rút ra Insight và vận dụng Bước 1 - Bước 2 quy trình phân tích",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Nêu được Insight gắn trực tiếp với bối cảnh mua nhanh qua livestream thiếu tư vấn bảng size chi tiết trên TikTok Shop (1.5 điểm).",
                    "Trình bày đúng vai trò Bước 1 (đặt câu hỏi giảm tỷ lệ đổi size trên TikTok Shop) và Bước 2 (thu thập thêm dữ liệu khung giờ livestream, chiều cao/cân nặng khách đặt) (1.0 điểm)."
                ],
            },
            {
                "name": "Quy chuẩn báo cáo và liên kết bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, diễn đạt rõ ràng, mạch lạc, đúng thuật ngữ chuyên ngành (0.5 điểm).",
                    "File Google Sheets trình bày gọn gàng, công thức hiển thị rõ ràng, truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M1",
        "bt": "BT3",
        "time_min": 35,
        "title": "Nhận diện dữ liệu thất thoát hàng tươi sống và áp dụng mô hình DIKW tại Bách Hóa Xanh",
        "context": (
            "Bách Hóa Xanh quản lý mạng lưới hơn 1.700 cửa hàng bán lẻ thực phẩm tươi sống và nhu yếu phẩm trên toàn quốc. "
            "Do đặc thù rau củ, thịt cá có hạn sử dụng ngắn trong ngày, việc theo dõi dữ liệu nhập - bán - hủy cuối ngày là yếu tố sống còn để kiểm soát biên lợi nhuận cửa hàng."
        ),
        "situation": (
            "Bạn là Trợ lý phân tích vận hành tại cụm cửa hàng Bách Hóa Xanh Quận Tân Phú (TP.HCM). Cửa hàng trưởng gửi cho bạn bảng ghi chép 10 lô hàng rau củ và thịt tươi trong ngày thứ Ba nhưng chỉ nhận xét cảm tính rằng 'hàng hủy khá nhiều'. Bạn cần biến bảng dữ liệu thô thành Information và Insight rõ ràng."
        ),
        "data_intro": (
            "Bảng theo dõi nhập - bán - hủy 10 lô hàng tươi sống ngày 18/03/2025 tại Bách Hóa Xanh Tân Phú (copy vào Google Sheets):"
        ),
        "data_table": """| Ma_Lo | Nhom_Hang | Ten_San_Pham | Nhap_Kg | Ban_Duoc_Kg | Huy_Cuoi_Ngay_Kg | Gia_Von_VND_Kg | Nguyen_Nhan_Ghi_Nhan |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| BHX-01 | Rau cu | Cai ngot | 30 | 28 | 2 | 18000 | Dap la cuoi chieu |
| BHX-02 | Rau cu | Xa lach lo lo | 20 | 12 | 8 | 35000 | Nhap du, heo nhanh |
| BHX-03 | Thit tuoi | Ba roi heo | 25 | 24 | 1 | 115000 | Dat muc tieu |
| BHX-04 | Thit tuoi | Uc ga phi le | 20 | 19 | 1 | 72000 | Dat muc tieu |
| BHX-05 | Trai cay | Dau tay Da Lat | 15 | 9 | 6 | 140000 | Kho bao quan kem, mem qua |
| BHX-06 | Trai cay | Cam sanh | 40 | 38 | 2 | 22000 | Hao hut nhe |
| BHX-07 | Rau cu | Bong cai xanh | 25 | 18 | 7 | 42000 | Giam suc mua buoi chieu |
| BHX-08 | Hai san | Ca dieu hong | 20 | 19 | 1 | 65000 | Dat muc tieu |
| BHX-09 | Trai cay | Nho khong hat | 12 | 7 | 5 | 130000 | Gia cao, it khach mua ngay thuong |
| BHX-10 | Rau cu | Ca chua | 35 | 33 | 2 | 20000 | Hao hut binh thuong |""",
        "tasks": [
            "Đưa bảng dữ liệu lên Google Sheets (`01_BHX_Fresh`), phân loại 8 cột theo **định lượng / định tính** và **có cấu trúc / phi cấu trúc**, đồng thời phân biệt nguồn dữ liệu hệ thống cân điện tử/ERP với ghi chép thủ công của nhân viên.",
            "Tạo cột phụ `Gia_Tri_Huy_VND` bằng công thức `=F2*G2` (số kg hủy nhân giá vốn/kg), sau đó dùng `=SUM()` và sắp xếp giảm dần theo `Gia_Tri_Huy_VND` để viết **3 phát biểu Information** về tổng sản lượng hủy, tổng giá trị thất thoát và nhóm hàng chiếm tỷ trọng thất thoát cao nhất.",
            "Từ kết quả Information và cột `Nguyen_Nhan_Ghi_Nhan`, đề xuất **2 Insight ban đầu** giúp cửa hàng trưởng điều chỉnh kế hoạch đặt hàng ngày thường và xác định mục tiêu ở Bước 1 của quy trình phân tích 4 bước."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) kèm liên kết Google Sheets (chế độ xem).\n"
            "- **Cấu trúc gồm 3 phần:** (1) Bảng phân loại dữ liệu và nguồn gốc; (2) Kết quả tính toán Information trên Google Sheets; (3) 2 Insight ban đầu và tuyên bố vấn đề Bước 1."
        ),
        "rubric": [
            {
                "name": "Phân loại dữ liệu và nhận diện nguồn thu thập",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Phân loại đúng 4 cột định lượng (`Nhap_Kg`, `Ban_Duoc_Kg`, `Huy_Cuoi_Ngay_Kg`, `Gia_Von_VND_Kg`) và 4 cột định tính (`Ma_Lo`, `Nhom_Hang`, `Ten_San_Pham`, `Nguyen_Nhan_Ghi_Nhan`) (1.5 điểm).",
                    "Nhận diện đúng `Nguyen_Nhan_Ghi_Nhan` là dữ liệu phi cấu trúc ghi nhận thủ công, còn dữ liệu nhập/bán/giá vốn là dữ liệu có cấu trúc từ hệ thống quản lý kho ERP/POS nội bộ (1.5 điểm)."
                ],
            },
            {
                "name": "Tính toán chính xác trên Google Sheets và lập Information",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Thiết lập đúng công thức `=F2*G2` cho 10 dòng và dùng `=SUM(I2:I11)` tính tổng giá trị hàng hủy đạt 2.496.000 VND trên tổng 35 kg hủy (1.5 điểm).",
                    "Sắp xếp đúng thứ tự giảm dần và chỉ ra 2 mặt hàng trái cây giá trị cao (`Dau tay Da Lat` 840.000 VND và `Nho khong hat` 650.000 VND) chiếm tới 1.490.000 VND (59,7% tổng giá trị hủy) dù chỉ chiếm 11/35 kg (2.0 điểm)."
                ],
            },
            {
                "name": "Hình thành Insight hành động và bài toán Bước 1",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Chỉ ra sự khác biệt giữa 'nhiều về khối lượng' (rau củ hủy 19 kg) và 'cao về thiệt hại tài chính' (trái cây cao cấp chiếm gần 60% tiền hủy) để rút ra Insight ưu tiên kiểm soát định mức nhập trái cây ngày thường (1.5 điểm).",
                    "Viết câu hỏi kinh doanh Bước 1 rõ đối tượng, phạm vi và chỉ tiêu cần tối ưu (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Báo cáo đúng dung lượng 450 - 600 từ, diễn đạt khách quan, không có từ ngữ cảm tính (0.5 điểm).",
                    "Link Google Sheets mở xem được, giữ nguyên công thức động `=F2*G2` và `=SUM()` (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M2 ====================
    {
        "level": "M2",
        "bt": "BT1",
        "time_min": 45,
        "title": "Đối chiếu dữ liệu đa nguồn và phát hiện khoảng trống dữ liệu tại Phúc Long Coffee & Tea",
        "context": (
            "Phúc Long Coffee & Tea phát triển song song chuỗi cửa hàng truyền thống (Flagship) và mô hình Kiosk đặt tại các siêu thị WinMart. "
            "Dữ liệu hoạt động hiện phân tán ở hai hệ thống: POS ghi nhận giao dịch tại quầy và biểu mẫu khảo sát QR dán trên hóa đơn ghi nhận mức độ hài lòng của khách hàng."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Kinh doanh tập sự tại Phúc Long. Trong tháng 03/2025, 6 cửa hàng khu vực TP.HCM có doanh thu biến động trái chiều nhưng điểm khảo sát hài lòng lại không khớp với bức tranh doanh thu. Quản lý vùng yêu cầu bạn đối chiếu 2 nguồn dữ liệu để chỉ ra khoảng trống dữ liệu (Data Gap) và bước chuyển hóa sang Insight."
        ),
        "data_intro": (
            "Bảng tổng hợp dữ liệu từ 2 nguồn (POS nội bộ và Khảo sát QR) của 6 điểm bán Phúc Long tháng 03/2025:"
        ),
        "data_table": """| Ma_CH | Loai_Mo_Hinh | So_Don_POS | Doanh_Thu_Trieu_VND | So_Luot_Khao_Sat_QR | Diem_Hai_Long_TB | Phan_Hoi_Noi_Bat |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| PL-Q1 | Flagship | 4200 | 315 | 18 | 4.8 | Khong gian dep |
| PL-Q3 | Flagship | 3800 | 274 | 145 | 3.6 | Cho do uong lau 15 phut |
| PL-BT | Flagship | 2950 | 212 | 120 | 3.9 | Tra dam vi, bai xe chat |
| PL-TD | Kiosk | 3100 | 148 | 12 | 4.9 | Tien loi khi di sieu thi |
| PL-GV | Kiosk | 2600 | 122 | 98 | 3.4 | Het topping tran chau trang |
| PL-Q7 | Flagship | 4500 | 351 | 210 | 4.5 | Nhan vien nhanh nhen |""",
        "tasks": [
            "Nhập bảng vào Google Sheets (`01_PL_MultiSource`), tạo thêm 2 cột tính toán bằng công thức: `Gia_Tri_TB_Don_VND` (`=D2*1000000/C2`) và `Ty_Le_Phan_Hoi_QR` (`=E2/C2`), đồng thời phân loại nguồn dữ liệu POS và nguồn Khảo sát QR (cấu trúc, độ tin cậy, tính chủ động).",
            "Phân tích bảng kết quả để chỉ ra ít nhất **2 khoảng trống dữ liệu (Data Gap)** hoặc sai lệch mẫu (Sampling Bias) khiến điểm hài lòng cao (`4.8` tại `PL-Q1` và `4.9` tại `PL-TD`) không đủ độ tin cậy để kết luận chất lượng dịch vụ vượt trội.",
            "Chuyển hóa các phát hiện định lượng và định tính thành **2 Insight kinh doanh** có căn cứ và đề xuất 3 trường dữ liệu mới cần bổ sung ở Bước 2 (Thu thập dữ liệu) của quy trình 4 bước."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) kèm đường dẫn Google Sheets ở chế độ xem.\n"
            "- **Cấu trúc gồm 3 phần:** (1) Phân tích đặc điểm 2 nguồn dữ liệu và kết quả 2 cột tính toán; (2) Luận giải Data Gap và sai lệch mẫu khảo sát; (3) 2 Insight kinh doanh và danh mục 3 trường dữ liệu cần thu thập bổ sung."
        ),
        "rubric": [
            {
                "name": "Thiết lập công thức tính chỉ số đối chiếu trên Google Sheets",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Tính chính xác `Gia_Tri_TB_Don_VND` bằng `=D2*1000000/C2` (Flagship dao động 71.864 - 78.000 VND/đơn; Kiosk đạt 46.923 - 47.742 VND/đơn) (1.5 điểm).",
                    "Tính đúng `Ty_Le_Phan_Hoi_QR` bằng `=E2/C2` định dạng phần trăm, phát hiện `PL-Q1` chỉ đạt 0,43% và `PL-TD` đạt 0,39%, thấp hơn rất nhiều so với `PL-Q7` (4,67%) hay `PL-BT` (4,07%) (1.5 điểm)."
                ],
            },
            {
                "name": "Phân tích Data Gap và độ tin cậy nguồn dữ liệu",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Chỉ ra sai lệch kích thước mẫu nhỏ tại `PL-Q1` (18/4.200 đơn) và `PL-TD` (12/3.100 đơn) làm giảm độ đại diện của điểm 4.8 - 4.9 (2.0 điểm).",
                    "Phát hiện khoảng trống dữ liệu vận hành quan trọng chưa có trong bảng (ví dụ: thời gian chờ pha chế thực tế theo phút, tỷ lệ hết nguyên liệu/topping theo ca, cơ cấu sản phẩm bán ra) (1.5 điểm)."
                ],
            },
            {
                "name": "Xây dựng Insight và đề xuất thu thập Bước 2",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Đưa ra 2 Insight bám sát mô hình Flagship vs Kiosk (ví dụ: giá trị đơn Kiosk thấp hơn ~38% nhưng lưu lượng ổn định; điểm nghẽn tồn kho topping tại `PL-GV` và tốc độ pha chế tại `PL-Q3` kéo tụt điểm hài lòng) (1.5 điểm).",
                    "Đề xuất 3 trường dữ liệu mới cụ thể, gắn đúng hệ thống thu thập (POS, kho, thời gian ra món) (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng trình bày báo cáo và bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Đúng dung lượng 450 - 600 từ, lập luận chặt chẽ, sử dụng số liệu dẫn chứng chính xác (0.5 điểm).",
                    "Google Sheets định dạng tiền tệ và phần trăm rõ ràng, giữ nguyên công thức (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M2",
        "bt": "BT2",
        "time_min": 40,
        "title": "Phân tích mâu thuẫn dữ liệu bán hàng trực tuyến và cửa hàng tại Juno",
        "context": (
            "Juno là thương hiệu giày và túi xách thời trang nữ nổi bật tại Việt Nam với hệ thống hơn 60 cửa hàng vật lý kết hợp kênh bán hàng trực tuyến. "
            "Trong chiến dịch Sale 8/3, đội Marketing tăng mạnh ngân sách quảng cáo sản phẩm giày cao gót và túi xách công sở nhưng hiệu quả giữa các khu vực rất không đồng đều."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dữ liệu bán lẻ tại Juno. Sau chiến dịch 8/3, báo cáo từ nhóm cửa hàng và nhóm chăm sóc khách hàng (CSKH) đưa ra hai nhận định trái ngược: nhóm bán hàng cho rằng mẫu túi xách bán tốt, trong khi nhóm CSKH ghi nhận nhiều khiếu nại. Bạn cần phân tích bảng dữ liệu hợp nhất để bóc tách sự thật."
        ),
        "data_intro": (
            "Bảng tổng hợp kết quả bán hàng và khiếu nại 8 mã sản phẩm chủ lực chiến dịch 8/3/2025 tại Juno:"
        ),
        "data_table": """| Ma_SP | Nhom_Hang | Kenh_Chinh | Luot_Xem_Web | So_Don_Ban | Doanh_Thu_Trieu_VND | So_Don_Hoan | Ghi_Chu_CSKH |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| JN-G01 | Giay cao got | Cua hang | 4500 | 320 | 176.0 | 8 | Khach thu vua size tai quay |
| JN-G02 | Giay cao got | Online | 12800 | 410 | 225.5 | 78 | Chat mui giay, lech bang size |
| JN-G03 | Giay bet | Cua hang | 3100 | 260 | 117.0 | 5 | Di em chan |
| JN-G04 | Giay bet | Online | 8900 | 305 | 137.3 | 19 | Dung mo ta |
| JN-T01 | Tui cong so | Online | 15200 | 480 | 336.0 | 92 | Mau thuc te dam hon anh web |
| JN-T02 | Tui cong so | Cua hang | 5200 | 290 | 203.0 | 6 | Khach hai long chat da |
| JN-T03 | Tui deo cheo | Online | 9400 | 275 | 151.3 | 14 | Dong goi can than |
| JN-T04 | Tui deo cheo | Cua hang | 2800 | 180 | 99.0 | 4 | Mau ma dep |""",
        "tasks": [
            "Đưa bảng dữ liệu lên Google Sheets (`01_Juno_Campaign`), tạo thêm 2 cột: `Ty_Le_Hoan_Don` (`=G2/E2`) và `Doanh_Thu_Thuc_Uoc_Tinh` (`=F2*(1-G2/E2)`), sau đó sắp xếp giảm dần theo `Ty_Le_Hoan_Don`.",
            "Phân tích nguyên nhân tạo ra mâu thuẫn giữa báo cáo doanh thu gộp và phản hồi CSKH dựa trên đối chiếu dữ liệu định lượng (`Doanh_Thu_Trieu_VND`, `Ty_Le_Hoan_Don`) và dữ liệu phi cấu trúc (`Ghi_Chu_CSKH`).",
            "Rút ra **2 Insight kinh doanh** trọng tâm cho nhóm sản phẩm Online và xác định các nguồn dữ liệu còn thiếu (Data Gap) cần thu thập thêm trước khi chạy chiến dịch tiếp theo."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem).\n"
            "- **Cấu trúc gồm 3 phần:** (1) Bảng kết quả tính toán trên Google Sheets; (2) Phân tích mâu thuẫn giữa doanh thu gộp và tỷ lệ hoàn đơn; (3) 2 Insight trọng tâm và danh mục dữ liệu cần bổ sung."
        ),
        "rubric": [
            {
                "name": "Tính toán và sắp xếp dữ liệu chính xác trên Google Sheets",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Áp dụng đúng công thức `=G2/E2` tính `Ty_Le_Hoan_Don`: `JN-T01` đạt 19,17% (92/480) và `JN-G02` đạt 19,02% (78/410), trong khi các mã tại cửa hàng chỉ dưới 2,6% (1.5 điểm).",
                    "Tính chính xác `Doanh_Thu_Thuc_Uoc_Tinh` bằng `=F2*(1-G2/E2)` và tổng hợp chênh lệch doanh thu bị mất do hoàn đơn (1.5 điểm)."
                ],
            },
            {
                "name": "Phân tích bản chất mâu thuẫn dữ liệu định lượng và định tính",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Giải thích rõ lý do hai bộ phận nhìn khác nhau: nhóm bán hàng chỉ nhìn `Doanh_Thu_Trieu_VND` gộp (`JN-T01` cao nhất 336 triệu), còn CSKH đối mặt với 170/226 đơn hoàn tập trung vào đúng 2 mã Online chủ lực (2.0 điểm).",
                    "Liên kết chính xác dữ liệu định tính (`Mau thuc te dam hon anh web`, `Chat mui giay, lech bang size`) với tỷ lệ hoàn gần 20% (1.5 điểm)."
                ],
            },
            {
                "name": "Đề xuất Insight và nhận diện khoảng trống dữ liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Rút ra 2 Insight khả thi gắn với việc chuẩn hóa hình ảnh thực tế và hướng dẫn đo chân/bảng size cho sản phẩm Online (1.5 điểm).",
                    "Chỉ ra ít nhất 2 nguồn dữ liệu bị thiếu (ví dụ: chi phí hoàn vận chuyển hai chiều, dữ liệu màu sắc/size chi tiết từng đơn hoàn, tỷ lệ chuyển đổi mua lại) (1.0 điểm)."
                ],
            },
            {
                "name": "Chuẩn mực trình bày và bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, bố cục sáng rõ, không dùng từ ngữ cảm tính (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, giữ nguyên công thức tính động (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M2",
        "bt": "BT3",
        "time_min": 45,
        "title": "Phân tích dữ liệu vận hành giao hàng và phát hiện điểm nghẽn bưu cục tại Giao Hàng Nhanh (GHN)",
        "context": (
            "Giao Hàng Nhanh (GHN) xử lý hàng triệu đơn hàng thương mại điện tử mỗi tuần thông qua mạng lưới bưu cục phân loại và đội ngũ shipper theo quận/huyện. "
            "Chất lượng cam kết thời gian giao hàng (SLA) và tỷ lệ giao thành công lần đầu là hai yếu tố quyết định việc giữ chân các chủ shop lớn."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích vận hành tập sự tại trung tâm điều phối GHN khu vực Hà Nội. Tuần vừa qua, chỉ số khiếu nại từ các shop thời trang tăng mạnh nhưng báo cáo tổng hợp toàn khu vực chỉ hiển thị số đơn tổng mà không chỉ rõ bưu cục nào gây nghẽn. Bạn cần đối chiếu dữ liệu 8 bưu cục để chuyển hóa Data thành Information và Insight."
        ),
        "data_intro": (
            "Dữ liệu hoạt động tuần 2 tháng 03/2025 của 8 bưu cục GHN tại Hà Nội trích từ hệ thống quản lý vận tải (TMS):"
        ),
        "data_table": """| Ma_Buu_Cuc | Quan_Huyen | So_Shipper | Tong_Don_Nhan | Don_Giao_Dung_Han | Don_Giao_That_Bai | Ghi_Nhan_Dieu_Phoi |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| GHN-CG | Cau Giay | 28 | 4480 | 4210 | 112 | On dinh |
| GHN-DD | Dong Da | 24 | 4560 | 3780 | 365 | Qua tai ca sang, nhieu don van phong |
| GHN-TX | Thanh Xuan | 22 | 3520 | 3310 | 95 | On dinh |
| GHN-HM | Hoang Mai | 20 | 4200 | 3360 | 420 | Thieu nhan su, dia ban ngo sau |
| GHN-LB | Long Bien | 18 | 2700 | 2592 | 54 | Ty le thanh cong cao |
| GHN-NTL | Nam Tu Liem | 25 | 4625 | 3885 | 370 | Nhieu chung cu lon, gui sanh lau |
| GHN-BD | Ba Dinh | 16 | 2480 | 2356 | 62 | On dinh |
| GHN-HD | Ha Dong | 26 | 4160 | 3870 | 145 | Tang nhe cuoi tuan |""",
        "tasks": [
            "Sao chép bảng dữ liệu vào Google Sheets (`01_GHN_Ops`), thiết lập 3 cột tính toán: `Don_Moi_Shipper` (`=D2/C2`), `Ty_Le_Dung_Han` (`=E2/D2`) và `Ty_Le_That_Bai` (`=F2/D2`), sau đó sắp xếp theo `Ty_Le_Dung_Han` tăng dần.",
            "Phân tích mối liên hệ giữa tải trọng công việc (`Don_Moi_Shipper`) với tỷ lệ giao đúng hạn và tỷ lệ giao thất bại; phân loại rõ loại dữ liệu và nguồn dữ liệu đang dùng (TMS có cấu trúc vs ghi chú điều phối phi cấu trúc).",
            "Rút ra **2 Insight vận hành** cho Giám đốc vùng Hà Nội và chỉ ra **3 khoảng trống dữ liệu** cần bổ sung ở Bước 2 (Thu thập dữ liệu) để xác định nguyên nhân giao thất bại thuộc về phía khách hàng hay năng lực shipper."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**450 - 600 từ**) kèm liên kết Google Sheets (chế độ xem).\n"
            "- **Cấu trúc báo cáo:** (1) Kết quả tính toán 3 cột chỉ số trên Google Sheets; (2) Phân tích tương quan tải trọng shipper và điểm nghẽn bưu cục; (3) 2 Insight vận hành và 3 Data Gap cần thu thập bổ sung."
        ),
        "rubric": [
            {
                "name": "Tính toán chính xác 3 cột chỉ số trên Google Sheets",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Thiết lập đúng công thức `=D2/C2`, `=E2/D2`, `=F2/D2` và định dạng phần trăm rõ ràng (1.5 điểm).",
                    "Nhận diện chính xác 3 bưu cục tải trọng cao nhất và tỷ lệ đúng hạn thấp nhất: `GHN-HM` (210 đơn/shipper, đúng hạn 80,0%, thất bại 10,0%), `GHN-DD` (190 đơn/shipper, đúng hạn 82,9%), `GHN-NTL` (185 đơn/shipper, đúng hạn 84,0%) (1.5 điểm)."
                ],
            },
            {
                "name": "Phân tích mối liên hệ định lượng và định tính",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Chỉ ra ngưỡng tải trọng an toàn (~150 - 160 đơn/shipper/tuần cho tỷ lệ đúng hạn trên 93%) so với nhóm quá tải (>= 185 đơn/shipper khiến tỷ lệ đúng hạn giảm dưới 85%) (2.0 điểm).",
                    "Kết hợp dữ liệu phi cấu trúc (`dia ban ngo sau`, `chung cu lon`, `don van phong`) để giải thích vì sao cùng tải cao nhưng nguyên nhân tắc nghẽn khác nhau (1.5 điểm)."
                ],
            },
            {
                "name": "Rút ra Insight và xác định Data Gap ở Bước 2",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Đề xuất 2 Insight cụ thể cho điều phối nhân sự và phân tuyến theo đặc thù địa bàn (1.5 điểm).",
                    "Nêu được 3 trường dữ liệu còn thiếu có giá trị phân tích (ví dụ: mã lý do thất bại do khách không nghe máy vs quá giờ, số lần phát lại, thời gian trung bình dừng đỗ tại chung cư) (1.0 điểm)."
                ],
            },
            {
                "name": "Trình bày báo cáo và bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, số liệu trích dẫn nhất quán với Google Sheets (0.5 điểm).",
                    "Link Google Sheets truy cập hợp lệ, có sắp xếp trực quan theo yêu cầu (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M3 ====================
    {
        "level": "M3",
        "bt": "BT1",
        "time_min": 50,
        "title": "Áp dụng quy trình phân tích dữ liệu 4 bước xử lý sụt giảm doanh thu tối tại Katinat Coffee & Tea House",
        "context": (
            "Katinat Coffee & Tea House nổi tiếng với phong cách cửa hàng hiện đại tại các vị trí góc phố đắc địa, thu hút mạnh tệp khách hàng trẻ (Gen Z và nhân viên văn phòng). "
            "Từ đầu quý 1/2025, Katinat triển khai dòng sản phẩm trà sữa mới kèm ưu đãi khung giờ chiều nhưng doanh thu khung giờ tối (18:00 - 22:00) tại một số cửa hàng trung tâm lại giảm bất thường."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Dữ liệu (Junior Data Analyst) tại Katinat. Ban vận hành đang tranh luận cảm tính: một bên cho rằng do thời tiết mưa buổi tối, bên khác cho rằng do đối thủ cạnh tranh mở gần đó. "
            "Giám đốc Vận hành yêu cầu bạn áp dụng đầy đủ **quy trình phân tích dữ liệu 4 bước** dựa trên bộ số liệu 4 tuần gần nhất để bóc tách bản chất vấn đề."
        ),
        "data_intro": (
            "Bảng tổng hợp dữ liệu bán hàng khung giờ chiều và tối trong 4 tuần tháng 03/2025 tại cụm 3 cửa hàng trung tâm Katinat (TP.HCM):"
        ),
        "data_table": """| Tuan | Cua_Hang | Doanh_Thu_Chieu_Tr | Doanh_Thu_Toi_Tr | So_Khach_Toi | Thoi_Gian_Cho_Toi_Phut | Ty_Le_Het_Mon_Toi_Pct | Khuyen_Mai_Chieu |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Tuan 1 | KT-DongKhoi | 145 | 210 | 2800 | 7.5 | 4% | Khong |
| Tuan 2 | KT-DongKhoi | 178 | 192 | 2650 | 11.2 | 12% | Giam 20% 14h-17h |
| Tuan 3 | KT-DongKhoi | 195 | 168 | 2380 | 14.8 | 21% | Giam 20% 14h-17h |
| Tuan 4 | KT-DongKhoi | 204 | 154 | 2210 | 16.5 | 26% | Giam 20% 14h-17h |
| Tuan 1 | KT-NguyenHue | 132 | 195 | 2600 | 8.0 | 5% | Khong |
| Tuan 2 | KT-NguyenHue | 140 | 198 | 2640 | 8.2 | 6% | Khong |
| Tuan 3 | KT-NguyenHue | 138 | 191 | 2550 | 8.5 | 5% | Khong |
| Tuan 4 | KT-NguyenHue | 144 | 202 | 2690 | 7.9 | 4% | Khong |
| Tuan 1 | KT-LeLoi | 118 | 170 | 2280 | 7.8 | 5% | Khong |
| Tuan 2 | KT-LeLoi | 148 | 158 | 2140 | 10.9 | 14% | Giam 20% 14h-17h |
| Tuan 3 | KT-LeLoi | 162 | 142 | 1960 | 13.6 | 19% | Giam 20% 14h-17h |
| Tuan 4 | KT-LeLoi | 169 | 135 | 1850 | 15.2 | 24% | Giam 20% 14h-17h |""",
        "tasks": [
            "Nhập bảng dữ liệu vào Google Sheets (`01_Katinat_4Steps`), tính thêm cột `Tong_Doanh_Thu_Tr` (`=C2+D2`) và `Doanh_Thu_TB_Khach_Toi_VND` (`=D2*1000000/E2`), đồng thời thiết lập câu hỏi kinh doanh chuẩn mực cho **Bước 1 (Xác định vấn đề)**.",
            "Lập bản đồ nguồn dữ liệu cho **Bước 2 (Thu thập dữ liệu)** và liệt kê các kiểm tra cần thực hiện ở **Bước 3 (Làm sạch dữ liệu)** đối với các cột tỷ lệ, thời gian chờ và dữ liệu POS/Kho.",
            "Thực hiện **Bước 4 (Phân tích)**: so sánh nhóm cửa hàng chạy khuyến mãi chiều (`KT-DongKhoi`, `KT-LeLoi`) với cửa hàng đối chứng (`KT-NguyenHue`) để bác bỏ nhận định cảm tính về thời tiết và chứng minh cơ chế 'khuyến mãi chiều gây cạn nguyên liệu và quá tải bàn giao ca tối'.",
            "Trình bày **chuỗi DIKW (Data -> Information -> Insight -> Đề xuất hành động)** ngắn gọn gửi Giám đốc Vận hành với ít nhất 2 hành động điều chỉnh ca làm việc và dự phòng nguyên liệu."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo phân tích Markdown (**600 - 800 từ**) đính kèm link Google Sheets (chế độ xem).\n"
            "- **Cấu trúc 4 mục rõ ràng:** (1) Bước 1 - Xác định vấn đề & giả thuyết; (2) Bước 2 & 3 - Bản đồ nguồn dữ liệu và kiểm soát chất lượng; (3) Bước 4 - Phân tích đối chứng nhóm thử nghiệm vs nhóm đối chứng; (4) Chuỗi DIKW và khuyến nghị hành động."
        ),
        "rubric": [
            {
                "name": "Tính toán Google Sheets và Bước 1 Xác định vấn đề",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác `Tong_Doanh_Thu_Tr` (`=C2+D2`) và `Doanh_Thu_TB_Khach_Toi_VND` (`=D2*1000000/E2`), phát hiện tổng doanh thu `KT-DongKhoi` gần như đi ngang/nhích nhẹ (355 -> 358 triệu) nhưng doanh thu tối giảm mạnh 26,7% (210 -> 154 triệu) (1.5 điểm).",
                    "Phát biểu câu hỏi vấn đề Bước 1 sắc nét, tách biệt rõ hiện tượng (giảm doanh thu tối) với giả thuyết cần kiểm chứng (1.0 điểm)."
                ],
            },
            {
                "name": "Hoạch định nguồn dữ liệu (Bước 2) và kiểm tra làm sạch (Bước 3)",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phân loại đúng các nguồn dữ liệu (POS doanh thu, hệ thống quản lý hàng chờ/bếp cho thời gian chờ, hệ thống kho cho tỷ lệ hết món) (1.0 điểm).",
                    "Nêu được các hạng mục cần kiểm tra ở Bước 3 (chuẩn hóa định dạng `%` ở cột `Ty_Le_Het_Mon_Toi_Pct`, kiểm tra đơn vị triệu đồng vs nghìn đồng, kiểm tra thiếu/trùng dòng theo tuần và cửa hàng) (1.0 điểm)."
                ],
            },
            {
                "name": "Phân tích đối chứng logic ở Bước 4",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Sử dụng `KT-NguyenHue` làm nhóm đối chứng (không chạy khuyến mãi chiều, doanh thu tối giữ ổn định 191 - 202 triệu, thời gian chờ ~8 phút, hết món 4-6%) để loại trừ nguyên nhân thời tiết chung toàn thành phố (2.0 điểm).",
                    "Chứng minh mối liên hệ đồng biến tại `KT-DongKhoi` và `KT-LeLoi`: khuyến mãi chiều làm doanh thu chiều tăng +40,7% và +43,2%, kéo theo `Ty_Le_Het_Mon_Toi_Pct` vọt từ 4-5% lên 24-26% và `Thoi_Gian_Cho_Toi_Phut` tăng gấp đôi lên 15-16,5 phút, làm lượng khách tối giảm hơn 18-21% (1.5 điểm)."
                ],
            },
            {
                "name": "Chất lượng chuỗi DIKW, khuyến nghị và trình bày",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Trình bày mạch lạc 4 tầng DIKW và đề xuất ít nhất 2 giải pháp vận hành cụ thể (tăng định mức châm nguyên liệu lúc 16:30, bố trí nhân sự chuyển giao ca 17:00 - 18:30, hoặc giới hạn số lượng voucher chiều) (1.5 điểm).",
                    "Đạt chuẩn 600 - 800 từ, liên kết Google Sheets đầy đủ công thức, không lỗi định dạng (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M3",
        "bt": "BT2",
        "time_min": 50,
        "title": "Vận dụng quy trình phân tích 4 bước đánh giá tồn kho chuyển mùa tại Canifa",
        "context": (
            "Canifa là thương hiệu thời trang gia đình lâu năm tại Việt Nam với hơn 100 cửa hàng trải dài từ Bắc vào Nam. "
            "Do sự khác biệt khí hậu giữa miền Bắc và miền Nam, bài toán phân bổ hàng tồn kho dòng sản phẩm áo khoác thu đông và áo chống nắng luôn đòi hỏi quyết định dựa trên dữ liệu thay vì kinh nghiệm cảm tính."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích kế hoạch hàng hóa tại Canifa. Kết thúc tháng 03/2025, Giám đốc Cung ứng nhận thấy tổng lượng tồn kho cuối mùa vẫn cao nhưng các cửa hàng miền Bắc lại báo 'thiếu size bán chạy', trong khi miền Nam dư thừa hàng. Bạn được giao thực hiện quy trình phân tích 4 bước trên bảng dữ liệu 10 kho vùng."
        ),
        "data_intro": (
            "Dữ liệu tồn kho và tốc độ bán dòng sản phẩm Áo khoác gió nhẹ tại 10 cụm cửa hàng Canifa tháng 03/2025:"
        ),
        "data_table": """| Ma_Cum | Khu_Vuc | Ton_Dau_Thang_SP | Ban_Ra_Thang_SP | Ton_Cuoi_Thang_SP | Ty_Le_Thieu_Size_M_L | Phan_Hoi_Cua_Hang |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| CNF-HN1 | Mien Bac | 1800 | 1520 | 280 | 42% | Thieu size M, L tu tuan 3 |
| CNF-HN2 | Mien Bac | 1600 | 1390 | 210 | 48% | Khach hoi mau trung tinh |
| CNF-HP | Mien Bac | 1100 | 920 | 180 | 35% | Ban tot vao dot lanh cuoi |
| CNF-DN | Mien Trung | 900 | 540 | 360 | 10% | Suc mua trung binh |
| CNF-HUE | Mien Trung | 750 | 480 | 270 | 12% | Ban cham nua cuoi thang |
| CNF-HCM1 | Mien Nam | 1500 | 420 | 1080 | 0% | Ton nhieu ao khoac day |
| CNF-HCM2 | Mien Nam | 1400 | 350 | 1050 | 0% | Khach hoi ao chong nang UV |
| CNF-BD | Mien Nam | 850 | 230 | 620 | 0% | Du size M, L rat nhieu |
| CNF-CT | Mien Nam | 700 | 190 | 510 | 0% | Nang nong, it khach mua khoac gio |
| CNF-NA | Mien Bac | 950 | 760 | 190 | 31% | Can bo sung hang nhanh |""",
        "tasks": [
            "Sao chép bảng vào Google Sheets (`01_Canifa_Inventory`), tạo cột `Ty_Le_Ban_Qua_Kho` (Sell-through Rate = `=D2/C2`) và sắp xếp theo `Khu_Vuc` cùng `Ty_Le_Ban_Qua_Kho`; phát biểu rõ câu hỏi phân tích ở **Bước 1**.",
            "Xây dựng danh mục nguồn dữ liệu (ERP kho, POS bán lẻ, dữ liệu thứ cấp thời tiết khu vực) cho **Bước 2** và chỉ ra các điểm cần rà soát chất lượng dữ liệu ở **Bước 3** (kiểm tra công thức cân bằng `Ton_Dau - Ban_Ra = Ton_Cuoi`).",
            "Thực hiện **Bước 4**: phân tích sự mất cân đối phân bổ giữa 3 miền (tổng tồn cuối tháng và tỷ lệ bán qua kho trung bình theo miền) kết hợp cột `Ty_Le_Thieu_Size_M_L` và `Phan_Hoi_Cua_Hang`.",
            "Đề xuất **2 Insight điều phối hàng hóa** và kế hoạch hành động 2 tuần tới cho Giám đốc Cung ứng để giảm tồn kho miền Nam đồng thời giải quyết đứt gãy size tại miền Bắc."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**600 - 800 từ**) đính kèm liên kết Google Sheets (chế độ xem).\n"
            "- **Cấu trúc 4 phần:** (1) Bước 1 - Xác định vấn đề và kết quả tính Sell-through; (2) Bước 2 & 3 - Nguồn dữ liệu và kiểm tra cân bằng tồn kho; (3) Bước 4 - Phân tích chênh lệch vùng miền; (4) Insight và đề xuất luân chuyển hàng."
        ),
        "rubric": [
            {
                "name": "Tính toán Sell-through và xác định vấn đề Bước 1",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác `Ty_Le_Ban_Qua_Kho` (`=D2/C2`) cho 10 cụm: miền Bắc đạt 80,0% - 86,9%, miền Trung 60,0% - 64,0%, miền Nam chỉ 25,0% - 28,0% (1.5 điểm).",
                    "Xác định đúng bản chất vấn đề Bước 1 không phải 'sản phẩm bán chậm toàn quốc' mà là 'lệch pha phân bổ tồn kho giữa các miền' (1.0 điểm)."
                ],
            },
            {
                "name": "Hoạch định nguồn dữ liệu (Bước 2) và kiểm tra tính nhất quán (Bước 3)",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phân loại đúng nguồn sơ cấp nội bộ (ERP, POS) và nguồn thứ cấp bên ngoài (dữ liệu dự báo thời tiết/nhiệt độ theo vùng) (1.0 điểm).",
                    "Thực hiện kiểm tra logic `=C2-D2-E2` ở Bước 3 xác nhận toàn bộ 10 dòng cân bằng (`= 0`) và nêu được các rủi ro nếu thiếu kiểm tra này (1.0 điểm)."
                ],
            },
            {
                "name": "Phân tích mất cân đối vùng miền (Bước 4)",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Tổng hợp chính xác tổng tồn cuối tháng toàn hệ thống là 4.750 sản phẩm, trong đó riêng 4 cụm miền Nam chiếm 3.260 sản phẩm (68,6%) trong khi tốc độ bán dưới 28% (2.0 điểm).",
                    "Kết nối chính xác hiện tượng thiếu size M, L tại miền Bắc (31% - 48%) với dư thừa size M, L tại miền Nam (`CNF-BD`, `CNF-HCM1`, `CNF-HCM2`) (1.5 điểm)."
                ],
            },
            {
                "name": "Insight, khuyến nghị hành động và quy chuẩn báo cáo",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Đề xuất giải pháp luân chuyển nội bộ (điều chuyển áo khoác nhẹ size M, L ra Bắc hoặc kênh Online miền Bắc) và tăng tỷ trọng áo chống nắng UV cho miền Nam (1.5 điểm).",
                    "Đúng dung lượng 600 - 800 từ, link Google Sheets đầy đủ công thức, trình bày chuyên nghiệp (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M3",
        "bt": "BT3",
        "time_min": 55,
        "title": "Áp dụng quy trình 4 bước giải mã tỷ lệ hủy đơn đặt trước điện thoại tại FPT Shop",
        "context": (
            "FPT Shop là một trong những hệ thống bán lẻ thiết bị công nghệ và điện thoại thông minh hàng đầu Việt Nam. "
            "Mỗi đợt mở bán sản phẩm mới (Pre-order), FPT Shop thu thập dữ liệu đặt cọc qua Website, tổng đài và trực tiếp tại cửa hàng để phân bổ lượng máy nhập về từng tỉnh thành."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích thương mại tại FPT Shop. Trong đợt mở bán dòng điện thoại tầm trung mới tháng 03/2025, tổng lượng đơn đặt trước đạt kỷ lục nhưng tỷ lệ khách hủy cọc trước ngày nhận máy tăng cao bất ngờ. Quản lý ngành hàng yêu cầu bạn triển khai quy trình phân tích 4 bước để tìm đúng điểm nghẽn."
        ),
        "data_intro": (
            "Bảng tổng hợp 9 phân khúc đặt trước dòng điện thoại mới tại FPT Shop (dữ liệu xuất từ hệ thống CRM và Kho trung tâm):"
        ),
        "data_table": """| Ma_Nhom | Kenh_Dat_Coc | Phien_Ban_Mau | So_Don_Dat_Coc | So_Don_Huy_Coc | Ngay_Giao_Du_Kien_TB | Qua_Tang_Kem | Ghi_Chu_Tong_Dai |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| FP-01 | Cua hang | Den 256GB | 420 | 21 | 2 | Tai nghe | Nhan may dung hen |
| FP-02 | Cua hang | Xanh 256GB | 380 | 27 | 3 | Tai nghe | Hai long |
| FP-03 | Cua hang | Vang 512GB | 190 | 55 | 9 | Tai nghe | Cho hang lau, khach doi mau |
| FP-04 | Website | Den 256GB | 510 | 41 | 3 | Voucher 500k | Xac nhan don nhanh |
| FP-05 | Website | Xanh 256GB | 460 | 129 | 8 | Voucher 500k | Khach phan nan khong ro ngay giao |
| FP-06 | Website | Vang 512GB | 280 | 112 | 12 | Voucher 500k | Doi thu giao ngay, khach huy coc |
| FP-07 | Tong dai | Den 256GB | 210 | 15 | 2 | Tai nghe | Tu van ro rang |
| FP-08 | Tong dai | Xanh 256GB | 180 | 18 | 4 | Tai nghe | On dinh |
| FP-09 | Tong dai | Vang 512GB | 120 | 38 | 10 | Tai nghe | Cho lau hon cam ket |""",
        "tasks": [
            "Nhập bảng dữ liệu vào Google Sheets (`01_FPTShop_Preorder`), tính cột `Ty_Le_Huy_Coc` (`=E2/D2`) và `So_Don_Thanh_Cong` (`=D2-E2`), đồng thời định nghĩa bài toán cốt lõi ở **Bước 1**.",
            "Thiết kế danh mục nguồn dữ liệu ở **Bước 2** (CRM đặt cọc, ERP tồn kho theo màu/dung lượng, nhật ký cuộc gọi tổng đài, dữ liệu thứ cấp lịch mở bán đối thủ) và nêu các kiểm tra chất lượng dữ liệu ở **Bước 3**.",
            "Thực hiện **Bước 4**: phân tích chéo theo 2 chiều (`Phien_Ban_Mau` và `Ngay_Giao_Du_Kien_TB` / `Kenh_Dat_Coc`) để chứng minh yếu tố nào tác động mạnh nhất tới tỷ lệ hủy cọc.",
            "Tổng hợp **2 Insight quản trị** và đề xuất 3 giải pháp cụ thể cho quy trình mở bán Pre-order đợt sau nhằm giảm tỷ lệ hủy cọc xuống dưới 10%."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**600 - 800 từ**) đính kèm liên kết Google Sheets (chế độ xem).\n"
            "- **Cấu trúc 4 mục:** (1) Bước 1 - Xác định vấn đề và kết quả Google Sheets; (2) Bước 2 & 3 - Nguồn thu thập và kiểm soát chất lượng; (3) Bước 4 - Phân tích đa chiều tỷ lệ hủy cọc; (4) Insight và giải pháp Pre-order."
        ),
        "rubric": [
            {
                "name": "Tính toán trên Google Sheets và định nghĩa Bước 1",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác `Ty_Le_Huy_Coc` (`=E2/D2`) và `So_Don_Thanh_Cong` (`=D2-E2`), xác định tổng 456/2.750 đơn hủy (tỷ lệ hủy chung 16,58%) (1.5 điểm).",
                    "Phát biểu vấn đề Bước 1 tập trung vào chênh lệch tỷ lệ hủy bất thường giữa các nhóm phiên bản và kênh thay vì chỉ nhìn con số tổng (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế nguồn dữ liệu (Bước 2) và kiểm soát đầu vào (Bước 3)",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phân loại rõ dữ liệu có cấu trúc (CRM, ERP) vs phi cấu trúc (`Ghi_Chu_Tong_Dai`), nội bộ vs thứ cấp (giá/thời gian giao của đối thủ) (1.0 điểm).",
                    "Đề xuất các kiểm tra Bước 3 hợp lý (kiểm tra đơn đặt cọc trùng số điện thoại, chuẩn hóa mã phiên bản màu, kiểm tra giá trị `So_Don_Huy_Coc <= So_Don_Dat_Coc`) (1.0 điểm)."
                ],
            },
            {
                "name": "Phân tích đa chiều nguyên nhân hủy cọc (Bước 4)",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Chỉ ra mối liên hệ trực tiếp với `Ngay_Giao_Du_Kien_TB`: mọi nhóm có thời gian giao <= 4 ngày đều có tỷ lệ hủy thấp (5,0% - 10,0%), còn nhóm giao từ 8 - 12 ngày có tỷ lệ hủy vọt lên 28,0% - 40,0% (2.0 điểm).",
                    "Nhận diện điểm nóng lớn nhất là kênh Website với hai phiên bản `Vang 512GB` (hủy 40,0%) và `Xanh 256GB` (hủy 28,0%) do thiếu minh bạch lịch giao hàng và chậm hàng so với đối thủ (1.5 điểm)."
                ],
            },
            {
                "name": "Chất lượng Insight, đề xuất và hình thức trình bày",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Đề xuất được giải pháp sát thực tế (hiển thị tồn kho/ngày giao dự kiến theo thời gian thực trên Website, giới hạn nhận cọc vượt năng lực nhập `Vang 512GB`, chủ động gọi đổi màu sớm kèm ưu đãi) (1.5 điểm).",
                    "Dung lượng 600 - 800 từ, văn phong học thuật, link Google Sheets đầy đủ công thức (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M4 ====================
    {
        "level": "M4",
        "bt": "BT1",
        "time_min": 55,
        "title": "Xây dựng khung bài toán dữ liệu giải quyết xung đột số liệu đa phòng ban tại CellphoneS",
        "context": (
            "CellphoneS là hệ thống bán lẻ điện thoại, laptop và phụ kiện công nghệ phát triển nhanh tại Việt Nam với mô hình kết hợp website nội dung công nghệ (Sforum) và hơn 120 cửa hàng toàn quốc. "
            "Dữ liệu khách hàng đi qua nhiều điểm chạm từ bài viết đánh giá, quảng cáo trực tuyến, tổng đài tư vấn đến thanh toán tại cửa hàng."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Dữ liệu (Data Analyst) tại CellphoneS. Trong cuộc họp quý 1/2025, phòng Marketing báo cáo chiến dịch bán phụ kiện đi kèm laptop đạt hiệu quả cao dựa trên số lượt click và đơn tạo trên Web, trong khi phòng Vận hành Cửa hàng lại khẳng định tỷ lệ khách mua kèm thực tế rất thấp và tồn kho phụ kiện tăng. "
            "Ban Giám đốc giao bạn xây dựng khung bài toán dữ liệu (Problem Framing) để thống nhất nguồn sự thật chung."
        ),
        "data_intro": (
            "Bảng đối chiếu số liệu 6 tuần đầu quý 1/2025 từ báo cáo riêng lẻ của phòng Marketing và phòng Vận hành tại CellphoneS:"
        ),
        "data_table": """| Tuan | Luot_Click_QC_PhuKien | Don_Tao_Web_PhuKien | Don_Thanh_Toan_Thuc_Te | Doanh_Thu_Thuc_Tr | Ton_Kho_Cuoi_Tuan_Tr | Ty_Le_Huy_Web_Note |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| T01 | 18500 | 1120 | 740 | 444 | 1200 | Nhieu don trung SDT |
| T02 | 22400 | 1450 | 780 | 468 | 1350 | Khach dat giu gia nhung khong den |
| T03 | 26800 | 1890 | 810 | 486 | 1520 | Het mau chuot khuyen mai tai quay |
| T04 | 31000 | 2340 | 790 | 474 | 1780 | Nhieu don thu nghiem tu cong tac vien |
| T05 | 34500 | 2610 | 825 | 495 | 2010 | Khach doi y khi den cua hang |
| T06 | 38200 | 2980 | 830 | 498 | 2290 | Khong dong bo trang thai huy ve MKT |""",
        "tasks": [
            "Nhập bảng dữ liệu vào Google Sheets (`01_CellphoneS_Audit`), tính thêm 2 cột: `Ty_Le_Chot_Thuc_Te` (`=D2/C2`) và `Chenh_Lech_Don` (`=C2-D2`) để lượng hóa mức độ giãn rộng khoảng cách giữa hai báo cáo từ tuần T01 đến T06.",
            "Thiết kế **Khung định nghĩa bài toán dữ liệu (Problem Framing)** gồm: Câu hỏi kinh doanh chung cho cả 2 phòng ban, Định nghĩa thống nhất về 'Đơn hàng thành công', và Giả thuyết nguyên nhân gây lệch dữ liệu.",
            "Xây dựng **Bảng đặc tả nguồn thu thập dữ liệu đa kênh** cho Bước 2 và quy trình kiểm duyệt làm sạch cho Bước 3 để khắc phục 3 vấn đề ẩn trong cột ghi chú (đơn trùng SĐT, đơn thử nghiệm nội bộ, không đồng bộ trạng thái hủy).",
            "Chuyển hóa phát hiện thành **3 Actionable Insight** mang tính hệ thống giúp Ban Giám đốc điều chỉnh cách đánh giá hiệu quả Marketing gắn với doanh thu thực và vòng quay tồn kho."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo phân tích Markdown (**600 - 800 từ**) đính kèm liên kết Google Sheets (chế độ xem).\n"
            "- **Cấu trúc 4 phần:** (1) Kết quả lượng hóa chênh lệch trên Google Sheets; (2) Khung Problem Framing thống nhất liên phòng ban; (3) Đặc tả nguồn dữ liệu và kiểm duyệt làm sạch; (4) 3 Actionable Insight gửi Ban Giám đốc."
        ),
        "rubric": [
            {
                "name": "Lượng hóa độ lệch số liệu chính xác trên Google Sheets",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác `Ty_Le_Chot_Thuc_Te` (`=D2/C2`) giảm mạnh liên tục từ 66,07% (T01) xuống chỉ còn 27,85% (T06) trong khi `Don_Tao_Web_PhuKien` tăng 2,66 lần (1.5 điểm).",
                    "Tính đúng `Chenh_Lech_Don` (`=C2-D2`) tăng từ 380 đơn (T01) lên 2.150 đơn (T06), đồng thời đối chiếu với tồn kho tăng 90,8% (1.200 -> 2.290 triệu) (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng Khung Problem Framing liên phòng ban",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thống nhất được định nghĩa dữ liệu chung ('Đơn hàng thành công' phải là đơn đã thanh toán hoàn tất trên POS/ERP, không tính đơn tạo nháp trên Web) (1.5 điểm).",
                    "Xây dựng câu hỏi kinh doanh cân bằng lợi ích cả hai bên thay vì quy lỗi đơn phương (1.0 điểm)."
                ],
            },
            {
                "name": "Đặc tả nguồn thu thập và kiểm duyệt dữ liệu (Bước 2 & 3)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thiết kế rõ nguồn dữ liệu đầu cuối (Ads Platform -> Web OMS -> POS/ERP -> Kho) với mã định danh chung (`Ma_Don_Goc`) để đồng bộ trạng thái hủy (1.5 điểm).",
                    "Đề xuất quy tắc làm sạch xử lý triệt để đơn trùng SĐT trong cùng ngày và gắn cờ loại trừ đơn test nội bộ của cộng tác viên (1.0 điểm)."
                ],
            },
            {
                "name": "Tính sáng tạo, chiều sâu của 3 Actionable Insight và hình thức",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Đưa ra 3 Actionable Insight có căn cứ định lượng rõ ràng (ví dụ: dừng tối ưu quảng cáo theo chỉ số đơn tạo nháp; liên kết tồn kho thực từng cửa hàng lên Web; đổi tiêu chí đánh giá sang đơn hoàn tất và vòng quay tồn kho) (2.0 điểm).",
                    "Dung lượng 600 - 800 từ, lập luận thuyết phục, link Google Sheets truy cập tốt (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M4",
        "bt": "BT2",
        "time_min": 55,
        "title": "Xây dựng kiến trúc thu thập dữ liệu đa điểm chạm cho khách hàng thành viên tại Hasaki Beauty & Clinic",
        "context": (
            "Hasaki Beauty & Clinic vận hành chuỗi hơn 200 cửa hàng mỹ phẩm chính hãng kết hợp hệ thống phòng khám da liễu - chăm sóc da tại Việt Nam. "
            "Lợi thế cạnh tranh của Hasaki nằm ở khả năng bán chéo (Cross-sell) giữa khách mua mỹ phẩm bán lẻ và khách sử dụng dịch vụ liệu trình Clinic."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dữ liệu khách hàng tại Hasaki. Hiện nay dữ liệu bán lẻ mỹ phẩm (POS) và dữ liệu đặt lịch phòng khám (Booking Clinic) lưu trên hai bảng riêng biệt và có nhiều điểm mù thông tin, khiến chiến dịch gửi mã ưu đãi bán chéo đạt tỷ lệ sử dụng dưới 3%. Bạn cần tái cấu trúc cách tiếp cận dữ liệu theo mô hình 4 bước."
        ),
        "data_intro": (
            "Bảng mẫu 8 phân khúc khách hàng thành viên quý 1/2025 được trích ghép sơ bộ từ hệ thống Bán lẻ và Clinic của Hasaki:"
        ),
        "data_table": """| Phan_Khuc | So_KH_Ban_Le | Chi_Tieu_Ban_Le_TB_VND | So_KH_Co_Dung_Clinic | Ty_Le_Mo_Tin_Uu_Dai | Ty_Le_Su_Dung_Voucher | Ly_Do_Khong_Su_Dung_Khao_Sat |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Da dau mun - Gen Z | 12400 | 420000 | 1860 | 42% | 6.8% | Gia lieu trinh hop ly, can lich toi |
| Da nhay cam - VP | 9800 | 680000 | 686 | 35% | 2.1% | Gui sai voucher tri mun thay vi phuc hoi |
| Chong lao hoa - 30+ | 6500 | 1250000 | 390 | 28% | 1.5% | Lo ngai tu van qua nhieu, thieu thong tin bac si |
| Trang diem - Gen Z | 15200 | 380000 | 304 | 31% | 0.9% | Khong co nhu cau cham soc da tai clinic |
| Cham soc toc | 7400 | 310000 | 148 | 24% | 0.8% | Khong lien quan den dich vu spa mat |
| Da kho - VP | 8200 | 590000 | 574 | 38% | 3.4% | Voucher het han qua nhanh trong 3 ngay |
| Nam gioi co ban | 5100 | 340000 | 204 | 19% | 1.1% | Khong biet Hasaki co dich vu cho nam |
| Me va be | 4300 | 520000 | 86 | 22% | 0.7% | Can san pham lanh tinh, it thoi gian di spa |""",
        "tasks": [
            "Nhập bảng vào Google Sheets (`01_Hasaki_CrossSell`), tạo cột `Ty_Le_Chuyen_Doi_Clinic` (`=D2/B2`) và `Uoc_Tinh_KH_Dung_Voucher` (`=B2*F2`), đồng thời sắp xếp giảm dần theo `Ty_Le_Chuyen_Doi_Clinic`.",
            "Xây dựng **Khung bài toán dữ liệu (Problem Framing)** cho chiến dịch bán chéo Hasaki: xác định rõ vấn đề thực chất (gửi đại trà sai nhu cầu hay yếu kém về dịch vụ) và phân tích sai lầm khi chỉ dùng dữ liệu mua hàng chung chung.",
            "Thiết kế **Bảng đặc tả 3 nhóm nguồn dữ liệu** cần hợp nhất ở Bước 2 (Dữ liệu giao dịch bán lẻ có cấu trúc, Dữ liệu hồ sơ loại da & lịch sử Clinic, Dữ liệu phản hồi khảo sát phi cấu trúc) kèm cơ chế liên kết khóa định danh khách hàng (`Ma_KH`/`SDT`).",
            "Đề xuất **3 Actionable Insight phân tầng ưu tiên** (nhóm nào nên tập trung bán chéo ngay, nhóm nào cần đổi nội dung thông điệp, nhóm nào nên loại khỏi danh sách gửi để tránh làm phiền)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo Markdown (**600 - 800 từ**) đính kèm link Google Sheets (chế độ xem).\n"
            "- **Cấu trúc 4 mục:** (1) Kết quả tính toán trên Google Sheets; (2) Khung Problem Framing chiến dịch bán chéo; (3) Kiến trúc nguồn dữ liệu hợp nhất 3 tầng; (4) 3 Actionable Insight phân tầng ưu tiên."
        ),
        "rubric": [
            {
                "name": "Tính toán chỉ số phân khúc chính xác trên Google Sheets",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác `Ty_Le_Chuyen_Doi_Clinic` (`=D2/B2`): cao nhất là `Da dau mun - Gen Z` (15,0%), tiếp đến `Da nhay cam - VP` (7,0%) và `Da kho - VP` (7,0%), thấp nhất là `Trang diem`, `Cham soc toc`, `Me va be` (2,0%) (1.5 điểm).",
                    "Tính chính xác `Uoc_Tinh_KH_Dung_Voucher` (`=B2*F2`) và tổng hợp tỷ lệ sử dụng chung toàn tập khách hàng (1.0 điểm)."
                ],
            },
            {
                "name": "Tư duy định nghĩa bài toán (Problem Framing)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Chỉ ra gốc rễ của tỷ lệ dùng voucher thấp không phải khách không quan tâm (tỷ lệ mở tin đạt 24% - 42%) mà do thiếu dữ liệu phân loại loại da dẫn đến gửi sai ưu đãi (ví dụ: gửi voucher trị mụn cho nhóm `Da nhay cam - VP`) (1.5 điểm).",
                    "Đặt câu hỏi kinh doanh đo lường được gắn với tăng tỷ lệ chuyển đổi đúng phân khúc tiềm năng (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế đặc tả nguồn dữ liệu hợp nhất đa điểm chạm",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Mô tả mạch lạc 3 lớp nguồn dữ liệu (POS mỹ phẩm, hồ sơ da liễu/Booking Clinic, khảo sát phản hồi) và định nghĩa rõ khóa liên kết chung (1.5 điểm).",
                    "Nêu rõ các trường dữ liệu bắt buộc cần bổ sung (`Loai_Da`, `Nhom_San_Pham_Da_Mua`, `Khung_Gio_Ranh`, `Han_Dung_Voucher`) và tiêu chí làm sạch cơ bản (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng 3 Actionable Insight phân tầng và hình thức",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Phân nhóm hành động hợp lý: Nhóm ưu tiên cao (`Da dau mun - Gen Z`, `Da kho - VP`, `Da nhay cam - VP` với voucher đúng liệu trình và hạn dùng 14 ngày), Nhóm cần thông tin minh bạch (`Chong lao hoa - 30+`), Nhóm dừng gửi đại trà (`Trang diem`, `Cham soc toc`) (2.0 điểm).",
                    "Đạt 600 - 800 từ, trình bày khoa học, link Google Sheets truy cập ổn định (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M4",
        "bt": "BT3",
        "time_min": 60,
        "title": "Xây dựng khung phân tích dữ liệu đa nguồn xử lý tỷ lệ hủy chuyến giờ cao điểm tại Be Group",
        "context": (
            "Be Group là nền tảng công nghệ đa dịch vụ thuần Việt cung cấp dịch vụ gọi xe (beBike, beCar) và giao đồ ăn (beFood) tại nhiều tỉnh thành lớn. "
            "Trong các khung giờ cao điểm sáng và chiều tại TP.HCM và Hà Nội, sự cân bằng giữa nhu cầu đặt chuyến của hành khách và nguồn cung tài xế quyết định trực tiếp tỷ lệ hoàn thành chuyến."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dữ liệu vận hành tại Be Group. Bộ phận Chăm sóc tài xế cho rằng tài xế hủy chuyến vì cước thấp, còn bộ phận Sản phẩm ứng dụng lại cho rằng do khách hàng tự hủy vì chờ lâu. "
            "Bạn cần phân tích bảng dữ liệu vận hành 8 khung giờ và thiết kế khung bài toán dữ liệu kèm nguồn thu thập để giải quyết tranh luận này."
        ),
        "data_intro": (
            "Bảng tổng hợp dữ liệu đặt chuyến dịch vụ beBike trong ngày thứ Hai (17/03/2025) tại khu vực nội thành TP.HCM:"
        ),
        "data_table": """| Khung_Gio | Yeu_Cau_Dat_Chuyen | Chuyen_Hoan_Thanh | Huy_Boi_Khach | Huy_Boi_Tai_Xe | Thoi_Gian_Don_TB_Phut | He_So_Nhan_Gia | Ly_Do_Chinh_App_Log |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 06:00-08:00 | 18500 | 14060 | 3145 | 1295 | 8.6 | 1.35 | Tai xe o xa, ket xe cau sai gon |
| 08:00-10:00 | 14200 | 12496 | 1136 | 568 | 4.8 | 1.10 | Binh thuong |
| 10:00-12:00 | 11600 | 10788 | 464 | 348 | 3.5 | 1.00 | Binh thuong |
| 12:00-14:00 | 13400 | 11926 | 804 | 670 | 4.5 | 1.05 | Tai xe uu tien don beFood |
| 14:00-16:00 | 10900 | 10137 | 436 | 327 | 3.4 | 1.00 | Binh thuong |
| 16:00-18:00 | 21400 | 14980 | 4494 | 1926 | 10.2 | 1.45 | Gia tang cao + cho don qua 10 phut |
| 18:00-20:00 | 19800 | 14652 | 3564 | 1584 | 9.1 | 1.40 | Ket xe trung tam, tai xe ngai nhan cuoc ngan |
| 20:00-22:00 | 12500 | 11500 | 625 | 375 | 4.1 | 1.00 | Binh thuong |""",
        "tasks": [
            "Đưa bảng dữ liệu vào Google Sheets (`01_BeGroup_Dispatch`), tạo 3 cột tính toán: `Ty_Le_Hoan_Thanh` (`=C2/B2`), `Ty_Le_Huy_Khach` (`=D2/B2`) và `Ty_Le_Huy_TaiXe` (`=E2/B2`), kiểm tra cân bằng tổng chuyến (`=C2+D2+E2-B2`).",
            "Xây dựng **Khung định nghĩa bài toán (Problem Framing)** giải quyết tranh luận giữa hai phòng ban bằng bằng chứng định lượng, đồng thời chỉ ra sự tương tác chéo giữa thời gian đón, hệ số nhân giá và hành vi hủy của cả hai phía.",
            "Đặc tả **hệ sinh thái nguồn dữ liệu** cho Bước 2 (App GPS Log, hệ thống định giá động, dữ liệu chéo từ beFood, dữ liệu thứ cấp giao thông/thời tiết) và liệt kê 3 rủi ro sai lệch dữ liệu cần làm sạch ở Bước 3.",
            "Đề xuất **3 Actionable Insight** và phương án thử nghiệm chính sách điều phối theo khung giờ cao điểm cho đội Vận hành Be Group."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo phân tích Markdown (**600 - 800 từ**) đính kèm link Google Sheets (chế độ xem).\n"
            "- **Cấu trúc 4 phần:** (1) Kết quả tính toán & kiểm tra cân bằng trên Google Sheets; (2) Khung Problem Framing phân định nguyên nhân hủy chuyến; (3) Đặc tả nguồn dữ liệu và kiểm soát chất lượng; (4) 3 Actionable Insight và đề xuất điều phối."
        ),
        "rubric": [
            {
                "name": "Tính toán tỷ lệ và kiểm tra cân bằng trên Google Sheets",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác `Ty_Le_Hoan_Thanh` (`=C2/B2`), `Ty_Le_Huy_Khach` (`=D2/B2`), `Ty_Le_Huy_TaiXe` (`=E2/B2`) và kiểm tra `=C2+D2+E2-B2` bằng 0 ở cả 8 dòng (1.5 điểm).",
                    "Nhận diện đúng 3 khung giờ cao điểm có tỷ lệ hoàn thành thấp nhất: `16:00-18:00` (70,0%), `18:00-20:00` (74,0%), `06:00-08:00` (76,0%), trong đó tỷ lệ hủy từ khách luôn cao gấp 2,2 - 2,4 lần tỷ lệ hủy từ tài xế (1.0 điểm)."
                ],
            },
            {
                "name": "Khung Problem Framing phân định bằng bằng chứng",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Chứng minh cả hai luồng ý kiến mới nhìn một phần sự thật: khách hủy chiếm ~70% tổng đơn hủy giờ cao điểm (gắn chặt với thời gian đón > 8,5 phút và hệ số giá 1,35 - 1,45), nhưng nguồn cơn sâu xa còn đến từ tài xế ngại cuốc ngắn hoặc chuyển sang beFood (1.5 điểm).",
                    "Định nghĩa câu hỏi kinh doanh trọng tâm hướng tới giảm thời gian đón xuống dưới 6 phút và tăng tỷ lệ hoàn thành giờ cao điểm lên > 82% (1.0 điểm)."
                ],
            },
            {
                "name": "Đặc tả nguồn dữ liệu đa chiều và rủi ro làm sạch",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Phân loại rõ dữ liệu định vị/ứng dụng thời gian thực (bán cấu trúc/có cấu trúc), log lý do hủy (phi cấu trúc) và dữ liệu giao thông/thời tiết bên ngoài (1.5 điểm).",
                    "Nêu được 3 rủi ro làm sạch ở Bước 3 (khách bấm đặt - hủy liên tục nhiều lần trong 2 phút gây trùng nhu cầu ảo, lỗi sai múi giờ/lệch đồng hồ thiết bị, thiếu mã lý do hủy chi tiết) (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng 3 Actionable Insight và quy chuẩn trình bày",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Đề xuất 3 giải pháp có định hướng dữ liệu rõ ràng (thưởng chuỗi chuyến ngắn khung 16:00 - 20:00, cảnh báo trước thời gian đón thực tế để giảm hủy giữa chừng, điều tiết thưởng linh hoạt giữa beBike và beFood khung 12:00 - 14:00) (2.0 điểm).",
                    "Đúng dung lượng 600 - 800 từ, ngôn ngữ học thuật, link Google Sheets đầy đủ công thức (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M5 ====================
    {
        "level": "M5",
        "bt": "BT1",
        "time_min": 60,
        "title": "Thiết kế quy trình phân tích dữ liệu 4 bước cấp hệ thống cửa hàng tại WinMart",
        "context": (
            "WinMart và WinMart+ thuộc hệ sinh thái bán lẻ hàng tiêu dùng lớn tại Việt Nam với hơn 3.600 điểm bán trên toàn quốc. "
            "Mỗi tuần các quản lý khu vực phải tổng hợp báo cáo từ nhiều nguồn rời rạc gồm máy POS, kho tổng, chương trình hội viên WiN và phản hồi khách hàng, dẫn đến độ trễ ra quyết định từ 5 đến 7 ngày."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Phân tích Dữ liệu bán lẻ tại WinMart khu vực Miền Bắc. Ban Giám đốc yêu cầu bạn thiết kế một **Quy chuẩn triển khai quy trình phân tích dữ liệu 4 bước (Data Analytics Standard Operating Workflow)** áp dụng thống nhất cho 12 cụm cửa hàng, bắt đầu thử nghiệm từ bài toán kiểm soát hàng cận date và hiệu quả hội viên WiN."
        ),
        "data_intro": (
            "Bảng hồ sơ hiện trạng dữ liệu mẫu của 6 nhóm chỉ tiêu đang tồn tại rời rạc tại cụm cửa hàng WinMart Hà Nội:"
        ),
        "data_table": """| Ma_Nguon | Ten_Nguon_Du_Lieu | Bo_Phan_Quan_Ly | Tan_Suat_Cap_Nhat | Dinh_Dang_Hien_Tai | Do_Tre_Bao_Cao_Ngay | Van_De_Hien_Huu |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| WM-01 | Doanh thu hoa don POS | Cua hang | Theo ngay | Bang Excel tu dong | 1 | Thieu ma nhom hang nhat quan |
| WM-02 | Danh sach hang can date | Kho cua hang | Thu cong cuoi tuan | File Word / Zalo | 6 | Khong co cau truc, kho tong hop |
| WM-03 | Giao dich hoi vien WiN | Marketing | Theo tuan | CSV tu CRM | 4 | Khong khop ma cua hang voi POS |
| WM-04 | Phan hoi khach hang | CSKH | Theo thang | Google Form tu do | 15 | Van ban tu do chua gan nhan |
| WM-05 | Chi phi khuyen mai giam gia | Ke toan | Theo thang | Bang tinh Excel | 10 | Gop chung tong thang, khong tach SKU |
| WM-06 | Luot khach vao cua hang | Van hanh | Khong deu | Ghi tay theo ca | 7 | Thieu nhieu ca lam viec |""",
        "tasks": [
            "Đưa bảng hiện trạng nguồn dữ liệu lên Google Sheets (`01_WinMart_DataAudit`), bổ sung 3 cột phân loại thiết kế: `Loai_Cau_Truc` (Có cấu trúc / Bán cấu trúc / Phi cấu trúc), `Muc_Do_Uu_Tien_Chuan_Hoa` (Cao / Trung bình) và tính `Do_Tre_TB_Ngay` bằng `=AVERAGE(F2:F7)`.",
            "Thiết kế **Bản đặc tả Quy trình phân tích 4 bước cấp cụm cửa hàng** (Bước 1: Bộ 3 câu hỏi quản trị cốt lõi; Bước 2: Kiến trúc chuẩn hóa 6 nguồn dữ liệu về cùng tần suất và khóa nối `Ma_Cua_Hang` + `Ngay` + `Ma_SKU`; Bước 3: Danh mục kiểm soát chất lượng đầu vào; Bước 4: Tần suất phân tích và mẫu trình bày Insight).",
            "Thiết kế **Cấu trúc bảng dữ liệu mục tiêu (Target Schema)** gồm tối thiểu 8 trường dữ liệu chuẩn (tên cột, kiểu dữ liệu, nguồn lấy, ý nghĩa quản trị) để thay thế hoàn toàn báo cáo thủ công qua Zalo/Word của nguồn `WM-02` và `WM-06`.",
            "Xây dựng **Khung chuyển hóa DIKW dành cho Ban Giám đốc** minh họa cách dữ liệu sau chuẩn hóa rút ngắn độ trễ báo cáo từ mức trung bình hiện tại xuống còn <= 2 ngày và tạo ra ít nhất 2 quyết định quản trị tức thời."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu thiết kế quy trình dạng Markdown (**650 - 800 từ**) đính kèm link Google Sheets (chế độ xem, gồm 2 sheet: `01_WinMart_DataAudit` và `02_Target_Schema`).\n"
            "- **Cấu trúc 4 phần:** (1) Kiểm toán hiện trạng 6 nguồn dữ liệu; (2) Thiết kế Quy trình phân tích 4 bước cấp cụm; (3) Thiết kế Target Schema tối thiểu 8 trường; (4) Khung DIKW và tác động rút ngắn độ trễ ra quyết định."
        ),
        "rubric": [
            {
                "name": "Kiểm toán hiện trạng nguồn dữ liệu trên Google Sheets",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Phân loại chính xác cấu trúc dữ liệu của cả 6 nguồn (nhận diện `WM-02` và `WM-04` là phi cấu trúc, `WM-01`/`WM-03`/`WM-05` là có cấu trúc nhưng thiếu chuẩn hóa khóa) (1.0 điểm).",
                    "Tính chính xác độ trễ trung bình bằng `=AVERAGE(F2:F7)` đạt 7,17 ngày và xếp hạng ưu tiên hợp lý (ưu tiên Cao cho `WM-02`, `WM-03`, `WM-01`) (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế toàn diện Quy trình phân tích 4 bước cấp hệ thống",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Xác định 3 câu hỏi quản trị sắc bén gắn với giảm hủy hàng cận date và tăng tỷ lệ mua lặp lại của hội viên WiN (1.0 điểm).",
                    "Thiết kế mạch lạc Bước 2 (đồng bộ khóa `Ma_Cua_Hang` + `Ngay` + `Ma_SKU`, chuẩn hóa tần suất theo ngày), Bước 3 (kiểm tra trùng lặp, định dạng ngày/mã, gắn nhãn phản hồi) và Bước 4 (nhịp họp phân tích hàng tuần) (2.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế Target Schema chuẩn hóa",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Xây dựng đủ tối thiểu 8 trường dữ liệu trên sheet `02_Target_Schema` có đầy đủ Tên trường, Kiểu dữ liệu (Text, Date, Number, Currency, Percentage), Nguồn trích xuất và Ý nghĩa nghiệp vụ (1.5 điểm).",
                    "Giải quyết triệt để điểm nghẽn nhập tay qua Zalo/Word của `WM-02` (hàng cận date) và `WM-06` (lượt khách) bằng biểu mẫu chuẩn có cấu trúc (1.0 điểm)."
                ],
            },
            {
                "name": "Khung chuyển hóa DIKW, tính khả thi và chuẩn mực tài liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Minh họa rõ ràng chuỗi Data -> Information -> Insight -> Quyết định quản trị (ví dụ: kích hoạt giảm giá khung 18h-20h cho lô cận date còn 2 ngày; gửi ưu đãi cá nhân hóa cho hội viên WiN gần cửa hàng) (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, bố cục chuyên nghiệp như tài liệu SOP thực tế, link Google Sheets đủ 2 sheet (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M5",
        "bt": "BT2",
        "time_min": 60,
        "title": "Thiết kế lộ trình phân tích dữ liệu đa kênh cho chiến dịch ra mắt bộ sưu tập mới tại Yody",
        "context": (
            "Yody là thương hiệu thời trang Việt Nam sở hữu mạng lưới hơn 250 cửa hàng tại nhiều tỉnh thành kết hợp bán hàng trên Website, Shopee, Lazada và TikTok Shop. "
            "Mỗi quý Yody ra mắt các bộ sưu tập chủ lực (như dòng áo Polo Cafe, áo khoác gió thông minh) nhưng dữ liệu bán hàng giữa kênh cửa hàng và các sàn TMĐT thường mất nhiều ngày để ghép nối."
        ),
        "situation": (
            "Bạn là Chuyên viên Thiết kế Quy trình Dữ liệu (Analytics Lead) tại Yody. Trước thềm ra mắt Bộ sưu tập Hè 2025, Giám đốc Kinh doanh yêu cầu bạn thiết kế trọn bộ kiến trúc quy trình phân tích dữ liệu 4 bước trong 30 ngày đầu mở bán để kịp thời tái đặt hàng (Restock) các mã bán chạy và xử lý sớm mã bán chậm."
        ),
        "data_intro": (
            "Bảng kế hoạch phân bổ ngân sách và nguồn dữ liệu dự kiến cho 5 kênh bán Bộ sưu tập Hè 2025 của Yody:"
        ),
        "data_table": """| Ma_Kenh | Ten_Kenh | Chi_Tieu_Doanh_Thu_Ty | Nguon_Du_Lieu_Chinh | Dinh_Dang_Xuat | Do_Tre_Dong_Bo_Gio | Rui_Ro_Du_Lieu_Da_Gap |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- |
| YD-OFF | Chuoi cua hang | 28.0 | POS kiot/cua hang | CSV hang ngay | 12 | Nhap sai ma mau khi quet loi |
| YD-WEB | Website Yody | 6.5 | OMS + Google Analytics | Bang tinh / API | 2 | Khong khop phien truy cap va don |
| YD-SHP | Shopee Mall | 9.0 | Seller Center | Excel xuat tay | 24 | Ten SKU khac quy uoc kho tong |
| YD-TTK | TikTok Shop | 7.5 | TikTok Seller Center | CSV xuat tay | 24 | Don hoan huy cap nhat cham 7 ngay |
| YD-LZD | Lazada Mall | 3.0 | Seller Center | Excel xuat tay | 24 | Tach rieng don combo va don le |""",
        "tasks": [
            "Nhập bảng lên Google Sheets (`01_Yody_Channels`), tính cột `Ty_Trong_Chi_Tieu` (`=C2/$C$7` sau khi dùng `=SUM(C2:C6)`) để xác định mức độ trọng yếu của từng kênh và tổng chỉ tiêu 54 tỷ đồng.",
            "Thiết kế **Quy trình phân tích dữ liệu 4 bước cho chiến dịch 30 ngày**: quy định rõ câu hỏi quyết định ở các mốc Ngày 3, Ngày 7, Ngày 15 và Ngày 30; cách chuẩn hóa nguồn thu thập; checklist làm sạch xử lý đủ 5 rủi ro trong cột `Rui_Ro_Du_Lieu_Da_Gap`.",
            "Thiết kế **Từ điển dữ liệu hợp nhất (Unified Data Dictionary)** trên sheet `02_Data_Dictionary` gồm tối thiểu 8 trường cốt lõi (từ `Ma_SKU_Chuan`, `Kenh_Ban`, `Ngay_Giao_Dich`, `Trang_Thai_Don` đến `Phan_Hoi_Khach`) giúp hợp nhất 5 kênh mà không bị lệch tên SKU hay lệch đơn hoàn.",
            "Xây dựng **Ma trận chuyển hóa DIKW thành quyết định Restock / Thanh lý** gồm 3 kịch bản dữ liệu thực tế trong 15 ngày đầu mở bán và hành động tương ứng của phòng Sản xuất, Marketing và Kho vận."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu thiết kế dạng Markdown (**650 - 800 từ**) đính kèm link Google Sheets gồm 2 sheet (`01_Yody_Channels` và `02_Data_Dictionary`).\n"
            "- **Cấu trúc 4 phần:** (1) Phân tích tỷ trọng kênh trên Google Sheets; (2) Kiến trúc quy trình 4 bước theo mốc 3-7-15-30 ngày; (3) Từ điển dữ liệu hợp nhất 8+ trường; (4) Ma trận DIKW ra quyết định Restock/Xử lý tồn."
        ),
        "rubric": [
            {
                "name": "Tính toán tỷ trọng và đánh giá trọng yếu kênh trên Google Sheets",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Dùng `=SUM(C2:C6)` tính đúng tổng chỉ tiêu 54,0 tỷ VND và dùng địa chỉ tuyệt đối `=C2/$C$7` tính chính xác tỷ trọng từng kênh (`Chuoi cua hang` 51,85%, `Shopee Mall` 16,67%, `TikTok Shop` 13,89%, `Website` 12,04%, `Lazada` 5,56%) (1.5 điểm).",
                    "Xác định đúng 3 kênh trọng điểm chiếm > 82% doanh thu cần ưu tiên rút ngắn độ trễ đồng bộ dữ liệu (0.5 điểm)."
                ],
            },
            {
                "name": "Thiết kế quy trình 4 bước gắn chu kỳ 30 ngày mở bán",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Đặt được câu hỏi kinh doanh đặc thù theo từng mốc (Ngày 3: phát hiện lỗi sản phẩm/size; Ngày 7: tín hiệu mã bán chạy; Ngày 15: quyết định tái sản xuất; Ngày 30: tổng kết và luân chuyển tồn) (1.5 điểm).",
                    "Đưa ra phương án làm sạch cụ thể cho cả 5 rủi ro (bảng ánh xạ `SKU_San -> SKU_Chuan`, tách combo thành đơn vị SKU chuẩn, gắn cờ đơn hoàn chậm trên TikTok Shop) (1.5 điểm)."
                ],
            },
            {
                "name": "Thiết kế Unified Data Dictionary trên Google Sheets",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Xây dựng đủ tối thiểu 8 trường trên sheet `02_Data_Dictionary` ghi rõ Tên trường, Kiểu dữ liệu, Quy tắc định dạng chuẩn và Nguồn đối chiếu (1.5 điểm).",
                    "Đảm bảo tính nhất quán đa kênh, phân biệt rõ dữ liệu bán ra gộp và dữ liệu sau hoàn hủy (1.0 điểm)."
                ],
            },
            {
                "name": "Ma trận kịch bản DIKW và chất lượng trình bày",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thiết kế đủ 3 kịch bản DIKW rõ ràng (ví dụ: Bán vượt kế hoạch kèm đánh giá tốt -> lệnh Restock; Bán cao trên TikTok nhưng tỷ lệ hoàn/chê form cao -> dừng đẩy Ads và rà soát bảng size; Bán chậm đồng đều -> chuyển ngân sách và gom về cửa hàng bán chạy) (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, trình bày chặt chẽ, link Google Sheets đủ 2 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M5",
        "bt": "BT3",
        "time_min": 60,
        "title": "Thiết kế hệ thống quy chuẩn thu thập và chuyển hóa dữ liệu chất lượng dịch vụ tại Viettel Post",
        "context": (
            "Viettel Post là doanh nghiệp chuyển phát và logistics quy mô toàn quốc với mạng lưới bưu cục phủ khắp 63 tỉnh thành và hàng chục trung tâm khai thác vùng. "
            "Khi mở rộng phân khúc khách hàng doanh nghiệp vừa và nhỏ (SME), việc phát hiện sớm các tuyến vận chuyển suy giảm chất lượng trước khi khách hàng rời bỏ trở thành mục tiêu chiến lược."
        ),
        "situation": (
            "Bạn là Chuyên gia Tư vấn Thiết kế Hệ thống Phân tích Dữ liệu cho khối Vận hành Viettel Post. Hiện dữ liệu hành trình bưu gửi, dữ liệu đối soát COD, khiếu nại tổng đài và khảo sát khách hàng SME chưa được kết nối thành một quy trình phân tích khép kín. Bạn cần thiết kế bản thiết kế tổng thể (Analytics Blueprint) áp dụng quy trình 4 bước."
        ),
        "data_intro": (
            "Bảng đánh giá 6 tuyến vận chuyển trọng điểm quý 1/2025 của Viettel Post dùng làm mẫu kiểm chứng cho thiết kế hệ thống:"
        ),
        "data_table": """| Ma_Tuyen | Loai_Tuyen | San_Luong_Don_Thang | Ty_Le_Tre_Han_SLA | Ty_Le_Hu_Hong_Mat_Hang | So_Khieu_Nai_COD | Diem_NPS_Khach_SME |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| VTP-HN-HCM | Lien mien Bac-Nam | 185000 | 3.2% | 0.18% | 145 | 54 |
| VTP-HN-DN | Lien mien Bac-Trung | 92000 | 4.8% | 0.25% | 98 | 46 |
| VTP-HCM-CT | Noi mien Tay | 114000 | 2.1% | 0.12% | 62 | 68 |
| VTP-HN-HP | Can vung Bac | 76000 | 1.9% | 0.10% | 41 | 71 |
| VTP-HCM-BD | Can vung Nam | 138000 | 5.6% | 0.34% | 210 | 38 |
| VTP-DN-HCM | Lien mien Trung-Nam | 68000 | 4.1% | 0.21% | 84 | 49 |""",
        "tasks": [
            "Nhập bảng dữ liệu vào Google Sheets (`01_VTP_Routes`), tạo 2 cột tính toán: `Don_Tre_Han_Uoc_Tinh` (`=C2*D2`) và `Ty_Le_Khieu_Nai_COD_Tren_10k` (`=F2/C2*10000`), sắp xếp giảm dần theo `Ty_Le_Tre_Han_SLA` để xác định tuyến cần cảnh báo ưu tiên.",
            "Thiết kế **Bản thiết kế Quy trình phân tích 4 bước (Analytics Blueprint)** cho Viettel Post: xác định bộ câu hỏi giám sát chất lượng dịch vụ SME (Bước 1), kiến trúc gom 4 nguồn dữ liệu lõi (TMS hành trình, Hệ thống đối soát COD, CRM khiếu nại, Khảo sát NPS) (Bước 2), bộ quy tắc kiểm soát dữ liệu đầu vào (Bước 3) và lịch trình phân tích cảnh báo sớm (Bước 4).",
            "Thiết kế **Cấu trúc bảng dữ liệu giám sát tuyến chuẩn hóa** trên sheet `02_Route_Schema` (tối thiểu 8 trường bao gồm khóa thời gian, khóa tuyến, dữ liệu định lượng SLA/COD và nhóm mã lỗi chuẩn hóa thay thế văn bản tự do).",
            "Xây dựng **Bản đồ DIKW cảnh báo sớm rời bỏ khách hàng SME** chỉ rõ ngưỡng chuyển trạng thái (Xanh / Vàng / Đỏ) và hành động can thiệp tương ứng của Trung tâm Khai thác và Phòng Chăm sóc khách hàng SME."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu thiết kế hệ thống Markdown (**650 - 800 từ**) đính kèm link Google Sheets gồm 2 sheet (`01_VTP_Routes` và `02_Route_Schema`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân tích mẫu 6 tuyến trọng điểm trên Google Sheets; (2) Analytics Blueprint 4 bước; (3) Cấu trúc bảng chuẩn hóa `02_Route_Schema`; (4) Bản đồ DIKW cảnh báo sớm và ngưỡng hành động."
        ),
        "rubric": [
            {
                "name": "Tính toán và nhận diện tuyến rủi ro trên Google Sheets",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Tính chính xác `Don_Tre_Han_Uoc_Tinh` (`=C2*D2`) đạt tổng 25.036 đơn trễ, trong đó riêng `VTP-HCM-BD` (7.728 đơn, 5,6%) và `VTP-HN-HCM` (5.920 đơn, 3,2%) chiếm hơn 54% số đơn trễ (1.0 điểm).",
                    "Tính chính xác `Ty_Le_Khieu_Nai_COD_Tren_10k` (`=F2/C2*10000`), phát hiện `VTP-HCM-BD` dẫn đầu toàn bộ chỉ báo xấu (trễ 5,6%, hư hỏng 0,34%, 15,22 khiếu nại COD/10k đơn, NPS chỉ 38) (1.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế Analytics Blueprint 4 bước toàn diện",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Xác định rõ mục tiêu Bước 1 (dự báo và ngăn ngừa suy giảm NPS của nhóm SME trước kỳ gia hạn hợp đồng) (1.0 điểm).",
                    "Kết nối đồng bộ 4 nguồn dữ liệu (TMS, COD, CRM, NPS) qua khóa `Ma_Tuyen` + `Ma_KH_SME` + `Tuan`, đồng thời nêu quy chuẩn làm sạch Bước 3 (chuẩn hóa mã bưu cục, loại bỏ đơn test, đồng nhất múi giờ quét mã vạch) (2.0 điểm)."
                ],
            },
            {
                "name": "Thiết kế cấu trúc bảng chuẩn hóa trên Google Sheets",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Sheet `02_Route_Schema` thiết kế đầy đủ tối thiểu 8 trường rõ ràng về Tên cột, Kiểu dữ liệu, Nguồn và Quy ước danh mục mã lỗi chuẩn hóa (1.5 điểm).",
                    "Thể hiện rõ sự tách biệt giữa dữ liệu định lượng đo lường hiệu suất và dữ liệu phân loại nguyên nhân gốc (1.0 điểm)."
                ],
            },
            {
                "name": "Bản đồ DIKW ngưỡng cảnh báo sớm và chất lượng trình bày",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Xây dựng bộ ngưỡng định lượng rõ ràng (ví dụ: Mức Đỏ khi trễ SLA > 4,5% hoặc NPS < 45 như `VTP-HCM-BD` và `VTP-HN-DN`) gắn với quy trình ứng cứu liên phòng ban (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, văn phong chuẩn mực, link Google Sheets đủ 2 sheet truy cập tốt (0.5 điểm)."
                ],
            },
        ],
    },
]

if __name__ == "__main__":
    write_session_btvn(SESSION_FOLDER, SESSION_NUM, SESSION_NAME, ITEMS)
