# -*- coding: utf-8 -*-
"""Build the stand-alone part "What Is UI? Simplicity, Cognitive Load and
Visual Hierarchy" from ui_basics_content.py.

Usage (from this folder):
    python build_ui_basics.py ../Mobile_UI_Design_Presentation.pptx UI_Basics_Part.pptx
    python build_ui_basics.py ../Mobile_UI_Design_Presentation.pptx UI_Basics_Part_TR.pptx tr
The "tr" build uses ui_basics_content_tr.py (Turkish translation, same visuals).

The main deck is only used as a design template (cover, title+content
layout, questions and references slides); it is not changed.
Also writes Kaynak_Rehberi_UI_Temelleri.md next to the output.
"""
import copy
import os
import re
import sys

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
LANG = sys.argv[3] if len(sys.argv) > 3 else "en"
if LANG == "tr":
    import ui_basics_content_tr as C
else:
    import ui_basics_content as C
LABELS = getattr(C, "LABELS", {})
import speech_script as SP
import ui_basics_content as _EN
NUM = {k: i for i, k in enumerate(_EN.ORDER, 1)}  # citation numbers for text drawn inside visuals


def L(t):
    """Text drawn on the slides: Turkish when LANG == "tr", else unchanged."""
    return LABELS.get(t, t)


prs = Presentation(TEMPLATE)
src = list(prs.slides)
cover, outline, proto, questions, refs = src[0], src[1], src[2], src[-3], src[-2]
PROTO_TREE = copy.deepcopy(proto.shapes._spTree)
REFS_TREE = copy.deepcopy(refs.shapes._spTree)

NAVY = RGBColor(0x00, 0x20, 0x60)
BLUE = RGBColor(0x2B, 0x5F, 0xD9)
SOFT = RGBColor(0xDC, 0xE6, 0xF7)
PALE = RGBColor(0xF2, 0xF5, 0xFA)
GREY = RGBColor(0x5F, 0x67, 0x73)
LINE = RGBColor(0xC4, 0xCB, 0xD6)
DARK = RGBColor(0x1F, 0x24, 0x2E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
# heat-map scale (always printed together with a text label, never colour alone)
HOT_GOOD = RGBColor(0x2E, 0x8B, 0x57)
HOT_OK = RGBColor(0xA8, 0xD0, 0x8D)
HOT_WARN = RGBColor(0xF2, 0xB3, 0x3D)
HOT_BAD = RGBColor(0xC8, 0x3E, 0x3A)

VX, VY, VW = 7.0, 1.5, 5.5  # visual area (inches), right half of the slide


# ---------------------------------------------------------------- helpers
def ph(slide, idx=None, kind=None):
    for s in slide.placeholders:
        f = s.placeholder_format
        if (idx is not None and f.idx == idx) or (kind and f.type is not None and str(f.type).startswith(kind)):
            return s
    raise KeyError((idx, kind))


def set_title(slide, text):
    p = ph(slide, kind="TITLE").text_frame.paragraphs[0]
    for r in list(p.runs)[1:]:
        r._r.getparent().remove(r._r)
    p.runs[0].text = text


def set_body(slide, items, sizes=(20, 17), bullets=True, align=None, width=None, plain=False, gap=6):
    shape = ph(slide, idx=1)
    if width:
        shape.left, shape.top, shape.width, shape.height = Inches(0.92), Inches(1.55), Inches(width), Inches(4.75)
    tf = shape.text_frame
    tf.word_wrap = True
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    p0 = tf.paragraphs[0]._p
    for child in list(p0):  # drop old runs / breaks / fields of the template text
        if not child.tag.endswith("}pPr"):
            p0.remove(child)
    for i, (level, text) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.level = level
        p.space_before = Pt(gap if level == 0 else 2)
        r = p.add_run()
        r.text = text
        r._r.get_or_add_rPr().set("lang", "en-US")
        r.font.size = Pt(sizes[min(level, len(sizes) - 1)])
        p._p.get_or_add_pPr().set("algn", align or "l")
        if not bullets:
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", "0" if plain else "457200")
            pPr.set("indent", "0" if plain else "-457200")
            bu = pPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}buNone", {})
            later = [c for c in pPr if c.tag.split("}")[1] in ("tabLst", "defRPr", "extLst")]
            # schema order: lnSpc, spcBef, spcAft, bu*, tabLst, defRPr
            if not any(c.tag.endswith("}buNone") for c in pPr):  # a 2nd buNone breaks the slide
                later[0].addprevious(bu) if later else pPr.append(bu)


