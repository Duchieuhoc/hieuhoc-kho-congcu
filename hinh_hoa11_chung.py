#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# hinh_hoa11_chung.py — MODULE DÙNG CHUNG Hóa học 11 (KNTT), Hữu cơ CH03–CH06
#   (và Vô cơ CH01–CH02 cho đồ thị, sơ đồ, bộ chuẩn độ). Dùng lại được cho Hóa 12.
#   Hàm KHAI NGHĨA (generator một-phát, Đ5.9 — AI Soạn KHÔNG cho toạ độ):
#     • cong_thuc_khung  : công thức cấu tạo từ SMILES (khung / thu gọn / đầy đủ),
#                          PHANH hoá trị + đối chiếu CTPT; đồng phân hình học (/ \)
#     • vong_benzene     : vòng benzene + nhóm thế theo VỊ TRÍ (gọi cong_thuc_khung)
#     • so_do_chuyen_hoa : sơ đồ chuỗi / vòng kín / phân nhánh / lưới, điều kiện trên–dưới mũi tên
#     • so_do_ung_dung   : sơ đồ toả (ô tâm + n nhánh) — chữ tiếng Việt in thẳng
#     • pho_IR           : phổ hồng ngoại; PHANH đỉnh có nhãn nhóm phải nằm trong Bảng 10.2 SGK (P7)
#     • pho_MS           : phổ khối lượng; PHANH M⁺ = m/z lớn nhất, đỉnh cao nhất 100 % (P8)
#     • do_thi_duong     : đồ thị đường nhiều dãy (vd t_s theo số C); PHANH đơn điệu khai báo
#     • do_thi_cot       : biểu đồ cột
#     • bo_chuan_do      : giá + burette + bình tam giác (chuẩn độ acid–base)
#   Render: XeLaTeX + Latin Modern (chữ tiếng Việt in thẳng trong hình). Thiếu xelatex → raise
#   (cài: apt-get install texlive-xetex texlive-pictures texlive-latex-extra).
#   [40o ĐỀ XUẤT · nối 40n (444d059)] Ông Bụt (Hóa THPT) 2026-12-05.
#   ADDITIVE — module riêng, KHÔNG đụng hieuhoc_template.js / hinh_core.py / module khác.
# ═══════════════════════════════════════════════════════════════════
import math
import os
import re
import shutil
import subprocess

LOP_MODULE = [11, 12]
CUA_RENDER = {'cong_thuc_khung', 'vong_benzene', 'so_do_chuyen_hoa', 'so_do_ung_dung',
              'pho_IR', 'pho_MS', 'do_thi_duong', 'do_thi_cot', 'bo_chuan_do'}

_PRE = (r'\documentclass[border=5pt]{standalone}'
        r'\usepackage{fontspec}\setmainfont{Latin Modern Roman}'
        r'\usepackage{amsmath}\usepackage{tikz}\usepackage{pgfplots}\pgfplotsset{compat=1.16,/pgf/number format/use comma,/pgf/number format/1000 sep={}}'
        r'\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric,patterns}'
        r'\definecolor{thuytinh}{RGB}{70,90,110}'
        r'\definecolor{dd}{RGB}{225,235,200}'
        r'\definecolor{nenhop}{RGB}{235,242,250}'
        r'\begin{document}')


def _loi(ham, msg):
    raise ValueError(f"[PHANH {ham}] {msg}")


def _xuat(body, out, tra_bytes=False, dpi=200, ham='render'):
    """Biên dịch thân tikzpicture (đã gồm \\begin{tikzpicture}…) bằng XeLaTeX → PNG."""
    if shutil.which('xelatex') is None:
        _loi(ham, "máy thiếu xelatex — cài: apt-get install -y texlive-xetex texlive-pictures "
                  "texlive-latex-extra (chữ tiếng Việt trong hình cần XeLaTeX).")
    tex = _PRE + body + r'\end{document}'
    for e in ('.pdf', '-1.png', '.log'):
        try:
            os.remove(f'/tmp/{out}{e}')
        except OSError:
            pass
    open(f'/tmp/{out}.tex', 'w').write(tex)
    subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', f'{out}.tex'],
                   cwd='/tmp', capture_output=True)
    if not os.path.exists(f'/tmp/{out}.pdf'):
        log = open(f'/tmp/{out}.log', errors='ignore').read() if os.path.exists(f'/tmp/{out}.log') else ''
        m = re.search(r'^! .*$', log, re.M)
        raise RuntimeError(f"[{ham}] biên dịch TikZ lỗi: {m.group(0) if m else 'không rõ'} (xem /tmp/{out}.log)")
    subprocess.run(['pdftoppm', '-png', '-r', str(dpi), '-singlefile', f'{out}.pdf', f'{out}-1'],
                   cwd='/tmp', capture_output=True)
    png = f'/tmp/{out}-1.png'
    if not os.path.exists(png):
        raise RuntimeError(f"[{ham}] pdftoppm không ra ảnh.")
    return open(png, 'rb').read() if tra_bytes else png


# ── NHÃN: công thức hoá học → chỉ số dưới; chữ tiếng Việt giữ nguyên ──────────
_SUBU = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')
_SUPU = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻', '0123456789+-')
_SUPA = str.maketrans('0123456789+-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')     # 40t
_RE_CT = re.compile(r"^(?:\[|\]|\(|\)|[A-Z][a-z]?′?|\d+|[₀-₉]+|[⁰-⁹¹²³⁺⁻]+|[+\-]$|·|=|≡|–)+$")   # 40r: +¹²³ (Latin-1)
_NGUYEN_TO = set('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Cr Mn Fe Co Ni Cu Zn Br Ag I Ba Pb Hg Sn Au Pt R X'.split())


def _la_cong_thuc(tok):
    if '^' in tok:                              # 40t: 'Hg2^2+' — '^' ép điện tích
        tok = tok.replace('^', '')
    if not _RE_CT.match(tok) or not re.search(r'[A-Z]', tok):
        return False
    if re.fullmatch(r'[RX]\d{2,}', tok):      # 40r: mã chất làm lạnh R32, R410… là chữ, không phải công thức
        return False
    for el in re.findall(r'[A-Z][a-z]?', tok):
        if el not in _NGUYEN_TO:
            return False
    # phải có chỉ số / điện tích / liên kết, hoặc ≥ 2 kí hiệu — tránh bắt chữ "C", "A"
    return bool(re.search(r'[\d₀-₉⁺⁻+\-=≡–]', tok[1:]) or len(re.findall(r'[A-Z]', tok)) >= 2)


def _ct_math(tok):
    """'CH3COOH' → '$\\mathrm{CH_{3}COOH}$'; 'Na⁺' → '$\\mathrm{Na^{+}}$'."""
    t = tok.translate(_SUBU)
    # 40t: điện tích ion viết ASCII — 'SO42-' → SO₄²⁻, 'Hg2+' → Hg²⁺, 'Fe3+' → Fe³⁺; 'NH4+'/'NO3-' giữ chỉ số.
    #      Quy tắc: ion đơn nguyên tử (1 kí hiệu + 1 chữ số + dấu) → chữ số là điện tích;
    #      ≥ 2 chữ số liền trước dấu ở cuối → chữ số CUỐI là điện tích. Viết '^' để ép: 'Hg2^2+' → Hg₂²⁺.
    m_ion = re.fullmatch(r'(.*?)\^(\d*[+\-])', t)
    if m_ion:
        t = m_ion.group(1) + m_ion.group(2).translate(_SUPA)
    elif re.fullmatch(r'[A-Z][a-z]?\d[+\-]', t) or re.fullmatch(r'.*\]\d[+\-]', t):
        t = t[:-2] + t[-2:].translate(_SUPA)
    elif re.fullmatch(r'.*[A-Za-z)\]]\d{2,}[+\-]', t):
        t = t[:-2] + t[-2:].translate(_SUPA)
    out = ''
    i = 0
    while i < len(t):
        c = t[i]
        if c in '0123456789' and i > 0 and (t[i - 1].isalpha() or t[i - 1] in ')]'):   # 40r: chỉ chữ số ASCII (² ³ là mũ)
            j = i
            while j < len(t) and t[j] in '0123456789':
                j += 1
            out += '_{' + t[i:j] + '}'
            i = j
            continue
        if c in '0123456789':        # hệ số đứng đầu: 2H2O
            out += c
        elif c in '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻':
            j = i
            while j < len(t) and t[j] in '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻':
                j += 1
            out += '^{' + t[i:j].translate(_SUPU) + '}'
            i = j
            continue
        elif c in '+-' and i == len(t) - 1:
            out += '^{' + c + '}'
        elif c in '–-':
            out += '{-}'
        elif c == '=':
            out += '{=}'
        elif c == '≡':
            out += r'{\equiv}'
        elif c == '·':
            out += r'\cdot '
        elif c in '[]':
            out += c
        elif c == '′':
            out += "'"
        else:
            out += c
        i += 1
    return r'$\mathrm{' + out + '}$'


def _nhan(s):
    """Nhãn tự do: tách theo khoảng trắng; token là công thức → in chỉ số; còn lại giữ chữ.
       Có sẵn '$' → coi như người gọi tự viết LaTeX, giữ nguyên."""
    if s is None:
        return ''
    s = str(s)
    if '$' in s:
        return s
    toks = re.split(r'(\s+|/|,)', s)
    out = []
    bo = set()
    for ki, t in enumerate(toks):
        if ki in bo:
            continue
        if t in ('-', '−', '–') and ki + 2 < len(toks) and toks[ki + 1].isspace() and _la_cong_thuc(toks[ki + 2]):
            out.append('–')                                     # 40t: '- H2O' (dấu tách rời) → '–H₂O'
            bo.add(ki + 1)
            continue
        m_omp = re.fullmatch(r'(o|m|p|cis|trans)-([A-Za-z\[(].*)', t) if t else None
        if m_omp:                                               # 40t: tiền tố o-/m-/p-/cis-/trans- in nghiêng
            r_ = m_omp.group(2)
            out.append(r'\textit{' + m_omp.group(1) + '}-' + (_ct_math(r_) if _la_cong_thuc(r_) else _nhan(r_)))
            continue
        m_tt = re.fullmatch(r'(.+)\((s|l|g|aq)\)', t) if t else None
        if m_tt and _la_cong_thuc(m_tt.group(1)):               # 40u: trạng thái 'NaHCO3(s)', 'NH4Cl(aq)'
            out.append(_ct_math(m_tt.group(1)) + '(' + m_tt.group(2) + ')')
            continue
        m_dau = re.fullmatch(r'([+\-−])(.+)', t) if t else None
        m_pol = re.fullmatch(r'\((.+)\)([nmx])', t) if t else None
        if t and _la_cong_thuc(t):
            out.append(_ct_math(t))
        elif m_dau and _la_cong_thuc(m_dau.group(2)):          # 40r: '+H2O', '-HBr' viết liền dấu
            out.append(('–' if m_dau.group(1) in '-−' else '+') + _ct_math(m_dau.group(2)))
        elif m_pol and _la_cong_thuc(m_pol.group(1)):          # 40r: '(C6H10O5)n' — mắt xích polymer
            out.append(_ct_math('(' + m_pol.group(1) + ')')[:-1] + '_{' + m_pol.group(2) + '}$')
        else:
            t = (t.replace('α', r'$\alpha$').replace('β', r'$\beta$').replace('γ', r'$\gamma$')
                  .replace('δ', r'$\delta$').replace('ω', r'$\omega$'))   # 40r: Latin Modern thiếu chữ Hy Lạp
            t = re.sub(r"(?<=[A-Za-z0-9)])(″|′′|'')", r"$''$", t)          # 40t: R″
            t = re.sub(r"(?<=[A-Za-z0-9)])(′|')", r"$'$", t)                 # 40t: R′ — dấu phẩy trên (prime), không thành nháy ’
            out.append(t.replace('%', r'\%').replace('&', r'\&').replace('#', r'\#')
                       .replace('°', r'\textdegree{}').replace('→', r'$\rightarrow$')
                       .replace('−', '-'))
    return ''.join(out)


def _so(v, chu_so=None):
    """Số kiểu Việt Nam: dấu phẩy thập phân."""
    if chu_so is None:
        t = (f'{v:.6f}'.rstrip('0').rstrip('.')) if isinstance(v, float) else str(v)
    else:
        t = f'{v:.{chu_so}f}'
    return t.replace('.', '{,}')


# ═══════════════════════════════════════════════════════════════════
#  CÔNG THỨC CẤU TẠO TỪ SMILES (tập con SGK)
# ═══════════════════════════════════════════════════════════════════
_HOA_TRI = {'C': 4, 'N': 3, 'O': 2, 'S': 2, 'P': 3, 'F': 1, 'Cl': 1, 'Br': 1, 'I': 1, 'H': 1}
_RE_TOKEN = re.compile(r"Cl|Br|\[[^\]]+\]|[BCNOSPFIH]|[cnos]|[=#\-/\\()]|%\d\d|\d|\.|\*")   # 40u: '*' đầu mắt xích


