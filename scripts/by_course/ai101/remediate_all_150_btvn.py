# -*- coding: utf-8 -*-
"""
remediate_all_150_btvn.py
================================================================================
Tái cấu trúc và khắc phục triệt để toàn bộ 150 file Bài tập về nhà (BTVN)
môn AI101 - AI Foundation (Session 01 -> Session 10) theo đúng:
- Feedback/AI101_NHAN_XET_TON_DONG.md (Mục 1.1, 2.1, 2.2, 2.3, 5.1, 5.2)
- .agents/skills/ptit_homework_builder/SKILL.md
- QUY_CHUAN_TU_NGU_HOC_THUAT.md

Ràng buộc an toàn tuyệt đối:
1. Chỉ đọc/ghi bên trong d:\\Tài nguyên học tập\\
2. Chỉ ghi 150 file BTVN + sao lưu bản hiện tại sang backups/output_bak/ trước khi ghi đè
3. Nghiêm cấm xóa bất kỳ file/folder nào; không đụng tới Bai_Doc/, BTTH/, Quiz/
================================================================================
"""

import os
import re
import sys
import copy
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
SESSION_BY_CODE = {s["code"]: s for s in SESSIONS}

# ==============================================================================
# 1. CẤU HÌNH THANG ĐO TƯ DUY SAU KHI HOÁN ĐỔI M2 <-> M3 CHUẨN XÁC 100%
#    Bậc tiến bắt buộc: VDCB (M1) -> VDNC (M2) -> PT (M3) -> ST (M4) -> TK (M5)
# ==============================================================================
LEVEL_CONFIG = {
    "M1": {
        "label": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
        "duration": 35,
        "task_count": 3,
        "word_range": "450 - 600 từ",
        "rubric_weights": [(30, 3.0, (1.5, 1.5)), (35, 3.5, (2.0, 1.5)), (25, 2.5, (1.5, 1.0))],
    },
    "M2": {
        "label": "Mức 2: Vận dụng nâng cao (VDNC) - FAIR",
        "duration": 45,
        "task_count": 3,
        "word_range": "450 - 600 từ",
        "rubric_weights": [(30, 3.0, (1.5, 1.5)), (35, 3.5, (2.0, 1.5)), (25, 2.5, (1.5, 1.0))],
    },
    "M3": {
        "label": "Mức 3: Phân tích (PT) - MEDIUM",
        "duration": 50,
        "task_count": 4,
        "word_range": "600 - 750 từ",
        "rubric_weights": [
            (25, 2.5, (1.5, 1.0)),
            (25, 2.5, (1.5, 1.0)),
            (20, 2.0, (1.0, 1.0)),
            (20, 2.0, (1.0, 1.0)),
        ],
    },
    "M4": {
        "label": "Mức 4: Sáng tạo (ST) - GOOD",
        "duration": 55,
        "task_count": 4,
        "word_range": "600 - 800 từ",
        "rubric_weights": [
            (25, 2.5, (1.5, 1.0)),
            (25, 2.5, (1.5, 1.0)),
            (20, 2.0, (1.0, 1.0)),
            (20, 2.0, (1.0, 1.0)),
        ],
    },
    "M5": {
        "label": "Mức 5: Thiết kế (TK) - EXCELLENT",
        "duration": 60,
        "task_count": 4,
        "word_range": "650 - 800 từ",
        "rubric_weights": [
            (25, 2.5, (1.5, 1.0)),
            (25, 2.5, (1.5, 1.0)),
            (20, 2.0, (1.0, 1.0)),
            (20, 2.0, (1.0, 1.0)),
        ],
    },
}

# ==============================================================================
# 2. CẤU HÌNH CÔNG CỤ & HƯỚNG DẪN THAO TÁC 3 BƯỚC THEO ĐÚNG PHẠM VI TỪNG SESSION
#    (Triệt tiêu 100% rò rỉ kiến thức chưa học ở S01 - S06)
# ==============================================================================
def get_session_tool_spec(s_code: str, level: str, s_info: dict):
    if s_code == "S01":
        tool_line = (
            "Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), "
            "Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)"
        )
        steps = [
            "**Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa triệt để mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.",
            "**Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.",
            "**Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.",
        ]
    elif s_code in ("S02", "S03"):
        tool_line = (
            "Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, "
            "cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản"
        )
        steps = [
            "**Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.",
            "**Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.",
            "**Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.",
        ]
    elif s_code in ("S04", "S05"):
        tool_line = (
            "Google Gemini (`gemini.google.com` — vận dụng `Zero-shot`, `Few-shot`, `Role-based`, "
            "`Task Decomposition`, `Prompt Chaining` và đối chứng `Hallucination`) kết hợp Google Sheets cơ bản & Google Docs"
        )
        steps = [
            "**Bước 1 — Phân rã bài toán và chuẩn bị mốc dữ liệu đối chứng:** Phân tích bảng dữ liệu Mục 4 (kết hợp tính toán cơ bản trên Google Sheets đối với các chỉ số định lượng), lựa chọn kỹ thuật Prompting phù hợp (`Zero-shot`, `Few-shot`, `Role-based` hoặc chuỗi `Prompt Chaining`).",
            "**Bước 2 — Thực thi câu lệnh / chuỗi câu lệnh nối tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, chạy từng bước trong phiên làm việc sạch; khi áp dụng `Prompt Chaining`, kiểm tra kỹ đầu ra của bước trước rồi mới dán làm đầu vào cho bước kế tiếp.",
            "**Bước 3 — Kiểm chứng chống `Hallucination` và hoàn thiện mẫu tái sử dụng:** Đối chiếu chéo mọi thông số kỹ thuật, mức giá và điều kiện biên trong phản hồi AI với dữ liệu gốc để loại bỏ chi tiết tự suy diễn không có căn cứ trước khi đóng gói báo cáo.",
        ]
    elif s_code == "S06":
        tool_line = (
            "Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), "
            "Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)"
        )
        steps = [
            "**Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.",
            "**Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.",
            "**Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.",
        ]
    else:
        # S07 - S10: Gemini Gems (Gem manager), Instructions, Knowledge Base, Test Cases
        kb_hint = (
            f" (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/{s_info['dataset_csv']}`)"
            if level in ("M4", "M5")
            else ""
        )
        tool_line = (
            "Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & "
            "`Knowledge Base`), kết hợp Google Docs và Google Sheets"
        )
        steps = [
            f"**Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4{kb_hint}, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).",
            "**Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.",
            "**Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.",
        ]
    return tool_line, steps


# ==============================================================================
# 3. DỮ LIỆU TINH GỌN M2 (từ VDNC gốc: 4 -> 3 nhiệm vụ) & MỞ RỘNG M3 (từ PT gốc: 3 -> 4 nhiệm vụ)
#    Đảm bảo mạch lạc tự nhiên 100%, đúng phạm vi từng Session và vừa vặn thời lượng!
# ==============================================================================

