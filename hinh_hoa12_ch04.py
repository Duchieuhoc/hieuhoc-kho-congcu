#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa12_ch04.py — Hóa học 12 (KNTT) Chương 4. Polymer
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • mat_xich_polymer : mắt xích polymer từ SMILES có HAI dấu '*' (điểm cắt) — máy bố trí như
#                          cong_thuc_khung (khung/thu_gon, vòng 3–7, cis/trans) rồi vẽ NGOẶC cắt hai
#                          liên kết tới '*' + chỉ số n; hoặc đầu mạch lượn sóng (đoạn mạch).
#                          VD PPF 'Oc1c(C[*])cccc1[*]' (xoay=-90), capron '*NCCCCCC(=O)*', cis-isoprene
#                          '*C/C(C)=C\\C*', Kevlar, nylon-6,6, Qiana.
#     • ki_hieu_tai_che  : kí hiệu nhựa tái chế (tam giác mũi tên, số 1–7, chữ PET/HDPE/…) — một
#                          kí hiệu hoặc cả dãy 1–6 (SGK Em có biết B12)
#     • luu_hoa_cao_su   : sơ đồ lưu hoá cao su: mạch rời →(nS, t°) mạng lưới có cầu nối disulfide
#   Vòng 7 cạnh (caprolactam): cong_thuc_khung('O=C1CCCCCN1') — 40u nới _tim_vong 3–6 → 3–7.
#   Hạ tầng: hinh_hoa11_chung._xuat / _loi / _khung_ve / _doc_smiles / _ten_dphh.
#   [40u ĐỀ XUẤT · nối 40t d1b4340] Ông Bụt (Hóa THPT) 2026-12-09.
#   ADDITIVE — module riêng (+ sửa nhỏ hinh_hoa11_chung: '*' chỉ mở qua hàm này).
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _loi, _khung_ve, _doc_smiles, _ten_dphh, _ghi_ctpt, _doc_ctpt

LOP_MODULE = [12]
CUA_RENDER = {'mat_xich_polymer', 'ki_hieu_tai_che', 'luu_hoa_cao_su'}


def _pp(p):
    return f"({p[0]:.3f},{p[1]:.3f})"


