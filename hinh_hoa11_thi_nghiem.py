#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa11_thi_nghiem.py — DỤNG CỤ / THÍ NGHIỆM Hóa học 11 (KNTT), dùng chung CH01–CH06
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • ong_nghiem        : dãy 1–5 ống nghiệm; mỗi ống: lớp chất lỏng (1–3 lớp), kết tủa, gương bạc,
#                           nhỏ giọt, sục khí, đun, ngâm cốc (nước đá / nước nóng), nút; mũi tên trước → sau
#     • lien_ket_hydrogen : liên kết hydrogen giữa các phân tử (nước, alcohol, phenol, acid dạng
#                           dimer/chuỗi, alcohol–nước, NH3) — PHANH: chỉ H gắn O/N/F
#     • thang_ph          : thang pH 0–14 (dải màu), đánh dấu giá trị, vùng acid/trung tính/base
#     • bo_tach_chat      : chưng cất · chiết (phễu chiết 2 lớp) · đun hồi lưu · lọc ·
#                           ống dẫn hứng sản phẩm trong nước đá (điều chế ester)
#   Sơ đồ điều chế khí (C2H4, C2H2, CH4…) → GỌI LẠI hinh_hoa10_ch07.so_do_dieu_che_khi (không viết trùng).
#   Chữ tiếng Việt in thẳng (XeLaTeX, dùng hạ tầng hinh_hoa11_chung._xuat / _nhan).
#   [40p ĐỀ XUẤT · nối 40o] Ông Bụt (Hóa THPT) 2026-12-05.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / hinh_core.py / module khác.
# ═══════════════════════════════════════════════════════════════════
import math

from hinh_hoa11_chung import _xuat, _nhan, _loi

LOP_MODULE = [11, 12]
CUA_RENDER = {'ong_nghiem', 'lien_ket_hydrogen', 'thang_ph', 'bo_tach_chat'}

MAU = {'khong_mau': 'cyan!6', 'vang': 'yellow!60', 'vang_nhat': 'yellow!28', 'vang_nau': 'brown!55!orange',
       'nau': 'brown!65', 'nau_do': 'brown!70!red', 'do_cam': 'red!55!orange', 'da_cam': 'orange!75',
       'do': 'red!65', 'do_gach': 'red!55!brown', 'hong': 'magenta!30', 'hong_nhat': 'magenta!12', 'hong_dam': 'magenta!62', 'tim': 'violet!60',
       'xanh_tim': 'blue!45!violet', 'xanh_lam': 'blue!45', 'xanh_lam_dam': 'blue!70!black',
       'xanh_luc': 'green!50!black', 'luc_nhat': 'green!25', 'trang': 'white', 'trang_duc': 'gray!18',
       'den': 'black!80', 'vang_luc': 'yellow!50!green', 'bac': 'gray!45',
       'xanh_nhat': 'cyan!40!blue!35', 'xanh_reu': 'olive!80!black', 'hong_do': 'red!55!pink'}   # 40u: phức chất Hóa 12 CH08


def _mau(ten, ham):
    if ten not in MAU:
        _loi(ham, f"màu {ten!r} chưa có (dùng: {', '.join(sorted(MAU))}).")
    return MAU[ten]


# ═══════════════════════════════════════════════════════════════════
#  ỐNG NGHIỆM
# ═══════════════════════════════════════════════════════════════════
_R = 0.27          # bán kính ống
_CAO = 2.5         # chiều cao ống (đáy tròn tại y=0)


