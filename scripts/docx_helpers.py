"""Helper functions for academic DOCX formatting and XML-safe edits with python-docx."""

from __future__ import annotations

from pathlib import Path

from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Emu, Pt, RGBColor


THEME_FONT_ATTRS = ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme")
FONT_ATTRS = ("ascii", "hAnsi", "eastAsia", "cs")
SPECIAL_RUN_XPATH = (
    ".//w:drawing | .//w:pict | .//w:fldChar | .//w:instrText "
    "| .//w:fldSimple | .//w:tab | .//w:br | .//w:cr | .//m:oMath"
)


def _ensure_rpr(element) -> OxmlElement:
    rpr = element.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        element.insert(0, rpr)
    return rpr


def _normalize_rpr_fonts(
    rpr,
    font_name: str = "Times New Roman",
    size_pt: float | None = None,
    color_hex: str | None = "000000",
) -> None:
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)

    for attr in THEME_FONT_ATTRS:
        rfonts.attrib.pop(qn(f"w:{attr}"), None)
    for attr in FONT_ATTRS:
        rfonts.set(qn(f"w:{attr}"), font_name)

    if size_pt is not None:
        half_pts = str(int(round(size_pt * 2)))
        for tag in ("w:sz", "w:szCs"):
            sz_el = rpr.find(qn(tag))
            if sz_el is None:
                sz_el = OxmlElement(tag)
                rpr.append(sz_el)
            sz_el.set(qn("w:val"), half_pts)

    if color_hex is not None:
        color_el = rpr.find(qn("w:color"))
        if color_el is None:
            color_el = OxmlElement("w:color")
            rpr.append(color_el)
        color_el.set(qn("w:val"), color_hex)
        for theme_attr in ("themeColor", "themeTint", "themeShade"):
            color_el.attrib.pop(qn(f"w:{theme_attr}"), None)


def _iter_table_paragraphs(table, seen_tcs: set[int]):
    """Recursively yield paragraphs from table and nested tables, deduplicating merged cells."""
    for row in table.rows:
        for cell in row.cells:
            tc_id = id(cell._tc)
            if tc_id in seen_tcs:
                continue
            seen_tcs.add(tc_id)
            yield from cell.paragraphs
            for nested in cell.tables:
                yield from _iter_table_paragraphs(nested, seen_tcs)


def _iter_unique_header_footers(doc):
    seen_hf: set[int] = set()
    for section in doc.sections:
        for hf in (
            section.header,
            section.first_page_header,
            section.even_page_header,
            section.footer,
            section.first_page_footer,
            section.even_page_footer,
        ):
            if hf is None or hf._element is None:
                continue
            el_id = id(hf._element)
            if el_id in seen_hf:
                continue
            seen_hf.add(el_id)
            yield hf


def _iter_all_paragraphs(doc):
    seen_tcs: set[int] = set()
    yield from doc.paragraphs
    for table in doc.tables:
        yield from _iter_table_paragraphs(table, seen_tcs)
    for hf in _iter_unique_header_footers(doc):
        yield from hf.paragraphs
        for table in hf.tables:
            yield from _iter_table_paragraphs(table, seen_tcs)


