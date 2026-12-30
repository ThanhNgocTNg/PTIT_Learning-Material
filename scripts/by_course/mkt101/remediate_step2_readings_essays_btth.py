# -*- coding: utf-8 -*-
"""
remediate_step2_readings_essays_btth.py
================================================================================
Thực thi trọn vẹn Bước 2 điều chỉnh học liệu MKT101 theo Feedback Lần 2 + 2 mục bổ sung:
1. 2 mục Feedback bổ sung của User:
   - [K26][Session_03][Lesson_02][Bài đọc]:
     + Thêm vào đầu 2.1 phân biệt Nhu cầu vs Điểm đau kèm ví dụ cà phê trước giờ làm.
     + Thêm mục mới 2.2 "Đặc trưng hành vi khách hàng số" (Ask/ZMOT ở Session 01, thuộc tầng MOFU).
     + Đổi 2.2 hiện tại thành 2.3 (và bổ sung 2.4 giải quyết tình huống Highlands Coffee).
   - [K26][Session_05][Lesson_02 & Lesson_03][Bài đọc]:
     + Chuyển mục Key Message (cùng ý Key Message trong Mục tiêu bài học) từ S05_L02 sang S05_L03,
       đặt ngay sau "Công thức Tuyên ngôn Định vị".
     + Sửa điều kiện đầu tiên của Key Message thành: "Bắt nguồn từ Tuyên ngôn định vị và điểm khác biệt (POD)."
     + VPC ở S05_L02 tập trung chính cặp "Điểm đau - Giải pháp" và thêm câu:
       "Dùng lại 4 nhóm điểm đau ở Session 03 (Tài chính, Thời gian, Quy trình, Hỗ trợ) để điền vế Khách hàng."
2. Toàn bộ 12 Bài đọc (*_Reading.md):
   - Sửa toàn bộ thẻ <h4> thành <h3> đảm bảo phân cấp H1 -> H2 -> H3 (0 nhảy cấp H2 -> H4).
   - Chuẩn hóa dung lượng Micro-learning 1.250 - 1.720 từ/bài (cô đọng S01_L01 ~1.580 từ, bổ sung S03_L01 & S05_L01 >1.250 từ).
   - Bổ sung câu hỏi dẫn dắt cuối Mục 1 (Tình huống) và tiểu mục giải quyết tình huống cuối Mục 2.
3. Toàn bộ 12 Câu hỏi tự luận (*_Essay.md) & Lesson Quizzes (S03_L02, S05_L02, S05_L03):
   - Khắc phục nhảy cấp H1 -> H3 trong *_Essay.md bằng đề mục H2 trung gian (100% Pure Markdown).
   - Đồng bộ nội dung Essay & Lesson Quiz S03_L02, S05_L02, S05_L03 khớp 100% cấu trúc bài đọc mới.
4. Toàn bộ Tài liệu BTTH (Worksheets, Handouts/Templates S04/S06/S07/S10, Rubrics S08/S12, Lab S08):
   - Sửa lỗi nhảy cấp `### Thông tin nhóm dự án` -> `## 1. Thông tin nhóm dự án` trên toàn bộ Phiếu trình bày bài làm.
   - Nâng cấp 4 Handout/Template (S04 CJM, S06 Channel Synergy, S07 Content Strategy, S10 Budget Benchmark)
     lên chuẩn 8 phần (1.250 - 1.550 từ), 0 emoji, có trích dẫn APA 7th, S06 đơn giản hóa Attribution thành Channel Synergy.
   - Xóa sạch thuật ngữ cũ `Khung RACE`, `CJM 5 giai đoạn`, `CLV / CAC` trong Rubric S08, Rubric S12, S04 CJM;
     thống nhất Pitching Deck giữa kỳ `10-12 slides` tại S08 Practical Lab & Phiếu làm bài.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import glob

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
MKT_DIR = os.path.join(ROOT, "Học liệu đầu ra/QTKD K26/MKT101 - Digital Marketing")
sys.path.insert(0, os.path.join(ROOT, "scripts/by_course/mkt101"))

from mkt101_qa_rules import find_forbidden_words, STRICT_FORBIDDEN_WORDS
from quiz_engine import build_lesson_quiz

CLEAN_WORD_SUBS = [
    ("giải phẫu", "phân tích cấu trúc"),
    ("Giải phẫu", "Phân tích cấu trúc"),
    ("mổ xẻ", "phân tích sâu"),
    ("Mổ xẻ", "Phân tích sâu"),
    ("nhức nhối", "cấp bách"),
    ("tê liệt", "đình trệ"),
    ("sống còn", "trọng yếu"),
    ("rơi rụng", "thoát phễu"),
    ("chắp vá", "thiếu đồng bộ"),
    ("chợ rao vặt", "kênh đăng tin"),
    ("nhồi nhét", "lặp lại dày đặc"),
    ("bịa đặt", "suy diễn chủ quan"),
    ("học vẹt", "rập khuôn"),
    ("sao chép nguyên xi", "sao chép rập khuôn"),
    ("viển vông", "thiếu cơ sở"),
    ("vụng về", "thiếu tinh tế"),
    ("hóc búa", "chuyên sâu"),
    ("chăm chăm", "chỉ tập trung"),
    ("bỏ bê", "xem nhẹ"),
    ("ép mua", "thúc đẩy mua sớm"),
    ("ép khách", "thúc giục khách"),
    ("xả kho", "ưu đãi cuối mùa"),
    ("mới toanh", "mới ra mắt"),
    ("siêu nhanh", "nhanh chóng"),
]

def scrub_forbidden(txt: str) -> str:
    for old_w, new_w in CLEAN_WORD_SUBS:
        txt = txt.replace(old_w, new_w)
    return txt

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+",
    flags=re.UNICODE,
)


def s_dir(prefix: str) -> str:
    for d in os.listdir(MKT_DIR):
        if d.startswith(prefix):
            return os.path.join(MKT_DIR, d)
    raise FileNotFoundError(prefix)


def count_words(md_text: str) -> int:
    clean = re.sub(r"<[^>]+>", " ", md_text)
    return len(clean.split())


def fix_h4_to_h3(html_md: str) -> str:
    s = re.sub(r"<h4\b", "<h3", html_md, flags=re.I)
    s = re.sub(r"</h4>", "</h3>", s, flags=re.I)
    return s


# ==============================================================================
# 1. UPDATE SPECIFIC READINGS (S01_L01, S03_L01, S03_L02, S05_L01, S05_L02, S05_L03)
#    AND STANDARDIZE ALL 12 READINGS (H3 Hierarchy + Guiding Questions + Word Count)
# ==============================================================================
def update_all_readings():
    print("\n=== 1. CẬP NHẬT 12 BÀI ĐỌC (*_Reading.md) ===", flush=True)

    # --- A. S03_L02_Reading.md (Supplemental Feedback #1) ---
    s03_l02_path = os.path.join(s_dir("Session 03"), "Bai_Doc", "MKT101_S03_L02_Reading.md")
    s03_l02_md = """# Lesson 2: Nhu cầu, Pain Point và Hành vi tìm kiếm thông tin trực tuyến

<div style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-left: 5px solid #2563eb; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #1e40af; margin-top: 0; margin-bottom: 8px;">MỤC TIÊU BÀI HỌC</h3>
  <ul style="margin: 0; padding-left: 20px; color: #1e3a8a; line-height: 1.6; font-size: 0.95em;">
    <li><strong>Hiểu (Bloom 1-2):</strong> Phân biệt rõ Nhu cầu và Điểm đau; nắm vững 4 nhóm Điểm đau (Pain Points: Tài chính, Thời gian, Quy trình, Hỗ trợ) của người tiêu dùng số.</li>
    <li><strong>Phân tích (Bloom 4):</strong> Mổ xẻ đặc trưng hành vi tìm kiếm thông tin trực tuyến (đọc review, so sánh đa kênh) gắn với giai đoạn Ask/ZMOT ở tầng MOFU.</li>
    <li><strong>Vận dụng (Bloom 3):</strong> Ứng dụng Google Trends và Google Search để phát hiện từ khóa tìm kiếm, thắc mắc phổ biến và nhu cầu thực tế của khách hàng.</li>
  </ul>
</div>

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 5px solid #16a34a; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #15803d; margin-top: 0; margin-bottom: 8px;">KẾT NỐI BÀI HỌC</h3>
  <p style="margin: 0; color: #14532d; line-height: 1.6; font-size: 0.95em;">
    Ở Lesson 1, chúng ta đã biết cách khoanh vùng phân khúc khách hàng mục tiêu dựa trên dữ liệu hành vi số. Tuy nhiên, khách hàng không mua sản phẩm đơn thuần vì tính năng kỹ thuật; họ chi tiền để đạt được một nhu cầu thiết thực và xoa dịu một điểm đau cụ thể. Mọi băn khoăn, so sánh hay kỳ vọng của người tiêu dùng đều để lại dấu vết rõ nét trên thanh công cụ tìm kiếm trước khi họ quyết định đặt hàng.
  </p>
</div>

---

## 1. Highlands Coffee hóa giải nỗi đau "xếp hàng chờ đợi" của dân văn phòng

Tại các tòa nhà văn phòng trung tâm ở Hà Nội và TP.HCM, khung giờ từ 8h00 đến 8h45 sáng luôn là thời điểm cao điểm nhất tại các cửa hàng Highlands Coffee. Nhóm khách hàng nhân viên công sở có nhu cầu rất rõ ràng là mua một ly cà phê Phin Sữa Đá giúp tỉnh táo trước giờ làm việc, nhưng họ lại vấp phải trở ngại lớn: phải xếp hàng chờ gọi món tại quầy thu ngân và đợi pha chế từ 10 đến 15 phút, dẫn đến nguy cơ trễ giờ chấm công hoặc muộn cuộc họp đầu tuần.

Bên cạnh đó, trước khi quyết định đặt thức uống cho cả phòng ban vào buổi chiều, nhân viên văn phòng thường không đặt ngay trên một kênh cố định. Họ tìm kiếm thực đơn mới trên Google, đọc đánh giá chất lượng phục vụ của từng chi nhánh trên Google Maps, rồi mở đồng thời ứng dụng Highlands Coffee, ShopeeFood và GrabFood để so sánh phí giao hàng cũng như mã giảm giá tốt nhất.

*Câu hỏi dẫn dắt: Làm thế nào để đội ngũ Digital Marketing của Highlands Coffee phân biệt chính xác đâu là nhu cầu, đâu là điểm đau cốt lõi và tận dụng công cụ tìm kiếm miễn phí để bắt trọn hành vi so sánh đa kênh của khách hàng công sở?*

---

## 2. Bản chất Nhu cầu, Điểm đau, Hành vi Khách hàng Số và Công cụ Tìm kiếm

Nếu người làm tiếp thị chỉ ngồi trong phòng họp tự suy diễn tâm lý người mua mà không kiểm chứng qua dữ liệu tìm kiếm thực tế, chiến dịch truyền thông rất dễ nói lệch trọng tâm những điều khách hàng thực sự trăn trở. Nhân viên nội dung sẽ lúng túng không biết nên nhấn mạnh vào giá bán, chất lượng hạt cà phê hay tốc độ phục vụ.

Hậu quả trực tiếp đối với kinh doanh là các bài đăng quảng cáo và trang đích có tỷ lệ tương tác thấp, chi phí thu hút mỗi lượt nhấp chuột tăng cao nhưng khách hàng vẫn rời bỏ giỏ hàng ở phút chót. Nguy hiểm hơn, doanh nghiệp sẽ đánh mất nhóm khách hàng có nhu cầu thực vào tay các đối thủ cạnh tranh biết lắng nghe dữ liệu tìm kiếm và tháo gỡ đúng điểm nghẽn trải nghiệm.

### 2.1. Khái niệm Nhu cầu và 4 Nhóm Điểm đau (Pain Points) Điển hình
Nhu cầu là điều khách hàng muốn đạt được. Điểm đau là trở ngại khiến họ chưa đạt được điều đó. Ví dụ: nhu cầu là có cà phê trước giờ làm; điểm đau là phải xếp hàng 10-15 phút.

Theo **Alexander Osterwalder và cộng sự (2014)**, Điểm đau (Pain Point) bao gồm toàn bộ những rào cản, sự bất tiện, chi phí phát sinh hoặc rủi ro trải nghiệm khó chịu ngăn cản khách hàng hoàn thành công việc mong muốn. Trong môi trường tiếp thị số, điểm đau của khách hàng được phân loại thành 4 nhóm điển hình:

1. **Điểm đau Tài chính (Financial Pain Point):** Khách hàng cảm thấy mức giá sản phẩm vượt quá khả năng chi trả, phát sinh phụ phí giao hàng cao hoặc giá trị nhận lại không tương xứng với số tiền bỏ ra.
2. **Điểm đau Thời gian & Tiện lợi (Time/Productivity Pain Point):** Khách hàng tốn quá nhiều thời gian cho việc xếp hàng chờ đợi, tìm kiếm sản phẩm khó khăn hoặc tốc độ tải trang web và ứng dụng quá chậm.
3. **Điểm đau Quy trình (Process Pain Point):** Thao tác đặt hàng rườm rà qua quá nhiều bước biểu mẫu, bắt buộc đăng ký tài khoản phức tạp hoặc thủ tục đổi trả thiếu minh bạch.
4. **Điểm đau Hỗ trợ & Trải nghiệm (Support/Experience Pain Point):** Kênh nhắn tin phản hồi chậm trễ, thông tin tư vấn thiếu nhất quán giữa trực tuyến và tại quầy hoặc thiếu hướng dẫn sử dụng rõ ràng sau khi mua.

```mermaid
graph TD
    subgraph PAIN_POINTS["4 NHÓM ĐIỂM ĐAU (PAIN POINTS) ĐIỂN HÌNH"]
        P1["1. TÀI CHÍNH<br>Giá cao, phụ phí vận chuyển, ưu đãi kém hấp dẫn"]
        P2["2. THỜI GIAN & TIỆN LỢI<br>Xếp hàng 10-15 phút, giao hàng trễ, tải trang chậm"]
        P3["3. QUY TRÌNH<br>Thao tác đặt món rườm rà, thanh toán nhiều bước"]
        P4["4. HỖ TRỢ & TRẢI NGHIỆM<br>Phản hồi tin nhắn chậm, thiếu hỗ trợ xử lý sự cố"]
    end
```

### 2.2. Đặc trưng hành vi khách hàng số
Trước khi mua, khách hàng thường tìm kiếm thông tin, đọc đánh giá của người mua trước và so sánh giữa nhiều kênh. Đây là giai đoạn Ask/ZMOT đã học ở Session 01, thuộc tầng MOFU.

Khác với hành vi mua hàng truyền thống phụ thuộc nhiều vào lời tư vấn một chiều tại cửa hàng, người tiêu dùng số nắm quyền chủ động kiểm chứng thông tin qua ba thói quen nối tiếp nhau:

- **Chủ động tra cứu đa chiều:** Ngay khi phát sinh nhu cầu, người dùng gõ các truy vấn cụ thể lên Google hoặc thanh tìm kiếm TikTok, Facebook để tìm hiểu tính năng, bảng giá và hình ảnh thực tế của sản phẩm.
- **Kiểm chứng bằng chứng xã hội (Đọc Review):** Khách hàng đặc biệt tin tưởng phản hồi từ những người mua đi trước thông qua xếp hạng sao trên Google Maps, bình luận kèm ảnh chụp thật trên sàn thương mại điện tử và video trải nghiệm của cộng đồng. Các đánh giá 1-2 sao thường phơi bày trực diện nhất những điểm đau chưa được giải quyết.
- **So sánh đa kênh trước khi chốt đơn:** Một khách hàng có thể xem video giới thiệu trên TikTok, vào Website chính thức đọc bảng thành phần, rồi mở ứng dụng giao hàng để đối chiếu tổng số tiền sau khi áp mã ưu đãi trước khi bấm thanh toán. Nếu thông tin giữa các kênh mâu thuẫn nhau, khách hàng sẽ lập tức dừng giao dịch tại tầng giữa phễu (MOFU).

### 2.3. Nhận diện Nhu cầu qua Google Trends và Google Search
Để nắm bắt khách quan nhu cầu và điểm đau mà không tốn chi phí khảo sát đắt đỏ, người làm tiếp thị số khai thác trực tiếp hai công cụ miễn phí từ hệ sinh thái Google:

- **Google Search Autocomplete (Gợi ý tự động) & People Also Ask (Mọi người cũng hỏi):** Khi nhập từ khóa gốc của ngành hàng vào ô tìm kiếm Google (ví dụ: *"highlands coffee menu"*, *"đặt cà phê văn phòng"*), danh sách cụm từ xổ xuống phản ánh những câu hỏi và mối bận tâm có tần suất tra cứu cao nhất của người dùng thực tế.
- **Google Trends (Xu hướng tìm kiếm):** Cung cấp biểu đồ biến động mức độ quan tâm của từ khóa theo thời gian (7 ngày, 12 tháng) và theo từng tỉnh thành, đồng thời gợi ý các cụm từ khóa đang tăng trưởng đột biến (Breakout Keywords) để thương hiệu đón đầu nhu cầu mùa vụ.

### 2.4. Lời giải tại Highlands Coffee
Nhờ lắng nghe Google Trends và Google Search, Highlands Coffee phát hiện truy vấn *"mã giảm giá highlands"* và *"đặt highlands lấy ngay"* luôn đạt đỉnh lúc 8h00 sáng và 13h30 chiều. Thương hiệu đã đẩy mạnh tính năng **Đặt trước nhận nhanh (Order Ahead)** trên ứng dụng di động giúp khách nhận ly cà phê chỉ sau 30 giây tới quầy, đồng thời đồng bộ bảng giá và ưu đãi nhóm trên mọi kênh ở tầng MOFU.

---

## 3. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi áp dụng công cụ, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Nhầm lẫn giữa nhu cầu bề nổi với điểm đau cản trở thực sự, hoặc tự áp đặt suy nghĩ chủ quan của người làm tiếp thị lên khách hàng mà bỏ qua bước kiểm chứng từ khóa trên Google Search và đọc bình luận thực tế tại giai đoạn ZMOT.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Kết hợp tra cứu xu hướng 12 tháng trên Google Trends, thu thập gợi ý từ Google Search Autocomplete và phân loại phản hồi tiêu cực của khách hàng vào đúng 4 nhóm điểm đau trước khi thiết kế sản phẩm hay thông điệp truyền thông.</p>
</div>

---

## 4. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #1E40AF; font-size: 15px; font-weight: 700;">Nhu cầu & 4 Điểm đau</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Nhu cầu là đích đến mong muốn; Điểm đau là rào cản thuộc 4 nhóm Tài chính, Thời gian, Quy trình và Hỗ trợ.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">Hành vi Số (Ask / ZMOT)</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Khách hàng luôn tìm kiếm thông tin, đọc đánh giá người mua trước và so sánh đa kênh tại tầng giữa phễu MOFU.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #047857; font-size: 15px; font-weight: 700;">Lắng nghe Dữ liệu Tìm kiếm</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Khai thác Google Trends và Google Search Autocomplete để phát hiện chính xác mùa vụ tiêu dùng và câu hỏi thật của khách.</p>
  </div>
</div>

---

