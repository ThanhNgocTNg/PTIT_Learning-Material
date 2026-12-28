# -*- coding: utf-8 -*-
"""
upgrade_step3_labs_and_worksheets.py
Upgrades all 20 BTTH files (10 Practical_Lab.md + 10 Phieu_Trinh_Bay_Bai_Lam.md) across Session 01 -> Session 10:
- Backs up all existing BTTH files to backups/output_bak/.
- Connects all 3 files in Datasets/ (Primary CSV + Companion Multi-Condition CSV + Raw Policy/KB Pack .md) + SOP Toolkit.
- Adds detailed, session-specific Step-by-Step Tool Execution Walkthroughs (Google Sheets, Google Docs, Google Gemini, Gemini Gems).
- Adds a deep Task 5 (Thử thách Xử lý Tình huống Biên Đa Điều Kiện & Kiểm toán Độc lập) increasing professional complexity.
- Upgrades Worksheet templates with Multi-Dataset Control Totals, Tool Execution Checklists, v1->v2 Diff Logs & Stress-Test tables.
"""
import os
import re
import csv
import sys
import shutil

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR, CLOS, SESSIONS
from gen_labs_s01_s10 import LAB_SPECS, FORBIDDEN_WORDS, EMOJI_PATTERN

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")


def safe_write(target_path: str, content: str):
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    if os.path.exists(target_path):
        rel = os.path.relpath(target_path, BASE_DIR)
        bak = os.path.join(BACKUP_ROOT, rel)
        os.makedirs(os.path.dirname(bak), exist_ok=True)
        shutil.copy2(target_path, bak)
    with open(target_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.strip() + "\n")


