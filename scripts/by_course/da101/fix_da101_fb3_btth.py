from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import glob
import shutil
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = str(REPO_ROOT)
BAK_ROOT = os.path.join(ROOT, "backups", "output_bak")
DA_DIR = os.path.join(ROOT, "Học liệu đầu ra", "QTKD K26", "DA101 - Data Analyst Foundation")

def backup_file(path):
    rel = os.path.relpath(path, ROOT)
    bak = os.path.join(BAK_ROOT, rel)
    os.makedirs(os.path.dirname(bak), exist_ok=True)
    shutil.copy2(path, bak)

def clean_rubric_from_phieu(md_text, is_s14=False):
    if is_s14:
        # Replace "## Phần 2: Tự đánh giá theo Rubric Cuối môn..." block with neutral checklist (no rubric / self-score)
        pattern = re.compile(r"\n---\s*\n+## Phần 2: Tự đánh giá theo Rubric[^\n]*\n[\s\S]*$", re.MULTILINE)
        replacement = (
            "\n---\n\n"
            "## Phần 2: Tự kiểm tra hồ sơ bàn giao\n"
            "- **Checklist 4 tab chuẩn trên Google Sheets:** [ ] `01_Raw_Data` | [ ] `02_Clean_Data` | [ ] `03_Analysis_Pivot` | [ ] `04_Dashboard_Report`\n"
            "- **Xác nhận quyền truy cập:** [ ] Đã bật quyền `Anyone with the link — Viewer` cho liên kết Google Sheets trước khi nộp bài.\n"
        )
        new_text, count = pattern.subn(replacement, md_text)
        if count == 0:
            raise ValueError("S14 Rubric section pattern not matched!")
        return new_text.strip() + "\n"
    else:
        # Remove "## Phần 2: Tự đánh giá theo tiêu chí Rubric" and its preceding divider
        pattern = re.compile(r"\n---\s*\n+## Phần 2: Tự đánh giá theo tiêu chí Rubric[\s\S]*$", re.MULTILINE)
        new_text, count = pattern.subn("\n", md_text)
        if count == 0:
            # Fallback if no --- before it
            pattern2 = re.compile(r"\n+## Phần 2: Tự đánh giá theo tiêu chí Rubric[\s\S]*$", re.MULTILINE)
            new_text, count = pattern2.subn("\n", md_text)
        return new_text.strip() + "\n"

def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tcPr.append(shd)

def add_formatted_runs(p, text):
    # Parse **bold**, *italic*, `code` inline tokens
    token_re = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)")
    pos = 0
    for m in token_re.finditer(text):
        if m.start() > pos:
            p.add_run(text[pos:m.start()])
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            r = p.add_run(tok[2:-2])
            r.bold = True
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(10)
        elif tok.startswith("*") and tok.endswith("*"):
            r = p.add_run(tok[1:-1])
            r.italic = True
        pos = m.end()
    if pos < len(text):
        p.add_run(text[pos:])

def md_to_docx(md_text, docx_path):
    doc = Document()
    # Configure margins & default font
    for sec in doc.sections:
        sec.top_margin = Inches(0.75)
        sec.bottom_margin = Inches(0.75)
        sec.left_margin = Inches(0.75)
        sec.right_margin = Inches(0.75)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)

    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        # Skip HTML div wrappers
        if s in ("<div class=\"overflow-x-auto\">", "</div>", ""):
            i += 1
            continue
        if s == "---":
            i += 1
            continue

        # Markdown table
        if s.startswith("|") and s.endswith("|"):
            tbl_lines = []
            while i < len(lines) and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            # Parse rows (skip alignment row ---)
            rows_data = []
            for tl in tbl_lines:
                cells = [c.strip() for c in tl.strip("|").split("|")]
                if all(re.match(r"^:?-+:?$", c) for c in cells):
                    continue
                rows_data.append(cells)
            if rows_data:
                ncols = max(len(r) for r in rows_data)
                table = doc.add_table(rows=len(rows_data), cols=ncols)
                table.style = "Table Grid"
                for r_idx, r_cells in enumerate(rows_data):
                    for c_idx in range(ncols):
                        val = r_cells[c_idx] if c_idx < len(r_cells) else ""
                        cell = table.cell(r_idx, c_idx)
                        p = cell.paragraphs[0]
                        p.paragraph_format.space_before = Pt(2)
                        p.paragraph_format.space_after = Pt(2)
                        add_formatted_runs(p, val)
                        if r_idx == 0:
                            set_cell_shading(cell, "D9E2F3")
                            for run in p.runs:
                                run.bold = True
            continue

        # Headings
        if s.startswith("# "):
            p = doc.add_heading(level=1)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(s[2:].strip())
            r.font.name = "Calibri"
            r.font.size = Pt(16)
            r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
            i += 1
            continue
        if s.startswith("## "):
            p = doc.add_heading(level=2)
            r = p.add_run(s[3:].strip())
            r.font.name = "Calibri"
            r.font.size = Pt(13)
            r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
            i += 1
            continue
        if s.startswith("### "):
            p = doc.add_heading(level=3)
            r = p.add_run(s[4:].strip())
            r.font.name = "Calibri"
            r.font.size = Pt(11.5)
            r.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)
            i += 1
            continue

        # Blockquote
        if s.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(4)
            add_formatted_runs(p, s[2:].strip())
            i += 1
            continue

        # Bullet / numbered list
        m_ul = re.match(r"^(\s*)[-*]\s+(.*)$", raw)
        m_ol = re.match(r"^(\s*)\d+\.\s+(.*)$", raw)
        if m_ul:
            indent = len(m_ul.group(1))
            p = doc.add_paragraph(style="List Bullet")
            if indent >= 2:
                p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2)
            add_formatted_runs(p, m_ul.group(2).strip())
            i += 1
            continue
        if m_ol:
            indent = len(m_ol.group(1))
            p = doc.add_paragraph(style="List Number")
            if indent >= 2:
                p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2)
            add_formatted_runs(p, m_ol.group(2).strip())
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        add_formatted_runs(p, s)
        i += 1

    doc.save(docx_path)

phieu_files = sorted(glob.glob(os.path.join(DA_DIR, "Session *", "BTTH", "*Phieu_Trinh_Bay_Bai_Lam.md")))
assert len(phieu_files) == 14, f"Expected 14 Phieu files, found {len(phieu_files)}"

cleaned_count = 0
docx_count = 0
for md_path in phieu_files:
    bn = os.path.basename(md_path)
    orig = open(md_path, encoding="utf-8").read()
    is_s14 = "S14" in bn
    if "rubric" in orig.lower():
        backup_file(md_path)
        updated = clean_rubric_from_phieu(orig, is_s14=is_s14)
        assert "rubric" not in updated.lower(), f"Rubric still present in {bn}!"
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(updated)
        cleaned_count += 1
        final_md = updated
    else:
        final_md = orig

    docx_path = os.path.splitext(md_path)[0] + ".docx"
    if os.path.exists(docx_path):
        backup_file(docx_path)
    md_to_docx(final_md, docx_path)
    docx_count += 1
    print(f"OK: {bn} -> cleaned={('rubric' in orig.lower())} | docx={os.path.basename(docx_path)}")

print(f"\nSUMMARY: Cleaned Rubric mentions in {cleaned_count}/14 .md files; generated {docx_count}/14 .docx templates.")