def clone_slide(tree):
    s = prs.slides.add_slide(proto.slide_layout)
    sp = s.shapes._spTree
    for child in list(sp):
        sp.remove(child)
    for child in copy.deepcopy(tree):
        sp.append(child)
    return s


def set_slide_number(slide, n):
    ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    for fld in slide.shapes._spTree.iter(ns + "fld"):
        for el in fld.iter(ns + "t"):
            el.text = str(n)


def text(slide, x, y, w, h, t, size=14, color=DARK, bold=False, italic=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, Inches(0.03))
    for i, line in enumerate(t.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        f = r.font
        f.size, f.bold, f.italic = Pt(size), bold, italic
        f.color.rgb = color
        if font:
            f.name = font
    return tb


def box(slide, x, y, w, h, fill=None, line=None, t="", size=14, color=DARK, bold=False,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, align=PP_ALIGN.CENTER, font=None, radius=None, lw=1.0):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
    s.shadow.inherit = False
    tf = s.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, Inches(0.04))
    for i, line_t in enumerate(t.split("\n") if t else []):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line_t
        r.font.size, r.font.bold = Pt(size), bold
        r.font.color.rgb = color
        if font:
            r.font.name = font
    return s


def phone(slide, x, y, w, h):
    """Draw a phone outline; return the screen rectangle (x, y, w, h)."""
    box(slide, x, y, w, h, fill=DARK, radius=0.12)
    m, top, bottom = 0.09, 0.32, 0.3
    box(slide, x + w / 2 - 0.3, y + 0.12, 0.6, 0.07, fill=GREY, radius=0.5)
    sx, sy, sw, sh = x + m, y + top, w - 2 * m, h - top - bottom
    box(slide, sx, sy, sw, sh, fill=WHITE, shape=MSO_SHAPE.RECTANGLE)
    return sx, sy, sw, sh


def caption(slide, t):
    text(slide, VX, 6.3, VW, 0.5, t, size=10, color=GREY, italic=True)


def style_chart(chart, size=12):
    chart.font.size = Pt(size)
    chart.font.color.rgb = DARK


# ---------------------------------------------------------------- visuals
def ui_diagram(s):
    text(s, VX, VY, VW, 0.4, L("The UI sits between the user and the system"), 14, NAVY, bold=True, align=PP_ALIGN.CENTER)
    box(s, 7.0, 3.05, 1.25, 1.25, fill=SOFT, line=NAVY, t=L("User"), size=16, color=NAVY, bold=True, shape=MSO_SHAPE.OVAL)
    sx, sy, sw, sh = phone(s, 8.85, 2.0, 1.85, 3.45)
    text(s, sx, sy + 0.05, sw, 0.35, L("User Interface"), 12, NAVY, bold=True, align=PP_ALIGN.CENTER)
    for i, (k, v) in enumerate([(L("See"), L("screens, icons, text")), (L("Touch"), L("buttons, gestures")), (L("Hear / feel"), L("sound, vibration"))]):
        box(s, sx + 0.08, sy + 0.5 + i * 0.85, sw - 0.16, 0.72, fill=PALE, line=LINE, t=f"{k}\n{v}", size=10, color=DARK, radius=0.15)
    box(s, 11.3, 3.05, 1.2, 1.25, fill=NAVY, t=L("System\n(app, data)"), size=13, color=WHITE, bold=True, radius=0.15)
    for x0 in (8.27, 10.7):
        box(s, x0 + 0.02, 3.2, 0.56, 0.32, fill=BLUE, shape=MSO_SHAPE.RIGHT_ARROW)
        box(s, x0 + 0.02, 3.82, 0.56, 0.32, fill=GREY, shape=MSO_SHAPE.LEFT_ARROW)
    text(s, VX, 5.6, VW, 0.3, L("→  Input means tapping, typing or speaking"), 12, BLUE, bold=True, align=PP_ALIGN.CENTER)
    text(s, VX, 5.9, VW, 0.3, L("←  Output is a new screen, a sound or a vibration"), 12, GREY, bold=True, align=PP_ALIGN.CENTER)