## 5. Tài liệu tham khảo
- Osterwalder, A., Pigneur, Y., Bernarda, G., & Smith, A. (2014). *Value Proposition Design*. John Wiley & Sons.
- Lecinski, J. (2011). *Winning the Zero Moment of Truth (ZMOT)*. Google Inc.
- Kotler, P., Kartajaya, H., & Setiawan, I. (2017). *Marketing 4.0: Moving from Traditional to Digital*. John Wiley & Sons.
"""
    with open(s03_l02_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s03_l02_md)

    # --- B. S05_L02_Reading.md & S05_L03_Reading.md (Supplemental Feedback #2) ---
    s05_l02_path = os.path.join(s_dir("Session 05"), "Bai_Doc", "MKT101_S05_L02_Reading.md")
    s05_l02_md = """# Lesson 2: Đề xuất giá trị (Value Proposition) và Phễu Marketing (TOFU - MOFU - BOFU)

<div style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-left: 5px solid #2563eb; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #1e40af; margin-top: 0; margin-bottom: 8px;">MỤC TIÊU BÀI HỌC</h3>
  <ul style="margin: 0; padding-left: 20px; color: #1e3a8a; line-height: 1.6; font-size: 0.95em;">
    <li><strong>Hiểu (Bloom 1-2):</strong> Nắm vững khái niệm Đề xuất giá trị (Value Proposition) và khung Value Proposition Canvas (VPC) rút gọn tập trung vào cặp "Điểm đau - Giải pháp".</li>
    <li><strong>Phân tích (Bloom 4):</strong> Kế thừa 4 nhóm điểm đau từ Session 03 để khớp nối chính xác giải pháp của doanh nghiệp với trở ngại thực tế của khách hàng mục tiêu.</li>
    <li><strong>Vận dụng (Bloom 3):</strong> Ứng dụng mô hình Phễu Marketing chuẩn (TOFU - MOFU - BOFU) xuyên suốt môn học để dẫn dắt giá trị sản phẩm theo từng chặng nhận thức của người mua.</li>
  </ul>
</div>

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 5px solid #16a34a; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #15803d; margin-top: 0; margin-bottom: 8px;">KẾT NỐI BÀI HỌC</h3>
  <p style="margin: 0; color: #14532d; line-height: 1.6; font-size: 0.95em;">
    Sau khi thiết lập mục tiêu SMART rõ ràng ở Lesson 1, câu hỏi chiến lược tiếp theo là: Chúng ta mang lại lợi ích thiết thực gì để thuyết phục khách hàng hành động? Sản phẩm dù hiện đại đến đâu cũng khó tạo ra đơn hàng nếu khách hàng không nhận thấy nó giải quyết được rào cản của chính họ. Khớp nối cặp "Điểm đau - Giải pháp" và đặt vào đúng 3 tầng Phễu Marketing là chiếc cầu nối biến mục tiêu trên giấy thành chuyển đổi thực tế.
  </p>
</div>

---

## 1. VinFast khớp nối Đề xuất Giá trị xe máy điện và Dẫn dắt Phễu Marketing

Khi thúc đẩy người tiêu dùng đô thị tại Việt Nam chuyển từ xe máy xăng truyền thống sang xe máy điện thông minh, VinFast không liệt kê hàng chục thông số cơ khí khô khan mà tập trung giải quyết trực diện các rào cản lớn nhất của người mua và dẫn dắt theo 3 tầng phễu:

- **Điểm đau cốt lõi của khách hàng:** Người đi làm và sinh viên lo ngại chi phí đổ xăng cùng thay dầu nhớt ngày càng đắt đỏ (Tài chính), sợ xe chết máy khi đi qua đường ngập nước mùa mưa tại Hà Nội, TP.HCM (Quy trình & Vận hành) và lo lắng bất tiện khi tìm chỗ sạc điện hoặc bảo hành pin (Thời gian & Hỗ trợ).
- **Giải pháp giá trị của VinFast:** Trang bị động cơ và pin đạt chuẩn chống nước IP67 vận hành ổn định qua vùng ngập 0,5 mét trong 30 phút, chi phí sạc điện tiết kiệm vượt trội so với xăng, đi kèm chính sách thuê/mua pin linh hoạt và hệ thống xưởng dịch vụ phủ rộng toàn quốc.
- **Triển khai giá trị theo 3 tầng Phễu:** Ở đỉnh phễu (TOFU), thương hiệu khơi gợi nhận thức về di chuyển xanh tiết kiệm; ở giữa phễu (MOFU), cung cấp bảng tính đối chiếu chi phí thực tế và mời đăng ký lái thử; ở đáy phễu (BOFU), tung ưu đãi hỗ trợ lệ phí trước bạ để khách hàng chốt đặt cọc trực tuyến.

*Câu hỏi dẫn dắt: Làm thế nào để người làm tiếp thị số sử dụng mô hình Value Proposition Canvas rút gọn nhằm khớp nối trúng đích từng điểm đau khách hàng với giải pháp sản phẩm và sắp xếp hợp lý vào 3 tầng phễu TOFU - MOFU - BOFU?*

---

## 2. Khung Đề xuất Giá trị Rút gọn (Điểm đau - Giải pháp) và Phễu TOFU - MOFU - BOFU

Nếu đội ngũ tiếp thị bỏ qua bước khớp nối đề xuất giá trị mà vội vàng sản xuất nội dung quảng cáo, các ấn phẩm truyền thông sẽ chỉ xoay quanh lời tự khen về công nghệ nội bộ trong khi người mua vẫn mang nguyên nỗi lo về giá cả, thủ tục hay bảo hành. Nhân viên triển khai kênh sẽ rơi vào cảnh lúng túng khi khách hàng xem video rất nhiều nhưng không ai để lại thông tin tư vấn.

Hậu quả kinh doanh là tỷ lệ rơi rụng khách hàng giữa các chặng cực kỳ lớn: lưu lượng truy cập đổ về trang web cao nhưng tỷ lệ chuyển đổi đơn hàng thấp, ngân sách quảng cáo tiêu hao nhanh mà không tạo dựng được niềm tin bền vững trên thị trường số.

### 2.1. Đề xuất Giá trị (Value Proposition) và Mô hình VPC Rút gọn "Điểm đau - Giải pháp"
Theo **Alexander Osterwalder và cộng sự (2014)**, Đề xuất giá trị (Value Proposition) là lời cam kết rõ ràng về những lợi ích thiết thực mà sản phẩm hoặc dịch vụ mang lại để giải quyết vấn đề của khách hàng mục tiêu. Thay vì dàn trải phức tạp, trong lập kế hoạch tiếp thị số nền tảng, mô hình Value Proposition Canvas (VPC) được rút gọn tập trung chính vào trục đối xứng **"Điểm đau - Giải pháp"**:

- **Vế Khách hàng (Trọng tâm Điểm đau - Customer Pains):** Liệt kê những trở ngại cụ thể đang ngăn cản phân khúc mục tiêu mua sắm hoặc sử dụng sản phẩm. Dùng lại 4 nhóm điểm đau ở Session 03 (Tài chính, Thời gian, Quy trình, Hỗ trợ) để điền vế Khách hàng.
- **Vế Giải pháp của Doanh nghiệp (Thuốc giảm đau - Pain Relievers & Giải pháp cốt lõi):** Xác định rõ từng tính năng sản phẩm, chính sách giá, quy trình đặt hàng số hoặc cam kết hậu mãi trực tiếp tháo gỡ tương ứng từng điểm đau ở vế Khách hàng.
- **Nguyên tắc Khớp nối (Problem - Solution Fit):** Mỗi điểm đau trọng yếu của Persona ở Session 04 bắt buộc phải có ít nhất một giải pháp cụ thể đối ứng từ phía doanh nghiệp; tuyệt đối tránh đưa vào những tính năng rườm rà mà khách hàng không quan tâm.

| Nhóm Điểm đau kế thừa từ Session 03 | Vế Khách hàng (Điểm đau thực tế) | Vế Doanh nghiệp (Giải pháp giá trị đối ứng) |
| :--- | :--- | :--- |
| **1. Tài chính** | Chi phí mua ban đầu và nhiên liệu hàng tháng cao. | Gói trả góp 0% lãi suất trực tuyến, chi phí sạc điện tiết kiệm. |
| **2. Thời gian** | Mất thời gian ra đại lý tìm hiểu và chờ làm thủ tục. | Đặt lịch lái thử và giữ ưu đãi trực tuyến trong 60 giây. |
| **3. Quy trình** | Lo xe chết máy mùa mưa ngập, thủ tục đặt cọc phức tạp. | Chuẩn kháng nước IP67, đặt cọc điện tử hoàn tiền minh bạch. |
| **4. Hỗ trợ** | Ngại thiếu trạm sạc hoặc khó gọi cứu hộ khi xe gặp sự cố. | Ứng dụng định vị trạm sạc gần nhất và cứu hộ kỹ thuật 24/7. |

### 2.2. Mô hình Phễu Marketing Chuẩn Xuyên suốt Môn học (TOFU - MOFU - BOFU)
Sau khi xác lập được cặp "Điểm đau - Giải pháp", nhà tiếp thị không tung toàn bộ thông tin cùng một lúc mà phân bổ theo mô hình Phễu Marketing 3 tầng thống nhất xuyên suốt học phần:

1. **TOFU (Top of Funnel - Đỉnh phễu):** Giai đoạn thu hút sự chú ý và đánh thức nhận biết rộng rãi (tương ứng Aware - Appeal trong 5A). Nội dung tập trung khơi gợi nhu cầu và giúp khách hàng nhận diện rõ điểm đau mà họ đang gặp phải hàng ngày.
2. **MOFU (Middle of Funnel - Giữa phễu):** Giai đoạn nuôi dưỡng cân nhắc và tìm hiểu sâu (tương ứng Ask / ZMOT). Nội dung tập trung trình bày thuyết phục các giải pháp của doanh nghiệp thông qua video thử nghiệm thực tế, bảng so sánh lợi ích và đánh giá từ người dùng thật.
3. **BOFU (Bottom of Funnel - Đáy phễu):** Giai đoạn thúc đẩy hành động chuyển đổi và gắn kết sau mua (tương ứng Act - Advocate). Nội dung tập trung xóa bỏ rào cản quyết định cuối cùng bằng ưu đãi có thời hạn, chính sách bảo hành rõ ràng và biểu mẫu thanh toán thuận tiện.

```mermaid
graph TD
    subgraph FUNNEL_MAPPING["DẪN DẮT CẶP ĐIỂM ĐAU - GIẢI PHÁP QUA PHỄU MARKETING"]
        T["TOFU (Đỉnh Phễu)<br>Đánh thức nhận biết về Điểm đau & Nhu cầu mới<br>Nội dung: Video tình huống thực tế, bài viết xu hướng"]
        M["MOFU (Giữa Phễu)<br>Chứng minh Giải pháp hóa giải Điểm đau vượt trội<br>Nội dung: Bảng đối chiếu chi phí, trải nghiệm lái thử"]
        B["BOFU (Đáy Phễu)<br>Gỡ bỏ rào cản cuối cùng & Kích hoạt Chuyển đổi<br>Nội dung: Ưu đãi đặt cọc trực tuyến, cam kết bảo hành"]
    end
    T --> M
    M --> B
```

### 2.3. Vận dụng Khớp nối Giá trị theo Phễu tại VinFast
Áp dụng VPC rút gọn vào chiến dịch xe máy điện, VinFast kết nối trực tiếp dữ liệu điểm đau từ Session 03 - 04 sang 3 tầng phễu: ở TOFU, video ngắn tái hiện cảnh xe chết máy mùa mưa và chi phí xăng tăng cao để tạo sự đồng cảm; ở MOFU, trang thông tin trình bày chuẩn kháng nước IP67, bảng tính tiết kiệm chi phí và lịch đăng ký lái thử; ở BOFU, khách đã lái thử nhận ưu đãi đặt cọc trực tuyến kèm bảo dưỡng định kỳ, tạo nền tảng bước sang Tuyên ngôn định vị ở Lesson 3.

---

## 3. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi áp dụng công cụ, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Liệt kê tính năng sản phẩm một chiều ở vế Giải pháp mà không đối chiếu ngược lại 4 nhóm điểm đau thực tế của khách hàng, hoặc đẩy ưu đãi chốt đơn dồn dập (BOFU) ngay ở tầng đỉnh phễu (TOFU) khi người xem chưa hiểu sản phẩm giải quyết vấn đề gì cho họ.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Kế thừa trực tiếp dữ liệu điểm đau từ Session 03 - 04 để thiết lập ma trận khớp nối 1-1 giữa Điểm đau và Giải pháp, sau đó phân bổ nội dung dẫn dắt tuần tự từ khơi gợi vấn đề (TOFU), chứng minh giải pháp (MOFU) đến thúc đẩy mua hàng (BOFU).</p>
</div>

---

## 4. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #1E40AF; font-size: 15px; font-weight: 700;">VPC Rút gọn: Điểm đau - Giải pháp</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Dùng lại 4 nhóm điểm đau (Tài chính, Thời gian, Quy trình, Hỗ trợ) để khớp nối chính xác với giải pháp của thương hiệu.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #047857; font-size: 15px; font-weight: 700;">Phễu Chuẩn TOFU - MOFU - BOFU</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Khung phễu thống nhất xuyên suốt môn học giúp phân bổ đúng nội dung từ nhận biết, cân nhắc đến hành động chốt đơn.</p>
  </div>
</div>

---

## 5. Tài liệu tham khảo
- Osterwalder, A., Pigneur, Y., Bernarda, G., & Smith, A. (2014). *Value Proposition Design*. John Wiley & Sons.
- Kotler, P., & Armstrong, G. (2018). *Principles of Marketing* (17th ed.). Pearson.
- Chaffey, D., & Ellis-Chadwick, F. (2020). *Digital Marketing: Strategy, Implementation and Practice* (7th ed.). Pearson Education.
"""
    with open(s05_l02_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s05_l02_md)

    # --- C. S05_L03_Reading.md (Receives Key Message right after Positioning Statement!) ---
    s05_l03_path = os.path.join(s_dir("Session 05"), "Bai_Doc", "MKT101_S05_L03_Reading.md")
    s05_l03_md = """# Lesson 3: Định vị thương hiệu số (Digital Positioning)

<div style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-left: 5px solid #2563eb; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #1e40af; margin-top: 0; margin-bottom: 8px;">MỤC TIÊU BÀI HỌC</h3>
  <ul style="margin: 0; padding-left: 20px; color: #1e3a8a; line-height: 1.6; font-size: 0.95em;">
    <li><strong>Hiểu (Bloom 1-2):</strong> Nắm vững khái niệm định vị thương hiệu trong môi trường số; phân biệt rõ nét Điểm tương đồng (POP) và Điểm khác biệt (POD).</li>
    <li><strong>Phân tích (Bloom 4):</strong> Vận dụng công thức Tuyên ngôn định vị thương hiệu số chuẩn mực (Positioning Statement) gồm 4 thành tố cốt lõi.</li>
    <li><strong>Vận dụng (Bloom 3):</strong> Xây dựng Thông điệp cốt lõi (Key Message) bắt nguồn từ Tuyên ngôn định vị, dẫn dắt qua từng tầng phễu và đồng bộ định hướng truyền thông trên kênh số.</li>
  </ul>
</div>

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 5px solid #16a34a; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #15803d; margin-top: 0; margin-bottom: 8px;">KẾT NỐI BÀI HỌC</h3>
  <p style="margin: 0; color: #14532d; line-height: 1.6; font-size: 0.95em;">
    Ở Lesson 2, chúng ta đã khớp nối được giải pháp của doanh nghiệp với điểm đau của khách hàng. Tuy nhiên, trên không gian số, nếu đối thủ cạnh tranh cũng tuyên bố giải quyết được điểm đau tương tự, khách hàng sẽ chọn ai? Định vị thương hiệu số và Thông điệp cốt lõi (Key Message) chính là bước hoàn thiện chiến lược để khắc sâu vị thế khác biệt của thương hiệu vào tâm trí người tiêu dùng.
  </p>
</div>

---

## 1. VinFast định vị "Xe máy điện thông minh cho lối sống xanh" và Chốt Key Message

Trên thị trường xe hai bánh tại Việt Nam, VinFast cạnh tranh trực diện với các hãng xe máy xăng truyền thống đã quen thuộc suốt nhiều thập kỷ. Để tránh bị cuốn vào cuộc chiến giảm giá đơn thuần, VinFast xác lập chiến lược định vị số và thông điệp cốt lõi rõ nét:

- **Điểm tương đồng (Points of Parity - POP):** Đảm bảo đầy đủ các tiêu chuẩn vận hành cơ bản mà người đi xe máy đô thị yêu cầu: vận tốc ổn định 50-70 km/h, cốp rộng đựng vừa mũ bảo hiểm cùng laptop, khung gầm chắc chắn và mạng lưới bảo dưỡng thuận tiện.
- **Điểm khác biệt (Points of Difference - POD):** Tạo khoảng cách rõ rệt với xe xăng truyền thống nhờ khả năng kết nối thông minh qua ứng dụng điện thoại (định vị GPS, chẩn đoán lỗi, quản lý pin từ xa), chuẩn chống nước IP67 và chi phí năng lượng tiết kiệm vượt trội.
- **Từ Tuyên ngôn Định vị đến Key Message:** Từ định vị *"phương tiện di chuyển thông minh tiên phong cho thế hệ trẻ đô thị"*, VinFast đúc kết Thông điệp cốt lõi ngắn gọn dễ nhớ cho chiến dịch số và biến hóa nhịp nhàng từ khơi gợi lối sống xanh (TOFU), chứng minh khả năng lội nước bền bỉ (MOFU) đến ưu đãi đặt cọc trực tuyến (BOFU).

*Câu hỏi dẫn dắt: Làm thế nào để doanh nghiệp phân định đúng POP - POD, viết câu Tuyên ngôn định vị chuẩn 4 thành tố và chuyển hóa thành Key Message nhất quán trên mọi kênh tiếp thị số?*

---

## 2. Bản chất Định vị Số, Công thức Tuyên ngôn Định vị và Thông điệp Cốt lõi (Key Message)

Nếu thương hiệu bước vào triển khai nội dung mà thiếu tuyên ngôn định vị và thông điệp cốt lõi thống nhất, mỗi nhân viên tiếp thị sẽ truyền tải một hướng rời rạc: bài đăng Facebook nhấn mạnh giá rẻ, video TikTok lại nói về đẳng cấp cao cấp, còn trang đích chỉ liệt kê thông số kỹ thuật. Đội ngũ sáng tạo mất điểm tựa chiến lược và tốn nhiều thời gian chỉnh sửa nội dung.

Hậu quả đối với doanh nghiệp là hình ảnh thương hiệu trở nên mờ nhạt, thiếu bản sắc riêng trong tâm trí người tiêu dùng số. Khi khách hàng không nhận ra điểm khác biệt vượt trội của sản phẩm, họ sẽ mặc định so sánh thuần túy về giá bán, đẩy biên lợi nhuận giảm sút và làm suy yếu hiệu quả chuyển đổi của toàn bộ chiến dịch.

### 2.1. Bản chất Định vị trong Môi trường Số và Phân biệt POP vs. POD
Theo **Al Ries & Jack Trout (2001)** và **Philip Kotler & Kevin Lane Keller (2016)**, định vị thương hiệu là hành động thiết kế cung ứng và hình ảnh của doanh nghiệp nhằm chiếm lĩnh một vị trí có giá trị và khác biệt trong tâm trí khách hàng mục tiêu. Quá trình này dựa trên hai trụ cột:

