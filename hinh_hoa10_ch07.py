#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa10_ch07.py — ENTRY chương: Hóa học 10 (KNTT) Chương 7 "Nguyên tố nhóm VIIA (Halogen)"
#   Hàm KHAI NGHĨA (generator độc lập, Đ5.9):
#     • so_do_dieu_che_khi : sơ đồ điều chế – làm sạch – thu khí ghép từ khối chuẩn
#                            (bình cầu + phễu, bình rửa khí, bình thu ngửa/úp/đẩy nước)
#                            + khối 'dai_phun' (TN tính tan của khí — đài phun)
#   Chữ trong hình CHỈ ASCII/công thức; nhãn tiếng Việt → số chú thích ①② + .CHU_GIAI
#   (cập nhật theo LẦN GỌI GẦN NHẤT). Dùng lại được cho Hóa 11–12 (NH3, SO2, C2H2…).
#   Xen phủ s–p (B22) → GỌI LẠI hinh_hoa10_ch03.xen_phu_orbital (không viết trùng).
#   [40e ĐỀ XUẤT · nối 40d] Ông Bụt (Hóa THPT) 2026-12-01.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / hinh_core.py / module khác.
# ═══════════════════════════════════════════════════════════════════
import re
import hinh_core as _HC
from hinh_hoa10_ch01 import _callout, _dan

LOP_MODULE = [10, 11, 12]
CUA_RENDER = {'so_do_dieu_che_khi'}

