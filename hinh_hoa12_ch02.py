#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa12_ch02.py — Hóa học 12 (KNTT) Chương 2. Carbohydrate
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • vong_duong          : glucose (vòng 6 cạnh) / fructose (vòng 5 cạnh) dạng α, β
#                             hoặc mạch hở thẳng đứng — kiểu SGK (công thức khung, vòng phối cảnh,
#                             cạnh trước tô đậm, số 1–6 cạnh đỉnh); the_C1='OCH3' cho methyl glucoside
#     • can_bang_duong      : α ⇌ mạch hở ⇌ β (glucose / fructose)
#     • disaccharide        : saccharose (α-1,2) · maltose dạng vòng (–OH nét lượn sóng) / mở vòng (–CHO)
#     • doan_polysaccharide : đoạn mạch amylose (α-1,4) · amylopectin (+ nhánh α-1,6) ·
#                             cellulose (β-1,4, bậc thang)
#     • xoan_amylose_iodine : mô hình xoắn amylose bao phân tử iodine
#   Quy ước hình học/hướng nhóm –OH chép theo SGK; KHÔNG chiếu Fischer, KHÔNG D/L (cờ CH02 P1).
#   Hạ tầng: hinh_hoa11_chung._xuat / _loi.
#   [40u ĐỀ XUẤT · nối 40t d1b4340] Ông Bụt (Hóa THPT) 2026-12-09.
#   ADDITIVE — module riêng.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _loi

LOP_MODULE = [12]
CUA_RENDER = {'vong_duong', 'can_bang_duong', 'disaccharide', 'doan_polysaccharide',
              'xoan_amylose_iodine'}

_XANH = 'blue!65!black'
_DO = 'red!85!black'
_HEAD = (r'\begin{tikzpicture}[line join=round,line cap=round,'
         r'oh/.style={font=\small,text=' + _XANH + r',inner sep=0.6pt},'
         r'so/.style={font=\scriptsize,inner sep=0.5pt},'
         r'do/.style={font=\small,text=' + _DO + r',inner sep=0.6pt}]')


def _gr(t):
    """α/β trong nhãn → chữ Hy Lạp toán (phông Latin Modern không có glyph Hy Lạp)."""
    return str(t).replace('α', r'$\alpha$').replace('β', r'$\beta$')


def _p(x, y):
    return f"({x:.3f},{y:.3f})"


def _rut(a, b, ra=0.0, rb=0.0):
    """Đoạn a→b rút ngắn ra ở đầu a, rb ở đầu b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1.0
    return ((a[0] + dx * ra / L, a[1] + dy * ra / L), (b[0] - dx * rb / L, b[1] - dy * rb / L))


def _net(a, b, ra=0.0, rb=0.0, mau='black', w=0.7, kieu=''):
    p, q = _rut(a, b, ra, rb)
    st = f"line width={w}pt,{mau}" + (',' + kieu if kieu else '')
    return f"\\draw[{st}] {_p(*p)} -- {_p(*q)};"


def _nem(a, b, wa=0.0, wb=0.075):
    """Cạnh trước dạng nêm: bề dày wa ở a → wb ở b (đứng)."""
    return (f"\\fill {_p(a[0], a[1] + wa)} -- {_p(b[0], b[1] + wb)} -- {_p(b[0], b[1] - wb)} -- "
            f"{_p(a[0], a[1] - wa)} -- cycle;")


def _chu(x, y, s, st='oh', anchor='center'):
    return f"\\node[{st},anchor={anchor}] at {_p(x, y)} {{{s}}};"


def _song(a, b, mau=_DO):
    """Nét lượn sóng a→b (–OH α hoặc β)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    pts = []
    n = 40
    for i in range(n + 1):
        t = i / n
        s = 0.045 * math.sin(t * L / 0.13 * 2 * math.pi)
        pts.append(_p(a[0] + dx * t - uy * s, a[1] + dy * t + ux * s))
    return f"\\draw[{mau},line width=0.6pt] " + ' -- '.join(pts) + ';'


