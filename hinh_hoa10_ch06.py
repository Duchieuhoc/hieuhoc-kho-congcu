#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa10_ch06.py — ENTRY chương: Hóa học 10 (KNTT) Chương 6 "Tốc độ phản ứng"
#   Hàm KHAI NGHĨA (generator độc lập, Đ5.9 — người soạn khai số liệu/nghĩa, máy bố trí):
#     • do_thi_dong_hoc    : đồ thị lượng chất/nồng độ/thể tích – thời gian (định tính hoặc theo số liệu)
#     • gian_do_nang_luong : giản đồ năng lượng hoạt hoá (có/không xúc tác, toả/thu nhiệt)
#     • xi_lanh_nen_khi    : xi lanh nén khí — áp suất tăng (ưu tiên thấp)
#   Chữ trong hình CHỈ ASCII/công thức; nhãn tiếng Việt máy tự đổi thành số chú thích ①②…
#   và ghi vào .CHU_GIAI (cập nhật theo LẦN GỌI GẦN NHẤT — đọc ngay sau khi gọi hàm).
#   [40d ĐỀ XUẤT · nối 40c] Ông Bụt (Hóa THPT) 2026-12-01.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / hinh_core.py / module khác.
# ═══════════════════════════════════════════════════════════════════
import math
import re
import hinh_core as _HC
from hinh_hoa10_ch01 import _callout, _dan

LOP_MODULE = [10]
CUA_RENDER = {'do_thi_dong_hoc', 'gian_do_nang_luong', 'xi_lanh_nen_khi'}

_PRE = (r'\documentclass[border=5pt]{standalone}'
        r'\usepackage{tikz}\usepackage{amsmath}'
        r'\usetikzlibrary{arrows.meta,decorations.pathmorphing,patterns}'
        r'\begin{document}')


def _doc(body, scale=1.0):
    return (_PRE + f'\\begin{{tikzpicture}}[line join=round,line cap=round,scale={scale}]'
            + body + r'\end{tikzpicture}\end{document}')


# ── HẠ TẦNG NHÃN (chung khuôn 40b–40e) ─────────────────────────────
_SUB = str.maketrans({'₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5',
                      '₆': '6', '₇': '7', '₈': '8', '₉': '9'})
_TO_SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
_SUP = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7',
        '⁸': '8', '⁹': '9', '⁺': '+', '⁻': '-'}


def _tex_hoa(s):
    """'MnO₂' → '$\\mathrm{MnO_{2}}$' ; 'cm³' → '$\\mathrm{cm^{3}}$'. Trả None nếu còn
       ký tự ngoài ASCII (chữ tiếng Việt) — khi đó nhãn phải đi qua chú thích số."""
    if s is None:
        return None
    s = str(s)
    if '$' in s:
        return s if s.isascii() else None
    if re.fullmatch(r"[A-Za-z0-9()\[\]+\-·.₀-₉⁰-⁹⁺⁻]+", s) and re.search(r"[A-Z]", s):
        s = re.sub(r"(?<=[A-Za-z)\]])(\d+)", lambda m: m.group(1).translate(_TO_SUB), s)
    out = ''
    i = 0
    while i < len(s):
        c = s[i]
        if c in '₀₁₂₃₄₅₆₇₈₉':
            j = i
            while j < len(s) and s[j] in '₀₁₂₃₄₅₆₇₈₉':
                j += 1
            out += '_{' + s[i:j].translate(_SUB) + '}'
            i = j
            continue
        if c in _SUP:
            j = i
            while j < len(s) and s[j] in _SUP:
                j += 1
            out += '^{' + ''.join(_SUP[x] for x in s[i:j]) + '}'
            i = j
            continue
        if c == '→':
            out += r'\rightarrow '
        elif c == '−':
            out += '-'
        elif c == ' ':
            out += r'\ '
        elif c in '%#&':
            out += '\\' + c
        else:
            out += c
        i += 1
    if not out.isascii():
        return None
    return r'$\mathrm{' + out + '}$'


