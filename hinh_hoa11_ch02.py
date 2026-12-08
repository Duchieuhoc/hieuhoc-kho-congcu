#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa11_ch02.py — Hóa học 11 (KNTT) Chương 2. Nitrogen – Sulfur (dùng lại được các chương sau)
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • truc_so_oxi_hoa   : trục số oxi hoá của một nguyên tố, dưới mỗi mốc ghi chất tiêu biểu;
#                           tuỳ chọn vùng "chỉ khử / vừa oxi hoá vừa khử / chỉ oxi hoá"
#     • hinh_hoc_phan_tu  : hình học phân tử nét đậm/nét đứt (wedge–dash): tứ diện, chóp tam giác,
#                           góc (chữ V), tam giác phẳng, thẳng — kèm cặp electron tự do, góc liên kết
#     • bieu_tuong_ghs    : biểu tượng cảnh báo hoá chất GHS (ăn mòn, độc, oxi hoá, dễ cháy, gây nổ,
#                           môi trường, kích ứng, nguy hại sức khoẻ) — hình thoi viền đỏ + tên
#     • pha_loang_acid    : cách pha loãng acid đặc: rót TỪ TỪ acid theo đũa thuỷ tinh vào nước
#                           (an_toan=True) / rót nước vào acid — SAI, có dấu ✗ (an_toan=False)
#     • phan_tu_S8        : (40t) phân tử S8 vòng vương miện, phối cảnh
#     • tinh_the_sulfur   : (40t) tinh thể sulfur tà phương (tám mặt) / đơn tà (hình kim)
#   Hạ tầng: hinh_hoa11_chung._xuat / _nhan (XeLaTeX, chữ tiếng Việt in thẳng).
#   [40r ĐỀ XUẤT · nối 40q 1f71592] Ông Bụt (Hóa THPT) 2026-12-05.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / module khác.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _nhan, _loi

LOP_MODULE = [10, 11, 12]
CUA_RENDER = {'truc_so_oxi_hoa', 'hinh_hoc_phan_tu', 'bieu_tuong_ghs', 'pha_loang_acid', 'phan_tu_S8', 'tinh_the_sulfur'}


def _dau(n):
    return '0' if n == 0 else (f'+{n}' if n > 0 else f'$-${-n}')


