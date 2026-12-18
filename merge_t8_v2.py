# -*- coding: utf-8 -*-
"""Ghep phan DAI (gen_t8_v2) vao file HINH v2 T8.
Phan I: [Dai C1-5 | Hinh C6-10 | Dai C11-12]; Phan II: [Dai Bai1,2,3 | Hinh Bai4 | Dai Bai5]."""
import gen_t8_v2 as G, re, copy, os, subprocess
from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
HIN="t8hinh_v2new"; OUT="out/t8full_v2"; os.makedirs(OUT, exist_ok=True)

def khoi_dai(k, gv, tag):
    b=G.blocks(k,gv)
    def tn(cau,blk):
        o=blk["o"]; line=" \t".join(f"**{'ABCD'[i]}.** {o[i]}" for i in range(4))
        s=f"**Câu {cau}.** {blk['q']}\n\n{line}"
        if gv: s+=f"\n\n**Đáp án: {blk['k']}.**"
        return s
    A="\n\n".join(f"MK{tag}\n\n"+tn(i,b[f'c{i}']) for i in range(1,6))
    C1112="\n\n".join(f"MK{tag}\n\n"+tn(c,b[f'c{c}']) for c in (11,12))
    bl=["**Bài 1 *(1,75đ)*.** Thu gọn các biểu thức sau:"]
    for lab,bb in [("a)",b['b1a']),("b)",b['b1b']),("c)",b['b1c'])]:
        bl.append(f"&nbsp;&nbsp;**{lab}** {bb['q']}"+(f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else ""))
    bl.append("**Bài 2 *(1,25đ)*.**")
    bl.append(f"&nbsp;&nbsp;**a)** {b['b2a']['q']}"+(f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2a']['sol']}" if gv else ""))
    bl.append(f"&nbsp;&nbsp;**b)** {b['b2b']['q']}"+(f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2b']['sol']}" if gv else ""))
    bl.append(f"**Bài 3 *(1,0đ)*.** {b['b3']['q_md']}"+(f"\n\n*Lời giải:* {b['b3']['sol']}" if gv else ""))
    B123="\n\n".join(f"MK{tag}\n\n"+x for x in bl)
    B5=f"MK{tag}\n\n**Bài 5 *(1,0đ)*.** {b['b5']['q']}"+(f"\n\n*Lời giải:* {b['b5']['sol']}" if gv else "")
    parts={"A":A,"C1112":C1112,"B123":B123,"B5":B5}; out={}
    for key,txt in parts.items():
        md=f"out/_k8_{tag}_{key}.md"; open(md,"w").write(txt)
        subprocess.run(["pandoc",md,"-o",f"out/_k8_{tag}_{key}.docx"],check=True)
        d=Document(f"out/_k8_{tag}_{key}.docx"); els=[]
        for ch in d.element.body.iterchildren():
            if ch.tag==qn('w:p'):
                if Paragraph(ch,d).text.strip()==f"MK{tag}": continue
                if Paragraph(ch,d).text.strip()=="" and not ch.findall('.//'+qn('m:oMath')): continue
                els.append(copy.deepcopy(ch))
            elif ch.tag==qn('w:tbl'): els.append(copy.deepcopy(ch))
        out[key]=els
    return out

def merge(base, outp, kd):
    d=Document(base); aC6=aP2=aB4=None
    for p in d.paragraphs:
        t=p.text.strip()
        if t.startswith("Câu 6") and aC6 is None: aC6=p._p
        if t.upper().startswith("PHẦN II") and aP2 is None: aP2=p._p
        if t.startswith("Bài 4") and aB4 is None: aB4=p._p
    for el in kd["A"]:     aC6.addprevious(copy.deepcopy(el))
    for el in kd["C1112"]: aP2.addprevious(copy.deepcopy(el))
    for el in kd["B123"]:  aB4.addprevious(copy.deepcopy(el))
    body=d.element.body; sect=body.find(qn('w:sectPr'))
    for el in kd["B5"]:
        ne=copy.deepcopy(el)
        if sect is not None: sect.addprevious(ne)
        else: body.append(ne)
    d.save(outp)

if __name__=="__main__":
    for k in range(10):
        for gv,suf in ((False,'HS'),(True,'GV')):
            merge(f"{HIN}/CKI_T8_DE{k+1:02d}_HINH__{suf}.docx", f"{OUT}/CKI_T8_DE{k+1:02d}_{suf}.docx", khoi_dai(k,gv,f"{suf}{k}"))
        print("  de",k+1)
    print("XONG ghep 10 de T8 v2.")
