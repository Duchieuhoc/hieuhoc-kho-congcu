# -*- coding: utf-8 -*-
"""Generator Dai so Toan 7 CKI v2 — dung gen_khung: ngan hang dang, do kho tang dan, 2 de cuoi nang cao."""
from gen_khung import dang, rise, hai_de_cuoi, opts4
from fractions import Fraction as F
import sympy as sp, random
L=sp.latex
def fr(fra):  # Fraction -> latex phan so/so nguyen
    if fra.denominator==1: return str(fra.numerator)
    s="-" if fra<0 else ""; a=abs(fra)
    return f"{s}\\dfrac{{{a.numerator}}}{{{a.denominator}}}"


# ================= TN: NHOM SO HUU TI =================
@dang("NB")
def c_am_duong(r):
    pos=r.random()<0.5
    cor=(F(r.choice([1,2,3,4]),r.choice([3,5,7,8,9])))*(1 if pos else -1)
    others=[F(0), (cor*-1), F(r.choice([2,3]),1)*(1 if not pos else -1)]
    o,k=opts4(f"${fr(cor)}$",[f"${fr(x)}$" for x in others],r)
    return {"q":f"Trong các số sau, số hữu tỉ **{'dương' if pos else 'âm'}** là","o":o,"k":k}
@dang("NB")
def c_sodoi(r):
    a=F(r.choice([2,3,5,7,8,12,15])*r.choice([1,-1]), r.choice([1,3,5,9,11]))
    o,k=opts4(f"${fr(-a)}$",[f"${fr(a)}$","$0$","$1$"],r)
    return {"q":f"Số đối của ${fr(a)}$ là","o":o,"k":k}
@dang("TH")
def c_stp_tuanhoan(r):
    # mau co uoc nguyen to khac 2,5 -> vo han tuan hoan
    th=r.choice([(5,6),(7,15),(5,11),(8,21),(5,24),(7,30)])
    hh=[(3,4),(2,5),(7,8),(9,20),(3,16),(1,25)]
    r.shuffle(hh)
    cor=f"$\\dfrac{{{th[0]}}}{{{th[1]}}}$"
    o,k=opts4(cor,[f"$\\dfrac{{{a}}}{{{b}}}$" for a,b in hh[:3]],r)
    return {"q":"Phân số nào sau đây viết được dưới dạng **số thập phân vô hạn tuần hoàn**?","o":o,"k":k}
@dang("TH")
def c_sosanh(r):
    a=F(r.choice([3,4,5,7]),r.choice([4,5,6,9])); b=F(r.choice([2,3,5]),r.choice([3,4,7]))
    a=-a; b=-b
    cor= f"${fr(a)}<{fr(b)}$" if a<b else f"${fr(b)}<{fr(a)}$"
    o,k=opts4(cor,[f"${fr(a)}>{fr(b)}$" if a<b else f"${fr(b)}>{fr(a)}$",f"${fr(a)}={fr(b)}$",f"${fr(a)}>0$"],r)
    return {"q":"Khẳng định nào sau đây **đúng**?","o":o,"k":k}
@dang("VD")
def c_luythua(r):
    a=r.choice([2,3,-2,-3]); n=r.choice([2,3]); val=a**n
    o,k=opts4(f"${val}$",[f"${a*n}$",f"${-val}$",f"${abs(val)+1}$"],r)
    return {"q":f"Giá trị của $({a})^{{{n}}}$ là","o":o,"k":k}

# ================= TN: NHOM SO THUC =================
@dang("NB")
def c_canbac2(r):
    n=r.choice([4,9,16,25,36,49,64,81,100,121,144,169,196,225]); rt=int(n**.5)
    o,k=opts4(f"${rt}$",[f"$-{rt}$",f"$\\pm {rt}$",f"${n//2}$"],r)
    return {"q":f"Căn bậc hai số học của ${n}$ là","o":o,"k":k}