# ═══════════════════════════════════════════════════════════════════
#  1. TRỤC SỐ OXI HOÁ
# ═══════════════════════════════════════════════════════════════════
def truc_so_oxi_hoa(nguyen_to, moc, nhan=None, vung=False, chia='gia_tri', out='hoa11_trucOXH', tra_bytes=False):
    """Trục số oxi hoá ngang. nguyen_to: 'N', 'S'… (in ở đầu trục). moc: list số oxi hoá (số nguyên
       −4…+8, không trùng) — máy tự sắp tăng dần. chia (40s): 'gia_tri' (mặc định) — đặt mốc đúng
       theo giá trị trên trục số, có vạch nhỏ cho mọi số nguyên ở giữa (VD N: −3 cách 0 ba đơn vị);
       'deu' — các mốc cách đều (kiểu cũ ≤ 40r-2). nhan: dict {số oxi hoá: 'NH3, NH4+' …}
       (chất tiêu biểu, nhiều chất ngăn bằng ', ' — xuống dòng). vung=True: dưới trục vẽ 3 vùng —
       mốc thấp nhất 'chỉ có tính khử', mốc cao nhất 'chỉ có tính oxi hoá', các mốc giữa 'vừa có tính
       oxi hoá vừa có tính khử'. PHANH: moc ≥ 2 mốc nguyên, trong −4…+8, không trùng; khoá nhan phải
       thuộc moc; vung cần ≥ 3 mốc."""
    ham = 'truc_so_oxi_hoa'
    if not isinstance(moc, (list, tuple)) or len(moc) < 2:
        _loi(ham, "moc phải là danh sách ≥ 2 số oxi hoá.")
    if any(not isinstance(m, int) or not -4 <= m <= 8 for m in moc):
        _loi(ham, "số oxi hoá phải là số nguyên trong −4…+8.")
    if len(set(moc)) != len(moc):
        _loi(ham, "moc có số oxi hoá trùng.")
    moc = sorted(moc)
    nhan = dict(nhan or {})
    la = [k for k in nhan if k not in moc]
    if la:
        _loi(ham, f"nhan có số oxi hoá {la} không thuộc moc.")
    if vung and len(moc) < 3:
        _loi(ham, "vung cần ≥ 3 mốc (thấp nhất – giữa – cao nhất).")
    if chia not in ('gia_tri', 'deu'):
        _loi(ham, "chia phải 'gia_tri' | 'deu'.")
    if chia == 'deu':
        d = 1.6
        X = {m: k * d for k, m in enumerate(moc)}
    else:
        d = 1.25
        X = {m: (m - moc[0]) * d for m in range(moc[0], moc[-1] + 1)}
    x_end = X[moc[-1]]
    b = [r'\begin{tikzpicture}[line join=round]']
    b.append(f"\\draw[-{{Stealth[length=7pt]}},line width=1pt] (-0.6,0) -- ({x_end + 0.8:.2f},0);")
    b.append(f"\\node[anchor=east,font=\\small] at (-0.65,0) {{{_nhan(nguyen_to)}}};")
    b.append(f"\\node[anchor=west,font=\\scriptsize,align=left] at ({x_end + 0.85:.2f},0) {{số\\\\oxi hoá}};")
    if chia == 'gia_tri':
        for m in range(moc[0], moc[-1] + 1):
            if m not in moc:
                x = X[m]
                b.append(f"\\draw[line width=0.6pt,gray!70!black] ({x:.2f},-0.08) -- ({x:.2f},0.08);")
                b.append(f"\\node[anchor=south,font=\\scriptsize,text=gray!70!black] at ({x:.2f},0.12) {{{_dau(m)}}};")
    for k, m in enumerate(moc):
        x = X[m]
        b.append(f"\\draw[line width=1pt] ({x:.2f},-0.12) -- ({x:.2f},0.12);")
        b.append(f"\\fill ({x:.2f},0) circle (2pt);")
        b.append(f"\\node[anchor=south,font=\\small\\bfseries] at ({x:.2f},0.15) {{{_dau(m)}}};")
        if m in nhan:
            dong = [t.strip() for t in str(nhan[m]).split(',') if t.strip()]
            txt = r'\\'.join(_nhan(t) for t in dong)
            b.append(f"\\node[anchor=north,font=\\small,align=center] at ({x:.2f},-0.2) {{{txt}}};")
    if vung:
        hmax = max((len([t for t in str(nhan.get(m, '')).split(',') if t.strip()]) for m in moc), default=0)
        y = -0.45 - 0.45 * max(hmax, 1)
        def ngoac(x0, x1, chu):
            return (f"\\draw[thin] ({x0:.2f},{y + 0.12:.2f}) -- ({x0:.2f},{y:.2f}) -- ({x1:.2f},{y:.2f}) -- ({x1:.2f},{y + 0.12:.2f});"
                    f"\\node[anchor=north,font=\\scriptsize,align=center,text width={max(x1 - x0, 1.6):.2f}cm] at ({(x0 + x1) / 2:.2f},{y - 0.05:.2f}) {{{chu}}};")
        b.append(ngoac(-0.35, 0.35, 'chỉ có\\\\tính khử'))
        b.append(ngoac(X[moc[1]] - 0.35, X[moc[-2]] + 0.35, 'vừa có tính oxi hoá, vừa có tính khử'))
        b.append(ngoac(x_end - 0.35, x_end + 0.35, 'chỉ có\\\\tính oxi hoá'))
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  2. HÌNH HỌC PHÂN TỬ (wedge–dash)
# ═══════════════════════════════════════════════════════════════════
_KIEU_HH = {   # kiểu: (số phối tử, góc mặc định, tên)
    'thang': (2, '180°', 'thẳng'),
    'tam_giac_phang': (3, '120°', 'tam giác phẳng'),
    'goc': (2, None, 'góc (chữ V)'),
    'chop_tam_giac': (3, None, 'chóp tam giác'),
    'tu_dien': (4, '109,5°', 'tứ diện'),
}


def _wedge(x0, y0, x1, y1, w=0.11):
    L = math.hypot(x1 - x0, y1 - y0)
    px, py = -(y1 - y0) / L * w, (x1 - x0) / L * w
    return f"\\fill ({x0:.3f},{y0:.3f}) -- ({x1 + px:.3f},{y1 + py:.3f}) -- ({x1 - px:.3f},{y1 - py:.3f}) -- cycle;"


def _dash(x0, y0, x1, y1, w=0.11, n=7):
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    px, py = -uy, ux
    s = ''
    for i in range(1, n + 1):
        t = i / n * 0.92
        cx, cy = x0 + ux * L * t, y0 + uy * L * t
        h = w * t
        s += f"\\draw[line width=0.7pt] ({cx + px * h:.3f},{cy + py * h:.3f}) -- ({cx - px * h:.3f},{cy - py * h:.3f});"
    return s


