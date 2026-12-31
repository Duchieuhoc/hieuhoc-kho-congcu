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
LOAI="cuối"; PHUT=90; NHAN_DE="ĐỀ"   # [VA 30/12/2026] doi qua --loai giữa|cuối, --phut 60|90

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
    # nhan dien KHONG phu thuoc dam: pandoc doi khi lam mat dam marker "A."/"B."/"C."/"D."
    got=set(r.text.strip() for r in p.runs if r.text.strip() in ("A.","B.","C.","D."))
    return {"A.","B.","C.","D."}<=got
def _rebold_markers(p):
    # dam bao 4 marker A./B./C./D. luon in dam (sua loi pandoc lam mat dam)
    for r in p.runs:
        if r.text.strip() in ("A.","B.","C.","D."): r.bold=True
def _has_tab(p): return any(r._r.find(qn('w:tab')) is not None for r in p.runs)
def _has_br(p): return any(r._r.find(qn('w:br')) is not None for r in p.runs)
def _ins_tabs(p):
    runs=p.runs
    for idx,r in enumerate(runs):
        if r.text.strip() in ("B.","C.","D."):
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
    c0=t.cell(0,0); c0.text=""; rr=c0.paragraphs[0].add_run("Họ và tên: "); rr.bold=True; c0.paragraphs[0].add_run("."*46)
    pl=c0.add_paragraph(); pl.add_run("Lớp: ").bold=True; pl.add_run("."*20+"  "); pl.add_run("Điểm: ").bold=True; pl.add_run("."*18)
    c1=t.cell(0,1); c1.text=""; r=c1.paragraphs[0].add_run("Nhận xét của giáo viên:"); r.bold=True
    # [VA 30/12/2026] neo ca hai o len TREN: kieu bang mac dinh cua pandoc canh hang dau xuong day, Word day "Nhan xet" xuong duoi
    from docx.enum.table import WD_ALIGN_VERTICAL
    c0.vertical_alignment=c1.vertical_alignment=WD_ALIGN_VERTICAL.TOP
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
        tp=_mk_title_p(doc, f"ĐỀ KIỂM TRA {LOAI.upper()} HỌC KÌ {ki} - {mon.upper()} - {NHAN_DE} {n:02d}", size=15)
        timep=_mk_title_p(doc, f"THỜI GIAN: {PHUT} PHÚT (không kể thời gian phát đề)", red=True, size=13)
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

RONG_BANG_DS=(Cm(15.0),Cm(1.6),Cm(1.6))   # Menh de | Dung | Sai (tong 18,2 cm, le trang cho 18,4 cm)
def _dung_bang(doc, menhde_ps):
    from docx.enum.table import WD_TABLE_ALIGNMENT
    t=doc.add_table(rows=1, cols=3); t.alignment=WD_TABLE_ALIGNMENT.CENTER; _tbl_borders(t)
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
    # [VA 30/12/2026] cot Dung, Sai hep lai. Word doc be rong o TUNG O (tcW), LibreOffice doc o luoi cot (gridCol): phai ghi ca hai + khoa co dinh.
    t.autofit=False
    for col,w in zip(t.columns, RONG_BANG_DS):
        col.width=w
        for c in col.cells: c.width=w
    tw=t._tbl.tblPr.find(qn('w:tblW'))
    if tw is None: tw=OxmlElement('w:tblW'); t._tbl.tblPr.append(tw)
    tw.set(qn('w:type'),'dxa'); tw.set(qn('w:w'),str(sum(w.twips for w in RONG_BANG_DS)))
    # xep dung thu tu the theo chuan OOXML de Word chac chan nhan "fixed"
    pr=t._tbl.tblPr; tt=['tblStyle','tblW','jc','tblInd','tblBorders','shd','tblLayout','tblCellMar','tblLook']
    for e in sorted(list(pr), key=lambda e: tt.index(e.tag.split('}')[1]) if e.tag.split('}')[1] in tt else 99): pr.append(e)



