# -*- coding: utf-8 -*-
"""Generator So hoc Toan 6 CKI v2 — gen_khung: ngan hang dang, do kho tang dan, 2 de cuoi nang cao.
Khung CV7991: I TN 12 cau (So C1-8), II Dung/Sai (So Cau1), III Tra loi ngan (So C1-2), IV Tu luan (So Bai1-2)."""
from gen_khung import dang, rise, hai_de_cuoi, opts4
import random, math
def lcm(a,b): return a*b//math.gcd(a,b)

# ===== C1 Tap hop =====
@dang("NB")
def c_sophantu(r):
    lo=r.randint(0,4); hi=r.randint(6,12); n=hi-lo+1
    o,k=opts4(f"${n}$",[f"${n+1}$",f"${n-1}$",f"${hi}$"],r)
    return {"q":f"Cho tập hợp $A=\\{{x\\in\\mathbb N \\mid {lo}\\le x\\le {hi}\\}}$. Số phần tử của $A$ là","o":o,"k":k}
@dang("NB")
def c_thuoc(r):
    A=sorted(random.sample(range(1,20),4)); x=r.choice(A); y=r.choice([n for n in range(1,20) if n not in A])
    o,k=opts4(f"${x}$",[f"${y}$",f"${y+20}$",f"${y+1 if y+1 not in A else y+2}$"],r)
    return {"q":f"Cho $A=\\{{{', '.join(map(str,A))}\\}}$. Phần tử nào sau đây **thuộc** $A$?","o":o,"k":k}
@dang("TH")
def c_viettap(r):
    lo=r.randint(1,3); hi=lo+r.randint(2,4)
    cor="$\\{"+"; ".join(str(i) for i in range(lo,hi+1))+"\\}$"
    o,k=opts4(cor,["$\\{"+"; ".join(str(i) for i in range(lo,hi))+"\\}$","$\\{"+"; ".join(str(i) for i in range(lo+1,hi+1))+"\\}$","$\\{"+"; ".join(str(i) for i in range(lo,hi+2))+"\\}$"],r)
    return {"q":f"Viết tập hợp $A=\\{{x\\in\\mathbb N \\mid {lo-1}<x\\le {hi}\\}}$ bằng cách liệt kê là","o":o,"k":k}
# ===== C2 Luy thua =====
@dang("NB")
def c_luythua_gt(r):
    a=r.choice([2,3,5,10]); n=r.choice([2,3]); v=a**n
    o,k=opts4(f"${v}$",[f"${a*n}$",f"${v-1}$",f"${a+n}$"],r)
    return {"q":f"Giá trị của lũy thừa ${a}^{{{n}}}$ là","o":o,"k":k}
@dang("TH")
def c_luythua_viet(r):
    a=r.choice([2,3,5,7]); n=r.choice([3,4])
    o,k=opts4(f"${a}^{{{n}}}$",[f"${a}\\cdot {n}$",f"${a}^{{{n-1}}}$",f"${n}^{{{a}}}$"],r)
    return {"q":f"Tích ${'·'.join([str(a)]*n)}$ viết gọn dưới dạng lũy thừa là","o":o,"k":k}
@dang("VD")
def c_luythua_sosanh(r):
    pairs=[("2^4","3^2","2^4"),("2^5","5^2","5^2"),("3^3","4^2","3^3"),("2^6","4^3","=")]
    a,b,big=r.choice(pairs)
    cor=(f"${a}>{b}$" if big==a else (f"${a}<{b}$" if big==b else f"${a}={b}$"))
    ds=[f"${a}={b}$",f"${a}<{b}$" if big!=b else f"${a}>{b}$","Không so sánh được"]
    o,k=opts4(cor,ds,r)
    return {"q":f"So sánh ${a}$ và ${b}$, khẳng định nào **đúng**?","o":o,"k":k}
