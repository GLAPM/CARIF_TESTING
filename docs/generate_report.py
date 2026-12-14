# -*- coding: utf-8 -*-
"""
Script sinh Báo cáo Đồ án Tốt nghiệp chuẩn biểu mẫu FPT Polytechnic Đà Nẵng
(Mã biểu mẫu: 07.01.16- BM/FPL/HDCV/FE) cho dự án:
CAR:IF Exclusive Showroom (Porsche & BMW) - Full-Stack Spring Boot 3.3.4, MySQL 8.0 & Selenium TestNG.

Giai đoạn 1: Khởi tạo khung văn bản chuẩn FPT Polytechnic + build_part_1(doc)
(Trang bìa, Lời cảm ơn, Lời cam kết, Mục lục, Danh mục hình/bảng/thuật ngữ,
 Phần Mở Đầu, Chương I: Cơ sở lý thuyết, Chương II: Phân tích & Thiết kế hệ thống).
"""

from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

FORM_CODE = "07.01.16- BM/FPL/HDCV/FE"
FONT_MAIN = "Times New Roman"
FONT_CODE = "Consolas"

COLOR_PRIMARY = RGBColor(0x1B, 0x36, 0x5D)   # Xanh navy học thuật
COLOR_ACCENT = RGBColor(0x0F, 0x2C, 0x7A)    # Xanh đậm tiêu đề phụ
COLOR_DARK = RGBColor(0x11, 0x18, 0x27)      # Đen văn bản
COLOR_MUTED = RGBColor(0x4B, 0x55, 0x63)     # Xám chú thích


# =============================================================================
# CÁC HÀM HỖ TRỢ ĐỊNH DẠNG CHUẨN FPT POLYTECHNIC (TIMES NEW ROMAN 13PT, 1.3)
# =============================================================================

def set_run_font(run, font_name=FONT_MAIN, size_pt=13, bold=False, italic=False, color=COLOR_DARK):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    r_fonts.set(qn("w:ascii"), font_name)
    r_fonts.set(qn("w:hAnsi"), font_name)
    r_fonts.set(qn("w:cs"), font_name)
    r_fonts.set(qn("w:eastAsia"), font_name)


def configure_document_styles(doc: Document):
    """Cấu hình khổ giấy A4, lề chuẩn báo cáo và style Normal Times New Roman 13pt, giãn dòng 1.3."""
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)
        section.header_distance = Cm(1.0)
        section.footer_distance = Cm(1.0)
        section.different_first_page_header_footer = True

    normal = doc.styles["Normal"]
    normal.font.name = FONT_MAIN
    normal.font.size = Pt(13)
    normal.font.color.rgb = COLOR_DARK
    r_pr = normal.element.get_or_add_rPr()
    r_fonts = OxmlElement("w:rFonts")
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        r_fonts.set(qn(attr), FONT_MAIN)
    r_pr.append(r_fonts)

    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.3
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)

    for level, size, space_b, space_a in [
        ("Heading 1", 16, 14, 8),
        ("Heading 2", 14, 12, 6),
        ("Heading 3", 13, 8, 4),
    ]:
        st = doc.styles[level]
        st.font.name = FONT_MAIN
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = COLOR_PRIMARY if level == "Heading 1" else COLOR_ACCENT
        st.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        st.paragraph_format.line_spacing = 1.3
        st.paragraph_format.space_before = Pt(space_b)
        st.paragraph_format.space_after = Pt(space_a)
        st.paragraph_format.keep_with_next = True


def _add_page_number_field(paragraph, field_name: str):
    run_begin = paragraph.add_run()
    set_run_font(run_begin, size_pt=10, color=COLOR_MUTED)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run_begin._r.append(fld_begin)

    run_instr = paragraph.add_run()
    set_run_font(run_instr, size_pt=10, color=COLOR_MUTED)
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {field_name} "
    run_instr._r.append(instr)

    run_sep = paragraph.add_run()
    set_run_font(run_sep, size_pt=10, color=COLOR_MUTED)
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    run_sep._r.append(fld_sep)

    run_val = paragraph.add_run("1")
    set_run_font(run_val, size_pt=10, color=COLOR_MUTED)

    run_end = paragraph.add_run()
    set_run_font(run_end, size_pt=10, color=COLOR_MUTED)
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run_end._r.append(fld_end)


def configure_header_footer(doc: Document):
    """Thiết lập Header/Footer chuẩn biểu mẫu 07.01.16- BM/FPL/HDCV/FE (bỏ qua trang bìa đầu tiên)."""
    section = doc.sections[0]

    # Header (từ trang 2 trở đi)
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hp.paragraph_format.space_after = Pt(4)
    p_pr = hp._p.get_or_add_pPr()
    p_bdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="4" w:color="CBD5E1"/></w:pBdr>')
    p_pr.append(p_bdr)
    r_left = hp.add_run("TRƯỜNG CAO ĐẲNG FPT POLYTECHNIC ĐÀ NẴNG\t\t")
    set_run_font(r_left, size_pt=10, bold=True, color=COLOR_PRIMARY)
    r_right = hp.add_run(FORM_CODE)
    set_run_font(r_right, size_pt=10, italic=True, color=COLOR_MUTED)

    # Footer (từ trang 2 trở đi)
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    fp.paragraph_format.space_before = Pt(4)
    fp_pr = fp._p.get_or_add_pPr()
    fp_bdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="6" w:space="4" w:color="CBD5E1"/></w:pBdr>')
    fp_pr.append(fp_bdr)
    r_fleft = fp.add_run("Đồ án Tốt nghiệp: Hệ thống CAR:IF Exclusive Porsche & BMW Showroom\t\tTrang ")
    set_run_font(r_fleft, size_pt=10, italic=True, color=COLOR_MUTED)
    _add_page_number_field(fp, "PAGE")
    r_slash = fp.add_run(" / ")
    set_run_font(r_slash, size_pt=10, color=COLOR_MUTED)
    _add_page_number_field(fp, "NUMPAGES")


def add_body_p(doc: Document, text: str, bold_prefix: str = "", space_after: int = 6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        set_run_font(rb, size_pt=13, bold=True)
    r = p.add_run(text)
    set_run_font(r, size_pt=13)
    return p


def add_bullet_p(doc: Document, bold_prefix: str, text: str):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(4)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        set_run_font(rb, size_pt=13, bold=True)
    r = p.add_run(text)
    set_run_font(r, size_pt=13)
    return p


def add_chapter_title(doc: Document, title: str, page_break_before: bool = True):
    if page_break_before:
        doc.add_page_break()
    p = doc.add_heading(title, level=1)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(12)
    for r in p.runs:
        set_run_font(r, size_pt=16, bold=True, color=COLOR_PRIMARY)
    return p


def add_h2(doc: Document, title: str):
    p = doc.add_heading(title, level=2)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in p.runs:
        set_run_font(r, size_pt=14, bold=True, color=COLOR_ACCENT)
    return p


def add_h3(doc: Document, title: str):
    p = doc.add_heading(title, level=3)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in p.runs:
        set_run_font(r, size_pt=13, bold=True, color=COLOR_DARK)
    return p


def add_caption(doc: Document, text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(text)
    set_run_font(r, size_pt=11.5, bold=True, italic=True, color=COLOR_MUTED)
    return p


def add_code_block(doc: Document, title: str, code_text: str):
    """Hiển thị mã nguồn PlantUML / Mermaid / SQL trong khung viền xám sạch sẽ, dễ sao chép render."""
    cap = doc.add_paragraph()
    cap.paragraph_format.space_before = Pt(6)
    cap.paragraph_format.space_after = Pt(3)
    cap.paragraph_format.keep_with_next = True
    rc = cap.add_run(title)
    set_run_font(rc, size_pt=12, bold=True, italic=True, color=COLOR_ACCENT)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Cm(16.0)
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_pr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>'))
    tc_pr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="18" w:space="0" w:color="1B365D"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '</w:tcBorders>'
    ))
    tc_pr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        '<w:top w:w="120" w:type="dxa"/><w:bottom w:w="120" w:type="dxa"/>'
        '<w:left w:w="160" w:type="dxa"/><w:right w:w="140" w:type="dxa"/>'
        '</w:tcMar>'
    ))

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(code_text.strip())
    set_run_font(run, font_name=FONT_CODE, size_pt=9.5, color=RGBColor(0x0F, 0x17, 0x2A))

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_styled_table(doc: Document, headers: list, rows: list, col_widths_cm: list = None, font_size_pt: float = 11.0):
    """Tạo bảng chuẩn FPT Polytechnic: kẻ khung 4 cạnh, tiêu đề xanh navy chữ trắng lặp lại khi qua trang."""
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    tbl_pr = tbl._tbl.tblPr
    tbl_borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="64748B"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="64748B"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="64748B"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="64748B"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders>'
    )
    tbl_pr.append(tbl_borders)

    # Header row
    hdr_row = tbl.rows[0]
    hdr_tr_pr = hdr_row._tr.get_or_add_trPr()
    hdr_tr_pr.append(OxmlElement("w:tblHeader"))
    hdr_tr_pr.append(OxmlElement("w:cantSplit"))

    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        if col_widths_cm and c_idx < len(col_widths_cm):
            cell.width = Cm(col_widths_cm[c_idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        tc_pr = cell._tc.get_or_add_tcPr()
        tc_pr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="1B365D"/>'))
        tc_pr.append(parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            '<w:top w:w="90" w:type="dxa"/><w:bottom w:w="90" w:type="dxa"/>'
            '<w:left w:w="100" w:type="dxa"/><w:right w:w="100" w:type="dxa"/>'
            '</w:tcMar>'
        ))
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(str(h_text))
        set_run_font(r, size_pt=font_size_pt, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        tr_pr = row._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))
        bg_hex = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"

        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            if col_widths_cm and c_idx < len(col_widths_cm):
                cell.width = Cm(col_widths_cm[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_pr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_hex}"/>'))
            tc_pr.append(parse_xml(
                f'<w:tcMar {nsdecls("w")}>'
                '<w:top w:w="70" w:type="dxa"/><w:bottom w:w="70" w:type="dxa"/>'
                '<w:left w:w="90" w:type="dxa"/><w:right w:w="90" w:type="dxa"/>'
                '</w:tcMar>'
            ))
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val))
            set_run_font(r, size_pt=font_size_pt, bold=(c_idx == 0))

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)
    return tbl


# =============================================================================
# PHẦN MỞ ĐẦU & CÁC TRANG THỦ TỤC CHUẨN FPT POLYTECHNIC
# =============================================================================

def _build_cover_and_front_matter(doc: Document):
    # ---- 1. TRANG BÌA CHUẨN FPT POLYTECHNIC ĐÀ NẴNG ----
    cover_box = doc.add_table(rows=1, cols=1)
    cover_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_cell = cover_box.cell(0, 0)
    c_cell.width = Cm(16.0)
    tc_pr = c_cell._tc.get_or_add_tcPr()
    tc_pr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:top w:val="double" w:sz="12" w:space="0" w:color="1B365D"/>'
        '<w:left w:val="double" w:sz="12" w:space="0" w:color="1B365D"/>'
        '<w:bottom w:val="double" w:sz="12" w:space="0" w:color="1B365D"/>'
        '<w:right w:val="double" w:sz="12" w:space="0" w:color="1B365D"/>'
        '</w:tcBorders>'
    ))
    tc_pr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        '<w:top w:w="320" w:type="dxa"/><w:bottom w:w="320" w:type="dxa"/>'
        '<w:left w:w="260" w:type="dxa"/><w:right w:w="260" w:type="dxa"/>'
        '</w:tcMar>'
    ))

    def _cp(text, size=13, bold=False, italic=False, color=COLOR_DARK, after=6, before=0):
        p = c_cell.add_paragraph() if len(c_cell.paragraphs[0].text) > 0 or len(c_cell.paragraphs) > 1 else c_cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        p.paragraph_format.line_spacing = 1.25
        r = p.add_run(text)
        set_run_font(r, size_pt=size, bold=bold, italic=italic, color=color)
        return p

    _cp("BỘ LAO ĐỘNG – THƯƠNG BINH VÀ XÃ HỘI", size=13, bold=True, color=COLOR_PRIMARY, after=2)
    _cp("TRƯỜNG CAO ĐẲNG FPT POLYTECHNIC – CƠ SỞ ĐÀ NẴNG", size=14, bold=True, color=COLOR_PRIMARY, after=4)
    _cp("KHOA CÔNG NGHỆ THÔNG TIN", size=13, bold=True, color=COLOR_MUTED, after=18)
    _cp("────────── ❖ ──────────", size=12, color=COLOR_ACCENT, after=28)

    _cp("BÁO CÁO ĐỒ ÁN TỐT NGHIỆP", size=22, bold=True, color=COLOR_PRIMARY, after=8)
    _cp("MÃ BIỂU MẪU: " + FORM_CODE, size=11, italic=True, color=COLOR_MUTED, after=24)

    _cp("ĐỀ TÀI:", size=13, bold=True, color=COLOR_DARK, after=6)
    _cp(
        "XÂY DỰNG HỆ THỐNG WEBSITE SHOWROOM SIÊU XE HẠNG SANG CAR:IF "
        "(PORSCHE & BMW) TÍCH HỢP CẤU HÌNH 3D, CRM BÁN HÀNG, "
        "GIÁM SÁT AN NINH SOC SIEM & KIỂM THỬ TỰ ĐỘNG SELENIUM",
        size=15, bold=True, color=COLOR_ACCENT, after=32
    )

    info_lines = [
        ("Chuyên ngành: ", "[Phát triển phần mềm / Lập trình Web]"),
        ("Mã môn học: ", "[PRO2112 / AISOF309 – Đồ án Tốt nghiệp]"),
        ("Giảng viên hướng dẫn: ", "[Họ và tên Giảng viên hướng dẫn]"),
        ("Nhóm thực hiện: ", "[Tên nhóm thực hiện]"),
        ("Sinh viên 1: ", "[Họ và tên SV 1] – [MSSV 1]"),
        ("Sinh viên 2: ", "[Họ và tên SV 2] – [MSSV 2]"),
        ("Sinh viên 3: ", "[Họ và tên SV 3] – [MSSV 3]"),
        ("Lớp: ", "[Mã lớp]"),
    ]
    for lbl, val in info_lines:
        p = c_cell.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(2.2)
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        rl = p.add_run(lbl)
        set_run_font(rl, size_pt=13, bold=True)
        rv = p.add_run(val)
        set_run_font(rv, size_pt=13)

    _cp("Đà Nẵng, tháng [MM] năm 2026", size=13, bold=True, italic=True, color=COLOR_PRIMARY, before=36, after=4)

    # ---- 2. LỜI CẢM ƠN ----
    add_chapter_title(doc, "LỜI CẢM ƠN", page_break_before=True)
    add_body_p(
        doc,
        "Lời đầu tiên, nhóm sinh viên thực hiện đề tài xin gửi lời tri ân sâu sắc tới Ban Giám hiệu "
        "Trường Cao đẳng FPT Polytechnic – Cơ sở Đà Nẵng cùng toàn thể Quý Thầy, Cô Khoa Công nghệ Thông tin "
        "đã luôn tận tâm giảng dạy, trang bị nền tảng kiến thức chuyên môn vững chắc từ kiến trúc lập trình Java, "
        "Spring Boot, thiết kế cơ sở dữ liệu quan hệ MySQL, bảo mật ứng dụng Web cho đến quy trình kiểm thử tự động "
        "phần mềm xuyên suốt thời gian học tập tại nhà trường."
    )
    add_body_p(
        doc,
        "Nhóm chúng em xin bày tỏ lòng biết ơn chân thành nhất tới Giảng viên hướng dẫn [Họ và tên Giảng viên hướng dẫn], "
        "người đã trực tiếp định hướng đề tài, theo sát tiến độ hàng tuần, góp ý chi tiết về mô hình phân tích thiết kế, "
        "kiến trúc phân quyền RBAC, tối ưu luồng nghiệp vụ báo giá lăn bánh và chuẩn hóa bộ kiểm thử tự động Selenium WebDriver + TestNG "
        "để hệ thống CAR:IF Exclusive Porsche & BMW Showroom đạt được độ hoàn thiện cao nhất."
    )
    add_body_p(
        doc,
        "Chúng em cũng xin cảm ơn gia đình, người thân và bạn bè đã luôn động viên, hỗ trợ tinh thần cũng như tạo điều kiện "
        "thuận lợi để nhóm hoàn thành đồ án đúng thời hạn. Do quỹ thời gian thực hiện và kinh nghiệm thực tế vẫn còn những giới hạn "
        "nhất định, báo cáo khó tránh khỏi các thiếu sót nhỏ; nhóm rất mong nhận được những ý kiến đóng góp quý báu từ Hội đồng chấm "
        "Đồ án Tốt nghiệp để sản phẩm ngày càng hoàn thiện hơn."
    )
    p_sign = doc.add_paragraph()
    p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign.paragraph_format.space_before = Pt(12)
    rs = p_sign.add_run("Đà Nẵng, tháng [MM] năm 2026\nNhóm sinh viên thực hiện")
    set_run_font(rs, size_pt=13, bold=True, italic=True)

    # ---- 3. LỜI CAM KẾT ----
    add_chapter_title(doc, "LỜI CAM KẾT", page_break_before=True)
    add_body_p(
        doc,
        "Nhóm tác giả đồ án xin cam đoan rằng toàn bộ nội dung báo cáo, các sơ đồ phân tích thiết kế hệ thống (Use Case, Activity, "
        "Sequence, Class Diagram, ERD, Sitemap), cấu trúc cơ sở dữ liệu MySQL 8.0, mã nguồn Backend Spring Boot 3.3.4, giao diện Web "
        "Frontend và bộ kịch bản kiểm thử tự động Selenium WebDriver + TestNG trong đề tài “Xây dựng hệ thống Website Showroom Siêu xe "
        "hạng sang CAR:IF (Porsche & BMW)” đều do chính các thành viên trong nhóm trực tiếp nghiên cứu, xây dựng và kiểm chứng."
    )
    add_body_p(
        doc,
        "Mọi tài liệu tham khảo, thư viện mã nguồn mở (Spring Framework, Google Identity Services, Model-Viewer WebGL, Tailwind CSS, "
        "Selenium Java, TestNG) và bộ kiểm thử chuẩn đều được trích dẫn minh bạch, đúng quy định bản quyền học thuật. Nhóm hoàn toàn "
        "chịu trách nhiệm trước Hội đồng chấm Đồ án Tốt nghiệp Trường Cao đẳng FPT Polytechnic Đà Nẵng về tính trung thực và nguyên bản của sản phẩm."
    )
    add_styled_table(
        doc,
        ["STT", "Họ và tên sinh viên", "Mã số sinh viên (MSSV)", "Chữ ký xác nhận"],
        [
            ["1", "[Họ và tên SV 1]", "[MSSV 1]", "[Ký tên]"],
            ["2", "[Họ và tên SV 2]", "[MSSV 2]", "[Ký tên]"],
            ["3", "[Họ và tên SV 3]", "[MSSV 3]", "[Ký tên]"],
        ],
        col_widths_cm=[1.5, 5.5, 4.5, 4.5],
        font_size_pt=12,
    )

    # ---- 4. MỤC LỤC TỔNG QUÁT ----
    add_chapter_title(doc, "MỤC LỤC", page_break_before=True)
    add_body_p(
        doc,
        "Ghi chú: Sau khi tổng hợp toàn văn báo cáo trong Microsoft Word, nhấn chuột phải vào vùng Mục lục tự động "
        "(References → Table of Contents → Update Entire Table) để đồng bộ số trang thực tế.",
        bold_prefix="Hướng dẫn cập nhật số trang Word: "
    )
    toc_rows = [
        ["", "LỜI CẢM ƠN", "ii"],
        ["", "LỜI CAM KẾT", "iii"],
        ["", "DANH MỤC HÌNH ẢNH", "v"],
        ["", "DANH MỤC BẢNG BIỂU", "vi"],
        ["", "DANH SÁCH THUẬT NGỮ VÀ TỪ VIẾT TẮT", "vii"],
        ["", "PHẦN MỞ ĐẦU", "1"],
        ["", "1. Phân tích hiện trạng nghiệp vụ Showroom siêu xe", "1"],
        ["", "2. Mục đích, mục tiêu, tính năng, đối tượng sử dụng & công nghệ phát triển", "3"],
        ["", "3. Kế hoạch thực hiện & phân công dự án (Gantt 16 đầu việc)", "6"],
        ["CHƯƠNG I", "CƠ SỞ LÝ THUYẾT", "8"],
        ["", "1.1. Mô hình kiến trúc Client-Server & Giao thức RESTful HTTP/JSON", "8"],
        ["", "1.2. Ngôn ngữ Java 21 LTS & Hệ sinh thái Spring Boot 3.3.4", "10"],
        ["", "1.3. Kiến trúc phân tầng Layered MVC (Controller – Service – Repository – Entity)", "12"],
        ["", "1.4. Cơ sở dữ liệu MySQL 8.0 & Cơ chế Soft Delete (delete_flag / is_active)", "14"],
        ["", "1.5. Bảo mật xác thực JWT (HMAC-SHA256), BCrypt & Phân quyền RBAC", "16"],
        ["", "1.6. Kiểm thử tự động Selenium WebDriver 4.25.0 & TestNG 7.10.2", "18"],
        ["CHƯƠNG II", "PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG", "20"],
        ["", "2.1. Phân tích nghiệp vụ chi tiết các vai trò (Guest, Customer, Sales, Inventory, Super Admin & SOC)", "20"],
        ["", "2.2. Thiết kế mô hình hóa hệ thống (Use Case, Activity, Sequence, Class Diagram & Sitemap)", "23"],
        ["", "2.3. Thiết kế cơ sở dữ liệu (ERD & Từ điển dữ liệu 14 bảng MySQL 8.0)", "34"],
        ["", "2.4. Đặc tả UI Component chi tiết các màn hình trọng tâm", "46"],
        ["CHƯƠNG III", "TRIỂN KHAI MÃ NGUỒN HỆ THỐNG", "52"],
        ["", "3.1. Sơ đồ cây thư mục mã nguồn thực tế (backend, frontend, automation-test, database)", "52"],
        ["", "3.2. Cấu hình kết nối MySQL (HikariCP), Spring Security & JavaMailSender", "56"],
        ["", "3.3. Trích dẫn & phân tích chi tiết các đoạn mã cốt lõi (Backend & Frontend)", "58"],
        ["CHƯƠNG IV", "KIỂM THỬ HỆ THỐNG (MANUAL & AUTOMATION TESTING)", "68"],
        ["", "4.1. Kiểm thử thủ công (Manual Testing) theo từng phân hệ nghiệp vụ", "68"],
        ["", "4.2. Kiểm thử tự động (Selenium WebDriver 4.25.0 & TestNG 7.10.2)", "74"],
        ["CHƯƠNG V", "TRIỂN KHAI VÀ VẬN HÀNH HỆ THỐNG (DEPLOYMENT)", "80"],
        ["", "5.1. Đóng gói file thực thi .jar bằng Maven & quản lý biến môi trường", "80"],
        ["", "5.2. Cấu hình MySQL 8.0 Production & sao lưu tự động", "81"],
        ["", "5.3. Thiết lập Reverse Proxy Nginx, SSL & Tường lửa UFW", "82"],
        ["", "5.4. Quản lý tiến trình dịch vụ Linux systemd", "84"],
        ["CHƯƠNG VI", "HẠN CHẾ, HƯỚNG PHÁT TRIỂN & KẾT LUẬN", "85"],
        ["", "6.1. Hạn chế hiện tại của hệ thống", "85"],
        ["", "6.2. Hướng phát triển tương lai (WebGL, Mobile App, AI Concierge)", "86"],
        ["", "6.3. Kết luận tổng kết đồ án", "88"],
        ["PHỤ LỤC", "TÀI LIỆU THAM KHẢO", "89"],
    ]
    add_styled_table(doc, ["Mục", "Nội dung đề mục", "Trang"], toc_rows, col_widths_cm=[2.6, 11.4, 2.0], font_size_pt=11)

    # ---- 5. DANH MỤC HÌNH ẢNH ----
    add_chapter_title(doc, "DANH MỤC HÌNH ẢNH", page_break_before=True)
    fig_rows = [
        ["Hình 1.1", "Kiến trúc giao tiếp Client-Server RESTful Stateless trong hệ thống CAR:IF", "Chương I"],
        ["Hình 1.2", "Mô hình phân tầng Layered MVC của Backend Spring Boot 3.3.4", "Chương I"],
        ["Hình 1.3", "Quy trình kiểm tra Token JWT & Chặn IP Blacklist tại AuthTokenFilter", "Chương I"],
        ["Hình 2.1", "Sơ đồ Use Case tổng quát hệ thống CAR:IF Exclusive Showroom", "Chương II"],
        ["Hình 2.2", "Sơ đồ Use Case phân hệ Xác thực, Đăng ký Email OTP & Google OAuth 2.0", "Chương II"],
        ["Hình 2.3", "Sơ đồ Use Case phân hệ Trưng bày 13 siêu xe Porsche & BMW + Studio 3D", "Chương II"],
        ["Hình 2.4", "Sơ đồ Use Case phân hệ Nhận Báo giá & Đặt lịch xem xe tại đại lý", "Chương II"],
        ["Hình 2.5", "Sơ đồ Use Case phân hệ Quản trị ERP & CRM (admin.html)", "Chương II"],
        ["Hình 2.6", "Sơ đồ Use Case phân hệ Trung tâm Giám sát An ninh SOC SIEM & WAF", "Chương II"],
        ["Hình 2.7", "Activity Diagram luồng Nhận Báo Giá Lăn Bánh & Hẹn Xem Xe Tại Đại Lý", "Chương II"],
        ["Hình 2.8", "Sequence Diagram luồng Xác thực Đăng nhập, Brute-Force Lockout & Google OAuth", "Chương II"],
        ["Hình 2.9", "Sequence Diagram luồng Gửi Yêu Cầu Báo Giá & Lưu CRM + Gmail SMTP", "Chương II"],
        ["Hình 2.10", "Class Diagram kiến trúc Backend Spring Boot (Controller – Service – Entity)", "Chương II"],
        ["Hình 2.11", "Sitemap tổng thể phân hệ Public Showroom & Back-Office ERP", "Chương II"],
        ["Hình 2.12", "Sơ đồ thực thể kết hợp (ERD) 14 bảng MySQL 8.0 database car_showroom", "Chương II"],
        ["Hình 3.1", "Sơ đồ cây thư mục mã nguồn thực tế của toàn bộ dự án CAR:IF", "Chương III"],
        ["Hình 4.1", "Kiến trúc chạy song song Cross-Browser (Chrome & Edge) với ThreadLocal<WebDriver>", "Chương IV"],
    ]
    add_styled_table(doc, ["Ký hiệu", "Tên hình ảnh / Sơ đồ thiết kế", "Vị trí"], fig_rows, col_widths_cm=[2.4, 11.4, 2.2], font_size_pt=11)

    # ---- 6. DANH MỤC BẢNG BIỂU ----
    add_chapter_title(doc, "DANH MỤC BẢNG BIỂU", page_break_before=True)
    tbl_list = [
        ["Bảng 0.1", "Tổng hợp công nghệ và công cụ phát triển hệ thống CAR:IF", "Phần Mở Đầu"],
        ["Bảng 0.2", "Kế hoạch thực hiện & phân công công việc dự án (Gantt 16 đầu việc)", "Phần Mở Đầu"],
        ["Bảng 2.1", "Ma trận phân quyền truy cập tài nguyên theo 4 vai trò RBAC", "Chương II"],
        ["Bảng 2.2", "Từ điển dữ liệu bảng roles & users", "Chương II"],
        ["Bảng 2.3", "Từ điển dữ liệu bảng brands, car_models & car_variants", "Chương II"],
        ["Bảng 2.4", "Từ điển dữ liệu bảng car_3d_configs & vehicle_inventory", "Chương II"],
        ["Bảng 2.5", "Từ điển dữ liệu bảng leads_opportunities & test_drives", "Chương II"],
        ["Bảng 2.6", "Từ điển dữ liệu bảng quotations, orders & after_sales_care", "Chương II"],
        ["Bảng 2.7", "Từ điển dữ liệu bảng security_events & ip_blacklist", "Chương II"],
        ["Bảng 2.8", "Đặc tả UI Component trang chủ Showroom (index.html)", "Chương II"],
        ["Bảng 2.9", "Đặc tả UI Component trang Đăng nhập & Khôi phục mật khẩu (login.html)", "Chương II"],
        ["Bảng 2.10", "Đặc tả UI Component trang Đăng ký OTP & Google OAuth (register.html / signup.html)", "Chương II"],
        ["Bảng 2.11", "Đặc tả UI Component cổng Quản trị ERP & SOC SIEM (admin.html)", "Chương II"],
        ["Bảng 3.1", "Giải thích nhiệm vụ các package & tệp nguồn Backend Spring Boot", "Chương III"],
        ["Bảng 3.2", "Giải thích nhiệm vụ các tệp giao diện Frontend & Automation Test", "Chương III"],
        ["Bảng 3.3", "Bảng phân tích thông số cấu hình HikariCP, JPA, Security & Gmail SMTP", "Chương III"],
        ["Bảng 4.1", "Kịch bản kiểm thử thủ công – Đăng ký tài khoản & Email OTP / Google OAuth", "Chương IV"],
        ["Bảng 4.2", "Kịch bản kiểm thử thủ công – Đăng nhập đa vai trò & Phân quyền RBAC (403)", "Chương IV"],
        ["Bảng 4.3", "Kịch bản kiểm thử thủ công – Tìm kiếm, Lọc xe Porsche & BMW & Đồng bộ Modal", "Chương IV"],
        ["Bảng 4.4", "Kịch bản kiểm thử thủ công – Đặt lịch xem xe tại đại lý & Báo giá lăn bánh", "Chương IV"],
        ["Bảng 4.5", "Tổng hợp 6 Test Groups trong bộ kiểm thử tự động CarifFullSystemTest", "Chương IV"],
    ]
    add_styled_table(doc, ["Ký hiệu", "Tên bảng biểu", "Vị trí"], tbl_list, col_widths_cm=[2.4, 11.4, 2.2], font_size_pt=11)

    # ---- 7. DANH SÁCH THUẬT NGỮ VÀ TỪ VIẾT TẮT ----
    add_chapter_title(doc, "DANH SÁCH THUẬT NGỮ VÀ TỪ VIẾT TẮT", page_break_before=True)
    add_body_p(
        doc,
        "Bảng dưới đây tổng hợp các thuật ngữ kỹ thuật, chuẩn bảo mật và viết tắt xuyên suốt tài liệu đồ án CAR:IF:"
    )
    glossary_rows = [
        ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng cho phép Frontend giao tiếp với Spring Boot qua HTTP/JSON."],
        ["REST", "Representational State Transfer", "Kiến trúc thiết kế API phi trạng thái sử dụng các phương thức chuẩn GET, POST, PUT, PATCH, DELETE."],
        ["JWT", "JSON Web Token", "Chuỗi token ký bằng HMAC-SHA256 (HS256) chứa danh tính uid, sub, role, exp dùng xác thực Bearer."],
        ["RBAC", "Role-Based Access Control", "Mô hình kiểm soát truy cập theo vai trò (CUSTOMER, SALES_CONSULTANT, INVENTORY_MANAGER, SUPER_ADMIN)."],
        ["BCrypt", "Blowfish Cryptographic Hash", "Thuật toán băm mật khẩu một chiều kèm salt ngẫu nhiên với cost factor 10 (BCryptPasswordEncoder)."],
        ["ORM / JPA", "Object-Relational Mapping / Jakarta Persistence", "Cơ chế ánh xạ đối tượng Java (@Entity) xuống bảng quan hệ MySQL 8.0 thông qua Hibernate."],
        ["OTP", "One-Time Password", "Mã xác thực một lần gồm 6 chữ số ngẫu nhiên (SecureRandom) có hiệu lực 180 giây gửi qua Gmail SMTP."],
        ["GIS / OAuth 2.0", "Google Identity Services", "Nền tảng xác thực danh tính Google phát hành ID Token kiểm tra qua googleapis.com/tokeninfo."],
        ["E.164 (+84)", "Chuẩn số điện thoại quốc tế ITU-T", "Định dạng SĐT Việt Nam chuẩn hóa bởi PhoneUtils (chuyển 0901234567 thành +84901234567)."],
        ["SOC / SIEM", "Security Operations Center / Security Information and Event Management", "Trung tâm giám sát an ninh mạng thu thập sự kiện truy cập, điểm đe dọa (0–100) và xử lý sự cố."],
        ["MITRE ATT&CK", "Adversarial Tactics, Techniques, and Common Knowledge", "Khung phân loại kỹ thuật tấn công (VD: T1110.001 Brute-Force, T1078 Valid Accounts/403)."],
        ["WAF", "Web Application Firewall", "Lớp tường lửa ứng dụng chặn trực tiếp địa chỉ IP nằm trong bảng ip_blacklist tại AuthTokenFilter."],
        ["PBR / GLB", "Physically Based Rendering / GL Transmission Format Binary", "Định dạng mô hình 3D thực tế hiển thị qua <model-viewer> cho phép xoay 360° và đổi màu sơn xe."],
        ["Selenium WebDriver", "Trình điều khiển trình duyệt tự động", "Thư viện Java 4.25.0 điều khiển Chrome/Edge qua Selenium Manager để kiểm thử giao diện End-to-End."],
        ["TestNG", "Test Next Generation", "Framework kiểm thử Java 7.10.2 hỗ trợ @DataProvider, Test Groups, chạy song song đa trình duyệt và HTML Report."],
    ]
    add_styled_table(
        doc,
        ["Thuật ngữ", "Tên tiếng Anh đầy đủ", "Diễn giải trong hệ thống CAR:IF"],
        glossary_rows,
        col_widths_cm=[2.8, 5.2, 8.0],
        font_size_pt=10.5,
    )