class _Nhan:
    """Gom nhãn: nhãn in được (ASCII/công thức) → in thẳng; nhãn tiếng Việt → số chú
       thích ①②… trên hình + dòng chú giải (hàm gắn vào .CHU_GIAI sau mỗi lần gọi)."""
    def __init__(self, bat_dau=1):
        self.cg = {}
        self.n = bat_dau - 1

    def so(self, s):
        self.n += 1
        self.cg[self.n] = str(s)
        return self.n

    def node(self, s, x, y, style='font=\\small', ep_so=False):
        t = None if ep_so else _tex_hoa(s)
        if t is not None:
            return f"\\node[{style}] at ({x:.3f},{y:.3f}) {{{t}}};"
        return _callout(x, y, self.so(s))


def _so_vn(v, chu_so=None):
    """Số kiểu Việt Nam: 0.5 → '0,5' ; 12.0 → '12'."""
    if chu_so is None:
        t = ('%g' % v)
    else:
        t = f"{v:.{chu_so}f}"
    return t.replace('.', '{,}')


def _gan_chu_giai(fn, cg):
    fn.CHU_GIAI = dict(cg)


# ═══════════════════════════════════════════════════════════════════
# 1. do_thi_dong_hoc
# ═══════════════════════════════════════════════════════════════════
def _noi_don_dieu(P, n=24):
    """Nội suy Hermite đơn điệu (Fritsch–Carlson) — đường cong mượt KHÔNG vượt quá số liệu
       (đoạn ngang giữ ngang, không 'võng' giả)."""
    if len(P) < 3:
        return P
    xs = [p[0] for p in P]
    ys = [p[1] for p in P]
    k = len(P)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(k - 1)]
    m = [d[0]] + [0.0] * (k - 2) + [d[-1]]
    for i in range(1, k - 1):
        m[i] = 0.0 if d[i - 1] * d[i] <= 0 else (d[i - 1] + d[i]) / 2
    for i in range(k - 1):
        if d[i] == 0:
            m[i] = m[i + 1] = 0.0
            continue
        a, b = m[i] / d[i], m[i + 1] / d[i]
        s = a * a + b * b
        if s > 9:
            t = 3 / math.sqrt(s)
            m[i], m[i + 1] = t * a * d[i], t * b * d[i]
    out = []
    for i in range(k - 1):
        h = xs[i + 1] - xs[i]
        for j in range(n):
            t = j / n
            h00 = 2 * t ** 3 - 3 * t ** 2 + 1
            h10 = t ** 3 - 2 * t ** 2 + t
            h01 = -2 * t ** 3 + 3 * t ** 2
            h11 = t ** 3 - t ** 2
            out.append((xs[i] + t * h, h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]))
    out.append(P[-1])
    return out


def _truc_tu_dong(vmin, vmax):
    span = vmax - vmin if vmax > vmin else 1.0
    raw = span / 5
    mu = 10 ** math.floor(math.log10(raw))
    for f in (1, 2, 2.5, 5, 10):
        if f * mu >= raw:
            buoc = f * mu
            break
    return (0 if vmin >= 0 else math.floor(vmin / buoc) * buoc,
            math.ceil(vmax / buoc - 1e-9) * buoc, buoc)


