# -*- coding: utf-8 -*-
"""
AI101 - AI Foundation: Single Source of Truth Curriculum Specification
Sử dụng hệ thống 10 Doanh nghiệp Hư cấu chuyên nghiệp (Phương án 1A) nhằm đảm bảo
tính chuẩn mực học thuật, tránh gán ghép chính sách/sự cố giả định cho công ty thật.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

BASE_DIR = str(REPO_ROOT)
COURSE_DIR = os.path.join(BASE_DIR, "Học liệu đầu ra", "QTKD K26", "AI101 - AI Foundation")

CLOS = {
    "CLO1": "Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.",
    "CLO2": "Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.",
    "CLO3": "Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.",
    "CLO4": "Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.",
    "CLO5": "Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.",
}

SESSIONS = [
    {
        "num": 1,
        "code": "S01",
        "folder": "Session 01 - Tổng quan về AI tạo sinh",
        "title": "Tổng quan về AI tạo sinh",
        "type": "LT",
        "clos": ["CLO1", "CLO5"],
        "enterprise": "NovaCare Retail",
        "enterprise_full": "Công ty Cổ phần Bán lẻ NovaCare (doanh nghiệp giả định vận hành chuỗi công nghệ NovaTech & Nhà thuốc Bình An)",
        "dataset_csv": "novacare_ai_usecases_audit.csv",
        "comp_csv": "novacare_tickets_pii_drill.csv",
        "pack_md": "novacare_supplier_invoices_multimodal_pack.md",
        "lessons": [
            {"num": 1, "code": "L01", "h1": "Lesson 1: Tổng quan về AI và Generative AI", "title": "Tổng quan về AI và Generative AI"},
            {"num": 2, "code": "L02", "h1": "Lesson 2: Ứng dụng AI trong doanh nghiệp", "title": "Ứng dụng AI trong doanh nghiệp"},
            {"num": 3, "code": "L03", "h1": "Lesson 3: Làm quen với Google Gemini", "title": "Làm quen với Google Gemini"},
        ],
    },
    {
        "num": 2,
        "code": "S02",
        "folder": "Session 02 - Tư duy Prompting cơ bản",
        "title": "Tư duy Prompting cơ bản",
        "type": "LT",
        "clos": ["CLO2", "CLO5"],
        "enterprise": "UrbanMate",
        "enterprise_full": "Công ty Cổ phần Thời trang Số UrbanMate (thương hiệu thời trang thương mại điện tử D2C giả định)",
        "dataset_csv": "urbanmate_customer_requests_raw.csv",
        "comp_csv": "urbanmate_b2b_and_product_specs.csv",
        "pack_md": "urbanmate_messy_ops_policy_notes.md",
        "lessons": [
            {"num": 1, "code": "L01", "h1": "Lesson 1: Tư duy giao tiếp với AI", "title": "Tư duy giao tiếp với AI"},
            {"num": 2, "code": "L02", "h1": "Lesson 2: Cấu trúc của một Prompt hiệu quả", "title": "Cấu trúc của một Prompt hiệu quả"},
            {"num": 3, "code": "L03", "h1": "Lesson 3: Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt", "title": "Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt"},
        ],
    },
    {
        "num": 3,
        "code": "S03",
        "folder": "Session 03 - Thực hành Prompting cơ bản",
        "title": "Thực hành Prompting cơ bản",
        "type": "TH",
        "clos": ["CLO2", "CLO5"],
        "enterprise": "AromaBean Café",
        "enterprise_full": "Chuỗi Cà phê & Trà Văn phòng AromaBean Café (doanh nghiệp F&B giả định)",
        "dataset_csv": "aromabean_multichannel_feedback.csv",
        "comp_csv": "aromabean_store_ops_reconciliation.csv",
        "pack_md": "aromabean_menu_sop_and_promo_briefs.md",
        "lessons": [],
    },
    {
        "num": 4,
        "code": "S04",
        "folder": "Session 04 - Kỹ thuật Prompting nâng cao",
        "title": "Kỹ thuật Prompting nâng cao",
        "type": "LT",
        "clos": ["CLO2", "CLO3"],
        "enterprise": "ElectroMart",
        "enterprise_full": "Công ty Cổ phần Bán lẻ Điện máy ElectroMart (hệ thống giả định gồm chuỗi ElectroMobile & ElectroHome)",
        "dataset_csv": "electromart_warranty_reviews_cases.csv",
        "comp_csv": "electromart_catalog_and_installment_messy.csv",
        "pack_md": "electromart_warranty_policy_reference_pack.md",
        "lessons": [
            {"num": 1, "code": "L01", "h1": "Lesson 1: Các kỹ thuật Prompting", "title": "Các kỹ thuật Prompting"},
            {"num": 2, "code": "L02", "h1": "Lesson 2: Phân rã bài toán và thiết kế chuỗi Prompt", "title": "Phân rã bài toán và thiết kế chuỗi Prompt"},
            {"num": 3, "code": "L03", "h1": "Lesson 3: Đánh giá và tối ưu Prompt", "title": "Đánh giá và tối ưu Prompt"},
        ],
    },
    {
        "num": 5,
        "code": "S05",
        "folder": "Session 05 - Thực hành Prompting nâng cao",
        "title": "Thực hành Prompting nâng cao",
        "type": "TH",
        "clos": ["CLO2", "CLO3", "CLO5"],
        "enterprise": "NutriPure",
        "enterprise_full": "Công ty Cổ phần Thực phẩm & Dinh dưỡng NutriPure (doanh nghiệp FMCG giả định)",
        "dataset_csv": "nutripure_product_launch_inputs.csv",
        "comp_csv": "nutripure_survey_kpi_and_horeca.csv",
        "pack_md": "nutripure_nutrition_and_ad_compliance_pack.md",
        "lessons": [],
    },
    {
        "num": 6,
        "code": "S06",
        "folder": "Session 06 - Tổng quan và thiết kế AI Chatbot",
        "title": "Tổng quan và thiết kế AI Chatbot",
        "type": "LT",
        "clos": ["CLO4", "CLO5"],
        "enterprise": "SwiftPost",
        "enterprise_full": "Công ty Cổ phần Giao vận Số SwiftPost (doanh nghiệp bưu chính thương mại điện tử giả định)",
        "dataset_csv": "swiftpost_merchant_support_logs.csv",
        "comp_csv": "swiftpost_shipping_tariff_and_sla_rules.csv",
        "pack_md": "swiftpost_legacy_bot_failure_transcripts.md",
        "lessons": [
            {"num": 1, "code": "L01", "h1": "Lesson 1: Tổng quan về AI Chatbot", "title": "Tổng quan về AI Chatbot"},
            {"num": 2, "code": "L02", "h1": "Lesson 2: Tư duy thiết kế AI Chatbot", "title": "Tư duy thiết kế AI Chatbot"},
            {"num": 3, "code": "L03", "h1": "Lesson 3: Xây dựng Instructions cho AI Chatbot", "title": "Xây dựng Instructions cho AI Chatbot"},
        ],
    },
    {
        "num": 7,
        "code": "S07",
        "folder": "Session 07 - Xây dựng AI Chatbot với Gemini Gems",
        "title": "Xây dựng AI Chatbot với Gemini Gems",
        "type": "LT",
        "clos": ["CLO3", "CLO4", "CLO5"],
        "enterprise": "Aurelia Jewelry",
        "enterprise_full": "Công ty Cổ phần Trang sức & Đá quý Aurelia (hệ thống bán lẻ trang sức giả định)",
        "dataset_csv": "aurelia_policy_kb_and_testcases.csv",
        "comp_csv": "aurelia_vip_and_exchange_rules_detail.csv",
        "pack_md": "aurelia_raw_uncleaned_policy_drafts.md",
        "lessons": [
            {"num": 1, "code": "L01", "h1": "Lesson 1: Xây dựng chatbot với Gemini Gems", "title": "Xây dựng chatbot với Gemini Gems"},
            {"num": 2, "code": "L02", "h1": "Lesson 2: Xây dựng Knowledge Base cho Chatbot", "title": "Xây dựng Knowledge Base cho Chatbot"},
            {"num": 3, "code": "L03", "h1": "Lesson 3: Kiểm thử và tối ưu Chatbot", "title": "Kiểm thử và tối ưu Chatbot"},
        ],
    },
    {
        "num": 8,
        "code": "S08",
        "folder": "Session 08 - Thực hành xây dựng AI Chatbot cơ bản",
        "title": "Thực hành xây dựng AI Chatbot cơ bản",
        "type": "TH",
        "clos": ["CLO3", "CLO4", "CLO5"],
        "enterprise": "DigiPlus",
        "enterprise_full": "Hệ thống Bán lẻ Thiết bị Công nghệ DigiPlus (chuỗi bán lẻ điện thoại & máy tính giả định)",
        "dataset_csv": "digiplus_tradein_warranty_kb.csv",
        "comp_csv": "digiplus_upgrade_and_adversarial_cases.csv",
        "pack_md": "digiplus_warranty_and_tradein_policy_pack.md",
        "lessons": [],
    },
    {
        "num": 9,
        "code": "S09",
        "folder": "Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot",
        "title": "Thực hành giải quyết bài toán kinh doanh với AI Chatbot",
        "type": "TH",
        "clos": ["CLO3", "CLO4", "CLO5"],
        "enterprise": "FreshMart",
        "enterprise_full": "Hệ thống Siêu thị & Cửa hàng Tiện lợi FreshMart / FreshMart+ (chuỗi bán lẻ tiêu dùng giả định)",
        "dataset_csv": "freshmart_member_ops_scenarios.csv",
        "comp_csv": "freshmart_o2o_and_b2b_disputes.csv",
        "pack_md": "freshmart_business_case_kb_raw_pack.md",
        "lessons": [],
    },
    {
        "num": 10,
        "code": "S10",
        "folder": "Session 10 - Thực hành cuối môn",
        "title": "Thực hành cuối môn",
        "type": "TH",
        "clos": ["CLO1", "CLO2", "CLO3", "CLO4", "CLO5"],
        "enterprise": "VinaHorizon Group",
        "enterprise_full": "Tập đoàn Tiêu dùng & Bán lẻ Đa ngành VinaHorizon (hệ sinh thái giả định gồm FreshMart, HorizonFoods, TeaHouse, BioFresh)",
        "dataset_csv": "vinahorizon_capstone_chatbot_benchmark.csv",
        "comp_csv": "vinahorizon_4bu_calculation_tables.csv",
        "pack_md": "vinahorizon_4bu_official_policy_packs.md",
        "lessons": [],
    },
]
