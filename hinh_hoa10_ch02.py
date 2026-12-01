#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa10_ch02.py — ENTRY chương: Hóa học 10 (KNTT) Chương 2
#   "Bảng tuần hoàn các nguyên tố hoá học và định luật tuần hoàn"
#   Hàm KHAI NGHĨA (generator độc lập, Đ5.9):
#     • o_nguyen_to         : một ô nguyên tố + chú thích ①–④(⑤)
#     • bang_tuan_hoan      : bảng tuần hoàn (đầy đủ / nhóm A / rút gọn 4 chu kì / nền màu + mũi tên điền)
#     • luoi_o_vi_tri       : lưới chu kì × nhóm có ô đánh chữ (bài suy luận vị trí)
#     • do_thi_tuan_hoan    : đồ thị đại lượng (bán kính, độ âm điện, I1…) theo Z
#     • ban_kinh_nguyen_tu  : lưới chu kì × nhóm A, hình tròn bán kính TỈ LỆ pm
#     • ong_nghiem_truoc_sau: ống nghiệm trước/sau thí nghiệm đổi màu (dùng lại CH07)
#   Bảng nguyên tố trong module CHỈ chứa Z ↔ kí hiệu ↔ vị trí ↔ loại (kim loại/phi kim/khí hiếm)
#   — không chứa nguyên tử khối/tên (số liệu đó do đề khai, tránh sai lệch nguồn).
#   Chữ trong hình CHỈ ASCII/công thức; nhãn tiếng Việt → số chú thích + .CHU_GIAI.
#   [40b ĐỀ XUẤT · nối 40a] Ông Bụt (Hóa THPT) 2026-12-01.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / hinh_core.py / module khác.
# ═══════════════════════════════════════════════════════════════════
import math
import re
import hinh_core as _HC
from hinh_hoa10_ch01 import _callout, _dan

LOP_MODULE = [10]
CUA_RENDER = {'o_nguyen_to', 'bang_tuan_hoan', 'luoi_o_vi_tri', 'do_thi_tuan_hoan',
              'ban_kinh_nguyen_tu', 'ong_nghiem_truoc_sau'}