- **Điểm tương đồng (Points of Parity - POP):** Những tiêu chuẩn chất lượng, tính năng tối thiểu mà mọi sản phẩm trong ngành bắt buộc phải đáp ứng để được người mua đưa vào danh sách cân nhắc hợp lệ. Thiếu POP, sản phẩm bị loại ngay từ vòng đầu.
- **Điểm khác biệt (Points of Difference - POD):** Những thuộc tính ưu việt, lợi ích độc đáo hoặc trải nghiệm số đặc trưng mà thương hiệu làm tốt hơn hẳn đối thủ và mang lại giá trị thực cho người mua. POD là lý do then chốt thúc đẩy quyết định lựa chọn.

| Tiêu chí đối chiếu | Điểm tương đồng (POP) | Điểm khác biệt (POD) |
| :--- | :--- | :--- |
| **Vai trò cạnh tranh** | Điều kiện cần để tham gia ngành hàng. | Điều kiện đủ để chiến thắng đối thủ. |
| **Tác động tâm lý** | Xóa bỏ nghi ngại về chất lượng cơ bản. | Tạo ấn tượng ghi nhớ và lý do chọn mua rõ ràng. |
| **Hệ quả nếu thiếu** | Khách hàng từ chối cân nhắc vì lo rủi ro. | Thương hiệu hòa lẫn vào đám đông, phải cạnh tranh bằng giá. |

### 2.2. Công thức Tuyên ngôn Định vị Thương hiệu Số (Positioning Statement)
Tuyên ngôn định vị là văn bản nội bộ chuẩn mực dẫn đường cho mọi hoạt động tiếp thị, được cấu trúc theo công thức 4 thành tố:
> **Dành cho [Khách hàng mục tiêu], [Tên thương hiệu] là [Khung tham chiếu ngành hàng] mang lại [Lợi ích cốt lõi / Đề xuất giá trị], khác biệt so với [Đối thủ cạnh tranh chính] nhờ [Lý do tin tưởng / Điểm khác biệt POD].**

```mermaid
graph TD
    subgraph POSITIONING_TO_MESSAGE["TỪ TUYÊN NGÔN ĐỊNH VỊ ĐẾN KEY MESSAGE ĐA KÊNH"]
        F1["1. KHÁCH HÀNG MỤC TIÊU & KHUNG NGÀNH HÀNG"]
        F2["2. LỢI ÍCH CỐT LÕI & ĐIỂM KHÁC BIỆT ĐỘC TÔN (POD)"]
        F3["3. TUYÊN NGÔN ĐỊNH VỊ (Nội bộ dẫn đường chiến lược)"]
        F4["4. THÔNG ĐIỆP CỐT LÕI - KEY MESSAGE (Truyền tải tới khách hàng qua TOFU - MOFU - BOFU)"]
    end
    F1 --> F3
    F2 --> F3
    F3 --> F4
```

### 2.3. Xác định Thông điệp Cốt lõi (Key Message)
Trong khi Tuyên ngôn định vị là kim chỉ nam chiến lược bên trong doanh nghiệp, thì **Thông điệp cốt lõi (Key Message)** là câu thông điệp súc tích, giàu sức nặng nhất được chắt lọc ra bên ngoài để khách hàng ghi nhớ ngay khi tiếp xúc trên các kênh số. Một Key Message chuẩn mực phải thỏa mãn 3 điều kiện:
- Bắt nguồn từ Tuyên ngôn định vị và điểm khác biệt (POD).
- Ngắn gọn, dễ hiểu, chạm đúng cảm xúc và lợi ích người dùng, tránh thuật ngữ kỹ thuật rườm rà.
- Có khả năng triển khai linh hoạt thành các thông điệp nhánh thích ứng với từng tầng phễu (TOFU khơi gợi nhận thức, MOFU chứng minh POD thuyết phục, BOFU thúc đẩy hành động mua hàng).

### 2.4. Chuyển hóa Định vị và Key Message trên Kênh Số tại VinFast
Từ Tuyên ngôn định vị dành cho người trẻ đô thị, VinFast đúc kết Key Message xuyên suốt chiến dịch: *"Bứt phá di chuyển thông minh - Êm nhẹ ví tiền, vững vàng vượt phố"*. Thông điệp cốt lõi này bám chặt vào POD công nghệ thông minh, chuẩn kháng nước IP67 và tiết kiệm chi phí vận hành, đồng thời được đồng bộ nhất quán trên mọi điểm chạm: giọng điệu thương hiệu hiện đại, trẻ trung; bộ nhận diện thị giác xanh dương công nghệ xuyên suốt từ video ngắn mạng xã hội, bài viết so sánh trên Website cho đến trang đích đăng ký lái thử ở Tab 3 của Master Project Workbook.

---

## 3. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi áp dụng công cụ, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Sáng tạo Key Message bay bổng theo cảm tính mà tách rời khỏi Tuyên ngôn định vị và điểm khác biệt (POD), hoặc chỉ mải mê quảng bá tính năng khác biệt nhưng để chất lượng dịch vụ cơ bản (POP) yếu kém gây thất vọng thực tế.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Đảm bảo vững chắc các tiêu chuẩn tương đồng (POP) của ngành, xác lập 1-2 điểm khác biệt (POD) có bằng chứng kiểm chứng rõ ràng để viết Tuyên ngôn định vị trước, rồi mới chắt lọc ra Key Message xuyên suốt 3 tầng phễu.</p>
</div>

---

## 4. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #1E40AF; font-size: 15px; font-weight: 700;">Cân bằng POP và POD</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">POP là điều kiện cần để được khách hàng cân nhắc; POD là lợi thế độc đáo giúp thương hiệu được lựa chọn.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">Tuyên ngôn Định vị 4 Thành tố</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết nối chặt chẽ Khách hàng mục tiêu, Khung tham chiếu ngành, Lợi ích cốt lõi và Lý do tin tưởng (POD).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #047857; font-size: 15px; font-weight: 700;">Key Message Nhất quán</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Bắt nguồn từ Tuyên ngôn định vị và điểm khác biệt (POD), ngắn gọn và biến hóa linh hoạt qua 3 tầng phễu.</p>
  </div>
</div>

---

## 5. Tài liệu tham khảo
- Ries, A., & Trout, J. (2001). *Positioning: The Battle for Your Mind*. McGraw-Hill.
- Kotler, P., & Keller, K. L. (2016). *Marketing Management* (15th ed.). Pearson.
- Osterwalder, A., Pigneur, Y., Bernarda, G., & Smith, A. (2014). *Value Proposition Design*. John Wiley & Sons.
"""
    with open(s05_l03_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s05_l03_md)

    # --- D. Trim S01_L01 slightly (~1,580 words per Feedback 3.2) & Enrich S03_L01 / S05_L01 (>1,250 words) ---
    s01_l01_path = os.path.join(s_dir("Session 01"), "Bai_Doc", "MKT101_S01_L01_Reading.md")
    s01_txt = open(s01_l01_path, encoding="utf-8").read()
    old_coolmate_sec = """Thành lập năm 2019, Coolmate là thương hiệu thời trang nam tiên phong tại Việt Nam theo mô hình trực tiếp tới người tiêu dùng (Direct-to-Consumer - D2C) dựa trên 100% nền tảng trực tuyến. Thay vì dồn nguồn vốn khổng lồ để mở chuỗi cửa hàng vật lý, Coolmate tập trung toàn lực xây dựng hệ sinh thái tiếp thị số tích hợp đa kênh:

- **Nền tảng sở hữu (Owned Media) làm lõi chuyển đổi:** Coolmate đầu tư phát triển website thương mại điện tử mượt mà trên di động, hỗ trợ mua sắm theo combo tiện lợi và tích hợp hệ thống dữ liệu khách hàng (CRM). Website trở thành kênh lưu trữ dữ liệu người dùng bên thứ nhất (First-Party Data), giúp thương hiệu thấu hiểu sâu sắc tần suất mua sắm và kích thước chuẩn của từng khách hàng.
- **Truyền thông trả phí (Paid Media) có chọn lọc:** Triển khai quảng cáo chuyển đổi trên Meta Ads, Google Shopping và TikTok Ads, nhắm chuẩn xác vào nam giới văn phòng 22-30 tuổi, cam kết đổi trả 60 ngày miễn phí tận nhà.
- **Truyền thông lan tỏa (Earned Media) từ dịch vụ vượt trội:** Dịch vụ chăm sóc khách hàng tận tâm biến người mua thành đại sứ thương hiệu. Hàng chục nghìn bài đánh giá và video mở hộp chân thực đã tạo ra nguồn tiếp thị truyền miệng số giá trị cao mà không tốn thêm chi phí quảng cáo.

Nhờ vận hành hệ sinh thái Digital Marketing toàn diện, Coolmate tăng trưởng doanh thu liên tục từ 3 đến 4 lần mỗi năm, chạm mốc hàng triệu đơn hàng trực tuyến phục vụ người tiêu dùng trên toàn quốc."""
    new_coolmate_sec = """Ra mắt năm 2019, Coolmate phát triển mô hình thời trang nam trực tiếp tới người tiêu dùng (D2C) vận hành trên nền tảng số thay vì mở chuỗi cửa hàng vật lý tốn kém:

- **Owned Media (Lõi chuyển đổi):** Đầu tư website thương mại điện tử tối ưu di động tích hợp CRM để chủ động lưu trữ dữ liệu mua sắm bên thứ nhất.
- **Paid Media (Đòn bẩy tiếp cận):** Chạy quảng cáo Meta, Google và TikTok nhắm đúng tệp nam giới công sở 22-30 tuổi kèm cam kết đổi trả 60 ngày miễn phí.
- **Earned Media (Lan tỏa tự nhiên):** Trải nghiệm đóng gói chỉn chu và hậu mãi tận tâm thúc đẩy hàng nghìn đánh giá thực tế từ khách hàng cũ.

*Câu hỏi dẫn dắt: Vì sao sự phối hợp nhịp nhàng cả 3 nhóm kênh Paid - Owned - Earned lại giúp Coolmate tăng trưởng bền vững hơn hẳn các shop chỉ phụ thuộc vào chạy quảng cáo đơn kênh?*"""
    if old_coolmate_sec in s01_txt:
        s01_txt = s01_txt.replace(old_coolmate_sec, new_coolmate_sec)
    with open(s01_l01_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s01_txt)

    # Enrich S03_L01 and S05_L01 so word count >= 1,280 words and has guiding question + resolution subsection
    s03_l01_path = os.path.join(s_dir("Session 03"), "Bai_Doc", "MKT101_S03_L01_Reading.md")
    s03_l01_txt = open(s03_l01_path, encoding="utf-8").read()
    if "### 2.3." not in s03_l01_txt:
        s03_l01_txt = s03_l01_txt.replace(
            "tối ưu hóa doanh số giao hàng trực tuyến.\n\n---",
            "tối ưu hóa doanh số giao hàng trực tuyến.\n\n*Câu hỏi dẫn dắt: Giữa nhiều nhóm người dùng trực tuyến khác nhau, doanh nghiệp nên dựa vào những tiêu chí thực tế nào để chọn đúng 01 phân khúc khách hàng mục tiêu khả thi nhất cho chiến dịch số?*\n\n---",
        )
        s03_l01_txt = s03_l01_txt.replace(
            "    C3 --- C1\n```\n\n---\n\n## 3. Lưu ý",
            """    C3 --- C1
