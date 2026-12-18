# -*- coding: utf-8 -*-
"""Generator Dai so Toan 8 CKI v2 — gen_khung: ngan hang dang, do kho tang dan, 2 de cuoi nang cao.
Cong van 2026-2027: I TN 12 cau (Dai C1-5, C11-12), II Tu luan (Dai Bai 1,2,3,5)."""
from gen_khung import dang, rise, hai_de_cuoi, opts4
import sympy as sp, random
x,y=sp.symbols('x y'); L=sp.latex

# ===== TN C1: don thuc / da thuc =====
@dang("NB")
def c_donthuc(r):
    cor=r.choice([f"${a}x^2y$" for a in (3,5,-2,7)]+["$-5x^2y^2$","$8x^3y$"])
    ds=["$2x+1$","$x-y$","$\\dfrac{1}{x}$","$x^2-1$","$\\dfrac{2}{x}$"]
    o,k=opts4(cor,random.sample(ds,3),r)
    return {"q":"Biểu thức nào sau đây là **đơn thức**?","o":o,"k":k}
@dang("TH")
def c_bac(r):
    a=r.randint(2,4); b=r.randint(2,4); bac=a+b
    o,k=opts4(f"${bac}$",[f"${bac+1}$",f"${bac-1}$",f"${max(a,b)}$"],r)
    return {"q":f"Bậc của đa thức $x^{{{a}}}y^{{{b}}}-2xy+5$ là","o":o,"k":k}
@dang("NB")
def c_dongdang(r):
    base=r.choice(["x^2y","xy^2","x^2y^2"]); cor=f"$-3{base}$"
    o,k=opts4(cor,[f"$3x^3y$",f"$2xy$",f"$5x^2$"],r)
    return {"q":f"Đơn thức nào sau đây **đồng dạng** với $2{base}$?","o":o,"k":k}
