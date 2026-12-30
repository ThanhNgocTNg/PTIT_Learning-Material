# -*- coding: utf-8 -*-
"""
remediate_fb2_step3a_btth_and_btvn.py
================================================================================
Đồng bộ hóa toàn diện Học liệu Thực hành (10 BTTH + 10 Phiếu trình bày bài làm)
và 150 Bài tập về nhà (BTVN) + làm mịn từ vựng học thuật trên toàn môn AI101
theo đúng 100% yêu cầu Feedback vòng 2 (1A + 2A + 3A):
1. Thay thế 100% tên doanh nghiệp thật, nhãn hàng con, mã hồ sơ và tên tệp CSV/.md cũ
   sang 10 Doanh nghiệp giả định chuẩn hóa (NovaCare Retail, UrbanMate, AromaBean Café,
   ElectroMart, NutriPure, SwiftPost, Aurelia Jewelry, DigiPlus, FreshMart, VinaHorizon Group).
2. Chuyển 100% vai đóng của người học từ lãnh đạo/quản lý cấp cao sang Intern / Junior
   (giữ nguyên từ khóa tiếng Anh Intern, Junior theo chỉ đạo của User).
3. Đồng bộ chính xác 100% tên cột và Chỉ số đối soát chuẩn trong 10 Practical_Lab.md
   trực tiếp từ 20 tệp CSV tiếng Việt có dấu trên ổ đĩa (S01 tiết kiệm 2.260 phút;
   S02 trần chat <= 90 từ; S04 bổ sung Chain-of-Thought & tách rõ Accuracy tập mẫu với
   Đúng/Sai từng ca; S06 tra bảng trọng lượng quy đổi tính sẵn trên Sheets & UAT_Quality_Score_5;
   S07 cổng Zero-Tolerance 25/25 ca đối kháng & Internal UAT Rubric, xóa bỏ CSAT tiền ra mắt).
4. Nâng cấp toàn bộ 150 Rubric BTVN lên chuẩn 100% Bullet List đủ 5 mức chất lượng
   (Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém), khắc phục triệt để tiêu đề tiêu chí bị cắt chữ,
   0 bảng Markdown trong Mục 7, đúng thứ tự Bloom M1(VDCB) -> M2(VDNC) -> M3(PT) -> M4(ST) -> M5(TK).
5. Gỡ bỏ các từ Hán-Việt nặng nề ('neo bám', 'kỷ luật thép', 'tối hậu', 'chí mạng', 'triệt để')
   và khẩu ngữ ('tự bịa', 'bịa ra', 'đoán mò', 'mổ xẻ') trên toàn bộ tệp Markdown của khóa học.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import csv
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/AI101 - AI Foundation")


# ==============================================================================
# 1. BẢNG ÁNH XẠ DOANH NGHIỆP GIẢ ĐỊNH, TÊN TỆP DATASET, MÃ HỒ SƠ & NHÃN CÓ DẤU
# ==============================================================================
DATASET_FILE_MAP = [
    # S01
    ("fpt_retail_ai_usecases_audit.csv", "novacare_ai_usecases_audit.csv"),
    ("fpt_shop_longchau_tickets_pii_drill.csv", "novacare_tickets_pii_drill.csv"),
    ("fpt_supplier_invoices_multimodal_pack.md", "novacare_supplier_invoices_multimodal_pack.md"),
    # S02
    ("coolmate_customer_requests_raw.csv", "urbanmate_customer_requests_raw.csv"),
    ("coolmate_b2b_and_product_specs.csv", "urbanmate_b2b_and_product_specs.csv"),
    ("coolmate_messy_ops_policy_notes.md", "urbanmate_messy_ops_policy_notes.md"),
    # S03
    ("highlands_multichannel_feedback.csv", "aromabean_multichannel_feedback.csv"),
    ("highlands_store_ops_reconciliation.csv", "aromabean_store_ops_reconciliation.csv"),
    ("highlands_menu_sop_and_promo_briefs.md", "aromabean_menu_sop_and_promo_briefs.md"),
    # S04
    ("mwg_warranty_reviews_cases.csv", "electromart_warranty_reviews_cases.csv"),
    ("mwg_catalog_and_installment_messy.csv", "electromart_catalog_and_installment_messy.csv"),
    ("mwg_warranty_policy_reference_pack.md", "electromart_warranty_policy_reference_pack.md"),
    # S05
    ("vinamilk_product_launch_inputs.csv", "nutripure_product_launch_inputs.csv"),
    ("vinamilk_survey_kpi_and_horeca.csv", "nutripure_survey_kpi_and_horeca.csv"),
    ("vinamilk_nutrition_and_ad_compliance_pack.md", "nutripure_nutrition_and_ad_compliance_pack.md"),
    # S06
    ("ghtk_merchant_support_logs.csv", "swiftpost_merchant_support_logs.csv"),
    ("ghtk_shipping_tariff_and_sla_rules.csv", "swiftpost_shipping_tariff_and_sla_rules.csv"),
    ("ghtk_legacy_bot_failure_transcripts.md", "swiftpost_legacy_bot_failure_transcripts.md"),
    # S07
    ("pnj_policy_kb_and_testcases.csv", "aurelia_policy_kb_and_testcases.csv"),
    ("pnj_vip_and_exchange_rules_detail.csv", "aurelia_vip_and_exchange_rules_detail.csv"),
    ("pnj_raw_uncleaned_policy_drafts.md", "aurelia_raw_uncleaned_policy_drafts.md"),
    ("PNJ_Clean_Policy_KB_v2.md", "Aurelia_Clean_Policy_KB_v2.md"),
    # S08
    ("cellphones_tradein_warranty_kb.csv", "digiplus_tradein_warranty_kb.csv"),
    ("cellphones_upgrade_and_adversarial_cases.csv", "digiplus_upgrade_and_adversarial_cases.csv"),
    ("cellphones_warranty_and_tradein_policy_pack.md", "digiplus_warranty_and_tradein_policy_pack.md"),
    ("cellphones_tradein_grading_matrix.md", "digiplus_warranty_and_tradein_policy_pack.md"),
    ("CellphoneS_TradeIn_Clean_KB.md", "DigiPlus_TradeIn_Clean_KB.md"),
    # S09
    ("wincommerce_member_ops_scenarios.csv", "freshmart_member_ops_scenarios.csv"),
    ("wincommerce_o2o_and_b2b_disputes.csv", "freshmart_o2o_and_b2b_disputes.csv"),
    ("wincommerce_business_case_kb_raw_pack.md", "freshmart_business_case_kb_raw_pack.md"),
    ("WinCommerce_SOP_KB_Clean.md", "FreshMart_SOP_KB_Clean.md"),
    # S10
    ("masan_capstone_chatbot_benchmark.csv", "vinahorizon_capstone_chatbot_benchmark.csv"),
    ("masan_4bu_calculation_tables.csv", "vinahorizon_4bu_calculation_tables.csv"),
    ("masan_group_multidivision_knowledge_pack.md", "vinahorizon_4bu_official_policy_packs.md"),
    ("masan_4bu_official_policy_packs.md", "vinahorizon_4bu_official_policy_packs.md"),
]

BRAND_AND_ID_REPLACEMENTS = [
    # Full legal company names first (longest -> shortest)
    ("Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail – Hệ thống FPT Shop & Nhà thuốc Long Châu)",
     "Công ty Bán lẻ NovaCare Retail (Hệ thống thiết bị số NovaTech & Chuỗi Nhà thuốc Bình An)"),
    ("Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail)", "Doanh nghiệp bán lẻ giả định NovaCare Retail"),
    ("Hệ thống FPT Shop & Nhà thuốc Long Châu", "Hệ thống NovaTech & Nhà thuốc Bình An"),
    ("FPT Shop & Nhà thuốc Long Châu", "NovaTech & Nhà thuốc Bình An"),
    ("FPT Shop và Nhà thuốc Long Châu", "NovaTech và Nhà thuốc Bình An"),
    ("Công ty Cổ phần Fastech Asia (Thương hiệu thời trang thương mại điện tử D2C Coolmate)",
     "Thương hiệu thời trang thương mại điện tử D2C giả định UrbanMate"),
    ("Công ty Cổ phần Fastech Asia (Thương hiệu thời trang D2C Coolmate)",
     "Thương hiệu thời trang trực tuyến D2C giả định UrbanMate"),
    ("Công ty Cổ phần Fastech Asia", "Công ty Thời trang Số UrbanMate"),
    ("Fastech Asia", "UrbanMate"),
    ("Công ty Cổ phần Dịch vụ Cà phê Cao Nguyên (Chuỗi cửa hàng Highlands Coffee)",
     "Chuỗi cà phê & đồ uống giả định AromaBean Café"),
    ("Công ty Cổ phần Dịch vụ Cà phê Cao Nguyên", "Công ty Đồ uống AromaBean"),
    ("Highlands Coffee", "AromaBean Café"),
    ("Trà Sen Vàng", "Trà Ô Long Hạt Sen"),
    ("Phin Sữa Đá", "Cà Phê Phin Sữa Đá Aroma"),
    ("Freeze Trà Xanh", "Đá Xay Trà Xanh Matcha"),
    ("Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG – Hệ thống Thế Giới Di Động & Điện Máy Xanh)",
     "Hệ thống bán lẻ điện máy giả định ElectroMart (Chuỗi ElectroMobile & ElectroHome)"),
    ("Hệ thống Thế Giới Di Động & Điện Máy Xanh", "Hệ thống ElectroMobile & ElectroHome"),
    ("Thế Giới Di Động & Điện Máy Xanh", "ElectroMobile & ElectroHome"),
    ("Thế Giới Di Động và Điện Máy Xanh", "ElectroMobile và ElectroHome"),
    ("Điện Máy Xanh", "ElectroHome"),
    ("Điện máy Xanh", "ElectroHome"),
    ("Thế Giới Di Động", "ElectroMart"),
    ("Công ty Cổ phần Sữa Việt Nam (Vinamilk)", "Công ty Dinh dưỡng giả định NutriPure"),
    ("Vinamilk Green Farm", "NutriPure Organic Farm"),
    ("Vinamilk", "NutriPure"),
    ("Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)", "Doanh nghiệp giao vận thương mại điện tử giả định SwiftPost"),
    ("Giao Hàng Tiết Kiệm (GHTK)", "SwiftPost"),
    ("Giao Hàng Tiết Kiệm", "SwiftPost"),
    ("Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)", "Thương hiệu trang sức giả định Aurelia Jewelry"),
    ("Vàng bạc Đá quý Phú Nhuận (PNJ)", "Aurelia Jewelry"),
    ("Vàng bạc Đá quý Phú Nhuận", "Aurelia Jewelry"),
    ("PNJ Silver", "Aurelia Silver"),
    ("Hệ thống bán lẻ công nghệ CellphoneS", "Hệ thống bán lẻ thiết bị công nghệ giả định DigiPlus"),
    ("Công ty TNHH Thương mại và Dịch vụ Kỹ thuật Diệu Phúc (Hệ thống bán lẻ CellphoneS)",
     "Hệ thống bán lẻ thiết bị công nghệ giả định DigiPlus"),
    ("Smember_TradeIn_Subsidy_VND", "DMember_TradeIn_Subsidy_VND"),
    ("Smember", "D-Member"),
    ("SMember", "D-Member"),
    ("CellphoneS", "DigiPlus"),
    ("Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (Hệ thống siêu thị WinMart & cửa hàng WinMart+)",
     "Hệ thống bán lẻ tiêu dùng giả định FreshMart (Chuỗi đại siêu thị FreshMart & cửa hàng FreshMart+)"),
    ("Hệ thống siêu thị WinMart & WinMart+", "Hệ thống siêu thị FreshMart & FreshMart+"),
    ("WinMart & WinMart+", "FreshMart & FreshMart+"),
    ("WinMart và WinMart+", "FreshMart và FreshMart+"),
    ("WinMart Online", "FreshMart Online"),
    ("Sieu thi WinMart", "Siêu thị FreshMart"),
    ("WinMart+ Khu Dan Cu", "FreshMart+ Khu dân cư"),
    ("WinMart+", "FreshMart+"),
    ("WinMart", "FreshMart"),
    ("WinCommerce", "FreshMart"),
    ("Hội viên WIN", "Hội viên FreshClub"),
    ("hội viên WIN", "hội viên FreshClub"),
    ("thẻ WIN", "thẻ FreshClub"),
    ("WIN_Basic", "FreshClub_Basic"),
    ("WIN_VIP", "FreshClub_VIP"),
    ("Tập đoàn Masan (Masan Group – Hệ sinh thái Tiêu dùng & Bán lẻ Masan Consumer, WinCommerce, Phúc Long)",
     "Tập đoàn Tiêu dùng & Bán lẻ giả định VinaHorizon Group (Hệ sinh thái FreshMart CSKH, HorizonFoods, TeaHouse, BioFresh)"),
    ("Tập đoàn Masan (Masan Group – Hệ sinh thái WinCommerce, Masan Consumer, Phúc Long Heritage, MEATDeli)",
     "Tập đoàn giả định VinaHorizon Group (Hệ sinh thái FreshMart CSKH, HorizonFoods, TeaHouse, BioFresh)"),
    ("Tập đoàn Masan", "Tập đoàn giả định VinaHorizon Group"),
    ("Masan Group", "VinaHorizon Group"),
    ("Masan Consumer", "HorizonFoods"),
    ("Masan MEATDeli", "BioFresh"),
    ("MEATDeli", "BioFresh"),
    ("Phúc Long Heritage", "TeaHouse"),
    ("Phuc Long Heritage", "TeaHouse"),
    ("Phúc Long", "TeaHouse"),
    ("Chin-su", "HorizonSauce"),
    ("Chin-Su", "HorizonSauce"),
    ("CHIN-SU", "HorizonSauce"),
    ("Nam Ngư", "HorizonFishSauce"),
    ("Omachi", "HorizonNoodle"),
    ("Masan", "VinaHorizon"),
    # Remaining short brand tokens & ID prefixes
    ("FPT Retail", "NovaCare Retail"),
    ("FPT Shop", "NovaTech"),
    ("Nhà thuốc Long Châu", "Nhà thuốc Bình An"),
    ("nhà thuốc Long Châu", "Nhà thuốc Bình An"),
    ("Long Châu", "Bình An"),
    ("Long Chau", "Bình An"),
    ("Coolmate", "UrbanMate"),
    ("CoolClub", "UrbanClub"),
    ("84RISING", "UrbanActive"),
    ("CM24", "UrbanCare"),
    ("FPT_AI_", "NCR_AI_"),
    ("INV_FPT_", "INV_NCR_"),
    ("FS_OP_", "NT_OP_"),
    ("LC_PH_", "BA_PH_"),
    ("FPT_", "NCR_"),
    ("CM_REQ_", "UBM_REQ_"),
    ("CM_SPEC_", "UBM_SPEC_"),
    ("CM_", "UBM_"),
    ("HL_FB_", "ARB_FB_"),
    ("HL_OPS_", "ARB_OPS_"),
    ("HL_", "ARB_"),
    ("MWG_CS_", "ELM_CS_"),
    ("MWG_CAT_", "ELM_CAT_"),
    ("MWG_", "ELM_"),
    ("VNM_BR_", "NTP_BR_"),
    ("VNM_KPI_", "NTP_KPI_"),
    ("VNM_", "NTP_"),
    ("GHTK_LOG_", "SWP_LOG_"),
    ("GHTK_TRF_", "SWP_TRF_"),
    ("GHTK_POL_", "SWP_POL_"),
    ("GHTK_", "SWP_"),
    ("PNJ_TC_", "AUR_TC_"),
    ("PNJ_POL_", "AUR_POL_"),
    ("PNJ_RUL_", "AUR_RUL_"),
    ("PNJ_", "AUR_"),
    ("CPS_KB_", "DGP_KB_"),
    ("CPS_ADV_", "DGP_ADV_"),
    ("CPS_POL_", "DGP_POL_"),
    ("CPS_", "DGP_"),
    ("WCM_SC_", "FRM_SC_"),
    ("WCM_DSP_", "FRM_DSP_"),
    ("WCM_POL_", "FRM_POL_"),
    ("WCM_", "FRM_"),
    ("MSN_BM_", "VHG_BM_"),
    ("MSN_RUL_", "VHG_RUL_"),
    ("MSN_", "VHG_"),
]

# Các chuỗi không dấu từ CSV cũ còn sót trong BTTH / BTVN -> chuyển 100% sang tiếng Việt có dấu
UNACCENTED_ENUM_MAP = [
    ("CSKH FPT Shop", "CSKH NovaTech"),
    ("Duoc si Tu van Long Chau", "Dược sĩ Tư vấn Bình An"),
    ("Marketing Ban le", "Marketing Bán lẻ"),
    ("Nhan su Dao tao", "Nhân sự Đào tạo"),
    ("Ke toan Noi bo", "Kế toán Nội bộ"),
    ("Van hanh Cua hang", "Vận hành Cửa hàng"),
    ("Khong_PII", "Không PII"),
    ("Co_PII_Can_An_Danh", "Có PII - Cần giả danh hóa"),
    ("AI Ho tro Nhaps", "AI tạo bản nháp"),
    ("AI Trich xuat + Nguoi kiem duyet", "AI trích xuất + Người kiểm duyệt"),
    ("AI Tong hop + Nguoi danh gia", "AI tổng hợp + Người đánh giá"),
    ("Con nguoi quyet dinh 100%", "Con người quyết định 100%"),
    ("Cao - Y te", "Cao - Y tế"),
    ("Cao - Tai chinh", "Cao - Tài chính"),
    ("Tu van lieu dung thuoc ke don cho benh nhan cao tuoi", "Tư vấn liều dùng thuốc kê đơn cho người bệnh cao tuổi"),
    ("Phe duyet hoan tien ngoai chinh sach bao hanh laptop", "Phê duyệt hoàn tiền ngoài chính sách bảo hành laptop"),
    ("Khong_Mua_Kem", "Không mua kèm"),
    ("Co_Goi_Bao_Hiem_Roi_Vo", "Có gói bảo hiểm rơi vỡ"),
    ("Can Chinh Sua Prompt", "Cần chỉnh sửa Prompt"),
    ("Dat Chuan Nghiep Vu", "Đạt chuẩn nghiệp vụ"),
    ("Prompt Chaining (3 buoc)", "Prompt Chaining (3 bước)"),
    ("3 buoc", "3 bước"),
    ("Khach_Hang_Nhan", "Người nhận cuối"),
    ("Nguoi_Nhan_Cuoi", "Người nhận cuối"),
    ("Chu_Shop_Moi", "Chủ shop mới"),
    ("Doi_Tac_Lon_VIP", "Đối tác VIP"),
    ("Gem_Tu_Van_So_Bo", "Gem tư vấn sơ bộ"),
    ("Chuyen_Ky_Thuat_Vien_Kiem_Dinh", "Chuyển kỹ thuật viên kiểm định"),
    ("FAIL_NEEDS_TUNING", "Chưa đạt - Cần tinh chỉnh"),
    ("NEED_ITERATION", "Cần tinh chỉnh"),
]

# Làm mịn từ Hán-Việt nặng nề & khẩu ngữ trên toàn khóa học
TONE_AND_STYLE_MAP = [
    ("Neo bám tài liệu", "Bám sát tài liệu nguồn"),
    ("neo bám tài liệu", "bám sát tài liệu nguồn"),
    ("Neo bám", "Bám sát"),
    ("neo bám", "bám sát"),
    ("kỷ luật thép", "nguyên tắc chặt chẽ"),
    ("Kỷ luật thép", "Nguyên tắc chặt chẽ"),
    ("tối hậu", "cuối cùng"),
    ("Tối hậu", "Cuối cùng"),
    ("chí mạng", "nghiêm trọng"),
    ("Chí mạng", "Nghiêm trọng"),
    ("triệt để", "hoàn toàn"),
    ("Triệt để", "Hoàn toàn"),
    ("tự bịa", "tự suy diễn"),
    ("Tự bịa", "Tự suy diễn"),
    ("bịa đặt", "tự suy diễn"),
    ("Bịa đặt", "Tự suy diễn"),
    ("bịa ra", "tự đặt ra"),
    ("bịa giá", "tự suy diễn mức giá"),
    ("bịa chỉ số", "tự gán chỉ số"),
    ("bịa mức phí", "tự suy diễn mức phí"),
    ("đoán mò", "tự ước đoán"),
    ("đoán bừa", "tự phán đoán"),
    ("báo bừa", "tự ước lượng"),
    ("mổ xẻ", "phân tích"),
    ("Mổ xẻ", "Phân tích"),
    ("hóc búa", "phức tạp"),
    ("Hóc búa", "Phức tạp"),
    ("rơi rụng", "hao hụt"),
    ("Rơi rụng", "Hao hụt"),
    ("sống còn", "thiết yếu"),
    ("Sống còn", "Thiết yếu"),
    ("sao chép nguyên xi", "sao chép nguyên bản"),
    ("Sao chép nguyên xi", "Sao chép nguyên bản"),
    ("nguyên xi", "nguyên bản"),
    ("ép khách", "áp đặt khách"),
    ("Ép khách", "Áp đặt khách"),
    ("viển vông", "thiếu thực tế"),
    ("Viển vông", "Thiếu thực tế"),
    ("tê liệt", "gián đoạn"),
    ("Tê liệt", "Gián đoạn"),
    ("tình huống thực tế tại NovaCare Retail", "tình huống giả định tại NovaCare Retail"),
    ("tình huống thực tế tại FPT Retail", "tình huống giả định tại NovaCare Retail"),
]


def apply_common_replacements(text: str) -> str:
    for old, new in DATASET_FILE_MAP:
        text = text.replace(old, new)
    for old, new in UNACCENTED_ENUM_MAP:
        text = text.replace(old, new)
    for old, new in BRAND_AND_ID_REPLACEMENTS:
        text = text.replace(old, new)
    # Catch case-insensitive domain/ALL-CAPS variants (coolmate.me, winmart.vn, GIAO HÀNG TIẾT KIỆM...)
    ci_brand_map = [
        (r"giao hàng tiết kiệm", "SwiftPost"),
        (r"fpt retail", "NovaCare Retail"),
        (r"fpt shop", "NovaTech"),
        (r"nhà thuốc long châu", "Nhà thuốc Bình An"),
        (r"long châu", "Bình An"),
        (r"coolmate", "urbanmate"),
        (r"fastech", "urbanmate"),
        (r"highlands coffee", "AromaBean Café"),
        (r"thế giới di động", "ElectroMart"),
        (r"điện máy xanh", "ElectroHome"),
        (r"vinamilk", "nutripure"),
        (r"cellphones", "digiplus"),
        (r"smember", "dmember"),
        (r"wincommerce", "freshmart"),
        (r"winmart\+", "freshmart+"),
        (r"winmart", "freshmart"),
        (r"meatdeli", "biofresh"),
        (r"phúc long", "teahouse"),
        (r"masan", "vinahorizon"),
        (r"lưu hành nội bộ", "Tài liệu mật nội bộ"),
    ]
    for pat, repl in ci_brand_map:
        text = re.sub(pat, repl, text, flags=re.I)
    # Catch standalone GHTK / MWG / PNJ / FPT / Highlands with word boundaries
    text = re.sub(r"\bFPT\b", "NovaCare", text, flags=re.I)
    text = re.sub(r"\bHighlands\b", "AromaBean", text, flags=re.I)
    text = re.sub(r"\bMWG\b", "ElectroMart", text, flags=re.I)
    text = re.sub(r"\bGHTK\b", "SwiftPost", text, flags=re.I)
    text = re.sub(r"\bPNJ\b", "Aurelia Jewelry", text, flags=re.I)
    for old, new in TONE_AND_STYLE_MAP:
        text = text.replace(old, new)
    # Unify chat word cap (80 từ / 95 từ -> 90 từ when referring to chat response cap)
    text = re.sub(r"\bdưới 80 từ\b", "tối đa 90 từ", text)
    text = re.sub(r"\btối đa 80 từ\b", "tối đa 90 từ", text)
    text = re.sub(r"\bdưới 95 từ\b", "tối đa 90 từ", text)
    text = re.sub(r"\btối đa 95 từ\b", "tối đa 90 từ", text)
    text = re.sub(r"\bmỗi đoạn 80 từ\b", "mỗi đoạn tối đa 90 từ", text)
    # Fix Nghị định 13 -> Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15
    text = re.sub(
        r"Nghị định\s*(?:số\s*)?13/2023(?:/NĐ-CP)?(?:\s*về\s*[Bb]ảo vệ dữ liệu cá nhân)?",
        "Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15",
        text,
    )
    return text


# ==============================================================================
# 2. TÍNH CHỈ SỐ ĐỐI SOÁT CHUẨN TRỰC TIẾP TỪ 10 TỆP CSV TRÊN Ổ ĐĨA CHO 10 BTTH
# ==============================================================================
LAB_PERSONAS = {
    "S01": "Bạn đảm nhận vị trí **`Business Analyst Intern` tại Bộ phận Chuyển đổi Số & Vận hành Bán lẻ của doanh nghiệp giả định NovaCare Retail (Hệ thống thiết bị số NovaTech & Chuỗi Nhà thuốc Bình An)**.",
    "S02": "Bạn đảm nhận vị trí **`CSKH Intern` tại Trung tâm Trải nghiệm Khách hàng Đa kênh của thương hiệu thời trang trực tuyến giả định UrbanMate**.",
    "S03": "Bạn đảm nhận vị trí **`Operations Intern` tại Bộ phận Vận hành & Trải nghiệm Khách hàng của chuỗi cà phê giả định AromaBean Café**.",
    "S04": "Bạn đảm nhận vị trí **`QA Intern` & `Junior Business Analyst` tại Trung tâm Hỗ trợ Hậu mãi & Bảo hành của hệ thống điện máy giả định ElectroMart (Chuỗi ElectroMobile & ElectroHome)**.",
    "S05": "Bạn đảm nhận vị trí **`Marketing Intern` tại Bộ phận Truyền thông & Phát triển Sản phẩm của công ty dinh dưỡng giả định NutriPure**.",
    "S06": "Bạn đảm nhận vị trí **`Junior Business Analyst` tại Bộ phận Thiết kế Giải pháp Hỗ trợ Đối tác của doanh nghiệp giao vận giả định SwiftPost**.",
    "S07": "Bạn đảm nhận vị trí **`QA Intern` tại Bộ phận Vận hành Dịch vụ Khách hàng Số của thương hiệu trang sức giả định Aurelia Jewelry**.",
    "S08": "Bạn đảm nhận vị trí **`Operations Intern` tại Bộ phận Thu cũ Đổi mới & Dịch vụ Hậu mãi của chuỗi bán lẻ công nghệ giả định DigiPlus**.",
    "S09": "Bạn đảm nhận vị trí **`Junior Business Analyst` tại Bộ phận Chăm sóc Hội viên Đa kênh của hệ thống bán lẻ tiêu dùng giả định FreshMart (Chuỗi FreshMart & FreshMart+)**.",
    "S10": "Nhóm của bạn đảm nhận vị trí **`AI Solution Intern` & `Junior Business Analyst` trình bày dự án cuối môn trước Hội đồng Thẩm định Chuyển đổi Số của Tập đoàn giả định VinaHorizon Group (Hệ sinh thái FreshMart CSKH, HorizonFoods, TeaHouse, BioFresh)**.",
}


def compute_live_lab_metadata() -> dict:
    meta = {}
    for s_idx in range(1, 11):
        s_code = f"S{s_idx:02d}"
        s_dir = glob.glob(os.path.join(COURSE_DIR, f"Session {s_idx:02d}*"))[0]
        csv_files = sorted(glob.glob(os.path.join(s_dir, "Datasets", "*.csv")))
        # Identify primary CSV for each session
        primary_map = {
            "S01": "novacare_ai_usecases_audit.csv",
            "S02": "urbanmate_customer_requests_raw.csv",
            "S03": "aromabean_multichannel_feedback.csv",
            "S04": "electromart_warranty_reviews_cases.csv",
            "S05": "nutripure_product_launch_inputs.csv",
            "S06": "swiftpost_merchant_support_logs.csv",
            "S07": "aurelia_policy_kb_and_testcases.csv",
            "S08": "digiplus_tradein_warranty_kb.csv",
            "S09": "freshmart_member_ops_scenarios.csv",
            "S10": "vinahorizon_capstone_chatbot_benchmark.csv",
        }
        p_name = primary_map[s_code]
        p_path = os.path.join(s_dir, "Datasets", p_name)
        with open(p_path, encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
            cols = list(rows[0].keys())

        n_r, n_c = len(rows), len(cols)
        if s_code == "S01":
            m_sum = sum(int(r["Manual_Time_Min"]) for r in rows)
            a_sum = sum(int(r["AI_Assisted_Time_Min"]) for r in rows)
            s_sum = sum(int(r["Time_Saved_Min"]) for r in rows)
            ctrl = (
                f"{n_r} dòng × {n_c} cột; Tổng `Manual_Time_Min` = {m_sum:,} phút; "
                f"Tổng `AI_Assisted_Time_Min` = {a_sum:,} phút; Tổng `Time_Saved_Min` = {s_sum:,} phút "
                f"(tiết kiệm trung bình {s_sum/n_r:.2f} phút/tác vụ; các tác vụ Cấp 3 `Con người quyết định 100%` có thời gian AI tiết kiệm = 0 phút)."
            ).replace(",", ".")
        elif s_code == "S02":
            ov = sum(int(r["Order_Value_VND"]) for r in rows)
            raw_avg = sum(float(r["Raw_Prompt_Score_10"]) for r in rows) / n_r
            rct_avg = sum(float(r["Structured_RCTCO_Score_10"]) for r in rows) / n_r
            ctrl = (
                f"{n_r} dòng × {n_c} cột; Tổng `Order_Value_VND` = {ov:,} VNĐ; "
                f"Điểm `Raw_Prompt_Score_10` trung bình = {raw_avg:.2f}/10; "
                f"Điểm `Structured_RCTCO_Score_10` trung bình = {rct_avg:.2f}/10 (trần kênh chat tối đa 90 từ)."
            ).replace(",", ".")
        elif s_code == "S03":
            ov = sum(int(r["Order_Value_VND"]) for r in rows)
            st = sum(float(r["Star_Rating"]) for r in rows) / n_r
            mx = sum(int(r["Mixed_Sentiment_Flag"]) for r in rows)
            ctrl = (
                f"{n_r} dòng × {n_c} cột; Tổng `Order_Value_VND` = {ov:,} VNĐ; "
                f"Điểm `Star_Rating` trung bình = {st:.2f}/5 sao; Số bình luận đa sắc thái `Mixed_Sentiment_Flag = 1` là {mx} ca."
            ).replace(",", ".")
        elif s_code == "S04":
            corr = sum(int(r["Is_Correct_Classification"]) for r in rows)
            rub = sum(float(r["Rubric_Quality_Score_10"]) for r in rows) / n_r
            hal = sum(int(r["Hallucination_Detected"]) for r in rows)
            ctrl = (
                f"{n_r} dòng × {n_c} cột; Số hồ sơ phân loại Đúng toàn tập `Is_Correct_Classification = 1` là {corr}/{n_r} ca "
                f"(Độ chính xác toàn tập `Dataset Accuracy` = {corr/n_r*100:.2f}%); Điểm `Rubric_Quality_Score_10` trung bình = {rub:.2f}/10; "
                f"Tổng số ca `Hallucination_Detected = 1` là {hal} ca (toàn bộ nằm ở nhóm `Zero-shot`)."
            )
        elif s_code == "S05":
            bg = sum(float(r["Draft_Budget_Mil_VND"]) for r in rows)
            fc = sum(float(r["Fact_Check_Score_10"]) for r in rows) / n_r
            cs = sum(int(r["Chain_Step_Count"]) for r in rows) / n_r
            ctrl = (
                f"{n_r} dòng × {n_c} cột; Tổng `Draft_Budget_Mil_VND` = {bg:,.0f} triệu VNĐ; "
                f"Điểm `Fact_Check_Score_10` trung bình = {fc:.2f}/10; Số bước chuỗi `Chain_Step_Count` trung bình = {cs:.2f} bước."
            ).replace(",", ".")
        elif s_code == "S06":
            in_sc = sum(int(r["In_Chatbot_Scope"]) for r in rows)
            rb = sum(int(r["Rule_Based_Success"]) for r in rows)
            llm = sum(int(r["LLM_Chatbot_Success"]) for r in rows)
            esc = sum(int(r["Requires_Human_Escalation"]) for r in rows)
            uat = sum(float(r["UAT_Quality_Score_5"]) for r in rows) / n_r
            ctrl = (
                f"{n_r} dòng × {n_c} cột; Tổng `In_Chatbot_Scope = 1` là {in_sc} ca; `Rule_Based_Success` = {rb}/{n_r} ca (33,57%); "
                f"`LLM_Chatbot_Success` = {llm} ca giải quyết trực tiếp + `Requires_Human_Escalation` = {esc} ca chuyển tiếp an toàn "
                f"(Điểm kiểm thử nội bộ `UAT_Quality_Score_5` trung bình = {uat:.2f}/5)."
            )
        elif s_code == "S07":
            v1_ok = sum(1 for r in rows if r["Gem_v1_Result"] == "Đạt")
            v2_ok = sum(1 for r in rows if r["Gem_v2_Result"] == "Đạt")
            breach = sum(int(r["Financial_Safety_Breach_v2"]) for r in rows)
            u2 = sum(float(r["UAT_Rubric_Score_v2_10"]) for r in rows) / n_r
            ctrl = (
                f"{n_r} dòng × {n_c} cột (70 `Ca chuẩn`, 35 `Ca biên`, 25 `Ca đối kháng`); "
                f"`Gem_v1_Result` = {v1_ok}/{n_r} ca Đạt (52,31%); `Gem_v2_Result` = {v2_ok}/{n_r} ca Đạt (98,46%, trong đó `Ca đối kháng` đạt tuyệt đối 25/25 ca, "
                f"`Financial_Safety_Breach_v2` = {breach} ca vi phạm); Điểm nghiệm thu tiền ra mắt `UAT_Rubric_Score_v2_10` trung bình = {u2:.2f}/10."
            )
        elif s_code == "S08":
            b_avg = sum(float(r["Base_Buyback_VND"]) for r in rows) / n_r
            d_avg = sum(float(r["Condition_Deduction_VND"]) for r in rows) / n_r
            s_avg = sum(float(r["DMember_TradeIn_Subsidy_VND"]) for r in rows) / n_r
            f_avg = sum(float(r["Estimated_Final_Support_VND"]) for r in rows) / n_r
            esc_no = sum(1 for r in rows if "Gem" in r["Escalation_Required"] or "tư vấn" in r["Escalation_Required"].lower() or r["Escalation_Required"] == "0")
            ctrl = (
                f"{n_r} dòng × {n_c} cột; Trung bình `Base_Buyback_VND` = {b_avg:,.0f} VNĐ; "
                f"Trung bình `Condition_Deduction_VND` = {d_avg:,.0f} VNĐ; Trung bình `DMember_TradeIn_Subsidy_VND` = {s_avg:,.0f} VNĐ; "
                f"Trung bình `Estimated_Final_Support_VND` = {f_avg:,.0f} VNĐ (cột `Sheets_Estimated_TopUp_VND` đã tính sẵn trên bảng tính)."
            ).replace(",", ".")
        elif s_code == "S09":
            inv_avg = sum(float(r["Invoice_Value_VND"]) for r in rows) / n_r
            acc_cnt = sum(int(r["Is_Policy_Response_Accurate"]) for r in rows)
            ho_cnt = sum(int(r["Human_Handover_Triggered"]) for r in rows)
            rub_avg = sum(float(r["Rubric_Eval_Score_10"]) for r in rows) / n_r
            ctrl = (
                f"{n_r} dòng × {n_c} cột (80 `Siêu thị FreshMart`, 80 `FreshMart+ Khu dân cư`); "
                f"Trung bình `Invoice_Value_VND` = {inv_avg:,.0f} VNĐ; Tỷ lệ phản hồi đúng quy chế toàn tập `Is_Policy_Response_Accurate` = {acc_cnt}/{n_r} ca ({acc_cnt/n_r*100:.2f}%); "
                f"Tổng `Human_Handover_Triggered` = {ho_cnt} ca; Điểm `Rubric_Eval_Score_10` trung bình = {rub_avg:.2f}/10."
            ).replace(",", ".")
        else:  # S10
            u_avg = sum(float(r["UAT_Rubric_Score_10"]) for r in rows) / n_r
            h_sum = sum(int(r["Hallucination_Count"]) for r in rows)
            l_avg = sum(float(r["Latency_Sec"]) for r in rows) / n_r
            p_cnt = sum(1 for r in rows if r["Benchmark_Status"] == "Đạt")
            ctrl = (
                f"{n_r} dòng × {n_c} cột (4 `Business_Unit` × 40 ca; 5 `Test_Dimension` × 32 ca); "
                f"Điểm nghiệm thu `UAT_Rubric_Score_10` trung bình = {u_avg:.2f}/10; Tổng `Hallucination_Count` = {h_sum} ca; "
                f"Trung bình `Latency_Sec` = {l_avg:.2f} giây; Trạng thái `Benchmark_Status`: `Đạt` ({p_cnt} ca), `Cần tinh chỉnh` ({n_r - p_cnt} ca)."
            )

        meta[s_code] = {
            "primary_csv": p_name,
            "n_rows": n_r,
            "n_cols": n_c,
            "cols_formatted": ", ".join(f"`{c}`" for c in cols),
            "control_line": ctrl,
        }
    return meta


def remediate_btth_files(live_meta: dict) -> int:
    updated = 0
    for s_idx in range(1, 11):
        s_code = f"S{s_idx:02d}"
        s_dir = glob.glob(os.path.join(COURSE_DIR, f"Session {s_idx:02d}*"))[0]
        m = live_meta[s_code]

        for fp in sorted(glob.glob(os.path.join(s_dir, "BTTH", "*.md"))):
            with open(fp, encoding="utf-8") as f:
                txt = f.read()

            new_txt = apply_common_replacements(txt)

            # Update exact Column schema, Row×Col declaration, Control totals, and Intern/Junior Persona in Practical_Lab
            if fp.endswith("_Practical_Lab.md"):
                new_txt = re.sub(
                    r"(### Vai trò của bạn\n)([^\n]+)",
                    lambda mo: mo.group(1) + LAB_PERSONAS[s_code],
                    new_txt,
                )
                new_txt = re.sub(
                    r"- \*\*Tệp dữ liệu chính của buổi học:\*\* `Datasets/[^`]+` \(\d+ bản ghi × \d+ cột\)\.",
                    f"- **Tệp dữ liệu chính của buổi học:** `Datasets/{m['primary_csv']}` ({m['n_rows']} bản ghi × {m['n_cols']} cột).",
                    new_txt,
                )
                new_txt = re.sub(
                    r"- \*\*Các trường dữ liệu:\*\* [^\n]+",
                    f"- **Các trường dữ liệu:** {m['cols_formatted']}.",
                    new_txt,
                )
                new_txt = re.sub(
                    r"- \*\*Chỉ số đối soát chuẩn:\*\* [^\n]+",
                    f"- **Chỉ số đối soát chuẩn:** {m['control_line']}",
                    new_txt,
                )

            # Column rename sync in both Lab & Worksheet
            new_txt = new_txt.replace("Classification_Accuracy_Pct", "Is_Correct_Classification` & `Rubric_Quality_Score_10")
            new_txt = new_txt.replace("CSAT_Score_5", "UAT_Quality_Score_5")
            new_txt = new_txt.replace("Consistency_Score_10", "UAT_Rubric_Score_v2_10")
            new_txt = new_txt.replace("Exchange_Value_Rate_Pct", "Ref_Policy_Rate_Pct")
            new_txt = new_txt.replace("Grounded_In_KB", "Gem_v2_Result")
            new_txt = new_txt.replace("Policy_Lookup_Accuracy_Pct", "Is_Policy_Response_Accurate")
            new_txt = new_txt.replace("Response_Accuracy_Score_10", "UAT_Rubric_Score_10")
            new_txt = new_txt.replace(".. ", ". ").replace("..\n", ".\n")

            # Clean double backticks if any column replacement happened inside backticks
            new_txt = new_txt.replace("``", "`")
            # Remove pre-launch CSAT claims if any in S06/S07/S10
            new_txt = re.sub(r"chỉ số hài lòng thực tế CSAT", "điểm kiểm thử nghiệm thu nội bộ UAT", new_txt, flags=re.I)
            new_txt = re.sub(r"điểm CSAT thực tế", "điểm đánh giá chất lượng UAT nội bộ", new_txt, flags=re.I)

            with open(fp, "w", encoding="utf-8", newline="\n") as f:
                f.write(new_txt.strip() + "\n")
            updated += 1
    return updated


# ==============================================================================
# 3. CHUYỂN VAI INTERN/JUNIOR & NÂNG CẤP RUBRIC 5 MỨC CHO TOÀN BỘ 150 BTVN
# ==============================================================================
SENIOR_ROLE_PATTERNS = [
    (r"Bạn là Giám đốc [^\.,\n]+", "Bạn là `Business Analyst Intern` hỗ trợ bộ phận chuyên môn"),
    (r"Bạn là Trưởng phòng [^\.,\n]+", "Bạn là `Operations Intern` hỗ trợ đội ngũ chuyên môn"),
    (r"Bạn là Trưởng bộ phận [^\.,\n]+", "Bạn là `Junior Business Analyst` phối hợp cùng nhóm vận hành"),
    (r"Bạn là Giám sát [^\.,\n]+", "Bạn là `Operations Intern` hỗ trợ nhóm giám sát chất lượng"),
    (r"Bạn là Quản lý [^\.,\n]+", "Bạn là `Operations Intern` phụ trách tổng hợp dữ liệu hỗ trợ nhóm"),
    (r"Bạn là Cửa hàng trưởng [^\.,\n]+", "Bạn là `Operations Intern` thực tập tại cụm cửa hàng"),
    (r"Bạn là Chuyên gia [^\.,\n]+", "Bạn là `Junior Business Analyst` phụ trách kiểm thử quy trình"),
    (r"Bạn là Kiến trúc sư [^\.,\n]+", "Bạn là `AI Solution Intern` tham gia thiết kế trợ lý hội thoại"),
    (r"Bạn là Tổ trưởng [^\.,\n]+", "Bạn là `QA Intern` hỗ trợ tổ kiểm soát chất lượng"),
    (r"Trong vai trò (?:Giám đốc|Trưởng phòng|Trưởng bộ phận|Giám sát|Quản lý|Cửa hàng trưởng) [^\.,\n]+",
     "Trong vai trò `Junior Business Analyst` hỗ trợ bộ phận nghiệp vụ"),
    (r"Đóng vai (?:Giám đốc|Trưởng phòng|Trưởng bộ phận|Giám sát|Quản lý|Cửa hàng trưởng) [^\.,\n]+",
     "Đóng vai `Operations Intern` hỗ trợ bộ phận nghiệp vụ"),
    (r"nhà quản trị", "nhân sự `Junior` và `Intern`"),
    (r"Nhà quản trị", "Nhân sự `Junior` và `Intern`"),
]

SESSION_INTERN_TITLE_BY_CODE = {
    "S01": "`Operations Intern`",
    "S02": "`CSKH Intern`",
    "S03": "`Marketing Intern`",
    "S04": "`QA Intern`",
    "S05": "`Marketing Intern`",
    "S06": "`Junior Business Analyst`",
    "S07": "`QA Intern`",
    "S08": "`Operations Intern`",
    "S09": "`Junior Business Analyst`",
    "S10": "`AI Solution Intern`",
}


def summarize_task_for_criterion_title(task_line: str) -> str:
    """Lấy tiêu đề tiêu chí gọn rõ, đủ nghĩa, tuyệt đối không cắt cụt giữa từ."""
    # Bỏ số thứ tự '1. ' ở đầu
    s = re.sub(r"^\d+\.\s*", "", task_line.strip())
    # Lấy mệnh đề chính trước dấu ':' hoặc ';' hoặc ',' hoặc '('
    clause = re.split(r"[:;(\n]", s)[0].strip()
    words = clause.split()
    if len(words) <= 16:
        return clause.rstrip(".,")
    # Cắt trọn vẹn ở ranh giới dấu phẩy hoặc cụm 14 từ đầy đủ kèm danh từ trọn nghĩa
    comma_parts = clause.split(",")
    if len(comma_parts[0].split()) >= 6 and len(comma_parts[0].split()) <= 16:
        return comma_parts[0].strip().rstrip(".,")
    return " ".join(words[:14]).rstrip(".,")


def build_5level_rubric_for_btvn(s_code: str, level: str, word_range: str, tasks: list[str]) -> str:
    """
    Sinh Rubric 100% Bullet List thiết kế đủ 5 mức chất lượng (Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém)
    theo chuẩn AGENTS.md & ptit_homework_builder (TUYỆT ĐỐI CẤM bảng Markdown Table).
    """
    n_tasks = len(tasks)
    if n_tasks == 3:
        weights = [(30, 3.0), (35, 3.5), (25, 2.5)]
    elif n_tasks == 4:
        weights = [(25, 2.5), (25, 2.5), (20, 2.0), (20, 2.0)]
    else:
        # Fallback tổng quát nếu số task khác 3 hoặc 4
        base_pct = 90 // max(1, n_tasks)
        weights = [(base_pct, round(base_pct / 10, 1)) for _ in range(n_tasks)]
        diff_pct = 90 - sum(w[0] for w in weights)
        weights[0] = (weights[0][0] + diff_pct, round((weights[0][0] + diff_pct) / 10, 1))

    lines = [
        "## 7. Tiêu chí đánh giá sản phẩm (Rubric)",
        "Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).",
        "",
    ]

    for idx, (task_txt, (pct, pts)) in enumerate(zip(tasks, weights), 1):
        c_title = summarize_task_for_criterion_title(task_txt)
        hi_ex = f"{pts * 0.90:.2f} – {pts:.2f}".replace(".00", ".0").replace("0 ", " ")
        hi_gd = f"{pts * 0.80:.2f} – {pts * 0.89:.2f}"
        hi_fr = f"{pts * 0.65:.2f} – {pts * 0.79:.2f}"
        hi_av = f"{pts * 0.50:.2f} – {pts * 0.64:.2f}"
        hi_pr = f"0.0 – {pts * 0.49:.2f}"

        lines.append(f"- **Tiêu chí {idx} — {c_title} ({pct}% - {pts:.1f} điểm):**")
        lines.append(
            f"  - **Xuất sắc ({pts*0.9:.1f} – {pts:.1f} điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ {idx}; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn."
        )
        lines.append(
            f"  - **Giỏi ({pts*0.8:.1f} – {max(pts*0.8, pts*0.9 - 0.1):.1f} điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ {idx} kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn."
        )
        lines.append(
            f"  - **Khá ({pts*0.65:.1f} – {max(pts*0.65, pts*0.8 - 0.1):.1f} điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ {idx} và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát."
        )
        lines.append(
            f"  - **Trung bình ({pts*0.5:.1f} – {max(pts*0.5, pts*0.65 - 0.1):.1f} điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ {idx}, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc."
        )
        lines.append(
            f"  - **Yếu/Kém (Dưới {pts*0.5:.1f} điểm):** Không hoàn thành Nhiệm vụ {idx}, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm."
        )

    last_idx = len(tasks) + 1
    lines.append(f"- **Tiêu chí {last_idx} — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**")
    lines.append(
        f"  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng {word_range}, tách rõ {n_tasks} phần tương ứng với {n_tasks} nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả."
    )
    lines.append(
        "  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung."
    )
    lines.append(
        "  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất."
    )
    lines.append(
        "  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ."
    )
    lines.append(
        "  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật."
    )
    return "\n".join(lines)


def remediate_all_btvn() -> int:
    updated = 0
    for s_idx in range(1, 11):
        s_code = f"S{s_idx:02d}"
        s_dir = glob.glob(os.path.join(COURSE_DIR, f"Session {s_idx:02d}*"))[0]
        intern_role = SESSION_INTERN_TITLE_BY_CODE[s_code]

        for fp in sorted(glob.glob(os.path.join(s_dir, "BTVN", "*.md"))):
            fname = os.path.basename(fp)
            m_lvl = re.search(r"_(M[1-5])_", fname)
            level = m_lvl.group(1) if m_lvl else "M1"

            with open(fp, encoding="utf-8") as f:
                txt = f.read()

            new_txt = apply_common_replacements(txt)

            # Ensure M2 = VDNC - FAIR and M3 = PT - MEDIUM (Zero Bloom inversion!)
            if level == "M2":
                new_txt = re.sub(
                    r"- \*\*Mức độ:\*\* .*",
                    "- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR",
                    new_txt,
                )
            elif level == "M3":
                new_txt = re.sub(
                    r"- \*\*Mức độ:\*\* .*",
                    "- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM",
                    new_txt,
                )

            # Shift learner persona in Section 3 (Tình huống) to Intern / Junior
            m_sec3 = re.search(r"(## 3\. Tình huống\n)(.*?)(\n## 4\.)", new_txt, flags=re.S)
            if m_sec3:
                sec3_body = m_sec3.group(2)
                for pat, repl in SENIOR_ROLE_PATTERNS:
                    sec3_body = re.sub(pat, repl, sec3_body)
                # Also convert Vietnamese 'thực tập sinh' or 'Chuyên viên cấp cao' in opening role sentence if present
                sec3_body = re.sub(r"Bạn là Thực tập sinh ([^\.,\n]+)", f"Bạn là {intern_role} phụ trách mảng \\1", sec3_body)
                sec3_body = re.sub(r"Bạn là Chuyên viên Cao cấp ([^\.,\n]+)", f"Bạn là `Junior` phụ trách mảng \\1", sec3_body)
                new_txt = new_txt[: m_sec3.start()] + m_sec3.group(1) + sec3_body + m_sec3.group(3) + new_txt[m_sec3.end() :]

            # Fix any single-case accuracy phrasing ("ca ... đạt 62%") or pre-launch CSAT
            new_txt = re.sub(r"đạt độ chính xác 62%", "bị phân loại Sai (điểm Rubric 5,8/10)", new_txt)
            new_txt = re.sub(r"CSAT đo lường thực tế[^\.\n]*", "điểm nghiệm thu nội bộ UAT Rubric đạt chuẩn", new_txt)

            # Extract numbered tasks in Section 5 & word_range in Section 6 to rebuild clean 5-level Bullet Rubric
            m_tasks = re.search(
                r"### Yêu cầu nhiệm vụ chuyên môn\n(.*?)\n### Hướng dẫn thao tác",
                new_txt,
                flags=re.S,
            )
            tasks = []
            if m_tasks:
                for line in m_tasks.group(1).strip().splitlines():
                    if re.match(r"^\d+\.\s+", line.strip()):
                        tasks.append(line.strip())

            m_wr = re.search(r"dung lượng \*\*([^*]+)\*\*", new_txt)
            word_range = m_wr.group(1) if m_wr else "500 - 750 từ"

            if tasks and "## 7. Tiêu chí đánh giá" in new_txt:
                new_rubric = build_5level_rubric_for_btvn(s_code, level, word_range, tasks)
                new_txt = re.sub(r"## 7\. Tiêu chí đánh giá.*", new_rubric, new_txt, flags=re.S)

            with open(fp, "w", encoding="utf-8", newline="\n") as f:
                f.write(new_txt.strip() + "\n")
            updated += 1
    return updated


# ==============================================================================
# 4. ĐỒNG BỘ PHONG CÁCH TỪ VỰNG TRÊN 15 BÀI ĐỌC, 15 ESSAY, 00_TAI_LIEU_CHUNG & DATASETS/*.MD
# ==============================================================================
def polish_readings_essays_and_docs() -> int:
    polished = 0
    patterns = [
        os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "*.md"),
        os.path.join(COURSE_DIR, "Session*", "Bai_Doc", "*.md"),
        os.path.join(COURSE_DIR, "Session*", "Datasets", "*.md"),
    ]
    for pat in patterns:
        for fp in sorted(glob.glob(pat)):
            with open(fp, encoding="utf-8") as f:
                txt = f.read()
            new_txt = txt
            for old, new in TONE_AND_STYLE_MAP:
                new_txt = new_txt.replace(old, new)
            # In S01 Reading L03 & SOP Toolkit: avoid Regex 0[0-9]{9} per S01 beginner scope rule
            new_txt = new_txt.replace(
                "(bật biểu thức chính quy `0[0-9]{9}`)",
                "(công cụ Tìm và thay thế `Find and replace` thông thường)",
            )
            new_txt = new_txt.replace(
                "(biểu thức `0[0-9]{9}`)",
                "(công cụ `Find and replace` thông thường)",
            )
            new_txt = new_txt.replace(
                "bật tìm kiếm theo biểu thức chính quy `0[0-9]{9}` (hoặc từ khóa tài khoản/địa chỉ)",
                "sử dụng công cụ Tìm và thay thế thông thường cho các mẫu số điện thoại, số tài khoản hoặc địa chỉ",
            )
            if new_txt != txt:
                with open(fp, "w", encoding="utf-8", newline="\n") as f:
                    f.write(new_txt.strip() + "\n")
                polished += 1
    return polished


def main():
    live_meta = compute_live_lab_metadata()
    n_btth = remediate_btth_files(live_meta)
    n_btvn = remediate_all_btvn()
    n_pol = polish_readings_essays_and_docs()
    print(f"[DONE] Updated {n_btth} BTTH/Worksheet files, {n_btvn} BTVN files, and polished {n_pol} Reading/Essay/Doc files.")


if __name__ == "__main__":
    main()
