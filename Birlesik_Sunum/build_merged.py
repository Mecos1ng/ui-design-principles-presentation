# -*- coding: utf-8 -*-
"""Merge the three parts into one deck with one palette and one reference list.

Usage: python build_merged.py <mustafa.pptx> <sanzhar.pptx> <course template.pptx> <out.pptx>
Ege's part is redrawn from his PDF, so it has no input file.
"""
import copy
import re
import sys

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

A, B, T, OUT = sys.argv[1:5]
ACC, TINT, NAVY, DARK, GREY, MUTED, LINE = "6B4FC8", "EFEBFA", "002060", "1F242E", "5F6773", "D9DDE5", "C4CBD6"
RED, GREEN, AMBER, WHITE = "C83E3A", "26784A", "F2B33D", "FFFFFF"
REDBG, GREENBG = "FBEBEA", "E8F3EC"
P1, P2, P3 = "Mustafa Emir Çil", "Sanzhar Shaidinov", "Ege Bakıcı"
L, R = 0.92, 12.42

prs, src = Presentation(A), Presentation(B)
a, b = list(prs.slides), list(src.slides)
LAYOUT = a[1].slide_layout
PROTO = [copy.deepcopy(s._element) for s in a[1].placeholders]


# ---------- helpers
def rgb(h):
    return RGBColor.from_string(h)


SMALL = {"a", "and", "of", "the", "to", "for", "on", "vs"}


def title_case(t):
    """Title Case, as in the template."""
    ws = t.split(" ")
    return " ".join(w if i and w in SMALL and not ws[i - 1].endswith(":") else w[0].upper() + w[1:] for i, w in enumerate(ws))


def set_title(s, t):
    t = title_case(t)
    r = s.shapes.title.text_frame.paragraphs[0].runs
    r[0].text = t
    for x in r[1:]:
        x._r.getparent().remove(x._r)


def new(title):
    s = prs.slides.add_slide(LAYOUT)
    for sh in list(s.shapes):
        sh._element.getparent().remove(sh._element)
    for el in PROTO:
        s.shapes._spTree.append(copy.deepcopy(el))
    set_title(s, title)
    return s


def run(p, t, size, color=DARK, bold=False, italic=False):
    r = p.add_run()
    r.text = t
    f = r.font
    f.size, f.bold, f.italic, f.color.rgb = Pt(size), bold, italic, rgb(color)
    r._r.get_or_add_rPr().set("lang", "en-GB")


def prep(tf, anchor, m=0.05):
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(m)
    tf.margin_top = tf.margin_bottom = Inches(0.03)


def text(s, x, y, w, h, t, size=14, color=DARK, bold=False, italic=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE):
    tb = s.shapes.add_textbox(*map(Inches, (x, y, w, h)))
    prep(tb.text_frame, anchor)
    tb.text_frame.paragraphs[0].alignment = align
    run(tb.text_frame.paragraphs[0], t, size, color, bold, italic)
    return tb


def box(s, x, y, w, h, fill=None, line=None, t="", size=14, color=WHITE, bold=True,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, rad=0.08, lw=1.5):
    q = s.shapes.add_shape(shape, *map(Inches, (x, y, w, h)))
    q.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        q.adjustments[0] = min(0.5, rad / min(w, h))
    if fill:
        q.fill.solid()
        q.fill.fore_color.rgb = rgb(fill)
    else:
        q.fill.background()
    if line:
        q.line.color.rgb = rgb(line)
        q.line.width = Pt(lw)
    else:
        q.line.fill.background()
    prep(q.text_frame, MSO_ANCHOR.MIDDLE)
    if t:
        q.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        run(q.text_frame.paragraphs[0], t, size, color, bold)
    return q


def circle(s, x, y, d, t, size=16, fill=ACC, color=WHITE):
    return box(s, x, y, d, d, fill, t=t, size=size, color=color, shape=MSO_SHAPE.OVAL)


def arrow(s, x1, x2, y):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *map(Inches, (x1, y, x2, y)))
    c.line.color.rgb = rgb(GREY)
    c.line.width = Pt(1.5)
    etree.SubElement(c.line._get_or_add_ln(), qn("a:tailEnd"), type="triangle")


