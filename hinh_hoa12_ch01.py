#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa12_ch01.py — Hóa học 12 (KNTT) Chương 1. Ester – Lipid (xà phòng, chất giặt rửa)
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • dau_duoi           : sơ đồ "đuôi kị nước – đầu ưa nước" (ô vàng R + vòng xanh nhóm ion):
#                            carboxylate (xà phòng) · sulfonate · sulfate (SGK Hình 2.1)
#     • cong_thuc_dau_duoi : công thức khung xà phòng / chất giặt rửa có khung nét đứt đỏ "đuôi kị nước"
#                            và xanh "đầu ưa nước" (SGK Hình 2.2)
#     • co_che_giat_rua    : 4 khung (a)→(d) cơ chế giặt rửa: phân tử xà phòng cắm đuôi vào vết dầu mỡ,
#                            kéo vết bẩn thành giọt, tách khỏi vật liệu (SGK Hình 2.3); chọn khung
#   Hạ tầng: hinh_hoa11_chung._xuat / _loi / _khung_ve.
#   [40u ĐỀ XUẤT · nối 40t d1b4340] Ông Bụt (Hóa THPT) 2026-12-09.
#   ADDITIVE — module riêng.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _loi, _khung_ve

LOP_MODULE = [12]
CUA_RENDER = {'dau_duoi', 'cong_thuc_dau_duoi', 'co_che_giat_rua'}

_CAM = 'orange!85!black'
_XANH = 'blue!70!black'


def _sd_dau(kieu, x0, y0, nhan):
    """Một sơ đồ đầu–đuôi tại (x0, y0) = tâm ô R."""
    b = [f"\\node[draw=orange!70!black,fill=yellow!55,minimum width=1.3cm,minimum height=0.8cm,font=\\Large] (R) at ({x0},{y0}) {{R}};"]
    xc = x0 + 2.55
    b.append(f"\\draw[line width=1.3pt] (R.east) -- ({xc - 1.15:.2f},{y0});")
    b.append(f"\\fill[cyan!15] ({xc:.2f},{y0}) circle (1.15);")
    b.append(f"\\draw[cyan!60!blue,line width=0.6pt] ({xc:.2f},{y0}) circle (1.15);")
    dong = {
        'carboxylate': (r'$\mathrm{C}$', [('x', r'$\mathrm{O}$', 'xuong')], r'$\mathrm{\overset{-}{O}\,\overset{+}{Na}}$'),
        'sulfonate': (r'$\mathrm{S}$', [('x', r'$\mathrm{O}$', 'len'), ('x', r'$\mathrm{O}$', 'xuong')], r'$\mathrm{\overset{-}{O}\,\overset{+}{Na}}$'),
        'sulfate': (r'$\mathrm{S}$', [('x', r'$\mathrm{O}$', 'len'), ('x', r'$\mathrm{O}$', 'xuong')], r'$\mathrm{\overset{-}{O}\,\overset{+}{Na}}$'),
    }[kieu]
    tam, doi, ion = dong
    xs = xc - 0.55 if kieu != 'sulfate' else xc - 0.15
    if kieu == 'sulfate':
        b.append(f"\\node[inner sep=1pt] (Ob) at ({xc - 0.75:.2f},{y0}) {{$\\mathrm{{O}}$}};")
        b.append(f"\\draw[line width=0.7pt] ({xc - 1.15:.2f},{y0}) -- (Ob.west);")
        b.append(f"\\node[inner sep=1pt] (T) at ({xs:.2f},{y0}) {{{tam}}};")
        b.append(f"\\draw[line width=0.7pt] (Ob.east) -- (T.west);")
    else:
        b.append(f"\\node[inner sep=1pt] (T) at ({xs:.2f},{y0}) {{{tam}}};")
        b.append(f"\\draw[line width=0.7pt] ({xc - 1.15:.2f},{y0}) -- (T.west);")
    for _, o, h in doi:
        dy = 0.62 if h == 'len' else -0.62
        b.append(f"\\node[inner sep=1pt] (O{h}) at ({xs:.2f},{y0 + dy:.2f}) {{{o}}};")
        b.append(f"\\draw[line width=0.7pt,double distance=1.6pt] (T.{'north' if h == 'len' else 'south'}) -- (O{h});")
    b.append(f"\\node[inner sep=1pt,anchor=west] (I) at ({xs + 0.4:.2f},{y0 + 0.08:.2f}) {{{ion}}};")
    b.append(f"\\draw[line width=0.7pt] (T.east) -- ([yshift=-0.08cm]I.west);")
    if nhan:
        b.append(f"\\node[text={_CAM},font=\\small,align=center,anchor=east] at ({x0 - 0.8:.2f},{y0}) {{Phần không phân cực\\\\(kị nước)}};")
        b.append(f"\\node[text={_XANH},font=\\small,align=center,anchor=west] at ({xc + 1.3:.2f},{y0}) {{Phần phân cực\\\\(ưa nước)}};")
    return b