def _mot_ong(x, o, k, ham):
    b = []
    lop = o.get('lop') or []
    if len(lop) > 3:
        _loi(ham, f"ống {k + 1}: tối đa 3 lớp chất lỏng.")
    tong = sum(float(l.get('cao', 0.3)) for l in lop)
    if tong > 0.85:
        _loi(ham, f"ống {k + 1}: tổng chiều cao các lớp {tong:g} > 0,85 (tràn ống).")
    if sum(bool(o.get(t)) for t in ('nho_giot', 'suc_khi', 'them_ran', 'them_kim_loai')) > 1:
        _loi(ham, f"ống {k + 1}: chỉ một trong nho_giot / suc_khi / them_ran / them_kim_loai mỗi ống.")
    if o.get('guong_bac') and not lop:
        _loi(ham, f"ống {k + 1}: gương bạc cần có dung dịch trong ống.")
    # bể (cốc) ngâm ống
    be = o.get('ngam')
    if be:
        mau_be = {'nuoc_da': 'cyan!15', 'nuoc_nong': 'red!10', 'nuoc_am': 'orange!10', 'nuoc': 'cyan!10'}
        if be.get('loai') not in mau_be:
            _loi(ham, f"ống {k + 1}: ngam.loai phải {list(mau_be)}.")
        b.append(f"\\fill[{mau_be[be['loai']]}] ({x - 0.62:.2f},-0.25) rectangle ({x + 0.62:.2f},1.15);")
        b.append(f"\\draw[thuytinh,line width=0.8pt] ({x - 0.62:.2f},1.55) -- ({x - 0.62:.2f},-0.25) -- ({x + 0.62:.2f},-0.25) -- ({x + 0.62:.2f},1.55);")
        if be['loai'] == 'nuoc_da':
            for dx, dy in ((-0.45, 0.05), (0.42, 0.2), (-0.42, 0.75), (0.45, 0.9)):
                b.append(f"\\draw[cyan!60!black,fill=white] ({x + dx - 0.08:.2f},{dy:.2f}) rectangle ({x + dx + 0.08:.2f},{dy + 0.15:.2f});")
    # chất lỏng
    H = _CAO
    y = 0.0
    for j, l in enumerate(lop):
        c = _mau(l.get('mau', 'khong_mau'), ham)
        h = float(l.get('cao', 0.3)) * H
        if j == 0:
            b.append(f"\\fill[{c}] ({x - _R:.3f},{_R:.3f}) arc (180:360:{_R}) -- ({x + _R:.3f},{y + h:.3f}) -- ({x - _R:.3f},{y + h:.3f}) -- cycle;")
            y0 = _R
            y = h
        else:
            b.append(f"\\fill[{c}] ({x - _R:.3f},{y:.3f}) rectangle ({x + _R:.3f},{y + h:.3f});")
            y += h
        if l.get('mau') == 'trang_duc':   # 40r: vẩn đục — chấm xám rải trong lớp
            y_lo = (_R if j == 0 else y - h) + 0.05
            k2 = 0
            yy = y_lo
            while yy < y - 0.04:
                for dx in ((-0.15, 0.02, 0.17) if k2 % 2 == 0 else (-0.08, 0.1)):
                    b.append(f"\\fill[black!30] ({x + dx:.3f},{yy:.3f}) circle (0.018);")
                yy += 0.09
                k2 += 1
        b.append(f"\\draw[gray!60] ({x - _R:.3f},{y:.3f}) -- ({x + _R:.3f},{y:.3f});")
        if l.get('nhan'):
            b.append(f"\\draw[thin] ({x + _R:.3f},{y - h / 2:.3f}) -- ({x + _R + 0.35:.3f},{y - h / 2:.3f}) node[anchor=west,font=\\scriptsize] {{{_nhan(l['nhan'])}}};")
    muc = y
    # 40u: chất hút ẩm rắn trắng ở đáy (CaCl2 khan…) — vẽ trước vật để vật cắm lên trên
    if o.get('chat_hut_am'):
        if lop:
            _loi(ham, f"ống {k + 1}: chat_hut_am (không khí khô) không đi cùng lớp chất lỏng.")
        b.append(f"\\fill[white,draw=gray!60] ({x - _R + 0.03:.3f},{_R:.3f}) arc (180:360:{_R - 0.03}) -- ({x + _R - 0.03:.3f},0.55) -- ({x - _R + 0.03:.3f},0.55) -- cycle;")
        for dx, dy in ((-0.14, 0.15), (0.0, 0.1), (0.13, 0.17), (-0.08, 0.33), (0.08, 0.36), (-0.16, 0.47), (0.15, 0.48), (0.0, 0.46)):
            b.append(f"\\draw[gray!60!black,fill=white] ({x + dx:.3f},{dy:.3f}) circle (0.045);")
        b.append(f"\\draw[thin] ({x + _R:.3f},0.3) -- ({x + _R + 0.35:.3f},0.3) node[anchor=west,font=\\scriptsize,align=left,text width=1.5cm] {{{_nhan(o['chat_hut_am'])}}};")
    if o.get('vat'):
        v = o['vat']
        if not isinstance(v, dict) or v.get('loai') not in ('dinh_sat', 'dinh_sat_quan_kem', 'dinh_sat_quan_dong'):
            _loi(ham, f"ống {k + 1}: vat phải là dict {{'loai': 'dinh_sat'|'dinh_sat_quan_kem'|'dinh_sat_quan_dong', 'gi': bool, 'nhan': chữ}}.")
        y_d = 0.6 if o.get('chat_hut_am') else 0.18
        mau_d = 'brown!70!red' if v.get('gi') else 'gray!62'
        b.append(f"\\fill[{mau_d}] ({x - 0.05:.3f},{y_d + 0.12:.3f}) -- ({x:.3f},{y_d:.3f}) -- ({x + 0.05:.3f},{y_d + 0.12:.3f}) -- ({x + 0.05:.3f},1.95) -- ({x - 0.05:.3f},1.95) -- cycle;")
        b.append(f"\\fill[{'brown!60!black' if v.get('gi') else 'gray!45!black'}] ({x - 0.14:.3f},1.95) rectangle ({x + 0.14:.3f},2.03);")
        if v.get('gi'):
            for dy in (0.35, 0.6, 0.85, 1.1):
                if y_d + 0.1 < dy < max(muc, y_d + 0.4):
                    b.append(f"\\fill[brown!55!red] ({x + 0.06:.3f},{dy:.3f}) circle (0.03);\\fill[brown!55!red] ({x - 0.06:.3f},{dy + 0.1:.3f}) circle (0.025);")
        if v['loai'] != 'dinh_sat':
            mau_q = 'gray!35' if v['loai'] == 'dinh_sat_quan_kem' else 'red!55!brown'
            for j in range(7):
                yy = 0.55 + j * 0.13
                b.append(f"\\draw[{mau_q},line width=0.9pt] ({x - 0.09:.3f},{yy:.3f}) -- ({x + 0.09:.3f},{yy + 0.07:.3f});")
        if v.get('nhan'):
            b.append(f"\\draw[thin] ({x + 0.06:.3f},1.6) -- ({x + _R + 0.35:.3f},1.75) node[anchor=west,font=\\scriptsize] {{{_nhan(v['nhan'])}}};")
    if o.get('ket_tua'):
        c = _mau(o['ket_tua'], ham)
        b.append(f"\\fill[{c}] ({x - _R + 0.03:.3f},{_R:.3f}) arc (180:360:{_R - 0.03}) -- ({x + _R - 0.05:.3f},0.36) .. controls ({x:.3f},0.46) .. ({x - _R + 0.05:.3f},0.36) -- cycle;")
        # 40r: kết tủa luôn thấy được — viền mặt kết tủa + hạt lấm tấm sẫm hơn (kể cả khi cùng màu dung dịch / màu trắng)
        b.append(f"\\draw[black!50,line width=0.5pt] ({x + _R - 0.05:.3f},0.36) .. controls ({x:.3f},0.46) .. ({x - _R + 0.05:.3f},0.36);")
        hat = 'black!45' if o['ket_tua'] in ('trang', 'trang_duc', 'khong_mau') else f"{c.split('!')[0]}!75!black"
        for dx, dy in ((-0.13, 0.12), (0.0, 0.08), (0.12, 0.13), (-0.06, 0.24), (0.08, 0.27), (-0.16, 0.3), (0.15, 0.31), (0.0, 0.34)):
            b.append(f"\\fill[{hat}] ({x + dx:.3f},{dy:.3f}) circle (0.022);")
    if o.get('guong_bac'):
        top = max(muc, 0.9)
        b.append(f"\\fill[gray!70] ({x - _R:.3f},0.25) rectangle ({x - _R + 0.08:.3f},{top:.3f});")
        b.append(f"\\fill[gray!70] ({x + _R - 0.08:.3f},0.25) rectangle ({x + _R:.3f},{top:.3f});")
        b.append(f"\\fill[gray!55] ({x - _R:.3f},{_R:.3f}) arc (180:360:{_R}) -- ({x + _R - 0.07:.3f},{_R:.3f}) arc (360:180:{_R - 0.07}) -- cycle;")
    # thân ống
    b.append(f"\\draw[thuytinh,line width=0.9pt] ({x - _R:.3f},{H:.3f}) -- ({x - _R:.3f},{_R:.3f}) arc (180:360:{_R}) -- ({x + _R:.3f},{H:.3f});")
    b.append(f"\\draw[thuytinh,line width=0.9pt] ({x - _R - 0.06:.3f},{H + 0.04:.3f}) -- ({x - _R:.3f},{H:.3f}) ({x + _R:.3f},{H:.3f}) -- ({x + _R + 0.06:.3f},{H + 0.04:.3f});")
    if o.get('nut'):
        b.append(f"\\fill[brown!60] ({x - _R + 0.02:.3f},{H - 0.25:.3f}) rectangle ({x + _R - 0.02:.3f},{H + 0.12:.3f});")
    # nhỏ giọt
    if o.get('nho_giot'):
        t = H + 0.35
        b.append(f"\\draw[thuytinh,fill=white] ({x - 0.06:.3f},{t:.3f}) -- ({x - 0.06:.3f},{t + 0.75:.3f}) -- ({x + 0.06:.3f},{t + 0.75:.3f}) -- ({x + 0.06:.3f},{t:.3f}) -- ({x:.3f},{t - 0.12:.3f}) -- cycle;")
        b.append(f"\\fill[black!70] ({x - 0.13:.3f},{t + 0.75:.3f}) rectangle ({x + 0.13:.3f},{t + 1.05:.3f});")
        b.append(f"\\fill[cyan!50!black] ({x:.3f},{t - 0.3:.3f}) circle (0.035);")
        b.append(f"\\node[anchor=south,font=\\small,align=center,text width=1.75cm] at ({x:.3f},{t + 1.08:.3f}) {{{_nhan(o['nho_giot'])}}};")   # 40r: nhãn dài tự xuống dòng, không chồng ống bên
    # thêm chất rắn (tinh thể rơi vào miệng ống)
    if o.get('them_ran'):
        t = H + 0.3
        for dx, dy in ((-0.1, 0.0), (0.08, 0.22), (-0.03, 0.45), (0.12, 0.62)):
            b.append(f"\\draw[gray!60!black,fill=white,rotate around={{25:({x + dx:.3f},{t + dy:.3f})}}] ({x + dx - 0.06:.3f},{t + dy - 0.06:.3f}) rectangle ({x + dx + 0.06:.3f},{t + dy + 0.06:.3f});")
        b.append(f"\\draw[-{{Stealth[length=4pt]}},thin] ({x:.3f},{t + 0.95:.3f}) -- ({x:.3f},{t + 0.78:.3f});")
        b.append(f"\\node[anchor=south,font=\\small,align=center,text width=2.1cm] at ({x:.3f},{t + 0.95:.3f}) {{{_nhan(o['them_ran'])}}};")
    # 40t: thả MẨU KIM LOẠI (Na, K…) — một mẩu xám ánh kim, cạnh cắt, rơi vào miệng ống (khác tinh thể them_ran)
    if o.get('them_kim_loai'):
        t = H + 0.32
        b.append(f"\\fill[gray!55,draw=black!70,line width=0.5pt] ({x - 0.13:.3f},{t:.3f}) -- ({x + 0.1:.3f},{t - 0.03:.3f}) "
                 f"-- ({x + 0.15:.3f},{t + 0.13:.3f}) -- ({x + 0.04:.3f},{t + 0.21:.3f}) -- ({x - 0.15:.3f},{t + 0.15:.3f}) -- cycle;")
        b.append(f"\\fill[white,opacity=0.75] ({x - 0.07:.3f},{t + 0.12:.3f}) -- ({x + 0.03:.3f},{t + 0.16:.3f}) -- ({x - 0.02:.3f},{t + 0.07:.3f}) -- cycle;")
        b.append(f"\\draw[-{{Stealth[length=4pt]}},thin] ({x:.3f},{t + 0.62:.3f}) -- ({x:.3f},{t + 0.3:.3f});")
        b.append(f"\\node[anchor=south,font=\\small,align=center,text width=2.1cm] at ({x:.3f},{t + 0.62:.3f}) {{{_nhan(o['them_kim_loai'])}}};")
    # sục khí
    if o.get('suc_khi'):
        b.append(f"\\draw[thuytinh,line width=1.0pt] ({x - 0.05:.3f},0.3) -- ({x - 0.05:.3f},{H + 0.7:.3f});")
        for dy in (0.45, 0.7, 0.95):
            if dy < muc:
                b.append(f"\\draw[thin,thuytinh] ({x + 0.05:.3f},{dy:.3f}) circle (0.045);")
        b.append(f"\\draw[-{{Stealth[length=4pt]}},thin] ({x - 0.05:.3f},{H + 1.05:.3f}) -- ({x - 0.05:.3f},{H + 0.75:.3f});")
        b.append(f"\\node[anchor=south,font=\\small] at ({x - 0.05:.3f},{H + 1.05:.3f}) {{{_nhan(o['suc_khi'])}}};")
    # đun
    if o.get('dun'):
        yb = -0.25 if be else -0.05
        b.append(f"\\fill[orange!80] ({x:.3f},{yb - 0.08:.3f}) .. controls ({x + 0.12:.3f},{yb - 0.25:.3f}) and ({x + 0.08:.3f},{yb - 0.4:.3f}) .. ({x:.3f},{yb - 0.45:.3f}) .. controls ({x - 0.08:.3f},{yb - 0.4:.3f}) and ({x - 0.12:.3f},{yb - 0.25:.3f}) .. cycle;")
        b.append(f"\\draw[thuytinh,fill=cyan!8] ({x - 0.32:.3f},{yb - 1.05:.3f}) rectangle ({x + 0.32:.3f},{yb - 0.55:.3f});")
        b.append(f"\\draw[thuytinh] ({x:.3f},{yb - 0.55:.3f}) -- ({x:.3f},{yb - 0.45:.3f});")
    # nhãn
    day = -1.2 if o.get('dun') else (-0.32 if be else -0.12)
    if be and be.get('nhan'):
        b.append(f"\\node[anchor=north,font=\\scriptsize,align=center] at ({x:.3f},{day:.3f}) {{{_nhan(be['nhan'])}}};")
        day -= 0.36
    if o.get('nhan'):
        b.append(f"\\node[anchor=north,font=\\small,align=center,text width=2.1cm] at ({x:.3f},{day:.3f}) {{{_nhan(o['nhan'])}}};")
    return b


