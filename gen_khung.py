# -*- coding: utf-8 -*-
"""
gen_khung.py — KHUNG CHUNG RA ĐỀ HH2627 (mọi lớp/môn import dùng chung).
Thực thi QUY_TAC_RADE_HH2627: ngân hàng dạng gắn mức · độ khó tăng dần 01→10 ·
xoay vòng chống na ná · 2 đề cuối nâng cao · QC cấu trúc + ma trận dạng.

Mỗi lớp CHỈ cần:
  1) Viết các hàm sinh dạng, gắn mức bằng @dang("NB"/"TH"/"VD"/"VDC").
  2) Gom thành nhóm cho mỗi vị trí câu.
  3) Trong blocks(k): gọi rise(nhóm,k,salt) hoặc hai_de_cuoi(thuong,nangcao,k,salt).
  4) Gọi ma_tran(spec) để QC phân bố + độ khó; qc_cautruc(...) để QC đủ khối.
Khung lo toàn bộ cơ chế — lớp không viết lại.
"""
import random
_MUC={'NB':1,'TH':2,'VD':3,'VDC':4}

def dang(muc):
    """Decorator gắn mức cho hàm sinh dạng. muc ∈ {NB,TH,VD,VDC}."""
    if muc not in _MUC: raise ValueError(f"muc phải thuộc {list(_MUC)}")
    def deco(fn): fn.lv=_MUC[muc]; fn.muc=muc; return fn
    return deco

def rise(group, k, salt, n=10):
    """Bốc 1 dạng cho đề k (0..n-1): MỨC KHÔNG GIẢM theo k; trong cùng mức xoay vòng."""
    levels=sorted({f.lv for f in group})
    idx=min(len(levels)-1, k*len(levels)//n)
    cand=[f for f in group if f.lv==levels[idx]]
    return random.Random(salt*100+k).choice(cand)

def hai_de_cuoi(thuong, nangcao, k, salt, n=10):
    """Đề 01..(n-2): rise(thuong). Hai đề cuối (k>=n-2): bốc từ pool nâng cao."""
    if k>=n-2 and nangcao:
        return random.Random(salt*1000+k).choice(nangcao)
    return rise(thuong, k, salt, n)

def opts4(correct, distractors, r):
    """Trả (danh_sách_4_phương_án_đã_trộn, 'A'/'B'/'C'/'D' của đáp án đúng)."""
    o=[correct]+list(distractors)[:3]; r.shuffle(o)
    return o, "ABCD"[o.index(correct)]

def _nm(fn): return getattr(fn,'nhan',None) or fn.__name__

def ma_tran(spec, n=10, show=True):
    """
    spec: dict  tên_vị_trí -> group  (list hàm có .lv/.muc; hàm gắn @dang).
          Group cho '2 đề cuối' truyền tuple (thuong, nangcao).
    In bảng ma trận dạng 10 đề + tổng mức mỗi đề; trả (ok, canh_bao).
    ok=False nếu có đề giảm mức hoặc một dạng lặp quá 4/10 ở một vị trí.
    """
    import collections
    rows=[]; tot=[0]*n; canh_bao=[]
    salts={name:(i+1)*7 for i,name in enumerate(spec)}
    per_pos={}
    for name,grp in spec.items():
        pick=[]
        for k in range(n):
            if isinstance(grp,tuple):
                f=hai_de_cuoi(grp[0],grp[1],k,salts[name],n)
            else:
                f=rise(grp,k,salts[name],n)
            pick.append(f); tot[k]+=f.lv
        per_pos[name]=pick
        # kiem lap qua 4/n
        c=collections.Counter(_nm(f) for f in pick)
        for dn,ct in c.items():
            if ct>max(4, n//2): canh_bao.append(f"[{name}] dạng '{dn}' lặp {ct}/{n} (>{max(4,n//2)})")
    # kiem muc khong giam
    for k in range(1,n):
        if tot[k]<tot[k-1]: canh_bao.append(f"Đề {k+1:02d} tổng mức {tot[k]} < đề {k:02d} {tot[k-1]} (GIẢM)")
    if show:
        print("Đề | " + " | ".join(spec.keys()) + " | TổngMức")
        print("---|" + "|".join("---" for _ in spec) + "|---")
        for k in range(n):
            cells=" | ".join(_nm(per_pos[name][k]) for name in spec)
            flag="" if (k==0 or tot[k]>=tot[k-1]) else "  ⚠GIẢM"
            print(f"{k+1:02d} | {cells} | {tot[k]}{flag}")
        print("Phân bố mức (tổng):", tot[0], "→", tot[-1])
        if canh_bao:
            print("CẢNH BÁO:"); [print("  -",w) for w in canh_bao]
        else:
            print("QC ma trận: ĐẠT (mức không giảm, không dạng nào lặp quá ngưỡng).")
    return (not canh_bao), canh_bao

def qc_cautruc(blocks_fn, n, can_co):
    """Kiểm mỗi đề đủ các khối tên trong can_co và đáp án không rỗng. Trả (ok, lỗi)."""
    loi=[]
    for k in range(n):
        b=blocks_fn(k)
        for key in can_co:
            if key not in b or not b[key]:
                loi.append((k+1,key,'thiếu/rỗng'))
    return (not loi), loi

if __name__=="__main__":
    # ===== DEMO minh hoạ: 1 vị trí TN + 1 vị trí Bài 3 (thường + nâng cao) =====
    import sympy as sp
    @dang("NB")
    def tn_canbac2(r): n=r.choice([4,9,16,25]); return {"q":f"Căn bậc hai số học của {n}","k":"A"}
    tn_canbac2.nhan="căn b2"
    @dang("NB")
    def tn_pt2an(r): return {"q":"nghiệm PT 2 ẩn","k":"B"}
    tn_pt2an.nhan="PT 2ẩn"
    @dang("TH")
    def tn_dkxd(r): return {"q":"ĐKXĐ căn","k":"C"}
    tn_dkxd.nhan="ĐKXĐ"
    @dang("VD")
    def tn_sosanh(r): return {"q":"so sánh căn","k":"D"}
    tn_sosanh.nhan="so sánh căn"
    @dang("VD")
    def b3_ve(r): return {"q":"vé tham quan"}
    b3_ve.nhan="vé"
    @dang("VD")
    def b3_hcn(r): return {"q":"kích thước HCN"}
    b3_hcn.nhan="HCN"
    @dang("VDC")
    def b3_cano(r): return {"q":"ca nô xuôi/ngược dòng (ngoài CT)"}
    b3_cano.nhan="ca nô (NC)"

    TN=[tn_canbac2,tn_pt2an,tn_dkxd,tn_sosanh]
    B3_thuong=[b3_ve,b3_hcn]; B3_nangcao=[b3_cano]
    print("=== DEMO ma trận (TN xoay mức, Bài 3 có 2 đề cuối nâng cao) ===")
    ok,_=ma_tran({"TN-C1":TN, "Bài 3": (B3_thuong,B3_nangcao)})
    print("\nKết quả QC ma trận:", "ĐẠT" if ok else "CÓ CẢNH BÁO")
