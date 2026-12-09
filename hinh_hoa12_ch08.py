#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa12_ch08.py — Hóa học 12 (KNTT) Chương 8. Kim loại chuyển tiếp – Phức chất
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • phuc_chat : dạng hình học phức chất [MLₙ] — tứ diện / vuông phẳng / bát diện, phối cảnh 3D
#                   (khung đa diện nét mảnh xanh, cạnh khuất nét đứt; liên kết M–L nét đậm xám — hai
#                   loại nét phân biệt như SGK Bảng 28.1) hoặc 2D vuông phẳng (cisplatin, SBT 29.24)
#                   + ngoặc vuông và điện tích; kieu='tat_ca' = ba ô Bảng 28.1
#   Không vẽ lai hoá/orbital/spin (cờ CH08 P12). Phối tử chỉ là nhãn — hàm KHÔNG suy dạng hình học
#   từ công thức (cờ P11: dạng do đề cho).
#   Hạ tầng: hinh_hoa11_chung._xuat / _loi / _nhan.
#   [40u ĐỀ XUẤT · nối 40t d1b4340] Ông Bụt (Hóa THPT) 2026-12-09.
#   ADDITIVE — module riêng.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _loi, _nhan

LOP_MODULE = [12]
CUA_RENDER = {'phuc_chat'}

_SO_PT = {'tu_dien': 4, 'vuong_phang': 4, 'bat_dien': 6}
_TEN = {'tu_dien': 'Tứ diện', 'vuong_phang': 'Vuông phẳng', 'bat_dien': 'Bát diện'}


def _hinh(kieu):
    """Đỉnh 3D (đơn vị) + các mặt (để tính cạnh khuất)."""
    if kieu == 'tu_dien':
        V = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
        V = [tuple(t / math.sqrt(3) for t in v) for v in V]
        F = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    elif kieu == 'vuong_phang':
        V = [(1, 0, 0), (0, 0, -1), (-1, 0, 0), (0, 0, 1)]
        F = []
    else:
        V = [(1, 0, 0), (0, 0, -1), (-1, 0, 0), (0, 0, 1), (0, 1, 0), (0, -1, 0)]
        F = [(a, b, c) for c in (4, 5) for a, b in ((0, 1), (1, 2), (2, 3), (3, 0))]
    return V, F


def _canh(kieu):
    if kieu == 'tu_dien':
        return [(i, j) for i in range(4) for j in range(i + 1, 4)]
    if kieu == 'vuong_phang':
        return [(0, 1), (1, 2), (2, 3), (3, 0)]
    return [(0, 1), (1, 2), (2, 3), (3, 0)] + [(k, c) for c in (4, 5) for k in range(4)]


def _xoay(v, yaw, pitch):
    x, y, z = v
    a, b = math.radians(yaw), math.radians(pitch)
    x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    y, z = y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
    return (x, y, z)


def _ten_pt(t, trai=False):
    s = str(t)
    if trai and s in ('NH₃', 'NH3'):
        s = 'H₃N'
    if trai and s in ('H₂O', 'H2O'):
        s = 'H₂O'
    if trai and s in ('OH', 'OH⁻'):
        s = 'HO' + s[2:]
    return _nhan(s) if s not in ('L', 'M') else s


