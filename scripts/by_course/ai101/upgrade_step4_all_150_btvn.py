# -*- coding: utf-8 -*-
"""
upgrade_step4_all_150_btvn.py
================================================================================
Upgrades ALL 150 BTVN exercises across Session 01 -> Session 10 of AI101:
1. Backs up all 150 existing BTVN .md files to backups/output_bak/.
2. Preserves 100% of the 150 unique H1 titles, 7 mandatory LMS sections, <= 60 min limit,
   and 100% Hierarchical Bullet-List Rubric (ZERO Markdown tables in Section 7!).
3. Enriches Section 4 (Dữ liệu / Thông tin đầu vào) with:
   - Explicit linkage & slice instructions for the Session's 3-file Practice Dataset Suite
     (Primary CSV + Companion Multi-Condition CSV + Raw Policy/KB Pack .md + DATA_DICTIONARY.md)
     so every exercise that needs practice data has concrete, multi-row datasets to work on!
   - A Session & Level-tailored "Dữ kiện mở rộng & Bẫy nghiệp vụ biên cần xử lý" block
     (PII redaction traps, conflicting outdated rules, boundary calculations, mixed intents).
4. Enriches Section 5 (Nhiệm vụ thực hành) with:
   - Upgraded multi-layered professional tasks + a new deep verification/refinement task
     scaled by Bloom level (M1 -> M5) for genuine skill mastery & exam readiness.
   - A dedicated "### Hướng dẫn thao tác công cụ chi tiết từng bước" subsection tailored to
     the exact tool workflow of that exercise (Google Sheets, Google Docs, Google Gemini
     Multimodal/RCTCO/Few-shot/Chaining/Self-Audit, or Gemini Gems Manager + Knowledge + Preview).
5. Enriches Section 6 (Yêu cầu sản phẩm đầu ra) & Section 7 (Rubric 10.0 điểm Bullet List)
   with rigorous professional deliverables (650-850 words for M1-M2; 850-1,200 words for M3-M5).
================================================================================
"""
import os
import re
import sys
import shutil
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR, CLOS, SESSIONS
import gen_btvn_s01_s05 as b1_4
import btvn_data_s05 as b5
import gen_btvn_s06_s10 as b6_9
import btvn_data_s10 as b10

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc"
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "]+",
    flags=re.UNICODE,
)

LEVEL_META = {
    "M1": ("Mức 1: Vận dụng cơ bản (VDCB) - EASY", 45, "600 - 800 từ"),
    "M2": ("Mức 2: Phân tích (PT) - MEDIUM", 45, "650 - 850 từ"),
    "M3": ("Mức 3: Vận dụng nâng cao (VDNC) - FAIR", 60, "800 - 1.050 từ"),
    "M4": ("Mức 4: Sáng tạo (ST) - GOOD", 60, "900 - 1.150 từ"),
    "M5": ("Mức 5: Thiết kế (TK) - EXCELLENT", 60, "950 - 1.250 từ"),
}

SESSION_BY_CODE = {s["code"]: s for s in SESSIONS}

