"""DealHQ Partners house-style helpers for python-docx.

Sets up a document with the firm's typography (Candara 11 pt, justified,
1.1 line spacing, 1-inch margins), header/footer conventions, draft
watermark in the brand colour #BF957F, cover-page franking, and a
dynamic table of contents field.

Usage:
    from dealhq_docx import (new_dealhq_document, add_header_footer,
                             add_draft_watermark, add_franking, add_toc_field,
                             add_main_heading, BRAND_COPPER)

    doc = new_dealhq_document()
    add_header_footer(doc, "[CLIENT] LIMITED CP - [DOCUMENT] DRAFT - V01[ddmmyyyy]")
    ... build cover page ...
    add_franking(doc, logo_path="path/to/firm-logo.png")  # logo not bundled
    add_draft_watermark(doc)   # drafts only; never for execution versions
    doc.save("out.docx")

The watermark is applied through the page header, and because the cover
page uses a "different first page" header, the watermark does not appear
on the cover, per house rules.
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Candara"
BODY_PT = 11
ADDRESS_PT = 9
BRAND_COPPER = RGBColor(0xBF, 0x95, 0x7F)  # #BF957F
CHARCOAL = RGBColor(0x33, 0x33, 0x33)      # #333333
FIRM_NAME = "DealHQ Partners"
FIRM_ADDRESS = ["3B, Dr Omon Ebhomenye Street,", "Lekki Phase 1,", "Lagos, Nigeria.", "www.dealhqpartners.com"]


def _set_style_font(style, name=FONT, size=BODY_PT):
    style.font.name = name
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), name)


def new_dealhq_document():
    """Create a Document with DealHQ defaults: Candara 11, justified,
    1.1 line spacing, 1-inch margins, different first page (cover)."""
    doc = Document()
    normal = doc.styles["Normal"]
    _set_style_font(normal)
    pf = normal.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing = 1.1
    pf.space_after = Pt(6)
    for h in ("Heading 1", "Heading 2", "Heading 3"):
        st = doc.styles[h]
        _set_style_font(st, size=BODY_PT)
        st.font.bold = True
        st.font.color.rgb = RGBColor(0, 0, 0)
    sec = doc.sections[0]
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(sec, m, Inches(1))
    sec.different_first_page_header_footer = True  # cover: no header/page number/watermark
    return doc


def add_header_footer(doc, header_text, footer_left=FIRM_NAME + " |"):
    """Header: DOCUMENT NAME - VERSION - DATE (capitalised).
    Footer: 'DealHQ Partners |' + page number. Skips the cover page."""
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]
    hp.text = ""
    run = hp.add_run(header_text.upper())
    run.font.name = FONT
    run.font.size = Pt(ADDRESS_PT)
    run.font.bold = True
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp = sec.footer.paragraphs[0]
    fp.text = ""
    r = fp.add_run(footer_left + " ")
    r.font.name = FONT
    r.font.size = Pt(ADDRESS_PT)
    _add_page_number(fp)
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT


def _add_page_number(paragraph):
    run = paragraph.add_run()
    run.font.name = FONT
    run.font.size = Pt(ADDRESS_PT)
    fld1, instr, fld2 = OxmlElement("w:fldChar"), OxmlElement("w:instrText"), OxmlElement("w:fldChar")
    fld1.set(qn("w:fldCharType"), "begin")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld2.set(qn("w:fldCharType"), "end")
    run._r.append(fld1); run._r.append(instr); run._r.append(fld2)


def add_draft_watermark(doc, text="DRAFT"):
    """Diagonal text watermark in brand copper #BF957F on every page except
    the cover (the cover uses the blank first-page header). Drafts only;
    execution versions must never carry a watermark."""
    sec = doc.sections[0]
    hdr_para = sec.header.paragraphs[0]
    pict_xml = (
        '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:pict xmlns:v="urn:schemas-microsoft-com:vml">'
        '<v:shape id="PowerPlusWaterMarkObject" type="#_x0000_t136" '
        'style="position:absolute;margin-left:0;margin-top:0;width:468pt;height:175.5pt;'
        'rotation:315;z-index:-251654144;mso-position-horizontal:center;'
        'mso-position-horizontal-relative:margin;mso-position-vertical:center;'
        'mso-position-vertical-relative:margin" fillcolor="#BF957F" stroked="f">'
        '<v:fill opacity=".35"/>'
        f'<v:textpath style="font-family:&quot;{FONT}&quot;;font-size:1pt" string="{text}"/>'
        "</v:shape></w:pict></w:r>"
    )
    from docx.oxml import parse_xml
    hdr_para._p.append(parse_xml(pict_xml))


def add_franking(doc, logo_path=None, logo_width_in=0.9):
    """Franking, right-aligned on the last line of the cover page:
    DealHQ logo + firm address (9 pt). Mandatory on all drafts."""
    if logo_path:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.add_run().add_picture(logo_path, width=Inches(logo_width_in))
    for i, line in enumerate(FIRM_ADDRESS):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(line)
        r.font.name = FONT
        r.font.size = Pt(ADDRESS_PT)


def add_cover_line(doc, text, size=13, bold=True, spacing=2.0):
    """A centred, double-spaced cover-page line (party names 12-14 pt)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = spacing
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    return p


def add_main_heading(doc, number, text):
    """Numbered main heading: capitalised, bold (e.g. '1. DEFINITIONS AND INTERPRETATION')."""
    p = doc.add_paragraph(style="Heading 1")
    r = p.add_run(f"{number}.\t{text.upper()}")
    r.font.name = FONT
    r.font.size = Pt(BODY_PT)
    r.font.bold = True
    return p


def add_toc_field(doc, title="TABLE OF CONTENTS"):
    """Dynamic TOC field (main headers, references and schedules).
    Required for documents longer than 10 pages. The user must update
    the field in Word (F9) to populate it."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(title)
    r.font.name = FONT
    r.font.bold = True
    tp = doc.add_paragraph()
    run = tp.add_run()
    fld1, instr, sep, fld2 = (OxmlElement("w:fldChar"), OxmlElement("w:instrText"),
                              OxmlElement("w:fldChar"), OxmlElement("w:fldChar"))
    fld1.set(qn("w:fldCharType"), "begin")
    instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-1" \\h \\z \\u'
    sep.set(qn("w:fldCharType"), "separate")
    fld2.set(qn("w:fldCharType"), "end")
    for el in (fld1, instr, sep, fld2):
        run._r.append(el)
    return tp


def add_page_break(doc):
    from docx.enum.text import WD_BREAK
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def add_intentionally_blank(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("[THE REST OF THIS PAGE HAS BEEN INTENTIONALLY LEFT BLANK]")
    r.font.name = FONT
    r.font.bold = True
    return p
