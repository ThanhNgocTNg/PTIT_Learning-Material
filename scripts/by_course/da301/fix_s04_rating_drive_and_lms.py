# -*- coding: utf-8 -*-
"""
fix_s04_rating_drive_and_lms.py
================================================================================
Khắc phục bổ sung tệp dữ liệu đánh giá khách hàng (phuclong_customer_ratings.csv)
cho Session 04 (đặc biệt Bài 9 trên LMS: DA301_S04_BTVN_M2_BT3 và các bài liên quan):
1. Sao lưu an toàn toàn bộ Session 04 (Datasets + BTVN) & drive_manifest.json vào backups/output_bak/.
2. Sinh tệp phuclong_customer_ratings.csv (460 dòng, khớp nối 1-1 qua Order_Code với phuclong_pos_orders.csv)
   có mối tương quan thống kê thực tế giữa Customer_Rating với Quantity, Hour_Of_Day, Order_Channel, Store_Format.
3. Cập nhật đầy đủ Schema & Control Totals vào Datasets/DATA_DICTIONARY.md.
4. Tải phuclong_customer_ratings.csv (bản CSV gốc + bản Google Sheets) và cập nhật DATA_DICTIONARY.md lên
   thư mục Google Drive Session 04 Datasets (1A8q0kZvDy_JFJ7-N-Q7TRAGmzvgpEzc0), lưu vào drive_manifest.json.
5. Đính kèm link Google Sheets + CSV phuclong_customer_ratings.csv, bảng trích xuất mẫu 5 dòng,
   Control Totals và chuẩn hóa tên cột khớp thực tế cho Bài 9 (DA301_S04_BTVN_M2_BT3.md) cùng các bài
   liên quan trong Session 04; cập nhật lại các file BTVN lên thư mục BTVN trên Google Drive.
6. Đẩy cập nhật lên hệ thống LMS qua lms_update_homework và đối soát xác nhận trực tiếp từ LMS.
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
import time
import random
import shutil
import subprocess
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

ROOT_WORKSPACE = str(REPO_ROOT)
COURSE_REL = "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent"
SESSION_NAME = "Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent"

SESSION_DIR = os.path.join(ROOT_WORKSPACE, COURSE_REL, SESSION_NAME)
DS_DIR = os.path.join(SESSION_DIR, "Datasets")
BTVN_DIR = os.path.join(SESSION_DIR, "BTVN")

BAK_ROOT = os.path.join(ROOT_WORKSPACE, "backups", "output_bak")
MANIFEST_PATH = os.path.join(ROOT_WORKSPACE, "scripts/by_course/da301/drive_manifest.json")
GDRIVE_CMD = os.environ.get("GDRIVE_CMD") or str(_Path.home() / ".gemini/antigravity/bin/gdrive.cmd")

SHEET_MIME = "application/vnd.google-apps.spreadsheet"
FOLDER_MIME = "application/vnd.google-apps.folder"

sys.path.insert(0, os.path.join(ROOT_WORKSPACE, "scripts/by_course/da301"))
from step3_sync_all_btvn_to_lms import call_mcp, parse_btvn, COURSE_ID


def backup_file(abs_path: str):
    if os.path.exists(abs_path):
        rel = os.path.relpath(abs_path, ROOT_WORKSPACE)
        dst = os.path.join(BAK_ROOT, rel + ".pre_s04_rating_fix")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(abs_path, dst)


def run_gdrive(args, retries=8):
    cmd = [GDRIVE_CMD] + args
    for attempt in range(1, retries + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode == 0:
            time.sleep(0.35)
            return res.stdout.strip()
        err = (res.stderr or res.stdout or "").strip()
        if attempt < retries:
            if "rateLimitExceeded" in err or "RATE_LIMIT_EXCEEDED" in err or "Quota exceeded" in err:
                time.sleep(10.0 + attempt * 5.0)
            else:
                time.sleep(2.0 * attempt)
        else:
            raise RuntimeError(f"gdrive failed ({args}): {err}")


def parse_id_from_output(out_text: str) -> str:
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


def format_sample_markdown_table(csv_path, max_rows=5, max_cols=8):
    df = pd.read_csv(csv_path)
    cols = list(df.columns)[:max_cols]
    sub = df[cols].head(max_rows).copy()
    headers = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join([":---"] * len(cols)) + " |"
    rows_md = [headers, sep]
    for _, row in sub.iterrows():
        vals = []
        for col in cols:
            v = row[col]
            if pd.isna(v):
                vals.append("NULL")
            elif isinstance(v, float):
                if v.is_integer():
                    vals.append(f"{int(v):,}")
                else:
                    vals.append(f"{v:,.2f}")
            elif isinstance(v, int):
                vals.append(f"{v:,}")
            else:
                vals.append(str(v).strip())
        rows_md.append("| " + " | ".join(vals) + " |")
    return "\n".join(rows_md), len(df), len(df.columns)


def step1_generate_ratings_and_dd():
    print("\n=== BƯỚC 1: TẠO TỆP phuclong_customer_ratings.csv & CẬP NHẬT DATA_DICTIONARY.md ===", flush=True)
    pos_path = os.path.join(DS_DIR, "phuclong_pos_orders.csv")
    dd_path = os.path.join(DS_DIR, "DATA_DICTIONARY.md")
    ratings_path = os.path.join(DS_DIR, "phuclong_customer_ratings.csv")

    backup_file(dd_path)
    if os.path.exists(ratings_path):
        backup_file(ratings_path)

    df_pos = pd.read_csv(pos_path)
    rng = random.Random(20260409)

    rating_rows = []
    for idx, row in df_pos.iterrows():
        ord_code = row["Order_Code"]
        s_fmt = row["Store_Format"]
        ch = row["Order_Channel"]
        hr = int(row["Hour_Of_Day"])
        qty = int(row["Quantity"])

        # Peak hours at Phuc Long: lunch (11..13) and evening (18..20)
        is_peak = hr in (11, 12, 13, 18, 19, 20)
        is_delivery = ch in ("GrabFood", "ShopeeFood")

        # Wait time (minutes): base 5m + peak penalty + quantity penalty + delivery penalty + format factor
        wait = 5 + (qty - 1) * 3
        if is_peak:
            wait += rng.randint(5, 9)
        else:
            wait += rng.randint(0, 3)
        if is_delivery:
            wait += rng.randint(3, 7)
        if s_fmt == "Kiosk_Express" and qty >= 3:
            wait += rng.randint(2, 4)

        # Rating (1.0 .. 5.0 in 0.5 increments): starts around 4.8, drops with wait time, large qty, delivery/peak
        raw_score = 5.05 - 0.065 * (wait - 5) - 0.18 * max(0, qty - 1)
        if is_delivery:
            raw_score -= 0.22
        if s_fmt == "Flagship_Mall" and not is_peak:
            raw_score += 0.15
        raw_score += rng.uniform(-0.28, 0.28)
        clamped = max(1.5, min(5.0, raw_score))
        rating_val = round(clamped * 2) / 2.0

        # Feedback tag consistent with rating & context
        if rating_val >= 4.5:
            tag = rng.choice(["Do_Uong_Chuan_Vi", "Phuc_Vu_Nhanh_Than_Thien", "Dong_Goi_Chac_Chan"])
        elif rating_val >= 3.5:
            if is_peak:
                tag = "Cho_Hoi_Lau_Gio_Cao_Diem"
            elif is_delivery:
                tag = "Da_Hoi_Tan_Khi_Giao"
            else:
                tag = "Chat_Luong_On_Dinh"
        else:
            if qty >= 3:
                tag = "Qua_Tai_Don_Nhieu_Ly"
            elif is_delivery:
                tag = "Giao_Tre_Da_Tan_Nhat_Vi"
            else:
                tag = "Cho_Pha_Che_Qua_Lau"

        if ch == "GrabFood":
            src = "GrabFood_App_Review"
        elif ch == "ShopeeFood":
            src = "ShopeeFood_App_Review"
        elif ch == "Dine_In":
            src = rng.choice(["QR_Receipt_Survey", "PhucLong_Member_App"])
        else:
            src = rng.choice(["QR_Receipt_Survey", "PhucLong_Member_App"])

        rating_rows.append({
            "Rating_ID": f"PL_RAT_{10001 + idx}",
            "Order_Code": ord_code,
            "Customer_Rating": rating_val,
            "Prep_Wait_Minutes": int(wait),
            "Feedback_Tag": tag,
            "Survey_Source": src,
        })

    df_rat = pd.DataFrame(rating_rows)
    df_rat.to_csv(ratings_path, index=False, encoding="utf-8")

    # Verify correlations right now!
    merged = pd.merge(df_pos, df_rat, on="Order_Code", how="inner")
    corr_qty = merged["Customer_Rating"].corr(merged["Quantity"])
    corr_wait = merged["Customer_Rating"].corr(merged["Prep_Wait_Minutes"])
    mean_rating = df_rat["Customer_Rating"].mean()
    mean_wait = df_rat["Prep_Wait_Minutes"].mean()
    high_sat_pct = (df_rat["Customer_Rating"] >= 4.0).mean() * 100.0

    print(f"  + Created phuclong_customer_ratings.csv: {len(df_rat)} rows, {len(df_rat.columns)} cols")
    print(f"  + Mean Rating = {mean_rating:.2f}/5.0 | Mean Wait = {mean_wait:.2f} mins | >=4.0 stars = {high_sat_pct:.1f}%")
    print(f"  + Pearson r(Customer_Rating, Quantity) = {corr_qty:.3f} | r(Customer_Rating, Prep_Wait_Minutes) = {corr_wait:.3f}")

    # Update DATA_DICTIONARY.md with complete schemas & Control Totals
    dd_content = f"""# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ EDA (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 04: Thực hành xây dựng EDA & Statistical Analysis Agent
