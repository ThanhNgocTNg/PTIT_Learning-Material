from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(str(REPO_ROOT))
COURSE_DIR = ROOT / "Học liệu đầu ra" / "QTKD K26" / "DA101 - Data Analyst Foundation"
SCRIPTS_DIR = ROOT / "scripts" / "by_course" / "da101"
BACKUP_ROOT = ROOT / "backups" / "output_bak"

CT_DATA = json.loads((SCRIPTS_DIR / "da101_control_totals.json").read_text(encoding="utf-8"))
DRIVE_DATA = json.loads((SCRIPTS_DIR / "drive_manifest.json").read_text(encoding="utf-8"))


def fmt_int(n):
    return f"{int(n):,}"


def fmt_dec(n):
    return f"{float(n):,.2f}"


def get_ct_item(sess_num, filename):
    key = f"Session_{sess_num:02d}"
    for it in CT_DATA["sessions"][key]:
        if it["filename"] == filename:
            return it
    raise KeyError(f"Not found in control totals: {key} / {filename}")


def build_sample_table(ct_item):
    cols = ct_item["columns"][:8]
    rows = ct_item.get("sample_rows", [])[:5]
    lines = [
        f"#### Bảng trích xuất mẫu `{ct_item['filename']}` (5/{fmt_int(ct_item['raw_rows'])} dòng đầu × {ct_item['col_count']} cột):",
        '<div class="overflow-x-auto">',
        "",
        "| " + " | ".join(cols) + " |",
        "| " + " | ".join([":---"] * len(cols)) + " |",
    ]
    for r in rows:
        vals = [str(r.get(c, "")).strip().replace("|", "/") for c in cols]
        lines.append("| " + " | ".join(vals) + " |")
    lines.extend(["", "</div>"])
    return "\n".join(lines)


def build_control_totals_block(ct_item, master_item=None):
    lines = ["#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):"]
    fname = ct_item["filename"]
    raw_rows = ct_item["raw_rows"]
    dups = ct_item["exact_dups"]
    uniq = ct_item["unique_rows"]
    inv = ct_item["invalid_qty_or_error_rows"]
    valid_orders = ct_item["valid_completed_orders"]
    rev = ct_item["valid_net_revenue_vnd"]
    gp = ct_item["gross_profit_vnd"]
    np = ct_item["net_profit_vnd"]
    extra = ct_item.get("extra_metrics", {})
    status = ct_item.get("status_breakdown_after_dedup", {})
    is_million = extra.get("unit") == "Million_VND"

    # Summary header line
    detail_parts = []
    if dups > 0:
        detail_parts.append(f"{fmt_int(dups)} dòng trùng lặp chính xác -> còn {fmt_int(uniq)} dòng duy nhất")
    if inv > 0:
        detail_parts.append(f"{fmt_int(inv)} dòng lỗi số lượng (âm, bằng 0 hoặc trống)")
    if detail_parts:
        lines.append(f"- **`{fname}`:** Tổng **{fmt_int(raw_rows)} dòng thô × {ct_item['col_count']} cột** ({'; '.join(detail_parts)}).")
    else:
        lines.append(f"- **`{fname}`:** Tổng **{fmt_int(raw_rows)} dòng × {ct_item['col_count']} cột** (0 dòng trùng lặp, 0 dòng lỗi số lượng).")

    if status:
        st_str = ", ".join(f"`{k}`: {fmt_int(v)}" for k, v in status.items())
        lines.append(f"  - Phân bổ trạng thái sau khi khử trùng: {st_str}.")

    if fname == "tch_loyalty_retention_2025.csv":
        lines.append(f"  - Tổng số đơn mua lặp lại (`SUM Repeat_Orders`): **{fmt_int(valid_orders)}**.")
        lines.append(f"  - Tổng doanh thu (`SUM Revenue_Million_VND`): **{fmt_dec(rev)} triệu VNĐ**.")
        lines.append(
            f"  - Trung bình thời gian chờ (`Avg_Wait_Time_Min`): **{extra['avg_wait_time_min']} phút** | "
            f"Tỷ lệ rời bỏ TB (`Churn_Rate_Pct`): **{extra['avg_churn_rate_pct']}%** | "
            f"Điểm hài lòng TB (`CSAT_Score_5`): **{extra['avg_csat_5']}/5**."
        )
    elif fname == "sunhouse_shopee_campaign_2025.csv":
        lines.append(f"  - Tổng số đơn hàng (`SUM Orders`): **{fmt_int(valid_orders)}**.")
        lines.append(f"  - Tổng doanh thu (`SUM Revenue_Million_VND`): **{fmt_dec(rev)} triệu VNĐ**.")
        lines.append(f"  - Tổng chi phí quảng cáo (`SUM Ad_Spend_Million_VND`): **{fmt_dec(extra['total_ad_spend_million_vnd'])} triệu VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận ròng (`SUM Net_Profit_Million_VND`): **{fmt_dec(np)} triệu VNĐ**.")
    elif fname == "sunhouse_shopee_full_year_2025.csv":
        lines.append(f"  - Tổng số đơn hàng (`SUM Orders`): **{fmt_int(valid_orders)}**.")
        lines.append(f"  - Tổng doanh thu (`SUM Revenue_Million_VND`): **{fmt_dec(rev)} triệu VNĐ**.")
        lines.append(f"  - Tổng lợi nhuận ròng (`SUM Net_Profit_Million_VND`): **{fmt_dec(np)} triệu VNĐ**.")
    elif is_million:
        lines.append(f"  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **{fmt_int(valid_orders)}**.")
        lines.append(f"  - Tổng doanh thu hợp lệ (`Valid Revenue`): **{fmt_dec(rev)} triệu VNĐ**.")
        if gp is not None:
            lines.append(f"  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **{fmt_dec(gp)} triệu VNĐ**.")
    else:
        lines.append(f"  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **{fmt_int(valid_orders)}**.")
        lines.append(f"  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **{fmt_int(rev)} VNĐ**.")
        if gp is not None:
            lines.append(f"  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **{fmt_int(gp)} VNĐ**.")
        if np is not None:
            lines.append(f"  - Tổng lợi nhuận ròng hợp lệ (`Valid Net Profit`): **{fmt_int(np)} VNĐ**.")

    if master_item:
        m_cols = ", ".join(f"`{c}`" for c in master_item["columns"][:6])
        lines.append(
            f"- **`{master_item['filename']}`:** Bảng danh mục tham chiếu chuẩn gồm **{fmt_int(master_item['raw_rows'])} dòng × {master_item['col_count']} cột** "
            f"(gồm các trường chính: {m_cols})."
        )

    return "\n".join(lines)


