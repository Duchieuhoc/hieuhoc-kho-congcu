#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa12_ch06.py — Hóa học 12 (KNTT) Chương 6. Đại cương về kim loại
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • lien_ket_kim_loai : mạng ion dương "+" + electron tự do (SGK Hình 18.1);
#                           bien_dang=True — trước/sau khi chịu lực, các lớp trượt (Hình 19.1);
#                           dien_truong=True — electron chuyển về cực dương (Hình 19.2)
#     • an_mon_dien_hoa   : sơ đồ ăn mòn điện hoá vật bằng gang/thép (Hình 22.3): anode Fe, cathode C,
#                           lớp dung dịch điện li, dòng electron trong vật, bán phản ứng
#     • o_mang_tinh_the   : ô mạng lập phương tâm khối / tâm mặt / lục phương (Em có biết B18)
#   Hạ tầng: hinh_hoa11_chung._xuat / _nhan / _loi.
#   [40u ĐỀ XUẤT · nối 40t d1b4340] Ông Bụt (Hóa THPT) 2026-12-09.
#   ADDITIVE — module riêng.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _nhan, _loi

LOP_MODULE = [12]
CUA_RENDER = {'lien_ket_kim_loai', 'an_mon_dien_hoa', 'o_mang_tinh_the'}

def _ion(x, y, r=0.26):
    return (f"\\shade[ball color=yellow!70!orange] ({x:.2f},{y:.2f}) circle ({r});"
            f"\\node[font=\\small\\bfseries] at ({x:.2f},{y:.2f}) {{$+$}};")


def _e(x, y):
    return f"\\fill[green!45!black] ({x:.2f},{y:.2f}) circle (0.065);"


def _luoi(hang, cot, x0=0.0, y0=0.0, d=0.85, lech=None, mui_ten_e=False):
    """Lưới ion; lech: list độ lệch ngang từng hàng (biến dạng). Electron ở giữa các ô."""
    b = []
    lech = lech or [0.0] * hang
    for i in range(hang):
        for j in range(cot):
            b.append(_ion(x0 + j * d + lech[i], y0 + i * d))
    k = 0
    for i in range(hang):
        for j in range(cot):
            for (ax, ay) in ((0.5, 0.5), (0.5, 0.0), (0.0, 0.5)):
                if (i * 7 + j * 3 + int(ax * 2) + int(ay * 4)) % 3 == 0:
                    continue
                x = x0 + (j + ax) * d + lech[i] + (0.08 if k % 2 else -0.06)
                y = y0 + (i + ay) * d + (0.06 if k % 3 == 0 else -0.04)
                if (ay == 0.5 and i == hang - 1) or (ax == 0.5 and j == cot - 1):
                    continue
                b.append(_e(x, y))
                if mui_ten_e:
                    b.append(f"\\draw[-{{Stealth[length=3pt]}},green!40!black,line width=0.5pt] ({x + 0.08:.2f},{y:.2f}) -- ({x + 0.3:.2f},{y:.2f});")
                k += 1
    return b


