#!/usr/bin/env python3
# Self-test hinh_hoa10_ch06.py (mốc 40d): render toàn hàm + kiểm CUA_RENDER/CHU_GIAI + PHANH nghĩa.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa10_ch06 as M

CA = [   # (hàm, tham số mẫu) — bám NGUON/PHIEU HOA10_CH06
    ('do_thi_dong_hoc', dict(duong=[{'ten': 'A', 'dang': 'tang', 'tiem_can': 1.0, 'toc': 1.2},
                                    {'ten': 'B', 'dang': 'tang', 'tiem_can': 1.0, 'toc': 0.5, 'net': 'dut'}],
                             dinh_tinh=True, nhan_truc=('Thể tích khí', 'Thời gian'))),
    ('do_thi_dong_hoc', dict(diem=[(0, 0), (1, 30), (2, 48), (3, 58), (4, 62)],
                             nhan_truc=('V (mL)', 't (phút)'))),
    ('gian_do_nang_luong', dict(toa_nhiet=True, xuc_tac=True)),
    ('gian_do_nang_luong', dict(toa_nhiet=False)),
    ('xi_lanh_nen_khi', {}),
]
SAI = [
    ('do_thi_dong_hoc', dict(diem=[(0, 0), (2, 30), (1, 40)])),                       # x không tăng ngặt
    ('do_thi_dong_hoc', dict(duong=[{'ten': 'A', 'dang': 'tang', 'dau': 2, 'tiem_can': 1}])),  # "tăng" mà tiệm cận thấp hơn
    ('do_thi_dong_hoc', dict(diem=[(0, 0), (1, 50)], truc_y=(0, 40, 10))),            # điểm ra ngoài trục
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
