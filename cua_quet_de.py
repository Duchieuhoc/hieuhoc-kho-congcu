#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
# cua_quet_de.py — CỬA QUÉT ĐỀ (hậu kiểm markdown nguồn, chạy TRƯỚC khi build docx)
#   Song sinh với cua_quet_hinh.py. Ép CHUAN_TRINHBAY_DE_TOAN_HH2627 §5/§5.6/§5bis
#   + vài điểm QC cấu trúc của QUY_TAC_RADE — để MỌI OB/MỌI LỚP ra đề một chuẩn.
#   PHẠM VI: đề TRẮC NGHIỆM (HK lớp 6–12 + tốt nghiệp THPT). Đề TỰ LUẬN thuần
#   (vào 10 ĐN) tự nhận diện → báo "không áp dụng", không kiểm TN.
#
#   Chặn (■ = lỗi cứng, ▲ = cảnh báo):
#     ■ NHÃN sai (§5bis): không phải 'Đáp án:'/'Lời giải:' (→ **Đáp:, Lời giải., ĐA, → Đ/S…)
#     ■ DÍNH ĐOẠN (§5.6): dẫn dính phương án, hoặc phương án dính 'Đáp án:' cùng dòng
#     ■ NHÃN MẶT PHẲNG bọc $…$ (§5): $(ABD)$ — phải text thường
#     ■ PHƯƠNG ÁN không đủ 4 marker đậm **A.**…**D.** trên một dòng (§5)
#     ■ ĐÁP ÁN Phần I không hợp lệ (thiếu / không thuộc A–D)
#     ■ Đ/S không đủ 4 ý a) b) c) d) (§3)
#     ■ CẤU TRÚC lệch khung (--khung): sai số câu mỗi phần
#     ▲ ĐÁP ÁN Phần I lệch cân bằng / 4 câu đầu thẳng A-B-C-D (QC ⑨)
#     ▲ PHƯƠNG ÁN trùng nhau trong một câu (QC ①)
#
#   Dùng:  python3 cua_quet_de.py <de.md> [--khung "I=12;II=2;III=4;IV=3"] [--hs <hs.md>]
#   Mã thoát: 0 = sạch, 1 = có lỗi cứng, 2 = lỗi dùng.
# ═══════════════════════════════════════════════════════════════════
import re, sys

RE_PHAN   = re.compile(r'^\s*(?:#+\s*)?PHẦN\s+(IV|III|II|I)\b')
RE_CAU    = re.compile(r'^\s*\*\*(?:Câu|Bài)\s+(\d+)\.\*\*')
RE_OPT    = re.compile(r'\*\*A\.\*\*.*\*\*B\.\*\*.*\*\*C\.\*\*.*\*\*D\.\*\*')
RE_A_MID  = re.compile(r'\S.*\*\*A\.\*\*')           # có ký tự trước **A.** trên cùng dòng
RE_DAP_I  = re.compile(r'^\s*Đáp án:\s*([A-D])\.')
RE_MP     = re.compile(r'\$\([A-Z0-9][A-Za-z0-9,() ]*\)\$')   # nhãn mặt phẳng bọc $…$
RE_YDS    = re.compile(r'^\s*([a-d])\)\s')
# nhãn sai thường gặp
BAD_NHAN = [
    (re.compile(r'→\s*\*\*Đáp'), "→ **Đáp:** (phải 'Đáp án:')"),
    (re.compile(r'\bLời giải\.'), "'Lời giải.' (chấm — phải 'Lời giải:')"),
    (re.compile(r'\bĐA\s*:'),     "'ĐA:' (phải 'Đáp án:')"),
    (re.compile(r'→\s*Đ/S'),      "'→ Đ/S' (bỏ — đặt 'Đáp án: a) Đ…')"),
    (re.compile(r'\bĐáp án(?![:\w])'), "'Đáp án' thiếu dấu ':'"),
]

def _opts(line):
    """Tách 4 phương án text từ dòng options (bỏ marker)."""
    parts = re.split(r'\*\*[A-D]\.\*\*', line)
    return [p.strip(' .') for p in parts[1:5]] if len(parts) >= 5 else []

