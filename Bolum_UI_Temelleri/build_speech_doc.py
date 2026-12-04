# -*- coding: utf-8 -*-
"""Writes Konusma_Metni.docx: the slide-by-slide speech, English and Turkish
side by side, with a short delivery tip and the time for each slide.

    python build_speech_doc.py
"""
import re

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

import speech_script as SP
import ui_basics_content as EN
import ui_basics_content_tr as TR

WPM = 120
BLUE = RGBColor(0x1F, 0x3A, 0x8A)
GREY = RGBColor(0x55, 0x5B, 0x6B)


def wc(t):
    return len(re.findall(r"\S+", t))


def mmss(sec):
    return f"{int(sec // 60)}:{int(round(sec % 60)):02d}"


def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def cell_text(cell, text, size=12, bold=False, color=None, italic=False):
    cell.text = ""
    paras = text.split("\n\n")
    for i, para in enumerate(paras):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.2
        r = p.add_run(para)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        if color:
            r.font.color.rgb = color


doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Cm(1.8))
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(11)

h = doc.add_heading("Konuşma metni / Speech script", level=0)
doc.add_paragraph(f"{EN.TITLE}\n{TR.TITLE}")

total = SP.words("en")
p = doc.add_paragraph()
p.add_run("Nasıl kullanılır? ").bold = True
p.add_run(
    "Her slayt için soldaki İngilizce metni sesli oku, sağdaki Türkçe metin anlamı kontrol etmek için. "
    "Mavi kutudaki ipucu o slaytta ne yapacağını söylüyor. Kelimeleri ezberleme, her slaytın ana fikrini sırayla öğren. "
    f"Toplam {total} İngilizce kelime, sakin bir hızla (dakikada {WPM} kelime) yaklaşık {mmss(total / WPM * 60)} dakika. "
    "Kaynakça slaytlarında (10 ve 11) konuşmana gerek yok.")

# timing overview
t = doc.add_table(rows=1, cols=4)
t.style = "Light Grid Accent 1"
for c, txt in zip(t.rows[0].cells, ("Slayt", "Slide title", "Slayt başlığı", "Süre")):
    cell_text(c, txt, size=11, bold=True)
run = 0.0
for s in SP.SPEECH:
    sec_ = wc(s["en"]) / WPM * 60
    run += sec_
    row = t.add_row().cells
    cell_text(row[0], str(s["slide"]), size=11)
    cell_text(row[1], s["en_title"], size=11)
    cell_text(row[2], s["tr_title"], size=11)
    cell_text(row[3], f"{mmss(sec_)}  (toplam {mmss(run)})", size=11)

for s in SP.SPEECH:
    doc.add_page_break()
    hd = doc.add_heading(f"Slayt {s['slide']}  ·  {s['en_title']}  /  {s['tr_title']}", level=1)
    sec_ = wc(s["en"]) / WPM * 60
    tip = doc.add_table(rows=1, cols=1)
    tip.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tip.rows[0].cells[0]
    shade(c, "E7ECFF")
    cell_text(c, f"İpucu: {s['tip']}   ·   Süre: yaklaşık {mmss(sec_)}", size=11, color=BLUE, bold=True)
    doc.add_paragraph()
    tb = doc.add_table(rows=2, cols=2)
    tb.style = "Table Grid"
    for c_, txt in zip(tb.rows[0].cells, ("English (sesli oku)", "Türkçe (anlamı)")):
        shade(c_, "F2F4F8")
        cell_text(c_, txt, size=11, bold=True, color=GREY)
    cell_text(tb.rows[1].cells[0], s["en"], size=14)
    cell_text(tb.rows[1].cells[1], s["tr"], size=12, color=GREY)

doc.add_page_break()
doc.add_heading("Olası sorular ve cevaplar / Possible questions", level=1)
qa = doc.add_table(rows=1, cols=2)
qa.style = "Table Grid"
for c_, txt in zip(qa.rows[0].cells, ("English", "Türkçe")):
    shade(c_, "F2F4F8")
    cell_text(c_, txt, size=11, bold=True, color=GREY)
for (qe, ae), (qt, at) in zip(EN.QA, TR.QA):
    row = qa.add_row().cells
    cell_text(row[0], f"Q: {qe}\n\nA: {ae}", size=11)
    cell_text(row[1], f"S: {qt}\n\nC: {at}", size=11, color=GREY)

doc.save("Konusma_Metni.docx")
print("saved Konusma_Metni.docx,", total, "words")