def bullet(pPr, level=0):
    for tag_ in ("a:buClr", "a:buNone", "a:buFont", "a:buChar", "a:buAutoNum"):
        for e in pPr.findall(qn(tag_)):
            pPr.remove(e)
    ind = 228600
    pPr.set("marL", str(ind * (level + 1)))
    pPr.set("indent", str(-ind))
    etree.SubElement(etree.SubElement(pPr, qn("a:buClr")), qn("a:srgbClr")).set("val", ACC)
    etree.SubElement(pPr, qn("a:buFont")).set("typeface", "Arial")
    etree.SubElement(pPr, qn("a:buChar")).set("char", "–")


def bullets(s, items, y=1.5, h=3.15, w=6.25, gap=5, size=18):
    """items: 'Lead-in:| rest'; a leading '>' makes a sub-bullet."""
    tb = s.shapes.add_textbox(*map(Inches, (L, y, w, h)))
    prep(tb.text_frame, MSO_ANCHOR.TOP, 0.1)
    for i, t in enumerate(items):
        sub = t.startswith(">")
        t = t.lstrip(">")
        p = tb.text_frame.paragraphs[0] if i == 0 else tb.text_frame.add_paragraph()
        p.space_before = Pt(0 if i == 0 else 1 if sub else gap)
        bullet(p._p.get_or_add_pPr(), int(sub))
        sz = size - 2 if sub else size
        if "|" in t:
            lead, t = t.split("|")
            run(p, lead, sz, ACC, True)
        if t:
            run(p, t, sz)


def caption(s, t, x=7.45, w=5.05, y=6.3):
    text(s, x, y, w, 0.45, t, 11, GREY, italic=True, anchor=MSO_ANCHOR.TOP)


def tag(s, part, who):
    text(s, 8.42, 0.14, 4.0, 0.3, f"Part {part}  ·  {who}", 12, GREY, align=PP_ALIGN.RIGHT)


def swap(t, old, new_):
    assert old in t, old
    return t.replace(old, new_, 1)


def columns(s, heads, h):
    for i, head in enumerate(heads):
        x = L + i * 3.95
        box(s, x, 1.65, 3.6, h, TINT)
        box(s, x, 1.65, 3.6, 0.8, ACC, t=head, size=20)
        if i:
            arrow(s, x - 0.32, x - 0.03, 1.65 + h / 2)
        yield i, x


def opener(part, who, title, cards, foot):
    s = new(title)
    tag(s, part, who)
    for i, x in columns(s, [c[0] for c in cards], 3.3):
        circle(s, x + 0.2, 2.75, 0.55, str(i + 1))
        text(s, x + 0.9, 2.65, 2.6, 0.75, cards[i][1], 18, bold=True)
        text(s, x + 0.2, 3.65, 3.2, 0.95, cards[i][2], 18, GREY, italic=True, anchor=MSO_ANCHOR.TOP)
    tb = text(s, L, 5.3, 11.5, 0.5, "Framework: ", 18, ACC, True)
    run(tb.text_frame.paragraphs[0], foot, 18)
    return s


# Sanzhar's own citation numbers -> numbers in the merged list
MAP_B = {1: 14, 2: 15, 3: 16, 4: 17, 5: 18, 6: 19, 7: 20}


def cite(t):
    return re.sub(r"\[(\d+)\]", lambda m: f"[{MAP_B[int(m[1])]}]", t)


# ---------- cover and outline
def put(prefix, t):
    sh = next(x for x in a[0].shapes if x.has_text_frame and x.text_frame.text.startswith(prefix))
    rs = [r for p in sh.text_frame.paragraphs for r in p.runs]
    rs[0].text = t
    for r in rs[1:]:
        r._r.getparent().remove(r._r)
    return sh, rs[0]


sh = put("What is a user", "User Interface Design Principles for Mobile Apps")[0]
sh.text_frame.paragraphs[0].runs[0].font.size = Pt(40)  # template size; box a little wider, so it stays on one line
sh.left, sh.width = Inches(0.47), Inches(12.4)
sh, r = put("Presenter", "1")  # "1st Presenter: name", one line each, with the template's raised st / nd / rd
first = r._r.getparent()
for n, (suffix, who) in enumerate(((("st", P1), ("nd", P2), ("rd", P3))), 1):
    p = copy.deepcopy(first)
    one = p.find(qn("a:r"))
    up, rest = copy.deepcopy(one), copy.deepcopy(one)
    up.find(qn("a:rPr")).set("baseline", "30000")
    for el, s_ in ((one, str(n)), (up, suffix), (rest, f" Presenter: {who}")):
        el.find(qn("a:t")).text = s_
    one.addnext(up)
    up.addnext(rest)
    first.addprevious(p)