def _build_intro(doc: Document):
    add_chapter_title(doc, "PHẦN MỞ ĐẦU", page_break_before=True)

    add_h2(doc, "1. Phân tích hiện trạng nghiệp vụ Showroom siêu xe")
    add_body_p(
        doc,
        "Trong phân khúc phân phối ô tô hạng sang và siêu xe thể thao tại Việt Nam, đặc biệt với hai thương hiệu biểu tượng đến từ Đức "
        "là Porsche và BMW (từ dòng xe đường đua 911 GT3, 911 Dakar, Taycan thuần điện cho tới dòng hiệu năng cao BMW M4 Competition, "
        "BMW XM M Hybrid và BMW X7 Flagship), hành trình ra quyết định của khách hàng VIP đòi hỏi tính chính xác tuyệt đối về thông số kỹ thuật, "
        "trải nghiệm trực quan 3D và sự minh bạch trong dự toán chi phí lăn bánh theo từng địa phương."
    )
    add_body_p(
        doc,
        "Qua khảo sát quy trình vận hành thực tế tại các đại lý ô tô truyền thống, nhóm nhận thấy mô hình hiện tại tồn tại 5 điểm nghẽn lớn:"
    )
    add_bullet_p(
        doc,
        "Thứ nhất – Rời rạc thông tin sản phẩm và sai lệch dữ liệu hiển thị: ",
        "Các website giới thiệu xe tĩnh thường lưu thông tin rời rạc trong HTML dẫn tới tình trạng lệch dữ liệu khi người dùng mở cửa sổ xem nhanh "
        "(ví dụ bấm chọn mẫu xe này nhưng hình ảnh hoặc mức giá niêm yết lại hiển thị mẫu mặc định khác), thiếu liên kết nhất quán với trang chi tiết 360° và dữ liệu kho thực tế."
    )
    add_bullet_p(
        doc,
        "Thứ hai – Quy trình xin báo giá và đặt lịch hẹn xem xe tại đại lý còn thủ công: ",
        "Khách hàng phải gọi hotline hoặc điền biểu mẫu đơn giản không có ngày hẹn, không chọn được chi nhánh đại lý (Đà Nẵng, Hà Nội, TP.HCM), "
        "cũng như không nhận được ngay bảng tạm tính lệ phí trước bạ (12% tại Hà Nội, 10% tại TP.HCM và Đà Nẵng), phí cấp biển số, đăng kiểm và bảo hiểm TNDS qua email cá nhân."
    )
    add_bullet_p(
        doc,
        "Thứ ba – Thiếu chuẩn hóa dữ liệu định danh khách hàng (SĐT +84 & Email OTP): ",
        "Khi người dùng đăng ký nhanh qua Google OAuth hoặc nhập tay không kiểm tra định dạng, hệ thống dễ phát sinh tài khoản ảo, email rác hoặc số điện thoại giả (như 0000000000), "
        "gây cản trở khi tích hợp tổng đài SMS chăm sóc VIP và xác thực đơn hẹn."
    )
    add_bullet_p(
        doc,
        "Thứ tư – Lỗ hổng phân quyền nội bộ và thiếu giám sát an ninh (SOC): ",
        "Nhiều hệ thống quản trị dùng chung một tài khoản Admin cho cả nhân viên tư vấn bán hàng (Sales) và thủ kho (Inventory), không tách biệt quyền truy cập API theo RBAC, "
        "không có cơ chế khóa tự động khi bị dò mật khẩu (Brute-Force) hay nhật ký truy vết truy cập trái phép HTTP 403."
    )
    add_bullet_p(
        doc,
        "Thứ năm – Chi phí kiểm thử hồi quy thủ công cao: ",
        "Mỗi khi cập nhật giao diện hoặc sửa lỗi API, việc kiểm tra bằng tay trên nhiều trình duyệt (Chrome, Edge) qua các màn hình Showroom, Đặt lịch, Đăng ký OTP, "
        "Đăng nhập 4 vai trò và Chặn phân quyền RBAC tốn nhiều nhân lực và dễ bỏ sót lỗi."
    )

    add_h2(doc, "2. Mục đích, mục tiêu hệ thống, tính năng cơ bản, đối tượng sử dụng & công nghệ phát triển")

    add_h3(doc, "2.1. Mục đích thực hiện đề tài")
    add_body_p(
        doc,
        "Đề tài hướng tới xây dựng nền tảng Web Full-Stack toàn diện mang thương hiệu CAR:IF Exclusive Showroom chuyên phân phối chính hãng 13 mẫu xe "
        "Porsche (7 mẫu) và BMW (6 mẫu). Hệ thống không chỉ đóng vai trò cổng trưng bày trực quan chuẩn Luxury Minimalist với Studio cấu hình xe 3D thời gian thực, "
        "mà còn tự động hóa khép kín quy trình Báo giá lăn bánh – Đặt lịch hẹn xem xe tại 3 đại lý (Đà Nẵng, Hà Nội, TP.HCM), đồng bộ tức thì vào hệ thống CRM/ERP quản lý kho số khung VIN, "
        "được bảo vệ bởi lớp phòng thủ Spring Security RBAC + SOC SIEM và kiểm chứng chất lượng bằng bộ kiểm thử tự động Selenium WebDriver + TestNG."
    )

    add_h3(doc, "2.2. Mục tiêu cụ thể cần đạt được")
    add_bullet_p(doc, "Chuẩn hóa danh mục & trải nghiệm 3D: ", "Quản lý chính xác 100% thông số, giá niêm yết và hình ảnh cho 7 mẫu Porsche và 6 mẫu BMW; đồng bộ tuyệt đối dữ liệu giữa thẻ xe bên ngoài, Modal đặt lịch, trang chi tiết 360° và cơ sở dữ liệu MySQL.")
    add_bullet_p(doc, "Tự động hóa luồng Báo giá & Hẹn xem xe tại đại lý: ", "Một yêu cầu từ khách hàng hoặc thành viên thông qua POST /api/appointments sẽ đồng thời lưu lịch hẹn vào bảng test_drives, tạo cơ hội bán hàng vào leads_opportunities, lưu báo giá vào quotations và gửi email HTML bảng kê lăn bánh qua JavaMailSender.")
    add_bullet_p(doc, "An toàn xác thực & chuẩn hóa định danh: ", "Hỗ trợ đăng ký bằng mã OTP 6 chữ số gửi về Gmail (hiệu lực 3 phút), đăng nhập Google Identity Services (OAuth 2.0), băm mật khẩu BCrypt và chuẩn hóa toàn bộ SĐT Việt Nam sang chuẩn E.164 (+84).")
    add_bullet_p(doc, "Phân quyền RBAC & Giám sát SOC SIEM: ", "Tách bạch 4 vai trò (CUSTOMER, SALES_CONSULTANT, INVENTORY_MANAGER, SUPER_ADMIN) tại cả Backend SecurityFilterChain lẫn Frontend Guard; ghi nhận 100% sự kiện Brute-Force, đăng nhập thành công và truy cập trái phép HTTP 403 theo chuẩn MITRE ATT&CK.")
    add_bullet_p(doc, "Kiểm thử tự động Cross-Browser: ", "Xây dựng bộ test Selenium WebDriver 4.25.0 + TestNG 7.10.2 bao phủ 6 nhóm nghiệp vụ chạy song song trên Chrome và Edge, tự động chụp ảnh màn hình lỗi và xuất báo cáo HTML tổng hợp.")

    add_h3(doc, "2.3. Các tính năng cơ bản của hệ thống")
    add_bullet_p(doc, "Phân hệ Public Showroom (index.html, fleet.html, brand_porsche.html, brand_bmw.html, 13 trang detail_*.html, configurator.html): ",
                 "Tìm kiếm nhanh toàn cục theo tên/hãng/công suất, lọc danh mục Porsche (7) và BMW (6), sắp xếp theo giá/mã lực, xoay mô hình 3D .glb 360°, tính toán trả góp và gửi yêu cầu Báo giá & Đặt lịch xem xe tại đại lý.")
    add_bullet_p(doc, "Phân hệ Xác thực & Định danh (login.html, register.html / signup.html): ",
                 "Đăng ký tài khoản kèm kiểm tra độ mạnh mật khẩu, gửi & xác thực OTP 6 chữ số qua Gmail SMTP, quên mật khẩu OTP, đăng nhập tài khoản mẫu RBAC hoặc Google OAuth 2.0 tự động tạo tài khoản CUSTOMER.")
    add_bullet_p(doc, "Phân hệ Back-Office ERP, CRM & SOC SIEM (admin.html): ",
                 "Tổng quan KPI doanh thu/tồn kho, Kanban phễu khách hàng VIP (Pipeline), điều phối lịch hẹn xem xe theo 3 showroom, công cụ tính lăn bánh xuất PDF, Studio 3D cho Sales, quản lý đơn cọc, quản lý nhập kho số khung VIN, phân quyền tài khoản và Trung tâm An ninh SOC SIEM (biểu đồ severity, mở khóa tài khoản, chặn IP WAF).")
    add_bullet_p(doc, "Phân hệ Kiểm thử tự động (automation-test/): ",
                 "Thực thi 6 nhóm test (showroom, booking, register, auth, admin, security) với @DataProvider, chạy song song Chrome/Edge và chụp ảnh minh chứng lỗi.")

    add_h3(doc, "2.4. Đối tượng sử dụng hệ thống")
    add_bullet_p(doc, "Khách vãng lai (Guest): ", "Truy cập công khai để tham khảo 13 mẫu xe Porsche & BMW, dùng bộ lọc/tìm kiếm, cấu hình 3D, xem bảng tính trả góp và gửi yêu cầu nhận báo giá kèm đặt lịch xem xe không cần đăng nhập.")
    add_bullet_p(doc, "Khách hàng VIP (CUSTOMER): ", "Đăng ký bằng Gmail OTP hoặc Google OAuth 2.0, quản lý phiên đăng nhập VIP, cập nhật SĐT chuẩn +84, gửi yêu cầu xem xe tự điền hồ sơ; bị hệ thống chặn tuyệt đối (403 Forbidden) nếu truy cập cổng nội bộ admin.html.")
    add_bullet_p(doc, "Chuyên viên Tư vấn Bán hàng (SALES_CONSULTANT): ", "Truy cập các phân hệ KPI, Pipeline Leads, Lịch hẹn xem xe, Báo giá lăn bánh, Hợp đồng đặt cọc, Khách hàng và Chăm sóc sau bán.")
    add_bullet_p(doc, "Quản lý Kho xe & 3D (INVENTORY_MANAGER): ", "Truy cập các phân hệ KPI, Studio 3D, Kho xe & Bảng giá, Nhập kho số khung VIN và Danh mục thương hiệu/dòng xe.")
    add_bullet_p(doc, "Quản trị viên Tối cao & An ninh (SUPER_ADMIN): ", "Toàn quyền điều hành tất cả 13 phân hệ trên admin.html, thay đổi Role tài khoản, giám sát sự kiện SIEM, mở khóa tài khoản bị brute-force và quản lý danh sách đen WAF IP.")

    add_h3(doc, "2.5. Công nghệ và công cụ phát triển")
    tech_rows = [
        ["Backend Framework", "Java 21 LTS, Spring Boot 3.3.4 (Web, Data JPA, Security, Validation, Mail)", "Xây dựng REST API, nghiệp vụ báo giá, gửi Gmail SMTP và bảo mật RBAC."],
        ["Cơ sở dữ liệu", "MySQL 8.0 Community Edition + mysql-connector-j 8.3.0", "Lưu trữ quan hệ 14 bảng dữ liệu showroom, CRM, kho VIN và log an ninh."],
        ["Bảo mật & Xác thực", "Spring Security 6, HMAC-SHA256 JWT, BCrypt (cost 10), Google OAuth 2.0", "Cấp phát token phiên, mã hóa mật khẩu, xác thực Google ID Token & WAF."],
        ["Frontend Web", "HTML5, Tailwind CSS, Vanilla JavaScript (ES6+), Chart.js, Google <model-viewer> 3.5.0", "Giao diện Luxury Minimalist Light/Dark, song ngữ EN/VI và hiển thị xe 3D .glb."],
        ["Kiểm thử tự động", "Java 21, Selenium WebDriver 4.25.0, TestNG 7.10.2, SLF4J 2.0.16, Maven Surefire 3.5.0", "Kiểm thử E2E Cross-Browser (Chrome & Edge) theo 6 Test Groups & chụp lỗi."],
        ["Công cụ hỗ trợ", "Maven, VS Code / IntelliJ IDEA, Live Server (127.0.0.1:5500), Git, PlantUML", "Quản lý thư viện, chạy server phát triển, mô hình hóa sơ đồ và quản lý mã nguồn."],
    ]
    add_styled_table(doc, ["Thành phần", "Công nghệ / Phiên bản thực tế", "Vai trò trong hệ thống CAR:IF"], tech_rows, col_widths_cm=[3.6, 6.2, 6.2], font_size_pt=10.5)
    add_caption(doc, "Bảng 0.1: Tổng hợp công nghệ và công cụ phát triển hệ thống CAR:IF")

    add_h2(doc, "3. Bảng kế hoạch thực hiện và phân công dự án (16 đầu việc)")
    add_body_p(
        doc,
        "Dự án được triển khai trong thời gian 12 tuần với 16 đầu việc cụ thể phân bổ cho các thành viên nhóm (sử dụng mã thành viên mẫu để hoàn thiện theo danh sách nhóm thực tế):"
    )
    gantt_rows = [
        ["CV01", "Khảo sát yêu cầu Showroom siêu xe Porsche & BMW, chốt phạm vi đề tài", "[TV1, TV2]", "Tuần 1 (5 ngày)", "Hoàn thành", "Đặc tả yêu cầu SRS"],
        ["CV02", "Phân tích nghiệp vụ 4 vai trò RBAC & thiết kế Use Case, Activity, Sequence", "[TV1]", "Tuần 2 (6 ngày)", "Hoàn thành", "Bộ sơ đồ UML PlantUML"],
        ["CV03", "Thiết kế mô hình ERD 14 bảng MySQL 8.0 & kịch bản migration carif_mysql8.sql", "[TV2]", "Tuần 3 (5 ngày)", "Hoàn thành", "Schema DB & ERD"],
        ["CV04", "Khởi tạo dự án Spring Boot 3.3.4 (pom.xml, application.properties, kết nối MySQL)", "[TV1]", "Tuần 3 (3 ngày)", "Hoàn thành", "Khung Backend chạy port 8080"],
        ["CV05", "Xây dựng 14 JPA Entity & Spring Data Repository ánh xạ chuẩn MySQL 8.0", "[TV2]", "Tuần 4 (5 ngày)", "Hoàn thành", "Tầng Entity & Repository"],
        ["CV06", "Phát triển SecurityConfig, HmacTokenService (HS256), AuthTokenFilter & WAF Blacklist", "[TV1]", "Tuần 5 (6 ngày)", "Hoàn thành", "Lớp bảo mật JWT + RBAC"],
        ["CV07", "Phát triển AuthController (Login, Register, Google OAuth 2.0, PhoneUtils +84)", "[TV1, TV2]", "Tuần 6 (6 ngày)", "Hoàn thành", "API /api/auth/** hoàn chỉnh"],
        ["CV08", "Tích hợp JavaMailSender Gmail SMTP & EmailOtpService (OTP 6 số, Reset Password)", "[TV2]", "Tuần 7 (5 ngày)", "Hoàn thành", "Luồng xác thực Gmail OTP"],
        ["CV09", "Xây dựng AppointmentController & AppointmentEmailService (Báo giá lăn bánh + Đặt lịch)", "[TV1]", "Tuần 7–8 (6 ngày)", "Hoàn thành", "API /api/appointments + Email VIP"],
        ["CV10", "Xây dựng giao diện Trang chủ, Brand Porsche/BMW, Fleet & 13 trang chi tiết 360°", "[TV3]", "Tuần 5–7 (10 ngày)", "Hoàn thành", "Public Showroom & Studio 3D"],
        ["CV11", "Sửa triệt để lỗi lệch dữ liệu Modal xe & chuyển đổi form sang Báo giá đại lý", "[TV3, TV1]", "Tuần 8 (4 ngày)", "Hoàn thành", "Modal đồng bộ 100% với thẻ xe"],
        ["CV12", "Xây dựng giao diện Đăng nhập Light Mode, Đăng ký OTP & Google GIS (auth.js)", "[TV3]", "Tuần 8–9 (5 ngày)", "Hoàn thành", "login.html, signup.html, auth.js"],
        ["CV13", "Phát triển Cổng Quản trị admin.html (ERP, CRM Kanban, Kho VIN, SOC SIEM & 403 Guard)", "[TV2, TV3]", "Tuần 9–10 (8 ngày)", "Hoàn thành", "admin.html & 403.html"],
        ["CV14", "Thiết lập module automation-test (pom.xml, Selenium 4.25.0, TestNG 7.10.2, SLF4J)", "[TV4]", "Tuần 10 (3 ngày)", "Hoàn thành", "Cấu hình Maven Automation"],
        ["CV15", "Lập trình CarifFullSystemTest (6 nhóm test, @DataProvider, TakesScreenshot) & testng.xml", "[TV4]", "Tuần 11 (6 ngày)", "Hoàn thành", "Suite Chrome/Edge song song"],
        ["CV16", "Kiểm thử tích hợp toàn hệ thống, tổng hợp báo cáo HTML & hoàn thiện tài liệu Đồ án", "[Cả nhóm]", "Tuần 12 (5 ngày)", "Hoàn thành", "Sản phẩm & Báo cáo chuẩn FPL"],
    ]
    add_styled_table(
        doc,
        ["Mã CV", "Nội dung công việc chi tiết", "Phụ trách", "Thời gian", "Trạng thái", "Kết quả đầu ra"],
        gantt_rows,
        col_widths_cm=[1.5, 5.5, 2.0, 2.3, 2.0, 2.7],
        font_size_pt=10.0,
    )
    add_caption(doc, "Bảng 0.2: Kế hoạch thực hiện & phân công công việc dự án CAR:IF (16 đầu việc)")


