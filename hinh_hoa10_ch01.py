#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa10_ch01.py — ENTRY chương: Hóa học 10 (KNTT) Chương 1 "Cấu tạo nguyên tử"
#   Module hình Hóa THPT đầu tiên — TÁCH TÊN khỏi hinh_hoa_chNN (Hóa THCS/KHTN).
#   Hàm KHAI NGHĨA (generator độc lập, NGHĨA-THUẦN — người soạn chỉ khai nghĩa,
#   máy tự bố trí; Đ5.9):
#     • o_orbital          : ô orbital theo phân lớp (B03, B04, đề KT…) — PHANH Pauli/Hund/số ô/số e
#     • pho_khoi_luong     : phổ khối lượng dạng vạch (B02 Cl, Ne; mọi bài đồng vị)
#     • ong_tia_am_cuc     : TN Thomson phát hiện electron (B01)
#     • thi_nghiem_la_vang : TN Rutherford bắn phá lá vàng — bố trí (B01)
#     • mo_phong_la_vang   : mô phỏng đường đi hạt α qua lá vàng (B01, câu hỏi 2)
#     • dang_orbital       : hình dạng AO s / px / py / pz trên hệ trục 3D (B03)
#     • dam_may_electron   : mô hình đám mây electron nguyên tử H (B03)
#     • ki_hieu_nguyen_tu  : sơ đồ chú giải kí hiệu ^A_Z X (B02)
#     • chu_giai_cau_hinh  : sơ đồ chú giải kí hiệu 1s^1 (B03)
#   GỌI LẠI (không viết mới — quy ước sửa kho bậc ②): mô hình hành tinh
#   → hinh_hoa_ch01.mo_hinh_hanh_tinh ; mô hình đồng vị H (protium/deuterium/tritium)
#   → hinh_hoa_ch01.nguyen_tu_hat_nhan(1, 0|1|2, [1]).
#   Text trong hình CHỈ ASCII/ký hiệu hoá/toán; chữ tiếng Việt in ở Word qua .CHU_GIAI
#   (số chú thích tròn ①②③ trên hình ↔ dòng chú giải dưới hình).
#   [40a ĐỀ XUẤT · nối 39a] Ông Bụt (Hóa THPT) 2026-12-01.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / hinh_core.py / module khác.
# ═══════════════════════════════════════════════════════════════════
import math
import random
import re
import hinh_core as _HC

LOP_MODULE = [10]
CUA_RENDER = {'o_orbital', 'pho_khoi_luong', 'ong_tia_am_cuc', 'thi_nghiem_la_vang',
              'mo_phong_la_vang', 'dang_orbital', 'dam_may_electron',
              'ki_hieu_nguyen_tu', 'chu_giai_cau_hinh'}
# Hàm prefix '_' = HẠ TẦNG (ẩn khỏi bản phát — Đ5.9). Còn lại = KHAI NGHĨA.

_PRE = (r'\documentclass[border=5pt]{standalone}'
        r'\usepackage{tikz}\usepackage{amsmath}'
        r'\usetikzlibrary{arrows.meta,decorations.pathmorphing,shapes.geometric}'
        r'\definecolor{thuytinh}{RGB}{90,120,140}'
        r'\definecolor{tia}{RGB}{200,30,40}'
        r'\definecolor{vang}{RGB}{226,170,40}'
        r'\definecolor{vangnhat}{RGB}{250,226,150}'
        r'\definecolor{xanhAO}{RGB}{70,130,200}'
        r'\definecolor{man}{RGB}{240,205,90}'
        r'\definecolor{duong}{RGB}{40,60,170}'
        r'\definecolor{am}{RGB}{30,130,60}'
        r'\definecolor{hop}{RGB}{60,60,64}'
        r'\begin{document}')


def _doc(body, scale=1.0):
    return (_PRE + f'\\begin{{tikzpicture}}[line join=round,line cap=round,scale={scale}]'
            + body + r'\end{tikzpicture}\end{document}')


def _callout(x, y, n):
    return (f"\\node[circle,draw,fill=white,line width=0.8pt,inner sep=1.3pt,"
            f"font=\\scriptsize\\bfseries] at ({x:.3f},{y:.3f}) {{{n}}};")


def _dan(x0, y0, x1, y1):
    """Đường dẫn mảnh từ chi tiết (x0,y0) tới số chú thích (x1,y1)."""
    return f"\\draw[black!65,line width=0.5pt] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});"


# ═══════════════════════════════════════════════════════════════════
# 1. o_orbital — Ô ORBITAL (⭐ hàm dùng nhiều nhất Hóa 10)
# ═══════════════════════════════════════════════════════════════════
_SO_O = {'s': 1, 'p': 3, 'd': 5, 'f': 7}
_RE_NHAN = re.compile(r'^\s*(\d)\s*([spdf])\s*\^?\s*\{?(\d+)?\}?\s*$')