class _Mol:
    def __init__(self):
        self.at = []          # dict: el, arom, charge, hx (H tường minh hoặc None)
        self.bd = {}          # (i,j) i<j → bậc (1, 2, 3, 1.5)
        self.thu_tu = {}      # i → danh sách hàng xóm theo thứ tự viết SMILES
        self.dong_vong = []   # các liên kết đóng vòng (i,j)
        self.stereo = {}      # (i,j) theo chiều viết → '/' | '\\'

    def ke(self, i):
        return self.thu_tu.get(i, [])

    def bac(self, i, j):
        return self.bd[(min(i, j), max(i, j))]

    def them_lk(self, i, j, b):
        k = (min(i, j), max(i, j))
        if k in self.bd or i == j:
            raise ValueError("liên kết lặp")
        self.bd[k] = b
        self.thu_tu.setdefault(i, []).append(j)
        self.thu_tu.setdefault(j, []).append(i)


def _doc_smiles(s, ham, sao=False):
    M = _Mol()
    toks = _RE_TOKEN.findall(s)
    if ''.join(toks) != s or (not sao and any(t in ('*', '[*]') for t in toks)):
        _loi(ham, f"SMILES {s!r} có kí tự ngoài tập hỗ trợ (C N O S P F Cl Br I, c vòng thơm, "
                  f"= # / \\ ( ) số đóng vòng, [O-] [NH4+]…).")
    truoc, nhanh, vong = None, [], {}
    lk, sp = None, None
    for t in toks:
        if t == '(':
            nhanh.append(truoc)
            continue
        if t == ')':
            if not nhanh:
                _loi(ham, f"SMILES {s!r}: ngoặc ')' thừa.")
            truoc = nhanh.pop()
            continue
        if t in '-=#':
            lk = {'-': 1, '=': 2, '#': 3}[t]
            continue
        if t in '/\\':
            lk, sp = 1, t
            continue
        if t == '.':
            _loi(ham, "SMILES nhiều mảnh (dấu '.') chưa hỗ trợ — vẽ từng chất riêng.")
        if t.isdigit() or t.startswith('%'):
            n = t.lstrip('%')
            if truoc is None:
                _loi(ham, f"SMILES {s!r}: số đóng vòng đứng đầu.")
            if n in vong:
                j, b0 = vong.pop(n)
                b = lk or b0
                if b is None:
                    b = 1.5 if (M.at[j]['arom'] and M.at[truoc]['arom']) else 1
                M.them_lk(j, truoc, b)
                M.dong_vong.append((j, truoc))
            else:
                vong[n] = (truoc, lk)
            lk = None
            continue
        # nguyên tử
        if t in ('*', '[*]'):                    # 40u: điểm cắt mắt xích (chỉ qua mat_xich_polymer)
            M.at.append({'el': '*', 'arom': False, 'q': 0, 'hx': 0})
            i = len(M.at) - 1
            if truoc is not None:
                M.them_lk(truoc, i, lk if lk is not None else 1)
            truoc, lk, sp = i, None, None
            continue
        if t.startswith('['):
            m = re.fullmatch(r"\[([A-Z][a-z]?|[cnos])(H\d?)?([+-]\d?|\++|-+)?\]", t)
            if not m:
                _loi(ham, f"nguyên tử ngoặc {t!r} không đọc được.")
            el, hh, ch = m.groups()
            hx = 0 if not hh else (1 if hh == 'H' else int(hh[1:]))
            q = 0
            if ch:
                q = (1 if ch[0] == '+' else -1) * (int(ch[1:]) if len(ch) > 1 and ch[1:].isdigit() else len(ch))
        else:
            el, hx, q = t, None, 0
        arom = el in ('c', 'n', 'o', 's')
        el = el.upper() if arom else el
        if el not in _HOA_TRI:
            _loi(ham, f"nguyên tố {el!r} chưa hỗ trợ.")
        M.at.append({'el': el, 'arom': arom, 'q': q, 'hx': hx})
        i = len(M.at) - 1
        if truoc is not None:
            b = lk if lk is not None else (1.5 if (arom and M.at[truoc]['arom']) else 1)
            M.them_lk(truoc, i, b)
            if sp:
                M.stereo[(truoc, i)] = sp
        truoc, lk, sp = i, None, None
    if nhanh:
        _loi(ham, f"SMILES {s!r}: thiếu ')'.")
    if vong:
        _loi(ham, f"SMILES {s!r}: vòng {list(vong)} chưa đóng.")
    return M


def _so_H(M, i, ham):
    a = M.at[i]
    if a['el'] == '*':                          # 40u
        return 0
    tong = sum(M.bac(i, j) for j in M.ke(i))
    ht = _HOA_TRI[a['el']]
    if a['el'] in ('N', 'P') and a['q'] == 1:
        ht = 4
    elif a['el'] in ('O', 'S') and a['q'] == 1:
        ht = 3
    elif a['q'] == -1:
        ht = ht - 1
    if a['el'] in ('S', 'P') and tong > ht + 0.01 and \
            any(M.at[j]['el'] == 'O' and M.bac(i, j) == 2 for j in M.ke(i)):   # 40u: S(IV/VI), P(V) — sulfonate…
        ht = next((v for v in ((4, 6) if a['el'] == 'S' else (5,)) if v >= tong - 0.01), ht)
    if a['hx'] is not None:
        h = a['hx']
        if tong + h > ht + 0.01:
            _loi(ham, f"nguyên tử {a['el']} (thứ {i}) vượt hoá trị: {tong:g} liên kết + {h} H > {ht}.")
        return h
    if tong > ht + 0.01:
        _loi(ham, f"nguyên tử {a['el']} (thứ {i}) vượt hoá trị {ht}: tổng bậc liên kết = {tong:g}.")
    return int(round(ht - tong))


def _ctpt(M, H):
    dem = {}
    for i, a in enumerate(M.at):
        dem[a['el']] = dem.get(a['el'], 0) + 1
        dem['H'] = dem.get('H', 0) + H[i]
    return dem


def _doc_ctpt(s):
    dem = {}
    for el, n in re.findall(r'([A-Z][a-z]?)(\d*)', str(s).translate(_SUBU)):
        dem[el] = dem.get(el, 0) + (int(n) if n else 1)
    return dem


def _ghi_ctpt(dem):
    thu_tu = ['C', 'H'] + sorted(k for k in dem if k not in ('C', 'H'))
    return ''.join(f"{k}{dem[k] if dem[k] > 1 else ''}" for k in thu_tu if dem.get(k))


def _tim_vong(M, ham):
    """Mỗi liên kết đóng vòng → đường đi trên cây khung (BFS bỏ chính liên kết đó)."""
    vongs = []
    for (a, b) in M.dong_vong:
        prev = {a: None}
        q = [a]
        while q:
            x = q.pop(0)
            if x == b:
                break
            for y in M.ke(x):
                if (x, y) in ((a, b), (b, a)) or y in prev:
                    continue
                prev[y] = x
                q.append(y)
        path = []
        x = b
        while x is not None:
            path.append(x)
            x = prev[x]
        vongs.append(path[::-1])
    dung = {}
    for k, v in enumerate(vongs):
        if not 3 <= len(v) <= 7:                 # 40u: +vòng 7 (caprolactam)
            _loi(ham, f"vòng {len(v)} cạnh chưa hỗ trợ (chỉ 3–7 cạnh).")
        for x in v:
            if x in dung:
                _loi(ham, "vòng ngưng tụ / vòng chung nguyên tử chưa hỗ trợ.")
            dung[x] = k
    for v in vongs:
        thom = [M.at[x]['arom'] for x in v]
        if any(thom) and not (all(thom) and len(v) == 6 and all(M.at[x]['el'] == 'C' for x in v)):
            _loi(ham, "vòng thơm chỉ hỗ trợ vòng benzene (6 nguyên tử c).")
    return vongs, dung


def _gop_nhom(M, H, i, cha):
    """Nhận diện nhóm đầu mạch quanh C thứ i (cha = nguyên tử nối vào): COOH / CHO / COO⁻."""
    a = M.at[i]
    if a['el'] != 'C' or a['arom']:
        return None
    con = [j for j in M.ke(i) if j != cha]
    if not con or any(M.at[j]['el'] != 'O' or len(M.ke(j)) != 1 for j in con):
        return None
    doi = [j for j in con if M.bac(i, j) == 2]
    don = [j for j in con if M.bac(i, j) == 1]
    if len(doi) == 1 and len(don) == 1 and H[don[0]] == 1:
        return ('COOH', 'HOOC', [doi[0], don[0]])
    if len(doi) == 1 and len(don) == 1 and M.at[don[0]]['q'] == -1:
        return ('COO⁻', '⁻OOC', [doi[0], don[0]])
    if len(doi) == 1 and not don and H[i] == 1:
        return ('CHO', 'OHC', [doi[0]])
    return None


def _nhan_nguyen_tu(el, h, q, nguoc):
    """Chuỗi LaTeX của nhãn: 'OH', 'HO', 'CH_3', 'H_3C', 'NH_2'…"""
    hs = '' if h == 0 else ('H' if h == 1 else f'H_{{{h}}}')
    qs = '' if q == 0 else ('^{+}' if q == 1 else '^{-}' if q == -1 else f'^{{{abs(q)}{"+" if q > 0 else "-"}}}')
    t = (hs + el + qs) if (nguoc and hs) else (el + hs + qs)
    return r'$\mathrm{' + t + '}$'


def _goc_chuan(g):
    return g % 360.0


def _lech(g1, g2):
    d = abs(_goc_chuan(g1) - _goc_chuan(g2))
    return min(d, 360 - d)