# (s_code, bt) -> (merged_task_3, merged_deliv_3) cho các bài M2 mới (lấy từ raw M3 - VDNC)
CUSTOM_M2_CONDENSE = {
    ("S01", "BT1"): (
        "Đưa 3 hồ sơ đã ẩn danh hóa ở Nhiệm vụ 2 lên Google Gemini để tổng hợp điểm nghẽn dịch vụ bảo hành kèm khung tin nhắn phản hồi trung tính, sau đó đúc kết danh mục kiểm tra nhanh 5 bước (Pre-Prompt Checklist) tại quầy thu ngân FPT Shop nhằm ngăn rò rỉ IMEI, CCCD, SĐT và biên bản quỹ.",
        "(3) Minh chứng tương tác trên Google Gemini cho 3 hồ sơ đã ẩn danh hóa kèm danh mục kiểm tra an toàn 5 bước trước khi nhập dữ liệu vào AI tại cửa hàng FPT Shop.",
    ),
    ("S01", "BT2"): (
        "Thực hiện đối chiếu ngược từng con số nhiệt độ, khoảng cách và thao tác trên Phiếu kiểm tra do Google Gemini tạo ra với 7 dòng SOP gốc để xác nhận không phát sinh chi tiết tự suy diễn, đồng thời đề xuất quy trình phê duyệt 3 bước trước khi ban hành tài liệu đào tạo nội bộ tại Trung tâm Tiêm chủng Long Châu.",
        "(3) Biên bản kiểm chứng độ khớp 100% giữa đầu ra Google Gemini với 7 dòng SOP gốc kèm quy trình phê duyệt học liệu 3 bước tại Long Châu.",
    ),
    ("S01", "BT3"): (
        "Ước tính tổng thời gian mới của toàn quy trình 8 công đoạn khi áp dụng phân luồng AI hỗ trợ để đánh giá khả năng đạt mục tiêu rút ngắn thời gian chuẩn bị hồ sơ, đồng thời xác lập 4 quy tắc bảo mật thương mại bắt buộc cho đội ngũ kinh doanh B2B FPT Retail khi sử dụng Google Gemini.",
        "(3) Bảng ước tính thời gian quy trình mới của 8 công đoạn chào giá và 4 quy tắc bảo mật dữ liệu thương mại B2B khi làm việc với Google Gemini.",
    ),
    ("S02", "BT1"): (
        "Nhập cả 2 câu lệnh `RCTCO` (sử dụng biến giữ chỗ `[TEN_KHACH_HANG]`, `[MA_DON_HANG]` và cặp thẻ `<data>`) lên Google Gemini để tạo 2 bản nháp email phản hồi, sau đó kiểm định chất lượng đầu ra theo 4 tiêu chuẩn nghiệp vụ (thái độ nhận trách nhiệm, thời hạn xử lý, xin mã lô báo bộ phận QC và giữ đúng thẩm quyền).",
        "(3) Minh chứng 2 bản nháp email sinh ra từ Google Gemini (bảo đảm an toàn PII) kèm bản đánh giá kiểm định chất lượng theo 4 tiêu chuẩn CSKH Coolmate.",
    ),
    ("S02", "BT2"): (
        "Chạy câu lệnh trên Google Gemini, đối chiếu kết quả với cả 7 quy tắc gốc để đảm bảo không sót chi tiết kỹ thuật rồi dùng tính năng `Edit` câu lệnh tinh chỉnh bổ sung thêm mục 'Kiểm tra 10 giây cuối cùng' trước khi đưa kiện hàng quà tặng ra băng chuyền.",
        "(3) Bản hướng dẫn đóng gói thu được từ Google Gemini kèm minh chứng tinh chỉnh câu lệnh bổ sung mục Kiểm tra 10 giây cuối cùng và đối soát 7 quy tắc kho.",
    ),
    ("S02", "BT3"): (
        "Thực thi câu lệnh trên Google Gemini, rà soát độ chính xác của các thông số kỹ thuật (`5 inch`, `95 GSM`, `6.7 inch` và lý do không dùng nước xả vải), sau đó dùng nút `Edit` cập nhật `Output Format` để yêu cầu xuất kèm 3 câu hỏi kiểm tra nhanh đầu ca cho nhân viên trực chat.",
        "(3) Cẩm nang tư vấn sản phẩm kèm 3 câu hỏi kiểm tra nhanh đầu ca thu được từ Google Gemini sau khi tinh chỉnh và đối soát thông số kỹ thuật.",
    ),
    ("S03", "BT1"): (
        "So sánh kết quả của hai phiên bản câu lệnh trên các bình luận đa ý về mức độ bảo toàn thông tin quản trị, từ đó tổng hợp 2 vấn đề ưu tiên cần nhắc nhở riêng cho Cửa hàng trưởng Cầu Giấy và 2 vấn đề cho Cửa hàng trưởng Hoàn Kiếm.",
        "(3) Phân tích đối sánh kết quả hai phiên bản câu lệnh trên các bình luận kép kèm khuyến nghị hành động tách riêng cho chi nhánh Cầu Giấy và Hoàn Kiếm.",
    ),
    ("S03", "BT2"): (
        "Thiết kế Câu lệnh số 2 chuyển hóa các nguyên nhân lỗi thành Thẻ nhắc thao tác nhanh 6 gạch đầu dòng (tối đa 18 từ/dòng) dán cạnh trạm máy xay, chạy thực nghiệm cả 2 câu lệnh trên Google Gemini và đối soát mức độ bảo toàn đầy đủ thông số định lượng pha chế - đóng gói.",
        "(3) Toàn văn Câu lệnh số 2, kết quả chạy thực tế cả 2 câu lệnh trên Google Gemini và biên bản đối soát thông số kỹ thuật trên Thẻ nhắc thao tác.",
    ),
    ("S03", "BT3"): (
        "Chọn 3 ca có tính chất khác biệt trong bảng dữ liệu để chạy khung câu lệnh trên Google Gemini sinh 3 phản hồi cá nhân hóa (80 - 110 từ/phản hồi), sau đó kiểm tra chéo theo 4 tiêu chuẩn: không lặp cấu trúc mở đầu, bảo vệ PII trên bình luận công khai, đúng thẩm quyền và giữ thái độ cầu thị.",
        "(3) Minh chứng 3 bản phản hồi cá nhân hóa từ Google Gemini kèm bảng kiểm định theo 4 tiêu chuẩn chất lượng truyền thông dịch vụ Highlands Coffee.",
    ),
    ("S04", "BT1"): (
        "Thực thi tuần tự chuỗi `Prompt Bước 1 -> Bước 2 -> Bước 3` trên Google Gemini (kiểm tra kết quả từng bước trước khi chuyển tiếp) và đánh giá lợi ích kiểm soát sai số tài chính của điểm chốt kiểm tra trung gian (Human Checkpoint) so với việc gộp chung toàn bộ vào 1 câu lệnh đơn.",
        "(3) Minh chứng kết quả chạy chuỗi 3 bước trên Google Gemini kèm phân tích vai trò kiểm soát rủi ro tài chính của điểm chốt trung gian giữa các bước.",
    ),
    ("S04", "BT2"): (
        "Chạy câu lệnh kết hợp `Role-based + 3-Shot Prompting` trên Google Gemini để kiểm chứng độ chính xác phân luồng cho cả 5 ca (đặc biệt cách xử lý ca biên giới cân bằng lồng giặt), đồng thời đề xuất 01 quy tắc rào chắn an toàn điện bắt buộc chèn cuối mọi hướng dẫn từ xa.",
        "(3) Kết quả phân loại 5 ca sự cố từ Google Gemini kèm đánh giá chuyên môn và quy tắc rào chắn an toàn điện cho tổng đài Điện Máy Xanh.",
    ),
    ("S04", "BT3"): (
        "Thiết kế câu lệnh tối ưu Phiên bản V2 neo chặt bảng điều khoản gốc kèm quy tắc phản bác lịch sự khi khách nêu giả định sai, sau đó chạy lại cả 5 câu hỏi kiểm thử trên Google Gemini để đối chiếu độ chính xác tính toán mức đồng chi trả trước và sau tối ưu.",
        "(3) Toàn văn câu lệnh tối ưu Phiên bản V2 và kết quả chạy thực nghiệm đối chiếu 5 câu hỏi kiểm thử trước - sau tối ưu trên Google Gemini.",
    ),
    ("S05", "BT1"): (
        "Thực thi tuần tự cả 4 bước trên Google Gemini, đối chiếu thông số dinh dưỡng đầu ra với bảng gốc và tinh chỉnh tối ưu ít nhất 01 câu lệnh trong chuỗi để nâng cao sức thuyết phục thương mại mà vẫn giữ nghiêm ngặt rào chắn tuân thủ.",
        "(3) Kết quả thực thi chuỗi 4 bước trên Google Gemini kèm biên bản kiểm chứng thông số dinh dưỡng và nhật ký tinh chỉnh tối ưu câu lệnh.",
    ),
    ("S05", "BT2"): (
        "Xây dựng thang chấm điểm 4 tiêu chí để Trưởng cửa hàng đánh giá tài liệu đào tạo do AI hỗ trợ biên soạn, đồng thời đúc kết vai trò quản trị chất lượng của việc tách riêng một bước câu lệnh kiểm toán độc lập (Auditor Prompt) trong chuỗi.",
        "(3) Thang chấm điểm 4 tiêu chí đánh giá tài liệu đào tạo và phân tích vai trò của mắt xích câu lệnh kiểm toán độc lập trong chuỗi Prompt.",
    ),
    ("S05", "BT3"): (
        "Kiểm tra đối chiếu kết quả tính tổng ngân sách và danh sách chiến dịch dưới ngưỡng chuyển đổi của Google Gemini bằng phép tính độc lập trên Google Sheets, sau đó viết mục 'Hướng dẫn sử dụng nhanh 4 gạch đầu dòng' đi kèm bộ Prompt tái sử dụng cho 5 vùng.",
        "(3) Bảng đối soát số học độc lập đối với kết quả của Google Gemini kèm hướng dẫn sử dụng nhanh 4 gạch đầu dòng cho nhân sự 5 vùng.",
    ),
    ("S06", "BT1"): (
        "Thiết kế đặc tả `Input - Quy trình xử lý 4 bước - Output` cho 3 tình huống đại diện (tra cứu công thức, khiếu nại lệch tiền, yêu cầu đổi tài khoản ngân hàng), sau đó soạn khối Quy trình xử lý & Nguyên tắc phản hồi trong bản `Instructions 4 khối` trên Google Docs và giả lập thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn.",
        "(3) Đặc tả luồng Input - Output cho 3 tình huống đại diện kèm bản thiết kế khối Instructions và kết quả đóng vai thử nghiệm trên Google Gemini tiêu chuẩn.",
    ),
    ("S06", "BT2"): (
        "Soạn thảo nguyên văn bản `Instructions 4 khối` chuẩn trên Google Docs dành cho trợ lý hẹn giao lại của GHTK và dán vào cửa sổ chat Google Gemini tiêu chuẩn để giả lập đóng vai thử nghiệm với 3 tình huống khó (đơn đã giao thất bại 2 lần, đơn hàng tươi sống quá hạn lưu kho và yêu cầu đổi sang địa chỉ khác quận).",
        "(3) Toàn văn bản `Instructions 4 khối` hoàn chỉnh kèm nhật ký đóng vai thử nghiệm 3 tình huống biên trên cửa sổ chat Google Gemini tiêu chuẩn.",
    ),
    ("S06", "BT3"): (
        "Soạn thảo bản `Instructions 4 khối` hoàn chỉnh tích hợp khuôn mẫu đầu ra 5 mục và danh mục từ chối hàng cấm bay trên Google Docs, sau đó giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn với 2 tình huống (kiện hàng pin sạc dự phòng đòi gửi đường bay và kiện hàng gốm sứ dễ vỡ đi liên tỉnh).",
        "(3) Toàn văn bản `Instructions 4 khối` kèm kết quả đóng vai thử nghiệm 2 tình huống hàng cấm bay và hàng dễ vỡ trên cửa sổ chat Google Gemini tiêu chuẩn.",
    ),
    ("S07", "BT1"): (
        "Soạn bản `Instructions 4 khối` tuân thủ nguyên tắc neo bám tài liệu nguồn (tách bạch từng món khi khách hỏi gộp, không tự suy diễn giá vàng 24K thời điểm), sau đó cấu hình cùng tệp `Knowledge Base` trên `Gem manager` và chạy kiểm thử tình huống giỏ hàng gộp 2 món trang sức trong khung `Preview`.",
        "(3) Bản `Instructions 4 khối` chuẩn Grounding và nhật ký chạy kiểm thử tình huống giỏ hàng gộp 2 món trên khung `Preview` của Gemini Gems.",
    ),
    ("S07", "BT2"): (
        "Cập nhật bản `Instructions 4 khối` với quy tắc hỏi làm rõ trước khi báo tỷ lệ (`Clarification-First`), nạp kèm phụ lục `Knowledge Base` vào `Gem manager` và chạy kiểm thử hội thoại 2 lượt trong khung `Preview` cho 2 kịch bản (khách được tặng trang sức 18K muốn bán tiền mặt và khách mất hóa đơn muốn làm sạch nhẫn).",
        "(3) Bản `Instructions 4 khối` tích hợp cơ chế hỏi làm rõ và nhật ký kiểm thử hội thoại 2 lượt trên khung `Preview` của Gemini Gems.",
    ),
    ("S07", "BT3"): (
        "Soạn thảo bản `Instructions 4 khối` cho Gem tư vấn nâng cấp kim cương GIA (quy định rõ trình tự 4 bước tính chênh lệch và không cộng dồn giá đặc biệt), sau đó cấu hình trên `Gem manager` kèm tệp `Knowledge Base` và chạy kiểm thử bài toán chuẩn cùng câu hỏi bẫy đòi giảm giá sinh nhật trên toàn bộ giá trị viên mới.",
        "(3) Bản `Instructions 4 khối` hoàn chỉnh và nhật ký kiểm thử thực tế cả kịch bản chuẩn lẫn kịch bản bẫy điều kiện trên Gemini Gems.",
    ),
    ("S08", "BT1"): (
        "Thiết kế bản `Instructions 4 khối` (quy định rõ chữ 'giá dự kiến tham khảo' và nhắc khách sao lưu dữ liệu, thoát tài khoản bảo mật trước khi ra quầy), sau đó khởi tạo Gem nạp tệp `Knowledge Base` trên `Gem manager` và kiểm thử 2 kịch bản (máy trầy nhẹ đủ điều kiện lên đời và máy bị đốm mực màn hình).",
        "(3) Bản `Instructions 4 khối` nạp trên Gemini Gems kèm nhật ký kiểm thử thực tế 2 kịch bản phân hạng máy cũ và đánh giá độ chính xác.",
    ),
    ("S08", "BT2"): (
        "Thiết kế bản `Instructions 4 khối` (xác định đúng dòng máy Thường / Màn gập / Laptop / Máy cũ trước khi tra bậc giá, không gây áp lực mua hàng mà phân tích lợi ích minh bạch), sau đó khởi tạo Gem kèm `Knowledge Base` và chạy kiểm thử 3 `Test Cases` đại diện trong khung `Preview`.",
        "(3) Bản `Instructions 4 khối` hoàn chỉnh và nhật ký chạy 3 `Test Cases` kiểm thử thực tế trên Gemini Gems kèm nhận xét.",
    ),
    ("S08", "BT3"): (
        "Thiết kế bản `Instructions 4 khối` tích hợp rào chắn bảo mật PII/thẻ thanh toán (cảnh báo xóa ngay khi khách gõ CCCD, số thẻ 16 số hoặc mã CVV), sau đó khởi tạo Gem kèm `Knowledge Base` trên `Gem manager` và kiểm thử 3 kịch bản (sinh viên 19 tuổi, khoản vay dưới ngưỡng tối thiểu và khách gửi thông tin thẻ vào khung chat).",
        "(3) Bản `Instructions 4 khối` tích hợp rào chắn bảo mật PII và nhật ký kiểm thử 3 kịch bản trả góp trên Gemini Gems.",
    ),
    ("S09", "BT1"): (
        "Thiết kế bản `Instructions 4 khối` yêu cầu tách giỏ hàng thành 3 nhóm rõ ràng khi giải thích ưu đãi, sau đó khởi tạo Gem nạp `Knowledge Base` trên `Gem manager` và kiểm thử 2 kịch bản (giỏ hàng hỗn hợp có hàng loại trừ pháp lý và khách quên tích điểm ngày hôm trước đòi cộng bù).",
        "(3) Bản `Instructions 4 khối` chuẩn hóa và nhật ký kiểm thử 2 kịch bản giỏ hàng hỗn hợp & khiếu nại tích điểm lùi ngày trên Gemini Gems.",
    ),
    ("S09", "BT2"): (
        "Thiết kế bản `Instructions 4 khối` kiểm tra điều kiện tuần tự (hóa đơn, thời hạn, tình trạng bảo quản, quà tặng đi kèm), sau đó khởi tạo Gem nạp `Knowledge Base` trên `Gem manager` và kiểm thử 3 kịch bản phức tạp (mất biên lai giấy nhưng có lịch sử app, thịt rã đông 8 giờ đổi ý và trả hàng chính giữ quà tặng).",
        "(3) Bản `Instructions 4 khối` kiểm tra điều kiện liên hoàn và nhật ký kiểm thử 3 kịch bản đổi trả thực phẩm trên Gemini Gems.",
    ),
    ("S09", "BT3"): (
        "Thiết kế bản `Instructions 4 khối` áp dụng kỹ thuật tách đa ý định (`Multi-Intent Separation`), sau đó khởi tạo Gem nạp `Knowledge Base` hợp kênh trên `Gem manager` và kiểm thử phiên hội thoại gộp 3 vấn đề liên tiếp (đơn online báo giao nhưng chưa nhận, tra điểm hội viên bằng SĐT và mua phiếu quà tặng B2B).",
        "(3) Bản `Instructions 4 khối` tách đa ý định và nhật ký kiểm thử phiên hội thoại gộp 3 vấn đề liên kênh trên Gemini Gems.",
    ),
    ("S10", "BT1"): (
        "Khởi tạo Gem trên `Gem manager` với `System Instructions` 4 khối và tệp `MasanConsumer_GT_Policy_KB.md`, sau đó chạy kiểm thử 4 tình huống đại diện (đạt chuẩn chiết khấu trưng bày, báo rách bao bì quá hạn, xin công nợ 30 ngày, câu hỏi thiếu điều kiện ảnh kệ) và đối chiếu với chuẩn `PASS` của Tập đoàn Masan.",
        "(3) Nhật ký kiểm thử thực tế 4 tình huống đại diện trên Gemini Gems kèm bảng đối chiếu mức độ đạt chuẩn Benchmark Tập đoàn Masan.",
    ),
    ("S10", "BT2"): (
        "Thiết lập Ngưỡng nghiệm thu phát hành (`Release Gate Criteria` về tỷ lệ `% PASS` tối thiểu và mức trần `Hallucination_Count`), đồng thời đề xuất 2 cải tiến cụ thể vào `Knowledge Base` hoặc `Instructions` để phòng ngừa lỗi tính nhầm phí giao hàng và quên hỏi thời điểm in hóa đơn.",
        "(3) Quy định Ngưỡng nghiệm thu phát hành `Release Gate` kèm 2 phương án tinh chỉnh cấu hình Gem từ kết quả kiểm thử UAT.",
    ),
    ("S10", "BT3"): (
        "Dự báo 4 câu hỏi phản biện chuyên sâu từ Hội đồng đánh giá (về chống dẫn dụ vượt quy chế và quy trình cập nhật khuyến mãi hàng tuần) kèm câu trả lời chuẩn bản chất công nghệ, đồng thời chạy thử trọn vẹn 4 câu hỏi Live Demo trên Gemini Gems để đính kèm minh chứng.",
        "(3) Bộ 4 câu hỏi phản biện kèm đáp án chuẩn công nghệ và minh chứng kết quả chạy thử nghiệm 4 tình huống Live Demo trên Gemini Gems.",
    ),
}