# ===== C3 Thu tu phep tinh =====
@dang("TH")
def c_thutu(r):
    a=r.choice([2,3,4,5]); b=r.choice([2,3]); c=r.choice([3,4,5,6]); v=a**b+... if False else a**2 - b*c
    v=a**2-b*c
    o,k=opts4(f"${v}$",[f"${a**2-b-c}$",f"${(a-b)*c}$",f"${v+2}$"],r)
    return {"q":f"Kết quả của phép tính ${a}^2-{b}\\cdot {c}$ là","o":o,"k":k}
@dang("VD")
def c_thutu_ngoac(r):
    a=r.choice([50,60,100]); b=r.choice([2,3]); c=r.choice([3,4,5]); v=a-b**2*c
    o,k=opts4(f"${v}$",[f"${a-b*2*c}$",f"${a-(b*c)**1}$",f"${v+5}$"],r)
    return {"q":f"Kết quả của phép tính ${a}-{b}^2\\cdot {c}$ là","o":o,"k":k}
# ===== C4 Chia het & nguyen to =====
@dang("TH")
def c_chiahet(r):
    d=r.choice([2,3,5,9]); 
    good=r.choice([n for n in range(102,300) if n%d==0]); bads=random.sample([n for n in range(102,300) if n%d!=0],3)
    o,k=opts4(f"${good}$",[f"${x}$" for x in bads],r)
    return {"q":f"Trong các số sau, số nào **chia hết cho ${d}$**?","o":o,"k":k}
@dang("TH")
def c_nguyento(r):
    hoi_nt=r.random()<0.5
    nt=[11,13,17,19,23,29,31,37,41,43]; hs=[15,21,25,27,33,35,39,49,51,77]
    cor=r.choice(nt if hoi_nt else hs); ds=random.sample(hs if hoi_nt else nt,3)
    o,k=opts4(f"${cor}$",[f"${x}$" for x in ds],r)
    return {"q":f"Trong các số sau, số nào là **số {'nguyên tố' if hoi_nt else 'hợp số'}**?","o":o,"k":k}
# ===== C5 UCLN / BCNN =====
@dang("TH")
def c_ucln(r):
    a=r.choice([12,16,18,20,24,36]); b=r.choice([8,12,15,24,30,48]); g=math.gcd(a,b)
    o,k=opts4(f"${g}$",[f"${lcm(a,b)}$",f"${a}$",f"${g*2}$"],r)
    return {"q":f"$ƯCLN({a},{b})$ bằng","o":o,"k":k}
@dang("TH")
def c_bcnn(r):
    a=r.choice([4,6,8,9,10,12]); b=r.choice([6,8,10,15,18]); l=lcm(a,b)
    o,k=opts4(f"${l}$",[f"${math.gcd(a,b)}$",f"${a*b}$",f"${l//2}$"],r)
    return {"q":f"$BCNN({a},{b})$ bằng","o":o,"k":k}
# ===== C6 So nguyen nhan biet =====
@dang("NB")
def c_sodoi(r):
    a=r.choice([7,9,12,15,-8,-12]); o,k=opts4(f"${-a}$",[f"${a}$","$0$",f"${abs(a)+1}$"],r)
    return {"q":f"Số đối của số ${a}$ là","o":o,"k":k}
@dang("NB")
def c_liensau(r):
    a=r.choice([-7,-5,-1,0,-3]); kind=r.choice(["sau","trước"]); cor=a+1 if kind=="sau" else a-1
    o,k=opts4(f"${cor}$",[f"${a}$",f"${a-1 if kind=='sau' else a+1}$",f"${-a}$"],r)
    return {"q":f"Số liền {kind} của số ${a}$ là","o":o,"k":k}
@dang("TH")
def c_sosanh_ng(r):
    nums=random.sample([-15,-10,-7,-5,-3,-2,0,2],4); kind=r.choice(["nhỏ nhất","lớn nhất"])
    cor=min(nums) if kind=="nhỏ nhất" else max(nums)
    o,k=opts4(f"${cor}$",[f"${x}$" for x in nums if x!=cor][:3],r)
    return {"q":f"Số {kind} trong các số ${'; '.join(map(str,nums))}$ là","o":o,"k":k}
