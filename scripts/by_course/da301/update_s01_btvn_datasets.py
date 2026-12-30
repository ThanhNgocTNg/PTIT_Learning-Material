# -*- coding: utf-8 -*-
"""
Script update Section 3 (Dữ liệu đầu vào) cho 15 file BTVN của Session 01 môn DA301.
Bổ sung bảng dữ liệu mẫu, schema tham chiếu và Control Totals đối soát chuẩn xác.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import glob
import re

BT1_SECTION_3 = """## 3. Dữ liệu đầu vào
- **Thư mục dữ liệu:** `datasets/` thuộc thư mục phiên học `Session 01 - Thiết kế hệ thống Agentic Data Analytics`.
- **Tệp dữ liệu sử dụng:**
  - `mwg_retail_transactions.csv` (150 bản ghi giao dịch bán lẻ chi tiết theo đơn hàng trong tuần).
  - `mwg_store_master.csv` (40 chi nhánh cửa hàng Thế Giới Di Động với đầy đủ thông tin vùng miền, mô hình điểm bán).
- **Tài liệu từ điển & đặc tả quy tắc:** Sinh viên đối chiếu kiểu dữ liệu, quan hệ khóa ngoại và ràng buộc toàn vẹn tại tệp `datasets/DATA_DICTIONARY.md`.

#### Bảng 3.1: Trích xuất mẫu dữ liệu giao dịch bán lẻ (`mwg_retail_transactions.csv`)
| transaction_id | store_id | transaction_date | category | channel | units_sold | net_revenue_vnd | cogs_vnd | gross_margin_pct |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| TX_1001 | ST_001 | 2024-10-14 | Dien thoai | Online_Web | 1 | 18,680,000 | 16,700,000 | 10.60% |
| TX_1002 | ST_002 | 2024-10-15 | Laptop | POS_Store | 1 | 14,530,000 | 12,490,000 | 14.04% |
| TX_1003 | ST_003 | 2024-10-16 | Dien thoai | POS_Store | 1 | 29,380,000 | 26,330,000 | 10.38% |
| TX_1004 | ST_004 | 2024-10-17 | Phu kien | App_Mobile | 4 | 1,920,000 | 1,350,000 | 29.69% |
| TX_1005 | ST_005 | 2024-10-18 | Dien thoai | App_Mobile | 1 | 15,110,000 | 13,490,000 | 10.72% |

#### Bảng 3.2: Trích xuất mẫu danh mục cửa hàng (`mwg_store_master.csv`)
| store_id | store_name | region | province | store_format | store_size_m2 | open_year |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| ST_001 | MWG Chi nhanh 1 | Mien Trung | Da Nang | The Gioi Di Dong | 150 | 2018 |
| ST_002 | MWG Chi nhanh 2 | Mien Nam | Binh Duong | Dien May Xanh | 250 | 2019 |
| ST_003 | MWG Chi nhanh 3 | Tay Nguyen | Lam Dong | TopZone | 350 | 2020 |
| ST_004 | MWG Chi nhanh 4 | Mien Tay | Tien Giang | Superstore | 500 | 2021 |

#### Bảng tổng hợp đối soát dữ liệu chuẩn (Control Totals):
- **Tổng số giao dịch:** 150 đơn hàng (gồm 5 ngành hàng: Điện thoại, Laptop, Phụ kiện, Điện gia dụng, Đồng hồ).
- **Tổng doanh thu thuần:** 2,194,790,000 VNĐ.
- **Tổng giá vốn hàng bán (COGS):** 1,896,070,000 VNĐ.
- **Tổng lợi nhuận gộp:** 298,720,000 VNĐ.
- **Tỷ suất biên lợi nhuận gộp toàn chuỗi:** 13.61%.
- **Cảnh báo đỏ (Red Alert):** Các chi nhánh `ST_001`, `ST_006`, `ST_011`, `ST_016` có biên lợi nhuận gộp dưới 12.0% (thấp hơn ngưỡng tiêu chuẩn ngành 18.0%), cần Agent phân tích nguyên nhân gốc rễ.

*Quy tắc bắt buộc: Toàn bộ chỉ số định lượng phải được tính toán trực tiếp thông qua Python Sandbox trong Google Antigravity, tuyệt đối không tự suy diễn nhẩm.*
"""

BT2_BT3_SECTION_3 = """## 3. Dữ liệu đầu vào
- **Thư mục dữ liệu:** `datasets/` thuộc thư mục phiên học `Session 01 - Thiết kế hệ thống Agentic Data Analytics`.
- **Tệp dữ liệu sử dụng:** `mwg_manual_reporting_workflow.csv` (40 bản ghi hiệu suất vận hành chi nhánh Thế Giới Di Động).
- **Các trường dữ liệu chính:** `store_id, store_name, region, category, target_revenue_mil, actual_revenue_mil, units_sold, stockout_rate_pct`.
- **Tài liệu từ điển & đặc tả quy tắc:** Đối chiếu kiểu dữ liệu, đơn vị tính và miền giá trị tại `datasets/DATA_DICTIONARY.md`.

