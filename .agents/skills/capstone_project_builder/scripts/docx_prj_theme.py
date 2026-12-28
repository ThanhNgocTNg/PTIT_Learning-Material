# -*- coding: utf-8 -*-
"""
docx_prj_theme.py
================================================================================
Thư viện chuẩn hóa định dạng Word (.docx OOXML) trích xuất chính xác 100% từ
bộ học liệu Dự án Cuối Học kỳ 3 K25 (PRJ301 / PRJ303):
- Khổ giấy Letter Portrait (12240 x 15840 dxa, bảng 9970 dxa) cho Tài liệu GV,
  Hồ sơ RFP và Hướng dẫn từng buổi.
- Khổ giấy Letter Landscape (15840 x 12240 dxa, bảng 13570 dxa) cho Mẫu báo cáo
  tiến độ 10 phiên.
- Font Arial đồng bộ, Title 20pt #1F3A68 kẻ viền dưới #4F81BD, Heading 2/3 #1F3A68,
  inline code Consolas 9.5pt #8B1A1A, Callout #333355 thụt lề, bảng viền #8EA0BF
  với dòng tiêu đề tô nền #D9E2F3, Footer tự động đánh số trang.
================================================================================
"""

import re
from docx import Document
from docx.shared import Pt, Twips, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

NAVY = RGBColor(0x1F, 0x3A, 0x68)
CRIMSON = RGBColor(0x8B, 0x1A, 0x1A)
CALLOUT_COLOR = RGBColor(0x33, 0x33, 0x55)


def _set_east_asia_font(rPr, font_name: str = "Arial"):
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), font_name)


def create_prj_document(landscape: bool = False, footer_label: str = "PRJ303") -> Document:
    doc = Document()
    sec = doc.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width = Twips(15840)
        sec.page_height = Twips(12240)
    else:
        sec.orientation = WD_ORIENT.PORTRAIT
        sec.page_width = Twips(12240)
        sec.page_height = Twips(15840)

    sec.top_margin = Twips(1020)
    sec.bottom_margin = Twips(1020)
    sec.left_margin = Twips(1134)
    sec.right_margin = Twips(1134)
    sec.header_distance = Twips(720)
    sec.footer_distance = Twips(720)

    # Normal style: Arial 11pt, 1.5 line spacing, justified
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(11)
    _set_east_asia_font(normal.element.get_or_add_rPr(), "Arial")
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(4)

    # Title style: Arial 20pt Bold #1F3A68 + bottom border #4F81BD
    title_st = doc.styles["Title"]
    title_st.font.name = "Arial"
    title_st.font.size = Pt(20)
    title_st.font.bold = True
    title_st.font.color.rgb = NAVY
    _set_east_asia_font(title_st.element.get_or_add_rPr(), "Arial")
    title_st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title_st.paragraph_format.line_spacing = 1.0
    title_st.paragraph_format.space_after = Pt(15)
    pPr = title_st.element.get_or_add_pPr()
    pPr.append(
        parse_xml(
            f'<w:pBdr {nsdecls("w")}>'
            f'<w:bottom w:val="single" w:sz="8" w:space="4" w:color="4F81BD"/>'
            f"</w:pBdr>"
        )
    )

    for sname, pt_size, space_before in [("Heading 1", 16.0, 12), ("Heading 2", 13.5, 12), ("Heading 3", 12.0, 8)]:
        st = doc.styles[sname]
        st.font.name = "Arial"
        st.font.size = Pt(pt_size)
        st.font.bold = True
        st.font.color.rgb = NAVY
        _set_east_asia_font(st.element.get_or_add_rPr(), "Arial")
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.keep_together = True
        st.paragraph_format.space_before = Pt(space_before)
        st.paragraph_format.space_after = Pt(4)

    # Footer with auto PAGE field
    ftr = sec.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = fp.add_run(f"{footer_label}  ·  Trang ")
    r1.font.name = "Arial"
    r1.font.size = Pt(9)
    fld = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
    fp._p.append(fld)
    return doc


def add_rich_runs(paragraph, text: str, base_size_pt: float = 11.0, base_color=None, default_bold: bool = False):
    """Render inline `code` as Consolas 9.5pt #8B1A1A and **bold** spans cleanly."""
    tokens = re.split(r"(`[^`]+`|\*\*[^*]+\*\*)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("`") and tok.endswith("`"):
            r = paragraph.add_run(tok[1:-1])
            r.font.name = "Consolas"
            _set_east_asia_font(r._r.get_or_add_rPr(), "Consolas")
            r.font.size = Pt(9.5)
            r.font.color.rgb = CRIMSON
        elif tok.startswith("**") and tok.endswith("**"):
            r = paragraph.add_run(tok[2:-2])
            r.font.name = "Arial"
            _set_east_asia_font(r._r.get_or_add_rPr(), "Arial")
            r.font.size = Pt(base_size_pt)
            r.font.bold = True
            if base_color:
                r.font.color.rgb = base_color
        else:
            r = paragraph.add_run(tok)
            r.font.name = "Arial"
            _set_east_asia_font(r._r.get_or_add_rPr(), "Arial")
            r.font.size = Pt(base_size_pt)
            r.font.bold = default_bold
            if base_color:
                r.font.color.rgb = base_color


def add_callout(doc: Document, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Twips(454)
    p.paragraph_format.right_indent = Twips(227)
    add_rich_runs(p, text, base_size_pt=11.0, base_color=CALLOUT_COLOR)
    return p


def add_styled_table(doc: Document, headers: list, rows: list, col_weights: list = None, landscape: bool = False):
    total_dxa = 13570 if landscape else 9970
    ncols = len(headers)
    if not col_weights:
        col_weights = [1] * ncols
    w_sum = sum(col_weights)
    col_dxa = [int(total_dxa * w / w_sum) for w in col_weights]
    col_dxa[-1] = total_dxa - sum(col_dxa[:-1])

    tbl = doc.add_table(rows=1 + len(rows), cols=ncols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{total_dxa}" w:type="dxa"/>'))
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="8EA0BF"/>'
            f'<w:left w:val="single" w:sz="4" w:space="0" w:color="8EA0BF"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="8EA0BF"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="8EA0BF"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="8EA0BF"/>'
            f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="8EA0BF"/>'
            f"</w:tblBorders>"
        )
    )

    all_rows = [headers] + rows
    for r_idx, r_vals in enumerate(all_rows):
        is_hdr = r_idx == 0
        tr = tbl.rows[r_idx]
        for c_idx, val in enumerate(r_vals):
            cell = tr.cells[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{col_dxa[c_idx]}" w:type="dxa"/>'))
            if is_hdr:
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="D9E2F3"/>'))
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.15
            add_rich_runs(p, str(val), base_size_pt=9.5, default_bold=is_hdr)
    return tbl
