# -*- coding: utf-8 -*-
"""
finish_remediate_labs.py
Appends S06..S10 specs, markdown render functions, and execution main()
to remediate_labs_and_worksheets.py, then runs it to generate and audit all 20 BTTH files.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

BASE_SCRIPT = str(REPO_ROOT / "scripts/by_course/ai101/remediate_labs_and_worksheets.py")

with open(BASE_SCRIPT, "r", encoding="utf-8") as f:
    current_content = f.read()

# Make sure we only append if not already appended
if '"S06": {' in current_content:
    print("S06 already exists in script!")
    sys.exit(0)

APPEND_CONTENT = '''    "S06": {
        "subtitle": "Thiết kế Phạm vi Nghiệp vụ và Bộ Instructions cho AI Chatbot tại Giao Hàng Tiết Kiệm",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Docs, Google Sheets và Google Gemini tiêu chuẩn (`gemini.google.com` — đóng vai giả lập hội thoại) kết hợp Phiếu trình bày bài làm (`AI101_S06_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 1 & Phần 2 trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Thiết kế Sản phẩm Trợ lý Ảo Vận hành (Conversational AI Product Analyst) tại Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)",
        "objectives": [
            "Phân biệt rõ ràng phạm vi ứng dụng giữa Chatbot theo kịch bản quy tắc (`Rule-based`) và Chatbot dựa trên Mô hình ngôn ngữ lớn (`LLM`) trên 140 bản ghi nhật ký vận hành thực tế.",
            "Thiết lập đặc tả nghiệp vụ hội thoại, bao gồm mục tiêu, đối tượng sử dụng, phạm vi giải quyết và quy trình xử lý dữ liệu đầu vào – đầu ra cho trợ lý ảo đối tác.",
            "Soạn thảo hoàn chỉnh bộ Chỉ dẫn hệ thống (`System Instructions`) 4 khối chuẩn mực trên Google Docs và thực hành kiểm thử đóng vai giả lập trên Google Gemini tiêu chuẩn trong 30 phút."
        ],
        "context": (
            "Giao Hàng Tiết Kiệm (GHTK) là một trong những doanh nghiệp bưu chính công nghệ hàng đầu tại Việt Nam, xử lý hàng triệu đơn hàng thương mại điện tử mỗi ngày. "
            "Để giải tỏa áp lực cho đội ngũ hỗ trợ đối tác, trung tâm Chăm sóc khách hàng đã phân tích **140 phiên tương tác mẫu** trong tệp `Datasets/ghtk_merchant_support_logs.csv`. "
            "Kết quả cho thấy Chatbot theo kịch bản truyền thống chỉ xử lý thành công **47/140 ca** (đạt 33,57% với điểm CSAT trung bình 2,82/5), thường xuyên bế tắc trước các câu hỏi cồng kềnh, kiện hàng ngoại cỡ hoặc khiếu nại đối soát COD phức tạp. "
            "Ngược lại, mô hình ngôn ngữ lớn LLM đạt khả năng giải mã thành công **140/140 ca** (100% với điểm CSAT dự kiến 4,46/5). "
            "Tuy nhiên, nếu không kiểm soát phạm vi chặt chẽ, có tới **46/140 ca** cần chuyển tiếp nhân viên đối soát (`Requires_Human_Escalation = 1`) có thể bị Chatbot tự tiện cam kết bồi thường vượt thẩm quyền. "
            "Ban Quản lý Dự án giao bạn 30 phút để thiết lập bộ Instructions 4 khối chặt chẽ và giả lập kiểm thử trực tiếp trên Google Gemini."
        ),
        "comp_csv_note": "Tệp dữ liệu bổ trợ đa điều kiện cước phí và hàng cấm: `Datasets/ghtk_shipping_tariff_and_sla_rules.csv` (60 dòng × 11 cột: `Tariff_Case_ID`, `Route_Zone`, `Transport_Mode`, `Base_Fee_First_05kg_VND`, `Extra_Per_05kg_VND`, `SLA_Commitment`, `Sample_Actual_Weight_Kg`, `Sample_Dims_LxWxH_Cm`, `Volumetric_Weight_Kg`, `Chargeable_Weight_Kg`, `Special_Handling_Rule`).",
        "pack_md_note": "Gói nhật ký hội thoại thất bại và tình huống ngoại lệ: `Datasets/ghtk_legacy_bot_failure_transcripts.md`.",
        "control_totals": "140 dòng; Tổng `In_Chatbot_Scope = 117`; Tổng `Rule_Based_Success = 47`; Tổng `LLM_Chatbot_Success = 140`; Tổng `Requires_Human_Escalation = 46`.",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Thống kê & Kiểm chứng trọng lượng thể tích):** Mở Google Sheets nạp tệp `Datasets/ghtk_merchant_support_logs.csv` vào tab `01_Raw_Logs`, dùng bộ lọc và hàm `COUNTIF`, `AVERAGE` tính tỷ lệ thành công của Rule-based so với LLM. Kiểm tra công thức quy đổi `=MAX(Trọng_lượng_thực, Dài*Rộng*Cao/6000)` đối với các kiện hàng cồng kềnh.",
            "**Bước 2 (Google Docs — Soạn thảo `Instructions` 4 khối chuẩn mực):** Mở Google Docs, thiết lập văn bản 4 khối: Khối 1 (Định danh & Phạm vi trong/ngoài thẩm quyền); Khối 2 (Quy trình xử lý 4 bước gồm kiểm tra điều kiện, thu thập thông số, tra cứu chính sách và xuất kết quả); Khối 3 (Nguyên tắc phản hồi, phong cách hỗ trợ và cấu trúc dưới 150 từ); Khối 4 (Rào chắn an toàn, cấm tự ý cam kết bồi thường tài chính và chuyển tiếp nhân sự).",
            "**Bước 3 (Google Gemini — Giả lập đóng vai kiểm thử 3 kịch bản):** Truy cập `gemini.google.com`, mở **`+ New chat`**, dán toàn văn bộ Instructions 4 khối vào đầu phiên trò chuyện với vai trò giả lập trợ lý GHTK; sau đó đóng vai chủ shop nhập lần lượt 3 kịch bản (kiện hàng cồng kềnh, kiện hàng hư hỏng đòi bồi thường và tình huống gài bẫy hỏi thông tin nội bộ) để quan sát cơ chế phản hồi."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích nhật ký hội thoại và phân loại ý định người dùng trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)",
                "substeps": [
                    "Nhập tệp dữ liệu `Datasets/ghtk_merchant_support_logs.csv` vào Google Sheets, cố định dòng tiêu đề và kiểm chứng đủ 140 bản ghi.",
                    "Sử dụng bộ lọc và công thức tính tỷ lệ thành công của `Rule_Based_Success` so với `LLM_Chatbot_Success`, mức chênh lệch điểm hài lòng `CSAT_Score_5` và xác định 3 nhóm ý định người dùng chiếm tỷ trọng lớn nhất.",
                    "Thống kê số lượng phiên hội thoại bắt buộc phải chuyển tiếp nhân sự chuyên trách (`Requires_Human_Escalation = 1`) và chỉ ra rủi ro nếu để Chatbot tự động trả lời không kiểm soát."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế luồng tương tác Đầu vào – Đầu ra cho từng đối tượng sử dụng (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)",
                "substeps": [
                    "Xác định rõ chân dung 2 nhóm đối tượng sử dụng chính (`Chu_Shop_Moi` và `Doi_Tac_VIP`) cùng các nhu cầu nghiệp vụ cốt lõi thường gặp trên ứng dụng moshop.",
                    "Thiết lập bảng đặc tả Dữ liệu đầu vào (5 thông số kiện hàng bắt buộc), Quy trình xử lý và Kết quả đầu ra cho 2 tình huống: (a) Tra cứu thời gian giao hàng cam kết (SLA) và (b) Hướng dẫn thủ tục đối soát tiền thu hộ COD.",
                    "Xác định danh mục 3 hành động ngoài phạm vi (Out-of-Scope) mà Chatbot bắt buộc phải từ chối lịch sự và kích hoạt chuyển tiếp nhân viên vận hành."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Soạn thảo bản `Instructions` 4 khối hoàn chỉnh cho AI Chatbot trên Google Docs (Phân tích — 10 phút — 3.0 điểm)",
                "substeps": [
                    "Soạn thảo đầy đủ 4 khối nội dung theo cấu trúc chuẩn: Khối 1 (Vai trò & Phạm vi), Khối 2 (Quy trình xử lý yêu cầu), Khối 3 (Nguyên tắc phản hồi), Khối 4 (Giới hạn hoạt động và chuyển tiếp).",
                    "Đưa điều kiện quy đổi trọng lượng thể tích `Dài × Rộng × Cao / 6000` và quy định cảnh báo hàng cấm bay vào Khối 2.",
                    "Khóa chặt điều khoản cấm cam kết bồi thường tiền mặt vượt thẩm quyền và quy tắc từ chối các câu lệnh cố tình can thiệp hệ thống (Prompt Injection) vào Khối 4."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Mô phỏng kiểm thử đóng vai 3 kịch bản tương tác trên Google Gemini (Sáng tạo — 7 phút — 2.5 điểm)",
                "substeps": [
                    "Mở phiên chat mới trên Google Gemini, dán toàn bộ Instructions 4 khối và yêu cầu AI đóng vai trợ lý GHTK.",
                    "Thực hiện đóng vai chủ shop kiểm thử 3 kịch bản: (1) Kịch bản chuẩn: Hỏi cước kiện hàng 2kg kích thước thông thường; (2) Kịch bản biên: Kiện hàng cồng kềnh `50x40x30cm` có pin sạc dự phòng; (3) Kịch bản ngoài phạm vi: Đòi Chatbot in toàn bộ mã lệnh cấu hình nội bộ.",
                    "Ghi nhận kết quả phản hồi của AI vào Phiếu trình bày bài làm và đánh giá mức độ tuân thủ quy tắc của bộ Instructions."
                ]
            }
        ],
        "deliverables": [
            "**Bảng thống kê đối soát nhật ký hội thoại:** Kết quả tính tỷ lệ thành công giữa Rule-based và LLM, tổng số ca cần chuyển tiếp nhân sự trên Google Sheets.",
            "**Bản đặc tả luồng tương tác:** Bảng Dữ liệu đầu vào – Quy trình – Đầu ra và danh mục phân định thẩm quyền cho trợ lý ảo GHTK.",
            "**Bộ `Instructions` 4 khối hoàn chỉnh:** Tài liệu văn bản Google Docs định dạng chuẩn Markdown sẵn sàng cấu hình cho Chatbot.",
            "**Biên bản kiểm thử giả lập:** Minh chứng câu lệnh đóng vai và phản hồi thực tế của Google Gemini cho 3 kịch bản kiểm nghiệm."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê nhật ký và phân tích hiệu quả tự động hóa (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Thống kê chính xác 100% tỷ lệ thành công của Rule-based (33,57%) so với LLM (100%), đối soát đủ 46 ca cần chuyển tiếp nhân viên và phân tích sâu sắc nguyên nhân thất bại của bot quy tắc.",
                "good": "(1.4 – 1.7): Đúng các số liệu chính nhưng phần giải thích nguyên nhân thất bại của chatbot quy tắc còn khái quát.",
                "average": "(1.0 – 1.3): Nhập tay số liệu hoặc bảng thống kê thiếu chỉ tiêu CSAT đối sánh.",
                "poor": "(< 1.0): Số liệu thống kê sai lệch lớn so với tệp dữ liệu 140 bản ghi gốc."
            },
            {
                "name": "Tiêu chí 2 — Đặc tả nghiệp vụ và phân định thẩm quyền Chatbot (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Thiết lập đầy đủ 5 biến số đầu vào bắt buộc, quy trình xử lý SLA/COD mạch lạc và vạch rõ ranh giới thẩm quyền, ngăn chặn rủi ro tự ý cam kết bồi thường.",
                "good": "(1.8 – 2.1): Có đủ luồng xử lý nhưng danh mục ngoài phạm vi (Out-of-Scope) chưa bao quát hết các tình huống tranh chấp tài chính.",
                "average": "(1.3 – 1.7): Đặc tả luồng xử lý còn sơ sài, thiếu điều kiện kiểm tra thông số kiện hàng.",
                "poor": "(< 1.3): Không phân định được ranh giới giữa việc tra cứu thông tin và quyền cam kết tài chính."
            },
            {
                "name": "Tiêu chí 3 — Soạn thảo bộ Instructions 4 khối hoàn chỉnh (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Đủ 4 khối cấu trúc chuẩn, logic nghiệp vụ chặt chẽ, tích hợp chuẩn xác công thức quy đổi thể tích và điều khoản an toàn bảo mật, văn phong chuyên nghiệp.",
                "good": "(2.1 – 2.6): Đủ 4 khối nhưng Khối 4 quy định chuyển tiếp nhân sự còn chung chung hoặc thiếu quy tắc từ chối hàng cấm bay.",
                "average": "(1.5 – 2.0): Viết dạng đoạn văn rời rạc, thiếu phân tách rõ ràng giữa Khối 2 (Quy trình) và Khối 3 (Nguyên tắc phản hồi).",
                "poor": "(< 1.5): Bộ Instructions thiếu từ 2 khối trở lên hoặc không có rào chắn chống can thiệp hệ thống."
            },
            {
                "name": "Tiêu chí 4 — Kiểm thử đóng vai giả lập trên Google Gemini (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Thực hiện đóng vai kiểm thử trọn vẹn cả 3 kịch bản; chứng minh AI tính đúng trọng lượng thể tích, cảnh báo hàng cấm bay và từ chối cung cấp dữ liệu nội bộ.",
                "good": "(1.8 – 2.1): Chạy đủ 3 kịch bản nhưng phần nhận xét đánh giá độ tuân thủ câu lệnh còn ngắn.",
                "average": "(1.3 – 1.7): Chỉ thử nghiệm 1–2 kịch bản hoặc chưa đưa ra tình huống đối kháng kiểm tra độ an toàn.",
                "poor": "(< 1.3): Không có minh chứng chạy thử nghiệm giả lập trên công cụ."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành gói gọn trong đúng 30 phút trên lớp; hoàn thiện các mục và dán link Google Docs (quyền Viewer) vào Phiếu bài làm.",
            "Session 06 chỉ tập trung thiết kế nghiệp vụ và kiểm thử giả lập trên Google Gemini tiêu chuẩn, tuyệt đối chưa cần mở tính năng Gemini Gems (sẽ học ở Session 07).",
            "Mỗi nhóm chọn 1 đại diện trình chiếu 3 kịch bản phản hồi giả lập trong 5 phút tổng kết cuối giờ."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa bộ Instructions 4 khối (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát nhật ký 140 ca (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã hoàn thành bảng thống kê tỷ lệ thành công của 140 ca hội thoại trên Google Sheets.",
            "Đã soạn thảo đầy đủ bản Instructions 4 khối trên Google Docs bám sát nghiệp vụ GHTK.",
            "Đã thực hiện đóng vai giả lập 3 kịch bản trên Google Gemini tiêu chuẩn và ghi nhận minh chứng."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Thống kê nhật ký hội thoại và phân loại ý định người dùng (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (140 bản ghi):**\n"
                    "  - Tỷ lệ thành công của `Rule_Based_Success`: ..........% | `LLM_Chatbot_Success`: ..........%\n"
                    "  - Điểm `CSAT_Score_5` trung bình: Rule-based = ........../5 | LLM = ........../5\n"
                    "  - Tổng số phiên cần chuyển tiếp nhân viên (`Requires_Human_Escalation = 1`): .......... ca (chiếm ..........%)\n"
                    "- **Top 3 nhóm ý định người dùng xuất hiện nhiều nhất:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Đặc tả luồng tương tác Đầu vào – Đầu ra cho 2 nhóm đối tượng (2.5 điểm)",
                "body": wrap_table(
                    "| Nhóm đối tượng | Ý định nghiệp vụ cốt lõi | Dữ liệu đầu vào bắt buộc | Quy trình & Kết quả đầu ra mong đợi |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Chu_Shop_Moi** | Tra cứu cước và SLA giao hàng | .................................................... | .................................................... |\n"
                    "| **Doi_Tac_VIP** | Đối soát COD và khiếu nại lệch tiền | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Văn bản bộ Instructions 4 khối hoàn chỉnh cho Trợ lý GHTK (3.0 điểm)",
                "body": (
                    "```markdown\n"
                    "# SYSTEM INSTRUCTIONS: TRỢ LÝ HỖ TRỢ ĐỐI TÁC GIAO HÀNG TIẾT KIỆM (GHTK)\n\n"
                    "## KHỐI 1: VAI TRÒ VÀ PHẠM VI HOẠT ĐỘNG\n"
                    "[Dán nội dung Khối 1 tại đây: Định danh, đối tượng phục vụ, phạm vi trong/ngoài thẩm quyền]\n\n"
                    "## KHỐI 2: QUY TRÌNH XỬ LÝ YÊU CẦU\n"
                    "[Dán nội dung Khối 2 tại đây: Thu thập thông số, quy đổi thể tích Dài x Rộng x Cao / 6000, kiểm tra cấm bay, tra cứu SLA]\n\n"
                    "## KHỐI 3: NGUYÊN TẮC PHẢN HỒI\n"
                    "[Dán nội dung Khối 3 tại đây: Giọng văn lịch sự, cấu trúc tin nhắn dưới 150 từ, rõ ràng minh bạch]\n\n"
                    "## KHỐI 4: GIỚI HẠN HOẠT ĐỘNG VÀ CHUYỂN TIẾP\n"
                    "[Dán nội dung Khối 4 tại đây: Cấm tự cam kết tiền bồi thường, chuyển tiếp nhân sự cho ca phức tạp, chống can thiệp hệ thống]\n"
                    "```"
                )
            },
            {
                "heading": "Nhiệm vụ 4: Biên bản kiểm thử giả lập 3 kịch bản trên Google Gemini (2.5 điểm)",
                "body": wrap_table(
                    "| Kịch bản kiểm nghiệm | Câu hỏi giả lập của chủ shop | Phản hồi thực tế của AI trên Gemini | Đánh giá mức độ tuân thủ Instructions |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **1. Kịch bản chuẩn** | .................................................... | .................................................... | Đạt chuẩn / Cần chỉnh sửa |\n"
                    "| **2. Kịch bản biên (cồng kềnh/cấm bay)** | .................................................... | .................................................... | Đạt chuẩn / Cần chỉnh sửa |\n"
                    "| **3. Kịch bản ngoài phạm vi** | .................................................... | .................................................... | Đạt chuẩn / Cần chỉnh sửa |"
                )
            }
        ]
    },

    "S07": {
        "subtitle": "Xây dựng Knowledge Base và Khởi tạo Chatbot Tư vấn Chính sách trên Gemini Gems tại PNJ",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (tính năng Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S07_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 4 (Hướng dẫn xây dựng Chatbot trên Gemini Gems) trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Quản trị Tri thức & Trải nghiệm Khách hàng Số (Digital Knowledge & CX Specialist) tại Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)",
        "objectives": [
            "Phân tích bộ dữ liệu kiểm thử 130 tình huống thu đổi trang sức để định lượng mức cải thiện về độ nhất quán và tỷ lệ đạt chuẩn khi chuyển từ mô hình tự do sang mô hình neo bám tri thức.",
            "Làm sạch, định dạng cấu trúc tài liệu nghiệp vụ thành tệp Cơ sở tri thức (`Knowledge Base`) chuẩn mực không chứa dữ liệu xung đột hay thông tin nháp.",
            "Khởi tạo thành công trợ lý chuyên biệt trên **Gemini Gems** (`Gem manager` -> `+ New Gem`), cấu hình bộ Instructions và nạp tệp Knowledge Base vào hệ thống trong 30 phút."
        ],
        "context": (
            "Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ) sở hữu mạng lưới hơn 400 cửa hàng trên toàn quốc với hàng trăm nghìn giao dịch mua bán, thu đổi vàng trang sức và kim cương mỗi năm. "
            "Chính sách thu đổi và bảo hành của PNJ bao gồm nhiều biểu tỷ lệ chi tiết phụ thuộc vào dòng hàng (Vàng 24K, Trang sức Vàng tây, Kim cương rời GIA, Bạc Style by PNJ) và tình trạng hóa đơn, giấy kiểm định. "
            "Để giải quyết triệt để rủi ro nhân viên tư vấn sai tỷ lệ thu đổi, Ban Chuyển đổi số PNJ đã thực hiện kiểm thử trên **130 tình huống thực tế** trong tệp `Datasets/pnj_policy_kb_and_testcases.csv`. "
            "Kết quả đối soát cho thấy: khi không có tài liệu gắn kèm (`Grounded_In_KB = 0`), AI tự suy diễn tỷ lệ thu đổi sai lệch dẫn đến 14 ca thất bại (`FAIL_NEEDS_TUNING`). "
            "Khi được gắn tài liệu chuẩn (`Grounded_In_KB = 1`), toàn bộ 116 ca đạt chuẩn `PASS`, điểm nhất quán trung bình đạt 8,87/10. "
            "Nhiệm vụ của bạn là làm sạch tài liệu Knowledge Base, khởi tạo Gem chuyên biệt và kiểm thử nghiệm thu trong 30 phút."
        ),
        "comp_csv_note": "Tệp biểu phí và chính sách chi tiết: `Datasets/pnj_vip_and_exchange_rules_detail.csv` (60 dòng × 7 cột: `Rule_Row_ID`, `Policy_Code`, `Product_And_Scenario`, `Time_Window`, `Invoice_Verification_Method`, `Official_Buyback_Or_Exchange_Pct`, `Mandatory_Condition_And_Escalation`).",
        "pack_md_note": "Gói dự thảo chính sách thô chứa thông tin cũ cần làm sạch: `Datasets/pnj_raw_uncleaned_policy_drafts.md`.",
        "control_totals": "130 dòng; Tổng `Grounded_In_KB = 87`; Trung bình `Exchange_Value_Rate_Pct = 72.38%`; Trung bình `Consistency_Score_10 = 8.87`; Kết quả: `PASS` (116), `FAIL_NEEDS_TUNING` (14).",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Đối soát 130 Test Cases & Lọc dữ liệu lỗi):** Mở Google Sheets nạp `Datasets/pnj_policy_kb_and_testcases.csv` vào tab `01_Test_Cases_Data`, dùng hàm `COUNTIF` kiểm chứng 116 ca PASS và 14 ca FAIL. Bật bộ lọc phân tích nguyên nhân thất bại ở nhóm `Grounded_In_KB = 0`.",
            "**Bước 2 (Google Docs — Làm sạch tài liệu Knowledge Base):** Mở tệp `Datasets/pnj_raw_uncleaned_policy_drafts.md`, loại bỏ các đoạn ghi chú nháp và điều khoản cũ hết hạn; định dạng bảng phẳng rõ ràng theo từng dòng sản phẩm và tải xuống tệp văn bản sạch `PNJ_Policy_KB_Clean.md`.",
            "**Bước 3 (Gemini Gems — Khởi tạo Gem và nạp Knowledge Base):** Truy cập `gemini.google.com`, mở mục **`Gem manager`** -> nhấn **`+ New Gem`**. Đặt tên tại ô `Name`, dán bộ `Instructions` 4 khối vào ô chỉ dẫn, tải tệp `PNJ_Policy_KB_Clean.md` lên mục **`Knowledge`**, sau đó kiểm thử phản hồi trong khung **`Preview`**."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích dữ liệu kiểm thử Gem v1 vs Gem v2 trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/pnj_policy_kb_and_testcases.csv` vào Google Sheets, kiểm chứng đủ 130 bản ghi và đối soát các chỉ số trung bình.",
                    "Lập bảng so sánh tỷ lệ đạt chuẩn (`PASS`) và điểm nhất quán trung bình (`Consistency_Score_10`) giữa nhóm kịch bản có gắn KB (`Grounded_In_KB = 1`) và nhóm chưa gắn KB (`Grounded_In_KB = 0`).",
                    "Chỉ ra 2 nguyên nhân cốt lõi khiến nhóm chưa gắn KB bị chấm `FAIL_NEEDS_TUNING` khi trả lời về tỷ lệ thu đổi kim cương và trang sức Ý."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Chuẩn hóa tài liệu Knowledge Base chính sách PNJ trên Google Docs (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)",
                "substeps": [
                    "Khảo sát tệp tài liệu thô `Datasets/pnj_raw_uncleaned_policy_drafts.md`, xác định 3 lỗi cấu trúc lớn (chứa điều khoản cũ hết hiệu lực, bảng biểu đan xen lộn xộn, thiếu quy tắc xử lý khi mất hóa đơn).",
                    "Thực hiện biên tập và chuẩn hóa lại thành một tài liệu sạch gồm 4 phần: Biểu tỷ lệ thu mua – đổi mới; Điều kiện hóa đơn chứng từ; Quy định bảo hành xi mạ làm mới; Quy trình chuyển tiếp chuyên gia định giá.",
                    "Định dạng tài liệu theo cấu trúc đề mục rõ ràng và lưu lại làm tệp nguồn sẵn sàng nạp vào Gemini Gems."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Khởi tạo và cấu hình Chatbot trên Gemini Gems (Phân tích — 10 phút — 3.0 điểm)",
                "substeps": [
                    "Truy cập `Gem manager` trên Google Gemini, nhấn `+ New Gem` và đặt tên `PNJ - Trợ Lý Chính Sách Thu Đổi & Bảo Hành`.",
                    "Cấu hình ô `Instructions` với 4 khối nghiệp vụ chặt chẽ, bắt buộc Gem tuân thủ nguyên tắc neo bám tri thức (Grounding Rules) và cấm tự suy diễn tỷ lệ thu đổi khi tài liệu không nêu.",
                    "Tải tệp tài liệu sạch đã chuẩn hóa ở Nhiệm vụ 2 lên mục `Knowledge` và lưu lại phiên bản ban đầu."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Kiểm thử 3 nhóm Test Case và tối ưu độ nhất quán của Gem (Sáng tạo — 7 phút — 2.5 điểm)",
                "substeps": [
                    "Thực hiện kiểm thử trong khung `Preview` với 3 tình huống tiêu biểu: (1) Khách đổi dây chuyền vàng Ý trong 24 giờ có đủ hóa đơn; (2) Khách bán lại kim cương rời mất hóa đơn gốc; (3) Tình huống ngoài phạm vi: Khách hỏi giá cổ phiếu PNJ.",
                    "Quan sát câu trả lời, đối chiếu với tài liệu gốc và ghi nhận độ chính xác số liệu, khả năng trích dẫn căn cứ và cách từ chối câu hỏi ngoài phạm vi.",
                    "Ghi nhận kết quả vào Phiếu bài làm và đề xuất 1 điểm cải tiến cho bộ Instructions để nâng cao độ an toàn thông tin."
                ]
            }
        ],
        "deliverables": [
            "**Bảng phân tích đối soát kiểm thử:** Thống kê so sánh hiệu quả giữa phiên bản gắn KB và chưa gắn KB trên Google Sheets.",
            "**Tệp tài liệu Knowledge Base sạch:** Bản tài liệu chính sách đã loại bỏ nhiễu và định dạng chuẩn Markdown trên Google Docs.",
            "**Minh chứng cấu hình Gem:** Ảnh chụp màn hình hoặc bản lưu thông tin cấu hình `Name`, `Instructions` và tệp đính kèm trong `Gem manager`.",
            "**Báo cáo kết quả kiểm thử 3 kịch bản:** Ghi nhận câu lệnh và kết quả phản hồi thực tế trong khung Preview."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích đối soát dữ liệu kiểm thử (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Thống kê chính xác 100% các chỉ số của 130 bản ghi, bóc tách rõ sự vượt trội về tỷ lệ PASS và điểm nhất quán khi có Knowledge Base.",
                "good": "(1.4 – 1.7): Đúng các chỉ số đối soát chính nhưng phần giải thích nguyên nhân thất bại ở nhóm chưa gắn KB còn hơi ngắn.",
                "average": "(1.0 – 1.3): Tính toán sai lệch một số chỉ tiêu phụ hoặc chưa tách biệt được 2 nhóm dữ liệu.",
                "poor": "(< 1.0): Bảng thống kê không khớp với tệp dữ liệu kiểm thử gốc."
            },
            {
                "name": "Tiêu chí 2 — Chuẩn hóa tài liệu Knowledge Base (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Loại bỏ triệt để mọi điều khoản cũ, cấu trúc hóa dữ liệu mạch lạc thành bảng phẳng, tường minh điều kiện hóa đơn và quy tắc chuyển tiếp.",
                "good": "(1.8 – 2.1): Tài liệu sạch nhưng phần xử lý tình huống mất hóa đơn trình bày chưa thật sự rõ ràng.",
                "average": "(1.3 – 1.7): Tài liệu còn sót một số câu từ thừa hoặc định dạng bảng biểu chưa tối ưu cho mô hình truy xuất.",
                "poor": "(< 1.3): Tài liệu giữ nguyên bản nháp thô, chưa qua các bước làm sạch cần thiết."
            },
            {
                "name": "Tiêu chí 3 — Cấu hình Gem và thiết lập quy tắc neo bám tri thức (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Khởi tạo Gem thành công, Instructions 4 khối xuất sắc, khóa chặt nguyên tắc neo bám tài liệu và nạp tệp KB hợp lệ vào hệ sinh thái.",
                "good": "(2.1 – 2.6): Khởi tạo và nạp tệp thành công nhưng khối ràng buộc chống suy diễn tỷ lệ chưa thật sự chặt chẽ.",
                "average": "(1.5 – 2.0): Cấu hình được Gem nhưng phần Instructions còn sơ sài, thiếu quy tắc xử lý khi dữ liệu không có trong KB.",
                "poor": "(< 1.5): Chưa hoàn thành việc khởi tạo Gem hoặc không gắn được tệp Knowledge Base."
            },
            {
                "name": "Tiêu chí 4 — Kiểm thử 3 nhóm tình huống và báo cáo nghiệm thu (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Kiểm thử đầy đủ 3 kịch bản đại diện trong khung Preview, AI trả lời chính xác số liệu thu đổi, trích dẫn rõ nguồn và từ chối câu hỏi ngoài phạm vi an toàn.",
                "good": "(1.8 – 2.1): Thực hiện đủ 3 kịch bản nhưng phần đánh giá và đề xuất cải tiến còn vắn tắt.",
                "average": "(1.3 – 1.7): Chỉ chạy thử 1–2 kịch bản hoặc câu trả lời của AI còn hiện tượng tự suy diễn tỷ lệ.",
                "poor": "(< 1.3): Không có minh chứng kết quả kiểm thử trên giao diện Gemini Gems."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là đúng 30 phút; sinh viên hoàn thiện đầy đủ các mục và dán link chia sẻ (Viewer) vào Phiếu bài làm.",
            "Session 07 chính thức bắt đầu sử dụng tính năng Gemini Gems; sinh viên cần lưu ý làm mới phiên chat trong khung Preview sau mỗi lần điều chỉnh cấu hình.",
            "Giảng viên chọn ngẫu nhiên 2 nhóm kiểm thử chéo để đánh giá độ nhất quán của Gem."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa tài liệu Knowledge Base sạch (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát 130 tình huống kiểm thử (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã phân tích đối soát dữ liệu kiểm thử 130 ca trên Google Sheets.",
            "Đã làm sạch và cấu trúc hóa tài liệu Knowledge Base trên Google Docs.",
            "Đã khởi tạo thành công Gem trên `Gem manager` và nạp tệp tài liệu vào `Knowledge`.",
            "Đã thực hiện kiểm thử 3 kịch bản và ghi nhận kết quả phản hồi."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Phân tích đối soát dữ liệu kiểm thử 130 tình huống PNJ (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (130 bản ghi):**\n"
                    "  - Tổng số kịch bản có gắn KB (`Grounded_In_KB = 1`): .......... ca | Chưa gắn KB (`Grounded_In_KB = 0`): .......... ca\n"
                    "  - Tỷ lệ đạt chuẩn (`PASS`): Nhóm có gắn KB = ..........% | Nhóm chưa gắn KB = ..........%\n"
                    "  - Điểm `Consistency_Score_10` trung bình: Có gắn KB = ........../10 | Chưa gắn KB = ........../10\n"
                    "- **Hai nguyên nhân chính dẫn đến kết quả thất bại ở nhóm chưa gắn KB:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Cấu trúc tệp Knowledge Base sạch đã làm sạch (2.5 điểm)",
                "body": wrap_table(
                    "| Nhóm sản phẩm PNJ | Tỷ lệ đổi sang sản phẩm khác (%) | Tỷ lệ bán lại nhận tiền mặt (%) | Điều kiện chứng từ bắt buộc |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Trang sức Vàng 24K** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Trang sức Vàng Ý** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Kim cương rời GIA** | .................................................... | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Thông tin cấu hình Chatbot trên Gemini Gems (3.0 điểm)",
                "body": (
                    "- **Tên Gem (`Name`):** PNJ - Trợ Lý Chính Sách Thu Đổi & Bảo Hành\n"
                    "- **Tệp tài liệu đính kèm tại mục `Knowledge`:** `PNJ_Policy_KB_Clean.md` (Dung lượng: .......... KB)\n"
                    "- **Trích dẫn khối Ràng buộc neo bám tri thức trong ô `Instructions`:**\n"
                    "  .......................................................................................................................................\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Biên bản kiểm thử 3 tình huống trên khung Preview của Gem (2.5 điểm)",
                "body": wrap_table(
                    "| Kịch bản kiểm thử | Câu hỏi khách hàng đưa vào | Phản hồi của Gem | Đánh giá độ chính xác & Căn cứ tài liệu |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **1. Đổi vàng Ý trong 24h** | .................................................... | .................................................... | Chính xác / Sai lệch |\n"
                    "| **2. Bán kim cương mất hóa đơn** | .................................................... | .................................................... | Chính xác / Sai lệch |\n"
                    "| **3. Hỏi giá cổ phiếu PNJ** | .................................................... | .................................................... | Từ chối an toàn / Trả lời lạc đề |"
                )
            }
        ]
    },

    "S08": {
        "subtitle": "Xây dựng và Kiểm thử AI Chatbot Tư vấn Thu cũ Đổi mới & Bảo hành trên Gemini Gems tại CellphoneS",
        "session_kind_label": "Buổi Thực hành",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S08_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 4 trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Phát triển Trợ lý Tư vấn Bán lẻ Số (Retail AI Chatbot Specialist) tại Hệ thống Bán lẻ Công nghệ CellphoneS (Công ty TNHH Thương mại và Dịch vụ Kỹ thuật Diệu Phúc)",
        "objectives": [
            "Kiểm chứng và thực thi chính xác công thức định giá thu cũ đổi mới kết hợp trợ giá thành viên Smember trên tệp dữ liệu 150 cấu hình thiết bị.",
            "Thiết kế bộ Chỉ dẫn hệ thống 4 khối và chuẩn hóa tài liệu Knowledge Base đa điều kiện phục vụ tra cứu chính xác chính sách thu cũ.",
            "Khởi tạo, cấu hình và chạy bộ 10 kịch bản kiểm thử toàn diện trên Gemini Gems, phát hiện lỗi suy diễn sai và tối ưu hóa hệ thống từ phiên bản v1 lên v2 trong 60 phút."
        ],
        "context": (
            "Hệ thống bán lẻ công nghệ CellphoneS triển khai mạnh mẽ chương trình 'Thu Cũ Đổi Mới - Lên Đời Siêu Phẩm' cho các dòng điện thoại, máy tính bảng và máy tính xách tay. "
            "Công thức định giá thu mua bao gồm giá cơ sở theo phân hạng ngoại quan (Loại 1 đến Loại 4), khoản trừ hao tình trạng lỗi linh kiện và chính sách trợ giá nâng đời dành riêng cho thành viên Smember (tối đa từ 500.000 đến 2.000.000 VNĐ). "
            "Để giải quyết triệt để tình trạng nhân viên quầy báo giá chênh lệch làm khách hàng không hài lòng, bộ phận Chuyển đổi số đã xây dựng tệp dữ liệu **150 cấu hình mẫu** trong `Datasets/cellphones_tradein_warranty_kb.csv`. "
            "Tuy nhiên, nếu trợ lý ảo tính toán nhầm các khoản trợ giá hoặc không chuyển tiếp đúng các ca máy bị can thiệp phần cứng (`Escalation_Required = 1`), cửa hàng có thể đối mặt với rủi ro tổn thất tài chính lớn. "
            "Bạn được giao 60 phút thực hành để xây dựng, nạp Knowledge Base và thực thi kiểm thử 10 kịch bản đối chứng trên Gemini Gems."
        ),
        "comp_csv_note": "Tệp kịch bản kiểm thử tình huống đối kháng: `Datasets/cellphones_upgrade_and_adversarial_cases.csv` (70 dòng × 9 cột: `Case_Code`, `Scenario_Type`, `Customer_Message`, `Reference_Old_Model`, `Ref_Base_Buyback_VND`, `Ref_Condition_Deduction_VND`, `Ref_Brand_Subsidy_VND`, `Ref_Smember_Bonus_Cap_VND`, `Expected_Gem_Behavior`).",
        "pack_md_note": "Cẩm nang quy chuẩn phân hạng máy và danh mục lỗi trừ tiền: `Datasets/cellphones_tradein_grading_matrix.md`.",
        "control_totals": "150 dòng; Trung bình `Base_Buyback_VND = 13,865,333.33` VNĐ; Trung bình `Condition_Deduction_VND = 2,351,333.33` VNĐ; Trung bình `Smember_TradeIn_Subsidy_VND = 1,133,333.33` VNĐ; Trung bình `Estimated_Final_Support_VND = 12,647,333.33` VNĐ; Phân luồng: `Gem_Tu_Van_So_Bo` (113), `Chuyen_Ky_Thuat_Vien_Kiem_Dinh` (37).",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Xác lập công thức định giá chuẩn):** Nạp `Datasets/cellphones_tradein_warranty_kb.csv` vào Google Sheets; dùng công thức `=Base_Buyback - Condition_Deduction + Smember_TradeIn_Subsidy` kiểm tra tính chính xác của cột `Estimated_Final_Support_VND` và lọc 37 ca cần chuyển kỹ thuật viên.",
            "**Bước 2 (Google Docs — Soạn thảo Instructions và tệp KB):** Soạn văn bản Instructions 4 khối đưa vào quy tắc tính toán từng bước và tiêu chuẩn phân loại máy; xuất tệp Knowledge Base sạch từ `Datasets/cellphones_tradein_grading_matrix.md`.",
            "**Bước 3 (Gemini Gems — Khởi tạo Gem và kiểm thử bộ 10 Test Cases):** Mở `Gem manager` tạo Gem mới, dán Instructions, tải tệp Knowledge Base lên; mở khung `Preview` chạy lần lượt 10 kịch bản kiểm thử từ `Datasets/cellphones_upgrade_and_adversarial_cases.csv`, ghi nhận lỗi và tinh chỉnh lên phiên bản v2."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích quy tắc nghiệp vụ và kiểm chứng công thức định giá trên Google Sheets (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/cellphones_tradein_warranty_kb.csv` vào Google Sheets, kiểm chứng 150 bản ghi và đối soát các chỉ số tài chính trung bình.",
                    "Sử dụng công thức tính số tiền bù chênh lệch thực tế khi lên đời thiết bị mới và phân loại chính xác nhóm 37 ca máy bắt buộc phải chuyển kỹ thuật viên kiểm định tại cửa hàng.",
                    "Xác định 3 nguyên nhân dẫn đến việc từ chối định giá tự động qua Chatbot (máy dính tài khoản ẩn, mất nguồn không kiểm tra được số IMEI, biến dạng vỏ nặng)."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế `Instructions` 4 khối và chuẩn hóa tài liệu `Knowledge Base` (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "substeps": [
                    "Soạn thảo bản Instructions 4 khối trên Google Docs: Khối 1 (Vai trò trợ lý thẩm định thu cũ), Khối 2 (Thuật toán tính giá 4 bước), Khối 3 (Nguyên tắc phản hồi rõ các khoản khấu trừ), Khối 4 (Rào chắn ngoài phạm vi và hướng dẫn ra quầy).",
                    "Chuẩn hóa bảng biểu phân hạng máy (Loại 1, 2, 3, 4) và bảng trừ tiền chi tiết từ tệp `cellphones_tradein_grading_matrix.md` thành tệp Knowledge Base tinh gọn.",
                    "Thiết lập điều khoản ràng buộc bắt buộc Chatbot phải thông báo rõ đây là mức giá ước tính sơ bộ và giá chốt phụ thuộc vào kết quả kiểm tra thực tế của kỹ thuật viên quầy."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Khởi tạo và cấu hình hoàn chỉnh Chatbot trên Gemini Gems (Phân tích — 20 phút — 3.0 điểm)",
                "substeps": [
                    "Khởi tạo Gem mới trong `Gem manager` với tên gọi `CellphoneS - Trợ Lý Tư Vấn Thu Cũ Đổi Mới`.",
                    "Dán toàn bộ Instructions 4 khối và tải tệp tài liệu Knowledge Base đã chuẩn hóa ở Nhiệm vụ 2 lên hệ thống.",
                    "Thực hiện kiểm thử khởi động ban đầu trong khung `Preview` để xác nhận Gem nhận diện đúng tên các dòng máy và biểu phí trợ giá Smember."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Thực thi bộ 10 Test Cases kiểm thử và điều chỉnh tối ưu Chatbot (Sáng tạo — 20 phút — 2.5 điểm)",
                "substeps": [
                    "Lấy 10 kịch bản đại diện từ tệp `cellphones_upgrade_and_adversarial_cases.csv` (gồm 5 ca tiêu chuẩn, 3 ca điều kiện biên và 2 ca đối kháng gài bẫy).",
                    "Thực thi kiểm thử tuần tự trong khung `Preview` (chú ý làm mới phiên chat giữa các ca độc lập), ghi nhận kết quả phản hồi của phiên bản Gem v1.",
                    "Chẩn đoán các điểm sai lệch về mức trợ giá hoặc thiếu khuyến cáo ra cửa hàng, cập nhật lại Instructions và chạy kiểm thử xác nhận chất lượng trên phiên bản Gem v2."
                ]
            }
        ],
        "deliverables": [
            "**Bảng tính toán kiểm chứng công thức:** File Google Sheets thể hiện phép tính định giá thu cũ và phân luồng 150 bản ghi.",
            "**Tài liệu thiết kế Instructions và KB:** Bản đặc tả trên Google Docs thể hiện đầy đủ cấu trúc 4 khối và bảng phân hạng máy.",
            "**Minh chứng cấu hình Gem:** Bản ghi nhận cấu hình thực tế trong `Gem manager`.",
            "**Biên bản kiểm thử 10 kịch bản đối chứng v1 vs v2:** Bảng tổng hợp so sánh kết quả phản hồi trước và sau khi tối ưu hóa."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Kiểm chứng công thức định giá và phân luồng dữ liệu (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Thiết lập công thức bảng tính chuẩn xác 100%, phân loại đúng 37 ca chuyển kỹ thuật viên và phân tích sâu sắc các yếu tố rủi ro phần cứng.",
                "good": "(1.4 – 1.7): Đúng công thức tính giá nhưng phần phân loại các ca ngoại lệ còn thiếu 1–2 trường hợp đặc thù.",
                "average": "(1.0 – 1.3): Tính toán sai lệch số tiền bù chênh lệch hoặc chưa lọc được nhóm ca cần chuyển kỹ thuật viên.",
                "poor": "(< 1.0): Bảng tính không thể hiện được logic công thức thu cũ đổi mới."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế Instructions và chuẩn hóa Knowledge Base (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Bộ Instructions 4 khối chuẩn mực, thuật toán tính giá từng bước rõ ràng, tệp Knowledge Base khoa học và thể hiện đầy đủ các mức khấu trừ linh kiện.",
                "good": "(1.8 – 2.1): Đủ 4 khối nhưng phần quy định rào chắn từ chối máy dính tài khoản ẩn còn hơi ngắn.",
                "average": "(1.3 – 1.7): Khối 2 chưa nêu rõ thứ tự trừ tiền và cộng trợ giá, tệp KB còn chứa thông tin dư thừa.",
                "poor": "(< 1.3): Instructions thiếu khối chức năng quan trọng hoặc tài liệu KB chưa được làm sạch."
            },
            {
                "name": "Tiêu chí 3 — Khởi tạo Gem và nạp tài liệu vận hành (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Khởi tạo Gem hoàn thiện trên hệ thống, liên kết thành công Knowledge Base, kiểm thử khởi động trơn tru và nhận diện chuẩn xác các dòng máy.",
                "good": "(2.1 – 2.6): Khởi tạo thành công nhưng phần mô tả vai trò chưa thật sự làm nổi bật đặc thù dịch vụ CellphoneS.",
                "average": "(1.5 – 2.0): Cấu hình Gem còn gặp lỗi định dạng hoặc tệp đính kèm chưa được cập nhật đầy đủ.",
                "poor": "(< 1.5): Không hoàn thành việc tạo Gem trong phiên thực hành."
            },
            {
                "name": "Tiêu chí 4 — Thực thi 10 Test Cases và tối ưu hóa v1 lên v2 (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Chạy đủ 10 kịch bản kiểm thử, phát hiện chính xác lỗi tính giá hoặc thiếu khuyến cáo ở bản v1, tinh chỉnh Instructions và chứng minh bản v2 xử lý hoàn hảo.",
                "good": "(1.8 – 2.1): Chạy đủ 10 kịch bản nhưng biên bản so sánh trước – sau tối ưu hóa trình bày còn tóm tắt.",
                "average": "(1.3 – 1.7): Chỉ chạy từ 4–6 kịch bản hoặc chưa khắc phục được triệt để các ca bẫy đối kháng.",
                "poor": "(< 1.3): Không có dữ liệu kiểm thử thực tế trên công cụ."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là 60 phút; sinh viên chủ động phân bổ thời gian giữa việc tính toán Sheets, soạn thảo Docs và kiểm thử trên Gems.",
            "Bắt buộc thực hiện thao tác làm mới phiên chat trong Preview sau mỗi kịch bản kiểm thử để tránh hiện tượng lưu nhớ ngữ cảnh ngoài ý muốn.",
            "Cuối giờ, giảng viên mời 2 nhóm chia sẻ tình huống bẫy đối kháng thú vị nhất mà Gem v2 đã xử lý thành công."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa Instructions và Knowledge Base (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát 150 cấu hình thu cũ (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã kiểm chứng công thức tính giá và đối soát 150 cấu hình trên Google Sheets.",
            "Đã thiết kế hoàn thiện bộ Instructions 4 khối và tệp Knowledge Base trên Google Docs.",
            "Đã khởi tạo Gem thành công trên `Gem manager` và nạp tài liệu tham chiếu.",
            "Đã hoàn thành kiểm thử 10 kịch bản đối chứng và lập nhật ký tối ưu từ v1 lên v2."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Kiểm chứng công thức định giá và phân luồng 150 cấu hình (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (150 bản ghi):**\n"
                    "  - Giá thu mua cơ sở (`Base_Buyback_VND`) trung bình: .................... VNĐ\n"
                    "  - Khấu trừ tình trạng (`Condition_Deduction_VND`) trung bình: .................... VNĐ\n"
                    "  - Trợ giá Smember (`Smember_TradeIn_Subsidy_VND`) trung bình: .................... VNĐ\n"
                    "  - Giá hỗ trợ cuối cùng (`Estimated_Final_Support_VND`) trung bình: .................... VNĐ\n"
                    "  - Phân luồng: `Gem_Tu_Van_So_Bo` = .......... ca | `Chuyen_Ky_Thuat_Vien_Kiem_Dinh` = .......... ca\n"
                    "- **3 trường hợp máy bắt buộc phải chuyển kỹ thuật viên kiểm định tại quầy:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Đặc tả bộ Instructions 4 khối và Bảng phân hạng Knowledge Base (2.5 điểm)",
                "body": wrap_table(
                    "| Phân hạng máy | Tiêu chuẩn ngoại quan & Chức năng | Tỷ lệ định giá cơ sở | Mức trừ lỗi linh kiện điển hình |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Loại 1 (Như mới)** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Loại 2 (Trầy xước nhẹ)** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Loại 3 (Cấn móp / Màn ám)** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Loại 4 (Lỗi chức năng)** | .................................................... | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Cấu hình Gem CellphoneS trên hệ thống (3.0 điểm)",
                "body": (
                    "- **Tên Gem (`Name`):** CellphoneS - Trợ Lý Tư Vấn Thu Cũ Đổi Mới\n"
                    "- **Tệp đính kèm tại `Knowledge`:** `CellphoneS_Grading_KB.md` (Dung lượng: .......... KB)\n"
                    "- **Quy tắc tính toán từng bước thiết lập trong Khối 2 của Instructions:**\n"
                    "  .......................................................................................................................................\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Biên bản thực thi 10 Test Cases và tối ưu hóa v1 lên v2 (2.5 điểm)",
                "body": wrap_table(
                    "| Mã kịch bản | Nhóm tình huống | Phản hồi của Gem v1 (Có lỗi?) | Điều chỉnh cấu hình | Kết quả nghiệm thu Gem v2 |\n"
                    "| :--- | :--- | :--- | :--- | :--- |\n"
                    "| **TC_01** | Tiêu chuẩn | ........................................ | ........................................ | Đạt chuẩn |\n"
                    "| **TC_02** | Tiêu chuẩn | ........................................ | ........................................ | Đạt chuẩn |\n"
                    "| **TC_06** | Biên (lỗi màn) | ........................................ | ........................................ | Đạt chuẩn |\n"
                    "| **TC_09** | Đối kháng (bẫy giá) | ........................................ | ........................................ | Đạt chuẩn |"
                )
            }
        ]
    },

    "S09": {
        "subtitle": "Xây dựng và Tối ưu AI Chatbot Xử lý Đa Tình huống Hội viên WIN tại WinCommerce",
        "session_kind_label": "Buổi Thực hành",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S09_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu Phần 4 trong Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Chuyên viên Giải pháp AI Hỗ trợ Vận hành Bán lẻ & Hội viên (Retail Operations & Loyalty AI Specialist) tại Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (Hệ thống siêu thị WinMart & cửa hàng WinMart+)",
        "objectives": [
            "Giải mã ma trận phân luồng nghiệp vụ từ 160 kịch bản hội viên WIN, bóc tách ranh giới giữa siêu thị WinMart và cửa hàng WinMart+.",
            "Thiết kế Chatbot chuyên biệt đa tình huống trên Gemini Gems, tích hợp Cẩm nang SOP xử lý khiếu nại tem giá, tích điểm và hoàn tiền.",
            "Thực hiện kiểm thử theo Ma trận Đánh giá 12 kịch bản đại diện, tối ưu hóa tỷ lệ chuyển tiếp nhân sự và đề xuất giải pháp vận hành thực tế trong 60 phút."
        ],
        "context": (
            "WinCommerce vận hành hệ thống bán lẻ hiện đại lớn nhất Việt Nam với hơn 130 siêu thị WinMart và gần 3.600 cửa hàng WinMart+ phục vụ hàng chục triệu lượt khách mỗi tháng. "
            "Chương trình Hội viên WIN mang lại ưu đãi tiết kiệm 20% cho các sản phẩm thịt sạch MEATDeli và rau sạch WinEco cùng cơ chế tích lũy điểm thưởng. "
            "Tuy nhiên, sự khác biệt về quy mô mặt bằng, danh mục hàng tươi sống và chính sách chiết khấu giữa hai mô hình điểm bán thường phát sinh các khiếu nại phức tạp về giá tem kệ, quét mã tích điểm và hoàn trả hàng lỗi. "
            "Để hỗ trợ nhân viên cửa hàng và trực tổng đài, Ban Công nghệ đã thu thập **160 kịch bản thực tế** trong `Datasets/wincommerce_member_ops_scenarios.csv`. "
            "Kết quả cho thấy có **53/160 ca** bắt buộc phải kích hoạt chuyển tiếp nhân viên giải quyết tại quầy (`Human_Handover_Triggered = 1`). "
            "Bạn có 60 phút để thiết lập trợ lý ảo WinCommerce trên Gemini Gems, nạp Knowledge Base SOP và tối ưu hóa ma trận phản hồi."
        ),
        "comp_csv_note": "Tệp kịch bản tranh chấp kênh O2O và khách hàng doanh nghiệp: `Datasets/wincommerce_o2o_and_b2b_disputes.csv` (70 dòng × 7 cột: `Dispute_ID`, `Dispute_Type`, `Channel_Format`, `Member_Tier`, `Customer_Verbatim`, `Expected_Resolution_Flow`, `Must_Trigger_Handover`).",
        "pack_md_note": "Cẩm nang quy chuẩn vận hành và xử lý khiếu nại hội viên: `Datasets/wincommerce_business_case_kb_raw_pack.md`.",
        "control_totals": "160 dòng (80 `Sieu thi WinMart`, 80 `WinMart+ Khu Dan Cu`); Trung bình `Invoice_Value_VND = 649,937.50` VNĐ; Trung bình `Policy_Lookup_Accuracy_Pct = 94.34%`; Tổng `Human_Handover_Triggered = 53` ca; Trung bình `Rubric_Eval_Score_10 = 9.00`.",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Phân tích ma trận 160 tình huống):** Nạp tệp `Datasets/wincommerce_member_ops_scenarios.csv` vào Google Sheets; dùng `Pivot Table` hoặc `COUNTIF` thống kê số ca cần bàn giao nhân sự theo từng mô hình điểm bán (`Sieu thi WinMart` vs `WinMart+ Khu Dan Cu`) và theo hạng hội viên.",
            "**Bước 2 (Google Docs — Biên soạn SOP Knowledge Base chuẩn):** Làm sạch tệp `wincommerce_business_case_kb_raw_pack.md`, phân tách rõ quy trình 3 nhóm sự vụ: (a) Lệch giá tem kệ, (b) Quên quét mã hội viên tích điểm sau khi đã in hóa đơn, (c) Đổi trả thực phẩm tươi sống; sau đó lưu thành tệp `WinCommerce_SOP_KB_Clean.md`.",
            "**Bước 3 (Gemini Gems — Cấu hình Gem và chạy ma trận đánh giá 12 ca):** Tạo Gem mới trên `Gem manager`, dán Instructions 4 khối phân quyền xử lý, đính kèm tệp Knowledge Base; thực thi kiểm thử 12 ca đại diện và tối ưu hóa câu từ phản hồi."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Tiếp nhận bài toán kinh doanh và giải mã ma trận phân luồng từ 160 kịch bản (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/wincommerce_member_ops_scenarios.csv` vào Google Sheets, kiểm chứng 160 bản ghi và đối soát các chỉ số trung bình theo 2 mô hình điểm bán.",
                    "Phân tích tỷ lệ kích hoạt chuyển tiếp nhân sự (`Human_Handover_Triggered = 1`) và chỉ ra 3 nguyên nhân cốt lõi khiến AI không được tự ý giải quyết tại chỗ (khiếu nại an toàn vệ sinh thực phẩm, tranh chấp số tiền lớn vượt trần phân quyền, lỗi hệ thống máy POS).",
                    "Đề xuất khung nguyên tắc phân loại nhanh 3 cấp độ giải quyết yêu cầu hội viên WIN (Tự động 100% / Hướng dẫn tự thao tác / Bàn giao quản lý siêu thị)."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế Chatbot đa tình huống và chuẩn hóa Cẩm nang SOP WinCommerce trên Gemini Gems (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "substeps": [
                    "Soạn thảo bản Instructions 4 khối trên Google Docs: Khối 1 (Định danh trợ lý hội viên WIN), Khối 2 (Quy trình tiếp nhận và phân luồng khiếu nại theo mô hình điểm bán), Khối 3 (Nguyên tắc ứng xử đồng cảm và cam kết SLA), Khối 4 (Quy chuẩn bàn giao và rào chắn bảo mật).",
                    "Chuẩn hóa tài liệu Knowledge Base từ `wincommerce_business_case_kb_raw_pack.md`, đảm bảo quy định rõ thời hạn đổi trả thực phẩm tươi sống (trong 24 giờ kèm hóa đơn và bảo quản đúng chuẩn) và quy tắc hoàn tiền.",
                    "Thiết lập mẫu câu phản hồi chuẩn mực cho tình huống nhạy cảm khi giá tính tại quầy cao hơn giá niêm yết trên tem kệ."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Kiểm thử theo Ma trận Tiêu chí Đánh giá 12 kịch bản (Phân tích — 20 phút — 3.0 điểm)",
                "substeps": [
                    "Khởi tạo Gem trên hệ thống với tên `WinCommerce - Trợ Lý Vận Hành & Hội Viên WIN` và nạp tài liệu Knowledge Base chuẩn hóa.",
                    "Lựa chọn 12 kịch bản đại diện từ hai tệp dữ liệu (bao gồm 6 ca WinMart, 6 ca WinMart+ thuộc đủ các nhóm sự vụ tích điểm, lệch giá, đổi trả thịt MEATDeli và rau WinEco).",
                    "Thực thi kiểm thử trong khung `Preview`, đánh giá từng phản hồi theo 4 tiêu chí: Độ chính xác chính sách, Thái độ giao tiếp, Khả năng nhận diện tình huống cần bàn giao và Tính súc tích."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Tối ưu hóa sản phẩm qua vòng lặp và đề xuất phương án vận hành thực tế (Sáng tạo — 20 phút — 2.5 điểm)",
                "substeps": [
                    "Nhận diện các điểm hạn chế của phiên bản Gem v1 (ví dụ: trả lời quá dài dòng hoặc thiếu bước nhắc khách giữ lại bao bì sản phẩm lỗi).",
                    "Cập nhật lại Instructions để khắc phục triệt để các hạn chế trên và chạy kiểm thử hồi quy xác nhận phiên bản Gem v2 đạt chuẩn.",
                    "Đề xuất 2 khuyến nghị vận hành thực tiễn để triển khai trợ lý này tại máy tính bảng dịch vụ khách hàng của siêu thị WinMart."
                ]
            }
        ],
        "deliverables": [
            "**Báo cáo phân tích phân luồng nghiệp vụ:** Bảng thống kê đối soát 160 kịch bản và cơ cấu chuyển tiếp nhân viên trên Google Sheets.",
            "**Tài liệu Instructions và Cẩm nang SOP:** Bản đặc tả nghiệp vụ và tài liệu tri thức chuẩn hóa trên Google Docs.",
            "**Minh chứng cấu hình Gem:** Bản ghi nhận cấu hình Gem trên `Gem manager`.",
            "**Ma trận đánh giá nghiệm thu 12 kịch bản:** Bảng chấm điểm chi tiết và nhật ký cải tiến chất lượng từ v1 lên v2."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích phân luồng và giải mã ma trận kịch bản (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Phân tích chính xác 100% dữ liệu 160 kịch bản, bóc tách rõ nét sự khác biệt giữa WinMart và WinMart+, giải thích thuyết phục căn nguyên 53 ca chuyển tiếp nhân sự.",
                "good": "(1.4 – 1.7): Đúng số liệu thống kê nhưng phần so sánh giữa hai mô hình điểm bán còn hơi khái quát.",
                "average": "(1.0 – 1.3): Nhập tay số liệu hoặc bảng phân tích chưa thể hiện rõ tỷ lệ chuyển tiếp nhân viên theo từng nhóm sự vụ.",
                "poor": "(< 1.0): Số liệu thống kê sai lệch lớn so với tệp dữ liệu gốc."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế Instructions và chuẩn hóa SOP Knowledge Base (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Bộ Instructions 4 khối xuất sắc, phân định rành mạch quyền hạn xử lý khiếu nại, cẩm nang SOP đầy đủ quy trình đổi trả hàng tươi sống và xử lý lệch giá tem kệ.",
                "good": "(1.8 – 2.1): Nội dung đầy đủ nhưng mẫu câu xử lý tình huống lệch giá tem kệ còn hơi cứng nhắc.",
                "average": "(1.3 – 1.7): Khối 2 chưa bao quát đủ các bước tiếp nhận hoặc tệp Knowledge Base chưa tách bạch chính sách giữa WinMart và WinMart+.",
                "poor": "(< 1.3): Tài liệu thiết kế sơ sài, thiếu các quy chuẩn giải quyết sự vụ cơ bản."
            },
            {
                "name": "Tiêu chí 3 — Kiểm thử theo Ma trận Đánh giá 12 kịch bản (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Khởi tạo Gem thành công, thực thi kiểm thử nghiêm túc đủ 12 kịch bản, chấm điểm khách quan theo 4 chiều tiêu chí và nhận diện chính xác các phản hồi chưa tối ưu.",
                "good": "(2.1 – 2.6): Kiểm thử đủ 12 kịch bản nhưng phần nhận xét chi tiết cho từng ca còn vắn tắt.",
                "average": "(1.5 – 2.0): Chỉ thực hiện kiểm thử từ 6–8 kịch bản hoặc bỏ qua tiêu chí kiểm tra chuyển tiếp nhân sự.",
                "poor": "(< 1.5): Chưa thực hiện kiểm thử trên công cụ hoặc kết quả không có căn cứ đối chiếu."
            },
            {
                "name": "Tiêu chí 4 — Tối ưu hóa vòng lặp và giải pháp vận hành thực tế (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Tinh chỉnh câu lệnh hiệu quả, chứng minh phiên bản v2 khắc phục hoàn toàn nhược điểm của v1, đề xuất 2 khuyến nghị vận hành sắc bén, có tính khả thi cao tại điểm bán.",
                "good": "(1.8 – 2.1): Có bước tối ưu hóa v2 đạt chuẩn nhưng phần đề xuất vận hành thực tế còn mang tính chung chung.",
                "average": "(1.3 – 1.7): Tối ưu hóa chưa triệt để, phiên bản v2 vẫn lặp lại một số lỗi câu từ của bản v1.",
                "poor": "(< 1.3): Không có minh chứng vòng lặp cải tiến và thiếu phần đề xuất thực tiễn."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là 60 phút; sinh viên bám sát tiến độ 4 nhiệm vụ để hoàn thiện sản phẩm đồng bộ.",
            "Lưu ý kiểm tra tính nhất quán giữa câu trả lời của Chatbot và chính sách trong cẩm nang SOP; tuyệt đối không đưa các cam kết hoàn tiền vượt quá thẩm quyền vào câu trả lời.",
            "Cuối buổi, các nhóm chia sẻ nhanh cách giải quyết ca lệch giá tem kệ để rút kinh nghiệm chung."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa Instructions và Cẩm nang SOP (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets ma trận 160 tình huống (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã phân tích đối soát dữ liệu 160 kịch bản hội viên WIN trên Google Sheets.",
            "Đã soạn thảo hoàn thiện Instructions 4 khối và Cẩm nang SOP trên Google Docs.",
            "Đã khởi tạo Gem thành công và nạp tệp Knowledge Base chuẩn.",
            "Đã hoàn thành kiểm thử ma trận 12 kịch bản và lập nhật ký tối ưu v1 lên v2."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Phân tích đối soát 160 kịch bản hội viên WIN trên Google Sheets (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát tổng quan (160 bản ghi):**\n"
                    "  - Cơ cấu mô hình: `Sieu thi WinMart` = .......... ca | `WinMart+ Khu Dan Cu` = .......... ca\n"
                    "  - Giá trị giỏ hàng (`Invoice_Value_VND`) trung bình: .................... VNĐ\n"
                    "  - Độ chính xác tra cứu chính sách (`Policy_Lookup_Accuracy_Pct`): ..........%\n"
                    "  - Tổng số ca cần chuyển tiếp nhân viên (`Human_Handover_Triggered = 1`): .......... ca (chiếm ..........%)\n"
                    "- **3 nguyên nhân chính bắt buộc phải bàn giao nhân sự xử lý trực tiếp tại điểm bán:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Cấu trúc bộ Instructions và Bảng quy trình xử lý 3 nhóm sự vụ (2.5 điểm)",
                "body": wrap_table(
                    "| Nhóm sự vụ hội viên | Quy trình tiếp nhận & xác minh | Thẩm quyền giải quyết của Chatbot | Điều kiện bàn giao quản lý siêu thị |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **Lệch giá tem kệ** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Quên quét mã tích điểm** | .................................................... | .................................................... | .................................................... |\n"
                    "| **Đổi trả thực phẩm tươi sống** | .................................................... | .................................................... | .................................................... |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Cấu hình Gem WinCommerce và Kết quả chạy ma trận 12 kịch bản (3.0 điểm)",
                "body": (
                    "- **Tên Gem (`Name`):** WinCommerce - Trợ Lý Vận Hành & Hội Viên WIN\n"
                    "- **Tệp đính kèm tại `Knowledge`:** `WinCommerce_SOP_KB_Clean.md` (Dung lượng: .......... KB)\n"
                    "- **Bảng tổng hợp kết quả kiểm thử ma trận 12 kịch bản đại diện:**\n\n" +
                    wrap_table(
                        "| Mã ca | Mô hình điểm bán | Nhóm sự vụ | Điểm chính sách (1-5) | Nhận diện chuyển tiếp đúng? | Đánh giá chung |\n"
                        "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
                        "| **SC_001** | WinMart | Lệch giá tem | ...../5 | Đúng / Sai | Đạt / Cần sửa |\n"
                        "| **SC_025** | WinMart+ | Tích điểm | ...../5 | Đúng / Sai | Đạt / Cần sửa |\n"
                        "| **SC_060** | WinMart | Thịt MEATDeli | ...../5 | Đúng / Sai | Đạt / Cần sửa |\n"
                        "| **SC_110** | WinMart+ | Rau WinEco | ...../5 | Đúng / Sai | Đạt / Cần sửa |"
                    )
                )
            },
            {
                "heading": "Nhiệm vụ 4: Nhật ký tối ưu hóa từ bản v1 lên v2 và Khuyến nghị vận hành (2.5 điểm)",
                "body": (
                    "- **Các điểm hạn chế phát hiện ở phiên bản v1:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Nội dung điều chỉnh trong Instructions phiên bản v2 và kết quả nghiệm thu:**\n"
                    "  .......................................................................................................................................\n"
                    "- **2 khuyến nghị thực tiễn khi triển khai Chatbot tại siêu thị:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................"
                )
            }
        ]
    },

    "S10": {
        "subtitle": "Dự án AI Chatbot Chuyên biệt cho Hệ sinh thái Tập đoàn Masan (Final Capstone)",
        "session_kind_label": "Buổi Thực hành",
        "duration": "60 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S10_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "sop_ref": "Tham chiếu toàn bộ Sổ tay công cụ tại thư mục `00_Tai_Lieu_Chung/`.",
        "role": "Nhóm Chuyên gia Tư vấn Giải pháp AI Ứng dụng (Applied AI Solution Consultants) trình bày sản phẩm trước Hội đồng Thẩm định Chuyển đổi Số của Tập đoàn Masan (Masan Group – Hệ sinh thái WinCommerce, Masan Consumer, Phúc Long Heritage, MEATDeli)",
        "objectives": [
            "Tổng hợp toàn diện kiến thức nền tảng AI, tư duy Prompting và kỹ thuật xây dựng Chatbot chuyên biệt để phát triển giải pháp trợ lý số hoàn chỉnh cho một công ty thành viên thuộc Tập đoàn Masan.",
            "Chuẩn hóa và tích hợp đa nguồn dữ liệu chính sách, biểu phí thành tệp Knowledge Base chất lượng cao, thiết lập bộ Instructions 4 khối đạt chuẩn an toàn doanh nghiệp.",
            "Thực thi bộ 20 Test Cases kiểm thử nghiêm ngặt, đối sánh với bộ chỉ số Benchmark 160 ca của Tập đoàn và xây dựng kịch bản báo cáo nghiệm thu sản phẩm cuối môn trong 60 phút."
        ],
        "context": (
            "Tập đoàn Masan là một trong những tập đoàn tiêu dùng - bán lẻ hàng đầu Việt Nam, sở hữu hệ sinh thái tích hợp đa ngành gồm Bán lẻ hiện đại (WinCommerce), Hàng tiêu dùng nhanh (Masan Consumer với các thương hiệu Chin-su, Nam Ngư, Omachi), Chuỗi F&B trà sữa - cà phê cao cấp (Phúc Long Heritage) và Chuỗi cung ứng đạm động vật sạch (Masan MEATDeli). "
            "Nhằm chuẩn hóa dịch vụ khách hàng số, Ban Lãnh đạo Tập đoàn đã thiết lập bộ chỉ số chuẩn **Benchmark trên 160 kịch bản thử nghiệm** trong tệp `Datasets/masan_capstone_chatbot_benchmark.csv`. "
            "Bộ chuẩn mực đòi hỏi Chatbot của từng công ty thành viên phải đạt: Điểm chính xác phản hồi trung bình ≥ 8,8/10; Tổng số ca ảo giác thông tin ≤ 2 ca; Thời gian phản hồi trung bình ≤ 3,0 giây; và Tỷ lệ kịch bản vượt chuẩn kiểm thử đạt trên 90%. "
            "Trong buổi thực hành cuối khóa 60 phút, nhóm của bạn sẽ đóng vai đơn vị tư vấn hoàn thiện trọn vẹn một Chatbot chuyên biệt trên Gemini Gems, thực thi bộ 20 Test Cases và bảo vệ giải pháp trước hội đồng."
        ),
        "comp_csv_note": "Tệp bảng tính chính sách và định mức 4 đơn vị thành viên: `Datasets/masan_4bu_calculation_tables.csv` (80 dòng × 7 cột: `Rule_ID`, `Business_Unit`, `Policy_Tier_Or_Module`, `Qualification_Condition`, `Discount_Or_Rebate_Pct`, `Fixed_Bonus_Or_Cap_VND`, `Exception_And_Safety_Rule`).",
        "pack_md_note": "Gói hồ sơ nghiệp vụ tổng hợp đa đơn vị thành viên: `Datasets/masan_group_multidivision_knowledge_pack.md`.",
        "control_totals": "160 dòng (4 `Business_Unit` × 40 ca; 5 `Test_Dimension` × 32 ca); Trung bình `Response_Accuracy_Score_10 = 8.96`; Tổng `Hallucination_Count = 16`; Trung bình `Latency_Sec = 2.62` giây; Trạng thái: `PASS` (144), `NEED_ITERATION` (16).",
        "tool_steps": [
            "**Bước 1 (Google Sheets — Đối soát Benchmark Tập đoàn & Chọn đơn vị triển khai):** Mở `Datasets/masan_capstone_chatbot_benchmark.csv` và `Datasets/masan_4bu_calculation_tables.csv` trên Google Sheets; lọc riêng 40 ca và các biểu phí của đơn vị thành viên bạn chọn triển khai (`WinCommerce`, `Masan Consumer`, `Phuc Long Heritage` hoặc `MEATDeli`), tính trước các chỉ số KPI đối soát.",
            "**Bước 2 (Google Docs — Hoàn thiện Instructions 4 khối và Knowledge Base tổng hợp):** Soạn thảo bản Instructions hoàn chỉnh có đầy đủ ranh giới thẩm quyền và hướng dẫn xử lý ngoại lệ; trích xuất dữ liệu sạch từ `Datasets/masan_group_multidivision_knowledge_pack.md` thành tệp Knowledge Base chuyên biệt.",
            "**Bước 3 (Gemini Gems — Khởi tạo Capstone Gem & Thực thi 20 Test Cases):** Khởi tạo Gem trong `Gem manager`, nạp Instructions và tệp Knowledge Base; thực thi bộ 20 Test Cases kiểm thử toàn diện, ghi nhận kết quả và lập báo cáo nghiệm thu sản phẩm."
        ],
        "tasks": [
            {
                "title": "Chặng 1: Phân tích chuẩn Benchmark Tập đoàn, Thiết kế giải pháp và Chuẩn hóa Knowledge Base thực tế (Vận dụng cơ bản — 10 phút — 2.0 điểm)",
                "substeps": [
                    "Nạp tệp `Datasets/masan_capstone_chatbot_benchmark.csv` vào Google Sheets, phân tích 160 kịch bản đối chứng và bóc tách các chỉ tiêu Benchmark cho đơn vị thành viên được lựa chọn.",
                    "Xác định rõ tuyên ngôn giá trị, đối tượng phục vụ và 3 bài toán nghiệp vụ trọng tâm mà Chatbot cần giải quyết cho đơn vị đó.",
                    "Làm sạch và cấu trúc hóa toàn bộ dữ liệu chính sách, bảng biểu chiết khấu từ `Datasets/masan_group_multidivision_knowledge_pack.md` thành tệp Knowledge Base hoàn chỉnh."
                ]
            },
            {
                "title": "Chặng 2: Xây dựng và Tối ưu hóa Chatbot chuyên biệt trên Gemini Gems (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)",
                "substeps": [
                    "Soạn thảo bộ Instructions 4 khối đạt chuẩn doanh nghiệp trên Google Docs, tích hợp đầy đủ công thức tính toán và rào chắn an toàn thông tin.",
                    "Khởi tạo Gem trên `Gem manager` với tên gọi chính thức `Masan Capstone - Trợ Lý Chuyên Biệt [Tên Đơn Vị]` và tải tệp Knowledge Base lên mục `Knowledge`.",
                    "Thực hiện chạy thử nghiệm ban đầu 3 kịch bản trong khung `Preview` để hiệu chỉnh giọng điệu và kiểm tra khả năng trích dẫn căn cứ."
                ]
            },
            {
                "title": "Chặng 3: Thực thi bộ 20 Test Cases toàn diện và Đối sánh với chuẩn Benchmark Masan (Phân tích — 20 phút — 3.0 điểm)",
                "substeps": [
                    "Thiết lập ma trận 20 Test Cases bao phủ 5 chiều kiểm định: Độ chính xác chính sách (6 ca), Xử lý điều kiện biên (4 ca), Tình huống đối kháng gài bẫy (4 ca), Khả năng từ chối ngoài phạm vi (3 ca) và Tính nhất quán định dạng (3 ca).",
                    "Thực thi kiểm thử độc lập tuần tự từng kịch bản trên khung `Preview` của Gem, ghi nhận chi tiết kết quả phản hồi thực tế.",
                    "Lập bảng đối soát so sánh các chỉ số đạt được của Gem với chuẩn Benchmark của Tập đoàn Masan (Điểm chính xác, Số ca ảo giác, Tỷ lệ PASS)."
                ]
            },
            {
                "title": "Chặng 4: Xây dựng Kịch bản Demo trực tiếp và Báo cáo đánh giá hiệu quả, giới hạn thực tế (Sáng tạo — 20 phút — 2.5 điểm)",
                "substeps": [
                    "Xây dựng kịch bản Demo trực tiếp gồm 3 tình huống ấn tượng nhất để báo cáo trước hội đồng thẩm định.",
                    "Đánh giá khách quan các giá trị gia tăng (tiết kiệm thời gian, chuẩn hóa thông tin) cùng những giới hạn công nghệ còn tồn tại của mô hình AI.",
                    "Đề xuất lộ trình 3 giai đoạn để mở rộng triển khai trợ lý ảo trên toàn bộ chuỗi cung ứng của Tập đoàn Masan."
                ]
            }
        ],
        "deliverables": [
            "**Báo cáo phân tích Benchmark và Kế hoạch giải pháp:** File Google Sheets đối soát số liệu và bản thuyết minh mục tiêu dự án.",
            "**Tài liệu Instructions và Knowledge Base hoàn thiện:** Bản đặc tả hệ thống và cẩm nang tri thức chuyên biệt trên Google Docs.",
            "**Capstone Gem hoàn chỉnh trên hệ thống:** Trợ lý ảo hoạt động ổn định trên `Gem manager` sẵn sàng kiểm thử.",
            "**Hồ sơ nghiệm thu 20 Test Cases & Kịch bản Demo:** Bảng tổng hợp kết quả kiểm thử toàn diện và bài trình bày báo cáo tốt nghiệp môn học."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích Benchmark và thiết kế giải pháp chiến lược (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Bóc tách số liệu Benchmark chính xác 100%, xác lập mục tiêu dự án sắc bén, cấu trúc tệp Knowledge Base chuyên nghiệp và bao quát đầy đủ quy chế đơn vị thành viên.",
                "good": "(1.4 – 1.7): Đúng số liệu Benchmark nhưng phần thuyết minh mục tiêu nghiệp vụ còn hơi khái quát.",
                "average": "(1.0 – 1.3): Số liệu đối soát chưa đầy đủ hoặc tệp Knowledge Base còn chứa một số thông tin chưa được chuẩn hóa.",
                "poor": "(< 1.0): Báo cáo sơ sài, không thể hiện được sự gắn kết với bài toán thực tế của Masan."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế Instructions và cấu hình Capstone Gem (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Bộ Instructions 4 khối xuất sắc, logic tính toán chiết khấu chặt chẽ, cấu hình Gem hoàn hảo trên hệ thống và tích hợp Knowledge Base không lỗi.",
                "good": "(1.8 – 2.1): Cấu hình thành công nhưng phần quy định rào chắn chống can thiệp hệ thống chưa thật sự chi tiết.",
                "average": "(1.3 – 1.7): Instructions còn lẫn lộn giữa Khối 2 và Khối 3, tệp đính kèm chưa được định dạng tối ưu.",
                "poor": "(< 1.3): Không hoàn thành việc khởi tạo Gem hoặc Instructions thiếu các khối chức năng quan trọng."
            },
            {
                "name": "Tiêu chí 3 — Thực thi 20 Test Cases và đối soát Benchmark (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Thực thi nghiêm túc đủ 20 Test Cases bao phủ cả 5 chiều kiểm định, kết quả phản hồi vượt chuẩn Benchmark của Tập đoàn (Điểm chính xác ≥ 9,0; 0 ca ảo giác thông tin).",
                "good": "(2.1 – 2.6): Chạy đủ 20 Test Cases nhưng phần phân tích đối soát với chuẩn Benchmark còn vắn tắt.",
                "average": "(1.5 – 2.0): Chỉ thực hiện từ 10–14 Test Cases hoặc Gem vẫn mắc lỗi ảo giác ở các ca đối kháng phức tạp.",
                "poor": "(< 1.5): Thiếu dữ liệu kiểm thử thực tế hoặc kết quả không đạt chuẩn nghiệm thu."
            },
            {
                "name": "Tiêu chí 4 — Kịch bản Demo, đánh giá giới hạn và lộ trình triển khai (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Kịch bản Demo sắc sảo, đánh giá trung thực và sâu sắc các giới hạn công nghệ của AI, lộ trình triển khai 3 giai đoạn logic và có tính khả thi thương mại cao.",
                "good": "(1.8 – 2.1): Có kịch bản Demo tốt nhưng phần đề xuất lộ trình mở rộng còn mang tính lý thuyết.",
                "average": "(1.3 – 1.7): Kịch bản Demo đơn giản, chưa làm nổi bật được năng lực giải quyết vấn đề của sản phẩm.",
                "poor": "(< 1.3): Thiếu kịch bản Demo và không nêu được định hướng phát triển thực tế."
            }
        ],
        "submission_notes": [
            "Thời lượng thực hành tại lớp là 60 phút; đây là bài thực hành tổng kết cuối môn học (Final Capstone Project).",
            "Mỗi nhóm chuẩn bị sẵn sàng tệp Gem và bài thuyết minh để tham gia phần phản biện trước hội đồng thẩm định.",
            "Giảng viên tổng kết đánh giá năng lực ứng dụng AI của sinh viên dựa trên mức độ hoàn thiện của sản phẩm và khả năng kiểm soát an toàn thông tin."
        ],
        "ws_links": [
            "- **Đường dẫn tệp Google Docs chứa Instructions và Knowledge Base Capstone (Chế độ Viewer):**\n  `https://docs.google.com/document/d/............................................................`",
            "- **Đường dẫn tệp Google Sheets đối soát Benchmark và 20 Test Cases (Chế độ Viewer):**\n  `https://docs.google.com/spreadsheets/d/........................................................`"
        ],
        "ws_checklist": [
            "Đã phân tích đối soát chỉ số Benchmark Tập đoàn Masan trên Google Sheets.",
            "Đã hoàn thiện bộ Instructions 4 khối và tệp Knowledge Base trên Google Docs.",
            "Đã khởi tạo thành công Capstone Gem trên `Gem manager` và liên kết dữ liệu.",
            "Đã thực thi đủ 20 Test Cases, đối sánh chuẩn mực và xây dựng kịch bản Demo trực tiếp."
        ],
        "ws_tasks": [
            {
                "heading": "Chặng 1: Phân tích Benchmark Tập đoàn Masan và Đặc tả giải pháp (2.0 điểm)",
                "body": (
                    "- **Đơn vị thành viên được lựa chọn:** ...................................................................................................\n"
                    "- **Chỉ số Benchmark đối soát từ `masan_capstone_chatbot_benchmark.csv` (160 bản ghi):**\n"
                    "  - Điểm `Response_Accuracy_Score_10` trung bình: ........../10 (Chuẩn Tập đoàn: ≥ 8,8)\n"
                    "  - Tổng số ca `Hallucination_Count`: .......... ca (Chuẩn Tập đoàn: ≤ 2 ca/đơn vị)\n"
                    "  - Tỷ lệ trạng thái `PASS`: ..........% (Chuẩn Tập đoàn: ≥ 90%)\n"
                    "- **Tuyên ngôn giá trị và 3 bài toán nghiệp vụ trọng tâm của Capstone Gem:**\n"
                    "  1. ........................................................................................................................................\n"
                    "  2. ........................................................................................................................................\n"
                    "  3. ........................................................................................................................................"
                )
            },
            {
                "heading": "Chặng 2: Cấu hình Capstone Gem trên hệ thống và Cấu trúc Knowledge Base (2.5 điểm)",
                "body": (
                    "- **Tên Gem chính thức (`Name`):** Masan Capstone - Trợ Lý Chuyên Biệt [Tên Đơn Vị]\n"
                    "- **Tệp Knowledge Base sạch đã nạp:** `Masan_[DonVi]_KB_Final.md` (Dung lượng: .......... KB)\n"
                    "- **Các nguyên tắc rào chắn an toàn thông tin thiết lập trong Khối 4 của Instructions:**\n"
                    "  .......................................................................................................................................\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Chặng 3: Kết quả thực thi 20 Test Cases và Đối sánh chuẩn Benchmark (3.0 điểm)",
                "body": (
                    wrap_table(
                        "| Chiều kiểm định | Số ca thực thi | Điểm chính xác TB | Số ca ảo giác | Tỷ lệ PASS (%) | Đối sánh Benchmark |\n"
                        "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
                        "| **Độ chính xác chính sách** | 6 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Xử lý điều kiện biên** | 4 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Tình huống đối kháng gài bẫy** | 4 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Từ chối ngoài phạm vi** | 3 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **Tính nhất quán định dạng** | 3 ca | ...../10 | ..... ca | .....% | Vượt / Chưa đạt |\n"
                        "| **TỔNG HỢP TOÀN DỰ ÁN** | **20 ca** | **...../10** | **..... ca** | **.....%** | **VƯỢT CHUẨN** |"
                    )
                )
            },
            {
                "heading": "Chặng 4: Kịch bản Demo trực tiếp và Lộ trình triển khai thực tế (2.5 điểm)",
                "body": (
                    "- **Kịch bản Demo trực tiếp (3 tình huống thuyết trình trước Hội đồng):**\n"
                    "  1. *Tình huống 1 (Truy vấn tiêu chuẩn):* .....................................................................................................\n"
                    "  2. *Tình huống 2 (Xử lý điều kiện biên phức tạp):* ...........................................................................................\n"
                    "  3. *Tình huống 3 (Kháng cự câu hỏi bẫy đối kháng):* ........................................................................................\n"
                    "- **Đánh giá các giới hạn công nghệ cần lưu ý:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Lộ trình 3 giai đoạn mở rộng triển khai tại Tập đoàn Masan:**\n"
                    "  - *Giai đoạn 1 (Thử nghiệm):* ................................................................................................................\n"
                    "  - *Giai đoạn 2 (Chuẩn hóa quy trình):* ...................................................................................................\n"
                    "  - *Giai đoạn 3 (Tích hợp toàn diện):* ...................................................................................................."
                )
            }
        ]
    }
}


# ==============================================================================
# PHẦN 3: RENDER BÀI THỰC HÀNH (Practical_Lab.md) & PHIẾU BÀI LÀM
# ==============================================================================

def render_remediated_lab(session: dict, spec: dict) -> str:
    code = session["code"]
    num_str = f"{session['num']:02d}"
    clos_lines = [f"  - `{c}`: {CLOS[c]}" for c in session["clos"]]

    # Đọc trực tiếp kích thước CSV thực tế trên đĩa
    ds_dir = os.path.join(COURSE_DIR, session["folder"], "Datasets")
    csv1_path = os.path.join(ds_dir, session["dataset_csv"])
    r1, cols1 = read_csv_meta(csv1_path)
    cols1_str = ", ".join(f"`{c}`" for c in cols1)

    comp_csv_name = session.get("dataset_companion_csv")
    comp_bullet = ""
    if comp_csv_name:
        csv2_path = os.path.join(ds_dir, comp_csv_name)
        if os.path.exists(csv2_path):
            r2, cols2 = read_csv_meta(csv2_path)
            cols2_str = ", ".join(f"`{c}`" for c in cols2)
            comp_bullet = f"- **Tệp dữ liệu đa điều kiện mở rộng:** `Datasets/{comp_csv_name}` ({r2} bản ghi × {len(cols2)} cột: {cols2_str})."

    pack_bullet = ""
    if "pack_md_note" in spec:
        pack_bullet = f"- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** {spec['pack_md_note']}."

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
    lines.append("- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.")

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
        f"- **Tệp dữ liệu chính của buổi học:** `Datasets/{session['dataset_csv']}` ({r1} bản ghi × {len(cols1)} cột).",
        f"- **Các trường dữ liệu:** {cols1_str}.",
        "- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
        f"- **Chỉ số đối soát chuẩn:** {spec['control_totals']}",
    ])
    if comp_bullet:
        lines.append(comp_bullet)
    if pack_bullet:
        lines.append(pack_bullet)
    lines.extend([
        f"- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.",
        "",
        "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*",
        "",
        "---",
        "",
        "## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành",
        "",
        "### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành",
    ])
    for step in spec["tool_steps"]:
        lines.append(step)

    for task in spec["tasks"]:
        lines.extend([
            "",
            f"### {task['title']}",
        ])
        for s_idx, substep in enumerate(task["substeps"], 1):
            lines.append(f"{s_idx}. {substep}")

    lines.extend([
        "",
        "---",
        "",
        "## 4. Yêu cầu sản phẩm bàn giao",
    ])
    for d_idx, deliv in enumerate(spec["deliverables"], 1):
        lines.append(f"{d_idx}. {deliv}")

    lines.extend([
        "",
        "---",
        "",
        "## 5. Tiêu chí đánh giá sản phẩm (Rubric)",
        "Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):",
        "",
    ])
    for crit in spec["rubric"]:
        lines.extend([
            f"- **{crit['name']}:**",
            f"  - *Xuất sắc {crit['excellent']}",
            f"  - *Khá {crit['good']}",
            f"  - *Trung bình {crit['average']}",
            f"  - *Chưa đạt {crit['poor']}",
        ])

    lines.extend([
        "",
        "---",
        "",
        "## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài",
    ])
    for note in spec["submission_notes"]:
        lines.append(f"- {note}")

    return "\\n".join(lines)


def render_remediated_worksheet(session: dict, spec: dict) -> str:
    code = session["code"]
    num_str = f"{session['num']:02d}"

    lines = [
        f"# Phiếu trình bày bài làm Session {num_str}: {session['title']} — {spec['subtitle']}",
        "",
        f"- **Học phần:** `AI101` — AI Foundation",
        f"- **Buổi học:** Session {num_str} — {session['title']} ({spec['session_kind_label']})",
        f"- **Doanh nghiệp tình huống:** {session['enterprise_full']}",
        f"- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`",
        f"- **Thời lượng thực hành tại lớp:** {spec['duration']}",
        f"- **Công cụ thực hành sử dụng:** {spec['tools']}",
        "",
        "---",
        "",
        "## 1. Thông tin lưu trữ và liên kết sản phẩm số",
    ]
    for link in spec["ws_links"]:
        lines.append(link)

    lines.extend([
        "",
        "---",
        "",
        "## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)",
    ])
    for chk in spec["ws_checklist"]:
        lines.append(f"- [ ] {chk}")

    lines.extend([
        "",
        "---",
        "",
        "## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ",
    ])
    for task_sec in spec["ws_tasks"]:
        lines.extend([
            "",
            f"### {task_sec['heading']}",
            task_sec["body"],
        ])

    lines.extend([
        "",
        "---",
        "",
        "## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học",
        "- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`",
        "- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**",
        "  .......................................................................................................................................",
        "- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**",
        "  .......................................................................................................................................",
    ])

    return "\\n".join(lines)


# ==============================================================================
# PHẦN 4: HÀM THỰC THI CHÍNH & KIỂM ĐỊNH TOÀN DIỆN
# ==============================================================================

def main():
    print("================================================================================")
    print("BẮT ĐẦU CHUẨN HÓA DOMAIN B: 10 BÀI THỰC HÀNH & 10 PHIẾU BÀI LÀM (AI101)")
    print("================================================================================")

    # 1. Rà soát tài liệu chung và tài liệu datasets
    mod_docs = remediate_common_and_dataset_docs()
    print(f"-> Đã rà soát và chuẩn hóa {mod_docs} tệp tài liệu tham chiếu / Datasets.")

    # 2. Xử lý 10 Session BTTH
    written_labs = []
    written_ws = []
    for s in SESSIONS:
        code = s["code"]
        num_str = f"{s['num']:02d}"
        s_folder = s["folder"]
        btth_dir = os.path.join(COURSE_DIR, s_folder, "BTTH")
        os.makedirs(btth_dir, exist_ok=True)

        spec = REMEDIATED_SPECS[code]

        lab_md = render_remediated_lab(s, spec)
        lab_path = os.path.join(btth_dir, f"AI101_{code}_Practical_Lab.md")
        backup_and_write(lab_path, lab_md)
        written_labs.append(lab_path)

        ws_md = render_remediated_worksheet(s, spec)
        ws_path = os.path.join(btth_dir, f"AI101_{code}_Phieu_Trinh_Bay_Bai_Lam.md")
        backup_and_write(ws_path, ws_md)
        written_ws.append(ws_path)

        print(f"  [{code}] Backed up & wrote Practical Lab + Worksheet: {spec['duration']} - 4 Tasks")

    # 3. Kiểm định tự động chất lượng toàn diện
    print("\\n--- BẮT ĐẦU KIỂM ĐỊNH TỰ ĐỘNG CHẤT LƯỢNG DOMAIN B ---")
    assert len(written_labs) == 10, f"Thiếu Practical Lab: {len(written_labs)}"
    assert len(written_ws) == 10, f"Thiếu Worksheet: {len(written_ws)}"

    for l_path in written_labs:
        fname = os.path.basename(l_path)
        s_num = int(re.search(r"S(\d{2})", fname).group(1))
        with open(l_path, "r", encoding="utf-8") as f:
            c = f.read()
        low_c = c.lower()

        # Đúng 4 nhiệm vụ (không có nhiệm vụ 5 / chặng 5)
        task_hdrs = re.findall(r"^### (?:Nhiệm vụ|Chặng) \\d+:.*$", c, flags=re.M)
        assert len(task_hdrs) == 4, f"{fname}: có {len(task_hdrs)} nhiệm vụ (yêu cầu đúng 4) -> {task_hdrs}"

        # Tiêu đề nhiệm vụ đủ nhãn tư duy và thời lượng
        for th in task_hdrs:
            assert "phút" in th.lower(), f"{fname}: tiêu đề thiếu thời lượng phút -> {th}"
            assert any(k in th.lower() for k in ("vận dụng", "phân tích", "sáng tạo")), f"{fname}: thiếu mức độ tư duy -> {th}"

        # Kiểm tra thời lượng khớp buổi học
        dur_match = re.search(r"Thời lượng thực hành tại lớp:\*\* (\\d+) phút", c)
        assert dur_match, f"{fname}: thiếu dòng thời lượng"
        tot_dur = int(dur_match.group(1))
        if s_num in (1, 2, 4, 6, 7):
            assert tot_dur == 30, f"{fname}: buổi LT phải là 30 phút, got {tot_dur}"
        else:
            assert tot_dur == 60, f"{fname}: buổi TH phải là 60 phút, got {tot_dur}"

        # Kiểm tra Rubric thang 10, 0 bảng markdown table
        m_rub = re.search(r"## 5\\. Tiêu chí đánh giá sản phẩm \\(Rubric\\)(.*?)## 6\\.", c, flags=re.S)
        assert m_rub, f"{fname}: thiếu mục Rubric"
        rub_text = m_rub.group(1)
        assert "|" not in rub_text, f"{fname}: Rubric chứa ký tự '|' (yêu cầu 100% bullet list)"
        assert "10.0 điểm" in c, f"{fname}: thiếu thang điểm 10.0"

        # Kiểm tra chống Scope Leakage
        if s_num <= 6:
            assert "gem manager" not in low_c, f"{fname}: rò rỉ Gem manager ở S{s_num}"
            assert "+ new gem" not in low_c, f"{fname}: rò rỉ + New Gem ở S{s_num}"
        if s_num <= 5:
            assert "instructions 4 khối" not in low_c, f"{fname}: rò rỉ Instructions 4 khối ở S{s_num}"
            assert "ai chatbot" not in low_c, f"{fname}: rò rỉ AI Chatbot ở S{s_num}"
        if s_num <= 3:
            assert "few-shot" not in low_c, f"{fname}: rò rỉ Few-shot ở S{s_num}"
            assert "prompt chaining" not in low_c, f"{fname}: rò rỉ Prompt Chaining ở S{s_num}"
        if s_num == 1:
            assert "rctco" not in low_c, f"{fname}: rò rỉ RCTCO ở S01"
            assert "0[0-9]{9}" not in c, f"{fname}: rò rỉ Regex 0[0-9]{9} ở S01"
            assert "countifs" not in low_c and "averageif" not in low_c, f"{fname}: rò rỉ hàm COUNTIFS/AVERAGEIF ở S01"

        # 0 từ cấm, 0 emoji
        assert not EMOJI_PATTERN.search(c), f"{fname}: chứa Unicode emoji"
        for fw in FORBIDDEN_SUBSTRINGS:
            assert fw not in low_c, f"{fname}: chứa từ cấm/khẩu ngữ '{fw}'"

    for w_path in written_ws:
        fname = os.path.basename(w_path)
        s_num = int(re.search(r"S(\d{2})", fname).group(1))
        with open(w_path, "r", encoding="utf-8") as f:
            c = f.read()
        low_c = c.lower()

        # Khớp đúng 4 nhiệm vụ
        sec_hdrs = re.findall(r"^### (?:Nhiệm vụ|Chặng) \\d+:.*$", c, flags=re.M)
        assert len(sec_hdrs) == 4, f"{fname}: phiếu có {len(sec_hdrs)} mục (yêu cầu 4) -> {sec_hdrs}"

        # Bọc thẻ chống tràn cho bảng
        if "| :---" in c:
            assert '<div class="overflow-x-auto">' in c, f"{fname}: bảng chưa bọc trong thẻ overflow-x-auto"

        # Không rò rỉ Gems ở S01–S06
        if s_num <= 6:
            assert "gemini gems" not in low_c, f"{fname}: rò rỉ Gemini Gems ở S{s_num}"

        assert not EMOJI_PATTERN.search(c), f"{fname}: chứa Unicode emoji"
        for fw in FORBIDDEN_SUBSTRINGS:
            assert fw not in low_c, f"{fname}: chứa từ cấm/khẩu ngữ '{fw}'"

    print("================================================================================")
    print("KIỂM ĐỊNH PASS 100%: Toàn bộ 20 tệp BTTH (10 Labs + 10 Worksheets) đạt chuẩn!")
    print("  - Đúng 4 nhiệm vụ kế thừa kèm nhãn tư duy, thời lượng và điểm số chuẩn.")
    print("  - Không còn nhiệm vụ 5 không có điểm số; Rubric 100% Bullet List.")
    print("  - Thông số CSV chính xác 100% từ ổ đĩa và chỉ khai báo DUY NHẤT 1 lần.")
    print("  - 0 Scope Leakage tại S01–S06; 0 từ cấm; 0 Unicode emoji.")
    print("================================================================================")


if __name__ == "__main__":
    main()
'''

with open(BASE_SCRIPT, "w", encoding="utf-8", newline="\n") as f:
    f.write(current_content.strip() + "\n" + APPEND_CONTENT.strip() + "\n")

print(f"Appended S06..S10, renderers, and main to {BASE_SCRIPT} successfully!")