# Session metadata and technical scope definitions
SESSIONS_META = {
    8: {
        "folder": "Session 08 - Kiểm tra giữa môn",
        "clo": "CLO1, CLO2, CLO3 (Tổng hợp quy trình làm sạch dữ liệu thô đa lỗi và tính toán bộ KPI kinh doanh bằng hàm điều kiện)",
        "titles": {
            1: "Kiểm toán dữ liệu và tính KPI cơ bản tại {ent}",
            2: "Đối soát đa chiều và kiểm tra chất lượng dữ liệu tại {ent}",
            3: "Chẩn đoán sai lệch vận hành bằng hàm điều kiện tại {ent}",
            4: "Mô phỏng cải thiện hiệu suất bán hàng tại {ent}",
            5: "Thiết kế bảng kiểm soát dữ liệu và báo cáo KPI chuẩn tại {ent}",
        },
        "enterprises": {
            1: {
                "ent": "FPT Long Châu",
                "desc": "chuỗi nhà thuốc bán lẻ trực thuộc FPT Retail với mạng lưới phủ rộng toàn quốc",
                "csv": "longchau_midterm_raw_sales.csv",
                "master": "longchau_pharmacy_directory.csv",
                "period": "Quý 1/2025 (tháng 01–03/2025)",
                "dims": "Khu vực (`Region_Raw`), Kênh bán (`Channel_Raw`), Mã nhà thuốc (`Pharmacy_Code`) và Nhóm hàng (`SKU_Group_Combo`)",
                "dim_short": "Khu vực và Kênh bán",
                "dirty_desc": "25 dòng trùng `Order_ID`, 15 dòng `Quantity` lỗi (âm, bằng 0 hoặc trống), định dạng ngày hỗn hợp ở `Order_Date_Raw`, đơn giá lẫn ký tự tiền tệ ở `Unit_Price_Raw`, viết tắt/lệch chính tả ở `Region_Raw`, `Channel_Raw`, `Order_Status_Raw` và khoảng trắng thừa ở `Customer_Name_Raw`",
                "domain_problem": "tỷ lệ đơn hủy và sai lệch doanh thu giữa ứng dụng di động, website và nhà thuốc trực tiếp khi đối chiếu với chỉ tiêu quý của 36 nhà thuốc",
                "master_use": "đối chiếu chỉ tiêu doanh thu quý (`Quarterly_Target_Rev_VND`), biên lợi nhuận gộp mục tiêu (`Target_Gross_Margin_Pct`) và trần tỷ lệ hủy (`Max_Cancel_Rate_Pct`) theo `Pharmacy_Code` từ `longchau_pharmacy_directory.csv`",
            },
            2: {
                "ent": "Guardian Việt Nam",
                "desc": "chuỗi bán lẻ sản phẩm chăm sóc sức khỏe và sắc đẹp đa kênh tại Việt Nam",
                "csv": "guardian_beauty_midterm_raw.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Khu vực và Kênh bán hàng",
                "dirty_desc": "16 dòng trùng lặp chính xác, 6 dòng `Quantity` lỗi, ô trống và mã viết tắt (`HN`, `HCM`, `DN`) ở cột `Region`, tên kênh không đồng nhất (`web`, `cua hang`, `Shopee`) ở `Sales_Channel`, chữ hoa/thường lẫn lộn ở `Order_Status` và định dạng ngày/đơn giá không đồng nhất",
                "domain_problem": "tình trạng đơn hoàn trả cao và chênh lệch hiệu suất giữa kênh thương mại điện tử với cửa hàng trực tiếp trong năm 2025",
                "master_use": "",
            },
            3: {
                "ent": "Con Cưng",
                "desc": "hệ thống bán lẻ sản phẩm mẹ và bé hàng đầu tại thị trường Việt Nam",
                "csv": "concung_mothercare_midterm_raw.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Quý và Kênh bán hàng",
                "dirty_desc": "16 dòng trùng lặp chính xác, 6 dòng `Quantity` lỗi, ô trống và mã viết tắt ở cột `Region`, tên kênh chưa chuẩn hóa ở `Sales_Channel`, tên khách hàng lẫn khoảng trắng thừa ở `Customer_Name` và trạng thái đơn hàng viết hoa/thường không đồng nhất",
                "domain_problem": "biến động doanh thu và tỷ lệ đơn hoàn trả giữa 4 nhóm sản phẩm mẹ và bé trên các kênh phân phối trong năm 2025",
                "master_use": "",
            },
        },
    },
    9: {
        "folder": "Session 09 - Bảng tổng hợp (Pivot table)",
        "clo": "CLO3, CLO4 (Tổ chức và phân tích dữ liệu đa chiều bằng Pivot Table, Slicer và hiển thị tỷ trọng chuẩn trên Google Sheets)",
        "titles": {
            1: "Xây dựng bảng tổng hợp Pivot Table cơ bản tại {ent}",
            2: "Đối soát đa chiều bằng Pivot Table và Slicer tại {ent}",
            3: "Chẩn đoán cơ cấu phân phối đa chiều qua Pivot Table tại {ent}",
            4: "Mô phỏng phân bổ nguồn lực bán hàng từ Pivot Table tại {ent}",
            5: "Thiết kế hệ thống bảng tổng hợp điều hành bằng Pivot Table tại {ent}",
        },
        "enterprises": {
            1: {
                "ent": "Vinamilk",
                "desc": "doanh nghiệp sản xuất và phân phối sản phẩm sữa hàng đầu Việt Nam",
                "csv": "vinamilk_regional_sales_2025.csv",
                "master": "vinamilk_distributor_targets_2025.csv",
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Miền (`Region`), Tỉnh/Thành (`Province`), Kênh phân phối (`Channel`: GT, MT, E-commerce) và Dòng sản phẩm (`Product_Line`)",
                "dim_short": "Miền và Kênh phân phối",
                "domain_problem": "chênh lệch cơ cấu doanh thu và lợi nhuận gộp giữa 3 kênh GT, MT, E-commerce cùng mức độ hoàn thành chỉ tiêu năm tại 12 tỉnh/thành phân phối",
                "master_use": "đối chiếu chỉ tiêu doanh thu năm (`Annual_Target_Rev_Million_VND`), biên lợi nhuận gộp mục tiêu (`Target_Gross_Margin_Pct`) và trần tỷ lệ điều chỉnh (`Max_Adjust_Rate_Pct`) theo `Province` từ `vinamilk_distributor_targets_2025.csv`",
            },
            2: {
                "ent": "TH True Milk",
                "desc": "thương hiệu sữa tươi sạch và đồ uống dinh dưỡng quy mô lớn tại Việt Nam",
                "csv": "th_truemilk_channel_quarterly.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Quý và Kênh bán hàng",
                "domain_problem": "sự khác biệt về tốc độ tăng trưởng doanh thu thuần, tỷ lệ đơn hủy và chi phí tiếp thị giữa 4 kênh bán hàng qua 4 quý năm 2025",
                "master_use": "",
            },
            3: {
                "ent": "Masan Consumer",
                "desc": "doanh nghiệp hàng tiêu dùng nhanh (FMCG) sở hữu nhiều nhãn hiệu thực phẩm và gia vị phổ biến",
                "csv": "masan_fmcg_regional_distribution.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Khu vực và Nhóm sản phẩm",
                "domain_problem": "mất cân đối tỷ trọng đóng góp doanh thu và biên lợi nhuận gộp giữa 5 khu vực phân phối trọng điểm cùng 4 nhóm hàng trong năm 2025",
                "master_use": "",
            },
        },
    },
    10: {
        "folder": "Session 10 - Trực quan hoá dữ liệu",
        "clo": "CLO4 (Lựa chọn đúng loại biểu đồ cơ bản, loại bỏ yếu tố gây nhiễu và viết tiêu đề hành động trên Google Sheets)",
        "titles": {
            1: "Trực quan hoá dữ liệu kinh doanh cơ bản tại {ent}",
            2: "Đối chiếu hiệu suất bằng biểu đồ đa chiều tại {ent}",
            3: "Chẩn đoán xu hướng và điểm nghẽn qua biểu đồ tại {ent}",
            4: "Đề xuất tối ưu chiến dịch từ phân tích biểu đồ tại {ent}",
            5: "Thiết kế bộ biểu đồ báo cáo chuẩn hoá tại {ent}",
        },
        "enterprises": {
            1: {
                "ent": "Sunhouse Mall (Shopee)",
                "desc": "gian hàng chính hãng ngành hàng thiết bị nhà bếp và gia dụng của Sunhouse trên sàn Shopee",
                "csv": "sunhouse_shopee_campaign_2025.csv",
                "master": "sunhouse_campaign_roas_targets.csv",
                "period": "12 tháng năm 2025 (2025-01 đến 2025-12)",
                "dims": "Tháng (`Month`), Nhóm sản phẩm (`Product_Group`: Bếp từ & Hồng ngoại, Bộ nồi chảo, Máy lọc nước, Nồi chiên không dầu) và Loại chiến dịch (`Campaign_Type`: Livestream Shopee Live, Ngày đôi & Flash Sale)",
                "dim_short": "Nhóm sản phẩm và Loại chiến dịch",
                "domain_problem": "biến động hiệu quả quảng cáo (ROAS) và lợi nhuận ròng giữa hai hình thức chiến dịch Livestream và Ngày đôi/Flash Sale qua 12 tháng",
                "master_use": "đối chiếu chuẩn mục tiêu ROAS (`Target_ROAS`), biên lợi nhuận ròng (`Target_Net_Margin_Pct`) và trần tỷ lệ chi phí quảng cáo (`Max_Ad_To_Rev_Pct`) theo cặp `Product_Group` và `Campaign_Type` từ `sunhouse_campaign_roas_targets.csv`",
            },
            2: {
                "ent": "Lock&Lock Việt Nam",
                "desc": "thương hiệu đồ gia dụng và hộp bảo quản thực phẩm đa kênh tại Việt Nam",
                "csv": "locknlock_multichannel_quarters.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Quý và Kênh bán hàng",
                "domain_problem": "sự dịch chuyển tỷ trọng doanh thu theo từng quý và chênh lệch hiệu quả lợi nhuận gộp giữa 4 kênh phân phối trong năm 2025",
                "master_use": "",
            },
            3: {
                "ent": "Tập đoàn Kangaroo",
                "desc": "doanh nghiệp sản xuất và kinh doanh thiết bị gia dụng, máy lọc nước và điện gia dụng tại Việt Nam",
                "csv": "kangaroo_seasonal_appliance_sales.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Khu vực và Nhóm sản phẩm",
                "domain_problem": "tính mùa vụ của doanh số gia dụng theo quý và sự chênh lệch chi phí tiếp thị so với doanh thu giữa các khu vực địa lý năm 2025",
                "master_use": "",
            },
        },
    },
    11: {
        "folder": "Session 11 - Thực hành trực quan hoá dữ liệu",
        "clo": "CLO4 (Kết hợp Pivot Table, Slicer và hệ thống biểu đồ cơ bản để xây dựng trang tổng quan dữ liệu gọn nhẹ trên Google Sheets)",
        "titles": {
            1: "Thực hành trực quan hoá dữ liệu tại {ent}",
            2: "Đối soát đa chiều và trực quan hoá dữ liệu tại {ent}",
            3: "Chẩn đoán hiệu suất qua trực quan hoá dữ liệu tại {ent}",
            4: "Tối ưu quyết định kinh doanh từ bảng trực quan dữ liệu tại {ent}",
            5: "Thiết kế bảng điều khiển trực quan dữ liệu tại {ent}",
        },
        "enterprises": {
            1: {
                "ent": "Sunhouse Mall (Shopee)",
                "desc": "khối thương mại điện tử ngành hàng gia dụng và thiết bị nhà bếp của Sunhouse trên sàn Shopee",
                "csv": "sunhouse_shopee_full_year_2025.csv",
                "master": "sunhouse_sku_rating_reviews.csv",
                "period": "cả năm 2025 (12 tháng, Q1–Q4/2025)",
                "dims": "Tháng/Quý (`Month`, `Quarter`), Nhóm sản phẩm (`Product_Group`) và Nguồn lưu lượng (`Traffic_Source`: Organic & Voucher, Shopee Ads, Shopee Live)",
                "dim_short": "Nhóm sản phẩm và Nguồn lưu lượng",
                "domain_problem": "chênh lệch tỷ lệ chuyển đổi từ lượt nhấp sang đơn hàng, chi phí sàn và lợi nhuận ròng giữa 3 nguồn lưu lượng cùng chất lượng đánh giá sản phẩm năm 2025",
                "master_use": "đối chiếu điểm đánh giá trung bình (`Avg_Rating_5`), tỷ lệ hoàn trả (`Return_Rate_Pct`) và chuẩn ROAS (`Target_ROAS`) theo `Product_Group` và `Traffic_Source` từ `sunhouse_sku_rating_reviews.csv`",
            },
            2: {
                "ent": "Philips Gia Dụng Việt Nam",
                "desc": "thương hiệu thiết bị gia dụng điện tử phân phối đa kênh tại thị trường Việt Nam",
                "csv": "philips_home_omnichannel_monthly.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Khu vực và Kênh bán hàng",
                "domain_problem": "tình trạng phân tán số liệu theo tháng giữa cửa hàng flagship, website và sàn thương mại điện tử khiến bộ phận vận hành khó theo dõi đồng bộ hiệu quả từng dòng sản phẩm",
                "master_use": "",
            },
            3: {
                "ent": "Tefal Việt Nam",
                "desc": "nhãn hàng đồ gia dụng nhà bếp và thiết bị chăm sóc gia đình phân phối qua hệ thống đa kênh",
                "csv": "tefal_dealer_scorecard_2025.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Quý và Nhóm sản phẩm",
                "domain_problem": "nhu cầu trực quan hóa hiệu suất đóng góp doanh thu, lợi nhuận gộp và mức độ hài lòng khách hàng (`Customer_Rating_5`) giữa các khu vực phân phối trong năm 2025",
                "master_use": "",
            },
        },
    },
    12: {
        "folder": "Session 12 - Kỹ năng kể chuyện với dữ liệu",
        "clo": "CLO5 (Vận dụng cấu trúc Data Storytelling 4 phần, biểu đồ có màu nhấn và tư duy phân biệt Tương quan với Nhân quả để thuyết phục ra quyết định)",
        "titles": {
            1: "Kể chuyện với dữ liệu theo cấu trúc 4 phần tại {ent}",
            2: "Đối chiếu dữ liệu và xây dựng câu chuyện kinh doanh tại {ent}",
            3: "Chẩn đoán nguyên nhân và kể chuyện dữ liệu thuyết phục tại {ent}",
            4: "Đề xuất chiến lược bằng câu chuyện dữ liệu có ràng buộc tại {ent}",
            5: "Thiết kế khung kể chuyện dữ liệu phục vụ điều hành tại {ent}",
        },
        "enterprises": {
            1: {
                "ent": "The Coffee House",
                "desc": "chuỗi cửa hàng cà phê và trà chú trọng trải nghiệm khách hàng thành viên tại các đô thị lớn",
                "csv": "tch_loyalty_retention_2025.csv",
                "master": "tch_store_cluster_benchmarks.csv",
                "period": "6 tháng đầu năm 2025 (2025-01 đến 2025-06)",
                "dims": "Tháng (`Month`), Thành phố (`City`), Cụm cửa hàng (`Store_Cluster`), Khung giờ cao điểm (`Peak_Time_Slot`) và Hạng thành viên (`Member_Tier`)",
                "dim_short": "Cụm cửa hàng và Khung giờ cao điểm",
                "domain_problem": "sự suy giảm tỷ lệ giữ chân hội viên (`Retention_Rate_Pct`) và gia tăng tỷ lệ rời bỏ (`Churn_Rate_Pct`) tại một số cụm cửa hàng khi thời gian chờ (`Avg_Wait_Time_Min`) vượt ngưỡng chuẩn",
                "master_use": "đối chiếu trần thời gian chờ (`Max_Wait_Time_Min`), chuẩn hài lòng (`Target_CSAT_5`), mục tiêu giữ chân (`Target_Retention_Pct`) và trần rời bỏ (`Max_Churn_Pct`) của 10 cụm cửa hàng từ `tch_store_cluster_benchmarks.csv`",
            },
            2: {
                "ent": "Phúc Long Coffee & Tea",
                "desc": "thương hiệu trà và cà phê Việt Nam có tốc độ mở rộng điểm bán và kênh đặt hàng trực tuyến nhanh",
                "csv": "phuclong_tea_launch_hourly.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Kênh bán hàng và Nhóm sản phẩm",
                "domain_problem": "chênh lệch giữa mức độ tiếp nhận dòng sản phẩm mới ra mắt và tỷ lệ đơn hoàn trả/phản hồi giao chậm trên các kênh bán trong năm 2025",
                "master_use": "",
            },
            3: {
                "ent": "Katinat Saigon Kafe",
                "desc": "chuỗi đồ uống phong cách hiện đại phát triển mạnh cả điểm bán trực tiếp và kênh đặt hàng trực tuyến",
                "csv": "katinat_delivery_app_retention.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`)",
                "dim_short": "Khu vực và Kênh bán hàng",
                "domain_problem": "mối liên hệ giữa chi phí khuyến mãi, điểm đánh giá khách hàng (`Customer_Rating_5`) và tỷ lệ hoàn thành đơn hàng giữa các khu vực phân phối trong năm 2025",
                "master_use": "",
            },
        },
    },
    13: {
        "folder": "Session 13 - Thực hành giải quyết bài toán kinh doanh",
        "clo": "CLO1 - CLO5 (Vận dụng trọn vẹn quy trình phân tích dữ liệu 4 bước từ làm sạch, tổng hợp, trực quan hóa đến đề xuất giải pháp kinh doanh)",
        "titles": {
            1: "Thực hành giải quyết bài toán kinh doanh tại {ent}",
            2: "Đối soát đa chiều giải quyết bài toán kinh doanh tại {ent}",
            3: "Chẩn đoán nguyên nhân giải quyết bài toán kinh doanh tại {ent}",
            4: "Tối ưu phương án giải quyết bài toán kinh doanh tại {ent}",
            5: "Thiết kế quy trình giải quyết bài toán kinh doanh tại {ent}",
        },
        "enterprises": {
            1: {
                "ent": "CellphoneS",
                "desc": "hệ thống bán lẻ điện thoại, laptop, máy tính bảng và phụ kiện công nghệ đa kênh hàng đầu Việt Nam",
                "csv": "cellphones_omnichannel_raw_2025.csv",
                "master": "cellphones_warranty_margin_policy.csv",
                "period": "nửa đầu năm 2025",
                "dims": "Khu vực (`Region_Raw`), Kênh bán (`Channel_Raw`), Nhóm thiết bị (`Category_SKU_Combo`), Phân khúc khách hàng (`Customer_Segment`: Khách Smember, Khách cá nhân, Sinh viên - Văn phòng) và Mua kèm bảo hành (`Warranty_Attach`: Yes/No)",
                "dim_short": "Phân khúc khách hàng (`Customer_Segment`) và Kênh bán",
                "dirty_desc": "24 dòng trùng `Order_ID`, 12 dòng `Quantity` lỗi, định dạng ngày hỗn hợp ở `Order_Date_Raw`, đơn giá lẫn văn bản ở `Unit_Price_Raw`, viết tắt ở `Region_Raw`, `Channel_Raw` và chữ hoa/thường ở `Order_Status_Raw`",
                "domain_problem": "biên lợi nhuận ròng ngành bán lẻ thiết bị điện tử bị thu hẹp do chi phí tiếp thị kênh trực tuyến tăng trong khi tỷ lệ khách mua kèm gói bảo hành mở rộng (`Warranty_Attach`) chưa đạt chuẩn chính sách",
                "master_use": "đối chiếu biên lợi nhuận gộp mục tiêu (`Target_Gross_Margin_Pct`), tỷ lệ mua kèm bảo hành (`Target_Warranty_Attach_Pct`) và trần chi phí tiếp thị (`Max_Mkt_To_Rev_Pct`) của 7 dòng SKU công nghệ từ `cellphones_warranty_margin_policy.csv`",
            },
            2: {
                "ent": "Hoàng Hà Mobile",
                "desc": "chuỗi bán lẻ thiết bị di động, laptop và phụ kiện công nghệ nổi bật với chương trình Thu cũ đổi mới",
                "csv": "hoanghamobile_tradein_program.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Dòng sản phẩm thu cũ đổi mới (`Product_Combo`: `SM-iPhone16-TradeIn`, `SM-GalaxyS25-TradeIn`, `LP-MacBookAirM3-TradeIn`, `PK-TaiNgheBluetooth-Combo`)",
                "dim_short": "Dòng sản phẩm thu cũ đổi mới và Kênh bán hàng",
                "dirty_desc": "16 dòng trùng lặp chính xác, 6 dòng `Quantity` lỗi, ô trống và mã viết tắt ở `Region`, tên kênh chưa đồng nhất ở `Sales_Channel`, khoảng trắng thừa ở `Customer_Name` và trạng thái đơn viết hoa/thường không thống nhất",
                "domain_problem": "biên lợi nhuận gộp mỏng trên các dòng điện thoại và laptop thu cũ đổi mới cùng tỷ lệ đơn hủy/hoàn trả chênh lệch lớn giữa các kênh bán thiết bị điện tử năm 2025",
                "master_use": "",
            },
            3: {
                "ent": "Di Động Việt",
                "desc": "hệ thống bán lẻ điện thoại thông minh, laptop văn phòng và phụ kiện bảo hành VIP tại Việt Nam",
                "csv": "didongviet_store_location_roi.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Dòng sản phẩm công nghệ (`Product_Combo`: `DDV-Smartphone-Flagship`, `DDV-Smartphone-MidRange`, `DDV-Laptop-VanPhong`, `DDV-PhuKien-BaoHanhVIP`)",
                "dim_short": "Khu vực và Dòng sản phẩm công nghệ",
                "dirty_desc": "16 dòng trùng lặp chính xác, 6 dòng `Quantity` lỗi, khoảng trắng thừa ở `Order_Date` và `Customer_Name`, ô trống và viết tắt ở `Region`, tên kênh chưa chuẩn ở `Sales_Channel` và chữ hoa/thường ở `Order_Status`",
                "domain_problem": "hiệu suất sinh lời (ROI) theo khu vực mặt bằng cửa hàng và kênh bán thiết bị công nghệ chưa đồng đều, đặc biệt tỷ lệ hoàn trả cao trên một số phân khúc máy năm 2025",
                "master_use": "",
            },
        },
    },
    14: {
        "folder": "Session 14 - Thuyết trình",
        "clo": "CLO1 - CLO5 (Tổng hợp phân tích dữ liệu, xây dựng bộ biểu đồ minh họa và hoàn thiện kịch bản thuyết trình ra quyết định kinh doanh)",
        "titles": {
            1: "Chuẩn bị dữ liệu và dàn ý thuyết trình cơ bản tại {ent}",
            2: "Đối soát số liệu và xây dựng luận điểm thuyết trình tại {ent}",
            3: "Chẩn đoán hiệu suất và cấu trúc bài thuyết trình tại {ent}",
            4: "Tối ưu phương án và thuyết trình đề xuất kinh doanh tại {ent}",
            5: "Thiết kế hồ sơ dữ liệu và kịch bản thuyết trình tổng kết tại {ent}",
        },
        "enterprises": {
            1: {
                "ent": "PNJ (Vàng bạc Đá quý Phú Nhuận)",
                "desc": "doanh nghiệp chế tác và bán lẻ trang sức vàng, bạc, kim cương hàng đầu tại Việt Nam",
                "csv": "pnj_final_capstone_raw_2025.csv",
                "master": "pnj_collection_store_master.csv",
                "period": "cả năm 2025",
                "dims": "Khu vực (`Region_Raw`), Kênh bán (`Channel_Raw`), Bộ sưu tập (`Collection_SKU_Combo`) và Phân khúc khách hàng (`Customer_Segment`: Gen Z & Millennial, Khách Gia đình & Cưới, Khách VIP & Đầu tư)",
                "dim_short": "Bộ sưu tập và Phân khúc khách hàng (`Customer_Segment`)",
                "dirty_desc": "30 dòng trùng `Order_ID`, 16 dòng `Quantity` lỗi, định dạng ngày hỗn hợp ở `Order_Date_Raw`, đơn giá lẫn ký tự tiền tệ ở `Unit_Price_Raw`, tên vùng/kênh chưa chuẩn ở `Region_Raw`, `Channel_Raw` và chữ hoa/thường ở `Order_Status_Raw`",
                "domain_problem": "sự khác biệt về biên lợi nhuận và mức chiết khấu giữa các bộ sưu tập trang sức vàng 18K, kim cương, bạc PNJSilver và quà tặng trên 3 phân khúc khách hàng trình Ban Giám đốc",
                "master_use": "đối chiếu biên lợi nhuận gộp mục tiêu (`Target_Gross_Margin_Pct`), biên đóng góp mục tiêu (`Target_Contribution_Margin_Pct`) và trần chiết khấu (`Max_Discount_Rate_Pct`) của 7 mã bộ sưu tập từ `pnj_collection_store_master.csv`",
            },
            2: {
                "ent": "Tập đoàn Vàng bạc Đá quý DOJI",
                "desc": "tập đoàn kinh doanh vàng bạc, kim cương và danh mục quà tặng vàng cao cấp tại Việt Nam",
                "csv": "doji_gold_gift_portfolio_2025.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Danh mục trang sức/quà tặng vàng (`Product_Combo`: `DJ-KimBaoPhuc-QuaTang`, `DJ-NhanKimCuong-18K`, `DJ-TrangSucBac-GenZ`, `DJ-TrangSucVang24K`)",
                "dim_short": "Danh mục sản phẩm vàng/trang sức và Kênh bán hàng",
                "dirty_desc": "định dạng ngày không đồng nhất ở `Order_Date` và chữ hoa/thường lẫn khoảng trắng thừa ở `Customer_Name` (0 dòng trùng lặp, 0 dòng lỗi số lượng)",
                "domain_problem": "cơ cấu đóng góp doanh thu và biên lợi nhuận gộp không đồng đều giữa nhóm vàng 24K, nhẫn kim cương 18K, quà tặng Kim Bảo Phúc và trang sức bạc Gen Z trong bài thuyết trình tổng kết năm 2025",
                "master_use": "",
            },
            3: {
                "ent": "Bảo Tín Minh Châu",
                "desc": "thương hiệu vàng bạc đá quý lâu đời phục vụ đa thế hệ khách hàng từ vàng tích trữ đến trang sức cưới và trang sức trẻ",
                "csv": "baotinminhchau_generational_sales.csv",
                "master": None,
                "period": "cả năm 2025 (Q1–Q4/2025)",
                "dims": "Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Dòng sản phẩm theo thế hệ (`Product_Combo`: `BTMC-VangRongThangLong`, `BTMC-DayChuyenVangTa`, `BTMC-TrangSucCuoi-18K`, `BTMC-TrangSucTre-14K`)",
                "dim_short": "Dòng sản phẩm theo thế hệ và Khu vực",
                "dirty_desc": "định dạng ngày không đồng nhất ở `Order_Date` và khoảng trắng thừa/hoa thường ở `Customer_Name` (0 dòng trùng lặp, 0 dòng lỗi số lượng)",
                "domain_problem": "chênh lệch biên lợi nhuận và xu hướng mua sắm giữa dòng vàng tích trữ truyền thống (Vàng Rồng Thăng Long, dây chuyền vàng ta) với dòng trang sức trẻ 14K và trang sức cưới 18K trình Ban Lãnh đạo",
                "master_use": "",
            },
        },
    },
}