def do_thi_dong_hoc(duong=None, diem=None, dinh_tinh=False, truc_x=None, truc_y=None,
                    nhan_truc=('n', 't'), noi='muot', giong=None, rong=7.0, cao=4.6,
                    out='hoa10_dongHoc', tra_bytes=False):
    """Đồ thị động học (lượng chất / nồng độ / thể tích khí – thời gian). Khai MỘT trong hai:
       • duong: list dict đường MÔ HÌNH {'ten': nhãn, 'dang': 'tang'|'giam', 'dau': y(0),
         'tiem_can': y(∞), 'toc': k (tuỳ chọn), 'net': 'lien'|'dut'} — máy vẽ y = tc + (dau−tc)·e^(−kt).
         Mặc định 'tang' đi từ 0, 'giam' về 0. Dùng cho hình định tính (dinh_tinh=True) và
         câu so sánh tốc độ (k lớn = dốc hơn) / lượng sản phẩm cuối (tiem_can).
       • diem: số liệu thực nghiệm — list (x, y) (một đường) hoặc list dict {'ten', 'diem': [...],
         'net'}; máy nối theo noi='muot' (nội suy đơn điệu, KHÔNG vượt số liệu) | 'gap' (gấp khúc),
         đánh chấm tại điểm số liệu.
       truc_x / truc_y = (min, max, buoc) — bỏ trống máy tự chọn. dinh_tinh=True: không ghi số trên trục.
       nhan_truc = (nhãn trục đứng, nhãn trục ngang); nhãn tiếng Việt máy tự đổi thành số chú thích
       (đọc .CHU_GIAI sau khi gọi). giong=(x, y) hoặc list: đường gióng nét đứt từ điểm xuống hai trục.
       PHANH: 'tang' cần tiem_can > dau, 'giam' cần tiem_can < dau; số liệu x tăng ngặt;
       mọi điểm/tiệm cận nằm trong khung trục."""
    if (duong is None) == (diem is None):
        raise ValueError("[PHANH do_thi_dong_hoc] khai đúng MỘT trong hai: duong (mô hình) hoặc diem (số liệu).")
    N = _Nhan()
    series = []                         # list (ten, [(x,y)...], net, cham)
    if duong is not None:
        if isinstance(duong, dict):
            duong = [duong]
        xmax_mh = truc_x[1] if truc_x else 10.0
        for d in duong:
            dang = d.get('dang')
            if dang not in ('tang', 'giam'):
                raise ValueError(f"[PHANH do_thi_dong_hoc] dang phải 'tang'|'giam', khai {dang!r}.")
            tc = d.get('tiem_can', 1.0 if dang == 'tang' else 0.0)
            y0 = d.get('dau', 0.0 if dang == 'tang' else 1.0)
            if dang == 'tang' and not tc > y0:
                raise ValueError("[PHANH do_thi_dong_hoc] đường 'tang' cần tiem_can > dau.")
            if dang == 'giam' and not tc < y0:
                raise ValueError("[PHANH do_thi_dong_hoc] đường 'giam' cần tiem_can < dau.")
            x_lo = truc_x[0] if truc_x else 0.0
            k = d.get('toc', 4.0 / (xmax_mh - x_lo))
            if k <= 0:
                raise ValueError("[PHANH do_thi_dong_hoc] toc (k) phải > 0.")
            P = [(x_lo + (xmax_mh - x_lo) * i / 80,
                  tc + (y0 - tc) * math.exp(-k * (xmax_mh - x_lo) * i / 80)) for i in range(81)]
            series.append((d.get('ten'), P, d.get('net', 'lien'), False))
    else:
        if diem and isinstance(diem[0], dict):
            ds = diem
        else:
            ds = [{'ten': None, 'diem': diem}]
        for s in ds:
            P = [(float(a), float(b)) for a, b in s['diem']]
            if any(P[i + 1][0] <= P[i][0] for i in range(len(P) - 1)):
                raise ValueError("[PHANH do_thi_dong_hoc] hoành độ số liệu phải tăng ngặt.")
            Q = _noi_don_dieu(P) if (s.get('noi', noi) == 'muot') else P
            series.append((s.get('ten'), (P, Q), s.get('net', 'lien'), True))
    allx = [p[0] for s in series for p in (s[1][0] if s[3] else s[1])]
    ally = [p[1] for s in series for p in (s[1][0] if s[3] else s[1])]
    if truc_x is None:
        truc_x = _truc_tu_dong(min(0, min(allx)), max(allx))
    if truc_y is None:
        truc_y = _truc_tu_dong(min(0, min(ally)), max(ally) * 1.1)
    x0, x1, bx = truc_x
    y0, y1, by = truc_y
    if any(not (x0 - 1e-9 <= x <= x1 + 1e-9) for x in allx) or any(not (y0 - 1e-9 <= y <= y1 + 1e-9) for y in ally):
        raise ValueError("[PHANH do_thi_dong_hoc] có điểm/tiệm cận nằm ngoài khung trục — nới truc_x/truc_y.")
    X = lambda x: (x - x0) / (x1 - x0) * rong
    Y = lambda y: (y - y0) / (y1 - y0) * cao
    b = ""
    if not dinh_tinh:
        v = x0 + bx
        while v <= x1 + 1e-9:
            b += f"\\draw[black!12] ({X(v):.3f},0) -- ({X(v):.3f},{cao:.3f});"
            b += f"\\draw ({X(v):.3f},0) -- ({X(v):.3f},-0.08) node[below,font=\\footnotesize] {{${_so_vn(round(v, 6))}$}};"
            v += bx
        v = y0 + by
        while v <= y1 + 1e-9:
            b += f"\\draw[black!12] (0,{Y(v):.3f}) -- ({rong:.3f},{Y(v):.3f});"
            b += f"\\draw (0,{Y(v):.3f}) -- (-0.08,{Y(v):.3f}) node[left,font=\\footnotesize] {{${_so_vn(round(v, 6))}$}};"
            v += by
        b += f"\\node[below left,font=\\footnotesize] at (0,0) {{${_so_vn(x0) if x0 == y0 else '0'}$}};"
    else:
        b += "\\node[below left,font=\\footnotesize] at (0,0) {$O$};"
    b += f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] (0,0) -- ({rong + 0.45:.3f},0);"
    b += f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] (0,0) -- (0,{cao + 0.45:.3f});"
    ny, nx = nhan_truc
    b += N.node(ny, 0.0, cao + 0.75, 'font=\\small,anchor=south west')
    b += N.node(nx, rong + 0.55, -0.35, 'font=\\small,anchor=north east')
    MAU = ['black', 'black!55', 'black', 'black!55']
    nhan_cuoi = []
    for i, (ten, P, net, cham) in enumerate(series):
        pts, Q = (P if cham else (P, P))
        st = 'dashed' if net == 'dut' else 'solid'
        b += (f"\\draw[{MAU[i % 4]},line width=1.1pt,{st}] "
              + " -- ".join(f"({X(x):.3f},{Y(y):.3f})" for x, y in Q) + ";")
        if cham:
            for x, y in pts:
                b += f"\\fill[{MAU[i % 4]}] ({X(x):.3f},{Y(y):.3f}) circle (1.6pt);"
        if ten:
            xe, ye = Q[-1]
            nhan_cuoi.append([Y(ye), X(xe), Y(ye), ten])
    # nhãn cuối đường: giãn dọc ≥ 0.4 khi các đường dồn về cùng tiệm cận (tránh đè chữ)
    nhan_cuoi.sort(key=lambda t: t[0])
    for k in range(1, len(nhan_cuoi)):
        nhan_cuoi[k][0] = max(nhan_cuoi[k][0], nhan_cuoi[k - 1][0] + 0.4)
    for yl, xe_, ye_, ten in nhan_cuoi:
        b += (f"\\draw[black!50] ({xe_:.3f},{ye_:.3f}) -- ({xe_+0.3:.3f},{yl:.3f});" + N.node(ten, xe_ + 0.4, yl, 'font=\\small,anchor=west'))
    if giong:
        gl = [giong] if isinstance(giong[0], (int, float)) else giong
        for gx, gy in gl:
            b += (f"\\draw[dashed,black!70] ({X(gx):.3f},0) -- ({X(gx):.3f},{Y(gy):.3f}) -- (0,{Y(gy):.3f});")
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(do_thi_dong_hoc, N.cg)
    return p