# ===== C7 Dau ngoac =====
@dang("TH")
def c_boNgoac(r):
    forms=[("-(a-b+c)","-a+b-c"),("-(-a+b-c)","a-b+c"),("-(a+b-c)","-a-b+c"),("a-(b-c)","a-b+c"),("a-(b+c)","a-b-c"),("-(a+b+c)","-a-b-c")]
    q,ans=r.choice(forms)
    wrongs=["a-b+c","-a-b-c","a+b-c","-a+b-c","a-b-c","-a-b+c"]; ds=[w for w in wrongs if w!=ans][:3]
    o,k=opts4(f"${ans}$",[f"${w}$" for w in ds],r)
    return {"q":f"Bỏ dấu ngoặc: ${q}$ bằng","o":o,"k":k}
# ===== C8 Thuc te so nguyen =====
@dang("VD")
def c_tt_lailo(r):
    a=r.choice([12,15,20]); b=r.choice([5,7,8]); c=r.choice([3,9,15]); v=a-b+c
    kq=("Lãi" if v>=0 else "Lỗ")+f" ${abs(v)}$ triệu"
    o,k=opts4(kq,[("Lãi" if v<0 else "Lỗ")+f" ${abs(v)}$ triệu",f"Lãi ${a+b+c}$ triệu",f"Lỗ ${a}$ triệu"],r)
    return {"q":f"Một cửa hàng lãi ${a}$ triệu, lỗ ${b}$ triệu, rồi lãi ${c}$ triệu. Kết quả là","o":o,"k":k}
@dang("VD")
def c_tt_nhietdo(r):
    a=-r.choice([3,5,8]); b=r.choice([6,8,10]); v=a+b
    o,k=opts4(f"${v}^\\circ C$",[f"${a-b}^\\circ C$",f"${-v}^\\circ C$",f"${b}^\\circ C$"],r)
    return {"q":f"Nhiệt độ đang là ${a}^\\circ C$, tăng thêm ${b}^\\circ C$. Nhiệt độ sau đó là","o":o,"k":k}
@dang("VD")
def c_tt_dosau(r):
    a=-r.choice([80,100,120]); b=r.choice([30,40,50]); xuong=r.random()<0.5; v=a-b if xuong else a+b
    o,k=opts4(f"${v}$ m",[f"${-v}$ m",f"${a}$ m",f"${abs(v)}$ m"],r)
    return {"q":f"Một tàu ngầm ở độ cao ${a}$ m (so với mực nước biển) rồi {'lặn xuống' if xuong else 'lên'} ${b}$ m. Độ cao mới là","o":o,"k":k}

@dang("TH")
def c_uoccua(r):
    n=r.choice([24,36,48,60]); u=r.choice([d for d in range(2,n) if n%d==0]); nus=[d for d in range(2,n) if n%d!=0]
    o,k=opts4(f"${u}$",[f"${x}$" for x in random.sample(nus,3)],r)
    return {"q":f"Số nào sau đây là **ước** của ${n}$?","o":o,"k":k}
C1=[c_sophantu,c_thuoc,c_viettap]
C2=[c_luythua_gt,c_luythua_viet,c_luythua_sosanh]
C3=[c_thutu,c_thutu_ngoac]
C4=[c_chiahet,c_nguyento]
C5=[c_ucln,c_bcnn,c_uoccua]
C6=[c_sodoi,c_liensau,c_sosanh_ng]
C7=[c_boNgoac]
C8=[c_tt_lailo,c_tt_nhietdo,c_tt_dosau]