def complexity_matrix(s):
    for i, (big, small) in enumerate([("119", "real websites"), ("50 ms", "complexity already\naffects ratings"), ("17 ms", "still an effect\n(study 2)")]):
        b = box(s, VX + i * 1.87, VY, 1.75, 1.15, fill=PALE, line=LINE, radius=0.1)
        text(s, VX + i * 1.87, VY + 0.05, 1.75, 0.5, big, 22, NAVY, bold=True, align=PP_ALIGN.CENTER)
        text(s, VX + i * 1.87, VY + 0.55, 1.75, 0.6, small, 10, GREY, align=PP_ALIGN.CENTER)
    cx, cw, ch, y0 = 8.4, 2.02, 1.38, 3.2
    text(s, cx, y0 - 0.42, cw, 0.4, "Low complexity", 12, NAVY, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.BOTTOM)
    text(s, cx + cw + 0.06, y0 - 0.42, cw, 0.4, "High complexity", 12, NAVY, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.BOTTOM)
    text(s, VX, y0, 1.35, ch, "Familiar layout\n(high prototypicality)", 11, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, VX, y0 + ch + 0.06, 1.35, ch, "Unusual layout\n(low prototypicality)", 11, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    box(s, cx, y0, cw, ch, fill=NAVY, t="Most appealing", size=16, color=WHITE, bold=True, shape=MSO_SHAPE.RECTANGLE)
    for (c, r) in ((1, 0), (0, 1), (1, 1)):
        box(s, cx + c * (cw + 0.06), y0 + r * (ch + 0.06), cw, ch, fill=PALE, line=LINE, t="Less appealing", size=13, color=GREY, shape=MSO_SHAPE.RECTANGLE)


def memory_chart(s):
    text(s, VX, VY, VW, 0.4, L("How many items can we keep in mind?"), 14, NAVY, bold=True)
    x0, unit = 8.55, 0.37
    rows = [("Miller 1956", 7, 5, 9, L("7 ± 2 items")), ("Cowan 2001", 4, 3, 5, L("about 4 chunks"))]
    for i, (lab, v, lo, hi, note) in enumerate(rows):
        y = 2.1 + i * 0.85
        text(s, VX, y, 1.5, 0.5, lab, 13, DARK, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        box(s, x0, y + 0.05, v * unit, 0.4, fill=NAVY if i else BLUE, shape=MSO_SHAPE.RECTANGLE)
        box(s, x0 + lo * unit, y + 0.235, (hi - lo) * unit, 0.03, fill=DARK, shape=MSO_SHAPE.RECTANGLE)
        for e in (lo, hi):
            box(s, x0 + e * unit - 0.015, y + 0.1, 0.03, 0.3, fill=DARK, shape=MSO_SHAPE.RECTANGLE)
        text(s, x0 + hi * unit + 0.1, y, 1.4, 0.5, note, 11, GREY, anchor=MSO_ANCHOR.MIDDLE)
    box(s, x0, 3.82, 10 * unit, 0.015, fill=LINE, shape=MSO_SHAPE.RECTANGLE)
    for t in range(0, 11, 2):
        text(s, x0 + t * unit - 0.2, 3.85, 0.4, 0.3, str(t), 10, GREY, align=PP_ALIGN.CENTER)
    text(s, VX, 4.35, VW, 0.35, L("Grouping makes a phone number easier to remember"), 13, NAVY, bold=True)
    box(s, VX, 4.75, 3.3, 0.55, fill=PALE, line=LINE, t="05321234567", size=18, color=DARK, font="Consolas", radius=0.1)
    text(s, VX + 3.45, 4.75, 2.0, 0.55, L("11 separate digits"), 12, GREY, anchor=MSO_ANCHOR.MIDDLE)
    box(s, VX, 5.45, 3.3, 0.55, fill=SOFT, line=NAVY, t="0532  123  45  67", size=18, color=NAVY, bold=True, font="Consolas", radius=0.1)
    text(s, VX + 3.45, 5.45, 2.0, 0.55, L("4 chunks, much easier"), 12, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)


def before_after(s):
    for col, (x, label) in enumerate([(7.25, L("Before, 9 equal choices")), (10.05, L("After, one main action"))]):
        text(s, x - 0.2, VY, 2.6, 0.35, label, 13, NAVY if col else GREY, bold=True, align=PP_ALIGN.CENTER)
        sx, sy, sw, sh = phone(s, x, 1.95, 2.2, 4.2)
        if col == 0:
            names = [L("Book"), L("Hotels"), L("Offers"), L("Cars"), L("Map"), L("Tips"), L("Help"), L("News"), L("Login")]
            bw, bh = (sw - 0.4) / 3, 0.62
            for i, n in enumerate(names):
                r, c = divmod(i, 3)
                box(s, sx + 0.1 + c * (bw + 0.1), sy + 0.3 + r * (bh + 0.12), bw, bh, fill=SOFT, t=n, size=9, color=DARK, radius=0.15)
            for i in range(4):
                box(s, sx + 0.12, sy + 2.65 + i * 0.17, sw - 0.24 - (i % 2) * 0.4, 0.07, fill=LINE, shape=MSO_SHAPE.RECTANGLE)
        else:
            text(s, sx + 0.1, sy + 0.2, sw - 0.2, 0.4, L("Where to?"), 15, DARK, bold=True)
            box(s, sx + 0.1, sy + 0.7, sw - 0.2, 0.42, fill=PALE, line=LINE, t=L("Istanbul → Ankara"), size=10, color=DARK, radius=0.2, align=PP_ALIGN.LEFT)
            box(s, sx + 0.1, sy + 1.22, sw - 0.2, 0.42, fill=PALE, line=LINE, t=L("Fri, 5 Dec · 1 adult"), size=10, color=DARK, radius=0.2, align=PP_ALIGN.LEFT)
            box(s, sx + 0.1, sy + 2.25, sw - 0.2, 0.55, fill=BLUE, t=L("Search trips"), size=13, color=WHITE, bold=True, radius=0.25)
            text(s, sx + 0.1, sy + 2.9, sw - 0.2, 0.3, L("More options"), 9, BLUE, align=PP_ALIGN.CENTER)


def hierarchy_phone(s):
    sx, sy, sw, sh = phone(s, 7.3, 1.55, 2.55, 4.6)
    text(s, sx + 0.12, sy + 0.15, sw - 0.24, 0.6, L("Your trip to Ankara"), 18, DARK, bold=True)
    box(s, sx + 0.12, sy + 0.95, sw - 0.24, 1.5, fill=PALE, line=LINE, radius=0.08)
    for i, t in enumerate([L("Fri, 5 Dec · 09:30"), L("Seat 12A · Bus 214"), L("Arrival 14:10")]):
        text(s, sx + 0.22, sy + 1.05 + i * 0.42, sw - 0.44, 0.35, t, 10, GREY)
    box(s, sx + 0.12, sy + 2.75, sw - 0.24, 0.6, fill=BLUE, t=L("Pay now"), size=15, color=WHITE, bold=True, radius=0.25)
    text(s, sx + 0.12, sy + 3.45, sw - 0.24, 0.3, L("Change booking"), 9, GREY, align=PP_ALIGN.CENTER)
    marks = [(sy + 0.25, "1"), (sy + 2.85, "2"), (sy + 1.5, "3")]
    for yy, n in marks:
        box(s, sx + sw + 0.2, yy, 0.38, 0.38, fill=NAVY, t=n, size=13, color=WHITE, bold=True, shape=MSO_SHAPE.OVAL)
    legend = [("1", L("Size"), L("the biggest text is read first")),
              ("2", L("Contrast"), L("the main button has the strongest contrast")),
              ("3", L("Grouping"), L("related details sit in one card"))]
    for i, (n, k, v) in enumerate(legend):
        y = 2.0 + i * 1.15
        box(s, 10.55, y, 0.38, 0.38, fill=NAVY, t=n, size=13, color=WHITE, bold=True, shape=MSO_SHAPE.OVAL)
        text(s, 11.0, y - 0.05, 1.55, 0.35, k, 13, NAVY, bold=True)
        text(s, 11.0, y + 0.3, 1.55, 0.7, v, 10, GREY)


def grip_chart(s):
    cd = CategoryChartData()
    cd.categories = ["One hand", "Cradled", "Two hands"]
    cd.add_series("Share of people touching the screen", (49, 36, 15))
    gf = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, Inches(VX), Inches(VY), Inches(3.4), Inches(3.4), cd)
    ch = gf.chart
    style_chart(ch, 12)
    ch.has_legend = False
    plot = ch.plots[0]
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.number_format, dl.number_format_is_linked = L('0"%"'), False
    dl.font.size, dl.font.bold = Pt(14), True
    dl.font.color.rgb = WHITE
    for pt, col in zip(plot.series[0].points, (NAVY, BLUE, GREY)):
        pt.format.fill.solid()
        pt.format.fill.fore_color.rgb = col
    text(s, VX + 0.95, VY + 1.75, 1.5, 0.6, "n = 780", 13, GREY, bold=True, align=PP_ALIGN.CENTER)
    legend = [(NAVY, "49 %  one hand", "thumb does the work"),
              (BLUE, "36 %  cradled", "one hand holds, other taps"),
              (GREY, "15 %  two hands", "e.g. typing with both thumbs")]
    for i, (col, k, v) in enumerate(legend):
        y = VY + 0.45 + i * 0.9
        box(s, 10.55, y + 0.05, 0.28, 0.28, fill=col, shape=MSO_SHAPE.RECTANGLE)
        text(s, 10.92, y, 1.65, 0.35, k, 13, DARK, bold=True)
        text(s, 10.92, y + 0.33, 1.65, 0.45, v, 10, GREY)
    box(s, VX, 5.1, VW, 1.05, fill=SOFT, line=NAVY, radius=0.1)
    text(s, VX + 0.15, 5.12, 1.5, 1.0, "75 %", 30, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, VX + 1.65, 5.12, VW - 1.8, 1.0, "of users touch the screen only with one thumb (Hoober, 2017)", 13, DARK, anchor=MSO_ANCHOR.MIDDLE)


def touch_heatmap(s):
    sx, sy, sw, sh = phone(s, 7.05, 1.5, 2.6, 4.7)
    cols = [0.2, 0.6, 0.2]
    rows = [0.17, 0.66, 0.17]
    cells = {
        (0, 0): (HOT_BAD, "12 mm", WHITE), (0, 1): (HOT_WARN, L("10–12 mm\napart"), DARK), (0, 2): (HOT_BAD, "12 mm", WHITE),
        (1, 0): (HOT_OK, "", DARK), (1, 1): (HOT_GOOD, L("7 mm\n\nmost\npreferred,\nmost\naccurate"), WHITE), (1, 2): (HOT_OK, "", DARK),
        (2, 0): (HOT_BAD, "12 mm", WHITE), (2, 1): (HOT_WARN, L("10–12 mm\napart"), DARK), (2, 2): (HOT_BAD, "12 mm", WHITE),
    }
    y = sy
    for r, rh in enumerate(rows):
        x = sx
        for c, cw in enumerate(cols):
            fill, t, fc = cells[(r, c)]
            box(s, x, y, cw * sw, rh * sh, fill=fill, line=WHITE, t=t, size=12 if r == 1 and c == 1 else 9,
                color=fc, bold=True, shape=MSO_SHAPE.RECTANGLE, lw=1.5)
            x += cw * sw
        y += rh * sh
    text(s, 9.95, VY, 2.6, 0.6, L("Size and spacing for accurate taps"), 13, NAVY, bold=True)
    legend = [(HOT_GOOD, L("Centre, about 7 mm"), L("preferred for looking and tapping, most accurate")),
              (HOT_OK, L("Sides"), L("slightly harder than the centre")),
              (HOT_WARN, L("Top and bottom edges"), L("10–12 mm between buttons, much harder than the sides") + f" [{NUM['hoober13b']}]"),
              (HOT_BAD, L("Corners, about 12 mm"), L("least accurate area"))]
    for i, (col, k, v) in enumerate(legend):
        yy = 2.2 + i * 0.85
        box(s, 9.95, yy + 0.04, 0.3, 0.3, fill=col, shape=MSO_SHAPE.RECTANGLE)
        text(s, 10.35, yy, 2.2, 0.35, k, 12, DARK, bold=True)
        text(s, 10.35, yy + 0.32, 2.2, 0.5, v, 10, GREY)
    box(s, 9.95, 5.55, 2.55, 0.7, fill=PALE, line=LINE, t=L("With one hand and a bag,\nfar corner errors can be > 30 mm") + f" [{NUM['hoober17c']}]", size=10, color=DARK, radius=0.1)


def attention_chart(s):
    cd = CategoryChartData()
    cd.categories = [L("1st screen"), L("2nd screen"), L("Rest of page")]
    cd.add_series(L("Share of viewing time (2018)"), (57, 17, 26))
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(VX), Inches(VY), Inches(VW), Inches(3.75), cd)
    ch = gf.chart
    style_chart(ch, 12)
    ch.has_legend = False
    ch.has_title = True
    ch.chart_title.text_frame.text = L("Share of viewing time on a page (2018)")
    ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
    ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
    ch.chart_title.text_frame.paragraphs[0].runs[0].font.color.rgb = NAVY
    va = ch.value_axis
    va.maximum_scale, va.minimum_scale, va.major_unit = 70, 0, 10
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = LINE
    va.tick_labels.number_format, va.tick_labels.number_format_is_linked = L('0"%"'), False
    va.tick_labels.font.size = Pt(10)
    va.format.line.fill.background()
    plot = ch.plots[0]
    plot.gap_width = 60
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.number_format, dl.number_format_is_linked = L('0"%"'), False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    dl.font.size, dl.font.bold = Pt(14), True
    for pt, col in zip(plot.series[0].points, (NAVY, BLUE, LINE)):
        pt.format.fill.solid()
        pt.format.fill.fore_color.rgb = col
    box(s, VX, 5.4, VW, 0.75, fill=SOFT, line=NAVY, radius=0.1,
        t=L("81 % of the time was on the first three screens.\nIn 2010 the first screen got 80 %."), size=12, color=NAVY, bold=True)


