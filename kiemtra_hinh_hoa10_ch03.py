#!/usr/bin/env python3
# Self-test hinh_hoa10_ch03.py (mốc 40c): render toàn hàm + kiểm CUA_RENDER/CHU_GIAI + PHANH nghĩa.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa10_ch03 as M

CA = [   # (hàm, tham số mẫu) — bám NGUON/PHIEU HOA10_CH03
    ('ki_hieu_electron',     dict(ki_hieu='N', so_e=5)),
    ('ki_hieu_electron',     dict(ki_hieu='Mg', so_e=2, ghep_cap=True)),
    ('cong_thuc_electron',   dict(spec='SO2', kieu='lewis')),
    ('cong_thuc_electron',   dict(spec={'nt': [('C', 0, 0), ('O', 1, 0)], 'lk': [(0, 1, 2), (1, 0, 'cho')]}, kieu='lewis')),  # 40k CO
    ('cong_thuc_electron',   dict(spec='NH3')),
    ('cong_thuc_electron',   dict(spec='CO2', kieu='lewis')),
    ('cong_thuc_electron',   dict(spec='N2', kieu='cau_tao')),
    ('so_do_lien_ket',       dict(trai=[('Na', 1), ('Cl', 7)], kieu='ion', phai='NaCl')),
    ('so_do_lien_ket',       dict(trai=[('H', 1), ('Cl', 7)], phai='HCl', ba_dang=True)),
    ('tinh_the_nacl',        dict(kieu='rong')),
    ('dung_cu_thu_dan_dien', dict(den_sang=True, coc='dd NaCl')),
    ('xen_phu_orbital',      dict(kieu='s-p')),
    ('xen_phu_orbital',      dict(kieu='pi')),
    ('lien_ket_hydrogen',    dict(chuoi=[('O', 'H'), ('O', 'H'), ('O', 'H', False)])),
    ('luong_cuc_tam_thoi',   {}),
    ('cong_thuc_cau_tao',    dict(mau='ethanol')),
    ('tiep_xuc_phan_tu',     dict(kieu='ca_hai')),
    ('truc_so_delta_chi',    {}),
]
SAI = [
    ('ki_hieu_electron',     dict(ki_hieu='N', so_e=9)),                  # quá 8 e hoá trị
    ('ki_hieu_electron',     dict(ki_hieu='O', so_e=6, ghep_cap=True)),   # ghép cặp chỉ cho 2 e
    ('cong_thuc_electron',   dict(spec='BF3')),                           # thiếu octet (cần cho_phep_ngoai_le)
    ('so_do_lien_ket',       dict(trai=[('Ca', 2), ('Cl', 7)], kieu='ion')),  # e nhường ≠ nhận
    ('dung_cu_thu_dan_dien', dict(den_sang=True)),                        # có kết quả mà không có vật thử
    ('lien_ket_hydrogen',    dict(chuoi=[('C', 'H'), ('C', 'H')])),        # C không tạo LK hydrogen
    ('cong_thuc_cau_tao',    dict(spec={'nt': [('C', 0, 0), ('O', 1, 0)], 'lk': [(0, 1, 1)]})),  # sai hoá trị
    ('xen_phu_orbital',      dict(kieu='d-d')),                           # kiểu không có
]
ok = 0
for name, kw in CA:
    fn = getattr(M, name)
    assert hasattr(fn, 'CHU_GIAI'), f"{name} thiếu .CHU_GIAI"
    p = fn(out=f'_t_{name}', **kw)
    assert p and os.path.getsize(p) > 0, f"{name} render rỗng"
    print(f"  ✓ {name:22s} → {p}  (chú giải {len(fn.CHU_GIAI)} ý)")
    ok += 1
assert {n for n, _ in CA} == M.CUA_RENDER, "CUA_RENDER lệch danh sách hàm"
chan = 0
for name, kw in SAI:
    try:
        getattr(M, name)(out='_t_sai', **kw)
        print(f"  ✗ PHANH LỌT: {name}({kw})")
    except ValueError as e:
        chan += 1
        print(f"  ✓ chặn: {str(e)[:70]}")
assert chan == len(SAI), "có lời gọi sai lọt PHANH"
print(f"PASS {ok}/{len(CA)} ca render sạch ({len(M.CUA_RENDER)} hàm) · PHANH chặn {chan}/{len(SAI)} ca sai.")
