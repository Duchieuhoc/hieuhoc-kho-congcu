# kiemtra_40t.py — tự kiểm đợt vá kho 40t (nợ hình Hóa 11 đợt 2 + đợt 3). Chạy: python3 kiemtra_40t.py (cần xelatex + pdflatex)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa10_ch07 as h7
import hinh_hoa11_chung as C, hinh_hoa11_ch02 as K, hinh_hoa11_thi_nghiem as T

ok = tong = 0
def ca(ten, f, chan=False):
    global ok, tong
    tong += 1
    try:
        r = f()
        if chan:
            print('  ✗', ten, '(KHÔNG chặn)')
        else:
            assert isinstance(r, (bytes, str)) and len(r) > 0
            ok += 1; print('  ✓', ten)
    except Exception as e:
        if chan and 'PHANH' in str(e):
            ok += 1; print('  ✓ chặn:', str(e)[:90])
        else:
            print('  ✗', ten, e)

def bang(ten, vao, mong):
    global ok, tong
    tong += 1
    r = C._nhan(vao)
    if r == mong:
        ok += 1; print('  ✓', ten)
    else:
        print('  ✗', ten, repr(r), '≠', repr(mong))

# 1. nhãn: dấu phẩy trên, điện tích ion ASCII, gạch "- H2O", tiền tố nghiêng
bang("R′ giữ dấu phẩy trên (không thành ’)", 'R′COOH', r"$\mathrm{R'COOH}$")
bang('Hg2+ → Hg²⁺', 'Hg2+', r'$\mathrm{Hg^{2+}}$')
bang("Hg2^2+ → Hg₂²⁺", 'Hg2^2+', r'$\mathrm{Hg_{2}^{2+}}$')
bang('SO42- → SO₄²⁻', 'SO42-', r'$\mathrm{SO_{4}^{2-}}$')
bang('[Cu(NH3)4]2+', '[Cu(NH3)4]2+', r'$\mathrm{[Cu(NH_{3})_{4}]^{2+}}$')
bang('NH4+ giữ chỉ số 4', 'NH4+', r'$\mathrm{NH_{4}^{+}}$')
bang('NO3- giữ chỉ số 3', 'NO3-', r'$\mathrm{NO_{3}^{-}}$')
bang('"- H2O" → –H₂O liền', 'CH3CH2OH - H2O', r'$\mathrm{CH_{3}CH_{2}OH}$ –$\mathrm{H_{2}O}$')
bang('o- nghiêng', 'o-xylene', r'\textit{o}-xylene')
bang('p- nghiêng + công thức', 'p-BrC6H4CH3', r'\textit{p}-$\mathrm{BrC_{6}H_{4}CH_{3}}$')
bang('H2O không đổi', 'H2O', r'$\mathrm{H_{2}O}$')
# 2. mũi tên hai chiều (⇌ hai nửa mũi tên song song)
ca('hai_chieu chuỗi ngang', lambda: C.so_do_chuyen_hoa(['N2O4', 'NO2'], [{'tu': 0, 'den': 1, 'hai_chieu': True, 'tren': 't°'}], tra_bytes=True))
ca('hai_chieu phân nhánh (bus dọc)', lambda: C.so_do_chuyen_hoa(['CH3COOH', 'CH3COO-', 'CH3COONa', 'CO2'],
   [{'tu': 0, 'den': 1, 'hai_chieu': True}, {'tu': 0, 'den': 2, 'tren': 'NaOH'}, {'tu': 0, 'den': 3, 'hai_chieu': True}], kieu='phan_nhanh', tra_bytes=True))
ca('hai_chieu vòng (chéo)', lambda: C.so_do_chuyen_hoa(['C2H5OH', 'C2H4', 'C2H5Br'],
   [{'tu': 0, 'den': 1, 'hai_chieu': True}, (1, 2, 'HBr'), (2, 0, 'NaOH')], kieu='vong', tra_bytes=True))
ca("nhãn ion trong sơ đồ (Hg2+, SO42-)", lambda: C.so_do_chuyen_hoa(['HgSO4', 'Hg2+ + SO42-'], tra_bytes=True))
# 3. ống nghiệm: mẩu kim loại
ca('ong_nghiem them_kim_loai Na', lambda: T.ong_nghiem([{'lop': [{'mau': 'khong_mau', 'cao': 0.4}], 'them_kim_loai': 'Na', 'nhan': '(1)'}], tra_bytes=True))
ca('PHANH hai kiểu thêm chất một ống', lambda: T.ong_nghiem([{'them_kim_loai': 'Na', 'them_ran': 'NaCl'}], tra_bytes=True), chan=True)
# 4. liên kết hydrogen H2SO4
ca('lk H sulfuric 3 phân tử', lambda: T.lien_ket_hydrogen(chat='sulfuric', so_phan_tu=3, tra_bytes=True))
ca('lk H sulfuric 4 phân tử', lambda: T.lien_ket_hydrogen(chat='sulfuric', so_phan_tu=4, tra_bytes=True))
ca('PHANH sulfuric kieu khác chuoi', lambda: T.lien_ket_hydrogen(chat='sulfuric', kieu='dimer', tra_bytes=True), chan=True)
# 5. sulfur
ca('phan_tu_S8', lambda: K.phan_tu_S8(tra_bytes=True))
ca('phan_tu_S8 có tên', lambda: K.phan_tu_S8(ten='Phân tử S8 (dạng vòng)', tra_bytes=True))
ca('tinh_the_sulfur cả hai', lambda: K.tinh_the_sulfur(tra_bytes=True))
ca('tinh_the_sulfur tà phương', lambda: K.tinh_the_sulfur('ta_phuong', tra_bytes=True))
ca('tinh_the_sulfur đơn tà', lambda: K.tinh_the_sulfur('don_ta', tra_bytes=True))
ca('PHANH tinh_the_sulfur dạng lạ', lambda: K.tinh_the_sulfur('vo_dinh_hinh', tra_bytes=True), chan=True)
# 6. ống làm khô rắn (SBT 7.16)
ca('ong_lam_kho CaCl2 khan — H2', lambda: h7.so_do_dieu_che_khi([('binh_cau_phieu', {'phieu': 'HCl', 'binh': 'Zn'}),
   ('ong_lam_kho', {'chat': 'CaCl2 khan', 'nhan': 'ống làm khô'}), ('binh_thu', {'kieu': 'up', 'nhan': 'H2'})], khi='H2', tra_bytes=True))
ca('ong_lam_kho CaO — NH3', lambda: h7.so_do_dieu_che_khi([('binh_cau', {'binh': 'NH4Cl + Ca(OH)2', 'dun': True}),
   ('ong_lam_kho', {'chat': 'CaO'}), ('binh_thu', {'kieu': 'up', 'nhan': 'NH3'})], khi='NH3', tra_bytes=True))
ca('PHANH CaO làm khô CO2', lambda: h7.so_do_dieu_che_khi([('binh_cau_phieu', {}), ('ong_lam_kho', {'chat': 'CaO'}),
   ('binh_thu', {'kieu': 'ngua'})], khi='CO2', tra_bytes=True), chan=True)
ca('PHANH CaCl2 làm khô NH3', lambda: h7.so_do_dieu_che_khi([('binh_cau', {}), ('ong_lam_kho', {'chat': 'CaCl2 khan'}),
   ('binh_thu', {'kieu': 'up'})], khi='NH3', tra_bytes=True), chan=True)
print(('PASS' if ok == tong else 'FAIL') + f' {ok}/{tong} ca 40t.')
