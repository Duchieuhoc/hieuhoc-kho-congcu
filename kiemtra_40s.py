# kiemtra_40s.py — tự kiểm đợt vá kho 40s (Hóa 11 QC đợt 2). Chạy: python3 kiemtra_40s.py (cần xelatex + pdflatex)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa10_ch03 as h3, hinh_hoa10_ch07 as h7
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

HNO3 = {'nt': [('H', 0, 0), ('O', 1, 0), ('N', 2, 0), ('O', 2, 1), ('O', 2, -1)], 'lk': [(0, 1, 1), (1, 2, 1), (2, 3, 2), (2, 4, 'cho')]}
ca('Lewis HNO3 gạch đơn (mui_ten_cho=False)', lambda: h3.cong_thuc_electron(HNO3, kieu='lewis', mui_ten_cho=False, tra_bytes=True))
ca('cấu tạo HNO3 mũi tên (mặc định)', lambda: h3.cong_thuc_electron(HNO3, kieu='cau_tao', tra_bytes=True))
ca('dong_phan_hinh_hoc cis- nghiêng', lambda: C.dong_phan_hinh_hoc('CH3', 'H', 'CH3', 'H', ten='cis-but-2-ene', tra_bytes=True))
ca('dong_phan_hinh_hoc trans- nghiêng', lambda: C.dong_phan_hinh_hoc('CH3', 'H', 'H', 'CH3', ten='trans-but-2-ene', tra_bytes=True))
ca('ethylene day_du 120°', lambda: C.cong_thuc_khung('C=C', kieu='day_du', ten='ethylene', tra_bytes=True))
ca('propene day_du', lambda: C.cong_thuc_khung('C=CC', kieu='day_du', tra_bytes=True))
ca('trục OXH N theo giá trị', lambda: K.truc_so_oxi_hoa('N', [-3, 0, 1, 2, 3, 4, 5], nhan={0: 'N2'}, tra_bytes=True))
ca('trục OXH S vung theo giá trị', lambda: K.truc_so_oxi_hoa('S', [-2, 0, 4, 6], vung=True, tra_bytes=True))
ca('trục OXH chia=deu (kiểu cũ)', lambda: K.truc_so_oxi_hoa('S', [-2, 0, 4, 6], chia='deu', tra_bytes=True))
ca('PHANH trục OXH chia lạ', lambda: K.truc_so_oxi_hoa('S', [-2, 0], chia='x', tra_bytes=True), chan=True)
ca('GHS ăn mòn mới', lambda: K.bieu_tuong_ghs(['an_mon', 'doc'], tra_bytes=True))
ca('NH4+ ngoặc ion', lambda: K.hinh_hoc_phan_tu('tu_dien', 'N', ['H'] * 4, dien_tich=1, tra_bytes=True))
ca('PHANH dien_tich 5', lambda: K.hinh_hoc_phan_tu('tu_dien', 'N', ['H'] * 4, dien_tich=5, tra_bytes=True), chan=True)
ca('so_do_ung_dung không ngắt gạch', lambda: C.so_do_ung_dung('Ứng dụng', ['Sản xuất sulfuric acid', 'superphosphate'], tra_bytes=True))
ca('binh_thu đứng một mình + mũi tên khí', lambda: h7.so_do_dieu_che_khi([('binh_thu', {'kieu': 'up', 'nhan': 'Y'})], tra_bytes=True))
ca('chưng cất đá bọt + nhãn mới', lambda: T.bo_tach_chat('chung_cat', nhan={'da_bot': 'đá bọt', 'binh_cau': 'bình cầu có nhánh', 'nguon_nhiet': 'đèn cồn'}, tra_bytes=True))
ca('phân đoạn nhãn đá bọt', lambda: T.bo_tach_chat('chung_cat_phan_doan', nhan={'da_bot': 'đá bọt'}, tra_bytes=True))
ca('lôi cuốn hơi nước', lambda: T.bo_tach_chat('loi_cuon_hoi_nuoc', tra_bytes=True))
ca('PHANH khoá da_bot ở hoi_luu', lambda: T.bo_tach_chat('hoi_luu', nhan={'da_bot': 'x'}, tra_bytes=True), chan=True)
print(('PASS' if ok == tong else 'FAIL') + f' {ok}/{tong} ca 40s.')