_PRE = (r'\documentclass[border=5pt]{standalone}'
        r'\usepackage{tikz}\usepackage{amsmath}'
        r'\usetikzlibrary{arrows.meta,shapes.arrows,decorations.pathmorphing}'
        r'\definecolor{kl}{RGB}{185,210,240}'
        r'\definecolor{pk}{RGB}{245,190,185}'
        r'\definecolor{kh}{RGB}{190,230,195}'
        r'\definecolor{ct}{RGB}{250,230,160}'
        r'\definecolor{klD}{RGB}{40,90,170}'
        r'\definecolor{pkD}{RGB}{200,40,40}'
        r'\definecolor{thuytinh}{RGB}{70,90,110}'
        r'\definecolor{tq}{RGB}{60,180,180}'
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
# BẢNG NGUYÊN TỐ (Z ↔ kí hiệu ↔ vị trí) — hạ tầng
# ═══════════════════════════════════════════════════════════════════
_KH = ('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se '
       'Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb '
       'Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm '
       'Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og').split()
assert len(_KH) == 118
_Z = {k: i + 1 for i, k in enumerate(_KH)}
_PHI_KIM = {'H', 'B', 'C', 'N', 'O', 'F', 'Si', 'P', 'S', 'Cl', 'As', 'Se', 'Br', 'Te', 'I', 'At', 'Ts'}
_KHI_HIEM = {'He', 'Ne', 'Ar', 'Kr', 'Xe', 'Rn', 'Og'}
_LA_MA = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']


def _vi_tri(Z):
    """→ (chu_ki, cot 1..18, f_hang) ; f_hang = 0 (bảng chính) | 1 (Ln) | 2 (An)."""
    if not 1 <= Z <= 118:
        raise ValueError(f"[PHANH] Z = {Z} ngoài 1–118.")
    if Z == 1:
        return 1, 1, 0
    if Z == 2:
        return 1, 18, 0
    moc = [(3, 10, 2), (11, 18, 3), (19, 36, 4), (37, 54, 5), (55, 86, 6), (87, 118, 7)]
    for a, c, ck in moc:
        if a <= Z <= c:
            k = Z - a
            if ck <= 3:
                return ck, (k + 1 if k < 2 else k + 11), 0
            if ck <= 5:
                return ck, k + 1, 0
            if k < 2:
                return ck, k + 1, 0
            if 2 <= k <= 16:                      # La..Lu / Ac..Lr  → hàng f (cột 3 giữ La/Ac)
                return ck, 3 + (k - 2), (1 if ck == 6 else 2)
            return ck, k - 14 + 1, 0


def _loai(Z):
    k = _KH[Z - 1]
    ck, cot, f = _vi_tri(Z)
    if k in _KHI_HIEM:
        return 'kh'
    if k in _PHI_KIM:
        return 'pk'
    if f or 3 <= cot <= 12:
        return 'ct'
    return 'kl'


def _nhom(Z):
    """Tên nhóm kiểu VN: 'IA', 'VIIIB'…"""
    ck, cot, f = _vi_tri(Z)
    if f or cot == 3:
        return 'IIIB'
    if cot <= 2:
        return _LA_MA[cot - 1] + 'A'
    if cot >= 13:
        return _LA_MA[cot - 11] + 'A'
    if 8 <= cot <= 10:
        return 'VIIIB'
    return {4: 'IVB', 5: 'VB', 6: 'VIB', 7: 'VIIB', 11: 'IB', 12: 'IIB'}[cot]


def _kiem_ki_hieu(Z, ki_hieu, ham):
    if not 1 <= Z <= 118:
        raise ValueError(f"[PHANH {ham}] Z = {Z} ngoài 1–118.")
    if ki_hieu is not None and _KH[Z - 1] != ki_hieu:
        raise ValueError(f"[PHANH {ham}] Z = {Z} là {_KH[Z-1]}, không phải {ki_hieu}.")


# ═══════════════════════════════════════════════════════════════════
# 1. o_nguyen_to
# ═══════════════════════════════════════════════════════════════════
def o_nguyen_to(Z, ki_hieu, ten, nguyen_tu_khoi, chu_thich=True, cau_hinh=None,
                out='hoa10_oNT', tra_bytes=False):
    """Một ô nguyên tố: góc trên-trái số hiệu Z, giữa kí hiệu LỚN, dưới tên (tiếng Anh/IUPAC,
       ASCII) và nguyên tử khối trung bình (chuỗi, vd '26,982' — giữ dấu phẩy). cau_hinh
       (tuỳ chọn, vd '3s^2 3p^1' hoặc 'ns^2'): dòng cấu hình electron hoá trị. chu_thich=True:
       đường dẫn ra số ①–④ (⑤ nếu có cau_hinh) — xem .CHU_GIAI. PHANH: Z khớp kí hiệu."""
    _kiem_ki_hieu(Z, ki_hieu, 'o_nguyen_to')
    if not str(ten).isascii():
        raise ValueError("[PHANH o_nguyen_to] tên nguyên tố viết ASCII theo IUPAC (vd 'aluminium').")
    mau = {'kl': 'kl', 'ct': 'ct', 'pk': 'pk', 'kh': 'kh'}[_loai(Z)]
    h = 2.6 if cau_hinh else 2.3
    b = f"\\fill[{mau}!60] (0,0) rectangle (2.0,{h});\\draw[line width=1pt] (0,0) rectangle (2.0,{h});"
    y = h
    b += f"\\node[anchor=north west,font=\\small\\bfseries] at (0.08,{y-0.06:.2f}) {{{Z}}};"
    b += f"\\node[font=\\Huge\\bfseries] at (1.1,{y-0.95:.2f}) {{{ki_hieu}}};"
    b += f"\\node[font=\\small] at (1.0,{y-1.62:.2f}) {{{ten}}};"
    b += f"\\node[font=\\small] at (1.0,{y-2.02:.2f}) {{{nguyen_tu_khoi}}};"
    if cau_hinh:
        b += f"\\node[font=\\small] at (1.0,0.25) {{${cau_hinh}$}};"
    cg = {}
    if chu_thich:
        b += _dan(0.25, y - 0.2, -0.7, y + 0.35) + _callout(-0.85, y + 0.42, 1)
        b += _dan(1.65, y - 0.95, 2.7, y - 0.95) + _callout(2.85, y - 0.95, 2)
        b += _dan(0.1, y - 1.62, -0.7, y - 1.62) + _callout(-0.85, y - 1.62, 3)
        b += _dan(1.9, y - 2.02, 2.7, y - 2.02) + _callout(2.85, y - 2.02, 4)
        cg = {1: 'Số hiệu nguyên tử', 2: 'Kí hiệu nguyên tố', 3: 'Tên nguyên tố',
              4: 'Nguyên tử khối trung bình'}
        if cau_hinh:
            b += _dan(0.15, 0.25, -0.7, 0.05) + _callout(-0.85, 0.0, 5)
            cg[5] = 'Cấu hình electron hoá trị'
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(o_nguyen_to, cg)
    return p


o_nguyen_to.CHU_GIAI = {1: 'Số hiệu nguyên tử', 2: 'Kí hiệu nguyên tố', 3: 'Tên nguyên tố',
                        4: 'Nguyên tử khối trung bình'}


# ═══════════════════════════════════════════════════════════════════
# 2. bang_tuan_hoan
# ═══════════════════════════════════════════════════════════════════
_MUI = {'xuong': 'south', 'len': 'north', 'phai': 'east', 'trai': 'west'}


def bang_tuan_hoan(kieu='day_du', to_mau=True, danh_dau=None, an_ki_hieu=False, chi_hien=None,
                   mui_ten=None, so_chu_ki=None, out='hoa10_BTH', tra_bytes=False):
    """Bảng tuần hoàn. kieu:
         'day_du'  — 18 cột × 7 chu kì + 2 hàng họ Ln/An (ô ghi Z + kí hiệu); tiêu đề nhóm IA…VIIIA, IIIB…IIB.
         'rut_gon' — 4 chu kì đầu (Z 1–36), 18 cột.
         'nhom_A'  — chỉ 8 cột nhóm A (IA…VIIIA); so_chu_ki mặc định = chu kì lớn nhất cần thể hiện (≥ 4).
         'nen_mau' — bảng dạng dài KHÔNG chữ, chỉ tô vùng (kim loại · chuyển tiếp · phi kim · khí hiếm)
                     + mui_ten=[('xuong'|'len'|'phai'|'trai', số_dòng_trống), …]: mũi tên rộng có dòng
                     chấm '…?…' để HS điền xu hướng (đáp án ở lời giải, KHÔNG in trên hình).
       to_mau: tô nền theo loại nguyên tố. danh_dau={Z: 'nhãn'}: ô đó viền đậm + ghi nhãn (chữ cái đề bài).
       an_ki_hieu=True: GIẤU mọi Z/kí hiệu (đề nhận diện vị trí) — chỉ còn nhãn danh_dau.
       chi_hien=[Z…]: chỉ ghi chữ ở các ô này (ô khác để trống — bài điền).
       PHANH: Z trong danh_dau/chi_hien phải tồn tại và nằm trong phần bảng được vẽ."""
    if kieu not in ('day_du', 'rut_gon', 'nhom_A', 'nen_mau'):
        raise ValueError(f"[PHANH bang_tuan_hoan] kieu {kieu!r} không hợp lệ.")
    danh_dau = danh_dau or {}
    for Zd in list(danh_dau) + list(chi_hien or []):
        if not 1 <= Zd <= 118:
            raise ValueError(f"[PHANH bang_tuan_hoan] Z = {Zd} ngoài 1–118.")
    if mui_ten and kieu != 'nen_mau':
        raise ValueError("[PHANH bang_tuan_hoan] mui_ten chỉ dùng với kieu='nen_mau'.")
    a = 0.72 if kieu in ('day_du', 'nen_mau') else 0.85
    o_ve = []          # (Z, x, y)
    if kieu in ('day_du', 'nen_mau', 'rut_gon'):
        zmax = 36 if kieu == 'rut_gon' else 118
        for Z in range(1, zmax + 1):
            ck, cot, f = _vi_tri(Z)
            if f:
                x = (cot - 1 + 1) * a
                y = -(7 + f + 0.5) * a
            else:
                x = (cot - 1) * a
                y = -(ck - 1) * a
            o_ve.append((Z, x, y))
    else:
        nck = so_chu_ki or max([4] + [_vi_tri(Z)[0] for Z in list(danh_dau) + list(chi_hien or [])])
        for Z in range(1, 119):
            ck, cot, f = _vi_tri(Z)
            if f or ck > nck or 3 <= cot <= 12:
                continue
            c = cot if cot <= 2 else cot - 10
            o_ve.append((Z, (c - 1) * a, -(ck - 1) * a))
    co = {Z for Z, _, _ in o_ve}
    for Zd in list(danh_dau) + list(chi_hien or []):
        if Zd not in co:
            raise ValueError(f"[PHANH bang_tuan_hoan] Z = {Zd} không nằm trong phần bảng kieu='{kieu}'.")
    b = ""
    fs = '\\tiny' if a < 0.7 else '\\scriptsize'
    for Z, x, y in o_ve:
        nen = _loai(Z) if (to_mau or kieu == 'nen_mau') else None
        if kieu == 'nen_mau' and Z == 1:
            nen = None
        if nen:
            b += f"\\fill[{nen}] ({x:.3f},{y:.3f}) rectangle ({x+a:.3f},{y+a:.3f});"
        dd = Z in danh_dau
        b += f"\\draw[{'line width=1.3pt' if dd else 'black!70,line width=0.4pt'}] ({x:.3f},{y:.3f}) rectangle ({x+a:.3f},{y+a:.3f});"
        if kieu == 'nen_mau':
            continue
        if dd:
            t = _tex_hoa(danh_dau[Z]) or danh_dau[Z]
            b += f"\\node[font=\\small\\bfseries] at ({x+a/2:.3f},{y+a/2:.3f}) {{{t}}};"
            continue
        if an_ki_hieu or (chi_hien is not None and Z not in chi_hien):
            continue
        b += f"\\node[font={fs},anchor=north west,inner sep=0.5pt] at ({x+0.02:.3f},{y+a-0.02:.3f}) {{{Z}}};"
        b += f"\\node[font={'\\scriptsize' if a < 0.7 else '\\small'}\\bfseries] at ({x+a/2:.3f},{y+a*0.4:.3f}) {{{_KH[Z-1]}}};"
    if kieu in ('day_du', 'nen_mau'):
        for ck, nhan_ho in ((6, '57-71'), (7, '89-103')):
            x, y = 2 * a, -(ck - 1) * a
            b += f"\\fill[ct] ({x:.3f},{y:.3f}) rectangle ({x+a:.3f},{y+a:.3f});"
            b += f"\\draw[black!70,line width=0.4pt] ({x:.3f},{y:.3f}) rectangle ({x+a:.3f},{y+a:.3f});"
            if kieu == 'day_du' and not an_ki_hieu:
                b += f"\\node[font=\\tiny] at ({x+a/2:.3f},{y+a/2:.3f}) {{{nhan_ho}}};"
    # tiêu đề nhóm + số chu kì
    if kieu != 'nen_mau':
        if kieu == 'nhom_A':
            for c in range(8):
                b += f"\\node[font=\\scriptsize\\bfseries] at ({c*a+a/2:.3f},{a+0.22:.3f}) {{{_LA_MA[c]}A}};"
            nck = max(-round(y / a) for _, _, y in o_ve) + 1
        else:
            ten = ['IA', 'IIA', 'IIIB', 'IVB', 'VB', 'VIB', 'VIIB', '', 'VIIIB', '', 'IB', 'IIB',
                   'IIIA', 'IVA', 'VA', 'VIA', 'VIIA', 'VIIIA']
            for c in range(18):
                if ten[c]:
                    b += f"\\node[font=\\tiny\\bfseries] at ({c*a+a/2:.3f},{a+0.16 + (0.17 if c % 2 else 0):.3f}) {{{ten[c]}}};"
            nck = 4 if kieu == 'rut_gon' else 7
        for ck in range(1, nck + 1):
            b += f"\\node[font=\\scriptsize\\bfseries] at (-0.25,{-(ck-1)*a+a/2:.3f}) {{{ck}}};"
    if mui_ten:
        W, Hh = 18 * a, 7 * a
        vt = {'xuong': [(0.5 * a, -0.2 * a)], 'len': [(7.5 * a, -0.2 * a)],
              'phai': [(12.8 * a, -1.5 * a)], 'trai': [(9 * a, -6.3 * a)]}
        dem = {}
        for huong, so_dong in mui_ten:
            if huong not in _MUI:
                raise ValueError(f"[PHANH bang_tuan_hoan] hướng mũi tên {huong!r} (xuong|len|phai|trai).")
            i = dem.get(huong, 0)
            dem[huong] = i + 1
            x0, y0 = vt[huong][0]
            if huong in ('xuong', 'len'):
                x0 += i * 1.3 * a
                xc, yc = x0 + 0.5 * a, y0 - 3.0 * a
                dai, rot = 5.6 * a, (-90 if huong == 'xuong' else 90)
            else:
                y0 -= i * 1.3 * a
                xc, yc = x0 + (2.5 * a if huong == 'phai' else 0), y0
                dai, rot = 4.4 * a, (0 if huong == 'phai' else 180)
            b += (f"\\node[single arrow,draw=tq!70!black,fill=tq!70,minimum height={dai:.2f}cm,"
                  f"minimum width={0.95*a + 0.25*so_dong:.2f}cm,single arrow head extend=0.12cm,rotate={rot},"
                  f"opacity=0.9] at ({xc:.3f},{yc:.3f}) {{}};")
            for k in range(so_dong):
                off = (k - (so_dong - 1) / 2) * 0.26
                if huong in ('xuong', 'len'):
                    b += f"\\node[font=\\tiny,rotate=-90] at ({xc+off:.3f},{yc:.3f}) {{\\dots ? \\dots}};"
                else:
                    b += f"\\node[font=\\tiny] at ({xc:.3f},{yc+off:.3f}) {{\\dots ? \\dots}};"
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    cg = {}
    if to_mau or kieu == 'nen_mau':
        cg = {'xanh lam': 'Kim loại', 'vàng': 'Kim loại chuyển tiếp',
              'đỏ': 'Phi kim', 'xanh lục': 'Khí hiếm'}
    _gan_chu_giai(bang_tuan_hoan, cg)
    return p


bang_tuan_hoan.CHU_GIAI = {'xanh lam': 'Kim loại', 'vàng': 'Kim loại chuyển tiếp',
                           'đỏ': 'Phi kim', 'xanh lục': 'Khí hiếm'}


# ═══════════════════════════════════════════════════════════════════
# 3. luoi_o_vi_tri
# ═══════════════════════════════════════════════════════════════════
def luoi_o_vi_tri(so_hang, so_cot, o, nhan_hang=None, nhan_cot=None, canh=0.8,
                  out='hoa10_luoi', tra_bytes=False):
    """Lưới so_hang × so_cot ô vuông (một mảnh bảng tuần hoàn), ô (h, c) — đếm từ 1, h từ trên
       xuống — ghi nhãn o={(h, c): 'X'}. nhan_hang / nhan_cot: list nhãn đầu hàng (vd ['2','3'])
       / đầu cột (vd ['VA','VIA','VIIA']). PHANH: (h, c) trong lưới; số nhãn khớp số hàng/cột."""
    for (h, c) in o:
        if not (1 <= h <= so_hang and 1 <= c <= so_cot):
            raise ValueError(f"[PHANH luoi_o_vi_tri] ô ({h},{c}) ngoài lưới {so_hang}×{so_cot}.")
    if nhan_hang and len(nhan_hang) != so_hang:
        raise ValueError("[PHANH luoi_o_vi_tri] số nhãn hàng ≠ số hàng.")
    if nhan_cot and len(nhan_cot) != so_cot:
        raise ValueError("[PHANH luoi_o_vi_tri] số nhãn cột ≠ số cột.")
    a = canh
    b = ""
    for h in range(so_hang):
        for c in range(so_cot):
            b += f"\\draw[line width=0.8pt] ({c*a:.2f},{-h*a:.2f}) rectangle ({(c+1)*a:.2f},{-(h-1)*a:.2f});"
    for (h, c), t in o.items():
        tt = _tex_hoa(t) or t
        b += f"\\node[font=\\bfseries] at ({(c-0.5)*a:.2f},{-(h-1.5)*a:.2f}) {{{tt}}};"
    for i, t in enumerate(nhan_hang or []):
        b += f"\\node[font=\\small\\bfseries] at (-0.3,{-(i-0.5)*a:.2f}) {{{t}}};"
    # [40i] nhãn cột dài (VIIA…) với ô hẹp → cỡ chữ nhỏ hơn, khỏi dính nhau
    co_cot = '\\small' if max((len(str(t)) for t in (nhan_cot or [''])), default=0) * 0.2 < a else '\\scriptsize'
    for i, t in enumerate(nhan_cot or []):
        b += f"\\node[font={co_cot}\\bfseries] at ({(i+0.5)*a:.2f},{a+0.25:.2f}) {{{t}}};"
    return _HC.render_tikz_doc(_doc(b), out, tra_bytes)


luoi_o_vi_tri.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 4. do_thi_tuan_hoan
# ═══════════════════════════════════════════════════════════════════
def do_thi_tuan_hoan(diem, nhan_truc_dung, truc_y=None, ngat_chu_ki=False, cham_theo_gia_tri=False,
                     mau_theo_loai=True, nhan_diem=True, nhan_truc_ngang='Z', rong=8.0, cao=4.5,
                     out='hoa10_dtTH', tra_bytes=False):
    """Đồ thị đại lượng tuần hoàn theo Z. diem: list (Z, ki_hieu, gia_tri) — số liệu do đề/SGK khai.
       Trục ngang theo Z (vạch tại từng Z có điểm); nhan_diem=True ghi kí hiệu cạnh mỗi điểm.
       ngat_chu_ki=True: nối NÉT LIỀN trong cùng chu kì, NÉT CHẤM khi sang chu kì sau (máy tự tính
       chu kì theo Z). cham_theo_gia_tri=True: chấm to/nhỏ theo giá trị (minh hoạ bán kính).
       mau_theo_loai: chấm xanh lam = kim loại, đỏ = phi kim, lục = khí hiếm.
       truc_y=(min, max, buoc) (tự chọn nếu bỏ trống). Nhãn trục tiếng Việt → số chú thích (.CHU_GIAI).
       PHANH: Z khớp kí hiệu; Z tăng ngặt."""
    if len(diem) < 2:
        raise ValueError("[PHANH do_thi_tuan_hoan] cần ≥ 2 điểm.")
    for Z, k, v in diem:
        _kiem_ki_hieu(Z, k, 'do_thi_tuan_hoan')
    Zs = [d[0] for d in diem]
    if any(Zs[i + 1] <= Zs[i] for i in range(len(Zs) - 1)):
        raise ValueError("[PHANH do_thi_tuan_hoan] Z phải tăng ngặt.")
    vs = [d[2] for d in diem]
    if truc_y is None:
        lo = 0
        hi = max(vs) * 1.12
        raw = (hi - lo) / 5
        mu = 10 ** math.floor(math.log10(raw))
        buoc = next(f * mu for f in (1, 2, 2.5, 5, 10) if f * mu >= raw)
        truc_y = (lo, math.ceil(hi / buoc) * buoc, buoc)
    y0, y1, by = truc_y
    zlo, zhi = min(Zs) - 0.7, max(Zs) + 0.7
    X = lambda z: (z - zlo) / (zhi - zlo) * rong
    Y = lambda v: (v - y0) / (y1 - y0) * cao
    N = _Nhan()
    b = f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] (0,0) -- ({rong+0.4:.2f},0);"
    b += f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] (0,0) -- (0,{cao+0.4:.2f});"
    v = y0 + by
    while v <= y1 + 1e-9:
        b += f"\\draw (0,{Y(v):.3f}) -- (-0.08,{Y(v):.3f}) node[left,font=\\footnotesize] {{${_so_vn(round(v, 6))}$}};"
        b += f"\\draw[black!10] (0,{Y(v):.3f}) -- ({rong:.2f},{Y(v):.3f});"
        v += by
    for Z in Zs:
        b += f"\\draw ({X(Z):.3f},0) -- ({X(Z):.3f},-0.08) node[below,font=\\tiny] {{{Z}}};"
    b += N.node(nhan_truc_dung, 0, cao + 0.75, 'font=\\small,anchor=south west')
    b += N.node(nhan_truc_ngang, rong + 0.55, -0.35, 'font=\\small,anchor=north east')
    for i in range(len(diem) - 1):
        (za, _, va), (zb, _, vb) = diem[i], diem[i + 1]
        cung = _vi_tri(za)[0] == _vi_tri(zb)[0]
        st = 'line width=1.1pt' if (cung or not ngat_chu_ki) else 'line width=1pt,densely dotted'
        b += f"\\draw[pkD!80!black,{st}] ({X(za):.3f},{Y(va):.3f}) -- ({X(zb):.3f},{Y(vb):.3f});"
    vmax = max(vs)
    for Z, k, v in diem:
        mau = {'kl': 'klD', 'ct': 'klD', 'pk': 'pkD', 'kh': 'green!50!black'}[_loai(Z)] if mau_theo_loai else 'black'
        r = (1.8 + 4.5 * v / vmax) if cham_theo_gia_tri else 2.4
        b += f"\\fill[{mau}] ({X(Z):.3f},{Y(v):.3f}) circle ({r:.2f}pt);"
        if nhan_diem:
            b += f"\\node[font=\\scriptsize,above={r:.1f}pt] at ({X(Z):.3f},{Y(v):.3f}) {{{k}}};"
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(do_thi_tuan_hoan, N.cg)
    return p


