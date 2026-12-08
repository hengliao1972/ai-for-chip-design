"""Build ai_for_chips.pptx (and ai_for_chips.pdf via LibreOffice) from ai_for_chips.md.

    python3 ai_for_chips_figures.py          # figures first
    python3 ai_for_chips_build.py            # pptx + pdf
    python3 ai_for_chips_build.py --no-pdf   # pptx only

The markdown is the source: slides are separated by a line '---'; '#' is the
title slide, '##' a slide title; '-' / '1.' lists, '|' tables, '> ' callouts,
'![alt](path)' one image per slide, '**bold**' and '`code`' inline.
"""
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'ai_for_chips.md')
OUT = os.path.join(HERE, 'ai_for_chips.pptx')

FONT = 'PingFang SC'
NAVY = RGBColor(0x1F, 0x2A, 0x44)
ACCENT = RGBColor(0x25, 0x63, 0xEB)
TEXT = RGBColor(0x1F, 0x29, 0x37)
GREY = RGBColor(0x6B, 0x72, 0x80)
ROW_ALT = RGBColor(0xF3, 0xF5, 0xF8)
QUOTE_BG = RGBColor(0xEF, 0xF6, 0xFF)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

SW, SH = 13.333, 7.5
MX = 0.55
BODY_TOP = 1.3
BODY_BOTTOM = SH - 0.55
FOOTER = 'AI for Chips · LIAO HENG'


# ---------------------------------------------------------------- parsing

