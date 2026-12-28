# -*- coding: utf-8 -*-
"""
gen_all_8_datasets.py
================================================================================
Trình sinh dữ liệu quan hệ đa bảng quy mô chuẩn Học kỳ I (45.000 – 75.000 dòng/bộ đề,
8 bảng/bộ đề, bảng lớn nhất ~20.000 – 24.500 dòng, mã hóa UTF-8 có BOM) cho toàn bộ
8 Bộ đề theo ngành của học phần PRJ101 - Dự án kinh doanh số 1 (Bán hàng số) (QTKD K26):
- Mở trực tiếp mượt mà trên cả Google Sheets, Microsoft Excel và Lark Sheet (chuẩn DA101).
- Tiêm đầy đủ 11 lỗi chất lượng dữ liệu Tầng 1 theo 6 chiều Data Quality.
- Cài đặt chính xác 6 Vấn đề kinh doanh ẩn liên bảng Tầng 2 + Cơ hội + Mùa vụ cho từng ngành
  (bám sát phễu Digital Marketing MKT101 + Kỹ năng Bán hàng & Xử lý từ chối SEL101 +
   Quản trị vận hành MAN101 + Phân tích phản hồi văn bản tiếng Việt tự nhiên AI101).
- Tự động sinh ERD.md, data_dictionary.md (tính % trống & ví dụ mẫu trực tiếp từ CSV thành phẩm)
  và lưu tệp thống kê thực chứng prj101_dataset_stats.json cho RFP, Mẫu báo cáo & Đáp án GV.
================================================================================
"""

import csv
import datetime as dt
import json
import os
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from prj101_master_spec import CASES, CASES_ROOT_DIR, MANIFEST_JSON

LAST_NAMES = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý"]
MID_NAMES = ["Văn", "Thị", "Minh", "Hoàng", "Ngọc", "Thanh", "Quốc", "Gia", "Thu", "Đức", "Hải", "Phương", "Tuấn", "Khánh", "Bảo"]
FIRST_NAMES = ["An", "Bình", "Chi", "Dũng", "Đạt", "Giang", "Hà", "Hải", "Hiếu", "Hương", "Khoa", "Lan", "Linh", "Long", "Mai", "Nam", "Ngân", "Nhung", "Phúc", "Quân", "Sơn", "Thảo", "Trang", "Trung", "Tú", "Uyên", "Việt", "Vy", "Yến"]

PROVINCES_CLEAN = [
    ("TP. Hồ Chí Minh", "Miền Nam"),
    ("Hà Nội", "Miền Bắc"),
    ("Đà Nẵng", "Miền Trung"),
    ("Hải Phòng", "Miền Bắc"),
    ("Cần Thơ", "Miền Nam"),
    ("Bình Dương", "Miền Nam"),
    ("Đồng Nai", "Miền Nam"),
    ("Khánh Hòa", "Miền Trung"),
    ("Nghệ An", "Miền Trung"),
    ("Thanh Hóa", "Miền Trung"),
    ("Thừa Thiên Huế", "Miền Trung"),
    ("Bà Rịa - Vũng Tàu", "Miền Nam"),
    ("Quảng Ninh", "Miền Bắc"),
    ("Bắc Ninh", "Miền Bắc"),
]

PROVINCE_DIRTY_VARIANTS = {
    "TP. Hồ Chí Minh": ["HCM", "Sài Gòn", "tp.hcm", "TP HCM"],
    "Hà Nội": ["Ha Noi", "HN", "hà nội"],
    "Khánh Hòa": ["Nha Trang", "Khanh Hoa", "Khánh Hoà"],
    "Bà Rịa - Vũng Tàu": ["BR-VT", "Vũng Tàu"],
    "Thừa Thiên Huế": ["TT Huế", "Huế"],
    "Đà Nẵng": ["Da Nang", "ĐN"],
}

START_DATE = dt.date(2024, 1, 1)
END_DATE = dt.date(2025, 12, 31)
TOTAL_DAYS = (END_DATE - START_DATE).days + 1


def gen_person_name(rng: random.Random) -> str:
    return f"{rng.choice(LAST_NAMES)} {rng.choice(MID_NAMES)} {rng.choice(FIRST_NAMES)}"


def gen_phone(rng: random.Random, dirty: bool = False) -> str:
    prefixes = ["090", "091", "093", "094", "096", "097", "098", "033", "035", "070", "079", "083", "086"]
    base = rng.choice(prefixes) + f"{rng.randint(0, 9999999):07d}"
    if not dirty:
        return base
    mode = rng.randint(1, 4)
    if mode == 1:
        return "+84" + base[1:]
    if mode == 2:
        return f"{base[:4]} {base[4:7]} {base[7:]}"
    if mode == 3:
        return f"{base[:4]}.{base[4:7]}.{base[7:]}"
    return base[1:]  # mất số 0 đầu khi xuất Excel


def fmt_date_maybe_dirty(rng: random.Random, d: dt.date, dirty_prob: float = 0.025) -> str:
    if rng.random() < dirty_prob:
        return d.strftime("%d/%m/%Y")
    return d.isoformat()


def maybe_dirty_province(rng: random.Random, prov: str, dirty_prob: float = 0.075, missing_prob: float = 0.022) -> str:
    r = rng.random()
    if r < missing_prob:
        return ""
    if r < missing_prob + dirty_prob and prov in PROVINCE_DIRTY_VARIANTS:
        return rng.choice(PROVINCE_DIRTY_VARIANTS[prov])
    return prov


def maybe_pad_space(rng: random.Random, val: str, prob: float = 0.035) -> str:
    if val and rng.random() < prob:
        return (" " + val) if rng.random() < 0.5 else (val + "  ")
    return val


def maybe_case_variant(rng: random.Random, val: str, prob: float = 0.04) -> str:
    if val and rng.random() < prob:
        return val.lower() if rng.random() < 0.5 else val.upper()
    return val


