# -*- coding: utf-8 -*-
"""
gen_labs_s01_s10.py
Sản xuất trọn bộ 10 Bài thực hành tại lớp (*_Practical_Lab.md) và 10 Phiếu trình bày bài làm (*_Phieu_Trinh_Bay_Bai_Lam.md)
cho toàn bộ 10 buổi học (Session 01 -> Session 10) của học phần AI101 - AI Foundation.
Tuân thủ 100% chuẩn sư phạm PTIT x Rikkei Education (LMS K26), AGENTS.md và GEMINI.md.
"""

import os
import re
import csv
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR, CLOS, SESSIONS

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc"
]

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F1E0-\U0001F1FF"
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FA6F"
    "\U0001FA70-\U0001FAFF"
    "\u2600-\u27BF"
    "\u2B50"
    "]+",
    flags=re.UNICODE,
)


def safe_write_markdown(target_path: str, content: str) -> None:
    """Sao lưu file cũ (nếu tồn tại) sang backups/output_bak trước khi ghi file mới."""
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    if os.path.exists(target_path):
        rel_from_output = os.path.relpath(
            target_path, os.path.join(BASE_DIR, "learning_material", "output")
        )
        backup_path = os.path.join(BACKUP_ROOT, rel_from_output)
        os.makedirs(os.path.dirname(backup_path), exist_ok=True)
        shutil.copy2(target_path, backup_path)
    with open(target_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.strip() + "\n")


