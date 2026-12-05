# kiemtra_40r.py — hồi quy các vá 40r-1 (OB Hóa THPT, 05/12/2026). Chạy: python3 kiemtra_40r.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa11_chung as C, hinh_hoa11_thi_nghiem as T, hinh_hoa10_ch03 as h3
ok = 0; ca = []
def kt(ten, dk):
    global ok
    ca.append(ten)
    if dk: ok += 1; print('  ✓', ten)
    else: print('  ✗', ten)
# nhãn
kt("_nhan '+H2O'", C._nhan('+H2O') == r'+$\mathrm{H_{2}O}$')
kt("_nhan '-H2O'", C._nhan('-H2O') == r'–$\mathrm{H_{2}O}$')
kt("_nhan '(C6H10O5)n'", C._nhan('(C6H10O5)n') == r'$\mathrm{(C_{6}H_{10}O_{5})}_{n}$')
kt("_nhan 'SO4²⁻'", C._nhan('SO4²⁻') == r'$\mathrm{SO_{4}^{2-}}$')
kt("_nhan 'α-pinene'", C._nhan('α-pinene') == r'$\alpha$-pinene')
kt("_nhan 'R32' là chữ", C._nhan('R32') == 'R32')
kt("_nhan 'Na2CO3' giữ", C._nhan('Na2CO3') == r'$\mathrm{Na_{2}CO_{3}}$')
# render
def r(ten, f):
    try:
        b = f(); kt(ten, isinstance(b, bytes) and len(b) > 1000)
    except Exception as e:
        print('   ', e); kt(ten, False)
r('pho_MS vạch sát nhau', lambda: C.pho_MS({39: 25, 55: 8, 65: 30, 66: 40, 94: 100}, tra_bytes=True, out='kt40r_ms'))
r('day_du 2-methylbutane', lambda: C.cong_thuc_khung('CC(C)CC', kieu='day_du', tra_bytes=True, out='kt40r_dd'))
r('hoi_luu cach_thuy', lambda: T.bo_tach_chat('hoi_luu', dun='cach_thuy', tra_bytes=True, out='kt40r_hl'))
r('ong_nghiem kết tủa trắng + vẩn đục', lambda: T.ong_nghiem([{'lop': [{'mau': 'trang_duc', 'cao': 0.3}], 'ket_tua': 'trang'}], tra_bytes=True, out='kt40r_on'))
r('ong_nghiem kết tủa cùng màu dd', lambda: T.ong_nghiem([{'lop': [{'mau': 'xanh_lam', 'cao': 0.3}], 'ket_tua': 'xanh_lam'}], tra_bytes=True, out='kt40r_on2'))
r('thu_dan_dien NaCl rắn', lambda: h3.dung_cu_thu_dan_dien(den_sang=False, coc='NaCl rắn', nhan_coc=False, tra_bytes=True, out='kt40r_dd2'))
# phanh
try:
    T.bo_tach_chat('hoi_luu', dun='bep_dien', tra_bytes=True); kt('PHANH dun lạ', False)
except Exception: kt('PHANH dun lạ', True)
try:
    h3.dung_cu_thu_dan_dien(den_sang=False, coc='x', trang_thai='khi', tra_bytes=True); kt('PHANH trang_thai lạ', False)
except Exception: kt('PHANH trang_thai lạ', True)
print(f"{'PASS' if ok == len(ca) else 'FAIL'} {ok}/{len(ca)} ca 40r.")