_OH_TXT = {'OH': 'OH', 'OCH3': r'OCH$_3$', 'HO': 'HO'}


def _the(V, k, huong, txt, st, dai=0.55, mau='black'):
    """Nhóm thế thẳng đứng tại đỉnh k: trả (lệnh, điểm cuối)."""
    x, y = V[k]
    e = (x, y + dai) if huong == 'len' else (x, y - dai)
    b = [_net((x, y), e, mau=mau)]
    if txt:
        b.append(_chu(e[0], e[1], txt, st, 'south' if huong == 'len' else 'north'))
    return b, e


# ── vòng 6 cạnh (glucose) ─────────────────────────────────────────────
_V6 = {1: (1.25, 0.0), 2: (0.75, -0.45), 3: (-0.6, -0.45), 4: (-1.25, 0.0), 5: (-0.75, 0.4), 'O': (0.55, 0.4)}


def _vong6(x0, y0, c1=('OH', 'xuong', False), c4='OH', c6='OH', so=True, mo_vong=False, mirror=False):
    """Đơn vị glucose phối cảnh. c1: (nhóm, hướng, tô đỏ) | ('noi', hướng) | ('song',) | ('CHO',).
    c4: 'OH' | 'noi' (nối O glycoside từ phía dưới trái). c6: 'OH' | 'noi'. Trả (lệnh, điểm)."""
    V = {k: (x0 + v[0], y0 + v[1]) for k, v in _V6.items()}
    b = []
    rO = 0.15
    # cạnh sau
    b.append(_net(V[4], V[5]))
    if mo_vong:
        e5 = (V['O'][0] - 0.2, V['O'][1])
        b.append(_net(V[5], e5))
        b.append(_chu(e5[0], e5[1], 'OH', 'oh', 'west'))
    else:
        b.append(_net(V[5], V['O'], 0, rO))
        b.append(_net(V['O'], V[1], rO, 0))
        b.append(_chu(V['O'][0], V['O'][1], 'O', 'oh'))
    # cạnh trước
    b.append(_nem(V[1], V[2]))
    b.append(f"\\draw[line width=2.3pt,line cap=butt] {_p(*V[2])} -- {_p(*V[3])};")
    b.append(_nem(V[4], V[3]))
    P = dict(V)
    # C1
    huong1 = None
    if c1[0] == 'CHO':
        b.append(_chu(V[1][0], V[1][1], 'CHO', 'do', 'west'))
    elif c1[0] == 'song':
        e = (V[1][0] + 0.6, V[1][1])
        b.append(_song(V[1], e))
        b.append(_chu(e[0], e[1], 'OH', 'do', 'west'))
    elif c1[0] == 'noi':
        huong1 = c1[1]
    else:
        ten, huong1, to = c1
        bb, e = _the(V, 1, huong1, None, 'do' if to else 'oh', mau=_DO if to else 'black')
        b += bb
        anc = ('south' if huong1 == 'len' else 'north')
        dx = 0.0
        if ten == 'OCH3':
            anc += ' west'
            dx = -0.12
        b.append(_chu(e[0] + dx, e[1], _OH_TXT[ten], 'do' if to else 'oh', anc))
        P['e1'] = e
    # C2, C3, C4
    b += _the(V, 2, 'xuong', 'OH', 'oh', dai=0.5)[0]
    b += _the(V, 3, 'len', 'OH', 'oh', dai=0.33)[0]
    if c4 == 'OH':
        b += _the(V, 4, 'xuong', 'OH', 'oh', dai=0.45)[0]
    # C6
    B = (V[5][0], V[5][1] + 0.55)
    b.append(_net(V[5], B))
    P['C6'] = B
    if c6 == 'OH':
        E = (B[0] + 0.3, B[1] + 0.2)
        b.append(_net(B, E))
        b.append(_chu(E[0], E[1], 'OH', 'oh', 'south west'))
    if so:
        o1 = (0.13, -0.18) if huong1 == 'len' else (0.12, 0.17)
        if c1[0] in ('CHO', 'song'):
            o1 = (0.05, -0.2)
        off = {1: o1, 2: (-0.15, -0.2), 3: (-0.14, -0.2), 4: (-0.17, 0.13), 5: (-0.14, 0.09)}
        for k, (dx, dy) in off.items():
            b.append(_chu(V[k][0] + dx, V[k][1] + dy, str(k), 'so'))
        b.append(_chu(B[0] - 0.14, B[1], '6', 'so'))
    return b, P