def _bo_tri(M, H, kieu, vongs, dung, an, ham):
    """Tính toạ độ cho các nguyên tử hiện (không thuộc tập 'an'). Trả dict i → (x, y)."""
    luoi = kieu in ('thu_gon', 'day_du')
    Lx = 1.25 if luoi else 0.8
    Ly = 0.85 if luoi else 0.8
    P = {}
    huong_vao = {}     # i → góc liên kết đi vào i
    dau = {}           # i → dấu zigzag đã dùng khi rẽ ra con chính

    def dai(g):
        if not luoi:
            return Lx
        g = _goc_chuan(g)
        return Lx if (abs(math.cos(math.radians(g))) > 0.7) else Ly

    def vi_tri(i, g):
        x, y = P[i]
        d = dai(g)
        return (x + d * math.cos(math.radians(g)), y + d * math.sin(math.radians(g)))

    def trong(p, bo_qua=()):
        return all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.55 for k, q in P.items() if k not in bo_qua)

    def dat_vong(v, a, g_vao):
        n = len(v)
        k0 = v.index(a)
        vv = v[k0:] + v[:k0]
        L = 0.8
        R = L / (2 * math.sin(math.pi / n))
        if g_vao is None:
            cx, cy = 0.0, 0.0
            phi_a = 90.0
            P[a] = (cx + R * math.cos(math.radians(phi_a)), cy + R * math.sin(math.radians(phi_a)))
        else:
            x, y = P[a]
            cx, cy = x + R * math.cos(math.radians(g_vao)), y + R * math.sin(math.radians(g_vao))
            phi_a = g_vao + 180
        for k, x in enumerate(vv):
            phi = phi_a - k * 360.0 / n
            if x not in P:
                P[x] = (cx + R * math.cos(math.radians(phi)), cy + R * math.sin(math.radians(phi)))
            huong_vao[x] = _goc_chuan(phi)          # nguyên tử vòng: lưu hướng RA (từ tâm ra ngoài)
        return vv

    def cac_con(i, cha):
        return [j for j in M.ke(i) if j != cha and j not in an]

    def dat_con(i, cha, g_vao):
        con = [j for j in cac_con(i, cha) if j not in P]
        if not con:
            return
        trong_vong = i in dung
        if trong_vong:
            # nhóm thế trên vòng: hướng ra từ tâm; ≥2 nhóm thì toả ±30°
            g0 = huong_vao[i]
            gs = [g0] if len(con) == 1 else [g0 + 30, g0 - 30, g0 + 60][:len(con)]
            for j, g in zip(con, gs):
                if luoi and M.at[j]['el'] == 'H':
                    pass
                P[j] = vi_tri(i, g)
                xu_ly(j, i, g)
            return
        chinh = con[-1]
        da_dung = [_goc_chuan(g_vao + 180)] if g_vao is not None else []
        s = -dau.get(cha, 1) if cha is not None else 1
        if luoi:
            g_chinh = 0.0 if g_vao is None else round(g_vao / 90.0) * 90.0
            if M.at[chinh]['el'] == 'H' and len(con) > 1:
                heavy = [j for j in con if M.at[j]['el'] != 'H']
                if heavy:
                    chinh = heavy[-1]
            ung_vien = [g_chinh, g_chinh + 90, g_chinh - 90, g_chinh + 180]
        else:
            if g_vao is None:
                g_chinh = 30.0 if s > 0 else -30.0
            else:
                bac_vao = M.bac(i, cha) if cha is not None else 1
                bac_ra = M.bac(i, chinh)
                if bac_vao == 3 or bac_ra == 3 or (bac_vao == 2 and bac_ra == 2):
                    g_chinh = g_vao                      # thẳng hàng (sp)
                else:
                    g_chinh = g_vao + 60 * s
            ung_vien = [g_vao - 60 * s if g_vao is not None else g_chinh - 120,
                        g_vao if g_vao is not None else g_chinh + 120,
                        (g_vao or 0) + 120 * s, (g_vao or 0) - 120 * s]
        # đồng phân hình học: X/A=B/Y
        if cha is not None and M.bac(i, cha) == 2 and not luoi:
            quan_he = _quan_he_hh(M, cha, i, chinh)
            if quan_he and g_vao is not None:
                ong = [j for j in M.ke(cha) if j != i and j in P]
                if ong:
                    X = P[ong[0]]
                    A, B = P[cha], P[i]
                    def phia(p):
                        return math.copysign(1, (B[0] - A[0]) * (p[1] - A[1]) - (B[1] - A[1]) * (p[0] - A[0]))
                    for g in (g_vao + 60, g_vao - 60):
                        p = vi_tri(i, g)
                        if (phia(p) == phia(X)) == (quan_he == 'cis'):
                            g_chinh = g
                            break
                    ung_vien = [g_vao + 60 if g_chinh == g_vao - 60 else g_vao - 60] + ung_vien
        P[chinh] = vi_tri(i, g_chinh)
        if not trong(P[chinh], (chinh, i)):
            for g in ung_vien + [g_chinh + 30, g_chinh - 30]:
                p = vi_tri(i, g)
                if trong(p, (chinh, i)):
                    P[chinh], g_chinh = p, g
                    break
        if g_vao is None:
            dau[i] = 1 if math.sin(math.radians(g_chinh)) > 0 else -1
        else:
            dlt = ((g_chinh - g_vao + 180) % 360) - 180
            dau[i] = 1 if dlt > 1 else (-1 if dlt < -1 else s)
        da_dung.append(_goc_chuan(g_chinh))
        nhanh = con[:-1] if chinh == con[-1] else [j for j in con if j != chinh]
        for j in nhanh:
            tot, best = None, -1
            cands = ung_vien if luoi else ung_vien + [g_chinh + 180 + d for d in (-30, 30, -90, 90)]
            for g in cands:
                gap = min(_lech(g, u) for u in da_dung)
                p = vi_tri(i, g)
                if gap < 59 or not trong(p, (j, i)):
                    continue
                if gap > best:
                    tot, best = g, gap
            if tot is None:
                tot = max(range(0, 360, 30), key=lambda g: min(_lech(g, u) for u in da_dung))
            P[j] = vi_tri(i, tot)
            # 40r: day_du — nhánh nặng vuông góc mạch chính dài gấp đôi, để H của nhánh không trùng H của C kề
            if kieu == 'day_du' and M.at[j]['el'] != 'H' and abs(math.sin(math.radians(tot))) > 0.7 \
                    and sum(M.at[k]['el'] == 'H' for k in M.ke(j)) >= 2:
                x0, y0 = P[i]
                P[j] = (x0, y0 + 2 * Ly * math.copysign(1, math.sin(math.radians(tot))))
            da_dung.append(_goc_chuan(tot))
            xu_ly(j, i, tot)
        xu_ly(chinh, i, g_chinh)

    def xu_ly(i, cha, g_vao):
        if i in dung and not any(x in P for x in vongs[dung[i]] if x != i):
            vv = dat_vong(vongs[dung[i]], i, g_vao)
            for x in vv:
                dat_con(x, None if x != i else cha, None)
            return
        huong_vao[i] = g_vao
        dat_con(i, cha, g_vao)

    goc = 0
    while goc in an:
        goc += 1
    if goc in dung:
        vv = dat_vong(vongs[dung[goc]], goc, None)
        for x in vv:
            dat_con(x, None, None)
    else:
        P[goc] = (0.0, 0.0)
        huong_vao[goc] = None
        dat_con(goc, None, None)
    thieu = [i for i in range(len(M.at)) if i not in an and i not in P]
    if thieu:
        _loi(ham, f"không bố trí được nguyên tử {thieu} (cấu trúc quá rối cho bộ bố trí).")
    return P


def _quan_he_hh(M, a, b, y):
    """Quan hệ cis/trans giữa nhánh trước A và Y sau B (A=B) theo kí hiệu / \\ của SMILES."""
    ky = None
    for (u, v), s in M.stereo.items():
        if v == a and u != b:
            ky = s
    sy = M.stereo.get((b, y))
    if ky is None or sy is None:
        return None
    return 'trans' if ky == sy else 'cis'


def cong_thuc_khung(smiles, kieu='khung', ctpt=None, gop_nhom=None, vong_tron=False,
                    danh_so=None, to_mau=None, ten=None, out='hoa11_ctct', tra_bytes=False):
    """Công thức cấu tạo hữu cơ từ SMILES — máy tự bố trí (mạch zig-zag 120°, vòng đa giác đều,
       liên kết ba thẳng hàng), máy KIỂM hoá trị từng nguyên tử. kieu: 'khung' (công thức khung,
       C ẩn, dị tố ghi kèm H: OH/HO, NH2) | 'thu_gon' (mạch nằm ngang, mỗi C ghi CH3/CH2/CH, nhánh
       dựng đứng; vòng vẫn vẽ đa giác) | 'day_du' (vẽ đủ mọi liên kết C–H, chỉ cho chất KHÔNG vòng).
       smiles: tập con — C N O S P F Cl Br I; 'c' cho vòng benzene (c1ccccc1); liên kết = #; nhánh ( );
       số đóng vòng 1–9 (vòng 3–7 cạnh — 40u +vòng 7, không ngưng tụ); S/P hoá trị cao khi có =O (40u: sulfonate S(=O)(=O)[O-]); [O-] [NH4+] cho ion; đồng phân hình học viết
       F/C=C/F (trans) hoặc F/C=C\\F (cis) — máy vẽ đúng phía. VIẾT MẠCH CHÍNH LIỀN MỘT HÀNG, NHÁNH
       TRONG NGOẶC (máy coi nguyên tử viết sau cùng là mạch chính). ctpt: CTPT mong đợi
       ('C4H10O') — lệch là DỪNG. gop_nhom: True gộp nhóm đầu mạch thành chữ COOH / CHO / COO⁻
       (mặc định True với 'thu_gon', False với 'khung'). vong_tron: vòng benzene vẽ vòng tròn
       thay cho 3 liên kết đôi. danh_so: danh sách CHỈ SỐ nguyên tử (thứ tự xuất hiện trong SMILES,
       đếm từ 0, chỉ tính nguyên tử nặng) theo thứ tự đánh số mạch 1, 2, 3… — máy ghi số nhỏ cạnh
       nguyên tử. to_mau: danh sách chỉ số nguyên tử tô đỏ (nhấn nhóm chức). ten: chú thích in dưới
       hình (tiếng Việt được). Trả PNG; .CTPT = công thức phân tử máy đếm (sau lần gọi)."""
    ham = 'cong_thuc_khung'
    b, P, cx0, ys, dem = _khung_ve(smiles, kieu, ctpt, gop_nhom, vong_tron, danh_so, to_mau, ham)
    cong_thuc_khung.CTPT = _ghi_ctpt(dem)
    if ten:
        b.append(f"\\node[anchor=north,font=\\small] at ({cx0:.3f},{min(ys) - 0.45:.3f}) {{{_ten_dphh(ten)}}};")
    body = r'\begin{tikzpicture}[line width=0.7pt,line cap=round]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


def _khung_ve(smiles, kieu, ctpt, gop_nhom, vong_tron, danh_so, to_mau, ham, sao=False):
    """40u: thân vẽ của cong_thuc_khung (tách ra để mat_xich_polymer dùng lại). sao=True cho phép '*'.
    Trả (lệnh TikZ, toạ độ P, cx0, ys, đếm nguyên tố — không tính '*')."""
    if kieu not in ('khung', 'thu_gon', 'day_du'):
        _loi(ham, f"kieu phải 'khung'|'thu_gon'|'day_du', khai {kieu!r}.")
    M = _doc_smiles(str(smiles).strip(), ham, sao)
    n0 = len(M.at)
    vongs, dung = _tim_vong(M, ham)
    H = [_so_H(M, i, ham) for i in range(n0)]
    dem = _ctpt(M, H)
    dem.pop('*', None)
    if ctpt is not None and _doc_ctpt(ctpt) != dem:
        _loi(ham, f"SMILES {smiles!r} cho {_ghi_ctpt(dem)}, KHÔNG khớp CTPT khai {ctpt!r}.")
    if kieu == 'day_du' and vongs:
        _loi(ham, "kieu='day_du' chỉ cho chất không vòng — chất có vòng dùng 'khung' hoặc 'thu_gon'.")
    if gop_nhom is None:
        gop_nhom = (kieu == 'thu_gon')
    to_mau = set(to_mau or [])
    for k in list(to_mau) + list(danh_so or []):
        if not 0 <= k < n0:
            _loi(ham, f"chỉ số nguyên tử {k} ngoài khoảng 0…{n0 - 1}.")
    # gộp nhóm đầu mạch
    an, nhan_gop = set(), {}
    if gop_nhom and kieu != 'day_du':
        for i in range(n0):
            nang = [j for j in M.ke(i) if M.at[j]['el'] != 'O' or len(M.ke(j)) > 1]
            if len(nang) == 1:
                g = _gop_nhom(M, H, i, nang[0])
                if g:
                    nhan_gop[i] = g
                    an.update(g[2])
    # đầy đủ: thêm H thành nguyên tử
    if kieu == 'day_du':
        for i in range(n0):
            for _ in range(H[i]):
                M.at.append({'el': 'H', 'arom': False, 'q': 0, 'hx': 0})
                M.them_lk(i, len(M.at) - 1, 1)
    P = _bo_tri(M, H + [0] * (len(M.at) - n0), kieu, vongs, dung, an, ham)
    # 40s: day_du — C lai hoá sp² (một liên kết đôi C=C) mà hai nhóm còn lại đều là H: hai H toả ±120°
    #      quanh trục liên kết đôi (trước: H vuông góc 90° theo lưới, VD ethylene, nhóm =CH2).
    if kieu == 'day_du':
        for i in range(n0):
            if M.at[i]['el'] != 'C':
                continue
            doi = [j for j in M.ke(i) if M.bac(i, j) == 2 and M.at[j]['el'] == 'C']
            khac = [j for j in M.ke(i) if j not in doi]
            if len(doi) != 1 or len(khac) != 2 or any(M.at[j]['el'] != 'H' for j in khac):
                continue
            (x, y), (xj, yj) = P[i], P[doi[0]]
            g = math.degrees(math.atan2(yj - y, xj - x))
            for j, dg in zip(sorted(khac, key=lambda k: -P[k][1]), (120, -120) if xj < x else (-120, 120)):
                gg = math.radians(g + dg)
                P[j] = (x + 1.0 * math.cos(gg), y + 1.0 * math.sin(gg))
    # ── vẽ ──
    b = []
    xs = [p[0] for p in P.values()]
    ys = [p[1] for p in P.values()]
    cx0, cy0 = sum(xs) / len(xs), sum(ys) / len(ys)
    for i, (x, y) in P.items():
        a = M.at[i]
        mau = 'red!80!black' if i in to_mau else 'black'
        nh = None
        hang_xom = [j for j in M.ke(i) if j in P]
        nguoc = bool(hang_xom) and all(P[j][0] > x + 0.3 for j in hang_xom)
        if a['el'] == '*':
            nh = None
        elif i in nhan_gop:
            t = nhan_gop[i][1] if nguoc else nhan_gop[i][0]
            nh = _ct_math(t)
        elif a['el'] == 'H':
            nh = r'$\mathrm{H}$'
        elif a['el'] != 'C' or a['q'] != 0:
            nh = _nhan_nguyen_tu(a['el'], H[i] if (i < n0 and kieu != 'day_du') else 0, a['q'], nguoc)
        elif kieu in ('thu_gon',) and i not in dung:
            nh = _nhan_nguyen_tu('C', H[i], 0, False)
        elif kieu == 'day_du':
            nh = r'$\mathrm{C}$'
        elif not hang_xom:
            nh = _nhan_nguyen_tu('C', H[i], 0, False)
        if nh:
            b.append(f"\\node[inner sep=1.2pt,text={mau}] (a{i}) at ({x:.3f},{y:.3f}) {{{nh}}};")
        else:
            b.append(f"\\coordinate (a{i}) at ({x:.3f},{y:.3f});")
    ve_vong_doi = set()
    for v in vongs:
        if M.at[v[0]]['arom']:
            ccx = sum(P[x][0] for x in v) / 6
            ccy = sum(P[x][1] for x in v) / 6
            if vong_tron:
                b.append(f"\\draw ({ccx:.3f},{ccy:.3f}) circle (0.48);")
            else:
                for k in range(0, 6, 2):
                    ve_vong_doi.add((min(v[k], v[k + 1]), max(v[k], v[k + 1])))
    for (i, j), od in M.bd.items():
        if i not in P or j not in P:
            continue
        mau = 'red!80!black' if (i in to_mau and j in to_mau) else 'black'
        trong_vong = i in dung and j in dung and dung[i] == dung[j]
        if od == 1.5:
            b.append(f"\\draw[{mau}] (a{i}) -- (a{j});")
            if (i, j) in ve_vong_doi:
                v = vongs[dung[i]]
                ccx = sum(P[x][0] for x in v) / len(v)
                ccy = sum(P[x][1] for x in v) / len(v)
                b.append(_net_trong(P[i], P[j], (ccx, ccy), mau))
        elif od == 2 and trong_vong:
            v = vongs[dung[i]]
            ccx = sum(P[x][0] for x in v) / len(v)
            ccy = sum(P[x][1] for x in v) / len(v)
            b.append(f"\\draw[{mau}] (a{i}) -- (a{j});")
            b.append(_net_trong(P[i], P[j], (ccx, ccy), mau))
        elif od == 2:
            b.append(f"\\draw[{mau},double distance=2.4pt,line cap=butt] (a{i}) -- (a{j});")
        elif od == 3:
            b.append(f"\\draw[{mau},double distance=4.4pt,line cap=butt] (a{i}) -- (a{j});")
            b.append(f"\\draw[{mau},line cap=butt] (a{i}) -- (a{j});")
        else:
            b.append(f"\\draw[{mau}] (a{i}) -- (a{j});")
    for k, i in enumerate(danh_so or [], 1):
        if i in an:
            _loi(ham, f"nguyên tử {i} đã gộp vào nhóm chữ — không đánh số được.")
        x, y = P[i]
        hx = [P[j] for j in M.ke(i) if j in P]
        if i in dung:
            v = vongs[dung[i]]
            ccx = sum(P[t][0] for t in v) / len(v)
            ccy = sum(P[t][1] for t in v) / len(v)
            d = math.hypot(ccx - x, ccy - y) or 1.0
            dx, dy = (ccx - x) / d, (ccy - y) / d
        elif hx:
            gs = [math.degrees(math.atan2(p[1] - y, p[0] - x)) for p in hx]
            g = max(range(0, 360, 15), key=lambda c: (min(_lech(c, u) for u in gs), -abs(_lech(c, 90))))
            dx, dy = math.cos(math.radians(g)), math.sin(math.radians(g))
        else:
            dx, dy = 0.0, 1.0
        r = 0.33
        if kieu != 'khung' and i not in dung:
            gs = [math.degrees(math.atan2(p[1] - y, p[0] - x)) for p in hx] if hx else []
            g = 270 if all(_lech(270, u) > 30 for u in gs) else 90 if all(_lech(90, u) > 30 for u in gs) else 225
            dx, dy, r = math.cos(math.radians(g)), math.sin(math.radians(g)), 0.42
        b.append(f"\\node[font=\\scriptsize,text=blue!60!black] at ({x + r * dx:.3f},{y + r * dy:.3f}) {{{k}}};")
    return b, P, cx0, ys, dem