def quet(path, khung=None, hs_path=None):
    loi, canh = [], []
    try:
        lines = open(path, encoding='utf-8').read().split('\n')
    except OSError as e:
        print(f"Không đọc được {path}: {e}", file=sys.stderr); sys.exit(2)

    phan = None
    dem = {'I': 0, 'II': 0, 'III': 0, 'IV': 0}   # số câu mỗi phần
    dap_I = []                                   # đáp án Phần I theo thứ tự
    cur_cau = None; cur_phan_cau = None
    ds_letters = set(); seen_dap = False         # ý Đ/S TRƯỚC dòng 'Đáp án:'
    n_opt = 0                                    # số dòng phương án TN (nhận diện đề tự luận)

    def chot_ds():
        if cur_phan_cau == 'II' and cur_cau is not None and ds_letters and ds_letters != set('abcd'):
            thieu = sorted(set('abcd') - ds_letters)
            loi.append(f"Câu {cur_cau} (Phần II): ý Đ/S = {sorted(ds_letters)} — "
                       + (f"thiếu {thieu}" if thieu else "dư") + " (phải đủ a) b) c) d)).")

    for i, ln in enumerate(lines, 1):
        mp = RE_PHAN.match(ln)
        if mp:
            chot_ds(); phan = mp.group(1); cur_cau = None; continue
        mc = RE_CAU.match(ln)
        if mc:
            chot_ds()
            if phan: dem[phan] += 1
            cur_cau = mc.group(1); cur_phan_cau = phan
            ds_letters = set(); seen_dap = False
        # nhãn sai (mọi dòng)
        for rx, msg in BAD_NHAN:
            if rx.search(ln): loi.append(f"Dòng {i}: nhãn sai — {msg}")
        # nhãn mặt phẳng bọc $…$
        if RE_MP.search(ln):
            loi.append(f"Dòng {i}: nhãn mặt phẳng bọc $…$ — {RE_MP.search(ln).group()} phải để text thường.")
        # dòng phương án
        if RE_OPT.search(ln):
            n_opt += 1
            # dính dẫn?
            if RE_A_MID.match(ln) and not ln.lstrip().startswith('**A.**'):
                loi.append(f"Dòng {i}: DẪN dính phương án (§5.6) — tách **A.** sang đoạn riêng.")
            # dính đáp án?
            if 'Đáp án:' in ln or 'Lời giải:' in ln:
                loi.append(f"Dòng {i}: phương án dính 'Đáp án/Lời giải' cùng dòng (§5.6).")
            # phương án trùng trong câu?
            ops = _opts(ln)
            if ops and len(set(ops)) < 4 and all(ops):
                canh.append(f"Dòng {i}: 4 phương án không phân biệt (QC ①) — {ops}.")
        # ý Đ/S (chỉ đếm mệnh đề TRƯỚC dòng 'Đáp án:'; sau đó là lời giải)
        if cur_phan_cau == 'II':
            if re.match(r'^\s*Đáp án:', ln): seen_dap = True
            elif not seen_dap:
                my = RE_YDS.match(ln)
                if my: ds_letters.add(my.group(1))
        # đáp án Phần I
        if cur_phan_cau == 'I':
            md = RE_DAP_I.match(ln)
            if md: dap_I.append(md.group(1))
    chot_ds()

    # Nhận diện ĐỀ TỰ LUẬN (vào 10 ĐN): không có phương án TN → cửa quét TN KHÔNG áp dụng.
    if n_opt == 0 and not ds_letters:
        canh.append("ĐỀ TỰ LUẬN (không có phương án TN) — cửa quét này cho đề TRẮC NGHIỆM "
                    "(HK/tốt nghiệp). Đề tự luận (vào 10) không áp dụng; chỉ dùng chung khối đầu đề.")
        return loi, canh, dem   # bỏ qua mọi kiểm TN (khung/cân bằng/Đ-S) để khỏi báo lỗi giả

    # cấu trúc khớp khung
    if khung:
        for k, v in khung.items():
            if dem.get(k, 0) != v:
                loi.append(f"CẤU TRÚC: Phần {k} có {dem.get(k,0)} câu — khung yêu cầu {v}.")

    # cân bằng đáp án Phần I (QC ⑨)
    if dap_I:
        n = len(dap_I)
        if n >= 4 and dap_I[:4] == ['A', 'B', 'C', 'D']:
            canh.append("QC ⑨: 4 câu đầu Phần I rơi thẳng A-B-C-D — phải trộn.")
        from collections import Counter
        c = Counter(dap_I)
        if c and (max(c.values()) - min(c.get(x, 0) for x in 'ABCD')) > max(2, n // 3):
            canh.append(f"QC ⑨: đáp án Phần I lệch cân bằng — {dict(c)} (nên rải đều A/B/C/D).")

    # đồng bộ HS ↔ GV (QC ⑫): số câu mỗi phần khớp
    if hs_path:
        try:
            hl = open(hs_path, encoding='utf-8').read().split('\n')
            dh = {'I':0,'II':0,'III':0,'IV':0}; ph=None
            for ln in hl:
                m=RE_PHAN.match(ln)
                if m: ph=m.group(1); continue
                if RE_CAU.match(ln) and ph: dh[ph]+=1
            for k in dem:
                if dem[k]!=dh[k]:
                    loi.append(f"HS↔GV lệch (QC ⑫): Phần {k} GV={dem[k]} vs HS={dh[k]}.")
            # HS không được lộ đáp án/lời giải
            lo = sum(1 for ln in hl if re.match(r'^\s*(Đáp án:|Lời giải:)', ln))
            if lo: loi.append(f"HS LỘ đáp án/lời giải: {lo} dòng — phải ẩn sạch (§5ter).")
        except OSError as e:
            canh.append(f"Không đọc được HS {hs_path}: {e}")

    return loi, canh, dem

def _parse_khung(s):
    d = {}
    for kv in s.split(';'):
        if '=' in kv:
            k, v = kv.split('='); d[k.strip()] = int(v)
    return d

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    khung = None; hs = None
    if '--khung' in sys.argv: khung = _parse_khung(sys.argv[sys.argv.index('--khung')+1])
    if '--hs' in sys.argv:    hs = sys.argv[sys.argv.index('--hs')+1]
    if not args:
        print('Dùng: python3 cua_quet_de.py <de.md> [--khung "I=12;II=2;III=4;IV=3"] [--hs <hs.md>]', file=sys.stderr)
        sys.exit(2)
    loi, canh, dem = quet(args[0], khung, hs)
    print(f"Cấu trúc đọc được: {dem}")
    for c in canh: print("▲", c)
    if loi:
        print(f"\n■ {len(loi)} LỖI CỨNG:")
        for l in loi: print("  ■", l)
        sys.exit(1)
    print(f"✅ SẠCH — {args[0]} đạt chuẩn trình bày HH2627" + (f" (+{len(canh)} cảnh báo)" if canh else "") + ".")
    sys.exit(0)