def _cap_e(x, y, goc):
    """Cặp electron tự do: thuỳ elip + 2 chấm, hướng goc (độ) từ nguyên tử trung tâm."""
    cx, cy = x + 0.62 * math.cos(math.radians(goc)), y + 0.62 * math.sin(math.radians(goc))
    s = f"\\draw[gray!70,fill=gray!12,rotate around={{{goc}:({cx:.3f},{cy:.3f})}}] ({cx:.3f},{cy:.3f}) ellipse (0.34 and 0.2);"
    px, py = -math.sin(math.radians(goc)) * 0.08, math.cos(math.radians(goc)) * 0.08
    s += f"\\fill ({cx + px:.3f},{cy + py:.3f}) circle (1.3pt);\\fill ({cx - px:.3f},{cy - py:.3f}) circle (1.3pt);"
    return s


def hinh_hoc_phan_tu(kieu, tam, phoi_tu, cap_e=0, goc_lk=None, ten=None, ghi_kieu=False,
                     out='hoa11_hinhHoc', tra_bytes=False, dien_tich=0):
    """Hình học phân tử dạng nét đậm (hướng ra phía trước) / nét đứt (phía sau mặt giấy).
       kieu: 'thang' (CO2) · 'tam_giac_phang' (SO3, BF3) · 'goc' (H2O, H2S, SO2) · 'chop_tam_giac'
       (NH3, PH3) · 'tu_dien' (CH4, NH4+). tam: nguyên tử trung tâm ('N'). phoi_tu: list nhãn phối tử
       đúng số lượng của kieu (thang/goc 2, tam_giac_phang/chop 3, tu_dien 4). cap_e: số cặp electron tự
       do trên nguyên tử trung tâm (vẽ thuỳ + 2 chấm) — chop_tam_giac 1, goc 1–2, còn lại 0.
       goc_lk: chữ góc liên kết ('107°', '104,5°'); mặc định theo kieu (tứ diện 109,5°, tam giác 120°,
       thẳng 180°; góc/chóp KHÔNG tự ghi — phải khai). ten: chú thích dưới hình; ghi_kieu: in thêm tên
       dạng hình học. dien_tich (40s): ion — vẽ ngoặc vuông bao quanh + điện tích ở góc trên phải
       (VD NH4+: dien_tich=1; SO4 2−: −2). PHANH: kieu hợp lệ; số phối tử đúng; cap_e hợp kieu;
       dien_tich nguyên trong −3…+3."""
    ham = 'hinh_hoc_phan_tu'
    if kieu not in _KIEU_HH:
        _loi(ham, f"kieu phải {list(_KIEU_HH)}.")
    n, goc_md, ten_kieu = _KIEU_HH[kieu]
    phoi_tu = list(phoi_tu or [])
    if len(phoi_tu) != n:
        _loi(ham, f"kieu {kieu!r} cần đúng {n} phối tử, khai {len(phoi_tu)}.")
    hop = {'thang': (0,), 'tam_giac_phang': (0,), 'goc': (1, 2), 'chop_tam_giac': (1,), 'tu_dien': (0,)}
    if cap_e not in hop[kieu]:
        _loi(ham, f"kieu {kieu!r} chỉ nhận cap_e ∈ {hop[kieu]} (khai {cap_e}).")
    g = goc_lk if goc_lk is not None else goc_md
    T = _nhan(tam)
    L = 1.35
    b = [r'\begin{tikzpicture}[line join=round]']
    lien = []   # (kiểu nét, góc)
    if kieu == 'thang':
        lien = [('n', 180), ('n', 0)]
    elif kieu == 'tam_giac_phang':
        lien = [('n', 90), ('n', 210), ('n', 330)]
    elif kieu == 'goc':
        lien = [('n', 216), ('n', 324)]
    elif kieu == 'chop_tam_giac':
        lien = [('n', 200), ('w', 300), ('d', 335)]
    else:
        lien = [('n', 90), ('n', 200), ('w', 300), ('d', 340)]
    for (k, a), lab in zip(lien, phoi_tu):
        x1, y1 = L * math.cos(math.radians(a)), L * math.sin(math.radians(a))
        x0, y0 = 0.28 * math.cos(math.radians(a)), 0.28 * math.sin(math.radians(a))
        xe, ye = (L - 0.3) * math.cos(math.radians(a)), (L - 0.3) * math.sin(math.radians(a))
        if k == 'n':
            b.append(f"\\draw[line width=1.1pt] ({x0:.3f},{y0:.3f}) -- ({xe:.3f},{ye:.3f});")
        elif k == 'w':
            b.append(_wedge(x0, y0, xe, ye))
        else:
            b.append(_dash(x0, y0, xe, ye))
        b.append(f"\\node[font=\\large] at ({x1:.3f},{y1:.3f}) {{{_nhan(lab)}}};")
    if cap_e:
        if kieu == 'chop_tam_giac':
            b.append(_cap_e(0, 0, 90))
        elif cap_e == 1:
            b.append(_cap_e(0, 0, 90))
        else:
            b.append(_cap_e(0, 0, 60) + _cap_e(0, 0, 120))
    b.append(f"\\node[font=\\large] at (0,0) {{{T}}};")
    if dien_tich:
        if not isinstance(dien_tich, int) or not -3 <= dien_tich <= 3:
            _loi(ham, "dien_tich phải số nguyên −3…+3.")
        b.append(r"\coordinate (bb) at (current bounding box.south west); \coordinate (tt) at (current bounding box.north east);")
        b.append(r"\draw[line width=0.9pt] ([xshift=-2pt,yshift=-2pt]bb) ++(5pt,0) -- ++(-5pt,0) |- ([xshift=-2pt,yshift=2pt]bb |- tt) -- ++(5pt,0);"
                 r"\draw[line width=0.9pt] ([xshift=2pt,yshift=-2pt]bb -| tt) ++(-5pt,0) -- ++(5pt,0) |- ([xshift=2pt,yshift=2pt]tt) -- ++(-5pt,0);")
        dt = ('' if abs(dien_tich) == 1 else str(abs(dien_tich))) + ('+' if dien_tich > 0 else '-')
        b.append(f"\\node[font=\\large,anchor=south west,inner sep=1pt] at ([xshift=2pt,yshift=-6pt]tt) {{$^{{{dt}}}$}};")
    if g:
        a1, a2 = lien[0][1], lien[1][1]
        if kieu == 'thang':
            b.append(f"\\draw[thin,gray!70] (0.5,0) arc (0:180:0.5); \\node[font=\\scriptsize,anchor=south] at (0,0.5) {{{_nhan(g)}}};")
        else:
            lo, hi = (a1, a2) if (a2 - a1) % 360 <= 180 else (a2, a1)
            sw = (hi - lo) % 360
            r = 0.62
            b.append(f"\\draw[thin,gray!70] ({r * math.cos(math.radians(lo)):.3f},{r * math.sin(math.radians(lo)):.3f}) arc ({lo}:{lo + sw}:{r});")
            m = math.radians(lo + sw / 2)
            b.append(f"\\node[font=\\scriptsize] at ({0.95 * math.cos(m):.3f},{0.95 * math.sin(m):.3f}) {{{_nhan(g)}}};")
    y_ten = -L - 0.45
    if ghi_kieu:
        b.append(f"\\node[font=\\small,anchor=north] at (0,{y_ten:.2f}) {{({ten_kieu})}};")
        y_ten -= 0.45
    if ten:
        b.append(f"\\node[font=\\small,anchor=north] at (0,{y_ten:.2f}) {{{_nhan(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  3. BIỂU TƯỢNG GHS
# ═══════════════════════════════════════════════════════════════════
_GHS_TEN = {'an_mon': 'Ăn mòn', 'doc': 'Độc cấp tính', 'oxi_hoa': 'Chất oxi hoá', 'de_chay': 'Dễ cháy',
            'no': 'Gây nổ', 'moi_truong': 'Nguy hại môi trường', 'kich_ung': 'Kích ứng, có hại',
            'suc_khoe': 'Nguy hại sức khoẻ'}


def _ngon_lua(x, y, s=1.0):
    return (f"\\fill[black] ({x:.2f},{y:.2f}) .. controls ({x - 0.38 * s:.2f},{y + 0.25 * s:.2f}) and ({x - 0.25 * s:.2f},{y + 0.6 * s:.2f}) .. ({x - 0.05 * s:.2f},{y + 0.95 * s:.2f})"
            f" .. controls ({x + 0.02 * s:.2f},{y + 0.6 * s:.2f}) and ({x + 0.15 * s:.2f},{y + 0.62 * s:.2f}) .. ({x + 0.2 * s:.2f},{y + 0.75 * s:.2f})"
            f" .. controls ({x + 0.38 * s:.2f},{y + 0.45 * s:.2f}) and ({x + 0.35 * s:.2f},{y + 0.15 * s:.2f}) .. cycle;")


def _ghs_ve(loai, x, y):
    """Hình vẽ trong ô GHS tâm (x, y), cạnh nửa đường chéo ~1.0."""
    if loai == 'de_chay':
        return _ngon_lua(x, y - 0.45) + f"\\fill ({x - 0.4:.2f},{y - 0.55:.2f}) rectangle ({x + 0.4:.2f},{y - 0.47:.2f});"
    if loai == 'oxi_hoa':
        return (_ngon_lua(x, y - 0.12, 0.75)
                + f"\\draw[line width=2.2pt] ({x:.2f},{y - 0.32:.2f}) circle (0.26);"
                + f"\\fill ({x - 0.4:.2f},{y - 0.66:.2f}) rectangle ({x + 0.4:.2f},{y - 0.58:.2f});")
    if loai == 'doc':
        return (f"\\fill ({x:.2f},{y + 0.12:.2f}) ellipse (0.3 and 0.28);"
                f"\\fill ({x - 0.16:.2f},{y - 0.2:.2f}) rectangle ({x + 0.16:.2f},{y - 0.05:.2f});"
                f"\\fill[white] ({x - 0.11:.2f},{y + 0.13:.2f}) circle (0.075) ({x + 0.11:.2f},{y + 0.13:.2f}) circle (0.075);"
                f"\\draw[line width=2.6pt,line cap=round] ({x - 0.42:.2f},{y - 0.52:.2f}) -- ({x + 0.42:.2f},{y - 0.28:.2f}) ({x - 0.42:.2f},{y - 0.28:.2f}) -- ({x + 0.42:.2f},{y - 0.52:.2f});")
    if loai == 'an_mon':
        # 40s: vẽ lại theo mẫu GHS05 — hai ống nghiệm nghiêng nhỏ giọt; giọt trái ăn mòn thanh kim loại,
        #      giọt phải ăn mòn bàn tay (chỗ bị ăn khuyết trắng); vạch đế đen.
        s = ''
        for dx in (-0.4, 0.1):
            cx, cy = x + dx, y + 0.36
            s += (f"\\begin{{scope}}[rotate around={{-145:({cx:.2f},{cy:.2f})}}]"
                  f"\\draw[line width=1.4pt] ({cx - 0.08:.2f},{cy + 0.27:.2f}) -- ({cx - 0.08:.2f},{cy - 0.12:.2f}) arc (180:360:0.08) -- ({cx + 0.08:.2f},{cy + 0.27:.2f});"
                  f"\\end{{scope}}")
            xx = cx + 0.17
            for yy in (cy - 0.36, cy - 0.5):
                s += (f"\\fill ({xx:.2f},{yy + 0.055:.2f}) .. controls ({xx + 0.04:.2f},{yy:.2f}) and ({xx + 0.04:.2f},{yy - 0.035:.2f}) .. ({xx:.2f},{yy - 0.04:.2f})"
                      f" .. controls ({xx - 0.04:.2f},{yy - 0.035:.2f}) and ({xx - 0.04:.2f},{yy:.2f}) .. cycle;")
        # thanh kim loại (trái) bị ăn khuyết
        s += (f"\\fill ({x - 0.56:.2f},{y - 0.38:.2f}) rectangle ({x - 0.06:.2f},{y - 0.24:.2f});"
              f"\\fill[white] ({x - 0.29:.2f},{y - 0.239:.2f}) -- ({x - 0.23:.2f},{y - 0.32:.2f}) -- ({x - 0.16:.2f},{y - 0.239:.2f}) -- cycle;")
        # bàn tay (phải), ngón chỉ sang trái, bị ăn khuyết
        s += (f"\\fill[rounded corners=1.5pt] ({x + 0.28:.2f},{y - 0.4:.2f}) rectangle ({x + 0.56:.2f},{y - 0.2:.2f});")
        for k in range(4):
            yy = y - 0.39 + 0.05 * k
            s += f"\\draw[line width=1.9pt,line cap=round] ({x + 0.3:.2f},{yy + 0.0:.2f}) -- ({x + 0.07 + 0.03 * abs(k - 1.5):.2f},{yy:.2f});"
        s += f"\\draw[line width=1.9pt,line cap=round] ({x + 0.36:.2f},{y - 0.2:.2f}) -- ({x + 0.24:.2f},{y - 0.13:.2f});"
        s += f"\\fill[white] ({x + 0.21:.2f},{y - 0.19:.2f}) -- ({x + 0.27:.2f},{y - 0.3:.2f}) -- ({x + 0.34:.2f},{y - 0.19:.2f}) -- cycle;"
        s += f"\\fill ({x - 0.56:.2f},{y - 0.56:.2f}) rectangle ({x + 0.56:.2f},{y - 0.48:.2f});"
        return s
    if loai == 'no':
        s = f"\\fill ({x:.2f},{y - 0.25:.2f}) circle (0.22);"
        for k in range(10):
            a = math.radians(18 + 36 * k)
            r1, r2 = 0.3, 0.52 if k % 2 == 0 else 0.42
            s += f"\\draw[line width=1.6pt] ({x + r1 * math.cos(a):.2f},{y - 0.25 + r1 * math.sin(a):.2f}) -- ({x + r2 * math.cos(a):.2f},{y - 0.25 + r2 * math.sin(a):.2f});"
        return s
    if loai == 'moi_truong':
        return (f"\\fill ({x - 0.3:.2f},{y + 0.35:.2f}) -- ({x - 0.5:.2f},{y - 0.05:.2f}) -- ({x - 0.1:.2f},{y - 0.05:.2f}) -- cycle;"
                f"\\draw[line width=1.6pt] ({x - 0.3:.2f},{y - 0.05:.2f}) -- ({x - 0.3:.2f},{y - 0.4:.2f});"
                f"\\fill ({x + 0.2:.2f},{y - 0.32:.2f}) ellipse (0.24 and 0.1);"
                f"\\fill ({x + 0.42:.2f},{y - 0.32:.2f}) -- ({x + 0.55:.2f},{y - 0.22:.2f}) -- ({x + 0.55:.2f},{y - 0.42:.2f}) -- cycle;"
                f"\\fill[white] ({x + 0.08:.2f},{y - 0.3:.2f}) circle (0.025);"
                f"\\draw[line width=1.2pt] ({x - 0.55:.2f},{y - 0.48:.2f}) -- ({x + 0.55:.2f},{y - 0.48:.2f});")
    if loai == 'kich_ung':
        return (f"\\fill ({x - 0.09:.2f},{y + 0.35:.2f}) -- ({x + 0.09:.2f},{y + 0.35:.2f}) -- ({x + 0.05:.2f},{y - 0.25:.2f}) -- ({x - 0.05:.2f},{y - 0.25:.2f}) -- cycle;"
                f"\\fill ({x:.2f},{y - 0.42:.2f}) circle (0.08);")
    if loai == 'suc_khoe':
        s = (f"\\fill ({x:.2f},{y + 0.32:.2f}) circle (0.14);"
             f"\\fill ({x - 0.3:.2f},{y - 0.55:.2f}) -- ({x - 0.3:.2f},{y + 0.02:.2f}) .. controls ({x - 0.3:.2f},{y + 0.15:.2f}) .. ({x - 0.15:.2f},{y + 0.15:.2f}) -- ({x + 0.15:.2f},{y + 0.15:.2f}) .. controls ({x + 0.3:.2f},{y + 0.15:.2f}) .. ({x + 0.3:.2f},{y + 0.02:.2f}) -- ({x + 0.3:.2f},{y - 0.55:.2f}) -- cycle;")
        for k in range(8):
            a = math.radians(45 * k)
            s += f"\\draw[white,line width=1.1pt] ({x:.2f},{y - 0.15:.2f}) -- ({x + 0.17 * math.cos(a):.2f},{y - 0.15 + 0.17 * math.sin(a):.2f});"
        return s
    return ''


def bieu_tuong_ghs(loai, ghi_ten=True, out='hoa11_ghs', tra_bytes=False):
    """Biểu tượng cảnh báo GHS: hình thoi viền đỏ, nền trắng, hình vẽ đen; xếp hàng ngang.
       loai: một tên hoặc list tên trong 'an_mon' (ăn mòn — H2SO4 đặc, NaOH), 'doc' (độc cấp tính),
       'oxi_hoa' (chất oxi hoá), 'de_chay', 'no' (gây nổ), 'moi_truong', 'kich_ung' (dấu !),
       'suc_khoe' (nguy hại sức khoẻ lâu dài). ghi_ten: in tên tiếng Việt dưới mỗi biểu tượng.
       PHANH: loai hợp lệ, 1–6 biểu tượng, không trùng."""
    ham = 'bieu_tuong_ghs'
    ds = [loai] if isinstance(loai, str) else list(loai or [])
    if not 1 <= len(ds) <= 6:
        _loi(ham, "cần 1–6 biểu tượng.")
    la = [d for d in ds if d not in _GHS_TEN]
    if la:
        _loi(ham, f"loai {la} không có (dùng: {', '.join(_GHS_TEN)}).")
    if len(set(ds)) != len(ds):
        _loi(ham, "biểu tượng bị trùng.")
    b = [r'\begin{tikzpicture}[line join=round]']
    for k, d in enumerate(ds):
        x = k * 2.9
        b.append(f"\\draw[red!85!black,line width=3pt,fill=white] ({x:.2f},1.05) -- ({x + 1.05:.2f},0) -- ({x:.2f},-1.05) -- ({x - 1.05:.2f},0) -- cycle;")
        b.append(_ghs_ve(d, x, 0.05))
        if ghi_ten:
            b.append(f"\\node[anchor=north,font=\\small,align=center,text width=2.7cm] at ({x:.2f},-1.2) {{{_GHS_TEN[d]}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  4. PHA LOÃNG ACID ĐẶC
# ═══════════════════════════════════════════════════════════════════
def pha_loang_acid(an_toan=True, acid='H2SO4 đặc', nhan=True, ten=None, out='hoa11_phaLoang', tra_bytes=False):
    """Pha loãng acid đặc. an_toan=True (ĐÚNG): rót TỪ TỪ acid (ống đong nghiêng) theo đũa thuỷ tinh
       vào cốc NƯỚC. an_toan=False (SAI): rót nước vào cốc acid đặc — vẽ dấu ✗ đỏ và tia bắn.
       acid: nhãn acid ('H2SO4 đặc'). nhan: ghi nhãn bộ phận (ống đong, đũa thuỷ tinh, cốc). ten: chú
       thích dưới hình."""
    ham = 'pha_loang_acid'
    if an_toan not in (True, False):
        _loi(ham, "an_toan phải True (đúng) hoặc False (sai).")
    A = _nhan(acid)
    b = [r'\begin{tikzpicture}[line join=round]']
    # cốc
    mau_coc = 'cyan!12' if an_toan else 'yellow!25'
    b.append(f"\\fill[{mau_coc}] (-0.95,-1.6) rectangle (0.95,-0.5);")
    b.append(r"\draw[thuytinh,line width=1.1pt] (-0.95,0.4) -- (-0.95,-1.6) -- (0.95,-1.6) -- (0.95,0.4);")
    # đũa thuỷ tinh (đúng) — dựng nghiêng vào cốc
    if an_toan:
        b.append(r"\draw[thuytinh,line width=2pt,line cap=round] (-0.25,-1.45) -- (0.35,1.25);")
    # ống đong nghiêng, miệng chạm đũa
    b.append(r"\begin{scope}[shift={(2.08,2.04)},rotate=118]")   # miệng ống (y=1.9) chúc xuống trái, chạm đũa
    b.append(r"\fill[%s] (-0.22,1.05) rectangle (0.22,1.85);" % ('yellow!25' if an_toan else 'cyan!12'))
    b.append(r"\draw[thuytinh,line width=1pt] (-0.22,1.9) -- (-0.22,0) -- (0.22,0) -- (0.22,1.9);")
    b.append(r"\draw[thuytinh,line width=1pt] (-0.4,1.9) -- (0.4,1.9);")
    for t in (0.4, 0.7, 1.0, 1.3, 1.6):
        b.append(f"\\draw[thuytinh] (-0.22,{t}) -- (-0.08,{t});")
    b.append(r"\end{scope}")
    # dòng chảy
    if an_toan:
        b.append(r"\draw[yellow!60!orange,line width=1.4pt] (0.38,1.12) -- (-0.18,-1.2);")
    else:
        b.append(r"\draw[cyan!60!black,line width=1.4pt] (0.38,1.12) .. controls (0.25,0.4) .. (0.15,-0.5);")
        for a in (60, 90, 120, 150, 30):
            b.append(f"\\draw[orange!80!red,line width=1pt] ({0.15 + 0.25 * math.cos(math.radians(a)):.2f},{-0.45 + 0.25 * math.sin(math.radians(a)):.2f}) -- ({0.15 + 0.55 * math.cos(math.radians(a)):.2f},{-0.45 + 0.55 * math.sin(math.radians(a)):.2f});")
        b.append(r"\draw[red,line width=3pt] (1.3,0.3) -- (2.0,-0.4) (1.3,-0.4) -- (2.0,0.3);")
    if nhan:
        b.append(f"\\draw[thin] (1.75,1.9) -- (2.3,2.3) node[anchor=west,font=\\small] {{{('ống đong chứa ' + A) if an_toan else 'ống đong chứa nước'}}};")
        if an_toan:
            b.append(r"\draw[thin] (0.15,0.4) -- (-1.4,0.9) node[anchor=east,font=\small] {đũa thuỷ tinh};")
        b.append(f"\\draw[thin] (0.95,-1.1) -- (1.4,-1.1) node[anchor=west,font=\\small] {{{'cốc nước' if an_toan else 'cốc chứa ' + A}}};")
    y = -1.95
    if ten:
        b.append(f"\\node[anchor=north,font=\\small,align=center] at (0.3,{y}) {{{_nhan(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  5. 40t — PHÂN TỬ S8 (vòng vương miện) · TINH THỂ SULFUR
# ═══════════════════════════════════════════════════════════════════
def phan_tu_S8(ghi_nhan=True, ten=None, out='hoa11_S8', tra_bytes=False):
    """40t. Phân tử S8: vòng 8 nguyên tử S hình vương miện (4 nguyên tử nhô lên, 4 nguyên tử hạ xuống
       xen kẽ), vẽ phối cảnh — liên kết phía sau nhạt hơn. ghi_nhan: chữ S trên mỗi quả cầu.
       ten: chú thích dưới hình (vd 'Phân tử S8'). Không tham số toạ độ."""
    ham = 'phan_tu_S8'
    b = [r'\begin{tikzpicture}[line join=round]']
    P = []
    for k in range(8):
        a = math.radians(90 + 45 * k)
        P.append((1.7 * math.cos(a), 0.55 * math.sin(a) + (0.38 if k % 2 == 0 else -0.38), math.sin(a)))
    lk = [(k, (k + 1) % 8) for k in range(8)]
    for sau in (True, False):          # liên kết phía sau trước, phía trước sau
        for i, j in lk:
            if ((P[i][2] + P[j][2]) / 2 > 0) == sau:
                mau = 'black!40' if sau else 'black'
                b.append(f"\\draw[{mau},line width={1.6 if sau else 2.2}pt] ({P[i][0]:.3f},{P[i][1]:.3f}) -- ({P[j][0]:.3f},{P[j][1]:.3f});")
    for k in sorted(range(8), key=lambda k: -P[k][2]):   # cầu phía sau vẽ trước
        x, y, z = P[k]
        r = 0.26 if z <= 0 else 0.22
        b.append(f"\\shade[ball color=yellow!{80 if z <= 0 else 55}!orange] ({x:.3f},{y:.3f}) circle ({r});")
        if ghi_nhan:
            b.append(f"\\node[font=\\footnotesize] at ({x:.3f},{y:.3f}) {{S}};")
    if ten:
        b.append(f"\\node[anchor=north,font=\\small] at (0,-1.25) {{{_nhan(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


def _tt_ta_phuong(x0):
    T, D = (x0, 1.35), (x0, -1.35)
    E = [(x0 - 0.95, 0.05), (x0 - 0.3, -0.28), (x0 + 0.95, -0.05), (x0 + 0.3, 0.28)]   # vòng xích đạo (E[3] phía sau)
    f = lambda pts: ' -- '.join(f'({p[0]:.2f},{p[1]:.2f})' for p in pts) + ' -- cycle'
    b = [f"\\draw[black!35,dashed,thin] {f([T, E[3], D])};",
         f"\\draw[black!35,dashed,thin] ({E[0][0]:.2f},{E[0][1]:.2f}) -- ({E[3][0]:.2f},{E[3][1]:.2f}) -- ({E[2][0]:.2f},{E[2][1]:.2f});"]
    for pts, m in (([T, E[0], E[1]], 'yellow!75'), ([T, E[1], E[2]], 'yellow!45'),
                   ([D, E[0], E[1]], 'yellow!80!orange'), ([D, E[1], E[2]], 'yellow!60!orange')):
        b.append(f"\\filldraw[draw=orange!60!black,line width=0.7pt,fill={m},fill opacity=0.92] {f(pts)};")
    return b


def _tt_don_ta(x0):
    b = []
    for (dx, dy, g, L) in ((0.0, 0.0, 35, 2.4), (0.15, -0.1, -20, 2.1), (-0.2, 0.15, 75, 1.9), (0.3, 0.2, 10, 1.6)):
        b.append(f"\\begin{{scope}}[shift={{({x0 + dx:.2f},{dy:.2f})}},rotate={g}]")
        h, w = L / 2, 0.13
        b.append(f"\\filldraw[draw=orange!60!black,line width=0.6pt,fill=yellow!60] ({-h:.2f},0) -- ({-h + 0.15:.2f},{w:.2f}) -- ({h - 0.15:.2f},{w:.2f}) "
                 f"-- ({h:.2f},0) -- ({h - 0.15:.2f},{-w:.2f}) -- ({-h + 0.15:.2f},{-w:.2f}) -- cycle;")
        b.append(f"\\draw[orange!60!black,line width=0.3pt] ({-h + 0.15:.2f},0) -- ({h - 0.15:.2f},0);")
        b.append(r"\end{scope}")
    return b


def tinh_the_sulfur(dang='ca_hai', ghi_ten=True, out='hoa11_tinhTheS', tra_bytes=False):
    """40t. Hình dạng tinh thể sulfur (minh hoạ, không theo tỉ lệ): dang='ta_phuong' (S tà phương —
       khối tám mặt thoi, bền ở nhiệt độ thường) | 'don_ta' (S đơn tà — tinh thể hình kim) | 'ca_hai'
       (đặt cạnh nhau để so sánh). ghi_ten: tên dưới mỗi hình."""
    ham = 'tinh_the_sulfur'
    if dang not in ('ta_phuong', 'don_ta', 'ca_hai'):
        _loi(ham, "dang phải 'ta_phuong'|'don_ta'|'ca_hai'.")
    ds = ['ta_phuong', 'don_ta'] if dang == 'ca_hai' else [dang]
    ten = {'ta_phuong': 'Sulfur tà phương', 'don_ta': 'Sulfur đơn tà'}
    b = [r'\begin{tikzpicture}[line join=round]']
    for k, d in enumerate(ds):
        x0 = k * 3.6
        b += _tt_ta_phuong(x0) if d == 'ta_phuong' else _tt_don_ta(x0)
        if ghi_ten:
            b.append(f"\\node[anchor=north,font=\\small] at ({x0:.2f},-1.55) {{{ten[d]}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)