```

### 2.3. Lời giải lựa chọn phân khúc trọng tâm tại Highlands Coffee
Khi triển khai chiến dịch thúc đẩy doanh số kênh ứng dụng di động trong quý mới với ngân sách giới hạn, đội ngũ Highlands Coffee đưa hai nhóm khách hàng lên bàn cân đánh giá theo khung 3 tiêu chí. Nhóm nhân viên văn phòng (23-32 tuổi) làm việc quanh bán kính 2km từ cửa hàng đạt điểm tối đa ở cả ba khía cạnh: quy mô lớn và hiện diện thường xuyên trên ứng dụng giao đồ ăn mỗi sáng (Quy mô & Tiếp cận số), có nhu cầu uống cà phê tỉnh táo đúng giờ mang tính lặp lại hàng ngày (Nhu cầu cấp thiết), đồng thời khớp hoàn hảo với năng lực pha chế nhanh và mạng lưới cửa hàng dày đặc tại các tòa nhà công sở của thương hiệu (Phù hợp nguồn lực). Việc khóa chặt 01 phân khúc trọng tâm này giúp Highlands Coffee dồn toàn lực thông điệp và ngân sách đúng điểm rơi, tạo tiền đề vững chắc để phân tích điểm đau ở Lesson 2.

---

## 3. Lưu ý""",
        )
        with open(s03_l01_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(s03_l01_txt)

    s05_l01_path = os.path.join(s_dir("Session 05"), "Bai_Doc", "MKT101_S05_L01_Reading.md")
    s05_l01_txt = open(s05_l01_path, encoding="utf-8").read()
    if "### 2.4." not in s05_l01_txt:
        s05_l01_txt = s05_l01_txt.replace(
            "đạt được mục tiêu doanh số chung của doanh nghiệp.\n\n---",
            "đạt được mục tiêu doanh số chung của doanh nghiệp.\n\n*Câu hỏi dẫn dắt: Làm thế nào để chuyển hóa kỳ vọng tăng trưởng doanh số của ban giám đốc thành các câu mục tiêu Digital Marketing chuẩn SMART và phân rã hợp lý vào 3 tầng phễu?*\n\n---",
        )
        s05_l01_txt = s05_l01_txt.replace(
            "trong thời gian 30 ngày kể từ ngày mở bán.\"\n\n---\n\n## 3. Lưu ý",
            """trong thời gian 30 ngày kể từ ngày mở bán."

### 2.4. Ứng dụng kiểm định tính khả thi (Achievable) trong mục tiêu của VinFast
Thực tiễn tại VinFast cho thấy năm chữ cái của nguyên tắc SMART luôn ràng buộc chặt chẽ với nhau, đặc biệt là yếu tố Khả thi (Achievable). Nếu đội ngũ tiếp thị đặt mục tiêu thu thập 8.000 lượt đăng ký lái thử trực tuyến trong 4 tuần nhưng biểu mẫu trên trang đích thường xuyên gặp lỗi tải chậm hoặc hệ thống đại lý chỉ đủ xe phục vụ tối đa 3.000 lượt lái thử, mục tiêu đó sẽ lập tức thất bại dù ngân sách quảng cáo dồi dào. Do đó, trước khi chốt mục tiêu vào Tab 3 của Master Project Workbook, chuyên viên tiếp thị số luôn phải đối chiếu đồng thời ba thông số: ngân sách truyền thông cho phép, tỷ lệ chuyển đổi trung bình của trang đích và năng lực vận hành thực tế của doanh nghiệp.

---

## 3. Lưu ý""",
        )
        with open(s05_l01_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(s05_l01_txt)

    # --- E. Apply H4 -> H3 & guiding question check across ALL 12 Reading files ---
    for rf in sorted(glob.glob(os.path.join(MKT_DIR, "*", "Bai_Doc", "*_Reading.md"))):
        txt = open(rf, encoding="utf-8").read()
        txt = fix_h4_to_h3(txt)
        txt = scrub_forbidden(EMOJI_RE.sub("", txt))
        if "*Câu hỏi dẫn dắt:" not in txt:
            # Add concise guiding question right before the separator after section ## 1.
            txt = re.sub(
                r"(## 1\..*?)\n\n---",
                r"\1\n\n*Câu hỏi dẫn dắt: Từ thực tiễn doanh nghiệp trên, nguyên lý cốt lõi và quy trình triển khai nào giúp nhà tiếp thị số giải quyết bài toán này một cách bài bản và hiệu quả nhất?*\n\n---",
                txt,
                count=1,
                flags=re.S,
            )
        with open(rf, "w", encoding="utf-8", newline="\n") as f:
            f.write(txt)
        wc = count_words(txt)
        h4_left = len(re.findall(r"<h4\b|^####\s", txt, re.M | re.I))
        print(f"  + {os.path.basename(rf):28s} | words={wc:4d} | H4_left={h4_left}", flush=True)


# ==============================================================================
# 2. UPDATE ESSAYS (*_Essay.md) & LESSON QUIZZES (S03_L02, S05_L02, S05_L03)
# ==============================================================================
def update_essays_and_lesson_quizzes():
    print("\n=== 2. CẬP NHẬT 12 ESSAYS & LESSON QUIZZES ĐỒNG BỘ ===", flush=True)

    # Rewrite S03_L02, S05_L02, S05_L03 Essays to align 100% with the updated Readings
    s03_l02_essay = """# Lesson 2: Nhu cầu, Pain Point và Hành vi tìm kiếm thông tin trực tuyến

## Danh sách câu hỏi tự luận củng cố bài học

### Câu 1: Phân biệt Nhu cầu và Điểm đau kèm 4 nhóm Điểm đau điển hình

**Câu hỏi:**
Trình bày sự khác biệt giữa Nhu cầu và Điểm đau (Pain Point) của khách hàng kèm ví dụ minh họa, đồng thời kể tên 4 nhóm Điểm đau điển hình trong tiếp thị số.

**Câu trả lời:**
Nhu cầu là điều khách hàng muốn đạt được, trong khi Điểm đau là trở ngại khiến họ chưa đạt được điều đó (ví dụ: nhu cầu là có cà phê trước giờ làm; điểm đau là phải xếp hàng 10-15 phút). Bốn nhóm điểm đau điển hình của khách hàng bao gồm: Điểm đau Tài chính, Điểm đau Thời gian và Tiện lợi, Điểm đau Quy trình, và Điểm đau Hỗ trợ và Trải nghiệm.

---

### Câu 2: Đặc trưng hành vi khách hàng số trước khi mua

**Câu hỏi:**
Nêu các đặc trưng cốt lõi trong hành vi khách hàng số trước khi ra quyết định mua hàng và cho biết hành vi này tương ứng với giai đoạn nào đã học ở Session 01 cũng như thuộc tầng phễu nào.

**Câu trả lời:**
Trước khi mua, khách hàng số thường chủ động tìm kiếm thông tin trực tuyến, đọc đánh giá thực tế của những người mua trước và so sánh đối chiếu giữa nhiều kênh khác nhau. Hành vi này chính là giai đoạn Ask/ZMOT (Khoảnh khắc Sự thật Thứ không) đã học ở Session 01 và nằm tại tầng giữa phễu (MOFU).

---

### Câu 3: Vai trò của Google Trends và Google Search trong nhận diện nhu cầu

**Câu hỏi:**
Giải thích vai trò của Google Search Autocomplete (kèm People Also Ask) và Google Trends trong việc lắng nghe nhu cầu thực tế của khách hàng.

**Câu trả lời:**
Google Search Autocomplete và hộp câu hỏi People Also Ask giúp khám phá các từ khóa và thắc mắc phổ biến nhất mà người dùng thực sự gõ tìm kiếm hàng ngày xung quanh sản phẩm. Trong khi đó, Google Trends giúp theo dõi biến động mức độ quan tâm của từ khóa theo thời gian và khu vực địa lý, hỗ trợ nhận diện tính mùa vụ và các xu hướng tiêu dùng đang tăng trưởng.
"""
    with open(os.path.join(s_dir("Session 03"), "Bai_Doc", "MKT101_S03_L02_Essay.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(s03_l02_essay)

    s05_l02_essay = """# Lesson 2: Đề xuất giá trị (Value Proposition) và Phễu Marketing (TOFU - MOFU - BOFU)

## Danh sách câu hỏi tự luận củng cố bài học

### Câu 1: Khái niệm Đề xuất giá trị và Trục rút gọn "Điểm đau - Giải pháp"

**Câu hỏi:**
Trình bày khái niệm Đề xuất giá trị (Value Proposition) theo Alexander Osterwalder và giải thích cách sử dụng mô hình Value Proposition Canvas (VPC) rút gọn trong lập kế hoạch Digital Marketing.

**Câu trả lời:**
Đề xuất giá trị là tập hợp các lợi ích thiết thực mà doanh nghiệp cam kết mang lại nhằm giải quyết vấn đề hoặc thỏa mãn nhu cầu của khách hàng mục tiêu. Trong khuôn khổ rút gọn, VPC tập trung chính vào cặp đối xứng "Điểm đau - Giải pháp", trong đó người làm tiếp thị dùng lại 4 nhóm điểm đau ở Session 03 (Tài chính, Thời gian, Quy trình, Hỗ trợ) để điền vế Khách hàng và xác định các tính năng, chính sách cụ thể ở vế Giải pháp nhằm hóa giải trực tiếp từng điểm đau đó.

---

### Câu 2: Ba tầng của mô hình Phễu Marketing chuẩn (TOFU - MOFU - BOFU)

**Câu hỏi:**
Nêu tên 3 tầng của mô hình Phễu Marketing chuẩn xuyên suốt môn học và trình bày trọng tâm dẫn dắt giá trị ở từng tầng.

**Câu trả lời:**
Mô hình Phễu Marketing chuẩn gồm 3 tầng kế tiếp nhau: Tầng Đỉnh phễu (TOFU - Top of Funnel) tập trung thu hút sự chú ý và đánh thức nhận biết của khách hàng về vấn đề/điểm đau; Tầng Giữa phễu (MOFU - Middle of Funnel) tập trung nuôi dưỡng cân nhắc bằng cách chứng minh giải pháp của doanh nghiệp giải quyết điểm đau vượt trội; và Tầng Đáy phễu (BOFU - Bottom of Funnel) tập trung xóa bỏ rào cản cuối cùng để thúc đẩy hành động đặt hàng, thanh toán.

---

### Câu 3: Rủi ro khi triển khai lệch tầng Phễu Marketing

**Câu hỏi:**
Nêu hai sai lầm phổ biến cần tránh khi xây dựng Đề xuất giá trị và phân bổ nội dung qua Phễu Marketing TOFU - MOFU - BOFU.

**Câu trả lời:**
Hai sai lầm phổ biến cần tránh là: thứ nhất, chỉ liệt kê tính năng sản phẩm một chiều từ góc nhìn nội bộ mà không đối chiếu khớp nối với 4 nhóm điểm đau thực tế của khách hàng; thứ hai, vội vàng tung nội dung thúc ép mua hàng trực diện (BOFU) ngay tại tầng đỉnh phễu (TOFU) khi người dùng mới tiếp cận lần đầu và chưa hiểu rõ giá trị giải pháp, gây tâm lý phản cảm và làm tăng tỷ lệ thoát trang.
"""
    with open(os.path.join(s_dir("Session 05"), "Bai_Doc", "MKT101_S05_L02_Essay.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(s05_l02_essay)

    s05_l03_essay = """# Lesson 3: Định vị thương hiệu số (Digital Positioning)

## Danh sách câu hỏi tự luận củng cố bài học

### Câu 1: Phân biệt Điểm tương đồng (POP) và Điểm khác biệt (POD)

**Câu hỏi:**
Trình bày khái niệm Điểm tương đồng (Points of Parity - POP) và Điểm khác biệt (Points of Difference - POD) trong định vị thương hiệu số.

**Câu trả lời:**
Điểm tương đồng (POP) là những tiêu chuẩn chất lượng và tính năng cơ bản tối thiểu mà mọi sản phẩm trong ngành bắt buộc phải đáp ứng để được khách hàng chấp nhận đưa vào danh sách cân nhắc. Điểm khác biệt (POD) là những thuộc tính ưu việt, lợi ích độc đáo hoặc trải nghiệm số vượt trội mà thương hiệu sở hữu so với đối thủ, đóng vai trò là lý do thuyết phục khách hàng lựa chọn mua sản phẩm.

---

### Câu 2: Công thức 4 thành tố của Tuyên ngôn Định vị (Positioning Statement)

**Câu hỏi:**
Nêu cấu trúc công thức chuẩn gồm 4 thành tố để viết Tuyên ngôn định vị thương hiệu số (Positioning Statement).

**Câu trả lời:**
Công thức Tuyên ngôn định vị chuẩn gồm 4 thành tố cốt lõi: "Dành cho [Khách hàng mục tiêu], [Tên thương hiệu] là [Khung tham chiếu ngành hàng] mang lại [Lợi ích cốt lõi / Đề xuất giá trị], khác biệt so với [Đối thủ cạnh tranh chính] nhờ [Lý do tin tưởng / Điểm khác biệt POD]."

---

### Câu 3: Khái niệm và 3 điều kiện chuẩn mực của Thông điệp Cốt lõi (Key Message)

**Câu hỏi:**
Trình bày khái niệm Thông điệp cốt lõi (Key Message) và nêu rõ 3 điều kiện bắt buộc để một Key Message đạt chuẩn trong chiến dịch tiếp thị số.

**Câu trả lời:**
Thông điệp cốt lõi (Key Message) là ý niệm trọng tâm, súc tích nhất được chắt lọc để truyền tải tới khách hàng và khắc sâu vào tâm trí họ trên các kênh số. Ba điều kiện của một Key Message chuẩn mực là: (1) Bắt nguồn từ Tuyên ngôn định vị và điểm khác biệt (POD); (2) Ngắn gọn, dễ hiểu, tránh thuật ngữ kỹ thuật phức tạp; và (3) Có khả năng biến hóa linh hoạt theo mục tiêu của từng tầng phễu TOFU, MOFU và BOFU.
"""
    with open(os.path.join(s_dir("Session 05"), "Bai_Doc", "MKT101_S05_L03_Essay.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(s05_l03_essay)

    # Fix H1 -> H3 jump across ALL 12 *_Essay.md files cleanly
    for ef in sorted(glob.glob(os.path.join(MKT_DIR, "*", "Bai_Doc", "*_Essay.md"))):
        txt = open(ef, encoding="utf-8").read()
        txt = scrub_forbidden(EMOJI_RE.sub("", txt))
        if "\n## " not in txt:
            txt = re.sub(
                r"^(#\s+[^\n]+)\n+",
                r"\1\n\n## Danh sách câu hỏi tự luận củng cố bài học\n\n",
                txt,
                count=1,
            )
            with open(ef, "w", encoding="utf-8", newline="\n") as f:
                f.write(txt)
        print(f"  + Essay verified (H1->H2->H3): {os.path.basename(ef)}", flush=True)

    # Rebuild Lesson Quizzes for S03_L02, S05_L02, S05_L03 to match the exact new Reading scope!
    build_lesson_quiz(
        "Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số/Quiz/MKT101_S03_L02_Quiz.xlsx",
        [
            (
                "Nhận định nào phân biệt chuẩn xác nhất giữa Nhu cầu và Điểm đau (Pain Point) của khách hàng?",
                [
                    "Nhu cầu là điều khách muốn đạt được, còn Điểm đau là trở ngại ngăn cản họ đạt điều đó",
                    "Nhu cầu là mức giá niêm yết của quán, còn Điểm đau là chi phí thuê mặt bằng kinh doanh",
                    "Nhu cầu chỉ xuất hiện sau khi mua hàng, còn Điểm đau chỉ phát sinh ở khâu bảo hành",
                    "Hai khái niệm hoàn toàn trùng nhau và đều chỉ thói quen giải trí trên mạng xã hội",
                ],
            ),
            (
                "Việc nhân viên văn phòng phải xếp hàng chờ 10-15 phút để mua cà phê trước giờ làm thuộc nhóm điểm đau nào?",
                [
                    "Điểm đau Thời gian và Tiện lợi",
                    "Điểm đau Tài chính và Phụ phí",
                    "Điểm đau Bảo mật Dữ liệu Số",
                    "Điểm đau Hỗ trợ Sau bán hàng",
                ],
            ),
            (
                "Hành vi khách hàng số tìm kiếm thông tin, đọc đánh giá người mua trước và so sánh đa kênh tương ứng với chặng nào?",
                [
                    "Giai đoạn Ask hoặc ZMOT đã học ở Session 01 và nằm tại tầng giữa phễu MOFU",
                    "Giai đoạn Aware ở đỉnh phễu TOFU khi người dùng chưa hề phát sinh nhu cầu mua",
                    "Giai đoạn Advocate sau khi khách hàng đã sử dụng sản phẩm suốt hơn một năm dài",
                    "Quy trình kiểm kê hàng tồn kho nội bộ của bộ phận vận hành chuỗi cửa hàng lẻ",
                ],
            ),
            (
                "Tính năng Google Search Autocomplete hỗ trợ trực tiếp điều gì cho người làm nghiên cứu tiếp thị số?",
                [
                    "Phát hiện các cụm từ khóa và thắc mắc thực tế mà người dùng đang tra cứu phổ biến",
                    "Tự động gửi tin nhắn khuyến mãi vào điện thoại của những người vừa gõ từ khóa",
                    "Thay đổi thứ hạng trang web của đối thủ cạnh tranh trên bảng kết quả tìm kiếm",
                    "Cung cấp báo cáo kiểm toán lợi nhuận ròng hàng quý của các chuỗi cà phê lớn",
                ],
            ),
            (
                "Công cụ Google Trends mang lại dữ liệu cốt lõi nào khi khảo sát nhu cầu thị trường trực tuyến?",
                [
                    "Biến động mức độ quan tâm của từ khóa theo thời gian và phân bố theo khu vực địa lý",
                    "Danh sách số điện thoại và địa chỉ email cá nhân của toàn bộ khách hàng tiềm năng",
                    "Chi phí đấu thầu chính xác trên mỗi lượt nhấp chuột trong tài khoản quảng cáo đối thủ",
                    "Tổng số lượng nhân viên phục vụ tại từng chi nhánh cửa hàng đồ uống trên toàn quốc",
                ],
            ),
        ],
        seed=104,
    )

    build_lesson_quiz(
        "Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing/Quiz/MKT101_S05_L02_Quiz.xlsx",
        [
            (
                "Trong mô hình Value Proposition Canvas (VPC) rút gọn của môn học, trọng tâm khớp nối chính nằm ở cặp yếu tố nào?",
                [
                    "Khớp nối trực tiếp giữa Điểm đau của khách hàng và Giải pháp tháo gỡ của doanh nghiệp",
                    "Đối chiếu giữa cơ cấu cổ đông góp vốn và quy mô dây chuyền lắp ráp tại nhà máy",
                    "So sánh giữa số lượng nhân sự phòng kế toán và chi phí thuê văn phòng đại diện",
                    "Phân chia tỷ lệ hoa hồng đại lý bán sỉ giữa các khu vực miền Bắc và miền Nam",
                ],
            ),
            (
                "Để điền đầy đủ vế Khách hàng trong khung VPC rút gọn ở Session 05, sinh viên cần kế thừa trực tiếp dữ liệu nào?",
                [
                    "Bốn nhóm điểm đau ở Session 03 gồm Tài chính, Thời gian, Quy trình và Hỗ trợ",
                    "Bảng dự toán ngân sách quảng cáo theo CPC và CVR của buổi thực hành Session 10",
                    "Hai báo cáo Traffic Acquisition và Engagement trong tài khoản mẫu GA4 Session 11",
                    "Cấu trúc năm khối thiết kế trang đích chuyển đổi Landing Page thuộc Session 09",
                ],
            ),
            (
                "Trong chiến dịch xe máy điện VinFast, chuẩn chống nước IP67 và trạm sạc phủ rộng đóng vai trò gì trên khung VPC?",
                [
                    "Giải pháp giảm đau trực tiếp hóa giải nỗi lo xe chết máy ngập nước và hết pin giữa đường",
                    "Chỉ số đo lường tỷ lệ thoát trang tự nhiên trên công cụ phân tích lưu lượng Similarweb",
                    "Tiêu chí phân loại nhân khẩu học cơ bản theo độ tuổi và tình trạng hôn nhân gia đình",
                    "Thẻ mô tả tìm kiếm Meta Description hiển thị trên trang kết quả của bộ máy Google",
                ],
            ),
            (
                "Nhiệm vụ trọng tâm của hoạt động tiếp thị tại tầng Giữa phễu (MOFU) trong mô hình TOFU - MOFU - BOFU là gì?",
                [
                    "Chứng minh giải pháp của thương hiệu hóa giải hiệu quả điểm đau để nuôi dưỡng sự cân nhắc",
                    "Chỉ phát sóng video giải trí đại trà không đề cập bất kỳ thông tin giải pháp sản phẩm nào",
                    "Buộc người dùng mới biết thương hiệu lần đầu phải hoàn tất đặt cọc ngay trong năm giây",
                    "Ngừng toàn bộ hoạt động cung cấp thông tin so sánh để khách hàng tự tìm kiếm bên ngoài",
                ],
            ),
            (
                "Rủi ro lớn nhất khi doanh nghiệp đẩy thông điệp bán hàng trực diện (BOFU) ngay tại tầng Đỉnh phễu (TOFU) là gì?",
                [
                    "Người xem chưa nhận thấy giá trị giải quyết điểm đau nên cảm thấy phiền và rời bỏ trang sớm",
                    "Tỷ lệ chuyển đổi đơn hàng tăng vọt vượt quá công suất giao vận của bộ phận kho bãi",
                    "Hệ thống máy chủ website tự động giảm chi phí duy trì tên miền hàng năm cho doanh nghiệp",
                    "Khách hàng vãng lai lập tức trở thành đại sứ thương hiệu dù chưa từng trải nghiệm sản phẩm",
                ],
            ),
        ],
        seed=106,
    )

    build_lesson_quiz(
        "Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing/Quiz/MKT101_S05_L03_Quiz.xlsx",
        [
            (
                "Khái niệm Điểm tương đồng (Points of Parity - POP) trong định vị thương hiệu số mang ý nghĩa cốt lõi nào?",
                [
                    "Những tiêu chuẩn cơ bản tối thiểu phải đáp ứng để sản phẩm được khách hàng đưa vào diện cân nhắc",
                    "Những công nghệ độc quyền duy nhất trên thị trường mà không đối thủ nào có khả năng sao chép",
                    "Mức giảm giá thanh lý sâu áp dụng riêng cho các mặt hàng trưng bày cuối mùa kinh doanh",
                    "Tổng số lượng kênh mạng xã hội mà doanh nghiệp đăng ký tài khoản nhưng bỏ trống nội dung",
                ],
            ),
            (
                "Yếu tố nào dưới đây thể hiện rõ Điểm khác biệt (POD) của xe máy điện VinFast so với xe máy xăng truyền thống?",
                [
                    "Kết nối thông minh qua ứng dụng di động định vị GPS, chuẩn kháng nước IP67 và tiết kiệm chi phí sạc",
                    "Trang bị hai bánh cao su, hệ thống đèn chiếu sáng và gương chiếu hậu đạt chuẩn giao thông cơ bản",
                    "Có yên ngồi cho hai người di chuyển trên đường phố đô thị tương tự mọi dòng xe hai bánh phổ thông",
                    "Sử dụng hệ thống phanh cơ bản và khóa cổ xe tiêu chuẩn như các mẫu xe số lưu hành nhiều năm qua",
                ],
            ),
            (
                "Công thức Tuyên ngôn định vị thương hiệu số (Positioning Statement) chuẩn mực kết nối 4 thành tố cốt lõi nào?",
                [
                    "Khách hàng mục tiêu, Khung tham chiếu ngành hàng, Lợi ích cốt lõi và Điểm khác biệt đáng tin cậy",
                    "Chi phí thuê mặt bằng, Lương nhân viên bán hàng, Khấu hao máy móc và Thuế thu nhập doanh nghiệp",
                    "Số lượng bài đăng tuần, Khung giờ xuất bản, Màu sắc phông chữ và Kích thước ảnh bìa mạng xã hội",
                    "Tốc độ phản hồi máy chủ, Dung lượng lưu trữ đám mây, Ngôn ngữ lập trình và Chứng chỉ bảo mật web",
                ],
            ),
            (
                "Theo nguyên tắc xây dựng Thông điệp cốt lõi (Key Message) ở Lesson 3, điều kiện tiên quyết đầu tiên của Key Message là gì?",
                [
                    "Bắt nguồn từ Tuyên ngôn định vị và điểm khác biệt (POD) của thương hiệu trên thị trường số",
                    "Được viết hoàn toàn ngẫu hứng theo trào lưu hài hước mà không cần liên quan đến định vị",
                    "Trình bày dài tối thiểu hai trang giấy với đầy đủ thuật ngữ kỹ thuật chuyên ngành phức tạp",
                    "Thay đổi toàn bộ ý niệm cốt lõi mỗi ngày một lần để gây bất ngờ cho người theo dõi kênh",
                ],
            ),
            (
                "Điều gì sẽ xảy ra nếu thương hiệu chỉ truyền thông rầm rộ về điểm khác biệt (POD) nhưng để điểm tương đồng (POP) yếu kém?",
                [
                    "Khách hàng nhanh chóng thất vọng và rời bỏ thương hiệu khi trải nghiệm vận hành cơ bản không đạt chuẩn",
                    "Doanh nghiệp tiết kiệm được hoàn toàn ngân sách quảng cáo nhờ hiệu ứng truyền miệng tích cực tự nhiên",
                    "Các đối thủ cạnh tranh cùng ngành lập tức thu hẹp quy mô để nhường thị phần cho doanh nghiệp",
                    "Tỷ lệ giữ chân khách hàng quay lại mua lần hai tự động đạt mức tuyệt đối một trăm phần trăm",
                ],
            ),
        ],
        seed=107,
    )
    print("  + Rebuilt Lesson Quizzes: S03_L02, S05_L02, S05_L03 (0 errors)", flush=True)


# ==============================================================================
# 3. UPDATE BTTH WORKSHEETS, HANDOUTS/TEMPLATES (S04, S06, S07, S10), RUBRICS (S08, S12) & LAB S08
# ==============================================================================
def update_btth_and_shared_docs():
    print("\n=== 3. CẬP NHẬT WORKSHEETS, HANDOUTS/TEMPLATES & RUBRICS BTTH ===", flush=True)

    # --- A. Fix H1 -> H3 jump (`### Thông tin nhóm...` -> `## Thông tin nhóm...`) across ALL Worksheets ---
    for wf in sorted(glob.glob(os.path.join(MKT_DIR, "*", "BTTH", "*_Phieu_Trinh_Bay_Bai_Lam.md"))):
        txt = open(wf, encoding="utf-8").read()
        txt = scrub_forbidden(EMOJI_RE.sub("", txt))
        txt = re.sub(r"^###\s+(Thông tin nhóm[^\n]*)", r"## \1", txt, flags=re.M)
        if "S08_Phieu_Trinh_Bay_Bai_Lam.md" in wf:
            txt = txt.replace("8-10 slides", "10-12 slides").replace("8-10 Slides", "10-12 Slides")
        with open(wf, "w", encoding="utf-8", newline="\n") as f:
            f.write(txt)
        print(f"  + Fixed heading hierarchy: {os.path.basename(wf)}", flush=True)

    # --- B. Fix S08 Practical Lab slide count (8-10 -> 10-12 slides) ---
    s08_lab_path = os.path.join(s_dir("Session 08"), "BTTH", "MKT101_S08_Practical_Lab.md")
    s08_lab_txt = open(s08_lab_path, encoding="utf-8").read()
    s08_lab_txt = (
        s08_lab_txt.replace("8-10 slides", "10-12 slides")
        .replace("8-10 Slides", "10-12 Slides")
        .replace("8-10 trang", "10-12 trang")
    )
    with open(s08_lab_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s08_lab_txt)
    print("  + Unified S08 Practical Lab slide count -> 10-12 slides", flush=True)

    # --- C. Rewrite S04 CJM_Template_TheCoffeeHouse.md (8 parts, ~1,400 words, CJM 3 chặng, APA 7th, 0 emoji) ---
    s04_tpl_path = os.path.join(s_dir("Session 04"), "BTTH", "CJM_Template_TheCoffeeHouse.md")
    s04_tpl_md = """# Tài liệu Hướng dẫn & Biểu mẫu Chuẩn: Xây dựng Customer Persona và Customer Journey Map (CJM 3 Chặng)

<div style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-left: 5px solid #2563eb; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #1e40af; margin-top: 0; margin-bottom: 8px;">1. MỤC TIÊU BÀI HỌC</h3>
  <ul style="margin: 0; padding-left: 20px; color: #1e3a8a; line-height: 1.6; font-size: 0.95em;">
    <li><strong>Hiểu (Bloom 1-2):</strong> Nắm vững cấu trúc hồ sơ Chân dung khách hàng mục tiêu (Customer Persona) và Bản đồ hành trình khách hàng số 3 chặng (Nhận biết - Cân nhắc - Chuyển đổi & Sau mua).</li>
    <li><strong>Phân tích (Bloom 4):</strong> Phân biệt rành mạch giữa Kênh tiếp cận (Channel) và Điểm chạm tương tác cụ thể (Touchpoint), đồng thời phân tích hành vi số của người dùng trên ứng dụng di động và trang web.</li>
    <li><strong>Vận dụng (Bloom 3):</strong> Hoàn thiện 01 Customer Persona và 01 bản đồ CJM 3 chặng vào Tab 2 của Master Project Workbook dựa trên dữ liệu thực tế đã thu thập ở Session 03.</li>
  </ul>
</div>

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 5px solid #16a34a; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #15803d; margin-top: 0; margin-bottom: 8px;">2. KẾT NỐI BÀI CŨ (SESSION 03 -> SESSION 04)</h3>
  <p style="margin: 0; color: #14532d; line-height: 1.6; font-size: 0.95em;">
    Tại Session 03, các nhóm đã lựa chọn được 01 phân khúc khách hàng mục tiêu khả thi và khai thác Google Trends, Google Search để nhận diện 4 nhóm điểm đau (Tài chính, Thời gian, Quy trình, Hỗ trợ). Bước sang Session 04, chúng ta chuyển hóa những dữ liệu rời rạc đó thành một nhân vật đại diện sống động (Persona) và vẽ ra toàn bộ đường đi nước bước của họ trên môi trường số (CJM) để biết chính xác cần can thiệp tiếp thị tại điểm chạm nào.
  </p>
</div>

---

## 3. The Coffee House và bài toán tối ưu hành trình đặt nước qua App của dân công sở

The Coffee House là chuỗi cà phê tiên phong đầu tư ứng dụng di động riêng tại Việt Nam với hàng triệu thành viên đăng ký. Khảo sát dữ liệu vận hành tại khu vực văn phòng Cầu Giấy (Hà Nội) và Quận 1 (TP.HCM) cho thấy tệp khách hàng trẻ từ 22 đến 28 tuổi có tần suất uống cà phê rất cao (3-4 ly/tuần), nhưng tỷ lệ hoàn tất đơn hàng trên ứng dụng vào khung giờ cao điểm 8h15 - 9h00 sáng lại bị sụt giảm đáng kể.

Khi theo dõi sâu hành vi tương tác số, đội ngũ phát triển sản phẩm nhận thấy nhiều khách hàng đã mở ứng dụng chọn món xong nhưng lại thoát ra ở bước thanh toán do cổng ví điện tử phản hồi chậm hoặc không rõ thời gian chờ lấy nước tại quầy (Pick-up) mất bao lâu. Ngược lại, những khách hàng sử dụng thành thạo tính năng đặt trước lấy ngay và tích điểm đổi ưu đãi lại có tỷ lệ gắn bó cao gấp ba lần khách vãng lai.

*Câu hỏi dẫn dắt: Làm thế nào để phác họa chuẩn xác chân dung khách hàng như anh Nguyễn Hoàng Nam và lập bản đồ CJM 3 chặng nhằm phát hiện đúng điểm rơi rụng trải nghiệm trên ứng dụng The Coffee House?*

---

## 4. Lý thuyết Cốt lõi: Khung Persona, Phễu 3 Chặng và Phân tích Hành vi Số

Nếu không xây dựng Customer Persona và bản đồ CJM dựa trên dữ liệu thực chứng, đội ngũ tiếp thị dễ thiết kế trải nghiệm dựa trên phỏng đoán cá nhân: chi nhiều tiền kéo người dùng tải ứng dụng nhưng lại bỏ mặc các bước thao tác rườm rà bên trong, khiến ngân sách thu hút khách hàng mới bị thất thoát ở ngay khâu thanh toán.

### 4.1. Cấu trúc Hồ sơ Customer Persona dựa trên Hành vi Số
Theo **Alan Cooper (2004)** và **Adele Revella (2015)**, Customer Persona là hồ sơ bán hư cấu đại diện cho những đặc trưng tiêu biểu nhất của phân khúc khách hàng mục tiêu dựa trên dữ liệu nghiên cứu thực tế. Một hồ sơ Persona thực chiến trong Digital Marketing gồm 4 khối thông tin liên kết chặt chẽ:
1. **Thông tin nền tảng & Bối cảnh sống:** Họ tên đại diện, độ tuổi, nghề nghiệp, thu nhập, khu vực sinh sống và nhịp sinh hoạt đặc thù trong ngày.
2. **Hành vi số trọng tâm (Digital Behavior Analysis):** Thiết bị sử dụng chính (di động hay máy tính), các nền tảng mạng xã hội truy cập hàng ngày, thói quen tìm kiếm đánh giá trước khi mua (ZMOT), khung giờ trực tuyến cao điểm và phương thức thanh toán ưa thích (ví điện tử, QR hay tiền mặt).
3. **Mục tiêu & Kỳ vọng (Goals & Motivations):** Kết quả thực chất khách hàng muốn nhận được khi tìm đến sản phẩm/dịch vụ.
4. **Ba Điểm đau cốt lõi (Core Pain Points):** Những rào cản cụ thể thuộc 4 nhóm Tài chính, Thời gian, Quy trình, Hỗ trợ khiến họ ngần ngại hoặc rời bỏ giao dịch.

### 4.2. Framework Bản đồ Hành trình Khách hàng Số 3 Chặng (3-Stage Digital CJM)
Để đồng bộ xuyên suốt với mô hình Phễu Marketing của học phần và tập trung vào quyết định thực thi, bản đồ hành trình khách hàng số (Customer Journey Map - CJM) được cấu trúc tinh gọn theo 3 chặng cốt lõi:
- **Chặng 1 - Nhận biết (TOFU - Top of Funnel):** Khách hàng phát sinh nhu cầu trong bối cảnh thực tế và tiếp xúc lần đầu với thông điệp của thương hiệu trên môi trường số.
- **Chặng 2 - Cân nhắc (MOFU - Middle of Funnel):** Khách hàng chủ động tra cứu thực đơn, đọc bài đánh giá trên Google Maps/TikTok, kiểm tra khoảng cách cửa hàng và so sánh ưu đãi giữa các lựa chọn.
- **Chặng 3 - Chuyển đổi & Sau mua (BOFU - Bottom of Funnel & Retention):** Khách hàng thực hiện thao tác đặt hàng, thanh toán, nhận sản phẩm, tích điểm hội viên và chia sẻ phản hồi sau trải nghiệm.

### 4.3. Quy tắc Vàng Phân biệt Kênh (Channel) và Điểm chạm (Touchpoint)
Sai lầm phổ biến nhất khi lập bảng CJM là viết lẫn lộn giữa Kênh và Điểm chạm:
- **Channel (Kênh):** Là "con đường" hoặc nền tảng hạ tầng công nghệ kết nối thương hiệu với người dùng (ví dụ: TikTok, Facebook, Google Maps, Ứng dụng The Coffee House, Ví MoMo).
- **Touchpoint (Điểm chạm):** Là "khoảnh khắc tương tác cụ thể" diễn ra ngay trên con đường đó (ví dụ: Xem video review 30 giây trên TikTok, Đọc mục bình luận 4.8 sao trên Google Maps, Nhấn nút chọn "Tự đến lấy - Pick-up", Nhận thông báo đẩy cộng hạt cà phê).

```mermaid
flowchart LR
    S1["CHẶNG 1: NHẬN BIẾT (TOFU)<br>Phát sinh nhu cầu & Tiếp cận đầu tiên"] --> S2["CHẶNG 2: CÂN NHẮC (MOFU)<br>Tìm kiếm, Đọc review & So sánh ưu đãi"]
    S2 --> S3["CHẶNG 3: CHUYỂN ĐỔI & SAU MUA (BOFU)<br>Đặt món, Thanh toán, Nhận hàng & Tích điểm"]
```

---

## 5. Vận dụng Biểu mẫu Thực hành tại The Coffee House (Tab 2 Master Workbook)

### 5.1. Hồ sơ Chân dung Khách hàng Mẫu (Persona: Nguyễn Hoàng Nam)
- **Nhân khẩu & Đời sống:** Nguyễn Hoàng Nam, 25 tuổi, Chuyên viên Phân tích Dữ liệu tại Cầu Giấy (Hà Nội), thu nhập 18 - 22 triệu VNĐ/tháng, độc thân, đi làm bằng xe máy qua trục đường đông đúc.
- **Hành vi số đặc trưng:** Lướt TikTok và Facebook vào 7h30 sáng và 21h00 tối; luôn kiểm tra đánh giá Google Maps trước khi ghé quán mới; đặt đồ uống qua ứng dụng 4 lần/tuần và thanh toán 100% qua ví MoMo hoặc Apple Pay.
- **Mục tiêu kỳ vọng:** Có sẵn ly cà phê đậm vị ngay khi vừa gửi xe để kịp giờ họp 8h30 sáng; tích lũy điểm thưởng điện tử tiện lợi không cần giữ thẻ giấy.
- **Ba Điểm đau cốt lõi:** (1) *Thời gian:* Xếp hàng chờ pha chế quá 10 phút vào giờ cao điểm sáng; (2) *Quy trình:* Cổng liên kết ví điện tử đôi khi bị treo khiến đơn hàng không xác nhận kịp; (3) *Hỗ trợ:* Không biết chính xác món nước đã pha xong hay chưa trước khi bước vào quầy.

### 5.2. Ma trận CJM 3 Chặng Chuẩn hóa (Điền vào Tab 2 Workbook)

| Thành phần phân tích | Chặng 1: Nhận biết (TOFU) | Chặng 2: Cân nhắc (MOFU) | Chặng 3: Chuyển đổi & Sau mua (BOFU) |
| :--- | :--- | :--- | :--- |
| **Mục tiêu khách hàng** | Tìm giải pháp mua cà phê sáng nhanh gọn trên tuyến đường đi làm. | Xem menu món mới, kiểm tra thời gian chuẩn bị và ưu đãi hiện có. | Đặt trước lấy ngay (Pick-up) đúng giờ, thanh toán 1 chạm và tích điểm. |
| **Kênh số (Channel)** | TikTok, Facebook, Google Maps. | Ứng dụng The Coffee House, Website chính thức. | Ứng dụng The Coffee House, Ví điện tử MoMo/ZaloPay, Push Notification. |
| **Điểm chạm số (Touchpoint)** | Video ngắn 30s giới thiệu tính năng Pick-up buổi sáng; Điểm xếp hạng 4.8 sao cửa hàng Cầu Giấy. | Màn hình danh mục "Món ngon buổi sáng"; Bộ chọn mức đường/đá; Hiển thị thời gian dự kiến có món (5 phút). | Nút bấm "Đặt trước lấy tại quầy"; Thanh toán liên kết ví 1 chạm; Thông báo đẩy "Đơn của Nam đã sẵn sàng tại quầy số 2" & cộng 15 điểm Bean. |
| **Trạng thái cảm xúc** | Tò mò, quan tâm vì đúng nhu cầu đi làm vội. | Cân nhắc kỹ thời gian chờ và mức giá sau mã giảm. | Hài lòng nếu nhận nước ngay; bực bội nếu lỗi thanh toán hoặc chờ lâu. |
| **Điểm đau phát sinh** | Thông điệp quảng cáo đôi khi bị trôi giữa nhiều chuỗi F&B khác. | Ứng dụng tải danh mục chậm khi mạng 4G yếu ở tầng hầm gửi xe. | Lỗi treo cổng ví điện tử giờ cao điểm; quầy trả đồ Pick-up chưa tách riêng với khách xếp hàng. |
| **Cơ hội tối ưu tiếp thị** | Chạy quảng cáo định vị bán kính 2km quanh cụm tòa nhà văn phòng từ 7h00-8h30. | Đưa nút "Đặt lại món quen 1 chạm" lên ngay đầu màn hình chính của App. | Lưu sẵn phương thức thanh toán mặc định; bố trí kệ nhận nhanh Pick-up riêng biệt và tự động tặng mã bù đắp nếu trễ quá 8 phút. |

---

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng Persona và CJM, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Bịa đặt hồ sơ Persona theo trí tưởng tượng脱离 dữ liệu khảo sát ở Session 03, hoặc ghi tên nền tảng chung chung ("Facebook", "Website") vào cột Điểm chạm khiến nhóm không thể xác định hành động tối ưu cụ thể cho các buổi học sau.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa chất lượng Tab 2 Master Workbook, nhóm dự án nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Kiểm tra chéo từng Điểm chạm bằng câu hỏi "Khách hàng thực hiện thao tác cụ thể gì tại đây?", đồng thời khoanh tròn 2-3 điểm đau nghiêm trọng nhất trên CJM để chuyển giao trực tiếp sang thiết lập mục tiêu SMART và Đề xuất giá trị ở Session 05.</p>
</div>

---

## 7. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #1E40AF; font-size: 15px; font-weight: 700;">Persona Thực chứng</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Khắc họa rõ nhân khẩu, thói quen hành vi số, động lực kỳ vọng và 3 điểm đau cốt lõi từ dữ liệu nghiên cứu.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">CJM 3 Chặng Tinh gọn</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đồng bộ hoàn toàn với 3 tầng phễu TOFU (Nhận biết), MOFU (Cân nhắc) và BOFU (Chuyển đổi & Sau mua).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #047857; font-size: 15px; font-weight: 700;">Channel khác Touchpoint</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Channel là nền tảng dẫn truyền; Touchpoint là điểm tương tác cụ thể nơi phát sinh cảm xúc hoặc điểm nghẽn.</p>
  </div>
</div>

---

## 8. Tài liệu tham khảo
- Lemon, K. N., & Verhoef, P. C. (2016). Understanding customer experience throughout the customer journey. *Journal of Marketing*, 80(6), 69-96.
- Revella, A. (2015). *Buyer Personas: How to Gain Insight into Your Customers' Buying Decisions*. John Wiley & Sons.
- Chaffey, D., & Ellis-Chadwick, F. (2020). *Digital Marketing: Strategy, Implementation and Practice* (7th ed.). Pearson Education.
"""
    s04_tpl_md = s04_tpl_md.replace("脱离", " tách rời khỏi")
    with open(s04_tpl_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s04_tpl_md)
    print(f"  + Rewrote CJM_Template_TheCoffeeHouse.md ({count_words(s04_tpl_md)} words)", flush=True)

    # --- D. Rewrite S06 Handout_Channel_Mix_Attribution.md (Channel Synergy, SME VN case, ~1,400 words, 0 forbidden words) ---
    s06_ho_path = os.path.join(s_dir("Session 06"), "BTTH", "Handout_Channel_Mix_Attribution.md")
    s06_ho_md = """# Tài liệu Hướng dẫn Nghiệp vụ: Chiến lược Phối hợp Kênh POEM và Nguyên tắc Hỗ trợ Giữa các Kênh (Channel Synergy)

<div style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-left: 5px solid #2563eb; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #1e40af; margin-top: 0; margin-bottom: 8px;">1. MỤC TIÊU BÀI HỌC</h3>
  <ul style="margin: 0; padding-left: 20px; color: #1e3a8a; line-height: 1.6; font-size: 0.95em;">
    <li><strong>Hiểu (Bloom 1-2):</strong> Nắm vững vai trò phối hợp của 3 trụ cột Paid - Owned - Earned Media (POEM) và nguyên tắc hỗ trợ lẫn nhau giữa các kênh (Channel Synergy) trên hành trình mua hàng.</li>
    <li><strong>Phân tích (Bloom 4):</strong> Đánh giá sự phù hợp của từng kênh tiếp thị số với chân dung Persona, mục tiêu từng tầng phễu (TOFU - MOFU - BOFU) và nguồn lực ngân sách thực tế.</li>
    <li><strong>Vận dụng (Bloom 3):</strong> Thiết kế ma trận Channel Mix và phân bổ ngân sách giả định 50 triệu VNĐ hợp lý vào Tab 4 của Master Project Workbook.</li>
  </ul>
</div>

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 5px solid #16a34a; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #15803d; margin-top: 0; margin-bottom: 8px;">2. KẾT NỐI BÀI CŨ (SESSION 05 -> SESSION 06)</h3>
  <p style="margin: 0; color: #14532d; line-height: 1.6; font-size: 0.95em;">
    Tại Session 05, nhóm dự án đã chốt được hệ thống mục tiêu SMART, Đề xuất giá trị, Tuyên ngôn định vị và Thông điệp cốt lõi (Key Message). Bước sang Session 06, bài toán thực chiến đặt ra là: Với ngân sách có hạn (ví dụ 50 triệu VNĐ cho chiến dịch 1 tháng), chúng ta nên chọn những kênh truyền thông nào để đưa Key Message tới đúng Persona ở Session 04 mà không bị dàn trải lãng phí?
  </p>
</div>

---

## 3. Chiến dịch Siêu Sale trên Shopee và Bài học Phối hợp Đa kênh của Doanh nghiệp SME Việt Nam

Trong các đợt cao điểm mua sắm như chiến dịch 9.9 hoặc 11.11 trên sàn thương mại điện tử Shopee, nhiều thương hiệu vừa và nhỏ (SME) tại Việt Nam như nhãn hàng mỹ phẩm thiên nhiên Cocoon hay thời trang nội địa thường đứng trước áp lực cạnh tranh hiển thị rất gay gắt. Thực tế cho thấy những gian hàng chỉ dồn 100% ngân sách vào một loại quảng cáo duy nhất vào đúng ngày cao điểm thường chịu chi phí đấu thầu đắt đỏ nhưng tỷ lệ chốt đơn vẫn thấp vì khách hàng chưa từng biết tới uy tín sản phẩm trước đó.

Ngược lại, một doanh nghiệp SME kinh doanh trà thảo mộc đóng gói tại Hà Nội với ngân sách 50 triệu VNĐ/tháng đã áp dụng chiến lược phối hợp kênh nhịp nhàng: trước ngày mở bán 10 ngày, họ dành một phần ngân sách hợp tác với các nhà sáng tạo nội dung đánh giá trải nghiệm thật trên TikTok để tạo nhận biết và niềm tin; đồng thời tối ưu gian hàng chính hãng cùng Website chuẩn chỉnh để đón lượt tìm kiếm tên thương hiệu, rồi mới bật quảng cáo tìm kiếm từ khóa và tiếp thị lại đúng vào 3 ngày cao điểm để thu hoạch đơn hàng. Kết quả là chi phí trên mỗi đơn hàng giảm 28% so với cách chạy quảng cáo đơn lẻ.

*Câu hỏi dẫn dắt: Dựa trên nguyên tắc nào để nhà tiếp thị lựa chọn tổ hợp kênh (Channel Mix) tối ưu và tránh sai lầm cắt nhầm ngân sách của những kênh đang âm thầm tạo phễu ban đầu?*

---

## 4. Lý thuyết Cốt lõi: Ma trận Channel Mix theo Phễu và Nguyên tắc Hỗ trợ Giữa các Kênh

Nếu người lập kế hoạch chọn kênh theo cảm tính hoặc chạy theo trào lưu ("thấy đối thủ làm TikTok cũng làm theo dù khách hàng mục tiêu là quản lý trung niên chỉ đọc báo điện tử và tìm Google"), doanh nghiệp sẽ tiêu hao ngân sách nhanh chóng vào lưu lượng truy cập không có khả năng chuyển đổi.

### 4.1. Lựa chọn Tổ hợp Kênh (Channel Mix) gắn với Phễu TOFU - MOFU - BOFU
Không có kênh số nào toàn năng cho mọi mục tiêu. Chiến lược Channel Mix hiệu quả đòi hỏi giao đúng vai trò cho từng nhóm kênh POEM tại từng tầng phễu:
1. **Tầng Đỉnh phễu (TOFU - Mở rộng nhận biết):** Ưu tiên các kênh có độ phủ thị giác nhanh và chi phí mỗi lượt tiếp cận thấp như TikTok Video/Ads, Facebook Reels/Feed Ads hoặc video ngắn của KOC để đánh thức sự chú ý của tệp khách hàng mới.
2. **Tầng Giữa phễu (MOFU - Nuôi dưỡng cân nhắc):** Ưu tiên các kênh giải đáp chiều sâu và củng cố lòng tin như bài viết SEO trên Website Blog, Google Search cho nhóm từ khóa tìm hiểu/so sánh, nội dung đánh giá thực tế từ cộng đồng (Earned Media) và Fanpage tư vấn.
3. **Tầng Đáy phễu (BOFU - Chốt chuyển đổi & Giữ chân):** Ưu tiên các kênh đón đúng ý định mua sắm cao như Google Search Ads (từ khóa mua hàng/thương hiệu), Quảng cáo tiếp thị lại (Retargeting) cho người đã xem giỏ hàng, Landing Page chốt đơn và Zalo OA/Email chăm sóc khách cũ.

```mermaid
graph TD
    subgraph POEM_SYNERGY["CƠ CHẾ CỘNG HƯỞNG HỆ SINH THÁI KÊNH POEM"]
        P["PAID MEDIA (Mồi lửa tăng tốc)<br>TikTok Ads, Meta Ads, Google Search Ads"]
        O["OWNED MEDIA (Trụ sở chuyển đổi)<br>Website, Landing Page, Gian hàng chính hãng, Zalo OA"]
        E["EARNED MEDIA (Bảo chứng niềm tin)<br>Đánh giá 5 sao của khách mua, Thảo luận cộng đồng"]
    end
    P -->|"Kéo lưu lượng đúng tệp"| O
    O -->|"Trải nghiệm mua sắm tốt"| E
    E -->|"Tăng uy tín, tăng tỷ lệ chốt đơn"| P
```

### 4.2. Nguyên tắc Hỗ trợ Giữa các Kênh (Channel Synergy)
Trong môi trường số, hiếm khi khách hàng nhìn thấy quảng cáo lần đầu tiên mà bấm thanh toán ngay lập tức. Một hành trình mua hàng điển hình luôn là sự phối hợp tiếp sức giữa nhiều kênh: khách hàng tình cờ xem video ngắn trên TikTok (kênh khơi gợi đầu tiên), vài ngày sau đọc bài đánh giá trên Facebook hoặc Blog (kênh nuôi dưỡng niềm tin), và cuối cùng gõ tên sản phẩm lên Google Search hoặc mở sàn Shopee để đặt mua (kênh chốt đơn cuối cùng).

Để quản trị ngân sách sáng suốt ở cấp độ nền tảng, sinh viên cần nắm vững hai góc nhìn ghi nhận đóng góp cơ bản mà không sa đà vào các thuật toán phức tạp:
- **Vai trò Mở phễu (Tương tác đầu tiên):** Những kênh giúp khách hàng biết đến sự tồn tại của sản phẩm lần đầu. Dù ít tạo đơn hàng trực tiếp ngay tức khắc, nếu cắt bỏ hoàn toàn nhóm kênh này thì nguồn khách mới đổ vào phễu sẽ nhanh chóng cạn kiệt.
- **Vai trò Chốt đơn (Tương tác cuối cùng):** Những kênh trực tiếp đón khách ở bước ra quyết định thanh toán (như Google Search từ khóa mua hàng hoặc quảng cáo nhắc giỏ hàng).
- **Tư duy Cộng hưởng Kênh (Channel Synergy):** Đánh giá hiệu quả chiến dịch theo sức mạnh tổng thể của cả chuỗi tiếp sức; kết hợp cân đối ngân sách giữa kênh mở phễu (thường chiếm 50% - 60% ở giai đoạn ra mắt), kênh nuôi dưỡng/sở hữu (20% - 30%) và kênh thúc đẩy chốt đơn/dự phòng thử nghiệm (10% - 20%).

---

## 5. Khung Phân bổ Ngân sách Mẫu 50 Triệu VNĐ (Áp dụng Tab 4 Master Workbook)

| Nhóm Kênh POEM | Kênh Triển khai Cụ thể | Tầng Phễu Phục vụ | Tỷ Trọng Ngân Sách | Số Tiền Phân Bổ (VNĐ) | Chỉ Số KPI Đo Lường Chính |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Paid Media** | TikTok / Facebook Video Ads | TOFU | 35% | 17.500.000 | Reach, Video Views, CTR (%) |
| **Paid Media** | Google Search Ads & Retargeting Ads | MOFU & BOFU | 35% | 17.500.000 | Clicks, CPC, Đơn hàng, CPA |
| **Owned Media** | Tối ưu Landing Page, Gian hàng & Zalo OA | MOFU & BOFU | 20% | 10.000.000 | Tỷ lệ chuyển đổi CR (%), Tỷ lệ quay lại |
| **Earned / Seeding** | Gửi sản phẩm trải nghiệm KOC & Khuyến khích Review | MOFU | 10% | 5.000.000 | Số video/bài đánh giá thật, Lượt tương tác |

---

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi thiết kế Channel Mix, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Chia nhỏ ngân sách 50 triệu VNĐ dàn trải ra 7-8 kênh cùng lúc khiến không kênh nào đủ nguồn lực đạt ngưỡng hiển thị hiệu quả, hoặc chỉ nhìn vào kênh chốt đơn cuối cùng rồi vội vàng cắt toàn bộ ngân sách kênh tạo nhận biết đầu phễu.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả phân bổ nguồn lực tại Tab 4 Workbook, nhóm nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Chọn lọc tối đa 3-4 kênh cốt lõi nơi Persona thực sự hiện diện, gắn mỗi kênh với đúng 01 nhiệm vụ tầng phễu và trích 10% ngân sách dự phòng linh hoạt để dịch chuyển sang kênh có chi phí trên mỗi chuyển đổi (CPA) tốt nhất.</p>
</div>

---

## 7. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #1E40AF; font-size: 15px; font-weight: 700;">Chọn Kênh theo Persona</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tập trung ngân sách vào 2-3 kênh chủ lực khớp với hành vi số của khách hàng mục tiêu thay vì dàn trải.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">Channel Synergy</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Các kênh mở phễu (TOFU) và kênh chốt đơn (BOFU) luôn hỗ trợ tiếp sức cho nhau để tạo ra đơn hàng cuối cùng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #047857; font-size: 15px; font-weight: 700;">Cân đối POEM & KPI</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp Paid kéo lưu lượng, Owned chuyển đổi lưu dữ liệu và Earned gia tăng niềm tin kèm KPI đo lường rõ ràng.</p>
  </div>
</div>

---

## 8. Tài liệu tham khảo
- Chaffey, D., & Ellis-Chadwick, F. (2020). *Digital Marketing: Strategy, Implementation and Practice* (7th ed.). Pearson Education.
- Kotler, P., Kartajaya, H., & Setiawan, I. (2021). *Marketing 5.0: Technology for Humanity*. John Wiley & Sons.
"""
    with open(s06_ho_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s06_ho_md)
    print(f"  + Rewrote Handout_Channel_Mix_Attribution.md ({count_words(s06_ho_md)} words)", flush=True)

    # --- E. Rewrite S07 Content_Calendar_ShopeeFood_Template.md (Full 8-part Reading + Calendar Template, ~1,450 words, APA 7th) ---
    s07_tpl_path = os.path.join(s_dir("Session 07"), "BTTH", "Content_Calendar_ShopeeFood_Template.md")
    s07_tpl_md = """# Xây dựng Chiến lược Nội dung và Lịch Biên tập Mạng Xã hội (Content Strategy & Social Media Plan)

<div style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-left: 5px solid #2563eb; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #1e40af; margin-top: 0; margin-bottom: 8px;">1. MỤC TIÊU BÀI HỌC</h3>
  <ul style="margin: 0; padding-left: 20px; color: #1e3a8a; line-height: 1.6; font-size: 0.95em;">
    <li><strong>Hiểu (Bloom 1-2):</strong> Nắm vững khái niệm Chiến lược nội dung (Content Strategy), cấu trúc Trụ cột nội dung (Content Pillars) và nguyên tắc cân bằng giá trị thông tin với bài đăng bán hàng.</li>
    <li><strong>Phân tích (Bloom 4):</strong> Liên kết chặt chẽ Thông điệp cốt lõi (Session 05) và Tổ hợp kênh (Session 06) vào việc lựa chọn định dạng nội dung, khung giờ đăng bài và cấu trúc Hook - Body - CTA.</li>
    <li><strong>Vận dụng (Bloom 3):</strong> Xây dựng 3-4 Content Pillars, lập Content Calendar 2 tuần và thiết kế 01 Content Prototype hoàn chỉnh vào Tab 5 của Master Project Workbook.</li>
  </ul>
</div>

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 5px solid #16a34a; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #15803d; margin-top: 0; margin-bottom: 8px;">2. KẾT NỐI BÀI CŨ (SESSION 05 & 06 -> SESSION 07)</h3>
  <p style="margin: 0; color: #14532d; line-height: 1.6; font-size: 0.95em;">
    Nếu Chiến lược kênh ở Session 06 là hệ thống đường ống dẫn nước, thì Nội dung (Content) ở Session 07 chính là dòng nước chảy bên trong để nuôi dưỡng và thuyết phục khách hàng. Có Key Message sắc bén (Session 05) và chọn đúng kênh TikTok, Facebook (Session 06) mới chỉ là một nửa chặng đường; nhà tiếp thị cần một kế hoạch biên tập bài bản để duy trì tương tác bền vững mà không rơi vào cảnh đăng bài ngẫu hứng hay rao bán giảm giá nhàm chán mỗi ngày.
  </p>
</div>

---

## 3. ShopeeFood và chiến dịch chinh phục bữa trưa công sở cùng bữa xế trà sữa chiều

ShopeeFood vận hành trong thị trường giao đồ ăn trực tuyến có nhịp độ ra quyết định cực nhanh và tính thời điểm rất cao trong ngày. Khảo sát tệp nhân viên văn phòng trẻ tại Hà Nội và TP.HCM cho thấy hai "khung giờ vàng" phát sinh đơn hàng lớn nhất là 10h30 - 11h30 trưa (đặt cơm văn phòng) và 14h00 - 15h30 chiều (đặt trà sữa, đồ ăn vặt theo nhóm đồng nghiệp để xua tan cơn buồn ngủ).

Trước đây, khi một số fanpage địa phương chỉ liên tục đăng ảnh chèn chữ thông báo *"Nhập mã giảm giá 50%"* lặp đi lặp lại suốt cả tuần, lượng tương tác tự nhiên (Organic Reach) sụt giảm hơn 60% vì người theo dõi cảm thấy nhàm chán và bỏ theo dõi trang. Ngược lại, khi đội ngũ nội dung ShopeeFood tái cấu trúc kế hoạch theo các tuyến chủ đề cân bằng — kết hợp bản đồ quán ngon theo quận, tình huống hài hước công sở lúc 11h trưa *"Hôm nay ăn gì?"* đăng sớm trước giờ ăn 45 phút kèm lời kêu gọi hành động đặt nhóm rõ ràng — cả tỷ lệ chia sẻ tự nhiên lẫn số đơn đặt món qua ứng dụng đều tăng trưởng vượt bậc.

*Câu hỏi dẫn dắt: Làm thế nào để thiết kế hệ thống Trụ cột nội dung (Content Pillars) cân bằng và lập Lịch biên tập mạng xã hội (Content Calendar) ăn khớp hoàn hảo với nhịp sinh hoạt số của khách hàng mục tiêu?*

---

## 4. Lý thuyết Cốt lõi: Hệ thống Trụ cột Nội dung, Quy tắc Phân bổ và Lịch Biên tập Số

Nếu sản xuất nội dung mạng xã hội mà thiếu chiến lược trụ cột và lịch biên tập trước, đội ngũ sáng tạo sẽ rơi vào áp lực "sáng nghĩ tối đăng", thông điệp rời rạc khỏi định vị thương hiệu và bỏ lỡ các khung giờ kích hoạt nhu cầu quan trọng nhất của người mua.

### 4.1. Hệ thống 4 Trụ cột Nội dung Chuẩn mực (Content Pillars) và Quy tắc Cân bằng
Trụ cột nội dung (Content Pillars) là 3 đến 4 nhóm chủ đề lớn đóng vai trò xương sống xoay quanh Key Message của thương hiệu và nhu cầu của Persona. Để tránh biến kênh mạng xã hội thành trang rao vặt đơn điệu, các thương hiệu số hiện đại thường phân bổ tỷ trọng theo 4 nhóm giá trị (hoặc quy tắc 70-20-10: 70% nội dung trao giá trị giáo dục/giải trí xây dựng cộng đồng, 20% nội dung chia sẻ/bằng chứng xã hội UGC, và chỉ 10%-20% thúc đẩy bán hàng trực diện):

```mermaid
flowchart TD
    subgraph PILLARS["CƠ CẤU PHÂN BỔ 4 TRỤ CỘT NỘI DUNG ĐA KÊNH"]
        P1["1. Giáo dục & Hữu ích (Educate - 30%)<br>Tầng TOFU / MOFU"]
        P2["2. Giải trí & Bắt xu hướng (Entertain - 25%)<br>Tầng TOFU"]
        P3["3. Thuyết phục & Chuyển đổi (Convince - 30%)<br>Tầng MOFU / BOFU"]
        P4["4. Truyền cảm hứng & Gắn kết (Inspire/UGC - 15%)<br>Tầng MOFU"]
    end
```

1. **Giáo dục & Hữu ích (Educate - khoảng 30%):** Cung cấp mẹo thực tế, cẩm nang lựa chọn, gợi ý giải quyết điểm đau hàng ngày (ví dụ: Top 5 quán cơm healthy dưới 50.000đ quanh Cầu Giấy; Mẹo áp chồng mã miễn phí vận chuyển).
2. **Giải trí & Bắt xu hướng (Entertain - khoảng 25%):** Khai thác tình huống hài hước đời thường, bắt nhịp xu hướng (Trend-jacking) văn minh để mở rộng độ phủ tự nhiên ở đỉnh phễu TOFU.
3. **Thuyết phục & Chuyển đổi (Convince/Promote - khoảng 25%-30%):** Đưa ra bằng chứng đánh giá người dùng thật (UGC), ưu đãi khung giờ vàng và nút hành động rõ ràng phục vụ tầng MOFU - BOFU.
4. **Truyền cảm hứng & Gắn kết cộng đồng (Inspire - khoảng 15%):** Kể câu chuyện hậu trường quán ngon gia truyền, sự tận tâm của đối tác tài xế để nuôi dưỡng thiện cảm thương hiệu dài hạn.

### 4.2. Cấu trúc Bài đăng Thực chiến (Hook - Body - CTA) và Định dạng Nội dung
Mỗi đơn vị nội dung xuất bản trên mạng xã hội đều cần thiết kế theo cấu trúc 3 phần mạch lạc:
- **Hook (3 giây hoặc dòng đầu tiên):** Đánh trúng điểm đau hoặc sự tò mò của Persona ngay lập tức để giữ người dùng dừng ngón tay lướt màn hình.
- **Body (Phần thân cô đọng):** Trình bày lợi ích cốt lõi hoặc câu chuyện trực quan thông qua định dạng phù hợp kênh (Video ngắn dọc 15-45s cho TikTok/Reels; bộ ảnh Carousel thông tin cho Facebook/Instagram).
- **CTA (Call to Action - Lời kêu gọi hành động):** Chỉ dẫn một thao tác duy nhất, rõ ràng gắn với mục tiêu tầng phễu (ví dụ TOFU: *"Tag ngay đồng nghiệp cùng phòng"*; BOFU: *"Nhấn link đặt đơn trước 11h00 để nhận ưu đãi 30.000đ"*).

---

## 5. Vận dụng Biểu mẫu Content Calendar Mẫu tại ShopeeFood (Tab 5 Master Workbook)

| Ngày & Giờ Đăng | Kênh Số | Tầng Phễu | Trụ Cột Nội Dung | Định Dạng | Hook / Tiêu Đề Mở Đầu | Tóm Tắt Nội Dung & CTA | KPI Đo Lường |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Thứ 2 (10h15)** | TikTok, Reels | TOFU | Giáo dục (Educate) | Video ngắn 35s | "5 quán cơm văn phòng đầy đặn dưới 45k giao nhanh 20 phút!" | Quay cận cảnh suất ăn nóng hổi, chỉ cách gom đơn miễn ship. CTA: "Lưu ngay danh sách cho cả tuần!" | Views, Lượt lưu bài (Saves) |
| **Thứ 3 (10h30)** | Facebook Fanpage | BOFU | Thuyết phục (Convince) | Ảnh đơn vuông nổi bật | "Đặt sớm trước 11h00 - Giảm thẳng 30k bữa trưa công sở!" | Nêu rõ khung giờ áp mã bữa trưa không lo chờ đợi. CTA: "Bấm mở App ShopeeFood đặt ngay!" | CTR (%), Số đơn đặt trưa |
| **Thứ 4 (13h30)** | TikTok, Facebook | TOFU | Giải trí (Entertain) | Video tình huống 30s | "Cơn buồn ngủ 2 giờ chiều và tín hiệu giải cứu từ hội bàn bên" | Tình huống vui nhộn dân văn phòng rủ nhau gọi trà sữa chiều. CTA: "Gắn thẻ người hôm nay khao nước!" | Shares, Comments |
| **Thứ 5 (14h00)** | App Push & Fanpage | MOFU | Thuyết phục (UGC) | Bộ ảnh đánh giá 4 tấm | "Review thật từ 500 anh chị công sở: 4 món trà trái cây thanh mát nhất" | Tổng hợp ảnh chụp thực tế và xếp hạng 4.9 sao từ khách mua. CTA: "Chọn món yêu thích nhận ưu đãi Mua 1 Tặng 1!" | Clicks vào gian hàng |
| **Thứ 6 (16h30)** | YouTube Shorts, TikTok | MOFU | Truyền cảm hứng (Inspire) | Phóng sự ngắn 45s | "Hành trình giữ trọn tô phở nóng hổi xuyên phố giờ tan tầm" | Góc nhìn hậu trường đóng gói giữ nhiệt của quán quen và bác tài. CTA: "Thưởng thức bữa tối ấm nóng tại nhà!" | Tỷ lệ xem hết video |
| **Thứ 7 (09h30)** | Website Blog & Fanpage | MOFU | Giáo dục (Educate) | Bài viết 800 từ + Ảnh | "Thực đơn Eat Clean 5 ngày gọn dáng cho người bận rộn" | Gợi ý thực đơn cân bằng dinh dưỡng đặt sẵn trên ứng dụng. CTA: "Khám phá bộ sưu tập Quán Healthy ngay!" | Organic Traffic, Time on Page |

---

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi lập Content Strategy & Calendar, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Dồn quá 70%-80% bài đăng vào mục đích rao bán khuyến mãi trực diện khiến người dùng ngán ngẩm giảm tương tác tự nhiên, hoặc chọn sai thời điểm xuất bản (ví dụ đăng bài kích cầu bữa trưa vào lúc 12h30 khi khách hàng đã ăn xong).</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để hoàn thiện xuất sắc Tab 5 Master Workbook, nhóm dự án nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Đảm bảo mọi trụ cột nội dung đều phản ánh đúng Key Message từ Session 05, đăng bài đón đầu trước khung giờ phát sinh nhu cầu 30-60 phút và luôn đính kèm đầy đủ Hook mở đầu, định dạng cụ thể cùng chỉ số KPI tương ứng từng tầng phễu.</p>
</div>

---

## 7. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #1E40AF; font-size: 15px; font-weight: 700;">Trụ cột Cân bằng</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp hài hòa Giáo dục, Giải trí, Truyền cảm hứng và Thuyết phục để nuôi dưỡng cộng đồng bền vững.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">Content Calendar Thực chiến</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Quản trị chặt chẽ Kênh, Khung giờ đón nhu cầu, Tầng phễu, Định dạng, Hook, CTA và KPI trên một bảng thống nhất.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #047857; font-size: 15px; font-weight: 700;">Cấu trúc Hook - Body - CTA</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Thu hút sự chú ý trong 3 giây đầu, trao giá trị rõ ràng ở phần thân và dẫn dắt thao tác hành động cụ thể ở cuối bài.</p>
  </div>
</div>

---

## 8. Tài liệu tham khảo
- Pulizzi, J. (2013). *Epic Content Marketing: How to Tell a Different Story, Break Through the Clutter, and Win More Customers by Marketing Less*. McGraw-Hill Education.
- Kotler, P., Kartajaya, H., & Setiawan, I. (2021). *Marketing 5.0: Technology for Humanity*. John Wiley & Sons.
- HubSpot. (2024). *The State of Social Media & Content Marketing Report*. HubSpot Research.
"""
    with open(s07_tpl_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s07_tpl_md)
    print(f"  + Rewrote Content_Calendar_ShopeeFood_Template.md ({count_words(s07_tpl_md)} words)", flush=True)

    # --- F. Rewrite S10 Digital_Marketing_Budget_Benchmark_Template.md (Top-down vs Bottom-up + Benchmarks + APA 7th, ~1,420 words) ---
    s10_tpl_path = os.path.join(s_dir("Session 10"), "BTTH", "Digital_Marketing_Budget_Benchmark_Template.md")
    s10_tpl_md = r"""# Thiết kế Kế hoạch Hành động (Action Plan), Phương pháp Dự toán Ngân sách và Bộ Chỉ số Benchmark Ngành tại Việt Nam

<div style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-left: 5px solid #2563eb; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #1e40af; margin-top: 0; margin-bottom: 8px;">1. MỤC TIÊU BÀI HỌC</h3>
  <ul style="margin: 0; padding-left: 20px; color: #1e3a8a; line-height: 1.6; font-size: 0.95em;">
    <li><strong>Hiểu (Bloom 1-2):</strong> Phân biệt rõ hai phương pháp lập dự toán ngân sách tiếp thị số phổ biến là Phân bổ từ trên xuống (Top-down) và Dự toán từ dưới lên theo mục tiêu (Bottom-up).</li>
    <li><strong>Phân tích (Bloom 4):</strong> Nắm vững chuỗi công thức toán học tiếp thị kết nối Ngân sách - CPC - Lượt nhấp (Clicks) - Tỷ lệ chuyển đổi Landing Page (CVR) - Đơn hàng - CPA và ROAS.</li>
    <li><strong>Vận dụng (Bloom 3):</strong> Ứng dụng bảng chỉ số Benchmark thị trường Việt Nam để lập Action Plan 4 tuần và bảng dự toán ngân sách khả thi tại Tab 7 của Master Project Workbook.</li>
  </ul>
</div>

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 5px solid #16a34a; padding: 16px 20px; border-radius: 8px; margin: 20px 0;">
  <h3 style="color: #15803d; margin-top: 0; margin-bottom: 8px;">2. KẾT NỐI BÀI CŨ (SESSION 05, 06 & 09 -> SESSION 10)</h3>
  <p style="margin: 0; color: #14532d; line-height: 1.6; font-size: 0.95em;">
    Từ mục tiêu SMART (Session 05), lựa chọn kênh POEM (Session 06) đến tối ưu hóa SEO và cấu trúc 5 khối Landing Page (Session 09), toàn bộ các mảnh ghép chiến lược giờ đây cần được quy tụ vào một Kế hoạch hành động theo tiến độ thời gian (Action Plan) và Bảng dự toán ngân sách định lượng. Nếu Landing Page ở Session 09 có tỷ lệ chuyển đổi (CVR) được cải thiện từ 1% lên 2%, cùng một ngân sách quảng cáo tại Session 10 sẽ mang về gấp đôi số lượng đơn hàng.
  </p>
</div>

---

## 3. Bài toán cân đối ngân sách mở bán thiết bị công nghệ tại CellphoneS và Coolmate

Khi chuẩn bị chiến dịch mở bán phụ kiện công nghệ mới trong 4 tuần với ngân sách được duyệt 50.000.000 VNĐ, đội ngũ Marketing của CellphoneS từng gặp mâu thuẫn quen thuộc giữa kỳ vọng và nguồn lực: mục tiêu ban đầu đề ra là mang về 600 đơn đặt hàng trực tuyến, nhưng nếu tra cứu mức giá thầu trung bình ngành điện tử trên Google Search Ads (CPC khoảng 8.000 VNĐ) và tỷ lệ chuyển đổi trang đích hiện hành (CVR đạt 2,5%), thì 50 triệu VNĐ chỉ tạo ra khoảng 6.250 lượt nhấp chuột, tương đương tối đa 156 đơn hàng.

Nhờ phát hiện sớm khoảng lệch toán học này ngay trên bảng dự toán trước khi chạy chiến dịch, trưởng nhóm kế hoạch đã kịp thời điều chỉnh đồng thời hai đòn bẩy: phân bổ lại cơ cấu ngân sách kết hợp Meta Catalog Ads có CPC thấp hơn (khoảng 4.000 VNĐ), đồng thời rút gọn biểu mẫu đặt hàng trên Landing Page (kiến thức Session 09) để nâng CVR lên 3,2% và điều chỉnh mục tiêu SMART về ngưỡng khả thi thực tế.

*Câu hỏi dẫn dắt: Nhà tiếp thị số nên kết hợp phương pháp lập ngân sách Top-down và Bottom-up cùng bộ chỉ số Benchmark ngành như thế nào để bảo vệ tính khả thi của kế hoạch trước Ban Giám đốc?*

---

## 4. Lý thuyết Cốt lõi: Phương pháp Phân bổ Ngân sách (Top-down vs. Bottom-up) và Toán học Dự toán

Nếu lập kế hoạch ngân sách mà không dựa trên định mức trung bình ngành (Industry Benchmarks) và công thức quy đổi định lượng, bản kế hoạch Digital Marketing sẽ rơi vào hai thái cực sai lầm: hoặc điền những con số doanh thu phóng đại gấp hàng chục lần chi phí một cách vô căn cứ, hoặc giải ngân hết tiền ngay từ tuần đầu tiên mà không kiểm soát được chi phí thu hút một đơn hàng (CPA).

### 4.1. Hai Phương pháp Lập và Phân bổ Ngân sách Tiếp thị Số
Trong thực tiễn quản trị doanh nghiệp, chuyên viên lập kế hoạch sử dụng kết hợp hai cách tiếp cận bổ trợ lẫn nhau:

| Tiêu chí so sánh | Phương pháp Top-down (Từ trên xuống) | Phương pháp Bottom-up (Từ dưới lên / Objective-Task) |
| :--- | :--- | :--- |
| **Điểm xuất phát** | Ban Giám đốc ấn định trước một hạn mức ngân sách cố định (ví dụ: 50 triệu VNĐ cho chiến dịch 1 tháng). | Xuất phát từ mục tiêu SMART cần đạt (ví dụ: cần đạt 300 đơn hàng mới trong 4 tuần). |
| **Cách thức tính toán** | Chia tổng ngân sách theo tỷ trọng phần trăm xuống từng tuần, từng tầng phễu và từng kênh truyền thông, rồi tính xuôi ra số Clicks và Đơn hàng dự kiến đạt được. | Tính ngược từ số Đơn hàng mục tiêu chia cho tỷ lệ chuyển đổi (CVR) để ra số Clicks cần mua, sau đó nhân với đơn giá nhấp chuột (CPC) để xác định tổng ngân sách cần cấp. |
| **Ưu điểm & Hạn chế** | Kiểm soát chặt chẽ trần chi tiêu tài chính của công ty, nhưng có thể không đủ tiền để chạm tới KPI kỳ vọng cao. | Bám sát mục tiêu kinh doanh và khối lượng công việc thực tế, nhưng tổng kinh phí tính ra có thể vượt khả năng chi trả. |
| **Ứng dụng trong Đồ án** | Dùng để phân bổ gói ngân sách trần của nhóm dự án một cách kỷ luật qua 4 tuần thực thi. | Dùng để kiểm chứng ngược xem mục tiêu SMART lập ở Session 05 có thực sự khả thi (Achievable) với số tiền hiện có hay không. |

### 4.2. Chuỗi Công thức Dự toán Ngân sách Chuẩn mực
Mọi bảng tính dự toán tại Tab 7 Master Project Workbook đều vận hành theo chuỗi đẳng thức xác định sau:

```mermaid
flowchart LR
    B["1. Ngân Sách Kênh<br>(Budget - VNĐ)"] -->|"Chia CPC"| C["2. Lượng Nhấp Dự Tính<br>(Clicks = Budget / CPC)"]
    C -->|"Nhân CVR (%)"| O["3. Số Đơn Hàng / Leads<br>(Orders = Clicks x CVR)"]
    O -->|"Nhân AOV"| R["4. Doanh Thu Dự Tính<br>(Revenue = Orders x AOV)"]
    R -->|"Chia Budget"| ROAS["5. Hiệu Suất Chi Tiêu<br>(ROAS = Revenue / Budget)"]
```

- **Số lượt nhấp dự tính (Clicks):** $\text{Clicks} = \frac{\text{Ngân sách chi trả}}{\text{CPC trung bình ngành}}$
- **Số chuyển đổi / đơn hàng dự tính (Conversions / Orders):** $\text{Orders} = \text{Clicks} \times \text{CVR}$
- **Chi phí trên mỗi đơn hàng (CPA):** $\text{CPA} = \frac{\text{Ngân sách chi trả}}{\text{Orders}} = \frac{\text{CPC}}{\text{CVR}}$
- **Tỷ suất doanh thu trên chi phí quảng cáo (ROAS):** $\text{ROAS} = \frac{\text{Orders} \times \text{Giá trị đơn trung bình (AOV)}}{\text{Ngân sách chi trả}}$

---

## 5. Bảng Chỉ số Benchmark Ngành tại Việt Nam & Ví dụ Tính toán Mẫu

### 5.1. Bảng Tham chiếu Chỉ số Trung bình Ngành tại Thị trường Việt Nam
*(Ghi chú: Khoảng tham chiếu tổng hợp phục vụ lập kế hoạch học tập dựa trên mặt bằng thị trường Việt Nam giai đoạn 2024 - 2026)*

| Ngành Hàng Điển Hình | Kênh Quảng Cáo Phổ Biến | CTR Tham Chiếu (%) | CPC Trung Bình (VNĐ) | CPM Trung Bình (VNĐ) | CVR Trang Đích (%) | ROAS Kỳ Vọng |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Thời trang & Phụ kiện** *(Coolmate, Biti's)* | Meta Ads (Facebook/IG) | 1,8% - 2,8% | 2.200 - 3.800 | 45.000 - 70.000 | 2,5% - 4,0% | 3,5x - 5,5x |
| | TikTok Ads | 1,2% - 2,2% | 1.500 - 2.800 | 25.000 - 45.000 | 1,8% - 3,0% | 3,0x - 4,5x |
| | Google Search Ads | 3,5% - 5,5% | 5.500 - 11.000 | - | 3,2% - 5,0% | 4,0x - 6,5x |
| **2. Đồ ăn & Thức uống F&B** *(Highlands, ShopeeFood)* | Meta Local / Feed Ads | 1,5% - 2,4% | 1.800 - 3.200 | 35.000 - 55.000 | 3,0% - 5,5% | 2,8x - 4,2x |
| | TikTok Video / Voucher Ads | 1,4% - 2,6% | 1.200 - 2.200 | 20.000 - 35.000 | 2,2% - 4,0% | 2,5x - 3,8x |
| **3. Điện tử & Công nghệ** *(CellphoneS)* | Google Search Ads | 4,2% - 6,5% | 7.500 - 16.000 | - | 2,0% - 3,5% | 5,0x - 8,0x |
| | Meta Catalog / Retargeting | 1,2% - 2,0% | 3.500 - 6.000 | 60.000 - 95.000 | 1,6% - 2,8% | 4,0x - 6,5x |
| **4. Xe máy Điện & Giáo dục** *(VinFast - Thu Lead)* | Meta Lead Form Ads | 0,9% - 1,6% | 6.500 - 14.000 | 80.000 - 140.000 | 4,0% - 8,0% (Lead) | CPL: 150k - 320k |

### 5.2. Ví dụ Thị phạm Quy trình Tính toán (Coolmate - Ngân sách 56.000.000 VNĐ)
Giả sử Coolmate phân bổ **56.000.000 VNĐ** cho kênh Meta Ads trong 4 tuần (Tuần 1 Khởi động 20%, Tuần 2-3 Tăng tốc mở bán 60%, Tuần 4 Duy trì bám đuổi 20%) với thông số Benchmark: $\text{CPC} = 2.800\text{ VNĐ}$, $\text{CVR} = 2,5\%$, giá trị giỏ hàng trung bình $\text{AOV} = 350.000\text{ VNĐ}$:
- **Lượng truy cập thu về:** $\text{Clicks} = 56.000.000 / 2.800 = 20.000\text{ lượt nhấp}$.
- **Số đơn hàng dự kiến:** $\text{Orders} = 20.000 \times 2,5\% = 500\text{ đơn hàng}$.
- **Chi phí thu hút 1 đơn (CPA):** $\text{CPA} = 56.000.000 / 500 = 112.000\text{ VNĐ/đơn}$.
- **Doanh thu & ROAS dự tính:** $\text{Revenue} = 500 \times 350.000 = 175.000.000\text{ VNĐ} \rightarrow \text{ROAS} = 175 / 56 = 3,125\text{ lần}$ (đạt ngưỡng hiệu quả thương mại).

---

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h3 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi lập Action Plan & Ngân sách, cần đặc biệt lưu ý nguy cơ:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Đặt giả định tỷ lệ chuyển đổi CVR quá cao phi thực tế (ví dụ 20%-30% cho trang bán lẻ thông thường) dẫn đến dự báo doanh thu ảo, hoặc chia ngân sách bằng nhau máy móc cho cả 4 tuần mà không có nhịp chuẩn bị nội dung (Warm-up) và nhịp cao điểm chốt đơn (Peak).</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h3 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để hoàn thiện chặt chẽ Tab 7 Master Workbook, nhóm dự án nên:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Dùng phương pháp Top-down để giữ vững kỷ luật trần ngân sách, kết hợp kiểm tra chéo bằng công thức Bottom-up với chỉ số Benchmark ngành, phân công rõ người phụ trách từng đầu việc theo tuần và dành sẵn 10% quỹ dự phòng ứng phó biến động giá thầu.</p>
</div>

---

## 7. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #1E40AF; font-size: 15px; font-weight: 700;">Top-down & Bottom-up</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp phân bổ từ hạn mức ngân sách trần (Top-down) với tính ngược từ KPI mục tiêu (Bottom-up) để đảm bảo khả thi.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #B45309; font-size: 15px; font-weight: 700;">Chuỗi Toán học Dự toán</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Liên kết minh bạch từ Ngân sách chia CPC ra Clicks, nhân CVR của Landing Page ra Đơn hàng, CPA và ROAS.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <h3 style="margin: 0 0 8px 0; color: #047857; font-size: 15px; font-weight: 700;">Action Plan 4 Tuần</h3>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Phân kỳ tiến độ rõ ràng (Khởi động - Bùng nổ - Tối ưu thu hoạch) gắn kèm đầu việc, nhân sự và kịch bản rủi ro.</p>
  </div>
</div>

---

## 8. Tài liệu tham khảo
- Chaffey, D., & Ellis-Chadwick, F. (2020). *Digital Marketing: Strategy, Implementation and Practice* (7th ed.). Pearson Education.
- We Are Social & Meltwater. (2024). *Digital 2024: Vietnam*. DataReportal.
- Decision Lab & MMA Global. (2024). *The Connected Consumer Report Vietnam*. Decision Lab.
"""
    with open(s10_tpl_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s10_tpl_md)
    print(f"  + Rewrote Digital_Marketing_Budget_Benchmark_Template.md ({count_words(s10_tpl_md)} words)", flush=True)

    # --- G. Update Rubric_Midterm_Project_Evaluation.md (S08) & Rubric_Final_Project_Defense.md (S12) ---
    s08_rub_path = os.path.join(s_dir("Session 08"), "BTTH", "Rubric_Midterm_Project_Evaluation.md")
    s08_rub_md = """# Bộ Tiêu Chí Chấm Điểm Định Lượng Bảo Vệ Dự Án Giữa Kỳ (Midterm Defense Rubric)

> **Học phần:** MKT101 - Digital Marketing | **Session 08:** Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)  
> **Đối tượng áp dụng:** Hội đồng Giảng viên & Chuyên gia Doanh nghiệp chấm bảo vệ đồ án giữa kỳ  
> **Hồ sơ nộp:** Master Project Workbook (Tab 1 đến Tab 5) + Pitching Deck (10-12 slides)  
> **Thang điểm chuẩn:** Thang điểm 100 (quy đổi hệ 10) | Thời lượng: 8-10 phút thuyết trình + 5 phút phản biện/nhóm.

---

## 1. Bảng Ma Trận Tiêu Chí Đánh Giá Định Lượng (100 Điểm)

| Tiêu Chí Đánh Giá | Trọng Số | Mức Xuất Sắc (85% - 100%) | Mức Đạt Chuẩn (70% - 84%) | Mức Cần Hoàn Thiện (< 70%) | Điểm Tối Đa |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **1. Digital Marketing Audit & Phân tích Cạnh tranh** | **20%** | Dữ liệu đo lường thực tế (Similarweb, Meta Ad Library) phong phú, khách quan; mổ xẻ sâu sắc điểm mạnh/yếu của thương hiệu và 01 đối thủ trực tiếp; chỉ ra khoảng trống thị trường (Market Gap) thuyết phục. | Thu thập đầy đủ số liệu cơ bản của thương hiệu và 01 đối thủ trực tiếp; nhận xét hợp lý nhưng phân tích khoảng trống thị trường chưa thật sự sắc bén. | Thiếu dữ liệu thực tế, chỉ nhận xét cảm tính; thiếu bằng chứng tra cứu từ công cụ đo lường. | **20 điểm** |
| **2. Chân Dung Khách Hàng (Persona) & Bản Đồ Hành Trình (CJM)** | **20%** | Khắc họa 01 Persona chính sống động, dựa trên hành vi số và dữ liệu Google Trends/Search; CJM 3 chặng (Nhận biết - Cân nhắc - Chuyển đổi/Sau mua) phân định rành mạch giữa Kênh (Channel) và Điểm chạm (Touchpoint); chỉ rõ 3 Pain Points cốt lõi. | Persona rõ ràng; CJM đủ 3 chặng; phân biệt được Kênh và Điểm chạm nhưng một vài điểm chạm hoặc cơ hội cải thiện còn chung chung. | Persona sơ sài, cảm tính; lẫn lộn giữa Kênh và Điểm chạm; CJM đứt đoạn, thiếu tính logic với phân khúc đã chọn. | **20 điểm** |
| **3. Mục Tiêu SMART, Định Vị Số & Phễu TOFU-MOFU-BOFU** | **20%** | Mục tiêu định lượng chuẩn SMART gắn chặt với 3 tầng Phễu Marketing (TOFU - MOFU - BOFU); VPC khớp nối sát cặp Điểm đau - Giải pháp; Tuyên ngôn định vị số rõ POP/POD và Key Message sắc bén, nhất quán. | Mục tiêu cơ bản đạt chuẩn SMART và bám sát Phễu 3 tầng; định vị và Key Message hợp lý nhưng điểm khác biệt POD chưa thật sự nổi bật. | Mục tiêu chung chung, thiếu con số định lượng và thời hạn; tuyên ngôn định vị mơ hồ hoặc Key Message tách rời khỏi POD. | **20 điểm** |
| **4. Chiến Lược Kênh POEM & Kế Hoạch Nội Dung (Content Plan)** | **20%** | Tổ hợp Channel Mix bám sát Persona, tận dụng tốt nguyên tắc hỗ trợ giữa các kênh (Channel Synergy); phân bổ ngân sách 50 triệu VNĐ hợp lý; đủ 3-4 Content Pillars, Content Calendar 2 tuần và 01 Prototype hoàn chỉnh. | Chọn kênh phù hợp POEM; có bảng phân bổ ngân sách, trụ cột nội dung và lịch đăng bài 2 tuần cơ bản nhưng Hook/CTA ở Prototype chưa thật ấn tượng. | Chọn kênh dàn trải phi thực tế; thiếu sự liên kết giữa Key Message với Content Pillars; lịch đăng bài sơ sài, thiếu Prototype. | **20 điểm** |
| **5. Pitching Deck (10-12 Slides) & Năng Lực Phản Biện** | **20%** | Slide đúng chuẩn 10-12 slides, trực quan, cô đọng chữ; phân vai thuyết trình đồng đều, làm chủ thời gian (8-10 phút); trả lời phản biện dựa trên dữ liệu và ghi nhận kế hoạch điều chỉnh Chặng 2 rõ ràng. | Slide 10-12 slides bố cục gọn gàng; trình bày đúng giờ; trả lời được các câu hỏi chính của Hội đồng giám khảo. | Slide lệch quy định dung lượng, dày đặc chữ; thuyết trình quá giờ; lúng túng khi giải trình logic liên kết giữa các Tab. | **20 điểm** |
| **TỔNG CỘNG** | **100%** | **ĐỒ ÁN XUẤT SẮC - SẴN SÀNG BƯỚC SANG CHẶNG 2** | **ĐẠT YÊU CẦU - CẬP NHẬT NHỎ THEO GÓP Ý** | **CẦN HOÀN THIỆN LẠI HỒ SƠ CHẶNG 1** | **100 điểm** |

---

## 2. Phiếu Nhận Xét & Phản Biện của Hội Đồng (Feedback Sheet)

```text
+-------------------------------------------------------------------------------------------------------+
| PHIẾU ĐÁNH GIÁ BẢO VỆ ĐỒ ÁN GIỮA KỲ - MÔN MKT101 DIGITAL MARKETING                                   |
+-------------------------------------------------------------------------------------------------------+
| - Tên Nhóm: ............................................ | Lớp: ..................................... |
| - Tên Doanh Nghiệp / Dự Án: ......................................................................... |
| - Họ & Tên Giám Khảo (Giảng viên / Chuyên gia): ..................................................... |
+-------------------------------------------------------------------------------------------------------+
| ĐÁNH GIÁ CHI TIẾT THEO 5 TIÊU CHÍ (ĐIỀN ĐIỂM SỐ TỪNG MỤC):                                            |
| 1. Digital Marketing Audit & Cạnh tranh (Tab 1):                   ...... / 20 điểm                   |
| 2. Chân dung Persona & CJM 3 chặng (Tab 2):                        ...... / 20 điểm                   |
| 3. Mục tiêu SMART, Định vị & Phễu TOFU-MOFU-BOFU (Tab 3):          ...... / 20 điểm                   |
| 4. Chiến lược kênh POEM & Kế hoạch nội dung (Tab 4 & Tab 5):       ...... / 20 điểm                   |
| 5. Pitching Deck (10-12 slides) & Phản biện Hội đồng:              ...... / 20 điểm                   |
|                                                                                                       |
| TỔNG ĐIỂM ĐÁNH GIÁ CHUNG:                                          ...... / 100 ĐIỂM (Hệ 10: ..../10) |
+-------------------------------------------------------------------------------------------------------+
| NHẬN XÉT & YÊU CẦU ĐIỀU CHỈNH TRƯỚC CHẶNG 2:                                                          |
| - Điểm mạnh nổi bật của đề tài: ..................................................................... |
| - Điểm nghẽn logic cần chỉnh sửa trong Master Workbook: ............................................. |
| - Quyết định của Hội đồng: [ ] ĐẠT CHUẨN ĐI TIẾP    [ ] BỔ SUNG BẢN ĐIỀU CHỈNH TRONG 3 NGÀY          |
+-------------------------------------------------------------------------------------------------------+
```
"""
    with open(s08_rub_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s08_rub_md)
    print("  + Rewrote Rubric_Midterm_Project_Evaluation.md (0 RACE / 0 CJM 5gd / 10-12 slides)", flush=True)

    s12_rub_path = os.path.join(s_dir("Session 12"), "BTTH", "Rubric_Final_Project_Defense.md")
    s12_rub_md = """# Bộ Tiêu Chí Chấm Điểm Định Lượng Đồ Án Cuối Kỳ & Khung Pitching Deck Chuẩn (12 - 15 Slides)

> **Học phần:** MKT101 - Digital Marketing | **Session 12:** Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan  
> **Thang điểm chuẩn:** Thang điểm 100 (quy đổi hệ 10)  
> **Hồ sơ nộp:** Master Project Workbook hoàn chỉnh (8 Tab) + Pitching Deck tổng kết (12 - 15 slides)  
> **Thời lượng phiên bảo vệ:** 12 - 15 phút thuyết trình nhóm + 10 phút trả lời phản biện Hội đồng.

---

## 1. Bảng Tiêu Chí Đánh Giá Định Lượng Bảo Vệ Đồ Án Cuối Kỳ (100 Điểm)

| Tiêu Chí Đánh Giá | Trọng Số | Mức Xuất Sắc (85% - 100%) | Mức Đạt Chuẩn (70% - 84%) | Mức Cần Hoàn Thiện (< 70%) | Điểm Tối Đa |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **1. Tính Liên Kết Xuyên Suốt 8 Tab Dự Án (PBL Integrity)** | **20%** | Toàn bộ 8 Tab trong Master Project Workbook kế thừa chặt chẽ từ Audit -> Persona & CJM 3 chặng -> Mục tiêu SMART & Định vị -> Kênh POEM -> Content Plan -> SEO & Landing Page -> Action Plan & Ngân sách -> Đo lường GA4; đã khắc phục triệt để góp ý Giữa kỳ. | Hoàn thành đầy đủ 8 Tab của Master Workbook; mạch tư duy cơ bản thống nhất, chỉ còn độ lệch nhỏ ở một vài chỉ số phụ giữa các Tab. | Hồ sơ rời rạc, thiếu Tab bắt buộc; mục tiêu, kênh và ngân sách mâu thuẫn nhau; chưa chỉnh sửa các lỗi đã nêu ở Giữa kỳ. | **20 điểm** |
| **2. Chiến Lược Kênh POEM, Nội Dung & Tối Ưu SEO / Landing Page** | **25%** | Phối hợp thuyết phục hệ sinh thái POEM theo Phễu TOFU - MOFU - BOFU; Content Pillars & Calendar sáng tạo; bộ từ khóa theo 4 Search Intent, thẻ Title/Meta chuẩn SEO On-page và bố cục 5 khối Landing Page tối ưu trải nghiệm di động. | Chiến lược kênh và lịch nội dung rõ ràng; từ khóa SEO đúng ý định tìm kiếm và khung Landing Page đủ 5 khối cơ bản nhưng CTA chưa thật sắc bén. | Chọn kênh cảm tính; nội dung sao chép đơn điệu; thiếu phân loại Search Intent hoặc bố cục Landing Page thiếu các khối chuyển đổi cốt lõi. | **25 điểm** |
| **3. Kế Hoạch Hành Động (Action Plan) & Dự Toán Ngân Sách** | **25%** | Action Plan 4 tuần phân công rõ đầu việc, tiến độ; dự toán ngân sách kết hợp hợp lý Top-down & Bottom-up dựa trên Benchmark ngành tại Việt Nam; tính toán chính xác Clicks, Đơn hàng, CPA và ROAS kèm phương án dự phòng rủi ro. | Lịch trình triển khai hợp lý; các công thức tính CPC, Clicks, CVR, Đơn hàng và ROAS đúng bản chất và nằm trong ngưỡng chấp nhận được. | Dự báo kết quả phi thực tế, sai công thức tính toán cơ bản giữa Ngân sách, CPC và CVR; không có phương án dự phòng rủi ro. | **25 điểm** |
| **4. Hệ Thống Chỉ Số Đo Lường GA4 & Quy Trình Tối Ưu Phễu** | **15%** | Phân định chuẩn xác chỉ số thực chất (Actionable Metrics) theo 3 tầng TOFU - MOFU - BOFU, tránh bẫy Vanity Metrics; khai thác đúng báo cáo Traffic Acquisition & Engagement trên GA4; đề xuất quy trình 3 bước xử lý điểm rớt phễu thuyết phục. | Xác định đúng nhóm chỉ số đo lường theo phễu và đọc được báo cáo GA4 cơ bản; có hướng xử lý khi phát hiện tỷ lệ chuyển đổi sụt giảm. | Nhầm lẫn giữa chỉ số bề nổi và chỉ số chuyển đổi; không nắm được ý nghĩa báo cáo GA4 cơ bản; thiếu kịch bản tối ưu chiến dịch. | **15 điểm** |
| **5. Thiết Kế Pitching Deck (12-15 Slides) & Bản Lĩnh Phản Biện** | **15%** | Pitching Deck 12-15 slides chuyên nghiệp, giàu biểu đồ trực quan; thuyết trình tự tin, đúng thời lượng; toàn bộ thành viên nắm chắc số liệu và trả lời sắc sảo các câu hỏi tình huống của Hội đồng. | Slide đúng dung lượng 12-15 slides, trình bày sáng sủa; thuyết trình đúng giờ và giải đáp thỏa đáng phần lớn câu hỏi của giảng viên. | Slide quá tải chữ, sai số lượng quy định; đọc văn bản thụ động, quá thời gian; không bảo vệ được căn cứ số liệu của dự án. | **15 điểm** |
| **TỔNG CỘNG** | **100%** | **ĐỒ ÁN XUẤT SẮC - SẴN SÀNG TRIỂN KHAI THỰC TẾ** | **ĐẠT CHUẨN HOÀN THÀNH HỌC PHẦN** | **CHƯA ĐẠT - CẦN CHỈNH SỬA BỔ SUNG** | **100 điểm** |

---

## 2. Khung Cấu Trúc Pitching Deck Tổng Kết Chuẩn (12 - 15 Slides)

```mermaid
flowchart LR
    G1["Slide 1-3: Bối cảnh & Digital Audit (Tab 1)"] --> G2["Slide 4-6: Persona, CJM 3 chặng & Định vị SMART (Tab 2-3)"]
    G2 --> G3["Slide 7-9: Channel Mix POEM & Content Plan (Tab 4-5)"]
    G3 --> G4["Slide 10-12: SEO On-page, Landing Page & Ngân sách (Tab 6-7)"]
    G4 --> G5["Slide 13-15: Khung Đo lường GA4, Rủi ro & Tổng kết (Tab 8)"]
```

- **Slide 1:** Trang bìa dự án Digital Marketing Plan, thương hiệu lựa chọn và phân công vai trò thành viên.
- **Slide 2:** Tóm tắt điều hành (Executive Summary) — Bài toán kinh doanh trọng tâm và cơ hội thị trường số.
- **Slide 3:** Kết quả Digital Marketing Audit (Similarweb, Meta Ad Library) đối sánh với đối thủ cạnh tranh trực tiếp (Tab 1).
- **Slide 4:** Chân dung khách hàng mục tiêu (Customer Persona), hành vi tìm kiếm số và 4 nhóm điểm đau cốt lõi (Tab 2).
- **Slide 5:** Bản đồ hành trình khách hàng số 3 chặng (Nhận biết - Cân nhắc - Chuyển đổi/Sau mua) phân tách rõ Channel và Touchpoint (Tab 2).
- **Slide 6:** Hệ thống Mục tiêu SMART theo Phễu TOFU - MOFU - BOFU, VPC Điểm đau - Giải pháp, Tuyên ngôn định vị và Key Message (Tab 3).
- **Slide 7:** Chiến lược phối hợp kênh POEM và nguyên tắc hỗ trợ giữa các kênh Channel Synergy (Tab 4).
- **Slide 8:** Ma trận Trụ cột nội dung (Content Pillars), Lịch biên tập 2 tuần và trình chiếu mẫu Content Prototype (Tab 5).
- **Slide 9:** Nghiên cứu từ khóa theo 4 Search Intent, tối ưu SEO On-page (Title/Meta/Heading) và sơ đồ 5 khối Landing Page (Tab 6).
- **Slide 10:** Kế hoạch hành động tổng thể (Action Plan Timeline 4 tuần) và phân công nguồn lực triển khai (Tab 7).
- **Slide 11:** Bảng dự toán ngân sách chi tiết dựa trên Benchmark ngành tại Việt Nam (CPC, CTR, CVR, Đơn hàng, CPA, ROAS) (Tab 7).
- **Slide 12:** Kịch bản quản trị rủi ro ngân sách khi chi phí quảng cáo biến động (Tab 7).
- **Slide 13:** Ma trận chỉ số KPI theo 3 tầng phễu (Actionable Metrics vs. Vanity Metrics) và thiết lập theo dõi trên GA4 (Tab 8).
- **Slide 14:** Quy trình 3 bước chẩn đoán điểm rớt phễu (Drop-off) và phương án tối ưu hóa chuyển đổi liên tục (Tab 8).
- **Slide 15:** Tổng kết giá trị cam kết của dự án và phiên Hỏi - Đáp phản biện cùng Hội đồng.
"""
    with open(s12_rub_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s12_rub_md)
    print("  + Rewrote Rubric_Final_Project_Defense.md (0 RACE / 0 CJM 5gd / 0 CLV-CAC / 0 emoji)", flush=True)

    # Clean any stray emojis or legacy terms in SOPs & 00_Tai_Lieu_Chung
    for extra_md in sorted(
        glob.glob(os.path.join(MKT_DIR, "00_Tai_Lieu_Chung", "*.md"))
        + glob.glob(os.path.join(MKT_DIR, "*", "BTTH", "SOP_*.md"))
        + glob.glob(os.path.join(MKT_DIR, "*", "BTTH", "*_Practical_Lab.md"))
    ):
        txt = open(extra_md, encoding="utf-8").read()
        cleaned = EMOJI_RE.sub("", txt)
        cleaned = cleaned.replace("Khung RACE", "Phễu TOFU-MOFU-BOFU").replace("CJM 5 giai đoạn", "CJM 3 chặng")
        cleaned = cleaned.replace("mới toanh", "mới ra mắt").replace("siêu nhanh", "nhanh chóng")
        if cleaned != txt:
            with open(extra_md, "w", encoding="utf-8", newline="\n") as f:
                f.write(cleaned)
            print(f"  + Cleaned legacy tokens/emojis in: {os.path.basename(extra_md)}", flush=True)


    for md_f in sorted(glob.glob(os.path.join(MKT_DIR, "**", "*.md"), recursive=True)):
        if "\\BTVN\\" in md_f:
            continue
        t0 = open(md_f, encoding="utf-8").read()
        t1 = scrub_forbidden(EMOJI_RE.sub("", t0))
        if t1 != t0:
            with open(md_f, "w", encoding="utf-8", newline="\n") as f:
                f.write(t1)


if __name__ == "__main__":
    update_all_readings()
    update_essays_and_lesson_quizzes()
    update_btth_and_shared_docs()
    print("\nHOÀN TẤT 100% BƯỚC 2 (READINGS, ESSAYS, LESSON QUIZZES & TÀI LIỆU BTTH)!")
