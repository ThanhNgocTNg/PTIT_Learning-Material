# -*- coding: utf-8 -*-
"""Generate 15 bespoke BTVN files for DA101 Session 03."""

from btvn_common import write_session_btvn

SESSION_FOLDER = "Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản"
SESSION_NUM = "03"
SESSION_NAME = "Thực hành thu thập và làm sạch dữ liệu cơ bản"

ITEMS = [
    # ==================== M1 ====================
    {
        "level": "M1",
        "bt": "BT1",
        "time_min": 35,
        "title": "Thực hành làm sạch nhật ký đơn hàng mang đi và lập Cleaning Log tại Katinat Coffee & Tea House",
        "context": (
            "Katinat Coffee & Tea House vận hành tốc độ phục vụ cao tại các tuyến phố trung tâm, đồng thời tiếp nhận lượng lớn đơn đặt trước qua ứng dụng giao đồ uống. "
            "Cuối ca chiều, nhân viên quầy xuất bảng giao dịch nhanh sang Google Sheets để đối soát doanh thu nhưng dữ liệu thô còn nhiều dòng trùng và nhãn không đồng nhất."
        ),
        "situation": (
            "Bạn là Thực tập sinh Phân tích Dữ liệu tại Katinat chi nhánh Hai Bà Trưng (TP.HCM). Cửa hàng trưởng yêu cầu bạn thực hành làm sạch trọn vẹn bảng 12 giao dịch ca chiều từ `01_Raw_Data` sang `02_Clean_Data` và ghi lại đầy đủ **Nhật ký làm sạch (Data Cleaning Log)**."
        ),
        "data_intro": (
            "Bảng 12 dòng giao dịch thô ca chiều ngày 24/03/2025 tại Katinat Hai Bà Trưng:"
        ),
        "data_table": """| Ma_Don | Kenh_Ban | Nhom_Mon | So_Ly | Don_Gia_VND | Trang_Thai |
| :--- | :--- | :--- | :---: | :--- | :--- |
| KT-401 | GrabFood | Tra sua | 2 | 55000 | Hoan tat |
| KT-402 | grabfood | Tra trai cay | 1 | 62000 | Hoan tat |
| KT-403 | Tai quay | Ca phe | 3 | 45.000 d | Hoan tat |
| KT-404 | ShopeeFood | Tra sua | 2 | 55000 | Hoan tat |
| KT-404 | ShopeeFood | Tra sua | 2 | 55000 | Hoan tat |
| KT-405 | Tai quay | tra sua | 1 | 55000 | Huy |
| KT-406 | GrabFood | Tra trai cay |  | 62000 | Hoan tat |
| KT-407 | shopeefood | Ca phe | 2 | 45000 | Hoan tat |
| KT-408 | Tai quay | Tra trai cay | 2 | 62000 | Hoan tat |
| KT-409 | GrabFood | Tra sua | 3 | 55000 | Hoan tat |
| KT-409 | GrabFood | Tra sua | 3 | 55000 | Hoan tat |
| KT-410 | ShopeeFood | Ca phe | 1 | 45000 | hoan tat |""",
        "tasks": [
            "Tạo Google Sheets gồm 2 sheet `01_Raw_Data` (dán nguyên trạng 12 dòng gốc, không sửa) và `02_Clean_Data`; thực hiện tuần tự các thao tác làm sạch cơ bản (`Remove duplicates`, `Find and replace` chuẩn hóa `Kenh_Ban`, `Nhom_Mon`, `Trang_Thai`, chuyển `45.000 d` thành số `45000`).",
            "Thêm cột `Doanh_Thu_VND` (`=D2*E2`) và cột `Ghi_Chu_QA` trên `02_Clean_Data` để đánh dấu rõ đơn thiếu số lượng (`KT-406`) và đơn `Huy` (`KT-405`), sau đó sắp xếp theo `Kenh_Ban` (A-Z) và tính tổng doanh thu của các đơn `Hoan tat` đầy đủ số liệu.",
            "Lập **Nhật ký làm sạch (Data Cleaning Log)** ghi rõ từng bước đã thao tác, số dòng bị ảnh hưởng và bảng đối chiếu tổng số dòng (trước: 12 dòng -> sau: 10 dòng duy nhất)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**450 - 600 từ**) đính kèm liên kết Google Sheets (chế độ xem, gồm `01_Raw_Data`, `02_Clean_Data`, `03_Cleaning_Log`).\n"
            "- **Cấu trúc báo cáo:** (1) Danh mục lỗi phát hiện trên `01_Raw_Data`; (2) Nhật ký làm sạch từng bước; (3) Kết quả đối chiếu tổng kiểm soát trước và sau làm sạch."
        ),
        "rubric": [
            {
                "name": "Bảo toàn dữ liệu gốc và thực thi chuẩn thao tác làm sạch",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Giữ nguyên 12 dòng trên `01_Raw_Data`; dùng `Remove duplicates` trên `02_Clean_Data` loại chính xác 2 dòng trùng (`KT-404`, `KT-409`) còn 10 đơn duy nhất (1.5 điểm).",
                    "Chuẩn hóa 100% nhãn chữ (`grabfood` -> `GrabFood`, `shopeefood` -> `ShopeeFood`, `tra sua` -> `Tra sua`, `hoan tat` -> `Hoan tat`) và chuyển `45.000 d` (`KT-403`) thành số `45000` (2.0 điểm)."
                ],
            },
            {
                "name": "Tính toán đối chiếu và xử lý bản ghi thiếu/hủy minh bạch",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Áp dụng đúng công thức `=D2*E2` và tính chính xác tổng doanh thu 8 đơn `Hoan tat` đủ dữ liệu đạt 781.000 VND trên 14 ly (tách riêng đơn `Huy` `KT-405` và đơn thiếu `So_Ly` `KT-406`) (2.0 điểm).",
                    "Thực hiện `Sort range` gọn gàng và bật `Filter` kiểm chứng danh sách giá trị duy nhất sạch 100% (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng Nhật ký làm sạch (Data Cleaning Log)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Ghi chép đầy đủ 4 thành phần cho mỗi lỗi: Mã dòng/Cột lỗi, Mô tả lỗi, Hành động xử lý trên Google Sheets, Số dòng tác động (1.5 điểm).",
                    "Có bảng đối chiếu trước - sau rõ ràng về tổng bản ghi, tổng ly và doanh thu (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và liên kết Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, diễn đạt ngắn gọn, chính xác (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, đủ 3 sheet rõ ràng (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M1",
        "bt": "BT2",
        "time_min": 40,
        "title": "Thực hành chuẩn hóa dữ liệu đổi trả áo Polo và ghi nhận nhật ký làm sạch tại Yody",
        "context": (
            "Yody áp dụng chính sách đổi trả linh hoạt trong 15 ngày trên toàn hệ thống hơn 250 cửa hàng. "
            "Nhân viên chăm sóc khách hàng ghi nhận lý do đổi trả theo từng phiếu vào Google Sheets cuối ngày để bộ phận sản phẩm theo dõi lỗi kích cỡ và chất liệu."
        ),
        "situation": (
            "Bạn là Thực tập sinh Phân tích Dữ liệu tại Yody khu vực Hải Phòng. Bảng 12 phiếu đổi trả dòng áo Polo Pique tuần vừa qua bị trùng phiếu, lẫn chữ trong cột giá trị hoàn, sai hoa thường tên chi nhánh và thiếu số lượng ở một phiếu. Bạn cần thực hành làm sạch và lập Cleaning Log chuẩn."
        ),
        "data_intro": (
            "Bảng 12 phiếu đổi trả thô dòng Áo Polo Pique tại cụm cửa hàng Yody Hải Phòng:"
        ),
        "data_table": """| Ma_Phieu | Chi_Nhanh | Size | So_Luong | Gia_Tri_SP_VND | Ly_Do_Chinh |
| :--- | :--- | :---: | :---: | :--- | :--- |
| YD-101 | Ngo Quyen | L | 1 | 299000 | Doi size |
| YD-102 | ngo quyen | M | 2 | 299000 | Doi mau |
| YD-103 | Le Chan | XL | 1 | 299.000 VND | Doi size |
| YD-104 | Hong Bang | L | 1 | 299000 | Loi duong may |
| YD-104 | Hong Bang | L | 1 | 299000 | Loi duong may |
| YD-105 | Le Chan | M | 2 | 299000 | doi size |
| YD-106 | Hong Bang | S |  | 299000 | Doi mau |
| YD-107 | NGO QUYEN | XL | 1 | 299000 | Doi size |
| YD-108 | le chan | L | 2 | 299000 | Doi mau |
| YD-109 | Hong Bang | M | 1 | 299000 | Doi size |
| YD-109 | Hong Bang | M | 1 | 299000 | Doi size |
| YD-110 | Ngo Quyen | L | 1 | 299000 | Loi duong may |""",
        "tasks": [
            "Sao chép nguyên bản bảng vào `01_Raw_Data` và thực hành làm sạch trên `02_Clean_Data` bằng các công cụ Google Sheets: `Remove duplicates`, `Find and replace` chuẩn hóa 3 chi nhánh (`Ngo Quyen`, `Le Chan`, `Hong Bang`) và 3 lý do chuẩn (`Doi size`, `Doi mau`, `Loi duong may`), đồng thời chuyển `299.000 VND` (`YD-103`) về số nguyên `299000`.",
            "Thiết lập cột `Tong_Gia_Tri_Doi_VND` (`=D2*E2`), đánh dấu bản ghi thiếu số lượng (`YD-106`) bằng `Conditional Formatting` (`Is empty`) và sắp xếp dữ liệu theo `Chi_Nhanh` rồi đến `Ly_Do_Chinh`.",
            "Hoàn thiện sheet `03_Cleaning_Log` ghi lại toàn bộ các bước làm sạch, số dòng trước/sau và tổng giá trị hàng đổi trả hợp lệ của 9 phiếu đầy đủ thông tin."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data`, `02_Clean_Data`, `03_Cleaning_Log`).\n"
            "- **Cấu trúc báo cáo:** (1) Kết quả rà soát lỗi trên dữ liệu thô; (2) Nhật ký thực hành làm sạch từng thao tác; (3) Đối chiếu số phiếu và tổng giá trị đổi trả trước - sau."
        ),
        "rubric": [
            {
                "name": "Thực thi chính xác các bước làm sạch trên Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Giữ nguyên `01_Raw_Data`; khử trùng chính xác `YD-104` và `YD-109` trên `02_Clean_Data` còn đúng 10 phiếu duy nhất (1.5 điểm).",
                    "Chuẩn hóa 100% nhãn `Chi_Nhanh` (`ngo quyen`, `NGO QUYEN`, `le chan`), `Ly_Do_Chinh` (`doi size`) và sửa `299.000 VND` -> `299000` (2.0 điểm)."
                ],
            },
            {
                "name": "Tính toán, định dạng cảnh báo và sắp xếp bảng sạch",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Cài đúng Conditional Formatting tô sáng ô trống `YD-106`, tính chính xác cột `=D2*E2` cho 9 phiếu đủ số liệu (tổng 12 sản phẩm, tổng giá trị 3.588.000 VND) (2.0 điểm).",
                    "Sắp xếp đa cấp đúng thứ tự `Chi_Nhanh` -> `Ly_Do_Chinh` và bật `Filter` kiểm chứng không còn nhãn trùng lặp (1.0 điểm)."
                ],
            },
            {
                "name": "Nhật ký làm sạch (Cleaning Log) và đối chiếu tổng kiểm soát",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Sheet `03_Cleaning_Log` ghi đầy đủ từng lỗi, hành động xử lý, số bản ghi thay đổi và hướng xử lý dòng thiếu `YD-106` (1.5 điểm).",
                    "Báo cáo đối chiếu rõ ràng sự thay đổi trước - sau làm sạch (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và đường dẫn Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, ngôn ngữ học thuật chuẩn xác (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, đủ 3 sheet gọn gàng (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M1",
        "bt": "BT3",
        "time_min": 35,
        "title": "Thực hành làm sạch bảng lịch hẹn chăm sóc da Clinic và lập Cleaning Log tại Hasaki Beauty & Clinic",
        "context": (
            "Hệ thống phòng khám da liễu và spa Hasaki Clinic tiếp nhận hàng nghìn lượt đặt lịch soi da và chăm sóc da mỗi tuần qua Hotline, Website và Fanpage. "
            "Lễ tân chi nhánh tổng hợp danh sách lượt phục vụ cuối ngày lên Google Sheets nhưng thường gặp lỗi gõ trùng lịch, thiếu phí dịch vụ và viết tắt tên kênh đặt."
        ),
        "situation": (
            "Bạn là Thực tập sinh Phân tích Vận hành tại Hasaki Clinic chi nhánh Quận 10 (TP.HCM). Quản lý chi nhánh cần bạn làm sạch bảng 12 lượt phục vụ ngày thứ Bảy và hoàn thiện Nhật ký làm sạch để chuẩn bị tính doanh thu dịch vụ cuối tuần."
        ),
        "data_intro": (
            "Bảng 12 bản ghi lịch hẹn dịch vụ Clinic thô ngày 22/03/2025 tại Hasaki Quận 10:"
        ),
        "data_table": """| Ma_Lich | Kenh_Dat | Dich_Vu | So_Buoi | Phi_Dich_Vu_VND | Trang_Thai |
| :--- | :--- | :--- | :---: | :--- | :--- |
| HS-01 | Hotline | Cham soc da mun | 1 | 250000 | Hoan thanh |
| HS-02 | hotline | Peel da co ban | 1 | 490000 | Hoan thanh |
| HS-03 | Fanpage | Triet long laser | 1 | 350.000 d | Hoan thanh |
| HS-04 | Website | Cham soc da mun | 1 | 250000 | Hoan thanh |
| HS-04 | Website | Cham soc da mun | 1 | 250000 | Hoan thanh |
| HS-05 | FB | Peel da co ban | 1 | 490000 | Khach huy |
| HS-06 | Hotline | Cham soc da mun | 1 |  | Hoan thanh |
| HS-07 | Website | triet long laser | 1 | 350000 | Hoan thanh |
| HS-08 | Fanpage | Cham soc da mun | 1 | 250000 | Hoan thanh |
| HS-09 | Hotline | Peel da co ban | 1 | 490000 | hoan thanh |
| HS-09 | Hotline | Peel da co ban | 1 | 490000 | hoan thanh |
| HS-10 | Website | Triet long laser | 1 | 350000 | Hoan thanh |""",
        "tasks": [
            "Dán bảng gốc vào `01_Raw_Data` và thực hành làm sạch trên `02_Clean_Data`: loại bản ghi trùng bằng `Remove duplicates`, chuẩn hóa `Kenh_Dat` (`Hotline`, `Fanpage`, `Website` — đổi `FB` thành `Fanpage`), `Dich_Vu` và `Trang_Thai` bằng `Find and replace`, chuyển `350.000 d` thành số `350000`.",
            "Cài đặt `Conditional Formatting` tô màu ô trống ở dòng `HS-06`, định dạng cột `Phi_Dich_Vu_VND` chuẩn tiền tệ, sắp xếp bảng theo `Dich_Vu` và tính tổng doanh thu của các lịch `Hoan thanh` đầy đủ phí dịch vụ bằng `=SUM()`.",
            "Hoàn thiện `03_Cleaning_Log` ghi rõ toàn bộ lỗi đã xử lý, cách xử lý riêng đối với `HS-05` (`Khach huy`) và `HS-06` (thiếu phí dịch vụ), kèm bảng đối chiếu tổng số bản ghi và doanh thu trước - sau."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data`, `02_Clean_Data`, `03_Cleaning_Log`).\n"
            "- **Cấu trúc báo cáo:** (1) Danh sách lỗi phát hiện trên bản thô; (2) Nhật ký thực hành làm sạch; (3) Kết quả đối chiếu trước - sau và đề xuất kiểm soát."
        ),
        "rubric": [
            {
                "name": "Thực hiện đầy đủ thao tác làm sạch cơ bản trên Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Bảo toàn `01_Raw_Data`; dùng `Remove duplicates` loại chính xác 2 dòng trùng (`HS-04`, `HS-09`) còn 10 lịch hẹn duy nhất (1.5 điểm).",
                    "Chuẩn hóa 100% nhãn chữ (`hotline` -> `Hotline`, `FB` -> `Fanpage`, `triet long laser` -> `Triet long laser`, `hoan thanh` -> `Hoan thanh`) và chuyển `350.000 d` -> `350000` (2.0 điểm)."
                ],
            },
            {
                "name": "Định dạng, cảnh báo thiếu dữ liệu và tính toán kiểm soát",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Dùng Conditional Formatting làm nổi bật ô trống `HS-06` và nêu phương án tra cứu bảng giá niêm yết (`Cham soc da mun` = 250.000 VND) để xác nhận trước khi chốt sổ (1.5 điểm).",
                    "Tính chính xác tổng doanh thu 8 lượt `Hoan thanh` đủ phí đạt 2.920.000 VND (không tính `HS-05` đã hủy và ghi chú riêng `HS-06`) (1.5 điểm)."
                ],
            },
            {
                "name": "Chất lượng Nhật ký làm sạch (03_Cleaning_Log)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Ghi đầy đủ mã dòng, nhóm lỗi, thao tác Google Sheets và số dòng bị tác động (1.5 điểm).",
                    "Có đối chiếu tổng số dòng (12 -> 10) và danh sách giá trị duy nhất khi bật Filter (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và đường dẫn Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, diễn đạt gãy gọn, đúng thuật ngữ (0.5 điểm).",
                    "Link Google Sheets mở xem tốt, đủ 3 sheet sạch sẽ (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M2 ====================
    {
        "level": "M2",
        "bt": "BT1",
        "time_min": 45,
        "title": "Hợp nhất dữ liệu bán hàng hai ca làm việc và kiểm soát ngoại lệ tại Highlands Coffee",
        "context": (
            "Tại các chi nhánh quy mô lớn của Highlands Coffee, ca sáng (07:00 - 14:30) và ca chiều tối (14:30 - 22:00) do hai giám sát ca khác nhau bàn giao dữ liệu giao dịch bổ sung cho nhóm đặt hàng doanh nghiệp (B2B/đơn nhóm văn phòng). "
            "Khi gộp hai bảng cuối ngày, sự khác biệt tên cột, viết tắt và lỗi nhập số lượng khiến tổng doanh thu nhóm văn phòng thường xuyên bị lệch."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dữ liệu vận hành tại Highlands Coffee khu vực Hà Nội. Bạn nhận được 2 bảng dữ liệu đơn nhóm văn phòng từ Ca Sáng (6 dòng) và Ca Chiều (7 dòng) với tên cột chưa đồng nhất, có đơn giao nhau giữa hai ca bị ghi trùng và có giá trị bất thường. Bạn cần hợp nhất, làm sạch và đối chiếu tổng kiểm soát."
        ),
        "data_intro": (
            "Hai bảng dữ liệu đơn nhóm văn phòng thu thập riêng từ Ca Sáng và Ca Chiều ngày 26/03/2025 tại Highlands Coffee Keangnam:\n\n"
            "**Bảng A - Ca Sáng:**\n"
            "| Ma_Don | Ca_Lam | Dong_San_Pham | SL_Ly | Gia_Ban_VND | Hinh_Thuc |\n"
            "| :--- | :--- | :--- | :---: | :--- | :--- |\n"
            "| HL-S01 | Sang | Phin Sua Da | 12 | 39000 | Chuyen khoan |\n"
            "| HL-S02 | Sang | Tra Sen Vang | 10 | 45000 | Chuyen khoan |\n"
            "| HL-S03 | sang | Freeze Tra Xanh | 8 | 55.000 d | Tien mat |\n"
            "| HL-S04 | Sang | Phin Sua Da | 15 | 39000 | CK |\n"
            "| HL-S05 | Sang | Tra Sen Vang | 120 | 45000 | Chuyen khoan |\n"
            "| HL-S06 | Sang | Freeze Tra Xanh | 6 | 55000 | Tien mat |\n\n"
            "**Bảng B - Ca Chiều (tên cột khác bản Ca Sáng):**"
        ),
        "data_table": """| Order_ID | Shift | Product_Line | Qty | Unit_Price | Payment |
| :--- | :--- | :--- | :---: | :--- | :--- |
| HL-S06 | Chieu | Freeze Tra Xanh | 6 | 55000 | Tien mat |
| HL-C01 | Chieu | Tra Sen Vang | 14 | 45000 | Chuyen khoan |
| HL-C02 | Chieu | Phin Sua Da | -5 | 39000 | Tien mat |
| HL-C03 | chieu | Freeze Tra Xanh | 10 | 55000 | CK |
| HL-C04 | Chieu | Tra Sen Vang |  | 45000 | Chuyen khoan |
| HL-C05 | Chieu | Phin Sua Da | 16 | 39000 | Chuyen khoan |
| HL-C05 | Chieu | Phin Sua Da | 16 | 39000 | Chuyen khoan |""",
        "tasks": [
            "Nhập 2 bảng gốc vào `01_Raw_Data` trên Google Sheets, thực hiện ánh xạ tên cột (Schema Mapping) và hợp nhất thành 1 bảng chuẩn duy nhất trên `02_Clean_Data` gồm đúng 6 Header tiếng Việt không dấu thống nhất (`Ma_Don`, `Ca_Lam`, `Dong_San_Pham`, `So_Ly`, `Don_Gia_VND`, `Hinh_Thuc_TT`).",
            "Thực hiện làm sạch toàn diện trên `02_Clean_Data`: xử lý trùng hoàn toàn (`HL-C05`), phân tích và xử lý trường hợp bàn giao giao ca trùng mã `HL-S06` (xuất hiện ở cả cuối Ca Sáng và đầu Ca Chiều), chuẩn hóa chữ viết (`sang`, `chieu`, `CK`), chuyển `55.000 d` thành `55000`, và dùng `Conditional Formatting` khoanh vùng các bản ghi bất thường (`HL-S05 = 120 ly`, `HL-C02 = -5 ly`, `HL-C04` thiếu số lượng).",
            "Tính cột `Doanh_Thu_VND` (`=D2*E2`), lập **Nhật ký hợp nhất & làm sạch (`03_Cleaning_Log`)** giải trình rõ vì sao `HL-S05` (120 ly) cần xác minh đơn sự kiện công ty thay vì xóa vội, và đối chiếu tổng kiểm soát trước - sau hợp nhất."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data`, `02_Clean_Data`, `03_Cleaning_Log`).\n"
            "- **Cấu trúc 3 phần:** (1) Bảng ánh xạ Schema Mapping khi gộp 2 ca; (2) Nhật ký xử lý trùng giao ca, lỗi kiểu dữ liệu và phân loại 3 ca bất thường; (3) Bảng đối chiếu số lượng dòng, số ly và doanh thu trước - sau."
        ),
        "rubric": [
            {
                "name": "Hợp nhất chuẩn Schema Mapping từ 2 bảng khác cấu trúc tiêu đề",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Ánh xạ chính xác 6 cột của Bảng B (`Order_ID`, `Shift`, `Product_Line`, `Qty`, `Unit_Price`, `Payment`) khớp 100% thứ tự và kiểu dữ liệu với Bảng A trên `02_Clean_Data` (1.5 điểm).",
                    "Giữ nguyên cả hai bảng thô trên `01_Raw_Data` để truy vết (1.0 điểm)."
                ],
            },
            {
                "name": "Xử lý chính xác trùng lặp nội ca, trùng giao ca và lỗi cơ bản",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Loại bỏ đúng 1 dòng trùng hoàn toàn `HL-C05` và phát hiện chính xác đơn giao ca trùng mã `HL-S06` (chú ý `Remove duplicates` toàn dòng không tự bắt được `HL-S06` vì cột `Ca_Lam` khác nhau `Sang` vs `Chieu` — phải lọc theo cột `Ma_Don`!) (2.0 điểm).",
                    "Chuẩn hóa sạch `sang`/`chieu`, `CK` -> `Chuyen khoan` và sửa `55.000 d` -> `55000` (1.5 điểm)."
                ],
            },
            {
                "name": "Khoanh vùng ngoại lệ bằng Conditional Formatting và đối chiếu tổng kiểm soát",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Cài đặt Conditional Formatting làm nổi bật `HL-C02` (`-5`), `HL-C04` (ô trống) và `HL-S05` (`120` ly — biện luận hợp lý: tại tòa nhà văn phòng Keangnam, đơn 120 ly có thể là đơn họp/sự kiện thật cần xác nhận hóa đơn, không tự ý xóa) (1.5 điểm).",
                    "Tính chính xác cột `=D2*E2` và lập bảng đối chiếu tổng số bản ghi (13 thô -> 11 đơn duy nhất, trong đó 8 đơn chuẩn hoàn toàn đạt 4.041.000 VND, 1 đơn lớn 120 ly = 5.400.000 VND chờ xác nhận, 2 đơn lỗi chờ sửa) (1.5 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và đường dẫn Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, lập luận sắc nét, chuẩn học thuật (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, đủ 3 sheet sạch sẽ (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M2",
        "bt": "BT2",
        "time_min": 45,
        "title": "Hợp nhất dữ liệu bán hàng cửa hàng và kênh Online kèm kiểm toán lỗi cơ bản tại Canifa",
        "context": (
            "Canifa thu thập doanh số hàng ngày từ hai luồng riêng biệt: hệ thống POS tại cửa hàng vật lý và cổng quản lý đơn hàng trực tuyến (Website/App). "
            "Khi nhóm phân tích gộp hai nguồn dữ liệu để theo dõi dòng sản phẩm áo chống nắng UV tháng 3, sự khác biệt tên cột, định dạng giá và trùng lặp mã đơn khiến báo cáo tổng hợp bị sai lệch."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dữ liệu bán lẻ tại Canifa. Bạn được giao 2 bảng dữ liệu mẫu từ Kênh Cửa hàng (6 dòng) và Kênh Online (6 dòng) để hợp nhất thành một bảng sạch duy nhất trên Google Sheets, phát hiện các lỗi ngoại lệ/thiếu và lập bảng đối chiếu."
        ),
        "data_intro": (
            "Hai bảng dữ liệu doanh số dòng Áo chống nắng UV trích ngày 27/03/2025 tại Canifa:\n\n"
            "**Bảng A - Kênh Cửa hàng (POS):**\n"
            "| Ma_HD | Kenh | Mau_Sac | So_Luong | Gia_Ban_VND | Trang_Thai |\n"
            "| :--- | :--- | :--- | :---: | :--- | :--- |\n"
            "| CN-01 | Cua hang | Xanh mint | 2 | 499000 | Hoan thanh |\n"
            "| CN-02 | cua hang | Hong pastel | 1 | 499.000 VND | Hoan thanh |\n"
            "| CN-03 | Cua hang | Xam nhat | 3 | 499000 | Hoan thanh |\n"
            "| CN-03 | Cua hang | Xam nhat | 3 | 499000 | Hoan thanh |\n"
            "| CN-04 | Cua hang | Xanh mint | -1 | 499000 | Hoan thanh |\n"
            "| CN-05 | Cua hang | Trang kem | 2 | 499000 | Hoan thanh |\n\n"
            "**Bảng B - Kênh Online (Website/App):**"
        ),
        "data_table": """| ID_Order | Channel | Color | Quantity | Price | Status |
| :--- | :--- | :--- | :---: | :--- | :--- |
| CN-06 | Online | Xanh mint | 2 | 499000 | Hoan thanh |
| CN-07 | online | Hong pastel | 1 | 4990000 | Hoan thanh |
| CN-08 | Online | Xam nhat |  | 499000 | Hoan thanh |
| CN-09 | Online | Trang kem | 3 | 499000 | Huy |
| CN-10 | Online | Xanh mint | 2 | 499000 | hoan thanh |
| CN-10 | Online | Xanh mint | 2 | 499000 | hoan thanh |""",
        "tasks": [
            "Sao chép cả hai bảng thô vào `01_Raw_Data`, thực hiện ánh xạ 6 cột và hợp nhất vào `02_Clean_Data` với tiêu đề chuẩn thống nhất (`Ma_HD`, `Kenh_Ban`, `Mau_Sac`, `So_Luong`, `Gia_Ban_VND`, `Trang_Thai`).",
            "Làm sạch toàn bộ lỗi cơ bản trên `02_Clean_Data`: xóa 2 bản ghi trùng (`CN-03`, `CN-10`), chuẩn hóa `Kenh_Ban` (`Cua hang`, `Online`) và `Trang_Thai` (`Hoan thanh`, `Huy`), sửa `499.000 VND` -> `499000`, đồng thời cài đặt `Conditional Formatting` khoanh vùng 3 bản ghi bất thường (`CN-04` số âm `-1`, `CN-07` đơn giá `4990000` nghi thừa số 0, `CN-08` ô trống).",
            "Tính cột `Doanh_Thu_VND` (`=D2*E2`), bật `Filter` kiểm chứng danh sách giá trị duy nhất và lập `03_Cleaning_Log` đối chiếu tổng số đơn, số lượng và doanh thu hợp lệ giữa trước và sau hợp nhất."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data`, `02_Clean_Data`, `03_Cleaning_Log`).\n"
            "- **Cấu trúc 3 phần:** (1) Bảng ánh xạ Schema Mapping hai kênh; (2) Nhật ký làm sạch và phân tích 3 bản ghi bất thường; (3) Bảng đối chiếu tổng kiểm soát trước - sau."
        ),
        "rubric": [
            {
                "name": "Hợp nhất dữ liệu hai nguồn đúng chuẩn Schema Mapping",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Ánh xạ chính xác 6 cột từ Bảng B khớp với Bảng A trên `02_Clean_Data` thành đúng 1 bảng liên tục 1 dòng Header (1.5 điểm).",
                    "Giữ nguyên vẹn 2 bảng thô trên `01_Raw_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Làm sạch toàn diện 5 nhóm lỗi trên Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Loại chính xác 2 dòng trùng (`CN-03`, `CN-10`) còn 10 mã đơn duy nhất (`CN-01`..`CN-10`), chuẩn hóa 100% nhãn chữ (`cua hang`, `online`, `hoan thanh`) và sửa `499.000 VND` -> `499000` (2.0 điểm).",
                    "Cài đúng Conditional Formatting đánh dấu `CN-04` (`-1`), `CN-07` (`4990000`) và ô trống `CN-08` (1.5 điểm)."
                ],
            },
            {
                "name": "Đối chiếu tổng kiểm soát và lập Cleaning Log",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Tính chính xác doanh thu 6 đơn `Hoan thanh` sạch hoàn toàn (`CN-01`, `CN-02`, `CN-03`, `CN-05`, `CN-06`, `CN-10`: tổng 12 sản phẩm = 5.988.000 VND) và tách rõ đơn `Huy` (`CN-09`) cùng 3 đơn bất thường chờ xác minh (2.0 điểm).",
                    "Lập `03_Cleaning_Log` đầy đủ thao tác và tác động sai lệch nếu không phát hiện `CN-07` (lệch thêm 4.491.000 VND) (1.0 điểm)."
                ],
            },
            {
                "name": "Quy chuẩn báo cáo và bảng tính",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Đúng dung lượng 450 - 600 từ, diễn đạt khoa học (0.5 điểm).",
                    "Link Google Sheets truy cập tốt, đủ 3 sheet sạch sẽ (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M2",
        "bt": "BT3",
        "time_min": 40,
        "title": "Hợp nhất bảng nhập kho phụ kiện từ hai kho vùng và kiểm soát lỗi cơ bản tại FPT Shop",
        "context": (
            "FPT Shop nhập hàng phụ kiện (sạc nhanh, tai nghe, ốp lưng) về hai kho phân phối chính tại Hà Nội và TP.HCM trước khi chia về các cửa hàng. "
            "Do hai kho sử dụng hai mẫu bảng theo dõi nhập hàng khác tên cột và chưa áp dụng bộ lọc kiểm soát lỗi, báo cáo tổng giá trị nhập kho tuần thường bị lệch."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích cung ứng tập sự tại FPT Shop. Quản lý kho tổng gửi bạn 2 bảng nhập phụ kiện tuần 4 tháng 03/2025 từ Kho Hà Nội (6 dòng) và Kho TP.HCM (6 dòng). Bạn cần hợp nhất vào một bảng chuẩn, làm sạch các lỗi cơ bản và lập đối chiếu kiểm soát."
        ),
        "data_intro": (
            "Dữ liệu nhập kho phụ kiện tuần 4 tháng 03/2025 từ 2 kho FPT Shop:\n\n"
            "**Bảng A - Kho Hà Nội:**\n"
            "| Ma_Phieu | Kho_Nhan | Nhom_Phu_Kien | So_Luong | Gia_Nhap_VND | Nha_Cung_Cap |\n"
            "| :--- | :--- | :--- | :---: | :--- | :--- |\n"
            "| PK-01 | Kho HN | Sac nhanh | 200 | 180000 | Anker VN |\n"
            "| PK-02 | kho hn | Tai nghe | 150 | 450.000 d | Baseus VN |\n"
            "| PK-03 | Kho HN | Op lung | 300 | 95000 | Spigen |\n"
            "| PK-03 | Kho HN | Op lung | 300 | 95000 | Spigen |\n"
            "| PK-04 | Kho HN | Sac nhanh | -50 | 180000 | Anker VN |\n"
            "| PK-05 | Kho HN | Cap sac | 400 | 65000 | anker vn |\n\n"
            "**Bảng B - Kho TP.HCM:**"
        ),
        "data_table": """| Receipt_No | Warehouse | Category | Qty | Unit_Cost | Vendor |
| :--- | :--- | :--- | :---: | :--- | :--- |
| PK-06 | Kho HCM | Tai nghe | 180 | 450000 | Baseus VN |
| PK-07 | kho hcm | Sac nhanh | 220 | 1800000 | Anker VN |
| PK-08 | Kho HCM | Op lung |  | 95000 | Spigen |
| PK-09 | Kho HCM | Cap sac | 350 | 65000 | Baseus VN |
| PK-10 | Kho HCM | Tai nghe | 120 | 450000 | baseus vn |
| PK-10 | Kho HCM | Tai nghe | 120 | 450000 | baseus vn |""",
        "tasks": [
            "Nhập 2 bảng gốc vào `01_Raw_Data` và hợp nhất chuẩn Schema Mapping sang `02_Clean_Data` theo 6 cột thống nhất (`Ma_Phieu`, `Kho_Nhan`, `Nhom_Phu_Kien`, `So_Luong`, `Gia_Nhap_VND`, `Nha_Cung_Cap`).",
            "Thực hành làm sạch toàn diện trên `02_Clean_Data`: khử trùng `PK-03` và `PK-10`, chuẩn hóa `Kho_Nhan` (`Kho HN`, `Kho HCM`) và `Nha_Cung_Cap` (`Anker VN`, `Baseus VN`, `Spigen`), chuyển `450.000 d` -> `450000`, và thiết lập `Conditional Formatting` tô màu cảnh báo `PK-04` (`-50`), `PK-07` (`1800000` nghi thừa số 0 so với `180000`) và ô trống `PK-08`.",
            "Tính cột `Gia_Tri_Nhap_VND` (`=D2*E2`), bật `Filter` kiểm chứng danh mục sạch và hoàn thiện `03_Cleaning_Log` đối chiếu tổng giá trị nhập hợp lệ giữa hai kho."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**450 - 600 từ**) đính kèm link Google Sheets (chế độ xem, gồm `01_Raw_Data`, `02_Clean_Data`, `03_Cleaning_Log`).\n"
            "- **Cấu trúc 3 phần:** (1) Schema Mapping hợp nhất hai kho; (2) Nhật ký làm sạch và phân tích lỗi ngoại lệ; (3) Đối chiếu tổng kiểm soát giá trị nhập kho."
        ),
        "rubric": [
            {
                "name": "Hợp nhất chuẩn Schema Mapping từ 2 kho",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Ánh xạ chính xác 6 cột từ Bảng B khớp với Bảng A trên `02_Clean_Data` thành bảng liên tục 1 Header (1.5 điểm).",
                    "Giữ nguyên vẹn 2 bảng thô trên `01_Raw_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Thực thi làm sạch đầy đủ 5 nhóm lỗi trên Google Sheets",
                "percent": 35,
                "points": 3.5,
                "details": [
                    "Xóa đúng 2 dòng trùng (`PK-03`, `PK-10`) còn 10 phiếu duy nhất, chuẩn hóa 100% nhãn `Kho_Nhan` và `Nha_Cung_Cap`, chuyển `450.000 d` -> `450000` (2.0 điểm).",
                    "Cài đúng Conditional Formatting tô nổi `PK-04` (`-50`), `PK-07` (`1800000` vs mức chuẩn `180000` của sạc nhanh Anker) và ô trống `PK-08` (1.5 điểm)."
                ],
            },
            {
                "name": "Tính toán đối chiếu và lập Cleaning Log",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Tính chính xác cột `=D2*E2` cho 7 phiếu sạch hoàn toàn (`PK-01`, `PK-02`, `PK-03`, `PK-05`, `PK-06`, `PK-09`, `PK-10`: tổng 315.750.000 VND) và tách rõ 3 phiếu lỗi chờ kho xác minh (2.0 điểm).",
                    "Chỉ rõ mức thổi phồng chi phí nếu bỏ lọt `PK-07` (`220 * 1.800.000 = 396.000.000` thay vì `39.600.000`, lệch 356,4 triệu VND) (1.0 điểm)."
                ],
            },
            {
                "name": "Hình thức báo cáo và đường dẫn Google Sheets",
                "percent": 10,
                "points": 1.0,
                "details": [
                    "Dung lượng 450 - 600 từ, diễn đạt súc tích, chuẩn xác (0.5 điểm).",
                    "Link Google Sheets mở xem được, đủ 3 sheet gọn gàng (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M3 ====================
    {
        "level": "M3",
        "bt": "BT1",
        "time_min": 50,
        "title": "Thực hành quy trình làm sạch đa lỗi và kiểm soát chất lượng 2 sheet tại Coolmate",
        "context": (
            "Trong đợt chiến dịch bán hàng trực tuyến tháng 03/2025, Coolmate đồng thời chạy ưu đãi cho 3 dòng sản phẩm chủ lực (Áo thun, Quần short, Phụ kiện tất/đồ lót) trên Website, Shopee và TikTok Shop. "
            "Tệp tổng hợp nhanh từ nhân viên hỗ trợ chiến dịch đang có dòng tiêu đề phân nhóm xen kẽ, dòng tổng phụ, bản ghi trùng, thiếu số lượng, sai kiểu giá và ngoại lệ chiết khấu."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Dữ liệu tại Coolmate. Trưởng phòng Thương mại điện tử yêu cầu bạn thực hành trọn vẹn quy trình chuẩn hóa và làm sạch dữ liệu cơ bản trên Google Sheets (tách biệt `01_Raw_Data`, `02_Clean_Data`, `03_QA_Cleaning_Log`), đồng thời cài đặt Data Validation & Conditional Formatting khóa chất lượng sau làm sạch."
        ),
        "data_intro": (
            "Tệp báo cáo chiến dịch phi chuẩn gồm 15 dòng (bao gồm cả dòng phân nhóm và dòng tổng phụ) của Coolmate:"
        ),
        "data_table": """| Ma_Hoac_Nhom | Kenh_Ban | Ten_SP | So_Luong | Don_Gia_VND | Giam_Gia_Pct | Trang_Thai |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| [NHOM: AO THUN] |  |  |  |  |  |  |
| CM-501 | Website | Ao thun Cotton | 4 | 199000 | 10% | Hoan thanh |
| CM-502 | shopee | Ao thun Active | 2 | 249.000 d | 15% | Hoan thanh |
| CM-502 | shopee | Ao thun Active | 2 | 249.000 d | 15% | Hoan thanh |
| CM-503 | TikTok Shop | Ao thun Cotton | 3 | 1990000 | 10% | Hoan thanh |
| CONG AO THUN |  |  | 11 |  |  |  |
| [NHOM: QUAN SHORT] |  |  |  |  |  |  |
| CM-504 | Website | Quan short The Thao | 2 | 229000 | 10% | Hoan thanh |
| CM-505 | tiktok shop | Quan short Kaki | -2 | 299000 | 10% | Hoan thanh |
| CM-506 | Shopee | Quan short The Thao |  | 229000 | 15% | Hoan thanh |
| CM-507 | Website | Quan short Kaki | 3 | 299000 | 120% | Hoan thanh |
| CONG QUAN SHORT |  |  | 3 |  |  |  |
| [NHOM: PHU KIEN] |  |  |  |  |  |  |
| CM-508 | Shopee | Combo 3 Tat | 5 | 119000 | 5% | hoan thanh |
| CM-509 | TikTok Shop | Combo 3 Boxer | 2 | 279000 | 10% | Huy |
| CONG PHU KIEN |  |  | 7 |  |  |  |""",
        "tasks": [
            "Giữ nguyên 15 dòng gốc tại `01_Raw_Data`, sau đó tái cấu trúc toàn bộ bảng sang `02_Clean_Data` đúng chuẩn Tidy Data: thêm cột `Nhom_SP` (`Ao thun`, `Quan short`, `Phu kien`), xóa bỏ 6 dòng cấu trúc thừa (`[NHOM:...]`, `CONG...`), giữ duy nhất 1 dòng Header chuẩn.",
            "Thực hành làm sạch đủ **5 nhóm lỗi cơ bản** trên `02_Clean_Data`: xóa trùng `CM-502`, chuẩn hóa `Kenh_Ban` (`Website`, `Shopee`, `TikTok Shop`) và `Trang_Thai` (`Hoan thanh`, `Huy`), sửa `249.000 d` -> `249000`, và đánh dấu cột `Trang_Thai_QA` cô lập 4 bản ghi bất thường (`CM-503` đơn giá `1990000`, `CM-505` số âm `-2`, `CM-506` trống số lượng, `CM-507` giảm giá `120%`).",
            "Tạo cột `Doanh_Thu_Thuc_VND` (`=E2*F2*(1-G2)` theo vị trí cột mới sau khi thêm `Nhom_SP`), cài đặt **Data Validation** (cho `Nhom_SP`, `Kenh_Ban`, `Trang_Thai`, `So_Luong > 0`, `Giam_Gia_Pct` từ `0%` đến `50%`) và **Conditional Formatting** kiểm soát chất lượng sau làm sạch.",
            "Hoàn thiện sheet `03_QA_Cleaning_Log` ghi chép chi tiết toàn bộ nhật ký làm sạch và bảng đối chiếu tổng kiểm soát (số dòng gốc 15 -> 9 mã đơn duy nhất -> 4 đơn `Hoan thanh` sạch 100%, 1 đơn `Huy`, 4 đơn cô lập xác minh)."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**600 - 800 từ**) đính kèm liên kết Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Cleaning_Log`).\n"
            "- **Cấu trúc 4 mục:** (1) Tái cấu trúc bảng chuẩn Tidy Data; (2) Nhật ký xử lý 5 nhóm lỗi cơ bản; (3) Cấu hình Data Validation & Conditional Formatting sau làm sạch; (4) Bảng đối chiếu tổng kiểm soát và đánh giá tác động tài chính."
        ),
        "rubric": [
            {
                "name": "Tái cấu trúc Tidy Data chính xác từ 01_Raw_Data sang 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Bảo toàn 100% dữ liệu gốc ở `01_Raw_Data`; xóa đúng 6 dòng tiêu đề nhóm/tổng phụ và tách thành công cột `Nhom_SP` trên `02_Clean_Data` (1.5 điểm).",
                    "Cấu trúc bảng chuẩn 1 dòng Header, mỗi dòng là 1 đơn hàng độc lập (1.0 điểm)."
                ],
            },
            {
                "name": "Xử lý triệt để đủ 5 nhóm lỗi cơ bản trên Google Sheets",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Loại chính xác dòng trùng `CM-502` còn đúng 9 đơn duy nhất (`CM-501`..`CM-509`), chuẩn hóa 100% nhãn chữ và đưa `249000` về số nguyên (1.5 điểm).",
                    "Khoanh vùng và gắn cờ cô lập đúng cả 4 bản ghi bất thường (`CM-503`, `CM-505`, `CM-506`, `CM-507`) và tách riêng đơn `Huy` (`CM-509`) (1.5 điểm)."
                ],
            },
            {
                "name": "Tính toán doanh thu sạch và thiết lập kiểm soát chất lượng",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thiết lập đúng công thức `Doanh_Thu_Thuc_VND` (số lượng × đơn giá × `(1 - giảm giá)`) tính chính xác tổng doanh thu 4 đơn `Hoan thanh` sạch hoàn toàn (`CM-501`: 716.400, `CM-502`: 423.300, `CM-504`: 412.200, `CM-508`: 565.250 -> tổng 2.117.150 VND) (1.5 điểm).",
                    "Cài đặt thực tế đủ Data Validation và Conditional Formatting trực tiếp trên `02_Clean_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng 03_QA_Cleaning_Log và hình thức báo cáo",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Sheet `03_QA_Cleaning_Log` ghi rõ mã lỗi, hành động, số dòng tác động và lượng hóa sai lệch nếu bỏ sót `CM-503` và `CM-507` (1.5 điểm).",
                    "Báo cáo đạt 600 - 800 từ, trình bày chặt chẽ, link Google Sheets đủ 3 sheet truy cập ổn định (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M3",
        "bt": "BT2",
        "time_min": 50,
        "title": "Thực hành làm sạch bảng nhập - xuất hàng tiêu dùng nhanh đa lỗi tại Bách Hóa Xanh",
        "context": (
            "Các cửa hàng Bách Hóa Xanh nhập hàng hàng ngày theo 3 nhóm chính (Thực phẩm tươi, Đồ khô - Gia vị, Đồ uống) từ kho tổng. "
            "Khi nhân viên kho cửa hàng tổng hợp bảng theo dõi tiêu thụ cuối tuần bằng cách ghép tay từng nhóm hàng, bảng dữ liệu thường bị lẫn dòng tổng phụ, thiếu số lượng và sai kiểu giá vốn."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích dữ liệu vận hành tại Bách Hóa Xanh khu vực Bình Dương. Bạn nhận được tệp tổng hợp 15 dòng phi chuẩn của cửa hàng Dĩ An và cần thực hành quy trình làm sạch 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Cleaning_Log`) kèm khóa Data Validation và Conditional Formatting."
        ),
        "data_intro": (
            "Bảng 15 dòng dữ liệu tiêu thụ hàng hóa phi chuẩn cuối tuần tại Bách Hóa Xanh Dĩ An:"
        ),
        "data_table": """| Ma_Hoac_Nhom | Ten_San_Pham | Don_Vi | Nhap_Kho | Ban_Ra | Gia_Ban_VND | Trang_Thai_Lo |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| NHOM: DO UONG |  |  |  |  |  |  |
| BH-601 | Nuoc suoi Aquafina | Thung | 40 | 35 | 95000 | Binh thuong |
| BH-602 | Sua tuoi Vinamilk | thung | 30 | 28 | 360.000 d | Binh thuong |
| BH-602 | Sua tuoi Vinamilk | thung | 30 | 28 | 360.000 d | Binh thuong |
| BH-603 | Tra xanh 0 Do | Thung | 25 | 32 | 195000 | Binh thuong |
| TONG DO UONG |  |  | 125 | 123 |  |  |
| NHOM: DO KHO |  |  |  |  |  |  |
| BH-604 | Mi Hao Hao | Thung | 50 | 46 | 118000 | Binh thuong |
| BH-605 | Dau an Simply 1L | Chai | 60 | -5 | 62000 | Binh thuong |
| BH-606 | Nuoc mam Nam Ngu | chai | 45 |  | 48000 | Binh thuong |
| BH-607 | Gao ST25 5kg | Tui | 35 | 30 | 1850000 | Binh thuong |
| TONG DO KHO |  |  | 190 | 71 |  |  |
| NHOM: TUOI SONG |  |  |  |  |  |  |
| BH-608 | Thit heo ba roi | Kg | 40 | 38 | 145000 | binh thuong |
| BH-609 | Trung ga CP 10q | Vi | 80 | 74 | 34000 | Can date |
| TONG TUOI SONG |  |  | 120 | 112 |  |  |""",
        "tasks": [
            "Dán nguyên trạng 15 dòng vào `01_Raw_Data`, sau đó tái cấu trúc thành bảng chuẩn trên `02_Clean_Data` (tách cột `Nhom_Hang`: `Do uong`, `Do kho`, `Tuoi song`; xóa sạch 6 dòng tiêu đề nhóm và tổng phụ; giữ đúng 1 dòng Header chuẩn).",
            "Làm sạch toàn bộ **5 nhóm lỗi cơ bản** trên `02_Clean_Data`: xóa trùng `BH-602`, chuẩn hóa `Don_Vi` (`Thung`, `Chai`, `Tui`, `Kg`, `Vi`) và `Trang_Thai_Lo` (`Binh thuong`, `Can date`), chuyển `360.000 d` thành `360000`, và gắn cột `Trang_Thai_QA` cô lập 4 lô lỗi (`BH-603` bán `32 > nhập 25`, `BH-605` bán `-5`, `BH-606` trống `Ban_Ra`, `BH-607` giá gạo `1.850.000` nghi thừa số 0 so với `185.000`).",
            "Bổ sung cột `Doanh_Thu_VND` (`Ban_Ra * Gia_Ban_VND`) và cột `Ton_Cuoi_Ngay` (`Nhap_Kho - Ban_Ra`); thiết lập **Data Validation** (Dropdown cho `Nhom_Hang`, `Don_Vi`, `Trang_Thai_Lo`; số nguyên `>= 0` cho `Nhap_Kho`, `Ban_Ra`) cùng **Conditional Formatting** cảnh báo khi `Ban_Ra > Nhap_Kho`, `Ban_Ra < 0` hoặc ô trống.",
            "Hoàn thiện `03_QA_Cleaning_Log` ghi lại nhật ký làm sạch từng bước và bảng đối chiếu tổng kiểm soát trước - sau làm sạch."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Cleaning_Log`).\n"
            "- **Cấu trúc 4 mục:** (1) Tái cấu trúc bảng chuẩn Tidy Data; (2) Nhật ký làm sạch 5 nhóm lỗi và lỗi logic kho; (3) Cấu hình kiểm soát chất lượng Data Validation & Conditional Formatting; (4) Bảng đối chiếu tổng kiểm soát."
        ),
        "rubric": [
            {
                "name": "Tái cấu trúc bảng chuẩn Tidy Data trên 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Bảo toàn 15 dòng thô trên `01_Raw_Data`; loại bỏ đủ 6 dòng cấu trúc rác (`NHOM:...`, `TONG...`) và tách thành công cột `Nhom_Hang` trên `02_Clean_Data` (1.5 điểm).",
                    "Đảm bảo chuẩn 1 dòng Header, 1 dòng = 1 lô sản phẩm duy nhất (1.0 điểm)."
                ],
            },
            {
                "name": "Làm sạch toàn diện 5 nhóm lỗi cơ bản và lỗi logic tồn kho",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Khử trùng `BH-602` còn 9 mã lô duy nhất (`BH-601`..`BH-609`), chuẩn hóa 100% nhãn chữ và chuyển `360000` về số (1.5 điểm).",
                    "Khoanh vùng chính xác cả 4 bản ghi bất thường (`BH-603` bán vượt nhập, `BH-605` số âm, `BH-606` thiếu `Ban_Ra`, `BH-607` giá `1850000` gấp 10 lần thực tế) vào trạng thái cô lập chờ kiểm kê (1.5 điểm)."
                ],
            },
            {
                "name": "Tính toán doanh thu/tồn cuối và cài đặt bộ khóa QA",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tính chính xác `Doanh_Thu_VND` và `Ton_Cuoi_Ngay` cho 5 lô sạch hoàn toàn (`BH-601`, `BH-602`, `BH-604`, `BH-608`, `BH-609` đạt tổng doanh thu 26.859.000 VND) bằng công thức Google Sheets động (1.5 điểm).",
                    "Cài đặt đầy đủ Data Validation và Conditional Formatting Custom Formula (cảnh báo `Ban_Ra > Nhap_Kho`, số âm, ô trống) trên `02_Clean_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng 03_QA_Cleaning_Log và quy chuẩn báo cáo",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Ghi chép nhật ký minh bạch từng thao tác, lượng hóa độ lệch doanh thu do lỗi `BH-607` (lệch thêm 49,95 triệu VND) và dòng trùng `BH-602` (1.5 điểm).",
                    "Đạt 600 - 800 từ, bố cục khoa học, link Google Sheets đủ 3 sheet truy cập tốt (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M3",
        "bt": "BT3",
        "time_min": 55,
        "title": "Thực hành làm sạch bảng giao dịch thu cũ đổi mới thiết bị công nghệ tại CellphoneS",
        "context": (
            "Chương trình Thu cũ đổi mới (Trade-in) là động lực tăng trưởng quan trọng của CellphoneS cho các dòng iPhone, Samsung và MacBook. "
            "Dữ liệu định giá máy cũ do nhân viên kỹ thuật tại cửa hàng ghi nhận vào bảng tổng hợp tuần thường gặp lỗi chèn dòng phân nhóm, trùng mã hồ sơ, giá thu mua vượt giá bán mới và sai kiểu tiền tệ."
        ),
        "situation": (
            "Bạn là Chuyên viên phân tích vận hành tại CellphoneS. Bảng báo cáo Trade-in 15 dòng từ cụm cửa hàng Quận 1 - Quận 3 đang chứa đủ 5 nhóm lỗi cơ bản cùng lỗi cấu trúc bảng. Bạn cần thực hành làm sạch chuẩn 3 sheet và cài đặt khóa phòng ngừa lỗi trên Google Sheets."
        ),
        "data_intro": (
            "Bảng 15 dòng báo cáo thu cũ đổi mới (Trade-in) phi chuẩn tại cụm cửa hàng CellphoneS TP.HCM:"
        ),
        "data_table": """| Ma_Hoac_Hang | Model_Thu_Cu | Tinh_Trang_May | Gia_Thu_Mua_VND | Tro_Gia_VND | Gia_May_Moi_VND | Trang_Thai |
| :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| === APPLE === |  |  |  |  |  |  |
| CP-01 | iPhone 13 128GB | Loai 1 | 9500000 | 1500000 | 24990000 | Hoan tat |
| CP-02 | iPhone 14 Pro | loai 1 | 15.200.000 d | 2000000 | 29990000 | Hoan tat |
| CP-02 | iPhone 14 Pro | loai 1 | 15.200.000 d | 2000000 | 29990000 | Hoan tat |
| CP-03 | iPhone 12 64GB | Loai 2 | 55000000 | 1000000 | 21990000 | Hoan tat |
| CONG APPLE |  |  |  | 6500000 |  |  |
| === SAMSUNG === |  |  |  |  |  |  |
| CP-04 | Galaxy S23 Ultra | Loai 1 | 14500000 | 2000000 | 28990000 | Hoan tat |
| CP-05 | Galaxy S22 | Loai 2 | -6500000 | 1000000 | 22990000 | Hoan tat |
| CP-06 | Galaxy A54 | loai 2 |  | 800000 | 14990000 | Hoan tat |
| CP-07 | Galaxy Z Flip5 | Loai 1 | 11000000 | 1500000 | 25990000 | Huy |
| CONG SAMSUNG |  |  |  | 5300000 |  |  |
| === LAPTOP === |  |  |  |  |  |  |
| CP-08 | MacBook Air M1 | Loai 1 | 11500000 | 1500000 | 27990000 | hoan tat |
| CP-09 | Dell XPS 13 | Loai 2 | 10200000 | 1000000 | 31990000 | Hoan tat |
| CONG LAPTOP |  |  |  | 2500000 |  |  |""",
        "tasks": [
            "Dán nguyên trạng 15 dòng gốc vào `01_Raw_Data`, sau đó tái cấu trúc thành bảng chuẩn Tidy Data trên `02_Clean_Data` bằng cách tách thêm cột `Nhom_Thiet_Bi` (`Apple`, `Samsung`, `Laptop`), xóa sạch 6 dòng phân nhóm (`=== ... ===`) và dòng tổng phụ (`CONG ...`).",
            "Thực hành làm sạch đủ **5 nhóm lỗi cơ bản** trên `02_Clean_Data`: xóa trùng `CP-02`, chuẩn hóa `Tinh_Trang_May` (`Loai 1`, `Loai 2`) và `Trang_Thai` (`Hoan thanh` hoặc `Hoan tat`, `Huy`), chuyển `15.200.000 d` -> `15200000`, và gắn cờ cô lập 3 hồ sơ lỗi (`CP-03` giá thu mua `55.000.000 > giá máy mới 21.990.000`, `CP-05` giá thu mua âm `-6.500.000`, `CP-06` trống giá thu mua).",
            "Tính cột `Khach_Bu_Tien_VND` (`Gia_May_Moi_VND - Gia_Thu_Mua_VND - Tro_Gia_VND`) bằng công thức Google Sheets; cài đặt **Data Validation** (Dropdown cho `Nhom_Thiet_Bi`, `Tinh_Trang_May`, `Trang_Thai`; số dương cho các cột tiền) và **Conditional Formatting** cảnh báo tự động khi `Gia_Thu_Mua_VND >= Gia_May_Moi_VND`, `Gia_Thu_Mua_VND <= 0` hoặc ô trống.",
            "Lập sheet `03_QA_Cleaning_Log` ghi đầy đủ nhật ký làm sạch và bảng đối chiếu tổng kiểm soát tiền khách bù thực thu trước - sau làm sạch."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo thực hành Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Cleaning_Log`).\n"
            "- **Cấu trúc 4 mục:** (1) Tái cấu trúc Tidy Data; (2) Nhật ký xử lý 5 nhóm lỗi và lỗi logic Trade-in; (3) Cấu hình Data Validation & Conditional Formatting; (4) Bảng đối chiếu tổng kiểm soát."
        ),
        "rubric": [
            {
                "name": "Tái cấu trúc Tidy Data trên 02_Clean_Data",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Bảo toàn 15 dòng gốc trên `01_Raw_Data`, tách đúng cột `Nhom_Thiet_Bi` và xóa sạch 6 dòng tiêu đề/tổng phụ trên `02_Clean_Data` (1.5 điểm).",
                    "Cấu trúc bảng đạt chuẩn 1 dòng Header, mỗi dòng là 1 hồ sơ Trade-in độc lập (1.0 điểm)."
                ],
            },
            {
                "name": "Làm sạch đầy đủ 5 nhóm lỗi cơ bản và lỗi định giá",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Khử trùng `CP-02` còn 9 hồ sơ duy nhất (`CP-01`..`CP-09`), chuẩn hóa nhãn chữ và định dạng số `15200000` (1.5 điểm).",
                    "Khoanh vùng cô lập đúng 3 hồ sơ lỗi (`CP-03` thu 55 triệu nghi gõ thừa số 0 từ 5,5 triệu; `CP-05` số âm; `CP-06` ô trống) và tách riêng hồ sơ `Huy` (`CP-07`) (1.5 điểm)."
                ],
            },
            {
                "name": "Tính toán số tiền khách bù và cài đặt bộ khóa kiểm soát",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Lập đúng công thức `Khach_Bu_Tien_VND` tính chính xác cho 5 hồ sơ `Hoan tat` sạch hoàn toàn (`CP-01`: 13.990.000, `CP-02`: 12.790.000, `CP-04`: 12.490.000, `CP-08`: 14.990.000, `CP-09`: 20.790.000 -> tổng 75.050.000 VND) (1.5 điểm).",
                    "Cài đặt thực tế đủ Data Validation và Conditional Formatting Custom Formula (`Gia_Thu_Mua >= Gia_May_Moi`, `<= 0`, ô trống) trên `02_Clean_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng 03_QA_Cleaning_Log và hình thức báo cáo",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Nhật ký làm sạch đầy đủ, chỉ rõ sai lệch dòng tiền nghiêm trọng nếu để lọt `CP-03` (tạo ra tiền khách bù âm `-34.010.000` VND) (1.5 điểm).",
                    "Báo cáo 600 - 800 từ, trình bày chuyên nghiệp, link Google Sheets đủ 3 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M4 ====================
    {
        "level": "M4",
        "bt": "BT1",
        "time_min": 55,
        "title": "Xử lý các ca lỗi xám và lập báo cáo kiểm toán chất lượng dữ liệu giao vận tại Giao Hàng Nhanh (GHN)",
        "context": (
            "Hệ thống vận hành Giao Hàng Nhanh (GHN) ghi nhận hàng loạt cập nhật trạng thái kiện hàng trong ngày (Đã lấy hàng -> Đang giao -> Giao thành công / Giao thất bại / Hoàn hàng) kèm thu hộ COD. "
            "Khi nhân viên trích xuất dữ liệu không lọc trạng thái mới nhất, cùng một mã vận đơn xuất hiện nhiều lần với thông tin khác nhau tạo ra các ca lỗi 'xám' đòi hỏi tư duy phân tích nghiệp vụ để quyết định giữ hay loại."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm toán Chất lượng Dữ liệu tại GHN. Bảng 15 dòng trích xuất vận đơn khu vực Đà Nẵng có đủ các ca phức tạp: trùng mã vận đơn nhưng khác trạng thái tiến trình, đơn hàng COD cao bất thường (có thể là đơn thiết bị điện tử thật hoặc lỗi gõ thừa số 0), thiếu cước phí nhưng có thể suy luận theo mức cước chuẩn khu vực. Bạn cần xây dựng quy tắc quyết định minh bạch và làm sạch bảng."
        ),
        "data_intro": (
            "Bảng 15 dòng vận đơn mẫu có nhiều ca lỗi xám trích từ bưu cục GHN Hải Châu (Đà Nẵng) ngày 28/03/2025:"
        ),
        "data_table": """| Ma_Van_Don | Loai_Hang | Khoi_Luong_Kg | Thu_Ho_COD_VND | Cuoc_Phi_VND | Trang_Thai | Lan_Cap_Nhat |
| :--- | :--- | :---: | :--- | :---: | :--- | :---: |
| GHN-701 | Thoi trang | 0.8 | 450000 | 28000 | Dang giao | 1 |
| GHN-701 | Thoi trang | 0.8 | 450000 | 28000 | Giao thanh cong | 2 |
| GHN-702 | Dien tu | 1.5 | 18500000 | 45000 | Giao thanh cong | 1 |
| GHN-703 | My pham | 0.5 | 620.000 d | 28000 | Giao thanh cong | 1 |
| GHN-703 | My pham | 0.5 | 620.000 d | 28000 | Giao thanh cong | 1 |
| GHN-704 | Thoi trang | 0.6 | 35000000 | 28000 | Giao thanh cong | 1 |
| GHN-705 | Gia dung | 4.2 | 1250000 |  | Giao thanh cong | 1 |
| GHN-706 | my pham | 0.4 | 380000 | 28000 | Giao that bai | 1 |
| GHN-706 | my pham | 0.4 | 380000 | 28000 | Hoan hang | 2 |
| GHN-707 | Thoi trang | -0.5 | 290000 | 28000 | Giao thanh cong | 1 |
| GHN-708 | Dien tu | 2.0 | 12400000 | 45000 | giao thanh cong | 1 |
| GHN-709 | Gia dung | 3.5 | 980000 | 52000 | Giao thanh cong | 1 |
| GHN-710 | Thoi trang | 0.9 | 510000 | 28000 | Giao thanh cong | 1 |
| GHN-711 | My pham | 0.7 |  | 28000 | Giao thanh cong | 1 |
| GHN-712 | Dien tu | 1.2 | 9600000 | 45000 | Giao thanh cong | 1 |""",
        "tasks": [
            "Đưa bảng vào `01_Raw_Data` và phân loại toàn bộ các ca lỗi vào 3 nhóm: **Lỗi kỹ thuật rõ ràng** (`GHN-703` trùng hoàn toàn + text tiền, `my pham`, `giao thanh cong`), **Trùng tiến trình trạng thái** (`GHN-701` lần 1 vs 2; `GHN-706` lần 1 vs 2), và **Ca lỗi xám nghiệp vụ** (`GHN-702` vs `GHN-704` cùng COD hàng chục triệu; `GHN-705` trống cước phí; `GHN-711` trống COD; `GHN-707` khối lượng âm).",
            "Thiết kế **Cây quy tắc ra quyết định (Decision Rules)** cho từng ca lỗi xám: giải thích vì sao phải giữ dòng `Lan_Cap_Nhat` lớn nhất cho `GHN-701` (`Giao thanh cong`) và `GHN-706` (`Hoan hang`), bảo vệ `GHN-702` (`Dien tu` 1,5kg COD 18,5 triệu là hợp lệ) nhưng cô lập `GHN-704` (`Thoi trang` 0,6kg COD 35 triệu nghi thừa hai số 0), và phân biệt cách xử lý ô trống cước phí (`GHN-705`) với ô trống COD (`GHN-711`).",
            "Triển khai bảng sạch chuẩn trên `02_Clean_Data` (còn đúng 12 vận đơn duy nhất `GHN-701`..`GHN-712` kèm cột `Quyet_Dinh_QA` ghi rõ `Chot thanh toan`, `Don hoan - Khong thu COD`, hoặc `Co lap xac minh`) và tính tổng COD thực thu hợp lệ cùng tổng cước phí.",
            "Lập **Báo cáo kiểm toán chất lượng dữ liệu (`03_Data_Quality_Audit`)** đánh giá tỷ lệ bản ghi sạch ngay lần đầu (First-pass Clean Rate) và đề xuất 3 cơ chế phòng ngừa lỗi khi xuất dữ liệu từ TMS."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo kiểm toán chuyên sâu Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_Data_Quality_Audit`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân tầng 3 nhóm lỗi từ dữ liệu thô; (2) Cây quy tắc ra quyết định cho các ca lỗi xám; (3) Kết quả làm sạch và đối soát COD trên `02_Clean_Data`; (4) Báo cáo kiểm toán tỷ lệ dữ liệu sạch và đề xuất cải tiến TMS."
        ),
        "rubric": [
            {
                "name": "Phân tích chính xác trùng tiến trình và ngoại lệ nghiệp vụ",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Xử lý đúng quy tắc trùng tiến trình: giữ dòng `Lan_Cap_Nhat = 2` cho `GHN-701` (`Giao thanh cong`) và `GHN-706` (`Hoan hang`), loại bản ghi cũ `Lan_Cap_Nhat = 1` thay vì xóa ngẫu nhiên (1.5 điểm).",
                    "Phân định sắc bén `GHN-702` (`Dien tu` 18,5 triệu = hợp lệ) khác hoàn toàn `GHN-704` (`Thoi trang` 0,6kg COD 35 triệu = nghi lỗi nhập thừa số 0 cần cô lập đối chiếu shop) (1.5 điểm)."
                ],
            },
            {
                "name": "Biện luận xử lý 2 dạng ô trống và khối lượng âm",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Phân biệt rõ `GHN-705` (thiếu `Cuoc_Phi_VND` có thể đối chiếu biểu phí theo khối lượng 4,2kg từ bảng giá chuẩn) với `GHN-711` (thiếu `Thu_Ho_COD_VND` tuyệt đối không được đoán, có thể là đơn đã thanh toán trước COD = 0 hoặc thiếu dữ liệu phải hỏi shop) (1.5 điểm).",
                    "Khoanh vùng `GHN-707` (`Khoi_Luong_Kg = -0.5`) cần xác nhận lại phiếu cân nhưng không làm sai lệch số COD 290.000 nếu đã giao thành công (1.0 điểm)."
                ],
            },
            {
                "name": "Triển khai bảng sạch 02_Clean_Data và tính đối soát chính xác",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Hoàn thiện đúng 12 vận đơn duy nhất (`GHN-701`..`GHN-712`), chuẩn hóa 100% nhãn chữ và chuyển `620.000 d` -> `620000` (1.5 điểm).",
                    "Tính đúng tổng COD của nhóm `Chot thanh toan` sạch hoàn toàn (`GHN-701`, `GHN-702`, `GHN-703`, `GHN-708`, `GHN-709`, `GHN-710`, `GHN-712` = 43.060.000 VND; nếu tính cả `GHN-705` đã có COD = 44.310.000 VND) và tách rõ đơn hoàn `GHN-706` (1.0 điểm)."
                ],
            },
            {
                "name": "Báo cáo kiểm toán 03_Data_Quality_Audit và chuẩn trình bày",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Tính tỷ lệ bản ghi sạch ngay lần đầu, đề xuất 3 cơ chế phòng ngừa trên TMS (xuất duy nhất bản ghi trạng thái mới nhất, khóa `Khoi_Luong > 0`, cảnh báo ngưỡng COD theo ngành hàng) (1.5 điểm).",
                    "Đạt 600 - 800 từ, link Google Sheets đủ 3 sheet truy cập ổn định (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M4",
        "bt": "BT2",
        "time_min": 55,
        "title": "Xử lý xung đột dữ liệu đơn sỉ - đơn lẻ và kiểm toán chất lượng bảng bán hàng tại Juno",
        "context": (
            "Juno bán lẻ trực tiếp cho khách hàng cá nhân (1 - 3 đôi/đơn) đồng thời thỉnh thoảng tiếp nhận đơn đặt đồng phục công sở từ doanh nghiệp (15 - 30 đôi/đơn). "
            "Khi cả hai loại đơn nằm chung một bảng xuất bán chưa có cột phân loại rõ ràng, nhân viên làm sạch dễ nhầm đơn doanh nghiệp thật là lỗi ngoại lệ hoặc bỏ sót đơn bị trùng trạng thái."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm toán Dữ liệu tại Juno. Bảng 15 dòng giao dịch tháng 03/2025 tại khu vực TP.HCM có nhiều ca 'xám': đơn 25 đôi cho khách doanh nghiệp, đơn 180 đôi cho khách cá nhân, trùng mã đơn khác trạng thái thanh toán, thiếu chiết khấu và sai đơn vị tiền. Bạn cần thiết lập bộ quy tắc quyết định và kiểm toán dữ liệu."
        ),
        "data_intro": (
            "Bảng 15 dòng giao dịch mẫu có các ca lỗi xám tại cụm cửa hàng Juno TP.HCM:"
        ),
        "data_table": """| Ma_Don | Loai_KH | San_Pham | So_Luong | Don_Gia_VND | Chiet_Khau_Pct | Trang_Thai | Lan_Cap_Nhat |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- | :---: |
| JN-801 | Ca nhan | Giay cao got | 2 | 550000 | 0% | Cho thanh toan | 1 |
| JN-801 | Ca nhan | Giay cao got | 2 | 550000 | 0% | Da thanh toan | 2 |
| JN-802 | Doanh nghiep | Giay cong so | 25 | 550000 | 15% | Da thanh toan | 1 |
| JN-803 | ca nhan | Tui xach tay | 1 | 690.000 d | 5% | Da thanh toan | 1 |
| JN-803 | ca nhan | Tui xach tay | 1 | 690.000 d | 5% | Da thanh toan | 1 |
| JN-804 | Ca nhan | Giay bet | 180 | 450000 | 0% | Da thanh toan | 1 |
| JN-805 | Ca nhan | Tui deo cheo | 1 | 520000 |  | Da thanh toan | 1 |
| JN-806 | Doanh nghiep | Tui cong so | 20 | 720000 | 15% | Da thanh toan | 1 |
| JN-807 | Ca nhan | Giay cao got | 1 | 550000 | 0% | Da thanh toan | 1 |
| JN-807 | Ca nhan | Giay cao got | 1 | 550000 | 0% | Hoan tra | 2 |
| JN-808 | Ca nhan | Giay bet | -2 | 450000 | 0% | Da thanh toan | 1 |
| JN-809 | doanh nghiep | Giay cong so | 18 | 550000 | 12% | da thanh toan | 1 |
| JN-810 | Ca nhan | Tui xach tay | 2 | 690000 | 85% | Da thanh toan | 1 |
| JN-811 | Ca nhan | Giay cao got | 1 | 550000 | 0% | Da thanh toan | 1 |
| JN-812 | Ca nhan | Tui deo cheo | 2 | 520000 | 5% | Da thanh toan | 1 |""",
        "tasks": [
            "Nhập bảng vào `01_Raw_Data` và phân tích rạch ròi 3 nhóm vấn đề: **Ngoại lệ hợp lệ theo loại khách** (`JN-802` 25 đôi và `JN-806` 20 túi của `Doanh nghiep`) vs **Ngoại lệ lỗi nhập** (`JN-804` khách cá nhân mua 180 đôi giày bệt; `JN-808` số âm `-2`; `JN-810` chiết khấu `85%`), cùng **Trùng tiến trình** (`JN-801`, `JN-807`) và **Ô trống** (`JN-805`).",
            "Xây dựng **Bộ quy tắc quyết định minh bạch** cho từng ca: giữ dòng mới nhất `Lan_Cap_Nhat = 2` (nêu rõ tác động của `JN-807` chuyển sang `Hoan tra`), thiết lập ngưỡng số lượng phân tầng theo `Loai_KH` (`Ca nhan <= 10`, `Doanh nghiep <= 100`), và nêu hướng xử lý ô trống `Chiet_Khau_Pct` tại `JN-805`.",
            "Hoàn thiện bảng sạch trên `02_Clean_Data` (đúng 12 đơn duy nhất `JN-801`..`JN-812`), tính cột `Doanh_Thu_Thuc_VND` (`=D2*E2*(1-F2)`), gắn cột `Trang_Thai_QA` và cài đặt **Conditional Formatting Custom Formula** cảnh báo đơn cá nhân có `So_Luong > 10` hoặc `Chiet_Khau_Pct > 30%`.",
            "Lập **Báo cáo kiểm toán chất lượng dữ liệu (`03_Data_Quality_Audit`)** tổng hợp số lượng bản ghi sạch, bản ghi hoàn trả, bản ghi cô lập và định lượng chênh lệch doanh thu giữa bảng thô và bảng sạch."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo kiểm toán Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_Data_Quality_Audit`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân định đơn sỉ doanh nghiệp vs lỗi nhập liệu; (2) Bộ quy tắc quyết định cho trùng tiến trình và ô trống; (3) Triển khai `02_Clean_Data` và công thức cảnh báo; (4) Báo cáo kiểm toán và đối chiếu doanh thu."
        ),
        "rubric": [
            {
                "name": "Phân định chuẩn xác đơn doanh nghiệp hợp lệ và ngoại lệ lỗi",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Bảo vệ đúng 3 đơn doanh nghiệp hợp lệ (`JN-802`, `JN-806`, `JN-809` — số lượng 18 - 25 sản phẩm, chiết khấu 12% - 15%) (1.5 điểm).",
                    "Khoanh vùng chính xác `JN-804` (`Ca nhan` mua 180 đôi = 81 triệu nghi gõ thừa số 0 từ 1 hoặc 18?), `JN-808` (`-2`), `JN-810` (`85%` vượt trần khuyến mãi) (1.5 điểm)."
                ],
            },
            {
                "name": "Xử lý đúng trùng tiến trình, trùng hoàn toàn và ô trống",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Giữ bản ghi `Lan_Cap_Nhat = 2` cho `JN-801` (`Da thanh toan`) và `JN-807` (`Hoan tra` — không được tính vào doanh thu thuần), xóa bản trùng hoàn toàn `JN-803` (1.5 điểm).",
                    "Chuẩn hóa `ca nhan`/`doanh nghiep`/`da thanh toan`, chuyển `690.000 d` -> `690000` và nêu rõ nguyên tắc xác minh `JN-805` (trống `Chiet_Khau_Pct` không tự điền `0%` khi chưa kiểm tra mã khuyến mãi trên hóa đơn) (1.0 điểm)."
                ],
            },
            {
                "name": "Triển khai 02_Clean_Data và công thức cảnh báo chéo",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Hoàn thiện 12 đơn duy nhất, tính đúng doanh thu thuần 7 đơn `Da thanh toan` sạch hoàn toàn (`JN-801`, `JN-802`, `JN-803`, `JN-806`, `JN-809`, `JN-811`, `JN-812` = 36.205.500 VND) (1.5 điểm).",
                    "Cài đặt Conditional Formatting Custom Formula `=AND($B2=\"Ca nhan\", $D2>10)` và `=$F2>0.3` hoạt động đúng trên `02_Clean_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Báo cáo kiểm toán 03_Data_Quality_Audit và hình thức",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Lượng hóa tác động nếu bỏ lọt `JN-804` (thổi phồng doanh thu thêm 81 triệu VND — hơn gấp đôi tổng doanh thu thật) và đề xuất quy trình tách mã đơn B2B vs B2C (1.5 điểm).",
                    "Dung lượng 600 - 800 từ, trình bày chặt chẽ, link Google Sheets đủ 3 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M4",
        "bt": "BT3",
        "time_min": 60,
        "title": "Xử lý dữ liệu chuyến đi bất thường và kiểm toán bảng doanh thu đội xe điện tại Xanh SM",
        "context": (
            "Xanh SM vận hành đội xe taxi và xe máy điện tại nhiều tỉnh thành lớn ở Việt Nam, cung cấp cả dịch vụ di chuyển nội thành (2 - 20 km) lẫn dịch vụ đi tỉnh/sân bay đường dài (30 - 120 km). "
            "Khi kiểm toán nhật ký chuyến xe hàng ngày, phân biệt giữa chuyến đi tỉnh hợp lệ với lỗi treo đồng hồ GPS hoặc trùng phiên thanh toán là yêu cầu quan trọng để tính đúng doanh thu tài xế."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm toán Dữ liệu Vận hành tại Xanh SM khu vực Hà Nội. Bảng 15 dòng nhật ký chuyến đi dịch vụ Xanh SM Taxi có nhiều ca lỗi xám: chuyến đi tỉnh 85 km hợp lệ xen lẫn chuyến nội thành ghi nhận 350 km vô lý, trùng mã chuyến do cập nhật trạng thái thanh toán, thiếu quãng đường và cước âm. Bạn cần xây dựng quy tắc quyết định và lập báo cáo kiểm toán."
        ),
        "data_intro": (
            "Bảng 15 dòng nhật ký chuyến đi mẫu tại đội xe Xanh SM Taxi Hà Nội ngày 29/03/2025:"
        ),
        "data_table": """| Ma_Chuyen | Loai_Chuyen | Quang_Duong_Km | Cuoc_Phi_VND | Phu_Phi_VND | Trang_Thai_TT | Lan_Ghi_Nhan |
| :--- | :--- | :---: | :--- | :---: | :--- | :---: |
| XSM-01 | Noi thanh | 6.5 | 115000 | 0 | Cho xac nhan | 1 |
| XSM-01 | Noi thanh | 6.5 | 115000 | 0 | Da thanh toan | 2 |
| XSM-02 | Di tinh | 85.0 | 1250000 | 80000 | Da thanh toan | 1 |
| XSM-03 | noi thanh | 4.2 | 78.000 d | 0 | Da thanh toan | 1 |
| XSM-03 | noi thanh | 4.2 | 78.000 d | 0 | Da thanh toan | 1 |
| XSM-04 | Noi thanh | 350.0 | 5200000 | 0 | Da thanh toan | 1 |
| XSM-05 | San bay | 28.5 | 380000 |  | Da thanh toan | 1 |
| XSM-06 | Noi thanh | 8.0 | 140000 | 0 | Da thanh toan | 1 |
| XSM-06 | Noi thanh | 8.0 | 140000 | 0 | Hoan tien | 2 |
| XSM-07 | San bay | -25.0 | 340000 | 35000 | Da thanh toan | 1 |
| XSM-08 | di tinh | 62.0 | 920000 | 60000 | da thanh toan | 1 |
| XSM-09 | Noi thanh | 0.0 | 95000 | 0 | Da thanh toan | 1 |
| XSM-10 | Noi thanh | 11.2 | 195000 | 0 | Da thanh toan | 1 |
| XSM-11 | San bay | 31.0 | 410000 | 35000 | Da thanh toan | 1 |
| XSM-12 | Noi thanh | 5.4 | -92000 | 0 | Da thanh toan | 1 |""",
        "tasks": [
            "Nhập bảng gốc vào `01_Raw_Data` và phân tích rõ 3 nhóm vấn đề: **Chuyến đường dài hợp lệ** (`XSM-02` 85 km và `XSM-08` 62 km loại `Di tinh`) vs **Lỗi GPS / lỗi nhập liệu** (`XSM-04` nội thành 350 km nghi treo đồng hồ; `XSM-07` âm `-25 km`; `XSM-09` `0 km` nhưng thu 95.000; `XSM-12` cước âm `-92.000`), cùng **Trùng trạng thái** (`XSM-01`, `XSM-06`) và **Ô trống** (`XSM-05`).",
            "Thiết kế **Bộ quy tắc kiểm định theo phân loại chuyến**: đặt ngưỡng kiểm tra `Quang_Duong_Km` theo từng `Loai_Chuyen` (`Noi thanh`: 0,5 - 40 km; `San bay`: 20 - 45 km; `Di tinh`: 40 - 250 km), quy tắc giữ `Lan_Ghi_Nhan` mới nhất và quy tắc xử lý ô trống `Phu_Phi_VND` ở `XSM-05` (chuyến sân bay thường phát sinh phí cầu đường/bến bãi 35.000 nên cần đối chiếu biên lai).",
            "Triển khai bảng sạch chuẩn trên `02_Clean_Data` (đúng 12 chuyến duy nhất `XSM-01`..`XSM-12`), thêm cột `Tong_Thu_VND` (`=D2+E2`) và `Don_Gia_TB_Km` (`=D2/C2`), gắn cột `Trang_Thai_QA` và cài đặt **Conditional Formatting Custom Formula** cảnh báo chuyến `Noi thanh` có `Quang_Duong_Km > 40`, `<= 0` hoặc `Cuoc_Phi_VND <= 0`.",
            "Lập **Báo cáo kiểm toán chất lượng dữ liệu (`03_Data_Quality_Audit`)** tính tỷ lệ chuyến sạch ngay lần đầu, lượng hóa độ lệch doanh thu do lỗi `XSM-04` và trùng lặp, đồng thời đề xuất 3 cơ chế cảnh báo tự động trên ứng dụng tài xế."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 báo cáo kiểm toán Markdown (**600 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_Data_Quality_Audit`).\n"
            "- **Cấu trúc 4 mục:** (1) Phân định chuyến đi tỉnh hợp lệ vs lỗi GPS/nhập liệu; (2) Quy tắc kiểm định theo loại chuyến và trùng tiến trình; (3) Kết quả làm sạch và công thức kiểm soát trên `02_Clean_Data`; (4) Báo cáo kiểm toán và đề xuất cải tiến."
        ),
        "rubric": [
            {
                "name": "Phân định chính xác chuyến đường dài hợp lệ và lỗi GPS",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Bảo vệ đúng 2 chuyến `Di tinh` hợp lệ (`XSM-02`: 85 km ~ 14.706 VND/km; `XSM-08`: 62 km ~ 14.839 VND/km — đơn giá/km rất chuẩn xác) (1.5 điểm).",
                    "Khoanh vùng chính xác 4 bản ghi bất thường (`XSM-04` nội thành 350 km = 5,2 triệu; `XSM-07` `-25 km`; `XSM-09` `0 km` thu 95.000 nghi lỗi định vị GPS; `XSM-12` cước âm) (1.5 điểm)."
                ],
            },
            {
                "name": "Xử lý chuẩn trùng tiến trình, trùng hoàn toàn và ô trống phụ phí",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Giữ đúng `Lan_Ghi_Nhan = 2` cho `XSM-01` (`Da thanh toan`) và `XSM-06` (`Hoan tien`), loại trùng hoàn toàn `XSM-03` và chuyển `78.000 d` -> `78000` (1.5 điểm).",
                    "Giải thích sắc bén lý do không tự điền `0` cho `Phu_Phi_VND` của chuyến `San bay` `XSM-05` vì các chuyến sân bay khác đều có phụ phí 35.000 VND (cần xác minh vé cầu đường) (1.0 điểm)."
                ],
            },
            {
                "name": "Triển khai 02_Clean_Data và công thức kiểm soát tự động",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Hoàn thiện 12 chuyến duy nhất, tính đúng `Tong_Thu_VND` (`=D2+E2`) cho 6 chuyến `Da thanh toan` sạch hoàn toàn (`XSM-01`, `XSM-02`, `XSM-03`, `XSM-08`, `XSM-10`, `XSM-11` = 3.143.000 VND) và cột kiểm tra `=D2/C2` (1.5 điểm).",
                    "Cài đặt Conditional Formatting Custom Formula (`=AND($B2=\"Noi thanh\", $C2>40)`, `=$C2<=0`, `=$D2<=0`) hoạt động chính xác (1.0 điểm)."
                ],
            },
            {
                "name": "Báo cáo kiểm toán 03_Data_Quality_Audit và quy chuẩn trình bày",
                "percent": 20,
                "points": 2.0,
                "details": [
                    "Định lượng rõ tác động của lỗi `XSM-04` (thổi phồng doanh thu thêm 5,2 triệu — vượt tổng doanh thu của 6 chuyến hợp lệ cộng lại) và đề xuất 3 cải tiến kỹ thuật trên App (1.5 điểm).",
                    "Dung lượng 600 - 800 từ, trình bày chuyên nghiệp, link Google Sheets đủ 3 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    # ==================== M5 ====================
    {
        "level": "M5",
        "bt": "BT1",
        "time_min": 60,
        "title": "Thiết kế hệ thống Workspace 3 sheet thu thập và làm sạch dữ liệu đa kênh tại Biti's Hunter",
        "context": (
            "Biti's Hunter phối hợp cùng lúc 3 bộ phận (Cửa hàng tiếp thị, Thương mại điện tử và Đại lý phân phối) để tổng hợp số liệu tiêu thụ hàng tuần cho bộ phận Kế hoạch Sản xuất. "
            "Hiện mỗi bộ phận gửi một file rời rạc, không có quy trình đối soát bàn giao khiến đội phân tích phải tốn nửa ngày mỗi thứ Hai để làm sạch lại từ đầu."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Vận hành Dữ liệu tại Biti's Hunter. Giám đốc Vận hành giao bạn thiết kế trọn bộ **Workspace Chuẩn hóa Thu thập & Làm sạch Dữ liệu 3 Sheet** (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Log_Validation`) trên Google Sheets, chạy kiểm thử trên bộ dữ liệu lỗi đa kênh thực tế và soạn thảo Quy trình bàn giao dữ liệu sạch (Data Handover SOP) liên phòng ban."
        ),
        "data_intro": (
            "Bộ dữ liệu mẫu 12 dòng tổng hợp thô từ 3 kênh (Cửa hàng, TMĐT, Đại lý) tuần 4 tháng 03/2025 của Biti's Hunter dùng để kiểm thử Workspace:"
        ),
        "data_table": """| Ma_Don | Nguon_Kenh | Dong_Giay | Size | So_Doi | Don_Gia_VND | Trang_Thai |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| BT-01 | Cua hang | Hunter X | 41 | 2 | 950000 | Hoan thanh |
| BT-02 | cua hang | Hunter Street | 40 | 1 | 750.000 d | Hoan thanh |
| BT-03 | TMDT | Hunter Core | 42 | 2 | 680000 | Hoan thanh |
| BT-03 | TMDT | Hunter Core | 42 | 2 | 680000 | Hoan thanh |
| BT-04 | Dai ly | Hunter X | 41 | 30 | 950000 | Hoan thanh |
| BT-05 | TMDT | hunter x | 43 | 50 | 950000 | Hoan thanh |
| BT-06 | Cua hang | Hunter Street | 39 | -1 | 750000 | Hoan thanh |
| BT-07 | Dai ly | Hunter Core | 42 |  | 680000 | Hoan thanh |
| BT-08 | tmdt | Hunter X | 40 | 1 | 9500000 | Hoan thanh |
| BT-09 | Cua hang | Hunter Core | 41 | 2 | 680000 | Huy |
| BT-10 | Dai ly | Hunter Street | 40 | 25 | 750000 | hoan thanh |
| BT-11 | TMDT | Hunter Street | 38 | 1 | 750000 | Hoan thanh |""",
        "tasks": [
            "Thiết kế kiến trúc **Workspace 3 sheet chuẩn hóa** trên Google Sheets: `01_Raw_Data` (khóa chỉ đọc/bảo toàn bản gốc), `02_Clean_Data` (cấu trúc chuẩn Tidy Data + cột `Doanh_Thu_VND` + cột `Trang_Thai_QA` + Data Validation + Conditional Formatting cảnh báo chéo), và `03_QA_Log_Validation` (chứa bảng Danh mục chuẩn làm nguồn Dropdown, Nhật ký làm sạch và Bảng tổng kiểm soát tự động bằng `=COUNTA()`, `=SUM()`).",
            "Chạy kiểm thử trọn vẹn bộ dữ liệu mẫu 12 dòng qua Workspace vừa thiết kế: phân biệt chính xác đơn sỉ hợp lệ của kênh `Dai ly` (`BT-04` 30 đôi, `BT-10` 25 đôi) với lỗi bất thường trên kênh lẻ `TMDT` (`BT-05` 50 đôi, `BT-08` đơn giá 9,5 triệu), xử lý trùng `BT-03`, số âm `BT-06`, ô trống `BT-07` và đơn `Huy` `BT-09`.",
            "Thiết kế **Cơ chế Validation tham chiếu động** từ bảng Danh mục trên `03_QA_Log_Validation` (Data Validation dạng *Dropdown from a range*) để khi Biti's Hunter ra mắt dòng giày mới chỉ cần cập nhật 1 chỗ duy nhất.",
            "Soạn thảo **Quy trình đối soát và bàn giao liên phòng ban (Data Handover SOP)** quy định rõ mốc thời gian nộp dữ liệu, tiêu chí đạt chuẩn bàn giao (Quality Gate: 0 trùng, 0 sai kiểu, 100% lỗi ngoại lệ đã phân loại) và trách nhiệm từng bên."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu thiết kế hệ thống & SOP dạng Markdown (**650 - 800 từ**) đính kèm link Google Sheets hoàn chỉnh 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Log_Validation`).\n"
            "- **Cấu trúc 4 mục:** (1) Kiến trúc Workspace 3 sheet và quy ước bảo toàn dữ liệu gốc; (2) Kết quả kiểm thử trên bộ dữ liệu 12 dòng; (3) Thiết kế Dropdown tham chiếu động & Conditional Formatting cảnh báo chéo; (4) Quy trình bàn giao Data Handover SOP."
        ),
        "rubric": [
            {
                "name": "Kiến trúc Workspace 3 sheet chuẩn mực và đồng bộ",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Phân tách rõ chức năng 3 sheet (`01_Raw_Data` nguyên bản, `02_Clean_Data` sạch + Validation/Formatting, `03_QA_Log_Validation` chứa danh mục nguồn + Cleaning Log + Reconciliation) (1.5 điểm).",
                    "Bảng tổng kiểm soát trên `03_QA_Log_Validation` dùng công thức động (`=COUNTA()`, `=SUM()`) đối chiếu số dòng gốc (12) vs số dòng duy nhất (11) (1.0 điểm)."
                ],
            },
            {
                "name": "Kết quả kiểm thử làm sạch và phân định đơn sỉ đại lý vs lỗi",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Bảo vệ đúng 2 đơn `Dai ly` (`BT-04`: 30 đôi, `BT-10`: 25 đôi), cô lập chính xác 4 bản ghi lỗi (`BT-05`: TMDT 50 đôi cần xác minh, `BT-06`: `-1`, `BT-07`: ô trống, `BT-08`: đơn giá `9500000`) và tách riêng đơn `Huy` (`BT-09`) (1.5 điểm).",
                    "Tính chính xác doanh thu 6 đơn `Hoan thanh` sạch hoàn toàn (`BT-01`, `BT-02`, `BT-03`, `BT-04`, `BT-10`, `BT-11` = 52.010.000 VND) bằng công thức `=E2*F2` (1.0 điểm)."
                ],
            },
            {
                "name": "Cơ chế Validation tham chiếu vùng và Conditional Formatting chéo",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thiết lập thực tế Data Validation *Dropdown from a range* trỏ tới bảng danh mục trên `03_QA_Log_Validation` cho `Nguon_Kenh`, `Dong_Giay`, `Trang_Thai` (1.5 điểm).",
                    "Cài đặt Conditional Formatting Custom Formula cảnh báo chéo (ví dụ `=AND($B2<>\"Dai ly\", $E2>10)` và `=$F2>2000000`) trên `02_Clean_Data` (1.0 điểm)."
                ],
            },
            {
                "name": "Tính thực thi của Data Handover SOP và quy chuẩn tài liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "SOP phân định rõ vai trò 3 kênh gửi dữ liệu, bộ phận Kiểm toán dữ liệu (QA) và Kế hoạch Sản xuất, kèm Quality Gate định lượng rõ ràng trước khi bàn giao (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, trình bày chặt chẽ, link Google Sheets đủ 3 sheet hoạt động tốt (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M5",
        "bt": "BT2",
        "time_min": 60,
        "title": "Thiết kế hệ thống thu thập và kiểm soát chất lượng dữ liệu tồn kho nguyên liệu tại Phúc Long Coffee & Tea",
        "context": (
            "Phúc Long Coffee & Tea quản lý chuỗi nguyên liệu đặc thù gồm trà lá nguyên chất, sữa đặc, sữa tươi, trân châu và các loại siro trái cây cho hàng trăm cửa hàng Flagship và Kiosk. "
            "Hàng tuần các cửa hàng gửi bảng tồn kho cuối tuần về phòng Cung ứng nhưng dữ liệu hay bị sai đơn vị (`Kg` vs `Goi`/`Thung`), trùng mã nguyên liệu, thiếu số tồn và gõ âm."
        ),
        "situation": (
            "Bạn là Chuyên viên Thiết kế Quy trình Dữ liệu Chuỗi Cung ứng tại Phúc Long. Bạn cần thiết kế trọn bộ **Workspace 3 Sheet chuẩn hóa** (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Log_Validation`) trên Google Sheets, kiểm thử trên bộ dữ liệu mẫu 12 dòng từ 3 cửa hàng và xây dựng SOP đối soát bàn giao cho đội Cung ứng."
        ),
        "data_intro": (
            "Bảng 12 dòng tồn kho nguyên liệu mẫu có lỗi đa dạng thu thập từ 3 điểm bán Phúc Long cuối tuần 4 tháng 03/2025:"
        ),
        "data_table": """| Ma_NL | Cua_Hang | Nhom_NL | Don_Vi_Chuan | Ton_Cuoi_Tuan | Don_Gia_VND | Han_Su_Dung_Con_Ngay |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| PL-01 | Q1 Flagship | Tra la | Kg | 18 | 420000 | 120 |
| PL-02 | q1 flagship | Sua tuoi | Lit | 45 | 32.000 d | 12 |
| PL-03 | Q3 Flagship | Topping | Kg | 22 | 85000 | 30 |
| PL-03 | Q3 Flagship | Topping | Kg | 22 | 85000 | 30 |
| PL-04 | Q1 Flagship | Siro | Chai | 15 | 195000 | 180 |
| PL-05 | TD Kiosk | Tra la | Gram | 6000 | 420000 | 95 |
| PL-06 | Q3 Flagship | sua tuoi | Lit | -8 | 32000 | 10 |
| PL-07 | TD Kiosk | Topping | Kg |  | 85000 | 25 |
| PL-08 | Q3 Flagship | Siro | Chai | 12 | 1950000 | 150 |
| PL-09 | TD Kiosk | Sua tuoi | Lit | 30 | 32000 | -3 |
| PL-10 | Q1 Flagship | TOPPING | Kg | 28 | 85000 | 28 |
| PL-11 | Q3 Flagship | Tra la | Kg | 14 | 420000 | 110 |""",
        "tasks": [
            "Thiết kế **Workspace 3 Sheet chuẩn hóa** trên Google Sheets: `01_Raw_Data` (bản gốc), `02_Clean_Data` (bảng chuẩn sạch + `Gia_Tri_Ton_VND = E2*F2` + cột `Trang_Thai_QA` + Data Validation + Conditional Formatting) và `03_QA_Log_Validation` (Danh mục chuẩn làm nguồn Dropdown, Nhật ký làm sạch và Bảng đối chiếu tổng kiểm soát động).",
            "Chạy kiểm thử trên bộ dữ liệu 12 dòng: xử lý trùng `PL-03`, chuẩn hóa tên cửa hàng & nhóm nguyên liệu, sửa `32.000 d` -> `32000`, quy đổi chính xác lệch đơn vị `PL-05` (`6000 Gram -> 6 Kg`), và cô lập minh bạch 4 bản ghi lỗi/cảnh báo (`PL-06` tồn âm `-8`, `PL-07` trống tồn, `PL-08` đơn giá siro `1.950.000` nghi thừa số 0, `PL-09` hạn dùng âm `-3` ngày = hàng đã quá hạn cần hủy ngay!).",
            "Cấu hình **Data Validation tham chiếu vùng** từ `03_QA_Log_Validation` cho `Cua_Hang`, `Nhom_NL`, `Don_Vi_Chuan` (`Kg`, `Lit`, `Chai`) và **Conditional Formatting** cảnh báo tự động: tô đỏ khi `Han_Su_Dung_Con_Ngay <= 0` (quá hạn), tô vàng khi `Han_Su_Dung_Con_Ngay <= 14` (cận date), và tô đỏ khi `Ton_Cuoi_Tuan < 0` hoặc ô trống.",
            "Soạn thảo **SOP Bàn giao & Kiểm soát Tồn kho Cuối tuần** gồm 5 chốt kiểm soát bắt buộc giữa Cửa hàng trưởng, Data Analyst và Phòng Cung ứng."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu thiết kế hệ thống & SOP Markdown (**650 - 800 từ**) đính kèm link Google Sheets hoàn chỉnh 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Log_Validation`).\n"
            "- **Cấu trúc 4 mục:** (1) Kiến trúc Workspace 3 sheet; (2) Kết quả kiểm thử làm sạch 12 dòng và quy đổi đơn vị; (3) Cấu hình Validation tham chiếu động & Conditional Formatting phân cấp cảnh báo hạn dùng; (4) SOP 5 chốt kiểm soát cuối tuần."
        ),
        "rubric": [
            {
                "name": "Kiến trúc Workspace 3 sheet và bảng đối chiếu tổng kiểm soát",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tổ chức mạch lạc 3 sheet (`01_Raw_Data` nguyên bản, `02_Clean_Data` chuẩn hóa, `03_QA_Log_Validation` gồm Danh mục chuẩn + Cleaning Log + Reconciliation) (1.5 điểm).",
                    "Có công thức tổng kiểm soát động (`=COUNTA()`, `=SUM()`) đối chiếu số dòng và giá trị tồn kho (1.0 điểm)."
                ],
            },
            {
                "name": "Kiểm thử làm sạch chuẩn xác và phát hiện lô quá hạn sử dụng",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Khử trùng `PL-03`, chuẩn hóa 100% nhãn chữ, sửa `32.000 d` -> `32000`, và quy đổi chính xác `PL-05` (`6000 Gram` -> `6 Kg`, tránh lệch 2,52 tỷ VND thành đúng 2,52 triệu VND) (1.5 điểm).",
                    "Nhận diện sắc bén `PL-09` (`Han_Su_Dung_Con_Ngay = -3`) là hàng đã hết hạn sử dụng cần tách hủy ngay thay vì gộp vào tồn kho sử dụng, đồng thời cô lập `PL-06`, `PL-07`, `PL-08` (1.0 điểm)."
                ],
            },
            {
                "name": "Cơ chế Validation tham chiếu vùng và Conditional Formatting đa cấp",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Áp dụng thực tế Data Validation *Dropdown from a range* trỏ sang `03_QA_Log_Validation` cho 3 cột danh mục và khóa `Don_Vi_Chuan` không cho nhập `Gram` (1.5 điểm).",
                    "Cài đặt đủ Conditional Formatting 2 cấp cho hạn dùng (`<= 0` đỏ, `1..14` vàng) cùng cảnh báo số âm/ô trống (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng SOP 5 chốt kiểm soát và trình bày tài liệu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "SOP 5 chốt kiểm soát rõ trách nhiệm, thời hạn nộp tối Chủ nhật và cơ chế khóa sổ không cho đẩy đơn đặt hàng khi còn lỗi đỏ chưa xử lý (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, văn phong học thuật, link Google Sheets đủ 3 sheet truy cập được (0.5 điểm)."
                ],
            },
        ],
    },
    {
        "level": "M5",
        "bt": "BT3",
        "time_min": 60,
        "title": "Thiết kế hệ thống chuẩn hóa dữ liệu đối tác nhà hàng beFood và SOP nghiệm thu tại Be Group",
        "context": (
            "Dịch vụ giao đồ ăn beFood của Be Group liên tục mở rộng mạng lưới hàng nghìn quán ăn đối tác (Merchant) tại Hà Nội và TP.HCM. "
            "Đội phát triển đối tác (BD) nhập hồ sơ quán mới và mức chiết khấu hoa hồng vào Google Sheets dùng chung trước khi bộ phận Vận hành đưa quán lên ứng dụng, nhưng lỗi nhập liệu thường gây trễ tiến độ mở quán 3 - 5 ngày."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Vận hành Dữ liệu Merchant tại Be Group. Bạn được giao thiết kế trọn bộ **Workspace 3 Sheet chuẩn hóa thu thập & làm sạch hồ sơ đối tác beFood** (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Log_Validation`), kiểm thử trên 12 hồ sơ thô thực tế và ban hành SOP nghiệm thu dữ liệu đầu vào giữa đội BD và đội Vận hành."
        ),
        "data_intro": (
            "Bảng 12 hồ sơ đăng ký đối tác quán ăn beFood thô khu vực TP.HCM tuần 4 tháng 03/2025 dùng để kiểm thử Workspace:"
        ),
        "data_table": """| Ma_Quan | Khu_Vuc | Loai_Am_Thuc | Gia_Mon_TB_VND | Hoa_Hong_Pct | Thoi_Gian_Chuan_Bi_Phut | Trang_Thai_HS |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| BF-01 | Quan 1 | Com van phong | 55000 | 20% | 12 | Du dieu kien |
| BF-02 | quan 1 | Tra sua | 48.000 d | 22% | 8 | Du dieu kien |
| BF-03 | Quan 3 | Bun pho | 62000 | 20% | 10 | Du dieu kien |
| BF-03 | Quan 3 | Bun pho | 62000 | 20% | 10 | Du dieu kien |
| BF-04 | Binh Thanh | Do an nhanh | 75000 | 25% | 15 | Du dieu kien |
| BF-05 | Quan 7 | Com van phong | 60000 | 200% | 12 | Du dieu kien |
| BF-06 | Tan Binh | tra sua | 52000 | 22% | -5 | Du dieu kien |
| BF-07 | Quan 3 | Do an nhanh |  | 25% | 14 | Cho bo sung |
| BF-08 | Binh Thanh | Bun pho | 650000 | 20% | 10 | Du dieu kien |
| BF-09 | QUAN 7 | Com van phong | 58000 | 20% | 95 | Du dieu kien |
| BF-10 | Quan 1 | Tra sua | 55000 | 22% | 9 | du dieu kien |
| BF-11 | Tan Binh | Com van phong | 50000 | 20% | 11 | Du dieu kien |""",
        "tasks": [
            "Thiết kế **Workspace 3 Sheet chuẩn hóa** trên Google Sheets: `01_Raw_Data` (bản gốc BD gửi), `02_Clean_Data` (bảng chuẩn hóa + cột `Trang_Thai_QA` + Data Validation + Conditional Formatting), và `03_QA_Log_Validation` (bảng Danh mục chuẩn cho Dropdown, Nhật ký làm sạch và Bảng tổng kiểm soát tỷ lệ hồ sơ đạt chuẩn).",
            "Chạy kiểm thử trọn vẹn 12 hồ sơ mẫu: xóa trùng `BF-03`, chuẩn hóa `Khu_Vuc`, `Loai_Am_Thuc`, `Trang_Thai_HS`, sửa `48.000 d` -> `48000`, và khoanh vùng cô lập đủ 5 hồ sơ bất thường (`BF-05` hoa hồng `200%`, `BF-06` thời gian chuẩn bị `-5` phút, `BF-07` thiếu giá món TB, `BF-08` giá bún phở `650.000` nghi thừa số 0, `BF-09` thời gian chuẩn bị `95` phút vượt chuẩn giao nhanh).",
            "Thiết lập **Data Validation tham chiếu động** từ `03_QA_Log_Validation` cho `Khu_Vuc`, `Loai_Am_Thuc`, `Trang_Thai_HS` kèm ràng buộc số (`Gia_Mon_TB_VND` từ `15000` đến `300000`, `Hoa_Hong_Pct` từ `10%` đến `35%`, `Thoi_Gian_Chuan_Bi_Phut` từ `3` đến `45`) và **Conditional Formatting** cảnh báo toàn bộ ô ngoài ngưỡng.",
            "Soạn thảo **SOP Nghiệm thu Hồ sơ Đối tác beFood (BD -> QA -> Vận hành App)** quy định rõ tiêu chí duyệt tự động (Fast-track) cho hồ sơ sạch 100% và quy trình trả lại hồ sơ lỗi trong vòng 24 giờ."
        ],
        "deliverables": (
            "- **Hình thức nộp:** 01 tài liệu thiết kế hệ thống & SOP Markdown (**650 - 800 từ**) đính kèm link Google Sheets gồm 3 sheet (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Log_Validation`).\n"
            "- **Cấu trúc 4 mục:** (1) Kiến trúc Workspace 3 sheet; (2) Kết quả kiểm thử làm sạch 12 hồ sơ; (3) Cấu hình Validation tham chiếu động & Conditional Formatting; (4) SOP nghiệm thu và luồng Fast-track."
        ),
        "rubric": [
            {
                "name": "Kiến trúc Workspace 3 sheet và bảng tổng kiểm soát",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Phân tách rõ 3 sheet chuẩn quy trình (`01_Raw_Data`, `02_Clean_Data`, `03_QA_Log_Validation`) với đầy đủ Danh mục nguồn, Cleaning Log và Bảng tổng hợp số lượng bằng công thức `=COUNTA()` (1.5 điểm).",
                    "Bảo toàn 100% dữ liệu gốc để kiểm chứng lịch sử nhập liệu của đội BD (1.0 điểm)."
                ],
            },
            {
                "name": "Kiểm thử làm sạch đầy đủ trên 12 hồ sơ mẫu",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Khử trùng `BF-03` còn 11 hồ sơ duy nhất (`BF-01`..`BF-11`), chuẩn hóa 100% nhãn chữ và đưa `48000` về dạng số (1.0 điểm).",
                    "Phát hiện và cô lập đủ 5 hồ sơ có lỗi/cảnh báo (`BF-05`, `BF-06`, `BF-07`, `BF-08`, `BF-09`), xác định đúng 6 hồ sơ sạch hoàn toàn (`BF-01`, `BF-02`, `BF-03`, `BF-04`, `BF-10`, `BF-11` -> tỷ lệ đạt chuẩn ngay lần đầu 54,5%) (1.5 điểm)."
                ],
            },
            {
                "name": "Thiết lập Validation tham chiếu động và Conditional Formatting",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Cài đặt thực tế *Dropdown from a range* trỏ về `03_QA_Log_Validation` cùng 3 ràng buộc miền giá trị số hợp lý ngành giao đồ ăn (1.5 điểm).",
                    "Cài đặt Conditional Formatting tự động tô cảnh báo cho tất cả các ngưỡng vượt chuẩn (`Hoa_Hong > 35%`, `Thoi_Gian <= 0` hoặc `> 45`, `Gia_Mon > 300000`, ô trống) (1.0 điểm)."
                ],
            },
            {
                "name": "Chất lượng SOP nghiệm thu liên phòng ban và hình thức",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "SOP phân định mạch lạc trách nhiệm BD, QA dữ liệu và Vận hành App, thiết kế luồng Fast-track cho hồ sơ sạch giúp rút ngắn thời gian mở quán từ 3 - 5 ngày xuống <= 24 giờ (2.0 điểm).",
                    "Dung lượng 650 - 800 từ, diễn đạt khoa học, link Google Sheets đủ 3 sheet truy cập ổn định (0.5 điểm)."
                ],
            },
        ],
    },
]

if __name__ == "__main__":
    write_session_btvn(SESSION_FOLDER, SESSION_NUM, SESSION_NAME, ITEMS)
