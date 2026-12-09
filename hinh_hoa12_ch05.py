#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa12_ch05.py — Hóa học 12 (KNTT) Chương 5. Pin điện và điện phân (dùng lại CH06, CH07)
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • dien_cuc            : cốc dung dịch + thanh kim loại (cặp Mⁿ⁺/M); nhiều điện cực xếp ngang a), b)…
#     • dien_cuc_hydrogen   : điện cực hydrogen chuẩn (ống dẫn H₂ 1 bar, lá Pt, dung dịch acid 1 M)
#     • pin_galvani         : pin hai cốc + cầu muối / một bình + màng ngăn xốp; vôn kế hoặc bóng đèn;
#                             máy TỰ xác định anode (−) / cathode (+) theo E° Bảng 15.1 và TỰ tính E°pin
#     • day_dien_hoa        : dãy điện hoá 2 hàng (dạng oxi hoá / dạng khử) + 2 mũi tên chiều tính chất
#     • quy_tac_alpha       : hai cặp oxi hoá – khử + đường cong α
#     • pin_chanh           : pin chanh (1 quả hoặc 2 quả mắc nối tiếp) + vôn kế
#     • binh_dien_phan      : bình điện phân — 'nong_chay' | 'chu_U' | 'coc_nap' | 'ma_dien' | 'mang_ngan'
#                             ('mang_ngan' = thùng chlorine – kiềm, Hóa 12 CH07 B24)
#     • thung_dien_phan_Al2O3 : thùng điện phân aluminium oxide nóng chảy (cryolite)
#   Hạ tầng: hinh_hoa11_chung._xuat / _nhan / _loi / _so (XeLaTeX, chữ tiếng Việt in thẳng).
#   [40u ĐỀ XUẤT · nối 40t d1b4340] Ông Bụt (Hóa THPT) 2026-12-09.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / module khác.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _nhan, _loi, _so

LOP_MODULE = [12]
CUA_RENDER = {'dien_cuc', 'dien_cuc_hydrogen', 'pin_galvani', 'day_dien_hoa', 'quy_tac_alpha',
              'pin_chanh', 'binh_dien_phan', 'thung_dien_phan_Al2O3'}

# ── Bảng 15.1 SGK (E°, V) — cặp Mⁿ⁺/M ───────────────────────────────
E0 = {'Li': -3.040, 'K': -2.924, 'Ba': -2.92, 'Ca': -2.84, 'Na': -2.713, 'Mg': -2.356, 'Al': -1.676,
      'Zn': -0.762, 'Cr': -0.74, 'Fe': -0.44, 'Cd': -0.403, 'Ni': -0.257, 'Sn': -0.137, 'Pb': -0.126,
      'H2': 0.000, 'Cu': 0.340, 'Ag': 0.799, 'Hg': 0.853, 'Au': 1.52}
ION = {'Li': 'Li⁺', 'K': 'K⁺', 'Ba': 'Ba²⁺', 'Ca': 'Ca²⁺', 'Na': 'Na⁺', 'Mg': 'Mg²⁺', 'Al': 'Al³⁺',
       'Zn': 'Zn²⁺', 'Cr': 'Cr³⁺', 'Fe': 'Fe²⁺', 'Cd': 'Cd²⁺', 'Ni': 'Ni²⁺', 'Sn': 'Sn²⁺', 'Pb': 'Pb²⁺',
       'H2': '2H⁺', 'Cu': 'Cu²⁺', 'Ag': 'Ag⁺', 'Hg': 'Hg²⁺', 'Au': 'Au³⁺'}
DAY_SGK = ['K', 'Ca', 'Na', 'Mg', 'Al', 'Zn', 'Fe', 'Ni', 'Sn', 'Pb', 'H2', 'Cu', 'Ag', 'Au']   # SGK tr.71

# màu thanh điện cực (TikZ)
_MAU_KL = {'Zn': 'gray!55', 'Cu': 'kl_cu', 'Ag': 'gray!30', 'Fe': 'gray!75!black', 'Pt': 'gray!35',
           'C': 'black!80', 'Al': 'gray!35', 'Mg': 'gray!40', 'Ni': 'gray!50', 'Pb': 'gray!65',
           'Sn': 'gray!45', 'Au': 'kl_au', 'Cr': 'gray!45', 'Cd': 'gray!50', 'Hg': 'gray!30'}
# màu dung dịch / chất lỏng
MAU_DD = {'khong_mau': 'dd_kmau', 'xanh': 'dd_xanh', 'xanh_nhat': 'dd_xnhat', 'vang': 'dd_vang',
          'luc_nhat': 'dd_luc', 'cam_nhat': 'dd_cam', 'xam': 'dd_xam'}
_DINH_MAU = (r'\definecolor{kl_cu}{RGB}{196,108,58}\definecolor{kl_au}{RGB}{222,182,48}'
             r'\definecolor{dd_kmau}{RGB}{226,240,250}\definecolor{dd_xanh}{RGB}{96,170,228}'
             r'\definecolor{dd_xnhat}{RGB}{168,212,240}\definecolor{dd_vang}{RGB}{250,228,120}'
             r'\definecolor{dd_luc}{RGB}{200,234,196}\definecolor{dd_cam}{RGB}{250,196,130}'
             r'\definecolor{dd_xam}{RGB}{200,200,200}\definecolor{lop_do}{RGB}{190,70,40}')


def _kl_goc(s):
    """'Zn' / 'Zn(s)' / 'thanh kẽm' → 'Zn' nếu nhận ra, ngược lại None."""
    t = str(s).split('(')[0].strip()
    return t if t in _MAU_KL or t in E0 else None


def _mau_tu_dd(dd):
    s = str(dd)
    if any(k in s for k in ('CuSO', 'CuCl', 'Cu(NO', 'Cu²⁺', 'Cu2+')):
        return 'xanh'
    if any(k in s for k in ('FeCl₃', 'FeCl3', 'Fe₂(SO₄)₃', 'Fe2(SO4)3', 'Fe³⁺')):
        return 'vang'
    if any(k in s for k in ('FeSO', 'FeCl₂', 'FeCl2', 'Fe²⁺')):
        return 'luc_nhat'
    return 'khong_mau'


def _mau(ten, ham):
    if ten is None:
        return None
    if ten not in MAU_DD:
        _loi(ham, f"màu dung dịch '{ten}' không hợp lệ — chọn: {', '.join(MAU_DD)}.")
    return MAU_DD[ten]


# ── hình cơ sở ───────────────────────────────────────────────────────
def _coc(x, y, w, h, mau, muc):
    """Cốc thuỷ tinh đáy (x,y), rộng w, cao h; chất lỏng tới muc (phần của h)."""
    r = 0.18
    b = []
    if mau:
        b.append(f"\\fill[{mau}] ({x + 0.04:.2f},{y + 0.04:.2f}) [rounded corners={r - 0.03:.2f}cm] -- ({x + 0.04:.2f},{y + h * muc:.2f}) -- "
                 f"({x + w - 0.04:.2f},{y + h * muc:.2f}) [rounded corners={r - 0.03:.2f}cm] -- ({x + w - 0.04:.2f},{y + 0.04:.2f}) -- cycle;")
        b.append(f"\\draw[{mau}!60!black,line width=0.4pt] ({x + 0.04:.2f},{y + h * muc:.2f}) -- ({x + w - 0.04:.2f},{y + h * muc:.2f});")
    b.append(f"\\draw[thuytinh,line width=1.1pt,rounded corners={r:.2f}cm] ({x - 0.06:.2f},{y + h + 0.05:.2f}) -- ({x:.2f},{y + h:.2f}) -- ({x:.2f},{y:.2f}) -- "
             f"({x + w:.2f},{y:.2f}) -- ({x + w:.2f},{y + h:.2f}) -- ({x + w + 0.06:.2f},{y + h + 0.05:.2f});")
    return ''.join(b)