@dang("NB")
def c_voti(r):
    n=r.choice([2,3,5,6,7,10,11,13,15,17]); cp=r.choice([4,9,16,25,49])
    cor=f"$\\sqrt{{{n}}}$"
    o,k=opts4(cor,[f"$\\sqrt{{{cp}}}$",f"${r.choice([2,3])},{r.choice([5,25,75])}$","$-\\dfrac{2}{3}$"],r)
    return {"q":"Số nào sau đây là **số vô tỉ**?","o":o,"k":k}
@dang("TH")
def c_gttd(r):
    a=F(r.choice([3,5,7,9,11,13]),r.choice([2,3,4,5]))*r.choice([1,-1])
    o,k=opts4(f"${fr(abs(a))}$",[f"${fr(-abs(a))}$","$0$","$2$"],r)
    return {"q":f"Giá trị tuyệt đối $\\left|{fr(a)}\\right|$ bằng","o":o,"k":k}
@dang("TH")
def c_lamtron(r):
    v=r.choice([3.14159,2.71828,1.41421,5.67345,8.235,6.496]); d=r.choice([1,2])
    cor=round(v,d)
    o,k=opts4(f"${cor}$".replace('.',','),[f"${round(v,d)+0.1:.{d}f}$".replace('.',','),f"${round(v,d)-0.1:.{d}f}$".replace('.',','),f"${int(v)}$"],r)
    return {"q":f"Làm tròn số ${v}$".replace('.',',')+f" đến chữ số thập phân thứ {'nhất' if d==1 else 'hai'} được","o":o,"k":k}
@dang("VD")
def c_sosanh_can(r):
    pairs=[("$3$","$\\sqrt{10}$","$\\sqrt{10}$"),("$\\sqrt{17}$","$4$","$\\sqrt{17}$"),("$2\\sqrt2$","$3$","$3$"),("$\\sqrt{26}$","$5$","$\\sqrt{26}$")]
    a,b,big=r.choice(pairs)
    o,k=opts4(big,[a if big==b else b,"Bằng nhau","Không so sánh được"],r)
    return {"q":f"Trong hai số {a} và {b}, số lớn hơn là","o":o,"k":k}

# ================= TN C12: THONG KE =================
@dang("NB")
def c_dinhtinh_luong(r):
    tinh=["Màu áo yêu thích","Giới tính","Nơi sinh","Môn thể thao ưa thích","Quốc tịch","Thể loại sách yêu thích"]
    luong=["Chiều cao (cm)","Điểm kiểm tra","Số anh chị em","Cân nặng (kg)","Số sản phẩm bán được","Nhiệt độ"]
    hoi_tinh=r.random()<0.5
    cor=r.choice(tinh if hoi_tinh else luong)
    ds=random.sample(luong if hoi_tinh else tinh,3)
    o,k=opts4(cor,ds,r)
    return {"q":f"Dữ liệu nào sau đây là **dữ liệu định {'tính' if hoi_tinh else 'lượng'}**?","o":o,"k":k}
@dang("TH")
def c_chon_bieudo(r):
    cor="Biểu đồ hình quạt tròn"; ds=["Biểu đồ cột","Biểu đồ đoạn thẳng","Biểu đồ tranh"]
    o,k=opts4(cor,ds,r)
    return {"q":"Để biểu diễn **tỉ lệ phần trăm** của từng loại so với tổng thể, nên dùng","o":o,"k":k}

@dang("VD")
def c_dem_am(r):
    nums=[F(r.choice([1,2,3,7]),r.choice([2,3,5]))*r.choice([1,-1]) for _ in range(4)]
    cnt=sum(1 for x in nums if x<0)
    o,k=opts4(f"${cnt}$",[f"${(cnt+1)%5}$",f"${(cnt+2)%5}$",f"${max(0,cnt-1)}$"],r)
    return {"q":"Trong các số "+"; ".join(f"${fr(x)}$" for x in nums)+", có bao nhiêu số hữu tỉ **âm**?","o":o,"k":k}