_PRE = (r'\documentclass[border=5pt]{standalone}'
        r'\usepackage{tikz}\usepackage{amsmath}'
        r'\usetikzlibrary{arrows.meta,decorations.pathmorphing,patterns}'
        r'\definecolor{thuytinh}{RGB}{70,90,110}'
        r'\definecolor{nuoc}{RGB}{200,225,245}'
        r'\definecolor{dd}{RGB}{225,235,200}'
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


_M_KHI = {'H2': 2, 'He': 4, 'CH4': 16, 'NH3': 17, 'C2H2': 26, 'N2': 28, 'CO': 28, 'C2H4': 28,
          'NO': 30, 'O2': 32, 'H2S': 34, 'HCl': 36.5, 'CO2': 44, 'N2O': 44, 'NO2': 46,
          'SO2': 64, 'Cl2': 71, 'HBr': 81, 'HF': 20, 'HI': 128}
_TAN_NHIEU = {'HCl', 'NH3', 'SO2', 'NO2', 'HF', 'HBr', 'HI'}
_KHI_ACID = {'Cl2', 'HCl', 'CO2', 'SO2', 'H2S', 'NO2', 'HBr', 'HI', 'HF'}
_Y = 3.25            # cao độ đường ống nối giữa các khối
_DUONG = "line width=1.1pt,thuytinh"


def _lab(N, s, obj, pos, anchor='west'):
    """Nhãn có đường dẫn: ASCII/công thức → chữ; tiếng Việt → số chú thích."""
    t = _tex_hoa(s)
    b = _dan(obj[0], obj[1], pos[0], pos[1])
    if t is not None:
        return b + f"\\node[anchor={anchor},font=\\small] at ({pos[0]:.2f},{pos[1]:.2f}) {{{t}}};"
    return b + _callout(pos[0], pos[1], N.so(s))


def _non(cx, day=0.0, rong=1.5, cao_than=1.9, co=0.42, cao_co=0.5, muc=None, mau='dd'):
    """Bình tam giác (nón) đáy y=day; trả tikz. muc = cao độ mặt chất lỏng (None: rỗng)."""
    x0, x1 = cx - rong / 2, cx + rong / 2
    yt = day + cao_than
    path = (f"({x0:.2f},{day:.2f}) -- ({cx-co/2:.2f},{yt:.2f}) -- ({cx-co/2:.2f},{yt+cao_co:.2f}) "
            f"({cx+co/2:.2f},{yt+cao_co:.2f}) -- ({cx+co/2:.2f},{yt:.2f}) -- ({x1:.2f},{day:.2f}) -- cycle")
    b = ""
    if muc is not None:
        k = (muc - day) / cao_than
        xl = x0 + k * (cx - co / 2 - x0)
        xr = x1 - k * (x1 - cx - co / 2)
        b += f"\\fill[{mau}] ({x0:.2f},{day:.2f}) -- ({xl:.2f},{muc:.2f}) -- ({xr:.2f},{muc:.2f}) -- ({x1:.2f},{day:.2f}) -- cycle;"
    b += (f"\\draw[{_DUONG}] ({cx-co/2:.2f},{yt+cao_co:.2f}) -- ({cx-co/2:.2f},{yt:.2f}) -- ({x0:.2f},{day:.2f}) "
          f"-- ({x1:.2f},{day:.2f}) -- ({cx+co/2:.2f},{yt:.2f}) -- ({cx+co/2:.2f},{yt+cao_co:.2f});")
    return b


def _khoi_binh_cau_phieu(N, x, o):
    cx, cy, r = x + 1.0, 2.1, 0.72
    b = ""
    if o.get('dun', False):
        b += f"\\fill[black!15] ({cx-0.45:.2f},0) -- ({cx-0.3:.2f},0.6) -- ({cx+0.3:.2f},0.6) -- ({cx+0.45:.2f},0) -- cycle;"
        b += f"\\draw[thick] ({cx-0.45:.2f},0) -- ({cx-0.3:.2f},0.6) -- ({cx+0.3:.2f},0.6) -- ({cx+0.45:.2f},0) -- cycle;"
        b += f"\\draw[thick] ({cx:.2f},0.6) -- ({cx:.2f},0.75);"
        b += (f"\\fill[orange!80] ({cx:.2f},0.72) .. controls ({cx-0.17:.2f},0.9) and ({cx-0.08:.2f},1.1) .. "
              f"({cx:.2f},1.25) .. controls ({cx+0.08:.2f},1.1) and ({cx+0.17:.2f},0.9) .. ({cx:.2f},0.72);")
    b += f"\\draw[black!60,line width=1pt] ({cx-0.8:.2f},1.36) -- ({cx+0.8:.2f},1.36);"
    b += f"\\begin{{scope}}\\clip ({cx:.2f},{cy:.2f}) circle ({r});\\fill[dd] ({cx-1:.2f},{cy-1:.2f}) rectangle ({cx+1:.2f},{cy-0.25:.2f});\\end{{scope}}"
    b += (f"\\draw[{_DUONG}] ({cx-0.16:.2f},3.55) -- ({cx-0.16:.2f},{cy+0.70:.2f}) arc (103:437:{r}) "
          f"-- ({cx+0.16:.2f},3.55);")
    b += f"\\draw[{_DUONG}] ({cx+0.16:.2f},{_Y:.2f}) -- ({x+2.0:.2f},{_Y:.2f});"
    b += f"\\fill[black!55] ({cx-0.2:.2f},3.45) rectangle ({cx+0.2:.2f},3.65);"
    if o.get('_khong_phieu'):     # 40r: khối 'binh_cau' — bình cầu có nhánh, nút kín, KHÔNG phễu
        if o.get('binh'):
            t = _tex_hoa(o['binh'])
            b += (f"\\node[font=\\small] at ({cx:.2f},{cy-0.45:.2f}) {{{t}}};" if t is not None
                  else _lab(N, o['binh'], (cx - 0.3, cy - 0.45), (cx - 1.05, cy - 0.9), 'east'))
        if o.get('da_bot'):
            for dx in (-0.25, 0.0, 0.25):
                b += f"\\fill[black!45] ({cx+dx:.2f},{cy-0.6:.2f}) circle (0.06);"
        return b, (x + 2.0, _Y), x + 2.0
    b += f"\\draw[{_DUONG}] ({cx-0.04:.2f},2.6) -- ({cx-0.04:.2f},4.15) ({cx+0.04:.2f},2.6) -- ({cx+0.04:.2f},4.15);"
    b += f"\\fill[black!70] ({cx-0.13:.2f},3.95) rectangle ({cx+0.13:.2f},4.05);"
    b += f"\\fill[dd] ({cx-0.04:.2f},4.15) -- ({cx-0.32:.2f},4.6) -- ({cx+0.32:.2f},4.6) -- ({cx+0.04:.2f},4.15) -- cycle;"
    b += (f"\\draw[{_DUONG}] ({cx-0.04:.2f},4.15) -- ({cx-0.42:.2f},4.75) -- ({cx-0.42:.2f},4.95) "
          f"({cx+0.42:.2f},4.95) -- ({cx+0.42:.2f},4.75) -- ({cx+0.04:.2f},4.15);")
    if o.get('phieu'):
        b += _lab(N, o['phieu'], (cx + 0.3, 4.6), (cx + 0.85, 5.05))
    if o.get('binh'):
        t = _tex_hoa(o['binh'])
        if t is not None:
            b += f"\\node[font=\\small] at ({cx:.2f},{cy-0.45:.2f}) {{{t}}};"
        else:
            b += _lab(N, o['binh'], (cx - 0.3, cy - 0.45), (cx - 1.05, cy - 0.9), 'east')
    return b, (x + 2.0, _Y), x + 2.0


def _khoi_binh_rua_khi(N, x, o):
    cx = x + 1.15
    b = _non(cx, muc=0.95)
    b += f"\\draw[{_DUONG}] ({cx-0.09:.2f},{_Y:.2f}) -- ({cx-0.09:.2f},0.22);"      # ống vào NGẬP
    b += f"\\draw[{_DUONG}] ({cx+0.09:.2f},2.15) -- ({cx+0.09:.2f},{_Y:.2f});"      # ống ra KHÔNG ngập
    for k in range(3):
        b += f"\\draw[thuytinh!70] ({cx-0.2-0.04*k:.2f},{0.32+0.2*k:.2f}) circle (0.05);"
    if o.get('dd'):
        t = _tex_hoa(o['dd'])
        if t is not None:
            b += f"\\node[font=\\footnotesize] at ({cx+0.35:.2f},0.45) {{{t}}};"
        else:
            b += _lab(N, o['dd'], (cx + 0.4, 0.45), (cx + 1.05, 0.45))
    if o.get('nhan'):
        b += _lab(N, o['nhan'], (cx, -0.05), (cx, -0.55), 'north')
    return b, (cx - 0.09, _Y), (cx + 0.09, _Y), x + 2.3


_HUT_AM_KIEM = ('CaO', 'NaOH', 'KOH', 'vôi', 'Ca(OH)')
_HUT_AM_ACID = ('CaCl2', 'P2O5', 'H2SO4')


def _khoi_ong_lam_kho(N, x, o):
    """40t: ống chữ U chứa chất làm khô RẮN dạng hạt (CaCl2 khan, CaO, P2O5…), hai đầu nút bông."""
    xl, xr, r = x + 0.55, x + 1.45, 0.17          # tâm hai nhánh, bán kính lòng ống
    yt, yb = _Y - 0.35, 1.15                       # miệng ống, tâm cung đáy
    R = (xr - xl) / 2
    cx = (xl + xr) / 2
    # thành ống: vỏ ngoài + vỏ trong
    b = (f"\\draw[{_DUONG}] ({xl-r:.2f},{yt:.2f}) -- ({xl-r:.2f},{yb:.2f}) arc (180:360:{R+r:.2f}) -- ({xr+r:.2f},{yt:.2f});"
         f"\\draw[{_DUONG}] ({xl+r:.2f},{yt:.2f}) -- ({xl+r:.2f},{yb:.2f}) arc (180:360:{R-r:.2f}) -- ({xr-r:.2f},{yt:.2f});")
    # hạt chất làm khô
    import math
    pts = []
    for k in range(9):
        yy = yt - 0.42 - 0.2 * k
        if yy < yb:
            break
        pts += [(xl - 0.07 + 0.14 * (k % 2), yy), (xr + 0.07 - 0.14 * (k % 2), yy)]
    for a in range(200, 345, 22):
        rr = R + (0.06 if a % 44 else -0.06)
        pts.append((cx + rr * math.cos(math.radians(a)), yb + rr * math.sin(math.radians(a))))
    for (px, py) in pts:
        b += f"\\filldraw[fill=black!8,draw=black!45,line width=0.3pt] ({px:.2f},{py:.2f}) circle (0.065);"
    # nút bông hai đầu
    for xm in (xl, xr):
        b += f"\\fill[black!10] ({xm-r+0.03:.2f},{yt-0.3:.2f}) rectangle ({xm+r-0.03:.2f},{yt-0.08:.2f});"
        b += f"\\draw[{_DUONG}] ({xm:.2f},{yt-0.08:.2f}) -- ({xm:.2f},{_Y:.2f});"
    if o.get('chat'):
        cong_thuc, _, them = str(o['chat']).partition(' ')
        t = _tex_hoa(cong_thuc)
        if t is not None:
            b += f"\\node[font=\\footnotesize] at ({cx:.2f},{yb-R-0.42:.2f}) {{{t}{(' ' + them) if them else ''}}};"
        else:
            b += _lab(N, o['chat'], (xr + r, 1.6), (xr + 0.75, 1.6))
    if o.get('nhan'):
        b += _lab(N, o['nhan'], (cx, yb - R - 0.62), (cx, yb - R - 1.05), 'north')
    return b, (xl, _Y), (xr, _Y), x + 2.1


_MAU_THU = {'khong_mau': 'cyan!6', 'vang_nau': 'brown!55!orange', 'vang': 'yellow!60', 'tim': 'violet!60',
            'hong': 'magenta!30', 'xanh_lam': 'blue!45', 'trang_duc': 'gray!18'}


def _khoi_ong_thu(N, x, o):
    """40r: ống nghiệm thử tính chất khí — ống dẫn cắm NGẬP dung dịch thử (nước bromine, KMnO4…)."""
    cx = x + 0.9
    mau = _MAU_THU.get(o.get('mau', 'khong_mau'))
    if mau is None:
        raise ValueError(f"[PHANH so_do_dieu_che_khi] ong_thu.mau phải {list(_MAU_THU)}.")
    r, day, mieng = 0.24, 0.3, 2.45
    b = f"\\fill[{mau}] ({cx-r:.2f},{day+r:.2f}) arc (180:360:{r}) -- ({cx+r:.2f},1.15) -- ({cx-r:.2f},1.15) -- cycle;"
    b += f"\\draw[{_DUONG}] ({cx-r:.2f},{mieng:.2f}) -- ({cx-r:.2f},{day+r:.2f}) arc (180:360:{r}) -- ({cx+r:.2f},{mieng:.2f});"
    b += f"\\draw[{_DUONG}] ({cx:.2f},{_Y:.2f}) -- ({cx:.2f},0.6);"
    for k in range(3):
        b += f"\\draw[thuytinh!70] ({cx+0.08:.2f},{0.72+0.13*k:.2f}) circle (0.04);"
    b += f"\\draw[black!60,line width=1pt] ({cx-0.45:.2f},{day-0.05:.2f}) -- ({cx+0.45:.2f},{day-0.05:.2f});"
    if o.get('dd'):
        t = _tex_hoa(o['dd'])
        b += (f"\\node[font=\\footnotesize,anchor=west] at ({cx+0.35:.2f},0.8) {{{t}}};" if t is not None
              else _lab(N, o['dd'], (cx + 0.26, 0.8), (cx + 0.85, 0.8)))
    return b, (cx, _Y), x + 1.8


def _khoi_binh_thu(N, x, o, khi):
    kieu = o.get('kieu', 'ngua')
    cx = x + 1.15
    b = ""
    if kieu == 'ngua':
        b += _non(cx, muc=None)
        b += f"\\draw[{_DUONG}] ({cx:.2f},{_Y:.2f}) -- ({cx:.2f},0.25);"
        vao = (cx, _Y)
        if o.get('nut'):
            b += (f"\\fill[black!12] ({cx-0.3:.2f},2.35) .. controls ({cx-0.4:.2f},2.6) .. ({cx-0.15:.2f},2.62) "
                  f".. controls ({cx:.2f},2.75) .. ({cx+0.17:.2f},2.62) .. controls ({cx+0.42:.2f},2.6) .. ({cx+0.3:.2f},2.35) -- cycle;")
            b += _lab(N, o['nut'], (cx + 0.3, 2.5), (cx + 0.95, 2.75))
        if o.get('nhan'):
            t = _tex_hoa(o['nhan'])
            b += (f"\\node[font=\\small] at ({cx+0.25:.2f},0.7) {{{t}}};" if t is not None
                  else _lab(N, o['nhan'], (cx + 0.3, 0.7), (cx + 1.1, 0.7)))
    elif kieu == 'up':
        # bình tam giác úp ngược (miệng dưới), ống dẫn luồn từ dưới lên sát đáy bình
        b += (f"\\draw[{_DUONG}] ({cx-0.21:.2f},0.6) -- ({cx-0.21:.2f},1.1) -- ({cx-0.75:.2f},3.0) -- "
              f"({cx+0.75:.2f},3.0) -- ({cx+0.21:.2f},1.1) -- ({cx+0.21:.2f},0.6);")
        b += f"\\draw[{_DUONG}] ({x+0.15:.2f},{_Y:.2f}) -- ({x+0.15:.2f},0.3) -- ({cx:.2f},0.3) -- ({cx:.2f},2.75);"
        vao = (x + 0.15, _Y)
        if o.get('nhan'):
            t = _tex_hoa(o['nhan'])
            b += (f"\\node[font=\\small] at ({cx+0.3:.2f},2.4) {{{t}}};" if t is not None
                  else _lab(N, o['nhan'], (cx + 0.35, 2.4), (cx + 1.1, 2.4)))
    elif kieu == 'day_nuoc':
        b += f"\\fill[nuoc] ({x+0.2:.2f},0) rectangle ({x+2.1:.2f},0.85);"
        b += f"\\draw[{_DUONG}] ({x+0.2:.2f},1.15) -- ({x+0.2:.2f},0) -- ({x+2.1:.2f},0) -- ({x+2.1:.2f},1.15);"
        b += f"\\fill[nuoc] ({cx-0.2:.2f},0.35) rectangle ({cx+0.2:.2f},1.6);"
        b += (f"\\draw[{_DUONG}] ({cx-0.2:.2f},0.35) -- ({cx-0.2:.2f},2.6) arc (180:0:0.2) -- ({cx+0.2:.2f},0.35);")
        b += f"\\draw[{_DUONG}] ({x+0.45:.2f},{_Y:.2f}) -- ({x+0.45:.2f},0.2) -- ({cx:.2f},0.2) -- ({cx:.2f},0.5);"
        for k in range(3):
            b += f"\\draw[thuytinh!70] ({cx:.2f},{0.7+0.25*k:.2f}) circle (0.05);"
        vao = (x + 0.45, _Y)
        if o.get('nhan'):
            t = _tex_hoa(o['nhan'])
            b += (f"\\node[font=\\small] at ({cx+0.55:.2f},2.2) {{{t}}};" if t is not None
                  else _lab(N, o['nhan'], (cx + 0.2, 2.2), (cx + 0.9, 2.2)))
    else:
        raise ValueError(f"[PHANH so_do_dieu_che_khi] binh_thu kieu phải 'ngua'|'up'|'day_nuoc', khai {kieu!r}.")
    if khi is not None:
        M = _M_KHI[khi]
        if kieu == 'ngua' and not M > 29:
            raise ValueError(f"[PHANH so_do_dieu_che_khi] {khi} (M = {M}) NHẸ hơn không khí (29) — không thu bằng bình NGỬA; dùng 'up'.")
        if kieu == 'up' and not M < 29:
            raise ValueError(f"[PHANH so_do_dieu_che_khi] {khi} (M = {M}) NẶNG hơn không khí (29) — không thu bằng bình ÚP; dùng 'ngua'.")
        if kieu == 'day_nuoc' and khi in _TAN_NHIEU:
            raise ValueError(f"[PHANH so_do_dieu_che_khi] {khi} tan nhiều trong nước — không thu bằng cách đẩy nước.")
    return b, vao, x + 2.4


def _khoi_dai_phun(N, x, o):
    cx = x + 1.3
    b = f"\\draw[line width=1.6pt,black!55] ({x+0.1:.2f},0) -- ({x+0.1:.2f},4.9) -- ({cx-0.25:.2f},4.9);"
    b += f"\\draw[line width=1.2pt,black!55] ({x+0.1:.2f},3.0) -- ({cx-0.2:.2f},3.0);"
    b += (f"\\draw[{_DUONG}] ({cx-0.16:.2f},2.75) -- ({cx-0.16:.2f},3.35) arc (257:-77:0.75) "
          f"-- ({cx+0.16:.2f},2.75);")
    b += f"\\fill[black!55] ({cx-0.2:.2f},2.65) rectangle ({cx+0.2:.2f},2.85);"
    b += f"\\fill[nuoc] ({cx-0.8:.2f},0) rectangle ({cx+0.8:.2f},0.85);"
    b += f"\\draw[{_DUONG}] ({cx-0.8:.2f},1.25) -- ({cx-0.8:.2f},0) -- ({cx+0.8:.2f},0) -- ({cx+0.8:.2f},1.25);"
    b += f"\\draw[{_DUONG}] ({cx-0.04:.2f},0.12) -- ({cx-0.04:.2f},4.05) ({cx+0.04:.2f},0.12) -- ({cx+0.04:.2f},4.05);"
    for ang in (60, 90, 120):
        import math
        dx, dy = 0.45 * math.cos(math.radians(ang)), 0.45 * math.sin(math.radians(ang))
        b += f"\\draw[nuoc!60!blue,line width=1.3pt] ({cx:.2f},4.08) -- ({cx+dx:.2f},{4.08+dy:.2f});"
    if o.get('khi'):
        t = _tex_hoa(o['khi'])
        b += (f"\\node[font=\\small] at ({cx+0.38:.2f},3.75) {{{t}}};" if t is not None
              else _lab(N, o['khi'], (cx + 0.4, 3.7), (cx + 1.2, 3.7)))
    if o.get('nuoc'):
        b += _lab(N, o['nuoc'], (cx + 0.5, 0.45), (cx + 1.25, 0.45))
    return b, x + 2.8


def so_do_dieu_che_khi(buoc, khi=None, out='hoa10_dieuChe', tra_bytes=False):
    """Sơ đồ thí nghiệm khí ghép từ KHỐI CHUẨN, xếp trái → phải, máy tự nối ống dẫn.
       buoc: list (loai, tuy_chon). Loại khối:
         • 'binh_cau_phieu' {'phieu': chất trong phễu, 'binh': chất trong bình cầu, 'dun': True|False}
           — phễu nhỏ giọt + bình cầu có nhánh; dun=True vẽ đèn cồn. Phải là khối ĐẦU.
         • 'binh_rua_khi' {'dd': dung dịch trong bình, 'nhan': tên bình} — ống vào NGẬP dung dịch,
           ống ra KHÔNG ngập (máy vẽ đúng chiều). Dùng làm bình làm khô / rửa khí.
         • 40t 'ong_lam_kho' {'chat': chất làm khô RẮN ('CaCl2 khan', 'CaO', 'P2O5'…), 'nhan': tên}
           — ống chữ U chứa hạt chất làm khô, nút bông hai đầu (SBT 7.16). Đặt giữa bình phản ứng và bình thu.
         • 'binh_thu' {'kieu': 'ngua'|'up'|'day_nuoc', 'nhan': khí thu, 'nut': chất tẩm ở miệng bình}
           — phải là khối CUỐI.
         • 40r 'binh_cau' {'binh': chất, 'dun': True|False, 'da_bot': True} — bình cầu có nhánh, nút kín,
           KHÔNG phễu (điều chế C2H4 từ ethanol + H2SO4 đặc). Khối ĐẦU.
         • 40r 'ong_thu' {'dd': dung dịch thử, 'mau': khong_mau|vang_nau|vang|tim|hong|xanh_lam|trang_duc}
           — ống nghiệm thử tính chất khí, ống dẫn NGẬP dung dịch. Khối CUỐI (thay binh_thu).
         • 'dai_phun' {'khi': khí trong bình, 'nuoc': nhãn cốc nước} — TN tính tan (đài phun), đứng MỘT MÌNH.
       khi: công thức khí cần thu ('Cl2','HCl','NH3','O2','H2','CO2','SO2'…) để PHANH kiểm nghĩa:
         ngửa ⇔ M > 29; úp ⇔ M < 29; không đẩy nước với khí tan nhiều (HCl, NH3, SO2…);
         không dùng dung dịch kiềm (NaOH/KOH) ở bình rửa khi khí là khí acid (Cl2, HCl, CO2, SO2…);
         ong_lam_kho: khí acid không dùng CaO/NaOH/KOH/vôi; NH3 không dùng CaCl2/P2O5/H2SO4.
       Nhãn tiếng Việt máy đổi thành số chú thích (đọc .CHU_GIAI sau khi gọi)."""
    if not buoc:
        raise ValueError("[PHANH so_do_dieu_che_khi] buoc rỗng.")
    if khi is not None and khi not in _M_KHI:
        raise ValueError(f"[PHANH so_do_dieu_che_khi] khí {khi!r} chưa có trong bảng M ({', '.join(sorted(_M_KHI))}).")
    loai = [l for l, _ in buoc]
    for l in loai:
        if l not in ('binh_cau_phieu', 'binh_cau', 'binh_rua_khi', 'ong_lam_kho', 'binh_thu', 'ong_thu', 'dai_phun'):
            raise ValueError(f"[PHANH so_do_dieu_che_khi] khối lạ {l!r}.")
    if 'dai_phun' in loai and len(loai) > 1:
        raise ValueError("[PHANH so_do_dieu_che_khi] 'dai_phun' đứng một mình.")
    for dau in ('binh_cau_phieu', 'binh_cau'):
        if dau in loai and loai[0] != dau:
            raise ValueError(f"[PHANH so_do_dieu_che_khi] '{dau}' phải là khối đầu.")
    for cuoi in ('binh_thu', 'ong_thu'):
        if cuoi in loai and loai[-1] != cuoi:
            raise ValueError(f"[PHANH so_do_dieu_che_khi] '{cuoi}' phải là khối cuối.")
    if loai.count('binh_cau_phieu') + loai.count('binh_cau') > 1 or loai.count('binh_thu') + loai.count('ong_thu') > 1:
        raise ValueError("[PHANH so_do_dieu_che_khi] mỗi sơ đồ một bình phản ứng, một bình thu.")
    N = _Nhan()
    b = ""
    x = 0.0
    ra_truoc = None
    for l, o in buoc:
        o = o or {}
        if l in ('binh_cau_phieu', 'binh_cau'):
            t, ra, x = _khoi_binh_cau_phieu(N, x, dict(o, _khong_phieu=(l == 'binh_cau')))
            b += t
            ra_truoc = ra
        elif l == 'binh_rua_khi':
            dd = str(o.get('dd', ''))
            if khi in _KHI_ACID and any(k in dd for k in ('NaOH', 'KOH', 'Ca(OH)', 'kiềm')):
                raise ValueError(f"[PHANH so_do_dieu_che_khi] dung dịch kiềm hấp thụ mất {khi} — không đặt ở bình rửa/làm khô.")
            t, vao, ra, x = _khoi_binh_rua_khi(N, x, o)
            b += t
            if ra_truoc:
                b += f"\\draw[{_DUONG}] ({ra_truoc[0]:.2f},{_Y:.2f}) -- ({vao[0]:.2f},{_Y:.2f});"
            ra_truoc = ra
        elif l == 'ong_lam_kho':
            chat = str(o.get('chat', ''))
            if khi in _KHI_ACID and any(k in chat for k in _HUT_AM_KIEM):
                raise ValueError(f"[PHANH so_do_dieu_che_khi] chất làm khô có tính base ({chat}) hấp thụ mất {khi} — dùng CaCl2 khan / P2O5.")
            if khi == 'NH3' and any(k in chat for k in _HUT_AM_ACID):
                raise ValueError(f"[PHANH so_do_dieu_che_khi] {chat} phản ứng với NH3 — làm khô NH3 bằng CaO.")
            t, vao, ra, x = _khoi_ong_lam_kho(N, x, o)
            b += t
            if ra_truoc:
                b += f"\\draw[{_DUONG}] ({ra_truoc[0]:.2f},{_Y:.2f}) -- ({vao[0]:.2f},{_Y:.2f});"
            ra_truoc = ra
        elif l == 'ong_thu':
            t, vao, x = _khoi_ong_thu(N, x, o)
            b += t
            if ra_truoc:
                b += f"\\draw[{_DUONG}] ({ra_truoc[0]:.2f},{_Y:.2f}) -- ({vao[0]:.2f},{_Y:.2f});"
        elif l == 'binh_thu':
            t, vao, x = _khoi_binh_thu(N, x, o, khi)
            b += t
            if ra_truoc:
                b += f"\\draw[{_DUONG}] ({ra_truoc[0]:.2f},{_Y:.2f}) -- ({vao[0]:.2f},{_Y:.2f});"
            else:   # 40s: bình thu đứng một mình — mũi tên chỉ chiều khí đi vào ống dẫn
                b += (f"\\draw[-{{Stealth[length=6pt]}},line width=1pt,red!70!black] ({vao[0]:.2f},{_Y+0.75:.2f}) -- ({vao[0]:.2f},{_Y+0.1:.2f});"
                      f"\\node[anchor=south,font=\\scriptsize,text=red!70!black] at ({vao[0]:.2f},{_Y+0.75:.2f}) {{khí}};")
        else:
            t, x = _khoi_dai_phun(N, x, o)
            b += t
    p = _HC.render_tikz_doc(_doc(b), out, tra_bytes)
    _gan_chu_giai(so_do_dieu_che_khi, N.cg)
    return p


so_do_dieu_che_khi.CHU_GIAI = {}