def summary_phone(s):
    sx, sy, sw, sh = phone(s, 7.3, 1.55, 2.5, 4.6)
    zones = [(0.0, 0.22, SOFT, "Title + key info"), (0.22, 0.58, PALE, "Main content\n+ key action"), (0.8, 0.2, SOFT, "Navigation\n(bigger targets)")]
    for top, frac, col, t in zones:
        box(s, sx, sy + top * sh, sw, frac * sh, fill=col, line=WHITE, t=t, size=11, color=NAVY, bold=True, shape=MSO_SHAPE.RECTANGLE, lw=2)
    box(s, sx + 0.25, sy + 0.62 * sh, sw - 0.5, 0.45, fill=BLUE, t="Main action", size=12, color=WHITE, bold=True, radius=0.3)
    notes = [(sy + 0.05, "Top", "gets the most attention: put the most important content here"),
             (sy + 0.3 * sh, "Centre", "preferred and most accurate for tapping: key actions"),
             (sy + 0.78 * sh, "Edges", "least accurate: secondary actions, bigger targets")]
    for yy, k, v in notes:
        box(s, sx + sw + 0.2, yy + 0.18, 0.45, 0.03, fill=NAVY, shape=MSO_SHAPE.RECTANGLE)
        text(s, 10.6, yy, 1.9, 0.35, k, 13, NAVY, bold=True)
        text(s, 10.6, yy + 0.32, 1.9, 0.75, v, 10, GREY)