# ── vòng 5 cạnh (fructose) ────────────────────────────────────────────
_V5 = {'O': (0.0, 0.45), 2: (1.0, 0.05), 3: (0.6, -0.45), 4: (-0.6, -0.45), 5: (-1.0, 0.05)}


def _vong5(x0, y0, c2=('OH', 'xuong', False), so=True, mirror=False):
    """Đơn vị fructose phối cảnh. c2: (nhóm,hướng,tô đỏ) | ('noi', hướng). mirror=True: lật (C2 bên trái,
    mọi nhóm thế đảo lên/xuống — dùng trong saccharose)."""
    sx = -1 if mirror else 1
    V = {k: (x0 + sx * v[0], y0 + v[1]) for k, v in _V5.items()}
    dao = (lambda h: {'len': 'xuong', 'xuong': 'len'}[h]) if mirror else (lambda h: h)
    b = []
    rO = 0.15
    b.append(_net(V[5], V['O'], 0, rO))
    b.append(_net(V['O'], V[2], rO, 0))
    b.append(_chu(V['O'][0], V['O'][1], 'O', 'oh'))
    b.append(_nem(V[2], V[3]))
    b.append(f"\\draw[line width=2.3pt,line cap=butt] {_p(*V[3])} -- {_p(*V[4])};")
    b.append(_nem(V[5], V[4]))
    P = dict(V)
    # C2 và C1
    ten = c2[0]
    h2 = c2[1]
    if ten == 'noi':
        h1 = 'xuong' if h2 == 'len' else 'len'
    else:
        to = c2[2]
        h1 = 'xuong' if dao(h2) == 'len' else 'len'
        bb, e = _the(V, 2, dao(h2), 'OH', 'do' if to else 'oh', dai=0.5, mau=_DO if to else 'black')
        b += bb
        P['e2'] = e
    if ten == 'noi':
        h1 = dao('xuong' if h2 == 'len' else 'len')
    B1 = (V[2][0], V[2][1] + (0.55 if h1 == 'len' else -0.55))
    b.append(_net(V[2], B1))
    E1 = (B1[0] + 0.3, B1[1] + (0.2 if h1 == 'len' else -0.2))
    b.append(_net(B1, E1))
    b.append(_chu(E1[0], E1[1], 'OH', 'oh', 'south west' if h1 == 'len' else 'north west'))
    # C3, C4
    h3, h4 = dao('len'), dao('xuong')
    b += _the(V, 3, h3, 'OH', 'oh', dai=0.28 if h3 == 'len' else 0.45)[0]
    b += _the(V, 4, h4, 'OH', 'oh', dai=0.28 if h4 == 'len' else 0.45)[0]
    # C5 – C6
    h6 = dao('len')
    B6 = (V[5][0], V[5][1] + (0.55 if h6 == 'len' else -0.55))
    b.append(_net(V[5], B6))
    E6 = (B6[0] + 0.3, B6[1] + (0.2 if h6 == 'len' else -0.2))
    b.append(_net(B6, E6))
    b.append(_chu(E6[0], E6[1], 'OH', 'oh', 'south west' if h6 == 'len' else 'north west'))
    if so:
        s = sx
        b.append(_chu(V[2][0] + 0.15 * s, V[2][1] - 0.05, '2', 'so'))
        b.append(_chu(V[3][0] - 0.15 * s, V[3][1] - 0.16 if not mirror else V[3][1] + 0.16, '3', 'so'))
        b.append(_chu(V[4][0] - 0.15, V[4][1] - 0.18, '4', 'so'))
        b.append(_chu(V[5][0] - 0.17 * s, V[5][1], '5', 'so'))
        b.append(_chu(B1[0] - 0.13, B1[1], '1', 'so'))
        b.append(_chu(B6[0] - 0.13, B6[1] + (0.0 if not mirror else 0.08), '6', 'so'))
    return b, P