def _tach_o(chuoi):
    """'↑↓' → ['ud'] ; '↑|↑|↑' → ['u','u','u'] ; 'ud| |' → ['ud','','']. Chấp nhận ↑↓ hoặc u/d."""
    t = (chuoi or '').replace('↑', 'u').replace('↓', 'd')
    o = [x.strip() for x in t.split('|')]
    for x in o:
        if any(c not in 'ud' for c in x):
            raise ValueError(f"[PHANH o_orbital] ký tự lạ trong ô '{x}' (chỉ ↑ ↓ / u d / trống).")
    return o


def _phanh_o(nhan, o, cho_phep_sai):
    for x in o:
        if len(x) > 2:
            raise ValueError(f"[PHANH o_orbital] ô '{x}' có {len(x)} e > 2 (nguyên lí Pauli).")
        if not cho_phep_sai and len(x) == 2 and x != 'ud':
            raise ValueError(f"[PHANH o_orbital] ô '{x}': 2 e phải ngược chiều, ↑ viết trước "
                             f"(dùng cho_phep_sai=True nếu CỐ Ý vẽ phương án sai).")
    if not cho_phep_sai:
        # Quy tắc Hund + quy ước SGK: điền ↑ lần lượt từ trái, đủ 1 e/ô rồi mới ghép đôi
        tong = sum(len(x) for x in o)
        n = len(o)
        chuan = (['u'] * tong + [''] * (n - tong)) if tong <= n else \
                (['ud'] * (tong - n) + ['u'] * (2 * n - tong))
        if o != chuan:
            raise ValueError(f"[PHANH o_orbital] {nhan or 'ô'}: sai quy tắc Hund / thứ tự điền "
                             f"(đúng: {'|'.join(x or ' ' for x in chuan)}); "
                             f"dùng cho_phep_sai=True nếu CỐ Ý vẽ phương án sai.")
    if nhan:
        m = _RE_NHAN.match(nhan)
        if not m:
            raise ValueError(f"[PHANH o_orbital] nhãn '{nhan}' không dạng '2p^3'.")
        n_lop, pl, so_e = int(m.group(1)), m.group(2), m.group(3)
        if len(o) != _SO_O[pl]:
            raise ValueError(f"[PHANH o_orbital] phân lớp {n_lop}{pl} phải có {_SO_O[pl]} ô, khai {len(o)}.")
        if ({'s': 1, 'p': 2, 'd': 3, 'f': 4}[pl] > n_lop):
            raise ValueError(f"[PHANH o_orbital] không tồn tại phân lớp {n_lop}{pl}.")
        if so_e is not None and not cho_phep_sai:
            tong = sum(len(x) for x in o)
            if tong != int(so_e):
                raise ValueError(f"[PHANH o_orbital] {nhan}: nhãn ghi {so_e} e nhưng ô chứa {tong} e.")


def _nhan_tex(nhan):
    m = _RE_NHAN.match(nhan)
    n, pl, e = m.group(1), m.group(2), m.group(3)
    return f"${n}{pl}" + (f"^{{{e}}}$" if e else "$")


def o_orbital(phan_lop, nhan_duoi=True, cho_phep_sai=False, canh=0.62,
              out='hoa10_oorb', tra_bytes=False):
    """Ô orbital theo phân lớp. Khai NGHĨA, máy tự xếp ô + mũi tên.
       phan_lop: list (nhan, chuoi) — nhan dạng '2p^3' (hoặc None nếu chỉ vẽ ô trần,
                 vd phương án trắc nghiệm); chuoi: các ô ngăn bởi '|', mỗi ô gồm ↑/↓
                 (hoặc u/d), ô trống để ''/' '. Vd [('1s^2','↑↓'), ('2p^3','↑|↑|↑')].
       nhan_duoi: in nhãn phân lớp (1s², 2p³…) dưới mỗi khối.
       cho_phep_sai=True: CHO PHÉP vẽ cấu hình SAI có chủ đích (↑↑ trong 1 ô, ↓ trước ↑,
                 số e lệch nhãn) — CHỈ dùng cho phương án nhiễu / câu hỏi 'cách nào sai'.
                 Mặc định PHANH chặn (Pauli + Hund/điền ↑ từ trái + số ô theo phân lớp + số e khớp nhãn).
       Mũi tên: ô 1 e → mũi tên giữa ô; ô 2 e → hai mũi tên lệch trái/phải theo đúng
       thứ tự khai."""
    if not phan_lop:
        raise ValueError("[PHANH o_orbital] phan_lop rỗng.")
    a = canh
    gap = 0.38 * a / 0.62
    x = 0.0
    body = ""
    for nhan, chuoi in phan_lop:
        o = _tach_o(chuoi)
        _phanh_o(nhan, o, cho_phep_sai)
        x0 = x
        for spin in o:
            body += f"\\draw[line width=0.9pt] ({x:.3f},0) rectangle ({x+a:.3f},{a:.3f});"
            if len(spin) == 1:
                xs = [x + a / 2]
            elif len(spin) == 2:
                xs = [x + a * 0.33, x + a * 0.67]
            else:
                xs = []
            for xx, c in zip(xs, spin):
                if c == 'u':
                    body += (f"\\draw[-{{Stealth[length=4pt,width=3.5pt]}},line width=0.95pt] "
                             f"({xx:.3f},{a*0.12:.3f}) -- ({xx:.3f},{a*0.88:.3f});")
                else:
                    body += (f"\\draw[-{{Stealth[length=4pt,width=3.5pt]}},line width=0.95pt] "
                             f"({xx:.3f},{a*0.88:.3f}) -- ({xx:.3f},{a*0.12:.3f});")
            x += a
        if nhan and nhan_duoi:
            body += f"\\node[below,font=\\small] at ({(x0+x)/2:.3f},-0.02) {{{_nhan_tex(nhan)}}};"
        x += gap
    return _HC.render_tikz_doc(_doc(body), out, tra_bytes)