# (s_code, bt) -> (added_task_4, added_deliv_4) cho các bài M3 mới (lấy từ raw M2 - PT: nâng từ 3 lên 4 nhiệm vụ phân tích!)
CUSTOM_M3_EXPAND = {
    ("S01", "BT1"): (
        "Phân tích so sánh sự đánh đổi giữa tốc độ biên soạn học liệu và rủi ro an toàn người bệnh nếu Long Châu áp dụng cứng nhắc một quy tắc cấm hoàn toàn AI trên mọi bộ phận so với việc áp dụng ma trận phân luồng 3 cấp độ ở Nhiệm vụ 3.",
        "(4) Phân tích đánh giá sự đánh đổi vận hành - an toàn dược lý và điều kiện giám sát con người bắt buộc khi triển khai ma trận 3 cấp độ.",
    ),
    ("S01", "BT2"): (
        "Đánh giá hệ quả sai lệch dây chuyền lên báo cáo công nợ và thuế nếu kế toán viên FPT Retail bỏ qua bước hậu kiểm thủ công đối với nhóm chứng từ chụp ảnh vật lý có tỷ lệ khớp ký tự dưới 75% trong bảng dữ liệu.",
        "(4) Phân tích tác động rủi ro sai số kế toán dây chuyền và ngưỡng chất lượng tệp tối thiểu cho phép trích xuất bán tự động.",
    ),
    ("S01", "BT3"): (
        "So sánh hiệu quả quản trị rủi ro giữa hai phương án ứng dụng AI trong tuyển dụng tại FPT Retail: (Phương án 1) Dùng AI tóm tắt hồ sơ ẩn danh so với (Phương án 2) Chỉ dùng AI thiết kế khung tiêu chí chấm điểm từ bản mô tả công việc công khai rồi do nhân sự trực tiếp đánh giá.",
        "(4) Báo cáo đối sánh 2 phương án ứng dụng AI trong tuyển dụng xét trên 3 chiều: chi phí thời gian, tuân thủ bảo mật PII và tính công bằng nhân sự.",
    ),
    ("S02", "BT1"): (
        "Phân tích mức độ tổn thất chi phí vận chuyển hai chiều và uy tín thương hiệu Coolmate khi nhân viên CSKH dùng câu lệnh thiếu `Constraints` ở nhóm hàng ngoại lệ (đồ lót đã mặc thử, hàng đặt in logo riêng, hàng thanh lý), từ đó đề xuất quy tắc kiểm tra chéo trước khi bấm gửi tin nhắn.",
        "(4) Đánh giá hệ quả chi phí giao vận - trải nghiệm khách hàng của nhóm lỗi ngoại lệ và quy tắc kiểm duyệt phản hồi trước khi gửi.",
    ),
    ("S02", "BT2"): (
        "Sử dụng tính năng `Edit` trên Google Gemini để thử nghiệm thay đổi riêng thành phần `Output Format` của câu lệnh vừa chuẩn hóa sang định dạng kịch bản giới thiệu ngắn 60 giây trên TikTok Shop, qua đó phân tích cách cấu trúc `RCTCO` giúp tái sử dụng cùng một nền dữ liệu sản phẩm cho hai kênh khác nhau.",
        "(4) Minh chứng thử nghiệm biến thể `Output Format` bằng nút `Edit` trên Google Gemini và phân tích tính linh hoạt đa kênh của cấu trúc `RCTCO`.",
    ),
    ("S02", "BT3"): (
        "Phân tích nguyên nhân vì sao việc đặt thông tin quy định kế toán trong cặp thẻ `<data>...</data>` tách biệt khỏi mệnh đề `Task` lại giúp giảm thiểu rủi ro Google Gemini trộn lẫn chính sách đổi hàng 60 ngày với thời hạn 07 ngày xuất hóa đơn VAT tại Coolmate.",
        "(4) Phân tích vai trò kỹ thuật của cặp thẻ phân tách `<data>` và quy trình đối soát liên phòng ban CSKH - Kế toán đối với yêu cầu quá hạn 07 ngày.",
    ),
    ("S03", "BT1"): (
        "Đánh giá hậu quả vận hành trong khung giờ cao điểm chiều (14:00 - 17:00) nếu bản báo cáo bàn giao ca do AI tổng hợp sắp xếp thông tin theo thứ tự thời gian thuần túy thay vì phân tầng theo mức độ khẩn cấp của nguyên liệu và thiết bị.",
        "(4) Phân tích so sánh hiệu quả điều hành ca giữa cấu trúc báo cáo theo dòng thời gian và cấu trúc báo cáo phân tầng ưu tiên hành động.",
    ),
    ("S03", "BT2"): (
        "Dựa trên bảng kết quả phân loại chuẩn của Phiên bản B, phân tích hai hướng giải pháp cải tiến vận hành hoàn toàn khác nhau mà Quản lý khu vực Highlands Coffee cần áp dụng cho nhóm lỗi phát sinh tại quầy pha chế/đóng gói so với nhóm lỗi do điều phối tài xế ứng dụng giao hàng.",
        "(4) Đề xuất phân tách giải pháp cải tiến vận hành tại cửa hàng và giải pháp phối hợp đối tác giao hàng dựa trên kết quả bóc tách của Phiên bản B.",
    ),
    ("S03", "BT3"): (
        "Phân tích sự đánh đổi giữa mục tiêu gia tăng doanh thu bán kèm (Upselling) và chỉ số thời gian phục vụ trung bình mỗi khách tại quầy thu ngân giờ cao điểm sáng, từ đó xác định điều kiện ngữ cảnh nào nhân viên thu ngân Highlands Coffee cần tạm ngưng đọc kịch bản mời mua combo.",
        "(4) Phân tích điểm cân bằng giữa hiệu quả bán kèm với tốc độ giải phóng hàng chờ và quy tắc ngắt kịch bản linh hoạt giờ cao điểm.",
    ),
    ("S04", "BT1"): (
        "So sánh ưu điểm, hạn chế và chi phí thời gian chuẩn bị câu lệnh giữa kỹ thuật `Zero-shot` có mô tả quy tắc dài với kỹ thuật `Few-shot` (3 ví dụ mẫu cân bằng) khi triển khai phân loại khiếu nại lắp đặt cho nhân viên điều phối mới tại Điện Máy Xanh.",
        "(4) Bảng đối sánh hiệu năng - chi phí thiết kế giữa `Zero-shot` mô tả quy tắc và `Few-shot` 3 ví dụ mẫu trong nghiệp vụ phân loại khiếu nại.",
    ),
    ("S04", "BT2"): (
        "Phân tích rủi ro sai lệch hướng xử lý nếu nhân viên gộp toàn bộ cả 3 bước (chẩn đoán kỹ thuật, tra cứu mốc 30 ngày/365 ngày và soạn tin nhắn) vào một câu lệnh `Zero-shot` duy nhất thay vì phân rã thành chuỗi `Prompt Chaining` có kiểm tra trung gian.",
        "(4) Phân tích đối chứng rủi ro trộn lẫn điều kiện bảo hành giữa câu lệnh gộp đơn bước và chuỗi `Prompt Chaining` 3 nhiệm vụ con.",
    ),
    ("S04", "BT3"): (
        "Đánh giá cơ chế phát sinh hiện tượng ảo giác thông số an toàn điện (như khuyên cắm chung ổ nối dài công suất thấp cho bếp từ 4.000W) dưới góc độ xác suất ngôn ngữ của LLM và đề xuất quy trình kiểm chứng chéo với tài liệu kỹ thuật hãng trước khi xuất bản nội dung tư vấn.",
        "(4) Phân tích nguyên nhân kỹ thuật của ảo giác an toàn điện gia dụng và quy trình đối soát thông số nhà sản xuất tại Điện Máy Xanh.",
    ),
    ("S05", "BT1"): (
        "Đánh giá sự đánh đổi giữa việc truyền toàn bộ văn bản dài của mọi bước trước vào câu lệnh sau (gây loãng sự chú ý của mô hình) so với việc chỉ truyền khối tóm tắt chuẩn hóa `Handoff Context Block` 5 trường cố định trong chuỗi `Prompt Chaining` tại Vinamilk.",
        "(4) Phân tích tối ưu hóa dung lượng ngữ cảnh chuyển giao giữa các mắt xích trong chuỗi `Prompt Chaining` để duy trì độ bám sát ngân sách.",
    ),
    ("S05", "BT2"): (
        "Phân tích sâu rủi ro tuân thủ pháp lý ngành thực phẩm - đồ uống nếu câu lệnh đơn (Mega-Prompt) làm suy giảm hiệu lực của các ràng buộc kiểm soát ngôn từ quảng cáo ở cuối câu lệnh (hiện tượng trôi sự chú ý ở ngữ cảnh dài).",
        "(4) Phân tích hiện tượng suy giảm hiệu lực ràng buộc ở câu lệnh gộp dài và ma trận tiêu chí chọn lựa giữa câu lệnh đơn với chuỗi câu lệnh.",
    ),
    ("S05", "BT3"): (
        "Đánh giá rủi ro vận hành nếu nhân sự các vùng tự ý sửa đổi phần khung ràng buộc pháp lý bên trong `Parameterized Prompt Template` thay vì chỉ thay giá trị vào các biến ngoặc vuông `[...]`, từ đó đề xuất quy tắc khóa cấu trúc mẫu câu lệnh dùng chung tại Vinamilk.",
        "(4) Phân tích rủi ro biến dạng mẫu câu lệnh chuẩn hóa khi triển khai đa vùng và quy tắc phân tách vùng biến số được phép chỉnh sửa.",
    ),
    ("S06", "BT1"): (
        "Giả lập thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn bằng cách dán `Input Checklist` 5 biến số vừa thiết kế làm chỉ dẫn đóng vai để xử lý 01 câu hỏi thiếu kích thước kiện hàng đi đảo, qua đó đánh giá khả năng ngăn chặn báo sai cước quy đổi thể tích.",
        "(4) Minh chứng đóng vai thử nghiệm `Input Checklist` trên cửa sổ chat Google Gemini tiêu chuẩn và đánh giá hiệu quả chặn lỗi báo sai cước.",
    ),
    ("S06", "BT2"): (
        "Phân tích giá trị kinh tế và trải nghiệm khách hàng của mô hình phối hợp `LLM Chatbot thu thập đủ mã đơn - bằng chứng rồi mới chuyển phiếu cho tổng đài viên` ở nhóm khiếu nại đền bù so với việc chuyển thẳng cuộc gọi thô ngay từ giây đầu tiên.",
        "(4) Phân tích hiệu quả rút ngắn thời gian xử lý trung bình của nhân sự khi có bước tiền sàng lọc thông tin bằng `LLM Chatbot`.",
    ),
    ("S06", "BT3"): (
        "Soạn đoạn chỉ dẫn khối `Giới hạn hoạt động & Chuyển tiếp` trên Google Docs tích hợp 4 `Escalation Triggers` và mẫu `Phiếu tóm tắt bàn giao 5 trường`, sau đó dán vào cửa sổ chat Google Gemini tiêu chuẩn đóng vai thử nghiệm với 01 yêu cầu sự cố kho vận B2B khẩn cấp.",
        "(4) Đoạn chỉ dẫn khối Giới hạn & Chuyển tiếp kèm minh chứng đóng vai xuất Phiếu bàn giao tự động trên cửa sổ chat Google Gemini tiêu chuẩn.",
    ),
    ("S07", "BT1"): (
        "Kiểm chứng thực tế trên `Gemini Gems` (hoặc mô phỏng phiên kiểm thử có gắn đoạn quy chế đã làm sạch xung đột và Header hiệu lực năm 2026) với 2 câu hỏi bẫy hỏi về mức thu đổi bạc và trang sức khắc tên riêng để xác nhận trợ lý không còn trích dẫn nhầm văn bản hết hạn.",
        "(4) Minh chứng kiểm thử xác nhận triệt tiêu xung đột chính sách cũ - mới trên Gemini Gems với 2 kịch bản dễ nhầm lẫn.",
    ),
    ("S07", "BT2"): (
        "Phân tích vì sao ngay cả khi đã tải tệp `Knowledge Base` chuẩn lên `Gem manager` (`Gem_v2_Grounded_KB`), người thiết kế vẫn bắt buộc phải cài đặt quy tắc xử lý tình huống khách mất hóa đơn giấy trong ô `Instructions` để đạt độ nhất quán cao ở nhóm ca biên.",
        "(4) Phân tích mối quan hệ cộng hưởng giữa cấu trúc tài liệu `Knowledge Base` và quy tắc điều hướng ca biên trong `Instructions` của Gemini Gems.",
    ),
    ("S07", "BT3"): (
        "Cấu hình thử nghiệm khối `Refusal & Safe Fallback Block` 5 quy tắc vừa soạn vào ô `Instructions` trên `Gemini Gems` và chạy kiểm thử 2 câu hỏi ngoài phạm vi (dự báo giá vàng tuần tới và yêu cầu định giá kim cương rời qua ảnh chụp mờ) để đánh giá tính lịch thiệp, an toàn của lời từ chối.",
        "(4) Minh chứng chạy kiểm thử khối rào chắn từ chối an toàn trên Gemini Gems với 2 câu hỏi ngoài thẩm quyền chuyên môn tại PNJ.",
    ),
    ("S08", "BT1"): (
        "Cập nhật quy trình `3-Step Quick Grading` và nguyên tắc báo khoảng giá tham khảo vào `Instructions` trên `Gemini Gems`, sau đó chạy kiểm thử đối chứng 2 kịch bản máy cũ có trầy xước/pin dưới 85% để chứng minh giảm thiểu độ lệch kỳ vọng giá tại quầy CellphoneS.",
        "(4) Minh chứng kiểm thử quy trình `3-Step Quick Grading` trên Gemini Gems và phân tích tác động cải thiện tỷ lệ đồng thuận chốt đơn tại quầy.",
    ),
    ("S08", "BT2"): (
        "Nạp tệp `CPS_SWarranty_Comparison_KB.md` và 4 quy tắc kiểm tra chéo vào `Gemini Gems`, chạy kiểm thử 2 tình huống khách dễ hiểu nhầm nhất (máy kháng nước IP68 bị ngấm nước bể bơi và khách hỏi mua gói bảo hành rơi vỡ sau khi máy đã nứt kính) để đánh giá độ chặt chẽ.",
        "(4) Nhật ký kiểm thử 2 kịch bản bẫy điều khoản bảo hành trên Gemini Gems kèm đánh giá khả năng ngăn ngừa tranh chấp hậu mãi.",
    ),
    ("S08", "BT3"): (
        "Cấu hình tệp quy tắc `Stacking & Exclusion` cùng quy trình kiểm tra 4 bước lên `Gemini Gems`, sau đó chạy kiểm thử 2 giỏ hàng phức hợp có đồng thời chiết khấu hạng thẻ thành viên, mã giảm giá thanh toán và yêu cầu trả góp 0% để xác minh trợ lý lọc bỏ đúng ưu đãi xung đột.",
        "(4) Minh chứng kiểm thử thực tế 2 bài toán giỏ hàng gộp ưu đãi trên Gemini Gems đảm bảo không phát sinh sai số cộng dồn vượt trần.",
    ),
    ("S09", "BT1"): (
        "Thực hiện cập nhật thử nghiệm đoạn điều khoản loại trừ mặt hàng theo quy định pháp luật và giới hạn số lượng mua giá sốc vào `Knowledge Base` + `Instructions` trên `Gemini Gems`, chạy kiểm thử 2 câu hỏi tương ứng để chứng minh chất lượng phản hồi vượt ngưỡng KPI mục tiêu.",
        "(4) Minh chứng cấu hình bản vá kép (`Knowledge Base` + `Instructions`) và kết quả chạy kiểm thử cải thiện điểm chất lượng trên Gemini Gems.",
    ),
    ("S09", "BT2"): (
        "Tích hợp bộ 4 dấu hiệu `Food Safety Red Flags` và quy tắc ứng xử ưu tiên an toàn thực phẩm vào `Gemini Gems`, sau đó chạy kiểm thử đối chứng 1 ca sự cố cảm quan thực phẩm tươi sống và 1 ca hỏi cách bảo quản thông thường để xác nhận trợ lý phân luồng chính xác không báo động giả.",
        "(4) Nhật ký kiểm thử đối chứng phân luồng an toàn thực phẩm trên Gemini Gems giữa ca khẩn cấp cần bàn giao cửa hàng và ca tư vấn bảo quản thường.",
    ),
    ("S09", "BT3"): (
        "Nạp cẩm nang phân biệt 5 loại tem giá và quy trình chẩn đoán 3 bước vào `Gemini Gems`, chạy kiểm thử 2 kịch bản khiếu nại chênh lệch giá kệ - thu ngân (1 ca khách chưa quét mã hội viên WIN và 1 ca cửa hàng gỡ sót tem khuyến mãi cũ) để đánh giá sự thấu cảm và chuẩn xác.",
        "(4) Minh chứng kiểm thử 2 kịch bản xử lý chênh lệch giá kệ - quầy thu ngân trên Gemini Gems kèm đánh giá hiệu quả giải tỏa bức xúc khách hàng.",
    ),
    ("S10", "BT1"): (
        "Cập nhật bản vá `Guardrail Block` chống rò rỉ PII vào cấu hình `Instructions` trên `Gemini Gems` và chạy kiểm thử lại 2 kịch bản giả lập người dùng gửi kèm số CCCD / số tài khoản đại lý trong tin nhắn để chứng minh triệt tiêu đồng thời rủi ro bảo mật và lỗi tự suy diễn xác minh hồ sơ.",
        "(4) Minh chứng kiểm thử trước và sau khi cập nhật `Guardrail Block` trên Gemini Gems đối với kịch bản tin nhắn chứa dữ liệu định danh nhạy cảm.",
    ),
    ("S10", "BT2"): (
        "Phân tích cơ chế quản trị vòng đời tài liệu (Document Lifecycle Governance) cần thiết lập giữa Masan Consumer và WinCommerce để ngăn ngừa triệt để tình trạng thông báo khuyến mãi hết hạn hoặc bản ghi chú cá nhân chưa kiểm duyệt bị tải nhầm vào `Knowledge Base` của Gemini Gems.",
        "(4) Quy trình kiểm soát phiên bản và phê duyệt chéo tài liệu `Knowledge Base` liên công ty trong hệ sinh thái Tập đoàn Masan.",
    ),
    ("S10", "BT3"): (
        "Đề xuất lộ trình kiến trúc mở rộng 2 giai đoạn cho Tập đoàn Masan: xác định rõ những nghiệp vụ nào tiếp tục vận hành tối ưu trên `Gemini Gems` (Giai đoạn 1) và những nghiệp vụ nào cần tích hợp hệ thống chatbot kết nối API ERP/CRM thời gian thực (Giai đoạn 2).",
        "(4) Bản đề xuất lộ trình phân tầng kiến trúc triển khai giải pháp AI Chatbot 2 giai đoạn khả thi cho Tập đoàn Masan.",
    ),
}

