#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa12_ch03.py — Hóa học 12 (KNTT) Chương 3. Hợp chất chứa nitrogen
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • mo_hinh_cau_que  : mô hình quả cầu – que (giả 3D, cầu tô bóng CPK: C đen, N xanh lam, O đỏ,
#                          H trắng) cho bộ chất dựng sẵn: ammonia, methylamine, dimethylamine,
#                          ethylamine, aniline (SGK Hình 8.1) — toạ độ 3D tính sẵn
#                          từ hình học chuẩn (không cần RDKit)
#     • chuoi_peptide    : peptide ≤ 4 mắt xích (5 amino acid Bảng 9.1) dạng thu gọn một hàng, gốc R
#                          dựng xuống; mũi tên "Liên kết peptide", ngoặc "Amino acid đầu N/đầu C"
#     • chuoi_hat_peptide: chuỗi hạt amino acid (kí hiệu 3 chữ) + cầu S–S đỏ; preset 'insulin'
#                          (mạch A 21, mạch B 30 — SGK Hình 10.1)
#   Hạ tầng: hinh_hoa11_chung._xuat / _loi / _nhan.
#   [40u ĐỀ XUẤT · nối 40t d1b4340] Ông Bụt (Hóa THPT) 2026-12-09.
#   ADDITIVE — module riêng.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _loi

LOP_MODULE = [12]
CUA_RENDER = {'mo_hinh_cau_que', 'chuoi_peptide', 'chuoi_hat_peptide'}


# ── mô hình quả cầu – que ─────────────────────────────────────────────
def _tu_dien(truc, xoay=0.0):
    """3 hướng tứ diện còn lại khi một liên kết theo 'truc' (vector đơn vị)."""
    ax = truc
    tmp = (0.0, 0.0, 1.0) if abs(ax[2]) < 0.9 else (0.0, 1.0, 0.0)
    e1 = _chuan(_cheo(ax, tmp))
    e2 = _cheo(ax, e1)
    out = []
    for k in range(3):
        f = math.radians(xoay + 120 * k)
        d = [-ax[i] / 3 + 0.9428 * (math.cos(f) * e1[i] + math.sin(f) * e2[i]) for i in range(3)]
        out.append(_chuan(d))
    return out


def _cheo(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _chuan(a):
    L = math.sqrt(sum(t * t for t in a)) or 1.0
    return tuple(t / L for t in a)


def _cong(p, d, L):
    return tuple(p[i] + d[i] * L for i in range(3))


_DL = {('C', 'H'): 1.09, ('N', 'H'): 1.01, ('C', 'N'): 1.47, ('C', 'C'): 1.53, ('Car', 'N'): 1.40}


def _mo_hinh(chat):
    """Trả (danh sách nguyên tử (el,(x,y,z)), liên kết (i,j,bậc))."""
    A, B = [], []

    def them(el, p):
        A.append((el, p))
        return len(A) - 1

    def nhom_CH3(iC, truc_vao, xoay=60.0):
        for d in _tu_dien(truc_vao, xoay):
            B.append((iC, them('H', _cong(A[iC][1], d, 1.09)), 1))

    def N_amin(iN, truc_vao, so_H, them_C=0, xoay=0.0):
        ds = _tu_dien(truc_vao, xoay)       # ds[2] để trống = cặp e chưa liên kết
        con = []
        for k, d in enumerate(ds[:2]):
            if k < them_C:
                iC = them('C', _cong(A[iN][1], d, 1.47))
                B.append((iN, iC, 1))
                nhom_CH3(iC, tuple(-t for t in d))
                con.append(iC)
            else:
                B.append((iN, them('H', _cong(A[iN][1], d, 1.01)), 1))
        return con

    if chat == 'ammonia':
        iN = them('N', (0.0, 0.0, 0.0))
        for d in _tu_dien((0.0, 1.0, 0.0), 30):
            B.append((iN, them('H', _cong((0, 0, 0), d, 1.01)), 1))
    elif chat in ('methylamine', 'dimethylamine', 'trimethylamine', 'ethylamine'):
        iC = them('C', (0.0, 0.0, 0.0))
        iN = them('N', (1.47, 0.0, 0.0))
        B.append((iC, iN, 1))
        if chat == 'ethylamine':
            iC2 = them('C', _cong((0, 0, 0), _tu_dien((1.0, 0, 0), 60)[0], 1.53))
            B.append((iC, iC2, 1))
            for d in _tu_dien((1.0, 0, 0), 60)[1:]:
                B.append((iC, them('H', _cong((0, 0, 0), d, 1.09)), 1))
            v = _chuan(tuple(A[iC][1][i] - A[iC2][1][i] for i in range(3)))
            nhom_CH3(iC2, tuple(-t for t in v) if False else v, 0)
        else:
            nhom_CH3(iC, (1.0, 0.0, 0.0))
        so_C = {'methylamine': 0, 'ethylamine': 0, 'dimethylamine': 1, 'trimethylamine': 2}[chat]
        if chat == 'trimethylamine':
            ds = _tu_dien((-1.0, 0.0, 0.0), 0)
            for d in ds[:2]:
                iCx = them('C', _cong(A[iN][1], d, 1.47))
                B.append((iN, iCx, 1))
                nhom_CH3(iCx, tuple(-t for t in d))
        else:
            N_amin(iN, (-1.0, 0.0, 0.0), 2 - so_C, them_C=so_C)
    elif chat == 'aniline':
        R = 1.39
        vong = []
        for k in range(6):
            f = math.radians(60 * k)
            vong.append(them('C', (R * math.cos(f), R * math.sin(f), 0.0)))
        for k in range(6):
            B.append((vong[k], vong[(k + 1) % 6], 2 if k % 2 == 0 else 1))
        for k in range(1, 6):
            f = math.radians(60 * k)
            B.append((vong[k], them('H', ((R + 1.08) * math.cos(f), (R + 1.08) * math.sin(f), 0.0)), 1))
        iN = them('N', (R + 1.40, 0.0, 0.0))
        B.append((vong[0], iN, 1))
        for s in (1, -1):
            d = _chuan((0.5, 0.82 * s, 0.35))
            B.append((iN, them('H', _cong(A[iN][1], d, 1.01)), 1))
    else:
        return None
    return A, B


_CAU = {'C': (0.34, 'black!75'), 'N': (0.32, 'blue!75!cyan'), 'O': (0.32, 'red!85'), 'H': (0.2, 'white')}
_CHAT_CQ = ('ammonia', 'methylamine', 'dimethylamine', 'ethylamine', 'aniline')


def mo_hinh_cau_que(chat, goc_nhin=(25, 20), nhan=False, ten=None, out='hoa12_cauQue', tra_bytes=False):
    """Mô hình quả cầu – que (giả 3D, cầu tô bóng, que xám; vẽ xa → gần).

    chat: 'ammonia' | 'methylamine' | 'dimethylamine' | 'ethylamine' | 'aniline'
          (N amine hình chóp; aniline vòng benzene phẳng, liên kết đôi xen kẽ vẽ hai que).
    goc_nhin: (xoay quanh trục đứng, ngẩng) độ. nhan: ghi kí hiệu nguyên tố lên cầu nặng.
    ten: chú thích dưới (VD '(a) methylamine'). Màu CPK: C đen, N xanh lam, H trắng.
    PHANH: chat ngoài danh sách (chất khác → xin bổ sung kho, không tự vẽ tay).
    """
    ham = 'mo_hinh_cau_que'
    mh = _mo_hinh(chat) if chat in _CHAT_CQ else None
    if mh is None:
        _loi(ham, f"chat ∈ {_CHAT_CQ} (nhận {chat!r}).")
    A, B = mh
    # tâm
    c = [sum(p[1][i] for p in A) / len(A) for i in range(3)]
    a1, a2 = math.radians(goc_nhin[0]), math.radians(goc_nhin[1])
    S = 0.85

    def chieu(p):
        x, y, z = (p[0] - c[0], p[1] - c[1], p[2] - c[2])
        x, z = x * math.cos(a1) + z * math.sin(a1), -x * math.sin(a1) + z * math.cos(a1)
        y, z = y * math.cos(a2) - z * math.sin(a2), y * math.sin(a2) + z * math.cos(a2)
        return (x * S, y * S, z)
    Q = [chieu(p) for _, p in A]
    vat = []
    for i, (el, _) in enumerate(A):
        vat.append((Q[i][2], 1, i))
    for (i, j, o) in B:
        vat.append(((Q[i][2] + Q[j][2]) / 2 - 0.01, 0, (i, j, o)))
    vat.sort(key=lambda t: t[0])           # z nhỏ = xa (nhìn từ +z)
    b = [r'\begin{tikzpicture}']
    for z, loai, k in vat:
        if loai == 1:
            el = A[k][0]
            r, mau = _CAU[el]
            x, y, _ = Q[k]
            b.append(f"\\shade[ball color={mau}] ({x:.3f},{y:.3f}) circle ({r * S:.3f});")
            b.append(f"\\draw[black!60,line width=0.3pt] ({x:.3f},{y:.3f}) circle ({r * S:.3f});")
            if nhan and el != 'H':
                b.append(f"\\node[font=\\scriptsize\\bfseries,text=white] at ({x:.3f},{y:.3f}) {{{el}}};")
        else:
            i, j, o = k
            (x1, y1, _), (x2, y2, _) = Q[i], Q[j]
            if o == 2:
                dx, dy = x2 - x1, y2 - y1
                L = math.hypot(dx, dy) or 1
                nx, ny = -dy / L * 0.06, dx / L * 0.06
                for s in (1, -1):
                    b.append(f"\\draw[gray!70!black,line width=2.2pt] ({x1 + s * nx:.3f},{y1 + s * ny:.3f}) -- ({x2 + s * nx:.3f},{y2 + s * ny:.3f});")
                    b.append(f"\\draw[gray!25,line width=1.0pt] ({x1 + s * nx:.3f},{y1 + s * ny:.3f}) -- ({x2 + s * nx:.3f},{y2 + s * ny:.3f});")
            else:
                b.append(f"\\draw[gray!70!black,line width=3.6pt] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});")
                b.append(f"\\draw[gray!25,line width=1.6pt] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});")
    if ten:
        ymin = min(q[1] for q in Q) - 0.45
        b.append(f"\\node[anchor=north,font=\\small] at (0,{ymin:.2f}) {{{ten}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)


# ── peptide dạng thu gọn ──────────────────────────────────────────────
_R_AA = {'Gly': None, 'Ala': r'CH$_3$', 'Val': r'CH(CH$_3$)$_2$', 'Lys': r'[CH$_2$]$_4$NH$_2$',
         'Glu': r'[CH$_2$]$_2$COOH'}


def chuoi_peptide(day, nhan_lien_ket=True, nhan_dau=True, out='hoa12_peptide', tra_bytes=False):
    """Peptide dạng công thức thu gọn một hàng: H₂N–CH(R)–CO–NH–…–COOH; gốc R dựng thẳng xuống dưới CH
    (Gly: –CH₂–). nhan_lien_ket: mũi tên 'Liên kết peptide' chỉ từng liên kết –CO–NH– (từ dưới lên).
    nhan_dau: ngoặc trên 'Amino acid đầu N' (mắt xích đầu) và 'Amino acid đầu C' (mắt xích cuối).
    day: 2–4 kí hiệu trong Gly, Ala, Val, Lys, Glu (Bảng 9.1 — cờ CH03 P5, P7).
    PHANH: ngoài 2–4 mắt xích; kí hiệu ngoài 5 amino acid."""
    ham = 'chuoi_peptide'
    if not isinstance(day, (list, tuple)) or not 2 <= len(day) <= 4:
        _loi(ham, "day: 2–4 kí hiệu amino acid (cờ P7: peptide ≤ 4 mắt xích).")
    for a in day:
        if a not in _R_AA:
            _loi(ham, f"{a!r} ngoài 5 amino acid Bảng 9.1 (Gly, Ala, Val, Lys, Glu).")
    b = [r'\begin{tikzpicture}[every node/.style={inner sep=1pt,font=\normalsize}]']
    k = 0
    lenh = []
    tok = []       # (tên node, chữ, vai)
    n = len(day)
    for i, a in enumerate(day):
        if i == 0:
            tok.append(('H$_2$N', 'dau'))
        else:
            tok.append(('NH', 'NH'))
        tok.append(('–', 'noi'))
        tok.append(('CH$_2$' if a == 'Gly' else 'CH', ('CH', i)))
        tok.append(('–', 'noi'))
        tok.append(('COOH' if i == n - 1 else 'CO', 'CO'))
        if i < n - 1:
            tok.append(('–', ('peptide', i)))
    ten = []
    for j, (t, vai) in enumerate(tok):
        if j == 0:
            lenh.append(f"\\node[anchor=base west] (t{j}) at (0,0) {{{t}}};")
        else:
            lenh.append(f"\\node[anchor=base west] (t{j}) at (t{j - 1}.base east) {{{t}}};")
        ten.append(vai)
    b += lenh
    # gốc R
    vi_tri_CH = {}
    for j, vai in enumerate(ten):
        if isinstance(vai, tuple) and vai[0] == 'CH':
            i = vai[1]
            vi_tri_CH[i] = j
            R = _R_AA[day[i]]
            if R:
                b.append(f"\\draw[line width=0.6pt] (t{j}.south) -- ++(0,-0.4) node[below,inner sep=1pt] (r{i}) {{{R}}};")
    if nhan_lien_ket:
        for j, vai in enumerate(ten):
            if isinstance(vai, tuple) and vai[0] == 'peptide':
                b.append(f"\\draw[{{Stealth[length=4pt]}}-,line width=0.5pt] ([yshift=-1pt]t{j}.south) -- ++(0,-1.15) "
                         f"node[below,font=\\small,text=red!75!black] {{Liên kết peptide}};")
                b.append(f"\\draw[red!75!black,line width=0.6pt,rounded corners=1pt] ([xshift=-1pt,yshift=-2pt]t{j - 1}.south west) "
                         f"rectangle ([xshift=1pt,yshift=1pt]t{j + 1}.north east);")
    if nhan_dau:
        j0, j1 = 0, vi_tri_CH[0] + 2
        b.append(f"\\draw[decorate,decoration={{brace,amplitude=4pt}},line width=0.5pt] ([yshift=5pt]t{j0}.north west) -- "
                 f"([yshift=5pt]t{j1}.north east) node[midway,above=4pt,font=\\small] {{Amino acid đầu N}};")
        js = vi_tri_CH[n - 1] - 2
        jl = len(tok) - 1
        b.append(f"\\draw[decorate,decoration={{brace,amplitude=4pt}},line width=0.5pt] ([yshift=5pt]t{js}.north west) -- "
                 f"([yshift=5pt]t{jl}.north east) node[midway,above=4pt,font=\\small] {{Amino acid đầu C}};")
    b.append(r'\end{tikzpicture}')
    body = '\n'.join(b)
    body = r'\usetikzlibrary{decorations.pathreplacing}' + body
    return _xuat(body, out, tra_bytes, ham=ham)


# ── chuỗi hạt ─────────────────────────────────────────────────────────
_INSULIN = {
    'A': 'Gly Ile Val Glu Gln Cys Cys Thr Ser Ile Cys Ser Leu Tyr Gln Leu Glu Asn Tyr Cys Asn'.split(),
    'B': ('Phe Val Asn Gln His Leu Cys Gly Ser His Leu Val Glu Ala Leu Tyr Leu Val Cys Gly Glu Arg Gly '
          'Phe Phe Tyr Thr Pro Lys Thr').split(),
}
_INSULIN_SS = [(('A', 6), ('A', 11)), (('A', 7), ('B', 7)), (('A', 20), ('B', 19))]
_D = 0.6
_INSULIN_DUONG = {
    'A': [(0.0, 3.0), (3.0, 3.0), (3.9, 4.0), (2.0, 4.55), (2.0, 5.6), (7.4, 6.2)],
    'B': [(-0.3, 0.0), (3.3, 0.0), (4.3, -0.85), (6.0, -0.85), (6.25, 3.35), (7.6, 3.6), (7.9, -0.2),
          (10.6, -0.5)],
}
_AA3 = set(('Ala Arg Asn Asp Cys Gln Glu Gly His Ile Leu Lys Met Phe Pro Ser Thr Trp Tyr Val').split())


def _rai(duong, n, d=_D):
    """n hạt dọc đường gấp khúc: đi từng bước nhỏ, đặt hạt mới khi cách hạt trước ≥ d (góc gấp không chồng)."""
    pts = [duong[0]]
    for p, q in zip(duong, duong[1:]):
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        m = max(1, int(L / 0.01))
        for k in range(1, m + 1):
            pts.append((p[0] + (q[0] - p[0]) * k / m, p[1] + (q[1] - p[1]) * k / m))
    out = [pts[0]]
    for p in pts[1:]:
        if len(out) == n:
            break
        if math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) >= d:
            out.append(p)
    while len(out) < n:                      # kéo dài theo hướng cuối
        (x1, y1), (x2, y2) = out[-2], out[-1]
        out.append((2 * x2 - x1, 2 * y2 - y1))
    return out


def chuoi_hat_peptide(mach='insulin', cau_SS=None, nhan_dau=True, ten_mach=True,
                      out='hoa12_chuoiHat', tra_bytes=False):
    """Chuỗi hạt amino acid (mỗi hạt một kí hiệu 3 chữ) + cầu disulfide S–S đỏ.

    mach='insulin' — preset SGK Hình 10.1: mạch A 21 hạt (vàng cam), mạch B 30 hạt (vàng lục),
          cầu S–S: A6–A11 (nội mạch), A7–B7, A20–B19; nhãn 'Mạch A (21 đơn vị amino acid)'…
    mach=dict {'A': [kí hiệu…], …} — chuỗi tuỳ ý (≤ 3 mạch, mỗi mạch ≤ 16 hạt) xếp mỗi mạch một hàng;
          cau_SS = [(('A', i), ('B', j)), …] đánh số từ 1, hai đầu phải là Cys.
    nhan_dau: 'Amino acid đầu N' / 'đầu C' ở hai đầu mỗi mạch. ten_mach: nhãn tên mạch + số đơn vị.
    PHANH: kí hiệu không phải amino acid chuẩn; cầu S–S không nối hai Cys; chỉ số ngoài mạch;
           chuỗi tuỳ ý quá cỡ.
    """
    ham = 'chuoi_hat_peptide'
    if mach == 'insulin':
        M = _INSULIN
        cau = _INSULIN_SS if cau_SS is None else cau_SS
        pos = {k: _rai(_INSULIN_DUONG[k], len(v)) for k, v in M.items()}
        mau = {'A': 'yellow!80!orange', 'B': 'yellow!65!green'}
    elif isinstance(mach, dict):
        M = mach
        if len(M) > 3 or any(len(v) > 16 or len(v) < 2 for v in M.values()):
            _loi(ham, "chuỗi tuỳ ý: ≤ 3 mạch, mỗi mạch 2–16 hạt.")
        cau = cau_SS or []
        pos = {k: [(i * _D, -r * 1.5) for i in range(len(v))] for r, (k, v) in enumerate(M.items())}
        bang = ['yellow!80!orange', 'yellow!65!green', 'cyan!40']
        mau = {k: bang[r] for r, k in enumerate(M)}
    else:
        _loi(ham, "mach = 'insulin' hoặc dict {tên mạch: [kí hiệu…]}.")
    for k, v in M.items():
        for a in v:
            if a not in _AA3:
                _loi(ham, f"{a!r} không phải kí hiệu amino acid 3 chữ chuẩn.")
    for (m1, i1), (m2, i2) in cau:
        for m, i in ((m1, i1), (m2, i2)):
            if m not in M or not 1 <= i <= len(M[m]):
                _loi(ham, f"cầu S–S chỉ tới {m}{i} ngoài mạch.")
            if M[m][i - 1] != 'Cys':
                _loi(ham, f"cầu S–S phải nối hai Cys — {m}{i} là {M[m][i - 1]}.")
    b = [r'\begin{tikzpicture}']
    r = 0.28
    for (m1, i1), (m2, i2) in cau:
        p, q = pos[m1][i1 - 1], pos[m2][i2 - 1]
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        a = (p[0] + ux * r, p[1] + uy * r)
        c = (q[0] - ux * r, q[1] - uy * r)
        mid = ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2)
        g = 0.13
        s1 = (mid[0] - ux * g, mid[1] - uy * g)
        s2 = (mid[0] + ux * g, mid[1] + uy * g)
        b.append(f"\\draw[red!80!black,line width=1pt] ({a[0]:.3f},{a[1]:.3f}) -- ({s1[0]:.3f},{s1[1]:.3f});")
        b.append(f"\\draw[red!80!black,line width=1pt] ({s2[0]:.3f},{s2[1]:.3f}) -- ({c[0]:.3f},{c[1]:.3f});")
        b.append(f"\\draw[red!80!black,line width=0.6pt] ({s1[0]:.3f},{s1[1]:.3f}) -- ({s2[0]:.3f},{s2[1]:.3f});")
        nx, ny = -uy * 0.13, ux * 0.13
        b.append(f"\\node[font=\\scriptsize\\sffamily,text=red!80!black,inner sep=0pt] at ({s1[0] + nx:.3f},{s1[1] + ny:.3f}) {{S}};")
        b.append(f"\\node[font=\\scriptsize\\sffamily,text=red!80!black,inner sep=0pt] at ({s2[0] + nx:.3f},{s2[1] + ny:.3f}) {{S}};")
    for k, v in M.items():
        P = pos[k]
        for i in range(len(v)):
            x, y = P[i]
            b.append(f"\\shade[ball color={mau[k]}] ({x:.3f},{y:.3f}) circle ({r});")
            b.append(f"\\draw[orange!70!black,line width=0.3pt] ({x:.3f},{y:.3f}) circle ({r});")
            b.append(f"\\node[font=\\scriptsize,inner sep=0pt] at ({x:.3f},{y:.3f}) {{{v[i]}}};")
        if nhan_dau or ten_mach:
            x0, y0 = P[0]
            if nhan_dau:
                b.append(f"\\node[font=\\scriptsize,anchor=north east] at ({x0 - 0.05:.2f},{y0 - 0.3:.2f}) {{Amino acid đầu N}};")
                xe, ye = P[-1]
                b.append(f"\\node[font=\\scriptsize,anchor={'south' if mach == 'insulin' and k == 'A' else 'north west'}] at "
                         f"({xe + (0 if mach == 'insulin' and k == 'A' else 0.1):.2f},{ye + (0.32 if mach == 'insulin' and k == 'A' else -0.3):.2f}) {{Amino acid đầu C}};")
            if ten_mach:
                b.append(f"\\node[font=\\scriptsize,anchor=east,align=center] at ({x0 - 0.45:.2f},{y0 + 0.05:.2f}) "
                         f"{{\\textbf{{Mạch {k}}}\\\\({len(v)} đơn vị amino acid)}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)
