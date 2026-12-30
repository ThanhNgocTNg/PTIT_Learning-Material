# -*- coding: utf-8 -*-
"""
update_s06_s15_exercises_and_sync_drive.py
================================================================================
Điều chỉnh & chuẩn hóa toàn bộ:
- 10 bài BTTH (DA301_S06..S15_Practical_Lab.md + DA301_S06..S15_Phieu_Trinh_Bay_Bai_Lam.md)
- 150 bài BTVN (Session 06 -> Session 15, mỗi buổi 15 bài M1..M5 x BT1..BT3)
Đồng bộ bản mới của BTTH & BTVN lên Google Drive.
TUYỆT ĐỐI KHÔNG ĐẨY LÊN LMS (theo đúng chỉ đạo của User).
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import json
import time
import glob
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
)
MANIFEST_PATH = os.path.join(ROOT, "scripts/by_course/da301/drive_manifest.json")
GDRIVE_CMD = shutil.which("gdrive.cmd") or shutil.which("gdrive") or "gdrive.cmd"
FOLDER_MIME = "application/vnd.google-apps.folder"

BTTH_CONFIG = {
    "Session 06": {
        "primary": ["thtruemilk_regional_sales.csv", "thtruemilk_product_master.csv"],
        "supp": ["vinamilk_regional_channel_sales.csv", "vinamilk_supply_promo_factors.csv"],
        "desc": {
            "thtruemilk_regional_sales.csv": "Kết quả kinh doanh theo 4 vùng (`Mien Bac`, `Mien Trung`, `Mien Nam`, `Tay Nguyen`), 3 kênh (`General Trade (GT)`, `Modern Trade (MT)`, `TH True Mart`) và 4 dòng sản phẩm chính, gồm đầy đủ sản lượng, đơn giá, doanh thu kế hoạch (`Prior_*`) vs thực tế (`Current_*`), tỷ lệ đứt hàng (`OOS_Rate_Pct`) và biến động lợi nhuận gộp (`GP_Variance`)",
            "thtruemilk_product_master.csv": "Danh mục sản phẩm chuẩn của TH True Milk gồm giá vốn (`Std_Cost`), giá niêm yết (`Base_Price`), biên lợi nhuận mục tiêu (`Margin`, `Target_Margin_Pct`) và tỷ lệ đứt hàng chuẩn (`OOS_Rate`)",
        },
    },
    "Session 07": {
        "primary": [
            "ghtk_shipment_orders_batch.csv",
            "ghtk_tracking_scan_logs.csv",
            "ghtk_cod_reconciliation_batch.csv",
            "ghtk_b2b_merchants.csv",
        ],
        "supp": ["ghtk_multi_source_schema_sample.csv"],
        "desc": {
            "ghtk_shipment_orders_batch.csv": "Bảng thông tin vận đơn gốc (1 dòng/`waybill_id`) gồm `merchant_id`, trọng lượng, cước vận chuyển (`shipping_fee_vnd`) và tiền thu hộ (`cod_amount_vnd`)",
            "ghtk_tracking_scan_logs.csv": "Bảng nhật ký quét mã bưu phẩm qua các kho trung chuyển (trung bình 3 sự kiện/`waybill_id`), dùng để thực hành kiểm soát Grain và chống bẫy nhân dòng (Fan-out Trap)",
            "ghtk_cod_reconciliation_batch.csv": "Bảng đối soát tiền mặt thu hộ COD (thiếu 16/350 đơn = 4.57% > ngưỡng 3% để kiểm thử Cầu chì Ngắt mạch Circuit Breaker)",
            "ghtk_b2b_merchants.csv": "Danh mục khách hàng doanh nghiệp và đối tác gửi hàng B2B của GHTK (`merchant_id`)",
        },
    },
    "Session 08": {
        "primary": ["longchau_prescriptions_sales.csv", "longchau_pharmacy_master.csv"],
        "supp": ["fpt_retail_midterm_raw_orders.csv", "fpt_retail_store_inventory.csv"],
        "desc": {
            "longchau_prescriptions_sales.csv": "Giao dịch nhà thuốc Long Châu theo khung giờ (`Shift_Time`), đơn kê đơn/không kê đơn, đơn giá, số lượng, doanh thu, tuổi khách hàng, dược sĩ phụ trách và các bẫy chất lượng dữ liệu cần kiểm định",
            "longchau_pharmacy_master.csv": "Danh mục chuẩn nhà thuốc FPT Long Châu gồm mã cửa hàng, tỉnh thành, phân hạng (`Tier`), thâm niên hoạt động (`Operating_Months`) và chỉ tiêu doanh thu tháng (`Monthly_Target_VND`)",
        },
    },
    "Session 09": {
        "primary": ["jtexpress_waybills_day1.csv", "jtexpress_hubs_master.csv", "jtexpress_tariffs.csv"],
        "supp": [],
        "desc": {
            "jtexpress_waybills_day1.csv": "Dữ liệu vận đơn giao nhận ngày gồm `Waybill_Number`, `Origin_Hub`, `Destination_Hub`, `Service_Type`, `Weight_Kg`, `COD_Amount`, `Shipping_Fee`, `Transit_Time_Hours`, `SLA_Hours` và các bản ghi lỗi trọng lượng/khóa ngoại để kiểm thử Circuit Breaker (`> 4%`)",
            "jtexpress_hubs_master.csv": "Danh mục kho trung chuyển & bưu cục J&T Express gồm `Hub_ID`, `Hub_Name`, `Province`, `Region`, `Hub_Type` và công suất thiết kế (`Capacity_Parcels_Day`)",
            "jtexpress_tariffs.csv": "Bảng biểu cước chuẩn quy định `Zone_Type`, `Base_Weight_Kg`, `Base_Price`, `Next_500g_Price` và cam kết `SLA_Hours`",
        },
    },
    "Session 10": {
        "primary": ["wincommerce_pos_daily_demand.csv", "wincommerce_seasonal_sales_series.csv"],
        "supp": ["wincommerce_store_cluster.csv"],
        "desc": {
            "wincommerce_pos_daily_demand.csv": "Chuỗi thời gian nhu cầu tiêu thụ hàng ngày xuyên suốt 365 ngày tại WinCommerce (gồm `daily_units_sold`, `inventory_units`, `unit_price_vnd`, `promotion_active`, `is_weekend`, cao điểm giáp Tết `is_tet_peak` và 5 ngày khuyết thiếu cần nội suy)",
            "wincommerce_seasonal_sales_series.csv": "Chuỗi doanh số 52 tuần × 4 ngành hàng × 2 cụm cửa hàng gồm `week_id`, `actual_sales_volume`, `is_holiday_week`, `promotional_discount_pct` và `seasonal_index`",
        },
    },
    "Session 11": {
        "primary": ["coopmart_fresh_daily_sales.csv", "coopmart_fresh_inventory.csv"],
        "supp": ["wincommerce_weekly_demand_history.csv", "wincommerce_promo_cost_parameters.csv"],
        "desc": {
            "coopmart_fresh_daily_sales.csv": "Chuỗi thời gian tiêu thụ thực phẩm tươi sống xuyên suốt **52 tuần** (`Week_Number` 1..52, 364 ngày × 3 nhóm hàng trọng điểm: `Thịt Tươi`, `Thủy Hải Sản`, `Rau Củ`) gồm sản lượng đặt, nhu cầu thực tế, lượng bán, lượng hủy (`Wastage_Kg`), lượng thiếu hụt (`Lost_Sales_Kg`), giá bán, nhiệt độ và ngày lễ",
            "coopmart_fresh_inventory.csv": "Bảng thông số chi phí và vận hành gồm giá vốn (`Cost_Price`), giá bán (`Selling_Price`), giá trị thanh lý cuối ngày (`Salvage_Value`), chi phí lưu kho, phạt thiếu hàng và `Lead_Time_Days` phục vụ mô hình Newsvendor",
        },
    },
    "Session 12": {
        "primary": ["pnj_store_sales.csv", "pnj_executive_kpi_snapshot.csv", "pnj_product_margins.csv"],
        "supp": [],
        "desc": {
            "pnj_store_sales.csv": "Giao dịch bán lẻ đa chi nhánh PNJ gồm doanh thu thuần (`net_revenue_vnd`), giá vốn (`cogs_vnd`), lợi nhuận gộp (`gross_profit_vnd`), chi phí vận hành (`operating_cost_vnd`), tồn kho tủ kính (`showcase_inventory_qty`) và nhân viên tư vấn (`sales_staff_id`)",
            "pnj_executive_kpi_snapshot.csv": "Bảng tổng hợp KPI điều hành theo vùng, kênh bán, dòng sản phẩm gồm doanh thu kế hoạch vs thực tế, lợi nhuận gộp (`gross_profit_bil`) và khách VIP (`vip_customer_count`)",
            "pnj_product_margins.csv": "Danh mục biên lợi nhuận gộp mục tiêu và giá trị hóa đơn trung bình theo dòng trang sức PNJ",
        },
    },
    "Session 13": {
        "primary": ["doji_store_transactions.csv", "doji_regional_target.csv", "doji_branch_scorecard.csv"],
        "supp": ["pnj_retail_transactions_update.csv", "pnj_branch_targets_costs.csv"],
        "desc": {
            "doji_store_transactions.csv": "Giao dịch bán lẻ tại 30 trung tâm kim hoàn DOJI trên 3 miền (`North`, `Central`, `South`) thuộc 4 dòng hàng (`Vang 24K`, `Trang suc Kim cuong`, `Trang suc Cuoi Wedding Land`, `Dong ho Cao cap`) gồm doanh thu (`Transaction_Value`), giá vốn (`COGS_VND`), lợi nhuận gộp (`Gross_Profit`) và điểm hài lòng (`Satisfaction_Score`)",
            "doji_regional_target.csv": "Bảng chỉ tiêu kế hoạch tháng của 30 trung tâm DOJI gồm `Monthly_Target_VND`, biên lợi nhuận mục tiêu (`Target_Gross_Margin_Pct`), diện tích quầy kệ (`Store_Area_Sqm`) và chi phí mặt bằng/nhân sự",
            "doji_branch_scorecard.csv": "Thẻ điểm đối chiếu tỷ lệ hoàn thành kế hoạch (`Achievement_Pct`) và tỷ lệ OPEX/Doanh thu theo từng chi nhánh DOJI",
        },
    },
    "Session 14": {
        "primary": ["viettelpost_network_volume.csv", "viettelpost_transit_hubs.csv", "viettelpost_route_costs.csv"],
        "supp": ["vtp_enterprise_analytics_mvp_data.csv"],
        "desc": {
            "viettelpost_network_volume.csv": "Dữ liệu vận hành **60 ngày** của các bưu cục & tuyến trục Viettel Post gồm `hub_id`, số lượng bưu tá (`active_couriers_count`), sản lượng nhận (`parcel_count`), phát thành công (`parcels_delivered`), tỷ lệ trễ hẹn (`late_delivery_pct`), công suất sử dụng (`capacity_utilization_pct`) và kịch bản ngày thường / Siêu Sale (`run_scenario`)",
            "viettelpost_transit_hubs.csv": "Danh mục 20 kho trung chuyển & bưu cục trọng điểm gồm tỉnh thành, diện tích kho (`warehouse_area_m2`), công suất thiết kế/ngày (`daily_parcel_capacity`), quân số bưu tá và định mức chi phí đơn vị (`unit_cost_per_parcel_vnd`)",
            "viettelpost_route_costs.csv": "Định mức chi phí vận tải cơ sở, phí cầu đường và chuẩn cam kết SLA của 45 tuyến kết nối",
        },
    },
    "Session 15": {
        "primary": ["masan_consumer_ecosystem.csv", "masan_cross_selling_matrix.csv", "masan_synergy_metrics.csv"],
        "supp": ["masan_capstone_stress_test_sales.csv", "masan_capstone_inventory_finance.csv"],
        "desc": {
            "masan_consumer_ecosystem.csv": "Giao dịch tích hợp hệ sinh thái Point-of-Life của Masan gồm phân nhóm Hội viên WIN (`is_win_member`), thương hiệu mua kèm (`consumer_brand`), vùng miền (`region`), ngày mua (`order_date`), tỷ lệ chiết khấu (`discount_pct`), giá trị thanh toán (`total_checkout_vnd`) và tần suất mua lặp lại (`repeat_orders_quarter`)",
            "masan_cross_selling_matrix.csv": "Ma trận bán chéo giữa các thương hiệu chủ lực (Omachi, MEATDeli, Chinsu, Ponnie, Vĩnh Hảo, Phúc Long) gồm `basket_penetration_pct`, `repeat_purchase_rate_pct` và `gross_margin_contribution_pct`",
            "masan_synergy_metrics.csv": "Chỉ số đo lường doanh thu cộng hưởng và chi phí tiết kiệm nhờ dùng chung hạ tầng hệ sinh thái Masan",
        },
    },
}


def run_gdrive(args, retries=8):
    cmd = [GDRIVE_CMD] + args
    for attempt in range(1, retries + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode == 0:
            time.sleep(0.25)
            return res.stdout.strip()
        err = (res.stderr or res.stdout or "").strip()
        if attempt < retries:
            if "rateLimitExceeded" in err or "RATE_LIMIT_EXCEEDED" in err or "Quota exceeded" in err:
                time.sleep(8.0 + attempt * 4.0)
            else:
                time.sleep(1.5 * attempt)
        else:
            raise RuntimeError(f"gdrive failed ({args}): {err}")


def parse_id(out_text: str) -> str:
    m = re.search(r"\(ID:\s*([A-Za-z0-9_\-]+)\)", out_text)
    if m:
        return m.group(1)
    data = json.loads(out_text)
    if isinstance(data, dict) and "id" in data:
        return data["id"]
    raise ValueError(f"Cannot parse Drive ID from: {out_text}")


def list_folder(folder_id: str) -> list:
    out = run_gdrive(["readonly", "ls", folder_id, "--max", "200", "--json"])
    return json.loads(out) if out else []


def ensure_subfolder(parent_id: str, existing_items: list, target_name: str) -> str:
    for it in existing_items:
        if it.get("mimeType") == FOLDER_MIME and it.get("name", "").lower() == target_name.lower():
            return it["id"]
    out = run_gdrive(["mutate", "mkdir", target_name, "--parent", parent_id])
    return parse_id(out)


def format_sample_markdown_table(csv_path, preferred_cols=None, max_rows=5, max_cols=8):
    df = pd.read_csv(csv_path)
    all_cols = list(df.columns)
    chosen = []
    if preferred_cols:
        # Keep first key column + preferred columns + fill up to max_cols
        if all_cols:
            chosen.append(all_cols[0])
        for c in preferred_cols:
            if c in all_cols and c not in chosen:
                chosen.append(c)
                if len(chosen) >= max_cols:
                    break
    for c in all_cols:
        if len(chosen) >= max_cols:
            break
        if c not in chosen:
            chosen.append(c)

    sub = df[chosen].head(max_rows).copy()
    headers = "| " + " | ".join(chosen) + " |"
    sep = "| " + " | ".join([":---"] * len(chosen)) + " |"
    rows_md = [headers, sep]
    for _, row in sub.iterrows():
        vals = []
        for col in chosen:
            v = row[col]
            if pd.isna(v):
                vals.append("NULL")
            elif isinstance(v, float):
                if v.is_integer():
                    vals.append(f"{int(v):,}")
                else:
                    vals.append(f"{v:,.4f}".rstrip("0").rstrip("."))
            elif isinstance(v, int):
                vals.append(f"{v:,}")
            else:
                vals.append(str(v).strip())
        rows_md.append("| " + " | ".join(vals) + " |")
    return "\n".join(rows_md), len(df), len(df.columns)


def extract_control_totals(dd_path: str) -> str:
    dd_txt = open(dd_path, encoding="utf-8").read()
    m = re.search(r"###\s+\d+\.\s+Bộ chỉ số đối soát chuẩn \(Control Totals\)\s*\n(.*)", dd_txt, flags=re.S)
    if not m:
        raise ValueError(f"Missing Control Totals section in {dd_path}")
    return m.group(1).strip()


def apply_btvn_text_fixes(s_prefix: str, txt: str) -> str:
    repls = {
        "Session 06": [
            ("`thtruemilk_regional_sales.csv` (60 bản ghi)", "`thtruemilk_regional_sales.csv` (360 bản ghi)"),
            ("trên 60 bản ghi TH True Milk", "trên 360 bản ghi TH True Milk"),
        ],
        "Session 07": [
            ("`ghtk_multi_source_schema_sample.csv` (45 bản ghi)", "`ghtk_multi_source_schema_sample.csv` (380 bản ghi)"),
            ("toàn bộ 45 vận đơn", "toàn bộ 380 vận đơn"),
            ("từ 45 dòng mẫu", "từ 380 dòng mẫu"),
        ],
        "Session 08": [
            ("`longchau_prescriptions_sales.csv` (60 đơn thuốc)", "`longchau_prescriptions_sales.csv` (420 bản ghi đơn thuốc)"),
            ("cho 60 đơn thuốc Long Châu", "cho 420 bản ghi đơn thuốc Long Châu"),
            ("toàn bộ 60 bản ghi trong `longchau_prescriptions_sales.csv`", "toàn bộ 420 bản ghi trong `longchau_prescriptions_sales.csv`"),
        ],
        "Session 09": [
            ("cho 60 vận đơn trong `jtexpress_waybills_day1.csv`", "cho 450 vận đơn trong `jtexpress_waybills_day1.csv`"),
            ("cho toàn bộ 60 vận đơn", "cho toàn bộ 450 vận đơn"),
            ("Với 60 vận đơn trong `jtexpress_waybills_day1.csv`", "Với 450 vận đơn trong `jtexpress_waybills_day1.csv`"),
        ],
        "Session 10": [
            ("`wincommerce_seasonal_sales_series.csv` (48 tuần)", "`wincommerce_seasonal_sales_series.csv` (416 bản ghi xuyên suốt 52 tuần)"),
        ],
        "Session 11": [
            ("trên 60 dòng giao dịch", "trên 1,092 dòng giao dịch (52 tuần)"),
            ("cho 60 dòng dữ liệu tươi sống", "cho 1,092 dòng dữ liệu tươi sống"),
            ("của 60 bản ghi", "của 1,092 bản ghi (52 tuần)"),
        ],
        "Session 12": [
            ("`pnj_executive_kpi_snapshot.csv` (45 bản ghi)", "`pnj_executive_kpi_snapshot.csv` (60 bản ghi)"),
            ("bảng số liệu chi tiết 45 dòng", "bảng số liệu tổng hợp 60 dòng"),
        ],
        "Session 13": [
            ("trên 60 giao dịch trong `doji_store_transactions.csv`", "trên 450 giao dịch trong `doji_store_transactions.csv`"),
            ("toàn bộ 60 giao dịch trong `doji_store_transactions.csv`", "toàn bộ 450 giao dịch trong `doji_store_transactions.csv`"),
        ],
        "Session 14": [
            ("`vtp_enterprise_analytics_mvp_data.csv` (60 vận đơn)", "`vtp_enterprise_analytics_mvp_data.csv` (380 vận đơn)"),
            ("từ 60 dòng mẫu", "từ 380 dòng mẫu"),
        ],
        "Session 15": [
            ("`masan_capstone_stress_test_sales.csv` (65 bản ghi", "`masan_capstone_stress_test_sales.csv` (480 bản ghi"),
            ("rà soát toàn bộ 65 bản ghi", "rà soát toàn bộ 480 bản ghi"),
            ("`Clean + Quarantine = 65`", "`Clean + Quarantine = 480`"),
        ],
    }
    for old_s, new_s in repls.get(s_prefix, []):
        txt = txt.replace(old_s, new_s)
    return txt


def apply_btth_body_fixes(s_prefix: str, lab_txt: str) -> str:
    if s_prefix == "Session 06":
        lab_txt = lab_txt.replace(
            "với tỷ lệ đứt hàng `OOS_Rate` từ bảng `thtruemilk_product_master.csv`",
            "với tỷ lệ đứt hàng thực tế `OOS_Rate_Pct` trong `thtruemilk_regional_sales.csv` và chuẩn tham chiếu `OOS_Rate` từ `thtruemilk_product_master.csv`"
        )
    elif s_prefix == "Session 07":
        lab_txt = lab_txt.replace(
            "Bảng thông tin vận đơn, Bảng nhật ký quét mã bưu phẩm và Bảng đối soát tiền mặt COD.",
            "Bảng thông tin vận đơn (`ghtk_shipment_orders_batch.csv`), Bảng nhật ký quét mã bưu phẩm (`ghtk_tracking_scan_logs.csv`) và Bảng đối soát tiền mặt COD (`ghtk_cod_reconciliation_batch.csv`)."
        )
        lab_txt = lab_txt.replace("`SUM(Shipping_Fee)`", "`SUM(shipping_fee_vnd)`")
    elif s_prefix == "Session 09":
        lab_txt = lab_txt.replace("`Origin_Hub_ID`", "`Origin_Hub`")
        lab_txt = lab_txt.replace("`Destination_Hub_ID`", "`Destination_Hub`")
        lab_txt = lab_txt.replace("(55 bản ghi)", "(450 bản ghi)")
        lab_txt = lab_txt.replace("`Waybill_Code`", "`Waybill_Number`")
        lab_txt = lab_txt.replace("`Weight_kg`", "`Weight_Kg`")
    return lab_txt


def upload_or_update_file(existing_map: dict, parent_folder_id: str, local_path: str) -> str:
    fname = os.path.basename(local_path)
    if fname in existing_map:
        fid = existing_map[fname]
        run_gdrive(["mutate", "update", fid, local_path])
        return fid
    out = run_gdrive(["mutate", "upload", local_path, "--parent", parent_folder_id])
    return parse_id(out)


def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    session_keys = sorted(
        [k for k in manifest["sessions"].keys() if any(k.startswith(f"Session {n:02d}") for n in range(6, 16))]
    )

    total_btth = 0
    total_btvn = 0

    for s_name in session_keys:
        s_prefix = s_name[:10]
        s_num = s_prefix.split()[1]
        print(f"\n=== ĐIỀU CHỈNH BTTH + 15 BTVN & ĐỒNG BỘ DRIVE: {s_name} ===", flush=True)

        s_info = manifest["sessions"][s_name]
        s_dir = os.path.join(COURSE_DIR, s_name)
        ds_dir = os.path.join(s_dir, "Datasets")
        btth_dir = os.path.join(s_dir, "BTTH")
        btvn_dir = os.path.join(s_dir, "BTVN")

        ct_body = extract_control_totals(os.path.join(ds_dir, "DATA_DICTIONARY.md"))
        cfg = BTTH_CONFIG[s_prefix]

        # ------------------------------------------------------------------
        # A. UPDATE BTTH (Worksheet + Practical Lab) & SYNC TO DRIVE BTTH
        # ------------------------------------------------------------------
        s_folder_id = s_info["session_folder_id"]
        s_sub_items = list_folder(s_folder_id)
        btth_drive_id = ensure_subfolder(s_folder_id, s_sub_items, "BTTH")
        btth_existing = {
            it["name"]: it["id"]
            for it in list_folder(btth_drive_id)
            if it.get("mimeType") != FOLDER_MIME and "name" in it
        }

        wk_name = f"DA301_S{s_num}_Phieu_Trinh_Bay_Bai_Lam.md"
        lab_name = f"DA301_S{s_num}_Practical_Lab.md"
        wk_path = os.path.join(btth_dir, wk_name)
        lab_path = os.path.join(btth_dir, lab_name)

        primary_inline = ", ".join([f"`{c}`" for c in cfg["primary"]] + ["`DATA_DICTIONARY.md`"])
        wk_ds_line = (
            f"- **Tập dữ liệu đầu vào sử dụng:** {primary_inline} "
            f"([Mở thư mục Datasets trên Google Drive]({s_info['datasets_folder_url']}))"
        )

        wk_txt = open(wk_path, encoding="utf-8").read()
        wk_txt = re.sub(
            r"^- \*\*Tập dữ liệu đầu vào sử dụng:\*\*.*$",
            lambda _: wk_ds_line,
            wk_txt,
            flags=re.M,
        )
        with open(wk_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(wk_txt)

        wk_drive_id = upload_or_update_file(btth_existing, btth_drive_id, wk_path)
        wk_drive_url = f"https://drive.google.com/file/d/{wk_drive_id}/view"

        # Build Section 4 for Practical_Lab.md
        sec4_lines = [
            "## 4. Dữ liệu đầu vào (Input Datasets)",
            "Bộ dữ liệu thực hành đã được chuẩn hóa đồng bộ trên Google Drive và Google Sheets để sinh viên tải về thực thi trực tiếp trong Python Sandbox:",
            f"- **Thư mục Dataset Google Drive ({s_prefix}):** [Mở thư mục Datasets trên Google Drive]({s_info['datasets_folder_url']})",
            "- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**",
        ]
        sample_tables = []
        for idx_p, cname in enumerate(cfg["primary"], start=1):
            cpath = os.path.join(ds_dir, cname)
            tbl_md, r_cnt, c_cnt = format_sample_markdown_table(cpath, max_rows=5, max_cols=8)
            cmeta = s_info["csvs"][cname]
            cdesc = cfg["desc"].get(cname, "Dữ liệu thực hành chuẩn hóa")
            sec4_lines.append(
                f"  - **`{cname}`** *({r_cnt:,} dòng, {c_cnt} cột)*: {cdesc} — "
                f"[Mở bằng Google Sheets]({cmeta['sheet_url']}) | [Tải tệp CSV gốc]({cmeta['csv_url']})"
            )
            if idx_p <= 3:
                sample_tables.append(f"#### Bảng 4.{idx_p}: Trích xuất mẫu `{cname}` (5/{r_cnt:,} dòng đầu)\n{tbl_md}")

        if cfg["supp"]:
            sec4_lines.append("- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**")
            for cname in cfg["supp"]:
                if cname not in s_info["csvs"]:
                    continue
                cpath = os.path.join(ds_dir, cname)
                _, r_cnt, c_cnt = format_sample_markdown_table(cpath, max_rows=2, max_cols=4)
                cmeta = s_info["csvs"][cname]
                sec4_lines.append(
                    f"  - **`{cname}`** *({r_cnt:,} dòng, {c_cnt} cột)*: "
                    f"[Mở bằng Google Sheets]({cmeta['sheet_url']}) | [Tải tệp CSV gốc]({cmeta['csv_url']})"
                )

        sec4_lines.append(
            f"- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive]({s_info['data_dictionary_url']})"
        )
        sec4_lines.append(
            f"- **Mẫu phiếu trình bày bài làm:** [Tải {wk_name} trên Google Drive]({wk_drive_url})"
        )

        new_sec4 = (
            "\n".join(sec4_lines)
            + "\n\n"
            + "\n\n".join(sample_tables)
            + f"\n\n#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):\n{ct_body}"
        )

        lab_txt = open(lab_path, encoding="utf-8").read()
        sec4_re = re.compile(r"## 4\. Dữ liệu đầu vào \(Input Datasets\).*?(?=\n---\n\n## 5\.)", flags=re.DOTALL)
        assert sec4_re.search(lab_txt), f"Missing Section 4 in {lab_name}"
        lab_txt = sec4_re.sub(lambda _: new_sec4.strip(), lab_txt, count=1)
        lab_txt = apply_btth_body_fixes(s_prefix, lab_txt)
        lab_txt = re.sub(
            r"^- \*\*Tập dữ liệu đầu vào sử dụng:\*\*.*$",
            lambda _: f"- **Tập dữ liệu đầu vào sử dụng:** {primary_inline}",
            lab_txt,
            flags=re.M,
        )

        with open(lab_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(lab_txt)

        lab_drive_id = upload_or_update_file(btth_existing, btth_drive_id, lab_path)
        s_info["btth_folder_id"] = btth_drive_id
        s_info["btth_folder_url"] = f"https://drive.google.com/drive/folders/{btth_drive_id}"
        s_info["practical_lab_drive_id"] = lab_drive_id
        s_info["worksheet_drive_id"] = wk_drive_id
        total_btth += 1
        print(f"  + BTTH synced: {lab_name} ({lab_drive_id}) & {wk_name} ({wk_drive_id})", flush=True)

        # ------------------------------------------------------------------
        # B. UPDATE 15 BTVNs & SYNC TO DRIVE BTVN FOLDER
        # ------------------------------------------------------------------
        btvn_folder_id = s_info["btvn_folder_id"]
        btvn_existing = {
            it["name"]: it["id"]
            for it in list_folder(btvn_folder_id)
            if it.get("mimeType") != FOLDER_MIME and "name" in it
        }
        btvn_files = sorted(glob.glob(os.path.join(btvn_dir, "*.md")))
        assert len(btvn_files) == 15, f"Expected 15 BTVNs in {s_name}, got {len(btvn_files)}"

        for bf in btvn_files:
            b_txt = open(bf, encoding="utf-8").read()
            b_txt = apply_btvn_text_fixes(s_prefix, b_txt)

            # Determine CSVs listed in existing Section 3 (preserve exact per-exercise dataset assignment)
            m_sec3 = re.search(r"## 3\. Dữ liệu đầu vào\n.*?(?=\n## 4\.)", b_txt, flags=re.S)
            assert m_sec3, f"Missing Section 3 in {bf}"
            old_sec3 = m_sec3.group(0)
            used_csvs = []
            for c_cand in re.findall(r"\*\*`([a-zA-Z0-9_]+\.csv)`\*\*", old_sec3):
                if c_cand in s_info["csvs"] and c_cand not in used_csvs:
                    used_csvs.append(c_cand)
            if not used_csvs:
                used_csvs = list(cfg["primary"][:2])

            # If S07 BTVN discusses Fan-out Trap across scan logs, include ghtk_tracking_scan_logs.csv too
            if s_prefix == "Session 07" and ("Fan-out" in b_txt or "quét" in b_txt.lower()):
                if "ghtk_tracking_scan_logs.csv" not in used_csvs:
                    used_csvs.append("ghtk_tracking_scan_logs.csv")

            # Extract column tokens referenced in Section 4 so sample preview tables prioritize them
            m_sec4 = re.search(r"## 4\..*?(?=\n## 5\.)", b_txt, flags=re.S)
            sec4_body = m_sec4.group(0) if m_sec4 else ""
            sec4_tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_%]*", sec4_body)

            links = [
                f"- **Thư mục Dataset Google Drive ({s_prefix}):** [Mở thư mục Datasets trên Google Drive]({s_info['datasets_folder_url']})",
                "- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**",
            ]
            tables_md = []
            for idx_c, cname in enumerate(used_csvs, start=1):
                cpath = os.path.join(ds_dir, cname)
                tbl_s, r_c, c_c = format_sample_markdown_table(
                    cpath, preferred_cols=sec4_tokens, max_rows=5, max_cols=8
                )
                cm = s_info["csvs"][cname]
                links.append(
                    f"  - **`{cname}`** *({r_c:,} dòng, {c_c} cột)*: "
                    f"[Mở bằng Google Sheets]({cm['sheet_url']}) | [Tải tệp CSV gốc]({cm['csv_url']})"
                )
                tables_md.append(
                    f"#### Bảng 3.{idx_c}: Trích xuất mẫu dữ liệu `{cname}` (5/{r_c:,} dòng đầu)\n{tbl_s}"
                )
            links.append(
                f"- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive]({s_info['data_dictionary_url']})"
            )

            new_sec3 = (
                "## 3. Dữ liệu đầu vào\n"
                + "\n".join(links)
                + "\n\n"
                + "\n\n".join(tables_md)
                + f"\n\n#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):\n{ct_body}"
                + "\n\n*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*"
            )

            b_txt = re.sub(
                r"## 3\. Dữ liệu đầu vào\n.*?(?=\n\n## 4\.)",
                lambda _: new_sec3,
                b_txt,
                count=1,
                flags=re.S,
            )
            with open(bf, "w", encoding="utf-8", newline="\n") as f:
                f.write(b_txt)

        # Upload all 15 BTVNs to Google Drive concurrently (max 3 workers to respect Drive quota)
        with ThreadPoolExecutor(max_workers=3) as ex:
            futs = {
                ex.submit(upload_or_update_file, btvn_existing, btvn_folder_id, bf): os.path.basename(bf)
                for bf in btvn_files
            }
            for fut in as_completed(futs):
                _ = fut.result()
                total_btvn += 1

        print(f"  + Synced 15/15 BTVNs of {s_prefix} to Google Drive ({btvn_folder_id})", flush=True)

        with open(MANIFEST_PATH, "w", encoding="utf-8", newline="\n") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(
        f"\nHOÀN TẤT 100%: ĐÃ ĐIỀU CHỈNH & ĐỒNG BỘ GOOGLE DRIVE {total_btth} BTTH + {total_btvn} BTVN (KHÔNG ĐẨY LMS)!",
        flush=True,
    )


if __name__ == "__main__":
    main()