cong_thuc_khung.CTPT = ''


def _net_trong(p, q, c, mau):
    """Nét thứ hai của liên kết đôi trong vòng: dời vào tâm, rút ngắn hai đầu."""
    k = 0.17
    def vao(r):
        dx, dy = c[0] - r[0], c[1] - r[1]
        d = math.hypot(dx, dy)
        return (r[0] + k * dx / d * 1.0, r[1] + k * dy / d * 1.0)
    p2, q2 = vao(p), vao(q)
    t = 0.12
    a = (p2[0] + t * (q2[0] - p2[0]), p2[1] + t * (q2[1] - p2[1]))
    b = (q2[0] + t * (p2[0] - q2[0]), q2[1] + t * (p2[1] - q2[1]))
    return f"\\draw[{mau}] ({a[0]:.3f},{a[1]:.3f}) -- ({b[0]:.3f},{b[1]:.3f});"


def vong_benzene(nhom_the=None, vong_tron=False, danh_so=False, ctpt=None, ten=None,
                 out='hoa11_benzene', tra_bytes=False):
    """Vòng benzene + nhóm thế theo VỊ TRÍ SGK (1 ở đỉnh trên, đánh số theo chiều kim đồng hồ).
       nhom_the: dict {vị trí 1–6: nhóm viết SMILES gắn vào vòng} — vd {1: 'O', 2: 'C'} = 2-methylphenol
       (o-cresol); {1: 'C(=O)O', 2: 'O'} = salicylic acid; {1: 'CC=O'}; nhóm 'O' là –OH, 'C' là –CH3,
       '[N+](=O)[O-]' KHÔNG dùng (P19). Vị trí phải 1–6, không trùng. danh_so=True ghi số 1–6 cạnh
       đỉnh vòng (dạy vị trí ortho/meta/para). vong_tron: vòng tròn thay liên kết đôi. ctpt: kiểm CTPT.
       Máy dựng SMILES rồi gọi cong_thuc_khung (kieu 'khung')."""
    ham = 'vong_benzene'
    nhom_the = dict(nhom_the or {})
    for k in nhom_the:
        if k not in range(1, 7):
            _loi(ham, f"vị trí {k!r} phải là 1…6.")
    for k, g in nhom_the.items():
        if 'N+' in str(g) or 'N(=O)' in str(g):
            _loi(ham, "nhóm nitro không soạn trong bộ Hóa 11 (P19 an toàn).")
    phan = []
    for k in range(1, 7):
        ky = 'c1' if k == 1 else ('c1' if k == 6 else 'c')
        if k == 1:
            phan.append('c1' + (f"({nhom_the[1]})" if 1 in nhom_the else ''))
        elif k == 6:
            phan.append('c' + (f"({nhom_the[6]})" if 6 in nhom_the else '') + '1')
        else:
            phan.append(ky + (f"({nhom_the[k]})" if k in nhom_the else ''))
    smi = ''.join(phan)
    # nguyên tử vòng: c thứ k là nguyên tử đầu tiên của phần k
    so = []
    if danh_so:
        dem = 0
        for k in range(1, 7):
            so.append(dem)
            if k in nhom_the:
                dem += len(_doc_smiles(nhom_the[k], ham).at)
            dem += 1
    try:
        r = cong_thuc_khung(smi, kieu='khung', ctpt=ctpt, vong_tron=vong_tron,
                            danh_so=so or None, ten=ten, out=out, tra_bytes=tra_bytes)
    except ValueError as e:
        raise ValueError(str(e).replace('cong_thuc_khung', ham))
    vong_benzene.CTPT = cong_thuc_khung.CTPT
    vong_benzene.SMILES = smi
    return r


vong_benzene.CTPT = ''
vong_benzene.SMILES = ''


# ═══════════════════════════════════════════════════════════════════
#  SƠ ĐỒ: chuyển hoá / ứng dụng
# ═══════════════════════════════════════════════════════════════════
def _do_dai(s):
    """Ước bề rộng (cm) của nhãn ở cỡ \\small."""
    t = re.sub(r'\$[^$]*\$', lambda m: 'x' * max(1, len(re.sub(r'[\\{}_^]|mathrm', '', m.group(0))) - 1), _nhan(s or ''))
    t = re.sub(r'\\[a-zA-Z]+(\{\})?', 'x', t)
    return 0.19 * len(t)


def _canh_chuan(canh, n, ham):
    out = []
    for c in canh:
        if isinstance(c, dict):
            d = dict(c)
        else:
            c = list(c)
            d = {'tu': c[0], 'den': c[1], 'tren': c[2] if len(c) > 2 else None,
                 'duoi': c[3] if len(c) > 3 else None}
        for k in ('tu', 'den'):
            if not isinstance(d.get(k), int) or not 0 <= d[k] < n:
                _loi(ham, f"cạnh {c!r}: '{k}' phải là chỉ số nút 0…{n - 1}.")
        if d['tu'] == d['den']:
            _loi(ham, f"cạnh {c!r} tự nối vào chính nút.")
        out.append(d)
    keys = [(d['tu'], d['den']) for d in out]
    if len(set(keys)) != len(keys):
        _loi(ham, "có cạnh khai trùng.")
    return out


