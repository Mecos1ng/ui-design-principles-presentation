# -*- coding: utf-8 -*-
"""Timed build of the "What is a user interface?" diagram (slide 3).

When the slide opens, the diagram groups fade in on a timer (no clicks), and
a small seconds counter next to the slide number lets the speaker tap the
phone buttons (../kumanda.html) at the same moment. The final decks no longer
use it (merged deck v7 and later are static); kept for retime_ui_slide.py and
patch_merged_ui_slide.py, which made the timed v5 and v6.
"""
from lxml import etree
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

# seconds after the slide appears -> diagram groups that fade in
UI_TIMELINE = [(10, ("ux", "user")), (18, ("ui",)), (19, ("app",))]
COUNTER_END = 20  # the counter shows 0s ... 19s, then hides
COUNTER_COLOR = RGBColor(0x6B, 0x4F, 0xC8)
P = "http://schemas.openxmlformats.org/presentationml/2006/main"


def _counter_box(slide, x, y, h, t):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(0.3), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    r = tf.paragraphs[0].add_run()
    r.text = t
    r.font.size, r.font.bold = Pt(11), True
    r.font.color.rgb = COUNTER_COLOR
    tb.name = f"Counter {t}"
    return tb


def add_timeline(slide, groups):
    """groups: {"user"|"ux"|"ui"|"app": group shape}. Replaces any animation on the slide."""
    nid = iter(range(5, 10000))  # 1-4: root, main sequence and the two outer pars
    pars, bld = [], []

    def set_vis(spid, val):
        return (f'<p:set><p:cBhvr><p:cTn id="{next(nid)}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
                f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
                f'<p:to><p:strVal val="{val}"/></p:to></p:set>')

    def effect(spid, delay, cls, grp, fade):
        cid = next(nid)
        inner = set_vis(spid, "visible" if cls == "entr" else "hidden")
        if fade:
            inner += (f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{next(nid)}" dur="600"/>'
                      f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>')
        preset = 10 if fade else 1
        return (f'<p:par><p:cTn id="{cid}" presetID="{preset}" presetClass="{cls}" presetSubtype="0" fill="hold" grpId="{grp}" nodeType="withEffect">'
                f'<p:stCondLst><p:cond delay="{int(delay * 1000)}"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>')

    for sec, keys in UI_TIMELINE:
        for k in keys:
            pars.append(effect(groups[k].shape_id, sec, "entr", 0, True))

    # seconds counter, 5 px to the right of the slide number's (right-aligned) text
    num = next(sh for sh in slide.placeholders if "SLIDE_NUMBER" in str(sh.placeholder_format.type))
    x = (num.left + num.width) / 914400 - 0.1 + 5 / 96
    for t in range(COUNTER_END):
        tb = _counter_box(slide, x, num.top / 914400, num.height / 914400, f"{t}s")
        pars.append(effect(tb.shape_id, t, "entr", 0, False))
        pars.append(effect(tb.shape_id, t + 1, "exit", 1, False))
        bld += [f'<p:bldP spid="{tb.shape_id}" grpId="0" animBg="1"/>', f'<p:bldP spid="{tb.shape_id}" grpId="1" animBg="1"/>']

    xml = (f'<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
           '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
           '<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'
           '<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
           + "".join(pars) +
           '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
           '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
           '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
           '</p:childTnLst></p:cTn></p:par></p:tnLst>'
           f'<p:bldLst>{"".join(bld)}</p:bldLst></p:timing>')
    sld = slide._element
    for old in sld.findall(f"{{{P}}}timing"):
        sld.remove(old)
    el = etree.fromstring(xml)
    after = sld.find(f"{{{P}}}transition")
    if after is None:
        after = sld.find(f"{{{P}}}clrMapOvr")
    if after is not None:
        after.addnext(el)
    else:
        sld.find(f"{{{P}}}cSld").addnext(el)