LEVEL_META = {
    1: {
        "label": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
        "time": "40 phút",
        "role": "Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)",
        "words": "250 - 320 từ",
        "num_tasks": 3,
        "ctx_goal": "kiểm tra chất lượng dữ liệu đầu vào và tổng hợp các chỉ số mô tả nền tảng",
    },
    2: {
        "label": "Mức 2: Vận dụng nâng cao (VDNC) - FAIR",
        "time": "45 phút",
        "role": "Chuyên viên Phân tích Dữ liệu (Junior Data Analyst)",
        "words": "300 - 380 từ",
        "num_tasks": 3,
        "ctx_goal": "đối soát dữ liệu đa chiều và phát hiện các khoảng cách hiệu suất trọng yếu",
    },
    3: {
        "label": "Mức 3: Phân tích (PT) - MEDIUM",
        "time": "50 phút",
        "role": "Chuyên viên Phân tích Kinh doanh (Business Data Analyst)",
        "words": "350 - 430 từ",
        "num_tasks": 4,
        "ctx_goal": "chẩn đoán nguyên nhân gốc rễ, phát hiện điểm dị biệt và so sánh chi phí cơ hội giữa các phương án can thiệp",
    },
    4: {
        "label": "Mức 4: Sáng tạo (ST) - GOOD",
        "time": "55 phút",
        "role": "Chuyên viên Phân tích Cấp cao (Senior Data Analyst)",
        "words": "380 - 460 từ",
        "num_tasks": 4,
        "ctx_goal": "mô phỏng kịch bản cải thiện điểm nghẽn và xây dựng khuyến nghị hành động dưới ràng buộc nguồn lực",
    },
    5: {
        "label": "Mức 5: Thiết kế (TK) - EXCELLENT",
        "time": "60 phút",
        "role": "Trưởng nhóm Phân tích Dữ liệu Vận hành (Lead Business Analyst)",
        "words": "420 - 500 từ",
        "num_tasks": 4,
        "ctx_goal": "thiết kế khung báo cáo tái sử dụng, ma trận ưu tiên hành động và quy chuẩn kiểm soát chất lượng dữ liệu định kỳ",
    },
}