def mat_xich_polymer(smiles, kieu='khung', dau='ngoac', he_so='n', ctpt=None, gop_nhom=None,
                     to_mau=None, xoay=0, ten=None, out='hoa12_matXich', tra_bytes=False):
    """Mắt xích polymer kiểu SGK.

    smiles: SMILES của MỘT mắt xích, đúng HAI dấu '*' (hoặc '[*]') ở hai đầu, mỗi '*' nối đơn với một
            nguyên tử. VIẾT MẠCH CHÍNH LIỀN MỘT HÀNG (như cong_thuc_khung). Vòng 3–7 cạnh, benzene 'c'.
    kieu: 'khung' | 'thu_gon' (như cong_thuc_khung; 'day_du' không dùng cho polymer).
    dau: 'ngoac' — hai ngoặc đơn cắt hai liên kết tới '*', chỉ số he_so ('n') ở chân ngoặc phải;
         'song'  — đầu mạch lượn sóng (đoạn mạch, không chỉ số).
    ctpt: CTPT MẮT XÍCH mong đợi (không tính '*'), lệch là DỪNG. to_mau: chỉ số nguyên tử tô đỏ (đếm cả '*').
    xoay: góc xoay cả công thức (độ, ngược chiều kim đồng hồ; chữ vẫn đứng) — chỉnh hướng như SGK
          (VD PPF 'Oc1c(C[*])cccc1[*]' xoay=-90: OH lên trên, CH₂ bên phải như SGK).
    ten: chú thích dưới hình. .CTPT = CTPT mắt xích máy đếm.
    PHANH: số '*' ≠ 2; '*' nối ≠ 1 nguyên tử hoặc nối liên kết bội; kieu ngoài danh sách.
    Ngoài phạm vi: polymer có ngoặc ở GIỮA công thức (nhựa epoxy) — dùng câu chữ/OMML.
    """
    ham = 'mat_xich_polymer'
    if kieu not in ('khung', 'thu_gon'):
        _loi(ham, "kieu ∈ {'khung','thu_gon'}.")
    if dau not in ('ngoac', 'song'):
        _loi(ham, "dau ∈ {'ngoac','song'}.")
    smiles = str(smiles).strip()
    M = _doc_smiles(smiles, ham, sao=True)
    sao = [i for i, a in enumerate(M.at) if a['el'] == '*']
    if len(sao) != 2:
        _loi(ham, f"SMILES mắt xích phải có đúng 2 dấu '*' (có {len(sao)}).")
    for i in sao:
        if len(M.ke(i)) != 1 or M.bac(i, M.ke(i)[0]) != 1:
            _loi(ham, "mỗi '*' phải nối ĐƠN với đúng một nguyên tử.")
        if M.at[M.ke(i)[0]]['el'] == '*':
            _loi(ham, "hai '*' không được nối nhau.")
    b, P, cx0, ys, dem = _khung_ve(smiles, kieu, None, gop_nhom, False, None, to_mau, ham, sao=True)
    mat_xich_polymer.CTPT = _ghi_ctpt(dem)
    if ctpt is not None and _doc_ctpt(ctpt) != dem:
        _loi(ham, f"mắt xích {smiles!r} cho {_ghi_ctpt(dem)}, KHÔNG khớp CTPT khai {ctpt!r}.")
    if xoay:
        cg, sg = math.cos(math.radians(xoay)), math.sin(math.radians(xoay))
        P = {k: (p[0] * cg - p[1] * sg, p[0] * sg + p[1] * cg) for k, p in P.items()}
        b = [f"\\begin{{scope}}[rotate={xoay:g}]"] + b + [r"\end{scope}"]
        xs = [p[0] for p in P.values()]
        ys = [p[1] for p in P.values()]
        cx0 = sum(xs) / len(xs)
    dau_cat = []
    for i in sao:
        x = M.ke(i)[0]
        A, S = P[x], P[i]
        L = math.hypot(S[0] - A[0], S[1] - A[1]) or 1.0
        u = ((S[0] - A[0]) / L, (S[1] - A[1]) / L)
        v = (-u[1], u[0])
        dau_cat.append((A, S, u, v, L))
    phai = max(range(2), key=lambda k: dau_cat[k][1][0])
    for k, (A, S, u, v, L) in enumerate(dau_cat):
        if dau == 'ngoac':
            m = (A[0] + u[0] * L * 0.62, A[1] + u[1] * L * 0.62)
            h = 0.55
            if abs(u[0]) >= 0.35:                # ngoặc ĐỨNG như SGK khi liên kết cắt không quá dốc
                sx = 1 if u[0] > 0 else -1
                u, v, h = (sx, 0.0), (0.0, 1.0), 0.6
            p1 = (m[0] + v[0] * h, m[1] + v[1] * h)
            p2 = (m[0] - v[0] * h, m[1] - v[1] * h)
            c = 0.16
            b.append(f"\\draw[line width=0.8pt] {_pp(p1)} .. controls {_pp((p1[0] + u[0] * c, p1[1] + u[1] * c))} and "
                     f"{_pp((p2[0] + u[0] * c, p2[1] + u[1] * c))} .. {_pp(p2)};")
            if k == phai and he_so:
                thap = p1 if p1[1] < p2[1] else p2
                b.append(f"\\node[anchor=north west,inner sep=0.5pt,font=\\small] at "
                         f"({thap[0] + 0.03:.3f},{thap[1] + 0.1:.3f}) {{$\\mathit{{{he_so}}}$}};")
        else:
            m = S
            pts = []
            for t in range(31):
                s = -0.3 + 0.6 * t / 30
                w = 0.05 * math.sin(s / 0.6 * 4 * math.pi)
                pts.append(_pp((m[0] + v[0] * s + u[0] * w, m[1] + v[1] * s + u[1] * w)))
            b.append("\\draw[line width=0.6pt] " + ' -- '.join(pts) + ';')
    if ten:
        b.append(f"\\node[anchor=north,font=\\small] at ({cx0:.3f},{min(ys) - 0.6:.3f}) {{{_ten_dphh(ten)}}};")
    body = r'\begin{tikzpicture}[line width=0.7pt,line cap=round]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