VISUALS = {f.__name__: f for f in (ui_diagram, complexity_matrix, memory_chart, before_after, hierarchy_phone,
                                    grip_chart, touch_heatmap, attention_chart, summary_phone)}

# ---------------------------------------------------------------- cover
for shape in cover.shapes:
    if not shape.has_text_frame:
        continue
    tf = shape.text_frame
    full = tf.text
    if full.strip() == "User Interface Design for Mobile Applications":
        p = tf.paragraphs[0]
        p.runs[0].text = C.TITLE
        for r in p.runs[1:]:
            r.text = ""
        tf.word_wrap = True
        p.runs[0].font.size = Pt(30)
    elif "Presenter" in full:
        p = tf.paragraphs[0]
        p.runs[0].text = L("Presenter: [Your Name]")
        for r in list(p.runs)[1:]:
            r._r.getparent().remove(r._r)
cover.notes_slide.notes_text_frame.text = f"{L('SCRIPT')}\n\n{SP.SPEECH[0][LANG]}\n\n" + (getattr(C, "COVER_NOTE", None) or (
    "This part is about the basics of UI: what a UI is, simplicity, cognitive load and visual hierarchy. "
    "It is a stand-alone part of the topic '" + C.SUBTITLE + "'."))

# ---------------------------------------------------------------- outline
set_title(outline, L("Outline of this part"))
set_body(outline, [(0, f"{i}.  {t}") for i, (_, t) in enumerate(C.OUTLINE, 1)], sizes=(22,), bullets=False, plain=True, gap=12)
outline.notes_slide.notes_text_frame.text = f"{L('SCRIPT')}\n\n{SP.SPEECH[1][LANG]}"

