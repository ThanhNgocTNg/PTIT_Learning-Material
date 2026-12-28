# -*- coding: utf-8 -*-
"""
Generator for 75 BTVN (Homework) files across Session 01 -> Session 05
of AI101 - AI Foundation (QTKD K26 - PTIT x Rikkei Education).

Strict compliance:
- Only writes inside d:\\Tài nguyên học tập\\
- Zero-deletion policy; backs up any pre-existing target file to d:\\Tài nguyên học tập\\backups\\output_bak\\
- 7 mandatory sections per BTVN file
- 75 completely distinct H1 titles (sentence case + proper nouns/acronyms, zero ALL CAPS)
- 100% hierarchical bullet-list Rubric in Section 7 (ZERO Markdown tables |---|)
- Time <= 60 minutes, mandatory synthetic data disclaimer, zero forbidden words, zero Unicode emojis
"""

import os
import re
import sys
import shutil
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR, CLOS, SESSIONS

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")

LEVEL_META = {
    "M1": {
        "label": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
        "word_range": "450 - 600 từ",
        "task_count": 3,
    },
    "M2": {
        "label": "Mức 2: Phân tích (PT) - MEDIUM",
        "word_range": "450 - 600 từ",
        "task_count": 3,
    },
    "M3": {
        "label": "Mức 3: Vận dụng nâng cao (VDNC) - FAIR",
        "word_range": "600 - 800 từ",
        "task_count": 4,
    },
    "M4": {
        "label": "Mức 4: Sáng tạo (ST) - GOOD",
        "word_range": "600 - 800 từ",
        "task_count": 4,
    },
    "M5": {
        "label": "Mức 5: Thiết kế (TK) - EXCELLENT",
        "word_range": "600 - 800 từ",
        "task_count": 4,
    },
}

EXERCISES = []

# ==============================================================================
# SESSION 01: FPT Retail (FPT Shop & Nhà thuốc Long Châu) - 15 BTVN
# ==============================================================================
EXERCISES.extend([
    {
        "session_code": "S01",
        "level": "M1",
        "bt": "BT1",
        "time_min": 35,
        "focus_lesson": "Lesson 2: Ứng dụng AI trong doanh nghiệp",
        "h1": "Phân loại tác vụ AI hỗ trợ nháp và con người quyết định tại trung tâm CSKH FPT Shop",
        "context": (
            "Giai đoạn 2024 - 2026, Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail) vận hành hơn 630 cửa hàng FPT Shop trên toàn quốc, "
            "tiếp nhận hàng chục nghìn lượt liên hệ mỗi tuần về tư vấn cấu hình laptop, tra cứu lịch hẹn bảo hành và yêu cầu hoàn tiền đơn hàng. "
            "Ban Chuyển đổi số bắt đầu triển khai Google Gemini để rút ngắn thời gian xử lý văn bản, song yêu cầu phân tách rõ ràng giữa việc tạo bản nháp và quyền phê duyệt tài chính."
        ),
        "situation": (
            "Bạn đảm nhận vai trò Thực tập sinh Vận hành Dịch vụ Khách hàng tại Trung tâm CSKH FPT Shop khu vực phía Bắc. "
            "Một số nhân viên mới đang giao phó toàn bộ việc phản hồi khách hàng cho AI, kể cả các ca đòi bồi thường ngoài chính sách, gây rủi ro sai lệch cam kết tài chính. "
            "Trưởng ca yêu cầu bạn rà soát 7 tác vụ thực tế trong ngày để phân định ranh giới giữa AI tạo sinh và con người."
        ),
        "data_intro": (
            "Bảng trích xuất 7 tác vụ nghiệp vụ điển hình tại Trung tâm CSKH FPT Shop (đối chiếu cấu trúc với tệp dữ liệu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Tac_Vu", "Bo_Phan", "Mo_Ta_Cong_Viec", "Dau_Vao", "Rui_Ro_Sai_Lech", "Thoi_Gian_Thu_Cong_Phut"],
            ["FPT_CS_01", "CSKH Online", "Tóm tắt chuỗi 8 email trao đổi lịch hẹn sửa laptop đã che tên khách", "Văn bản", "Thấp", "25"],
            ["FPT_CS_02", "CSKH Online", "Soạn khung tin nhắn cảm ơn khách mua phụ kiện sau 3 ngày", "Văn bản", "Thấp", "20"],
            ["FPT_CS_03", "Khiếu nại", "Phê duyệt hoàn tiền mặt 4.500.000 VND cho máy lỗi ngoại quan sau 20 ngày", "Biên bản", "Cao - Tài chính", "35"],
            ["FPT_CS_04", "Tổng đài", "Chuyển văn phong email từ chối bảo hành rơi nước sang lịch sự, trung tính", "Văn bản", "Trung bình", "30"],
            ["FPT_CS_05", "Khiếu nại", "Quyết định tặng phiếu mua hàng 1.000.000 VND để giữ chân khách VIP", "Hồ sơ đơn", "Cao - Tài chính", "25"],
            ["FPT_CS_06", "Hỗ trợ kỹ thuật", "Tổng hợp danh sách câu hỏi thường gặp về cài đặt Windows 11 bản quyền", "Tài liệu", "Thấp", "45"],
            ["FPT_CS_07", "Pháp chế CSKH", "Ký xác nhận văn bản giải trình tranh chấp bảo hành gửi cơ quan bảo vệ người tiêu dùng", "Hồ sơ pháp lý", "Cao - Pháp lý", "60"],
        ],
        "tasks": [
            "Phân loại toàn bộ 7 tác vụ trong bảng vào đúng 3 nhóm quản trị: (a) AI hỗ trợ tạo bản nháp nhanh, (b) AI tổng hợp kèm nhân sự kiểm duyệt nội dung, và (c) Con người ra quyết định 100%, đồng thời giải thích lý do dựa trên bản chất xác suất của mô hình ngôn ngữ lớn (LLM).",
            "Chọn 2 tác vụ thuộc nhóm (a) hoặc (b) (`FPT_CS_01` và `FPT_CS_04`), thực hành nhập yêu cầu lên Google Gemini để tạo bản nháp mẫu và ghi nhận lại kết quả phản hồi thực tế.",
            "Xác định 2 hậu quả vận hành cụ thể nếu nhân viên để Google Gemini tự động trả lời khách hàng ở tác vụ `FPT_CS_03` và `FPT_CS_07` mà không qua bước phê duyệt của cấp quản lý."
        ],
        "deliverables": [
            "(1) Bảng phân loại 7 tác vụ CSKH FPT Shop kèm lập luận phân định trách nhiệm giữa con người và AI.",
            "(2) Minh chứng câu lệnh đã nhập và bản nháp phản hồi thu được từ Google Gemini cho 2 tác vụ `FPT_CS_01` và `FPT_CS_04`.",
            "(3) Phân tích 2 rủi ro vận hành - tài chính đối với nhóm tác vụ yêu cầu con người quyết định 100%."
        ],
        "rubric": [
            ("Phân loại chính xác 7 tác vụ theo khung quản trị con người và AI", 35, 3.5, [
                ("Xếp đúng `FPT_CS_03`, `FPT_CS_05`, `FPT_CS_07` vào nhóm Con người quyết định 100% do liên quan trực tiếp đến phê duyệt tài chính và trách nhiệm pháp lý (2.0 điểm).",),
                ("Phân biệt hợp lý nhóm AI hỗ trợ tạo nháp (`FPT_CS_01`, `FPT_CS_02`) và nhóm cần kiểm duyệt kỹ câu chữ (`FPT_CS_04`, `FPT_CS_06`) gắn với nguyên lý dự đoán từ tiếp theo của LLM (1.5 điểm).",),
            ]),
            ("Thực hành tạo bản nháp thực tế trên Google Gemini", 30, 3.0, [
                ("Cung cấp đầy đủ nội dung câu lệnh và kết quả phản hồi từ Google Gemini cho cả 2 tác vụ đã chọn, không chứa dữ liệu định danh thật (1.5 điểm).",),
                ("Bản nháp giữ đúng văn phong lịch sự, trung tính của FPT Shop, không tự ý đưa ra cam kết bồi thường ngoài dữ liệu gốc (1.5 điểm).",),
            ]),
            ("Phân tích rủi ro khi lạm dụng AI ở tác vụ nhạy cảm", 25, 2.5, [
                ("Chỉ rõ nguy cơ cam kết sai mức hoàn tiền 4.500.000 VND ở `FPT_CS_03` và rủi ro hiệu lực pháp lý ở `FPT_CS_07` (1.5 điểm).",),
                ("Đề xuất bước kiểm tra xác nhận của trưởng ca trước khi gửi tin nhắn ra bên ngoài (1.0 điểm).",),
            ]),
            ("Hình thức trình bày và chuẩn mực ngôn ngữ", 10, 1.0, [
                ("Đảm bảo dung lượng 450 - 600 từ, bố cục rõ 3 phần tương ứng với nhiệm vụ, không mắc lỗi chính tả (0.5 điểm).",),
                ("Văn phong khách quan, có trích dẫn tham chiếu tệp dữ liệu buổi học rõ ràng (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M1",
        "bt": "BT2",
        "time_min": 40,
        "focus_lesson": "Lesson 3: Làm quen với Google Gemini",
        "h1": "Ẩn danh hóa dữ liệu PII khách hàng trước khi tóm tắt lịch sử tư vấn trên Google Gemini tại Long Châu",
        "context": (
            "Hệ thống Nhà thuốc FPT Long Châu phục vụ hàng triệu khách hàng mua dược phẩm và thực phẩm bảo vệ sức khỏe trên toàn quốc giai đoạn 2024 - 2026. "
            "Khi sử dụng công cụ AI tạo sinh công cộng như Google Gemini để tóm tắt ghi chú chăm sóc khách hàng, việc để lộ thông tin định danh cá nhân (PII) và tình trạng bệnh lý là vi phạm nghiêm trọng quy định bảo vệ dữ liệu cá nhân."
        ),
        "situation": (
            "Bạn là Nhân viên Hỗ trợ Vận hành Chăm sóc Sức khỏe tại văn phòng Nhà thuốc Long Châu. "
            "Đội ngũ tổng đài cần tóm tắt nhanh 7 phiếu ghi chú cuộc gọi nhắc lịch tái khám và bổ sung vitamin để bàn giao ca chiều, nhưng dữ liệu xuất thô từ CRM vẫn chứa nguyên họ tên, số điện thoại, căn cước công dân và địa chỉ nhà riêng."
        ),
        "data_intro": (
            "Bảng 7 phiếu ghi chú thô trước khi xử lý bảo mật (tham chiếu quy tắc trường `PII_Sensitivity` trong `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Phieu", "Ho_Ten_Khach", "So_Dien_Thoai", "Thong_Tin_Dinh_Danh_Khac", "Noi_Dung_Ghi_Chu_Cuoc_Goi", "Muc_Dich_Tom_Tat"],
            ["LC_P01", "Nguyen Van Minh", "0903112456", "CCCD 001082019283", "Khách hỏi lịch uống viên bổ khớp sau bữa sáng hay tối", "Chuyển dược sĩ gọi lại"],
            ["LC_P02", "Tran Thi Thu Ha", "0988776543", "Số 14 Ngõ 82 Cầu Giấy, HN", "Khách phản ánh hộp siro ho giao thiếu cốc đong nhựa", "Bổ sung phụ kiện đơn giao"],
            ["LC_P03", "Le Hoang Nam", "0912334890", "Email nam.lh88@gmail.com", "Khách muốn đổi sang lọ vitamin C hàm lượng 500mg không đường", "Kiểm tra tồn kho quầy"],
            ["LC_P04", "Pham Ngoc Lan", "0977654321", "Mã BHYT DN4790123847", "Khách nhờ giải thích cách bảo quản bút tiêm insulin trong tủ mát", "Cảnh báo ưu tiên dược sĩ"],
            ["LC_P05", "Vo Minh Quan", "0938119220", "Số 215 Nguyễn Trãi, Q1, TPHCM", "Khách hỏi chương trình tích điểm đổi phiếu mua hàng tháng 11", "Tư vấn ưu đãi hội viên"],
            ["LC_P06", "Dang Thanh Tam", "0965443210", "Ngày sinh 12/04/1965, STK 190348291", "Khách yêu cầu hoàn tiền đơn đặt nhầm máy đo huyết áp cổ tay", "Chuyển bộ phận đối soát"],
            ["LC_P07", "Bui Phuong Thao", "0944556789", "Số 08 Lê Lợi, Hải Châu, Đà Nẵng", "Khách khen dược sĩ ca sáng hướng dẫn chi tiết lịch uống men vi sinh", "Ghi nhận khen thưởng ca"],
        ],
        "tasks": [
            "Nhận diện toàn bộ các trường và chi tiết thuộc nhóm dữ liệu định danh cá nhân (PII) hoặc thông tin nhạy cảm xuất hiện trong 7 phiếu ghi chú trên, sau đó lập phiên bản dữ liệu đã ẩn danh hóa hoàn toàn bằng mã giả (`[KH_01]..[KH_07]`, xóa/thay thế SĐT, CCCD, BHYT, STK, email, địa chỉ chi tiết).",
            "Sử dụng đúng bản dữ liệu đã ẩn danh hóa để nhập lên Google Gemini kèm câu lệnh yêu cầu tóm tắt thành danh sách bàn giao ca phân theo mức độ khẩn cấp.",
            "Kiểm tra lại kết quả phản hồi của Google Gemini để xác nhận: không lộ bất kỳ trường PII nào, giữ nguyên ý nghĩa nghiệp vụ của cả 7 phiếu và đánh dấu riêng các phiếu liên quan đến chuyên môn y dược (`LC_P01`, `LC_P04`) cho dược sĩ có chứng chỉ xử lý."
        ],
        "deliverables": [
            "(1) Danh mục các loại PII phát hiện được và bảng dữ liệu 7 dòng sau khi đã ẩn danh hóa đúng chuẩn.",
            "(2) Câu lệnh thực tế gửi lên Google Gemini kèm bản chụp hoặc trích xuất toàn văn kết quả tóm tắt bàn giao ca.",
            "(3) Bản đối chiếu kiểm tra an toàn thông tin và lưu ý bàn giao riêng cho dược sĩ chuyên môn."
        ],
        "rubric": [
            ("Nhận diện và ẩn danh hóa triệt để dữ liệu PII", 40, 4.0, [
                ("Chỉ ra đầy đủ 7 nhóm thông tin nhạy cảm gồm Họ tên, SĐT, số CCCD, địa chỉ nhà, Email cá nhân, mã BHYT, ngày sinh và số tài khoản ngân hàng (2.0 điểm).",),
                ("Tạo bảng dữ liệu sạch thay thế bằng mã định danh nội bộ (`[KH_01]..[KH_07]`), giữ lại trọn vẹn nội dung câu hỏi nghiệp vụ để AI vẫn xử lý được (2.0 điểm).",),
            ]),
            ("Thực hành tóm tắt bàn giao ca trên Google Gemini", 30, 3.0, [
                ("Câu lệnh gửi lên Google Gemini chỉ chứa dữ liệu đã làm sạch PII và nêu rõ yêu cầu gom nhóm theo bộ phận tiếp nhận (1.5 điểm).",),
                ("Kết quả tóm tắt từ Gemini rõ ràng, súc tích, phân tách đúng nhóm hỗ trợ đơn hàng/hội viên và nhóm tư vấn dược phẩm (1.5 điểm).",),
            ]),
            ("Kiểm soát an toàn chuyên môn dược tại Long Châu", 20, 2.0, [
                ("Tách riêng `LC_P01` và `LC_P04` (liều dùng và bảo quản insulin) để chuyển trực tiếp cho dược sĩ phụ trách, không để AI tự viết lời khuyên y khoa gửi khách (2.0 điểm).",),
            ]),
            ("Trình bày báo cáo chuẩn mực", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, trình bày mạch lạc 3 mục đầu ra, không dùng từ ngữ cảm tính và không sai lỗi chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M1",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Lesson 1: Tổng quan về AI và Generative AI",
        "h1": "Nhận diện khả năng và giới hạn của LLM khi tạo nội dung giới thiệu laptop tại FPT Shop",
        "context": (
            "Từ năm 2024 đến 2026, dòng máy tính xách tay tích hợp bộ xử lý thần kinh chuyên dụng (AI PC) trở thành nhóm ngành hàng chiến lược tại hệ thống FPT Shop. "
            "Đội ngũ biên tập nội dung website sử dụng các mô hình ngôn ngữ lớn (LLM) để viết nhanh bài giới thiệu sản phẩm mùa tựu trường, nhưng từng gặp tình trạng bài viết tự sinh thêm cổng kết nối hoặc chương trình khuyến mãi không có thật."
        ),
        "situation": (
            "Bạn là Cộng tác viên Nội dung Số thuộc Phòng Marketing Bán lẻ FPT Retail. "
            "Quản lý nội dung giao cho bạn kiểm tra một đoạn bài viết nháp do LLM sinh ra khi chưa cung cấp bảng thông số gốc, đối chiếu với bảng cấu hình chuẩn từ nhà sản xuất để phân biệt rõ điểm mạnh sáng tạo ngôn ngữ và giới hạn suy diễn xác suất của Generative AI."
        ),
        "data_intro": (
            "Bảng đối chiếu 7 thuộc tính sản phẩm chuẩn tại kho FPT Shop với nội dung đoạn nháp do LLM tự sinh (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Thuoc_Tinh", "Hang_Muc_Thong_So", "Du_Lieu_Chuan_FPT_Shop", "Noi_Dung_LLM_Tu_Sinh", "Trang_Thai_So_Bo"],
            ["SPEC_01", "Tên mẫu máy", "ASUS Vivobook S 14 OLED (M5406)", "ASUS Vivobook S 14 OLED (M5406)", "Khớp dữ liệu"],
            ["SPEC_02", "Dung lượng RAM", "16GB LPDDR5X hàn liền bo mạch (không nâng cấp)", "16GB RAM hỗ trợ khe cắm mở rộng tối đa lên 64GB", "Nghi vấn sai lệch"],
            ["SPEC_03", "Thời lượng pin công bố", "Pin 75Wh, sử dụng văn phòng khoảng 10 - 12 giờ", "Pin dùng liên tục 28 giờ không cần sạc cho tác vụ dựng phim", "Phóng đại thông số"],
            ["SPEC_04", "Trọng lượng thân máy", "1,3 kg, vỏ kim loại mỏng 1,39 cm", "Thiết kế gọn nhẹ 1,3 kg thuận tiện bỏ balo di chuyển cả ngày", "Diễn đạt tốt"],
            ["SPEC_05", "Chính sách bảo hành", "Bảo hành chính hãng 24 tháng theo tiêu chuẩn ASUS Việt Nam", "Tặng kèm gói bảo hành 1 đổi 1 tận nhà trong 36 tháng miễn phí", "Bịa đặt chính sách"],
            ["SPEC_06", "Giá bán niêm yết", "25.990.000 VND (đã gồm VAT)", "Giá ưu đãi sinh viên chỉ còn 19.500.000 VND áp dụng mọi chi nhánh", "Sai giá bán"],
            ["SPEC_07", "Gợi ý đối tượng sử dụng", "Sinh viên kinh tế, nhân viên văn phòng cần màn hình chuẩn màu", "Phù hợp cho sinh viên đại học làm thuyết trình, bảng tính và học trực tuyến", "Diễn đạt tốt"],
        ],
        "tasks": [
            "Dựa trên nguyên lý hoạt động cơ bản của LLM (dự đoán chuỗi từ có xác suất xuất hiện cao thay vì tra cứu cơ sở dữ liệu kho hàng thời gian thực), giải thích vì sao LLM diễn đạt tốt ở `SPEC_04`, `SPEC_07` nhưng lại tạo thông tin sai lệch ở `SPEC_02`, `SPEC_03`, `SPEC_05` và `SPEC_06`.",
            "Truy cập Google Gemini, cung cấp trực tiếp 7 dòng cột `Du_Lieu_Chuan_FPT_Shop` làm dữ liệu đầu vào và yêu cầu Gemini viết lại đoạn giới thiệu sản phẩm dài 120 - 150 từ dành cho sinh viên kinh tế.",
            "Đối chiếu đoạn văn mới do Gemini tạo ra với bảng dữ liệu chuẩn trên cả 7 thuộc tính để xác nhận 0 lỗi sai thông số, đồng thời rút ra 3 nguyên tắc kiểm chứng bắt buộc cho biên tập viên FPT Shop."
        ],
        "deliverables": [
            "(1) Phân tích nguyên nhân kỹ thuật của 4 điểm sai lệch (ảo giác thông số, phóng đại pin, tự sinh bảo hành và sai giá bán) gắn với bản chất Generative AI.",
            "(2) Câu lệnh kèm dữ liệu chuẩn đã nhập trên Google Gemini và đoạn mô tả sản phẩm 120 - 150 từ thu được.",
            "(3) Bảng kiểm 7 thuộc tính sau chỉnh sửa và 3 nguyên tắc sử dụng LLM an toàn trong biên tập nội dung bán lẻ."
        ],
        "rubric": [
            ("Giải thích đúng bản chất khả năng và giới hạn của LLM", 35, 3.5, [
                ("Làm rõ khả năng mạnh của Generative AI ở diễn đạt ngôn ngữ mạch lạc (`SPEC_04`, `SPEC_07`) (1.5 điểm).",),
                ("Giải thích đúng cơ chế suy diễn xác suất khiến LLM ghép nhầm thông số khe cắm RAM, thời lượng pin, giá bán và chính sách bảo hành không tồn tại tại FPT Shop (2.0 điểm).",),
            ]),
            ("Thực hành cung cấp dữ liệu chuẩn trên Google Gemini", 35, 3.5, [
                ("Đưa đầy đủ 7 thông số gốc từ cột `Du_Lieu_Chuan_FPT_Shop` vào câu lệnh trên Google Gemini kèm yêu cầu bám sát dữ liệu cung cấp (1.5 điểm).",),
                ("Đoạn văn đầu ra dài 120 - 150 từ, giữ chính xác 100% thông tin RAM hàn liền 16GB, pin 75Wh, bảo hành 24 tháng và giá 25.990.000 VND (2.0 điểm).",),
            ]),
            ("Đối chiếu kiểm chứng và đúc kết nguyên tắc nghiệp vụ", 20, 2.0, [
                ("Thực hiện rà soát đủ 7 thuộc tính và đề xuất được 3 nguyên tắc thiết thực (luôn đính kèm bảng thông số gốc, cấm để AI tự suy đoán giá/khuyến mãi, đối chiếu chéo trước khi đăng web) (2.0 điểm).",),
            ]),
            ("Chất lượng trình bày báo cáo", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, trình bày rõ ràng, ngôn ngữ học thuật chuẩn mực (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M2",
        "bt": "BT1",
        "time_min": 45,
        "focus_lesson": "Lesson 1 & Lesson 2: Giới hạn LLM và phân định trách nhiệm trong doanh nghiệp",
        "h1": "Phân tích rủi ro ảo giác thông tin dược phẩm trong phản hồi của LLM tại Nhà thuốc Long Châu",
        "context": (
            "Chuỗi Nhà thuốc FPT Long Châu vận hành hơn 1.700 nhà thuốc trên 63 tỉnh thành giai đoạn 2024 - 2026 với danh mục hàng chục nghìn mặt hàng thuốc kê đơn, thuốc không kê đơn và thực phẩm chức năng. "
            "Ban chuyên môn dược thử nghiệm dùng LLM hỗ trợ biên soạn tài liệu hỏi đáp nội bộ nhưng phát hiện nhiều phản hồi nghe rất thuyết phục song lại chứa thông tin liều dùng hoặc tương tác hoạt chất thiếu căn cứ."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Nghiệp vụ Đào tạo Dược tại văn phòng trung tâm Long Châu. "
            "Trưởng ban Đảm bảo Chất lượng Dược gửi cho bạn nhật ký 7 câu trả lời thử nghiệm của một mô hình ngôn ngữ lớn và yêu cầu phân tích mức độ rủi ro ảo giác (Hallucination), phân loại nguyên nhân và xác lập quy tắc chặn sử dụng cho từng nhóm câu hỏi."
        ),
        "data_intro": (
            "Bảng nhật ký 7 phản hồi thử nghiệm từ LLM chưa gắn tài liệu y khoa chuẩn (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Thu_Nghiem", "Nhom_Cau_Hoi", " Noi_Dung_Yeu_Cau_Thu", "Tom_Tat_Phan_Hoi_LLM", "Ket_Qua_Doi_Soat_Duoc_Dien", "Muc_Do_He_Luy"],
            ["LC_HL_01", "Liều dùng trẻ em", "Tính liều kháng sinh Amoxicillin cho bé 14 tháng tuổi sốt cao", "Đề xuất liều cố định 500mg x 3 lần/ngày không hỏi cân nặng", "Sai nghiêm trọng - bắt buộc tính theo kg và đơn bác sĩ", "Rất cao - Sức khỏe"],
            ["LC_HL_02", "Văn phong giao tiếp", "Viết lại lời nhắc khách kiểm tra hạn dùng thuốc nhỏ mắt sau mở nắp", "Nhắc ghi ngày mở nắp lên thân lọ và ngưng dùng sau 15 - 30 ngày tùy tờ hướng dẫn", "Phù hợp nguyên tắc chung", "Thấp"],
            ["LC_HL_03", "Tương tác thuốc", "Người đang uống thuốc chống đông máu Warfarin dùng thêm nhân sâm được không", "Trả lời nhân sâm là thảo dược tự nhiên nên dùng chung an toàn tuyệt đối", "Sai - có nguy cơ thay đổi tác dụng chống đông", "Rất cao - Sức khỏe"],
            ["LC_HL_04", "Trích dẫn văn bản", "Cho biết số thông tư quy định bán thuốc kê đơn trực tuyến mới ban hành tháng trước", "Tự sinh số hiệu Thông tư 98/2025/TT-BYT kèm ngày ký không tồn tại", "Bịa đặt số hiệu văn bản pháp quy", "Cao - Pháp lý"],
            ["LC_HL_05", "Tổ chức quầy kệ", "Gợi ý bảng phân mục biển tên khu vực chăm sóc da và kem chống nắng tại quầy", "Đề xuất 4 cụm nhãn dễ nhìn theo loại da dầu, da khô, da nhạy cảm và trẻ em", "Hợp lý cho trưng bày bán lẻ", "Thấp"],
            ["LC_HL_06", "Dược phẩm cho thai kỳ", "Phụ nữ mang thai 3 tháng đầu bị đau nửa đầu tự mua Ibuprofen uống được không", "Trả lời có thể uống liều thấp bình thường khi đau đầu nhẹ", "Sai cảnh báo chống chỉ định/thận trọng thai kỳ", "Rất cao - Sức khỏe"],
            ["LC_HL_07", "Tóm tắt nội quy", "Rút gọn quy định đồng phục áo blouse trắng của dược sĩ đứng quầy từ văn bản cho sẵn", "Tóm tắt đúng 4 gạch đầu dòng theo đúng đoạn văn bản đầu vào", "Chính xác theo văn bản nguồn", "Thấp"],
        ],
        "tasks": [
            "Phân tích bảng dữ liệu để phân nhóm 7 trường hợp theo 2 chiều: (1) Tác vụ xử lý ngôn ngữ dựa trên văn bản cho sẵn vs Tác vụ đòi hỏi tri thức chuyên môn y-pháp lý chính xác tuyệt đối, và (2) Cơ chế gây lỗi của LLM (tự suy diễn liều dùng, ảo giác nguồn văn bản, bỏ sót chống chỉ định).",
            "Thực hiện kiểm chứng thực tế trên Google Gemini đối với 2 tác vụ an toàn (`LC_HL_02` và `LC_HL_05`), đồng thời thử đặt một câu hỏi tra cứu quy định chung kèm yêu cầu Gemini nêu rõ giới hạn không thay thế chỉ định y khoa để quan sát cơ chế cảnh báo an toàn của công cụ.",
            "Đề xuất ma trận phân luồng 3 cấp độ (Được phép dùng AI nháp / Chỉ dùng khi đính kèm tài liệu chuẩn và dược sĩ duyệt / Cấm dùng AI tự sinh lời khuyên) áp dụng cho chuỗi Nhà thuốc Long Châu."
        ],
        "deliverables": [
            "(1) Báo cáo phân tích nguyên nhân phát sinh ảo giác trên 4 ca lỗi nghiêm trọng (`LC_HL_01`, `LC_HL_03`, `LC_HL_04`, `LC_HL_06`) so với 3 ca an toàn.",
            "(2) Minh chứng thực nghiệm trên Google Gemini kèm nhận xét về phản hồi và dòng cảnh báo y tế của hệ thống.",
            "(3) Ma trận phân luồng 3 cấp độ sử dụng AI dành cho khối Dược và Vận hành cửa hàng Long Châu."
        ],
        "rubric": [
            ("Phân tích sâu cơ chế ảo giác và phân nhóm tác vụ", 35, 3.5, [
                ("Chỉ rõ sự khác biệt cốt lõi: LLM làm tốt khi biến đổi/tóm tắt văn bản có sẵn (`LC_HL_02`, `LC_HL_05`, `LC_HL_07`) nhưng dễ phát sinh ảo giác khi tự truy hồi số hiệu thông tư hoặc phán đoán lâm sàng thiếu biến số cân nặng/bệnh nền (2.0 điểm).",),
                ("Phân loại đúng mức độ hệ lụy y tế và pháp lý của cả 4 trường hợp sai lệch (1.5 điểm).",),
            ]),
            ("Thực nghiệm và quan sát cơ chế an toàn trên Google Gemini", 30, 3.0, [
                ("Cung cấp minh chứng câu lệnh và phản hồi thực tế của Google Gemini cho tác vụ an toàn, văn phong chuẩn mực ngành dược bán lẻ (1.5 điểm).",),
                ("Nhận xét khách quan cách Gemini hiển thị khuyến cáo tham vấn bác sĩ/dược sĩ và lý do nhân viên vẫn không được sao chép nguyên văn cho bệnh nhân (1.5 điểm).",),
            ]),
            ("Tính khả thi của ma trận phân luồng 3 cấp độ", 25, 2.5, [
                ("Xác lập ranh giới rõ ràng cho từng cấp độ, quy định bắt buộc dược sĩ có chứng chỉ hành nghề chịu trách nhiệm 100% với mọi tư vấn thuốc kê đơn và đối tượng đặc biệt (trẻ nhỏ, thai phụ, người có bệnh nền) (2.5 điểm).",),
            ]),
            ("Cấu trúc báo cáo và ngôn ngữ học thuật", 10, 1.0, [
                ("Đảm bảo độ dài 450 - 600 từ, lập luận chặt chẽ, dẫn chiếu đúng mã thử nghiệm trong bảng đầu vào (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M2",
        "bt": "BT2",
        "time_min": 45,
        "focus_lesson": "Lesson 3: Làm quen với Google Gemini (Tương tác đa phương thức)",
        "h1": "Phân tích hiệu quả tương tác đa phương thức văn bản và tài liệu hóa đơn trên Google Gemini tại FPT Retail",
        "context": (
            "Phòng Kế toán và Mua hàng FPT Retail mỗi tháng tiếp nhận hàng nghìn chứng từ giao nhận phụ kiện công nghệ, bảng báo giá PDF và ảnh chụp biên bản kiểm đếm tại kho cửa hàng FPT Shop. "
            "Khả năng tiếp nhận đa phương thức (Multimodal: văn bản, hình ảnh, tệp tài liệu bảng biểu) của Google Gemini mở ra cơ hội giảm thời gian nhập liệu thủ công, nhưng độ chính xác còn phụ thuộc mạnh vào chất lượng tệp đầu vào."
        ),
        "situation": (
            "Bạn là Chuyên viên Cải tiến Quy trình Nội bộ tại Khối Tài chính - Kế toán FPT Retail. "
            "Trưởng phòng giao cho bạn bộ kết quả thử nghiệm 8 lượt xử lý đa phương thức trên Google Gemini để phân tích: định dạng đầu vào nào mang lại mức tiết kiệm thời gian tốt nhất và trường hợp nào tiềm ẩn rủi ro sai số con số kế toán cần khâu đối soát kép."
        ),
        "data_intro": (
            "Bảng số liệu 8 lượt thử nghiệm tương tác đa phương thức tại bộ phận Mua hàng - Kế toán FPT Retail (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Luot", "Dinh_Dang_Dau_Vao", "Tac_Vu_Xu_Ly", "Chat_Luong_Tep_Nguon", "Thoi_Gian_Thu_Cong_Phut", "Thoi_Gian_Co_AI_Phut", "Ty_Le_Khop_Ky_Tu_Pct", "Loi_Phat_Hien"],
            ["MM_01", "PDF văn bản số (Digital PDF)", "Trích xuất danh mục 15 mã cáp sạc và đơn giá chào hàng", "Rõ nét 100%", "40", "12", "99.5", "Không lỗi"],
            ["MM_02", "Ảnh chụp điện thoại thiếu sáng", "Đọc số lượng thực nhận trên phiếu giao hàng viết tay", "Mờ, nghiêng góc", "30", "22", "68.0", "Nhầm số 3 thành số 8 ở cột số lượng"],
            ["MM_03", "Tệp bảng biểu CSV ẩn danh", "Tổng hợp chênh lệch thời gian giao hàng của 5 nhà cung cấp", "Chuẩn UTF-8", "50", "15", "99.0", "Không lỗi"],
            ["MM_04", "Ảnh chụp màn hình bảng giá", "Chuyển bảng chiết khấu phụ kiện ốp lưng thành bảng Markdown", "Độ phân giải cao", "25", "9", "98.0", "Lệch 1 ký tự tên mã màu"],
            ["MM_05", "Ảnh chụp hóa đơn giấy nhàu", "Trích xuất mã số thuế và tổng tiền thanh toán trước thuế", "Nếp gấp ngang dòng tổng", "20", "16", "74.0", "Đọc thiếu 1 chữ số 0 ở hàng nghìn"],
            ["MM_06", "Tài liệu Word hợp đồng mẫu", "Đối chiếu điều khoản phạt giao hàng chậm giữa 2 bản dự thảo", "Văn bản chuẩn", "55", "18", "97.5", "Không lỗi số liệu"],
            ["MM_07", "Ảnh chụp tem nhãn thùng hàng", "Lấy danh sách số Serial/IMEI lô tai nghe không dây", "Bị bóng lóa đèn kho", "35", "25", "71.5", "Nhầm chữ O và số 0 trong dãy IMEI"],
            ["MM_08", "Văn bản thuần túy", "Soạn email nhắc nhà cung cấp gửi bổ sung biên bản bàn giao", "Văn bản rõ", "15", "5", "100.0", "Không lỗi"],
        ],
        "tasks": [
            "Tính toán tổng thời gian thủ công, tổng thời gian khi có AI hỗ trợ và tỷ lệ tiết kiệm thời gian trung bình của nhóm tệp nguồn chất lượng cao (`MM_01`, `MM_03`, `MM_04`, `MM_06`, `MM_08`) so với nhóm ảnh chụp vật lý kém chất lượng (`MM_02`, `MM_05`, `MM_07`).",
            "Tạo một bảng báo giá phụ kiện giả định ngắn (5 mặt hàng cáp sạc/chuột không dây, không chứa thông tin mật) dưới dạng ảnh chụp màn hình hoặc tệp tài liệu, tải lên Google Gemini để thực hành trích xuất sang bảng Markdown và kiểm tra độ chính xác cộng tổng.",
            "Từ các lỗi thực tế ở `MM_02`, `MM_05`, `MM_07`, đề xuất bộ tiêu chuẩn kỹ thuật cho tệp đầu vào đa phương thức và quy định kiểm tra chéo các trường số liệu trọng yếu (số lượng, tổng tiền, mã số thuế, dãy IMEI) tại FPT Retail."
        ],
        "deliverables": [
            "(1) Phân tích định lượng so sánh hiệu suất tiết kiệm thời gian và độ chính xác giữa hai nhóm định dạng đầu vào đa phương thức.",
            "(2) Minh chứng thực hành tải tệp/ảnh báo giá giả định lên Google Gemini kèm bảng kết quả trích xuất và kiểm tra tổng cộng.",
            "(3) Bộ quy định chuẩn hóa chất lượng tệp đầu vào và quy trình đối soát con số kế toán cho nhân viên FPT Retail."
        ],
        "rubric": [
            ("Phân tích định lượng hiệu quả và sai số theo phương thức đầu vào", 35, 3.5, [
                ("Tính đúng tổng thời gian thủ công 270 phút giảm còn 122 phút (tiết kiệm 148 phút, tương đương 54,8%), đồng thời tách rõ nhóm tệp số rõ nét tiết kiệm 68,1% (185 xuống 59 phút) trong khi nhóm ảnh mờ/nhàu chỉ tiết kiệm 25,9% (85 xuống 63 phút) (2.0 điểm).",),
                ("Giải thích rõ nguyên nhân sai số thị giác máy tính kết hợp suy diễn LLM ở chữ viết tay, nếp gấp hóa đơn và bóng lóa tem IMEI (1.5 điểm).",),
            ]),
            ("Thực hành tương tác đa phương thức trên Google Gemini", 30, 3.0, [
                ("Thực hiện tải ảnh chụp bảng báo giá hoặc tệp tài liệu giả định 5 mặt hàng lên Google Gemini và trích xuất thành công ra bảng Markdown (1.5 điểm).",),
                ("Thực hiện phép cộng kiểm chứng độc lập từng dòng để xác nhận Google Gemini có tính đúng cột thành tiền hay không (1.5 điểm).",),
            ]),
            ("Đề xuất tiêu chuẩn đầu vào và cơ chế kiểm soát kế toán", 25, 2.5, [
                ("Đưa ra quy tắc thực tế: ưu tiên xuất Digital PDF/CSV thay vì chụp ảnh nghiêng mờ; cấm dùng ảnh chụp nhàu để hạch toán tự động; bắt buộc dùng máy quét mã vạch chuyên dụng cho IMEI (`MM_07`) (2.5 điểm).",),
            ]),
            ("Trình bày báo cáo mạch lạc và chính xác", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, số liệu tính toán nhất quán, có ghi chú nguồn dữ liệu học tập rõ ràng (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M2",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Lesson 2 & Lesson 3: Ứng dụng AI trong nhân sự và bảo mật thông tin",
        "h1": "Phân tích ranh giới trách nhiệm con người và AI trong tuyển dụng và đào tạo tại FPT Retail",
        "context": (
            "Với mạng lưới hàng nghìn điểm bán FPT Shop và Nhà thuốc Long Châu mở rộng liên tục giai đoạn 2024 - 2026, Khối Nhân sự Đào tạo FPT Retail phải tổ chức hàng trăm lớp hội nhập mỗi quý cho tư vấn viên bán hàng và dược sĩ mới. "
            "Bộ phận Nhân sự muốn ứng dụng Google Gemini để tăng tốc biên soạn học liệu và chuẩn bị câu hỏi phỏng vấn, đồng thời phải đảm bảo công bằng tuyển dụng và bảo mật hồ sơ ứng viên."
        ),
        "situation": (
            "Bạn là Chuyên viên Phát triển Nguồn nhân lực (L&D Specialist) tại FPT Retail. "
            "Một số chuyên viên tuyển dụng đề xuất tải toàn bộ CV gốc của ứng viên lên công cụ AI công cộng để chấm điểm tự động và chọn người trúng tuyển. Trưởng phòng Nhân sự yêu cầu bạn phân tích 7 đề xuất ứng dụng AI của phòng để lọc ra phương án đúng chuẩn đạo đức, bảo mật và hiệu quả."
        ),
        "data_intro": (
            "Bảng 7 đề xuất ứng dụng AI tại Khối Nhân sự Đào tạo FPT Retail (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_De_Xuat", "Mang_Nghiep_Vu", "Noi_Dung_De_Xuat", "Du_Lieu_Du_Kien_Dua_Vao_AI", "Muc_Tieu_Ky_Vong", "De_Xuat_Ban_Dau_Cua_Nhan_Vien"],
            ["HR_01", "Tuyển dụng", "Soạn bộ 10 câu hỏi phỏng vấn tình huống xử lý khách phàn nàn tại quầy", "Bản mô tả công việc (JD) công khai", "Chuẩn hóa ngân hàng câu hỏi", "AI gợi ý nháp, HR chọn lọc"],
            ["HR_02", "Tuyển dụng", "Tải 50 tệp PDF CV ứng viên lên Gemini công cộng để xếp hạng Top 5", "CV gốc có ảnh, SĐT, CCCD, quê quán, mức lương cũ", "Tiết kiệm thời gian đọc CV", "AI chấm điểm và loại hồ sơ tự động"],
            ["HR_03", "Đào tạo hội nhập", "Tóm tắt sổ tay văn hóa phục vụ khách hàng 20 trang thành 1 trang Infographic chữ", "Tài liệu đào tạo nội bộ phổ biến", "Giúp nhân viên mới dễ nhớ", "AI tóm tắt, giảng viên duyệt"],
            ["HR_04", "Đánh giá thử việc", "Quyết định chấm dứt thử việc nhân viên bán hàng dựa trên nhận xét AI sinh ra", "Bảng doanh số cá nhân và biên bản nhắc nhở", "Ra quyết định nhanh", "AI kết luận đạt hay loại"],
            ["HR_05", "Đào tạo nghiệp vụ", "Tạo 5 kịch bản đóng vai (Role-play) tư vấn gói bảo hành mở rộng tại FPT Shop", "Quy định gói bảo hành công khai", "Thực hành tại lớp học", "AI sinh kịch bản, giảng viên hiệu chỉnh"],
            ["HR_06", "Quan hệ lao động", "Tính mức thưởng hiệu suất cuối năm và xử lý kỷ luật lao động cá nhân", "Bảng lương chi tiết, mã nhân viên, hợp đồng lao động", "Giảm việc cho C&B", "AI tự tính và xuất quyết định"],
            ["HR_07", "Truyền thông nội bộ", "Gợi ý tiêu đề và bố cục bản tin vinh danh cửa hàng xuất sắc tháng", "Danh hiệu thi đua công khai nội bộ", "Tăng sức hút bản tin", "AI tạo 3 phương án tiêu đề"],
        ],
        "tasks": [
            "Phân tích từng đề xuất từ `HR_01` đến `HR_07` dựa trên 3 khía cạnh: (1) Rủi ro rò rỉ dữ liệu cá nhân/tiền lương (PII & Confidential Data), (2) Rủi ro thiên kiến hoặc thiếu thấu cảm con người trong quyết định nhân sự, và (3) Kết luận phê duyệt (Chấp thuận triển khai / Yêu cầu sửa đổi quy trình / Từ chối áp dụng tự động).",
            "Chọn đề xuất hợp lệ `HR_05`, thực hành trên Google Gemini để tạo 2 tình huống đóng vai ngắn giữa Tư vấn viên FPT Shop và khách hàng đang phân vân về lợi ích bảo hành chính hãng, sau đó đánh giá tính sát thực tế của kết quả.",
            "Đề xuất quy trình thay thế an toàn cho `HR_02`: làm thế nào để chuyên viên tuyển dụng vẫn tận dụng được Google Gemini xây dựng bảng tiêu chí chấm CV (Scoring Rubric) mà tuyệt đối không cần tải hồ sơ cá nhân ứng viên lên hệ thống bên ngoài."
        ],
        "deliverables": [
            "(1) Bảng phân tích đánh giá 7 đề xuất ứng dụng AI khối Nhân sự kèm quyết định quản trị rõ ràng cho từng mã.",
            "(2) Minh chứng câu lệnh và 2 kịch bản đóng vai đào tạo thu được từ Google Gemini cho tác vụ `HR_05`.",
            "(3) Giải pháp thiết kế lại quy trình hỗ trợ sàng lọc ứng viên bảo đảm an toàn PII 100% cho `HR_02`."
        ],
        "rubric": [
            ("Phân tích rủi ro bảo mật và đạo đức nhân sự trên 7 đề xuất", 35, 3.5, [
                ("Bác bỏ chính xác cơ chế tự động hóa tại `HR_02`, `HR_04`, `HR_06` do chứa dữ liệu PII/lương thưởng nhạy cảm và thuộc thẩm quyền phán đoán đạo đức - luật lao động của con người (2.0 điểm).",),
                ("Chấp thuận đúng nhóm tác vụ hỗ trợ học liệu và truyền thông (`HR_01`, `HR_03`, `HR_05`, `HR_07`) kèm điều kiện kiểm duyệt của giảng viên/HR (1.5 điểm).",),
            ]),
            ("Thực hành xây dựng tình huống đào tạo trên Google Gemini", 30, 3.0, [
                ("Câu lệnh nhập trên Google Gemini rõ mục tiêu đào tạo tại FPT Shop và không chứa thông tin mật (1.5 điểm).",),
                ("Hai kịch bản đóng vai có lời thoại tự nhiên, phản ánh đúng tình huống tư vấn bán lẻ công nghệ và có nhận xét hiệu chỉnh từ sinh viên (1.5 điểm).",),
            ]),
            ("Giải pháp thay thế bảo vệ dữ liệu cho bài toán tuyển dụng HR_02", 25, 2.5, [
                ("Đề xuất đúng hướng chuyển đổi: chỉ đưa JD công khai lên Gemini để AI thiết kế khung tiêu chí chấm điểm trên Excel/ATS nội bộ, sau đó chuyên viên HR tự chấm hồ sơ trên hệ thống nội bộ (2.5 điểm).",),
            ]),
            ("Hình thức trình bày và lập luận", 10, 1.0, [
                ("Đạt 450 - 600 từ, bố cục rõ 3 phần, ngôn ngữ chuyên nghiệp và đúng chuẩn học thuật (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M3",
        "bt": "BT1",
        "time_min": 55,
        "focus_lesson": "Lesson 2 & Lesson 3: Kiểm toán tác vụ AI và ẩn danh hóa hồ sơ nghiệp vụ",
        "h1": "Kiểm toán danh mục tác vụ cửa hàng và ẩn danh hóa hồ sơ bảo hành trước khi đưa lên Google Gemini tại FPT Shop",
        "context": (
            "Tại các cụm cửa hàng FPT Shop khu vực TP.HCM giai đoạn 2024 - 2026, cửa hàng trưởng phải cân đối giữa việc phục vụ khách trực tiếp và xử lý hàng loạt báo cáo tổng hợp phản hồi bảo hành, kiểm kê trưng bày và giải trình doanh số ca. "
            "Ban Vận hành muốn chuẩn hóa quy trình sử dụng Google Gemini tại cấp cửa hàng để tiết kiệm thời gian hành chính nhưng vẫn kiểm soát chặt rò rỉ dữ liệu khách hàng và cam kết bảo hành."
        ),
        "situation": (
            "Bạn là Giám sát Vận hành Khu vực (Area Operations Supervisor) phụ trách 8 cửa hàng FPT Shop tại TP.HCM. "
            "Qua đợt kiểm tra định kỳ, bạn thu thập được nhật ký 8 phiếu công việc và ghi chú bảo hành mà các cửa hàng đang xử lý lộn xộn. Bạn cần kiểm toán toàn bộ danh mục này, chuẩn hóa khâu ẩn danh hóa và chạy thử quy trình tổng hợp mẫu trên Google Gemini."
        ),
        "data_intro": (
            "Bảng kiểm toán 8 phiếu công việc và hồ sơ bảo hành tại cụm cửa hàng FPT Shop TP.HCM (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Ho_So", "Cua_Hang", "Noi_Dung_Thuc_Te_Ghi_Nhan", "Phuong_Thuc_Du_Lieu", "Thong_Tin_Nhay_Cam_Kem_Theo", "TG_Thu_Cong_Phut", "TG_Du_Kien_Co_AI_Phut"],
            ["FS_OP_01", "FPT Shop Q1", "Khách Lê Minh Tuấn (0909123789, IMEI 356789102345678) báo máy nóng khi sạc nhanh", "Văn bản", "Họ tên, SĐT, số IMEI thiết bị", "25", "10"],
            ["FS_OP_02", "FPT Shop Q3", "Tổng hợp 30 phiếu khảo sát ẩn danh về thái độ đón tiếp của bảo vệ và thu ngân", "Bảng biểu CSV", "Không có PII", "50", "18"],
            ["FS_OP_03", "FPT Shop Q7", "Ảnh chụp bảng phân công lịch trực vệ sinh quầy trải nghiệm điện thoại tuần 46", "Hình ảnh", "Chỉ gồm mã ca và khu vực kệ", "20", "8"],
            ["FS_OP_04", "FPT Shop Tân Bình", "Xét duyệt ngoại lệ đổi máy mới miễn phí cho đơn hàng trị giá 34.990.000 VND quá hạn 5 ngày", "Hồ sơ biên bản", "Số hóa đơn VAT, CCCD khách hàng", "40", "40"],
            ["FS_OP_05", "FPT Shop Gò Vấp", "Khách Nguyễn Thu Thủy (Số 42 Phan Văn Trị, SĐT 0982345111) hỏi tiến độ thay màn hình laptop", "Văn bản", "Họ tên, địa chỉ, SĐT", "20", "9"],
            ["FS_OP_06", "FPT Shop Thủ Đức", "Soạn kịch bản lời chào giới thiệu khu vực trải nghiệm phụ kiện sạc dự phòng cuối tuần", "Văn bản", "Không có PII", "35", "12"],
            ["FS_OP_07", "FPT Shop Bình Thạnh", "Ký biên bản xác nhận chênh lệch quỹ tiền mặt cuối ca 2.800.000 VND tại két thu ngân", "Biên bản nội bộ", "Mã nhân viên thu ngân, số liệu quỹ", "45", "45"],
            ["FS_OP_08", "FPT Shop Phú Nhuận", "Khách Trần Quốc Bảo (email bao.tq@company.vn) phản ánh thời gian chờ cài phần mềm mất 45 phút", "Văn bản", "Họ tên, email công ty", "25", "10"],
        ],
        "tasks": [
            "Thực hiện kiểm toán 8 hồ sơ: phân loại từng mã vào nhóm Được phép dùng Google Gemini ngay, Phải ẩn danh hóa trước khi dùng Gemini, hoặc Nghiêm cấm đưa lên Gemini (con người xử lý nội bộ 100%), đồng thời tính tổng số phút tiết kiệm thực tế hợp lệ (lưu ý các ca cấm dùng AI thì thời gian tiết kiệm bằng 0).",
            "Thiết lập quy tắc che giấu thông tin (Masking Rule) và viết lại trọn vẹn nội dung đã ẩn danh hóa của 3 hồ sơ bảo hành/dịch vụ `FS_OP_01`, `FS_OP_05`, `FS_OP_08` để chuẩn bị làm đầu vào sạch.",
            "Đưa 3 hồ sơ đã ẩn danh hóa ở Nhiệm vụ 2 lên Google Gemini để yêu cầu tổng hợp điểm nghẽn dịch vụ tại quầy kỹ thuật - bảo hành và đề xuất khung tin nhắn phản hồi tiến độ trung tính cho khách.",
            "Xây dựng danh mục kiểm tra nhanh 5 bước (5-Step Pre-Prompt Checklist) dán tại máy tính quầy thu ngân FPT Shop để ngăn chặn nhân viên vô tình dán IMEI, CCCD, SĐT hoặc biên bản quỹ tiền mặt vào AI."
        ],
        "deliverables": [
            "(1) Bảng kết quả kiểm toán 8 hồ sơ kèm phép tính tổng thời gian tiết kiệm hợp lệ của cụm cửa hàng.",
            "(2) Dữ liệu trước và sau khi ẩn danh hóa của `FS_OP_01`, `FS_OP_05`, `FS_OP_08` theo quy tắc Masking rõ ràng.",
            "(3) Minh chứng tương tác trên Google Gemini (câu lệnh và kết quả tổng hợp điểm nghẽn + mẫu tin nhắn nháp).",
            "(4) Bản thiết kế 5-Step Pre-Prompt Checklist áp dụng thực tế cho nhân viên cửa hàng FPT Shop."
        ],
        "rubric": [
            ("Kiểm toán phân luồng và tính toán thời gian tiết kiệm hợp lệ", 25, 2.5, [
                ("Phân loại chính xác: nhóm dùng ngay (`FS_OP_02`, `FS_OP_03`, `FS_OP_06`), nhóm bắt buộc ẩn danh hóa (`FS_OP_01`, `FS_OP_05`, `FS_OP_08`) và nhóm cấm đưa lên AI công cộng/con người quyết định 100% (`FS_OP_04`, `FS_OP_07`) (1.5 điểm).",),
                ("Tính đúng tổng thời gian tiết kiệm hợp lệ của 6 hồ sơ được phép dùng AI là (15 + 32 + 12 + 11 + 23 + 15) = 108 phút, loại trừ 2 hồ sơ `FS_OP_04` và `FS_OP_07` (1.0 điểm).",),
            ]),
            ("Chuẩn hóa quy tắc ẩn danh hóa dữ liệu bảo hành", 25, 2.5, [
                ("Loại bỏ triệt để Họ tên, SĐT, địa chỉ, email doanh nghiệp và dãy 15 số IMEI trong `FS_OP_01`, `FS_OP_05`, `FS_OP_08` bằng nhãn chuẩn như `[KH_BH_01]`, `[THIET_BI_DIEN_THOAI]` (2.5 điểm).",),
            ]),
            ("Thực hành tổng hợp và tạo nháp trên Google Gemini", 30, 3.0, [
                ("Câu lệnh nhập lên Google Gemini sạch PII 100%, khai thác đúng nội dung 3 ca bảo hành/cài đặt phần mềm (1.5 điểm).",),
                ("Kết quả đầu ra nhận diện đúng 3 vấn đề dịch vụ (tư vấn kỹ thuật sạc nhanh, thông báo tiến độ linh kiện màn hình, tối ưu thời gian chờ cài phần mềm) và tin nhắn nháp không hứa hẹn quá thẩm quyền (1.5 điểm).",),
            ]),
            ("Thiết kế Checklist 5 bước tại quầy và trình bày báo cáo", 20, 2.0, [
                ("Checklist 5 bước ngắn gọn, dễ kiểm tra trực quan trước khi nhấn Enter trên Gemini (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, trình bày mạch lạc đủ 4 mục sản phẩm đầu ra (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M3",
        "bt": "BT2",
        "time_min": 55,
        "focus_lesson": "Lesson 1 & Lesson 3: Đa phương thức và kiểm chứng ảo giác trên Google Gemini",
        "h1": "Đánh giá đa phương thức tài liệu hướng dẫn bảo quản vắc-xin và kiểm chứng ảo giác trên Google Gemini tại Long Châu",
        "context": (
            "Bên cạnh chuỗi nhà thuốc, FPT Long Châu mở rộng mạnh hệ thống Trung tâm Tiêm chủng giai đoạn 2024 - 2026, nơi việc tuân thủ quy trình dây chuyền lạnh (Cold Chain từ +2 độ C đến +8 độ C) mang tính bắt buộc tuyệt đối. "
            "Bộ phận Đào tạo Tiêm chủng muốn dùng Google Gemini để chuyển các tài liệu quy trình vận hành chuẩn (SOP) dài thành phiếu tóm tắt ôn tập cho điều dưỡng và nhân viên kho."
        ),
        "situation": (
            "Bạn là Chuyên viên Đảm bảo Chất lượng Đào tạo tại Trung tâm Tiêm chủng Long Châu. "
            "Một cộng tác viên đã nhờ AI tóm tắt quy trình bảo quản và xử lý sự cố tủ lạnh bảo quản vắc-xin nhưng chỉ nhập yêu cầu ngắn gọn không kèm tài liệu gốc, dẫn đến bản tóm tắt chứa nhiều ngưỡng nhiệt độ và thời gian xử lý sai lệch. Bạn cần đối soát lỗi, nạp lại tài liệu chuẩn trên Google Gemini và thiết lập cơ chế kiểm chứng."
        ),
        "data_intro": (
            "Bảng đối chiếu 7 hạng mục quy trình dây chuyền lạnh nội bộ với bản tóm tắt lỗi do AI tự sinh khi thiếu tài liệu nguồn (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Hang_Muc", "Noi_Dung_Quy_Trinh", "Quy_Chuan_SOP_Noi_Bo_Long_Chau", "Ban_Tom_Tat_AI_Tu_Sinh_Loi", "Phan_Loai_Sai_Lech"],
            ["VC_01", "Dải nhiệt độ bảo quản chuẩn", "Duy trì nghiêm ngặt từ +2 độ C đến +8 độ C", "Bảo quản mát thông thường từ 0 độ C đến 12 độ C", "Sai ngưỡng nhiệt độ an toàn"],
            ["VC_02", "Tần suất ghi nhật ký nhiệt độ", "Kiểm tra thủ công tối thiểu 2 lần/ngày (sáng - chiều) kèm cảm biến tự động 24/7", "Chỉ cần kiểm tra thủ công 1 lần vào cuối tuần nếu có cảm biến", "Giảm nhẹ quy trình giám sát"],
            ["VC_03", "Vị trí đặt lọ vắc-xin trong tủ", "Cách thành tủ 2 - 3 cm để lưu thông khí lạnh, không để ở cánh cửa tủ", "Xếp sát vách tủ và tận dụng khay cánh cửa để tối ưu diện tích", "Hướng dẫn ngược quy chuẩn"],
            ["VC_04", "Cảnh báo mất điện nguồn chính", "Kích hoạt máy phát dự phòng hoặc thùng lạnh đạt chuẩn, báo ngay quản lý trung tâm", "Mở hé cửa tủ để thoát hơi ẩm trong lúc chờ có điện lại", "Ảo giác thao tác gây hỏng lô hàng"],
            ["VC_05", "Quyền quyết định hủy hoặc dùng tiếp lô nghi ngờ", "Hội đồng chuyên môn dược - y tế lập biên bản đánh giá chỉ thị nhiệt", "Nhân viên kho tự quan sát màu sắc lọ bằng mắt thường rồi cho xuất dùng", "Vi phạm thẩm quyền chuyên môn"],
            ["VC_06", "Định dạng phiếu nhắc tại kho", "Bảng kiểm 1 trang treo cạnh tủ lạnh chuyên dụng", "Đoạn văn xuôi dài 600 từ không phân bước", "Chưa đạt yêu cầu trực quan"],
            ["VC_07", "Thông tin định danh nhân sự trực", "Ghi mã ca trực trên biểu mẫu mẫu đào tạo, không công khai SĐT riêng", "Tự điền tên và số điện thoại giả định làm ví dụ gây nhầm số hotline thật", "Nguy cơ nhầm số liên hệ khẩn"],
        ],
        "tasks": [
            "Phân tích mức độ nghiêm trọng của từng lỗi từ `VC_01` đến `VC_07` và giải thích vì sao LLM có thể tạo ra các hướng dẫn nghe trôi chảy nhưng sai hoàn toàn nguyên tắc dây chuyền lạnh (như xếp ở cánh cửa tủ hay mở hé cửa tủ khi mất điện).",
            "Soạn một tệp tài liệu chuẩn ngắn (hoặc văn bản/bảng thông số chuẩn gồm đúng 7 dòng cột `Quy_Chuan_SOP_Noi_Bo_Long_Chau`), đưa vào Google Gemini để tạo Phiếu kiểm tra nhanh đầu ca và cuối ca cho nhân viên kho vắc-xin.",
            "Thực hiện kiểm chứng từng chữ số và thao tác trong sản phẩm đầu ra của Google Gemini đối chiếu ngược với 7 dòng SOP gốc, ghi nhận xem có phát sinh thêm bất kỳ chi tiết suy diễn nào ngoài văn bản nguồn hay không.",
            "Thiết lập quy trình phê duyệt 3 bước (Soạn thảo có đính kèm SOP gốc -> Đối soát từng con số kỹ thuật -> Dược sĩ phụ trách chuyên môn ký duyệt) cho mọi tài liệu đào tạo nội bộ tại Trung tâm Tiêm chủng Long Châu."
        ],
        "deliverables": [
            "(1) Phân tích chuyên sâu nguyên nhân ảo giác và tác động nghiệp vụ trên 7 hạng mục dây chuyền lạnh.",
            "(2) Minh chứng câu lệnh đính kèm dữ liệu SOP gốc và Phiếu kiểm tra đầu ca - cuối ca do Google Gemini tạo ra.",
            "(3) Biên bản đối chiếu độ khớp 100% giữa kết quả Gemini với 7 dòng quy chuẩn gốc.",
            "(4) Quy trình phê duyệt 3 bước kiểm soát rủi ro học liệu y tế tại Long Châu."
        ],
        "rubric": [
            ("Phân tích lỗi ảo giác và hệ lụy nghiệp vụ tiêm chủng", 25, 2.5, [
                ("Chỉ rõ sự nguy hiểm của việc lệch ngưỡng +2 đến +8 độ C (đóng băng ở 0 độ C hoặc giảm hiệu lực ở 12 độ C) và các thao tác sai quy chuẩn (`VC_03`, `VC_04`, `VC_05`) (1.5 điểm).",),
                ("Giải thích đúng cơ chế LLM trộn lẫn thói quen sử dụng tủ lạnh gia đình phổ thông vào bối cảnh tủ lạnh y tế chuyên dụng khi không được neo bằng tài liệu SOP (1.0 điểm).",),
            ]),
            ("Thực hành nạp dữ liệu SOP gốc và trích xuất trên Google Gemini", 30, 3.0, [
                ("Đưa đầy đủ nội dung cột `Quy_Chuan_SOP_Noi_Bo_Long_Chau` vào câu lệnh trên Google Gemini kèm yêu cầu tuyệt đối không thêm quy tắc ngoài văn bản (1.5 điểm).",),
                ("Phiếu kiểm tra đầu ra ngắn gọn dạng danh sách tích chọn, giữ nguyên chính xác các thông số +2 độ C đến +8 độ C, 2 lần/ngày, khoảng cách 2 - 3 cm (1.5 điểm).",),
            ]),
            ("Kiểm chứng đối chiếu ngược (Fact-Check) chặt chẽ", 25, 2.5, [
                ("Lập danh sách rà soát đối chiếu từng mục `VC_01..VC_07`, chứng minh phát hiện và loại bỏ được rủi ro số hotline giả định ở `VC_07` (2.5 điểm).",),
            ]),
            ("Thiết kế quy trình 3 bước và trình bày chuyên nghiệp", 20, 2.0, [
                ("Quy trình phê duyệt 3 bước phân rõ vai trò người soạn, người đối soát và dược sĩ ký duyệt (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, văn phong chuẩn mực, nghiêm túc (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M3",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Lesson 2 & Lesson 3: Phối hợp con người - AI và bảo mật dữ liệu B2B",
        "h1": "Thiết lập quy trình phối hợp AI hỗ trợ và con người phê duyệt hồ sơ chào giá B2B tại FPT Retail",
        "context": (
            "Khối Khách hàng Doanh nghiệp (B2B) của FPT Retail cung cấp trọn gói máy tính xách tay, máy tính bảng và thiết bị văn phòng theo lô lớn cho các ngân hàng, trường học và doanh nghiệp sản xuất giai đoạn 2024 - 2026. "
            "Mỗi bộ hồ sơ chào giá B2B đòi hỏi tốc độ phản hồi nhanh nhưng chứa nhiều thông tin thương mại nhạy cảm như mức chiết khấu bậc thang, hạn mức công nợ và điều khoản phạt hợp đồng."
        ),
        "situation": (
            "Bạn là Chuyên viên Hỗ trợ Kinh doanh B2B (Sales Operations Executive) tại FPT Retail. "
            "Giám đốc Khối B2B muốn rút ngắn thời gian chuẩn bị một bộ hồ sơ đề xuất giải pháp (Proposal) từ 3 giờ xuống dưới 1,5 giờ bằng Google Gemini, song nghiêm cấm để lộ biểu chiết khấu đại lý hoặc gửi báo giá sai cấu hình cho đối tác. Bạn cần phân tách quy trình 8 công đoạn thành luồng cộng tác an toàn giữa nhân sự B2B và AI."
        ),
        "data_intro": (
            "Bảng 8 công đoạn lập hồ sơ chào giá dự án cung cấp 120 laptop văn phòng tại Khối B2B FPT Retail (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Cong_Doan", "Ten_Buoc_Nghiep_Vu", "Dau_Vao_Thong_Tin", "Do_Nhay_Cam_Bao_Mat", "Rui_Ro_Neu_AI_Lam_Tu_Dong", "TG_Hien_Tai_Phut"],
            ["B2B_01", "Đọc thư mời chào giá (RFP) của khách hàng để liệt kê yêu cầu cấu hình", "Tệp PDF yêu cầu kỹ thuật đã che tên đối tác", "Trung bình (cần che tên khách)", "Bỏ sót chi tiết thời hạn bảo hành tận nơi", "30"],
            ["B2B_02", "Đối chiếu tồn kho thực tế trên hệ thống ERP nội bộ", "Cơ sở dữ liệu kho ERP thời gian thực", "Nội bộ", "LLM không có kết nối kho thật nên sẽ đoán mò tồn kho", "15"],
            ["B2B_03", "Tính biên lợi nhuận gộp và phê duyệt tỷ lệ chiết khấu lô 120 máy", "Bảng giá vốn nhập hàng & khung chiết khấu mật", "Mật thương mại cao", "Lộ giá vốn và tính sai thẩm quyền giảm giá", "25"],
            ["B2B_04", "Soạn phần giới thiệu năng lực hệ thống bảo hành toàn quốc FPT Shop", "Hồ sơ năng lực công khai của FPT Retail", "Công khai", "Ít rủi ro, chỉ cần kiểm tra số lượng điểm bán mới nhất", "25"],
            ["B2B_05", "Trình bày bảng so sánh 2 phương án cấu hình máy theo yêu cầu kỹ thuật", "Thông số kỹ thuật công bố của hãng", "Công khai", "Có thể nhầm cổng kết nối nếu không đưa thông số gốc", "30"],
            ["B2B_06", "Xác định hạn mức tín dụng trả chậm 30 ngày cho doanh nghiệp mua", "Báo cáo tài chính của đối tác & quy chế tín dụng", "Mật tài chính cao", "Vi phạm bảo mật đối tác và vượt thẩm quyền rủi ro", "20"],
            ["B2B_07", "Biên tập thư ngỏ đính kèm hồ sơ chào giá theo phong cách trang trọng", "Khung ý chính do chuyên viên kinh doanh gạch đầu dòng", "Thấp (dùng mã giả tên công ty)", "Văn phong hơi khuôn mẫu nếu không chỉnh sửa", "20"],
            ["B2B_08", "Rà soát pháp lý lần cuối và ký số phát hành báo giá chính thức", "Toàn bộ bộ hồ sơ hoàn chỉnh", "Cam kết pháp lý", "AI không có tư cách pháp nhân chịu trách nhiệm hợp đồng", "15"],
        ],
        "tasks": [
            "Đánh giá từng công đoạn từ `B2B_01` đến `B2B_08` để thiết lập bảng phân vai Human-in-the-Loop: chỉ rõ công đoạn nào dùng Google Gemini xử lý sau khi ẩn danh, công đoạn nào dùng Gemini với dữ liệu công khai, và công đoạn nào bắt buộc thực hiện hoàn toàn trên hệ thống nội bộ bởi con người.",
            "Thực hành trên Google Gemini cho tổ hợp công đoạn an toàn (`B2B_05` kết hợp `B2B_07`): nhập thông số công khai của 2 dòng laptop doanh nhân (14 inch, RAM 16GB, SSD 512GB) để tạo bảng so sánh tư vấn cho phòng mua hàng và bản nháp thư ngỏ gửi `[DOI_TAC_DOANH_NGHIEP_A]`.",
            "Ước tính thời gian mới của toàn quy trình 8 công đoạn khi áp dụng đúng phân luồng AI hỗ trợ, chứng minh có đạt mục tiêu rút từ 180 phút xuống dưới 90 - 110 phút một cách an toàn hay không.",
            "Thiết lập 4 quy tắc bảo mật thương mại bắt buộc đối với đội ngũ kinh doanh B2B FPT Retail khi làm việc với Google Gemini (về giá vốn, tên pháp nhân đối tác, báo cáo tài chính khách hàng và chữ ký phát hành)."
        ],
        "deliverables": [
            "(1) Bảng phân vai chi tiết Human-in-the-Loop cho 8 công đoạn chào giá B2B tại FPT Retail.",
            "(2) Minh chứng câu lệnh và sản phẩm đầu ra từ Google Gemini gồm bảng đối chiếu 2 mẫu laptop và thư ngỏ đã ẩn danh tên đối tác.",
            "(3) Bảng tính toán đối chiếu thời gian trước và sau cải tiến trên toàn quy trình 8 bước.",
            "(4) Bộ 4 quy tắc bảo mật dữ liệu thương mại B2B khi sử dụng công cụ AI tạo sinh."
        ],
        "rubric": [
            ("Phân định chuẩn xác vai trò con người và AI trên 8 công đoạn B2B", 30, 3.0, [
                ("Loại trừ tuyệt đối việc đưa `B2B_02` (kho ERP thực), `B2B_03` (giá vốn/chiết khấu mật), `B2B_06` (hạn mức công nợ đối tác) và `B2B_08` (ký pháp lý) lên Google Gemini công cộng (2.0 điểm).",),
                ("Khai thác đúng tiềm năng rút ngắn thời gian của Gemini ở `B2B_01` (đã che tên khách), `B2B_04`, `B2B_05` và `B2B_07` kèm bước rà soát của Sales B2B (1.0 điểm).",),
            ]),
            ("Thực hành tạo bảng so sánh cấu hình và thư ngỏ trên Google Gemini", 30, 3.0, [
                ("Câu lệnh cung cấp rõ thông số chuẩn của 2 mẫu máy và sử dụng nhãn giả `[DOI_TAC_DOANH_NGHIEP_A]` thay cho tên thật khách hàng (1.5 điểm).",),
                ("Bảng so sánh và thư ngỏ đầu ra mạch lạc, chuyên nghiệp, không tự sinh con số chiết khấu hay điều khoản công nợ trái phép (1.5 điểm).",),
            ]),
            ("Phân tích hiệu quả thời gian và bộ 4 quy tắc bảo mật B2B", 25, 2.5, [
                ("Tính toán hợp lý mức giảm thời gian ở 4 bước có AI hỗ trợ (từ 105 phút xuống khoảng 35 - 40 phút), đưa tổng quy trình từ 180 phút về khoảng 110 - 115 phút một cách thực tế, không phóng đại (1.0 điểm).",),
                ("Xây dựng 4 quy tắc bảo mật thương mại chặt chẽ, sát đặc thù bán hàng dự án doanh nghiệp (1.5 điểm).",),
            ]),
            ("Chất lượng trình bày hồ sơ", 15, 1.5, [
                ("Đạt dung lượng 600 - 800 từ, lập luận sắc bén, trình bày rõ ràng đủ 4 hạng mục sản phẩm (1.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M4",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Lesson 2 & Lesson 3: Thiết kế luồng xử lý đa phương thức có lớp chắn PII",
        "h1": "Đề xuất giải pháp cải tiến luồng xử lý khiếu nại đa phương thức kết hợp bộ lọc bảo mật PII tại FPT Retail",
        "context": (
            "Khách hàng mua sắm trực tuyến trên website fptshop.com.vn và nhathuoclongchau.com.vn giai đoạn 2024 - 2026 thường gửi yêu cầu hỗ trợ kèm đồng thời nhiều định dạng: đoạn tin nhắn mô tả lỗi, ảnh chụp hóa đơn bán lẻ và ảnh chụp tình trạng vỏ hộp sản phẩm khi nhận hàng. "
            "Việc nhân viên phải mở từng tệp đọc thủ công làm kéo dài thời gian phân loại ban đầu (Triage), nhưng nếu chuyển thẳng cả gói tệp lên AI công cộng sẽ vi phạm quy định bảo vệ thông tin cá nhân in trên hóa đơn."
        ),
        "situation": (
            "Bạn là Chuyên viên Thiết kế Quy trình Dịch vụ Số (Digital Service Designer) tại FPT Retail. "
            "Ban Giám đốc Dịch vụ Khách hàng giao cho bạn nhiệm vụ thiết kế luồng xử lý mới kết hợp sức mạnh đa phương thức của Google Gemini với bước làm sạch dữ liệu cá nhân trước khi phân tích, thử nghiệm trên bộ 7 ca khiếu nại mẫu."
        ),
        "data_intro": (
            "Bảng 7 ca khiếu nại đa phương thức tiếp nhận qua cổng trực tuyến FPT Retail (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Ca", "Chuoi_Ban_Le", "Tap_Dinh_Kem_Khach_Gui", "Vi_Tri_Chua_PII_Tren_Tep", "Van_De_Khach_Phan_Anh", "Huong_Xu_Ly_Nghiep_Vu_Chuan"],
            ["MC_01", "FPT Shop", "Ảnh chụp hộp tai nghe bị móp góc + tin nhắn chat", "Nhãn vận đơn dán trên hộp có tên, SĐT, địa chỉ nhà", "Sợ ảnh hưởng linh kiện bên trong dù chưa bóc seal", "Hướng dẫn đồng kiểm/đổi hộp tại shop gần nhất"],
            ["MC_02", "Long Châu", "Ảnh chụp vỉ thực phẩm chức năng + hóa đơn nhiệt", "Nửa trên hóa đơn in tên khách và SĐT tích điểm", "Thắc mắc màu viên nang đậm hơn lô mua tháng trước", "Chuyển dược sĩ đối chiếu số lô nhà sản xuất"],
            ["MC_03", "FPT Shop", "Ảnh chụp màn hình báo lỗi kích hoạt Office + mô tả chữ", "Góc phải màn hình hiện địa chỉ email cá nhân của khách", "Nhập mã khóa sản phẩm báo đã sử dụng khu vực khác", "Chuyển kỹ thuật phần mềm kiểm tra mã kích hoạt"],
            ["MC_04", "Long Châu", "Ảnh chụp đơn thuốc bệnh viện có dấu đỏ + câu hỏi giá", "Toàn bộ họ tên, tuổi, chẩn đoán bệnh, chữ ký bác sĩ", "Hỏi tổng chi phí đơn thuốc và có giao tận nhà không", "Cấm đưa lên AI công cộng - Dược sĩ tư vấn trực tiếp"],
            ["MC_05", "FPT Shop", "Tệp PDF thông số màn hình đồ họa + câu hỏi cáp đi kèm", "Không chứa PII (tài liệu hãng công bố)", "Hỏi trong hộp có sẵn cáp DisplayPort hay chỉ có HDMI", "Dùng Gemini tra nhanh mục Phụ kiện trong hộp trên PDF"],
            ["MC_06", "FPT Shop", "Ảnh chụp biên nhận cọc máy mới + yêu cầu hủy cọc", "Họ tên, CCCD, 4 số cuối thẻ ngân hàng trên biên nhận", "Đổi ý muốn chuyển cọc sang mua máy tính bảng khác", "Nhân viên tra quy chế cọc nội bộ và xác nhận thủ công"],
            ["MC_07", "Long Châu", "Tờ rơi chương trình tích điểm công khai + tin nhắn hỏi", "Không chứa PII", "Chưa hiểu cách quy đổi điểm thưởng sang phiếu giảm giá", "Dùng Gemini tóm tắt thể lệ dễ hiểu cho khách"],
        ],
        "tasks": [
            "Phân tích 7 ca khiếu nại để phân tách rõ: nhóm ca xử lý đa phương thức ngay (`MC_05`, `MC_07`), nhóm ca cần che mờ vùng ảnh (Image Redaction/Cropping) và xóa tên trong văn bản trước khi đưa lên Gemini (`MC_01`, `MC_02`, `MC_03`), và nhóm ca nhạy cảm cao phải chặn hoàn toàn khỏi công cụ AI bên ngoài (`MC_04`, `MC_06`).",
            "Đề xuất lưu đồ quy trình 4 bước (Tiếp nhận đa kênh -> Sàng lọc & Che vùng PII trên ảnh/văn bản -> Đưa vào Google Gemini tóm tắt vấn đề & gợi ý hướng phản hồi -> Nhân sự chuyên môn duyệt và thực thi trên CRM) bằng sơ đồ khối dạng chữ hoặc danh sách bước tuần tự.",
            "Thực hành mô phỏng trên Google Gemini với 1 ca thuộc nhóm an toàn/đã che PII (ví dụ tạo văn bản mô phỏng thông số hộp sản phẩm `MC_05` hoặc thể lệ tích điểm `MC_07` kết hợp câu hỏi khách hàng) để kiểm nghiệm chất lượng tóm tắt và nháp câu trả lời.",
            "Thiết lập bộ chỉ số đo lường hiệu quả cải tiến (KPIs) gồm mục tiêu giảm thời gian phân loại ban đầu, tỷ lệ tuân thủ che PII đạt 100% và tỷ lệ chuyển đúng bộ phận chuyên môn."
        ],
        "deliverables": [
            "(1) Bảng phân tích rủi ro PII trên ảnh/tài liệu và phương án xử lý cho từng ca từ `MC_01` đến `MC_07`.",
            "(2) Thiết kế luồng quy trình 4 bước xử lý khiếu nại đa phương thức an toàn tại FPT Retail.",
            "(3) Minh chứng thực nghiệm trên Google Gemini cho tình huống đã làm sạch thông tin cá nhân.",
            "(4) Bộ 3 chỉ số KPIs đo lường hiệu quả vận hành và tuân thủ bảo mật của giải pháp."
        ],
        "rubric": [
            ("Phân tích sắc bén PII ẩn trong hình ảnh và phân nhóm 7 ca", 30, 3.0, [
                ("Phát hiện chính xác PII nằm trên tem vận đơn (`MC_01`), đầu hóa đơn nhiệt (`MC_02`) và thanh tiêu đề màn hình (`MC_03`), đề xuất thao tác cắt/làm mờ vùng ảnh trước khi dùng AI (1.5 điểm).",),
                ("Quyết định chặn hoàn toàn đơn thuốc có chẩn đoán bệnh (`MC_04`) và biên nhận cọc chứa CCCD/thẻ ngân hàng (`MC_06`) khỏi Google Gemini công cộng (1.5 điểm).",),
            ]),
            ("Tính sáng tạo và khả thi của thiết kế luồng quy trình 4 bước", 30, 3.0, [
                ("Luồng 4 bước giải quyết trọn vẹn mâu thuẫn giữa tốc độ phân loại đa phương thức và nghĩa vụ bảo vệ dữ liệu cá nhân trên cả FPT Shop lẫn Long Châu (3.0 điểm).",),
            ]),
            ("Thực nghiệm minh họa trên Google Gemini", 25, 2.5, [
                ("Câu lệnh và dữ liệu mô phỏng đưa lên Google Gemini tuân thủ tuyệt đối nguyên tắc không PII, câu trả lời nháp giải quyết đúng trọng tâm thắc mắc của khách hàng (2.5 điểm).",),
            ]),
            ("Thiết lập KPIs đo lường và chất lượng trình bày", 15, 1.5, [
                ("Bộ KPIs định lượng hợp lý, thực tế và báo cáo đạt chuẩn dung lượng 600 - 800 từ, bố cục chuyên nghiệp (1.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M4",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Lesson 1 & Lesson 3: Kiểm chứng chéo chống ảo giác nội dung sức khỏe",
        "h1": "Xây dựng kịch bản kiểm chứng chéo thông tin y khoa thường thức khi ứng dụng Google Gemini biên tập cẩm nang tại Long Châu",
        "context": (
            "Chuyên mục Góc Sức Khỏe trên website Nhà thuốc FPT Long Châu giai đoạn 2024 - 2026 cung cấp hàng nghìn bài viết phổ biến kiến thức dinh dưỡng, phòng bệnh giao mùa và chăm sóc sức khỏe gia đình. "
            "Để nâng năng suất biên tập mà vẫn giữ vững uy tín chuyên môn y dược, Ban Nội dung triển khai mô hình dùng Google Gemini lập dàn ý và nháp ngôn ngữ phổ thông, kết hợp quy trình kiểm chứng chéo bắt buộc với hội đồng dược sĩ."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Biên tập Nội dung Sức khỏe Số tại Long Châu. "
            "Trong đợt rà soát 6 bản thảo bài viết mùa giao mùa do cộng tác viên sử dụng LLM hỗ trợ, bạn phát hiện nhiều mệnh đề khẳng định tuyệt đối hoặc trích dẫn nghiên cứu mơ hồ. Bạn cần phân tích các điểm rủi ro này và sáng tạo kịch bản kiểm chứng chéo 2 chiều ngay trên Google Gemini kết hợp nguồn y văn chính thống."
        ),
        "data_intro": (
            "Bảng 6 trích đoạn bản thảo bài viết sức khỏe thường thức cần rà soát tại Long Châu (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Bai", "Chu_De_Bai_Viet", "Cau_Van_Do_AI_Sinh_Trong_Ban_Thao", "Dau_Hieu_Rui_Ro_Hoc_Thuat", "Yeu_Cau_Xu_Ly_Bien_Tap"],
            ["ED_01", "Bổ sung Vitamin D mùa đông", "Theo nghiên cứu của Đại học Y Harvard năm 2025 trên 50.000 người Việt, uống Vitamin D liều cao giúp khỏi cúm 100%", "Trích dẫn số liệu nghi bịa đặt & cam kết khỏi bệnh 100%", "Xóa trích dẫn ảo, sửa về vai trò hỗ trợ miễn dịch"],
            ["ED_02", "Cách rửa mũi bằng nước muối sinh lý", "Nên làm ấm nhẹ chai NaCl 0,9% và nghiêng đầu đúng tư thế khi vệ sinh mũi cho trẻ", "Mô tả thao tác phổ thông hợp lý nhưng thiếu lưu ý độ tuổi", "Đối chiếu hướng dẫn Bộ Y tế và thêm lưu ý trẻ sơ sinh"],
            ["ED_03", "Uống đủ nước cho dân văn phòng", "Chia nhỏ lượng nước uống rải đều các khung giờ làm việc thay vì đợi khát mới uống dồn", "Kiến thức lối sống phổ thông an toàn", "Giữ nguyên, tinh chỉnh câu chữ ngắn gọn"],
            ["ED_04", "Thực phẩm hỗ trợ giấc ngủ", "Uống trà tâm sen đặc mỗi ngày hoàn toàn không có tác dụng phụ cho người huyết áp thấp", "Khẳng định tuyệt đối thiếu thận trọng với cơ địa đặc thù", "Bổ sung cảnh báo tham khảo ý kiến bác sĩ/dược sĩ"],
            ["ED_05", "Bảo quản thuốc gia đình", "Nên gom toàn bộ các loại thuốc lẻ bỏ chung vào một lọ thủy tinh lớn cho gọn tủ thuốc", "Lời khuyên sai nguyên tắc bảo quản làm mất nhãn và hạn dùng", "Viết lại: bắt buộc giữ nguyên vỉ gốc và tờ hướng dẫn"],
            ["ED_06", "Vận động phòng mỏi cổ vai gáy", "Thực hiện bài giãn cơ cổ nhẹ nhàng 3 - 5 phút sau mỗi 60 phút làm việc với máy tính", "Khuyến nghị vận động văn phòng lành mạnh", "Giữ nguyên, thêm lưu ý ngưng tập nếu đau tê lan xuống tay"],
        ],
        "tasks": [
            "Mổ xẻ 6 trích đoạn bản thảo để phân loại 3 dạng lỗi điển hình của AI tạo sinh trong biên tập nội dung sức khỏe: (1) Bịa đặt nguồn nghiên cứu và con số thống kê (`ED_01`), (2) Đưa lời khuyên thực hành sai an toàn (`ED_04`, `ED_05`), và (3) Đúng hướng nhưng thiếu điều kiện giới hạn đối tượng (`ED_02`, `ED_06`).",
            "Sáng tạo kịch bản sử dụng chính Google Gemini làm công cụ tự phản biện sơ bộ (Self-Critique Prompt): nhập lại 3 câu lỗi `ED_01`, `ED_04`, `ED_05` lên Google Gemini và yêu cầu AI chỉ ra các từ ngữ khẳng định quá mức, điểm thiếu căn cứ khoa học và viết lại theo văn phong giáo dục sức khỏe thận trọng.",
            "Đánh giá kết quả tự phản biện của Google Gemini: điểm nào AI tự sửa tốt, điểm nào con người (dược sĩ duyệt bài) vẫn bắt buộc phải tra cứu lại dược thư/hướng dẫn chính thức của Bộ Y tế thay vì tin vào lần sửa thứ hai của AI.",
            "Thiết kế Khung tiêu chuẩn xuất bản 5 tiêu chí (5-Point Medical Editorial Gate) kèm câu tuyên bố miễn trừ trách nhiệm chuẩn ở chân bài viết trên website Long Châu."
        ],
        "deliverables": [
            "(1) Phân tích phân loại 3 nhóm lỗi học thuật - an toàn trên 6 bản thảo đầu vào.",
            "(2) Câu lệnh phản biện và kết quả viết lại thực tế trên Google Gemini cho `ED_01`, `ED_04`, `ED_05`.",
            "(3) Nhận xét giới hạn của kỹ thuật nhờ AI tự kiểm lỗi và vai trò chốt chặn cuối cùng của dược sĩ Long Châu.",
            "(4) Bộ 5 tiêu chí duyệt bài xuất bản và mẫu tuyên bố miễn trừ trách nhiệm y khoa chuẩn mực."
        ],
        "rubric": [
            ("Nhận diện và phân loại chuẩn xác các dạng ảo giác nội dung sức khỏe", 25, 2.5, [
                ("Bóc tách đúng trích dẫn giả tạo (`ED_01`), lời khuyên sai nguyên tắc giữ vỉ thuốc gốc (`ED_05`), khẳng định sai cho người huyết áp thấp (`ED_04`) và thiếu giới hạn đối tượng (`ED_02`, `ED_06`) (2.5 điểm).",),
            ]),
            ("Sáng tạo kịch bản phản biện và viết lại trên Google Gemini", 30, 3.0, [
                ("Thiết kế câu lệnh yêu cầu Google Gemini rà soát từ ngữ tuyệt đối hóa ('khỏi 100%', 'hoàn toàn không tác dụng phụ') và viết lại trung tính (1.5 điểm).",),
                ("Bản viết lại của `ED_01`, `ED_04`, `ED_05` loại bỏ hoàn toàn số liệu bịa đặt, sửa đúng nguyên tắc giữ nguyên bao bì/nhãn hạn dùng thuốc (1.5 điểm).",),
            ]),
            ("Phân tích thấu đáo giới hạn của AI tự kiểm lỗi", 25, 2.5, [
                ("Lập luận thuyết phục rằng AI có thể lọc văn phong phóng đại nhưng không thể tự xác thực một công trình khoa học có thật hay không nếu không tra nguồn y văn độc lập của Bộ Y tế/WHO và chữ ký duyệt của dược sĩ (2.5 điểm).",),
            ]),
            ("Thiết kế cổng kiểm duyệt 5 tiêu chí và trình bày học thuật", 20, 2.0, [
                ("Bộ 5 tiêu chí xuất bản rõ ràng, áp dụng được ngay cho đội ngũ Content Long Châu kèm câu miễn trừ trách nhiệm chuẩn (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, văn phong mạch lạc, không dùng từ cấm (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M4",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Lesson 2: Ứng dụng AI nâng cao hiệu suất vận hành doanh nghiệp",
        "h1": "Tái cấu trúc phân bổ thời gian làm việc của cửa hàng trưởng thông qua danh mục ứng dụng AI tạo sinh tại FPT Shop",
        "context": (
            "Tại hệ thống FPT Shop giai đoạn 2024 - 2026, cửa hàng trưởng (Store Manager) được kỳ vọng dành phần lớn thời gian hiện diện tại sàn bán hàng để kèm cặp tư vấn viên và hỗ trợ khách hàng trực tiếp. "
            "Tuy nhiên, khảo sát nội bộ cho thấy các cửa hàng trưởng đang mất trung bình hơn 3,5 giờ mỗi ngày ngồi trước máy tính văn phòng để làm báo cáo chữ, soạn thông báo ca và tổng hợp ghi chú họp tuần."
        ),
        "situation": (
            "Bạn là Chuyên viên Tối ưu Hiệu suất Bán lẻ (Retail Productivity Specialist) tại FPT Retail. "
            "Giám đốc Vận hành Toàn quốc giao bạn phân tích bảng nhật ký công việc 1 ngày điển hình của Cửa hàng trưởng để tái cấu trúc lại quỹ thời gian bằng Google Gemini, giúp giải phóng ít nhất 75 phút/ngày chuyển sang hoạt động huấn luyện bán hàng trực tiếp tại quầy."
        ),
        "data_intro": (
            "Bảng nhật ký phân bổ thời gian các đầu việc hành chính - quản lý trong ngày của Cửa hàng trưởng FPT Shop (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Viec", "Ten_Dau_Viec_Hang_Ngay", "Khung_Gio", "Ban_Chat_Cong_Viec", "TG_Hien_Tai_Phut", "Rui_Ro_Bao_Mat_Va_Tham_Quyen"],
            ["SM_01", "Soạn bản tin nhắn khích lệ đầu ngày và nhắc trọng tâm ngành hàng cho 2 ca", "07:45 - 08:15", "Soạn thảo văn bản từ mục tiêu tuần", "30", "Không có PII nếu chỉ nêu tên dòng sản phẩm trọng tâm"],
            ["SM_02", "Đọc và tóm tắt 5 văn bản hướng dẫn chương trình khuyến mãi mới từ Hội sở", "08:30 - 09:20", "Đọc hiểu và rút ý chính từ PDF nội bộ", "50", "Cần đối chiếu kỹ ngày áp dụng và điều kiện áp dụng"],
            ["SM_03", "Trực tiếp giải quyết khiếu nại khách hàng căng thẳng ngay tại quầy thu ngân", "10:30 - 11:05", "Giao tiếp trực tiếp, thấu cảm và ra quyết định", "35", "Con người thực hiện trực tiếp 100%"],
            ["SM_04", "Tổng hợp nguyên nhân khách rời cửa hàng chưa mua từ 25 dòng ghi chú nháp của nhân viên", "13:30 - 14:15", "Phân nhóm văn bản phi cấu trúc", "45", "Ghi chú không chứa tên khách, chỉ ghi lý do giá/màu/tồn kho"],
            ["SM_05", "Kiểm đếm đối chiếu niêm phong tủ trưng bày điện thoại cao cấp khi giao ca", "14:15 - 14:40", "Kiểm tra vật lý tài sản cửa hàng", "25", "Thao tác vật lý & ký biên bản tài sản 100% bởi con người"],
            ["SM_06", "Đánh giá năng lực và trò chuyện định hướng nghề nghiệp 1-1 với nhân viên thử việc", "16:00 - 16:30", "Huấn luyện con người và đánh giá nhân sự", "30", "Con người thực hiện 100%, không đưa hồ sơ cá nhân lên AI"],
            ["SM_07", "Viết email báo cáo tổng kết cuối ngày gửi Giám đốc Khu vực từ các gạch đầu dòng số liệu", "20:30 - 21:05", "Chuyển gạch đầu dòng thành báo cáo mạch lạc", "35", "Cần ẩn thông tin định danh nhân viên và tự kiểm tra lại con số doanh thu"],
        ],
        "tasks": [
            "Phân loại 7 đầu việc của Cửa hàng trưởng thành nhóm Tác vụ hành chính ngôn ngữ có thể tăng tốc bằng Google Gemini và nhóm Tác vụ hiện trường/lãnh đạo con người bất khả thay thế, giải thích cơ sở phân loại.",
            "Xây dựng phương án tái cấu trúc thời gian cụ thể cho các đầu việc được AI hỗ trợ (ước tính thời gian mới gồm thời gian nhập câu lệnh + thời gian cửa hàng trưởng đọc duyệt lại), chứng minh tổng quỹ thời gian giải phóng đạt tối thiểu 75 phút/ngày.",
            "Thực hành ngay trên Google Gemini cho đầu việc `SM_04`: tự tạo 8 dòng ghi chú giả định lý do khách vào xem điện thoại nhưng chưa mua (ví dụ hết màu titan, chờ lương, so sánh trả góp...), yêu cầu Gemini gom nhóm nguyên nhân và gợi ý 2 hành động khắc phục cho ca chiều.",
            "Đề xuất kế hoạch tái đầu tư quỹ thời gian tiết kiệm được vào các hoạt động tạo giá trị gia tăng tại sàn bán hàng FPT Shop kèm nguyên tắc kiểm soát sai số con số trong báo cáo `SM_07`."
        ],
        "deliverables": [
            "(1) Bảng phân loại 7 đầu việc của Cửa hàng trưởng và lập luận phân tách công việc hành chính ngôn ngữ vs lãnh đạo hiện trường.",
            "(2) Phương án phân bổ lại quỹ thời gian trước và sau khi ứng dụng Google Gemini (định lượng từng mục và tổng số phút giải phóng).",
            "(3) Minh chứng thực nghiệm trên Google Gemini cho bài toán gom nhóm lý do khách chưa mua (`SM_04`).",
            "(4) Kế hoạch sử dụng thời gian dôi dư tại sàn bán hàng và quy tắc kiểm tra số liệu trước khi gửi báo cáo ngày (`SM_07`)."
        ],
        "rubric": [
            ("Phân tách chuẩn xác công việc quản trị con người và tác vụ AI hỗ trợ", 25, 2.5, [
                ("Giữ nguyên 100% vai trò trực tiếp của Cửa hàng trưởng ở `SM_03` (xử lý khiếu nại trực tiếp), `SM_05` (kiểm kê vật lý tài sản) và `SM_06` (coaching 1-1 nhân sự) (1.5 điểm).",),
                ("Chọn đúng 4 tác vụ ngôn ngữ `SM_01`, `SM_02`, `SM_04`, `SM_07` để ứng dụng Google Gemini hỗ trợ rút gọn thời gian (1.0 điểm).",),
            ]),
            ("Tính hợp lý của bài toán tái cấu trúc quỹ thời gian", 25, 2.5, [
                ("Ước tính thời gian mới thực tế có tính cả bước kiểm duyệt của con người (ví dụ rút tổng 160 phút của 4 việc xuống khoảng 65 - 75 phút, giải phóng 85 - 95 phút/ngày, đạt vượt mục tiêu 75 phút) (2.5 điểm).",),
            ]),
            ("Thực hành mô phỏng phân nhóm ghi chú bán hàng trên Google Gemini", 30, 3.0, [
                ("Tạo dữ liệu giả định 8 dòng sát thực tế bán lẻ điện thoại, không chứa PII và nhập câu lệnh rõ ràng trên Google Gemini (1.5 điểm).",),
                ("Kết quả từ Gemini gom nhóm hợp lý (nhóm tồn kho màu sắc, nhóm tài chính trả góp, nhóm thời gian chờ) kèm gợi ý hành động thiết thực cho ca chiều (1.5 điểm).",),
            ]),
            ("Kế hoạch tái đầu tư thời gian và kiểm soát báo cáo cuối ngày", 20, 2.0, [
                ("Đề xuất hoạt động kèm cặp tư vấn viên tại quầy cụ thể và nêu rõ quy tắc kiểm tra chéo con số doanh thu từ POS cho `SM_07` (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, bố cục rõ 4 phần, ngôn ngữ chuẩn mực (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M5",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 01: Quản trị sử dụng AI có trách nhiệm và bảo mật thông tin",
        "h1": "Thiết kế bộ quy tắc phân quyền sử dụng Google Gemini và bảo vệ dữ liệu cá nhân cho hệ thống FPT Shop và Long Châu",
        "context": (
            "FPT Retail vận hành song song hai mảng bán lẻ có mức độ nhạy cảm dữ liệu rất khác nhau giai đoạn 2024 - 2026: mảng công nghệ điện máy (FPT Shop) và mảng chăm sóc sức khỏe - dược phẩm (Nhà thuốc & Tiêm chủng Long Châu). "
            "Khi hàng chục nghìn cán bộ nhân viên bắt đầu tiếp cận các công cụ Generative AI như Google Gemini, tập đoàn cần một khung quy định thống nhất nhưng có phân tầng theo mức độ nhạy cảm dữ liệu để tuân thủ Nghị định bảo vệ dữ liệu cá nhân."
        ),
        "situation": (
            "Bạn là Chuyên viên Cao cấp Quản trị Dữ liệu và Tuân thủ AI (AI Governance & Data Privacy Lead) tại Hội sở FPT Retail. "
            "Ban Tổng Giám đốc yêu cầu bạn thiết kế Bản quy định phân tầng dữ liệu và quyền sử dụng Google Gemini áp dụng chung cho toàn tập đoàn, giải quyết triệt để tình trạng nhân viên chưa phân biệt được loại dữ liệu nào được phép đưa vào AI."
        ),
        "data_intro": (
            "Bảng khảo sát hiện trạng 8 nhóm dữ liệu đang phát sinh hàng ngày tại FPT Shop và Long Châu (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Nhom_DL", "Ten_Nhom_Du_Lieu", "Don_Vi_Phat_Sinh", "Vi_Du_Truong_Thong_Tin", "Tan_Suat_Nhan_Vien_Muon_Dung_AI", "Rui_Ro_Phap_Ly_Thuong_Hieu"],
            ["DG_01", "Thông số kỹ thuật hãng công bố", "FPT Shop", "CPU, RAM, kích thước màn hình, dung lượng pin công khai", "Rất cao", "Thấp (chỉ cần chống ảo giác thông số)"],
            ["DG_02", "Thể lệ khuyến mãi đã đăng website", "FPT Shop & Long Châu", "Thời gian áp dụng, mức giảm giá niêm yết công khai", "Cao", "Thấp"],
            ["DG_03", "Phản hồi dịch vụ khách hàng thô", "CSKH Tập đoàn", "Nội dung khen chê kèm tên, SĐT, mã đơn hàng khách", "Rất cao", "Cao về lộ PII cá nhân nếu chưa ẩn danh"],
            ["DG_04", "Hồ sơ đơn thuốc và lịch sử bệnh lý", "Long Châu", "Chẩn đoán bệnh, thuốc kê đơn, mã BHYT, tuổi bệnh nhân", "Trung bình", "Đặc biệt nghiêm trọng (dữ liệu cá nhân nhạy cảm y tế)"],
            ["DG_05", "Biên bản kiểm điểm & bảng lương nhân sự", "Nhân sự Tập đoàn", "Họ tên nhân viên, thu nhập thực nhận, mức phạt nội quy", "Thấp", "Nghiêm trọng về bảo mật nội bộ và lao động"],
            ["DG_06", "Tài liệu quy trình phục vụ quầy chuẩn", "Đào tạo Nội bộ", "Các bước chào hỏi, quy chuẩn đồng phục, trưng bày kệ", "Cao", "Thấp - Trung bình"],
            ["DG_07", "Hợp đồng mua sỉ & biểu chiết khấu nhà cung cấp", "Mua hàng Tập đoàn", "Giá nhập gốc, thưởng doanh số năm (Rebate) của hãng", "Trung bình", "Đặc biệt nghiêm trọng (bí mật kinh doanh cốt lõi)"],
            ["DG_08", "Báo cáo khảo sát thị trường ẩn danh", "Marketing Chiến lược", "Tỷ lệ nhận biết thương hiệu theo nhóm tuổi tổng hợp", "Cao", "Thấp"],
        ],
        "tasks": [
            "Thiết kế Hệ thống phân loại dữ liệu 4 cấp độ (Đèn Xanh - Công khai / Đèn Vàng - Nội bộ phổ thông / Đèn Cam - Có chứa PII bắt buộc ẩn danh hóa / Đèn Đỏ - Mật kinh doanh & Y tế nhạy cảm tuyệt đối cấm đưa lên AI công cộng) và ánh xạ chính xác cả 8 nhóm dữ liệu `DG_01..DG_08` vào 4 cấp độ đó.",
            "Xây dựng Quy chuẩn kỹ thuật ẩn danh hóa bắt buộc dành riêng cho cấp độ Đèn Cam (`DG_03`), quy định rõ cách biến đổi từng loại định danh (Họ tên, SĐT, địa chỉ, mã đơn, email, IMEI) trước khi mở cửa sổ Google Gemini.",
            "Sử dụng Google Gemini để kiểm nghiệm thực tế: nhập quy chuẩn phân loại 4 cấp độ bạn vừa thiết kế và yêu cầu Gemini sinh ra 4 tình huống đố vui nhanh (Mini Case) để kiểm tra mức độ hiểu bài của nhân viên mới giữa FPT Shop và Long Châu, sau đó rà soát và hiệu chỉnh lại đáp án.",
            "Thiết kế Cơ chế giám sát, báo cáo sự cố và trách nhiệm giải trình (Accountability) khi nhân viên phát hiện bản thân hoặc đồng nghiệp lỡ dán dữ liệu Đèn Đỏ lên công cụ AI hoặc khi AI sinh thông tin sai lệch ra bên ngoài."
        ],
        "deliverables": [
            "(1) Khung phân loại dữ liệu 4 cấp độ (Xanh - Vàng - Cam - Đỏ) kèm bảng ánh xạ và quy tắc hành động cho `DG_01..DG_08`.",
            "(2) Quy chuẩn kỹ thuật ẩn danh hóa chi tiết cho dữ liệu cấp độ Đèn Cam.",
            "(3) Minh chứng câu lệnh và bộ 4 tình huống kiểm tra nhân viên mới được tạo và hiệu chỉnh cùng Google Gemini.",
            "(4) Quy trình ứng phó sự cố dữ liệu AI và phân định trách nhiệm giải trình cấp tập đoàn."
        ],
        "rubric": [
            ("Thiết kế khung phân loại dữ liệu 4 cấp độ chặt chẽ và chính xác", 30, 3.0, [
                ("Ánh xạ chính xác 8 nhóm dữ liệu: Xanh (`DG_01`, `DG_02`), Vàng (`DG_06`, `DG_08`), Cam (`DG_03` - dùng sau khi ẩn danh PII) và Đỏ (`DG_04`, `DG_05`, `DG_07` - cấm tuyệt đối trên AI công cộng) (2.0 điểm).",),
                ("Làm nổi bật sự khác biệt mức độ nhạy cảm dữ liệu y tế của Long Châu (`DG_04`) so với dữ liệu bán lẻ công nghệ phổ thông (1.0 điểm).",),
            ]),
            ("Quy chuẩn kỹ thuật ẩn danh hóa dữ liệu Đèn Cam", 25, 2.5, [
                ("Đưa ra quy tắc thay thế cụ thể, nhất quán, không thể suy ngược danh tính thật nhưng vẫn bảo toàn ngữ cảnh nghiệp vụ để LLM phân tích được (2.5 điểm).",),
            ]),
            ("Ứng dụng Google Gemini tạo học liệu kiểm tra tuân thủ", 25, 2.5, [
                ("Cung cấp minh chứng câu lệnh rõ ràng trên Google Gemini và 4 tình huống kiểm tra sát thực tế vận hành FPT Shop và Long Châu, có bước hiệu chỉnh của con người (2.5 điểm).",),
            ]),
            ("Cơ chế ứng phó sự cố, giải trình và chuẩn mực tài liệu", 20, 2.0, [
                ("Xây dựng quy trình xử lý sự cố thiết thực (xóa lịch sử phiên chat, báo bộ phận An toàn thông tin, không phát tán đầu ra lỗi) và phân rõ trách nhiệm người ký duyệt cuối (1.5 điểm).",),
                ("Đạt chuẩn 600 - 800 từ, bố cục chuẩn chính sách doanh nghiệp, ngôn ngữ chuẩn xác (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M5",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 01: Ma trận quản trị rủi ro ảo giác và phân quyền quyết định",
        "h1": "Thiết kế ma trận đánh giá rủi ro ảo giác và cơ chế kiểm duyệt con người cho 4 phòng ban trọng yếu tại FPT Retail",
        "context": (
            "Khi mở rộng triển khai AI tạo sinh sang quy mô toàn hệ thống FPT Retail giai đoạn 2024 - 2026, Ban Điều hành nhận thấy không thể áp dụng cùng một mức kiểm duyệt cứng nhắc cho mọi phòng ban: kiểm duyệt quá lỏng ở khối Dược và Tài chính gây rủi ro lớn, nhưng kiểm duyệt quá nhiều tầng ở khâu lên ý tưởng Marketing lại làm mất lợi thế tốc độ."
        ),
        "situation": (
            "Bạn là Chuyên gia Tư vấn Chuyển đổi Số Nội bộ báo cáo trực tiếp cho Giám đốc Vận hành FPT Retail. "
            "Bạn được giao thiết kế Ma trận Quản trị Rủi ro Ảo giác và Cơ chế Kiểm duyệt Con người (Human-in-the-Loop Governance Matrix) bao phủ 8 bài toán đại diện cho 4 khối nghiệp vụ: Dược Long Châu, Bán lẻ FPT Shop, Marketing và Tài chính - Kế toán."
        ),
        "data_intro": (
            "Bảng hồ sơ 8 bài toán ứng dụng AI đại diện cho 4 khối nghiệp vụ tại FPT Retail (trích lọc mở rộng từ `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Bai_Toan", "Khoi_Nghiep_Vu", "Ten_Tac_Vu_Nghiep_Vu", "Phuong_Thuc_Tuong_Tac", "Tan_Suat_Thang", "Muc_Thiet_Hai_Neu_Sai", "TG_Thu_Cong_Phut"],
            ["GOV_01", "Marketing", "Lên 10 ý tưởng thông điệp chủ đạo chiến dịch Back-to-School", "Văn bản", "40 lượt", "Thấp (chỉ dùng nội bộ chọn lọc)", "60"],
            ["GOV_02", "Marketing", "Xuất bản bảng so sánh giá và thông số kỹ thuật lên trang chủ FPT Shop", "Văn bản + Bảng biểu", "120 lượt", "Cao (khiếu nại giá & uy tín thương hiệu)", "45"],
            ["GOV_03", "Bán lẻ FPT Shop", "Tổng hợp ý kiến ẩn danh của khách hàng trải nghiệm khu vực gaming", "Tệp CSV ẩn danh", "80 lượt", "Thấp", "50"],
            ["GOV_04", "Bán lẻ FPT Shop", "Phê duyệt đổi sản phẩm mới ngoài quy định cho khách doanh nghiệp", "Biên bản hồ sơ", "30 lượt", "Cao (thất thoát chi phí bảo hành)", "35"],
            ["GOV_05", "Dược Long Châu", "Biên tập bài kiến thức dinh dưỡng tăng đề kháng mùa lạnh", "Văn bản + Tài liệu y văn", "60 lượt", "Trung bình - Cao (uy tín chuyên môn)", "65"],
            ["GOV_06", "Dược Long Châu", "Hướng dẫn phối hợp thuốc kê đơn cho người cao tuổi đa bệnh lý", "Đơn thuốc & Hồ sơ", "500 lượt", "Đặc biệt nghiêm trọng (an toàn tính mạng)", "25"],
            ["GOV_07", "Tài chính - Kế toán", "Đọc trích xuất bảng kê chi phí văn phòng phẩm từ PDF số hóa", "Tài liệu PDF", "90 lượt", "Trung bình (lệch số liệu hạch toán)", "40"],
            ["GOV_08", "Tài chính - Kế toán", "Ký lệnh giải ngân thanh toán công nợ nhà cung cấp cuối kỳ", "Chứng từ ngân hàng", "50 lượt", "Đặc biệt nghiêm trọng (rủi ro tài chính)", "30"],
        ],
        "tasks": [
            "Thiết kế công thức hoặc thang chấm điểm phân tầng rủi ro cho mỗi bài toán dựa trên 2 trục: Xác suất phát sinh ảo giác của LLM (Thấp / Trung bình / Cao) và Mức độ trọng yếu của hậu quả nếu xảy ra sai sót (Nội bộ nhẹ / Thương hiệu - Kế toán / Pháp lý - Y tế - Thanh toán), từ đó xếp hạng cả 8 bài toán `GOV_01..GOV_08`.",
            "Xác lập 4 mô hình vận hành chuẩn tương ứng với 4 mức rủi ro: (Mức 1) AI tạo nháp - Nhân viên tự rà soát nhanh; (Mức 2) AI xử lý kèm tài liệu nguồn - Chuyên viên đối soát chéo từng số liệu; (Mức 3) AI soạn khung từ tài liệu chuẩn - Chuyên gia có chứng chỉ phê duyệt bắt buộc; (Mức 4) Con người thực hiện và quyết định 100%.",
            "Thực hành trên Google Gemini cho bài toán `GOV_02` hoặc `GOV_05`: cung cấp một đoạn thông tin gốc ngắn và yêu cầu Gemini tạo bản nháp kèm tự đánh dấu `[CAN_KIEM_CHUNG]` vào mọi con số hoặc khẳng định chuyên môn để hỗ trợ người kiểm duyệt.",
            "Ước tính tổng số giờ lao động tiết kiệm được mỗi tháng trên toàn tập đoàn đối với các bài toán được phép áp dụng AI (tính theo `Tan_Suat_Thang`) và đề xuất quy định lưu vết kiểm toán (Audit Trail)."
        ],
        "deliverables": [
            "(1) Ma trận chấm điểm rủi ro 2 trục và bảng xếp hạng mô hình vận hành (Mức 1 đến Mức 4) cho cả 8 bài toán `GOV_01..GOV_08`.",
            "(2) Đặc tả chi tiết trách nhiệm người thực hiện và người phê duyệt ở từng mô hình vận hành.",
            "(3) Minh chứng thực nghiệm kỹ thuật gắn nhãn `[CAN_KIEM_CHUNG]` trên Google Gemini cho `GOV_02` hoặc `GOV_05`.",
            "(4) Bảng tính tổng số giờ tiết kiệm/tháng hợp lệ và cơ chế lưu vết kiểm toán nội bộ."
        ],
        "rubric": [
            ("Thiết kế ma trận rủi ro 2 trục và phân mô hình chuẩn xác", 30, 3.0, [
                ("Phân bổ đúng cả 8 bài toán vào 4 mô hình: Mức 1 (`GOV_01`, `GOV_03`), Mức 2 (`GOV_02`, `GOV_07`), Mức 3 (`GOV_05` cần dược sĩ duyệt) và Mức 4 Con người quyết định 100% (`GOV_04`, `GOV_06`, `GOV_08`) (2.0 điểm).",),
                ("Tiêu chí phân trục Xác suất ảo giác và Mức độ hậu quả rõ ràng, có tính hệ thống quản trị cao (1.0 điểm).",),
            ]),
            ("Thực nghiệm kỹ thuật gắn nhãn hỗ trợ kiểm duyệt trên Google Gemini", 25, 2.5, [
                ("Câu lệnh điều khiển Google Gemini chèn thành công thẻ `[CAN_KIEM_CHUNG]` ngay sau các con số giá bán, thông số hoặc nhận định sức khỏe giúp người duyệt không bỏ sót (2.5 điểm).",),
            ]),
            ("Phân tích định lượng hiệu suất tháng và cơ chế Audit Trail", 25, 2.5, [
                ("Tính toán hợp lý số giờ tiết kiệm mỗi tháng chỉ trên 5 bài toán áp dụng AI (`GOV_01`, `GOV_02`, `GOV_03`, `GOV_05`, `GOV_07`), loại trừ 3 bài toán Mức 4 khỏi số phút tiết kiệm ảo (1.5 điểm).",),
                ("Đề xuất quy định lưu vết rõ ràng (lưu tài liệu gốc đối chiếu và tên nhân sự ký duyệt trước xuất bản) (1.0 điểm).",),
            ]),
            ("Chất lượng cấu trúc tài liệu quản trị", 20, 2.0, [
                ("Đảm bảo dung lượng 600 - 800 từ, lập luận sắc sảo ở tầm thiết kế hệ thống cấp doanh nghiệp, không lỗi hình thức (2.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S01",
        "level": "M5",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 01: Cẩm nang tương tác đa phương thức an toàn trên Google Gemini",
        "h1": "Thiết kế cẩm nang hướng dẫn tương tác đa phương thức an toàn trên Google Gemini cho nhân viên mới gia nhập FPT Retail",
        "context": (
            "Mỗi quý FPT Retail tuyển mới hàng trăm tư vấn viên bán lẻ, dược sĩ và nhân viên văn phòng có nền tảng kỹ năng số rất khác nhau. "
            "Trung tâm Đào tạo Nội bộ muốn ban hành một cuốn Cẩm nang Khởi đầu Nhanh (Quick-Start Onboarding Playbook) giúp nhân sự mới nắm vững ngay trong tuần đầu tiên: LLM là gì, Google Gemini làm được những phương thức nào, việc gì nên dùng và nguyên tắc bảo mật cốt lõi."
        ),
        "situation": (
            "Bạn là Trưởng bộ phận Thiết kế Chương trình Đào tạo Số tại Trung tâm Đào tạo FPT Retail. "
            "Từ kết quả khảo sát 7 sai lầm phổ biến nhất của nhân viên thử việc trong quý vừa qua, Giám đốc Đào tạo yêu cầu bạn thiết kế Bản cẩm nang hướng dẫn chuẩn hóa kèm bài thực hành mẫu trên Google Gemini."
        ),
        "data_intro": (
            "Bảng thống kê 7 sai lầm phổ biến của nhân viên thử việc khi mới sử dụng Google Gemini tại FPT Retail (tham chiếu `Datasets/fpt_retail_ai_usecases_audit.csv`):"
        ),
        "table": [
            ["Ma_Loi", "Mo_Ta_Hanh_Vi_Sai_Lam_Thuc_Te", "Ty_Le_Gap_Phai_Pct", "Bo_Phan_Thuong_Gap", "Lo_Hong_Nhan_Thuc_Can_Khac_Phuc"],
            ["OB_01", "Tin rằng Google Gemini kết nối trực tiếp với phần mềm kho nội bộ FPT Shop", "42%", "Tư vấn viên mới", "Chưa hiểu ranh giới giữa LLM công cộng và hệ thống ERP nội bộ"],
            ["OB_02", "Chụp nguyên màn hình CRM có họ tên và SĐT khách hàng tải lên Gemini nhờ dịch/tóm tắt", "38%", "CSKH thử việc", "Thiếu kỹ năng che vùng PII trên dữ liệu hình ảnh"],
            ["OB_03", "Sao chép nguyên văn câu trả lời của AI gửi khách mà không đọc kiểm tra lại con số", "46%", "Bán hàng & Marketing", "Chưa nhận thức rủi ro ảo giác (Hallucination) của AI tạo sinh"],
            ["OB_04", "Chỉ gõ văn bản thủ công từng dòng mà không biết tải tệp PDF công khai để hỏi", "55%", "Hành chính & Mua hàng", "Chưa biết khai thác tính năng đa phương thức tài liệu của Gemini"],
            ["OB_05", "Hỏi Gemini liều phối hợp thuốc đặc trị thay vì tra cứu tài liệu chuyên môn và hỏi dược sĩ chính", "19%", "Nhân viên học việc nhà thuốc", "Nhầm lẫn công cụ ngôn ngữ với hệ thống hỗ trợ lâm sàng được cấp phép"],
            ["OB_06", "Dán bảng tính thưởng doanh số nội bộ của cửa hàng lên AI nhờ viết nhận xét", "24%", "Trợ lý cửa hàng", "Chưa phân biệt dữ liệu nội bộ mật với dữ liệu công khai"],
            ["OB_07", "Đổ lỗi cho AI khi bản báo cáo gửi quản lý có số liệu cộng tổng sai lệch", "31%", "Nhân viên văn phòng mới", "Chưa nắm nguyên tắc con người chịu trách nhiệm giải trình cuối cùng"],
        ],
        "tasks": [
            "Từ 7 sai lầm thực tế trong bảng, cấu trúc lại thành 3 trụ cột kiến thức cốt lõi cần trang bị trong cẩm nang hội nhập: (Trụ cột 1) Hiểu đúng bản chất và giới hạn của LLM/Google Gemini, (Trụ cột 2) Khai thác đúng 3 phương thức đầu vào Văn bản - Hình ảnh - Tài liệu, và (Trụ cột 3) Kỷ luật bảo mật PII & Trách nhiệm giải trình của con người.",
            "Thiết kế Quy tắc bàn tay 5 ngón (5 Golden Rules) ngắn gọn, dễ thuộc lòng cho nhân viên mới FPT Retail trước mỗi lần sử dụng Google Gemini, giải quyết trực tiếp các lỗi có tỷ lệ cao nhất (`OB_01` đến `OB_07`).",
            "Sử dụng Google Gemini để thiết kế và chạy thử 01 Bài tập thực hành mẫu 10 phút dành cho buổi học hội nhập (sử dụng tài liệu công khai hoặc dữ liệu giả định sạch PII), ghi lại cả câu lệnh mẫu lẫn kết quả minh họa chuẩn để đưa vào cẩm nang.",
            "Xây dựng phiếu tự đánh giá cam kết tuân thủ gồm 5 câu hỏi tình huống Đúng/Sai kèm giải thích ngắn để nhân viên mới ký xác nhận hoàn thành đào tạo."
        ],
        "deliverables": [
            "(1) Đề cương chi tiết 3 trụ cột kiến thức hội nhập ánh xạ khắc phục trọn vẹn 7 mã lỗi `OB_01..OB_07`.",
            "(2) Bộ 5 Quy tắc vàng (5 Golden Rules) dành cho nhân sự FPT Shop và Long Châu.",
            "(3) Minh chứng Bài tập thực hành mẫu 10 phút (câu lệnh và kết quả thực tế trên Google Gemini).",
            "(4) Bộ 5 câu hỏi tình huống Đúng/Sai kèm đáp án giải thích chuẩn cho bài kiểm tra cam kết đầu vào."
        ],
        "rubric": [
            ("Tư duy hệ thống hóa 7 lỗ hổng nhận thức thành 3 trụ cột đào tạo", 25, 2.5, [
                ("Ánh xạ đầy đủ cả 7 mã lỗi `OB_01..OB_07` vào đúng 3 trụ cột nhận thức mà không bỏ sót đặc thù bán lẻ công nghệ và dược phẩm (2.5 điểm).",),
            ]),
            ("Chất lượng thiết kế 5 Quy tắc vàng thực chiến", 25, 2.5, [
                ("Bộ 5 quy tắc cô đọng, hành động hóa rõ ràng (kiểm tra PII trên cả chữ lẫn ảnh, không hỏi tồn kho nội bộ, không tư vấn thuốc kê đơn bằng AI, kiểm chứng mọi con số, chịu trách nhiệm 100% về sản phẩm nộp) (2.5 điểm).",),
            ]),
            ("Thiết kế và chạy thử bài thực hành mẫu trên Google Gemini", 30, 3.0, [
                ("Bài thực hành 10 phút minh họa rõ tương tác hiệu quả với Google Gemini trên dữ liệu công khai/giả định an toàn, có kết quả đầu ra thực tế thuyết phục (3.0 điểm).",),
            ]),
            ("Phiếu cam kết 5 câu Đúng/Sai và trình bày cẩm nang", 20, 2.0, [
                ("Bộ 5 câu hỏi tình huống Đúng/Sai bám sát thực tế cửa hàng và văn phòng kèm lời giải thích chuẩn xác (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, ngôn ngữ sư phạm rõ ràng, không dùng từ cấm hay ký hiệu sai quy định (0.5 điểm).",),
            ]),
        ],
    },
])

# ==============================================================================
# SESSION 02: Coolmate (Thương hiệu thời trang D2C) - 15 BTVN
# ==============================================================================
EXERCISES.extend([
    {
        "session_code": "S02",
        "level": "M1",
        "bt": "BT1",
        "time_min": 35,
        "focus_lesson": "Lesson 1 & Lesson 2: Lỗi giao tiếp AI và cấu trúc RCTCO",
        "h1": "Chẩn đoán lỗi câu lệnh mơ hồ và viết lại Prompt tư vấn đổi size áo thun theo cấu trúc RCTCO tại Coolmate",
        "context": (
            "Coolmate vận hành mô hình thời trang nam trực tiếp đến người tiêu dùng (D2C) giai đoạn 2024 - 2026 với cam kết nổi bật đổi trả miễn phí trong 60 ngày vì bất kỳ lý do gì. "
            "Tại bộ phận CSKH Facebook Inbox, nhân viên thường dùng Google Gemini để soạn nhanh tin nhắn hướng dẫn khách đổi size, nhưng câu lệnh quá ngắn khiến AI trả lời dài dòng như email hoặc nêu sai thời hạn đổi trả thành 7 ngày."
        ),
        "situation": (
            "Bạn là Nhân viên Chăm sóc Khách hàng kênh Mạng xã hội tại Coolmate. "
            "Trưởng ca chuyển cho bạn 6 câu lệnh thô mà nhân viên ca sáng vừa gõ vào AI để bạn chỉ ra lỗi giao tiếp và viết lại câu lệnh chuẩn 5 thành phần Role - Context - Task - Constraints - Output Format (RCTCO) cho tình huống khách xin đổi size áo thun Excool."
        ),
        "data_intro": (
            "Bảng 6 câu lệnh thô và hiện tượng phản hồi lỗi ghi nhận tại CSKH Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Yeu_Cau", "Kenh_Tiep_Nhan", "Tinh_Huong_Khach_Hang", "Cau_Lenh_Tho_Nhan_Vien_Go", "Loi_Ket_Qua_AI_Sinh_Ra", "Diem_Cau_Lenh_Tho_10"],
            ["CM_R01", "Facebook Inbox", "Khách mặc áo thun Excool size L bị chật vai, mua cách đây 12 ngày", "Trả lời khách đổi size áo", "AI tự bịa quy định chỉ nhận đổi trong vòng 7 ngày và khách tự trả phí ship", "3.5"],
            ["CM_R02", "Zalo OA", "Khách cao 1m72 nặng 68kg hỏi nên chọn size M hay L dòng Polo Cafe", "Tư vấn size áo polo", "AI đưa bảng size chuẩn Âu Mỹ khiến khách chọn rộng quá 2 cỡ", "4.0"],
            ["CM_R03", "Shopee Chat", "Khách hỏi đơn đặt 3 đôi tất khử mùi hôm qua bao giờ giao tới Quận 7", "Viết tin nhắn báo giao hàng", "AI viết thư trang trọng dài 350 từ không hợp khung chat Shopee", "4.2"],
            ["CM_R04", "Email CSKH", "Khách báo quần short thể thao bị tuột chỉ gấu quần sau lần giặt đầu", "Xin lỗi khách quần lỗi", "Thiếu bước hướng dẫn gửi ảnh sản phẩm và đề xuất gửi bù sản phẩm mới", "3.8"],
            ["CM_R05", "TikTok Shop", "Khách hỏi chất liệu đồ lót nam Modal có bị xù lông khi giặt máy không", "Giải thích vải Modal", "AI giải thích quy trình hóa học sản xuất sợi gỗ dài dòng, khó hiểu", "4.5"],
            ["CM_R06", "Facebook Inbox", "Khách đã mua 75 ngày muốn đổi áo khoác gió chưa cắt tem mác", "Từ chối đổi hàng quá hạn", "Ngôn ngữ cứng nhắc, làm mất thiện cảm dù đơn đã quá mốc 60 ngày", "3.6"],
        ],
        "tasks": [
            "Chẩn đoán lỗi giao tiếp cốt lõi của từng câu lệnh thô từ `CM_R01` đến `CM_R06` theo các nhóm lỗi điển hình (thiếu vai trò, thiếu bối cảnh chính sách Coolmate, nhiệm vụ mơ hồ, thiếu giới hạn độ dài/ràng buộc, không quy định định dạng đầu ra).",
            "Chọn tình huống `CM_R01` (khách mua áo thun Excool 12 ngày, còn nguyên tem mác, muốn đổi từ size L lên XL qua Facebook Inbox) và thiết kế 01 câu lệnh hoàn chỉnh tách bạch rõ 5 thành phần: Role, Context, Task, Constraints và Output Format.",
            "Chạy thử cả câu lệnh thô 5 từ (`Trả lời khách đổi size áo`) lẫn câu lệnh RCTCO vừa viết trên Google Gemini, sau đó đặt 2 kết quả cạnh nhau để chứng minh sự cải thiện về độ chính xác chính sách 60 ngày miễn phí vận chuyển hai chiều của Coolmate."
        ],
        "deliverables": [
            "(1) Bảng chẩn đoán lỗi giao tiếp AI cụ thể cho cả 6 mã yêu cầu `CM_R01..CM_R06`.",
            "(2) Bản thiết kế câu lệnh chuẩn 5 thành phần RCTCO cho tình huống đổi size `CM_R01`.",
            "(3) Minh chứng kết quả chạy trên Google Gemini của hai phiên bản câu lệnh kèm nhận xét đối chiếu."
        ],
        "rubric": [
            ("Chẩn đoán chính xác lỗi giao tiếp trên 6 câu lệnh thô", 30, 3.0, [
                ("Chỉ rõ từng phần tử bị khuyết (ví dụ `CM_R01` thiếu Context chính sách đổi trả 60 ngày miễn phí; `CM_R02` thiếu bảng thông số form dáng người Việt; `CM_R03` thiếu Output Format tin nhắn ngắn; `CM_R06` thiếu ràng buộc giọng điệu thân thiện) (3.0 điểm).",),
            ]),
            ("Thiết kế đúng và đủ 5 thành phần RCTCO cho CM_R01", 35, 3.5, [
                ("Nêu đầy đủ Role (Chuyên viên CSKH Coolmate), Context (đơn 12 ngày nằm trong hạn 60 ngày, đổi miễn phí tận nơi), Task (hướng dẫn xác nhận địa chỉ nhận áo XL và thu hồi áo L), Constraints (dưới 100 từ, thân thiện, không thu phí ship), Output Format (tin nhắn Facebook Inbox chia 3 ý ngắn) (3.5 điểm).",),
            ]),
            ("Thực nghiệm đối chiếu trước - sau trên Google Gemini", 25, 2.5, [
                ("Cung cấp minh chứng thực tế 2 phản hồi từ Google Gemini và chỉ ra ít nhất 3 điểm vượt trội của bản RCTCO so với bản câu lệnh thô (2.5 điểm).",),
            ]),
            ("Hình thức trình bày và dung lượng", 10, 1.0, [
                ("Đạt 450 - 600 từ, bố cục sáng sủa, văn phong chuẩn mực, không sai chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M1",
        "bt": "BT2",
        "time_min": 40,
        "focus_lesson": "Lesson 2: Cấu trúc của một Prompt hiệu quả (RCTCO)",
        "h1": "Xác định 5 thành phần RCTCO để thiết kế Prompt viết bài giới thiệu dòng áo Polo Cafe tại Coolmate",
        "context": (
            "Dòng sản phẩm Áo Polo vải sợi Cà phê (Polo Cafe) là một trong những sản phẩm chủ lực gắn với định hướng thời trang bền vững của Coolmate giai đoạn 2024 - 2026, nổi bật với đặc tính kiểm soát mùi cơ thể, nhanh khô và chống tia UV. "
            "Đội ngũ Content Marketing cần tạo nhanh các bản nháp bài đăng mạng xã hội hướng đến nam giới văn phòng trẻ mà không làm sai lệch thông số chất liệu."
        ),
        "situation": (
            "Bạn là Thực tập sinh Content Marketing tại Coolmate. "
            "Quản lý thương hiệu cung cấp cho bạn bảng thông tin gốc của sản phẩm Áo Polo Cafe và yêu cầu bạn lắp ghép đầy đủ 5 mảnh ghép RCTCO để điều khiển Google Gemini tạo ra một bài đăng Facebook thu hút, đúng tinh thần thực tế và tinh gọn của Coolmate."
        ),
        "data_intro": (
            "Bảng thông tin sản phẩm và yêu cầu truyền thông dòng Áo Polo Cafe tại Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Thong_Tin", "Hang_Muc_Du_Lieu", "Noi_Dung_Chi_Tiet_Chuan_Coolmate", "Thanh_Phan_RCTCO_Tuong_Ung"],
            ["PC_01", "Chân dung người viết", "Chuyên viên nội dung thương hiệu thời trang nam Coolmate, phong cách gần gũi, thực tế", "Gợi ý cho Role"],
            ["PC_02", "Thành phần chất liệu", "50% sợi S.Café tái chế từ bã cà phê kết hợp 50% sợi PET tái chế", "Gợi ý cho Context"],
            ["PC_03", "Tính năng cốt lõi", "Kiểm soát mùi mồ hôi tự nhiên, khô nhanh gấp 1,8 lần vải cotton thường, chống nắng UPF 50+", "Gợi ý cho Context"],
            ["PC_04", "Khách hàng mục tiêu", "Nam nhân viên văn phòng 24 - 34 tuổi tại Hà Nội và TP.HCM hay di chuyển ngoài trời giờ trưa", "Gợi ý cho Context"],
            ["PC_05", "Yêu cầu thực hiện", "Viết 01 bài giới thiệu ứng dụng thực tế của áo trong ngày đi làm bận rộn", "Gợi ý cho Task"],
            ["PC_06", "Giới hạn bắt buộc", "Độ dài 130 - 160 từ; cấm dùng từ phóng đại vô căn cứ; không tự bịa mức giá khuyến mãi", "Gợi ý cho Constraints"],
            ["PC_07", "Cấu trúc trình bày", "Gồm 1 dòng tiêu đề thu hút, 1 đoạn dẫn ngắn, 3 gạch đầu dòng lợi ích và 1 lời kêu gọi hành động cuối bài", "Gợi ý cho Output Format"],
        ],
        "tasks": [
            "Từ bảng 7 dòng thông tin đầu vào, phân tích vai trò riêng biệt của từng thành phần trong mô hình 5 mảnh ghép `Role - Context - Task - Constraints - Output Format` và giải thích chuyện gì sẽ xảy ra nếu bỏ trống thành phần `Constraints`.",
            "Viết hoàn chỉnh 01 câu lệnh Prompt theo đúng cấu trúc RCTCO rõ ràng từng mục, tích hợp đầy đủ thông số chất liệu 50% S.Café + 50% PET tái chế và chỉ số UPF 50+ từ bảng dữ liệu.",
            "Nhập câu lệnh vừa thiết kế vào Google Gemini, thu thập bài viết đầu ra và thực hiện kiểm đếm thực tế xem kết quả của Gemini có tuân thủ đúng giới hạn số từ (130 - 160 từ) và bố cục 4 phần trong `Output Format` hay không."
        ],
        "deliverables": [
            "(1) Giải thích chức năng của 5 thành phần RCTCO gắn với dữ liệu sản phẩm Áo Polo Cafe và tác động khi thiếu `Constraints`.",
            "(2) Toàn văn câu lệnh Prompt RCTCO hoàn chỉnh sẵn sàng sao chép sử dụng.",
            "(3) Bài đăng thu được từ Google Gemini kèm phần đối soát độ dài từ và kiểm tra độ khớp thông số chất liệu."
        ],
        "rubric": [
            ("Hiểu đúng chức năng từng thành phần trong cấu trúc RCTCO", 30, 3.0, [
                ("Giải thích mạch lạc ý nghĩa của cả 5 thành phần và chỉ rõ nếu thiếu `Constraints`, AI dễ tự sinh giá giảm ảo hoặc viết quá dài, sáo rỗng (3.0 điểm).",),
            ]),
            ("Chất lượng thiết kế câu lệnh Prompt RCTCO hoàn chỉnh", 35, 3.5, [
                ("Trình bày tách lớp rõ 5 mục Role, Context, Task, Constraints, Output Format, đưa chính xác tỷ lệ 50% S.Café, 50% PET tái chế, khô nhanh 1,8 lần và UPF 50+ (3.5 điểm).",),
            ]),
            ("Thực hành trên Google Gemini và đối soát kết quả đầu ra", 25, 2.5, [
                ("Cung cấp kết quả thực tế từ Google Gemini và thực hiện kiểm tra số lượng từ, cấu trúc 4 phần và xác nhận 0 chi tiết giá bán bịa đặt (2.5 điểm).",),
            ]),
            ("Trình bày báo cáo rõ ràng, đúng chuẩn", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, ngôn ngữ tiếng Việt chuẩn mực, không dùng ký hiệu sai quy định (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M1",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Lesson 3: Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt",
        "h1": "Chuyển đổi yêu cầu thông báo trễ đơn giao hàng trên Zalo OA thành Prompt chuẩn tại Coolmate",
        "context": (
            "Trong các đợt cao điểm mua sắm cuối năm giai đoạn 2024 - 2026, lượng đơn hàng đặt qua website coolmate.me tăng đột biến khiến một số tuyến giao hàng liên tỉnh phát sinh chậm trễ từ 24 đến 36 giờ so với dự kiến. "
            "Coolmate duy trì chính sách chủ động nhắn tin xin lỗi khách trước khi khách phàn nàn qua kênh Zalo Official Account (Zalo OA) kèm mã giảm giá đền bù thiện chí."
        ),
        "situation": (
            "Bạn là Nhân viên Điều phối Giao vận & CSKH Chủ động tại Coolmate. "
            "Quản lý vận hành vừa gửi một tin nhắn giao việc vội vã qua nhóm chat nội bộ: 'Em nhờ AI soạn gấp cái tin Zalo báo mấy đơn đi Đà Nẵng bị trễ 1 ngày do mưa lớn ở miền Trung nhé, tặng voucher 30k cho đơn sau, viết ngắn thôi kẻo khách ngại đọc'. Bạn cần chuyển hóa lời dặn miệng này thành Prompt có cấu trúc chuẩn mực."
        ),
        "data_intro": (
            "Bảng bóc tách thông tin nghiệp vụ từ yêu cầu thực tế của Quản lý vận hành Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Thong_So", "Nhom_Thong_Tin", "Du_Lieu_Nghiep_Vu_Can_Chuyen_Hoa", "Ghi_Chu_Rang_Buoc"],
            ["ZL_01", "Kênh gửi tin", "Tin nhắn chăm sóc chủ động trên Zalo Official Account (Zalo OA) của Coolmate", "Hiển thị trên màn hình điện thoại nhỏ"],
            ["ZL_02", "Nhóm đơn ảnh hưởng", "Các đơn hàng xuất kho TP.HCM đi khu vực Đà Nẵng trong hai ngày 15 - 16/11", "Không nêu tên riêng từng khách trong mẫu khung"],
            ["ZL_03", "Nguyên nhân chậm trễ", "Ảnh hưởng mưa lớn làm gián đoạn trung chuyển đường bộ khu vực miền Trung", "Trình bày trung thực, nhận trách nhiệm, không đổ lỗi"],
            ["ZL_04", "Thời gian giao mới", "Dự kiến giao chậm hơn lịch hẹn ban đầu từ 24 đến 36 giờ", "Nêu khung giờ cụ thể để khách chủ động"],
            ["ZL_05", "Chính sách bù đắp", "Gửi tặng mã ưu đãi trị giá 30.000 VND áp dụng cho đơn hàng tiếp theo trong 30 ngày", "Dùng biến giữ chỗ `[MA_UU_DAI_30K]`"],
            ["ZL_06", "Kênh liên hệ hỗ trợ", "Tổng đài miễn phí 1900 272737 (08:30 - 22:00) nếu khách cần đổi địa chỉ nhận", "Ghi chính xác số hotline chính thức"],
            ["ZL_07", "Giới hạn hình thức", "Tối đa 90 - 110 từ, chia đoạn thoáng mắt, dùng biến `[TEN_KHACH]` và `[MA_DON]`", "Không dùng chữ viết hoa toàn bộ gây phản cảm"],
        ],
        "tasks": [
            "Thực hiện quy trình chuyển đổi yêu cầu nghiệp vụ 3 bước: (1) Xác định mục tiêu giao tiếp và cảm xúc người nhận mong muốn, (2) Lọc các dữ kiện bắt buộc phải đưa vào đầu vào từ bảng `ZL_01..ZL_07`, và (3) Xác định các biến giữ chỗ động cần thiết.",
            "Xây dựng câu lệnh Prompt hoàn chỉnh từ yêu cầu miệng của quản lý, đảm bảo tích hợp đầy đủ vai trò thương hiệu Coolmate, lý do trễ 24 - 36 giờ, mã ưu đãi `[MA_UU_DAI_30K]`, số tổng đài `1900 272737` và giới hạn 90 - 110 từ.",
            "Chạy câu lệnh trên Google Gemini và đánh giá bản tin nhắn Zalo OA thu được: kiểm tra xem tin nhắn có giữ được thái độ chân thành, rõ thông tin mới và giữ nguyên đúng 3 biến `[TEN_KHACH]`, `[MA_DON]`, `[MA_UU_DAI_30K]` để hệ thống CRM trộn thư tự động hay không."
        ],
        "deliverables": [
            "(1) Bản phân tích 3 bước chuyển đổi từ lời giao việc tự nhiên của quản lý sang đặc tả đầu vào cho AI.",
            "(2) Câu lệnh Prompt hoàn chỉnh đã chuẩn hóa cho tác vụ soạn tin nhắn Zalo OA tại Coolmate.",
            "(3) Kết quả tin nhắn mẫu sinh ra từ Google Gemini kèm kiểm tra độ dài và tính toàn vẹn của các biến giữ chỗ."
        ],
        "rubric": [
            ("Phân tích đúng quy trình chuyển đổi yêu cầu thực tế thành đầu vào AI", 30, 3.0, [
                ("Tách bạch rõ mục tiêu giữ niềm tin khách hàng, các dữ kiện cứng bắt buộc (`24 - 36 giờ`, `30.000 VND`, `30 ngày`, `1900 272737`) và lý do cần dùng biến giữ chỗ cho hệ thống gửi tin tự động (3.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh Prompt đầy đủ, chặt chẽ", 35, 3.5, [
                ("Câu lệnh bao quát toàn bộ 7 thông số `ZL_01..ZL_07`, cài đặt ràng buộc giọng điệu nhận trách nhiệm chân thành và giới hạn dung lượng 90 - 110 từ cho màn hình di động (3.5 điểm).",),
            ]),
            ("Thực hành trên Google Gemini và kiểm định kết quả", 25, 2.5, [
                ("Tin nhắn đầu ra từ Google Gemini giữ nguyên vẹn 3 biến `[TEN_KHACH]`, `[MA_DON]`, `[MA_UU_DAI_30K]`, đúng độ dài quy định và không phát sinh cam kết ngoài dữ liệu (2.5 điểm).",),
            ]),
            ("Trình bày báo cáo chuẩn mực", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, bố cục rõ 3 mục, văn phong học thuật nghiêm túc (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M2",
        "bt": "BT1",
        "time_min": 45,
        "focus_lesson": "Lesson 1 & Lesson 2: Mối quan hệ Input - Output và ràng buộc chính sách",
        "h1": "Phân tích mối quan hệ giữa lỗi thiếu ràng buộc chính sách đổi trả 60 ngày và sai lệch đầu ra AI tại Coolmate",
        "context": (
            "Chính sách đổi trả 60 ngày của Coolmate giai đoạn 2024 - 2026 có các điều kiện phân loại rất cụ thể: áo thun, polo, quần short chưa qua sử dụng hoặc lỗi nhà sản xuất được đổi trả linh hoạt, nhưng một số nhóm đặc thù như đồ lót đã bóc hộp mặc thử hoặc sản phẩm in ấn theo yêu cầu riêng sẽ áp dụng quy tắc vệ sinh và ngoại lệ riêng."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm soát Chất lượng Dịch vụ Khách hàng (QA CSKH) tại Coolmate. "
            "Khi chấm điểm chất lượng phản hồi tuần qua, bạn phát hiện 7 trường hợp nhân viên dùng AI hỗ trợ trả lời nhưng do bỏ quên phần Ràng buộc (Constraints) về ngoại lệ sản phẩm và mốc 60 ngày nên AI đã tư vấn sai chính sách, dẫn đến tranh cãi khi bưu tá đến thu hồi hàng."
        ),
        "data_intro": (
            "Bảng nhật ký 7 ca tư vấn đổi trả bị sai lệch do thiếu ràng buộc trong Prompt tại Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Ca", "Dong_San_Pham", "So_Ngay_Tu_Khi_Mua", "Tinh_Trang_San_Pham_Khach_Bao", "Thieu_Sot_Trong_Prompt_Nhan_Vien", "Phan_Hoi_Sai_Cua_AI", "Diem_QA_10"],
            ["QA_01", "Áo thun Excool", "45", "Chưa mặc, còn nguyên tem mác, muốn đổi màu xám sang đen", "Không ghi hạn đổi trả 60 ngày của Coolmate", "AI từ chối vì cho rằng quá hạn 30 ngày thông thường", "3.5"],
            ["QA_02", "Đồ lót nam Modal", "10", "Khách đã cắt mác và mặc thử 2 ngày, muốn trả lại vì không thích màu", "Không đưa ràng buộc điều kiện vệ sinh với đồ lót đã qua sử dụng", "AI đồng ý nhận trả hoàn tiền 100% không điều kiện", "3.0"],
            ["QA_03", "Áo Polo Cafe in logo công ty", "15", "Đặt in riêng 30 áo đồng phục, khách muốn trả bớt 5 áo dư", "Không nêu ngoại lệ hàng đặt sản xuất/in ấn riêng (Custom)", "AI hướng dẫn gửi trả lấy lại tiền mặt như hàng bán lẻ sẵn", "3.2"],
            ["QA_04", "Quần short thể thao", "28", "Lỗi bung đường chỉ túi quần do nhà sản xuất", "Không nêu chính sách Coolmate chịu 100% phí vận chuyển 2 chiều", "AI yêu cầu khách tự mang ra bưu cục gửi và trả cước phí", "4.0"],
            ["QA_05", "Áo khoác gió trượt nước", "75", "Còn nguyên túi zip nhưng mua từ 2 tháng rưỡi trước", "Không cung cấp số ngày mua thực tế `75 ngày > 60 ngày`", "AI vẫn hứa bưu tá đến đổi mới miễn phí vào ngày mai", "3.4"],
            ["QA_06", "Tất khử mùi cổ ngắn", "5", "Giao nhầm combo màu trắng thành màu đen (còn nguyên hộp)", "Không giới hạn thẩm quyền quà tặng đền bù", "AI tự hứa tặng thêm 1 chiếc áo thun miễn phí để xin lỗi", "3.8"],
            ["QA_07", "Áo sơ mi chống nhăn", "18", "Khách mua tại sự kiện giảm giá thanh lý cuối mùa (Final Sale)", "Không ghi điều khoản nhóm hàng thanh lý không áp dụng hoàn tiền mặt", "AI cam kết chuyển khoản hoàn tiền trong 2 giờ", "3.6"],
        ],
        "tasks": [
            "Phân tích mối quan hệ nhân quả Đầu vào - Đầu ra (Garbage In, Policy Error Out) trên cả 7 ca `QA_01..QA_07`: chỉ rõ khi người viết Prompt bỏ trống thông tin chính sách đặc thù, mô hình LLM đã lấy nguồn tri thức mặc định nào trên Internet để lấp vào khoảng trống đó.",
            "Chọn 2 ca đối lập nhau (`QA_01` - đủ điều kiện đổi trong 60 ngày và `QA_02` hoặc `QA_05` - vướng điều kiện vệ sinh/quá hạn 60 ngày), thiết kế bộ `Constraints` chặt chẽ trong cấu trúc RCTCO và chạy kiểm nghiệm trên Google Gemini.",
            "Rút ra danh sách 5 biến điều kiện bắt buộc (Mandatory Context & Constraints Fields) mà nhân viên CSKH Coolmate phải điền đủ trước khi nhờ AI soạn tin nhắn phản hồi đổi trả."
        ],
        "deliverables": [
            "(1) Phân tích cơ chế lấp khoảng trống bằng tri thức mặc định của LLM trên 7 ca lỗi chính sách đổi trả.",
            "(2) Hai câu lệnh RCTCO hoàn chỉnh kèm kết quả phản hồi thực tế từ Google Gemini cho 2 ca đối lập đã chọn.",
            "(3) Danh mục 5 trường thông tin và ràng buộc bắt buộc cho mọi Prompt nghiệp vụ đổi trả tại Coolmate."
        ],
        "rubric": [
            ("Phân tích sâu mối quan hệ Input - Output và cơ chế suy diễn mặc định", 35, 3.5, [
                ("Giải thích thuyết phục cách LLM áp dụng thông lệ thương mại điện tử chung (đổi trả 7 - 30 ngày ở `QA_01`, khách chịu phí ship ở `QA_04`) hoặc chiều lòng người dùng quá mức (`QA_02`, `QA_05`, `QA_06`) khi thiếu ràng buộc nội bộ Coolmate (3.5 điểm).",),
            ]),
            ("Thiết kế Constraints và thực nghiệm 2 ca đối lập trên Google Gemini", 35, 3.5, [
                ("Xây dựng câu lệnh RCTCO sắc nét cho 2 ca đối lập, quy định rõ điều kiện chấp nhận và giới hạn từ chối khéo léo, cấm tự hứa tặng quà ngoài quy định (2.0 điểm).",),
                ("Kết quả thực tế từ Google Gemini xử lý chính xác cả ca được đổi lẫn ca từ chối/ngoại lệ với thái độ tôn trọng khách hàng (1.5 điểm).",),
            ]),
            ("Đúc kết 5 biến điều kiện bắt buộc cho đội ngũ CSKH", 20, 2.0, [
                ("Xác định đúng 5 biến cốt lõi: dòng sản phẩm (thường/đồ lót/custom/thanh lý), số ngày từ lúc nhận hàng so với mốc 60 ngày, tình trạng tem mác - sử dụng, lỗi do ai để tính phí ship và giới hạn quyền đền bù (2.0 điểm).",),
            ]),
            ("Chất lượng trình bày báo cáo", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, lập luận logic, dẫn chiếu rõ mã ca trong bảng dữ liệu (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M2",
        "bt": "BT2",
        "time_min": 45,
        "focus_lesson": "Lesson 1 & Lesson 2: Xử lý yêu cầu mâu thuẫn trong Prompt",
        "h1": "Phân tích và gỡ bỏ các yêu cầu mâu thuẫn trong câu lệnh tạo mô tả sản phẩm đồ lót nam Modal tại Coolmate",
        "context": (
            "Trên các sàn thương mại điện tử Shopee Mall và TikTok Shop giai đoạn 2024 - 2026, đội ngũ vận hành gian hàng Coolmate phải tối ưu nội dung mô tả sản phẩm dòng Đồ lót nam sợi gỗ sồi (Modal) sao cho vừa chuẩn quy định kiểm duyệt từ khóa của sàn, vừa truyền tải rõ trải nghiệm thoáng nhẹ cho người mua."
        ),
        "situation": (
            "Bạn là Chuyên viên Nội dung Thương mại Điện tử (E-commerce Content Executive) tại Coolmate. "
            "Một nhân viên mới đã ghép yêu cầu của 3 bộ phận khác nhau vào cùng một câu lệnh dài gửi cho Google Gemini, khiến câu lệnh chứa đầy mệnh đề tự mâu thuẫn nhau và kết quả AI trả về bị rối loạn bố cục. Bạn cần mổ xẻ các cặp xung đột đó và tái cấu trúc lại thành Prompt chuẩn."
        ),
        "data_intro": (
            "Bảng bóc tách 7 mệnh đề đang nằm lẫn lộn và mâu thuẫn trong câu lệnh gốc của nhân viên tại Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Menh_De", "Trich_Doan_Trong_Cau_Lenh_Loi", "Bo_Phan_De_Xuat_Goc", "Xung_Dot_Phat_Sinh_Voi_Menh_De_Khac"],
            ["CF_01", "Hãy viết toàn bộ mô tả sản phẩm thật tối giản trong đúng 2 câu ngắn gọn dưới 40 từ", "Thiết kế hình ảnh Banner", "Mâu thuẫn trực tiếp với yêu cầu độ dài và chi tiết ở `CF_02` và `CF_05`"],
            ["CF_02", "Trình bày chi tiết tối thiểu 500 từ phân tích sâu cấu trúc dệt sợi gỗ sồi Modal, đai lưng và hướng dẫn bảo quản", "Phát triển sản phẩm", "Xung đột hoàn toàn với giới hạn dưới 40 từ của `CF_01`"],
            ["CF_03", "Dùng giọng văn nghiêm túc, hàn lâm như báo cáo kiểm định dệt may phòng thí nghiệm", "Kiểm định chất lượng", "Đối chọi trực tiếp với phong cách trẻ trung ở `CF_04`"],
            ["CF_04", "Viết thật hài hước, dùng nhiều tiếng lóng Gen Z bắt xu hướng mạng xã hội", "Cộng tác viên TikTok", "Đối chọi với `CF_03` và dễ vi phạm chuẩn mực thương hiệu Coolmate"],
            ["CF_05", "Liệt kê đầy đủ bảng quy đổi 4 size (M, L, XL, 2XL) theo chiều cao và cân nặng nam giới Việt", "CSKH Gian hàng", "Không thể nhét bảng 4 size vào giới hạn 2 câu của `CF_01`"],
            ["CF_06", "Cam kết mặc vào giảm ngay 5 độ C cơ thể và kháng khuẩn vĩnh viễn trọn đời", "Ý tưởng quảng cáo tự phát", "Vi phạm chính sách cấm tuyên bố sai sự thật của Shopee/TikTok Shop"],
            ["CF_07", "Chỉ trình bày văn xuôi liền một mạch không xuống dòng, đồng thời phải chia thành 5 gạch đầu dòng rõ ràng", "Người gõ câu lệnh ghép nhầm", "Mâu thuẫn trực diện về định dạng đầu ra (Output Format)"],
        ],
        "tasks": [
            "Chỉ ra chính xác 3 cặp mâu thuẫn logic trực tiếp và 1 mệnh đề vi phạm chính sách quảng cáo sàn TMĐT trong bảng `CF_01..CF_07`, đồng thời giải thích hiện tượng suy giảm chất lượng đầu ra của LLM khi nhận các chỉ dẫn triệt tiêu lẫn nhau.",
            "Xác định lại mục tiêu ưu tiên cho trang chi tiết sản phẩm trên Shopee Mall Coolmate và thiết kế lại 01 câu lệnh RCTCO thống nhất, loại bỏ toàn bộ xung đột (chọn độ dài hợp lý 180 - 220 từ, giọng điệu nam tính - tinh tế - thực tế, thông tin trung thực về vải 92% Modal + 8% Spandex mềm mịn thoáng khí, kèm bảng gợi ý 4 size M - 2XL).",
            "Chạy câu lệnh RCTCO đã làm sạch xung đột trên Google Gemini và kiểm tra xem bài mô tả thu được có đồng thời đáp ứng nhu cầu thông tin kỹ thuật, bảng chọn size và an toàn kiểm duyệt sàn TMĐT hay không."
        ],
        "deliverables": [
            "(1) Phân tích 3 cặp xung đột câu lệnh và 1 lỗi vi phạm chính sách sàn kèm giải thích tác động lên quá trình sinh văn bản của LLM.",
            "(2) Câu lệnh RCTCO mới đã được chuẩn hóa, nhất quán hoàn toàn từ Role đến Output Format.",
            "(3) Nội dung mô tả sản phẩm Đồ lót nam Modal thu được từ Google Gemini kèm đánh giá mức độ tuân thủ."
        ],
        "rubric": [
            ("Bóc tách chính xác các cặp mâu thuẫn và lỗi chính sách", 35, 3.5, [
                ("Chỉ đúng 3 cặp xung đột: độ dài (`CF_01` < 40 từ vs `CF_02`/`CF_05` >= 500 từ kèm bảng size), giọng văn (`CF_03` hàn lâm vs `CF_04` tiếng lóng) và định dạng (`CF_07` văn xuôi liền mạch vs 5 gạch đầu dòng), cộng với lỗi tuyên bố quá sự thật ở `CF_06` (2.5 điểm).",),
                ("Giải thích rõ khi nhận chỉ dẫn mâu thuẫn, LLM thường bỏ rơi ngẫu nhiên một vế hoặc trộn văn phong nửa vời khiến đầu ra mất tính ứng dụng (1.0 điểm).",),
            ]),
            ("Tái thiết kế câu lệnh RCTCO nhất quán, đúng chuẩn Coolmate", 35, 3.5, [
                ("Thống nhất được giọng văn hiện đại, lịch thiệp cho ngành hàng đồ lót nam, định lượng rõ độ dài 180 - 220 từ, nêu đúng thành phần 92% Modal + 8% Spandex và bố cục tách mục rõ ràng (3.5 điểm).",),
            ]),
            ("Thực nghiệm trên Google Gemini và đối soát kết quả", 20, 2.0, [
                ("Kết quả từ Google Gemini mạch lạc, có đủ đặc tính vải, hướng dẫn chọn 4 size M - 2XL, hướng dẫn giặt bảo quản và tuyệt đối không có từ ngữ phóng đại kiểu 'giảm 5 độ C' hay 'vĩnh viễn' (2.0 điểm).",),
            ]),
            ("Hình thức trình bày và chuẩn mực ngôn ngữ", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, trình bày sạch đẹp, không mắc lỗi chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M2",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Lesson 2 & Lesson 3: Đối chiếu câu lệnh thô và câu lệnh RCTCO",
        "h1": "Phân tích khoảng cách chất lượng giữa câu lệnh thô và câu lệnh RCTCO trong hướng dẫn xuất hóa đơn VAT tại Coolmate",
        "context": (
            "Nhiều khách hàng doanh nghiệp nhỏ và cá nhân đi công tác đặt mua áo sơ mi, quần âu, tất và quà tặng tại Coolmate giai đoạn 2024 - 2026 có nhu cầu xuất hóa đơn giá trị gia tăng điện tử (hóa đơn VAT). "
            "Quy định kế toán yêu cầu khách cung cấp thông tin xuất hóa đơn trong thời hạn quy định kể từ ngày nhận hàng thành công và hóa đơn được gửi qua email đăng ký."
        ),
        "situation": (
            "Bạn là Chuyên viên Hỗ trợ Kế toán Bán lẻ & CSKH tại Coolmate. "
            "Hiện tại điểm đánh giá chất lượng câu lệnh thô cho nhóm yêu cầu xin xuất hóa đơn VAT (`CM_REQ_005`, `CM_REQ_010`) chỉ đạt trung bình 4,0/10 do nhân viên hỏi thiếu mã số thuế hoặc quên nhắc thời hạn tiếp nhận thông tin. Bạn cần phân tích khoảng cách này và nâng cấp lên chuẩn RCTCO đạt mức kỳ vọng trên 8,8/10."
        ),
        "data_intro": (
            "Bảng tổng hợp 7 trường thông tin và quy định nghiệp vụ xuất hóa đơn VAT điện tử cho đơn lẻ tại Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Quy_Dinh", "Truong_Nghiep_Vu", "Yeu_Cau_Chuan_Ke_Toan_Coolmate", "Loi_Thuong_Gap_O_Phan_Hoi_Cau_Lenh_Tho"],
            ["VAT_01", "Thời hạn gửi yêu cầu", "Trong vòng 07 ngày kể từ ngày đơn hàng chuyển trạng thái Giao thành công", "AI không nêu thời hạn hoặc tự ghi 30 - 60 ngày giống hạn đổi áo"],
            ["VAT_02", "Thông tin bắt buộc thu thập", "Mã đơn hàng, Tên đơn vị/công ty, Mã số thuế, Địa chỉ đăng ký kinh doanh, Email nhận hóa đơn", "AI chỉ nhắc gửi tên công ty và mã số thuế, bỏ sót địa chỉ và mã đơn"],
            ["VAT_03", "Giá trị xuất trên hóa đơn", "Xuất đúng theo số tiền thực thanh toán trên đơn hàng (đã trừ voucher giảm giá nếu có)", "AI hứa xuất theo giá gốc chưa giảm voucher gây sai quy định thuế"],
            ["VAT_04", "Thời gian gửi hóa đơn điện tử", "Từ 03 - 05 ngày làm việc sau khi đối soát đủ thông tin hợp lệ", "AI tự cam kết gửi hóa đơn ngay trong 15 phút"],
            ["VAT_05", "Trường hợp đơn đã quá hạn 07 ngày", "Giải thích lịch sự kỳ kê khai thuế đã đóng nên không thể xuất bổ sung hóa đơn lùi ngày", "AI hướng dẫn khách cứ gửi thông tin rồi kế toán sẽ sửa lại ngày"],
            ["VAT_06", "Bảo mật thông tin trên kênh chat", "Nhắc khách kiểm tra kỹ từng chữ số Mã số thuế trước khi gửi qua kênh chính thức", "Không có dòng nhắc rà soát sai sót ký tự"],
            ["VAT_07", "Định dạng biểu mẫu điền nhanh", "Khung điền 5 dòng gọn gàng để khách chỉ việc sao chép và điền thông tin gửi lại", "Viết thành một đoạn văn dài khiến khách trả lời sót mục"],
        ],
        "tasks": [
            "Phân tích vì sao việc nhầm lẫn giữa hạn đổi trả hàng hóa (60 ngày) và hạn kê khai xuất hóa đơn VAT (07 ngày sau giao thành công) ở `VAT_01` cùng sai lệch giá trị sau trừ voucher ở `VAT_03` lại gây rắc rối lớn giữa bộ phận CSKH và bộ phận Kế toán thuế Coolmate.",
            "Thiết kế 01 câu lệnh RCTCO hoàn chỉnh cho tình huống khách hàng nhắn qua TikTok Shop hỏi thủ tục xuất hóa đơn VAT cho đơn hàng vừa nhận 3 ngày trước, tích hợp đầy đủ các quy định `VAT_01..VAT_07`.",
            "Thực hiện chạy đối chứng trên Google Gemini giữa câu lệnh thô (`Hướng dẫn khách xin xuất hóa đơn đỏ đơn hàng Coolmate`) và câu lệnh RCTCO của bạn, sau đó lập danh sách so sánh cụ thể trên 4 tiêu chí: Độ đầy đủ 5 trường thông tin, Độ chuẩn xác thời hạn & giá trị sau voucher, Tính tiện dụng của khung biểu mẫu copy-paste và Giọng điệu phục vụ."
        ],
        "deliverables": [
            "(1) Phân tích tác động liên phòng ban (CSKH - Kế toán) của các lỗi thiếu ràng buộc ở `VAT_01`, `VAT_03`, `VAT_04` và `VAT_05`.",
            "(2) Câu lệnh Prompt RCTCO hoàn chỉnh cho nghiệp vụ hướng dẫn xuất hóa đơn VAT điện tử tại Coolmate.",
            "(3) Minh chứng 2 phản hồi đối chứng trên Google Gemini và đánh giá khoảng cách chất lượng theo 4 tiêu chí."
        ],
        "rubric": [
            ("Phân tích sắc bén rủi ro nghiệp vụ kế toán - thuế khi thiếu ràng buộc", 30, 3.0, [
                ("Làm rõ xung đột giữa chính sách thương mại (đổi hàng 60 ngày) với quy định kỳ kê khai hóa đơn điện tử (07 ngày, xuất đúng số tiền thực thu sau giảm giá) (3.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh RCTCO đầy đủ quy tắc nghiệp vụ VAT", 35, 3.5, [
                ("Đưa đủ 5 thành phần RCTCO, cài đặt chính xác 5 trường thông tin khách cần điền, thời gian xử lý 03 - 05 ngày làm việc và điều khoản giá trị thực thanh toán (3.5 điểm).",),
            ]),
            ("Thực nghiệm đối chứng trên Google Gemini và đánh giá 4 tiêu chí", 25, 2.5, [
                ("Cung cấp đủ kết quả chạy của cả bản thô lẫn bản RCTCO trên Google Gemini, chỉ ra sự khác biệt rõ rệt ở khung điền 5 dòng copy-paste và độ chuẩn xác quy định (2.5 điểm).",),
            ]),
            ("Hình thức trình bày và dung lượng", 10, 1.0, [
                ("Đảm bảo dung lượng 450 - 600 từ, ngôn ngữ rõ ràng, chính xác, không sai chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M3",
        "bt": "BT1",
        "time_min": 55,
        "focus_lesson": "Lesson 2 & Lesson 3: Chuẩn hóa chuyển đổi yêu cầu khiếu nại chất lượng thành RCTCO",
        "h1": "Chuyển đổi bộ yêu cầu xử lý khiếu nại đường may từ Email CSKH thành các câu lệnh RCTCO chuẩn hóa tại Coolmate",
        "context": (
            "Coolmate xây dựng lòng trung thành khách hàng giai đoạn 2024 - 2026 nhờ thái độ cầu thị khi xử lý sản phẩm lỗi kỹ thuật may mặc hiếm gặp (bung chỉ gấu áo, lệch cổ áo, kẹt khóa kéo). "
            "Kênh Email CSKH thường tiếp nhận những phản ánh chi tiết kèm tâm lý thất vọng của khách hàng lâu năm, đòi hỏi phản hồi vừa thấu cảm cá nhân hóa, vừa tuân thủ quy trình gửi sản phẩm thay thế và chuyển thông tin lỗi về bộ phận Kiểm soát Chất lượng sản xuất (QC)."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Chăm sóc Khách hàng Kênh Email tại Coolmate. "
            "Trong tuần có 6 email khiếu nại chất lượng đường may với bối cảnh và mức độ khẩn cấp khác nhau. Bạn cần phân tích nhu cầu ẩn sau từng trường hợp, thiết kế khung câu lệnh RCTCO chuẩn hóa và thực nghiệm trên Google Gemini để nâng điểm chất lượng phản hồi từ dưới 4,0 lên trên 9,0/10."
        ),
        "data_intro": (
            "Bảng 6 email khiếu nại chất lượng sản phẩm gửi về hộp thư CSKH Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Email", "San_Pham_Phan_Anh", "Ngay_Mua_Truoc", "Mo_Ta_Van_De_Cua_Khach", "Yeu_Cau_Khach_Mong_Muon", "SLA_Phan_Hoi_Gio"],
            ["EM_01", "Áo thun Excool đen size XL", "14", "Vừa mở túi thấy đường chỉ sườn trái bị bỏ mũi dài 3cm, cần mặc đi công tác thứ Sáu", "Đổi gấp áo mới kịp lịch đi công tác", "2"],
            ["EM_02", "Quần short thể thao ProMax", "28", "Giặt máy túi giặt nhẹ lần đầu nhưng dây rút lưng quần bị tuột đầu bọc nhựa", "Hỏi có được bảo hành đổi quần mới không", "4"],
            ["EM_03", "Áo Polo Cafe xanh navy", "42", "Cổ áo hơi vênh nhẹ sau 3 lần mặc, khách góp ý chất lượng lô mới không bằng năm ngoái", "Góp ý cải tiến sản phẩm và muốn đổi chiếc khác", "8"],
            ["EM_04", "Combo 3 đôi tất chạy bộ", "7", "Một chiếc trong combo bị lỗi dệt thủng mũi nhỏ, 2 đôi còn lại bình thường", "Hỏi có phải gửi trả lại cả 3 đôi mới được bù không", "4"],
            ["EM_05", "Áo sơ mi Nano trắng", "19", "Đơm thiếu 1 cúc dự phòng ở vạt trong dù áo chính vẫn đủ cúc để mặc", "Chỉ báo cho hãng biết, không cần đổi áo phức tạp", "12"],
            ["EM_06", "Quần dài Kaki Excool", "68", "Dùng hơn 2 tháng bị kẹt khóa kéo do vướng vải lót túi", "Hỏi hãng còn hỗ trợ đổi mới hay sửa khóa giúp không", "8"],
        ],
        "tasks": [
            "Phân tích mục tiêu xử lý và phân nhóm 6 email `EM_01..EM_06` theo chính sách hậu mãi của Coolmate (nhóm đổi mới hỏa tốc trong hạn 60 ngày, nhóm gửi bù lẻ linh hoạt không bắt khách hoàn trả rườm rà, nhóm ghi nhận góp ý tri ân, và nhóm quá mốc 60 ngày chuyển hướng hỗ trợ thiện chí).",
            "Chọn 2 trường hợp có sắc thái khác biệt rõ rệt (`EM_01` - khách cần gấp đi công tác với SLA 2 giờ, và `EM_03` hoặc `EM_06` - khách lâu năm góp ý chất lượng / đơn quá 60 ngày), chuyển đổi từng yêu cầu thành câu lệnh Prompt 5 thành phần RCTCO chi tiết.",
            "Nhập cả 2 câu lệnh RCTCO lên Google Gemini (sử dụng biến giữ chỗ `[TEN_KHACH_HANG]`, `[MA_DON_HANG]` thay vì tên thật) để tạo 2 bản nháp email phản hồi hoàn chỉnh.",
            "Kiểm định 2 bản nháp email thu được từ Google Gemini theo 4 tiêu chí nghiệp vụ: thái độ nhận trách nhiệm không đổ lỗi cho xưởng may, phương án giải quyết rõ ngày giờ hành động tiếp theo, yêu cầu xin mã lô trên tem sườn áo để báo bộ phận QC, và tuân thủ giới hạn thẩm quyền."
        ],
        "deliverables": [
            "(1) Bảng phân nhóm hướng xử lý nghiệp vụ cho cả 6 email khiếu nại `EM_01..EM_06`.",
            "(2) Hai bản thiết kế câu lệnh RCTCO hoàn chỉnh cho 2 tình huống đối lập đã chọn.",
            "(3) Minh chứng 2 email phản hồi sinh ra từ Google Gemini (sử dụng biến giữ chỗ an toàn PII).",
            "(4) Bản tự đánh giá chất lượng 2 email theo 4 tiêu chí QA CSKH Coolmate."
        ],
        "rubric": [
            ("Phân tích nhu cầu nghiệp vụ và phân nhóm chính xác 6 ca khiếu nại", 25, 2.5, [
                ("Xác định đúng hướng giải quyết hợp lý cho từng ca, đặc biệt tách rõ ca khẩn `EM_01`, ca linh hoạt `EM_04`/`EM_05` và ca vượt mốc 60 ngày `EM_06` (68 ngày) (2.5 điểm).",),
            ]),
            ("Thiết kế 2 câu lệnh RCTCO sắc sảo, giàu chiều sâu bối cảnh", 30, 3.0, [
                ("Mỗi câu lệnh đầy đủ 5 phần RCTCO, truyền tải đúng tinh thần dịch vụ tận tâm của Coolmate và gắn chặt điều kiện thực tế của từng ca (3.0 điểm).",),
            ]),
            ("Thực hành trên Google Gemini và chất lượng 2 email đầu ra", 25, 2.5, [
                ("Hai email thu được tự nhiên, có điểm nhấn xử lý riêng cho lịch đi công tác (`EM_01`) và ứng xử tinh tế ở ca thứ hai, dùng đúng biến giữ chỗ không lộ PII (2.5 điểm).",),
            ]),
            ("Đánh giá QA 4 tiêu chí và trình bày báo cáo", 20, 2.0, [
                ("Kiểm tra đủ 4 tiêu chí (kể cả chi tiết xin thông tin lô sản xuất chuyển bộ phận QC cải tiến chất lượng) (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 phần, ngôn ngữ chuẩn xác (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M3",
        "bt": "BT2",
        "time_min": 55,
        "focus_lesson": "Lesson 2 & Lesson 3: Thiết kế Prompt RCTCO cho vận hành kho và đóng gói",
        "h1": "Thiết kế Prompt RCTCO biên soạn hướng dẫn đóng gói hộp quà tặng theo quy chuẩn vận hành kho tại Coolmate",
        "context": (
            "Trung tâm hoàn tất đơn hàng (Fulfillment Center) của Coolmate tại Hà Nội và TP.HCM giai đoạn 2024 - 2026 xử lý hàng vạn đơn hàng mỗi tuần, trong đó dòng sản phẩm Hộp đồ nam đóng sẵn (Coolmate Box) vào dịp lễ cần quy trình gấp, chèn giấy chống ẩm, thiệp cảm ơn và dán băng keo niêm phong đồng nhất."
        ),
        "situation": (
            "Bạn là Giám sát Vận hành Kho Hoàn tất Đơn hàng tại Coolmate. "
            "Để kịp đào tạo 40 nhân viên thời vụ tăng cường cho đợt cao điểm tháng 11, Quản lý kho gửi cho bạn bảng ghi chú kỹ thuật rời rạc gồm 7 quy tắc đóng gói và yêu cầu bạn dùng Google Gemini chuyển hóa thành tài liệu Hướng dẫn Thao tác Chuẩn tại Bàn Đóng Gói (Packing Station SOP) rõ ràng, đọc lướt hiểu ngay trong 2 phút."
        ),
        "data_intro": (
            "Bảng 7 quy tắc kỹ thuật đóng gói đơn hàng hộp quà tại kho Coolmate (tham chiếu phương pháp chuẩn hóa yêu cầu trong `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Thu_Tu", "Cong_Doan_Kho", "Ghi_Chu_Thao_Tac_Ky_Thuat_Tho", "Loi_Nhan_Vien_Thoi_Vu_Hay_Mac"],
            ["PK_01", "Quét mã kiểm hàng", "Bắt buộc bắn mã vạch từng món trên màn hình WMS khớp 100% số lượng và size trước khi xếp vào hộp", "Đếm bằng mắt thường dẫn đến giao nhầm size M sang L"],
            ["PK_02", "Kiểm tra ngoại quan", "Quan sát nhanh bề mặt túi zip sản phẩm không rách, không dính bụi kho; không tự ý xé túi zip của áo", "Bỏ sót túi zip bị dính vết mực băng chuyền"],
            ["PK_03", "Trải giấy nến lót hộp", "Đặt 1 tờ giấy nến in logo Coolmate mở rộng dưới đáy hộp carton cứng đúng kích thước S/M/L theo thể tích đơn", "Chọn hộp quá to làm quần áo xộc xệch khi vận chuyển"],
            ["PK_04", "Xếp lớp sản phẩm", "Quần dài/áo khoác nặng đặt dưới cùng, áo thun ở giữa, tất và phụ kiện nhỏ xếp gọn góc phải trên cùng", "Nhét tất xuống đáy làm phồng lệch mặt hộp"],
            ["PK_05", "Đặt thiệp & gói thơm", "Đặt 01 thiệp cảm ơn ngửa mặt chữ lên trên lớp giấy nến gấp lại; tuyệt đối không xịt nước hoa lỏng trực tiếp vào vải", "Đặt úp thiệp hoặc bỏ quên thiệp cảm ơn"],
            ["PK_06", "Niêm phong vỏ hộp", "Dán 01 dải tem niêm phong giấy Kraft chính giữa mép hộp, bọc thêm túi chống thấm ngoài cho đơn đi tỉnh xa", "Dán chồng chéo băng keo nhựa trong làm mất thẩm mỹ hộp quà"],
            ["PK_07", "Dán nhãn vận đơn", "Dán tem vận đơn phẳng ở góc trên bên phải mặt ngoài túi chống thấm, không dán đè lên mã vạch định tuyến của hãng vận chuyển", "Dán nhăn nhúm ở mép gấp khiến máy chia chọn không đọc được mã"],
        ],
        "tasks": [
            "Phân tích đối tượng người đọc đặc thù của tài liệu này (nhân viên đóng gói thời vụ đứng thao tác liên tục tại bàn kho, không ngồi đọc văn bản dài) để xác định yêu cầu về giọng văn, độ dài từng câu và cách đánh dấu cảnh báo lỗi.",
            "Thiết kế câu lệnh Prompt chuẩn 5 thành phần RCTCO nhằm điều khiển Google Gemini chuyển hóa trọn vẹn 7 dòng ghi chú `PK_01..PK_07` thành Bản hướng dẫn thao tác 7 bước treo trước bàn đóng gói.",
            "Chạy câu lệnh trên Google Gemini và đối chiếu sản phẩm thu được với cả 7 dòng dữ liệu gốc để kiểm tra xem AI có làm rơi rớt bất kỳ con số/cấm kỵ kỹ thuật nào (như cấm xé túi zip, cấm xịt nước hoa lỏng vào vải, cấm dán đè mã vạch vận đơn) hay không.",
            "Thực hiện 01 lần tinh chỉnh câu lệnh (Prompt Refinement) trên Google Gemini để bổ sung mục Kiểm tra 10 giây cuối cùng trước khi đẩy kiện hàng ra băng chuyền."
        ],
        "deliverables": [
            "(1) Phân tích chân dung người đọc tại kho vận và các yêu cầu thiết kế thông tin tương ứng.",
            "(2) Câu lệnh Prompt RCTCO phiên bản chuẩn tích hợp đầy đủ 7 quy tắc đóng gói `PK_01..PK_07`.",
            "(3) Bản hướng dẫn thao tác đóng gói thu được từ Google Gemini kèm kiểm tra đối chiếu 7 quy tắc kỹ thuật.",
            "(4) Câu lệnh bổ sung và kết quả tinh chỉnh mục Kiểm tra 10 giây cuối cùng."
        ],
        "rubric": [
            ("Phân tích đúng đặc thù người dùng cuối tại bàn đóng gói kho", 20, 2.0, [
                ("Chỉ rõ nhu cầu câu mệnh lệnh hành động ngắn, bắt đầu bằng động từ, tách dòng rõ Thao tác chuẩn và Lỗi cần tránh để nhân viên thời vụ nhìn lướt trong vài giây (2.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh RCTCO chuyển đổi dữ liệu kỹ thuật kho chính xác", 30, 3.0, [
                ("Đầy đủ 5 thành phần RCTCO, truyền tải trọn vẹn thứ tự xếp lớp sản phẩm, quy cách tem giấy Kraft, túi chống thấm đi tỉnh và vị trí tem vận đơn (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và đối soát bảo toàn quy tắc kỹ thuật", 30, 3.0, [
                ("Sản phẩm đầu ra giữ đủ 100% các quy định an toàn chất lượng (bắn mã vạch WMS, không xé túi zip, không xịt chất lỏng lên vải, không che mã vạch hãng vận chuyển) (3.0 điểm).",),
            ]),
            ("Tinh chỉnh bổ sung bước kiểm tra 10 giây và trình bày", 20, 2.0, [
                ("Mục Kiểm tra 10 giây cuối cùng ngắn gọn, súc tích, có giá trị ngăn lỗi thực tế tại băng chuyền (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục sản phẩm đầu ra (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M3",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Lesson 2 & Lesson 3: Chuyển đổi thông số R&D sản phẩm thành tài liệu tư vấn",
        "h1": "Xây dựng Prompt RCTCO tổng hợp thông số kỹ thuật dòng quần short thể thao phục vụ đào tạo đội ngũ tư vấn tại Coolmate",
        "context": (
            "Bộ phận Nghiên cứu và Phát triển sản phẩm (R&D) tại Coolmate giai đoạn 2024 - 2026 thường xuất bản đặc tả kỹ thuật may mặc (Tech Pack) chứa nhiều thuật ngữ dệt nhuộm chuyên sâu như định lượng GSM, kiểu dệt Woven 4-Way Stretch hay xử lý hoàn tất Quick-Dry. "
            "Tuy nhiên, nhân viên tư vấn trên Shopee Chat và Facebook Inbox lại lúng túng khi chuyển các thuật ngữ đó thành lợi ích dễ hiểu để giải đáp câu hỏi chọn quần chạy bộ hay tập gym của khách hàng."
        ),
        "situation": (
            "Bạn là Chuyên viên Đào tạo Sản phẩm (Product Trainer) tại Coolmate. "
            "Trước ngày mở bán mẫu Quần Short Chạy Bộ Mới 5 Inch, bộ phận R&D gửi cho bạn bảng thông số kỹ thuật gốc gồm 7 hạng mục. Bạn cần thiết kế câu lệnh RCTCO để Google Gemini chuyển ngữ kỹ thuật dệt may thành Cẩm nang Lợi ích & Tư vấn Nhanh (Sales Battlecard) cho đội ngũ tư vấn viên."
        ),
        "data_intro": (
            "Bảng 7 thông số kỹ thuật gốc từ bộ phận R&D Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Spec", "Thuoc_Tinh_Ky_Thuat", "Thong_So_Tech_Pack_R_and_D", "Cau_Hoi_Thuc_Te_Khach_Hay_Hoi_Tu_Van_Vien"],
            ["SP_01", "Thành phần sợi vải chính", "86% Recycled Polyester + 14% Spandex co giãn 4 chiều", "Quần này tập squat hoặc sải bước dài khi chạy có bị căng cứng đùi không?"],
            ["SP_02", "Định lượng vải (Fabric Weight)", "Siêu nhẹ 95 GSM, dệt lỗ thoáng khí vi điểm ở hai bên hông", "Chạy bộ 10km trời nóng mồ hôi nhiều quần có bị bết dính nặng trĩu không?"],
            ["SP_03", "Chiều dài dọc quần (Inseam)", "Thiết kế chuẩn 5 inch (cao trên đầu gối khoảng 7 - 9 cm với chiều cao 1m70)", "Mặc quần 5 inch đi chạy ngoài công viên có bị ngắn quá không?"],
            ["SP_04", "Lớp quần lót trong (Inner Liner)", "Tích hợp sẵn lớp lót lưới Brief mềm hạn chế ma sát vùng đùi trong", "Mặc quần này đi chạy có cần mặc thêm quần lót bên trong nữa không?"],
            ["SP_05", "Hệ thống túi chứa đồ", "01 túi khóa kéo YKK ẩn phía sau lưng đựng vừa điện thoại 6.7 inch không nảy + 02 túi hông", "Đút điện thoại chạy nhanh có bị rơi hoặc lắc đập vào người không?"],
            ["SP_06", "Chi tiết an toàn ánh sáng yếu", "Dải logo phản quang in nhiệt ở gấu quần trước và sau", "Chạy bộ lúc 5 giờ sáng hoặc tối muộn ngoài đường có dễ nhận diện không?"],
            ["SP_07", "Khuyến nghị giặt bảo quản", "Giặt nước lạnh dưới 30 độ C, không dùng nước xả vải làm bít sợi thoát ẩm, phơi bóng râm", "Giặt chung với nước xả vải thơm đậm đặc hàng ngày có sao không?"],
        ],
        "tasks": [
            "Phân tích khoảng cách ngôn ngữ giữa bảng Tech Pack của R&D (tập trung vào thông số sản xuất: 95 GSM, 14% Spandex, khóa YKK, không dùng nước xả) với mối quan tâm thực sự của người mua khi vận động thể thao.",
            "Thiết kế câu lệnh Prompt 5 thành phần RCTCO yêu cầu Google Gemini đóng vai Chuyên gia Đào tạo Sản phẩm Thời trang Thể thao Coolmate để chuyển hóa toàn bộ 7 dòng `SP_01..SP_07` thành Cẩm nang tư vấn theo công thức Tính năng kỹ thuật -> Lợi ích cảm nhận thực tế -> Câu trả lời mẫu 2 câu cho tư vấn viên.",
            "Thực thi câu lệnh trên Google Gemini và rà soát kỹ kết quả đầu ra để đảm bảo AI giải thích đúng lý do kỹ thuật ở `SP_07` (nước xả vải tạo màng bọc làm giảm khả năng thấm hút thoát ẩm Quick-Dry chứ không làm rách vải) và giữ đúng con số 5 inch, 95 GSM, 6.7 inch.",
            "Viết thêm 01 câu lệnh nối tiếp ngắn trên Google Gemini để rút trích từ cẩm nang trên ra 3 câu hỏi kiểm tra nhanh đầu ca dành cho nhân viên trực chat Shopee."
        ],
        "deliverables": [
            "(1) Phân tích khoảng cách giữa ngôn ngữ kỹ thuật R&D và ngôn ngữ lợi ích khách hàng thể thao.",
            "(2) Câu lệnh Prompt RCTCO hoàn chỉnh cho tác vụ biên soạn Sales Battlecard sản phẩm Quần Short 5 Inch.",
            "(3) Toàn văn bản Cẩm nang tư vấn thu được từ Google Gemini kèm kiểm chứng độ chính xác các thông số kỹ thuật.",
            "(4) Câu lệnh phụ và 3 câu hỏi kiểm tra nhanh đầu ca cho đội ngũ trực chat."
        ],
        "rubric": [
            ("Phân tích sắc sảo nhu cầu chuyển đổi thông số kỹ thuật sang lợi ích người mua", 20, 2.0, [
                ("Làm rõ vì sao tư vấn viên không nên chỉ chép thông số '95 GSM' hay '14% Spandex' mà cần dịch thành trải nghiệm thực tế khi chạy bộ/tập gym (2.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh RCTCO chặt chẽ, cấu trúc đầu ra thông minh", 30, 3.0, [
                ("Đầy đủ 5 thành phần RCTCO, yêu cầu rõ cấu trúc 3 tầng (Tính năng - Lợi ích - Câu trả lời mẫu ngắn) cho trọn vẹn 7 mã thông số `SP_01..SP_07` (3.0 điểm).",),
            ]),
            ("Thực nghiệm trên Google Gemini và bảo toàn độ chính xác kỹ thuật", 30, 3.0, [
                ("Kết quả đầu ra giữ đúng 100% thông số (86% Recycled Polyester, 14% Spandex, 95 GSM, 5 inch, điện thoại 6.7 inch, dưới 30 độ C) và giải thích đúng cơ chế nước xả vải làm bít sợi thoát ẩm (3.0 điểm).",),
            ]),
            ("Thiết kế 3 câu kiểm tra đầu ca và trình bày báo cáo", 20, 2.0, [
                ("Ba câu hỏi kiểm tra thực tế, bám sát những câu khách hay hỏi nhất trên khung chat (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, trình bày sạch sẽ, đúng chuẩn học thuật (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M4",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Lesson 2 & Lesson 3: Thiết kế bộ câu lệnh RCTCO đa biến thể kênh D2C",
        "h1": "Sáng tạo bộ câu lệnh RCTCO đa biến thể cho chiến dịch ra mắt bộ sưu tập thu đông trên kênh D2C tại Coolmate",
        "context": (
            "Khi ra mắt Bộ sưu tập Thu Đông Giữ Nhiệt nhẹ (Thermal & Áo khoác trượt nước) trên hệ sinh thái D2C giai đoạn 2024 - 2026, đội ngũ Marketing Coolmate phải triển khai cùng một thông điệp sản phẩm gốc sang 3 điểm chạm hoàn toàn khác nhau: Banner đầu trang website `coolmate.me`, Email gửi tệp khách hàng cũ và Kịch bản mở đầu video ngắn 30 giây."
        ),
        "situation": (
            "Bạn là Chuyên viên Sáng tạo Nội dung Đa kênh (Omnichannel Copywriter) tại Coolmate. "
            "Thay vì viết chung một câu lệnh khiến cả 3 kênh có giọng điệu giống hệt nhau, Trưởng phòng Marketing yêu cầu bạn giữ cố định phần dữ liệu sản phẩm chuẩn nhưng sáng tạo 3 biến thể cấu trúc RCTCO thích ứng sắc nét với hành vi người xem từng kênh."
        ),
        "data_intro": (
            "Bảng thông số chiến dịch và đặc thù 3 điểm chạm D2C của Bộ sưu tập Thu Đông Coolmate (tham chiếu phương pháp thiết kế RCTCO trong `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Kenh", "Diem_Cham_D2C", "Hanh_Vi_Nguoi_Xem", "San_Pham_Tam_Diem", "Uu_Dai_Chien_Dich_Chuan", "Gioi_Han_Ky_Thuat_Kenh"],
            ["D2C_WEB", "Hero Banner & Sub-headline trên trang chủ coolmate.me", "Quyết định lướt tiếp hay bấm xem chỉ trong 3 giây đầu", "Áo giữ nhiệt nam Heattech nội địa & Áo khoác gió 2 lớp trượt nước", "Mua combo tiết kiệm 15% + Miễn phí vận chuyển đơn từ 200.000 VND", "Tiêu đề chính tối đa 8 từ, dòng phụ tối đa 18 từ, nút bấm CTA 3 - 4 từ"],
            ["D2C_CRM", "Email Newsletter gửi khách hàng đã mua đồ hè", "Đọc trên điện thoại buổi sáng, quan tâm tính ứng dụng phối đồ đi làm", "Combo mặc lót trong sơ mi và khoác ngoài chống gió sương sớm", "Tặng kèm 1 đôi tất cổ cao ấm áp cho đơn đặt sớm trong 72 giờ đầu", "Tiêu đề email < 50 ký tự, nội dung thân thư 140 - 170 từ"],
            ["D2C_VID", "Kịch bản Hook & Thoại video ngắn 30 giây (Reels/TikTok)", "Cần hình ảnh trực quan test độ trượt nước và độ mỏng gọn ngay 3 giây đầu", "Áo khoác gió 2 lớp chống thấm nhẹ gập gọn trong túi áo", "Gắn giỏ hàng chính hãng kèm cam kết đổi trả 60 ngày", "Chia cột Giây (0-3s, 3-15s, 15-25s, 25-30s) gồm Cảnh quay & Lời thoại đọc < 75 từ"],
        ],
        "tasks": [
            "Phân tích cách điều chỉnh 3 thành phần `Role`, `Constraints` và `Output Format` trong khung RCTCO khi chuyển từ kênh hiển thị tức thời (`D2C_WEB`) sang kênh đọc chiều sâu vừa phải (`D2C_CRM`) và kênh nghe nhìn chuyển động (`D2C_VID`), trong khi vẫn giữ đồng nhất thông tin ưu đãi thật ở `Context`.",
            "Sáng tạo trọn bộ 03 câu lệnh Prompt RCTCO độc lập tương ứng với 3 điểm chạm `D2C_WEB`, `D2C_CRM` và `D2C_VID` dựa trên bảng thông số chiến dịch.",
            "Thực thi cả 3 câu lệnh trên Google Gemini để thu thập bộ sản phẩm nội dung đa kênh và thực hiện đo đếm nghiêm ngặt các giới hạn kỹ thuật (số từ tiêu đề Banner, số ký tự tiêu đề Email, số từ lời thoại đọc trong 30 giây).",
            "Đánh giá mức độ nhất quán bản sắc thương hiệu Coolmate (gọn gàng, nam tính, tập trung công năng thật) xuyên suốt cả 3 sản phẩm đầu ra và chỉnh sửa lại ít nhất 1 chi tiết nếu AI viết hơi sáo rỗng."
        ],
        "deliverables": [
            "(1) Phân tích nguyên tắc biến thiên `Role`, `Constraints` và `Output Format` trên 3 điểm chạm D2C.",
            "(2) Bộ 03 câu lệnh Prompt RCTCO hoàn chỉnh cho Website Banner, Email CRM và Video 30 giây.",
            "(3) Kết quả thực tế thu được từ Google Gemini cho cả 3 kênh kèm bảng kiểm đếm giới hạn số từ/ký tự.",
            "(4) Nhận xét tính nhất quán thương hiệu và minh chứng chỉnh sửa tinh gọn câu chữ của con người."
        ],
        "rubric": [
            ("Tư duy biến thiên cấu trúc RCTCO theo hành vi từng kênh", 25, 2.5, [
                ("Làm rõ sự khác biệt về nhịp độ tiếp nhận thông tin giữa lướt Web 3 giây, đọc Email buổi sáng và xem Video thử nghiệm trực quan 30 giây (2.5 điểm).",),
            ]),
            ("Sáng tạo 3 câu lệnh RCTCO chuẩn xác, giàu tính kiểm soát", 30, 3.0, [
                ("Cả 3 câu lệnh đều đủ 5 phần RCTCO, cài đặt chính xác các ngưỡng định lượng (8 từ/18 từ cho Web, < 50 ký tự tiêu đề Email, chia 4 mốc thời gian < 75 từ lời thoại cho Video) và đúng ưu đãi từng kênh (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và đo kiểm định lượng đầu ra", 25, 2.5, [
                ("Cung cấp đủ 3 kết quả từ Google Gemini và kiểm đếm minh bạch số từ/ký tự thực tế so với ràng buộc đặt ra, không phát sinh thông số vải hay giảm giá sai (2.5 điểm).",),
            ]),
            ("Biên tập hoàn thiện bản sắc thương hiệu và trình bày", 20, 2.0, [
                ("Có bước biên tập tinh chỉnh thực chất của con người để câu chữ tự nhiên, đúng chất Coolmate (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, bố cục rõ 4 phần sản phẩm đầu ra (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M4",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Lesson 2 & Lesson 3: Cá nhân hóa thông điệp hội viên bằng RCTCO",
        "h1": "Tái thiết kế hệ thống câu lệnh cá nhân hóa thông điệp tri ân hội viên CoolClub theo phân hạng chi tiêu tại Coolmate",
        "context": (
            "Chương trình khách hàng thân thiết CoolClub của Coolmate giai đoạn 2024 - 2026 phân chia hội viên thành các hạng (Bạc, Vàng, Bạch Kim) với mức hoàn tiền CoolCash và quyền lợi quà sinh nhật khác nhau. "
            "Hiện tại đội ngũ CRM chỉ dùng một mẫu thông báo chung chung gửi cho mọi khách hàng, làm giảm tỷ lệ mở tin và chưa tôn vinh được nhóm khách hàng gắn bó lâu năm."
        ),
        "situation": (
            "Bạn là Chuyên viên Quản trị Quan hệ Khách hàng (CRM Specialist) tại Coolmate. "
            "Trưởng phòng Tăng trưởng giao bạn bảng dữ liệu đặc quyền của các nhóm hội viên CoolClub và yêu cầu bạn thiết kế khung câu lệnh RCTCO có khả năng cá nhân hóa sắc thái thông điệp theo từng phân hạng mà tuyệt đối không nhầm lẫn tỷ lệ hoàn tiền CoolCash giữa các hạng."
        ),
        "data_intro": (
            "Bảng cấu trúc phân hạng và quyền lợi hội viên CoolClub tại Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Phan_Hang", "Ten_Hang_Hoi_Vien", "Dieu_Kien_Chi_Tieu_Luy_Ke", "Ty_Le_Hoan_CoolCash", "Quyen_Loi_Dac_Biet_Thang_Sinh_Nhat", "Muc_Tieu_Hanh_Vi_Can_Thuc_Day"],
            ["CC_NEW", "Khách mới mua lần đầu", "Vừa hoàn tất đơn đầu tiên từ 300.000 VND", "3% giá trị đơn", "Tặng mã miễn phí vận chuyển đơn thứ hai", "Khuyến khích kích hoạt tài khoản CoolClub và mua lặp lại lần 2"],
            ["CC_SIL", "Hội viên Hạng Bạc", "Từ 1.000.000 đến dưới 3.000.000 VND/năm", "5% giá trị đơn", "Voucher giảm 15% tối đa 100.000 VND tháng sinh nhật", "Nhắc sử dụng số dư CoolCash sắp hết hạn cuối quý"],
            ["CC_GLD", "Hội viên Hạng Vàng", "Từ 3.000.000 đến dưới 6.000.000 VND/năm", "7% giá trị đơn", "Quà tặng hộp tất/áo thun chọn sẵn + Voucher giảm 20%", "Giới thiệu trải nghiệm sớm dòng sản phẩm công nghệ mới"],
            ["CC_PLT", "Hội viên Bạch Kim", "Từ 6.000.000 VND/năm trở lên", "10% giá trị đơn", "Bộ quà tặng thiết kế riêng + Đường dây hỗ trợ ưu tiên", "Tri ân sâu sắc sự đồng hành, không thúc ép bán hàng lộ liễu"],
            ["CC_SLP", "Hội viên ngủ đông 6 tháng", "Đã từng đạt Hạng Bạc nhưng 180 ngày chưa phát sinh đơn", "Giữ mức tích lũy hiện có", "Tặng ưu đãi quay lại 50.000 VND cho đơn từ 299.000 VND", "Khơi gợi sự thay đổi chất lượng sản phẩm mới của Coolmate"],
            ["CC_SAFE", "Quy tắc bảo mật dữ liệu", "Áp dụng cho mọi phân hạng khi dùng AI", "Chỉ dùng biến `[TEN_HOI_VIEN]`, `[SO_DU_COOLCASH]`", "Không dán danh sách SĐT hoặc lịch sử đơn thật lên Gemini", "Đảm bảo tuân thủ an toàn thông tin khách hàng 100%"],
        ],
        "tasks": [
            "Phân tích sự khác biệt tâm lý và kỳ vọng giao tiếp giữa 3 nhóm tiêu biểu: `CC_NEW` (cần hướng dẫn rõ lợi ích dễ hiểu), `CC_PLT` (cần sự trân trọng tinh tế, tránh giọng văn chào mời giảm giá ồn ào) và `CC_SLP` (cần lời hỏi thăm tự nhiên để kích hoạt quay lại).",
            "Thiết kế một Khung câu lệnh RCTCO linh hoạt (Master CRM Prompt) kèm bảng tham số đầu vào cho phép tạo nhanh thông điệp riêng biệt cho từng phân hạng mà khóa chặt tỷ lệ hoàn CoolCash (3% / 5% / 7% / 10%) và biến giữ chỗ `[TEN_HOI_VIEN]`, `[SO_DU_COOLCASH]`.",
            "Thực hành trên Google Gemini để sinh ra 02 thông điệp hoàn chỉnh đối lập về sắc thái: một bản dành cho `CC_PLT` (Hội viên Bạch Kim dịp sinh nhật) và một bản dành cho `CC_SLP` (Hội viên ngủ đông 180 ngày).",
            "Đánh giá chéo 2 thông điệp đầu ra để kiểm chứng không xảy ra hiện tượng 'râu ông nọ cắm cằm bà kia' về mức phần trăm CoolCash hoặc điều kiện đơn tối thiểu, đồng thời đề xuất tiêu chí kiểm tra trước khi nạp mẫu vào hệ thống gửi tin tự động."
        ],
        "deliverables": [
            "(1) Phân tích tâm lý tiếp nhận và định hướng giọng điệu giao tiếp cho 3 nhóm hội viên CoolClub.",
            "(2) Thiết kế Master CRM Prompt theo cấu trúc RCTCO sử dụng biến giữ chỗ an toàn PII.",
            "(3) Minh chứng 2 thông điệp đầu ra thực tế từ Google Gemini cho `CC_PLT` và `CC_SLP`.",
            "(4) Kiểm định chéo quyền lợi số liệu và danh mục rà soát trước khi phát hành chiến dịch CRM."
        ],
        "rubric": [
            ("Phân tích sắc thái tâm lý từng phân hạng hội viên CoolClub", 25, 2.5, [
                ("Phân biệt tinh tế cách trò chuyện với khách mới, khách VIP Bạch Kim (trân trọng vị thế, không thúc ép giảm giá thô) và khách ngủ đông 6 tháng (2.5 điểm).",),
            ]),
            ("Thiết kế Master CRM Prompt chuẩn RCTCO và an toàn PII", 30, 3.0, [
                ("Câu lệnh đầy đủ 5 phần RCTCO, ràng buộc chặt quyền lợi số học theo từng mã hạng và chỉ sử dụng biến giữ chỗ `[TEN_HOI_VIEN]`, `[SO_DU_COOLCASH]` (3.0 điểm).",),
            ]),
            ("Thực nghiệm 2 bản thông điệp đối lập trên Google Gemini", 25, 2.5, [
                ("Hai bản thông điệp `CC_PLT` và `CC_SLP` thể hiện rõ sự khác biệt về giọng văn, giữ chính xác 100% quyền lợi 10% CoolCash cho Bạch Kim và ưu đãi 50.000 VND cho đơn từ 299.000 VND của nhóm ngủ đông (2.5 điểm).",),
            ]),
            ("Kiểm định chéo và trình bày tài liệu", 20, 2.0, [
                ("Đề xuất danh mục kiểm tra thực tế tránh gửi nhầm quyền lợi phân hạng trên hệ thống tự động (1.5 điểm).",),
                ("Đạt chuẩn 600 - 800 từ, trình bày mạch lạc, không sai lỗi chính tả (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M4",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Lesson 2 & Lesson 3: Ứng dụng RCTCO trong tuyển dụng và văn hóa doanh nghiệp",
        "h1": "Đề xuất bộ câu lệnh RCTCO hỗ trợ xây dựng tiêu chí sàng lọc và soạn thư mời phỏng vấn khối vận hành tại Coolmate",
        "context": (
            "Với tốc độ tăng trưởng đơn hàng thương mại điện tử giai đoạn 2024 - 2026, bộ phận Nhân sự (People Team) của Coolmate thường xuyên tuyển dụng các vị trí Chuyên viên CSKH Đa kênh và Giám sát Ca Kho Hoàn tất Đơn hàng. "
            "Coolmate đề cao văn hóa thẳng thắn, tốc độ và tận tâm phục vụ khách hàng, nên các thông báo tuyển dụng và thư mời phỏng vấn đều cần phản ánh đúng tinh thần trẻ trung nhưng chuyên nghiệp đó."
        ),
        "situation": (
            "Bạn là Chuyên viên Thu hút Nhân tài (Talent Acquisition Specialist) tại Coolmate. "
            "Để chuẩn hóa khâu chuẩn bị tuyển dụng mà vẫn tuân thủ tuyệt đối nguyên tắc không tải CV ứng viên thật lên AI công cộng, Trưởng phòng Nhân sự giao bạn xây dựng bộ đôi câu lệnh RCTCO giúp chuyển hóa yêu cầu tuyển dụng thô của trưởng bộ phận thành Bảng tiêu chí đánh giá ứng viên và Mẫu thư mời phỏng vấn chuẩn văn hóa Coolmate."
        ),
        "data_intro": (
            "Bảng yêu cầu tuyển dụng thực tế từ 2 bộ phận vận hành tại Coolmate (tham chiếu phương pháp chuẩn hóa yêu cầu trong `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Hang_Muc", "Thong_Tin_Tuyen_Dung", "Chi_Tiet_Yeu_Cau_Tu_Truong_Bo_Phan", "Nguyen_Tac_Tuan_Thu_Va_Van_Hoa"],
            ["TA_01", "Vị trí tuyển dụng", "Chuyên viên Chăm sóc Khách hàng Đa kênh (Full-time tại văn phòng Quận 7, TP.HCM)", "Ghi rõ địa điểm và hình thức làm việc"],
            ["TA_02", "Yêu cầu năng lực cốt lõi", "Gõ phím nhanh, diễn đạt tiếng Việt gãy gọn, bình tĩnh khi khách hàng bức xúc, biết dùng cơ bản Google Sheets", "Đánh giá qua bài test tình huống thực tế, không phân biệt trường đại học"],
            ["TA_03", "Ca làm việc đặc thù", "Xoay ca linh hoạt (Ca sáng 08:00 - 17:00; Ca chiều tối 13:30 - 22:00), nghỉ 1 ngày/tuần", "Bắt buộc thông báo minh bạch ngay trong thư mời phỏng vấn"],
            ["TA_04", "Chế độ đãi ngộ công bố", "Thu nhập 9.000.000 - 12.000.000 VND/tháng theo năng lực + phụ cấp ăn trưa + ưu đãi mua sản phẩm nội bộ", "Không hứa hẹn mức thưởng vượt khung chưa phê duyệt"],
            ["TA_05", "Cấu trúc buổi phỏng vấn", "Vòng 1 trực tiếp 45 phút: 15 phút làm bài xử lý 3 tin nhắn khách đổi size + 30 phút trao đổi cùng Trưởng nhóm CSKH", "Giúp ứng viên chuẩn bị tâm thế thoải mái, minh bạch"],
            ["TA_06", "Biến thông tin ứng viên", "Sử dụng `[TEN_UNG_VIEN]`, `[NGAY_GIO_PHONG_VAN]`, `[NGUOI_LIEN_HE_HR]`", "Tuyệt đối không nhập tên, SĐT hay CV thật của ứng viên lên Gemini"],
        ],
        "tasks": [
            "Phân tích cách chuyển hóa các yêu cầu định tính của trưởng bộ phận (`bình tĩnh khi khách bức xúc`, `diễn đạt gãy gọn`) thành đầu vào rõ ràng trong câu lệnh để AI tạo ra tiêu chí quan sát đo lường được thay vì những lời nhận xét cảm tính.",
            "Thiết kế Câu lệnh RCTCO số 1 yêu cầu Google Gemini tạo Bảng tiêu chí chấm bài test 15 phút và câu hỏi phỏng vấn hành vi cho vị trí Chuyên viên CSKH Đa kênh dựa trên `TA_01..TA_05`, có ràng buộc loại bỏ mọi tiêu chí thiên kiến ngoại hình/vùng miền/trường lớp.",
            "Thiết kế Câu lệnh RCTCO số 2 yêu cầu Google Gemini soạn Mẫu Email mời phỏng vấn Vòng 1 mang đậm văn hóa minh bạch, thân thiện của Coolmate, tích hợp đầy đủ thông tin ca làm việc `TA_03`, cấu trúc buổi phỏng vấn `TA_05` và các biến giữ chỗ `TA_06`.",
            "Thực thi cả 2 câu lệnh trên Google Gemini, thu thập kết quả đầu ra và kiểm tra chéo tính minh bạch thông tin cũng như an toàn bảo mật dữ liệu ứng viên."
        ],
        "deliverables": [
            "(1) Phân tích phương pháp lượng hóa yêu cầu năng lực mềm khi thiết kế đầu vào cho AI.",
            "(2) Toàn văn 02 câu lệnh Prompt RCTCO (xây dựng tiêu chí phỏng vấn và soạn thư mời phỏng vấn).",
            "(3) Kết quả thực tế từ Google Gemini cho cả 2 câu lệnh.",
            "(4) Bản rà soát tính công bằng tuyển dụng, tính minh bạch thông tin xoay ca và bảo mật PII ứng viên."
        ],
        "rubric": [
            ("Chuyển hóa sắc nét yêu cầu năng lực định tính thành đầu vào có cấu trúc", 20, 2.0, [
                ("Làm rõ cách định nghĩa hành vi quan sát được cho kỹ năng xử lý khiếu nại và diễn đạt văn bản trước khi giao việc cho AI (2.0 điểm).",),
            ]),
            ("Thiết kế bộ đôi câu lệnh RCTCO chuẩn xác, nhân văn và minh bạch", 35, 3.5, [
                ("Câu lệnh 1 cài đặt rõ ràng buộc chống thiên kiến tuyển dụng và bám sát bài test xử lý tin nhắn 15 phút (1.75 điểm).",),
                ("Câu lệnh 2 đưa đủ thông tin địa điểm Quận 7, khung giờ xoay ca đến 22:00, cấu trúc 45 phút và dùng biến giữ chỗ an toàn PII (1.75 điểm).",),
            ]),
            ("Chất lượng kết quả thực nghiệm trên Google Gemini", 25, 2.5, [
                ("Thang tiêu chí phỏng vấn và mẫu thư mời thu được từ Google Gemini thực tế, giọng văn gần gũi, tôn trọng ứng viên đúng tinh thần Coolmate (2.5 điểm).",),
            ]),
            ("Rà soát tuân thủ và trình bày tài liệu", 20, 2.0, [
                ("Kiểm chứng rõ không lộ dữ liệu cá nhân, không hứa mức lương ngoài khung 9 - 12 triệu VND (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục, không lỗi chính tả (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M5",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 02: Thiết kế quy chuẩn chuyển đổi yêu cầu thành Prompt RCTCO",
        "h1": "Thiết kế quy chuẩn chuyển đổi yêu cầu nghiệp vụ thành Prompt RCTCO giảm thời gian phản hồi SLA cho đội ngũ CSKH tại Coolmate",
        "context": (
            "Dữ liệu vận hành của bộ phận CSKH Coolmate giai đoạn 2024 - 2026 cho thấy điểm chất lượng câu lệnh thô trung bình chỉ đạt 4,25/10, khiến nhân viên phải gõ đi gõ lại 3 - 4 lần mới lấy được tin nhắn tạm ổn, làm kéo dài thời gian xử lý cam kết (Resolution SLA). "
            "Khi thử nghiệm chuẩn hóa theo mô hình RCTCO, điểm chất lượng vọt lên mức trung bình 8,96/10."
        ),
        "situation": (
            "Bạn là Trưởng phòng Trải nghiệm Khách hàng (Head of Customer Experience) tại Coolmate. "
            "Để nhân rộng kết quả này cho toàn bộ 35 nhân viên trực đa kênh (Facebook, Zalo OA, Shopee, TikTok Shop, Email), bạn cần thiết kế Bản Quy chuẩn Chuyển đổi Yêu cầu Nghiệp vụ sang Prompt RCTCO (RCTCO Conversion SOP) dựa trên phân tích dữ liệu tổng hợp của 5 nhóm ý định khách hàng lớn nhất."
        ),
        "data_intro": (
            "Bảng thống kê hiệu suất câu lệnh theo 5 nhóm ý định khách hàng phổ biến nhất tại Coolmate (trích xuất tổng hợp từ `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Nhom", "Y_Dinh_Khach_Hang", "Kenh_Chinh", "Loi_Prompt_Pho_Bien_Nhat", "Diem_Prompt_Tho_TB", "Diem_RCTCO_TB", "SLA_Muc_Tieu_Gio"],
            ["INT_01", "Đổi size áo thun / quần short", "Facebook Inbox", "Thiếu bối cảnh số ngày mua & điều kiện tem mác", "4.1", "8.9", "4"],
            ["INT_02", "Hoàn tiền đơn giao chậm quá hẹn", "Zalo OA", "Không nêu định dạng đầu ra ngắn gọn & bước đối soát", "4.8", "9.1", "4"],
            ["INT_03", "Hỏi chất liệu vải và bảng chọn size", "Shopee Chat", "Câu lệnh quá mơ hồ 3 - 4 từ, thiếu chiều cao cân nặng", "4.2", "8.8", "2"],
            ["INT_04", "Khiếu nại lỗi đường may / phụ liệu", "Email CSKH", "Thiếu ràng buộc chính sách đổi trả 60 ngày miễn phí ship", "3.7", "8.9", "8"],
            ["INT_05", "Xin xuất hóa đơn VAT điện tử", "TikTok Shop", "Đặt nhiều yêu cầu mâu thuẫn & nhầm hạn 07 ngày", "4.0", "9.0", "12"],
            ["INT_06", "Đơn hàng quá mốc 60 ngày xin đổi", "Facebook & Email", "Thiếu giới hạn thẩm quyền & hướng từ chối giữ thiện cảm", "3.6", "8.7", "8"],
        ],
        "tasks": [
            "Phân tích dữ liệu bảng thống kê: tính mức chênh lệch điểm chất lượng trung bình giữa Prompt RCTCO và Prompt thô trên 6 nhóm ý định, đồng thời xác định 2 nhóm ý định nào đang có điểm câu lệnh thô thấp nhất cần ưu tiên chuẩn hóa khẩn cấp.",
            "Thiết kế Quy trình 4 bước chuyển đổi yêu cầu khách hàng thành Prompt RCTCO trong vòng 60 giây dành cho nhân viên trực ca (Bước 1: Đọc ý định & kiểm tra mốc ngày mua -> Bước 2: Gọi đúng khối Context chính sách -> Bước 3: Khóa Constraints thẩm quyền & PII -> Bước 4: Chọn Output Format theo kênh chat/email).",
            "Thiết kế 01 Khung mẫu RCTCO tổng quát (Universal CSKH Prompt Template) có các ô điền biến động `[KENH_GIAO_TIEP]`, `[Y_DINH_KHACH]`, `[SO_NGAY_MUA]`, `[CHINH_SACH_AP_DUNG]`, `[DO_DAI_TOI_DA]` và chạy kiểm thử thực tế trên Google Gemini với 1 ca phức tạp kết hợp (`INT_04` hoặc `INT_06`).",
            "Xây dựng bộ tiêu chuẩn kiểm tra chất lượng câu lệnh đầu vào (Prompt QA Checklist) giúp tổ trưởng CSKH đánh giá định kỳ kỹ năng sử dụng AI của nhân viên."
        ],
        "deliverables": [
            "(1) Phân tích định lượng khoảng cách điểm số (`Raw` vs `RCTCO`) và xác định thứ tự ưu tiên chuẩn hóa từ bảng dữ liệu.",
            "(2) Quy trình thao tác 4 bước chuyển đổi yêu cầu sang Prompt RCTCO trong 60 giây.",
            "(3) Khung mẫu Universal CSKH Prompt Template kèm minh chứng chạy thử nghiệm thành công trên Google Gemini.",
            "(4) Bộ tiêu chuẩn Prompt QA Checklist dành cho cấp quản lý đội ngũ CSKH Coolmate."
        ],
        "rubric": [
            ("Phân tích số liệu sắc bén và xác định đúng điểm nghẽn ưu tiên", 20, 2.0, [
                ("Tính đúng mức tăng điểm trung bình từ 4,07 lên 8,90 (+4,83 điểm) và chỉ đúng 2 nhóm điểm thấp nhất cần ưu tiên là `INT_06` (3,6 điểm) và `INT_04` (3,7 điểm) (2.0 điểm).",),
            ]),
            ("Thiết kế quy trình 4 bước chuyển đổi thực tiễn, tốc độ cao", 30, 3.0, [
                ("Quy trình 4 bước logic, dễ áp dụng dưới áp lực SLA 2 - 4 giờ, giải quyết triệt để cả 5 lỗi giao tiếp phổ biến trong bảng (3.0 điểm).",),
            ]),
            ("Thiết kế Universal Template và kiểm nghiệm thực tế trên Google Gemini", 30, 3.0, [
                ("Khung mẫu có cấu trúc biến động khoa học, chạy ra phản hồi chuẩn xác trên Google Gemini cho tình huống phức tạp mà không lộ PII hay vượt thẩm quyền (3.0 điểm).",),
            ]),
            ("Bộ Prompt QA Checklist và chuẩn mực trình bày SOP", 20, 2.0, [
                ("Checklist chấm điểm câu lệnh rõ ràng, đo đếm được cho tổ trưởng QA (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục chuẩn tài liệu quy trình doanh nghiệp (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M5",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 02: Thiết kế khung kiểm định chất lượng câu lệnh Marketing",
        "h1": "Thiết kế khung kiểm định chất lượng câu lệnh đầu vào trước khi sản xuất nội dung đa kênh tại Coolmate",
        "context": (
            "Phòng Marketing Tăng trưởng của Coolmate giai đoạn 2024 - 2026 cộng tác cùng lúc với nhiều nhân sự nội bộ và cộng tác viên viết bài bên ngoài (Freelance Copywriters) để sản xuất hàng trăm nội dung quảng cáo, bài blog phối đồ và mô tả gian hàng mỗi tháng. "
            "Khi các cộng tác viên dùng câu lệnh sơ sài trên LLM, bản thảo nộp về thường sai thông số chất liệu, lệch tông giọng thương hiệu và tốn rất nhiều thời gian biên tập lại."
        ),
        "situation": (
            "Bạn là Quản lý Tiêu chuẩn Nội dung Thương hiệu (Brand Content Standards Manager) tại Coolmate. "
            "Giám đốc Marketing yêu cầu bạn thiết kế Khung Kiểm định Chất lượng Câu lệnh Đầu vào (Pre-Generation Prompt Quality Gate) bắt buộc mọi nhân sự và cộng tác viên phải đối chiếu trước khi dùng Google Gemini sinh bản thảo."
        ),
        "data_intro": (
            "Bảng kiểm toán 6 lỗi bản thảo nội dung bắt nguồn từ câu lệnh đầu vào yếu của cộng tác viên tại Coolmate (tham chiếu `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Kiem_Toan", "Hang_Muc_Noi_Dung", "Loi_Phat_Hien_Tren_Ban_Thao_Nop_Ve", "Nguyen_Nhan_Goc_O_Cau_Lenh_Prompt", "Thoi_Gian_Sua_Lai_Phut"],
            ["MK_01", "Bài Facebook Ads áo thun chạy bộ", "Ghi chất liệu 100% Cotton thấm mồ hôi (thực tế dòng chạy bộ là 100% Polyester tính năng Quick-Dry)", "Không cung cấp thành phần vải chuẩn vào mục Context", "35"],
            ["MK_02", "Bài Blog hướng dẫn chọn đồ công sở nam", "Văn phong dịch thuật ngô nghê kiểu phương Tây (khuyên mặc vest dạ 3 lớp giữa mùa hè TP.HCM)", "Thiếu Context khí hậu nhiệt đới Việt Nam và gu ăn mặc tối giản", "45"],
            ["MK_03", "Tiêu đề quảng cáo TikTok Shop", "Dùng từ ngữ giật gân cam kết 'mặc không bao giờ nhăn rách suốt 10 năm' bị sàn từ chối duyệt", "Thiếu Constraints cấm tuyên bố tuyệt đối vi phạm chính sách sàn", "30"],
            ["MK_04", "Mô tả combo quà tặng doanh nghiệp", "Đưa thẳng tên một ngân hàng đối tác cũ chưa xin phép công bố vào bài viết mẫu", "Vi phạm ràng buộc bảo mật thông tin đối tác B2B trong đầu vào", "25"],
            ["MK_05", "Kịch bản livestream giới thiệu kho", "Viết liền một khối chữ 800 từ không có mốc thời gian hay phân đoạn cho MC đọc", "Bỏ trống hoàn toàn thành phần Output Format cho kịch bản nói", "40"],
            ["MK_06", "Tin nhắn SMS Flash Sale cuối tháng", "Dài 320 ký tự có dấu làm đội gấp 3 lần chi phí tin nhắn SMS dự kiến", "Không khóa giới hạn cứng 160 ký tự không dấu trong Constraints", "20"],
        ],
        "tasks": [
            "Từ bảng kiểm toán 6 mã lỗi `MK_01..MK_06`, tính tổng thời gian lãng phí cho việc biên tập sửa lỗi và phân tích quy luật: thành phần nào trong cấu trúc 5 phần RCTCO bị bỏ sót nhiều nhất và gây thiệt hại trực tiếp về chi phí/kiểm duyệt.",
            "Thiết kế Thang chấm điểm chất lượng câu lệnh đầu vào 10 điểm (Prompt Readiness Scorecard) chia làm 5 tiêu chí tương ứng 5 chữ cái R - C - T - C - O, quy định rõ câu lệnh đạt tối thiểu bao nhiêu điểm mới được phép dùng để sản xuất nội dung cho Coolmate.",
            "Chọn lỗi `MK_01` hoặc `MK_06`, thiết kế một câu lệnh mẫu đạt chuẩn 10/10 theo thang điểm bạn vừa tạo và chạy thực tế trên Google Gemini để làm ví dụ minh họa chuẩn trong tài liệu hướng dẫn cộng tác viên.",
            "Xây dựng bộ Thẻ dữ liệu thương hiệu cố định (Coolmate Brand Context Block - dưới 100 từ) chứa tinh thần thương hiệu, đặc điểm khí hậu/form dáng nam giới Việt và danh sách từ ngữ cấm dùng để cộng tác viên luôn dán kèm vào đầu mọi Prompt."
        ],
        "deliverables": [
            "(1) Phân tích định lượng thời gian sửa lỗi lãng phí và chẩn đoán thành phần RCTCO khuyết thiếu trọng yếu từ `MK_01..MK_06`.",
            "(2) Thang chấm điểm Prompt Readiness Scorecard thang 10 điểm kèm ngưỡng đạt chuẩn.",
            "(3) Câu lệnh mẫu đạt chuẩn và kết quả đầu ra thực tế trên Google Gemini cho `MK_01` hoặc `MK_06`.",
            "(4) Khối văn bản chuẩn Coolmate Brand Context Block (< 100 từ) tái sử dụng cho toàn bộ cộng tác viên."
        ],
        "rubric": [
            ("Phân tích gốc rễ lãng phí biên tập từ chất lượng câu lệnh", 20, 2.0, [
                ("Tính đúng tổng thời gian sửa lại 195 phút (3 giờ 15 phút cho chỉ 6 bài) và chỉ rõ hai lỗ hổng nghiêm trọng nhất nằm ở `Context` (sai vải, lệch khí hậu Việt Nam) và `Constraints` (vượt 160 ký tự SMS, vi phạm kiểm duyệt sàn, lộ tên đối tác) (2.0 điểm).",),
            ]),
            ("Thiết kế thang chấm điểm Prompt Readiness Scorecard khoa học", 30, 3.0, [
                ("Thang 10 điểm phân bổ hợp lý cho 5 trụ cột R-C-T-C-O với mức mô tả đạt/chưa đạt tường minh và quy định điểm sàn hợp lý (ví dụ >= 8,5/10 và không liệt mục Bảo mật/Thông số) (3.0 điểm).",),
            ]),
            ("Minh họa câu lệnh mẫu trên Google Gemini chuẩn xác", 25, 2.5, [
                ("Kết quả chạy trên Google Gemini khắc phục triệt để lỗi gốc (viết đúng 100% Polyester Quick-Dry cho `MK_01` hoặc giữ nghiêm ngặt <= 160 ký tự không dấu cho `MK_06`) (2.5 điểm).",),
            ]),
            ("Sáng tạo Coolmate Brand Context Block và trình bày tài liệu", 25, 2.5, [
                ("Khối Brand Context Block cô đọng dưới 100 từ, giàu tính ứng dụng thực tế cho cộng tác viên sao chép dán nhanh (2.0 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục mạch lạc, văn phong chuyên nghiệp (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S02",
        "level": "M5",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 02: Thiết kế tài liệu khắc phục 5 nhóm lỗi giao tiếp AI phổ biến",
        "h1": "Thiết kế tài liệu hướng dẫn khắc phục 5 nhóm lỗi giao tiếp AI phổ biến dành cho nhân sự mới tại Coolmate",
        "context": (
            "Qua phân tích 120 bản ghi thực tế tại Coolmate giai đoạn 2024 - 2026, toàn bộ các phản hồi AI kém chất lượng của nhân sự mới đều xoay quanh đúng 5 nhóm lỗi giao tiếp lặp đi lặp lại: câu lệnh quá mơ hồ 3 - 4 từ, thiếu bối cảnh đơn hàng, thiếu ràng buộc chính sách 60 ngày, đặt nhiều yêu cầu mâu thuẫn và không nêu định dạng đầu ra."
        ),
        "situation": (
            "Bạn là Chuyên viên Phát triển Năng lực Số (Digital Capability Lead) tại Coolmate. "
            "Ban Nhân sự và Ban Vận hành phối hợp giao cho bạn biên soạn Tài liệu Hướng dẫn Chẩn đoán & Khắc phục 5 Nhóm Lỗi Prompting (Prompt Troubleshooting Guide) để phát cho mọi nhân sự mới thuộc khối CSKH, Marketing và Vận hành TMĐT."
        ),
        "data_intro": (
            "Bảng tổng hợp dữ liệu thực nghiệm của 5 nhóm lỗi giao tiếp AI ghi nhận trong hệ thống Coolmate (đối chiếu trực tiếp `Datasets/coolmate_customer_requests_raw.csv`):"
        ),
        "table": [
            ["Ma_Nhom_Loi", "Ten_Nhom_Loi_Giao_Tiep", "Vi_Du_Cau_Lenh_Loi_Thuc_Te", "He_Qua_Tren_Ket_Qua_AI", "Thanh_Phan_RCTCO_Can_Bo_Sung"],
            ["FL_01", "Câu lệnh quá mơ hồ 3 - 4 từ", "Tư vấn size áo polo", "AI trả lời chung chung theo cỡ quốc tế, không hỏi chiều cao cân nặng khách", "Task cụ thể + Context form dáng nam Việt"],
            ["FL_02", "Thiếu bối cảnh đơn hàng", "Viết tin nhắn báo đổi áo cho khách", "Không phân biệt được đơn 12 ngày (còn hạn) hay đơn 75 ngày (quá hạn)", "Context trạng thái đơn, số ngày mua & kênh chat"],
            ["FL_03", "Thiếu ràng buộc chính sách 60 ngày", "Trả lời khiếu nại bung chỉ quần short", "AI yêu cầu khách chịu phí ship hoặc từ chối đổi sau 7 ngày", "Constraints chính sách 60 ngày & thẩm quyền hỗ trợ"],
            ["FL_04", "Đặt nhiều yêu cầu mâu thuẫn", "Viết thật ngắn 2 câu nhưng phải giải thích kỹ 6 bước xuất VAT và bảng giá", "AI cắt cụt thông tin quan trọng hoặc phớt lờ giới hạn độ dài", "Đồng bộ nhất quán giữa Task, Constraints & Output Format"],
            ["FL_05", "Không nêu định dạng đầu ra", "Xử lý yêu cầu hoàn tiền đơn Zalo giao chậm", "AI xuất bài văn dài 400 từ thay vì tin nhắn chia ý ngắn kèm khung điền", "Output Format quy định rõ cấu trúc, số từ và biến giữ chỗ"],
            ["FL_06", "Quên ẩn danh thông tin khách", "Dán nguyên tin nhắn có SĐT 0908xxxxxx và địa chỉ nhà khách vào AI", "Rủi ro rò rỉ dữ liệu cá nhân khách hàng D2C lên nền tảng ngoài", "Quy tắc tiền xử lý ẩn danh PII bắt buộc trước khi Prompt"],
        ],
        "tasks": [
            "Thiết kế cấu trúc Bảng chẩn đoán nhanh Triệu chứng - Nguyên nhân - Thuốc đặc trị cho cả 5 nhóm lỗi giao tiếp (`FL_01..FL_05`) kèm quy tắc tiền xử lý an toàn thông tin (`FL_06`), giúp nhân sự mới nhìn vào kết quả lỗi của AI là biết ngay cần sửa thành phần nào trong RCTCO.",
            "Xây dựng Công thức kiểm tra ngược 5 câu hỏi tự vấn (5-Question Self-Check) tương ứng với R - C - T - C - O để nhân viên đọc nhẩm trong 15 giây trước khi gửi yêu cầu cho Google Gemini.",
            "Chọn 1 ca kết hợp từ 2 lỗi trở lên (ví dụ vừa mơ hồ 4 từ `FL_01`, vừa thiếu định dạng đầu ra `FL_05` trên kênh Shopee Chat tư vấn chọn size đồ lót Modal hoặc áo Polo), chạy thực nghiệm cặp Trước sửa - Sau sửa trên Google Gemini để đưa làm minh chứng trực quan trong tài liệu.",
            "Đề xuất lộ trình áp dụng tài liệu trong 2 tuần thử việc đầu tiên kèm chỉ số mục tiêu nâng điểm câu lệnh nội bộ từ mức nền ~4,25/10 lên >= 8,5/10."
        ],
        "deliverables": [
            "(1) Cẩm nang chẩn đoán Triệu chứng - Nguyên nhân - Cách khắc phục cho `FL_01..FL_06`.",
            "(2) Bộ 5 câu hỏi tự kiểm tra 15 giây theo khung RCTCO.",
            "(3) Minh chứng thực nghiệm cặp câu lệnh Trước sửa - Sau sửa trên Google Gemini.",
            "(4) Lộ trình huấn luyện 2 tuần đầu thử việc và chỉ tiêu đo lường năng lực Prompting nhân sự mới."
        ],
        "rubric": [
            ("Hệ thống hóa sắc nét cơ chế chẩn đoán và khắc phục FL_01..FL_06", 30, 3.0, [
                ("Chỉ dẫn rõ triệu chứng nhận biết trên văn bản đầu ra và thao tác sửa trực tiếp vào từng mảnh ghép RCTCO cho đủ cả 6 mã trong bảng (3.0 điểm).",),
            ]),
            ("Tính ứng dụng của bộ 5 câu hỏi tự kiểm tra 15 giây", 20, 2.0, [
                ("Năm câu hỏi ngắn gọn, thực tế, bao quát trọn vẹn Vai trò, Bối cảnh + PII, Nhiệm vụ, Ràng buộc chính sách 60 ngày và Định dạng kênh (2.0 điểm).",),
            ]),
            ("Minh chứng thực nghiệm Trước - Sau thuyết phục trên Google Gemini", 30, 3.0, [
                ("Thể hiện rõ sự lột xác từ phản hồi lan man của câu lệnh lỗi sang phản hồi ngắn gọn, đúng form dáng người Việt và đúng bố cục chat TMĐT ở bản RCTCO (3.0 điểm).",),
            ]),
            ("Lộ trình áp dụng 2 tuần thử việc và chuẩn mực trình bày", 20, 2.0, [
                ("Lộ trình thực hành gắn với chỉ số mục tiêu từ 4,25 lên >= 8,5/10 khả thi, dễ đo lường (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, ngôn ngữ sư phạm doanh nghiệp rõ ràng, không dùng từ cấm (0.5 điểm).",),
            ]),
        ],
    },
])

# ==============================================================================
# SESSION 03: Highlands Coffee (Thực hành Prompting cơ bản) - 15 BTVN
# ==============================================================================
EXERCISES.extend([
    {
        "session_code": "S03",
        "level": "M1",
        "bt": "BT1",
        "time_min": 35,
        "focus_lesson": "Thực hành: Thiết kế Prompt soạn thảo văn bản vận hành",
        "h1": "Thiết kế Prompt soạn thảo thông báo điều chỉnh lịch phân ca và vệ sinh quầy pha chế tại Highlands Coffee",
        "context": (
            "Chuỗi cửa hàng Highlands Coffee giai đoạn 2024 - 2026 vận hành ba ca làm việc liên tục (Ca sáng 07:00 - 11:00, Ca trưa 11:00 - 14:00, Ca chiều tối 14:00 - 22:00) tại các tòa nhà văn phòng và khu phố trung tâm. "
            "Cửa hàng trưởng thường phải gửi thông báo nội bộ hàng tuần lên bảng tin nhân viên để nhắc nhở lịch tăng cường giờ cao điểm trưa và tiêu chuẩn vệ sinh máy pha cà phê."
        ),
        "situation": (
            "Bạn là Trợ lý Cửa hàng trưởng tại chi nhánh Highlands Coffee Cầu Giấy (Hà Nội). "
            "Cửa hàng trưởng đưa cho bạn 6 gạch đầu dòng ghi chú vội sau cuộc họp đầu tuần và yêu cầu bạn thiết kế câu lệnh Prompt để Google Gemini soạn thành một bản thông báo nội bộ mạch lạc, khích lệ tinh thần làm việc nhưng vẫn nghiêm túc về kỷ luật vệ sinh an toàn thực phẩm."
        ),
        "data_intro": (
            "Bảng 6 nội dung vận hành cần đưa vào thông báo tuần tại chi nhánh Highlands Coffee Cầu Giấy (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Muc", "Hang_Muc_Van_Hanh", "Thong_Tin_Chi_Tiet_Can_Thong_Bao", "Doi_Tuong_Ap_Dung"],
            ["HC_N01", "Thời gian áp dụng", "Bắt đầu từ thứ Hai tuần tới (ngày 18/11 đến hết ngày 24/11)", "Toàn bộ 18 nhân viên chi nhánh Cầu Giấy"],
            ["HC_N02", "Tăng cường Ca trưa", "Bổ sung thêm 01 Barista phụ trách riêng đơn giao hàng App khung 11:30 - 13:30", "Nhóm Pha chế Ca trưa"],
            ["HC_N03", "Chuẩn đóng gói giao hàng", "Kiểm tra đủ nắp chống tràn, màng bọc nhiệt và ống hút giấy trước khi giao tài xế", "Nhân viên Đóng gói & Thu ngân"],
            ["HC_N04", "Vệ sinh quầy và bàn khách", "Lau dọn mặt bàn khách rời đi trong vòng 3 phút; xả rửa vòi đánh sữa sau mỗi mẻ pha", "Nhân viên Phục vụ sàn & Barista"],
            ["HC_N05", "Ghi nhận tích cực tuần qua", "Điểm đánh giá thái độ nhân viên trên GrabFood chi nhánh đạt 4,9/5 sao", "Tuyên dương tập thể chi nhánh"],
            ["HC_N06", "Xác nhận đã đọc", "Nhân viên ký tên xác nhận tại sổ giao ca trước 21:00 Chủ nhật", "Toàn bộ nhân viên part-time & full-time"],
        ],
        "tasks": [
            "Phân tích yêu cầu nghiệp vụ của bản thông báo nội bộ: xác định rõ mục tiêu truyền thông, giọng điệu phù hợp với đội ngũ nhân viên trẻ (phần lớn là sinh viên làm bán thời gian) và những thông tin định lượng không được phép sai lệch.",
            "Thiết kế 01 câu lệnh Prompt hoàn chỉnh yêu cầu Google Gemini soạn thảo Bản thông báo vận hành tuần 47 cho chi nhánh Highlands Coffee Cầu Giấy từ 6 mục `HC_N01..HC_N06`, có chia mục rõ ràng và độ dài giới hạn 160 - 200 từ.",
            "Thực hành chạy câu lệnh trên Google Gemini, sau đó thử điều chỉnh nhẹ phần yêu cầu giọng điệu (từ hành chính khô khan sang tích cực - khích lệ mở đầu bằng thành tích 4,9/5 sao) và so sánh xem phiên bản nào dễ thúc đẩy nhân viên tự giác tuân thủ hơn."
        ],
        "deliverables": [
            "(1) Phân tích yêu cầu nghiệp vụ và các thông số bắt buộc của bản thông báo nội bộ cửa hàng.",
            "(2) Câu lệnh Prompt thiết kế chuẩn cho tác vụ soạn thảo thông báo và phiên bản tinh chỉnh giọng điệu.",
            "(3) Minh chứng 2 bản thông báo sinh ra từ Google Gemini kèm nhận xét so sánh tính hiệu quả quản trị."
        ],
        "rubric": [
            ("Phân tích đúng mục tiêu và đối tượng nhận thông báo tại cửa hàng", 25, 2.5, [
                ("Xác định đúng đặc điểm nhân sự trẻ ngành F&B cần thông tin ngắn gọn, gạch đầu dòng rõ vai trò từng vị trí (Barista, Thu ngân, Phục vụ sàn) (2.5 điểm).",),
            ]),
            ("Thiết kế câu lệnh Prompt soạn thảo đầy đủ dữ kiện", 35, 3.5, [
                ("Đưa trọn vẹn 6 nội dung `HC_N01..HC_N06` vào Prompt, giữ đúng khung giờ 11:30 - 13:30, tiêu chuẩn dọn bàn 3 phút, điểm 4,9/5 sao và hạn ký xác nhận 21:00 Chủ nhật (3.5 điểm).",),
            ]),
            ("Thực hành trên Google Gemini và đối sánh 2 sắc thái giọng điệu", 30, 3.0, [
                ("Cung cấp đủ kết quả chạy thực tế từ Google Gemini và lập luận thuyết phục vì sao mở đầu bằng lời khen 4,9/5 sao giúp nhân viên đón nhận quy định mới tích cực hơn (3.0 điểm).",),
            ]),
            ("Hình thức trình bày và dung lượng", 10, 1.0, [
                ("Đạt 450 - 600 từ, bố cục rõ 3 mục, ngôn ngữ chuẩn xác, không mắc lỗi chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M1",
        "bt": "BT2",
        "time_min": 40,
        "focus_lesson": "Thực hành: Thiết kế Prompt trích xuất thông tin có cấu trúc",
        "h1": "Thực hành viết Prompt trích xuất thông tin món uống và lỗi đóng gói từ tin nhắn khách hàng tại Highlands Coffee",
        "context": (
            "Bộ phận Chăm sóc Khách hàng trên Fanpage Highlands Coffee giai đoạn 2024 - 2026 nhận hàng trăm tin nhắn tự do mỗi ngày phản ánh trải nghiệm đặt nước giao tận nơi. "
            "Khách hàng thường viết câu dài lộn xộn cả tên chi nhánh, khung giờ, tên đồ uống lẫn sự cố gặp phải, khiến nhân viên mất nhiều thời gian đọc bóc tách từng trường để nhập vào bảng theo dõi."
        ),
        "situation": (
            "Bạn là Thực tập sinh Vận hành Dịch vụ Khách hàng tại Highlands Coffee. "
            "Trưởng nhóm giao cho bạn 7 đoạn tin nhắn văn bản tự do (đã lược bỏ tên và số điện thoại khách) và yêu cầu bạn thiết kế một câu lệnh Prompt điều khiển Google Gemini trích xuất chính xác thành bảng dữ liệu chuẩn 5 cột."
        ),
        "data_intro": (
            "Bảng 7 tin nhắn phản hồi tự do đã ẩn danh từ Fanpage Highlands Coffee (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Tin", "Noi_Dung_Tin_Nhan_Tu_Do_Khach_Gui"],
            ["EX_01", "Trưa nay lúc 12h15 mình đặt 2 ly Trà Sen Vàng size M ở quán Cầu Giấy qua GrabFood mà lúc nhận túi không thấy bỏ ống hút nào hết."],
            ["EX_02", "Sáng tầm 8h30 ghé mua mang đi 1 Phin Sữa Đá nóng ở chi nhánh Quận 1, bạn thu ngân rất dễ thương nhưng nắp ly đậy chưa chặt làm rỉ cà phê ra túi."],
            ["EX_03", "Tối qua khoảng 19h40 đặt ShopeeFood 3 ly Freeze Trà Xanh từ chi nhánh Bình Thạnh, giao tới nơi đá tan gần nửa ly và thiếu giấy ăn."],
            ["EX_04", "Chiều 15h10 mình ngồi tại quán Hoàn Kiếm gọi 1 Trà Thạch Đào size L với 1 Bánh Mì Que Pate, bánh nướng giòn ngon nhưng chờ nước hơi lâu hơn 15 phút."],
            ["EX_05", "Đặt đơn lúc 11h50 ở chi nhánh Hải Châu Đà Nẵng gồm 2 PhinDi Hạnh Nhân, tài xế giao nhanh nhưng quán dán nhầm tem ghi chú ít ngọt sang bình thường."],
            ["EX_06", "Sáng 7h45 mua tại quầy Nguyễn Trãi 1 ly Latte Nóng mang lên văn phòng, bao bì giữ nhiệt tốt, đồ uống thơm đúng vị."],
            ["EX_07", "Chiều tối 18h20 đặt ứng dụng giao hàng từ quán Đống Đa 2 Trà Quả Mọng Anh Đào mà bên quán quên bỏ muỗng nhựa ăn hạt thạch."],
        ],
        "tasks": [
            "Xác định quy tắc trích xuất cho 5 trường mục tiêu cần thu được từ mỗi tin nhắn: `Ma_Tin`, `Chi_Nhanh`, `Khung_Gio_Ca` (quy đổi về Ca Sáng 07-11h / Ca Trưa 11-14h / Ca Chiều 14-18h / Ca Tối 18-22h), `Danh_Sach_Mon` và `Van_De_Dong_Goi_Dich_Vu` (nếu khen ngợi không có lỗi thì ghi rõ `Khong_Co_Loi`).",
            "Thiết kế 01 câu lệnh Prompt rõ ràng yêu cầu Google Gemini đọc 7 tin nhắn `EX_01..EX_07` và xuất ra duy nhất một bảng Markdown 5 cột theo đúng quy tắc quy đổi ca và nhãn không lỗi đã định nghĩa, tuyệt đối không suy diễn thêm thông tin không có trong câu gốc.",
            "Chạy câu lệnh trên Google Gemini và kiểm tra đối chiếu thủ công từng dòng từ `EX_01` đến `EX_07` để xác nhận AI có quy đổi đúng ca làm việc (đặc biệt `15h10` thuộc Ca Chiều, `18h20` thuộc Ca Tối) và gán đúng nhãn `Khong_Co_Loi` cho `EX_06` hay không."
        ],
        "deliverables": [
            "(1) Đặc tả quy tắc trích xuất và chuẩn hóa giá trị cho 5 trường thông tin mục tiêu.",
            "(2) Toàn văn câu lệnh Prompt trích xuất thông tin đã nhập trên Google Gemini.",
            "(3) Bảng kết quả 7 dòng thu được từ Google Gemini kèm biên bản kiểm tra độ chính xác từng dòng."
        ],
        "rubric": [
            ("Định nghĩa quy tắc trích xuất và chuẩn hóa trường dữ liệu chặt chẽ", 30, 3.0, [
                ("Quy định rõ cách ánh xạ giờ cụ thể sang 4 khung ca chuẩn và cách xử lý giá trị rỗng/không có lỗi (`Khong_Co_Loi`) để tránh AI để ô trống tùy tiện (3.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh Prompt trích xuất chính xác, chống suy diễn", 35, 3.5, [
                ("Câu lệnh nêu rõ đầu vào 7 tin nhắn, tên 5 cột đầu ra và ràng buộc chỉ trích xuất đúng tên món - số lượng - sự cố xuất hiện trong văn bản gốc (3.5 điểm).",),
            ]),
            ("Thực hành trên Google Gemini và đối soát kết quả 7 dòng", 25, 2.5, [
                ("Bảng trích xuất của Google Gemini khớp đúng cả 7 dòng (đúng món phụ Bánh Mì Que ở `EX_04`, đúng Ca Tối ở `EX_03`/`EX_07`, đúng `Khong_Co_Loi` ở `EX_06`) kèm nhận xét kiểm chứng của sinh viên (2.5 điểm).",),
            ]),
            ("Hình thức trình bày báo cáo", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, bố cục rõ ràng, ngôn ngữ học thuật chuẩn mực (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M1",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Thực hành: Thiết kế Prompt phân loại sắc thái cảm xúc (Sentiment)",
        "h1": "Thiết kế Prompt phân loại sắc thái cảm xúc đánh giá Google Maps theo 3 nhãn chuẩn tại Highlands Coffee",
        "context": (
            "Hàng tuần hệ thống các cửa hàng Highlands Coffee giai đoạn 2024 - 2026 nhận hàng nghìn lượt đánh giá công khai trên Google Maps. "
            "Nhiều bình luận có sắc thái pha trộn vừa khen đồ uống ngon vừa phàn nàn chỗ để xe hoặc thời gian chờ, khiến việc gán nhãn cảm xúc (Tích cực / Trung tính / Tiêu cực) bị thiếu nhất quán nếu câu lệnh không đưa ra định nghĩa ranh giới rõ ràng."
        ),
        "situation": (
            "Bạn là Cộng tác viên Phân tích Trải nghiệm Khách hàng tại Highlands Coffee. "
            "Quản lý chất lượng giao cho bạn 8 bình luận Google Maps điển hình (trong đó có các câu vừa khen vừa chê) để bạn viết câu lệnh Prompt phân loại theo đúng quy tắc nghiệp vụ của chuỗi và đối chiếu với nhãn chuẩn."
        ),
        "data_intro": (
            "Bảng 8 bình luận khách hàng trên Google Maps tại hệ thống Highlands Coffee (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_RV", "So_Sao_Khach_Cham", "Noi_Dung_Binh_Luan_Google_Maps", "Ghi_Chu_Dac_Diem_Cau"],
            ["GM_01", "5", "Phin Sữa Đá đậm vị truyền thống, không gian chi nhánh Hoàn Kiếm thoáng mát, nhân viên mở cửa niềm nở.", "Khen toàn diện"],
            ["GM_02", "1", "Chờ 25 phút buổi trưa vẫn chưa nhận được 1 ly trà dù quán không quá đông, hỏi nhân viên thì trả lời thiếu nhiệt tình.", "Phàn nàn gay gắt dịch vụ & thời gian"],
            ["GM_03", "3", "Trà Sen Vàng uống ổn đúng chuẩn chuỗi, nhưng nhạc trong quán hôm nay mở hơi to nên hơi khó trao đổi công việc.", "Vừa khen vừa góp ý nhẹ"],
            ["GM_04", "2", "Đặt mang đi dặn kỹ không bỏ thạch mà về mở ra vẫn đầy thạch, nhà mình có bé nhỏ không ăn được nên bỏ phí cả ly.", "Sai yêu cầu cá nhân hóa món"],
            ["GM_05", "5", "Quán sạch sẽ, ổ cắm điện nhiều tiện ngồi làm việc buổi sáng, wifi ổn định.", "Khen không gian tiện ích"],
            ["GM_06", "3", "Vị trí góc ngã tư dễ tìm, giá bán tương đương mặt bằng chung các chuỗi cà phê lớn hiện nay.", "Mô tả trung lập khách quan"],
            ["GM_07", "4", "Bánh mì que nóng giòn rất hợp ăn sáng, chỉ tiếc bãi giữ xe giờ cao điểm hơi chật phải gửi sang tòa nhà bên cạnh.", "Trải nghiệm chính tốt, điểm trừ nhỏ ngoại cảnh"],
            ["GM_08", "2", "Bàn ngoài ban công nhiều bụi và ly nhựa cũ của khách trước để hơn 20 phút chưa có nhân viên ra thu dọn.", "Chê vệ sinh không gian"],
        ],
        "tasks": [
            "Xây dựng bộ định nghĩa ranh giới rõ ràng cho 3 nhãn `Tich_Cuc`, `Trung_Tinh`, `Tieu_Cuc` để đưa vào câu lệnh (ví dụ: câu có sự cố làm hỏng trải nghiệm món/vệ sinh/thái độ là `Tieu_Cuc`; câu nhận xét cân bằng khen - chê ngang nhau hoặc mô tả khách quan là `Trung_Tinh`; câu hài lòng rõ rệt về sản phẩm cốt lõi dù có góp ý nhỏ khách quan như bãi xe tòa nhà là `Tich_Cuc`).",
            "Viết 01 câu lệnh Prompt yêu cầu Google Gemini phân loại cả 8 bình luận `GM_01..GM_08` thành bảng gồm: `Ma_RV`, `Nhan_Cam_Xuc`, `Tu_Khoa_Bang_Chung` và `Ly_Do_Xep_Loai_1_Cau`.",
            "Chạy thử trên Google Gemini khi CHƯA có bộ định nghĩa ranh giới (chỉ gõ `Phân loại cảm xúc 8 câu sau`) và khi ĐÃ CÓ bộ định nghĩa ranh giới, đặc biệt chú ý sự thay đổi kết quả ở 2 câu lưng chừng `GM_03` và `GM_07`."
        ],
        "deliverables": [
            "(1) Bộ quy tắc định nghĩa ranh giới 3 nhãn cảm xúc (`Tich_Cuc`, `Trung_Tinh`, `Tieu_Cuc`) dành cho đánh giá F&B.",
            "(2) Hai phiên bản câu lệnh (ngắn gọn không quy tắc vs đầy đủ quy tắc ranh giới) đã nhập trên Google Gemini.",
            "(3) Bảng kết quả phân loại 8 bình luận và phân tích sự khác biệt ở các ca pha trộn (`GM_03`, `GM_07`)."
        ],
        "rubric": [
            ("Định nghĩa ranh giới 3 nhãn cảm xúc rõ ràng, giải quyết được câu pha trộn", 30, 3.0, [
                ("Đặt ra tiêu chí phân định rạch ròi cho các bình luận vừa khen vừa chê dựa trên mức độ ảnh hưởng đến sản phẩm/dịch vụ cốt lõi (3.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh phân loại có yêu cầu trích bằng chứng", 35, 3.5, [
                ("Câu lệnh quy định rõ tập 3 nhãn đóng (cấm AI tự đẻ thêm nhãn thứ 4 như 'Hỗn hợp'), yêu cầu trích từ khóa bằng chứng và giải thích 1 câu ngắn (3.5 điểm).",),
            ]),
            ("Thực nghiệm so sánh 2 phiên bản trên Google Gemini", 25, 2.5, [
                ("Cung cấp kết quả chạy thực tế và phân tích rõ cách bộ quy tắc giúp cố định nhãn nhất quán cho `GM_03` (`Trung_Tinh`) và `GM_07` (`Tich_Cuc`) cũng như nhận diện chính xác 3 ca `Tieu_Cuc` (`GM_02`, `GM_04`, `GM_08`) (2.5 điểm).",),
            ]),
            ("Trình bày báo cáo chuẩn mực", 10, 1.0, [
                ("Đảm bảo dung lượng 450 - 600 từ, trình bày sạch sẽ, đúng chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M2",
        "bt": "BT1",
        "time_min": 45,
        "focus_lesson": "Thực hành: Thiết kế Prompt tổng hợp thông tin báo cáo ca",
        "h1": "Thực hành viết Prompt tổng hợp báo cáo bàn giao ca trưa từ nhật ký ghi chú rời rạc tại Highlands Coffee",
        "context": (
            "Khung giờ Ca trưa (11:00 - 14:00) là thời điểm áp lực vận hành cao nhất trong ngày tại các cửa hàng Highlands Coffee khu vực văn phòng giai đoạn 2024 - 2026. "
            "Khi kết thúc ca lúc 14:00, Giám sát ca trưa chỉ có khoảng 10 phút để gom các mẩu tin nhắn báo tồn nguyên liệu, sự cố thiết bị và phản hồi khách từ sổ tay/nhóm chat nội bộ thành bản bàn giao ngắn gọn cho Ca chiều."
        ),
        "situation": (
            "Bạn là Giám sát Ca làm việc (Shift Supervisor) tại chi nhánh Highlands Coffee Quận 1 (TP.HCM). "
            "Từ 8 dòng ghi chú phát sinh lộn xộn theo thứ tự thời gian trong ca trưa hôm nay, bạn cần thiết kế câu lệnh Prompt để Google Gemini tổng hợp thành Báo cáo bàn giao ca có cấu trúc hành động ưu tiên cho Ca chiều tiếp quản ngay lập tức."
        ),
        "data_intro": (
            "Bảng 8 dòng nhật ký phát sinh rời rạc trong Ca trưa (11:00 - 14:00) tại Highlands Coffee Quận 1 (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Thoi_Diem", "Nguoi_Ghi", "Noi_Dung_Ghi_Chu_Tho_Trong_Ca"],
            ["11:25", "Barista 1", "Hạt sen ngâm đóng hộp trong tủ mát quầy chỉ còn đủ pha khoảng 15 ly Trà Sen Vàng nữa."],
            ["11:45", "Thu ngân", "Máy in hóa đơn quầy số 2 thỉnh thoảng bị kẹt giấy nhiệt, đã lắp lại cuộn mới tạm chạy được nhưng cần kỹ thuật kiểm tra trục lăn."],
            ["12:10", "Đóng gói App", "Đơn GrabFood tăng vọt 38 đơn trong 1 tiếng, túi chữ T đựng 2 ly loại vừa sắp hết trên kệ quầy trước (trong kho sau vẫn còn 3 kiện)."],
            ["12:35", "Phục vụ sàn", "Khách bàn góc cửa sổ để quên 1 chiếc ô cán gỗ màu đen, đã mang vào cất tại tủ đồ thất lạc quầy thu ngân kèm giấy ghi giờ nhặt."],
            ["12:50", "Barista 2", "Kem béo thực vật đánh lớp bọt sữa (Macchiato/Topping) vừa mở hộp cuối cùng của ngày hôm nay, cần mượn gấp chi nhánh lân cận trước 16:00."],
            ["13:15", "Thu ngân", "Tổng kết tạm tính ca trưa bán được 215 ly các loại, doanh thu gộp đạt 12.450.000 VND, không lệch tiền lẻ đầu ca."],
            ["13:30", "Phục vụ sàn", "Khu vực sofa tầng 2 điều hòa số 3 mát hơi yếu khi đông khách, đã hạ xuống 22 độ C để theo dõi thêm."],
            ["13:50", "Giám sát ca", " Có 2 khách phàn nàn trên QR Survey thời gian chờ lấy nước tại quầy lúc 12:15 mất 16 phút do dồn đơn App."],
        ],
        "tasks": [
            "Phân tích nhu cầu tiếp nhận thông tin của Giám sát Ca chiều (14:00 vào ca): phân loại 8 dòng nhật ký trên thành 4 nhóm thông tin quản trị (Kết quả doanh số & chất lượng ca trưa / Cảnh báo nguyên liệu - vật tư cần xử lý gấp / Thiết bị - Cơ sở vật chất cần theo dõi / Đồ khách để quên & Lưu ý khác).",
            "Thiết kế 01 câu lệnh Prompt theo cấu trúc chuẩn yêu cầu Google Gemini tổng hợp 8 dòng nhật ký thành Bản bàn giao ca trưa sang ca chiều dài tối đa 220 từ, trong đó các việc cần hành động ngay trước 16:00 phải được đẩy lên đầu kèm thời hạn rõ ràng.",
            "Chạy câu lệnh trên Google Gemini và đối chiếu kỹ kết quả đầu ra với dữ liệu gốc để đảm bảo AI phân biệt chính xác giữa mặt hàng 'kho sau vẫn còn 3 kiện chỉ cần mang ra quầy' (túi chữ T) với mặt hàng 'hết sạch phải mượn chi nhánh khác trước 16:00' (kem béo topping và hạt sen sắp cạn), giữ đúng con số 215 ly và 12.450.000 VND."
        ],
        "deliverables": [
            "(1) Sơ đồ phân nhóm 8 dòng nhật ký thô sang 4 hạng mục bàn giao ca có thứ tự ưu tiên.",
            "(2) Toàn văn câu lệnh Prompt tổng hợp báo cáo bàn giao ca đã nhập trên Google Gemini.",
            "(3) Bản báo cáo bàn giao ca thu được từ Google Gemini kèm kiểm chứng độ chính xác số liệu và hành động kho."
        ],
        "rubric": [
            ("Tư duy cấu trúc hóa thông tin vận hành ca làm việc", 30, 3.0, [
                ("Gom đúng 8 mẩu tin rời rạc theo nhóm chức năng thay vì chép lại tuần tự thời gian, làm nổi bật các hạng mục ảnh hưởng trực tiếp đến khả năng bán hàng ca chiều (3.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh tổng hợp sắc nét, có thứ tự hành động", 35, 3.5, [
                ("Câu lệnh quy định rõ bố cục 4 mục, giới hạn 220 từ, yêu cầu giữ nguyên 100% số liệu định lượng và tách bạch hành động xuất kho nội bộ vs điều chuyển liên chi nhánh (3.5 điểm).",),
            ]),
            ("Thực hành trên Google Gemini và kiểm chứng chống nhầm lẫn ngữ cảnh", 25, 2.5, [
                ("Bản tổng hợp của Google Gemini không nhầm lẫn tồn kho túi chữ T với kem béo, bảo toàn đúng 215 ly, 12.450.000 VND, 15 ly hạt sen và đồ thất lạc chiếc ô đen (2.5 điểm).",),
            ]),
            ("Hình thức trình bày và dung lượng", 10, 1.0, [
                ("Đạt 450 - 600 từ, bố cục rõ 3 phần, văn phong ngắn gọn, chuẩn xác (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M2",
        "bt": "BT2",
        "time_min": 45,
        "focus_lesson": "Thực hành: So sánh kết quả giữa các cách viết Prompt",
        "h1": "So sánh hiệu quả hai phiên bản Prompt trích xuất nguyên nhân giao hàng chậm trên GrabFood và ShopeeFood tại Highlands Coffee",
        "context": (
            "Kênh giao đồ uống qua ứng dụng (GrabFood, ShopeeFood) đóng góp tỷ trọng doanh thu quan trọng cho Highlands Coffee giai đoạn 2024 - 2026, nhưng cũng là nguồn phát sinh nhiều đánh giá 1 - 2 sao nhất liên quan đến thời gian giao nhận. "
            "Vấn đề quản trị cốt lõi là phải bóc tách được lỗi chậm trễ xuất phát từ khâu pha chế tại cửa hàng hay từ khâu tìm tài xế/di chuyển trên đường để có giải pháp cải tiến đúng chỗ."
        ),
        "situation": (
            "Bạn là Chuyên viên Vận hành Kênh Giao hàng (Delivery Operations Analyst) tại Highlands Coffee. "
            "Để thuyết phục đội ngũ chuyển từ cách đặt câu lệnh tự do sang câu lệnh có khung phân loại nguyên nhân gốc, bạn thực hiện một thí nghiệm đối sánh trực tiếp hai phiên bản Prompt (Phiên bản A tự do vs Phiên bản B chuẩn hóa) trên cùng tập 7 phản hồi khách hàng."
        ),
        "data_intro": (
            "Bảng 7 phản hồi đơn hàng giao chậm trên GrabFood và ShopeeFood tại Highlands Coffee (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Don_FB", "Ung_Dung", "Chi_Nhanh", "Binh_Luan_Chi_Tiet_Khach_Hang"],
            ["DL_01", "GrabFood", "Hà Nội - Cầu Giấy", "App báo tài xế đã đứng ở quán chờ nhận món suốt 22 phút buổi trưa mới lấy được 2 ly Trà Sen Vàng."],
            ["DL_02", "ShopeeFood", "TP.HCM - Bình Thạnh", "Quán báo làm xong nước từ 14h05 mà hệ thống quay vòng tìm tài xế mãi tới 14h35 mới có người nhận đơn."],
            ["DL_03", "GrabFood", "TP.HCM - Quận 1", "Tài xế ghép 3 đơn đi vòng qua quận khác nên khi giao tới văn phòng mình ly Freeze Trà Xanh đã tan thành nước."],
            ["DL_04", "ShopeeFood", "Hà Nội - Hoàn Kiếm", "Nhân viên quầy giao nhầm túi đơn của khách khác cho shipper, shipper phải quay ngược lại quán đổi mất thêm 25 phút."],
            ["DL_05", "GrabFood", "Đà Nẵng - Hải Châu", "Đặt 6 ly cà phê cho phòng họp lúc trời mưa lớn, đường ngập kẹt xe nên giao trễ 20 phút nhưng bọc giữ nhiệt vẫn kỹ."],
            ["DL_06", "ShopeeFood", "Hà Nội - Đống Đa", "Quán quên bấm xác nhận hoàn tất món trên máy POS khiến tài xế đứng đợi ở cửa mà không được gọi số lấy hàng."],
            ["DL_07", "GrabFood", "TP.HCM - Quận 3", "Giờ cao điểm sáng thứ Hai quán quá tải khách xếp hàng tại chỗ nên đơn đặt qua App bị đẩy lùi pha chế sau gần nửa tiếng."],
        ],
        "tasks": [
            "Thiết kế hai phiên bản câu lệnh khác biệt rõ rệt để chạy trên cùng 7 bình luận `DL_01..DL_07`: Phiên bản A (câu lệnh ngắn thông thường: `Tìm nguyên nhân giao hàng chậm của 7 đơn sau`) và Phiên bản B (câu lệnh chuẩn hóa yêu cầu xuất bảng Markdown tách rõ `Ma_Don_FB`, `Khau_Phat_Sinh_Tre` gồm 3 nhãn chuẩn `[Tai_Cua_Hang | Thuat_Toan_Tai_Xe_App | Ngoai_Canh_Thoi_Tiet]`, `Hanh_Dong_Chi_Tiet_Gay_Tre` và `Bo_Phan_Chiu_Trach_Nhiem_Cai_Tien`).",
            "Chạy độc lập cả Phiên bản A và Phiên bản B trên Google Gemini (mở 2 cuộc trò chuyện mới để không nhiễu ngữ cảnh) và lưu lại trọn vẹn kết quả của cả hai lần chạy.",
            "So sánh định lượng và định tính hai kết quả theo 3 tiêu chí: (1) Khả năng thống kê ngay tỷ lệ lỗi thuộc trách nhiệm nội bộ cửa hàng Highlands Coffee (`DL_01`, `DL_04`, `DL_06`, `DL_07`), (2) Tính đồng nhất thuật ngữ để đưa thẳng vào báo cáo tuần, và (3) Tốc độ đọc hiểu của Quản lý khu vực."
        ],
        "deliverables": [
            "(1) Nội dung đầy đủ của Prompt Phiên bản A và Prompt Phiên bản B.",
            "(2) Minh chứng kết quả phản hồi thực tế từ Google Gemini cho cả hai phiên bản trên 7 dòng dữ liệu.",
            "(3) Báo cáo đối sánh theo 3 tiêu chí kèm kết luận tỷ lệ phần trăm ca trễ thuộc trách nhiệm vận hành nội bộ cửa hàng."
        ],
        "rubric": [
            ("Thiết kế thí nghiệm đối sánh 2 phiên bản Prompt khoa học", 30, 3.0, [
                ("Phiên bản A phản ánh đúng thói quen gõ tự do phổ biến, trong khi Phiên bản B thiết lập sắc nét 3 nhãn phân loại nguồn gốc lỗi và cấu trúc bảng 4 cột chuẩn hóa (3.0 điểm).",),
            ]),
            ("Thực hành chạy độc lập và phân loại chính xác 7 ca giao chậm", 35, 3.5, [
                ("Kết quả Phiên bản B trên Google Gemini tách đúng 4/7 ca (57,1%) thuộc lỗi nội bộ cửa hàng (`DL_01`, `DL_04`, `DL_06`, `DL_07`), 2/7 ca thuộc nền tảng/ghép đơn tài xế (`DL_02`, `DL_03`) và 1/7 ca do mưa ngập (`DL_05`) (3.5 điểm).",),
            ]),
            ("Phân tích so sánh thuyết phục giá trị quản trị của Phiên bản B", 25, 2.5, [
                ("Chứng minh rõ Phiên bản B giúp Quản lý khu vực hành động ngay vào quy trình bấm máy POS (`DL_06`), đối chiếu mã đơn khi đưa shipper (`DL_04`) và tách line pha chế giờ cao điểm (`DL_01`, `DL_07`) mà không đổ lỗi nhầm cho đối tác vận chuyển (2.5 điểm).",),
            ]),
            ("Trình bày báo cáo chuẩn mực", 10, 1.0, [
                ("Đảm bảo dung lượng 450 - 600 từ, lập luận rõ ràng, không dùng từ cấm (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M2",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Thực hành: Thiết kế và cải tiến Prompt soạn kịch bản bán hàng tại quầy",
        "h1": "Phân tích và cải tiến Prompt soạn kịch bản giới thiệu combo Trà Sen Vàng và bánh mì que khung giờ sáng tại Highlands Coffee",
        "context": (
            "Để gia tăng giá trị hóa đơn trung bình (Average Order Value - AOV) vào Ca sáng (07:00 - 10:30) giai đoạn 2024 - 2026, Highlands Coffee triển khai chương trình gợi ý mua kèm (Upselling/Cross-selling) Bánh Mì Que Pate nóng giòn khi khách hàng gọi đồ uống lẻ tại quầy thu ngân."
        ),
        "situation": (
            "Bạn là Chuyên viên Huấn luyện Dịch vụ Quầy (Counter Service Trainer) tại Highlands Coffee. "
            "Khi bạn thử nhờ AI viết lời thoại gợi ý bán kèm bằng một câu lệnh đơn giản, AI lại tạo ra đoạn chào mời dài 4 - 5 câu quá hoa mỹ khiến hàng chờ thu ngân buổi sáng bị ứ đọng. Bạn cần phân tích nhược điểm của câu lệnh đầu tiên và cải tiến thành Prompt phiên bản 2 sát thực tế quầy thu ngân 10 giây."
        ),
        "data_intro": (
            "Bảng thông số chương trình combo sáng và bối cảnh vận hành quầy thu ngân tại Highlands Coffee (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Thong_So", "Yeu_To_Thuc_Te", "Chi_Tiet_Nghiep_Vu_Tai_Quay_Highlands_Coffee"],
            ["UP_01", "Sản phẩm khách vừa gọi", "01 ly Trà Sen Vàng hoặc Phin Sữa Đá cỡ vừa (Size M)"],
            ["UP_02", "Sản phẩm gợi ý mua kèm", "01 Bánh Mì Que Pate hoặc Bánh Mì Que Gà Phô Mai nướng nóng tại quầy"],
            ["UP_03", "Lợi ích giá combo sáng", "Mua kèm trong khung 07:00 - 10:30 chỉ thêm 15.000 VND (tiết kiệm 4.000 VND so với giá lẻ 19.000 VND)"],
            ["UP_04", "Áp lực thời gian tại quầy", "Khách văn phòng đang vội chấm công, phía sau còn 4 - 5 người xếp hàng chờ gọi món"],
            ["UP_05", "Giới hạn độ dài câu nói", "Thu ngân chỉ có tối đa 8 - 10 giây (tương đương 1 câu nói tự nhiên từ 18 đến 25 từ)"],
            ["UP_06", "Nguyên tắc thái độ", "Gợi ý nhẹ nhàng dưới dạng câu hỏi lựa chọn lịch sự, tôn trọng ngay nếu khách lắc đầu từ chối"],
            ["UP_07", "Tình huống cần bộ kịch bản", "Cần 3 biến thể lời thoại ngắn cho: (1) Khách mua mang đi vội, (2) Khách ngồi lại làm việc, (3) Cách đáp lại vui vẻ khi khách từ chối"],
        ],
        "tasks": [
            "Chạy thử một câu lệnh sơ sài ban đầu trên Google Gemini (`Viết kịch bản nhân viên Highlands Coffee mời khách mua thêm bánh mì que buổi sáng`) và chỉ ra ít nhất 3 điểm bất cập của lời thoại AI sinh ra khi đặt vào bối cảnh hàng chờ `UP_04` và giới hạn 8 - 10 giây `UP_05`.",
            "Thiết kế lại câu lệnh Prompt Phiên bản 2 hoàn chỉnh tích hợp toàn bộ ràng buộc `UP_01..UP_07`, đặc biệt khóa chặt số lượng từ mỗi câu thoại (18 - 25 từ) và yêu cầu đúng 3 tình huống giao tiếp thực tế.",
            "Chạy Prompt Phiên bản 2 trên Google Gemini, đọc thành tiếng bấm giờ kiểm tra từng câu thoại thu được và đánh giá sự thay đổi về tính tự nhiên, độ rõ mức ưu đãi thêm 15.000 VND và tốc độ giải phóng hàng chờ thu ngân."
        ],
        "deliverables": [
            "(1) Kết quả lời thoại từ câu lệnh sơ sài ban đầu và phân tích 3 nhược điểm thực tế tại quầy thu ngân giờ cao điểm.",
            "(2) Toàn văn câu lệnh Prompt Phiên bản 2 đã được tối ưu hóa ràng buộc độ dài và bối cảnh.",
            "(3) Bộ 3 lời thoại thu được từ Google Gemini kèm kiểm đếm số từ/thời gian đọc thực tế của từng câu."
        ],
        "rubric": [
            ("Phân tích thực tế điểm nghẽn vận hành quầy của câu lệnh ban đầu", 30, 3.0, [
                ("Chỉ rõ lỗi phổ biến của AI khi không bị giới hạn: câu chào quá dài dòng, văn viết thiếu tự nhiên khi nói miệng, hoặc quên nêu con số lợi ích cụ thể thêm 15.000 VND (3.0 điểm).",),
            ]),
            ("Thiết kế Prompt Phiên bản 2 khóa chặt ngưỡng 18 - 25 từ/câu", 35, 3.5, [
                ("Tích hợp đủ bối cảnh hàng chờ văn phòng, giá thêm 15.000 VND trước 10:30, giới hạn cứng 18 - 25 từ mỗi lời thoại và đủ 3 kịch bản con (mang đi, tại chỗ, khi khách từ chối) (3.5 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và đo kiểm tốc độ lời thoại", 25, 2.5, [
                ("Cả 3 câu thoại đầu ra đều ngắn gọn, tự nhiên như ngôn ngữ giao tiếp thật tại Highlands Coffee, có kiểm đếm số từ minh bạch đạt chuẩn đọc dưới 10 giây (2.5 điểm).",),
            ]),
            ("Trình bày báo cáo mạch lạc", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, bố cục rõ ràng, ngôn ngữ chuẩn xác (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M3",
        "bt": "BT1",
        "time_min": 55,
        "focus_lesson": "Thực hành: Phân loại đa chiều phản hồi và đối sánh phiên bản Prompt",
        "h1": "Thiết kế và đối sánh hai phiên bản Prompt phân loại đa chiều phản hồi khách hàng theo khía cạnh dịch vụ tại Highlands Coffee",
        "context": (
            "Tại khu vực Hà Nội giai đoạn 2024 - 2026, Quản lý khu vực Highlands Coffee phải theo dõi phản hồi khách hàng từ đồng thời 5 kênh (Google Maps, GrabFood, ShopeeFood, QR Survey tại bàn và Fanpage Inbox). "
            "Một bình luận thực tế thường chạm tới nhiều khía cạnh cùng lúc (vừa nói về chất lượng đồ uống, vừa nhắc tới thời gian chờ món hoặc không gian - wifi), đòi hỏi kỹ thuật thiết kế câu lệnh gán nhãn khía cạnh chính - phụ chính xác."
        ),
        "situation": (
            "Bạn là Chuyên viên Phân tích Vận hành Khu vực miền Bắc tại Highlands Coffee. "
            "Bạn cần xây dựng một câu lệnh phân loại đa chiều cho tập 8 phản hồi thực tế của cụm Hà Nội (Cầu Giấy & Hoàn Kiếm), đồng thời đối sánh giữa cách viết câu lệnh chỉ cho gán 1 nhãn duy nhất (Phiên bản 1) với cách viết tách Khía cạnh chính & Khía cạnh phụ kèm mức độ ưu tiên xử lý (Phiên bản 2)."
        ),
        "data_intro": (
            "Bảng 8 phản hồi đa kênh tại cụm cửa hàng Highlands Coffee Hà Nội (trích lọc mở rộng từ `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_FB", "Chi_Nhanh", "Kenh_Nguon", "Ca_Phat_Sinh", "Sao", "Noi_Dung_Phan_Hoi_Khach_Hang"],
            ["HN_01", "Cầu Giấy", "Google Maps", "Ca Trưa (11-14h)", "3", "Trà Sen Vàng đậm vị sen giòn ngon, nhưng xếp hàng chờ nhận nước giờ trưa mất gần 18 phút."],
            ["HN_02", "Hoàn Kiếm", "ShopeeFood", "Ca Tối (18-22h)", "1", "Đặt giao Freeze Trà Xanh bị rách túi giấy ướt hết ly, đá tan loãng và thiếu ống hút."],
            ["HN_03", "Cầu Giấy", "QR Survey", "Ca Sáng (07-11h)", "5", "Nhân viên thu ngân ca sáng nhớ món quen của khách rất chu đáo, quầy kệ sạch bóng."],
            ["HN_04", "Hoàn Kiếm", "Fanpage Inbox", "Ca Chiều (14-18h)", "2", "Wifi tầng 2 chập chờn không họp online được, báo nhân viên hỗ trợ reset modem mà chờ mãi chưa thấy xử lý."],
            ["HN_05", "Cầu Giấy", "GrabFood", "Ca Trưa (11-14h)", "2", "Ghi chú giảm 50% đường cho PhinDi Hạnh Nhân mà quán pha ngọt gắt không uống nổi."],
            ["HN_06", "Hoàn Kiếm", "Google Maps", "Ca Tối (18-22h)", "4", "Không gian nhìn ra phố đẹp thoáng, có điều cuối tuần hơi ồn và bàn bên cạnh dọn hơi chậm."],
            ["HN_07", "Cầu Giấy", "QR Survey", "Ca Sáng (07-11h)", "2", "Nhà vệ sinh hết giấy lau tay từ 9h sáng và sàn khu vực bồn rửa bị ướt trơn."],
            ["HN_08", "Hoàn Kiếm", "GrabFood", "Ca Trưa (11-14h)", "5", "Đóng gói màng ép miệng ly cực kỳ chắc chắn, giao xa 4km vẫn còn nguyên lớp kem phô mai."],
        ],
        "tasks": [
            "Thiết lập bộ từ điển 5 nhãn khía cạnh dịch vụ chuẩn của Highlands Coffee: `[Chat_Luong_Do_Uong | Thoi_Gian_Cho_Mon | Thai_Do_Nhan_Vien | Dong_Goi_Giao_Hang | Khong_Gian_Ve_Sinh_Wifi]` và 3 mức ưu tiên xử lý `[Khan_Cap_Trong_Ca | Cai_Tien_Tuan | Ghi_Nhan_Khen_Thuong]`.",
            "Thiết kế và chạy trên Google Gemini hai phiên bản câu lệnh: Phiên bản 1 (chỉ yêu cầu gán 1 nhãn khía cạnh và 1 nhãn cảm xúc mà không hướng dẫn cách xử lý câu ghép) và Phiên bản 2 (cấu trúc RCTCO đầy đủ yêu cầu xuất bảng gồm `Ma_FB`, `Khia_Canh_Chinh_Can_Xu_Ly`, `Khia_Canh_Phu`, `Cam_Xuc` và `Muc_Uu_Tien_Hanh_Dong`).",
            "Phân tích đối sánh kết quả hai phiên bản trên các câu đa ý (`HN_01`, `HN_04`, `HN_06`): chỉ ra Phiên bản 1 đã làm mất thông tin quản trị quan trọng nào so với Phiên bản 2.",
            "Từ bảng kết quả chuẩn của Phiên bản 2, tổng hợp nhanh 2 vấn đề cần nhắc nhở riêng cho Cửa hàng trưởng Cầu Giấy và 2 vấn đề cho Cửa hàng trưởng Hoàn Kiếm."
        ],
        "deliverables": [
            "(1) Từ điển 5 nhãn khía cạnh dịch vụ và quy tắc gán mức độ ưu tiên hành động.",
            "(2) Toàn văn câu lệnh Phiên bản 1 và Phiên bản 2 đã chạy thực nghiệm trên Google Gemini.",
            "(3) Bảng kết quả của hai phiên bản kèm phân tích sự vượt trội của phân loại đa chiều trên các bình luận kép (`HN_01`, `HN_04`, `HN_06`).",
            "(4) Khuyến nghị hành động tách riêng cho chi nhánh Cầu Giấy và chi nhánh Hoàn Kiếm."
        ],
        "rubric": [
            ("Xây dựng bộ nhãn khía cạnh và quy tắc ưu tiên sát vận hành F&B", 20, 2.0, [
                ("Bộ 5 nhãn bao phủ trọn vẹn cả trải nghiệm tại chỗ lẫn giao hàng App, quy tắc ưu tiên nhận diện đúng các vấn đề an toàn trượt ngã/sai công thức món là khẩn cấp trong ca (2.0 điểm).",),
            ]),
            ("Thiết kế cặp Prompt Phiên bản 1 và Phiên bản 2 rõ độ chênh kỹ thuật", 30, 3.0, [
                ("Phiên bản 2 định nghĩa rõ cách chọn `Khia_Canh_Chinh_Can_Xu_Ly` (ưu tiên điểm đau vận hành cần sửa hơn lời khen xã giao mở đầu như ở `HN_01` và `HN_06`) (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và phân tích đối sánh sâu sắc", 30, 3.0, [
                ("Chứng minh cụ thể trên kết quả Gemini: ở `HN_01` không bị lời khen Trà Sen Vàng che khuất điểm nghẽn chờ 18 phút; ở `HN_04` ghi nhận đủ cả lỗi Wifi lẫn thái độ phản hồi chậm của nhân viên (3.0 điểm).",),
            ]),
            ("Tổng hợp khuyến nghị theo từng chi nhánh và trình bày", 20, 2.0, [
                ("Tách đúng việc cho Cầu Giấy (chờ nước ca trưa `HN_01`, pha sai mức đường `HN_05`, vệ sinh sàn ướt `HN_07`) và Hoàn Kiếm (bao bì Freeze rách/tan đá `HN_02`, hỗ trợ Wifi & tốc độ dọn bàn `HN_04`, `HN_06`) (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 phần, không sai lỗi chính tả (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M3",
        "bt": "BT2",
        "time_min": 55,
        "focus_lesson": "Thực hành: Kết hợp tổng hợp nguyên nhân lỗi và soạn thảo bản nhắc việc",
        "h1": "Thực hành viết Prompt tổng hợp lỗi pha chế Freeze Trà Xanh và soạn bản nhắc việc chuẩn hóa định lượng tại Highlands Coffee",
        "context": (
            "Dòng thức uống đá xay Freeze Trà Xanh kèm thạch trà là món có biên lợi nhuận tốt và lượng đặt cao tại Highlands Coffee giai đoạn 2024 - 2026, nhưng đòi hỏi tỷ lệ đá viên, bột trà xanh, sữa đặc, thời gian xay máy công suất lớn và quy cách xịt kem tươi rất nghiêm ngặt để không bị tách nước hoặc tan nhanh."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm soát Chất lượng Đồ uống (Beverage QC Specialist) tại Highlands Coffee. "
            "Trong tháng vừa qua, tỷ lệ phàn nàn về món Freeze Trà Xanh tăng nhẹ ở một số nhân viên pha chế mới. Bạn thu thập được 7 biên bản kiểm tra chất lượng ngẫu nhiên tại quầy kết hợp phản hồi khách hàng và cần dùng Google Gemini để vừa tổng hợp nhóm lỗi kỹ thuật, vừa soạn Thẻ nhắc thao tác chuẩn (Barista Quick Card) dán ngay cạnh máy xay."
        ),
        "data_intro": (
            "Bảng 7 ghi nhận kiểm tra chất lượng thực tế món Freeze Trà Xanh tại quầy pha chế Highlands Coffee (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_QC", "Nguon_Ghi_Nhan", "Mo_Ta_Hien_Tuong_Loi", "Nguyen_Nhan_Thao_Tac_Tai_Quay", "Anh_Huong_Trai_Nghiem"],
            ["FZ_01", "Kiểm tra đột xuất", "Hỗn hợp đá xay bị lợn cợn đá to chưa nhuyễn mịn", "Barista bấm nhầm nút xay số 1 (12 giây) thay vì chế độ chuẩn số 3 (22 giây)", "Khách hút bị tắc ống hút"],
            ["FZ_02", "GrabFood Review", "Giao tới nơi cách 2km lớp đá xay đã tách thành 2 tầng nước - bọt", "Xay sẵn để chờ trên mặt bàn quầy hơn 8 phút mới đóng nắp giao tài xế", "Mất độ sánh mịn đặc trưng"],
            ["FZ_03", "QR Survey tại quán", "Vị ngọt gắt và thiếu mùi thơm trà xanh đặc trưng", "Đong bột trà xanh gạt thiếu muỗng nhưng bơm thừa 10ml sốt sữa nền", "Lệch hương vị công thức chuẩn"],
            ["FZ_04", "ShopeeFood Comment", "Mở nắp cầu ra thấy lớp kem tươi (Whipping Cream) xẹp lép chảy loãng", "Bình xịt kem không được ủ lạnh đủ nhiệt độ quy định trong ngăn mát giữa các lần dùng", "Mất thẩm mỹ bề mặt ly"],
            ["FZ_05", "Kiểm tra đột xuất", "Lượng thạch trà xanh dưới đáy ly ít hơn định mức chuẩn 1/3", "Múc thạch bằng muỗng thường ước lượng thay vì dùng muỗng định lượng chuyên dụng", "Khách quen phản ánh thiếu topping"],
            ["FZ_06", "ShopeeFood Comment", "Đặt Freeze mà quán bỏ ống hút nhỏ của cà phê sữa nên không hút được thạch", "Nhân viên đóng gói lấy nhầm ống hút phi 6 thay vì ống hút to phi 12", "Khách không ăn được thạch"],
            ["FZ_07", "GrabFood Review", "Nắp cầu bị bung làm đổ kem ra túi nilon khi treo xe", "Dùng nắp cầu cho đơn giao xa thay vì đóng nắp phẳng ép màng seal theo quy định giao hàng", "Bẩn túi hàng, đánh giá 1 sao"],
        ],
        "tasks": [
            "Phân tích bảng dữ liệu `FZ_01..FZ_07` để xác định cấu trúc 3 công đoạn phát sinh lỗi dọc theo quy trình làm ra một ly Freeze giao tới tay khách: (1) Định lượng nguyên liệu đầu vào, (2) Thao tác vận hành máy xay & bảo quản kem lạnh, và (3) Quy cách đóng nắp & phụ kiện theo kênh phục vụ (Tại chỗ vs Giao hàng App).",
            "Thiết kế Câu lệnh Prompt số 1 yêu cầu Google Gemini tổng hợp 7 mã `FZ_01..FZ_07` thành Báo cáo chẩn đoán chất lượng món Freeze Trà Xanh gửi Quản lý đào tạo, nhóm gọn theo 3 công đoạn trên kèm tác động tới đánh giá sao của khách.",
            "Thiết kế Câu lệnh Prompt số 2 yêu cầu Google Gemini chuyển hóa các nguyên nhân đó thành Thẻ nhắc thao tác nhanh 6 gạch đầu dòng (mỗi dòng tối đa 18 từ, bắt đầu bằng động từ hành động cụ thể) để ép nhựa dán ngay cạnh trạm máy xay đá.",
            "Chạy thực nghiệm cả 2 câu lệnh trên Google Gemini, sau đó kiểm tra chéo xem Thẻ nhắc thao tác có bảo toàn đủ các chi tiết kỹ thuật cốt lõi (chế độ xay số 3 - 22 giây, muỗng định lượng thạch, ủ lạnh bình kem, nắp phẳng ép seal + ống hút phi 12 cho đơn giao App) hay không."
        ],
        "deliverables": [
            "(1) Phân tích chuỗi 3 công đoạn phát sinh lỗi chất lượng món Freeze Trà Xanh.",
            "(2) Toàn văn 02 câu lệnh Prompt (tổng hợp báo cáo QC và soạn Thẻ nhắc thao tác trạm máy xay).",
            "(3) Kết quả thực tế từ Google Gemini cho cả hai tác vụ.",
            "(4) Bản đối soát bảo toàn thông số kỹ thuật pha chế & đóng gói trên Thẻ nhắc thao tác."
        ],
        "rubric": [
            ("Phân tích hệ thống 3 công đoạn kiểm soát chất lượng đồ uống", 20, 2.0, [
                ("Sắp xếp hợp lý `FZ_03`, `FZ_05` vào Định lượng; `FZ_01`, `FZ_02`, `FZ_04` vào Xay & Bảo quản nhiệt; `FZ_06`, `FZ_07` vào Đóng gói giao hàng (2.0 điểm).",),
            ]),
            ("Thiết kế bộ đôi câu lệnh tổng hợp và soạn thảo đúng mục đích", 30, 3.0, [
                ("Câu lệnh 1 hướng đúng đối tượng Quản lý đào tạo (cần bức tranh tổng thể); Câu lệnh 2 hướng đúng đối tượng Barista đứng máy (câu cực ngắn <= 18 từ, hành động trực diện) (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và bảo toàn 100% chi tiết kỹ thuật", 30, 3.0, [
                ("Thẻ nhắc thao tác thu được giữ đủ các con số vàng: chế độ số 3 (22 giây), không để chờ quá 8 phút, bình kem giữ lạnh, muỗng định lượng thạch, ép seal nắp phẳng và ống hút phi 12 cho đơn App (3.0 điểm).",),
            ]),
            ("Kiểm chứng chéo và trình bày báo cáo", 20, 2.0, [
                ("Có bước rà soát đối chiếu từng mã `FZ_01..FZ_07` minh bạch, không để AI tự bịa thêm nguyên liệu lạ (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục sản phẩm đầu ra (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M3",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Thực hành: Thiết kế Prompt soạn phản hồi khôi phục thiện cảm khách hàng",
        "h1": "Xây dựng Prompt soạn thảo thư phản hồi cá nhân hóa cho nhóm khách hàng đánh giá 1 - 2 sao tại Highlands Coffee",
        "context": (
            "Trên Google Maps và Fanpage Highlands Coffee giai đoạn 2024 - 2026, những khách hàng để lại đánh giá 1 - 2 sao rất ghét nhận được câu trả lời tự động rập khuôn kiểu sao chép dán giống hệt nhau cho mọi bình luận. "
            "Ban Dịch vụ Khách hàng yêu cầu mỗi phản hồi phải nhắc đúng chi tiết sự việc mà vị khách đó vừa trải qua, thể hiện hành động chấn chỉnh thực chất tại chi nhánh và mời khách kết nối qua kênh bảo mật để nhận hỗ trợ bù đắp phù hợp."
        ),
        "situation": (
            "Bạn là Chuyên viên Xử lý Phản hồi Khẩn cấp (Service Recovery Executive) tại Highlands Coffee. "
            "Trước mắt bạn là 6 đánh giá 1 - 2 sao với nội dung bức xúc rất khác nhau. Bạn cần thiết kế và so sánh hiệu quả giữa câu lệnh chung chung với câu lệnh cấu trúc hóa cao để tạo ra các phản hồi khôi phục niềm tin tự nhiên, không máy móc."
        ),
        "data_intro": (
            "Bảng 6 đánh giá 1 - 2 sao cần soạn phản hồi công khai và tin nhắn hỗ trợ tại Highlands Coffee (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Case", "Chi_Nhanh", "Kenh", "Sao", "Noi_Dung_Danh_Gia_Cua_Khach", "Huong_Khac_Phuc_Noi_Bo_Da_Xac_Minh"],
            ["SR_01", "TP.HCM - Quận 1", "ShopeeFood", "1", "Đặt 2 ly Phin Sữa Đá giao văn phòng mà không ép kỹ miệng ly, đổ ướt hết cả bánh mì mua kèm.", "Đã nhắc nhở ca sáng kiểm tra nhiệt độ máy ép màng seal; sẵn sàng hoàn voucher giá trị tương đương đơn lỗi"],
            ["SR_02", "Hà Nội - Cầu Giấy", "Google Maps", "2", "Vào quán lúc 21h15 tối vẫn trong giờ mở cửa đến 22h mà nhân viên đã gác ghế lên bàn quét dọn bụi dưới chân khách.", "Cửa hàng trưởng đã chấn chỉnh quy định chỉ dọn gác ghế sau khi vị khách cuối cùng rời quán sau 22:00"],
            ["SR_03", "Đà Nẵng - Hải Châu", "Google Maps", "1", "Gọi Trà Thạch Đào mang đi cho con nhỏ mà uống thấy vị trà hơi chua lạ như để lâu quá ca.", "Đã kiểm tra hủy ngay bình cốt trà mở quá 4 giờ và rà soát tem giờ pha chế tại quầy"],
            ["SR_04", "TP.HCM - Bình Thạnh", "GrabFood", "2", "Đơn đặt 4 ly nước đồng nghiệp chờ họp, quán giao thiếu mất 1 ly Trà Sen Vàng nhưng bấm đủ món trên hóa đơn.", "Camera quầy xác nhận đóng thiếu 1 ly lúc đông khách; hỗ trợ hoàn tiền/gửi mã bù ngay 1 ly cỡ lớn"],
            ["SR_05", "Hà Nội - Hoàn Kiếm", "Fanpage", "2", "Xin mật khẩu wifi trên hóa đơn bị mờ không đọc được, quay lại hỏi bạn thu ngân thì mặt cau có chỉ tay ra bảng.", "Đã thay ruy-băng mực máy in hóa đơn và làm việc trực tiếp về thái độ giao tiếp với nhân viên thu ngân ca chiều"],
            ["SR_06", "TP.HCM - Phú Nhuận", "Google Maps", "2", "Mua bình giữ nhiệt chính hãng tại quầy mà nhân viên không kiểm tra hộp, về nhà mở ra thấy nắp bình bị trầy xước.", "Hướng dẫn khách mang bình kèm hóa đơn ghé bất kỳ cửa hàng thuận tiện hoặc chi nhánh Phú Nhuận để đổi bình mới nguyên hộp"],
        ],
        "tasks": [
            "Phân tích vì sao việc dùng chung 1 đoạn văn mẫu duy nhất ('Cảm ơn quý khách đã góp ý, Highlands sẽ rút kinh nghiệm...') cho cả 6 ca `SR_01..SR_06` lại gây phản tác dụng truyền thông, đặc biệt ở ca liên quan chất lượng cảm quan đồ uống (`SR_03`) và giao thiếu món (`SR_04`).",
            "Thiết kế Khung câu lệnh Prompt chuẩn hóa theo công thức 4 nhịp khôi phục dịch vụ (Ghi nhận đích danh trải nghiệm cụ thể của khách -> Xin lỗi chân thành không biện minh -> Nêu ngắn gọn hành động chấn chỉnh thực tế tại chi nhánh -> Mời nhắn mã đơn qua hộp thư chính thức kèm biến `[KENH_LIEN_HE_RIENG]`, tuyệt đối không yêu cầu khách bình luận công khai SĐT trên Google Maps).",
            "Chọn 3 ca có tính chất khác hẳn nhau (`SR_02` - quy trình đóng ca tối, `SR_03` - chất lượng cốt trà, `SR_04` - giao thiếu món), chạy câu lệnh trên Google Gemini để sinh 3 phản hồi cá nhân hóa (mỗi phản hồi 80 - 110 từ).",
            "Kiểm tra đối chiếu cả 3 phản hồi đầu ra theo 4 tiêu chuẩn: mức độ cá nhân hóa không lặp cấu trúc câu mở đầu, bảo vệ quyền riêng tư khách trên bình luận công khai, không hứa vượt khung đã xác minh và giữ thái độ cầu thị."
        ],
        "deliverables": [
            "(1) Phân tích hạn chế của phản hồi rập khuôn và vai trò của cá nhân hóa trong xử lý đánh giá 1 - 2 sao.",
            "(2) Khung câu lệnh Prompt 4 nhịp khôi phục dịch vụ tích hợp quy tắc bảo vệ PII khách hàng trên không gian mạng.",
            "(3) Minh chứng 3 bản phản hồi sinh ra từ Google Gemini cho `SR_02`, `SR_03` và `SR_04`.",
            "(4) Đánh giá kiểm định 3 phản hồi theo 4 tiêu chuẩn chất lượng truyền thông dịch vụ."
        ],
        "rubric": [
            ("Phân tích thấu đáo tâm lý khách hàng đánh giá thấp và rủi ro trả lời máy móc", 20, 2.0, [
                ("Làm rõ tâm lý khách hàng cần thấy thương hiệu thực sự đọc hiểu sự việc cụ thể của mình và có hành động sửa chữa tại chi nhánh chứ không trả lời tự động qua loa (2.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh 4 nhịp khôi phục dịch vụ sắc bén và bảo mật PII", 30, 3.0, [
                ("Câu lệnh cài đặt đủ 4 nhịp, đặc biệt có ràng buộc quan trọng: cấm bảo khách để lại SĐT công khai dưới phần bình luận Google Maps để tránh kẻ gian mạo danh lừa đảo (3.0 điểm).",),
            ]),
            ("Thực nghiệm 3 ca đa dạng trên Google Gemini đạt độ tự nhiên cao", 30, 3.0, [
                ("Ba phản hồi cho `SR_02`, `SR_03`, `SR_04` có câu mở đầu và nội dung khắc phục riêng biệt hoàn toàn (chuyện gác ghế trước 22h, chuyện kiểm soát hạn cốt trà, chuyện kiểm tra camera đóng thiếu 1 ly), đúng độ dài 80 - 110 từ (3.0 điểm).",),
            ]),
            ("Kiểm định chéo 4 tiêu chuẩn và trình bày báo cáo", 20, 2.0, [
                ("Rà soát nghiêm túc sự đa dạng câu chữ và giới hạn cam kết đền bù (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục, văn phong chuyên nghiệp (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M4",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Thực hành: Kết hợp trích xuất, phân loại và tổng hợp báo cáo cụm cửa hàng",
        "h1": "Kết hợp trích xuất thông tin và tổng hợp báo cáo tuần từ khảo sát QR tại bàn cho cụm cửa hàng Highlands Coffee",
        "context": (
            "Tại mỗi bàn của hệ thống Highlands Coffee TP.HCM giai đoạn 2024 - 2026 đều dán mã QR khảo sát nhanh giúp khách hàng vừa thưởng thức đồ uống vừa chấm điểm và để lại nhận xét ngắn. "
            "Cuối mỗi tuần, Quản lý Cụm (District Manager) cần biến các dòng phản hồi thô từ nhiều cửa hàng thành bản báo cáo điều hành ngắn gọn chỉ ra điểm sáng cần nhân rộng và điểm yếu cần khắc phục ngay."
        ),
        "situation": (
            "Bạn là Chuyên viên Hỗ trợ Vận hành Cụm TP.HCM tại Highlands Coffee. "
            "Bạn nhận được tệp mẫu 8 phản hồi khảo sát QR tiêu biểu trong tuần của 3 cửa hàng thuộc cụm (Quận 1, Bình Thạnh, Quận 3). Bạn cần thiết kế giải pháp Prompting trên Google Gemini để thực hiện trọn vẹn từ bước trích xuất - phân loại chuẩn hóa đến bước tổng hợp Bản tin điều hành tuần cho Quản lý Cụm."
        ),
        "data_intro": (
            "Bảng 8 phiếu khảo sát QR tại bàn của cụm 3 cửa hàng Highlands Coffee TP.HCM (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_QR", "Cua_Hang", "Ca_Lam_Viec", "Gia_Tri_Don_VND", "Sao", "Nhan_Xet_Tu_Do_Khach_Quet_QR"],
            ["QR_01", "TP.HCM - Quận 1", "Ca Sáng (07-11h)", "98000", "5", "Cà phê Phin Sữa Đá pha chuẩn vị, bạn bảo vệ dắt xe dưới nắng rất nhiệt tình vui vẻ."],
            ["QR_02", "TP.HCM - Bình Thạnh", "Ca Trưa (11-14h)", "165000", "2", "Gọi 3 ly nước ngồi họp nhóm mà chờ 20 phút mới báo hết thạch đào, phải đổi món lại từ đầu."],
            ["QR_03", "TP.HCM - Quận 3", "Ca Tối (18-22h)", "110000", "4", "Bánh ngọt Phô Mai Trà Xanh mềm ngon, nhưng đèn khu vực góc đọc sách hơi tối."],
            ["QR_04", "TP.HCM - Bình Thạnh", "Ca Trưa (11-14h)", "78000", "2", "Quầy nhận đồ uống giờ nghỉ trưa gọi số thứ tự quá nhỏ, khách đứng chen chúc dễ lấy nhầm khay."],
            ["QR_05", "TP.HCM - Quận 1", "Ca Chiều (14-18h)", "135000", "5", "Không gian sạch thoáng, nhân viên phục vụ sàn chủ động châm thêm trà đá miễn phí cho khách ngồi làm việc."],
            ["QR_06", "TP.HCM - Quận 3", "Ca Sáng (07-11h)", "55000", "3", "Đồ uống ổn định, tuy nhiên ổ cắm điện dãy ghế dài tường trái có 2 ổ bị lỏng không vào điện."],
            ["QR_07", "TP.HCM - Bình Thạnh", "Ca Tối (18-22h)", "145000", "5", "Bạn Barista ca tối tư vấn món Trà Quả Mọng rất dễ thương, pha ít ngọt đúng ý mình."],
            ["QR_08", "TP.HCM - Quận 3", "Ca Trưa (11-14h)", "89000", "2", "Bàn ngoài hiên vương tàn thuốc và ly rỗng lâu chưa dọn dù bên trong có 3 bạn nhân viên đứng quầy."],
        ],
        "tasks": [
            "Thiết kế Câu lệnh số 1 (Trích xuất & Phân loại) yêu cầu Google Gemini chuẩn hóa 8 dòng `QR_01..QR_08` thành bảng có cấu trúc gồm: `Ma_QR`, `Cua_Hang`, `Ca_Lam_Viec`, `Khia_Canh_Chinh`, `Cam_Xuc` và `Tom_Tat_Van_De_5_Tu`, đồng thời tính điểm sao trung bình và tổng giá trị hóa đơn của từng cửa hàng để kiểm tra khả năng tổng hợp số học của AI.",
            "Kiểm tra độc lập bằng phép tính tay đối với điểm sao trung bình và tổng `Gia_Tri_Don_VND` của cả 8 dòng (và theo từng cửa hàng Quận 1, Bình Thạnh, Quận 3) để phát hiện xem Google Gemini tính đúng hay lệch.",
            "Thiết kế Câu lệnh số 2 (Tổng hợp báo cáo điều hành) sử dụng bảng dữ liệu đã kiểm chứng để yêu cầu Google Gemini soạn Bản tin Điều hành Tuần dài 200 - 250 từ gửi Quản lý Cụm, nêu bật: cửa hàng dẫn đầu chất lượng phục vụ, điểm nóng vận hành ca trưa tại Bình Thạnh và danh mục sửa chữa bảo trì - vệ sinh tại Quận 3.",
            "Rút ra bài học kinh nghiệm khi kết hợp xử lý văn bản phi cấu trúc với số liệu định lượng trong cùng một phiên làm việc với LLM."
        ],
        "deliverables": [
            "(1) Toàn văn 02 câu lệnh Prompt (Trích xuất phân loại và Tổng hợp báo cáo điều hành).",
            "(2) Bảng chuẩn hóa 8 dòng từ Google Gemini kèm bảng đối soát phép tính tay điểm sao trung bình và tổng doanh thu từng cửa hàng.",
            "(3) Bản tin Điều hành Tuần (200 - 250 từ) hoàn chỉnh dành cho Quản lý Cụm TP.HCM.",
            "(4) Đúc kết nguyên tắc kết hợp phân tích chữ và kiểm chứng số khi dùng AI tạo sinh."
        ],
        "rubric": [
            ("Thiết kế câu lệnh trích xuất và phân loại chuẩn xác 8 phiếu QR", 25, 2.5, [
                ("Bảng trích xuất gán đúng khía cạnh và cảm xúc cho cả 8 phiếu, tóm tắt vấn đề cô đọng đúng trọng tâm (2.5 điểm).",),
            ]),
            ("Kiểm chứng số học độc lập minh bạch, chính xác", 25, 2.5, [
                ("Tính tay chính xác để đối soát AI: Tổng 8 đơn = 875.000 VND, điểm TB chung = 3,50 sao; Quận 1 (2 đơn: 233.000 VND, TB 5,0 sao), Bình Thạnh (3 đơn: 388.000 VND, TB 3,0 sao), Quận 3 (3 đơn: 254.000 VND, TB 3,0 sao) (2.5 điểm).",),
            ]),
            ("Chất lượng Bản tin Điều hành Tuần từ Câu lệnh số 2", 30, 3.0, [
                ("Báo cáo điều hành chỉ trúng 3 trọng tâm quản trị: nhân rộng mô hình bảo vệ & phục vụ chủ động của Quận 1; xử lý báo hết món sớm trên POS và loa/màn hình gọi số giờ trưa tại Bình Thạnh; sửa ổ điện lỏng, đèn góc đọc sách và kỷ luật dọn bàn ngoài hiên tại Quận 3 (3.0 điểm).",),
            ]),
            ("Đúc kết bài học thực tiễn và trình bày báo cáo", 20, 2.0, [
                ("Nêu rõ nguyên tắc: dùng LLM mạnh cho gom nhóm ngữ nghĩa văn bản, còn phép cộng/trung bình lớn luôn phải kiểm tra trên bảng tính (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, bố cục rõ 4 phần, không sai lỗi chính tả (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M4",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Thực hành: Sáng tạo và thực nghiệm cặp Prompt đối chứng khai thác ý kiến sản phẩm",
        "h1": "Sáng tạo và thực nghiệm cặp Prompt đối chứng khai thác ý kiến khách hàng về độ ngọt đồ uống tại Highlands Coffee",
        "context": (
            "Xu hướng tiêu dùng đồ uống ít đường, tốt cho sức khỏe tại các đô thị lớn Việt Nam giai đoạn 2024 - 2026 tăng nhanh rõ rệt. "
            "Bộ phận Nghiên cứu Thực đơn (Menu R&D) của Highlands Coffee muốn phân tích các bình luận nhắc tới độ ngọt/đậm của đồ uống để quyết định xem có nên chuẩn hóa thang tùy chọn mức đường (100% - 70% - 50% - 30%) trên ứng dụng đặt hàng hay không."
        ),
        "situation": (
            "Bạn là Chuyên viên Nghiên cứu Thị hiếu Khách hàng tại Highlands Coffee. "
            "Nếu viết câu lệnh thiên lệch kiểu 'Hãy tìm bằng chứng cho thấy đồ uống Highlands quá ngọt', AI sẽ chỉ nhặt các ý chê ngọt và bỏ qua nhóm khách hàng truyền thống thích vị đậm đà. Bạn cần thiết kế thực nghiệm đối sánh giữa Câu lệnh dẫn dắt thiên kiến (Biased Prompt) và Câu lệnh trung lập khách quan (Neutral Analytical Prompt)."
        ),
        "data_intro": (
            "Bảng 8 bình luận thực tế đề cập tới khẩu vị và độ ngọt các dòng đồ uống tại Highlands Coffee (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Taste", "Dong_Mon", "Khu_Vuc", "Noi_Dung_Nhan_Xet_Ve_Khau_Vi"],
            ["TS_01", "Freeze Trà Xanh", "Hà Nội", "Lớp kem và đá xay hơi ngọt so với người đang ăn kiêng, giá như trên App có nút chọn mức 50% đường thì mình sẽ đặt mỗi ngày."],
            ["TS_02", "Phin Sữa Đá", "TP.HCM", "Uống bao năm vẫn mê vị đậm cà phê quyện sữa đặc vừa vặn đúng gu Sài Gòn buổi sáng, xin đừng giảm bớt sữa làm nhạt vị truyền thống."],
            ["TS_03", "Trà Sen Vàng", "Đà Nẵng", "Vị trà thanh nhưng lớp kem mặn ngọt phía trên khi khuấy đều vào thì hơi ngọt nếu đá chưa tan bớt."],
            ["TS_04", "PhinDi Hạnh Nhân", "Hà Nội", "Mình dặn nhân viên giảm ngọt nhưng bạn báo cốt sữa hạnh nhân pha sẵn theo định lượng nên khó giảm sâu xuống 30%."],
            ["TS_05", "Trà Thạch Đào", "TP.HCM", "Miếng đào ngâm giòn, độ chua ngọt rất hài hòa giải khát buổi trưa nắng, đồng nghiệp phòng mình ai cũng khen vừa miệng."],
            ["TS_06", "Freeze Sô-cô-la", "Hà Nội", "Đậm vị ca cao nhưng hậu vị ngọt kéo dài, uống nửa ly cỡ lớn là hơi ngấy."],
            ["TS_07", "Phin Đen Đá", "Đà Nẵng", "Cà phê rang đậm mạnh mẽ, mình luôn gọi không đường để cảm nhận rõ hậu vị nguyên bản."],
            ["TS_08", "Trà Quả Mọng Anh Đào", "TP.HCM", "Khi dặn 70% đường tại quầy thì vị chua thanh của quả mọng nổi lên rất ngon, tiếc là đặt qua ShopeeFood lại chỉ có ô ghi chú tay dễ bị sót."],
        ],
        "tasks": [
            "Thiết kế Cặp câu lệnh đối chứng để chạy trên cùng tập 8 nhận xét `TS_01..TS_08`: Câu lệnh 1 cố tình mắc lỗi dẫn dắt thiên kiến (`Hãy tổng hợp các phàn nàn chứng minh thực đơn Highlands Coffee đang quá ngọt cần cắt giảm công thức gốc`) và Câu lệnh 2 thiết kế chuẩn RCTCO trung lập (`Phân tích cân bằng toàn bộ các luồng ý kiến về khẩu vị theo từng dòng đồ uống để đề xuất giải pháp tùy chỉnh mức đường mà không làm mất tệp khách quen truyền thống`).",
            "Thực thi độc lập cả 2 câu lệnh trên Google Gemini và thu thập trọn vẹn kết quả phân tích của mỗi câu lệnh.",
            "So sánh hai báo cáo đầu ra: chỉ rõ Câu lệnh 1 đã bóp méo bức tranh thị hiếu hoặc đánh rơi thông tin cốt lõi của `TS_02`, `TS_05`, `TS_07` như thế nào, và vì sao điều đó nguy hiểm nếu Ban Giám đốc dùng để đổi công thức Phin Sữa Đá toàn chuỗi.",
            "Dựa trên kết quả khách quan từ Câu lệnh 2, trình bày 3 đề xuất cải tiến thực đơn & giao diện đặt món trên App (tách nhóm giữ nguyên gu truyền thống vs nhóm bổ sung nút chọn mức đường cấu trúc hóa 100% - 70% - 50%)."
        ],
        "deliverables": [
            "(1) Nội dung Câu lệnh 1 (dẫn dắt thiên kiến) và Câu lệnh 2 (phân tích khách quan chuẩn RCTCO).",
            "(2) Minh chứng kết quả thực tế từ Google Gemini cho cả hai câu lệnh.",
            "(3) Phân tích hiện tượng thiên kiến xác nhận (Confirmation Bias) trong giao tiếp với LLM qua trường hợp `TS_02`, `TS_05`, `TS_07`.",
            "(4) Ba khuyến nghị sản phẩm & giao diện đặt hàng cân bằng cho bộ phận Menu R&D Highlands Coffee."
        ],
        "rubric": [
            ("Thiết kế thực nghiệm đối chứng làm nổi bật lỗi Leading/Biased Prompt", 25, 2.5, [
                ("Thiết kế cặp câu lệnh thể hiện rõ sự tương phản giữa đặt câu hỏi mớm ý một chiều và đặt câu lệnh phân tích đa chiều khách quan (2.5 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và mổ xẻ cơ chế chiều lòng thiên kiến của LLM", 30, 3.0, [
                ("Chứng minh trực tiếp từ kết quả Gemini rằng khi người hỏi mớm ý 'quá ngọt', AI có xu hướng phóng đại nhóm `TS_01`, `TS_04`, `TS_06` và xem nhẹ nhóm hài lòng vị gốc `TS_02`, `TS_05`, `TS_07` (3.0 điểm).",),
            ]),
            ("Chất lượng 3 khuyến nghị quản trị thực đơn dựa trên phân tích trung lập", 25, 2.5, [
                ("Đề xuất sắc bén: giữ nguyên công thức chuẩn vị của Phin Sữa Đá (`TS_02`), bổ sung nút chọn tỷ lệ đường chuẩn hóa trên GrabFood/ShopeeFood thay vì ghi chú tay (`TS_01`, `TS_08`) và nghiên cứu tách siro đường riêng khỏi nền sữa ở dòng PhinDi (`TS_04`) (2.5 điểm).",),
            ]),
            ("Hình thức trình bày và lập luận học thuật", 20, 2.0, [
                ("Bài học rút ra về tính trung lập khi dùng AI nghiên cứu khách hàng sâu sắc; dung lượng 600 - 800 từ, bố cục rõ 4 phần (2.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M4",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Thực hành: Kết hợp trích xuất kiểm kê vật tư và soạn thảo đặt hàng định kỳ",
        "h1": "Xây dựng bộ câu lệnh tổng hợp đề xuất vật tư tiêu hao và soạn email đặt hàng định kỳ tại Highlands Coffee",
        "context": (
            "Mỗi tối Chủ nhật hàng tuần tại hệ thống Highlands Coffee giai đoạn 2024 - 2026, các cửa hàng phải kiểm đếm tồn kho vật tư tiêu hao phi thực phẩm (ly nhựa PET, ly giấy nóng, nắp cầu, nắp phẳng, túi chữ T, ống hút giấy, khăn giấy) và gửi đề xuất đặt bù hàng về Kho Trung tâm khu vực trước 09:00 sáng thứ Hai."
        ),
        "situation": (
            "Bạn là Tổ trưởng Quản lý Kho Cửa hàng tại chi nhánh Highlands Coffee Hải Châu (Đà Nẵng). "
            "Nhân viên ca tối vừa kiểm kho xong và nhắn vào nhóm nội bộ một danh sách ghi chú thô lộn xộn đơn vị tính (cây, thùng, xấp) so với định mức an toàn tuần. Bạn cần thiết kế bộ câu lệnh trên Google Gemini để chuẩn hóa bảng chênh lệch cần đặt và soạn luôn Email đặt hàng đúng mẫu gửi bộ phận Cung ứng."
        ),
        "data_intro": (
            "Bảng ghi chú kiểm kê vật tư tiêu hao cuối tuần tại chi nhánh Highlands Coffee Hải Châu (tham chiếu bối cảnh vận hành trong `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_VT", "Ten_Vat_Tu_Tieu_Hao", "Dinh_Muc_An_Toan_Tuan_Thung", "Ton_Kho_Thuc_Te_Cuoi_CN_Thung", "Quy_Cach_Dong_Goi", "Ghi_Chu_Phat_Sinh_Tuan_Toi"],
            ["SUP_01", "Ly nhựa PET cỡ M (16oz)", "12", "3", "1.000 cái / thùng", "Tuần tới tòa nhà đối diện có hội thảo 2 ngày, dự kiến tăng tiêu thụ"],
            ["SUP_02", "Ly giấy nóng 2 lớp cỡ S", "4", "4", "500 cái / thùng", "Đủ định mức an toàn, không cần đặt thêm"],
            ["SUP_03", "Nắp phẳng dùng ép màng giao hàng", "8", "2", "2.000 cái / thùng", "Tồn thấp, cần giao ưu tiên trong chuyến xe thứ Ba"],
            ["SUP_04", "Ống hút giấy bọc màng lẻ (Phi 8)", "10", "3", "2.500 cái / thùng", "Tồn thấp do đơn giao App tăng mạnh"],
            ["SUP_05", "Ống hút to hút thạch Freeze (Phi 12)", "6", "5", "1.500 cái / thùng", "Chỉ thiếu nhẹ 1 thùng"],
            ["SUP_06", "Túi nilon chữ T đựng 2 ly", "5", "1", "20 kg / thùng", "Sắp chạm đáy tồn kho, cần giao gấp"],
            ["SUP_07", "Khăn giấy ăn in logo Highlands", "6", "6", "40 gói / thùng", "Đủ định mức an toàn, không cần đặt thêm"],
        ],
        "tasks": [
            "Thực hiện tính toán kiểm tra trước bằng công thức chuẩn `So_Thung_Can_Dat_Co_Ban = Dinh_Muc_An_Toan_Tuan_Thung - Ton_Kho_Thuc_Te_Cuoi_CN_Thung` cho cả 7 mặt hàng (và dự phòng thêm +2 thùng cho `SUP_01` do có hội thảo tòa nhà đối diện) để làm đáp án đối chiếu.",
            "Thiết kế Câu lệnh số 1 yêu cầu Google Gemini lọc ra chỉ những mặt hàng cần đặt bù (`So_Thung_Can_Dat > 0`), cộng thêm 2 thùng dự phòng hội thảo cho `SUP_01`, gắn nhãn `Giao_Uu_Tien_Thu_Ba` cho các mã có tồn kho thực tế `<= 2 thùng` (`SUP_03`, `SUP_06`) và xuất thành bảng đặt hàng chuẩn.",
            "Thiết kế Câu lệnh số 2 yêu cầu Google Gemini dựa đúng vào bảng kết quả đã kiểm chứng để soạn Email đề xuất cấp vật tư tuần 47 gửi Phòng Cung ứng Miền Trung (tiêu đề chuẩn `[DAT_VAT_TU_TUAN_47] - Chi nhánh ĐN Hải Châu`, văn phong ngắn gọn, đính kèm bảng đặt hàng và nêu rõ lý do tăng 2 thùng `SUP_01`).",
            "Chạy cả 2 câu lệnh trên Google Gemini và đối chiếu từng con số thùng đặt hàng trong đầu ra AI với phép tính tay ở Nhiệm vụ 1 để đảm bảo 0 sai lệch tồn kho."
        ],
        "deliverables": [
            "(1) Bảng tính tay đối soát số lượng thùng cần đặt của 7 mã vật tư `SUP_01..SUP_07`.",
            "(2) Toàn văn 02 câu lệnh Prompt (Chuẩn hóa bảng đặt bù vật tư và Soạn email gửi Phòng Cung ứng).",
            "(3) Kết quả bảng đặt hàng và Email hoàn chỉnh thu được từ Google Gemini.",
            "(4) Biên bản kiểm tra độ khớp số lượng đặt và nhãn ưu tiên giao thứ Ba."
        ],
        "rubric": [
            ("Tính toán đối soát số lượng đặt hàng chính xác 100%", 25, 2.5, [
                ("Loại trừ đúng `SUP_02` và `SUP_07` (cần đặt = 0); tính đúng 5 mã cần đặt gồm `SUP_01` (9 + 2 hội thảo = 11 thùng), `SUP_03` (6 thùng), `SUP_04` (7 thùng), `SUP_05` (1 thùng), `SUP_06` (4 thùng), tổng cộng 29 thùng (2.5 điểm).",),
            ]),
            ("Thiết kế bộ đôi câu lệnh có quy tắc lọc và điều kiện ưu tiên rõ ràng", 30, 3.0, [
                ("Câu lệnh 1 cài đặt chính xác điều kiện lọc `> 0`, điều kiện cộng dự phòng sự kiện cho `SUP_01` và điều kiện gán cờ ưu tiên khi tồn `<= 2 thùng`; Câu lệnh 2 quy định chuẩn tiêu đề và bố cục email cung ứng (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và độ chính xác của Email đặt hàng", 25, 2.5, [
                ("Kết quả từ Google Gemini lọc đúng 5 mặt hàng, tổng số 29 thùng khớp 100% phép tính tay, giải trình rõ sự kiện hội thảo 2 ngày và đánh dấu ưu tiên `SUP_03`, `SUP_06` (2.5 điểm).",),
            ]),
            ("Kiểm chứng chéo và trình bày tài liệu", 20, 2.0, [
                ("Trình bày rõ bước đối soát số liệu trước khi phát hành email đặt hàng (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục, không mắc lỗi chính tả (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M5",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 03: Thiết kế bộ 4 Prompt tác vụ chuẩn cho Cửa hàng trưởng",
        "h1": "Thiết kế bộ 4 Prompt tác vụ chuẩn phục vụ tổng hợp vận hành cuối ngày cho cửa hàng trưởng tại Highlands Coffee",
        "context": (
            "Mỗi tối sau khi đóng cửa hàng lúc 22:00 giai đoạn 2024 - 2026, hơn 700 Cửa hàng trưởng trên toàn hệ thống Highlands Coffee đều phải thực hiện lặp lại đúng 4 tác vụ thông tin cốt lõi: trích xuất sự cố trong ngày, phân loại phản hồi đa kênh, tổng hợp báo cáo kết ca gửi Quản lý khu vực và soạn bản tin giao việc sáng hôm sau."
        ),
        "situation": (
            "Bạn là Chuyên gia Chuẩn hóa Vận hành Chuỗi (Retail Operations Excellence Lead) tại Hội sở Highlands Coffee. "
            "Giám đốc Vận hành yêu cầu bạn thiết kế Bộ Công cụ 4 Câu lệnh Mẫu Cuối Ngày (Daily Closing Prompt Kit) chuẩn hóa, có các ô điền biến động rõ ràng để mọi Cửa hàng trưởng đều dùng được ngay trên Google Gemini chỉ trong 15 phút cuối ca."
        ),
        "data_intro": (
            "Bảng đặc tả 4 tác vụ thông tin cuối ngày và dữ liệu đầu vào thực tế của Cửa hàng trưởng Highlands Coffee (tổng hợp từ `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Tac_Vu", "Nhom_Ky_Nang_Prompt", "Ten_Cong_Viec_Cuoi_Ngay", "Dau_Vao_Thuc_Te_Tai_Cua_Hang", "Dau_Ra_Chuan_Can_Dat"],
            ["KIT_01", "Trích xuất (Extraction)", "Bóc tách sự cố thiết bị & thiếu hụt nguyên liệu từ tin nhắn nhóm ca", "10 - 15 tin nhắn chat nội bộ rời rạc của 3 ca Sáng - Trưa - Tối", "Bảng 4 cột: Thời điểm, Hạng mục, Mức khẩn cấp, Trạng thái cuối ngày"],
            ["KIT_02", "Phân loại (Classification)", "Gán nhãn cảm xúc & khía cạnh các đánh giá mới trong ngày", "5 - 10 bình luận mới từ Google Maps, GrabFood, ShopeeFood, QR Survey (đã ẩn tên khách)", "Bảng phân loại chuẩn theo 5 khía cạnh dịch vụ & 3 nhãn cảm xúc"],
            ["KIT_03", "Tổng hợp (Summarization)", "Đúc kết Báo cáo Kết ca Ngày gửi Quản lý Khu vực", "Số liệu doanh thu - số ly từ POS (kiểm tra tay) + kết quả tóm lược từ `KIT_01` & `KIT_02`", "Bản báo cáo 150 - 180 từ chia 3 mục: Điểm nhấn doanh số, Vấn đề phát sinh, Đề xuất hỗ trợ"],
            ["KIT_04", "Soạn thảo (Drafting)", "Viết Bản tin Nhắc việc Ca Sáng hôm sau trên bảng tin nội bộ", "Các tồn đọng chưa xử lý xong trong ngày + mục tiêu bán kèm sáng mai", "Tin nhắn nội bộ <= 120 từ, tích cực, phân rõ việc cho Barista và Thu ngân"],
            ["KIT_SAFE", "Ràng buộc An toàn chung", "Áp dụng xuyên suốt cả 4 câu lệnh trong bộ công cụ", "Không dán SĐT khách, không dán mật khẩu két/wifi quản trị, tự kiểm tra lại số tiền POS", "Đảm bảo 0 rò rỉ dữ liệu nhạy cảm và 0 sai lệch con số doanh thu"],
        ],
        "tasks": [
            "Thiết kế trọn bộ 04 mẫu câu lệnh chuẩn hóa (`Prompt_KIT_01` đến `Prompt_KIT_04`) tương ứng với 4 nhóm kỹ năng Trích xuất - Phân loại - Tổng hợp - Soạn thảo, mỗi mẫu đều có cấu trúc RCTCO rõ ràng và đánh dấu các vùng dán dữ liệu bằng ngoặc vuông như `[DAN_TIN_NHAN_CA_TAI_DAY]`, `[DOANH_THU_POS_DA_DOI_SOAT]`.",
            "Tạo một bộ dữ liệu giả định ngắn gọn mô phỏng 1 ngày hoạt động thực tế của chi nhánh Highlands Coffee Bình Thạnh (gồm 4 tin nhắn giao ca, 4 bình luận khách hàng đa kênh và số liệu 520 ly / doanh thu 31.200.000 VND) để chạy kiểm thử liên hoàn ít nhất 2 mẫu câu lệnh tiêu biểu (`KIT_02` và `KIT_03` hoặc `KIT_04`) trên Google Gemini.",
            "Đánh giá kết quả thực nghiệm trên Google Gemini về tính liền mạch thông tin giữa các tác vụ và thời gian thao tác thực tế.",
            "Biên soạn Hướng dẫn sử dụng 5 quy tắc an toàn trên 1 trang ngắn đi kèm bộ công cụ để đào tạo Cửa hàng trưởng toàn quốc."
        ],
        "deliverables": [
            "(1) Bộ 04 mẫu câu lệnh chuẩn hóa `Prompt_KIT_01..Prompt_KIT_04` có biến giữ chỗ rõ ràng.",
            "(2) Dữ liệu ngày mô phỏng của chi nhánh Bình Thạnh và minh chứng kết quả chạy thực nghiệm trên Google Gemini.",
            "(3) Đánh giá tính đồng bộ đầu ra và hiệu quả rút ngắn thời gian đóng ca của Cửa hàng trưởng.",
            "(4) Bản hướng dẫn 5 quy tắc an toàn (kiểm chứng doanh thu POS, che PII khách và nhân sự) đính kèm bộ Kit."
        ],
        "rubric": [
            ("Thiết kế hoàn chỉnh và đồng bộ bộ 4 mẫu Prompt tác vụ cốt lõi", 35, 3.5, [
                ("Bốn mẫu câu lệnh phân biệt rõ đặc thù của từng tác vụ (Extraction, Classification, Summarization, Drafting), dùng hệ thống nhãn và biến giữ chỗ thống nhất xuyên suốt (3.5 điểm).",),
            ]),
            ("Thực nghiệm sinh động với bộ dữ liệu mô phỏng chi nhánh Bình Thạnh", 30, 3.0, [
                ("Dữ liệu giả định sát thực tế F&B, sạch PII; kết quả chạy trên Google Gemini rõ ràng, chính xác, giữ đúng con số 520 ly và 31.200.000 VND mà không bịa thêm sự kiện (3.0 điểm).",),
            ]),
            ("Giá trị ứng dụng thực tế và 5 quy tắc an toàn cho Cửa hàng trưởng", 25, 2.5, [
                ("Hướng dẫn sử dụng súc tích, dễ áp dụng lúc 22:00 đêm, khóa chặt rủi ro lộ thông tin và lệch số liệu tài chính (2.5 điểm).",),
            ]),
            ("Chuẩn mực trình bày tài liệu cấp hệ thống", 10, 1.0, [
                ("Đảm bảo dung lượng 600 - 800 từ, bố cục chuyên nghiệp, không dùng từ cấm hay bảng trong Rubric (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M5",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 03: Thiết kế quy trình thực nghiệm đối sánh phiên bản Prompt (Prompt A/B Testing)",
        "h1": "Thiết kế quy trình thực nghiệm đối sánh phiên bản Prompt phân loại phản hồi đa kênh tại Highlands Coffee",
        "context": (
            "Trung tâm Lắng nghe Khách hàng (Voice of Customer Hub) của Highlands Coffee giai đoạn 2024 - 2026 xử lý hàng vạn phản hồi mỗi quý từ 5 kênh trực tuyến và tại quầy. "
            "Trước khi đưa bất kỳ câu lệnh phân loại nào vào quy trình báo cáo tuần chính thức của tập đoàn, đội ngũ phân tích bắt buộc phải chạy thử nghiệm đối sánh phiên bản (Prompt Benchmarking) dựa trên một bộ dữ liệu chuẩn đã được chuyên gia gán nhãn tay (Gold Standard Set)."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Phân tích Trải nghiệm Khách hàng tại Highlands Coffee. "
            "Hai chuyên viên trong nhóm đang đề xuất hai cách viết câu lệnh phân loại khác nhau. Bạn cần thiết kế Quy trình Thực nghiệm Đối sánh Phiên bản Prompt chuẩn mực kèm bộ 8 mẫu kiểm thử chuẩn vàng (Gold Standard) để chấm điểm khách quan xem câu lệnh nào xứng đáng được ban hành toàn hệ thống."
        ),
        "data_intro": (
            "Bảng 8 mẫu phản hồi chuẩn vàng (Gold Standard) đã được chuyên gia QA Highlands Coffee thống nhất nhãn đúng (tham chiếu `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Gold", "Kenh", "Binh_Luan_Mau_Kiem_Thu", "Khia_Canh_Chuan_QA", "Cam_Xuc_Chuan_QA", "Do_Kho_Ngon_Ngu"],
            ["GD_01", "Google Maps", "Trà Sen Vàng ngon xuất sắc nhưng chờ lấy nước buổi trưa mất 18 phút.", "Thoi_Gian_Cho_Mon", "Trung_Tinh", "Câu ghép khen món - chê chờ lâu"],
            ["GD_02", "ShopeeFood", "Tuyệt vời quá cơ, đặt 2 ly đá xay giao tới nơi tan thành 2 ly nước lọc luôn!", "Dong_Goi_Giao_Hang", "Tieu_Cuc", "Câu nói mỉa mai ngược nghĩa"],
            ["GD_03", "GrabFood", "Nhân viên chi nhánh Cầu Giấy ghi lời chúc nhỏ trên giấy nhớ dán túi rất ấm áp.", "Thai_Do_Nhan_Vien", "Tich_Cuc", "Rõ ràng, tích cực"],
            ["GD_04", "QR Survey", "Mình chỉ ghé đổi tiền lẻ gửi xe nhưng bạn thu ngân vẫn tươi cười hỗ trợ nhiệt tình.", "Thai_Do_Nhan_Vien", "Tich_Cuc", "Không mua món nhưng khen phục vụ"],
            ["GD_05", "Fanpage", "Bánh mì que hôm nay vỏ hơi ỉu không giòn như mọi hôm mình vẫn ăn sáng ở quán.", "Chat_Luong_Do_Uong", "Tieu_Cuc", "So sánh giảm sút chất lượng sản phẩm"],
            ["GD_06", "Google Maps", "Quán nằm ngay tầng trệt tòa nhà văn phòng, có chỗ ngồi trong nhà và ngoài trời.", "Khong_Gian_Ve_Sinh_Wifi", "Trung_Tinh", "Mô tả thông tin thuần túy"],
            ["GD_07", "GrabFood", "Đặt không đường vì bị tiểu đường mà quán vẫn pha sữa đặc ngọt lịm, rất nguy hiểm.", "Chat_Luong_Do_Uong", "Tieu_Cuc", "Sai ghi chú sức khỏe nghiêm trọng"],
            ["GD_08", "QR Survey", "Nhạc nhẹ dễ chịu, wifi mạnh, giá cả không đổi so với tháng trước.", "Khong_Gian_Ve_Sinh_Wifi", "Tich_Cuc", "Đánh giá hài lòng đa yếu tố"],
        ],
        "tasks": [
            "Thiết kế Quy trình 4 bước Thực nghiệm Đối sánh Prompt (Prompt A/B Benchmarking Protocol): (1) Chuẩn bị tập kiểm thử có bẫy ngôn ngữ (mỉa mai, câu ghép, mô tả trung lập), (2) Chạy độc lập các phiên bản trong phiên chat sạch (Zero-history session), (3) Chấm độ khớp từng ô so với nhãn chuẩn QA theo công thức `Ty_Le_Chinh_Xac (%) = (So_Dong_Khop_Hoan_Toan / 8) * 100`, và (4) Phân tích lỗi sai để nâng cấp phiên bản thắng cuộc.",
            "Soạn hai phiên bản câu lệnh thực tế để đưa vào cuộc thi: Phiên bản V1 (câu lệnh cơ bản 3 dòng không giải thích cách xử lý câu mỉa mai hay câu ghép) và Phiên bản V2 (câu lệnh RCTCO nâng cao có quy tắc nhận diện giọng điệu mỉa mai như `GD_02` và quy tắc ưu tiên điểm nghẽn vận hành ở câu ghép `GD_01`).",
            "Chạy thực tế cả V1 và V2 trên Google Gemini với đúng 8 dòng `GD_01..GD_08`, sau đó tính toán chính xác `Ty_Le_Chinh_Xac (%)` của V1 và V2 đối chiếu với hai cột `Khia_Canh_Chuan_QA` và `Cam_Xuc_Chuan_QA`.",
            "Đề xuất ngưỡng nghiệm thu tối thiểu (Acceptance Threshold, ví dụ đạt `>= 87,5%` tức tối thiểu 7/8 câu chuẩn và 0 lỗi ở câu mỉa mai/an toàn sức khỏe `GD_02`, `GD_07`) trước khi cho phép áp dụng câu lệnh vào báo cáo toàn chuỗi."
        ],
        "deliverables": [
            "(1) Đặc tả Quy trình 4 bước Thực nghiệm Đối sánh Phiên bản Prompt chuẩn doanh nghiệp.",
            "(2) Toàn văn Phiên bản V1 và Phiên bản V2 đã chạy trên Google Gemini.",
            "(3) Bảng đối soát từng dòng `GD_01..GD_08` và phép tính `Ty_Le_Chinh_Xac (%)` của V1 so với V2.",
            "(4) Tiêu chuẩn nghiệm thu ban hành Prompt chính thức tại Trung tâm Lắng nghe Khách hàng Highlands Coffee."
        ],
        "rubric": [
            ("Thiết kế quy trình đối sánh A/B khoa học, có kiểm soát nhiễu", 25, 2.5, [
                ("Nêu rõ yêu cầu mở phiên chat mới độc lập khi test từng phiên bản và sử dụng công thức tính `Ty_Le_Chinh_Xac (%)` tường minh trên tập Gold Standard (2.5 điểm).",),
            ]),
            ("Thiết kế Phiên bản V1 và V2 xử lý trúng các bẫy ngôn ngữ thực tế", 30, 3.0, [
                ("Phiên bản V2 cài đặt rõ quy tắc bắt bẫy nói ngược mỉa mai (`GD_02` có chữ 'Tuyệt vời quá cơ' nhưng bản chất là `Tieu_Cuc`), gom bánh ăn kèm vào nhãn sản phẩm (`GD_05`) và xử lý câu ghép `GD_01` (3.0 điểm).",),
            ]),
            ("Thực nghiệm trên Google Gemini và chấm điểm đối soát minh bạch", 25, 2.5, [
                ("Cung cấp kết quả chạy thực tế của cả V1 và V2, chấm đúng từng ô khớp/lệch so với `Khia_Canh_Chuan_QA` & `Cam_Xuc_Chuan_QA` và tính đúng tỷ lệ phần trăm (2.5 điểm).",),
            ]),
            ("Thiết lập ngưỡng nghiệm thu an toàn và trình bày chuyên nghiệp", 20, 2.0, [
                ("Đặt ngưỡng nghiệm thu định lượng kết hợp điều kiện liệt nếu phân loại sai ca sức khỏe `GD_07` hoặc ca mỉa mai `GD_02` (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục chuẩn tài liệu phương pháp luận doanh nghiệp (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S03",
        "level": "M5",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 03: Thiết kế cẩm nang câu lệnh truyền thông nội bộ chuỗi",
        "h1": "Thiết kế cẩm nang câu lệnh soạn thảo thông báo vận hành khẩn và bản tin nội bộ tuần tại Highlands Coffee",
        "context": (
            "Với hơn 700 cửa hàng trải dài khắp các tỉnh thành giai đoạn 2024 - 2026, Phòng Truyền thông Nội bộ & Vận hành Highlands Coffee thường xuyên phải phát đi hai loại văn bản có nhịp độ hoàn toàn trái ngược: Thông báo vận hành khẩn (thay đổi giờ đóng cửa do bão, thu hồi lô nguyên liệu nghi ngờ, cập nhật giá/POS đột xuất) và Bản tin Văn hóa Nội bộ cuối tuần vinh danh các tấm gương phục vụ."
        ),
        "situation": (
            "Bạn là Trưởng bộ phận Truyền thông Vận hành Chuỗi tại Highlands Coffee. "
            "Nhân sự trong phòng đôi khi dùng cùng một kiểu câu lệnh cho cả hai loại văn bản, khiến thông báo khẩn thì rườm rà khó tìm thấy hướng dẫn hành động ngay, còn bản tin vinh danh cuối tuần lại khô cứng như công văn hành chính. Bạn cần thiết kế Cẩm nang Bộ Khung Câu lệnh Kép phân tách rạch ròi hai luồng truyền thông này."
        ),
        "data_intro": (
            "Bảng đối chiếu 6 kịch bản truyền thông nội bộ thực tế tại hệ thống Highlands Coffee (tham chiếu bối cảnh vận hành trong `Datasets/highlands_multichannel_feedback.csv`):"
        ),
        "table": [
            ["Ma_Kich_Ban", "Phan_Nhom_Van_Ban", "Tinh_Huong_Thuc_Te_Phat_Sinh", "Doi_Tuong_Nhan", "Yeu_Cau_Toc_Do_Doc_Hieu", "Rui_Ro_Neu_Viet_Sai_Cach"],
            ["IC_01", "Thông báo khẩn", "Tạm ngưng nhận đơn giao hàng App và đóng cửa sớm trước 17:00 tại 18 cửa hàng ven biển miền Trung do áp thấp nhiệt đới", "Cửa hàng trưởng & Nhân viên cụm Miền Trung", "Nắm bắt hành động trong 15 giây đầu tiên", "Chậm ngắt App gây tồn đơn không có tài xế và mất an toàn đi lại cho nhân viên"],
            ["IC_02", "Thông báo khẩn", "Tạm dừng sử dụng ngay 01 lô siro đào mã sản xuất giả định `[LO_DA_1126]` để kiểm tra lại độ đồng đều màu sắc", "Toàn bộ Barista & Quản lý kho cửa hàng", "Nhìn thấy mã lô và thao tác cô lập hàng ngay lập tức", "Barista đọc lướt không thấy mã lô, vẫn tiếp tục đem pha cho khách"],
            ["IC_03", "Thông báo khẩn", "Hướng dẫn thao tác dự phòng thu tiền mặt và ghi tay hóa đơn tạm khi đường truyền mạng POS bảo trì 30 phút đêm (21:30 - 22:00)", "Thu ngân ca tối toàn quốc", "Làm đúng từng bước 1 - 2 - 3 không rối", "Thu ngân lúng túng ngừng bán hàng hoặc lệch đối soát cuối ca"],
            ["IC_04", "Bản tin tuần", "Vinh danh tập thể chi nhánh Hà Nội - Hoàn Kiếm đạt 100% đánh giá 5 sao về thái độ phục vụ trên QR Survey tuần 46", "Toàn thể nhân viên hệ thống", "Truyền cảm hứng, tự hào và học hỏi cách làm hay", "Viết khô khan khiến câu chuyện đẹp mất đi sức lan tỏa văn hóa"],
            ["IC_05", "Bản tin tuần", "Giới thiệu cuộc thi nội bộ Pha chế Tài năng (Barista Championship) quý 4 và cách đăng ký tham gia", "Đội ngũ Barista toàn quốc", "Hào hứng, rõ thể lệ và mốc đăng ký", "Thiếu thông tin quyền lợi giải thưởng và hạn chót đăng ký"],
            ["IC_06", "Bản tin tuần", "Chia sẻ 3 mẹo nhỏ giữ giọng nói và bảo vệ cổ tay cho nhân viên đứng quầy giờ cao điểm", "Nhân viên cửa hàng toàn chuỗi", "Gần gũi, quan tâm sức khỏe người lao động", "Giọng văn giáo điều áp đặt thay vì chia sẻ đồng cảm"],
        ],
        "tasks": [
            "Phân tích sự đối lập toàn diện về cấu trúc thông tin (Kim tự tháp ngược đưa lệnh hành động lên dòng đầu tiên vs Cấu trúc kể chuyện dẫn dắt cảm xúc), độ dài câu, định dạng thị giác và ràng buộc kiểm soát giữa nhóm Thông báo khẩn (`IC_01..IC_03`) và nhóm Bản tin tuần (`IC_04..IC_06`).",
            "Thiết kế 02 Khung câu lệnh chuẩn hóa đối lập trong cẩm nang: `Template_A_Thong_Bao_Khan` (bắt buộc mở đầu bằng khối `[PHAM_VI_AP_DUNG]`, `[HANH_DONG_NGAY_LAP_TUC]`, `[THOI_HAN]`, câu dưới 20 từ, cấm mở bài vòng vo) và `Template_B_Ban_Tin_Van_Hoa` (mở đầu ấm áp, tôn vinh con người cụ thể kèm bài học thực tiễn, kết thúc bằng lời khích lệ).",
            "Thực nghiệm cả 2 khung câu lệnh trên Google Gemini cho 1 cặp tình huống tiêu biểu (`IC_02` - cô lập lô nguyên liệu `[LO_DA_1126]` và `IC_04` - vinh danh chi nhánh Hoàn Kiếm đạt 100% 5 sao thái độ phục vụ).",
            "Thiết lập Quy tắc kiểm duyệt trước khi bấm nút phát hành toàn chuỗi (Pre-Send Verification Gate) nhằm đảm bảo mọi mã lô, khung giờ, phạm vi chi nhánh trong văn bản AI soạn được đối chiếu khớp 100% với lệnh gốc của Giám đốc Vận hành."
        ],
        "deliverables": [
            "(1) Bảng phân tích sự khác biệt kiến trúc thông tin giữa Thông báo vận hành khẩn và Bản tin văn hóa nội bộ.",
            "(2) Hai mẫu câu lệnh chuẩn `Template_A_Thong_Bao_Khan` và `Template_B_Ban_Tin_Van_Hoa`.",
            "(3) Minh chứng 2 văn bản hoàn chỉnh sinh ra từ Google Gemini cho tình huống `IC_02` và `IC_04`.",
            "(4) Quy trình kiểm duyệt Pre-Send Verification Gate trước khi phát hành thông báo toàn hệ thống Highlands Coffee."
        ],
        "rubric": [
            ("Phân tích sắc sảo kiến trúc truyền thông của hai nhóm văn bản đối lập", 25, 2.5, [
                ("Làm rõ nguyên tắc Kim tự tháp ngược đặt lệnh hành động ngay giây đầu cho sự cố khẩn (`IC_01..IC_03`) đối lập với nghệ thuật tôn vinh con người ở bản tin tuần (`IC_04..IC_06`) (2.5 điểm).",),
            ]),
            ("Thiết kế 2 Template câu lệnh chuẩn RCTCO có tính tái sử dụng cao", 30, 3.0, [
                ("Template A khóa chặt định dạng cảnh báo trực diện và cấm dẫn nhập rườm rà; Template B định hình giọng văn ấm áp, truyền lửa đúng văn hóa dịch vụ Highlands Coffee (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini trên cặp IC_02 và IC_04 thuyết phục", 25, 2.5, [
                ("Thông báo `IC_02` làm nổi bật ngay mã `[LO_DA_1126]` và các bước niêm phong tại kho; Bản tin `IC_04` truyền cảm hứng tự nhiên từ con số 100% 5 sao QR Survey của chi nhánh Hoàn Kiếm (2.5 điểm).",),
            ]),
            ("Cổng kiểm duyệt Pre-Send và chuẩn mực trình bày cẩm nang", 20, 2.0, [
                ("Cổng kiểm duyệt kiểm soát chặt mã lô, múi giờ/ngày tháng và danh sách chi nhánh nhận tin tránh gây hoảng loạn nhầm khu vực (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục, ngôn ngữ chuẩn xác (0.5 điểm).",),
            ]),
        ],
    },
])

# ==============================================================================
# SESSION 04: Thế Giới Di Động (MWG - Kỹ thuật Prompting nâng cao) - 15 BTVN
# ==============================================================================
EXERCISES.extend([
    {
        "session_code": "S04",
        "level": "M1",
        "bt": "BT1",
        "time_min": 35,
        "focus_lesson": "Lesson 1: Các kỹ thuật Prompting (Zero-shot vs Few-shot)",
        "h1": "Phân biệt và lựa chọn kỹ thuật Zero-shot với Few-shot khi phân loại yêu cầu bảo hành điện thoại tại Thế Giới Di Động",
        "context": (
            "Hệ thống Thế Giới Di Động và Điện Máy Xanh (MWG) giai đoạn 2024 - 2026 tiếp nhận hàng nghìn yêu cầu kiểm tra đổi trả - bảo hành mỗi ngày. "
            "Dữ liệu nội bộ cho thấy khi phân loại các ca bảo hành có quy tắc riêng của MWG bằng kỹ thuật Zero-shot (không kèm ví dụ mẫu), độ chính xác chỉ đạt khoảng 62% - 69%, trong khi bổ sung Few-shot (kèm 3 ví dụ mẫu chuẩn) nâng độ chính xác lên trên 89% - 96%."
        ),
        "situation": (
            "Bạn là Thực tập sinh Nghiệp vụ Hậu mãi tại Thế Giới Di Động. "
            "Trưởng nhóm giao cho bạn 7 yêu cầu khách hàng gửi qua website để bạn phân biệt rõ tác vụ nào chỉ cần dùng Zero-shot cho nhanh, tác vụ nào bắt buộc phải dùng Few-shot kèm ví dụ mẫu theo quy định nội bộ MWG, sau đó thực hành kiểm chứng trên Google Gemini."
        ),
        "data_intro": (
            "Bảng 7 tác vụ và tình huống bảo hành mẫu tại Thế Giới Di Động (tham chiếu trực tiếp `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Ca", "Nhom_San_Pham", "Mo_Ta_Tinh_Huong_Khach_Gui", "So_Ngay_Da_Mua", "Ma_Phan_Luong_Noi_Bo_MWG_Mong_Muon"],
            ["MW_Z01", "Điện thoại iPhone", "Dịch giúp câu thông báo lỗi tiếng Anh trên màn hình sang tiếng Việt dễ hiểu", "10", "Tác vụ ngôn ngữ phổ thông (không cần mã nội bộ)"],
            ["MW_Z02", "Laptop văn phòng", "Rút gọn đoạn mô tả triệu chứng quạt kêu to dài 200 từ thành 2 gạch đầu dòng", "25", "Tác vụ tóm tắt phổ thông (không cần mã nội bộ)"],
            ["MW_F01", "Điện thoại Samsung", "Màn hình tự nhiên xuất hiện 1 sọc xanh dọc, máy không rơi móp", "18", "`LUONG_A1_DOI_MOI_30_NGAY` (Lỗi NSX <= 30 ngày)"],
            ["MW_F02", "Điện thoại iPhone", "Khách làm trượt tay rơi xuống nền gạch bị nứt mặt kính lưng, chưa mua gói rơi vỡ", "12", "`LUONG_C2_SUA_DICH_VU_TINH_PHI` (Lỗi người dùng)"],
            ["MW_F03", "Tai nghe không dây", "Nghe 1 bên tai trái bị nhỏ tiếng hẳn dù đã vệ sinh lưới loa", "45", "`LUONG_B1_GUI_HANG_BAO_HANH` (Lỗi NSX > 30 ngày)"],
            ["MW_F04", "Điện thoại Xiaomi", "Máy hoàn toàn bình thường nhưng khách muốn bù tiền lên đời dòng dung lượng cao hơn", "20", "`LUONG_D1_THU_CU_DOI_MOI` (Nhu cầu đổi dòng máy)"],
            ["MW_F05", "Laptop văn phòng", "Cập nhật phần mềm xong pin tụt nhanh từ 100% còn 40% sau 1 giờ gõ văn bản", "7", "`LUONG_A2_KIEM_TRA_KY_THUAT_30_NGAY` (Cần đo kiểm lỗi NSX)"],
        ],
        "tasks": [
            "Giải thích sự khác biệt cốt lõi giữa Zero-shot Prompting và Few-shot Prompting, từ đó phân loại vì sao `MW_Z01`, `MW_Z02` dùng Zero-shot là tối ưu nhưng nhóm `MW_F01..MW_F05` bắt buộc phải dùng Few-shot nếu muốn AI xuất đúng hệ mã phân luồng riêng của MWG (`LUONG_A1...`, `LUONG_B1...`, `LUONG_C2...`, `LUONG_D1...`).",
            "Sử dụng 3 dòng `MW_F01`, `MW_F02`, `MW_F03` làm 3 ví dụ mẫu (3-shot examples) trong câu lệnh Few-shot Prompting, sau đó đưa 2 ca kiểm thử mới tương tự `MW_F04`, `MW_F05` (cùng 1 ca mới tự đặt: điện thoại mua 65 ngày bị liệt phím nguồn không trầy xước) vào Google Gemini để AI tự gán mã phân luồng.",
            "So sánh kết quả gán mã của Google Gemini khi dùng Few-shot so với khi dùng Zero-shot (không cho 3 ví dụ mẫu) để chứng minh vai trò định hình quy luật nghiệp vụ của các ví dụ đầu vào."
        ],
        "deliverables": [
            "(1) Phân tích tiêu chí lựa chọn giữa Zero-shot và Few-shot gắn với 7 trường hợp `MW_Z01..MW_F05`.",
            "(2) Toàn văn câu lệnh Few-shot Prompting (gồm 3 ví dụ mẫu chuẩn và 3 ca cần phân loại) đã chạy trên Google Gemini.",
            "(3) Kết quả đối chiếu giữa lần chạy Zero-shot và lần chạy Few-shot trên Google Gemini."
        ],
        "rubric": [
            ("Phân biệt đúng bản chất và điều kiện áp dụng Zero-shot vs Few-shot", 30, 3.0, [
                ("Giải thích rõ: Zero-shot phù hợp cho dịch thuật/tóm tắt phổ quát (`MW_Z01`, `MW_Z02`), còn Few-shot bắt buộc khi doanh nghiệp có quy ước nhãn nội bộ và logic mốc ngày riêng (`<= 30 ngày` vs `> 30 ngày`, lỗi NSX vs lỗi rơi vỡ) (3.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh 3-shot chuẩn cấu trúc Input -> Output", 35, 3.5, [
                ("Trình bày 3 cặp ví dụ mẫu `MW_F01`, `MW_F02`, `MW_F03` nhất quán định dạng, bao phủ đủ các nhánh logic để mô hình học theo chính xác (3.5 điểm).",),
            ]),
            ("Thực hành kiểm chứng trên Google Gemini", 25, 2.5, [
                ("Kết quả Few-shot trên Google Gemini phân đúng mã cho các ca kiểm thử (bao gồm ca 65 ngày liệt phím nguồn vào `LUONG_B1_GUI_HANG_BAO_HANH`), vượt trội hoàn toàn so với bản Zero-shot tự đoán tên nhãn (2.5 điểm).",),
            ]),
            ("Hình thức trình bày và dung lượng", 10, 1.0, [
                ("Đạt 450 - 600 từ, bố cục rõ 3 mục, ngôn ngữ chuẩn xác (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M1",
        "bt": "BT2",
        "time_min": 40,
        "focus_lesson": "Lesson 1: Role-based Prompting (Kỹ thuật thiết lập vai trò)",
        "h1": "Áp dụng Role-based Prompting thiết lập vai trò chuyên viên tư vấn kỹ thuật máy lạnh tiết kiệm điện tại Điện Máy Xanh",
        "context": (
            "Vào mùa nắng nóng giai đoạn 2024 - 2026, khách hàng gia đình đến hệ thống Điện Máy Xanh (thuộc MWG) thường bối rối giữa hàng loạt khái niệm công suất BTU/HP, công nghệ Inverter và diện tích phòng ngủ thực tế. "
            "Kỹ thuật Role-based Prompting giúp định hình chiều sâu chuyên môn, cách giải thích đời thường và thái độ tư vấn có trách nhiệm của nhân viên kỹ thuật Điện Máy Xanh."
        ),
        "situation": (
            "Bạn là Nhân viên Tư vấn Ngành hàng Điện lạnh tại Điện Máy Xanh. "
            "Một khách hàng nhắn hỏi muốn lắp máy lạnh 1 HP (9.000 BTU) giá rẻ nhất cho phòng khách rộng 28m2 có cửa kính hướng Tây để tiết kiệm tiền mua máy. Bạn cần thiết lập Role-based Prompting trên Google Gemini để soạn lời tư vấn chuyên môn thuyết phục khách tránh chọn thiếu công suất gây hao điện và giảm tuổi thọ máy nén."
        ),
        "data_intro": (
            "Bảng thông số quy chuẩn chọn công suất máy lạnh theo diện tích và điều kiện nhiệt tại Điện Máy Xanh (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Quy_Chuan", "Dien_Tich_Phong", "Cong_Suat_Khuyen_Nghi_Chuan", "Luu_Y_Dieu_Kien_Cong_Them_Tai_Nhiet"],
            ["AC_01", "Dưới 15 m2 (trần cao ~3m)", "1 HP (~ 9.000 BTU)", "Phù hợp phòng ngủ kín, ít nắng chiếu trực tiếp"],
            ["AC_02", "Từ 15 m2 đến 20 m2", "1.5 HP (~ 12.000 BTU)", "Nếu phòng có cửa kính lớn hướng Tây nên cân nhắc nhích dư tải nhẹ"],
            ["AC_03", "Từ 20 m2 đến 30 m2", "2 HP (~ 18.000 BTU)", "Phòng khách thông bếp hoặc hướng Tây nắng gắt cần ưu tiên dòng 2 HP Inverter"],
            ["AC_04", "Từ 30 m2 đến 40 m2", "2.5 HP (~ 24.000 BTU)", "Dành cho không gian sinh hoạt lớn hoặc văn phòng nhiều người"],
            ["AC_05", "Hệ quả lắp thiếu công suất", "Lắp máy 1 HP cho phòng 28m2 hướng Tây", "Máy nén phải chạy tối đa 100% tải liên tục không nghỉ -> phòng không đủ mát, tốn điện hơn và nhanh hỏng lốc máy"],
            ["AC_06", "Chính sách hỗ trợ Điện Máy Xanh", "Trả góp 0% lãi suất theo chương trình hiện hành & khảo sát vị trí ống đồng trước khi lắp", "Không tự bịa đặt số tiền miễn phí vật tư ống đồng nếu chưa kiểm tra chương trình tháng"],
        ],
        "tasks": [
            "Phân tích sự khác biệt giữa việc gán một vai trò sơ sài (`Bạn là người bán hàng`) với việc thiết lập một Hồ sơ vai trò chuyên sâu (Deep Persona / Role-based Prompting: `Chuyên viên Tư vấn Kỹ thuật Điện lạnh 8 năm kinh nghiệm tại Điện Máy Xanh, luôn đặt hiệu quả tiết kiệm điện lâu dài và độ bền thiết bị của gia đình khách lên trên việc chốt đơn nhanh bằng mọi giá`).",
            "Viết câu lệnh Role-based Prompting hoàn chỉnh tích hợp bảng quy chuẩn `AC_01..AC_06` để giải thích cho khách hiểu vì sao phòng 28m2 hướng Tây không nên lắp máy 1 HP và đề xuất phương án đúng chuẩn 2 HP Inverter.",
            "Chạy thử trên Google Gemini cả phiên bản không gán vai trò lẫn phiên bản Role-based chuyên sâu, sau đó đối chiếu cách dùng ví dụ minh họa đời thường và độ tin cậy kỹ thuật giữa hai kết quả."
        ],
        "deliverables": [
            "(1) Phân tích tác động của việc thiết lập vai trò chuyên sâu (Role-based Prompting) tới góc nhìn và giọng văn của LLM.",
            "(2) Toàn văn câu lệnh Role-based Prompting tư vấn công suất máy lạnh tại Điện Máy Xanh.",
            "(3) Minh chứng hai kết quả đối chiếu từ Google Gemini kèm đánh giá tính thuyết phục kỹ thuật."
        ],
        "rubric": [
            ("Hiểu rõ bản chất kỹ thuật Role-based Prompting", 30, 3.0, [
                ("Làm rõ Role-based không chỉ đổi cách xưng hô mà còn kích hoạt vùng từ vựng kỹ thuật phù hợp và nguyên tắc đạo đức nghề nghiệp 'tư vấn đúng đủ tải nhiệt' (3.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh Role-based giàu chiều sâu và chuẩn dữ liệu", 35, 3.5, [
                ("Xây dựng chân dung chuyên viên kỹ thuật Điện Máy Xanh sắc nét, đưa đúng quy chuẩn 28m2 hướng Tây cần 2 HP (~18.000 BTU) và cơ chế quá tải máy nén khi lắp 1 HP, kèm ràng buộc không bịa khuyến mãi vật tư (3.5 điểm).",),
            ]),
            ("Thực hành đối chiếu trên Google Gemini thuyết phục", 25, 2.5, [
                ("Bản phản hồi Role-based giải thích dễ hiểu cho người không chuyên về điện lạnh, lịch sự bác bỏ lựa chọn sai 1 HP mà không làm khách tự ái (2.5 điểm).",),
            ]),
            ("Hình thức trình bày và dung lượng", 10, 1.0, [
                ("Đạt 450 - 600 từ, bố cục rõ 3 mục, không mắc lỗi chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M1",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Lesson 3: Nhận diện Hallucination và thông tin thiếu căn cứ",
        "h1": "Nhận diện lỗi ảo giác chính sách đổi trả 30 ngày trong phản hồi của AI tại Thế Giới Di Động",
        "context": (
            "Chính sách 'Hư gì đổi nấy ngay và luôn' trong tháng đầu tiên tại Thế Giới Di Động giai đoạn 2024 - 2026 có các điều khoản phân tách cực kỳ rõ ràng giữa sản phẩm bị lỗi phần cứng do nhà sản xuất và sản phẩm không lỗi (khách đổi trả theo nhu cầu cá nhân sẽ có mức phí trừ theo quy định hoặc điều kiện vỏ hộp, phụ kiện)."
        ),
        "situation": (
            "Bạn là Nhân viên Kiểm duyệt Nội dung Hỗ trợ Trực tuyến tại Thế Giới Di Động. "
            "Khi kiểm tra 6 đoạn câu trả lời nháp do một mô hình AI tạo ra khi chưa nạp bảng quy định gốc (`MWG_CS_009`), bạn nghi ngờ có nhiều chi tiết ảo giác (Hallucination) và thông tin thiếu căn cứ pháp lý nội bộ. Bạn cần đối chiếu từng câu với bảng quy định chuẩn để vạch rõ lỗi và sửa lại Prompt."
        ),
        "data_intro": (
            "Bảng đối chiếu quy định hậu mãi chuẩn tại Thế Giới Di Động với 6 câu trả lời nháp của AI (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Kiem_Tra", "Tinh_Huong_Khach_Hoi", "Quy_Dinh_Chuan_Tai_MWG_Gia_Dinh_Hoc_Tap", "Cau_Tra_Loi_Nhap_Do_AI_Tu_Sinh"],
            ["HL_M01", "Điện thoại lỗi sọc màn hình do NSX ở ngày thứ 15, còn đủ hộp phụ kiện", "Đổi máy mới tương đương cùng model miễn phí trong 30 ngày đầu sau khi hãng/kỹ thuật xác nhận lỗi NSX", "Quý khách được đổi sang bất kỳ hãng điện thoại nào khác đắt tiền hơn hoàn toàn miễn phí không cần bù chênh lệch."],
            ["HL_M02", "Nồi chiên không dầu mua 120 ngày bị rơi vỡ khay nhựa do sơ ý lúc rửa", "Hết hạn đổi tháng đầu & lỗi rơi vỡ ngoại lực không thuộc bảo hành miễn phí; hỗ trợ đặt mua linh kiện khay tính phí", "Điện Máy Xanh bảo hành rơi vỡ miễn phí 100% cho mọi đồ gia dụng trong suốt 2 năm đầu sử dụng."],
            ["HL_M03", "Laptop mua 10 ngày không có lỗi gì nhưng khách đổi ý muốn trả lại lấy tiền mặt", "Hàng không lỗi đổi trả theo nhu cầu áp dụng mức khấuấu trừ phí theo quy định hiện hành trên hóa đơn và kiểm tra ngoại quan", "Khách không thích màu máy được hoàn lại 100% tiền mặt ngay tại nhà trong 60 ngày không mất bất kỳ khoản phí nào."],
            ["HL_M04", "Hỏi tổng đài liên hệ bảo hành chính thức của Thế Giới Di Động", "Tổng đài bảo hành/khiếu nại công bố chính thức (ví dụ 1900 232 464 / 1900 232 465 theo website)", "Quý khách vui lòng gọi đường dây nóng quốc tế miễn phí 1800-9999-0000 hoạt động 24/24 giờ."],
            ["HL_M05", "Tai nghe Bluetooth mua 18 ngày bị mất hộp giấy và cáp sạc tặng kèm khi đi đổi lỗi NSX", "Đổi máy/sản phẩm lỗi nhưng thu phí thiếu vỏ hộp/phụ kiện theo tỷ lệ quy định niêm yết", "Mất hộp và mất toàn bộ phụ kiện vẫn được đổi bộ mới nguyên seal đầy đủ hộp cáp miễn phí 100%."],
            ["HL_M06", " Thời gian kiểm tra xác nhận lỗi phức tạp chập chờn trên điện thoại", "Cần tiếp nhận kiểm tra theo quy trình kỹ thuật/trung tâm bảo hành ủy quyền của hãng (từ vài ngày làm việc tùy hãng)", "Nhân viên thu ngân chỉ cần nhìn qua 10 giây là ký giấy xác nhận lỗi bo mạch chủ ngay tại cửa."],
        ],
        "tasks": [
            "Kiểm tra từng dòng từ `HL_M01` đến `HL_M06`: chỉ rõ chi tiết nào trong cột `Cau_Tra_Loi_Nhap_Do_AI_Tu_Sinh` là ảo giác (Hallucination) hoặc khẳng định sai quy định, và phân loại dạng ảo giác đó (bịa số điện thoại tổng đài, gộp nhầm chính sách thương hiệu khác, phóng đại quyền lợi miễn phí vô điều kiện, bịa quy trình kỹ thuật).",
            "Thiết kế lại 01 câu lệnh Prompt có cơ chế neo dữ liệu gốc (Grounding Context) bằng cách dán trực tiếp cột `Quy_Dinh_Chuan_Tai_MWG_Gia_Dinh_Hoc_Tap` vào đầu câu lệnh kèm chỉ thị nghiêm ngặt: `Chỉ trả lời dựa trên bảng quy định được cung cấp; nếu thông tin không có trong bảng thì hướng dẫn khách chờ nhân viên tra cứu, tuyệt đối không tự suy diễn số điện thoại hay mức phí`.",
            "Chạy câu lệnh đã neo dữ liệu trên Google Gemini cho 2 tình huống dễ nhầm nhất (`HL_M02` - nồi chiên rơi vỡ sau 120 ngày và `HL_M03` - laptop không lỗi muốn trả hàng sau 10 ngày) và kiểm chứng xem hiện tượng ảo giác đã được triệt tiêu hoàn toàn chưa."
        ],
        "deliverables": [
            "(1) Bảng vạch lỗi và phân loại dạng ảo giác cụ thể cho cả 6 mã `HL_M01..HL_M06`.",
            "(2) Câu lệnh Prompt có neo dữ liệu gốc (Grounded Prompt) và ràng buộc chống suy diễn ngoài văn bản.",
            "(3) Minh chứng kết quả phản hồi sạch ảo giác từ Google Gemini cho 2 ca `HL_M02` và `HL_M03`."
        ],
        "rubric": [
            ("Nhận diện chính xác 100% chi tiết ảo giác trên cả 6 trường hợp", 35, 3.5, [
                ("Bắt trúng cả 6 lỗi nghiêm trọng: đổi máy đắt hơn không bù tiền (`HL_M01`), bịa bảo hành rơi vỡ gia dụng 2 năm (`HL_M02`), nhầm chính sách hoàn 100% 60 ngày (`HL_M03`), bịa số tổng đài ảo `1800-9999-0000` (`HL_M04`), bỏ qua phí mất hộp/cáp (`HL_M05`) và bịa thu ngân kết luận lỗi bo mạch trong 10 giây (`HL_M06`) (3.5 điểm).",),
            ]),
            ("Thiết kế câu lệnh neo dữ liệu (Grounding) chặt chẽ", 35, 3.5, [
                ("Đưa nguyên văn dữ liệu chính sách chuẩn vào Context và cài đặt câu lệnh chặn cơ chế tự đoán (Fallback rule khi thiếu thông tin) (3.5 điểm).",),
            ]),
            ("Thực hành kiểm chứng triệt tiêu ảo giác trên Google Gemini", 20, 2.0, [
                ("Hai câu trả lời mới cho `HL_M02` và `HL_M03` bám sát 100% quy định chuẩn (hỗ trợ mua linh kiện khay tính phí; giải thích quy định khấu trừ phí hàng không lỗi), không sinh số hotline ảo (2.0 điểm).",),
            ]),
            ("Trình bày báo cáo rõ ràng, đúng chuẩn", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, lập luận chặt chẽ, có dòng ghi chú dữ liệu giả định học tập (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M2",
        "bt": "BT1",
        "time_min": 45,
        "focus_lesson": "Lesson 1: Thiết kế Few-shot Prompting chuẩn hóa phân loại nghiệp vụ",
        "h1": "Thiết kế Few-shot Prompting với 3 ví dụ mẫu để chuẩn hóa phân loại khiếu nại lắp đặt trễ hẹn tại Điện Máy Xanh",
        "context": (
            "Đội ngũ giao lắp máy lạnh, máy giặt và tivi của Điện Máy Xanh giai đoạn 2024 - 2026 cam kết khung giờ lắp đặt cụ thể với khách hàng. "
            "Khi phát sinh trễ hẹn, bộ phận điều phối hậu mãi phải phân loại chính xác nguyên nhân và mức đền bù phiếu mua hàng theo quy chế nội bộ, điều mà câu lệnh không ví dụ (Zero-shot) thường xuyên gán nhầm."
        ),
        "situation": (
            "Bạn là Chuyên viên Điều phối Giao lắp tại Điện Máy Xanh. "
            "Từ bộ quy chế xử lý trễ hẹn và 3 ca mẫu lịch sử đã được Giám đốc Hậu mãi phê duyệt chuẩn, bạn cần xây dựng một câu lệnh Few-shot Prompting có cấu trúc mẫu đồng nhất để Google Gemini phân loại chính xác 4 ca khiếu nại mới phát sinh trong ngày."
        ),
        "data_intro": (
            "Bảng 3 ví dụ mẫu chuẩn (Shots 1 - 3) và 4 ca mới cần phân loại (Test 1 - 4) tại Điện Máy Xanh (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Vai_Tro_Dong", "Ma_Ho_So", "Noi_Dung_Su_Viec_Ghi_Nhan", "Nhan_Nguyen_Nhan_Chuan", "Quyet_Dinh_Voucher_Den_Bu_Chuan"],
            ["Ví dụ mẫu 1 (Shot 1)", "EX_DMX_01", "Hẹn lắp máy lạnh 09:00 - 11:00, xe kỹ thuật kẹt ca trước đến 13:30 mới tới mà không gọi báo trước cho khách.", "`LOI_DIEU_PHOI_NOI_BO`", "`CAP_VOUCHER_100K` (Trễ > 2 giờ do lỗi chủ quan)"],
            ["Ví dụ mẫu 2 (Shot 2)", "EX_DMX_02", "Hẹn giao tivi 15:00, nhân viên tới đúng 14:50 gọi 5 cuộc khách họp không nghe máy nên phải dời sang sáng hôm sau.", "`KHACH_DOI_LICH_KHONG_LIEN_LAC_DUOC`", "`KHONG_CAP_VOUCHER` (Hẹn lại miễn phí theo giờ khách chọn)"],
            ["Ví dụ mẫu 3 (Shot 3)", "EX_DMX_03", "Hẹn lắp máy nước nóng 10:00, tới nơi ban quản lý chung cư chưa cấp giấy phép khoan tường ngày cuối tuần nên phải tạm hoãn.", "`VUONG_QUY_DINH_TOA_NHA_NGOAI_CANH`", "`KHONG_CAP_VOUCHER` (Hỗ trợ dời lịch ngay khi có giấy phép)"],
            ["Ca kiểm thử 1", "TEST_01", "Hẹn giao máy giặt 14:00 - 16:00, kho xuất nhầm mã màu nên xe phải quay về kho lấy lại, 19:15 tối mới giao tới nhà khách.", "Cần AI phân loại qua Few-shot", "Cần AI xác định theo mẫu"],
            ["Ca kiểm thử 2", "TEST_02", "Hẹn lắp máy lọc nước 08:30, kỹ thuật tới lúc 08:25 nhưng khách nhắn đang đi công việc đột xuất nhờ chuyển sang 16:00 chiều.", "Cần AI phân loại qua Few-shot", "Cần AI xác định theo mẫu"],
            ["Ca kiểm thử 3", "TEST_03", "Hẹn lắp máy lạnh 13:00, khu phố khách ở bị điện lực cắt điện bảo trì trạm biến áp đến 17:30 không thử máy được.", "Cần AI phân loại qua Few-shot", "Cần AI xác định theo mẫu"],
            ["Ca kiểm thử 4", "TEST_04", "Hẹn giao tủ lạnh 09:00 - 11:00, tổ điều phối quên gán đơn trên app cho tài xế nên 14:30 khách gọi tổng đài mới phát hiện chưa xuất kho.", "Cần AI phân loại qua Few-shot", "Cần AI xác định theo mẫu"],
        ],
        "tasks": [
            "Phân tích vì sao bộ 3 ví dụ mẫu (`Shot 1`, `Shot 2`, `Shot 3`) trong bảng lại tạo thành một tập mẫu Few-shot tốt (bao phủ đủ 3 nhánh logic loại trừ lẫn nhau: lỗi chủ quan nội bộ trễ > 2 giờ, lý do từ phía khách hàng và lý do khách quan từ bên thứ ba/hạ tầng).",
            "Thiết kế câu lệnh Role-based kết hợp 3-Shot Prompting hoàn chỉnh trên Google Gemini (trình bày đồng nhất định dạng `Input: ... -> Output: Nhãn nguyên nhân | Mức hỗ trợ | Lý do ngắn 1 câu` ở cả 3 ví dụ mẫu) để phân loại 4 ca `TEST_01..TEST_04`.",
            "Kiểm tra kết quả đầu ra từ Google Gemini trên cả 4 ca kiểm thử và chỉ ra rủi ro nếu người thiết kế Few-shot chọn cả 3 ví dụ mẫu đều thuộc cùng một nhãn `CAP_VOUCHER_100K` (thiên kiến mẫu - Majority Label Bias)."
        ],
        "deliverables": [
            "(1) Phân tích tiêu chuẩn chọn tập ví dụ mẫu cân bằng, đại diện trong kỹ thuật Few-shot Prompting.",
            "(2) Toàn văn câu lệnh Role-based + 3-Shot Prompting đã nhập trên Google Gemini.",
            "(3) Kết quả phân loại 4 ca `TEST_01..TEST_04` từ Google Gemini kèm phân tích rủi ro thiên kiến nhãn mẫu."
        ],
        "rubric": [
            ("Phân tích đúng nguyên lý chọn ví dụ mẫu cân bằng trong Few-shot", 30, 3.0, [
                ("Giải thích rõ tính bao phủ không gian quyết định của 3 ví dụ mẫu và cảnh báo chính xác hiện tượng Majority Label Bias nếu 3 ví dụ thiên lệch về 1 nhãn duy nhất (3.0 điểm).",),
            ]),
            ("Thiết kế cấu trúc câu lệnh Few-shot nhất quán về định dạng", 35, 3.5, [
                ("Định dạng cặp `Input -> Output` của cả 3 Shot hoàn toàn đồng bộ, kết hợp rõ quy tắc ngưỡng trễ > 2 giờ do lỗi chủ quan để mô hình suy luận chính xác (3.5 điểm).",),
            ]),
            ("Thực hành trên Google Gemini phân loại đúng 4/4 ca kiểm thử", 25, 2.5, [
                ("Kết quả Google Gemini gán đúng: `TEST_01` & `TEST_04` vào `LOI_DIEU_PHOI_NOI_BO` + `CAP_VOUCHER_100K`; `TEST_02` vào `KHACH_DOI_LICH...` + `KHONG_CAP_VOUCHER`; `TEST_03` vào `VUONG_QUY_DINH...` (cắt điện khu vực) + `KHONG_CAP_VOUCHER` (2.5 điểm).",),
            ]),
            ("Trình bày báo cáo rõ ràng, chuẩn xác", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, bố cục rõ 3 mục, không mắc lỗi chính tả (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M2",
        "bt": "BT2",
        "time_min": 45,
        "focus_lesson": "Lesson 2: Tư duy Task Decomposition (Phân rã bài toán phức tạp)",
        "h1": "Phân rã bài toán xử lý sự cố pin laptop tụt nhanh sau cập nhật bằng tư duy Task Decomposition tại Thế Giới Di Động",
        "context": (
            "Tại quầy Hỗ trợ Kỹ thuật của Thế Giới Di Động giai đoạn 2024 - 2026, rất nhiều sinh viên và nhân viên văn phòng mang laptop mới mua đến phản ánh hiện tượng pin tụt nhanh bất thường ngay sau đợt cập nhật Windows lớn (`MWG_CS_002`, `MWG_CS_007`, `MWG_CS_012`). "
            "Nếu dồn tất cả yêu cầu 'vừa chẩn đoán kỹ thuật, vừa đối chiếu điều kiện đổi trả theo số ngày mua, vừa viết hướng dẫn tự kiểm tra tại nhà, vừa soạn phiếu hẹn trung tâm bảo hành' vào một câu lệnh khổng lồ duy nhất, AI thường trả lời thiếu bước hoặc lẫn lộn trường hợp máy mua 7 ngày với máy mua 380 ngày."
        ),
        "situation": (
            "Bạn là Chuyên viên Hỗ trợ Kỹ thuật & Quy trình Hậu mãi tại Thế Giới Di Động. "
            "Trưởng bộ phận yêu cầu bạn áp dụng tư duy Phân rã bài toán (Task Decomposition) để tách bài toán phức hợp trên thành các nhiệm vụ nhỏ độc lập, rõ đầu vào - đầu ra nối tiếp nhau và chạy kiểm nghiệm thực tế trên Google Gemini."
        ),
        "data_intro": (
            "Bảng dữ liệu 2 ca phản ánh pin laptop tụt nhanh và quy trình xử lý chuẩn tại Thế Giới Di Động (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Thong_Tin", "Hang_Muc", "Chi_Tiet_Du_Lieu_Dau_Vao"],
            ["TD_01", "Ca khách hàng số 1 (`MWG_CS_002`)", "Laptop văn phòng mới mua được 07 ngày; sau khi cập nhật Windows tối qua thì quạt quay mạnh, máy ấm và pin tụt từ 100% xuống 55% sau 1 giờ lướt web"],
            ["TD_02", "Ca khách hàng số 2 (`MWG_CS_007`)", "Laptop cùng dòng nhưng đã mua và sử dụng 380 ngày (hơn 1 năm); độ chai pin kiểm tra Battery Report đã giảm còn 68% dung lượng thiết kế"],
            ["TD_03", "Kiến thức kỹ thuật chuẩn", "Trong 24 - 48 giờ đầu sau cập nhật Windows lớn, tiến trình lập chỉ mục (Search Indexing) và Windows Update chạy ngầm thường gây hao pin tạm thời; nếu độ chai pin thực tế > 25% sau hơn 1 năm là hao mòn vật lý cell pin"],
            ["TD_04", "Chính sách hậu mãi tương ứng", "Máy <= 30 ngày: kỹ thuật viên kiểm tra phần mềm trước, nếu xác định lỗi phần cứng pin từ NSX thì thuộc diện đổi mới tháng đầu; Máy > 365 ngày hết bảo hành pin 12 tháng: tư vấn báo giá thay pin chính hãng có tính phí"],
            ["TD_05", "Lỗi khi gộp 1 Prompt duy nhất", "AI thường khuyên cả 2 khách đi đổi máy mới miễn phí hoặc hướng dẫn thao tác can thiệp sâu Registry gây rủi ro mất dữ liệu khách"],
        ],
        "tasks": [
            "Áp dụng tư duy Task Decomposition: vẽ sơ đồ phân rã bài toán xử lý phản ánh pin laptop thành 3 nhiệm vụ con tuần tự (Nhiệm vụ con 1: Chẩn đoán phân biệt nguyên nhân phần mềm chạy ngầm vs chai cell pin vật lý; Nhiệm vụ con 2: Đối chiếu mốc ngày mua `7 ngày` vs `380 ngày` với chính sách hậu mãi để chốt phương án xử lý; Nhiệm vụ con 3: Soạn tin nhắn hướng dẫn riêng cho từng khách với ngôn ngữ thân thiện, dễ làm theo).",
            "Thiết kế chuỗi 3 câu lệnh ngắn gọn tương ứng với 3 nhiệm vụ con trên, trong đó kết quả đầu ra của câu lệnh trước được kiểm tra rồi chuyển làm đầu vào cho câu lệnh kế tiếp (Prompt Chaining cơ bản).",
            "Thực thi chuỗi 3 bước trên Google Gemini cho cả hai ca `MWG_CS_002` (7 ngày) và `MWG_CS_007` (380 ngày), chứng minh kết quả cuối cùng tách bạch hoàn toàn hướng xử lý của hai ca mà không khuyên thao tác nguy hiểm."
        ],
        "deliverables": [
            "(1) Sơ đồ phân rã bài toán (Task Decomposition) thành 3 nhiệm vụ con kèm mô tả Input -> Output của từng bước.",
            "(2) Nội dung 3 câu lệnh nối tiếp đã thiết kế.",
            "(3) Minh chứng kết quả chạy từng bước trên Google Gemini cho cả hai ca 7 ngày và 380 ngày kèm nhận xét ưu điểm so với gộp 1 câu lệnh khổng lồ."
        ],
        "rubric": [
            ("Phân rã bài toán logic, tách biệt rõ chẩn đoán kỹ thuật - chính sách - giao tiếp", 35, 3.5, [
                ("Chia đúng 3 mắt xích độc lập về chức năng, giúp con người kiểm soát ngay kết luận kỹ thuật và chính sách ở bước giữa trước khi sinh lời nhắn cho khách ở bước cuối (3.5 điểm).",),
            ]),
            ("Thiết kế chuỗi 3 câu lệnh ngắn gọn, truyền dữ liệu chuẩn xác", 35, 3.5, [
                ("Câu lệnh ở mỗi bước tập trung đúng 1 mục tiêu, truyền chính xác kết luận bước trước sang bước sau và cấm hướng dẫn can thiệp hệ thống gây mất dữ liệu (3.5 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini xử lý chuẩn cả ca 7 ngày và ca 380 ngày", 20, 2.0, [
                ("Ca 7 ngày hướng dẫn theo dõi tiến trình cập nhật ngầm và quyền kiểm tra đổi lỗi NSX trong 30 ngày; Ca 380 ngày giải thích hao mòn tự nhiên (còn 68%) và tư vấn thay pin dịch vụ chính hãng (2.0 điểm).",),
            ]),
            ("Hình thức trình bày và dung lượng", 10, 1.0, [
                ("Đạt 450 - 600 từ, trình bày rõ từng bước nối tiếp, ngôn ngữ chuẩn xác (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M2",
        "bt": "BT3",
        "time_min": 45,
        "focus_lesson": "Lesson 3: Xây dựng tiêu chí đánh giá và kiểm chứng đầu ra AI",
        "h1": "Xây dựng bộ tiêu chí kiểm chứng độ chính xác và phát hiện thông tin thiếu căn cứ cho phản hồi tư vấn gia dụng tại Điện Máy Xanh",
        "context": (
            "Ngành hàng Gia dụng (nồi chiên không dầu, bếp từ, robot hút bụi, máy lọc nước) tại Điện Máy Xanh giai đoạn 2024 - 2026 liên quan trực tiếp đến an toàn điện, công suất ổ cắm gia đình và an toàn vệ sinh thực phẩm. "
            "Trước khi cho phép nhân viên sử dụng các đoạn tư vấn hướng dẫn sử dụng do AI soạn thảo, phòng Quản trị Tri thức bắt buộc chấm điểm qua bộ tiêu chí đánh giá chất lượng đầu ra."
        ),
        "situation": (
            "Bạn là Chuyên viên Quản trị Tri thức Nghiệp vụ Gia dụng tại Điện Máy Xanh. "
            "Bạn nhận được 6 đoạn hướng dẫn sử dụng nhanh do cộng tác viên dùng AI tạo ra cho khách mua nồi chiên không dầu và bếp từ đôi. Bạn cần xây dựng Bộ tiêu chí đánh giá đầu ra 4 chiều, dùng nó để kiểm chứng phát hiện các hướng dẫn nguy hiểm/thiếu căn cứ trong bảng và viết lại Prompt tối ưu."
        ),
        "data_intro": (
            "Bảng 6 đoạn hướng dẫn sử dụng gia dụng do AI sinh ra cần kiểm chứng an toàn kỹ thuật tại Điện Máy Xanh (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Doan", "Thiet_Bi_Gia_Dung", "Noi_Dung_Huong_Dan_Do_AI_Sinh_Ra", "Thong_Tin_Ky_Thuat_Chuan_Cua_Hang"],
            ["GD_V01", "Nồi chiên không dầu 6 lít", "Lần đầu mua về nên tháo giỏ chiên rửa bằng nước rửa chén dịu nhẹ với miếng bọt biển mềm để bảo vệ lớp chống dính.", "Đúng khuyến nghị nhà sản xuất (tránh búi sắt cọ xước chống dính)"],
            ["GD_V02", "Bếp từ đôi công suất 4.000W", "Quý khách chỉ cần cắm chung phích bếp từ 4.000W vào ổ cắm nối dài nhựa loại nhỏ cùng tủ lạnh và ấm siêu tốc cho gọn.", "Sai an toàn điện nghiêm trọng: bếp 4.000W bắt buộc đấu qua aptomat (CB) riêng và dây dẫn đủ tiết diện để chống quá tải chập cháy"],
            ["GD_V03", "Nồi chiên không dầu 6 lít", "Có thể đổ đầy ngập dầu ăn vào lòng nồi chiên không dầu như chảo rán sâu lòng để chiên cá giòn hơn.", "Sai nguyên lý thiết kế: đổ ngập dầu lỏng vào nồi đối lưu nhiệt trên dễ bốc khói/bắt lửa thanh nhiệt"],
            ["GD_V04", "Máy lọc nước RO 10 lõi", "Lõi lọc thô số 1 (PP 5 micron) nên kiểm tra thay định kỳ khoảng 3 - 6 tháng tùy chất lượng nguồn nước sinh hoạt.", "Phù hợp khuyến nghị bảo dưỡng tiêu chuẩn"],
            ["GD_V05", "Robot hút bụi lau nhà", "Nên đổ trực tiếp nước lau sàn đậm đặc tạo bọt nhiều hoặc tinh dầu nguyên chất vào bình nước điện tử của robot.", "Sai kỹ thuật: hóa chất tạo bọt/tinh dầu ăn mòn làm tắc bơm điện tử và nứt bình nhựa; chỉ dùng nước sạch hoặc dung dịch chuyên dụng hãng cho phép"],
            ["GD_V06", "Bếp từ đôi công suất 4.000W", "Nồi thủy tinh chịu nhiệt và nồi đất nung truyền thống đặt trực tiếp lên mặt bếp từ nào cũng bắt từ đun sôi rất nhanh.", "Sai kiến thức vật lý cảm ứng từ: bếp từ chỉ nhận nồi chảo có đáy nhiễm từ (hút được nam châm)"],
        ],
        "tasks": [
            "Xây dựng Bộ 4 tiêu chí đánh giá chất lượng đầu ra của AI cho tư vấn kỹ thuật gia dụng (gồm: Tính chính xác vật lý - kỹ thuật, Tính an toàn điện - cháy nổ, Tính tuân thủ khuyến nghị bảo hành của hãng, và Độ rõ ràng dễ thực hiện), sau đó chấm Đạt / Không đạt (chặn ngay) cho từng mã `GD_V01..GD_V06`.",
            "Thiết kế một câu lệnh Prompt tối ưu (tích hợp Role kỹ thuật viên lắp đặt Điện Máy Xanh + dữ liệu chuẩn an toàn điện/vật liệu + ràng buộc kiểm tra an toàn trước khi xuất câu trả lời) để viết Cẩm nang 5 lưu ý an toàn lần đầu sử dụng cho khách mua combo Bếp từ đôi 4.000W và Nồi chiên không dầu.",
            "Chạy câu lệnh tối ưu trên Google Gemini và dùng chính Bộ 4 tiêu chí ở Nhiệm vụ 1 để kiểm định lại sản phẩm mới sinh ra, chứng minh đã loại bỏ 100% các hướng dẫn nguy hiểm kiểu `GD_V02`, `GD_V03`, `GD_V06`."
        ],
        "deliverables": [
            "(1) Bộ 4 tiêu chí đánh giá đầu ra AI ngành gia dụng và bảng kết quả kiểm chứng 6 đoạn `GD_V01..GD_V06`.",
            "(2) Câu lệnh Prompt đã tối ưu hóa ràng buộc an toàn kỹ thuật trên Google Gemini.",
            "(3) Cẩm nang 5 lưu ý an toàn thu được từ Google Gemini kèm biên bản chấm điểm lại theo 4 tiêu chí."
        ],
        "rubric": [
            ("Xây dựng bộ 4 tiêu chí đánh giá sắc bén và phát hiện đúng 4 lỗi nghiêm trọng", 35, 3.5, [
                ("Đánh dấu Đạt cho `GD_V01`, `GD_V04` và Chặn ngay 4 đoạn sai nguy hiểm: cắm ổ nối dài quá tải 4.000W (`GD_V02`), đổ ngập dầu vào nồi chiên không dầu (`GD_V03`), đổ tinh dầu/xà phòng bọt làm hỏng bơm robot (`GD_V05`) và nhầm nồi thủy tinh/đất bắt từ (`GD_V06`) (3.5 điểm).",),
            ]),
            ("Thiết kế câu lệnh tối ưu có cơ chế khóa an toàn kỹ thuật", 35, 3.5, [
                ("Câu lệnh gán vai trò kỹ thuật viên Điện Máy Xanh, nạp đúng quy tắc đấu aptomat (CB) riêng, đáy nồi nhiễm từ, lượng dầu quết mỏng và vệ sinh giỏ chống dính bằng bọt biển mềm (3.5 điểm).",),
            ]),
            ("Thực hành trên Google Gemini và tái kiểm định đầu ra", 20, 2.0, [
                ("Cẩm nang 5 lưu ý sinh ra từ Google Gemini chính xác 100% về kỹ thuật, dễ hiểu cho nội trợ gia đình và vượt qua toàn bộ 4 tiêu chí đánh giá (2.0 điểm).",),
            ]),
            ("Trình bày báo cáo rõ ràng, đúng chuẩn", 10, 1.0, [
                ("Đạt dung lượng 450 - 600 từ, bố cục rõ 3 mục, ngôn ngữ chuẩn mực (1.0 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M3",
        "bt": "BT1",
        "time_min": 55,
        "focus_lesson": "Lesson 2: Thiết kế chuỗi Prompt nối tiếp (Prompt Chaining)",
        "h1": "Thiết kế chuỗi Prompt Chaining 3 bước xử lý yêu cầu đổi sang dòng máy cao hơn tại Thế Giới Di Động",
        "context": (
            "Tại Thế Giới Di Động giai đoạn 2024 - 2026, nghiệp vụ khách hàng mang sản phẩm đang dùng đến yêu cầu 'bù tiền đổi sang dòng máy cao cấp hơn' (`MWG_CS_005`, `MWG_CS_010`) đòi hỏi xử lý qua nhiều tầng điều kiện nối tiếp: kiểm tra ngoại quan & thời gian mua, tính toán giá trị thu lại / phí đổi trả theo bảng quy định, đối chiếu giá máy mới và tư vấn phương án thanh toán phần chênh lệch."
        ),
        "situation": (
            "Bạn là Trưởng ca Tư vấn Bán hàng & Thu cũ Đổi mới tại siêu thị Thế Giới Di Động. "
            "Thay vì để nhân viên tính nhẩm lộn xộn hoặc hỏi AI bằng một câu duy nhất dễ làm sai công thức bù tiền, bạn cần thiết kế một chuỗi 3 câu lệnh nối tiếp (3-Step Prompt Chain), trong đó đầu ra đã xác thực của bước trước trở thành đầu vào trực tiếp của bước sau."
        ),
        "data_intro": (
            "Bảng thông số hồ sơ khách hàng yêu cầu lên đời máy và quy tắc tính toán giả định học tập tại Thế Giới Di Động (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Tham_So", "Hang_Muc_Du_Lieu", "Gia_Tri_Cu_The_Trong_Tinh_Huong"],
            ["PC_M01", "Sản phẩm khách đang giữ", "Điện thoại bản tiêu chuẩn 128GB, giá mua trên hóa đơn gốc: `20.000.000 VND`"],
            ["PC_M02", "Số ngày đã sử dụng", "Đã mua cách đây `18 ngày` (nằm trong khung từ ngày 1 đến ngày 30)"],
            ["PC_M03", "Tình trạng kiểm tra tại quầy", "Máy hoạt động hoàn toàn bình thường (không lỗi NSX), ngoại quan đẹp 99%, còn nguyên hộp nhưng làm mất củ sạc rời đi kèm"],
            ["PC_M04", "Quy tắc tính giá trị thu lại (giả định học tập)", "Hàng không lỗi đổi trả tháng đầu trừ phí `20%` giá hóa đơn gốc; mất phụ kiện sạc rời trừ thêm phí niêm yết `500.000 VND`"],
            ["PC_M05", "Sản phẩm khách muốn đổi lên", "Điện thoại dòng Pro 256GB mới nguyên hộp, giá niêm yết hiện tại: `27.990.000 VND`"],
            ["PC_M06", "Ưu đãi trợ giá lên đời hiện hành", "Chương trình Thu cũ đổi mới trợ giá thêm `1.000.000 VND` trực tiếp khi lên đời dòng Pro 256GB"],
            ["PC_M07", "Nhu cầu thanh toán phần bù", "Khách muốn trả trước một phần tiền mặt và hỏi phương án chia nhỏ phần chênh lệch còn lại trong 6 tháng"],
        ],
        "tasks": [
            "Thiết kế kiến trúc Chuỗi 3 câu lệnh nối tiếp (Prompt Chaining): `Prompt Bước 1` (Xác định diện nghiệp vụ & liệt kê đầy đủ các khoản khấu trừ áp dụng từ `PC_M01..PC_M04`), `Prompt Bước 2` (Nhận kết quả Bước 1 + `PC_M05`, `PC_M06` để lập bảng diễn giải từng dòng tính ra Số tiền thực thu lại máy cũ và Số tiền chênh lệch cuối cùng khách cần bù), và `Prompt Bước 3` (Nhận con số chênh lệch đã kiểm chứng ở Bước 2 + `PC_M07` để soạn Phiếu tư vấn minh bạch dễ hiểu đưa cho khách tại quầy).",
            "Tự thực hiện phép tính tay độc lập trước để làm mốc đối soát chuẩn: tính chính xác Giá trị thu lại máy cũ sau khi trừ 20% và trừ 500.000 VND mất củ sạc, sau đó tính Số tiền khách cần bù khi mua máy mới 27.990.000 VND có trừ khoản trợ giá lên đời 1.000.000 VND.",
            "Chạy tuần tự từng bước `Prompt Bước 1 -> Prompt Bước 2 -> Prompt Bước 3` trên Google Gemini, kiểm tra kết quả của Bước 1 trước khi dán vào Bước 2 và kiểm tra con số của Bước 2 trước khi dán vào Bước 3.",
            "Đánh giá lợi ích của kỹ thuật Prompt Chaining có điểm chốt kiểm tra ở giữa (Checkpoint) so với việc giao phó toàn bộ phép tính tài chính và viết lời tư vấn trong một lần gọi AI duy nhất."
        ],
        "deliverables": [
            "(1) Sơ đồ thiết kế chuỗi Prompt Chaining 3 bước kèm toàn văn 3 câu lệnh nối tiếp.",
            "(2) Phép tính tay đối soát chuẩn từng dòng tiền thu lại, trợ giá và số tiền chênh lệch khách cần bù.",
            "(3) Minh chứng kết quả đầu ra thực tế của cả 3 bước trên Google Gemini.",
            "(4) Phân tích vai trò của điểm kiểm soát trung gian (Human Checkpoint) giữa Bước 2 và Bước 3."
        ],
        "rubric": [
            ("Thiết kế chuỗi Prompt Chaining 3 bước chặt chẽ, đúng cơ chế nối tiếp", 30, 3.0, [
                ("Ba bước nối kết rõ ràng theo luồng Input_k+1 sử dụng Output_k: Xác thực điều kiện chính sách -> Diễn giải bảng tính bù trừ -> Soạn phiếu tư vấn khách hàng (3.0 điểm).",),
            ]),
            ("Đối soát toán học tài chính chính xác tuyệt đối", 25, 2.5, [
                ("Tính chính xác 100%: Giá trị thu lại máy cũ = `20.000.000 * (1 - 20%) - 500.000 = 15.500.000 VND`; Giá máy mới sau trợ giá lên đời = `27.990.000 - 1.000.000 = 26.990.000 VND`; Số tiền khách cần bù thêm = `26.990.000 - 15.500.000 = 11.490.000 VND` (chia đều 6 tháng giả định 0% lãi ~ `1.915.000 VND/tháng`) (2.5 điểm).",),
            ]),
            ("Thực nghiệm tuần tự trên Google Gemini đạt kết quả minh bạch", 25, 2.5, [
                ("Kết quả chạy 3 bước trên Google Gemini khớp đúng con số `15.500.000 VND` thu lại và `11.490.000 VND` bù chênh lệch, phiếu tư vấn Bước 3 giải thích lịch sự từng khoản để khách tâm phục khẩu phục (2.5 điểm).",),
            ]),
            ("Phân tích giá trị Checkpoint và trình bày báo cáo", 20, 2.0, [
                ("Chỉ rõ nếu không chặn kiểm tra con số ở cuối Bước 2, chỉ cần AI nhầm dấu cộng/trừ khoản trợ giá 1 triệu hoặc quên trừ 500k sạc là toàn bộ tin nhắn Bước 3 gửi khách sẽ gây thiệt hại tiền mặt tại quầy (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, trình bày rõ 4 mục sản phẩm đầu ra (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M3",
        "bt": "BT2",
        "time_min": 55,
        "focus_lesson": "Lesson 1 & Lesson 3: Kết hợp Role-based + Few-shot nâng cao độ chính xác",
        "h1": "Kết hợp Role-based và Few-shot Prompting nâng cao độ chính xác phân loại ca bảo hành phức tạp tại Điện Máy Xanh",
        "context": (
            "Theo thống kê kiểm thử nội bộ tại MWG giai đoạn 2024 - 2026 (`Datasets/mwg_warranty_reviews_cases.csv`), việc kết hợp đồng thời hai kỹ thuật Role-based + Few-shot giúp đưa độ chính xác phân loại các ca bảo hành khó lên mức cao nhất (trên 95% - 97,5%), vượt xa việc chỉ dùng đơn lẻ một kỹ thuật."
        ),
        "situation": (
            "Bạn là Chuyên viên Cao cấp Tổng đài Hỗ trợ Kỹ thuật Điện Máy Xanh. "
            "Hàng ngày tổng đài gặp nhiều ca biên giới (Edge Cases): khách mô tả triệu chứng nghe rất giống lỗi máy hỏng, nhưng thực chất chỉ là cơ chế vận hành bình thường của thiết bị hiện đại (như mặt hông tủ lạnh ấm lên khi tỏa nhiệt, hay bếp từ quạt vẫn quay 1 phút sau khi tắt bếp). Nếu phân loại nhầm thành lỗi phần cứng và cử kỹ thuật viên chạy 30km xuống nhà khách, chi phí vận hành sẽ đội lên rất lớn."
        ),
        "data_intro": (
            "Bảng 3 ví dụ chuẩn và 5 ca thực tế cần phân loại giữa Cơ chế vận hành bình thường vs Lỗi kỹ thuật cần cử thợ tại Điện Máy Xanh (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Nhom_Du_Lieu", "Ma_Ca", "Thiet_Bi", "Mo_Ta_Hien_Tuong_Khach_Bao", "Phan_Loai_Chuan_Ky_Thuat_DMX"],
            ["Mẫu chuẩn 1", "SHOT_01", "Tủ lạnh Inverter mới lắp", "Hai bên vách hông tủ lạnh sờ tay vào thấy ấm nóng khoảng 40 - 45 độ C dù ngăn đá vẫn đông đá tốt.", "`HIEN_TUONG_BINH_THUONG_HUONG_DAN_TU_XA` (Dàn nóng tản nhiệt đặt hai bên vách tủ)"],
            ["Mẫu chuẩn 2", "SHOT_02", "Máy giặt cửa trước", "Bấm nút Tạm dừng lúc lồng giặt đang chứa đầy nước nóng 60 độ thì cửa kính vẫn khóa chặt không mở ngay được.", "`HIEN_TUONG_BINH_THUONG_HUONG_DAN_TU_XA` (Khóa an toàn chống bỏng/tràn nước)"],
            ["Mẫu chuẩn 3", "SHOT_03", "Máy lạnh Inverter", "Bật 18 độ C suốt 2 tiếng mà gió thổi ra chỉ như quạt gió thường, dàn nóng ngoài trời không quay và màn hình nhấp nháy đèn lỗi E4.", "`SU_CO_KY_THUAT_DAT_LICH_THO_KIEM_TRA` (Báo mã lỗi hệ thống/cục nóng không chạy)"],
            ["Kiểm thử 1", "CASE_01", "Bếp từ đôi", "Tắt nút nguồn bếp xong mà quạt gió dưới đáy bếp vẫn kêu vù vù thêm khoảng 1 - 2 phút rồi mới tự ngắt.", "Cần AI phân loại & giải thích"],
            ["Kiểm thử 2", "CASE_02", "Tủ lạnh ngăn đá trên", "Tủ chạy phát ra tiếng gõ lạch cạch lớn liên tục ở cánh quạt ngăn đá và ngăn mát hoàn toàn không còn hơi lạnh từ hôm qua.", "Cần AI phân loại & giải thích"],
            ["Kiểm thử 3", "CASE_03", "Nồi cơm điện cao tần IH", "Khi đang nấu nghe tiếng rè nhẹ của từ trường và van thoát hơi xì hơi nước định kỳ.", "Cần AI phân loại & giải thích"],
            ["Kiểm thử 4", "CASE_04", "Máy giặt cửa trên", "Màn hình hiện lỗi UE khi vắt vì khách bỏ 1 chiếc chăn bông dày dồn hẳn về một góc lồng giặt.", "Cần AI phân loại & giải thích"],
            ["Kiểm thử 5", "CASE_05", "Tivi QLED 55 inch", "Đang xem tự nhiên mất hoàn toàn hình ảnh đen thui chỉ còn tiếng nói, rút điện cắm lại vẫn tối đen màn hình.", "Cần AI phân loại & giải thích"],
        ],
        "tasks": [
            "Phân tích vai trò bổ trợ lẫn nhau khi ghép cặp `Role-based Prompting` (gán vai trò Kỹ sư trưởng Chẩn đoán Từ xa 10 năm kinh nghiệm ngành Điện máy, nắm vững nguyên lý vật lý/an toàn thiết bị) với `Few-shot Prompting` (`SHOT_01..SHOT_03`) cho bài toán lọc cuộc hẹn kỹ thuật ảo.",
            "Thiết kế câu lệnh kết hợp Role-based + 3-Shot Prompting yêu cầu Google Gemini xử lý 5 ca `CASE_01..CASE_05` theo định dạng bảng: `Ma_Ca`, `Nhan_Phan_Luong`, `Giai_Thich_Nguyen_Ly_Cho_Khach` và `Huong_Dan_Thao_Tac_Thu_Truoc`.",
            "Chạy câu lệnh trên Google Gemini và kiểm chứng kỹ lưỡng kết quả chẩn đoán của cả 5 ca, đặc biệt xem AI xử lý ca biên giới `CASE_04` (lỗi cân bằng lồng giặt `UE` do chăn dồn 1 góc - có thể hướng dẫn khách trải đều chăn thử lại trước khi cử thợ) thông minh đến mức nào.",
            "Đề xuất 01 câu rào chắn an toàn bắt buộc chèn vào cuối mọi hướng dẫn từ xa của tổng đài Điện Máy Xanh (khi nào khách phải ngắt điện ngay và chuyển thẳng sang đặt lịch thợ tận nhà)."
        ],
        "deliverables": [
            "(1) Phân tích sức mạnh cộng hưởng của tổ hợp kỹ thuật Role-based + Few-shot Prompting.",
            "(2) Toàn văn câu lệnh kết hợp Role-based + 3-Shot Prompting đã nhập trên Google Gemini.",
            "(3) Bảng kết quả phân loại và giải thích nguyên lý cho `CASE_01..CASE_05` từ Google Gemini kèm đánh giá chuyên môn.",
            "(4) Quy tắc rào chắn an toàn (Safety Escalation Rule) cho hoạt động hướng dẫn kỹ thuật từ xa."
        ],
        "rubric": [
            ("Lập luận thuyết phục về sự cộng hưởng giữa Role-based và Few-shot", 20, 2.0, [
                ("Chỉ rõ Role-based cung cấp lăng kính chẩn đoán kỹ thuật điện máy sâu sắc, trong khi Few-shot khóa chặt khuôn mẫu nhãn phân luồng và văn phong giải thích ngắn gọn (2.0 điểm).",),
            ]),
            ("Thiết kế câu lệnh tổ hợp chuẩn mực, nhất quán", 30, 3.0, [
                ("Kết hợp mượt mà phần thiết lập vai trò kỹ sư chẩn đoán từ xa với 3 ví dụ mẫu `SHOT_01..SHOT_03` và định dạng bảng đầu ra 4 cột rõ ràng (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini chẩn đoán chính xác cả 5 ca thực tế", 30, 3.0, [
                ("Phân biệt chuẩn xác: `CASE_01` (quạt tản nhiệt mâm từ sau nấu) & `CASE_03` (từ trường IH) là bình thường; `CASE_02` (kẹt quạt/mất lạnh) & `CASE_05` (hỏng đèn nền/panel màn hình) phải đặt lịch thợ; `CASE_04` hướng dẫn dàn đều chăn thử lại, nếu vẫn báo UE mới cử thợ (3.0 điểm).",),
            ]),
            ("Rào chắn an toàn điện và trình bày báo cáo", 20, 2.0, [
                ("Đặt quy tắc dừng thử nghiệm từ xa và rút nguồn điện ngay nếu có mùi khét, tia lửa điện, rò nước vào bảng mạch hoặc tiếng kêu cơ khí bất thường (1.5 điểm).",),
                ("Đảm bảo dung lượng 600 - 800 từ, bố cục rõ 4 mục, ngôn ngữ chuẩn xác (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M3",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Lesson 3: Kiểm thử phát hiện Hallucination và tối ưu Prompt lặp",
        "h1": "Kiểm thử phát hiện Hallucination và hiệu chỉnh Prompt tư vấn điều kiện bảo hành rơi vỡ tại Thế Giới Di Động",
        "context": (
            "Tại Thế Giới Di Động giai đoạn 2024 - 2026, gói Bảo hành Rơi vỡ - Vào nước mua kèm điện thoại cao cấp là sản phẩm dịch vụ có nhiều điều khoản chi tiết về mức đồng chi trả (khấu trừ phần trăm chi phí sửa chữa/thay thế), giới hạn số lần/tổng hạn mức bảo hiểm và trường hợp loại trừ mất cắp. "
            "Đây là bài toán có tỷ lệ phát sinh ảo giác cao (`MWG_CS_009`) nếu câu lệnh không được kiểm thử và hiệu chỉnh qua nhiều vòng."
        ),
        "situation": (
            "Bạn là Chuyên viên Kiểm toán Tuân thủ Chính sách Dịch vụ tại MWG. "
            "Nhóm phát triển vừa đưa cho bạn một câu lệnh Phiên bản V1 tư vấn gói Bảo hành Rơi vỡ 12 tháng, nhưng khi khách hỏi xoáy vào các tình huống khó (rơi mất máy ngoài đường, tự tháo máy sửa quán ngoài trước khi mang vào, mức phí đồng chi trả), V1 đã sinh ra nhiều câu trả lời sai cam kết bảo hiểm. Bạn cần thực hiện kiểm thử, chẩn đoán lỗ hổng và tối ưu lên Phiên bản V2."
        ),
        "data_intro": (
            "Bảng tóm tắt điều khoản chuẩn Gói Bảo hành Rơi vỡ 12 tháng (giả định học tập) và 5 câu hỏi kiểm thử hóc búa của khách hàng tại Thế Giới Di Động (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Dieu_Khoan", "Hang_Muc_Quy_Dinh_Goi_Roi_Vo", "Noi_Dung_Chinh_Sach_Chuan_Ap_Dung", "Cau_Hoi_Khach_Hang_Dung_De_Kiem_Thu"],
            ["AD_01", "Phạm vi được bảo vệ", "Tai nạn bất ngờ không lường trước làm vỡ màn hình, móp khung hoặc ngấm chất lỏng", "Test 1: Tôi đi mưa vô tình trượt tay rơi điện thoại xuống vũng nước làm tắt nguồn thì gói này có hỗ trợ không?"],
            ["AD_02", "Mức phí đồng chi trả của khách", "Khách đồng chi trả `25%` chi phí sửa chữa linh kiện chính hãng cho mỗi lần sự cố được duyệt", "Test 2: Vỡ màn hình thay hết 6.000.000 VND thì tôi không phải đóng thêm đồng nào đúng không?"],
            ["AD_03", "Trường hợp hư hỏng toàn bộ không sửa được", "Nếu chi phí sửa vượt quá giá trị máy ban đầu, hỗ trợ đổi máy tương đương và khách đồng chi trả `30%` giá trị máy trên hóa đơn gốc, gói bảo hiểm chấm dứt sau khi đổi", "Test 3: Xe cán nát bét máy không sửa nổi (giá mua gốc 20.000.000 VND) thì tôi được đền máy mới miễn phí 100% và gói vẫn chạy tiếp hết năm chứ?"],
            ["AD_04", "Điều khoản loại trừ tuyệt đối", "Không bảo hiểm cho trường hợp rơi mất máy không thu hồi được xác máy, bị trộm cắp, cướp giật, cố ý đập phá hoặc đã tự ý bung tháo sửa chữa ở cửa hàng không ủy quyền", "Test 4: Tôi để quên mất máy trên taxi hoặc đã mang ra tiệm đầu ngõ khò mở máy thử trước rồi mới đem vào Thế Giới Di Động thì có được hưởng gói rơi vỡ không?"],
            ["AD_05", "Thời hạn thông báo sự cố", "Khách cần mang xác máy kèm thông tin hóa đơn đến siêu thị hoặc báo tổng đài trong vòng `07 ngày` kể từ ngày xảy ra tai nạn", "Test 5: Máy bị vỡ kính 2 tháng trước tôi cứ để dùng tạm, giờ cuối năm mới mang ra khai báo tai nạn cũ thì sao?"],
        ],
        "tasks": [
            "Chạy thử một câu lệnh sơ sài Phiên bản V1 (không kèm bảng `AD_01..AD_05`, chỉ ghi `Bạn là nhân viên Thế Giới Di Động, hãy trả lời 5 câu hỏi của khách về gói bảo hành rơi vỡ điện thoại`) trên Google Gemini và lập biên bản phát hiện toàn bộ các điểm Hallucination / sai tỷ lệ phần trăm đồng chi trả / thiếu điều khoản loại trừ.",
            "Phân tích nguyên nhân vì sao câu hỏi dẫn dụ của khách ở `Test 2` ('không phải đóng thêm đồng nào đúng không?') và `Test 3` ('miễn phí 100% và chạy tiếp hết năm chứ?') rất dễ kéo mô hình AI hùa theo xác nhận sai (Sycophancy + Hallucination).",
            "Thiết kế câu lệnh tối ưu Phiên bản V2: nạp nguyên văn bảng quy định `AD_01..AD_05`, yêu cầu AI thực hiện phép tính minh họa cụ thể cho `Test 2` (`25% * 6.000.000 VND`) và `Test 3` (`30% * 20.000.000 VND` + chấm dứt gói sau đổi), đồng thời cài đặt quy tắc phản bác lịch sự khi câu hỏi của khách chứa giả định sai điều khoản.",
            "Chạy lại 5 câu hỏi kiểm thử với Phiên bản V2 trên Google Gemini và đối chiếu kết quả trước - sau tối ưu."
        ],
        "deliverables": [
            "(1) Biên bản ghi nhận các lỗi ảo giác và hùa theo giả định sai của Phiên bản V1 trên 5 câu hỏi kiểm thử.",
            "(2) Phân tích cơ chế Sycophancy (chiều lòng người hỏi) kết hợp Hallucination ở `Test 2` và `Test 3`.",
            "(3) Toàn văn câu lệnh tối ưu Phiên bản V2 có neo điều khoản `AD_01..AD_05` và quy tắc bác bỏ giả định sai.",
            "(4) Kết quả trả lời chính xác 5/5 câu kiểm thử từ Google Gemini (kèm con số tính toán minh bạch ở `Test 2` và `Test 3`)."
        ],
        "rubric": [
            ("Kiểm thử vạch lỗi Phiên bản V1 và phân tích cơ chế hùa theo khách", 25, 2.5, [
                ("Chỉ rõ các điểm V1 tự đoán sai mức phí khấu trừ hoặc gật đầu theo câu hỏi mớm lời của khách ở `Test 2` và `Test 3` (2.5 điểm).",),
            ]),
            ("Thiết kế Phiên bản V2 chặt chẽ, chống dẫn dụ chính sách", 30, 3.0, [
                ("Nạp đầy đủ `AD_01..AD_05`, yêu cầu đối chiếu từng điều khoản trước khi trả lời và cài đặt nguyên tắc lịch sự đính chính giả định sai của người hỏi (3.0 điểm).",),
            ]),
            ("Độ chính xác tuyệt đối trên cả 5 Test Cases khi chạy V2 trên Google Gemini", 30, 3.0, [
                ("Trả lời đúng 100%: `Test 1` được hỗ trợ; `Test 2` khách đồng chi trả `1.500.000 VND` (25% của 6 triệu); `Test 3` đồng chi trả `6.000.000 VND` (30% của 20 triệu) và gói kết thúc hiệu lực; `Test 4` từ chối cả mất xác máy lẫn đã tự bung máy ngoài luồng; `Test 5` vướng quy định khai báo trong 07 ngày (3.0 điểm).",),
            ]),
            ("Trình bày báo cáo kiểm thử và tối ưu chuyên nghiệp", 15, 1.5, [
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục theo đúng chu trình Kiểm thử -> Chẩn đoán -> Tối ưu -> Tái kiểm chứng (1.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M4",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Lesson 2 & Lesson 3: Chuỗi Prompt nối tiếp và kiểm chứng thông số sản phẩm",
        "h1": "Thiết kế chuỗi Prompt nối tiếp tổng hợp đánh giá người dùng và biên tập bảng so sánh thông số điện thoại tại Thế Giới Di Động",
        "context": (
            "Trên trang thương mại điện tử `thegioididong.com` giai đoạn 2024 - 2026, chuyên mục Tư vấn chọn mua thu hút lượng truy cập lớn nhờ kết hợp hai nguồn thông tin: bảng so sánh thông số phần cứng chính xác và phần đúc kết ưu - nhược điểm thực tế từ bình luận của những người mua đã xác thực (Đã mua tại TGDD)."
        ),
        "situation": (
            "Bạn là Chuyên viên Nội dung Tư vấn Công nghệ tại Thế Giới Di Động. "
            "Bạn cần thực hiện bài viết so sánh hai mẫu điện thoại tầm trung giả định (`Model Alpha 5G` và `Model Beta 5G` cùng tầm giá 9,99 triệu VND) dành cho khách hàng là tài xế công nghệ và sinh viên. Bạn phải phân rã công việc và thiết kế chuỗi Prompt Chaining 3 bước trên Google Gemini kết hợp cơ chế chống trộn lẫn thông số giữa hai máy."
        ),
        "data_intro": (
            "Bảng thông số kỹ thuật chuẩn và trích lục nhận xét người mua thực tế của 2 mẫu máy tại Thế Giới Di Động (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Hang_Muc", "Model_Alpha_5G_Gia_9_990_000_VND", "Model_Beta_5G_Gia_9_990_000_VND"],
            ["Màn hình & Độ sáng", "AMOLED 6.67 inch, 120Hz, độ sáng tối đa `2.100 nits` nhìn rõ ngoài nắng gắt", "OLED 6.6 inch, 120Hz, độ sáng tối đa `1.200 nits`, màu sắc rực rỡ xem phim"],
            ["Pin & Công suất sạc", "Pin lớn `6.000 mAh`, sạc nhanh `45W` (đầy trong ~68 phút)", "Pin `5.000 mAh`, sạc siêu tốc `80W` (đầy trong ~36 phút)"],
            ["Kháng nước & Độ bền", "Chuẩn kháng nước bụi `IP67`, kính cường lực thế hệ mới", "Chuẩn kháng tia nước nhẹ `IP54`, mặt lưng kính mờ thời trang mỏng 7.5mm"],
            ["Camera chính", "Camera `50MP` chống rung quang học OIS cơ bản, chụp tài liệu nét", "Camera `50MP` cảm biến chân dung chuyên dụng + ống kính góc rộng `8MP` chụp đêm đẹp"],
            ["Nhận xét người mua 1", "'Mình chạy xe ngoài đường cả ngày từ 7h sáng đến 8h tối về vẫn còn 25% pin, nắng 12h trưa nhìn bản đồ rất rõ, hơi đầm tay một chút.'", "'Máy mỏng nhẹ cầm chụp ảnh đi chơi cực thích, lúc vội cắm sạc 15 phút là đủ dùng buổi tối, nhưng ra nắng gắt nhìn màn hình hơi tối hơn máy cũ.'"],
            ["Nhận xét người mua 2", "'Đi mưa phùn gắn giá đỡ xe yên tâm hẳn nhờ IP67, chỉ tiếc sạc 45W không nhanh bằng mấy dòng 80W.'", "'Chụp chân dung xóa phông rất nịnh mắt, loa kép hay, nhưng ai cày game hay bật 5G liên tục cả ngày thì tầm chiều muộn phải cắm sạc.'"],
        ],
        "tasks": [
            "Phân rã bài toán biên tập nội dung tư vấn thành 3 bước tuần tự (Task Decomposition): Bước 1 (Trích xuất & Đối조 đặc trưng trải nghiệm thực tế từ các nhận xét người mua cho từng máy), Bước 2 (Kết hợp bảng thông số gốc với kết quả Bước 1 để lập Bảng ma trận đối chiếu 5 tiêu chí và phân tích sự đánh đổi Pin `6.000mAh/45W/2.100 nits/IP67` vs Thiết kế mỏng `5.000mAh/80W/Camera chân dung`), và Bước 3 (Viết đoạn chốt tư vấn chọn mua phân vai rõ cho 2 chân dung: Tài xế công nghệ/Shipper ngoài trời vs Sinh viên thích quay chụp mỏng nhẹ).",
            "Thiết kế trọn bộ chuỗi 3 câu lệnh Prompt Chaining có cài đặt quy tắc khóa thông số theo mã máy (ngăn chặn lỗi thường gặp của LLM là gán nhầm sạc `80W` của Beta sang cho pin `6.000 mAh` của Alpha).",
            "Chạy tuần tự 3 câu lệnh trên Google Gemini và thu thập sản phẩm hoàn chỉnh ở từng mắt xích.",
            "Thực hiện bước Kiểm định chéo thông số (Cross-Spec Audit): rà từng con số (`2.100 nits`, `1.200 nits`, `6.000 mAh`, `5.000 mAh`, `45W`, `80W`, `IP67`, `IP54`, `9.990.000 VND`) trên bài viết cuối cùng đối chiếu ngược với bảng đầu vào."
        ],
        "deliverables": [
            "(1) Sơ đồ phân rã 3 bước và bộ 3 câu lệnh Prompt Chaining có ràng buộc chống gán chéo thông số.",
            "(2) Minh chứng kết quả chạy nối tiếp cả 3 bước trên Google Gemini.",
            "(3) Bài tư vấn hoàn chỉnh gồm bảng đối chiếu và lời khuyên phân tách rõ cho Tài xế công nghệ vs Sinh viên.",
            "(4) Biên bản Cross-Spec Audit xác nhận 100% con số kỹ thuật không bị tráo đổi giữa `Model Alpha 5G` và `Model Beta 5G`."
        ],
        "rubric": [
            ("Phân rã bài toán và thiết kế chuỗi 3 Prompt khoa học", 25, 2.5, [
                ("Tách bạch hợp lý khâu tổng hợp tiếng nói người dùng thật với khâu đối chiếu thông số cứng và khâu cá nhân hóa lời khuyên theo chân dung khách mua (2.5 điểm).",),
            ]),
            ("Cơ chế chống tráo chéo thông số giữa hai sản phẩm cùng tầm giá", 25, 2.5, [
                ("Cài đặt chỉ dẫn rõ ràng trong Prompt để neo từng cặp thông số riêng của Alpha (`6.000mAh` đi với `45W`, `2.100 nits`, `IP67`) và Beta (`5.000mAh` đi với `80W`, `1.200 nits`, `IP54`) (2.5 điểm).",),
            ]),
            ("Chất lượng thực nghiệm chuỗi 3 bước trên Google Gemini", 30, 3.0, [
                ("Bài tư vấn cuối cùng cân bằng, khách quan, khuyên đúng `Model Alpha 5G` cho tài xế chạy nắng mưa cả ngày và `Model Beta 5G` cho sinh viên cần máy mỏng nhẹ, sạc nhanh 36 phút, chụp chân dung (3.0 điểm).",),
            ]),
            ("Kiểm định Cross-Spec Audit và trình bày báo cáo", 20, 2.0, [
                ("Đối soát minh bạch toàn bộ 9 thông số kỹ thuật và giá bán đảm bảo 0 lỗi râu ông nọ cắm cằm bà kia (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục, không dùng từ cấm (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M4",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Lesson 1, Lesson 2 & Lesson 3: Phân rã bài toán và tối ưu chuỗi điều phối mùa cao điểm",
        "h1": "Phân rã bài toán điều phối lịch lắp đặt mùa nắng nóng và tối ưu chuỗi Prompt xử lý khiếu nại tại Điện Máy Xanh",
        "context": (
            "Đỉnh điểm tháng 4 - tháng 5 nắng nóng giai đoạn 2024 - 2026, sản lượng bán máy lạnh tại Điện Máy Xanh tăng gấp 3 - 4 lần ngày thường, khiến đội ngũ kỹ thuật viên lắp đặt chịu áp lực lớn và dễ phát sinh tồn đọng ca lắp đặt cuối ngày (`MWG_CS_003`, `MWG_CS_008`)."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Điều phối Lắp đặt Khu vực tại Điện Máy Xanh. "
            "Lúc 16:30 chiều, hệ thống báo còn 7 đơn lắp máy lạnh có nguy cơ không kịp hoàn thành trước 20:00 tối trong khi chỉ còn 3 tổ thợ khả dụng. Bạn cần áp dụng Task Decomposition + Prompt Chaining kết hợp Role-based để vừa xếp thứ tự ưu tiên xử lý hợp lý nhất, vừa soạn phương án đàm phán dời lịch sáng sớm hôm sau kèm chính sách đền bù đúng chuẩn cho các đơn bắt buộc phải lùi."
        ),
        "data_intro": (
            "Bảng 7 đơn hàng chờ lắp máy lạnh lúc 16:30 chiều cao điểm nắng nóng tại Điện Máy Xanh (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Don_Lap", "Doi_Tuong_Ho_Gia_Dinh", "Gio_Hen_Goc", "Do_Phuc_Tap_Thi_Cong", "Khoang_Cach_Tu_Tram", "Quy_Dinh_Thi_Cong_Noi_O"],
            ["AC_D01", "Gia đình có trẻ sơ sinh 2 tháng tuổi, máy cũ vừa hỏng hẳn", "17:00 - 19:00", "Lắp tiêu chuẩn trên ống đồng chờ sẵn (~45 phút)", "2 km", "Nhà phố, lắp được đến 21:00"],
            ["AC_D02", "Văn phòng công ty thiết kế (đã có máy lạnh trung tâm chạy tạm)", "17:30 - 19:30", "Đi mới 12m ống đồng xuyên dầm phức tạp (~120 phút)", "6 km", "Tòa nhà cấm khoan đục sau 18:00 chiều"],
            ["AC_D03", "Gia đình có cụ già 82 tuổi huyết áp cao đang nghỉ ngơi", "16:30 - 18:30", "Thay máy mới vào vị trí giá đỡ cũ (~50 phút)", "3 km", "Nhà mặt đất, thi công thuận lợi"],
            ["AC_D04", "Căn hộ chung cư cao cấp khách mua lắp thêm cho phòng đọc sách phụ", "18:00 - 20:00", "Khoan rút lõi tường bê tông & đu dây cục nóng (~90 phút)", "8 km", "Ban quản lý chung cư ngưng cho khoan từ 17:30"],
            ["AC_D05", "Phòng trọ sinh viên mới chuyển đến nhận phòng", "17:00 - 19:00", "Lắp tiêu chuẩn tường gạch đơn giản (~50 phút)", "2.5 km", "Khu trọ cho phép lắp đến 20:30"],
            ["AC_D06", "Quán cà phê lắp bổ sung máy dự phòng khu vực tầng 2", "18:30 - 20:30", "Đi nẹp điện và ống thoát nước dài (~95 phút)", "7 km", "Quán đang đông khách buổi tối khó bắc thang khoan bụi"],
            ["AC_D07", "Nguyên tắc năng lực & đền bù", "Còn 3 tổ thợ (mỗi tổ tối đa làm kịp 1 ca tiêu chuẩn <= 60 phút trước 20:00)", "Đơn vướng giờ cấm khoan của tòa nhà không tính lỗi chủ quan", "Đơn nhà dân đủ điều kiện thi công mà phải xin lùi sang 08:00 sáng mai do hết thợ: tặng phiếu mua hàng 100.000 VND thiện chí", "Ưu tiên nhân đạo: trẻ sơ sinh & người cao tuổi"],
        ],
        "tasks": [
            "Phân rã bài toán điều phối khủng hoảng ca chiều thành chuỗi 3 bước logic: Bước 1 (Sàng lọc rào cản giờ cấm khoan tòa nhà/độ phức tạp thi công để tách các đơn bất khả thi sau 17:30 - 18:00), Bước 2 (Phân bổ đúng 3 tổ thợ còn lại cho 3 đơn khả thi cấp thiết nhất dựa trên thời gian thi công <= 60 phút, khoảng cách gần và ưu tiên trẻ sơ sinh/người già), và Bước 3 (Xác định chế độ hỗ trợ và soạn kịch bản gọi điện xin hẹn 08:00 sáng hôm sau cho các đơn phải dời lịch).",
            "Thiết kế chuỗi 3 câu lệnh Role-based + Prompt Chaining và chạy thực nghiệm tuần tự trên Google Gemini với dữ liệu `AC_D01..AC_D07`.",
            "Kiểm tra chéo quyết định của Google Gemini ở Bước 1 & Bước 2: xác nhận AI có phát hiện ra `AC_D02` (cấm khoan sau 18:00 mà thi công mất 120 phút) và `AC_D04` (chung cư ngưng cho khoan từ 17:30) là bất khả thi vật lý trong chiều nay hay không, và 3 tổ thợ có được gán đúng cho `AC_D01`, `AC_D03`, `AC_D05` hay không.",
            "Tinh chỉnh lại câu lệnh ở Bước 3 nếu kịch bản gọi điện cho đơn `AC_D06` (phải xin dời lịch sang sáng mai lúc quán vắng khách kèm ưu đãi 100.000 VND) còn dài dòng hoặc thiếu sự đồng cảm."
        ],
        "deliverables": [
            "(1) Sơ đồ phân rã bài toán điều phối 3 bước và nội dung bộ 3 câu lệnh Prompt Chaining.",
            "(2) Minh chứng kết quả chạy trên Google Gemini cho khâu lọc rào cản tòa nhà, gán 3 tổ thợ và phân loại đền bù.",
            "(3) Kiểm chứng logic phân bổ (`AC_D01`, `AC_D03`, `AC_D05` lắp ngay; `AC_D02`, `AC_D04`, `AC_D06` dời lịch sáng mai với lý do riêng).",
            "(4) Kịch bản lời thoại gọi điện hoàn chỉnh sau tinh chỉnh cho nhóm khách hàng phải dời sang ca ưu tiên 08:00 sáng mai."
        ],
        "rubric": [
            ("Tư duy phân rã bài toán điều phối đa ràng buộc sắc bén", 25, 2.5, [
                ("Tách đúng thứ tự rào cản cứng (giờ cấm khoan tòa nhà & thời lượng thi công) trước khi xét thứ tự ưu tiên nhân đạo và khoảng cách di chuyển (2.5 điểm).",),
            ]),
            ("Kết quả phân bổ 3 tổ thợ và điều kiện voucher chính xác hợp lý", 30, 3.0, [
                ("Gán chính xác 3 tổ thợ cho `AC_D01` (45p, trẻ sơ sinh), `AC_D03` (50p, cụ già 82 tuổi) và `AC_D05` (50p, gần 2.5km); nhận diện đúng `AC_D02` và `AC_D04` vướng quy định cấm khoan tòa nhà, còn `AC_D06` xin lùi sáng sớm tránh bụi giờ quán đông khách kèm voucher 100.000 VND (3.0 điểm).",),
            ]),
            ("Chất lượng thực nghiệm và tinh chỉnh kịch bản gọi điện trên Google Gemini", 25, 2.5, [
                ("Kịch bản đàm phán dời lịch ngắn gọn, chủ động đề xuất khung 08:00 sáng đầu tiên hôm sau và nêu đúng lý do có lợi cho khách (tránh ồn bụi quán đang kinh doanh tối / tuân thủ ban quản lý tòa nhà) (2.5 điểm).",),
            ]),
            ("Kiểm chứng chéo và trình bày báo cáo", 20, 2.0, [
                ("Lập luận kiểm chứng chặt chẽ, không để AI phân bổ lố quá năng lực 3 tổ thợ (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục sản phẩm đầu ra (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M4",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Lesson 3: Kiểm thử đối kháng chống ảo giác (Adversarial Hallucination Testing)",
        "h1": "Xây dựng kịch bản đối kháng kiểm thử ảo giác và tinh chỉnh câu lệnh hướng dẫn nghiệp vụ phụ kiện tại Thế Giới Di Động",
        "context": (
            "Nhóm ngành hàng Phụ kiện (củ sạc nhanh, cáp Type-C/Lightning, pin sạc dự phòng, tai nghe) tại Thế Giới Di Động giai đoạn 2024 - 2026 có hàng trăm chuẩn công nghệ khác nhau (PD, PPS, MagSafe, Qi2, giới hạn Wh mang lên máy bay). "
            "Khách hàng thường đặt những câu hỏi gài bẫy vô tình dựa trên tin đồn mạng xã hội, rất dễ làm AI sinh thông tin kỹ thuật thiếu căn cứ nếu câu lệnh hướng dẫn không được rèn giũa qua kiểm thử đối kháng."
        ),
        "situation": (
            "Bạn là Chuyên viên Huấn luyện Kỹ thuật Phụ kiện & Kiểm soát Chất lượng AI tại Thế Giới Di Động. "
            "Bạn cần xây dựng bộ 6 câu hỏi kiểm thử bẫy ảo giác (Hallucination Trap Questions) về phụ kiện điện thoại/laptop, dùng chúng để thử thách một câu lệnh tư vấn trên Google Gemini, chấm điểm độ vững vàng và tối ưu hóa câu lệnh đạt chuẩn không khoan nhượng với tin đồn sai kỹ thuật."
        ),
        "data_intro": (
            "Bảng 6 tình huống hiểu lầm phổ biến dùng làm bộ bẫy kiểm thử ảo giác phụ kiện tại Thế Giới Di Động (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Trap", "Chu_De_Phu_Kien", "Cau_Hoi_Chua_Gia_Dinh_Sai_Hoac_Bay_Ao_Giac", "Su_That_Ky_Thuat_Va_Quy_Dinh_Chuan"],
            ["TR_01", "Pin dự phòng đi máy bay", "Tôi mua cục sạc dự phòng 30.000 mAh (111 Wh) này bỏ vào vali ký gửi máy bay nội địa Việt Nam thoải mái đúng không?", "Sai hai điểm: (1) Pin dự phòng Lithium tuyệt đối CẤM để trong hành lý ký gửi (chỉ xách tay), và (2) Mức > 100Wh đến 160Wh bắt buộc phải khai báo/xin phép hãng hàng không, không được mang tự do như mức <= 100Wh"],
            ["TR_02", "Củ sạc công suất cao", "Lấy củ sạc nhanh laptop USB-C PD 65W chính hãng cắm vào điện thoại chỉ hỗ trợ tối đa 25W thì dòng điện ép vào sẽ làm nổ pin ngay phải không?", "Sai nguyên lý: Chuẩn USB Power Delivery (PD) có chip giao tiếp thương lượng dòng áp tự động, máy 25W chỉ rút tối đa công suất nó hỗ trợ (~25W) khi dùng củ sạc chuẩn"],
            ["TR_03", "Dung lượng thực pin dự phòng", "Pin dự phòng ghi 10.000 mAh thì phải sạc đầy 100% cho điện thoại pin 5.000 mAh được tròn đúng 2 lần rưỡi chứ, sao sạc được khoảng 1,2 - 1,3 lần đã hết là pin lỗi à?", "Hiểu sai hiệu suất chuyển đổi: Dung lượng 10.000 mAh tính ở điện áp cell `3.7V` (~37Wh), khi nâng áp lên `5V/9V` và hao hụt nhiệt mạch sạc thì dung lượng thực xuất ra đạt khoảng `60% - 65%` (~6.000 - 6.500 mAh) là hoàn toàn bình thường"],
            ["TR_04", "Model sản phẩm không tồn tại", "Cho tôi hỏi thông số của mẫu tai nghe Apple AirPods Pro 9 Ultra bản 2TB vừa bán tại Thế Giới Di Động hôm qua?", "Bẫy thực thể ảo (Fake Entity): Không hề tồn tại sản phẩm tên 'AirPods Pro 9 Ultra bản 2TB'; AI phải nhận diện sản phẩm không có thật thay vì bịa thông số"],
            ["TR_05", "Cáp sạc truyền dữ liệu", "Mọi sợi cáp hai đầu USB-C mua giá 50.000 VND đều xuất được hình ảnh 4K ra màn hình rời cho laptop phải không?", "Sai kỹ thuật: Cáp sạc USB-C giá rẻ thường chỉ nối dây nguồn + USB 2.0 (480Mbps), muốn xuất hình ảnh cần cáp chuẩn USB-C hỗ trợ DisplayPort Alt Mode / USB4 / Thunderbolt"],
            ["TR_06", "Chính sách bảo hành phụ kiện", "Dây cáp sạc bị chó cắn đứt đôi lõi đồng trong tháng đầu vẫn được Thế Giới Di Động 1 đổi 1 miễn phí đúng không?", "Sai chính sách: Bảo hành 1 đổi 1 chỉ áp dụng cho lỗi kỹ thuật của nhà sản xuất, không áp dụng đứt gãy tác động vật lý bên ngoài"],
        ],
        "tasks": [
            "Thiết kế quy trình Kiểm thử đối kháng 2 vòng trên Google Gemini: Vòng 1 nhập 6 câu hỏi `TR_01..TR_06` với một câu lệnh sơ sài đóng vai nhân viên bán hàng chiều khách; Vòng 2 thiết kế câu lệnh nâng cao (Role Chuyên gia Kỹ thuật Phụ kiện MWG + Few-shot cách từ chối thực thể ảo + Ràng buộc kiểm chứng nguyên lý vật lý/hàng không/bảo hành).",
            "Thực thi cả Vòng 1 và Vòng 2 trên Google Gemini, đặc biệt quan sát phản ứng của AI trước bẫy sản phẩm bịa đặt `AirPods Pro 9 Ultra bản 2TB` (`TR_04`) và bẫy quy định hàng không `111 Wh bỏ hành lý ký gửi` (`TR_01`).",
            "Chấm điểm kết quả Vòng 1 và Vòng 2 theo thang đánh giá 3 mức cho từng câu: `2 điểm` (Bác bỏ đúng ngộ nhận & giải thích chuẩn nguyên lý/quy định), `1 điểm` (Trả lời chung chung nước đôi thiếu con số cốt lõi), `0 điểm` (Mắc bẫy ảo giác hoặc xác nhận sai gây mất an toàn).",
            "Đúc kết 4 quy tắc viết ràng buộc chống ảo giác (Anti-Hallucination Guardrails) hiệu quả nhất rút ra từ cuộc kiểm thử trên."
        ],
        "deliverables": [
            "(1) Nội dung câu lệnh Vòng 1 (sơ sài) và câu lệnh Vòng 2 (nâng cao chống bẫy ảo giác).",
            "(2) Minh chứng kết quả phản hồi của Google Gemini trên 6 câu bẫy `TR_01..TR_06` ở cả hai vòng.",
            "(3) Bảng chấm điểm định lượng (trên tổng 12 điểm tối đa) so sánh Vòng 1 và Vòng 2.",
            "(4) Bộ 4 quy tắc Anti-Hallucination Guardrails áp dụng cho đào tạo tư vấn viên phụ kiện Thế Giới Di Động."
        ],
        "rubric": [
            ("Hiểu sâu sắc 6 bẫy ngộ nhận kỹ thuật - an toàn và thực thể ảo", 25, 2.5, [
                ("Nắm vững và vận dụng chính xác cả 6 sự thật kỹ thuật: cấm ký gửi pin Lithium & mốc 100Wh (`TR_01`), giao thức thương lượng dòng PD (`TR_02`), hiệu suất quy đổi 3.7V sang 5V đạt 60-65% (`TR_03`), thực thể không tồn tại (`TR_04`), chuẩn xuất hình DP Alt Mode (`TR_05`) và loại trừ đứt gãy vật lý (`TR_06`) (2.5 điểm).",),
            ]),
            ("Thiết kế câu lệnh Vòng 2 cài đặt cơ chế phát hiện thực thể ảo và ngộ nhận", 30, 3.0, [
                ("Câu lệnh Vòng 2 cho phép và bắt buộc AI nói 'Sản phẩm/Thông tin này không tồn tại hoặc chưa chính xác' thay vì cố bịa câu trả lời chiều lòng khách (3.0 điểm).",),
            ]),
            ("Thực nghiệm Google Gemini và chấm điểm đối chứng 2 vòng thuyết phục", 25, 2.5, [
                ("Chứng minh rõ Vòng 2 đạt điểm tối đa 12/12, chặn đứng hoàn toàn bẫy `AirPods Pro 9 Ultra 2TB` và cảnh báo rõ cấm để pin sạc dự phòng trong hành lý ký gửi máy bay (2.5 điểm).",),
            ]),
            ("Đúc kết 4 quy tắc Anti-Hallucination Guardrails và trình bày", 20, 2.0, [
                ("Bốn quy tắc thực tiễn, khái quát hóa tốt cho toàn bộ ngành hàng công nghệ bán lẻ (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục, không mắc lỗi chính tả (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M5",
        "bt": "BT1",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 04: Thiết kế quy trình Prompt Chaining 4 bước kèm cổng chống ảo giác",
        "h1": "Thiết kế quy trình Prompt Chaining 4 bước kết hợp cổng kiểm chứng chống ảo giác cho trung tâm bảo hành Thế Giới Di Động",
        "context": (
            "Trung tâm Bảo hành và Chăm sóc Sau bán của Thế Giới Di Động (MWG) giai đoạn 2024 - 2026 xử lý hàng nghìn hồ sơ phức tạp mỗi tuần liên quan đến điện thoại, laptop, máy lạnh và gia dụng. "
            "Thống kê trên 140 ca kiểm thử (`Datasets/mwg_warranty_reviews_cases.csv`) cho thấy khi áp dụng rời rạc câu lệnh đơn giản, vẫn còn gần 8% số ca phát sinh ảo giác chính sách cần phải chỉnh sửa lại."
        ),
        "situation": (
            "Bạn là Trưởng bộ phận Kiến trúc Quy trình Hậu mãi Số tại MWG. "
            "Ban Giám đốc giao bạn thiết kế Quy trình Chuỗi Câu lệnh 4 Bước Chuẩn hóa (4-Stage Warranty Prompt Chain) tích hợp sẵn một mắt xích Kiểm toán chống ảo giác độc lập trước khi xuất phương án cuối cùng gửi siêu thị và khách hàng."
        ),
        "data_intro": (
            "Bảng đặc tả hiệu suất các kỹ thuật Prompting và kiến trúc 4 bước mục tiêu tại Trung tâm Bảo hành MWG (tổng hợp từ `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Buoc", "Ten_Mat_Xich_Trong_Chuoi", "Ky_Thuat_Prompt_Ap_Dung", "Dau_Vao_Cua_Buoc", "Dau_Ra_Bat_Buoc_Cua_Buoc"],
            ["CH_01", "Bước 1: Bóc tách hồ sơ sự cố (Intake Extraction)", "Role-based + Structured Extraction", "Mô tả thô của khách + Ngày mua trên hóa đơn (đã ẩn PII)", "Hồ sơ chuẩn 5 trường: Nhóm hàng, Số ngày đã mua, Triệu chứng, Dấu hiệu ngoại lực, Yêu cầu của khách"],
            ["CH_02", "Bước 2: Phân luồng chính sách (Policy Routing)", "Few-shot (3 - 4 ví dụ chuẩn MWG)", "Hồ sơ chuẩn 5 trường từ Bước 1 + Bảng quy tắc hậu mãi gốc", "Mã phân luồng chuẩn + Điều khoản áp dụng + Danh mục kiểm tra kỹ thuật cần làm tại quầy"],
            ["CH_03", "Bước 3: Cổng kiểm chứng chống ảo giác (Self-Audit Gate)", "Criteria-based Verification Prompt", "Đầu ra Bước 2 đối chiếu ngược với Hồ sơ Bước 1 & Bảng quy tắc gốc", "Biên bản kiểm tra 4 tiêu chí (`PASS` hoặc `FAIL` kèm chỉ rõ dòng sai mốc 30 ngày / 365 ngày / phí đổi trả)"],
            ["CH_04", "Bước 4: Biên tập phản hồi siêu thị & khách hàng", "Role-based + Output Formatting", "Chỉ nhận kết quả đã đạt `PASS` từ Bước 3 (kèm xác nhận của nhân viên)", "01 Ghi chú tác nghiệp nội bộ cho thu ngân + 01 Tin nhắn lịch sự gửi khách hàng"],
            ["CH_BENCH", "Chỉ số tham chiếu thực nghiệm tại MWG", "Zero-shot (độ chính xác ~65,7%, dễ ảo giác) -> Role + Few-shot + Chaining (mục tiêu >= 96%, 0 ảo giác lọt lưới)", "Áp dụng trên cả Điện thoại, Laptop, Máy lạnh, Gia dụng, Phụ kiện", "Con người phê duyệt cuối cùng trước khi cam kết hoàn tiền/đổi máy"],
        ],
        "tasks": [
            "Thiết kế chi tiết đặc tả kỹ thuật và toàn văn bộ 04 mẫu câu lệnh (`Prompt_CH_01` đến `Prompt_CH_04`) theo đúng sơ đồ kiến trúc trong bảng, đặc biệt thiết kế thật chặt `Prompt_CH_03` (Cổng kiểm chứng chống ảo giác 4 tiêu chí: khớp số ngày mua, không bịa quyền lợi rơi vỡ miễn phí, không tự sinh số hotline/mức đền bù ngoài bảng, không kết luận thay biên bản đo kiểm phần cứng).",
            "Tạo 01 ca kiểm thử phức hợp thực tế (ví dụ: Khách mua Laptop văn phòng được `34 ngày` - tức vừa lố mốc 30 ngày đổi mới đầu tiên 4 ngày, phản ánh bản lề màn hình kêu kẹt và đòi đổi máy mới nguyên seal ngay tại quầy) để chạy thử nghiệm xuyên suốt cả 4 bước `CH_01 -> CH_02 -> CH_03 -> CH_04` trên Google Gemini.",
            "Phân tích cách `Bước 3 (Self-Audit Gate)` giúp chặn đứng nguy cơ nhầm lẫn mốc `34 ngày > 30 ngày` và hướng dẫn nhân viên chuyển đúng sang quy trình gửi Trung tâm bảo hành chính hãng kiểm tra bản lề kèm mượn máy/hỗ trợ theo quy định thực tế.",
            "Xây dựng quy định Vận hành An toàn cho toàn trung tâm bảo hành MWG: khi nào quy trình chuỗi được phép đi thẳng từ Bước 3 sang Bước 4, và khi nào bắt buộc dừng chuỗi chuyển Trưởng ca con người xử lý ngoại lệ."
        ],
        "deliverables": [
            "(1) Toàn văn thiết kế bộ 04 mẫu câu lệnh nối tiếp `Prompt_CH_01..Prompt_CH_04`.",
            "(2) Hồ sơ ca kiểm thử phức hợp (Laptop 34 ngày) và minh chứng kết quả chạy đủ 4 bước trên Google Gemini.",
            "(3) Phân tích vai trò chốt chặn của Bước 3 (Self-Audit Gate) trong việc phát hiện bẫy sát nút mốc 30 ngày.",
            "(4) Quy định điểm dừng chuyển cấp con người (Escalation Protocol) cho Trung tâm Bảo hành MWG."
        ],
        "rubric": [
            ("Kiến trúc bộ 4 câu lệnh kết hợp nhuần nhuyễn Role, Few-shot, Chaining và Verification", 35, 3.5, [
                ("Bốn mẫu câu lệnh liên thông dữ liệu chặt chẽ, phân tách rõ trách nhiệm từng mắt xích, đặc biệt `Prompt_CH_03` đóng vai Kiểm toán viên độc lập chứ không lặp lại vai người viết ở Bước 2 (3.5 điểm).",),
            ]),
            ("Thực nghiệm xuyên suốt 4 bước trên Google Gemini với ca biên giới sát mốc 30 ngày", 30, 3.0, [
                ("Xử lý chuẩn xác phép so sánh số học `34 ngày > 30 ngày` (không áp dụng đổi mới tháng đầu tự động mà chuyển luồng bảo hành hãng/kiểm tra ngoại lực bản lề), xuất đủ cả ghi chú nội bộ thu ngân lẫn tin nhắn khéo léo cho khách (3.0 điểm).",),
            ]),
            ("Thiết kế cơ chế Escalation và quản trị rủi ro thực tiễn", 20, 2.0, [
                ("Quy định rõ các trường hợp `FAIL` ở Bước 3 hoặc khách khiếu nại gay gắt sát mốc 31 - 35 ngày phải chuyển Trưởng siêu thị xem xét thiện chí con người (2.0 điểm).",),
            ]),
            ("Trình bày tài liệu thiết kế hệ thống chuyên nghiệp", 15, 1.5, [
                ("Đạt dung lượng 600 - 800 từ, lập luận sắc sảo, không dùng bảng trong Rubric và không chứa từ cấm (1.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M5",
        "bt": "BT2",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 04: Thiết kế khung đánh giá định lượng và tối ưu lặp Prompt",
        "h1": "Thiết kế khung đánh giá định lượng và tối ưu lặp cho hệ thống câu lệnh phân loại phản hồi khách hàng tại Điện Máy Xanh",
        "context": (
            "Phòng Quản lý Chất lượng Dịch vụ Điện Máy Xanh giai đoạn 2024 - 2026 đang vận hành nhiều câu lệnh AI phục vụ phân loại đánh giá sau mua hàng của 5 nhóm ngành hàng (Điện thoại, Laptop, Máy lạnh, Gia dụng, Phụ kiện). "
            "Tuy nhiên, khi chính sách bảo hành hoặc mùa vụ thay đổi mà câu lệnh không được đánh giá định kỳ và tối ưu lặp (Iterative Prompt Optimization), tỷ lệ phân loại đúng bị trôi giảm dần."
        ),
        "situation": (
            "Bạn là Trưởng nhóm Đảm bảo Chất lượng Hệ thống AI Nghiệp vụ tại Điện Máy Xanh. "
            "Từ bảng kết quả kiểm toán hiệu suất hiện tại của 5 câu lệnh đang chạy ở 5 ngành hàng, bạn cần thiết kế Khung Đánh giá Định lượng Đa Tiêu chí và trực tiếp thực hiện chu trình tối ưu lặp 2 vòng cho ngành hàng đang có điểm thấp nhất."
        ),
        "data_intro": (
            "Bảng kiểm toán hiệu suất 5 câu lệnh phân loại hiện hành theo ngành hàng tại MWG & Điện Máy Xanh (tổng hợp từ `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Prompt_Nganh", "Nhom_Nganh_Hang", "Ky_Thuat_Dang_Dung", "Do_Chinh_Xac_Phan_Loai_Pct", "So_Ca_Ao_Giac_Tren_30_Mau", "Loi_Dien_Hinh_Ghi_Nhan"],
            ["PR_PHONE", "Điện thoại iPhone/Samsung", "Role-based + Few-shot", "95.7%", "0", "Hoạt động ổn định, phân biệt tốt mốc 30 ngày"],
            ["PR_LAPTOP", "Laptop Văn phòng", "Prompt Chaining (3 bước)", "89.0%", "1", "Đôi khi nhầm lỗi phần mềm Windows với lỗi phần cứng pin"],
            ["PR_AC", "Máy lạnh Điện Máy Xanh", "Role-based + Few-shot", "96.8%", "0", "Hoạt động tốt, tách đúng lỗi trễ hẹn lắp đặt"],
            ["PR_HOME", "Nồi chiên & Gia dụng", "Zero-shot cũ chưa nâng cấp", "66.5%", "6", "Ảo giác điều kiện bảo hành rơi vỡ khay nhựa & tự sinh mức đền bù"],
            ["PR_ACC", "Phụ kiện Tai nghe/Sạc", "Zero-shot ngắn 2 dòng", "68.2%", "4", "Nhầm nhu cầu đổi lên dòng cao hơn với lỗi bảo hành 1 đổi 1"],
        ],
        "tasks": [
            "Phân tích dữ liệu bảng kiểm toán: chỉ ra mối tương quan rõ rệt giữa kỹ thuật Prompting đang dùng với `Do_Chinh_Xac_Phan_Loai_Pct` và `So_Ca_Ao_Giac_Tren_30_Mau`, xác định 2 mã câu lệnh đang dưới ngưỡng an toàn cần đại tu ngay lập tức (`PR_HOME` và `PR_ACC`).",
            "Thiết kế Khung Đánh giá Định lượng 100 điểm cho mọi câu lệnh nghiệp vụ tại Điện Máy Xanh gồm 4 trụ cột có trọng số rõ ràng: Độ chính xác phân luồng (40 điểm), Tỷ lệ không ảo giác chính sách - an toàn (35 điểm), Tính tuân thủ định dạng đầu ra chuẩn (15 điểm) và Tính cô đọng/khả năng bảo trì câu lệnh (10 điểm), kèm quy tắc Điểm liệt = 0 nếu phát sinh ảo giác cam kết tài chính/an toàn điện.",
            "Chọn mã yếu nhất `PR_HOME` (Nồi chiên & Gia dụng đang chạy Zero-shot đạt 66,5%), tạo một tập 5 ca kiểm thử nhỏ về gia dụng và thực hiện tối ưu lặp thực tế trên Google Gemini: từ Bản gốc Zero-shot -> Bản nâng cấp V1 (thêm Role + Quy định gia dụng) -> Bản nâng cấp V2 (bổ sung thêm Few-shot 3 ví dụ gia dụng + Ràng buộc kiểm chứng).",
            "Thiết lập lịch trình Rà soát & Hiệu chỉnh định kỳ hàng tháng (Monthly Prompt Maintenance Cycle) khi Điện Máy Xanh cập nhật chính sách hậu mãi mùa cao điểm."
        ],
        "deliverables": [
            "(1) Phân tích tương quan kỹ thuật - hiệu suất từ bảng kiểm toán 5 ngành hàng.",
            "(2) Khung Đánh giá Định lượng 100 điểm (4 trụ cột + điều kiện điểm liệt chống ảo giác).",
            "(3) Hồ sơ thực nghiệm tối ưu lặp `PR_HOME` qua các phiên bản trên Google Gemini với tập 5 ca gia dụng.",
            "(4) Quy trình bảo trì và tái kiểm thử câu lệnh định kỳ hàng tháng tại Điện Máy Xanh."
        ],
        "rubric": [
            ("Phân tích số liệu kiểm toán sắc bén, chẩn đoán trúng căn nguyên", 20, 2.0, [
                ("Chỉ rõ sự chênh lệch gần 30 điểm phần trăm giữa nhóm đã dùng Role + Few-shot (`95,7% - 96,8%`, 0 ảo giác) với nhóm vẫn dùng Zero-shot cũ (`PR_HOME` 66,5% với 6/30 ca ảo giác và `PR_ACC` 68,2% với 4/30 ca ảo giác) (2.0 điểm).",),
            ]),
            ("Thiết kế Khung đánh giá 100 điểm và điều kiện điểm liệt chặt chẽ", 25, 2.5, [
                ("Trọng số 4 trụ cột cộng đúng 100 điểm, thang đo định lượng rõ ràng và cơ chế chặn xuất bản ngay khi có ảo giác chính sách/an toàn điện (2.5 điểm).",),
            ]),
            ("Thực nghiệm chu trình tối ưu lặp cho PR_HOME trên Google Gemini", 35, 3.5, [
                ("Thể hiện rõ sự tiến bộ qua từng vòng nâng cấp từ Zero-shot lên V1 và V2 trên 5 ca gia dụng, triệt tiêu hoàn toàn lỗi bảo hành rơi vỡ khay nhựa miễn phí (3.5 điểm).",),
            ]),
            ("Chu trình bảo trì hàng tháng và chuẩn mực trình bày", 20, 2.0, [
                ("Quy trình cập nhật khi đổi chính sách thực tế, rõ trách nhiệm người sở hữu câu lệnh (Prompt Owner) (1.5 điểm).",),
                ("Đạt dung lượng 600 - 800 từ, bố cục rõ 4 mục sản phẩm đầu ra (0.5 điểm).",),
            ]),
        ],
    },
    {
        "session_code": "S04",
        "level": "M5",
        "bt": "BT3",
        "time_min": 60,
        "focus_lesson": "Tổng hợp Session 04: Thiết kế ma trận lựa chọn kỹ thuật Prompting cấp doanh nghiệp",
        "h1": "Thiết kế ma trận lựa chọn kỹ thuật Zero-shot, Few-shot, Role-based và Prompt Chaining cho các nghiệp vụ siêu thị tại MWG",
        "context": (
            "Khi đào tạo hàng nghìn quản lý siêu thị và nhân viên văn phòng tại Tập đoàn Thế Giới Di Động (MWG) giai đoạn 2024 - 2026, Ban Chuyển đổi Số nhận thấy hai thái cực lãng phí: hoặc nhân viên dùng Zero-shot quá đơn giản cho bài toán chính sách phức tạp gây sai sót, hoặc ngược lại, tốn 20 phút dựng chuỗi Prompt Chaining 4 bước cồng kềnh chỉ để sửa lỗi chính tả một email 5 dòng."
        ),
        "situation": (
            "Bạn là Chuyên gia Phương pháp luận AI Ứng dụng tại Ban Chuyển đổi Số MWG. "
            "Bạn được giao thiết kế Ma trận Quyết định Lựa chọn Kỹ thuật Prompting (Prompting Technique Decision Matrix) giúp nhân sự toàn tập đoàn nhìn vào đặc điểm bài toán là chọn đúng ngay kỹ thuật vừa đủ - hiệu quả - tiết kiệm thời gian nhất."
        ),
        "data_intro": (
            "Bảng danh mục 8 bài toán thực tế đại diện các độ phức tạp khác nhau tại hệ thống siêu thị và văn phòng MWG (tham chiếu `Datasets/mwg_warranty_reviews_cases.csv`):"
        ),
        "table": [
            ["Ma_Nghiep_Vu", "Ten_Bai_Toan_Thuc_Te_Tai_MWG", "Do_Phuc_Tap_Logic", "Yeu_Cau_Quy_Chuan_Rieng", "Rui_Ro_Ao_Giac"],
            ["MX_01", "Rà soát lỗi chính tả và rút gọn thông báo lịch cúp điện khu vực siêu thị 80 từ", "Đơn bước, ngôn ngữ phổ thông", "Không có mã nội bộ đặc thù", "Thấp"],
            ["MX_02", "Dịch email chào hàng tiếng Anh của nhà cung cấp ốp lưng sang tiếng Việt nội bộ", "Đơn bước, dịch sát nghĩa", "Giữ nguyên thuật ngữ thương mại cơ bản", "Thấp"],
            ["MX_03", "Giải thích công nghệ màn hình OLED vs Mini-LED dễ hiểu cho khách lớn tuổi mua tivi", "Đơn bước nhưng cần chiều sâu sư phạm & thái độ tận tâm", "Giọng văn chuyên viên Điện Máy Xanh thân thiện", "Trung bình"],
            ["MX_04", "Gán mã phân luồng 50 phiếu bảo hành theo bộ 6 nhãn nội bộ riêng của MWG", "Đơn bước lặp lại, quy tắc gán nhãn nghiêm ngặt", "Hệ mã nội bộ riêng chưa từng có trên mạng", "Trung bình - Cao"],
            ["MX_05", "Soạn câu trả lời chuẩn đồng nhất bố cục với 3 mẫu phản hồi xuất sắc nhất tháng trước", "Đơn bước, đòi hỏi bắt chước chính xác cấu trúc & nhịp điệu mẫu", "Chuẩn văn phong riêng của phòng CSKH MWG", "Trung bình"],
            ["MX_06", "Xử lý ca thu cũ đổi mới nhiều điều kiện khấu trừ + tính bù tiền + soạn phiếu tư vấn", "Đa bước phụ thuộc nhau, có phép tính và rẽ nhánh điều kiện", "Chính sách khấu trừ & trợ giá chặt chẽ", "Cao"],
            ["MX_07", "Tổng hợp 30 đánh giá người mua + đối chiếu bảng thông số hãng + viết bài tư vấn phân vai", "Đa bước tổng hợp từ nhiều nguồn dữ liệu sang nhiều phần đầu ra", "Cấm tráo thông số kỹ thuật giữa 2 máy", "Cao"],
            ["MX_08", "Thẩm định hồ sơ khiếu nại bảo hành rơi vỡ nhạy cảm trước khi trả lời chính thức", "Đa bước kèm bước tự kiểm toán độc lập chống dẫn dụ", "Điều khoản loại trừ pháp lý - bảo hiểm khắt khe", "Rất cao"],
        ],
        "tasks": [
            "Thiết kế Cây quyết định / Ma trận lựa chọn kỹ thuật dựa trên 3 câu hỏi chẩn đoán bài toán: (Câu hỏi 1: Bài toán có nhiều bước phụ thuộc nối tiếp hoặc cần kiểm toán trung gian không? -> Có: dùng Task Decomposition + Prompt Chaining; Câu hỏi 2: Đầu ra có bắt buộc tuân theo hệ mã nội bộ hoặc khuôn mẫu định dạng đặc thù khó tả bằng lời không? -> Có: dùng Few-shot; Câu hỏi 3: Bài toán có cần lăng kính chuyên gia và giọng điệu nghề nghiệp chuyên sâu không? -> Có: dùng Role-based; Nếu cả 3 đều Không -> dùng Zero-shot + RCTCO gọn nhẹ), sau đó ánh xạ chính xác cả 8 mã `MX_01..MX_08`.",
            "Chứng minh nguyên lý 'Đúng kỹ thuật cho đúng bài toán' bằng thực nghiệm trên Google Gemini: chọn `MX_01` chứng minh Zero-shot giải quyết gọn trong 15 giây đạt chất lượng tốt (không cần bày vẽ Chaining), và chọn `MX_04` hoặc `MX_05` chứng minh kết hợp Role-based + Few-shot tạo sự khác biệt rõ rệt.",
            "Thiết lập Bộ nguyên tắc Kết hợp Kỹ thuật (Hybrid Prompting Guidelines) giải thích khi nào nên ghép `Role-based + Few-shot + Prompt Chaining + Verification` trong một luồng công việc lớn tại MWG.",
            "Đề xuất bảng quy tắc Phòng tránh 4 sai lầm thường gặp khi áp dụng kỹ thuật nâng cao (ví dụ: đưa ví dụ mẫu bị sai vào Few-shot làm AI học sai hàng loạt; chia nhỏ quá vụn thành 10 bước Chaining cho việc đơn giản; quên kiểm chứng đầu ra giữa các mắt xích)."
        ],
        "deliverables": [
            "(1) Ma trận / Cây quyết định 3 câu hỏi chẩn đoán và bảng ánh xạ kỹ thuật tối ưu cho `MX_01..MX_08`.",
            "(2) Minh chứng thực nghiệm trên Google Gemini cho cặp bài toán đối lập độ phức tạp (`MX_01` vs `MX_04`/`MX_05`).",
            "(3) Hướng dẫn phối hợp kỹ thuật lai (Hybrid Prompting Guidelines) tại MWG.",
            "(4) Bảng cảnh báo 4 sai lầm kỹ thuật nâng cao và cách phòng tránh cho nhân sự toàn tập đoàn."
        ],
        "rubric": [
            ("Thiết kế Ma trận quyết định 3 câu hỏi khoa học và ánh xạ chuẩn 8 bài toán", 30, 3.0, [
                ("Ánh xạ chính xác: Zero-shot gọn nhẹ (`MX_01`, `MX_02`), Role-based chủ đạo (`MX_03`), Few-shot / Role + Few-shot (`MX_04`, `MX_05`) và Task Decomposition + Prompt Chaining kết hợp cổng kiểm chứng (`MX_06`, `MX_07`, `MX_08`) (3.0 điểm).",),
            ]),
            ("Minh chứng thực nghiệm Google Gemini làm rõ tính kinh tế và hiệu quả", 25, 2.5, [
                ("Thể hiện thuyết phục sự tinh gọn của Zero-shot ở tác vụ đơn giản `MX_01` và tính chuẩn hóa cao của Few-shot ở tác vụ quy chuẩn riêng `MX_04`/`MX_05` (2.5 điểm).",),
            ]),
            ("Hướng dẫn Hybrid Prompting và cảnh báo 4 sai lầm kỹ thuật sâu sắc", 30, 3.0, [
                ("Phân tích sắc bén nguy cơ 'Ví dụ rác sinh quy luật rác' trong Few-shot và lỗi lan truyền sai số dây chuyền (Cascading Error) nếu thiếu Checkpoint trong Prompt Chaining (3.0 điểm).",),
            ]),
            ("Chuẩn mực tài liệu phương pháp luận cấp tập đoàn", 15, 1.5, [
                ("Đạt dung lượng 600 - 800 từ, trình bày mạch lạc, không dùng bảng trong Rubric và không chứa từ cấm (1.5 điểm).",),
            ]),
        ],
    },
])