do_thi_tuan_hoan.CHU_GIAI = {}


# ═══════════════════════════════════════════════════════════════════
# 5. ban_kinh_nguyen_tu
# ═══════════════════════════════════════════════════════════════════
def ban_kinh_nguyen_tu(du_lieu, mui_ten=True, canh=1.25, out='hoa10_banKinh', tra_bytes=False):
    """Lưới chu kì × nhóm A; mỗi ô một hình tròn bán kính TỈ LỆ giá trị pm, trong ghi _Z X,
       dưới ghi số pm. du_lieu={(chu_ki, nhom_A 1..8): (Z, ki_hieu, pm)}. Tô: kim loại xanh lam,
       phi kim đỏ. mui_ten=True: mũi tên dọc ① (chiều tăng bán kính trong nhóm) và ngang ②
       (chiều giảm trong chu kì) — xem .CHU_GIAI. PHANH: Z khớp kí hiệu VÀ đúng ô (chu kì, nhóm)."""
    if not du_lieu:
        raise ValueError("[PHANH ban_kinh_nguyen_tu] du_lieu rỗng.")
    for (ck, nh), (Z, k, pm) in du_lieu.items():
        _kiem_ki_hieu(Z, k, 'ban_kinh_nguyen_tu')
        c2, cot, f = _vi_tri(Z)
        nA = cot if cot <= 2 else (cot - 10 if cot >= 13 else None)
        if c2 != ck or nA != nh:
            raise ValueError(f"[PHANH ban_kinh_nguyen_tu] {k} (Z={Z}) ở chu kì {c2}, nhóm {nA}A — không phải ({ck},{nh}).")
        if pm <= 0:
            raise ValueError("[PHANH ban_kinh_nguyen_tu] bán kính phải > 0.")
    cks = sorted({k[0] for k in du_lieu})
    nhs = sorted({k[1] for k in du_lieu})
    pmax = max(v[2] for v in du_lieu.values())
    a = canh
    b = ""
    # [40i] nhãn _Z X đặt PHÍA TRÊN mọi hình tròn (trước: in trong tròn → tràn viền ở tròn nhỏ B, C, N, O, F…);
    #       giãn hàng 1,2a → 1,45a cho đủ chỗ nhãn trên + số pm dưới.
    g = 1.45 * a
    rmax = 0.38 * a
    for (ck, nh), (Z, k, pm) in du_lieu.items():
        x = (nhs.index(nh) + 0.5) * a
        y = -(cks.index(ck)) * g
        r = max(0.16 * a, 0.38 * a * pm / pmax)
        mau = 'pk' if _loai(Z) == 'pk' else 'kl'
        b += f"\\shade[ball color={mau}] ({x:.3f},{y:.3f}) circle ({r:.3f});"
        b += f"\\node[font=\\scriptsize,anchor=south,inner sep=1pt] at ({x:.3f},{y+r+0.02:.3f}) {{$_{{{Z}}}\\mathrm{{{k}}}$}};"
        b += f"\\node[font=\\scriptsize] at ({x:.3f},{y-rmax-0.2:.3f}) {{{pm}}};"
    for i, nh in enumerate(nhs):
        b += f"\\node[font=\\small\\bfseries] at ({(i+0.5)*a:.3f},{rmax+0.62:.3f}) {{{_LA_MA[nh-1]}A}};"
    for j, ck in enumerate(cks):
        b += f"\\node[font=\\small\\bfseries] at (-0.25,{-j*g:.3f}) {{{ck}}};"
    cg = {}
    if mui_ten:
        h = (len(cks) - 1) * g
        b += f"\\draw[-{{Stealth[length=7pt]}},line width=2pt,black!60] (-0.75,0.2) -- (-0.75,{-h-0.2:.3f});"
        b += _callout(-1.15, -h / 2, 1)
        w = len(nhs) * a
        b += f"\\draw[-{{Stealth[length=7pt]}},line width=2pt,black!60] (0.1,{-h-0.85*a:.3f}) -- ({w-0.1:.3f},{-h-0.85*a:.3f});"
        b += _callout(w / 2, -h - 1.15 * a, 2)
        cg = {1: 'Chiều tăng của bán kính nguyên tử', 2: 'Chiều giảm của bán kính nguyên tử'}
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(ban_kinh_nguyen_tu, cg)
    return p