def build_tasks_and_rubric(sess_num, level, ent_cfg, ct_item, master_item):
    ent = ent_cfg["ent"]
    csv_name = ent_cfg["csv"]
    rows = fmt_int(ct_item["raw_rows"])
    dims = ent_cfg["dims"]
    dim_short = ent_cfg["dim_short"]
    master_name = master_item["filename"] if master_item else None
    master_use = ent_cfg["master_use"]
    master_clause = f" kết hợp đối chiếu bảng chuẩn `{master_name}` để {master_use.replace('đối chiếu ', 'so sánh ', 1)}" if master_name else ""
    master_rubric1 = f" và đối chiếu đầy đủ bảng chuẩn `{master_name}`" if master_name else ""
    words = LEVEL_META[level]["words"]
    num_tasks = LEVEL_META[level]["num_tasks"]

    # Build session-specific technical tasks and rubric criteria 1, 2, 3
    if sess_num == 8:
        dirty = ent_cfg["dirty_desc"]
        if level == 1:
            tasks = [
                f"Nhập toàn bộ `{csv_name}` ({rows} dòng) vào tab `01_Raw_Data`, đóng băng dòng tiêu đề, nhân bản sang tab `02_Cleaned_Data` để kiểm đếm lỗi cơ bản ({dirty}), loại bỏ dòng trùng lặp và chuẩn hóa văn bản/trạng thái đơn hàng khớp Control Totals ở Mục 4{master_clause}.",
                f"Tại tab `03_KPI_Summary`, vận dụng kiến thức S01–S07 (chỉ dùng công thức cơ bản và hàm có điều kiện `SUMIFS`, `COUNTIFS` trên dữ liệu đã làm sạch) để lập 01 bảng tổng hợp số đơn hợp lệ và tổng doanh thu thuần theo {dim_short}.",
                f"Từ bảng KPI vừa lập cho **{ent}**, rút ra **02 nhận xét có số liệu dẫn chứng** và đề xuất **01 biện pháp kiểm soát nhập liệu đơn giản**.",
            ]
            t2_skill = "làm sạch dữ liệu cơ bản (khử trùng, chuẩn hóa chuỗi, lọc đơn hợp lệ) và lập bảng KPI bằng `SUMIFS`/`COUNTIFS` đúng phạm vi S01–S07"
            t3_focus = "rút ra 02 nhận xét chính xác từ bảng KPI và đề xuất 01 biện pháp kiểm soát nhập liệu phù hợp bối cảnh thực tế"
        elif level == 2:
            tasks = [
                f"Tổ chức 2 tab `01_Raw_Data` và `02_Cleaned_Data` từ `{csv_name}` ({rows} dòng), làm sạch triệt để các lỗi ({dirty}), gắn cờ đơn hợp lệ bằng hàm `IF`/`AND` và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tại tab `03_KPI_Summary`, xây dựng bảng đối soát đa chiều theo {dims} sử dụng `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` có **khóa tham chiếu tuyệt đối `$` và bọc `IFERROR`** để tính doanh thu thuần, lợi nhuận gộp, biên lợi nhuận gộp và tỷ lệ đơn hủy/hoàn trả.",
                f"Xác định **02 khoảng cách hiệu suất lớn nhất** tại **{ent}** (nêu rõ cơ chế phát sinh chênh lệch từ số liệu) và đề xuất **02 giải pháp điều chỉnh có chỉ tiêu đo lường cụ thể**.",
            ]
            t2_skill = "làm sạch dữ liệu đa lỗi, gắn cờ hợp lệ bằng `IF`/`AND` và lập bảng đối soát đa chiều bằng `SUMIFS`/`COUNTIFS`/`AVERAGEIFS` có khóa `$` và bọc `IFERROR`"
            t3_focus = "chỉ ra chính xác 02 khoảng cách hiệu suất lớn nhất, giải thích cơ chế phát sinh từ dữ liệu và đề xuất 02 giải pháp có chỉ tiêu đo lường cụ thể"
        elif level == 3:
            tasks = [
                f"Xây dựng cấu trúc 3 tab (`01_Raw_Data`, `02_Cleaned_Data`, `03_Diagnostic_KPI`) từ `{csv_name}` ({rows} dòng), lập nhật ký kiểm toán lỗi (Audit Log) ghi nhận số lượng từng nhóm lỗi và làm sạch khớp 100% Control Totals{master_clause}.",
                f"Sử dụng hệ thống hàm điều kiện `SUMIFS`, `COUNTIFS`, `IFERROR` (khóa `$`, tính tỷ lệ theo trọng số tổng để tránh bẫy trung bình cộng) để bóc tách hiệu suất theo {dims}.",
                f"Chẩn đoán **nguyên nhân gốc rễ** và chỉ ra **ít nhất 01 điểm dị biệt (outlier/nhóm kéo tụt hiệu suất)** tại **{ent}**, định lượng trực tiếp tác động tài chính (doanh thu thất thoát hoặc biên lợi nhuận giảm).",
                f"Đề xuất **02 phương án can thiệp vận hành** và so sánh rõ **chi phí cơ hội / đánh đổi** giữa hai phương án để chọn phương án ưu tiên.",
            ]
            t2_skill = "lập Audit Log, làm sạch đa lỗi và phân tách KPI đa chiều bằng `SUMIFS`/`COUNTIFS`/`IFERROR` theo trọng số tổng (tránh bẫy trung bình cộng)"
            t3_focus = "chẩn đoán đúng nguyên nhân gốc rễ, phát hiện điểm dị biệt, định lượng tác động tài chính và so sánh rõ chi phí cơ hội giữa 02 phương án can thiệp"
        elif level == 4:
            tasks = [
                f"Thiết lập sổ làm việc 3 tab (`01_Raw_Data`, `02_Cleaned_Data`, `03_KPI_Simulation`) từ `{csv_name}` ({rows} dòng), xử lý sạch toàn bộ lỗi dữ liệu và đối chiếu khớp 100% Control Totals{master_clause}.",
                f"Tính bộ KPI vận hành – tài chính chuẩn xác theo {dims} bằng công thức động (`SUMIFS`, `COUNTIFS`, `IFERROR`, khóa `$`) nhằm xác định đúng **01 điểm nghẽn có tác động tài chính lớn nhất** tại **{ent}**.",
                f"Dựng **khung tính toán phụ mô phỏng kịch bản cải thiện điểm nghẽn thêm 15%** trong kỳ tới bằng tham chiếu ô động (tính rõ mức tăng doanh thu thuần hoặc lợi nhuận gộp dự kiến).",
                f"Trình bày khuyến nghị tối ưu hóa vận hành cho **{ent}** dưới ràng buộc **không tăng tổng ngân sách tiếp thị/vận hành**, kèm **bộ 03 chỉ số KPI theo dõi sau 30 ngày**.",
            ]
            t2_skill = "làm sạch dữ liệu, lập bảng KPI bằng `SUMIFS`/`COUNTIFS`/`IFERROR` và dựng khung tính toán phụ mô phỏng kịch bản cải thiện +15% bằng tham chiếu động"
            t3_focus = "chứng minh tính chính xác của mô phỏng +15%, tuân thủ ràng buộc không tăng tổng ngân sách và thiết lập bộ KPI theo dõi sau 30 ngày khả thi"
        else:
            tasks = [
                f"Thiết kế kiến trúc sổ làm việc chuẩn hóa gồm 3 lớp (`01_Raw_Data`, `02_Cleaning_QC`, `03_KPI_Report`) từ `{csv_name}` ({rows} dòng), tích hợp ô kiểm tra chéo (`Check_Status`: Khớp/Lệch) so với Control Totals{master_clause}.",
                f"Xây dựng hệ thống bảng tính KPI tái sử dụng bằng công thức động (`SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `IFERROR`, khóa `$`) phân tích toàn diện theo {dims}, đảm bảo khi thêm dữ liệu kỳ mới công thức tự cập nhật.",
                f"Xây dựng **Ma trận Ưu tiên Hành động 4 ô (Tác động cao/thấp × Mức độ khả thi cao/thấp)** phân loại các nhóm kênh/khu vực/sản phẩm của **{ent}** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`) từ dữ liệu thực tế.",
                f"Đóng gói **quy chuẩn kiểm soát chất lượng dữ liệu (SOP ngắn gọn)** gồm quy tắc định dạng cột, thiết lập `Data Validation` và lịch đối soát định kỳ kèm lộ trình triển khai 30–60 ngày cho **{ent}**.",
            ]
            t2_skill = "thiết kế khung bảng tính KPI 3 lớp tái sử dụng có ô kiểm tra chéo tự động và công thức `SUMIFS`/`COUNTIFS`/`IFERROR` chuẩn xác"
            t3_focus = "xây dựng Ma trận Ưu tiên 4 ô dựa trên ngưỡng `AVERAGE`/`MEDIAN` hợp lý, đóng gói SOP quản trị dữ liệu (định dạng, Data Validation, lịch đối soát) và lộ trình 30–60 ngày"

    elif sess_num == 9:
        if level == 1:
            tasks = [
                f"Nhập toàn bộ `{csv_name}` ({rows} dòng) vào tab `01_Raw_Data`, đóng băng dòng tiêu đề, kiểm tra số dòng/cột và đối soát khớp Control Totals ở Mục 4{master_clause}.",
                f"Tạo tab `02_Pivot_Summary` và dựng **01 Pivot Table 2 chiều cơ bản** theo {dim_short}, sử dụng vùng `Filters` để chỉ giữ trạng thái `Hoàn thành`, sắp xếp giảm dần theo doanh thu và hiển thị thêm cột tỷ trọng `% of grand total`.",
                f"Đọc kết quả từ Pivot Table vừa tạo tại **{ent}**, nêu **02 phát hiện định lượng nổi bật** và đề xuất **01 hành động điều chỉnh ngắn hạn**.",
            ]
            t2_skill = "dựng Pivot Table 2 chiều cơ bản (`Rows`, `Columns`, `Values`, `Filters` giữ đơn `Hoàn thành`), sắp xếp giảm dần và hiển thị `% of grand total`"
            t3_focus = "đọc đúng cơ cấu tỷ trọng từ Pivot Table, rút ra 02 phát hiện định lượng và đề xuất 01 hành động ngắn hạn"
        elif level == 2:
            tasks = [
                f"Tổ chức tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và kiểm tra khớp 100% Control Totals{master_clause}.",
                f"Tạo tab `02_Pivot_Analysis` gồm **02 Pivot Table đối soát** theo {dims} (lọc đơn `Hoàn thành`, hiển thị `% of column` hoặc `% of row`, gắn ít nhất **01 Slicer** lọc động theo chiều phân tích chính), đồng thời tính biên lợi nhuận gộp ở bảng phụ bên ngoài bằng công thức cơ bản `=IFERROR(Gross_Profit/Revenue, 0)` có khóa `$`.",
                f"Chỉ ra **02 khoảng cách hiệu suất lớn nhất** tại **{ent}** (kèm số liệu từ Pivot Table và cơ chế phát sinh chênh lệch) và đề xuất **02 giải pháp điều chỉnh có chỉ tiêu đo lường**.",
            ]
            t2_skill = "dựng 02 Pivot Table đa chiều kèm `Filters`, `% of column`/`% of row`, `Slicer` lọc động và bảng tính phụ có khóa `$`, bọc `IFERROR`"
            t3_focus = "chỉ ra chính xác 02 khoảng cách hiệu suất lớn nhất, giải thích cơ chế phát sinh và đề xuất 02 giải pháp có chỉ tiêu đo lường cụ thể"
        elif level == 3:
            tasks = [
                f"Thiết lập sổ làm việc 3 tab (`01_Raw_Data`, `02_Pivot_Tables`, `03_Diagnostic_Summary`) từ `{csv_name}` ({rows} dòng), đối soát khớp 100% Control Totals{master_clause}.",
                f"Xây dựng **02–03 Pivot Table chéo** phân tách đồng thời theo {dims}, kết hợp `Slicer` lọc theo Quý/Kênh và `Show as: % of grand total` / `% of column`; đối chiếu tổng trên Pivot với Control Totals để tránh bẫy trung bình cộng.",
                f"Chẩn đoán **nguyên nhân gốc rễ** của 01 phân khúc/khu vực có doanh thu cao nhưng biên lợi nhuận gộp thấp hoặc tỷ lệ hủy/hoàn trả cao tại **{ent}**, định lượng tác động tài chính.",
                f"Đề xuất **02 phương án tái cơ cấu phân phối** và phân tích rõ **chi phí cơ hội** khi lựa chọn từng phương án.",
            ]
            t2_skill = "xây dựng hệ thống 2–3 Pivot Table chéo đa chiều, gắn `Slicer`, hiển thị tỷ trọng chuẩn và tính chỉ số tỷ lệ trên bảng đối chiếu phụ tránh bẫy trung bình cộng"
            t3_focus = "chẩn đoán chính xác nguyên nhân gốc rễ sự lệch pha doanh thu – lợi nhuận, định lượng tác động tài chính và so sánh chi phí cơ hội giữa 02 phương án"
        elif level == 4:
            tasks = [
                f"Chuẩn bị tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Dựng **02 Pivot Table trọng tâm** theo {dims} kèm `Slicer` lọc động và tỷ trọng `% of grand total` để khoanh vùng đúng **01 điểm nghẽn hiệu suất lớn nhất** tại **{ent}**.",
                f"Tạo tab `03_Scenario_Model` chứa **khung tính toán phụ mô phỏng kịch bản cải thiện điểm nghẽn thêm 15%** trong quý tới bằng công thức tham chiếu động từ bảng Pivot.",
                f"Đề xuất phương án phân bổ nguồn lực bán hàng cho **{ent}** dưới ràng buộc **không tăng tổng ngân sách vận hành/tiếp thị**, kèm **bộ 03 chỉ số KPI theo dõi sau 30 ngày**.",
            ]
            t2_skill = "dựng Pivot Table kèm `Slicer`, hiển thị tỷ trọng chuẩn và liên kết động sang khung mô phỏng cải thiện +15%"
            t3_focus = "đánh giá độ chính xác của mô phỏng +15%, bảo đảm ràng buộc không tăng tổng ngân sách và thiết lập bộ KPI theo dõi sau 30 ngày rõ ràng"
        else:
            tasks = [
                f"Thiết kế sổ làm việc 3 lớp (`01_Raw_Data`, `02_Pivot_Engine`, `03_Management_Summary`) từ `{csv_name}` ({rows} dòng), tích hợp ô kiểm tra chéo khớp 100% Control Totals{master_clause}.",
                f"Xây dựng **bộ 03 Pivot Table chuẩn hóa** kết nối đồng bộ với `Slicer` theo {dims} (sắp xếp theo giá trị giảm dần, hiển thị tỷ trọng `% of grand total` và `% of column`), kèm bảng tổng hợp chỉ số biên lợi nhuận bằng công thức `IFERROR` bên ngoài.",
                f"Thiết kế **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại các khu vực/kênh/nhóm hàng của **{ent}** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`) trích từ Pivot Table.",
                f"Soạn **SOP quản trị và cập nhật Pivot Table định kỳ** (quy ước đặt tên cột, cập nhật dải dữ liệu nguồn, lịch đối soát Control Totals) kèm kế hoạch hành động 30–60 ngày cho **{ent}**.",
            ]
            t2_skill = "thiết kế hệ thống 03 Pivot Table kết nối `Slicer` đồng bộ, công thức đối chiếu phụ chuẩn `IFERROR` và ô kiểm tra chéo Control Totals"
            t3_focus = "xây dựng Ma trận Ưu tiên 4 ô dựa trên ngưỡng `AVERAGE`/`MEDIAN`, hoàn thiện SOP cập nhật Pivot Table định kỳ và lộ trình 30–60 ngày"

    elif sess_num == 10:
        if level == 1:
            tasks = [
                f"Nhập toàn bộ `{csv_name}` ({rows} dòng) vào tab `01_Raw_Data`, kiểm tra cấu trúc cột thực tế và đối soát khớp Control Totals ở Mục 4{master_clause}.",
                f"Tại tab `02_Charts_Basic`, lập bảng tổng hợp theo {dim_short} (lọc đơn hợp lệ nếu có cột trạng thái) và vẽ **02 biểu đồ cơ bản phù hợp** (01 biểu đồ Cột/Thanh `Column/Bar Chart` so sánh nhóm và 01 biểu đồ Đường `Line Chart` thể hiện xu hướng theo thời gian). Tinh gọn `Chart Junk` (bỏ lưới thừa, chú giải thừa) và đặt **Action Title** nêu rõ thông điệp.",
                f"Từ 02 biểu đồ vừa vẽ cho **{ent}**, nêu **02 phát hiện nổi bật có con số dẫn chứng** và đề xuất **01 hành động điều chỉnh ngắn hạn**.",
            ]
            t2_skill = "lập bảng tổng hợp chính xác và vẽ đúng 02 biểu đồ cơ bản (`Column/Bar`, `Line`) có `Action Title` rõ ràng, loại bỏ `Chart Junk`"
            t3_focus = "diễn giải chính xác thông điệp từ biểu đồ với số liệu dẫn chứng và đề xuất 01 hành động ngắn hạn phù hợp"
        elif level == 2:
            tasks = [
                f"Tổ chức tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tại tab `02_Chart_Comparison`, lập bảng tổng hợp đa chiều theo {dims} (có khóa `$`, bọc `IFERROR`) và thiết kế **02 biểu đồ đối chiếu trọng tâm** (gợi ý: 01 `Combo Chart` kết hợp cột doanh thu và đường tỷ lệ lợi nhuận/ROAS, cùng 01 `Horizontal Bar Chart` hoặc `Donut Chart` thể hiện cơ cấu tỷ trọng). Áp dụng **Action Title** và nhãn dữ liệu gọn gàng.",
                f"Từ hình ảnh trực quan, chỉ ra **02 khoảng cách hiệu suất lớn nhất** tại **{ent}** (nêu rõ cơ chế phát sinh) và đề xuất **02 giải pháp có chỉ tiêu đo lường cụ thể**.",
            ]
            t2_skill = "lập bảng tổng hợp có khóa `$`/`IFERROR` và thiết kế 02 biểu đồ đối chiếu (`Combo Chart`, `Bar/Donut Chart`) đạt chuẩn `Action Title`, gọn `Chart Junk`"
            t3_focus = "xác định chính xác 02 khoảng cách hiệu suất từ biểu đồ, phân tích cơ chế phát sinh và đề xuất 02 giải pháp có chỉ tiêu đo lường"
        elif level == 3:
            tasks = [
                f"Xây dựng sổ làm việc 3 tab (`01_Raw_Data`, `02_Summary_Tables`, `03_Diagnostic_Charts`) từ `{csv_name}` ({rows} dòng), đối soát khớp 100% Control Totals{master_clause}.",
                f"Tổng hợp dữ liệu theo {dims} (tính chỉ số tỷ lệ theo trọng số tổng, tránh bẫy trung bình cộng) và dựng **03 biểu đồ cơ bản bổ trợ nhau** (`Column/Bar`, `Line`, `Combo` hoặc `Pie/Donut`) với màu nhấn làm nổi bật nhóm có vấn đề và `Action Title` trực diện.",
                f"Chẩn đoán **nguyên nhân gốc rễ** và chỉ ra **điểm dị biệt** khiến hiệu suất suy giảm tại **{ent}**, định lượng trực tiếp tác động lên doanh thu hoặc lợi nhuận.",
                f"Đề xuất **02 phương án can thiệp** dựa trên bằng chứng từ biểu đồ và phân tích rõ **chi phí cơ hội** của mỗi phương án.",
            ]
            t2_skill = "tổng hợp đúng trọng số tổng và phối hợp 03 biểu đồ cơ bản (`Column/Bar`, `Line`, `Combo`/`Pie`) có màu nhấn, `Action Title` sắc nét, sạch `Chart Junk`"
            t3_focus = "chẩn đoán đúng nguyên nhân gốc rễ, chỉ rõ điểm dị biệt, tránh bẫy trung bình cộng và so sánh chi phí cơ hội của 02 phương án can thiệp"
        elif level == 4:
            tasks = [
                f"Chuẩn bị tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Lập bảng tổng hợp theo {dims} và thiết kế **02–03 biểu đồ cơ bản** (`Combo Chart`, `Bar Chart`, `Line Chart`) có màu nhấn và `Action Title` để khoanh vùng đúng **01 điểm nghẽn lớn nhất** tại **{ent}**.",
                f"Xây dựng **khung tính toán phụ mô phỏng kịch bản cải thiện điểm nghẽn thêm 15%** trong kỳ tới và vẽ **01 biểu đồ cột so sánh Trước – Sau (Before/After)** minh họa kết quả mô phỏng.",
                f"Đề xuất phương án tối ưu cho **{ent}** dưới ràng buộc **không tăng tổng ngân sách**, kèm **bộ 03 chỉ số KPI theo dõi sau 30 ngày**.",
            ]
            t2_skill = "thiết kế hệ thống biểu đồ cơ bản có màu nhấn, dựng khung mô phỏng +15% động và vẽ biểu đồ so sánh Trước – Sau trực quan"
            t3_focus = "bảo đảm tính chính xác của mô phỏng +15%, tuân thủ ràng buộc không tăng ngân sách và đề xuất bộ KPI 30 ngày đo lường được"
        else:
            tasks = [
                f"Thiết lập sổ làm việc 3 lớp (`01_Raw_Data`, `02_Chart_Data`, `03_Visual_Report`) từ `{csv_name}` ({rows} dòng), tích hợp kiểm tra chéo khớp 100% Control Totals{master_clause}.",
                f"Thiết kế **bộ 03 biểu đồ cơ bản chuẩn hóa** (`Line`, `Bar/Column`, `Combo` hoặc `Donut`) theo {dims} thống nhất bảng màu nhận diện (1 màu nhấn + màu xám trung tính), định dạng trục chuẩn và `Action Title` tự động cập nhật khi có dữ liệu kỳ mới.",
                f"Xây dựng **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại các nhóm kinh doanh của **{ent}** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`).",
                f"Đóng gói **hướng dẫn tiêu chuẩn trình bày biểu đồ (Visual SOP ngắn gọn)** quy định nguyên tắc chọn biểu đồ, màu sắc, `Action Title` và lịch rà soát dữ liệu kèm lộ trình hành động 30–60 ngày cho **{ent}**.",
            ]
            t2_skill = "thiết kế bộ 03 biểu đồ cơ bản đồng bộ nhận diện, sạch `Chart Junk`, có kiểm tra chéo Control Totals và cập nhật động"
            t3_focus = "xây dựng Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, hoàn thiện Visual SOP và lộ trình hành động 30–60 ngày khả thi"

    elif sess_num == 11:
        if level == 1:
            tasks = [
                f"Nhập toàn bộ `{csv_name}` ({rows} dòng) vào tab `01_Raw_Data`, kiểm tra cấu trúc cột thực tế và đối soát khớp Control Totals ở Mục 4{master_clause}.",
                f"Tạo tab `02_Pivot_Source` dựng **01 bảng Pivot Table gọn** theo {dim_short} (lọc đơn hợp lệ nếu có) và tạo tab `03_Simple_Dashboard` bố trí **02 biểu đồ cơ bản** (`Column/Bar` và `Line`) kèm **Action Title** rõ ràng, loại bỏ `Chart Junk`.",
                f"Từ trang tổng quan vừa dựng cho **{ent}**, rút ra **02 phát hiện định lượng chính** và đề xuất **01 hành động cải thiện ngắn hạn**.",
            ]
            t2_skill = "kết nối Pivot Table sang trang tổng quan gọn nhẹ gồm 02 biểu đồ cơ bản có `Action Title` rõ ràng và loại bỏ `Chart Junk`"
            t3_focus = "đọc đúng tín hiệu từ trang tổng quan, rút ra 02 phát hiện định lượng và đề xuất 01 hành động ngắn hạn"
        elif level == 2:
            tasks = [
                f"Tổ chức tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tạo tab `02_Pivot_Source` và tab `03_Dashboard` gọn nhẹ gồm **01 bảng tóm tắt chỉ số tổng hợp** (dùng công thức động có khóa `$` và `IFERROR`), **02 biểu đồ đối soát chính** (`Combo Chart` và `Horizontal Bar Chart`) kết nối cùng **01 bộ lọc `Slicer`** lọc tương tác theo {dim_short}.",
                f"Sử dụng Slicer lọc dữ liệu tại **{ent}** để xác định **02 khoảng cách hiệu suất lớn nhất** (nêu cơ chế phát sinh) và đề xuất **02 giải pháp điều chỉnh có chỉ tiêu đo lường**.",
            ]
            t2_skill = "dựng Dashboard gọn nhẹ với 01 bảng chỉ số động (`$`, `IFERROR`), 02 biểu đồ đối soát (`Combo`, `Horizontal Bar`) và 01 `Slicer` hoạt động ổn định"
            t3_focus = "khai thác Slicer xác định chính xác 02 khoảng cách hiệu suất, giải thích cơ chế phát sinh và đề xuất 02 giải pháp có chỉ tiêu đo lường"
        elif level == 3:
            tasks = [
                f"Thiết lập sổ làm việc 3 tab (`01_Raw_Data`, `02_Pivot_Source`, `03_Dashboard`) từ `{csv_name}` ({rows} dòng), đối soát khớp 100% Control Totals{master_clause}.",
                f"Xây dựng **Dashboard 1 trang gọn nhẹ** phân tích theo {dims} gồm: 01 khung số liệu tổng hợp động (tính theo trọng số tổng tránh bẫy trung bình cộng), **03 biểu đồ cơ bản** (`Line`, `Bar/Column`, `Combo` hoặc `Pie/Donut`) có màu nhấn, `Action Title` và **01 `Slicer`** lọc tương tác.",
                f"Tương tác với Dashboard để chẩn đoán **nguyên nhân gốc rễ** của điểm nghẽn hiệu suất và chỉ ra **01 điểm dị biệt** tại **{ent}**, định lượng tác động tài chính.",
                f"Đề xuất **02 phương án can thiệp** và so sánh **chi phí cơ hội** giữa hai phương án dựa trên bằng chứng từ Dashboard.",
            ]
            t2_skill = "dựng Dashboard 1 trang gọn nhẹ gồm khung chỉ số đúng trọng số tổng, 03 biểu đồ cơ bản có màu nhấn/`Action Title` và `Slicer` hoạt động đồng bộ"
            t3_focus = "chẩn đoán đúng nguyên nhân gốc rễ, chỉ rõ điểm dị biệt, định lượng tác động tài chính và so sánh chi phí cơ hội của 02 phương án"
        elif level == 4:
            tasks = [
                f"Chuẩn bị tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Dựng **Dashboard 1 trang gọn nhẹ** từ Pivot Table theo {dims} gồm khung chỉ số tổng hợp động, **03 biểu đồ cơ bản** (`Combo`, `Bar`, `Line`) và **01 `Slicer`** để khoanh vùng đúng **01 điểm nghẽn có tác động lớn nhất** tại **{ent}**.",
                f"Tạo khung tính toán phụ **mô phỏng kịch bản cải thiện điểm nghẽn thêm 15%** trong kỳ tới và bổ sung **01 biểu đồ cột Trước – Sau** phản ánh mức cải thiện.",
                f"Đề xuất phương án hành động cho **{ent}** dưới ràng buộc **không tăng tổng ngân sách**, kèm **bộ 03 chỉ số KPI theo dõi sau 30 ngày**.",
            ]
            t2_skill = "dựng Dashboard 1 trang gọn nhẹ kết nối Pivot Table + `Slicer`, tích hợp khung mô phỏng +15% động và biểu đồ so sánh Trước – Sau"
            t3_focus = "bảo đảm tính chính xác của mô phỏng +15%, tuân thủ ràng buộc không tăng ngân sách và đề xuất bộ KPI theo dõi sau 30 ngày khả thi"
        else:
            tasks = [
                f"Thiết kế sổ làm việc 3 lớp (`01_Raw_Data`, `02_Pivot_Source`, `03_Visual_Dashboard`) từ `{csv_name}` ({rows} dòng), tích hợp ô kiểm tra chéo khớp 100% Control Totals{master_clause}.",
                f"Hoàn thiện **Dashboard 1 trang gọn nhẹ, dễ tái sử dụng** theo {dims} gồm khung tóm tắt chỉ số động (`IFERROR`, khóa `$`), **03 biểu đồ cơ bản** đồng bộ màu nhấn + `Action Title` và **01–02 `Slicer`** lọc tương tác.",
                f"Xây dựng **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại các nhóm kinh doanh của **{ent}** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`).",
                f"Đóng gói **SOP vận hành và cập nhật Dashboard định kỳ** (cập nhật dữ liệu mới, kiểm tra Slicer, đối soát Control Totals) kèm kế hoạch hành động 30–60 ngày cho **{ent}**.",
            ]
            t2_skill = "thiết kế Dashboard 1 trang gọn nhẹ, tái sử dụng tốt với 03 biểu đồ cơ bản đồng bộ, `Slicer` hoạt động chuẩn và ô kiểm tra chéo Control Totals"
            t3_focus = "xây dựng Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, hoàn thiện SOP cập nhật Dashboard và kế hoạch 30–60 ngày"

    elif sess_num == 12:
        if level == 1:
            tasks = [
                f"Nhập toàn bộ `{csv_name}` ({rows} dòng) vào tab `01_Raw_Data`, kiểm tra các cột thực tế và đối soát khớp Control Totals ở Mục 4{master_clause}.",
                f"Tại tab `02_Story_Chart`, lập 01 bảng tổng hợp cơ bản theo {dim_short} và vẽ **01 biểu đồ cơ bản có màu nhấn (Highlight)** làm nổi bật đúng nhóm cần chú ý, kèm **Action Title** súc tích.",
                f"Viết câu chuyện dữ liệu ngắn gọn cho **{ent}** theo đúng **cấu trúc Data Storytelling 4 phần**: (1) *Bối cảnh & Câu hỏi kinh doanh*, (2) *Observation (Quan sát có số liệu)*, (3) *Insight (Nguyên nhân/ý nghĩa cốt lõi)* và (4) *Recommendation (01 khuyến nghị hành động ngắn hạn)*.",
            ]
            t2_skill = "lập bảng tổng hợp chính xác và thiết kế 01 biểu đồ có màu nhấn (Highlight) kèm `Action Title` hỗ trợ trực tiếp cho thông điệp chính"
            t3_focus = "trình bày đúng cấu trúc Data Storytelling 4 phần (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) tách bạch rõ Observation với Insight"
        elif level == 2:
            tasks = [
                f"Tổ chức tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tại tab `02_Story_Analysis`, lập bảng đối chiếu đa chiều theo {dims} (khóa `$`, bọc `IFERROR`) và thiết kế **02 biểu đồ có màu nhấn (Highlight)** kèm `Action Title` để minh họa **02 khoảng cách hiệu suất lớn nhất** tại **{ent}**.",
                f"Trình bày câu chuyện dữ liệu theo đúng **cấu trúc Data Storytelling 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`), trong đó nêu rõ lưu ý tránh nhầm lẫn **Tương quan và Nhân quả** và đề xuất **02 giải pháp có chỉ tiêu đo lường**.",
            ]
            t2_skill = "lập bảng đối chiếu có khóa `$`/`IFERROR` và thiết kế 02 biểu đồ Highlight có `Action Title` làm rõ 02 khoảng cách hiệu suất"
            t3_focus = "viết mạch lạc theo cấu trúc Data Storytelling 4 phần, chỉ rõ 02 khoảng cách hiệu suất, tránh nhầm lẫn Tương quan vs Nhân quả và nêu 02 giải pháp có chỉ tiêu đo lường"
        elif level == 3:
            tasks = [
                f"Xây dựng sổ làm việc 3 tab (`01_Raw_Data`, `02_Processing`, `03_Story_Visuals`) từ `{csv_name}` ({rows} dòng), đối soát khớp 100% Control Totals{master_clause}.",
                f"Phân tích dữ liệu theo {dims} (tính chỉ số tỷ lệ theo trọng số tổng tránh bẫy trung bình cộng) và dựng **02–03 biểu đồ Highlight** kèm `Action Title` dẫn dắt mạch lập luận theo từng bước.",
                f"Kiểm định tư duy **Tương quan vs Nhân quả** trên dữ liệu thực tế của **{ent}** để bóc tách đúng **nguyên nhân gốc rễ** và loại trừ ít nhất 01 giả thuyết suy diễn thiếu bằng chứng.",
                f"Hoàn thiện bài kể chuyện dữ liệu theo **cấu trúc 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`), so sánh **chi phí cơ hội của 02 phương án can thiệp** trước khi chốt khuyến nghị.",
            ]
            t2_skill = "tổng hợp đúng trọng số tổng và xây dựng chuỗi 2–3 biểu đồ Highlight + `Action Title` liên kết chặt chẽ theo mạch kể chuyện"
            t3_focus = "phân biệt sắc nét Tương quan vs Nhân quả, trình bày chuẩn Data Storytelling 4 phần và so sánh rõ chi phí cơ hội giữa 02 phương án"
        elif level == 4:
            tasks = [
                f"Chuẩn bị tab `01_Raw_Data` từ `{csv_name}` ({rows} dòng) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tổng hợp dữ liệu theo {dims} và thiết kế **02–03 biểu đồ Highlight** kèm `Action Title` khoanh vùng chính xác **01 điểm nghẽn lớn nhất** tại **{ent}**.",
                f"Xây dựng **khung tính toán phụ mô phỏng kịch bản cải thiện điểm nghẽn thêm 15%** trong kỳ tới và vẽ biểu đồ minh họa tác động dự kiến.",
                f"Đóng gói bài thuyết phục Ban Quản lý **{ent}** theo **cấu trúc Data Storytelling 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) dưới ràng buộc **không tăng tổng ngân sách**, kèm **bộ 03 chỉ số KPI theo dõi sau 30 ngày**.",
            ]
            t2_skill = "thiết kế chuỗi biểu đồ Highlight + `Action Title` và xây dựng khung tính toán phụ mô phỏng cải thiện +15% bằng công thức động"
            t3_focus = "trình bày thuyết phục theo cấu trúc Data Storytelling 4 phần, bảo đảm tính chính xác của mô phỏng +15%, ràng buộc ngân sách và bộ KPI 30 ngày"
        else:
            tasks = [
                f"Thiết lập sổ làm việc 3 lớp (`01_Raw_Data`, `02_Story_Data`, `03_Story_Deck_Model`) từ `{csv_name}` ({rows} dòng), tích hợp kiểm tra chéo khớp 100% Control Totals{master_clause}.",
                f"Thiết kế **bộ 03 biểu đồ Highlight chuẩn hóa** theo {dims} dẫn dắt trọn vẹn mạch kể chuyện từ tổng quan đến nguyên nhân và giải pháp, kết hợp quy tắc kiểm tra bẫy trung bình cộng và Tương quan vs Nhân quả.",
                f"Xây dựng **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`) để sắp xếp thứ tự ưu tiên khuyến nghị cho **{ent}**.",
                f"Hoàn thiện bài **Data Storytelling 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) kèm **SOP kiểm duyệt câu chuyện dữ liệu trước khi trình bày** và lộ trình 30–60 ngày.",
            ]
            t2_skill = "thiết kế hệ thống dữ liệu 3 lớp có kiểm tra chéo Control Totals và bộ 03 biểu đồ Highlight chuẩn hóa theo mạch kể chuyện"
            t3_focus = "hoàn thiện Data Storytelling 4 phần sắc bén, Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, SOP kiểm duyệt ngụy biện nhân quả và lộ trình 30–60 ngày"

    elif sess_num == 13:
        dirty = ent_cfg["dirty_desc"]
        if level == 1:
            tasks = [
                f"Nhập toàn bộ `{csv_name}` ({rows} dòng) vào tab `01_Raw_Data`, nhân bản sang `02_Cleaned_Data` để làm sạch các lỗi cơ bản ({dirty}) và đối soát khớp 100% Control Totals ở Mục 4{master_clause}.",
                f"Tại tab `03_Analysis`, dựng **01 bảng Pivot Table cơ bản** theo {dim_short} (lọc đơn `Hoàn thành`) và vẽ **01 biểu đồ cơ bản có `Action Title`** phản ánh bức tranh doanh thu và lợi nhuận ngành thiết bị điện tử.",
                f"Tóm tắt kết quả giải quyết bài toán kinh doanh tại **{ent}** theo cấu trúc ngắn gọn gồm **02 phát hiện định lượng (Observation/Insight)** và **01 khuyến nghị hành động ngắn hạn**.",
            ]
            t2_skill = "làm sạch dữ liệu giao dịch điện tử khớp Control Totals, dựng 01 Pivot Table cơ bản và 01 biểu đồ chuẩn `Action Title`"
            t3_focus = "rút ra 02 phát hiện định lượng sát bối cảnh ngành điện tử và đề xuất 01 khuyến nghị hành động khả thi"
        elif level == 2:
            tasks = [
                f"Tổ chức tab `01_Raw_Data` và `02_Cleaned_Data` từ `{csv_name}` ({rows} dòng), xử lý triệt để toàn bộ lỗi dữ liệu ({dirty}) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tại tab `03_Analysis`, xây dựng **02 bảng tổng hợp (Pivot Table hoặc `SUMIFS`/`COUNTIFS` khóa `$`, bọc `IFERROR`)** theo {dims} và vẽ **02 biểu đồ đối soát cơ bản** (`Combo` hoặc `Bar/Line`) có `Action Title`.",
                f"Chỉ ra **02 khoảng cách hiệu suất lớn nhất** tại **{ent}** (nêu rõ cơ chế phát sinh trong kinh doanh thiết bị công nghệ) và đề xuất **02 giải pháp có chỉ tiêu đo lường cụ thể**.",
            ]
            t2_skill = "làm sạch dữ liệu đa lỗi, đối soát đa chiều bằng Pivot Table / `SUMIFS` (`$`, `IFERROR`) và vẽ 02 biểu đồ cơ bản có `Action Title`"
            t3_focus = "chỉ rõ 02 khoảng cách hiệu suất gắn với đặc thù ngành điện tử, phân tích cơ chế phát sinh và nêu 02 giải pháp có chỉ tiêu đo lường"
        elif level == 3:
            tasks = [
                f"Thiết lập quy trình 3 tab (`01_Raw_Data`, `02_Cleaned_Data`, `03_Diagnostic_Report`) từ `{csv_name}` ({rows} dòng), ghi nhận Audit Log lỗi và làm sạch khớp 100% Control Totals{master_clause}.",
                f"Vận dụng chuỗi phân tích End-to-End (Pivot Table + `Slicer` + công thức tính tỷ lệ theo trọng số tổng tránh bẫy trung bình cộng) phân tách hiệu suất theo {dims}, kèm **02–03 biểu đồ Highlight** có `Action Title`.",
                f"Chẩn đoán **nguyên nhân gốc rễ** và chỉ ra **điểm dị biệt** làm suy giảm biên lợi nhuận hoặc ROI tại **{ent}**, định lượng tác động tài chính cụ thể.",
                f"Đề xuất **02 phương án can thiệp kinh doanh** và phân tích rõ **chi phí cơ hội** giữa hai phương án để khuyến nghị lựa chọn tối ưu.",
            ]
            t2_skill = "thực hiện quy trình phân tích End-to-End (làm sạch + Audit Log + Pivot Table/`Slicer` đúng trọng số tổng + 2–3 biểu đồ Highlight có `Action Title`)"
            t3_focus = "chẩn đoán chính xác nguyên nhân gốc rễ suy giảm biên lợi nhuận/ROI, chỉ rõ điểm dị biệt và so sánh chi phí cơ hội của 02 phương án"
        elif level == 4:
            tasks = [
                f"Xây dựng 3 tab (`01_Raw_Data`, `02_Cleaned_Data`, `03_Optimization_Model`) từ `{csv_name}` ({rows} dòng), làm sạch toàn bộ lỗi dữ liệu và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tổng hợp đa chiều theo {dims} bằng Pivot Table + biểu đồ cơ bản có màu nhấn để xác định đúng **01 điểm nghẽn có tác động lợi nhuận lớn nhất** tại **{ent}**.",
                f"Dựng **khung tính toán phụ mô phỏng kịch bản cải thiện điểm nghẽn thêm 15%** trong quý tới bằng công thức tham chiếu động và vẽ biểu đồ Trước – Sau minh họa.",
                f"Trình bày khuyến nghị theo cấu trúc **Data Storytelling 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) dưới ràng buộc **không tăng tổng ngân sách tiếp thị/vận hành**, kèm **bộ 03 chỉ số KPI theo dõi sau 30 ngày**.",
            ]
            t2_skill = "làm sạch dữ liệu, dựng Pivot Table + biểu đồ Highlight và khung mô phỏng cải thiện +15% động kèm biểu đồ Trước – Sau"
            t3_focus = "trình bày chuẩn Data Storytelling 4 phần, chứng minh độ chính xác của mô phỏng +15%, tuân thủ ràng buộc ngân sách và bộ KPI 30 ngày"
        else:
            tasks = [
                f"Thiết kế kiến trúc sổ làm việc End-to-End 3 lớp (`01_Raw_Data`, `02_Cleaning_QC`, `03_Business_Solution`) từ `{csv_name}` ({rows} dòng), tích hợp ô kiểm tra chéo khớp 100% Control Totals{master_clause}.",
                f"Xây dựng hệ thống Pivot Table + `Slicer` + **03 biểu đồ cơ bản gọn nhẹ** theo {dims}, bảo đảm mọi chỉ số biên lợi nhuận/tỷ lệ đều tính bằng công thức động (`IFERROR`, khóa `$`) và tự cập nhật khi thêm dữ liệu mới.",
                f"Thiết kế **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại các nhóm sản phẩm/kênh/phân khúc của **{ent}** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`).",
                f"Hoàn thiện **SOP quản trị dữ liệu bán hàng điện tử** (chuẩn hóa cột, `Data Validation`, lịch đối soát) kèm kế hoạch triển khai 30–60 ngày cho **{ent}**.",
            ]
            t2_skill = "thiết kế khung phân tích End-to-End 3 lớp có kiểm tra chéo Control Totals, Pivot Table + `Slicer` và 03 biểu đồ cơ bản gọn nhẹ tái sử dụng"
            t3_focus = "xây dựng Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, hoàn thiện SOP quản trị dữ liệu và lộ trình triển khai 30–60 ngày"

    else:  # Session 14
        dirty = ent_cfg["dirty_desc"]
        if level == 1:
            tasks = [
                f"Nhập toàn bộ `{csv_name}` ({rows} dòng) vào tab `01_Raw_Data`, kiểm tra và chuẩn hóa các lỗi dữ liệu ({dirty}) sang tab `02_Cleaned_Data` khớp 100% Control Totals ở Mục 4{master_clause}.",
                f"Tại tab `03_Presentation_Charts`, dựng **01 bảng tổng hợp cơ bản** (Pivot Table hoặc `SUMIFS`) theo {dim_short} và vẽ **01 biểu đồ cơ bản có `Action Title`** sẵn sàng đưa vào slide thuyết trình.",
                f"Lập **dàn ý thuyết trình ngắn theo cấu trúc 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) cho **{ent}** với 02 phát hiện định lượng và 01 khuyến nghị ngắn hạn.",
            ]
            t2_skill = "làm sạch/chuẩn hóa dữ liệu khớp Control Totals, dựng 01 bảng tổng hợp cơ bản và 01 biểu đồ chuẩn `Action Title` cho bài thuyết trình"
            t3_focus = "xây dựng dàn ý thuyết trình 4 phần mạch lạc gắn đặc thù ngành vàng bạc trang sức, có 02 phát hiện định lượng và 01 khuyến nghị ngắn hạn"
        elif level == 2:
            tasks = [
                f"Tổ chức tab `01_Raw_Data` và `02_Cleaned_Data` từ `{csv_name}` ({rows} dòng), chuẩn hóa dữ liệu ({dirty}) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tại tab `03_Presentation_Charts`, dựng **02 bảng Pivot Table đối soát** theo {dims} (kèm công thức phụ khóa `$`, bọc `IFERROR` tính biên lợi nhuận gộp) và vẽ **02 biểu đồ cơ bản có màu nhấn + `Action Title`** phục vụ minh họa thuyết trình.",
                f"Soạn **khung luận điểm thuyết trình 4 phần** chỉ rõ **02 khoảng cách hiệu suất lớn nhất** tại **{ent}** và đề xuất **02 giải pháp có chỉ tiêu đo lường** kèm 01 dự đoán câu hỏi phản biện từ Ban Lãnh đạo.",
            ]
            t2_skill = "chuẩn hóa dữ liệu khớp Control Totals, dựng 02 Pivot Table đối soát (`$`, `IFERROR`) và 02 biểu đồ cơ bản có màu nhấn + `Action Title`"
            t3_focus = "xây dựng luận điểm thuyết trình 4 phần rõ 02 khoảng cách hiệu suất, 02 giải pháp có chỉ tiêu đo lường và 01 phương án trả lời phản biện"
        elif level == 3:
            tasks = [
                f"Xây dựng sổ làm việc 3 tab (`01_Raw_Data`, `02_Processing`, `03_Presentation_Summary`) từ `{csv_name}` ({rows} dòng), chuẩn hóa dữ liệu ({dirty}) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Phân tích đa chiều theo {dims} (dùng Pivot Table + `Slicer` + công thức tính tỷ lệ theo trọng số tổng tránh bẫy trung bình cộng) và thiết kế **02–03 biểu đồ Highlight** kèm `Action Title` rõ thông điệp cho từng luận điểm.",
                f"Chẩn đoán **nguyên nhân gốc rễ** của chênh lệch biên lợi nhuận giữa các dòng trang sức/vàng hoặc phân khúc khách hàng tại **{ent}**, định lượng tác động tài chính.",
                f"Hoàn thiện **kịch bản thuyết trình 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`), so sánh **chi phí cơ hội của 02 phương án** và chuẩn bị câu trả lời cho **02 câu hỏi phản biện khó**.",
            ]
            t2_skill = "chuẩn hóa dữ liệu, phân tích đa chiều đúng trọng số tổng bằng Pivot Table/`Slicer` và thiết kế 2–3 biểu đồ Highlight + `Action Title` cho thuyết trình"
            t3_focus = "chẩn đoán chính xác nguyên nhân gốc rễ, so sánh chi phí cơ hội của 02 phương án và hoàn thiện kịch bản thuyết trình 4 phần kèm trả lời 02 câu hỏi phản biện"
        elif level == 4:
            tasks = [
                f"Chuẩn bị sổ làm việc 3 tab (`01_Raw_Data`, `02_Cleaned_Data`, `03_Scenario_Visuals`) từ `{csv_name}` ({rows} dòng), chuẩn hóa dữ liệu ({dirty}) và đối soát khớp 100% Control Totals{master_clause}.",
                f"Tổng hợp dữ liệu theo {dims} bằng Pivot Table + **02–03 biểu đồ cơ bản có màu nhấn** để xác định đúng **01 điểm nghẽn chiến lược lớn nhất** tại **{ent}**.",
                f"Xây dựng **khung tính toán phụ mô phỏng kịch bản cải thiện điểm nghẽn thêm 15%** trong năm 2026 bằng công thức động và vẽ biểu đồ so sánh Trước – Sau minh họa cho phần thuyết trình.",
                f"Hoàn thiện **kịch bản thuyết trình thuyết phục 4 phần** dưới ràng buộc **không tăng tổng ngân sách tiếp thị/vận hành**, kèm **bộ 03 chỉ số KPI theo dõi sau 30 ngày** và phương án xử lý 02 câu hỏi phản biện.",
            ]
            t2_skill = "chuẩn hóa dữ liệu, dựng Pivot Table + biểu đồ Highlight và khung mô phỏng +15% động kèm biểu đồ Trước – Sau phục vụ thuyết trình"
            t3_focus = "trình bày kịch bản thuyết trình 4 phần sắc bén, chứng minh tính chính xác của mô phỏng +15%, ràng buộc ngân sách, bộ KPI 30 ngày và trả lời phản biện"
        else:
            tasks = [
                f"Thiết kế hồ sơ dữ liệu thuyết trình 3 lớp (`01_Raw_Data`, `02_Cleaning_QC`, `03_Presentation_Dashboard`) từ `{csv_name}` ({rows} dòng), tích hợp ô kiểm tra chéo khớp 100% Control Totals{master_clause}.",
                f"Xây dựng **trang tổng hợp minh họa gọn nhẹ** gồm bảng chỉ số động (`IFERROR`, khóa `$`), Pivot Table + `Slicer` và **03 biểu đồ cơ bản đồng bộ màu nhấn + `Action Title`** theo {dims}.",
                f"Thiết kế **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại danh mục sản phẩm/kênh/phân khúc của **{ent}** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`).",
                f"Hoàn thiện **kịch bản thuyết trình tổng kết 4 phần** trình Ban Lãnh đạo **{ent}** (kèm SOP kiểm soát chất lượng dữ liệu định kỳ, lộ trình 30–60 ngày và 03 phương án trả lời phản biện dựa trên số liệu).",
            ]
            t2_skill = "thiết kế hồ sơ dữ liệu 3 lớp có kiểm tra chéo Control Totals, Pivot Table + `Slicer` và 03 biểu đồ cơ bản đồng bộ màu nhấn cho trình chiếu"
            t3_focus = "hoàn thiện Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, kịch bản thuyết trình tổng kết 4 phần, SOP dữ liệu, lộ trình 30–60 ngày và xử lý phản biện"

    # Build tailored 4-criteria Rubric (100% Bullet List, 5 tiers each)
    rubric_lines = [
        "Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:",
        "",
        f"- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `{csv_name}` (25% - 2.5 điểm):**",
        f"  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ {rows} dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals{master_rubric1}.",
        f"  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ {rows} dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng{master_rubric1} nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.",
        f"  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `{csv_name}` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.",
        f"  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `{csv_name}`.",
        f"  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.",
        f"- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**",
        f"  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của {LEVEL_META[level]['label'].split(' - ')[0]}: {t2_skill}; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.",
        f"  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ {rows} dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.",
        f"  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.",
        f"  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.",
        f"  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức{' hoặc Pivot Table' if sess_num >= 9 else ''} chứng minh trên Google Sheets.",
        f"- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho {ent} (30% - 3.0 điểm):**",
        f"  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy {LEVEL_META[level]['label'].split(' - ')[0]}: {t3_focus}; mọi lập luận đều dẫn chứng chính xác từ `{csv_name}`{master_rubric1}.",
        f"  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **{ent}** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.",
        f"  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **{ent}** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.",
        f"  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu {rows} dòng.",
        f"  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `{csv_name}` hoặc bỏ trống phần đề xuất giải pháp.",
        f"- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**",
        f"  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **{words}**, trình bày mạch lạc đầy đủ {num_tasks} nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.",
        f"  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ {num_tasks} nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.",
        f"  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.",
        f"  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.",
        f"  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.",
    ]

    return tasks, "\n".join(rubric_lines)