def ong_nghiem(ong, mui_ten=False, nhan_mui_ten=None, out='hoa11_ongNghiem', tra_bytes=False):
    """Dãy 1–5 ống nghiệm xếp ngang. ong: list dict, mỗi ống:
       'lop': list lớp chất lỏng TỪ ĐÁY LÊN, mỗi lớp {'mau': tên màu, 'cao': 0–0,85 (phần ống),
       'nhan': nhãn lớp (có đường dẫn)} — 2 lớp cho chất lỏng không tan vào nhau (lớp NHẸ ở trên);
       'ket_tua': màu kết tủa lắng đáy ('trang', 'vang', 'do_gach'…); 'guong_bac': True (lớp bạc bám
       thành ống — thuốc thử Tollens); 'nho_giot': nhãn thuốc thử nhỏ từ ống hút; 'suc_khi': nhãn khí
       sục qua ống dẫn; 'them_ran': nhãn chất rắn (tinh thể) thêm vào — vẽ tinh thể rơi vào miệng ống
       (40q); 'them_kim_loai': nhãn kim loại (Na, K…) — vẽ MỘT mẩu kim loại xám ánh kim rơi vào ống (40t);
       'vat' (40u): {'loai': 'dinh_sat'|'dinh_sat_quan_kem'|'dinh_sat_quan_dong', 'gi': True (gỉ nâu đỏ),
       'nhan': chữ} — đinh sắt cắm dọc ống; 'chat_hut_am' (40u): nhãn chất rắn hút ẩm trắng ở đáy
       (vd 'Calcium chloride') — không đi cùng 'lop'; màu 40u: 'xanh_nhat', 'xanh_reu', 'hong_do';
       'dun': True (đèn cồn dưới); 'ngam': {'loai': 'nuoc_da'|'nuoc_nong'|'nuoc_am'|
       'nuoc', 'nhan': chữ} (ống ngâm trong cốc); 'nut': True; 'nhan': chữ dưới ống ((1), (2)… hoặc
       tên). mui_ten=True: mũi tên → giữa các ống liên tiếp (trước → sau), nhan_mui_ten: chữ trên mũi tên.
       Màu: khong_mau, vang, vang_nhat, vang_nau, nau, nau_do, do_cam, da_cam, do, do_gach, hong, hong_nhat,
       hong_dam, tim,
       xanh_tim, xanh_lam, xanh_lam_dam, xanh_luc, luc_nhat, trang, trang_duc, den, vang_luc, bac.
       PHANH: ≤ 5 ống; ≤ 3 lớp, tổng ≤ 0,85; màu hợp lệ; mỗi ống chỉ một trong nhỏ giọt / sục khí /
       thêm chất rắn / thêm kim loại;
       gương bạc phải có dung dịch; mui_ten cần ≥ 2 ống."""
    ham = 'ong_nghiem'
    ong = list(ong or [])
    if not 1 <= len(ong) <= 5:
        _loi(ham, f"số ống phải 1…5, khai {len(ong)}.")
    if mui_ten and len(ong) < 2:
        _loi(ham, "mui_ten cần ít nhất 2 ống.")
    gap = 2.4 if mui_ten else 1.9
    if any(o.get('lop') and any(l.get('nhan') for l in o['lop']) for o in ong):
        gap += 1.0
    elif any(o.get('chat_hut_am') or (o.get('vat') or {}).get('nhan') for o in ong):   # 40u
        gap += 1.0
    b = []
    for k, o in enumerate(ong):
        b += _mot_ong(k * gap, o, k, ham)
    if mui_ten:
        for k in range(len(ong) - 1):
            x0, x1 = k * gap + 0.55, (k + 1) * gap - 0.55
            b.append(f"\\draw[-{{Stealth[length=6pt]}},line width=1pt] ({x0:.2f},1.3) -- ({x1:.2f},1.3)"
                     + (f" node[midway,above,font=\\scriptsize,align=center] {{{_nhan(nhan_mui_ten)}}}" if nhan_mui_ten else '') + ";")
    body = r'\begin{tikzpicture}[line join=round]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  LIÊN KẾT HYDROGEN
# ═══════════════════════════════════════════════════════════════════
_LKH_CHAT = {'nuoc', 'alcohol', 'phenol', 'acid', 'alcohol_nuoc', 'ammonia', 'sulfuric'}


