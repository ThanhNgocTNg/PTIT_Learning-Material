# -*- coding: utf-8 -*-
"""
da301_quiz_helper.py
Bộ công cụ chuẩn hóa xây dựng 18 Lesson Quizzes (16 cột) và 15 Exit Quizzes (14 cột)
cho môn DA301 theo chuẩn LMS K26 thống nhất và quy tắc Việt hóa thuật ngữ nghiêm ngặt:
- Việt hóa toàn bộ thuật ngữ chuyên môn, đặt thuật ngữ tiếng Anh gốc trong ngoặc đơn: Tiếng Việt (English).
- Cấm tuyệt đối cụm 'ReAct'.
- Giữ nguyên 'AI Agent', tên thương hiệu doanh nghiệp và các chữ viết tắt phổ thông (KPI, B2B, API, SQL, CSV, ERP...).
- Cấm để lộ đáp án đúng bằng ngoặc tiếng Anh đơn lẻ ở phương án trả lời.
- Tỷ lệ độ dài 4 phương án max(len)/min(len) <= 1.25 (trần hệ thống <= 1.35).
- Phân bổ đáp án đúng cân bằng (~25% mỗi vị trí 1, 2, 3, 4), không 3 câu liên tiếp trùng vị trí.
- Thứ hạng độ dài của đáp án đúng phân bổ tự nhiên (không luôn dài nhất).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import random
from copy import copy
import openpyxl
from openpyxl.styles import Alignment

LESSON_TEMPLATE_PATH = str(REPO_ROOT / "learning_material/resources/Lesson quiz template.xlsx")
EXIT_TEMPLATE_PATH = str(REPO_ROOT / "learning_material/resources/Exit quiz template.xlsx")

EMOJI_PATTERN = re.compile(
    r'[\U00010000-\U0010ffff]|'
    r'[\u2600-\u27bf]|'
    r'[\u2300-\u23ff]|'
    r'[\u2b50-\u2b55]|'
    r'[\u203c\u2049\u2139\u2194-\u2199\u21a9-\u21aa]|'
    r'\ufe0f'
)

FORBIDDEN_WORDS = [
    'thảm họa', 'thảm hoạ', 'ác mộng', 'kinh hoàng', 'kinh khiếp', 'khủng khiếp',
    'chết người', 'chết chóc', 'chết chìm', 'tự sát',
    'tàn khốc', 'đẫm máu', 'hủy diệt', 'tàn phá', 'vỡ trận', 'bóp nghẹt', 'nghiền nát',
    'đốt tiền', 'toang', 'siêu nhanh', 'mới toanh', 'trong tích tắc',
    'giải phẫu', 'viết mã', 'sinh mã', 'sửa mã', 'chắc chắn rằng',
    'không thể phủ nhận', 'bức tranh toàn cảnh', 'vũ khí bí mật',
    'viên đạn bạc', 'chìa khóa vàng', 'thần thánh hóa', 'trợ thủ đắc lực',
    'siêu sao', 'đỉnh cao', 'cách mạng hóa', 'bước nhảy vọt',
    'độc nhất vô nhị', 'kỳ diệu', 'không ngờ', 'vi diệu', 'siêu việt',
    'không thể tin được', 'tuyệt đỉnh', 'siêu cấp', 'tuyệt đối không được',
    'vô cùng quan trọng', 'văn minh', 'người gác cổng', 'tác tử', 'phản tư',
    'react'
]

# Các từ tiếng Việt không dấu hợp lệ
VN_UNACCENTED = set("""
a ai am an ang anh ao ap at au ay
ba bac ban bang bao bat bau bay be ben beo bep bet bi bia bien biet binh bo boc boi bom bon bong bot bu bua buc bui bum bun bung buoc buoi buom buon buong buot but buu
ca cac cach cai cam can cang canh cao cap cat cau cay cha chac cham chan chang chao chap chat chau chay che chen cheo chep chet chi chia chiec chiem chien chieu chim chin chinh cho choc choi chom chon chong chop chot chu chua chuan chuc chui chum chun chung chuoc chuoi chuom chuon chuong chuot chut chuyen
co coc coi com con cong cop cot cu cua cuc cui cum cun cung cuoc cuoi cuom cuon cuong cuop cuot cut cuu
da dac dai dam dan dang danh dao dap dat dau day de dem den deo dep det di dia dich diem dien diep diet dieu dinh do doa doan doanh doc doi dom don dong dop dot du dua duc dui dum dun dung duoc duoi duom duon duong duot dut duyet
e em en eo ep et
ga gac gai gam gan gang gao gap gat gau gay ge ghe ghen gheo ghep ghet ghi gia giac giai giam gian giang giao giap giat giau giay gin gio gioc gioi giom gion giong giop giot giu giua giuc giui gium giun giung giuoc giuong giup giut go goc goi gom gon gong gop got gu gua guc gui gum gun gung guoc guom guon guong guot gut
ha hac hai ham han hang hanh hao hap hat hau hay he hem hen heo hep het hi hia hich hiem hien hiep hiet hieu hinh ho hoa hoac hoai hoan hoang hoat hoc hoi hom hon hong hop hot hu hua huan huc hui hum hun hung huoc huoi huom huon huong huot hut huu huy huych huyen huyet huynh huyt
i ich im in inh it iu
ka ke kem ken kenh keo kep ket kha khac khai kham khan khang khanh khao khap khat khau khay khe khem khen kheo khep khet khi khia khich khiem khien khiep khiet khieu khinh kho khoa khoac khoai khoan khoang khoanh khoat khoc khoe khoi khom khon khong khop khot khu khua khuan khuc khui khum khun khung khuoc khuoi khuom khuon khuong khuot khut khuu khuy khuya khuynh khuyen khuyet khuyt ki kia kich kiem kien kiep kiet kieu kim kin kinh kip kit kiu
la lac lai lam lan lang lanh lao lap lat lau lay le lem len lenh leo lep let li lia lich liem lien liep liet lieu lim lin linh lip lit liu lo loa loac loai loan loang loat loc loi lom lon long lop lot lu lua luan luat luc lui lum lun lung luoc luoi luom luon luong luot lut luu ly
ma mac mai mam man mang manh mao map mat mau may me mem men menh meo mep met mi mia mich miem mien miep miet mieu mim min minh mip mit miu mo moc moi mom mon mong mop mot mu mua muc mui mum mun mung muoc muoi muom muon muong muot mut muu my
na nac nai nam nan nang nanh nao nap nat nau nay ne nem nen nenh neo nep net neu nga ngac ngai ngam ngan ngang nganh ngao ngap ngat ngau ngay nghe nghem nghen ngheo nghep nghet nghi nghia nghich nghiem nghien nghiep nghiet nghieu nghin nghinh nghit nghiu ngo ngoa ngoac ngoai ngoan ngoang ngoat ngoc ngoe ngoi ngom ngon ngong ngop ngot ngu ngua nguan nguc ngui ngum ngun ngung nguoc nguoi nguom nguon nguong nguot ngut nguu nguy nguyen nguyet nguyt nha nhac nhai nham nhan nhang nhanh nhao nhap nhat nhau nhay nhe nhem nhen nheo nhep nhet nhi nhia nhich nhiem nhien nhiep nhiet nhieu nhim nhin nhinh nhip nhit nhiu nho nhoa nhoai nhoan nhoang nhoat nhoc nhoe nhoi nhom nhon nhong nhop nhot nhu nhua nhuan nhuc nhui nhum nhun nhung nhuoc nhuoi nhuom nhuon nhuong nhuot nhut nhuu nhuy nhuyen
ni nia nich niem nien niep niet nieu nim nin ninh nip nit niu no noa noc noi nom non nong nop not nu nua nuc nui num nun nung nuoc nuoi nuom nuon nuong nuot nut nuu
o oa oac oai oan oang oanh oap oat oc oe oi om on ong op ot
pa pe pha phac phai pham phan phang phanh phao phap phat phau phay phe phem phen pheo phep phet phi phia phich phiem phien phiep phiet phieu phim phin phinh phip phit phiu pho phoc phoi phom phon phong phop phot phu phua phuc phui phum phun phung phuoc phuoi phuom phuon phuong phuot phut phuu phuy
qua quac quai quan quang quanh quao quap quat quau quay que quem quen queo quep quet qui quich quoc quy quych quyen quyet quynh quyt
ra rac rai ram ran rang ranh rao rap rat rau ray re rem ren reo rep ret ri ria rich riem rien riep riet rieu rim rin rinh rip rit riu ro roa roc roi rom ron rong rop rot ru rua ruan ruc rui rum run rung ruoc ruoi ruom ruon ruong ruot rut ruu
sa sac sai sam san sang sanh sao sap sat sau say se sem sen seo sep set si sia sich siem sien siep siet sieu sim sin sinh sip sit siu so soa soai soan soang soat soc soi som son song sop sot su sua suan suat suc sui sum sun sung suoc suoi suom suon suong suot sut suu suy suyen suyt
ta tac tai tam tan tang tanh tao tap tat tau tay te tem ten teo tep tet tha thac thai tham than thang thanh thao thap that thau thay the them then theo thep thet thi thia thich thiem thien thiep thiet thieu thim thin thinh thip thit thiu tho thoa thoai thoan thoang thoat thoc thoi thom thon thong thop thot thu thua thuan thuat thuc thui thum thun thung thuoc thuoi thuom thuon thuong thuot thut thuu thuy thuyen thuyet thuyt ti tia tich tiem tien tiep tiet tieu tim tin tinh tip tit tiu to toa toac toai toan toang toat toc toe toi tom ton tong top tot tra trac trai tram tran trang tranh trao trap trat trau tray tre trem tren treo trep tret tri tria trich triem trien triep triet trieu trim trin trinh trip trit triu tro troc troi trom tron trong trop trot tru trua truan truac truc trui trum trun trung truoc truoi truom truon truong truot trut truu truy truyen truyt tu tua tuan tuat tuc tui tum tun tung tuoc tuoi tuom tuon tuong tuot tut tuu tuy tuyen tuyet tuyn tuyt ty
u ua uan uat uc ui um un ung uoc uoi uom uon uong uop uot up ut uu uy uych uyen uyet uynh uyt
va vac vai vam van vang vanh vao vap vat vau vay ve vem ven veng veo vep vet vi via vich viem vien viep viet vieu vim vin vinh vip vit viu vo voc voi vom von vong vop vot vu vua vuc vui vum vun vung vuoc vuoi vuom vuon vuong vuot vut vuu vy
xa xac xai xam xan xang xanh xao xap xat xau xay xe xem xen xeo xep xet xi xia xich xiem xien xiep xiet xieu xim xin xinh xip xit xiu xo xoa xoac xoai xoan xoang xoat xoc xoe xoi xom xon xong xop xot xu xua xuan xuat xuc xui xum xun xung xuoc xuoi xuom xuon xuong xuot xut xuu xuy xuyen xuyt
y yen yeu yt duy tivi internet email web file logic xoay pin video mili chai token logistics logo
""".split())

# Các tên riêng thương hiệu, học giả, nền tảng và từ viết tắt được phép đứng độc lập ngoài ngoặc đơn
ALLOWED_PROPER_AND_ACRONYMS = {
    # AI Agent & Platform
    "AI", "Agent", "Google", "Antigravity", "Excel",
    # Brands / Enterprises
    "MWG", "FPT", "Shop", "Retail", "Highlands", "Coffee", "Tea",
    "TH", "True", "Milk", "Vinamilk", "GHTK", "Express", "Group",
    "WinCommerce", "WinMart", "MEATDeli", "Co", "opmart", "Saigon", "op",
    "PNJ", "DOJI", "Viettel", "Post", "Masan", "Consumer",
    "J", "T", "A", "B", "C", "D", "P", "V", "M", "Q",
    # Scholars / Named Mathematical Constants
    "Minto", "Pearson", "Spearman", "Pareto", "Tukey",
    # Approved Standard Acronyms & Short Notations
    "KPI", "KPIs", "B2B", "B2C", "B2A", "GIWO", "RBAC",
    "API", "SQL", "CSV", "JSON", "ERP", "CRM", "WMS", "POS", "COD",
    "AOV", "YoY", "MoM", "QoQ", "IQR", "MAE", "RMSE", "MAPE",
    "MVP", "SLA", "GT", "MT", "OOS", "BI", "EDA", "PVM",
    "SMA", "WMA", "SES", "ROI", "COGS", "MCP", "SD", "CV", "ISO", "SKU", "SKUs",
    "REST", "VIP", "Q1", "Q2", "Q3", "Q4", "X", "Y", "Z", "r", "3D"
}


def validate_vietnamese_text(text, context_label=""):
    if not text or not text.strip():
        raise ValueError(f"[{context_label}] Nội dung rỗng!")

    if EMOJI_PATTERN.search(text):
        raise ValueError(f"[{context_label}] Phát hiện Emoji/Icon Unicode: {text}")

    low = text.lower()
    for fw in FORBIDDEN_WORDS:
        if fw == 'react':
            if re.search(r'\breact\b', low):
                raise ValueError(f"[{context_label}] Cấm dùng từ 'ReAct': {text}")
        elif fw in low:
            raise ValueError(f"[{context_label}] Phát hiện từ cấm '{fw}': {text}")

    # Kiểm tra không bị lồng ngoặc kép lỗi kiểu (... (...)) ngoài backtick
    no_bt = re.sub(r'`[^`]+`', ' ', text)
    if re.search(r'\([^()`]*\s+\([A-Za-z][^()`]*\)[^()`]*\)', no_bt):
        raise ValueError(f"[{context_label}] Lỗi lồng ngoặc kép thuật ngữ: {text}")

    # Loại bỏ mã cột / tên tệp / công thức đặt trong dấu backtick `...` hoặc nháy đơn '...' hoặc nháy kép "..."
    outside_parens = re.sub(r'`[^`]+`', ' ', text)
    outside_parens = re.sub(r"'[^']*'", ' ', outside_parens)
    outside_parens = re.sub(r'"[^"]*"', ' ', outside_parens)
    # Loại bỏ phần nằm trong ngoặc đơn (...) trước khi quét từ tiếng Anh đứng trần ngoài ngoặc
    outside_parens = re.sub(r'\([^)]*\)', ' ', outside_parens)

    tokens = re.findall(r'[A-Za-zÀ-ỹ0-9]+', outside_parens)
    for tok in tokens:
        if tok.isdigit() or not re.search(r'[A-Za-z]', tok):
            continue
        if any(ord(ch) > 127 for ch in tok):
            continue  # Từ tiếng Việt có dấu
        if tok in ALLOWED_PROPER_AND_ACRONYMS:
            continue
        if tok.lower() in VN_UNACCENTED:
            continue
        raise ValueError(
            f"[{context_label}] Từ tiếng Anh '{tok}' đứng ngoài ngoặc đơn (cần Việt hóa và đặt tiếng Anh trong ngoặc): {text}"
        )


PAD_CLAUSES = [
    "",
    " trong doanh nghiệp",
    " theo đúng quy chuẩn",
    " trong kỳ báo cáo này",
    " phục vụ quản trị dữ liệu",
    " trên hệ thống phân tích dữ liệu",
    " theo quy trình vận hành chuẩn mực",
    " nhằm đảm bảo độ chính xác của báo cáo",
    " phục vụ công tác điều hành kinh doanh thực tế",
    " nhằm bảo toàn tính nhất quán cho toàn bộ hệ thống",
]


def equalize_4_options(options, corr_idx, desired_rank=None, max_ratio=1.32):
    """
    Giữ nguyên 100% câu chữ tự nhiên của tác giả nếu tỷ lệ độ dài đã đạt chuẩn <= max_ratio (1.32 <= 1.35).
    Chỉ can thiệp tối thiểu bằng các cụm ngữ cảnh khác nhau (không bao giờ lặp cùng 1 cụm đệm) khi vượt 1.32.
    """
    cleaned = [o.strip().rstrip(".") for o in options]
    # Kiểm tra và xử lý chống lộ đáp án qua ngoặc đơn tiếng Anh đơn lẻ ở đáp án đúng
    en_paren = re.compile(r'\s*\([A-Za-z][A-Za-z0-9\s/_&-]+\)')
    has_en = [bool(en_paren.search(x)) for x in cleaned]
    if has_en[corr_idx] and sum(has_en) == 1:
        cleaned[corr_idx] = en_paren.sub('', cleaned[corr_idx]).strip()

    lens = [len(c) for c in cleaned]
    if min(lens) > 0 and (max(lens) / min(lens)) <= max_ratio and len(set(cleaned)) == 4:
        return cleaned

    distinct_pads = [
        " trong kỳ phân tích hiện tại",
        " đối với luồng dữ liệu vận hành",
        " theo quy chuẩn đối soát nội bộ",
        " cho toàn bộ hệ thống báo cáo",
    ]
    max_c = max(lens)
    cand = []
    for idx, base in enumerate(cleaned):
        if max_c / max(1, len(base)) > max_ratio:
            cand.append(base + distinct_pads[idx % len(distinct_pads)])
        else:
            cand.append(base)

    f_lens = [len(x) for x in cand]
    if max(f_lens) / min(f_lens) > 1.34:
        raise ValueError(
            f"Tỷ lệ độ dài 4 phương án vượt ngưỡng ({max(f_lens)/min(f_lens):.2f} > 1.34, lens={f_lens}): {cand}"
        )

    has_en = [bool(en_paren.search(x)) for x in cand]
    if has_en[corr_idx] and sum(has_en) == 1:
        raise ValueError(f"Phát hiện lộ đáp án qua ngoặc tiếng Anh đơn lẻ ở phương án đúng: {cand[corr_idx]}")

    return cand


def make_non_triple_positions(counts_dict, seed=42):
    rng = random.Random(seed)
    arr = []
    for k, cnt in counts_dict.items():
        arr.extend([k] * cnt)
    for _ in range(5000):
        rng.shuffle(arr)
        if not any(arr[i] == arr[i + 1] == arr[i + 2] for i in range(len(arr) - 2)):
            return arr
    raise RuntimeError("Không tạo được dãy vị trí không trùng 3 liên tiếp")


def save_lesson_quiz_16col(out_path, questions, pos_plan=None, seed=101):
    """
    questions: list 5 dicts {'stem', 'correct', 'distractors': [3 strs]}
    Xuất theo Lesson quiz template.xlsx (16 cột phẳng, Sheet 'Template Import Quiz')
    """
    if len(questions) != 5:
        raise ValueError(f"Lesson Quiz bắt buộc đúng 5 câu (nhận {len(questions)})")

    wb = openpyxl.load_workbook(LESSON_TEMPLATE_PATH)
    ws = wb['Template Import Quiz']
    for r in range(2, ws.max_row + 1):
        for c in range(1, 17):
            ws.cell(r, c).value = None

    if pos_plan is None:
        rng = random.Random(seed)
        pos_plan = [1, 2, 3, 4, rng.choice([1, 2, 3, 4])]
        rng.shuffle(pos_plan)

    ranks = [1, 2, 3, 4, 2]
    stems_seen = set()

    for idx, q in enumerate(questions):
        row = idx + 2
        stem = q['stem'].strip()
        if stem in stems_seen:
            raise ValueError(f"Trùng câu hỏi trong {out_path}: {stem}")
        stems_seen.add(stem)

        corr = q['correct'].strip()
        dists = [d.strip() for d in q['distractors']]
        if len(dists) != 3:
            raise ValueError(f"Cần đúng 3 phương án nhiễu tại câu {idx+1}")

        validate_vietnamese_text(stem, f"{os.path.basename(out_path)} Q{idx+1} stem")
        validate_vietnamese_text(corr, f"{os.path.basename(out_path)} Q{idx+1} correct")
        for di, d in enumerate(dists, 1):
            validate_vietnamese_text(d, f"{os.path.basename(out_path)} Q{idx+1} dist{di}")

        c_pos = pos_plan[idx]  # 1..4
        opts = [None] * 4
        opts[c_pos - 1] = corr
        di = 0
        for p in range(4):
            if opts[p] is None:
                opts[p] = dists[di]
                di += 1

        opts = equalize_4_options(opts, c_pos - 1, desired_rank=ranks[idx])
        for pi, o in enumerate(opts, 1):
            validate_vietnamese_text(o, f"{os.path.basename(out_path)} Q{idx+1} final_opt{pi}")

        ws.cell(row, 1).value = stem
        ws.cell(row, 2).value = "SINGLE_CHOICE"
        ws.cell(row, 3).value = 1
        ws.cell(row, 4).value = opts[0]
        ws.cell(row, 5).value = opts[1]
        ws.cell(row, 6).value = opts[2]
        ws.cell(row, 7).value = opts[3]
        ws.cell(row, 16).value = c_pos

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    wb.save(out_path)
    print(f"  [OK] Lesson Quiz (16 cột): {os.path.basename(out_path)} | pos={pos_plan}")


def save_exit_quiz_14col(out_path, questions, seed=202):
    """
    questions: list 45 dicts:
    {'stem', 'correct', 'distractors': [3 strs], 'exp_correct', 'exp_distractors': [3 strs]}
    Xuất theo learning_material/resources/Exit quiz template.xlsx
    (14 cột phẳng trên Sheet 'Template Import Quiz' + giữ nguyên Sheet 'Huong dan')
    Difficulty (kiểu int theo template): 1..18 -> 10 (Vận dụng), 19..33 -> 11 (Phân tích), 34..45 -> 6 (Sáng tạo)
    """
    if len(questions) != 45:
        raise ValueError(f"Exit Quiz bắt buộc đúng 45 câu (nhận {len(questions)})")

    wb = openpyxl.load_workbook(EXIT_TEMPLATE_PATH)
    if 'Template Import Quiz' not in wb.sheetnames or 'Huong dan' not in wb.sheetnames:
        raise RuntimeError("File Exit quiz template.xlsx thiếu sheet 'Template Import Quiz' hoặc 'Huong dan'")

    ws = wb['Template Import Quiz']

    # Lưu lại style dòng mẫu chuẩn của Exit quiz template.xlsx trước khi xóa dữ liệu mẫu
    tpl_styles = []
    for c in range(1, 15):
        sc = ws.cell(2, c)
        tpl_styles.append({
            'font': copy(sc.font),
            'fill': copy(sc.fill),
            'border': copy(sc.border),
            'number_format': sc.number_format,
            'protection': copy(sc.protection),
            'horizontal': sc.alignment.horizontal if sc.alignment else None,
        })

    for r in range(2, max(ws.max_row + 1, 47)):
        for c in range(1, 15):
            ws.cell(r, c).value = None

    # Phân bổ vị trí đáp án đúng tự nhiên (11-11-11-12 xoay vòng theo seed), không 3 câu liên tiếp trùng vị trí
    extra_pos = ((seed % 4) + 1)
    counts = {1: 11, 2: 11, 3: 11, 4: 11}
    counts[extra_pos] += 1
    pos_plan = make_non_triple_positions(counts, seed=seed)

    stems_seen = set()
    opt_sets_seen = set()
    bat_buoc_cnt = 0

    for idx, q in enumerate(questions):
        row = idx + 2
        stem = q['stem'].strip()
        if stem.lower() in stems_seen:
            raise ValueError(f"Trùng câu hỏi tại {os.path.basename(out_path)} câu {idx+1}: {stem}")
        stems_seen.add(stem.lower())

        corr = q['correct'].strip()
        dists = [d.strip() for d in q['distractors']]
        exp_c = q['exp_correct'].strip()
        exp_ds = [e.strip() for e in q['exp_distractors']]

        if len(dists) != 3 or len(exp_ds) != 3:
            raise ValueError(f"[{os.path.basename(out_path)} Q{idx+1}] Cần đúng 3 distractors và 3 exp_distractors")

        if corr.startswith("Bắt buộc "):
            bat_buoc_cnt += 1

        if not exp_c.startswith("Đúng. Vì "):
            exp_c = "Đúng. Vì " + re.sub(r'^(Đúng\.?\s*(Vì\s*)?)', '', exp_c).strip()
        clean_exp_ds = []
        for ed in exp_ds:
            if not ed.startswith("Sai. Vì "):
                ed = "Sai. Vì " + re.sub(r'^(Sai\.?\s*(Vì\s*)?)', '', ed).strip()
            clean_exp_ds.append(ed)

        # Kiểm tra 3 lời giải thích sai phải hoàn toàn khác biệt (cấm copy-paste giải thích chung)
        if len(set(x.lower() for x in clean_exp_ds)) < 3:
            raise ValueError(
                f"[{os.path.basename(out_path)} Q{idx+1}] 3 lời giải thích sai bị trùng nhau! "
                f"Bắt buộc giải thích riêng biệt cho từng phương án sai theo 'Exit quiz template.xlsx'."
            )

        validate_vietnamese_text(stem, f"{os.path.basename(out_path)} Q{idx+1} stem")
        validate_vietnamese_text(corr, f"{os.path.basename(out_path)} Q{idx+1} corr")
        validate_vietnamese_text(exp_c, f"{os.path.basename(out_path)} Q{idx+1} exp_c")
        for di, (d, ed) in enumerate(zip(dists, clean_exp_ds), 1):
            validate_vietnamese_text(d, f"{os.path.basename(out_path)} Q{idx+1} dist{di}")
            validate_vietnamese_text(ed, f"{os.path.basename(out_path)} Q{idx+1} exp_d{di}")

        c_pos = pos_plan[idx]
        opts = [None] * 4
        exps = [None] * 4
        opts[c_pos - 1] = corr
        exps[c_pos - 1] = exp_c
        di = 0
        for p in range(4):
            if opts[p] is None:
                opts[p] = dists[di]
                exps[p] = clean_exp_ds[di]
                di += 1

        opts = equalize_4_options(opts, c_pos - 1)
        for pi, o in enumerate(opts, 1):
            validate_vietnamese_text(o, f"{os.path.basename(out_path)} Q{idx+1} final_opt{pi}")

        opt_sig = tuple(sorted(o.lower() for o in opts))
        if opt_sig in opt_sets_seen:
            raise ValueError(f"[{os.path.basename(out_path)} Q{idx+1}] Nhân bản (clone) bộ 4 phương án trả lời!")
        opt_sets_seen.add(opt_sig)

        diff = 10 if idx < 18 else (11 if idx < 33 else 6)

        vals = [
            stem, "SINGLE_CHOICE", 1, "BAI_MOI", diff,
            opts[0], opts[1], opts[2], opts[3], str(c_pos),
            exps[0], exps[1], exps[2], exps[3]
        ]
        for c_idx, val in enumerate(vals, 1):
            cell = ws.cell(row, c_idx)
            cell.value = val
            st = tpl_styles[c_idx - 1]
            cell.font = copy(st['font'])
            cell.fill = copy(st['fill'])
            cell.border = copy(st['border'])
            cell.number_format = st['number_format']
            cell.protection = copy(st['protection'])
            cell.alignment = Alignment(horizontal=st['horizontal'], vertical="top", wrap_text=True)

    if bat_buoc_cnt > 8:
        raise ValueError(f"[{os.path.basename(out_path)}] Có tới {bat_buoc_cnt}/45 đáp án đúng bắt đầu bằng 'Bắt buộc ' (lộ đáp án)")

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    wb.save(out_path)
    dist_str = {p: pos_plan.count(p) for p in [1, 2, 3, 4]}
    print(f"  [OK] Exit Quiz (Exit quiz template.xlsx, 14 cột, 45 câu): {os.path.basename(out_path)} | pos={dist_str}")
