# -*- coding: utf-8 -*-
"""Ghep phan DAI (gen_t7_v2) vao file HINH v2 T7 theo vi tri xen.
Phan I: [Dai C1-6 | Hinh C7-11 | Dai C12]; Phan II: [Dai Bai1,2 | Hinh Bai3,4 | Dai Bai5]."""
import gen_t7_v2 as G, re, copy, os, subprocess
from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
HIN="t7hinh_v2new"; OUT="out/t7full_v2"; os.makedirs(OUT, exist_ok=True)

def khoi_dai(k, gv, tag):
    b=G.blocks(k,gv)
    def tn(cau,blk):
        o=blk["o"]; line=" \t".join(f"**{'ABCD'[i]}.** {o[i]}" for i in range(4))
        s=f"**Câu {cau}.** {blk['q']}\n\n{line}"
        if gv: s+=f"\n\n**Đáp án: {blk['k']}.**"
        return s
    # A = C1-6
    A="\n\n".join(f"MK{tag}\n\n"+tn(i,b[f'c{i}']) for i in range(1,7))
    # C12
    C12=f"MK{tag}\n\n"+tn(12,b['c12'])
    # B12 = Bai 1 (a-d) + Bai 2
    bl=["**Bài 1 *(2,0đ)*.**"]
    for lab,bb in [("a)",b["b1a"]),("b)",b["b1b"]),("c)",b["b1c"]),("d)",b["b1d"])]:
        bl.append(f"&nbsp;&nbsp;**{lab}** {bb['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else ""))
    bl.append(f"**Bài 2 *(1,5đ)*.** {b['b2']['q_md']}" + (f"\n\n*Lời giải:* {b['b2']['sol']}" if gv else ""))
    B12="\n\n".join(f"MK{tag}\n\n"+x for x in bl)
    # B5
    B5=f"MK{tag}\n\n**Bài 5 *(0,5đ)*.** {b['b5']['q']}" + (f"\n\n*Đáp số:* {b['b5']['ans']}." if gv else "")
    parts={"A":A,"C12":C12,"B12":B12,"B5":B5}; out={}
    for key,txt in parts.items():
        md=f"out/_k7_{tag}_{key}.md"; open(md,"w").write(txt)
        subprocess.run(["pandoc",md,"-o",f"out/_k7_{tag}_{key}.docx"],check=True)
        d=Document(f"out/_k7_{tag}_{key}.docx"); els=[]
        for ch in d.element.body.iterchildren():
            if ch.tag==qn('w:p'):
                if Paragraph(ch,d).text.strip()==f"MK{tag}": continue
                if Paragraph(ch,d).text.strip()=="" and not ch.findall('.//'+qn('m:oMath')): continue
                els.append(copy.deepcopy(ch))
            elif ch.tag==qn('w:tbl'): els.append(copy.deepcopy(ch))
        out[key]=els
    return out

def merge(base, outp, kd):
    d=Document(base); aC7=aP2=aB3=None
    for p in d.paragraphs:
        t=p.text.strip()
        if t.startswith("Câu 7") and aC7 is None: aC7=p._p
        if t.upper().startswith("PHẦN II") and aP2 is None: aP2=p._p
        if t.startswith("Bài 3") and aB3 is None: aB3=p._p
    for el in kd["A"]:  aC7.addprevious(copy.deepcopy(el))   # C1-6 truoc Cau 7
    for el in kd["C12"]: aP2.addprevious(copy.deepcopy(el))  # C12 cuoi phan I
    for el in kd["B12"]: aB3.addprevious(copy.deepcopy(el))  # Bai1,2 truoc Bai 3
    body=d.element.body; sect=body.find(qn('w:sectPr'))
    for el in kd["B5"]:
        ne=copy.deepcopy(el)
        if sect is not None: sect.addprevious(ne)
        else: body.append(ne)
    d.save(outp)

if __name__=="__main__":
    for k in range(10):
        for gv,suf in ((False,'HS'),(True,'GV')):
            merge(f"{HIN}/CKI_T7_DE{k+1:02d}_HINH__{suf}.docx", f"{OUT}/CKI_T7_DE{k+1:02d}_{suf}.docx", khoi_dai(k,gv,f"{suf}{k}"))
        print("  de",k+1)
    print("XONG ghep 10 de T7 v2.")