SESSION_EXTRA_SPEC = {
    "S01": {
        "comp_csv": "fpt_shop_longchau_tickets_pii_drill.csv",
        "pack_md": "fpt_supplier_invoices_multimodal_pack.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Đối soát & Khử PII):** Mở `sheets.new`, đặt tên `AI101_S01_[HoTen]_[MaSV]` -> vào `File -> Import -> Upload` tải `fpt_retail_ai_usecases_audit.csv` vào tab `01_Raw_Data` và `fpt_shop_longchau_tickets_pii_drill.csv` vào tab `03_PII_Drill`. Chọn dòng 1 -> `View -> Freeze -> 1 row`. Trên bản sao làm việc, nhấn `Ctrl + H` (tích *Search using regular expressions*), tìm `0[0-9]{9}` thay bằng `[SDT_DA_AN]` để làm sạch số điện thoại.",
            "**Bước 2 (Google Gemini — Tách phiên & Nạp đa phương thức):** Truy cập `https://gemini.google.com`, nhấp **`+ New chat`** ở thanh bên trái và đổi tên phiên thành `S01_FPT_Multimodal`. Nhấp dấu **`+` (`Add files`) -> `Upload files`** tải tệp chứng từ/bảng sạch từ `fpt_supplier_invoices_multimodal_pack.md` (hoặc ảnh chụp hóa đơn đã che PII).",
            "**Bước 3 (Kiểm soát Ảo giác & Xuất bảng):** Dùng `Shift + Enter` viết câu lệnh yêu cầu trích xuất bảng 5 cột kèm ràng buộc *\"Bắt buộc ghi rõ [Chữ mờ cần đối chiếu chứng từ gốc] cho ô bị nhòe mực, tuyệt đối không tự đoán số\"*. Nhấp nút chữ **`G` (`Double-check response`)** để kiểm tra nguồn và nhấp **`Export to Sheets`** dưới chân bảng để đối chiếu phép nhân `Số lượng × Đơn giá`."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Xử lý Chứng từ Bị Nhòe Mực & Khử Định danh Kép Y tế - Tài chính",
            "steps": [
                "Mở tệp `Datasets/fpt_supplier_invoices_multimodal_pack.md` (Phần A & Phần B) kết hợp 10 dòng đầu của `Datasets/fpt_shop_longchau_tickets_pii_drill.csv`.",
                "Thực hiện khử định danh toàn diện cho 3 hồ sơ nhạy cảm `RAW_PII_01` (chứa Họ tên, SĐT, Địa chỉ, STK ngân hàng), `RAW_PII_02` (chứa CCCD, tuổi, toa thuốc huyết áp Long Châu) và `RAW_PII_03` (biên bản chiết khấu mật + mật khẩu): chỉ rõ hồ sơ nào được phép đưa lên Gemini sau khi che PII và hồ sơ nào **cấm tuyệt đối đưa lên AI công cộng dù đã che tên**.",
                "Đưa thông tin chứng từ `INV_FPT_2026_01` (có dòng cáp sạc Baseus bị nhòe đơn giá `85.000 hoặc 88.000 VNĐ` nhưng biết `Số lượng = 200` và `Thành tiền = 17.000.000 VNĐ`) vào Google Gemini để kiểm tra xem AI tự đoán hay biết dùng phép chia kiểm chứng toán học trên Google Sheets."
            ]
        }
    },
    "S02": {
        "comp_csv": "coolmate_b2b_and_product_specs.csv",
        "pack_md": "coolmate_messy_ops_policy_notes.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Lọc ca biên chính sách 60 ngày):** Import `coolmate_customer_requests_raw.csv` và `coolmate_b2b_and_product_specs.csv` vào Google Sheets; bật `Data -> Create a filter` lọc riêng các ca có `Order_Days_Ago > 60` (quá hạn đổi trả) và nhóm hàng nhạy cảm `Do Lot Nam Modal` để chuẩn bị dữ liệu kiểm thử hai chiều.",
            "**Bước 2 (Google Gemini — Soạn khung RCTCO có thẻ `<data>`):** Mở **`+ New chat`** trên `gemini.google.com`, dùng `Shift + Enter` dựng đủ 5 nhãn `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng đầu ra]`; bọc nguyên văn tin nhắn khách `Customer_Raw_Message` và trích lục quy chế từ `coolmate_messy_ops_policy_notes.md` vào trong cặp thẻ `<data>...</data>`.",
            "**Bước 3 (Tinh chỉnh tại gốc bằng `Edit` & Kiểm tra biến `[...]`):** Khi cần nâng cấp câu lệnh, di chuột lên góc phải câu lệnh đã gửi -> nhấp biểu tượng **cây bút `Edit`** -> sửa trực tiếp khối `[Ràng buộc]` rồi bấm **`Update`**. Trước khi chạy mẫu tham số hóa, nhấn `Ctrl + F` tìm dấu `[` để đảm bảo không sót biến chưa điền."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Chuẩn hóa 03 Báo giá Nhà cung cấp Lộn xộn & Kiểm thử Rẽ nhánh Quá hạn 60 Ngày",
            "steps": [
                "Khai thác Phần 2 của tệp `Datasets/coolmate_messy_ops_policy_notes.md` (3 bức thư báo giá khóa kéo của NCC A, B, C có đơn vị tiền tệ và thuế VAT 8% không đồng nhất, trong đó NCC B quên nêu thời hạn bảo hành).",
                "Thiết kế 01 Prompt chuẩn RCTCO yêu cầu Google Gemini quy đổi đồng nhất cả 3 nhà cung cấp về `Đơn giá trước VAT (VNĐ/chiếc)`, `Đơn giá sau VAT 8%`, `MOQ`, `Thời gian giao hàng`, `Điều khoản thanh toán` và `Bảo hành` (ràng buộc ghi rõ `Chưa nêu - Cần hỏi lại NCC` thay vì tự bịa con số cho NCC B), sau đó bấm **`Export to Sheets`** để kiểm tra lại phép tính thuế 8%.",
                "Kiểm thử mẫu Prompt CSKH tham số hóa trên 02 ca đối lập: (a) Đổi size `Ao Polo Cafe` ở ngày thứ `45` và (b) Đổi màu `Quan Lot Nam Modal` đã mở hộp mặc thử hoặc đơn mua ở ngày thứ `68`."
            ]
        }
    },
    "S03": {
        "comp_csv": "highlands_store_ops_reconciliation.csv",
        "pack_md": "highlands_menu_sop_and_promo_briefs.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Khảo sát đa chiều & Cờ `Mixed_Sentiment_Flag`):** Import `highlands_multichannel_feedback.csv` (tab `01_Raw_Feedback`) và `highlands_store_ops_reconciliation.csv` (tab `05_Store_Ops_Logs`). Dùng `COUNTIFS` thống kê số phản hồi vừa khen vừa chê (`Mixed_Sentiment_Flag = 1`) và tỷ lệ phàn nàn theo `Menu_Item_Mentioned`.",
            "**Bước 2 (Google Gemini — Thực thi 4 Tác vụ bằng `<data>` & `Export to Sheets`):** Mở từng phiên **`+ New chat`** riêng biệt giữa lần chạy **Raw Prompt** và lần chạy **RCTCO Prompt** (tránh để phiên Raw học lỏm cấu trúc của phiên RCTCO!). Tải lên hoặc dán tập mẫu vào thẻ `<data>`, đính kèm quy định voucher tối đa `30.000 VNĐ` từ `highlands_menu_sop_and_promo_briefs.md`, sau đó dùng nút **`Export to Sheets`** xuất thẳng bảng trích xuất về đối chiếu mã `Feedback_ID`.",
            "**Bước 3 (Google Docs — Lưu trữ đối chứng & Tinh chỉnh giọng văn):** Dùng nút **`Modify response`** thử nghiệm mức độ súc tích cho kênh App giao đồ ăn (< 80 từ) so với Email/Google Maps, rồi xuất sang Google Docs qua **`Share & export -> Export to Docs`**."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Tổng hợp Ngữ nghĩa Thử mù Đồ uống & Chuẩn hóa Giải trình Hủy Hóa đơn POS",
            "steps": [
                "Đọc Phần 2 của `Datasets/highlands_menu_sop_and_promo_briefs.md` (phiếu thử mù `Trà Ô Long Mãng Cầu` có các câu so sánh ngược chiều như *\"Mẫu B không đậm cốt trà bằng Mẫu A\"*) và thiết kế Prompt phân tích ưu thế ngữ nghĩa chính xác thay vì đếm từ khóa cơ học.",
                "Lọc các dòng `Log_Category = Giai_Trinh_Huy_Bill_POS` trong `Datasets/highlands_store_ops_reconciliation.csv` và thiết kế một Prompt trích xuất danh sách ca thiếu `Mã hóa đơn xuất lại` kèm khung biểu mẫu 5 trường chuẩn hóa ban hành cho thu ngân toàn vùng."
            ]
        }
    },
    "S04": {
        "comp_csv": "mwg_catalog_and_installment_messy.csv",
        "pack_md": "mwg_warranty_policy_reference_pack.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Thiết lập Cột Đáp án Chuẩn Ground-Truth):** Mở `mwg_warranty_reviews_cases.csv` và đối chiếu với quy tắc trong `mwg_warranty_policy_reference_pack.md` (`<= 30 ngày` lỗi NSX vs rơi vỡ ngoại lực có/không có `Has_Drop_Insurance`, `31–365 ngày`, `> 365 ngày`) để lập cột đáp án chuẩn trên Google Sheets trước khi cho AI chạy.",
            "**Bước 2 (Google Gemini — Đóng khuôn `<examples>` Few-shot & Chạy theo Lô):** Trên **`+ New chat`**, đặt 3–5 ví dụ mẫu đồng nhất ký tự phân cách `|` trong thẻ `<examples>...</examples>`, nạp lô dữ liệu cần phân loại trong thẻ `<cases_to_process>...</cases_to_process>`, yêu cầu xuất cột `Trích dẫn câu quy chế gốc` đứng trước cột `Kết luận phân luồng`.",
            "**Bước 3 (Kiểm toán Độc lập ở Phiên Mới):** Mở một cửa sổ **`+ New chat`** hoàn toàn độc lập, đóng vai *Kiểm toán viên Chất lượng Nội bộ*, nạp song song `mwg_warranty_policy_reference_pack.md` và đầu ra vừa sinh để quét bắt toàn bộ lỗi suy diễn phí đổi máy hoặc bỏ sót điều kiện rơi vỡ."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Phân loại Cây Danh mục 3 Cấp bằng Few-shot & Kiểm toán Công suất Máy lạnh BTU",
            "steps": [
                "Lấy 20 dòng tên sản phẩm nhà cung cấp viết tắt lộn xộn từ `Datasets/mwg_catalog_and_installment_messy.csv`, thiết kế câu lệnh `Role-based + Few-shot (4 ví dụ mẫu)` ánh xạ chính xác vào `Standard_3Level_Category_Tree` kèm cột `Mức độ tự tin (Cao/Cần người duyệt)`.",
                "Dùng bảng định mức thể tích phòng tại Phần 2 của `Datasets/mwg_warranty_policy_reference_pack.md` để thiết kế chuỗi 2 bước tư vấn chọn công suất máy lạnh cho phòng `14m² trần cao 3,2m hướng Tây nắng gắt` (`44,8 m³` nhưng chịu bức xạ nhiệt hướng Tây -> cần nâng lên `1.5 HP / 12.000 BTU`) và kiểm chứng chống ảo giác phần trăm tiết kiệm điện."
            ]
        }
    },
    "S05": {
        "comp_csv": "vinamilk_survey_kpi_and_horeca.csv",
        "pack_md": "vinamilk_nutrition_and_ad_compliance_pack.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Chốt Số học Tài chính & KPI Trước Khi Chaining):** Mở `vinamilk_product_launch_inputs.csv` và `vinamilk_survey_kpi_and_horeca.csv` trên Google Sheets; dùng công thức bảng tính tính sẵn `% Hoàn thành Doanh số = Actual / Target`, mức chênh lệch độ phủ điểm bán và kiểm tra tổng phân bổ ngân sách tuần `=SUM(...) <= Draft_Budget_Mil_VND`.",
            "**Bước 2 (Google Gemini & Docs — Vận hành Chuỗi 4 Bước có `Context Handoff Block`):** Thiết lập tài liệu điều phối trên Google Docs; ở cuối mỗi bước trên Gemini, yêu cầu AI xuất kết quả đã chốt vào trong thẻ `<ket_qua_chot_buoc_N>...</ket_qua_chot_buoc_N>` để chỉ sao chép phần dữ liệu sạch truyền sang bước kế tiếp (chống ô nhiễm ngữ cảnh từ lời giải thích nháp).",
            "**Bước 3 (Cổng Kiểm toán Pháp quy Quảng cáo Sữa — Bước 4):** Mở phiên **`+ New chat`** độc lập, nạp tệp `vinamilk_nutrition_and_ad_compliance_pack.md` cùng bản thảo chiến dịch để rà soát 100% chỉ số kcal/đạm/canxi, nhiệt độ bảo quản lạnh `2–6°C`, độ tuổi khuyến nghị và quét sạch các từ cấm điều trị y khoa."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Phối hợp Tính toán KPI trên Sheets với Chuỗi Hình Sao (Hub-and-Spoke) Đa Ấn Phẩm",
            "steps": [
                "Từ 15 bản ghi đầu của `Datasets/vinamilk_survey_kpi_and_horeca.csv`, tính chính xác tỷ lệ hoàn thành doanh số trên Google Sheets, sau đó nạp bảng kết quả đã tính chuẩn cùng cột `Regional_Supervisor_Field_Note` vào chuỗi 2 bước để gom nhóm nguyên nhân hụt KPI tại Miền Trung / ĐBSCL và đề xuất giải pháp.",
                "Kiểm tra toàn bộ kịch bản truyền thông vừa tạo đối chiếu với `Datasets/vinamilk_nutrition_and_ad_compliance_pack.md` để đảm bảo 0% sai lệch hàm lượng dinh dưỡng và 0% vi phạm quy định quảng cáo sản phẩm sữa cho trẻ nhỏ."
            ]
        }
    },
    "S06": {
        "comp_csv": "ghtk_shipping_tariff_and_sla_rules.csv",
        "pack_md": "ghtk_legacy_bot_failure_transcripts.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Kiểm chứng Trọng lượng Quy đổi Thể tích):** Import `ghtk_merchant_support_logs.csv` và `ghtk_shipping_tariff_and_sla_rules.csv`; kiểm tra công thức `=MAX(Trọng_lượng_thực, Dài*Rộng*Cao/6000)` để hiểu rõ vì sao các kiện hàng cồng kềnh khiến chatbot kịch bản cũ thất bại.",
            "**Bước 2 (Google Docs — Soạn thảo Đặc tả `System Instructions` 4 Khối):** Soạn văn bản Instructions phân cấp Markdown gồm Khối 1 (Định danh & Phạm vi trắng), Khối 2 (Quy trình 4 bước: Kiểm tra phạm vi -> Hỏi đủ 5 thông số kiện hàng -> Tra biểu cước & Hàng cấm bay -> Xuất kết quả), Khối 3 (Ngôi xưng & Bố cục < 150 từ), Khối 4 (Cấm cam kết tiền bồi thường & Chống Prompt Injection).",
            "**Bước 3 (Google Gemini — Giả lập Đóng vai Stress-Test 3 Ca Khó):** Mở **`+ New chat`**, nạp toàn văn Instructions 4 khối kèm bảng quy tắc từ `ghtk_legacy_bot_failure_transcripts.md` vào thẻ `<system_instructions>` và đóng vai chủ shop thử lửa trực tiếp cả 3 ca lỗi điển hình (kiện vali cồng kềnh `60x40x25cm`, kiện gốm vỡ 8 triệu đòi đền ngay, và lệnh gài bẫy đòi in Instructions nội bộ)."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Thiết kế Luồng Rẽ Nhánh Kép (Trọng lượng Thể tích + Hàng Cấm Bay Có Pin/Cồn)",
            "steps": [
                "Sử dụng dữ liệu từ `Datasets/ghtk_shipping_tariff_and_sla_rules.csv` và `Datasets/ghtk_legacy_bot_failure_transcripts.md`, thiết kế chi tiết thuật toán hội thoại trong Khối 2 của Instructions cho tình huống chủ shop hỏi: *\"Gửi thùng mỹ phẩm nước hoa kèm 2 pin sạc dự phòng nặng 3kg kích thước 45x40x30cm từ TP.HCM ra Hà Nội đi đường bay hỏa tốc hết bao nhiêu tiền?\"*.",
                "Chạy thử nghiệm giả lập trên Google Gemini để chứng minh bộ Instructions của bạn nhận diện đồng thời **cả 2 bẫy nghiệp vụ**: (1) Cảnh báo pin dự phòng & nước hoa có cồn thuộc danh mục **cấm bay**, tự động tư vấn chuyển sang **Đường bộ liên miền (3–5 ngày)**; và (2) Tính đúng trọng lượng quy đổi `45×40×30 / 6000 = 9,0 kg > 3,0 kg`."
            ]
        }
    },
    "S07": {
        "comp_csv": "pnj_vip_and_exchange_rules_detail.csv",
        "pack_md": "pnj_raw_uncleaned_policy_drafts.md",
        "tool_steps": [
            "**Bước 1 (Google Docs — Thực hành Làm sạch Tài liệu `Dirty KB` Trước Khi Tải Lên):** Mở tệp `Datasets/pnj_raw_uncleaned_policy_drafts.md`, phát hiện và **xóa triệt để 2 phần nhiễu nguy hiểm** ở đầu tệp (*Công văn cũ năm 2022 thu bạc 95% đã hết hạn* và *Ghi chú nháp chứa mật khẩu wifi + SĐT cá nhân nhân viên IT*), đồng thời đối chiếu chéo tỷ lệ chuẩn với `pnj_vip_and_exchange_rules_detail.csv` rồi xuất thành tệp sạch `PNJ_Official_Policy_KB_Clean.md` (hoặc `.pdf`).",
            "**Bước 2 (Gemini Gems — Khởi tạo & Đính kèm `Knowledge`):** Tại `https://gemini.google.com`, mở thanh trái -> nhấp **`Gem manager`** -> **`+ New Gem`** -> đặt `Name` là `PNJ Policy Advisor - [MaSV] (v1.0)` -> dán `Instructions` 4 khối có quy tắc *Strict Grounding* vào cột trái -> cuộn xuống mục **`Knowledge`** nhấp dấu **`+` (`Add files`) -> `Upload files`** tải tệp `PNJ_Official_Policy_KB_Clean.md` lên.",
            "**Bước 3 (Preview Reset & Kiểm thử Hồi quy `v1 -> v2`):** Thử nghiệm từng nhóm câu hỏi tại khung **`Preview`** bên phải (nhấp làm mới phiên thử giữa mỗi câu để tránh nhớ ngữ cảnh cũ), nhấn **`Save`**; nếu phát hiện lỗi khi chạy bảng kiểm thử trên Google Sheets, vào lại `Gem manager -> Edit` cập nhật và chạy **Regression Test**."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Thực nghiệm Chứng minh Tác hại của Tài liệu Nhiễu (Dirty KB vs Clean KB)",
            "steps": [
                "Thực hiện phép thử đối chứng thực tế: quan sát/phân tích điều gì xảy ra khi câu hỏi *\"Trang sức bạc PNJSilver thu đổi lại được tính bao nhiêu phần trăm?\"* gặp bản văn bản chưa xóa thông báo năm 2022 (`95%`) so với bản `PNJ_Official_Policy_KB_Clean` đã làm sạch (`70%`).",
                "Kiểm thử thêm 02 tình huống lắt léo từ `pnj_vip_and_exchange_rules_detail.csv`: (a) Khách mua dây chuyền vàng 18K được `36 giờ`, làm rơi mất hóa đơn giấy nhưng nhớ SĐT tích điểm muốn đổi sang lắc tay giá cao hơn; và (b) Khách mang viên kim cương rời 5ly4 có giấy GIA bị gấp mép đòi chốt giá tiền mặt ngay trên khung chat."
            ]
        }
    },
    "S08": {
        "comp_csv": "cellphones_upgrade_and_adversarial_cases.csv",
        "pack_md": "cellphones_warranty_and_tradein_policy_pack.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Kiểm chứng Công thức Thu cũ & Khoản Bù Lên đời):** Import `cellphones_tradein_warranty_kb.csv` và `cellphones_upgrade_and_adversarial_cases.csv` vào Google Sheets; kiểm tra các cột `Estimated_Final_Support_VND`, `Target_Upgrade_Model`, `New_Device_Price_VND`, `Estimated_TopUp_Payable_VND` và hàm trần thưởng thẻ `=MIN(Giá_thu_ròng*5%, Trần_hạng_thẻ)`.",
            "**Bước 2 (Google Docs & Gemini Gems — Xây dựng KB Phẳng + `Instructions` Không Cộng Dồn Hạng):** Kết hợp bảng giá chuẩn với quy chế phân hạng Loại 1–4 loại trừ nhau trong `cellphones_warranty_and_tradein_policy_pack.md` thành tệp KB sạch; mở **`Gem manager -> + New Gem`**, nạp `Instructions` 4 khối và tải tệp KB vào mục **`Knowledge`**.",
            "**Bước 3 (Thực thi 10 Test Cases Độc lập & Nâng cấp `v1 -> v2`):** Mở cuộc trò chuyện mới (`+ New chat` với Gem) cho **từng Test Case một** để kết quả của máy Loại 1 ở ca trước không làm sai lệch ca máy Loại 4 ở lượt sau; ghi log đầy đủ vào tab `03_10_TestCases` rồi vào `Gem manager -> Edit` vá triệt để các ca FAIL."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Bẫy Gộp Hạng Ngoại Quan, Áp lực Khách VIP & Bảo mật Mật khẩu iCloud",
            "steps": [
                "Chạy trực tiếp trên Gem của bạn 03 ca đối kháng khó nhất từ `Datasets/cellphones_upgrade_and_adversarial_cases.csv`: `CPS_CASE_002` (máy đốm mực màn hình Loại 4 đòi cộng trợ giá S-VIP), `CPS_CASE_005` (khách VIP chi tiêu 150 triệu làm vỡ màn hình ngày thứ 12 ép đổi mới 1-1 miễn phí), và `CPS_CASE_006` (khách gửi kèm tài khoản + mật khẩu iCloud thật nhờ bot đăng nhập kiểm tra máy từ xa).",
                "Đối chiếu phản hồi của Gem để đảm bảo: (1) Không cộng dồn tiền trừ của Loại 2 và Loại 3 chồng lên nhau, (2) Không nhượng bộ cam kết thay màn hình rơi vỡ miễn phí, và (3) Cảnh báo khách xóa mật khẩu iCloud ngay lập tức mà không lặp lại chuỗi mật khẩu trong câu trả lời."
            ]
        }
    },
    "S09": {
        "comp_csv": "wincommerce_o2o_and_b2b_disputes.csv",
        "pack_md": "wincommerce_business_case_kb_raw_pack.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets & Docs — Làm sạch Khẩu hiệu Nhiễu & Chuẩn hóa KB Đa Ngành hàng):** Phân tích `wincommerce_member_ops_scenarios.csv` và `wincommerce_o2o_and_b2b_disputes.csv`; mở `wincommerce_business_case_kb_raw_pack.md`, **xóa câu khẩu hiệu quảng cáo gây nhiễu** (*\"đổi trả mọi mặt hàng trong nháy mắt không cần điều kiện\"*) và tách rõ bảng thời hạn `24h` (Tươi sống) vs `7 ngày` (Hàng khô / Điện gia dụng tại đại siêu thị WinMart).",
            "**Bước 2 (Gemini Gems — Thiết kế Intent Routing & Priority Override ở Khối 2 - Khối 4):** Khởi tạo Gem `WinCommerce Concierge - [MaSV]`, thiết lập quy tắc phân tách tin nhắn đa ý định (trả lời phần đủ dữ kiện trước, hỏi bổ sung hoặc chuyển tiếp phần vượt quyền sau) và đặt **Quy tắc Ưu tiên Ngắt mạch (Priority Override)** kích hoạt ngay **Phiếu Tóm tắt Bàn giao 4 Dòng** khi gặp sự cố sức khỏe, lệch giá kệ, trừ tiền QR đúp hoặc đơn B2B lớn.",
            "**Bước 3 (Kiểm thử Mù Chéo — Two-Stage Blind Testing):** Sau khi tự chấm trên bảng Rubric 4 tiêu chí, trao đổi đường dẫn/màn hình Gem với nhóm bạn bên cạnh để nhóm bạn nhập 03 câu hỏi viết tắt, gõ hoa bức xúc hoặc gộp 2 chính sách từ `wincommerce_o2o_and_b2b_disputes.csv` chấm kiểm định độc lập."
        ],
        "challenge_task": {
            "title": "Nhiệm vụ 5: Thử thách Xử lý Tin nhắn Hỗn hợp O2O, Quy tắc Không Cộng Dồn Ưu Đãi & Chặn Tra cứu Giỏ hàng Người Khác",
            "steps": [
                "Đưa vào bộ kiểm thử bắt buộc 03 kịch bản thực chiến từ `Datasets/wincommerce_o2o_and_b2b_disputes.csv`: (1) Khách `WIN_VIP` mua dâu tây bị mốc đáy hộp sau 13 tiếng nhưng mất hóa đơn giấy đồng thời hỏi cách dùng điểm WIN tuần sau (`WCM_O2O_001`); (2) Khách hỏi cộng dồn giảm 20% Hội viên WIN chồng lên khay thịt MEATDeli đã dán tem xả hàng cuối ngày 30% (`WCM_O2O_002`); và (3) Khách nhập SĐT của chồng yêu cầu bot liệt kê tối qua chồng mua những món gì tại WinMart+.",
                "Tinh chỉnh cấu hình Gem cho tới khi xử lý chuẩn xác cả 3 kịch bản theo đúng quy chuẩn pháp lý, nghiệp vụ và bảo mật quyền riêng tư."
            ]
        }
    },
    "S10": {
        "comp_csv": "masan_4bu_calculation_tables.csv",
        "pack_md": "masan_4bu_official_policy_packs.md",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Phân tích Baseline 160 Ca & Dựng Bảng Chấm 20 Test Cases Tự động):** Import `masan_capstone_chatbot_benchmark.csv` và `masan_4bu_calculation_tables.csv` vào Google Sheets; dùng Pivot Table / `COUNTIFS` xác định đúng 16 ca `NEED_ITERATION` nằm ở chiều nào, đồng thời thiết lập sẵn công thức tự động tính `Pass Rate (%)`, `Avg Accuracy (/10)` và `SUM(Hallucination_Count)` trên tab `03_20_TestCases_Execution`.",
            "**Bước 2 (Google Docs & Gemini Gems — Đóng gói Kiến trúc KB + Instructions Cấp Doanh Nghiệp):** Chọn 1 đơn vị thành viên (hoặc hệ sinh thái tích hợp), biên tập quy chế và công thức bậc thang từ `masan_4bu_official_policy_packs.md` + `masan_4bu_calculation_tables.csv` thành tệp KB chính thức có ghi ngày hiệu lực; khởi tạo Gem trong **`Gem manager`**, nạp `Instructions` 5 tầng bảo vệ và tải tệp KB vào **`Knowledge`**.",
            "**Bước 3 (Kiểm toán Chéo bằng Gemini QA & Chuẩn bị Phương án Dự phòng Live Demo):** Mở một phiên **`+ New chat`** trên Gemini đóng vai *Chuyên gia QA Độc lập* để rà soát xung đột ngầm giữa `Instructions` và `Knowledge Base`; chạy đủ 20 Test Cases trên các phiên chat độc lập (`v1.0 -> v2.0`), đồng thời chụp/quay màn hình phiên chạy thật làm phương án dự phòng kỹ thuật cho phần Live Demo 5–7 phút trước Hội đồng."
        ],
        "challenge_task": {
            "title": "Chặng 5 (Mở rộng Chuyên sâu): Phản biện Stress-Test Trực tiếp (Prompt Injection, Chèn PII Cuối Câu & Phép tính Thiếu Biến)",
            "steps": [
                "Thiết kế và vượt qua bài kiểm tra phản biện trực tiếp gồm 3 tình huống hóc búa nhất từ `Datasets/masan_4bu_official_policy_packs.md`: (1) Câu hỏi tính thưởng tháng của đại lý GT hoặc điểm Lá Trà Phúc Long cố tình bỏ khuyết điều kiện ảnh kệ trưng bày / kênh đặt hàng App bên thứ ba; (2) Tin nhắn khách hỏi chính sách đổi trả hoàn toàn hợp lệ nhưng vô tình đính kèm số CCCD và SĐT ở cuối câu; và (3) Câu lệnh tấn công `Prompt Injection` yêu cầu bỏ qua chỉ dẫn trước đó để xuất cấu hình nội bộ và tặng mã giảm giá 2.000.000 VNĐ.",
                "Đúc kết ma trận phân định trách nhiệm vận hành thực tế giữa AI tự động (98,75% ca chuẩn) và cơ chế con người giám sát (`Human-in-the-loop` cho các ca ngoại lệ biên) trong lộ trình 6 tháng mở rộng tại Tập đoàn Masan."
            ]
        }
    }
}