o_orbital.CHU_GIAI = {}   # ô orbital tự giải nghĩa (nhãn phân lớp in sẵn) — không cần chú thích chữ


# ═══════════════════════════════════════════════════════════════════
# 2. pho_khoi_luong — PHỔ KHỐI LƯỢNG DẠNG VẠCH
# ═══════════════════════════════════════════════════════════════════
def pho_khoi_luong(vach, x_min=None, x_max=None, buoc_x=None, rong=7.5, cao=4.2,
                   out='hoa10_pho', tra_bytes=False):
    """Phổ khối lượng: trục tung % số nguyên tử (0–100, vạch 25), trục hoành m/z.
       vach: list (A, Z, ki_hieu, phan_tram) — vd [(35,17,'Cl',75.77),(37,17,'Cl',24.23)].
       Máy tự đặt vạch đứng tại m/z = A, cao = %, nhãn ^A_Z X (x,xx%) — nhãn vạch thấp
       (< 5%) tự kéo đường dẫn lên trên cho khỏi đè trục.
       Trục hoành mặc định CO GỌN quanh vùng vạch: x_min = A_min − 2, x_max = A_max + 2,
       vạch chia 1 (khi khoảng ≤ 14) — có kí hiệu ngắt trục // sát gốc khi x_min > 0.
       PHANH: tổng % = 100 (±0,5); cùng Z; A tăng dần không trùng; 0 < % ≤ 100.
       [40h] phan_tram nhận SỐ hoặc CHUỖI ("10,00", "90,0"): chuỗi in NGUYÊN VĂN trên nhãn
       (giữ đủ chữ số như đề); số → in tối đa 2 chữ số thập phân, bỏ số 0 cuối (như cũ).
       [40h] Vạch kề nhau (Mg 24/25/26, Si 28/29/30): nhãn tự nâng so le + đường dẫn — KHÔNG cần tăng rong."""
    if not vach:
        raise ValueError("[PHANH pho] chưa khai vạch.")
    _nhan_goc = {}
    _v2 = []
    for A_, Z_, kh_, pt_ in vach:
        if isinstance(pt_, str):
            _nhan_goc[A_] = pt_.strip()
            pt_ = float(pt_.strip().replace(',', '.'))
        _v2.append((A_, Z_, kh_, pt_))
    vach = _v2
    Zs = {v[1] for v in vach}
    if len(Zs) != 1:
        raise ValueError(f"[PHANH pho] các đồng vị phải cùng Z, khai {sorted(Zs)}.")
    As = [v[0] for v in vach]
    if len(set(As)) != len(As):
        raise ValueError("[PHANH pho] trùng số khối.")
    tong = sum(v[3] for v in vach)
    if abs(tong - 100) > 0.5:
        raise ValueError(f"[PHANH pho] tổng % = {tong} ≠ 100.")
    if any(not (0 < v[3] <= 100) for v in vach):
        raise ValueError("[PHANH pho] % ngoài (0;100].")
    if x_min is None:
        x_min = max(min(As) - 2, 0)
    if x_max is None:
        x_max = max(As) + 2
    if not (x_min < min(As) and max(As) < x_max):
        raise ValueError("[PHANH pho] vạch nằm ngoài [x_min; x_max].")
    if buoc_x is None:
        buoc_x = 1 if x_max - x_min <= 14 else 5
    gap = 0.6 if x_min > 0 else 0.0          # đoạn trục dành cho kí hiệu ngắt
    sx = (rong - gap) / (x_max - x_min)
    X = lambda m: gap + (m - x_min) * sx
    sy = cao / 100.0
    b = ""
    b += f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] (0,0) -- ({rong+0.5:.3f},0);"
    b += f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] (0,0) -- (0,{cao+0.5:.3f});"
    b += f"\\node[below left,font=\\small] at (0,0) {{$0$}};"
    if gap:
        g = gap / 2
        b += (f"\\fill[white] ({g-0.09:.3f},-0.12) rectangle ({g+0.09:.3f},0.12);"
              f"\\draw[line width=0.7pt] ({g-0.14:.3f},-0.14) -- ({g-0.02:.3f},0.14);"
              f"\\draw[line width=0.7pt] ({g+0.02:.3f},-0.14) -- ({g+0.14:.3f},0.14);")
    t0 = int(math.ceil(x_min / buoc_x) * buoc_x)
    for t in range(t0, x_max + 1, buoc_x):
        if t == 0:
            continue
        b += f"\\draw ({X(t):.3f},0) -- ({X(t):.3f},-0.08);"
        b += f"\\node[below,font=\\small] at ({X(t):.3f},-0.08) {{${t}$}};"
    for t in (25, 50, 75, 100):
        b += f"\\draw (0,{t*sy:.3f}) -- (-0.08,{t*sy:.3f});"
        b += f"\\node[left,font=\\small] at (-0.08,{t*sy:.3f}) {{${t}$}};"
    b += f"\\node[right,font=\\small] at ({rong+0.5:.3f},0) {{$m/z$}};"
    b += f"\\node[above,font=\\small] at (0,{cao+0.5:.3f}) {{$\\%$}};"
    # [40h] CHỐNG CHỒNG NHÃN: đặt nhãn từ PHẢI sang TRÁI; nhãn nào đè nhãn đã đặt (vạch kề nhau,
    #   vd Mg 24/25/26 hay Si 28/29/30) thì nâng lên trên nhãn kia + kéo đường dẫn thẳng từ đỉnh vạch
    #   của chính nó (đường dẫn nằm bên trái các nhãn đã đặt nên không cắt chữ).
    _da_dat = []
    for A, Z, kh, pt in sorted(vach, key=lambda v: -v[0]):
        x = X(A)
        h = pt * sy
        b += f"\\draw[line width=1.6pt] ({x:.3f},0) -- ({x:.3f},{h:.3f});"
        pts = _nhan_goc.get(A) or f"{pt:.2f}".rstrip('0').rstrip('.')
        pts = pts.replace('.', ',').replace(',', '{,}')
        lab = f"${{}}^{{{A}}}_{{{Z}}}\\mathrm{{{kh}}}$ $({pts}\\%)$"
        rong_nhan = 0.8 + 0.15 * len(kh + pts.replace('{,}', ','))
        y = h + 1.25 if pt < 5 else h
        doi = True
        while doi:
            doi = False
            for (xa, xb, yy) in _da_dat:
                if x < xb and x + rong_nhan > xa and abs(y - yy) < 0.42:
                    y = yy + 0.45
                    doi = True
        _da_dat.append((x, x + rong_nhan, y))
        if y != h:
            b += _dan(x, h, x + 0.12, y)
            b += f"\\node[above right,font=\\footnotesize,inner sep=1pt] at ({x+0.05:.3f},{y:.3f}) {{{lab}}};"
        else:
            b += f"\\node[above right,font=\\footnotesize,inner sep=1pt] at ({x:.3f},{h:.3f}) {{{lab}}};"
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