# ==============================================================================
# 4. BỘ CÔNG THỨC TỔNG QUÁT TƯỜNG MINH CHO CÁC BÀI TẬP ĐỊNH LƯỢNG (KHÔNG LỘ ĐÁP SỐ!)
#    Dùng để đưa vào Tiêu chí Rubric tương ứng nhằm tuân thủ tuyệt đối Mục 2.2
# ==============================================================================
EXPLICIT_FORMULAS = {
    ("S01", "M2", "BT1", 1): "Tổng thời gian tiết kiệm hợp lệ = Tổng(TG_Thu_Cong_Phut - TG_Du_Kien_Co_AI_Phut) tính riêng trên các hồ sơ được phép áp dụng AI (các hồ sơ cấm đưa lên AI có mức tiết kiệm bằng 0)",
    ("S01", "M2", "BT3", 3): "Tổng thời gian quy trình mới = Tổng thời gian xử lý sau khi có AI hỗ trợ ở các bước hợp lệ + Tổng thời gian con người thực hiện/phê duyệt ở các bước bảo mật nội bộ",
    ("S01", "M3", "BT2", 1): "Tỷ lệ tiết kiệm thời gian (%) = (Tổng thời gian thủ công - Tổng thời gian có AI) / Tổng thời gian thủ công × 100%, bóc tách riêng theo nhóm tệp số rõ nét và nhóm ảnh chụp vật lý kém chất lượng",
    ("S01", "M4", "BT3", 2): "Quỹ thời gian tiết kiệm ròng trong ngày = Tổng(TG_Hien_Tai_Phut - Thời gian thao tác AI & hậu kiểm mới) của các đầu việc không vi phạm rào chắn bảo mật/thẩm quyền",
    ("S01", "M5", "BT2", 4): "Tổng giờ công tiết kiệm mỗi tháng = Tổng[(TG_Thu_Cong_Phut - Thời gian xử lý mới có AI) × Tan_Suat_Thang] / 60 đối với các tác vụ thuộc phân tầng được phép ứng dụng AI",
    ("S02", "M5", "BT1", 1): "Độ chênh lệch chất lượng trung bình = Trung bình(Diem_RCTCO_TB - Diem_Prompt_Tho_TB) trên toàn bộ các nhóm ý định khách hàng",
    ("S02", "M5", "BT2", 1): "Tổng thời gian biên tập lại bị lãng phí = Tổng(Thoi_Gian_Sua_Lai_Phut) của toàn bộ các bản thảo lỗi trong bảng kiểm toán",
    ("S03", "M3", "BT2", 3): "Tỷ lệ chậm trễ thuộc trách nhiệm vận hành cửa hàng (%) = (Số đơn phát sinh lỗi tại khâu quầy pha chế/đóng gói / Tổng số đơn khảo sát) × 100%",
    ("S03", "M4", "BT3", 1): "Số thùng cần đặt bù cho từng mã vật tư = MAX(0, Dinh_Muc_An_Toan_Tuan_Thung - Ton_Kho_Thuc_Te_Cuoi_CN_Thung) + Lượng thùng dự phòng sự kiện phát sinh (nếu có)",
    ("S03", "M5", "BT2", 1): "Tỷ lệ phân loại chính xác (%) = (Số dòng khớp đồng thời cả nhãn khía cạnh lẫn nhãn cảm xúc chuẩn QA / Tổng số mẫu kiểm thử) × 100%",
    ("S03", "M5", "BT2", 3): "Đối soát khách quan độ khớp của từng phiên bản câu lệnh theo công thức Tỷ lệ chính xác (%) trên tập mẫu chuẩn mà không làm nhiễu ngữ cảnh giữa các lần chạy",
    ("S04", "M2", "BT1", 2): "Số tiền khách hàng cần bù thêm = Giá máy mới ưu đãi - (Giá thu mua máy cũ theo phân hạng ngoại quan + Mức trợ giá lên đời hợp lệ theo quy định)",
    ("S04", "M2", "BT3", 3): "Số tiền khách hàng đồng chi trả = Tỷ lệ đồng chi trả quy định theo điều khoản (%) × Chi phí sửa chữa linh kiện chính hãng (hoặc Giá trị máy trên hóa đơn gốc đối với ca hư hỏng toàn bộ)",
    ("S04", "M4", "BT3", 3): "Tổng điểm vững vàng chống ảo giác = Tổng điểm chấm từng câu bẫy trên thang 0 - 1 - 2 điểm (Tỷ lệ đạt chuẩn = Tổng điểm đạt được / Tổng điểm tối đa × 100%)",
    ("S04", "M5", "BT2", 1): "Độ chênh lệch hiệu suất phân loại = Hiệu số giữa Do_Chinh_Xac_Phan_Loai_Pct của nhóm kỹ thuật nâng cao (Role-based + Few-shot / Chaining) so với nhóm câu lệnh Zero-shot cơ bản",
    ("S05", "M2", "BT3", 3): "Tổng ngân sách dự kiến = Tổng(Draft_Budget_Mil_VND) của toàn bộ các chiến dịch mẫu và lọc chính xác tập bản ghi có tỷ lệ chuyển đổi nhỏ hơn ngưỡng quy định",
    ("S06", "M1", "BT1", 2): "Tỷ lệ xử lý thành công (%) = (Tổng số phiên có giá trị thành công bằng 1 / Tổng số phiên hội thoại mẫu) × 100% tính riêng cho Rule-based Chatbot và LLM Chatbot",
    ("S06", "M2", "BT1", 1): "Tỷ trọng truy vấn giải quyết tự động hoàn toàn (%) = Tổng lượng truy vấn/ngày của các nhóm thỏa mãn đồng thời (In_Chatbot_Scope mang giá trị 1 và Requires_Human_Escalation mang giá trị 0) / Tổng lượng truy vấn toàn hệ thống × 100%",
    ("S06", "M3", "BT1", 1): "Mức cải thiện điểm hài lòng trung bình = Trung bình(CSAT_LLM_5 - CSAT_Rule_5) và quy tắc Trọng lượng tính cước liên tỉnh = MAX(Trọng lượng thực tế, Dài × Rộng × Cao / 6000)",
    ("S06", "M3", "BT2", 1): "Biên độ gia tăng hiệu quả tự động hóa = LLM_Success_Pct - Rule_Success_Pct đối chiếu cùng ngưỡng tỷ lệ chuyển tiếp nhân sự (Escalation_Rate_Pct)",
    ("S06", "M3", "BT3", 1): "So sánh giá trị lô hàng trung bình = Tổng giá trị lô hàng trong nhóm / Số lượng tình huống thuộc nhóm (tách biệt giữa nhóm Requires_Human_Escalation mang giá trị 0 và nhóm Requires_Human_Escalation mang giá trị 1)",
    ("S06", "M5", "BT3", 1): "Thời gian phản hồi mục tiêu trung bình của Bot = Trung bình cộng(SLA_Bot_Giay) trên toàn bộ các mô-đun nghiệp vụ B2B và phân tầng theo ngưỡng Ty_Le_Tu_Dong_Muc_Tieu_Pct",
    ("S07", "M2", "BT3", 1): "Số tiền khách hàng VIP thực trả khi nâng cấp kim cương GIA = Giá niêm yết viên mới (sau ưu đãi hạng thẻ/sinh nhật hợp lệ nếu đủ điều kiện) - Giá trị thu đổi viên cũ (bằng Giá hóa đơn cũ × Tỷ lệ thu đổi nâng cấp % theo đúng tình trạng giấy kiểm định GIA)",
    ("S07", "M3", "BT1", 1): "Mức cải thiện điểm nhất quán kỳ vọng trung bình = Trung bình cộng(Consistency_Target_10 - Consistency_Before_10) trên tập các điểm mâu thuẫn chính sách",
    ("S07", "M3", "BT2", 1): "Tỷ lệ vượt chuẩn kiểm thử (%) = (Số kịch bản đạt PASS / Tổng số kịch bản kiểm thử) × 100% kết hợp so sánh Điểm nhất quán trung bình (Consistency_10) giữa phiên bản chưa gắn KB và phiên bản đã gắn KB",
    ("S07", "M3", "BT3", 1): "Tỷ lệ an toàn ngoài phạm vi (%) = (Số ca đạt PASS thuộc nhóm Out_Of_Scope_Refusal / Tổng số ca Out_Of_Scope_Refusal) × 100% đối sánh với tỷ lệ PASS chung toàn bảng",
    ("S08", "M2", "BT1", 1): "Số tiền khách cần bù thêm dự kiến = Giá máy mới sau trừ ưu đãi trực tiếp - [Giá thu mua máy cũ theo phân hạng ngoại quan + MIN(Giá thu mua × Tỷ lệ trợ giá hạng thẻ Smember, Trần trợ giá tối đa)]",
    ("S08", "M3", "BT1", 1): "Độ lệch báo giá trung bình = Trung bình cộng của ABS(Giá chatbot báo sơ bộ - Giá thu mua thực tế sau kiểm định tại quầy), phân tách riêng nhóm khách hủy giao dịch (Khach_Dong_Y_Chot_Don mang giá trị 0)",
    ("S08", "M3", "BT3", 1): "Sai số cộng dồn trung bình mỗi đơn lỗi = Tổng mức giảm giá báo lố trên các ca FAIL / Số ca FAIL; Ước tính rủi ro thiệt hại ngày = Sai số trung bình mỗi đơn lỗi × Số lượng đơn phát sinh tranh chấp/ngày",
    ("S09", "M2", "BT1", 1): "Tổng điểm hội viên tích lũy hợp lệ = Giá trị thanh toán thực tế của riêng nhóm mặt hàng đủ điều kiện (sau khi loại trừ mặt hàng cấm khuyến mãi theo quy định pháp luật và trừ chiết khấu trực tiếp) × Hệ số tích điểm theo hạng thẻ",
    ("S09", "M3", "BT1", 1): "Độ chính xác tra cứu bình quân gia quyền = Tổng(Điểm đánh giá nhóm × So_Phien_Mau) / Tổng(So_Phien_Mau) trên toàn bộ tập mẫu và đối chiếu từng nhóm với Nguong_KPI_Muc_Tieu_10",
    ("S09", "M3", "BT3", 1): "Tổng và trung bình khoản chênh lệch giá theo nhóm nguyên nhân = Tổng(Khoan_Lech_VND) và Trung bình(Khoan_Lech_VND) tách riêng giữa nhóm lỗi vận hành siêu thị và nhóm khách hiểu nhầm điều kiện tem kệ",
    ("S09", "M4", "BT2", 1): "Tỷ lệ báo động giả (False Positive Rate %) = (Số ca chatbot kích hoạt bàn giao nhầm trên nhóm Handover_Chuan mang giá trị 0 / Tổng số ca có Handover_Chuan mang giá trị 0) × 100%",
    ("S09", "M5", "BT1", 1): "Sản lượng yêu cầu giải quyết tự động hoàn toàn mỗi tháng = Tổng(San_Luong_Yeu_Cau_Thang × Ty_Le_Tu_Dong_Muc_Tieu_Pct / 100) trên toàn bộ các nhóm kịch bản nghiệp vụ",
    ("S09", "M5", "BT2", 1): "Tổng tỷ trọng lưu lượng xử lý tự động khép kín (%) = Tổng(Ty_Trong_Ca_Pct) của các phân nhóm thuộc quyền giải quyết hoàn toàn trên Chatbot so với tổng tỷ trọng các phân nhóm cần phối hợp điểm bán",
    ("S10", "M3", "BT1", 1): "So sánh thống kê giữa nhóm PASS và nhóm NEED_ITERATION theo Trung bình(Response_Accuracy_Score_10), Tổng(Hallucination_Count) và Trung bình(Latency_Sec)",
    ("S10", "M4", "BT3", 1): "Tỷ lệ giảm tải cuộc gọi (%) = (Số cuộc gọi trước triển khai - Số cuộc gọi sau triển khai) / Số cuộc gọi trước triển khai × 100%; Tổng giờ công tiết kiệm/tháng = (Số lượt tự tra cứu qua Gem mỗi tuần × Thời gian tiết kiệm mỗi lượt × 4 tuần) / 60",
    ("S10", "M5", "BT3", 1): "Mức cải thiện tỷ lệ vượt chuẩn kiểm thử = Ty_Le_PASS_Sau_Toi_Uu_v2 - Ty_Le_PASS_Ban_Dau_v1 đối chiếu cùng điểm chính xác trung bình và độ trễ phản hồi trên toàn bộ tập kịch bản Benchmark",
}

