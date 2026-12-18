# -*- coding: utf-8 -*-
"""Generator Dai so Toan 9 CKI v2 — NGAN HANG DANG, phan tang NB/TH/VD/VDC, do kho tang dan."""
import sympy as sp, random
x,y=sp.symbols('x y'); L=sp.latex
def fr(a,b): return sp.Rational(a,b)
def sg(n): return f"+{n}" if n>=0 else f"{n}"

# ============ TIEN ICH ============
def opts4(correct, distractors, r):
    o=[correct]+distractors[:3]; r.shuffle(o)
    return o, "ABCD"[o.index(correct)]

# ============ NHOM PT/HE (TN cot 1) ============
def tn_pt2an(r,muc):
    a=r.choice([2,3,4,5]); b=r.choice([-5,-4,-3,-2,2,3])
    xs=r.randint(-2,3); ys=r.randint(-3,3); c=a*xs+b*ys   # chon nghiem truoc, suy c
    cor=f"$({xs};{ys})$"
    ds=[f"$({xs+1};{ys})$",f"$({xs};{ys+1})$",f"$({-xs};{ys-1})$"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Cặp số nào sau đây là nghiệm của phương trình ${a}x{sg(b)}y={c}$?","o":o,"k":k,"muc":"NB"}
def tn_nhandang_he(r,muc):
    cor="$\\left\\{\\begin{matrix} x+y=3 \\\\ 2x-y=1 \\end{matrix}\\right.$"
    ds=["$\\left\\{\\begin{matrix} x^2+y=3 \\\\ x-y=1 \\end{matrix}\\right.$","$\\left\\{\\begin{matrix} \\dfrac{1}{x}+y=2 \\\\ x-y=1 \\end{matrix}\\right.$","$\\left\\{\\begin{matrix} xy=3 \\\\ x-y=1 \\end{matrix}\\right.$"]
    o,k=opts4(cor,ds,r)
    return {"q":"Hệ nào sau đây là hệ hai phương trình bậc nhất hai ẩn?","o":o,"k":k,"muc":"NB"}
def tn_nghiem_he(r,muc):
    xs=r.randint(1,4); ys=r.randint(1,4)
    a,b=1,1; c=xs+ys; d,e=2,-1; f=2*xs-ys
    cor=f"$({xs};{ys})$"; ds=[f"$({ys};{xs})$",f"$({xs+1};{ys-1})$",f"$({xs-1};{ys+1})$"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Nghiệm của hệ phương trình $\\left\\{{\\begin{{matrix}} x+y={c} \\\\ 2x-y={f} \\end{{matrix}}\\right.$ là","o":o,"k":k,"muc":"TH"}

# ============ NHOM BDT/BPT (TN cot 2) ============
def tn_bpt_nghiem(r,muc):
    a=r.choice([2,3,4,5]); b=r.choice([-10,-9,-8,-6,6,8,9,10]); 
    # ax + b > 0  -> x > -b/a  (chon a chia het b)
    while sp.Rational(-b,a).q!=1: b=r.choice([-12,-10,-9,-8,-6,6,8,9,10,12])
    thr=sp.Rational(-b,a); op=r.choice([">","<","\\ge","\\le"])
    rel={">":">","<":"<","\\ge":"\\ge","\\le":"\\le"}[op]
    cor=f"$x {rel} {int(thr)}$"
    ds=[f"$x {('<' if '>' in rel else '>')} {int(thr)}$",f"$x {rel} {int(-thr)}$",f"$x {rel} {int(thr)+1}$"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Nghiệm của bất phương trình ${a}x{sg(b)}>0$ là" if op==">" else f"Nghiệm của bất phương trình ${a}x{sg(b)}{op} 0$ là","o":o,"k":k,"muc":"TH"}
def tn_nhandang_bpt(r,muc):
    cor="$3x-7\\le 0$"
    ds=["$0x+2>0$","$x^{2}+1>0$","$\\dfrac{2}{x}>1$"]
    o,k=opts4(cor,ds,r)
    return {"q":"Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn?","o":o,"k":k,"muc":"NB"}
def tn_tinhchat_bdt(r,muc):
    m=r.choice([2,3,5]); 
    cor=f"$a{sg(-m)}>b{sg(-m)}$"
    ds=[f"${m}a<{m}b$",f"$-{m}a>-{m}b$",f"$a>b{sg(m)}$"]
    o,k=opts4(cor,ds,r)
    return {"q":"Cho hai số thực $a>b$. Khẳng định nào sau đây đúng?","o":o,"k":k,"muc":"TH"}

# ============ NHOM CAN (TN cot 3) ============
def tn_canbac3(r,muc):
    n=r.choice([2,3,4,5]); s=r.choice([1,-1]); v=s*n**3
    cor=f"${s*n}$"; ds=[f"${n}$",f"${-s*n}$",f"${s*n*n}$"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Căn bậc ba của ${v}$ là","o":o,"k":k,"muc":"NB"}
def tn_caccan(r,muc):
    n=r.choice([4,9,16,25,36,49]); rt=int(n**.5)
    cor=f"${rt}$ và ${-rt}$"; ds=[f"${rt}$",f"${-rt}$",f"${n*n}$"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Các căn bậc hai của ${n}$ là","o":o,"k":k,"muc":"NB"}
def tn_dkxd(r,muc):
    a=r.choice([2,3,4,5]); b=r.choice([6,8,9,10,12]); 
    # sqrt(ax - b) xac dinh khi x >= b/a
    while sp.Rational(b,a).q!=1: b=r.choice([6,8,9,10,12,15])
    thr=sp.Rational(b,a)
    cor=f"$x\\ge {int(thr)}$"; ds=[f"$x> {int(thr)}$",f"$x\\le {int(thr)}$",f"$x\\ge -{int(thr)}$"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Biểu thức $\\sqrt{{{a}x-{b}}}$ xác định khi","o":o,"k":k,"muc":"TH"}
def tn_sosanh_can(r,muc):
    # so sanh m*sqrt(p) va sqrt(q): dua ve trong can
    pairs=[("$3\\sqrt2$","$2\\sqrt3$","$3\\sqrt2$"),("$2\\sqrt5$","$3\\sqrt2$","$2\\sqrt5$"),("$4\\sqrt3$","$3\\sqrt5$","$4\\sqrt3$")]
    a,b,big=r.choice(pairs)
    cor=big; ds=[a if big==b else b, "Bằng nhau","Không so sánh được"]
    o,k=opts4(cor,ds,r)
    return {"q":f"Trong hai số {a} và {b}, số lớn hơn là","o":o,"k":k,"muc":"VD"}

GRP1=[tn_pt2an,tn_nhandang_he,tn_nghiem_he]          # PT/he
GRP2=[tn_bpt_nghiem,tn_nhandang_bpt,tn_tinhchat_bdt]  # BDT/BPT
GRP3=[tn_canbac3,tn_caccan,tn_dkxd,tn_sosanh_can]     # can

# ============ DUNG/SAI C1 (pool menh de) ============
def ds_pool(r):
    P=[]
    # BDT
    m=r.choice([2,3,5]); P.append((f"Với $a>b$ thì $a{sg(-m)}>b{sg(-m)}$.",True))
    m2=r.choice([3,4,5]); P.append((f"Với $a>b$ thì $-{m2}a>-{m2}b$.",False))
    # can |.|
    s=r.choice([2,3,5]);t=r.choice([2,3,6,7,10])
    val=f"\\sqrt{t}-{s}"
    if t< s*s: P.append((f"$\\sqrt{{({s}-\\sqrt{t})^2}}={s}-\\sqrt{t}$.",True)); P.append((f"$\\sqrt{{(\\sqrt{t}-{s})^2}}=\\sqrt{t}-{s}$.",False))
    else: P.append((f"$\\sqrt{{(\\sqrt{t}-{s})^2}}=\\sqrt{t}-{s}$.",True))
    # khai phuong
    a=r.choice([4,9,16,25]);b=r.choice([4,9,16]); P.append((f"$\\sqrt{{{a}\\cdot {b}}}=\\sqrt{a}\\cdot\\sqrt{b}$.",True))
    n=r.choice([36,49,64,81,100]); P.append((f"$\\sqrt{{{n}}}={int(n**.5)}$.",True))
    n2=r.choice([36,49,64,81]); P.append((f"$\\sqrt{{{n2}}}=\\pm{int(n2**.5)}$.",False))
    nn=r.choice([5,6,7,8]); P.append((f"$\\sqrt{{(-{nn})^2}}=-{nn}$.",False))
    # can bac 3
    c=r.choice([2,3,4]); P.append((f"$\\sqrt[3]{{-{c**3}}}=-{c}$.",True))
    c2=r.choice([2,3]); P.append((f"$\\sqrt[3]{{{c2**3}}}=\\pm{c2}$.",False))
    r.shuffle(P); 
    # chon 4 y, tron dung/sai
    sel=P[:4]
    return sel

# ============ TLN C1 (pool) ============
def tln_pool(r,muc):
    t=r.random()
    if muc in ("NB","TH"):
        a=r.choice([36,49,64,81,100,121,144,169,225]); b=r.choice([1,8,27,64,125]); s=r.choice([1,-1])
        val=int(a**.5)+s*round(b**(1/3))
        return {"q":f"Tính giá trị của biểu thức $\\sqrt{{{a}}}{'+' if s>0 else '-'}\\sqrt[3]{{{b}}}$.","ans":str(val)}
    else:
        # so nghiem nguyen cua BPT trong doan / rut gon can
        p=r.choice([8,18,32,50,72]); q=r.choice([2])
        A=sp.sqrt(p)-sp.sqrt(2*q) if False else sp.sqrt(p)-sp.sqrt(8)
        v=sp.nsimplify(sp.sqrt(p)-sp.sqrt(8)); v=sp.simplify(v)
        return {"q":f"Rút gọn biểu thức $\\sqrt{{{p}}}-\\sqrt8$.","ans":f"${L(v)}$"}

# ============ BAI 1 (a PT, b BPT, c he) ============
def b1a_pttich(r,muc):
    a=r.choice([2,3,4,5]); b=r.choice([-10,-8,-6,6,8,10]); c=1; d=r.choice([-4,-3,-2,2,3,4])
    while b%a: b=r.choice([-10,-8,-6,6,8,10])
    x1=sp.Rational(-b,a); x2=-d
    return {"q":f"Giải phương trình $({a}x{sg(b)})(x{sg(d)})=0$","sol":f"$({a}x{sg(b)})(x{sg(d)})=0 \\Leftrightarrow x={L(x1)}$ hoặc $x={x2}$.","ans":f"$x={L(x1)};\\ x={x2}$"}
def b1a_dua_tich(r,muc):
    a=r.choice([2,3]); b=r.choice([2,3,4])
    # x^2 - a x = b x - a b  -> x(x-a) - b(x-a)=0 ->(x-a)(x-b)
    return {"q":f"Giải phương trình $x^{{2}}-{a}x={b}x-{a*b}$","sol":f"$x^2-{a}x-{b}x+{a*b}=0\\Leftrightarrow x^2-{a+b}x+{a*b}=0\\Leftrightarrow (x-{a})(x-{b})=0\\Leftrightarrow x={a}$ hoặc $x={b}$.","ans":f"$x={a};\\ x={b}$"}
def b1b_bpt(r,muc):
    a=r.choice([3,4,5]); b=r.choice([-6,-4,-3,3,4,6]); c=r.choice([1,2]); d=r.choice([-8,-5,5,7,9])
    rel=">" if a>c else "<"
    thr=sp.Rational(d-b,a-c)
    return {"q":f"Giải bất phương trình ${a}x{sg(b)}{'<' if a>c else '>'}{c}x{sg(d)}$","sol":f"$\\Leftrightarrow {a-c}x{'<' if a>c else '>'}{d-b}\\Leftrightarrow x{rel}{L(thr)}$.","ans":f"$x{rel}{L(thr)}$"}
def b1b_bpt_ngoac(r,muc):
    a=r.choice([2,3]); b=r.choice([3,4,5]); c=r.choice([2,3,4])
    # a(x-b) > c x + k  dang co ngoac
    k=r.choice([3,4,5,6]); 
    lhsc=a; rhsc=1; thr=sp.Rational(k+a*b, a-1)
    return {"q":f"Giải bất phương trình ${a}(x-{b})>x+{k}$","sol":f"${a}x-{a*b}>x+{k}\\Leftrightarrow {a-1}x>{k+a*b}\\Leftrightarrow x>{L(thr)}$.","ans":f"$x>{L(thr)}$"}
def b1c_he(r,muc):
    xs=r.randint(1,4); ys=r.randint(-2,4)
    # he: x + y = s ; 2x - y = t
    s=xs+ys; t=2*xs-ys
    return {"q":f"Giải hệ phương trình $\\left\\{{\\begin{{matrix}} x+y={s} \\\\ 2x-y={t} \\end{{matrix}}\\right.$","sol":f"Cộng hai phương trình: $3x={s+t}\\Rightarrow x={xs}\\Rightarrow y={ys}$.","ans":f"$(x;y)=({xs};{ys})$"}
def b1c_he_nhan(r,muc):
    xs=r.randint(1,3); ys=r.randint(1,3)
    # 2x + 3y = p ; x - y = q  can the
    p=2*xs+3*ys; q=xs-ys
    return {"q":f"Giải hệ phương trình $\\left\\{{\\begin{{matrix}} 2x+3y={p} \\\\ x-y={q} \\end{{matrix}}\\right.$","sol":f"Từ PT (2): $x={q}+y$. Thế vào (1): $2({q}+y)+3y={p}\\Rightarrow 5y={p-2*q}\\Rightarrow y={ys},\\ x={xs}$.","ans":f"$(x;y)=({xs};{ys})$"}

# ============ BAI 2 (a can so, b rut gon + cau hoi phu VDC) ============
def b2a_can(r,muc):
    base=r.choice([2,3,5]); 
    terms=[(r.choice([1,2,3]), base*r.choice([4,9,16,25])) for _ in range(3)]
    expr=sum(c*sp.sqrt(v) for c,v in terms); val=sp.simplify(expr)
    s="+".join(f"{c}\\sqrt{{{v}}}" for c,v in terms).replace("+1\\sqrt","+\\sqrt").replace("+-","-")
    s=("+".join(f"{'' if c==1 else c}\\sqrt{{{v}}}" for c,v in terms))
    return {"q":f"Tính giá trị biểu thức $A={s}$.","sol":f"$A={L(val)}$.","ans":f"$A={L(val)}$"}
def _uoc(n):  # cac uoc nguyen (ca am) cua |n|
    n=abs(int(n)); return sorted({d for i in range(1,n+1) if n%i==0 for d in (i,-i)})
def b2b_rutgon_phu(r,muc):
    """B rut gon ve dang  Bx = 1 + k/(sqrt x + m)  => cau hoi phu co dap so huu han, dep."""
    t=sp.Symbol('t',positive=True)  # t = sqrt x
    # Hai form, deu rut gon ve phan thuc mau (x - m^2) hoac (sqrt x +- 1):
    forms=[
        # 1/(t-1) - 1/(t+1) = 2/(x-1) ; mau (x-1) -> uoc cua 2
        (1/(t-1)-1/(t+1), "\\dfrac{1}{\\sqrt{x}-1}-\\dfrac{1}{\\sqrt{x}+1}", "x\\ge0,\\ x\\neq1", "x-1", 2, 1),
        # t/(t-1)+t/(t+1) = 2x/(x-1) = 2 + 2/(x-1)
        (t/(t-1)+t/(t+1), "\\dfrac{\\sqrt{x}}{\\sqrt{x}-1}+\\dfrac{\\sqrt{x}}{\\sqrt{x}+1}", "x\\ge0,\\ x\\neq1", "x-1", 2, 1),
        # (x-4)/(sqrt x -2) = sqrt x + 2
        ((t**2-4)/(t-2), "\\dfrac{x-4}{\\sqrt{x}-2}", "x\\ge0,\\ x\\neq4", "sqrtx", None, 4),
    ]
    B,disp,dk,kind,num,excl = r.choice(forms)
    Bx=sp.simplify(B.subs(t,sp.sqrt(x))); Bxs=L(sp.simplify(Bx))
    if muc=="VD":
        xv=r.choice([v for v in [4,9,16,25] if v!=excl][:3]); xv=r.choice([v for v in [9,16,25,36] if v!=excl])
        val=sp.simplify(B.subs(t,sp.sqrt(xv)))
        phu=f"Tìm $x$ để $B={L(val)}$."
        solphu=f"Rút gọn $B$ như trên, cho $B={L(val)}$ và giải ra $x={xv}$ (thỏa điều kiện)."
        ansp=f"$x={xv}$"
    else:  # VDC: tim x nguyen de B nguyen
        if kind=="x-1":
            xs=[1+d for d in _uoc(num) if (1+d)>=0 and (1+d)!=1]; xs=sorted(set(xs))
            setd=", ".join(str(d) for d in _uoc(num)); setx=", ".join(str(v) for v in xs)
            phu="Tìm các giá trị nguyên của $x$ để $B$ nhận giá trị nguyên."
            solphu=("$B$ rút gọn chứa $\\dfrac{"+str(num)+"}{x-1}$ nên $B$ nguyên khi $(x-1)$ là ước của $"+str(num)+"$, "
                    "tức $x-1\\in\\{"+setd+"\\}$. Kết hợp $x\\ge0,\\ x\\neq1$ được $x\\in\\{"+setx+"\\}$.")
            ansp="$x\\in\\{"+setx+"\\}$"
        else:  # sqrtx: B = sqrt x + 2 -> GTNN
            phu="Tìm giá trị nhỏ nhất của $B$."
            solphu="$B=\\sqrt{x}+2$. Vì $\\sqrt{x}\\ge0$ nên $B\\ge2$; dấu bằng khi $x=0$. Vậy $\\min B=2$ tại $x=0$."
            ansp="$\\min B=2$ (tại $x=0$)"
    return {"q":f"Cho biểu thức $B={disp}$ với ${dk}$.\n\n&nbsp;&nbsp;**i)** Rút gọn $B$.\n\n&nbsp;&nbsp;**ii)** {phu}",
            "sol":f"**i)** $B={Bxs}$.\n\n&nbsp;&nbsp;**ii)** {solphu}","ans":f"$B={Bxs}$; {ansp}","muc":muc}

# ============ BAI 3 (toan thuc te: a lap he, b lap BPT) — da dang ============
def b3a_ve(r,muc):
    nL=r.randint(8,20); nT=r.randint(6,16); pL=r.choice([55,60,65,70])*1000; pT=r.choice([35,40,45])*1000
    tong=nL+nT; tien=nL*pL+nT*pT
    return {"q":f"Giải bài toán bằng cách lập hệ phương trình: Một đoàn gồm ${tong}$ người đi tham quan. Vé người lớn ${pL:,}".replace(",", "\\,")+f"$ đồng, vé trẻ em ${pT:,}".replace(",","\\,")+f"$ đồng; đoàn trả tổng cộng ${tien:,}".replace(",","\\,")+"$ đồng. Hỏi đoàn có bao nhiêu người lớn, bao nhiêu trẻ em?","ans":f"${nL}$ người lớn, ${nT}$ trẻ em"}
def b3a_nangsuat(r,muc):
    aY=r.randint(100,200)*10; bY=r.randint(100,200)*10; pa=r.choice([8,10,12]); pb=r.choice([10,12,15])
    tongY=aY+bY; tongN=aY*(100+pa)//100 + bY*(100+pb)//100
    return {"q":f"Giải bài toán bằng cách lập hệ phương trình: Năm ngoái hai tổ sản xuất được ${tongY:,}".replace(",","\\,")+f"$ sản phẩm. Năm nay tổ I vượt mức ${pa}\\%$, tổ II vượt mức ${pb}\\%$ nên cả hai được ${tongN:,}".replace(",","\\,")+f"$ sản phẩm. Hỏi năm ngoái mỗi tổ sản xuất bao nhiêu sản phẩm?","ans":f"Tổ I: ${aY:,}".replace(",","\\,")+f"$; Tổ II: ${bY:,}".replace(",","\\,")+"$"}
def b3a_chuyendong(r,muc):
    v=r.randint(25,40); u=r.randint(3,6); 
    # xuoi (v+u), nguoc (v-u) ... gian luoc: cho quang duong & thoi gian -> he theo v, u
    s=(v+u)* r.randint(2,3)
    return {"q":f"Giải bài toán bằng cách lập hệ phương trình: Một ca nô xuôi dòng một quãng sông và ngược dòng về. Vận tốc ca nô khi nước yên lặng và vận tốc dòng nước thỏa: xuôi dòng vận tốc ${v+u}$ km/h, ngược dòng ${v-u}$ km/h. Tìm vận tốc ca nô khi nước yên lặng và vận tốc dòng nước.","ans":f"Ca nô: ${v}$ km/h; dòng nước: ${u}$ km/h"}
def b3a_muahang(r,muc):
    pv=r.choice([8,9,10,12])*1000; pb=r.choice([4,5,6])*1000; m=r.randint(2,4); n=r.randint(2,5); p=r.randint(2,4); q=r.randint(2,5)
    t1=m*pv+n*pb; t2=p*pv+q*pb
    return {"q":f"Giải bài toán bằng cách lập hệ phương trình: Mua ${m}$ quyển vở và ${n}$ cây bút hết ${t1:,}".replace(",","\\,")+f"$ đồng; mua ${p}$ quyển vở và ${q}$ cây bút hết ${t2:,}".replace(",","\\,")+"$ đồng. Tính giá một quyển vở và một cây bút.","ans":f"Vở ${pv:,}".replace(",","\\,")+f"$ đồng; bút ${pb:,}".replace(",","\\,")+"$ đồng"}
def b3b_taxi(r,muc):
    p1=r.choice([12,13,14,15,16])*1000; p2=r.choice([10,11,12])*1000; tien=r.choice([120,140,150,160,170])*1000
    kmax=1+(tien-p1)//p2
    return {"q":f"Giải bài toán bằng cách lập bất phương trình: Một hãng taxi tính cước ${p1:,}".replace(",","\\,")+f"$ đồng cho ki-lô-mét đầu và ${p2:,}".replace(",","\\,")+f"$ đồng mỗi ki-lô-mét tiếp theo. Khách có ${tien:,}".replace(",","\\,")+"$ đồng. Hỏi đi được tối đa bao nhiêu ki-lô-mét?","ans":f"${kmax}$ km"}
def b3b_thuexe(r,muc):
    fix=r.choice([200,250,300])*1000; perh=r.choice([40,50,60])*1000; tien=r.choice([500,600,700])*1000
    hmax=(tien-fix)//perh
    return {"q":f"Giải bài toán bằng cách lập bất phương trình: Một cửa hàng cho thuê xe đạp thu phí cố định ${fix:,}".replace(",","\\,")+f"$ đồng và ${perh:,}".replace(",","\\,")+f"$ đồng mỗi giờ. Một người có ${tien:,}".replace(",","\\,")+"$ đồng. Hỏi thuê được tối đa bao nhiêu giờ?","ans":f"${hmax}$ giờ"}
def b3b_diemtb(r,muc):
    # can diem bai cuoi de trung binh >= nguong
    a=r.randint(6,8); b=r.randint(6,8); nguong=r.choice([7,8])
    need=3*nguong-a-b
    return {"q":f"Giải bài toán bằng cách lập bất phương trình: Một học sinh có hai bài kiểm tra đạt ${a}$ và ${b}$ điểm. Hỏi bài thứ ba phải đạt ít nhất bao nhiêu điểm để trung bình ba bài không dưới ${nguong}$?","ans":f"Ít nhất ${need}$ điểm"}

def b3a_menhgia(r,muc):
    n=r.randint(15,25); a=50000; b=20000; na=r.randint(5,n-5); nb=n-na; tong=na*a+nb*b
    return {"q":f"Giải bài toán bằng cách lập hệ phương trình: Có ${n}$ tờ tiền gồm hai loại mệnh giá ${a:,}".replace(",","\\,")+f"$ đồng và ${b:,}".replace(",","\\,")+f"$ đồng, tổng cộng ${tong:,}".replace(",","\\,")+"$ đồng. Hỏi mỗi loại có bao nhiêu tờ?","ans":f"${na}$ tờ ${a:,}".replace(",","\\,")+f"$đ, ${nb}$ tờ ${b:,}".replace(",","\\,")+"$đ"}
def b3a_hcn(r,muc):
    w=r.randint(6,15); d=r.randint(3,8); l=w+d; P=2*(l+w)
    return {"q":f"Giải bài toán bằng cách lập hệ phương trình: Một mảnh đất hình chữ nhật có chu vi ${P}$ m. Biết chiều dài hơn chiều rộng ${d}$ m. Tính chiều dài và chiều rộng của mảnh đất.","ans":f"Dài ${l}$ m, rộng ${w}$ m"}
GA=[b3a_ve,b3a_nangsuat,b3a_muahang,b3a_menhgia,b3a_hcn]   # ca no TACH RIENG, chi de 10
GB=[b3b_taxi,b3b_thuexe,b3b_diemtb]

# ============ NGUYEN TAC DE SO LON = KHO HON: ep muc KHONG GIAM theo k ============
LV={'tn_pt2an':1,'tn_nhandang_he':1,'tn_nghiem_he':2,
    'tn_nhandang_bpt':1,'tn_bpt_nghiem':2,'tn_tinhchat_bdt':2,
    'tn_caccan':1,'tn_canbac3':1,'tn_dkxd':2,'tn_sosanh_can':3,
    'b1a_pttich':2,'b1a_dua_tich':3,'b1b_bpt':2,'b1b_bpt_ngoac':2,
    'b1c_he':2,'b1c_he_nhan':3,
    'b3a_ve':2,'b3a_muahang':2,'b3a_hcn':2,'b3a_nangsuat':3,'b3a_menhgia':3,'b3a_chuyendong':3,
    'b3b_taxi':2,'b3b_thuexe':2,'b3b_diemtb':3}
def rise(group,k,salt):
    """De k=0..9: muc muc tieu tang dan; trong cung muc xoay dang de khong na na."""
    levels=sorted(set(LV[f.__name__] for f in group))
    idx=min(len(levels)-1, k*len(levels)//10)   # idx khong giam theo k
    cand=[f for f in group if LV[f.__name__]==levels[idx]]
    return random.Random(salt*100+k).choice(cand)
def blocks(k, gv=False):
    r=random.Random(2000+k)
    c1=rise(GRP1,k,11)(r,"TH"); c2=rise(GRP2,k,22)(r,"TH"); c3=rise(GRP3,k,33)(r,"TH")
    ds=ds_pool(r)
    tln=tln_pool(r, "TH" if k<5 else "VD")
    b1a=rise([b1a_pttich,b1a_dua_tich],k,41)(r,"TH")
    b1b=rise([b1b_bpt,b1b_bpt_ngoac],k,42)(r,"TH")
    b1c=rise([b1c_he,b1c_he_nhan],k,43)(r,"TH")
    b2a=b2a_can(r,"TH")
    b2b=b2b_rutgon_phu(r, "VD" if k<7 else "VDC")
    b3a=(b3a_chuyendong if k==9 else rise(GA,k,51))(r,"VD")   # ca no CHI de 10
    b3b=rise(GB,k,52)(r,"VD")
    return dict(c1=c1,c2=c2,c3=c3,ds=ds,tln=tln,b1a=b1a,b1b=b1b,b1c=b1c,b2a=b2a,b2b=b2b,b3a=b3a,b3b=b3b,gv=gv)
print("gen_t9_v2 import OK")
if __name__=="__main__":
    for k in range(10):
        b=blocks(k); print(f"de{k+1}: C1[{b['c1']['muc']}] C2[{b['c2']['muc']}] C3[{b['c3']['muc']}] B2b[{b['b2b']['muc']}]")

# ============ XUAT MARKDOWN (phan Dai, format ghep voi Hinh) ============
def _tn(cau, blk, gv):
    o=blk["o"]; lets="ABCD"
    line=" &nbsp; ".join(f"**{lets[i]}.** {o[i]}" for i in range(4))
    s=f"**Câu {cau}.** {blk['q']}\n\n{line}\n"
    if gv: s+=f"\n> **Đáp án: {blk['k']}.**\n"
    return s
def de_md(k, gv=False):
    b=blocks(k, gv); S=[]
    S.append(f"# ĐỀ SỐ {k+1:02d}\n")
    S.append("## PHẦN I. TRẮC NGHIỆM LỰA CHỌN *(6 câu × 0,25đ = 1,5đ)*\n")
    S.append(_tn(1,b["c1"],gv)); S.append(_tn(2,b["c2"],gv)); S.append(_tn(3,b["c3"],gv))
    S.append("**Câu 4 – 6.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append("## PHẦN II. TRẮC NGHIỆM ĐÚNG / SAI *(2 câu × 4 ý = 1,0đ)*\n")
    S.append("**Câu 1.** Xét tính đúng/sai của các khẳng định sau:\n")
    for i,(t,v) in enumerate(b["ds"]):
        S.append(f"&nbsp;&nbsp;**{'abcd'[i]})** {t}" + (f"  → **{'Đ' if v else 'S'}**" if gv else "") + "\n")
    S.append("**Câu 2.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append("## PHẦN III. TRẮC NGHIỆM TRẢ LỜI NGẮN *(2 câu × 0,25đ = 0,5đ)*\n")
    S.append(f"**Câu 1.** {b['tln']['q']}" + (f"\n\n> **Đáp án: {b['tln']['ans']}.**" if gv else "") + "\n")
    S.append("**Câu 2.** *(Phần Hình học — OB Hình soạn.)*\n")
    S.append("## PHẦN IV. TỰ LUẬN *(phần Đại số: Bài 1 – 3)*\n")
    S.append("**Bài 1 *(2,0đ)*.**\n")
    for lab,bb in [("a) *(0,75đ)*",b["b1a"]),("b) *(0,75đ)*",b["b1b"]),("c) *(0,5đ)*",b["b1c"])]:
        S.append(f"&nbsp;&nbsp;**{lab}** {bb['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {bb['sol']}" if gv else "") + "\n")
    S.append("**Bài 2 *(1,0đ)*.**\n")
    S.append(f"&nbsp;&nbsp;**a) *(0,5đ)*** {b['b2a']['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2a']['sol']}" if gv else "")+"\n")
    S.append(f"&nbsp;&nbsp;**b) *(0,5đ)* [Mức {b['b2b']['muc']}]** {b['b2b']['q']}" + (f"\n\n&nbsp;&nbsp;*Lời giải:* {b['b2b']['sol']}" if gv else "")+"\n")
    S.append("**Bài 3 *(1,0đ)*.**\n")
    S.append(f"&nbsp;&nbsp;**a) *(0,5đ)*** {b['b3a']['q']}" + (f"\n\n&nbsp;&nbsp;*Đáp số:* {b['b3a']['ans']}." if gv else "")+"\n")
    S.append(f"&nbsp;&nbsp;**b) *(0,5đ)*** {b['b3b']['q']}" + (f"\n\n&nbsp;&nbsp;*Đáp số:* {b['b3b']['ans']}." if gv else "")+"\n")
    S.append("\n*(Câu 4–6, Bài 4–6 thuộc phần Hình học.)*\n")
    return "\n".join(S)
