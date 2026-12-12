# -*- coding: utf-8 -*-
"""The final cheat sheet as a Word document: A4, ONE side, three columns, in colour.

One page is the whole specification, so to_pdf asserts it.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from glossary_e2 import GROUPS

from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

GREEN = RGBColor(0x1A, 0x64, 0x50); DEEP = RGBColor(0x0C, 0x3F, 0x31)
INK   = RGBColor(0x17, 0x20, 0x1B); SOFT = RGBColor(0x30, 0x3C, 0x35)
MUTE  = RGBColor(0x6D, 0x7A, 0x72); WHITE = RGBColor(0xFF, 0xFF, 0xFF)

BAND = {"w4":"2D5C7A","w5":"1A6450","w6a":"5B3F86","w6b":"8A5D12",
        "w7a":"7A3B6B","w7b":"1A6450","w7c":"8A2F3F"}
CHIP = {"w4":"D4E4F0","w5":"C4E3D4","w6a":"E2D8F2","w6b":"F0E2C6",
        "w7a":"F2D8EC","w7b":"C4E3D4","w7c":"F3D7DC"}
P = float(os.environ.get("PT", "5.9"))

NOTE = RGBColor(0x8A, 0x2F, 0x3F)
UNDER = {"nominalism", "the pipeline", "standpoint theory", "S knows that p",
         "agnotology", "a priori, a posteriori"}

def shade(p, fill):
    el = OxmlElement("w:shd"); el.set(qn("w:val"),"clear")
    el.set(qn("w:color"),"auto"); el.set(qn("w:fill"),fill)
    p._p.get_or_add_pPr().append(el)

def chip(run, fill):
    el = OxmlElement("w:shd"); el.set(qn("w:val"),"clear")
    el.set(qn("w:color"),"auto"); el.set(qn("w:fill"),fill)
    run._r.get_or_add_rPr().append(el)

def columns(section, n, space=130):
    c = section._sectPr.xpath("./w:cols")[0]
    c.set(qn("w:num"), str(n)); c.set(qn("w:space"), str(space)); c.set(qn("w:equalWidth"),"1")

TOKEN = re.compile(r"(<b>|</b>|<i>|</i>|<n>|</n>)")
def runs(p, html, size, colour=SOFT, bold=False, ital=False, fill=None, under=False):
    import html as _h
    html = _h.unescape(html); b0, i0, c0 = bold, ital, colour
    for part in TOKEN.split(html):
        if part == "<b>":  bold = True;  continue
        if part == "</b>": bold = b0;    continue
        if part == "<i>":  ital = True;  continue
        if part == "</i>": ital = i0;    continue
        if part == "<n>":  colour = NOTE; bold = True; continue
        if part == "</n>": colour = c0;   bold = b0;   continue
        part = re.sub(r"<[^>]+>", "", part)
        if not part: continue
        r = p.add_run(part)
        r.font.size = Pt(size); r.font.bold = bold; r.font.italic = ital
        r.font.underline = under
        r.font.color.rgb = colour; r.font.name = "Calibri"
        if fill: chip(r, fill)

def bar(p, hexcol):
    """A thin rule down the left of a table's rows, so they read as one block."""
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr"); left = OxmlElement("w:left")
    left.set(qn("w:val"),"single"); left.set(qn("w:sz"),"6")
    left.set(qn("w:space"),"3"); left.set(qn("w:color"),hexcol)
    bdr.append(left); pPr.append(bdr)

def para(doc, after=0, before=0, keep=True, with_next=False):
    p = doc.add_paragraph(); f = p.paragraph_format
    f.space_after = Pt(after); f.space_before = Pt(before)
    f.line_spacing = 0.94; f.keep_together = keep; f.keep_with_next = with_next
    return p

def build():
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(P)
    s = doc.sections[0]
    s.page_width, s.page_height = Mm(210), Mm(297)
    for m in ("top_margin","bottom_margin","left_margin","right_margin"):
        setattr(s, m, Mm(5))
    columns(s, 3)

    h = para(doc, after=2.5)
    runs(h, "PHI2394 · exam 2 · weeks 4 to 7", P + 2.0, GREEN, bold=True)

    for gid, title, rows in GROUPS:
        hp = para(doc, before=2.0, after=1.2, with_next=True); shade(hp, BAND[gid])
        runs(hp, " " + re.sub(r"&middot;", "·", re.sub(r"<[^>]+>","",title)),
             P + 1.0, WHITE, bold=True)
        for term, who, body in rows:
            if isinstance(body, list):
                cap = para(doc, after=0.8, with_next=True)
                runs(cap, " " + term + " ", P + 0.7, DEEP, bold=True, fill=CHIP[gid], under=(term in UNDER))
                if who: runs(cap, "  " + who, P - 0.7, MUTE, ital=True)
                for k, (key, val) in enumerate(body):
                    rp = para(doc, after=0.8 if k == len(body) - 1 else 0.4,
                              with_next=(k < len(body) - 1))
                    rp.paragraph_format.left_indent = Pt(5)
                    bar(rp, BAND[gid])
                    runs(rp, key + "  ", P + 0.2, DEEP, bold=True, under=(key in UNDER))
                    runs(rp, val[0].upper() + val[1:] if val[:1].isalpha() else val, P, SOFT)
                continue
            if not term:
                pp = para(doc, after=1.2)
                pp.paragraph_format.left_indent = Pt(5)
                bar(pp, BAND[gid])
                runs(pp, body, P, SOFT)
                continue
            tp = para(doc, after=1.2)
            runs(tp, " " + term + " ", P + 0.7, DEEP, bold=True, fill=CHIP[gid], under=(term in UNDER))
            runs(tp, " ", P)
            if who: runs(tp, who + "  ", P - 0.7, MUTE, ital=True)
            runs(tp, body[0].upper() + body[1:] if body[0].isalpha() else body, P, SOFT)

    out = os.path.join(REPO, "exam-2", "PHI2394 exam 2 cheat sheet.docx")
    doc.save(out); return out

def to_pdf(path, want=1):
    import subprocess
    subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",
                    os.path.dirname(path), path], check=True, capture_output=True)
    pdf = path[:-5] + ".pdf"
    n = len(re.findall(rb"/Type\s*/Page[^s]", open(pdf,"rb").read()))
    assert n == want, "the sheet came out as %d pages at %.2fpt" % (n, P)
    return pdf, n

if __name__ == "__main__":
    p = build(); print("docx", os.path.getsize(p), "bytes, %.2fpt" % P)
    pdf, n = to_pdf(p); print("pdf", os.path.getsize(pdf), "bytes,", n, "page")