#### Bảng 3.1: Trích xuất mẫu dữ liệu hiệu suất vận hành chi nhánh (`mwg_manual_reporting_workflow.csv`)
| store_id | store_name | region | category | target_revenue_mil | actual_revenue_mil | units_sold | stockout_rate_pct |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| ST_001 | MWG Chi nhanh 1 | Mien Trung | Laptop | 535.0 | 476.0 | 95 | 3.7% |
| ST_002 | MWG Chi nhanh 2 | Mien Nam | Phu kien | 570.0 | 530.0 | 106 | 4.9% |
| ST_003 | MWG Chi nhanh 3 | Tay Nguyen | Dien gia dung | 605.0 | 586.0 | 117 | 6.1% |
| ST_004 | MWG Chi nhanh 4 | Mien Tay | Dong ho | 640.0 | 646.0 | 129 | 7.3% |
| ST_005 | MWG Chi nhanh 5 | Mien Bac | Dien thoai | 675.0 | 708.0 | 141 | 8.5% |
| ST_006 | MWG Chi nhanh 6 | Mien Trung | Laptop | 710.0 | 660.0 | 132 | 9.7% |
| ST_007 | MWG Chi nhanh 7 | Mien Nam | Phu kien | 745.0 | 714.0 | 143 | 10.9% |
| ST_008 | MWG Chi nhanh 8 | Tay Nguyen | Dien gia dung | 780.0 | 770.0 | 154 | 12.1% |

#### Bảng tổng hợp đối soát dữ liệu chuẩn (Control Totals):
- **Quy mô khảo sát:** 40 cửa hàng đại diện phân bổ đều tại 5 vùng miền kinh doanh (8 cửa hàng mỗi vùng).
- **Tổng chỉ tiêu doanh thu kế hoạch (Target):** 34,300.0 triệu VNĐ.
- **Tổng doanh thu thực tế đạt được (Actual):** 33,252.0 triệu VNĐ.
- **Chênh lệch doanh thu toàn chuỗi (Actual - Target):** -1,048.0 triệu VNĐ (Hụt kế hoạch 3.06%, tỷ lệ hoàn thành đạt 96.94%).
- **Tổng sản lượng sản phẩm bán ra:** 6,636 sản phẩm.
- **Tỷ lệ đứt hàng bình quân toàn chuỗi:** 7.12% (Dao động từ 3.7% đến 12.1% tại các chi nhánh).
- **Tỷ lệ hoàn thành kế hoạch theo vùng:**
  - Miền Bắc (8 cửa hàng): Target 7,100.0 mil | Actual 6,969.0 mil | Đạt 98.15%
  - Tây Nguyên (8 cửa hàng): Target 6,540.0 mil | Actual 6,404.0 mil | Đạt 97.92%
  - Miền Tây (8 cửa hàng): Target 6,820.0 mil | Actual 6,671.0 mil | Đạt 97.82%
  - Miền Nam (8 cửa hàng): Target 7,060.0 mil | Actual 6,777.0 mil | Đạt 95.99%
  - Miền Trung (8 cửa hàng): Target 6,780.0 mil | Actual 6,431.0 mil | Đạt 94.85% (Khu vực có tỷ lệ hụt chỉ tiêu cao nhất: -349.0 triệu VNĐ).

*Quy tắc bắt buộc: Toàn bộ phép tính tổng, trung bình, tỷ lệ hoàn thành kế hoạch và tỷ lệ hụt chỉ tiêu phải được thực thi thông qua Python Sandbox trong Google Antigravity, tuyệt đối không tự suy diễn nhẩm.*
"""

def main():
    base_dir = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 01 - Thiết kế hệ thống Agentic Data Analytics/BTVN")
    files = sorted(glob.glob(os.path.join(base_dir, "*.md")))
    print(f"Bắt đầu xử lý {len(files)} tệp BTVN tại Session 01...")

    pattern = re.compile(r"(## 3\. Dữ liệu đầu vào.*?)(?=\n## 4\. )", re.DOTALL)
    
    updated_count = 0
    for fpath in files:
        fname = os.path.basename(fpath)
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()

        if not pattern.search(content):
            print(f"  [ERROR] Không tìm thấy pattern Section 3 trong {fname}")
            continue

        if "_BT1.md" in fname:
            new_content = pattern.sub(BT1_SECTION_3, content, count=1)
        else:
            new_content = pattern.sub(BT2_BT3_SECTION_3, content, count=1)

        with open(fpath, "w", encoding="utf-8", newline="\n") as f:
            f.write(new_content)

        updated_count += 1
        print(f"  [OK] Đã cập nhật thành công: {fname}")

    print(f"\n=> Tổng cộng đã cập nhật thành công {updated_count}/{len(files)} tệp BTVN Session 01.")

if __name__ == "__main__":
    main()