first.getparent().remove(first)
sh.top, sh.height = Inches(4.1), Inches(1.6)
put("Instructor", "Instructor: Assoc. Prof. Murat KARAKUS")  # as written in the template
for rel in prs.slide_master.part.rels.values():  # the template's sharp logos
    if rel.reltype.endswith("/image"):
        rel.target_part._blob = next(r.target_part.blob for r in Presentation(T).slide_master.part.rels.values()
                                     if r.reltype.endswith("/image") and r.rId == rel.rId)

outline = new("Outline of the Presentation")
TOPICS = [(("What is a user interface?", "Simplicity and cognitive load", "Visual hierarchy: where we look and tap"), P1),
          (("Proximity and grouping", "Consistency and standards", "Feedback and system status"), P2),
          (("Error prevention and recovery", "Colour and emphasis", "Accessibility"), P3)]
for i, x in columns(outline, ["Part 1: The basics", "Part 2: Clear screens", "Part 3: Safe for everyone"], 4.35):
    for k, t in enumerate(TOPICS[i][0]):
        circle(outline, x + 0.2, 2.75 + k * 0.85, 0.5, str(k + 1))
        text(outline, x + 0.82, 2.65 + k * 0.85, 2.7, 0.7, t, 18, bold=True)
    text(outline, x + 0.2, 5.4, 3.2, 0.45, TOPICS[i][1], 16, NAVY, italic=True, align=PP_ALIGN.CENTER)
why = text(outline, L, 6.12, 12.0, 0.45, "Why it matters: ", 18, ACC, True)
run(why.text_frame.paragraphs[0], "confusing screens slow users down, cause wrong taps and make people leave the app.", 18)

# ---------- Part 1 (Mustafa): his own slides, with bullets and a part tag
part1 = a[2:8]
EMPH = [("user interface (UI)", "On a phone,", "User experience (UX)"),
        ("Cognitive load", "extra effort", "closer to 4 chunks"),
        ("simple, familiar layouts", "Hick's Law", "layouts people know"),
        ("Visual hierarchy", "Big things", "To test a design,"),
        ("49\u00a0%", "centre of the screen", "top and bottom edges"),
        ("57\u00a0%", "the top still gets the most attention", "most important content")]


REWORD = [("So main buttons belong in the middle.", "So put key actions in the middle and space out edge buttons."),
          ("closer to 4 [4].", "closer to 4 chunks (groups of items) [4].")]


def restyle(p, phrase):
    """Common text colour, with one key phrase in bold accent colour."""
    t = p.text
    for old, new_ in REWORD:
        t = t.replace(old, new_)
    assert phrase in t, (phrase, t)
    rs = p.runs
    size = rs[0].font.size
    for r in rs:
        r._r.getparent().remove(r._r)
    end_ = p._p.find(qn("a:endParaRPr"))
    before, after = t.split(phrase, 1)
    for part, hot in ((before, False), (phrase, True), (after, False)):
        if part:
            run(p, part, size.pt, ACC if hot else DARK, hot)
    if end_ is not None:
        p._p.append(end_)


p = part1[2].placeholders[1].text_frame.paragraphs[0]
fixed = swap(p.text, "People judge how busy a website looks in less than a tenth of a second",
             "People decide if they like the look of a website in less than a tenth of a second")
p.runs[0].text = fixed
for r in p.runs[1:]:
    r._r.getparent().remove(r._r)
for s, words in zip(part1, EMPH, strict=True):
    body = s.placeholders[1]
    for p, w in zip(body.text_frame.paragraphs, words, strict=True):
        restyle(p, w)
PART1_FIX = [("half close", "half-close"),
             ("Hoober, UXmatters, 2013 [11] and 2017 [10]", "Hoober, UXmatters, 2013 [8], [11] and 2017 [9], [10]")]
for old, new_ in PART1_FIX:
    hits = [e for s in part1 for e in s.shapes._spTree.iter(qn("a:t")) if old in e.text]
    assert len(hits) == 1, (old, len(hits))
    hits[0].text = hits[0].text.replace(old, new_)
