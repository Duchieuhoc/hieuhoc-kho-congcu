# -*- coding: utf-8 -*-
"""render_t12.py — Render base đề THPT (12/4/6) từ gen_t12_v2.blocks().
Xuất docx THÔ (đủ marker) cho chuan_hoa_de.py chuẩn hoá. Đại số điền thật, Hình để chỗ.
Dùng: python3 render_t12.py  -> out_t12/CKI_T12_DE0X__{HS,GV}.docx (10 đề x 2 bản)
"""
import os
from docx import Document
import gen_t12_v2 as G

HINH_TN={5:"(câu Hình - Oxyz)",6:"(câu Hình)",7:"(câu Hình)",8:"(câu Hình)",9:"(câu Hình)",10:"(câu Hình)"}
def addp(doc,text="",bold=False):
    p=doc.add_paragraph(); 
    if text:
        r=p.add_run(text); r.bold=bold
    return p
def opt_para(doc,opts):
    p=doc.add_paragraph()
    for i,(lt,val) in enumerate(zip("ABCD",opts)):
        rb=p.add_run(f"{lt}."); rb.bold=True
        p.add_run(" "+val.rstrip(". ")+("     " if i<3 else ""))
    return p

def render_de(k,GV):
    b=G.blocks(k); doc=Document()
    addp(doc,f"ĐỀ SỐ {k+1:02d}",bold=True)
    # PHẦN I
    addp(doc,"PHẦN I. TRẮC NGHIỆM NHIỀU LỰA CHỌN",bold=True)
    order=[("c1",1),("c2",2),("c3",3),("c4",4),None,None,None,None,None,None,("c11",11),("c12",12)]
    for n in range(1,13):
        key=next((kk for kk,nn in [("c1",1),("c2",2),("c3",3),("c4",4),("c11",11),("c12",12)] if nn==n),None)
        if key:
            c=b[key]; addp(doc,f"Câu {n}. {c['de']}",bold=False); doc.paragraphs[-1].runs[0].bold=True
            # tách 'Câu N.' đậm
            opt_para(doc,c["opts"])
            if GV: addp(doc,f"Đáp án: {c['da']}.")
        else:
            addp(doc,f"Câu {n}. {HINH_TN.get(n,'(câu Hình)')} …")
            if GV: addp(doc,"Đáp án: (Hình).")
    # PHẦN II
    addp(doc,"PHẦN II. TRẮC NGHIỆM ĐÚNG/SAI",bold=True)
    for n in range(13,17):
        if n in (13,16):
            c=b["c13" if n==13 else "c16"]
            addp(doc,f"Câu {n}. {c['de']}")
            if c.get("bang"):
                t=c["bang"]; tbl=doc.add_table(rows=len(t["hang"])+1,cols=len(t["tieuDe"]))
                for j,h in enumerate(t["tieuDe"]): tbl.rows[0].cells[j].text=h
                for i,row in enumerate(t["hang"]):
                    for j,v in enumerate(row): tbl.rows[i+1].cells[j].text=str(v)
            for lt,(md,dung) in zip("abcd",c["menhde"]):
                addp(doc,f"{lt}) {md}")
            if GV: addp(doc,"Lời giải: "+c["lg"])
        else:
            addp(doc,f"Câu {n}. (câu Hình - Đúng/Sai Oxyz)")
            for lt in "abcd": addp(doc,f"{lt}) (ý Hình)")
            if GV: addp(doc,"Lời giải: (Hình).")
    # PHẦN III
    addp(doc,"PHẦN III. TRẢ LỜI NGẮN",bold=True)
    for n in range(17,23):
        if n in (18,19,20):
            c=b["c18" if n==18 else ("c19" if n==19 else "c20")]
            addp(doc,f"Câu {n}. {c['de']}")
            if c.get("bang"):
                t=c["bang"]; tbl=doc.add_table(rows=len(t["hang"])+1,cols=len(t["tieuDe"]))
                for j,h in enumerate(t["tieuDe"]): tbl.rows[0].cells[j].text=h
                for i,row in enumerate(t["hang"]):
                    for j,v in enumerate(row): tbl.rows[i+1].cells[j].text=str(v)
            if c.get("hoi"): addp(doc,c["hoi"])
            if GV: addp(doc,f"Đáp án: {c['dapso']}."); addp(doc,"Lời giải: "+c["lg"])
        else:
            addp(doc,f"Câu {n}. (câu Hình - Oxyz)")
            if GV: addp(doc,"Đáp án: (Hình)."); addp(doc,"Lời giải: (Hình).")
    addp(doc,"--- HẾT ---")
    return doc

if __name__=="__main__":
    os.makedirs("out_t12",exist_ok=True)
    for k in range(G.N):
        for GV in (False,True):
            doc=render_de(k,GV)
            fn=f"out_t12/CKI_T12_DE{k+1:02d}__{'GV' if GV else 'HS'}.docx"
            doc.save(fn)
    print("Render xong 10 đề x 2 bản -> out_t12/")