def dau_duoi(kieu='carboxylate', nhan=True, tieu_de=True, out='hoa12_dauDuoi', tra_bytes=False):
    """Sơ đồ cấu tạo chung chất hoạt động bề mặt (SGK Hình 2.1): ô vàng 'R' (gốc hydrocarbon, kị nước) nối
    vòng tròn xanh chứa nhóm ion (ưa nước).

    kieu: 'carboxylate' (xà phòng R–COO⁻Na⁺) | 'sulfonate' (R–SO₃⁻Na⁺, S gắn trực tiếp R) |
          'sulfate' (R–O–SO₃⁻Na⁺) | 'tat_ca' (cả ba: trái xà phòng; phải hai chất giặt rửa tổng hợp).
    nhan: nhãn 'Phần không phân cực (kị nước)' (cam) / 'Phần phân cực (ưa nước)' (xanh).
    tieu_de: (khi 'tat_ca') tiêu đề 'Xà phòng' / 'Chất giặt rửa tổng hợp'.
    PHANH: kieu ngoài danh sách."""
    ham = 'dau_duoi'
    if kieu not in ('carboxylate', 'sulfonate', 'sulfate', 'tat_ca'):
        _loi(ham, "kieu ∈ {'carboxylate','sulfonate','sulfate','tat_ca'}.")
    b = [r'\begin{tikzpicture}']
    if kieu != 'tat_ca':
        b += _sd_dau(kieu, 0, 0, nhan)
    else:
        b.append(r'\begin{scope}')
        b += _sd_dau('carboxylate', 0, 0, nhan)
        b.append(r'\end{scope}')
        for kk, y in (('sulfonate', 1.5), ('sulfate', -1.5)):
            b.append(r'\begin{scope}[xshift=10.6cm]')
            b += _sd_dau(kk, 0, y, nhan)     # tên nút dùng lại được: TikZ ghi đè, mỗi sơ đồ dùng ngay
            b.append(r'\end{scope}')
        if tieu_de:
            b.append(r"\node[font=\bfseries] at (2.55,1.5) {Xà phòng};")
            b.append(r"\node[font=\bfseries] at (13.15,2.95) {Chất giặt rửa tổng hợp};")
    b.append(r'\end{tikzpicture}')
    body = '\n'.join(b)
    return _xuat(body, out, tra_bytes, ham=ham)


_CT_HDBM = {
    'xa_phong': ('CCCCCCCCCCCCCCCCCC(=O)[O-]', 17),       # sodium stearate
    'chat_giat_rua': ('CCCCCCCCCCCCc1ccc(cc1)S(=O)(=O)[O-]', 18),   # sodium dodecylbenzenesulfonate
}


