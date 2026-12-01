#!/usr/bin/env python3
# Self-test hinh_hoa10_ch01.py (mốc 40a): render toàn hàm + kiểm CUA_RENDER/CHU_GIAI + PHANH nghĩa.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa10_ch01 as M

CA = {   # hàm → tham số mẫu (bám đúng NGUON/PHIEU HOA10_CH01)
    'o_orbital':          dict(phan_lop=[('1s^2', '↑↓'), ('2s^2', '↑↓'), ('2p^3', '↑|↑|↑')]),
    'pho_khoi_luong':     dict(vach=[(35, 17, 'Cl', 75.77), (37, 17, 'Cl', 24.23)]),
    'ong_tia_am_cuc':     {},
    'thi_nghiem_la_vang': {},
    'mo_phong_la_vang':   {},
    'dang_orbital':       {},
    'dam_may_electron':   {},
    'ki_hieu_nguyen_tu':  {},
    'chu_giai_cau_hinh':  {},
}
CO_CHU_GIAI = {'pho_khoi_luong', 'ong_tia_am_cuc', 'thi_nghiem_la_vang',
               'ki_hieu_nguyen_tu', 'chu_giai_cau_hinh'}
assert set(CA) == M.CUA_RENDER, "CUA_RENDER lệch danh sách hàm"
ok = 0
for name, kw in CA.items():
    fn = getattr(M, name)
    assert hasattr(fn, 'CHU_GIAI'), f"{name} thiếu .CHU_GIAI"
    if name in CO_CHU_GIAI:
        assert fn.CHU_GIAI, f"{name} phải có chú giải"
    p = fn(out=f'_t_{name}', **kw)
    assert p and os.path.getsize(p) > 0, f"{name} render rỗng"
    print(f"  ✓ {name:20s} → {p}  (chú giải {len(fn.CHU_GIAI)} ý)")
    ok += 1

# PHANH nghĩa — các lời gọi SAI phải bị chặn
assert M.o_orbital([('2p^3', '↑↓|↑| ')], cho_phep_sai=True, out='_t_saicoy')  # cố ý sai: cho qua
SAI = [
    ('o_orbital', dict(phan_lop=[('2p^3', '↑↓|↑| ')])),          # sai Hund
    ('o_orbital', dict(phan_lop=[('1s^2', '↑↑')])),               # Pauli: 2e cùng chiều
    ('o_orbital', dict(phan_lop=[('2p^4', '↑|↑|↑')])),            # số e lệch nhãn
    ('o_orbital', dict(phan_lop=[('1p^1', '↑| | ')])),            # phân lớp không tồn tại
    ('pho_khoi_luong', dict(vach=[(35, 17, 'Cl', 70), (37, 17, 'Cl', 20)])),   # tổng ≠ 100
    ('pho_khoi_luong', dict(vach=[(35, 17, 'Cl', 75.77), (37, 18, 'Ar', 24.23)])),  # khác Z
    ('mo_phong_la_vang', dict(lan=['bat_nguoc'] * 3 + ['thang'] * 2)),  # đa số không đi thẳng
]
chan = 0
for name, kw in SAI:
    try:
        getattr(M, name)(out='_t_sai', **kw)
        print(f"  ✗ PHANH LỌT: {name}({kw})")
    except ValueError as e:
        chan += 1
        print(f"  ✓ chặn: {str(e)[:70]}")
assert chan == len(SAI), "có lời gọi sai lọt PHANH"
print(f"PASS {ok}/{len(CA)} hàm render sạch · PHANH chặn {chan}/{len(SAI)} ca sai.")