do_thi_dong_hoc.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 2. gian_do_nang_luong
# ═══════════════════════════════════════════════════════════════════
def _bo(xa, ya, xb, yb, xp, yp):
    """Đường cong một 'đồi' từ (xa,ya) qua đỉnh (xp,yp) tới (xb,yb)."""
    return (f"({xa:.2f},{ya:.2f}) .. controls ({xa + 0.55*(xp-xa):.2f},{ya:.2f}) and "
            f"({xp - 0.45*(xp-xa):.2f},{yp:.2f}) .. ({xp:.2f},{yp:.2f}) .. controls "
            f"({xp + 0.45*(xb-xp):.2f},{yp:.2f}) and ({xb - 0.55*(xb-xp):.2f},{yb:.2f}) .. ({xb:.2f},{yb:.2f})")


def gian_do_nang_luong(toa_nhiet=True, xuc_tac=False, so_giai_doan=1, nhan=None,
                       hien_Ea=True, hien_dH=True, out='hoa10_gianDoE', tra_bytes=False):
    """Giản đồ năng lượng – tiến trình phản ứng. Mức chất đầu và sản phẩm nằm ngang; đường
       cong qua trạng thái chuyển tiếp (đỉnh). toa_nhiet=True: sản phẩm THẤP hơn chất đầu
       (ΔH < 0); False: cao hơn. xuc_tac=True: thêm đường NÉT ĐỨT có đỉnh THẤP hơn (Ea giảm);
       so_giai_doan=2: đường có xúc tác gồm 2 đồi (qua hợp chất trung gian).
       nhan: list ≤ 3 nhãn ASCII đặt tại [chất đầu, đỉnh, sản phẩm] (vd ['A','B','C'] hoặc công thức).
       hien_Ea / hien_dH: mũi tên Ea (và Ea' khi có xúc tác), ΔH. Trục: ① năng lượng, ② tiến trình
       (xem .CHU_GIAI). PHANH: đỉnh có xúc tác < đỉnh không xúc tác; mức đầu/cuối khớp toa_nhiet."""
    if so_giai_doan not in (1, 2):
        raise ValueError("[PHANH gian_do] so_giai_doan chỉ 1 hoặc 2.")
    if so_giai_doan == 2 and not xuc_tac:
        raise ValueError("[PHANH gian_do] so_giai_doan=2 chỉ dùng cho đường CÓ xúc tác (xuc_tac=True).")
    N = _Nhan()
    yA = 2.0
    yC = 1.0 if toa_nhiet else 3.0
    yP = 4.6
    yPc = 3.5
    if not (yPc < yP and max(yA, yC) < yPc):
        raise ValueError("[PHANH gian_do] đỉnh xúc tác phải thấp hơn đỉnh thường và cao hơn hai mức.")
    b = "\\draw[-{Stealth[length=5pt]},line width=0.8pt] (0,0) -- (7.4,0);"
    b += "\\draw[-{Stealth[length=5pt]},line width=0.8pt] (0,0) -- (0,5.4);"
    b += _callout(-0.3, 5.45, N.so('Năng lượng'))
    b += _callout(7.55, -0.3, N.so('Tiến trình phản ứng'))
    b += f"\\draw[line width=1.2pt] (0.4,{yA}) -- (1.5,{yA});"
    b += f"\\draw[line width=1.2pt] (5.5,{yC}) -- (6.6,{yC});"
    b += f"\\draw[line width=1.2pt] {_bo(1.5, yA, 5.5, yC, 3.5, yP)};"
    if xuc_tac:
        if so_giai_doan == 1:
            b += f"\\draw[line width=1.1pt,dashed] {_bo(1.5, yA, 5.5, yC, 3.5, yPc)};"
        else:
            ym = (yA + yC) / 2 + 0.55
            b += f"\\draw[line width=1.1pt,dashed] {_bo(1.5, yA, 3.5, ym, 2.5, yPc)};"
            b += f"\\draw[line width=1.1pt,dashed] {_bo(3.5, ym, 5.5, yC, 4.5, yPc - 0.15)};"
    if hien_Ea:
        b += f"\\draw[densely dotted] (0.65,{yA}) -- (0.65,{yP}) -- (3.5,{yP});"
        b += f"\\draw[{{Stealth[length=4pt]}}-{{Stealth[length=4pt]}}] (0.65,{yA}) -- (0.65,{yP}) node[midway,left,font=\\small] {{$E_a$}};"
        if xuc_tac:
            b += f"\\draw[densely dotted] (1.15,{yPc}) -- ({2.5 if so_giai_doan == 2 else 3.5},{yPc});"
            b += f"\\draw[{{Stealth[length=4pt]}}-{{Stealth[length=4pt]}}] (1.15,{yA}) -- (1.15,{yPc}) node[midway,left,font=\\small] {{$E_a'$}};"
    if hien_dH:
        b += f"\\draw[densely dotted] (1.5,{yA}) -- (6.2,{yA});"
        b += f"\\draw[-{{Stealth[length=5pt]}}] (6.2,{yA}) -- (6.2,{yC}) node[midway,right,font=\\small] {{$\\Delta_r H$}};"
    if nhan:
        if len(nhan) > 3:
            raise ValueError("[PHANH gian_do] nhan tối đa 3: [chất đầu, đỉnh, sản phẩm].")
        vt = [(1.0, yA + 0.3), (3.5, yP + 0.3), (6.05, yC + 0.3)]
        for t, (x, y) in zip(nhan, vt):
            if t:
                b += N.node(t, x, y, 'font=\\small')
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(gian_do_nang_luong, N.cg)
    return p


