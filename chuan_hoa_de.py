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


# ---------- chuẩn hoá KHỐI ĐẦU ĐỀ (title block) về một mẫu ----------
import re as _re2
def _tbl_borders(t):
    tblPr=t._tbl.tblPr
    b=OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        e=OxmlElement('w:'+edge)
        e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:space'),'0'); e.set(qn('w:color'),'000000')
        b.append(e)
    tblPr.append(b)

def _mk_title_p(doc, text, red=False, size=15):
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(3)
    r=p.add_run(text); r.bold=True; r.font.size=Pt(size)
    r.font.name='Times New Roman'
    rpr=r._r.get_or_add_rPr(); rf=OxmlElement('w:rFonts')
    for a in ('w:ascii','w:hAnsi','w:cs'): rf.set(qn(a),'Times New Roman')
    rpr.append(rf)
    if red: r.font.color.rgb=RGBColor(0xC0,0x00,0x00)
    return p
def _mk_khung(doc):
    from docx.enum.table import WD_TABLE_ALIGNMENT
    t=doc.add_table(rows=1,cols=2); t.alignment=WD_TABLE_ALIGNMENT.CENTER; _tbl_borders(t)
    t.columns[0].width=Cm(8.0); t.columns[1].width=Cm(10.4)
    c0=t.cell(0,0); c0.text=""; rr=c0.paragraphs[0].add_run("Họ và tên: "); rr.bold=True
    rr2=c0.add_paragraph().add_run("Điểm:"); rr2.bold=True
    c1=t.cell(0,1); c1.text=""; r=c1.paragraphs[0].add_run("Nhận xét của GV:"); r.bold=True
    for cell in (c0,c1):
        for p in cell.paragraphs:
            for rn in p.runs:
                rn.font.name='Times New Roman'; rn.font.size=Pt(13)
    return t

def normalize_title(doc, mon="Toán", ki="I"):
    paras=doc.paragraphs
    # tìm các P mốc "HỆ THỐNG..." trong body (kiểu cần chuẩn hoá)
    anchors=[p for p in paras if p.text.strip()=="HỆ THỐNG PHÁT TRIỂN NGUỒN LỰC HIẾU HỌC"]
    for a in anchors:
        # thu thập 4 dòng khối đầu: a(HỆ THỐNG), title(MÔN TOÁN), time(ĐỀ SỐ..Thời gian), hoten(Họ và tên)
        block=[a]; sib=a
        for _ in range(6):
            nxt=sib._p.getnext()
            if nxt is None or nxt.tag!=qn('w:p'): break
            from docx.text.paragraph import Paragraph
            pp=Paragraph(nxt,doc); block.append(pp); sib=pp
            if 'Họ và tên' in pp.text or 'Họ tên' in pp.text: break
        txts=" ".join(p.text for p in block)
        if ('ĐÁP ÁN' in txts) or ('LỜI GIẢI' in txts):
            a._p.getparent().remove(a._p)   # chỉ bỏ dòng HỆ THỐNG trùng header, giữ nguyên khối đáp án
            continue
        m=_re2.search(r'ĐỀ\s*S[ỐO]\s*0*(\d+)', txts) or _re2.search(r'ĐỀ\s*0*(\d+)', txts)
        n=int(m.group(1)) if m else 1
        # dựng khối chuẩn, chèn trước a
        tp=_mk_title_p(doc, f"ĐỀ KIỂM TRA CUỐI HỌC KÌ {ki} - {mon.upper()} - ĐỀ {n:02d}", size=15)
        timep=_mk_title_p(doc, "THỜI GIAN: 90 PHÚT (không kể thời gian phát đề)", red=True, size=13)
        khung=_mk_khung(doc)
        a._p.addprevious(tp._p); a._p.addprevious(timep._p); a._p.addprevious(khung._tbl)
        for p in block: p._p.getparent().remove(p._p)

def clean_phan_labels(doc):
    for p in doc.paragraphs:
        t=p.text
        if t.strip().startswith("PHẦN ") and "(" in t:
            for r in p.runs:
                r.text=_re2.sub(r'\s*\((?:C[âa]u|B[àa]i)[^)]*\)','', r.text)