for s in part1:
    set_title(s, s.shapes.title.text_frame.text)
    for p in s.placeholders[1].text_frame.paragraphs:
        bullet(p._p.get_or_add_pPr())
    for sh in s.shapes:  # source lines: same size in the whole deck
        if sh.has_text_frame and re.match(r"(Data:|Definition)", sh.text_frame.text):
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(11)

# ---------- Part 2 (Sanzhar): his drawings in the common palette, his text in the common layout
RECOLOR = {"00977F": ACC, "E3F5F1": TINT, "6B7280": GREY, "262626": DARK, "EEF0F3": MUTED,
           "C62828": RED, "2E7D32": GREEN, "2E75B6": ACC, "FDECEC": REDBG, "E8F5E9": GREENBG, "C5CCD6": LINE}
NAV = {"Home", "Search", "Profile", "Main", "Find", "Account"}  # tab-bar labels: no room for 14 pt
TIMELINE = {"0.1 s": 7.62, "1 s": 9.595, "10 s": 11.57, "instant": 7.15, "flow kept": 9.125, "attention lost": 11.1}


def tidy(q):
    """Bring one copied drawing shape to the common sizes and the 12.42 in right margin."""
    t = q.text_frame.text if q.has_text_frame else ""
    size = 16 if t.endswith(("  Wrong", "  Right")) else 12 if t in NAV else 14
    if t in TIMELINE:
        q.left = Inches(TIMELINE[t])
    elif q.left >= Inches(10.1):
        q.left -= Inches(0.08)
        if t in ("Name", "Email", "Password"):
            q.top -= Inches(0.05)
    if q.shape_type == MSO_SHAPE_TYPE.LINE:
        q.width = Inches(3.95)
    if size == 16:
        q.height = Inches(0.4)
    elif t and q.width == Inches(2.3):  # caption under a screen
        q.left, q.width = q.left - Inches(0.2), Inches(2.7)
    elif t.startswith(("Processing", "Paid")):
        q.left, q.width = q.left - Inches(0.15), Inches(2.0)
    for r in q._element.iter(qn("a:rPr")):
        r.set("sz", str(size * 100))


def sanzhar(i, title, items, cap, fix=None):
    s = new(title)
    bullets(s, items, h=4.6, gap=10, size=20)
    for sh in list(b[i].shapes)[5:-1]:  # skip title, number, text and his key-terms box + text; the last one is the source line
        el = copy.deepcopy(sh._element)
        for c in el.iter(qn("a:srgbClr")):
            c.set("val", RECOLOR.get(c.get("val"), c.get("val")))
        for t in el.iter(qn("a:t")):
            t.text = (fix or {}).get(t.text, t.text)
        s.shapes._spTree.append(el)
        tidy(s.shapes[-1])
    caption(s, cap)
    return s


part2 = [opener(2, P2, "Part 2: Grouping, consistency and feedback",
                [("Group it", "Proximity and grouping", "What belongs together?"),
                 ("Keep it the same", "Consistency and standards", "Does the app behave the same everywhere?"),
                 ("Show it", "Feedback and system status", "Does the user know what is happening?")],
                "Gestalt grouping principles and Nielsen's heuristics (design rules of thumb) 4 and 1")]

s = sanzhar(2, "Proximity and grouping",
               ["Law of proximity:| items close together look like one group [14]",
                ">Example:| proximity can be stronger than colour or shape [14]",
                "Related items together,| unrelated items apart [14], [15]",
                "Forms:| the label sits right above its field, and related fields form one block [14]",
                "Group with whitespace and cards,| not extra lines [14]"],
               "Principle: Harley, NN/g, 2020 [14]; Figma [15]. Forms: our own illustration.",
               {"Label next to its field, one card": "Label close to its field"})
part2.append(s)

s = sanzhar(3, "Consistency and standards",
               ["Nielsen's heuristic 4:| users should not wonder if different words or actions mean the same thing [16]",
                "Internal:| same names, icons and layout on every screen [15], [17]",
                "External:| follow the platform, e.g. a bottom bar for 3–5 destinations [18]",
                "Jakob's Law:| users spend most of their time in other apps, so they expect yours to work the same way [19]"],
               "Nielsen, 1994 [16]; Adipat & Zhang, 2005 [17]; Android Developers [18]; NN/g [19]. Screens: our own illustration.",
               {"Two names for one page": "Different names, same pages"})
part2.append(s)