def _build_chapter_1(doc: Document):
    add_chapter_title(doc, "CHƯƠNG I: CƠ SỞ LÝ THUYẾT", page_break_before=True)

    add_h2(doc, "1.1. Mô hình kiến trúc Client-Server & Giao thức RESTful HTTP/JSON")
    add_body_p(
        doc,
        "Hệ thống CAR:IF được xây dựng trên nền tảng kiến trúc Client-Server phân tách hoàn toàn (Decoupled Frontend – Backend) "
        "thông qua giao thức HTTP/HTTPS trao đổi dữ liệu định dạng JSON chuẩn RESTful (Representational State Transfer). "
        "Trong mô hình này, tầng Client đóng vai trò trình diễn giao diện người dùng (UI/UX), xử lý tương tác 3D trên trình duyệt "
        "và quản lý trạng thái phiên làm việc cục bộ, trong khi tầng Server chịu trách nhiệm tiếp nhận yêu cầu, kiểm tra quyền truy cập, "
        "thực thi quy tắc nghiệp vụ và lưu trữ dữ liệu bền vững xuống hệ quản trị cơ sở dữ liệu MySQL."
    )
    add_body_p(
        doc,
        "Đặc trưng cốt lõi của kiến trúc RESTful trong CAR:IF là tính phi trạng thái (Stateless): cấu hình SecurityFilterChain thiết lập "
        "SessionCreationPolicy.STATELESS nên máy chủ Spring Boot không duy trì HttpSession trong bộ nhớ RAM. Mọi yêu cầu tới các endpoint bảo vệ "
        "như /api/admin/** hoặc /api/auth/me đều phải đính kèm tiêu đề Authorization: Bearer <JWT>. Cơ chế Cross-Origin Resource Sharing (CORS) "
        "được cấu hình tường minh qua CorsConfigurationSource cho phép nguồn Frontend (như http://127.0.0.1:5500 hoặc http://localhost:*) "
        "gọi API sang cổng 8080 với đầy đủ phương thức GET, POST, PUT, PATCH, DELETE và OPTIONS."
    )

    add_h2(doc, "1.2. Ngôn ngữ Java 21 LTS & Hệ sinh thái Spring Boot 3.3.4")
    add_body_p(
        doc,
        "Phiên bản ngôn ngữ lập trình chính thức được khai báo trong tệp cấu hình Maven backend/pom.xml của dự án là Java 21 LTS "
        "(thẻ <java.version>21</java.version> và <maven.compiler.release>21</maven.compiler.release>), chạy trên nền tảng Spring Boot 3.3.4 "
        "(spring-boot-starter-parent). Việc áp dụng Java 21 LTS mang lại hiệu năng tối ưu của JVM hiện đại cùng nhiều cú pháp tinh gọn giúp giảm boilerplate code:"
    )
    add_bullet_p(doc, "Java Records: ", "Dùng để định nghĩa các đối tượng truyền dữ liệu bất biến gọn nhẹ như ShowroomInfo, RollingBreakdown và EmailDispatchResult trong AppointmentEmailService.")
    add_bullet_p(doc, "Text Blocks (chuỗi đa dòng \"\"\"...\"\"\"): ", "Dùng để thiết kế các mẫu email HTML sang trọng (Email OTP 6 chữ số và Email xác nhận lịch hẹn + bảng tạm tính lăn bánh) trực tiếp trong EmailOtpService và AppointmentEmailService với mã nguồn dễ đọc.")
    add_bullet_p(doc, "Pattern Matching for instanceof: ", "Áp dụng trong AuthController, AppointmentController và CustomAccessDeniedHandler (ví dụ auth.getPrincipal() instanceof UserEntity user) giúp trích xuất thực thể người dùng an toàn kiểu.")
    add_body_p(
        doc,
        "Hệ sinh thái Spring Boot 3.3.4 kết hợp các starter chuẩn công nghiệp gồm spring-boot-starter-web (nhúng Tomcat & Jackson JSON), "
        "spring-boot-starter-data-jpa (Hibernate ORM giao tiếp MySQL), spring-boot-starter-security (bộ lọc bảo mật & BCrypt), "
        "spring-boot-starter-validation (kiểm tra tính hợp lệ dữ liệu) và spring-boot-starter-mail (JavaMailSender kết nối Gmail SMTP TLS cổng 587)."
    )

    add_h2(doc, "1.3. Kiến trúc phân tầng Layered MVC (Controller – Service – Repository – Entity)")
    add_body_p(
        doc,
        "Mã nguồn Backend tại gói com.carif tuân thủ chặt chẽ kiến trúc phân tầng Layered Architecture nhằm đảm bảo nguyên lý Đơn trách nhiệm "
        "(Single Responsibility Principle), tách biệt luồng điều phối HTTP với logic nghiệp vụ và truy vấn dữ liệu:"
    )
    add_bullet_p(doc, "Tầng Controller (com.carif.controller): ", "Tiếp nhận HTTP Request, trích xuất tham số JSON/Header và trả về ResponseEntity kèm mã HTTP chuẩn (200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 409 Conflict, 423 Locked). Tiêu biểu có AuthController (/api/auth/**) và AppointmentController (/api/appointments).")
    add_bullet_p(doc, "Tầng Service & Utility (com.carif.service, com.carif.util): ", "Xử lý các quy tắc nghiệp vụ phức tạp như tính thuế trước bạ và phí lăn bánh (AppointmentEmailService), sinh/xác thực mã OTP 6 chữ số kèm TTL 3 phút trong ConcurrentHashMap (EmailOtpService), ghi nhận nhật ký SOC & chấm điểm đe dọa (SocTelemetryService) và chuẩn hóa số điện thoại Việt Nam sang +84 (PhoneUtils).")
    add_bullet_p(doc, "Tầng Repository (com.carif.repository): ", "Kế thừa JpaRepository của Spring Data JPA, cung cấp sẵn các thao tác CRUD cùng các truy vấn dẫn xuất tên phương thức (như findByEmailIgnoreCase, findBySlug, findByActiveTrueOrderByIdAsc, existsByIpAddressAndActiveTrue).")
    add_bullet_p(doc, "Tầng Entity (com.carif.entity): ", "Ánh xạ 1-1 với 14 bảng trong cơ sở dữ liệu MySQL car_showroom thông qua các annotation @Entity, @Table, @Column, @ManyToOne và @JoinColumn.")

    add_h2(doc, "1.4. Cơ sở dữ liệu MySQL 8.0 & Cơ chế Soft Delete (delete_flag / is_active)")
    add_body_p(
        doc,
        "Hệ thống sử dụng hệ quản trị cơ sở dữ liệu quan hệ MySQL 8.0 Community Edition (lược đồ car_showroom, trình điều khiển mysql-connector-j 8.3.0 "
        "với tham số allowPublicKeyRetrieval=true và serverTimezone=Asia/Ho_Chi_Minh). Dữ liệu tài chính được khai báo bằng kiểu DECIMAL(15,2) ánh xạ sang BigDecimal "
        "trong Java để đảm bảo độ chính xác tuyệt đối tới từng đồng VNĐ, còn dữ liệu metadata sự kiện an ninh dùng kiểu JSON gốc của MySQL 8.0."
    )
    add_body_p(
        doc,
        "Về nguyên lý thiết kế cơ sở dữ liệu doanh nghiệp, cơ chế xóa mềm (Soft Delete) thường sử dụng một cột cờ trạng thái (kinh điển là delete_flag hoặc is_active / status) "
        "thay cho lệnh DELETE vật lý nhằm bảo toàn toàn vẹn khóa ngoại cho lịch sử đơn hàng, báo giá và nhật ký kiểm toán SOC. Trong mã nguồn thực tế của CAR:IF, "
        "thay vì đặt tên cột delete_flag, hệ thống triển khai cơ chế Soft Delete / vô hiệu hóa logic thông qua các thuộc tính đặc thù trên từng Entity: "
        "cột is_active (boolean active = true) trên bảng users, car_models và ip_blacklist; cột is_locked trên users phục vụ khóa tự động khi Brute-Force; "
        "và cột status trên brands ('ACTIVE'), vehicle_inventory ('AVAILABLE'/'LOCKED'/'RESERVED'/'DELIVERED'), test_drives, orders và security_events. "
        "Bên cạnh đó, tệp database/carif_mysql8.sql đã thực thi migration ALTER TABLE users MODIFY COLUMN phone VARCHAR(20) NULL để hỗ trợ khách hàng đăng ký qua Google OAuth không bị ép lưu số giả 0000000000."
    )

    add_h2(doc, "1.5. Bảo mật xác thực JWT (HMAC-SHA256), BCrypt & Phân quyền RBAC")
    add_body_p(
        doc,
        "Kiến trúc bảo mật nhiều lớp của CAR:IF kết hợp xác thực mạnh, mã hóa mật khẩu một chiều và kiểm soát truy cập theo vai trò (RBAC):"
    )
    add_bullet_p(doc, "Cơ chế JWT ký HMAC-SHA256 (HmacTokenService): ", "Token gồm 3 phần Header.Payload.Signature mã hóa Base64URL không padding. Header cố định {\"alg\":\"HS256\",\"typ\":\"JWT\"}; Payload chứa uid, sub (email), role, name và exp (mặc định 86.400.000 ms = 24 giờ). Khi xác thực ngược trong AuthTokenFilter, hệ thống băm lại chuỗi Header.Payload bằng khóa bí mật carif.security.token-secret rồi so sánh bằng MessageDigest.isEqual nhằm chống tấn công đo thời gian (Timing Attack).")
    add_bullet_p(doc, "Mã hóa mật khẩu BCrypt: ", "Cấu hình Bean BCryptPasswordEncoder(10) trong SecurityConfig tự động sinh chuỗi muối (salt) ngẫu nhiên cho từng mật khẩu khi đăng ký hoặc đặt lại qua OTP; các trường passwordHash được gắn @JsonIgnore trong UserEntity để không bao giờ rò rỉ ra JSON trả về.")
    add_bullet_p(doc, "Kiểm soát phân quyền RBAC & Phòng thủ chủ động: ", "Bộ lọc AuthTokenFilter chặn trước các IP nằm trong ip_blacklist (trả HTTP 403 WAF_IP_BLOCKED), sau đó nạp SimpleGrantedAuthority(\"ROLE_\" + roleCode) vào SecurityContextHolder. SecurityConfig phân tuyến rõ ràng các nhóm endpoint cho SUPER_ADMIN, SALES_CONSULTANT, INVENTORY_MANAGER và permitAll() cho /api/auth/**, /api/public/**, /api/appointments/**. Mọi hành vi sai mật khẩu vượt ngưỡng 5 lần sẽ tự động khóa tài khoản (HTTP 423) và tự động đưa IP tấn công vào WAF blacklist.")

    add_h2(doc, "1.6. Kiểm thử tự động Selenium WebDriver 4.25.0 & TestNG 7.10.2")
    add_body_p(
        doc,
        "Để đảm bảo chất lượng đồng nhất trên đa trình duyệt cho các luồng nghiệp vụ quan trọng, dự án xây dựng module kiểm thử độc lập automation-test/ "
        "dựa trên Selenium Java 4.25.0 và TestNG 7.10.2. Selenium Manager tích hợp sẵn trong Selenium 4 tự động tải và khớp phiên bản ChromeDriver/EdgeDriver, "
        "kết hợp cơ chế chờ tường minh WebDriverWait (ExpectedConditions) giúp loại bỏ hoàn toàn độ trễ bất ổn định từ Thread.sleep."
    )
    add_body_p(
        doc,
        "Về mặt tổ chức kịch bản với TestNG, bộ test áp dụng đồng bộ 4 kỹ thuật cốt lõi: (1) Định vị phần tử chuẩn xác qua ID, CSS Selector và XPath trục quan hệ; "
        "(2) Kiểm thử hướng dữ liệu Data-Driven Testing bằng @DataProvider cho các ca biên đăng ký OTP và đăng nhập đa vai trò; "
        "(3) Phân nhóm @Test(groups = ...) theo 6 mảng nghiệp vụ (showroom, booking, register, auth, admin, security) kết hợp @Parameters(\"browser\") và ThreadLocal<WebDriver> để chạy song song đồng thời Chrome & Edge (parallel=\"tests\" thread-count=\"2\"); "
        "(4) Tự động chụp ảnh màn hình lỗi bằng TakesScreenshot tại @AfterMethod khi trạng thái ITestResult.FAILURE và xuất báo cáo TestNG HTML Report tổng hợp."
    )