def generate_file_content(sess_num, level, bt_num):
    smeta = SESSIONS_META[sess_num]
    lmeta = LEVEL_META[level]
    ent_cfg = smeta["enterprises"][bt_num]

    ent = ent_cfg["ent"]
    csv_name = ent_cfg["csv"]
    master_name = ent_cfg["master"]

    ct_item = get_ct_item(sess_num, csv_name)
    master_item = get_ct_item(sess_num, master_name) if master_name else None

    drive_sess = DRIVE_DATA["sessions"][smeta["folder"]]
    drive_csv = drive_sess["csvs"][csv_name]
    drive_master = drive_sess["csvs"][master_name] if master_name else None

    code = f"DA101_S{sess_num:02d}_BTVN_M{level}_BT{bt_num}"
    title = smeta["titles"][level].format(ent=ent)
    rows = fmt_int(ct_item["raw_rows"])
    cols = ct_item["col_count"]

    tasks, rubric_md = build_tasks_and_rubric(sess_num, level, ent_cfg, ct_item, master_item)
    tasks_md = "\n".join(f"{idx}. {t}" for idx, t in enumerate(tasks, 1))

    # Build Input Data links
    data_links = [
        f"- **Thư mục Dataset Google Drive (Session {sess_num:02d}):** [Mở thư mục Datasets trên Google Drive]({drive_sess['datasets_folder_url']})",
        f"- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**",
        f"  - **`{csv_name}`** *({rows} dòng × {cols} cột)*: [Mở bằng Google Sheets]({drive_csv['sheet_url']}) | [Tải tệp CSV gốc]({drive_csv['csv_url']})",
    ]
    if master_item and drive_master:
        data_links.append(
            f"  - **`{master_name}`** *({fmt_int(master_item['raw_rows'])} dòng × {master_item['col_count']} cột)*: [Mở bằng Google Sheets]({drive_master['sheet_url']}) | [Tải tệp CSV gốc]({drive_master['csv_url']})"
        )
    data_links.append(
        f"- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive]({drive_sess['data_dictionary_url']})"
    )

    sample_table_md = build_sample_table(ct_item)
    ct_block_md = build_control_totals_block(ct_item, master_item)

    master_note_ctx = (
        f" kết hợp bảng tham chiếu `{master_name}` ({fmt_int(master_item['raw_rows'])} dòng × {master_item['col_count']} cột)"
        if master_item
        else ""
    )

    context_md = (
        f"**{ent}** ({ent_cfg['desc']}) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **{ent_cfg['period']}** "
        f"nhằm xử lý bài toán {ent_cfg['domain_problem']}. Hệ thống quản trị trích xuất tệp dữ liệu `{csv_name}` quy mô "
        f"**{rows} dòng × {cols} cột**{master_note_ctx} phản ánh chi tiết dữ liệu theo {ent_cfg['dims']}. "
        f"Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để {lmeta['ctx_goal']}."
    )

    situation_md = (
        f"Đóng vai **{lmeta['role']}** tại **{ent}**, bạn được giao chủ trì xử lý bộ dữ liệu `{csv_name}` ({rows} bản ghi) "
        f"trong phạm vi *{smeta['folder'].split(' - ', 1)[1]}*. Vấn đề thực tế cần tháo gỡ là {ent_cfg['domain_problem']}. "
        f"Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) "
        f"và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **{lmeta['time']}**."
    )

    content = f"""# Bài tập về nhà: {title}

## 1. Thông tin bài tập
- **Mã bài tập:** `{code}`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** {smeta['clo']}
- **Session:** {smeta['folder']}
- **Mức độ:** {lmeta['label']}
- **Thời gian làm bài dự kiến:** {lmeta['time']}
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
{context_md}

## 3. Tình huống
{situation_md}

## 4. Dữ liệu / Thông tin đầu vào
{chr(10).join(data_links)}

{sample_table_md}

{ct_block_md}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
{tasks_md}

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **{lmeta['words']}**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn {rows} dòng dữ liệu gốc tại tab `01_Raw_Data` từ `{csv_name}` và tổ chức các tab xử lý/tổng hợp bằng công thức{' hoặc Pivot Table' if sess_num >= 9 else ''} động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả {lmeta['num_tasks']} nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho {ent}:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
{rubric_md}
"""
    return content


def main():
    backed_up = 0
    written = 0

    for sess_num in range(8, 15):
        smeta = SESSIONS_META[sess_num]
        btvn_dir = COURSE_DIR / smeta["folder"] / "BTVN"
        btvn_dir.mkdir(parents=True, exist_ok=True)

        for level in range(1, 6):
            for bt_num in range(1, 4):
                fname = f"DA101_S{sess_num:02d}_BTVN_M{level}_BT{bt_num}.md"
                fpath = btvn_dir / fname

                # 1. Mandatory backup before overwrite (preserve original pre-edit backup)
                if fpath.exists():
                    rel = fpath.relative_to(ROOT)
                    bak_path = BACKUP_ROOT / rel
                    if not bak_path.exists():
                        bak_path.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(fpath, bak_path)
                        backed_up += 1

                # 2. Generate and write upgraded content
                content = generate_file_content(sess_num, level, bt_num)
                fpath.write_text(content, encoding="utf-8")
                written += 1

    print(f"Backup completed: {backed_up} files saved to {BACKUP_ROOT}")
    print(f"Generated & updated: {written} files in Session 08..14/BTVN/")


if __name__ == "__main__":
    main()