s = sanzhar(4, "Feedback and visibility of system status",
               ["Nielsen's heuristic 1:| the app should always tell users what is happening [16]",
                "Three channels:| visual, sound and vibration [17]",
                ">Example:| a short vibration when a payment is done",
                "Response time limits:| 0.1 s feels instant, 1 s keeps the flow of thought, and after 10 s attention is lost [20]"],
               "Nielsen, 1994 [16]; Adipat & Zhang, 2005 [17]; Nielsen, 1993 [20]. Screens: our own illustration.")
for sh in s.shapes:
    if sh.has_text_frame and sh.text_frame.text == "1 s":
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(AMBER)
        for r in sh.text_frame.paragraphs[0].runs:
            r.font.color.rgb = rgb(DARK)
    elif sh.has_text_frame and sh.text_frame.text == "0.1 s":
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(GREEN)
part2.append(s)

# ---------- Part 3 (Ege): redrawn from his PDF
part3 = [opener(3, P3, "Part 3: Errors, colour and accessibility",
                [("Errors", "Prevention and recovery", "What if something goes wrong?"),
                 ("Colour", "Colour and emphasis", "What should users notice first?"),
                 ("Accessibility", "Design for everyone", "Can everyone use the app?")],
                "Nielsen's heuristics 5, 9 and 3, and the Web Content Accessibility Guidelines (WCAG)")]


def ege(title, items, cards, cap):
    s = new(title)
    bullets(s, items, h=4.6, gap=8, size=20)
    g = 0.18
    h = min(2.27, (4.72 - g * (len(cards) - 1)) / len(cards))
    for i, (k, head, sub) in enumerate(cards):
        tf = box(s, 7.45, 1.5 + i * (h + g), 4.97, h, ACC).text_frame
        prep(tf, MSO_ANCHOR.MIDDLE, 0.2)
        run(tf.paragraphs[0], k, 16, WHITE)
        run(tf.add_paragraph(), head, 24, WHITE, True)
        run(tf.add_paragraph(), sub, 18, WHITE)
        for p in tf.paragraphs:
            p.alignment = PP_ALIGN.LEFT
    caption(s, cap)
    part3.append(s)


WX, RX, CW = 5.55, 9.1, 3.1  # wrong / right columns


def versus(title, rows):
    s = new(title)
    box(s, WX, 1.45, CW, 0.4, REDBG, RED, "✗  Wrong", 16, RED, rad=0.2)
    box(s, RX, 1.45, CW, 0.4, GREENBG, GREEN, "✓  Right", 16, GREEN, rad=0.2)
    g = 0.12
    h = (4.3 - g * (len(rows) - 1)) / len(rows)
    for i, (head, sub, wrong, right) in enumerate(rows):
        y = 1.97 + i * (h + g)
        box(s, L, y, R - L, h, "F7F5FD", LINE, lw=0.75)
        tb = text(s, L + 0.15, y, 4.3, h, head, 18, ACC, True)
        run(tb.text_frame.add_paragraph(), sub, 14)
        wrong(s, WX, y + h / 2)
        right(s, RX, y + h / 2)
    caption(s, "Screens: our own illustration.")
    part3.append(s)


def btns(*bs, h=0.6, gap=0.3):
    """bs: (label, fill, text colour, width); centred in the column."""
    def f(s, x, cy):
        x += (CW - sum(q[3] for q in bs) - gap * (len(bs) - 1)) / 2
        for t, fill, col, w in bs:
            box(s, x, cy - h / 2, w, h, fill, GREY if fill == WHITE else None, t, 16, col)
            x += w + gap
    return f


def dialog(question, *bs):
    def f(s, x, cy):
        box(s, x, cy - 0.54, CW, 1.08, WHITE, GREY)
        text(s, x, cy - 0.5, CW, 0.42, question, 16, bold=True, align=PP_ALIGN.CENTER)
        btns(*bs, h=0.42)(s, x, cy + 0.24)
    return f


def field(t, line, fill=WHITE, col=DARK):
    return lambda s, x, cy: box(s, x, cy - 0.35, CW, 0.7, fill, line, t, 18, col, lw=2)


def error_ok(s, x, cy):
    box(s, x, cy - 0.58, CW, 0.46, WHITE, RED, "••••", 16, DARK, lw=2)
    circle(s, x, cy + 0.06, 0.36, "!", 14, RED)
    text(s, x + 0.42, cy - 0.06, CW - 0.4, 0.62, "Too short. Use at least 8 characters.", 14, RED, True)