def cong_thuc_dau_duoi(chat='xa_phong', nhan=True, out='hoa12_ctDauDuoi', tra_bytes=False):
    """Công thức khung chất hoạt động bề mặt + khung nét đứt (SGK Hình 2.2).

    chat: 'xa_phong' (sodium stearate C₁₇H₃₅COONa) | 'chat_giat_rua' (sodium dodecylbenzenesulfonate
          C₁₂H₂₅–C₆H₄–SO₃Na). Khung đỏ nét đứt bao phần gốc hydrocarbon (kể cả vòng benzene) — chữ đỏ
          'đuôi kị nước'; khung xanh nét đứt bao nhóm ion — chữ xanh 'đầu ưa nước'. Na⁺ ghi cạnh O⁻.
    PHANH: chat ngoài danh sách."""
    ham = 'cong_thuc_dau_duoi'
    if chat not in _CT_HDBM:
        _loi(ham, "chat ∈ {'xa_phong','chat_giat_rua'}.")
    smi, n_duoi = _CT_HDBM[chat]
    b, P, cx0, ys, dem = _khung_ve(smi, 'khung', None, True, False, None, None, ham)
    duoi = [P[i] for i in range(n_duoi) if i in P]
    dau = [P[i] for i in P if i >= n_duoi] or [P[n_duoi - 1]]
    if chat == 'xa_phong':
        dau = [P[n_duoi]]
        duoi = [P[i] for i in range(n_duoi)]
    io = max(i for i in P)                # O⁻ là nguyên tử cuối
    b.append(f"\\node[anchor=west,inner sep=0.5pt] at ([xshift=-2.5pt]a{io}.east) {{$\\mathrm{{Na^{{+}}}}$}};")

    def khung(pts, mau, dx0, dx1, dy0, dy1):
        x0 = min(p[0] for p in pts) - dx0
        x1 = max(p[0] for p in pts) + dx1
        y0 = min(p[1] for p in pts) - dy0
        y1 = max(p[1] for p in pts) + dy1
        b.append(f"\\draw[{mau},dashed,line width=0.8pt] ({x0:.2f},{y0:.2f}) rectangle ({x1:.2f},{y1:.2f});")
        return x0, x1, y0, y1
    if chat == 'xa_phong':
        t = khung(duoi, 'red!80!black', 0.2, -0.05, 0.3, 0.3)
        h = khung(dau, 'blue!70!black', 0.42, 1.45, 0.4, 0.4)
    else:
        t = khung(duoi, 'red!80!black', 0.2, 0.12, 0.3, 0.3)
        h = khung(dau, 'blue!70!black', 0.35, 0.95, 0.4, 0.4)
    if nhan:
        b.append(f"\\node[anchor=north,text=red!80!black,font=\\small] at ({(t[0] + t[1]) / 2:.2f},{t[2] - 0.08:.2f}) {{đuôi kị nước}};")
        b.append(f"\\node[anchor=north,text=blue!70!black,font=\\small] at ({(h[0] + h[1]) / 2:.2f},{h[2] - 0.08:.2f}) {{đầu ưa nước}};")
    body = r'\begin{tikzpicture}[line width=0.7pt,line cap=round]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


# ── cơ chế giặt rửa ───────────────────────────────────────────────────
def _pt(x, y, g, dai=0.38):
    """Phân tử xà phòng: đầu (chấm xanh) tại (x,y), đuôi hướng góc g (độ) dài dai."""
    ex, ey = x + dai * math.cos(math.radians(g)), y + dai * math.sin(math.radians(g))
    return (f"\\draw[black!80,line width=0.8pt] ({x:.3f},{y:.3f}) -- ({ex:.3f},{ey:.3f});"
            f"\\fill[blue!65!black] ({x:.3f},{y:.3f}) circle (0.065);")


