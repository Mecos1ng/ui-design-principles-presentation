# -*- coding: utf-8 -*-
"""Apply the current UI_TIMELINE to a deck that already has the timed UI slide.

    python retime_ui_slide.py IN.pptx OUT.pptx      (IN and OUT may be the same file)
    python retime_ui_slide.py IN.pptx OUT.pptx off  (remove the timer: the diagram is always visible)

Only the slide 3 timer and its seconds counter change; all other slides, text
and speaker notes stay as they are in the input file.
"""
import sys

from pptx import Presentation
from pptx.oxml.ns import qn

from slide_timeline import UI_TIMELINE, add_timeline

SRC, OUT = sys.argv[1:3]
OFF = sys.argv[3:] == ["off"]
prs = Presentation(SRC)
for slide in prs.slides:
    groups = {sh.name.split()[1]: sh for sh in slide.shapes if sh.name.startswith("Diagram ")}
    if set(groups) == {"user", "ux", "ui", "app"}:
        break
else:
    sys.exit("no timed UI slide in " + SRC)
for sh in [sh for sh in slide.shapes if sh.name.startswith("Counter ")]:
    sh._element.getparent().remove(sh._element)
if OFF:
    for el in slide._element.findall(qn("p:timing")):
        slide._element.remove(el)
else:
    add_timeline(slide, groups)
prs.save(OUT)
print("saved", OUT, "no timer" if OFF else UI_TIMELINE)
