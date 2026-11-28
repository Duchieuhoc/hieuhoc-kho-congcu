#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa_ch09.py — ENTRY chương: Hóa (KHTN) lớp 9 Chương IX
#   "Lipid · Carbohydrate · Protein · Polymer". Dựng SƠ ĐỒ THÍ NGHIỆM / SƠ ĐỒ
#   (mục ②, Đ22.5):
#     • trang_bac          : phản ứng tráng bạc glucose (TN B29, Hình 29 TN)
#     • mau_iodine         : hồ tinh bột + iodine → xanh tím (TN1 B30)
#     • thuy_phan_tinh_bot : 2 ống nghiệm thuỷ phân tinh bột trong cốc nước sôi (TN2 B30)
#     • quang_hop          : sơ đồ CO2+H2O → glucose → tinh bột/cellulose (Hình 30.1)
#     • dong_tu_protein    : 3 ống lòng trắng trứng (HCl · hơ nóng · đun mạnh) (TN B31)
#     • mach_polymer       : 3 kiểu mạch polymer — thẳng/nhánh/lưới (Hình 32.1)
#   Generator ĐỘC LẬP, NGHĨA-THUẦN. Text trong hình CHỈ ASCII/ký hiệu hoá;
#   dấu tiếng Việt in ở Word qua .CHU_GIAI. [39a ĐỀ XUẤT · nối 38a] Ông Bụt (Hóa) 2026-11-28.
#   ADDITIVE — module riêng chương, KHÔNG đụng hieuhoc_template.js / hinh_core.py / 36d/37a/38a.
# ═══════════════════════════════════════════════════════════════════
import hinh_core as _HC

LOP_MODULE = [9]
CUA_RENDER = {'trang_bac', 'mau_iodine', 'thuy_phan_tinh_bot',
              'quang_hop', 'dong_tu_protein', 'mach_polymer'}

_PRE = (r'\documentclass[border=5pt]{standalone}'
        r'\usepackage{tikz}\usepackage{amsmath}'
        r'\usetikzlibrary{arrows.meta,decorations.pathmorphing}'
        r'\definecolor{thuytinh}{RGB}{90,120,140}'
        r'\definecolor{lua}{RGB}{245,150,40}'
        r'\definecolor{luado}{RGB}{230,90,30}'
        r'\definecolor{chatlong}{RGB}{214,232,240}'
        r'\definecolor{nuocnong}{RGB}{236,214,210}'
        r'\definecolor{voi}{RGB}{224,224,228}'
        r'\definecolor{kimloai}{RGB}{120,124,130}'
        r'\definecolor{bac}{RGB}{196,200,206}'
        r'\definecolor{tim}{RGB}{95,70,150}'
        r'\definecolor{trung}{RGB}{245,238,205}'
        r'\definecolor{giot}{RGB}{210,180,70}'
        r'\definecolor{hopnen}{RGB}{232,240,236}'
        r'\begin{document}')

def _doc(body):
    return _PRE + r'\begin{tikzpicture}[line join=round,line cap=round]' + body + \
           r'\end{tikzpicture}\end{document}'

def _callout(x, y, n):
    return (f"\\node[circle,draw,fill=white,line width=0.8pt,inner sep=1.3pt,"
            f"font=\\scriptsize\\bfseries] at ({x},{y}) {{{n}}};")

def _lua(x, y, s=1.0, col='lua', loi='luado'):
    return (f"\\fill[{col}] ({x},{y}) .. controls ({x-0.22*s},{y+0.32*s}) and ({x-0.14*s},{y+0.55*s}) .. "
            f"({x},{y+0.72*s}) .. controls ({x+0.14*s},{y+0.55*s}) and ({x+0.22*s},{y+0.32*s}) .. ({x},{y});"
            f"\\fill[{loi}] ({x},{y+0.08*s}) .. controls ({x-0.1*s},{y+0.26*s}) and ({x-0.06*s},{y+0.4*s}) .. "
            f"({x},{y+0.5*s}) .. controls ({x+0.06*s},{y+0.4*s}) and ({x+0.1*s},{y+0.26*s}) .. ({x},{y+0.08*s});")