def lien_ket_hydrogen(chat='alcohol', kieu='chuoi', so_phan_tu=3, goc='R', out='hoa11_lkH', tra_bytes=False):
    """Liên kết hydrogen (nét chấm ···) giữa các phân tử. chat: 'nuoc' | 'alcohol' (R–O–H) |
       'phenol' (C6H5–O–H) | 'acid' (R–COOH) | 'alcohol_nuoc' (xen kẽ alcohol – nước) | 'ammonia'.
       kieu: 'chuoi' (2–4 phân tử nối tiếp) | 'dimer' (CHỈ cho 'acid': hai phân tử úp nhau bằng
       2 liên kết hydrogen, vòng 8 nguyên tử). goc: nhãn gốc hydrocarbon ('R', 'CH3', 'C2H5'…).
       40t: chat='sulfuric' — phân tử H2SO4 (S ở tâm, 2 O= trên/dưới, 2 –OH hai bên) xếp so le 2–4
       phân tử; mỗi cặp kề nhau có 2 liên kết hydrogen O–H···O=S (giải thích H2SO4 sánh, sôi cao).
       PHANH: liên kết hydrogen luôn vẽ từ H (gắn O/N) tới O/N phân tử bên cạnh; dimer chỉ với acid."""
    ham = 'lien_ket_hydrogen'
    if chat not in _LKH_CHAT:
        _loi(ham, f"chat phải {sorted(_LKH_CHAT)}.")
    if kieu not in ('chuoi', 'dimer'):
        _loi(ham, "kieu phải 'chuoi'|'dimer'.")
    if kieu == 'dimer' and chat != 'acid':
        _loi(ham, "dạng dimer chỉ dùng cho carboxylic acid.")
    if kieu == 'chuoi' and not 2 <= so_phan_tu <= 4:
        _loi(ham, "so_phan_tu phải 2…4.")
    R = _nhan(goc) if goc != 'R' else r'R'
    if chat == 'phenol':
        R = r'$\mathrm{C_6H_5}$'
    b = []
    nd = lambda n, x, y, t, a='center': b.append(f"\\node[inner sep=1pt,anchor={a}] ({n}) at ({x:.2f},{y:.2f}) {{{t}}};")
    ln = lambda a, c: b.append(f"\\draw ({a}) -- ({c});")
    hb = lambda a, c: b.append(f"\\draw[dotted,line width=1.3pt,red!70!black] ({a}) -- ({c});")
    if chat == 'sulfuric':
        if kieu != 'chuoi':
            _loi(ham, "sulfuric chỉ vẽ kieu='chuoi'.")
        for k in range(so_phan_tu):
            x, y = k * 2.3, (0.0 if k % 2 == 0 else -0.8)
            nd(f'S{k}', x, y, 'S'); nd(f'Ot{k}', x, y + 0.8, 'O'); nd(f'Od{k}', x, y - 0.8, 'O')
            nd(f'Ol{k}', x - 0.8, y, 'O'); nd(f'Hl{k}', x - 1.45, y, 'H')
            nd(f'Or{k}', x + 0.8, y, 'O'); nd(f'Hr{k}', x + 1.45, y, 'H')
            b.append(f"\\draw[double distance=2pt] (S{k}) -- (Ot{k}); \\draw[double distance=2pt] (S{k}) -- (Od{k});")
            ln(f'S{k}', f'Ol{k}'); ln(f'Ol{k}', f'Hl{k}'); ln(f'S{k}', f'Or{k}'); ln(f'Or{k}', f'Hr{k}')
            if k > 0:
                if k % 2 == 1:     # phân tử k thấp hơn: H phải của k−1 ··· O= trên của k; H trái của k ··· O= dưới của k−1
                    hb(f'Hr{k-1}', f'Ot{k}'); hb(f'Hl{k}', f'Od{k-1}')
                else:
                    hb(f'Hr{k-1}', f'Od{k}'); hb(f'Hl{k}', f'Ot{k-1}')
    elif kieu == 'dimer':
        # R–C(=O)–O–H ··· O=C(–R)–O–H (vòng)
        nd('R1', -2.6, 0, R); nd('C1', -1.6, 0, r'C'); nd('Oa1', -1.0, 0.85, r'O'); nd('Ob1', -1.0, -0.85, r'O')
        nd('H1', -0.35, -0.85, r'H')
        nd('R2', 2.6, 0, R); nd('C2', 1.6, 0, r'C'); nd('Oa2', 1.0, -0.85, r'O'); nd('Ob2', 1.0, 0.85, r'O')
        nd('H2', 0.35, 0.85, r'H')
        ln('R1', 'C1'); ln('C1', 'Ob1'); ln('Ob1', 'H1'); ln('R2', 'C2'); ln('C2', 'Ob2'); ln('Ob2', 'H2')
        b.append(r"\draw[double distance=2pt] (C1) -- (Oa1); \draw[double distance=2pt] (C2) -- (Oa2);")
        hb('H1', 'Oa2'); hb('H2', 'Oa1')
    else:
        seq = []
        for k in range(so_phan_tu):
            if chat == 'alcohol_nuoc':
                seq.append('alcohol' if k % 2 == 0 else 'nuoc')
            else:
                seq.append(chat)
        x = 0.0
        truoc_H = None
        for k, c in enumerate(seq):
            y = 0.45 if k % 2 == 0 else -0.45
            if c in ('alcohol', 'phenol'):
                nd(f'G{k}', x, y + 0.75, R); nd(f'O{k}', x, y, 'O'); nd(f'H{k}', x + 0.85, y, 'H')
                ln(f'G{k}', f'O{k}'); ln(f'O{k}', f'H{k}')
            elif c == 'nuoc':
                nd(f'G{k}', x, y + 0.75, 'H'); nd(f'O{k}', x, y, 'O'); nd(f'H{k}', x + 0.85, y, 'H')
                ln(f'G{k}', f'O{k}'); ln(f'O{k}', f'H{k}')
            elif c == 'ammonia':
                nd(f'O{k}', x, y, 'N'); nd(f'G{k}', x - 0.3, y + 0.7, 'H'); nd(f'Gb{k}', x + 0.3, y + 0.7, 'H')
                nd(f'H{k}', x + 0.85, y, 'H')
                ln(f'G{k}', f'O{k}'); ln(f'Gb{k}', f'O{k}'); ln(f'O{k}', f'H{k}')
            elif c == 'acid':
                nd(f'G{k}', x - 0.5, y + 1.25, R); nd(f'C{k}', x, y + 0.65, 'C'); nd(f'D{k}', x + 0.7, y + 1.05, 'O')
                nd(f'O{k}', x, y, 'O'); nd(f'H{k}', x + 0.85, y, 'H')
                ln(f'G{k}', f'C{k}'); ln(f'C{k}', f'O{k}'); ln(f'O{k}', f'H{k}')
                b.append(f"\\draw[double distance=2pt] (C{k}) -- (D{k});")
            if truoc_H is not None:
                hb(truoc_H, f'O{k}')
            truoc_H = f'H{k}'
            x += 2.0
    b.append(r"\node[anchor=north west,font=\scriptsize,text=red!70!black] at (current bounding box.south west) {$\cdots$ liên kết hydrogen};")
    body = r'\begin{tikzpicture}[line width=0.8pt]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  THANG pH
# ═══════════════════════════════════════════════════════════════════
_PH_MAU = ['red!85', 'red!70!orange', 'orange!90', 'orange!70!yellow', 'yellow!85!orange', 'yellow!80',
           'yellow!55!green', 'green!55', 'green!50!cyan', 'cyan!55!green', 'cyan!60!blue', 'blue!55',
           'blue!60!violet', 'violet!70', 'violet!85!black']


def thang_ph(danh_dau=None, vung=True, mau=True, moc_H=False, out='hoa11_thangPH', tra_bytes=False):
    """Thang pH 0–14 dạng dải ô (màu chỉ thị vạn năng nếu mau=True, xám nếu False). danh_dau: list
       (giá trị pH, nhãn) — mũi tên chỉ xuống vị trí đó, nhãn tiếng Việt in thẳng (vd [(2, 'nước chanh'),
       (7, 'nước cất')]). vung=True: ghi 3 vùng "acid · trung tính · base" dưới thang (môi trường
       trung tính đúng tại pH = 7). moc_H=True (40q): hàng trên ghi [H⁺] (mol/L) tại pH 1, 7, 14
       (10⁻¹ · 10⁻⁷ · 10⁻¹⁴) — không dùng chung với danh_dau. Hai dấu cách nhau < 2 đơn vị pH thì
       máy tự so le nhãn hai tầng. PHANH: pH trong 0…14; hai dấu không trùng giá trị."""
    ham = 'thang_ph'
    dd = list(danh_dau or [])
    vals = [v for v, _ in dd]
    for v in vals:
        if not isinstance(v, (int, float)) or not 0 <= v <= 14:
            _loi(ham, f"pH {v!r} phải trong 0…14.")
    if len(set(vals)) != len(vals):
        _loi(ham, "hai dấu trùng giá trị pH.")
    if moc_H and dd:
        _loi(ham, "moc_H và danh_dau không dùng chung (chồng hàng trên).")
    w = 0.75
    b = []
    for k in range(15):
        c = _PH_MAU[k] if mau else f"gray!{10 + 4 * k}"
        b.append(f"\\fill[{c}] ({k * w:.2f},0) rectangle ({(k + 1) * w:.2f},0.6); \\draw ({k * w:.2f},0) rectangle ({(k + 1) * w:.2f},0.6);")
        tc = 'white' if (mau and k >= 11) else 'black'
        b.append(f"\\node[font=\\small,text={tc}] at ({(k + 0.5) * w:.2f},0.3) {{{k}}};")
    truoc, tang = None, 0
    for v, t in sorted(dd):
        xx = (v + 0.5) * w
        tang = (1 - tang) if (truoc is not None and v - truoc < 2) else 0
        truoc = v
        yt = 1.35 + 0.75 * tang
        b.append(f"\\draw[-{{Stealth[length=5pt]}}] ({xx:.2f},{yt:.2f}) -- ({xx:.2f},0.68);")
        b.append(f"\\node[anchor=south,font=\\scriptsize,align=center,text width=1.6cm] at ({xx:.2f},{yt:.2f}) {{{_nhan(t)}}};")
    if moc_H:
        b.append(f"\\node[anchor=east,font=\\small] at (-0.05,0.95) {{$[\\mathrm{{H}}^+]$ (mol/L)}};")
        for v, e in ((1, '-1'), (7, '-7'), (14, '-14')):
            b.append(f"\\node[font=\\small] at ({(v + 0.5) * w:.2f},0.95) {{$10^{{{e}}}$}};")
    if vung:
        b.append(f"\\draw[<-] (0,-0.3) -- ({7 * w - 0.05:.2f},-0.3) node[midway,below,font=\\small] {{Môi trường acid}};")
        b.append(f"\\node[font=\\small,align=center] at ({7.5 * w:.2f},-0.55) {{Trung tính}};")
        b.append(f"\\draw[->] ({8 * w + 0.05:.2f},-0.3) -- ({15 * w:.2f},-0.3) node[midway,below,font=\\small] {{Môi trường base}};")
    body = r'\begin{tikzpicture}[line width=0.6pt]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  BỘ TÁCH CHẤT / ĐUN
