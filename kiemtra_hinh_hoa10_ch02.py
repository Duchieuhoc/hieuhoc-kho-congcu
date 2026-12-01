#!/usr/bin/env python3
# Self-test hinh_hoa10_ch02.py (mốc 40b): render toàn hàm + kiểm CUA_RENDER/CHU_GIAI + PHANH nghĩa.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa10_ch02 as M

CA = [   # (hàm, tham số mẫu) — bám NGUON/PHIEU HOA10_CH02
    ('o_nguyen_to',        dict(Z=12, ki_hieu='Mg', ten='Magnesium', nguyen_tu_khoi=24.31, cau_hinh='[Ne]3s^2')),
    ('bang_tuan_hoan',     dict(kieu='day_du')),
    ('bang_tuan_hoan',     dict(kieu='rut_gon', danh_dau={11: 'X', 17: 'Y'}, an_ki_hieu=True)),
    ('bang_tuan_hoan',     dict(kieu='nhom_A', chi_hien=[3, 11, 19])),
    ('bang_tuan_hoan',     dict(kieu='nen_mau', mui_ten=[('xuong', 1), ('phai', 1)])),
    ('luoi_o_vi_tri',      dict(so_hang=2, so_cot=3, o={(1, 1): 'X', (2, 3): 'Y'},
                                nhan_hang=['2', '3'], nhan_cot=['VA', 'VIA', 'VIIA'])),
    ('do_thi_tuan_hoan',   dict(diem=[(11, 'Na', 186), (12, 'Mg', 160), (13, 'Al', 143), (14, 'Si', 117),
                                      (15, 'P', 110), (16, 'S', 104), (17, 'Cl', 99)],
                                nhan_truc_dung='Bán kính (pm)', cham_theo_gia_tri=True)),
    ('ban_kinh_nguyen_tu', dict(du_lieu={(2, 1): (3, 'Li', 152), (2, 7): (9, 'F', 71),
                                         (3, 1): (11, 'Na', 186), (3, 7): (17, 'Cl', 99)})),
    ('ong_nghiem_truoc_sau', dict(mau_truoc='khong_mau', mau_sau='vang_nau', nhan_them='Cl2',
                                  nhan_dd='dd NaBr')),
]
SAI = [
    ('o_nguyen_to',      dict(Z=12, ki_hieu='Na', ten='x', nguyen_tu_khoi=23)),        # Z lệch kí hiệu
    ('bang_tuan_hoan',   dict(kieu='rut_gon', danh_dau={53: 'X'})),                     # Z ngoài bảng 4 chu kì
    ('luoi_o_vi_tri',    dict(so_hang=2, so_cot=3, o={(3, 1): 'X'})),                   # ô ngoài lưới
    ('do_thi_tuan_hoan', dict(diem=[(12, 'Mg', 1), (11, 'Na', 2)], nhan_truc_dung='E')), # Z không tăng
    ('ban_kinh_nguyen_tu', dict(du_lieu={(2, 1): (11, 'Na', 186)})),                    # sai ô chu kì
    ('ong_nghiem_truoc_sau', dict(mau_truoc='vang', mau_sau='vang')),                   # không đổi màu
    ('ong_nghiem_truoc_sau', dict(mau_truoc='tim_than', mau_sau='vang')),               # tên màu lạ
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