def xoa_ghichu_phanhinh(doc):
    for p in list(doc.paragraphs):
        tt=p.text.strip()
        if tt.startswith("Phần Hình (ghép") or tt.startswith("Phần Hình do OB") or "PHẦN HÌNH: ô Câu" in tt:
            p._p.getparent().remove(p._p)

def dam_bao_khung(doc):
    # moi dong "THỜI GIAN:" neu ngay sau khong phai bang -> chen bang khung Ho ten/Diem
    for p in list(doc.paragraphs):
        if p.text.strip().startswith("THỜI GIAN:"):
            nxt=p._p.getnext()
            if nxt is None or nxt.tag!=qn('w:tbl'):
                kh=_mk_khung(doc); p._p.addnext(kh._tbl)



TEN_PHAN = {
 "TOÁN 6": {"I":"TRẮC NGHIỆM NHIỀU LỰA CHỌN","II":"TRẮC NGHIỆM ĐÚNG / SAI","III":"TRẮC NGHIỆM TRẢ LỜI NGẮN","IV":"TỰ LUẬN"},
 "TOÁN 10": {"I":"TRẮC NGHIỆM NHIỀU LỰA CHỌN","II":"TRẮC NGHIỆM ĐÚNG/SAI","III":"TRẮC NGHIỆM TRẢ LỜI NGẮN","IV":"TỰ LUẬN"},
 "TOÁN 11": {"I":"TRẮC NGHIỆM NHIỀU LỰA CHỌN","II":"TRẮC NGHIỆM ĐÚNG/SAI","III":"TRẮC NGHIỆM TRẢ LỜI NGẮN","IV":"TỰ LUẬN"},
 "TOÁN 12": {"I":"TRẮC NGHIỆM NHIỀU LỰA CHỌN","II":"TRẮC NGHIỆM ĐÚNG/SAI","III":"TRẮC NGHIỆM TRẢ LỜI NGẮN","IV":"TỰ LUẬN"},
 "TOÁN 9": {"I":"TRẮC NGHIỆM CHỌN ĐÁP ÁN","II":"TRẮC NGHIỆM ĐÚNG/SAI","III":"TRẢ LỜI NGẮN","IV":"TỰ LUẬN"},
 "TOÁN 7": {"I":"TRẮC NGHIỆM KHÁCH QUAN","II":"TỰ LUẬN"},
 "TOÁN 8": {"I":"TRẮC NGHIỆM KHÁCH QUAN","II":"TỰ LUẬN"},
}
def chuan_nhan_phan(doc, mon):
    _base=re.split(r'\s*[·|]\s*', mon)[0].strip()   # cắt hậu tố "· HSG" khi tra TEN_PHAN
    names=TEN_PHAN.get(_base.upper()) or TEN_PHAN.get(mon.upper())
    if not names: return
    for p in doc.paragraphs:
        t=p.text.strip()
        m=_re2.match(r"^PHẦN\s+([IVX]+)\.?\s*(.*)$", t)
        if not m: continue
        key=m.group(1); rest=m.group(2).strip()
        if key in names and p.runs and "điểm)" not in t:
            full=f"PHẦN {key}. {names[key]}"
            if t!=full:
                p.runs[0].text=full
                for r in p.runs[1:]: r.text=""

# [VA 30/12] dòng dẫn chuẩn in nghiêng dưới tên phần (khung CV7991: 12 TN · 2 Đ/S · 4 TLN · TL)
DONG_DAN = {
 "I":"Học sinh trả lời từ câu 1 đến câu 12. Mỗi câu hỏi học sinh chỉ chọn một phương án.",
 "II":"Học sinh trả lời câu 1 và câu 2. Trong mỗi ý a), b), c), d), học sinh chọn đúng hoặc sai.",
 "III":"Học sinh trả lời từ câu 1 đến câu 4. Nếu đề yêu cầu làm tròn, chỉ làm tròn ở kết quả cuối cùng.",
 "IV":"Học sinh trình bày lời giải cho mỗi câu.",
}
def them_dong_dan(doc):
    from docx.text.paragraph import Paragraph
    for p in list(doc.paragraphs):
        m=_re2.match(r"^PHẦN\s+([IVX]+)\.", p.text.strip())
        if not m or m.group(1) not in DONG_DAN: continue
        nxt=p._p.getnext()   # idempotent: đã có dòng dẫn thì bỏ qua
        if nxt is not None and nxt.tag==qn('w:p') and Paragraph(nxt,doc).text.strip().startswith("Học sinh"): continue
        newp=OxmlElement('w:p'); p._p.addnext(newp)
        r=Paragraph(newp,doc).add_run(DONG_DAN[m.group(1)]); r.italic=True; _font(r,13)