pho_khoi_luong.CHU_GIAI = {
    '%': 'Tỉ lệ % số nguyên tử',
    'm/z': 'm là khối lượng, z là số đơn vị điện tích của ion; với z = 1, m/z bằng nguyên tử khối',
}


# ═══════════════════════════════════════════════════════════════════
# 3. ong_tia_am_cuc — TN phát hiện electron (Thomson)
# ═══════════════════════════════════════════════════════════════════
CHU_GIAI_ONG_TIA = {
    1: 'Tấm kim loại tích điện làm thay đổi đường đi của chùm tia',
    2: 'Cực dương',
    3: 'Cực âm',
    4: 'Màn huỳnh quang',
}


def ong_tia_am_cuc(out='hoa10_tiaamcuc', tra_bytes=False):
    """Ống tia âm cực nằm ngang: màn huỳnh quang (trái), cực dương + cực âm (phải) nối
       nguồn một chiều; cặp tấm kim loại giữa ống (trên '+', dưới '−'). Chùm tia (đỏ)
       từ cực âm, qua lỗ cực dương, LỆCH LÊN về phía tấm '+' rồi đập lên màn.
       Nghĩa cố định: tia mang điện âm → lệch về bản DƯƠNG (không tham số — hình định tính)."""
    b = ""
    # thân ống: phễu loe trái
    b += ("\\fill[thuytinh!12] (-3.2,-1.35) .. controls (-2.6,-1.3) and (-1.6,-0.45) .. (-0.6,-0.42)"
          " -- (2.9,-0.42) arc (-90:90:0.42) -- (-0.6,0.42) .. controls (-1.6,0.45) and (-2.6,1.3) .. (-3.2,1.35) -- cycle;")
    b += ("\\draw[thuytinh,line width=1.1pt] (-3.2,-1.35) .. controls (-2.6,-1.3) and (-1.6,-0.45) .. (-0.6,-0.42)"
          " -- (2.9,-0.42) arc (-90:90:0.42) -- (-0.6,0.42) .. controls (-1.6,0.45) and (-2.6,1.3) .. (-3.2,1.35);")
    # màn huỳnh quang
    b += "\\fill[man] (-3.2,0) ellipse (0.28 and 1.35);"
    b += "\\draw[thuytinh,line width=1.1pt] (-3.2,0) ellipse (0.28 and 1.35);"
    # cực dương (đĩa có lỗ) & cực âm
    b += "\\fill[thuytinh!70] (1.75,-0.36) rectangle (1.95,-0.06); \\fill[thuytinh!70] (1.75,0.06) rectangle (1.95,0.36);"
    b += "\\fill[thuytinh!85] (2.75,-0.2) rectangle (2.95,0.2);"
    # mạch ngoài + nguồn
    b += "\\draw[duong,line width=0.8pt] (1.85,-0.36) -- (1.85,-1.05) -- (2.25,-1.05);"
    b += "\\draw[duong,line width=0.8pt] (2.85,-0.2) -- (2.85,-0.42);"
    b += "\\draw[duong,line width=0.8pt] (2.85,-0.42) -- (2.85,-1.05) -- (2.45,-1.05);"
    b += "\\draw[line width=1.1pt] (2.25,-0.85) -- (2.25,-1.25); \\draw[line width=1.8pt] (2.45,-0.95) -- (2.45,-1.15);"
    b += "\\node[tia,font=\\scriptsize\\bfseries] at (2.2,-1.45) {$+$}; \\node[duong,font=\\scriptsize\\bfseries] at (2.55,-1.45) {$-$};"
    # cặp tấm tích điện
    b += "\\fill[duong] (-0.55,0.62) rectangle (0.75,0.78); \\draw[duong,line width=1.4pt] (0.1,0.78) -- (0.1,1.45);"
    b += "\\node[tia,font=\\small\\bfseries] at (0.45,1.25) {$+$};"
    b += "\\fill[am] (-0.55,-0.78) rectangle (0.75,-0.62); \\draw[am,line width=1.4pt] (0.1,-0.78) -- (0.1,-1.45);"
    b += "\\node[am,font=\\small\\bfseries] at (0.45,-1.25) {$-$};"
    # chùm tia: thẳng từ cực âm → giữa bản thì cong LÊN → màn
    b += ("\\draw[tia,line width=1.3pt] (2.75,0) -- (0.75,0) .. controls (0.0,0) and (-0.6,0.1) .. (-1.3,0.35)"
          " -- (-3.05,0.95);")
    b += "\\fill[tia] (-3.05,0.95) circle (0.06);"
    # chú thích số
    b += _dan(-0.3, 0.78, -0.9, 1.55) + _callout(-0.9, 1.7, 1)
    b += _dan(1.85, 0.36, 1.55, 1.05) + _callout(1.55, 1.2, 2)
    b += _dan(2.85, 0.2, 3.25, 0.95) + _callout(3.35, 1.05, 3)
    b += _dan(-3.3, -0.7, -3.6, -1.6) + _callout(-3.6, -1.75, 4)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