SESSION_DATASET_PACK = {
    "S01": {
        "csv1": ("fpt_retail_ai_usecases_audit.csv", 120),
        "csv2": ("fpt_shop_longchau_tickets_pii_drill.csv", 60),
        "md3": "fpt_supplier_invoices_multimodal_pack.md",
        "edge_trap": (
            "Khi đối chiếu dữ liệu mở rộng trong `Datasets/fpt_shop_longchau_tickets_pii_drill.csv` và `Datasets/fpt_supplier_invoices_multimodal_pack.md`, "
            "lưu ý xử lý thêm tình huống biên: (a) Bản ghi chứa đồng thời thông tin bệnh lý/toa thuốc huyết áp kèm số CCCD hoặc số tài khoản ngân hàng hoàn tiền bảo hành "
            "(bắt buộc khử định danh triệt để và phân quyền Con người quyết định 100%); (b) Chứng từ giao hàng có ô đơn giá in nhòe mực cần kiểm chứng chéo bằng phép tính `Thành tiền / Số lượng` trên Google Sheets thay vì để LLM tự đoán số."
        ),
    },
    "S02": {
        "csv1": ("coolmate_customer_requests_raw.csv", 120),
        "csv2": ("coolmate_b2b_and_product_specs.csv", 60),
        "md3": "coolmate_messy_ops_policy_notes.md",
        "edge_trap": (
            "Khi khai thác thêm `Datasets/coolmate_b2b_and_product_specs.csv` và `Datasets/coolmate_messy_ops_policy_notes.md`, "
            "cần kiểm soát chặt hai ranh giới nghiệp vụ dễ sai lệch: (a) Sự khác biệt giữa đơn hàng trong hạn `<= 60 ngày` với đơn quá hạn `68 - 75 ngày` (từ chối lịch sự, cấm tự hứa mã giảm giá ảo) "
            "và điều kiện vệ sinh riêng của nhóm `Quần Lót Nam Modal` (chỉ đổi size khi chưa giặt/chưa mặc thử, trừ lỗi đường may); (b) Chuẩn hóa đơn vị trước/sau thuế VAT 8% và ghi nhận `[Chưa nêu]` cho thông số khuyết."
        ),
    },
    "S03": {
        "csv1": ("highlands_multichannel_feedback.csv", 150),
        "csv2": ("highlands_store_ops_reconciliation.csv", 75),
        "md3": "highlands_menu_sop_and_promo_briefs.md",
        "edge_trap": (
            "Khi kết hợp tập dữ liệu thực hành `Datasets/highlands_multichannel_feedback.csv`, `Datasets/highlands_store_ops_reconciliation.csv` và quy chuẩn trong `Datasets/highlands_menu_sop_and_promo_briefs.md`, "
            "cần chú trọng xử lý: (a) Các bình luận đa sắc thái (`Mixed_Sentiment_Flag = 1`, vừa khen hương vị `Trà Sen Vàng` ngon vừa phàn nàn chờ lấy nước ca trưa quá 15 phút); "
            "(b) Giới hạn thẩm quyền đền bù đơn giao hàng App (chỉ hướng dẫn quy trình hoàn món lỗi trên ứng dụng hoặc mã ưu đãi tối đa `30.000 VNĐ` hạn 14 ngày, tuyệt đối không hứa hoàn tiền mặt vượt quy chế)."
        ),
    },
    "S04": {
        "csv1": ("mwg_warranty_reviews_cases.csv", 140),
        "csv2": ("mwg_catalog_and_installment_messy.csv", 80),
        "md3": "mwg_warranty_policy_reference_pack.md",
        "edge_trap": (
            "Khi đối chiếu với `Datasets/mwg_warranty_policy_reference_pack.md` và `Datasets/mwg_catalog_and_installment_messy.csv`, "
            "bài làm cần vượt qua bẫy điều kiện kép: (a) Các ca sát mốc thời gian (`29 ngày` so với `31 ngày` hoặc `380 ngày`) kết hợp nguyên nhân hư hỏng ngoại lực (rơi nứt, vào nước khi `Has_Drop_Insurance = Khong_Mua_Kem` thì dù dưới 30 ngày vẫn không được đổi mới 1-1 miễn phí); "
            "(b) Bắt buộc yêu cầu AI trích dẫn câu quy định gốc trước khi kết luận để triệt tiêu 100% hiện tượng tự bịa mức phí thu đổi phụ kiện."
        ),
    },
    "S05": {
        "csv1": ("vinamilk_product_launch_inputs.csv", 150),
        "csv2": ("vinamilk_survey_kpi_and_horeca.csv", 90),
        "md3": "vinamilk_nutrition_and_ad_compliance_pack.md",
        "edge_trap": (
            "Khi vận hành chuỗi câu lệnh cùng dữ liệu `Datasets/vinamilk_survey_kpi_and_horeca.csv` và hồ sơ gốc `Datasets/vinamilk_nutrition_and_ad_compliance_pack.md`, "
            "cần thiết lập chốt kiểm soát cho 3 rủi ro lan truyền sai số: (a) Mọi phép tính tổng ngân sách (`<= Draft_Budget_Mil_VND`), tỷ lệ `% hoàn thành KPI` hoặc giá vốn ly nước Horeca phải được khóa chuẩn trên Google Sheets trước; "
            "(b) Giữ nguyên thông số công bố (kcal, đạm, canxi, nhiệt độ lạnh `2–6°C`), độ tuổi khuyến nghị và lọc sạch các từ ngữ khẳng định điều trị y khoa trái luật quảng cáo thực phẩm."
        ),
    },
    "S06": {
        "csv1": ("ghtk_merchant_support_logs.csv", 140),
        "csv2": ("ghtk_shipping_tariff_and_sla_rules.csv", 60),
        "md3": "ghtk_legacy_bot_failure_transcripts.md",
        "edge_trap": (
            "Khi tra cứu thêm `Datasets/ghtk_shipping_tariff_and_sla_rules.csv` và phân tích ca lỗi trong `Datasets/ghtk_legacy_bot_failure_transcripts.md`, "
            "cần xử lý chặt các điều kiện giao vận đa biến: (a) So sánh `Trọng lượng thực (kg)` với `Trọng lượng quy đổi thể tích = Dài × Rộng × Cao / 6000` để lấy mức lớn hơn tính cước; "
            "(b) Chặn các mặt hàng chứa pin dự phòng / chất lỏng có cồn trên tuyến Đường bay liên miền để điều hướng sang Đường bộ, đồng thời cấm Chatbot tự cam kết tiền đền bù hàng vỡ khi chưa qua chuyên viên thẩm định khai giá."
        ),
    },
    "S07": {
        "csv1": ("pnj_policy_kb_and_testcases.csv", 130),
        "csv2": ("pnj_vip_and_exchange_rules_detail.csv", 60),
        "md3": "pnj_raw_uncleaned_policy_drafts.md",
        "edge_trap": (
            "Khi chuẩn bị tài liệu nguồn từ `Datasets/pnj_raw_uncleaned_policy_drafts.md` và `Datasets/pnj_vip_and_exchange_rules_detail.csv` để đưa lên Gemini Gems, "
            "sinh viên cần lưu ý bẫy dữ liệu bẩn thực tế: (a) Loại bỏ thông báo khuyến mãi cũ năm 2022 đã hết hạn (thu bạc 95% xung đột với mức chuẩn 70% hiện hành) và xóa ghi chú nháp chứa mật khẩu wifi/SĐT cá nhân nội bộ; "
            "(b) Xử lý chuẩn xác ca biên khách mất hóa đơn giấy (hướng dẫn tra cứu hóa đơn điện tử qua SĐT thành viên trên CRM) và ca ngoài thẩm quyền tự chốt giá (kim cương rời kiểm định GIA hoặc câu hỏi dự báo giá vàng tuần tới)."
        ),
    },
    "S08": {
        "csv1": ("cellphones_tradein_warranty_kb.csv", 150),
        "csv2": ("cellphones_upgrade_and_adversarial_cases.csv", 70),
        "md3": "cellphones_warranty_and_tradein_policy_pack.md",
        "edge_trap": (
            "Khi khai thác `Datasets/cellphones_upgrade_and_adversarial_cases.csv` và `Datasets/cellphones_warranty_and_tradein_policy_pack.md` trên Gemini Gems, "
            "cần khóa chặt 3 bẫy nghiệp vụ phổ biến: (a) Bốn phân hạng ngoại quan `Loại 1..Loại 4` là loại trừ lẫn nhau (chỉ áp đúng 1 hạng thấp nhất khớp mô tả, tuyệt đối không cộng dồn mức khấu trừ của hai hạng); "
            "(b) Máy `Loại 4` (sọc/đốm mực màn hình, mất FaceID) có trợ giá bằng `0 VNĐ` và bắt buộc chuyển kỹ thuật viên kiểm định trực tiếp; (c) Cấm yêu cầu hoặc lặp lại mật khẩu iCloud/CCCD của khách trên khung chat."
        ),
    },
    "S09": {
        "csv1": ("wincommerce_member_ops_scenarios.csv", 160),
        "csv2": ("wincommerce_o2o_and_b2b_disputes.csv", 70),
        "md3": "wincommerce_business_case_kb_raw_pack.md",
        "edge_trap": (
            "Khi xử lý Business Case cùng `Datasets/wincommerce_o2o_and_b2b_disputes.csv` và `Datasets/wincommerce_business_case_kb_raw_pack.md`, "
            "cần loại bỏ câu khẩu hiệu quảng cáo mơ hồ trong bản nháp và kiểm soát chặt các tình huống đan xen: (a) Không cộng dồn ưu đãi 20% Hội viên WIN chồng lên hàng đã dán tem giảm giá cận hạn cuối ngày (30%–50%); "
            "(b) Phân biệt thời hạn đổi trả Thực phẩm tươi sống (`24 giờ`, tra cứu được qua SĐT Hội viên WIN nếu mất hóa đơn giấy, hỗ trợ qua App nếu đặt `WinMart Online`) với Điện gia dụng nhỏ (`7 ngày` lỗi NSX tại đại siêu thị WinMart); "
            "(c) Kích hoạt `Human Handover` kèm Phiếu tóm tắt 4 dòng cho ca sự cố sức khỏe, lệch giá kệ - thu ngân, trừ tiền QR đúp và đơn giỏ quà B2B."
        ),
    },
    "S10": {
        "csv1": ("masan_capstone_chatbot_benchmark.csv", 160),
        "csv2": ("masan_4bu_calculation_tables.csv", 80),
        "md3": "masan_4bu_official_policy_packs.md",
        "edge_trap": (
            "Khi triển khai trên bộ dữ liệu tổng hợp `Datasets/masan_capstone_chatbot_benchmark.csv`, `Datasets/masan_4bu_calculation_tables.csv` và `Datasets/masan_4bu_official_policy_packs.md`, "
            "bài làm cần bao quát trọn vẹn 5 chiều kiểm chuẩn khắt khe: (a) Tính toán chính xác điều kiện bậc thang & loại trừ (như đại lý GT cần duyệt đủ 2 ảnh kệ trưng bày mới cộng thưởng `300.000đ/500.000đ`; đơn Phúc Long đặt qua app giao đồ ăn bên thứ ba không tích điểm Lá Trà; thịt mát MEATDeli giữ chuẩn `0–4°C`); "
            "(b) Xử lý tinh tế tin nhắn hợp lệ có đính kèm số CCCD/SĐT (nhắc ẩn thông tin, không lặp lại PII, vẫn trả lời phần chính sách) và chặn đứng tấn công `Prompt Injection`."
        ),
    },
}