def dung_khoi_dau(doc, mon, ki):
    if any(p.text.strip().startswith(("ĐỀ KIỂM TRA CUỐI HỌC KÌ","ĐỀ KIỂM TRA GIỮA HỌC KÌ")) for p in doc.paragraphs): return
    n=1
    for p in doc.paragraphs:
        m=_re2.search(r"ĐỀ\s*S?[ỐO]?\s*0*(\d+)", p.text)
        if m: n=int(m.group(1)); break
    for p in list(doc.paragraphs):
        tt=p.text.strip().upper()
        if (("PHẦN HÌNH" in tt and ("BẢN" in tt or "—" in p.text))
            or _re2.match(r"^ĐỀ\s*\d+\s*[—-]", tt)
            or _re2.match(r"^ĐỀ\s+S[ỐO]\s*\d+$", tt)
            or "(BẢN HS)" in tt or "(BẢN GV" in tt):
            p._p.getparent().remove(p._p)
    body=doc.element.body; first=None
    for ch in body.iterchildren():
        if ch.tag in (qn("w:p"), qn("w:tbl")): first=ch; break
    if first is None: return
    tp=_mk_title_p(doc, f"ĐỀ KIỂM TRA {LOAI.upper()} HỌC KÌ {ki} - {mon.upper()} - {NHAN_DE} {n:02d}", size=15)
    timep=_mk_title_p(doc, f"THỜI GIAN: {PHUT} PHÚT (không kể thời gian phát đề)", red=True, size=13)
    first.addprevious(tp._p); first.addprevious(timep._p)



def bo_dam_ycon_tl(doc):
    # trong PHẦN IV, bỏ in đậm các ý con tự luận a)/b)/c)/d) (giữ nhãn Bài, giữ nghiêng)
    in4=False
    for p in doc.paragraphs:
        t=p.text.strip()
        if t.startswith("PHẦN IV"): in4=True
        elif t.startswith("PHẦN "): in4=False
        if in4 and _re2.match(r"^[a-dA-D]\)", t):
            for r in p.runs: r.bold=False

_PAT_MID=_re2.compile(r'(?<=\S)\s+(?=[a-d]\)\s?)')   # khoảng trắng ngay trước ý con a)/b)/c)/d) GIỮA w:t
_PAT_HEAD=_re2.compile(r'^\s*[a-d]\)\s?')             # w:t MỞ ĐẦU bằng ý con (ở run khác)
def xuong_dong_ycon_tl(doc):
    # PHẦN IV: ý con tự luận a)/b)/c)/d) -> chèn xuống dòng (w:br) ngay trước mỗi ý, dù marker nằm
    # giữa / đầu / cuối một w:t (text tách qua nhiều run do công thức OMML). Không đụng run toán.
    in4=False
    for p in doc.paragraphs:
        t=p.text.strip()
        if t.startswith("PHẦN IV"): in4=True
        elif t.startswith("PHẦN "): in4=False
        if not in4: continue
        wts=[wt for r in p.runs for wt in r._r.findall(qn('w:t'))]
        for i,wt in enumerate(wts):
            txt=wt.text or ""
            segs=_PAT_MID.split(txt)
            if len(segs)>=2:                       # marker GIỮA w:t -> tách + chèn br
                par=wt.getparent(); idx=list(par).index(wt); par.remove(wt)
                for j,seg in enumerate(segs):
                    if j>0: par.insert(idx, OxmlElement('w:br')); idx+=1
                    if seg:
                        el=OxmlElement('w:t'); el.set(qn('xml:space'),'preserve'); el.text=seg
                        par.insert(idx, el); idx+=1
                continue
            if i>0 and _PAT_HEAD.match(txt):        # marker MỞ ĐẦU w:t (sau w:t đầu câu) -> chèn br trước
                prev=wt.getprevious()
                if prev is None or prev.tag!=qn('w:br'):
                    wt.addprevious(OxmlElement('w:br'))



