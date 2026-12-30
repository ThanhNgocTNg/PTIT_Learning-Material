# -*- coding: utf-8 -*-
"""
step2_upgrade_da101_btth_and_210_btvn.py
================================================================================
1. Đọc drive_manifest.json (từ Bước 1) & da101_dataset_stats.json.
2. Nâng cấp toàn bộ 14 bài BTTH (DA101_S01..S14_Practical_Lab.md) + 14 Phiếu bài làm
   (DA101_S01..S14_Phieu_Trinh_Bay_Bai_Lam.md):
   - Tích hợp trọn bộ link Google Drive Folder + Google Sheets + CSV gốc + DATA_DICTIONARY.md
     (kèm bảng trích xuất mẫu 5 dòng bọc <div class="overflow-x-auto"> & Control Totals)
     theo đúng chuẩn môn DA301.
   - Đồng bộ toàn bộ con số quy mô bản ghi & số lượng lỗi kiểm toán (420 - 750 dòng).
   - Chuẩn hóa Phiếu bài làm (0 emoji Unicode, bảng bọc <div class="overflow-x-auto">).
3. Nâng cấp toàn bộ 210 bài BTVN (14 Sessions x 15 bài M1..M5 x BT1..BT3):
   - Thay thế bảng inline 6-10 dòng cũ bằng bộ dữ liệu lớn thực tế trên Google Drive
     (380 - 750 dòng/tệp: BT1 dùng Primary + Master CSV, BT2 dùng Dataset B, BT3 dùng Dataset C)
     kèm link Google Sheets trực tiếp, link CSV gốc, bảng mẫu 5 dòng & Control Totals.
   - Chuẩn hóa 100% quy tắc chống tái phạm: đúng trật tự Bloom M1(EASY) -> M2(FAIR/VDNC)
     -> M3(MEDIUM/PT) -> M4(GOOD/ST) -> M5(EXCELLENT/TK), khai báo rõ mã CLO, 15/15 bài
     trong cùng Session có Bối cảnh (## 2) và Tình huống (## 3) phân hóa độc lập 100%,
     Rubric 5 mức chất lượng dạng 100% Bullet List (0 bảng Markdown, 0 từ cấm, 0 emoji).
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import glob
import json
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    ROOT, "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation"
)
BAK_DIR = os.path.join(
    ROOT, "backups/output_bak/learning_material/output/pms/QTKD K26/DA101 - Data Analyst Foundation"
)
MANIFEST_PATH = os.path.join(ROOT, "scripts/by_course/da101/drive_manifest.json")
STATS_PATH = os.path.join(ROOT, "scripts/by_course/da101/da101_dataset_stats.json")

sys.path.insert(0, os.path.join(ROOT, "scripts/by_course/da101"))
from da101_dataset_specs import SESSION_SPECS

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+",
    flags=re.UNICODE,
)


def format_sample_markdown_table(csv_path: str, max_rows: int = 5, max_cols: int = 8) -> tuple:
    df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)
    cols = list(df.columns)[:max_cols]
    sub = df[cols].head(max_rows)
    headers = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join([":---"] * len(cols)) + " |"
    rows_md = [headers, sep]
    for _, row in sub.iterrows():
        vals = []
        for col in cols:
            v = str(row[col]).strip()
            vals.append("*(Trống)*" if v == "" else v.replace("|", "/"))
        rows_md.append("| " + " | ".join(vals) + " |")
    wrapped = '<div class="overflow-x-auto">\n\n' + "\n".join(rows_md) + "\n\n</div>"
    return wrapped, len(df), len(df.columns)


def build_links_block(session_name: str, s_manifest: dict, csv_names: list, local_ds_dir: str) -> str:
    lines = [
        f"- **Thư mục Dataset Google Drive ({session_name[:10]}):** [Mở thư mục Datasets trên Google Drive]({s_manifest['datasets_folder_url']})",
        "- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**",
    ]
    for cname in csv_names:
        cpath = os.path.join(local_ds_dir, cname)
        df_tmp = pd.read_csv(cpath, dtype=str, keep_default_na=False)
        r_cnt, c_cnt = len(df_tmp), len(df_tmp.columns)
        c_info = s_manifest["csvs"][cname]
        lines.append(
            f"  - **`{cname}`** *({r_cnt:,} dòng × {c_cnt} cột)*: "
            f"[Mở bằng Google Sheets]({c_info['sheet_url']}) | [Tải tệp CSV gốc]({c_info['csv_url']})"
        )
    if s_manifest.get("data_dictionary_url"):
        lines.append(
            f"- **Từ điển dữ liệu & Quy tắc đối soát:** "
            f"[Xem DATA_DICTIONARY.md trên Google Drive]({s_manifest['data_dictionary_url']})"
        )
    return "\n".join(lines)


def format_primary_control_totals(s_key: str, s_stats: dict) -> str:
    pm = s_stats["primary_meta"]
    p_name = s_stats["primary_csv"]
    m_name = s_stats["master_csv"]
    bullets = [f"- **`{p_name}`:** {pm['note']}"]
    label_map = {
        "total_qty": "Tổng số lượng (`SUM Quantity`)",
        "total_rev_vnd": "Tổng doanh thu (`SUM Revenue_VND`)",
        "clean_valid_revenue_vnd": "Tổng doanh thu đơn hợp lệ sau chuẩn hóa",
        "valid_orders_for_revenue": "Số đơn hợp lệ tính doanh thu",
        "total_pairs": "Tổng số đôi bán ra (`SUM Quantity`)",
        "total_discount_vnd": "Tổng chiết khấu (`SUM Discount`)",
        "total_net_revenue_vnd": "Tổng doanh thu thuần (`SUM Net_Revenue_VND`)",
        "valid_completed_orders": "Số đơn Hoàn thành hợp lệ (`Valid & Completed`)",
        "valid_net_revenue_vnd": "Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`)",
        "valid_revenue_vnd": "Tổng doanh thu hợp lệ (`Valid Revenue`)",
        "total_orders": "Tổng số đơn hàng (`SUM Orders`)",
        "total_revenue_vnd": "Tổng doanh thu (`SUM Revenue_VND`)",
        "total_gross_profit_vnd": "Tổng lợi nhuận gộp (`SUM Gross_Profit_VND`)",
        "total_net_profit_vnd": "Tổng lợi nhuận ròng (`SUM Net_Profit_VND`)",
        "total_completed_orders": "Tổng số đơn hoàn thành (`SUM Orders_Completed`)",
        "total_gross_revenue_vnd": "Tổng doanh thu gộp (`SUM Gross_Revenue_VND`)",
        "completed_revenue_mil": "Tổng doanh thu đơn Hoàn thành (Triệu VNĐ)",
        "completed_gp_mil": "Tổng lợi nhuận gộp đơn Hoàn thành (Triệu VNĐ)",
        "total_revenue_mil": "Tổng doanh thu (Triệu VNĐ)",
        "total_ad_spend_mil": "Tổng chi phí quảng cáo (Triệu VNĐ)",
        "total_net_profit_mil": "Tổng lợi nhuận ròng (Triệu VNĐ)",
        "total_repeat_orders": "Tổng số đơn mua lặp lại (`SUM Repeat_Orders`)",
        "avg_wait_min": "Thời gian chờ trung bình toàn mẫu (Phút)",
    }
    for k, lbl in label_map.items():
        if k in pm:
            val = pm[k]
            v_str = f"{val:,}" if isinstance(val, int) else f"{val:,.2f}"
            unit = " VNĐ" if k.endswith("_vnd") else ""
            bullets.append(f"  - {lbl}: **{v_str}{unit}**.")
    bullets.append(f"- **`{m_name}`:** Bảng danh mục tham chiếu chuẩn gồm **{s_stats['master_rows']} dòng** (`REF-S{s_key}-01` .. `REF-S{s_key}-{s_stats['master_rows']:02d}`).")
    return "\n".join(bullets)


BTTH_REPLACEMENTS = {
    "01": [("mẫu 60 hóa đơn", "mẫu 480 hóa đơn"), ("60 dòng", "480 dòng")],
    "02": [("64 dòng", "450 dòng"), ("$A$2:$A$100", "$A$2:$A$500")],
    "03": [("108 bản ghi", "520 bản ghi"), ("108 dòng", "520 dòng"), ("2 dòng mâu thuẫn", "6 dòng mâu thuẫn")],
    "04": [("60 giao dịch", "420 giao dịch"), ("60 dòng", "420 dòng")],
    "05": [("128 dòng", "540 dòng"), ("120 đơn duy nhất", "520 đơn duy nhất"), ("4 dòng `Quantity` lỗi", "12 dòng `Quantity` lỗi")],
    "06": [("72 dòng", "432 dòng")],
    "07": [("120 bản ghi", "540 bản ghi"), ("120 dòng", "540 dòng")],
    "08": [("126 dòng", "525 dòng"), ("xóa đúng 6 dòng trùng", "xóa đúng 25 dòng trùng (còn 500 đơn duy nhất)"), ("5 dòng `Quantity`", "15 dòng `Quantity`")],
    "09": [("120 bản ghi", "600 bản ghi"), ("120 dòng", "600 dòng"), ("114 bản ghi", "570 bản ghi"), ("6 bản ghi", "30 bản ghi"), ("6 dòng", "30 dòng")],
    "10": [("80 dòng", "480 dòng")],
    "11": [("144 dòng", "576 dòng")],
    "12": [("90 dòng", "540 dòng")],
    "13": [("156 dòng", "624 dòng"), ("Xóa 6 dòng trùng", "Xóa 24 dòng trùng"), ("xóa đúng 6 dòng trùng", "xóa đúng 24 dòng trùng"), ("còn 150 đơn duy nhất", "còn 600 đơn duy nhất"), ("3 dòng `Quantity` lỗi", "12 dòng `Quantity` lỗi")],
    "14": [("168 dòng", "750 dòng"), ("Loại bỏ 8 dòng trùng lặp", "Loại bỏ 30 dòng trùng lặp"), ("Xóa đúng 8 dòng trùng", "Xóa đúng 30 dòng trùng"), ("còn 160 đơn duy nhất", "còn 720 đơn duy nhất"), ("4 dòng `Quantity` lỗi (`-1`, `0`, 2 ô rỗng)", "16 dòng `Quantity` lỗi (`-1`, `0`, 6 ô rỗng)"), ("4 dòng lỗi số lượng", "16 dòng lỗi số lượng")],
}


def upgrade_btth_and_worksheets(manifest: dict, stats: dict) -> int:
    updated = 0
    for s_key, spec in sorted(SESSION_SPECS.items()):
        s_folder = spec["folder"]
        s_man = manifest["sessions"][s_folder]
        s_st = stats[s_key]
        local_ds_dir = os.path.join(COURSE_DIR, s_folder, "Datasets")

        # 1. Upgrade Practical_Lab.md from clean backup
        bak_lab = os.path.join(BAK_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Practical_Lab.md")
        out_lab = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Practical_Lab.md")
        lab_txt = open(bak_lab, encoding="utf-8").read()

        for old_s, new_s in BTTH_REPLACEMENTS.get(s_key, []):
            lab_txt = lab_txt.replace(old_s, new_s)

        p_csv = spec["primary_csv"]
        m_csv = spec["master_csv"]
        links_md = build_links_block(s_folder, s_man, [p_csv, m_csv], local_ds_dir)
        tbl_p, r_p, c_p = format_sample_markdown_table(os.path.join(local_ds_dir, p_csv))
        ct_md = format_primary_control_totals(s_key, s_st)

        new_ds_section = (
            f"### Bộ dữ liệu đầu vào\n"
            f"{links_md}\n\n"
            f"#### Bảng trích xuất mẫu `{p_csv}` (5/{r_p:,} dòng đầu × {c_p} cột):\n"
            f"{tbl_p}\n\n"
            f"#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):\n"
            f"{ct_md}\n\n"
            f"*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*"
        )

        lab_txt, n_sub = re.subn(
            r"### Bộ dữ liệu đầu vào.*?(?=\n---)",
            lambda _: new_ds_section,
            lab_txt,
            count=1,
            flags=re.S,
        )
        assert n_sub == 1, f"Failed replacing dataset block in {out_lab}"
        lab_txt = EMOJI_RE.sub("", lab_txt)
        with open(out_lab, "w", encoding="utf-8") as f:
            f.write(lab_txt.rstrip() + "\n")

        # 2. Clean & upgrade Phieu_Trinh_Bay_Bai_Lam.md
        bak_wk = os.path.join(BAK_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Phieu_Trinh_Bay_Bai_Lam.md")
        out_wk = os.path.join(COURSE_DIR, s_folder, "BTTH", f"DA101_S{s_key}_Phieu_Trinh_Bay_Bai_Lam.md")
        wk_txt = open(bak_wk, encoding="utf-8").read()
        wk_txt = EMOJI_RE.sub("", wk_txt)
        wk_txt = re.sub(r"####\s+Task\s+", "#### Task ", wk_txt)
        if '<div class="overflow-x-auto">' not in wk_txt and "| Chiều phân tích / Chỉ số |" in wk_txt:
            wk_txt = re.sub(
                r"(\| Chiều phân tích / Chỉ số \|.*?\n(?:\|.*?\n)+)",
                r'<div class="overflow-x-auto">\n\n\1\n</div>\n',
                wk_txt,
                flags=re.S,
            )
        with open(out_wk, "w", encoding="utf-8") as f:
            f.write(wk_txt.rstrip() + "\n")

        updated += 1
    return updated


LEVEL_META = {
    "M1": {
        "h1_verb": "Thực hành",
        "label": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
        "duration": "40 phút",
        "words": "450 - 550 từ",
        "num_tasks": 3,
        "role": "Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)",
        "quarter_focus": "đợt rà soát vận hành Tuần đầu Quý 1/2025 tại cụm điểm bán trọng điểm",
        "problem_angle": "chuẩn hóa thao tác nhập liệu và tổng hợp các chỉ số mô tả cơ bản trên toàn bộ tập dữ liệu thay vì chỉ nhìn vài dòng đơn lẻ",
    },
    "M2": {
        "h1_verb": "Đối soát đa chiều và",
        "label": "Mức 2: Vận dụng nâng cao (VDNC) - FAIR",
        "duration": "45 phút",
        "words": "500 - 600 từ",
        "num_tasks": 3,
        "role": "Chuyên viên Phân tích Dữ liệu Sơ cấp (Junior Data Analyst)",
        "quarter_focus": "kỳ đối soát hiệu suất giữa Quý 2/2025 khi sản lượng đơn hàng đa kênh tăng nhanh",
        "problem_angle": "kết hợp linh hoạt nhiều hàm xử lý và bộ lọc điều kiện trên Google Sheets để đối chiếu chéo giữa các khu vực và kênh bán hàng",
    },
    "M3": {
        "h1_verb": "Chẩn đoán hiệu suất vận hành qua",
        "label": "Mức 3: Phân tích (PT) - MEDIUM",
        "duration": "50 phút",
        "words": "550 - 700 từ",
        "num_tasks": 4,
        "role": "Chuyên viên Phân tích Kinh doanh (Business Data Analyst)",
        "quarter_focus": "phiên họp chẩn đoán điểm nghẽn vận hành Quý 3/2025 trước mùa cao điểm cuối năm",
        "problem_angle": "phân tách đa chiều nguyên nhân gốc rễ gây chênh lệch hiệu suất giữa các phân khúc, phát hiện các điểm dị biệt và định lượng tác động tài chính",
    },
    "M4": {
        "h1_verb": "Tối ưu hóa quyết định kinh doanh từ",
        "label": "Mức 4: Sáng tạo (ST) - GOOD",
        "duration": "55 phút",
        "words": "600 - 750 từ",
        "num_tasks": 4,
        "role": "Chuyên viên Tư vấn Phân tích Chiến lược (Senior Analytics Specialist)",
        "quarter_focus": "chương trình tối ưu hóa tăng trưởng và kiểm soát chi phí Quý 4/2025",
        "problem_angle": "xây dựng kịch bản cải tiến dựa trên bằng chứng dữ liệu dưới ràng buộc ngân sách không đổi và cân bằng đánh đổi giữa doanh thu với biên lợi nhuận",
    },
    "M5": {
        "h1_verb": "Thiết kế khung báo cáo điều hành và",
        "label": "Mức 5: Thiết kế (TK) - EXCELLENT",
        "duration": "60 phút",
        "words": "650 - 800 từ",
        "num_tasks": 4,
        "role": "Trưởng nhóm Phân tích Dữ liệu Vận hành (Lead Business Analyst)",
        "quarter_focus": "kế hoạch chuẩn hóa hệ thống báo cáo điều hành năm 2025 - 2026 trình Ban Giám đốc",
        "problem_angle": "thiết kế khung bảng tính tự động hóa kiểm soát chất lượng, ma trận ưu tiên hành động và quy trình quản trị dữ liệu chống tái diễn sai lệch cho toàn hệ thống",
    },
}


def build_btvn_tasks(s_key: str, m_key: str, ent_name: str, csv_list: list, tech_focus: str) -> list:
    main_csv = csv_list[0]
    ref_note = f" kết hợp đối chiếu bảng chuẩn `{csv_list[1]}`" if len(csv_list) > 1 else ""
    if m_key == "M1":
        return [
            f"Mở trực tiếp tệp `{main_csv}` trên Google Sheets qua liên kết ở Mục 4 (hoặc tải CSV nhập vào tab `01_Raw_Data`), đóng băng dòng tiêu đề, nhân bản sang tab `02_Working` và kiểm tra đối chiếu tổng số dòng/cột khớp với Control Totals{ref_note}.",
            f"Thực hiện kỹ thuật trọng tâm của buổi học ({tech_focus}) để lập bảng tổng hợp kết quả theo Khu vực và Kênh bán hàng bằng công thức động 100% trên Google Sheets.",
            f"Từ bảng tổng hợp vừa tính trên toàn bộ bộ dữ liệu của {ent_name}, rút ra **02 phát hiện quan trọng (Insight)** kèm con số dẫn chứng cụ thể và đề xuất **01 hành động cải thiện ngắn hạn**.",
        ]
    if m_key == "M2":
        return [
            f"Truy cập bộ dữ liệu `{main_csv}` trên Google Sheets{ref_note}, thiết lập cấu trúc tách biệt `01_Raw_Data` và `02_Clean_Analysis`, đồng thời kiểm định nhanh tính toàn vẹn dữ liệu đầu vào bằng công thức kiểm đếm.",
            f"Vận dụng nâng cao nhóm công cụ ({tech_focus}) với địa chỉ tham chiếu cố định (`$`) và hàm bẫy lỗi (`IFERROR`) để so sánh hiệu suất giữa các dòng sản phẩm, kênh phân phối và thời kỳ.",
            f"Xác định **02 khoảng cách hiệu suất lớn nhất** giữa các nhóm nghiệp vụ tại {ent_name}, giải thích cơ chế phát sinh từ dữ liệu và đề xuất **02 giải pháp điều chỉnh** có chỉ tiêu đo lường rõ ràng.",
        ]
    if m_key == "M3":
        return [
            f"Kết nối và chuẩn bị bộ dữ liệu `{main_csv}`{ref_note} trên Google Sheets theo chuẩn 3 tab (`01_Raw_Data`, `02_Processing`, `03_Diagnostic_Summary`), đối soát khớp tuyệt đối với Control Totals ở Mục 4.",
            f"Triển khai đầy đủ chuỗi kỹ thuật ({tech_focus}) để bóc tách chi tiết sự biến động chỉ số theo ít nhất 3 chiều phân tích (Thời gian × Khu vực × Kênh/Sản phẩm).",
            f"Phân tích nguyên nhân gốc rễ giải thích vì sao xuất hiện nhóm có quy mô giao dịch cao nhưng hiệu quả thực thu/chất lượng vận hành lại suy giảm tại {ent_name}, tránh bẫy lấy trung bình cộng sai nguyên lý.",
            f"Lập báo cáo chẩn đoán đề xuất **02 phương án can thiệp**, phân tích rõ lợi ích kỳ vọng và chi phí cơ hội của từng phương án dựa trên số liệu đã tính.",
        ]
    if m_key == "M4":
        return [
            f"Thiết lập không gian phân tích chuẩn mực từ bộ dữ liệu lớn `{main_csv}`{ref_note} trên Google Sheets, thực hiện kiểm toán đầu vào và chuẩn hóa toàn bộ trường tính toán.",
            f"Kết hợp sáng tạo bộ kỹ thuật ({tech_focus}) để xây dựng mô hình so sánh đa chiều và làm nổi bật các phân khúc tăng trưởng nóng đối lập với phân khúc rủi ro cao tại {ent_name}.",
            f"Mô phỏng tác động lên tổng doanh thu hoặc lợi nhuận đóng góp nếu {ent_name} cải thiện được điểm nghẽn lớn nhất thêm 15% trong quý tới ngay trên một khung tính toán phụ của Google Sheets.",
            f"Trình bày khuyến nghị theo cấu trúc **Bối cảnh – Phát hiện – Insight – Đề xuất** dưới ràng buộc **không tăng tổng ngân sách vận hành hiện tại**, kèm bộ KPI theo dõi sau 30 ngày.",
        ]
    # M5
    return [
        f"Khởi tạo kiến trúc sổ làm việc Google Sheets chuyên nghiệp từ `{main_csv}`{ref_note} gồm đủ các lớp: Dữ liệu gốc (`01_Raw_Data`), Xử lý & Kiểm soát lỗi (`02_Transform_QC`) và Báo cáo tổng hợp điều hành (`03_Executive_Model`).",
        f"Thiết kế hệ thống công thức/bảng tổng hợp tự động hóa theo trọng tâm buổi học ({tech_focus}), tích hợp quy tắc kiểm tra chéo để mọi bảng báo cáo luôn khớp 100% với Control Totals.",
        f"Xây dựng **Ma trận Ưu tiên Hành động 4 ô (Tác động cao/thấp × Độ khả thi cao/thấp)** phân loại các khu vực, kênh hoặc dòng sản phẩm của {ent_name} dựa trực tiếp trên ngưỡng phân vị từ bộ dữ liệu.",
        f"Đóng gói quy chuẩn quản trị dữ liệu (SOP ngắn gọn về định dạng cột, Data Validation và lịch đối soát định kỳ) kèm kế hoạch hành động 30–60 ngày trình Ban Giám đốc {ent_name}.",
    ]


def upgrade_all_210_btvn(manifest: dict, stats: dict) -> int:
    count = 0
    for s_key, spec in sorted(SESSION_SPECS.items()):
        s_folder = spec["folder"]
        s_man = manifest["sessions"][s_folder]
        s_st = stats[s_key]
        local_ds_dir = os.path.join(COURSE_DIR, s_folder, "Datasets")
        btvn_dir = os.path.join(COURSE_DIR, s_folder, "BTVN")

        bt_configs = {
            "BT1": {
                "ent": spec["bt1_ent"],
                "csvs": [spec["primary_csv"], spec["master_csv"]],
                "ct_fn": lambda: format_primary_control_totals(s_key, s_st),
            },
            "BT2": {
                "ent": spec["bt2_ent"],
                "csvs": [spec["bt2_csv"]],
                "ct_fn": lambda: (
                    f"- **`{spec['bt2_csv']}` ({spec['bt2_ent'][0]}):** Tổng **{s_st['bt2_meta']['total_rows']:,} dòng** "
                    f"(số bản ghi duy nhất: **{s_st['bt2_meta']['unique_records']:,}**, trùng lặp: **{s_st['bt2_meta']['duplicate_rows']} dòng**); "
                    f"số đơn `Hoàn thành` hợp lệ: **{s_st['bt2_meta']['valid_completed_orders']:,} đơn**; "
                    f"tổng `Net_Revenue_VND` hợp lệ: **{s_st['bt2_meta']['valid_net_revenue_vnd']:,} VNĐ**."
                ),
            },
            "BT3": {
                "ent": spec["bt3_ent"],
                "csvs": [spec["bt3_csv"]],
                "ct_fn": lambda: (
                    f"- **`{spec['bt3_csv']}` ({spec['bt3_ent'][0]}):** Tổng **{s_st['bt3_meta']['total_rows']:,} dòng** "
                    f"(số bản ghi duy nhất: **{s_st['bt3_meta']['unique_records']:,}**, trùng lặp: **{s_st['bt3_meta']['duplicate_rows']} dòng**); "
                    f"số đơn `Hoàn thành` hợp lệ: **{s_st['bt3_meta']['valid_completed_orders']:,} đơn**; "
                    f"tổng `Net_Revenue_VND` hợp lệ: **{s_st['bt3_meta']['valid_net_revenue_vnd']:,} VNĐ**."
                ),
            },
        }

        for m_key in ["M1", "M2", "M3", "M4", "M5"]:
            lm = LEVEL_META[m_key]
            for bt_key in ["BT1", "BT2", "BT3"]:
                ex_code = f"DA101_S{s_key}_BTVN_{m_key}_{bt_key}"
                bak_f = os.path.join(BAK_DIR, s_folder, "BTVN", f"{ex_code}.md")
                out_f = os.path.join(btvn_dir, f"{ex_code}.md")

                btc = bt_configs[bt_key]
                ent_name, ent_desc = btc["ent"]
                csv_list = btc["csvs"]
                main_csv = csv_list[0]

                topic_lower = spec["title"][0].lower() + spec["title"][1:]
                h1_line = f"# Bài tập về nhà: {lm['h1_verb']} {topic_lower} tại {ent_name}"

                links_md = build_links_block(s_folder, s_man, csv_list, local_ds_dir)
                tbl_md, r_cnt, c_cnt = format_sample_markdown_table(os.path.join(local_ds_dir, main_csv))
                ct_md = btc["ct_fn"]()

                context_md = (
                    f"**{ent_name}** ({ent_desc}) đang bước vào {lm['quarter_focus']}. "
                    f"Hệ thống vận hành xuất ra bộ dữ liệu `{main_csv}` quy mô **{r_cnt:,} dòng × {c_cnt} cột** phản ánh chi tiết hoạt động thực tế theo thời gian, khu vực, kênh phân phối và trạng thái đơn hàng. "
                    f"Ban quản lý cần đội ngũ phân tích khai thác trực tiếp bộ dữ liệu lớn này trên Google Sheets để ra quyết định kịp thời cho kỳ kế hoạch tiếp theo."
                )

                situation_md = (
                    f"Đóng vai **{lm['role']}** tại **{ent_name}**, bạn được giao chủ trì xử lý tệp dữ liệu `{main_csv}` ({r_cnt:,} bản ghi) trong khuôn khổ nội dung *{spec['title']}*. "
                    f"Thách thức đặt ra trong kỳ này là phải {lm['problem_angle']}, đảm bảo mọi con số báo cáo đều truy xuất từ công thức động và khớp chính xác với bộ chỉ số đối soát chuẩn (Control Totals)."
                )

                tasks = build_btvn_tasks(s_key, m_key, ent_name, csv_list, spec["tech_focus"])
                tasks_md = "\n".join(f"{idx}. {t}" for idx, t in enumerate(tasks, 1))

                deliverables_md = (
                    f"- **Hình thức nộp:** 01 báo cáo phân tích định dạng Markdown (dung lượng **{lm['words']}**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).\n"
                    f"- **Cấu trúc sản phẩm bắt buộc:**\n"
                    f"  1. **Tệp Google Sheets hoàn chỉnh:** Có tab `01_Raw_Data` bảo toàn {r_cnt:,} dòng dữ liệu gốc từ `{main_csv}` và các tab xử lý/tổng hợp bằng công thức động (tuyệt đối không gõ tay kết quả tĩnh).\n"
                    f"  2. **Báo cáo kết quả {lm['num_tasks']} nhiệm vụ:** Trình bày rõ công thức Google Sheets đã dùng, bảng tóm tắt số liệu đã đối soát khớp Control Totals và phân tích chuyên môn.\n"
                    f"  3. **Khuyến nghị hành động cho {ent_name}:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số KPI đo lường hiệu quả."
                )

                rubric_md = f"""Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `{main_csv}` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ {r_cnt:,} dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc và tab xử lý, cố định tiêu đề và đối soát khớp 100% Control Totals.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ {r_cnt:,} dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng nhưng định dạng hiển thị tiền tệ/ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng bộ dữ liệu nhưng đặt tên tab chưa khoa học hoặc thiếu bước kiểm tra đối soát số lượng bản ghi ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp ngay trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của tệp `{main_csv}`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật công thức và xử lý dữ liệu trên Google Sheets (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Vận dụng chính xác 100% nhóm kỹ thuật ({spec['tech_focus']}), khóa tham chiếu `$` chuẩn xác, bọc `IFERROR` an toàn, không phát sinh bất kỳ lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Công thức chạy đúng kết quả nghiệp vụ trên toàn bộ {r_cnt:,} dòng nhưng chưa tối ưu khóa tham chiếu tuyệt đối hoặc thiếu hàm bẫy lỗi ở 1 cột phụ.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng đúng hướng công thức chính nhưng còn sai sót nhỏ ở 1 điều kiện lọc hoặc tính trung bình cộng đơn giản thay vì tính theo trọng số tổng.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức nửa gõ tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ con số kết quả mà không có công thức Google Sheets chứng minh.
- **Tiêu chí 3 — Chiều sâu phân tích Insight và giải pháp thực tiễn cho {ent_name} (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân biệt sắc nét giữa số liệu mô tả (Information/Observation) với nguyên nhân cốt lõi (Insight), dẫn chứng chuẩn xác từ `{main_csv}` và đề xuất giải pháp khả thi kèm KPI đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu đa chiều từ bảng tổng hợp và nêu được đề xuất hợp lý nhưng KPI mục tiêu còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng xu hướng tăng/giảm chính từ dữ liệu của {ent_name} nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, ít trích dẫn con số cụ thể vừa tính được từ bộ dữ liệu {r_cnt:,} dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong tệp `{main_csv}` hoặc bỏ trống phần đề xuất hành động.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng {lm['words']}, cấu trúc mạch lạc theo đúng {lm['num_tasks']} nhiệm vụ, văn phong học thuật chuẩn mực, bảng tính sạch đẹp dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ các phần yêu cầu, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 10% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung chính nhưng trình bày chưa đồng nhất định dạng tiêu đề hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài."""

                full_md = f"""{h1_line}

## 1. Thông tin bài tập
- **Mã bài tập:** `{ex_code}`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** {spec['clo']}
- **Session:** {s_folder}
- **Mức độ:** {lm['label']}
- **Thời gian làm bài dự kiến:** {lm['duration']}
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
{context_md}

## 3. Tình huống
{situation_md}

## 4. Dữ liệu / Thông tin đầu vào
{links_md}

#### Bảng trích xuất mẫu `{main_csv}` (5/{r_cnt:,} dòng đầu × {c_cnt} cột):
{tbl_md}

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
{ct_md}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
{tasks_md}

## 6. Yêu cầu sản phẩm đầu ra
{deliverables_md}

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
{rubric_md}
"""
                full_md = EMOJI_RE.sub("", full_md)
                with open(out_f, "w", encoding="utf-8") as f:
                    f.write(full_md.rstrip() + "\n")
                count += 1
    return count


def main():
    assert os.path.exists(MANIFEST_PATH), f"Missing {MANIFEST_PATH} - run Step 1 first!"
    manifest = json.load(open(MANIFEST_PATH, encoding="utf-8"))
    stats = json.load(open(STATS_PATH, encoding="utf-8"))
    assert len(manifest.get("sessions", {})) == 14, "Manifest does not have all 14 sessions yet!"

    btth_cnt = upgrade_btth_and_worksheets(manifest, stats)
    print(f"[OK] Đã nâng cấp & đính link Google Drive/Sheets cho {btth_cnt}/14 BTTH + 14 Phiếu bài làm.", flush=True)

    btvn_cnt = upgrade_all_210_btvn(manifest, stats)
    print(f"[OK] Đã nâng cấp & đính link Google Drive/Sheets cho {btvn_cnt}/210 BTVN.", flush=True)


if __name__ == "__main__":
    main()