# ═══════════════════════════════════════════════════════════════════
_KHOA_NHAN = {
    'chung_cat': ('hon_hop', 'nhiet_ke', 'sinh_han', 'binh_hung', 'nuoc_vao', 'nuoc_ra', 'da_bot', 'binh_cau', 'nguon_nhiet'),
    'hoi_luu': ('hon_hop', 'sinh_han', 'nuoc_vao', 'nuoc_ra', 'be'),
    'chung_cat_phan_doan': ('hon_hop', 'nhiet_ke', 'cot', 'sinh_han', 'binh_hung', 'nuoc_vao', 'nuoc_ra', 'da_bot', 'binh_cau', 'nguon_nhiet'),
    'loi_cuon_hoi_nuoc': ('binh_cap_hoi', 'hoi_nuoc', 'nguyen_lieu', 'hoi_ra', 'sinh_han', 'lop_tren', 'lop_duoi', 'nuoc_vao', 'nuoc_ra'),
    'ket_tinh': ('a', 'b', 'c', 'd'),
    'sac_ki_cot': ('dung_moi', 'pha_tinh', 'phan_doan'),
    'chiet': ('lop_tren', 'lop_duoi', 'pheu', 'coc'),
    'loc': ('hon_hop', 'giay_loc', 'nuoc_loc'),
    'ong_dan_nuoc_da': ('ong_A', 'ong_B', 'nuoc_da'),
}
_MAC_DINH = {
    'chung_cat': {'nhiet_ke': 'nhiệt kế', 'sinh_han': 'ống sinh hàn', 'binh_hung': 'bình hứng',
                  'nuoc_vao': 'nước vào', 'nuoc_ra': 'nước ra'},
    'hoi_luu': {'sinh_han': 'ống sinh hàn', 'nuoc_vao': 'nước vào', 'nuoc_ra': 'nước ra'},
    'chung_cat_phan_doan': {'nhiet_ke': 'nhiệt kế', 'cot': 'cột cất phân đoạn', 'sinh_han': 'ống sinh hàn',
                            'binh_hung': 'bình hứng', 'nuoc_vao': 'nước vào', 'nuoc_ra': 'nước ra', 'hon_hop': 'hỗn hợp lỏng'},
    'loi_cuon_hoi_nuoc': {'binh_cap_hoi': 'bình cấp hơi nước', 'hoi_nuoc': 'hơi nước', 'nguyen_lieu': 'nguyên liệu',
                          'hoi_ra': 'hơi nước + hơi tinh dầu', 'sinh_han': 'ống sinh hàn', 'lop_tren': 'lớp tinh dầu',
                          'lop_duoi': 'lớp nước', 'nuoc_vao': 'nước vào', 'nuoc_ra': 'nước ra'},
    'ket_tinh': {'a': 'a) hoà tan nóng', 'b': 'b) lọc nóng', 'c': 'c) làm lạnh, kết tinh', 'd': 'd) lọc thu tinh thể'},
    'sac_ki_cot': {'dung_moi': 'dung môi (pha động)', 'pha_tinh': 'pha tĩnh (silica gel)', 'phan_doan': 'phân đoạn'},
    'chiet': {'pheu': 'phễu chiết'},
    'loc': {'giay_loc': 'giấy lọc'},
    'ong_dan_nuoc_da': {'nuoc_da': 'nước đá'},
}


def _den_con(x, y):
    return (f"\\fill[orange!80] ({x:.2f},{y + 0.42:.2f}) .. controls ({x + 0.13:.2f},{y + 0.25:.2f}) and ({x + 0.09:.2f},{y + 0.08:.2f}) .. ({x:.2f},{y + 0.03:.2f}) .. controls ({x - 0.09:.2f},{y + 0.08:.2f}) and ({x - 0.13:.2f},{y + 0.25:.2f}) .. cycle;"
            f"\\draw[thuytinh] ({x:.2f},{y:.2f}) -- ({x:.2f},{y + 0.06:.2f});"
            f"\\draw[thuytinh,fill=cyan!8] ({x - 0.38:.2f},{y - 0.6:.2f}) rectangle ({x + 0.38:.2f},{y:.2f});")


def _binh_cau(x, y, r, mau, co=0.9):
    """Bình cầu tâm (x,y), cổ cao co. Trả (lệnh, đỉnh cổ y)."""
    a = math.degrees(math.asin(0.16 / r))
    s = (f"\\fill[{mau}] ({x:.2f},{y:.2f}) circle ({r * 0.98:.2f});"
         f"\\fill[white] ({x - r:.2f},{y - r * 0.05:.2f}) rectangle ({x + r:.2f},{y + r:.2f});"
         f"\\draw[thuytinh,line width=0.9pt] ({x - 0.16:.2f},{y + r + co:.2f}) -- ({x - 0.16:.2f},{y + r * math.cos(math.radians(a)):.2f}) arc ({90 + a:.1f}:{450 - a:.1f}:{r:.2f}) -- ({x + 0.16:.2f},{y + r + co:.2f});")
    return s, y + r + co


def _nhan_dan(x, y, x2, t):
    return f"\\draw[thin] ({x:.2f},{y:.2f}) -- ({x2:.2f},{y:.2f}) node[anchor={'west' if x2 >= x else 'east'},font=\\small] {{{_nhan(t)}}};"