def _thanh(xc, y0, y1, kl, w=0.32, lop_bam=None, y_muc=None):
    """Thanh điện cực tâm xc, từ y0 (đáy) lên y1. lop_bam: màu lớp bám phần ngập (≤ y_muc)."""
    mau = _MAU_KL.get(kl, 'gray!55')
    s = (f"\\fill[{mau}] ({xc - w / 2:.2f},{y0:.2f}) rectangle ({xc + w / 2:.2f},{y1:.2f});"
         f"\\fill[white,opacity=0.35] ({xc - w / 2 + 0.04:.2f},{y0:.2f}) rectangle ({xc - w / 2 + 0.10:.2f},{y1:.2f});"
         f"\\draw[black!70,line width=0.5pt] ({xc - w / 2:.2f},{y0:.2f}) rectangle ({xc + w / 2:.2f},{y1:.2f});")
    if lop_bam and y_muc is not None:
        s += (f"\\fill[{lop_bam}] ({xc - w / 2 - 0.05:.2f},{y0 - 0.04:.2f}) rectangle ({xc + w / 2 + 0.05:.2f},{y_muc - 0.05:.2f});"
              f"\\draw[{lop_bam}!70!black,line width=0.4pt] ({xc - w / 2 - 0.05:.2f},{y0 - 0.04:.2f}) rectangle ({xc + w / 2 + 0.05:.2f},{y_muc - 0.05:.2f});")
    return s


def _bot_khi(xc, y0, y1, n=6, lech=0.32, seed=1):
    s = ''
    for k in range(n):
        t = (k + 0.5) / n
        x = xc + (lech if k % 2 else -lech) * (0.7 + 0.3 * ((k * 7 + seed) % 3) / 2)
        y = y0 + t * (y1 - y0)
        r = 0.05 + 0.025 * ((k + seed) % 3)
        s += f"\\draw[black!60,fill=white,line width=0.4pt] ({x:.2f},{y:.2f}) circle ({r:.3f});"
    return s


def _von_ke(xc, yc, so):
    so = '?' if so is None else str(so)
    return (f"\\draw[line width=0.8pt,fill=gray!15,rounded corners=2pt] ({xc - 0.85:.2f},{yc - 0.62:.2f}) rectangle ({xc + 0.85:.2f},{yc + 0.62:.2f});"
            f"\\draw[fill=white] ({xc - 0.62:.2f},{yc + 0.02:.2f}) rectangle ({xc + 0.62:.2f},{yc + 0.48:.2f});"
            f"\\node[font=\\small\\bfseries] at ({xc:.2f},{yc + 0.25:.2f}) {{{_so_txt(so)}}};"
            f"\\draw[line width=0.6pt] ({xc:.2f},{yc - 0.28:.2f}) circle (0.2);"
            f"\\node[font=\\scriptsize] at ({xc + 0.45:.2f},{yc - 0.28:.2f}) {{V}};"
            f"\\fill[black] ({xc - 0.5:.2f},{yc - 0.5:.2f}) circle (0.05);\\fill[red!70!black] ({xc + 0.5:.2f},{yc - 0.5:.2f}) circle (0.05);")


def _so_txt(so):
    s = str(so)
    return s.replace('.', '{,}') if s.replace('.', '').replace('-', '').isdigit() else s.replace(',', '{,}')


def _den(xc, yc):
    s = (f"\\draw[line width=0.8pt,fill=yellow!30] ({xc:.2f},{yc + 0.12:.2f}) circle (0.36);"
         f"\\draw[line width=0.6pt] ({xc - 0.14:.2f},{yc - 0.2:.2f}) -- ({xc - 0.08:.2f},{yc + 0.12:.2f}) -- ({xc - 0.02:.2f},{yc + 0.02:.2f}) -- "
         f"({xc + 0.04:.2f},{yc + 0.18:.2f}) -- ({xc + 0.08:.2f},{yc + 0.12:.2f}) -- ({xc + 0.14:.2f},{yc - 0.2:.2f});"
         f"\\fill[gray!60] ({xc - 0.2:.2f},{yc - 0.42:.2f}) rectangle ({xc + 0.2:.2f},{yc - 0.2:.2f});")
    for a in (30, 60, 90, 120, 150):
        c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
        s += f"\\draw[orange,line width=0.7pt] ({xc + 0.48 * c:.2f},{yc + 0.12 + 0.48 * sn:.2f}) -- ({xc + 0.68 * c:.2f},{yc + 0.12 + 0.68 * sn:.2f});"
    return s


def _nguon(xc, yc, trai='+'):
    """Nguồn điện một chiều (kí hiệu pin dài/ngắn). trai: dấu ở cực bên trái."""
    phai = '−' if trai == '+' else '+'
    xl, xs = (xc - 0.08, xc + 0.08)
    s = (f"\\draw[line width=1.4pt] ({xl:.2f},{yc - 0.32:.2f}) -- ({xl:.2f},{yc + 0.32:.2f});"
         f"\\draw[line width=2.6pt] ({xs:.2f},{yc - 0.17:.2f}) -- ({xs:.2f},{yc + 0.17:.2f});")
    if trai == '−':
        s = (f"\\draw[line width=2.6pt] ({xl:.2f},{yc - 0.17:.2f}) -- ({xl:.2f},{yc + 0.17:.2f});"
             f"\\draw[line width=1.4pt] ({xs:.2f},{yc - 0.32:.2f}) -- ({xs:.2f},{yc + 0.32:.2f});")
    s += (f"\\node[font=\\small\\bfseries] at ({xc - 0.38:.2f},{yc + 0.38:.2f}) {{{_dau_tex(trai)}}};"
          f"\\node[font=\\small\\bfseries] at ({xc + 0.38:.2f},{yc + 0.38:.2f}) {{{_dau_tex(phai)}}};")
    return s


def _dau_tex(d):
    return '$+$' if d == '+' else '$-$'


def _day(pts, rong=0.9):
    return f"\\draw[line width={rong}pt,red!60!black] " + ' -- '.join(f"({x:.2f},{y:.2f})" for x, y in pts) + ';'


def _mui_ten_e(x0, y0, x1, y1, chu=r'e$^{-}$'):
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    return (f"\\draw[-{{Stealth[length=6pt]}},line width=1pt,blue!70!black] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f});"
            f"\\node[font=\\small,text=blue!70!black,anchor=south] at ({xm:.2f},{ym + 0.04:.2f}) {{{chu}}};")


