# -*- coding: utf-8 -*-
"""Bring the merged deck in line with the UI part:

1. "What Is a User Interface?" gets the same timed build as the UI part
   (see ../Bolum_UI_Temelleri/slide_timeline.py).
2. "Where Users Look on a Web Page" (desktop eye-tracking data) is removed,
   with its reference; later reference numbers move down by one everywhere.

    python patch_merged_ui_slide.py Mobile_UI_Design_Final_v4.pptx Mobile_UI_Design_Final_v5.pptx

The diagram shapes on that slide are loose shapes; this groups them into
user, ux, ui and app (by their position and text) and adds the timeline.
The input file is not changed.
"""
import os
import re
import sys

from pptx import Presentation

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Bolum_UI_Temelleri"))
from slide_timeline import add_timeline  # noqa: E402

SRC, OUT = sys.argv[1:3]
IN = 914400

prs = Presentation(SRC)
slide = next(s for s in prs.slides if s.shapes.title is not None and s.shapes.title.text.strip() == "What Is a User Interface?")


def key(sh):
    """Which group a diagram shape belongs to, or None for the title, text and caption."""
    if sh.is_placeholder:
        return None
    x, y = sh.left / IN, sh.top / IN
    t = sh.text_frame.text.strip() if sh.has_text_frame else ""
    if y > 3.6:  # the UX ellipse at the bottom right; the caption sits lower, at the left
        return "ux" if x > 8.5 and not t.startswith("Definition") else None
    if y < 1.4:
        return None
    if x < 3.9:
        return "user"
    if 3.9 <= x < 5.1:  # between User and UI: input goes with UI, output with App
        return "ui" if (t == "input" or (not t and y < 2.5)) else "app"
    if 5.1 <= x < 8.1:
        return "ui"
    return "app"  # request, response and the App and data box


parts = {"user": [], "ux": [], "ui": [], "app": []}
for sh in list(slide.shapes):
    k = key(sh)
    if k:
        parts[k].append(sh)
print({k: len(v) for k, v in parts.items()})
assert [len(parts[k]) for k in ("user", "ux", "ui", "app")] == [5, 3, 7, 11], "unexpected slide layout"

groups = {}
for k, shapes in parts.items():
    g = slide.shapes.add_group_shape(shapes)
    g.name = f"Diagram {k}"
    groups[k] = g
add_timeline(slide, groups)

# ---------------------------------------------------------------- drop the eye-tracking slide
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
DROP_TITLE, DROP_REF = "Where Users Look on a Web Page", "Scrolling and attention"
slides = list(prs.slides)
gone = next(s for s in slides if s.shapes.title is not None and s.shapes.title.text.strip() == DROP_TITLE)

# its reference number, from the reference list
ref_par = num = None
for s in slides:
    for sh in s.placeholders:
        if sh.has_text_frame:
            for para in sh.text_frame.paragraphs:
                m = re.match(r"\[(\d+)\]", para.text)
                if m and DROP_REF in para.text:
                    ref_par, num = para, int(m.group(1))
assert num, "reference not found"
ref_par._p.getparent().remove(ref_par._p)

lst = prs.slides._sldIdLst
for e in list(lst):
    if prs.part.related_part(e.rId) is gone.part:
        lst.remove(e)
        prs.part.drop_rel(e.rId)

# [n] -> [n-1] for n > num, on slides and in speaker notes
used = 0
for s in prs.slides:
    roots = [s._element] + ([s.notes_slide._element] if s.has_notes_slide else [])
    for root in roots:
        for t in root.iter(A + "t"):
            if t.text and f"[{num}]" in t.text:
                used += 1
            if t.text:
                t.text = re.sub(r"\[(\d+)\]", lambda m: f"[{int(m.group(1)) - 1}]" if int(m.group(1)) > num else m.group(0), t.text)
assert used == 0, f"[{num}] is still cited on another slide"

# slide numbers follow the new order
F = A + "fld"
for n, s in enumerate(prs.slides, 1):
    for fld in s._element.iter(F):
        if fld.get("type") == "slidenum":
            for t in fld.iter(A + "t"):
                t.text = str(n)
print(f"removed '{DROP_TITLE}' and reference [{num}]; {len(prs.slides)} slides")
prs.save(OUT)
print("saved", OUT)