@dang("VD")
def c_thutu(r):
    a=F(r.choice([2,3]),3); b=F(1,r.choice([2,3])); v=a-b
    o,k=opts4(f"${fr(v)}$",[f"${fr(a+b)}$",f"${fr(-v)}$","$0$"],r)
    return {"q":f"Giá trị của ${fr(a)}-{fr(b)}$ là","o":o,"k":k}
@dang("VD")
def c_sosanh_thuc(r):
    cor="$\\sqrt{2}<\\sqrt{3}$"; ds=["$\\sqrt{2}>\\sqrt{3}$","$-\\sqrt{2}<-\\sqrt{3}$","$\\sqrt{2}=\\sqrt{3}$"]
    o,k=opts4(cor,ds,r)
    return {"q":"Khẳng định nào sau đây **đúng** về các căn bậc hai?","o":o,"k":k}
@dang("TH")
def c_nghichdao(r):
    a=r.choice([2,3,4,5,7]); b=r.choice([3,5,7,9])
    o,k=opts4(f"$\\dfrac{{{b}}}{{{a}}}$",[f"$\\dfrac{{{a}}}{{{b}}}$",f"$-\\dfrac{{{a}}}{{{b}}}$","$1$"],r)
    return {"q":f"Số nghịch đảo của $\\dfrac{{{a}}}{{{b}}}$ là","o":o,"k":k}
@dang("TH")
def c_canbac2_gt(r):
    n=r.choice([4,9,16,25,36,49,64,81,100]); rt=int(n**.5)
    o,k=opts4(f"${rt}$",[f"${rt+1}$",f"${rt-1}$",f"${n}$"],r)
    return {"q":f"Giá trị của $\\sqrt{{{n}}}$ là","o":o,"k":k}

C1=[c_am_duong,c_sodoi,c_sosanh,c_dem_am]
C2=[c_stp_tuanhoan,c_voti,c_canbac2]
C3=[c_nghichdao,c_sosanh,c_luythua,c_thutu]
C4=[c_canbac2,c_voti,c_canbac2_gt]
C5=[c_gttd,c_lamtron,c_sosanh_can]
C6=[c_canbac2_gt,c_gttd,c_sosanh_thuc]
C12=[c_dinhtinh_luong,c_chon_bieudo]