def _khung_gr(k, x0, buoc, nhan):
    W, Hh = 3.2, 3.0
    b = [f"\\begin{{scope}}[xshift={x0:.2f}cm]",
         f"\\fill[cyan!12] (0,0) rectangle ({W},{Hh});",
         f"\\fill[pink!70!red!35] (0,0) rectangle ({W},0.45);",
         f"\\draw[gray,line width=0.5pt] (0,0) rectangle ({W},{Hh});"]
    dau_mo = 'brown!75!black'
    cx = W / 2
    if buoc == 'a':
        b.append(f"\\fill[{dau_mo}] ({cx - 1.0:.2f},0.45) .. controls ({cx - 0.9:.2f},0.85) and ({cx + 0.9:.2f},0.85) .. ({cx + 1.0:.2f},0.45) -- cycle;")
        for (x, y, g) in ((1.3, 2.25, 0), (2.5, 1.85, 150), (1.7, 1.45, -10), (0.6, 1.35, 30), (0.45, 2.0, -40)):
            b.append(_pt(x, y, g))
        if nhan:
            b.append(f"\\draw[line width=0.4pt] (1.27,2.3) -- (0.65,2.62) node[anchor=south,font=\\tiny,inner sep=1pt] {{Đầu ưa nước}};")
            b.append(f"\\draw[line width=0.4pt] (1.55,2.25) -- (2.3,2.62) node[anchor=south,font=\\tiny,inner sep=1pt] {{Đuôi kị nước}};")
            b.append(f"\\draw[line width=0.4pt] ({cx + 0.6:.2f},0.62) -- ({cx + 0.95:.2f},0.95) node[anchor=south,font=\\tiny,inner sep=1pt,align=center] {{Vết bẩn\\\\dầu mỡ}};")
            b.append(f"\\node[font=\\tiny] at ({cx:.2f},0.2) {{Vật liệu}};")
    elif buoc == 'b':
        rx, ry = 1.0, 0.42
        b.append(f"\\fill[{dau_mo}] ({cx - rx:.2f},0.45) arc (180:0:{rx} and {ry}) -- cycle;")
        for t in range(10, 180, 17):
            a = math.radians(t)
            px, py = cx + rx * math.cos(a), 0.45 + ry * math.sin(a)
            nx, ny = math.cos(a) / rx, math.sin(a) / ry
            L = math.hypot(nx, ny)
            nx, ny = nx / L, ny / L
            hx, hy = px + nx * 0.2, py + ny * 0.2
            b.append(_pt(hx, hy, math.degrees(math.atan2(-ny, -nx))))
        for (x, y, g) in ((0.5, 2.4, -30), (2.6, 2.3, 200)):
            b.append(_pt(x, y, g))
    elif buoc == 'c':
        r, cy = 0.55, 1.45
        b.append(f"\\fill[{dau_mo}] ({cx - 0.25:.2f},0.45) .. controls ({cx - 0.2:.2f},0.75) and ({cx - 0.45:.2f},{cy - 0.4:.2f}) .. "
                 f"({cx - r:.2f},{cy:.2f}) arc (180:-0:{r}) .. controls ({cx + 0.45:.2f},{cy - 0.4:.2f}) and ({cx + 0.2:.2f},0.75) .. ({cx + 0.25:.2f},0.45) -- cycle;")
        for t in range(-30, 211, 24):
            a = math.radians(t)
            hx, hy = cx + (r + 0.2) * math.cos(a), cy + (r + 0.2) * math.sin(a)
            b.append(_pt(hx, hy, t + 180))
    else:  # d
        r, cy = 0.5, 1.75
        b.append(f"\\fill[{dau_mo}] ({cx:.2f},{cy:.2f}) circle ({r});")
        for t in range(0, 360, 30):
            a = math.radians(t)
            hx, hy = cx + (r + 0.2) * math.cos(a), cy + (r + 0.2) * math.sin(a)
            b.append(_pt(hx, hy, t + 180))
    b.append(f"\\node[font=\\small] at ({cx:.2f},-0.3) {{({buoc})}};")
    b.append(r"\end{scope}")
    return b


def co_che_giat_rua(buoc=('a', 'b', 'c', 'd'), nhan=True, out='hoa12_giatRua', tra_bytes=False):
    """Cơ chế giặt rửa (SGK Hình 2.3): các khung xếp ngang nối mũi tên xanh.
    (a) vết dầu mỡ trên vật liệu, phân tử xà phòng (que = đuôi kị nước, chấm xanh = đầu ưa nước) lơ lửng
        — nhãn 'Đầu ưa nước', 'Đuôi kị nước', 'Vết bẩn dầu mỡ', 'Vật liệu' (nhan=True);
    (b) đuôi cắm vào vết bẩn, đầu quay ra nước; (c) vết bẩn bị kéo thành giọt;
    (d) giọt dầu tách khỏi vật liệu, bao quanh bởi phân tử xà phòng.
    buoc: tuple con của ('a','b','c','d') theo thứ tự (VD ('b',) cho một khung trong đề).
    PHANH: khung lạ / lặp / sai thứ tự."""
    ham = 'co_che_giat_rua'
    if isinstance(buoc, str):
        buoc = (buoc,)
    chuan = ('a', 'b', 'c', 'd')
    if not buoc or any(x not in chuan for x in buoc) or list(buoc) != sorted(set(buoc), key=chuan.index):
        _loi(ham, "buoc: tuple con không lặp, đúng thứ tự của ('a','b','c','d').")
    b = [r'\begin{tikzpicture}']
    for k, x in enumerate(buoc):
        b += _khung_gr(k, k * 3.9, x, nhan)
        if k:
            b.append(f"\\draw[-{{Stealth[length=6pt]}},blue!60!cyan,line width=1.6pt] ({k * 3.9 - 0.6:.2f},1.5) -- ({k * 3.9 - 0.1:.2f},1.5);")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)