### Doanh nghiệp nghiên cứu: Chuỗi Trà & Cà phê Phúc Long (Phúc Long Coffee & Tea) & Highlands Coffee

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`phuclong_pos_orders.csv`** | 460 dòng | CSV (UTF-8) | Dữ liệu giao dịch POS chi tiết theo giờ, kênh mua, định dạng điểm bán, số lượng ly và chiết khấu. |
| **`phuclong_customer_ratings.csv`** | 460 dòng | CSV (UTF-8) | Dữ liệu đánh giá mức độ hài lòng khách hàng (`Customer_Rating`), thời gian chờ pha chế (`Prep_Wait_Minutes`) và nhãn phản hồi nối 1-1 theo `Order_Code`. |
| **`phuclong_menu_items.csv`** | 35 dòng | CSV (UTF-8) | Danh mục món thực đơn Phúc Long, giá vốn chuẩn (`Base_Cost`), giá bán niêm yết (`Selling_Price`) và biên lợi nhuận (`Margin_Pct`). |
| **`highlands_store_daily_metrics.csv`** | 155 dòng | CSV (UTF-8) | Dữ liệu hiệu suất bán hàng hàng ngày tại 5 chi nhánh Highlands Coffee khảo sát chéo. |
| **`highlands_product_mix.csv`** | 30 dòng | CSV (UTF-8) | Danh mục cấu trúc sản phẩm và tỷ suất lợi nhuận tham chiếu chuỗi Highlands Coffee. |

