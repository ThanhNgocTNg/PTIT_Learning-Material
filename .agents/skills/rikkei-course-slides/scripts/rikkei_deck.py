"""Dựng khung và kiểm tra slide theo mẫu Rikkei Education (cần python-pptx).

  python rikkei_deck.py build ke_hoach.json SEL101_Session_02.pptx
  python rikkei_deck.py check SEL101_Session_02.pptx

Lệnh build nhân bản đúng trang của mẫu, điền tiêu đề và ghi chú giảng viên. Phần thân trang
(hình, sơ đồ, bảng) được dựng tiếp bằng đối tượng PowerPoint có thể chỉnh sửa.
"""
import argparse
import copy
import hashlib
import io
import json
import sys
from pathlib import Path

from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn

SKILL = Path(__file__).resolve().parents[1]
BRAND = json.loads((SKILL / "references" / "brand.json").read_text(encoding="utf-8"))
TEMPLATE = SKILL / BRAND["sourceTemplate"]
PX = 9525  # EMU trên mỗi CSS px ở 96 DPI

# Tên trang dùng trong kế hoạch -> (số trang trong mẫu, {trường: tên ô chữ trong mẫu})
PAGES = {
    "bia": (1, {"nhan": "TextBox 11", "tieu_de": "TextBox 10"}),
    "muc_tieu": (2, {"tieu_de": "TextBox 3", "noi_dung": "TextBox 2"}),
    "chuyen_phan": (3, {"tieu_de": "TextBox 5"}),
    "noi_dung": (6, {"tieu_de": "TextBox 4", "noi_dung": "TextBox 5"}),
    "ket_thuc": (7, {"tieu_de": "TextBox 5"}),
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def check_assets():
    """Trả về danh sách tệp nhận diện khác bản gốc."""
    pairs = {
        BRAND["sourceTemplate"]: BRAND["sourceTemplateSha256"],
        "assets/rikkei-logo-color.png": BRAND["logoColorSha256"],
        "assets/rikkei-logo-white.png": BRAND["logoWhiteSha256"],
    }
    return [name for name, expected in pairs.items() if sha256((SKILL / name).read_bytes()) != expected]


def clone_slide(prs, source):
    """Nhân bản một trang mẫu cùng nền, họa tiết, ảnh và logo."""
    slide = prs.slides.add_slide(source.slide_layout)
    for shape in list(slide.shapes):
        shape._element.getparent().remove(shape._element)
    ids = {}
    for rel in source.part.rels.values():
        if rel.reltype in (RT.SLIDE_LAYOUT, RT.NOTES_SLIDE):
            continue
        target = rel.target_ref if rel.is_external else rel.target_part
        ids[rel.rId] = slide.part.rels.get_or_add_ext_rel(rel.reltype, target) if rel.is_external else slide.part.relate_to(target, rel.reltype)

    def remap(element):
        for node in element.iter():
            for name, value in node.attrib.items():
                if name.startswith("{%s}" % "http://schemas.openxmlformats.org/officeDocument/2006/relationships") and value in ids:
                    node.set(name, ids[value])
        return element

    background = source._element.cSld.find(qn("p:bg"))
    if background is not None:
        slide._element.cSld.insert(0, remap(copy.deepcopy(background)))
    for shape in source.shapes:
        slide.shapes._spTree.append(remap(copy.deepcopy(shape._element)))
    return slide


def set_text(shape, value):
    """Thay chữ, giữ định dạng của đoạn đầu tiên trong ô mẫu. Danh sách chuỗi tạo nhiều đoạn."""
    lines = value if isinstance(value, list) else [value]
    body = shape.text_frame._txBody
    paragraphs = body.findall(qn("a:p"))
    model = copy.deepcopy(paragraphs[0])
    for paragraph in paragraphs:
        body.remove(paragraph)
    for line in lines:
        paragraph = copy.deepcopy(model)
        runs = paragraph.findall(qn("a:r"))
        for extra in runs[1:]:
            paragraph.remove(extra)
        runs[0].find(qn("a:t")).text = line
        body.append(paragraph)


def build(plan, output=None):
    """Tạo Presentation từ danh sách trang; lưu ra output nếu có. Dùng lại được khi import."""
    changed = check_assets()
    if changed:
        raise RuntimeError("Tệp nhận diện khác bản gốc: " + ", ".join(changed))
    prs = Presentation(str(TEMPLATE))
    originals = list(prs.slides)
    for number, page in enumerate(plan, 1):
        if page.get("trang") not in PAGES:
            raise ValueError(f"Trang {number}: 'trang' phải là một trong {', '.join(PAGES)}")
        index, fields = PAGES[page["trang"]]
        slide = clone_slide(prs, originals[index - 1])
        shapes = {shape.name: shape for shape in slide.shapes}
        for field, name in fields.items():
            if page.get(field):
                set_text(shapes[name], page[field])
            elif field == "tieu_de":
                raise ValueError(f"Trang {number}: thiếu 'tieu_de'")
            else:  # để trống vùng này cho hình, sơ đồ hoặc bảng dựng sau
                shapes[name]._element.getparent().remove(shapes[name]._element)
        if page.get("ghi_chu"):
            slide.notes_slide.notes_text_frame.text = page["ghi_chu"]
    slide_ids = prs.slides._sldIdLst
    for node in list(slide_ids)[: len(originals)]:
        prs.part.drop_rel(node.rId)
        slide_ids.remove(node)
    for rel_id, rel in list(prs.part.rels.items()):  # mẫu nối thẳng tới ghi chú của trang gốc
        if rel.reltype == RT.NOTES_SLIDE:
            prs.part.rels.pop(rel_id)
    if output:
        prs.save(str(output))
    return prs


def check(path):
    """Kiểm phần máy đo được. Vẫn cần kết xuất và xem từng trang bằng mắt."""
    errors, notes = [f"Tệp nhận diện khác bản gốc: {n}" for n in check_assets()], []
    prs = Presentation(io.BytesIO(Path(path).read_bytes()))
    if [prs.slide_width, prs.slide_height] != BRAND["slideSizeEmu"]:
        errors.append(f"Khổ trang {prs.slide_width}x{prs.slide_height}, cần {BRAND['slideSizeEmu']}")
    template_logos = {BRAND["logoColorSha256"], BRAND["logoWhiteSha256"]}
    allowed = {"Montserrat", "Montserrat Bold", "Arial MT Pro"}
    for number, slide in enumerate(prs.slides, 1):
        where = f"Trang {number}"
        images = {r.rId: sha256(r.target_part.blob) for r in slide.part.rels.values() if r.reltype == RT.IMAGE and not r.is_external}
        used = [node.get(qn("r:embed")) for node in slide._element.iter(qn("a:blip"))]
        logos = [rid for rid in used if images.get(rid) in template_logos]
        if len(logos) != 1:
            errors.append(f"{where}: có {len(logos)} logo khớp bản gốc, cần đúng 1")
        holders = [s for s in slide.shapes if any(n.get(qn("r:embed")) in logos for n in s._element.iter(qn("a:blip")))]
        fonts = {n.get("typeface") for n in slide._element.iter(qn("a:latin"))}
        other = {f for f in fonts if f and not f.startswith("+") and f not in allowed}
        if other:
            notes.append(f"{where}: phông ngoài mẫu {', '.join(sorted(other))}")
        for shape in slide.shapes:
            if not (shape.has_text_frame and shape.text_frame.text.strip()):
                continue
            left, top = shape.left / PX, shape.top / PX
            right, bottom = left + shape.width / PX, top + shape.height / PX
            if any(left < (h.left + h.width) / PX and right > h.left / PX and top < (h.top + h.height) / PX and bottom > h.top / PX for h in holders):
                errors.append(f"{where}: '{shape.text_frame.text[:30]}' chồng lên vùng logo")
            if right > 1921 or bottom > 1081:
                errors.append(f"{where}: '{shape.text_frame.text[:30]}' vượt khung trang")
        if not (slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip()):
            notes.append(f"{where}: chưa có ghi chú giảng viên")
    return len(prs.slides), errors, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    make = commands.add_parser("build")
    make.add_argument("plan", type=Path)
    make.add_argument("output", type=Path)
    test = commands.add_parser("check")
    test.add_argument("deck", type=Path)
    args = parser.parse_args()
    if args.command == "build":
        if args.output.exists():
            parser.error(f"{args.output} đã tồn tại; dựng ra tên khác hoặc sao lưu trước")
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        build(plan, args.output)
        print(f"Đã dựng khung {len(plan)} trang: {args.output}")
        return 0
    total, errors, notes = check(args.deck)
    for line in notes:
        print("LƯU Ý:", line)
    for line in errors:
        print("LỖI:", line)
    print(f"{total} trang, {len(errors)} lỗi, {len(notes)} lưu ý. Cần kết xuất và xem từng trang trước khi bàn giao.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