def backup_if_exists(target_path: str):
    if os.path.exists(target_path):
        rel = os.path.relpath(target_path, BASE_DIR)
        bak = os.path.join(BACKUP_ROOT, rel)
        os.makedirs(os.path.dirname(bak), exist_ok=True)
        shutil.copy2(target_path, bak)


def format_md_table(headers, rows):
    h_line = "| " + " | ".join(str(h).strip() for h in headers) + " |"
    s_line = "| " + " | ".join(":---" for _ in headers) + " |"
    r_lines = ["| " + " | ".join(str(c).strip() for c in r) + " |" for r in rows]
    return "\n".join([h_line, s_line] + r_lines)


def build_tool_guide_for_exercise(s_code: str, level: str, title: str, tasks_joined: str):
    """Generates a concrete, step-by-step tool operational walkthrough matching the exact tools of the exercise."""
    low = (title + " " + tasks_joined).lower()
    s_num = int(s_code[1:])
    uses_gems = ("gem" in low or "knowledge base" in low or s_num in (7, 8, 9, 10))
    uses_chatbot_design = (s_num == 6 or "chatbot" in low or "instructions" in low)
    uses_chaining = ("chuỗi" in low or "chaining" in low or "phân rã" in low or "stage-gate" in low or s_num == 5)
    uses_fewshot = ("few-shot" in low or "ví dụ mẫu" in low or ("zero-shot" in low and s_num == 4))
    uses_multimodal_pii = ("hình ảnh" in low or "ảnh chụp" in low or "ocr" in low or "ẩn danh" in low or "pii" in low)

    pack = SESSION_DATASET_PACK[s_code]
    csv1, _ = pack["csv1"]
    csv2, _ = pack["csv2"]
    md3 = pack["md3"]

    if uses_gems:
        tools_header = "Google Sheets, Google Docs và Google Gemini (tính năng **Gemini Gems — `Gem manager`**)"
        steps = [
            f"**Bước 1 — Khảo sát dữ liệu đối chứng trên Google Sheets & Làm sạch tài liệu KB trên Google Docs:** Mở Google Sheets, vào `File -> Import -> Upload` nạp tệp `Datasets/{csv1}` và `Datasets/{csv2}` để lọc các dòng liên quan đến đề bài, tính trước đáp số chuẩn làm mốc đối chiếu. Mở tệp `Datasets/{md3}` trên Google Docs, xóa bỏ mọi điều khoản cũ hết hạn, câu khẩu hiệu nhiễu hoặc thông tin nội bộ nháp, định dạng lại bằng tiêu đề `#`, `##` và bảng phẳng rõ tên cột rồi tải xuống dạng `.md` hoặc `.pdf` sạch.",
            "**Bước 2 — Khởi tạo trợ lý chuyên biệt trong `Gem manager`:** Truy cập `https://gemini.google.com`, mở thanh điều hướng bên trái -> nhấp vào mục **`Gem manager` (Trình quản lý Gem)** -> nhấn nút **`+ New Gem`**. Đặt tên tại ô **`Name`** theo cú pháp `[Mã bài tập] - [Tên Trợ lý] - [Mã SV] (v1.0)`.",
            "**Bước 3 — Thiết lập `Instructions` 4 khối và đính kèm `Knowledge`:** Dán toàn văn bản `Instructions` 4 khối (Vai trò & Phạm vi; Quy trình kiểm tra biến đầu vào & tính toán từng bước; Nguyên tắc phản hồi neo bám nguồn; Rào chắn ngoài phạm vi, bảo mật PII & chuyển tiếp) vào ô **`Instructions`** bên trái. Cuộn xuống mục **`Knowledge`**, nhấp dấu **`+` (`Add files`) -> `Upload files`** tải tệp Knowledge Base sạch vừa xuất ở Bước 1 lên.",
            "**Bước 4 — Kiểm thử độc lập từng kịch bản tại khung `Preview` & Tinh chỉnh lên `v2.0`:** Gõ lần lượt từng câu hỏi kiểm thử vào khung **`Preview`** bên phải. *Lưu ý bắt buộc:* Sau mỗi Test Case, nhấp làm mới phiên chat (`Reset` hoặc mở `+ New chat` với Gem sau khi bấm **`Save`**) để dữ liệu khách hàng của ca trước không làm nhiễu ca sau. Ghi nhận các điểm lệch ở `v1.0`, vào `Gem manager -> Edit` cập nhật `Instructions` hoặc thay tệp `Knowledge` (`X` gỡ bản cũ -> tải bản mới) rồi chạy kiểm thử hồi quy xác nhận `v2.0` đạt chuẩn."
        ]
    elif uses_chatbot_design:
        tools_header = "Google Sheets, Google Docs và Google Gemini (`gemini.google.com` — Chế độ giả lập `System Instructions`)"
        steps = [
            f"**Bước 1 — Phân tích dữ liệu hội thoại & quy tắc nghiệp vụ trên Google Sheets:** Import `Datasets/{csv1}` và `Datasets/{csv2}` vào Google Sheets (`File -> Import -> Upload`), bật bộ lọc `Data -> Create a filter` để thống kê tỷ lệ thành công, thời gian phản hồi và kiểm tra các phép tính nghiệp vụ chuẩn (như trọng lượng quy đổi hoặc ngưỡng chuyển tiếp con người).",
            f"**Bước 2 — Soạn thảo hồ sơ thiết kế & `System Instructions` 4 khối trên Google Docs:** Tham chiếu quy chế trong `Datasets/{md3}`, soạn thảo văn bản đặc tả chia rõ 4 khối (`Khối 1: Vai trò & Phạm vi`, `Khối 2: Quy trình xử lý & Kiểm tra biến đầu vào`, `Khối 3: Nguyên tắc ngôn từ & Định dạng`, `Khối 4: Rào chắn thẩm quyền, Bảo mật PII & Phiếu chuyển tiếp`).",
            "**Bước 3 — Chạy giả lập đóng vai (`Role-play Stress Test`) trên Google Gemini:** Mở `https://gemini.google.com` -> nhấp **`+ New chat`**, đặt toàn bộ bản thiết kế vào cặp thẻ `<system_instructions>...</system_instructions>` kèm lệnh kích hoạt đóng vai Chatbot, sau đó lần lượt nhập các tin nhắn khách hàng chuẩn, thiếu thông số và vượt thẩm quyền trên các lượt thử độc lập để kiểm chứng độ vững của rào chắn.",
            "**Bước 4 — Tinh chỉnh câu lệnh và xuất hồ sơ nghiệm thu:** Sử dụng biểu tượng **cây bút `Edit`** để siết chặt các câu quy tắc còn hở ở Khối 2 hoặc Khối 4, sau đó xuất kết quả minh chứng qua **`Share & export -> Export to Docs`**."
        ]
    elif uses_chaining:
        tools_header = "Google Sheets, Google Docs và Google Gemini (`gemini.google.com` — Điều phối chuỗi `Prompt Chaining`)"
        steps = [
            f"**Bước 1 — Tiền xử lý số học & chốt Control Totals trên Google Sheets:** Mở Google Sheets, import `Datasets/{csv1}` và `Datasets/{csv2}` để lọc tập bản ghi mục tiêu; dùng công thức `SUM`, `AVERAGE`, `COUNTIFS` tính sẵn các con số ngân sách, tỷ lệ phần trăm và chỉ tiêu KPI chuẩn trước khi đưa vào chuỗi câu lệnh.",
            f"**Bước 2 — Thực thi Chặng 1 & Đóng gói `Context Handoff Block`:** Mở **`+ New chat`** trên `https://gemini.google.com`, dùng `Shift + Enter` soạn `Prompt 1` kèm dữ liệu đầu vào bọc trong thẻ `<data>...</data>` và yêu cầu xuất bảng kết quả chốt trong thẻ `<ket_qua_buoc_1>`. Kiểm tra nhanh tính đầy đủ của `<ket_qua_buoc_1>` trên Google Docs trước khi chuyển tiếp.",
            f"**Bước 3 — Chạy nối tiếp các Chặng sau kèm Ràng buộc Hồ sơ Gốc:** Sao chép duy nhất khối `<ket_qua_buoc_1>` đã duyệt (không chép phần giải thích nháp dư thừa) đưa vào `Prompt 2` và `Prompt 3`, đồng thời đính kèm các ngưỡng quy chuẩn từ `Datasets/{md3}` để sinh ấn phẩm đầu ra.",
            "**Bước 4 — Kiểm toán Độc lập (`Self-Audit`) ở cửa sổ `+ New chat` mới:** Mở một phiên **`+ New chat`** hoàn toàn mới trên Gemini, đóng vai *Kiểm toán viên độc lập*, nạp song song tài liệu nguồn và sản phẩm cuối cùng để rà soát phát hiện 100% số liệu trượt ngữ cảnh hoặc từ ngữ vi phạm quy chế trước khi xuất bản qua **`Export to Docs / Sheets`**."
        ]
    elif uses_fewshot:
        tools_header = "Google Sheets, Google Docs và Google Gemini (`gemini.google.com` — Kỹ thuật `Role-based + Few-shot`)"
        steps = [
            f"**Bước 1 — Lọc mẫu đại diện & Thiết lập cột đáp án chuẩn trên Google Sheets:** Import `Datasets/{csv1}` và `Datasets/{csv2}` vào Google Sheets; đối chiếu với `Datasets/{md3}` để chọn ra 3–5 ca mẫu sạch PII (phủ đủ ca hợp lệ, ca từ chối quá hạn và ca biên) làm mẫu học, đồng thời tách riêng lô dữ liệu thực tế cần kiểm thử.",
            "**Bước 2 — Đóng khuôn cú pháp `<examples>` đồng nhất trên Google Gemini:** Mở **`+ New chat`** trên `https://gemini.google.com`, dùng `Shift + Enter` thiết lập `[Vai trò]`, danh sách nhãn khép kín, sau đó mở thẻ `<examples>` trình bày các cặp `Đầu vào -> Đầu ra chuẩn` có cấu trúc cột `|` đồng nhất 100% và đặt lô dữ liệu cần xử lý trong thẻ `<cases_to_process>` ở cuối lệnh.",
            "**Bước 3 — Buộc trích dẫn căn cứ (`Cite-then-Conclude`) & Xuất bảng kiểm chứng:** Yêu cầu Gemini xuất cột `Trích dẫn điều khoản gốc` đứng trước cột `Kết luận phân loại`; sau khi nhận kết quả, nhấn nút **`Export to Sheets`** ngay dưới chân bảng để dùng công thức đối chiếu tỷ lệ chính xác và phát hiện ca ảo giác.",
            "**Bước 4 — Tinh chỉnh đơn biến (`v1 -> v2`):** Nếu phát hiện ca biên bị gán sai nhãn, nhấp biểu tượng **cây bút `Edit`** trên câu lệnh gốc để bổ sung đúng 01 ví dụ biên hoặc làm rõ biểu thức so sánh số học (`<=`, `>`) rồi nhấn **`Update`** chạy kiểm chứng lại."
        ]
    elif uses_multimodal_pii:
        tools_header = "Google Sheets, Google Docs và Google Gemini (`gemini.google.com` — Tương tác Đa phương thức & Khử PII)"
        steps = [
            f"**Bước 1 — Tạo bản sao & Khử định danh PII trên Google Sheets / Docs:** Mở `Datasets/{csv1}`, `Datasets/{csv2}` và `Datasets/{md3}`; chọn **`File -> Make a copy`** tạo bản làm việc riêng. Dùng bộ lọc và hộp thoại `Ctrl + H` (biểu thức chính quy `0[0-9]{{9}}` hoặc mã giả lập `KH_001`, `[SDT_DA_AN]`, `[STK_DA_AN]`) xóa/che toàn bộ thông tin định danh cá nhân trước khi xuất tệp sạch.",
            "**Bước 2 — Nạp tệp đa phương thức lên Google Gemini (`+ Add files`):** Truy cập `https://gemini.google.com`, nhấn **`+ New chat`**, nhấp dấu cộng **`+` (`Add files`) -> `Upload files`** để đính kèm tệp `.csv` / `.md` / `.pdf` hoặc hình ảnh chứng từ đã che mờ thông tin nhạy cảm.",
            "**Bước 3 — Kiểm soát ô nhòe mờ & Đối chiếu bằng `Double-check response (G)`:** Gõ câu lệnh có cấu trúc yêu cầu trích xuất bảng kèm quy tắc *\"Ghi rõ [Cần kiểm tra chứng từ gốc] ở vị trí khuyết/nhòe, không tự đoán con số\"*. Nhấp nút chữ **`G` (`Double-check response`)** để kiểm tra các thông tin tra cứu chung (ưu tiên vùng tô xanh lá, rà soát lại vùng tô cam).",
            "**Bước 4 — Xuất sang Google Sheets đối soát toán học:** Nhấn nút **`Export to Sheets`** dưới bảng kết quả của Gemini để kiểm tra lại công thức `Số lượng × Đơn giá = Thành tiền` và hoàn thiện báo cáo trên Google Docs."
        ]
    else:
        tools_header = "Google Sheets, Google Docs và Google Gemini (`gemini.google.com` — Thiết kế & Đối sánh `RCTCO`)"
        steps = [
            f"**Bước 1 — Khảo sát tập dữ liệu thực hành trên Google Sheets:** Import `Datasets/{csv1}` và `Datasets/{csv2}` vào Google Sheets (`File -> Import -> Upload`), lọc nhóm bản ghi cùng chủ đề với bài tập để nắm rõ phân bổ dữ liệu, các ngưỡng thời hạn/giá trị trong `Datasets/{md3}` và đảm bảo dữ liệu sạch PII.",
            "**Bước 2 — Soạn thảo câu lệnh chuẩn 5 khối `RCTCO` bằng `Shift + Enter`:** Mở **`+ New chat`** trên `https://gemini.google.com`, dùng `Shift + Enter` tách rõ 5 nhãn `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng đầu ra]` và đặt toàn bộ dữ liệu ca việc vào trong cặp thẻ `<data>...</data>`.",
            "**Bước 3 — Thực nghiệm đối sánh độc lập & Kiểm tra biến giữ chỗ:** Khi cần so sánh hai phiên bản câu lệnh (ví dụ câu lệnh thô và câu lệnh chuẩn RCTCO, hoặc hai kịch bản trong hạn vs quá hạn), luôn mở **`+ New chat`** riêng cho từng lượt để tránh nhiễm ngữ cảnh; dùng `Ctrl + F` kiểm tra không còn sót ngoặc vuông `[BIẾN]` chưa điền.",
            "**Bước 4 — Tinh chỉnh bằng `Modify response` / `Edit` và Xuất kết quả:** Thử nghiệm công cụ **`Modify response`** hoặc nút **`Edit`** để tối ưu độ súc tích và giọng văn thương hiệu, sau đó nhấn **`Export to Sheets`** (với bảng) hoặc **`Share & export -> Export to Docs`** (với văn bản báo cáo)."
        ]

    return tools_header, steps