ban_kinh_nguyen_tu.CHU_GIAI = {1: 'Chiều tăng của bán kính nguyên tử', 2: 'Chiều giảm của bán kính nguyên tử'}


# ═══════════════════════════════════════════════════════════════════
# 6. ong_nghiem_truoc_sau
# ═══════════════════════════════════════════════════════════════════
_MAU_DD = {'khong_mau': 'cyan!5', 'vang': 'yellow!60', 'vang_nhat': 'yellow!30', 'vang_nau': 'brown!55!orange',
           'nau': 'brown!70', 'nau_do': 'red!55!brown', 'do_cam': 'orange!80!red', 'da_cam': 'orange!75',
           'xanh_tim': 'blue!55!violet', 'tim': 'violet!60', 'xanh_lam': 'blue!45', 'xanh_luc': 'green!45',
           'luc_nhat': 'green!20!yellow!30', 'hong': 'magenta!35', 'do': 'red!60', 'trang_duc': 'black!8'}


def _ong(cx, mau, ket_tua=None):
    b = f"\\fill[{mau}] ({cx-0.32:.2f},1.6) -- ({cx-0.32:.2f},0.32) arc (180:360:0.32) -- ({cx+0.32:.2f},1.6) -- cycle;"
    # [40i] vạch mặt thoáng: dung dịch KHÔNG MÀU vẫn thấy mực chất lỏng (trước: ống trông rỗng)
    b += f"\\draw[black!45,line width=0.6pt] ({cx-0.32:.2f},1.6) -- ({cx+0.32:.2f},1.6);"
    if ket_tua:
        b += f"\\fill[{ket_tua}] ({cx-0.32:.2f},0.32) arc (180:360:0.32) -- cycle;"
    b += f"\\draw[thuytinh,line width=1.1pt] ({cx-0.32:.2f},3.0) -- ({cx-0.32:.2f},0.32) arc (180:360:0.32) -- ({cx+0.32:.2f},3.0);"
    b += f"\\draw[thuytinh,line width=1.1pt] ({cx-0.42:.2f},3.05) -- ({cx-0.32:.2f},3.0) ({cx+0.42:.2f},3.05) -- ({cx+0.32:.2f},3.0);"
    return b


