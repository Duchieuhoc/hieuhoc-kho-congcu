#!/usr/bin/env python3
# Self-test hinh_hoa10_ch07.py (mốc 40e): render toàn hàm + kiểm CUA_RENDER/CHU_GIAI + PHANH nghĩa.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa10_ch07 as M

CA = [   # (hàm, tham số mẫu) — bám NGUON/PHIEU HOA10_CH07
    ('so_do_dieu_che_khi', dict(khi='Cl2', buoc=[
        ('binh_cau_phieu', {'phieu': 'HCl đặc', 'binh': 'MnO2', 'dun': True}),
        ('binh_rua_khi', {'dd': 'NaCl', 'nhan': 'bình 1'}),
        ('binh_rua_khi', {'dd': 'H2SO4 đặc', 'nhan': 'bình 2'}),
        ('binh_thu', {'kieu': 'ngua', 'nhan': 'Cl2', 'nut': 'bông tẩm NaOH'})])),
    ('so_do_dieu_che_khi', dict(khi='HCl', buoc=[('dai_phun', {'khi': 'HCl', 'nuoc': 'nước có quỳ tím'})])),
]
SAI = [
    ('so_do_dieu_che_khi', dict(khi='H2', buoc=[('binh_cau_phieu', {'phieu': 'HCl', 'binh': 'Zn'}),
                                                ('binh_thu', {'kieu': 'ngua'})])),          # H2 nhẹ mà thu ngửa
    ('so_do_dieu_che_khi', dict(khi='HCl', buoc=[('binh_cau_phieu', {'phieu': 'H2SO4 đặc', 'binh': 'NaCl'}),
                                                 ('binh_thu', {'kieu': 'day_nuoc'})])),     # HCl tan nhiều
    ('so_do_dieu_che_khi', dict(khi='Cl2', buoc=[('binh_cau_phieu', {'phieu': 'HCl đặc', 'binh': 'KMnO4'}),
                                                 ('binh_rua_khi', {'dd': 'NaOH'}),
                                                 ('binh_thu', {'kieu': 'ngua'})])),         # khí acid qua kiềm
    ('so_do_dieu_che_khi', dict(khi='O2', buoc=[('binh_thu', {'kieu': 'ngua'}),
                                                ('binh_cau_phieu', {'phieu': 'H2O2', 'binh': 'MnO2'})])),  # sai thứ tự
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