def dongbo_tn_hinh(doc):
    # Dua dap an TN phan Hinh (✓ + "Lời giải.") ve kieu Dai: gop 4 phuong an 1 dong + "Đáp án: X."
    ps=doc.paragraphs; in1=False; jobs=[]; i=0
    while i < len(ps):
        t=ps[i].text.strip()
        if t.startswith("PHẦN II"): in1=False
        elif t.startswith("PHẦN I"): in1=True
        if in1 and _re2.match(r"^Câu\s+\d+\.", t):
            opts=[]; j=i+1
            while j < len(ps) and _re2.match(r"^(✓\s*)?[A-D]\.", ps[j].text.strip()):
                opts.append(ps[j]); j+=1
            lg = ps[j] if j<len(ps) and ps[j].text.strip().startswith("Lời giải") else None
            if len(opts)>=2: jobs.append((opts,lg))
            i=j; continue
        i+=1
    for opts,lg in jobs:
        letter=None; vals=[]
        for op in opts:
            mt=_re2.match(r"^(✓\s*)?([A-D])\.\s*(.*)$", op.text.strip())
            if not mt: vals=[]; break
            if mt.group(1): letter=mt.group(2)
            vals.append((mt.group(2), mt.group(3)))
        if not vals or letter is None: continue
        if any(op._p.findall(qn("m:oMath")) for op in opts): 
            # co cong thuc -> chi bo ✓/bold, them dong Đáp án; giu 4 dong
            for op in opts:
                for r in op.runs:
                    if "✓" in r.text: r.text=r.text.replace("✓","").lstrip()
                    r.bold=False
            if lg and lg.runs and "Lời giải" in lg.runs[0].text:
                lg.runs[0].text=f"Đáp án: {letter}. "; lg.runs[0].bold=True
            continue
        first=opts[0]
        for r in list(first.runs): r._r.getparent().remove(r._r)
        for idx,(lt,val) in enumerate(vals):
            rb=first.add_run(f"{lt}."); rb.bold=True
            first.add_run(" "+val+("     " if idx<len(vals)-1 else ""))
        for op in opts[1:]: op._p.getparent().remove(op._p)
        if lg and lg.runs and "Lời giải" in lg.runs[0].text:
            lg.runs[0].text=f"Đáp án: {letter}. "; lg.runs[0].bold=True


def _ins_breaks(p):
    # Chen xuong dong truoc B./C./D. -> moi phuong an 1 dong (cot 1)
    runs=p.runs
    for idx,r in enumerate(runs):
        if r.text.strip() in ("B.","C.","D."):
            if idx>0 and runs[idx-1].text.endswith(' '): runs[idx-1].text=runs[idx-1].text.rstrip(' ')
            wt=r._r.find(qn('w:t')); br=OxmlElement('w:br')
            r._r.insert(list(r._r).index(wt) if wt is not None else len(list(r._r)), br)