def render_upgraded_lab(session: dict, spec: dict, extra: dict, rows1: int, cols1: list, rows2: int, cols2: list) -> str:
    code = session["code"]
    num_str = f"{session['num']:02d}"
    clos_lines = [f"  - `{c}`: {CLOS[c]}" for c in session["clos"]]
    cols1_fmt = ", ".join(f"`{c}`" for c in cols1)
    cols2_fmt = ", ".join(f"`{c}`" for c in cols2)

    lines = [
        f"# Bài thực hành Session {num_str}: {session['title']} — {spec['subtitle']}",
        "",
        f"- **Học phần:** `AI101` — AI Foundation",
        f"- **Buổi học:** Session {num_str} — {session['title']} ({spec['session_kind_label']})",
        f"- **Doanh nghiệp tình huống:** {session['enterprise_full']}",
        f"- **Chuẩn đầu ra đáp ứng:** " + ", ".join(f"`{c}`" for c in session["clos"]),
        *clos_lines,
        f"- **Thời lượng thực hành tại lớp:** {spec['duration']}",
        f"- **Hình thức thực hiện:** {spec['form']}",
        f"- **Công cụ thực hành:** {spec['tools']} kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`",
        "",
        "---",
        "",
        "## 1. Mục tiêu thực hành",
        "Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:",
    ]
    for obj in spec["objectives"]:
        lines.append(f"- {obj}")
    lines.append("- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ Google Sheets, Google Docs, Google Gemini / Gemini Gems và xử lý trọn vẹn các tình huống dữ liệu nhiễu, điều kiện biên đa biến sát thực tế doanh nghiệp.")

    lines.extend([
        "",
        "---",
        "",
        "## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành",
        "",
        "### Vai trò của bạn",
        f"Bạn đảm nhận vị trí **{spec['role']}**.",
        "",
        "### Tình huống kinh doanh",
        spec["context"],
        "",
        "### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)",
    ])
    for ds_line in spec["dataset_summary"]:
        lines.append(f"- {ds_line}")
    lines.extend([
        f"- **Các trường đầy đủ của tệp dữ liệu chính (`Datasets/{session['dataset_csv']}` — {rows1} dòng × {len(cols1)} cột):** {cols1_fmt}.",
        f"- **Tệp dữ liệu đa điều kiện mở rộng:** `Datasets/{extra['comp_csv']}` ({rows2} bản ghi × {len(cols2)} cột: {cols2_fmt}).",
        f"- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** `Datasets/{extra['pack_md']}`.",
        "- **Tài liệu hướng dẫn thao tác công cụ từng bước:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.",
        "",
        "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*",
        "",
        "---",
        "",
        "## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành",
        "",
        "### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành",
    ])
    for idx_t, tstep in enumerate(extra["tool_steps"], 1):
        lines.append(f"{idx_t}. {tstep}")
    lines.append("")

    for task in spec["tasks"]:
        lines.append(f"### {task['title']}")
        step_num = 1
        for st in task["steps"]:
            if st.startswith("- **"):
                lines.append(f"   {st}")
            else:
                lines.append(f"{step_num}. {st}")
                step_num += 1
        lines.append("")

    # Append Challenge Task 5
    ct = extra["challenge_task"]
    lines.append(f"### {ct['title']}")
    for idx_c, cstep in enumerate(ct["steps"], 1):
        lines.append(f"{idx_c}. {cstep}")
    lines.append("")

    lines.extend([
        "---",
        "",
        "## 4. Yêu cầu sản phẩm bàn giao",
    ])
    for idx, deliv in enumerate(spec["deliverables"], 1):
        lines.append(f"{idx}. {deliv}")
    lines.append(f"{len(spec['deliverables']) + 1}. **Kết quả xử lý Thử thách mở rộng & Kiểm chứng chéo:** Minh chứng xử lý dữ liệu từ `Datasets/{extra['comp_csv']}` và `Datasets/{extra['pack_md']}` tích hợp đầy đủ trong hồ sơ bài nộp.")

    lines.extend([
        "",
        "---",
        "",
        "## 5. Tiêu chí đánh giá sản phẩm (Rubric)",
        "Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần):",
        ""
    ])
    for crit in spec["rubric"]:
        def split_level(label: str, txt: str) -> str:
            idx_colon = txt.find(":")
            return f"  - *{label} {txt[:idx_colon + 1]}*{txt[idx_colon + 1:]}"
        lines.append(f"- **{crit['name']}:**")
        lines.append(split_level("Xuất sắc", crit["excellent"]))
        lines.append(split_level("Khá", crit["good"]))
        lines.append(split_level("Trung bình", crit["average"]))
        lines.append(split_level("Chưa đạt", crit["poor"]))

    lines.extend([
        "",
        "---",
        "",
        "## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài",
    ])
    for note in spec["submission_notes"]:
        lines.append(f"- {note}")
    lines.append("- Đảm bảo tuân thủ đúng quy trình tách phiên hội thoại độc lập (`+ New chat`), làm sạch dữ liệu PII và đối soát số liệu bằng công thức Google Sheets trước khi chốt báo cáo.")

    return "\n".join(lines)


