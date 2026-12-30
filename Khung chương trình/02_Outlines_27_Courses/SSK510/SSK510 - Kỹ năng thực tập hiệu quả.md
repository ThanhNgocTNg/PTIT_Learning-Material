import re, glob, sys

SLIDES_DIR = "unpacked/ppt/slides"

# ==== ĐIỀN THEO DESIGN TOKENS ĐÃ TRÍCH Ở GIAI ĐOẠN 1 (không để mặc định
#      nếu template có giá trị khác) ====
SZ_H1 = 2800          # cỡ chữ H1 x100 (VD 2800 = 28pt)
SZ_H2 = 2000
SZ_BODY = 1800
SZ_SMALL_MIN, SZ_SMALL_MAX = 1400, 1600
SZ_AGENDA = 2400
ADJ_NORMAL = 4000     # bo góc khối thường, theo mục 1.4
ADJ_OVAL = 50000      # cố định, không đổi theo template
BRAND_COLOR = "C00000"  # màu chủ đạo đã trích ở mục 1.1
BORDER_NEUTRAL = "D9D9D9"
TEMPLATE_NATIVE_LABELS = set()  # điền các nhãn ALL CAPS có sẵn trong template gốc, nếu có

FAIL = []
def check(desc, condition):
    status = "PASS" if condition else "FAIL"
    if not condition: FAIL.append(desc)
    print(f"[{status}] {desc}")

files = sorted(glob.glob(f"{SLIDES_DIR}/slide*.xml"))
all_xml = {f: open(f, encoding="utf-8").read() for f in files}

# 1) Cấm spcPts làm cơ chế line-spacing
bad = [f for f, c in all_xml.items() if "<a:lnSpc><a:spcPts" in c]
check(f"Không còn <a:lnSpc><a:spcPts> — {len(bad)} file lỗi", len(bad) == 0)

# 2) Placeholder rỗng
empty_ph = []
for f, c in all_xml.items():
    for m in re.finditer(r'<p:sp>((?:(?!</p:s