def _ong_nghiem(cx, by, w=0.55, h=2.3, muc=0.9, mau='chatlong'):
    """Ống nghiệm đứng, tâm cx, đáy by; chất lỏng cao 'muc'. Trả body."""
    l, r = cx-w, cx+w
    s  = f"\\fill[{mau}] ({l},{by}) arc (180:360:{w}) -- ({r},{by+muc}) -- ({l},{by+muc}) -- cycle;"
    s += (f"\\draw[thuytinh,line width=1.5pt] ({l},{by+h}) -- ({l},{by}) "
          f"arc (180:360:{w}) -- ({r},{by+h});")
    return s

def _coc(x0, x1, yb, yt, mau='nuocnong', soi=False):
    """Cốc thuỷ tinh chữ U chứa nước; tuỳ chọn bọt sôi."""
    s  = f"\\fill[{mau}] ({x0},{yb}) rectangle ({x1},{yt});"
    s += (f"\\draw[thuytinh,line width=1.6pt] ({x0-0.1},{yt+0.4}) -- ({x0},{yb}) "
          f"-- ({x1},{yb}) -- ({x1+0.1},{yt+0.4});")
    s += (f"\\draw[thuytinh!55,line width=0.7pt] ({x0},{yt}) .. controls "
          f"({x0+0.6},{yt+0.12}) and ({x0+1.1},{yt-0.12}) .. ({(x0+x1)/2},{yt}) .. controls "
          f"({x1-0.6},{yt+0.12}) and ({x1-0.3},{yt-0.1}) .. ({x1},{yt});")
    if soi:
        import math
        for i, (bx, byy, rr) in enumerate([(x0+0.5,yb+0.3,0.07),(x0+1.3,yb+0.55,0.06),
                                           (x1-0.6,yb+0.35,0.07),((x0+x1)/2,yb+0.6,0.05)]):
            s += f"\\draw[thuytinh!60,line width=0.6pt] ({bx},{byy}) circle ({rr});"
    return s


# ── B29 · TN phản ứng tráng bạc của glucose ──────────────────────────
CHU_GIAI_TRANG_BAC = {
    1: 'Ống nghiệm: dung dịch AgNO₃/NH₃ + glucose',
    2: 'Lớp bạc (Ag) bám sáng như gương trên thành ống',
    3: 'Cốc nước nóng (70–80 °C)',
}
def trang_bac(out='hoa9_trangbac', tra_bytes=False):
    """Phản ứng tráng bạc của glucose: ống nghiệm trong cốc nước nóng, thành
       ống tráng lớp bạc (gốc TN B29, mục II.2a)."""
    # cốc nước nóng
    body  = _coc(-1.9, 1.9, -2.3, -0.3, mau='nuocnong')
    # ống nghiệm đứng trong cốc, chất lỏng
    body += _ong_nghiem(0, -1.9, w=0.55, h=3.3, muc=1.5, mau='chatlong')
    # lớp bạc tráng trên thành ống (phần trên mặt chất lỏng)
    body += r"\fill[bac] (-0.55,-0.4) rectangle (-0.4,0.9);"
    body += r"\fill[bac] (0.4,-0.4) rectangle (0.55,0.9);"
    body += r"\fill[bac!60] (-0.4,0.6) rectangle (0.4,0.9);"
    body += r"\node[font=\scriptsize\bfseries,thuytinh] at (0,-2.75) {$C_6H_{12}O_6 + Ag_2O$};"
    body += _callout(1.0, -0.9, 1)    # dung dịch
    body += _callout(-1.0, 0.75, 2)   # lớp bạc
    body += _callout(-2.2, -1.3, 3)   # cốc nước nóng
    return _HC.render_tikz_doc(_doc(body), out, tra_bytes)