def parse(text):
    if text.startswith('---\n'):
        text = text[text.index('\n---\n', 4) + 5:]
    slides = []
    for chunk in re.split(r'\n---\n', text):
        blocks = []
        cur = None

        def flush():
            nonlocal cur
            if cur:
                blocks.append(cur)
            cur = None

        for raw in chunk.split('\n'):
            line = raw.rstrip()
            if not line.strip():
                flush()
                continue
            m_b = re.match(r'^(\s*)[-*] (.*)$', line)
            m_n = re.match(r'^(\s*)(\d+)\. (.*)$', line)
            if line.startswith('# '):
                flush(); blocks.append(('h1', line[2:].strip()))
            elif line.startswith('## '):
                flush(); blocks.append(('h2', line[3:].strip()))
            elif line.startswith('!['):
                flush()
                m = re.match(r'!\[(.*?)\]\((.*?)\)', line)
                blocks.append(('image', m.group(1), m.group(2)))
            elif line.lstrip().startswith('|'):
                if not (cur and cur[0] == 'table'):
                    flush(); cur = ('table', [])
                cells = [c.strip().replace('\\|', '|')
                         for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
                if not all(re.fullmatch(r':?-{3,}:?', c) for c in cells):
                    cur[1].append(cells)
            elif line.startswith('> '):
                if not (cur and cur[0] == 'quote'):
                    flush(); cur = ('quote', [])
                cur[1].append(line[2:].strip())
            elif m_b or m_n:
                if not (cur and cur[0] == 'list'):
                    flush(); cur = ('list', [])
                if m_b:
                    cur[1].append((len(m_b.group(1)) // 2, None, m_b.group(2).strip()))
                else:
                    cur[1].append((len(m_n.group(1)) // 2, m_n.group(2), m_n.group(3).strip()))
            else:
                if not (cur and cur[0] == 'para'):
                    flush(); cur = ('para', [])
                cur[1].append(line.strip())
        flush()
        if blocks:
            slides.append(blocks)
    return slides


def runs(text):
    out = []
    for tok in re.split(r'(\*\*.+?\*\*|`[^`]+`)', text):
        if not tok:
            continue
        if tok.startswith('**'):
            out.append((tok[2:-2], True, False))
        elif tok.startswith('`'):
            out.append((tok[1:-1], False, True))
        else:
            out.append((tok, False, False))
    return out


def plain(text):
    return ''.join(t for t, _, _ in runs(text))


# ---------------------------------------------------------------- measuring

def em_width(text):
    w = 0.0
    for ch in plain(text):
        o = ord(ch)
        if o >= 0x2E80 or ch in '，。、；：（）“”':
            w += 1.0
        elif ch in ' il.,;:|!\'':
            w += 0.3
        elif ch.isupper() or ch in 'mwMW@%':
            w += 0.68
        else:
            w += 0.55
    return w * 1.12


def n_lines(text, size_pt, width_in):
    per_line = max(1.0, width_in * 72 / size_pt)
    return max(1, math.ceil(em_width(text) / per_line - 1e-9))


LINE = 1.42  # PingFang's natural line height, used for measuring only
GAP = 0.16  # inches between blocks


def list_height(items, size, width):
    h = 0
    for lvl, num, txt in items:
        indent = 0.32 + 0.3 * lvl
        h += n_lines(txt, size, width - indent) * size * LINE / 72 + size * 0.42 / 72
    return h


def para_height(lines, size, width):
    return sum(n_lines(t, size, width) for t in lines) * size * LINE / 72 + size * 0.3 / 72


def table_layout(rows, size, width):
    ncol = len(rows[0])
    weights = []
    for c in range(ncol):
        col = [em_width(r[c]) if c < len(r) else 0 for r in rows]
        weights.append(min(max(col), 34) + 4)
    tot = sum(weights)
    widths = [width * w / tot for w in weights]
    pad = 0.08
    heights = []
    for i, r in enumerate(rows):
        s = size
        lines = max(n_lines(r[c] if c < len(r) else '', s, widths[c] - 2 * pad) for c in range(ncol))
        heights.append(lines * s * 1.38 / 72 + 0.12)
    return widths, heights


def block_height(b, size, width):
    kind = b[0]
    if kind == 'list':
        return list_height(b[1], size, width)
    if kind == 'para':
        return para_height(b[1], size, width)
    if kind == 'quote':
        return para_height(b[1], size - 1, width - 0.4) + 0.2
    if kind == 'table':
        return sum(table_layout(b[1], table_size(size), width)[1])
    return 0


def table_size(size):
    return max(10, size - 2)


# ---------------------------------------------------------------- drawing

def set_font(run, size, bold=False, color=TEXT):
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.color.rgb = color
    f.name = FONT
    rpr = run._r.get_or_add_rPr()
    for tag in ('a:ea', 'a:cs'):
        el = rpr.find(qn(tag))
        if el is None:
            el = rpr.makeelement(qn(tag), {})
            rpr.append(el)
        el.set('typeface', FONT)


def add_runs(par, text, size, color=TEXT, bold=False):
    for t, b, code in runs(text):
        r = par.add_run()
        r.text = t
        set_font(r, size, bold or b, ACCENT if code else color)


def textbox(slide, x, y, w, h):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    return tf


def flat_shape(slide, kind, x, y, w, h, fill):
    """A filled shape without outline or theme style (the theme style adds a shadow)."""
    sh = slide.shapes.add_shape(kind, x, y, w, h)
    style = sh._element.find(qn('p:style'))
    if style is not None:
        sh._element.remove(style)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.fill.background()
    return sh


def set_bullet(par, char, indent_in, hang_in, color):
    ppr = par._p.get_or_add_pPr()
    ppr.set('marL', str(int(Inches(indent_in))))
    ppr.set('indent', str(int(-Inches(hang_in))))
    for tag in ('a:buClr', 'a:buFont', 'a:buChar', 'a:buNone', 'a:buAutoNum'):
        for el in ppr.findall(qn(tag)):
            ppr.remove(el)
    clr = ppr.makeelement(qn('a:buClr'), {})
    srgb = clr.makeelement(qn('a:srgbClr'), {'val': str(color)})
    clr.append(srgb)
    ppr.append(clr)
    ppr.append(ppr.makeelement(qn('a:buFont'), {'typeface': 'Arial'}))
    ppr.append(ppr.makeelement(qn('a:buChar'), {'char': char}))


def draw_list(slide, items, x, y, w, size):
    tf = textbox(slide, x, y, w, list_height(items, size, w) + 0.1)
    first = True
    for lvl, num, txt in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(size * 0.42)
        indent = 0.32 + 0.3 * lvl
        if num is not None:
            set_bullet(p, '\u25A0', indent, 0.32, ACCENT)
            ppr = p._p.get_or_add_pPr()
            for el in ppr.findall(qn('a:buChar')):
                ppr.remove(el)
            ppr.append(ppr.makeelement(qn('a:buAutoNum'), {'type': 'arabicPeriod', 'startAt': num}))
        else:
            set_bullet(p, '\u2022' if lvl == 0 else '\u2013', indent, 0.26, ACCENT)
        add_runs(p, txt, size if lvl == 0 else size - 1)


def draw_para(slide, lines, x, y, w, size, color=TEXT):
    tf = textbox(slide, x, y, w, para_height(lines, size, w) + 0.05)
    for i, t in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        add_runs(p, t, size, color)


def draw_quote(slide, lines, x, y, w, size):
    h = para_height(lines, size - 1, w - 0.4) + 0.2
    flat_shape(slide, MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h), QUOTE_BG)
    flat_shape(slide, MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.07), Inches(h), ACCENT)
    tf = textbox(slide, x + 0.25, y, w - 0.4, h)  # centred: the height is an estimate
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, t in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        add_runs(p, t, size - 1, NAVY)


def draw_table(slide, rows, x, y, w, size):
    ts = table_size(size)
    widths, heights = table_layout(rows, ts, w)
    ncol = len(rows[0])
    shape = slide.shapes.add_table(len(rows), ncol, Inches(x), Inches(y), Inches(w), Inches(sum(heights)))
    tbl = shape.table
    tbl.first_row = True
    tbl.horz_banding = False
    for c, cw in enumerate(widths):
        tbl.columns[c].width = Inches(cw)
    for r, row in enumerate(rows):
        tbl.rows[r].height = Inches(heights[r])
        for c in range(ncol):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r == 0:
                cell.fill.fore_color.rgb = ACCENT
            else:
                cell.fill.fore_color.rgb = ROW_ALT if r % 2 == 0 else WHITE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.line_spacing = 1.0
            txt = row[c] if c < len(row) else ''
            if r == 0:
                add_runs(p, txt, ts, WHITE, bold=True)
            else:
                add_runs(p, txt, ts, TEXT)
    return sum(heights)


def draw_image(slide, path, x, y, w, h):
    im = Image.open(os.path.join(HERE, path))
    iw, ih = im.size
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    slide.shapes.add_picture(os.path.join(HERE, path), Inches(x + (w - dw) / 2), Inches(y + (h - dh) / 2),
                             Inches(dw), Inches(dh))
    return dh


def image_aspect(path):
    iw, ih = Image.open(os.path.join(HERE, path)).size
    return iw / ih


def fit_column(blocks, width, avail, sizes=(22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10)):
    for s in sizes:
        tot = sum(block_height(b, s, width) for b in blocks) + GAP * (len(blocks) - 1)
        if tot <= avail:
            return s, tot
    s = sizes[-1]
    return s, sum(block_height(b, s, width) for b in blocks) + GAP * (len(blocks) - 1)


def draw_column(slide, blocks, x, y, width, size):
    for b in blocks:
        kind = b[0]
        if kind == 'list':
            draw_list(slide, b[1], x, y, width, size)
        elif kind == 'para':
            draw_para(slide, b[1], x, y, width, size)
        elif kind == 'quote':
            draw_quote(slide, b[1], x, y, width, size)
        elif kind == 'table':
            draw_table(slide, b[1], x, y, width, size)
        y += block_height(b, size, width) + GAP
    return y


def chrome(slide, title, idx, total):
    tf = textbox(slide, MX, 0.38, SW - 2 * MX, 0.7)
    tf.vertical_anchor = MSO_ANCHOR.BOTTOM
    add_runs(tf.paragraphs[0], title, 28, NAVY, bold=True)
    flat_shape(slide, MSO_SHAPE.RECTANGLE, Inches(MX), Inches(1.12), Inches(1.1), Inches(0.06), ACCENT)
    ft = textbox(slide, MX, SH - 0.42, 6, 0.25)
    add_runs(ft.paragraphs[0], FOOTER, 10, GREY)
    pn = textbox(slide, SW - MX - 2, SH - 0.42, 2, 0.25)
    pn.paragraphs[0].alignment = PP_ALIGN.RIGHT
    add_runs(pn.paragraphs[0], f'{idx} / {total}', 10, GREY)


def title_slide(slide, blocks):
    flat_shape(slide, MSO_SHAPE.RECTANGLE, 0, 0, Inches(SW), Inches(SH), NAVY)
    flat_shape(slide, MSO_SHAPE.RECTANGLE, Inches(0.9), Inches(2.35), Inches(1.3), Inches(0.08),
               RGBColor(0x60, 0xA5, 0xFA))
    y = 2.6
    paras = []
    for b in blocks:
        if b[0] == 'h1':
            tf = textbox(slide, 0.9, y, SW - 1.8, 0.9)
            add_runs(tf.paragraphs[0], b[1], 44, WHITE, bold=True)
            y += 1.0
        elif b[0] == 'h2':
            tf = textbox(slide, 0.9, y, SW - 1.8, 0.6)
            add_runs(tf.paragraphs[0], b[1], 24, RGBColor(0xBF, 0xDB, 0xFE))
            y += 0.9
        elif b[0] == 'para':
            paras.extend(b[1])
    for i, t in enumerate(paras):
        size = 16 if i == 0 else 12
        tf = textbox(slide, 0.9, y, SW - 1.8, 0.5)
        add_runs(tf.paragraphs[0], t, size, RGBColor(0xD5, 0xDB, 0xE5) if i == 0 else RGBColor(0x9A, 0xA4, 0xB5))
        y += 0.45 if i == 0 else 0.4


def content_slide(slide, blocks):
    images = [b for b in blocks if b[0] == 'image']
    body = [b for b in blocks if b[0] not in ('h1', 'h2', 'image')]
    bw = SW - 2 * MX
    bh = BODY_BOTTOM - BODY_TOP
    if not images:
        size, _ = fit_column(body, bw, bh)
        draw_column(slide, body, MX, BODY_TOP, bw, size)
        return
    img = images[0]
    asp = image_aspect(img[2])
    if not body:
        draw_image(slide, img[2], MX, BODY_TOP, bw, bh)
        return
    if asp >= 1.9:
        img_first = blocks.index(img) < blocks.index(body[0])
        size, th = fit_column(body, bw, bh * 0.45, sizes=(18, 17, 16, 15, 14, 13, 12, 11, 10))
        ih = min(bw / asp, bh - th - GAP)
        if img_first:
            draw_image(slide, img[2], MX, BODY_TOP, bw, ih)
            draw_column(slide, body, MX, BODY_TOP + ih + GAP, bw, size)
        else:
            draw_column(slide, body, MX, BODY_TOP, bw, size)
            draw_image(slide, img[2], MX, BODY_TOP + th + GAP, bw, ih)
        return
    img_w = min(bh * asp, bw * 0.46)
    col_w = bw - img_w - 0.35
    size, _ = fit_column(body, col_w, bh)
    draw_column(slide, body, MX, BODY_TOP, col_w, size)
    draw_image(slide, img[2], MX + col_w + 0.35, BODY_TOP, img_w, bh)


def build():
    slides = parse(open(SRC, encoding='utf-8').read())
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    blank = prs.slide_layouts[6]
    total = len(slides)
    for i, blocks in enumerate(slides, 1):
        slide = prs.slides.add_slide(blank)
        if any(b[0] == 'h1' for b in blocks):
            title_slide(slide, blocks)
            continue
        title = next((b[1] for b in blocks if b[0] == 'h2'), '')
        chrome(slide, title, i, total)
        content_slide(slide, blocks)
    prs.core_properties.title = 'AI for Chips 的方法论：闭环、训练数据与 NDF 锚点'
    prs.core_properties.author = 'LIAO HENG'
    prs.save(OUT)
    print(f'{OUT}: {total} slides')


# LibreOffice adds a quarter-em between CJK and Latin text on top of the spaces already in the
# source ("（ ArchEval ）", "NDF ：").  The macro below switches that off before exporting.  It runs
# inside soffice, from a throw-away profile, because LibreOffice's own python is killed by macOS
# when started from outside the app bundle.
PDF_MACRO = r"""
import os
import uno
from com.sun.star.beans import PropertyValue


def prop(name, value):
    p = PropertyValue()
    p.Name, p.Value = name, value
    return p


def export(*args):
    src, dst = os.environ['DECK_SRC'], os.environ['DECK_DST']
    desktop = XSCRIPTCONTEXT.getDesktop()
    doc = desktop.loadComponentFromURL(uno.systemPathToFileUrl(src), '_blank', 0, (prop('Hidden', True),))
    try:
        pages = doc.DrawPages
        for i in range(pages.Count):
            page = pages.getByIndex(i)
            for j in range(page.Count):
                sh = page.getByIndex(j)
                targets = [sh]
                if sh.ShapeType == 'com.sun.star.drawing.TableShape':
                    model = sh.Model
                    targets = [model.getCellByPosition(c, r)
                               for r in range(model.Rows.Count) for c in range(model.Columns.Count)]
                for t in targets:
                    try:
                        t.ParaIsCharacterDistance = False
                    except Exception:
                        pass
        doc.storeToURL(uno.systemPathToFileUrl(dst), (prop('FilterName', 'impress_pdf_Export'),))
    finally:
        doc.close(True)
        desktop.terminate()


g_exportedScripts = (export,)
"""

LO_USER_FONTS = os.path.expanduser('~/Library/Application Support/LibreOffice/4/user/fonts')


def pdf_fonts(path):
    try:
        import fitz
    except ImportError:
        return None
    return {f[3].split('+')[-1] for page in fitz.open(path) for f in page.get_fonts()}


def to_pdf():
    soffice = shutil.which('soffice') or '/Applications/LibreOffice.app/Contents/MacOS/soffice'
    pdf = os.path.splitext(OUT)[0] + '.pdf'
    if os.path.exists(pdf):
        os.remove(pdf)
    with tempfile.TemporaryDirectory(prefix='deck-lo-') as profile:
        scripts = os.path.join(profile, 'user', 'Scripts', 'python')
        os.makedirs(scripts)
        with open(os.path.join(scripts, 'deck_export.py'), 'w', encoding='utf-8') as f:
            f.write(PDF_MACRO)
        if os.path.isdir(LO_USER_FONTS):  # a fresh profile does not see the fonts installed in the real one
            os.symlink(LO_USER_FONTS, os.path.join(profile, 'user', 'fonts'))
        subprocess.run([soffice, '-env:UserInstallation=file://' + profile, '--headless', '--norestore',
                        'vnd.sun.star.script:deck_export.py$export?language=Python&location=user'],
                       env=dict(os.environ, DECK_SRC=OUT, DECK_DST=pdf),
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    fonts = pdf_fonts(pdf) if os.path.exists(pdf) else None
    if not os.path.exists(pdf) or (fonts is not None and not any('PingFang' in f for f in fonts)):
        # the macro route failed or lost the CJK font: plain conversion with the user's own profile
        print('macro export failed or lost the font; falling back to plain conversion (wider CJK/Latin spacing)')
        subprocess.run([soffice, '--headless', '--convert-to', 'pdf', '--outdir', HERE, OUT], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(pdf)


if __name__ == '__main__':
    build()
    if '--no-pdf' not in sys.argv:
        to_pdf()
