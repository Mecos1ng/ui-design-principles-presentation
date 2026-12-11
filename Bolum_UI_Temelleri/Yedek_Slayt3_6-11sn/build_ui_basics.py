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
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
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
# Part 1 colour of the team deck
ACCENT = RGBColor(0x6B, 0x4F, 0xC8)
ACCENT2 = RGBColor(0xB3, 0xA4, 0xE6)
TINT = RGBColor(0xEF, 0xEB, 0xFA)
MUTED = RGBColor(0xD9, 0xDD, 0xE5)
PRESENTER = "Mustafa Emir Çil"
# heat-map scale (always printed together with a text label, never colour alone)
HOT_GOOD = RGBColor(0x26, 0x78, 0x4A)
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


def phone(slide, x, y, w, h, color):
    """Outlined phone in the given colour; return the usable screen (x, y, w, h)."""
    box(slide, x, y, w, h, fill=WHITE, line=color, radius=0.1, lw=2.25)
    box(slide, x + w / 2 - 0.3, y + 0.12, 0.6, 0.07, fill=color, radius=0.5)
    return x + 0.15, y + 0.32, w - 0.3, h - 0.52


def caption(slide, t):
    text(slide, VX, 6.3, VW, 0.5, t, size=10, color=GREY, italic=True)


def style_chart(chart, size=12):
    chart.font.size = Pt(size)
    chart.font.color.rgb = DARK


# ---------------------------------------------------------------- visuals
# Same visual language as the team deck: purple for Part 1, UML-style boxes,
# outlined phones, numbered circles, a ring chart and pale cards.
CENTER, MID = PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE
RECT, OVAL = MSO_SHAPE.RECTANGLE, MSO_SHAPE.OVAL


