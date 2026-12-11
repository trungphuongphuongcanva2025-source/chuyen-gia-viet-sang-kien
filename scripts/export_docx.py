# -*- coding: utf-8 -*-
"""
scripts/export_docx.py
Bộ công cụ xuất file Word (.docx) chuyên nghiệp cho Sáng kiến kinh nghiệm cấp tỉnh.
Tuân thủ tuyệt đối quy chuẩn thể thức văn bản và Hướng dẫn 1380/SGDĐT-VP:
- Khổ giấy: A4 (21.0 cm x 29.7 cm)
- Định lề: Lề trên: 2.0 cm, Lề dưới: 2.0 cm, Lề phải: 2.0 cm, Lề trái: 3.0 cm
- Phông chữ: Times New Roman, cỡ chữ: 14 pt, màu đen
- Căn lề: Canh đều 2 lề (Justify)
- Giãn dòng: 1.15 pt (line spacing ratio = 1.15)
- Giãn đoạn: Thụt đầu dòng 1.27 cm cho đoạn văn; Space after: 3.5pt; Space before: 0pt
- Tiêu đề các cấp: Dóng thẳng sát mép lề trái 0cm (left_indent = 0, first_line_indent = 0)
- Nguyên tắc trình bày: Toàn bộ nội dung trình bày dưới dạng ĐOẠN VĂN XUÔI hoàn chỉnh;
  chỉ khi thật sự cần thiết mới dùng dấu gạch đầu dòng (-) hoặc dấu cộng (+).
- Hỗ trợ chừa khung chuẩn để tác giả chèn hình ảnh minh chứng thực tế tại lớp học [KHUNG_HINH_ANH: Chú thích minh chứng].
- Tuyệt đối loại bỏ toàn bộ dấu sao (*) và các ký tự đặc biệt lạ trong tệp xuất bản.
- Đánh số trang: Canh giữa lề trên của trang (Header center) theo Hướng dẫn 1380.
- Xuất DUY NHẤT 01 tệp Word (.docx) toàn văn bản hoàn chỉnh (~30 - 32 trang A4).
"""

import os
import sys
import re
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
import docx
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def add_page_number_to_header(section):
    """
    Chèn số trang tự động vào Header, căn giữa lề trên theo quy định Hướng dẫn 1380/SGDĐT-VP.
    """
    header = section.header
    hp = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    hp.paragraph_format.space_before = Pt(0)
    hp.paragraph_format.space_after = Pt(4)
    hp.paragraph_format.line_spacing = 1.0

    run = hp.add_run()
    run.font.name = 'Times New Roman'
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(100, 100, 100)

    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))

    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def create_base_document():
    """
    Khởi tạo Document Word với cấu hình trang và Style chuẩn 100%.
    """
    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)

    # Đánh số trang căn giữa ở lề trên
    add_page_number_to_header(section)

    # Thiết lập Normal style
    normal_style = doc.styles['Normal']
    normal_font = normal_style.font
    normal_font.name = 'Times New Roman'
    normal_font.size = Pt(14)
    normal_font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(3.5)
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    return doc