# ---------- ghi điểm mỗi PHẦN + bảng ĐÚNG/SAI ----------
def ghi_diem_phan(doc, diem):
    # diem: dict {'I':'3,0','II':'2,0',...}; thêm " (x,x điểm)" sau nhãn PHẦN nếu chưa có
    if not diem: return
    for p in doc.paragraphs:
        t=p.text.strip()
        if not t.startswith("PHẦN "): continue
        if "điểm)" in t: continue
        if not any(k in t.upper() for k in ("TRẮC NGHIỆM","TỰ LUẬN","TRẢ LỜI")): continue
        m=_re2.match(r'PHẦN\s+([IVX]+)', t)
        if not m: continue
        key=m.group(1)
        if key not in diem: continue
        if p.runs:
            r=p.runs[-1]; r.text=r.text.rstrip()+f" ({diem[key]} điểm)"

def _is_menhde(t):
    return bool(_re2.match(r'^\s*[a-dA-D]\)\s', t))

def bang_dungsai(doc):
    from docx.text.paragraph import Paragraph
    body=doc.element.body
    in_ds=False; i=0; kids=list(body.iterchildren())
    while i < len(kids):
        ch=kids[i]
        if ch.tag==qn('w:p'):
            t=Paragraph(ch,doc).text.strip()
            if t.startswith("PHẦN"):
                in_ds = ("ĐÚNG" in t.upper() and "SAI" in t.upper())
            elif in_ds and (t.startswith("Câu")):
                # nhay qua hinh ve / dong trong giua dong dan va menh de dau
                j=i+1
                while j < len(kids) and kids[j].tag==qn('w:p'):
                    tj=Paragraph(kids[j],doc).text.strip()
                    if _is_menhde(tj): break
                    if tj.startswith("Câu") or tj.startswith("PHẦN"): break
                    j+=1
                # gom cac menh de a) b) c) d) lien tiep
                md=[]
                while j < len(kids) and kids[j].tag==qn('w:p') and _is_menhde(Paragraph(kids[j],doc).text):
                    md.append(kids[j]); j+=1
                if len(md)>=2:
                    _dung_bang(doc, md)
                i=j; continue
        i+=1

def _dung_bang(doc, menhde_ps):
    from docx.enum.table import WD_TABLE_ALIGNMENT
    t=doc.add_table(rows=1, cols=3); t.alignment=WD_TABLE_ALIGNMENT.CENTER; _tbl_borders(t)
    t.columns[0].width=Cm(13.0); t.columns[1].width=Cm(2.2); t.columns[2].width=Cm(2.2)
    hd=t.rows[0].cells
    for c,txt in zip(hd,["Mệnh đề","Đúng","Sai"]):
        c.paragraphs[0].text=""; r=c.paragraphs[0].add_run(txt); r.bold=True
        r.font.name='Times New Roman'; r.font.size=Pt(13)
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        if txt!="Mệnh đề": c.paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
    # chèn bảng ngay trước mệnh đề đầu
    first=menhde_ps[0]; first.addprevious(t._tbl)
    # move từng w:p mệnh đề vào ô cột 1 (giữ nguyên OMML)
    for mp in menhde_ps:
        row=t.add_row(); cell=row.cells[0]
        # xoá paragraph rỗng mặc định của ô rồi gắn w:p gốc
        for pe in list(cell._tc.iterchildren()):
            if pe.tag==qn('w:p'): cell._tc.remove(pe)
        mp.getparent().remove(mp); cell._tc.append(mp)


def chuan_hoa(path_in, path_out, mon="Toán", ki="I", diem=None):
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
    normalize_title(d, mon, ki); clean_phan_labels(d)
    ghi_diem_phan(d, diem); bang_dungsai(d)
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
    ap.add_argument("--diem",default="")
    a=ap.parse_args()
    out=a.output or a.input.replace(".docx","_chuan.docx")
    dmap={}
    for kv in a.diem.split(';'):
        if '=' in kv: k,v=kv.split('=',1); dmap[k.strip()]=v.strip()
    chuan_hoa(a.input,out,a.mon,a.ki,dmap or None); print("Đã chuẩn hoá ->",out)