def required(s, x, cy):
    field("", RED)(s, x, cy)
    circle(s, x + 0.14, cy - 0.2, 0.4, "!", 14, RED)
    text(s, x + 0.65, cy - 0.3, 2, 0.6, "Required", 18, RED, True)


def toast(undo):
    def f(s, x, cy):
        box(s, x, cy - 0.3, CW, 0.6, DARK)
        text(s, x + 0.15, cy - 0.3, 1.8, 0.6, "Photo deleted", 16, WHITE)
        if undo:
            text(s, x + 1.95, cy - 0.3, 1.0, 0.6, "UNDO", 16, "B3A4E6", True, align=PP_ALIGN.RIGHT)
    return f


def with_label(f, t):
    def g(s, x, cy):
        f(s, x, cy - 0.18)
        text(s, x, cy + 0.2, CW, 0.35, t, 14, GREY, align=PP_ALIGN.CENTER)
    return g


def tiny(s, x, cy):
    box(s, x + CW / 2 - 0.3, cy - 0.15, 0.6, 0.3, ACC, t="Tap", size=12)


share, delete = ("Share", ACC, WHITE, 1.15), ("Delete", RED, WHITE, 1.15)
cancel = ("Cancel", MUTED, DARK, 1.15)

ege("Error prevention: stop problems early",
    ["Best fix:| stop the error before it happens [16]",
     "Two kinds of errors [16]:|",
     ">Slip:| a tap by accident, when we do not pay attention",
     ">Mistake:| we think the app works differently",
     "Fix slips:| limit the choices, set good defaults [16]",
     "Fix mistakes:| less to remember, undo, warnings [16]",
     "Protect the costly actions first,| e.g. Delete [16]",
     "Busy phone users slip often,| so use big buttons [17]"],
    [("Nielsen's heuristic 5 [16]", "Error prevention", "stop errors before they happen"),
     ("HCI law [21]", "Fitts's Law", "big targets near the finger are faster to hit")],
    "Nielsen, 1994 [16]; Adipat & Zhang, 2005 [17]; Figma [21].")
versus("Error prevention: wrong vs right", [
    ("Keep risky buttons apart", "Wrong: Share and Delete touch. Right: there is space between them.",
     btns(share, delete, gap=0), btns(share, delete, gap=0.8)),
    ("Ask before a costly action", "Wrong: one tap deletes at once. Right: a question first, with Cancel.",
     field("Tap → deleted at once", GREY), dialog("Delete photo?", cancel, delete))])
ege("Error recovery: help users recover",
    ["Errors will happen,| so help users recover [16], [17]",
     "A good error message [16]:|",
     ">Uses plain words, no error codes",
     ">Says what is wrong and how to fix it",
     ">Is easy to notice, e.g. bold red text [16] and an icon [22]",
     "Shortcut:| offer a quick way to fix the problem [16]",
     "Emergency exit:| Undo and Cancel [16]",
     "System status:| always show it, as in Part 2 [16]"],
    [("Nielsen's heuristic 9 [16]", "Help users recognize, diagnose, and recover from errors", "help users fix errors"),
     ("Nielsen's heuristic 3 [16]", "User control and freedom", "Undo and Cancel")],
    "Nielsen, 1994 [16]; Adipat & Zhang, 2005 [17]; WCAG 2.1 [22].")
versus("Error recovery: wrong vs right", [
    ("A clear error message", "Wrong: only “Error 1043”. Right: it says what is wrong and how to fix it.",
     field("Error 1043", RED, REDBG, RED), error_ok),
    ("Undo after the action", "Wrong: “Photo deleted” and nothing else. Right: an Undo button.",
     toast(False), toast(True)),
    ("An emergency exit", "Wrong: only OK. Right: Cancel and Send.",
     dialog("Send message?", ("OK", ACC, WHITE, 1.15)), dialog("Send message?", cancel, ("Send", ACC, WHITE, 1.15)))])