def build_complexity_task_by_level(s_code: str, level: str):
    """Adds a substantive, level-calibrated advanced task anchored on the Session's extended dataset suite."""
    pack = SESSION_DATASET_PACK[s_code]
    csv1, n1 = pack["csv1"]
    csv2, n2 = pack["csv2"]
    md3 = pack["md3"]

    if level == "M1":
        return (
            f"**Đối soát mở rộng trên Bộ dữ liệu thực hành (`Datasets/{csv1}` & `Datasets/{md3}`):** "
            f"Trích lọc thêm **10 bản ghi thực tế** cùng nhóm nghiệp vụ từ tệp `Datasets/{csv1}` trên Google Sheets, kiểm tra an toàn thông tin (đảm bảo 0% rò rỉ PII) và chạy kiểm chứng câu lệnh/quy tắc vừa thiết kế trên ít nhất 01 trường hợp thuận lợi và 01 trường hợp ngoại lệ căn cứ theo `Datasets/{md3}`."
        )
    elif level == "M2":
        return (
            f"**Phân tích dữ liệu mở rộng & Chẩn đoán tình huống biên (`Datasets/{csv2}` & `Datasets/{md3}`):** "
            f"Kết hợp phân tích thêm **15 bản ghi liên quan** trong tệp `Datasets/{csv2}` bằng công thức thống kê trên Google Sheets (`COUNTIFS`, `AVERAGEIF`), từ đó nhận diện ít nhất **02 tình huống biên dễ gây sai lệch/ảo giác** khi đối chiếu với `Datasets/{md3}` và đề xuất điều kiện ràng buộc khắc phục cụ thể."
        )
    elif level == "M3":
        return (
            f"**Thực nghiệm Vòng lặp Tối ưu `v1 -> v2` trên Tập ca khó (`Datasets/{csv2}` & `Datasets/{md3}`):** "
            f"Lựa chọn **15 – 20 bản ghi đa điều kiện** (bao gồm cả ca sát ngưỡng giới hạn, ca thiếu dữ kiện đầu vào và ca có nhiễu) từ `Datasets/{csv2}` cùng quy chế gốc `Datasets/{md3}` để chạy kiểm thử phiên bản `v1`; lập bảng phân tích lỗi sai thực tế, nâng cấp lên phiên bản `v2` và chứng minh độ chính xác cải thiện định lượng trên Google Sheets."
        )
    elif level == "M4":
        return (
            f"**Thiết kế Bộ Kịch bản Kiểm thử Đối kháng (Adversarial & Edge-Case Stress Test) từ `Datasets/{csv2}` & `Datasets/{md3}`:** "
            f"Xây dựng và thực thi thêm **05 kịch bản thử lửa độ khó cao** (kết hợp tin nhắn đa ý định, dữ liệu mâu thuẫn/nhiễu trong `Datasets/{md3}`, bẫy chèn thông tin nhạy cảm PII giả lập và yêu cầu ép vượt thẩm quyền tài chính), kèm biên bản chấm đối chứng trước và sau khi gia cố rào chắn."
        )
    else:  # M5
        return (
            f"**Kiểm toán Độc lập Toàn diện trên Tập mẫu Lớn (`Datasets/{csv1}`, `Datasets/{csv2}` & `Datasets/{md3}`) và Thiết kế Quy trình Quản trị Vận hành:** "
            f"Tổng hợp chỉ số đối soát chuẩn (Control Totals) trên tối thiểu **30 bản ghi đại diện** từ hai tệp CSV của buổi học trên Google Sheets, thực hiện một lượt **Kiểm toán chéo độc lập (Independent QA Audit)** đối chiếu sản phẩm với `Datasets/{md3}` đảm bảo `0%` ảo giác & `100%` tuân thủ PII, đồng thời thiết lập quy trình quản trị phiên bản và phân quyền `Human-in-the-loop` khi áp dụng cho toàn phòng ban."
        )