# ═══════════════════════════════════════════════════════════════════
#  1. ĐIỆN CỰC
# ═══════════════════════════════════════════════════════════════════
def dien_cuc(dien_cuc, mau_dd=None, lop_bam=None, nhan=True, chu_thich=True, out='hoa12_dienCuc', tra_bytes=False):
    """Một hoặc nhiều điện cực (cốc dung dịch + thanh kim loại) xếp ngang.
       dien_cuc: ('Zn','ZnSO₄ 1 M') hoặc list các tuple đó (≤ 4) — chú thích a), b)… dưới cốc khi ≥ 2.
       mau_dd: None (máy tự đoán: muối Cu²⁺ 'xanh', Fe³⁺ 'vang', Fe²⁺ 'luc_nhat', còn lại 'khong_mau')
       hoặc tên màu / list màu. lop_bam: None | 'do' (Cu bám đỏ phần ngập — Zn nhúng CuSO₄) | list.
       nhan=True: ghi tên kim loại cạnh thanh, tên dung dịch cạnh cốc.
       PHANH: kim loại phải có trong bảng màu điện cực; ≤ 4 điện cực; dài các list phải khớp."""
    ham = 'dien_cuc'
    ds = [dien_cuc] if isinstance(dien_cuc, tuple) else list(dien_cuc)
    if not ds or len(ds) > 4 or any(not isinstance(d, tuple) or len(d) != 2 for d in ds):
        _loi(ham, "dien_cuc là tuple (kim loại, dung dịch) hoặc list 1–4 tuple như vậy.")
    mds = mau_dd if isinstance(mau_dd, list) else [mau_dd] * len(ds)
    lbs = lop_bam if isinstance(lop_bam, list) else [lop_bam] * len(ds)
    if len(mds) != len(ds) or len(lbs) != len(ds):
        _loi(ham, "mau_dd / lop_bam dạng list phải cùng số phần tử với dien_cuc.")
    b = [r'\begin{tikzpicture}[line join=round]', _DINH_MAU]
    for k, (kl, dd) in enumerate(ds):
        g = _kl_goc(kl)
        if g is None:
            _loi(ham, f"kim loại '{kl}' chưa có trong bảng màu điện cực ({', '.join(_MAU_KL)}).")
        if lbs[k] not in (None, 'do'):
            _loi(ham, "lop_bam chỉ None | 'do'.")
        x0 = k * 3.6
        mau = _mau(mds[k] or _mau_tu_dd(dd), ham)
        b.append(_coc(x0, 0, 2.2, 2.4, mau, 0.72))
        b.append(_thanh(x0 + 1.1, 0.45, 3.2, g, lop_bam='lop_do' if lbs[k] == 'do' else None, y_muc=2.4 * 0.72))
        if nhan:
            b.append(f"\\node[font=\\small,anchor=south] at ({x0 + 1.1:.2f},3.22) {{{_nhan(kl)}}};")
            b.append(f"\\node[font=\\small,anchor=west,align=left] at ({x0 + 2.3:.2f},1.2) {{{_nhan_dd(dd)}}};")
        if chu_thich and len(ds) > 1:
            b.append(f"\\node[font=\\small\\itshape] at ({x0 + 1.1:.2f},-0.4) {{{'abcd'[k]})}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


def _nhan_dd(dd):
    """'CuSO₄ 1 M' → 'CuSO₄\\\\1 M' (tách nồng độ xuống dòng)."""
    s = str(dd)
    for tach in (' 1 M', ' 0,1 M', ' 1M'):
        if s.endswith(tach):
            return _nhan(s[: -len(tach)]) + r'\\' + tach.strip()
    return _nhan(s)


# ═══════════════════════════════════════════════════════════════════
#  2. ĐIỆN CỰC HYDROGEN CHUẨN
# ═══════════════════════════════════════════════════════════════════
def _khoi_hydrogen(x0, y0, nhan=True, dd='dung dịch acid, [H⁺] = 1 M', ben='trai', ap='H₂ (1 bar)'):
    """Cốc acid tại (x0,y0) rộng 2,4 cao 2,6; ống thuỷ tinh tâm x0+1,2. Trả (tikz, (x_day, y_day_tren))."""
    b = [_coc(x0, y0, 2.4, 2.6, 'dd_kmau', 0.72)]
    xc = x0 + 1.2
    # ống thuỷ tinh hở đáy
    b.append(f"\\fill[white,opacity=0.55] ({xc - 0.32:.2f},{y0 + 0.5:.2f}) rectangle ({xc + 0.32:.2f},{y0 + 3.3:.2f});")
    b.append(f"\\draw[thuytinh,line width=0.9pt] ({xc - 0.32:.2f},{y0 + 0.5:.2f}) -- ({xc - 0.32:.2f},{y0 + 3.3:.2f}) -- ({xc + 0.32:.2f},{y0 + 3.3:.2f}) -- ({xc + 0.32:.2f},{y0 + 0.5:.2f});")
    # nhánh dẫn H2 vào
    sx = -1 if ben == 'trai' else 1
    xn = xc + sx * 0.32
    b.append(f"\\draw[thuytinh,line width=0.9pt] ({xn:.2f},{y0 + 2.75:.2f}) -- ({xn + sx * 0.75:.2f},{y0 + 2.75:.2f});"
             f"\\draw[thuytinh,line width=0.9pt] ({xn:.2f},{y0 + 2.95:.2f}) -- ({xn + sx * 0.75:.2f},{y0 + 2.95:.2f});")
    b.append(f"\\draw[-{{Stealth[length=5pt]}},line width=0.9pt] ({xn + sx * 1.25:.2f},{y0 + 2.85:.2f}) -- ({xn + sx * 0.4:.2f},{y0 + 2.85:.2f});")
    if nhan:
        b.append(f"\\node[font=\\small,anchor={'east' if sx < 0 else 'west'}] at ({xn + sx * 1.28:.2f},{y0 + 2.85:.2f}) {{{_nhan(ap)}}};")
    # dây Pt + lá Pt (muội)
    b.append(f"\\draw[gray!60!black,line width=0.8pt] ({xc:.2f},{y0 + 3.75:.2f}) -- ({xc:.2f},{y0 + 0.62:.2f});")
    b.append(f"\\fill[black!75] ({xc - 0.22:.2f},{y0 + 0.28:.2f}) rectangle ({xc + 0.22:.2f},{y0 + 0.62:.2f});")
    b.append(_bot_khi(xc, y0 + 0.75, y0 + 1.7, n=4, lech=0.13, seed=2))
    b.append(_bot_khi(xc + 0.45, y0 + 0.4, y0 + 1.3, n=2, lech=0.06, seed=3))
    if nhan:
        b.append(f"\\node[font=\\scriptsize,anchor={'west' if sx < 0 else 'east'}] at ({xc + (-sx) * 0.4:.2f},{y0 + 0.36:.2f}) {{lá Pt}};")
        b.append(f"\\node[font=\\scriptsize,align=center,text width=2.6cm] at ({xc:.2f},{y0 - 0.45:.2f}) {{{_nhan(dd)}}};")
    return ''.join(b), (xc, y0 + 3.75)


def dien_cuc_hydrogen(nhan=True, out='hoa12_dienCucH2', tra_bytes=False):
    """Điện cực hydrogen chuẩn (SGK Hình 15.4): ống thuỷ tinh có nhánh dẫn 'H₂ (1 bar)', lá Pt phủ muội
       ở đáy ống, bọt khí, cốc 'dung dịch acid, [H⁺] = 1 M'."""
    t, _ = _khoi_hydrogen(0, 0, nhan=nhan)
    body = r'\begin{tikzpicture}[line join=round]' + _DINH_MAU + t + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham='dien_cuc_hydrogen')


# ═══════════════════════════════════════════════════════════════════
#  3. PIN GALVANI
# ═══════════════════════════════════════════════════════════════════
def _doc_cuc(v, ham, ten):
    """('Zn','ZnSO₄ 1 M') | 'H2' | ('H2','HCl 1 M') → (khoá E°, kim loại vẽ, dung dịch)."""
    if v == 'H2' or (isinstance(v, tuple) and v and v[0] in ('H2', 'H₂')):
        dd = v[1] if isinstance(v, tuple) and len(v) > 1 else 'dung dịch acid, [H⁺] = 1 M'
        return 'H2', 'H2', dd
    if not isinstance(v, tuple) or len(v) != 2:
        _loi(ham, f"{ten} phải là (kim loại, dung dịch) hoặc 'H2'.")
    return _kl_goc(v[0]), v[0], v[1]


