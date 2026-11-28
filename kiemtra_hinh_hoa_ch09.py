#!/usr/bin/env python3
# Self-test hinh_hoa_ch09.py (mốc 39a): render toàn hàm + kiểm CHU_GIAI & CUA_RENDER.
import sys
sys.path.insert(0, '/home/claude/kho')
import hinh_hoa_ch09 as M

fns = ['trang_bac', 'mau_iodine', 'thuy_phan_tinh_bot',
       'quang_hop', 'dong_tu_protein', 'mach_polymer']
assert set(fns) == M.CUA_RENDER, "CUA_RENDER lệch danh sách hàm"
ok = 0
for name in fns:
    fn = getattr(M, name)
    assert hasattr(fn, 'CHU_GIAI') and fn.CHU_GIAI, f"{name} thiếu .CHU_GIAI"
    p = fn(out=f'_t_{name}')
    assert p and __import__('os').path.getsize(p) > 0, f"{name} render rỗng"
    print(f"  ✓ {name:22s} → {p}  (chú giải {len(fn.CHU_GIAI)} ý)")
    ok += 1
print(f"PASS {ok}/{len(fns)} hàm render sạch + đủ CHU_GIAI.")