ege("Colour and emphasis",
    ["Colour shows what is important [15]|",
     ">One bright button for the main action, the rest grey [15]",
     "Colour has a meaning:| red warns about errors and risky actions [15], [16]",
     "Culture matters:| colours mean different things in different cultures [23]",
     ">Example:| black or white can stand for death [23]",
     "Never use colour alone:| add an icon or a word [22]"],
    [("UI principle [15]", "Hierarchy", "what users see first"),
     ("UI principle [15]", "Contrast", "key information stands out")],
    "Figma [15]; Nielsen, 1994 [16]; WCAG 2.1 [22]; Karr, 2013 [23].")
versus("Colour and emphasis: wrong vs right", [
    ("One bright button for the main action", "Wrong: every button is bright. Right: Pay is bright, Back is grey.",
     btns(("Pay", ACC, WHITE, 0.93), ("Save", AMBER, DARK, 0.93), ("Back", GREEN, WHITE, 0.93), gap=0.15),
     btns(("Pay", ACC, WHITE, 1.75), ("Back", MUTED, DARK, 1.05))),
    ("The colour must fit the action", "Wrong: green Delete, red Keep. Right: red Delete, grey Keep.",
     btns(("Delete", GREEN, WHITE, 1.4), ("Keep", RED, WHITE, 1.4)), btns(("Delete", RED, WHITE, 1.4), ("Keep", MUTED, DARK, 1.4))),
    ("Check what colours mean to your users", "Wrong: one meaning for all. Right: the meaning depends on culture.",
     with_label(btns(("One meaning for all", WHITE, DARK, CW)), "assumed, not checked"),
     with_label(btns(("Black", DARK, WHITE, 1.4), ("White", WHITE, DARK, 1.4)), "meaning depends on culture"))])
ege("Accessibility: design for everyone",
    ["About 1.3 billion people (16 %)| live with a significant disability [24]",
     "Different people need different things [17]:|",
     ">Blind users:| sound or vibration",
     ">Deaf users:| visual messages, vibration",
     ">Colour-blind users:| more than colour",
     "Also:| alt text (a short description of an image), keyboard use, screen readers [15]"],
    [("WCAG 1.4.1 · Level A (minimum) [22]", "Use of Color", "never use colour alone"),
     ("WCAG 1.4.3 · Level AA (usual target) [22]", "Contrast (Minimum)", "4.5 : 1 for normal text (large text 3 : 1)"),
     ("WCAG 2.5.5 · Level AAA (highest) [22]", "Target Size", "at least 44 × 44 CSS px (about 7 mm)")],
    "WHO, 2022 [24]; Adipat & Zhang, 2005 [17]; Figma [15]; WCAG 2.1 [22].")
versus("Accessibility: wrong vs right", [
    ("Not colour alone: add an icon or a word", "Wrong: only a red border. Right: a red border, an icon and the word Required.",
     field("", RED), required),
    ("Strong contrast is easier to read", "Wrong: pale text. Right: dark text on white.",
     field("Low contrast", GREY, col="C4C4C4"), field("Good contrast", GREY)),
    ("Big buttons are easier to tap", "Wrong: a tiny Tap button. Right: a big Tap button.",
     tiny, btns(("Tap", ACC, WHITE, 1.7), h=0.85))])
# ---------- summary + questions (once, at the end of the talk)
end = new("Summary")
for i, (head, items) in enumerate([
        ("The basics", ("Keep the screen simple", "Guide the eye", "Put key things where people look and tap")),
        ("Clear screens", ("Group it", "Keep it the same", "Show it")),
        ("Safe for everyone", ("Stop errors early, make recovery easy", "Use colour with care", "Design for everyone"))]):
    x = L + i * 3.95
    box(end, x, 1.65, 3.6, 3.9, TINT)
    box(end, x, 1.65, 3.6, 0.8, ACC, t=head, size=20)
    for k, t in enumerate(items):
        circle(end, x + 0.2, 2.8 + k * 0.9, 0.5, str(k + 1))
        text(end, x + 0.82, 2.7 + k * 0.9, 2.7, 0.7, t, 18, bold=True)
msg = text(end, L, 5.85, 12.0, 0.5, "Main message: ", 20, ACC, True)
run(msg.text_frame.paragraphs[0], "design for small screens, busy thumbs and every user.", 20)

questions = new("Questions")
circle(questions, 2.6, 2.7, 2.2, "?", 80, NAVY)
text(questions, 5.3, 2.9, 6.8, 0.9, "Thank you for listening!", 36, NAVY, True)
text(questions, 5.3, 3.8, 6.8, 0.7, "Do you have any questions?", 26)