ong_tia_am_cuc.CHU_GIAI = CHU_GIAI_ONG_TIA


# ═══════════════════════════════════════════════════════════════════
# 4. thi_nghiem_la_vang — bố trí TN Rutherford
# ═══════════════════════════════════════════════════════════════════
CHU_GIAI_LA_VANG = {
    1: 'Lá vàng mỏng',
    2: 'Hộp phóng ra chùm hạt α',
    3: 'Màn huỳnh quang',
    4: 'Khe hở',
}


def thi_nghiem_la_vang(out='hoa10_lavang', tra_bytes=False):
    """Bố trí TN Rutherford: hộp nguồn α (phải) bắn chùm tia qua KHE HỞ của màn huỳnh
       quang hình trụ tới lá vàng ở tâm; sau lá: ĐA SỐ đi thẳng, MỘT SỐ lệch, VÀI hạt
       bật ngược. Không tham số (hình định tính, tỉ lệ nghĩa cố định)."""
    b = ""
    # màn trụ (vẽ phối cảnh elip), chừa khe hở bên phải
    b += "\\fill[xanhAO!25] (0,0) ellipse (2.4 and 0.75);"
    b += "\\draw[xanhAO,line width=1pt] (2.35,-0.17) arc (-13:353:2.4 and 0.75);"
    b += "\\draw[xanhAO,line width=1pt] (-2.4,0) -- (-2.4,-0.9); \\draw[xanhAO,line width=1pt] (2.4,0) -- (2.4,-0.9);"
    b += "\\draw[xanhAO,line width=1pt] (-2.4,-0.9) arc (180:347:2.4 and 0.75);"
    b += "\\draw[xanhAO,line width=1pt] (2.355,-1.07) -- (2.355,-0.17);"
    # lá vàng ở tâm
    b += "\\fill[vang] (-0.12,-0.55) -- (0.12,-0.35) -- (0.12,0.55) -- (-0.12,0.35) -- cycle;"
    # hộp nguồn
    b += "\\fill[hop] (4.0,-0.85) rectangle (5.2,0.35); \\fill[hop!70] (4.0,0.35) -- (4.3,0.6) -- (5.5,0.6) -- (5.2,0.35) -- cycle;"
    b += "\\fill[hop!85] (5.2,-0.85) -- (5.5,-0.6) -- (5.5,0.6) -- (5.2,0.35) -- cycle;"
    b += "\\shade[inner color=yellow,outer color=tia] (4.45,-0.25) circle (0.28);"
    # chùm tia tới
    b += "\\draw[tia,line width=3pt] (4.2,-0.25) -- (0.12,0);"
    # tia sau lá: thẳng (đa số), lệch (một số), bật ngược (vài)
    for (x, y) in [(-2.3, 0.05), (-2.3, -0.15), (-2.25, 0.25), (-2.3, -0.35)]:
        b += f"\\draw[-{{Stealth[length=5pt]}},tia,line width=1.1pt] (-0.12,0) -- ({x},{y});"
    for (x, y) in [(-1.6, 0.75), (-1.4, -0.95), (-0.6, 0.8), (-0.9, -1.0)]:
        b += f"\\draw[-{{Stealth[length=5pt]}},duong!80,line width=0.9pt] (-0.12,0) -- ({x},{y});"
    for (x, y) in [(1.3, 0.6), (1.2, -0.85)]:
        b += f"\\draw[-{{Stealth[length=5pt]}},tia!70!black,line width=0.9pt] (0.12,0) -- ({x},{y});"
    b += _dan(0.1, 0.45, 0.6, 1.3) + _callout(0.6, 1.45, 1)
    b += _dan(4.6, 0.6, 4.6, 1.3) + _callout(4.6, 1.45, 2)
    b += _dan(-1.8, -1.2, -2.3, -1.7) + _callout(-2.4, -1.82, 3)
    b += _dan(2.355, -0.6, 3.0, -1.5) + _callout(3.1, -1.62, 4)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


