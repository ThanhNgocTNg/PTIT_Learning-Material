# -*- coding: utf-8 -*-
"""
Tái thiết kế trọn bộ 105 tệp BTVN (Session 01 - Session 07) môn DA101 - Data Analyst Foundation (QTKD K26)
theo Feedback Lần 1 và chuẩn 7 phần BTVN LMS (AGENTS.md).
- 100% số liệu Control Totals lấy trực tiếp từ da101_control_totals.json.
- 100% liên kết Google Drive / Google Sheets / CSV / DATA_DICTIONARY.md lấy từ drive_manifest.json.
- Zero Scope Leakage: S01 không dùng hàm; S02-S03 không tự viết SUMIF/COUNTIF/IFERROR/$;
  S04-S05 tập trung ngày 3 định dạng, SPLIT/LEFT/MID/RIGHT, TRIM/PROPER/SUBSTITUTE/VALUE, IF cơ bản;
  S06-S07 vận dụng SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS/IFERROR/$ và bộ KPI kinh doanh.
- Rubric 100% Bullet List 5 mức (cấm Markdown Table).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import os
import glob

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT,
    "Học liệu đầu ra",
    "QTKD K26",
    "DA101 - Data Analyst Foundation",
)
SCRIPTS_DIR = os.path.join(ROOT, "scripts", "by_course", "da101")
CT_PATH = os.path.join(SCRIPTS_DIR, "da101_control_totals.json")
DM_PATH = os.path.join(SCRIPTS_DIR, "drive_manifest.json")


def fmt_vn(n):
    """Định dạng số nguyên theo chuẩn dấu chấm phân cách hàng nghìn của Việt Nam."""
    if n is None:
        return "0"
    return f"{int(round(n)):,}".replace(",", ".")


LEVELS = {
    1: {
        "code": "M1",
        "label": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
        "minutes": 40,
        "words": "200 – 300 từ",
        "role_prefix": "Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)",
        "autonomy": "thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng",
    },
    2: {
        "code": "M2",
        "label": "Mức 2: Vận dụng nâng cao (VDNC) - FAIR",
        "minutes": 45,
        "words": "250 – 400 từ",
        "role_prefix": "Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)",
        "autonomy": "mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu",
    },
    3: {
        "code": "M3",
        "label": "Mức 3: Phân tích (PT) - MEDIUM",
        "minutes": 50,
        "words": "350 – 450 từ",
        "role_prefix": "Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)",
        "autonomy": "đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất",
    },
    4: {
        "code": "M4",
        "label": "Mức 4: Sáng tạo (ST) - GOOD",
        "minutes": 55,
        "words": "350 – 500 từ",
        "role_prefix": "Chuyên viên Phân tích Cao cấp (Senior Data Analyst)",
        "autonomy": "xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực",
    },
    5: {
        "code": "M5",
        "label": "Mức 5: Thiết kế (TK) - EXCELLENT",
        "minutes": 60,
        "words": "400 – 500 từ",
        "role_prefix": "Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)",
        "autonomy": "tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu",
    },
}


SESSION_META = {
    1: {
        "key": "Session_01",
        "folder": "Session 01 - Tổng quan về phân tích dữ liệu",
        "short_topic": "Tổng quan về phân tích dữ liệu",
        "clo": "CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data – Information – Insight, phân loại kiểu dữ liệu và vận dụng quy trình phân tích 5 bước)",
        "tools_allowed": "mở tệp CSV trên Google Sheets, đóng băng dòng tiêu đề (Freeze), đọc nhanh thanh trạng thái Status Bar (SUM/COUNT/AVERAGE góc phải dưới), phân loại 4 kiểu dữ liệu (Text, Number, Date/Time, Boolean), phân biệt dữ liệu có cấu trúc/phi cấu trúc, xác định cách thức thu thập dữ liệu theo mục tiêu đầu ra và vận dụng quy trình phân tích 5 bước",
        "no_formula_note": "Lưu ý quan trọng: Ở Session 01, sinh viên chỉ sử dụng thao tác giao diện nền tảng (mở CSV, đóng băng tiêu đề Freeze, chọn cột đọc thanh trạng thái Status Bar), tuyệt đối chưa cần viết công thức hàm trên Google Sheets.",
    },
    2: {
        "key": "Session_02",
        "folder": "Session 02 - Tổ chức và làm sạch dữ liệu",
        "short_topic": "Tổ chức và làm sạch dữ liệu",
        "clo": "CLO2 (Nhận diện các lỗi tổ chức dữ liệu theo 6 chiều chất lượng, lập Nhật ký lỗi Audit Log và xử lý lỗi dữ liệu cơ bản trên Google Sheets)",
        "tools_allowed": "4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), nhận diện 6 chiều chất lượng dữ liệu, lập Audit Log, Find & Replace chuẩn hóa danh mục, Remove Duplicates, Filter, Data Validation và Conditional Formatting cơ bản (Is empty, Less than or equal to 0)",
        "no_formula_note": "Lưu ý quan trọng: Ở Session 02, sinh viên thực hiện làm sạch bằng các công cụ giao diện và đối soát kết quả bằng Filter kết hợp thanh trạng thái Status Bar; chưa yêu cầu tự viết hàm điều kiện nâng cao.",
    },
    3: {
        "key": "Session_03",
        "folder": "Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản",
        "short_topic": "Thực hành thu thập và làm sạch dữ liệu cơ bản",
        "clo": "CLO2 (Thực hành trọn vẹn quy trình thu thập, kiểm toán chất lượng và làm sạch dữ liệu kinh doanh đa nguồn ở mức cơ bản)",
        "tools_allowed": "quy trình làm sạch 5 bước chuẩn (Sao lưu -> Chuẩn hóa danh mục bằng Find & Replace theo từ điển -> Remove Duplicates -> Xử lý giá trị thiếu/ngoại lai -> Data Validation & Conditional Formatting cơ bản), lọc chéo Filter phát hiện mâu thuẫn logic và đối soát Status Bar",
        "no_formula_note": "Lưu ý quan trọng: Ở Session 03, sinh viên hoàn thiện quy trình làm sạch bằng công cụ bảng tính cơ bản và kiểm tra đối soát qua Filter/Status Bar, chưa yêu cầu tự viết các hàm tổng hợp có điều kiện.",
    },
    4: {
        "key": "Session_04",
        "folder": "Session 04 - Làm sạch dữ liệu nâng cao",
        "short_topic": "Làm sạch dữ liệu nâng cao",
        "clo": "CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)",
        "tools_allowed": "nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản",
        "no_formula_note": "Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.",
    },
    5: {
        "key": "Session_05",
        "folder": "Session 05 - Thực hành thu thập và làm sạch dữ liệu",
        "short_topic": "Thực hành thu thập và làm sạch dữ liệu",
        "clo": "CLO2 (Thực hành tổng hợp quy trình thu thập, kiểm toán và làm sạch dữ liệu nâng cao đầu-cuối sẵn sàng cho phân tích)",
        "tools_allowed": "Audit Log, khử trùng lặp, chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách trường ghép bằng `SPLIT/LEFT/MID/RIGHT`, làm sạch chuỗi và đơn vị tiền tệ bằng `TRIM/PROPER/SUBSTITUTE/VALUE`, gắn cờ hợp lệ `Valid_Flag` (hoặc `SLA_Flag`) bằng hàm `IF` cơ bản và đối soát qua Filter/Status Bar",
        "no_formula_note": "Lưu ý quan trọng: Ở Session 05, sinh viên thực hành trọn vẹn quy trình làm sạch nâng cao đầu-cuối với nhóm hàm chuỗi/ngày/`IF` cơ bản; việc tổng hợp đối soát thực hiện qua Filter và Status Bar.",
    },
    6: {
        "key": "Session_06",
        "folder": "Session 06 - Các chỉ số phân tích trong kinh doanh",
        "short_topic": "Các chỉ số phân tích trong kinh doanh",
        "clo": "CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)",
        "tools_allowed": "các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số",
        "no_formula_note": "",
    },
    7: {
        "key": "Session_07",
        "folder": "Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh",
        "short_topic": "Thực hành tính toán các chỉ số phân tích kinh doanh",
        "clo": "CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)",
        "tools_allowed": "các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)",
        "no_formula_note": "",
    },
}


# Cấu hình chuyên biệt cho 21 tổ hợp (Session 1..7 × BT 1..3)
CASE_SPECS = {
    # ==================== SESSION 01 ====================
    (1, 1): {
        "dataset": "highlands_store_orders_sample.csv",
        "master": "highlands_store_master.csv",
        "enterprise": "Highlands Coffee",
        "profile": "chuỗi cà phê và đồ uống hiện đại tại thị trường Việt Nam",
        "period": "tháng 03/2025",
        "title_action": "khám phá dữ liệu giao dịch theo ca và chi nhánh",
        "sample_cols": ["Order_ID", "Order_Date", "Store_Branch", "Shift", "Product_Category", "Quantity", "Unit_Price_VND", "Revenue_VND", "Customer_Type"],
        "dims": "Chi nhánh (`Store_Branch`), Ca bán hàng (`Shift`), Nhóm sản phẩm (`Product_Category`) và Nhóm khách hàng (`Customer_Type`)",
        "master_desc": "bảng chuẩn 6 cửa hàng Hà Nội (`highlands_store_master.csv`, 6 dòng × 8 cột) ghi rõ mã cửa hàng, quận, mô hình điểm bán, sức chứa và chỉ tiêu doanh thu tháng",
        "biz_pain": "Ban vận hành khu vực Hà Nội nhận thấy doanh thu giữa 6 cửa hàng và 3 ca (Sáng, Trưa, Tối) có sự chênh lệch rõ rệt nhưng báo cáo hiện tại chỉ dừng ở tổng số cả tháng, chưa phân tách được ca bán hàng nào đóng góp chủ lực và nhóm sản phẩm nào bán chạy theo từng tệp khách hàng.",
        "level_focus": {
            1: ("Mở tệp `highlands_store_orders_sample.csv`, cố định dòng tiêu đề (`Freeze`), phân loại chính xác 11 cột vào 4 kiểu dữ liệu chuẩn (`Text`, `Number`, `Date/Time`, `Boolean`) và chọn cột `Quantity`, `Revenue_VND` đọc tổng trên thanh trạng thái `Status Bar` khớp Control Totals (`803` sản phẩm / `40.320.000 VNĐ`).",
                "Áp dụng quy trình phân tích 5 bước để mô tả bài toán kinh doanh tại 6 cửa hàng Hà Nội và trình bày 01 chuỗi ví dụ cụ thể phân biệt Data – Information – Insight từ dữ liệu tháng 03/2025."),
            2: ("Đối chiếu cấu trúc bảng `highlands_store_orders_sample.csv` với bảng chuẩn `highlands_store_master.csv` (6 cửa hàng Hà Nội), xác định nguồn thu thập dữ liệu tương ứng (POS quầy thu ngân, danh mục cửa hàng) và đọc các chỉ số tổng/trung bình (`SUM`, `AVERAGE`, `COUNT`) trên `Status Bar` cho cột `Quantity`, `Unit_Price_VND`, `Revenue_VND`.",
                "Chỉ ra 02 nhóm thông tin cần bổ sung hoặc đối chiếu từ `highlands_store_master.csv` (`Store_Format`, `Monthly_Target_Revenue_VND`) để giải thích sự khác biệt giữa các điểm bán và cơ cấu khách hàng (`Customer_Type`)."),
            3: ("Phân rã bài toán chênh lệch doanh thu theo ca và chi nhánh thành bộ câu hỏi phân tích gắn với 4 chiều dữ liệu thực có (`Store_Branch`, `Shift`, `Product_Category`, `Customer_Type`) theo đúng quy trình 5 bước.",
                "Đánh giá dữ liệu hiện có trong `highlands_store_orders_sample.csv` và `highlands_store_master.csv` đã đủ trả lời những câu hỏi nào, còn thiếu trường dữ liệu nào (như chi phí nguyên liệu hay lưu lượng khách vào cửa hàng) để giải thích nguyên nhân chênh lệch giữa Ca Sáng, Ca Trưa và Ca Tối."),
            4: ("Xác định 02 lỗ hổng về cách thức thu thập dữ liệu vận hành tại cụm 6 cửa hàng Highlands Coffee (gắn với mục tiêu đầu ra so sánh hiệu quả theo ca và mô hình cửa hàng `Store_Format`).",
                "Đề xuất 02 phương án bổ sung/chuẩn hóa quy trình thu thập dữ liệu POS và điều chỉnh định hướng theo dõi ca bán hàng cho kỳ tháng 04/2025 với ràng buộc không tăng thêm chi phí mặt bằng."),
            5: ("Thiết kế trọn bộ đề cương phân tích theo quy trình 5 bước (Xác định vấn đề – Thu thập dữ liệu theo mục tiêu đầu ra – Làm sạch – Phân tích – Trình bày & Đề xuất) cho cụm 6 cửa hàng Highlands Coffee Hà Nội, kèm bảng phân loại 11 trường dữ liệu chuẩn (kiểu dữ liệu, biến định tính/định lượng) và ma trận câu hỏi phân tích theo Chi nhánh × Ca × Nhóm sản phẩm × Phương thức thanh toán.",
                "Tổng hợp các con số đối soát nền tảng từ `Status Bar` và bảng chuẩn `highlands_store_master.csv`, từ đó xây dựng 03 khuyến nghị quản trị ưu tiên cho Quản lý khu vực."),
        },
    },
    (1, 2): {
        "dataset": "coolmate_d2c_orders_survey.csv",
        "master": None,
        "enterprise": "Coolmate",
        "profile": "thương hiệu thời trang nam bán trực tiếp đến người tiêu dùng (D2C)",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "phân loại nguồn dữ liệu và khám phá đơn hàng D2C",
        "sample_cols": ["Record_ID", "Order_Date", "Quarter", "Region", "Sales_Channel", "Product_Combo", "Quantity", "Net_Revenue_VND", "Order_Status"],
        "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`)",
        "master_desc": None,
        "biz_pain": "Đội ngũ D2C của Coolmate đang tổng hợp dữ liệu đơn hàng kết hợp đánh giá khách hàng cả năm 2025 (`400` bản ghi, gồm cả dữ liệu có cấu trúc và ghi chú phi cấu trúc `Customer_Note`), nhưng các bộ phận đang tranh luận liệu đơn hủy/hoàn trả có đang làm sai lệch nhận định về doanh thu thực tế hay không.",
        "level_focus": {
            1: ("Mở tệp `coolmate_d2c_orders_survey.csv`, cố định dòng tiêu đề (`Freeze`), phân loại chính xác 17 cột theo 4 kiểu dữ liệu (`Text`, `Number`, `Date/Time`, `Boolean`) và tách rõ nhóm cột dữ liệu có cấu trúc với cột dữ liệu phi cấu trúc (`Customer_Note`).",
                "Chọn các cột số (`Quantity`, `Net_Revenue_VND`, `Customer_Rating_5`) đọc tổng/trung bình trên `Status Bar`, đối chiếu với chỉ số Control Totals của `332` đơn `Hoàn thành` ở Mục 4 để giải thích vì sao cần phân tách trạng thái đơn, đồng thời minh họa 01 chuỗi Data -> Information -> Insight."),
            2: ("Phân loại 17 cột theo nguồn thu thập dữ liệu (hệ thống đơn hàng TMĐT/Website, kho vận, khảo sát đánh giá khách hàng) và xác định mục tiêu đầu ra tương ứng cho từng nhóm cột.",
                "Đọc nhanh các nhóm phản hồi phổ biến trong cột phi cấu trúc `Customer_Note` và đối chiếu cơ cấu trạng thái đơn (`332` Hoàn thành, `38` Đã hủy, `30` Hoàn trả) trong Control Totals để rút ra 02 nhận định ban đầu có dẫn chứng."),
            3: ("Vận dụng quy trình phân tích 5 bước để xây dựng bộ câu hỏi phân tích đa chiều (`Quarter`, `Region`, `Sales_Channel`, `Product_Combo`, `Order_Status`) gắn với vấn đề đơn hủy/hoàn trả của Coolmate.",
                "Phân tích mối liên hệ giữa dữ liệu định lượng (`Net_Revenue_VND`, `Customer_Rating_5`) và dữ liệu phi cấu trúc (`Customer_Note`), chỉ rõ rủi ro nếu báo cáo doanh thu gộp chung cả `68` đơn hủy/hoàn trả."),
            4: ("Đánh giá những hạn chế trong cách thức thu thập phản hồi tự do ở cột `Customer_Note` (dữ liệu phi cấu trúc khó thống kê) và tác động của nó đến mục tiêu giảm tỷ lệ hủy/hoàn trả.",
                "Đề xuất 02 phương án chuẩn hóa cách thu thập dữ liệu phản hồi khách hàng D2C (như phân nhóm mã lý do hoàn trả có cấu trúc) và cải thiện trải nghiệm đơn hàng với ràng buộc giữ nguyên mức chiết khấu hiện tại."),
            5: ("Thiết kế kế hoạch phân tích dữ liệu D2C cả năm 2025 theo quy trình 5 bước, bao gồm bản đồ nguồn dữ liệu (Website/TMĐT/CRM/Khảo sát), danh mục chuẩn hóa 17 trường dữ liệu (4 kiểu dữ liệu + có cấu trúc/phi cấu trúc) và ma trận câu hỏi phân tích cho 3 lát cắt (`Quarter`, `Sales_Channel`, `Product_Combo`).",
                "Trình bày 03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên nhằm nâng cao chất lượng thu thập dữ liệu và giảm tỷ lệ hủy/hoàn trả đơn hàng D2C."),
        },
    },
    (1, 3): {
        "dataset": "winmart_fresh_batch_logs.csv",
        "master": None,
        "enterprise": "WinMart+",
        "profile": "chuỗi bán lẻ thực phẩm tươi sống và tiêu dùng nhanh",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "khám phá nhật ký lô hàng thực phẩm tươi sống",
        "sample_cols": ["Batch_ID", "Receive_Date", "Quarter", "Region", "Store_Format", "Fresh_Category", "Received_Qty_Kg", "Spoilage_Qty_Kg", "Batch_Status"],
        "dims": "Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Ngành hàng tươi sống (`Fresh_Category`) và Trạng thái lô (`Batch_Status`)",
        "master_desc": None,
        "biz_pain": "Bộ phận vận hành hàng tươi sống WinMart+ cần theo dõi `380` lô hàng nhập trong năm 2025 gồm Rau củ quả, Thịt tươi sống, Thủy hải sản và Thực phẩm chế biến sẵn. Hiện tượng hủy lô hỏng và hao hụt (`Spoilage_Qty_Kg`) ở các mặt hàng hạn dùng ngắn (`Shelf_Life_Days` 1–3 ngày) đang ảnh hưởng trực tiếp tới hiệu quả quầy hàng.",
        "level_focus": {
            1: ("Mở tệp `winmart_fresh_batch_logs.csv`, cố định dòng tiêu đề (`Freeze`), phân loại 17 cột theo 4 kiểu dữ liệu chuẩn (`Text`, `Number`, `Date/Time`, `Boolean`) và xác định nhóm nguồn dữ liệu vận hành/kho bãi nội bộ.",
                "Chọn các cột số (`Received_Qty_Kg`, `Sold_Qty_Kg`, `Spoilage_Qty_Kg`, `Net_Revenue_VND`) đọc nhanh `SUM`/`AVERAGE` trên `Status Bar`, đối chiếu với Control Totals của `320` lô `Hoàn thành` ở Mục 4 và minh họa 01 chuỗi Data -> Information -> Insight từ nhật ký lô hàng."),
            2: ("Phân loại 17 cột theo nguồn thu thập (nhập kho trung tâm, bán hàng POS, kiểm soát chất lượng quầy tươi sống) và phân biệt rõ cột có cấu trúc với cột ghi chú phi cấu trúc (`Quality_Note`).",
                "Đọc nhanh các ghi chú nổi bật trong `Quality_Note` gắn với chỉ số `Shelf_Life_Days` và cơ cấu trạng thái lô (`320` Hoàn thành, `34` Hủy lô hỏng, `26` Chuyển kho) để rút ra 02 nhận định vận hành có dẫn chứng."),
            3: ("Vận dụng quy trình phân tích 5 bước để xây dựng hệ thống câu hỏi phân tích hao hụt thực phẩm tươi sống theo các chiều thực có (`Fresh_Category`, `Store_Format`, `Region`, `Batch_Status`).",
                "Phân tích mối liên hệ giữa hạn sử dụng ngắn (`Shelf_Life_Days`), dữ liệu ghi chú kiểm soát chất lượng (`Quality_Note`) và rủi ro phát sinh `34` lô bị `Hủy lô hỏng`, chỉ rõ dữ liệu nào cần thu thập thêm để định vị đúng nguyên nhân."),
            4: ("Đánh giá bất cập trong cách ghi nhận thủ công cột `Quality_Note` và cách thu thập dữ liệu hao hụt giữa hai mô hình cửa hàng (`WinMart` và `WinMart+`).",
                "Đề xuất 02 giải pháp chuẩn hóa thu thập dữ liệu kiểm soát chất lượng đầu vào và điều phối đặt hàng cho nhóm hàng có hạn sử dụng ngắn (`Shelf_Life_Days` 1–3 ngày)."),
            5: ("Thiết kế bản đề cương phân tích dữ liệu vận hành hàng tươi sống theo quy trình 5 bước, bao gồm bản đồ nguồn dữ liệu nội bộ, phân loại 17 trường dữ liệu (biến định tính/định lượng, có cấu trúc/phi cấu trúc) và bảng tổng hợp số liệu kiểm tra nền tảng từ `Status Bar`.",
                "Xây dựng danh mục 03 khuyến nghị hành động ưu tiên về quy trình thu thập dữ liệu và kiểm soát tỷ lệ hủy lô hỏng cho năm kế hoạch tiếp theo."),
        },
    },

    # ==================== SESSION 02 ====================
    (2, 1): {
        "dataset": "coolmate_raw_orders_basic.csv",
        "master": "coolmate_product_price_list.csv",
        "enterprise": "Coolmate",
        "profile": "thương hiệu thời trang nam D2C đa kênh",
        "period": "tháng 03/2025",
        "title_action": "kiểm toán chất lượng dữ liệu và làm sạch đơn hàng cơ bản",
        "sample_cols": ["Order_ID", "Order_Date", "Customer_Name", "City", "Channel", "Product_Category", "Quantity", "Unit_Price_VND", "Order_Status"],
        "dims": "Thành phố (`City`), Kênh bán hàng (`Channel`), Danh mục sản phẩm (`Product_Category`) và Trạng thái đơn (`Order_Status`)",
        "master_desc": "bảng giá niêm yết chuẩn 5 dòng sản phẩm (`coolmate_product_price_list.csv`, 5 dòng × 8 cột) quy định đơn giá chuẩn và khoảng số lượng hợp lệ (`Min_Valid_Qty = 1`, `Max_Normal_Qty = 10`)",
        "biz_pain": "Tệp xuất đơn hàng thô tháng 03/2025 (`450` dòng) của Coolmate chứa đồng thời bản ghi trùng lặp, tên thành phố và trạng thái viết không đồng nhất (`Da Nang`/`Đà Nẵng`, `hoàn thành`/`Hoàn thành`), ô trống, số lượng âm/bằng 0, ngoại lai số lượng và đơn giá sai lệch so với bảng giá niêm yết.",
        "level_focus": {
            1: ("Sao lưu tab `01_Raw_Data` sang `02_Working`, lập bảng Nhật ký lỗi (`03_Audit_Log`) ghi nhận các nhóm lỗi theo 6 chiều chất lượng dữ liệu (trùng lặp, ô trống `City`/`Order_Status`, `Quantity <= 0`, sai chính tả danh mục).",
                "Thực hiện chuẩn hóa bằng Find & Replace (`hoàn thành` -> `Hoàn thành`, tên thành phố), chạy Remove Duplicates khử 15 dòng trùng, lọc đơn `Hoàn thành` có `Quantity > 0` và đối soát đúng Control Totals (`301` đơn / `176.492.000 VNĐ`)."),
            2: ("Hoàn thiện Audit Log kèm số lượng dòng lỗi cụ thể sau khi khử trùng (5 ô trống `City`, 3 ô trống `Order_Status`, 4 dòng `Quantity <= 0`, 5 dòng sai giá so với `coolmate_product_price_list.csv`, 2 dòng ngoại lai `Quantity`).",
                "Thực hiện quy trình làm sạch đúng thứ tự (Sao lưu -> Chuẩn hóa danh mục -> Remove Duplicates -> Xử lý thiếu/ngoại lai -> Data Validation) và kiểm tra doanh thu thuần theo từng Kênh (`Channel`) qua Filter + Status Bar."),
            3: ("Chẩn đoán tác động của từng nhóm lỗi tới báo cáo quản trị: so sánh chênh lệch giữa tổng GMV mọi trạng thái có số lượng hợp lệ (`429` đơn / `246.721.000 VNĐ`) với doanh thu thuần thực thu của đơn `Hoàn thành` (`301` đơn / `176.492.000 VNĐ`).",
                "Đối chiếu 5 dòng sai đơn giá với `coolmate_product_price_list.csv` và 2 dòng ngoại lai số lượng, giải thích nguyên tắc giữ hay loại trừ từng loại bản ghi trước khi báo cáo."),
            4: ("Thiết lập Conditional Formatting cơ bản (tô màu ô trống và ô `Quantity <= 0`) kết hợp Data Validation (danh sách thả xuống cho `City`, `Channel`, `Order_Status` và giới hạn số nguyên dương cho `Quantity`) trên tab `02_Clean_Data`.",
                "Phân tích 02 lỗ hổng nhập liệu lớn nhất gây ra lỗi sai giá và trùng mã đơn, từ đó đề xuất 02 quy tắc kiểm soát ngay tại khâu thu thập dữ liệu."),
            5: ("Thiết kế hoàn chỉnh bộ 3 tab chuẩn mực (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) tuân thủ 4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), kèm quy tắc chuẩn hóa đối chiếu `coolmate_product_price_list.csv` và bộ Data Validation ngăn lỗi tái diễn.",
                "Trình bày báo cáo kiểm toán dữ liệu nêu rõ số liệu trước – sau làm sạch, lý giải vì sao thứ tự chuẩn hóa danh mục phải đặt trước Remove Duplicates và đề xuất quy trình nghiệm thu dữ liệu đầu vào hàng tuần."),
        },
    },
    (2, 2): {
        "dataset": "phuclong_pos_raw_logs.csv",
        "master": None,
        "enterprise": "Phúc Long Coffee & Tea",
        "profile": "chuỗi trà và cà phê bán lẻ đa kênh",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "kiểm toán và làm sạch nhật ký POS bán hàng",
        "sample_cols": ["Record_ID", "Order_Date", "Quarter", "Region", "Sales_Channel", "Product_Category", "Quantity", "Net_Revenue_VND", "Order_Status"],
        "dims": "Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Danh mục đồ uống (`Product_Category`) và Trạng thái đơn (`Order_Status`)",
        "master_desc": None,
        "biz_pain": "Nhật ký giao dịch POS năm 2025 (`400` dòng thô) của Phúc Long bị trùng lặp khi đồng bộ máy thu ngân (`16` dòng trùng), sai lệch chữ hoa/thường ở trạng thái đơn hàng và tồn tại `5` dòng có số lượng không hợp lệ (`Quantity <= 0`). Nếu không làm sạch đúng trình tự, doanh thu hệ thống sẽ bị ghi nhận sai lệch.",
        "level_focus": {
            1: ("Sao lưu `01_Raw_Data` sang `02_Working`, rà soát và lập `03_Audit_Log` phân loại các lỗi xuất hiện trong 400 dòng nhật ký POS theo 6 chiều chất lượng dữ liệu.",
                "Chuẩn hóa cột `Order_Status` bằng Find & Replace, chạy Remove Duplicates khử 16 dòng trùng, lọc bỏ 5 dòng `Quantity <= 0` và đối soát đúng `305` đơn Hoàn thành / `74.639.000 VNĐ` qua Status Bar."),
            2: ("Thực hiện đầy đủ quy trình làm sạch 5 bước, bổ sung Data Validation cho cột `Order_Status` và `Quantity`, sau đó dùng Filter + Status Bar tổng hợp doanh thu thuần theo từng Kênh bán hàng (`Sales_Channel`).",
                "Đánh giá mức độ chênh lệch doanh thu giữa dữ liệu thô và dữ liệu sau làm sạch, nêu 02 nhận xét định lượng về cơ cấu doanh thu theo kênh."),
            3: ("Phân tích chi tiết cơ cấu trạng thái sau khử trùng (`310` Hoàn thành trước khi loại Qty lỗi, `39` Đã hủy, `35` Hoàn trả) và đối chiếu 5 dòng `Quantity <= 0` với giá trị `Net_Revenue_VND`.",
                "Kiểm tra sự phân bổ đơn hủy/hoàn trả theo Khu vực (`Region`) và Kênh (`Sales_Channel`) bằng Filter đa điều kiện để chỉ ra nhóm cần ưu tiên kiểm soát."),
            4: ("Thiết lập Conditional Formatting cơ bản cảnh báo số lượng bất thường và ô trống, kết hợp Data Validation khóa danh mục chuẩn cho 3 cột `Region`, `Sales_Channel`, `Order_Status`.",
                "Đề xuất 02 biện pháp khắc phục lỗi đồng bộ trùng lặp POS và nhập sai trạng thái đơn tại quầy thu ngân."),
            5: ("Thiết kế bộ hồ sơ kiểm toán dữ liệu POS gồm 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) đạt chuẩn 4 nguyên tắc tổ chức bảng tính, ghi rõ dấu vết trước – sau làm sạch cho từng loại lỗi.",
                "Tổng hợp đối chiếu doanh thu sạch theo `Quarter` và `Product_Category` bằng Status Bar, từ đó đưa ra 03 khuyến nghị kiểm soát dữ liệu POS cho phòng Vận hành."),
        },
    },
    (2, 3): {
        "dataset": "pharmacity_inventory_raw_check.csv",
        "master": None,
        "enterprise": "Pharmacity",
        "profile": "hệ thống nhà thuốc bán lẻ hiện đại",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "kiểm toán và làm sạch dữ liệu tồn kho – bán hàng nhà thuốc",
        "sample_cols": ["Record_ID", "Order_Date", "Region", "Sales_Channel", "Product_Category", "Stock_On_Hand_Units", "Quantity", "Net_Revenue_VND", "Order_Status"],
        "dims": "Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm dược phẩm (`Product_Category`) và Trạng thái đơn (`Order_Status`)",
        "master_desc": None,
        "biz_pain": "Hệ thống quản lý bán hàng và tồn kho nhà thuốc Pharmacity xuất ra `380` bản ghi thô năm 2025 (`pharmacity_inventory_raw_check.csv`) kèm cột `Stock_On_Hand_Units` và ghi chú dược sĩ (`Pharmacist_Note`). Dữ liệu có `16` dòng trùng lặp, `5` dòng số lượng bán không hợp lệ và sai lệch viết hoa/thường ở trạng thái đơn.",
        "level_focus": {
            1: ("Sao lưu `01_Raw_Data`, rà soát và lập `03_Audit_Log` nhận diện các lỗi trùng lặp, sai chuẩn trạng thái và số lượng bất hợp lệ trong 380 bản ghi.",
                "Chuẩn hóa `Order_Status`, khử 16 dòng trùng bằng Remove Duplicates, lọc loại 5 dòng `Quantity <= 0` và đối soát chuẩn `301` đơn Hoàn thành / `192.705.500 VNĐ` trên Status Bar."),
            2: ("Hoàn thiện làm sạch theo đúng trình tự 5 bước, áp dụng Conditional Formatting tô màu các dòng `Quantity <= 0` và kiểm tra đối chiếu doanh thu sạch theo từng Nhóm sản phẩm (`Product_Category`).",
                "Ghi nhận mức tồn kho trung bình (`Stock_On_Hand_Units`) của từng nhóm sản phẩm qua Status Bar và chỉ ra 02 nhận định vận hành."),
            3: ("Lọc đối chiếu giữa `Product_Category`, `Order_Status` (`Hoàn thành`, `Đã hủy`, `Hoàn trả`) và `Pharmacist_Note` sau khi làm sạch để phát hiện nhóm dược phẩm có tỷ lệ hoàn trả hoặc tồn kho cao bất thường.",
                "Giải thích rủi ro quản trị kho dược phẩm nếu báo cáo không loại bỏ 16 dòng trùng lặp và 5 dòng số lượng lỗi."),
            4: ("Thiết lập bộ Data Validation chuẩn cho `Sales_Channel`, `Product_Category`, `Order_Status` và giới hạn số nguyên dương cho `Quantity`, `Stock_On_Hand_Units`.",
                "Đề xuất 02 giải pháp cải thiện độ chính xác dữ liệu xuất – tồn giữa kênh Nhà thuốc trực tiếp và Website/Hotline giao nhanh."),
            5: ("Thiết kế hoàn chỉnh bảng tính kiểm toán dữ liệu nhà thuốc 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) tuân thủ 4 nguyên tắc tổ chức bảng tính, kèm bảng đối soát Control Totals theo `Region` và `Product_Category` (qua Status Bar).",
                "Xây dựng bộ tiêu chí nghiệm thu dữ liệu hàng tuần (4 tiêu chí định lượng) giúp đội ngũ dược sĩ và vận hành hạn chế lỗi nhập liệu."),
        },
    },

    # ==================== SESSION 03 ====================
    (3, 1): {
        "dataset": "coolmate_multichannel_orders_dirty.csv",
        "master": "coolmate_province_channel_dict.csv",
        "enterprise": "Coolmate",
        "profile": "thương hiệu thời trang nam D2C đa kênh",
        "period": "tháng 03/2025",
        "title_action": "thực hành làm sạch dữ liệu đơn hàng đa kênh theo từ điển chuẩn",
        "sample_cols": ["Order_ID", "Order_Date", "Province", "Sales_Channel", "Product_Line", "Quantity", "Unit_Price_VND", "Shipping_Fee_VND", "Order_Status"],
        "dims": "Tỉnh/Thành phố (`Province`), Kênh bán hàng (`Sales_Channel`), Dòng sản phẩm (`Product_Line`) và Trạng thái đơn (`Order_Status`)",
        "master_desc": "từ điển chuẩn hóa Tỉnh & Kênh (`coolmate_province_channel_dict.csv`, 16 dòng × 8 cột) quy định ánh xạ từ mã viết tắt/sai chính tả sang giá trị chuẩn và mức phí vận chuyển chuẩn",
        "biz_pain": "Tệp đơn hàng đa kênh tháng 03/2025 (`520` dòng thô) của Coolmate tích hợp từ nhiều sàn TMĐT nên phát sinh đồng thời 6 dạng lỗi: `20` dòng trùng lặp, tên tỉnh/kênh viết tắt không đồng nhất, `8` ô trống, `6` dòng số lượng không hợp lệ, `2` dòng ngoại lai số lượng, `5` dòng phí vận chuyển âm và `6` dòng mâu thuẫn giữa trạng thái `Hoàn thành` nhưng vẫn ghi `Return_Reason` (tất cả số đếm lỗi tính trên `500` dòng sau khử trùng).",
        "level_focus": {
            1: ("Sao lưu dữ liệu gốc, đối chiếu `coolmate_province_channel_dict.csv` để chuẩn hóa toàn bộ tên `Province` và `Sales_Channel` bằng Find & Replace, sau đó chạy Remove Duplicates khử 20 bản ghi trùng về đúng 500 dòng duy nhất.",
                "Lập `03_Audit_Log` ghi nhận đủ số dòng lỗi trên 500 bản ghi sau khử trùng và lọc đối soát đúng `376` đơn Hoàn thành hợp lệ / `207.472.000 VNĐ` qua Status Bar."),
            2: ("Hoàn thiện xử lý toàn bộ 5 nhóm lỗi cơ bản (ô trống, `Quantity` lỗi, `Shipping_Fee_VND < 0`, ngoại lai `Quantity`, mâu thuẫn `Order_Status` – `Return_Reason`) bằng Filter và quy ước xử lý minh bạch.",
                "Tổng hợp doanh thu sạch theo `Sales_Channel` và `Province` qua Status Bar, nêu 02 nhận định có dẫn chứng về hiệu quả các kênh bán."),
            3: ("Kiểm tra chéo 6 dòng mâu thuẫn giữa `Order_Status` và `Return_Reason` cùng 5 dòng phí vận chuyển âm bằng bộ lọc 2 điều kiện, phân tích tác động của từng lỗi nếu bị bỏ sót khi lập báo cáo tài chính.",
                "So sánh cơ cấu đơn `Hoàn thành`, `Đã hủy` (`60` đơn) và `Hoàn trả` (`56` đơn) giữa các kênh bán hàng để nhận diện kênh phát sinh lỗi vận hành cao nhất."),
            4: ("Thiết lập Conditional Formatting cơ bản (cảnh báo ô trống, `Quantity <= 0`, `Shipping_Fee_VND < 0`) và Data Validation khóa danh mục chuẩn từ `coolmate_province_channel_dict.csv` trên tab `02_Clean_Data`.",
                "Đề xuất 02 cơ chế phối hợp giữa đội ngũ vận hành sàn TMĐT và kho vận nhằm triệt tiêu lỗi mâu thuẫn trạng thái đơn và phí ship âm."),
            5: ("Thiết kế trọn gói bảng tính chuẩn hóa đa kênh 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) đảm bảo đối soát 100% Control Totals và lưu vết đầy đủ mọi quyết định loại trừ/hiệu chỉnh trên 500 bản ghi sau khử trùng.",
                "Lập bảng tóm tắt chênh lệch trước – sau làm sạch theo 2 chiều (`Sales_Channel` và `Product_Line`) từ Status Bar kèm 03 khuyến nghị kiểm soát chất lượng dữ liệu đầu vào."),
        },
    },
    (3, 2): {
        "dataset": "canifa_omnichannel_dirty_sales.csv",
        "master": None,
        "enterprise": "Canifa",
        "profile": "thương hiệu thời trang gia đình bán lẻ đa kênh",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "thực hành làm sạch dữ liệu bán hàng đa kênh",
        "sample_cols": ["Record_ID", "Order_Date", "Quarter", "Region", "Sales_Channel", "Product_Combo", "Quantity", "Net_Revenue_VND", "Order_Status"],
        "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Trạng thái đơn (`Order_Status`)",
        "master_desc": None,
        "biz_pain": "Báo cáo giao dịch đa kênh năm 2025 của Canifa (`400` dòng thô) gặp tình trạng trùng lặp bản ghi (`16` dòng), tên khu vực/trạng thái chưa đồng nhất và tồn tại `6` dòng số lượng không hợp lệ (sau khử trùng), khiến bộ phận kinh doanh không thể chốt doanh thu thuần chính xác theo từng quý.",
        "level_focus": {
            1: ("Sao lưu `01_Raw_Data`, chuẩn hóa chính tả cột `Order_Status` và `Region` bằng Find & Replace, sau đó dùng Remove Duplicates khử 16 bản ghi trùng về đúng 384 dòng duy nhất.",
                "Lập `03_Audit_Log` ghi nhận 6 dòng `Quantity` lỗi sau khử trùng và lọc đối soát đúng `311` đơn Hoàn thành hợp lệ / `294.350.000 VNĐ` qua Status Bar."),
            2: ("Hoàn thiện làm sạch 384 dòng dữ liệu theo quy trình 5 bước, áp dụng Data Validation khóa danh mục chuẩn và dùng Filter + Status Bar tổng hợp doanh thu thuần theo `Quarter` và `Sales_Channel`.",
                "Chỉ ra 02 nhận định định lượng về biến động doanh thu theo quý và đóng góp của từng kênh phân phối."),
            3: ("Lọc chéo `Region` × `Order_Status` (`Hoàn thành`, `Đã hủy`, `Hoàn trả`) trên tập dữ liệu đã làm sạch để phân tích khu vực nào có tỷ lệ hủy/hoàn trả cao và đối chiếu với `Customer_Note`.",
                "Giải thích sự chênh lệch giữa số đơn thô (`400`), số đơn sau khử trùng (`384`), số đơn Hoàn thành thô (`315`) và số đơn Hoàn thành hợp lệ (`311`)."),
            4: ("Thiết lập Conditional Formatting cơ bản tô màu các bản ghi `Quantity <= 0` hoặc ô trống kết hợp Data Validation trên tab `02_Clean_Data`.",
                "Đề xuất 02 giải pháp cải thiện chất lượng đồng bộ dữ liệu bán hàng giữa cửa hàng Flagship và các sàn TMĐT của Canifa."),
            5: ("Thiết kế bộ 3 tab chuẩn hóa (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) đầy đủ dấu vết kiểm toán, đối soát khớp 100% Control Totals (`311` đơn / `294.350.000 VNĐ` / lợi nhuận gộp `124.241.000 VNĐ`).",
                "Tổng hợp bảng kết quả đối chiếu theo 2 chiều (`Sales_Channel`, `Product_Combo`) bằng Status Bar và trình bày 03 khuyến nghị kiểm soát dữ liệu bán hàng."),
        },
    },
    (3, 3): {
        "dataset": "yody_loyalty_members_dirty.csv",
        "master": None,
        "enterprise": "Yody",
        "profile": "thương hiệu thời trang ứng dụng với hệ thống hội viên thân thiết",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "thực hành làm sạch dữ liệu hội viên và đơn hàng thành viên",
        "sample_cols": ["Member_Order_ID", "Member_ID", "Order_Date", "Province", "Member_Tier", "Sales_Channel", "Points_Earned", "Quantity", "Net_Revenue_VND", "Order_Status"],
        "dims": "Hạng hội viên (`Member_Tier`), Tỉnh/Thành (`Province`), Kênh bán (`Sales_Channel`) và Trạng thái đơn (`Order_Status`)",
        "master_desc": None,
        "biz_pain": "Phòng Chăm sóc Khách hàng Yody cần làm sạch dữ liệu giao dịch hội viên thân thiết năm 2025 (`380` dòng thô gồm mã hội viên `Member_ID`, hạng thành viên `Member_Tier`, điểm tích lũy `Points_Earned` và giá trị đơn). Dữ liệu đang bị trùng `16` bản ghi, sai chuẩn trạng thái đơn và có `5` dòng số lượng không hợp lệ (sau khử trùng), làm sai lệch điểm tích lũy và doanh thu theo hạng thành viên.",
        "level_focus": {
            1: ("Sao lưu `01_Raw_Data`, chuẩn hóa chính tả `Order_Status` và `Province`, chạy Remove Duplicates khử 16 dòng trùng về đúng 364 dòng duy nhất.",
                "Ghi nhận 5 dòng `Quantity` lỗi sau khử trùng vào `03_Audit_Log` và lọc đối soát đúng `293` đơn Hoàn thành hợp lệ / `279.760.400 VNĐ` qua Status Bar."),
            2: ("Hoàn thiện quy trình làm sạch 5 bước, dùng Filter + Status Bar tổng hợp số đơn Hoàn thành, tổng doanh thu thuần và tổng điểm tích lũy (`Points_Earned`) theo từng Hạng hội viên (`Member_Tier`).",
                "Rút ra 02 nhận định về đóng góp doanh thu của các hạng hội viên và mức độ hợp lý của điểm tích lũy."),
            3: ("Lọc chéo `Member_Tier` × `Order_Status` và `Sales_Channel` × `Order_Status` để đánh giá tỷ lệ hủy/hoàn trả của nhóm khách hàng thành viên, đối chiếu với cột `Loyalty_Note`.",
                "Phân tích rủi ro nếu hệ thống vẫn cộng `Points_Earned` cho 16 bản ghi trùng lặp hoặc các đơn `Đã hủy`/`Hoàn trả`."),
            4: ("Áp dụng Conditional Formatting cơ bản phát hiện `Quantity <= 0` và thiết lập Data Validation khóa danh mục chuẩn cho `Member_Tier`, `Sales_Channel`, `Order_Status`.",
                "Đề xuất 02 quy tắc kiểm soát dữ liệu hội viên giúp đồng bộ chính xác điểm thưởng giữa cửa hàng và kênh trực tuyến."),
            5: ("Thiết kế hoàn chỉnh bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) cho dữ liệu hội viên Yody, đối soát khớp 100% Control Totals (`293` đơn / `279.760.400 VNĐ` / lợi nhuận gộp `142.053.400 VNĐ`).",
                "Tổng hợp đối chiếu theo 2 lát cắt (`Member_Tier` và `Province`) bằng Status Bar kèm 03 khuyến nghị nâng cao chất lượng dữ liệu CRM hội viên."),
        },
    },

    # ==================== SESSION 04 ====================
    (4, 1): {
        "dataset": "bitis_hunter_raw_transactions.csv",
        "master": "bitis_hunter_sku_catalog.csv",
        "enterprise": "Biti's Hunter",
        "profile": "thương hiệu giày thể thao nội địa dẫn đầu thị trường",
        "period": "Quý 1/2025 (01/2025 – 03/2025)",
        "title_action": "chuẩn hóa ngày tháng đa định dạng, tách mã SKU và làm sạch chuỗi tiền tệ",
        "sample_cols": ["Transaction_ID", "Order_Date_Raw", "Product_Code_Combo", "Customer_Name_Raw", "Store_Region", "Quantity", "Unit_Price_Raw", "Discount_Raw"],
        "dims": "Tháng (`Order_Month`), Vùng bán hàng (`Store_Region`), Dòng sản phẩm (`Model_Code`), Màu sắc (`Color`) và Kích cỡ (`Size`)",
        "master_desc": "danh mục SKU chuẩn 4 dòng giày (`bitis_hunter_sku_catalog.csv`, 4 dòng × 8 cột) ghi rõ `Model_Code`, tên sản phẩm, phân khúc và giá niêm yết chuẩn",
        "biz_pain": "Tệp giao dịch Quý 1/2025 (`420` dòng) của Biti's Hunter chưa thể tính toán trực tiếp do 4 rào cản kỹ thuật: cột `Order_Date_Raw` trộn lẫn 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang `MM-DD-YYYY`, ví dụ `02-08-2025` là ngày 08/02/2025); cột `Product_Code_Combo` gộp 3 thông tin `Model-Màu-Size` (vd `HSM0061-Xanh-41`); cột `Customer_Name_Raw` thừa khoảng trắng và lộn xộn chữ hoa/thường; hai cột `Unit_Price_Raw` và `Discount_Raw` dính đơn vị tiền tệ (`VNĐ`, `VND`, `đ`, dấu chấm).",
        "level_focus": {
            1: ("Chuẩn hóa cột `Customer_Name_Raw` bằng `TRIM` và `PROPER`, chuyển `Unit_Price_Raw` và `Discount_Raw` sang số chuẩn bằng `SUBSTITUTE` kết hợp `VALUE`, rồi tính cột `Net_Revenue_VND = Quantity * Unit_Price_Clean - Discount_Clean`.",
                "Tách `Product_Code_Combo` thành 3 cột `Model_Code`, `Color`, `Size` bằng `SPLIT` (bọc `TRIM` để tránh khoảng trắng thừa) và đối soát Status Bar khớp `570` đôi / chiết khấu `20.500.000 VNĐ` / doanh thu thuần `683.347.000 VNĐ`."),
            2: ("Xử lý chuẩn hóa cột `Order_Date_Raw` về định dạng ngày chuẩn `YYYY-MM-DD` (phân biệt rõ 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và gạch ngang `MM-DD-YYYY` bằng `IF` + `DATE/LEFT/MID/RIGHT`), kiểm tra bằng MIN/MAX để chắc chắn mọi ngày nằm trong Quý 1/2025.",
                "Đối chiếu cột `Model_Code` sau khi tách với `bitis_hunter_sku_catalog.csv`, sau đó dùng Filter + Status Bar ghi nhận tổng đôi và doanh thu thuần theo từng Vùng (`Store_Region`) và từng Dòng giày (`Model_Code`)."),
            3: ("Bổ sung cột `Valid_Flag` bằng hàm `IF` kiểm tra tính hợp lệ của ngày (thuộc Q1/2025), số lượng (`Quantity > 0`) và đơn giá khớp `bitis_hunter_sku_catalog.csv`.",
                "Dùng Filter + Status Bar đối chiếu doanh thu theo Tháng × Vùng (`Store_Region`) và theo Kích cỡ (`Size`) / Màu sắc (`Color`), phân tích dòng giày và kích cỡ chủ lực của Biti's Hunter trong Quý 1/2025."),
            4: ("Xử lý triệt để các rủi ro kỹ thuật khi dùng `SPLIT` (như mất số 0 đầu nếu có mã thuần số, khoảng trắng thừa) và lỗi chuyển đổi chuỗi tiền tệ lẫn cả dấu chấm lẫn dấu phẩy, kiểm tra bằng cột `ISNUMBER`.",
                "Phân tích mối liên hệ giữa mức chiết khấu (`Discount_Clean`) và doanh thu thuần theo từng Vùng (`Store_Region`) và Màu/Size, đề xuất 02 giải pháp điều chỉnh cơ cấu tồn kho size giày cho Quý 2/2025."),
            5: ("Thiết kế hoàn chỉnh pipeline làm sạch nâng cao trên tab `02_Clean_Data` biến 8 cột thô thành bảng chuẩn hóa đầy đủ (`Order_Date_Clean`, `Model_Code`, `Color`, `Size`, `Customer_Name_Clean`, `Unit_Price_Clean`, `Discount_Clean`, `Net_Revenue_VND`, `Valid_Flag`) không còn lỗi `#VALUE!`.",
                "Đối chiếu 100% Control Totals, tổng hợp số liệu qua Status Bar theo 3 lát cắt (`Order_Month`, `Store_Region`, `Size/Color`) và xây dựng bộ quy ước chuẩn hóa dữ liệu giao dịch cho hệ thống bán lẻ Biti's."),
        },
    },
    (4, 2): {
        "dataset": "juno_warehouse_dispatch_raw.csv",
        "master": None,
        "enterprise": "Juno",
        "profile": "thương hiệu giày dép và túi xách nữ với mạng lưới kho vận đa vùng",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "chuẩn hóa dữ liệu xuất kho vận hành và tách mã quy cách SKU",
        "sample_cols": ["Dispatch_ID", "Dispatch_Date_Raw", "Warehouse_Hub", "Destination_Channel", "SKU_Spec_Combo", "Recipient_Name_Raw", "Quantity", "Net_Revenue_VND", "Order_Status"],
        "dims": "Kho xuất (`Warehouse_Hub`), Kênh đích (`Destination_Channel`), Dòng sản phẩm/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái (`Order_Status`)",
        "master_desc": None,
        "biz_pain": "Nhật ký xuất kho vận hành năm 2025 của Juno (`400` dòng thô) gồm `16` bản ghi trùng lặp, `5` dòng số lượng lỗi, cột `Dispatch_Date_Raw` lẫn 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), cột `SKU_Spec_Combo` gộp 4 trường (`JN02-GiayBupBe-Kem-36`) và cột `Recipient_Name_Raw` nhiều khoảng trắng thừa.",
        "level_focus": {
            1: ("Khử 16 bản ghi trùng về 384 dòng, chuẩn hóa cột `Recipient_Name_Raw` bằng `TRIM/PROPER` và tách `SKU_Spec_Combo` thành 4 cột (`SKU_Code`, `Product_Type`, `Color`, `Size`) bằng `SPLIT` bọc `TRIM`.",
                "Gắn cờ `Valid_Flag` bằng hàm `IF` lọc bỏ 5 dòng `Quantity <= 0` và chỉ giữ đơn `Hoàn thành`, đối soát Status Bar khớp `300` phiếu xuất hoàn thành / `341.675.000 VNĐ`."),
            2: ("Chuẩn hóa cột `Dispatch_Date_Raw` từ 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) về ngày chuẩn, kiểm tra MIN/MAX trong năm 2025.",
                "Dùng Filter + Status Bar tổng hợp số phiếu hoàn thành, tổng `Cartons_Count` và doanh thu thuần theo từng Kho xuất (`Warehouse_Hub`) và Kênh đích (`Destination_Channel`)."),
            3: ("Kết hợp `Valid_Flag` và Filter đa điều kiện để đối chiếu điểm SLA xuất kho (`Dispatch_SLA_Score`) và chi phí logistics (`Logistics_Cost_VND`) theo từng Kho xuất (`Warehouse_Hub`) và Trạng thái (`Order_Status`).",
                "Phân tích nguyên nhân phát sinh đơn hoàn trả (`41` đơn) hoặc hủy (`38` đơn) dựa trên cột `Dispatch_Note` và nhóm sản phẩm tách từ `SKU_Spec_Combo`."),
            4: ("Kiểm tra tính toàn vẹn của toàn bộ cột ngày và cột tách SKU bằng hàm `IF`/`ISNUMBER`, xử lý dứt điểm khoảng trắng thừa trước khi gom nhóm theo `Product_Type` và `Size`.",
                "Đề xuất 02 giải pháp tối ưu điều phối tồn kho giữa các kho vùng (`Warehouse_Hub`) nhằm giảm tỷ lệ hoàn trả và cải thiện `Dispatch_SLA_Score`."),
            5: ("Thiết kế trọn bộ bảng chuẩn hóa xuất kho Juno trên tab `02_Clean_Data` (khử trùng, chuẩn hóa ngày 3 định dạng, tách 4 trường SKU, làm sạch tên người nhận, gắn cờ `Valid_Flag`) kèm `03_Audit_Log`.",
                "Đối soát 100% Control Totals (`300` đơn / `341.675.000 VNĐ` / lợi nhuận gộp `178.282.000 VNĐ`) và tổng hợp 03 khuyến nghị quản trị dữ liệu kho vận cho Juno."),
        },
    },
    (4, 3): {
        "dataset": "routine_campaign_invoices_raw.csv",
        "master": None,
        "enterprise": "Routine",
        "profile": "thương hiệu thời trang công sở và ứng dụng nam nữ",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "chuẩn hóa hóa đơn chiến dịch khuyến mãi và tách mã SKU",
        "sample_cols": ["Invoice_ID", "Invoice_Date_Raw", "Store_Region", "Campaign_Name", "SKU_Combo", "Customer_Name_Raw", "Promo_Code", "Net_Revenue_VND", "Order_Status"],
        "dims": "Khu vực (`Store_Region`), Tên chiến dịch (`Campaign_Name`), Mã ưu đãi (`Promo_Code`) và Dòng sản phẩm/Màu/Size (tách từ `SKU_Combo`)",
        "master_desc": None,
        "biz_pain": "Tệp hóa đơn chiến dịch khuyến mãi năm 2025 của Routine (`380` dòng thô) bị trùng `16` hóa đơn, chứa `5` dòng số lượng lỗi, cột `Invoice_Date_Raw` trộn 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), cột `SKU_Combo` gộp 4 phần (`RT02-QuanTaySlim-Den-31`) và `Customer_Name_Raw` lộn xộn chữ hoa/thường.",
        "level_focus": {
            1: ("Khử 16 dòng trùng về 364 hóa đơn, chuẩn hóa `Customer_Name_Raw` bằng `TRIM/PROPER` và tách `SKU_Combo` thành 4 cột (`SKU_Code`, `Product_Line`, `Color`, `Size`) bằng `SPLIT` bọc `TRIM`.",
                "Gắn cột `Valid_Flag` bằng hàm `IF` lọc bỏ 5 dòng `Quantity <= 0` và giữ hóa đơn `Hoàn thành`, đối soát Status Bar khớp `285` hóa đơn hợp lệ / `250.360.500 VNĐ`."),
            2: ("Chuẩn hóa `Invoice_Date_Raw` từ 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) về định dạng ngày thống nhất, kiểm tra MIN/MAX trong năm 2025.",
                "Dùng Filter + Status Bar tổng hợp số hóa đơn và doanh thu thuần theo từng Chiến dịch (`Campaign_Name`) và Mã ưu đãi (`Promo_Code`)."),
            3: ("Lọc đối chiếu `Campaign_Name` × `Order_Status` (`Hoàn thành`, `Hoàn trả`, `Đã hủy`) và điểm đánh giá `Invoice_Rating_5` để đánh giá chiến dịch nào mang lại doanh thu thực tốt nhất và chiến dịch nào bị hoàn trả nhiều.",
                "Phân tích nhóm sản phẩm và size tách từ `SKU_Combo` kết hợp `Invoice_Note` để chỉ ra nguyên nhân đổi/trả hàng."),
            4: ("Thiết lập cột kiểm tra tính hợp lệ (`Valid_Flag`) bằng hàm `IF` kết hợp kiểm tra định dạng số/ngày, đảm bảo 0 lỗi `#VALUE!` trên toàn bộ 364 hóa đơn sau khử trùng.",
                "Đề xuất 02 điều chỉnh cho cơ cấu mã ưu đãi (`Promo_Code`) hoặc chính sách tư vấn size tại các chiến dịch có tỷ lệ hoàn trả cao."),
            5: ("Thiết kế hoàn chỉnh bảng tính chuẩn hóa hóa đơn chiến dịch 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) đạt chuẩn 100% Control Totals (`285` hóa đơn / `250.360.500 VNĐ` / lợi nhuận gộp `126.603.500 VNĐ`).",
                "Tổng hợp bảng đối chiếu Status Bar theo 3 chiều (`Campaign_Name`, `Store_Region`, `Product_Line`) và đề xuất 03 tiêu chuẩn nhập liệu hóa đơn chiến dịch cho Routine."),
        },
    },

    # ==================== SESSION 05 ====================
    (5, 1): {
        "dataset": "bitis_hunter_q1_dirty_export.csv",
        "master": "bitis_hunter_channel_sla_ref.csv",
        "enterprise": "Biti's Hunter",
        "profile": "thương hiệu giày thể thao phân phối đa kênh",
        "period": "Quý 1/2025 (01/2025 – 03/2025)",
        "title_action": "thực hành tổng hợp làm sạch dữ liệu xuất thô Quý 1 đầu-cuối",
        "sample_cols": ["Order_ID", "Order_Date_Raw", "Channel_Raw", "Customer_Full_Info", "SKU_Spec_Combo", "Quantity", "Unit_Price_Raw", "Promo_Discount_Raw", "Order_Status_Raw"],
        "dims": "Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`)",
        "master_desc": "bảng chuẩn SLA & Kênh bán hàng (`bitis_hunter_channel_sla_ref.csv`, 7 dòng × 8 cột) ánh xạ tên kênh viết sai (`Raw_Channel_Alias` -> `Standard_Channel`) kèm chuẩn SLA xác nhận, giao hàng và trần tỷ lệ hủy đơn",
        "biz_pain": "Tệp xuất thô Quý 1/2025 (`540` dòng) của Biti's Hunter hội tụ đầy đủ lỗi thực tế: `20` bản ghi trùng lặp, `12` dòng số lượng không hợp lệ, cột ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tên kênh viết tắt lộn xộn (`cua hang`, `Website`...), cột `Customer_Full_Info` gộp `Họ tên | Mã tỉnh`, cột `SKU_Spec_Combo` gộp 4 thông tin, đơn giá/chiết khấu dính đơn vị tiền tệ và trạng thái viết hoa/thường lẫn lộn.",
        "level_focus": {
            1: ("Thực hiện quy trình làm sạch đầu-cuối: chuẩn hóa `Channel_Raw` theo `bitis_hunter_channel_sla_ref.csv` và `Order_Status_Raw` bằng Find & Replace, chạy Remove Duplicates khử 20 trùng về 520 dòng, tách `Customer_Full_Info` (dấu `|`) và `SKU_Spec_Combo` (dấu `-`) bằng `SPLIT` bọc `TRIM`.",
                "Chuyển `Unit_Price_Raw` và `Promo_Discount_Raw` sang số bằng `SUBSTITUTE/VALUE`, gắn cờ `Valid_Flag` bằng `IF` lọc bỏ 12 dòng `Quantity` lỗi và đơn `Đã hủy`, đối soát Status Bar khớp `421` đơn Hoàn thành / `648` đôi / `790.277.000 VNĐ`."),
            2: ("Bổ sung chuẩn hóa `Order_Date_Raw` về ngày chuẩn `YYYY-MM-DD` (xử lý đúng quy ước gạch ngang `MM-DD-YYYY`), kiểm tra MIN/MAX trong Quý 1/2025 và chuẩn hóa họ tên bằng `TRIM/PROPER`.",
                "Dùng Filter + Status Bar tổng hợp số đơn Hoàn thành, số đơn `Đã hủy` (`89` đơn) và doanh thu thuần theo từng Kênh chuẩn (`Standard_Channel`), đối chiếu với ngưỡng `Max_Cancel_Rate_Pct` trong bảng SLA."),
            3: ("Lập `03_Audit_Log` ghi đầy đủ dấu vết các lớp lỗi trên 520 dòng sau khử trùng và dùng Filter đa điều kiện đối chiếu doanh thu theo Kênh × Mã tỉnh (tách từ `Customer_Full_Info`) và theo Dòng giày × Size.",
                "Phân tích kênh bán hàng nào có tỷ lệ hủy đơn vượt trần SLA trong `bitis_hunter_channel_sla_ref.csv` và chỉ ra nguyên nhân từ dữ liệu."),
            4: ("Kiểm tra tính toàn vẹn của toàn bộ cột công thức chuẩn hóa (`ISNUMBER` cho ngày và tiền, `TRIM` không còn khoảng trắng thừa ở mã tỉnh/SKU), xử lý triệt để mọi lỗi `#VALUE!`.",
                "Đề xuất 02 giải pháp chuẩn hóa dữ liệu từ nguồn xuất của sàn TMĐT và cửa hàng nhằm giảm tỷ lệ đơn hủy và rút ngắn thời gian làm sạch báo cáo Quý 2."),
            5: ("Thiết kế trọn gói workbook làm sạch đầu-cuối 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) cho 540 bản ghi Biti's Hunter, đảm bảo 100% đối soát Control Totals (`421` đơn / `648` đôi / `790.277.000 VNĐ`).",
                "Tổng hợp bảng đối chiếu theo 3 chiều (`Standard_Channel`, `Province_Code`, `Model_Line`) bằng Status Bar kèm bộ 03 khuyến nghị quản trị chất lượng dữ liệu đa kênh."),
        },
    },
    (5, 2): {
        "dataset": "shopee_fashion_reconciliation_raw.csv",
        "master": None,
        "enterprise": "Shopee Việt Nam (Ngành hàng Thời trang)",
        "profile": "sàn thương mại điện tử với hoạt động đối soát đơn hàng thời trang đa vùng",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "thực hành làm sạch và đối soát dữ liệu đơn hàng thời trang",
        "sample_cols": ["Record_ID", "Order_Date", "Quarter", "Region", "Sales_Channel", "Product_Combo", "Customer_Name", "Unit_Price_VND", "Net_Revenue_VND", "Order_Status"],
        "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán (`Sales_Channel`), Nhóm sản phẩm (tách từ `Product_Combo`) và Trạng thái (`Order_Status`)",
        "master_desc": None,
        "biz_pain": "Đội ngũ đối soát ngành hàng Thời trang Shopee Việt Nam nhận tệp xuất thô năm 2025 (`400` dòng) chứa `16` dòng trùng lặp, `6` dòng số lượng lỗi (sau khử trùng), cột `Order_Date` trộn 3 định dạng và thừa khoảng trắng, cột `Region` có mã viết tắt (`DN` thay vì `Đà Nẵng`), cột `Customer_Name` lộn xộn chữ hoa/thường và `Unit_Price_VND` dính chữ (`190.000 đ`, `520,000 VND`).",
        "level_focus": {
            1: ("Chuẩn hóa mã khu vực viết tắt và `Order_Status`, khử 16 bản ghi trùng về 384 dòng, làm sạch `Customer_Name` bằng `TRIM/PROPER` và chuyển `Unit_Price_VND` sang số bằng `SUBSTITUTE/VALUE` (xóa cả dấu chấm, dấu phẩy, `đ`, `VND`).",
                "Gắn cờ `Valid_Flag` bằng `IF` lọc bỏ 6 dòng `Quantity` lỗi và chỉ giữ đơn `Hoàn thành`, đối soát Status Bar khớp `305` đơn Hoàn thành / `278.270.000 VNĐ`."),
            2: ("Chuẩn hóa cột `Order_Date` từ 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`) sau khi bọc `TRIM`, đồng thời tách cột `Product_Combo` bằng `SPLIT` để lấy mã nhóm và tên dòng sản phẩm.",
                "Dùng Filter + Status Bar ghi nhận số đơn Hoàn thành và doanh thu thuần theo từng Khu vực (`Region`) và Quý (`Quarter`)."),
            3: ("Lập `03_Audit_Log` đầy đủ trên 384 dòng sau khử trùng và lọc đối chiếu tỷ lệ đơn `Hoàn trả` (`38` đơn) và `Đã hủy` (`35` đơn) theo Khu vực × Kênh bán, kết hợp đọc `Customer_Note`.",
                "Phân tích nhóm lỗi định dạng nào gây rủi ro lớn nhất cho quá trình đối soát thanh toán giữa sàn và nhà bán hàng."),
            4: ("Xây dựng lớp kiểm tra hợp lệ bằng hàm `IF` kết hợp `ISNUMBER` cho cột ngày và đơn giá sạch, đảm bảo 0 lỗi `#VALUE!` trên toàn bộ 384 dòng.",
                "Đề xuất 02 biện pháp chuẩn hóa định dạng tệp xuất giữa các gian hàng để giảm sai lệch khi đối soát định kỳ."),
            5: ("Thiết kế hoàn chỉnh bộ 3 tab đối soát (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) khớp 100% Control Totals (`305` đơn / `278.270.000 VNĐ` / lợi nhuận gộp `118.057.000 VNĐ`).",
                "Tổng hợp đối chiếu theo 3 chiều (`Quarter`, `Region`, `Sales_Channel`) qua Status Bar và đề xuất 03 quy tắc kiểm soát dữ liệu đối soát cho ngành hàng Thời trang."),
        },
    },
    (5, 3): {
        "dataset": "tiki_express_shipment_raw.csv",
        "master": None,
        "enterprise": "TikiNow Logistics",
        "profile": "đơn vị giao vận thương mại điện tử với dịch vụ giao nhanh theo cam kết SLA",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "thực hành làm sạch dữ liệu vận đơn và đánh giá cam kết giao hàng SLA",
        "sample_cols": ["Waybill_ID", "Pickup_Date_Raw", "Delivery_Date_Raw", "Origin_Hub", "Destination_Province", "Service_Tier", "SLA_Target_Hours", "Actual_Delivery_Hours", "Shipping_Fee_VND", "Delivery_Status"],
        "dims": "Kho xuất phát (`Origin_Hub`), Tỉnh đích (`Destination_Province`), Gói dịch vụ (`Service_Tier`) và Trạng thái giao (`Delivery_Status`)",
        "master_desc": None,
        "biz_pain": "Trung tâm Điều phối TikiNow Logistics cần làm sạch `380` vận đơn giao hàng năm 2025 (`tiki_express_shipment_raw.csv`) để đánh giá tỷ lệ giao đúng hạn SLA và tổng cước vận chuyển. Dữ liệu thô có `16` vận đơn trùng lặp, `5` dòng `Parcel_Qty` không hợp lệ (sau khử trùng), hai cột `Pickup_Date_Raw` và `Delivery_Date_Raw` trộn 3 định dạng ngày và cột `Recipient_Name_Raw` chưa chuẩn hóa.",
        "level_focus": {
            1: ("Sao lưu `01_Raw_Data`, chuẩn hóa `Delivery_Status` và chạy Remove Duplicates khử 16 vận đơn trùng về 364 dòng duy nhất; chuẩn hóa `Recipient_Name_Raw` bằng `TRIM/PROPER`.",
                "Tạo cột `Valid_Flag` (kiểm tra `Parcel_Qty > 0` và `Delivery_Status = Giao thành công`) và cột `SLA_Flag` bằng hàm `IF(Actual_Delivery_Hours <= SLA_Target_Hours, \"Đúng hạn\", \"Trễ hạn\")`, đối soát Status Bar khớp `278` vận đơn Giao thành công / `17.068.000 VNĐ` phí ship / `146` vận đơn đúng hạn SLA (`52,52%`)."),
            2: ("Chuẩn hóa cả 2 cột `Pickup_Date_Raw` và `Delivery_Date_Raw` từ 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`) về định dạng ngày thống nhất.",
                "Dùng Filter + Status Bar tổng hợp số vận đơn Giao thành công, số vận đơn đúng hạn SLA và tổng phí vận chuyển (`Shipping_Fee_VND`) theo từng Gói dịch vụ (`Service_Tier`) và Kho xuất phát (`Origin_Hub`)."),
            3: ("Lọc đối chiếu `Service_Tier` × `SLA_Flag` và `Origin_Hub` × `Delivery_Status` (`Giao thành công`, `Hoàn hàng`, `Đang giao`) kết hợp cột `Delivery_Note` để chỉ ra tuyến hoặc gói dịch vụ nào có tỷ lệ trễ SLA cao nhất.",
                "Phân tích mối liên hệ giữa trọng lượng kiện hàng (`Package_Weight_Kg`), gói giao nhanh (như `TikiNOW 2H`) và tình trạng trễ cam kết SLA (`52,52%` chung toàn mạng lưới)."),
            4: ("Hoàn thiện `03_Audit_Log` ghi nhận mọi lỗi trùng lặp, số kiện bất hợp lệ và kiểm tra logic ngày giao không nhỏ hơn ngày lấy hàng bằng hàm `IF`.",
                "Đề xuất 02 giải pháp điều phối tuyến giao hoặc điều chỉnh phân bổ kho xuất phát (`Origin_Hub`) nhằm cải thiện tỷ lệ đúng hạn SLA cho các gói giao nhanh."),
            5: ("Thiết kế hoàn chỉnh bộ 3 tab quản trị vận đơn (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) khớp 100% Control Totals (`278` vận đơn Giao thành công / `17.068.000 VNĐ` / `146` đúng hạn SLA = `52,52%`).",
                "Tổng hợp bảng đối chiếu theo 3 chiều (`Origin_Hub`, `Service_Tier`, `Destination_Province`) qua Status Bar kèm 03 khuyến nghị kiểm soát chất lượng dữ liệu và vận hành giao vận."),
        },
    },

    # ==================== SESSION 06 ====================
    (6, 1): {
        "dataset": "mwg_monthly_business_metrics.csv",
        "master": "mwg_category_kpi_benchmarks.csv",
        "enterprise": "Thế Giới Di Động (MWG)",
        "profile": "tập đoàn bán lẻ thiết bị di động và điện máy quy mô toàn quốc",
        "period": "6 tháng đầu năm 2025 (01/2025 – 06/2025)",
        "title_action": "tính toán bộ chỉ số Bán hàng, Tài chính và Marketing bằng hàm điều kiện",
        "sample_cols": ["Month", "Region", "Store_Cluster", "Category", "Website_Traffic", "Total_Orders", "New_Customers", "Revenue_VND", "COGS_VND", "Marketing_Spend_VND"],
        "dims": "Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`) và Ngành hàng (`Category`)",
        "master_desc": "bảng chuẩn KPI theo Ngành hàng × Miền (`mwg_category_kpi_benchmarks.csv`, 12 dòng × 8 cột) quy định `Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct` và `Target_CVR_Pct`",
        "biz_pain": "Ban Điều hành MWG cần đánh giá hiệu quả 6 tháng đầu năm 2025 trên `432` bản ghi (`6 tháng × 3 miền × 4 ngành hàng × 6 cụm điểm bán Store_Cluster`, đủ 432 khóa tổ hợp duy nhất). Dữ liệu mới có các cột đầu vào (`Revenue_VND`, `COGS_VND`, `Marketing_Spend_VND`, `Operating_Cost_VND`, `Website_Traffic`, `Total_Orders`, `New_Customers`), chưa có các cột lợi nhuận và hệ thống KPI tổng hợp theo nguyên lý Tổng tử số / Tổng mẫu số.",
        "level_focus": {
            1: ("Sao lưu `01_Raw_Data`, trên tab `02_Working` tạo 2 cột tính toán động `Gross_Profit = Revenue_VND - COGS_VND` và `Net_Profit = Gross_Profit - Marketing_Spend_VND - Operating_Cost_VND`, đối soát khớp 100% Control Totals (`518.852` đơn / Doanh thu `2.497.598.094.000 VNĐ` / LN gộp `442.721.481.000 VNĐ` / LN ròng `180.736.788.000 VNĐ`).",
                "Lập bảng tổng hợp theo Miền (`Region`) dùng `SUMIF`, khóa `$` và bọc `IFERROR` để tính Doanh thu, Lợi nhuận gộp, Biên LN gộp (`SUM Gross_Profit / SUM Revenue`), AOV và CVR theo đúng nguyên lý Tổng tử số / Tổng mẫu số."),
            2: ("Mở rộng bảng tổng hợp trên tab `03_KPI_Summary` bằng `SUMIFS` và `AVERAGEIFS` theo 2 chiều Miền (`Region`) × Ngành hàng (`Category`), tính đủ bộ chỉ số: Doanh thu, Biên LN gộp, Biên LN ròng, CVR (`Total_Orders / Website_Traffic`) và CPA (`Marketing_Spend / Total_Orders`).",
                "Đối chiếu kết quả từng tổ hợp Miền × Ngành hàng với ngưỡng chuẩn trong `mwg_category_kpi_benchmarks.csv` (`Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct`, `Target_CVR_Pct`) để chỉ ra 02 tổ hợp đạt chuẩn tốt nhất và 02 tổ hợp chưa đạt."),
            3: ("Lập thêm bảng theo dõi biến động theo Tháng (`Month` từ `2025-01` đến `2025-06`) bằng `SUMIF`, tính tốc độ tăng trưởng MoM (%) bọc `IFERROR` cho Doanh thu và Lợi nhuận ròng.",
                "Phân tích nguyên nhân chênh lệch Biên LN ròng, CVR và CPA giữa các Ngành hàng và Cụm điểm bán (`Store_Cluster`), phân biệt rõ giữa quy mô doanh thu lớn và hiệu quả sinh lời thực chất."),
            4: ("Sử dụng `COUNTIFS` và `SUMIFS` để khoanh vùng các Cụm điểm bán (`Store_Cluster`) hoặc Ngành hàng có CVR dưới chuẩn `Target_CVR_Pct`, CPA tăng cao hoặc Biên LN ròng thấp hơn `Target_Net_Margin_Pct` trong `mwg_category_kpi_benchmarks.csv`.",
                "Đề xuất 02 giải pháp tái phân bổ ngân sách Marketing hoặc tối ưu cơ cấu ngành hàng cho 6 tháng cuối năm 2025 kèm chỉ số KPI đo lường cụ thể."),
            5: ("Thiết kế hoàn chỉnh bảng tổng hợp KPI quản trị 3 chiều (`Month`, `Region × Category`, `Store_Cluster`) bằng 100% công thức động (`SUMIF/SUMIFS/COUNTIFS/AVERAGEIFS/IFERROR/$`), tuyệt đối không dùng trung bình cộng của các tỷ lệ phần trăm.",
                "Đánh giá toàn diện hiệu quả Bán hàng – Tài chính – Marketing (`CVR`, `CPA`) 6 tháng đầu năm của MWG so với bảng chuẩn KPI và trình bày 03 khuyến nghị hành động ưu tiên."),
        },
    },
    (6, 2): {
        "dataset": "fptshop_regional_channel_kpis.csv",
        "master": None,
        "enterprise": "FPT Shop",
        "profile": "hệ thống bán lẻ sản phẩm công nghệ và thiết bị điện tử chính hãng",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "tính toán và đối chiếu KPI bán lẻ thiết bị điện tử theo khu vực và kênh",
        "sample_cols": ["Record_ID", "Order_Date", "Region", "Sales_Channel", "Product_Category", "Traffic_Visits", "Quantity", "Net_Revenue_VND", "COGS_VND", "Marketing_Spend_VND", "Order_Status"],
        "dims": "Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Ngành hàng điện tử (`Product_Category`) và Quý (`Quarter`)",
        "master_desc": None,
        "biz_pain": "Ban Kinh doanh FPT Shop cần đánh giá hiệu quả bán lẻ thiết bị điện tử năm 2025 (`400` giao dịch sạch, trong đó `327` đơn Hoàn thành đạt `7.328.300.000 VNĐ` doanh thu thuần và `870.850.000 VNĐ` lợi nhuận gộp). Hiện các nhóm kinh doanh đang đánh giá hiệu quả kênh chỉ qua doanh thu mà chưa tính đồng thời Biên LN gộp, tỷ lệ chuyển đổi (CVR) và chi phí trên mỗi đơn hàng (CPA).",
        "level_focus": {
            1: ("Tạo cột `Gross_Profit = Net_Revenue_VND - COGS_VND` trên tab `02_Working`, đối soát khớp Control Totals cho đơn `Order_Status = Hoàn thành` (`327` đơn / `7.328.300.000 VNĐ` / LN gộp `870.850.000 VNĐ`) bằng `COUNTIF` và `SUMIF`.",
                "Lập bảng tổng hợp theo Kênh bán hàng (`Sales_Channel`) chỉ tính trên đơn Hoàn thành bằng `SUMIFS`/`COUNTIFS` bọc `IFERROR`, tính Doanh thu thuần, Lợi nhuận gộp, Biên LN gộp (%) và AOV."),
            2: ("Mở rộng bảng tổng hợp theo Ngành hàng (`Product_Category`) và Khu vực (`Region`) dùng `SUMIFS`, tính thêm CVR (`Orders / Traffic_Visits`) và CPA (`Marketing_Spend / Orders`) theo nguyên lý Tổng tử số / Tổng mẫu số.",
                "So sánh hiệu quả giữa các ngành hàng điện tử và chỉ ra 02 ngành hàng có Biên LN gộp hoặc hiệu quả chuyển đổi (CVR/CPA) nổi bật nhất."),
            3: ("Lập bảng đối chiếu 2 chiều `Region × Sales_Channel` bằng `SUMIFS`/`COUNTIFS`, tính thêm tỷ lệ hủy/hoàn trả của từng kênh (`COUNTIFS` trạng thái Đã hủy + Hoàn trả chia tổng đơn).",
                "Phân tích nguyên nhân vì sao một số kênh có doanh thu cao nhưng Biên LN gộp sau chiết khấu và chi phí Marketing (CPA) lại bị thu hẹp."),
            4: ("Dùng `SUMIFS` và `AVERAGEIFS` theo Quý (`Quarter`) kết hợp công thức tăng trưởng QoQ bọc `IFERROR` để phát hiện quý hoặc ngành hàng có chi phí Marketing tăng nhanh hơn doanh thu.",
                "Đề xuất 02 giải pháp điều chỉnh cơ cấu kênh bán hoặc chính sách chiết khấu (`Discount_VND`) nhằm cải thiện Biên LN gộp và tối ưu CPA cho FPT Shop."),
            5: ("Thiết kế hoàn chỉnh trang báo cáo KPI bán lẻ điện tử (`03_KPI_Dashboard_Table`) tổng hợp 3 lát cắt (`Sales_Channel`, `Product_Category`, `Quarter × Region`) bằng 100% công thức động khóa `$` và `IFERROR`.",
                "Đưa ra đánh giá tổng hợp về hiệu quả tăng trưởng – sinh lời – marketing (`CVR`, `CPA`) của FPT Shop năm 2025 kèm 03 khuyến nghị hành động có chỉ tiêu KPI cụ thể."),
        },
    },
    (6, 3): {
        "dataset": "cellphones_digital_campaign_metrics.csv",
        "master": None,
        "enterprise": "CellphoneS",
        "profile": "hệ thống bán lẻ thiết bị di động triển khai quảng cáo số đa nền tảng",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "phân tích hiệu quả chiến dịch Digital Marketing và lợi nhuận ngành hàng",
        "sample_cols": ["Campaign_ID", "Campaign_Date", "Region", "Ad_Platform", "Product_Category", "Impressions", "Clicks", "Orders_Completed", "Ad_Spend_VND", "Net_Revenue_VND", "Order_Status"],
        "dims": "Nền tảng quảng cáo (`Ad_Platform`), Khu vực (`Region`), Ngành hàng (`Product_Category`) và Quý (`Quarter`)",
        "master_desc": None,
        "biz_pain": "Phòng Performance Marketing CellphoneS quản lý `380` chiến dịch Digital trong năm 2025 (`326` dòng Hoàn thành đạt `163.798.700.000 VNĐ` doanh thu thuần và `27.544.530.000 VNĐ` lợi nhuận gộp) trên nhiều nền tảng (`Ad_Platform`). Ban lãnh đạo cần bóc tách rõ nền tảng nào tạo ra đơn hàng và lợi nhuận thực thay vì chỉ nhìn vào chỉ số hiển thị (`Impressions`, `Clicks`).",
        "level_focus": {
            1: ("Tạo cột `Gross_Profit = Net_Revenue_VND - COGS_VND` trên tab `02_Working`, dùng `COUNTIF`/`SUMIF` đối soát khớp `326` chiến dịch Hoàn thành / Doanh thu `163.798.700.000 VNĐ` / LN gộp `27.544.530.000 VNĐ`.",
                "Lập bảng tổng hợp theo Nền tảng quảng cáo (`Ad_Platform`) cho các dòng Hoàn thành bằng `SUMIFS` bọc `IFERROR`, tính CTR (`Clicks / Impressions`), CVR (`Orders_Completed / Traffic_Visits`) và CPA (`Ad_Spend / Orders_Completed`)."),
            2: ("Mở rộng bảng KPI theo Ngành hàng (`Product_Category`) và Khu vực (`Region`) bằng `SUMIFS`/`AVERAGEIFS`, tính thêm Biên LN gộp (%) và Lợi nhuận sau chi phí quảng cáo (`Gross_Profit - Ad_Spend`).",
                "Chỉ ra 02 nền tảng quảng cáo có CVR, CPA và hiệu quả lợi nhuận sau quảng cáo tốt nhất, phân biệt rõ giữa nền tảng nhiều lượt nhấp (Vanity/Traffic) với nền tảng sinh lời thực."),
            3: ("Lập bảng đối chiếu 2 chiều `Ad_Platform × Product_Category` bằng `SUMIFS`, so sánh CVR và CPA giữa các nhóm sản phẩm điện tử có đơn giá khác nhau (`Avg_Unit_Price_VND`).",
                "Phân tích nguyên nhân chênh lệch giữa CTR cao và CVR/CPA thực tế, chỉ ra tổ hợp nền tảng – ngành hàng đang có chi phí quảng cáo kém hiệu quả."),
            4: ("Dùng `COUNTIFS` và `SUMIFS` kiểm tra nhóm chiến dịch bị `Đã hủy` (`37`) hoặc `Hoàn trả` (`17`) và phân tích diễn biến CVR, CPA và Biên LN gộp theo 4 Quý (`Quarter`).",
                "Đề xuất 02 phương án tái phân bổ ngân sách `Ad_Spend_VND` giữa các nền tảng quảng cáo với ràng buộc giữ nguyên tổng ngân sách năm."),
            5: ("Thiết kế hoàn chỉnh bảng theo dõi hiệu quả Digital Marketing 3 chiều (`Ad_Platform`, `Product_Category`, `Quarter × Region`) dùng 100% công thức động (`SUMIFS/COUNTIFS/AVERAGEIFS/IFERROR/$`) đúng nguyên lý Tổng tử số / Tổng mẫu số.",
                "Tổng hợp báo cáo đánh giá hiệu quả đầu tư quảng cáo năm 2025 của CellphoneS và đề xuất 03 khuyến nghị tối ưu phễu chuyển đổi từ Impressions -> Clicks -> Orders (`CVR`, `CPA`) -> Lợi nhuận."),
        },
    },

    # ==================== SESSION 07 ====================
    (7, 1): {
        "dataset": "mwg_q2_orders_marketing_finance.csv",
        "master": "mwg_store_cluster_targets.csv",
        "enterprise": "Thế Giới Di Động (MWG)",
        "profile": "tập đoàn bán lẻ điện tử – di động đa kênh",
        "period": "Quý 2/2025 (04/2025 – 06/2025)",
        "title_action": "thực hành tính toán KPI đa chiều và chẩn đoán phân khúc lỗ ròng Quý 2",
        "sample_cols": ["Record_ID", "Month", "Region", "Store_Cluster", "Sales_Channel", "Product_Category", "Orders_Completed", "Orders_Cancelled", "Gross_Revenue_VND", "Discount_VND", "COGS_VND"],
        "dims": "Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`), Kênh bán (`Sales_Channel`) và Ngành hàng (`Product_Category`)",
        "master_desc": "bảng chỉ tiêu 15 Cụm điểm bán (`mwg_store_cluster_targets.csv`, 15 dòng × 8 cột) quy định `Monthly_Target_Net_Rev_VND`, `Target_Net_Margin_Pct`, `Max_Cancel_Rate_Pct` và `Max_Mkt_To_Rev_Pct`",
        "biz_pain": "Báo cáo vận hành Quý 2/2025 của MWG (`540` dòng, phân bổ đều `180` dòng mỗi tháng `2025-04`, `2025-05`, `2025-06`) ghi nhận lợi nhuận ròng tổng dương (`5.005.415.000 VNĐ` trên `391.481.859.000 VNĐ` doanh thu thuần), nhưng ẩn chứa tới `157` dòng bị lỗ ròng (`Net_Profit < 0`). Ban Giám đốc cần bóc tách chính xác phân khúc, kênh và cụm điểm bán nào đang kéo tụt biên lợi nhuận.",
        "level_focus": {
            1: ("Trên tab `02_Working`, lập các cột công thức động: `Net_Revenue = Gross_Revenue_VND - Discount_VND`, `Gross_Profit = Net_Revenue - COGS_VND`, `Net_Profit = Gross_Profit - Marketing_Cost_VND - Operating_Cost_VND`, đối soát khớp 100% Control Totals (`78.679` đơn hoàn thành / `4.573` đơn hủy / DT thuần `391.481.859.000 VNĐ` / LN gộp `47.007.510.000 VNĐ` / LN ròng `5.005.415.000 VNĐ` / `157` dòng lỗ ròng bằng `COUNTIF`).",
                "Lập bảng tổng hợp theo Tháng (`2025-04`, `2025-05`, `2025-06`) và theo Kênh bán (`Sales_Channel`) bằng `SUMIF`/`SUMIFS` bọc `IFERROR` để tính Doanh thu thuần, Biên LN gộp, Biên LN ròng và Tỷ lệ hủy đơn (`Orders_Cancelled / (Orders_Completed + Orders_Cancelled)`)."),
            2: ("Lập bảng tổng hợp theo Ngành hàng (`Product_Category`) và Miền (`Region`) dùng `SUMIFS`, `COUNTIFS` (đếm số dòng lỗ ròng theo từng nhóm) và tính đủ bộ chỉ số: Tỷ lệ chiết khấu (`Discount / Gross_Revenue`), Biên LN ròng, CVR (`Orders_Completed / Traffic_Visits`) và CPA (`Marketing_Cost_VND / Orders_Completed`).",
                "Chỉ ra 02 phân khúc (Kênh hoặc Ngành hàng) tập trung nhiều dòng lỗ ròng nhất trong tổng số 157 dòng lỗ của Quý 2/2025."),
            3: ("Tổng hợp kết quả theo Cụm điểm bán (`Store_Cluster`) bằng `SUMIFS` và đối chiếu trực tiếp với các ngưỡng mục tiêu trong `mwg_store_cluster_targets.csv` (`Target_Net_Margin_Pct`, `Max_Cancel_Rate_Pct`, `Max_Mkt_To_Rev_Pct`).",
                "Phân tích nguyên nhân cốt lõi khiến 157 dòng rơi vào trạng thái lỗ ròng (do chiết khấu sâu, giá vốn cao, chi phí Marketing vượt trần hay chi phí vận hành)."),
            4: ("Dùng `SUMIFS` và `COUNTIFS` bóc tách ma trận 2 chiều `Sales_Channel × Product_Category`, xác định chính xác các ô có Biên LN ròng âm hoặc tỷ lệ chi phí Marketing/Doanh thu vượt ngưỡng chuẩn.",
                "Đề xuất 02 giải pháp cơ cấu lại chiết khấu, kiểm soát tỷ lệ hủy đơn hoặc điều chỉnh ngân sách Marketing cho các phân khúc rủi ro trong Quý 3/2025."),
            5: ("Thiết kế hoàn chỉnh bảng báo cáo KPI tài chính – marketing Quý 2/2025 trên tab `03_KPI_Report` gồm 3 bảng liên hoàn (`Month`, `Sales_Channel × Product_Category`, `Store_Cluster` đối chiếu chỉ tiêu chuẩn) dùng 100% công thức động khóa `$` và `IFERROR`.",
                "Trình bày chẩn đoán toàn diện về 157 dòng lỗ ròng và xây dựng kế hoạch hành động 03 trọng tâm giúp nâng Biên LN ròng toàn hệ thống trong Quý 3/2025."),
        },
    },
    (7, 2): {
        "dataset": "bachhoaxanh_fresh_dry_operations.csv",
        "master": None,
        "enterprise": "Bách Hóa Xanh",
        "profile": "chuỗi siêu thị mini chuyên thực phẩm tươi sống và hàng tiêu dùng thiết yếu",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "thực hành tính toán KPI vận hành nhóm hàng Tươi – Khô và kiểm soát hao hụt",
        "sample_cols": ["Record_ID", "Report_Date", "Region", "Store_Type", "Department", "Product_Group", "Transactions_Count", "Net_Revenue_VND", "COGS_VND", "Shrinkage_Spoilage_VND", "Operating_Cost_VND", "Store_Status"],
        "dims": "Khu vực (`Region`), Loại cửa hàng (`Store_Type`), Khối ngành hàng (`Department`: Tươi/Khô), Nhóm sản phẩm (`Product_Group`) và Trạng thái cửa hàng (`Store_Status`)",
        "master_desc": None,
        "biz_pain": "Ban Vận hành Bách Hóa Xanh cần đánh giá hiệu quả `400` bản ghi vận hành năm 2025 (`39.292.919.000 VNĐ` doanh thu thuần, `9.056.535.000 VNĐ` lợi nhuận gộp) giữa khối Hàng Tươi sống và Hàng Khô, đặc biệt có `64` bản ghi ở trạng thái `Cảnh báo hao hụt` (`Shrinkage_Spoilage_VND`) đe dọa lợi nhuận cửa hàng.",
        "level_focus": {
            1: ("Trên tab `02_Working`, tạo cột `Gross_Profit = Net_Revenue_VND - COGS_VND` và `Net_Operating_Profit = Gross_Profit - Shrinkage_Spoilage_VND - Operating_Cost_VND`, đối soát khớp 100% Control Totals (`400` dòng / DT thuần `39.292.919.000 VNĐ` / LN gộp `9.056.535.000 VNĐ`).",
                "Lập bảng tổng hợp theo Khối ngành hàng (`Department`) và Trạng thái (`Store_Status`) bằng `SUMIF`/`COUNTIF` bọc `IFERROR` để tính Doanh thu thuần, Biên LN gộp (%), Tỷ lệ hao hụt trên doanh thu (`Shrinkage_Spoilage_VND / Net_Revenue_VND`) và Biên lợi nhuận vận hành ròng (%)."),
            2: ("Mở rộng bảng tổng hợp bằng `SUMIFS`/`AVERAGEIFS` theo `Store_Type` và `Product_Group`, tính thêm Tỷ lệ mua hàng (`Transactions_Count / Footfall_Customers`) và Giá trị giỏ hàng thực tế (`SUM Net_Revenue / SUM Transactions_Count`).",
                "So sánh hiệu quả sinh lời sau hao hụt giữa Hàng Tươi sống và Hàng Khô, nêu 02 nhận định định lượng rõ ràng."),
            3: ("Lập bảng chéo `Region × Department` bằng `SUMIFS`/`COUNTIFS` (đếm số bản ghi `Cảnh báo hao hụt` trong từng nhóm), phân tích nguyên nhân khiến 64 bản ghi rơi vào nhóm cảnh báo.",
                "Đánh giá sự đánh đổi giữa vai trò kéo khách (`Footfall_Customers`) của Hàng Tươi sống với chi phí hao hụt (`Shrinkage_Spoilage_VND`) tại từng loại cửa hàng."),
            4: ("Dùng `SUMIFS` và `COUNTIFS` theo dõi diễn biến Tỷ lệ hao hụt và Biên lợi nhuận vận hành theo 4 Quý (`Quarter`) và phát hiện các nhóm sản phẩm (`Product_Group`) có lợi nhuận sau hao hụt thấp nhất.",
                "Đề xuất 02 giải pháp kiểm soát hao hụt hàng tươi sống hoặc tối ưu cơ cấu trưng bày cho nhóm cửa hàng đang `Cảnh báo hao hụt`."),
            5: ("Thiết kế hoàn chỉnh bảng báo cáo KPI vận hành Tươi – Khô trên tab `03_KPI_Report` gồm 3 bảng tổng hợp (`Department × Store_Type`, `Product_Group`, `Quarter × Region`) bằng 100% công thức động khóa `$` và `IFERROR`.",
                "Tổng hợp chẩn đoán hiệu quả vận hành năm 2025 của Bách Hóa Xanh và đề xuất 03 hành động ưu tiên nhằm kiểm soát hao hụt và nâng lợi nhuận vận hành."),
        },
    },
    (7, 3): {
        "dataset": "winmart_store_format_financials.csv",
        "master": None,
        "enterprise": "WinCommerce (WinMart / WinMart+)",
        "profile": "hệ thống bán lẻ hiện đại vận hành song song mô hình siêu thị và cửa hàng tiện lợi",
        "period": "cả năm 2025 (Q1–Q4/2025)",
        "title_action": "thực hành phân tích KPI tài chính cửa hàng theo mô hình WinMart và WinMart+",
        "sample_cols": ["Record_ID", "Month", "Quarter", "Region", "Store_Format", "Category_Mix", "Bills_Count", "Net_Revenue_VND", "COGS_VND", "Rent_Utility_VND", "Staff_Operating_VND", "Store_Status"],
        "dims": "Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Cơ cấu ngành hàng (`Category_Mix`), Quý (`Quarter`) và Trạng thái tài chính (`Store_Status`)",
        "master_desc": None,
        "biz_pain": "Ban Tài chính WinCommerce rà soát `380` bản ghi kết quả kinh doanh cửa hàng năm 2025 (`177.443.649.000 VNĐ` doanh thu thuần, `42.529.942.000 VNĐ` lợi nhuận gộp) phân tách theo mô hình `WinMart` / `WinMart+` và cấu trúc chi phí mặt bằng (`Rent_Utility_VND`) – nhân sự (`Staff_Operating_VND`). Hiện có `58` bản ghi ở trạng thái `Dưới điểm hòa vốn` và `42` bản ghi `Cần rà soát chi phí` cần được lượng hóa nguyên nhân.",
        "level_focus": {
            1: ("Trên tab `02_Working`, tính cột `Gross_Profit = Net_Revenue_VND - COGS_VND` và `Store_Net_Profit = Gross_Profit - Rent_Utility_VND - Staff_Operating_VND`, đối soát khớp 100% Control Totals (`380` dòng / DT thuần `177.443.649.000 VNĐ` / LN gộp `42.529.942.000 VNĐ`).",
                "Lập bảng tổng hợp theo Mô hình cửa hàng (`Store_Format`) và Trạng thái (`Store_Status`) bằng `SUMIF`/`COUNTIF` bọc `IFERROR`, tính Doanh thu thuần, Biên LN gộp (%), Tỷ lệ chi phí mặt bằng/DT, Tỷ lệ chi phí nhân sự/DT và Biên LN ròng cửa hàng (%)."),
            2: ("Mở rộng bảng tổng hợp theo Khu vực (`Region`) và Cơ cấu ngành hàng (`Category_Mix`) dùng `SUMIFS`/`AVERAGEIFS`, tính thêm Tỷ lệ chuyển đổi hóa đơn (`Bills_Count / Footfall_Visits`) và Giá trị hóa đơn bình quân (`SUM Net_Revenue / SUM Bills_Count`).",
                "Chỉ ra mô hình cửa hàng (`Store_Format`) nào có hiệu quả sinh lời tốt nhất và nhóm nào đang chịu áp lực chi phí mặt bằng/nhân sự cao nhất."),
            3: ("Lập bảng đối chiếu 2 chiều `Region × Store_Format` bằng `SUMIFS`/`COUNTIFS` (đếm số bản ghi `Dưới điểm hòa vốn` và số bản ghi `Store_Net_Profit < 0`), phân tích nguyên nhân tài chính của 58 bản ghi dưới điểm hòa vốn.",
                "Đối chiếu cột `Financial_Note` để phân biệt rõ cửa hàng lỗ do doanh thu thấp (thiếu lượt khách/hóa đơn nhỏ) với cửa hàng lỗ do chi phí mặt bằng hoặc nhân sự vượt ngưỡng."),
            4: ("Theo dõi xu hướng Biên LN gộp và Biên LN ròng theo 4 Quý (`Quarter`) dùng `SUMIF` và công thức tăng trưởng QoQ bọc `IFERROR`, nhận diện quý có áp lực chi phí vận hành lớn nhất.",
                "Đề xuất 02 giải pháp tối ưu hiệu quả điểm bán (điều chỉnh cơ cấu hàng bán `Category_Mix`, tối ưu chi phí mặt bằng hoặc ca nhân sự) cho nhóm `Dưới điểm hòa vốn`."),
            5: ("Thiết kế hoàn chỉnh bảng báo cáo KPI tài chính điểm bán trên tab `03_KPI_Report` gồm 3 bảng tổng hợp (`Store_Format`, `Region × Category_Mix`, `Quarter × Store_Status`) dùng 100% công thức động khóa `$` và `IFERROR`.",
                "Trình bày đánh giá toàn diện sức khỏe tài chính chuỗi WinMart / WinMart+ năm 2025 và đề xuất 03 khuyến nghị quản trị chi phí – điểm hòa vốn theo mức độ ưu tiên."),
        },
    },
}


def build_sample_table(ds, cols):
    """Dựng bảng trích xuất 5 dòng đầu chuẩn từ da101_control_totals.json."""
    rows = ds.get("sample_rows", [])[:5]
    use_cols = [c for c in cols if c in ds["columns"]]
    if not use_cols:
        use_cols = ds["columns"][:8]
    header = "| " + " | ".join(use_cols) + " |"
    sep = "| " + " | ".join([":---"] * len(use_cols)) + " |"
    lines = [header, sep]
    for r in rows:
        vals = [str(r.get(c, "")).replace("|", "\\|").strip() for c in use_cols]
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines), len(use_cols)


def build_control_totals_block(session_num, bt_num, ds, master_ds):
    """Dựng khối Control Totals thực chứng 100% từ da101_control_totals.json."""
    fn = ds["filename"]
    rr = ds["raw_rows"]
    cc = ds["col_count"]
    dups = ds["exact_dups"]
    uniq = ds["unique_rows"]
    inv_qty = ds["invalid_qty_or_error_rows"]
    valid_ord = ds["valid_completed_orders"]
    valid_rev = ds["valid_net_revenue_vnd"]
    gp = ds.get("gross_profit_vnd")
    np_ = ds.get("net_profit_vnd")
    ex = ds.get("extra_metrics", {})
    sb = ds.get("status_breakdown_after_dedup", {})

    lines = []
    # Session 01
    if session_num == 1 and bt_num == 1:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** giao dịch sạch (`0` trùng lặp, `0` ô trống) tại **{ex.get('store_count', 6)} cửa hàng Highlands Coffee Hà Nội** trong tháng 03/2025.")
        lines.append(f"  - Tổng số lượng bán ra (`Quantity`): **{fmt_vn(ex.get('total_quantity', 803))}** sản phẩm.")
        lines.append(f"  - Tổng doanh thu (`Revenue_VND`): **{fmt_vn(valid_rev)} VNĐ**.")
    elif session_num == 1 and bt_num == 2:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** dữ liệu sạch (`0` trùng lặp) cả năm 2025 (Q1–Q4/2025), gồm `{sb.get('Hoàn thành', 332)}` đơn `Hoàn thành`, `{sb.get('Đã hủy', 38)}` đơn `Đã hủy`, `{sb.get('Hoàn trả', 30)}` đơn `Hoàn trả`.")
        lines.append(f"  - Số đơn `Hoàn thành` hợp lệ: **{fmt_vn(valid_ord)}** đơn.")
        lines.append(f"  - Tổng doanh thu thuần đơn `Hoàn thành` (`Net_Revenue_VND`): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận gộp đơn `Hoàn thành` (`Net_Revenue_VND - COGS_VND`): **{fmt_vn(gp)} VNĐ**.")
    elif session_num == 1 and bt_num == 3:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** nhật ký lô hàng sạch (`0` trùng lặp) cả năm 2025 (Q1–Q4/2025), gồm `{sb.get('Hoàn thành', 320)}` lô `Hoàn thành`, `{sb.get('Hủy lô hỏng', 34)}` lô `Hủy lô hỏng`, `{sb.get('Chuyển kho', 26)}` lô `Chuyển kho`.")
        lines.append(f"  - Số lô `Hoàn thành` hợp lệ: **{fmt_vn(valid_ord)}** lô.")
        lines.append(f"  - Tổng doanh thu thuần lô `Hoàn thành` (`Net_Revenue_VND`): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận gộp lô `Hoàn thành` (`Net_Revenue_VND - COGS_VND`): **{fmt_vn(gp)} VNĐ**.")

    # Session 02
    elif session_num == 2 and bt_num == 1:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** thô tháng 03/2025; sau khi khử **{dups} bản ghi trùng lặp hoàn toàn** còn **{uniq} dòng duy nhất**.")
        lines.append(f"  - Các lỗi phát hiện trên **{uniq} dòng sau khử trùng**: **{ex.get('blank_city_after_dedup', 5)}** ô trống `City` (bản thô có {ex.get('blank_city_raw', 7)}), **{ex.get('blank_status_after_dedup', 3)}** ô trống `Order_Status`, **{inv_qty}** dòng `Quantity <= 0`, **{ex.get('price_typo_rows_after_dedup', 5)}** dòng sai đơn giá so với bảng niêm yết và **{ex.get('outlier_qty_rows_after_dedup', 2)}** dòng ngoại lai `Quantity`.")
        lines.append(f"  - Cơ cấu trạng thái sau khử trùng và chuẩn hóa chữ hoa/thường: `Hoàn thành` ({sb.get('Hoàn thành', 305)}), `Đang giao` ({sb.get('Đang giao', 83)}), `Đã hủy` ({sb.get('Đã hủy', 44)}), `(Trống)` ({sb.get('(Trống)', 3)}).")
        lines.append(f"  - **Quy tắc đối soát Doanh thu thuần chuẩn** *(sau khử trùng + chuẩn hóa trạng thái + loại `Quantity <= 0` + chỉ tính đơn `Hoàn thành`)*: **{fmt_vn(valid_ord)} đơn** | Doanh thu thuần: **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - *Tham chiếu bổ sung (GMV mọi trạng thái có `Quantity` hợp lệ, gồm cả Đang giao và Đã hủy):* {fmt_vn(ex.get('all_valid_qty_orders_gmv_count', 429))} đơn / {fmt_vn(ex.get('all_valid_qty_orders_gmv_vnd', 246721000))} VNĐ *(không dùng làm Doanh thu thuần)*.")
    elif session_num == 2 and bt_num in (2, 3):
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **{dups} bản ghi trùng lặp** còn **{uniq} dòng duy nhất**.")
        lines.append(f"  - Số dòng `Quantity` bất hợp lệ (`<= 0` hoặc rỗng) tính trên **{uniq} dòng sau khử trùng**: **{inv_qty}** dòng.")
        lines.append(f"  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa `Order_Status` + loại `{inv_qty}` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **{fmt_vn(valid_ord)} đơn** | Doanh thu thuần: **{fmt_vn(valid_rev)} VNĐ** | Lợi nhuận gộp: **{fmt_vn(gp)} VNĐ**.")

    # Session 03
    elif session_num == 3 and bt_num == 1:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** thô tháng 03/2025; sau khi khử **{dups} bản ghi trùng lặp** còn **{uniq} dòng duy nhất**.")
        lines.append(f"  - Các lỗi kiểm toán tính trên **{uniq} dòng sau khử trùng**: **{ex.get('blank_cells_after_dedup', 8)}** ô trống, **{inv_qty}** dòng `Quantity` lỗi, **{ex.get('outlier_qty_after_dedup', 2)}** dòng ngoại lai `Quantity`, **{ex.get('neg_shipping_after_dedup', 5)}** dòng `Shipping_Fee_VND < 0` và **{ex.get('status_return_conflict_after_dedup', 6)}** dòng mâu thuẫn trạng thái (`Hoàn thành` nhưng có `Return_Reason`).")
        lines.append(f"  - Cơ cấu trạng thái sau khử trùng và chuẩn hóa: `Hoàn thành` ({sb.get('Hoàn thành', 382)}), `Đã hủy` ({sb.get('Đã hủy', 60)}), `Hoàn trả` ({sb.get('Hoàn trả', 56)}), `(Trống)` ({sb.get('(Trống)', 2)}).")
        lines.append(f"  - **Quy tắc đối soát Doanh thu thuần chuẩn** *(sau khử trùng + chuẩn hóa + loại `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **{fmt_vn(valid_ord)} đơn** | Doanh thu thuần: **{fmt_vn(valid_rev)} VNĐ**.")
    elif session_num == 3 and bt_num in (2, 3):
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **{dups} bản ghi trùng lặp** còn **{uniq} dòng duy nhất**.")
        lines.append(f"  - Số dòng `Quantity` bất hợp lệ tính trên **{uniq} dòng sau khử trùng**: **{inv_qty}** dòng.")
        lines.append(f"  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa `Order_Status` + loại `{inv_qty}` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **{fmt_vn(valid_ord)} đơn** | Doanh thu thuần: **{fmt_vn(valid_rev)} VNĐ** | Lợi nhuận gộp: **{fmt_vn(gp)} VNĐ**.")

    # Session 04
    elif session_num == 4 and bt_num == 1:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** giao dịch Quý 1/2025 (`0` trùng lặp, `0` dòng số lượng âm).")
        lines.append(f"  - **Quy ước định dạng ngày trong cột `Order_Date_Raw`:** trộn 3 định dạng gồm `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`** (ví dụ `02-08-2025` là ngày 08/02/2025; `02-21-2025` là ngày 21/02/2025).")
        lines.append(f"  - Tổng số lượng bán ra: **{fmt_vn(ex.get('total_pairs', 570))} đôi**.")
        lines.append(f"  - Tổng chiết khấu sau chuẩn hóa (`Discount_Clean`): **{fmt_vn(ex.get('total_discount_vnd', 20500000))} VNĐ**.")
        lines.append(f"  - Tổng doanh thu thuần (`Quantity * Unit_Price_Clean - Discount_Clean`): **{fmt_vn(valid_rev)} VNĐ**.")
    elif session_num == 4 and bt_num in (2, 3):
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **{dups} bản ghi trùng lặp** còn **{uniq} dòng duy nhất**.")
        lines.append(f"  - **Quy ước định dạng ngày:** cột ngày thô trộn 3 định dạng gồm `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.")
        lines.append(f"  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **{inv_qty}** dòng.")
        lines.append(f"  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `{inv_qty}` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **{fmt_vn(valid_ord)} đơn** | Doanh thu thuần: **{fmt_vn(valid_rev)} VNĐ** | Lợi nhuận gộp: **{fmt_vn(gp)} VNĐ**.")

    # Session 05
    elif session_num == 5 and bt_num == 1:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** thô Quý 1/2025; sau khi khử **{dups} bản ghi trùng lặp** còn **{uniq} dòng duy nhất**.")
        lines.append(f"  - **Quy ước định dạng ngày trong `Order_Date_Raw`:** trộn 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.")
        lines.append(f"  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **{inv_qty}** dòng; số đơn `Đã hủy` sau khử trùng: **{sb.get('Đã hủy', 89)}** đơn.")
        lines.append(f"  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `{inv_qty}` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **{fmt_vn(valid_ord)} đơn** | Tổng số lượng: **{fmt_vn(ex.get('total_valid_pairs', 648))} đôi** | Doanh thu thuần: **{fmt_vn(valid_rev)} VNĐ**.")
    elif session_num == 5 and bt_num == 2:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **{dups} bản ghi trùng lặp** còn **{uniq} dòng duy nhất**.")
        lines.append(f"  - **Quy ước định dạng ngày trong `Order_Date`:** trộn 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`** (kèm khoảng trắng thừa cần bọc `TRIM`).")
        lines.append(f"  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **{inv_qty}** dòng.")
        lines.append(f"  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `{inv_qty}` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **{fmt_vn(valid_ord)} đơn** | Doanh thu thuần: **{fmt_vn(valid_rev)} VNĐ** | Lợi nhuận gộp: **{fmt_vn(gp)} VNĐ**.")
    elif session_num == 5 and bt_num == 3:
        lines.append(f"- **`{fn}`:** **{rr} vận đơn × {cc} cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **{dups} vận đơn trùng lặp** còn **{uniq} vận đơn duy nhất**.")
        lines.append(f"  - **Quy ước định dạng ngày (`Pickup_Date_Raw`, `Delivery_Date_Raw`):** trộn 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.")
        lines.append(f"  - Số vận đơn `Parcel_Qty` bất hợp lệ sau khử trùng: **{inv_qty}** dòng; cơ cấu trạng thái sau khử trùng: `Giao thành công` ({sb.get('Giao thành công', 283)}), `Đang giao` ({sb.get('Đang giao', 43)}), `Hoàn hàng` ({sb.get('Hoàn hàng', 38)}).")
        lines.append(f"  - **Quy tắc đối soát chuẩn** *(sau khử trùng + loại `{inv_qty}` dòng `Parcel_Qty` lỗi + chỉ tính vận đơn `Giao thành công`)*: **{fmt_vn(valid_ord)} vận đơn** | Tổng phí vận chuyển (`Shipping_Fee_VND`): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - **Chỉ số SLA giao vận:** **{fmt_vn(ex.get('on_time_deliveries', 146))} / {fmt_vn(valid_ord)}** vận đơn giao đúng hạn (`Actual_Delivery_Hours <= SLA_Target_Hours`), tương ứng tỷ lệ đúng hạn SLA = **{str(ex.get('sla_on_time_rate_pct', 52.52)).replace('.', ',')}%**.")

    # Session 06
    elif session_num == 6 and bt_num == 1:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** dữ liệu sạch 6 tháng đầu năm 2025 (`2025-01` đến `2025-06`), gồm `6 tháng × 3 miền × 4 ngành hàng × 6 cụm điểm bán (Store_Cluster)` = **{ex.get('unique_composite_keys', 432)} khóa tổ hợp duy nhất** (`0` trùng lặp).")
        lines.append(f"  - Tổng số đơn hàng (`SUM Total_Orders`): **{fmt_vn(valid_ord)}** đơn.")
        lines.append(f"  - Tổng doanh thu (`SUM Revenue_VND`): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận gộp (`Gross_Profit = Revenue_VND - COGS_VND`, tự tính): **{fmt_vn(gp)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận ròng (`Net_Profit = Gross_Profit - Marketing_Spend_VND - Operating_Cost_VND`, tự tính): **{fmt_vn(np_)} VNĐ**.")
    elif session_num == 6 and bt_num in (2, 3):
        unit_label = "đơn hàng" if bt_num == 2 else "chiến dịch"
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** dữ liệu sạch cả năm 2025 (Q1–Q4/2025, `0` trùng lặp), trong đó có **{fmt_vn(valid_ord)} {unit_label} `Hoàn thành`**, `{sb.get('Đã hủy', 0)}` `Đã hủy`, `{sb.get('Hoàn trả', 0)}` `Hoàn trả`.")
        lines.append(f"  - Tổng doanh thu thuần (`Order_Status = Hoàn thành`): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận gộp (`Net_Revenue_VND - COGS_VND`, `Order_Status = Hoàn thành`): **{fmt_vn(gp)} VNĐ**.")

    # Session 07
    elif session_num == 7 and bt_num == 1:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** dữ liệu sạch Quý 2/2025 (phân bổ đều `180` dòng/tháng cho `2025-04`, `2025-05`, `2025-06`).")
        lines.append(f"  - Tổng đơn hoàn thành (`SUM Orders_Completed`): **{fmt_vn(valid_ord)}** | Tổng đơn hủy (`SUM Orders_Cancelled`): **{fmt_vn(ex.get('total_orders_cancelled', 4573))}**.")
        lines.append(f"  - Tổng doanh thu thuần (`Net_Revenue = Gross_Revenue_VND - Discount_VND`, tự tính): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận gộp (`Gross_Profit = Net_Revenue - COGS_VND`, tự tính): **{fmt_vn(gp)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận ròng (`Net_Profit = Gross_Profit - Marketing_Cost_VND - Operating_Cost_VND`, tự tính): **{fmt_vn(np_)} VNĐ**.")
        lines.append(f"  - Số bản ghi lỗ ròng (`Net_Profit < 0`): **{ex.get('negative_net_profit_rows', 157)} / {rr} dòng**.")
    elif session_num == 7 and bt_num == 2:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** dữ liệu sạch cả năm 2025 (Q1–Q4/2025), gồm `{sb.get('Hoạt động ổn định', 294)}` bản ghi `Hoạt động ổn định`, `{sb.get('Cảnh báo hao hụt', 64)}` bản ghi `Cảnh báo hao hụt`, `{sb.get('Đang tối ưu mặt bằng', 42)}` bản ghi `Đang tối ưu mặt bằng`.")
        lines.append(f"  - Tổng doanh thu thuần (`SUM Net_Revenue_VND`): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận gộp (`Net_Revenue_VND - COGS_VND`, tự tính): **{fmt_vn(gp)} VNĐ**.")
    elif session_num == 7 and bt_num == 3:
        lines.append(f"- **`{fn}`:** **{rr} dòng × {cc} cột** dữ liệu sạch cả năm 2025 (Q1–Q4/2025), gồm `{sb.get('Đạt chỉ tiêu', 280)}` bản ghi `Đạt chỉ tiêu`, `{sb.get('Dưới điểm hòa vốn', 58)}` bản ghi `Dưới điểm hòa vốn`, `{sb.get('Cần rà soát chi phí', 42)}` bản ghi `Cần rà soát chi phí`.")
        lines.append(f"  - Tổng doanh thu thuần (`SUM Net_Revenue_VND`): **{fmt_vn(valid_rev)} VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận gộp (`Net_Revenue_VND - COGS_VND`, tự tính): **{fmt_vn(gp)} VNĐ**.")

    if master_ds:
        ent_clean = master_ds['enterprise'].replace('(', '— ').replace(')', '')
        lines.append(f"- **`{master_ds['filename']}`:** Bảng tham chiếu chuẩn gồm **{master_ds['raw_rows']} dòng × {master_ds['col_count']} cột** — {ent_clean}.")

    return "\n".join(lines)


def build_rubric_c2_c3(session_num, bt_num, lvl, spec, ds, master_ds):
    """Sinh Tiêu chí 2 và Tiêu chí 3 riêng biệt theo từng mức M1..M5, chỉ chấm đúng hàm/công cụ/chỉ số của mức đó."""
    fn = ds["filename"]
    ent = spec["enterprise"]
    dims = spec["dims"]
    period = spec["period"]
    has_master = master_ds is not None
    master_fn = master_ds["filename"] if has_master else ""

    # -------------------- TIÊU CHÍ 2 (35% - 3.5 điểm) --------------------
    if session_num == 1:
        c2_map = {
            1: (
                "Thao tác mở tệp, đóng băng tiêu đề, phân loại 4 kiểu dữ liệu và đọc Status Bar (35% - 3.5 điểm)",
                f"Đóng băng đúng dòng tiêu đề (`Freeze`), phân loại chính xác 100% các cột của `{fn}` vào 4 kiểu dữ liệu (`Text`, `Number`, `Date/Time`, `Boolean`), tách đúng cột có cấu trúc/phi cấu trúc và đọc chuẩn tổng/trung bình trên `Status Bar` mà không cần viết công thức hàm.",
                f"Đóng băng tiêu đề và đọc đúng các giá trị `Status Bar` trên `{fn}` nhưng còn nhầm nhẹ kiểu dữ liệu của 1–2 cột phụ.",
                "Phân loại được đa số cột cơ bản nhưng chưa tách bạch rõ dữ liệu có cấu trúc với phi cấu trúc hoặc ghi thiếu chỉ số từ `Status Bar`.",
                "Chỉ mở được tệp và phân loại sơ lược một vài cột, chưa đối chiếu số liệu từ `Status Bar`.",
                "Không thực hiện thao tác cơ bản trên Google Sheets hoặc làm nhầm bộ dữ liệu được giao.",
            ),
            2: (
                "Phân loại nguồn thu thập dữ liệu, đối chiếu cấu trúc bảng và đọc Status Bar (35% - 3.5 điểm)",
                f"Phân loại chính xác 100% nguồn thu thập dữ liệu ứng với mục tiêu đầu ra, đối chiếu đầy đủ cấu trúc `{fn}`" + (f" với `{master_fn}`" if has_master else " theo từng nhóm trường dữ liệu") + " và ghi nhận chuẩn `SUM`/`AVERAGE`/`COUNT` các cột số chính qua `Status Bar`.",
                "Xác định đúng nguồn dữ liệu chính và đọc đúng `Status Bar` nhưng mô tả mục tiêu đầu ra cho 1–2 nhóm cột còn chưa thật cụ thể.",
                "Phân loại được nguồn dữ liệu chính nhưng đối chiếu cấu trúc bảng còn thiếu hoặc ghi nhận thiếu chỉ số `Status Bar`.",
                "Mới dừng ở liệt kê tên cột, chưa gắn được với nguồn thu thập dữ liệu và mục tiêu đầu ra.",
                "Không phân loại nguồn dữ liệu hoặc không có bảng kiểm tra cấu trúc trên Google Sheets.",
            ),
            3: (
                "Vận dụng quy trình phân tích 5 bước để phân rã bài toán và đánh giá độ đầy đủ dữ liệu (35% - 3.5 điểm)",
                f"Triển khai mạch lạc trọn vẹn 5 bước của quy trình phân tích dữ liệu, chuyển hóa đúng bài toán tại {ent} thành bộ câu hỏi phân tích bám sát các chiều thực có ({dims}) và chỉ rõ phạm vi dữ liệu hiện có đã đáp ứng hay còn thiếu trường nào.",
                "Áp dụng đúng đủ 5 bước và xây dựng được bộ câu hỏi theo các chiều dữ liệu nhưng phần đánh giá trường dữ liệu còn thiếu chưa thật sắc nét.",
                f"Trình bày đủ khung 5 bước nhưng câu hỏi phân tích còn chung chung, chưa gắn sát từng cột thực có trong `{fn}`.",
                "Nhầm lẫn thứ tự các bước trong quy trình phân tích hoặc đặt câu hỏi dựa trên cột không tồn tại trong tệp dữ liệu.",
                "Không áp dụng quy trình 5 bước hoặc không gắn với bộ dữ liệu được giao.",
            ),
            4: (
                "Đánh giá lỗ hổng thu thập dữ liệu theo mục tiêu đầu ra và chuẩn hóa cấu trúc trường thông tin (35% - 3.5 điểm)",
                f"Khoanh vùng chính xác 02 lỗ hổng thu thập dữ liệu trọng yếu trên `{fn}` (gắn trực tiếp với cấu trúc cột hiện hữu và mục tiêu đầu ra của {ent}), đề xuất cách thức thu thập/chuẩn hóa dữ liệu có cấu trúc rõ ràng, khả thi mà không dùng hàm vượt phạm vi S01.",
                "Chỉ ra đúng 02 bất cập trong cách thu thập dữ liệu hiện tại nhưng tiêu chuẩn hóa trường dữ liệu mới đề xuất còn hơi khái quát.",
                "Nhận diện được 01 lỗ hổng thu thập dữ liệu thực tế nhưng chưa liên kết rõ với mục tiêu phân tích đầu ra.",
                f"Mô tả chung chung về chất lượng dữ liệu, không bám vào các cột cụ thể của `{fn}`.",
                "Không phát hiện được bất cập thu thập dữ liệu hoặc đưa ra đề xuất kỹ thuật sai phạm vi Session 01.",
            ),
            5: (
                "Thiết kế đề cương phân tích 5 bước, bản đồ nguồn dữ liệu và ma trận câu hỏi đa chiều (35% - 3.5 điểm)",
                f"Thiết kế hoàn chỉnh đề cương phân tích theo quy trình 5 bước cho {ent}, bao gồm bản đồ nguồn dữ liệu, danh mục đầy đủ các trường dữ liệu chuẩn (4 kiểu dữ liệu, định tính/định lượng, có cấu trúc/phi cấu trúc), ma trận câu hỏi theo các chiều ({dims}) và bảng đối soát số liệu nền tảng từ `Status Bar`.",
                "Đề cương đủ các thành phần chính và đúng phạm vi S01 nhưng ma trận câu hỏi hoặc bảng phân loại biến còn thiếu 1–2 chi tiết nhỏ.",
                "Xây dựng được đề cương 5 bước và bảng phân loại cột cơ bản nhưng thiếu liên kết giữa ma trận câu hỏi với các chỉ số đối soát từ `Status Bar`.",
                f"Đề cương còn sơ lược, thiếu bản đồ nguồn dữ liệu hoặc chưa phân loại đủ các cột của `{fn}`.",
                "Không hoàn thiện được đề cương phân tích trên Google Sheets và báo cáo.",
            ),
        }
        c2_title, c2_xs, c2_g, c2_k, c2_tb, c2_yk = c2_map[lvl]

    elif session_num in (2, 3):
        c2_map = {
            1: (
                "Kỹ thuật lập Audit Log cơ bản, Find & Replace, Remove Duplicates và đối soát Status Bar (35% - 3.5 điểm)",
                "Lập `03_Audit_Log` nhận diện đủ các nhóm lỗi theo 6 chiều chất lượng, chuẩn hóa chữ hoa/thường và chính tả bằng `Find & Replace`, khử trùng chính xác bằng `Remove Duplicates`, lọc bỏ `Quantity <= 0` và đối soát khớp 100% Control Totals qua `Filter + Status Bar`.",
                "Khử trùng và đối soát khớp Control Totals nhưng `03_Audit_Log` còn thiếu ghi chú ở 1 nhóm lỗi nhỏ hoặc chưa ghi rõ số dòng trước – sau khử trùng.",
                "Thực hiện được `Find & Replace` và `Remove Duplicates` nhưng làm sai thứ tự hoặc sót vài dòng `Quantity <= 0` gây lệch nhẹ Control Totals.",
                "Xử lý thủ công từng ô rời rạc, bỏ qua `03_Audit_Log` hoặc không đối soát bằng `Filter + Status Bar`.",
                "Không thực hiện quy trình làm sạch hoặc xóa nhầm dữ liệu hợp lệ làm sai lệch nghiêm trọng tập dữ liệu.",
            ),
            2: (
                "Quy trình làm sạch 5 bước, khóa Data Validation/CF cơ bản và tổng hợp theo chiều qua Filter + Status Bar (35% - 3.5 điểm)",
                f"Hoàn thiện đủ 5 bước làm sạch đúng thứ tự trên `{fn}`, cài đúng `Data Validation` (hoặc `Conditional Formatting` cơ bản theo đề bài) và dùng `Filter + Status Bar` tổng hợp chính xác số đơn, doanh thu sạch theo đúng 2 chiều yêu cầu.",
                "Làm sạch khớp Control Totals và tổng hợp đúng 2 chiều qua `Status Bar` nhưng `Data Validation`/`Conditional Formatting` mới cài cho một phần cột.",
                "Hoàn thành bước làm sạch chính nhưng bảng tổng hợp từ `Status Bar` còn thiếu 1 chiều hoặc sai sót nhỏ ở bước xử lý ngoại lai/thiếu.",
                "Chỉ làm sạch bề mặt, chưa áp dụng `Data Validation`/`Conditional Formatting` hoặc chưa tổng hợp được số liệu theo chiều.",
                "Không hoàn thành quy trình làm sạch hoặc không đối chiếu được số liệu trên tập sạch.",
            ),
            3: (
                "Kỹ thuật lọc chéo đa điều kiện (Filter) phát hiện mâu thuẫn logic và định lượng tác động lỗi (35% - 3.5 điểm)",
                "Sử dụng thành thạo bộ lọc đa điều kiện (`Filter`) trên tập dữ liệu sau khử trùng để khoanh vùng chính xác toàn bộ dòng mâu thuẫn logic, lỗi số lượng/đơn giá/phí ship hoặc đơn hủy/hoàn trả, đồng thời tính đúng độ lệch giữa dữ liệu thô và dữ liệu sạch bằng `Status Bar`.",
                "Lọc phát hiện đúng các nhóm lỗi trọng yếu và lượng hóa được độ lệch tổng nhưng thiếu 1 lát cắt đối chiếu phụ theo yêu cầu.",
                "Thực hiện được lọc 1 điều kiện nhưng chưa phối hợp lọc chéo 2 điều kiện để phát hiện các dòng mâu thuẫn trạng thái/ngoại lai.",
                "Nhận diện lỗi cảm tính bằng mắt thường, không dùng `Filter` để kiểm đếm chính xác số dòng lỗi sau khử trùng.",
                "Không phân tách được dữ liệu lỗi với dữ liệu hợp lệ hoặc dùng sai công cụ vượt phạm vi buổi học.",
            ),
            4: (
                "Thiết lập bộ quy tắc Conditional Formatting cơ bản và Data Validation phòng ngừa lỗi tái diễn (35% - 3.5 điểm)",
                "Thiết lập đầy đủ và chính xác cả `Conditional Formatting` cơ bản (cảnh báo ô trống, `Quantity <= 0`, giá trị âm) lẫn `Data Validation` khóa danh mục chuẩn và miền giá trị số nguyên dương trên tab `02_Clean_Data`, bảo đảm ngăn chặn lỗi ngay khi nhập thử.",
                "Cài đúng `Data Validation` và `Conditional Formatting` cho các cột chính nhưng còn sót 1 cột danh mục hoặc chưa kiểm thử nhập sai.",
                "Cài được một trong hai công cụ (`Data Validation` hoặc `Conditional Formatting`) nhưng thiếu công cụ còn lại.",
                "Chỉ mô tả quy tắc kiểm soát trên báo cáo Markdown mà không cài đặt trực tiếp trên tab `02_Clean_Data`.",
                "Không thiết lập công cụ phòng ngừa lỗi hoặc làm hỏng cấu trúc dữ liệu sạch.",
            ),
            5: (
                "Thiết kế trọn bộ 3 tab chuẩn mực (4 nguyên tắc Broman & Woo) và kiểm toán dấu vết đầu-cuối (35% - 3.5 điểm)",
                "Thiết kế chuẩn mực bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) tuân thủ 100% 4 nguyên tắc tổ chức bảng tính (Broman & Woo, 2018), lưu vết đầy đủ mọi thao tác trước – sau khử trùng, cài hoàn chỉnh `Data Validation`/`CF` và đối soát khớp 100% Control Totals theo các chiều bằng `Status Bar`.",
                "Hoàn thiện đủ 3 tab sạch đẹp, khớp Control Totals và có `Data Validation` nhưng 1–2 mục trong `03_Audit_Log` ghi chú nguyên tắc xử lý chưa thật chi tiết.",
                "Có đủ 3 tab nhưng còn vi phạm nhỏ nguyên tắc tổ chức bảng tính (như trộn ô tiêu đề, ghi chú xen kẽ dòng dữ liệu) hoặc thiếu 1 chiều đối soát.",
                "Tổ chức tab rời rạc, không duy trì được dấu vết kiểm toán giữa dữ liệu thô và dữ liệu sạch.",
                "Không hoàn thiện cấu trúc 3 tab hoặc sai lệch nghiêm trọng Control Totals.",
            ),
        }
        c2_title, c2_xs, c2_g, c2_k, c2_tb, c2_yk = c2_map[lvl]

    elif session_num in (4, 5):
        c2_map = {
            1: (
                "Kỹ thuật hàm chuỗi (`TRIM/PROPER`), tách cột (`SPLIT`), chuyển số (`SUBSTITUTE/VALUE`) và cờ `IF` cơ bản (35% - 3.5 điểm)",
                "Áp dụng chính xác 100% các hàm yêu cầu ở M1 (`TRIM/PROPER`, `SPLIT` bọc `TRIM`, `SUBSTITUTE/VALUE` và hàm `IF` cơ bản gắn `Valid_Flag`/`SLA_Flag`, cùng khử trùng nếu tệp có trùng), sạch lỗi `#VALUE!` và đối soát khớp 100% Control Totals qua `Filter + Status Bar`.",
                "Công thức chuẩn hóa và `Valid_Flag` cho kết quả khớp Control Totals nhưng còn thiếu `TRIM` ở 1 cột tách phụ hoặc định dạng hiển thị tiền chưa đồng nhất.",
                "Viết đúng hướng các hàm chuỗi/số và `IF` cơ bản nhưng còn sót vài ô lỗi `#VALUE!` hoặc lỗi khoảng trắng thừa làm lệch nhẹ kết quả lọc.",
                "Chỉnh sửa thủ công phần lớn dữ liệu thay vì viết công thức, hoặc công thức `SPLIT`/`SUBSTITUTE` lỗi ở nhiều dòng.",
                "Không sử dụng nhóm hàm làm sạch cơ bản của buổi học hoặc làm sai lệch hoàn toàn dữ liệu.",
            ),
            2: (
                "Kỹ thuật chuẩn hóa cột ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`) và đối soát 2 chiều (35% - 3.5 điểm)",
                f"Chuẩn hóa chính xác 100% cột ngày trộn 3 định dạng (xử lý đúng quy ước gạch ngang `MM-DD-YYYY`) bằng `IF` kết hợp `DATE/LEFT/MID/RIGHT`, kiểm tra `MIN/MAX` nằm gọn trong giai đoạn {period} và tổng hợp chính xác theo 2 chiều yêu cầu bằng `Filter + Status Bar`.",
                "Chuẩn hóa đúng ngày về định dạng thống nhất và đối soát đúng 2 chiều nhưng chưa kiểm chứng `MIN/MAX` hoặc còn thiếu bước bọc `TRIM` trước khi tách ngày.",
                "Xử lý được 2/3 định dạng ngày nhưng còn nhầm lẫn ngày/tháng ở định dạng gạch ngang `MM-DD-YYYY` hoặc thiếu 1 chiều đối soát.",
                "Sửa ngày thủ công bằng tay thay vì dùng công thức `DATE/LEFT/MID/RIGHT`, hoặc để sót nhiều ô ngày dạng chuỗi Text.",
                "Không chuẩn hóa được cột ngày đa định dạng hoặc cho ra ngày sai lệch khỏi kỳ dữ liệu.",
            ),
            3: (
                "Phối hợp cờ `IF`/`AND`, bộ lọc đa điều kiện và phân tích đối chiếu trên các trường vừa tách (35% - 3.5 điểm)",
                "Xây dựng chính xác cột kiểm tra logic `Valid_Flag` bằng `IF`/`AND` (kèm `03_Audit_Log` đầy đủ nếu tệp có trùng/lỗi) và phối hợp `Filter` đa điều kiện trên các cột vừa tách/chuẩn hóa để đối chiếu chính xác số liệu theo các lát cắt đa chiều.",
                "Lập đúng cột `Valid_Flag` và đối chiếu đúng các chiều chính nhưng còn thiếu 1 lát cắt phụ hoặc ghi chú lỗi trên `03_Audit_Log` chưa thật đầy đủ.",
                "Cờ `Valid_Flag` mới kiểm tra được 1 điều kiện đơn lẻ (chưa kết hợp `AND`) hoặc lọc đối chiếu còn sót vài dòng bất hợp lệ.",
                "Không tách bạch rõ các dòng hợp lệ với dòng hủy/hoàn trả/trễ hạn khi đối chiếu số liệu.",
                "Viết sai logic hàm `IF`/`AND` hoặc dùng hàm vượt phạm vi buổi học.",
            ),
            4: (
                "Kiểm định toàn vẹn công thức bằng `IF`/`ISNUMBER` và xử lý triệt để lỗi `#VALUE!`/khoảng trắng/số 0 đầu (35% - 3.5 điểm)",
                f"Thiết lập hoàn chỉnh lớp kiểm định tính toàn vẹn bằng `IF` và `ISNUMBER` cho cột ngày, cột số/tiền tệ sau chuyển đổi, kiểm soát dứt điểm khoảng trắng thừa, số 0 đầu và bảo đảm 0 lỗi `#VALUE!` trên toàn bộ bản ghi sau khử trùng của `{fn}`.",
                "Kiểm tra đúng bằng `ISNUMBER` và đạt 0 lỗi `#VALUE!` trên các cột chính nhưng chưa kiểm soát chặt khoảng trắng thừa ở 1 cột phụ sau `SPLIT`.",
                "Áp dụng được `ISNUMBER` cho 1 cột nhưng chưa kiểm tra đồng thời tính hợp lệ của ngày tháng và số liệu tiền tệ/số lượng.",
                "Bỏ qua bước kiểm định bằng `ISNUMBER`, vẫn còn sót các ô chuỗi Text lẫn trong cột số hoặc lỗi `#VALUE!`.",
                "Không thực hiện kiểm định toàn vẹn công thức sau chuẩn hóa.",
            ),
            5: (
                "Thiết kế hoàn chỉnh pipeline làm sạch nâng cao đầu-cuối 3 tab bằng 100% công thức động sạch lỗi (35% - 3.5 điểm)",
                "Thiết kế trọn gói pipeline chuẩn hóa đầu-cuối trên bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) chuyển đổi toàn bộ cột thô sang bảng chuẩn (ngày 3 định dạng, `SPLIT/TRIM/PROPER/SUBSTITUTE/VALUE`, `IF/AND/ISNUMBER`), đạt 0 lỗi `#VALUE!` và đối soát khớp 100% Control Totals theo 3 lát cắt qua `Status Bar`.",
                "Hoàn thiện đủ pipeline 3 tab sạch lỗi `#VALUE!` và khớp Control Totals nhưng cách bố trí cột phụ trợ hoặc ghi chú quy tắc chuyển đổi còn chưa thật gọn.",
                "Hoàn thành hầu hết các bước chuẩn hóa nhưng còn thiếu 1 bước kiểm định hoặc chưa đối soát đủ 3 lát cắt theo yêu cầu.",
                "Pipeline còn thiếu bước khử trùng/chuẩn hóa ngày hoặc phải chỉnh tay một số dòng để khớp tổng.",
                "Không xây dựng được pipeline công thức động hoặc kết quả sai lệch Control Totals.",
            ),
        }
        c2_title, c2_xs, c2_g, c2_k, c2_tb, c2_yk = c2_map[lvl]

    else:  # Session 06, 07
        if session_num == 6:
            m1_funcs = {
                1: "`SUMIF`, khóa `$`, bọc `IFERROR` để tính Doanh thu, Lợi nhuận gộp/ròng, Biên LN gộp, AOV và CVR theo Miền (`Region`)",
                2: "`COUNTIF/SUMIF` đối soát tổng và `SUMIFS/COUNTIFS`, khóa `$`, bọc `IFERROR` để tính Doanh thu thuần, Lợi nhuận gộp, Biên LN gộp (%) và AOV theo Kênh (`Sales_Channel`) trên đơn Hoàn thành",
                3: "`COUNTIF/SUMIF` đối soát tổng và `SUMIFS`, khóa `$`, bọc `IFERROR` để tính CTR, CVR và CPA theo Nền tảng quảng cáo (`Ad_Platform`) trên chiến dịch Hoàn thành",
            }[bt_num]
            m2_funcs = {
                1: "`SUMIFS` và `AVERAGEIFS`, khóa `$`, bọc `IFERROR` theo 2 chiều `Region × Category` tính đủ Doanh thu, Biên LN gộp/ròng, CVR và CPA đối chiếu với `mwg_category_kpi_benchmarks.csv`",
                2: "`SUMIFS`, khóa `$`, bọc `IFERROR` theo `Product_Category` và `Region` tính đủ Doanh thu thuần, Biên LN gộp, CVR và CPA",
                3: "`SUMIFS` và `AVERAGEIFS`, khóa `$`, bọc `IFERROR` theo `Product_Category` và `Region` tính đủ Biên LN gộp (%), CVR, CPA và Lợi nhuận sau chi phí quảng cáo",
            }[bt_num]
            m3_funcs = {
                1: "`SUMIF` theo Tháng (`Month`) kèm công thức tăng trưởng MoM (%) bọc `IFERROR` và đối chiếu Biên LN ròng, CVR, CPA theo Ngành hàng và `Store_Cluster`",
                2: "`SUMIFS` và `COUNTIFS` cho ma trận 2 chiều `Region × Sales_Channel` kèm tỷ lệ hủy/hoàn trả và Biên LN gộp sau chiết khấu – chi phí Marketing (CPA)",
                3: "`SUMIFS` cho ma trận 2 chiều `Ad_Platform × Product_Category` đối chiếu CTR, CVR và CPA giữa các nhóm sản phẩm có đơn giá khác nhau",
            }[bt_num]
            m4_funcs = {
                1: "`COUNTIFS` và `SUMIFS` khoanh vùng `Store_Cluster`/`Category` có CVR dưới chuẩn `Target_CVR_Pct`, CPA tăng cao hoặc Biên LN ròng dưới `Target_Net_Margin_Pct`",
                2: "`SUMIFS` và `AVERAGEIFS` theo 4 Quý (`Quarter`) kèm công thức tăng trưởng QoQ (%) bọc `IFERROR` phát hiện nhóm có chi phí Marketing tăng nhanh hơn doanh thu",
                3: "`COUNTIFS` và `SUMIFS` kiểm tra nhóm chiến dịch `Đã hủy`/`Hoàn trả` và theo dõi diễn biến CVR, CPA, Biên LN gộp theo 4 Quý (`Quarter`)",
            }[bt_num]
        else:  # session_num == 7
            m1_funcs = {
                1: "cột công thức nền (`Net_Revenue`, `Gross_Profit`, `Net_Profit`), `COUNTIF` đếm `157` dòng lỗ ròng và `SUMIF/SUMIFS` bọc `IFERROR` theo Tháng (`Month`) và Kênh (`Sales_Channel`) tính Doanh thu thuần, Biên LN gộp/ròng và Tỷ lệ hủy đơn",
                2: "cột công thức nền (`Gross_Profit`, `Net_Operating_Profit`) và `SUMIF/COUNTIF` bọc `IFERROR` theo Khối ngành hàng (`Department`) và Trạng thái (`Store_Status`) tính Doanh thu thuần, Biên LN gộp, Tỷ lệ hao hụt và Biên LN vận hành ròng",
                3: "cột công thức nền (`Gross_Profit`, `Store_Net_Profit`) và `SUMIF/COUNTIF` bọc `IFERROR` theo Mô hình cửa hàng (`Store_Format`) và Trạng thái (`Store_Status`) tính Doanh thu thuần, Biên LN gộp, Tỷ lệ chi phí mặt bằng/nhân sự và Biên LN ròng",
            }[bt_num]
            m2_funcs = {
                1: "`SUMIFS` và `COUNTIFS` (đếm số dòng lỗ ròng theo từng nhóm) theo `Product_Category` và `Region`, tính đủ Tỷ lệ chiết khấu, Biên LN ròng, CVR và CPA",
                2: "`SUMIFS` và `AVERAGEIFS` theo `Store_Type` và `Product_Group`, tính đủ Tỷ lệ mua hàng, Giá trị giỏ hàng thực tế, Tỷ lệ hao hụt và Biên LN vận hành",
                3: "`SUMIFS` và `AVERAGEIFS` theo `Region` và `Category_Mix`, tính đủ Tỷ lệ chuyển đổi hóa đơn, Giá trị hóa đơn bình quân và Biên LN ròng cửa hàng",
            }[bt_num]
            m3_funcs = {
                1: "`SUMIFS` tổng hợp theo 15 Cụm điểm bán (`Store_Cluster`) và đối chiếu trực tiếp với `mwg_store_cluster_targets.csv` (`Target_Net_Margin_Pct`, `Max_Cancel_Rate_Pct`, `Max_Mkt_To_Rev_Pct`)",
                2: "`SUMIFS` và `COUNTIFS` dựng bảng chéo `Region × Department` (đếm đúng số bản ghi `Cảnh báo hao hụt` theo từng nhóm) và đối chiếu `Footfall_Customers` với `Shrinkage_Spoilage_VND`",
                3: "`SUMIFS` và `COUNTIFS` dựng bảng chéo `Region × Store_Format` (đếm đúng số bản ghi `Dưới điểm hòa vốn` và `Store_Net_Profit < 0`) kết hợp đối chiếu cấu trúc chi phí",
            }[bt_num]
            m4_funcs = {
                1: "`SUMIFS` và `COUNTIFS` bóc tách ma trận 2 chiều `Sales_Channel × Product_Category`, khoanh vùng chính xác các ô có Biên LN ròng âm hoặc chi phí Marketing/Doanh thu vượt ngưỡng",
                2: "`SUMIFS` và `COUNTIFS` theo dõi Tỷ lệ hao hụt và Biên LN vận hành qua 4 Quý (`Quarter`) và khoanh vùng `Product_Group` có lợi nhuận sau hao hụt thấp nhất",
                3: "`SUMIF` kết hợp công thức tăng trưởng QoQ (%) bọc `IFERROR` qua 4 Quý (`Quarter`) để nhận diện quý chịu áp lực chi phí mặt bằng/nhân sự lớn nhất",
            }[bt_num]

        c2_map = {
            1: (
                "Kỹ thuật cột công thức nền và bảng tổng hợp KPI 1 chiều cơ bản đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm)",
                f"Vận dụng chính xác 100% {m1_funcs}; mọi tỷ lệ KPI đều tính đúng nguyên lý Tổng tử số / Tổng mẫu số, không phát sinh lỗi `#DIV/0!`, `#VALUE!`, `#REF!`.",
                "Tính đúng kết quả KPI tổng khớp Control Totals nhưng còn thiếu khóa `$` hoặc quên bọc `IFERROR` ở 1–2 ô công thức phụ.",
                "Lập được bảng tổng hợp chính bằng công thức nhưng có sai sót ở 1 điều kiện lọc hoặc tính trung bình cộng các tỷ lệ thay vì chia tổng tử số cho tổng mẫu số.",
                "Kết hợp nửa công thức nửa nhập tay số liệu tĩnh, hoặc để sót lỗi công thức trên bảng tổng hợp.",
                "Gõ tay toàn bộ kết quả KPI mà không có công thức Google Sheets chứng minh.",
            ),
            2: (
                "Kỹ thuật mở rộng bảng KPI 2 chiều bằng hàm điều kiện đa tiêu chí đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm)",
                f"Thiết lập chính xác 100% bảng tổng hợp 2 chiều bằng {m2_funcs}; mọi tỷ lệ phần trăm và chỉ số bình quân tính đúng nguyên lý Tổng tử số / Tổng mẫu số, sạch lỗi công thức.",
                "Kết quả bảng 2 chiều khớp Control Totals nhưng còn thiếu tối ưu khóa `$` ở 1 vùng kéo công thức hoặc thiếu `IFERROR` ở 1 phép chia phụ.",
                "Dựng được bảng 2 chiều bằng công thức nhưng còn sai 1 điều kiện trong `SUMIFS`/`COUNTIFS` hoặc tính sai mẫu số của 1 chỉ số tỷ lệ.",
                "Chỉ dựng được bảng 1 chiều rời rạc, chưa kết hợp đúng hàm đa điều kiện hoặc còn gõ tay kết quả ở vài ô.",
                "Không sử dụng hàm điều kiện đa tiêu chí hoặc bảng KPI sai lệch nghiêm trọng.",
            ),
            3: (
                "Kỹ thuật công thức đối chiếu đa chiều, tốc độ tăng trưởng/tỷ lệ rủi ro và khóa tham chiếu động (35% - 3.5 điểm)",
                f"Triển khai chính xác 100% {m3_funcs}, khóa tham chiếu `$` chuẩn mực và bọc `IFERROR` cho mọi phép chia, đảm bảo số liệu đối chiếu khớp 100% Control Totals và không lỗi công thức.",
                "Đáp ứng đúng các bảng đối chiếu và chỉ số trọng tâm nhưng còn thiếu `IFERROR` ở 1 công thức tỷ lệ/tăng trưởng hoặc định dạng phần trăm chưa đồng nhất.",
                "Lập được bảng đối chiếu chính nhưng sai công thức tăng trưởng/tỷ lệ rủi ro ở 1 nhóm hoặc chưa lọc đúng trạng thái hợp lệ.",
                "Số liệu đối chiếu còn phải tính thủ công ngoài lề, công thức không cập nhật động khi kéo dòng/cột.",
                "Không hoàn thiện bảng đối chiếu đa chiều hoặc công thức lỗi hàng loạt.",
            ),
            4: (
                "Kỹ thuật khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` và kiểm soát ngưỡng KPI động (35% - 3.5 điểm)",
                f"Vận dụng chính xác 100% {m4_funcs}; mọi công thức khóa `$` và bọc `IFERROR` chạy sạch không lỗi, khoanh vùng chính xác từng phân khúc vượt ngưỡng rủi ro hoặc suy giảm hiệu quả.",
                "Khoanh vùng đúng các phân khúc rủi ro chính bằng công thức động nhưng còn thiếu 1 chỉ số phụ trợ hoặc chưa tối ưu khóa `$`.",
                "Đếm/tổng hợp được nhóm rủi ro cơ bản nhưng còn sai điều kiện lọc ở 1 phân khúc hoặc chưa tính đúng tỷ lệ theo tổng tử số / tổng mẫu số.",
                "Khoanh vùng phân khúc rủi ro chủ yếu bằng cách nhìn bảng thủ công thay vì chứng minh bằng công thức `SUMIFS`/`COUNTIFS`.",
                "Không khoanh vùng được phân khúc rủi ro bằng công thức động hoặc kết quả sai lệch số liệu gốc.",
            ),
            5: (
                "Thiết kế hệ thống báo cáo KPI quản trị 3 chiều liên hoàn bằng 100% công thức động (35% - 3.5 điểm)",
                "Thiết kế hoàn chỉnh tab `03_KPI_Report` gồm đủ 3 bảng tổng hợp liên hoàn theo đúng các lát cắt yêu cầu bằng 100% công thức động (`SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`), tính mọi tỷ lệ KPI (chỉ gồm bộ chỉ số đã học như Biên LN, AOV, CVR, CPA, tỷ lệ hủy/hao hụt) đúng nguyên lý Tổng tử số / Tổng mẫu số, 0 lỗi công thức và 0 giá trị nhập tay.",
                "Hoàn thiện đủ 3 bảng tổng hợp khớp 100% Control Totals bằng công thức động nhưng bố cục trình bày hoặc định dạng đơn vị ở 1 bảng phụ chưa thật đồng nhất.",
                "Dựng được 2/3 bảng tổng hợp chuẩn công thức động, bảng còn lại còn thiếu chỉ số hoặc chưa bọc `IFERROR`/khóa `$` đầy đủ.",
                "Hệ thống bảng báo cáo rời rạc, còn trộn lẫn số liệu nhập tay tĩnh hoặc sai nguyên lý tính tỷ lệ ở 1 bảng.",
                "Không hoàn thiện hệ thống 3 bảng KPI động hoặc gõ tay kết quả.",
            ),
        }
        c2_title, c2_xs, c2_g, c2_k, c2_tb, c2_yk = c2_map[lvl]

    # -------------------- TIÊU CHÍ 3 (30% - 3.0 điểm) --------------------
    c3_map = {
        1: (
            f"Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho {ent} (30% - 3.0 điểm)",
            f"Trình bày chính xác các con số đối soát khớp Control Totals của `{fn}` trong giai đoạn {period}, diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.",
            f"Đối soát đúng số liệu tổng của {ent} và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.",
            f"Nêu lại được số liệu tổng từ `{fn}` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.",
            f"Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `{fn}`.",
            f"Kết luận mâu thuẫn với số liệu thực tế trong `{fn}` hoặc bỏ trống phần diễn giải kết quả.",
        ),
        2: (
            f"So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho {ent} (30% - 3.0 điểm)",
            f"So sánh chính xác theo 2 chiều dữ liệu thực có ({dims})" + (f" kết hợp đối chiếu chuẩn `{master_fn}`" if has_master else "") + f" và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `{fn}`.",
            f"So sánh đúng xu hướng giữa các nhóm của {ent} và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.",
            "Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.",
            "Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.",
            f"So sánh sai lệch với số liệu thực tế trong `{fn}` hoặc không rút ra được nhận định nào.",
        ),
        3: (
            f"Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho {ent} (30% - 3.0 điểm)",
            f"Phân tích sắc nét theo nhiều chiều dữ liệu thực có ({dims}), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại {ent} trong giai đoạn {period}, mọi lập luận đều có con số dẫn chứng trực tiếp từ `{fn}`" + (f" và `{master_fn}`." if has_master else "."),
            f"Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `{fn}` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.",
            f"Nêu đúng điểm chênh lệch nổi bật của {ent} nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.",
            f"Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `{fn}`.",
            "Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.",
        ),
        4: (
            f"Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho {ent} (30% - 3.0 điểm)",
            f"Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `{fn}`" + (f" so với ngưỡng chuẩn `{master_fn}`" if has_master else "") + " và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.",
            f"Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho {ent} nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.",
            "Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.",
            f"Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `{fn}`.",
            "Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.",
        ),
        5: (
            f"Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho {ent} (30% - 3.0 điểm)",
            f"Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của {ent} giai đoạn {period} trên toàn bộ các lát cắt ({dims})" + (f" đối chiếu đầy đủ `{master_fn}`" if has_master else "") + ", xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.",
            "Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.",
            f"Đánh giá được bức tranh chính của {ent} nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.",
            "Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.",
            f"Kết luận mâu thuẫn với dữ liệu thực tế trong `{fn}` hoặc không xây dựng được kế hoạch khuyến nghị.",
        ),
    }
    c3_title, c3_xs, c3_g, c3_k, c3_tb, c3_yk = c3_map[lvl]

    return (
        (c2_title, c2_xs, c2_g, c2_k, c2_tb, c2_yk),
        (c3_title, c3_xs, c3_g, c3_k, c3_tb, c3_yk),
    )


def build_tasks_and_deliverables(session_num, bt_num, lvl, spec, ds, master_ds):
    """Sinh phần 5 (Nhiệm vụ thực hành), phần 6 (Sản phẩm đầu ra) và phần 7 (Rubric) phân hóa rõ theo từng mức M1..M5."""
    sm = SESSION_META[session_num]
    lm = LEVELS[lvl]
    fn = ds["filename"]
    rr = ds["raw_rows"]
    ent = spec["enterprise"]
    t1_core, t2_core = spec["level_focus"][lvl]
    master_ref_str = f" kết hợp đối chiếu bảng chuẩn `{master_ds['filename']}`" if master_ds else ""

    # ---- SECTION 5: NHIỆM VỤ THỰC HÀNH ----
    tasks = []
    if session_num == 1:
        tasks.append(f"1. **Khởi tạo bảng tính và đối soát đầu vào:** Mở tệp `{fn}` trên Google Sheets từ liên kết ở Mục 4 (tạo bản sao cá nhân), đặt tab dữ liệu gốc là `01_Raw_Data` ({rr} dòng), đóng băng dòng tiêu đề (`Freeze`) và nhân bản sang tab `02_Working` để thao tác{master_ref_str}.")
        tasks.append(f"2. **Thực hành phân loại dữ liệu và khám phá cấu trúc (không dùng công thức hàm):** {t1_core}")
        tasks.append(f"3. **Vận dụng quy trình 5 bước và chuyển hóa nhận định quản trị:** {t2_core}")
        if lvl >= 4:
            tasks.append(f"4. **Kiểm tra chéo và hoàn thiện đề xuất:** Đối chiếu lại toàn bộ số liệu trích từ `Status Bar` với Control Totals ở Mục 4, bảo đảm mọi khuyến nghị về thu thập dữ liệu và vận hành cho {ent} đều có căn cứ rõ ràng và khả thi trong thực tế.")
    elif session_num in (2, 3):
        tasks.append(f"1. **Sao lưu và kiểm toán lỗi ban đầu:** Mở tệp `{fn}`, giữ nguyên toàn bộ {rr} dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` và lập tab `03_Audit_Log` ghi nhận các nhóm lỗi theo 6 chiều chất lượng dữ liệu{master_ref_str}.")
        tasks.append(f"2. **Thực hiện quy trình làm sạch dữ liệu cơ bản:** {t1_core}")
        tasks.append(f"3. **Đối soát Control Totals và phân tích sau làm sạch:** {t2_core}")
        if lvl >= 4:
            tasks.append(f"4. **Thiết lập cơ chế phòng ngừa lỗi tái diễn:** Hoàn thiện các quy tắc Data Validation và Conditional Formatting cơ bản trên tab sạch, trình bày ngắn gọn cách kiểm soát dữ liệu đầu vào cho {ent}.")
    elif session_num in (4, 5):
        tasks.append(f"1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `{fn}`, giữ nguyên {rr} dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ{master_ref_str}.")
        tasks.append(f"2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** {t1_core}")
        tasks.append(f"3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** {t2_core}")
        if lvl >= 4:
            tasks.append(f"4. **Kiểm định toàn vẹn sau chuẩn hóa:** Kiểm tra không còn lỗi `#VALUE!`, khoảng trắng thừa hay ngày nằm ngoài phạm vi {spec['period']}, đồng thời hoàn thiện đề xuất cải thiện cho {ent}.")
    else:  # Session 06, 07
        tasks.append(f"1. **Chuẩn bị dữ liệu và tính cột chỉ số nền:** Mở tệp `{fn}`, bảo toàn {rr} dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` để lập các cột công thức động nền tảng và đối soát khớp 100% Control Totals{master_ref_str}.")
        tasks.append(f"2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** {t1_core}")
        tasks.append(f"3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** {t2_core}")
        if lvl >= 4:
            tasks.append(f"4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho {ent}.")

    if sm["no_formula_note"]:
        tasks_md = "\n".join(tasks) + f"\n\n*{sm['no_formula_note']}*"
    else:
        tasks_md = "\n".join(tasks)

    # ---- SECTION 6: YÊU CẦU SẢN PHẨM ĐẦU RA ----
    if session_num == 1:
        sheet_req = f"Có tab `01_Raw_Data` bảo toàn {rr} dòng gốc của `{fn}` và tab `02_Working` đã đóng băng dòng tiêu đề (`Freeze`), lập bảng phân loại 4 kiểu dữ liệu/nguồn dữ liệu và ghi lại bảng số liệu đọc từ `Status Bar` (không dùng công thức hàm)."
    elif session_num in (2, 3):
        dv_note = " và đã cài đặt `Data Validation`/`Conditional Formatting` cơ bản" if lvl >= 2 else ""
        sheet_req = f"Có đủ 3 tab `01_Raw_Data` ({rr} dòng gốc), `02_Clean_Data` (đã làm sạch đúng trình tự{dv_note}) và `03_Audit_Log` (nhật ký lỗi theo 6 chiều chất lượng, ghi rõ số lượng trước – sau khử trùng)."
    elif session_num in (4, 5):
        fn_note = {
            1: "các cột công thức `TRIM/PROPER`, `SPLIT`, `SUBSTITUTE/VALUE` và cờ `Valid_Flag` (`IF`)",
            2: "các cột công thức chuẩn hóa ngày 3 định dạng (`DATE/LEFT/MID/RIGHT`), làm sạch chuỗi/số",
            3: "các cột công thức chuẩn hóa và cờ kiểm tra `Valid_Flag` (`IF/AND`)",
            4: "toàn bộ cột công thức chuẩn hóa kèm kiểm định toàn vẹn `IF/ISNUMBER`",
            5: "pipeline công thức chuẩn hóa đầu-cuối (ngày 3 định dạng, `SPLIT/TRIM/PROPER/SUBSTITUTE/VALUE`, `IF/AND/ISNUMBER`)",
        }[lvl]
        sheet_req = f"Có tab `01_Raw_Data` ({rr} dòng gốc) và tab `02_Clean_Data` chứa {fn_note} chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi."
    else:
        kpi_fn_note = {
            1: "bảng tổng hợp 1 chiều cơ bản dùng hàm điều kiện theo đúng đề bài M1, khóa `$`, bọc `IFERROR`",
            2: "bảng tổng hợp 2 chiều dùng hàm điều kiện đa tiêu chí (`SUMIFS` kèm `AVERAGEIFS`/`COUNTIFS` theo yêu cầu M2), khóa `$`, bọc `IFERROR`",
            3: "bảng đối chiếu đa chiều và chỉ số tăng trưởng/rủi ro bằng hàm điều kiện động, khóa `$`, bọc `IFERROR`",
            4: "bảng khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` (kèm `AVERAGEIFS`/QoQ nếu yêu cầu), khóa `$`, bọc `IFERROR`",
            5: "hệ thống 3 bảng tổng hợp KPI liên hoàn bằng 100% công thức `SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`",
        }[lvl]
        sheet_req = f"Có đủ 3 tab `01_Raw_Data` ({rr} dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` ({kpi_fn_note}, tuyệt đối không nhập tay kết quả tĩnh)."

    item3_deliverable = {
        1: f"**Diễn giải kết quả cơ bản cho {ent}:** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn {spec['period']} đúng yêu cầu Mục 5.",
        2: f"**02 nhận định định lượng cho {ent}:** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.",
        3: f"**Chẩn đoán nguyên nhân cho {ent}:** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn {spec['period']} bằng chứng cứ số liệu từ `{fn}`.",
        4: f"**02 giải pháp cải thiện cho {ent}:** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu {spec['period']}, chỉ rõ đối tượng áp dụng và tiêu chí đo lường.",
        5: f"**03 khuyến nghị quản trị ưu tiên cho {ent}:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu {spec['period']}, nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.",
    }[lvl]

    deliverables_md = f"""- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **{lm['words']}**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** {sheet_req}
  2. **Báo cáo kết quả theo từng nhiệm vụ ({lm['words']}):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. {item3_deliverable}"""

    # ---- SECTION 7: RUBRIC (100% BULLET LIST 5 MỨC, PHÂN HÓA RIÊNG M1..M5) ----
    (c2_title, c2_xs, c2_g, c2_k, c2_tb, c2_yk), (c3_title, c3_xs, c3_g, c3_k, c3_tb, c3_yk) = build_rubric_c2_c3(
        session_num, bt_num, lvl, spec, ds, master_ds
    )

    rubric_md = f"""Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `{fn}` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ {rr} dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ {rr} dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `{fn}`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — {c2_title}:**
  - *Xuất sắc (3.15 – 3.5 điểm):* {c2_xs}
  - *Giỏi (2.8 – < 3.15 điểm):* {c2_g}
  - *Khá (2.25 – < 2.8 điểm):* {c2_k}
  - *Trung bình (1.75 – < 2.25 điểm):* {c2_tb}
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* {c2_yk}
- **Tiêu chí 3 — {c3_title}:**
  - *Xuất sắc (2.7 – 3.0 điểm):* {c3_xs}
  - *Giỏi (2.4 – < 2.7 điểm):* {c3_g}
  - *Khá (1.95 – < 2.4 điểm):* {c3_k}
  - *Trung bình (1.5 – < 1.95 điểm):* {c3_tb}
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* {c3_yk}
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng {lm['words']}, bố cục mạch lạc theo đúng các nhiệm vụ của {lm['code']}, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài."""

    return tasks_md, deliverables_md, rubric_md


def render_btvn(session_num, lvl, bt_num, ct_data, dm_data):
    sm = SESSION_META[session_num]
    lm = LEVELS[lvl]
    spec = CASE_SPECS[(session_num, bt_num)]

    # Tìm dataset và master_ref trong da101_control_totals.json
    s_datasets = {d["filename"]: d for d in ct_data["sessions"][sm["key"]]}
    ds = s_datasets[spec["dataset"]]
    master_ds = s_datasets[spec["master"]] if spec["master"] else None

    # Tìm liên kết Google Drive trong drive_manifest.json
    dm_sess = dm_data["sessions"][sm["folder"]]
    folder_url = dm_sess["datasets_folder_url"]
    dict_url = dm_sess["data_dictionary_url"]
    ds_links = dm_sess["csvs"][ds["filename"]]

    file_links_lines = [
        f"  - **`{ds['filename']}`** *({ds['raw_rows']} dòng × {ds['col_count']} cột)*: [Mở bằng Google Sheets]({ds_links['sheet_url']}) | [Tải tệp CSV gốc]({ds_links['csv_url']})"
    ]
    if master_ds:
        m_links = dm_sess["csvs"][master_ds["filename"]]
        ent_clean = master_ds["enterprise"].replace("(", "— ").replace(")", "")
        file_links_lines.append(
            f"  - **`{master_ds['filename']}`** *({master_ds['raw_rows']} dòng × {master_ds['col_count']} cột — {ent_clean})*: [Mở bằng Google Sheets]({m_links['sheet_url']}) | [Tải tệp CSV gốc]({m_links['csv_url']})"
        )

    sample_tbl, shown_cols = build_sample_table(ds, spec["sample_cols"])
    ct_block = build_control_totals_block(session_num, bt_num, ds, master_ds)
    tasks_md, deliverables_md, rubric_md = build_tasks_and_deliverables(
        session_num, bt_num, lvl, spec, ds, master_ds
    )

    code = f"DA101_S0{session_num}_BTVN_M{lvl}_BT{bt_num}"
    act = spec["title_action"]
    if act.lower().startswith("thực hành "):
        act = act[len("thực hành "):]
    title_h1 = f"# Bài tập về nhà: Thực hành {act} tại {spec['enterprise']}"

    master_sentence = (
        f" Đồng thời, bạn có {spec['master_desc']} để làm căn cứ đối chiếu."
        if spec["master_desc"]
        else ""
    )

    level_ctx_lens = {
        "M1": f"Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng ({lm['code']}), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.",
        "M2": f"Ở giai đoạn rà soát nâng cao ({lm['code']}), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `{ds['filename']}` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.",
        "M3": f"Tại vòng phân tích chuyên sâu ({lm['code']}), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều {spec['dims']} để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.",
        "M4": f"Nhằm phục vụ cuộc họp điều hành định kỳ ({lm['code']}), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.",
        "M5": f"Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối ({lm['code']}), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.",
    }[lm["code"]]

    md = f"""{title_h1}