---

### 2. Cấu trúc các trường thông tin trọng tâm (Schema)

#### 2.1. Tệp `phuclong_pos_orders.csv` (460 dòng × 12 cột)
- `Order_Code` (String - PK): Mã đơn hàng duy nhất (`PL_ORD_10001` đến `PL_ORD_10460`).
- `Store_Code` (String): Mã cửa hàng Phúc Long (`PL_STR_01` đến `PL_STR_15`).
- `Store_Format` (String): Định dạng cửa hàng (`Flagship_Mall`, `Street_Front`, `Kiosk_Express`).
- `Order_Channel` (String): Kênh đặt hàng (`Dine_In`, `Take_Away`, `GrabFood`, `ShopeeFood`).
- `Order_Date` (Date): Ngày phát sinh giao dịch (`YYYY-MM-DD`).
- `Hour_Of_Day` (Integer): Khung giờ phát sinh đơn hàng trong ngày (`8` đến `21`).
- `SKU` (String - FK): Mã món đồ uống/bánh ngọt (tham chiếu `phuclong_menu_items.csv`).
- `Quantity` (Integer): Số lượng sản phẩm/ly trong đơn hàng.
- `Unit_Price` (Integer): Đơn giá bán niêm yết (VNĐ).
- `Discount_Amount` (Integer): Số tiền giảm giá khuyến mãi trực tiếp trên đơn (VNĐ).
- `Net_Amount` (Integer): Doanh thu thuần thực thu sau chiết khấu (`Quantity * Unit_Price - Discount_Amount`, VNĐ).
- `Payment_Type` (String): Phương thức thanh toán (`Cash`, `Momo`, `Card`, `VNPay`).