def set_cell_border(cell, **kwargs):
    """Thiết lập viền ô bảng."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}/>')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = f'w:{edge}'
            element = parse_xml(
                f'<{tag} {nsdecls("w")} w:val="{edge_data.get("val", "single")}" '
                f'w:sz="{edge_data.get("sz", 4)}" w:space="0" '
                f'w:color="{edge_data.get("color", "auto")}"/>'
            )
            tcBorders.append(element)
    tcPr.append(tcBorders)

def set_cell_shading(cell, color_hex):
    """Tô màu nền ô bảng."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=70, bottom=70, left=60, right=60):
    """Thiết lập lề trong ô bảng (đơn vị dxa, 20 dxa = 1pt) giúp chữ/số % không bị rớt dòng."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def add_two_tier_survey_table(doc, title, group_headers, data_rows, first_col_label="", tshs_label="TSHS"):
    """
    Tạo bảng khảo sát 2 tầng tiêu đề gộp ô chuẩn mẫu SKKN (cột TSHS + các nhóm tiêu chí chia SL | TL):
    - Tiêu đề bảng: Căn giữa, in đậm, cỡ 14pt, giữ liền với bảng.
    - Hàng 0-1: Cột 0 và cột TSHS gộp dọc 2 hàng; mỗi nhóm tiêu chí gộp ngang 2 cột với hàng dưới là SL | TL.
    - Hàng dữ liệu: Hiển thị đầy đủ từng hàng (Trước khi áp dụng, Sau khi áp dụng, Lớp đối chứng...).
    - Tổng bề rộng bảng khít vùng in 16.0 cm của khổ A4 (lề trái 3cm, lề phải 2cm).
    """
    if title:
        p_title = doc.add_paragraph()
        p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_title.paragraph_format.space_before = Pt(6)
        p_title.paragraph_format.space_after = Pt(4)
        p_title.paragraph_format.left_indent = Cm(0)
        p_title.paragraph_format.first_line_indent = Cm(0)
        p_title.paragraph_format.line_spacing = 1.15
        p_title.paragraph_format.keep_with_next = True
        r_title = p_title.add_run(clean_inline_text(title))
        r_title.font.name = 'Times New Roman'
        r_title.font.size = Pt(14)
        r_title.font.bold = True
        r_title.font.color.rgb = RGBColor(0, 0, 0)

    num_groups = len(group_headers)
    total_cols = 2 + num_groups * 2
    total_rows = 2 + len(data_rows)

    table = doc.add_table(rows=total_rows, cols=total_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Tính toán độ rộng cột khít 16.0 cm và cỡ chữ phù hợp
    if num_groups <= 4:
        w_col0 = 2.4
        w_tshs = 1.6
        font_sz = 12
    else:
        w_col0 = 2.1
        w_tshs = 1.3
        font_sz = 11

    remaining_w = 16.0 - w_col0 - w_tshs
    group_w = remaining_w / max(num_groups, 1)
    w_sl = round(group_w * 0.44, 2)
    w_tl = round(group_w - w_sl, 2)

    col_widths = [w_col0, w_tshs]
    for _ in range(num_groups):
        col_widths.extend([w_sl, w_tl])

    def style_cell(cell, text, align=WD_ALIGN_PARAGRAPH.CENTER, bold=False, width_cm=None):
        cell.text = ""
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        if width_cm is not None:
            cell.width = Cm(width_cm)
        set_cell_margins(cell, top=65, bottom=65, left=50, right=50)
        set_cell_border(
            cell,
            top={"sz": 4, "val": "single", "color": "000000"},
            bottom={"sz": 4, "val": "single", "color": "000000"},
            left={"sz": 4, "val": "single", "color": "000000"},
            right={"sz": 4, "val": "single", "color": "000000"},
        )
        p = cell.paragraphs[0]
        p.alignment = align
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Cm(0)
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.1
        if text:
            run = p.add_run(clean_inline_text(text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(font_sz)
            run.font.bold = bold
            run.font.color.rgb = RGBColor(0, 0, 0)

    # Gộp dọc cột 0 và cột TSHS (hàng 0 -> hàng 1)
    c0 = table.cell(0, 0).merge(table.cell(1, 0))
    style_cell(c0, first_col_label, align=WD_ALIGN_PARAGRAPH.CENTER, width_cm=w_col0)

    c1 = table.cell(0, 1).merge(table.cell(1, 1))
    style_cell(c1, tshs_label, align=WD_ALIGN_PARAGRAPH.CENTER, width_cm=w_tshs)

    # Các nhóm tiêu chí: gộp ngang hàng 0, ghi SL | TL ở hàng 1
    for g_idx, g_title in enumerate(group_headers):
        col_sl = 2 + g_idx * 2
        col_tl = col_sl + 1
        cg = table.cell(0, col_sl).merge(table.cell(0, col_tl))
        style_cell(cg, g_title, align=WD_ALIGN_PARAGRAPH.CENTER, width_cm=w_sl + w_tl)
        style_cell(table.cell(1, col_sl), "SL", align=WD_ALIGN_PARAGRAPH.CENTER, width_cm=w_sl)
        style_cell(table.cell(1, col_tl), "TL", align=WD_ALIGN_PARAGRAPH.CENTER, width_cm=w_tl)

    # Các hàng dữ liệu
    for r_idx, row_vals in enumerate(data_rows):
        tbl_r = r_idx + 2
        for c_idx in range(total_cols):
            val = row_vals[c_idx] if c_idx < len(row_vals) else ""
            align = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
            style_cell(table.cell(tbl_r, c_idx), val, align=align, width_cm=col_widths[c_idx])

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(0)
    p_after.paragraph_format.space_after = Pt(4)

def clean_inline_text(text):
    """Loại bỏ triệt để các ký tự markdown thừa, đặc biệt là dấu hoa thị (*)."""
    text = text.replace('***', '').replace('**', '').replace('*', '')
    return text.strip()

def format_inline_markdown(paragraph, text, base_font_size=14, base_italic=False, base_bold=False):
    """
    Xử lý định dạng inline: **in đậm**, *in nghiêng*, ***vừa đậm vừa nghiêng***
    và loại bỏ sạch sẽ mọi dấu hoa thị (*) còn sót lại.
    """
    pattern = re.compile(r'(\*\*\*.*?\*\*\*|\*\*.*?\*\*|\*[^*]+?\*)')
    tokens = pattern.split(text)
    for token in tokens:
        if not token:
            continue
        if token.startswith('***') and token.endswith('***'):
            content = token[3:-3].replace('*', '')
            run = paragraph.add_run(content)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(base_font_size)
            run.font.bold = True
            run.font.italic = True
            run.font.color.rgb = RGBColor(0, 0, 0)
        elif token.startswith('**') and token.endswith('**'):
            content = token[2:-2].replace('*', '')
            run = paragraph.add_run(content)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(base_font_size)
            run.font.bold = True
            run.font.italic = base_italic
            run.font.color.rgb = RGBColor(0, 0, 0)
        elif token.startswith('*') and token.endswith('*'):
            content = token[1:-1].replace('*', '')
            run = paragraph.add_run(content)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(base_font_size)
            run.font.italic = True
            run.font.bold = base_bold
            run.font.color.rgb = RGBColor(0, 0, 0)
        else:
            cleaned = token.replace('*', '')
            if cleaned:
                run = paragraph.add_run(cleaned)
                run.font.name = 'Times New Roman'
                run.font.size = Pt(base_font_size)
                run.font.italic = base_italic
                run.font.bold = base_bold
                run.font.color.rgb = RGBColor(0, 0, 0)

def add_image_placeholder(doc, caption_text, height_cm=6.0, width_cm=14.5):
    """
    Tạo khung chừa trống chuẩn để tác giả chèn hình ảnh minh chứng thực tế:
    - Bảng 1 ô có viền nét mảnh trang nhã, màu nền xám xanh nhạt.
    - Căn giữa trang giấy, cố định kích thước.
    - Bên trong có hướng dẫn chèn ảnh căn giữa.
    - Bên dưới khung có chú thích ghi rõ tên minh chứng (in đậm nghiêng, căn giữa).
    """
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    cell = tbl.rows[0].cells[0]
    cell.width = Cm(width_cm)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    # Thiết lập chiều cao hàng
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trHeight = parse_xml(f'<w:trHeight {nsdecls("w")} w:val="{int(height_cm * 567)}" w:hRule="exact"/>')
    trPr.append(trHeight)

    # Tô màu nền nhẹ và viền khung
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>')
    tcPr.append(shd)

    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        f'<w:left w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        f'<w:right w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)

    # Nội dung hướng dẫn bên trong khung
    p_box = cell.paragraphs[0]
    p_box.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_box.paragraph_format.space_before = Pt(32)
    p_box.paragraph_format.space_after = Pt(3)
    p_box.paragraph_format.first_line_indent = Cm(0)
    p_box.paragraph_format.left_indent = Cm(0)

    run_title = p_box.add_run("[ VỊ TRÍ CHÈN HÌNH ẢNH MINH CHỨNG THỰC TẾ TẠI LỚP HỌC ]")
    run_title.font.name = 'Times New Roman'
    run_title.font.size = Pt(11)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(100, 116, 139)

    p_sub = cell.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(28)
    p_sub.paragraph_format.first_line_indent = Cm(0)
    p_sub.paragraph_format.left_indent = Cm(0)

    run_sub = p_sub.add_run("(Thầy/Cô nhấp chuột vào khung này để chèn ảnh minh chứng chụp từ hoạt động dạy học)")
    run_sub.font.name = 'Times New Roman'
    run_sub.font.size = Pt(10)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(148, 163, 184)

    # Đoạn chú thích minh chứng bên dưới khung
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(4)
    p_cap.paragraph_format.space_after = Pt(8)
    p_cap.paragraph_format.first_line_indent = Cm(0)
    p_cap.paragraph_format.left_indent = Cm(0)

    clean_caption = clean_inline_text(caption_text.strip())
    run_cap = p_cap.add_run(clean_caption)
    run_cap.font.name = 'Times New Roman'
    run_cap.font.size = Pt(12)
    run_cap.font.bold = True
    run_cap.font.italic = True
    run_cap.font.color.rgb = RGBColor(0, 0, 0)

def parse_markdown_to_docx(md_content, doc):
    """
    Chuyển đổi chuỗi nội dung thành văn bản Word (.docx) chuẩn thể thức:
    - Tiêu đề các cấp: dóng thẳng sát mép lề trái 0cm.
    - Đoạn văn: thụt đầu dòng 1.27cm, canh đều 2 lề (Justify).
    - Liệt kê (- hoặc +): thụt đầu dòng 1.27cm, không dùng hanging indent lệch thước.
    - Khung chèn hình ảnh minh chứng: [KHUNG_HINH_ANH: Chú thích...]
    - Bảng biểu: căn giữa, viền đẹp, Times New Roman 13pt.
    - Không để sót bất kỳ dấu hoa thị (*) hay ký tự đặc biệt lạ nào.
    """
    lines = md_content.split('\n')
    i = 0
    table_lines = []
    in_references = False

    def process_table(tbl_lines):
        if not tbl_lines:
            return
        valid_rows = [l.strip() for l in tbl_lines if l.strip().startswith('|') and l.strip().endswith('|')]
        if len(valid_rows) < 2:
            return

        raw_header_cells = [c.strip() for c in valid_rows[0].strip('|').split('|')]
        header_cells = [clean_inline_text(c) for c in raw_header_cells]
        
        data_rows = []
        for r in valid_rows[1:]:
            cells = [clean_inline_text(c.strip()) for c in r.strip('|').split('|')]
            if all(set(c).issubset(set('-: ')) for c in cells):
                continue
            data_rows.append(cells)

        num_cols = len(header_cells)
        table = doc.add_table(rows=len(data_rows) + 1, cols=num_cols)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header hàng 1
        hdr_cells = table.rows[0].cells
        for col_idx, text in enumerate(header_cells):
            cell = hdr_cells[col_idx]
            cell.text = text
            set_cell_shading(cell, "EBF3FA")
            set_cell_border(cell, 
                            top={"sz": 6, "val": "single", "color": "2B579A"},
                            bottom={"sz": 6, "val": "single", "color": "2B579A"},
                            left={"sz": 4, "val": "single", "color": "D0D8E0"},
                            right={"sz": 4, "val": "single", "color": "D0D8E0"})
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(13)
                run.font.bold = True
                run.font.color.rgb = RGBColor(30, 60, 100)

        # Dữ liệu bảng
        for row_idx, r_data in enumerate(data_rows):
            row_cells = table.rows[row_idx + 1].cells
            bg_color = "F9FBFC" if row_idx % 2 == 1 else "FFFFFF"
            for col_idx in range(num_cols):
                cell = row_cells[col_idx]
                cell_text = r_data[col_idx] if col_idx < len(r_data) else ""
                cell.text = cell_text
                set_cell_shading(cell, bg_color)
                set_cell_border(cell,
                                top={"sz": 4, "val": "single", "color": "E0E0E0"},
                                bottom={"sz": 4, "val": "single", "color": "E0E0E0"},
                                left={"sz": 4, "val": "single", "color": "E0E0E0"},
                                right={"sz": 4, "val": "single", "color": "E0E0E0"})
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(2.5)
                p.paragraph_format.space_after = Pt(2.5)
                if cell_text.strip().isdigit() or len(cell_text.strip()) <= 4 or '%' in cell_text:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(13)

        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_styled_paragraph(text, p_type="normal"):
        if not text.strip():
            return

        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15

        if p_type == "heading_part": # A. MỞ ĐẦU / B. NỘI DUNG / C. KẾT LUẬN
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(clean_inline_text(text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(15)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0, 51, 102)

        elif p_type == "heading_1": # 1., 2., 3., 4., 5.
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(9)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(clean_inline_text(text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(14)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)

        elif p_type == "heading_1_title_inline": # 1. Tên sáng kiến: "..." (cùng dòng, tên SK chữ thường trong ngoặc kép)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_before = Pt(9)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
            cleaned_full = clean_inline_text(text)
            m_title = re.match(r'^(1\.\s*Tên sáng kiến\s*:)\s*(.*)$', cleaned_full, re.IGNORECASE)
            if m_title:
                label_part = m_title.group(1).strip()
                title_part = m_title.group(2).strip()
                run_lbl = p.add_run(label_part)
                run_lbl.font.name = 'Times New Roman'
                run_lbl.font.size = Pt(14)
                run_lbl.font.bold = True
                run_lbl.font.color.rgb = RGBColor(0, 0, 0)
                if title_part:
                    run_val = p.add_run(" " + title_part)
                    run_val.font.name = 'Times New Roman'
                    run_val.font.size = Pt(14)
                    run_val.font.bold = False
                    run_val.font.color.rgb = RGBColor(0, 0, 0)
            else:
                run = p.add_run(cleaned_full)
                run.font.name = 'Times New Roman'
                run.font.size = Pt(14)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0, 0, 0)

        elif p_type == "heading_2": # 1.1., 1.2., 2.1., 3.1., 5.1...
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(7)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(clean_inline_text(text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(14)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)

        elif p_type == "heading_3": # a), b), c), d), đ), e)...
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(clean_inline_text(text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(14)
            run.font.bold = True
            run.font.italic = True
            run.font.color.rgb = RGBColor(0, 0, 0)

        elif p_type == "sub_focus": # (Khắc phục khó khăn...) ngay dưới giải pháp
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(clean_inline_text(text))
            run.font.name = 'Times New Roman'
            run.font.size = Pt(13)
            run.font.italic = True
            run.font.color.rgb = RGBColor(60, 60, 60)

        elif p_type == "bullet":
            # Liệt kê gạch đầu dòng (-) hoặc cộng (+) chuẩn hành chính
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(1.27)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(3.5)
            format_inline_markdown(p, text)

        else: # Đoạn văn xuôi thông thường
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Cm(0)
            p.paragraph_format.first_line_indent = Cm(1.27)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(3.5)
            format_inline_markdown(p, text)

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Bảng biểu
        if stripped.startswith('|') and stripped.endswith('|'):
            table_lines.append(stripped)
            i += 1
            continue
        else:
            if table_lines:
                process_table(table_lines)
                table_lines = []

        if not stripped:
            i += 1
            continue

        # Khối Bảng khảo sát 2 tầng gộp ô (SL | TL)
        if stripped.upper() == '[BANG_KHAO_SAT]':
            if table_lines:
                process_table(table_lines)
                table_lines = []
            i += 1
            b_title = ""
            b_first_col = ""
            b_tshs = "TSHS"
            b_groups = []
            b_rows = []
            while i < len(lines):
                sub = lines[i].strip()
                if sub.upper() == '[/BANG_KHAO_SAT]':
                    break
                if sub.upper().startswith('TIEU_DE:'):
                    b_title = sub.split(':', 1)[1].strip()
                elif sub.upper().startswith('COT_DAU:'):
                    b_first_col = sub.split(':', 1)[1].strip()
                elif sub.upper().startswith('COT_TS:'):
                    b_tshs = sub.split(':', 1)[1].strip()
                elif sub.upper().startswith('NHOM:'):
                    raw_g = sub.split(':', 1)[1]
                    b_groups = [g.strip() for g in raw_g.split('|') if g.strip()]
                elif sub.upper().startswith('HANG:'):
                    raw_r = sub.split(':', 1)[1]
                    b_rows.append([c.strip() for c in raw_r.split('|')])
                i += 1
            if b_groups and b_rows:
                add_two_tier_survey_table(doc, b_title, b_groups, b_rows, first_col_label=b_first_col, tshs_label=b_tshs)
            i += 1
            continue

        # Khung chừa trống chèn hình ảnh minh chứng thực tế
        if re.match(r'^\[(KHUNG_HINH_ANH|KHUNG_ANH):\s*(.*)\]$', stripped, re.IGNORECASE):
            m = re.match(r'^\[(KHUNG_HINH_ANH|KHUNG_ANH):\s*(.*)\]$', stripped, re.IGNORECASE)
            caption_text = m.group(2).strip()
            add_image_placeholder(doc, caption_text)
            i += 1
            continue

        # Tiêu đề Phần lớn A., B., C. (Tiểu học) hoặc CHƯƠNG 1/2/3, TÀI LIỆU THAM KHẢO (THCS/THPT)
        if re.match(r'^(#\s+)?([A-C]\.\s+MỞ ĐẦU|[A-C]\.\s+NỘI DUNG|[A-C]\.\s+KẾT LUẬN|CHƯƠNG\s+\d+\.?\s+.*|TÀI LIỆU THAM KHẢO)$', stripped, re.IGNORECASE):
            text = re.sub(r'^#+\s*', '', stripped)
            in_references = (text.strip().upper() == 'TÀI LIỆU THAM KHẢO')
            add_styled_paragraph(text, p_type="heading_part")
            i += 1
            continue

        # Trong mục TÀI LIỆU THAM KHẢO, các dòng đánh số (1., 2., 3.) là đoạn trích dẫn bình thường, không in đậm tiêu đề
        if in_references:
            if stripped.startswith('- ') or stripped.startswith('+ '):
                add_styled_paragraph(stripped, p_type="bullet")
            else:
                add_styled_paragraph(stripped, p_type="normal")
            i += 1
            continue

        # Mục 1. Tên sáng kiến: "..." (viết cùng dòng: nhãn in đậm, tên sáng kiến chữ thường đặt trong dấu ngoặc kép)
        stripped_no_md = re.sub(r'^#+\s*', '', stripped)
        stripped_clean_check = clean_inline_text(stripped_no_md)
        if re.match(r'^1\.\s*Tên sáng kiến\s*:\s*\S+', stripped_clean_check, re.IGNORECASE):
            add_styled_paragraph(stripped_clean_check, p_type="heading_1_title_inline")
            i += 1
            continue

        # Tiêu đề cấp 1 (1., 2., 3., 4., 5.)
        if re.match(r'^(\d+\.\s+[A-ZÀ-Ỹ])', stripped_clean_check) and not re.match(r'^\d+\.\d+', stripped_clean_check):
            add_styled_paragraph(stripped_clean_check, p_type="heading_1")
            i += 1
            continue

        # Tiêu đề cấp 2 và cấp 2 con (1.1, 1.5.1, 2.1, 2.3.1, 3.1, 5.1, 5.2...)
        if re.match(r'^(\d+\.\d+(\.\d+)?\.?\s+)', stripped_clean_check):
            add_styled_paragraph(stripped_clean_check, p_type="heading_2")
            i += 1
            continue

        # Tiêu đề cấp 3 (a), b), c), d), đ), e)...) hoặc tiêu đề Bảng
        if re.match(r'^(####\s+)?([a-zđ]\)\s+|Bảng(\s+\d+)?:\s*)', stripped, re.IGNORECASE):
            text = re.sub(r'^#+\s*', '', stripped)
            add_styled_paragraph(text, p_type="heading_3")
            i += 1
            continue

        # Dòng phụ đề trong ngoặc đơn ngay sau giải pháp
        if re.match(r'^\(Khắc phục khó khăn|\(Kích hoạt phản xạ|\(Cụ thể hóa từ khóa|\(Phát triển tinh thần|\(Đánh giá theo quy định|\(Tổng số học sinh', stripped):
            add_styled_paragraph(stripped, p_type="sub_focus")
            i += 1
            continue

        # Tiêu đề Vấn đề đặt ra / Giải pháp chứng minh
        if stripped.startswith('### - Vấn đề đặt ra') or stripped.startswith('- Vấn đề đặt ra'):
            text = re.sub(r'^###\s*-\s*|^-\s*', '', stripped)
            add_styled_paragraph("- " + text, p_type="heading_2")
            i += 1
            continue
        if stripped.startswith('### - Giải pháp') or stripped.startswith('- Giải pháp'):
            text = re.sub(r'^###\s*-\s*|^-\s*', '', stripped)
            add_styled_paragraph("- " + text, p_type="heading_2")
            i += 1
            continue

        # Dòng kẻ phân cách ngang (---)
        if stripped == '---':
            i += 1
            continue

        # Ý liệt kê (- hoặc +)
        if stripped.startswith('- ') or stripped.startswith('+ '):
            add_styled_paragraph(stripped, p_type="bullet")
            i += 1
            continue

        # Bỏ dấu blockquote (>) nếu còn sót lại và chuyển thành đoạn văn chuẩn
        if stripped.startswith('>'):
            clean_text = re.sub(r'^>\s*', '', stripped)
            add_styled_paragraph(clean_text, p_type="normal")
            i += 1
            continue

        # Đoạn văn thông thường (thụt lùi đầu dòng 1.27cm, canh đều 2 lề)
        add_styled_paragraph(stripped, p_type="normal")
        i += 1

    if table_lines:
        process_table(table_lines)

def export_full_initiative(part_a_md, part_b_md, part_c_md, output_path):
    """
    Xuất toàn bộ sáng kiến Cấp Tiểu học (A + B + C) vào 1 file Word duy nhất, có ngắt trang giữa các phần.
    """
    doc = create_base_document()
    
    # Phần A
    parse_markdown_to_docx(part_a_md, doc)
    doc.add_page_break()

    # Phần B
    parse_markdown_to_docx(part_b_md, doc)
    doc.add_page_break()

    # Phần C
    parse_markdown_to_docx(part_c_md, doc)

    doc.save(output_path)
    print(f"[OK] Đã xuất thành công Toàn văn Sáng kiến Tiểu học hoàn chỉnh: {output_path}")

def export_secondary_initiative(chuong_1_md, chuong_2_md, chuong_3_md, tai_lieu_md, output_path):
    """
    Xuất toàn bộ sáng kiến Cấp THCS & THPT (Chương 1 + Chương 2 + Chương 3 + Tài liệu tham khảo, không có Mục lục)
    vào 1 file Word duy nhất với thể thức trang in đồng nhất cấp Tiểu học (A4, 2-2-3-2cm, Times New Roman 14pt,
    giãn dòng 1.15, thụt đầu dòng 1.27cm, đánh số trang giữa lề trên).
    """
    doc = create_base_document()

    # Chương 1. MỞ ĐẦU
    parse_markdown_to_docx(chuong_1_md, doc)
    doc.add_page_break()

    # Chương 2. NỘI DUNG
    parse_markdown_to_docx(chuong_2_md, doc)
    doc.add_page_break()

    # Chương 3. KẾT LUẬN VÀ KIẾN NGHỊ
    parse_markdown_to_docx(chuong_3_md, doc)

    # TÀI LIỆU THAM KHẢO (ngắt trang riêng nếu có nội dung)
    if tai_lieu_md and tai_lieu_md.strip():
        doc.add_page_break()
        parse_markdown_to_docx(tai_lieu_md, doc)

    doc.save(output_path)
    print(f"[OK] Đã xuất thành công Toàn văn Sáng kiến THCS/THPT hoàn chỉnh: {output_path}")

if __name__ == '__main__':
    print("Script export_docx.py hỗ trợ đồng bộ 3 cấp học (Tiểu học 1380 & THCS/THPT) chuẩn Nghị định 30/2020/NĐ-CP.")