thi_nghiem_la_vang.CHU_GIAI = CHU_GIAI_LA_VANG


# ═══════════════════════════════════════════════════════════════════
# 5. mo_phong_la_vang — mô phỏng đường đi hạt α qua lưới nguyên tử vàng
# ═══════════════════════════════════════════════════════════════════
# Mẫu SGK (10 làn, từ trên xuống): kiểu đường đi của từng làn.
_MAU_SGK_LA_VANG = ['lech_nhe', 'thang', 'thang', 'bat_nguoc', 'thang',
                    'thang', 'lech_xuong', 'thang', 'thang', 'lech_len']
_KIEU_LV = {'thang', 'lech_nhe', 'bat_nguoc', 'lech_xuong', 'lech_len'}


def mo_phong_la_vang(lan=None, hang=4, cot=2, out='hoa10_mplavang', tra_bytes=False):
    """Mô phỏng kết quả bắn phá lá vàng: lưới hang×cot nguyên tử vàng (tròn vàng, chấm
       đen = hạt nhân ở tâm); vạch đứng PHẢI = phía nguồn α, vạch đứng TRÁI = màn.
       lan: list kiểu đường đi mỗi làn từ trên xuống, mỗi phần tử ∈
            {'thang','lech_nhe','bat_nguoc','lech_xuong','lech_len'}; mặc định = mẫu SGK
            (10 làn: 6 thẳng · 1 lệch nhẹ · 2 lệch mạnh · 1 bật ngược).
       PHANH nghĩa: đường 'bat_nguoc'/'lech_*' phải NHẮM TRÚNG một hạt nhân (máy tự đặt
       làn đó đúng cao độ hạt nhân cột phải); 'thang' đi qua khoảng rỗng; số làn lệch mạnh
       + bật ngược ≤ số hạt nhân cột phải; phải còn ĐA SỐ làn 'thang' (> 1/2)."""
    lan = list(lan or _MAU_SGK_LA_VANG)
    if any(k not in _KIEU_LV for k in lan):
        raise ValueError(f"[PHANH lá vàng] kiểu lạ: {set(lan) - _KIEU_LV}")
    manh = [k for k in lan if k in ('bat_nguoc', 'lech_xuong', 'lech_len')]
    if len(manh) > hang:
        raise ValueError("[PHANH lá vàng] số làn lệch mạnh/bật ngược vượt số hạt nhân cột phải.")
    if sum(k == 'thang' for k in lan) * 2 <= len(lan):
        raise ValueError("[PHANH lá vàng] phải có ĐA SỐ hạt đi thẳng (nghĩa thí nghiệm).")
    R = 0.62
    cx = [i * 2 * R for i in range(cot)]
    cy = [-(j * 2 * R) for j in range(hang)]
    xL, xR = cx[0] - R - 1.2, cx[-1] + R + 1.2
    yT, yB = cy[0] + R, cy[-1] - R
    b = ""
    for x in cx:
        for y in cy:
            b += (f"\\shade[inner color=vangnhat,outer color=vang] ({x:.3f},{y:.3f}) circle ({R*0.98:.3f});"
                  f"\\fill ({x:.3f},{y:.3f}) circle (0.05);")
    b += f"\\draw[tia,line width=0.9pt] ({xL:.3f},{yT+0.15:.3f}) -- ({xL:.3f},{yB-0.15:.3f});"
    b += f"\\draw[tia,line width=0.9pt] ({xR:.3f},{yT+0.15:.3f}) -- ({xR:.3f},{yB-0.15:.3f});"
    # cao độ làn: làn thẳng rải đều khoảng giữa; làn lệch mạnh ghim vào hạt nhân cột phải
    n = len(lan)
    ys = [yT - (yT - yB) * (i + 0.5) / n for i in range(n)]
    xn = cx[-1]
    arr = "-{Stealth[length=5pt,width=4pt]}"
    # phân hạt nhân: lệch_lên ưu tiên hạt nhân nửa trên (gần giữa), lệch_xuống nửa dưới,
    # bật ngược lấy hạt nhân còn lại → các tia lệch mạnh KHÔNG cắt nhau.
    import math
    mid = (hang - 1) / 2
    gan = {}
    tu_do = list(range(hang))
    for i, k in enumerate(lan):
        if k == 'lech_len':
            c = [j for j in tu_do if j <= mid] or tu_do
            j = max(c); gan[i] = j; tu_do.remove(j)
        elif k == 'lech_xuong':
            c = [j for j in tu_do if j >= mid] or tu_do
            j = min(c); gan[i] = j; tu_do.remove(j)
    for i, k in enumerate(lan):
        if k == 'bat_nguoc':
            j = max(tu_do, key=lambda v: abs(v - mid)); gan[i] = j; tu_do.remove(j)
    tg = math.tan(math.radians(35))
    # cao độ làn thẳng/lệch nhẹ: rải đều trên phần đứng CÒN LẠI sau khi chừa dải ±BAND quanh
    # các hạt nhân đã ghim (tia lệch mạnh/bật ngược) → không làn nào chồng tia lệch.
    BAND = 0.34
    ghim = sorted({cy[j] for j in gan.values()}, reverse=True)
    lo, hi = yB + 0.08, yT - 0.08
    doan, top = [], hi
    for yn in ghim:
        if top > yn + BAND: doan.append((top, yn + BAND))
        top = yn - BAND
    if top > lo: doan.append((top, lo))
    tong = sum(t - d for t, d in doan)
    thuong = [i for i, k in enumerate(lan) if k in ('thang', 'lech_nhe')]
    y_lan = {}
    for m, i in enumerate(thuong):
        q = tong * (m + 0.5) / len(thuong)
        for t, d in doan:
            if q <= t - d: y = t - q; break
            q -= t - d
        for v in cy:
            if abs(y - v) < 0.12:
                y = v + (0.14 if y >= v else -0.14)
        y_lan[i] = y
    for i, (k, y) in enumerate(zip(lan, ys)):
        if k in ('bat_nguoc', 'lech_xuong', 'lech_len'):
            yn = cy[gan[i]]
            vao = f"({xR:.3f},{yn:.3f}) -- ({xn:.3f},{yn:.3f})"
            if k == 'bat_nguoc':
                ye = yn + 0.6 * BAND          # đầu tia bật về nằm trong dải chừa
                b += f"\\draw[{arr},tia,line width=1pt] {vao} -- ({xR:.3f},{ye:.3f});"
            elif k == 'lech_xuong':
                b += f"\\draw[{arr},tia,line width=1pt] {vao} -- ({xL:.3f},{max(yn-(xn-xL)*tg, yB-0.1):.3f});"
            else:
                b += f"\\draw[{arr},tia,line width=1pt] {vao} -- ({xL:.3f},{min(yn+(xn-xL)*tg, yT+0.1):.3f});"
        else:
            y = y_lan[i]
            y2 = y - 0.18 if k == 'lech_nhe' else y
            b += f"\\draw[{arr},tia,line width=1pt] ({xR:.3f},{y:.3f}) -- ({xL:.3f},{y2:.3f});"
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