def write_csv_bom(path: str, headers: list[str], rows: list[dict | list]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        for r in rows:
            if isinstance(r, dict):
                w.writerow([r.get(h, "") for h in headers])
            else:
                w.writerow(r)


# ==============================================================================
# CẤU HÌNH ĐẶC THÙ NGÀNH CHO 8 BỘ ĐỀ (MỖI BỘ ĐỀ ĐÚNG 8 BẢNG QUAN HỆ ~58K-72K DÒNG)
# ==============================================================================
DOMAIN_CONFIGS = {
    "01": {
        "sku_prefix": "CM_SKU",
        "skus": [
            ("Áo Thun Cotton Compact", "Áo thun cơ bản", "Phom chuẩn", 199000, 78000),
            ("Áo Polo Excool Khử Mùi", "Áo Polo", "Phom chuẩn", 299000, 118000),
            ("Áo Polo Thể Thao AirMax 2025", "Áo Polo", "Phom ôm mới 2025", 329000, 128000),
            ("Quần Short Chạy Bộ 5 Inch", "Quần thể thao", "Phom chuẩn", 249000, 96000),
            ("Quần Chạy Bộ Pro 2025", "Quần thể thao", "Phom ôm mới 2025", 289000, 112000),
            ("Quần Lót Nam Trunk Modal (Combo 3)", "Đồ lót nam", "Phom chuẩn", 279000, 95000),
            ("Tất Thể Thao Cổ Ngắn Kháng Khuẩn (Combo 4)", "Phụ kiện tất", "Co giãn chuẩn", 139000, 44000),
            ("Quần Dài Kaki Excool Co Giãn", "Quần dài nam", "Phom chuẩn", 449000, 178000),
        ],
        "channels": ["Website D2C", "Shopee Mall", "TikTok Shop", "Zalo OA & Facebook Inbox"],
        "acq_sources": ["Google Search SEO/Ads", "Facebook Ads", "TikTok Ads CMNEW60K", "Zalo OA Chăm sóc", "Khách cũ giới thiệu"],
        "objections": [
            "Ngại mua online không vừa size bụng/vai",
            "Phí vận chuyển đơn lẻ cao, hỏi mã freeship",
            "So sánh giá rẻ hơn trên phiên săn sale sàn TMĐT",
            "Băn khoăn chất vải mặc mùa hè có nóng bí không",
            "Hỏi thủ tục đổi size tận nơi 60 ngày có mất phí không",
        ],
        "bad_reviews_special": [
            "Quần Chạy Bộ Pro 2025 và Polo AirMax phom nhỏ hơn bảng size 1 cỡ, mặc bị kích bụng phải gọi đổi size.",
            "Bảng quy đổi cân nặng trên web chưa cập nhật cho phom mới 2025, mình mặc size L bản cũ vừa mà bản mới chật cứng.",
            "Đặt trên trang điện thoại tải ảnh rất nặng và xoay mãi ở bước thanh toán mới bấm được.",
        ],
        "good_reviews": [
            "Vải mặc thoáng mát, đóng gói chỉn chu, tư vấn viên gợi ý mua kèm combo đồ lót và tất rất tiết kiệm.",
            "Đổi size tận nhà nhanh gọn, bưu tá giao áo mới và thu áo cũ cùng lúc đúng cam kết.",
            "Form áo Polo Excool mặc đi làm hay chơi thể thao đều lịch sự, sẽ ủng hộ tiếp.",
        ],
    },
    "02": {
        "sku_prefix": "CC_SKU",
        "skus": [
            ("Nước Tẩy Trang Bí Đao 500ml", "Làm sạch da dầu mụn", "45 ngày", 295000, 108000),
            ("Gel Rửa Mặt Bí Đao 310ml", "Làm sạch da dầu mụn", "50 ngày", 295000, 105000),
            ("Cà Phê Đắk Lắk Làm Sạch Da Chết Cơ Thể 200ml", "Chăm sóc cơ thể", "45 ngày", 125000, 46000),
            ("Nước Dưỡng Tóc Tinh Dầu Bưởi 140ml", "Chăm sóc tóc", "35 ngày", 165000, 58000),
            ("Tinh Chất Nghệ Hưng Yên C22 (Công thức v2)", "Tinh chất sáng da", "40 ngày", 465000, 175000),
            ("Serum Phục Hồi Bí Đao B5 (Công thức v2)", "Tinh chất phục hồi", "40 ngày", 395000, 148000),
            ("Sữa Chống Nắng Bí Đao Quang Phổ Rộng 50ml", "Chống nắng", "35 ngày", 395000, 152000),
            ("Bơ Dưỡng Thể Cà Phê Đắk Lắk 200ml", "Chăm sóc cơ thể", "50 ngày", 215000, 79000),
        ],
        "channels": ["Website Chính hãng", "Shopee Mall", "TikTok Shop", "Beauty Chat Inbox/Zalo"],
        "acq_sources": ["Mega KOL Livestream MEGA45", "Macro KOL Review", "Micro/Nano KOC Chia sẻ thật", "Google Search Thành phần da", "Facebook Beauty Ads"],
        "objections": [
            "Da nhạy cảm sợ mua chai fullsize về dùng không hợp không đổi trả được",
            "Đang phân vân không biết kết hợp Vitamin C nghệ với B5 sáng tối thế nào",
            "Chờ lâu quá chưa thấy tư vấn viên trả lời loại da dầu mụn ẩn",
            "Đợi ngày đôi săn mã giảm 45% giống trên livestream ngôi sao",
            "Hỏi phụ nữ mang thai dùng nước dưỡng tóc tinh dầu bưởi được không",
        ],
        "bad_reviews_special": [
            "Chai Serum lô mới tháng 4/2025 mùi nồng hơn lô cũ, thoa lên vùng má bị châm chích đỏ nhẹ phải xin hoàn hàng.",
            "Mình dùng bản cũ rất êm mà mua chai lô công thức v2 mới ra bị kích ứng mẩn đỏ dưới cằm.",
            "Nhắn tin hỏi chu trình cho da dầu lúc 9h tối mà gần 1 tiếng sau mới có người đáp nên mình thoát ra.",
        ],
        "good_reviews": [
            "Tẩy trang bí đao dịu nhẹ sạch sâu, kết hợp tẩy da chết cà phê Đắk Lắk da mịn hẳn, hàng thuần chay rất ưng.",
            "Biết sản phẩm qua bạn KOC da dầu mụn review chi tiết, dùng hết 2 chai rồi vẫn mua tiếp.",
            "Nước dưỡng tóc bưởi giảm gãy rụng rõ sau 1 tháng, mùi thơm tự nhiên dễ chịu.",
        ],
    },
    "03": {
        "sku_prefix": "HL_ITEM",
        "skus": [
            ("Phin Sữa Đá", "Cà phê truyền thống", "Giá vốn thấp 24%", 39000, 9500),
            ("Bạc Xỉu Đá", "Cà phê truyền thống", "Giá vốn thấp 25%", 39000, 9800),
            ("Trà Sen Vàng", "Trà đặc trưng", "Giá vốn chuẩn 28%", 55000, 15400),
            ("Trà Thạch Đào", "Trà trái cây", "Giá vốn chuẩn 29%", 55000, 15900),
            ("Freeze Trà Xanh", "Đá xay", "Giá vốn chuẩn 30%", 65000, 19500),
            ("Bánh Mì Que Pate Nóng", "Bánh mặn ăn kèm", "Giá vốn 38%", 25000, 9500),
            ("Bánh Tiramisu Cà Phê", "Bánh ngọt tráng miệng", "Giá vốn cao 46%", 39000, 18000),
            ("Bánh Mousse Đào", "Bánh ngọt tráng miệng", "Giá vốn cao 47%", 39000, 18400),
        ],
        "channels": ["Tại quầy POS", "App Thành viên (Đặt trước)", "App Giao đồ ăn (Grab/ShopeeFood)"],
        "acq_sources": ["Quảng cáo đồng giá INSTALL19K", "Quét QR tại quầy thu ngân", "Facebook/TikTok Promo Trà chiều", "Bạn bè đồng nghiệp mời nhóm", "Tìm kiếm bản đồ Google Maps"],
        "objections": [
            "Giờ nghỉ trưa/sáng xếp hàng chờ lấy nước quá lâu sợ trễ giờ chấm công",
            "Phí giao hàng đơn lẻ 1 ly về văn phòng cao, chưa đủ người gom đơn nhóm",
            "App thành viên ít ưu đãi combo bánh nước hấp dẫn hơn App giao đồ ăn ngoài",
            "Ngại gọi thêm bánh ngọt vì không được nhân viên quầy giới thiệu mức tiết kiệm combo",
            "Buổi chiều uống cà phê sợ mất ngủ, chưa biết quán có dòng trà ít ngọt nào hợp",
        ],
        "bad_reviews_special": [
            "Sáng 8h30 ở cửa hàng văn phòng chờ hơn 20 phút chưa có ly Phin Sữa Đá, quầy ưu tiên đóng hàng chục đơn shipper.",
            "Đặt qua App giao hàng lúc cao điểm sáng bị trễ gần nửa tiếng đá tan nhạt hết vị trà.",
            "Nhân viên thu ngân chỉ bấm món thu tiền rất nhanh, không hỏi nâng size hay giới thiệu combo bánh sáng.",
        ],
        "good_reviews": [
            "Đặt trước trên App Thành viên ghé quầy nhận ngay không phải xếp hàng, combo Trà Sen Vàng và bánh mì que rất hợp.",
            "Bạn thu ngân gợi ý nâng cỡ ly lớn thêm 6.000đ và mua kèm bánh giảm giá rất nhiệt tình.",
            "Đặt gói trà chiều 8 ly cho phòng họp lúc 15h được đóng khay cẩn thận, giao đúng giờ.",
        ],
    },
    "04": {
        "sku_prefix": "CPS_SKU",
        "skus": [
            ("Smartphone Flagship Pro Max 256GB", "Điện thoại cao cấp", "NCC Chính hãng A", 29990000, 27600000),
            ("Smartphone Galaxy Ultra 5G 256GB", "Điện thoại cao cấp", "NCC Chính hãng S", 26990000, 24650000),
            ("Laptop Văn Phòng Sinh Viên M3 16GB", "Laptop mỏng nhẹ", "NCC Chính hãng A", 25490000, 23200000),
            ("Smartphone Tầm Trung Pin Khỏe 5G", "Điện thoại phổ thông", "NCC Chính hãng X", 7990000, 7050000),
            ("Tai Nghe Chống Ồn True Wireless", "Phụ kiện âm thanh", "NCC Phụ kiện Chuẩn", 2490000, 1650000),
            ("Combo Kính Cường Lực & Ốp Chống Sốc", "Phụ kiện bảo vệ", "NCC Phụ kiện Chuẩn", 690000, 240000),
            ("Củ Cáp Sạc Nhanh 65W Đa Cổng (PK_FAST09)", "Phụ kiện sạc cáp", "PK_FAST09", 590000, 230000),
            ("Gói Bảo Hành Mở Rộng 1 Đổi 1 VIP 12 Tháng", "Dịch vụ bảo hành", "Dịch vụ Nội bộ", 1490000, 420000),
        ],
        "channels": ["Showroom Chốt từ Lead O2O", "Showroom Khách vãng lai", "Website Giao tận nơi", "Tư vấn Chat/Hotline Chốt đơn"],
        "acq_sources": ["Google Search Thu cũ / Giá máy", "Website Bảng định giá Trade-in", "Facebook Minigame Săn quà", "YouTube/TikTok Reviewer Công nghệ", "Khách hàng Smember cũ"],
        "objections": [
            "Chưa biết máy cũ của mình thu lại được khoảng bao nhiêu tiền nên ngại đi ra cửa hàng",
            "So sánh giá máy trần trên sàn TMĐT ngày đôi rẻ hơn tại showroom vài trăm nghìn",
            "Lo thủ tục duyệt hồ sơ trả góp 0% tại quầy rườm rà hoặc bị từ chối mất công đi",
            "Ra showroom cuối tuần nhưng màu Titan 256GB đang tìm lại báo tạm hết hàng",
            "Thấy giá gói bảo hành mở rộng và combo ốp kính cao nên chỉ muốn mua máy trần",
        ],
        "bad_reviews_special": [
            "Để lại SĐT hỏi thu cũ lên đời trên web từ trưa mà tối muộn mới có bạn gọi lại thì mình đã mua bên khác rồi.",
            "Củ sạc nhanh mã PK_FAST09 mua kèm dùng 10 ngày bị nóng ran và tự ngắt sạc liên tục phải mang đi đổi.",
            "Tư vấn online không dặn trước điều kiện thẻ tín dụng trả góp, làm mình chạy ra cửa hàng lại không làm hồ sơ được.",
        ],
        "good_reviews": [
            "Bạn tư vấn gửi ngay bảng khung giá thu cũ 4 mức rõ ràng trong 10 phút và đặt lịch sẵn, ra quầy 20 phút là lên đời xong.",
            "Nhân viên showroom giải thích rất hợp lý lợi ích gói bảo hành 1 đổi 1 và dán sẵn kính cường lực sạch đẹp.",
            "Mua máy chính hãng yên tâm hậu mãi hơn hẳn mua trôi nổi, hỗ trợ chuyển toàn bộ dữ liệu sang máy mới chu đáo.",
        ],
    },
    "05": {
        "sku_prefix": "PNJ_SKU",
        "skus": [
            ("Nhẫn Cầu Hôn Kim Cương GIA 4.5ly Vàng Trắng 18K", "Trang sức Kim cương", "Dịp Cầu hôn", 28500000, 19400000),
            ("Cặp Nhẫn Cưới Chung Đôi Vàng 18K Đính Đá", "Trang sức Cưới", "Mùa Cưới", 16800000, 11700000),
            ("Dây Chuyền Vàng Tây 18K Mặt Ngọc Trai Thanh Lịch", "Trang sức Vàng 18K", "Quà Kỷ niệm / 8-3 / 20-10", 9600000, 6500000),
            ("Lắc Tay Vàng 14K Thiết Kế Trẻ Trung", "Trang sức Vàng 14K", "Tự thưởng / Sinh nhật", 6200000, 4250000),
            ("Bông Tai Kim Cương Tấm Vàng Trắng 18K", "Trang sức Kim cương", "Quà Kỷ niệm", 14500000, 9800000),
            ("Nhẫn Bạc Ý Đính Đá Thời Trang (Giao nhanh Online)", "Trang sức Bạc", "Quà tặng trẻ Online", 890000, 410000),
            ("Vòng Tay Bạc Charm Cung Hoàng Đạo (Online)", "Trang sức Bạc", "Quà tặng trẻ Online", 1250000, 580000),
            ("Nhẫn Tròn Trơn Vàng 24K Ép Vỉ 1 Chỉ", "Vàng 24K Tích trữ", "Tích sản / Quà cưới", 8600000, 8320000),
        ],
        "channels": ["Trung tâm Kim hoàn (Từ lịch hẹn O2O)", "Trung tâm Kim hoàn (Vãng lai)", "Website E-commerce Giao quà", "Tư vấn Chat Zalo/Facebook VIP"],
        "acq_sources": ["Chiến dịch Đặt hẹn Mùa cưới / Lễ kỷ niệm", "Google Search Nhẫn cầu hôn / Quà tặng", "Quảng cáo Facebook Đại trà quanh năm", "Chăm sóc CRM Nhắc ngày kỷ niệm VIP", "Giới thiệu từ người thân"],
        "objections": [
            "Chưa hiểu rõ chênh lệch giữa tỷ lệ thu mua hoàn tiền mặt và thu đổi nâng cấp mẫu mới của vàng 18K",
            "Mua quà tặng bí mật cho bạn gái/vợ nên không biết chính xác cỡ ni ngón tay sợ không vừa",
            "Đặt lịch hẹn online rồi nhưng bận quên mất do không thấy tin nhắn nhắc lịch và gửi mẫu xem trước",
            "Đặt quà online sát ngày 8/3 hoặc Valentine lo giao trễ qua mất ngày kỷ niệm",
            "So sánh tiền công chế tác trang sức thiết kế cao hơn tiệm vàng truyền thống gần nhà",
        ],
        "bad_reviews_special": [
            "Đặt vòng bạc tặng sinh nhật vợ trước lễ 8/3 ba ngày mà qua ngày 10/3 mới giao tới, lỡ mất dịp tặng quà.",
            "Mua nhẫn online ước chừng size bị rộng tuột khỏi tay vì trên trang đặt hàng không có hướng dẫn đo chu vi ngón tay dễ hiểu.",
            "Bạn nhân viên mới ở quầy giải thích quy định thu đổi kim cương và vàng 18K lúc nói 75% lúc nói 82% chưa rõ điều kiện.",
        ],
        "good_reviews": [
            "Được gửi mẫu tham khảo và tin nhắn nhắc lịch hẹn trước 1 ngày, ra cửa hàng có bàn tư vấn riêng rất tinh tế.",
            "Mang nhẫn cưới cũ ra làm sạch siêu âm miễn phí được chị tư vấn gợi ý mẫu bông tai kỷ niệm 5 năm rất ưng ý.",
            "Chính sách giấy kiểm định GIA và quy chế thu đổi nâng cấp in rõ trên hóa đơn điện tử nên rất an tâm.",
        ],
    },
    "06": {
        "sku_prefix": "PRP_CRS",
        "skus": [
            ("Lộ Trình IELTS Từ Mất Gốc Lên 6.5+ Toàn Diện (Combo)", "Lộ trình IELTS dài hạn", "36 tuần", 8900000, 2450000),
            ("Khóa IELTS Nền Tảng Foundation 0 - 5.0", "Khóa IELTS chặng 1", "14 tuần", 3600000, 980000),
            ("Khóa IELTS Chuyên Sâu Chiến Thuật 5.0 - 6.5+", "Khóa IELTS nâng band", "16 tuần", 4500000, 1250000),
            ("Phòng Luyện Đề IELTS Speaking & Writing Chấm Chữa Chi Tiết", "Gói luyện đề bổ trợ", "10 tuần", 2200000, 680000),
            ("Lộ Trình TOEIC 4 Kỹ Năng Mục Tiêu 750+ Cho Sinh Viên", "Lộ trình TOEIC", "20 tuần", 4200000, 1120000),
            ("Khóa TOEIC Cấp Tốc Ra Trường 450 - 650+", "Khóa TOEIC ngắn hạn", "10 tuần", 2400000, 640000),
            ("Tiếng Anh Giao Tiếp Phản Xạ Công Sở Thực Chiến", "Tiếng Anh Giao tiếp", "12 tuần", 3200000, 890000),
            ("Gói Gia Hạn Chấm Chữa Bài Viết & Nói Chuyên Sâu", "Gói tái tục bổ trợ", "8 tuần", 1500000, 430000),
        ],
        "channels": ["Tư vấn Tuyển sinh EC qua Điện thoại & Zalo", "Tự thanh toán trên Website sau Placement Test", "Tái tục Nâng cấp từ Tài khoản Học viên cũ", "Tư vấn Chat Fanpage/Zalo OA"],
        "acq_sources": ["Làm Bài Test Đầu vào Miễn phí trên Web", "Google Search Lộ trình IELTS/TOEIC", "TikTok Minigame Tặng Kho đề PDF", "YouTube Bài giảng Học thuật Mẫu", "Học viên cũ giới thiệu"],
        "objections": [
            "Sợ học trực tuyến một mình dễ nản, bỏ cuộc giữa chừng không ai kèm sát",
            "Học phí gói Combo trọn gói gần 9 triệu đóng một lần hơi nặng với sinh viên",
            "Chưa rõ trình độ hiện tại mất gốc cần bao nhiêu tháng mới kịp kỳ thi xét tốt nghiệp",
            "Làm xong bài test đầu vào tối Chủ nhật chờ mãi không thấy ai giải thích kết quả nên đăng ký trung tâm khác",
            "Băn khoăn bài nói và bài viết học online được chấm sửa chi tiết tới đâu",
        ],
        "bad_reviews_special": [
            "Mình mới mức mất gốc mà bạn tư vấn cứ thuyết phục mua gói nâng cao cấp tốc, học tuần đầu quá tải phải xin hoàn học phí.",
            "Làm bài kiểm tra đầu vào trên điện thoại đến bước cuối bấm nhận kết quả cứ bị đơ nút gửi số điện thoại.",
            "Đăng ký tư vấn từ tối thứ Bảy mà chiều thứ Hai mới có bạn gọi lại thì mình đã chốt học chỗ khác.",
        ],
        "good_reviews": [
            "Làm xong bài test 15 phút là có lộ trình chi tiết và tư vấn viên gọi giải thích điểm yếu từng kỹ năng rất thuyết phục.",
            "Được chia nhỏ học phí trả góp 2 đợt không lãi suất nên sinh viên dễ đăng ký, bài viết được chấm sửa từng lỗi rất kỹ.",
            "Hoàn thành xong chặng Foundation nộp đủ bài chấm chữa thấy tiến bộ rõ nên mình đăng ký tiếp chặng 6.5+.",
        ],
    },
    "07": {
        "sku_prefix": "BTS_SKU",
        "skus": [
            ("Giày Thể Thao Hunter X LiteDash (Phom chuẩn)", "Sneaker Nam Nữ", "Phom chuẩn", 999000, 460000),
            ("Giày Thể Thao Hunter Street Pro v2 (Phom ôm mới 2025)", "Sneaker Thời trang", "Phom ôm nhỏ 0.5 size", 899000, 415000),
            ("Giày Chạy Bộ Hunter Running Cushion", "Giày chạy bộ", "Phom chuẩn", 1190000, 540000),
            ("Sandal Học Đường Bền Bỉ Nam Nữ Sinh", "Sandal Học đường", "Phom chuẩn", 385000, 175000),
            ("Giày Thể Thao Trẻ Em Đế Êm Kháng Khuẩn", "Giày Trẻ em", "Chu kỳ thay 7 tháng", 425000, 190000),
            ("Sandal Trẻ Em Quai Dán Đi Học", "Giày Trẻ em", "Chu kỳ thay 7 tháng", 315000, 142000),
            ("Combo 3 Đôi Vớ Thể Thao Cổ Trung Khử Mùi", "Phụ kiện bán kèm", "Biên cao 62%", 129000, 49000),
            ("Bộ Chai Bọt Vệ Sinh & Xịt Chống Thấm Giày", "Phụ kiện bán kèm", "Biên cao 64%", 169000, 61000),
        ],
        "channels": ["Website Chính hãng", "Shopee Mall", "Livestream TikTok Shop", "Cửa hàng O2O (Nhận/Đổi & Mua tại quầy)"],
        "acq_sources": ["Quảng cáo Facebook/Google Mùa Tựu trường & Tết", "Livestream In-house Tư vấn Phom chân", "Mega Livestream Thuê KOL Ngoài Giảm 38%", "Tìm kiếm trên Sàn TMĐT", "Khách hàng Gia đình thân thiết"],
        "objections": [
            "Mẫu đang thích bấm vào toàn thấy hết size 40-41 trên web chỉ còn size 35 và 44",
            "Sợ mua giày online mang bị kích mũi chân, hỏi có được ra cửa hàng gần nhà đổi size miễn phí không",
            "Đợi phiên Mega Livestream giảm sâu 38% mới chốt chứ không mua ngày thường",
            "Mua giày cho bé lớp 3 không chắc chiều dài bàn chân 20.5cm đi size nào trừ hao mang tất là vừa",
            "Chưa biết chất liệu lưới dòng mới đi mưa nhẹ có dễ vệ sinh không",
        ],
        "bad_reviews_special": [
            "Đôi Hunter Street Pro v2 mới 2025 mũi giày hẹp hơn bản cũ nhiều, đặt đúng size 41 quen thuộc về mang kích đau ngón chân phải đổi.",
            "Bấm từ quảng cáo Facebook vào định mua mà hết sạch từ size 39 đến 42, tốn thời gian chọn mẫu.",
            "Mua trên phiên Mega Live KOL nói nhanh không tư vấn kỹ phom chân nên nhận hàng không vừa phải bấm hoàn trả.",
        ],
        "good_reviews": [
            "Xem live của bạn nhân viên hãng hướng dẫn đo chiều dài chân cm và nhắc tăng 1 size cho dòng Street Pro v2 nên mang vừa in.",
            "Đặt online ghé cửa hàng gần nhà nhận giày được bạn nhân viên tư vấn thêm bộ bọt vệ sinh và vớ thể thao rất tiện.",
            "Giày trẻ em êm và bền, đầu năm học nào nhà mình cũng mua 2 đôi cho bé đi học.",
        ],
    },
    "08": {
        "sku_prefix": "BSE_PKG",
        "skus": [
            ("Gói Quản Trị Công Việc & Dự Án Work+ (30 Users/năm)", "Quản trị công việc", "SME 25-80 NS", 28800000, 6200000),
            ("Gói Quản Trị Công Việc & Dự Án Work+ (80 Users/năm)", "Quản trị công việc", "SME 80-200 NS", 64000000, 12800000),
            ("Gói Quản Trị Nhân Sự Toàn Diện HRM+ (50 Users/năm)", "Quản trị nhân sự", "SME 40-120 NS", 42000000, 9500000),
            ("Gói Quản Trị Bán Hàng & Phễu Khách Hàng CRM+ (30 Users/năm)", "Quản trị bán hàng", "SME 25-100 NS", 36000000, 8100000),
            ("Gói Phê Duyệt Đề Xuất & Chi Phí Nội Bộ Request+ (50 Users/năm)", "Quản trị quy trình", "SME 40-150 NS", 26000000, 5600000),
            ("Bộ Giải Pháp Tích Hợp SME Growth Bundle (Work+ & HRM+)", "Gói tích hợp", "SME 50-200 NS", 62000000, 13500000),
            ("Bộ Giải Pháp Toàn Diện Digital Enterprise Suite (120 Users/năm)", "Gói toàn diện", "SME 100-300 NS", 118000000, 24500000),
            ("Gói Khởi Đầu Micro Starter (<15 Users/năm)", "Gói siêu nhỏ", "Dưới 15 NS - Rủi ro rời bỏ cao", 14400000, 4800000),
        ],
        "channels": ["Bán hàng Tư vấn B2B (SDR -> AE Họp Demo Online)", "AE Họp Tư vấn Trực tiếp tại Doanh nghiệp", "Tái ký & Mở rộng Phân hệ (Customer Success)", "Đối tác Giới thiệu B2B"],
        "acq_sources": ["Quảng cáo Tải 100 Biểu mẫu Excel Miễn phí", "Hội thảo Trực tuyến Webinar Chuyên ngành", "Google Search Từ khóa Phần mềm Quản trị", "Nội dung Case Study Chuyển đổi SME", "Khách hàng Doanh nghiệp Giới thiệu"],
        "objections": [
            "Lo đội ngũ nhân viên lớn tuổi ở xưởng/kho quen dùng Zalo và giấy tờ sẽ phản đối không chịu nhập liệu phần mềm",
            "Ngân sách thuê bao tính theo đầu người hằng năm cao hơn mua phần mềm cài cố định một lần",
            "Băn khoăn dữ liệu khách hàng và bảng lương đặt trên đám mây có an toàn bảo mật không",
            "Muốn yêu cầu viết tùy chỉnh riêng luồng báo cáo đặc thù ngoài tính năng tiêu chuẩn",
            "Buổi Demo chiếu quá nhiều tính năng phức tạp làm Ban Giám đốc thấy ngợp sợ triển khai không nổi",
        ],
        "bad_reviews_special": [
            "Công ty mình chỉ có 11 người chưa có quy trình chuẩn, lúc bán bạn sale giảm giá sâu hứa 3 ngày chạy xong nhưng mua về bỏ trống không ai biết cài đặt.",
            "Buổi Demo bạn tư vấn mở một lúc gần 40 màn hình tính năng nói liên tục mà không đi vào bài toán duyệt vật tư xây dựng của bên mình.",
            "Đăng ký nhận Demo trên web từ chiều thứ Sáu mà chiều thứ Ba tuần sau mới có người gọi lại.",
        ],
        "good_reviews": [
            "Tham dự buổi Webinar ngành phân phối xong được bạn AE đặt câu hỏi đúng điểm nghẽn tồn kho – công nợ và demo rất sát thực tế.",
            "Đội hỗ trợ đồng hành sát 30 ngày đầu giúp 85% nhân viên kích hoạt dùng hằng ngày nên năm thứ 2 công ty gia hạn và mua thêm HRM+.",
            "Ban Giám đốc theo dõi tiến độ dự án và phê duyệt đề xuất trên điện thoại minh bạch, giảm hẳn họp hành thủ công.",
        ],
    },
}


# ==============================================================================
# HÀM SINH 8 BẢNG QUAN HỆ + TIÊM 11 LỖI DQ + CÀI 6 VẤN ĐỀ ẨN CHO TỪNG NGÀNH
# ==============================================================================
def generate_case_ecosystem(case_spec: dict) -> dict:
    cnum = case_spec["case_num"]
    cfg = DOMAIN_CONFIGS[cnum]
    rng = random.Random(case_spec["seed"])
    case_dir = os.path.join(CASES_ROOT_DIR, case_spec["folder"])
    ds_dir = os.path.join(case_dir, "datasets")
    os.makedirs(ds_dir, exist_ok=True)

    # --------------------------------------------------------------------------
    # BẢNG 1: products_catalog.csv (40 - 64 dòng; có 2 dòng khuyết unit_cost do lỗi nhập liệu)
    # --------------------------------------------------------------------------
    products = []
    base_skus = cfg["skus"]
    n_products = 48 if cnum != "08" else 16
    for i in range(1, n_products + 1):
        tpl = base_skus[(i - 1) % len(base_skus)]
        variant_suffix = f" - Mẫu {(i - 1) // len(base_skus) + 1}" if n_products > len(base_skus) else ""
        sku_id = f"{cfg['sku_prefix']}_{i:03d}"
        price = tpl[3]
        cost = "" if i in (7, 15) else tpl[4]  # Lỗi DQ #8: thiếu giá vốn ở 2 SKU
        is_problem_sku = (
            (cnum == "01" and "2025" in tpl[0])
            or (cnum == "02" and "v2" in tpl[0])
            or (cnum == "03" and "Bánh ngọt" in tpl[1])
            or (cnum == "04" and "PK_FAST09" in tpl[0])
            or (cnum == "05" and "Bạc" in tpl[1])
            or (cnum == "06" and "Combo" in tpl[0])
            or (cnum == "07" and "Pro v2" in tpl[0])
            or (cnum == "08" and "Micro Starter" in tpl[0])
        )
        products.append({
            "product_id": sku_id,
            "product_name": tpl[0] + variant_suffix,
            "category": tpl[1],
            "spec_or_segment_note": tpl[2],
            "list_price_vnd": price,
            "unit_cost_vnd": cost,
            "active_from": "2025-02-15" if ("2025" in tpl[0] or "v2" in tpl[0]) else "2024-01-01",
            "_raw_cost": tpl[4],
            "_is_prob": is_problem_sku,
        })

    # --------------------------------------------------------------------------
    # BẢNG 2: marketing_campaigns.csv (30 chiến dịch / chương trình tiếp thị số)
    # --------------------------------------------------------------------------
    campaigns = []
    for idx in range(1, 31):
        src = cfg["acq_sources"][(idx - 1) % len(cfg["acq_sources"])]
        is_vanity_trap = (
            (cnum == "01" and "CMNEW60K" in src)
            or (cnum == "02" and "MEGA45" in src)
            or (cnum == "03" and "INSTALL19K" in src)
            or (cnum == "04" and "Minigame" in src)
            or (cnum == "05" and "Đại trà" in src)
            or (cnum == "06" and "Minigame" in src)
            or (cnum == "07" and "Mega Livestream" in src)
            or (cnum == "08" and "100 Biểu mẫu Excel" in src)
        )
        promo_code = f"PROMO_{cnum}_{idx:02d}"
        if is_vanity_trap:
            promo_code = {
                "01": "CMNEW60K", "02": "MEGA45", "03": "INSTALL19K", "04": "MINIGAME50",
                "05": "FLASHSALE", "06": "FREE_PDF", "07": "MEGALIVE38", "08": "EXCEL100",
            }[cnum]
        start_m = ((idx - 1) % 24) + 1
        yr = 2024 if start_m <= 12 else 2025
        mo = start_m if start_m <= 12 else start_m - 12
        budget = rng.randint(45, 165) * 1000000 if is_vanity_trap else rng.randint(25, 95) * 1000000
        clicks = int(budget / rng.randint(1800, 3200)) if is_vanity_trap else int(budget / rng.randint(4200, 7500))
        campaigns.append({
            "campaign_id": f"CMP_{cnum}_{idx:02d}",
            "campaign_name": f"{src} - Đợt {(idx - 1) // 5 + 1}",
            "source_channel": src,
            "funnel_stage": "TOFU - Thu hút rộng" if is_vanity_trap else ("BOFU - Chuyển đổi" if idx % 2 == 0 else "MOFU - Cân nhắc"),
            "promo_code": promo_code,
            "start_month": f"{yr}-{mo:02d}",
            "spend_vnd": budget,
            "impressions": clicks * rng.randint(28, 55),
            "clicks": clicks,
            "_is_vanity": is_vanity_trap,
        })

    # --------------------------------------------------------------------------
    # BẢNG 3: sales_team_or_stores.csv (24 điểm bán / chuyên viên tư vấn bán hàng)
    # --------------------------------------------------------------------------
    reps = []
    for idx in range(1, 25):
        prov, reg = PROVINCES_CLEAN[(idx - 1) % 6]
        skill_tier = "Kịch bản SPIN & Upsell chuẩn" if idx % 3 != 0 else "Chưa tuân thủ SPIN / Tư vấn rập khuôn"
        if cnum == "06" and idx in (3, 9, 15, 21):
            skill_tier = "Chốt nóng - Tư vấn vượt trình độ thực tế"
        if cnum in ("03", "04", "07") and idx in (3, 6, 9, 11):
            skill_tier = "Điểm bán quá tải / Thiếu gợi ý bán kèm"
        reps.append({
            "rep_or_unit_id": f"UNIT_{cnum}_{idx:02d}",
            "unit_or_rep_name": f"Đội/Điểm bán {case_spec['brand_short']} #{idx:02d} ({gen_person_name(rng)})",
            "city": prov,
            "region": reg,
            "shift_group": "Ca tối (18h-23h)" if idx % 4 == 0 else "Ca hành chính (08h-18h)",
            "tenure_months": rng.randint(2, 5) if idx % 3 == 0 else rng.randint(8, 36),
            "sales_approach_note": skill_tier,
            "_weak": (idx % 3 == 0),
            "_overpromise": (cnum == "06" and idx in (3, 9, 15, 21)),
        })

    # --------------------------------------------------------------------------
    # BẢNG 4: customers.csv (~11.500 khách hàng + ~210 bản ghi thực thể trùng khác mã)
    # --------------------------------------------------------------------------
    n_base_cust = 11200
    customers = []
    for cid in range(1, n_base_cust + 1):
        cmp_obj = rng.choice(campaigns)
        prov, reg = rng.choices(
            PROVINCES_CLEAN,
            weights=[30, 24, 10, 5, 5, 6, 5, 3, 3, 3, 2, 2, 1, 1],
            k=1,
        )[0]
        signup_offset = rng.randint(0, TOTAL_DAYS - 15)
        signup_d = START_DATE + dt.timedelta(days=signup_offset)
        cname = gen_person_name(rng)
        phone_clean = gen_phone(rng, dirty=False)
        email_val = "" if rng.random() < 0.115 else f"khachhang{cid}@example.vn"
        b_year = rng.randint(1978, 2006)
        if rng.random() < 0.0012:
            b_year = rng.choice([1900, 2099])  # Lỗi DQ #9: năm sinh vô lý
        seg = (
            rng.choice(["SME <15 nhân sự", "SME 15-49 nhân sự", "SME 50-150 nhân sự", "SME 151-300 nhân sự"])
            if cnum == "08"
            else rng.choice(["Sinh viên & GenZ", "Nhân viên văn phòng", "Gia đình trẻ", "Khách hàng VIP"])
        )
        if cmp_obj["_is_vanity"] and cnum == "08" and rng.random() < 0.76:
            seg = "SME <15 nhân sự"

        customers.append({
            "customer_id": f"CUS_{cnum}_{cid:05d}",
            "full_name": maybe_pad_space(rng, cname),
            "phone": gen_phone(rng, dirty=True) if rng.random() < 0.125 else phone_clean,
            "email": email_val,
            "province": maybe_dirty_province(rng, prov),
            "customer_segment": seg,
            "first_campaign_id": cmp_obj["campaign_id"],
            "acquisition_source": maybe_case_variant(rng, cmp_obj["source_channel"]),
            "signup_date": fmt_date_maybe_dirty(rng, signup_d),
            "birth_year": b_year,
            "_clean_date": signup_d,
            "_is_vanity": cmp_obj["_is_vanity"],
            "_clean_phone": phone_clean,
            "_clean_name": cname,
            "_clean_prov": prov,
            "_seg": seg,
        })

    # Lỗi DQ #2: Tiêm 210 thực thể trùng nhưng mang mã customer_id mới (tên IN HOA, SĐT +84)
    for dup_i in range(1, 211):
        orig = customers[dup_i * 37 % n_base_cust]
        customers.append({
            "customer_id": f"CUS_{cnum}_{n_base_cust + dup_i:05d}",
            "full_name": orig["_clean_name"].upper(),
            "phone": "+84" + orig["_clean_phone"][1:],
            "email": orig["email"],
            "province": orig["province"],
            "customer_segment": orig["customer_segment"],
            "first_campaign_id": orig["first_campaign_id"],
            "acquisition_source": orig["acquisition_source"],
            "signup_date": orig["_clean_date"].isoformat(),
            "birth_year": orig["birth_year"],
            "_clean_date": orig["_clean_date"],
            "_is_vanity": orig["_is_vanity"],
            "_clean_phone": orig["_clean_phone"],
            "_clean_name": orig["_clean_name"],
            "_clean_prov": orig["_clean_prov"],
            "_seg": orig["_seg"],
        })

    # --------------------------------------------------------------------------
    # BẢNG 5: leads_and_consultations.csv (~13.500 phiên tư vấn bán hàng / Lead phễu MOFU)
    # --------------------------------------------------------------------------
    consultations = []
    n_consults = 13500
    converted_consult_map = {}
    for lid in range(1, n_consults + 1):
        cust = customers[(lid * 13) % len(customers)]
        rep = reps[(lid * 7) % len(reps)]
        c_date = cust["_clean_date"] + dt.timedelta(days=rng.randint(0, max(1, (END_DATE - cust["_clean_date"]).days)))
        if c_date > END_DATE:
            c_date = END_DATE
        hour_slot = rng.choices([9, 11, 14, 16, 19, 21, 22], weights=[12, 14, 14, 13, 15, 18, 14], k=1)[0]
        is_evening_or_weekend = (hour_slot >= 20) or (c_date.weekday() >= 5)

        # Hidden Problem: phản hồi chậm ca tối / cuối tuần làm sập tỷ lệ chốt!
        if is_evening_or_weekend:
            reply_min = rng.randint(35, 240) if cnum != "08" else rng.randint(180, 2880)
        else:
            reply_min = rng.randint(3, 18) if not rep["_weak"] else rng.randint(20, 75)

        if rng.random() < 0.0015:
            reply_min = -5  # Lỗi DQ #9: thời gian phản hồi âm vô lý

        # Xác suất chốt đơn từ tư vấn phụ thuộc trực tiếp vào: (1) tốc độ phản hồi, (2) nguồn Lead vanity, (3) kỹ năng SPIN của rep
        conv_prob = 0.40
        if reply_min > 30:
            conv_prob -= 0.24
        if cust["_is_vanity"]:
            conv_prob -= 0.16
        if rep["_weak"]:
            conv_prob -= 0.10
        conv_prob = max(0.03, min(0.62, conv_prob))
        is_converted = rng.random() < conv_prob

        obj_text = "Khách đồng ý chốt sau khi được giải đáp rõ lợi ích & chính sách" if is_converted else rng.choice(cfg["objections"])
        consult_id = f"LEAD_{cnum}_{lid:05d}"
        if is_converted:
            converted_consult_map[lid] = (consult_id, cust, rep, c_date)

        consultations.append({
            "consultation_id": consult_id,
            "customer_id": cust["customer_id"],
            "rep_or_unit_id": rep["rep_or_unit_id"],
            "campaign_id": cust["first_campaign_id"],
            "contact_date": fmt_date_maybe_dirty(rng, c_date),
            "contact_hour": hour_slot,
            "device_or_touchpoint": rng.choice(["Mobile Web", "Zalo/Inbox Chat", "Desktop Web", "Hotline/Showroom"]),
            "first_reply_minutes": reply_min,
            "objection_or_topic": obj_text,
            "consultation_outcome": "Chốt đơn thành công" if is_converted else "Chưa chốt - Rơi phễu",
        })

    # --------------------------------------------------------------------------
    # BẢNG 6 & BẢNG 7: orders.csv (~16.800 đơn) & order_items.csv (~23.500 dòng chi tiết)
    # --------------------------------------------------------------------------
    orders = []
    order_items = []
    n_target_orders = 16600
    conv_keys = list(converted_consult_map.keys())

    for oid in range(1, n_target_orders + 1):
        if oid <= len(conv_keys):
            consult_id, cust, rep, o_date = converted_consult_map[conv_keys[oid - 1]]
        else:
            consult_id = ""  # Thiếu tự nhiên: khách tự đặt trực tiếp không qua tư vấn viên
            cust = rng.choice(customers)
            # Hidden Problem: Khách từ chiến dịch Vanity săn voucher gần như KHÔNG mua lại lần 2!
            if cust["_is_vanity"] and rng.random() < 0.84:
                cust = rng.choice([c for c in customers[:2500] if not c["_is_vanity"]] or customers)
            rep = reps[(oid * 5) % len(reps)]
            days_after = rng.randint(0, max(1, (END_DATE - cust["_clean_date"]).days))
            o_date = cust["_clean_date"] + dt.timedelta(days=days_after)

        ch = rng.choice(cfg["channels"])
        # Hidden Problem Case 01 / Case 06: sập chuyển đổi Mobile Web Q2/2025
        platform = rng.choices(["Mobile Web", "App / Sàn TMĐT", "Desktop Web", "Tại quầy O2O"], weights=[34, 34, 18, 14], k=1)[0]
        if cnum in ("01", "06") and dt.date(2025, 4, 1) <= o_date <= dt.date(2025, 6, 20) and platform == "Mobile Web":
            if rng.random() < 0.52:
                platform = "App / Sàn TMĐT"

        # Chọn 1 - 3 dòng sản phẩm cho đơn hàng (rep giỏi SPIN/Upsell bán được 2-3 món combo nhiều hơn!)
        n_lines = rng.choices([1, 2, 3], weights=[42, 40, 18] if not rep["_weak"] else [78, 18, 4], k=1)[0]
        chosen_prods = rng.sample(products, k=min(n_lines, len(products)))
        # Từ tháng 03/2025 ưu tiên xuất hiện SKU mới để sinh tín hiệu vấn đề ẩn lô hàng/phom mới
        if o_date >= dt.date(2025, 3, 1) and rng.random() < 0.34:
            prob_prods = [p for p in products if p["_is_prob"]]
            if prob_prods:
                chosen_prods[0] = rng.choice(prob_prods)

        order_id = f"ORD_{cnum}_{oid:05d}"
        gross_amt = 0
        has_prob_item = False
        for line_no, pr in enumerate(chosen_prods, 1):
            qty = 1 if cnum in ("04", "05", "06", "08") else rng.choices([1, 2, 3], weights=[72, 22, 6], k=1)[0]
            u_price = pr["list_price_vnd"]
            if rng.random() < 0.0008:
                qty = -1  # Lỗi DQ #9: số lượng âm
            if rng.random() < 0.0007:
                u_price = 0  # Lỗi DQ #9: đơn giá = 0
            line_amt = max(0, qty * u_price)
            gross_amt += line_amt
            if pr["_is_prob"]:
                has_prob_item = True

            prod_fk = "SKU999_ORPHAN" if rng.random() < 0.0016 else pr["product_id"]  # Lỗi DQ #11: khóa ngoại mồ côi
            size_or_tier = (
                rng.choice(["S", "M", "L", "XL", "2XL"]) if cnum == "01"
                else (rng.choice(["36", "37", "38", "39", "40", "41", "42", "43"]) if cnum == "07"
                      else (rng.choice(["Ni 10", "Ni 12", "Ni 14", "Ni 16", "Chuẩn"]) if cnum == "05" else "Tiêu chuẩn"))
            )
            batch_or_note = ("BATCH_2025_V2" if (o_date >= dt.date(2025, 3, 20) and pr["_is_prob"]) else "BATCH_STD_V1")
            order_items.append({
                "order_item_id": f"ITEM_{cnum}_{len(order_items) + 1:06d}",
                "order_id": order_id,
                "product_id": prod_fk,
                "size_or_option": size_or_tier,
                "batch_or_version": batch_or_note,
                "quantity": qty,
                "unit_price_vnd": u_price,
                "line_subtotal_vnd": line_amt,
            })

        # Khuyến mại & Phí kênh (cài bẫy bào mòn biên lợi nhuận kênh App / TikTok / Mega KOL)
        voucher_code = ""
        discount_vnd = 0
        if cust["_is_vanity"] and rng.random() < 0.72:
            voucher_code = {
                "01": "CMNEW60K", "02": "MEGA45", "03": "INSTALL19K", "04": "MINIGAME50",
                "05": "FLASHSALE", "06": "FREE_PDF", "07": "MEGALIVE38", "08": "EXCEL100",
            }[cnum]
            if rng.random() < 0.05:
                voucher_code = voucher_code.lower()  # Lỗi DQ #11: lệch hoa/thường mã khuyến mại
            discount_vnd = min(int(gross_amt * 0.36), 60000 if cnum == "01" else int(gross_amt * 0.35))
        elif rng.random() < 0.24:
            voucher_code = f"PROMO_{cnum}_02"
            discount_vnd = int(gross_amt * 0.10)

        is_high_fee_channel = any(k in ch for k in ["TikTok", "Giao đồ ăn", "Shopee"])
        channel_fee_vnd = int(gross_amt * (0.22 if is_high_fee_channel and o_date >= dt.date(2024, 7, 1) else (0.11 if is_high_fee_channel else 0.02)))
        net_rev = max(0, gross_amt - discount_vnd)

        deliv_d = o_date + dt.timedelta(days=rng.randint(1, 5))
        if rng.random() < 0.0035:
            deliv_d = o_date - dt.timedelta(days=2)  # Lỗi DQ #10: ngày hoàn tất < ngày đặt

        # Trạng thái đơn (cài bất thường hủy/bom/churn cho từng ngành)
        status = "Hoàn tất"
        if cnum == "03" and rep["rep_or_unit_id"].endswith("10") and o_date >= dt.date(2024, 9, 1) and rng.random() < 0.16:
            status = "Đã hủy tại quầy"
        elif cnum == "08" and cust["_seg"] == "SME <15 nhân sự" and rng.random() < 0.62:
            status = "Không gia hạn năm 2 (Churn)"
        elif cust["_is_vanity"] and rng.random() < 0.14:
            status = "Giao thất bại / Hoàn hủy"
        elif rng.random() < 0.045:
            status = "Giao thất bại / Hoàn hủy"

        orders.append({
            "order_id": order_id,
            "customer_id": cust["customer_id"],
            "consultation_id": consult_id,
            "rep_or_unit_id": rep["rep_or_unit_id"],
            "sales_channel": maybe_pad_space(rng, maybe_case_variant(rng, ch)),
            "platform": platform,
            "order_date": fmt_date_maybe_dirty(rng, o_date),
            "completed_date": "" if "thất bại" in status or "hủy" in status else deliv_d.isoformat(),
            "voucher_code": voucher_code,
            "gross_amount_vnd": gross_amt,
            "discount_amount_vnd": discount_vnd,
            "channel_and_ship_fee_vnd": channel_fee_vnd,
            "net_revenue_vnd": "" if rng.random() < 0.003 else net_rev,  # Lỗi DQ #8: khuyết net_revenue tính lại được
            "order_status": status,
            "_has_prob_item": has_prob_item,
            "_o_date": o_date,
            "_rep": rep,
        })

    # Lỗi DQ #1: Tiêm ~70 dòng trùng lặp hoàn toàn vào bảng orders.csv
    for d_idx in range(70):
        orders.append(dict(orders[d_idx * 197 % n_target_orders]))

    # --------------------------------------------------------------------------
    # BẢNG 8: aftersales_reviews_and_traffic.csv (~4.200 phản hồi, đổi trả & tín hiệu phễu)
    # --------------------------------------------------------------------------
    reviews = []
    for r_idx, ord_obj in enumerate(orders[: n_target_orders]):
        trigger_prob = 0.44 if (ord_obj["_has_prob_item"] and ord_obj["_o_date"] >= dt.date(2025, 3, 1)) else (0.35 if ord_obj["_rep"]["_overpromise"] else 0.21)
        if rng.random() > trigger_prob:
            continue

        is_negative = (
            (ord_obj["_has_prob_item"] and ord_obj["_o_date"] >= dt.date(2025, 3, 1) and rng.random() < 0.72)
            or (ord_obj["_rep"]["_overpromise"] and rng.random() < 0.68)
            or ("Churn" in ord_obj["order_status"])
            or (rng.random() < 0.14)
        )
        if is_negative:
            rating = rng.choice([1, 2])
            ret_flag = "Yêu cầu đổi trả / Hoàn phí" if rng.random() < 0.68 else "Phàn nàn dịch vụ"
            ret_cost = rng.choice([35000, 45000, 65000, 120000]) if "đổi trả" in ret_flag else 0
            comment = rng.choice(cfg["bad_reviews_special"])
        else:
            rating = rng.choice([4, 5, 5])
            ret_flag = "Không đổi trả"
            ret_cost = 0
            comment = rng.choice(cfg["good_reviews"])

        rev_d = ord_obj["_o_date"] + dt.timedelta(days=rng.randint(2, 18))
        reviews.append({
            "feedback_id": f"FB_{cnum}_{len(reviews) + 1:05d}",
            "order_id": ord_obj["order_id"],
            "customer_id": ord_obj["customer_id"],
            "feedback_date": fmt_date_maybe_dirty(rng, min(rev_d, END_DATE)),
            "star_rating": rating,
            "aftersales_action": ret_flag,
            "return_or_support_cost_vnd": ret_cost,
            "customer_verbatim_comment": comment,
        })

    # --------------------------------------------------------------------------
    # GHI ĐỦ 8 BẢNG CSV CHUẨN UTF-8-SIG (BỎ CÁC CỘT NỘI BỘ BẮT ĐẦU BẰNG '_')
    # --------------------------------------------------------------------------
    table_defs = [
        ("products_catalog.csv", "Danh mục sản phẩm / gói giải pháp, giá niêm yết và giá vốn", products),
        ("marketing_campaigns.csv", "Chiến dịch Digital Marketing, kênh nguồn, ngân sách, lượt hiển thị & nhấp chuột", campaigns),
        ("sales_team_or_stores.csv", "Danh sách điểm bán / chuyên viên tư vấn bán hàng, ca trực và ghi chú phương pháp", reps),
        ("customers.csv", "Hồ sơ khách hàng, phân khúc, tỉnh/thành, kênh thu hút đầu tiên và thông tin liên hệ", customers),
        ("leads_and_consultations.csv", "Nhật ký Lead & phiên tư vấn bán hàng (thời gian phản hồi, lý do từ chối, kết quả chốt)", consultations),
        ("orders.csv", "Bảng giao dịch đơn hàng / hợp đồng tổng hợp đa kênh (Header)", orders),
        ("order_items.csv", "Bảng chi tiết từng dòng sản phẩm, kích cỡ/tùy chọn và mã lô trong đơn hàng (Line Items)", order_items),
        ("aftersales_reviews.csv", "Dữ liệu đánh giá sao, yêu cầu đổi trả/hoàn phí sau bán và bình luận tiếng Việt tự nhiên", reviews),
    ]

    table_stats = []
    total_case_rows = 0
    for fname, desc, data_list in table_defs:
        headers = [k for k in data_list[0].keys() if not k.startswith("_")]
        out_csv = os.path.join(ds_dir, fname)
        write_csv_bom(out_csv, headers, data_list)
        total_case_rows += len(data_list)

        # Đọc ngược lại chính file CSV thành phẩm để tính % trống & lấy ví dụ thật 100%
        with open(out_csv, encoding="utf-8-sig") as rf:
            saved_rows = list(csv.DictReader(rf))
        col_profiles = []
        for h in headers:
            empty_cnt = sum(1 for r in saved_rows if str(r[h]).strip() == "")
            pct_empty = (empty_cnt / len(saved_rows)) * 100 if saved_rows else 0.0
            sample_val = next((str(r[h]).strip() for r in saved_rows if str(r[h]).strip() != ""), "")
            if len(sample_val) > 48:
                sample_val = sample_val[:45] + "..."
            col_profiles.append({
                "col": h,
                "empty_pct": f"{pct_empty:.1f}%",
                "sample": sample_val,
            })

        table_stats.append({
            "filename": fname,
            "table_name": fname.replace(".csv", ""),
            "description": desc,
            "rows": len(saved_rows),
            "cols": len(headers),
            "col_profiles": col_profiles,
        })

    # --------------------------------------------------------------------------
    # TỰ ĐỘNG SINH ERD.md & data_dictionary.md CHUẨN HỌC KỲ I (XLOOKUP & PIVOT DASHBOARD)
    # --------------------------------------------------------------------------
    erd_md = f"""# Sơ đồ Quan hệ Dữ liệu (ERD) — {case_spec['brand_short']} (`PRJ101`)

> **Lưu ý học thuật:** Bộ dữ liệu giả định giai đoạn `01/2024 – 12/2025` gồm **8 bảng quan hệ ({total_case_rows:,} dòng)** được thiết kế riêng cho học phần `PRJ101 - Dự án kinh doanh số 1 (Bán hàng số)`. Quy mô từng bảng dưới 25.000 dòng để đội tư vấn có thể mở và xử lý trực tiếp trên **Excel, Google Sheets hoặc Lark Sheet/Base** (theo chuẩn môn `DA101`).

```mermaid
erDiagram
    marketing_campaigns ||--o{{ customers : "first_campaign_id"
    marketing_campaigns ||--o{{ leads_and_consultations : "campaign_id"
    customers ||--o{{ leads_and_consultations : "customer_id"
    sales_team_or_stores ||--o{{ leads_and_consultations : "rep_or_unit_id"
    customers ||--o{{ orders : "customer_id"
    leads_and_consultations ||--o| orders : "consultation_id"
    sales_team_or_stores ||--o{{ orders : "rep_or_unit_id"
    orders ||--||{{ order_items : "order_id"
    products_catalog ||--o{{ order_items : "product_id"
    orders ||--o{{ aftersales_reviews : "order_id"
    customers ||--o{{ aftersales_reviews : "customer_id"

    products_catalog {{
        string product_id PK
        string product_name
        string category
        int list_price_vnd
        int unit_cost_vnd
    }}
    marketing_campaigns {{
        string campaign_id PK
        string source_channel
        string funnel_stage
        string promo_code
        int spend_vnd
    }}
    sales_team_or_stores {{
        string rep_or_unit_id PK
        string city
        string shift_group
        string sales_approach_note
    }}
    customers {{
        string customer_id PK
        string first_campaign_id FK
        string province
        string customer_segment
        date signup_date
    }}
    leads_and_consultations {{
        string consultation_id PK
        string customer_id FK
        string rep_or_unit_id FK
        string campaign_id FK
        int first_reply_minutes
        string objection_or_topic
        string consultation_outcome
    }}
    orders {{
        string order_id PK
        string customer_id FK
        string consultation_id FK
        string rep_or_unit_id FK
        string sales_channel
        date order_date
        int gross_amount_vnd
        int net_revenue_vnd
        string order_status
    }}
    order_items {{
        string order_item_id PK
        string order_id FK
        string product_id FK
        int quantity
        int line_subtotal_vnd
    }}
    aftersales_reviews {{
        string feedback_id PK
        string order_id FK
        string customer_id FK
        int star_rating
        string aftersales_action
        string customer_verbatim_comment
    }}
```

## Hướng dẫn Liên kết Bảng & Tránh Nhân đôi Số liệu trên Excel / Google Sheets (`DA101`)

1. **Phân biệt cấp độ Đơn hàng (`orders`) và Dòng chi tiết sản phẩm (`order_items`):**
   - Một đơn hàng (`order_id`) có thể gồm 1–3 dòng sản phẩm trong `order_items`.
   - Khi tính **tổng phí vận chuyển/phí sàn (`channel_and_ship_fee_vnd`)** hoặc **tổng giảm giá hóa đơn (`discount_amount_vnd`)**, hãy tính trực tiếp trên bảng `orders` sạch. Nếu dùng `XLOOKUP / VLOOKUP` kéo ngược thông tin từ `orders` xuống `order_items`, tuyệt đối không `SUM` trực tiếp cột cấp đơn trên bảng dòng chi tiết để tránh nhân đôi số liệu!
2. **Làm sạch trước khi nối khóa (`JOIN / XLOOKUP`):**
   - Dữ liệu trích xuất nguyên trạng chưa làm sạch: cần loại bỏ dòng trùng lặp ở `orders`, xử lý khoảng trắng thừa (`TRIM`), chuẩn hóa chữ hoa/thường và kiểm tra các mã khóa ngoại mồ côi trước khi dựng `Pivot Table` và `Dashboard` ở Buổi 6.
""".replace(",", ".")

    dict_lines = [
        f"# Từ điển Dữ liệu (Data Dictionary) — {case_spec['brand_short']} (`PRJ101`)",
        "",
        f"- **Phạm vi giả định:** {case_spec['pilot_scope']}",
        "- **Giai đoạn dữ liệu:** `01/01/2024 – 31/12/2025` (24 tháng)",
        "- **Định dạng tệp:** `CSV`, mã hóa `UTF-8 (có BOM)` — mở trực tiếp tiếng Việt có dấu trên Excel, Google Sheets và Lark Sheet.",
        f"- **Tổng quy mô:** **8 bảng — `{total_case_rows:,}` dòng** *(dữ liệu trích xuất thô chưa làm sạch, có chứa các lỗi chất lượng dữ liệu thực tế để đội tư vấn kiểm toán ở Buổi 4)*.".replace(",", "."),
        "",
        "## 1. Tổng quan 8 Bảng Dữ liệu",
        "",
        "| STT | Tên tệp CSV | Số dòng gốc | Số cột | Vai trò trong Phễu Marketing – Bán hàng – Hậu mãi |",
        "| :---: | :--- | ---: | :---: | :--- |",
    ]
    for idx, ts in enumerate(table_stats, 1):
        r_fmt = f"{ts['rows']:,}".replace(",", ".")
        dict_lines.append(f"| {idx} | `{ts['filename']}` | {r_fmt} | {ts['cols']} | {ts['description']} |")

    dict_lines.append("\n## 2. Mô tả Chi tiết Từng Bảng & Tỷ lệ Trống Thực tế\n")
    for ts in table_stats:
        r_fmt = f"{ts['rows']:,}".replace(",", ".")
        dict_lines.append(f"### Bảng `{ts['filename']}` ({r_fmt} dòng × {ts['cols']} cột)\n")
        dict_lines.append("| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |")
        dict_lines.append("| :--- | :---: | :--- | :--- |")
        for cp in ts["col_profiles"]:
            cname = cp["col"]
            hint = "Khóa định danh / Liên kết bảng" if cname.endswith("_id") else (
                "Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết" if cname.endswith("_vnd") else (
                    "Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO" if "date" in cname else (
                        "Thông tin PII — bắt buộc khử định danh trước khi đưa lên AI" if cname in ("full_name", "phone", "email") else "Thuộc tính phân tích phễu / văn bản"
                    )
                )
            )
            dict_lines.append(f"| `{cname}` | {cp['empty_pct']} | `{cp['sample']}` | {hint} |")
        dict_lines.append("")

    with open(os.path.join(ds_dir, "ERD.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(erd_md.strip() + "\n")
    with open(os.path.join(ds_dir, "data_dictionary.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(dict_lines).strip() + "\n")

    # Tính nhanh các chỉ số thực chứng của vấn đề ẩn để nạp vào Đáp án Giảng viên khớp 100%
    clean_orders = orders[:n_target_orders]
    vanity_cust_ids = {c["customer_id"] for c in customers if c["_is_vanity"]}
    norm_cust_ids = {c["customer_id"] for c in customers if not c["_is_vanity"]}
    ord_cnt_by_cust = {}
    for o in clean_orders:
        if "Hoàn tất" in o["order_status"]:
            ord_cnt_by_cust[o["customer_id"]] = ord_cnt_by_cust.get(o["customer_id"], 0) + 1

    van_buyers = [cid for cid in vanity_cust_ids if ord_cnt_by_cust.get(cid, 0) >= 1]
    van_repeat = sum(1 for cid in van_buyers if ord_cnt_by_cust.get(cid, 0) >= 2) / max(1, len(van_buyers)) * 100
    norm_buyers = [cid for cid in norm_cust_ids if ord_cnt_by_cust.get(cid, 0) >= 1]
    norm_repeat = sum(1 for cid in norm_buyers if ord_cnt_by_cust.get(cid, 0) >= 2) / max(1, len(norm_buyers)) * 100

    fast_leads = [c for c in consultations if 0 <= c["first_reply_minutes"] <= 20]
    slow_leads = [c for c in consultations if c["first_reply_minutes"] > 35]
    fast_cr = sum(1 for c in fast_leads if "Chốt" in c["consultation_outcome"]) / max(1, len(fast_leads)) * 100
    slow_cr = sum(1 for c in slow_leads if "Chốt" in c["consultation_outcome"]) / max(1, len(slow_leads)) * 100

    neg_reviews = sum(1 for r in reviews if r["star_rating"] <= 2)
    ret_total_cost = sum(int(r["return_or_support_cost_vnd"]) for r in reviews)

    return {
        "case_num": cnum,
        "folder": case_spec["folder"],
        "brand_short": case_spec["brand_short"],
        "total_rows": total_case_rows,
        "tables": table_stats,
        "empirical": {
            "vanity_repeat_pct": round(van_repeat, 1),
            "normal_repeat_pct": round(norm_repeat, 1),
            "fast_reply_cr_pct": round(fast_cr, 1),
            "slow_reply_cr_pct": round(slow_cr, 1),
            "negative_reviews_cnt": neg_reviews,
            "direct_return_ship_cost_vnd": ret_total_cost,
            "duplicate_orders_injected": 70,
            "duplicate_customers_injected": 210,
        },
    }


def main():
    os.makedirs(CASES_ROOT_DIR, exist_ok=True)
    manifest = {}
    grand_total = 0
    for c in CASES:
        stat = generate_case_ecosystem(c)
        manifest[c["case_num"]] = stat
        grand_total += stat["total_rows"]
        print(
            f"[OK Case {c['case_num']} - {c['brand_short']}] 8 tables -> {stat['total_rows']:,} rows | "
            f"FastCR={stat['empirical']['fast_reply_cr_pct']}% vs SlowCR={stat['empirical']['slow_reply_cr_pct']}% | "
            f"VanityRepeat={stat['empirical']['vanity_repeat_pct']}% vs NormalRepeat={stat['empirical']['normal_repeat_pct']}%"
        )

    with open(MANIFEST_JSON, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"\n[DONE] Generated 64 CSV tables + 8 ERD.md + 8 data_dictionary.md = {grand_total:,} total rows!")


if __name__ == "__main__":
    main()