## 1. Thông tin bài tập
- **Mã bài tập:** `{code}`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** {sm['clo']}
- **Session:** {sm['folder']}
- **Mức độ:** {lm['label']}
- **Thời gian làm bài dự kiến:** {lm['minutes']} phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**{spec['enterprise']}** ({spec['profile']}) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **{spec['period']}**. Hệ thống nội bộ xuất ra tệp dữ liệu `{ds['filename']}` quy mô **{ds['raw_rows']} dòng × {ds['col_count']} cột**, phản ánh hoạt động thực tế theo các chiều {spec['dims']}.{master_sentence} {spec['biz_pain']} {level_ctx_lens}

## 3. Tình huống
Đóng vai **{lm['role_prefix']}** tại **{spec['enterprise']}**, bạn được giao xử lý trọn bộ dữ liệu `{ds['filename']}` ({ds['raw_rows']} bản ghi) trong phạm vi kiến thức *{sm['short_topic']}*. Ở mức độ **{lm['code']}**, yêu cầu đặt ra là {lm['autonomy']} bằng đúng nhóm công cụ của buổi học ({sm['tools_allowed']}), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của {spec['enterprise']}.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 0{session_num}):** [Mở thư mục Datasets trên Google Drive]({folder_url})
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
{chr(10).join(file_links_lines)}
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive]({dict_url})