trang_bac.CHU_GIAI = CHU_GIAI_TRANG_BAC


# ── B30 · TN1 — hồ tinh bột + iodine → xanh tím ──────────────────────
CHU_GIAI_MAU_IODINE = {
    1: 'Nhỏ vài giọt dung dịch iodine',
    2: 'Hồ tinh bột chuyển màu xanh tím',
}
def mau_iodine(out='hoa9_iodine', tra_bytes=False):
    """Hồ tinh bột phản ứng với iodine tạo màu xanh tím (TN1 B30)."""
    body  = _ong_nghiem(0, -1.6, w=0.6, h=3.2, muc=1.7, mau='tim')
    # ống nhỏ giọt phía trên
    body += r"\draw[thuytinh,line width=1.3pt] (-0.12,1.9) rectangle (0.12,2.7);"
    body += r"\fill[giot] (-0.12,1.9) rectangle (0.12,2.25);"
    body += r"\draw[thuytinh,line width=1.3pt] (-0.12,1.9) -- (0,1.68) -- (0.12,1.9);"
    body += r"\fill[giot] (-0.05,1.55) rectangle (0.05,1.72);"  # giọt rơi
    body += _callout(0.95, 2.05, 1)   # giọt iodine
    body += _callout(1.0, -0.5, 2)    # màu xanh tím
    return _HC.render_tikz_doc(_doc(body), out, tra_bytes)
mau_iodine.CHU_GIAI = CHU_GIAI_MAU_IODINE


# ── B30 · TN2 — thuỷ phân tinh bột (2 ống trong cốc nước sôi) ─────────
CHU_GIAI_THUY_PHAN = {
    1: 'Ống (1): hồ tinh bột + dung dịch HCl 2 M',
    2: 'Ống (2): hồ tinh bột (không thêm HCl)',
    3: 'Cốc nước sôi (đun khoảng 10 phút)',
}
def thuy_phan_tinh_bot(out='hoa9_thuyphan', tra_bytes=False):
    """Thuỷ phân tinh bột: 2 ống nghiệm (1 có HCl, 2 không) trong cốc nước
       sôi (TN2 B30, mục II)."""
    body  = _coc(-2.3, 2.3, -2.3, -0.3, mau='nuocnong', soi=True)
    body += _ong_nghiem(-1.0, -1.9, w=0.5, h=3.2, muc=1.3, mau='chatlong')
    body += _ong_nghiem(1.0, -1.9, w=0.5, h=3.2, muc=1.3, mau='chatlong')
    body += r"\node[font=\scriptsize\bfseries,thuytinh] at (-1.0,1.55) {(1)};"
    body += r"\node[font=\scriptsize\bfseries,thuytinh] at (1.0,1.55) {(2)};"
    body += r"\node[font=\tiny\bfseries,thuytinh] at (-1.0,-0.75) {$+HCl$};"
    body += _callout(-1.95, 0.45, 1)   # ống (1)
    body += _callout(1.95, 0.45, 2)    # ống (2)
    body += _callout(-2.65, -1.3, 3)   # cốc nước sôi
    return _HC.render_tikz_doc(_doc(body), out, tra_bytes)
thuy_phan_tinh_bot.CHU_GIAI = CHU_GIAI_THUY_PHAN


# ── B30 · Hình 30.1 — sơ đồ tạo thành tinh bột & cellulose ────────────
CHU_GIAI_QUANG_HOP = {
    1: 'CO₂ + H₂O (nhờ quang hợp, giải phóng O₂)',
    2: 'Glucose (sản phẩm quang hợp)',
    3: 'Tinh bột (dự trữ năng lượng) và cellulose (xây dựng cấu trúc)',
}
def _hop(cx, cy, w, h, noidung):
    l, r, b, t = cx-w, cx+w, cy-h, cy+h
    s  = f"\\fill[hopnen] ({l},{b}) rectangle ({r},{t});"
    s += f"\\draw[thuytinh,line width=1.2pt] ({l},{b}) rectangle ({r},{t});"
    s += f"\\node[font=\\scriptsize\\bfseries,thuytinh] at ({cx},{cy}) {{{noidung}}};"
    return s