# ===== DUNG/SAI Cau 1 (pool) =====
def ds_pool(r):
    P=[]
    x=r.randint(10,25); a=r.randint(5,15); P.append((f"Nếu $x+{a}={x+a}$ thì $x={x}$.",True))
    y=r.randint(20,40); b=r.randint(5,15); P.append((f"Nếu $x-{b}={y-b}$ thì $x={y-1}$.",False))
    d=r.choice([2,3,5,9]); n=r.choice([n for n in range(100,200) if n%d==0]); P.append((f"Số ${n}$ chia hết cho ${d}$.",True))
    P.append((f"Số ${r.choice([11,13,17,19,23])}$ là số nguyên tố.",True))
    P.append((f"Số ${r.choice([15,21,25,27])}$ là số nguyên tố.",False))
    aa=r.choice([12,18,24]); bb=r.choice([8,16,30]); P.append((f"$ƯCLN({aa},{bb})={math.gcd(aa,bb)}$.",True))
    P.append((f"$2^3={r.choice([6,8])}$.", True if False else r.choice([True]) ))
    # fix luy thua menh de
    P[-1]=(f"$2^3=8$.",True); P.append((f"$3^2=6$.",False))
    r.shuffle(P); return P[:4]

# ===== TRA LOI NGAN C1-2 =====
@dang("TH")
def tln_bieuthuc(r):
    a=r.choice([2,3,4]); b=r.choice([3,4,5]); c=r.choice([10,12,15]); v=a**2*b-c if False else a**2+b*c
    return {"q":f"Tính giá trị của biểu thức ${a}^2+{b}\\cdot {c}$.","ans":str(a**2+b*c)}
@dang("VD")
def tln_ucbc(r):
    if r.random()<0.5:
        a=r.choice([36,48,60]); b=r.choice([24,45,72]); return {"q":f"Tìm $ƯCLN({a},{b})$.","ans":str(math.gcd(a,b))}
    a=r.choice([10,12,15]); b=r.choice([15,18,20]); return {"q":f"Tìm $BCNN({a},{b})$.","ans":str(lcm(a,b))}
@dang("VD")
def tln_dieukien(r):
    d=r.choice([6,9]); hi=r.choice([90,99]); x=max(n for n in range(10,hi+1) if n%d==0)
    return {"q":f"Số tự nhiên $x$ lớn nhất có hai chữ số chia hết cho ${d}$.","ans":str(x)}
@dang("VD")
def tln_chiahet_nn(r):
    a=r.choice([4,6]); b=r.choice([9,10,15]); return {"q":f"Số tự nhiên nhỏ nhất khác $0$ chia hết cho cả ${a}$ và ${b}$.","ans":str(lcm(a,b))}
TLN1=[tln_bieuthuc]
TLN2_thuong=[tln_ucbc,tln_chiahet_nn]; TLN2_nangcao=[tln_dieukien]

# ===== BAI 1 (0,75d) UCLN/BCNN thuc te =====
@dang("VD")
def b1_chia(r):
    a=r.choice([24,30,36,40,45]); b=r.choice([36,48,60,63]); g=math.gcd(a,b)
    return {"q":f"Có ${a}$ bạn nam và ${b}$ bạn nữ, chia thành các nhóm có số nam và số nữ bằng nhau. Hỏi chia được nhiều nhất bao nhiêu nhóm? Mỗi nhóm mấy nam, mấy nữ?","sol":f"Số nhóm nhiều nhất $=ƯCLN({a},{b})={g}$; mỗi nhóm ${a//g}$ nam, ${b//g}$ nữ.","ans":f"${g}$ nhóm ({a//g} nam, {b//g} nữ)"}
@dang("VD")
def b1_lap(r):
    a=r.choice([8,10,12,15]); b=r.choice([12,15,18,20]); l=lcm(a,b)
    return {"q":f"Đèn A nhấp nháy sau mỗi ${a}$ giây, đèn B sau mỗi ${b}$ giây. Lúc đầu cùng sáng. Hỏi sau ít nhất bao nhiêu giây hai đèn lại cùng sáng?","sol":f"Thời gian $=BCNN({a},{b})={l}$ giây.","ans":f"${l}$ giây"}