def so_do_chuyen_hoa(nut, canh=None, kieu='chuoi', moi_hang=5, khung=False,
                     out='hoa11_sodo', tra_bytes=False, hoi_luu=None):
    """Sơ đồ chuyển hoá / phản ứng: nút là chất (công thức tự in chỉ số: 'CH3COOH', 'C2H5OH'),
       mũi tên mang điều kiện phía trên/dưới. kieu: 'chuoi' (nút nối tiếp trái → phải, quá moi_hang
       nút thì xuống hàng) | 'vong' (vòng kín, nút trên đường tròn — vd chuyển hoá alcohol ⇄ alkene ⇄
       dẫn xuất halogen) | 'phan_nhanh' (nut[0] bên trái, các nút còn lại xếp dọc bên phải — một chất
       cho nhiều sản phẩm/phản ứng) | 'luoi' (mỗi nút là dict {'nhan': …, 'o': (hàng, cột)} — sơ đồ
       hệ thống hoá tự do). nut: list chuỗi (hoặc dict như trên). canh: list (tu, den[, tren[, duoi]])
       hoặc dict {'tu','den','tren','duoi','hai_chieu': True (mũi tên ⇌), 'nhan_ben': chữ ghi bên
       phải nút đích (vd '(phản ứng khử)')}; bỏ trống canh với 'chuoi'/'vong'/'phan_nhanh' thì máy nối
       mặc định (i→i+1 / vòng / 0→k) không điều kiện. Ô chữ "?" để học sinh điền: ghi '?' làm nhãn.
       khung=True đóng khung các nút. 40t — nhãn (nút và điều kiện): ion viết ASCII 'SO42-' → SO₄²⁻,
       'Fe3+', 'Hg2+' → Hg²⁺, '[Cu(NH3)4]2+'; ion có chỉ số ĐỨNG CẠNH điện tích dùng '^': 'Hg2^2+' → Hg₂²⁺;
       R′ giữ dấu phẩy trên; tiền tố o-/m-/p-/cis-/trans- tự in nghiêng; '- H2O' (gạch rời) in –H₂O;
       hai_chieu vẽ hai nửa mũi tên song song (⇌) cả với cạnh chéo và nhánh dọc.
       40u — hoi_luu (chỉ kieu='chuoi', một hàng): list dict cạnh HỒI LƯU nét đứt (quay vòng nguyên liệu,
       vd sơ đồ Solvay): {'tu': k (nút) | (a, b) (giữa mũi tên a→b), 'den': k, 'phia': 'tren'|'duoi',
       'nhan': chữ trên đoạn ngang (vd 'CO2'), 'nhan_tu': chữ đặt tại góc rẽ đầu tiên (vd 'NH4Cl(aq)')}.
       Đường đi: thẳng đứng từ điểm đầu lên/xuống → ngang → vào nút đích (mũi tên). Mặc định None —
       lời gọi cũ cho ảnh giống byte."""
    ham = 'so_do_chuyen_hoa'
    if kieu not in ('chuoi', 'vong', 'phan_nhanh', 'luoi'):
        _loi(ham, f"kieu phải 'chuoi'|'vong'|'phan_nhanh'|'luoi', khai {kieu!r}.")
    if not nut or len(nut) < 2:
        _loi(ham, "cần ít nhất 2 nút.")
    nhan = []
    vt = []
    for k, x in enumerate(nut):
        if isinstance(x, dict):
            if 'nhan' not in x:
                _loi(ham, f"nút {k} thiếu 'nhan'.")
            nhan.append(x['nhan'])
            vt.append(x.get('o'))
        else:
            nhan.append(x)
            vt.append(None)
    n = len(nut)
    if any(str(t).strip() == '' for t in nhan):
        _loi(ham, "có nút nhãn rỗng.")
    if canh is None:
        if kieu == 'chuoi':
            canh = [(k, k + 1) for k in range(n - 1)]
        elif kieu == 'vong':
            canh = [(k, (k + 1) % n) for k in range(n)]
        elif kieu == 'phan_nhanh':
            canh = [(0, k) for k in range(1, n)]
        else:
            _loi(ham, "kieu 'luoi' phải khai canh.")
    C = _canh_chuan(canh, n, ham)
    W = [max(_do_dai(t), 0.6) for t in nhan]
    gap = {}
    for d in C:
        gap[(d['tu'], d['den'])] = max(1.4, _do_dai(d.get('tren')) + 0.5, _do_dai(d.get('duoi')) + 0.5)
    P = {}
    if kieu == 'chuoi':
        x, y, cot = 0.0, 0.0, 0
        for k in range(n):
            if cot == moi_hang:
                x, y, cot = 0.0, y - 1.9, 0
            if cot > 0:
                g = gap.get((k - 1, k), gap.get((k, k - 1), 1.4))
                x += W[k - 1] / 2 + g + W[k] / 2
            P[k] = (x, y)
            cot += 1
    elif kieu == 'vong':
        R = max(1.6, (sum(W) + sum(gap.values())) / (2 * math.pi) * 0.85)
        for k in range(n):
            phi = 90 - 360.0 * k / n
            P[k] = (R * 1.25 * math.cos(math.radians(phi)), R * math.sin(math.radians(phi)))
    elif kieu == 'phan_nhanh':
        gmax = max(gap.values())
        cot2 = W[0] / 2 + gmax + 0.6 + max(W[1:]) / 2
        m = n - 1
        for k in range(1, n):
            P[k] = (cot2 - (max(W[1:]) - W[k]) / 2, (m - 1) / 2 * 1.15 - (k - 1) * 1.15)
        P[0] = (0.0, 0.0)
    else:
        if any(v is None for v in vt):
            _loi(ham, "kieu 'luoi': mọi nút phải có 'o': (hàng, cột).")
        if len(set(vt)) != n:
            _loi(ham, "kieu 'luoi': hai nút trùng ô.")
        ncot = max(v[1] for v in vt) + 1
        rong = [0.0] * ncot
        for k, v in enumerate(vt):
            rong[v[1]] = max(rong[v[1]], W[k])
        gmax = max(gap.values())
        xc = [0.0]
        for c in range(1, ncot):
            xc.append(xc[-1] + rong[c - 1] / 2 + gmax + 0.4 + rong[c] / 2)
        for k, v in enumerate(vt):
            P[k] = (xc[v[1]], -1.35 * v[0])
    st = 'draw,rounded corners=2pt,inner sep=3pt' if khung else 'inner sep=2pt'
    b = []
    for k in range(n):
        x, y = P[k]
        b.append(f"\\node[{st}] (n{k}) at ({x:.3f},{y:.3f}) {{{_nhan(nhan[k])}}};")
    for d in C:
        i, j = d['tu'], d['den']
        tren, duoi = d.get('tren'), d.get('duoi')
        ngang = abs(P[i][1] - P[j][1]) < 0.05
        if d.get('hai_chieu'):
            # 40t: mũi tên ⇌ — hai nửa mũi tên cách 2,2 pt, ngạnh 6 pt, chừa 3 pt hai đầu; lệch vuông góc
            #      với hướng nối (trước chỉ lệch theo x → xiên khi nối chéo); phan_nhanh đi theo đường trục.
            HC = "-{Straight Barb[left,length=6pt,width=4pt]},shorten <=3pt,shorten >=3pt"
            if kieu == 'phan_nhanh' and i == 0 and not ngang:
                b.append(f"\\coordinate (bus{j}) at ([xshift=0.35cm]n0.east); \\path (bus{j} |- n{j}.west) coordinate (bj{j});")
                b.append(f"\\draw (n0.east) -- (bus{j}) -- (bj{j}) -- ([yshift=2.2pt]bj{j}) ([yshift=-2.2pt]bj{j}) -- (bj{j});")
                b.append(f"\\draw[{HC},shorten <=0pt] ([yshift=2.2pt]bj{j}) -- ([yshift=2.2pt]n{j}.west);")
                b.append(f"\\draw[{HC},shorten >=0pt] ([yshift=-2.2pt]n{j}.west) -- ([yshift=-2.2pt]bj{j});")
                if tren:
                    b.append(f"\\node[font=\\footnotesize,above=3pt] at ($(bj{j})!0.5!(n{j}.west)$) {{{_nhan(tren)}}};")
                if duoi:
                    b.append(f"\\node[font=\\footnotesize,below=3pt] at ($(bj{j})!0.5!(n{j}.west)$) {{{_nhan(duoi)}}};")
            elif ngang:
                sx = 1 if P[j][0] > P[i][0] else -1
                ai, aj = ('east', 'west') if sx > 0 else ('west', 'east')
                b.append(f"\\draw[{HC}] ([yshift=2.2pt]n{i}.{ai}) -- ([yshift=2.2pt]n{j}.{aj});")
                b.append(f"\\draw[{HC}] ([yshift=-2.2pt]n{j}.{aj}) -- ([yshift=-2.2pt]n{i}.{ai});")
                if tren:
                    b.append(f"\\node[font=\\footnotesize,above=3pt] at ($(n{i}.{ai})!0.5!(n{j}.{aj})$) {{{_nhan(tren)}}};")
                if duoi:
                    b.append(f"\\node[font=\\footnotesize,below=3pt] at ($(n{i}.{ai})!0.5!(n{j}.{aj})$) {{{_nhan(duoi)}}};")
            else:
                dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]
                L = math.hypot(dx, dy) or 1.0
                nx, ny = -dy / L * 2.2, dx / L * 2.2      # pháp tuyến (pt)
                b.append(f"\\draw[{HC},transform canvas={{shift={{({nx:.2f}pt,{ny:.2f}pt)}}}}] (n{i}) -- (n{j});")
                b.append(f"\\draw[{HC},transform canvas={{shift={{({-nx:.2f}pt,{-ny:.2f}pt)}}}}] (n{j}) -- (n{i});")
                if tren:
                    b.append(f"\\path (n{i}) -- (n{j}) node[midway,auto,font=\\footnotesize] {{{_nhan(tren)}}};")
                if duoi:
                    b.append(f"\\path (n{i}) -- (n{j}) node[midway,auto,swap,font=\\footnotesize] {{{_nhan(duoi)}}};")
        else:
            if kieu == 'chuoi' and P[j][1] < P[i][1] - 0.5 and j == i + 1:
                ym = (P[i][1] + P[j][1]) / 2
                b.append(f"\\draw[-{{Stealth[length=5pt]}}] (n{i}.south) |- ({(P[i][0] + P[j][0]) / 2:.3f},{ym:.3f}) -| (n{j}.north)"
                         + (f" node[pos=0.25,above,font=\\footnotesize] {{{_nhan(tren)}}}" if tren else '')
                         + (f" node[pos=0.25,below,font=\\footnotesize] {{{_nhan(duoi)}}}" if duoi else '') + ";")
            elif kieu == 'phan_nhanh' and i == 0:
                bus = f"([xshift=0.35cm]n0.east)"
                lbl = ''
                if tren:
                    lbl += f" node[pos=0.78,above,font=\\footnotesize] {{{_nhan(tren)}}}"
                if duoi:
                    lbl += f" node[pos=0.78,below,font=\\footnotesize] {{{_nhan(duoi)}}}"
                b.append(f"\\draw[-{{Stealth[length=5pt]}}] (n0.east) -- {bus} |- (n{j}.west){lbl};")
            else:
                lbl = ''
                if tren:
                    lbl += f" node[midway,auto,font=\\footnotesize] {{{_nhan(tren)}}}"
                if duoi:
                    lbl += f" node[midway,auto,swap,font=\\footnotesize] {{{_nhan(duoi)}}}"
                b.append(f"\\draw[-{{Stealth[length=5pt]}},shorten <=2pt,shorten >=2pt] (n{i}) -- (n{j}){lbl};")
        if d.get('nhan_ben'):
            b.append(f"\\node[anchor=west,font=\\footnotesize] at ([xshift=4pt]n{j}.east) {{{_nhan(d['nhan_ben'])}}};")
    if hoi_luu:
        b.extend(_hoi_luu(hoi_luu, P, W, n, kieu, khung, ham))
    body = r'\begin{tikzpicture}[line width=0.6pt]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


def _hoi_luu(hoi_luu, P, W, n, kieu, khung, ham):
    """40u: cạnh hồi lưu nét đứt cho so_do_chuyen_hoa (kieu 'chuoi' một hàng)."""
    if kieu != 'chuoi' or len({round(v[1], 3) for v in P.values()}) != 1:
        _loi(ham, "hoi_luu chỉ dùng với kieu='chuoi' một hàng (giảm số nút hoặc tăng moi_hang).")
    if not isinstance(hoi_luu, (list, tuple)):
        _loi(ham, "hoi_luu phải là list dict.")
    out = []
    dem = {'tren': 0, 'duoi': 0}
    for h in hoi_luu:
        if not isinstance(h, dict) or 'tu' not in h or 'den' not in h:
            _loi(ham, "mỗi hoi_luu là dict có 'tu' và 'den'.")
        la = [k for k in h if k not in ('tu', 'den', 'phia', 'nhan', 'nhan_tu')]
        if la:
            _loi(ham, f"hoi_luu khoá lạ {la}.")
        phia = h.get('phia', 'tren')
        if phia not in ('tren', 'duoi'):
            _loi(ham, "hoi_luu 'phia' phải 'tren' | 'duoi'.")
        tu, den = h['tu'], h['den']
        if not (isinstance(den, int) and 0 <= den < n):
            _loi(ham, f"hoi_luu 'den' {den!r} ngoài 0…{n - 1}.")
        sg = 1 if phia == 'tren' else -1
        neo = 'north' if sg > 0 else 'south'
        if isinstance(tu, (tuple, list)):
            a_, b_ = tu
            if not all(isinstance(v, int) and 0 <= v < n for v in (a_, b_)) or abs(a_ - b_) != 1:
                _loi(ham, "hoi_luu 'tu' dạng (a, b) phải là hai nút kề nhau.")
            xs = (P[a_][0] + W[a_] / 2 + P[b_][0] - W[b_] / 2) / 2
            S = f"({xs:.3f},{P[a_][1]:.3f})"
        elif isinstance(tu, int) and 0 <= tu < n:
            S = f"(n{tu}.{neo})"
            xs = P[tu][0]
        else:
            _loi(ham, f"hoi_luu 'tu' {tu!r} không hợp lệ.")
        if abs(xs - P[den][0]) < 0.05:
            _loi(ham, "hoi_luu: điểm đầu trùng cột nút đích.")
        dem[phia] += 1
        y = P[den][1] + sg * (0.75 + 0.45 * dem[phia])
        st = "dashed,-{Stealth[length=5pt]},line width=0.7pt"
        if h.get('nhan_tu'):
            out.append(f"\\node[font=\\footnotesize,inner sep=2pt] (hl{id(h) % 997}) at ({xs:.3f},{y:.3f}) {{{_nhan(h['nhan_tu'])}}};")
            k = id(h) % 997
            out.append(f"\\draw[dashed,line width=0.7pt] {S} -- (hl{k}.{'south' if sg > 0 else 'north'});")
            out.append(f"\\draw[{st}] (hl{k}.{'west' if P[den][0] < xs else 'east'}) -| (n{den}.{neo});")
            xm = (xs + P[den][0]) / 2
        else:
            out.append(f"\\draw[{st}] {S} -- ({xs:.3f},{y:.3f}) -| (n{den}.{neo});")
            xm = (xs + P[den][0]) / 2
        if h.get('nhan'):
            out.append(f"\\node[font=\\footnotesize,{'above' if sg > 0 else 'below'}=1pt] at ({xm:.3f},{y:.3f}) {{{_nhan(h['nhan'])}}};")
    return out