def _o_3d(kieu, x0, tam, pt, khung, R=1.35):
    V, F = _hinh(kieu)
    yaw, pitch = {'tu_dien': (25, 22), 'vuong_phang': (20, 18), 'bat_dien': (32, 16)}[kieu]
    if any(len(str(t)) > 1 for t in pt):
        R *= 1.3
    Q = [_xoay(v, yaw, pitch) for v in V]
    P = [(x0 + q[0] * R, q[1] * R) for q in Q]
    an = set()
    if F:
        c = [sum(q[i] for q in Q) / len(Q) for i in range(3)]
        mat_sau = []
        for f in F:
            a, b, d = (Q[k] for k in f)
            n = ((b[1] - a[1]) * (d[2] - a[2]) - (b[2] - a[2]) * (d[1] - a[1]),
                 (b[2] - a[2]) * (d[0] - a[0]) - (b[0] - a[0]) * (d[2] - a[2]),
                 (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0]))
            m = [sum(Q[k][i] for k in f) / 3 - c[i] for i in range(3)]
            if sum(n[i] * m[i] for i in range(3)) < 0:
                n = tuple(-t for t in n)
            mat_sau.append(n[2] < 0)          # nhìn từ +z
        for (i, j) in _canh(kieu):
            ke = [k for k, f in enumerate(F) if i in f and j in f]
            if ke and all(mat_sau[k] for k in ke):
                an.add((i, j))
    b = []
    if khung:
        for (i, j) in _canh(kieu):
            if (i, j) in an:
                b.append(f"\\draw[cyan!60!blue,line width=0.6pt,dashed] ({P[i][0]:.3f},{P[i][1]:.3f}) -- ({P[j][0]:.3f},{P[j][1]:.3f});")
        if kieu == 'vuong_phang':
            pts = ' -- '.join(f"({p[0]:.3f},{p[1]:.3f})" for p in P)
            b.append(f"\\fill[cyan!8] {pts} -- cycle;")
    thu_tu = sorted(range(len(P)), key=lambda k: Q[k][2])
    for k in thu_tu:
        b.append(f"\\draw[black!65,line width=2.4pt] ({x0:.3f},0) -- ({P[k][0]:.3f},{P[k][1]:.3f});")
    b.append(f"\\node[circle,fill=white,draw=black!70,inner sep=1.2pt,font=\\bfseries] at ({x0:.3f},0) {{{_ten_pt(tam)}}};")
    if khung:
        for (i, j) in _canh(kieu):
            if (i, j) not in an:
                b.append(f"\\draw[cyan!60!blue,line width=0.8pt] ({P[i][0]:.3f},{P[i][1]:.3f}) -- ({P[j][0]:.3f},{P[j][1]:.3f});")
    for k in thu_tu:
        b.append(f"\\node[circle,fill=white,draw=black!50,inner sep=0.8pt,font=\\small] at ({P[k][0]:.3f},{P[k][1]:.3f}) "
                 f"{{{_ten_pt(pt[k], P[k][0] < x0 - 0.2)}}};")
    return b, min(p[1] for p in P), max(p[1] for p in P), min(p[0] for p in P), max(p[0] for p in P)


def _o_2d(x0, tam, pt):
    """Vuông phẳng 2D kiểu SGK: M tâm, 4 phối tử ở 4 góc (chữ X). pt = [trên trái, trên phải, dưới trái, dưới phải]."""
    d = 0.75
    goc = [(-d, d), (d, d), (-d, -d), (d, -d)]
    b = [f"\\node[inner sep=1.5pt] (M) at ({x0:.3f},0) {{{_ten_pt(tam)}}};"]
    for k, (dx, dy) in enumerate(goc):
        anc = ('south ' if dy > 0 else 'north ') + ('east' if dx < 0 else 'west')
        b.append(f"\\node[inner sep=1pt,anchor={anc}] (L{k}) at ({x0 + dx:.3f},{dy:.3f}) {{{_ten_pt(pt[k], dx < 0)}}};")
        b.append(f"\\draw[line width=0.7pt] (M) -- ({x0 + dx * 0.95:.3f},{dy * 0.95:.3f});")
    return b, -d - 0.3, d + 0.3, x0 - d - 0.75, x0 + d + 0.75