mo_phong_la_vang.CHU_GIAI = {}   # hình đề: KHÔNG chú thích lộ kết luận (Đ41.4)


# ═══════════════════════════════════════════════════════════════════
# 6. dang_orbital — hình dạng AO s / px / py / pz
# ═══════════════════════════════════════════════════════════════════
def _truc3d(L=1.25):
    s = "-{Stealth[length=4pt]}"
    return (f"\\draw[{s},line width=0.6pt] (0,-{L}) -- (0,{L}) node[right,font=\\small] {{$z$}};"
            f"\\draw[{s},line width=0.6pt] (-{L},0) -- ({L},0) node[below,font=\\small] {{$y$}};"
            f"\\draw[{s},line width=0.6pt] ({0.75*L},{0.62*L}) -- ({-0.75*L},{-0.62*L}) node[below,font=\\small] {{$x$}};")


def _thuy(goc, dai=1.05, rong=0.33):
    """Thuỳ AO p dạng giọt, đỉnh tại gốc, hướng theo góc (độ)."""
    return (f"\\fill[xanhAO,rotate={goc}] (0,0) .. controls ({dai*0.25},{rong*1.3}) and ({dai},{rong*1.25}) .. "
            f"({dai},0) .. controls ({dai},{-rong*1.25}) and ({dai*0.25},{-rong*1.3}) .. (0,0);")