#### 2.2. Tệp `phuclong_customer_ratings.csv` (460 dòng × 6 cột)
- `Rating_ID` (String - PK): Mã phiếu đánh giá dịch vụ (`PL_RAT_10001` đến `PL_RAT_10460`).
- `Order_Code` (String - FK): Mã đơn hàng tương ứng (kết nối 1-1 với `phuclong_pos_orders.csv`).
- `Customer_Rating` (Float): Điểm hài lòng của khách hàng sau trải nghiệm (thang điểm từ `1.0` đến `5.0`, bước `0.5`).
- `Prep_Wait_Minutes` (Integer): Thời gian chờ hoàn tất pha chế và bàn giao đơn hàng (phút).
- `Feedback_Tag` (String): Nhãn phân loại phản hồi thực tế của khách hàng.
- `Survey_Source` (String): Kênh thu thập đánh giá (`QR_Receipt_Survey`, `PhucLong_Member_App`, `GrabFood_App_Review`, `ShopeeFood_App_Review`).

#### 2.3. Tệp `phuclong_menu_items.csv` (35 dòng × 6 cột)
- `SKU` (String - PK), `Item_Name` (String), `Category` (String), `Base_Cost` (Integer - VNĐ), `Selling_Price` (Integer - VNĐ), `Margin_Pct` (Float - %).

---

### 3. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `phuclong_pos_orders.csv` (460 đơn):**
  - Tổng doanh thu thuần (`SUM(Net_Amount)`): **31,823,000 VNĐ**
  - Tổng sản lượng món bán (`SUM(Quantity)`): **683 sản phẩm**
  - Tỷ lệ đơn giao hàng qua ứng dụng (`GrabFood` / `ShopeeFood`): **47.4%**
  - Món Best-seller đóng góp doanh thu lớn nhất: Trà Sữa Phúc Long (`SKU_PL_01`) và Trà Đào Cam Sả (`SKU_PL_02`).
- **Tệp `phuclong_customer_ratings.csv` (460 phiếu đánh giá):**
  - Điểm hài lòng trung bình toàn chuỗi (`MEAN(Customer_Rating)`): **{mean_rating:.2f} / 5.0 điểm**
  - Thời gian chờ trung bình (`MEAN(Prep_Wait_Minutes)`): **{mean_wait:.2f} phút**
  - Tỷ lệ đơn hàng đạt đánh giá tích cực (`Customer_Rating >= 4.0`): **{high_sat_pct:.1f}%**