@dang("VDC")
def b1_codu(r):
    d1,d2,d3=3,4,5; r0=2
    # x chia 3,4,5 deu du 2, x nho nhat >0 -> BCNN(3,4,5)+2=62
    L=lcm(lcm(d1,d2),d3); x=L+r0
    return {"q":f"Tìm số tự nhiên nhỏ nhất (khác {r0}) khi chia cho $3$, cho $4$, cho $5$ đều dư ${r0}$.","sol":f"$x-{r0}$ chia hết cho $3,4,5$ nên $x-{r0}=BCNN(3,4,5)={L}$, suy ra $x={x}$.","ans":f"$x={x}$"}
@dang("VD")
def b1_qua(r):
    a=r.choice([30,40,45,42]); b=r.choice([48,60,63,56]); g=math.gcd(a,b)
    return {"q":f"Có ${a}$ chiếc bút và ${b}$ quyển vở chia đều vào các phần quà sao cho số bút và số vở ở mỗi phần bằng nhau. Hỏi chia được nhiều nhất bao nhiêu phần quà? Mỗi phần mấy bút, mấy vở?","sol":f"Số phần $=ƯCLN({a},{b})={g}$; mỗi phần ${a//g}$ bút, ${b//g}$ vở.","ans":f"${g}$ phần ({a//g} bút, {b//g} vở)"}
@dang("VD")
def b1_xebuyt(r):
    a=r.choice([10,12,15]); b=r.choice([15,18,20]); l=lcm(a,b)
    return {"q":f"Xe buýt tuyến A cứ ${a}$ phút một chuyến, tuyến B cứ ${b}$ phút một chuyến. Lúc $6$ giờ hai xe cùng xuất bến. Hỏi sau ít nhất bao nhiêu phút hai xe lại cùng xuất bến?","sol":f"Thời gian $=BCNN({a},{b})={l}$ phút.","ans":f"${l}$ phút"}
B1_thuong=[b1_chia,b1_lap,b1_qua,b1_xebuyt]; B1_nangcao=[b1_codu]

# ===== BAI 2 (0,75d) a,b,c =====
@dang("TH")
def b2a(r):
    a=r.choice([32,40,25,-18]); b=r.choice([10,15,20]); c=r.choice([32,40,18,12])
    v=a-(-b)+(-c) if r.random()<0.5 else a+(-b)+c
    # chon 1 dang on dinh: a - (-b) + (-a)
    v=a+b-c
    return {"q":f"${a}+{b}-{c}$","sol":f"$={v}$.","ans":str(v)}
@dang("TH")
def b2b(r):
    a=r.choice([24,33,45,17]); b=100-a; m=r.choice([3,4,5,6])
    v=-(a+b)*m if False else a*(-m)+b*(-m)
    return {"q":f"${a}\\cdot(-{m})+{b}\\cdot(-{m})$","sol":f"$=(-{m})\\cdot({a}+{b})=(-{m})\\cdot{a+b}={-(a+b)*m}$.","ans":str(-(a+b)*m)}
@dang("VD")
def b2c(r):
    a=r.choice([4,5,6]); b=r.choice([2,3]); c=r.choice([40,48,80,90]); d=r.choice([5,6,8])
    v=(-a)*b - (-c)//d if c%d==0 else (-a)*b
    v=(-a)*b+c//d
    return {"q":f"$(-{a})\\cdot {b}+{c}:{d}$","sol":f"$={-a*b}+{c//d}={v}$.","ans":str(v)}
B2a=[b2a]; B2b=[b2b]; B2c=[b2c]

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

def blocks(k, gv=False):
    r=random.Random(6000+k); used=set()
    fns=_distinct([(C1,11),(C2,12),(C3,13),(C4,14),(C5,15),(C6,16),(C7,17),(C8,18)],k,used)
    tn={f'c{i+1}':fns[i](r) for i in range(8)}
    ds=ds_pool(r)
    tln1=rise(TLN1,k,21)(r); tln2=hai_de_cuoi(TLN2_thuong,TLN2_nangcao,k,22)(r)
    b1=hai_de_cuoi(B1_thuong,B1_nangcao,k,31)(r)
    b2a_=rise(B2a,k,32)(r); b2b_=rise(B2b,k,33)(r); b2c_=rise(B2c,k,34)(r)
    return dict(gv=gv,**tn,ds=ds,tln1=tln1,tln2=tln2,b1=b1,b2a=b2a_,b2b=b2b_,b2c=b2c_)