# ===== TN C2: phep tinh =====
@dang("TH")
def c_chia(r):
    a=r.randint(4,10); b=r.randint(2,5); m=r.randint(4,9); n=r.randint(2,6); p=r.randint(2,5); q=r.randint(1,4)
    while a%b or m<=p or n<=q: a=r.randint(4,12); b=r.choice([2,3,4]); m=r.randint(4,9); n=r.randint(2,6); p=r.randint(2,4); q=r.randint(1,3)
    cor=f"${a//b} x^{{{m-p}}} y^{{{n-q}}}$"
    ds=[f"${a*b} x^{{{m-p}}} y^{{{n-q}}}$",f"${a//b} x^{{{m-p+1}}} y^{{{n-q}}}$",f"${a//b} x^{{{m-p}}} y^{{{n-q+1}}}$"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Kết quả của phép chia ${a}x^{{{m}}}y^{{{n}}}:{b}x^{{{p}}}y^{{{q}}}$ là","o":o,"k":k}
@dang("TH")
def c_nhan_dond(r):
    a=r.randint(2,5); b=r.randint(2,5); c=r.randint(1,4)
    e=sp.expand(a*x*(b*x-c))
    o,k=opts4(f"${L(e)}$",[f"${L(e+c)}$",f"${L(sp.expand(a*x*(b*x+c)))}$",f"${L(e+a)}$"],r)
    return {"q":f"Kết quả của phép nhân ${a}x({b}x-{c})$ là","o":o,"k":k}
# ===== TN C4: hang dang thuc =====
@dang("TH")
def c_hdt_bp(r):
    a=r.randint(2,6); sign=r.choice([1,-1]); e=sp.expand((x+sign*a)**2)
    o,k=opts4(f"${L(e)}$",[f"${L(e+1)}$",f"${L(e+2)}$",f"${L(e-1)}$"],r)
    return {"q":f"Với mọi số thực $x$, $\\left(x{'+' if sign>0 else '-'}{a}\\right)^2$ bằng","o":o,"k":k}
@dang("TH")
def c_hdt_hieu(r):
    a=r.choice([2,3,4,5,6,7]); e=sp.factor(x**2-a**2)
    o,k=opts4(f"${L(e)}$",[f"$x^2-{a}$",f"$-{L(e)}$",f"${L(e)}+1$"],r)
    return {"q":f"Phân tích đa thức $x^2-{a**2}$ thành nhân tử ta được","o":o,"k":k}
@dang("VD")
def c_hdt_lp(r):
    a=r.randint(1,3); e=sp.expand((x+a)**3)
    o,k=opts4(f"${L(e)}$",[f"${L(x**3+a**3)}$",f"${L(e-1)}$",f"${L(sp.expand((x-a)**3))}$"],r)
    return {"q":f"Khai triển $\\left(x+{a}\\right)^3$ bằng","o":o,"k":k}
# ===== TN C5: phan tich =====
@dang("TH")
def c_pt_chung(r):
    a=r.choice([3,4,5,6]); b=r.randint(2,5); e=sp.factor(a*x**2-a*b*x)
    o,k=opts4(f"${L(e)}$",[f"${L(sp.expand(e))}$",f"${a}x(x+{b})$",f"$x({a}x-{b})$"],r)
    return {"q":f"Phân tích đa thức ${a}x^2-{a*b}x$ thành nhân tử ta được","o":o,"k":k}
@dang("VD")
def c_pt_hdt(r):
    a=r.choice([2,3,4,5]); e=sp.factor(a**2*x**2-1)
    o,k=opts4(f"${L(e)}$",[f"${a**2}x^2+1$",f"$-\\left({L(e)}\\right)$",f"${L(e)}+1$"],r)
    return {"q":f"Phân tích đa thức ${a**2}x^2-1$ thành nhân tử ta được","o":o,"k":k}
# ===== TN C11-12 thong ke =====
@dang("NB")
def c_roirac_lientuc(r):
    hoi_rr=r.random()<0.5
    rr=["Số học sinh vắng mặt mỗi ngày","Số xe bán được mỗi ngày","Số bàn thắng mỗi trận","Số lỗi chính tả mỗi bài"]
    lt=["Chiều cao (cm) của học sinh","Cân nặng (kg) mỗi gói","Nhiệt độ (°C) mỗi giờ","Thời gian chạy (giây)"]
    cor=r.choice(rr if hoi_rr else lt); ds=random.sample(lt if hoi_rr else rr,3)
    o,k=opts4(cor,ds,r)
    return {"q":f"Dữ liệu nào sau đây là **số liệu {'rời rạc' if hoi_rr else 'liên tục'}**?","o":o,"k":k}
@dang("TH")
def c_chonbieudo(r):
    opt=r.choice([("tỉ lệ phần trăm của từng loại so với tổng thể","Biểu đồ hình quạt tròn"),
                  ("sự thay đổi của một đại lượng theo thời gian","Biểu đồ đoạn thẳng"),
                  ("so sánh hai tập dữ liệu cùng tiêu chí","Biểu đồ cột kép")])
    muc,cor=opt; ds=[c for c in ["Biểu đồ hình quạt tròn","Biểu đồ đoạn thẳng","Biểu đồ cột kép","Biểu đồ cột","Biểu đồ tranh"] if c!=cor]
    o,k=opts4(cor,random.sample(ds,3),r)
    return {"q":f"Loại biểu đồ nào thích hợp nhất để biểu diễn **{muc}**?","o":o,"k":k}

@dang("TH")
def c_nhan2da(r):
    a=r.randint(1,4); b=r.randint(1,5); e=sp.expand((x+a)*(x-b))
    o,k=opts4(f"${L(e)}$",[f"${L(e+1)}$",f"${L(sp.expand((x+a)*(x+b)))}$",f"${L(e-2)}$"],r)
    return {"q":f"Kết quả của phép nhân $(x+{a})(x-{b})$ là","o":o,"k":k}
C1=[c_donthuc,c_bac,c_dongdang]
C2=[c_chia,c_nhan_dond,c_nhan2da]
C3=[c_nhan_dond,c_chia,c_nhan2da]
C4=[c_hdt_bp,c_hdt_hieu,c_hdt_lp]
C5=[c_pt_chung,c_pt_hdt]
C11=[c_roirac_lientuc]
C12=[c_chonbieudo]

# ===== BAI 1 (1,75d) thu gon 3 y =====
@dang("TH")
def b1a_nhan(r):
    a=r.randint(2,6); b=r.randint(2,5); c=r.randint(1,4); e=sp.expand(a*x*(b*x-c))
    return {"q":f"${a}x({b}x-{c})$","sol":f"$={L(e)}$."}
@dang("TH")
def b1b_nhi(r):
    a=r.randint(1,5); b=r.randint(1,6); e=sp.expand((x+a)*(x-b))
    return {"q":f"$(x+{a})(x-{b})$","sol":f"$={L(e)}$."}
@dang("VD")
def b1c_hdt(r):
    a=r.randint(2,7); e=sp.expand((x-a)**2-(x+1)*(x-1))
    return {"q":f"$(x-{a})^2-(x+1)(x-1)$","sol":f"$=x^2-{2*a}x+{a**2}-(x^2-1)={L(e)}$."}
B1a=[b1a_nhan]; B1b=[b1b_nhi]; B1c=[b1c_hdt]

# ===== BAI 2 (1,25d) a phan tich, b tim x =====
@dang("TH")
def b2a_chung(r):
    a=r.choice([2,3,4,5,6]); b=r.randint(2,5); e=sp.factor(a*x**2-a*b*x)
    return {"q":f"Phân tích đa thức ${a}x^2-{a*b}x$ thành nhân tử.","sol":f"$={L(e)}$."}
@dang("VD")
def b2a_nhom(r):
    # x^2 + ax + bx + ab = (x+a)(x+b)
    a=r.randint(2,4); b=r.randint(2,5)
    e=sp.factor(x**2+(a+b)*x+a*b)
    return {"q":f"Phân tích đa thức $x^2+{a+b}x+{a*b}$ thành nhân tử.","sol":f"$=x^2+{a}x+{b}x+{a*b}=x(x+{a})+{b}(x+{a})={L(e)}$."}
@dang("TH")
def b2b_timx(r):
    k=r.randint(3,11); sols=sp.solve(x**2-k*x,x)
    return {"q":f"Tìm $x$, biết $x^2-{k}x=0$.","sol":f"$x(x-{k})=0\\Rightarrow x=0$ hoặc $x={k}$."}
@dang("VD")
def b2b_hdt(r):
    a=r.choice([2,3,4,5]); 
    return {"q":f"Tìm $x$, biết $x^2-{a**2}=0$.","sol":f"$(x-{a})(x+{a})=0\\Rightarrow x={a}$ hoặc $x=-{a}$."}
@dang("TH")
def b2a_hieu(r):
    a=r.choice([2,3,4,5,6]); e=sp.factor(x**2-a**2)
    return {"q":f"Phân tích đa thức $x^2-{a**2}$ thành nhân tử.","sol":f"$={L(e)}$."}
@dang("TH")
def b2b_tich(r):
    a=r.randint(1,5); b=r.randint(1,6)
    return {"q":f"Tìm $x$, biết $(x-{a})(x+{b})=0$.","sol":f"$x={a}$ hoặc $x=-{b}$."}
B2a_thuong=[b2a_chung,b2a_hieu]; B2a_nangcao=[b2a_nhom]
B2b_thuong=[b2b_timx,b2b_tich]; B2b_nangcao=[b2b_hdt]

# ===== BAI 3 (1,0d) thong ke bieu do =====
BOICANH=[
    ("Kết quả khảo sát môn thể thao yêu thích của lớp 8A","cột",[12,8,10,6],["Bóng đá","Cầu lông","Bơi","Cờ vua"],"học sinh"),
    ("Xếp loại học lực lớp 8B","cột",[10,18,9,3],["Tốt","Khá","Đạt","Chưa đạt"],"học sinh"),
    ("Doanh thu một cửa hàng theo tháng (triệu đồng)","đoạn thẳng",[20,25,22,30,28],["T8","T9","T10","T11","T12"],"triệu"),
    ("Số sách đọc được của lớp 8C theo tháng","đoạn thẳng",[15,20,18,25],["T9","T10","T11","T12"],"quyển"),
]
def _b3(r):
    ten,loai,vals,cats,dv=r.choice(BOICANH); tong=sum(vals); j=r.randrange(len(vals)); pct=round(vals[j]/tong*100,1)
    return {"ten":ten,"loai":loai,"vals":vals,"cats":cats,"dv":dv,
            "q_md":f"{ten} được cho trong biểu đồ dưới đây:\n\n@@CHART@@\n\n&nbsp;&nbsp;**a)** Tổng {dv} (lượt) là bao nhiêu?\n\n&nbsp;&nbsp;**b)** Loại \"{cats[j]}\" chiếm bao nhiêu phần trăm?",
            "sol":f"a) Tổng $={tong}$ {dv}. b) \"{cats[j]}\": ${vals[j]}:{tong}\\approx {pct}\\%$".replace('.',',')+"."}

# ===== BAI 5 (1,0d) van dung =====
@dang("VD")
def b5_dientich(r):
    a=r.randint(2,7); b=r.randint(1,6); xv=r.randint(1,4); e=sp.expand((x+a)*(x+b)); val=e.subs(x,xv)
    return {"q":f"Một mảnh vườn hình chữ nhật có chiều dài $(x+{a})$ m và chiều rộng $(x+{b})$ m. Viết biểu thức tính diện tích (thu gọn) và tính diện tích khi $x={xv}$ m.","sol":f"$S=(x+{a})(x+{b})={L(e)}$; khi $x={xv}$: $S={val}$ m².","ans":f"$S={L(e)}$; ${val}$ m² khi $x={xv}$"}
@dang("VDC")
def b5_gtnn(r):
    a=r.randint(2,5); c=a**2+r.randint(1,4); k=c-a**2
    return {"q":f"Tìm giá trị nhỏ nhất của biểu thức $A=x^2-{2*a}x+{c}$.","sol":f"$A=(x-{a})^2+{k}\\ge {k}$; dấu bằng khi $x={a}$. Vậy $\\min A={k}$ tại $x={a}$.","ans":f"$\\min A={k}$ (tại $x={a}$)"}
@dang("VDC")
def b5_khongphuthuoc(r):
    a=r.randint(2,6)
    return {"q":f"Chứng minh giá trị của biểu thức $B=(x+{a})(x-{a})-x^2+{a**2+3}$ không phụ thuộc vào $x$.","sol":f"$B=x^2-{a**2}-x^2+{a**2+3}=3$ (hằng số). Vậy $B$ không phụ thuộc $x$.","ans":"$B=3$"}
@dang("VD")
def b5_chuvi(r):
    a=r.randint(2,6); b=r.randint(1,5); xv=r.randint(1,4); P=sp.expand(2*((x+a)+(x+b))); val=P.subs(x,xv)
    return {"q":f"Một hình chữ nhật có chiều dài $(x+{a})$ cm và chiều rộng $(x+{b})$ cm. Viết biểu thức tính chu vi (thu gọn) và tính chu vi khi $x={xv}$ cm.","sol":f"$P=2[(x+{a})+(x+{b})]={L(P)}$; khi $x={xv}$: $P={val}$ cm.","ans":f"$P={L(P)}$; ${val}$ cm"}
B5_thuong=[b5_dientich,b5_chuvi]; B5_nangcao=[b5_gtnn,b5_khongphuthuoc]

def _distinct(groups_salts,k,used):
    out=[]
    for group,salt in groups_salts:
        f=rise(group,k,salt)
        if f.__name__ in used:
            levels=sorted({g.lv for g in group}); idx=min(len(levels)-1,k*len(levels)//10)
            cand=[g for g in group if g.lv==levels[idx] and g.__name__ not in used]
            if cand: f=random.Random(salt*100+k+1).choice(cand)
        used.add(f.__name__); out.append(f)
    return out

def blocks(k, gv=False):
    r=random.Random(8000+k); used=set()
    fns=_distinct([(C1,11),(C2,12),(C3,13),(C4,14),(C5,15)],k,used)
    tn={f'c{i+1}':fns[i](r) for i in range(5)}
    tn['c11']=rise(C11,k,16)(r); tn['c12']=rise(C12,k,17)(r)
    b1a=rise(B1a,k,21)(r); b1b=rise(B1b,k,22)(r); b1c=rise(B1c,k,23)(r)
    b2a=hai_de_cuoi(B2a_thuong,B2a_nangcao,k,24)(r); b2b=hai_de_cuoi(B2b_thuong,B2b_nangcao,k,25)(r)
    b3=_b3(r); b5=hai_de_cuoi(B5_thuong,B5_nangcao,k,26)(r)
    return dict(gv=gv,**tn,b1a=b1a,b1b=b1b,b1c=b1c,b2a=b2a,b2b=b2b,b3=b3,b5=b5)
print("gen_t8_v2 import OK")
if __name__=="__main__":
    from gen_khung import ma_tran
    ma_tran({"C1":C1,"C2":C2,"C3":C3,"C4":C4,"C5":C5,
             "B2a":(B2a_thuong,B2a_nangcao),"B2b":(B2b_thuong,B2b_nangcao),"B5":(B5_thuong,B5_nangcao)})
    bad=[]
    for k in range(10):
        b=blocks(k); qs=[b[f'c{i}']['q'] for i in range(1,6)]
        dup=[q for q in set(qs) if qs.count(q)>1]
        if dup: bad.append((k+1,len(dup)))
    print("Đề có câu TN C1-5 trùng:", bad if bad else "KHÔNG")

def _tn(cau,blk,gv):
    o=blk["o"]; line=" \t".join(f"**{'ABCD'[i]}.** {o[i]}" for i in range(4))
    s=f"**Câu {cau}.** {blk['q']}\n\n{line}"
    if gv: s+=f"\n\n> **Đáp án: {blk['k']}.**"
    return s+"\n"
def de_md(k, gv=False):
    b=blocks(k,gv); S=[f"# ĐỀ SỐ {k+1:02d}\n","## PHẦN I. TRẮC NGHIỆM KHÁCH QUAN *(12 câu × 0,25đ = 3,0đ)*\n"]
    for i in range(1,6): S.append(_tn(i,b[f'c{i}'],gv))
    S.append("**Câu 6 – 10.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append(_tn(11,b['c11'],gv)); S.append(_tn(12,b['c12'],gv))
    S.append("## PHẦN II. TỰ LUẬN *(7,0đ)*\n")
    S.append("**Bài 1 *(1,75đ)*.** Thu gọn các biểu thức sau:\n")
    for lab,bb in [("a)",b['b1a']),("b)",b['b1b']),("c)",b['b1c'])]:
        S.append(f"&nbsp;&nbsp;**{lab}** {bb['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else "")+"\n")
    S.append("**Bài 2 *(1,25đ)*.**\n")
    S.append(f"&nbsp;&nbsp;**a)** {b['b2a']['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2a']['sol']}" if gv else "")+"\n")
    S.append(f"&nbsp;&nbsp;**b)** {b['b2b']['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2b']['sol']}" if gv else "")+"\n")
    S.append(f"**Bài 3 *(1,0đ)*.** {b['b3']['q_md']}" + (f"\n\n*Lời giải:* {b['b3']['sol']}" if gv else "")+"\n")
    S.append("**Bài 4.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append(f"**Bài 5 *(1,0đ)*.** {b['b5']['q']}" + (f"\n\n*Lời giải:* {b['b5']['sol']}" if gv else "")+"\n")
    S.append("\n*(Câu 6–10, Bài 4 thuộc phần Hình học.)*\n")
    return "\n".join(S)