mat_xich_polymer.CTPT = ''

KI_HIEU = {1: ('PET', 'Poly(ethylene terephthalate)'), 2: ('HDPE', 'High-density polyethylene'),
           3: ('PVC', 'Poly(vinyl chloride)'), 4: ('LDPE', 'Low-density polyethylene'),
           5: ('PP', 'Polypropylene'), 6: ('PS', 'Polystyrene'), 7: ('OTHER', 'Các loại nhựa khác')}


def _mot_ki_hieu(x0, y0, so, chu, ten_dd, r=0.75):
    b = []
    V = [(x0 + r * math.cos(math.radians(90 + 120 * k)), y0 - 0.05 + r * math.sin(math.radians(90 + 120 * k)))
         for k in range(3)]
    for k in range(3):
        A, B, C = V[k], V[(k + 1) % 3], V[(k + 2) % 3]
        s = (A[0] + (B[0] - A[0]) * 0.55, A[1] + (B[1] - A[1]) * 0.55)
        e = (B[0] + (C[0] - B[0]) * 0.33, B[1] + (C[1] - B[1]) * 0.33)
        b.append(f"\\draw[line width=2.4pt,green!45!black,rounded corners=3pt,line cap=butt,"
                 f"-{{Triangle[length=5pt,width=7pt]}}] {_pp(s)} -- {_pp(B)} -- {_pp(e)};")
    b.append(f"\\node[font=\\bfseries] at ({x0:.2f},{y0 - 0.12:.2f}) {{{so}}};")
    y = y0 - 0.05 - r / 2 - 0.12
    if chu:
        b.append(f"\\node[anchor=north,font=\\bfseries\\small] at ({x0:.2f},{y:.2f}) {{{chu}}};")
        y -= 0.42
    if ten_dd:
        b.append(f"\\node[anchor=north,font=\\scriptsize,align=center,text width=2.3cm] at ({x0:.2f},{y:.2f}) {{{ten_dd}}};")
    return b


def ki_hieu_tai_che(so, chu=True, ten_day_du=False, out='hoa12_taiChe', tra_bytes=False):
    """Kí hiệu nhựa tái chế (tam giác ba mũi tên đuổi nhau, số ở giữa).

    so: 1–7 (một kí hiệu) | 'tat_ca' (dãy 1–6 như SGK B12 Em có biết).
    chu: True — in chữ viết tắt chuẩn (1 PET · 2 HDPE · 3 PVC · 4 LDPE · 5 PP · 6 PS · 7 OTHER);
         False — ẩn chữ (câu hỏi "kí hiệu số … là polymer nào"); chuỗi — phải KHỚP chữ chuẩn của số đó.
    ten_day_du: in thêm tên đầy đủ dưới chữ.
    PHANH: so ngoài 1–7; chu chuỗi không khớp số (VD so=5, chu='PS').
    """
    ham = 'ki_hieu_tai_che'
    if so == 'tat_ca':
        ds = list(range(1, 7))
    elif isinstance(so, int) and 1 <= so <= 7:
        ds = [so]
    else:
        _loi(ham, "so ∈ 1–7 hoặc 'tat_ca'.")
    if isinstance(chu, str):
        if len(ds) != 1 or chu.upper() != KI_HIEU[ds[0]][0]:
            _loi(ham, f"chữ {chu!r} không khớp kí hiệu số {so} (chuẩn: {KI_HIEU[ds[0]][0] if len(ds) == 1 else '…'}).")
    b = [r'\begin{tikzpicture}']
    for k, n in enumerate(ds):
        b += _mot_ki_hieu(k * 2.6, 0, n, KI_HIEU[n][0] if chu else None, KI_HIEU[n][1] if ten_day_du else None)
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)