print("gen_t6_v2 import OK")
if __name__=="__main__":
    from gen_khung import ma_tran
    ma_tran({"C1":C1,"C2":C2,"C3":C3,"C4":C4,"C5":C5,"C6":C6,"C8":C8,
             "TLN2":(TLN2_thuong,TLN2_nangcao),"B1":(B1_thuong,B1_nangcao)})
    # kiem trung TN trong de
    bad=[]
    for k in range(10):
        b=blocks(k); qs=[b[f'c{i}']['q'] for i in range(1,9)]
        dup=[q for q in set(qs) if qs.count(q)>1]
        if dup: bad.append((k+1,len(dup)))
    print("Đề có câu TN trùng:", bad if bad else "KHÔNG")

def _tn(cau,blk,gv):
    o=blk["o"]; line=" \t".join(f"**{'ABCD'[i]}.** {o[i]}" for i in range(4))
    s=f"**Câu {cau}.** {blk['q']}\n\n{line}"
    if gv: s+=f"\n\n> **Đáp án: {blk['k']}.**"
    return s+"\n"
def de_md(k, gv=False):
    b=blocks(k,gv); S=[f"# ĐỀ SỐ {k+1:02d}\n","## PHẦN I. TRẮC NGHIỆM NHIỀU LỰA CHỌN *(12 câu × 0,25đ = 3,0đ)*\n"]
    for i in range(1,9): S.append(_tn(i,b[f'c{i}'],gv))
    S.append("**Câu 9 – 12.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append("## PHẦN II. TRẮC NGHIỆM ĐÚNG / SAI *(2 câu × 4 ý = 2,0đ)*\n")
    S.append("**Câu 1.** Xét tính đúng/sai của các khẳng định sau:\n")
    for i,(t,v) in enumerate(b['ds']):
        S.append(f"&nbsp;&nbsp;**{'abcd'[i]})** {t}" + (f"  → **{'Đ' if v else 'S'}**" if gv else "")+"\n")
    if gv:
        dap=", ".join(f"{'abcd'[i]}) {'Đ' if v else 'S'}" for i,(t,v) in enumerate(b['ds']))
        S.append(f"> **Đáp án: {dap}.**\n")
    S.append("**Câu 2.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append("## PHẦN III. TRẮC NGHIỆM TRẢ LỜI NGẮN *(4 câu × 0,5đ = 2,0đ)*\n")
    S.append(f"**Câu 1.** {b['tln1']['q']}" + (f"\n\n> **Đáp án: {b['tln1']['ans']}.**" if gv else "")+"\n")
    S.append(f"**Câu 2.** {b['tln2']['q']}" + (f"\n\n> **Đáp án: {b['tln2']['ans']}.**" if gv else "")+"\n")
    S.append("**Câu 3 – 4.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append("## PHẦN IV. TỰ LUẬN *(phần Số học: Bài 1 – 2)*\n")
    S.append(f"**Bài 1 *(0,75đ)*.** {b['b1']['q']}" + (f"\n\n*Lời giải:* {b['b1']['sol']}" if gv else "")+"\n")
    S.append("**Bài 2 *(0,75đ)*.** Tính (hợp lí nếu có thể):\n")
    for lab,bb in [("a)",b['b2a']),("b)",b['b2b']),("c)",b['b2c'])]:
        S.append(f"&nbsp;&nbsp;**{lab} *(0,25đ)*** {bb['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else "")+"\n")
    S.append("**Bài 3.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append("\n*(Câu 9–12, Đ/S Câu 2, TLN Câu 3–4, Bài 3 thuộc phần Hình học.)*\n")
    return "\n".join(S)