def arrow(s, x1, y1, x2, y2, color=ACCENT, w=1.75, head=True):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(w)
    if head:
        ln = c.line._get_or_add_ln()
        ln.append(ln.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd", {"type": "triangle"}))


def circle(s, x, y, d, t="", fill=ACCENT, line=None, size=14, color=WHITE):
    return box(s, x, y, d, d, fill=fill, line=line, t=t, size=size, color=color, bold=True, shape=OVAL, lw=1.5)


class _Into:
    """Lets the drawing helpers add shapes into a group instead of the slide."""
    def __init__(self, grp):
        self.shapes = grp.shapes


def ui_diagram(s):
    """Full-width UML boxes on top; UI-inside-UX circles at the bottom right.

    Drawn as four groups (user, ux, ui, app) so slide 3 can show them one by
    one; returns {name: group shape}."""
    g = {k: s.shapes.add_group_shape() for k in ("user", "ux", "ui", "app")}
    for k, grp in g.items():
        grp.name = f"Diagram {k}"
    y, h, w = 1.45, 1.95, 3.0
    boxes = [("user", 0.92, NAVY, "«actor»", L("User"), [L("sees"), L("touches, types, speaks"), L("listens and feels")]),
             ("ui", 5.17, ACCENT, "«boundary»", L("User interface (UI)"), [L("physical: screen, buttons"), L("logical: menus, icons, text"), L("sound and vibration")]),
             ("app", 9.42, NAVY, "«system»", L("App and data"), [L("processes the input"), L("stores the data"), L("returns a result")])]
    for key, x, col, stereo, name, items in boxes:
        t = _Into(g[key])
        box(t, x, y, w, h, fill=WHITE, line=col, shape=RECT, lw=2)
        box(t, x, y, w, 0.72, fill=col, shape=RECT)
        text(t, x, y + 0.04, w, 0.27, L(stereo), 11, WHITE, italic=True, align=CENTER)
        text(t, x, y + 0.29, w, 0.4, name, 16, WHITE, bold=True, align=CENTER)
        text(t, x + 0.15, y + 0.82, w - 0.3, 1.1, "\n".join("+ " + i for i in items), 13, DARK)
    # forward arrows appear with the box they point to (input with UI,
    # request with App); the return arrows (output, response) come with App
    for x, fwd, ret, key in ((3.92, L("input"), L("output"), "ui"), (8.17, L("request"), L("response"), "app")):
        t = _Into(g[key])
        text(t, x, y + 0.42, 1.25, 0.3, fwd, 12, ACCENT, bold=True, align=CENTER)
        arrow(t, x + 0.08, y + 0.78, x + 1.17, y + 0.78)
        t = _Into(g["app"])
        arrow(t, x + 1.17, y + 1.3, x + 0.08, y + 1.3, GREY)
        text(t, x, y + 1.34, 1.25, 0.3, ret, 12, GREY, bold=True, align=CENTER)
    t = _Into(g["ux"])
    box(t, 8.6, 3.75, 3.82, 2.45, fill=TINT, line=ACCENT, shape=OVAL, lw=1.5)
    text(t, 8.9, 3.95, 3.22, 0.6, L("User experience (UX)\nthe whole experience"), 13, ACCENT, bold=True, align=CENTER)
    box(t, 9.56, 4.75, 1.9, 1.15, fill=ACCENT, t=L("UI\none part of it"), size=13, color=WHITE, bold=True, shape=OVAL)
    return g


# ---------------------------------------------------------------- slide 3 timeline
# The diagram builds itself when the slide opens (no clicks): seconds after
# the slide appears -> groups that fade in. A small seconds counter next to
# the slide number lets the speaker tap the phone remote (../kumanda.html)
# at the same moment. Keep in step with speech_script.py (slide 3 tip).
UI_TIMELINE = [(6, ("ux", "user")), (11, ("ui",)), (12, ("app",))]
COUNTER_END = 13  # the counter shows 0s ... 12s, then hides


def add_timeline(slide, groups):
    P = "http://schemas.openxmlformats.org/presentationml/2006/main"
    nid = iter(range(5, 10000))  # 1-4: root, main sequence and the two outer pars
    pars, bld = [], []

    def set_vis(spid, val, delay):
        return (f'<p:set><p:cBhvr><p:cTn id="{next(nid)}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
                f'<p:to><p:strVal val="{val}"/></p:to></p:set>')

    def effect(spid, delay, cls, grp, fade):
        cid = next(nid)
        inner = set_vis(spid, "visible" if cls == "entr" else "hidden", 0)
        if fade:
            inner += (f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{next(nid)}" dur="600"/>'
                      f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>')
        preset = 10 if fade else 1
        return (f'<p:par><p:cTn id="{cid}" presetID="{preset}" presetClass="{cls}" presetSubtype="0" fill="hold" grpId="{grp}" nodeType="withEffect">'
                f'<p:stCondLst><p:cond delay="{int(delay * 1000)}"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>')

    for sec, keys in UI_TIMELINE:
        for k in keys:
            pars.append(effect(groups[k].shape_id, sec, "entr", 0, True))

    # seconds counter, 5 px to the right of the slide number's text
    num = next(sh for sh in slide.placeholders if "SLIDE_NUMBER" in str(sh.placeholder_format.type))
    x = (num.left + num.width) / 914400 - 0.1 + 5 / 96   # right-aligned text, 0.1 in inset
    for t in range(COUNTER_END):
        tb = text(slide, x, num.top / 914400, 0.3, num.height / 914400, f"{t}s", 11, ACCENT, bold=True, anchor=MID)
        tb.text_frame.margin_left = tb.text_frame.margin_right = 0
        tb.name = f"Counter {t}s"
        pars.append(effect(tb.shape_id, t, "entr", 0, False))
        pars.append(effect(tb.shape_id, t + 1, "exit", 1, False))
        bld += [f'<p:bldP spid="{tb.shape_id}" grpId="0" animBg="1"/>', f'<p:bldP spid="{tb.shape_id}" grpId="1" animBg="1"/>']

    xml = (f'<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
           '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
           f'<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'
           f'<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
           + "".join(pars) +
           '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
           '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
           '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
           '</p:childTnLst></p:cTn></p:par></p:tnLst>'
           + (f'<p:bldLst>{"".join(bld)}</p:bldLst>' if bld else "") + '</p:timing>')
    from lxml import etree
    sld = slide._element
    for old in sld.findall(f"{{{P}}}timing"):
        sld.remove(old)
    el = etree.fromstring(xml)
    after = sld.find(f"{{{P}}}transition")
    if after is None:
        after = sld.find(f"{{{P}}}clrMapOvr")
    after.addnext(el) if after is not None else sld.find(f"{{{P}}}cSld").addnext(el)


def memory_chart(s):
    """One circle per remembered item, then the phone-number example."""
    text(s, VX, VY, VW, 0.4, L("How many items can we keep in mind?"), 16, ACCENT, bold=True)
    d, step = 0.4, 0.46
    for i, (lab, lo, v, hi, note) in enumerate([("Miller 1956", 5, 7, 9, L("7 ± 2 items")), ("Cowan 2001", 3, 4, 5, L("about 4 chunks"))]):
        y = 2.05 + i * 0.95
        text(s, VX, y - 0.08, 1.35, 0.32, lab, 13, DARK, bold=True)
        text(s, VX, y + 0.2, 1.35, 0.32, note, 12, GREY)
        for k in range(hi):
            solid = k < v
            circle(s, 8.38 + k * step, y, d, str(k + 1), fill=ACCENT if solid else WHITE, line=ACCENT, size=12, color=WHITE if solid else ACCENT)
    text(s, VX, 3.78, VW, 0.3, L("Filled: typical limit. Empty: top of the range (5–9 and 3–5)."), 12, GREY, italic=True)
    text(s, VX, 4.3, VW, 0.35, L("Grouping makes a phone number easier to remember"), 14, ACCENT, bold=True)
    dw = 0.3
    for k, ch in enumerate("05321234567"):
        box(s, VX + k * (dw + 0.04), 4.75, dw, 0.5, fill=MUTED, t=ch, size=15, color=DARK, bold=True, radius=0.15)
    text(s, VX + 3.85, 4.75, 1.65, 0.5, L("11 separate digits"), 12, GREY, anchor=MID)
    x = VX
    for g in ("0532", "123", "45", "67"):
        w = len(g) * 0.24 + 0.2
        box(s, x, 5.5, w, 0.5, fill=ACCENT, t=g, size=15, color=WHITE, bold=True, radius=0.2)
        x += w + 0.1
    text(s, VX + 3.85, 5.5, 1.65, 0.5, L("4 chunks, easier"), 12, ACCENT, bold=True, anchor=MID)


def before_after(s):
    """Nine equal choices against one main action."""
    for col, x, title, verdict in ((GREY, 7.25, L("9 choices"), L("slower decision")), (ACCENT, 10.05, L("1 main action"), L("faster decision"))):
        sx, sy, sw, sh = phone(s, x, 1.5, 2.2, 3.95, col)
        if col == GREY:
            names = [L("Book"), L("Hotels"), L("Offers"), L("Cars"), L("Map"), L("Tips"), L("Help"), L("News"), L("Login")]
            sx, sw = sx - 0.05, sw + 0.1
            bw = (sw - 0.08) / 3
            for i, n in enumerate(names):
                r, c = divmod(i, 3)
                box(s, sx + c * (bw + 0.04), sy + 0.25 + r * 0.95, bw, 0.85, fill=MUTED, t=n, size=12, color=DARK, radius=0.15)
        else:
            text(s, sx, sy + 0.2, sw, 0.4, L("Where to?"), 18, DARK, bold=True)
            for k, t in enumerate((L("Istanbul → Ankara"), L("Fri, 4 Dec · 1 adult"))):
                box(s, sx, sy + 0.75 + k * 0.52, sw, 0.42, fill=WHITE, line=LINE, t=t, size=12, color=DARK, radius=0.2)
            box(s, sx, sy + 2.0, sw, 0.65, fill=ACCENT, t=L("Search trips"), size=15, color=WHITE, bold=True, radius=0.25)
            text(s, sx, sy + 2.75, sw, 0.3, L("More options"), 12, GREY, align=CENTER)
        text(s, x - 0.25, 5.5, 2.7, 0.35, title, 15, col, bold=True, align=CENTER)
        text(s, x - 0.25, 5.83, 2.7, 0.3, verdict, 12, DARK, italic=True, align=CENTER)


def hierarchy_phone(s):
    """Phone screen with numbered callouts in reading order."""
    px, pw = 7.1, 2.5
    sx, sy, sw, sh = phone(s, px, 1.5, pw, 4.6, ACCENT)
    text(s, sx, sy + 0.12, sw, 0.75, L("Your trip to Ankara"), 20, DARK, bold=True)
    box(s, sx, sy + 1.1, sw, 0.7, fill=ACCENT, t=L("Pay now"), size=17, color=WHITE, bold=True, radius=0.25)
    box(s, sx, sy + 2.1, sw, 1.35, fill=MUTED, radius=0.08)
    for i, t in enumerate([L("Fri, 4 Dec · 09:30"), L("Seat 12A · Bus 214"), L("Arrival 14:10")]):
        text(s, sx + 0.1, sy + 2.2 + i * 0.39, sw - 0.2, 0.35, t, 12, DARK)
    for n, dy, k, v in (("1", 0.3, L("Size"), L("the biggest text is read first")),
                        ("2", 1.25, L("Contrast"), L("the only bright colour stands out")),
                        ("3", 2.55, L("Grouping"), L("related details sit in one card"))):
        y = sy + dy
        arrow(s, 10.05, y + 0.21, px + pw + 0.04, y + 0.21, LINE, 1.5)
        circle(s, 10.05, y, 0.42, n, size=15)
        text(s, 10.6, y - 0.06, 1.95, 0.32, k, 15, ACCENT, bold=True)
        text(s, 10.6, y + 0.24, 1.95, 0.6, v, 12, DARK)


def touch_heatmap(s):
    sx, sy, sw, sh = phone(s, 7.05, 1.5, 2.6, 4.7, ACCENT)
    cols, rows = [0.22, 0.56, 0.22], [0.17, 0.66, 0.17]
    edge, corner = (HOT_WARN, L("10–12 mm\napart"), DARK), (HOT_BAD, "12\nmm", WHITE)
    cells = [[corner, edge, corner],
             [(HOT_OK, L("side"), DARK), (HOT_GOOD, L("7 mm\n\nmost\npreferred,\nmost\naccurate"), WHITE), (HOT_OK, L("side"), DARK)],
             [corner, edge, corner]]
    y = sy
    for r, rh in enumerate(rows):
        x = sx
        for c, cw in enumerate(cols):
            fill, t, fc = cells[r][c]
            box(s, x, y, cw * sw, rh * sh, fill=fill, line=WHITE, t=t, size=14 if r == c == 1 else 12,
                color=fc, bold=True, shape=RECT, lw=1.5)
            x += cw * sw
        y += rh * sh
    text(s, 9.95, VY, 2.6, 0.6, L("Size and spacing for accurate taps"), 14, ACCENT, bold=True)
    legend = [(HOT_GOOD, L("Centre, about 7 mm"), L("preferred, most accurate")),
              (HOT_OK, L("Sides"), L("less accurate than the centre")),
              (HOT_WARN, L("Top and bottom edges"), L("10–12 mm between buttons") + f" [{NUM['hoober13b']}]"),
              (HOT_BAD, L("Corners, about 12 mm"), L("least accurate area"))]
    for i, (col, k, v) in enumerate(legend):
        yy = 2.3 + i * 1.0
        box(s, 9.95, yy + 0.04, 0.3, 0.3, fill=col, shape=RECT)
        text(s, 10.35, yy, 2.25, 0.35, k, 14, DARK, bold=True)
        text(s, 10.35, yy + 0.33, 2.25, 0.5, v, 13, DARK)


def outline_cards(s):
    cards = [(L("The basics"), [0]), (L("Simplicity"), [1, 2]), (L("Visual hierarchy"), [3, 4])]
    for i, (head, items) in enumerate(cards):
        x = 0.92 + i * 3.95
        box(s, x, 1.65, 3.6, 3.6, fill=TINT, radius=0.04)
        box(s, x, 1.65, 3.6, 0.8, fill=ACCENT, t=head, size=20, color=WHITE, bold=True, radius=0.15)
        for k, it in enumerate(items):
            y = 2.8 + k * 1.15
            circle(s, x + 0.2, y, 0.55, str(it + 1), size=18)
            text(s, x + 0.9, y - 0.12, 2.6, 0.8, C.OUTLINE[it][1], 16, DARK, bold=True, anchor=MID)
        if i < 2:
            arrow(s, x + 3.63, 3.45, x + 3.92, 3.45, GREY)


def closing(s):
    """Three ideas to remember (same as the closing sentence), then questions."""
    for i, t in enumerate([L("Keep the screen simple"), L("Guide the eye"), L("Put key things where people look and tap")]):
        x = 0.92 + i * 3.95
        box(s, x, 1.65, 3.6, 1.35, fill=ACCENT, radius=0.1)
        circle(s, x + 0.2, 2.05, 0.55, str(i + 1), fill=WHITE, size=18, color=ACCENT)
        text(s, x + 0.9, 1.7, 2.6, 1.25, t, 18, WHITE, bold=True, anchor=MID)
    circle(s, 3.0, 3.65, 1.9, "?", fill=NAVY, size=60)
    text(s, 5.3, 3.85, 6.5, 0.7, L("Thank you for listening!"), 30, NAVY, bold=True)
    text(s, 5.3, 4.6, 6.5, 0.6, L("Do you have any questions?"), 22, DARK)


VISUALS = {f.__name__: f for f in (ui_diagram, memory_chart, before_after, hierarchy_phone, touch_heatmap)}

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
        p.runs[0].text = L("Presenter:") + " " + PRESENTER
        for r in list(p.runs)[1:]:
            r._r.getparent().remove(r._r)
cover.notes_slide.notes_text_frame.text = f"{L('SCRIPT')}\n\n{SP.SPEECH[0][LANG]}\n\n" + (getattr(C, "COVER_NOTE", None) or (
    "This part is about the basics of UI: what a UI is, simplicity, cognitive load and visual hierarchy. "
    "It is a stand-alone part of the topic '" + C.SUBTITLE + "'."))

for el in cover.shapes._spTree.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}t"):
    el.text = (el.text or "").replace("KARAKUS", "KARAKUŞ")

# ---------------------------------------------------------------- outline
set_title(outline, L("Outline of this part"))
ph(outline, idx=1)._element.getparent().remove(ph(outline, idx=1)._element)
outline_cards(outline)
outline.notes_slide.notes_text_frame.text = f"{L('SCRIPT')}\n\n{SP.SPEECH[1][LANG]}"

# ---------------------------------------------------------------- content
content = []
for i, d in enumerate(C.SLIDES):
    s = proto if i == 0 else clone_slide(PROTO_TREE)
    set_title(s, d["title"])
    set_body(s, d["bullets"], sizes=(18 if d["visual"] == "ui_diagram" else 20,), width=5.85, bullets=False, plain=True, gap=16)
    if d["visual"] == "ui_diagram":  # full-width diagram on top, text below it
        b = ph(s, idx=1)
        b.top, b.width, b.height = Inches(3.65), Inches(7.4), Inches(2.65)
    drawn = VISUALS[d["visual"]](s)
    if d["visual"] == "ui_diagram":
        add_timeline(s, drawn)
    caption(s, d["caption"])
    s.notes_slide.notes_text_frame.text = (
        f"{L('SCRIPT')}\n\n{d['script']}\n\n{L('SOURCES FOR THIS SLIDE')}\n" + "\n".join("• " + x for x in d["sources"]))
    content.append(s)

# ---------------------------------------------------------------- questions / references
set_title(questions, L("Summary and questions"))
if LANG == "tr":
    set_title(refs, L("References"))
ph(questions, idx=1)._element.getparent().remove(ph(questions, idx=1)._element)
closing(questions)
questions.notes_slide.notes_text_frame.text = f"{L('SCRIPT')}\n\n{SP.SPEECH[-1][LANG]}\n\n" + L("Possible questions and short answers:") + "\n\n" + "\n\n".join(f"{L('Q')}: {q}\n{L('A')}: {a}" for q, a in C.QA)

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