# ---------------------------------------------------------------- content
content = []
for i, d in enumerate(C.SLIDES):
    s = proto if i == 0 else clone_slide(PROTO_TREE)
    set_title(s, d["title"])
    set_body(s, d["bullets"], sizes=(18, 16), width=5.85, bullets=False, plain=True, gap=16)
    VISUALS[d["visual"]](s)
    caption(s, d["caption"])
    s.notes_slide.notes_text_frame.text = (
        f"{L('SCRIPT')}\n\n{d['script']}\n\n{L('SOURCES FOR THIS SLIDE')}\n" + "\n".join("• " + x for x in d["sources"]))
    content.append(s)

# ---------------------------------------------------------------- questions / references
if LANG == "tr":
    set_title(questions, L("Questions"))
    set_title(refs, L("References"))
set_body(questions, [(0, L("Thank you for listening!")), (0, L("Do you have any questions?"))], sizes=(28,), bullets=False, align="l")
questions.notes_slide.notes_text_frame.text = f"{L('SCRIPT')}\n\n{SP.SPEECH[8][LANG]}\n\n" + L("Possible questions and short answers:") + "\n\n" + "\n\n".join(f"{L('Q')}: {q}\n{L('A')}: {a}" for q, a in C.QA)

half = (len(C.REFERENCES) + 1) // 2
items = [(0, f"[{i}] {r}") for i, r in enumerate(C.REFERENCES, 1)]
set_body(refs, items[:half], sizes=(13,), bullets=False, align="l")
refs2 = clone_slide(REFS_TREE)
set_title(refs2, L("References (cont.)"))
set_body(refs2, items[half:], sizes=(13,), bullets=False, align="l")

