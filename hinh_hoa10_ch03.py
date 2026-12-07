#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa10_ch03.py — ENTRY chương: Hóa học 10 (KNTT) Chương 3 "Liên kết hoá học"
#   Hàm KHAI NGHĨA (generator độc lập, Đ5.9 — khai nguyên tử/liên kết, MÁY tự tính
#   cặp electron riêng, tự xếp chấm, tự kiểm octet):
#     • ki_hieu_electron    : kí hiệu nguyên tố + chấm electron hoá trị
#     • cong_thuc_electron  : công thức electron / Lewis / cấu tạo của phân tử, ion (⭐ xương sống)
#     • so_do_lien_ket      : sơ đồ hình thành liên kết ion (mũi tên chuyển e) / cộng hoá trị
#     • tinh_the_nacl       : mạng tinh thể NaCl (rỗng / đặc)
#     • dung_cu_thu_dan_dien: dụng cụ thử tính dẫn điện (± cốc chất lỏng)
#     • xen_phu_orbital     : xen phủ s–s, s–p, p–p (σ) và p–p bên (π)
#     • lien_ket_hydrogen   : chuỗi ···X–H···Y–H··· (δ+, δ−, cặp e)
#     • luong_cuc_tam_thoi  : lưỡng cực tạm thời / cảm ứng (van der Waals)
#     • cong_thuc_cau_tao   : công thức cấu tạo khai triển/thu gọn (TikZ thuần, mẫu sẵn hoặc spec lưới)
#     • tiep_xuc_phan_tu    : tiếp xúc pentane / neopentane
#     • truc_so_delta_chi   : trục hiệu độ âm điện 0 – 0,4 – 1,7
#   Chữ trong hình CHỈ ASCII/công thức; nhãn tiếng Việt → số chú thích + .CHU_GIAI.
#   [40c ĐỀ XUẤT · nối 40b] Ông Bụt (Hóa THPT) 2026-12-01.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / hinh_core.py / module khác.
# ═══════════════════════════════════════════════════════════════════
import math
import re
import hinh_core as _HC
from hinh_hoa10_ch01 import _callout, _dan

LOP_MODULE = [10, 11, 12]
CUA_RENDER = {'ki_hieu_electron', 'cong_thuc_electron', 'so_do_lien_ket', 'tinh_the_nacl',
              'dung_cu_thu_dan_dien', 'xen_phu_orbital', 'lien_ket_hydrogen', 'luong_cuc_tam_thoi',
              'cong_thuc_cau_tao', 'tiep_xuc_phan_tu', 'truc_so_delta_chi'}

_PRE = (r'\documentclass[border=5pt]{standalone}'
        r'\usepackage{tikz}\usepackage{amsmath}'
        r'\usetikzlibrary{arrows.meta,decorations.pathmorphing,calc}'
        r'\definecolor{clo}{RGB}{90,180,90}'
        r'\definecolor{nat}{RGB}{240,170,60}'
        r'\definecolor{aoX}{RGB}{70,130,200}'
        r'\definecolor{aoY}{RGB}{220,120,60}'
        r'\definecolor{thuytinh}{RGB}{70,90,110}'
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
# HẠ TẦNG PHÂN TỬ — bảng e hoá trị, mẫu phân tử, máy tính cặp riêng + octet
# ═══════════════════════════════════════════════════════════════════
_VAL = {'H': 1, 'He': 2, 'Li': 1, 'Be': 2, 'B': 3, 'C': 4, 'N': 5, 'O': 6, 'F': 7, 'Ne': 8,
        'Na': 1, 'Mg': 2, 'Al': 3, 'Si': 4, 'P': 5, 'S': 6, 'Cl': 7, 'Ar': 8, 'K': 1, 'Ca': 2,
        'Ga': 3, 'Ge': 4, 'As': 5, 'Se': 6, 'Br': 7, 'Kr': 8, 'Rb': 1, 'Sr': 2, 'I': 7, 'Xe': 8,
        'Cs': 1, 'Ba': 2, 'X': 7}
_KIM_LOAI = {'Li', 'Na', 'K', 'Rb', 'Cs', 'Be', 'Mg', 'Ca', 'Sr', 'Ba', 'Al'}
_HUONG = {'u': (0, 1), 'r': (1, 0), 'd': (0, -1), 'l': (-1, 0)}
_NGUOC = {'u': 'd', 'd': 'u', 'l': 'r', 'r': 'l'}


def _tam(tam, quanh, bac=None, q=None, dien_tich=0):
    """Mẫu 'nguyên tử trung tâm': quanh theo thứ tự trái, phải, dưới, trên."""
    vt = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if len(quanh) == 1:
        vt = [(1, 0)]
    nt = [(tam, 0, 0)] + [(k, x, y) for k, (x, y) in zip(quanh, vt)]
    bac = bac or [1] * len(quanh)
    lk = [(0, i + 1, b) for i, b in enumerate(bac)]
    d = {'nt': nt, 'lk': lk, 'dien_tich': dien_tich}
    if q:
        d['q'] = q
    return d


def _thang(*ds, bac=None):
    nt = [(k, i, 0) for i, k in enumerate(ds)]
    bac = bac or [1] * (len(ds) - 1)
    return {'nt': nt, 'lk': [(i, i + 1, b) for i, b in enumerate(bac)]}


_MAU_PT = {
    'H2': _thang('H', 'H'), 'F2': _thang('F', 'F'), 'Cl2': _thang('Cl', 'Cl'), 'Br2': _thang('Br', 'Br'),
    'I2': _thang('I', 'I'), 'X2': _thang('X', 'X'), 'O2': _thang('O', 'O', bac=[2]),
    'N2': _thang('N', 'N', bac=[3]), 'HF': _thang('H', 'F'), 'HCl': _thang('H', 'Cl'),
    'HBr': _thang('H', 'Br'), 'HI': _thang('H', 'I'), 'HX': _thang('H', 'X'),
    'H2O': _tam('O', ['H', 'H']), 'H2S': _tam('S', ['H', 'H']),
    'NH3': _tam('N', ['H', 'H', 'H']), 'PH3': _tam('P', ['H', 'H', 'H']),
    'CH4': _tam('C', ['H', 'H', 'H', 'H']), 'CO2': _tam('C', ['O', 'O'], [2, 2]),
    'BH3': _tam('B', ['H', 'H', 'H']), 'BF3': _tam('B', ['F', 'F', 'F']),
    'NH4+': _tam('N', ['H', 'H', 'H', 'H'], [1, 1, 1, 'cho'], q=[0, 0, 0, 0, 1], dien_tich=1),
    'HCN': _thang('H', 'C', 'N', bac=[1, 3]), 'C2H2': _thang('H', 'C', 'C', 'H', bac=[1, 3, 1]),
    'HClO': _thang('H', 'O', 'Cl'), 'H2O2': _thang('H', 'O', 'O', 'H'),
    'SO2': _tam('S', ['O', 'O'], [2, 'cho']), 'SO3': _tam('S', ['O', 'O', 'O'], [2, 'cho', 'cho']),
    'ClO-': {'nt': [('Cl', 0, 0), ('O', 1, 0)], 'lk': [(0, 1, 1)], 'q': [0, -1], 'dien_tich': -1},
    'ClO3-': _tam('Cl', ['O', 'O', 'O'], [1, 'cho', 'cho'], q=[0, -1, 0, 0], dien_tich=-1),
    'C2H4': {'nt': [('C', 0, 0), ('C', 1, 0), ('H', 0, 1), ('H', 0, -1), ('H', 1, 1), ('H', 1, -1)],
             'lk': [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)]},
    'C2H6': {'nt': [('C', 0, 0), ('C', 1, 0), ('H', -1, 0), ('H', 0, 1), ('H', 0, -1), ('H', 2, 0),
                    ('H', 1, 1), ('H', 1, -1)],
             'lk': [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1), (1, 6, 1), (1, 7, 1)]},
}


