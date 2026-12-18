# -*- coding: utf-8 -*-
"""Ghep phan SO (gen_t6_v2) vao file HINH v2 T6 (CV7991 4 phan). So so nho, Hinh so lon."""
import gen_t6_v2 as G, re, copy, os, subprocess
from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
HIN="t6hinh_v2new"; OUT="out/t6full_v2"; os.makedirs(OUT, exist_ok=True)

def khoi_so(k, gv, tag):
    b=G.blocks(k,gv)
    def tn(cau,blk):
        o=blk["o"]; line=" \t".join(f"**{'ABCD'[i]}.** {o[i]}" for i in range(4))
        s=f"**Câu {cau}.** {blk['q']}\n\n{line}"
        if gv: s+=f"\n\n**Đáp án: {blk['k']}.**"
        return s
    A="\n\n".join(f"MK{tag}\n\n"+tn(i,b[f'c{i}']) for i in range(1,9))
    dsl=["**Câu 1.** Xét tính đúng/sai của các khẳng định sau:"]
    for i,(t,v) in enumerate(b['ds']): dsl.append(f"&nbsp;&nbsp;**{'abcd'[i]})** {t}")
    if gv: dsl.append("*Đáp án:* "+", ".join(f"{'abcd'[i]}) {'Đ' if v else 'S'}" for i,(t,v) in enumerate(b['ds']))+".")
    DS1="\n\n".join(f"MK{tag}\n\n"+x for x in dsl)
    TLN="\n\n".join([f"MK{tag}\n\n**Câu 1.** {b['tln1']['q']}"+(f"\n\n**Đáp án: {b['tln1']['ans']}.**" if gv else ""),
                     f"MK{tag}\n\n**Câu 2.** {b['tln2']['q']}"+(f"\n\n**Đáp án: {b['tln2']['ans']}.**" if gv else "")])
    bl=[f"**Bài 1 *(0,75đ)*.** {b['b1']['q']}"+(f"\n\n*Lời giải:* {b['b1']['sol']}" if gv else ""),
        "**Bài 2 *(0,75đ)*.** Tính (hợp lí nếu có thể):"]
    for lab,bb in [("a)",b['b2a']),("b)",b['b2b']),("c)",b['b2c'])]:
        bl.append(f"&nbsp;&nbsp;**{lab} *(0,25đ)*** {bb['q']}"+(f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else ""))
    B12="\n\n".join(f"MK{tag}\n\n"+x for x in bl)
    parts={"A":A,"DS1":DS1,"TLN":TLN,"B12":B12}; out={}
    for key,txt in parts.items():
        md=f"out/_k6_{tag}_{key}.md"; open(md,"w").write(txt)
        subprocess.run(["pandoc",md,"-o",f"out/_k6_{tag}_{key}.docx"],check=True)
        d=Document(f"out/_k6_{tag}_{key}.docx"); els=[]
        for ch in d.element.body.iterchildren():
            if ch.tag==qn('w:p'):
                if Paragraph(ch,d).text.strip()==f"MK{tag}": continue
                if Paragraph(ch,d).text.strip()=="" and not ch.findall('.//'+qn('m:oMath')): continue
                els.append(copy.deepcopy(ch))
            elif ch.tag==qn('w:tbl'): els.append(copy.deepcopy(ch))
        out[key]=els
    return out

def merge(base, outp, ks):
    d=Document(base); phan=0; aC9=aDS=aTLN=aB3=None
    for p in d.paragraphs:
        t=p.text.strip(); U=t.upper()
        if U.startswith("PHẦN IV"): phan=4
        elif U.startswith("PHẦN III"): phan=3
        elif U.startswith("PHẦN II"): phan=2
        elif U.startswith("PHẦN I."): phan=1
        if phan==1 and t.startswith("Câu 9") and aC9 is None: aC9=p._p
        if phan==2 and t.startswith("Câu 2") and aDS is None: aDS=p._p
        if phan==3 and t.startswith("Câu 3") and aTLN is None: aTLN=p._p
        if phan==4 and t.startswith("Bài 3") and aB3 is None: aB3=p._p
    for el in ks["A"]:   aC9.addprevious(copy.deepcopy(el))
    for el in ks["DS1"]: aDS.addprevious(copy.deepcopy(el))
    for el in ks["TLN"]: aTLN.addprevious(copy.deepcopy(el))
    for el in ks["B12"]: aB3.addprevious(copy.deepcopy(el))
    d.save(outp)

if __name__=="__main__":
    for k in range(10):
        for gv,suf in ((False,'HS'),(True,'GV')):
            merge(f"{HIN}/CKI_T6_DE{k+1:02d}_HINH__{suf}.docx", f"{OUT}/CKI_T6_DE{k+1:02d}_{suf}.docx", khoi_so(k,gv,f"{suf}{k}"))
        print("  de",k+1)
    print("XONG ghep 10 de T6 v2.")