# ---------------------------------------------------------------- order, drop unused template slides
order = [cover, outline] + content + [questions, refs, refs2]
keep = {id(s.part) for s in order}
lst = prs.slides._sldIdLst
by_part = {prs.part.related_part(e.rId): e for e in list(lst)}
for e in list(lst):
    lst.remove(e)
for part, e in by_part.items():
    if id(part) not in keep:
        prs.part.drop_rel(e.rId)
for n, s in enumerate(order, 1):
    lst.append(by_part[s.part])
    set_slide_number(s, n)

prs.save(OUT)
print("saved", OUT, "slides:", len(order))

# ---------------------------------------------------------------- Turkish source guide
words = sum(len(re.findall(r"\S+", d["script"])) for d in C.SLIDES)
lines = [
    f"# Kaynak Rehberi – {C.TITLE}",
    "",
    "Bu dosya ayrı (bağımsız) bölümün kaynak rehberidir: What is UI, sadelik ve bilişsel yük, görsel hiyerarşi.",
    "Önceki 3 konuşmacılı desteden (`../Mobile_UI_Design_Presentation.pptx`) ayrıdır; o desteye dokunulmadı.",
    "Tüm slayt metinleri kaynaklardan kendi cümlelerimizle yazıldı. Köşeli parantezdeki numaralar ([1], [2] …) References slaytındaki numaralardır.",
    "Her slaytın sağındaki görselin altında da kaynağı yazıyor (\"Data: …\" / \"Source: …\"). Grafikler ve ısı haritası kaynaktaki sayılarla bizim tarafımızdan çizildi; kaynakların kendi resimleri kopyalanmadı.",
    "",
    f"Konuşma süresi: {words} kelime ≈ {words / 120:.1f} dk (~120 kelime/dk).",
    "",
    "## Slayt slayt kaynaklar",
    "",
]
for i, d in enumerate(C.SLIDES, 3):
    lines += [f"### Slayt {i} – {d['title']}", "", d["tr"], "", f"**Görselin altındaki kaynak satırı:** {d['caption']}", "",
              "**Kaynak detayı:**", ""]
    lines += ["- " + x for x in d["sources"]]
    lines += ["", "**Slayttaki maddeler:**", ""]
    lines += [("  " * lvl) + "- " + t for lvl, t in d["bullets"]]
    lines += ["", "**Konuşma metni (İngilizce):**", ""]
    lines += ["> " + para for para in d["script"].split("\n\n")]
    lines += [""]
lines += ["## Olası sorular ve cevaplar", ""]
for q, a in C.QA:
    lines += [f"- **{q}**  ", f"  {a}"]
lines += ["", "## References (IEEE)", ""]
lines += [f"{i}. [{i}] {r}" for i, r in enumerate(C.REFERENCES, 1)]
if LANG == "tr":
    sys.exit(0)  # the source guide is written by the English build only
guide = os.path.join(os.path.dirname(os.path.abspath(OUT)), "Kaynak_Rehberi_UI_Temelleri.md")
with open(guide, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("wrote", guide)