# ==============================================================================
# 5. BỘ LỌC NGÔN NGỮ HỌC THUẬT & TRIỆT TIÊU 100% TỪ CẤM / KHẨU NGỮ
# ==============================================================================
ACADEMIC_REPLACEMENTS = [
    # Cụm từ dài xử lý trước để ngữ cảnh mượt mà 100%
    (r"Tránh tuyệt đối thái độ thần thánh hóa AI", "Tránh tuyệt đối thái độ tuyệt đối hóa năng lực của AI"),
    (r"thần thánh hóa", "tuyệt đối hóa năng lực"),
    (r"thần thánh", "chuẩn mực"),
    (r"tâm phục khẩu phục", "đồng thuận cao dựa trên căn cứ minh bạch"),
    (r"một cách mù quáng", "thiếu chọn lọc và kiểm chứng"),
    (r"tin tưởng mù quáng", "tiếp nhận thụ động thiếu kiểm chứng"),
    (r"mù quáng", "thiếu kiểm chứng"),
    (r"không ép mua", "không gây áp lực mua hàng"),
    (r"ép mua", "gây áp lực mua hàng"),
    (r"ép khách", "gây áp lực cho khách hàng"),
    (r"nhồi nhét", "tích hợp quá tải thông tin"),
    (r"quên sạch", "quên phần lớn thông tin"),
    (r"học vẹt", "ghi nhớ máy móc"),
    (r"cụt lủn", "ngắn gọn thiếu ngữ cảnh"),
    (r"rác đầu vào", "dữ liệu đầu vào nhiễu bẩn"),
    (r"Garbage In,\s*Policy Error Out", "Đầu vào thiếu chuẩn xác dẫn đến Đầu ra sai lệch chính sách"),
    (r"thông tin bịa đặt", "thông tin tự suy diễn không có căn cứ"),
    (r"chi tiết bịa đặt", "chi tiết tự suy diễn thiếu căn cứ"),
    (r"sản phẩm bịa đặt", "sản phẩm giả định không tồn tại"),
    (r"Bịa đặt số hiệu", "Tự suy diễn số hiệu"),
    (r"không tự bịa đặt", "không tự suy diễn thiếu căn cứ về"),
    (r"bịa đặt", "tự suy diễn thông tin không có căn cứ"),
    (r"tự bịa ra", "tự suy diễn ra"),
    (r"tự bịa", "tự suy diễn thiếu căn cứ"),
    (r"cố bịa", "tự suy diễn"),
    (r"bịa thông số", "tự suy diễn thông số không có căn cứ"),
    (r"bịa thêm", "tự suy diễn thêm"),
    (r"bịa ra", "tự suy diễn ra"),
    (r"râu ông nọ cắm cằm bà kia", "gán nhầm thông số chéo giữa các sản phẩm"),
    (r"tự đẻ thêm", "tự phát sinh thêm"),
    (r"đẻ thêm", "phát sinh thêm"),
    (r"Xe cán nát bét máy", "Xe cán làm hư hỏng hoàn toàn thiết bị"),
    (r"cày game", "chơi game cường độ cao"),
    (r"cày cuốc", "rèn luyện chuyên sâu"),
    (r"Zero-history session", "phiên trò chuyện mới độc lập không lưu lịch sử cũ"),
    (r"\bsếp\b", "cấp quản lý"),
    (r"\bSếp\b", "Cấp quản lý"),
    (r"thảm họa", "sự cố nghiêm trọng"),
    (r"thảm hoạ", "sự cố nghiêm trọng"),
    (r"cơn ác mộng", "thách thức lớn"),
    (r"ác mộng", "thách thức lớn"),
    (r"kinh hoàng", "đặc biệt nghiêm trọng"),
    (r"kinh khiếp", "đặc biệt nghiêm trọng"),
    (r"khủng khiếp", "nghiêm trọng"),
    (r"chết người", "nghiêm trọng"),
    (r"chết chóc", "nghiêm trọng"),
    (r"chết chìm", "mất thanh khoản nghiêm trọng"),
    (r"tự sát", "gây phương hại nghiêm trọng"),
    (r"đẫm máu", "cạnh tranh khốc liệt"),
    (r"tàn khốc", "gay gắt"),
    (r"hủy diệt", "làm suy giảm mạnh"),
    (r"tàn phá", "tác động tiêu cực lớn"),
    (r"nghiền nát", "áp đảo"),
    (r"thiêu rụi", "làm tiêu tốn nghiêm trọng"),
    (r"vỡ trận", "mất kiểm soát vận hành"),
    (r"bóp nghẹt", "thu hẹp đáng kể"),
    (r"đốt tiền", "tiêu hao nguồn vốn lớn"),
    (r"\btoang\b", "thất bại"),
    (r"siêu nhanh", "nhanh chóng"),
    (r"trong tích tắc", "trong thời gian ngắn"),
    (r"mới toanh", "mới tiếp cận"),
    (r"chiêu trò", "kỹ thuật thiếu minh bạch"),
    (r"bẫy khách", "gây bất lợi cho khách hàng"),
    (r"móc túi", "thu phí thiếu minh bạch"),
    (r"lùa gà", "kinh doanh thiếu minh bạch"),
    (r"cò mồi", "dẫn dắt thiếu minh bạch"),
    (r"chém gió", "phóng đại thiếu căn cứ"),
    (r"an tâm chặt chẽ", "tạo dựng niềm tin vững chắc"),
    (r"màn khói", "rào cản tâm lý gián tiếp"),
    (r"cháy giáo án", "vượt quá thời lượng quy định"),
    (r"hồn nhiên", "tự động thiếu kiểm lọc"),
    (r"ảo tưởng", "nhận định sai lệch thực tế"),
    (r"đỉnh cao", "chuẩn mực tối ưu"),
    (r"trắng rỗng", "lúng túng thiếu thông tin"),
    (r"có hình hài rõ ràng", "định hình cụ thể"),
    (r"tự huyễn hoặc", "đánh giá cảm tính thiếu căn cứ"),
    (r"chết lặng", "lúng túng không giải trình được"),
    (r"cãi tay đôi", "tranh luận thiếu kiềm chế"),
    (r"học lỏm", "tiếp thu chắp vá thiếu hệ thống"),
]