def normalize_document_fonts(
    doc,
    font_name: str = "Times New Roman",
    body_size_pt: float = 12.0,
    color_hex: str = "000000",
    force_run_size: bool = False,
) -> None:
    """Apply target font across styles, paragraphs, nested tables, headers, and footers.

    Clears theme font/color bindings so Word and WordCraft do not fall back to
    Calibri or theme colors. Leaves OMML equation elements (<m:oMath>) intact.
    """
    for style in doc.styles:
        if hasattr(style, "font") and style.font is not None:
            style.font.name = font_name
            style.font.color.rgb = RGBColor.from_string(color_hex)
            if style.element is not None:
                rpr = style.element.find(qn("w:rPr"))
                if rpr is not None:
                    _normalize_rpr_fonts(rpr, font_name=font_name, color_hex=color_hex)

    for paragraph in _iter_all_paragraphs(doc):
        ppr = paragraph._p.find(qn("w:pPr"))
        if ppr is not None:
            p_rpr = ppr.find(qn("w:rPr"))
            if p_rpr is not None:
                _normalize_rpr_fonts(
                    p_rpr,
                    font_name=font_name,
                    size_pt=body_size_pt if force_run_size else None,
                    color_hex=color_hex,
                )

        for run in paragraph.runs:
            rpr = _ensure_rpr(run._r)
            run_size = body_size_pt if force_run_size else None
            if run_size is None and run.font.size is not None:
                run_size = run.font.size.pt
            _normalize_rpr_fonts(
                rpr,
                font_name=font_name,
                size_pt=run_size,
                color_hex=color_hex,
            )


def prevent_table_split(table, repeat_header: bool = True) -> None:
    """Prevent table rows from splitting across pages and repeat header row (recursively)."""
    for idx, row in enumerate(table.rows):
        tr_pr = row._tr.get_or_add_trPr()
        if tr_pr.find(qn("w:cantSplit")) is None:
            tr_pr.append(OxmlElement("w:cantSplit"))
        if repeat_header and idx == 0 and tr_pr.find(qn("w:tblHeader")) is None:
            tr_pr.append(OxmlElement("w:tblHeader"))
        for cell in row.cells:
            for nested in cell.tables:
                prevent_table_split(nested, repeat_header=False)


def reset_centered_paragraph_indents(doc) -> int:
    """Reset indents on centered paragraphs using XML XPath (safe on round-tripped DOCX)."""
    updated = 0
    for paragraph in _iter_all_paragraphs(doc):
        if paragraph._p.xpath('./w:pPr/w:jc[@w:val="center"]'):
            pf = paragraph.paragraph_format
            pf.first_line_indent = Pt(0)
            pf.left_indent = Pt(0)
            pf.right_indent = Pt(0)
            updated += 1
    return updated


def _is_plain_text_run(run) -> bool:
    return not bool(run._r.xpath(SPECIAL_RUN_XPATH))


def replace_text_preserve_drawings(paragraph, target: str, replacement: str) -> int:
    """Replace target text safely without deleting drawings, fields, tabs, or soft breaks.

    Handles both single-run matches and targets split across adjacent plain-text runs
    (common in Word templates due to spellcheck/rsid run splitting).
    """
    if not target:
        return 0

    replaced = 0
    # 1. Fast path: within individual plain-text runs
    for run in paragraph.runs:
        if not _is_plain_text_run(run):
            continue
        if target in run.text:
            count = run.text.count(target)
            run.text = run.text.replace(target, replacement)
            replaced += count

    # 2. Cross-run path: coalesce contiguous plain-text runs if target still spans across them
    runs = paragraph.runs
    i = 0
    while i < len(runs):
        if not _is_plain_text_run(runs[i]):
            i += 1
            continue
        j = i
        while j < len(runs) and _is_plain_text_run(runs[j]):
            j += 1
        combined = "".join(r.text for r in runs[i:j])
        if target in combined:
            count = combined.count(target)
            new_text = combined.replace(target, replacement)
            runs[i].text = new_text
            for k in range(i + 1, j):
                runs[k].text = ""
            replaced += count
        i = j

    return replaced


def count_drawings(doc) -> int:
    """Count embedded drawing/picture elements across body AND unique headers/footers."""
    total = len(doc.element.body.xpath(".//w:drawing | .//w:pict"))
    for hf in _iter_unique_header_footers(doc):
        total += len(hf._element.xpath(".//w:drawing | .//w:pict"))
    return total