# ── mạch hở (công thức khung thẳng đứng) ───────────────────────────────
def _mach_ho(x0, y0, chat, so=True):
    d = 0.55
    C = [(x0, y0 - i * d) for i in range(6)]       # C1..C6 từ trên xuống
    b = [f"\\draw[line width=0.7pt] {_p(*C[0])} -- {_p(*C[5])};"]
    nh = 0.42

    def phai(i, s='OH'):
        b.append(_net(C[i], (C[i][0] + nh, C[i][1])))
        b.append(_chu(C[i][0] + nh, C[i][1], s, 'oh', 'west'))

    def trai(i):
        b.append(_net(C[i], (C[i][0] - nh, C[i][1])))
        b.append(_chu(C[i][0] - nh, C[i][1], 'HO', 'oh', 'east'))

    if chat == 'glucose':
        e = (C[0][0] + 0.3, C[0][1] + 0.35)
        for dd in (-0.04, 0.04):
            b.append(f"\\draw[{_DO},line width=0.7pt] {_p(C[0][0] + dd, C[0][1] - dd * 0.85)} -- "
                     f"{_p(e[0] + dd, e[1] - dd * 0.85)};")
        b.append(_chu(e[0], e[1], 'O', 'do', 'south west'))
        phai(1); trai(2); phai(3); phai(4)
    else:
        e = (C[0][0] + 0.3, C[0][1] + 0.22)
        b.append(_net(C[0], e))
        b.append(_chu(e[0], e[1], 'OH', 'oh', 'south west'))
        for dd in (-0.04, 0.04):
            b.append(f"\\draw[{_DO},line width=0.7pt] {_p(C[1][0], C[1][1] + dd)} -- "
                     f"{_p(C[1][0] + nh, C[1][1] + dd)};")
        b.append(_chu(C[1][0] + nh, C[1][1], 'O', 'do', 'west'))
        trai(2); phai(3); phai(4)
    e6 = (C[5][0] + 0.3, C[5][1] - 0.2)
    b.append(_net(C[5], e6))
    b.append(_chu(e6[0], e6[1], 'OH', 'oh', 'north west'))
    if so:
        for i in range(6):
            b.append(_chu(C[i][0] - 0.13, C[i][1] + (0.1 if i in (2,) and chat else 0.0) - (0.0), str(i + 1), 'so')
                     if i != 2 else _chu(C[i][0] - 0.1, C[i][1] + 0.15, '3', 'so'))
    return b


_CHAT = ('glucose', 'fructose')
_DANG = ('alpha', 'beta', 'mach_ho')