def ong_nghiem_truoc_sau(mau_truoc, mau_sau, nhan_them=None, nhan_dd=None, ket_tua_sau=None,
                         out='hoa10_ongTS', tra_bytes=False):
    """Hai ống nghiệm: TRÁI trước phản ứng (màu mau_truoc, mũi tên nhỏ nhỏ thêm thuốc thử
       nhan_them), mũi tên lớn →, PHẢI sau phản ứng (màu mau_sau; ket_tua_sau: màu kết tủa lắng đáy).
       Màu khai bằng tên: khong_mau · vang · vang_nhat · vang_nau · nau · nau_do · do_cam · da_cam ·
       xanh_tim · tim · xanh_lam · xanh_luc · luc_nhat · hong · do · trang_duc.
       nhan_dd: nhãn dung dịch ban đầu. Nhãn tiếng Việt → số chú thích (.CHU_GIAI).
       PHANH: tên màu hợp lệ; trước ≠ sau (trừ khi có kết tủa) — hình 'đổi màu' phải có thay đổi."""
    for m in (mau_truoc, mau_sau) + ((ket_tua_sau,) if ket_tua_sau else ()):
        if m not in _MAU_DD:
            raise ValueError(f"[PHANH ong_nghiem_truoc_sau] màu {m!r} lạ — dùng: {', '.join(_MAU_DD)}.")
    if mau_truoc == mau_sau and not ket_tua_sau:
        raise ValueError("[PHANH ong_nghiem_truoc_sau] trước và sau giống hệt — hình không có hiện tượng.")
    N = _Nhan()
    b = _ong(0, _MAU_DD[mau_truoc])
    b += _ong(3.2, _MAU_DD[mau_sau], _MAU_DD[ket_tua_sau] if ket_tua_sau else None)
    b += "\\draw[-{Stealth[length=8pt]},line width=1.6pt] (0.9,1.5) -- (2.3,1.5);"
    if nhan_them:
        b += "\\draw[-{Stealth[length=5pt]},line width=1pt] (0,4.0) -- (0,3.25);"
        b += N.node(nhan_them, 0, 4.3, 'font=\\small')
    if nhan_dd:
        b += _dan(-0.25, 1.0, -0.95, 1.0)
        t = _tex_hoa(nhan_dd)
        b += (f"\\node[anchor=east,font=\\small] at (-1.0,1.0) {{{t}}};" if t else _callout(-1.1, 1.0, N.so(nhan_dd)))
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(ong_nghiem_truoc_sau, N.cg)
    return p


ong_nghiem_truoc_sau.CHU_GIAI = {}