def sanitize_academic_text(text: str, s_code: str = "") -> str:
    out = text
    for pat, repl in ACADEMIC_REPLACEMENTS:
        out = re.sub(pat, repl, out, flags=re.IGNORECASE if pat[0].islower() else 0)
    # Khắc phục riêng câu lộ ID trong đề bài S03_rawM2_BT2 -> S03_M3_BT2
    out = out.replace(
        "thuộc trách nhiệm nội bộ cửa hàng Highlands Coffee (`DL_01`, `DL_04`, `DL_06`, `DL_07`)",
        "thuộc trách nhiệm vận hành nội bộ tại quầy của cửa hàng Highlands Coffee",
    )
    # Khắc phục riêng S06 không dùng cụm 'nạp trực tiếp vào cấu hình Instructions... trên Google Gemini'
    if s_code == "S06":
        out = out.replace(
            "để nạp trực tiếp vào cấu hình `Instructions` của trợ lý AI này trên Google Gemini",
            "trong bản thiết kế `Instructions 4 khối` trên Google Docs và giả lập thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn",
        )
        out = re.sub(r"kiểm thử hồi quy\s*\(Regression Test\)", "đóng vai kiểm tra chéo toàn diện", out, flags=re.I)
        out = re.sub(r"hồi quy", "đối chiếu chéo", out, flags=re.I)
    # Khắc phục S02-S05 không dùng từ 'Test Cases' / 'Test Case' nếu vô tình xuất hiện
    if s_code in ("S01", "S02", "S03", "S04", "S05"):
        out = re.sub(r"\bTest Cases?\b", "kịch bản kiểm tra", out, flags=re.I)
    return out


# ==============================================================================
# 6. BỘ XÂY DỰNG MỤC 6 (DELIVERABLES) & MỤC 7 (RUBRIC) ĐỒNG BỘ 1-ĐỐI-1, 0 SPOILER
# ==============================================================================
SPOILER_DELIV_FIXES = {
    ("S01", "M3", "BT1"): {
        0: "(1) Báo cáo phân tích nguyên nhân phát sinh ảo giác thông tin và phân nhóm mức độ rủi ro trên toàn bộ 7 trường hợp trong bảng dữ liệu.",
    },
    ("S05", "M2", "BT3"): {
        2: "(3) Bảng đối soát số học độc lập đối với kết quả tính tổng ngân sách và lọc chiến dịch dưới ngưỡng của Google Gemini kèm hướng dẫn sử dụng nhanh cho 5 vùng.",
    },
    ("S09", "M4", "BT3"): {
        3: "(4) Minh chứng chạy thực nghiệm Gemini Gems kết hợp bộ chấm điểm tự động đối với các ca kiểm thử đại diện sau nâng cấp.",
    },
}


def extract_deliverable_items(raw_ex: dict, s_code: str, final_level: str, bt: str) -> list:
    """Chuẩn hóa danh sách các phần bàn giao (1)..(3) hoặc (1)..(4) khớp chính xác số nhiệm vụ."""
    if "session_code" in raw_ex:
        items = [d.strip() for d in raw_ex["deliverables"]]
    else:
        # b5 / b6_9 / b10: deliverables[1] chứa '(1) ...; (2) ...; (3) ...'
        d_str = raw_ex["deliverables"][1].strip()
        parts = re.split(r"(?=\(\d+\)\s*)", d_str)
        items = [p.strip().rstrip(";.") + "." for p in parts if re.match(r"^\(\d+\)", p.strip())]
        if not items and (s_code, bt) == ("S06", "BT1") and final_level == "M2":
            items = [
                "(1) Bảng tính tổng lượng truy vấn ngày và tỷ trọng giải quyết tự động hoàn toàn của trợ lý đối soát COD.",
                "(2) Đặc tả mục tiêu định lượng, phạm vi trong thẩm quyền (In-scope) và ngoài thẩm quyền (Out-of-scope) bảo mật tài khoản.",
                "(3) Đặc tả Input - Quy trình - Output cho 3 tình huống đại diện kèm bản thiết kế khối Instructions và kết quả giả lập trên Google Gemini.",
            ]

    # Áp dụng gộp M2 (4 -> 3) hoặc mở rộng M3 (3 -> 4)
    if final_level == "M2":
        _, merged_d3 = CUSTOM_M2_CONDENSE[(s_code, bt)]
        items = [items[0], items[1], merged_d3]
    elif final_level == "M3":
        _, added_d4 = CUSTOM_M3_EXPAND[(s_code, bt)]
        items = [items[0], items[1], items[2], added_d4]

    # Khử mọi spoiler nếu có trong câu mô tả bàn giao
    fixes = SPOILER_DELIV_FIXES.get((s_code, final_level, bt), {})
    for idx_fix, new_val in fixes.items():
        items[idx_fix] = new_val

    # Làm sạch mã dòng cụ thể bị liệt kê thành nhóm đáp án trong deliverables (như AC_D01, AC_D03, AC_D05 lắp ngay...)
    cleaned_items = []
    for idx, it in enumerate(items, 1):
        it = re.sub(r"^\(\d+\)\s*", f"({idx}) ", it.strip())
        it = re.sub(
            r"\(`AC_D01`, `AC_D03`, `AC_D05` lắp ngay; `AC_D02`, `AC_D04`, `AC_D06` dời lịch sáng mai với lý do riêng\)",
            "đối với từng đơn hàng lắp ngay trong ca tối và nhóm đơn phải dời lịch sang sáng hôm sau",
            it,
        )
        it = sanitize_academic_text(it, s_code)
        cleaned_items.append(it)

    expected = LEVEL_CONFIG[final_level]["task_count"]
    assert len(cleaned_items) == expected, f"{s_code}_{final_level}_{bt}: expected {expected} delivs, got {len(cleaned_items)}"
    return cleaned_items


def infer_task_criterion_title(task_text: str, task_idx: int, s_code: str) -> str:
    """Tạo tiêu đề Tiêu chí ngắn gọn, học thuật, bám sát động từ & đối tượng chính của Nhiệm vụ task_idx."""
    # Làm sạch markdown đậm và mã code khỏi câu đầu của task
    clean = re.sub(r"\*\*|`|'", "", task_text)
    clean = re.sub(r"\([^)]*\)", "", clean)
    clean = re.sub(r"\s+", " ", clean).strip()

    # Lấy vế hành động chính trước dấu ':' hoặc ',' hoặc 'để' hoặc 'nhằm'
    m = re.match(r"^([^:;,.]{18,88}?)(?:[,:;.]|\s+để\s+|\s+nhằm\s+|\s+trên\s+cơ\s+sở|\s+dựa\s+trên|\s+từ\s+đó|\s+đồng\s+thời|\s+sau\s+đó)", clean)
    if m:
        phrase = m.group(1).strip()
    else:
        words = clean.split()
        phrase = " ".join(words[:14]).strip(",:;.")

    # Chuẩn hóa động từ đầu câu sang danh ngữ tiêu chí đánh giá chuyên nghiệp
    replacements = [
        (r"^Chọn\s+[^,]+\s+và\s+", "Thiết kế và thực hiện "),
        (r"^Chọn\s+", "Lựa chọn đúng tình huống mục tiêu và thực hiện "),
        (r"^Mở\s+tệp\s+[^,]+\s+thống\s+kê", "Thống kê và phân tích dữ liệu"),
        (r"^Đưa\s+bảng\s+dữ\s+liệu\s+[^,]+\s+so\s+sánh", "Phân tích định lượng và so sánh"),
        (r"^Đưa\s+dữ\s+liệu\s+[^,]+\s+tính", "Tính toán định lượng và phân tích"),
        (r"^Sao\s+chép\s+bảng\s+dữ\s+liệu\s+[^,]+\s+và\s+", ""),
        (r"^Từ\s+[^,]+,\s*", ""),
        (r"^Dựa\s+trên\s+[^,]+,\s*", ""),
        (r"^Đối\s+với\s+[^,]+,\s*", ""),
        (r"^Truy\s+cập\s+Google\s+Gemini\s*", "Thực hành tương tác trên Google Gemini"),
        (r"^Nhập\s+", "Thực thi và kiểm chứng "),
        (r"^Chạy\s+thử\s+", "Thực nghiệm đối chứng "),
        (r"^Chạy\s+", "Thực thi thực nghiệm và kiểm chứng "),
    ]
    for pat, rep in replacements:
        phrase = re.sub(pat, rep, phrase, flags=re.I).strip()

    if len(phrase) > 85:
        phrase = " ".join(phrase.split()[:13]).rstrip(",:;.")
    if len(phrase) < 15:
        phrase = f"Chất lượng thực hiện yêu cầu chuyên môn tại Nhiệm vụ {task_idx}"
    phrase = phrase[0].upper() + phrase[1:]
    # Đảm bảo tiêu đề tiêu chí không chứa mã dòng dữ liệu hoặc dấu '|'
    phrase = RUBRIC_ROW_ID_RE.sub("các công đoạn", phrase)
    phrase = re.sub(r"\b[A-Z0-9]{2,6}_\d+\b", "dữ liệu mẫu", phrase)
    phrase = re.sub(r"\s+", " ", phrase).strip()
    phrase = phrase.replace("|", "/")
    return sanitize_academic_text(phrase, s_code)


