# -*- coding: utf-8 -*-
"""Ghep phan DAI (gen_t9_v2) vao file HINH v2 theo vi tri xen (Dai so nho, Hinh so lon)."""
import gen_t9_v2 as G, re, copy, os, subprocess
from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
HIN="t9hinh_v2new"; OUT="out/t9full_v2"; os.makedirs(OUT, exist_ok=True)

def khoi_dai(k, gv, tag):
    """Tra 4 nhom paragraph: A=TN C1-3, DS=Dung/Sai Cau1, TLN=TLN Cau1, B=Bai1-3."""
    b=G.blocks(k, gv)
    def tn(cau,blk):
        o=blk["o"]; line=" \t".join(f"{'ABCD'[i]}. {o[i]}" for i in range(4))
        s=f"MK{tag}\n\n**Câu {cau}.** {blk['q']}\n\n{line}\n"
        if gv: s+=f"\n**Đáp án: {blk['k']}.**\n"
        return s
    # A
    A=f"MK{tag}\n\n" + tn(1,b['c1']).split('\n\n',1)[1] + "\n\nMK"+tag+"\n\n" + tn(2,b['c2']).split('\n\n',1)[1] + "\n\nMK"+tag+"\n\n" + tn(3,b['c3']).split('\n\n',1)[1]
    # DS
    dsl=["**Câu 1.** Xét tính đúng/sai của các khẳng định sau:"]
    for i,(t,v) in enumerate(b['ds']):
        dsl.append(f"&nbsp;&nbsp;**{'abcd'[i]})** {t}")
    if gv:
        dap=", ".join(f"{'abcd'[i]}) {'Đ' if v else 'S'}" for i,(t,v) in enumerate(b['ds']))
        dsl.append(f"*Đáp án:* {dap}.")
    DS="\n\n".join(f"MK{tag}\n\n"+x for x in dsl)
    # TLN
    TL=f"MK{tag}\n\n**Câu 1.** {b['tln']['q']}" + (f"\n\nMK{tag}\n\n**Đáp án: {b['tln']['ans']}.**" if gv else "")
    # B123
    Bl=["**Bài 1 *(2,0đ)*.**"]
    for lab,bb in [("a) *(0,75đ)*",b['b1a']),("b) *(0,75đ)*",b['b1b']),("c) *(0,5đ)*",b['b1c'])]:
        Bl.append(f"&nbsp;&nbsp;**{lab}** {bb['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else ""))
    Bl.append("**Bài 2 *(1,0đ)*.**")
    Bl.append(f"&nbsp;&nbsp;**a) *(0,5đ)*** {b['b2a']['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2a']['sol']}" if gv else ""))
    Bl.append(f"&nbsp;&nbsp;**b) *(0,5đ)*** {b['b2b']['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2b']['sol']}" if gv else ""))
    Bl.append("**Bài 3 *(1,0đ)*.**")
    Bl.append(f"&nbsp;&nbsp;**a) *(0,5đ)*** {b['b3a']['q']}" + (f"\n\n&nbsp;&nbsp;*Đáp số:* {b['b3a']['ans']}." if gv else ""))
    Bl.append(f"&nbsp;&nbsp;**b) *(0,5đ)*** {b['b3b']['q']}" + (f"\n\n&nbsp;&nbsp;*Đáp số:* {b['b3b']['ans']}." if gv else ""))
    B="\n\n".join(f"MK{tag}\n\n"+x for x in Bl)
    # build 1 docx chung, tach theo so nhom bang cac marker rieng
    parts={"A":A,"DS":DS,"TLN":TL,"B":B}
    out={}
    for key,txt in parts.items():
        md=f"out/_kd_{tag}_{key}.md"; open(md,"w").write(txt)
        subprocess.run(["pandoc",md,"-o",f"out/_kd_{tag}_{key}.docx"],check=True)
        d=Document(f"out/_kd_{tag}_{key}.docx"); els=[]
        for ch in d.element.body.iterchildren():
            if ch.tag==qn('w:p'):
                if Paragraph(ch,d).text.strip()==f"MK{tag}": continue
                if Paragraph(ch,d).text.strip()=="" and not ch.findall('.//'+qn('m:oMath')): continue
                els.append(copy.deepcopy(ch))
            elif ch.tag==qn('w:tbl'): els.append(copy.deepcopy(ch))
        out[key]=els
    return out

def merge(base, outp, kd):
    d=Document(base); phan=0; anchors={}
    for p in d.paragraphs:
        t=p.text.strip().upper()
        if t.startswith("PHẦN IV"): phan=4
        elif t.startswith("PHẦN III"): phan=3
        elif t.startswith("PHẦN II"): phan=2
        elif t.startswith("PHẦN I."): phan=1
        if phan==1 and p.text.strip().startswith("Câu 4") and 'A' not in anchors: anchors['A']=p._p
        if phan==2 and p.text.strip().startswith("Câu 2") and 'DS' not in anchors: anchors['DS']=p._p
        if phan==3 and p.text.strip().startswith("Câu 2") and 'TLN' not in anchors: anchors['TLN']=p._p
        if phan==4 and p.text.strip().startswith("Bài 4") and 'B' not in anchors: anchors['B']=p._p
    for key in ('A','DS','TLN','B'):
        anc=anchors.get(key)
        if anc is None: print(f"  !! thieu anchor {key} trong {base}"); continue
        for el in kd[key]: anc.addprevious(copy.deepcopy(el))
    d.save(outp)

if __name__=="__main__":
    for k in range(10):
        for gv,suf in ((False,'HS'),(True,'GV')):
            kd=khoi_dai(k,gv,f"{suf}{k}")
            merge(f"{HIN}/CKI_T9_DE{k+1:02d}_HINH__{suf}.docx", f"{OUT}/CKI_T9_DE{k+1:02d}_{suf}.docx", kd)
        print("  de",k+1)
    print("XONG ghep 10 de T9 v2.")