"""
    with open(dd_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(dd_content)
    print("  + Updated DATA_DICTIONARY.md successfully.", flush=True)
    return ratings_path, dd_path


def step2_upload_to_drive(ratings_path: str, dd_path: str):
    print("\n=== BƯỚC 2: TẢI phuclong_customer_ratings.csv (CSV + GOOGLE SHEETS) LÊN GOOGLE DRIVE ===", flush=True)
    backup_file(MANIFEST_PATH)
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    s_info = manifest["sessions"][SESSION_NAME]
    ds_folder_id = s_info["datasets_folder_id"]

    ds_items = list_folder(ds_folder_id)
    raw_by_name = {}
    sheet_by_stem = {}
    for it in ds_items:
        nm = it.get("name", "")
        mt = it.get("mimeType", "")
        if mt == SHEET_MIME:
            stem = nm[:-4] if nm.lower().endswith(".csv") else nm
            sheet_by_stem[stem] = it
        elif mt != FOLDER_MIME:
            raw_by_name[nm] = it

    # 1. Update DATA_DICTIONARY.md on Drive
    if "DATA_DICTIONARY.md" in raw_by_name:
        dd_id = raw_by_name["DATA_DICTIONARY.md"]["id"]
        run_gdrive(["mutate", "update", dd_id, dd_path])
    else:
        out = run_gdrive(["mutate", "upload", dd_path, "--parent", ds_folder_id])
        dd_id = parse_id_from_output(out)
    s_info["data_dictionary_id"] = dd_id
    s_info["data_dictionary_url"] = f"https://drive.google.com/file/d/{dd_id}/view"
    print(f"  + Updated DATA_DICTIONARY.md on Drive (ID: {dd_id})", flush=True)

    # 2. Upload / update phuclong_customer_ratings.csv (raw CSV)
    fname = "phuclong_customer_ratings.csv"
    stem = "phuclong_customer_ratings"
    if fname in raw_by_name:
        csv_id = raw_by_name[fname]["id"]
        run_gdrive(["mutate", "update", csv_id, ratings_path])
    else:
        out = run_gdrive(["mutate", "upload", ratings_path, "--parent", ds_folder_id])
        csv_id = parse_id_from_output(out)
    print(f"  + Uploaded raw CSV {fname} (ID: {csv_id})", flush=True)

    # 3. Upload / update Google Sheet phuclong_customer_ratings
    if stem in sheet_by_stem:
        sheet_id = sheet_by_stem[stem]["id"]
        run_gdrive(["mutate", "update", sheet_id, ratings_path, "--mime-type", SHEET_MIME])
        if sheet_by_stem[stem].get("name") != stem:
            run_gdrive(["mutate", "rename", sheet_id, stem])
    else:
        out = run_gdrive(["mutate", "upload", ratings_path, "--mime-type", SHEET_MIME, "--parent", ds_folder_id])
        sheet_id = parse_id_from_output(out)
        run_gdrive(["mutate", "rename", sheet_id, stem])
    print(f"  + Uploaded Google Sheet {stem} (ID: {sheet_id})", flush=True)

    s_info["csvs"][fname] = {
        "csv_id": csv_id,
        "csv_url": f"https://drive.google.com/file/d/{csv_id}/view",
        "sheet_id": sheet_id,
        "sheet_url": f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit",
    }
    s_info["csvs"] = dict(sorted(s_info["csvs"].items(), key=lambda x: x[0]))

    with open(MANIFEST_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print("  + Saved updated drive_manifest.json", flush=True)
    return s_info


def build_s04_sec3(s_info: dict, csv_names: list) -> str:
    lines = [
        f"- **Thư mục Dataset Google Drive (Session 04):** [Mở thư mục Datasets trên Google Drive]({s_info['datasets_folder_url']})",
        "- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**",
    ]
    for cname in csv_names:
        cpath = os.path.join(DS_DIR, cname)
        df_tmp = pd.read_csv(cpath)
        r_cnt, c_cnt = len(df_tmp), len(df_tmp.columns)
        c_meta = s_info["csvs"][cname]
        lines.append(
            f"  - **`{cname}`** *({r_cnt:,} dòng, {c_cnt} cột)*: "
            f"[Mở bằng Google Sheets]({c_meta['sheet_url']}) | [Tải tệp CSV gốc]({c_meta['csv_url']})"
        )
    lines.append(
        f"- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** "
        f"[Xem DATA_DICTIONARY.md trên Google Drive]({s_info['data_dictionary_url']})"
    )

    tables_md = []
    for idx_t, cname in enumerate(csv_names, start=1):
        tbl_str, r_cnt, _ = format_sample_markdown_table(os.path.join(DS_DIR, cname))
        tables_md.append(f"#### Bảng 3.{idx_t}: Trích xuất mẫu dữ liệu `{cname}` (5/{r_cnt:,} dòng đầu)\n{tbl_str}")

    dd_txt = open(os.path.join(DS_DIR, "DATA_DICTIONARY.md"), encoding="utf-8").read()
    m_ct = re.search(r"### 3\. Bộ chỉ số đối soát chuẩn \(Control Totals\)\n(.*)", dd_txt, flags=re.S)
    ct_body = m_ct.group(1).strip() if m_ct else ""

    return (
        "## 3. Dữ liệu đầu vào\n"
        + "\n".join(lines)
        + "\n\n"
        + "\n\n".join(tables_md)
        + f"\n\n#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):\n{ct_body}"
        + "\n\n*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*\n"
    )


def step3_update_s04_btvns_and_drive(s_info: dict):
    print("\n=== BƯỚC 3: CẬP NHẬT BTVN SESSION 04 (ĐẶC BIỆT BÀI 9: M2_BT3) & ĐỒNG BỘ LÊN GOOGLE DRIVE ===", flush=True)
    # Files that explicitly analyze Customer_Rating get all 3 Phuc Long CSVs (orders + ratings + menu)
    # In fact, attaching phuclong_customer_ratings.csv to M1_BT2, M2_BT3 (Bài 9!), M4_BT3, M5_BT2, M5_BT3
    # ensures every exercise touching Customer_Rating has direct links & preview table!
    rating_btvns = {
        "DA301_S04_BTVN_M1_BT2.md",
        "DA301_S04_BTVN_M2_BT3.md",  # <-- LMS BÀI 9!
        "DA301_S04_BTVN_M4_BT3.md",
        "DA301_S04_BTVN_M5_BT2.md",
        "DA301_S04_BTVN_M5_BT3.md",
    }

    old_schema_str = (
        "`Order_Code, Store_Code, Store_Format, Order_Channel, Hour_Of_Day, Item_SKU, Item_Category, "
        "Cup_Quantity, Gross_Revenue, Discount_Amount, Net_Revenue, Customer_Rating | "
        "SKU, Item_Name, Category, Base_Cost, Selling_Price, Margin_Pct`"
    )
    new_schema_3files = (
        "`Order_Code, Store_Code, Store_Format, Order_Channel, Order_Date, Hour_Of_Day, SKU, Quantity, "
        "Unit_Price, Discount_Amount, Net_Amount, Payment_Type` (`phuclong_pos_orders.csv`) | "
        "`Rating_ID, Order_Code, Customer_Rating, Prep_Wait_Minutes, Feedback_Tag, Survey_Source` (`phuclong_customer_ratings.csv`) | "
        "`SKU, Item_Name, Category, Base_Cost, Selling_Price, Margin_Pct` (`phuclong_menu_items.csv`)"
    )
    new_schema_2files = (
        "`Order_Code, Store_Code, Store_Format, Order_Channel, Order_Date, Hour_Of_Day, SKU, Quantity, "
        "Unit_Price, Discount_Amount, Net_Amount, Payment_Type` (`phuclong_pos_orders.csv`) | "
        "`SKU, Item_Name, Category, Base_Cost, Selling_Price, Margin_Pct` (`phuclong_menu_items.csv`)"
    )

    btvn_files = sorted(glob.glob(os.path.join(BTVN_DIR, "*.md")))
    for bf in btvn_files:
        fname = os.path.basename(bf)
        backup_file(bf)
        txt = open(bf, encoding="utf-8").read()

        if fname in rating_btvns:
            csv_list = ["phuclong_pos_orders.csv", "phuclong_customer_ratings.csv", "phuclong_menu_items.csv"]
            txt = txt.replace(
                "tệp `phuclong_pos_orders.csv, phuclong_menu_items.csv`",
                "bộ tệp `phuclong_pos_orders.csv, phuclong_customer_ratings.csv, phuclong_menu_items.csv` (kết nối theo khóa `Order_Code` và `SKU`)"
            )
            txt = txt.replace(
                "bộ dữ liệu `phuclong_pos_orders.csv, phuclong_menu_items.csv`",
                "bộ dữ liệu `phuclong_pos_orders.csv, phuclong_customer_ratings.csv, phuclong_menu_items.csv` (kết nối theo khóa `Order_Code` và `SKU`)"
            )
            txt = txt.replace(
                "tập dữ liệu `phuclong_pos_orders.csv, phuclong_menu_items.csv`",
                "tập dữ liệu `phuclong_pos_orders.csv, phuclong_customer_ratings.csv, phuclong_menu_items.csv`"
            )
            txt = txt.replace(old_schema_str, new_schema_3files)
        else:
            csv_list = ["phuclong_pos_orders.csv", "phuclong_menu_items.csv"]
            txt = txt.replace(old_schema_str, new_schema_2files)

        # Normalize legacy column aliases so students never encounter missing column names
        txt = txt.replace("`Cup_Quantity`", "`Quantity`")
        txt = txt.replace("`Net_Revenue`", "`Net_Amount`")
        txt = txt.replace("`Item_SKU`", "`SKU`")
        txt = txt.replace("(60 đơn hàng)", "(460 đơn hàng)")

        new_sec3 = build_s04_sec3(s_info, csv_list)
        pattern = re.compile(r"## 3\. Dữ liệu đầu vào.*?(?=\n## 4\.)", flags=re.DOTALL)
        assert pattern.search(txt), f"Missing Section 3 in {fname}"
        txt = pattern.sub(lambda _: new_sec3, txt, count=1)

        with open(bf, "w", encoding="utf-8", newline="\n") as f:
            f.write(txt)
        print(f"  + Updated local BTVN: {fname} (CSVs: {', '.join(csv_list)})", flush=True)

    # Upload all 15 updated S04 BTVN .md files to Google Drive BTVN folder
    btvn_folder_id = s_info["btvn_folder_id"]
    existing_items = list_folder(btvn_folder_id)
    existing_by_name = {
        it["name"]: it["id"]
        for it in existing_items
        if it.get("mimeType") != FOLDER_MIME and "name" in it
    }
    upd_cnt, up_cnt = 0, 0
    for bf in btvn_files:
        fname = os.path.basename(bf)
        if fname in existing_by_name:
            run_gdrive(["mutate", "update", existing_by_name[fname], bf])
            upd_cnt += 1
        else:
            run_gdrive(["mutate", "upload", bf, "--parent", btvn_folder_id])
            up_cnt += 1
    print(f"  + Synced S04 BTVNs to Google Drive folder {btvn_folder_id}: updated={upd_cnt}, uploaded={up_cnt}", flush=True)


def step4_sync_s04_to_lms():
    print("\n=== BƯỚC 4: ĐẨY CẬP NHẬT BTVN SESSION 04 LÊN HỆ THỐNG LMS ===", flush=True)
    outline_res = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    if not outline_res:
        raise RuntimeError("Failed to fetch LMS course outline!")
    outline = json.loads(outline_res["content"][0]["text"])
    s04_lms = next(s for s in outline["sessions"] if s.get("name", "").startswith("Session 04"))
    session_id = s04_lms["id"]
    existing_map = {hw["title"].strip(): (idx + 1, hw["id"]) for idx, hw in enumerate(s04_lms.get("homeworks", []))}

    btvn_files = sorted(glob.glob(os.path.join(BTVN_DIR, "*.md")))
    updated_cnt = 0
    for bf in btvn_files:
        fname = os.path.basename(bf)
        content = open(bf, encoding="utf-8").read()
        parsed = parse_btvn(content, fname)
        title = parsed["title"]
        if title in existing_map:
            lms_idx, hw_id = existing_map[title]
            res = call_mcp("lms_update_homework", {"homeworkId": hw_id, **parsed})
            assert res is not None, f"Failed to update {fname} ({hw_id}) on LMS!"
            updated_cnt += 1
            tag = " <--- [BÀI 9 TRÊN LMS]" if lms_idx == 9 else ""
            print(f"  + [LMS UPDATED #{lms_idx:02d}] {fname} -> homeworkId={hw_id}{tag}", flush=True)
        else:
            raise KeyError(f"Title not found in existing LMS S04 homeworks: {title}")
        time.sleep(0.25)

    print(f"\nHOÀN TẤT ĐỒNG BỘ {updated_cnt}/15 BTVN CỦA SESSION 04 LÊN LMS!", flush=True)


if __name__ == "__main__":
    r_path, d_path = step1_generate_ratings_and_dd()
    s_manifest = step2_upload_to_drive(r_path, d_path)
    step3_update_s04_btvns_and_drive(s_manifest)
    step4_sync_s04_to_lms()