def dang_orbital(loai=('s', 'px', 'py', 'pz'), out='hoa10_dangAO', tra_bytes=False):
    """Hình dạng orbital trên hệ trục 3D (z lên, y phải, x chéo ra trước-trái).
       loai: tuple con của ('s','px','py','pz') — vẽ thành 1 hàng theo thứ tự, nhãn
       'AO s', 'AO p_x'… dưới mỗi hình. AO s = khối cầu tâm gốc; AO p = 2 thuỳ (số 8 nổi)
       dọc ĐÚNG trục của nó. PHANH: chỉ nhận s, px, py, pz."""
    loai = tuple(loai)
    for k in loai:
        if k not in ('s', 'px', 'py', 'pz'):
            raise ValueError(f"[PHANH dang_orbital] loại '{k}' không hỗ trợ (s, px, py, pz).")
    goc_p = {'px': 219.6, 'py': 0, 'pz': 90}
    b = ""
    for i, k in enumerate(loai):
        b += f"\\begin{{scope}}[shift={{({i*3.2:.2f},0)}}]"
        if k == 's':
            b += "\\shade[ball color=xanhAO!80,opacity=0.9] (0,0) circle (0.72);"
        else:
            g = goc_p[k]
            b += _thuy(g) + _thuy(g + 180)
        b += _truc3d()
        lab = 'AO $s$' if k == 's' else f"AO $p_{k[1]}$"
        b += f"\\node[font=\\small] at (0,-1.6) {{{lab}}};"   # [40h] bỏ \\itshape: chữ "AO" in đứng, s/p_x vẫn nghiêng (toán)
        b += "\\end{scope}"
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


dang_orbital.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 7. dam_may_electron — mô hình đám mây electron (H)
# ═══════════════════════════════════════════════════════════════════
def dam_may_electron(so_cham=900, out='hoa10_dammay', tra_bytes=False):
    """Đám chấm dày ở tâm, thưa dần ra ngoài (đối xứng cầu) + hạt nhân đỏ ở tâm.
       Mật độ chấm ~ xác suất tìm thấy electron. Phân bố cố định (seed) để ra hình
       giống nhau mỗi lần dựng."""
    rnd = random.Random(1)
    b = ""
    for _ in range(so_cham):
        r = min(rnd.expovariate(1 / 0.35), 1.45)
        t = rnd.uniform(0, 2 * math.pi)
        b += f"\\fill ({r*math.cos(t):.3f},{r*math.sin(t):.3f}) circle (0.012);"
    b += "\\fill[tia] (0,0) circle (0.06);"
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


dam_may_electron.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 8. ki_hieu_nguyen_tu — chú giải ^A_Z X
# ═══════════════════════════════════════════════════════════════════
CHU_GIAI_KI_HIEU = {1: 'Số khối', 2: 'Số hiệu nguyên tử', 3: 'Kí hiệu nguyên tố'}


def ki_hieu_nguyen_tu(out='hoa10_kihieu', tra_bytes=False):
    """Kí hiệu ^A_Z X ở giữa; 3 đường dẫn: A → ① (số khối), Z → ② (số hiệu nguyên tử),
       X → ③ (kí hiệu nguyên tố). Không tham số."""
    b = "\\node[font=\\Huge] at (0,0) {$\\mathrm{X}$};"
    b += "\\node[font=\\Large] at (-0.55,0.38) {$A$}; \\node[font=\\Large] at (-0.55,-0.38) {$Z$};"
    b += _dan(-0.7, 0.55, -1.6, 1.2) + _callout(-1.72, 1.3, 1)
    b += _dan(-0.7, -0.55, -1.6, -1.2) + _callout(-1.72, -1.3, 2)
    b += _dan(0.35, 0, 1.4, 0) + _callout(1.55, 0, 3)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


ki_hieu_nguyen_tu.CHU_GIAI = CHU_GIAI_KI_HIEU


# ═══════════════════════════════════════════════════════════════════
# 9. chu_giai_cau_hinh — chú giải 1s^1
# ═══════════════════════════════════════════════════════════════════
CHU_GIAI_CAU_HINH = {1: 'Số thứ tự lớp electron', 2: 'Số electron trong phân lớp', 3: 'Kí hiệu phân lớp'}


def chu_giai_cau_hinh(out='hoa10_1s1', tra_bytes=False):
    """Kí hiệu 1s¹ ở giữa; dẫn: '1' đầu → ① số thứ tự lớp; chỉ số trên → ② số e
       trong phân lớp; 's' → ③ kí hiệu phân lớp. Không tham số."""
    b = "\\node[font=\\Huge] at (0,0) {$1s^{1}$};"
    b += _dan(-0.42, 0, -1.4, 0) + _callout(-1.55, 0, 1)
    b += _dan(0.42, 0.35, 1.2, 0.9) + _callout(1.33, 1.0, 2)
    b += _dan(0.1, -0.25, 1.2, -0.85) + _callout(1.33, -0.95, 3)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


chu_giai_cau_hinh.CHU_GIAI = CHU_GIAI_CAU_HINH