def _chuan_hoa(spec, cho_nhan=None):
    if isinstance(spec, str):
        if spec not in _MAU_PT:
            raise ValueError(f"[PHANH cong_thuc_electron] chưa có mẫu {spec!r} — khai dict "
                             f"{{'nt': [(kí hiệu, x, y)…], 'lk': [(i, j, bậc|'cho')…]}} "
                             f"hoặc {{'tam':…,'quanh':[…],'bac':[…]}}. Mẫu sẵn: {', '.join(_MAU_PT)}.")
        spec = _MAU_PT[spec]
    if 'tam' in spec:
        spec = _tam(spec['tam'], spec['quanh'], spec.get('bac'), spec.get('q'), spec.get('dien_tich', 0))
    nt = [tuple(a) for a in spec['nt']]
    lk = [list(l) for l in spec['lk']]
    for i, j in (cho_nhan or []):
        for l in lk:
            if {l[0], l[1]} == {i, j}:
                l[0], l[1], l[2] = i, j, 'cho'
    q = list(spec.get('q', [0] * len(nt)))
    return nt, [tuple(l) for l in lk], q, spec.get('dien_tich', sum(q))


def _phan_tich(nt, lk, q, dien_tich, cho_phep_ngoai_le):
    """→ (so_cap_rieng[i], huong_lk[i] = set hướng đã dùng). PHANH: e chẵn, octet/duet."""
    n = len(nt)
    if sum(q) != dien_tich:
        raise ValueError(f"[PHANH cong_thuc_electron] tổng điện tích nguyên tử {sum(q)} ≠ dien_tich {dien_tich}.")
    vt = {}
    for i, (k, x, y) in enumerate(nt):
        if k not in _VAL:
            raise ValueError(f"[PHANH cong_thuc_electron] nguyên tố {k!r} chưa có trong bảng e hoá trị.")
        if (x, y) in vt:
            raise ValueError(f"[PHANH cong_thuc_electron] hai nguyên tử trùng vị trí ({x},{y}).")
        vt[(x, y)] = i
    dung = [0] * n          # e mỗi nguyên tử đã góp vào liên kết
    cap_lk = [0] * n        # số cặp e liên kết quanh nguyên tử
    huong = [set() for _ in range(n)]
    for i, j, b in lk:
        xi, yi = nt[i][1:]
        xj, yj = nt[j][1:]
        dx, dy = xj - xi, yj - yi
        if not ((dx == 0) ^ (dy == 0)):
            raise ValueError(f"[PHANH cong_thuc_electron] liên kết {i}–{j} phải theo phương ngang/dọc.")
        L = abs(dx) + abs(dy)
        for s in range(1, L):
            if (xi + dx // L * s, yi + dy // L * s) in vt:
                raise ValueError(f"[PHANH cong_thuc_electron] liên kết {i}–{j} cắt qua nguyên tử khác.")
        hi = [h for h, v in _HUONG.items() if v == (dx // L, dy // L)][0]
        huong[i].add(hi)
        huong[j].add(_NGUOC[hi])
        if b == 'cho':
            dung[i] += 2
            cap_lk[i] += 1
            cap_lk[j] += 1
        elif b in (1, 2, 3):
            dung[i] += b
            dung[j] += b
            cap_lk[i] += b
            cap_lk[j] += b
        else:
            raise ValueError(f"[PHANH cong_thuc_electron] bậc liên kết {b!r} (1, 2, 3 hoặc 'cho').")
    rieng = []
    for i, (k, x, y) in enumerate(nt):
        con = _VAL[k] - q[i] - dung[i]
        if con < 0 or con % 2:
            raise ValueError(f"[PHANH cong_thuc_electron] {k} (nguyên tử {i}): còn {con} e — "
                             f"không chia thành cặp (sai bậc liên kết / điện tích).")
        rieng.append(con // 2)
        tong = 2 * (rieng[i] + cap_lk[i])
        dich = 2 if k in ('H', 'He') else 8
        if tong != dich and not cho_phep_ngoai_le:
            raise ValueError(f"[PHANH cong_thuc_electron] {k} (nguyên tử {i}) có {tong} e quanh nó, "
                             f"không đạt {dich} — dùng cho_phep_ngoai_le=True nếu CỐ Ý (BH3, phương án nhiễu).")
        if len(huong[i]) + rieng[i] > 4:
            raise ValueError(f"[PHANH cong_thuc_electron] {k} (nguyên tử {i}) không đủ chỗ đặt {rieng[i]} cặp riêng.")
    return rieng, huong


def _huong_rieng(huong_dung, so):
    if len(huong_dung) == 1:
        h = next(iter(huong_dung))
        thu_tu = [_NGUOC[h]] + ([ 'u', 'd'] if h in ('l', 'r') else ['l', 'r'])
    else:
        thu_tu = ['u', 'd', 'l', 'r']
    return [h for h in thu_tu if h not in huong_dung][:so]


def _rong(k):
    return 0.17 + 0.075 * len(k)


def _cham_cap(cx, cy, h, k, sep=0.12, r=1.25):
    """Cặp chấm ở phía h của nguyên tử k tại (cx,cy)."""
    dx, dy = _HUONG[h]
    d = _rong(k) + 0.08 if dx else 0.31
    px, py = cx + dx * d, cy + dy * d
    ox, oy = (0, sep / 2) if dx else (sep / 2, 0)
    return (f"\\fill ({px-ox:.3f},{py-oy:.3f}) circle ({r}pt);"
            f"\\fill ({px+ox:.3f},{py+oy:.3f}) circle ({r}pt);")


def _ve_pt(nt, lk, q, dien_tich, kieu, x0=0.0, y0=0.0, cho_phep_ngoai_le=False, d=None, mui_ten_cho=True):
    """Trả (tikz, (xmin, xmax, ymin, ymax)) của phân tử đặt tại gốc (x0, y0)."""
    rieng, huong = _phan_tich(nt, lk, q, dien_tich, cho_phep_ngoai_le)
    d = d or (0.95 if kieu == 'electron' else 1.2)
    P = [(x0 + x * d, y0 + y * d) for _, x, y in nt]
    b = ""
    for i, (k, _, _) in enumerate(nt):
        b += f"\\node[font=\\large,inner sep=0pt] at ({P[i][0]:.3f},{P[i][1]:.3f}) {{$\\mathrm{{{k}}}$}};"
    # 40k: nhiều khai báo cùng một cặp nguyên tử (VD CO: bậc 2 + 'cho') → gộp thành một bó vạch,
    #      chia khe chung; vạch 'cho' xếp NGOÀI CÙNG (trước: các khai báo vẽ chồng lên nhau).
    tong, co_cho = {}, {}
    for i, j, bac in lk:
        kp = frozenset((i, j))
        tong[kp] = tong.get(kp, 0) + (1 if bac == 'cho' else bac)
        co_cho[kp] = co_cho.get(kp, False) or bac == 'cho'
    da = {}
    for i, j, bac in sorted(lk, key=lambda t: t[2] == 'cho'):
        (xi, yi), (xj, yj) = P[i], P[j]
        ngang = abs(yj - yi) < 1e-9
        so = 1 if bac == 'cho' else bac
        kp = frozenset((i, j))
        n, k0 = tong[kp], da.get(kp, 0)
        da[kp] = k0 + so
        if kieu == 'electron':
            mx, my = (xi + xj) / 2, (yi + yj) / 2
            for s in range(so):
                off = (k0 + s - (n - 1) / 2) * 0.13
                ax, ay = (mx + off, my) if ngang else (mx, my + off)
                ox, oy = (0, 0.06) if ngang else (0.06, 0)
                b += (f"\\fill ({ax-ox:.3f},{ay-oy:.3f}) circle (1.25pt);"
                      f"\\fill ({ax+ox:.3f},{ay+oy:.3f}) circle (1.25pt);")
        else:
            ri = _rong(nt[i][0]) if ngang else 0.24
            rj = _rong(nt[j][0]) if ngang else 0.24
            L = math.hypot(xj - xi, yj - yi)
            ux, uy = (xj - xi) / L, (yj - yi) / L
            a1 = (xi + ux * ri, yi + uy * ri)
            a2 = (xj - ux * rj, yj - uy * rj)
            nx, ny = -uy, ux
            khe = 0.1 if (co_cho[kp] and n > 1) else {1: 0, 2: 0.11, 3: 0.085}[n]
            chieu = 1 if i < j else -1          # pháp tuyến đổi dấu khi khai ngược chiều (j, i)
            offs = [chieu * (k0 + s - (n - 1) / 2) * khe for s in range(so)]
            mui = '-{Stealth[length=5pt]}' if (bac == 'cho' and mui_ten_cho and kieu in ('lewis', 'cau_tao')) else ''  # 40s: mui_ten_cho=False → gạch đơn như SGK Hóa 11 (HNO₃)
            #  # 40j: Lewis cũng vẽ mũi tên cho – nhận (quy ước SBT)
            for o in offs:
                b += (f"\\draw[line width=0.8pt{',' + mui if mui else ''}] ({a1[0]+nx*o:.3f},{a1[1]+ny*o:.3f}) -- "
                      f"({a2[0]+nx*o:.3f},{a2[1]+ny*o:.3f});")
    if kieu in ('electron', 'lewis'):
        for i, (k, _, _) in enumerate(nt):
            for h in _huong_rieng(huong[i], rieng[i]):
                b += _cham_cap(P[i][0], P[i][1], h, k)
    xs = [p[0] for p in P]
    ys = [p[1] for p in P]
    bb = [min(xs) - 0.45, max(xs) + 0.45, min(ys) - 0.42, max(ys) + 0.42]
    if dien_tich:
        b += (f"\\draw[line width=0.8pt] ({bb[0]+0.1:.3f},{bb[3]:.3f}) -- ({bb[0]:.3f},{bb[3]:.3f}) -- "
              f"({bb[0]:.3f},{bb[2]:.3f}) -- ({bb[0]+0.1:.3f},{bb[2]:.3f});")
        b += (f"\\draw[line width=0.8pt] ({bb[1]-0.1:.3f},{bb[3]:.3f}) -- ({bb[1]:.3f},{bb[3]:.3f}) -- "
              f"({bb[1]:.3f},{bb[2]:.3f}) -- ({bb[1]-0.1:.3f},{bb[2]:.3f});")
        dt = ('' if abs(dien_tich) == 1 else str(abs(dien_tich))) + ('+' if dien_tich > 0 else '-')
        b += f"\\node[font=\\small,anchor=south west,inner sep=1pt] at ({bb[1]:.3f},{bb[3]-0.12:.3f}) {{${dt}$}};"
        bb[1] += 0.3
    return b, bb


# ═══════════════════════════════════════════════════════════════════
# 1. ki_hieu_electron
# ═══════════════════════════════════════════════════════════════════
def _cham_nguyen_tu(k, so_e, cx, cy, mat=None, ghep_cap=False):
    """Kí hiệu + so_e chấm. mat: dict hướng → số e đơn ƯU TIÊN đặt ở hướng đó (mặt hướng về
       nguyên tử bạn); phần còn lại ghép cặp ở các hướng khác. Trả (tikz, vị trí chấm đơn theo hướng)."""
    b = f"\\node[font=\\large,inner sep=0pt] at ({cx:.3f},{cy:.3f}) {{$\\mathrm{{{k}}}$}};"
    don = {}
    if mat:
        for h, so in mat.items():
            don[h] = so
    con = so_e - sum(don.values())
    if con < 0:
        raise ValueError("[PHANH] số e đơn vượt số e hoá trị.")
    trong = [h for h in ('u', 'r', 'd', 'l') if h not in don]
    cap = {}
    if ghep_cap and not mat:
        # 40j: 2 e hoá trị (He, nhóm IIA) vẽ thành MỘT cặp bên phải, theo SGK
        cap['r'] = 2
    elif not mat:
        # quy ước Lewis: điền đơn lần lượt 4 phía rồi ghép cặp
        for idx in range(so_e):
            h = ('u', 'r', 'd', 'l')[idx % 4]
            cap[h] = cap.get(h, 0) + 1
    else:
        for h in trong:
            if con >= 2:
                cap[h] = 2
                con -= 2
        if con:
            raise ValueError(f"[PHANH] {k}: {con} e lẻ không xếp được — chỉnh mat.")
    vi_tri = {}
    for h, so in list(cap.items()) + list(don.items()):
        dx, dy = _HUONG[h]
        dd = _rong(k) + 0.08 if dx else 0.31
        px, py = cx + dx * dd, cy + dy * dd
        if so == 1:
            b += f"\\fill ({px:.3f},{py:.3f}) circle (1.25pt);"
            vi_tri.setdefault(h, []).append((px, py))
        else:
            gap = 0.12 if h in cap else 0.2
            pts = [((px, py + (s - (so - 1) / 2) * gap) if dx else (px + (s - (so - 1) / 2) * gap, py)) for s in range(so)]
            for p in pts:
                b += f"\\fill ({p[0]:.3f},{p[1]:.3f}) circle (1.25pt);"
            if h in don:
                vi_tri.setdefault(h, []).extend(pts)
    return b, vi_tri


def ki_hieu_electron(ki_hieu, so_e, out='hoa10_kiHieuE', tra_bytes=False, ghep_cap=None):
    """Kí hiệu nguyên tố kèm so_e chấm electron hoá trị, quy ước Lewis: đặt lần lượt 1 e ở
       4 phía (trên, phải, dưới, trái) rồi mới ghép cặp. PHANH: 1 ≤ so_e ≤ 8; nếu kí hiệu có
       trong bảng nguyên tố nhóm A thì so_e phải đúng số e hoá trị.
       ghep_cap (40j): None = tự động (He luôn vẽ 1 cặp); True = 2 e vẽ thành 1 cặp (nhóm IIA như
       SGK: Be, Mg, Ca…); False = 2 chấm đơn. PHANH: ghep_cap=True chỉ dùng khi so_e == 2."""
    if ghep_cap is None:
        ghep_cap = (ki_hieu == 'He')
    if ghep_cap and so_e != 2:
        raise ValueError("[PHANH ki_hieu_electron] ghep_cap=True chỉ dùng cho so_e = 2 (He, nhóm IIA).")
    if not 1 <= so_e <= 8:
        raise ValueError("[PHANH ki_hieu_electron] so_e phải 1–8.")
    if ki_hieu in _VAL and ki_hieu != 'X' and _VAL[ki_hieu] != so_e:
        raise ValueError(f"[PHANH ki_hieu_electron] {ki_hieu} có {_VAL[ki_hieu]} e hoá trị, khai {so_e}.")
    b, _ = _cham_nguyen_tu(ki_hieu, so_e, 0, 0, ghep_cap=ghep_cap)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


ki_hieu_electron.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 2. cong_thuc_electron
# ═══════════════════════════════════════════════════════════════════
def cong_thuc_electron(spec, kieu='electron', cho_nhan=None, dien_tich=None, cho_phep_ngoai_le=False,
                       out='hoa10_ctE', tra_bytes=False, mui_ten_cho=True):
    """Công thức electron ('electron': mọi e là chấm), Lewis ('lewis': cặp chung = gạch, cặp riêng
       = chấm) hoặc cấu tạo ('cau_tao': chỉ gạch). Liên kết cho – nhận = mũi tên từ nguyên tử CHO ở cả 'lewis' lẫn 'cau_tao' (40j).
       spec — một trong:
         • tên mẫu: 'H2','Cl2','F2','Br2','I2','X2','O2','N2','HF','HCl','HBr','HI','HX','H2O','H2S',
           'NH3','PH3','CH4','CO2','BH3','BF3','NH4+','HCN','C2H2','C2H4','C2H6','HClO','H2O2',
           'SO2','SO3','ClO-','ClO3-';
         • {'tam': 'O', 'quanh': ['H','H'], 'bac': [1,1], 'q': [...], 'dien_tich': 0} (quanh theo thứ
           tự trái, phải, dưới, trên);
         • {'nt': [(kí hiệu, x, y)…] trên lưới ô vuông, 'lk': [(i, j, 1|2|3|'cho')…], 'q': [điện tích
           từng nguyên tử], 'dien_tich': tổng} — 'cho' = cặp e của i cho j; cùng một cặp nguyên tử được khai nhiều dòng (VD CO: (0,1,2) và (1,0,'cho')) thì máy gộp thành một bó vạch, vạch cho – nhận ở ngoài cùng (40k).
       MÁY tự tính số cặp riêng (e hoá trị − e góp liên kết − điện tích) và tự đặt chấm.
       cho_nhan=[(i, j)]: đánh dấu liên kết i→j là cho – nhận. Ion vẽ trong ngoặc vuông + điện tích.
       mui_ten_cho (40s): True (mặc định, như cũ) = vạch cho – nhận là mũi tên; False = vẽ gạch đơn
       thường ở 'lewis'/'cau_tao' (kiểu SGK Hóa 11, VD Lewis HNO₃). Không ảnh hưởng kieu='electron'.
       PHANH: e còn lại phải chia cặp; mỗi nguyên tử đạt octet (H: 2 e) — cho_phep_ngoai_le=True chỉ
       để vẽ CÓ CHỦ Ý chất không octet (BH3, BF3) hoặc phương án nhiễu."""
    if kieu not in ('electron', 'lewis', 'cau_tao'):
        raise ValueError("[PHANH cong_thuc_electron] kieu 'electron'|'lewis'|'cau_tao'.")
    nt, lk, q, dt = _chuan_hoa(spec, cho_nhan)
    if dien_tich is not None:
        if dien_tich != dt:
            raise ValueError(f"[PHANH cong_thuc_electron] dien_tich {dien_tich} ≠ mẫu ({dt}).")
    if isinstance(spec, str) and spec in ('BH3', 'BF3') and not cho_phep_ngoai_le:
        raise ValueError(f"[PHANH cong_thuc_electron] {spec} không đạt octet — khai cho_phep_ngoai_le=True nếu CỐ Ý.")
    b, _ = _ve_pt(nt, lk, q, dt, kieu, cho_phep_ngoai_le=cho_phep_ngoai_le, mui_ten_cho=mui_ten_cho)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


cong_thuc_electron.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 3. so_do_lien_ket
# ═══════════════════════════════════════════════════════════════════
def _mo_rong_trai(trai):
    ds = []
    for t in trai:
        k, e = t[0], t[1]
        hs = t[2] if len(t) > 2 else 1
        if k in _VAL and k != 'X' and _VAL[k] != e:
            raise ValueError(f"[PHANH so_do_lien_ket] {k} có {_VAL[k]} e hoá trị, khai {e}.")
        ds.append((k, e, hs))
    return ds


def so_do_lien_ket(trai, phai=None, kieu='cht', mui_ten_e=True, ba_dang=False, vong_tron=False,
                   out='hoa10_soDoLK', tra_bytes=False):
    """Sơ đồ hình thành liên kết, một dòng: nguyên tử (chấm e hoá trị) + … → sản phẩm.
       trai: list (kí hiệu, số e hoá trị[, hệ số]) theo thứ tự đặt trái → phải,
             vd [('Na',1),('Cl',7)] · [('Cl',7),('Ca',2),('Cl',7)] · [('H',1),('Cl',7)].
       kieu='ion': MÁY tự chia e từ kim loại sang phi kim (phi kim nhận đủ 8), vẽ mũi tên cong
             chuyển e (mui_ten_e — số mũi tên = số e chuyển), rồi các ion: kim loại kèm điện tích,
             phi kim [8 e]^n−. phai (tuỳ chọn): công thức hợp chất in cuối, vd 'NaCl'.
             PHANH: tổng e kim loại nhường = tổng e phi kim nhận.
       kieu='cht': chấm e đơn quay về phía nguyên tử bạn; phai = spec phân tử (như cong_thuc_electron)
             → vẽ công thức electron. ba_dang=True: thêm '; Lewis ; cấu tạo' với số chú thích ①②③ dưới
             từng dạng. vong_tron=True (chỉ phân tử 2 nguyên tử): kiểu vòng tròn — vùng giao chứa cặp chung.
       Xem .CHU_GIAI sau khi gọi."""
    ds = _mo_rong_trai(trai)
    N = _Nhan()
    b = ""
    x = 0.0
    if kieu == 'ion':
        kl = [i for i, (k, e, h) in enumerate(ds) if k in _KIM_LOAI]
        pk = [i for i, (k, e, h) in enumerate(ds) if k not in _KIM_LOAI]
        if not kl or not pk or any(ds[i][2] != 1 for i in range(len(ds))):
            raise ValueError("[PHANH so_do_lien_ket] kieu='ion' cần cả kim loại và phi kim, liệt kê TỪNG nguyên tử (hệ số 1).")
        nhuong = {i: ds[i][1] for i in kl}
        nhan = {i: 8 - ds[i][1] for i in pk}
        if sum(nhuong.values()) != sum(nhan.values()):
            raise ValueError(f"[PHANH so_do_lien_ket] kim loại nhường {sum(nhuong.values())} e ≠ phi kim nhận {sum(nhan.values())} e.")
        con = dict(nhuong)
        chuyen = []
        for j in pk:
            can = nhan[j]
            for i in sorted(kl, key=lambda i: abs(i - j)):
                while can and con[i]:
                    chuyen.append((i, j))
                    con[i] -= 1
                    can -= 1
        # mặt chấm: e đơn hướng về đối tác
        X = {}
        vi = {}
        for idx, (k, e, h) in enumerate(ds):
            if idx:
                b += f"\\node at ({x+0.35:.2f},0) {{$+$}};"
                x += 0.75
            mat = {}
            if k in _KIM_LOAI:
                for (i, j) in chuyen:
                    if i == idx:
                        hh = 'r' if j > i else 'l'
                        mat[hh] = mat.get(hh, 0) + 1
            else:
                for (i, j) in chuyen:
                    if j == idx:
                        hh = 'r' if i > j else 'l'
                        mat[hh] = mat.get(hh, 0) + 1
            cx = x + 0.45
            t, v = _cham_nguyen_tu(k, e, cx, 0, mat)
            b += t
            X[idx], vi[idx] = cx, v
            x = cx + 0.55
        if mui_ten_e:
            dem = {}
            for (i, j) in chuyen:
                hi = 'r' if j > i else 'l'
                hj = 'l' if j > i else 'r'
                ni = dem.get((i, hi), 0)
                nj = dem.get((j, hj), 0)
                dem[(i, hi)] = ni + 1
                dem[(j, hj)] = nj + 1
                p0 = vi[i][hi][ni]
                p1 = vi[j][hj][nj]
                b += (f"\\draw[-{{Stealth[length=4pt]}},red!70!black,line width=0.7pt] ({p0[0]:.3f},{p0[1]+0.08:.3f}) "
                      f"to[bend left=55] ({p1[0]:.3f},{p1[1]+0.08:.3f});")
        b += f"\\draw[-{{Stealth[length=6pt]}},line width=0.9pt] ({x+0.1:.2f},0) -- ({x+0.9:.2f},0);"
        x += 1.2
        for n_, (k, e, h) in enumerate(ds):
            if n_:
                b += f"\\node at ({x+0.2:.2f},0) {{$+$}};"
                x += 0.45
            if k in _KIM_LOAI:
                dt = ('' if e == 1 else str(e)) + '+'
                b += f"\\node[font=\\large] at ({x+0.35:.2f},0) {{$\\mathrm{{{k}}}^{{{dt}}}$}};"
                x += 0.85
            else:
                cx = x + 0.6
                t, _ = _cham_nguyen_tu(k, 8, cx, 0, None)
                b += t.replace('circle (1.25pt)', 'circle (1.25pt)')
                b += f"\\draw ({cx-0.5:.2f},0.42) -- ({cx-0.58:.2f},0.42) -- ({cx-0.58:.2f},-0.42) -- ({cx-0.5:.2f},-0.42);"
                b += f"\\draw ({cx+0.5:.2f},0.42) -- ({cx+0.58:.2f},0.42) -- ({cx+0.58:.2f},-0.42) -- ({cx+0.5:.2f},-0.42);"
                dt = ('' if 8 - e == 1 else str(8 - e)) + '-'
                b += f"\\node[font=\\small,anchor=south west,inner sep=1pt] at ({cx+0.58:.2f},0.3) {{${dt}$}};"
                x = cx + 1.05
        if phai:
            b += f"\\draw[-{{Stealth[length=6pt]}},line width=0.9pt] ({x+0.1:.2f},0) -- ({x+0.9:.2f},0);"
            b += f"\\node[font=\\large,anchor=west] at ({x+1.0:.2f},0) {{{_tex_hoa(phai) or phai}}};"
    elif kieu == 'cht':
        if phai is None:
            raise ValueError("[PHANH so_do_lien_ket] kieu='cht' cần phai (spec phân tử).")
        nt, lk, q, dt = _chuan_hoa(phai)
        tong_trai = sum(e * h for k, e, h in ds)
        tong_pt = sum(_VAL[k] for k, _, _ in nt) - dt
        if tong_trai != tong_pt:
            raise ValueError(f"[PHANH so_do_lien_ket] e hoá trị vế trái {tong_trai} ≠ phân tử {tong_pt}.")
        if vong_tron:
            if len(nt) != 2:
                raise ValueError("[PHANH so_do_lien_ket] vong_tron chỉ cho phân tử 2 nguyên tử.")
            bac = lk[0][2]
            k1, k2 = nt[0][0], nt[1][0]
            e1, e2 = _VAL[k1], _VAL[k2]

            def _vong(cx, k, e, bo=None, so_bo=0):
                t = f"\\draw[line width=0.9pt] ({cx:.2f},0) circle (0.8);\\node[font=\\large] at ({cx:.2f},0) {{$\\mathrm{{{k}}}$}};"
                goc = [90 + 360 * kk / e for kk in range(e)]
                for g in goc:
                    t += f"\\fill ({cx+0.8*math.cos(math.radians(g)):.3f},{0.8*math.sin(math.radians(g)):.3f}) circle (1.6pt);"
                return t
            b += _vong(0.9, k1, e1) + "\\node at (2.25,0) {$+$};" + _vong(3.6, k2, e2)
            b += "\\draw[-{Stealth[length=6pt]},line width=0.9pt] (4.7,0) -- (5.6,0);"
            c1, c2 = 6.7, 7.9
            b += f"\\draw[line width=0.9pt] ({c1},0) circle (0.8);\\draw[line width=0.9pt] ({c2},0) circle (0.8);"
            b += f"\\node[font=\\large] at ({c1-0.2},0) {{$\\mathrm{{{k1}}}$}};\\node[font=\\large] at ({c2+0.2},0) {{$\\mathrm{{{k2}}}$}};"
            for s in range(2 * bac):
                yy = (s - (2 * bac - 1) / 2) * 0.17
                b += f"\\fill ({(c1+c2)/2:.3f},{yy:.3f}) circle (1.6pt);"
            for cx, e, trai_ in ((c1, e1 - bac, True), (c2, e2 - bac, False)):
                for kk in range(e):
                    g = 55 + 250 * (kk + 0.5) / e
                    g = g if trai_ else 180 - g
                    b += f"\\fill ({cx+0.8*math.cos(math.radians(g)):.3f},{0.8*math.sin(math.radians(g)):.3f}) circle (1.6pt);"
            b += _dan((c1 + c2) / 2, -0.35, (c1 + c2) / 2, -1.2) + _callout((c1 + c2) / 2, -1.35, N.so('Cặp electron dùng chung'))
        else:
            for idx, (k, e, h) in enumerate(ds):
                if idx:
                    b += f"\\node at ({x+0.3:.2f},0) {{$+$}};"
                    x += 0.65
                u = min(e, 8 - e) if k != 'H' else 1
                trai_co = idx > 0
                phai_co = idx < len(ds) - 1
                mat = {}
                if trai_co and phai_co:
                    mat = {'l': u // 2, 'r': u - u // 2}
                elif phai_co:
                    mat = {'r': u}
                elif trai_co:
                    mat = {'l': u}
                mat = {h_: v for h_, v in mat.items() if v}
                if h > 1:
                    b += f"\\node[font=\\large,anchor=east] at ({x+0.25:.2f},0) {{${h}$}};"
                    x += 0.15
                cx = x + 0.45
                t, _ = _cham_nguyen_tu(k, e, cx, 0, mat)
                b += t
                x = cx + 0.5
            b += f"\\draw[-{{Stealth[length=6pt]}},line width=0.9pt] ({x+0.1:.2f},0) -- ({x+0.9:.2f},0);"
            x += 1.0
            dang = ['electron', 'lewis', 'cau_tao'] if ba_dang else ['electron']
            ten = {'electron': 'Công thức electron', 'lewis': 'Công thức Lewis', 'cau_tao': 'Công thức cấu tạo'}
            for n_, kd in enumerate(dang):
                if n_:
                    b += f"\\node at ({x+0.15:.2f},0) {{;}};"
                    x += 0.4
                t, bb = _ve_pt(nt, lk, q, dt, kd, 0, 0)
                dx = x - bb[0]
                b += f"\\begin{{scope}}[shift={{({dx:.3f},0)}}]{t}\\end{{scope}}"
                if ba_dang:
                    b += _callout(dx + (bb[0] + bb[1]) / 2, min(bb[2], -0.6) - 0.35, N.so(ten[kd]))
                x = dx + bb[1] + 0.1
    else:
        raise ValueError("[PHANH so_do_lien_ket] kieu 'ion'|'cht'.")
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(so_do_lien_ket, N.cg)
    return p


so_do_lien_ket.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 4. tinh_the_nacl
# ═══════════════════════════════════════════════════════════════════
def tinh_the_nacl(kieu='rong', nhan_ion=True, out='hoa10_NaCl', tra_bytes=False):
    """Mạng tinh thể NaCl 3×3×3 nút, ion Na+ (nhỏ, cam) và Cl− (lớn, lục) XEN KẼ theo cả 3 chiều
       (mỗi ion có 6 ion trái dấu gần nhất). kieu='rong': quả cầu nhỏ + thanh nối; 'dac': quả cầu
       xếp chặt. nhan_ion: ghi Na+ / Cl− có đường dẫn. Hình cố định nghĩa, không tham số số liệu."""
    if kieu not in ('rong', 'dac'):
        raise ValueError("[PHANH tinh_the_nacl] kieu 'rong'|'dac'.")
    s = 1.0 if kieu == 'rong' else 0.9
    def P(i, j, k):
        return (i * s + 0.5 * k * s * 0.82, j * s + 0.5 * k * s * 0.57)
    nut = [(i, j, k) for i in range(3) for j in range(3) for k in range(3)]
    b = ""
    if kieu == 'rong':
        for i, j, k in nut:
            for di, dj, dk in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                if i + di < 3 and j + dj < 3 and k + dk < 3:
                    a, c = P(i, j, k), P(i + di, j + dj, k + dk)
                    b += f"\\draw[black!45,line width=1.1pt] ({a[0]:.3f},{a[1]:.3f}) -- ({c[0]:.3f},{c[1]:.3f});"
    for i, j, k in sorted(nut, key=lambda t: (-t[2], t[1], t[0])):
        cl = (i + j + k) % 2 == 0
        r = (0.2 if cl else 0.13) if kieu == 'rong' else (0.5 if cl else 0.3)
        x, y = P(i, j, k)
        b += f"\\shade[ball color={'clo' if cl else 'nat'}] ({x:.3f},{y:.3f}) circle ({r});"
    if nhan_ion:
        a = P(2, 0, 0)       # Cl (2+0+0 chẵn)
        c = P(1, 0, 0)       # Na
        b += _dan(a[0], a[1] - 0.15, a[0] + 0.8, -0.9) + f"\\node[anchor=west] at ({a[0]+0.82:.2f},-0.95) {{$\\mathrm{{Cl^-}}$}};"
        b += _dan(c[0], c[1] - 0.1, c[0] - 0.3, -0.9) + f"\\node[anchor=east] at ({c[0]-0.3:.2f},-0.95) {{$\\mathrm{{Na^+}}$}};"
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


tinh_the_nacl.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 5. dung_cu_thu_dan_dien
# ═══════════════════════════════════════════════════════════════════
def dung_cu_thu_dan_dien(den_sang=None, coc=None, out='hoa10_thuDanDien', tra_bytes=False, trang_thai=None, nhan_coc=True):
    """Dụng cụ thử tính dẫn điện: thân hộp, đèn tín hiệu trên đỉnh ①, hai chân kim loại ②.
       den_sang: None (chỉ dụng cụ) | True (đèn sáng — có tia) | False (đèn tắt).
       coc: nhãn chất lỏng trong cốc (vd 'dd NaCl', 'Nước cất', 'NaCl nóng chảy') — chân nhúng vào cốc.
       PHANH: den_sang True/False phải đi kèm coc (có vật thử mới có kết quả).
       40r: trang_thai None (tự nhận: có chữ 'rắn' ⇒ 'ran', còn lại 'long') | 'long' | 'ran' —
            'ran' vẽ khối tinh thể trắng-xám dưới đáy cốc, KHÔNG nền chất lỏng.
            nhan_coc=False: không ghi nhãn cốc (khi chú thích con của luoiHinh đã gọi tên) ⇒ hình đồng bộ."""
    if den_sang is not None and coc is None:
        raise ValueError("[PHANH dung_cu_thu_dan_dien] kết quả đèn (den_sang) phải đi kèm coc chất thử.")
    N = _Nhan()
    N.so('Đèn tín hiệu')
    N.so('Chân kim loại')
    b = "\\filldraw[fill=black!12,line width=1pt] (-0.5,1.2) rectangle (0.5,3.0);"
    mau = 'yellow!85' if den_sang else 'white'
    b += f"\\filldraw[fill={mau},line width=1pt] (0,3.35) circle (0.33);"
    b += "\\fill[black!50] (-0.18,2.98) rectangle (0.18,3.08);"
    if den_sang:
        for g in range(30, 160, 25):
            c, s_ = math.cos(math.radians(g)), math.sin(math.radians(g))
            b += f"\\draw[orange,line width=1pt] ({0.42*c:.2f},{3.35+0.42*s_:.2f}) -- ({0.68*c:.2f},{3.35+0.68*s_:.2f});"
    b += "\\draw[line width=1.6pt,black!65] (-0.25,1.2) -- (-0.25,0.0) (0.25,1.2) -- (0.25,0.0);"
    if coc:
        if trang_thai is None:
            trang_thai = 'ran' if 'rắn' in str(coc) else 'long'
        if trang_thai not in ('long', 'ran'):
            raise ValueError("[PHANH dung_cu_thu_dan_dien] trang_thai 'long'|'ran'.")
        if trang_thai == 'long':
            b += "\\fill[blue!12] (-0.85,-0.75) rectangle (0.85,0.45);"
        else:   # 40r: khối tinh thể rắn, không chất lỏng
            b += "\\fill[black!8] (-0.85,-0.75) -- (-0.85,-0.2) -- (-0.55,-0.05) -- (-0.2,-0.15) -- (0.15,-0.02) -- (0.5,-0.12) -- (0.85,-0.2) -- (0.85,-0.75) -- cycle;"
            for i in range(6):
                for j in range(2):
                    x = -0.72 + i * 0.29 + (0.14 if j else 0)
                    y = -0.62 + j * 0.27
                    if x + 0.18 < 0.82:
                        b += f"\\filldraw[fill=white,draw=black!55,line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x+0.18:.2f},{y+0.18:.2f});"
        b += "\\draw[thuytinh,line width=1.1pt] (-0.85,0.9) -- (-0.85,-0.75) -- (0.85,-0.75) -- (0.85,0.9);"
        b += "\\draw[line width=1.6pt,black!65] (-0.25,1.2) -- (-0.25,-0.5) (0.25,1.2) -- (0.25,-0.5);"   # vẽ lại TRỌN chân sau nền (40f: hết đứt nét)
        if nhan_coc:
            t = _tex_hoa(coc)
            b += _dan(0.6, -0.4, 1.35, -0.4)
            b += (f"\\node[anchor=west,font=\\small] at (1.4,-0.4) {{{t}}};" if t else _callout(1.5, -0.4, N.so(coc)))
    b += _dan(0.3, 3.5, 0.95, 3.9) + _callout(1.1, 3.95, 1)
    b += _dan(-0.25, 0.8, -1.0, 0.8) + _callout(-1.15, 0.8, 2)
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(dung_cu_thu_dan_dien, N.cg)
    return p


dung_cu_thu_dan_dien.CHU_GIAI = {1: 'Đèn tín hiệu', 2: 'Chân kim loại'}


# ═══════════════════════════════════════════════════════════════════
# 6. xen_phu_orbital
# ═══════════════════════════════════════════════════════════════════
def _ao_s(x, y, mau, r=0.42):
    return f"\\shade[ball color={mau},opacity=0.75] ({x:.2f},{y:.2f}) circle ({r});"


def _ao_p(x, y, mau, goc=0, L=0.62, w=0.3):
    t = ""
    for sgn in (1, -1):
        cx = x + sgn * L * math.cos(math.radians(goc))
        cy = y + sgn * L * math.sin(math.radians(goc))
        t += f"\\shade[ball color={mau},opacity=0.75,rotate around={{{goc}:({cx:.2f},{cy:.2f})}}] ({cx:.2f},{cy:.2f}) ellipse ({L:.2f} and {w:.2f});"
    t += f"\\fill ({x:.2f},{y:.2f}) circle (1.3pt);"
    return t


def xen_phu_orbital(kieu='s-p', nhan=True, out='hoa10_xenPhu', tra_bytes=False):
    """Sự xen phủ orbital: AO + AO → vùng xen phủ. kieu:
       's-s', 's-p', 'p-p' — xen phủ TRỤC (dọc đường nối hai hạt nhân) ⇒ liên kết σ;
       'pi' — hai AO p song song xen phủ BÊN ⇒ liên kết π.
       nhan=True: ghi 'AO s'/'AO p' dưới từng AO và σ/π dưới vùng xen phủ; trục nối hạt nhân vẽ mũi tên."""
    if kieu not in ('s-s', 's-p', 'p-p', 'pi'):
        raise ValueError("[PHANH xen_phu_orbital] kieu 's-s'|'s-p'|'p-p'|'pi'.")
    a, c = (kieu.split('-') if kieu != 'pi' else ('p', 'p'))
    goc = 90 if kieu == 'pi' else 0
    ext = lambda t: 0.42 if t == 's' else (1.24 if goc == 0 else 0.3)
    cao = 1.24 if goc else 0.42
    def ve(t, x, mau):
        return _ao_s(x, 0, mau) if t == 's' else _ao_p(x, 0, mau, goc)
    x1 = 0.0
    x2 = x1 + ext(a) + 0.7 + ext(c)
    b = ve(a, x1, 'aoX') + f"\\node at ({x1 + ext(a) + 0.35:.2f},0) {{$+$}};" + ve(c, x2, 'aoY')
    yl = -cao - 0.4
    if nhan:
        b += f"\\node[font=\\small] at ({x1:.2f},{yl:.2f}) {{AO {a}}};\\node[font=\\small] at ({x2:.2f},{yl:.2f}) {{AO {c}}};"
    x3 = x2 + ext(c) + 0.35
    b += f"\\draw[-{{Stealth[length=6pt]}},line width=0.9pt] ({x3:.2f},0) -- ({x3+0.8:.2f},0);"
    xa = x3 + 1.15 + ext(a)
    xb = xa + {'s-s': 0.55, 's-p': 1.2, 'p-p': 1.6, 'pi': 0.42}[kieu]
    b += ve(a, xa, 'aoX') + ve(c, xb, 'aoY')
    b += f"\\draw[-{{Stealth[length=5pt]}},line width=0.7pt] ({xa-ext(a)-0.25:.2f},0) -- ({xb+ext(c)+0.35:.2f},0);"
    if nhan:
        b += f"\\node[font=\\small] at ({(xa+xb)/2:.2f},{yl:.2f}) {{${'\\pi' if kieu == 'pi' else '\\sigma'}$}};"
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


xen_phu_orbital.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 7. lien_ket_hydrogen
# ═══════════════════════════════════════════════════════════════════
def lien_ket_hydrogen(chuoi, kieu='don_gian', delta=True, cham_hai_dau=True,
                      out='hoa10_lkH', tra_bytes=False):
    """Chuỗi liên kết hydrogen ngang: ···X–H···Y–H···
       chuoi: list đơn vị (X, treo[, co_H]) — X nguyên tử âm điện (N, O, F); treo: nhóm gắn thêm vào X
       (str hoặc list ≤ 2, vd 'H', 'C2H5', ['H','H'] — đặt dưới rồi trên X); co_H (mặc định True):
       X có H hướng sang phải tạo liên kết hydrogen với đơn vị kế tiếp. Liên kết hydrogen = nét chấm
       từ H tới X kế tiếp. delta=True: δ− trên X, δ+ trên H. kieu='cap_e': vẽ cặp e chưa liên kết của
       X (phía nhận liên kết hydrogen). PHANH: X ∈ {N, O, F} (liên kết hydrogen chỉ với nguyên tử độ âm
       điện lớn, có cặp e riêng); đơn vị cuối mới được co_H=False."""
    if kieu not in ('don_gian', 'cap_e'):
        raise ValueError("[PHANH lien_ket_hydrogen] kieu 'don_gian'|'cap_e'.")
    ds = []
    for n_, u in enumerate(chuoi):
        X, treo = u[0], u[1]
        coH = u[2] if len(u) > 2 else True
        if X not in ('N', 'O', 'F'):
            raise ValueError(f"[PHANH lien_ket_hydrogen] {X} không tạo liên kết hydrogen (chỉ N, O, F).")
        if not coH and n_ != len(chuoi) - 1:
            raise ValueError("[PHANH lien_ket_hydrogen] chỉ đơn vị CUỐI được co_H=False.")
        if X == 'F' and treo:
            raise ValueError("[PHANH lien_ket_hydrogen] F trong HF không có nhóm treo.")
        ds.append((X, [treo] if isinstance(treo, str) else list(treo or []), coH))
    b = ""
    x = 0.0
    if cham_hai_dau:
        b += f"\\draw[line width=1.2pt,dotted] (-0.8,0) -- (-0.25,0);"
    for n_, (X, treo, coH) in enumerate(ds):
        b += f"\\node[font=\\large] at ({x:.2f},0) {{$\\mathrm{{{X}}}$}};"
        if delta:
            dxl = 0.22 if len(treo) > 1 else 0.0
            b += f"\\node[font=\\scriptsize] at ({x+dxl:.2f},0.42) {{$\\delta^-$}};"
        if kieu == 'cap_e' and (n_ or cham_hai_dau):
            b += f"\\fill ({x-0.27:.2f},0.06) circle (1.2pt);\\fill ({x-0.27:.2f},-0.06) circle (1.2pt);"
        for m, g in enumerate(treo[:2]):
            sy = -1 if m == 0 else 1
            b += f"\\draw[line width=0.8pt] ({x:.2f},{0.25*sy:.2f}) -- ({x-0.25:.2f},{0.75*sy:.2f});"
            b += f"\\node[font=\\normalsize,anchor={'north' if sy < 0 else 'south'}] at ({x-0.3:.2f},{0.78*sy:.2f}) {{{_tex_hoa(g) or g}}};"
        if coH:
            b += f"\\draw[line width=0.8pt] ({x+0.25:.2f},0) -- ({x+0.75:.2f},0);"
            b += f"\\node[font=\\large] at ({x+0.95:.2f},0) {{$\\mathrm{{H}}$}};"
            if delta:
                b += f"\\node[font=\\scriptsize] at ({x+0.95:.2f},0.42) {{$\\delta^+$}};"
            if n_ < len(ds) - 1 or cham_hai_dau:
                b += f"\\draw[line width=1.2pt,dotted] ({x+1.18:.2f},0) -- ({x+1.85:.2f},0);"
            x += 2.1
        else:
            x += 1.0
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


lien_ket_hydrogen.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 8. luong_cuc_tam_thoi
# ═══════════════════════════════════════════════════════════════════
CHU_GIAI_LUONG_CUC = {1: 'Phân tử không phân cực (electron phân bố đều)',
                      2: 'Lưỡng cực tạm thời (electron dồn về một phía)',
                      3: 'Lưỡng cực cảm ứng ở phân tử bên cạnh',
                      4: 'Lực hút giữa các lưỡng cực (tương tác van der Waals)'}


def luong_cuc_tam_thoi(out='hoa10_luongCuc', tra_bytes=False):
    """Ba giai đoạn hình thành tương tác van der Waals: ① phân tử không phân cực (đám mây e đều);
       ② electron chuyển động dồn về một phía → lưỡng cực tạm thời δ− δ+; ③ lưỡng cực này cảm ứng
       phân tử bên cạnh thành lưỡng cực; ④ lực hút giữa hai lưỡng cực. Không tham số."""
    b = "\\shade[inner color=blue!25,outer color=blue!45] (0,0) ellipse (0.9 and 0.5);"
    b += "\\draw[-{Stealth[length=6pt]},line width=1pt] (1.2,0) -- (1.9,0);"
    b += "\\shade[left color=blue!55,right color=blue!10] (3.1,0) ellipse (0.9 and 0.5);"
    b += "\\node[font=\\small] at (2.65,0) {$\\delta^-$};\\node[font=\\small] at (3.55,0) {$\\delta^+$};"
    b += "\\draw[-{Stealth[length=6pt]},line width=1pt] (4.3,0) -- (5.0,0);"
    for cx in (6.2, 8.3):
        b += f"\\shade[left color=blue!55,right color=blue!10] ({cx},0) ellipse (0.9 and 0.5);"
        b += f"\\node[font=\\small] at ({cx-0.45},0) {{$\\delta^-$}};\\node[font=\\small] at ({cx+0.45},0) {{$\\delta^+$}};"
    b += "\\draw[{Stealth[length=4pt]}-{Stealth[length=4pt]},red!70!black,line width=0.9pt,dashed] (6.85,0) -- (7.65,0);"
    b += _dan(0, -0.5, 0, -1.0) + _callout(0, -1.15, 1)
    b += _dan(3.1, -0.5, 3.1, -1.0) + _callout(3.1, -1.15, 2)
    b += _dan(8.3, -0.5, 8.3, -1.0) + _callout(8.3, -1.15, 3)
    b += _dan(7.25, 0.05, 7.25, 0.85) + _callout(7.25, 1.0, 4)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


luong_cuc_tam_thoi.CHU_GIAI = CHU_GIAI_LUONG_CUC


# ═══════════════════════════════════════════════════════════════════
# 9. cong_thuc_cau_tao  (TikZ thuần — KHÔNG phụ thuộc gói chemfig)
# ═══════════════════════════════════════════════════════════════════
_HOA_TRI = {'H': 1, 'F': 1, 'Cl': 1, 'Br': 1, 'I': 1, 'O': 2, 'S': 2, 'N': 3, 'C': 4, 'Si': 4}


def _thang_ct(ds, bac):
    return {'nt': [(k, i, 0) for i, k in enumerate(ds)], 'lk': [(i, i + 1, b) for i, b in enumerate(bac)]}


_MAU_CT = {
    'but-2-yne': {'nt': [('H', 0, 0), ('C', 1, 0), ('H', 1, 1), ('H', 1, -1), ('C', 2, 0), ('C', 3, 0),
                         ('C', 4, 0), ('H', 4, 1), ('H', 4, -1), ('H', 5, 0)],
                  'lk': [(0, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1), (4, 5, 3), (5, 6, 1), (6, 7, 1), (6, 8, 1), (6, 9, 1)]},
    'buta-1,3-diene': {'nt': [('C', 1, 0), ('C', 2, 0), ('C', 3, 0), ('C', 4, 0), ('H', 1, 1), ('H', 1, -1),
                              ('H', 2, 1), ('H', 3, -1), ('H', 4, 1), ('H', 4, -1)],
                       'lk': [(0, 1, 2), (1, 2, 1), (2, 3, 2), (0, 4, 1), (0, 5, 1), (1, 6, 1), (2, 7, 1),
                              (3, 8, 1), (3, 9, 1)]},
    'pentane': _thang_ct(['CH3', 'CH2', 'CH2', 'CH2', 'CH3'], [1, 1, 1, 1]),
    'neopentane': {'nt': [('C', 0, 0), ('CH3', -1, 0), ('CH3', 1, 0), ('CH3', 0, 1), ('CH3', 0, -1)],
                   'lk': [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)]},
    'ethanol': _thang_ct(['CH3', 'CH2', 'O', 'H'], [1, 1, 1]),
    'acetic acid': {'nt': [('CH3', 0, 0), ('C', 1, 0), ('O', 1, 1), ('O', 2, 0), ('H', 3, 0)],
                    'lk': [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1)]},
}


def cong_thuc_cau_tao(spec=None, mau=None, out='hoa10_ctct', tra_bytes=False):
    """Công thức cấu tạo (khai triển hoặc thu gọn) vẽ bằng TikZ thuần. Khai MỘT trong hai:
       mau = tên mẫu sẵn ('but-2-yne', 'buta-1,3-diene' — khai triển; 'pentane', 'neopentane',
             'ethanol', 'acetic acid' — thu gọn);
       spec = {'nt': [(nhãn, x, y)…] trên lưới ô vuông, 'lk': [(i, j, 1|2|3)…]} — nhãn là nguyên tử
             ('C','H','O'…) hoặc nhóm ('CH3','C2H5'…).
       PHANH: liên kết theo phương ngang/dọc, không cắt nguyên tử; nguyên tử đơn (không phải nhóm)
       có tổng bậc liên kết ĐÚNG hoá trị (H 1, O 2, N 3, C 4, halogen 1).
       Vòng thơm/khung vòng (vd cafein): CHƯA hỗ trợ — dùng công thức phân tử thay hình."""
    if (spec is None) == (mau is None):
        raise ValueError("[PHANH cong_thuc_cau_tao] khai đúng MỘT trong hai: spec hoặc mau.")
    if mau is not None:
        if mau not in _MAU_CT:
            raise ValueError(f"[PHANH cong_thuc_cau_tao] chưa có mẫu {mau!r}: {', '.join(_MAU_CT)} "
                             f"(cafein/vòng: dùng công thức phân tử).")
        spec = _MAU_CT[mau]
    nt, lk = spec['nt'], spec['lk']
    vt = {(x, y): i for i, (_, x, y) in enumerate(nt)}
    if len(vt) != len(nt):
        raise ValueError("[PHANH cong_thuc_cau_tao] hai nhãn trùng vị trí.")
    tong = [0] * len(nt)
    for i, j, bac in lk:
        if bac not in (1, 2, 3):
            raise ValueError("[PHANH cong_thuc_cau_tao] bậc liên kết 1|2|3.")
        dx, dy = nt[j][1] - nt[i][1], nt[j][2] - nt[i][2]
        if not ((dx == 0) ^ (dy == 0)):
            raise ValueError(f"[PHANH cong_thuc_cau_tao] liên kết {i}–{j} phải ngang/dọc.")
        L = abs(dx) + abs(dy)
        for s_ in range(1, L):
            if (nt[i][1] + dx // L * s_, nt[i][2] + dy // L * s_) in vt:
                raise ValueError(f"[PHANH cong_thuc_cau_tao] liên kết {i}–{j} cắt qua nhãn khác.")
        tong[i] += bac
        tong[j] += bac
    for i, (k, _, _) in enumerate(nt):
        if k in _HOA_TRI and tong[i] != _HOA_TRI[k]:
            raise ValueError(f"[PHANH cong_thuc_cau_tao] {k} (vị trí {i}) có tổng bậc {tong[i]} ≠ hoá trị {_HOA_TRI[k]}.")
    d = 1.15
    b = ""
    for i, (k, x, y) in enumerate(nt):
        b += f"\\node[font=\\large,inner sep=0pt] at ({x*d:.2f},{y*d:.2f}) {{{_tex_hoa(k) or k}}};"
    def r_(k, ngang):
        t = re.sub(r'\d', '', k)
        return (0.16 + 0.1 * len(t) + 0.06 * (len(k) - len(t))) if ngang else 0.24
    for i, j, bac in lk:
        (ki, xi, yi), (kj, xj, yj) = nt[i], nt[j]
        ngang = yi == yj
        L = math.hypot(xj - xi, yj - yi)
        ux, uy = (xj - xi) / L, (yj - yi) / L
        a1 = (xi * d + ux * r_(ki, ngang), yi * d + uy * r_(ki, ngang))
        a2 = (xj * d - ux * r_(kj, ngang), yj * d - uy * r_(kj, ngang))
        for o in {1: [0], 2: [-0.055, 0.055], 3: [-0.085, 0, 0.085]}[bac]:
            b += (f"\\draw[line width=0.8pt] ({a1[0]-uy*o:.3f},{a1[1]+ux*o:.3f}) -- ({a2[0]-uy*o:.3f},{a2[1]+ux*o:.3f});")
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


cong_thuc_cau_tao.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 10. tiep_xuc_phan_tu
# ═══════════════════════════════════════════════════════════════════
def _zigzag(x, y):
    pts = [(x + i * 0.55, y + (0.25 if i % 2 else 0)) for i in range(5)]
    return pts, "\\draw[line width=1.4pt] " + " -- ".join(f"({a:.2f},{c:.2f})" for a, c in pts) + ";"


def tiep_xuc_phan_tu(kieu='pentane', out='hoa10_tiepXuc', tra_bytes=False):
    """Tương tác van der Waals phụ thuộc diện tích tiếp xúc. kieu='pentane': hai mạch thẳng zig-zag
       song song, NHIỀU nét lượn (tiếp xúc) giữa hai mạch; 'neopentane': hai phân tử dạng cầu (chữ thập
       C(CH3)4), CHỈ MỘT điểm tiếp xúc ①; 'ca_hai': đặt cạnh nhau để so sánh."""
    if kieu not in ('pentane', 'neopentane', 'ca_hai'):
        raise ValueError("[PHANH tiep_xuc_phan_tu] kieu 'pentane'|'neopentane'|'ca_hai'.")
    b = ""
    cg = {}
    if kieu in ('pentane', 'ca_hai'):
        p1, t1 = _zigzag(0, 0.9)
        p2, t2 = _zigzag(0, 0)
        b += t1 + t2
        for (a, c), (d, e) in zip(p1, p2):
            b += f"\\draw[red!70!black,decorate,decoration={{snake,amplitude=0.6pt,segment length=3pt}}] ({a:.2f},{c-0.08:.2f}) -- ({d:.2f},{e+0.08:.2f});"
        for a, c in p1 + p2:
            b += f"\\fill ({a:.2f},{c:.2f}) circle (2.2pt);"
    if kieu in ('neopentane', 'ca_hai'):
        ox = 3.6 if kieu == 'ca_hai' else 0
        for cx in (ox, ox + 1.55):
            b += f"\\fill ({cx:.2f},0.45) circle (2.4pt);"
            for g in (45, 135, 225, 315):
                ex, ey = cx + 0.5 * math.cos(math.radians(g)), 0.45 + 0.5 * math.sin(math.radians(g))
                b += f"\\draw[line width=1.4pt] ({cx:.2f},0.45) -- ({ex:.2f},{ey:.2f});\\fill ({ex:.2f},{ey:.2f}) circle (2.2pt);"
        xa = ox + 0.5 * math.cos(math.radians(45))
        xb = ox + 1.55 + 0.5 * math.cos(math.radians(135))
        y_ = 0.45 + 0.5 * math.sin(math.radians(45))
        b += f"\\draw[red!70!black,decorate,decoration={{snake,amplitude=0.6pt,segment length=3pt}}] ({xa+0.06:.2f},{y_:.2f}) -- ({xb-0.06:.2f},{y_:.2f});"
        b += _dan((xa + xb) / 2, y_ + 0.05, (xa + xb) / 2, y_ + 0.6) + _callout((xa + xb) / 2, y_ + 0.75, 1)
        cg = {1: 'Điểm tiếp xúc'}
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(tiep_xuc_phan_tu, cg)
    return p


tiep_xuc_phan_tu.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 11. truc_so_delta_chi
# ═══════════════════════════════════════════════════════════════════
CHU_GIAI_DELTA = {1: 'Liên kết cộng hoá trị không phân cực', 2: 'Liên kết cộng hoá trị phân cực',
                  3: 'Liên kết ion'}


def truc_so_delta_chi(out='hoa10_trucDelta', tra_bytes=False):
    """Trục hiệu độ âm điện Δχ với hai mốc 0,4 và 1,7 (quy ước SGK) chia 3 vùng ①②③ — xem .CHU_GIAI.
       Không tham số."""
    k = 2.0
    b = f"\\draw[-{{Stealth[length=6pt]}},line width=1pt] (0,0) -- ({3.0*k:.2f},0) node[right] {{$\\Delta\\chi$}};"
    for v, t in ((0, '0'), (0.4, '0{,}4'), (1.7, '1{,}7')):
        b += f"\\draw[line width=1pt] ({v*k:.2f},0.12) -- ({v*k:.2f},-0.12) node[below] {{${t}$}};"
    for n_, (a, c) in enumerate(((0, 0.4), (0.4, 1.7), (1.7, 2.9)), 1):
        b += f"\\draw[{{Stealth[length=4pt]}}-{{Stealth[length=4pt]}},black!60] ({a*k+0.04:.2f},0.45) -- ({c*k-0.04:.2f},0.45);"
        b += _callout((a + c) / 2 * k, 0.85, n_)
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


truc_so_delta_chi.CHU_GIAI = CHU_GIAI_DELTA