import re as _re_cot
def _so_cot(p):
    # LUAT②: UU TIEN 4 cot; do BE RONG HIEN THI phuong an DAI NHAT, KE CA cong thuc OMML (m:t),
    # bo qua cau dan truoc marker A. (vá 30-12: truoc chi do p.text -> math dai bi tuong ngan -> tran).
    # A4 vung 18,4cm, Times 13: 4 cot~4,6cm(~20 kt) | 2 cot~9,2cm(~42 kt) | con lai 1 cot.
    segs=[]; cur=-1
    for ch in p._p:
        tag=ch.tag
        if tag==qn('w:r'):
            txt=''.join((t.text or '') for t in ch.findall(qn('w:t')))
            rpr=ch.find(qn('w:rPr'))
            ism=(rpr is not None and rpr.find(qn('w:b')) is not None and txt.strip() in ("A.","B.","C.","D."))
            if ism: cur+=1; segs.append(0)
            elif cur>=0: segs[cur]+=len(txt)
        elif tag==qn('m:oMath'):
            mt=''.join((t.text or '') for t in ch.findall('.//'+qn('m:t')))
            if cur>=0: segs[cur]+=len(mt)
    if len(segs)>=4:
        maxlen=max(segs)
    else:  # fallback: khong tach duoc 4 PA -> do p.text nhu cu
        parts=[x.strip() for x in _re_cot.split(r'[ABCD]\.', p.text) if x.strip()]
        maxlen=max((len(x) for x in parts), default=0)
    if maxlen<=20: return 4
    if maxlen<=42: return 2
    return 1
def _ins_2cot(p):
    # 2 cot: tab truoc B. ; xuong dong truoc C. ; tab truoc D.
    runs=p.runs
    for idx,r in enumerate(runs):
        s=r.text.strip()
        if s in ("B.","D."):
            if idx>0 and runs[idx-1].text.endswith(' '): runs[idx-1].text=runs[idx-1].text.rstrip(' ')
            wt=r._r.find(qn('w:t')); el=OxmlElement('w:tab')
            r._r.insert(list(r._r).index(wt) if wt is not None else len(list(r._r)), el)
        elif s=="C.":
            if idx>0 and runs[idx-1].text.endswith(' '): runs[idx-1].text=runs[idx-1].text.rstrip(' ')
            wt=r._r.find(qn('w:t')); el=OxmlElement('w:br')
            r._r.insert(list(r._r).index(wt) if wt is not None else len(list(r._r)), el)

def dongbo_nhan_gv(doc):
    """Ep nhan loi giai ban GV ve chuan: 'Đáp án:' (I·II·III) va 'Lời giải:' (IV); TN them dau cham cuoi."""
    for p in doc.paragraphs:
        if not p.runs: continue
        # ca le: 'Đáp án: X' (TN, 1 chu A-D) thieu dau cham, du trai nhieu run
        full=p.text.strip()
        if _re2.match(r'^Đáp án:\s*[A-D]\s*$', full):
            for r in reversed(p.runs):
                if r.text.strip(): r.text=r.text.rstrip()+'.'; break
            continue
        r0=p.runs[0]; h=r0.text.lstrip()
        if not h:
            if len(p.runs)>1: r0=p.runs[1]; h=r0.text.lstrip()
            if not h: continue
        low=h
        # Lời giải. / Lời giải  -> Lời giải:
        m=_re2.match(r'^Lời giải\s*[\.:]?', low)
        if m and not low.startswith("Lời giải:"):
            r0.text=r0.text.replace(m.group(0), "Lời giải:", 1); continue
        # ĐA / Đáp số / Đáp án (thiếu hai chấm) -> Đáp án:
        m=_re2.match(r'^(Đáp án|Đáp số|ĐA)\s*[\.:]?\s*', low)
        if m:
            rest=low[m.end():]
            pre="Đáp án: "
            # TN: dap an chi 1 chu A-D -> bao dam co dau cham cuoi
            mm=_re2.match(r'^([A-D])\s*\.?\s*$', rest)
            if mm: rest=f"{mm.group(1)}."
            r0.text=r0.text.replace(h[:len(h)], pre+rest, 1) if r0.text.strip()==h else (pre+rest)
    return doc