def so_do_ung_dung(tam, nhanh, mui_ten=False, out='hoa11_ungdung', tra_bytes=False):
    """Sơ đồ toả "ứng dụng / vai trò": ô tâm (tam) + 2–8 ô nhánh xếp quanh, chữ tiếng Việt in thẳng
       (tự xuống dòng trong ô), công thức tự in chỉ số. mui_ten=True: mũi tên từ tâm ra nhánh
       (mặc định chỉ nối nét). Dùng cho các sơ đồ "Một số ứng dụng của …" SGK.
       40s: tắt ngắt gạch nối trong ô (trước: "sul-furic", "phos-phate"…) — chữ chỉ xuống dòng ở dấu cách."""
    ham = 'so_do_ung_dung'
    nhanh = list(nhanh or [])
    if not 2 <= len(nhanh) <= 8:
        _loi(ham, f"số nhánh phải 2…8, khai {len(nhanh)}.")
    if not str(tam).strip() or any(not str(t).strip() for t in nhanh):
        _loi(ham, "có ô rỗng.")
    if len(set(nhanh)) != len(nhanh):
        _loi(ham, "hai nhánh trùng chữ.")
    n = len(nhanh)
    b = [f"\\node[draw,fill=nenhop,rounded corners=4pt,inner sep=5pt,font=\\bfseries,text width=2.6cm,align=center,execute at begin node={{\\hyphenpenalty=10000\\exhyphenpenalty=10000}}] (t) at (0,0) {{{_nhan(tam)}}};"]
    for k, t in enumerate(nhanh):
        phi = 90 - 360.0 * k / n + (180.0 / n if n % 2 == 0 and n > 2 else 0)
        x, y = 4.3 * math.cos(math.radians(phi)), 2.4 * math.sin(math.radians(phi))
        b.append(f"\\node[draw,rounded corners=3pt,inner sep=4pt,text width=3.0cm,align=center,font=\\small,execute at begin node={{\\hyphenpenalty=10000\\exhyphenpenalty=10000}}] (b{k}) at ({x:.3f},{y:.3f}) {{{_nhan(t)}}};")
        b.append(f"\\draw[{'-{Stealth[length=5pt]}' if mui_ten else '-'}] (t) -- (b{k});")
    body = r'\begin{tikzpicture}[line width=0.6pt]' + ''.join(b) + r'\end{tikzpicture}'
    return _xuat(body, out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  PHỔ IR / MS
# ═══════════════════════════════════════════════════════════════════
# Bảng 10.2 SGK Hóa 11 KNTT — số sóng đặc trưng (cm⁻¹). CHỈ 6 dòng này (P7).
BANG_10_2 = {
    'OH_alcohol':  (3200, 3500, '–OH (alcohol)'),
    'NH_amine':    (3000, 3300, '>N–H (amine)'),
    'CH_aldehyde': (2695, 2830, 'C–H (aldehyde)'),
    'CO_aldehyde': (1685, 1740, 'C=O (aldehyde)'),
    'CO_ketone':   (1666, 1715, 'C=O (ketone)'),
    'OH_acid':     (2500, 3300, '–OH (carboxylic acid)'),
    'CO_acid':     (1690, 1760, 'C=O (carboxylic acid)'),
    'CO_ester':    (1715, 1750, 'C=O (ester)'),
}
_RONG = {'hep': 18.0, 'vua': 45.0, 'rong': 180.0}


def pho_IR(dinh, ghi_so=True, nen_CH=True, van_tay=True, ten=None, out='hoa11_IR', tra_bytes=False):
    """Phổ hồng ngoại (IR) dựng lại theo số liệu: trục hoành số sóng 4000 → 500 cm⁻¹ (giảm dần như
       SGK), trục tung độ truyền qua (%). dinh: list dict {'so_song': 1715, 'do_sau': 0–95 (% hạ xuống,
       mặc định 70), 'rong': 'hep'|'vua'|'rong' (mặc định: 'rong' cho nhóm OH, 'hep' còn lại),
       'nhom': khoá Bảng 10.2 hoặc None}. Khoá nhóm: OH_alcohol, NH_amine, CH_aldehyde, CO_aldehyde,
       CO_ketone, OH_acid, CO_acid, CO_ester — PHANH: đỉnh có 'nhom' phải nằm TRONG khoảng Bảng 10.2
       (P7, nhận dạng bằng VỊ TRÍ). ghi_so: ghi số sóng dưới các đỉnh khai báo. nen_CH: thêm đỉnh nền
       C–H no ~2960/2870 (không ghi số). van_tay: thêm vài đỉnh nhỏ vùng 1500–600 (cố định, không
       ngẫu nhiên). ten: tên phổ in dưới (vd 'Phổ IR của chất X')."""
    ham = 'pho_IR'
    if not dinh:
        _loi(ham, "chưa khai đỉnh nào.")
    D = []
    for d in dinh:
        d = dict(d)
        v = d.get('so_song')
        if not isinstance(v, (int, float)) or not 500 <= v <= 4000:
            _loi(ham, f"so_song {v!r} phải trong 500…4000 cm⁻¹.")
        nh = d.get('nhom')
        if nh is not None:
            if nh not in BANG_10_2:
                _loi(ham, f"nhóm {nh!r} không có trong Bảng 10.2 (khoá: {', '.join(BANG_10_2)}).")
            lo, hi, ten_n = BANG_10_2[nh]
            if not lo <= v <= hi:
                _loi(ham, f"đỉnh {v} cm⁻¹ gán '{ten_n}' nằm NGOÀI khoảng Bảng 10.2 ({lo}–{hi}) — P7.")
        sau = d.get('do_sau', 70)
        if not 5 <= sau <= 95:
            _loi(ham, f"do_sau {sau} phải 5…95 (%).")
        r = d.get('rong') or ('rong' if nh in ('OH_alcohol', 'OH_acid') else 'hep')
        if r not in _RONG:
            _loi(ham, f"rong phải 'hep'|'vua'|'rong', khai {r!r}.")
        D.append((float(v), float(sau), _RONG[r] * (3.0 if nh == 'OH_acid' else 1.0), True))
    vs = sorted(x[0] for x in D)
    for a, b2 in zip(vs, vs[1:]):
        if b2 - a < 25:
            _loi(ham, f"hai đỉnh {a:g} và {b2:g} quá gần (< 25 cm⁻¹) — nhãn sẽ chồng.")
    if nen_CH:
        for v, s in ((2962, 38), (2872, 28)):
            if all(abs(v - x[0]) > 60 for x in D):
                D.append((v, s, 16.0, False))
    if van_tay:
        for v, s in ((1460, 30), (1375, 22), (1150, 26), (1050, 34), (880, 18), (720, 14)):
            if all(abs(v - x[0]) > 40 for x in D):
                D.append((v, s, 12.0, False))
    pts = []
    for k in range(0, 1401):
        x = 4000 - k * 2.5
        y = 98 - sum(s_ * math.exp(-((x - v_) / w_) ** 2) for v_, s_, w_, _ in D)
        pts.append(f"({x:.1f},{max(2.0, min(100.0, y)):.2f})")
    b = [r'\begin{tikzpicture}\begin{axis}[width=12cm,height=5.2cm,x dir=reverse,xmin=500,xmax=4000,'
         r'ymin=0,ymax=105,xtick={4000,3500,3000,2500,2000,1500,1000,500},ytick={0,20,40,60,80,100},'
         r'xlabel={Số sóng (cm$^{-1}$)},ylabel={Độ truyền qua (\%)},tick label style={font=\footnotesize},'
         r'label style={font=\small},axis lines=left,clip=false,'
         r'every axis plot/.append style={line width=0.7pt}]',
         "\\addplot[black,no marks] coordinates {" + ' '.join(pts) + "};"]
    if ghi_so:
        for v, s, w, ghi in D:
            if ghi:
                y = max(2.0, 98 - s - 2)
                b.append(f"\\node[font=\\scriptsize,anchor=north] at (axis cs:{v:.0f},{y:.1f}) {{{int(round(v))}}};")
    b.append(r'\end{axis}')
    if ten:
        b.append(f"\\node[anchor=north,font=\\small] at (5.2,-1.3) {{{_nhan(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


_KL = {'C': 12, 'H': 1, 'O': 16, 'N': 14, 'S': 32}


def pho_MS(peak, M=None, ctpt=None, ghi_so=True, ten=None, out='hoa11_MS', tra_bytes=False):
    """Phổ khối lượng (MS) dạng vạch: trục hoành m/z, trục tung cường độ tương đối (%).
       peak: dict {m/z: %} hoặc list (m/z, %). PHANH (P8): có đúng một vạch 100 %; vạch m/z LỚN
       NHẤT là ion phân tử M⁺ — nếu khai M (hoặc ctpt, máy tính M với C 12, H 1, O 16, N 14, S 32)
       thì m/z lớn nhất phải = M; không vạch nào vượt M (bỏ M+1). Chất chứa Cl/Br bị chặn (đồng vị
       ngoài SGK — P8). ghi_so: ghi m/z trên các vạch ≥ 20 % và vạch M⁺."""
    ham = 'pho_MS'
    items = sorted((peak.items() if isinstance(peak, dict) else list(peak)))
    if not items:
        _loi(ham, "chưa khai vạch nào.")
    for mz, p in items:
        if not isinstance(mz, (int, float)) or mz <= 0:
            _loi(ham, f"m/z {mz!r} không hợp lệ.")
        if not 0 < p <= 100:
            _loi(ham, f"cường độ {p!r} phải 0…100 %.")
    if sum(1 for _, p in items if p == 100) != 1:
        _loi(ham, "phải có ĐÚNG MỘT vạch 100 % (vạch cơ sở).")
    if ctpt is not None:
        dem = _doc_ctpt(ctpt)
        if any(k in dem for k in ('Cl', 'Br')):
            _loi(ham, "chất chứa Cl/Br có vạch đồng vị — ngoài SGK (P8), không dựng.")
        lech = [k for k in dem if k not in _KL]
        if lech:
            _loi(ham, f"nguyên tố {lech} chưa có trong bảng khối lượng.")
        Mt = sum(_KL[k] * n for k, n in dem.items())
        if M is not None and M != Mt:
            _loi(ham, f"M khai {M} lệch CTPT {ctpt} (M = {Mt}).")
        M = Mt
    mzmax = max(mz for mz, _ in items)
    if M is not None and mzmax != M:
        _loi(ham, f"m/z lớn nhất = {mzmax:g} nhưng M = {M:g} — vạch M⁺ phải là vạch m/z lớn nhất (P8).")
    xmax = int(math.ceil((mzmax + 8) / 10.0) * 10)
    b = [r'\begin{tikzpicture}\begin{axis}[width=11cm,height=5.4cm,xmin=0,xmax=' + str(xmax) +
         r',ymin=0,ymax=112,ytick={0,20,40,60,80,100},xlabel={$m/z$},ylabel={Cường độ tương đối (\%)},'
         r'tick label style={font=\footnotesize},label style={font=\small},axis lines=left,clip=false]']
    # 40r: nhãn m/z tránh chồng — vạch có vạch CAO HƠN sát bên (< 4,5 % trục) thì nhãn lệch sang phía ngoài;
    #      kẹp giữa hai vạch cao hơn thì nâng nhãn lên trên vạch cao nhất kề bên (gạch dẫn mảnh).
    gan = xmax * 0.045
    for mz, p in items:
        b.append(f"\\draw[line width=1.6pt] (axis cs:{mz},0) -- (axis cs:{mz},{p});")
    for mz, p in items:
        if not (ghi_so and (p >= 20 or mz == mzmax)):
            continue
        cao_phai = [q for m2, q in items if 0 < m2 - mz < gan and q > p]
        cao_trai = [q for m2, q in items if 0 < mz - m2 < gan and q > p]
        if cao_phai and not cao_trai:
            b.append(f"\\node[font=\\scriptsize,anchor=south east,inner xsep=1pt] at (axis cs:{mz},{p}) {{{_so(mz)}}};")
        elif cao_trai and not cao_phai:
            b.append(f"\\node[font=\\scriptsize,anchor=south west,inner xsep=1pt] at (axis cs:{mz},{p}) {{{_so(mz)}}};")
        elif cao_trai and cao_phai:
            y = max(cao_trai + cao_phai) + 9
            b.append(f"\\draw[black!45,line width=0.4pt] (axis cs:{mz},{p}) -- (axis cs:{mz},{y});")
            b.append(f"\\node[font=\\scriptsize,anchor=south] at (axis cs:{mz},{y}) {{{_so(mz)}}};")
        else:
            b.append(f"\\node[font=\\scriptsize,anchor=south] at (axis cs:{mz},{p}) {{{_so(mz)}}};")
    b.append(r'\end{axis}')
    if ten:
        b.append(f"\\node[anchor=north,font=\\small] at (4.6,-1.3) {{{_nhan(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  ĐỒ THỊ / BIỂU ĐỒ
# ═══════════════════════════════════════════════════════════════════
def _truc(t, ten, ham):
    t = dict(t or {})
    for k in ('min', 'max'):
        if not isinstance(t.get(k), (int, float)):
            _loi(ham, f"{ten} thiếu '{k}' (số).")
    if t['max'] <= t['min']:
        _loi(ham, f"{ten}: max phải > min.")
    return t


def do_thi_duong(day, truc_x, truc_y, thu_tu=None, luoi=True, danh_dau=True,
                 out='hoa11_dothi', tra_bytes=False):
    """Đồ thị đường nhiều dãy số liệu (vd nhiệt độ sôi theo số nguyên tử C của 4 dãy đồng đẳng).
       day: list dict {'nhan': 'A', 'diem': [(x, y), …], 'don_dieu': 'tang'|'giam'|None}.
       truc_x / truc_y: dict {'nhan': chữ trục, 'min', 'max', 'buoc' (khoảng vạch, tuỳ chọn)}.
       thu_tu: list nhãn dãy từ TRÊN xuống DƯỚI — PHANH: tại mọi hoành độ chung, thứ tự tung độ đúng
       như khai (đồ thị không cắt nhau). PHANH: hoành độ tăng ngặt; đơn điệu như khai; điểm trong khung.
       Nhãn dãy in ở đầu phải mỗi đường. danh_dau: chấm điểm số liệu."""
    ham = 'do_thi_duong'
    tx, ty = _truc(truc_x, 'truc_x', ham), _truc(truc_y, 'truc_y', ham)
    if not day:
        _loi(ham, "chưa khai dãy nào.")
    ten = [d.get('nhan') for d in day]
    if any(not t for t in ten) or len(set(ten)) != len(ten):
        _loi(ham, "mỗi dãy cần 'nhan' riêng, không trùng.")
    for d in day:
        pts = d.get('diem') or []
        if len(pts) < 2:
            _loi(ham, f"dãy {d['nhan']}: cần ≥ 2 điểm.")
        xs = [p[0] for p in pts]
        if any(b2 <= a for a, b2 in zip(xs, xs[1:])):
            _loi(ham, f"dãy {d['nhan']}: hoành độ phải tăng ngặt.")
        for x, y in pts:
            if not (tx['min'] <= x <= tx['max'] and ty['min'] <= y <= ty['max']):
                _loi(ham, f"dãy {d['nhan']}: điểm ({x}, {y}) ngoài khung trục.")
        dd = d.get('don_dieu')
        ys = [p[1] for p in pts]
        if dd == 'tang' and any(b2 <= a for a, b2 in zip(ys, ys[1:])):
            _loi(ham, f"dãy {d['nhan']} khai 'tang' nhưng số liệu không tăng ngặt.")
        if dd == 'giam' and any(b2 >= a for a, b2 in zip(ys, ys[1:])):
            _loi(ham, f"dãy {d['nhan']} khai 'giam' nhưng số liệu không giảm ngặt.")
    if thu_tu:
        if sorted(thu_tu) != sorted(ten):
            _loi(ham, "thu_tu phải liệt kê đúng các nhãn dãy.")
        bang = {d['nhan']: dict(d['diem']) for d in day}
        chung = set.intersection(*[set(v) for v in bang.values()])
        for x in sorted(chung):
            ys = [bang[t][x] for t in thu_tu]
            if any(b2 >= a for a, b2 in zip(ys, ys[1:])):
                _loi(ham, f"tại x = {x}: thứ tự tung độ không đúng {thu_tu} (đồ thị cắt nhau).")
    def tick(t):
        if 'buoc' in t:
            n = int(round((t['max'] - t['min']) / t['buoc']))
            return '{' + ','.join(f"{t['min'] + k * t['buoc']:g}" for k in range(n + 1)) + '}'
        return None
    opt = [f"xmin={tx['min']},xmax={tx['max']},ymin={ty['min']},ymax={ty['max']}",
           f"xlabel={{{_nhan(tx.get('nhan', ''))}}}", f"ylabel={{{_nhan(ty.get('nhan', ''))}}}",
           r'width=10cm,height=7cm,axis lines=left,clip=false,tick label style={font=\footnotesize},label style={font=\small}']
    if tick(tx):
        opt.append('xtick=' + tick(tx))
    if tick(ty):
        opt.append('ytick=' + tick(ty))
    if luoi:
        opt.append('grid=major,grid style={gray!30}')
    b = [r'\begin{tikzpicture}\begin{axis}[' + ','.join(opt) + ']']
    for d in day:
        co = ' '.join(f"({x},{y})" for x, y in d['diem'])
        mk = 'mark=*,mark size=1.3pt' if danh_dau else 'no marks'
        b.append(f"\\addplot[black,line width=0.8pt,{mk}] coordinates {{{co}}};")
        x, y = d['diem'][-1]
        b.append(f"\\node[anchor=west,font=\\small] at (axis cs:{x},{y}) {{{_nhan(d['nhan'])}}};")
    b.append(r'\end{axis}\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


def do_thi_cot(cot, truc_y, ghi_so=False, nhan_truc_x=None, out='hoa11_cot', tra_bytes=False):
    """Biểu đồ cột: cot = list (nhãn cột, giá trị) — vd [('A', 20), ('B', 78), ('C', 118)].
       truc_y: dict {'nhan', 'min', 'max', 'buoc'}. ghi_so=True ghi giá trị trên đầu cột (để ẩn
       số khi đề yêu cầu đọc đồ thị thì để False). PHANH: giá trị trong khung trục, nhãn không trùng."""
    ham = 'do_thi_cot'
    ty = _truc(truc_y, 'truc_y', ham)
    if not cot or len(cot) < 2:
        _loi(ham, "cần ≥ 2 cột.")
    nh = [str(c[0]) for c in cot]
    if len(set(nh)) != len(nh) or any(not t.strip() for t in nh):
        _loi(ham, "nhãn cột rỗng hoặc trùng.")
    for t, v in cot:
        if not ty['min'] <= v <= ty['max']:
            _loi(ham, f"cột {t}: {v} ngoài khung trục {ty['min']}…{ty['max']}.")
    ytk = ''
    if 'buoc' in ty:
        n = int(round((ty['max'] - ty['min']) / ty['buoc']))
        ytk = ',ytick={' + ','.join(f"{ty['min'] + k * ty['buoc']:g}" for k in range(n + 1)) + '}'
    sym = ','.join('{' + _nhan(t) + '}' for t in nh)
    co = ' '.join(f"({k},{v})" for k, (t, v) in enumerate(cot))
    b = [r'\begin{tikzpicture}\begin{axis}[ybar,bar width=0.9cm,width=' + f"{max(6, 2.2 * len(cot)):.1f}" +
         r'cm,height=6cm,axis lines=left,ymin=' + f"{ty['min']},ymax={ty['max']}" + ytk +
         r',xtick=data,xticklabels={' + sym + r'},enlarge x limits=0.25,ymajorgrids,grid style={gray!35},'
         r'tick label style={font=\small},' + f"ylabel={{{_nhan(ty.get('nhan', ''))}}}" +
         (f",xlabel={{{_nhan(nhan_truc_x)}}}" if nhan_truc_x else '') +
         (r',nodes near coords,every node near coord/.append style={font=\footnotesize}' if ghi_so else '') + ']',
         f"\\addplot[fill=gray!45,draw=black] coordinates {{{co}}};",
         r'\end{axis}\end{tikzpicture}']
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  DỤNG CỤ: bộ chuẩn độ
# ═══════════════════════════════════════════════════════════════════
_MAU_CHI_THI = {
    ('phenolphthalein', 'acid'): 'khong_mau', ('phenolphthalein', 'base'): 'hong',
    ('methyl da cam', 'acid'): 'do', ('methyl da cam', 'base'): 'vang',
    ('quỳ', 'acid'): 'do', ('quỳ', 'base'): 'xanh',
}
_TO = {'khong_mau': 'white', 'hong': 'magenta!25', 'do': 'red!35', 'vang': 'yellow!45',
       'xanh': 'blue!25', 'dd': 'dd'}


def bo_chuan_do(buret, binh, chi_thi=None, binh_la=None, trang_thai='truoc',
                out='hoa11_chuanDo', tra_bytes=False):
    """Bộ chuẩn độ: giá sắt + kẹp + burette (có vạch, khoá) chứa dung dịch 'buret' nhỏ xuống bình tam
       giác chứa 'binh'. Nhãn in thẳng tiếng Việt ở bên phải, có đường dẫn. chi_thi: 'phenolphthalein' |
       'methyl da cam' | 'quỳ' | None. binh_la: 'acid'|'base' — chất trong bình (cần khi có chỉ thị để
       máy tô ĐÚNG màu). trang_thai: 'truoc' (màu chỉ thị trong môi trường của bình) | 'diem_cuoi'
       (màu vừa đổi — môi trường của chất trong burette). PHANH: có chỉ thị thì phải khai binh_la;
       chỉ thị ngoài danh sách bị chặn."""
    ham = 'bo_chuan_do'
    if not str(buret).strip() or not str(binh).strip():
        _loi(ham, "nhãn burette / bình rỗng.")
    if trang_thai not in ('truoc', 'diem_cuoi'):
        _loi(ham, "trang_thai phải 'truoc'|'diem_cuoi'.")
    mau = 'dd'
    if chi_thi is not None:
        if chi_thi not in ('phenolphthalein', 'methyl da cam', 'quỳ'):
            _loi(ham, f"chỉ thị {chi_thi!r} chưa hỗ trợ.")
        if binh_la not in ('acid', 'base'):
            _loi(ham, "có chỉ thị thì phải khai binh_la='acid'|'base'.")
        moi_truong = binh_la if trang_thai == 'truoc' else ('base' if binh_la == 'acid' else 'acid')
        mau = _MAU_CHI_THI[(chi_thi, moi_truong)]
    b = [r'\begin{tikzpicture}[line width=0.7pt]',
         r'\fill[gray!55] (-1.6,0) rectangle (1.4,0.18);',                       # đế
         r'\fill[gray!70] (-1.15,0.18) rectangle (-1.03,6.6);',                   # trụ
         r'\draw[gray!70!black,line width=1.6pt] (-1.03,4.7) -- (-0.14,4.7);',     # kẹp
         r'\draw[gray!70!black,line width=1.1pt] (-0.14,4.55) rectangle (0.14,4.85);',
         # burette
         r'\draw[thuytinh] (-0.12,6.7) -- (-0.12,2.75) -- (-0.05,2.55);',
         r'\draw[thuytinh] (0.12,6.7) -- (0.12,2.75) -- (0.05,2.55);',
         r'\fill[blue!12] (-0.11,2.76) rectangle (0.11,6.1);',
         r'\draw[blue!50] (-0.11,6.1) -- (0.11,6.1);',
         r'\draw[thuytinh] (-0.05,2.55) -- (-0.05,2.25) -- (-0.02,2.0); \draw[thuytinh] (0.05,2.55) -- (0.05,2.25) -- (0.02,2.0);',
         r'\draw[fill=gray!30] (-0.26,2.38) rectangle (0.26,2.48);']
    for k in range(13):
        y = 6.55 - k * 0.3
        b.append(f"\\draw[thin,thuytinh] (-0.12,{y:.2f}) -- ({-0.02 if k % 5 else 0.04},{y:.2f});")
    b += [r'\fill[blue!35] (0,1.88) circle (0.035);',
          # bình tam giác
          r'\draw[thuytinh,fill=white] (-0.18,1.72) -- (-0.18,1.35) -- (-0.75,0.22) -- (0.75,0.22) -- (0.18,1.35) -- (0.18,1.72);',
          f"\\fill[{_TO[mau]}] (-0.68,0.27) -- (0.68,0.27) -- (0.43,0.75) -- (-0.43,0.75) -- cycle;",
          r'\draw[thuytinh] (-0.43,0.75) -- (0.43,0.75);',
          r'\draw[thuytinh] (-0.18,1.72) -- (0.18,1.72) (-0.75,0.22) -- (0.75,0.22);']
    nh_buret = _nhan(buret)
    nh_binh = _nhan(binh) + (f" + {_nhan(chi_thi)}" if chi_thi else '')
    b += [f"\\draw[thin] (0.12,5.4) -- (1.2,5.4) node[anchor=west,font=\\small] {{{nh_buret}}};",
          f"\\draw[thin] (0.5,0.5) -- (1.2,0.5) node[anchor=west,font=\\small] {{{nh_binh}}};",
          r'\end{tikzpicture}']
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


# ═══════════════════════════════════════════════════════════════════
#  40r — ĐỒNG PHÂN HÌNH HỌC (công thức phẳng quanh C=C, góc 120°)
# ═══════════════════════════════════════════════════════════════════
def dong_phan_hinh_hoc(tren_trai, duoi_trai, tren_phai, duoi_phai, ten=None, ghi_goc=False,
                       to_mach=False, out='hoa11_dphh', tra_bytes=False):
    """Công thức phẳng quanh liên kết đôi C=C (nằm ngang), bốn nhóm thế toả 120° — vẽ ĐỦ H.
       tren_trai/duoi_trai: hai nhóm trên C bên trái; tren_phai/duoi_phai: hai nhóm trên C bên phải
       (chữ công thức 'CH3', 'H', 'Cl', 'COOH'… hoặc chữ cái 'a','b' cho sơ đồ tổng quát).
       Máy KHÔNG suy cis/trans — người gọi đặt nhóm đúng phía; ten: chú thích ('cis-but-2-ene').
       ghi_goc: vẽ cung + '120°' ở C trái. to_mach: tô đỏ hai nhóm 'trên' (nhấn cùng phía).
       PHANH: một C mang hai nhóm GIỐNG nhau ⇒ không có đồng phân hình học (trừ chữ cái tổng quát)."""
    ham = 'dong_phan_hinh_hoc'
    nhom = [tren_trai, duoi_trai, tren_phai, duoi_phai]
    if any(not str(g).strip() for g in nhom):
        _loi(ham, "đủ 4 nhóm thế, không để trống.")
    tong_quat = all(len(str(g)) == 1 and str(g).islower() for g in nhom)
    if not tong_quat and (tren_trai == duoi_trai or tren_phai == duoi_phai):
        _loi(ham, "một nguyên tử C mang hai nhóm giống nhau — chất KHÔNG có đồng phân hình học (P14).")
    L = 1.0
    xs = [(-0.65, 0, 120, tren_trai), (-0.65, 0, 240, duoi_trai), (0.65, 0, 60, tren_phai), (0.65, 0, 300, duoi_phai)]
    b = [r'\begin{tikzpicture}[line join=round]']
    b.append(r"\node[font=\large] (A) at (-0.65,0) {C}; \node[font=\large] (B) at (0.65,0) {C};")
    b.append(r"\draw[line width=1pt] (-0.42,0.07) -- (0.42,0.07) (-0.42,-0.07) -- (0.42,-0.07);")
    for k, (x, y, g, lab) in enumerate(xs):
        c, s_ = math.cos(math.radians(g)), math.sin(math.radians(g))
        b.append(f"\\draw[line width=1pt] ({x + 0.26 * c:.3f},{y + 0.26 * s_:.3f}) -- ({x + (L - 0.25) * c:.3f},{y + (L - 0.25) * s_:.3f});")
        mau = 'red!75!black' if to_mach and k in (0, 2) else 'black'
        txt = f"${lab}$" if tong_quat else _nhan(lab)
        anc = 'east' if x < 0 else 'west'
        b.append(f"\\node[font=\\large,text={mau},anchor={anc},inner sep=1pt] at ({x + L * c:.3f},{y + L * s_:.3f}) {{{txt}}};")
    if ghi_goc:
        b.append(r"\draw[thin,gray!70] (-0.25,0.0) ++(0:0) (-0.65,0) ++(120:0.45) arc (120:240:0.45);"
                 r"\node[font=\scriptsize] at (-1.3,0) {120°};")
    if ten:
        b.append(f"\\node[anchor=north,font=\\small] at (0,-1.25) {{{_ten_dphh(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)


def _ten_dphh(ten):
    """40s: tiền tố cis-/trans-/E-/Z- in NGHIÊNG (quy ước danh pháp), phần còn lại như _nhan."""
    m = re.match(r'^\s*(cis|trans|E|Z)\s*-\s*(.+)$', str(ten))
    if not m:
        return _nhan(ten)
    return r'\textit{' + m.group(1) + '}-' + _nhan(m.group(2))


# ═══════════════════════════════════════════════════════════════════
#  40r — VÒNG NGƯNG TỤ / VÒNG CẦU (thư viện khung cố định, công thức khung)
# ═══════════════════════════════════════════════════════════════════
def _hex(cx, cy, r=0.8, g0=90):
    return [(cx + r * math.cos(math.radians(g0 + 60 * k)), cy + r * math.sin(math.radians(g0 + 60 * k))) for k in range(6)]


def _khung_vnt(chat):
    """Trả (đoạn đơn, đoạn đôi [(p, q, tâm vòng hoặc None)], nhãn [(p, chữ, anchor)], CTPT)."""
    r = 0.8
    h = r * math.sqrt(3) / 2
    don, doi, nhan = [], [], []
    if chat in ('naphthalene',):
        T, B = (0, r / 2), (0, -r / 2)
        Lr = [T, (-h, r), (-2 * h, r / 2), (-2 * h, -r / 2), (-h, -r), B]
        Rr = [T, (h, r), (2 * h, r / 2), (2 * h, -r / 2), (h, -r), B]
        for ring in (Lr, Rr):
            for k in range(5):
                don.append((ring[k], ring[k + 1]))
        doi = [(T, B, (-h, 0)), (Lr[1], Lr[2], (-h, 0)), (Lr[3], Lr[4], (-h, 0)), (Rr[1], Rr[2], (h, 0)), (Rr[3], Rr[4], (h, 0))]
        don = [d for d in don if not any({d[0], d[1]} == {p, q} for p, q, _ in doi)]
        return don, doi, nhan, 'C10H8'
    if chat == 'catechin':
        # flavan-3-ol: vòng A (thơm, OH ở C5, C7) ngưng tụ vòng C (O1, C2–C3–C4); vòng B 3',4'-diOH ở C2
        T, B = (0, r / 2), (0, -r / 2)
        Lr = [T, (-h, r), (-2 * h, r / 2), (-2 * h, -r / 2), (-h, -r), B]
        Rr = [T, (h, r), (2 * h, r / 2), (2 * h, -r / 2), (h, -r), B]
        O1, C2, C3 = Rr[1], Rr[2], Rr[3]
        for ring in (Lr, Rr):
            for k in range(5):
                don.append((ring[k], ring[k + 1]))
        doi = [(T, B, (-h, 0)), (Lr[1], Lr[2], (-h, 0)), (Lr[3], Lr[4], (-h, 0))]
        don = [d for d in don if not any({d[0], d[1]} == {p, q} for p, q, _ in doi)]
        nhan.append((O1, 'O', 'center'))
        def oh(goc_tu, dinh, chu):
            g = math.radians(goc_tu)
            q = (dinh[0] + 0.62 * math.cos(g), dinh[1] + 0.62 * math.sin(g))
            don.append((dinh, q)); nhan.append((q, chu, 'center'))
        oh(150, Lr[2], 'HO')                      # 7-OH
        oh(270, Lr[4], 'OH')                      # 5-OH
        oh(-30, C3, 'OH')                         # 3-OH
        P = (C2[0] + r * math.cos(math.radians(30)), C2[1] + r * math.sin(math.radians(30)))
        don.append((C2, P))
        tB = (P[0] + r * math.cos(math.radians(30)), P[1] + r * math.sin(math.radians(30)))
        vB = _hex(tB[0], tB[1], r, g0=210)       # vB[0] = C1' nối C2
        for k in range(6):
            a, c = vB[k], vB[(k + 1) % 6]
            (doi.append((a, c, tB)) if k % 2 == 1 else don.append((a, c)))
        oh(90, vB[4], 'OH')                       # 3'-OH
        oh(30, vB[3], 'OH')                       # 4'-OH
        return don, doi, nhan, 'C15H14O6'
    if chat in ('alpha_pinene', 'beta_pinene'):
        v = _hex(0, 0, r)                      # v0 đỉnh trên … quay chiều kim đồng hồ âm (90, 150, 210…)
        C7, C1, C2, C3, C4, C5 = v[0], v[5], v[4], v[3], v[2], v[1]
        C6 = (0, r + 0.75)
        ring = [(C7, C1), (C1, C2), (C2, C3), (C3, C4), (C4, C5), (C5, C7), (C1, C6), (C5, C6)]
        don += ring
        don += [(C6, (C6[0] - 0.6, C6[1] + 0.45)), (C6, (C6[0] + 0.6, C6[1] + 0.45))]   # gem-dimethyl
        if chat == 'alpha_pinene':
            don.remove((C2, C3))
            doi.append((C2, C3, (0, 0)))
            don.append((C2, (C2[0] + 0.75, C2[1] - 0.25)))                          # CH3 trên C2
            return don, doi, nhan, 'C10H16'
        Cx = (C2[0] + 0.75, C2[1] - 0.25)
        doi.append((C2, Cx, None))                                                   # =CH2 ngoài vòng
        return don, doi, nhan, 'C10H16'
    if chat in ('camphor', 'borneol'):
        # phối cảnh bicyclo[2.2.1]: C1, C4 đầu cầu; C2–C3 cạnh trước (dưới), C5–C6 cạnh sau (ngắn, hơi cao);
        # cầu C7 ở trên — không nét nào cắt nhau
        C1, C4 = (-1.0, 0.0), (1.0, 0.0)
        C2, C3 = (-0.5, -0.8), (0.5, -0.8)
        C6, C5 = (-0.42, 0.2), (0.42, 0.2)
        C7 = (0.0, 1.0)
        don += [(C1, C2), (C2, C3), (C3, C4), (C4, C5), (C5, C6), (C6, C1), (C1, C7), (C4, C7)]
        don += [(C7, (-0.55, 1.5)), (C7, (0.55, 1.5)), (C1, (C1[0] - 0.75, C1[1]))]   # 7,7-dimethyl + 1-methyl
        O = (C2[0] - 0.3, C2[1] - 0.7)
        if chat == 'camphor':
            doi.append((C2, O, None))
            nhan.append((O, 'O', 'north'))
            return don, doi, nhan, 'C10H16O'
        don.append((C2, O))
        nhan.append((O, 'OH', 'north'))
        return don, doi, nhan, 'C10H18O'
    return None


VONG_NGUNG_TU = ('naphthalene', 'alpha_pinene', 'beta_pinene', 'camphor', 'borneol', 'catechin')


def vong_ngung_tu(chat, ctpt=None, ten=None, out='hoa11_vongNT', tra_bytes=False):
    """Công thức khung chất có VÒNG NGƯNG TỤ / VÒNG CẦU mà cong_thuc_khung chưa bố trí được.
       chat: 'naphthalene' · 'alpha_pinene' · 'beta_pinene' · 'camphor' · 'borneol' · 'catechin' (thư viện khung
       cố định — vẽ đúng SGK). ctpt: CTPT mong đợi — lệch là DỪNG. ten: chú thích dưới hình
       ('α-pinene' in được). PHANH: chat ngoài thư viện."""
    ham = 'vong_ngung_tu'
    k = _khung_vnt(chat)
    if k is None:
        _loi(ham, f"chat {chat!r} chưa có (dùng: {', '.join(VONG_NGUNG_TU)}).")
    don, doi, nhan, ct = k
    if ctpt is not None and _doc_ctpt(ctpt) != _doc_ctpt(ct):
        _loi(ham, f"CTPT khai {ctpt} lệch {chat} ({ct}).")
    rut = {tuple(p) for p, _, _ in nhan}
    dai = {tuple(p): len(t) for p, t, _ in nhan}
    def cat(p, q):          # rút ngắn đầu có nhãn chữ (cả hai đầu — O trong vòng)
        x0, y0 = p; x1, y1 = q
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        if tuple(q) in rut:
            d = 0.22 if dai[tuple(q)] == 1 else 0.22 + 0.16 * abs(ux)
            x1, y1 = x1 - ux * d, y1 - uy * d
        if tuple(p) in rut:
            d = 0.22 if dai[tuple(p)] == 1 else 0.22 + 0.16 * abs(ux)
            x0, y0 = x0 + ux * d, y0 + uy * d
        return (x0, y0), (x1, y1)
    b = [r'\begin{tikzpicture}[line join=round,line cap=round]']
    for p, q in don:
        (x0, y0), (x1, y1) = cat(p, q)
        b.append(f"\\draw[line width=1.1pt] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});")
    for p, q, tam in doi:
        (x0, y0), (x1, y1) = cat(p, q)
        b.append(f"\\draw[line width=1.1pt] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});")
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L * 0.13, (x1 - x0) / L * 0.13
        if tam is not None:                 # nét trong hướng vào tâm vòng, ngắn hơn
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            if (tam[0] - mx) * nx + (tam[1] - my) * ny < 0:
                nx, ny = -nx, -ny
            sx, sy = (x1 - x0) * 0.15, (y1 - y0) * 0.15
            b.append(f"\\draw[line width=1.1pt] ({x0 + nx + sx:.3f},{y0 + ny + sy:.3f}) -- ({x1 + nx - sx:.3f},{y1 + ny - sy:.3f});")
        else:
            b.append(f"\\draw[line width=1.1pt] ({x0 + nx:.3f},{y0 + ny:.3f}) -- ({x1 + nx:.3f},{y1 + ny:.3f});")
    for p, t, anc in nhan:
        b.append(f"\\node[font=\\large,inner sep=1pt] at ({p[0]:.3f},{p[1] - 0.05:.3f}) {{{t}}};")
    if ten:
        b.append(f"\\node[anchor=north,font=\\small] at (current bounding box.south) {{{_nhan(ten)}}};")
    b.append(r'\end{tikzpicture}')
    return _xuat(''.join(b), out, tra_bytes, ham=ham)
