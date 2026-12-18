# -*- coding: utf-8 -*-
"""merge_t12_v2.py — Ghép base Đại (render_t12) + base Hình (OB Hình nộp) -> đề đầy đủ.
Thay các câu placeholder Hình (5-10,14,15,17,21,22) bằng nội dung từ base Hình theo SỐ CÂU.
Base Hình: t12hinh_v2/CKI_T12_DE0X_HINH__{HS,GV}.docx  (mỗi câu đánh 'Câu N.').
Chưa có base Hình -> giữ placeholder (đề Đại-only để soi nội dung Đại).
Dùng: python3 merge_t12_v2.py
"""
import os, re
from docx import Document
import render_t12, gen_t12_v2 as G
HINH_CAU=[5,6,7,8,9,10,14,15,17,21,22]
def doc_cau_map(path):
    """Trả {sốcâu: [paragraph-xml]} từ base Hình (gom các p từ 'Câu N.' tới 'Câu N+1'/PHẦN)."""
    d=Document(path); ps=d.paragraphs; out={}; cur=None; buf=[]
    for p in ps:
        m=re.match(r'^\s*Câu\s+(\d+)\.',p.text.strip())
        if m:
            if cur is not None: out[cur]=buf
            cur=int(m.group(1)); buf=[p._p]
        elif p.text.strip().startswith("PHẦN"):
            if cur is not None: out[cur]=buf; cur=None; buf=[]
        elif cur is not None: buf.append(p._p)
    if cur is not None: out[cur]=buf
    return out,d
def merge_one(k,GV,hinh_dir):
    base=render_t12.render_de(k,GV)  # base Đại (có placeholder Hình)
    hpath=os.path.join(hinh_dir,f"CKI_T12_DE{k+1:02d}_HINH__{'GV' if GV else 'HS'}.docx")
    if not os.path.exists(hpath): return base, False
    hmap,_=doc_cau_map(hpath)
    # map placeholder 'Câu N.' trong base -> thay bằng p của Hình
    bps=base.paragraphs
    for i,p in enumerate(list(bps)):
        m=re.match(r'^\s*Câu\s+(\d+)\.\s*\(câu Hình',p.text.strip())
        if m:
            n=int(m.group(1))
            if n in hmap:
                anchor=p._p
                for hp in hmap[n]:
                    anchor.addprevious(hp)
                    anchor=hp
                p._p.getparent().remove(p._p)
    return base, True
if __name__=="__main__":
    hinh_dir="t12hinh_v2"; os.makedirs("out_t12full",exist_ok=True); n_merge=0
    for k in range(G.N):
        for GV in (False,True):
            doc,merged=merge_one(k,GV,hinh_dir)
            doc.save(f"out_t12full/CKI_T12_DE{k+1:02d}__{'GV' if GV else 'HS'}.docx")
            n_merge+= (1 if merged else 0)
    print(f"Ghép xong -> out_t12full/ ({'có base Hình, đã ghép '+str(n_merge)+' file' if n_merge else 'chưa có base Hình -> đề Đại-only'})")