#### Bảng trích xuất mẫu `{ds['filename']}` (5/{ds['raw_rows']} dòng đầu — hiển thị {shown_cols}/{ds['col_count']} cột tiêu biểu):
<div class="overflow-x-auto">

{sample_tbl}

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
{ct_block}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
{tasks_md}

## 6. Yêu cầu sản phẩm đầu ra
{deliverables_md}

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
{rubric_md}
"""
    return code, md


def main():
    with open(CT_PATH, encoding="utf-8") as f:
        ct_data = json.load(f)
    with open(DM_PATH, encoding="utf-8") as f:
        dm_data = json.load(f)

    written = 0
    for s in range(1, 8):
        s_folder = SESSION_META[s]["folder"]
        btvn_dir = os.path.join(COURSE_DIR, s_folder, "BTVN")
        os.makedirs(btvn_dir, exist_ok=True)
        for lvl in range(1, 6):
            for bt in range(1, 4):
                code, content = render_btvn(s, lvl, bt, ct_data, dm_data)
                out_path = os.path.join(btvn_dir, f"{code}.md")
                with open(out_path, "w", encoding="utf-8", newline="\n") as out:
                    out.write(content)
                written += 1
    print(f"Successfully regenerated {written} BTVN files for Session 01 - Session 07.")


if __name__ == "__main__":
    main()