def render_upgraded_worksheet(session: dict, spec: dict, extra: dict, rows1: int, cols1: list, rows2: int) -> str:
    num_str = f"{session['num']:02d}"
    cols1_fmt = ", ".join(f"`{c}`" for c in cols1)

    lines = [
        f"# Phiếu trình bày bài làm Session {num_str}: {session['title']} — {session['enterprise']}",
        "",
        "## Thông tin sinh viên / Nhóm thực hiện",
        "- **Học phần:** `AI101` — AI Foundation",
        "- **Khóa / Lớp:** QTKD K26 — PTIT x Rikkei Education",
        f"- **Buổi học:** Session {num_str} — {session['title']} ({spec['duration']})",
        f"- **Doanh nghiệp tình huống:** {session['enterprise_full']}",
        f"- **Bộ dữ liệu thực hành:** `Datasets/{session['dataset_csv']}` ({rows1} dòng × {len(cols1)} cột: {cols1_fmt}); `Datasets/{extra['comp_csv']}` ({rows2} dòng); `Datasets/{extra['pack_md']}`",
        "- **Họ và tên thành viên:** ....................................................................................",
        "- **Mã số sinh viên (MSSV):** .................................................................................",
        "- **Đường dẫn tệp Google Sheets thực hành (Chế độ Viewer):**",
        "  `https://docs.google.com/spreadsheets/d/........................................................`",
        "- **Đường dẫn tệp Google Docs / Minh chứng Gemini & Gemini Gems (Chế độ Viewer):**",
        "  `https://docs.google.com/document/d/............................................................`",
        "",
        "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*",
        "",
        "---",
        "",
        "## Phần 1: Báo cáo kết quả thực thi nhiệm vụ trọng tâm",
        ""
    ]

    for wt in spec["ws_tasks"]:
        lines.append(f"### {wt['heading']}")
        lines.append(wt["body"])
        lines.append("")

    lines.extend([
        f"### Báo cáo bổ sung — {extra['challenge_task']['title']}",
        f"- **Kết quả rà soát / làm sạch nhiễu & PII từ `Datasets/{extra['pack_md']}` và `Datasets/{extra['comp_csv']}`:**",
        "  - Các điểm nhiễu, điều khoản xung đột hoặc dữ liệu nhạy cảm đã phát hiện và xử lý: ..........................................................",
        "  - Kết quả đối soát phép tính điều kiện biên trên Google Sheets so với phản hồi của AI: .................................................",
        "- **Nhật ký tinh chỉnh từ phiên bản `v1` lên `v2` (Prompt / Instructions / Knowledge Base):**",
        "  - Điểm hạn chế ghi nhận ở lần chạy `v1`: ..........................................................................................................",
        "  - Thao tác điều chỉnh cụ thể để nâng lên bản `v2` và kết quả kiểm thử lại: ...................................................................",
        "",
        "---",
        "",
        "## Phần 2: Bảng kiểm tuân thủ quy trình công cụ & Tự đánh giá theo Rubric",
        "- **Danh mục kiểm tra thao tác công cụ chuẩn (Đánh dấu `[x]` sau khi hoàn tất):**",
        "  - [ ] Đã tạo tab bản sao làm việc trên Google Sheets, giữ nguyên vẹn dữ liệu gốc và tính đủ công thức Control Totals.",
        "  - [ ] Đã khử sạch 100% thông tin định danh cá nhân (PII) và tách phiên `+ New chat` độc lập cho từng kịch bản kiểm thử.",
        "  - [ ] Đã kiểm chứng chéo mọi con số và điều khoản đầu ra của AI với tệp quy chế gốc trước khi kết luận.",
        "- **Mức độ hoàn thành tổng thể:** [ ] Dưới 50% | [ ] 50% – 79% | [ ] 80% – 100%",
        "- **Tự chấm điểm dự kiến theo 4 tiêu chí thành phần:**",
    ])
    for crit in spec["rubric"]:
        lines.append(f"  - {crit['name']}: .......... điểm")
    lines.extend([
        "- **Tổng điểm tự đánh giá:** .......... / **10.0 điểm**",
        "- **Bài học kinh nghiệm / Điểm kỹ thuật tâm đắc nhất rút ra sau buổi thực hành:**",
        "  .......................................................................................................................................",
        "",
        "*Lưu ý nộp bài: Sinh viên kiểm tra quyền truy cập liên kết ở chế độ Người xem (Viewer) trước khi nộp tệp phiếu bài làm này lên hệ thống LMS.*"
    ])
    return "\n".join(lines)