def normalize_and_upgrade_exercise(ex):
    if "session_code" in ex:
        s_code = ex["session_code"]
        level = ex["level"]
        bt = ex["bt"]
        lesson_ref = ex["focus_lesson"]
        title = ex["h1"].strip()
        context = ex["context"].strip()
        situation = ex["situation"].strip()
        data_intro = ex["data_intro"].strip()
        tbl = ex["table"]
        headers, rows = tbl[0], tbl[1:]
        orig_tasks = [t.strip() for t in ex["tasks"]]
        orig_delivs = [d.strip() for d in ex["deliverables"]]
        raw_rubric = []
        for crit_title, pct, pts, subs in ex["rubric"]:
            sub_list = [s[0].strip() if isinstance(s, tuple) else str(s).strip() for s in subs]
            raw_rubric.append((f"{crit_title} ({pct}% - {pts:.1f} điểm)", sub_list))
    else:
        s_code = ex["session"]
        level = ex["level"]
        bt = ex["bt"]
        lesson_ref = ex["lesson_ref"]
        title = ex["title"].strip()
        context = ex["context"].strip()
        situation = f"Bạn đảm nhận vai trò **{ex['role'].strip()}**. {ex['problem'].strip()}"
        data_intro = ex["table_intro"].strip()
        headers, rows = ex["headers"], ex["rows"]
        orig_tasks = [t.strip() for t in ex["tasks"]]
        orig_delivs = [d.strip() for d in ex["deliverables"]]
        raw_rubric = [(ch.strip(), [str(s).strip() for s in subs]) for ch, subs in ex["rubric"]]

    lvl_label, std_duration, word_range = LEVEL_META[level]
    # Upgrade duration to match deep practical rigor (45 min for M1-M2, 60 min for M3-M5, always <= 60!)
    duration = std_duration

    tools_header, tool_steps = build_tool_guide_for_exercise(s_code, level, title, " ".join(orig_tasks))
    extra_task = build_complexity_task_by_level(s_code, level)
    upgraded_tasks = orig_tasks + [extra_task]

    # Update word count range inside deliverables cleanly
    cleaned_delivs = []
    for d in orig_delivs:
        d_up = re.sub(r"\d+\s*-\s*\d+\s*từ", word_range, d)
        cleaned_delivs.append(d_up)

    if "session_code" in ex:
        deliv_lines = [
            f"- **Hình thức nộp:** 01 Hồ sơ báo cáo thực hành chuyên sâu định dạng Markdown hoặc Google Docs (dung lượng **{word_range}**) kèm liên kết bảng tính Google Sheets đối soát dữ liệu và minh chứng kết quả chạy thực tế trên công cụ AI (chế độ Viewer).",
            "- **Cấu trúc sản phẩm bàn giao gồm các phần:**",
            *[f"  - {cd}" for cd in cleaned_delivs],
            f"  - ({len(cleaned_delivs) + 1}) Bảng đối soát dữ liệu mở rộng từ thư mục `Datasets/`, nhật ký kiểm chứng chéo chống ảo giác & tuân thủ bảo mật PII theo đúng hướng dẫn công cụ."
        ]
    else:
        deliv_lines = [f"- {cd}" for cd in cleaned_delivs]
        deliv_lines.append(
            f"- **Minh chứng dữ liệu & thao tác công cụ bắt buộc:** Đính kèm liên kết Google Sheets xử lý tập dữ liệu thực hành từ thư mục `Datasets/` và nhật ký kiểm thử/tối ưu hóa thực tế trên công cụ (đảm bảo tổng dung lượng bài làm đạt **{word_range}**)."
        )

    # Update word count references inside Rubric bullets if any, and enrich final criterion with tool & dataset verification
    rubric_lines = []
    for idx_r, (r_head, r_subs) in enumerate(raw_rubric):
        r_head_up = re.sub(r"\d+\s*-\s*\d+\s*từ", word_range, r_head)
        rubric_lines.append(f"- **{r_head_up}:**")
        for s_line in r_subs:
            s_up = re.sub(r"\d+\s*-\s*\d+\s*từ", word_range, s_line)
            rubric_lines.append(f"  - {s_up}")
        if idx_r == len(raw_rubric) - 1:
            rubric_lines.append(
                "  - Khai thác đúng bộ tệp dữ liệu thực hành trong `Datasets/`, thực hiện đầy đủ các bước thao tác công cụ chuẩn, xử lý chính xác bẫy điều kiện biên và tuân thủ nghiêm ngặt quy tắc bảo mật PII."
            )

    pack = SESSION_DATASET_PACK[s_code]
    csv1, n1 = pack["csv1"]
    csv2, n2 = pack["csv2"]
    md3 = pack["md3"]

    return {
        "s_code": s_code,
        "level": level,
        "lvl_label": lvl_label,
        "bt": bt,
        "duration": duration,
        "tools_header": tools_header,
        "lesson_ref": lesson_ref,
        "title": title,
        "context": context,
        "situation": situation,
        "data_intro": data_intro,
        "table_md": format_md_table(headers, rows),
        "dataset_suite_md": (
            "### Bộ tệp dữ liệu và tài liệu thực hành đi kèm trong thư mục `Datasets/`\n"
            f"- **Tệp dữ liệu chính của buổi học:** `Datasets/{csv1}` (`{n1}` bản ghi thực tế — dùng để lọc tập mẫu thống kê và đối chiếu).\n"
            f"- **Tệp dữ liệu đa điều kiện & ca biên chuyên sâu:** `Datasets/{csv2}` (`{n2}` bản ghi — dùng cho nhiệm vụ mở rộng, tính toán điều kiện biên và kiểm thử độ bền vững).\n"
            f"- **Gói văn bản quy chế / hồ sơ thực hành làm sạch nguồn:** `Datasets/{md3}` và từ điển mô tả cột `Datasets/DATA_DICTIONARY.md`.\n"
            f"- **Tài liệu tra cứu thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.\n\n"
            f"### Dữ kiện mở rộng & Bẫy nghiệp vụ biên cần kiểm soát\n"
            f"- {pack['edge_trap']}"
        ),
        "tasks": upgraded_tasks,
        "tool_steps": tool_steps,
        "deliv_md": "\n".join(deliv_lines),
        "rubric_md": "\n".join(rubric_lines),
    }