# ---------- one reference list
refs = [p.text for s in a[9:11] for p in s.placeholders[1].text_frame.paragraphs]
refs += [cite(p.text) for p in next(x for x in b[6].shapes if x.name.startswith("TextBox")).text_frame.paragraphs]
refs += [
    '[21] Figma, "Fitts\' law: What is it + how does it apply to UI design?," Figma Resource Library. Accessed: Nov. 8, 2026. [Online]. Available: https://www.figma.com/resource-library/fitts-law/',
    '[22] W3C, "Web Content Accessibility Guidelines (WCAG) 2.1," W3C Recommendation, Jun. 5, 2018. Accessed: Nov. 8, 2026. [Online]. Available: https://www.w3.org/TR/WCAG21/',
    '[23] A. Karr, "Color and user experience," ACM Interactions blog, Jun. 13, 2013. Accessed: Dec. 4, 2026. [Online]. Available: https://interactions.acm.org/blog/view/color-and-user-experience',
    '[24] World Health Organization, Global Report on Health Equity for Persons With Disabilities. Geneva, Switzerland: WHO, 2022. Accessed: Nov. 8, 2026. [Online]. Available: https://www.who.int/publications/i/item/9789240063600']
assert [int(re.match(r"\[(\d+)\]", r)[1]) for r in refs] == list(range(1, 25)), refs
ITALIC = ["Psychol. Rev.", "Behav. Brain Sci.", "Int. J. Human-Comput. Stud.", "Quart. J. Exp. Psychol.",
          "Proc. 13th Int. Conf. Human-Comput. Interact. Mobile Devices Services (MobileHCI '11)",
          "Proc. 11th Americas Conf. Inf. Syst. (AMCIS)", "Global Report on Health Equity for Persons With Disabilities"]
assert all(any(t in r for r in refs) for t in ITALIC)
third = new("References (cont.)")
third.shapes._spTree.append(copy.deepcopy(a[10].placeholders[1]._element))
ref_slides = [a[9], a[10], third]
for k, s in enumerate(ref_slides):
    tf = s.placeholders[1].text_frame
    proto = copy.deepcopy(tf.paragraphs[0]._p)
    for p in list(tf.paragraphs):
        p._p.getparent().remove(p._p)
    for r in refs[k * 8:k * 8 + 8]:
        p = copy.deepcopy(proto)
        rs = p.findall(qn("a:r"))
        for x in rs[1:]:
            p.remove(x)
        rs = rs[:1]
        hit = next((t for t in ITALIC if t in r), None)
        parts = r.partition(hit) if hit else (r,)
        for _ in parts[1:]:
            rs[0].addnext(copy.deepcopy(rs[0]))
        new_runs = p.findall(qn("a:r"))
        for q, part in zip(new_runs, parts, strict=True):
            q.find(qn("a:t")).text = part
            if part == hit:
                q.find(qn("a:rPr")).set("i", "1")
        tf._txBody.append(p)

# ---------- order, drop the replaced slides, unique shape ids
order = [a[0], outline, *part1, *part2, *part3, end, questions, *ref_slides]
lst = prs.slides._sldIdLst
ids = {prs.part.related_part(e.rId): e for e in lst}
for e in list(lst):
    lst.remove(e)
for s in order:
    lst.append(ids.pop(s.part))
for e in ids.values():
    prs.part.drop_rel(e.rId)
for s in order:
    for rid, rel in list(s.part.rels.items()):  # no speaker notes in the final file
        if rel.reltype.endswith("/notesSlide"):
            s.part.rels.pop(rid)
    for i, el in enumerate(s.shapes._spTree.iter(qn("p:cNvPr")), 1):
        el.set("id", str(i))
for sh in part1[-1].shapes:
    if sh.has_chart:
        sh._element.nvGraphicFramePr.cNvPr.set("descr", "Doughnut chart: 57 % first screen, 17 % second screen, 26 % rest of page.")
for rid, rel in list(prs.part.package._rels.items()):  # old preview picture and old slide list of the solo deck
    if rel.reltype.endswith(("/thumbnail", "/extended-properties")):
        prs.part.package._rels.pop(rid)
prs.core_properties.title = "User Interface Design Principles for Mobile Apps"
prs.core_properties.author = f"{P1}, {P2}, {P3}"
prs.save(OUT)
print(len(order), "slides")
