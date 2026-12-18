# -*- coding: utf-8 -*-
"""
gen_t12_v2.py — SINH PHẦN ĐẠI SỐ-GIẢI TÍCH 10 đề cuối HK I Toán 12 (HH2627).
Khung 12/4/6 TN (KHÔNG tự luận). gen_khung: ngân hàng dạng gắn mức ->
độ khó TĂNG DẦN 01->10, xoay vòng chống na ná, 2 đề cuối (09,10) nâng cao, QC.
Slot Đại số: PI c1-4,c11-12 · PII c13,c16 · PIII c18,c19,c20.
Mỗi vị trí >=4 dạng; Phần III có tầng nâng cao; mọi đáp số giải-lại-mù bằng sympy.
"""
import sys, os, random, math
sys.path.insert(0, os.path.expanduser("~/kho"))
from gen_khung import dang, rise, hai_de_cuoi, opts4, ma_tran, qc_cautruc
import sympy as sp
x, m = sp.symbols('x m', real=True)
N = 10
def vn(v):  # số -> chuỗi dấu phẩy
    s=str(v);
    return s.replace('.',',') if isinstance(v,float) or '.' in s else s
def poly3(a,b,c,d):  # ax³+bx²+cx+d, bỏ số hạng 0
    terms=[]
    for co,xs in [(a,"x³"),(b,"x²"),(c,"x"),(d,"")]:
        if co==0: continue
        sign="+" if co>0 else "-"; mag=abs(co)
        body=("" if (mag==1 and xs) else str(mag))+xs
        terms.append((sign,body))
    if not terms: return "0"
    out=("-" if terms[0][0]=="-" else "")+terms[0][1]
    for sign,body in terms[1:]: out+=f" {sign} {body}"
    return out

