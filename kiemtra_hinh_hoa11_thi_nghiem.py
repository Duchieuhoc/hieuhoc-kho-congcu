#!/usr/bin/env python3
# Self-test hinh_hoa11_thi_nghiem.py (mốc 40q): render toàn hàm + kiểm CUA_RENDER + PHANH nghĩa.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa11_thi_nghiem as M

CA = [
    ('ong_nghiem', dict(ong=[{'lop': [{'mau': 'xanh_lam', 'cao': 0.3}], 'nho_giot': 'CH3CHO', 'nhan': '(1)'},
                             {'lop': [{'mau': 'xanh_lam', 'cao': 0.3}], 'ket_tua': 'do_gach', 'dun': True, 'nhan': '(2)'}],
                        mui_ten=True, nhan_mui_ten='đun nóng')),
    ('ong_nghiem', dict(ong=[{'lop': [{'mau': 'khong_mau', 'cao': 0.3, 'nhan': 'nước bromine'},
                                      {'mau': 'vang_nhat', 'cao': 0.2, 'nhan': 'hexane'}]}])),
    ('ong_nghiem', dict(ong=[{'lop': [{'mau': 'nau', 'cao': 0.4}], 'nut': True, 'ngam': {'loai': 'nuoc_da', 'nhan': 'nước đá'}, 'nhan': '(2)'},
                             {'lop': [{'mau': 'vang_nau', 'cao': 0.4}], 'nut': True, 'nhan': '(1)'},
                             {'lop': [{'mau': 'nau_do', 'cao': 0.4}], 'nut': True, 'ngam': {'loai': 'nuoc_nong', 'nhan': 'nước nóng'}, 'nhan': '(3)'}])),
    ('ong_nghiem', dict(ong=[{'lop': [{'mau': 'hong_dam', 'cao': 0.45}], 'them_ran': 'Tinh thể CH3COONa', 'nhan': '(2)'},
                             {'lop': [{'mau': 'hong_nhat', 'cao': 0.45}], 'nhan': '(1)'},
                             {'lop': [{'mau': 'khong_mau', 'cao': 0.45}], 'nho_giot': 'dd CH3COOH', 'nhan': '(3)'}])),   # 40q
    ('thang_ph', dict(moc_H=True)),                                                                                   # 40q
    ('thang_ph', dict(danh_dau=[(7, 'nước'), (8, 'nước biển'), (9, 'lòng trắng trứng')])),                           # 40q so le
    ('lien_ket_hydrogen', dict(chat='alcohol', so_phan_tu=3, goc='C2H5')),
    ('lien_ket_hydrogen', dict(chat='acid', kieu='dimer', goc='CH3')),
    ('thang_ph', dict(danh_dau=[(2, 'nước chanh'), (7, 'nước cất'), (12, 'nước vôi trong')])),
    ('bo_tach_chat', dict(kieu='chung_cat', nhan={'hon_hop': 'hỗn hợp'})),
    ('bo_tach_chat', dict(kieu='chiet', nhan={'lop_tren': 'lớp dầu', 'lop_duoi': 'lớp nước'})),
    ('bo_tach_chat', dict(kieu='ong_dan_nuoc_da', nhan={'ong_A': 'CH3OH, C2H5COOH, H2SO4 đặc'})),
]
SAI = [
    ('ong_nghiem', dict(ong=[{}] * 6)),                                                    # > 5 ống
    ('ong_nghiem', dict(ong=[{'lop': [{'mau': 'xanh_bien'}]}])),                           # màu lạ
    ('ong_nghiem', dict(ong=[{'lop': [{'cao': 0.5}, {'cao': 0.5}]}])),                     # tràn
    ('ong_nghiem', dict(ong=[{'lop': [{'cao': 0.3}], 'nho_giot': 'X', 'suc_khi': 'Y'}])),  # vừa nhỏ vừa sục
    ('ong_nghiem', dict(ong=[{'guong_bac': True}])),
    ('ong_nghiem', dict(ong=[{'lop': [{'cao': 0.3}], 'them_ran': 'X', 'nho_giot': 'Y'}])),  # 40q: rắn + nhỏ giọt
    ('thang_ph', dict(moc_H=True, danh_dau=[(2, 'a')])),                                   # 40q: moc_H + dấu                                       # gương bạc không dung dịch
    ('lien_ket_hydrogen', dict(chat='alcohol', kieu='dimer')),                             # dimer chỉ acid
    ('lien_ket_hydrogen', dict(chat='alkane')),                                            # chất lạ
    ('thang_ph', dict(danh_dau=[(15, 'x')])),                                              # pH > 14
    ('bo_tach_chat', dict(kieu='chiet', nhan={'lop_tren': 'nước', 'lop_duoi': 'nước'})),   # hai lớp trùng
    ('bo_tach_chat', dict(kieu='chung_cat', nhan={'pheu': 'x'})),                          # khoá lạ
]
ok = 0
for k, (name, kw) in enumerate(CA):
    p = getattr(M, name)(out=f'_t11tn_{k}', **kw)
    assert p and os.path.getsize(p) > 0, f"{name} render rỗng"
    print(f"  ✓ {name:18s} → {p}")
    ok += 1
assert {n for n, _ in CA} == M.CUA_RENDER, "CUA_RENDER lệch danh sách hàm"
chan = 0
for name, kw in SAI:
    try:
        getattr(M, name)(out='_t11tn_sai', **kw)
        print(f"  ✗ PHANH LỌT: {name}({kw})")
    except ValueError as e:
        chan += 1
        print(f"  ✓ chặn: {str(e)[:90]}")
assert chan == len(SAI), "có lời gọi sai lọt PHANH"
print(f"PASS {ok}/{len(CA)} ca render sạch ({len(M.CUA_RENDER)} hàm) · PHANH chặn {chan}/{len(SAI)} ca sai.")