def luu_hoa_cao_su(so_mach=3, so_cau=6, nhan=True, out='hoa12_luuHoa', tra_bytes=False):
    """Sơ đồ lưu hoá cao su (SGK Hình 12.2): trái so_mach mạch lượn sóng (tím) 'cao su' —
    mũi tên 'nS, t°' — phải các mạch nối nhau bằng so_cau cầu nối (cam), chú 'cầu nối disulfide',
    nhãn 'cao su lưu hoá'. so_mach 2–4; so_cau ≥ so_mach − 1 (mọi mạch phải được nối), ≤ 10.
    PHANH: ngoài khoảng."""
    ham = 'luu_hoa_cao_su'
    if not 2 <= so_mach <= 4:
        _loi(ham, "so_mach 2–4.")
    if not (so_mach - 1 <= so_cau <= 10):
        _loi(ham, f"so_cau từ {so_mach - 1} (đủ nối mọi mạch) đến 10.")
    W, d = 3.6, 0.75
    b = [r'\begin{tikzpicture}[line cap=round]']

    def y(i, x):
        return -i * d + 0.13 * math.sin(2 * math.pi * x / 0.9 + i * 1.3)

    def mach(x0):
        for i in range(so_mach):
            pts = ' -- '.join(f"({x0 + x:.3f},{y(i, x):.3f})" for x in [W * t / 60 for t in range(61)])
            b.append(f"\\draw[violet!80!black,line width=1.6pt] {pts};")
    mach(0)
    x1 = W + 1.9
    mach(x1)
    ym = -(so_mach - 1) * d / 2
    b.append(f"\\draw[-{{Stealth[length=6pt]}},line width=0.9pt] ({W + 0.3:.2f},{ym:.2f}) -- ({x1 - 0.3:.2f},{ym:.2f}) "
             f"node[midway,above,font=\\small] {{nS, $t^{{\\circ}}$}};")
    # cầu nối: rải đều giữa các cặp mạch kề
    cap = [k % (so_mach - 1) for k in range(so_cau)]
    dem = {}
    vi_tri_cau = []
    for k in cap:
        dem[k] = dem.get(k, 0) + 1
    for k, n in dem.items():
        for j in range(n):
            x = W * (j + 0.5 + 0.25 * (k % 2)) / (n + 0.25)
            vi_tri_cau.append((x, k))
    for x, k in vi_tri_cau:
        b.append(f"\\draw[orange!90!black,line width=2.2pt,line cap=butt] ({x1 + x:.3f},{y(k, x) - 0.06:.3f}) -- "
                 f"({x1 + x:.3f},{y(k + 1, x) + 0.06:.3f});")
    if nhan:
        yb = -(so_mach - 1) * d - 0.45
        b.append(f"\\node[anchor=north,font=\\small] at ({W / 2:.2f},{yb:.2f}) {{cao su}};")
        b.append(f"\\node[anchor=north,font=\\small] at ({x1 + W / 2:.2f},{yb:.2f}) {{cao su lưu hoá}};")
        x, k = max(vi_tri_cau)
        ymid = (y(k, x) + y(k + 1, x)) / 2
        b.append(f"\\draw[-{{Stealth[length=4pt]}},line width=0.5pt] ({x1 + W + 0.55:.2f},{ymid + 0.35:.2f}) -- "
                 f"({x1 + x + 0.08:.2f},{ymid:.2f});")
        b.append(f"\\node[anchor=west,font=\\small] at ({x1 + W + 0.55:.2f},{ymid + 0.35:.2f}) {{cầu nối disulfide}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)