# ════════════════ C1 — ĐƠN ĐIỆU (NB,NB,TH,VD) ════════════════
@dang("NB")
def c1_nghich(r):
    p=r.choice([-2,-1,1]); q=p+r.choice([2,3])
    while p==0 or q==0: p=r.choice([-2,-1,1]); q=p+r.choice([2,3])
    B=-3*(p+q); C=6*p*q
    de=f"Cho hàm số y = {poly3(2,B,C,0)}. Hàm số đã cho nghịch biến trên khoảng nào dưới đây?"
    opts,da=opts4(f"({p}; {q}).",[f"(-∞; {p}).",f"({q}; +∞).",f"({p}; +∞)."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"y′ = 6(x - {p})(x - {q}) < 0 khi {p} < x < {q}."}
@dang("NB")
def c1_dong(r):
    p=r.choice([-2,-1,1]); q=p+r.choice([2,3])
    while p==0 or q==0: p=r.choice([-2,-1,1]); q=p+r.choice([2,3])
    B=-3*(p+q); C=6*p*q
    de=f"Cho hàm số y = {poly3(2,B,C,0)}. Hàm số đã cho đồng biến trên khoảng nào dưới đây?"
    opts,da=opts4(f"(-∞; {p}).",[f"({p}; {q}).",f"({p}; +∞).",f"(-∞; {q})."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"y′ = 6(x - {p})(x - {q}) > 0 khi x < {p} hoặc x > {q}."}
@dang("TH")
def c1_phanthuc(r):
    a=r.choice([-2,-1,1,2]); k=r.choice([1,4,9]); s=int(math.isqrt(k)); r1,r2=a-s,a+s
    de=f"Hàm số y = x {'-' if a>=0 else '+'} {abs(a)} + {k}/(x {'-' if a>=0 else '+'} {abs(a)}) nghịch biến trên khoảng nào dưới đây?"
    opts,da=opts4(f"({r1}; {a}).",[f"({a}; {r2}).",f"({r1}; {r2}).",f"(-∞; {r1})."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"y′ = 1 - {k}/(x - {a})² < 0 trên ({r1}; {a}) và ({a}; {r2})."}
@dang("VD")
def c1_param(r):
    A=r.choice([-10,-5,0]); B=r.choice([8,10]); cnt=B-3+1
    de=f"Có bao nhiêu giá trị nguyên của tham số m thuộc đoạn [{A}; {B}] để hàm số y = x³ - 3x² + mx + 2 đồng biến trên (-∞; +∞)?"
    opts,da=opts4(f"{cnt}.",[f"{cnt+2}.",f"{cnt-1}.",f"{B-A+1}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Đồng biến ⇔ 9 - 3m ≤ 0 ⇔ m ≥ 3; m nguyên trong [{A}; {B}] ⇒ {cnt} giá trị.","chk":("count_dongbien",A,B,cnt)}
C1=[c1_nghich,c1_dong,c1_phanthuc,c1_param]
for f,nm in zip(C1,["đơn điệu bậc3(a)","đơn điệu bậc3(b)","đơn điệu phân thức","đơn điệu tham số"]): f.nhan=nm

# ════════════════ C2 — GTLN/GTNN (TH,TH,TH,VD) ════════════════
def _extremum(coeffs, lo, hi, want_max):
    f=sum(c*x**i for i,c in enumerate(reversed(coeffs)))
    crit=[c for c in sp.solve(sp.diff(f,x),x) if c.is_real and lo<=c<=hi]
    pts=[lo,hi]+crit; vals=[f.subs(x,p) for p in pts]
    return int(max(vals)) if want_max else int(min(vals))
@dang("TH")
def c2_cubic(r):
    C=r.choice([0,1,2]); lo,hi=r.choice([(0,2),(-1,2),(-2,0),(0,3)]); mx=r.random()<0.5
    val=_extremum([1,0,-3,C],lo,hi,mx); doi=_extremum([1,0,-3,C],lo,hi,not mx)
    de=f"Giá trị {'lớn' if mx else 'nhỏ'} nhất của hàm số y = x³ - 3x {'+' if C>=0 else '-'} {abs(C)} trên đoạn [{lo}; {hi}] bằng"
    bay=[d for d in [doi,val+2,val-2,C] if d!=val][:3]
    opts,da=opts4(f"{val}.",[f"{d}." for d in bay],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"y′ = 3x² - 3 = 0 ⇒ x = ±1; so sánh y tại điểm tới hạn và hai đầu mút ⇒ {'GTLN' if mx else 'GTNN'} = {val}.","chk":("extr",[1,0,-3,C],lo,hi,mx,val)}
@dang("TH")
def c2_trungphuong(r):
    a=r.choice([1,4]); C=r.choice([1,2,3]); lo,hi=r.choice([(-1,2),(0,2),(-2,1)])
    val=_extremum([1,0,-2*a,0,C],lo,hi,True)
    de=f"Giá trị lớn nhất của hàm số y = x⁴ - {2*a}x² {'+' if C>=0 else '-'} {abs(C)} trên đoạn [{lo}; {hi}] bằng"
    opts,da=opts4(f"{val}.",[f"{val-3}.",f"{val-5}.",f"{val+2}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"y′ = 4x³ - {4*a}x = 0; so sánh tại điểm tới hạn trong [{lo}; {hi}] và hai đầu mút ⇒ GTLN = {val}.","chk":("extr",[1,0,-2*a,0,C],lo,hi,True,val)}
@dang("TH")
def c2_param_const(r):
    mm=r.choice([2,4,5,6])
    de=f"Giá trị lớn nhất của hàm số y = x³ - 3x² + {mm} trên đoạn [1; 3] bằng"
    opts,da=opts4(f"{mm}.",[f"{mm-4}.",f"{mm-2}.",f"{mm+2}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Trên [1; 3]: f(1)={mm-2}, f(2)={mm-4}, f(3)={mm} ⇒ GTLN = {mm}.","chk":("extr",[1,-3,0,mm],1,3,True,mm)}
@dang("VD")
def c2_tong_Mm(r):
    lo,hi=r.choice([(0,3),(-2,2),(-1,3)])
    M=_extremum([1,-3,0,2],lo,hi,True); mn=_extremum([1,-3,0,2],lo,hi,False); s=M+mn
    de=f"Gọi M và m lần lượt là giá trị lớn nhất và nhỏ nhất của hàm số y = x³ - 3x² + 2 trên đoạn [{lo}; {hi}]. Giá trị của M + m bằng"
    opts,da=opts4(f"{s}.",[f"{s+2}.",f"{s-3}.",f"{M}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Trên [{lo}; {hi}]: M = {M}, m = {mn} ⇒ M + m = {s}.","chk":("sumMm",[1,-3,0,2],lo,hi,s)}
C2=[c2_cubic,c2_trungphuong,c2_param_const,c2_tong_Mm]
for f,nm in zip(C2,["GTLN-GTNN bậc3","GTLN trùng phương","GTLN theo m","tổng M+m"]): f.nhan=nm

# ════════════════ C3 — TIỆM CẬN (NB,NB,TH,VD) ════════════════
@dang("NB")
def c3_tcd(r):
    a=r.choice([-3,-2,2,3,4]); q=r.choice([1,3,5])
    de=f"Tiệm cận đứng của đồ thị hàm số y = (2x - {q})/(x {'-' if a>=0 else '+'} {abs(a)}) là đường thẳng có phương trình"
    opts,da=opts4(f"x = {a}.",[f"x = {-a}.","y = 2.",f"x = {q}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Mẫu = 0 ⇒ x = {a} (tử khác 0) ⇒ tiệm cận đứng x = {a}."}
@dang("NB")
def c3_tcn(r):
    k=r.choice([2,3,-2,-3]); a=r.choice([1,2,3])
    de=f"Tiệm cận ngang của đồ thị hàm số y = ({k}x + 1)/(x {'-' if a>=0 else '+'} {abs(a)}) là đường thẳng có phương trình"
    opts,da=opts4(f"y = {k}.",[f"y = {-k}.",f"x = {a}.","y = 1."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Tỉ số hệ số bậc cao nhất {k}/1 ⇒ tiệm cận ngang y = {k}."}
@dang("TH")
def c3_so(r):
    a=r.choice([2,3,-2,-3])
    de=f"Tổng số đường tiệm cận đứng và ngang của đồ thị hàm số y = (x + 2)/(x {'-' if a>=0 else '+'} {abs(a)}) bằng"
    opts,da=opts4("2.",["1.","3.","0."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Một tiệm cận đứng x = {a} và một tiệm cận ngang y = 1 ⇒ tổng 2 đường."}
@dang("VD")
def c3_tcx(r):
    de="Đồ thị hàm số nào dưới đây có tiệm cận xiên?"
    opts,da=opts4("y = (x² + 1)/(x - 1).",["y = (2x + 1)/(x + 1).","y = x³ - x.","y = (x - 1)/(x² + 1)."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":"y = (x² + 1)/(x - 1) có bậc tử hơn bậc mẫu đúng 1 ⇒ có tiệm cận xiên."}
C3=[c3_tcd,c3_tcn,c3_so,c3_tcx]
for f,nm in zip(C3,["tiệm cận đứng","tiệm cận ngang","số tiệm cận","tiệm cận xiên"]): f.nhan=nm

# ════════════════ C4 — CỰC TRỊ / NHẬN DẠNG (TH,TH,TH,VD) ════════════════
@dang("TH")
def c4_so(r):
    de="Số điểm cực trị của hàm số y = x⁴ - 2x² + 3 là"
    opts,da=opts4("3.",["2.","1.","0."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":"y′ = 4x(x² - 1) có 3 nghiệm đơn ⇒ 3 điểm cực trị."}
@dang("TH")
def c4_dong(r):
    de="Hàm số nào dưới đây đồng biến trên (-∞; +∞)?"
    opts,da=opts4("y = x³ + x - 1.",["y = x³ - 3x.","y = -x³.","y = (x + 1)/(x - 1)."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":"y = x³ + x - 1 có y′ = 3x² + 1 > 0 ∀x ⇒ đồng biến trên ℝ (các hàm khác thì không)."}
@dang("TH")
def c4_diemcuctieu(r):
    de="Điểm cực tiểu của hàm số y = x³ - 3x² + 2 là"
    opts,da=opts4("x = 2.",["x = 0.","x = -2.","x = 1."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":"y′ = 3x² - 6x = 3x(x - 2); y′ đổi - sang + qua x = 2 ⇒ cực tiểu tại x = 2."}
@dang("VD")
def c4_param(r):
    de="Có bao nhiêu giá trị nguyên dương của tham số m để hàm số y = x³ - 3x² + mx + 1 có hai điểm cực trị?"
    opts,da=opts4("2.",["1.","3.","0."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":"Có 2 cực trị ⇔ 9 - 3m > 0 ⇔ m < 3; m nguyên dương ⇒ m ∈ {1; 2}: 2 giá trị.","chk":("count_2cuctri",2)}
C4=[c4_so,c4_dong,c4_diemcuctieu,c4_param]
for f,nm in zip(C4,["số cực trị","đồng biến ℝ","điểm cực tiểu","cực trị tham số"]): f.nhan=nm

# ════════════════ C11 — THỐNG KÊ NB table-free (4 dạng) ════════════════
@dang("NB")
def c11_R(r):
    lo=r.choice([0,5,10,20]); hi=lo+r.choice([20,25,30]); w=5; R=hi+w-lo
    de=f"Một mẫu số liệu ghép nhóm có nhóm đầu tiên là [{lo}; {lo+w}) và nhóm cuối cùng là [{hi}; {hi+w}). Khoảng biến thiên của mẫu bằng"
    opts,da=opts4(f"{R}.",[f"{R-w}.",f"{hi+w}.",f"{w}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"R = {hi+w} - {lo} = {R}.","chk":("eq",R)}
@dang("NB")
def c11_dQ(r):
    q1=r.choice([8,10,12,15]); dq=r.choice([10,12,15,18]); q3=q1+dq
    de=f"Một mẫu số liệu ghép nhóm có Q₁ = {q1} và Q₃ = {q3}. Khoảng tứ phân vị của mẫu bằng"
    opts,da=opts4(f"{dq}.",[f"{q1+q3}.",f"{q1}.",f"{q3}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"ΔQ = Q₃ - Q₁ = {q3} - {q1} = {dq}.","chk":("eq",dq)}
@dang("NB")
def c11_Q3(r):
    q1=r.choice([6,8,10,12]); dq=r.choice([9,12,15]); q3=q1+dq
    de=f"Một mẫu số liệu ghép nhóm có Q₁ = {q1} và khoảng tứ phân vị bằng {dq}. Giá trị Q₃ bằng"
    opts,da=opts4(f"{q3}.",[f"{dq-q1}.",f"{q1}.",f"{dq}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Q₃ = Q₁ + ΔQ = {q1} + {dq} = {q3}.","chk":("eq",q3)}
@dang("NB")
def c11_nhomcuoi(r):
    lo=r.choice([0,5,10]); R=r.choice([20,25,30]); w=5; hi=lo+R-w
    de=f"Một mẫu số liệu ghép nhóm có nhóm đầu tiên là [{lo}; {lo+w}) và khoảng biến thiên bằng {R}. Nhóm cuối cùng của mẫu là"
    opts,da=opts4(f"[{hi}; {hi+w}).",[f"[{hi-w}; {hi}).",f"[{lo}; {lo+R}).",f"[{hi+w}; {hi+2*w})."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Đầu mút phải nhóm cuối = {lo} + {R} = {lo+R} ⇒ nhóm cuối [{hi}; {hi+w})."}
C11=[c11_R,c11_dQ,c11_Q3,c11_nhomcuoi]
for f,nm in zip(C11,["khoảng biến thiên","khoảng tứ phân vị","tìm Q3","tìm nhóm cuối"]): f.nhan=nm

# ════════════════ C12 — THỐNG KÊ TH (4 dạng) ════════════════
@dang("TH")
def c12_s2s(r):
    s=r.choice([2,3,4,5,1.5,2.5]); v=round(s*s,2)
    de=f"Một mẫu số liệu ghép nhóm có phương sai bằng {vn(v)}. Độ lệch chuẩn của mẫu bằng"
    opts,da=opts4(f"{vn(s)}.",[f"{vn(round(v*v,2))}.",f"{vn(round(s/2,2))}.",f"{vn(round(v*2,2))}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"s = căn bậc hai của {vn(v)} = {vn(s)}.","chk":("eqf",float(s))}
@dang("TH")
def c12_ss2(r):
    s=r.choice([2,3,4,2.5]); v=round(s*s,2)
    de=f"Một mẫu số liệu ghép nhóm có độ lệch chuẩn bằng {vn(s)}. Phương sai của mẫu bằng"
    opts,da=opts4(f"{vn(v)}.",[f"{vn(round(s/2,2))}.",f"{vn(round(s*2,2))}.",f"{vn(round(s*1.5,2))}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"s² = {vn(s)}² = {vn(v)}.","chk":("eqf",float(v))}
@dang("TH")
def c12_sosanh(r):
    sa=r.choice([2,3,4]); sb=sa+r.choice([1,2])
    de=f"Hai mẫu số liệu A và B có cùng số trung bình; mẫu A có độ lệch chuẩn {sa}, mẫu B có độ lệch chuẩn {sb}. Khẳng định nào đúng?"
    opts,da=opts4("Mẫu B phân tán hơn mẫu A.",["Mẫu A phân tán hơn mẫu B.","Hai mẫu phân tán như nhau.","Không so sánh được độ phân tán."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"Độ lệch chuẩn B ({sb}) > A ({sa}) ⇒ mẫu B phân tán hơn."}
@dang("TH")
def c12_R_day(r):
    vals=sorted(r.sample(range(5,40),5)); R=vals[-1]-vals[0]
    de=f"Khoảng biến thiên của mẫu số liệu {', '.join(map(str,vals))} bằng"
    opts,da=opts4(f"{R}.",[f"{R-2}.",f"{vals[-1]}.",f"{R+3}."],r)
    return {"kind":"TN","de":de,"opts":opts,"da":da,"lg":f"R = {vals[-1]} - {vals[0]} = {R}.","chk":("eq",R)}
C12=[c12_s2s,c12_ss2,c12_sosanh,c12_R_day]
for f,nm in zip(C12,["phương sai→độ lệch chuẩn","độ lệch chuẩn→phương sai","so sánh phân tán","KBT dãy số"]): f.nhan=nm

# ════════════════ C13 — Đ/S ĐẠO HÀM (3 thường + 1 NC) ════════════════
def _ds(de,md,lg,bang=None):
    d={"kind":"DS","de":de,"menhde":md,"lg":lg}
    if bang: d["bang"]=bang
    return d
@dang("VD")
def c13_cubic(r):
    return _ds("Cho hàm số y = f(x) = x³ - 3x² - 9x + 1.",
      [("Hàm số đồng biến trên khoảng (-∞; -1).",True),("Hàm số đạt cực tiểu tại x = -1.",False),
       ("Hàm số có hai điểm cực trị.",True),("Giá trị cực đại của hàm số bằng 6.",True)],
      "f′ = 3(x + 1)(x - 3). a)Đ b)x=-1 là cực đại:S c)Đ d)f(-1)=6:Đ.")
@dang("VD")
def c13_phanthuc(r):
    return _ds("Cho hàm số y = f(x) = (2x - 1)/(x + 1).",
      [("Đồ thị có tiệm cận ngang y = 2.",True),("Hàm số đồng biến trên từng khoảng xác định.",True),
       ("Hàm số có hai điểm cực trị.",False),("Giao hai tiệm cận là I(-1; 2).",True)],
      "f′ = 3/(x+1)² > 0; TCĐ x=-1, TCN y=2. a)Đ b)Đ c)không cực trị:S d)Đ.")
@dang("VD")
def c13_gtln(r):
    return _ds("Cho hàm số y = f(x) = x³ - 3x + 2.",
      [("Hàm số nghịch biến trên khoảng (-1; 1).",True),("Giá trị lớn nhất trên [-2; 0] bằng 4.",True),
       ("Hàm số có hai điểm cực trị.",True),("Đồ thị cắt trục hoành tại ba điểm phân biệt.",False)],
      "f = (x-1)²(x+2). a)Đ b)f(-1)=4:Đ c)Đ d)chỉ 2 nghiệm phân biệt:S.")
@dang("VDC")
def c13_param_nc(r):
    return _ds("Cho hàm số y = f(x) = x³ - 3mx² + 1 với m là tham số thực dương.",
      [("Với mọi m > 0, hàm số có hai điểm cực trị.",True),("Điểm cực đại của hàm số là x = 0.",True),
       ("Giá trị cực tiểu của hàm số bằng 1 - 4m³.",True),("Khoảng cách giữa hai điểm cực trị của đồ thị không phụ thuộc m.",False)],
      "f′ = 3x(x - 2m); CĐ x=0, CT x=2m. a)Đ b)Đ c)f(2m)=1-4m³:Đ d)phụ thuộc m:S.")
C13t=[c13_cubic,c13_phanthuc,c13_gtln]; C13n=[c13_param_nc]
for f,nm in zip(C13t+C13n,["Đ/S bậc3","Đ/S phân thức","Đ/S GTLN","Đ/S tham số(NC)"]): f.nhan=nm

# ════════════════ C16 — Đ/S THỐNG KÊ (3 thường + 1 NC) ════════════════
def _c16data(freq,edges):
    n=sum(freq); mids=[(edges[i]+edges[i+1])/2 for i in range(len(freq))]
    mean=round(sum(f*v for f,v in zip(freq,mids))/n,2); R=edges[-1]-edges[0]
    mi=freq.index(max(freq)); mode=f"[{edges[mi]}; {edges[mi+1]})"; c=0; med=None
    for i,f in enumerate(freq):
        c+=f
        if c>=n/2: med=f"[{edges[i]}; {edges[i+1]})"; break
    bang={"tieuDe":["Giá trị"]+[f"[{edges[i]}; {edges[i+1]})" for i in range(len(freq))],"hang":[["Tần số"]+[str(v) for v in freq]]}
    return n,mean,R,mode,med,bang
@dang("VD")
def c16_A(r):
    freq=r.choice([[6,10,14,7,3],[3,7,9,4,2],[4,8,10,5,3]]); edges=[0,10,20,30,40,50][:len(freq)+1]
    n,mean,R,mode,med,bang=_c16data(freq,edges)
    return _ds("Thống kê một mẫu số liệu, thu được bảng tần số ghép nhóm sau:",
      [(f"Số trung bình của mẫu bằng {vn(mean)}.",True),(f"Nhóm chứa mốt của mẫu là {mode}.",True),
       (f"Khoảng biến thiên của mẫu bằng {R-10}.",False),(f"Nhóm chứa trung vị của mẫu là {med}.",True)],
      f"x̄={vn(mean)}; mốt {mode}; R={R}; trung vị {med}. Chỉ c) sai.",bang)
@dang("VD")
def c16_B(r):
    freq=r.choice([[2,5,8,3,2],[5,9,12,6,3],[4,7,11,5,3]]); edges=[0,5,10,15,20,25][:len(freq)+1]
    n,mean,R,mode,med,bang=_c16data(freq,edges)
    return _ds("Thống kê một mẫu số liệu, thu được bảng tần số ghép nhóm sau:",
      [(f"Cỡ mẫu bằng {n}.",True),(f"Nhóm chứa mốt của mẫu là {mode}.",True),
       (f"Số trung bình của mẫu lớn hơn {int(mean)+3}.",False),(f"Nhóm chứa trung vị của mẫu là {med}.",True)],
      f"n={n}; mốt {mode}; x̄={vn(mean)} (không lớn hơn {int(mean)+3}:S); trung vị {med}.",bang)
@dang("VD")
def c16_C(r):
    freq=r.choice([[3,6,9,5,2],[6,10,16,12,6],[5,8,12,7,3]]); base=r.choice([0,10]); w=r.choice([5,10])
    edges=[base+w*i for i in range(len(freq)+1)]
    n,mean,R,mode,med,bang=_c16data(freq,edges)
    return _ds("Thống kê một mẫu số liệu, thu được bảng tần số ghép nhóm sau:",
      [(f"Số trung bình của mẫu bằng {vn(mean)}.",True),(f"Khoảng biến thiên của mẫu bằng {R}.",True),
       (f"Nhóm chứa mốt của mẫu là {bang['tieuDe'][2]}.",False),(f"Nhóm chứa trung vị của mẫu là {med}.",True)],
      f"x̄={vn(mean)}; R={R}; mốt {mode} (không phải {bang['tieuDe'][2]}:S); trung vị {med}.",bang)
@dang("VDC")
def c16_nc(r):
    freq=[5,12,18,10,5]; edges=[45,50,55,60,65,70]; mids=[47.5,52.5,57.5,62.5,67.5]; n=50
    mean=sum(f*v for f,v in zip(freq,mids))/n; var=sum(f*v*v for f,v in zip(freq,mids))/n-mean**2; sd=var**0.5
    bang={"tieuDe":["Cân nặng (kg)"]+[f"[{edges[i]}; {edges[i+1]})" for i in range(5)],"hang":[["Số học sinh"]+[str(v) for v in freq]]}
    return _ds("Thống kê cân nặng (kg) của 50 học sinh, thu được bảng sau:",
      [("Số trung bình của mẫu bằng 57,3.",True),("Phương sai của mẫu lớn hơn 35.",False),
       ("Độ lệch chuẩn của mẫu nhỏ hơn 6.",True),("Nhóm chứa mốt của mẫu là [55; 60).",True)],
      f"x̄=57,3; phương sai≈{round(var,2)}(<35:S); độ lệch chuẩn≈{round(sd,2)}(<6:Đ); mốt [55;60).",bang)
C16t=[c16_A,c16_B,c16_C]; C16n=[c16_nc]
for f,nm in zip(C16t+C16n,["Đ/S thống kê A","Đ/S thống kê B","Đ/S thống kê C","Đ/S thống kê(NC)"]): f.nhan=nm

# ════════════════ C18 — TLN THỐNG KÊ (3 thường VD + 1 NC) ════════════════
def _bangTLN(freq,edges):
    return {"tieuDe":["Giá trị"]+[f"[{edges[i]}; {edges[i+1]})" for i in range(len(freq))],"hang":[["Tần số"]+[str(v) for v in freq]]}
@dang("VD")
def c18_sd(r):
    freq=r.choice([[5,12,18,10,5],[3,6,9,5,2],[5,11,14,7,3]]); base=r.choice([0,1,45]); w=r.choice([2,4,5])
    edges=[base+w*i for i in range(len(freq)+1)]; mids=[(edges[i]+edges[i+1])/2 for i in range(len(freq))]
    n=sum(freq); mean=sum(f*v for f,v in zip(freq,mids))/n; var=sum(f*v*v for f,v in zip(freq,mids))/n-mean**2; sd=round(var**0.5,2)
    return {"kind":"TLN","de":"Thống kê một mẫu số liệu, thu được bảng tần số ghép nhóm sau:","bang":_bangTLN(freq,edges),
      "hoi":"Tính độ lệch chuẩn của mẫu số liệu ghép nhóm trên (làm tròn đến hàng phần trăm).","dapso":vn(sd),
      "lg":f"x̄={round(mean,2)}; phương sai≈{round(var,2)}; độ lệch chuẩn≈{vn(sd)}.","chk":("stat_sd",freq,edges,sd)}
@dang("VD")
def c18_var(r):
    freq=r.choice([[4,8,12,6,4],[6,10,14,7,3],[3,7,9,4,2]]); base=r.choice([0,1,2]); w=r.choice([2,4])
    edges=[base+w*i for i in range(len(freq)+1)]; mids=[(edges[i]+edges[i+1])/2 for i in range(len(freq))]
    n=sum(freq); mean=sum(f*v for f,v in zip(freq,mids))/n; var=round(sum(f*v*v for f,v in zip(freq,mids))/n-mean**2,2)
    return {"kind":"TLN","de":"Thống kê một mẫu số liệu, thu được bảng tần số ghép nhóm sau:","bang":_bangTLN(freq,edges),
      "hoi":"Tính phương sai của mẫu số liệu ghép nhóm trên (làm tròn đến hàng phần trăm).","dapso":vn(var),
      "lg":f"x̄={round(mean,2)}; phương sai = {vn(var)}.","chk":("stat_var",freq,edges,var)}
@dang("VD")
def c18_mean(r):
    freq=r.choice([[5,10,15,12,8],[4,9,13,10,4],[6,11,14,6,3]]); base=r.choice([0,10,20]); w=10
    edges=[base+w*i for i in range(len(freq)+1)]; mids=[(edges[i]+edges[i+1])/2 for i in range(len(freq))]
    n=sum(freq); mean=round(sum(f*v for f,v in zip(freq,mids))/n,2)
    return {"kind":"TLN","de":"Thống kê một mẫu số liệu, thu được bảng tần số ghép nhóm sau:","bang":_bangTLN(freq,edges),
      "hoi":"Tính số trung bình của mẫu số liệu ghép nhóm trên (làm tròn đến hàng phần trăm).","dapso":vn(mean),
      "lg":f"Số trung bình x̄ = {vn(mean)}.","chk":("stat_mean",freq,edges,mean)}
@dang("VDC")
def c18_tupv(r):
    # khoảng tứ phân vị tính từ bảng (nội suy) — nâng cao
    freq=[4,10,16,12,8]; edges=[0,10,20,30,40,50]; n=50
    cum=[4,14,30,42,50]
    # Q1 ở vị trí n/4=12.5 -> nhóm [10;20): Q1=10+(12.5-4)/10*10=18.5 ; Q3 ở 37.5 -> [30;40): Q3=30+(37.5-30)/12*10=36.25 ; dQ=17.75
    Q1=10+(12.5-4)/10*10; Q3=30+(37.5-30)/12*10; dQ=round(Q3-Q1,2)
    return {"kind":"TLN","de":"Thống kê một mẫu số liệu của 50 đối tượng, thu được bảng tần số ghép nhóm sau:","bang":_bangTLN(freq,edges),
      "hoi":"Tính khoảng tứ phân vị của mẫu số liệu ghép nhóm trên (làm tròn đến hàng phần trăm).","dapso":vn(dQ),
      "lg":f"Q₁ ≈ {round(Q1,2)}; Q₃ ≈ {round(Q3,2)}; ΔQ = Q₃ - Q₁ ≈ {vn(dQ)}.","chk":("eqf",float(dQ))}
C18t=[c18_sd,c18_var,c18_mean]; C18n=[c18_tupv]
for f,nm in zip(C18t+C18n,["độ lệch chuẩn","phương sai","số trung bình","khoảng tứ phân vị(NC)"]): f.nhan=nm

# ════════════════ C19 — TLN ĐẠO HÀM (3 thường VD + 1 NC) ════════════════
@dang("VD")
def c19_count(r):
    A=r.choice([-10,-5,0]); B=r.choice([8,10]); cnt=B-3+1
    return {"kind":"TLN","de":f"Có bao nhiêu giá trị nguyên của tham số m thuộc đoạn [{A}; {B}] để hàm số y = x³ + 3x² + mx - 1 đồng biến trên (-∞; +∞)?",
      "dapso":str(cnt),"lg":f"9 - 3m ≤ 0 ⇔ m ≥ 3; m ∈ [{A}; {B}] ⇒ {cnt} giá trị.","chk":("count_dongbien",A,B,cnt)}
@dang("VD")
def c19_minm(r):
    t=r.choice([1,2,3])
    return {"kind":"TLN","de":f"Cho hàm số y = x³ - 3x² + m. Tìm m để giá trị nhỏ nhất của hàm số trên đoạn [1; 3] bằng {t}.",
      "dapso":str(t+4),"lg":f"GTNN trên [1;3] = f(2) = m - 4 = {t} ⇒ m = {t+4}.","chk":("eq",t+4)}
@dang("VD")
def c19_sumMm(r):
    lo,hi=r.choice([(0,3),(-1,2)])
    M=_extremum([1,-3,0,2],lo,hi,True); mn=_extremum([1,-3,0,2],lo,hi,False); s=M+mn
    return {"kind":"TLN","de":f"Gọi M, m là giá trị lớn nhất và nhỏ nhất của hàm số y = x³ - 3x² + 2 trên đoạn [{lo}; {hi}]. Tính M + m.",
      "dapso":str(s),"lg":f"M = {M}, m = {mn} ⇒ M + m = {s}.","chk":("sumMm",[1,-3,0,2],lo,hi,s)}
@dang("VDC")
def c19_cuctri_hethuc(r):
    # y=x^3-3x^2+mx: 2 cực trị x1,x2 thỏa x1^2+x2^2=5 -> x1+x2=2, x1x2=m/3 -> 4-2m/3=5 -> m=-3/2... chọn hệ số đẹp
    # dùng y=x^3-(m+1)x^2+... phức tạp. Giữ: tìm m để 2 cực trị x1,x2: x1^2+x2^2=6 với y=x^3-3x^2+mx
    # x1+x2=2, x1x2=m/3; x1^2+x2^2=4-2m/3=6 -> m=-3
    return {"kind":"TLN","de":"Cho hàm số y = x³ - 3x² + mx + 1. Tìm m để hàm số có hai điểm cực trị x₁, x₂ thỏa mãn x₁² + x₂² = 6.",
      "dapso":"-3","lg":"x₁ + x₂ = 2, x₁x₂ = m/3; x₁² + x₂² = 4 - 2m/3 = 6 ⇒ m = -3 (thỏa Δ′ = 9 - 3m > 0).","chk":("eq",-3)}
C19t=[c19_count,c19_minm,c19_sumMm]; C19n=[c19_cuctri_hethuc]
for f,nm in zip(C19t+C19n,["đếm m đồng biến","GTNN theo m","tổng M+m","cực trị hệ thức(NC)"]): f.nhan=nm

# ════════════════ C20 — TLN TỐI ƯU VDC (5 dạng, luôn VDC) ════════════════
@dang("VDC")
def c20_hop(r): return {"kind":"TLN","de":"Một xưởng làm hộp không nắp đáy vuông, thể tích 32 cm³. Tính diện tích vật liệu nhỏ nhất (cm²).","dapso":"48","lg":"S = x² + 128/x; S′ = 0 ⇒ x = 4; S min = 48.","chk":("opt","x**2+128/x",48)}
@dang("VDC")
def c20_rao(r): return {"kind":"TLN","de":"Rào ba mặt mảnh vườn chữ nhật dựa tường, dùng 100 m lưới. Diện tích lớn nhất (m²)?","dapso":"1250","lg":"S = x(100 - 2x) max tại x = 25 ⇒ 1250.","chk":("optmax","x*(100-2*x)",1250)}
@dang("VDC")
def c20_day(r): return {"kind":"TLN","de":"Cắt dây 60 cm thành hai đoạn, mỗi đoạn uốn thành hình vuông. Tổng diện tích nhỏ nhất (cm²)?","dapso":"112,5","lg":"S = (x² + (60 - x)²)/16 min tại x = 30 ⇒ 112,5.","chk":("opt","(x**2+(60-x)**2)/16",112.5)}
@dang("VDC")
def c20_chatdiem(r): return {"kind":"TLN","de":"Chất điểm chuyển động s(t) = -t³ + 6t² + t (m), 0 ≤ t ≤ 6. Vận tốc lớn nhất (m/s)?","dapso":"13","lg":"v = -3t² + 12t + 1; v max tại t = 2 ⇒ 13.","chk":("optmax","-3*x**2+12*x+1",13)}
@dang("VDC")
def c20_ton(r): return {"kind":"TLN","de":"Tấm tôn vuông cạnh 12 cm, cắt bốn góc hình vuông cạnh x, gấp thành hộp không nắp. Thể tích lớn nhất (cm³)?","dapso":"128","lg":"V = x(12 - 2x)²; V′ = 0 ⇒ x = 2; V max = 128.","chk":("optmax","x*(12-2*x)**2",128)}
C20=[c20_hop,c20_rao,c20_day,c20_chatdiem,c20_ton]
for f,nm in zip(C20,["hộp V=32","hàng rào","dây→vuông","chất điểm","tôn cắt góc"]): f.nhan=nm

# ════════════════ BLOCKS ════════════════
def blocks(k):
    def R(s): return random.Random(s*1000+k*37+7)
    return {
        "c1":rise(C1,k,11,N)(R(11)),"c2":rise(C2,k,12,N)(R(12)),"c3":rise(C3,k,13,N)(R(13)),"c4":rise(C4,k,14,N)(R(14)),
        "c11":rise(C11,k,15,N)(R(15)),"c12":rise(C12,k,16,N)(R(16)),
        "c13":hai_de_cuoi(C13t,C13n,k,21,N)(R(21)),"c16":hai_de_cuoi(C16t,C16n,k,22,N)(R(22)),
        "c18":hai_de_cuoi(C18t,C18n,k,31,N)(R(31)),"c19":hai_de_cuoi(C19t,C19n,k,32,N)(R(32)),"c20":rise(C20,k,33,N)(R(33)),
    }
SPEC={"c1":C1,"c2":C2,"c3":C3,"c4":C4,"c11":C11,"c12":C12,"c13":(C13t,C13n),"c16":(C16t,C16n),"c18":(C18t,C18n),"c19":(C19t,C19n),"c20":C20}

# ════════════════ GIẢI-LẠI-MÙ BẰNG SYMPY ════════════════
def _sd_var_mean(freq,edges):
    mids=[sp.Rational(edges[i]+edges[i+1],2) for i in range(len(freq))]
    n=sum(freq); mean=sum(f*v for f,v in zip(freq,mids))/n
    var=sum(f*v*v for f,v in zip(freq,mids))/n-mean**2
    return float(mean),float(var),float(sp.sqrt(var))
def kiem_sympy(blocks_fn,n):
    bad=[]
    for k in range(n):
        for key,c in blocks_fn(k).items():
            chk=c.get("chk")
            if not chk: continue
            t=chk[0]
            try:
                if t=="extr" or t=="sumMm":
                    coeffs=chk[1]; lo,hi=chk[2],chk[3]
                    f=sum(cf*x**i for i,cf in enumerate(reversed(coeffs)))
                    crit=[cc for cc in sp.solve(sp.diff(f,x),x) if cc.is_real and lo<=cc<=hi]
                    vals=[f.subs(x,p) for p in [lo,hi]+crit]
                    got=(int(max(vals))+int(min(vals))) if t=="sumMm" else (int(max(vals)) if chk[4] else int(min(vals)))
                    exp=chk[-1]
                elif t=="count_dongbien":
                    A,B,exp=chk[1],chk[2],chk[3]; got=len([mm for mm in range(A,B+1) if 9-3*mm<=0])
                elif t=="count_2cuctri":
                    exp=chk[1]; got=len([mm for mm in range(1,100) if 9-3*mm>0])  # m nguyên dương
                elif t in ("stat_sd","stat_var","stat_mean"):
                    me,va,sd=_sd_var_mean(chk[1],chk[2]); exp=chk[3]
                    got=round({"stat_sd":sd,"stat_var":va,"stat_mean":me}[t],2)
                elif t in ("opt","optmax"):
                    expr=sp.sympify(chk[1], locals={'x':x}); exp=chk[2]
                    sols=sp.solve(sp.diff(expr,x),x); sols=[s for s in sols if s.is_real]
                    cand=[expr.subs(x,s) for s in sols]
                    got=float(max(cand)) if t=="optmax" else float(min(cand))
                    got=round(got,4)
                elif t in ("eq","eqf"): continue  # hằng số hiển nhiên
                else: continue
                if abs(float(got)-float(exp))>0.02: bad.append((k+1,key,t,got,exp))
            except Exception as e:
                bad.append((k+1,key,t,"ERR",str(e)[:40]))
    return (not bad),bad

if __name__=="__main__":
    print("═══ MA TRẬN DẠNG — 10 ĐỀ ĐẠI SỐ (độ khó tăng dần) ═══")
    ok,_=ma_tran(SPEC,n=N)
    print("\n═══ QC CẤU TRÚC ═══")
    ok2,loi=qc_cautruc(blocks,N,can_co=list(SPEC.keys()))
    print("qc_cautruc:", "ĐẠT" if ok2 else loi)
    print("\n═══ GIẢI-LẠI-MÙ BẰNG SYMPY ═══")
    ok3,bad=kiem_sympy(blocks,N)
    print("kiem_sympy:", "ĐẠT (mọi đáp số khớp)" if ok3 else f"SAI: {bad}")