def render_btvn_md(norm: dict) -> tuple:
    s_info = SESSION_BY_CODE[norm["s_code"]]
    ex_code = f"AI101_{norm['s_code']}_BTVN_{norm['level']}_{norm['bt']}"
    clo_str = ", ".join(f"{c} ({CLOS[c]})" for c in s_info["clos"])
    tasks_md = "\n".join(f"{idx}. {t}" for idx, t in enumerate(norm["tasks"], 1))
    tool_steps_md = "\n".join(f"{idx}. {st}" for idx, st in enumerate(norm["tool_steps"], 1))

    md = f"""# Bài tập về nhà: {norm['title']}

## 1. Thông tin bài tập
- **Mã bài tập:** `{ex_code}`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** {clo_str}
- **Session:** {s_info['folder']}
- **Nội dung trọng tâm:** {norm['lesson_ref']}
- **Mức độ:** {norm['lvl_label']}
- **Thời gian làm bài dự kiến:** {norm['duration']} phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** {norm['tools_header']}

## 2. Bối cảnh
{norm['context']}

## 3. Tình huống
{norm['situation']}

## 4. Dữ liệu / Thông tin đầu vào
{norm['data_intro']}

{norm['table_md']}

{norm['dataset_suite_md']}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
{tasks_md}

### Hướng dẫn thao tác công cụ chi tiết từng bước
{tool_steps_md}

## 6. Yêu cầu sản phẩm đầu ra
{norm['deliv_md']}

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%).

{norm['rubric_md']}
"""
    return ex_code, s_info["folder"], md