def _don_vi(chat, dang, x0, y0, danh_so, to_do, chu_thich, the_C1, ham):
    if chat not in _CHAT:
        _loi(ham, f"chat ∈ {_CHAT} (nhận {chat!r}).")
    if dang not in _DANG:
        _loi(ham, f"dang ∈ {_DANG} (nhận {dang!r}).")
    if dang == 'mach_ho':
        if the_C1:
            _loi(ham, "the_C1 chỉ dùng cho dạng vòng (alpha/beta).")
        return _mach_ho(x0, y0 + 1.35, chat, danh_so)
    h = 'xuong' if dang == 'alpha' else 'len'
    if chat == 'glucose':
        if the_C1 not in (None, 'OCH3'):
            _loi(ham, "the_C1 ∈ {None, 'OCH3'} (methyl glucoside — SGK B4).")
        b, P = _vong6(x0, y0, c1=(the_C1 or 'OH', h, to_do), so=danh_so)
        if chu_thich and not the_C1:
            e = P['e1']
            ya = e[1] - 0.15 if h == 'xuong' else e[1] + 0.15
            b.append(f"\\node[font=\\footnotesize,text={_DO},align=left,anchor=west,inner sep=0.5pt] at "
                     f"{_p(e[0] + 0.25, ya)} {{(nhóm –OH\\\\hemiacetal)}};")
        return b
    if the_C1:
        _loi(ham, "the_C1 chỉ cho glucose.")
    b, P = _vong5(x0, y0, c2=('OH', h, to_do), so=danh_so)
    if chu_thich:
        e = P['e2']
        ya = e[1] - 0.15 if h == 'xuong' else e[1] + 0.15
        b.append(f"\\node[font=\\footnotesize,text={_DO},align=left,anchor=west,inner sep=0.5pt] at "
                 f"{_p(e[0] + 0.3, ya)} {{(nhóm –OH\\\\hemiketal)}};")
    return b