def _distinct(groups_salts, k, used):
    out=[]
    for group,salt in groups_salts:
        f=rise(group,k,salt)
        if f.__name__ in used:
            levels=sorted({g.lv for g in group}); idx=min(len(levels)-1,k*len(levels)//10)
            cand=[g for g in group if g.lv==levels[idx] and g.__name__ not in used]
            if cand: f=random.Random(salt*100+k+1).choice(cand)
        used.add(f.__name__); out.append(f)
    return out

# ================= TU LUAN =================
# Bai 1 (2,0d) 4 y
@dang("TH")
def b1a_sapxep(r):
    xs=sorted({F(r.choice([1,2,3,5,7])*r.choice([1,-1]),r.choice([2,3,4,5,6])) for _ in range(6)})[:4]
    r2=xs[:]; r.shuffle(r2)
    return {"q":"Sắp xếp theo thứ tự tăng dần: "+"; ".join(f"${fr(x)}$" for x in r2)+".","sol":"Kết quả: "+"; ".join(f"${fr(x)}$" for x in sorted(xs))+".","ans":"; ".join(fr(x) for x in sorted(xs))}
@dang("VD")
def b1a_tinh_buoc(r):
    a=F(r.choice([2,3,5]),r.choice([3,4,6])); b=F(r.choice([1,2,3]),r.choice([2,3,4])); c=F(r.choice([1,2]),r.choice([2,5]))
    v=a-b*c
    return {"q":f"Tính: ${fr(a)}-{fr(b)}\\cdot{fr(c)}$.","sol":f"$={fr(a)}-{fr(b*c)}={fr(v)}$.","ans":f"${fr(v)}$"}
@dang("TH")
def b1b_congtru(r):
    a=F(r.choice([2,3,5,7]),r.choice([3,4,6,9])); b=F(r.choice([1,2,3,5]),r.choice([2,4,6,8]))*r.choice([1,-1])
    v=a+b
    return {"q":f"Tính: ${fr(a)}+\\left({fr(b)}\\right)$.","sol":f"$={fr(v)}$.","ans":f"${fr(v)}$"}
@dang("VD")
def b1b_luythua(r):
    a=F(r.choice([2,3]),r.choice([3,5])); n=2; v=a**n
    return {"q":f"Tính: $\\left({fr(a)}\\right)^{{{n}}}$.","sol":f"$=\\dfrac{{{a.numerator**n}}}{{{a.denominator**n}}}={fr(v)}$.","ans":f"${fr(v)}$"}
@dang("TH")
def b1c_can_lamtron(r):
    n=r.choice([2,3,5,6,7,10,11,13,15,17]); dc=r.choice([0.005,0.05])
    import math; v=round(math.sqrt(n), 2 if dc==0.005 else 1)
    return {"q":f"Dùng máy tính cầm tay tính $\\sqrt{{{n}}}$ rồi làm tròn với độ chính xác ${dc}$".replace('.',',')+".","sol":f"$\\sqrt{{{n}}}\\approx {v}$".replace('.',',')+".","ans":f"${v}$".replace('.',',')}
@dang("VD")
def b1c_tim_x_gttd(r):
    m=r.choice([2,3,4,5,6])
    return {"q":f"Tìm $x$ biết $\\left|x\\right|={m}$.","sol":f"$x={m}$ hoặc $x=-{m}$.","ans":f"$x=\\pm{m}$"}
@dang("VD")
def b1d_hopli(r):
    a=F(r.choice([3,5,7]),r.choice([7,9,11])); p=r.choice([5,7]); q=p-1
    # a*(-p/den)+a*(-q/den) = a*(-(p+q)/den) ... dung phan phoi => = -a
    den=p+q
    return {"q":f"Tính một cách hợp lí: ${fr(a)}\\cdot\\left(-\\dfrac{{{p}}}{{{den}}}\\right)+{fr(a)}\\cdot\\left(-\\dfrac{{{q}}}{{{den}}}\\right)$.","sol":f"$={fr(a)}\\cdot\\left(-\\dfrac{{{p}}}{{{den}}}-\\dfrac{{{q}}}{{{den}}}\\right)={fr(a)}\\cdot(-1)={fr(-a)}$.","ans":f"${fr(-a)}$"}
@dang("VDC")
def b1d_bieuthuc_lt(r):
    # (-2)^3 * (1/2)^2 ... bieu thuc luy thua nhieu tang
    return {"q":"Tính: $\\left(-2\\right)^{3}\\cdot\\left(\\dfrac{1}{2}\\right)^{2}+\\left|-3\\right|$.","sol":"$=-8\\cdot\\dfrac{1}{4}+3=-2+3=1$.","ans":"$1$"}

@dang("VD")
def b1d_thutu(r):
    a=F(r.choice([2,3,5]),r.choice([3,4,6])); b=F(1,r.choice([3,4,6])); c=F(r.choice([3,5]),6)
    v=a-(b-c)
    return {"q":f"Tính: ${fr(a)}-\\left({fr(b)}-{fr(c)}\\right)$.","sol":f"$={fr(a)}-{fr(b)}+{fr(c)}={fr(v)}$.","ans":f"${fr(v)}$"}
B1a=[b1a_sapxep,b1a_tinh_buoc]
B1b=[b1b_congtru,b1b_luythua]
B1c=[b1c_can_lamtron,b1c_tim_x_gttd]
B1d_thuong=[b1d_hopli,b1d_thutu]; B1d_nangcao=[b1d_bieuthuc_lt]

# Bai 2 (1,5d) thong ke bieu do — da dang boi canh + loai
BOICANH=[
    ("Số học sinh đạt giải Toán của một trường","cột",[18,22,25,30,28],["2021","2022","2023","2024","2025"],"học sinh"),
    ("Nhiệt độ trung bình các ngày trong tuần (°C)","đoạn thẳng",[24,26,25,28,30,29,27],["T2","T3","T4","T5","T6","T7","CN"],"°C"),
    ("Số sản phẩm bán được của một cửa hàng theo tháng","cột",[120,150,130,180,200,170],["T1","T2","T3","T4","T5","T6"],"sản phẩm"),
    ("Số quyển sách đọc được của một lớp theo tháng","đoạn thẳng",[15,20,18,25,30],["T9","T10","T11","T12","T1"],"quyển"),
]
def _b2(r,muc):
    ten,loai,vals,cats,dv=r.choice(BOICANH)
    imin=vals.index(min(vals)); j=r.randint(1,len(vals)-1)
    pct=round((vals[j]-vals[j-1])/vals[j-1]*100,1)
    return {"ten":ten,"loai":loai,"vals":vals,"cats":cats,"dv":dv,
            "q_md":f"{ten} được biểu diễn trong biểu đồ dưới đây:\n\n@@CHART@@\n\n&nbsp;&nbsp;**a)** Giá trị nào nhỏ nhất? Mốc \"{cats[j]}\" là bao nhiêu {dv}?\n\n&nbsp;&nbsp;**b)** Mốc \"{cats[j]}\" tăng/giảm bao nhiêu phần trăm so với \"{cats[j-1]}\"?\n\n&nbsp;&nbsp;**c)** Nêu nhận xét xu hướng thay đổi.",
            "sol":f"a) Nhỏ nhất tại \"{cats[imin]}\" ({min(vals)} {dv}); mốc \"{cats[j]}\" là {vals[j]} {dv}. b) {'Tăng' if pct>=0 else 'Giảm'} ${abs(pct)}\\%$".replace('.',',')+f". c) (nhận xét xu hướng theo biểu đồ)."}

# Bai 5 (0,5d) thuc te
@dang("VD")
def b5_giamgia(r):
    gia=r.choice([200,250,320,360,450])*1000; pct=r.choice([10,12,15,20,25])
    tra=gia*(100-pct)//100
    return {"q":f"Một món hàng giá ${gia:,}".replace(',','\\,')+f"$ đồng được giảm ${pct}\\%$. Tính giá sau khi giảm.","ans":f"${tra:,}".replace(',','\\,')+"$ đồng"}
@dang("VD")
def b5_hoadon(r):
    gs=[r.choice([120,150,180])*1000 for _ in range(3)]; pct=r.choice([10,15,18])
    tong=sum(gs); tra=tong*(100-pct)//100
    return {"q":f"Mua 3 món giá "+"; ".join(f"${g:,}".replace(',','\\,')+"$" for g in gs)+f" đồng, được giảm ${pct}\\%$ trên tổng. Hỏi phải trả bao nhiêu?","ans":f"${tra:,}".replace(',','\\,')+"$ đồng"}
@dang("VDC")
def b5_giamkep(r):
    gia=r.choice([300,360,400,500])*1000; p1=r.choice([10,15,20]); p2=r.choice([5,10])
    g1=gia*(100-p1)//100; g2=g1*(100-p2)//100; tongpct=round((gia-g2)/gia*100,1)
    return {"q":f"Giá niêm yết ${gia:,}".replace(',','\\,')+f"$ đồng. Giảm ${p1}\\%$ rồi giảm thêm ${p2}\\%$ trên giá đã giảm. Tính giá cuối và tổng phần trăm đã giảm so với giá gốc.","ans":f"Giá cuối ${g2:,}".replace(',','\\,')+f"$ đồng; giảm tổng ${tongpct}\\%$".replace('.',',')}
@dang("VD")
def b5_tietkiem(r):
    ngay=r.choice([20,25,30]); moingay=r.choice([5,8,10])*1000; gia=r.choice([150,180,200,250])*1000
    tiet=ngay*moingay; du=tiet-gia
    return {"q":f"Mỗi ngày An tiết kiệm ${moingay:,}".replace(',','\\,')+f"$ đồng, sau ${ngay}$ ngày mua món giá ${gia:,}".replace(',','\\,')+f"$ đồng. Hỏi đủ không, thừa/thiếu bao nhiêu?","ans":("thừa " if du>=0 else "thiếu ")+f"${abs(du):,}".replace(',','\\,')+"$ đồng"}
B5_thuong=[b5_giamgia,b5_hoadon,b5_tietkiem]; B5_nangcao=[b5_giamkep]

# ================= LAP DE =================
def blocks(k, gv=False):
    r=random.Random(3000+k)
    used=set()
    fns=_distinct([(C1,11),(C2,12),(C3,13),(C4,14),(C5,15),(C6,16)], k, used)
    tn={f'c{i+1}':fns[i](r) for i in range(6)}
    tn['c12']=rise(C12,k,17)(r)
    b1a=rise(B1a,k,21)(r); b1b=rise(B1b,k,22)(r); b1c=rise(B1c,k,23)(r)
    b1d=hai_de_cuoi(B1d_thuong,B1d_nangcao,k,24)(r)
    b2=_b2(r,"TH")
    b5=hai_de_cuoi(B5_thuong,B5_nangcao,k,25)(r)
    return dict(gv=gv,**tn,b1a=b1a,b1b=b1b,b1c=b1c,b1d=b1d,b2=b2,b5=b5)
print("gen_t7_v2 import OK")
if __name__=="__main__":
    from gen_khung import ma_tran
    ma_tran({"C1":C1,"C2":C2,"C3":C3,"C4":C4,"C5":C5,"C6":C6,"C12":C12,
             "B1a":B1a,"B1b":B1b,"B1c":B1c,"B1d":(B1d_thuong,B1d_nangcao),"B5":(B5_thuong,B5_nangcao)})

def _tn(cau,blk,gv):
    o=blk["o"]; line=" \t".join(f"**{'ABCD'[i]}.** {o[i]}" for i in range(4))
    s=f"**Câu {cau}.** {blk['q']}\n\n{line}\n"
    if gv: s+=f"\n> **Đáp án: {blk['k']}.**\n"
    return s
def de_md(k, gv=False):
    b=blocks(k,gv); S=[f"# ĐỀ SỐ {k+1:02d}\n","## PHẦN I. TRẮC NGHIỆM KHÁCH QUAN *(12 câu × 0,25đ = 3,0đ)*\n"]
    for i in range(1,7): S.append(_tn(i,b[f"c{i}"],gv))
    S.append("**Câu 7 – 11.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append(_tn(12,b["c12"],gv))
    S.append("## PHẦN II. TỰ LUẬN *(7,0đ)*\n")
    S.append("**Bài 1 *(2,0đ)*.**\n")
    for lab,bb in [("a)",b["b1a"]),("b)",b["b1b"]),("c)",b["b1c"]),("d)",b["b1d"])]:
        S.append(f"&nbsp;&nbsp;**{lab}** {bb['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else "")+"\n")
    S.append(f"**Bài 2 *(1,5đ)*.** {b['b2']['q_md']}" + (f"\n\n*Lời giải:* {b['b2']['sol']}" if gv else "")+"\n")
    S.append("**Bài 3 – 4.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append(f"**Bài 5 *(0,5đ)*.** {b['b5']['q']}" + (f"\n\n*Đáp số:* {b['b5']['ans']}." if gv else "")+"\n")
    S.append("\n*(Câu 7–11, Bài 3–4 thuộc phần Hình học.)*\n")
    return "\n".join(S)