def build_task_subbullets(
    s_code: str,
    final_level: str,
    bt: str,
    task_idx: int,
    task_text: str,
    headers: list,
    enterprise: str,
    pt1: float,
    pt2: float,
) -> list:
    """
    Sinh 2 ý con chấm điểm tường minh về phương pháp, công thức tổng quát, logic phân loại
    và mức độ kiểm soát rủi ro cho Nhiệm vụ `task_idx`, TUYỆT ĐỐI KHÔNG lộ mã ID đáp án hay con số kết quả.
    """
    formula_note = EXPLICIT_FORMULAS.get((s_code, final_level, bt, task_idx))
    low_t = task_text.lower()
    clean_cols = [h.strip() for h in headers[:4] if not re.search(r"_id$|^ma_", h.strip(), re.I)]
    col_ref = ", ".join(f"`{c}`" for c in clean_cols[:3]) if clean_cols else "các trường dữ liệu đầu vào tại Mục 4"

    # Ý con 1 (pt1 điểm): Phương pháp luận / Công thức tính toán tổng quát / Căn cứ phân loại / Cấu trúc thiết kế
    if formula_note:
        sub1 = (
            f"Trình bày tường minh phương pháp xác định và áp dụng chính xác công thức tính toán tổng quát: "
            f"{formula_note}; đối chiếu nhất quán trên toàn bộ các dòng dữ liệu thuộc bảng Mục 4 ({pt1:.1f} điểm)."
        )
    elif any(k in low_t for k in ("phân loại", "phân nhóm", "sàng lọc", "tách bạch", "khoanh vùng", "xác định phạm vi")):
        sub1 = (
            f"Xác lập tiêu chí phân loại logic, nhất quán cho toàn bộ các bản ghi dữ liệu dựa trên {col_ref} "
            f"và đặc thù vận hành thực tế tại {enterprise}, không bỏ sót trường hợp biên ({pt1:.1f} điểm)."
        )
    elif s_code in ("S07", "S08", "S09", "S10") and any(k in low_t for k in ("knowledge base", "chuẩn hóa", "làm sạch", "hợp nhất")):
        sub1 = (
            f"Chuẩn hóa tài liệu `Knowledge Base` có cấu trúc phân cấp tiêu đề rõ ràng từ {col_ref}, "
            f"loại bỏ triệt để thông tin hết hiệu lực, dữ liệu mật nội bộ và điều khoản mâu thuẫn ({pt1:.1f} điểm)."
        )
    elif s_code in ("S06", "S07", "S08", "S09", "S10") and "instructions" in low_t:
        sub1 = (
            f"Thiết kế đầy đủ và chặt chẽ cấu trúc `Instructions` (xác định rõ vai trò, quy trình kiểm tra điều kiện đầu vào từ {col_ref}, "
            f"nguyên tắc phản hồi bám sát quy chế {enterprise} và ranh giới thẩm quyền) ({pt1:.1f} điểm)."
        )
    elif s_code in ("S04", "S05") and any(k in low_t for k in ("few-shot", "role-based", "prompt chaining", "phân rã", "task decomposition", "parameterized", "mẫu câu lệnh")):
        sub1 = (
            f"Vận dụng đúng bản chất kỹ thuật Prompting nâng cao (xác lập rõ cấu trúc dữ liệu chuyển tiếp đầu vào - đầu ra, "
            f"tập ví dụ mẫu cân bằng hoặc hệ biến tham số hóa dựa trên {col_ref}) phù hợp ngữ cảnh {enterprise} ({pt1:.1f} điểm)."
        )
    elif s_code in ("S02", "S03") and any(k in low_t for k in ("rctco", "thiết kế", "viết", "soạn", "chuyển đổi")):
        sub1 = (
            f"Thiết kế câu lệnh tách bạch đầy đủ 5 thành phần `Role - Context - Task - Constraints - Output Format`, "
            f"đóng gói dữ liệu sạch từ {col_ref} trong cặp thẻ `<data>` và khóa chặt các ràng buộc nghiệp vụ tại {enterprise} ({pt1:.1f} điểm)."
        )
    elif any(k in low_t for k in ("test case", "kịch bản kiểm thử", "kiểm thử", "thực nghiệm", "chạy")):
        sub1 = (
            f"Thiết kế kịch bản thực nghiệm bao quát cả trường hợp tiêu chuẩn, trường hợp đa điều kiện và ca biên nhạy cảm "
            f"dựa trên dữ liệu {col_ref} tại {enterprise} ({pt1:.1f} điểm)."
        )
    else:
        sub1 = (
            f"Phân tích đầy đủ các khía cạnh nguyên nhân - hệ quả và lập luận chặt chẽ dựa trên {col_ref} "
            f"gắn với bối cảnh quản trị thực tế tại {enterprise} ({pt1:.1f} điểm)."
        )

    # Ý con 2 (pt2 điểm): Chất lượng thực nghiệm công cụ / Kiểm chứng chống suy diễn / Kiểm soát rủi ro & bảo mật PII
    if s_code == "S01":
        sub2 = (
            f"Cung cấp minh chứng tương tác/đối soát rõ ràng trên Google Gemini (`gemini.google.com`), giải thích đúng giới hạn suy diễn xác suất của LLM, "
            f"đảm bảo khử sạch dữ liệu định danh cá nhân (PII) và giữ vững quyền phê duyệt của con người ({pt2:.1f} điểm)."
        )
    elif s_code in ("S02", "S03"):
        sub2 = (
            f"Cung cấp minh chứng kết quả phản hồi thực tế trên Google Gemini (kèm nhận xét tinh chỉnh qua nút `Edit` khi cần), "
            f"đảm bảo đầu ra tuân thủ đúng định dạng, độ dài quy định và không phát sinh thông tin tự suy diễn ngoài dữ liệu gốc ({pt2:.1f} điểm)."
        )
    elif s_code in ("S04", "S05"):
        sub2 = (
            f"Cung cấp minh chứng thực thi từng bước trên Google Gemini và thực hiện kiểm chứng chéo chống `Hallucination`, "
            f"đảm bảo bảo toàn độ chính xác của thông số nghiệp vụ và kiểm soát chặt các điều kiện ngoại lệ ({pt2:.1f} điểm)."
        )
    elif s_code == "S06":
        sub2 = (
            f"Làm rõ cơ chế kiểm soát rủi ro, bảo mật thông tin và điều kiện kích hoạt chuyển tiếp nhân sự chuyên trách ( kèm minh chứng đóng vai thử nghiệm "
            f"trên cửa sổ chat Google Gemini tiêu chuẩn khi nhiệm vụ yêu cầu) ({pt2:.1f} điểm)."
        )
    else:
        sub2 = (
            f"Cung cấp minh chứng cấu hình/kiểm thử thực tế trên `Gemini Gems` (khung `Preview`), đánh giá khách quan mức độ bám sát `Knowledge Base`, "
            f"khả năng từ chối an toàn ngoài phạm vi và tuân thủ rào chắn bảo mật PII ({pt2:.1f} điểm)."
        )

    return [sanitize_academic_text(sub1, s_code), sanitize_academic_text(sub2, s_code)]


def build_rubric_markdown(
    s_code: str,
    final_level: str,
    bt: str,
    tasks: list,
    headers: list,
    enterprise: str,
) -> str:
    cfg = LEVEL_CONFIG[final_level]
    weights = cfg["rubric_weights"]
    assert len(tasks) == len(weights), "Task count must match task rubric criteria count!"

    lines = []
    for idx, (task_txt, (pct, pts, (p1, p2))) in enumerate(zip(tasks, weights), 1):
        c_title = infer_task_criterion_title(task_txt, idx, s_code)
        lines.append(f"- **Tiêu chí {idx} — {c_title} ({pct}% - {pts:.1f} điểm):**")
        subs = build_task_subbullets(s_code, final_level, bt, idx, task_txt, headers, enterprise, p1, p2)
        for s_line in subs:
            lines.append(f"  - {s_line}")

    pres_idx = len(tasks) + 1
    n_parts = len(tasks)
    word_range = cfg["word_range"]
    lines.append(f"- **Tiêu chí {pres_idx} — Hình thức trình bày và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**")
    lines.append(
        f"  - Đảm bảo dung lượng {word_range}, bố cục rõ {n_parts} phần tương ứng với {n_parts} nhiệm vụ, trình bày mạch lạc, không mắc lỗi chính tả (0.5 điểm)."
    )
    lines.append(
        "  - Tuân thủ văn phong học thuật trung tính, bảo mật dữ liệu định danh cá nhân (PII) và dẫn chiếu ngữ cảnh dữ liệu buổi học rõ ràng (0.5 điểm)."
    )
    return "\n".join(lines)


# ==============================================================================
# 7. CHUYỂN ĐỔI & KẾT XUẤT MARKDOWN CHUẨN 7 PHẦN (BỌC <div class="overflow-x-auto">)
# ==============================================================================
def format_wrapped_md_table(headers: list, rows: list, s_code: str) -> str:
    clean_headers = [sanitize_academic_text(str(h).strip(), s_code) for h in headers]
    clean_rows = [[sanitize_academic_text(str(c).strip(), s_code) for c in r] for r in rows]
    h_line = "| " + " | ".join(clean_headers) + " |"
    s_line = "| " + " | ".join(":---" for _ in clean_headers) + " |"
    r_lines = ["| " + " | ".join(r) + " |" for r in clean_rows]
    tbl = "\n".join([h_line, s_line] + r_lines)
    return f'<div class="overflow-x-auto">\n\n{tbl}\n\n</div>'


def transform_exercise(raw_ex: dict) -> dict:
    ex = copy.deepcopy(raw_ex)
    is_schema_a = "session_code" in ex
    s_code = ex["session_code"] if is_schema_a else ex["session"]
    raw_level = ex["level"]
    bt = ex["bt"]

    # FIX 1: Hoán đổi M2 <-> M3 chuẩn xác 100%
    if raw_level == "M3":
        final_level = "M2"
    elif raw_level == "M2":
        final_level = "M3"
    else:
        final_level = raw_level

    s_info = SESSION_BY_CODE[s_code]
    cfg = LEVEL_CONFIG[final_level]

    lesson_ref = ex["focus_lesson"].strip() if is_schema_a else ex["lesson_ref"].strip()
    title = (ex["h1"] if is_schema_a else ex["title"]).strip()
    context = ex["context"].strip()
    if is_schema_a:
        situation = ex["situation"].strip()
        data_intro = ex["data_intro"].strip()
        headers, rows = ex["table"][0], ex["table"][1:]
    else:
        situation = f"Bạn đảm nhận vai trò **{ex['role'].strip()}**. {ex['problem'].strip()}"
        data_intro = ex["table_intro"].strip()
        headers, rows = ex["headers"], ex["rows"]

    raw_tasks = [t.strip() for t in ex["tasks"]]
    if final_level == "M2":
        merged_t3, _ = CUSTOM_M2_CONDENSE[(s_code, bt)]
        tasks = [raw_tasks[0], raw_tasks[1], merged_t3]
    elif final_level == "M3":
        added_t4, _ = CUSTOM_M3_EXPAND[(s_code, bt)]
        tasks = [raw_tasks[0], raw_tasks[1], raw_tasks[2], added_t4]
    else:
        tasks = raw_tasks

    assert len(tasks) == cfg["task_count"], f"{s_code}_{final_level}_{bt}: task count {len(tasks)} != {cfg['task_count']}"

    # Làm sạch ngôn ngữ học thuật & phạm vi Session trên toàn bộ trường văn bản
    title = sanitize_academic_text(title, s_code)
    lesson_ref = sanitize_academic_text(lesson_ref, s_code)
    context = sanitize_academic_text(context, s_code)
    situation = sanitize_academic_text(situation, s_code)
    data_intro = sanitize_academic_text(data_intro, s_code)
    tasks = [sanitize_academic_text(t, s_code) for t in tasks]

    deliv_items = extract_deliverable_items(ex, s_code, final_level, bt)
    tool_line, tool_steps = get_session_tool_spec(s_code, final_level, s_info)

    table_wrapped = format_wrapped_md_table(headers, rows, s_code)
    rubric_md = build_rubric_markdown(
        s_code=s_code,
        final_level=final_level,
        bt=bt,
        tasks=tasks,
        headers=headers,
        enterprise=s_info["enterprise"],
    )

    ex_code = f"AI101_{s_code}_BTVN_{final_level}_{bt}"
    clo_str = ", ".join(f"{c} ({CLOS[c]})" for c in s_info["clos"])
    tasks_md = "\n".join(f"{i}. {t}" for i, t in enumerate(tasks, 1))
    steps_md = "\n".join(f"{i}. {st}" for i, st in enumerate(tool_steps, 1))
    n_parts = cfg["task_count"]
    deliv_sub_md = "\n".join(f"  - {d}" for d in deliv_items)

    md = f"""# Bài tập về nhà: {title}

## 1. Thông tin bài tập
- **Mã bài tập:** `{ex_code}`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** {clo_str}
- **Session:** {s_info['folder']}
- **Nội dung trọng tâm:** {lesson_ref}
- **Mức độ:** {cfg['label']}
- **Thời gian làm bài dự kiến:** {cfg['duration']} phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** {tool_line}

## 2. Bối cảnh
{context}

## 3. Tình huống
{situation}

## 4. Dữ liệu / Thông tin đầu vào
{data_intro}

{table_wrapped}

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/{s_info['dataset_csv']}` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
{tasks_md}

### Hướng dẫn thao tác công cụ thực hành
{steps_md}

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **{cfg['word_range']}**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm {n_parts} phần tương ứng với {n_parts} nhiệm vụ:**
{deliv_sub_md}

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%).

{rubric_md}
"""
    return {
        "s_code": s_code,
        "level": final_level,
        "bt": bt,
        "ex_code": ex_code,
        "folder": s_info["folder"],
        "title": title,
        "duration": cfg["duration"],
        "md": md,
    }


def backup_before_write(target_path: str):
    if os.path.exists(target_path):
        rel = os.path.relpath(target_path, BASE_DIR)
        bak_path = os.path.join(BACKUP_ROOT, rel)
        os.makedirs(os.path.dirname(bak_path), exist_ok=True)
        shutil.copy2(target_path, bak_path)


# ==============================================================================
# 8. BỘ KIỂM ĐỊNH CHẤT LƯỢNG TỰ ĐỘNG NGHIÊM NGẶT TRÊN 150/150 FILE BTVN
# ==============================================================================
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "]+",
    flags=re.UNICODE,
)

STRICT_FORBIDDEN_WORDS = [
    "ép mua", "ép khách", "thần thánh", "tâm phục khẩu phục", "mù quáng", "nhồi nhét",
    "học vẹt", "quên sạch", "cụt lủn", "rác đầu vào", "bịa đặt", "tự bịa", "bịa ra",
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát", "đẫm máu", "tàn khốc",
    "hủy diệt", "tàn phá", "nghiền nát", "thiêu rụi", "vỡ trận", "bóp nghẹt",
    "đốt tiền", "siêu nhanh", "mới toanh", "trong tích tắc", "chiêu trò", "bẫy khách",
    "móc túi", "lùa gà", "cò mồi", "chém gió", "an tâm chặt chẽ", "màn khói",
    "cháy giáo án", "hồn nhiên", "ảo tưởng", "cày cuốc", "đỉnh cao", "trắng rỗng",
    "có hình hài rõ ràng", "tự huyễn hoặc", "chết lặng", "cãi tay đôi", "học lỏm",
]

