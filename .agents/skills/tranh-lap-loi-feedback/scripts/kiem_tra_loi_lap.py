# -*- coding: utf-8 -*-
"""
Tìm các lỗi từng bị giảng viên góp ý nhiều lần mà verify_learning_material.py chưa bắt.

Cách dùng (chạy ở thư mục gốc của repo):
    python .agents/skills/tranh-lap-loi-feedback/scripts/kiem_tra_loi_lap.py --course "<thư mục môn>"
    ... --session 06                     chỉ xem một buổi
    ... --khai-niem "<bang_khai_niem.csv>"  bật kiểm tra kiến thức dùng trước khi dạy
    ... --day-du                         in mọi dòng thay vì 5 dòng mỗi loại

Script chỉ đọc, không sửa tệp. Kết quả là danh sách cần người xem lại:
mỗi dòng phải được sửa hoặc ghi lý do giữ nguyên trong phần bàn giao.
"""
import argparse
import csv
import os
import re
import sys
from collections import Counter, defaultdict

try:
    import openpyxl
except ImportError:
    openpyxl = None

DONG_TU_KHO_DO = ["nắm vững", "nắm được", "nắm bắt", "hiểu rõ", "hiểu được", "thấu hiểu", "nhận thức được", "biết được"]
KHANG_DINH_TUYET_DOI = [
    r"không bao giờ", r"luôn luôn", r"chắc chắn (?:sẽ|thành công|đạt)", r"biến mất hoàn toàn",
    r"xóa bỏ hoàn toàn", r"loại bỏ hoàn toàn", r"triệt tiêu hoàn toàn", r"an tâm tuyệt đối",
    r"hài lòng tuyệt đối", r"chính xác tuyệt đối", r"mọi rủi ro", r"đại đa số", r"số 1 (?:Việt Nam|thị trường|thế giới)",
]
THONG_TIN_CU = [r"63 tỉnh", r"64 tỉnh", r"\bcấp huyện\b", r"\bphòng \S+ huyện\b"]
VAI_QUAN_LY = r"(?:bạn là|đóng vai|trong vai|với vai trò|vai trò là)\W{0,6}(?:một |là )?\W{0,4}(?:tổng )?(?:giám đốc|trưởng phòng|trưởng bộ phận|trưởng ban|phó phòng|head of|chief|ceo|cfo|cmo|coo)"
NHIEU_VO_LY = ["sủa", "gấp máy bay", "máy bay giấy", "tuổi của giám đốc", "chiều cao cổng", "phần mềm paint", "microsoft paint",
               "tắt máy tính", "đi ngủ", "con chó", "con mèo", "xem bói", "bốc thăm", "tung đồng xu"]
HOI_THUOC_LONG = r"^(?:hãy |em hãy |anh/chị hãy )?(?:trình bày|liệt kê|kể tên|nêu|định nghĩa|phát biểu|cho biết định nghĩa)\b"
COT_LO_DAP_AN = r"giải pháp chuẩn|lời thoại chuẩn|hành động chuẩn|nguyên nhân gốc|cách xử lý (?:đúng|chuẩn)|đáp án|phân loại đúng"
GIU_CHO = [r"\bTODO\b", r"\bTBD\b", r"lorem ipsum", r"\[(?:điền|chèn|tên doanh nghiệp|nội dung)[^\]]*\]", r"\bcon (?:chó|mèo|chim)\b"]