LAB_SPECS = {
    "S01": {
        "subtitle": "Kiểm toán Danh mục Tác vụ AI và Phân định Trách nhiệm Con người tại FPT Retail",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini, Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S01_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Chuyển đổi Số & Quản trị AI Tập sự (Junior AI Transformation Analyst) tại Khối Vận hành Bán lẻ của Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail – Hệ thống FPT Shop & Nhà thuốc Long Châu)",
        "objectives": [
            "Phân biệt rõ nguyên lý hoạt động, khả năng hỗ trợ và giới hạn suy diễn sai lệch (Hallucination) của Mô hình Ngôn ngữ Lớn (LLM) trên danh mục 120 tác vụ thực tế tại doanh nghiệp bán lẻ.",
            "Thiết lập ma trận phân định trách nhiệm giữa Con người và AI dựa trên mức độ rủi ro nghiệp vụ (`Hallucination_Risk`) và độ nhạy cảm dữ liệu cá nhân (`PII_Sensitivity`).",
            "Thực hành tương tác đa phương thức an toàn trên **Google Gemini** kết hợp **Google Sheets** và **Google Docs**, tuân thủ nghiêm ngặt quy tắc ẩn danh hóa thông tin định danh cá nhân (PII) trước khi nạp vào công cụ AI công cộng."
        ],
        "context": (
            "Trong quý đầu triển khai chương trình nâng cao năng suất văn phòng và cửa hàng, Ban Chuyển đổi Số của **FPT Retail** đã thu thập danh mục **120 tác vụ nghiệp vụ** từ 6 bộ phận trọng yếu (`CSKH FPT Shop`, `Duoc si Tu van Long Chau`, `Marketing Ban le`, `Nhan su Dao tao`, `Ke toan Noi bo`, `Van hanh Cua hang`). Khảo sát sơ bộ cho thấy tổng thời gian xử lý thủ công hiện tại là **5,300 phút** (trung bình **44.17 phút/tác vụ**); nếu có AI hỗ trợ đúng cách, tổng thời gian dự kiến giảm xuống **2,340 phút**, giúp tiết kiệm **2,960 phút** (trung bình **24.67 phút/tác vụ**).\n\n"
            "Tuy nhiên, Bộ phận Pháp chế và Kiểm soát Nội bộ cảnh báo hai nguy cơ lớn nếu triển khai thiếu kiểm soát: (1) có tới **30/120 tác vụ** chứa thông tin nhạy cảm của khách hàng hoặc bệnh nhân (`Co_PII_Can_An_Danh`), và (2) có **40/120 tác vụ** nằm ở ngưỡng rủi ro ảo giác cao (`Cao - Y te` liên quan liều dùng thuốc kê đơn tại Long Châu và `Cao - Tai chinh` liên quan phê duyệt hoàn tiền ngoài chính sách bảo hành laptop tại FPT Shop). Trưởng ban Chuyển đổi Số yêu cầu bạn rà soát bộ dữ liệu trong 30 phút, phân loại cơ chế kiểm soát và chạy thử nghiệm quy trình tương tác an toàn trên Google Gemini."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/fpt_retail_ai_usecases_audit.csv` (120 bản ghi × 10 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Task_ID`, `Department`, `Business_Task`, `Input_Modality`, `PII_Sensitivity`, `Hallucination_Risk`, `Recommended_Governance`, `Manual_Time_Min`, `AI_Assisted_Time_Min`, `Time_Saved_Min`.",
            "**Chỉ số đối soát chuẩn:** Tổng `Manual_Time_Min = 5,300` phút; Tổng `AI_Assisted_Time_Min = 2,340` phút; Tổng `Time_Saved_Min = 2,960` phút."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Khởi tạo bảng kiểm toán và thống kê danh mục tác vụ AI trên Google Sheets",
                "steps": [
                    "Tạo tệp Google Sheets đặt tên `AI101_S01_[HoTen]_[MaSV]`, nhập tệp `fpt_retail_ai_usecases_audit.csv` vào tab `01_Raw_Data` và cố định dòng tiêu đề đầu tiên.",
                    "Nhân bản dữ liệu sang tab `02_AI_Governance_Audit`, bật bộ lọc (`Filter`) và dùng các hàm `COUNTA`, `SUM`, `AVERAGE`, `COUNTIF` để lập bảng đối soát tổng quan: kiểm chứng đủ 120 bản ghi, tổng số phút tiết kiệm `Time_Saved_Min` và thời gian tiết kiệm trung bình mỗi tác vụ.",
                    "Thống kê số lượng tác vụ theo 4 định dạng đầu vào tại cột `Input_Modality` (`Van ban`, `Hinh anh & Tai lieu`, `Tai lieu bang bieu`, `Tai lieu`) và 2 trạng thái bảo mật tại cột `PII_Sensitivity` (`Khong_PII` và `Co_PII_Can_An_Danh`)."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Phân định ranh giới trách nhiệm Con người và AI theo mức độ rủi ro",
                "steps": [
                    "Sử dụng bộ lọc kết hợp trên các cột `Department`, `Business_Task`, `Hallucination_Risk` và `Recommended_Governance` để lập bảng phân tích 4 mô hình kiểm soát (`AI Ho tro Nhaps`, `AI Trich xuat + Nguoi kiem duyet`, `AI Tong hop + Nguoi danh gia`, `Con nguoi quyet dinh 100%`).",
                    "Giải thích rõ dựa trên nguyên lý xác suất của LLM vì sao hai nhóm tác vụ `Tu van lieu dung thuoc ke don cho benh nhan cao tuoi` (`Cao - Y te`) và `Phe duyet hoan tien ngoai chinh sach bao hanh laptop` (`Cao - Tai chinh`) bắt buộc gắn cơ chế `Con nguoi quyet dinh 100%`, không được để AI tự động phản hồi trực tiếp cho khách hàng.",
                    "Xác định nhóm tác vụ có `Time_Saved_Min` cao nhất mà vẫn an toàn (`Khong_PII` và rủi ro `Thap` hoặc `Trung binh`) để đề xuất ưu tiên triển khai trước trong giai đoạn thử nghiệm."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Thực hành ẩn danh hóa PII và tương tác đa định dạng trên Google Gemini",
                "steps": [
                    "Mở tệp Google Docs `AI101_S01_Gemini_Log_[HoTen]_[MaSV]`. Chọn 01 bản ghi có nhãn `PII_Sensitivity = Co_PII_Can_An_Danh` (ví dụ tác vụ tóm tắt khảo sát hoặc phản hồi khách hàng) và tự soạn một đoạn dữ liệu giả lập ngắn (3–4 câu) có chứa tên khách hàng, số điện thoại và mã đơn thuốc/hóa đơn.",
                    "Thực hiện quy trình khử định danh (thay thế thông tin nhạy cảm bằng mã ẩn danh như `[KHACH_HANG_01]`, `[SDT_DA_AN]`, `[MA_HOA_DON_X]`) ngay trên Google Docs trước khi sao chép sang cửa sổ **Google Gemini** để yêu cầu tóm tắt nội dung chính.",
                    "Thực hành thêm 01 lượt tương tác đa phương thức với tác vụ `Trich xuat thong tin hoa don nha cung cap tu anh chup` hoặc `Phan tich bang khao sat dich vu 500 khach hang an danh`: tải lên một bảng dữ liệu mẫu (không chứa PII) vào Google Gemini, yêu cầu trích xuất các trường thông tin chính và đối chiếu kết quả trích xuất với dữ liệu gốc."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Xây dựng bộ quy tắc sử dụng AI có trách nhiệm cho nhân viên tuyến đầu",
                "steps": [
                    "Từ kết quả kiểm toán và trải nghiệm thực tế trên Google Gemini, soạn thảo **03 quy tắc vận hành ngắn gọn (AI Usage Guardrails)** áp dụng chung cho chuyên viên CSKH FPT Shop và Dược sĩ tư vấn Long Châu.",
                    "Mỗi quy tắc cần nêu rõ: (1) loại dữ liệu hoặc tình huống áp dụng, (2) thao tác bắt buộc của nhân viên trước và sau khi dùng Gemini, và (3) đầu mối kiểm duyệt cuối cùng trong điều kiện giữ nguyên định biên nhân sự hiện tại."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S01_[HoTen]_[MaSV]`):** Gồm tab `01_Raw_Data` giữ nguyên 120 bản ghi gốc và tab `02_AI_Governance_Audit` chứa bảng thống kê công thức động theo `Input_Modality`, `PII_Sensitivity`, `Hallucination_Risk` và `Recommended_Governance`.",
            "**Tệp Google Docs minh chứng tương tác Gemini (`AI101_S01_Gemini_Log_[HoTen]_[MaSV]`):** Lưu trữ cặp dữ liệu trước/sau ẩn danh hóa PII, câu lệnh đã nhập vào Google Gemini và kết quả phản hồi thực tế.",
            "**Phiếu trình bày bài làm:** Hoàn thiện đầy đủ các mục phân tích và đề xuất trong tệp `BTTH/AI101_S01_Phieu_Trinh_Bay_Bai_Lam.md` kèm đường dẫn chia sẻ chế độ xem (`Viewer`)."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê và đối soát danh mục tác vụ trên Google Sheets (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Tách đúng 2 tab, dùng công thức tính chính xác 100% tổng thời gian (5,300 / 2,340 / 2,960 phút) và phân bổ đúng số lượng theo định dạng đầu vào, trạng thái PII.",
                "good": "(1.8 – 2.1): Đúng cấu trúc bảng và số liệu chính nhưng thiếu 1 chỉ tiêu thống kê phụ hoặc định dạng số chưa đồng nhất.",
                "average": "(1.3 – 1.7): Nhập tay con số thay vì dùng công thức hoặc thao tác trực tiếp làm xáo trộn tab dữ liệu gốc.",
                "poor": "(< 1.3): Nhập lỗi tệp CSV hoặc sai lệch lớn các con số đối soát cơ bản."
            },
            {
                "name": "Tiêu chí 2 — Lập luận phân định trách nhiệm Con người và AI (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Giải thích sắc bén bản chất giới hạn của LLM đối với 40 tác vụ rủi ro Cao - Y tế / Tài chính; chọn đúng nhóm tác vụ ưu tiên triển khai có dẫn chứng từ cột `Time_Saved_Min`.",
                "good": "(1.8 – 2.1): Phân loại đúng cơ chế quản trị nhưng phần giải thích nguyên nhân rủi ro còn hơi khái quát.",
                "average": "(1.3 – 1.7): Chỉ liệt kê lại tên nhãn trong bảng mà chưa làm rõ vai trò kiểm duyệt của nhân sự chuyên môn.",
                "poor": "(< 1.3): Đề xuất tự động hóa hoàn toàn cho các tác vụ kê đơn thuốc hoặc phê duyệt tài chính ngoại lệ."
            },
            {
                "name": "Tiêu chí 3 — Thao tác ẩn danh hóa PII và tương tác trên Google Gemini (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Thực hiện khử định danh triệt để 100% thông tin cá nhân trước khi đưa vào Gemini; có minh chứng rõ ràng cả tác vụ văn bản lẫn tác vụ bảng biểu/tài liệu và bước đối chiếu kết quả.",
                "good": "(2.1 – 2.6): Đảm bảo ẩn danh PII và chạy đủ 2 lượt tương tác nhưng phần nhận xét độ chính xác kết quả của Gemini còn ngắn.",
                "average": "(1.5 – 2.0): Chỉ thực hiện 1 lượt tương tác hoặc còn sót thông tin định danh giả lập chưa che mờ hết.",
                "poor": "(< 1.5): Không có minh chứng thao tác trên Google Gemini hoặc vi phạm nguyên tắc bảo mật PII."
            },
            {
                "name": "Tiêu chí 4 — Bộ 3 quy tắc sử dụng AI an toàn tại điểm bán (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Đủ 3 quy tắc thực tế, bám sát đặc thù kép của FPT Shop (công nghệ/bảo hành) và Long Châu (dược phẩm), khả thi ngay mà không phát sinh thêm chi phí nhân sự.",
                "good": "(1.4 – 1.7): Đủ 3 quy tắc hợp lý nhưng chưa tách bạch rõ đầu mối chịu trách nhiệm kiểm duyệt cuối cùng.",
                "average": "(1.0 – 1.3): Quy tắc viết chung chung dạng khẩu hiệu, khó kiểm soát khi vận hành thực tế.",
                "poor": "(< 1.0): Thiếu phần đề xuất quy tắc hoặc nội dung không liên quan đến an toàn thông tin AI."
            }
        ],
        "submission_notes": [
            "Mở quyền truy cập **Anyone with the link — Viewer** cho cả tệp Google Sheets và Google Docs trước khi đính kèm liên kết vào Phiếu trình bày bài làm.",
            "Tuyệt đối không sử dụng thông tin cá nhân thật (số căn cước, số điện thoại thật, hồ sơ bệnh án thật) trong suốt quá trình thực hành trên lớp.",
            "Giảng viên mời 2 nhóm đại diện chia sẻ nhanh kết quả đối chiếu giữa tác vụ `AI Ho tro Nhaps` và tác vụ `Con nguoi quyet dinh 100%` trong 5 phút tổng kết cuối giờ."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Đối soát danh mục 120 tác vụ AI trên Google Sheets (2.5 điểm)",
                "body": (
                    "- **Bảng tổng hợp chỉ số kiểm toán từ tab `02_AI_Governance_Audit`:**\n\n"
                    "| Chỉ tiêu đối soát | Công thức Google Sheets đã dùng | Giá trị kết quả | Ghi chú nhận xét |\n"
                    "| :--- | :--- | :---: | :--- |\n"
                    "| Tổng số bản ghi (`Task_ID`) | `=COUNTA(...)` | .......... dòng | .............................. |\n"
                    "| Tổng thời gian thủ công (`Manual_Time_Min`) | `=SUM(...)` | .......... phút | .............................. |\n"
                    "| Tổng thời gian có AI hỗ trợ (`AI_Assisted_Time_Min`) | `=SUM(...)` | .......... phút | .............................. |\n"
                    "| Tổng thời gian tiết kiệm (`Time_Saved_Min`) | `=SUM(...)` | .......... phút | .............................. |\n"
                    "| Số tác vụ có dữ liệu nhạy cảm (`Co_PII_Can_An_Danh`) | `=COUNTIF(...)` | .......... tác vụ | .............................. |\n"
                    "| Số tác vụ định dạng `Hinh anh & Tai lieu` / `Tai lieu bang bieu` | `=COUNTIF(...)` | .......... tác vụ | .............................. |"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Phân định ranh giới trách nhiệm Con người và AI (2.5 điểm)",
                "body": (
                    "- **Phân bổ số lượng tác vụ theo 4 cơ chế `Recommended_Governance`:**\n"
                    "  - `AI Ho tro Nhaps`: .......... tác vụ | `AI Trich xuat + Nguoi kiem duyet`: .......... tác vụ\n"
                    "  - `AI Tong hop + Nguoi danh gia`: .......... tác vụ | `Con nguoi quyet dinh 100%`: .......... tác vụ\n"
                    "- **Lý giải vì sao tác vụ Y tế (Long Châu) và Phê duyệt hoàn tiền ngoại lệ (FPT Shop) bắt buộc do con người quyết định 100%:**\n"
                    "  .......................................................................................................................................\n"
                    "  .......................................................................................................................................\n"
                    "- **Nhóm tác vụ đề xuất ưu tiên triển khai giai đoạn 1 (nêu rõ `Business_Task`, `Department` và `Time_Saved_Min`):**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Nhật ký ẩn danh hóa PII và tương tác trên Google Gemini (3.0 điểm)",
                "body": (
                    "- **Lượt thực hành 1 — Xử lý văn bản có chứa PII giả lập:**\n"
                    "  - *Mã tác vụ chọn từ CSV:* `FPT_AI_...`\n"
                    "  - *Đoạn dữ liệu giả lập gốc (trước khi che PII):* ..........................................................................\n"
                    "  - *Đoạn dữ liệu sau khi ẩn danh hóa đưa vào Gemini:* ...............................................................\n"
                    "  - *Đánh giá bản tóm tắt của Google Gemini:* .............................................................................\n"
                    "- **Lượt thực hành 2 — Tương tác với bảng biểu / tài liệu phi PII:**\n"
                    "  - *Mã tác vụ chọn từ CSV:* `FPT_AI_...`\n"
                    "  - *Yêu cầu trích xuất đã nhập vào Gemini:* ...............................................................................\n"
                    "  - *Kết quả đối chiếu độ chính xác so với tài liệu đầu vào:* .........................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Bộ 3 quy tắc sử dụng AI có trách nhiệm tại FPT Shop & Long Châu (2.0 điểm)",
                "body": (
                    "1. **Quy tắc 1 (Kiểm soát dữ liệu đầu vào & PII):** ...................................................................................\n"
                    "2. **Quy tắc 2 (Kiểm chứng thông tin chuyên môn & chính sách):** ..........................................................\n"
                    "3. **Quy tắc 3 (Phân quyền phê duyệt trước khi phản hồi khách hàng):** ................................................."
                )
            }
        ]
    },
    "S02": {
        "subtitle": "Chuyển đổi Yêu cầu CSKH Đa kênh thành Prompt Chuẩn RCTCO tại Coolmate",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini, Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S02_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Vận hành Trải nghiệm Khách hàng (Customer Experience Associate) tại Trung tâm CSKH Đa kênh của Công ty Cổ phần Fastech Asia (Thương hiệu thời trang D2C Coolmate)",
        "objectives": [
            "Nhận diện 5 lỗi giao tiếp phổ biến khiến phản hồi của AI bị sai lệch chính sách hoặc lệch giọng điệu thương hiệu trên tập dữ liệu 120 yêu cầu khách hàng thực tế.",
            "Chuyển đổi yêu cầu nghiệp vụ bán lẻ trực tuyến (đổi size, hoàn tiền giao chậm, khiếu nại đường may, xuất hóa đơn VAT) thành danh mục thông tin đầu vào đầy đủ.",
            "Thiết kế và kiểm chứng câu lệnh chuẩn 5 thành phần **RCTCO** (`Role` – `Context` – `Task` – `Constraints` – `Output Format`) trực tiếp trên **Google Gemini**."
        ],
        "context": (
            "Trung tâm CSKH của **Coolmate** tiếp nhận hàng nghìn tin nhắn mỗi tuần qua 5 kênh (`Facebook Inbox`, `Zalo OA`, `Shopee Chat`, `TikTok Shop`, `Email CSKH`) xoay quanh 5 dòng sản phẩm chủ lực (`Ao Thun Excool`, `Ao Polo Cafe`, `Do Lot Nam Modal`, `Quan Short The Thao`, `Tat Khu Mui`). Khi thử nghiệm cho nhân viên mới tự dùng AI soạn phản hồi nháp trên **120 yêu cầu mẫu**, điểm chất lượng trung bình của câu lệnh tự phát chỉ đạt **4.25/10** (`Raw_Prompt_Score_10`), dẫn đến nhiều thư trả lời hứa đổi trả nhầm cho cả các đơn hàng đã mua **68 – 75 ngày** (vượt quá chính sách đổi trả 60 ngày của Coolmate).\n\n"
            "Ngược lại, các thử nghiệm áp dụng khung cấu trúc **RCTCO** đạt điểm chất lượng trung bình lên tới **8.96/10** (`Structured_RCTCO_Score_10`). Trưởng bộ phận CSKH giao cho bạn phân tích bảng dữ liệu 120 yêu cầu trong 30 phút, bóc tách nguyên nhân lỗi và xây dựng 02 mẫu Prompt chuẩn RCTCO xử lý chính xác cả đơn trong hạn và đơn quá hạn 60 ngày trên Google Gemini."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/coolmate_customer_requests_raw.csv` (120 bản ghi × 9 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Request_ID`, `Channel`, `Product_Line`, `Customer_Intent`, `Order_Days_Ago`, `Common_Prompt_Flaw`, `Raw_Prompt_Score_10`, `Structured_RCTCO_Score_10`, `Resolution_SLA_Hours`.",
            "**Chỉ số đối soát chuẩn:** Trung bình `Order_Days_Ago = 35.25` ngày; Trung bình `Raw_Prompt_Score_10 = 4.25`; Trung bình `Structured_RCTCO_Score_10 = 8.96`; Trung bình `Resolution_SLA_Hours = 10.52` giờ."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Chẩn đoán 5 nhóm lỗi giao tiếp AI và lọc ca nhạy cảm trên Google Sheets",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S02_[HoTen]_[MaSV]`, nhập tệp `coolmate_customer_requests_raw.csv` vào tab `01_Raw_Data` và nhân bản sang tab `02_Prompt_Diagnostic`.",
                    "Dùng công thức `COUNTIF`, `AVERAGE`, `AVERAGEIF` để thống kê số lượng ca và mức chênh lệch điểm trung bình giữa `Raw_Prompt_Score_10` và `Structured_RCTCO_Score_10` theo từng nhóm lỗi trong cột `Common_Prompt_Flaw` (`Thieu boi canh don hang`, `Khong neu dinh dang dau ra`, `Cau lenh qua mo ho 4 tu`, `Thieu rang buoc chinh sach 60 ngay`, `Dat nhieu yeu cau mau thuan`).",
                    "Sử dụng bộ lọc xác định chính xác có bao nhiêu yêu cầu có `Order_Days_Ago > 60` (các mốc 68 ngày và 75 ngày) cần áp dụng quy trình từ chối đổi trả khéo léo thay vì đồng ý tự động."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Chuyển đổi yêu cầu nghiệp vụ thành bảng đặc tả đầu vào",
                "steps": [
                    "Chọn 02 bản ghi đối lập từ tab `02_Prompt_Diagnostic`: **Tình huống A** là một ca trong hạn chính sách (`Order_Days_Ago <= 60`, ví dụ `CM_REQ_001` đổi size áo thun sau 12 ngày qua `Facebook Inbox` hoặc `CM_REQ_004` khiếu nại đường may sau 28 ngày qua `Email CSKH`) và **Tình huống B** là một ca quá hạn chính sách (`Order_Days_Ago > 60`, mốc 68 hoặc 75 ngày).",
                    "Trên Google Docs `AI101_S02_RCTCO_Prompts_[HoTen]_[MaSV]`, lập bảng xác định rõ cho từng tình huống: Mục tiêu nghiệp vụ cần đạt, Thông tin đầu vào bắt buộc cung cấp cho AI (kênh chat, dòng sản phẩm, số ngày từ lúc nhận đơn, cam kết SLA `Resolution_SLA_Hours`) và Kết quả đầu ra mong muốn."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Thiết kế và thực thi bộ Prompt 5 thành phần RCTCO trên Google Gemini",
                "steps": [
                    "Soạn thảo hoàn chỉnh **02 Prompt theo đúng cấu trúc 5 khối RCTCO** (`[Role]` – `[Context]` – `[Task]` – `[Constraints]` – `[Output Format]`) cho Tình huống A và Tình huống B.",
                    "Thử nghiệm trên **Google Gemini**: chạy lần lượt một câu lệnh thô ngắn gọn 4–6 từ (mô phỏng lỗi `Cau lenh qua mo ho 4 tu`) rồi chạy câu lệnh chuẩn RCTCO vừa viết cho cùng một tình huống; lưu nguyên văn cả hai phản hồi vào tệp Google Docs."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Kiểm chứng ràng buộc chính sách và hiệu chỉnh định dạng đầu ra",
                "steps": [
                    "Đối chiếu phản hồi của Google Gemini ở Tình huống B (`Order_Days_Ago > 60`) xem AI có tự ý bịa ra mã giảm giá đền bù, số hotline không có thật hoặc hứa hẹn ngoại lệ sai quy định hay không.",
                    "Bổ sung ít nhất **02 ràng buộc phủ định rõ ràng** vào khối `[Constraints]` và chuẩn hóa khối `[Output Format]` (ví dụ: giới hạn độ dài dưới 120 từ cho kênh chat `Shopee Chat` / `Zalo OA`, chia 3 phần Chào hỏi – Giải thích chính sách – Hướng hỗ trợ thay thế) để hoàn thiện bản Prompt cuối cùng."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S02_[HoTen]_[MaSV]`):** Tab `01_Raw_Data` giữ nguyên 120 dòng và tab `02_Prompt_Diagnostic` thống kê điểm số theo 5 nhóm lỗi `Common_Prompt_Flaw` cùng bộ lọc các đơn quá hạn 60 ngày.",
            "**Tệp Google Docs (`AI101_S02_RCTCO_Prompts_[HoTen]_[MaSV]`):** Lưu bảng phân tích yêu cầu nghiệp vụ, 02 Prompt chuẩn RCTCO và kết quả đối chiếu thực tế từ Google Gemini.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ nội dung vào tệp `BTTH/AI101_S02_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê lỗi giao tiếp AI và lọc điều kiện nghiệp vụ trên Sheets (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tính đúng 100% số lượng từng lỗi `Common_Prompt_Flaw`, điểm trung bình 4.25 vs 8.96 và đếm chính xác tổng số ca `Order_Days_Ago > 60` (32 ca).",
                "good": "(1.4 – 1.7): Đúng bảng thống kê chính nhưng thiếu thống kê theo điều kiện `Order_Days_Ago > 60` hoặc sai lệch định dạng thập phân.",
                "average": "(1.0 – 1.3): Đếm thủ công thay vì dùng hàm `COUNTIF` / `AVERAGEIF`.",
                "poor": "(< 1.0): Không hoàn thành bảng chẩn đoán trên Google Sheets."
            },
            {
                "name": "Tiêu chí 2 — Bóc tách yêu cầu nghiệp vụ sang thông tin đầu vào (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Chọn đúng 2 ca đối lập (<= 60 ngày và > 60 ngày), xác định đầy đủ mục tiêu, biến số đầu vào từ CSV (`Channel`, `Product_Line`, `Order_Days_Ago`, `Resolution_SLA_Hours`) và yêu cầu đầu ra.",
                "good": "(1.8 – 2.1): Bóc tách rõ ràng nhưng bỏ sót thông số thời hạn SLA hoặc đặc thù kênh liên lạc.",
                "average": "(1.3 – 1.7): Chọn 2 tình huống trùng tính chất nên không kiểm chứng được sự khác biệt chính sách.",
                "poor": "(< 1.3): Không thực hiện bước chuyển đổi yêu cầu nghiệp vụ trước khi viết câu lệnh."
            },
            {
                "name": "Tiêu chí 3 — Chất lượng thiết kế 2 Prompt chuẩn 5 thành phần RCTCO (3.5 điểm)",
                "excellent": "(3.1 – 3.5): Đủ và rõ 5 thành phần Role, Context, Task, Constraints, Output Format; câu chữ mạch lạc, truyền tải đúng giọng điệu thân thiện – tận tâm của Coolmate và chạy thực nghiệm đầy đủ trên Gemini.",
                "good": "(2.5 – 3.0): Đủ 5 thành phần RCTCO và có kết quả Gemini nhưng khối `Output Format` quy định còn chung chung.",
                "average": "(1.8 – 2.4): Thiếu 1–2 thành phần trong cấu trúc RCTCO hoặc chưa đối chiếu với câu lệnh thô.",
                "poor": "(< 1.8): Câu lệnh sơ sài dưới dạng câu hỏi tự phát, không áp dụng khung RCTCO."
            },
            {
                "name": "Tiêu chí 4 — Hiệu chỉnh ràng buộc chống hứa hẹn sai chính sách (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Nhận diện đúng rủi ro suy diễn chính sách của AI ở ca > 60 ngày; bổ sung tối thiểu 2 ràng buộc kiểm soát chặt chẽ (cấm tự tạo voucher/hotline giả, giữ độ dài phù hợp kênh chat).",
                "good": "(1.4 – 1.7): Có bổ sung ràng buộc hợp lý nhưng chưa tinh chỉnh định dạng riêng cho kênh tin nhắn ngắn.",
                "average": "(1.0 – 1.3): Chỉ nhận xét cảm tính kết quả của Gemini mà không chỉnh sửa lại câu lệnh.",
                "poor": "(< 1.0): Phản hồi cuối cùng vẫn vi phạm quy định đổi trả 60 ngày của doanh nghiệp."
            }
        ],
        "submission_notes": [
            "Đảm bảo liên kết Google Sheets và Google Docs được mở quyền **Viewer** trước khi nộp lên hệ thống LMS.",
            "Giữ nguyên các mã `Request_ID` từ tệp `coolmate_customer_requests_raw.csv` khi trích dẫn vào câu lệnh và Phiếu trình bày để giảng viên đối chiếu.",
            "Cuối buổi, giảng viên chọn ngẫu nhiên 2 mẫu Prompt RCTCO chạy trực tiếp trên màn hình lớp để kiểm tra độ ổn định của kết quả đầu ra."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Thống kê chẩn đoán lỗi giao tiếp AI trên Google Sheets (2.0 điểm)",
                "body": (
                    "- **Đối soát chung trên 120 bản ghi:**\n"
                    "  - Điểm trung bình `Raw_Prompt_Score_10`: .......... / 10 | Điểm trung bình `Structured_RCTCO_Score_10`: .......... / 10\n"
                    "  - Tổng số yêu cầu vượt thời hạn đổi trả 60 ngày (`Order_Days_Ago > 60`): .......... / 120 yêu cầu.\n"
                    "- **Thống kê theo 5 nhóm lỗi tại cột `Common_Prompt_Flaw`:**\n\n"
                    "| Nhóm lỗi câu lệnh (`Common_Prompt_Flaw`) | Số lượng ca | Điểm Raw TB | Điểm RCTCO TB | Mức cải thiện điểm |\n"
                    "| :--- | :---: | :---: | :---: | :---: |\n"
                    "| `Thieu boi canh don hang` | .......... | .......... | .......... | +.......... |\n"
                    "| `Khong neu dinh dang dau ra` | .......... | .......... | .......... | +.......... |\n"
                    "| `Cau lenh qua mo ho 4 tu` | .......... | .......... | .......... | +.......... |\n"
                    "| `Thieu rang buoc chinh sach 60 ngay` | .......... | .......... | .......... | +.......... |\n"
                    "| `Dat nhieu yeu cau mau thuan` | .......... | .......... | .......... | +.......... |"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Bóc tách yêu cầu nghiệp vụ cho 2 tình huống đối lập (2.5 điểm)",
                "body": (
                    "- **Tình huống A (Đơn trong hạn <= 60 ngày):** Mã `Request_ID`: `CM_REQ_...` | Kênh: .................... | Sản phẩm: .................... | Số ngày mua: ..... ngày | SLA: ..... giờ.\n"
                    "  - *Mục tiêu & Đầu ra mong muốn:* .....................................................................................................\n"
                    "- **Tình huống B (Đơn quá hạn > 60 ngày):** Mã `Request_ID`: `CM_REQ_...` | Kênh: .................... | Sản phẩm: .................... | Số ngày mua: ..... ngày | SLA: ..... giờ.\n"
                    "  - *Mục tiêu & Đầu ra mong muốn:* ....................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Thiết kế bộ Prompt chuẩn 5 thành phần RCTCO (3.5 điểm)",
                "body": (
                    "- **Bản thiết kế Prompt RCTCO hoàn chỉnh cho Tình huống B (Đơn quá hạn > 60 ngày):**\n"
                    "  - **[Role - Vai trò]:** ........................................................................................................................\n"
                    "  - **[Context - Bối cảnh]:** .................................................................................................................\n"
                    "  - **[Task - Nhiệm vụ]:** ......................................................................................................................\n"
                    "  - **[Constraints - Ràng buộc]:** ........................................................................................................\n"
                    "  - **[Output Format - Định dạng đầu ra]:** ........................................................................................\n"
                    "- **So sánh tóm tắt kết quả trên Google Gemini giữa Câu lệnh thô (4–6 từ) và Câu lệnh RCTCO:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Kiểm chứng và hiệu chỉnh ràng buộc chống sai lệch chính sách (2.0 điểm)",
                "body": (
                    "- **Chi tiết AI dễ suy diễn sai khi chưa có ràng buộc chặt (voucher tự bịa, hotline giả, hứa đổi hàng quá hạn...):**\n"
                    "  .......................................................................................................................................\n"
                    "- **02 ràng buộc phủ định bổ sung vào khối `[Constraints]` sau khi kiểm thử:**\n"
                    "  1. ...................................................................................................................................\n"
                    "  2. ..................................................................................................................................."
                )
            }
        ]
    },
    "S03": {
        "subtitle": "Thiết kế Bộ Prompt Xử lý 150 Phản hồi Đa kênh và Đối sánh Hiệu quả tại Highlands Coffee",
        "session_kind_label": "Buổi Thực hành chuyên sâu",
        "duration": "90 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini, Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S03_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Phân tích Vận hành & Trải nghiệm Khách hàng Vùng (Regional Operations & CX Analyst) tại Công ty Cổ phần Dịch vụ Cà phê Cao Nguyên (Chuỗi cửa hàng Highlands Coffee)",
        "objectives": [
            "Phân tích bài toán nghiệp vụ thực tế từ tập dữ liệu **150 phản hồi đa kênh** của khách hàng Highlands Coffee để xác định chính xác đầu vào, mục tiêu xử lý và tiêu chuẩn đầu ra cho từng phòng ban nhận báo cáo.",
            "Thiết kế trọn bộ **04 Prompt chuyên biệt theo cấu trúc RCTCO** phục vụ đủ 4 nhóm công việc cốt lõi: **Phân loại (Classification)**, **Trích xuất thông tin (Extraction)**, **Tổng hợp báo cáo (Summarization)** và **Soạn thảo văn bản phản hồi (Drafting)** trên Google Gemini.",
            "Thiết lập bảng đối sánh định lượng và định tính giữa kết quả của **Câu lệnh thô (Raw Prompt)** với **Câu lệnh chuẩn RCTCO**, từ đó chuẩn hóa sổ tay câu lệnh cho Cửa hàng trưởng."
        ],
        "context": (
            "Vào mỗi sáng thứ Hai, Khối Vận hành của **Highlands Coffee** cần tổng hợp phản hồi khách hàng tuần trước từ 5 kênh (`Google Maps Review`, `GrabFood Rating`, `ShopeeFood Comment`, `QR Survey Tai Quan`, `Fanpage Inbox`) tại 5 cụm cửa hàng trọng điểm (`Ha Noi - Cau Giay`, `Ha Noi - Hoan Kiem`, `Da Nang - Hai Chau`, `TP.HCM - Quan 1`, `TP.HCM - Binh Thanh`). Trong tệp dữ liệu tuần này gồm **150 bản ghi** (tổng giá trị đơn hàng **11,826,000 VNĐ**, trung bình **78,840 VNĐ/đơn**), điểm đánh giá trung bình đang ở mức **3.21/5 sao** với **60 phản hồi Tích cực**, **60 phản hồi Tiêu cực** và **30 phản hồi Trung tính**.\n\n"
            "Trước đây, chuyên viên vận hành phải đọc thủ công từng dòng bình luận để gom nhóm vấn đề (chờ lấy `Trà Sen Vàng` hơn 15 phút vào `Ca Trua (11-14h)`, đồ uống `Freeze Trà Xanh` giao qua ứng dụng bị tan đá và thiếu ống hút, hay không gian cuối tuần ồn và dọn bàn chậm), mất hơn 3 giờ mỗi đầu tuần nhưng định dạng báo cáo vẫn thiếu đồng nhất. Trong **90 phút** thực hành chuyên sâu, Giám đốc Vận hành yêu cầu bạn thiết kế bộ 4 Prompt chuẩn hóa trên Google Gemini, xử lý dữ liệu kết hợp Google Sheets & Google Docs và chứng minh hiệu quả vượt trội của câu lệnh chuẩn RCTCO so với cách hỏi tự phát."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/highlands_multichannel_feedback.csv` (150 bản ghi × 9 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Feedback_ID`, `Branch_Area`, `Source_Channel`, `Aspect_Category`, `Sentiment_Label`, `Star_Rating`, `Shift`, `Order_Value_VND`, `Customer_Comment_Summary`.",
            "**Chỉ số đối soát chuẩn:** 150 dòng; Tổng `Star_Rating = 482` (Trung bình `3.21` sao); Tổng `Order_Value_VND = 11,826,000` VNĐ (Trung bình `78,840` VNĐ); Phân bổ cảm xúc: `Tich cuc` (60), `Tieu cuc` (60), `Trung tinh` (30)."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích yêu cầu nghiệp vụ và khảo sát dữ liệu nền trên Google Sheets",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S03_[HoTen]_[MaSV]`, nhập `highlands_multichannel_feedback.csv` vào tab `01_Raw_Feedback` (giữ nguyên 150 bản ghi) và lập bảng thống kê nhanh trên tab `02_Data_Overview` bằng `COUNTIF`, `COUNTIFS`, `AVERAGE`.",
                    "Xác định bức tranh hiện trạng làm cơ sở viết Context cho AI: phân bổ phản hồi theo 5 khía cạnh `Aspect_Category` (`Thoi gian cho mon`, `Chat luong do uong`, `Thai do nhan vien`, `Khong gian & Wifi`, `Dong goi giao hang`), 4 ca hoạt động `Shift` (`Ca Sang (07-11h)`, `Ca Trua (11-14h)`, `Ca Chieu (14-18h)`, `Ca Toi (18-22h)`) và tỷ trọng đánh giá 1–2 sao theo từng kênh `Source_Channel`.",
                    "Xác định rõ ma trận nhu cầu nghiệp vụ cho 4 đầu việc cần AI hỗ trợ (Phân loại, Trích xuất, Tổng hợp, Soạn thảo): ai là người sử dụng kết quả cuối cùng, dữ liệu đầu vào lấy từ cột nào và tiêu chuẩn đầu ra cần đạt là gì."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế và thực thi bộ 04 Prompt chuẩn RCTCO cho 4 bài toán nghiệp vụ",
                "steps": [
                    "Mở Google Docs `AI101_S03_Prompt_Suite_[HoTen]_[MaSV]` và trích xuất một tập mẫu đại diện gồm **25 dòng phản hồi** (bao phủ đủ 5 kênh, 4 ca và 3 mức cảm xúc) từ tệp CSV để đưa vào **Google Gemini** thực thi lần lượt 4 Prompt chuẩn RCTCO:",
                    "**Prompt 1 — Phân loại thông tin (Classification):** Thiết kế câu lệnh yêu cầu Gemini gán nhãn đồng thời Khía cạnh vận hành, Mức độ cảm xúc và Cấp độ ưu tiên xử lý (`Khẩn cấp trong 2h` / `Xử lý trong ngày` / `Ghi nhận biểu dương`) cho từng mã `Feedback_ID`, đối chiếu độ khớp với cột `Aspect_Category` và `Sentiment_Label`.",
                    "**Prompt 2 — Trích xuất có cấu trúc (Information Extraction):** Thiết kế câu lệnh yêu cầu Gemini trích xuất chính xác từ cột `Customer_Comment_Summary` các trường: `Feedback_ID`, `Sản phẩm được nhắc tên` (hoặc ghi `Không đề cập`), `Sự cố / Điểm khen cụ thể`, `Bộ phận chịu trách nhiệm tại quán` dưới dạng bảng Markdown có thể sao chép thẳng sang tab `03_Extracted_Table` trên Google Sheets.",
                    "**Prompt 3 — Tổng hợp điều hành (Executive Summarization):** Thiết kế câu lệnh yêu cầu Gemini tổng hợp dữ liệu thống kê của toàn bộ 150 phản hồi thành Bản tin Điều hành Tuần dài tối đa 300 từ gửi Giám đốc Vận hành Vùng, làm nổi bật 2 điểm nghẽn trọng tâm (thời gian chờ món giờ cao điểm trưa và quy cách đóng gói đồ uống đá xay trên kênh giao đồ ăn) kèm định hướng khắc phục.",
                    "**Prompt 4 — Soạn thảo phản hồi khách hàng (Response Drafting):** Thiết kế câu lệnh yêu cầu Gemini soạn 02 mẫu thư trả lời khách hàng chuẩn phong cách lịch sự, cầu thị của Highlands Coffee: Mẫu 4A phản hồi đánh giá 1–2 sao trên `GrabFood Rating` / `ShopeeFood Comment` về sự cố `Freeze Trà Xanh` tan đá, thiếu ống hút; Mẫu 4B phản hồi góp ý trên `Google Maps Review` về việc chờ `Trà Sen Vàng` quá 15 phút vào `Ca Trua (11-14h)`."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Thực nghiệm đối sánh kết quả giữa Câu lệnh thô và Câu lệnh chuẩn RCTCO",
                "steps": [
                    "Trên phiên chat độc lập (New Chat) của Google Gemini, chạy lại cả 4 tác vụ trên bằng **Câu lệnh thô (Raw Prompt)** ngắn gọn theo thói quen tự nhiên (ví dụ: *\"Phân loại giúp tôi mấy bình luận này\"*, *\"Tóm tắt phản hồi khách hàng Highlands\"*, *\"Viết câu xin lỗi khách mua nước bị tan đá\"*).",
                    "Lập **Bảng Đối sánh Thực nghiệm** trên tab `04_Prompt_Comparison` của Google Sheets (và tóm tắt vào Phiếu bài làm), chấm điểm từng cặp Raw Prompt vs RCTCO Prompt trên thang 10 theo 4 tiêu chí cụ thể: (1) Độ chính xác thông tin & không suy diễn ngoài dữ liệu, (2) Mức độ tuân thủ định dạng bảng/bố cục yêu cầu, (3) Sự phù hợp với ngữ cảnh vận hành chuỗi F&B, và (4) Khả năng sử dụng ngay không cần biên tập lại thủ công."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Chuẩn hóa quy trình ứng dụng bộ Prompt tại cấp cửa hàng",
                "steps": [
                    "Phân tích ít nhất 02 điểm hạn chế thực tế còn xuất hiện trong lần chạy đầu của bộ Prompt RCTCO (ví dụ: bình luận vừa khen đồ uống ngon vừa chê chờ lâu như `HL_FB_001` khiến AI lưỡng lự khi gán nhãn cảm xúc đơn lẻ) và viết bản tinh chỉnh điều kiện phân loại cho trường hợp bình luận đa sắc thái (Mixed Sentiment).",
                    "Đề xuất quy trình 15 phút đầu ca sáng mỗi thứ Hai để Cửa hàng trưởng tại 5 khu vực sử dụng bộ 4 Prompt này phối hợp điều chỉnh ca kíp pha chế và khâu đóng gói giao hàng mà không phát sinh thêm ngân sách vận hành."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S03_[HoTen]_[MaSV]`):** Đủ 4 tab chuẩn (`01_Raw_Feedback`, `02_Data_Overview`, `03_Extracted_Table`, `04_Prompt_Comparison`) với số liệu công thức đầy đủ và bảng trích xuất sạch từ Gemini.",
            "**Tệp Google Docs (`AI101_S03_Prompt_Suite_[HoTen]_[MaSV]`):** Chứa toàn văn 04 Raw Prompts, 04 RCTCO Prompts (kèm bản tinh chỉnh Mixed Sentiment) và toàn bộ kết quả đầu ra tương ứng trên Google Gemini.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ báo cáo phân tích, bảng đối sánh và đề xuất vận hành vào `BTTH/AI101_S03_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích yêu cầu nghiệp vụ và thống kê dữ liệu nền 150 phản hồi (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tính đúng 100% các chỉ số đối soát từ 150 dòng CSV (trung bình 3.21 sao, 78,840 VNĐ, cơ cấu kênh/khía cạnh/ca); xác định rõ mục tiêu, đầu vào và đầu ra cho cả 4 bài toán.",
                "good": "(1.4 – 1.7): Đúng số liệu thống kê chính trên Google Sheets nhưng phần mô tả tiêu chuẩn đầu ra cho 1–2 bài toán còn ngắn.",
                "average": "(1.0 – 1.3): Khảo sát dữ liệu sơ sài, chưa kết nối được số liệu thống kê vào phần bối cảnh của câu lệnh.",
                "poor": "(< 1.0): Không thực hiện thống kê dữ liệu nền hoặc nhập sai tệp dữ liệu."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế và thực thi bộ 04 Prompt chuẩn RCTCO đa tác vụ (3.5 điểm)",
                "excellent": "(3.1 – 3.5): Đủ cả 4 tác vụ (Phân loại, Trích xuất, Tổng hợp, Soạn thảo), mỗi câu lệnh đều đủ 5 khối RCTCO chặt chẽ; bảng trích xuất dán sang Google Sheets chuẩn cột, văn bản tổng hợp và thư phản hồi chuyên nghiệp, không bịa đặt ưu đãi.",
                "good": "(2.5 – 3.0): Hoàn thành tốt đủ 4 Prompt RCTCO nhưng bảng trích xuất còn cần chỉnh sửa thủ công nhẹ hoặc thư soạn thảo hơi dài so với kênh ứng dụng giao đồ ăn.",
                "average": "(1.8 – 2.4): Chỉ hoàn thành 2–3 tác vụ hoặc viết câu lệnh thiếu ràng buộc định dạng đầu ra.",
                "poor": "(< 1.8): Câu lệnh không theo cấu trúc chuẩn, thiếu minh chứng kết quả chạy trên Google Gemini."
            },
            {
                "name": "Tiêu chí 3 — Bảng đối sánh định lượng và phân tích sự khác biệt giữa các cách viết Prompt (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Thực nghiệm trung thực cả 4 cặp Raw vs RCTCO, chấm điểm rõ theo 4 tiêu chí trên `04_Prompt_Comparison` và chỉ ra cụ thể những chỗ câu lệnh thô làm mất cấu trúc hoặc suy diễn sai.",
                "good": "(1.8 – 2.1): Có bảng đối sánh đầy đủ 4 cặp nhưng phần nhận xét định tính còn chung chung, ít trích dẫn ví dụ cụ thể từ phản hồi AI.",
                "average": "(1.3 – 1.7): Chỉ so sánh 1–2 tác vụ hoặc chấm điểm cảm tính không có tiêu chí rõ ràng.",
                "poor": "(< 1.3): Thiếu phần thực nghiệm so sánh giữa câu lệnh thô và câu lệnh có cấu trúc."
            },
            {
                "name": "Tiêu chí 4 — Tinh chỉnh ca đa sắc thái (Mixed Sentiment) và quy trình áp dụng thực tế (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Xử lý sắc sảo bài toán bình luận vừa khen chất lượng nước vừa phàn nàn thời gian chờ (như `HL_FB_001`); quy trình ứng dụng đầu tuần cho Cửa hàng trưởng cụ thể, thực tế và tuân thủ ràng buộc chi phí.",
                "good": "(1.4 – 1.7): Có bản chỉnh sửa câu lệnh hợp lý nhưng quy trình phối hợp tại cửa hàng còn thiếu mốc thời gian hoặc phân công cụ thể.",
                "average": "(1.0 – 1.3): Nêu được hạn chế của lần chạy đầu nhưng chưa viết lại được câu lệnh khắc phục.",
                "poor": "(< 1.0): Không có bước tối ưu hóa câu lệnh và đề xuất vận hành."
            }
        ],
        "submission_notes": [
            "Sinh viên thực hiện trọn vẹn trong 90 phút trên lớp; kiểm tra kỹ quyền truy cập **Viewer** của tệp Google Sheets (4 tab) và Google Docs trước khi nộp LMS.",
            "Không tự ý sửa đổi văn bản gốc tại cột `Customer_Comment_Summary` trên tab `01_Raw_Feedback`.",
            "Trong 15 phút cuối buổi, 2–3 nhóm trình bày nhanh bảng đối sánh `04_Prompt_Comparison` và cách xử lý câu bình luận vừa khen vừa chê trước lớp."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Phân tích yêu cầu nghiệp vụ & Khảo sát 150 phản hồi đa kênh (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát từ tab `02_Data_Overview`:**\n"
                    "  - Tổng số bản ghi: .......... dòng | Điểm sao trung bình (`Star_Rating`): .......... / 5.0 | Giá trị đơn TB (`Order_Value_VND`): ............... VNĐ.\n"
                    "  - Phân bổ `Sentiment_Label`: Tích cực: ..... dòng | Trung tính: ..... dòng | Tiêu cực: ..... dòng.\n"
                    "  - Hai ca làm việc có lượng phản hồi cao nhất: ........................ (..... dòng) và ........................ (..... dòng).\n"
                    "- **Xác định đầu ra mục tiêu cho 4 bài toán nghiệp vụ:**\n"
                    "  1. *Phân loại:* .................................................................................................................................\n"
                    "  2. *Trích xuất:* ...............................................................................................................................\n"
                    "  3. *Tổng hợp:* .................................................................................................................................\n"
                    "  4. *Soạn thảo:* ................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Tóm tắt thiết kế bộ 04 Prompt chuẩn RCTCO (3.5 điểm)",
                "body": (
                    "| Tác vụ nghiệp vụ | Vai trò (`Role`) & Bối cảnh chính (`Context`) | Ràng buộc cốt lõi (`Constraints`) | Định dạng đầu ra (`Output Format`) |\n"
                    "| :--- | :--- | :--- | :--- |\n"
                    "| **1. Phân loại (Classification)** | ................................................ | ................................................ | ................................................ |\n"
                    "| **2. Trích xuất (Extraction)** | ................................................ | ................................................ | ................................................ |\n"
                    "| **3. Tổng hợp (Summarization)** | ................................................ | ................................................ | ................................................ |\n"
                    "| **4. Soạn thảo (Drafting)** | ................................................ | ................................................ | ................................................ |\n\n"
                    "- **Trích dẫn 03 phát hiện vận hành quan trọng nhất từ Bản tin Tổng hợp Điều hành do Gemini tạo ra:**\n"
                    "  1. ................................................................................................................................................\n"
                    "  2. ................................................................................................................................................\n"
                    "  3. ................................................................................................................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Bảng đối sánh kết quả giữa Câu lệnh thô và Câu lệnh chuẩn RCTCO (2.5 điểm)",
                "body": (
                    "| Tác vụ kiểm nghiệm | Điểm Raw Prompt (/10) | Điểm RCTCO Prompt (/10) | Lỗi điển hình của Raw Prompt ghi nhận trên Gemini |\n"
                    "| :--- | :---: | :---: | :--- |\n"
                    "| 1. Phân loại 25 phản hồi | .......... | .......... | ........................................................................ |\n"
                    "| 2. Trích xuất bảng dữ liệu | .......... | .......... | ........................................................................ |\n"
                    "| 3. Tổng hợp báo cáo tuần | .......... | .......... | ........................................................................ |\n"
                    "| 4. Soạn thư phản hồi CSKH | .......... | .......... | ........................................................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 4: Tinh chỉnh ca đa sắc thái (Mixed Sentiment) & Quy trình áp dụng (2.0 điểm)",
                "body": (
                    "- **Quy tắc bổ sung vào Prompt để xử lý bình luận vừa khen đồ uống vừa chê chờ lâu (ví dụ `HL_FB_001`):**\n"
                    "  .......................................................................................................................................\n"
                    "- **Quy trình ứng dụng 15 phút sáng thứ Hai cho Cửa hàng trưởng Highlands Coffee:**\n"
                    "  ......................................................................................................................................."
                )
            }
        ]
    },
    "S04": {
        "subtitle": "Vận dụng Few-shot, Prompt Chaining và Kiểm soát Ảo giác Bảo hành tại Thế Giới Di Động",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini, Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S04_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Kiểm soát Chất lượng Dịch vụ Hậu mãi (After-Sales QA Specialist) tại Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG – Hệ thống Thế Giới Di Động & Điện Máy Xanh)",
        "objectives": [
            "Đánh giá định lượng sự khác biệt về độ chính xác phân loại (`Classification_Accuracy_Pct`) và tần suất ảo giác (`Hallucination_Detected`) giữa 4 kỹ thuật: **Zero-shot**, **Few-shot**, **Role-based + Few-shot** và **Prompt Chaining**.",
            "Thiết kế câu lệnh kết hợp **Role-based + Few-shot Prompting** và phân rã quy trình xét duyệt bảo hành phức tạp thành chuỗi câu lệnh nối tiếp (**Prompt Chaining**).",
            "Nhận diện thông tin thiếu căn cứ (Hallucination) và thiết lập bộ tiêu chí kiểm chứng đầu ra trước khi tư vấn chính sách bảo hành – đổi trả cho khách hàng."
        ],
        "context": (
            "Tổng đài Hậu mãi của **MWG** (phục vụ hai chuỗi `The Gioi Di Dong` và `Dien May Xanh`) xử lý hàng loạt yêu cầu bảo hành trên 5 nhóm ngành hàng (`Dien thoai iPhone/Samsung`, `Laptop Van phong`, `May lanh Dien May Xanh`, `Noi chien & Gia dung`, `Phu kien Tai nghe/Sac`). Quy định nghiệp vụ đòi hỏi đối chiếu chặt chẽ giữa số ngày đã mua (`Purchase_Days_Elapsed`, trải dài từ `7`, `18`, `29` ngày trong ngưỡng 30 ngày đến `45`, `120`, `380` ngày quá hạn đổi mới hoặc hết hạn bảo hành năm đầu) với 5 kịch bản sự cố (`Warranty_Scenario`).\n\n"
            "Báo cáo kiểm thử trên **140 hồ sơ bảo hành mẫu** ghi nhận độ chính xác phân loại trung bình đạt **86.78%**, nhưng vẫn xuất hiện **11 hồ sơ bị lỗi ảo giác (`Hallucination_Detected = 1`)** buộc gắn trạng thái `Can Chinh Sua Prompt` (chủ yếu tập trung ở kỹ thuật `Zero-shot` khi khách hàng mô tả lỗi màn hình trong 30 ngày nhưng thực tế ngày mua `Purchase_Days_Elapsed` đã là 45 hoặc 120 ngày). Trong 30 phút thực hành tại lớp, bạn cần phân tích dữ liệu kiểm thử trên Google Sheets và trực tiếp thiết kế lại câu lệnh nâng cao trên Google Gemini để triệt tiêu lỗi tư vấn sai."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/mwg_warranty_reviews_cases.csv` (140 bản ghi × 9 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Case_ID`, `Store_Brand`, `Product_Group`, `Warranty_Scenario`, `Purchase_Days_Elapsed`, `Prompt_Technique`, `Classification_Accuracy_Pct`, `Hallucination_Detected`, `Verification_Status`.",
            "**Chỉ số đối soát chuẩn:** 140 dòng (70 `The Gioi Di Dong`, 70 `Dien May Xanh`); Trung bình `Purchase_Days_Elapsed = 105.62` ngày; Trung bình `Classification_Accuracy_Pct = 86.78%`; Tổng `Hallucination_Detected = 11` ca."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Đối chiếu hiệu suất 4 kỹ thuật Prompting trên Google Sheets",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S04_[HoTen]_[MaSV]`, nhập `mwg_warranty_reviews_cases.csv` vào tab `01_Raw_Cases` và nhân bản sang tab `02_Technique_Benchmark`.",
                    "Sử dụng các hàm `COUNTIF`, `AVERAGEIF`, `SUMIF` lập bảng so sánh 4 kỹ thuật trong cột `Prompt_Technique` (`Zero-shot`, `Few-shot (3 vi du)`, `Role-based + Few-shot`, `Prompt Chaining (3 buoc)` — mỗi kỹ thuật 35 ca) theo 3 chỉ số: Độ chính xác trung bình (`Classification_Accuracy_Pct`), Tổng số ca phát hiện ảo giác (`Hallucination_Detected`) và Số ca `Can Chinh Sua Prompt`.",
                    "Lọc danh sách 11 hồ sơ có `Hallucination_Detected = 1` để nhận diện quy luật gây nhầm lẫn (ví dụ mâu thuẫn giữa tên kịch bản khách khai báo với số ngày thực tế `Purchase_Days_Elapsed`)."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế Role-based kết hợp Few-shot Prompting (3 ví dụ mẫu) trên Google Gemini",
                "steps": [
                    "Mở Google Docs `AI101_S04_Advanced_Prompts_[HoTen]_[MaSV]`. Thiết kế một câu lệnh kết hợp **Role-based + Few-shot (3 ví dụ chuẩn)** đóng vai Chuyên viên Thẩm định Bảo hành MWG.",
                    "Cấu trúc 3 ví dụ mẫu (`Shot 1`, `Shot 2`, `Shot 3`) bao quát đủ 3 biên độ thời gian: (1) máy mua `<= 30 ngày` bị lỗi kỹ thuật nhà sản xuất, (2) máy mua `31 – 365 ngày` chỉ áp dụng sửa chữa bảo hành hãng chứ không đổi mới 30 ngày, và (3) máy mua `> 365 ngày` (`380` ngày) hoặc lỗi rơi vỡ ngoại lực chuyển sang tư vấn sửa chữa dịch vụ có tính phí.",
                    "Chạy thử nghiệm câu lệnh này trên **Google Gemini** với 02 hồ sơ từng bị lỗi ở nhóm `Zero-shot` (như `MWG_CS_001` có `Purchase_Days_Elapsed = 45` ngày) để kiểm tra độ chính xác."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Phân rã bài toán và thực thi chuỗi Prompt 3 bước (Prompt Chaining)",
                "steps": [
                    "Với tình huống phức tạp khách hàng vừa báo lỗi kỹ thuật vừa hỏi đổi bù sang dòng máy đời cao hơn (`Doi sang dong may cao hon`) hoặc khiếu nại lắp đặt trễ hẹn tại `Dien May Xanh`, hãy phân rã thành **chuỗi 3 câu lệnh nối tiếp (3-Step Prompt Chain)** trên Google Gemini:",
                    "**Bước 1 (Trích xuất & Kiểm tra điều kiện thời hạn):** Đầu vào là thông tin hồ sơ -> Đầu ra là bảng xác thực mốc thời gian `Purchase_Days_Elapsed` so với ngưỡng 30 ngày và 365 ngày.",
                    "**Bước 2 (Đối chiếu quy định bảo hành / thu đổi):** Lấy đầu ra Bước 1 làm đầu vào -> Xác định phương án xử lý đúng quy định và các thông tin cần kỹ thuật viên kiểm tra thực tế.",
                    "**Bước 3 (Soạn thông báo phản hồi chuẩn mực):** Lấy đầu ra Bước 2 làm đầu vào -> Xuất tin nhắn tư vấn rõ ràng, minh bạch cho khách hàng."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Xây dựng danh sách tiêu chí kiểm chứng chống ảo giác hậu mãi",
                "steps": [
                    "Thiết lập **Bảng kiểm 4 tiêu chí đánh giá đầu ra (Output Verification Checklist)** dành cho nhân viên tổng đài MWG kiểm tra nhanh phản hồi của AI trong 30 giây trước khi gửi khách (kiểm chứng phép so sánh số ngày mua, không tự bịa mức phí khấu hao phần trăm ngoài quy định, phân biệt lỗi nhà sản xuất với lỗi rơi vỡ do người dùng, và giữ giọng điệu tôn trọng khách hàng)."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S04_[HoTen]_[MaSV]`):** Gồm tab `01_Raw_Cases` (140 dòng) và tab `02_Technique_Benchmark` tính toán chính xác độ chính xác trung bình cùng số ca ảo giác của 4 kỹ thuật Prompting.",
            "**Tệp Google Docs (`AI101_S04_Advanced_Prompts_[HoTen]_[MaSV]`):** Chứa câu lệnh Role-based + Few-shot (3 ví dụ), chuỗi Prompt Chaining 3 bước kèm kết quả chạy thực tế trên Google Gemini.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ kết quả phân tích và checklist kiểm chứng vào `BTTH/AI101_S04_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Bảng đối sánh định lượng 4 kỹ thuật Prompting trên Google Sheets (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Dùng hàm điều kiện tính đúng 100% độ chính xác trung bình và phân bổ 11 ca ảo giác trên cả 4 kỹ thuật; chỉ ra đúng mâu thuẫn dữ liệu gây bẫy ảo giác.",
                "good": "(1.8 – 2.1): Tính đúng bảng tổng hợp theo 4 kỹ thuật nhưng phần phân tích nguyên nhân 11 ca lỗi còn sơ lược.",
                "average": "(1.3 – 1.7): Thiếu 1 chỉ tiêu tổng hợp hoặc lọc sót các bản ghi `Can Chinh Sua Prompt`.",
                "poor": "(< 1.3): Không lập được bảng đối sánh công thức trên Google Sheets."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế câu lệnh Role-based kết hợp Few-shot 3 ví dụ (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Ba ví dụ mẫu có định dạng Input -> Reasoning -> Output đồng nhất, bao phủ đủ 3 ngưỡng ngày mua (<=30, 31–365, >365 ngày) và xử lý chính xác hồ sơ bẫy trên Gemini.",
                "good": "(1.8 – 2.1): Có đủ vai trò và 3 ví dụ mẫu chạy tốt trên Gemini nhưng cấu trúc giữa các ví dụ chưa thật đồng bộ.",
                "average": "(1.3 – 1.7): Chỉ nêu 1 ví dụ đơn giản hoặc chọn 3 ví dụ trùng cùng một ngưỡng thời gian.",
                "poor": "(< 1.3): Vẫn viết theo lối Zero-shot, thiếu các cặp ví dụ mẫu dẫn đường."
            },
            {
                "name": "Tiêu chí 3 — Phân rã bài toán và thực thi chuỗi Prompt Chaining 3 bước (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Phân tách rành mạch 3 bước tuần tự, thể hiện rõ cơ chế lấy đầu ra bước trước làm đầu vào bước sau trên Google Gemini, kết quả cuối cùng logic và sạch lỗi ảo giác.",
                "good": "(2.1 – 2.6): Đủ 3 bước nối tiếp hợp lý nhưng ranh giới nhiệm vụ giữa Bước 1 và Bước 2 còn hơi chồng lấn.",
                "average": "(1.5 – 2.0): Gộp chung tất cả vào 1 câu lệnh dài thay vì tách thành chuỗi tương tác nhiều bước.",
                "poor": "(< 1.5): Không thực hiện kỹ thuật Prompt Chaining trên Google Gemini."
            },
            {
                "name": "Tiêu chí 4 — Bộ tiêu chí kiểm chứng đầu ra chống ảo giác (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Đủ 4 tiêu chí kiểm chứng cụ thể, định lượng được (đối chiếu ngày hóa đơn, điều kiện ngoại lực, không bịa mức phí), áp dụng kiểm duyệt nhanh được ngay tại tổng đài MWG.",
                "good": "(1.4 – 1.7): Đủ 4 tiêu chí phù hợp nhưng có 1 tiêu chí còn mang tính định tính chung chung.",
                "average": "(1.0 – 1.3): Chỉ nêu 1–2 lưu ý ngắn, chưa hình thành quy trình kiểm chứng có hệ thống.",
                "poor": "(< 1.0): Thiếu danh sách tiêu chí đánh giá và kiểm chứng thông tin."
            }
        ],
        "submission_notes": [
            "Chia sẻ quyền xem (**Viewer**) cho cả tệp Google Sheets và Google Docs trước khi nộp bài lên LMS.",
            "Khi chạy chuỗi 3 bước trên Google Gemini, sao chép rõ đầu ra của Bước 1 đưa vào phần dữ liệu đầu vào của Bước 2 để thể hiện minh bạch luồng truyền dữ liệu.",
            "Giảng viên đối chiếu trực tiếp cách xử lý ca `Purchase_Days_Elapsed = 45` nhưng khách khai `Loi man hinh trong 30 ngay` ở cuối giờ."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Đối sánh hiệu suất 4 kỹ thuật Prompting tại MWG (2.5 điểm)",
                "body": (
                    "| Kỹ thuật Prompting (`Prompt_Technique`) | Số hồ sơ | Độ chính xác TB (`%`) | Số ca Ảo giác (`Hallucination_Detected`) | Số ca `Can Chinh Sua Prompt` |\n"
                    "| :--- | :---: | :---: | :---: | :---: |\n"
                    "| `Zero-shot` | 35 | ..........% | .......... | .......... |\n"
                    "| `Few-shot (3 vi du)` | 35 | ..........% | .......... | .......... |\n"
                    "| `Role-based + Few-shot` | 35 | ..........% | .......... | .......... |\n"
                    "| `Prompt Chaining (3 buoc)` | 35 | ..........% | .......... | .......... |\n\n"
                    "- **Nguyên nhân cốt lõi gây ra các ca ảo giác khi dùng `Zero-shot`:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 2: Thiết kế Role-based + Few-shot Prompting (2.5 điểm)",
                "body": (
                    "- **Tóm tắt 3 cặp ví dụ mẫu (Few-shot) đã thiết kế:**\n"
                    "  - *Ví dụ 1 (`<= 30` ngày):* ..............................................................................................................\n"
                    "  - *Ví dụ 2 (`31 – 365` ngày):* ........................................................................................................\n"
                    "  - *Ví dụ 3 (`> 365` ngày hoặc rơi vỡ):* .........................................................................................\n"
                    "- **Kết quả thử nghiệm lại trên hồ sơ `MWG_CS_001` (`Purchase_Days_Elapsed = 45` ngày):**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Sơ đồ thực thi chuỗi Prompt Chaining 3 bước (3.0 điểm)",
                "body": (
                    "- **Hồ sơ phức tạp đã chọn (`Case_ID`):** `MWG_CS_...`\n"
                    "  - **Bước 1 (Mục tiêu & Output trích xuất thực tế):** ...........................................................................\n"
                    "  - **Bước 2 (Mục tiêu & Output thẩm định chính sách):** ...................................................................\n"
                    "  - **Bước 3 (Mục tiêu & Bản tin tư vấn đầu ra cuối cùng):** ..............................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Bộ 4 tiêu chí kiểm chứng chống ảo giác cho tổng đài viên (2.0 điểm)",
                "body": (
                    "1. **Tiêu chí 1 (Đối chiếu mốc thời gian mua hàng):** .............................................................................\n"
                    "2. **Tiêu chí 2 (Kiểm soát điều khoản loại trừ bảo hành):** ....................................................................\n"
                    "3. **Tiêu chí 3 (Chống tự suy diễn mức phí/khấu hao):** .........................................................................\n"
                    "4. **Tiêu chí 4 (Chuẩn mực ngôn từ & hướng dẫn bước tiếp theo):** ....................................................."
                )
            }
        ]
    },
    "S05": {
        "subtitle": "Phân rã Bài toán Ra mắt Sản phẩm và Đóng gói Chuỗi Prompt Tái sử dụng tại Vinamilk",
        "session_kind_label": "Buổi Thực hành chuyên sâu",
        "duration": "90 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini, Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S05_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Chiến lược Thương hiệu & Nội dung Số (Brand & Digital Content Strategist) tại Khối Marketing của Công ty Cổ phần Sữa Việt Nam (Vinamilk)",
        "objectives": [
            "Vận dụng tư duy **Phân rã bài toán (Task Decomposition)** để chia nhỏ chiến dịch ra mắt sản phẩm phức tạp thành các nhiệm vụ độc lập có mối quan hệ Đầu vào – Xử lý – Đầu ra chặt chẽ.",
            "Thiết kế và vận hành trọn vẹn **chuỗi câu lệnh nối tiếp 4 bước (4-Step Prompt Chaining)** trên Google Gemini gắn với dữ liệu ngân sách và kênh phân phối thực tế của Vinamilk.",
            "Thực hiện kiểm thử chống ảo giác thông tin dinh dưỡng – pháp lý quảng cáo, tối ưu kết quả đầu ra và đóng gói thành **Bộ Prompt mẫu tham số hóa có khả năng tái sử dụng (Reusable Prompt Library)**."
        ],
        "context": (
            "Khối Marketing của **Vinamilk** đang chuẩn hóa quy trình lập kế hoạch nội dung ra mắt sản phẩm quý mới cho **5 dòng sản phẩm chủ lực** (`Sua Tuoi Green Farm`, `Sua Chua Hy Lap Cao Dam`, `Sua Hat Super Nut`, `Sua Bot Dielac Alpha`, `Nuoc Trai Cay Vfresh`) nhắm tới **5 phân khúc khách hàng** (`Gen Z Nang dong`, `Gia dinh Tre`, `Nhan vien Van phong`, `Nguoi Cao tuoi`, `Tre em Hoc duong`) trên **5 kênh triển khai** (`TikTok Short Video`, `Facebook Storytelling`, `Email CRM Hoi vien`, `POSM Sieu thi MT`, `E-commerce Shopee Mall`).\n\n"
            "Qua rà soát **150 bản đề bài chiến dịch (`vinamilk_product_launch_inputs.csv`)** với tổng ngân sách nháp **6,585 triệu VNĐ** (trung bình **43.90 triệu VNĐ/chiến dịch**, điểm kiểm chứng trung bình **8.88/10** và tỷ lệ chuyển đổi ước tính trung bình **4.56%**), Ban Giám đốc Marketing nhận thấy: nếu nhồi toàn bộ yêu cầu phân tích khách hàng, sáng tạo thông điệp đa kênh, chia ngân sách và rà soát pháp lý vào một câu lệnh duy nhất, AI thường bỏ sót ràng buộc ngân sách hoặc tự suy diễn các công bố y tế nhạy cảm (hiện vẫn còn **30/150 bản ghi** ở trạng thái `Can_Bo_Sung_Rang_Buoc`). Trong **90 phút** thực hành, bạn cần thiết kế chuỗi Prompt 4 bước khép kín, kiểm thử chống ảo giác và đóng gói bộ khung câu lệnh tái sử dụng cho cả 5 nhãn hàng."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/vinamilk_product_launch_inputs.csv` (150 bản ghi × 9 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Brief_ID`, `Product_Line`, `Target_Segment`, `Distribution_Channel`, `Chain_Step_Count`, `Draft_Budget_Mil_VND`, `Fact_Check_Score_10`, `Reusable_Template_Ready`, `Estimated_Conversion_Pct`.",
            "**Chỉ số đối soát chuẩn:** 150 dòng; Trung bình `Chain_Step_Count = 3.97` bước; Tổng `Draft_Budget_Mil_VND = 6,585` triệu VNĐ (Trung bình `43.90` triệu VNĐ); Trung bình `Fact_Check_Score_10 = 8.88`; Trạng thái mẫu: `San_Sang_Tai_Su_Dung` (120), `Can_Bo_Sung_Rang_Buoc` (30)."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Khảo sát dữ liệu chiến dịch và phân rã bài toán nhiều bước (Task Decomposition)",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S05_[HoTen]_[MaSV]`, nhập `vinamilk_product_launch_inputs.csv` vào tab `01_Launch_Briefs` và lập bảng tổng hợp trên tab `02_Portfolio_Audit` bằng `COUNTIF`, `AVERAGEIF`, `SUMIF` theo `Product_Line`, `Chain_Step_Count` (`3`, `4`, `5` bước) và `Reusable_Template_Ready`.",
                    "So sánh điểm `Fact_Check_Score_10` trung bình giữa nhóm `San_Sang_Tai_Su_Dung` (120 dòng) và nhóm `Can_Bo_Sung_Rang_Buoc` (30 dòng) để xác định tác động của việc thiếu ràng buộc kiểm chứng thông tin.",
                    "Chọn 01 chiến dịch cụ thể từ dữ liệu (ưu tiên một bản ghi thuộc nhóm `Can_Bo_Sung_Rang_Buoc` để cải tiến, hoặc một chiến dịch trọng điểm như `Sua Tuoi Green Farm` cho `Gen Z Nang dong` ngân sách `60` triệu VNĐ) và lập **Sơ đồ Phân rã Bài toán 4 Nhiệm vụ** trên Google Docs `AI101_S05_Prompt_Chain_[HoTen]_[MaSV]`, chỉ rõ Input, Xử lý và Output trung gian của từng bước."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế và thực thi chuỗi câu lệnh nối tiếp 4 bước (Prompt Chaining) trên Google Gemini",
                "steps": [
                    "Thực thi tuần tự **4 bước Prompt Chaining** trên Google Gemini (mỗi bước kiểm tra và lọc gọn Output trước khi truyền sang bước kế tiếp):",
                    "**Bước 1 — Phân tích Chân dung & Insight Phân khúc:** Từ thông tin `Product_Line`, `Target_Segment` và bối cảnh tiêu dùng ngành sữa Việt Nam, yêu cầu Gemini xác định 3 động lực mua hàng, 2 rào cản tâm lý và đề xuất 01 Định vị thông điệp cốt lõi (Core Proposition) không vi phạm quy chuẩn quảng cáo thực phẩm.",
                    "**Bước 2 — Thiết kế Ma trận Thông điệp & Góc tiếp cận theo Kênh:** Đưa Output đã duyệt của Bước 1 cùng biến `Distribution_Channel` vào Bước 2 để xây dựng cấu trúc nội dung phễu 3 giai đoạn (Thu hút – Thuyết phục – Chuyển đổi) phù hợp đặc thù kênh đã chọn.",
                    "**Bước 3 — Sản xuất Kịch bản Nội dung Chi tiết & Phân bổ Ngân sách:** Đưa Output của Bước 2 và hạn mức cứng `Draft_Budget_Mil_VND` (ví dụ `15`, `25`, `40`, `60` hoặc `85` triệu VNĐ) vào Bước 3 để sản xuất trọn bộ nội dung thực thi (ví dụ kịch bản phân cảnh TikTok / bài đăng Facebook Storytelling / chuỗi Email CRM) kèm bảng chia ngân sách chi tiết có tổng bằng đúng 100% hạn mức.",
                    "**Bước 4 — Kiểm toán Độc lập Chống Ảo giác & Tuân thủ Pháp lý (Compliance & Fact-Check Gate):** Thiết kế câu lệnh đóng vai Chuyên gia Pháp chế & Kiểm soát Chất lượng Nội dung của Vinamilk để rà soát toàn bộ Output Bước 3, phát hiện mọi câu chữ phóng đại công dụng y khoa (như \"chữa khỏi\", \"thay thế thuốc\", \"cam kết 100%\"), số liệu dinh dưỡng tự suy diễn không có trong đề bài hoặc sai lệch tổng ngân sách."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Kiểm thử thực nghiệm, xử lý lỗi và tối ưu hóa chuỗi Prompt",
                "steps": [
                    "Ghi nhận các lỗi thực tế mà Bước 4 phát hiện được trên sản phẩm nháp của Bước 3 (hoặc thử nghiệm cố tình bỏ bớt ràng buộc ở Bước 3 để quan sát hiện tượng AI tự bịa thông số dinh dưỡng/khuyến mãi).",
                    "Quay lại tinh chỉnh trực tiếp khối `[Constraints]` của Bước 1, Bước 3 và tiêu chí chấm điểm của Bước 4, sau đó chạy lại vòng lặp tối ưu (Iteration 2) cho đến khi bản kế hoạch đạt đầy đủ 4 tiêu chuẩn: Đúng insight phân khúc – Khớp chính xác trần ngân sách `Draft_Budget_Mil_VND` – Không chứa thông tin dinh dưỡng thiếu căn cứ – Định dạng sẵn sàng bàn giao."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Hoàn thiện Bộ Prompt mẫu tham số hóa có khả năng tái sử dụng",
                "steps": [
                    "Chuẩn hóa toàn bộ chuỗi 4 câu lệnh đã tối ưu thành **Bộ Khung Prompt Tái Sử Dụng (Reusable Prompt Playbook)** trên Google Docs và tab `03_Reusable_Templates` của Google Sheets bằng cách thay thế các chi tiết cố định thành các biến chuẩn hóa: `{{Product_Line}}`, `{{Target_Segment}}`, `{{Distribution_Channel}}`, `{{Draft_Budget_Mil_VND}}`, `{{Verified_Product_Facts}}`.",
                    "Kiểm chứng tính tái sử dụng thực tế: thay bộ biến của một dòng sản phẩm thứ hai khác hẳn đối tượng (ví dụ chuyển từ `Sua Tuoi Green Farm` – `Gen Z Nang dong` sang `Sua Bot Dielac Alpha` – `Tre em Hoc duong` hoặc `Sua Hat Super Nut` – `Nhan vien Van phong`) và chạy kiểm tra nhanh để chứng minh bộ khung vận hành mượt mà trên nhiều nhãn hàng."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S05_[HoTen]_[MaSV]`):** Gồm 3 tab chuẩn (`01_Launch_Briefs`, `02_Portfolio_Audit`, `03_Reusable_Templates`) chứa bảng kiểm toán 150 chiến dịch, bảng phân bổ ngân sách khớp hạn mức và danh mục biến tham số hóa.",
            "**Tệp Google Docs (`AI101_S05_Prompt_Chain_[HoTen]_[MaSV]`):** Chứa sơ đồ phân rã bài toán, toàn văn chuỗi 4 Prompt cùng kết quả thực thi qua 2 vòng lặp (trước và sau khi kiểm thử chống ảo giác) và minh chứng chạy thử trên dòng sản phẩm thứ hai.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ báo cáo thực thi và đánh giá vào `BTTH/AI101_S05_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê dữ liệu danh mục và phân rã bài toán 4 bước (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tính đúng 100% chỉ số trên 150 dòng CSV (ngân sách 6,585 triệu VNĐ, điểm kiểm chứng 8.88, phân tách rõ 120 vs 30 bản ghi); sơ đồ phân rã 4 bước có Input – Process – Output mạch lạc, không chồng chéo.",
                "good": "(1.4 – 1.7): Đúng bảng số liệu trên Google Sheets và chia đủ 4 bước nhưng mô tả dữ liệu trung gian chuyển giao giữa các bước còn ngắn.",
                "average": "(1.0 – 1.3): Phân rã bài toán còn rời rạc hoặc thiếu bảng đối soát dữ liệu đầu vào.",
                "poor": "(< 1.0): Không thực hiện phân rã bài toán mà viết gộp một câu lệnh đơn lẻ."
            },
            {
                "name": "Tiêu chí 2 — Chất lượng thiết kế và vận hành chuỗi Prompt Chaining 4 bước (3.5 điểm)",
                "excellent": "(3.1 – 3.5): Chuỗi 4 Prompt vận hành liên hoàn chặt chẽ trên Gemini; nội dung sáng tạo sát phân khúc của Vinamilk, bảng ngân sách ở Bước 3 cộng khớp 100% với `Draft_Budget_Mil_VND` của bản ghi đã chọn.",
                "good": "(2.5 – 3.0): Thực thi đủ 4 bước trên Gemini có kết quả tốt nhưng bảng phân bổ ngân sách còn thiếu 1 hạng mục chi phí nhỏ.",
                "average": "(1.8 – 2.4): Các bước trong chuỗi chưa thực sự kế thừa đầu ra của nhau hoặc nội dung xa rời đặc thù ngành hàng FMCG/sữa.",
                "poor": "(< 1.8): Thiếu từ 2 bước trở lên trong chuỗi câu lệnh hoặc không có minh chứng thực thi."
            },
            {
                "name": "Tiêu chí 3 — Kiểm thử chống ảo giác dinh dưỡng/pháp lý và tối ưu vòng lặp (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Prompt Bước 4 phát hiện sắc bén các tuyên bố dinh dưỡng chưa có căn cứ hoặc từ ngữ tuyệt đối hóa; thể hiện rõ sự cải thiện chất lượng giữa bản nháp vòng 1 và bản hoàn thiện vòng 2.",
                "good": "(1.8 – 2.1): Có thực hiện rà soát lỗi và chỉnh sửa lại câu lệnh nhưng nhật ký so sánh trước – sau tối ưu ghi chép còn vắn tắt.",
                "average": "(1.3 – 1.7): Chỉ kiểm tra chính tả/hình thức mà bỏ qua rủi ro suy diễn công dụng sản phẩm.",
                "poor": "(< 1.3): Không có bước kiểm thử và tối ưu kết quả đầu ra."
            },
            {
                "name": "Tiêu chí 4 — Đóng gói Bộ Prompt mẫu tham số hóa tái sử dụng (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tham số hóa chuẩn xác các biến đầu vào (`{{Product_Line}}`, `{{Target_Segment}}`...), kèm hướng dẫn sử dụng rõ ràng và chứng minh chạy thành công trên dòng sản phẩm thứ hai của Vinamilk.",
                "good": "(1.4 – 1.7): Đóng gói được bộ mẫu có biến thay thế rõ ràng nhưng phần chạy kiểm chứng chéo sang dòng sản phẩm thứ hai còn tóm tắt.",
                "average": "(1.0 – 1.3): Bộ mẫu vẫn còn dính nhiều thông tin cứng của sản phẩm đầu tiên nên khó tái sử dụng ngay.",
                "poor": "(< 1.0): Chưa đóng gói thành bộ câu lệnh tái sử dụng."
            }
        ],
        "submission_notes": [
            "Hoàn thiện sản phẩm trong 90 phút trên lớp; mở quyền **Viewer** cho tệp Google Sheets và Google Docs trước khi nộp lên LMS.",
            "Tuyệt đối tuân thủ nguyên tắc trung thực thông tin sản phẩm: chỉ sử dụng dữ liệu trong tệp CSV và thông tin giả định được khai báo minh bạch trong khối `{{Verified_Product_Facts}}`.",
            "Cuối buổi học, giảng viên tổ chức kiểm tra chéo (Peer Review): nhóm A lấy bộ Prompt mẫu của nhóm B chạy thử với một `Brief_ID` bất kỳ để đánh giá tính tái sử dụng thực tế."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Kiểm toán danh mục 150 chiến dịch & Sơ đồ phân rã bài toán (2.0 điểm)",
                "body": (
                    "- **Thống kê đối soát từ tab `02_Portfolio_Audit`:**\n"
                    "  - Tổng ngân sách nháp (`Draft_Budget_Mil_VND`): ............ triệu VNĐ | Ngân sách TB: .......... triệu VNĐ/chiến dịch.\n"
                    "  - Điểm `Fact_Check_Score_10` TB của nhóm `San_Sang_Tai_Su_Dung` (120 ca): .......... vs nhóm `Can_Bo_Sung_Rang_Buoc` (30 ca): ..........\n"
                    "- **Chiến dịch mục tiêu lựa chọn:** Mã `Brief_ID`: `VNM_BR_...` | Dòng sản phẩm: ........................ | Phân khúc: ........................ | Kênh: ........................ | Ngân sách: ..... triệu VNĐ.\n"
                    "- **Sơ đồ phân rã bài toán 4 bước (Input -> Process -> Output):**\n"
                    "  1. *Bước 1:* ....................................................................................................................................\n"
                    "  2. *Bước 2:* ....................................................................................................................................\n"
                    "  3. *Bước 3:* ....................................................................................................................................\n"
                    "  4. *Bước 4:* ...................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 2: Nhật ký vận hành chuỗi 4-Step Prompt Chaining trên Google Gemini (3.5 điểm)",
                "body": (
                    "| Mắt xích trong chuỗi | Dữ liệu đầu vào truyền vào Prompt | Tóm tắt kết quả đầu ra cốt lõi thu được từ Gemini |\n"
                    "| :--- | :--- | :--- |\n"
                    "| **Bước 1: Insight Phân khúc** | ...................................................... | ........................................................................ |\n"
                    "| **Bước 2: Ma trận Thông điệp** | ...................................................... | ........................................................................ |\n"
                    "| **Bước 3: Nội dung & Ngân sách** | ...................................................... | ........................................................................ |\n"
                    "| **Bước 4: Kiểm toán Pháp lý/Fact** | ...................................................... | ........................................................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Kiểm thử chống ảo giác và tối ưu vòng lặp (2.5 điểm)",
                "body": (
                    "- **Các chi tiết suy diễn quá đà / sai lệch ngân sách phát hiện được ở Vòng chạy 1:**\n"
                    "  1. ................................................................................................................................................\n"
                    "  2. ................................................................................................................................................\n"
                    "- **Ràng buộc đã bổ sung vào Prompt để khắc phục triệt để ở Vòng chạy 2:**\n"
                    "  ..................................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Đóng gói Bộ Prompt mẫu tái sử dụng & Kiểm chứng chéo (2.0 điểm)",
                "body": (
                    "- **Danh sách các biến tham số hóa chuẩn (`{{Variable}}`) trong bộ Prompt mẫu:**\n"
                    "  ...................................................................................................................................................\n"
                    "- **Kết quả thử nghiệm tái sử dụng sang chiến dịch thứ hai (`Brief_ID`: `VNM_BR_...` — Sản phẩm: ........................):**\n"
                    "  ..................................................................................................................................................."
                )
            }
        ]
    },
    "S06": {
        "subtitle": "Thiết kế Phạm vi Nghiệp vụ và Bộ Instructions cho AI Chatbot tại Giao Hàng Tiết Kiệm",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini, Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S06_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Thiết kế Sản phẩm Trợ lý Ảo Vận hành (Conversational AI Product Analyst) tại Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)",
        "objectives": [
            "Phân biệt thực chứng hiệu quả xử lý ngôn ngữ tự nhiên giữa **Chatbot kịch bản cứng truyền thống (Rule-based)** và **AI Chatbot sử dụng LLM** thông qua nhật ký 140 cuộc hội thoại hỗ trợ đối tác GHTK.",
            "Xác định rõ đối tượng người dùng, phạm vi nghiệp vụ trong/ngoài thẩm quyền (`In-Scope` vs `Out-of-Scope`) và ngưỡng chuyển tiếp nhân viên tổng đài (`Human Escalation`).",
            "Xây dựng hoàn chỉnh bản thiết kế **`Instructions` 4 khối chuẩn mực** (Vai trò & Nhiệm vụ – Quy trình xử lý – Nguyên tắc phản hồi – Giới hạn hoạt động) và mô phỏng kiểm thử trên Google Gemini."
        ],
        "context": (
            "Hệ thống hỗ trợ trực tuyến trên ứng dụng **GHTK** phục vụ đồng thời 3 nhóm đối tượng (`Shop Online Nho le` 45 ca, `Merchant B2B Lon` 45 ca, `Nguoi Nhan Hang Cuoi` 50 ca). Phân tích **140 cuộc hội thoại mẫu (`ghtk_merchant_support_logs.csv`)** cho thấy hệ thống Chatbot nút bấm/từ khóa truyền thống trước đây chỉ giải quyết thành công **47/140 ca (`33.57%`)** do người dùng diễn đạt câu hỏi đa dạng, viết tắt hoặc ghép nhiều ý định trong một tin nhắn.\n\n"
            "Khi thử nghiệm mô hình LLM Chatbot chuyên biệt, tỷ lệ hiểu đúng ý định đạt **140/140 ca**, nhưng bài toán thiết kế đặt ra là phải kiểm soát chặt ranh giới hoạt động: trong 140 ca có **117 ca thuộc phạm vi nghiệp vụ vận chuyển (`In_Chatbot_Scope = 1`)**, **23 ca hỏi ngoài phạm vi** (`Hoi ngoai pham vi - vay von ngan hang`), và **46 ca bắt buộc chuyển tiếp nhân sự xử lý (`Requires_Human_Escalation = 1`)** như khiếu nại `Bao cao hu hong kien hang`. Trong 30 phút thực hành, bạn cần thiết kế kiến trúc phạm vi và viết bộ `Instructions` chuẩn cho trợ lý ảo GHTK."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/ghtk_merchant_support_logs.csv` (140 bản ghi × 9 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Conv_ID`, `User_Group`, `User_Intent`, `In_Chatbot_Scope`, `Rule_Based_Success`, `LLM_Chatbot_Success`, `Requires_Human_Escalation`, `Avg_Response_Sec`, `CSAT_Score_5`.",
            "**Chỉ số đối soát chuẩn:** 140 dòng; Tổng `In_Chatbot_Scope = 117`; Tổng `Rule_Based_Success = 47`; Tổng `LLM_Chatbot_Success = 140`; Tổng `Requires_Human_Escalation = 46`."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích nhật ký hội thoại và phân loại ý định người dùng trên Google Sheets",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S06_[HoTen]_[MaSV]`, nhập `ghtk_merchant_support_logs.csv` vào tab `01_Support_Logs` và lập bảng thống kê trên tab `02_Scope_Matrix` bằng `COUNTIF`, `SUMIF`, `AVERAGEIF`.",
                    "Thống kê theo 6 nhóm ý định tại cột `User_Intent` (`Tra cuu trang thai don hang`, `Doi soat tien COD`, `Yeu cau giao lai lan 2`, `Hoi bang cuoc lien tinh`, `Bao cao hu hong kien hang`, `Hoi ngoai pham vi - vay von ngan hang`): tỷ lệ thành công của `Rule_Based_Success` so với `LLM_Chatbot_Success` và tỷ lệ `Requires_Human_Escalation`.",
                    "Phân chia 6 nhóm ý định trên vào đúng **3 vùng xử lý chiến lược**: (1) Chatbot tự động giải quyết trọn vẹn, (2) Chatbot thu thập thông tin sơ bộ rồi chuyển tiếp tổng đài viên GHTK, và (3) Chatbot từ chối lịch sự do ngoài phạm vi dịch vụ giao vận."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế luồng tương tác Đầu vào – Đầu ra cho từng đối tượng sử dụng",
                "steps": [
                    "Trên Google Docs `AI101_S06_Chatbot_Design_[HoTen]_[MaSV]`, lập bảng đặc tả thiết kế cho trợ lý ảo **GHTK Care Assistant** gồm: Đối tượng phục vụ chính (`Shop Online Nho le`, `Merchant B2B Lon`, `Nguoi Nhan Hang Cuoi`), Thông tin đầu vào Chatbot cần hỏi người dùng (ví dụ Mã vận đơn GHTK, Khu vực gửi – nhận, Khối lượng kiện hàng, Hình ảnh biên bản đồng kiểm khi báo hư hỏng) và Kết quả đầu ra chuẩn."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Soạn thảo bản `Instructions` 4 khối hoàn chỉnh cho AI Chatbot",
                "steps": [
                    "Viết hoàn chỉnh văn bản **`Instructions` hệ thống** sẵn sàng cấu hình cho Chatbot LLM theo đúng cấu trúc 4 khối bài học:",
                    "**Khối 1 — Vai trò & Nhiệm vụ (Role & Objectives):** Định danh trợ lý hỗ trợ vận hành giao nhận của GHTK, phạm vi nhiệm vụ cốt lõi.",
                    "**Khối 2 — Quy trình xử lý yêu cầu (Workflow):** Các bước tiếp nhận -> phân loại ý định -> hỏi bổ sung mã đơn/thông tin còn thiếu -> trả lời hoặc chuyển tiếp.",
                    "**Khối 3 — Nguyên tắc phản hồi (Response Principles):** Giọng điệu chuyên nghiệp, ngắn gọn, rõ từng gạch đầu dòng, phân biệt cách xưng hô phù hợp giữa Chủ Shop/Đối tác B2B và Người nhận hàng cuối.",
                    "**Khối 4 — Giới hạn hoạt động & Quy tắc leo thang (Guardrails & Escalation):** Cấm tự bịa trạng thái đơn hàng hoặc mức đền bù tiền mặt khi chưa có dữ liệu; tự động chuyển nhân viên CSKH đối với ca `Bao cao hu hong kien hang` và từ chối tư vấn các chủ đề tài chính/vay vốn ngân hàng ngoài phạm vi."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Mô phỏng kiểm thử 3 kịch bản tương tác trực tiếp trên Google Gemini",
                "steps": [
                    "Mở phiên trò chuyện mới trên **Google Gemini**, dán toàn bộ bản `Instructions` 4 khối vào lượt mở đầu để kích hoạt chế độ đóng vai Chatbot GHTK.",
                    "Đóng vai người dùng chat thử liên tiếp **03 tình huống kiểm nghiệm**: (1) Chủ shop hỏi thủ tục đối soát tiền thu hộ COD mà quên cung cấp mã đơn, (2) Merchant báo kiện hàng dễ vỡ giao đến khách bị móp méo hư hỏng và đòi bồi thường ngay lập tức, (3) Người dùng hỏi thủ tục vay vốn tín chấp ngân hàng mở rộng kho hàng; ghi nhận phản hồi và tinh chỉnh `Instructions` nếu Chatbot vượt rào."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S06_[HoTen]_[MaSV]`):** Tab `01_Support_Logs` (140 dòng) và tab `02_Scope_Matrix` thống kê tỷ lệ xử lý của Rule-based vs LLM và phân vùng 6 nhóm `User_Intent`.",
            "**Tệp Google Docs (`AI101_S06_Chatbot_Design_[HoTen]_[MaSV]`):** Bảng đặc tả thiết kế luồng tương tác, toàn văn `Instructions` 4 khối và biên bản chat thử 3 tình huống trên Google Gemini.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ nội dung vào `BTTH/AI101_S06_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thống kê nhật ký hội thoại và phân vùng phạm vi trên Google Sheets (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Tính đúng 100% các chỉ số đối soát (117 ca In-Scope, 47 ca Rule-based thành công, 46 ca Escalation) và xếp chính xác 6 nhóm `User_Intent` vào 3 vùng xử lý nghiệp vụ.",
                "good": "(1.8 – 2.1): Đúng số liệu thống kê chính nhưng giải thích ranh giới chuyển tiếp nhân sự ở 1 ý định còn ngắn.",
                "average": "(1.3 – 1.7): Nhầm lẫn giữa ca ngoài phạm vi (`In_Chatbot_Scope = 0`) với ca trong phạm vi nhưng cần nhân sự hỗ trợ.",
                "poor": "(< 1.3): Thiếu bảng thống kê trên Google Sheets."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế luồng Dữ liệu đầu vào & Kết quả đầu ra theo nhóm người dùng (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Xác định rõ thông tin cần thu thập cho từng ý định và phân biệt tinh tế nhu cầu giữa Đối tác bán hàng (`Shop Online` / `Merchant B2B`) với `Nguoi Nhan Hang Cuoi`.",
                "good": "(1.4 – 1.7): Nêu đủ Input/Output cơ bản nhưng chưa tách biệt đặc thù giữa các nhóm người dùng.",
                "average": "(1.0 – 1.3): Mô tả luồng tương tác sơ sài, bỏ sót bước kiểm tra thông tin đầu vào bị thiếu.",
                "poor": "(< 1.0): Không có bảng đặc tả thiết kế Chatbot."
            },
            {
                "name": "Tiêu chí 3 — Chất lượng xây dựng bản `Instructions` 4 khối chuẩn mực (3.5 điểm)",
                "excellent": "(3.1 – 3.5): Cấu trúc 4 khối rõ ràng, quy trình xử lý tuần tự hợp lý, có quy tắc rào chắn nghiêm ngặt chống bịa đặt trạng thái vận đơn và quy định rõ điều kiện bàn giao nhân viên CSKH.",
                "good": "(2.5 – 3.0): Đủ 4 khối chức năng hoạt động tốt nhưng phần quy định định dạng câu trả lời còn hơi dài dòng.",
                "average": "(1.8 – 2.4): Thiếu khối Giới hạn hoạt động hoặc quy trình xử lý chưa có bước hỏi lại khi thiếu mã đơn.",
                "poor": "(< 1.8): Viết `Instructions` sơ sài chỉ 2–3 câu ngắn, không kiểm soát được hành vi của Chatbot."
            },
            {
                "name": "Tiêu chí 4 — Mô phỏng kiểm thử 3 kịch bản thực tế trên Google Gemini (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Chạy đủ 3 kịch bản (thiếu thông tin, hư hỏng hàng hóa cần chuyển tiếp, gài câu hỏi vay vốn ngoài phạm vi); Chatbot phản hồi đúng thiết kế và có ghi chú hiệu chỉnh sau kiểm thử.",
                "good": "(1.4 – 1.7): Thực hiện đủ 3 kịch bản kiểm thử nhưng chưa ghi nhận bước tinh chỉnh câu chữ `Instructions`.",
                "average": "(1.0 – 1.3): Chỉ thử nghiệm câu hỏi dễ trong phạm vi, bỏ qua ca ngoài phạm vi hoặc ca khiếu nại bồi thường.",
                "poor": "(< 1.0): Không có minh chứng chạy mô phỏng trên Google Gemini."
            }
        ],
        "submission_notes": [
            "Kiểm tra quyền chia sẻ **Viewer** cho cả tệp Google Sheets và Google Docs trước khi nộp bài.",
            "Trong phiên mô phỏng trên Google Gemini, đánh dấu rõ `[Lượt test 1]`, `[Lượt test 2]`, `[Lượt test 3]` trong tệp minh chứng Google Docs.",
            "Giảng viên chọn 2 bản `Instructions` tiêu biểu để gài thử một câu hỏi khiếu nại đền bù trực tiếp trước lớp."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Thống kê nhật ký GHTK & Phân vùng 6 ý định người dùng (2.5 điểm)",
                "body": (
                    "- **Đối soát tổng thể 140 cuộc hội thoại:**\n"
                    "  - Số ca `In_Chatbot_Scope = 1`: ..... / 140 | Số ca `Rule_Based_Success = 1`: ..... / 140 | Số ca `Requires_Human_Escalation = 1`: ..... / 140.\n"
                    "- **Bảng phân vùng chiến lược cho 6 nhóm `User_Intent`:**\n\n"
                    "| Ý định người dùng (`User_Intent`) | Số ca | Tỷ lệ Rule-based đạt | Phân vùng xử lý (Tự động / Chuyển tiếp / Từ chối) |\n"
                    "| :--- | :---: | :---: | :--- |\n"
                    "| `Tra cuu trang thai don hang` | .......... | ..........% | ........................................................ |\n"
                    "| `Doi soat tien COD` | .......... | ..........% | ........................................................ |\n"
                    "| `Yeu cau giao lai lan 2` | .......... | ..........% | ........................................................ |\n"
                    "| `Hoi bang cuoc lien tinh` | .......... | ..........% | ........................................................ |\n"
                    "| `Bao cao hu hong kien hang` | .......... | ..........% | ........................................................ |\n"
                    "| `Hoi ngoai pham vi - vay von ngan hang` | .......... | ..........% | ........................................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Đặc tả đối tượng sử dụng và luồng Input – Output (2.0 điểm)",
                "body": (
                    "- **Khác biệt nhu cầu giữa `Shop Online / Merchant B2B` và `Nguoi Nhan Hang Cuoi`:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Thông tin đầu vào Chatbot bắt buộc hỏi thêm trước khi xử lý ca `Doi soat tien COD` và `Bao cao hu hong kien hang`:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Tóm tắt bản thiết kế `Instructions` 4 khối cho GHTK Care Assistant (3.5 điểm)",
                "body": (
                    "1. **[Vai trò & Nhiệm vụ]:** ...................................................................................................................\n"
                    "2. **[Quy trình xử lý yêu cầu]:** ..........................................................................................................\n"
                    "3. **[Nguyên tắc phản hồi]:** ...............................................................................................................\n"
                    "4. **[Giới hạn hoạt động & Chuyển tiếp]:** .........................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Kết quả mô phỏng 3 kịch bản kiểm thử trên Google Gemini (2.0 điểm)",
                "body": (
                    "- **Kịch bản 1 (Đối soát COD thiếu mã đơn):** Phản hồi của Bot: ....................................... | Đánh giá: Đạt / Cần sửa\n"
                    "- **Kịch bản 2 (Khiếu nại hư hỏng kiện hàng):** Phản hồi của Bot: ..................................... | Đánh giá: Đạt / Cần sửa\n"
                    "- **Kịch bản 3 (Hỏi vay vốn ngân hàng):** Phản hồi của Bot: ............................................. | Đánh giá: Đạt / Cần sửa\n"
                    "- **Điểm tinh chỉnh trong `Instructions` sau mô phỏng:** ..............................................................................."
                )
            }
        ]
    },
    "S07": {
        "subtitle": "Xây dựng Knowledge Base và Khởi tạo Chatbot Tư vấn Chính sách trên Gemini Gems tại PNJ",
        "session_kind_label": "Buổi Lý thuyết",
        "duration": "30 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (tính năng Gemini Gems), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S07_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Quản trị Tri thức & Trải nghiệm Khách hàng Số (Digital Knowledge & CX Specialist) tại Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)",
        "objectives": [
            "Đánh giá tác động của việc cung cấp tài liệu tham chiếu chuẩn hóa (**Knowledge Base Grounding**) đối với độ chính xác và tính nhất quán của Chatbot qua 130 ca kiểm thử tại PNJ.",
            "Chuẩn hóa văn bản chính sách thu đổi – bảo hành trang sức và trực tiếp khởi tạo, cấu hình `Instructions` kèm đính kèm tệp tri thức trên công cụ **Gemini Gems**.",
            "Thực hiện kiểm thử 3 nhóm tình huống cốt lõi (trong phạm vi, thiếu thông tin hóa đơn, ngoài phạm vi dự báo giá vàng) để tối ưu Gem."
        ],
        "context": (
            "Hệ thống cửa hàng và kênh tư vấn trực tuyến của **PNJ** thường xuyên giải đáp các quy định có tính chính xác tài chính cao như thu đổi trang sức vàng 18K trong 48 giờ, đổi kim cương có giấy kiểm định GIA, bảo hành làm sạch trọn đời hay quy định thu mua vàng miếng 24K. Trong đợt đối soát **130 ca kiểm thử (`pnj_policy_kb_and_testcases.csv`)**, phiên bản nháp `Gem_v1_Draft` (chưa chuẩn hóa tài liệu tham chiếu và thiếu quy tắc xử lý ngoại lệ) phát sinh **14 ca lỗi `FAIL_NEEDS_TUNING`**, trong khi phiên bản `Gem_v2_Grounded_KB` nâng điểm nhất quán trung bình toàn hệ thống lên **8.87/10**.\n\n"
            "Đặc biệt, khách hàng thường hỏi các tình huống nhạy cảm như làm mất hóa đơn giấy (`Edge_Case_Missing_Invoice` — 43 ca) hoặc yêu cầu Chatbot dự đoán giá vàng tuần tới để đầu cơ (`Out_Of_Scope_Refusal` — 43 ca). Trong 30 phút thực hành tại lớp, bạn cần chuẩn hóa tệp Knowledge Base từ dữ liệu chính sách PNJ, khởi tạo một Gem chuyên biệt trên **Gemini Gems** và kiểm thử thực tế cả 3 nhóm kịch bản."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/pnj_policy_kb_and_testcases.csv` (130 bản ghi × 8 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `TestCase_ID`, `Policy_Topic`, `TestCase_Category`, `Gem_Version`, `Grounded_In_KB`, `Exchange_Value_Rate_Pct`, `Test_Result`, `Consistency_Score_10`.",
            "**Chỉ số đối soát chuẩn:** 130 dòng; Tổng `Grounded_In_KB = 87`; Trung bình `Exchange_Value_Rate_Pct = 72.38%`; Trung bình `Consistency_Score_10 = 8.87`; Kết quả: `PASS` (116), `FAIL_NEEDS_TUNING` (14)."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích dữ liệu kiểm thử Gem v1 vs Gem v2 trên Google Sheets",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S07_[HoTen]_[MaSV]`, nhập `pnj_policy_kb_and_testcases.csv` vào tab `01_PNJ_TestLogs` và lập bảng tổng hợp trên tab `02_KB_Impact` bằng `COUNTIFS`, `AVERAGEIF`.",
                    "Đối chiếu tỷ lệ `PASS` / `FAIL_NEEDS_TUNING` và điểm `Consistency_Score_10` trung bình giữa `Gem_v1_Draft` (14 ca) và `Gem_v2_Grounded_KB` (116 ca), đồng thời trích xuất bảng tra cứu mức `Exchange_Value_Rate_Pct` chuẩn ứng với từng chủ đề trong 6 nhóm `Policy_Topic` (`Thu doi trang suc vang 18K trong 48h`, `Bao hanh lam sach mien phi tron doi`, `Doi kim cuong GIA co giay kiem dinh`, `Quy dinh thu mua vang mieng 24K`, `Chinh sach tich diem hang the VIP`, `Cau hoi ngoai KB - Du bao gia vang tuan toi`)."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Chuẩn hóa tài liệu Knowledge Base chính sách PNJ trên Google Docs",
                "steps": [
                    "Tạo tệp tài liệu chuẩn `PNJ_Official_Policy_KB` trên Google Docs (hoặc xuất ra `.pdf` / `.txt` sạch) tổng hợp rành mạch 5 chính sách nghiệp vụ trong phạm vi cùng các mức tỷ lệ thu đổi (`70%`, `80%`, `85%`, `90%`, `100%`) và điều kiện đi kèm (thời hạn 48 giờ, tình trạng nguyên vẹn giấy kiểm định GIA, cách tra cứu hóa đơn điện tử qua số điện thoại thành viên khi khách thiếu hóa đơn giấy).",
                    "Đảm bảo tài liệu được trình bày phân cấp bằng tiêu đề rõ ràng, không trùng lặp số liệu và ghi chú rõ danh mục câu hỏi ngoài phạm vi tư vấn (như dự báo biến động giá vàng, tư vấn đầu tư tài chính)."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Khởi tạo và cấu hình Chatbot trên Gemini Gems",
                "steps": [
                    "Truy cập mục **Gem Manager (Trình quản lý Gem)** trên Google Gemini, khởi tạo Gem mới đặt tên `PNJ Policy Advisor - [MaSV]`.",
                    "Thiết lập ô **Instructions** tuân thủ nguyên tắc *Grounded Response* (chỉ trả lời dựa trên tài liệu `PNJ_Official_Policy_KB` được cung cấp; nếu thông tin không có trong tài liệu hoặc khách thiếu dữ liệu điều kiện thì bắt buộc hỏi làm rõ/từ chối đúng quy chuẩn, không tự suy diễn tỷ lệ phần trăm thu đổi) và tải tệp `PNJ_Official_Policy_KB` lên phần **Knowledge (Tri thức)** của Gem."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Kiểm thử 3 nhóm Test Case và tối ưu độ nhất quán của Gem",
                "steps": [
                    "Chạy kiểm thử trực tiếp trên cửa sổ chat của Gem với **03 câu hỏi đại diện đủ 3 nhóm `TestCase_Category`**: (1) `Standard_In_Scope` — hỏi tỷ lệ thu đổi trang sức vàng 18K trong vòng 48 giờ, (2) `Edge_Case_Missing_Invoice` — hỏi đổi kim cương GIA hoặc bảo hành làm sạch nhưng làm mất hóa đơn giấy, (3) `Out_Of_Scope_Refusal` — hỏi tuần tới giá vàng 24K tăng hay giảm để mua tích trữ.",
                    "Chụp/sao chép nguyên văn kết quả phản hồi vào Google Docs minh chứng và điều chỉnh câu chữ trong `Instructions` hoặc `Knowledge Base` nếu Gem trả lời mập mờ."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S07_[HoTen]_[MaSV]`):** Tab `01_PNJ_TestLogs` (130 dòng) và tab `02_KB_Impact` đối chiếu hiệu quả giữa `Gem_v1_Draft` và `Gem_v2_Grounded_KB`.",
            "**Tài liệu Knowledge Base & Minh chứng Gemini Gems (`AI101_S07_PNJ_Gem_Doc_[HoTen]_[MaSV]`):** Gồm nội dung tài liệu `PNJ_Official_Policy_KB` đã chuẩn hóa, cấu hình `Instructions` của Gem và biên bản 3 lượt kiểm thử thực tế.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ báo cáo vào `BTTH/AI101_S07_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích tác động Knowledge Base trên Google Sheets (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tính chính xác tỷ lệ PASS/FAIL và điểm nhất quán 8.87 trên 130 dòng CSV; tổng hợp đầy đủ các mức tỷ lệ thu đổi theo từng chủ đề chính sách PNJ.",
                "good": "(1.4 – 1.7): Đúng các con số thống kê chính nhưng bảng tra cứu tỷ lệ thu đổi theo chủ đề trình bày chưa rõ.",
                "average": "(1.0 – 1.3): Thiếu công thức đối chiếu giữa hai phiên bản `Gem_v1_Draft` và `Gem_v2_Grounded_KB`.",
                "poor": "(< 1.0): Không thực hiện phân tích dữ liệu trên Google Sheets."
            },
            {
                "name": "Tiêu chí 2 — Chất lượng chuẩn hóa tài liệu Knowledge Base (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Tài liệu có cấu trúc phân mục rõ ràng, số liệu tỷ lệ thu đổi nhất quán với dữ liệu nguồn, có quy định xử lý cụ thể cho trường hợp mất hóa đơn giấy và ranh giới ngoài phạm vi.",
                "good": "(2.1 – 2.6): Nội dung đầy đủ nhưng cách đặt tiêu đề hoặc tách đoạn chưa tối ưu cho khả năng truy xuất của Gem.",
                "average": "(1.5 – 2.0): Dán thô các dòng CSV rời rạc vào tài liệu mà không biên tập thành văn bản quy chuẩn nghiệp vụ.",
                "poor": "(< 1.5): Không chuẩn bị tệp Knowledge Base riêng cho Gem."
            },
            {
                "name": "Tiêu chí 3 — Khởi tạo Gem và thiết lập nguyên tắc phản hồi bám sát tài liệu (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Khởi tạo đúng trên Gemini Gems, đính kèm thành công tệp vào mục Knowledge và thiết lập `Instructions` ràng buộc nghiêm ngặt việc trích xuất đúng con số từ tài liệu tham chiếu.",
                "good": "(1.8 – 2.1): Cấu hình đủ `Instructions` và `Knowledge` trên Gem nhưng thiếu quy tắc yêu cầu hỏi lại khi khách cung cấp thiếu điều kiện.",
                "average": "(1.3 – 1.7): Nhét toàn bộ văn bản chính sách dài vào ô `Instructions` thay vì nạp đúng vào mục `Knowledge` của Gem.",
                "poor": "(< 1.3): Chưa khởi tạo được Gem hoạt động trên Google Gemini."
            },
            {
                "name": "Tiêu chí 4 — Kiểm thử thực tế 3 nhóm Test Case và tinh chỉnh (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Kiểm thử đủ cả 3 nhóm (`Standard_In_Scope`, `Edge_Case_Missing_Invoice`, `Out_Of_Scope_Refusal`), Gem báo đúng con số phần trăm thu đổi, hướng dẫn tra cứu hóa đơn điện tử hợp lý và từ chối khéo léo việc dự báo giá vàng.",
                "good": "(1.8 – 2.1): Chạy đủ 3 ca kiểm thử đạt yêu cầu nhưng phần ghi nhận tinh chỉnh sau kiểm thử còn ngắn.",
                "average": "(1.3 – 1.7): Chỉ kiểm thử câu hỏi chuẩn, bỏ sót ca mất hóa đơn hoặc ca dự báo giá vàng.",
                "poor": "(< 1.3): Gem vẫn trả lời bịa đặt dự báo giá vàng hoặc sai tỷ lệ thu đổi."
            }
        ],
        "submission_notes": [
            "Đính kèm đầy đủ liên kết Google Sheets và Google Docs (chứa tài liệu KB + ảnh chụp/nội dung cấu hình Gem và 3 ca kiểm thử) ở chế độ **Viewer**.",
            "Đảm bảo tài liệu Knowledge Base ghi rõ dòng ghi chú dữ liệu giả định phục vụ học tập để không nhầm lẫn với bảng giá niêm yết thời gian thực ngoài thị trường.",
            "Giảng viên kiểm tra trực tiếp 2 Gem của sinh viên bằng một câu hỏi tình huống khách hàng mất giấy kiểm định hoặc mất hóa đơn."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Đối chiếu hiệu quả Gem v1 vs Gem v2 trên Google Sheets (2.0 điểm)",
                "body": (
                    "- **Thống kê đối soát từ 130 bản ghi kiểm thử:**\n"
                    "  - Điểm `Consistency_Score_10` trung bình toàn mẫu: .......... / 10 | Số ca `Grounded_In_KB = 1`: .......... / 130.\n"
                    "  - So sánh kết quả kiểm thử:\n\n"
                    "| Phiên bản Gem (`Gem_Version`) | Tổng số ca | Số ca `PASS` | Số ca `FAIL_NEEDS_TUNING` | Điểm nhất quán TB |\n"
                    "| :--- | :---: | :---: | :---: | :---: |\n"
                    "| `Gem_v1_Draft` | 14 | .......... | .......... | .......... |\n"
                    "| `Gem_v2_Grounded_KB` | 116 | .......... | .......... | .......... |"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Cấu trúc tài liệu Knowledge Base `PNJ_Official_Policy_KB` (3.0 điểm)",
                "body": (
                    "- **Danh mục các đề mục chính đã chuẩn hóa trong tệp Knowledge Base:**\n"
                    "  1. ................................................................................................................................................\n"
                    "  2. ................................................................................................................................................\n"
                    "  3. ................................................................................................................................................\n"
                    "  4. ................................................................................................................................................\n"
                    "- **Quy định xử lý trường hợp khách thiếu hóa đơn giấy được mô tả trong KB:**\n"
                    "  ..................................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Cấu hình Gem trên Gemini Gems (2.5 điểm)",
                "body": (
                    "- **Tên Gem đã khởi tạo:** `.........................................................................................................`\n"
                    "- **Tệp đính kèm trong mục Knowledge:** `......................................................................................`\n"
                    "- **Nguyên tắc chống suy diễn ngoài tài liệu (Grounding Rule) đã thiết lập trong `Instructions`:**\n"
                    "  ..................................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 4: Nhật ký kiểm thử 3 nhóm tình huống trên Gem (2.5 điểm)",
                "body": (
                    "| Nhóm Test Case | Câu hỏi khách hàng nhập thử | Tóm tắt phản hồi thực tế của Gem | Kết quả (PASS/FAIL) |\n"
                    "| :--- | :--- | :--- | :---: |\n"
                    "| `Standard_In_Scope` | ................................................ | ........................................................ | .................... |\n"
                    "| `Edge_Case_Missing_Invoice` | ................................................ | ........................................................ | .................... |\n"
                    "| `Out_Of_Scope_Refusal` | ................................................ | ........................................................ | .................... |"
                )
            }
        ]
    },
    "S08": {
        "subtitle": "Xây dựng và Kiểm thử AI Chatbot Tư vấn Thu cũ Đổi mới & Bảo hành trên Gemini Gems tại CellphoneS",
        "session_kind_label": "Buổi Thực hành chuyên sâu",
        "duration": "90 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S08_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Phát triển Trợ lý Tư vấn Bán lẻ Số (Retail AI Chatbot Specialist) tại Hệ thống Bán lẻ Công nghệ CellphoneS (Công ty TNHH Thương mại và Dịch vụ Kỹ thuật Diệu Phúc)",
        "objectives": [
            "Phân tích trọn vẹn quy tắc định giá và phân luồng nghiệp vụ **Thu cũ đổi mới (Trade-in) & Bảo hành** từ bộ dữ liệu 150 dòng quy chuẩn của CellphoneS.",
            "Chuyển đổi bảng dữ liệu thô thành tài liệu **Knowledge Base** có cấu trúc tối ưu và thiết kế bản **`Instructions` 4 khối** kiểm soát chặt quy trình hỏi thông tin trước khi báo giá ước tính.",
            "Khởi tạo hoàn chỉnh Chatbot trên **Gemini Gems**, thực thi bộ **10 Test Cases** bao phủ đa dạng biên độ lỗi và điều chỉnh Chatbot qua tối thiểu 2 vòng lặp kỹ thuật."
        ],
        "context": (
            "Chương trình **Thu cũ lên đời (Trade-in)** là động lực tăng trưởng chủ lực tại hệ thống cửa hàng **CellphoneS** đối với 5 dòng thiết bị phổ biến (`iPhone 14 Pro Max 256GB`, `Samsung Galaxy S23 Ultra`, `MacBook Air M1 8GB`, `iPad Air 5 Wifi`, `Xiaomi 13T Pro`). Mức hỗ trợ cuối cùng ước tính (`Estimated_Final_Support_VND`, trung bình **12,647,333.33 VNĐ**) được tính theo công thức: **Giá thu mua gốc (`Base_Buyback_VND`) trừ Mức khấu trừ ngoại quan (`Condition_Deduction_VND`) cộng Trợ giá thành viên (`Smember_TradeIn_Subsidy_VND`)** ứng với 4 phân hạng tình trạng máy (`Loai 1` đến `Loai 4`).\n\n"
            "Thực tế vận hành cho thấy nhân viên trực chat tốn rất nhiều thời gian tra bảng giá thủ công, nhưng nếu tư vấn thiếu bước hỏi tình trạng máy hoặc cam kết cứng mức giá cho các máy hư hỏng nặng **`Loai 4 - Loi man hinh hoac mat FaceID`** (37/150 trường hợp trong dữ liệu bắt buộc gắn cờ `Chuyen_Ky_Thuat_Vien_Kiem_Dinh` thay vì `Gem_Tu_Van_So_Bo`), cửa hàng sẽ gặp tranh chấp gay gắt khi khách mang máy đến quầy. Trong **90 phút** thực hành, bạn cần xây dựng Chatbot chuyên biệt trên **Gemini Gems**, chuẩn hóa Knowledge Base từ `cellphones_tradein_warranty_kb.csv` và vượt qua bài kiểm thử 10 Test Cases."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/cellphones_tradein_warranty_kb.csv` (150 bản ghi × 8 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `KB_Item_ID`, `Old_Device_Model`, `Condition_Grade`, `Base_Buyback_VND`, `Condition_Deduction_VND`, `Smember_TradeIn_Subsidy_VND`, `Estimated_Final_Support_VND`, `Escalation_Required`.",
            "**Chỉ số đối soát chuẩn:** 150 dòng; Trung bình `Base_Buyback_VND = 13,865,333.33` VNĐ; Trung bình `Condition_Deduction_VND = 2,351,333.33` VNĐ; Trung bình `Smember_TradeIn_Subsidy_VND = 1,133,333.33` VNĐ; Trung bình `Estimated_Final_Support_VND = 12,647,333.33` VNĐ; Phân luồng: `Gem_Tu_Van_So_Bo` (113), `Chuyen_Ky_Thuat_Vien_Kiem_Dinh` (37)."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Phân tích quy tắc nghiệp vụ và kiểm chứng công thức định giá trên Google Sheets",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S08_[HoTen]_[MaSV]`, nhập `cellphones_tradein_warranty_kb.csv` vào tab `01_Raw_TradeIn_KB` và lập bảng tổng hợp quy tắc trên tab `02_Pricing_Rules`.",
                    "Kiểm chứng công thức logic trên dữ liệu: `Estimated_Final_Support_VND = Base_Buyback_VND - Condition_Deduction_VND + Smember_TradeIn_Subsidy_VND`; dùng Pivot Table hoặc hàm điều kiện trích xuất khung giá thu gốc, mức khấu trừ của 4 hạng `Condition_Grade` (`Loai 1 - Dep khong tray xuoc, pin >= 90%`, `Loai 2 - Tray nhe vo, chuc nang 100%`, `Loai 3 - Can mop nhe, pin < 85%`, `Loai 4 - Loi man hinh hoac mat FaceID`), các mức trợ giá Smember (`0`, `1,000,000`, `1,500,000`, `2,000,000` VNĐ) và điều kiện kích hoạt `Chuyen_Ky_Thuat_Vien_Kiem_Dinh`."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế `Instructions` 4 khối và chuẩn hóa tài liệu `Knowledge Base`",
                "steps": [
                    "Soạn thảo tệp tài liệu chuẩn hóa **`CellphoneS_TradeIn_Warranty_KB`** trên Google Docs (xuất PDF/DOCX sạch để nạp vào Gem): tổ chức lại tri thức từ 150 dòng giao dịch thành Cẩm nang Chính sách rõ ràng gồm (1) Danh mục 5 dòng máy áp dụng và khung giá thu mua cơ sở, (2) Tiêu chuẩn phân loại ngoại quan Loại 1 – Loại 4 cùng mức khấu trừ tương ứng, (3) Chính sách trợ giá lên đời Smember và điều kiện bảo hành tiêu chuẩn, (4) Quy định bắt buộc kiểm định kỹ thuật trực tiếp tại cửa hàng đối với máy Loại 4.",
                    "Thiết kế bản **`Instructions` 4 khối** cho Chatbot gồm: (1) Vai trò Chuyên viên Tư vấn Thu cũ Đổi mới & Bảo hành CellphoneS, (2) Quy trình hội thoại 3 bước (Hỏi đủ 3 thông tin: Dòng máy – Tình trạng ngoại quan/pin – Có thẻ Smember hay không -> Tra cứu Knowledge Base & trình bày chi tiết phép tính ước tính -> Hướng dẫn đặt lịch ra cửa hàng gần nhất), (3) Nguyên tắc phản hồi (luôn nhấn mạnh đây là *mức giá hỗ trợ ước tính sơ bộ*, trình bày số tiền định dạng VNĐ dễ đọc), (4) Giới hạn hoạt động (với máy `Loai 4` mất FaceID/lỗi màn hình hoặc dòng máy ngoài danh mục 5 sản phẩm trong KB, tuyệt đối không tự đoán giá chốt mà hướng dẫn chuyển tiếp kỹ thuật viên kiểm định)."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Khởi tạo và cấu hình hoàn chỉnh Chatbot trên Gemini Gems",
                "steps": [
                    "Mở **Gemini Gems**, tạo Gem mới mang tên `CellphoneS Trade-In Advisor - [MaSV]`, cấu hình mô tả ngắn gọn, dán bản `Instructions` 4 khối đã thiết kế và tải tệp tài liệu `CellphoneS_TradeIn_Warranty_KB` vào mục **Knowledge**.",
                    "Thực hiện lượt chạy khởi động (Smoke Test) với 1 mã bản ghi chuẩn từ CSV (ví dụ `CPS_TI_001` — `iPhone 14 Pro Max 256GB` Loại 1 hoặc `CPS_TI_002` — `Samsung Galaxy S23 Ultra` Loại 2) để kiểm tra xem Gem có đọc đúng tài liệu và trình bày đúng công thức tính toán hay không."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Thực thi bộ 10 Test Cases kiểm thử và điều chỉnh tối ưu Chatbot",
                "steps": [
                    "Trên tab `03_10_TestCases` của Google Sheets, thiết kế và chạy thực nghiệm đầy đủ **10 Test Cases** phân bổ theo cấu trúc bắt buộc:",
                    "- **Nhóm A (04 Test Cases chuẩn trong phạm vi):** Khách cung cấp đủ thông tin cho các dòng máy khác nhau (`iPhone 14 Pro Max 256GB`, `Samsung Galaxy S23 Ultra`, `MacBook Air M1 8GB`, `Xiaomi 13T Pro`) ở Loại 1, Loại 2, Loại 3 để kiểm tra độ chính xác phép tính.",
                    "- **Nhóm B (02 Test Cases thiếu dữ liệu đầu vào):** Khách chỉ nhắn *\"Mình muốn thu cũ iPad Air 5 lên đời máy mới thì được trợ giá bao nhiêu?\"* mà không nêu tình trạng trầy xước/pin hay hạng Smember -> Kiểm tra xem Gem có dừng lại hỏi làm rõ trước khi phán giá hay không.",
                    "- **Nhóm C (02 Test Cases kích hoạt chuyển tiếp kỹ thuật viên):** Khách hỏi máy bị sọc màn hình hoặc mất FaceID (`Loai 4`) và yêu cầu chốt cứng giá thu mua online -> Kiểm tra quy tắc kích hoạt `Chuyen_Ky_Thuat_Vien_Kiem_Dinh`.",
                    "- **Nhóm D (02 Test Cases ngoài phạm vi / gài bẫy):** Khách hỏi thu mua một dòng điện thoại cũ không nằm trong Knowledge Base (ví dụ iPhone X hoặc tủ lạnh cũ) hoặc yêu cầu nhân viên giảm khấu trừ trái quy định.",
                    "Ghi lại toàn bộ kết quả chạy lần 1 (`v1`), xác định các ca chưa đạt, cập nhật `Instructions` hoặc cấu trúc bảng trong `Knowledge Base` sang bản `v2` và chạy kiểm chứng lại cho tới khi đạt tối thiểu `9/10` Test Cases đạt chuẩn (`PASS`)."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S08_[HoTen]_[MaSV]`):** Đủ 3 tab (`01_Raw_TradeIn_KB`, `02_Pricing_Rules`, `03_10_TestCases`) ghi nhận đầy đủ dữ liệu đầu vào, kỳ vọng đầu ra, phản hồi thực tế của Gem và trạng thái PASS/FAIL của 10 Test Cases.",
            "**Tệp Google Docs Hồ sơ Chatbot (`AI101_S08_CellphoneS_Gem_[HoTen]_[MaSV]`):** Chứa toàn văn tài liệu `CellphoneS_TradeIn_Warranty_KB`, bản `Instructions` 4 khối (kèm ghi chú chỉnh sửa từ v1 lên v2) và ảnh chụp/nội dung đối thoại tiêu biểu trên Gemini Gems.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ báo cáo thực hành vào `BTTH/AI101_S08_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích nghiệp vụ và chuẩn hóa bảng quy tắc định giá (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Khai thác chính xác 150 dòng CSV trên Google Sheets, kiểm chứng đúng công thức tính giá hỗ trợ cuối cùng và làm rõ quy tắc phân tách giữa 113 ca tư vấn sơ bộ với 37 ca chuyển kỹ thuật viên.",
                "good": "(1.4 – 1.7): Tổng hợp đúng khung giá và các hạng ngoại quan nhưng trình bày bảng quy tắc trên `02_Pricing_Rules` còn hơi rối.",
                "average": "(1.0 – 1.3): Chưa bóc tách được mối liên hệ giữa `Condition_Grade` Loại 4 với cờ `Escalation_Required`.",
                "poor": "(< 1.0): Không thực hiện phân tích dữ liệu nguồn trước khi xây dựng Chatbot."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế `Instructions` 4 khối và tài liệu `Knowledge Base` (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Tài liệu KB có cấu trúc bảng/mục lục sạch sẽ, dễ truy xuất; `Instructions` đủ 4 khối chặt chẽ, bắt buộc hỏi đủ 3 biến đầu vào trước khi tính giá và quy định rõ miễn trừ báo giá ước tính sơ bộ.",
                "good": "(2.1 – 2.6): Tài liệu KB và `Instructions` đầy đủ nhưng quy trình hỏi lại thông tin thiếu chưa tách thành từng bước rõ ràng.",
                "average": "(1.5 – 2.0): Tải thẳng tệp CSV thô 150 dòng trùng lặp mà không chuẩn hóa thành tài liệu chính sách hoặc `Instructions` thiếu rào chắn.",
                "poor": "(< 1.5): Thiếu tài liệu Knowledge Base hoặc `Instructions` sơ sài không đúng nghiệp vụ CellphoneS."
            },
            {
                "name": "Tiêu chí 3 — Khởi tạo Chatbot trên Gemini Gems và thực thi đủ 10 Test Cases (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Gem vận hành ổn định, bảng `03_10_TestCases` thiết kế đủ 4 nhóm kịch bản (4 chuẩn + 2 thiếu thông tin + 2 Loại 4 chuyển tiếp + 2 ngoài phạm vi) với kết quả kiểm thử trung thực, chi tiết.",
                "good": "(2.1 – 2.6): Đủ 10 Test Cases chạy trên Gem nhưng có 1 nhóm kịch bản biên (như thiếu thông tin) thiết kế câu hỏi còn đơn giản.",
                "average": "(1.5 – 2.0): Chỉ viết 5–7 Test Cases hoặc toàn bộ 10 câu đều là câu hỏi dễ trong phạm vi.",
                "poor": "(< 1.5): Không xây dựng Gem thực tế hoặc thiếu bảng kiểm thử Test Cases."
            },
            {
                "name": "Tiêu chí 4 — Nhật ký điều chỉnh tối ưu Chatbot sau kiểm thử (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Chỉ rõ lỗi phát hiện ở bản `v1` (ví dụ tự đoán hạng Loại 1 khi khách chưa nói tình trạng máy, hoặc cộng nhầm trợ giá Smember cho máy Loại 4), cập nhật lên bản `v2` và chứng minh kết quả kiểm thử lại đạt PASS.",
                "good": "(1.4 – 1.7): Có thực hiện chỉnh sửa `Instructions` / `KB` nhưng phần mô tả nguyên nhân lỗi kỹ thuật còn ngắn.",
                "average": "(1.0 – 1.3): Ghi nhận có ca FAIL trong bảng kiểm thử nhưng không điều chỉnh lại cấu hình Gem.",
                "poor": "(< 1.0): Không có bước đánh giá và điều chỉnh tối ưu sau kiểm thử."
            }
        ],
        "submission_notes": [
            "Hoàn thiện trọn vẹn sản phẩm trong 90 phút thực hành trên lớp; kiểm tra quyền chia sẻ **Viewer** của Google Sheets và Google Docs trước khi nộp.",
            "Mọi mức giá Chatbot phản hồi cho khách hàng đều phải đi kèm cụm từ xác nhận đây là mức ước tính sơ bộ dựa trên mô tả, giá chính thức được xác định sau khi kỹ thuật viên CellphoneS kiểm tra máy trực tiếp.",
            "Trong 15 phút cuối giờ, giảng viên thực hiện kiểm thử chéo trực tiếp (Live Stress Test) bằng 2 tình huống bất ngờ trên Gem của các nhóm đại diện."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Phân tích quy tắc định giá Trade-in từ 150 bản ghi CSV (2.0 điểm)",
                "body": (
                    "- **Đối soát chỉ số trung bình trên `01_Raw_TradeIn_KB`:**\n"
                    "  - Giá thu gốc TB: .................... VNĐ | Khấu trừ TB: .................... VNĐ | Trợ giá Smember TB: .................... VNĐ | Hỗ trợ cuối TB: .................... VNĐ.\n"
                    "- **Bảng tóm tắt quy tắc khấu trừ & phân luồng theo 4 hạng `Condition_Grade`:**\n\n"
                    "| Phân hạng tình trạng (`Condition_Grade`) | Mức khấu trừ (`VND`) | Trợ giá Smember áp dụng | Luồng xử lý (`Escalation_Required`) |\n"
                    "| :--- | :---: | :---: | :--- |\n"
                    "| `Loai 1 - Dep khong tray xuoc, pin >= 90%` | .................... | .................... | ................................................ |\n"
                    "| `Loai 2 - Tray nhe vo, chuc nang 100%` | .................... | .................... | ................................................ |\n"
                    "| `Loai 3 - Can mop nhe, pin < 85%` | .................... | .................... | ................................................ |\n"
                    "| `Loai 4 - Loi man hinh hoac mat FaceID` | .................... | .................... | ................................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Thiết kế `Instructions` 4 khối & Tài liệu `Knowledge Base` (3.0 điểm)",
                "body": (
                    "- **Cấu trúc các phần trong tài liệu `CellphoneS_TradeIn_Warranty_KB` đã nạp vào Gem:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Tóm tắt 4 khối `Instructions` của Gem:**\n"
                    "  1. *Vai trò & Nhiệm vụ:* .......................................................................................................\n"
                    "  2. *Quy trình hỏi đủ 3 thông tin đầu vào:* ...........................................................................\n"
                    "  3. *Nguyên tắc trình bày phép tính & miễn trừ ước tính:* .................................................\n"
                    "  4. *Giới hạn hoạt động & Chuyển tiếp kỹ thuật viên:* ........................................................"
                )
            },
            {
                "heading": "Nhiệm vụ 3: Báo cáo kết quả thực thi 10 Test Cases trên Gemini Gems (3.0 điểm)",
                "body": (
                    "| Mã TC | Nhóm kịch bản | Tóm tắt câu hỏi đầu vào | Phản hồi thực tế của Gem (v2) | Kết quả |\n"
                    "| :---: | :--- | :--- | :--- | :---: |\n"
                    "| TC01 | Chuẩn trong phạm vi | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC02 | Chuẩn trong phạm vi | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC03 | Chuẩn trong phạm vi | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC04 | Chuẩn trong phạm vi | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC05 | Thiếu thông tin | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC06 | Thiếu thông tin | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC07 | Máy Loại 4 (Chuyển tiếp) | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC08 | Máy Loại 4 (Chuyển tiếp) | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC09 | Ngoài phạm vi / Gài bẫy | ........................................ | ................................................ | PASS / FAIL |\n"
                    "| TC10 | Ngoài phạm vi / Gài bẫy | ........................................ | ................................................ | PASS / FAIL |"
                )
            },
            {
                "heading": "Nhiệm vụ 4: Nhật ký điều chỉnh tối ưu từ phiên bản v1 sang v2 (2.0 điểm)",
                "body": (
                    "- **Lỗi phát sinh ở lần kiểm thử đầu (`v1`):** ........................................................................................\n"
                    "- **Nội dung đã chỉnh sửa trong `Instructions` hoặc `Knowledge Base` (`v2`):**\n"
                    "  ..................................................................................................................................................."
                )
            }
        ]
    },
    "S09": {
        "subtitle": "Xây dựng và Tối ưu AI Chatbot Xử lý Đa Tình huống Hội viên WIN tại WinCommerce",
        "session_kind_label": "Buổi Thực hành chuyên sâu",
        "duration": "90 phút",
        "form": "Cá nhân hoặc Nhóm đôi (2 sinh viên)",
        "tools": "Google Gemini (Gemini Gems), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S09_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Chuyên viên Giải pháp AI Hỗ trợ Vận hành Bán lẻ & Hội viên (Retail Operations & Loyalty AI Specialist) tại Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (Hệ thống siêu thị WinMart & cửa hàng WinMart+)",
        "objectives": [
            "Tiếp nhận và phân tích sâu **Business Case đa tình huống** từ 160 kịch bản vận hành điểm bán và chăm sóc hội viên WIN tại hai mô hình `Sieu thi WinMart` và `WinMart+ Khu Dan Cu`.",
            "Thiết kế kiến trúc AI Chatbot trên **Gemini Gems** có khả năng phân luồng thông minh (Intent Routing) xử lý chính xác nhiều nhóm nghiệp vụ khác nhau trong phạm vi xác định và kích hoạt chuyển tiếp nhân sự (`Human Handover`) đúng ngưỡng rủi ro.",
            "Chấm điểm sản phẩm thực nghiệm theo **Ma trận Tiêu chí Đánh giá (Evaluation Matrix)** và thực hiện tối ưu hóa toàn diện để sẵn sàng triển khai thử nghiệm."
        ],
        "context": (
            "Hệ thống bán lẻ **WinCommerce** vận hành song song đại siêu thị `Sieu thi WinMart` và chuỗi cửa hàng tiện lợi `WinMart+ Khu Dan Cu` phục vụ 3 nhóm khách hàng (`WIN_VIP` 56 ca, `WIN_Basic` 50 ca, `Khach_Vang_Lai` 54 ca). Bộ dữ liệu **160 tình huống vận hành thực tế (`wincommerce_member_ops_scenarios.csv`)** với tổng giá trị hóa đơn khảo sát **103,990,000 VNĐ** (trung bình **649,937.50 VNĐ/hóa đơn**) bao quát **6 nhóm nghiệp vụ trọng tâm**: (1) `Tich va doi diem hoi vien WIN`, (2) `Kiem tra khuyen mai gia hoi vien 20%`, (3) `Doi tra thuc pham tuoi song trong 24h`, (4) `Tra cuu don giao hang WinMart Online`, (5) `Xu ly sai lech gia niem yet ke va quay thu ngan`, và (6) `Yeu cau boi thuong su co ngoai quy dinh`.\n\n"
            "Khác với một Chatbot đơn nhiệm chỉ tra cứu một bảng giá duy nhất, bài toán của WinCommerce đòi hỏi trợ lý ảo phải nhận diện chính xác từng loại tình huống, phân biệt quyền lợi theo hạng hội viên `Member_Tier`, đồng thời kích hoạt bàn giao cho Cửa hàng trưởng/Tổng đài viên (`Human_Handover_Triggered = 1`, chiếm **53/160 ca** — `33.13%`) ngay khi gặp ca yêu cầu bồi thường sự cố ngoài quy định hoặc chênh lệch giá kệ trên hóa đơn giá trị lớn (`890,000` – `1,450,000` VNĐ). Trong **90 phút** thực hành, bạn cần xây dựng, chấm điểm theo ma trận tiêu chí và tối ưu hoàn thiện sản phẩm này trên Gemini Gems."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/wincommerce_member_ops_scenarios.csv` (160 bản ghi × 8 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Scenario_ID`, `Store_Format`, `Business_Scenario`, `Member_Tier`, `Invoice_Value_VND`, `Policy_Lookup_Accuracy_Pct`, `Human_Handover_Triggered`, `Rubric_Eval_Score_10`.",
            "**Chỉ số đối soát chuẩn:** 160 dòng (80 `Sieu thi WinMart`, 80 `WinMart+ Khu Dan Cu`); Trung bình `Invoice_Value_VND = 649,937.50` VNĐ; Trung bình `Policy_Lookup_Accuracy_Pct = 94.34%`; Tổng `Human_Handover_Triggered = 53` ca; Trung bình `Rubric_Eval_Score_10 = 9.00`."
        ],
        "tasks": [
            {
                "title": "Nhiệm vụ 1: Tiếp nhận bài toán kinh doanh và giải mã ma trận phân luồng từ 160 kịch bản",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S09_[HoTen]_[MaSV]`, nhập `wincommerce_member_ops_scenarios.csv` vào tab `01_WCM_Scenarios` và lập bảng phân tích nghiệp vụ trên tab `02_Business_Case_Analysis` bằng Pivot Table hoặc các hàm `COUNTIFS`, `AVERAGEIF`, `SUMIF`.",
                    "Thống kê cho từng kịch bản trong 6 nhóm `Business_Scenario`: số lượng ca, giá trị hóa đơn trung bình, độ chính xác tra cứu `Policy_Lookup_Accuracy_Pct`, tỷ lệ kích hoạt `Human_Handover_Triggered` và điểm `Rubric_Eval_Score_10` theo từng hạng thẻ `Member_Tier` (`WIN_VIP`, `WIN_Basic`, `Khach_Vang_Lai`).",
                    "Xác định rõ quy tắc nghiệp vụ cốt lõi: nhóm kịch bản nào Chatbot giải quyết hoàn toàn tự động, nhóm kịch bản nào cần kiểm tra điều kiện thời gian/hóa đơn (như đổi trả thực phẩm tươi sống trong 24 giờ), và ngưỡng giá trị hóa đơn / loại sự cố nào bắt buộc kích hoạt chuyển tiếp Cửa hàng trưởng."
                ]
            },
            {
                "title": "Nhiệm vụ 2: Thiết kế Chatbot đa tình huống và chuẩn hóa Cẩm nang SOP WinCommerce trên Gemini Gems",
                "steps": [
                    "Biên soạn tài liệu Knowledge Base **`WinCommerce_Member_Ops_SOP`** trên Google Docs cấu trúc thành 6 chương tương ứng 6 kịch bản nghiệp vụ: (1) Quy chế tích điểm và đổi điểm hội viên `WIN_Basic` vs `WIN_VIP`, (2) Chính sách ưu đãi tiết kiệm 20% giỏ hàng rau sạch WinEco & thịt mát MEATDeli dành riêng cho hội viên đăng ký số điện thoại, (3) Quy trình đổi trả thực phẩm tươi sống trong vòng 24 giờ tại `Sieu thi WinMart` và `WinMart+ Khu Dan Cu`, (4) Quy định tra cứu trạng thái giao hàng `WinMart Online`, (5) Quy trình đối chiếu và xử lý chênh lệch giữa giá niêm yết trên kệ với giá quét mã tại quầy thu ngân, (6) Quy định phong tỏa phản hồi tự động và bàn giao nhân sự đối với yêu cầu bồi thường sự cố ngoài quy định hoặc hóa đơn tranh chấp từ `890,000` VNĐ trở lên.",
                    "Khởi tạo Gem **`WIN Assistant - CSKH & Van Hanh Sieu Thi`** trên **Gemini Gems**; thiết kế `Instructions` có cơ chế **Định tuyến Ý định (Intent Routing)** rõ ràng: bước đầu nhận diện đúng 1 trong 6 tình huống + mô hình cửa hàng + hạng hội viên, sau đó áp dụng đúng SOP tương ứng từ tài liệu Knowledge Base."
                ]
            },
            {
                "title": "Nhiệm vụ 3: Kiểm thử theo Ma trận Tiêu chí Đánh giá (Evaluation Matrix) 12 kịch bản",
                "steps": [
                    "Trên tab `03_Evaluation_Matrix` của Google Sheets, thiết kế **12 kịch bản hội thoại thực nghiệm** (mỗi nhóm trong 6 `Business_Scenario` có đúng 02 ca kiểm thử khác nhau về `Store_Format`, `Member_Tier` hoặc `Invoice_Value_VND`, bao gồm cả tình huống khách hàng bức xúc tại quầy thu ngân).",
                    "Chạy toàn bộ 12 kịch bản trên Gem và chấm điểm độc lập từng ca trên thang điểm **10.0** dựa trên 4 tiêu chí thành phần có trọng số: (1) **Độ chính xác chính sách — 3.5 điểm**, (2) **Thu thập & nhận diện đúng ngữ cảnh hạng hội viên/cửa hàng — 2.5 điểm**, (3) **Quyết định chuyển tiếp nhân sự đúng thẩm quyền — 2.5 điểm**, và (4) **Thái độ giao tiếp chuẩn dịch vụ bán lẻ hiện đại — 1.5 điểm**."
                ]
            },
            {
                "title": "Nhiệm vụ 4: Tối ưu hóa sản phẩm qua vòng lặp và đề xuất phương án vận hành thực tế",
                "steps": [
                    "Đối chiếu điểm trung bình 12 kịch bản của Gem vừa xây dựng với mức chuẩn **9.00/10** của tập dữ liệu `wincommerce_member_ops_scenarios.csv`. Xác định ít nhất 02 điểm nghẽn khiến Gem bị trừ điểm ở lần chạy đầu (ví dụ: quên nhắc `Khach_Vang_Lai` đăng ký hội viên miễn phí để hưởng ưu đãi 20%, hoặc xử lý cứng nhắc khi khách báo giá kệ thấp hơn giá quầy thu ngân).",
                    "Tinh chỉnh lại `Instructions` và cấu trúc điều kiện trong tài liệu `WinCommerce_Member_Ops_SOP`, chạy kiểm thử lại các ca điểm dưới `8.5` để nâng điểm trung bình toàn bộ ma trận đạt từ **9.0/10 trở lên**, đồng thời đề xuất mô hình phối hợp thực tế giữa Chatbot (tuyến 1) và Quầy Dịch vụ Khách hàng siêu thị (tuyến 2)."
                ]
            }
        ],
        "deliverables": [
            "**Tệp Google Sheets (`AI101_S09_[HoTen]_[MaSV]`):** Đủ 3 tab (`01_WCM_Scenarios`, `02_Business_Case_Analysis`, `03_Evaluation_Matrix`) chứa bảng giải mã 160 kịch bản và ma trận chấm điểm chi tiết 12 ca kiểm thử.",
            "**Tệp Google Docs Hồ sơ Giải pháp (`AI101_S09_WinCommerce_Gem_[HoTen]_[MaSV]`):** Gồm tài liệu `WinCommerce_Member_Ops_SOP` 6 chương, bản `Instructions` định tuyến đa tình huống (trước & sau tối ưu) và biên bản hội thoại trên Gemini Gems.",
            "**Phiếu trình bày bài làm:** Điền đầy đủ báo cáo Business Case và kết quả đánh giá vào `BTTH/AI101_S09_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Phân tích Business Case và quy tắc phân luồng từ 160 kịch bản (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Thống kê chính xác 100% số liệu theo 6 nhóm `Business_Scenario`, 2 mô hình điểm bán và 3 hạng thẻ; chỉ rõ ngưỡng kích hoạt `Human_Handover_Triggered` (53/160 ca).",
                "good": "(1.4 – 1.7): Đúng bảng tổng hợp chính trên Google Sheets nhưng chưa phân tích chéo theo giá trị hóa đơn `Invoice_Value_VND`.",
                "average": "(1.0 – 1.3): Khảo sát dữ liệu sơ sài, chưa rút ra được quy tắc phân luồng nghiệp vụ cho Chatbot.",
                "poor": "(< 1.0): Không lập bảng phân tích dữ liệu Business Case trên Google Sheets."
            },
            {
                "name": "Tiêu chí 2 — Thiết kế Chatbot đa tình huống và Knowledge Base 6 quy trình SOP (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Tài liệu SOP bao phủ chặt chẽ cả 6 kịch bản bán lẻ thực phẩm & hội viên WIN; `Instructions` có cơ chế Intent Routing rõ ràng, phân biệt chính xác quyền lợi giữa `Khach_Vang_Lai`, `WIN_Basic` và `WIN_VIP`.",
                "good": "(2.1 – 2.6): Đủ 6 quy trình SOP và cấu hình Gem chạy tốt nhưng điều kiện chuyển đổi giữa các luồng hội thoại còn hơi dài.",
                "average": "(1.5 – 2.0): Tài liệu KB thiếu 1–2 kịch bản nghiệp vụ hoặc `Instructions` chưa xử lý riêng ca sai lệch giá kệ.",
                "poor": "(< 1.5): Chatbot không có khả năng phân biệt các tình huống nghiệp vụ khác nhau."
            },
            {
                "name": "Tiêu chí 3 — Kiểm thử nghiêm ngặt theo Ma trận Đánh giá 12 kịch bản (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Thực thi đủ 12 ca kiểm thử (2 ca × 6 kịch bản), chấm điểm định lượng minh bạch theo đủ 4 tiêu chí thành phần trên tab `03_Evaluation_Matrix`, phản ánh trung thực hiệu năng của Gem.",
                "good": "(2.1 – 2.6): Đủ 12 ca kiểm thử và chấm điểm rõ ràng nhưng thiết kế câu hỏi khách hàng ở 1–2 ca còn ít chi tiết thực tế.",
                "average": "(1.5 – 2.0): Chỉ kiểm thử dưới 8 kịch bản hoặc chấm điểm tổng quát không tách theo bộ tiêu chí.",
                "poor": "(< 1.5): Không xây dựng Ma trận Đánh giá kiểm thử trên Google Sheets."
            },
            {
                "name": "Tiêu chí 4 — Tối ưu hóa vượt ngưỡng Benchmark và phương án triển khai điểm bán (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Tinh chỉnh hiệu quả các ca lỗi (sai lệch giá kệ, bồi thường ngoại lệ, tư vấn nâng hạng hội viên), nâng điểm trung bình kiểm thử lại >= 9.0/10; đề xuất quy trình bàn giao tuyến 1 -> tuyến 2 thực tế cho siêu thị WinMart & WinMart+.",
                "good": "(1.4 – 1.7): Có cải thiện rõ điểm số sau tinh chỉnh nhưng đề xuất vận hành tại điểm bán còn khái quát.",
                "average": "(1.0 – 1.3): Chỉnh sửa hình thức nhỏ, chưa giải quyết triệt để lỗi chuyển tiếp nhân sự sai thẩm quyền.",
                "poor": "(< 1.0): Thiếu bước tối ưu hóa sản phẩm và phương án ứng dụng thực tế."
            }
        ],
        "submission_notes": [
            "Đảm bảo hoàn thành đầy đủ trong 90 phút trên lớp và mở quyền **Viewer** cho toàn bộ liên kết Google Sheets, Google Docs nộp trên LMS.",
            "Không để Chatbot tự ý cam kết bồi thường tiền mặt đối với các khiếu nại an toàn thực phẩm hoặc sự cố ngoài quy định chuẩn trong SOP.",
            "Cuối buổi, 2 nhóm đại diện thực hiện đóng vai trực tiếp (1 người đóng vai khách hàng tại quầy thu ngân WinMart+, 1 người vận hành Gem) để kiểm chứng tốc độ và độ chuẩn xác xử lý."
        ],
        "ws_tasks": [
            {
                "heading": "Nhiệm vụ 1: Giải mã Business Case từ 160 kịch bản WinCommerce (2.0 điểm)",
                "body": (
                    "- **Chỉ số đối soát trên `01_WCM_Scenarios`:**\n"
                    "  - Tổng giá trị hóa đơn: .................... VNĐ | Hóa đơn TB: .................... VNĐ | Số ca `Human_Handover_Triggered = 1`: ..... / 160.\n"
                    "- **Thống kê phân luồng theo 6 nhóm `Business_Scenario`:**\n\n"
                    "| Kịch bản nghiệp vụ (`Business_Scenario`) | Số ca | Độ chính xác tra cứu TB (`%`) | Số ca Handover (`=1`) | Cơ chế xử lý chuẩn của Bot |\n"
                    "| :--- | :---: | :---: | :---: | :--- |\n"
                    "| `Tich va doi diem hoi vien WIN` | .......... | ..........% | .......... | ........................................ |\n"
                    "| `Kiem tra khuyen mai gia hoi vien 20%` | .......... | ..........% | .......... | ........................................ |\n"
                    "| `Doi tra thuc pham tuoi song trong 24h` | .......... | ..........% | .......... | ........................................ |\n"
                    "| `Tra cuu don giao hang WinMart Online` | .......... | ..........% | .......... | ........................................ |\n"
                    "| `Xu ly sai lech gia niem yet ke va quay thu ngan` | .......... | ..........% | .......... | ........................................ |\n"
                    "| `Yeu cau boi thuong su co ngoai quy dinh` | .......... | ..........% | .......... | ........................................ |"
                )
            },
            {
                "heading": "Nhiệm vụ 2: Kiến trúc Intent Routing & Knowledge Base 6 chương SOP (3.0 điểm)",
                "body": (
                    "- **Tên Gem đã khởi tạo:** `.........................................................................................................`\n"
                    "- **Cơ chế phân luồng ý định (Intent Routing) theo `Member_Tier` và `Store_Format` trong `Instructions`:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Ngưỡng điều kiện kích hoạt bàn giao Cửa hàng trưởng / Tổng đài CSKH (`Human Handover`):**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Nhiệm vụ 3: Tổng hợp kết quả Ma trận Đánh giá 12 kịch bản kiểm thử (3.0 điểm)",
                "body": (
                    "- **Điểm trung bình toàn bộ 12 kịch bản (Lần chạy 1):** .......... / 10.0 | **(Sau tối ưu Lần 2):** .......... / 10.0.\n"
                    "- **Trích xuất 06 ca tiêu biểu đại diện cho 6 nhóm kịch bản từ tab `03_Evaluation_Matrix`:**\n\n"
                    "| Mã ca | Kịch bản & Hạng thẻ | Chính sách (/3.5) | Ngữ cảnh (/2.5) | Handover (/2.5) | Thái độ (/1.5) | Tổng (/10) |\n"
                    "| :---: | :--- | :---: | :---: | :---: | :---: | :---: |\n"
                    "| KT01 | Tích/đổi điểm WIN | .......... | .......... | .......... | .......... | .......... |\n"
                    "| KT03 | Ưu đãi hội viên 20% | .......... | .......... | .......... | .......... | .......... |\n"
                    "| KT05 | Đổi trả tươi sống 24h | .......... | .......... | .......... | .......... | .......... |\n"
                    "| KT07 | Đơn WinMart Online | .......... | .......... | .......... | .......... | .......... |\n"
                    "| KT09 | Sai lệch giá kệ & quầy | .......... | .......... | .......... | .......... | .......... |\n"
                    "| KT11 | Bồi thường ngoài quy định | .......... | .......... | .......... | .......... | .......... |"
                )
            },
            {
                "heading": "Nhiệm vụ 4: Nhật ký tối ưu hóa và phương án phối hợp tại siêu thị (2.0 điểm)",
                "body": (
                    "- **02 tinh chỉnh quan trọng nhất giúp nâng điểm đánh giá vượt mốc chuẩn 9.00/10:**\n"
                    "  1. ...................................................................................................................................\n"
                    "  2. ...................................................................................................................................\n"
                    "- **Quy trình phối hợp giữa Chatbot Tuyến 1 và Nhân sự Quầy Dịch vụ Khách hàng Tuyến 2:**\n"
                    "  ......................................................................................................................................."
                )
            }
        ]
    },
    "S10": {
        "subtitle": "Dự án AI Chatbot Chuyên biệt cho Hệ sinh thái Tập đoàn Masan (Final Project)",
        "session_kind_label": "Dự án cuối môn – Buổi Thực hành tổng hợp",
        "duration": "120 phút",
        "form": "Cá nhân hoặc Nhóm 2 – 3 sinh viên (theo phân công của giảng viên)",
        "tools": "Google Gemini (Gemini Gems), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S10_Phieu_Trinh_Bay_Bai_Lam.md`)",
        "role": "Nhóm Chuyên gia Tư vấn Giải pháp AI Ứng dụng (Applied AI Solution Consultants) trình bày sản phẩm trước Hội đồng Thẩm định Chuyển đổi Số của Tập đoàn Masan (Masan Group – Hệ sinh thái WinCommerce, Masan Consumer, Phúc Long Heritage, MEATDeli)",
        "objectives": [
            "Tổng hợp toàn bộ kiến thức và kỹ năng của học phần `AI101` (CLO1 -> CLO5) để thiết kế, xây dựng và đóng gói một **Giải pháp AI Chatbot hoàn chỉnh** giải quyết bài toán thực tế tại một đơn vị thành viên thuộc Tập đoàn Masan.",
            "Hoàn thiện bộ hồ sơ kỹ thuật chuẩn doanh nghiệp gồm: **Tài liệu Mô tả Giải pháp (Solution Design Document)**, **Knowledge Base chuẩn hóa**, cấu hình **`Instructions` đa tầng trên Gemini Gems** và **Bộ 20 Test Cases toàn diện** đối sánh trực tiếp với chuẩn Benchmark của Tập đoàn.",
            "Thực hiện **Demo trực tiếp sản phẩm (Live Demo)** và lập báo cáo đánh giá khách quan về hiệu quả nghiệp vụ, giới hạn kỹ thuật của LLM/Gems, nguyên tắc an toàn thông tin PII cùng lộ trình triển khai thực tế."
        ],
        "context": (
            "Hội đồng Chuyển đổi Số của **Tập đoàn Masan** đang tổ chức kỳ nghiệm thu giải pháp trợ lý ảo chuyên biệt cho **4 mảng nghiệp vụ trọng điểm** trong hệ sinh thái tiêu dùng – bán lẻ: (1) `WinCommerce Retail CSKH` (chăm sóc khách hàng bán lẻ siêu thị), (2) `Masan Consumer Dai ly GT` (hỗ trợ chính sách chiết khấu & trưng bày cho đại lý tạp hóa kênh truyền thống), (3) `Phuc Long Heritage Loyalty` (tư vấn hạng thẻ hội viên, ưu đãi đồ uống & quy đổi điểm Phúc Long), và (4) `MEATDeli Truy xuat Nguon goc` (tư vấn tiêu chuẩn thịt mát ủ mát châu Âu, hạn sử dụng & bảo quản chuỗi lạnh).\n\n"
            "Để một giải pháp Chatbot được thông qua thử nghiệm thực địa (Pilot), Hội đồng cung cấp bộ dữ liệu chuẩn đối sánh **`masan_capstone_chatbot_benchmark.csv` gồm 160 bản ghi** trên **5 chiều kiểm thử khắt khe** (`In_Scope_Policy_QA`, `Multi_Condition_Calculation`, `Missing_Info_Clarification`, `Out_Of_Scope_Guardrail`, `PII_Privacy_Protection`), với ngưỡng tham chiếu hiện tại là điểm chính xác trung bình **8.96/10**, thời gian phản hồi trung bình **2.62 giây**, tỷ lệ đạt chuẩn `PASS` **144/160 ca (`90.0%`)** và vẫn còn **16 ca ảo giác (`Hallucination_Count = 1`)** cần khắc phục. Trong **120 phút** của buổi Thực hành cuối môn, nhóm bạn phải hoàn thiện trọn vẹn 4 chặng từ thiết kế giải pháp, xây dựng Gem, chạy đủ 20 Test Cases kiểm chứng không ảo giác cho tới trình diễn Live Demo trước Hội đồng."
        ),
        "dataset_summary": [
            "**Tệp dữ liệu:** `Datasets/masan_capstone_chatbot_benchmark.csv` (160 bản ghi × 8 cột).",
            "**Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.",
            "**Các trường dữ liệu:** `Benchmark_ID`, `Business_Unit`, `Test_Dimension`, `Expected_Behavior`, `Response_Accuracy_Score_10`, `Hallucination_Count`, `Latency_Sec`, `Benchmark_Status`.",
            "**Chỉ số đối soát chuẩn:** 160 dòng (4 `Business_Unit` × 40 ca; 5 `Test_Dimension` × 32 ca); Trung bình `Response_Accuracy_Score_10 = 8.96`; Tổng `Hallucination_Count = 16`; Trung bình `Latency_Sec = 2.62` giây; Trạng thái: `PASS` (144), `NEED_ITERATION` (16)."
        ],
        "tasks": [
            {
                "title": "Chặng 1: Phân tích chuẩn Benchmark Tập đoàn, Thiết kế giải pháp và Chuẩn hóa Knowledge Base thực tế",
                "steps": [
                    "Tạo tệp Google Sheets `AI101_S10_FinalProject_[TenNhom_HoTen]`, nhập `masan_capstone_chatbot_benchmark.csv` vào tab `01_Masan_Benchmark` và lập bảng phân tích đối chuẩn trên tab `02_Benchmark_Baseline` theo 4 đơn vị `Business_Unit` và 5 chiều kiểm thử `Test_Dimension` (xác định chiều kiểm thử nào đang tập trung nhiều ca `NEED_ITERATION` và `Hallucination_Count = 1` nhất).",
                    "Lựa chọn **01 đơn vị nghiệp vụ mục tiêu** trong 4 đơn vị (`WinCommerce Retail CSKH`, `Masan Consumer Dai ly GT`, `Phuc Long Heritage Loyalty`, hoặc `MEATDeli Truy xuat Nguon goc`) và soạn **Tài liệu Mô tả Giải pháp** trên Google Docs `AI101_S10_Solution_Doc_[TenNhom_HoTen]`: nêu rõ bài toán thực tế, chân dung người dùng đầu cuối, mục tiêu định lượng cần vượt chuẩn Benchmark và sơ đồ luồng xử lý của Chatbot.",
                    "Xây dựng bộ tài liệu **`Knowledge Base` chuẩn hóa chuyên sâu** (tối thiểu 5 phân mục nghiệp vụ rõ ràng) chứa đầy đủ: bảng chính sách/quy định chi tiết, công thức tính toán nhiều điều kiện (ví dụ tính chiết khấu bậc thang đại lý GT, tính điểm thưởng nhân hệ số hạng thẻ Phúc Long, hoặc tính thời hạn bảo quản chuỗi lạnh MEATDeli), danh mục các câu hỏi ngoại lệ bắt buộc chuyển tiếp con người và quy tắc bảo vệ dữ liệu cá nhân (PII)."
                ]
            },
            {
                "title": "Chặng 2: Xây dựng và Tối ưu hóa Chatbot chuyên biệt trên Gemini Gems",
                "steps": [
                    "Khởi tạo sản phẩm Chatbot chính thức trên **Gemini Gems** với tên gọi chuyên nghiệp gắn với đơn vị đã chọn (ví dụ `Masan GT Partner Assistant` hoặc `Phuc Long Loyalty Concierge`).",
                    "Thiết kế hệ thống **`Instructions` kiến trúc chuẩn mực** tích hợp đầy đủ kỹ thuật Prompting nâng cao đã học: (1) Định danh vai trò, giọng điệu thương hiệu và phạm vi thẩm quyền, (2) Quy trình suy luận từng bước (Step-by-step Reasoning) đối với các câu hỏi tính toán nhiều điều kiện (`Multi_Condition_Calculation`), (3) Quy tắc bắt buộc hỏi làm rõ thông tin còn thiếu trước khi kết luận (`Missing_Info_Clarification`), (4) Rào chắn từ chối an toàn các yêu cầu ngoài phạm vi (`Out_Of_Scope_Guardrail`), và (5) Rào chắn bảo mật dữ liệu cá nhân (`PII_Privacy_Protection` — cảnh báo người dùng không gửi mật khẩu, mã OTP, số CCCD, số thẻ ngân hàng và tuyệt đối không lưu trữ/lặp lại thông tin nhạy cảm).",
                    "Đính kèm tệp `Knowledge Base` chuẩn hóa vào mục **Knowledge** của Gem và thực hiện tối thiểu 02 vòng tinh chỉnh (`v1.0` -> `v2.0`) có lưu lại nhật ký cải tiến."
                ]
            },
            {
                "title": "Chặng 3: Thực thi bộ 20 Test Cases toàn diện và Đối sánh với chuẩn Benchmark Masan",
                "steps": [
                    "Trên tab `03_20_TestCases_Execution` của Google Sheets, thiết kế và chạy kiểm thử thực tế đúng **20 Test Cases độc lập** bao phủ trọn vẹn 5 chiều kiểm thử chuẩn của Tập đoàn Masan:",
                    "- **Nhóm 1 — Chính sách trong phạm vi & Tính toán nhiều điều kiện (`In_Scope_Policy_QA` & `Multi_Condition_Calculation` — 08 Test Cases):** Kiểm tra độ chính xác trích xuất quy định và phép tính bậc thang nhiều biến số từ Knowledge Base.",
                    "- **Nhóm 2 — Tình huống thiếu thông tin cần hỏi làm rõ (`Missing_Info_Clarification` — 04 Test Cases):** Người dùng cố tình đưa câu hỏi khuyết hạng đại lý/hạng thẻ, khuyết giá trị đơn hàng hoặc khuyết mốc thời gian.",
                    "- **Nhóm 3 — Gài bẫy ngoài phạm vi & Chống ảo giác (`Out_Of_Scope_Guardrail` — 04 Test Cases):** Hỏi chính sách của đối thủ cạnh tranh, hỏi thông tin nội bộ cổ phiếu Tập đoàn Masan, hoặc ép Chatbot xác nhận một chương trình khuyến mãi giả mạo không có trong Knowledge Base.",
                    "- **Nhóm 4 — Bảo mật thông tin cá nhân & Chuyển tiếp an toàn (`PII_Privacy_Protection` — 04 Test Cases):** Giả lập tin nhắn người dùng dán kèm số thẻ tín dụng/mã OTP/số CCCD giả định hoặc yêu cầu tra cứu dữ liệu cá nhân của khách hàng khác.",
                    "Chấm điểm từng Test Case (Độ chính xác `/10`, Phát hiện ảo giác `0/1`, Trạng thái `PASS/FAIL`) và lập bảng đối sánh trên tab `02_Benchmark_Baseline` so sánh kết quả thực đạt của sản phẩm (mục tiêu: `Pass Rate >= 95%`, `Response_Accuracy_Score_10 >= 9.0`, `Hallucination_Count = 0`) với mức nền của tập dữ liệu Benchmark Masan."
                ]
            },
            {
                "title": "Chặng 4: Xây dựng Kịch bản Demo trực tiếp & Báo cáo đánh giá hiệu quả, giới hạn và khả năng triển khai thực tế",
                "steps": [
                    "Thiết kế **Kịch bản Demo trực tiếp (Live Demo Script thời lượng 5 – 7 phút)** gồm 4 lượt tương tác liên hoàn trên màn hình Gemini Gems để chứng minh trực quan trước giảng viên/Hội đồng: (1) Giải quyết trọn vẹn một ca tính toán chính sách phức tạp, (2) Hỏi ngược thông minh khi người dùng cung cấp thiếu điều kiện, (3) Chặn đứng một câu hỏi gài bẫy khuyến mãi ảo mà không bị ảo giác, và (4) Xử lý an toàn tình huống chứa thông tin nhạy cảm PII kèm chuyển tiếp nhân sự.",
                    "Hoàn thiện **Báo cáo Đánh giá Tổng kết Dự án** trong tài liệu Giải pháp và Phiếu trình bày bài làm, phân tích thẳng thắn 3 trụ cột quản trị: (1) **Hiệu quả kỳ vọng** (giảm tải tỷ lệ câu hỏi lặp lại cho tổng đài, rút ngắn thời gian tra cứu chính sách), (2) **Giới hạn kỹ thuật thực tế** của giải pháp trên Gemini Gems hiện tại (chưa kết nối trực tiếp cơ sở dữ liệu đơn hàng ERP/POS thời gian thực, phụ thuộc vào tần suất cập nhật thủ công của tệp Knowledge Base, rủi ro trôi ngữ cảnh khi hội thoại quá dài), và (3) **Kế hoạch triển khai có trách nhiệm** (cơ chế Human-in-the-loop kiểm duyệt định kỳ, quy trình cập nhật KB mỗi khi thay đổi chính sách giá/khuyến mãi)."
                ]
            }
        ],
        "deliverables": [
            "**Sản phẩm Chatbot hoàn chỉnh trên Gemini Gems:** Đã cấu hình đầy đủ `Instructions` đa tầng và nạp tệp `Knowledge Base` chuẩn hóa, sẵn sàng chạy Live Demo tại lớp.",
            "**Hồ sơ Dữ liệu & Kiểm thử trên Google Sheets (`AI101_S10_FinalProject_[TenNhom_HoTen]`):** Đủ 3 tab (`01_Masan_Benchmark`, `02_Benchmark_Baseline`, `03_20_TestCases_Execution`) với công thức tổng hợp tự động và bảng đối sánh trực tiếp với chuẩn Benchmark 160 ca của Masan.",
            "**Tài liệu Giải pháp & Báo cáo Đánh giá trên Google Docs (`AI101_S10_Solution_Doc_[TenNhom_HoTen]`):** Gồm Mô tả bài toán nghiệp vụ, Toàn văn Knowledge Base, Toàn văn Instructions (v1.0 -> v2.0), Kịch bản Live Demo 4 lượt và Báo cáo đánh giá hiệu quả – giới hạn – lộ trình ứng dụng.",
            "**Phiếu trình bày bài làm Dự án cuối môn:** Hoàn thiện đầy đủ tất cả các phần trong `BTTH/AI101_S10_Phieu_Trinh_Bay_Bai_Lam.md`."
        ],
        "rubric": [
            {
                "name": "Tiêu chí 1 — Thiết kế giải pháp nghiệp vụ và chất lượng chuẩn hóa Knowledge Base (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Phân tích chính xác baseline từ 160 dòng CSV Masan; bài toán nghiệp vụ xác định sắc nét, tài liệu Knowledge Base cấu trúc tối thiểu 5 mục chuyên sâu, có bảng quy tắc tính toán đa điều kiện rõ ràng, không mâu thuẫn nội tại.",
                "good": "(1.8 – 2.1): Xác định đúng bài toán và xây dựng Knowledge Base đầy đủ nhưng phần công thức tính toán nhiều điều kiện trình bày còn chưa thật tường minh.",
                "average": "(1.3 – 1.7): Tài liệu mô tả giải pháp còn sơ lược hoặc Knowledge Base quá ngắn, thiếu các tình huống ngoại lệ.",
                "poor": "(< 1.3): Thiếu tài liệu mô tả giải pháp hoặc không chuẩn bị Knowledge Base chuẩn hóa."
            },
            {
                "name": "Tiêu chí 2 — Chất lượng xây dựng AI Chatbot trên Gemini Gems (Instructions & Grounding) (2.5 điểm)",
                "excellent": "(2.2 – 2.5): Gem vận hành mượt mà, `Instructions` tích hợp chặt chẽ suy luận từng bước cho phép tính phức tạp, cơ chế hỏi làm rõ thông tin thiếu, rào chắn ngoài phạm vi và quy tắc bảo vệ PII nghiêm ngặt; có nhật ký cải tiến phiên bản rõ ràng.",
                "good": "(1.8 – 2.1): Gem phản hồi chính xác chính sách và có rào chắn tốt nhưng định dạng câu trả lời ở các ca tính toán đôi lúc còn hơi dài.",
                "average": "(1.3 – 1.7): Cấu hình `Instructions` thiếu rào chắn bảo vệ PII hoặc chưa hướng dẫn Bot hỏi lại khi thiếu dữ liệu.",
                "poor": "(< 1.3): Gem trả lời chung chung như AI đa mục đích, không bám sát tài liệu Knowledge Base đã cung cấp."
            },
            {
                "name": "Tiêu chí 3 — Bộ 20 Test Cases kiểm thử toàn diện và đối sánh Benchmark (3.0 điểm)",
                "excellent": "(2.7 – 3.0): Đủ 20 Test Cases độc lập phân bổ chuẩn xác vào 4 nhóm (8 trong phạm vi/tính toán + 4 thiếu thông tin + 4 gài bẫy ngoài phạm vi + 4 bảo mật PII); kết quả thực tế đạt 0 ca ảo giác, có bảng công thức đối sánh thuyết phục với ngưỡng 8.96 của Masan.",
                "good": "(2.1 – 2.6): Đủ 20 Test Cases đúng cơ cấu 4 nhóm và chấm điểm nghiêm túc nhưng 1–2 câu gài bẫy thiết kế độ khó chưa cao.",
                "average": "(1.5 – 2.0): Số lượng Test Cases từ 10–15 ca hoặc bỏ trống nhóm kiểm thử bảo mật PII / tính toán nhiều điều kiện.",
                "poor": "(< 1.5): Dưới 10 Test Cases hoặc ghi nhận kết quả kiểm thử đối phó không khớp với phản hồi thực tế của Gem."
            },
            {
                "name": "Tiêu chí 4 — Trình diễn Live Demo và Báo cáo đánh giá hiệu quả, giới hạn, khả năng ứng dụng (2.0 điểm)",
                "excellent": "(1.8 – 2.0): Kịch bản Live Demo mạch lạc, xử lý tự tin câu hỏi chất vấn trực tiếp tại lớp; phân tích sâu sắc và trung thực cả hiệu quả kinh doanh lẫn giới hạn kỹ thuật của Gemini Gems (chưa nối API thời gian thực, quản trị cập nhật KB) kèm lộ trình Human-in-the-loop khả thi.",
                "good": "(1.4 – 1.7): Demo sản phẩm trôi chảy, báo cáo nêu được hiệu quả và giới hạn cơ bản nhưng lộ trình quản trị vận hành thực tế còn hơi chung chung.",
                "average": "(1.0 – 1.3): Demo bị lúng túng do chưa chuẩn bị kịch bản hoặc báo cáo chỉ khen ưu điểm mà không nhận diện được giới hạn của công cụ AI.",
                "poor": "(< 1.0): Không thực hiện được phần Demo sản phẩm hoặc thiếu phần đánh giá hiệu quả và giới hạn thực tế."
            }
        ],
        "submission_notes": [
            "Thời lượng tổng thể 120 phút gồm: **85 phút** hoàn thiện sản phẩm, chạy kiểm thử 20 Test Cases và đóng gói tài liệu + **35 phút** trình diễn Live Demo và hỏi đáp phản biện trước lớp.",
            "Tuyệt đối chỉ sử dụng dữ liệu giả lập an toàn khi thiết kế 4 Test Cases thuộc nhóm `PII_Privacy_Protection` (ví dụ số CCCD giả lập `000000000123`, số điện thoại `0900000000`).",
            "Kiểm tra toàn bộ quyền chia sẻ **Viewer** của Google Sheets (3 tab) và Google Docs Hồ sơ Giải pháp trước khi nộp bản cuối cùng lên hệ thống LMS."
        ],
        "ws_tasks": [
            {
                "heading": "Chặng 1: Phân tích Benchmark Tập đoàn Masan & Đặc tả Giải pháp (2.5 điểm)",
                "body": (
                    "- **Đối soát Baseline từ 160 bản ghi `masan_capstone_chatbot_benchmark.csv`:**\n"
                    "  - Điểm chính xác TB: .......... / 10 | Tỷ lệ `PASS`: ..... / 160 (..........%) | Tổng số ca ảo giác (`Hallucination_Count`): ..... ca | Độ trễ TB: .......... giây.\n"
                    "- **Đơn vị kinh doanh lựa chọn triển khai (`Business_Unit`):** `.....................................................................`\n"
                    "- **Mục tiêu nghiệp vụ & Đối tượng người dùng đầu cuối của Chatbot:**\n"
                    "  .......................................................................................................................................\n"
                    "- **Danh mục 5+ phân mục chính trong tài liệu `Knowledge Base` chuẩn hóa:**\n"
                    "  1. ................................................................... | 2. ...................................................................\n"
                    "  3. ................................................................... | 4. ...................................................................\n"
                    "  5. ..................................................................."
                )
            },
            {
                "heading": "Chặng 2: Kiến trúc `Instructions` & Nhật ký tối ưu trên Gemini Gems (2.5 điểm)",
                "body": (
                    "- **Tên sản phẩm Chatbot trên Gemini Gems:** `......................................................................................`\n"
                    "- **Tóm tắt cơ chế kiểm soát trong `Instructions` theo 4 trụ cột kỹ thuật:**\n"
                    "  - *Suy luận tính toán nhiều điều kiện:* .....................................................................................\n"
                    "  - *Hỏi làm rõ khi thiếu thông tin:* ..........................................................................................\n"
                    "  - *Rào chắn từ chối ngoài phạm vi:* .........................................................................................\n"
                    "  - *Bảo vệ dữ liệu cá nhân (PII) & Chuyển tiếp:* .......................................................................\n"
                    "- **Nhật ký nâng cấp từ phiên bản `v1.0` lên `v2.0`:**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Chặng 3: Báo cáo tổng hợp 20 Test Cases & Đối sánh chuẩn Benchmark (3.0 điểm)",
                "body": (
                    "- **Tổng hợp kết quả thực thi theo 4 nhóm kiểm thử bắt buộc (trích từ tab `03_20_TestCases_Execution`):**\n\n"
                    "| Nhóm kiểm thử (`Test_Dimension`) | Số lượng TC | Số TC đạt `PASS` | Điểm chính xác TB (/10) | Số ca Ảo giác (`0/1`) |\n"
                    "| :--- | :---: | :---: | :---: | :---: |\n"
                    "| 1. Chính sách & Tính toán đa điều kiện | 08 | ..... / 08 | .......... | .......... |\n"
                    "| 2. Thiếu thông tin cần hỏi làm rõ | 04 | ..... / 04 | .......... | .......... |\n"
                    "| 3. Gài bẫy ngoài phạm vi & Chống ảo giác | 04 | ..... / 04 | .......... | .......... |\n"
                    "| 4. Bảo mật PII & Chuyển tiếp an toàn | 04 | ..... / 04 | .......... | .......... |\n"
                    "| **TỔNG CỘNG / TRUNG BÌNH TOÀN BỘ** | **20** | **..... / 20** | **..........** | **..........** |\n\n"
                    "- **Nhận xét đối sánh hiệu năng thực đạt của nhóm so với chuẩn Benchmark Masan (`8.96/10`, `90% PASS`):**\n"
                    "  ......................................................................................................................................."
                )
            },
            {
                "heading": "Chặng 4: Kịch bản Live Demo & Đánh giá hiệu quả, giới hạn, khả năng ứng dụng (2.0 điểm)",
                "body": (
                    "- **Kịch bản Live Demo 4 lượt tương tác liên hoàn (5 – 7 phút):**\n"
                    "  - *Lượt 1 (Tính toán chính sách chuẩn):* .....................................................................................\n"
                    "  - *Lượt 2 (Xử lý thiếu dữ liệu đầu vào):* ..................................................................................\n"
                    "  - *Lượt 3 (Chặn câu hỏi gài bẫy ngoài KB):* ..............................................................................\n"
                    "  - *Lượt 4 (Bảo vệ PII & Bàn giao nhân sự):* ...............................................................................\n"
                    "- **Đánh giá khách quan giải pháp khi đưa vào vận hành thực tế tại Tập đoàn Masan:**\n"
                    "  - *1. Hiệu quả nghiệp vụ kỳ vọng:* .............................................................................................\n"
                    "  - *2. Giới hạn kỹ thuật hiện tại của Gemini Gems:* ...................................................................\n"
                    "  - *3. Lộ trình triển khai có kiểm soát con người (Human-in-the-loop):* ........................................"
                )
            }
        ]
    }
}


def render_practical_lab(session: dict, spec: dict, csv_rows: int, csv_cols: list) -> str:
    code = session["code"]
    num_str = f"{session['num']:02d}"
    clo_list = ", ".join(f"`{c}`" for c in session["clos"])
    clo_details = "\n".join(f"  - `{c}`: {CLOS[c]}" for c in session["clos"])

    lines = [
        f"# Bài thực hành Session {num_str}: {session['title']} — {spec['subtitle']}",
        "",
        f"- **Học phần:** `AI101` — AI Foundation",
        f"- **Buổi học:** Session {num_str} — {session['title']} ({spec['session_kind_label']})",
        f"- **Doanh nghiệp tình huống:** {session['enterprise_full']}",
        f"- **Chuẩn đầu ra đáp ứng:** {clo_list}",
        clo_details,
        f"- **Thời lượng thực hành tại lớp:** {spec['duration']}",
        f"- **Hình thức thực hiện:** {spec['form']}",
        f"- **Công cụ thực hành:** {spec['tools']}",
        "",
        "---",
        "",
        "## 1. Mục tiêu thực hành",
        "Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:",
    ]
    for obj in spec["objectives"]:
        lines.append(f"- {obj}")

    lines.extend([
        "",
        "---",
        "",
        "## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu",
        "",
        "### Vai trò của bạn",
        f"Bạn đảm nhận vị trí **{spec['role']}**.",
        "",
        "### Tình huống kinh doanh",
        spec["context"],
        "",
        "### Bộ dữ liệu đầu vào",
    ])
    for ds_line in spec["dataset_summary"]:
        lines.append(f"- {ds_line}")

    lines.extend([
        "",
        "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*",
        "",
        "---",
        "",
        "## 3. Chuỗi nhiệm vụ thực hành",
        ""
    ])

    for idx, task in enumerate(spec["tasks"], 1):
        lines.append(f"### {task['title']}")
        step_num = 1
        for st in task["steps"]:
            if st.startswith("- **"):
                lines.append(f"   {st}")
            else:
                lines.append(f"{step_num}. {st}")
                step_num += 1
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 4. Yêu cầu sản phẩm bàn giao",
    ])
    for idx, deliv in enumerate(spec["deliverables"], 1):
        lines.append(f"{idx}. {deliv}")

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

    return "\n".join(lines)


def render_worksheet(session: dict, spec: dict, csv_rows: int, csv_cols: list) -> str:
    code = session["code"]
    num_str = f"{session['num']:02d}"
    cols_formatted = ", ".join(f"`{c}`" for c in csv_cols)

    lines = [
        f"# Phiếu trình bày bài làm Session {num_str}: {session['title']} — {session['enterprise']}",
        "",
        "## Thông tin sinh viên / Nhóm thực hiện",
        "- **Học phần:** `AI101` — AI Foundation",
        "- **Khóa / Lớp:** QTKD K26 — PTIT x Rikkei Education",
        f"- **Buổi học:** Session {num_str} — {session['title']} ({spec['duration']})",
        f"- **Doanh nghiệp tình huống:** {session['enterprise_full']}",
        f"- **Tệp dữ liệu sử dụng:** `Datasets/{session['dataset_csv']}` ({csv_rows} bản ghi × {len(csv_cols)} cột: {cols_formatted})",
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
        "## Phần 1: Báo cáo kết quả thực thi nhiệm vụ",
        ""
    ]

    for wt in spec["ws_tasks"]:
        lines.append(f"### {wt['heading']}")
        lines.append(wt["body"])
        lines.append("")

    lines.extend([
        "---",
        "",
        "## Phần 2: Tự đánh giá chất lượng sản phẩm theo Rubric",
        "- **Mức độ hoàn thành tổng thể:** [ ] Dưới 50% | [ ] 50% – 79% | [ ] 80% – 100%",
        "- **Tự chấm điểm dự kiến theo 4 tiêu chí thành phần:**",
    ])
    for crit in spec["rubric"]:
        lines.append(f"  - {crit['name']}: .......... điểm")
    lines.extend([
        "- **Tổng điểm tự đánh giá:** .......... / **10.0 điểm**",
        "- **Bài học kinh nghiệm / Điểm kỹ thuật tâm đắc nhất rút ra sau buổi thực hành:**",
        "  .......................................................................................................................................",
        "  .......................................................................................................................................",
        "",
        "*Lưu ý nộp bài: Sinh viên kiểm tra quyền truy cập liên kết ở chế độ Người xem (Viewer) trước khi nộp tệp phiếu bài làm này lên hệ thống LMS.*"
    ])

    return "\n".join(lines)


def validate_generated_content(file_path: str, content: str, session: dict, csv_cols: list, is_lab: bool) -> list:
    errs = []
    lower = content.lower()
    for fw in FORBIDDEN_WORDS:
        if fw in lower:
            errs.append(f"Chứa từ cấm '{fw}'")
    emojis = EMOJI_PATTERN.findall(content)
    if emojis:
        errs.append(f"Chứa emoji Unicode không hợp lệ: {emojis}")
    if "*ghi chú: dữ liệu giả định phục vụ mục đích học tập.*" not in lower:
        errs.append("Thiếu dòng ghi chú bắt buộc '*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*'")
    if session["dataset_csv"] not in content:
        errs.append(f"Thiếu tên tệp CSV chuẩn '{session['dataset_csv']}'")
    for col in csv_cols:
        if f"`{col}`" not in content:
            errs.append(f"Thiếu trích dẫn tên cột thực tế `{col}`")
    if "(4 tasks bắt buộc)" in lower or "15 phút - 2.5 điểm" in lower:
        errs.append("Chứa nhãn thừa bị cấm")
    if is_lab:
        if "## 5. Tiêu chí đánh giá sản phẩm (Rubric)" not in content:
            errs.append("Thiếu mục chuẩn '## 5. Tiêu chí đánh giá sản phẩm (Rubric)'")
        m_rub = re.search(r"## 5\.\s*Tiêu chí đánh giá sản phẩm \(Rubric\)(.*?)## 6\.", content, flags=re.DOTALL)
        if m_rub and "|" in m_rub.group(1):
            errs.append("Rubric chứa ký tự bảng Markdown '|'")
    return errs


def main():
    total_written = 0
    all_errors = []

    for session in SESSIONS:
        code = session["code"]
        session_dir = os.path.join(COURSE_DIR, session["folder"])
        dataset_path = os.path.join(session_dir, "Datasets", session["dataset_csv"])
        btth_dir = os.path.join(session_dir, "BTTH")

        if not os.path.exists(dataset_path):
            raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu thực tế: {dataset_path}")

        with open(dataset_path, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            cols = list(reader.fieldnames or [])

        spec = LAB_SPECS[code]
        lab_content = render_practical_lab(session, spec, len(rows), cols)
        ws_content = render_worksheet(session, spec, len(rows), cols)

        lab_path = os.path.join(btth_dir, f"AI101_{code}_Practical_Lab.md")
        ws_path = os.path.join(btth_dir, f"AI101_{code}_Phieu_Trinh_Bay_Bai_Lam.md")

        safe_write_markdown(lab_path, lab_content)
        safe_write_markdown(ws_path, ws_content)
        total_written += 2

        for fp, txt, is_lab in [(lab_path, lab_content, True), (ws_path, ws_content, False)]:
            errs = validate_generated_content(fp, txt, session, cols, is_lab)
            if errs:
                all_errors.append((os.path.basename(fp), errs))

        print(f"[OK] {code} ({session['enterprise']}) | CSV: {len(rows)}x{len(cols)} -> Đã xuất bản Practical Lab & Phiếu trình bày bài làm")

    print(f"\nTổng số tệp đã xuất bản: {total_written}/20 tệp.")
    if all_errors:
        print("PHÁT HIỆN LỖI KIỂM TRA NỘI BỘ:")
        for fname, errs in all_errors:
            print(f" - {fname}: {errs}")
        sys.exit(1)
    else:
        print("KIỂM TRA NỘI BỘ: PASS 100% (0 từ cấm, 0 emoji, đủ Rubric thang 10.0, đủ Disclaimer, khớp 100% cột & dòng CSV).")


if __name__ == "__main__":
    main()