def bo_tach_chat(kieu, nhan=None, mau=None, out='hoa11_tachChat', tra_bytes=False, dun='den'):
    """Sơ đồ dụng cụ tách / tinh chế / đun. kieu:
       'chung_cat' — bình cầu (đun) + nhiệt kế ở nhánh + ống sinh hàn dốc xuống (nước vào ở đầu THẤP,
       ra ở đầu CAO — máy vẽ đúng) + bình hứng; 'hoi_luu' — bình cầu đun + ống sinh hàn dựng đứng;
       'chiet' — phễu chiết trên giá, 2 lớp chất lỏng, cốc hứng; 'loc' — phễu + giấy lọc trên bình;
       'ong_dan_nuoc_da' — ống A (đun) nối ống dẫn chữ ∩ sang ống B ngâm cốc nước đá (điều chế, hứng ester).
       nhan: dict nhãn từng bộ phận (tiếng Việt / công thức), khoá theo kieu —
       chung_cat: hon_hop, nhiet_ke, sinh_han, binh_hung, nuoc_vao, nuoc_ra · hoi_luu: hon_hop,
       sinh_han, nuoc_vao, nuoc_ra · chiet: lop_tren, lop_duoi, pheu, coc · loc: hon_hop, giay_loc,
       nuoc_loc · ong_dan_nuoc_da: ong_A, ong_B, nuoc_da. mau: dict màu {'hon_hop'|'lop_tren'|'lop_duoi':
       tên màu của ong_nghiem}. PHANH: kieu hợp lệ; khoá nhãn lạ bị chặn; 'chiet' phải khai đủ
       lop_tren và lop_duoi (hai lớp khác nhau).
       40s: chung_cat / chung_cat_phan_doan luôn vẽ ĐÁ BỌT ở đáy bình; khoá nhãn tuỳ chọn mới 'da_bot',
       'binh_cau' (VD 'bình cầu có nhánh'), 'nguon_nhiet' (VD 'đèn cồn') — chỉ in khi người gọi khai.
       loi_cuon_hoi_nuoc: ống dẫn hơi cắm sát đáy bình nguyên liệu; nhãn hoi_ra một dòng phía trên.
       40r: dun (chỉ 'hoi_luu') — 'den' (đèn cồn, mặc định) | 'cach_thuy' (bình cầu ngâm nồi nước nóng
       trên đèn; nhãn khoá 'be', mặc định 'nồi nước nóng') — dùng cho phản ứng cần giữ nhiệt độ ≤ 100 °C."""
    ham = 'bo_tach_chat'
    if kieu not in _KHOA_NHAN:
        _loi(ham, f"kieu phải {list(_KHOA_NHAN)}.")
    nh = dict(_MAC_DINH.get(kieu, {}))
    for k, v in (nhan or {}).items():
        if k not in _KHOA_NHAN[kieu]:
            _loi(ham, f"khoá nhãn {k!r} không thuộc kieu {kieu!r} ({', '.join(_KHOA_NHAN[kieu])}).")
        nh[k] = v
    mm = {k: MAU.get(v) for k, v in (mau or {}).items() if k != 'dai'}
    for k, v in (mau or {}).items():
        if k == 'dai':                # 40r: sac_ki_cot — list 1–4 tên màu các dải (trên → dưới)
            if kieu != 'sac_ki_cot' or not isinstance(v, (list, tuple)) or not 1 <= len(v) <= 4 or any(c not in MAU for c in v):
                _loi(ham, "mau['dai'] chỉ cho sac_ki_cot: list 1–4 tên màu hợp lệ.")
            continue
        if v not in MAU:
            _loi(ham, f"màu {v!r} chưa có.")
    if kieu == 'sac_ki_cot' and mau and 'dai' in mau:
        mau = {'dai': [MAU[c] for c in mau['dai']]}
    b = []
    if kieu in ('chung_cat', 'chung_cat_phan_doan', 'loi_cuon_hoi_nuoc'):
        hai_lop = kieu == 'loi_cuon_hoi_nuoc'
        if kieu == 'loi_cuon_hoi_nuoc':      # 40r: bình cấp hơi (trái, đun) → bình nguyên liệu (không đun)
            s0, top0 = _binh_cau(-3.2, 1.3, 0.7, MAU['khong_mau'])
            b.append(s0)
            b.append(_den_con(-3.2, -0.05))
            b.append(f"\\fill[brown!60] (-3.4,{top0 - 0.1:.2f}) rectangle (-3.0,{top0 + 0.08:.2f});")
            b.append(f"\\draw[-{{Stealth}},black!60] (-3.0,{top0 + 1.05:.2f}) -- (-2.1,{top0 + 1.05:.2f}) node[midway,above,font=\\scriptsize] {{{_nhan(nh['hoi_nuoc'])}}};")
            b.append(_nhan_dan(-3.9, 1.0, -4.3, nh['binh_cap_hoi']))
            s, top = _binh_cau(0, 1.3, 0.75, MAU['khong_mau'])
            b.append(s)
            for dx, dy in ((-0.4, 0.95), (-0.1, 0.75), (0.25, 0.9), (0.4, 1.15), (-0.3, 1.25), (0.05, 1.1)):
                b.append(f"\\fill[green!55!black,rotate around={{{int(dx * 90)}:({dx:.2f},{dy:.2f})}}] ({dx:.2f},{dy:.2f}) ellipse (0.16 and 0.07);")
            b.append(_nhan_dan(0.55, 0.85, 1.15, nh['nguyen_lieu']))
            # 40s: ống dẫn hơi vẽ SAU bình (trước bị lớp tô trắng của bình che) và cắm sát đáy bình nguyên liệu
            b.append(f"\\draw[thuytinh,line width=1pt] (-3.2,{top0:.2f}) -- (-3.2,{top0 + 0.8:.2f}) -- (-0.05,{top0 + 0.8:.2f}) -- (-0.05,0.72);")
        else:
            s, top = _binh_cau(0, 1.3, 0.75, mm.get('hon_hop', 'dd'))
            b.append(s)
            b.append(_den_con(0, -0.05))
            # 40s: đá bọt (viên xốp nhỏ ở đáy bình, chống sôi trào) — luôn vẽ
            for dx, dy, g in ((-0.28, 0.72, 10), (-0.05, 0.66, -25), (0.2, 0.7, 40), (0.05, 0.8, 0)):
                b.append(f"\\fill[gray!55,rotate around={{{g}:({dx:.2f},{dy:.2f})}}] ({dx - 0.07:.2f},{dy - 0.045:.2f}) -- ({dx + 0.06:.2f},{dy - 0.05:.2f}) -- ({dx + 0.08:.2f},{dy + 0.03:.2f}) -- ({dx - 0.01:.2f},{dy + 0.06:.2f}) -- ({dx - 0.08:.2f},{dy + 0.02:.2f}) -- cycle;")
            if nh.get('da_bot'):
                b.append(_nhan_dan(0.25, 0.72, 1.3, nh['da_bot']))
            if nh.get('binh_cau'):
                b.append(_nhan_dan(-0.16, top - 0.45, -1.2, nh['binh_cau']))
            if nh.get('nguon_nhiet'):
                b.append(_nhan_dan(0.38, -0.35, 1.0, nh['nguon_nhiet']))
        if kieu == 'chung_cat_phan_doan':    # 40r: cột cất phân đoạn có hạt đệm
            b.append(f"\\draw[thuytinh,line width=0.9pt] (-0.2,{top:.2f}) rectangle (0.2,{top + 1.7:.2f});")
            for k in range(14):
                b.append(f"\\draw[gray!60] ({-0.1 + 0.1 * (k % 3):.2f},{top + 0.15 + 0.11 * k:.2f}) circle (0.045);")
            b.append(_nhan_dan(-0.2, top + 0.85, -0.9, nh['cot']))
            top += 1.7
        b.append(f"\\draw[thuytinh,line width=0.9pt] (-0.16,{top:.2f}) -- (-0.16,{top + 0.55:.2f}) (0.16,{top:.2f}) -- (0.16,{top + 0.3:.2f}) -- (1.0,{top - 0.15:.2f});")
        b.append(f"\\fill[brown!60] (-0.2,{top + 0.45:.2f}) rectangle (0.2,{top + 0.62:.2f});")
        if not hai_lop:
            b.append(f"\\draw[thuytinh] (0,{top + 1.5:.2f}) -- (0,{top + 0.05:.2f}); \\fill[red!70] (0,{top + 0.05:.2f}) circle (0.05);")
        else:
            b.append(f"\\node[font=\\scriptsize,anchor=west] at (0.15,{top + 1.2:.2f}) {{{_nhan(nh['hoi_ra'])} $\\rightarrow$}};")   # 40s: một dòng, không đè ống dẫn
        # sinh hàn: từ (1.0, top-0.15) dốc xuống tới (3.6, top-1.6)
        x0, y0, x1, y1 = 1.0, top - 0.15, 4.0, top - 1.75
        if kieu == 'chung_cat_phan_doan':   # 40r: giữ bình hứng thấp như chưng cất thường
            x1, y1 = 5.2, top - 1.75 - 1.7
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        px, py = -uy * 0.2, ux * 0.2
        b.append(f"\\draw[thuytinh,line width=0.9pt,fill=cyan!12] ({x0 + 0.35 * ux + px:.2f},{y0 + 0.35 * uy + py:.2f}) -- ({x1 - 0.35 * ux + px:.2f},{y1 - 0.35 * uy + py:.2f}) -- ({x1 - 0.35 * ux - px:.2f},{y1 - 0.35 * uy - py:.2f}) -- ({x0 + 0.35 * ux - px:.2f},{y0 + 0.35 * uy - py:.2f}) -- cycle;")
        b.append(f"\\draw[thuytinh,line width=0.9pt] ({x0:.2f},{y0:.2f}) -- ({x1 + 0.25 * ux:.2f},{y1 + 0.25 * uy:.2f});")
        # nước vào ở đầu thấp (gần x1), ra ở đầu cao (gần x0)
        xa, ya = x1 - 0.95 * ux - px, y1 - 0.95 * uy - py
        xr, yr = x0 + 0.6 * ux + px, y0 + 0.6 * uy + py
        b.append(f"\\draw[thuytinh,line width=0.9pt] ({xa:.2f},{ya:.2f}) -- ({xa:.2f},{ya - 0.4:.2f});")
        b.append(f"\\draw[-{{Stealth}},blue!60] ({xa:.2f},{ya - 0.85:.2f}) -- ({xa:.2f},{ya - 0.45:.2f});")
        b.append(f"\\node[anchor=north,font=\\scriptsize] at ({xa:.2f},{ya - 0.85:.2f}) {{{_nhan(nh['nuoc_vao'])}}};")
        b.append(f"\\draw[thuytinh,line width=0.9pt] ({xr:.2f},{yr:.2f}) -- ({xr:.2f},{yr + 0.4:.2f});")
        b.append(f"\\draw[-{{Stealth}},blue!60] ({xr:.2f},{yr + 0.45:.2f}) -- ({xr:.2f},{yr + 0.85:.2f});")
        b.append(f"\\node[anchor=south,font=\\scriptsize] at ({xr:.2f},{yr + 0.85:.2f}) {{{_nhan(nh['nuoc_ra'])}}};")
        # bình hứng (bình tam giác)
        xh = x1 + 0.25 * ux
        b.append(f"\\draw[thuytinh,line width=0.9pt,fill=white] ({xh - 0.15:.2f},{y1 - 0.1:.2f}) -- ({xh - 0.15:.2f},{y1 - 0.4:.2f}) -- ({xh - 0.6:.2f},-0.6) -- ({xh + 0.6:.2f},-0.6) -- ({xh + 0.15:.2f},{y1 - 0.4:.2f}) -- ({xh + 0.15:.2f},{y1 - 0.1:.2f});")
        b.append(f"\\fill[cyan!15] ({xh - 0.55:.2f},-0.55) -- ({xh + 0.55:.2f},-0.55) -- ({xh + 0.4:.2f},-0.25) -- ({xh - 0.4:.2f},-0.25) -- cycle;")
        if hai_lop:   # 40r: tinh dầu nhẹ hơn nước — lớp vàng ở TRÊN
            b.append(f"\\fill[yellow!55] ({xh - 0.4:.2f},-0.25) -- ({xh + 0.4:.2f},-0.25) -- ({xh + 0.31:.2f},-0.06) -- ({xh - 0.31:.2f},-0.06) -- cycle;")
            b.append(_nhan_dan(xh + 0.33, -0.12, xh + 1.0, nh['lop_tren']))
            b.append(_nhan_dan(xh + 0.5, -0.48, xh + 1.0, nh['lop_duoi']))
        else:
            b.append(_nhan_dan(0, top + 1.2, -0.9, nh['nhiet_ke']))
        b.append(f"\\node[font=\\small,anchor=south west] at ({(x0 + x1) / 2 + 0.25:.2f},{(y0 + y1) / 2 + 0.25:.2f}) {{{_nhan(nh['sinh_han'])}}};")
        if not hai_lop:
            b.append(_nhan_dan(xh + 0.45, -0.45, xh + 1.0, nh['binh_hung']))
        if nh.get('hon_hop') and not hai_lop:
            b.append(_nhan_dan(-0.5, 1.0, -1.2, nh['hon_hop']))
    elif kieu == 'hoi_luu':
        if dun not in ('den', 'cach_thuy'):
            _loi(ham, "dun phải 'den' | 'cach_thuy'.")
        s, top = _binh_cau(0, 1.3, 0.75, mm.get('hon_hop', 'dd'), co=0.5)
        b.append(s)
        if dun == 'cach_thuy':
            b.append(r"\begin{scope}\clip (-1.1,0.3) rectangle (1.1,1.55);\fill[red!10,even odd rule] (-1.1,0.3) rectangle (1.1,1.55) (0,1.3) circle (0.76);\end{scope}")
            b.append(s[s.index('\\draw[thuytinh'):])
            b.append(r"\draw[gray!60] (-1.1,1.55) -- (-0.7,1.55) (0.7,1.55) -- (1.1,1.55);")
            b.append(r"\draw[gray!70!black,line width=1.1pt] (-1.1,1.85) -- (-1.1,0.3) -- (1.1,0.3) -- (1.1,1.85);")
            b.append(_den_con(0, -0.2))
            b.append(_nhan_dan(1.1, 0.75, 1.5, nh.get('be') or 'nồi nước nóng'))
        else:
            b.append(_den_con(0, -0.05))
        b.append(f"\\draw[thuytinh,line width=0.9pt,fill=cyan!12] (-0.3,{top + 0.3:.2f}) rectangle (0.3,{top + 2.6:.2f});")
        b.append(f"\\draw[thuytinh,line width=0.9pt] (-0.1,{top:.2f}) -- (-0.1,{top + 2.9:.2f}) (0.1,{top:.2f}) -- (0.1,{top + 2.9:.2f});")
        b.append(f"\\draw[thuytinh,line width=0.9pt] (0.3,{top + 0.55:.2f}) -- (0.75,{top + 0.55:.2f}) (0.3,{top + 2.35:.2f}) -- (0.75,{top + 2.35:.2f});")
        b.append(f"\\draw[-{{Stealth}},blue!60] (1.15,{top + 0.55:.2f}) -- (0.8,{top + 0.55:.2f}) node[pos=0,anchor=west,font=\\scriptsize,text=black] {{{_nhan(nh['nuoc_vao'])}}};")
        b.append(f"\\draw[-{{Stealth}},blue!60] (0.8,{top + 2.35:.2f}) -- (1.15,{top + 2.35:.2f}) node[anchor=west,font=\\scriptsize,text=black] {{{_nhan(nh['nuoc_ra'])}}};")
        b.append(_nhan_dan(-0.3, top + 1.45, -0.9, nh['sinh_han']))
        if nh.get('hon_hop'):
            b.append(_nhan_dan(-0.5, 1.0, -1.2, nh['hon_hop']))
    elif kieu == 'chiet':
        if not nh.get('lop_tren') or not nh.get('lop_duoi'):
            _loi(ham, "kieu 'chiet' phải khai nhãn lop_tren và lop_duoi.")
        if nh['lop_tren'] == nh['lop_duoi']:
            _loi(ham, "hai lớp chiết phải là hai chất khác nhau.")
        ct, cd = mm.get('lop_tren', MAU['vang_nhat']), mm.get('lop_duoi', MAU['khong_mau'])
        b.append(r"\fill[gray!70] (-1.6,-0.6) rectangle (-1.48,4.6); \fill[gray!55] (-2.0,-0.75) rectangle (-1.0,-0.6);")
        b.append(r"\draw[gray!70!black,line width=1.4pt] (-1.48,2.55) -- (-0.75,2.55);")
        b.append(f"\\fill[{cd}] (-0.5,2.55) -- (0.5,2.55) -- (0.08,1.15) -- (-0.08,1.15) -- cycle;")
        b.append(f"\\fill[{ct}] (-0.62,2.95) -- (0.62,2.95) -- (0.5,2.55) -- (-0.5,2.55) -- cycle;")
        b.append(r"\draw[gray!60] (-0.5,2.55) -- (0.5,2.55);")
        b.append(r"\draw[thuytinh,line width=0.9pt] (-0.15,4.1) -- (-0.15,3.85) .. controls (-0.9,3.6) and (-0.85,3.0) .. (-0.08,1.15) -- (-0.08,0.55) -- (-0.03,0.35);")
        b.append(r"\draw[thuytinh,line width=0.9pt] (0.15,4.1) -- (0.15,3.85) .. controls (0.9,3.6) and (0.85,3.0) .. (0.08,1.15) -- (0.08,0.55) -- (0.03,0.35);")
        b.append(r"\fill[brown!60] (-0.18,4.0) rectangle (0.18,4.25); \draw[fill=gray!30] (-0.25,0.9) rectangle (0.25,1.0);")
        b.append(r"\draw[thuytinh,line width=0.9pt] (-0.6,0.35) -- (-0.6,-0.6) -- (0.6,-0.6) -- (0.6,0.35);")
        b.append(f"\\fill[{cd}] (-0.58,-0.58) rectangle (0.58,-0.25);")
        b.append(_nhan_dan(0.55, 2.78, 1.2, nh['lop_tren']))
        b.append(_nhan_dan(0.32, 2.0, 1.2, nh['lop_duoi']))
        b.append(_nhan_dan(0.4, 3.6, 1.2, nh['pheu']))
        if nh.get('coc'):
            b.append(_nhan_dan(0.6, -0.2, 1.2, nh['coc']))
    elif kieu == 'loc':
        b.append(r"\draw[thuytinh,line width=0.9pt,fill=white] (-0.9,2.6) -- (-0.08,1.4) -- (-0.08,0.7) (0.9,2.6) -- (0.08,1.4) -- (0.08,0.9);")
        b.append(r"\draw[gray!60,line width=0.7pt] (-0.75,2.45) -- (0,1.5) -- (0.75,2.45);")
        b.append(f"\\fill[{mm.get('hon_hop', MAU['trang_duc'])}] (-0.45,2.05) -- (0.45,2.05) -- (0,1.55) -- cycle;")
        b.append(r"\draw[thuytinh,line width=0.9pt] (-0.2,1.0) -- (-0.2,0.6) -- (-0.75,-0.6) -- (0.75,-0.6) -- (0.2,0.6) -- (0.2,1.0);")
        b.append(r"\fill[cyan!12] (-0.68,-0.55) -- (0.68,-0.55) -- (0.5,-0.15) -- (-0.5,-0.15) -- cycle;")
        b.append(_nhan_dan(0.65, 2.3, 1.3, nh['giay_loc']))
        if nh.get('hon_hop'):
            b.append(_nhan_dan(0.3, 1.85, 1.3, nh['hon_hop']))
        if nh.get('nuoc_loc'):
            b.append(_nhan_dan(0.55, -0.35, 1.3, nh['nuoc_loc']))
    elif kieu == 'ket_tinh':          # 40r: 4 bước a–d xếp ngang
        def tam_giac(x, y0=-0.6, cao=1.6, co=0.18, rong=0.75):
            return (f"\\draw[thuytinh,line width=0.9pt,fill=white] ({x - co:.2f},{y0 + cao:.2f}) -- ({x - co:.2f},{y0 + cao - 0.35:.2f}) -- ({x - rong:.2f},{y0:.2f}) -- ({x + rong:.2f},{y0:.2f}) -- ({x + co:.2f},{y0 + cao - 0.35:.2f}) -- ({x + co:.2f},{y0 + cao:.2f});")
        # a) bình cầu + sinh hàn hồi lưu, đun
        s, top = _binh_cau(0, 1.3, 0.6, MAU['vang_nhat'], co=0.4)
        b.append(s + _den_con(0, 0.05))
        b.append(f"\\draw[thuytinh,line width=0.9pt,fill=cyan!12] (-0.25,{top + 0.25:.2f}) rectangle (0.25,{top + 2.1:.2f});")
        b.append(f"\\draw[thuytinh,line width=0.9pt] (-0.08,{top:.2f}) -- (-0.08,{top + 2.35:.2f}) (0.08,{top:.2f}) -- (0.08,{top + 2.35:.2f});")
        b.append(f"\\draw[-{{Stealth}},blue!60] (0.75,{top + 0.45:.2f}) -- (0.27,{top + 0.45:.2f}); \\draw[-{{Stealth}},blue!60] (-0.27,{top + 1.9:.2f}) -- (-0.75,{top + 1.9:.2f});")
        # b) phễu lọc + bình tam giác, cặn vàng trên giấy lọc
        x = 2.6
        b.append(tam_giac(x))
        b.append(f"\\draw[thuytinh,line width=0.9pt,fill=white] ({x - 0.75:.2f},2.6) -- ({x - 0.07:.2f},1.6) -- ({x - 0.07:.2f},0.9) ({x + 0.75:.2f},2.6) -- ({x + 0.07:.2f},1.6) -- ({x + 0.07:.2f},1.05);")
        b.append(f"\\draw[gray!60] ({x - 0.62:.2f},2.48) -- ({x:.2f},1.7) -- ({x + 0.62:.2f},2.48);")
        b.append(f"\\fill[yellow!70!orange] ({x - 0.22:.2f},1.98) -- ({x + 0.22:.2f},1.98) -- ({x:.2f},1.75) -- cycle;")
        b.append(f"\\fill[yellow!20] ({x - 0.68:.2f},-0.55) -- ({x + 0.68:.2f},-0.55) -- ({x + 0.5:.2f},-0.2) -- ({x - 0.5:.2f},-0.2) -- cycle;")
        # c) bình tam giác đậy nút trong chậu đá, tinh thể trắng
        x = 5.2
        b.append(f"\\fill[cyan!12] ({x - 1.05:.2f},-0.65) rectangle ({x + 1.05:.2f},0.35);")
        b.append(tam_giac(x, -0.55, 1.5))
        b.append(f"\\fill[brown!60] ({x - 0.2:.2f},0.85) rectangle ({x + 0.2:.2f},1.05);")
        for k in range(9):
            b.append(f"\\draw[gray!60!black,fill=white] ({x - 0.5 + 0.12 * k:.2f},{-0.5 + 0.05 * (k % 2):.2f}) rectangle ({x - 0.42 + 0.12 * k:.2f},{-0.42 + 0.05 * (k % 2):.2f});")
        b.append(f"\\draw[gray!70!black,line width=1pt] ({x - 1.05:.2f},0.6) -- ({x - 1.05:.2f},-0.65) -- ({x + 1.05:.2f},-0.65) -- ({x + 1.05:.2f},0.6);")
        for dx, dy in ((-0.9, -0.3), (0.82, -0.1), (-0.85, 0.15), (0.85, 0.2)):
            b.append(f"\\draw[cyan!60!black,fill=white] ({x + dx - 0.08:.2f},{dy:.2f}) rectangle ({x + dx + 0.08:.2f},{dy + 0.15:.2f});")
        # d) phễu Buchner trên bình lọc hút (có vòi nhánh)
        x = 7.8
        b.append(tam_giac(x))
        b.append(f"\\draw[thuytinh,line width=0.9pt] ({x + 0.18:.2f},0.75) -- ({x + 0.7:.2f},0.75);")
        b.append(f"\\draw[thuytinh,line width=0.9pt,fill=white] ({x - 0.55:.2f},2.3) -- ({x - 0.5:.2f},1.6) -- ({x + 0.5:.2f},1.6) -- ({x + 0.55:.2f},2.3) ({x - 0.1:.2f},1.6) -- ({x - 0.1:.2f},0.85) ({x + 0.1:.2f},1.6) -- ({x + 0.1:.2f},0.85);")
        b.append(f"\\fill[brown!60] ({x - 0.2:.2f},1.0) rectangle ({x + 0.2:.2f},1.2);")
        for k in range(7):
            b.append(f"\\draw[gray!60!black,fill=white] ({x - 0.42 + 0.12 * k:.2f},1.65) rectangle ({x - 0.34 + 0.12 * k:.2f},1.73);")
        for k, xx in enumerate((0, 2.6, 5.2, 7.8)):
            b.append(f"\\node[anchor=north,font=\\small,align=center,text width=2.3cm] at ({xx:.2f},-0.85) {{{_nhan(nh['abcd'[k]])}}};")
    elif kieu == 'sac_ki_cot':        # 40r: cột sắc kí — dải màu tách ở độ cao khác nhau
        dai = list((mau or {}).get('dai') or []) if isinstance(mau, dict) else []
        b.append(r"\fill[gray!70] (-1.4,-0.6) rectangle (-1.28,5.2); \fill[gray!55] (-1.8,-0.75) rectangle (-0.8,-0.6);")
        b.append(r"\draw[gray!70!black,line width=1.4pt] (-1.28,3.0) -- (-0.25,3.0);")
        b.append(r"\fill[cyan!10] (-0.25,3.7) rectangle (0.25,4.3);")
        b.append(r"\fill[gray!15] (-0.25,1.15) rectangle (0.25,3.7);")
        for k, c in enumerate(dai[:4]):
            y = 3.35 - k * 0.6
            b.append(f"\\fill[{c}] (-0.25,{y - 0.18:.2f}) rectangle (0.25,{y + 0.1:.2f});")
        b.append(r"\draw[thuytinh,line width=0.9pt] (-0.25,4.9) -- (-0.25,1.15) -- (-0.06,0.85) -- (-0.06,0.35) (0.25,4.9) -- (0.25,1.15) -- (0.06,0.85) -- (0.06,0.35);")
        b.append(r"\fill[red!70] (-0.22,0.55) rectangle (0.22,0.68);")
        b.append(r"\draw[thuytinh,line width=0.9pt] (-0.5,0.2) -- (-0.5,-0.6) -- (0.5,-0.6) -- (0.5,0.2);")
        b.append(r"\fill[%s] (-0.48,-0.58) rectangle (0.48,-0.35);" % (dai[-1] if dai else 'cyan!12'))
        b.append(_nhan_dan(0.25, 4.0, 0.9, nh['dung_moi']))
        b.append(_nhan_dan(0.25, 2.0, 0.9, nh['pha_tinh']))
        b.append(_nhan_dan(0.5, -0.45, 0.9, nh['phan_doan']))
    else:  # ong_dan_nuoc_da
        b += _mot_ong(0, {'lop': [{'mau': (mau or {}).get('hon_hop', 'khong_mau'), 'cao': 0.3}], 'dun': True, 'nut': True}, 0, ham)
        b += _mot_ong(2.6, {'lop': [{'mau': 'khong_mau', 'cao': 0.12}], 'ngam': {'loai': 'nuoc_da'}}, 1, ham)
        b.append(r"\draw[thuytinh,line width=1.0pt] (0,2.3) -- (0,3.3) -- (2.6,3.3) -- (2.6,0.7);")
        b.append(r"\node[font=\small] at (0,3.6) {A}; \node[font=\small] at (2.6,3.6) {B};")
        if nh.get('ong_A'):
            b.append(_nhan_dan(-0.27, 0.45, -0.85, nh['ong_A']))
        if nh.get('ong_B'):
            b.append(_nhan_dan(2.87, 2.0, 3.4, nh['ong_B']))
        b.append(_nhan_dan(3.22, 0.6, 3.6, nh['nuoc_da']))
    body = r'\begin{tikzpicture}[line join=round]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)