def chuan_hoa(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def van_ban_thuan(md):
    md = re.sub(r"```.*?```", " ", md, flags=re.S)
    md = re.sub(r"<(style|script|svg)\b.*?</\1>", " ", md, flags=re.S | re.I)
    md = re.sub(r"<[^>]+>", " ", md)
    md = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", md)
    return re.sub(r"[#*`|>]+|:?-{3,}:?", " ", md)


def muc(md, so):
    m = re.search(rf"^## {so}\.[^\n]*\n(.*?)(?=^## \d+\.|\Z)", md, flags=re.S | re.M)
    return m.group(1) if m else ""


def cum_tu(s, n=5):
    w = re.findall(r"\w+", s.lower())
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def doc(fp):
    with open(fp, "rb") as f:
        raw = f.read()
    if raw and raw.count(b"\0") > len(raw) * 0.3:
        return None
    return raw.decode("utf-8-sig", errors="replace")


def so_buoi(path):
    m = re.search(r"Session\s*0*(\d+)", path, flags=re.I) or re.search(r"_S0*(\d+)[_.]", path, flags=re.I)
    return int(m.group(1)) if m else None


class KiemTra:
    def __init__(self, course, session=None, khai_niem=None):
        self.course = os.path.abspath(course)
        self.session = session
        self.loi = defaultdict(list)
        self.ky_nang = os.path.basename(self.course).upper().startswith(("SKL", "SSK"))
        self.khai_niem = self.doc_khai_niem(khai_niem) if khai_niem else []
        self.tep = defaultdict(list)
        for root, dirs, files in os.walk(self.course):
            dirs[:] = sorted(d for d in dirs if not d.lower().startswith(("_archive", "backup", ".")))
            for f in sorted(files):
                fp = os.path.join(root, f)
                b = so_buoi(os.path.relpath(fp, self.course))
                if b is not None and (session is None or b == session):
                    self.tep[b].append(fp)

    @staticmethod
    def doc_khai_niem(fp):
        with open(fp, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        ra = []
        for r in rows:
            ten = (r.get("khai_niem") or "").strip()
            if not ten or ten.startswith("#"):
                continue
            buoi = (r.get("buoi_day") or "").strip()
            if not buoi.isdigit():
                sys.exit(f"Bảng khái niệm: '{ten}' thiếu buoi_day (số buổi, hoặc 0 nếu môn không dạy).")
            cach_viet = [ten] + [x.strip() for x in (r.get("cach_viet_khac") or "").split("|") if x.strip()]
            pat = "|".join(re.escape(x) for x in cach_viet)
            ra.append((ten, int(buoi), re.compile(rf"(?<!\w)(?:{pat})(?!\w)", re.I)))
        return ra

    def ghi(self, loai, fp, msg):
        self.loi[loai].append(f"{os.path.relpath(fp, self.course)}: {msg}")

    # ---------- kiểm tra chung ----------
    def chung(self, fp, chu, buoi, la_quiz=False):
        for p in [] if la_quiz else KHANG_DINH_TUYET_DOI:
            for m in list(re.finditer(p, chu, flags=re.I))[:2]:
                self.ghi("Khẳng định tuyệt đối", fp, f"…{chu[max(0, m.start() - 40):m.end() + 30].strip()}…".replace("\n", " "))
        for p in THONG_TIN_CU:
            m = re.search(p, chu, flags=re.I)
            if m:
                self.ghi("Thông tin hành chính đã cũ", fp, m.group(0))
        for p in GIU_CHO:
            m = re.search(p, chu, flags=re.I)
            if m:
                self.ghi("Còn chữ giữ chỗ hoặc rác", fp, m.group(0))
        for ten, day, rx in self.khai_niem:
            if (day == 0 or buoi < day) and rx.search(chu):
                self.ghi("Dùng kiến thức chưa dạy", fp, f"'{ten}' " + ("không có trong chương trình môn" if day == 0 else f"đến buổi {day} mới dạy"))

    # ---------- bài đọc, tự luận ----------
    def bai_doc(self, fp, md):
        so_tu = len(van_ban_thuan(md).split())
        if not self.ky_nang and not 1200 <= so_tu <= 1800:
            self.ghi("Độ dài bài đọc ngoài 1.200–1.800 từ", fp, f"{so_tu} từ")
        mt = muc(md, 1) if "## 1. Mục tiêu" in md else ""
        dung = [x for x in DONG_TU_KHO_DO if x in mt.lower()]
        if dung:
            self.ghi("Mục tiêu dùng động từ khó đo", fp, ", ".join(dung))
        th = van_ban_thuan(muc(md, 2 if mt else 1))
        if th and "?" not in th[-600:]:
            self.ghi("Tình huống không kết bằng câu hỏi", fp, "không thấy dấu ? ở cuối mục tình huống")
        m = re.search(r"^## [^\n]*Tài liệu tham khảo[^\n]*\n(.*)", md, flags=re.S | re.M | re.I)
        if m:
            n = len(re.findall(r"^\s*(?:\d+\.|[-*]|\[\d+\])\s+\S", m.group(1), flags=re.M)) or len(re.findall(r"<li\b", m.group(1)))
            if n < 3:
                self.ghi("Dưới 3 tài liệu tham khảo", fp, f"đếm được {n}")

    def tu_luan(self, fp, md):
        ch = re.findall(r"\*\*Câu hỏi:?\*\*:?\s*(.+)", md)
        nho = [c for c in ch if re.match(HOI_THUOC_LONG, c.strip().lower())]
        if len(nho) >= 2:
            self.ghi("Tự luận chủ yếu hỏi thuộc lòng", fp, f"{len(nho)}/{len(ch)} câu mở đầu bằng trình bày, nêu, liệt kê")

    # ---------- bài thực hành ----------
    def thuc_hanh(self, fp, md):
        tieu_de = [d for d in md.splitlines() if re.match(r"^#{2,4}\s+(?:Nhiệm vụ|Task)\s*\d+", d, flags=re.I)]
        if tieu_de and len(tieu_de) != 4:
            self.ghi("BTTH không đủ hoặc thừa 4 nhiệm vụ", fp, f"{len(tieu_de)} nhiệm vụ")
        phut = [int(m.group(1)) for d in tieu_de for m in [re.search(r"(\d+)\s*phút", d)] if m]
        khai = re.search(r"Thời lượng[^\n]*?(\d+)\s*phút", md)
        if khai and tieu_de and len(phut) == len(tieu_de) and sum(phut) != int(khai.group(1)):
            self.ghi("Thời lượng nhiệm vụ không khớp thời lượng đề", fp, f"cộng nhiệm vụ {sum(phut)} phút, đề ghi {khai.group(1)} phút")
        if tieu_de and len(phut) < len(tieu_de):
            self.ghi("Nhiệm vụ BTTH chưa ghi số phút", fp, f"{len(tieu_de) - len(phut)}/{len(tieu_de)} nhiệm vụ")

    # ---------- bài tập về nhà ----------
    def bai_tap(self, ds):
        noi_dung = {}
        for fp, md in ds:
            de = "\n".join(muc(md, i) for i in range(2, 7))
            if "CLO" not in muc(md, 1):
                self.ghi("BTVN thiếu CLO", fp, "mục 1 chưa có mã CLO")
            if re.search(VAI_QUAN_LY, de, flags=re.I):
                self.ghi("Giao vai quản lý cấp cao cho sinh viên năm nhất", fp, re.search(VAI_QUAN_LY, de, flags=re.I).group(0))
            if re.search(r"\bmarkdown\b|\.md\b", muc(md, 6), flags=re.I):
                self.ghi("Yêu cầu nộp Markdown", fp, "nên là Word, Google Docs, PDF hoặc Google Sheets")
            dong = muc(md, 4).splitlines()
            lo = [d.strip() for d, sau in zip(dong, dong[1:]) if d.count("|") >= 3 and re.fullmatch(r"[\s|:-]+", sau) and re.search(COT_LO_DAP_AN, d, flags=re.I)]
            if lo:
                self.ghi("Bảng dữ liệu có cột chứa sẵn lời giải", fp, re.search(COT_LO_DAP_AN, lo[0], flags=re.I).group(0))
            so_de = set(re.findall(r"\d[\d.,]*\d", "\n".join(muc(md, i) for i in range(1, 7))))
            la = [x for x in re.findall(r"\d[\d.,]*\d", re.sub(r"\([^)]*điểm[^)]*\)", "", muc(md, 7)))
                  if x not in so_de and len(re.sub(r"\D", "", x)) >= 4 and not re.fullmatch(r"(?:19|20)\d\d", x)]
            if la:
                self.ghi("Rubric có số không xuất hiện trong đề", fp, "lộ đáp án hoặc lệch đề: " + ", ".join(sorted(set(la))[:5]))
            noi_dung[fp] = {i: cum_tu(van_ban_thuan(muc(md, i))) for i in (3, 5, 7)}
        ten = {3: "Tình huống", 5: "Nhiệm vụ", 7: "Rubric"}
        for i in (3, 5, 7):
            trung = []
            fps = list(noi_dung)
            for a in range(len(fps)):
                for b in range(a + 1, len(fps)):
                    A, B = noi_dung[fps[a]][i], noi_dung[fps[b]][i]
                    if len(A) > 20 and len(B) > 20 and len(A & B) / len(A | B) >= 0.6:
                        trung.append((fps[a], fps[b]))
            if trung:
                a, b = trung[0]
                self.ghi(f"BTVN giống nhau trong cùng buổi ({ten[i]})", a, f"{len(trung)} cặp giống từ 60% trở lên, ví dụ với {os.path.basename(b)}")

    # ---------- dữ liệu ----------
    def cot_du_lieu(self, buoi_files, ds):
        cac_tep = {}
        for fp in buoi_files:
            if fp.lower().endswith(".csv"):
                chu = doc(fp)
                if chu:
                    cac_tep[os.path.basename(fp).lower()] = {c.strip().strip('"').lower() for c in re.split(r"[,;\t]", chu.splitlines()[0])}
        for fp, md in ds:
            m4 = muc(md, 4)
            nhac = [t for t in cac_tep if t in m4.lower()]
            if not nhac:
                continue
            cot = set().union(*(cac_tep[t] for t in nhac))
            dong = m4.splitlines()
            for d, sau in zip(dong, dong[1:]):
                if d.count("|") < 3 or not re.fullmatch(r"[\s|:-]+", sau) or "-" not in sau:
                    continue
                o = [c.strip(" `*").lower() for c in d.strip().strip("|").split("|")]
                thieu = [c for c in o if c and c not in cot]
                # chỉ xét bảng trích từ tệp: từ hai cột trở lên trùng tên cột trong tệp
                if thieu and len(o) - len(thieu) >= 2:
                    self.ghi("Bảng trong đề có cột không có trong tệp dữ liệu", fp, ", ".join(thieu[:6]))

    # ---------- quiz ----------
    def quiz(self, buoi_quiz):
        vi_tri, dai_nhat, tong = Counter(), 0, 0
        da_gap = {}
        for fp in buoi_quiz:
            try:
                wb = openpyxl.load_workbook(fp, read_only=True, data_only=True)
            except Exception:
                self.ghi("Tệp quiz không mở được", fp, "kiểm tra lại tệp")
                continue
            for ten in wb.sheetnames:
                rows = wb[ten].iter_rows(values_only=True)
                dau = [str(x or "").strip() for x in next(rows, [])]
                if "question_content" not in dau:
                    continue
                if ten != "Template Import Quiz":
                    self.ghi("Còn sheet câu hỏi thừa trong tệp quiz", fp, ten)
                    continue
                c = {k: dau.index(k) for k in dau if k}
                pos, dn, cuc_doan, kho = [], 0, 0, Counter()
                for r_i, r in enumerate(rows, 2):
                    lay = lambda k: str(r[c[k]] if k in c and c[k] < len(r) and r[c[k]] is not None else "").strip()
                    cau = lay("question_content")
                    if not cau:
                        continue
                    pa = [lay(f"answer_{i}") for i in range(1, 5)]
                    kho[lay("difficulty")] += 1
                    k = chuan_hoa(cau)
                    if k in da_gap and da_gap[k] != fp:
                        self.ghi("Câu hỏi lặp giữa các tệp quiz", fp, f"dòng {r_i} trùng {os.path.basename(da_gap[k])}")
                    da_gap.setdefault(k, fp)
                    xau = [w for w in NHIEU_VO_LY if any(w in a.lower() for a in pa)]
                    if xau:
                        self.ghi("Phương án nhiễu vô lý", fp, f"dòng {r_i}: {', '.join(xau)}")
                    d = lay("isCorrect").split(".")[0]
                    if d in ("1", "2", "3", "4") and all(pa):
                        d = int(d) - 1
                        pos.append(d)
                        dai = [len(a) for a in pa]
                        dn += dai[d] >= 1.05 * max(x for i, x in enumerate(dai) if i != d)
                        cuc_doan += any(re.search(p, a, flags=re.I) for i, a in enumerate(pa) if i != d for p in KHANG_DINH_TUYET_DOI)
                if not pos:
                    continue
                if cuc_doan:
                    self.ghi("Phương án nhiễu cực đoan, dễ loại", fp, f"{cuc_doan}/{len(pos)} câu có phương án sai chứa từ tuyệt đối")
                vi_tri.update(pos)
                dai_nhat += dn
                tong += len(pos)
                nhieu, so = Counter(pos).most_common(1)[0]
                if len(pos) <= 10 and so >= 4 and so < len(pos):
                    self.ghi("Đáp án đúng dồn một vị trí", fp, f"{so}/{len(pos)} câu ở phương án {nhieu + 1}")
                if len(pos) >= 20 and dn / len(pos) > 0.4:
                    self.ghi("Đáp án đúng hay là phương án dài nhất", fp, f"{dn}/{len(pos)} câu")
                if "difficulty" in c and len(pos) >= 40:
                    la = {k: v for k, v in kho.items() if k not in ("10", "11", "6")}
                    if la:
                        self.ghi("Mã độ khó Exit Quiz không phải 10, 11, 6", fp, ", ".join(f"{k or 'trống'}: {v} câu" for k, v in la.items()))
        if tong >= 20:
            v, s = vi_tri.most_common(1)[0]
            if s / tong > 0.35:
                self.ghi("Đáp án đúng dồn một vị trí", self.course, f"cả phạm vi kiểm tra: {s}/{tong} câu ở phương án {v + 1}")
            if dai_nhat / tong > 0.4:
                self.ghi("Đáp án đúng hay là phương án dài nhất", self.course, f"cả phạm vi kiểm tra: {dai_nhat}/{tong} câu ({dai_nhat * 100 // tong}%, ngẫu nhiên khoảng 25%)")

    def quiz_chu(self, fp):
        try:
            wb = openpyxl.load_workbook(fp, read_only=True, data_only=True)
            return "\n".join(str(v) for ws in wb for r in ws.iter_rows(min_row=2, values_only=True) for v in r if isinstance(v, str))
        except Exception:
            return ""

    def chay(self):
        quiz = []
        cau_lap = defaultdict(set)
        for buoi, fps in sorted(self.tep.items()):
            btvn = []
            for fp in fps:
                ten = os.path.basename(fp)
                if ten.lower().endswith(".xlsx") and "quiz" in ten.lower() and not ten.startswith("~$"):
                    if openpyxl:
                        quiz.append(fp)
                        self.chung(fp, self.quiz_chu(fp), buoi, la_quiz=True)
                    continue
                if not ten.endswith(".md") or ten.upper().startswith("DATA_DICTIONARY"):
                    continue
                md = doc(fp)
                if md is None:
                    self.ghi("Tệp hỏng", fp, "phần lớn là byte 0")
                    continue
                self.chung(fp, van_ban_thuan(md), buoi)
                if ten.endswith("_Reading.md"):
                    self.bai_doc(fp, md)
                elif ten.endswith("_Essay.md"):
                    self.tu_luan(fp, md)
                elif ten.endswith("_Practical_Lab.md"):
                    self.thuc_hanh(fp, md)
                elif "BTVN" in ten:
                    btvn.append((fp, md))
                    for d in set(re.split(r"(?<=[.!?])\s+|\n", van_ban_thuan(muc(md, 3) + muc(md, 5)))):
                        if len(d.split()) >= 12:
                            cau_lap[chuan_hoa(d)].add(fp)
            self.bai_tap(btvn)
            self.cot_du_lieu(fps, btvn)
        for cau, fs in sorted(cau_lap.items(), key=lambda x: -len(x[1])):
            if len(fs) >= 10:
                self.ghi("Một câu lặp nguyên văn ở nhiều BTVN", sorted(fs)[0], f"{len(fs)} tệp: “{cau[:110]}…”")
        if openpyxl:
            self.quiz(quiz)
        else:
            print("Chưa cài openpyxl nên bỏ qua phần quiz.")
        return self.loi


def in_ket_qua(loi, day_du=False, co_khai_niem=True):
    print("\n" + "=" * 80)
    print("LỖI TỪNG BỊ FEEDBACK NHIỀU LẦN: CẦN XEM LẠI")
    print("Mỗi dòng phải được sửa hoặc ghi lý do giữ nguyên. Danh sách trống không có nghĩa là hết lỗi:")
    print("vẫn phải làm phần đọc bằng mắt trong .agents/skills/tranh-lap-loi-feedback/SKILL.md")
    print("=" * 80)
    if not co_khai_niem:
        print("[CHƯA KIỂM] Dùng kiến thức chưa dạy: cần bảng khái niệm (--khai-niem). Lỗi này tái diễn qua nhiều vòng feedback.")
    if not loi:
        print("Không phát hiện dấu hiệu nào.")
    for loai, ds in sorted(loi.items(), key=lambda x: -len(x[1])):
        print(f"\n[{len(ds)}] {loai}")
        for d in ds if day_du else ds[:5]:
            print("   -", d)
        if not day_du and len(ds) > 5:
            print(f"   … còn {len(ds) - 5} dòng, thêm --day-du để xem hết")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tìm các lỗi từng bị feedback nhiều lần")
    p.add_argument("--course", required=True)
    p.add_argument("--session", type=int)
    p.add_argument("--khai-niem")
    p.add_argument("--day-du", action="store_true")
    a = p.parse_args()
    if not os.path.isdir(a.course):
        sys.exit(f"Không tìm thấy thư mục môn: {a.course}")
    kt = KiemTra(a.course, a.session, a.khai_niem)
    if not kt.tep:
        sys.exit("Không tìm thấy tệp nào thuộc buổi cần kiểm tra.")
    loi = kt.chay()
    in_ket_qua(loi, a.day_du, bool(a.khai_niem))
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