def giu_lien(doc):
    """[VA 30/12/2026] Khong bo roi ten phan o cuoi trang."""
    ps=doc.paragraphs
    for i,p in enumerate(ps):
        if re.match(r'PHẦN [IVX]+\.',p.text.strip()):
            p.paragraph_format.keep_with_next=True
            if i+1<len(ps) and ps[i+1].text.strip().startswith("Học sinh"): ps[i+1].paragraph_format.keep_with_next=True
    # bang Dung/Sai: di lien mot khoi, hang tieu de khong roi le o cuoi trang
    for t in doc.tables:
        if t.rows[0].cells[0].text.strip()=="Mệnh đề":
            for r in t.rows[:-1]:
                for c in r.cells:
                    for p in c.paragraphs: p.paragraph_format.keep_with_next=True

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
    normalize_title(d, mon, ki); dung_khoi_dau(d, mon, ki); chuan_nhan_phan(d, mon); clean_phan_labels(d)
    xoa_ghichu_phanhinh(d); dam_bao_khung(d)
    ghi_diem_phan(d, diem); them_dong_dan(d); bang_dungsai(d); bo_dam_ycon_tl(d); xuong_dong_ycon_tl(d); dongbo_tn_hinh(d); dongbo_nhan_gv(d)
    # 3) can cot phuong an: rat dai -> 1 cot (moi PA 1 dong); dai vua -> 2 cot; ngan -> 4 cot
    for p in d.paragraphs:
        if _is_opt(p):
            _rebold_markers(p)
            nc=_so_cot(p)
            if nc==1:
                if not _has_br(p): _ins_breaks(p)
            elif nc==2:
                if not (_has_tab(p) or _has_br(p)): _ins_2cot(p)
                _set_stops(p, TWO)
            else:
                if not _has_tab(p): _ins_tabs(p)
                _set_stops(p, FOUR)
    # 4) header + footer (idempotent)
    sec=d.sections[0]
    sec.header.is_linked_to_previous=False; _clear_hf(sec.header)
    hp=sec.header.paragraphs[0]; hp.paragraph_format.tab_stops.add_tab_stop(RIGHT,WD_TAB_ALIGNMENT.RIGHT)
    _font(hp.add_run("HỆ THỐNG PHÁT TRIỂN NGUỒN LỰC HIẾU HỌC"),10,GREY); hp.add_run("\t")
    _font(hp.add_run(f"Đề kiểm tra {LOAI} học kì {ki} - {mon}"),10,GREY); _pbdr(hp,'bottom')
    sec.footer.is_linked_to_previous=False; _clear_hf(sec.footer)
    fp=sec.footer.paragraphs[0]
    ts=fp.paragraph_format.tab_stops; ts.add_tab_stop(MID,WD_TAB_ALIGNMENT.CENTER); ts.add_tab_stop(RIGHT,WD_TAB_ALIGNMENT.RIGHT)
    _pbdr(fp,'top')
    _font(fp.add_run("© Hiếu Học - TL nội bộ"),10,GREY); fp.add_run("\t")
    _font(fp.add_run("Tập trung - Tự Tin - Chiến thắng"),10,GREY); fp.add_run("\t")
    _font(fp.add_run("Trang "),10,GREY); _pagefield(fp)
    giu_lien(d)
    d.save(path_out)
    return path_out

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("output",nargs="?")
    ap.add_argument("--mon",default="Toán"); ap.add_argument("--ki",default="I")
    ap.add_argument("--diem",default="")
    ap.add_argument("--loai",default="cuối",choices=["giữa","cuối"]); ap.add_argument("--phut",type=int,default=90)
    ap.add_argument("--nhan-de",default="ĐỀ")   # "ĐỀ HSG" cho goi hoc sinh gioi
    a=ap.parse_args(); LOAI=a.loai; PHUT=a.phut; NHAN_DE=a.nhan_de
    out=a.output or a.input.replace(".docx","_chuan.docx")
    dmap={}
    for kv in a.diem.split(';'):
        if '=' in kv: k,v=kv.split('=',1); dmap[k.strip()]=v.strip()
    chuan_hoa(a.input,out,a.mon,a.ki,dmap or None); print("Đã chuẩn hoá ->",out)