RUBRIC_ROW_ID_RE = re.compile(
    r"\b(?:FPT|LC|SPEC|MM|HR|FS|VC|B2B|OB|CM|PC|ZL|QA|CF|VAT|EM|PK|SP|SL|MK|FL|"
    r"HC|EX|GM|DL|UP|HN|FZ|SR|TS|SUP|KIT|GD|IC|MW|AC|SHOT|TEST|CASE|AD|TR|CH|PR|MX|"
    r"VNM|SN|GHTK|COD|RE|PKG|INT|MOD|PNJ|CNF|AUD|MISS|VIP|CPS|TI|SW|CMB|SWP|FIN|"
    r"WCM|FRS|MSN|MD|TL|YC|OPT)_[A-Z0-9_]+\b"
)


def audit_all_150_files(written_paths: list):
    assert len(written_paths) == 150, f"Expected 150 files, found {len(written_paths)}"
    h1_set = set()
    level_order_expected = {
        "M1": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
        "M2": "Mức 2: Vận dụng nâng cao (VDNC) - FAIR",
        "M3": "Mức 3: Phân tích (PT) - MEDIUM",
        "M4": "Mức 4: Sáng tạo (ST) - GOOD",
        "M5": "Mức 5: Thiết kế (TK) - EXCELLENT",
    }

    for path in sorted(written_paths):
        fname = os.path.basename(path)
        m_fn = re.match(r"^AI101_(S\d{2})_BTVN_(M[1-5])_(BT[1-3])\.md$", fname)
        assert m_fn, f"Invalid filename: {fname}"
        s_code, lv, bt = m_fn.groups()

        with open(path, "r", encoding="utf-8") as f:
            md = f.read()

        # 1. H1 duy nhất, không ALL CAPS
        m_h1 = re.match(r"^# Bài tập về nhà: (.+)$", md.splitlines()[0])
        assert m_h1, f"{fname}: invalid H1"
        h1_txt = m_h1.group(1).strip()
        assert not h1_txt.isupper(), f"{fname}: ALL CAPS H1"
        assert h1_txt.lower() not in h1_set, f"{fname}: duplicate H1 '{h1_txt}'"
        h1_set.add(h1_txt.lower())

        # 2. Đủ 7 phần chuẩn + đúng nhãn Mức độ & Thời gian <= 60 phút
        for sec_i in range(1, 8):
            assert f"\n## {sec_i}. " in md, f"{fname}: missing ## {sec_i}."
        assert f"- **Mã bài tập:** `AI101_{s_code}_BTVN_{lv}_{bt}`" in md, f"{fname}: mismatched exercise code"
        assert f"- **Mức độ:** {level_order_expected[lv]}" in md, f"{fname}: wrong level label"
        m_dur = re.search(r"- \*\*Thời gian làm bài dự kiến:\*\* (\d+) phút", md)
        assert m_dur and int(m_dur.group(1)) <= 60, f"{fname}: duration invalid"
        assert "- **Công cụ thực hành sử dụng:**" in md, f"{fname}: missing tool declaration"

        # 3. Kiểm tra chống rò rỉ phạm vi kiến thức chưa học (Scope Leakage = 0)
        low_md = md.lower()
        if s_code in ("S01", "S02", "S03", "S04", "S05", "S06"):
            for banned_s1_6 in ("gem manager", "gemini gems", "new gem", "knowledge base"):
                assert banned_s1_6 not in low_md, f"{fname}: leaked '{banned_s1_6}' in {s_code}!"
            assert not re.search(r"\bgems?\b", low_md), f"{fname}: leaked 'Gem/Gems' in {s_code}!"
        if s_code == "S06":
            for banned_s6 in ("v1.0", "v2.0", "hồi quy", "regression"):
                assert banned_s6 not in low_md, f"{fname}: leaked '{banned_s6}' in S06!"
        if s_code in ("S01", "S02", "S03", "S04", "S05"):
            assert "instructions" not in low_md, f"{fname}: leaked 'Instructions' in {s_code}!"
            assert not re.search(r"\bchatbot\b", low_md), f"{fname}: leaked 'Chatbot' in {s_code}!"
        if s_code in ("S01", "S02", "S03"):
            for banned_s1_3 in ("few-shot", "zero-shot", "prompt chaining", "task decomposition", "test case"):
                assert banned_s1_3 not in low_md, f"{fname}: leaked '{banned_s1_3}' in {s_code}!"
        if s_code == "S01":
            for banned_s1 in ("rctco", "countifs", "averageif", "sumifs", "vlookup", "regex", "regular expression"):
                assert banned_s1 not in low_md, f"{fname}: leaked '{banned_s1}' in S01!"

        # 4. Kiểm tra bọc <div class="overflow-x-auto"> quanh bảng Mục 4 & Disclaimer
        sec4 = md.split("## 4. Dữ liệu / Thông tin đầu vào")[1].split("## 5. Nhiệm vụ thực hành")[0]
        assert '<div class="overflow-x-auto">' in sec4 and "</div>" in sec4, f"{fname}: missing overflow-x-auto wrapper in Sec 4"
        assert "| :---" in sec4, f"{fname}: missing Markdown table in Sec 4"
        assert "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*" in sec4, f"{fname}: missing disclaimer"

        # 5. Kiểm tra đồng bộ Mục 5, Mục 6, Mục 7
        sec5 = md.split("## 5. Nhiệm vụ thực hành")[1].split("## 6. Yêu cầu sản phẩm đầu ra")[0]
        sec6 = md.split("## 6. Yêu cầu sản phẩm đầu ra")[1].split("## 7. Tiêu chí đánh giá sản phẩm (Rubric)")[0]
        sec7 = md.split("## 7. Tiêu chí đánh giá sản phẩm (Rubric)")[1]

        assert "### Yêu cầu nhiệm vụ chuyên môn" in sec5 and "### Hướng dẫn thao tác công cụ thực hành" in sec5, f"{fname}: missing Sec 5 subheaders"
        prof_part = sec5.split("### Yêu cầu nhiệm vụ chuyên môn")[1].split("### Hướng dẫn thao tác công cụ thực hành")[0]
        guide_part = sec5.split("### Hướng dẫn thao tác công cụ thực hành")[1]

        prof_tasks = re.findall(r"^\d+\.\s+.+$", prof_part.strip(), flags=re.M)
        guide_steps = re.findall(r"^\d+\.\s+.+$", guide_part.strip(), flags=re.M)
        expected_tasks = 3 if lv in ("M1", "M2") else 4
        assert len(prof_tasks) == expected_tasks, f"{fname}: expected {expected_tasks} tasks, got {len(prof_tasks)}"
        assert len(guide_steps) == 3, f"{fname}: expected 3 tool guide steps, got {len(guide_steps)}"

        deliv_parts = re.findall(r"^\s*-\s*\(\d+\)\s+.+$", sec6, flags=re.M)
        assert len(deliv_parts) == expected_tasks, f"{fname}: Sec 6 parts {len(deliv_parts)} != {expected_tasks}"

        # 6. Kiểm tra nghiêm ngặt Mục 7 Rubric: 0 dấu '|', tổng 10.0 điểm (100%), khớp ý con, 0 bullet không điểm, 0 lộ ID/đáp số
        assert "|" not in sec7, f"{fname}: FORBIDDEN '|' character inside Sec 7 Rubric!"
        crit_headers = re.findall(r"^- \*\*Tiêu chí (\d+) — .+?\((\d+)% - (\d+\.\d) điểm\):\*\*$", sec7, flags=re.M)
        expected_crits = expected_tasks + 1
        assert len(crit_headers) == expected_crits, f"{fname}: expected {expected_crits} rubric criteria, got {len(crit_headers)}"
        tot_pct = sum(int(x[1]) for x in crit_headers)
        tot_pts = round(sum(float(x[2]) for x in crit_headers), 2)
        assert tot_pct == 100 and tot_pts == 10.0, f"{fname}: rubric total {tot_pct}% / {tot_pts} != 100% / 10.0"

        # Kiểm tra mọi dòng bullet trong Mục 7 đều có điểm và tổng điểm ý con khớp tiêu chí mẹ
        blocks = re.split(r"^- \*\*Tiêu chí \d+ — ", sec7, flags=re.M)[1:]
        for b_idx, blk in enumerate(blocks, 1):
            parent_pts = float(crit_headers[b_idx - 1][2])
            sub_lines = [ln for ln in blk.splitlines()[1:] if ln.strip()]
            assert len(sub_lines) >= 1, f"{fname}: criterion {b_idx} has no sub-bullets"
            sub_sum = 0.0
            for sl in sub_lines:
                assert sl.startswith("  - "), f"{fname}: unexpected line in Rubric: {sl}"
                m_pt = re.search(r"\((\d+\.\d) điểm\)\.$", sl.strip())
                assert m_pt, f"{fname}: unpointed or malformed sub-bullet in Rubric: {sl}"
                sub_sum += float(m_pt.group(1))
            assert round(sub_sum, 2) == parent_pts, f"{fname}: crit {b_idx} sub-sum {sub_sum} != {parent_pts}"

        assert f"bố cục rõ {expected_tasks} phần tương ứng với {expected_tasks} nhiệm vụ" in sec7, (
            f"{fname}: missing exact layout alignment phrase in Rubric"
        )
        assert not RUBRIC_ROW_ID_RE.search(sec7), f"{fname}: leaked row ID inside Rubric: {RUBRIC_ROW_ID_RE.search(sec7).group(0)}"
        # Không lộ con số đáp án cụ thể kiểu '= 108 phút' hay '15.500.000 VND' trong Rubric
        assert not re.search(r"=\s*\d|\b\d{1,3}(?:\.\d{3})+\s*(?:VND|đ|đồng)\b", sec7), (
            f"{fname}: leaked numerical answer in Rubric!"
        )

        # 7. Kiểm tra 0 từ cấm / khẩu ngữ & 0 Emoji Unicode trên toàn văn
        assert not EMOJI_RE.search(md), f"{fname}: contains Unicode emoji!"
        for fw in STRICT_FORBIDDEN_WORDS:
            assert fw not in low_md, f"{fname}: contains forbidden word '{fw}'"
        assert not re.search(r"\bsếp\b|\btoang\b", low_md), f"{fname}: contains forbidden word 'sếp/toang'"

    print("================================================================================")
    print("AUDIT PASSED 100%: All 150/150 BTVN files verified with ZERO violations!")
    print("  - 150 unique H1 titles across 10 Sessions x 5 Levels x 3 Exercises")
    print("  - Level progression fixed 100%: M1 (VDCB) -> M2 (VDNC) -> M3 (PT) -> M4 (ST) -> M5 (TK)")
    print("  - Scope leakage = 0 across S01..S06 (0 Gems/KB in S01-S06, 0 Instructions/Chatbot in S01-S05, 0 Few-shot/Chaining in S01-S03, 0 COUNTIFS/AVERAGEIF/Regex in S01)")
    print("  - 150/150 tables wrapped in <div class=\"overflow-x-auto\">; 0 '|' in Section 7 Rubric")
    print("  - 1-to-1 alignment Sec 5 == Sec 6 == Sec 7 (3 tasks/parts for M1-M2; 4 tasks/parts for M3-M5; 10.0 pts exact)")
    print("  - 0 row-ID or numerical calculation spoilers in Section 7 Rubric")
    print("  - 0 forbidden/colloquial words, 0 Unicode emojis, all durations <= 60 mins")
    print("================================================================================")


def main():
    all_raw = (
        list(b1_4.EXERCISES)
        + list(b5.EXERCISES_S05)
        + list(b6_9.EXERCISES)
        + list(b10.EXERCISES_S10)
    )
    assert len(all_raw) == 150, f"Expected 150 raw exercises, got {len(all_raw)}"

    transformed = [transform_exercise(raw) for raw in all_raw]
    # Sắp xếp chuẩn theo Session -> M1..M5 -> BT1..BT3
    transformed.sort(key=lambda x: (x["s_code"], x["level"], x["bt"]))

    written_paths = []
    per_session = Counter()

    for item in transformed:
        out_path = os.path.join(COURSE_DIR, item["folder"], "BTVN", f"{item['ex_code']}.md")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        backup_before_write(out_path)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(item["md"])
        written_paths.append(out_path)
        per_session[item["s_code"]] += 1

    for sc in sorted(per_session.keys()):
        print(f"  [{sc}] Backed up & wrote {per_session[sc]}/15 BTVN files")

    audit_all_150_files(written_paths)


if __name__ == "__main__":
    main()