gian_do_nang_luong.CHU_GIAI = {1: 'Năng lượng', 2: 'Tiến trình phản ứng'}


# ═══════════════════════════════════════════════════════════════════
# 3. xi_lanh_nen_khi
# ═══════════════════════════════════════════════════════════════════
CHU_GIAI_XI_LANH = {1: 'Pít-tông', 2: 'Khí trước khi nén', 3: 'Khí sau khi nén (áp suất tăng)'}


def xi_lanh_nen_khi(out='hoa10_xilanh', tra_bytes=False):
    """Hai xi lanh cạnh nhau: trái — pít-tông cao, phân tử khí thưa; phải — pít-tông bị đẩy
       xuống (mũi tên lực), CÙNG số phân tử dồn trong thể tích nhỏ hơn ⇒ nồng độ/áp suất tăng.
       Không tham số (hình định tính). Chú thích ①–③ (.CHU_GIAI)."""
    import random
    rnd = random.Random(7)
    b = ""
    so = 14
    for cx, htop in ((0.0, 3.0), (3.2, 1.6)):
        b += f"\\draw[line width=1.1pt] ({cx-0.8},3.6) -- ({cx-0.8},0) -- ({cx+0.8},0) -- ({cx+0.8},3.6);"
        b += f"\\fill[black!35] ({cx-0.78},{htop}) rectangle ({cx+0.78},{htop+0.22});"
        b += f"\\draw[line width=2pt,black!60] ({cx},{htop+0.22}) -- ({cx},4.1);"
        pts = []
        while len(pts) < so:
            x = rnd.uniform(cx - 0.65, cx + 0.65)
            y = rnd.uniform(0.15, htop - 0.15)
            if all((x - a) ** 2 + (y - c) ** 2 > 0.045 for a, c in pts):
                pts.append((x, y))
        for x, y in pts:
            b += f"\\fill[black!75] ({x:.3f},{y:.3f}) circle (2.2pt);"
    b += "\\draw[-{Stealth[length=6pt]},line width=1.4pt] (3.2,4.7) -- (3.2,4.15);"
    b += "\\draw[-{Stealth[length=7pt]},line width=1.2pt] (1.15,1.8) -- (2.05,1.8);"
    b += _dan(0.78, 3.1, 1.4, 3.6) + _callout(1.55, 3.7, 1)
    b += _dan(-0.5, 1.0, -1.3, 1.0) + _callout(-1.45, 1.0, 2)
    b += _dan(3.95, 0.8, 4.4, 0.8) + _callout(4.55, 0.8, 3)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


xi_lanh_nen_khi.CHU_GIAI = CHU_GIAI_XI_LANH
