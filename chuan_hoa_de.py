#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
chuan_hoa_de.py — Chuẩn hoá trình bày đề kiểm tra môn Toán theo chuẩn HH2627.
Dùng:  python3 chuan_hoa_de.py <input.docx> [output.docx] [--mon "Toán 6"] [--ki I]
Tự động áp: lề chuẩn · font Times New Roman · header + footer Hiếu Học ·
căn tab phương án trắc nghiệm (4 cột / 2 cột) · khử marker tab · bỏ nhãn mức độ,
cụm "PHẦN HÌNH", "HẾT PHẦN HÌNH" và dòng ghi chú nội bộ.
Idempotent: chạy lại nhiều lần không nhân đôi header/footer.
"""
import sys, re, argparse
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FOUR=[Cm(4.6),Cm(9.2),Cm(13.8)]; TWO=[Cm(9.2)]; RIGHT=Cm(18.4); MID=Cm(9.2)
GREY=RGBColor(0x55,0x55,0x55)

# ---------- helpers ----------
def _font(r,size=13,color=None):
    r.font.name='Times New Roman'; r.font.size=Pt(size)
    if color: r.font.color.rgb=color
    rpr=r._r.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii','w:hAnsi','w:cs'): rf.set(qn(a),'Times New Roman')
def _pbdr(p,where):
    pPr=p._p.get_or_add_pPr()
    old=pPr.find(qn('w:pBdr'))
    if old is not None: pPr.remove(old)
    b=OxmlElement('w:pBdr'); e=OxmlElement('w:'+where)
    e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'6'); e.set(qn('w:color'),'555555'); e.set(qn('w:space'),'4')
    b.append(e); pPr.append(b)
def _clear_hf(part):
    for p in list(part.paragraphs):
        p._p.getparent().remove(p._p)
    part.add_paragraph()
def _pagefield(p):
    fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),' PAGE ')
    rr=OxmlElement('w:r'); t=OxmlElement('w:t'); t.text='1'; rr.append(t); fld.append(rr); p._p.append(fld)

MARK=re.compile(r'ZZTABZZ|ZZBRZZ|@T@|@N@')
def _expand_markers(doc):
    for p in doc.paragraphs:
        if not MARK.search(p.text): continue
        for r in list(p.runs):
            for wt in list(r._r.findall(qn('w:t'))):
                txt=wt.text or ""
                if not MARK.search(txt): continue
                toks=re.split(r'(ZZTABZZ|ZZBRZZ|@T@|@N@)',txt); idx=list(r._r).index(wt); r._r.remove(wt)
                for tok in toks:
                    if tok in ('ZZTABZZ','@T@'): el=OxmlElement('w:tab')
                    elif tok in ('ZZBRZZ','@N@'): el=OxmlElement('w:br')
                    elif tok=='': continue
                    else: el=OxmlElement('w:t'); el.set(qn('xml:space'),'preserve'); el.text=tok
                    r._r.insert(idx,el); idx+=1

LABEL=re.compile(r'\s*\((?:NB|TH|VD|VDC)\)')
def _strip_text(doc):
    for p in doc.paragraphs:
        t=p.text
        if 'PHẦN HÌNH' in t or LABEL.search(t) or 'Phần Hình do OB Hình' in t or 'Phần Số do OB' in t:
            if 'Phần Hình do OB Hình' in t or 'Phần Số do OB' in t:
                p._p.getparent().remove(p._p); continue
            for r in p.runs:
                s=r.text
                s=s.replace('HẾT PHẦN HÌNH','HẾT')
                s=s.replace(' · PHẦN HÌNH','').replace('· PHẦN HÌNH ·','·').replace('PHẦN HÌNH ·','').replace('PHẦN HÌNH','')
                s=LABEL.sub('', s)
                r.text=s

def _is_opt(p):
    got=set(r.text.strip() for r in p.runs if r.bold and r.text.strip() in ("A.","B.","C.","D."))
    return {"A.","B.","C.","D."}<=got
def _has_tab(p): return any(r._r.find(qn('w:tab')) is not None for r in p.runs)
def _has_br(p): return any(r._r.find(qn('w:br')) is not None for r in p.runs)
def _ins_tabs(p):
    runs=p.runs
    for idx,r in enumerate(runs):
        if r.bold and r.text.strip() in ("B.","C.","D."):
            if idx>0 and runs[idx-1].text.endswith(' '): runs[idx-1].text=runs[idx-1].text.rstrip(' ')
            wt=r._r.find(qn('w:t')); tb=OxmlElement('w:tab')
            r._r.insert(list(r._r).index(wt) if wt is not None else len(list(r._r)), tb)
def _set_stops(p,S):
    pPr=p._p.find(qn('w:pPr'))
    if pPr is not None:
        o=pPr.find(qn('w:tabs'))
        if o is not None: pPr.remove(o)
    ts=p.paragraph_format.tab_stops
    for x in S: ts.add_tab_stop(x,WD_TAB_ALIGNMENT.LEFT)

def chuan_hoa(path_in, path_out, mon="Toán", ki="I"):
    d=Document(path_in)
    # 1) le + font mac dinh
    s=d.sections[0]; s.top_margin=Cm(1); s.bottom_margin=Cm(1); s.left_margin=Cm(1.3); s.right_margin=Cm(1.3)
    try:
        st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(13)
        rpr=st.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
        if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:ascii','w:hAnsi','w:cs'): rf.set(qn(a),'Times New Roman')
    except KeyError: pass
    # 2) khu marker, bo chu thua
    _expand_markers(d); _strip_text(d)
    # 3) can tab phuong an
    for p in d.paragraphs:
        if _is_opt(p):
            if not _has_tab(p): _ins_tabs(p)
            _set_stops(p, TWO if _has_br(p) else FOUR)
    # 4) header + footer (idempotent)
    sec=d.sections[0]
    sec.header.is_linked_to_previous=False; _clear_hf(sec.header)
    hp=sec.header.paragraphs[0]; hp.paragraph_format.tab_stops.add_tab_stop(RIGHT,WD_TAB_ALIGNMENT.RIGHT)
    _font(hp.add_run("HỆ THỐNG PHÁT TRIỂN NGUỒN LỰC HIẾU HỌC"),10,GREY); hp.add_run("\t")
    _font(hp.add_run(f"Đề kiểm tra cuối học kì {ki} - {mon}"),10,GREY); _pbdr(hp,'bottom')
    sec.footer.is_linked_to_previous=False; _clear_hf(sec.footer)
    fp=sec.footer.paragraphs[0]
    ts=fp.paragraph_format.tab_stops; ts.add_tab_stop(MID,WD_TAB_ALIGNMENT.CENTER); ts.add_tab_stop(RIGHT,WD_TAB_ALIGNMENT.RIGHT)
    _pbdr(fp,'top')
    _font(fp.add_run("© Hiếu Học - TL nội bộ"),10,GREY); fp.add_run("\t")
    _font(fp.add_run("Tập trung - Tự Tin - Chiến thắng"),10,GREY); fp.add_run("\t")
    _font(fp.add_run("Trang "),10,GREY); _pagefield(fp)
    d.save(path_out)
    return path_out

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("output",nargs="?")
    ap.add_argument("--mon",default="Toán"); ap.add_argument("--ki",default="I")
    a=ap.parse_args()
    out=a.output or a.input.replace(".docx","_chuan.docx")
    chuan_hoa(a.input,out,a.mon,a.ki); print("Đã chuẩn hoá ->",out)