def vong_duong(chat='glucose', dang='alpha', danh_so=True, to_do_hemiacetal=True, chu_thich_nhom=True,
               the_C1=None, ten=None, out='hoa12_vongDuong', tra_bytes=False):
    """Một phân tử glucose/fructose kiểu SGK (công thức khung).

    chat: 'glucose' (vòng 6 cạnh) | 'fructose' (vòng 5 cạnh).
    dang: 'alpha' (–OH hemiacetal/hemiketal hướng XUỐNG) | 'beta' (hướng LÊN) | 'mach_ho' (thẳng đứng,
          số 1–6 bên trái; glucose C1 –CH=O, fructose C2 =O — tô đỏ).
    to_do_hemiacetal: tô đỏ nhóm –OH ở C1 (glucose) / C2 (fructose).
    chu_thich_nhom: ghi đỏ "(nhóm –OH hemiacetal/hemiketal)" cạnh nhóm đó.
    the_C1='OCH3': methyl α/β-glucoside (chỉ glucose). ten: nhãn dưới hình (vd 'α-glucose').
    PHANH: chat/dang ngoài danh sách; the_C1 cho fructose hoặc dạng mạch hở.
    """
    ham = 'vong_duong'
    b = [_HEAD] + _don_vi(chat, dang, 0, 0, danh_so, to_do_hemiacetal, chu_thich_nhom and not the_C1,
                          the_C1, ham)
    if ten:
        y = -2.05 if dang == 'mach_ho' else -1.35
        b.append(f"\\node[font=\\small] at (0,{y}) {{{_gr(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)


def can_bang_duong(chat='glucose', danh_so=True, ten=True, out='hoa12_canBangDuong', tra_bytes=False):
    """α ⇌ mạch hở ⇌ β (SGK B4): ba cấu tạo xếp ngang, hai cặp mũi tên thuận nghịch, nhãn dưới."""
    ham = 'can_bang_duong'
    if chat not in _CHAT:
        _loi(ham, f"chat ∈ {_CHAT} (nhận {chat!r}).")
    xa, xm = 0.0, 4.75
    xb = xm + 3.5
    b = [_HEAD]
    b += _don_vi(chat, 'alpha', xa, 0, danh_so, True, True, None, ham)
    b += _don_vi(chat, 'mach_ho', xm, 0, danh_so, True, False, None, ham)
    b += _don_vi(chat, 'beta', xb, 0, danh_so, True, True, None, ham)
    for x in ((xa + 2.75 + xm - 0.9) / 2, (xm + 0.95 + xb - 1.55) / 2):
        b.append(f"\\draw[-{{Straight Barb[left,length=4pt]}},line width=0.6pt] ({x - 0.4:.2f},0.06) -- ({x + 0.4:.2f},0.06);")
        b.append(f"\\draw[-{{Straight Barb[left,length=4pt]}},line width=0.6pt] ({x + 0.4:.2f},-0.06) -- ({x - 0.4:.2f},-0.06);")
    if ten:
        b.append(f"\\node[font=\\small] at ({xa},-1.45) {{{_gr('α-' + chat)}}};")
        b.append(f"\\node[font=\\small] at ({xb},-1.45) {{{_gr('β-' + chat)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)


def _O_do(O):
    return _chu(O[0], O[1], 'O', 'do')


def disaccharide(chat='saccharose', dang='vong', danh_so=True, nhan_lien_ket=True, ten=None,
                 out='hoa12_disaccharide', tra_bytes=False):
    """Cấu tạo disaccharide kiểu SGK B5.

    chat='saccharose': α-glucose (trái) – O đỏ – C2 β-fructose (phải, vòng lật) — liên kết α-1,2-glycoside;
          không còn –OH hemiacetal/hemiketal. (dang bỏ qua.)
    chat='maltose': hai đơn vị glucose nối α-1,4-glycoside;
          dang='vong'   — đơn vị thứ hai vòng 6 cạnh, C1 mang –OH nét lượn sóng đỏ (α hoặc β);
          dang='mo_vong'— đơn vị thứ hai mở vòng: C5 mang –OH, C1 là –CHO đỏ.
    nhan_lien_ket: nhãn "Liên kết …-glycoside" + mũi tên chỉ O đỏ. ten: nhãn dưới hình.
    PHANH: chat/dang ngoài danh sách.
    """
    ham = 'disaccharide'
    if chat not in ('saccharose', 'maltose'):
        _loi(ham, "chat ∈ {'saccharose','maltose'}.")
    if chat == 'maltose' and dang not in ('vong', 'mo_vong'):
        _loi(ham, "maltose: dang ∈ {'vong','mo_vong'}.")
    b = [_HEAD]
    bb, P = _vong6(0, 0, c1=('noi', 'xuong'), so=danh_so)
    b += bb
    C1 = P[1]
    O = (C1[0] + 0.45, C1[1] - 0.42)
    if chat == 'saccharose':
        C2 = (O[0] + 0.45, O[1] + 0.42)
        xc = C2[0] + 1.0
        bb, Q = _vong5(xc, C2[1] - 0.05, c2=('noi', 'len'), so=danh_so, mirror=True)
        b += bb
        nhan = 'Liên kết α-1,2-glycoside'
        # nhãn 1 của fructose ở xa C1 glucose: đặt số 1 của glucose như thường
    else:
        C4 = (O[0] + 0.45, O[1] + 0.42)
        x2 = C4[0] + 1.25
        if dang == 'vong':
            bb, Q = _vong6(x2, 0, c1=('song',), c4='noi', so=danh_so)
        else:
            bb, Q = _vong6(x2, 0, c1=('CHO',), c4='noi', so=danh_so, mo_vong=True)
        b += bb
        C2 = Q[4]
        nhan = 'Liên kết α-1,4-glycoside'
    b.append(_net(C1, O, 0, 0.14, mau=_DO))
    b.append(_net(O, C2, 0.14, 0, mau=_DO))
    b.append(_O_do(O))
    if nhan_lien_ket:
        y = 1.75
        b.append(f"\\draw[-{{Stealth[length=4pt]}},line width=0.5pt] ({O[0]:.2f},{y - 0.12:.2f}) -- ({O[0]:.2f},{O[1] + 0.2:.2f});")
        b.append(f"\\node[font=\\small,anchor=south] at ({O[0]:.2f},{y - 0.14:.2f}) {{{_gr(nhan)}}};")
    if ten:
        b.append(f"\\node[font=\\small] at ({(C2[0]) :.2f},-1.45) {{{_gr(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)


def _dau_mach(diem, huong, b):
    """Đầu mạch: O đỏ + nét đứt (mạch còn tiếp). huong=(dx,dy) đơn vị."""
    O = (diem[0] + huong[0] * 0.55, diem[1] + huong[1] * 0.5)
    b.append(_net(diem, O, 0, 0.14, mau=_DO))
    b.append(_O_do(O))
    E = (O[0] + huong[0] * 0.5, O[1] - abs(huong[1]) * 0.0 + huong[1] * 0.45)
    b.append(_net(O, E, 0.14, 0, mau='black', w=0.6, kieu='dashed'))
    return O


def doan_polysaccharide(chat='amylose', so_vong=3, danh_so=True, nhan_lien_ket=True,
                        out='hoa12_polysaccharide', tra_bytes=False):
    """Đoạn mạch polysaccharide kiểu SGK B6 (hai đầu: O đỏ + nét đứt — mạch còn tiếp).

    chat='amylose'    : so_vong đơn vị α-glucose cùng hướng, nối C1–O–C4 (O thấp giữa hai vòng), α-1,4.
    chat='amylopectin': như amylose (so_vong ≥ 3) + một vòng nhánh phía trên vòng giữa, C1 nhánh – O – C6
                        vòng giữa (α-1,6); nhãn α-1,6 và α-1,4.
    chat='cellulose'  : so_vong đơn vị β-glucose nối C1–O–C4, xếp bậc thang đi lên (β-1,4).
    so_vong: 2–4. PHANH: ngoài khoảng; amylopectin cần so_vong lẻ ≥ 3 (vòng giữa có nhánh).
    """
    ham = 'doan_polysaccharide'
    if chat not in ('amylose', 'amylopectin', 'cellulose'):
        _loi(ham, "chat ∈ {'amylose','amylopectin','cellulose'}.")
    if not (2 <= so_vong <= 4):
        _loi(ham, "so_vong 2–4 (hình đoạn mạch; nhiều hơn tràn khổ).")
    if chat == 'amylopectin' and so_vong != 3:
        _loi(ham, "amylopectin: so_vong = 3 (nhánh gắn vào vòng giữa — kiểu SGK).")
    beta = chat == 'cellulose'
    dy = 0.84 if beta else 0.0
    b = [_HEAD]
    O_list = []
    tam = []
    for i in range(so_vong):
        x, y = i * 3.4, i * dy
        tam.append((x, y))
        c6 = 'noi' if (chat == 'amylopectin' and i == 1) else 'OH'
        bb, P = _vong6(x, y, c1=('noi', 'len' if beta else 'xuong'), c4='noi', c6=c6, so=danh_so)
        b += bb
        if i == 0:
            _dau_mach(P[4], (-1, -1) if not beta else (-1, -1), b)
        if i < so_vong - 1:
            C1 = P[1]
            O = (C1[0] + 0.45, C1[1] + (0.42 if beta else -0.42))
            C4n = (O[0] + 0.45, O[1] + (0.42 if beta else 0.42))
            b.append(_net(C1, O, 0, 0.14, mau=_DO))
            b.append(_net(O, C4n, 0.14, 0, mau=_DO))
            b.append(_O_do(O))
            O_list.append(O)
        else:
            _dau_mach(P[1], (1, 1) if beta else (1, -1), b)
        if c6 == 'noi':
            C6 = P['C6']
    if chat == 'amylopectin':
        X = tam[1][0]
        On = (X - 0.15, 1.62)
        b.append(_net(C6, On, 0, 0.14, mau=_DO))
        b.append(_O_do(On))
        C1n = (On[0], 2.5)
        b.append(_net(On, C1n, 0.14, 0, mau=_DO))
        bb, Pn = _vong6(C1n[0] - 1.25, C1n[1], c1=('noi', 'xuong'), c4='noi', so=danh_so)
        b += bb
        _dau_mach(Pn[4], (-1, -1), b)
        if nhan_lien_ket:
            b.append(f"\\draw[-{{Stealth[length=4pt]}},line width=0.5pt] ({On[0] + 1.6:.2f},{On[1]:.2f}) -- ({On[0] + 0.2:.2f},{On[1]:.2f});")
            b.append(f"\\node[font=\\small,anchor=west] at ({On[0] + 1.62:.2f},{On[1]:.2f}) {{Liên kết $\\alpha$-1,6-glycoside}};")
    if nhan_lien_ket:
        tg = 'β' if beta else 'α'
        ylab = (O_list[0][1] - 1.15) if not beta else (O_list[0][1] - 1.0)
        dich = O_list if chat == 'amylopectin' else O_list[:1]
        xs = sum(o[0] for o in dich) / len(dich)
        for o in dich:
            b.append(f"\\draw[-{{Stealth[length=4pt]}},line width=0.5pt] ({o[0]:.2f},{ylab + 0.12:.2f}) -- ({o[0]:.2f},{o[1] - 0.2:.2f});")
        if len(dich) > 1:
            b.append(f"\\draw[line width=0.5pt] ({dich[0][0]:.2f},{ylab + 0.12:.2f}) -- ({dich[-1][0]:.2f},{ylab + 0.12:.2f});")
        anc, xl = ('north west', xs - 0.15) if beta else ('north', xs)
        b.append(f"\\node[font=\\small,anchor={anc}] at ({xl:.2f},{ylab + 0.1:.2f}) {{{_gr('Liên kết ' + tg + '-1,4-glycoside')}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)


def xoan_amylose_iodine(so_vong=4, nhan=True, out='hoa12_xoanIod', tra_bytes=False):
    """Mô hình xoắn amylose (dải xanh lam) bao chuỗi phân tử iodine (đỏ) dọc trục — SGK Hình 6.1.
    so_vong: 3–5 vòng xoắn. nhan: chú "amylose (xoắn)", "iodine". PHANH: so_vong ngoài 3–5."""
    ham = 'xoan_amylose_iodine'
    if not (3 <= so_vong <= 5):
        _loi(ham, "so_vong 3–5.")
    p = 1.4
    L = so_vong * p
    R = 0.85
    b = [r'\begin{tikzpicture}[line cap=round]']

    def doan(t0, t1, mau, w):
        pts = []
        n = 24
        for i in range(n + 1):
            t = t0 + (t1 - t0) * i / n
            pts.append(_p(t, R * math.cos(2 * math.pi * t / p)))
        return f"\\draw[{mau},line width={w}pt] " + ' -- '.join(pts) + ';'
    # nửa sau (sin<0): t/p ∈ (0.5,1) mod 1
    k = 0
    while k * p < L:
        b.append(doan(k * p + 0.5 * p, min(k * p + p, L), 'blue!35!white', 6))
        k += 1
    # iodine dọc trục
    x = 0.25
    while x < L - 0.3:
        b.append(f"\\shade[ball color=red!75!black] ({x:.2f},0) ellipse (0.2 and 0.15);")
        b.append(f"\\shade[ball color=red!75!black] ({x + 0.32:.2f},0) ellipse (0.2 and 0.15);")
        x += 0.8
    k = 0
    while k * p < L:
        b.append(doan(k * p, min(k * p + 0.5 * p, L), 'blue!70!black', 7))
        b.append(doan(k * p, min(k * p + 0.5 * p, L), 'blue!45!cyan', 4.5))
        k += 1
    if nhan:
        b.append(f"\\draw[line width=0.4pt] ({L * 0.55:.2f},{-R - 0.05:.2f}) -- ({L * 0.55 + 0.3:.2f},{-R - 0.5:.2f}) "
                 f"node[anchor=north west,font=\\small,inner sep=1pt] {{amylose (xoắn)}};")
        b.append(f"\\draw[line width=0.4pt] ({L + 0.05:.2f},0) -- ({L + 0.5:.2f},0.5) "
                 f"node[anchor=south west,font=\\small,inner sep=1pt] {{iodine}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)