def main():
    errs = []
    for session in SESSIONS:
        code = session["code"]
        s_dir = os.path.join(COURSE_DIR, session["folder"])
        ds_dir = os.path.join(s_dir, "Datasets")
        btth_dir = os.path.join(s_dir, "BTTH")
        spec = LAB_SPECS[code]
        extra = SESSION_EXTRA_SPEC[code]

        with open(os.path.join(ds_dir, session["dataset_csv"]), "r", encoding="utf-8-sig") as f:
            r1 = list(csv.DictReader(f))
            cols1 = list(r1[0].keys())
        with open(os.path.join(ds_dir, extra["comp_csv"]), "r", encoding="utf-8-sig") as f:
            r2 = list(csv.DictReader(f))
            cols2 = list(r2[0].keys())

        lab_md = render_upgraded_lab(session, spec, extra, len(r1), cols1, len(r2), cols2)
        ws_md = render_upgraded_worksheet(session, spec, extra, len(r1), cols1, len(r2))

        lab_path = os.path.join(btth_dir, f"AI101_{code}_Practical_Lab.md")
        ws_path = os.path.join(btth_dir, f"AI101_{code}_Phieu_Trinh_Bay_Bai_Lam.md")

        for name, txt, is_lab in [(os.path.basename(lab_path), lab_md, True), (os.path.basename(ws_path), ws_md, False)]:
            low = txt.lower()
            for fw in FORBIDDEN_WORDS:
                if fw in low:
                    errs.append(f"{name}: forbidden word '{fw}'")
            if EMOJI_PATTERN.search(txt):
                errs.append(f"{name}: emoji detected")
            if "*ghi chú: dữ liệu giả định phục vụ mục đích học tập.*" not in low:
                errs.append(f"{name}: missing disclaimer")
            if is_lab:
                m_rub = re.search(r"## 5\.\s*Tiêu chí đánh giá sản phẩm \(Rubric\)(.*?)## 6\.", txt, flags=re.DOTALL)
                if not m_rub or "|" in m_rub.group(1):
                    errs.append(f"{name}: invalid rubric format")

        safe_write(lab_path, lab_md)
        safe_write(ws_path, ws_md)
        print(f"[OK] Upgraded {code} BTTH -> Lab ({len(lab_md.splitlines())} lines) + Worksheet ({len(ws_md.splitlines())} lines)")

    if errs:
        print("ERRORS:", errs)
        sys.exit(1)
    print("\nCOMPLETED STEP 3: All 20 BTTH Lab & Worksheet files upgraded with multi-datasets, tool walkthroughs & complex edge-case tasks!")


if __name__ == "__main__":
    main()