def quang_hop(out='hoa9_quanghop', tra_bytes=False):
    """Sơ đồ: CO2 + H2O --quang hợp--> glucose --> tinh bột / cellulose
       (gốc Hình 30.1 B30)."""
    body  = _hop(-4.4, 0, 1.2, 0.45, r"$CO_2 + H_2O$")
    body += _hop(-0.6, 0, 1.05, 0.45, r"$C_6H_{12}O_6$")
    body += _hop(3.6, 0.95, 1.25, 0.45, r"$(C_6H_{10}O_5)_n$")
    body += _hop(3.6, -0.95, 1.25, 0.45, r"$(C_6H_{10}O_5)_m$")
    # mũi tên 1: CO2+H2O -> glucose (nhãn quang hợp)
    body += r"\draw[-{Stealth[length=3mm]},thuytinh,line width=1.1pt] (-3.2,0) -- (-1.65,0);"
    body += r"\node[font=\tiny\bfseries,thuytinh] at (-2.42,0.28) {Quang hop};"
    body += r"\node[font=\tiny,thuytinh] at (-2.42,-0.26) {$+\,O_2$};"
    # mũi tên 2: glucose -> tinh bột (trên)
    body += r"\draw[-{Stealth[length=3mm]},thuytinh,line width=1.1pt] (0.45,0.2) -- (2.35,0.85);"
    # mũi tên 3: glucose -> cellulose (dưới)
    body += r"\draw[-{Stealth[length=3mm]},thuytinh,line width=1.1pt] (0.45,-0.2) -- (2.35,-0.85);"
    body += _callout(-4.4, 0.75, 1)
    body += _callout(-0.6, -0.75, 2)
    body += _callout(5.1, 0.95, 3)
    return _HC.render_tikz_doc(_doc(body), out, tra_bytes)
quang_hop.CHU_GIAI = CHU_GIAI_QUANG_HOP


# ── B31 · TN tính chất protein (3 ống lòng trắng trứng) ──────────────
CHU_GIAI_DONG_TU = {
    1: 'Ống 1: lòng trắng trứng + vài giọt HCl → đông tụ',
    2: 'Ống 2: hơ nóng nhẹ trên đèn cồn → đông tụ',
    3: 'Ống 3: đun nóng mạnh → phân huỷ, có mùi khét',
}
def dong_tu_protein(out='hoa9_dongtu', tra_bytes=False):
    """3 ống nghiệm lòng trắng trứng: + HCl · hơ nóng · đun mạnh (TN B31, mục II)."""
    # ống 1 — + HCl, vẩn đông tụ
    body  = _ong_nghiem(-2.6, -1.0, w=0.5, h=2.6, muc=1.2, mau='trung')
    body += r"\fill[voi] (-2.78,-0.55) rectangle (-2.42,-0.15);"  # vẩn đông tụ
    body += r"\fill[luado!70] (-2.66,1.15) rectangle (-2.54,1.4);"  # giọt HCl rơi
    body += r"\node[font=\scriptsize\bfseries,thuytinh] at (-2.6,-1.95) {(1)};"
    # ống 2 — hơ nóng nhẹ (ngọn lửa nhỏ)
    body += _ong_nghiem(0, -1.0, w=0.5, h=2.6, muc=1.2, mau='trung')
    body += r"\fill[voi] (-0.18,-0.5) rectangle (0.18,-0.15);"
    body += _lua(0, -1.7, 0.7)
    body += r"\node[font=\scriptsize\bfseries,thuytinh] at (0,-2.05) {(2)};"
    # ống 3 — đun mạnh (ngọn lửa to + hơi mùi khét)
    body += _ong_nghiem(2.6, -1.0, w=0.5, h=2.6, muc=1.2, mau='trung')
    body += _lua(2.6, -1.85, 1.15)
    body += r"\draw[thuytinh!55,line width=0.7pt] (2.5,1.5) .. controls (2.35,1.8) and (2.65,1.95) .. (2.5,2.3);"
    body += r"\draw[thuytinh!55,line width=0.7pt] (2.7,1.5) .. controls (2.85,1.8) and (2.55,1.95) .. (2.7,2.3);"
    body += r"\node[font=\scriptsize\bfseries,thuytinh] at (2.6,-2.2) {(3)};"
    body += _callout(-1.75, 0.45, 1)
    body += _callout(0.85, 0.45, 2)
    body += _callout(3.45, 0.75, 3)
    return _HC.render_tikz_doc(_doc(body), out, tra_bytes)
