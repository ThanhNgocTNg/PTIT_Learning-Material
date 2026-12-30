# -*- coding: utf-8 -*-
"""
course_spec.py
Single Source of Truth for MKT101 - Digital Marketing (Syllabus Ver 2)
Course Structure: 12 Sessions (5 Theory, 7 Practice / Assessment)
12 Lessons across 5 Theory Sessions:
  - S01: 2 Lessons (L01, L02)
  - S03: 2 Lessons (L01, L02)
  - S05: 3 Lessons (L01, L02, L03)
  - S09: 3 Lessons (L01, L02, L03)
  - S11: 2 Lessons (L01, L02)
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os

BASE_DIR = str(REPO_ROOT)
COURSE_DIR = os.path.join(BASE_DIR, "Học liệu đầu ra", "QTKD K26", "MKT101 - Digital Marketing")
BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")
SYLLABUS_FILE = os.path.join(BASE_DIR, "learning_material", "documents", "MKT101 - Digital Marketing - Syllabus Ver 2.xlsx")

SESSIONS = [
    {
        "num": 1,
        "code": "S01",
        "title": "Tổng quan về Digital Marketing và tư duy Marketing số",
        "folder_name": "Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số",
        "type": "LT",
        "enterprise": "Coolmate",
        "clo": "CLO1",
        "lessons": [
            {
                "num": 1,
                "code": "L01",
                "title": "Khái niệm, vai trò và hệ sinh thái Digital Marketing (POEM)",
                "topics": [
                    "Bản chất Digital Marketing và sự khác biệt cốt lõi so với Marketing truyền thống",
                    "3 vai trò thực tiễn của Digital Marketing trong kinh doanh số (Tiếp cận, Chuyển đổi, Dữ liệu)",
                    "Hệ sinh thái Digital Marketing theo mô hình POEM (Paid - Owned - Earned Media) và rủi ro phụ thuộc 1 kênh"
                ]
            },
            {
                "num": 2,
                "code": "L02",
                "title": "Hành trình khách hàng số và Điểm chạm (Touchpoint)",
                "topics": [
                    "Hành trình khách hàng số theo mô hình 5A (Nhận biết - Thu hút - Tìm hiểu - Hành động - Ủng hộ) và Khoảnh khắc tìm kiếm ZMOT",
                    "Phân biệt rõ Kênh (Channel) và Điểm chạm (Touchpoint) trong trải nghiệm đa kênh",
                    "Kết nối Hành trình khách hàng với Phễu Marketing chuẩn xuyên suốt môn học (TOFU - MOFU - BOFU)"
                ]
            }
        ]
    },
    {
        "num": 2,
        "code": "S02",
        "title": "Phân tích doanh nghiệp và bối cảnh thị trường số",
        "folder_name": "Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số",
        "type": "TH",
        "enterprise": "Biti's Hunter & Ananas",
        "clo": "CLO2",
        "tools": "Google Search, Similarweb (bản miễn phí), Meta Ad Library, Google Sheets/Excel",
        "lessons": []
    },
    {
        "num": 3,
        "code": "S03",
        "title": "Khách hàng mục tiêu và hành vi trong môi trường số",
        "folder_name": "Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số",
        "type": "LT",
        "enterprise": "Highlands Coffee",
        "clo": "CLO2",
        "lessons": [
            {
                "num": 1,
                "code": "L01",
                "title": "Phân khúc và lựa chọn Khách hàng mục tiêu trên môi trường số",
                "topics": [
                    "Ôn nhanh tiêu chí phân khúc nền tảng & Trọng tâm phân khúc theo Hành vi số (nền tảng sử dụng, hành vi tìm kiếm, tương tác)",
                    "Khung 3 tiêu chí đơn giản để chọn 01 nhóm Khách hàng mục tiêu khả thi cho dự án"
                ]
            },
            {
                "num": 2,
                "code": "L02",
                "title": "Nhu cầu, Pain Point và Hành vi tìm kiếm thông tin trực tuyến",
                "topics": [
                    "Khái niệm Nhu cầu và 4 nhóm Điểm đau (Pain Points: Tài chính, Tiện lợi, Trải nghiệm, Quy trình) của khách hàng số",
                    "Cách nhận diện nhu cầu và băn khoăn tìm kiếm qua Google Trends và Google Search (Autocomplete, People Also Ask)"
                ]
            }
        ]
    },
    {
        "num": 4,
        "code": "S04",
        "title": "Xây dựng Customer Persona và Customer Journey",
        "folder_name": "Session 04 - Xây dựng Customer Persona và Customer Journey",
        "type": "TH",
        "enterprise": "The Coffee House",
        "clo": "CLO2",
        "tools": "Google Sheets/Excel, Lark Suite",
        "lessons": []
    },
    {
        "num": 5,
        "code": "S05",
        "title": "Mục tiêu, định hướng và chiến lược Digital Marketing",
        "folder_name": "Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing",
        "type": "LT",
        "enterprise": "VinFast",
        "clo": "CLO3",
        "lessons": [
            {
                "num": 1,
                "code": "L01",
                "title": "Thiết lập Mục tiêu Digital Marketing theo nguyên tắc SMART",
                "topics": [
                    "Nguyên tắc SMART trong Digital Marketing và sự liên kết với mục tiêu kinh doanh",
                    "3 nhóm mục tiêu Digital Marketing phổ biến gắn với các tầng Phễu (Xây dựng nhận biết thương hiệu, Thu hút khách hàng tiềm năng, Thúc đẩy doanh số)",
                    "Cách viết câu mục tiêu SMART chuẩn hóa cho chiến dịch số"
                ]
            },
            {
                "num": 2,
                "code": "L02",
                "title": "Đề xuất giá trị (Value Proposition) và Phễu Marketing (TOFU - MOFU - BOFU)",
                "topics": [
                    "Đề xuất giá trị (Value Proposition) và khớp nối Pain Relievers/Gain Creators với nỗi đau khách hàng",
                    "Mô hình Phễu Marketing chuẩn xuyên suốt môn học: TOFU (Đỉnh phễu) - MOFU (Giữa phễu) - BOFU (Đáy phễu)",
                    "Xác định Thông điệp cốt lõi (Key Message) bám sát Đề xuất giá trị và dẫn dắt khách hàng qua từng tầng phễu"
                ]
            },
            {
                "num": 3,
                "code": "L03",
                "title": "Định vị thương hiệu số (Digital Positioning)",
                "topics": [
                    "Khái niệm Định vị trong môi trường số và phân biệt Điểm tương đồng (POP) với Điểm khác biệt (POD)",
                    "Công thức tuyên bố định vị thương hiệu số (Positioning Statement)",
                    "Chuyển hóa định vị thành định hướng truyền thông nhất quán trên các kênh số"
                ]
            }
        ]
    },
    {
        "num": 6,
        "code": "S06",
        "title": "Xây dựng chiến lược kênh Digital Marketing",
        "folder_name": "Session 06 - Xây dựng chiến lược kênh Digital Marketing",
        "type": "TH",
        "enterprise": "Shopee",
        "clo": "CLO3",
        "tools": "Google Search, Meta Ad Library, Google Sheets/Excel",
        "lessons": []
    },
    {
        "num": 7,
        "code": "S07",
        "title": "Xây dựng Content Strategy và Social Media Plan",
        "folder_name": "Session 07 - Xây dựng Content Strategy và Social Media Plan",
        "type": "TH",
        "enterprise": "ShopeeFood",
        "clo": "CLO3",
        "tools": "Google Sheets/Excel, Canva, TikTok Creative Center",
        "lessons": []
    },
    {
        "num": 8,
        "code": "S08",
        "title": "Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)",
        "folder_name": "Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)",
        "type": "DG",
        "enterprise": "Đồ án giữa môn (Project Chặng 1)",
        "clo": "CLO5",
        "tools": "Google Slides/Canva, Master Project Workbook, Lark Suite",
        "lessons": []
    },
    {
        "num": 9,
        "code": "S09",
        "title": "Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing",
        "folder_name": "Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing",
        "type": "LT",
        "enterprise": "Thế Giới Di Động",
        "clo": "CLO1, CLO4",
        "lessons": [
            {
                "num": 1,
                "code": "L01",
                "title": "Vai trò Website và Tiêu chuẩn trải nghiệm cơ bản",
                "topics": [
                    "Vai trò trung tâm của Website trong hệ sinh thái số (Hub kết nối các kênh POEM)",
                    "3 tiêu chuẩn trải nghiệm người dùng cơ bản (Tốc độ tải trang, Thân thiện di động, Cấu trúc điều hướng rõ ràng)",
                    "Cách bố trí Call-to-Action (CTA) hiệu quả trên trang chủ và trang sản phẩm"
                ]
            },
            {
                "num": 2,
                "code": "L02",
                "title": "Ý định tìm kiếm (Search Intent) và SEO On-page cơ bản",
                "topics": [
                    "Ý định tìm kiếm (Search Intent) và 4 nhóm intent phổ biến (Thông tin, Điều hướng, Thương mại, Giao dịch)",
                    "Phân biệt SEO (Tối ưu tìm kiếm tự nhiên) và Google Ads (Quảng cáo tìm kiếm trả phí)",
                    "Các yếu tố SEO On-page cơ bản người làm Marketing cần nắm (Title tag, Meta description, Heading H1-H2, Từ khóa chính, Tối ưu thẻ Alt hình ảnh)"
                ]
            },
            {
                "num": 3,
                "code": "L03",
                "title": "Thiết kế cấu trúc Landing Page định hướng chuyển đổi",
                "topics": [
                    "Khái niệm Landing Page và sự khác biệt cốt lõi so với Website đa năng",
                    "Cấu trúc Landing Page chuyển đổi 5 khối cơ bản (Tiêu đề & Hero Banner, Lợi ích cốt lõi & Tính năng, Bằng chứng xã hội Social Proof, Bảng giá/Ưu đãi, Form đăng ký & CTA nổi bật)",
                    "Các lỗi phổ biến khiến Landing Page có tỷ lệ thoát cao và cách khắc phục"
                ]
            }
        ]
    },
    {
        "num": 10,
        "code": "S10",
        "title": "Thiết kế kế hoạch Digital Marketing (Action Plan)",
        "folder_name": "Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)",
        "type": "TH",
        "enterprise": "CellphoneS",
        "clo": "CLO4",
        "tools": "Google Sheets/Excel, Lark Suite",
        "lessons": []
    },
    {
        "num": 11,
        "code": "S11",
        "title": "Đo lường hiệu quả và tối ưu Digital Marketing",
        "folder_name": "Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing",
        "type": "LT",
        "enterprise": "Google Merchandise Store (GA4 Demo)",
        "clo": "CLO1, CLO5",
        "lessons": [
            {
                "num": 1,
                "code": "L01",
                "title": "Hệ thống chỉ số đo lường cốt lõi trong Digital Marketing",
                "topics": [
                    "3 nhóm chỉ số đo lường cơ bản gắn với 3 tầng Phễu TOFU - MOFU - BOFU (Tiếp cận: Reach, Impression; Tương tác/Lưu lượng: Traffic, CTR, Engagement Rate; Chuyển đổi & Chi phí: Conversion Rate - CR, CPC, CPA/CPL)",
                    "Phân biệt Chỉ số phù phiếm (Vanity Metrics) và Chỉ số hành động (Actionable Metrics)"
                ]
            },
            {
                "num": 2,
                "code": "L02",
                "title": "Đọc dữ liệu cơ bản trên GA4 và Tối ưu theo Phễu",
                "topics": [
                    "Cách truy cập và đọc 2 báo cáo cốt lõi trên GA4 Demo Account (Acquisition - Nguồn lưu lượng & Engagement - Tương tác người dùng)",
                    "Nhận diện điểm rớt phễu (Drop-off) qua bảng dữ liệu mẫu đơn giản",
                    "Quy trình 3 bước tối ưu cơ bản (Đọc số liệu -> Xác định điểm nghẽn -> Đề xuất 1-2 hành động cải thiện)"
                ]
            }
        ]
    },
    {
        "num": 12,
        "code": "S12",
        "title": "Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan",
        "folder_name": "Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan",
        "type": "TH",
        "enterprise": "Final Digital Marketing Plan (Tổng kết môn)",
        "clo": "CLO4, CLO5",
        "tools": "Google Slides/Canva, Master Project Workbook (Google Sheets/Excel), Lark Suite",
        "lessons": []
    }
]