def _build_chapter_2(doc: Document):
    add_chapter_title(doc, "CHƯƠNG II: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG", page_break_before=True)

    # ---- 2.1 PHÂN TÍCH NGHIỆP VỤ CHI TIẾT CÁC VAI TRÒ ----
    add_h2(doc, "2.1. Phân tích nghiệp vụ chi tiết các vai trò (RBAC)")
    add_body_p(
        doc,
        "Hệ thống CAR:IF phục vụ 4 nhóm vai trò chính trên môi trường vận hành thực tế (cùng vai trò Khách vãng lai chưa đăng nhập), "
        "được kiểm soát chặt chẽ từ tầng giao diện cho tới tầng Spring Security API:"
    )
    add_bullet_p(
        doc,
        "Vai trò 1 – Khách vãng lai (Guest): ",
        "Có thể truy cập toàn bộ các trang công khai (index.html, fleet.html, brand_porsche.html, brand_bmw.html, 13 trang detail_*.html, configurator.html), "
        "tìm kiếm/lọc xe theo hãng Porsche/BMW hoặc công suất, trải nghiệm mô hình 3D, tính trả góp và gửi yêu cầu Báo giá & Đặt lịch xem xe tại đại lý qua API mở POST /api/appointments "
        "mà không bắt buộc phải tạo tài khoản trước. Nếu truy cập trực tiếp admin.html hoặc /api/admin/** sẽ bị chặn và chuyển hướng sang 403.html."
    )
    add_bullet_p(
        doc,
        "Vai trò 2 – Khách hàng VIP (CUSTOMER – role_id = 1): ",
        "Có tài khoản trong bảng users (đăng ký qua Gmail OTP 6 chữ số hoặc đăng nhập tự động lần đầu qua Google Identity Services). "
        "Sau khi đăng nhập tại login.html, hệ thống chuyển hướng về index.html, hiển thị menu hồ sơ cá nhân VIP. Khi mở form đặt lịch xem xe, "
        "Họ tên và Email được tự động điền; nếu là tài khoản Google chưa có SĐT (phone = NULL), giao diện hiện cảnh báo bắt buộc nhập SĐT Việt Nam thật "
        "và hệ thống tự động cập nhật chuẩn +84 vào users khi gửi lịch hẹn. Tuyệt đối bị chặn HTTP 403 nếu cố truy cập cổng Back-Office admin.html."
    )
    add_bullet_p(
        doc,
        "Vai trò 3 – Chuyên viên Tư vấn Bán hàng (SALES_CONSULTANT) & Quản lý Kho VIN (INVENTORY_MANAGER): ",
        "Là hai vai trò nhân sự nghiệp vụ truy cập cổng admin.html nhưng bị phân vùng quyền hạn rạch ròi theo đường dẫn API. "
        "SALES_CONSULTANT được phép truy cập /api/admin/leads/**, /api/admin/test-drives/**, /api/admin/quotations/**, /api/admin/orders/**, "
        "/api/admin/customers/**, /api/admin/after-sales/** để chăm sóc khách hàng từ lúc nhận lịch hẹn xem xe, lập bảng báo giá PDF cho đến chốt cọc và chăm sóc sau bán. "
        "Trong khi đó, INVENTORY_MANAGER chỉ được phép truy cập /api/admin/inventory/** và tạo thương hiệu (/api/admin/brands/**) cùng cấu hình 3D, "
        "cả hai đều xem được /api/admin/overview, /api/admin/models, /api/admin/brands nhưng bị chặn 403 với các phân hệ SOC/Users hoặc phân hệ trái tuyến."
    )
    add_bullet_p(
        doc,
        "Vai trò 4 – Quản trị viên Tối cao & An ninh (SUPER_ADMIN – admin.soc@carif.vn): ",
        "Có toàn quyền trên toàn bộ 13 tab của admin.html và toàn bộ endpoint /api/admin/**, bao gồm các phân hệ độc quyền /api/admin/users/** (phân quyền đổi Role 4 cấp) "
        "và /api/admin/soc/** (giám sát sự kiện SIEM từ security_events, giả lập Brute-Force, mở khóa tài khoản bị khóa và quản lý chặn/gỡ chặn IP trên tường lửa WAF ip_blacklist)."
    )

    rbac_rows = [
        ["Trang chủ, Fleet, 13 Detail 3D & Configurator", "✓", "✓", "✓", "✓", "✓"],
        ["Gửi Báo giá & Hẹn xem xe (POST /api/appointments)", "✓", "✓", "✓", "✓", "✓"],
        ["Đăng ký Gmail OTP / Google OAuth 2.0 / Quên MK OTP", "✓", "✓", "✓", "✓", "✓"],
        ["Cổng admin.html — Tổng quan KPI, Models & Brands", "✗ (403)", "✗ (403)", "✓", "✓", "✓"],
        ["CRM Pipeline, Lịch xem xe, Báo giá, Đơn hàng, Khách hàng", "✗ (403)", "✗ (403)", "✓", "✗ (403)", "✓"],
        ["Quản trị Kho số VIN (/api/admin/inventory/**) & 3D Studio", "✗ (403)", "✗ (403)", "✗ (403)", "✓", "✓"],
        ["Quản lý Phân quyền Tài khoản (/api/admin/users/**)", "✗ (403)", "✗ (403)", "✗ (403)", "✗ (403)", "✓"],
        ["Trung tâm Giám sát An ninh SOC SIEM & WAF (/api/admin/soc/**)", "✗ (403)", "✗ (403)", "✗ (403)", "✗ (403)", "✓"],
    ]
    add_styled_table(
        doc,
        ["Chức năng / Tài nguyên hệ thống", "Guest", "CUSTOMER", "SALES", "INVENTORY", "SUPER_ADMIN"],
        rbac_rows,
        col_widths_cm=[6.5, 1.8, 2.0, 1.8, 2.0, 1.9],
        font_size_pt=10.0,
    )
    add_caption(doc, "Bảng 2.1: Ma trận phân quyền truy cập tài nguyên theo 4 vai trò RBAC thực tế")

    # ---- 2.2 MÃ NGUỒN PLANTUML & MERMAID SITEMAP ----
    add_h2(doc, "2.2. Thiết kế mô hình hóa hệ thống (PlantUML & Mermaid Sitemap)")
    add_body_p(
        doc,
        "Dưới đây là toàn bộ mã nguồn đặc tả trực quan bằng PlantUML (cho các sơ đồ Use Case, Activity Diagram, Sequence Diagram, Class Diagram) "
        "và Mermaid (cho Sitemap hệ thống & ERD), bám sát 100% tên lớp, phương thức, API endpoint và thực thể dữ liệu trong mã nguồn thực tế."
    )

    # 2.2.1 Use Case Tổng quát
    add_h3(doc, "2.2.1. Sơ đồ Use Case tổng quát và 5 phân hệ chi tiết (PlantUML)")
    uc_general = """@startuml
left to right direction
skinparam packageStyle rectangle
actor "Guest\\n(Khách vãng lai)" as Guest
actor "Customer\\n(Khách VIP)" as Customer
actor "Sales Consultant\\n(Tư vấn bán hàng)" as Sales
actor "Inventory Manager\\n(Quản lý kho VIN)" as InvMgr
actor "Super Admin & SOC\\n(Quản trị tối cao)" as Admin

Guest <|-- Customer

rectangle "HỆ THỐNG CAR:IF EXCLUSIVE PORSCHE & BMW SHOWROOM" {
  usecase "UC01: Xem 13 mẫu xe Porsche & BMW,\\nTìm kiếm & Lọc danh mục" as UC01
  usecase "UC02: Tương tác Configurator 3D (.glb)\\n& Tính toán trả góp" as UC02
  usecase "UC03: Nhận Báo giá lăn bánh &\\nĐặt lịch xem xe tại đại lý" as UC03
  usecase "UC04: Đăng ký Gmail OTP 6 số /\\nĐăng nhập JWT & Google OAuth 2.0" as UC04
  usecase "UC05: Quản lý CRM Leads, Lịch hẹn,\\nBáo giá & Đơn cọc" as UC05
  usecase "UC06: Quản lý Kho số khung VIN\\n& Danh mục thương hiệu" as UC06
  usecase "UC07: Quản trị RBAC Users &\\nGiám sát SOC SIEM / WAF Blacklist" as UC07
}

Guest --> UC01
Guest --> UC02
Guest --> UC03
Customer --> UC04
Sales --> UC04
Sales --> UC05
InvMgr --> UC04
InvMgr --> UC06
Admin --> UC04
Admin --> UC05
Admin --> UC06
Admin --> UC07
@enduml"""
    add_code_block(doc, "Hình 2.1 – Mã nguồn PlantUML: Sơ đồ Use Case tổng quát hệ thống CAR:IF", uc_general)

    uc_auth = """@startuml
left to right direction
actor "Guest / Customer" as User
actor "Google Identity Services" as Google
actor "Gmail SMTP Server" as Gmail

rectangle "PHÂN HỆ 1: XÁC THỰC, ĐĂNG KÝ OTP & GOOGLE OAUTH" {
  usecase "Gửi mã OTP 6 chữ số (3 phút)\\n/api/auth/send-email-otp" as UC_SendOtp
  usecase "Xác thực OTP & Đăng ký tài khoản\\n/api/auth/register" as UC_Reg
  usecase "Đăng nhập Email + BCrypt\\n/api/auth/login" as UC_Login
  usecase "Đăng nhập Google OAuth 2.0\\n/api/auth/google" as UC_Google
  usecase "Khôi phục mật khẩu qua Gmail OTP\\n/api/auth/reset-password" as UC_Reset
  usecase "Cập nhật SĐT chuẩn E.164 (+84)\\n/api/auth/me/phone" as UC_Phone
}

User --> UC_SendOtp
UC_SendOtp --> Gmail : Gửi HTML Email OTP
User --> UC_Reg
UC_Reg ..> UC_SendOtp : <<include>>
User --> UC_Login
User --> UC_Google
UC_Google --> Google : Xác minh idToken
User --> UC_Reset
UC_Reset ..> UC_SendOtp : <<include>>
User --> UC_Phone
@enduml"""
    add_code_block(doc, "Hình 2.2 – Mã nguồn PlantUML: Use Case phân hệ Xác thực, Đăng ký OTP & Google OAuth", uc_auth)

    uc_catalog = """@startuml
left to right direction
actor "Guest / Customer" as User

rectangle "PHÂN HỆ 2: TRƯNG BÀY 13 SIÊU XE PORSCHE & BMW + 3D STUDIO" {
  usecase "Xem trang chủ & Khám phá\\nPorsche (7 xe) / BMW (6 xe)" as UC_Home
  usecase "Tìm kiếm toàn cục (#globalSearchModal)\\n& Lọc bộ sưu tập (fleet.html)" as UC_Search
  usecase "Xem chi tiết thông số 13 mẫu xe\\n(detail_porsche_*.html / detail_bmw_*.html)" as UC_Detail
  usecase "Xoay mô hình 3D .glb 360°\\n& Phối màu sơn/mâm/nội thất" as UC_3D
  usecase "Dự toán gói vay trả góp 85%\\n(#loanCalcModal)" as UC_Loan
}

User --> UC_Home
User --> UC_Search
User --> UC_Detail
User --> UC_3D
User --> UC_Loan
@enduml"""
    add_code_block(doc, "Hình 2.3 – Mã nguồn PlantUML: Use Case phân hệ Trưng bày 13 siêu xe & Studio 3D", uc_catalog)

    uc_booking = """@startuml
left to right direction
actor "Guest / Customer" as Client
actor "Gmail SMTP Server" as Gmail

rectangle "PHÂN HỆ 3: NHẬN BÁO GIÁ & ĐẶT LỊCH XEM XE TẠI ĐẠI LÝ" {
  usecase "Chọn mẫu xe (khóa readonly)\\ntrong Modal đồng bộ dữ liệu" as UC_Pick
  usecase "Điền Họ tên, Email, Ngày hẹn,\\nSĐT (+84) & Chọn 1 trong 3 Showroom" as UC_Fill
  usecase "Chuẩn hóa SĐT & Đồng bộ SĐT thiếu\\ncho tài khoản Google OAuth" as UC_NormPhone
  usecase "Tính tạm tính chi phí lăn bánh\\n(Trước bạ 12%/10%, biển số, TNDS)" as UC_Calc
  usecase "Lưu MySQL (test_drives, leads, quotations)\\n& Gửi Email báo giá HTML VIP" as UC_SaveSend
}

Client --> UC_Pick
Client --> UC_Fill
UC_Fill ..> UC_SaveSend : <<include>>
UC_SaveSend ..> UC_NormPhone : <<include>>
UC_SaveSend ..> UC_Calc : <<include>>
UC_SaveSend --> Gmail : AppointmentEmailService
@enduml"""
    add_code_block(doc, "Hình 2.4 – Mã nguồn PlantUML: Use Case phân hệ Nhận Báo giá & Đặt lịch xem xe", uc_booking)

    uc_erp = """@startuml
left to right direction
actor "Sales Consultant" as Sales
actor "Inventory Manager" as InvMgr
actor "Super Admin" as Admin

Sales <|-- Admin
InvMgr <|-- Admin

rectangle "PHÂN HỆ 4: QUẢN TRỊ ERP & CRM (admin.html)" {
  usecase "Xem Dashboard KPI & Biểu đồ doanh thu" as UC_Dash
  usecase "Quản lý Phễu Leads (Kanban 5 giai đoạn)" as UC_Lead
  usecase "Điều phối Lịch hẹn xem xe theo 3 Showroom" as UC_TD
  usecase "Tính báo giá lăn bánh & Xuất PDF" as UC_Quote
  usecase "Quản lý Đơn đặt cọc & Giao xe (orders)" as UC_Order
  usecase "Quản lý Khách hàng & Chăm sóc sau bán" as UC_Care
  usecase "Nhập kho xe VIN & Cấu hình 3D Studio" as UC_Inv
  usecase "Quản lý Danh mục Thương hiệu (brands)" as UC_Brand
}

Sales --> UC_Dash
Sales --> UC_Lead
Sales --> UC_TD
Sales --> UC_Quote
Sales --> UC_Order
Sales --> UC_Care
InvMgr --> UC_Dash
InvMgr --> UC_Inv
InvMgr --> UC_Brand
@enduml"""
    add_code_block(doc, "Hình 2.5 – Mã nguồn PlantUML: Use Case phân hệ Quản trị ERP & CRM", uc_erp)

    uc_soc = """@startuml
left to right direction
actor "Super Admin & SOC Root" as Admin
actor "Attacker / Unauthorized User" as Threat

rectangle "PHÂN HỆ 5: TRUNG TÂM GIÁM SÁT AN NINH SOC SIEM & WAF" {
  usecase "Theo dõi nhật ký SIEM (security_events)\\n& Biểu đồ Threat Score / MITRE ATT&CK" as UC_Siem
  usecase "Chặn tự động Brute-Force (>5 lần sai)\\n& Ghi nhận HTTP 403 Forbidden" as UC_Defense
  usecase "Mở khóa tài khoản bị khóa (/soc/unlock)" as UC_Unlock
  usecase "Chặn / Gỡ chặn IP trên tường lửa WAF\\n(ip_blacklist)" as UC_Waf
  usecase "Cập nhật phân quyền Role 4 cấp (/admin/users)" as UC_Role
}

Admin --> UC_Siem
Admin --> UC_Unlock
Admin --> UC_Waf
Admin --> UC_Role
Threat ..> UC_Defense : Kích hoạt cơ chế phòng thủ
@enduml"""
    add_code_block(doc, "Hình 2.6 – Mã nguồn PlantUML: Use Case phân hệ Trung tâm Giám sát An ninh SOC SIEM", uc_soc)

    # 2.2.2 Activity Diagram
    add_h3(doc, "2.2.2. Sơ đồ hoạt động – Activity Diagram (PlantUML)")
    act_booking = """@startuml
title Activity Diagram: Quy trình Nhận Báo Giá & Đặt Lịch Xem Xe Tại Đại Lý
|Khách hàng (Frontend)|
start
:Chọn mẫu xe Porsche/BMW trên Showroom;
:Bấm nút "Báo Giá & Xem Xe";
:Mở Modal đồng bộ tên, ảnh, giá niêm yết\\nvà khóa readonly ô "Mẫu Xe Đã Chọn";
if (Đã đăng nhập?) then (Có)
  :Tự động điền Họ tên & Email;
  if (User Google chưa có SĐT?) then (Thiếu SĐT)
    :Hiển thị khung nhắc nhập SĐT thật (+84);
  endif
endif
:Nhập Họ tên, SĐT, Email, Ngày xem xe\\nvà chọn 1 trong 3 Showroom đại lý;
:Bấm "Gửi Yêu Cầu Báo Giá & Đặt Lịch Hẹn";
:CarifAuth.normalizeVietnamPhone() kiểm tra SĐT;
if (Định dạng Frontend hợp lệ?) then (Sai)
  :Hiển thị thông báo lỗi trên Modal;
  stop
else (Đúng)
  :Gửi POST /api/appointments;
endif

|Backend Spring Boot (AppointmentController)|
:Validate Họ tên, Email & PhoneUtils.normalizeVietnamPhone();
if (Hợp lệ?) then (Không)
  :Trả HTTP 400 Bad Request;
  stop
else (Hợp lệ)
  :Ánh xạ CarModelEntity & CarVariantEntity mặc định;
  if (User đăng nhập thiếu SĐT?) then (Đúng)
    :Cập nhật users.phone = normalizedPhone (+84);
  endif
  :resolveShowroom() -> Hà Nội (12%, 20tr) /\\nTP.HCM (10%, 20tr) / Đà Nẵng (10%, 1tr);
  :calculateRollingBreakdown() tính giá lăn bánh;
  :Lưu bảng test_drives (mã LH-xxxxxx, status=PENDING);
  :Lưu bảng leads_opportunities (stage=NEW);
  :Lưu bảng quotations (mã BG-2026-xxxxxx, hiệu lực 15 ngày);
  :Gửi Email HTML xác nhận qua JavaMailSender;
  :Ghi log DEALER_APPOINTMENT_CREATED vào security_events;
  :Trả HTTP 201 Created + bookingCode + rollingSummary;
endif

|Khách hàng (Frontend)|
:Đóng Modal & Hiển thị Toast xác nhận thành công;
stop
@enduml"""
    add_code_block(doc, "Hình 2.7 – Mã nguồn PlantUML: Activity Diagram luồng Báo giá lăn bánh & Hẹn xem xe", act_booking)

    # 2.2.3 Sequence Diagrams
    add_h3(doc, "2.2.3. Sơ đồ tuần tự – Sequence Diagrams (PlantUML)")
    seq_auth = """@startuml
title Sequence Diagram 1: Xác thực Đăng nhập, Brute-Force Lockout & Google OAuth 2.0
actor "Người dùng" as U
participant "login.html / auth.js" as FE
participant "AuthController" as AC
participant "Google TokenInfo API" as GoogleAPI
participant "UserRepository" as UR
participant "HmacTokenService" as JWT
participant "SocTelemetryService" as SOC
database "MySQL 8.0" as DB

== Luồng A: Đăng nhập Email & Mật khẩu ==
U -> FE : Nhập email, password & bấm Log In
FE -> AC : POST /api/auth/login {email, password}
AC -> UR : findByEmailIgnoreCase(email)
UR -> DB : SELECT * FROM users WHERE LOWER(email)=?
DB --> UR : UserEntity / null
alt User bị khóa (isLocked == true)
  AC --> FE : 423 Locked {ACCOUNT_LOCKED}
else Sai mật khẩu (!BCrypt.matches)
  AC -> AC : failedLoginAttempts++ (>= 5 -> locked=true)
  AC -> UR : save(user)
  AC -> SOC : logEvent(BRUTE_FORCE / ACCOUNT_LOCKED, T1110.001)
  opt Tự động khóa sau 5 lần sai
    AC -> SOC : autoBlacklistIp(ip, "SOC Auto-Ban")
  end
  AC --> FE : 401 Unauthorized / 423 Locked
else Hợp lệ
  AC -> UR : Reset failedLoginAttempts=0, update lastLoginAt/IP
  AC -> JWT : issueToken(uid, email, role, fullName)
  JWT --> AC : Signed HS256 Token
  AC -> SOC : logEvent(AUTH_SUCCESS, T1078.003)
  AC --> FE : 200 OK {token, user}
  FE -> FE : Lưu localStorage & chuyển hướng theo Role
end

== Luồng B: Đăng nhập / Tự động đăng ký Google OAuth 2.0 ==
U -> FE : Bấm nút Google Sign-In (GIS)
FE -> AC : POST /api/auth/google {idToken}
AC -> GoogleAPI : GET /tokeninfo?id_token=...
GoogleAPI --> AC : {aud, email, name, email_verified}
AC -> AC : Kiểm tra aud == GOOGLE_CLIENT_ID
AC -> UR : findByEmailIgnoreCase(email)
alt Tài khoản chưa tồn tại
  AC -> UR : Tạo UserEntity mới (role=CUSTOMER, phone=NULL, passwordHash="GOOGLE_OAUTH2")
  UR -> DB : INSERT INTO users (...)
  AC -> SOC : logEvent(GOOGLE_OAUTH_REGISTER, T1078.004)
else Đã tồn tại
  AC -> UR : Kiểm tra isLocked & cập nhật lastLoginAt/IP
  AC -> SOC : logEvent(AUTH_SUCCESS, T1078.004)
end
AC -> JWT : issueToken(...)
AC --> FE : 200 OK {token, user}
@enduml"""
    add_code_block(doc, "Hình 2.8 – Mã nguồn PlantUML: Sequence Diagram Xác thực Đăng nhập & Google OAuth 2.0", seq_auth)

    seq_booking = """@startuml
title Sequence Diagram 2: Đặt lịch xem xe tại đại lý & Gửi Email Báo giá lăn bánh
actor "Khách hàng" as C
participant "index.html / app.js" as UI
participant "auth.js (CarifAuth)" as AuthJS
participant "AppointmentController" as Ctrl
participant "PhoneUtils" as Phone
participant "Repositories\\n(TestDrive/Lead/Quote)" as Repo
participant "AppointmentEmailService" as MailSvc
participant "Gmail SMTP" as SMTP
database "MySQL 8.0" as DB

C -> UI : Bấm "Báo Giá & Xem Xe", điền form & Submit
UI -> AuthJS : submitDealerAppointment(payload)
AuthJS -> AuthJS : normalizeVietnamPhone() -> "+84..."
AuthJS -> Ctrl : POST /api/appointments (+ Bearer JWT nếu đã login)
Ctrl -> Phone : normalizeVietnamPhone(rawPhone)
Phone --> Ctrl : normalizedPhone (+84...)
Ctrl -> Ctrl : resolveCarModel(slug, carName)
opt User Google OAuth chưa có phone
  Ctrl -> Repo : Cập nhật users.phone = normalizedPhone
  Repo -> DB : UPDATE users SET phone=?
end
Ctrl -> MailSvc : resolveShowroom(showroom) & calculateRollingBreakdown(basePrice)
MailSvc --> Ctrl : RollingBreakdown (Giá xe, Trước bạ, Biển số, Đăng kiểm, TNDS, Tổng)
Ctrl -> Repo : Lưu TestDriveEntity (LH-xxx), LeadOpportunityEntity, QuotationEntity (BG-xxx)
Repo -> DB : INSERT INTO test_drives, leads_opportunities, quotations
Ctrl -> MailSvc : sendDealerQuoteConfirmationEmail(...)
MailSvc -> SMTP : Gửi MimeMessage HTML (UTF-8) qua cổng 587 TLS
SMTP --> MailSvc : EmailDispatchResult
Ctrl --> AuthJS : 201 Created {bookingCode, quoteCode, rollingSummary, emailSent}
AuthJS --> UI : Đóng Modal & hiển thị Toast xác nhận
@enduml"""
    add_code_block(doc, "Hình 2.9 – Mã nguồn PlantUML: Sequence Diagram Đặt lịch xem xe & Gửi Email Báo giá", seq_booking)

    # 2.2.4 Class Diagram
    add_h3(doc, "2.2.4. Biểu đồ lớp Backend Spring Boot – Class Diagram (PlantUML)")
    cls_diagram = """@startuml
skinparam classAttributeIconSize 0
left to right direction

package "com.carif.controller" {
  class AuthController {
    - userRepo: UserRepository
    - roleRepo: RoleRepository
    - passwordEncoder: PasswordEncoder
    - tokenService: HmacTokenService
    - socService: SocTelemetryService
    - emailOtpService: EmailOtpService
    + login(req, request): ResponseEntity
    + googleLogin(req, request): ResponseEntity
    + sendEmailOtp(req, request): ResponseEntity
    + verifyEmailOtp(req): ResponseEntity
    + resetPasswordWithOtp(req, request): ResponseEntity
    + register(req, request): ResponseEntity
    + me(auth): ResponseEntity
    + updateMyPhone(body, auth): ResponseEntity
    + report403(body, auth, request): ResponseEntity
  }

  class AppointmentController {
    - modelRepo: CarModelRepository
    - variantRepo: CarVariantRepository
    - testDriveRepo: TestDriveRepository
    - leadRepo: LeadOpportunityRepository
    - quotationRepo: QuotationRepository
    - userRepo: UserRepository
    - emailService: AppointmentEmailService
    - socService: SocTelemetryService
    + createDealerAppointment(body, auth, request): ResponseEntity
    - resolveCarModel(slugReq, nameReq): CarModelEntity
  }
}

package "com.carif.security" {
  class SecurityConfig {
    + passwordEncoder(): PasswordEncoder
    + securityFilterChain(http): SecurityFilterChain
    + corsConfigurationSource(): CorsConfigurationSource
  }
  class AuthTokenFilter {
    + doFilterInternal(req, res, chain): void
  }
  class HmacTokenService {
    + issueToken(userId, email, roleCode, fullName): String
    + verifyAndDecode(token): Map<String, Object>
  }
}

package "com.carif.service & util" {
  class EmailOtpService {
    - otpStore: Map<String, OtpEntry>
    + sendOtp(rawEmail, purpose): void
    + verifyOtp(rawEmail, rawOtp): void
    + verifyAndConsumeOtp(rawEmail, rawOtp): void
  }
  class AppointmentEmailService {
    + resolveShowroom(rawShowroom): ShowroomInfo
    + calculateRollingBreakdown(basePriceVnd, showroom): RollingBreakdown
    + sendDealerQuoteConfirmationEmail(...): EmailDispatchResult
  }
  class SocTelemetryService {
    + logEvent(...): SecurityEventEntity
    + autoBlacklistIp(...): void
    + extractClientIp(request): String
  }
  class PhoneUtils <<utility>> {
    + {static} normalizeVietnamPhone(rawPhone): String
    + {static} normalizeOptionalVietnamPhone(rawPhone): String
  }
}

package "com.carif.entity (MySQL 8.0)" {
  class RoleEntity {
    +id: Long
    +code: String
    +name: String
  }
  class UserEntity {
    +id: Long
    +role: RoleEntity
    +email: String
    +phone: String
    +passwordHash: String
    +failedLoginAttempts: int
    +locked: boolean
    +active: boolean
  }
  class BrandEntity {
    +id: Long
    +name: String
    +slug: String
    +status: String
  }
  class CarModelEntity {
    +id: Long
    +brand: BrandEntity
    +slug: String
    +name: String
    +active: boolean
  }
  class CarVariantEntity {
    +id: Long
    +carModel: CarModelEntity
    +sku: String
    +priceVnd: BigDecimal
  }
  class Car3dConfigEntity {
    +id: Long
    +carModel: CarModelEntity
    +configCode: String
    +glbModelPath: String
  }
  class VehicleInventoryEntity {
    +id: Long
    +carVariant: CarVariantEntity
    +car3dConfig: Car3dConfigEntity
    +vinNumber: String
    +branchCode: String
    +status: String
  }
  class LeadOpportunityEntity {
    +id: Long
    +carModel: CarModelEntity
    +stage: String
  }
  class TestDriveEntity {
    +id: Long
    +bookingCode: String
    +carModel: CarModelEntity
    +vehicleInventory: VehicleInventoryEntity
    +status: String
  }
  class QuotationEntity {
    +id: Long
    +quoteCode: String
    +carVariant: CarVariantEntity
    +grandTotalVnd: BigDecimal
  }
  class OrderEntity {
    +id: Long
    +orderCode: String
    +vehicleInventory: VehicleInventoryEntity
    +totalPriceVnd: BigDecimal
  }
  class AfterSalesCareEntity {
    +id: Long
    +orderId: Long
    +careType: String
  }
  class SecurityEventEntity {
    +id: Long
    +eventCode: String
    +mitreTechnique: String
    +threatScore: int
  }
  class IpBlacklistEntity {
    +id: Long
    +ipAddress: String
    +active: boolean
  }
}

AuthController --> EmailOtpService
AuthController --> HmacTokenService
AuthController --> SocTelemetryService
AuthController ..> PhoneUtils
AppointmentController --> AppointmentEmailService
AppointmentController --> SocTelemetryService
AppointmentController ..> PhoneUtils
SecurityConfig --> AuthTokenFilter
AuthTokenFilter --> HmacTokenService

UserEntity "*" --> "1" RoleEntity
CarModelEntity "*" --> "1" BrandEntity
CarVariantEntity "*" --> "1" CarModelEntity
Car3dConfigEntity "*" --> "1" CarModelEntity
VehicleInventoryEntity "*" --> "1" CarVariantEntity
VehicleInventoryEntity "*" --> "0..1" Car3dConfigEntity
LeadOpportunityEntity "*" --> "1" CarModelEntity
TestDriveEntity "*" --> "1" CarModelEntity
TestDriveEntity "*" --> "0..1" VehicleInventoryEntity
QuotationEntity "*" --> "1" CarVariantEntity
OrderEntity "*" --> "1" VehicleInventoryEntity
@enduml"""
    add_code_block(doc, "Hình 2.10 – Mã nguồn PlantUML: Class Diagram kiến trúc Backend Spring Boot CAR:IF", cls_diagram)

    # 2.2.5 Sitemap Mermaid
    add_h3(doc, "2.2.5. Sơ đồ cây trang Web – Sitemap (Mermaid)")
    sitemap_mmd = """flowchart TD
    Root["CAR:IF Exclusive Showroom\\n(index.html)"] --> Fleet["Bộ Sưu Tập 13 Xe\\n(fleet.html)"]
    Root --> BrandP["Thương Hiệu Porsche 7 Xe\\n(brand_porsche.html)"]
    Root --> BrandB["Thương Hiệu BMW 6 Xe\\n(brand_bmw.html)"]
    Root --> Config3D["Studio Cấu Hình 3D\\n(configurator.html)"]
    Root --> AuthGroup["Xác Thực & Tài Khoản"]
    Root --> AdminPortal["Back-Office ERP & SOC\\n(admin.html - RBAC Guard)"]

    BrandP --> DetailP["7 Trang Chi Tiết 360° Porsche\\n(detail_porsche_911_gt3.html, dakar, 718,\\ntaycan, panamera, macan, cayenne)"]
    BrandB --> DetailB["6 Trang Chi Tiết 360° BMW\\n(detail_bmw_xm.html, m4, 3, x7, m5, m2)"]

    AuthGroup --> Login["Đăng Nhập JWT & Google GIS\\n(login.html)"]
    AuthGroup --> Reg["Đăng Ký Gmail OTP\\n(register.html -> signup.html)"]
    AuthGroup --> Forbidden["Trang Chặn Quyền HTTP 403\\n(403.html)"]

    AdminPortal --> TabSales["Khối Sales CRM\\n(dashboard, pipeline, testdrive,\\nquotes, orders, customers, aftersales)"]
    AdminPortal --> TabInv["Khối Kho VIN & 3D\\n(configurator, stock, inventory, categories)"]
    AdminPortal --> TabSoc["Khối Quản Trị & An Ninh\\n(soc SIEM/WAF, analytics, settings)"]"""
    add_code_block(doc, "Hình 2.11 – Mã nguồn Mermaid: Sitemap tổng thể hệ thống CAR:IF Showroom", sitemap_mmd)

    # ---- 2.3 SƠ ĐỒ ERD & TỪ ĐIỂN DỮ LIỆU 14 BẢNG MYSQL 8.0 ----
    add_h2(doc, "2.3. Thiết kế cơ sở dữ liệu (ERD & Từ điển dữ liệu 14 bảng MySQL 8.0)")
    add_body_p(
        doc,
        "Cơ sở dữ liệu car_showroom trên MySQL 8.0 bao gồm 14 bảng quan hệ được ánh xạ chặt chẽ thông qua 14 lớp @Entity trong gói "
        "com.carif.entity cùng tập lệnh migration database/carif_mysql8.sql (cho phép phone NULL đối với người dùng Google OAuth). "
        "Dưới đây là mã nguồn mô hình thực thể kết hợp (ERD) và từ điển dữ liệu chi tiết từng cột của toàn bộ 14 bảng:"
    )

    erd_mmd = """erDiagram
    roles ||--o{ users : "gán vai trò (role_id)"
    users ||--o{ leads_opportunities : "tư vấn / gán Sales (user_id)"
    users ||--o{ test_drives : "đặt lịch / xử lý (user_id)"
    users ||--o{ quotations : "nhận / lập báo giá (user_id)"
    users ||--o{ orders : "chốt hợp đồng (user_id)"
    users ||--o{ after_sales_care : "chăm sóc VIP (user_id)"
    users ||--o{ security_events : "sự kiện SOC (user_id)"
    users ||--o{ ip_blacklist : "chặn IP WAF (blocked_by)"
    brands ||--o{ car_models : "sở hữu (brand_id)"
    car_models ||--o{ car_variants : "có phiên bản (car_model_id)"
    car_models ||--o{ car_3d_configs : "có cấu hình 3D (car_model_id)"
    car_variants ||--o{ vehicle_inventory : "nhập kho VIN (car_variant_id)"
    car_3d_configs ||--o{ vehicle_inventory : "gắn màu/mâm (car_3d_config_id)"
    car_models ||--o{ leads_opportunities : "quan tâm (car_model_id)"
    car_models ||--o{ test_drives : "hẹn xem/lái thử (car_model_id)"
    vehicle_inventory ||--o{ test_drives : "phân bổ xe demo (vehicle_inventory_id)"
    car_variants ||--o{ quotations : "báo giá lăn bánh (car_variant_id)"
    car_3d_configs ||--o{ quotations : "tùy chọn 3D (car_3d_config_id)"
    vehicle_inventory ||--o{ orders : "chốt cọc/bán (vehicle_inventory_id)"
    quotations ||--o{ orders : "chuyển thành đơn (quotation_id)"
    orders ||--o{ after_sales_care : "kích hoạt hậu mãi (order_id)"
    vehicle_inventory ||--o{ after_sales_care : "lịch bảo dưỡng VIN (vehicle_inventory_id)" """
    erd_img_path = Path(__file__).resolve().parent / "ERD_14_BANG_CAR_SHOWROOM.png"
    if erd_img_path.exists():
        add_caption(doc, "Hình 2.12 – Sơ đồ thực thể kết hợp (ERD) 14 bảng MySQL 8.0 database car_showroom")
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(8)
        p_img.add_run().add_picture(str(erd_img_path), width=Cm(16.0))
    else:
        add_code_block(doc, "Hình 2.12 – Mã nguồn Mermaid: Sơ đồ thực thể kết hợp (ERD) 14 bảng car_showroom", erd_mmd)

    # Từ điển dữ liệu chi tiết 14 bảng (gom logic vào các bảng rõ ràng, không thiếu bất kỳ cột nào từ Entity)
    add_h3(doc, "2.3.1. Nhóm bảng Định danh & Phân quyền (roles, users)")
    add_styled_table(
        doc,
        ["Bảng / Cột", "Kiểu dữ liệu MySQL", "Ràng buộc", "Giá trị mặc định & Diễn giải thực tế (@Entity)"],
        [
            ["roles.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính định danh vai trò"],
            ["roles.code", "VARCHAR(50)", "UK, NOT NULL", "Mã vai trò: CUSTOMER, SALES_CONSULTANT, INVENTORY_MANAGER, SUPER_ADMIN"],
            ["roles.name", "VARCHAR(100)", "NOT NULL", "Tên hiển thị tiếng Việt của vai trò"],
            ["roles.description", "VARCHAR(255)", "NULL", "Mô tả phạm vi quyền hạn RBAC"],
            ["roles.created_at", "TIMESTAMP", "NOT NULL", "Thời điểm tạo bản ghi (CSDL tự sinh)"],
            ["users.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính định danh tài khoản người dùng"],
            ["users.role_id", "BIGINT", "FK -> roles(id), NOT NULL", "Khóa ngoại xác định quyền hạn tài khoản"],
            ["users.full_name", "VARCHAR(150)", "NOT NULL", "Họ tên đầy đủ của khách hàng hoặc nhân sự"],
            ["users.email", "VARCHAR(150)", "UK, NOT NULL", "Email đăng nhập duy nhất toàn hệ thống"],
            ["users.phone", "VARCHAR(20)", "NULL (carif_mysql8.sql)", "SĐT chuẩn E.164 (+84...); NULL nếu tạo từ Google OAuth trước khi cập nhật"],
            ["users.password_hash", "VARCHAR(255)", "NOT NULL", "Chuỗi băm BCrypt(10) hoặc 'GOOGLE_OAUTH2' (@JsonIgnore)"],
            ["users.tier", "VARCHAR(80)", "NOT NULL", "Hạng thành viên, mặc định 'Standard Member'"],
            ["users.failed_login_attempts", "INT", "NOT NULL", "Số lần đăng nhập sai liên tiếp (mặc định 0; >=5 tự khóa)"],
            ["users.is_locked", "TINYINT(1) / BOOLEAN", "NOT NULL", "Cờ khóa tài khoản chống Brute-Force (mặc định false)"],
            ["users.locked_until", "DATETIME", "NULL", "Thời hạn khóa tạm thời (+30 phút khi khóa tự động)"],
            ["users.is_active", "TINYINT(1) / BOOLEAN", "NOT NULL", "Cờ kích hoạt/Soft Delete tài khoản (mặc định true)"],
            ["users.last_login_at", "DATETIME", "NULL", "Thời điểm đăng nhập thành công gần nhất"],
            ["users.last_login_ip", "VARCHAR(45)", "NULL", "Địa chỉ IPv4/IPv6 đăng nhập gần nhất"],
            ["users.created_at / updated_at", "TIMESTAMP", "NOT NULL", "Dấu thời gian khởi tạo và cập nhật bản ghi"],
        ],
        col_widths_cm=[3.6, 3.2, 3.2, 6.0],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.2: Từ điển dữ liệu bảng roles & users")

    add_h3(doc, "2.3.2. Nhóm bảng Danh mục Siêu xe Porsche & BMW (brands, car_models, car_variants)")
    add_styled_table(
        doc,
        ["Bảng / Cột", "Kiểu dữ liệu MySQL", "Ràng buộc", "Giá trị mặc định & Diễn giải thực tế (@Entity)"],
        [
            ["brands.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính thương hiệu (Porsche, BMW)"],
            ["brands.name", "VARCHAR(100)", "UK, NOT NULL", "Tên thương hiệu duy nhất"],
            ["brands.slug", "VARCHAR(100)", "UK, NOT NULL", "Định danh URL thân thiện (porsche, bmw)"],
            ["brands.country", "VARCHAR(100)", "NOT NULL", "Quốc gia xuất xứ (Germany)"],
            ["brands.logo_url", "VARCHAR(255)", "NOT NULL", "Đường dẫn logo thương hiệu"],
            ["brands.status", "VARCHAR(20)", "NOT NULL", "Trạng thái kinh doanh (mặc định 'ACTIVE')"],
            ["brands.description", "TEXT", "NULL", "Mô tả di sản thương hiệu"],
            ["brands.created_at", "TIMESTAMP", "NOT NULL", "Thời điểm tạo thương hiệu"],
            ["car_models.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính dòng xe (13 dòng Porsche & BMW)"],
            ["car_models.brand_id", "BIGINT", "FK -> brands(id), NOT NULL", "Liên kết thương hiệu sở hữu dòng xe"],
            ["car_models.slug", "VARCHAR(120)", "UK, NOT NULL", "Slug định danh mẫu xe (VD: bmw-xm-2026, porsche-911-gt3)"],
            ["car_models.name", "VARCHAR(150)", "NOT NULL", "Tên thương mại đầy đủ của mẫu xe"],
            ["car_models.segment", "VARCHAR(100)", "NOT NULL", "Phân khúc xe (Track Icon, Super SUV, Electric...)"],
            ["car_models.model_year", "INT", "NOT NULL", "Năm sản xuất (2024, 2025, 2026)"],
            ["car_models.hero_image_url", "VARCHAR(500)", "NOT NULL", "Đường dẫn ảnh đại diện mẫu xe"],
            ["car_models.detail_page", "VARCHAR(150)", "NOT NULL", "Tên tệp HTML trang chi tiết 360°"],
            ["car_models.badge_label", "VARCHAR(100)", "NULL", "Nhãn nổi bật trên thẻ xe"],
            ["car_models.description", "TEXT", "NULL", "Mô tả tổng quan dòng xe"],
            ["car_models.is_active", "TINYINT(1)", "NOT NULL", "Cờ ẩn/hiện mẫu xe (mặc định true)"],
            ["car_models.created_at", "TIMESTAMP", "NOT NULL", "Thời điểm tạo dòng xe"],
            ["car_variants.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính phiên bản cấu hình kỹ thuật"],
            ["car_variants.car_model_id", "BIGINT", "FK -> car_models(id), NOT NULL", "Liên kết dòng xe cha"],
            ["car_variants.sku / variant_code", "VARCHAR(60) / VARCHAR(80)", "UK, NOT NULL", "Mã SKU và mã phiên bản duy nhất"],
            ["car_variants.variant_name", "VARCHAR(150)", "NOT NULL", "Tên phiên bản (VD: Competition, Turbo S...)"],
            ["car_variants.price_vnd", "DECIMAL(15,2)", "NOT NULL", "Giá bán niêm yết chính hãng (VNĐ)"],
            ["car_variants.engine_spec", "VARCHAR(255)", "NOT NULL", "Thông số khối động cơ"],
            ["car_variants.horsepower / torque_nm", "INT / INT", "NOT NULL", "Công suất cực đại (HP) và mô-men xoắn (Nm)"],
            ["car_variants.acceleration_sec", "DECIMAL(4,1)", "NOT NULL", "Thời gian tăng tốc 0–100 km/h (giây)"],
            ["car_variants.top_speed_kmh", "INT", "NOT NULL", "Tốc độ tối đa (km/h)"],
            ["car_variants.transmission / drivetrain", "VARCHAR(150)", "NOT NULL", "Hộp số (PDK/M Steptronic) và hệ dẫn động"],
            ["car_variants.seats / is_default", "INT / TINYINT(1)", "NOT NULL", "Số chỗ ngồi (mặc định 4) & cờ phiên bản mặc định"],
        ],
        col_widths_cm=[3.8, 3.2, 3.4, 5.6],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.3: Từ điển dữ liệu bảng brands, car_models & car_variants")

    add_h3(doc, "2.3.3. Nhóm bảng Cấu hình 3D & Kho số khung VIN (car_3d_configs, vehicle_inventory)")
    add_styled_table(
        doc,
        ["Bảng / Cột", "Kiểu dữ liệu MySQL", "Ràng buộc", "Giá trị mặc định & Diễn giải thực tế (@Entity)"],
        [
            ["car_3d_configs.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính cấu hình 3D"],
            ["car_3d_configs.car_model_id", "BIGINT", "FK -> car_models(id), NOT NULL", "Liên kết mẫu xe áp dụng mô hình 3D"],
            ["car_3d_configs.config_code", "VARCHAR(60)", "UK, NOT NULL", "Mã cấu hình 3D duy nhất"],
            ["car_3d_configs.color_name / color_code / color_hex", "VARCHAR(100/40/20)", "NOT NULL", "Tên màu sơn, mã màu và mã Hex PBR"],
            ["car_3d_configs.wheel_name / caliper_name / interior_name", "VARCHAR(150/100/150)", "NOT NULL", "Tên tùy chọn mâm xe, cùm phanh PCCB và nội thất"],
            ["car_3d_configs.glb_model_path", "VARCHAR(500)", "NOT NULL", "Đường dẫn tệp mô hình 3D .glb"],
            ["car_3d_configs.paint_keyword / model_scale", "VARCHAR(60) / VARCHAR(40)", "NOT NULL", "Từ khóa vật liệu sơn ('carpaint') & tỷ lệ ('100 100 100')"],
            ["car_3d_configs.option_price_vnd", "DECIMAL(15,2)", "NOT NULL", "Tổng tiền phụ kiện cá nhân hóa (mặc định 0)"],
            ["car_3d_configs.is_default", "TINYINT(1)", "NOT NULL", "Cờ cấu hình mặc định"],
            ["vehicle_inventory.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính xe vật lý trong kho"],
            ["vehicle_inventory.car_variant_id", "BIGINT", "FK -> car_variants(id), NOT NULL", "Phiên bản kỹ thuật của chiếc xe"],
            ["vehicle_inventory.car_3d_config_id", "BIGINT", "FK -> car_3d_configs(id), NULL", "Cấu hình phối màu gắn kèm (nếu có)"],
            ["vehicle_inventory.vin_number", "VARCHAR(32)", "UK, NOT NULL", "Số khung VIN duy nhất (VD: WP0AB2A97RS187002)"],
            ["vehicle_inventory.branch_code / branch_name", "VARCHAR(20) / VARCHAR(150)", "NOT NULL", "Mã chi nhánh (TPHCM, HANOI, DANANG) & Tên showroom"],
            ["vehicle_inventory.warehouse_zone", "VARCHAR(80)", "NULL", "Khu vực đỗ/trưng bày trong kho"],
            ["vehicle_inventory.exterior_color / interior_color", "VARCHAR(100)", "NOT NULL", "Màu ngoại thất và màu nội thất thực tế"],
            ["vehicle_inventory.mileage_km", "INT", "NOT NULL", "Số ODO hiện tại (mặc định 0 km xe mới)"],
            ["vehicle_inventory.status", "VARCHAR(20)", "NOT NULL", "Trạng thái xe: AVAILABLE, LOCKED, RESERVED, DELIVERED"],
            ["vehicle_inventory.hold_until / created_at", "DATETIME / TIMESTAMP", "NULL / NOT NULL", "Thời hạn giữ chỗ tạm thời & thời điểm nhập kho"],
        ],
        col_widths_cm=[4.0, 3.2, 3.4, 5.4],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.4: Từ điển dữ liệu bảng car_3d_configs & vehicle_inventory")

    add_h3(doc, "2.3.4. Nhóm bảng CRM Cơ hội & Đặt lịch hẹn xem xe (leads_opportunities, test_drives)")
    add_styled_table(
        doc,
        ["Bảng / Cột", "Kiểu dữ liệu MySQL", "Ràng buộc", "Giá trị mặc định & Diễn giải thực tế (@Entity)"],
        [
            ["leads_opportunities.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính cơ hội bán hàng CRM"],
            ["leads_opportunities.user_id / assigned_admin_id", "BIGINT / BIGINT", "NULL", "ID tài khoản khách (nếu login) & ID Sales phụ trách"],
            ["leads_opportunities.car_model_id", "BIGINT", "FK -> car_models(id), NOT NULL", "Mẫu xe Porsche/BMW khách hàng quan tâm"],
            ["leads_opportunities.customer_name / customer_phone / customer_email", "VARCHAR(150/20/150)", "Name & Phone NOT NULL", "Thông tin liên hệ khách (SĐT chuẩn +84)"],
            ["leads_opportunities.expected_budget_vnd", "DECIMAL(15,2)", "NOT NULL", "Ngân sách dự kiến theo giá phiên bản"],
            ["leads_opportunities.stage", "VARCHAR(25)", "NOT NULL", "Giai đoạn Kanban: NEW, CONSULTED, TEST_DRIVE, DEPOSIT_WAIT, CLOSED_WON"],
            ["leads_opportunities.source", "VARCHAR(80)", "NOT NULL", "Nguồn cơ hội (WEBSITE, DEALER_APPOINTMENT...)"],
            ["leads_opportunities.notes / created_at", "TEXT / TIMESTAMP", "NULL / NOT NULL", "Ghi chú nhu cầu & thời điểm phát sinh"],
            ["test_drives.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính lịch hẹn xem xe / lái thử"],
            ["test_drives.booking_code", "VARCHAR(50)", "UK, NOT NULL", "Mã phiếu hẹn duy nhất (VD: LH-123456)"],
            ["test_drives.user_id / handled_by", "BIGINT / BIGINT", "NULL", "ID khách hàng & ID nhân viên điều phối"],
            ["test_drives.car_model_id", "BIGINT", "FK -> car_models(id), NOT NULL", "Mẫu xe khách hẹn xem tại đại lý"],
            ["test_drives.vehicle_inventory_id", "BIGINT", "FK -> vehicle_inventory(id), NULL", "Xe demo phân bổ thực tế theo số VIN"],
            ["test_drives.customer_name / customer_phone / customer_email", "VARCHAR(150/20/150)", "Name & Phone NOT NULL", "Thông tin khách nhận email xác nhận & SĐT +84"],
            ["test_drives.driver_license_no", "VARCHAR(50)", "NULL", "Số GPLX B2 hoặc nhãn 'Hẹn xem xe & Báo giá'"],
            ["test_drives.preferred_date / preferred_time", "DATE / VARCHAR(20)", "NOT NULL", "Ngày dự kiến xem xe & khung giờ (mặc định '09:30'/'10:00')"],
            ["test_drives.drive_location", "VARCHAR(30)", "NOT NULL", "Địa chỉ đại lý/Showroom đón tiếp (Đà Nẵng/Hà Nội/TP.HCM)"],
            ["test_drives.status", "VARCHAR(20)", "NOT NULL", "Trạng thái: PENDING, CONFIRMED, COMPLETED"],
            ["test_drives.notes / created_at", "TEXT / TIMESTAMP", "NULL / NOT NULL", "Ghi chú kèm mã báo giá BG-... & thời gian tạo"],
        ],
        col_widths_cm=[4.0, 3.2, 3.4, 5.4],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.5: Từ điển dữ liệu bảng leads_opportunities & test_drives")

    add_h3(doc, "2.3.5. Nhóm bảng Báo giá, Hợp đồng đặt cọc & Hậu mãi (quotations, orders, after_sales_care)")
    add_styled_table(
        doc,
        ["Bảng / Cột", "Kiểu dữ liệu MySQL", "Ràng buộc", "Giá trị mặc định & Diễn giải thực tế (@Entity)"],
        [
            ["quotations.id / quote_code", "BIGINT / VARCHAR(50)", "PK / UK, NOT NULL", "Khóa chính & mã báo giá duy nhất (VD: BG-2026-xxxxxx)"],
            ["quotations.car_variant_id / car_3d_config_id", "BIGINT / BIGINT", "FK NOT NULL / FK NULL", "Phiên bản xe & cấu hình 3D báo giá"],
            ["quotations.user_id / created_by", "BIGINT / BIGINT", "NULL", "ID khách hàng & ID người lập báo giá"],
            ["quotations.customer_name / customer_phone", "VARCHAR(150) / VARCHAR(20)", "Name NOT NULL", "Tên & SĐT khách hàng nhận báo giá"],
            ["quotations.province_code", "VARCHAR(20)", "NOT NULL", "Tỉnh/Thành tính thuế trước bạ (TPHCM, HANOI, DANANG)"],
            ["quotations.base_price_vnd / registration_tax_vnd / plate_fee_vnd", "DECIMAL(15,2)", "NOT NULL", "Giá niêm yết VAT, lệ phí trước bạ (12%/10%) và phí biển số"],
            ["quotations.addons_total_vnd / discount_vnd / grand_total_vnd", "DECIMAL(15,2)", "NOT NULL", "Phí đăng kiểm & TNDS/phụ kiện, chiết khấu & Tổng lăn bánh"],
            ["quotations.status / valid_until / created_at", "VARCHAR(20) / DATE / TIMESTAMP", "NOT NULL (valid NULL)", "Trạng thái ('SENT'), hạn hiệu lực (+15 ngày) & ngày lập"],
            ["orders.id / order_code", "BIGINT / VARCHAR(50)", "PK / UK, NOT NULL", "Khóa chính & mã hợp đồng đặt cọc"],
            ["orders.vehicle_inventory_id", "BIGINT", "FK -> vehicle_inventory(id), NOT NULL", "Xe số khung VIN được khóa/bán trong hợp đồng"],
            ["orders.user_id / quotation_id / processed_by", "BIGINT", "NULL", "Liên kết khách hàng, báo giá gốc & Sales xử lý"],
            ["orders.customer_name / customer_phone / customer_email / customer_id_card / customer_address", "VARCHAR(...)", "Name/Phone/Email NOT NULL", "Hồ sơ pháp lý chủ xe ký hợp đồng"],
            ["orders.payment_type / payment_method", "VARCHAR(20) / VARCHAR(30)", "NOT NULL", "Loại ('DEPOSIT') & phương thức thanh toán"],
            ["orders.total_price_vnd / deposit_amount_vnd / paid_amount_vnd", "DECIMAL(15,2)", "NOT NULL", "Tổng giá trị hợp đồng, mức cọc & số tiền đã thanh toán"],
            ["orders.payment_status / delivery_status", "VARCHAR(20) / VARCHAR(20)", "NOT NULL", "Trạng thái thanh toán & giao xe (mặc định 'PENDING')"],
            ["orders.transaction_ref / notes / created_at", "VARCHAR(100) / TEXT / TIMESTAMP", "NULL / NULL / NOT NULL", "Mã giao dịch ngân hàng, ghi chú & thời điểm tạo đơn"],
            ["after_sales_care.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính lịch chăm sóc sau bán"],
            ["after_sales_care.order_id / vehicle_inventory_id / user_id", "BIGINT", "NULL", "Liên kết đơn hàng, xe VIN và khách hàng VIP"],
            ["after_sales_care.care_type / status", "VARCHAR(30) / VARCHAR(20)", "NOT NULL", "Loại chăm sóc & trạng thái (mặc định 'DUE')"],
            ["after_sales_care.customer_name / phone / car_label", "VARCHAR(150/20/150)", "NOT NULL", "Thông tin chủ xe và mẫu xe bảo dưỡng"],
            ["after_sales_care.milestone_or_gift / due_date / estimated_fee_vnd", "VARCHAR(255)/DATE/DECIMAL(15,2)", "NOT NULL", "Mốc bảo dưỡng/quà tặng VIP, ngày đến hạn & chi phí dự kiến"],
        ],
        col_widths_cm=[4.2, 3.2, 3.2, 5.4],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.6: Từ điển dữ liệu bảng quotations, orders & after_sales_care")

    add_h3(doc, "2.3.6. Nhóm bảng Giám sát An ninh SOC SIEM & WAF (security_events, ip_blacklist)")
    add_styled_table(
        doc,
        ["Bảng / Cột", "Kiểu dữ liệu MySQL", "Ràng buộc", "Giá trị mặc định & Diễn giải thực tế (@Entity)"],
        [
            ["security_events.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính sự kiện an ninh"],
            ["security_events.event_code", "VARCHAR(40)", "UK, NOT NULL", "Mã sự kiện SIEM duy nhất (VD: SEC-2026-xxxx)"],
            ["security_events.user_id / actor_email", "BIGINT / VARCHAR(150)", "NULL", "ID & Email tác nhân thực hiện hành vi"],
            ["security_events.event_type", "VARCHAR(40)", "NOT NULL", "Loại sự kiện: AUTH_SUCCESS, BRUTE_FORCE, ACCOUNT_LOCKED, FORBIDDEN_403, EMAIL_OTP_SENT, DEALER_APPOINTMENT_CREATED..."],
            ["security_events.mitre_technique", "VARCHAR(50)", "NOT NULL", "Mã kỹ thuật MITRE ATT&CK (T1110.001, T1078, T1078.004...)"],
            ["security_events.threat_score", "INT", "NOT NULL", "Điểm mức độ đe dọa từ 0 đến 100"],
            ["security_events.severity / status", "VARCHAR(20) / VARCHAR(25)", "NOT NULL", "Mức cảnh báo (INFO/MEDIUM/HIGH/CRITICAL) & trạng thái ('DETECTED'/'RESOLVED'/'CONTAINED')"],
            ["security_events.ip_address / geo_location / isp_asn", "VARCHAR(45/150/150)", "IP NOT NULL", "IP nguồn truy cập, vị trí địa lý và nhà mạng ASN"],
            ["security_events.endpoint / user_agent", "VARCHAR(255) / VARCHAR(500)", "Endpoint NOT NULL", "Đường dẫn API/HTML bị tác động và trình duyệt nguồn"],
            ["security_events.raw_payload", "JSON", "NULL", "Dữ liệu forensics JSON đã lọc bỏ mật khẩu/secret ([REDACTED])"],
            ["security_events.resolution_note / resolved_by / created_at / resolved_at", "TEXT / BIGINT / DATETIME", "created_at NOT NULL", "Ghi chú xử lý SOC, người giải quyết & dấu thời gian"],
            ["ip_blacklist.id", "BIGINT AUTO_INCREMENT", "PK, NOT NULL", "Khóa chính bản ghi tường lửa WAF"],
            ["ip_blacklist.ip_address", "VARCHAR(45)", "UK, NOT NULL", "Địa chỉ IP bị chặn truy cập toàn bộ API"],
            ["ip_blacklist.reason / waf_rule", "VARCHAR(255) / VARCHAR(120)", "NOT NULL", "Lý do chặn & tên luật WAF ('SOC Manual Block', 'SOC Auto-Ban: T1110.001')"],
            ["ip_blacklist.threat_score / blocked_by", "INT / BIGINT", "Score NOT NULL", "Điểm nguy hiểm (mặc định 90) & ID admin chặn"],
            ["ip_blacklist.is_active / blocked_at / expires_at", "TINYINT(1) / DATETIME", "is_active, blocked_at NOT NULL", "Trạng thái kích hoạt chặn WAF (true) và thời hạn hết chặn"],
        ],
        col_widths_cm=[4.2, 3.0, 3.2, 5.6],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.7: Từ điển dữ liệu bảng security_events & ip_blacklist")

    # ---- 2.4 ĐẶC TẢ UI COMPONENT CHI TIẾT TỪNG TRANG ----
    add_h2(doc, "2.4. Đặc tả UI Component chi tiết các màn hình trọng tâm")
    add_body_p(
        doc,
        "Mọi thành phần giao diện (Component) dưới đây được trích xuất chính xác từ mã nguồn HTML/CSS/JS thực tế, "
        "vừa đóng vai trò tài liệu thiết kế giao diện vừa là cơ sở tham chiếu trực tiếp cho bộ Locator trong Selenium WebDriver:"
    )

    add_h3(doc, "2.4.1. Đặc tả UI Component trang chủ Showroom (frontend/index.html)")
    add_styled_table(
        doc,
        ["Tên Component", "ID / CSS / XPath thực tế", "Loại Control", "Hành vi & Ràng buộc dữ liệu"],
        [
            ["Nút Tìm kiếm Header", "header.sticky-nav button[aria-label='Search']", "Icon Button", "Mở #globalSearchModal lọc trực tiếp 13 mẫu xe Porsche & BMW"],
            ["Chuyển đổi Ngôn ngữ", "#btnLangEn, #btnLangVi", "Toggle Button", "Chuyển đổi song ngữ EN/VI thời gian thực, lưu localStorage dream_drive_lang"],
            ["Chuyển Giao diện Sáng/Tối", "#themeSwitchBtn", "Switch Pill", "Bật/tắt chế độ Light/Dark Mode trên toàn trang"],
            ["Thẻ xe nổi bật Showroom", "#fleet .fleet-card (3 thẻ)", "Card Container", "Trưng bày Porsche 911 GT3 (992), BMW XM (2026), BMW M4 Competition Coupe"],
            ["Nút Báo Giá & Xem Xe", "//div[contains(@class,'fleet-card')]//button[contains(.,'Báo Giá & Xem Xe')]", "Action Button", "Gọi openConsultationModal('quote', carName, slug) đồng bộ đúng ảnh/giá vào Modal"],
            ["Khung xem trước xe trong Modal", "#consultCarPreviewCard (#consultPreviewTitle, #consultPreviewPrice, #consultPreviewImg)", "Preview Strip", "Đồng bộ 100% Tên, Hãng, Ảnh, Giá niêm yết với thẻ xe được bấm (chống lệch dữ liệu)"],
            ["Ô Mẫu Xe Đã Chọn", "#consultCarReadonly (kèm #consultCarSlug)", "Text Input (readonly)", "Tự động điền và khóa readonly không cho sửa tên xe ngoài ý muốn"],
            ["Thông tin khách đặt hẹn", "#consultName, #consultPhone, #consultEmail, #consultDate", "Input Fields", "Bắt buộc nhập; tự điền từ session nếu đã login; báo nhắc #consultPhonePrompt nếu Google user thiếu SĐT"],
            ["Dropdown Đại lý / Showroom", "#consultShowroom", "Select Dropdown", "3 giá trị chuẩn: CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh / Hà Nội – Tràng Tiền / TP.HCM – Nguyễn Huệ"],
            ["Nút Gửi Yêu Cầu Báo Giá", "#consultSubmitBtn", "Submit Button", "Gọi CarifAuth.submitDealerAppointment() -> POST /api/appointments -> đóng Modal & hiện Toast"],
        ],
        col_widths_cm=[3.6, 4.4, 2.4, 5.6],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.8: Đặc tả UI Component trang chủ Showroom (index.html)")

    add_h3(doc, "2.4.2. Đặc tả UI Component trang Đăng nhập (frontend/login.html)")
    add_styled_table(
        doc,
        ["Tên Component", "ID / Selector thực tế", "Loại Control", "Hành vi & Ràng buộc dữ liệu"],
        [
            ["Cụm 4 nút chọn nhanh RBAC", "button[onclick*='quickFillAccount']", "Quick Fill Chips", "Tự điền 4 tài khoản mẫu (admin.soc@carif.vn, sales@carif.vn, warehouse@carif.vn, customer@carif.vn / 123456)"],
            ["Hộp thông báo lỗi / SOC Lock", "#socLockAlert", "Alert Banner", "Hiển thị cảnh báo sai mật khẩu (401 kèm số lần sai X/5) hoặc tài khoản bị khóa SOC (423)"],
            ["Ô nhập Email & Mật khẩu", "#loginIdentifier, #loginPassword", "Input Text/Password", "Bắt buộc nhập; kèm nút ẩn/hiện mật khẩu togglePasswordEye('loginPassword')"],
            ["Nút Đăng nhập chính", "#submitBtn (#btnText)", "Submit Button", "Gọi CarifAuth.login() -> POST /api/auth/login -> lưu carif_token & điều hướng admin.html hoặc index.html"],
            ["Nút Google OAuth 2.0", "#googleSignInContainer", "Google GIS Button", "Khởi tạo từ Client ID thật, lấy credential gửi POST /api/auth/google"],
            ["Modal Quên mật khẩu OTP", "#forgotModal (#forgotEmail, #btnForgotSendOtp, #forgotOtpCode, #forgotNewPassword, #btnForgotResetSubmit)", "Modal Form", "Gửi OTP reset mật khẩu 6 chữ số qua Gmail (TTL 3 phút, đếm ngược 60s) & lưu mật khẩu BCrypt mới"],
            ["Studio 3D đối chiếu Login", "#login3dSingleViewer, #tabPorsche, #tabBmw, #tabDual", "3D Model Viewer", "Chuyển đổi xem 3D Porsche 911 GT3 RS, BMW M4 GT3 hoặc song song 2 xe"],
        ],
        col_widths_cm=[3.6, 4.4, 2.4, 5.6],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.9: Đặc tả UI Component trang Đăng nhập (login.html)")

    add_h3(doc, "2.4.3. Đặc tả UI Component trang Đăng ký tài khoản (register.html -> signup.html)")
    add_styled_table(
        doc,
        ["Tên Component", "ID / Selector thực tế", "Loại Control", "Hành vi & Ràng buộc dữ liệu"],
        [
            ["Chuyển hướng chuẩn", "register.html -> signup.html", "Meta/JS Redirect", "Tự động chuyển hướng sang form đăng ký chính signup.html bảo toàn query string"],
            ["Hộp thông báo lỗi / thành công", "#signupAlert", "Alert Banner", "Hiển thị lỗi định dạng Email, SĐT, mật khẩu hoặc kết quả tạo tài khoản MySQL"],
            ["Ô Họ tên & Số điện thoại", "#signupName, #signupPhone", "Input Text / Tel", "Chặn autofill; SĐT tự chuẩn hóa đầu 0 -> +84 (từ chối 0000000000 hoặc chuỗi <10 số)"],
            ["Ô Email & Nút Gửi mã OTP", "#signupEmail, #btnSendOtp", "Input + Button", "Ô Email dùng onfocus gỡ readonly; bấm #btnSendOtp gọi /api/auth/send-email-otp & đếm ngược 60s"],
            ["Khung xác thực 6 chữ số OTP", "#otpVerificationBox (#signupOtpCode, #btnVerifyOtp, #otpCountdownText, #otpVerifiedBadge)", "OTP Panel", "Hiện sau khi gửi OTP; kiểm tra đủ 6 chữ số; xác thực thành công sẽ mở khóa nút Đăng ký"],
            ["Ô Mật khẩu & Thanh đo độ mạnh", "#signupPassword, #strengthLabel, #critLength, #critUpperLower, #critNumber, #critSpecial", "Password + Meter", "Đánh giá realtime (Yếu/Trung bình/Khá mạnh/Rất mạnh) với mốc tối thiểu 8 ký tự cho thanh đo chuẩn VIP"],
            ["Nút Đăng ký ngay", "#btnSubmit (#btnSubmitText)", "Submit Button", "Mặc định disabled (#submitLockHint); chỉ mở khóa sau khi xác thực Email OTP để gọi POST /api/auth/register"],
            ["Nút Đăng ký qua Google", "#googleSignInContainer", "Google GIS Button", "Tự động đăng ký tài khoản CUSTOMER nếu chưa tồn tại (users.phone = NULL)"],
        ],
        col_widths_cm=[3.6, 4.4, 2.4, 5.6],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.10: Đặc tả UI Component trang Đăng ký tài khoản (register.html / signup.html)")

    add_h3(doc, "2.4.4. Đặc tả UI Component cổng Quản trị ERP & SOC SIEM (frontend/admin.html)")
    add_styled_table(
        doc,
        ["Tên Component", "ID / Selector thực tế", "Loại Control", "Hành vi & Ràng buộc dữ liệu"],
        [
            ["Pre-Render RBAC Guard", "<head> inline script", "Security Guard", "Kiểm tra carif_auth & carif_token; nếu không thuộc 3 Role nội bộ thì gọi /api/auth/report-403 & đá về 403.html"],
            ["Thanh trạng thái đồng bộ & Sidebar", "#dashSyncStatus, #navTabs button[data-tab=...]", "Navigation & Badge", "Ẩn/hiện các tab theo data-role (SUPER_ADMIN, SALES_CONSULTANT, INVENTORY_MANAGER)"],
            ["Tab Tổng quan KPI", "#view-dashboard (#kpiTotalRevenue, #kpiTotalOrders, #dashRecentOrdersTable)", "Dashboard Panel", "Tổng hợp số liệu thời gian thực từ /api/admin/overview & biểu đồ Chart.js"],
            ["Tab Lịch Hẹn & Lái Thử", "#view-testdrive (#filterTestDriveLoc, #testDriveTableBody)", "CRM Table + Filter", "Lọc theo 3 Showroom (Đà Nẵng, Hà Nội, TP.HCM), hiển thị bookingCode, email báo giá & nút Duyệt/Hoàn thành"],
            ["Tab Báo Giá & Phễu Pipeline", "#view-quotes (#quoteCarSelect, #quoteProvince), #view-pipeline", "Calculator + Kanban", "Tính lăn bánh theo tỉnh & quản lý Leads 5 cột (NEW -> CLOSED_WON) đồng bộ từ /api/appointments"],
            ["Tab Kho xe VIN & Studio 3D", "#view-inventory (#productTableBody, #invBranchFilter), #view-configurator (#adminCarViewer)", "Inventory + WebGL 3D", "Tìm/lọc xe theo số VIN, chi nhánh, hãng Porsche/BMW; chỉnh màu 3D & đẩy đơn đặt cọc"],
            ["Tab Khách hàng & Phân quyền", "#view-customers (#customerTableBody, #staffTableBody)", "CRM + RBAC Table", "Danh sách khách hàng CUSTOMER (khóa/mở khóa) và bảng đổi Role 4 cấp (chỉ SUPER_ADMIN)"],
            ["Tab Giám sát SOC SIEM & WAF", "#view-soc (#socEventsTableBody, #socTabBtn_accounts, #socAccountsTableBody, #socTabBtn_blacklist, #socBlacklistTableBody)", "SIEM Console", "Hiển thị sự kiện security_events (MITRE ATT&CK, Threat Score), tài khoản Brute-Force & chặn IP WAF"],
        ],
        col_widths_cm=[3.6, 4.4, 2.4, 5.6],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 2.11: Đặc tả UI Component cổng Quản trị ERP & SOC SIEM (admin.html)")


def build_part_1(doc: Document):
    """Giai đoạn 1: Xây dựng toàn bộ phần thủ tục đầu báo cáo, Phần Mở Đầu, Chương I và Chương II."""
    _build_cover_and_front_matter(doc)
    _build_intro(doc)
    _build_chapter_1(doc)
    _build_chapter_2(doc)


# =============================================================================
# GIAI ĐOẠN 2: CHƯƠNG III ĐẾN CHƯƠNG VI & PHỤ LỤC TÀI LIỆU THAM KHẢO
# =============================================================================

def _build_chapter_3(doc: Document):
    add_chapter_title(doc, "CHƯƠNG III: TRIỂN KHAI MÃ NGUỒN HỆ THỐNG", page_break_before=True)

    add_h2(doc, "3.1. Sơ đồ cây thư mục mã nguồn thực tế")
    add_body_p(
        doc,
        "Toàn bộ mã nguồn dự án CAR:IF được tổ chức khoa học theo kiến trúc đa mô-đun tại thư mục gốc, tách biệt rạch ròi giữa Backend Spring Boot "
        "(backend/), Frontend Web & tài nguyên 3D (frontend/), kịch bản cơ sở dữ liệu (database/), bộ kiểm thử tự động Selenium + TestNG (automation-test/) "
        "và thư mục tài liệu báo cáo (docs/). Cấu trúc cây thư mục thực tế như sau:"
    )

    tree_text = r'''CARIF/
├── backend/
│   ├── pom.xml
│   └── src/main/
│       ├── resources/
│       │   └── application.properties
│       └── java/com/carif/
│           ├── CarifBackendApplication.java
│           ├── config/
│           │   └── CarifDataInitializer.java
│           ├── controller/
│           │   ├── AdminDashboardController.java
│           │   ├── AdminSocController.java
│           │   ├── AppointmentController.java
│           │   ├── AuthController.java
│           │   └── PublicShowroomController.java
│           ├── entity/
│           │   ├── AfterSalesCareEntity.java, BrandEntity.java, Car3dConfigEntity.java
│           │   ├── CarModelEntity.java, CarVariantEntity.java, IpBlacklistEntity.java
│           │   ├── LeadOpportunityEntity.java, OrderEntity.java, QuotationEntity.java
│           │   ├── RoleEntity.java, SecurityEventEntity.java, TestDriveEntity.java
│           │   └── UserEntity.java, VehicleInventoryEntity.java (14 JPA Entities)
│           ├── repository/ (14 Spring Data JPA Repositories tương ứng)
│           ├── security/
│           │   ├── AuthTokenFilter.java, CustomAccessDeniedHandler.java
│           │   ├── CustomAuthenticationEntryPoint.java, HmacTokenService.java
│           │   └── SecurityConfig.java
│           ├── service/
│           │   ├── AppointmentEmailService.java, EmailOtpService.java
│           │   └── SocTelemetryService.java
│           └── util/
│               └── PhoneUtils.java
├── frontend/
│   ├── index.html, fleet.html, brands.html, brand_porsche.html, brand_bmw.html
│   ├── detail.html, configurator.html, consultation.html, services.html, about.html
│   ├── detail_porsche_{911_gt3,911_dakar,718,taycan,panamera,macan,cayenne}.html
│   ├── detail_bmw_{xm,m4,3,x7,m5,m2}.html
│   ├── login.html, register.html, signup.html, admin.html, 403.html
│   └── assets/
│       ├── css/style.css
│       ├── js/{app.js, auth.js, fleet.js, detail_i18n.js}
│       ├── images/{porsche,bmw,logo,showroom}/
│       └── models/{porsche/*.glb, bmw/*.glb}
├── database/
│   └── carif_mysql8.sql
├── automation-test/
│   ├── pom.xml, testng.xml
│   ├── src/test/java/com/carif/automation/
│   │   ├── CarifFullSystemTest.java
│   │   └── CarifShowroomTest.java
│   └── test-output/ (HTML Reports & screenshots/)
└── docs/
    └── generate_report.py'''
    add_code_block(doc, "Hình 3.1 – Sơ đồ cây thư mục mã nguồn thực tế dự án CAR:IF", tree_text)

    add_styled_table(
        doc,
        ["Package / Tệp Backend", "Nhiệm vụ & Trách nhiệm kỹ thuật"],
        [
            ["CarifBackendApplication.java", "Điểm khởi chạy Spring Boot ứng dụng carif-showroom-backend tại cổng 8080."],
            ["config/CarifDataInitializer.java", "CommandLineRunner tự đồng bộ 4 Role RBAC và 4 tài khoản mẫu mật khẩu BCrypt '123456' khi khởi động."],
            ["controller/AuthController.java", "Xử lý /api/auth/login, /google (GIS tokeninfo), /send-email-otp, /verify-email-otp, /reset-password, /register, /me, /me/phone, /report-403."],
            ["controller/AppointmentController.java", "Xử lý POST /api/appointments: chuẩn hóa +84, lưu test_drives + leads_opportunities + quotations, gọi gửi email báo giá."],
            ["controller/PublicShowroomController.java", "Cung cấp /api/public/health, /catalog (13 mẫu xe Porsche & BMW), /test-drives và /leads."],
            ["controller/AdminDashboardController.java", "Cung cấp API /api/admin/overview, /brands, /models, /inventory, CRM và điều phối dữ liệu MySQL cho admin.html."],
            ["controller/AdminSocController.java", "API đặc quyền SUPER_ADMIN: /api/admin/soc/overview, /events, khóa/mở khóa tài khoản Brute-Force & quản lý ip_blacklist WAF."],
            ["security/* (5 lớp)", "SecurityConfig (RBAC + BCrypt + CORS), AuthTokenFilter (WAF IP + Bearer HS256), HmacTokenService, CustomAccessDeniedHandler (log 403), EntryPoint."],
            ["service/* (3 dịch vụ)", "AppointmentEmailService (tính lăn bánh & gửi mail), EmailOtpService (OTP 6 số TTL 3 phút), SocTelemetryService (SIEM MITRE ATT&CK)."],
            ["util/PhoneUtils.java", "Chuẩn hóa SĐT Việt Nam (0xxx / 84xxx / +84xxx) sang chuẩn E.164 +84, từ chối số giả 0000000000."],
        ],
        col_widths_cm=[5.2, 10.8],
        font_size_pt=10.0,
    )
    add_caption(doc, "Bảng 3.1: Giải thích nhiệm vụ các package & tệp nguồn Backend Spring Boot")

    add_styled_table(
        doc,
        ["Mô-đun / Tệp Frontend & Test", "Nhiệm vụ & Trách nhiệm kỹ thuật"],
        [
            ["frontend/index.html & assets/js/app.js", "Trang chủ Showroom, tìm kiếm toàn cục (#globalSearchModal), Modal báo giá & đặt lịch đồng bộ 100% ảnh/giá xe."],
            ["frontend/fleet.html & assets/js/fleet.js", "Danh mục 13 siêu xe Porsche (7) & BMW (6), lọc theo hãng/phân khúc, sắp xếp và mở Modal thông số kỹ thuật."],
            ["brand_porsche.html, brand_bmw.html & 13 detail_*.html", "Trang di sản từng hãng và 13 trang chi tiết 360° kèm populateBrandModal / populatePorscheBrandModal chống lệch ảnh/giá."],
            ["login.html, register.html, signup.html & auth.js", "Quản lý JWT token/session, Google OAuth 2.0, gửi/xác thực Gmail OTP 6 chữ số, chuẩn hóa SĐT +84 và redirect theo Role."],
            ["admin.html & 403.html", "Cổng ERP/CRM/Kho VIN/SOC SIEM với Pre-Render RBAC Guard ở <head> tự động đẩy về 403.html khi không đủ quyền."],
            ["database/carif_mysql8.sql", "Migration cho phép users.phone NULL để hỗ trợ tài khoản Google OAuth và dọn dữ liệu số 0000000000."],
            ["automation-test/ (pom.xml, testng.xml, CarifFullSystemTest.java)", "Bộ kiểm thử Selenium WebDriver 4.25.0 + TestNG 7.10.2 gồm 6 nhóm test song song Chrome/Edge & chụp ảnh lỗi."],
        ],
        col_widths_cm=[5.5, 10.5],
        font_size_pt=10.0,
    )
    add_caption(doc, "Bảng 3.2: Giải thích nhiệm vụ các tệp giao diện Frontend, Database & Automation Test")

    add_h2(doc, "3.2. Cấu hình kết nối MySQL (HikariCP), Spring Security & JavaMailSender")
    add_body_p(
        doc,
        "Tệp backend/src/main/resources/application.properties quản lý toàn bộ tham số kết nối cơ sở dữ liệu MySQL 8.0, "
        "bể kết nối HikariCP mặc định của Spring Boot 3.3.4, ngưỡng khóa bảo mật SOC và máy chủ gửi Gmail SMTP. "
        "Trong báo cáo dưới đây, mật khẩu CSDL và App Password Gmail được ẩn dưới dạng biến bảo mật an toàn:"
    )

    app_props = r'''# =====================================================================
# CAR:IF SHOWROOM BACKEND - MYSQL 8.0 COMMUNITY EDITION CONFIGURATION
# =====================================================================
server.port=8080
spring.application.name=carif-showroom-backend

# MySQL 8.0 CE JDBC Connection (HikariCP Pool mặc định của Spring Boot 3.3.4)
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver
spring.datasource.url=jdbc:mysql://localhost:3306/car_showroom?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=Asia/Ho_Chi_Minh&characterEncoding=UTF-8
spring.datasource.username=root
spring.datasource.password=${MYSQL_PASSWORD:[MASKED_DB_PASSWORD]}

# JPA / Hibernate Settings
spring.jpa.hibernate.ddl-auto=none
spring.jpa.open-in-view=false
spring.jpa.show-sql=false
spring.jpa.properties.hibernate.dialect=org.hibernate.dialect.MySQLDialect
spring.jpa.properties.hibernate.format_sql=true
spring.jackson.time-zone=Asia/Ho_Chi_Minh

# CAR:IF Token Security & SOC Thresholds
carif.security.token-secret=${CARIF_TOKEN_SECRET:[HMAC_256_SECRET_KEY]}
carif.security.token-expiration-ms=86400000
carif.soc.max-failed-logins=5

# Gmail SMTP Configuration (JavaMailSender - Port 587 STARTTLS)
spring.mail.host=smtp.gmail.com
spring.mail.port=587
spring.mail.username=loctttd001471@gmail.com
spring.mail.password=${GMAIL_APP_PASSWORD:[16_CHAR_APP_PASSWORD]}
spring.mail.properties.mail.smtp.auth=true
spring.mail.properties.mail.smtp.starttls.enable=true
spring.mail.properties.mail.smtp.connectiontimeout=5000
spring.mail.properties.mail.smtp.timeout=5000
spring.mail.properties.mail.smtp.writetimeout=5000'''
    add_code_block(doc, "Đoạn mã 3.1 – Cấu hình cốt lõi trong backend/src/main/resources/application.properties", app_props)

    add_styled_table(
        doc,
        ["Nhóm cấu hình", "Tham số thực tế", "Phân tích ý nghĩa kỹ thuật"],
        [
            ["HikariCP & MySQL 8.0", "allowPublicKeyRetrieval=true, serverTimezone=Asia/Ho_Chi_Minh, characterEncoding=UTF-8",
             "Cho phép xác thực plugin caching_sha2_password của MySQL 8.0, đồng bộ múi giờ +07:00 và bảo toàn tiếng Việt UTF-8; Spring Boot 3.3.4 tự khởi tạo HikariDataSource (tối đa 10 kết nối mặc định, tự kiểm tra sống kết nối)."],
            ["JPA / Hibernate", "ddl-auto=none, open-in-view=false",
             "Bảo vệ schema car_showroom hiện hữu không bị Hibernate tự sửa đổi cấu trúc; tắt Open Session In View để đóng kết nối DB ngay sau tầng Service, tránh nghẽn connection pool."],
            ["Bảo mật JWT & SOC", "token-expiration-ms=86400000, max-failed-logins=5",
             "Token JWT có thời hạn 24 giờ; tài khoản tự động bị khóa (HTTP 423) và IP bị Auto-Ban nếu sai mật khẩu liên tiếp 5 lần."],
            ["JavaMailSender SMTP", "smtp.gmail.com:587, starttls.enable=true, timeout=5000ms",
             "Mã hóa đường truyền TLS khi gửi mã OTP 6 chữ số và email bảng tạm tính lăn bánh; giới hạn timeout 5 giây tránh treo luồng HTTP."],
        ],
        col_widths_cm=[3.6, 5.2, 7.2],
        font_size_pt=10.0,
    )
    add_caption(doc, "Bảng 3.3: Phân tích thông số cấu hình HikariCP, JPA, Security & Gmail SMTP")

    add_h2(doc, "3.3. Trích dẫn và phân tích chi tiết các đoạn mã cốt lõi")

    add_h3(doc, "3.3.1. Lớp bảo mật RBAC, JWT & Tường lửa WAF (SecurityConfig.java & AuthTokenFilter.java)")
    sec_code = r'''// SecurityConfig.java - Cấu hình Stateless RBAC & BCrypt(10)
@Bean
public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
    http
        .cors(cors -> cors.configurationSource(corsConfigurationSource()))
        .csrf(csrf -> csrf.disable())
        .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .exceptionHandling(ex -> ex
            .accessDeniedHandler(accessDeniedHandler)
            .authenticationEntryPoint(authenticationEntryPoint))
        .authorizeHttpRequests(auth -> auth
            .requestMatchers("/api/auth/**", "/api/public/**",
                             "/api/appointments", "/api/appointments/**").permitAll()
            .requestMatchers("/api/admin/soc/**", "/api/admin/users/**").hasRole("SUPER_ADMIN")
            .requestMatchers("/api/admin/inventory/**").hasAnyRole("SUPER_ADMIN", "INVENTORY_MANAGER")
            .requestMatchers(HttpMethod.POST, "/api/admin/brands/**")
                .hasAnyRole("SUPER_ADMIN", "INVENTORY_MANAGER")
            .requestMatchers("/api/admin/leads/**", "/api/admin/test-drives/**",
                             "/api/admin/quotations/**", "/api/admin/orders/**",
                             "/api/admin/customers/**", "/api/admin/after-sales/**")
                .hasAnyRole("SUPER_ADMIN", "SALES_CONSULTANT")
            .requestMatchers("/api/admin/overview", "/api/admin/models", "/api/admin/brands")
                .hasAnyRole("SUPER_ADMIN", "SALES_CONSULTANT", "INVENTORY_MANAGER")
            .requestMatchers("/api/admin/**").hasRole("SUPER_ADMIN")
            .anyRequest().permitAll())
        .addFilterBefore(authTokenFilter, UsernamePasswordAuthenticationFilter.class);
    return http.build();
}'''
    add_code_block(doc, "Đoạn mã 3.2 – Chuỗi lọc bảo mật RBAC trong SecurityConfig.java", sec_code)
    add_body_p(
        doc,
        "Phân tích luồng xử lý: Trước khi đi vào bộ định tuyến của Spring Security, mọi request đều đi qua AuthTokenFilter.doFilterInternal(). "
        "Bộ lọc này trích xuất IP nguồn qua SocTelemetryService.extractClientIp(request) (ưu tiên X-Forwarded-For), kiểm tra bảng ip_blacklist "
        "qua blacklistRepo.existsByIpAddressAndActiveTrue(ip) để chặn ngay với mã 403 WAF_IP_BLOCKED nếu IP nằm trong danh sách đen. "
        "Tiếp đó, nếu request mang tiêu đề Authorization: Bearer <token>, HmacTokenService.verifyAndDecode() xác minh chữ ký HMAC-SHA256 và hạn sử dụng exp, "
        "truy vấn lại UserEntity đang active và không bị khóa (isActive() && !isLocked()) rồi nạp quyền SimpleGrantedAuthority(\"ROLE_\" + roleCode) vào SecurityContextHolder. "
        "Nếu người dùng CUSTOMER cố gọi vào /api/admin/**, CustomAccessDeniedHandler sẽ tự động ghi nhận sự kiện FORBIDDEN_403 (MITRE T1078, threatScore=78) và trả JSON kèm redirectUrl=\"403.html\"."
    )

    add_h3(doc, "3.3.2. Xác thực Google OAuth 2.0, Brute-Force Lockout & Chuẩn hóa SĐT +84 (AuthController.java & PhoneUtils.java)")
    auth_code = r'''// PhoneUtils.java - Chuẩn hóa số điện thoại Việt Nam sang định dạng E.164 (+84)
private static final Pattern VN_PHONE_PATTERN =
        Pattern.compile("^(?:\\+?84|0)([35789]\\d{8}|2\\d{9})$");

public static String normalizeVietnamPhone(String rawPhone) {
    if (rawPhone == null || rawPhone.isBlank()) {
        throw new IllegalArgumentException("Vui lòng nhập số điện thoại Việt Nam hợp lệ.");
    }
    String compact = rawPhone.trim().replaceAll("[\\s.\\-()]+", "");
    if ("0000000000".equals(compact) || compact.matches("^(\\+?84|0)?0{6,}$")) {
        throw new IllegalArgumentException("Số điện thoại Việt Nam không hợp lệ.");
    }
    Matcher matcher = VN_PHONE_PATTERN.matcher(compact);
    if (!matcher.matches()) {
        throw new IllegalArgumentException("Số điện thoại Việt Nam không hợp lệ (VD: 0901234567 hoặc +84901234567).");
    }
    return "+84" + matcher.group(1);
}

// AuthController.java (Trích đoạn googleLogin - Tự động tạo CUSTOMER với phone = NULL)
if (isNewUser) {
    RoleEntity customerRole = roleRepo.findByCode("CUSTOMER")
            .or(() -> roleRepo.findById(1L))
            .orElseThrow(() -> new IllegalStateException("Role CUSTOMER not seeded"));
    UserEntity newUser = new UserEntity();
    newUser.setRole(customerRole);
    newUser.setFullName(googleName);
    newUser.setEmail(email);
    newUser.setPhone(null); // Không lưu số giả 0000000000 nhờ migration carif_mysql8.sql
    newUser.setPasswordHash("GOOGLE_OAUTH2");
    newUser.setTier("Standard Member");
    newUser.setActive(true);
    user = userRepo.save(newUser);
}'''
    add_code_block(doc, "Đoạn mã 3.3 – Chuẩn hóa SĐT +84 và tạo tài khoản Google OAuth không lưu số giả", auth_code)
    add_body_p(
        doc,
        "Phân tích luồng xử lý: Ở luồng đăng nhập truyền thống POST /api/auth/login, AuthController đối chiếu passwordEncoder.matches(). "
        "Mỗi lần sai mật khẩu sẽ tăng failedLoginAttempts; nếu chạm ngưỡng maxFailedLogins (5), thuộc tính locked được bật cùng lockedUntil = now + 30 phút, "
        "đồng thời gọi socService.autoBlacklistIp() và trả HTTP 423 Locked. Ở luồng POST /api/auth/google, Backend dùng RestTemplate gọi tới "
        "https://oauth2.googleapis.com/tokeninfo?id_token=..., đối chiếu nghiêm ngặt trường aud với GOOGLE_CLIENT_ID và email_verified == true. "
        "Nếu email chưa từng tồn tại, tài khoản mới được tạo tự động với quyền CUSTOMER và phone = null (tương thích ALTER TABLE users MODIFY COLUMN phone VARCHAR(20) NULL)."
    )

    add_h3(doc, "3.3.3. Nghiệp vụ Đặt lịch xem xe tại đại lý & Gửi Email Báo giá lăn bánh (AppointmentController.java & AppointmentEmailService.java)")
    appt_code = r'''// AppointmentController.java - Lưu đồng bộ 3 bảng MySQL & gửi Email VIP
String normalizedPhone = PhoneUtils.normalizeVietnamPhone(rawPhone);
CarModelEntity model = resolveCarModel(modelSlugReq, carNameReq);
UserEntity loggedUser = (auth != null && auth.getPrincipal() instanceof UserEntity u) ? u : null;
if (loggedUser != null && (loggedUser.getPhone() == null || loggedUser.getPhone().isBlank())) {
    loggedUser.setPhone(normalizedPhone); // Cập nhật SĐT thật cho tài khoản Google OAuth
    userRepo.save(loggedUser);
}
AppointmentEmailService.ShowroomInfo showroom = emailService.resolveShowroom(rawShowroom);
BigDecimal basePrice = defaultVariant != null ? defaultVariant.getPriceVnd() : new BigDecimal("10990000000");
AppointmentEmailService.RollingBreakdown rolling = emailService.calculateRollingBreakdown(basePrice, showroom);

// Lưu TestDriveEntity (LH-xxxxxx), LeadOpportunityEntity (stage=NEW) & QuotationEntity (BG-2026-xxxxxx)
TestDriveEntity savedAppointment = testDriveRepo.save(appointment);
LeadOpportunityEntity savedLead = leadRepo.save(lead);
QuotationEntity savedQuote = quotationRepo.save(q);

// Gửi Gmail HTML bảng tạm tính lăn bánh
AppointmentEmailService.EmailDispatchResult emailResult = emailService.sendDealerQuoteConfirmationEmail(
        customerEmail, customerName, normalizedPhone, model.getName(),
        variantName, bookingCode, quoteCode, appointmentDate, showroom, rolling);

// AppointmentEmailService.java - Công thức tính lăn bánh theo tỉnh/showroom
public RollingBreakdown calculateRollingBreakdown(BigDecimal basePriceVnd, ShowroomInfo showroom) {
    BigDecimal safeBase = basePriceVnd != null ? basePriceVnd : new BigDecimal("10990000000");
    BigDecimal regTax = safeBase.multiply(showroom.taxRate()).setScale(0, RoundingMode.HALF_UP); // HN 12%, HCM/DN 10%
    BigDecimal plateFee = showroom.plateFeeVnd(); // HN/HCM 20.000.000 đ, DN 1.000.000 đ
    BigDecimal otherFees = ROAD_AND_INSPECTION_FEE.add(MANDATORY_TNDS_FEE); // 2.160.000 + 480.000 = 2.640.000 đ
    BigDecimal grandTotal = safeBase.add(regTax).add(plateFee).add(otherFees);
    return new RollingBreakdown(safeBase, taxPercent, regTax, plateFee,
            ROAD_AND_INSPECTION_FEE, MANDATORY_TNDS_FEE, otherFees, grandTotal);
}'''
    add_code_block(doc, "Đoạn mã 3.4 – Xử lý đặt lịch hẹn & tính báo giá lăn bánh trong AppointmentController & AppointmentEmailService", appt_code)
    add_body_p(
        doc,
        "Phân tích luồng xử lý: Khi khách hàng gửi yêu cầu từ bất kỳ trang Showroom nào, AppointmentController giải quyết xung đột tên/slug xe qua resolveCarModel() "
        "để lấy chính xác 1 trong 13 mẫu Porsche/BMW. Tiếp đó AppointmentEmailService.resolveShowroom() ánh xạ chi nhánh đại lý được chọn sang mức thuế trước bạ "
        "và lệ phí biển số theo quy định Việt Nam (Hà Nội: 12% + 20 triệu; TP.HCM: 10% + 20 triệu; Đà Nẵng: 10% + 1 triệu). Toàn bộ 3 thực thể TestDriveEntity, "
        "LeadOpportunityEntity và QuotationEntity được lưu đồng bộ xuống MySQL, sau đó MimeMessage HTML mang thương hiệu CAR:IF được phát qua Gmail SMTP và ghi log vào security_events."
    )

    add_h3(doc, "3.3.4. Giao tiếp Frontend API Fetch & Đồng bộ Modal chống lệch dữ liệu (auth.js & app.js)")
    fe_code = r'''// frontend/assets/js/auth.js - Gọi API đặt lịch báo giá & đồng bộ session phone
async function submitDealerAppointment(payload) {
  const p = payload || {};
  const customerName = String(p.customerName || p.fullName || '').trim();
  const customerEmail = String(p.customerEmail || p.email || '').trim().toLowerCase();
  const normalizedPhone = normalizeVietnamPhone(p.customerPhone || p.phone);
  const headers = { 'Content-Type': 'application/json' };
  const token = getToken();
  if (token) headers['Authorization'] = `Bearer ${token}`;

  const res = await fetch(`${API_BASE}/appointments`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      carName: String(p.carName || '').trim(),
      modelSlug: String(p.modelSlug || '').trim(),
      customerName,
      customerPhone: normalizedPhone,
      customerEmail,
      appointmentDate: String(p.appointmentDate || '').trim(),
      showroom: String(p.showroom || 'CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh').trim(),
      notes: String(p.notes || '').trim()
    })
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.message || 'Không thể gửi yêu cầu báo giá.');
  const current = getLoggedInUser();
  if (current && (!current.phone || current.phone === '0000000000')) {
    setLoggedInUser({ ...current, phone: data.customerPhone || normalizedPhone });
  }
  return data;
}'''
    add_code_block(doc, "Đoạn mã 3.5 – Hàm submitDealerAppointment() kết nối Fetch API trong frontend/assets/js/auth.js", fe_code)
    add_body_p(
        doc,
        "Phân tích luồng xử lý: Trước khi gọi fetch(), CarifAuth.submitDealerAppointment() kiểm tra và chuẩn hóa ngay SĐT sang +84 ở phía client, "
        "tự động đính kèm Bearer token nếu khách đã đăng nhập để Backend gắn user_id và cập nhật cột phone nếu đang trống. Ở tầng hiển thị Modal, "
        "các hàm syncConsultPreviewCard() (app.js), populateBrandModal() (brand_bmw.html) và populatePorscheBrandModal() (brand_porsche.html) "
        "luôn cập nhật đồng thời ảnh, hãng xe, thông số, giá niêm yết và đường dẫn 360° theo đúng khóa xe được chọn, chấm dứt triệt để lỗi lệch ảnh/giá trước đây."
    )


def _build_chapter_4(doc: Document):
    add_chapter_title(doc, "CHƯƠNG IV: KIỂM THỬ HỆ THỐNG (TESTING)", page_break_before=True)

    add_h2(doc, "4.1. Kiểm thử thủ công (Manual Testing)")
    add_body_p(
        doc,
        "Quá trình kiểm thử thủ công được thực hiện trực tiếp trên cặp trình duyệt Google Chrome và Microsoft Edge kết nối Backend Spring Boot "
        "(http://localhost:8080) và MySQL 8.0 car_showroom. Các kịch bản tập trung vào 4 luồng nghiệp vụ trọng yếu: Đăng ký & OTP Gmail, "
        "Đăng nhập & RBAC, Lọc danh mục xe Porsche & BMW / đồng bộ Modal và Đặt lịch xem xe + Báo giá lăn bánh."
    )

    add_h3(doc, "4.1.1. Bảng Test Case: Đăng ký tài khoản, Gmail OTP & Google OAuth")
    tc_reg = [
        ["TC_REG_01", "Kiểm tra Email sai định dạng khi gửi OTP", "Email: 'email-sai-dinh-dang' tại signup.html", "Nhập email sai -> Bấm nút 'Gửi mã OTP' (#btnSendOtp).", "Hiển thị lỗi #signupAlert yêu cầu nhập Email hợp lệ; #otpVerificationBox giữ ẩn; #btnSubmit disabled.", "PASS"],
        ["TC_REG_02", "Kiểm tra SĐT không hợp lệ (toàn số 0 / quá ngắn)", "SĐT: '0000000000' hoặc '123'", "Nhập SĐT vào #signupPhone, gọi kiểm tra PhoneUtils / submit.", "Hệ thống từ chối và báo 'Số điện thoại Việt Nam không hợp lệ'.", "PASS"],
        ["TC_REG_03", "Kiểm tra thanh đo độ mạnh mật khẩu yếu (< 8 ký tự)", "Mật khẩu: '1234567'", "Nhập vào #signupPassword.", "#strengthLabel hiển thị 'Yếu', tiêu chí #critLength ('Tối thiểu 8 ký tự') không chuyển xanh.", "PASS"],
        ["TC_REG_04", "Gửi mã OTP 6 chữ số tới Gmail hợp lệ", "Email hợp lệ: 'vip.carif@gmail.com' chưa tồn tại DB", "Nhập email hợp lệ -> Bấm #btnSendOtp.", "API /api/auth/send-email-otp trả 200 OK; mở #otpVerificationBox, bộ đếm ngược 60s, nhận mail HTML OTP (3 phút).", "PASS"],
        ["TC_REG_05", "Xác thực sai mã OTP hoặc chưa verify OTP", "OTP: '999999'", "Nhập sai OTP -> Bấm #btnVerifyOtp.", "Hiển thị lỗi #otpInlineMsg 'Mã OTP 6 chữ số không chính xác'; nút 'Đăng ký ngay' giữ khóa disabled.", "PASS"],
        ["TC_REG_06", "Đăng ký thành công sau khi verify OTP & chuẩn hóa +84", "OTP đúng từ Gmail; SĐT '0901234567'; Pass 'CarifVip@2026'", "Xác thực OTP -> Bấm #btnSubmit.", "Tạo user mới trong MySQL users (role_id=1 CUSTOMER, phone='+84901234567', password_hash BCrypt) & đăng nhập ngay.", "PASS"],
    ]
    add_styled_table(
        doc,
        ["ID", "Tình huống kiểm thử", "Dữ liệu đầu vào", "Các bước thực hiện", "Kết quả mong đợi", "Trạng thái"],
        tc_reg,
        col_widths_cm=[1.7, 2.8, 2.6, 2.8, 4.7, 1.4],
        font_size_pt=9.0,
    )
    add_caption(doc, "Bảng 4.1: Kịch bản kiểm thử thủ công – Đăng ký tài khoản & Xác thực Gmail OTP")

    add_h3(doc, "4.1.2. Bảng Test Case: Đăng nhập đa vai trò & Phân quyền RBAC (403)")
    tc_auth = [
        ["TC_AUTH_01", "Đăng nhập Super Admin hợp lệ", "admin.soc@carif.vn / 123456", "Mở login.html -> Nhập thông tin -> Bấm Log In.", "Trả HTTP 200 + JWT HS256; chuyển hướng admin.html; hiển thị đủ 13 tab gồm SOC SIEM & Users.", "PASS"],
        ["TC_AUTH_02", "Đăng nhập Sales Consultant & Inventory Manager", "sales@carif.vn & warehouse@carif.vn / 123456", "Đăng nhập từng tài khoản tại login.html.", "Chuyển hướng admin.html; Sales chỉ thấy tab CRM, Inventory chỉ thấy tab Kho VIN & 3D.", "PASS"],
        ["TC_AUTH_03", "Đăng nhập Khách hàng VIP (CUSTOMER)", "customer@carif.vn / 123456", "Đăng nhập tại login.html.", "Lưu JWT token; chuyển hướng về index.html và hiển thị menu tài khoản VIP.", "PASS"],
        ["TC_AUTH_04", "Chống Brute-Force: sai mật khẩu 5 lần liên tiếp", "customer@carif.vn / pass sai (5 lần)", "Gửi POST /api/auth/login sai 5 lần.", "Lần 1–4 trả 401 kèm bộ đếm (X/5); lần 5 trả 423 Locked, users.is_locked=1, ghi ACCOUNT_LOCKED vào security_events.", "PASS"],
        ["TC_AUTH_05", "Chặn Khách vãng lai & CUSTOMER vào admin.html", "Chưa login hoặc đang login customer@carif.vn", "Gõ trực tiếp URL .../frontend/admin.html.", "Inline RBAC Guard kích hoạt ngay, báo /api/auth/report-403 và chuyển hướng sang 403.html.", "PASS"],
        ["TC_AUTH_06", "Chặn gọi trái tuyến API /api/admin/soc/** bằng token SALES", "Bearer JWT của sales@carif.vn", "Gọi GET /api/admin/soc/overview.", "Spring Security chặn HTTP 403 qua CustomAccessDeniedHandler và ghi log FORBIDDEN_403 (MITRE T1078).", "PASS"],
    ]
    add_styled_table(
        doc,
        ["ID", "Tình huống kiểm thử", "Dữ liệu đầu vào", "Các bước thực hiện", "Kết quả mong đợi", "Trạng thái"],
        tc_auth,
        col_widths_cm=[1.7, 2.8, 2.6, 2.8, 4.7, 1.4],
        font_size_pt=9.0,
    )
    add_caption(doc, "Bảng 4.2: Kịch bản kiểm thử thủ công – Đăng nhập đa vai trò & Phân quyền RBAC")

    add_h3(doc, "4.1.3. Bảng Test Case: Tìm kiếm, Lọc xe Porsche & BMW và Đồng bộ Modal")
    tc_cat = [
        ["TC_CAT_01", "Tìm kiếm toàn cục trên Header trang chủ", "Từ khóa: 'BMW XM' và 'GT3'", "Bấm nút Search -> Nhập từ khóa vào #globalHeaderSearchInput.", "Danh sách #globalHeaderSearchResults lọc chính xác mẫu xe tương ứng kèm giá và link trang detail.", "PASS"],
        ["TC_CAT_02", "Lọc danh mục hãng Porsche trên fleet.html", "Bộ lọc: data-filter='porsche'", "Mở fleet.html -> Bấm nút 'Mục Porsche (7)'.", "Hiển thị đủ 7 mẫu Porsche (911 GT3, Dakar, 718, Taycan, Panamera, Macan, Cayenne); badge báo 7 mẫu.", "PASS"],
        ["TC_CAT_03", "Lọc danh mục hãng BMW trên fleet.html", "Bộ lọc: data-filter='bmw'", "Mở fleet.html -> Bấm nút 'Mục BMW (6)'.", "Hiển thị đủ 6 mẫu BMW (XM 2026, M4, 330i, X7, M5, M2); badge báo 6 mẫu.", "PASS"],
        ["TC_CAT_04", "Kiểm tra đồng bộ Modal BMW XM (2026) không bị lệch sang M4", "Thẻ BMW XM (2026) trên index.html & brand_bmw.html", "Bấm nút 'Báo Giá & Xem Xe' trên thẻ BMW XM.", "Modal hiển thị đúng ảnh bmw_xm_label_red.png, tên 'BMW XM (2026)' và giá '10.990.000.000 đ'.", "PASS"],
        ["TC_CAT_05", "Kiểm tra đồng bộ Modal Porsche 911 Dakar trên brand_porsche.html", "Thẻ Porsche 911 Dakar", "Bấm nút 'Báo Giá & Xem Xe' trên thẻ 911 Dakar.", "Modal hiển thị đúng ảnh Porsche-911-Dakar.png, giá '16.290.000.000 đ' và link detail_porsche_911_dakar.html.", "PASS"],
    ]
    add_styled_table(
        doc,
        ["ID", "Tình huống kiểm thử", "Dữ liệu đầu vào", "Các bước thực hiện", "Kết quả mong đợi", "Trạng thái"],
        tc_cat,
        col_widths_cm=[1.7, 2.8, 2.6, 2.8, 4.7, 1.4],
        font_size_pt=9.0,
    )
    add_caption(doc, "Bảng 4.3: Kịch bản kiểm thử thủ công – Tìm kiếm, Lọc xe Porsche & BMW & Đồng bộ Modal")

    add_h3(doc, "4.1.4. Bảng Test Case: Đặt lịch xem xe tại đại lý & Báo giá đồng bộ MySQL")
    tc_book = [
        ["TC_BOOK_01", "Khách vãng lai gửi yêu cầu Báo giá & Xem xe tại Đà Nẵng", "BMW XM (2026), SĐT '0905123456', Showroom Đà Nẵng", "Điền đầy đủ Modal #consultationModal -> Bấm Gửi.", "API trả HTTP 201 Created; SĐT chuẩn hóa +84905123456; tạo bản ghi tại test_drives, leads_opportunities & quotations.", "PASS"],
        ["TC_BOOK_02", "Tài khoản Google thiếu SĐT đặt lịch xem xe", "User Google (phone=NULL) nhập SĐT '0912345678'", "Mở Modal -> Thấy #consultPhonePrompt nhắc -> Nhập SĐT thật & gửi.", "Backend cập nhật luôn users.phone = '+84912345678' và lưu lịch hẹn thành công.", "PASS"],
        ["TC_BOOK_03", "Kiểm tra công thức tính thuế trước bạ Hà Nội (12%) so với Đà Nẵng (10%)", "Porsche 911 GT3 (17.99 tỷ) chọn 'CAR:IF Hà Nội – Tràng Tiền'", "Gửi yêu cầu với Showroom Hà Nội.", "rollingSummary tính trước bạ 12% (2.158.800.000 đ), phí biển 20.000.000 đ, đăng kiểm+TNDS 2.640.000 đ.", "PASS"],
        ["TC_BOOK_04", "Xác nhận Email HTML bảng báo giá gửi tới Gmail khách", "Email nhận báo giá hợp lệ + SMTP cấu hình", "Kiểm tra hộp thư đến của khách sau TC_BOOK_01.", "Nhận email tiêu đề '[CAR:IF] Xác Nhận Lịch Hẹn Xem Xe & Báo Giá Lăn Bánh' hiển thị đủ mã LH-xxx, BG-xxx và 5 dòng chi phí.", "PASS"],
        ["TC_BOOK_05", "Đồng bộ ngay lập tức lên cổng CRM admin.html", "Đăng nhập admin.soc@carif.vn", "Mở tab 'Lịch Hẹn Lái Thử & Hỗ Trợ' (#view-testdrive), lọc theo Đà Nẵng.", "Hiển thị ngay dòng lịch hẹn mới kèm mã LH-xxxxxx, SĐT +84, Email khách và trạng thái PENDING.", "PASS"],
    ]
    add_styled_table(
        doc,
        ["ID", "Tình huống kiểm thử", "Dữ liệu đầu vào", "Các bước thực hiện", "Kết quả mong đợi", "Trạng thái"],
        tc_book,
        col_widths_cm=[1.7, 2.8, 2.6, 2.8, 4.7, 1.4],
        font_size_pt=9.0,
    )
    add_caption(doc, "Bảng 4.4: Kịch bản kiểm thử thủ công – Đặt lịch xem xe tại đại lý & Báo giá đồng bộ MySQL")

    add_h2(doc, "4.2. Kiểm thử tự động (Selenium WebDriver 4.25.0 & TestNG 7.10.2)")
    add_body_p(
        doc,
        "Bộ kiểm thử tự động trong automation-test/ được thiết kế chuẩn kiến thức môn học AISOF309 (Bài 5 & Bài 6), "
        "tổ chức xoay quanh lớp CarifFullSystemTest.java với 6 Test Groups chạy song song đa trình duyệt Chrome & Microsoft Edge:"
    )
    add_bullet_p(doc, "1. Định vị phần tử (Locator Strategy – ID, CSS Selector & XPath): ",
                 "Sử dụng linh hoạt By.id() cho form điều khiển (#loginIdentifier, #consultPreviewTitle, #signupOtpCode), By.cssSelector() cho danh mục và bảng (.fleet-filter-btn[data-filter='porsche'], #navTabs button[data-tab='soc']), và XPath trục quan hệ để chọn đúng nút theo ngữ cảnh thẻ xe mà không bị nhầm lẫn giữa các card.")
    add_bullet_p(doc, "2. Kiểm thử hướng dữ liệu (Data-Driven Testing với @DataProvider): ",
                 "Tách biệt dữ liệu biên khỏi logic test qua 2 DataProvider là registerBoundaryCases (4 bộ test email sai, SĐT 0000000000/123, mật khẩu < 8 ký tự) và loginMultiRoleCases (5 bộ test cho cả 4 vai trò RBAC + 1 ca sai mật khẩu).")
    add_bullet_p(doc, "3. Phân nhóm (Test Groups), Cross-Browser & Chạy song song (Parallel Execution): ",
                 "File testng.xml cấu hình parallel=\"tests\" thread-count=\"2\" chia 2 luồng Chrome_Tests và Edge_Tests (@Parameters(\"browser\")). CarifFullSystemTest dùng ThreadLocal<WebDriver> và ThreadLocal<WebDriverWait> đảm bảo mỗi luồng có phiên trình duyệt độc lập tuyệt đối, kèm WebDriverWait tường minh và kỹ thuật typeClean() gỡ thuộc tính readonly trên signup.html.")
    add_bullet_p(doc, "4. Tự động chụp ảnh lỗi (TakesScreenshot) & Báo cáo TestNG HTML: ",
                 "Phương thức @AfterMethod(alwaysRun = true) captureScreenshotOnFailure(ITestResult result) tự động chụp màn hình vào automation-test/test-output/screenshots/<method>_<browser>_<timestamp>.png khi test FAIL và nhúng link trực tiếp vào báo cáo HTML.")

    add_styled_table(
        doc,
        ["Test Group", "Phương thức kiểm thử chính", "Kỹ thuật TestNG / Selenium áp dụng"],
        [
            ["showroom", "testShowroomCatalogFilterAndModalSync()", "CSS Selector, XPath trục thẻ xe, Explicit Wait đối chiếu Tên & Giá Modal (BMW XM & Porsche 911 GT3) + test lọc fleet.html."],
            ["booking", "testDealerQuoteAndViewingAppointment()", "Select dropdown Showroom, JS set input date, submit POST /api/appointments, kiểm tra đóng Modal & Toast thành công."],
            ["register", "testRegisterValidationBoundaryCases() & testRegisterSendEmailOtpShowsInputAndCountdown()", "@DataProvider 4 ca biên + gỡ readonly onfocus trong typeClean() + xác nhận khung OTP 6 số & đồng hồ đếm ngược."],
            ["auth", "testMultiRoleLoginDataDriven()", "@DataProvider 5 bộ dữ liệu cho 4 Role RBAC + tài khoản sai; kiểm tra URL điều hướng, JWT localStorage & #socLockAlert."],
            ["admin", "testAdminPortalTabsAndDataSync()", "Đăng nhập Super Admin, chuyển 4 nhóm tab (customers, testdrive/quotes, inventory, soc) xác nhận dữ liệu MySQL & đơn Group 2."],
            ["security", "testGuestBlockedFromAdminPortal() & testCustomerBlockedFromAdminRbac()", "Kiểm tra RBAC Guard đá cả Guest và CUSTOMER về 403.html / login.html khi truy cập trực tiếp admin.html."],
        ],
        col_widths_cm=[2.2, 5.4, 8.4],
        font_size_pt=9.5,
    )
    add_caption(doc, "Bảng 4.5: Tổng hợp 6 Test Groups trong bộ kiểm thử tự động CarifFullSystemTest")

    sel_code = r'''// CarifFullSystemTest.java - Trích dẫn Cross-Browser ThreadLocal, XPath Modal & TakesScreenshot
@Parameters({"browser"})
@BeforeClass(alwaysRun = true)
public void setUp(@Optional("chrome") String browser) {
    String target = browser.trim().toLowerCase(Locale.ROOT);
    WebDriver driver = "edge".equals(target)
            ? new EdgeDriver(new EdgeOptions().addArguments("--start-maximized", "--remote-allow-origins=*"))
            : new ChromeDriver(new ChromeOptions().addArguments("--start-maximized", "--remote-allow-origins=*"));
    driver.manage().timeouts().implicitlyWait(Duration.ZERO);
    DRIVER_TL.set(driver);
    WAIT_TL.set(new WebDriverWait(driver, Duration.ofSeconds(15)));
    BROWSER_TL.set(target);
}

@AfterMethod(alwaysRun = true)
public void captureScreenshotOnFailure(ITestResult result) {
    if (result != null && result.getStatus() == ITestResult.FAILURE && DRIVER_TL.get() != null) {
        Files.createDirectories(SCREENSHOT_DIR);
        String fileName = result.getMethod().getMethodName() + "_" + BROWSER_TL.get() + ".png";
        File src = ((TakesScreenshot) DRIVER_TL.get()).getScreenshotAs(OutputType.FILE);
        Files.copy(src.toPath(), SCREENSHOT_DIR.resolve(fileName), StandardCopyOption.REPLACE_EXISTING);
    }
}

// Trích XPath đối chiếu thẻ xe & Modal trong Group "showroom"
By quoteBtnBy = By.xpath("//div[contains(@class,'fleet-card')][.//h3[contains(normalize-space(),'"
        + carKeyword + "')]]//button[contains(normalize-space(),'Báo Giá & Xem Xe')]");'''
    add_code_block(doc, "Hình 4.1 – Trích dẫn mã nguồn Cross-Browser, XPath & TakesScreenshot trong CarifFullSystemTest.java", sel_code)

    testng_code = r'''<!-- automation-test/testng.xml - Cấu hình chạy song song 6 nhóm trên Chrome & Edge -->
<suite name="CARIF_AISOF309_Suite" parallel="tests" thread-count="2" verbose="2">
    <listeners>
        <listener class-name="org.testng.reporters.EmailableReporter2" />
        <listener class-name="org.testng.reporters.XMLReporter" />
    </listeners>
    <test name="Chrome_Tests">
        <parameter name="browser" value="chrome" />
        <groups><run>
            <include name="showroom"/><include name="booking"/><include name="register"/>
            <include name="auth"/><include name="admin"/><include name="security"/>
        </run></groups>
        <classes><class name="com.carif.automation.CarifFullSystemTest" /></classes>
    </test>
    <test name="Edge_Tests">
        <parameter name="browser" value="edge" />
        <groups><run>
            <include name="showroom"/><include name="booking"/><include name="register"/>
            <include name="auth"/><include name="admin"/><include name="security"/>
        </run></groups>
        <classes><class name="com.carif.automation.CarifFullSystemTest" /></classes>
    </test>
</suite>'''
    add_code_block(doc, "Đoạn mã 4.1 – Cấu hình chạy song song 2 trình duyệt & xuất báo cáo HTML trong testng.xml", testng_code)


def _build_chapter_5(doc: Document):
    add_chapter_title(doc, "CHƯƠNG V: TRIỂN KHAI VÀ VẬN HÀNH HỆ THỐNG", page_break_before=True)

    add_h2(doc, "5.1. Đóng gói ứng dụng Backend Spring Boot (.jar) bằng Maven")
    add_body_p(
        doc,
        "Mô-đun backend/ đã tích hợp sẵn spring-boot-maven-plugin trong tệp backend/pom.xml cho phép đóng gói toàn bộ mã nguồn Java 21, "
        "thư viện Spring Boot 3.3.4 và Tomcat nhúng thành một tệp thực thi duy nhất (Executable Fat JAR). Trên môi trường Production, "
        "tuyệt đối không lưu mật khẩu CSDL hay Gmail App Password dạng plain-text trong tệp cấu hình mà truyền qua biến môi trường hệ điều hành:"
    )
    mvn_code = r'''# 1. Di chuyển vào thư mục backend và build tệp JAR Production
cd backend
mvn clean package -DskipTests

# Tệp đầu ra: target/carif-showroom-backend-1.0.0.jar
# 2. Chạy kiểm thử nhanh với biến môi trường bảo mật
java -Xms512m -Xmx1024m -jar target/carif-showroom-backend-1.0.0.jar \
  --spring.datasource.password="$MYSQL_PROD_PASS" \
  --carif.security.token-secret="$CARIF_JWT_SECRET" \
  --spring.mail.username="$CARIF_GMAIL_USER" \
  --spring.mail.password="$CARIF_GMAIL_APP_PASS"'''
    add_code_block(doc, "Đoạn mã 5.1 – Lệnh đóng gói và khởi chạy tệp JAR Production", mvn_code)

    add_h2(doc, "5.2. Cấu hình Cơ sở dữ liệu MySQL 8.0 Production")
    add_body_p(
        doc,
        "Trước khi đưa ứng dụng vào vận hành chính thức, quản trị viên cần khởi tạo cơ sở dữ liệu car_showroom với bộ ký tự chuẩn utf8mb4_unicode_ci, "
        "tạo tài khoản ứng dụng chuyên biệt (theo nguyên lý đặc quyền tối thiểu – không dùng tài khoản root ở Production), thực thi tập lệnh migration "
        "database/carif_mysql8.sql và thiết lập tác vụ cron sao lưu tự động hàng đêm lúc 02:00 sáng:"
    )
    sql_prod = r'''-- Tạo database và user chuyên biệt cho Production trên MySQL 8.0
CREATE DATABASE IF NOT EXISTS car_showroom CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS 'carif_app'@'127.0.0.1' IDENTIFIED BY 'Strong_Prod_Pass_2026!';
GRANT SELECT, INSERT, UPDATE, DELETE ON car_showroom.* TO 'carif_app'@'127.0.0.1';
FLUSH PRIVILEGES;

-- Thực thi migration chuẩn hóa cột phone NULL cho Google OAuth
SOURCE /opt/carif/database/carif_mysql8.sql;

-- Lệnh cron backup hàng ngày (crontab -e):
# 0 2 * * * mysqldump -u carif_app -p'Strong_Prod_Pass_2026!' car_showroom | gzip > /var/backups/carif/car_showroom_$(date +\%F).sql.gz'''
    add_code_block(doc, "Đoạn mã 5.2 – Thiết lập MySQL 8.0 Production & Lịch sao lưu định kỳ", sql_prod)

    add_h2(doc, "5.3. Thiết lập Reverse Proxy Nginx, SSL & Tường lửa UFW")
    add_body_p(
        doc,
        "Để phục vụ đồng thời giao diện tĩnh (HTML/CSS/JS, hình ảnh độ phân giải cao và mô hình 3D .glb dung lượng lớn) và chuyển tiếp API "
        "về Spring Boot cổng 8080 trên cùng một tên miền (tránh lỗi CORS và tối ưu nén Gzip/Cache), hệ thống sử dụng Nginx làm Reverse Proxy. "
        "Song song đó, tường lửa UFW (Uncomplicated Firewall) khóa toàn bộ truy cập trực tiếp từ ngoài Internet vào cổng 8080 (Tomcat) và 3306 (MySQL):"
    )
    nginx_code = r'''# /etc/nginx/sites-available/carif.conf
server {
    listen 80;
    server_name carif.vn www.carif.vn;
    root /opt/carif/frontend;
    index index.html;

    # Nén tài nguyên tĩnh & cache mô hình 3D .glb / hình ảnh
    gzip on;
    gzip_types text/css application/javascript application/json model/gltf-binary;
    location ~* \.(glb|png|jpg|svg|webp)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # Chuyển tiếp toàn bộ REST API sang Spring Boot (localhost:8080)
    location /api/ {
        proxy_pass http://127.0.0.1:8080/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}

# Cấu hình tường lửa UFW & chứng chỉ SSL Certbot:
# sudo ufw allow 22/tcp && sudo ufw allow 80/tcp && sudo ufw allow 443/tcp
# sudo ufw deny 8080/tcp && sudo ufw deny 3306/tcp && sudo ufw enable
# sudo certbot --nginx -d carif.vn -d www.carif.vn'''
    add_code_block(doc, "Đoạn mã 5.3 – Cấu hình Reverse Proxy Nginx & Tường lửa UFW", nginx_code)
    add_body_p(
        doc,
        "Lưu ý kỹ thuật quan trọng: Cấu hình header X-Forwarded-For và X-Real-IP trong Nginx kết hợp trực tiếp với hàm SocTelemetryService.extractClientIp() "
        "của CAR:IF để SOC SIEM ghi nhận đúng địa chỉ IP thật của khách hàng hoặc kẻ tấn công thay vì ghi nhầm địa chỉ 127.0.0.1 của Nginx."
    )

    add_h2(doc, "5.4. Quản lý tiến trình dịch vụ bằng Linux systemd")
    add_body_p(
        doc,
        "Để Backend Spring Boot tự động khởi động cùng hệ điều hành và tự khởi động lại nếu gặp sự cố bất ngờ, dịch vụ được đăng ký thành một systemd unit tại /etc/systemd/system/carif-backend.service:"
    )
    systemd_code = r'''[Unit]
Description=CAR:IF Exclusive Showroom Spring Boot Backend
After=syslog.target network.target mysql.service

[Service]
User=carif
WorkingDirectory=/opt/carif/backend
EnvironmentFile=/etc/carif/carif.env
ExecStart=/usr/bin/java -Xms512m -Xmx1024m -jar /opt/carif/backend/carif-showroom-backend-1.0.0.jar
SuccessExitStatus=143
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target

# Lệnh kích hoạt & theo dõi log thời gian thực:
# sudo systemctl daemon-reload && sudo systemctl enable --now carif-backend
# sudo journalctl -u carif-backend -f'''
    add_code_block(doc, "Đoạn mã 5.4 – Tệp cấu hình dịch vụ systemd carif-backend.service", systemd_code)


def _build_chapter_6(doc: Document):
    add_chapter_title(doc, "CHƯƠNG VI: HẠN CHẾ, HƯỚNG PHÁT TRIỂN & KẾT LUẬN", page_break_before=True)

    add_h2(doc, "6.1. Hạn chế hiện tại của hệ thống")
    add_body_p(
        doc,
        "Mặc dù hệ thống CAR:IF đã giải quyết trọn vẹn các bài toán cốt lõi từ trưng bày xe 3D, đặt lịch báo giá lăn bánh qua Gmail, "
        "phân quyền RBAC 4 vai trò đến kiểm thử tự động Selenium, sản phẩm vẫn còn một số điểm giới hạn cần tiếp tục cải tiến khi mở rộng quy mô doanh nghiệp:"
    )
    add_bullet_p(doc, "1. Lưu trữ OTP tạm trên bộ nhớ RAM (ConcurrentHashMap): ", "Lớp EmailOtpService hiện lưu các mã OTP 6 chữ số trong ConcurrentHashMap nội bộ của JVM. Nếu hệ thống triển khai đa máy chủ (Horizontal Scaling sau Load Balancer), cần chuyển kho lưu OTP sang Redis phân tán.")
    add_bullet_p(doc, "2. Chưa tích hợp cổng thanh toán trực tuyến thực tế (VNPay / MoMo / VietQR): ", "Chức năng ghi nhận tiền cọc trong admin.html hiện dừng ở mức tạo hợp đồng và nhập mã tham chiếu giao dịch thủ công, chưa kết nối webhook xác nhận chuyển khoản tức thì từ ngân hàng.")
    add_bullet_p(doc, "3. Chưa kết nối tổng đài SMS Brandname thực tế: ", "Mặc dù PhoneUtils và database/carif_mysql8.sql đã chuẩn hóa toàn bộ SĐT khách hàng sang chuẩn quốc tế E.164 (+84) sẵn sàng cho SMS Gateway, hệ thống hiện mới gửi thông báo xác nhận qua kênh Gmail SMTP.")
    add_bullet_p(doc, "4. Cập nhật cảnh báo SOC SIEM theo cơ chế Polling: ", "Bảng điều khiển SOC trên admin.html tải dữ liệu qua REST API định kỳ/thủ công, chưa đẩy cảnh báo tấn công CRITICAL tức thời qua WebSocket/STOMP.")
    add_bullet_p(doc, "5. Tệp SQL khởi tạo tách rời: ", "Tệp database/carif_mysql8.sql hiện lưu câu lệnh migration chuẩn hóa phone NULL; khi triển khai sang máy chủ mới hoàn toàn cần kết hợp xuất kèm bộ full schema DDL và seed catalog 13 mẫu xe.")

    add_h2(doc, "6.2. Hướng phát triển tương lai")
    add_body_p(
        doc,
        "Trên nền tảng kiến trúc Layered MVC và bộ dữ liệu chuẩn đã xây dựng, nhóm đề xuất 4 định hướng phát triển đột phá cho các phiên bản tiếp theo:"
    )
    add_bullet_p(doc, "Nâng cấp Studio 3D WebGL & Thực tế ảo tăng cường (AR): ", "Áp dụng nén lưới Draco cho 15 tệp mô hình .glb nhằm giảm 60% thời gian tải trang, đồng thời bật chế độ AR của <model-viewer> cho phép khách VIP đặt mô hình xe Porsche 911 GT3 hoặc BMW XM kích thước thật ngay tại gara nhà mình qua điện thoại.")
    add_bullet_p(doc, "Phát triển ứng dụng Mobile App (Flutter) cho Khách VIP & Sales: ", "Xây dựng ứng dụng di động kết nối chung Backend Spring Boot JWT hiện có: khách hàng nhận thông báo bảo dưỡng (after_sales_care) và mã QR check-in lịch hẹn xem xe; Sales quét QR tại Showroom để tiếp đón tức thì.")
    add_bullet_p(doc, "Tích hợp Trợ lý AI Concierge (Gemini API): ", "Đưa chatbot AI am hiểu sâu thông số 13 dòng xe Porsche & BMW vào website để tự động so sánh xe, tư vấn gói vay tài chính 85% theo thu nhập và tóm tắt nguyên nhân các sự cố an ninh MITRE ATT&CK trên SOC SIEM.")
    add_bullet_p(doc, "Container hóa Docker Compose & CI/CD GitHub Actions: ", "Đóng gói Backend, MySQL 8.0, Nginx và Selenium Grid thành các container Docker, tự động kích hoạt testng.xml sau mỗi lần đẩy code để phát hiện sớm lỗi hồi quy.")

    add_h2(doc, "6.3. Kết luận tổng kết đồ án")
    add_body_p(
        doc,
        "Sau 12 tuần nghiên cứu, phân tích, lập trình và kiểm thử nghiêm túc, nhóm đã hoàn thành toàn bộ mục tiêu đề ra của Đồ án Tốt nghiệp "
        "“Hệ thống Website Showroom Siêu xe hạng sang CAR:IF (Porsche & BMW)”. Sản phẩm đạt được sự đồng bộ chặt chẽ xuyên suốt 3 tầng: "
        "giao diện Luxury Minimalist đa nền tảng cùng Studio 3D mượt mà ở tầng Frontend; hệ thống REST API bảo mật JWT HS256, BCrypt, Google OAuth 2.0, "
        "Gmail OTP, tính báo giá lăn bánh tự động và phòng thủ SOC SIEM/WAF trên 14 bảng MySQL 8.0 ở tầng Backend; cùng bộ kiểm thử tự động "
        "Selenium WebDriver + TestNG chạy song song Chrome/Edge bao phủ 6 phân hệ nghiệp vụ."
    )
    add_body_p(
        doc,
        "Thông qua đề tài này, nhóm sinh viên đã rèn luyện được tư duy kiến trúc hệ thống phần mềm thực tế, kỹ năng gỡ lỗi toàn diện từ UI tới Database, "
        "cũng như quy trình đảm bảo chất lượng phần mềm tự động hóa chuyên nghiệp – hành trang vững chắc trước khi gia nhập doanh nghiệp công nghệ."
    )


def _build_appendix(doc: Document):
    add_chapter_title(doc, "PHỤ LỤC: TÀI LIỆU THAM KHẢO", page_break_before=True)
    add_body_p(
        doc,
        "Danh mục các tài liệu kỹ thuật chính thống và chuẩn công nghiệp được nhóm tham khảo trong quá trình phát triển và kiểm thử hệ thống CAR:IF:"
    )
    refs = [
        ("[1] ", "VMware / Broadcom (2024), Spring Boot 3.3.4 Reference Documentation (Spring Web, Spring Data JPA, Spring Security, JavaMailSender), https://docs.spring.io/spring-boot/docs/3.3.4/reference/html/."),
        ("[2] ", "Oracle Corporation (2023), Java Platform, Standard Edition 21 LTS Language & API Specification (Records, Text Blocks, Pattern Matching), https://docs.oracle.com/en/java/javase/21/."),
        ("[3] ", "Oracle Corporation (2024), MySQL 8.0 Reference Manual (InnoDB Engine, JSON Data Type, caching_sha2_password), https://dev.mysql.com/doc/refman/8.0/en/."),
        ("[4] ", "M. Jones, J. Bradley, N. Sakimura (2015), RFC 7519: JSON Web Token (JWT) & HMAC-SHA256 Signing Specification, IETF, https://datatracker.ietf.org/doc/html/rfc7519."),
        ("[5] ", "Google Developers (2024), Google Identity Services (OAuth 2.0 Sign In With Google & TokenInfo Verification), https://developers.google.com/identity/gsi/web/guides/overview."),
        ("[6] ", "Google LLC (2024), <model-viewer> Web Component v3.5.0 Documentation for Interactive 3D & PBR GLB Models, https://modelviewer.dev/."),
        ("[7] ", "SeleniumHQ (2024), Selenium WebDriver 4.25.0 & Selenium Manager Documentation (Locators, Explicit Waits, TakesScreenshot), https://www.selenium.dev/documentation/."),
        ("[8] ", "Cedric Beust & TestNG Team (2024), TestNG 7.10.2 Official Documentation (@DataProvider, Groups, Parallel Execution, HTML Reporters), https://testng.org/doc/documentation-main.html."),
        ("[9] ", "The MITRE Corporation (2024), MITRE ATT&CK Enterprise Matrix (Techniques T1110.001 Brute Force, T1078 Valid Accounts), https://attack.mitre.org/."),
        ("[10] ", "Tailwind Labs (2024), Tailwind CSS & Nginx Reverse Proxy Official Documentation, https://tailwindcss.com/docs và https://nginx.org/en/docs/."),
    ]
    for prefix, text in refs:
        add_body_p(doc, text, bold_prefix=prefix, space_after=5)


def build_part_2(doc: Document):
    """Giai đoạn 2: Xây dựng toàn bộ Chương III, Chương IV, Chương V, Chương VI và Phụ lục Tài liệu tham khảo."""
    _build_chapter_3(doc)
    _build_chapter_4(doc)
    _build_chapter_5(doc)
    _build_chapter_6(doc)
    _build_appendix(doc)


def main():
    output_dir = Path(__file__).resolve().parent
    output_path = output_dir / "BAO_CAO_DO_AN_CARIF_FPT_POLYTECHNIC.docx"

    doc = Document()
    configure_document_styles(doc)
    configure_header_footer(doc)

    build_part_1(doc)
    build_part_2(doc)

    doc.save(str(output_path))
    print(f"Đã xuất thành công báo cáo Word tại: {output_path}")


if __name__ == "__main__":
    main()