dong_tu_protein.CHU_GIAI = CHU_GIAI_DONG_TU


# ── B32 · Hình 32.1 — các loại mạch polymer ──────────────────────────
CHU_GIAI_MACH = {
    1: 'Mạch không phân nhánh',
    2: 'Mạch phân nhánh',
    3: 'Mạng không gian (các mạch nối nhau bằng nhóm cầu nối)',
}
def _chuoi(pts):
    """Nối các điểm thành chuỗi hạt (mắt xích)."""
    s = ""
    for i in range(len(pts)-1):
        s += f"\\draw[thuytinh,line width=1.0pt] {pts[i]} -- {pts[i+1]};"
    for (x, y) in pts:
        s += f"\\fill[thuytinh] ({x},{y}) circle (0.09);"
    return s
def mach_polymer(out='hoa9_mach', tra_bytes=False):
    """3 kiểu mạch polymer: không phân nhánh · phân nhánh · mạng không gian
       (gốc Hình 32.1 B32)."""
    # (a) mạch không phân nhánh — chuỗi lượn nhẹ
    a = [(-5.4,1.0),(-5.0,1.2),(-4.6,1.0),(-4.2,1.2),(-3.8,1.0),(-3.4,1.2),(-3.0,1.0)]
    body  = _chuoi(a)
    body += r"\node[font=\scriptsize\bfseries] at (-4.2,0.45) {(a)};"
    # (b) mạch phân nhánh — chuỗi chính + 2 nhánh
    b = [(-1.6,1.0),(-1.2,1.2),(-0.8,1.0),(-0.4,1.2),(0.0,1.0),(0.4,1.2)]
    body += _chuoi(b)
    body += _chuoi([(-0.8,1.0),(-0.9,0.55),(-0.6,0.3)])
    body += _chuoi([(0.0,1.0),(0.1,0.55),(0.4,0.35)])
    body += r"\node[font=\scriptsize\bfseries] at (-0.6,-0.1) {(b)};"
    # (c) mạng không gian — 2 chuỗi ngang nối bằng cầu dọc
    c1 = [(2.6,1.3),(3.0,1.45),(3.4,1.3),(3.8,1.45),(4.2,1.3),(4.6,1.45)]
    c2 = [(2.6,0.5),(3.0,0.65),(3.4,0.5),(3.8,0.65),(4.2,0.5),(4.6,0.65)]
    body += _chuoi(c1) + _chuoi(c2)
    # cầu nối dọc
    for (x1,y1,x2,y2) in [(3.0,1.45,3.0,0.65),(3.8,1.45,3.8,0.65),(4.6,1.45,4.6,0.65)]:
        body += f"\\draw[luado,line width=1.0pt] ({x1},{y1}) -- ({x2},{y2});"
        body += f"\\fill[luado] ({x1},{(y1+y2)/2}) circle (0.07);"
    body += r"\node[font=\scriptsize\bfseries] at (3.6,-0.1) {(c)};"
    body += _callout(-4.2,1.75,1)
    body += _callout(-0.6,1.75,2)
    body += _callout(3.6,2.0,3)
    return _HC.render_tikz_doc(_doc(body), out, tra_bytes)
mach_polymer.CHU_GIAI = CHU_GIAI_MACH