def lien_ket_kim_loai(hang=4, cot=4, nhan=True, bien_dang=False, dien_truong=False,
                      out='hoa12_lkKimLoai', tra_bytes=False):
    """Liên kết kim loại: ion dương (cầu vàng có '+') ở nút mạng, electron tự do (chấm xanh lục) xen giữa.
       nhan=True: chú thích 'Ion kim loại', 'Electron'.
       bien_dang=True: hai khối — trái chịu 'Lực tác động' (3 mũi tên), mũi tên sang phải, phải là các lớp
       ion trượt lệch thành bậc nhưng vẫn liền khối (tính dẻo, SGK Hình 19.1).
       dien_truong=True: hai bản cực (trái '−', phải '+'), mỗi electron có mũi tên nhỏ về cực dương
       (tính dẫn điện, SGK Hình 19.2). PHANH: 2 ≤ hang, cot ≤ 6; không bật cả bien_dang và dien_truong."""
    ham = 'lien_ket_kim_loai'
    if not (2 <= hang <= 6 and 2 <= cot <= 6):
        _loi(ham, "hang, cot trong 2…6.")
    if bien_dang and dien_truong:
        _loi(ham, "chỉ bật một trong bien_dang / dien_truong.")
    d = 0.85
    b = [r'\begin{tikzpicture}[line join=round]']
    if bien_dang:
        W, H = (cot - 1) * d, (hang - 1) * d
        b.append(f"\\fill[yellow!12,rounded corners=3pt] (-0.45,-0.45) rectangle ({W + 0.45:.2f},{H + 0.45:.2f});")
        b += _luoi(hang, cot, d=d)
        for i in range(3):
            y = H * (i + 0.5) / 3
            b.append(f"\\draw[-{{Stealth[length=7pt]}},line width=1.6pt,green!55!black] (-1.5,{y:.2f}) -- (-0.55,{y:.2f});")
        b.append(f"\\node[font=\\small,anchor=east,text=green!35!black,align=center] at (-1.55,{H / 2:.2f}) {{Lực\\\\tác động}};")
        b.append(f"\\draw[-{{Stealth[length=8pt]}},line width=1.4pt] ({W + 0.75:.2f},{H / 2:.2f}) -- ({W + 1.75:.2f},{H / 2:.2f});")
        x0 = W + 2.4
        lech = [0.0 if i < hang // 2 else 0.55 * d for i in range(hang)]
        for i in range(hang):
            b.append(f"\\fill[yellow!12] ({x0 - 0.45 + lech[i]:.2f},{i * d - 0.43:.2f}) rectangle ({x0 + W + 0.45 + lech[i]:.2f},{i * d + 0.43:.2f});")
        b += _luoi(hang, cot, x0=x0, d=d, lech=lech)
        xl = x0 + W + 0.45 + max(lech)
    elif dien_truong:
        W, H = (cot - 1) * d, (hang - 1) * d
        b += _luoi(hang, cot, d=d, mui_ten_e=True)
        for xp, dau in ((-0.75, '$-$'), (W + 0.75, '$+$')):
            b.append(f"\\fill[blue!45] ({xp - 0.12:.2f},-0.5) rectangle ({xp + 0.12:.2f},{H + 0.5:.2f});")
            b.append(f"\\node[font=\\Large\\bfseries] at ({xp:.2f},{H + 0.85:.2f}) {{{dau}}};")
        xl = W + 1.0
    else:
        W, H = (cot - 1) * d, (hang - 1) * d
        b += _luoi(hang, cot, d=d)
        xl = W + 0.4
    if nhan:
        yI = (hang - 1) * d
        if dien_truong:
            xI, xE, xt = (cot - 1) * d, (cot - 1.5) * d + 0.08, (cot - 1) * d + 1.4
        elif bien_dang:
            xI, xE, xt = xl - 0.45, xl - 0.45 - 0.5 * d + 0.08, xl + 0.4
        else:
            xI, xE, xt = (cot - 1) * d, (cot - 1.5) * d + 0.08, (cot - 1) * d + 0.9
        yE = (hang - 1) * d - 0.5 * d + 0.06 if not dien_truong else (hang - 1) * d - 0.5 * d + 0.06
        b.append(f"\\draw[thin] ({xI:.2f},{yI:.2f}) -- ({xt:.2f},{yI + 0.35:.2f}) node[anchor=west,font=\\small] {{Ion kim loại}};")
        b.append(f"\\fill[green!45!black] ({xE:.2f},{yE:.2f}) circle (0.065);")
        b.append(f"\\draw[thin] ({xE:.2f},{yE:.2f}) -- ({xt:.2f},{yE - 0.3:.2f}) node[anchor=west,font=\\small] {{Electron}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  ĂN MÒN ĐIỆN HOÁ
# ═══════════════════════════════════════════════════════════════════
def an_mon_dien_hoa(vat='Vật bằng gang', anode='Fe', cathode='C', ban_phan_ung=True, dung_dich='Lớp dung dịch điện li',
                    out='hoa12_anMonDienHoa', tra_bytes=False):
    """Sơ đồ ăn mòn điện hoá (SGK Hình 22.3): khối xám 'vat'; trên mặt khối ô cathode (trái, ⊕) và ô anode
       (phải, ⊖); lớp dung dịch điện li xanh nhạt phủ trên; mũi tên cong TRONG vật từ anode sang cathode
       (dòng electron); ban_phan_ung=True: '½O₂ + H₂O + 2e → 2OH⁻' trên cathode, 'anode²⁺' + mũi tên lên.
       Dùng lại: thép (Fe–C), sắt tây xây xát (anode 'Fe', cathode 'Sn'), tôn (anode 'Zn', cathode 'Fe').
       PHANH: anode ≠ cathode; nếu cả hai là kim loại trong Bảng 15.1 thì anode phải có E° nhỏ hơn."""
    ham = 'an_mon_dien_hoa'
    from hinh_hoa12_ch05 import E0, ION
    if anode == cathode:
        _loi(ham, "anode và cathode phải khác nhau.")
    if anode in E0 and cathode in E0 and E0[anode] >= E0[cathode]:
        _loi(ham, f"anode ({anode}) phải có E° nhỏ hơn cathode ({cathode}) — kim loại mạnh hơn bị ăn mòn.")
    W = 7.0
    b = [r'\begin{tikzpicture}[line join=round]']
    b.append(f"\\fill[cyan!12] (0,1.0) rectangle ({W:.2f},2.6);\\draw[cyan!50!black,line width=0.4pt] (0,2.6) -- ({W:.2f},2.6);")
    b.append(f"\\node[font=\\small,anchor=north west,text=cyan!30!black] at (0.1,2.58) {{{_nhan(dung_dich)}}};")
    b.append(f"\\fill[gray!45] (0,-0.8) rectangle ({W:.2f},1.0);\\draw[line width=0.6pt] (0,-0.8) rectangle ({W:.2f},1.0);")
    b.append(f"\\node[font=\\small] at ({W / 2:.2f},-0.6) {{{_nhan(vat)}}};")
    xc, xa = 1.8, 5.2
    for x, ten, dau, mau in ((xc, cathode, r'$+$', 'gray!80!black'), (xa, anode, r'$-$', 'gray!25')):
        b.append(f"\\fill[{mau}] ({x - 0.5:.2f},0.55) rectangle ({x + 0.5:.2f},1.0);\\draw ({x - 0.5:.2f},0.55) rectangle ({x + 0.5:.2f},1.0);")
        b.append(f"\\node[font=\\small\\bfseries,text={'white' if mau.startswith('gray!80') else 'black'}] at ({x:.2f},0.78) {{{_nhan(ten)}}};")
        b.append(f"\\draw[line width=0.5pt] ({x:.2f},0.25) circle (0.16);\\node[font=\\scriptsize\\bfseries] at ({x:.2f},0.25) {{{dau}}};")
    b.append(f"\\draw[-{{Stealth[length=7pt]}},line width=1.1pt,blue!70!black] ({xa - 0.35:.2f},0.2) .. controls ({(xa + xc) / 2:.2f},-0.15) .. ({xc + 0.35:.2f},0.2);")
    b.append(f"\\node[font=\\scriptsize,text=blue!70!black] at ({(xa + xc) / 2:.2f},0.2) {{e}};")
    if ban_phan_ung:
        b.append(f"\\node[font=\\small,anchor=south] at ({xc:.2f},1.25) {{$\\frac{{1}}{{2}}\\mathrm{{O_2}}$ + $\\mathrm{{H_2O}}$ + 2e $\\rightarrow$ 2$\\mathrm{{OH^{{-}}}}$}};")
        ion = ION.get(anode, anode + 'ⁿ⁺')
        b.append(f"\\draw[-{{Stealth[length=6pt]}},line width=1pt] ({xa:.2f},1.1) -- ({xa:.2f},1.8);")
        b.append(f"\\node[font=\\small,anchor=south] at ({xa:.2f},1.82) {{{_nhan(ion)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  Ô MẠNG TINH THỂ (Em có biết)
# ═══════════════════════════════════════════════════════════════════
def _P(x, y, z, s=1.6, kieu='xien'):
    # phối cảnh xiên: z sâu; 'tren' — nhìn chếch từ trên (đáy lục giác dẹt)
    if kieu == 'tren':
        return (x * s, y * s + 0.38 * z * s)
    return (x * s + 0.45 * z * s, y * s + 0.3 * z * s)


def o_mang_tinh_the(kieu='lptk', nhan=True, out='hoa12_oMang', tra_bytes=False):
    """Ô mạng tinh thể kim loại (Em có biết B18): 'lptk' lập phương tâm khối (8 đỉnh + 1 tâm),
       'lptm' lập phương tâm mặt (8 đỉnh + 6 tâm mặt), 'luc_phuong' lăng trụ lục giác (12 đỉnh + 2 tâm
       đáy + 3 nguyên tử giữa). Cầu xanh, cạnh xám (cạnh khuất nét đứt). nhan=True: tên kiểu dưới hình.
       Chỉ dùng ③/⑤ (cờ: không tính toán ô mạng ở ④)."""
    ham = 'o_mang_tinh_the'
    if kieu not in ('lptk', 'lptm', 'luc_phuong'):
        _loi(ham, "kieu phải 'lptk' | 'lptm' | 'luc_phuong'.")
    b = [r'\begin{tikzpicture}[line join=round]']
    cau = []
    _P_cu = None
    if kieu in ('lptk', 'lptm'):
        V = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
        E = [(a, c) for a in V for c in V if a < c and sum(abs(a[i] - c[i]) for i in range(3)) == 1]
        for a, c in E:
            khuat = (a == (0, 0, 1) or c == (0, 0, 1))
            pa, pc = _P(*a), _P(*c)
            b.append(f"\\draw[gray!70,line width=0.8pt{',dashed' if khuat else ''}] ({pa[0]:.2f},{pa[1]:.2f}) -- ({pc[0]:.2f},{pc[1]:.2f});")
        cau = list(V)
        if kieu == 'lptk':
            cau.append((0.5, 0.5, 0.5))
            for a in V:
                pa, pc = _P(*a), _P(0.5, 0.5, 0.5)
                b.append(f"\\draw[gray!50,line width=0.5pt,dotted] ({pa[0]:.2f},{pa[1]:.2f}) -- ({pc[0]:.2f},{pc[1]:.2f});")
        else:
            cau += [(0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5)]
        ten = {'lptk': 'Lập phương tâm khối', 'lptm': 'Lập phương tâm mặt'}[kieu]
        r = 0.2 if kieu == 'lptk' else 0.17
    else:
        PT = lambda x, y, z: _P(x, y, z, kieu='tren')
        hx = [(math.cos(math.radians(60 * k)) * 0.8, math.sin(math.radians(60 * k)) * 0.8) for k in range(6)]
        day = [(x, 0, z) for x, z in hx]
        tren = [(x, 1.4, z) for x, z in hx]
        for L in (day, tren):
            for k in range(6):
                a, c = L[k], L[(k + 1) % 6]
                khuat = L is day and (a[2] + c[2]) / 2 > 0.3
                pa, pc = PT(*a), PT(*c)
                b.append(f"\\draw[gray!70,line width=0.8pt{',dashed' if khuat else ''}] ({pa[0]:.2f},{pa[1]:.2f}) -- ({pc[0]:.2f},{pc[1]:.2f});")
        for k in range(6):
            pa, pc = PT(*day[k]), PT(*tren[k])
            khuat = day[k][2] > 0.3
            b.append(f"\\draw[gray!70,line width=0.8pt{',dashed' if khuat else ''}] ({pa[0]:.2f},{pa[1]:.2f}) -- ({pc[0]:.2f},{pc[1]:.2f});")
        cau = day + tren + [(0, 0, 0), (0, 1.4, 0)]
        for k in (0, 2, 4):
            x = (hx[k][0] + hx[(k + 1) % 6][0]) / 3
            z = (hx[k][1] + hx[(k + 1) % 6][1]) / 3
            cau.append((x, 0.7, z))
        ten = 'Lục phương'
        r = 0.15
        _P_cu = PT
    cau.sort(key=lambda p: -p[2])
    proj = _P_cu if kieu == 'luc_phuong' else _P
    for p in cau:
        q = proj(*p)
        b.append(f"\\shade[ball color=cyan!70!blue] ({q[0]:.2f},{q[1]:.2f}) circle ({r});")
    if nhan:
        b.append(f"\\node[font=\\small,anchor=north] at ({0.0 if kieu == 'luc_phuong' else 1.2},-0.55) {{{ten}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)