def add_bottom_double_border(
    paragraph,
    color: str = "000000",
    sz: str = "18",
    space: str = "8",
) -> None:
    """Add a clean XML double bottom border (for official letterheads / kop surat)."""
    ppr = paragraph._p.get_or_add_pPr()
    existing = ppr.find(qn("w:pBdr"))
    if existing is not None:
        ppr.remove(existing)
    pbdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="double" w:sz="{sz}" w:space="{space}" w:color="{color}"/>'
        f"</w:pBdr>"
    )
    ppr.append(pbdr)


def enable_do_not_expand_shift_return(doc) -> None:
    """Prevent justified paragraphs from stretching short lines ending with Shift+Enter."""
    settings = doc.settings.element
    compat = settings.find(qn("w:compat"))
    if compat is None:
        compat = OxmlElement("w:compat")
        settings.append(compat)
    if compat.find(qn("w:doNotExpandShiftReturn")) is None:
        compat.append(OxmlElement("w:doNotExpandShiftReturn"))


MARGIN_PRESETS_CM = {
    "standard": (2.5, 2.5, 2.5, 2.5),       # top, bottom, left, right (tugas umum / makalah)
    "skripsi-4433": (4.0, 3.0, 4.0, 3.0),   # standar skripsi/tesis jilid nasional (4-4-3-3)
    "skripsi-3343": (3.0, 3.0, 4.0, 3.0),   # Undiksha / UI / IPB / Telkom (Atas 3, Bawah 3, Kiri 4, Kanan 3)
    "ui-skripsi": (3.0, 3.0, 4.0, 3.0),     # Universitas Indonesia
    "ipb-ppki": (3.0, 3.0, 4.0, 3.0),       # Institut Pertanian Bogor (PPKI)
    "itb-ta": (4.0, 3.0, 4.0, 3.0),         # Institut Teknologi Bandung
    "ugm-skripsi": (4.0, 3.0, 4.0, 3.0),    # Universitas Gadjah Mada
    "unpad-skripsi": (4.0, 3.0, 4.0, 3.0),  # Universitas Padjadjaran
    "ub-skripsi": (4.0, 3.0, 4.0, 3.0),     # Universitas Brawijaya
    "its-skripsi": (3.0, 2.5, 3.0, 2.0),    # Institut Teknologi Sepuluh Nopember
    "jurnal-standar": (3.0, 3.0, 3.0, 3.0), # Artikel jurnal nasional (3-3-3-3)
}


def apply_margin_preset(doc, preset: str = "standard", a4: bool = True) -> None:
    """Apply A4 paper dimensions and margin preset across portrait sections."""
    if preset not in MARGIN_PRESETS_CM:
        raise ValueError(f"Unknown preset {preset!r}; choose from {list(MARGIN_PRESETS_CM)}")
    top_cm, bottom_cm, left_cm, right_cm = MARGIN_PRESETS_CM[preset]
    for section in doc.sections:
        is_landscape = (
            section.page_width is not None
            and section.page_height is not None
            and section.page_width > section.page_height
        )
        if a4 and not is_landscape:
            section.page_width = Cm(21.0)
            section.page_height = Cm(29.7)
        if not is_landscape:
            section.top_margin = Cm(top_cm)
            section.bottom_margin = Cm(bottom_cm)
            section.left_margin = Cm(left_cm)
            section.right_margin = Cm(right_cm)


