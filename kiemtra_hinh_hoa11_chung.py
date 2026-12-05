#!/usr/bin/env python3
# Self-test hinh_hoa11_chung.py (mốc 40o): render toàn hàm + kiểm CUA_RENDER + PHANH nghĩa.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa11_chung as M

CA = [   # (hàm, tham số mẫu) — bám NGUON/PHIEU HOA11 CH03–CH06
    ('cong_thuc_khung', dict(smiles='CC(C)CC=O', kieu='khung', ctpt='C5H10O', danh_so=[4, 3, 1, 0])),
    ('cong_thuc_khung', dict(smiles='CC(C)CC=O', kieu='thu_gon')),
    ('cong_thuc_khung', dict(smiles='CCO', kieu='day_du', ctpt='C2H6O')),
    ('cong_thuc_khung', dict(smiles='C/C=C\\C', ten='cis-but-2-ene')),
    ('cong_thuc_khung', dict(smiles='OC(=O)CC(O)(CC(=O)O)C(=O)O', ctpt='C6H8O7')),
    ('vong_benzene', dict(nhom_the={1: 'O', 2: 'C'}, danh_so=True, ctpt='C7H8O')),
    ('so_do_chuyen_hoa', dict(nut=['C2H4', 'C2H5OH', 'CH3CHO', 'CH3COOH', 'CH3COOC2H5'],
                              canh=[(0, 1, 'H2O, H+'), (1, 2, 'CuO, t°'), (2, 3, 'Br2, H2O'),
                                    {'tu': 3, 'den': 4, 'tren': 'C2H5OH', 'duoi': 'H2SO4 đặc, t°', 'hai_chieu': True}])),
    ('so_do_chuyen_hoa', dict(nut=['C2H5OH', 'C2H4', 'C2H5Br'], kieu='vong',
                              canh=[(0, 1, 'H2SO4 đặc, t°'), (1, 2, 'HBr'), (2, 0, 'NaOH, t°')])),
    ('so_do_ung_dung', dict(tam='Carboxylic acid', nhanh=['Chất tẩy rửa', 'Thực phẩm', 'Dung môi',
                                                          'Vật liệu polymer', 'Dược phẩm', 'Hương liệu, mĩ phẩm'])),
    ('pho_IR', dict(dinh=[{'so_song': 2785, 'nhom': 'CH_aldehyde', 'do_sau': 35}, {'so_song': 1700, 'nhom': 'CO_aldehyde'}])),
    ('pho_MS', dict(peak={15: 30, 29: 45, 43: 100, 58: 28}, ctpt='C3H6O')),
    ('do_thi_duong', dict(day=[{'nhan': 'A', 'diem': [(1, 101), (2, 118), (3, 141)], 'don_dieu': 'tang'},
                               {'nhan': 'B', 'diem': [(1, 65), (2, 78), (3, 97)]}],
                          truc_x={'nhan': 'Số nguyên tử carbon', 'min': 0, 'max': 4, 'buoc': 1},
                          truc_y={'nhan': 'Nhiệt độ sôi (°C)', 'min': 0, 'max': 160, 'buoc': 40}, thu_tu=['A', 'B'])),
    ('do_thi_cot', dict(cot=[('A', 20), ('B', 78), ('C', 118)], truc_y={'nhan': 'Nhiệt độ sôi (°C)', 'min': 0, 'max': 150, 'buoc': 50})),
    ('bo_chuan_do', dict(buret='dung dịch NaOH 0,1 M', binh='giấm ăn', chi_thi='phenolphthalein', binh_la='acid')),
]
SAI = [
    ('cong_thuc_khung', dict(smiles='CC(C)(C)(C)C')),                        # C hoá trị 5
    ('cong_thuc_khung', dict(smiles='CCO', ctpt='C2H4O')),                    # lệch CTPT
    ('cong_thuc_khung', dict(smiles='c1ccc2ccccc2c1')),                       # vòng ngưng tụ
    ('cong_thuc_khung', dict(smiles='C1CCCCC1', kieu='day_du')),              # đầy đủ có vòng
    ('vong_benzene', dict(nhom_the={7: 'O'})),                                # vị trí sai
    ('vong_benzene', dict(nhom_the={1: '[N+](=O)[O-]'})),                     # P19
    ('so_do_chuyen_hoa', dict(nut=['A', 'B'], canh=[(0, 2)])),                # cạnh ngoài nút
    ('so_do_ung_dung', dict(tam='X', nhanh=['một'])),                         # < 2 nhánh
    ('pho_IR', dict(dinh=[{'so_song': 1650, 'nhom': 'CO_ketone'}])),          # ngoài Bảng 10.2 (P7)
    ('pho_MS', dict(peak={43: 100, 58: 28, 59: 3}, M=58)),                    # vạch M+1 (P8)
    ('pho_MS', dict(peak={50: 100, 52: 33}, ctpt='CH3Cl')),                   # đồng vị Cl (P8)
    ('do_thi_duong', dict(day=[{'nhan': 'A', 'diem': [(1, 5), (2, 4)], 'don_dieu': 'tang'}],
                          truc_x={'min': 0, 'max': 3}, truc_y={'min': 0, 'max': 10})),           # sai đơn điệu
    ('do_thi_duong', dict(day=[{'nhan': 'A', 'diem': [(1, 5), (2, 9)]}, {'nhan': 'B', 'diem': [(1, 6), (2, 7)]}],
                          truc_x={'min': 0, 'max': 3}, truc_y={'min': 0, 'max': 10}, thu_tu=['A', 'B'])),  # cắt nhau
    ('do_thi_cot', dict(cot=[('A', 20), ('B', 200)], truc_y={'min': 0, 'max': 150})),      # ngoài khung
    ('bo_chuan_do', dict(buret='NaOH', binh='HCl', chi_thi='phenolphthalein')),            # thiếu binh_la
]
ok = 0
for k, (name, kw) in enumerate(CA):
    fn = getattr(M, name)
    p = fn(out=f'_t11_{k}', **kw)
    assert p and os.path.getsize(p) > 0, f"{name} render rỗng"
    print(f"  ✓ {name:18s} → {p}")
    ok += 1
assert {n for n, _ in CA} == M.CUA_RENDER, "CUA_RENDER lệch danh sách hàm"
chan = 0
for name, kw in SAI:
    try:
        getattr(M, name)(out='_t11_sai', **kw)
        print(f"  ✗ PHANH LỌT: {name}({kw})")
    except ValueError as e:
        chan += 1
        print(f"  ✓ chặn: {str(e)[:90]}")
assert chan == len(SAI), "có lời gọi sai lọt PHANH"
print(f"PASS {ok}/{len(CA)} ca render sạch ({len(M.CUA_RENDER)} hàm) · PHANH chặn {chan}/{len(SAI)} ca sai.")