def phuc_chat(kieu='bat_dien', ve='3d', tam='M', phoi_tu=None, khung=True, ngoac=False, dien_tich=None,
              ten=None, cong_thuc=None, out='hoa12_phucChat', tra_bytes=False):
    """Dạng hình học phức chất.

    kieu: 'tu_dien' [ML₄] | 'vuong_phang' [ML₄] | 'bat_dien' [ML₆] | 'tat_ca' (ba ô SGK Bảng 28.1, nhãn
          'Tứ diện'/'Vuông phẳng'/'Bát diện' + công thức [ML₄]/[ML₄]/[ML₆] + chú thích hai loại nét).
    ve: '3d' phối cảnh (mọi kieu) | '2d' (chỉ vuông phẳng — dạng chữ X như cisplatin trong SGK/SBT).
    tam: nguyên tử trung tâm ('M', 'Pt', 'Cu'…). phoi_tu: danh sách nhãn phối tử (mặc định 'L'), đúng số
         4/4/6; 2D: [trên trái, trên phải, dưới trái, dưới phải] — VD cisplatin ['Cl','Cl','NH₃','NH₃']
         (NH₃ bên trái tự ghi H₃N). khung: vẽ khung đa diện (3D). ngoac + dien_tich ('2−', '+', 'x'):
         ngoặc vuông và điện tích góc trên phải. ten: nhãn dưới hình. cong_thuc: dòng công thức dưới
         (VD '[PtCl₂(NH₃)₂]').
    PHANH: kieu/ve ngoài danh sách; '2d' cho tứ diện/bát diện; số phối tử sai; dien_tich khi ngoac=False.
    """
    ham = 'phuc_chat'
    if kieu not in ('tu_dien', 'vuong_phang', 'bat_dien', 'tat_ca'):
        _loi(ham, "kieu ∈ {'tu_dien','vuong_phang','bat_dien','tat_ca'}.")
    if ve not in ('3d', '2d'):
        _loi(ham, "ve ∈ {'3d','2d'}.")
    if ve == '2d' and kieu != 'vuong_phang':
        _loi(ham, "ve='2d' chỉ cho vuông phẳng (tứ diện/bát diện cần phối cảnh 3D).")
    if dien_tich and not ngoac:
        _loi(ham, "dien_tich cần ngoac=True (điện tích ghi ngoài ngoặc vuông).")
    b = [r'\begin{tikzpicture}[line cap=round]']
    if kieu == 'tat_ca':
        if phoi_tu is not None or ngoac:
            _loi(ham, "kieu='tat_ca' là bảng mẫu M/L — không nhận phoi_tu/ngoac.")
        ymin = 0
        for k, kk in enumerate(('tu_dien', 'vuong_phang', 'bat_dien')):
            x0 = k * 4.2
            bb, y0, y1, xa, xb = _o_3d(kk, x0, tam, ['L'] * _SO_PT[kk], khung)
            b += bb
            ymin = min(ymin, y0)
        for k, kk in enumerate(('tu_dien', 'vuong_phang', 'bat_dien')):
            ct = r'[ML$_4$]' if kk != 'bat_dien' else r'[ML$_6$]'
            b.append(f"\\node[anchor=north,font=\\small,align=center] at ({k * 4.2:.2f},{ymin - 0.35:.2f}) "
                     f"{{\\textbf{{{_TEN[kk]}}}\\\\{{}}{ct}}};")
        yl = ymin - 1.4
        b.append(f"\\draw[black!65,line width=2.4pt] (1.2,{yl:.2f}) -- (1.9,{yl:.2f}) node[right,font=\\footnotesize,text=black] {{liên kết M–L}};")
        b.append(f"\\draw[cyan!60!blue,line width=0.8pt] (5.4,{yl:.2f}) -- (6.1,{yl:.2f}) node[right,font=\\footnotesize,text=black] {{cạnh khung (chỉ để thấy dạng hình học)}};")
        b.append(r'\end{tikzpicture}')
        return _xuat('\n'.join(b), out, tra_bytes, ham=ham)
    n = _SO_PT[kieu]
    pt = list(phoi_tu) if phoi_tu is not None else ['L'] * n
    if len(pt) != n:
        _loi(ham, f"{_TEN[kieu].lower()} cần đúng {n} phối tử (khai {len(pt)}).")
    if ve == '3d':
        bb, y0, y1, xa, xb = _o_3d(kieu, 0.0, tam, pt, khung)
        xa, xb = xa - 0.35, xb + 0.35
        y0, y1 = y0 - 0.3, y1 + 0.3
    else:
        bb, y0, y1, xa, xb = _o_2d(0.0, tam, pt)
    b += bb
    if ngoac:
        for x, s in ((xa - 0.1, 1), (xb + 0.1, -1)):
            b.append(f"\\draw[line width=0.8pt] ({x + 0.18 * s:.2f},{y1:.2f}) -- ({x:.2f},{y1:.2f}) -- ({x:.2f},{y0:.2f}) -- ({x + 0.18 * s:.2f},{y0:.2f});")
        if dien_tich:
            dt = str(dien_tich).replace('−', '-')
            dt = dt if dt != 'x' else r'\mathit{x}'
            b.append(f"\\node[anchor=south west,inner sep=1pt] at ({xb + 0.12:.2f},{y1 - 0.15:.2f}) {{$^{{{dt}}}$}};")
    y = y0 - 0.15
    if cong_thuc:
        b.append(f"\\node[anchor=north,inner sep=1pt] at (0,{y:.2f}) {{{_nhan(cong_thuc)}}};")
        y -= 0.5
    if ten:
        b.append(f"\\node[anchor=north,font=\\small,inner sep=1pt] at (0,{y:.2f}) {{{ten}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat('\n'.join(b), out, tra_bytes, ham=ham)