def configure_section_page_number(
    section,
    fmt: str = "decimal",
    start: int | None = 1,
    hide: bool = False,
    font_name: str = "Times New Roman",
    size_pt: float = 12.0,
) -> None:
    """Configure per-section footer page numbering cleanly.

    - hide=True: unlinks footer and clears its content (for Cover section).
    - fmt: 'lowerRoman' ('i, ii, iii') or 'decimal' ('1, 2, 3').
    - start: integer to restart numbering (e.g. 1), or None to continue from previous section.
    """
    footer = section.footer
    footer.is_linked_to_previous = False

    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    if start is not None:
        pg_num.set(qn("w:start"), str(start))
    else:
        pg_num.attrib.pop(qn("w:start"), None)

    for p in list(footer.paragraphs):
        p._element.getparent().remove(p._element)
    p = footer.add_paragraph()

    if hide:
        return

    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.first_line_indent = Pt(0)
    pf.left_indent = Pt(0)
    pf.right_indent = Pt(0)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)

    half_pts = str(int(round(size_pt * 2)))
    fld = parse_xml(
        f'<w:fldSimple {nsdecls("w")} w:instr="PAGE">'
        f"<w:r>"
        f"<w:rPr>"
        f'<w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:eastAsia="{font_name}" w:cs="{font_name}"/>'
        f'<w:color w:val="000000"/>'
        f'<w:sz w:val="{half_pts}"/>'
        f'<w:szCs w:val="{half_pts}"/>'
        f"</w:rPr>"
        f"<w:t>1</w:t>"
        f"</w:r>"
        f"</w:fldSimple>"
    )
    p._p.append(fld)


def set_section_landscape(section, continue_numbering: bool = True) -> None:
    """Switch a section (e.g. wide appendix) to landscape and swap dimensions safely."""
    section.orientation = WD_ORIENT.LANDSCAPE
    if section.page_width < section.page_height:
        section.page_width, section.page_height = section.page_height, section.page_width
    if continue_numbering:
        pg_num = section._sectPr.find(qn("w:pgNumType"))
        if pg_num is not None:
            pg_num.attrib.pop(qn("w:start"), None)


def insert_fitted_picture(
    paragraph,
    image_path: str | Path,
    section,
    max_height_ratio: float = 0.72,
):
    """Insert an image scaled to fit within BOTH printable width and usable page height."""
    from PIL import Image

    image_path = Path(image_path)
    with Image.open(image_path) as img:
        px_w, px_h = img.size

    usable_w = int(section.page_width - section.left_margin - section.right_margin)
    usable_h = int((section.page_height - section.top_margin - section.bottom_margin) * max_height_ratio)

    scale = min(usable_w / px_w, usable_h / px_h)
    target_w = Emu(int(px_w * scale))
    target_h = Emu(int(px_h * scale))

    pf = paragraph.paragraph_format
    pf.line_spacing = 1.0
    pf.first_line_indent = Pt(0)
    run = paragraph.add_run()
    return run.add_picture(str(image_path), width=target_w, height=target_h)


def configure_toc_leader_tabs(doc, font_name: str = "Times New Roman", size_pt: float = 12.0) -> int:
    """Set right-aligned dot-leader tab stops at exact printable width on TOC 1..3 styles."""
    section = doc.sections[0]
    usable_twips = int(round((section.page_width - section.left_margin - section.right_margin) / 635))
    half_pts = str(int(round(size_pt * 2)))
    updated = 0

    for level, style_name in enumerate(("TOC 1", "TOC 2", "TOC 3", "toc 1", "toc 2", "toc 3"), start=1):
        try:
            style = doc.styles[style_name]
        except KeyError:
            continue
        lvl_idx = ((level - 1) % 3)
        ppr = style.element.get_or_add_pPr()
        old_tabs = ppr.find(qn("w:tabs"))
        if old_tabs is not None:
            ppr.remove(old_tabs)
        ppr.append(
            parse_xml(
                f'<w:tabs {nsdecls("w")}>'
                f'<w:tab w:val="right" w:leader="dot" w:pos="{usable_twips}"/>'
                f"</w:tabs>"
            )
        )
        rpr = _ensure_rpr(style.element)
        _normalize_rpr_fonts(rpr, font_name=font_name, size_pt=size_pt, color_hex="000000")
        for b_tag in ("w:b", "w:bCs"):
            b_el = rpr.find(qn(b_tag))
            if lvl_idx == 0:
                if b_el is None:
                    rpr.append(OxmlElement(b_tag))
            elif b_el is not None:
                rpr.remove(b_el)
        sz_el = rpr.find(qn("w:sz"))
        if sz_el is not None:
            sz_el.set(qn("w:val"), half_pts)
        updated += 1
    return updated
