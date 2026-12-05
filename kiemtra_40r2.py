# kiemtra_40r2.py — hồi quy hàm MỚI 40r-2 (OB Hóa THPT, 05/12/2026). Chạy: python3 kiemtra_40r2.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa11_chung as C, hinh_hoa11_thi_nghiem as T, hinh_hoa11_ch02 as K, hinh_hoa10_ch07 as h7
ok = 0; ca = []
def kt(ten, dk):
    global ok
    ca.append(ten)
    if dk: ok += 1; print('  ✓', ten)
    else: print('  ✗', ten)
def r(ten, f):
    try:
        b = f(); kt(ten, isinstance(b, bytes) and len(b) > 1000)
    except Exception as e:
        print('   ', e); kt(ten, False)
def p(ten, f):
    try:
        f(); kt('PHANH ' + ten, False)
    except Exception:
        kt('PHANH ' + ten, True)
# — render —
r('truc_so_oxi_hoa N', lambda: K.truc_so_oxi_hoa('N', [-3, 0, 2, 4, 5], nhan={-3: 'NH3', 5: 'HNO3'}, vung=True, tra_bytes=True, out='kt40r2_a'))
for kieu, tam, pt, ce in [('thang', 'C', ['O', 'O'], 0), ('tam_giac_phang', 'S', ['O', 'O', 'O'], 0),
                          ('goc', 'O', ['H', 'H'], 2), ('chop_tam_giac', 'N', ['H', 'H', 'H'], 1), ('tu_dien', 'C', ['H'] * 4, 0)]:
    r(f'hinh_hoc_phan_tu {kieu}', lambda: K.hinh_hoc_phan_tu(kieu, tam, pt, cap_e=ce,
      goc_lk=('104,5°' if kieu == 'goc' else '107°' if kieu == 'chop_tam_giac' else None), tra_bytes=True, out='kt40r2_hh'))
r('bieu_tuong_ghs 4 loại', lambda: K.bieu_tuong_ghs(['an_mon', 'doc', 'oxi_hoa', 'de_chay'], tra_bytes=True, out='kt40r2_g'))
r('pha_loang_acid đúng', lambda: K.pha_loang_acid(True, tra_bytes=True, out='kt40r2_p1'))
r('pha_loang_acid sai', lambda: K.pha_loang_acid(False, tra_bytes=True, out='kt40r2_p2'))
for kieu in ('chung_cat_phan_doan', 'loi_cuon_hoi_nuoc', 'ket_tinh'):
    r(f'bo_tach_chat {kieu}', lambda: T.bo_tach_chat(kieu, tra_bytes=True, out='kt40r2_t'))
r('bo_tach_chat sac_ki_cot 3 dải', lambda: T.bo_tach_chat('sac_ki_cot', mau={'dai': ['vang', 'do', 'xanh_lam']}, tra_bytes=True, out='kt40r2_s'))
r('dieu_che C2H4 binh_cau → ong_thu', lambda: h7.so_do_dieu_che_khi(
    [('binh_cau', {'binh': 'C2H5OH + H2SO4 đặc', 'dun': True, 'da_bot': True}),
     ('binh_rua_khi', {'dd': 'NaOH'}), ('ong_thu', {'dd': 'Br2', 'mau': 'vang_nau'})], tra_bytes=True, out='kt40r2_d'))
r('dong_phan_hinh_hoc cis but-2-ene', lambda: C.dong_phan_hinh_hoc('CH3', 'H', 'CH3', 'H', ten='cis-but-2-ene', ghi_goc=True, tra_bytes=True, out='kt40r2_c'))
r('dong_phan_hinh_hoc a/b/c/d', lambda: C.dong_phan_hinh_hoc('a', 'b', 'c', 'd', tra_bytes=True, out='kt40r2_c2'))
for c in C.VONG_NGUNG_TU:
    r(f'vong_ngung_tu {c}', lambda: C.vong_ngung_tu(c, tra_bytes=True, out='kt40r2_v'))
r('vong_ngung_tu catechin + ctpt', lambda: C.vong_ngung_tu('catechin', ctpt='C15H14O6', tra_bytes=True, out='kt40r2_v2'))
# — PHANH —
p('truc_so_oxi_hoa mốc trùng', lambda: K.truc_so_oxi_hoa('N', [0, 0, 5], tra_bytes=True))
p('truc_so_oxi_hoa ngoài −4…+8', lambda: K.truc_so_oxi_hoa('N', [-5, 0], tra_bytes=True))
p('hinh_hoc_phan_tu sai số phối tử', lambda: K.hinh_hoc_phan_tu('tu_dien', 'C', ['H'] * 3, tra_bytes=True))
p('hinh_hoc_phan_tu cap_e sai kiểu', lambda: K.hinh_hoc_phan_tu('thang', 'C', ['O', 'O'], cap_e=1, tra_bytes=True))
p('bieu_tuong_ghs loại lạ', lambda: K.bieu_tuong_ghs(['phong_xa'], tra_bytes=True))
p('bieu_tuong_ghs trùng', lambda: K.bieu_tuong_ghs(['doc', 'doc'], tra_bytes=True))
p('sac_ki_cot màu lạ', lambda: T.bo_tach_chat('sac_ki_cot', mau={'dai': ['mau_la']}, tra_bytes=True))
p('dai ngoài sac_ki_cot', lambda: T.bo_tach_chat('ket_tinh', mau={'dai': ['vang']}, tra_bytes=True))
p('ong_thu không ở cuối', lambda: h7.so_do_dieu_che_khi([('binh_cau', {'binh': 'x'}), ('ong_thu', {'dd': 'Br2', 'mau': 'vang_nau'}), ('binh_rua_khi', {'dd': 'y'})], tra_bytes=True))
p('hai khối đầu', lambda: h7.so_do_dieu_che_khi([('binh_cau', {'binh': 'x'}), ('binh_cau_phieu', {'phieu': 'a', 'binh': 'b'})], tra_bytes=True))
p('ong_thu màu lạ', lambda: h7.so_do_dieu_che_khi([('binh_cau', {'binh': 'x'}), ('ong_thu', {'dd': 'Br2', 'mau': 'cam'})], tra_bytes=True))
p('dong_phan_hinh_hoc 2 nhóm giống (P14)', lambda: C.dong_phan_hinh_hoc('CH3', 'CH3', 'H', 'C2H5', tra_bytes=True))
p('vong_ngung_tu chất lạ', lambda: C.vong_ngung_tu('anthracene', tra_bytes=True))
p('vong_ngung_tu CTPT lệch', lambda: C.vong_ngung_tu('camphor', ctpt='C10H18O', tra_bytes=True))
print(f"{'PASS' if ok == len(ca) else 'FAIL'} {ok}/{len(ca)} ca 40r-2.")