def pin_galvani(trai=('Zn', 'ZnSO₄ 1 M'), phai=('Cu', 'CuSO₄ 1 M'), noi='cau_muoi', thiet_bi='von_ke',
                so_chi=None, chieu_e=True, ion_cau_muoi=('NO₃⁻', 'K⁺'), nhan_cuc=True, nhan_chu=None,
                mau_dd=None, nhan_cau_muoi=None, out='hoa12_pinGalvani', tra_bytes=False):
    """Pin Galvani hai điện cực.
       trai / phai: (kim loại, dung dịch) hoặc 'H2' / ('H2', 'HCl 1 M') → điện cực hydrogen chuẩn.
       noi: 'cau_muoi' (hai cốc + cầu muối chữ U ngược) | 'mang_ngan' (một bình, màng ngăn xốp nét chấm giữa).
       thiet_bi: 'von_ke' | 'den' (bóng đèn sáng) | None (chỉ dây nối).
       so_chi: chuỗi hiện trên vôn kế; None → máy TỰ tính E°pin = E°cathode − E°anode từ Bảng 15.1
       (3 chữ số thập phân, dấu phẩy); '?' → để HS tính.
       chieu_e=True: mũi tên e⁻ trên dây từ anode sang cathode. ion_cau_muoi=(anion, cation): mũi tên anion
       về phía anode, cation về phía cathode (chỉ khi noi='cau_muoi'; None = không vẽ).
       nhan_cuc=True: ghi 'Anode (−)' / 'Cathode (+)' dưới cốc — máy TỰ xác định anode = cặp E° nhỏ hơn.
       nhan_chu=('A','B','C','D','E'): đề bài giấu chất — thanh trái, dd trái, cầu muối, dd phải, thanh phải
       (khi đó không ghi chất, không ghi cực, không mũi tên e⁻/ion; so_chi mặc định '?').
       PHANH: kim loại ngoài Bảng 15.1 khi cần xác định cực; hai cặp trùng; so_chi số khác E° tính được
       > 0,005 V (trừ khi nhan_chu)."""
    ham = 'pin_galvani'
    if noi not in ('cau_muoi', 'mang_ngan'):
        _loi(ham, "noi phải 'cau_muoi' | 'mang_ngan'.")
    if thiet_bi not in ('von_ke', 'den', None):
        _loi(ham, "thiet_bi phải 'von_ke' | 'den' | None.")
    kt, vt, dt = _doc_cuc(trai, ham, 'trai')
    kp, vp, dp = _doc_cuc(phai, ham, 'phai')
    an = (nhan_chu is not None)
    if an and (not isinstance(nhan_chu, (tuple, list)) or len(nhan_chu) != 5):
        _loi(ham, "nhan_chu phải gồm đúng 5 chữ: thanh trái, dd trái, cầu muối, dd phải, thanh phải.")
    if noi == 'mang_ngan' and ('H2' in (kt, kp)):
        _loi(ham, "điện cực hydrogen chỉ vẽ với noi='cau_muoi'.")
    biet = kt in E0 and kp in E0
    if not an and (nhan_cuc or chieu_e or so_chi is None) and not biet:
        _loi(ham, "cần kim loại có trong Bảng 15.1 để xác định anode/cathode và E°pin "
                  "(hoặc tắt nhan_cuc, chieu_e và cho so_chi).")
    if biet and kt == kp:
        _loi(ham, "hai điện cực cùng một cặp oxi hoá – khử — không thành pin.")
    anode_trai = biet and E0[kt] < E0[kp]
    if biet:
        Epin = abs(E0[kp] - E0[kt])
    if so_chi is None:
        so_chi = '?' if an else (f"{Epin:.3f}".replace('.', ',') if biet else '?')
    elif biet and not an and so_chi != '?':
        try:
            v = float(str(so_chi).replace(',', '.'))
        except ValueError:
            _loi(ham, "so_chi phải là số (dấu phẩy) hoặc '?'.")
        if abs(v - Epin) > 0.005:
            _loi(ham, f"so_chi {so_chi} lệch E°pin theo Bảng 15.1 ({Epin:.3f} V).".replace('.', ','))
    md = mau_dd if isinstance(mau_dd, (list, tuple)) else (mau_dd, mau_dd)
    b = [r'\begin{tikzpicture}[line join=round]', _DINH_MAU]
    W, H, MUC = 2.4, 2.6, 0.72
    yl = H * MUC
    # ── bình / cốc
    if noi == 'cau_muoi':
        XL, XR = 0.0, 5.0
        if kt == 'H2':
            t, (xtl, ytl) = _khoi_hydrogen(XL, 0, nhan=not an, dd=dt, ben='trai')
            b.append(t)
        else:
            b.append(_coc(XL, 0, W, H, _mau(md[0] or _mau_tu_dd(dt), ham), MUC))
            xtl, ytl = XL + 0.85, 3.45
            b.append(_thanh(xtl, 0.45, ytl, vt if _kl_goc(vt) else 'Zn'))
        if kp == 'H2':
            t, (xtr, ytr) = _khoi_hydrogen(XR, 0, nhan=not an, dd=dp, ben='phai')
            b.append(t)
        else:
            b.append(_coc(XR, 0, W, H, _mau(md[1] or _mau_tu_dd(dp), ham), MUC))
            xtr, ytr = XR + W - 0.85, 3.45
            b.append(_thanh(xtr, 0.45, ytr, vp if _kl_goc(vp) else 'Cu'))
        # cầu muối chữ U ngược
        xa, xb, yd, yt, wt = XL + W - 0.55, XR + 0.55, 0.95, 3.05, 0.36
        b.append(f"\\fill[white] ({xa - wt / 2:.2f},{yd:.2f}) -- ({xa - wt / 2:.2f},{yt + wt / 2:.2f}) -- ({xb + wt / 2:.2f},{yt + wt / 2:.2f}) -- "
                 f"({xb + wt / 2:.2f},{yd:.2f}) -- ({xb - wt / 2:.2f},{yd:.2f}) -- ({xb - wt / 2:.2f},{yt - wt / 2:.2f}) -- ({xa + wt / 2:.2f},{yt - wt / 2:.2f}) -- ({xa + wt / 2:.2f},{yd:.2f}) -- cycle;")
        b.append(f"\\fill[gray!12] ({xa - wt / 2 + 0.05:.2f},{yd + 0.05:.2f}) -- ({xa - wt / 2 + 0.05:.2f},{yt + wt / 2 - 0.05:.2f}) -- ({xb + wt / 2 - 0.05:.2f},{yt + wt / 2 - 0.05:.2f}) -- "
                 f"({xb + wt / 2 - 0.05:.2f},{yd + 0.05:.2f}) -- ({xb - wt / 2 + 0.05:.2f},{yd + 0.05:.2f}) -- ({xb - wt / 2 + 0.05:.2f},{yt - wt / 2 + 0.05:.2f}) -- "
                 f"({xa + wt / 2 - 0.05:.2f},{yt - wt / 2 + 0.05:.2f}) -- ({xa + wt / 2 - 0.05:.2f},{yd + 0.05:.2f}) -- cycle;")
        b.append(f"\\draw[thuytinh,line width=0.8pt] ({xa - wt / 2:.2f},{yd:.2f}) -- ({xa - wt / 2:.2f},{yt + wt / 2:.2f}) -- ({xb + wt / 2:.2f},{yt + wt / 2:.2f}) -- ({xb + wt / 2:.2f},{yd:.2f});"
                 f"\\draw[thuytinh,line width=0.8pt] ({xa + wt / 2:.2f},{yd:.2f}) -- ({xa + wt / 2:.2f},{yt - wt / 2:.2f}) -- ({xb - wt / 2:.2f},{yt - wt / 2:.2f}) -- ({xb - wt / 2:.2f},{yd:.2f});")
        xm = (xa + xb) / 2
        if an:
            b.append(f"\\node[font=\\small\\bfseries] at ({xm:.2f},{yt + 0.48:.2f}) {{{nhan_chu[2]}}};")
        else:
            b.append(f"\\node[font=\\scriptsize] at ({xm:.2f},{yt + 0.4:.2f}) {{{_nhan(nhan_cau_muoi) if nhan_cau_muoi else 'cầu muối'}}};")
            if ion_cau_muoi:
                anion, cation = ion_cau_muoi
                # anion về phía anode, cation về phía cathode
                if anode_trai:
                    b.append(f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] ({xa + 0.75:.2f},{yt:.2f}) -- ({xa + 0.05:.2f},{yt:.2f});"
                             f"\\node[font=\\scriptsize,anchor=north] at ({xa + 0.95:.2f},{yt - 0.22:.2f}) {{{_nhan(anion)}}};"
                             f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] ({xb - 0.75:.2f},{yt:.2f}) -- ({xb - 0.05:.2f},{yt:.2f});"
                             f"\\node[font=\\scriptsize,anchor=north] at ({xb - 0.95:.2f},{yt - 0.22:.2f}) {{{_nhan(cation)}}};")
                else:
                    b.append(f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] ({xa + 0.75:.2f},{yt:.2f}) -- ({xa + 0.05:.2f},{yt:.2f});"
                             f"\\node[font=\\scriptsize,anchor=north] at ({xa + 0.95:.2f},{yt - 0.22:.2f}) {{{_nhan(cation)}}};"
                             f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] ({xb - 0.75:.2f},{yt:.2f}) -- ({xb - 0.05:.2f},{yt:.2f});"
                             f"\\node[font=\\scriptsize,anchor=north] at ({xb - 0.95:.2f},{yt - 0.22:.2f}) {{{_nhan(anion)}}};")
        x_tb = xm
    else:  # màng ngăn — một bình
        WW = 5.6
        b.append(f"\\fill[{_mau(md[0] or _mau_tu_dd(dt), ham)}] (0.04,0.04) rectangle ({WW / 2:.2f},{yl:.2f});")
        b.append(f"\\fill[{_mau(md[1] or _mau_tu_dd(dp), ham)}] ({WW / 2:.2f},0.04) rectangle ({WW - 0.04:.2f},{yl:.2f});")
        b.append(f"\\draw[thuytinh,line width=1.1pt,rounded corners=0.18cm] (-0.06,{H + 0.05:.2f}) -- (0,{H:.2f}) -- (0,0) -- ({WW:.2f},0) -- ({WW:.2f},{H:.2f}) -- ({WW + 0.06:.2f},{H + 0.05:.2f});")
        b.append(f"\\draw[brown!60!black,line width=2.2pt,dotted] ({WW / 2:.2f},0.05) -- ({WW / 2:.2f},{H - 0.1:.2f});")
        if not an:
            b.append(f"\\node[font=\\scriptsize,anchor=south] at ({WW / 2:.2f},{H:.2f}) {{màng ngăn xốp}};")
        xtl, ytl, xtr, ytr = 1.2, 3.45, WW - 1.2, 3.45
        b.append(_thanh(xtl, 0.45, ytl, vt if _kl_goc(vt) else 'Zn'))
        b.append(_thanh(xtr, 0.45, ytr, vp if _kl_goc(vp) else 'Cu'))
        XL, XR, W = 0.0, WW / 2 + 0.2, WW / 2 - 0.2
        x_tb = WW / 2
    # ── dây + thiết bị
    yw = 4.75
    b.append(_day([(xtl, ytl), (xtl, yw), (x_tb - 0.85, yw)]))
    b.append(_day([(xtr, ytr), (xtr, yw), (x_tb + 0.85, yw)]))
    if thiet_bi == 'von_ke':
        b.append(_von_ke(x_tb, yw + 0.5, so_chi))
        b.append(f"\\fill[black] ({x_tb - 0.85:.2f},{yw:.2f}) circle (0.045);\\fill[black] ({x_tb + 0.85:.2f},{yw:.2f}) circle (0.045);")
    elif thiet_bi == 'den':
        b.append(_day([(x_tb - 0.85, yw), (x_tb - 0.2, yw), (x_tb - 0.2, yw - 0.05)]))
        b.append(_day([(x_tb + 0.85, yw), (x_tb + 0.2, yw), (x_tb + 0.2, yw - 0.05)]))
        b.append(_den(x_tb, yw + 0.4))
    else:
        b.append(_day([(x_tb - 0.85, yw), (x_tb + 0.85, yw)]))
    if chieu_e and biet and not an:
        if anode_trai:
            b.append(_mui_ten_e(xtl + 0.25, yw + 0.22, x_tb - 1.1, yw + 0.22))
            b.append(_mui_ten_e(x_tb + 1.1, yw + 0.22, xtr - 0.25, yw + 0.22))
        else:
            b.append(_mui_ten_e(xtr - 0.25, yw + 0.22, x_tb + 1.1, yw + 0.22))
            b.append(_mui_ten_e(x_tb - 1.1, yw + 0.22, xtl + 0.25, yw + 0.22))
    # ── nhãn chất
    if an:
        b.append(f"\\node[font=\\small\\bfseries,anchor=east] at ({xtl - 0.22:.2f},{ytl - 0.3:.2f}) {{{nhan_chu[0]}}};")
        b.append(f"\\node[font=\\small\\bfseries,anchor=west] at ({xtr + 0.22:.2f},{ytr - 0.3:.2f}) {{{nhan_chu[4]}}};")
        b.append(f"\\node[font=\\small\\bfseries] at ({XL + 1.35:.2f},0.5) {{{nhan_chu[1]}}};")
        b.append(f"\\node[font=\\small\\bfseries] at ({XR + 1.05:.2f},0.5) {{{nhan_chu[3]}}};")
    else:
        if kt != 'H2':
            b.append(f"\\node[font=\\small,anchor=east] at ({xtl - 0.22:.2f},{ytl - 0.3:.2f}) {{{_nhan(vt)}}};")
            b.append(f"\\node[font=\\scriptsize,align=right,anchor=east] at ({XL - 0.12:.2f},1.2) {{{_nhan_dd(dt)}}};")
        if kp != 'H2':
            b.append(f"\\node[font=\\small,anchor=west] at ({xtr + 0.22:.2f},{ytr - 0.3:.2f}) {{{_nhan(vp)}}};")
            b.append(f"\\node[font=\\scriptsize,align=left,anchor=west] at ({XR + W + 0.12:.2f},1.2) {{{_nhan_dd(dp)}}};")
        if nhan_cuc and biet:
            ya = -1.25 if 'H2' in (kt, kp) else -0.4
            ct, cp = ('Anode ($-$)', 'Cathode ($+$)') if anode_trai else ('Cathode ($+$)', 'Anode ($-$)')
            b.append(f"\\node[font=\\small\\bfseries] at ({XL + (1.2 if noi == 'cau_muoi' else 1.2):.2f},{ya:.2f}) {{{ct}}};")
            b.append(f"\\node[font=\\small\\bfseries] at ({(XR + W - 1.2) if noi == 'cau_muoi' else 4.4:.2f},{ya:.2f}) {{{cp}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  4. DÃY ĐIỆN HOÁ
# ═══════════════════════════════════════════════════════════════════
def day_dien_hoa(cap=None, mui_ten=True, to_H=True, out='hoa12_dayDienHoa', tra_bytes=False):
    """Dãy điện hoá kim loại 2 hàng: trên dạng oxi hoá (ion), dưới dạng khử (kim loại).
       cap=None → 14 cặp SGK tr.71 (K … Au); hoặc list khoá ('Zn','Fe','H2','Cu'…) — máy TỰ sắp theo E°
       tăng dần (Bảng 15.1). mui_ten=True: mũi tên trên 'Tính oxi hoá của ion kim loại tăng', dưới
       'Tính khử của kim loại giảm' (trái → phải). to_H=True: tô nền cột 2H⁺/H₂.
       PHANH: khoá ngoài Bảng 15.1; trùng; < 2 cặp."""
    ham = 'day_dien_hoa'
    ds = list(DAY_SGK if cap is None else cap)
    if len(ds) < 2 or len(set(ds)) != len(ds):
        _loi(ham, "cap cần ≥ 2 cặp, không trùng.")
    la = [k for k in ds if k not in E0]
    if la:
        _loi(ham, f"cặp {la} không có trong Bảng 15.1.")
    ds.sort(key=lambda k: E0[k])
    w, n = 1.05, len(ds)
    b = [r'\begin{tikzpicture}[line join=round]']
    for i, k in enumerate(ds):
        x = i * w
        if to_H and k == 'H2':
            b.append(f"\\fill[yellow!25] ({x:.2f},0) rectangle ({x + w:.2f},1.4);")
        b.append(f"\\node[font=\\small] at ({x + w / 2:.2f},1.05) {{{_nhan(ION[k])}}};")
        b.append(f"\\node[font=\\small] at ({x + w / 2:.2f},0.35) {{{_nhan('H₂' if k == 'H2' else k)}}};")
    b.append(f"\\draw[line width=0.8pt] (0,0) rectangle ({n * w:.2f},1.4);\\draw[line width=0.5pt] (0,0.7) -- ({n * w:.2f},0.7);")
    for i in range(1, n):
        b.append(f"\\draw[line width=0.4pt,gray] ({i * w:.2f},0) -- ({i * w:.2f},1.4);")
    if mui_ten:
        b.append(f"\\draw[-{{Stealth[length=7pt]}},line width=1pt] (0,1.75) -- ({n * w:.2f},1.75);"
                 f"\\node[font=\\small,anchor=south] at ({n * w / 2:.2f},1.8) {{Tính oxi hoá của ion kim loại tăng}};")
        b.append(f"\\draw[-{{Stealth[length=7pt]}},line width=1pt] (0,-0.35) -- ({n * w:.2f},-0.35);"
                 f"\\node[font=\\small,anchor=north] at ({n * w / 2:.2f},-0.4) {{Tính khử của kim loại giảm}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  5. QUY TẮC α
# ═══════════════════════════════════════════════════════════════════
def quy_tac_alpha(cap_trai=('Cu²⁺', 'Cu'), cap_phai=('Ag⁺', 'Ag'), nhan=True, out='hoa12_quyTacAlpha', tra_bytes=False):
    """Hai cặp oxi hoá – khử: dạng oxi hoá ở trên, dạng khử ở dưới; cặp trái E° nhỏ hơn.
       Đường cong α: chất oxi hoá mạnh hơn (trên phải) → chất khử mạnh hơn (dưới trái) → vòng lên
       (trên trái) → xuống (dưới phải): sản phẩm là dạng oxi hoá yếu hơn + dạng khử yếu hơn.
       PHANH: nếu hai kim loại có trong Bảng 15.1 thì cặp trái phải có E° nhỏ hơn."""
    ham = 'quy_tac_alpha'
    for c in (cap_trai, cap_phai):
        if not isinstance(c, (tuple, list)) or len(c) != 2:
            _loi(ham, "mỗi cặp là (dạng oxi hoá, dạng khử).")
    kt, kp = _kl_goc(cap_trai[1]), _kl_goc(cap_phai[1])
    if kt in E0 and kp in E0 and E0[kt] >= E0[kp]:
        _loi(ham, f"cặp trái ({kt}) phải có E° nhỏ hơn cặp phải ({kp}) — Bảng 15.1.")
    b = [r'\begin{tikzpicture}[line join=round]']
    b.append(f"\\node[font=\\large] (TL) at (0,2) {{{_nhan(cap_trai[0])}}};\\node[font=\\large] (BL) at (0,0) {{{_nhan(cap_trai[1])}}};")
    b.append(f"\\node[font=\\large] (TR) at (3.2,2) {{{_nhan(cap_phai[0])}}};\\node[font=\\large] (BR) at (3.2,0) {{{_nhan(cap_phai[1])}}};")
    b.append(r"\draw[line width=1.2pt,red!70!black,-{Stealth[length=8pt]}] (2.7,1.72) .. controls (1.7,1.1) and (1.1,0.45) .. (0.55,0.3)"
             r" .. controls (-1.2,-0.25) and (-1.2,2.25) .. (0.55,1.7) .. controls (1.1,1.55) and (1.7,0.9) .. (2.7,0.28);")
    if nhan:
        b.append(r"\node[font=\small\itshape,anchor=north] at (1.6,-0.45) {Quy tắc alpha ($\alpha$)};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  6. PIN CHANH
# ═══════════════════════════════════════════════════════════════════
def _qua_chanh(xc, yc):
    return (f"\\fill[yellow!80!orange] ({xc:.2f},{yc:.2f}) ellipse (1.0 and 0.72);"
            f"\\draw[orange!60!black,line width=0.6pt] ({xc:.2f},{yc:.2f}) ellipse (1.0 and 0.72);"
            f"\\fill[yellow!40!white,opacity=0.6] ({xc - 0.35:.2f},{yc + 0.3:.2f}) ellipse (0.3 and 0.14);"
            f"\\fill[green!50!black] ({xc - 1.0:.2f},{yc + 0.05:.2f}) ellipse (0.14 and 0.08);")


def pin_chanh(so_qua=1, so_chi='?', nhan=True, out='hoa12_pinChanh', tra_bytes=False):
    """Pin chanh (SGK Hình 15.11): so_qua=1 — một quả cắm lá Zn và lá Cu, dây nối vôn kế (cực âm ↔ Zn);
       so_qua=2 — hai quả mắc nối tiếp (Cu quả 1 nối Zn quả 2). so_chi: số trên vôn kế ('?' mặc định).
       PHANH: so_qua ∈ {1, 2}."""
    ham = 'pin_chanh'
    if so_qua not in (1, 2):
        _loi(ham, "so_qua chỉ 1 hoặc 2.")
    b = [r'\begin{tikzpicture}[line join=round]', _DINH_MAU]
    cuc = []
    for q in range(so_qua):
        xc = q * 2.6
        b.append(_qua_chanh(xc, 0))
        # lá Zn (trái), lá Cu (phải)
        b.append(f"\\fill[gray!55] ({xc - 0.42:.2f},0.25) rectangle ({xc - 0.22:.2f},1.35);\\draw[black!70,line width=0.4pt] ({xc - 0.42:.2f},0.25) rectangle ({xc - 0.22:.2f},1.35);")
        b.append(f"\\fill[kl_cu] ({xc + 0.22:.2f},0.25) rectangle ({xc + 0.42:.2f},1.35);\\draw[black!70,line width=0.4pt] ({xc + 0.22:.2f},0.25) rectangle ({xc + 0.42:.2f},1.35);")
        if nhan:
            b.append(f"\\node[font=\\scriptsize,anchor=east] at ({xc - 0.44:.2f},1.15) {{Zn}};\\node[font=\\scriptsize,anchor=west] at ({xc + 0.44:.2f},1.15) {{Cu}};")
        cuc.append(((xc - 0.32, 1.35), (xc + 0.32, 1.35)))
    if so_qua == 2:
        (_, cu1), (zn2, _) = cuc
        b.append(_day([cu1, (cu1[0], 1.75), (zn2[0], 1.75), zn2]))
    zn = cuc[0][0]
    cu = cuc[-1][1]
    xv, yv = cu[0] + 2.0, 2.75
    b.append(_von_ke(xv, yv, so_chi))
    b.append(f"\\draw[line width=0.9pt] ({zn[0]:.2f},{zn[1]:.2f}) -- ({zn[0]:.2f},2.0) -- ({xv - 0.5:.2f},2.0) -- ({xv - 0.5:.2f},{yv - 0.5:.2f});")
    b.append(_day([cu, (cu[0], 1.6), (xv + 0.5, 1.6), (xv + 0.5, yv - 0.5)]))
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  7. BÌNH ĐIỆN PHÂN
# ═══════════════════════════════════════════════════════════════════
_KIEU_DP = ('nong_chay', 'chu_U', 'coc_nap', 'ma_dien', 'mang_ngan')


def _chia_khoa(xc, ytop, mau='gray!40'):
    """Chìa khoá treo dọc, đầu tròn ở trên (ytop)."""
    return (f"\\draw[line width=0.7pt,fill={mau}] ({xc:.2f},{ytop - 0.28:.2f}) circle (0.26);"
            f"\\fill[white] ({xc:.2f},{ytop - 0.28:.2f}) circle (0.09);"
            f"\\draw[line width=0.7pt,fill={mau}] ({xc - 0.07:.2f},{ytop - 0.54:.2f}) rectangle ({xc + 0.07:.2f},{ytop - 1.75:.2f});"
            f"\\draw[line width=0.7pt,fill={mau}] ({xc + 0.07:.2f},{ytop - 1.45:.2f}) rectangle ({xc + 0.26:.2f},{ytop - 1.55:.2f});"
            f"\\draw[line width=0.7pt,fill={mau}] ({xc + 0.07:.2f},{ytop - 1.65:.2f}) rectangle ({xc + 0.2:.2f},{ytop - 1.75:.2f});")


def binh_dien_phan(kieu='nong_chay', chat=None, mau_dd=None, anode='C', cathode='C', khi_anode=False,
                   khi_cathode=False, lop_cathode=None, ion_am=None, ion_duong=None, vat='chìa khoá',
                   nhan_cuc=True, nhan=None, out='hoa12_dienPhan', tra_bytes=False):
    """Bình điện phân + nguồn điện một chiều (cực (+) bên TRÁI nối anode, (−) bên PHẢI nối cathode).
       kieu:
        'nong_chay' — bình chất nóng chảy (mặc định 'NaCl nóng chảy', màu cam nhạt); ion_am / ion_duong:
                      mũi tên anion về anode (+), cation về cathode (−).
        'chu_U'     — ống chữ U chứa dung dịch, hai điện cực cắm hai nhánh (SGK Hình 16.2).
        'coc_nap'   — cốc có nắp nhựa, hai điện cực xuyên nắp (SGK Hình 16.3).
        'ma_dien'   — mạ điện: anode = kim loại mạ (thanh), cathode = vật cần mạ (vat='chìa khoá' vẽ
                      chìa khoá; chuỗi khác vẽ thanh có nhãn) (SGK Hình 16.5).
        'mang_ngan' — thùng điện phân dung dịch NaCl có màng ngăn xốp (công nghiệp chlorine – kiềm,
                      SGK Hóa 12 Hình 24.4): anode than chì (trái), cathode thép (phải), Cl₂ / H₂ thoát,
                      Na⁺ qua màng; nhan dict khoá: 'vao_trai','ra_trai','vao_phai','ra_phai' (dòng vào/ra).
       chat: nhãn chất trong bình; mau_dd: tên màu (None → tự đoán theo chat); anode/cathode: vật liệu
       ('C' than chì, 'Cu', 'Fe', …). khi_anode / khi_cathode: True (bọt khí) hoặc nhãn khí ('O₂', 'Cl₂', 'H₂')
       — nhãn khí in cạnh mũi tên thoát lên. lop_cathode: None | 'do' (lớp Cu đỏ bám cathode).
       nhan_cuc=True: ghi 'Anode (+)' / 'Cathode (−)'.
       PHANH: kieu hợp lệ; lop_cathode ∈ {None,'do'}; 'mang_ngan' chỉ ion qua màng là cation."""
    ham = 'binh_dien_phan'
    if kieu not in _KIEU_DP:
        _loi(ham, f"kieu phải thuộc {_KIEU_DP}.")
    if lop_cathode not in (None, 'do'):
        _loi(ham, "lop_cathode chỉ None | 'do'.")
    if kieu == 'mang_ngan':
        return _thung_mang_ngan(nhan or {}, out, tra_bytes)
    if kieu == 'nong_chay':
        chat = chat or 'NaCl nóng chảy'
        mau = _mau(mau_dd or 'cam_nhat', ham)
    else:
        mau = _mau(mau_dd or (_mau_tu_dd(chat) if chat else 'khong_mau'), ham)
    ten = {'C': 'than chì'}
    b = [r'\begin{tikzpicture}[line join=round]', _DINH_MAU]
    yw = 4.3
    if kieu == 'chu_U':
        # ống chữ U: hai nhánh tại x=0.6 và x=3.0, đáy cong
        xa, xb, r_in, r_out, yb = 0.6, 3.0, 0.8, 1.6, 1.7
        xm = (xa + xb) / 2
        b.append(f"\\fill[{mau}] ({xa - 0.4:.2f},2.6) -- ({xa - 0.4:.2f},{yb:.2f}) arc (180:360:{r_out:.2f}) -- ({xb + 0.4:.2f},2.6) -- "
                 f"({xb - 0.4:.2f},2.6) -- ({xb - 0.4:.2f},{yb:.2f}) arc (0:-180:{r_in:.2f}) -- ({xa + 0.4:.2f},2.6) -- cycle;")
        b.append(f"\\draw[thuytinh,line width=1pt] ({xa - 0.4:.2f},3.3) -- ({xa - 0.4:.2f},{yb:.2f}) arc (180:360:{r_out:.2f}) -- ({xb + 0.4:.2f},3.3);")
        b.append(f"\\draw[thuytinh,line width=1pt] ({xa + 0.4:.2f},3.3) -- ({xa + 0.4:.2f},{yb:.2f}) arc (180:360:{r_in:.2f}) -- ({xb - 0.4:.2f},3.3);")
        xan, xca, ybot, ytop = xa, xb, 1.85, 3.75
        b.append(_thanh(xan, ybot, ytop, anode, w=0.22))
        b.append(_thanh(xca, ybot, ytop, cathode, w=0.22, lop_bam='lop_do' if lop_cathode else None, y_muc=2.6))
        if chat:
            b.append(f"\\node[font=\\scriptsize,align=center] at ({xm:.2f},-0.2) {{{_nhan_dd(chat)}}};")
        x_l, x_r = xa - 0.4, xb + 0.4
    else:
        X0, W, H = 0.0, 3.6, 2.8
        b.append(_coc(X0, 0, W, H, mau, 0.72))
        if kieu == 'coc_nap':
            b.append(f"\\fill[gray!55] ({X0 - 0.15:.2f},{H + 0.05:.2f}) rectangle ({X0 + W + 0.15:.2f},{H + 0.3:.2f});"
                     f"\\draw[black!70] ({X0 - 0.15:.2f},{H + 0.05:.2f}) rectangle ({X0 + W + 0.15:.2f},{H + 0.3:.2f});")
        xan, xca, ybot, ytop = 0.8, 2.8, 0.45, 3.75
        if kieu == 'ma_dien':
            b.append(_thanh(xan, ybot, ytop, anode, w=0.36))
            if vat == 'chìa khoá':
                b.append(f"\\draw[gray!60!black,line width=0.8pt] ({xca:.2f},{ytop:.2f}) -- ({xca:.2f},2.15);")
                b.append(_chia_khoa(xca, 2.15))
            else:
                b.append(_thanh(xca, ybot, ytop, 'Cu' if 'đồng' in str(vat) else 'Fe', w=0.28))
        else:
            b.append(_thanh(xan, ybot, ytop, anode, w=0.26))
            b.append(_thanh(xca, ybot, ytop, cathode, w=0.26, lop_bam='lop_do' if lop_cathode else None, y_muc=H * 0.72))
        if chat:
            b.append(f"\\node[font=\\footnotesize,align=center] at ({X0 + W / 2:.2f},0.62) {{{_nhan(chat).replace(' nóng', chr(92)*2 + 'nóng')}}};")
        if kieu == 'nong_chay' and (ion_am or ion_duong):
            if ion_am:
                b.append(f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] ({X0 + W / 2 - 0.15:.2f},1.4) -- ({xan + 0.3:.2f},1.4);"
                         f"\\node[font=\\small,anchor=south] at ({(X0 + W / 2 + xan) / 2:.2f},1.45) {{{_nhan(ion_am)}}};")
            if ion_duong:
                b.append(f"\\draw[-{{Stealth[length=5pt]}},line width=0.8pt] ({X0 + W / 2 + 0.15:.2f},1.4) -- ({xca - 0.3:.2f},1.4);"
                         f"\\node[font=\\small,anchor=south] at ({(X0 + W / 2 + xca) / 2:.2f},1.45) {{{_nhan(ion_duong)}}};")
        x_l, x_r = X0, X0 + W
    # bọt khí + nhãn khí
    for xk, khi in ((xan, khi_anode), (xca, khi_cathode)):
        if khi:
            b.append(_bot_khi(xk, 0.9 if kieu != 'chu_U' else 1.7, 1.85 if kieu != 'chu_U' else 2.5, n=5, lech=0.24))
    # dây + nguồn
    xm = (xan + xca) / 2
    b.append(_day([(xan, ytop), (xan, yw), (xm - 0.35, yw)]))
    b.append(_day([(xca, ytop), (xca, yw), (xm + 0.35, yw)]))
    b.append(_nguon(xm, yw, '+'))
    # nhãn khí đặt ngoài
    for xk, khi, ben in ((xan, khi_anode, 'east'), (xca, khi_cathode, 'west')):
        if isinstance(khi, str):
            dx = -0.3 if ben == 'east' else 0.3
            if kieu == 'chu_U':
                dx = -0.2 if ben == 'east' else 0.2
                xl = x_l - 0.08 if ben == 'east' else x_r + 0.08
                b.append(f"\\draw[-{{Stealth[length=5pt]}},line width=0.7pt] ({xk + dx:.2f},2.75) -- ({xk + dx:.2f},3.3);"
                         f"\\node[font=\\small,anchor={ben}] at ({xl:.2f},2.95) {{{_nhan(khi)}}};")
            else:
                b.append(f"\\draw[-{{Stealth[length=5pt]}},line width=0.7pt] ({xk + dx:.2f},2.2) -- ({xk + dx:.2f},2.85);"
                         f"\\node[font=\\small,anchor={ben}] at ({xk + dx:.2f},2.6) {{{_nhan(khi)}}};")
    if nhan_cuc:
        b.append(f"\\node[font=\\scriptsize\\bfseries,align=center,anchor=east] at ({x_l - 0.12:.2f},3.4) {{Anode ($+$)\\\\{{\\mdseries {_nhan(ten.get(anode, anode))}}}}};")
        tc = vat if kieu == 'ma_dien' else ten.get(cathode, cathode)
        b.append(f"\\node[font=\\scriptsize\\bfseries,align=center,anchor=west] at ({x_r + 0.12:.2f},3.4) {{Cathode ($-$)\\\\{{\\mdseries {_nhan(tc)}}}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


def _thung_mang_ngan(nhan, out, tra_bytes):
    ham = 'binh_dien_phan'
    hop = {'vao_trai', 'ra_trai', 'vao_phai', 'ra_phai'}
    la = [k for k in nhan if k not in hop]
    if la:
        _loi(ham, f"khoá nhãn lạ {la} — 'mang_ngan' nhận: {sorted(hop)}.")
    vt = nhan.get('vao_trai', 'NaCl bão hoà')
    rt = nhan.get('ra_trai', 'NaCl loãng')
    vp = nhan.get('vao_phai', 'H₂O')
    rp = nhan.get('ra_phai', 'dung dịch NaOH')
    W, H = 6.4, 3.2
    b = [r'\begin{tikzpicture}[line join=round]', _DINH_MAU]
    b.append(f"\\fill[dd_kmau] (0.05,0.05) rectangle ({W - 0.05:.2f},{H - 0.5:.2f});")
    b.append(f"\\draw[line width=1.3pt] (0,0) rectangle ({W:.2f},{H:.2f});")
    b.append(f"\\fill[brown!45] ({W / 2 - 0.09:.2f},0.05) rectangle ({W / 2 + 0.09:.2f},{H - 0.05:.2f});"
             f"\\draw[brown!60!black,dashed,line width=0.5pt] ({W / 2:.2f},0.05) -- ({W / 2:.2f},{H - 0.05:.2f});")
    b.append(f"\\node[font=\\scriptsize,anchor=south,align=center] at ({W / 2:.2f},{H + 0.05:.2f}) {{màng ngăn xốp}};")
    xa, xc = 1.25, W - 1.25
    b.append(_thanh(xa, 0.5, H + 0.75, 'C', w=0.34))
    b.append(_thanh(xc, 0.5, H + 0.75, 'Fe', w=0.34))
    b.append(_bot_khi(xa + 0.35, 0.8, 2.4, n=5, lech=0.12))
    b.append(_bot_khi(xc - 0.35, 0.8, 2.4, n=5, lech=0.12, seed=2))
    # khí thoát
    for x, k, d in ((xa - 0.75, 'Cl₂', 'east'), (xc + 0.75, 'H₂', 'west')):
        b.append(f"\\draw[line width=0.8pt] ({x - 0.12:.2f},{H:.2f}) -- ({x - 0.12:.2f},{H + 0.5:.2f});\\draw[line width=0.8pt] ({x + 0.12:.2f},{H:.2f}) -- ({x + 0.12:.2f},{H + 0.5:.2f});")
        b.append(f"\\draw[-{{Stealth[length=6pt]}},line width=1.1pt,green!45!black] ({x:.2f},{H + 0.25:.2f}) -- ({x:.2f},{H + 1.05:.2f});"
                 f"\\node[font=\\small,anchor=south] at ({x:.2f},{H + 1.07:.2f}) {{{_nhan(k)}}};")
    # ion
    b.append(f"\\node[font=\\small] at (2.2,1.65) {{{_nhan('Na+')}}};\\node[font=\\small] at (2.25,0.85) {{{_nhan('Cl-')}}};")
    b.append(f"\\draw[-{{Stealth[length=6pt]}},line width=1pt] (2.55,1.65) -- ({W / 2 + 0.75:.2f},1.65);")
    b.append(f"\\node[font=\\small] at ({W / 2 + 0.95:.2f},0.85) {{{_nhan('OH-')}}};")
    # dòng vào / ra
    def mui(x0, y0, x1, y1, chu, anc):
        if anc == 'north':      # dòng ra: chữ dưới mũi tên, sát ngoài thành thùng
            xl, yl = (x0 - 0.08, y0 - 0.14) if x1 < x0 else (x0 + 0.08, y0 - 0.14)
            anc = 'north east' if x1 < x0 else 'north west'
        else:
            xl, yl = x0, y0
        return (f"\\draw[-{{Stealth[length=7pt]}},line width=2pt,blue!55!black] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f});"
                f"\\node[font=\\scriptsize,align=center,anchor={anc}] at ({xl:.2f},{yl:.2f}) {{{_nhan(chu)}}};")
    b.append(mui(-1.0, 2.35, 0.0, 2.35, vt, 'east'))
    b.append(mui(0.0, 0.45, -1.4, 0.45, rt, 'north'))
    b.append(mui(W + 1.0, 2.35, W, 2.35, vp, 'west'))
    b.append(mui(W, 0.45, W + 1.6, 0.45, rp, 'north'))
    # nguồn
    yw = H + 1.55
    b.append(_day([(xa, H + 0.75), (xa, yw), (W / 2 - 0.35, yw)]))
    b.append(_day([(xc, H + 0.75), (xc, yw), (W / 2 + 0.35, yw)]))
    b.append(_nguon(W / 2, yw, '+'))
    b.append(f"\\node[font=\\scriptsize\\bfseries,align=center] at ({xa:.2f},-0.4) {{Anode ($+$) {{\\mdseries than chì}}}};")
    b.append(f"\\node[font=\\scriptsize\\bfseries,align=center] at ({xc:.2f},-0.4) {{Cathode ($-$) {{\\mdseries thép}}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  8. THÙNG ĐIỆN PHÂN Al2O3 NÓNG CHẢY
# ═══════════════════════════════════════════════════════════════════
def thung_dien_phan_Al2O3(nhan=True, out='hoa12_dienPhanAl2O3', tra_bytes=False):
    """Thùng điện phân aluminium oxide nóng chảy (SGK Hình 16.4): vỏ thép lót than chì (cathode — đáy và
       thành), các khối anode than chì treo nhúng vào lớp 'aluminium oxide và cryolite nóng chảy',
       đáy là lớp 'nhôm nóng chảy', vòi 'cửa tháo nhôm nóng chảy'; nguồn (+) nối anode, (−) nối cathode."""
    ham = 'thung_dien_phan_Al2O3'
    W, H = 7.0, 3.0
    b = [r'\begin{tikzpicture}[line join=round]', _DINH_MAU]
    b.append(f"\\fill[gray!45] (-0.3,-0.3) rectangle ({W + 0.3:.2f},{H:.2f});")               # vỏ thép
    b.append(f"\\fill[black!78] (0,0) rectangle ({W:.2f},{H:.2f});")                           # lót than chì
    b.append(f"\\fill[gray!25] (0.3,0.3) rectangle ({W - 0.3:.2f},0.85);")                      # Al nóng chảy
    b.append(f"\\fill[dd_cam] (0.3,0.85) rectangle ({W - 0.3:.2f},2.35);")                      # điện li
    b.append(f"\\fill[white] (0.3,2.35) rectangle ({W - 0.3:.2f},{H + 0.01:.2f});")
    b.append(f"\\draw[line width=0.6pt] (-0.3,-0.3) rectangle ({W + 0.3:.2f},{H:.2f});")
    # vòi tháo nhôm
    b.append(f"\\fill[gray!45] ({W + 0.3:.2f},0.35) rectangle ({W + 1.0:.2f},0.75);\\fill[gray!25] ({W - 0.3:.2f},0.45) rectangle ({W + 1.0:.2f},0.65);")
    # anode
    for k in range(3):
        x = 1.2 + k * 2.3
        b.append(f"\\fill[black!85] ({x - 0.55:.2f},1.25) rectangle ({x + 0.55:.2f},3.1);\\draw[gray] ({x - 0.55:.2f},1.25) rectangle ({x + 0.55:.2f},3.1);")
        b.append(f"\\draw[line width=1.2pt,gray!50!black] ({x:.2f},3.1) -- ({x:.2f},3.7);")
        b.append(_bot_khi(x + 0.7, 1.35, 2.2, n=3, lech=0.08, seed=k))
    b.append(f"\\draw[line width=1.2pt,gray!50!black] (1.2,3.7) -- ({1.2 + 4.6:.2f},3.7);")
    b.append(_day([(3.5, 3.7), (3.5, 4.3), (W + 1.2, 4.3)], rong=1.1))
    b.append(_nguon(W + 1.55, 4.3, '+'))
    b.append(_day([(W + 1.9, 4.3), (W + 3.1, 4.3), (W + 3.1, -1.0), (W / 2 + 1.0, -1.0), (W / 2 + 1.0, -0.3)], rong=1.1))
    if nhan:
        b.append(f"\\node[font=\\scriptsize,anchor=east,align=right] at (-0.45,3.1) {{Anode bằng\\\\than chì}};"
                 f"\\draw[thin] (-0.45,3.1) -- (0.75,2.85);")
        b.append(f"\\node[font=\\scriptsize,anchor=east,align=right] at (-0.45,1.7) {{Aluminium oxide\\\\và cryolite\\\\nóng chảy}};"
                 f"\\draw[thin] (-0.45,1.7) -- (0.45,1.7);")
        b.append(f"\\node[font=\\scriptsize,anchor=east,align=right] at (-0.45,0.55) {{Nhôm nóng chảy}};\\draw[thin] (-0.45,0.55) -- (0.45,0.55);")
        b.append(f"\\node[font=\\scriptsize,anchor=north,align=center] at (2.0,-0.65) {{Cathode bằng than chì}};\\draw[thin] (2.0,-0.65) -- (2.0,0.1);")
        b.append(f"\\node[font=\\scriptsize,anchor=west,align=left] at ({W + 1.05:.2f},0.9) {{Cửa tháo\\\\nhôm nóng chảy}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)