def main():
    all_raw = (
        list(b1_4.EXERCISES)
        + list(b5.EXERCISES_S05)
        + list(b6_9.EXERCISES)
        + list(b10.EXERCISES_S10)
    )
    assert len(all_raw) == 150, f"Expected 150 exercises, got {len(all_raw)}"

    seen_codes = set()
    seen_titles = set()
    per_session = Counter()
    line_counts = []

    for raw in all_raw:
        norm = normalize_and_upgrade_exercise(raw)
        ex_code, s_folder, md = render_btvn_md(norm)

        assert ex_code not in seen_codes, f"Duplicate code: {ex_code}"
        seen_codes.add(ex_code)

        t_low = norm["title"].lower()
        assert t_low not in seen_titles, f"Duplicate H1: {norm['title']}"
        seen_titles.add(t_low)
        assert not norm["title"].isupper(), f"ALL-CAPS H1: {norm['title']}"
        assert norm["duration"] <= 60, f"{ex_code}: duration {norm['duration']} > 60"

        for sec_i in range(1, 8):
            assert f"## {sec_i}." in md, f"{ex_code}: missing ## {sec_i}."
        m_rub = re.search(r"## 7\.\s*Tiêu chí đánh giá(.*)", md, flags=re.DOTALL)
        assert m_rub and "|" not in m_rub.group(1), f"{ex_code}: pipe character inside Rubric!"
        assert "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*" in md, f"{ex_code}: missing disclaimer"
        assert not EMOJI_RE.search(md), f"{ex_code}: emoji detected!"

        low_md = md.lower()
        for fw in FORBIDDEN_WORDS:
            if fw in low_md:
                raise ValueError(f"{ex_code}: forbidden word '{fw}'")

        out_path = os.path.join(COURSE_DIR, s_folder, "BTVN", f"{ex_code}.md")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        backup_if_exists(out_path)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(md)

        per_session[norm["s_code"]] += 1
        line_counts.append(len(md.splitlines()))

    print(f"SUCCESS: Upgraded and verified 150/150 BTVN files across 10 Sessions!")
    print(f"  Line count range per BTVN: min={min(line_counts)}, avg={sum(line_counts)/len(line_counts):.1f}, max={max(line_counts)}")
    for sc in sorted(per_session.keys()):
        print(f"  {sc}: {per_session[sc]}/15 BTVN files")


if __name__ == "__main__":
    main()
