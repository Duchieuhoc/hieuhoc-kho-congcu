# kiemtra_40u.py — tự kiểm đợt kho 40u (hình Hóa 12 KNTT, 7 module mới + 3 mở rộng additive).
# Chạy: python3 kiemtra_40u.py (cần xelatex). Lời gọi cũ giữ byte: chạy lại các kiemtra_* cũ.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hinh_hoa11_chung as C, hinh_hoa11_thi_nghiem as T
import hinh_hoa12_ch01 as K1, hinh_hoa12_ch02 as K2, hinh_hoa12_ch03 as K3, hinh_hoa12_ch04 as K4
import hinh_hoa12_ch05 as K5, hinh_hoa12_ch06 as K6, hinh_hoa12_ch08 as K8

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

def bang(ten, thuc, mong):
    global ok, tong
    tong += 1
    if thuc == mong:
        ok += 1; print('  ✓', ten)
    else:
        print('  ✗', ten, repr(thuc), '≠', repr(mong))

B = dict(tra_bytes=True)
print('— hạ tầng (hinh_hoa11_chung, additive)')
bang('nhãn trạng thái NaHCO3(s) → chỉ số + (s)', C._nhan('NaHCO3(s)'), r'$\mathrm{NaHCO_{3}}$(s)')
bang('nhãn chữ thường giữ nguyên', C._nhan('Tháp carbonate hoá'), 'Tháp carbonate hoá')
ca('cong_thuc_khung vòng 7 (caprolactam)', lambda: C.cong_thuc_khung('O=C1CCCCCN1', ctpt='C6H11NO', **B))
ca('vòng 8 vẫn chặn', lambda: C.cong_thuc_khung('C1CCCCCCC1', **B), chan=True)
ca("'*' ngoài mat_xich_polymer vẫn chặn", lambda: C.cong_thuc_khung('*CC*', **B), chan=True)
ca('S(VI) sulfonate', lambda: C.cong_thuc_khung('CCCCc1ccc(cc1)S(=O)(=O)[O-]', **B))
ca('S hoá trị 3 không có =O vẫn chặn', lambda: C.cong_thuc_khung('CS(C)C', **B), chan=True)
ca('so_do_chuyen_hoa hoi_luu (Solvay)', lambda: C.so_do_chuyen_hoa(
    ['Nước muối', 'Tháp carbonate hoá', 'NaHCO3(s)', 'Na2CO3(s)'], [(0, 1), (1, 2), (2, 3, None, 't°')],
    khung=True, hoi_luu=[{'tu': (2, 3), 'den': 1, 'phia': 'tren', 'nhan': 'CO2'}], **B))
ca('ong_nghiem vat đinh sắt gỉ + chat_hut_am', lambda: T.ong_nghiem(
    [{'lop': [{'mau': 'khong_mau', 'cao': 0.4}], 'vat': {'loai': 'dinh_sat', 'gi': True}, 'nhan': '(1)'},
     {'chat_hut_am': 'CaCl₂ khan', 'vat': {'loai': 'dinh_sat'}, 'nut': True, 'nhan': '(2)'}], **B))
ca('ong_nghiem màu xanh_nhat/xanh_reu/hong_do', lambda: T.ong_nghiem(
    [{'lop': [{'mau': m, 'cao': 0.4}], 'nhan': f'({k})'} for k, m in enumerate(('xanh_nhat', 'xanh_reu', 'hong_do'), 1)], **B))
ca('chat_hut_am + lop cùng ống chặn', lambda: T.ong_nghiem(
    [{'chat_hut_am': 'CaCl₂', 'lop': [{'mau': 'khong_mau', 'cao': 0.4}]}], **B), chan=True)

print('— CH01 xà phòng')
ca('dau_duoi tat_ca', lambda: K1.dau_duoi('tat_ca', **B))
ca('dau_duoi sulfate', lambda: K1.dau_duoi('sulfate', **B))
ca('dau_duoi kiểu lạ', lambda: K1.dau_duoi('phosphate', **B), chan=True)
ca('cong_thuc_dau_duoi xa_phong', lambda: K1.cong_thuc_dau_duoi('xa_phong', **B))
ca('cong_thuc_dau_duoi chat_giat_rua', lambda: K1.cong_thuc_dau_duoi('chat_giat_rua', **B))
ca('co_che_giat_rua 4 khung', lambda: K1.co_che_giat_rua(**B))
ca("co_che_giat_rua ('b',)", lambda: K1.co_che_giat_rua(('b',), **B))
ca('co_che_giat_rua sai thứ tự', lambda: K1.co_che_giat_rua(('c', 'a'), **B), chan=True)

print('— CH02 carbohydrate')
for c in ('glucose', 'fructose'):
    ca(f'can_bang_duong {c}', lambda c=c: K2.can_bang_duong(c, **B))
ca('methyl α-glucoside', lambda: K2.vong_duong('glucose', 'alpha', danh_so=False, the_C1='OCH3', **B))
ca('the_C1 cho fructose chặn', lambda: K2.vong_duong('fructose', 'alpha', the_C1='OCH3', **B), chan=True)
ca('dang lạ chặn', lambda: K2.vong_duong('glucose', 'gamma', **B), chan=True)
ca('saccharose', lambda: K2.disaccharide('saccharose', **B))
ca('maltose vòng', lambda: K2.disaccharide('maltose', 'vong', **B))
ca('maltose mở vòng', lambda: K2.disaccharide('maltose', 'mo_vong', **B))
for c in ('amylose', 'amylopectin', 'cellulose'):
    ca(f'doan_polysaccharide {c}', lambda c=c: K2.doan_polysaccharide(c, **B))
ca('amylopectin so_vong 4 chặn', lambda: K2.doan_polysaccharide('amylopectin', 4, **B), chan=True)
ca('xoan_amylose_iodine', lambda: K2.xoan_amylose_iodine(**B))

print('— CH03 amine – protein')
for c in ('ammonia', 'methylamine', 'dimethylamine', 'ethylamine', 'aniline'):
    ca(f'mo_hinh_cau_que {c}', lambda c=c: K3.mo_hinh_cau_que(c, **B))
ca('mo_hinh_cau_que chất ngoài bộ chặn', lambda: K3.mo_hinh_cau_que('pyridine', **B), chan=True)
ca('chuoi_peptide Val-Gly-Ala', lambda: K3.chuoi_peptide(['Val', 'Gly', 'Ala'], **B))
ca('chuoi_peptide 5 mắt xích chặn (P7)', lambda: K3.chuoi_peptide(['Gly'] * 5, **B), chan=True)
ca('chuoi_peptide Ser ngoài Bảng 9.1 chặn', lambda: K3.chuoi_peptide(['Gly', 'Ser'], **B), chan=True)
ca('chuoi_hat_peptide insulin', lambda: K3.chuoi_hat_peptide('insulin', **B))
ca('chuoi_hat tuỳ ý + S–S', lambda: K3.chuoi_hat_peptide({'A': ['Gly', 'Cys', 'Ala'], 'B': ['Cys', 'Val']},
                                                          cau_SS=[(('A', 2), ('B', 1))], **B))
ca('cầu S–S không nối Cys chặn', lambda: K3.chuoi_hat_peptide({'A': ['Gly', 'Cys'], 'B': ['Val', 'Cys']},
                                                              cau_SS=[(('A', 1), ('B', 2))], **B), chan=True)

print('— CH04 polymer')
ca('PPF', lambda: K4.mat_xich_polymer('Oc1c(C[*])cccc1[*]', xoay=-90, ctpt='C7H6O', **B))
ca('capron', lambda: K4.mat_xich_polymer('*NCCCCCC(=O)*', ctpt='C6H11NO', **B))
ca('nylon-6,6', lambda: K4.mat_xich_polymer('*NCCCCCCNC(=O)CCCCC(=O)*', ctpt='C12H22N2O2', **B))
ca('cis-polyisoprene', lambda: K4.mat_xich_polymer('*C/C(C)=C\\C*', ctpt='C5H8', **B))
ca('Kevlar đầu lượn sóng', lambda: K4.mat_xich_polymer('*Nc1ccc(cc1)NC(=O)c1ccc(cc1)C(=O)*', dau='song', xoay=30, **B))
ca('PVC thu gọn', lambda: K4.mat_xich_polymer('*CC(Cl)*', kieu='thu_gon', **B))
ca('một dấu * chặn', lambda: K4.mat_xich_polymer('*CC', **B), chan=True)
ca('CTPT mắt xích lệch chặn', lambda: K4.mat_xich_polymer('*CC*', ctpt='C2H6', **B), chan=True)
ca('ki_hieu_tai_che 5 PP', lambda: K4.ki_hieu_tai_che(5, **B))
ca('ki_hieu_tai_che tat_ca', lambda: K4.ki_hieu_tai_che('tat_ca', ten_day_du=True, **B))
ca('ki_hieu số 5 chữ PS chặn', lambda: K4.ki_hieu_tai_che(5, chu='PS', **B), chan=True)
ca('luu_hoa_cao_su', lambda: K4.luu_hoa_cao_su(**B))
ca('luu_hoa so_cau thiếu chặn', lambda: K4.luu_hoa_cao_su(4, 2, **B), chan=True)

print('— CH05 điện hoá')
ca('dien_cuc 2 cốc', lambda: K5.dien_cuc([('Zn', 'ZnSO₄ 1 M'), ('Cu', 'CuSO₄ 1 M')], **B))
ca('dien_cuc_hydrogen', lambda: K5.dien_cuc_hydrogen(**B))
ca('pin_galvani Zn–Cu (số chỉ tự tính)', lambda: K5.pin_galvani(**B))
ca('pin_galvani H₂–Cu', lambda: K5.pin_galvani(trai='H2', phai=('Cu', 'CuSO₄ 1 M'), **B))
ca('pin_galvani màng ngăn + đèn', lambda: K5.pin_galvani(noi='mang_ngan', thiet_bi='den', **B))
ca('pin_galvani số chỉ sai chặn', lambda: K5.pin_galvani(so_chi=0.5, **B), chan=True)
ca('day_dien_hoa', lambda: K5.day_dien_hoa(**B))
ca('quy_tac_alpha', lambda: K5.quy_tac_alpha(**B))
ca('quy_tac_alpha ngược chặn', lambda: K5.quy_tac_alpha(('Ag⁺', 'Ag'), ('Cu²⁺', 'Cu'), **B), chan=True)
ca('pin_chanh', lambda: K5.pin_chanh(2, **B))
for k, kw in (('nong_chay', {}), ('chu_U', {'chat': 'CuSO₄', 'khi_anode': 'O₂', 'lop_cathode': 'do'}),
              ('coc_nap', {'chat': 'NaCl', 'khi_anode': True, 'khi_cathode': True}),
              ('ma_dien', {'chat': 'CuSO₄', 'anode': 'Cu'}), ('mang_ngan', {})):
    ca(f'binh_dien_phan {k}', lambda k=k, kw=kw: K5.binh_dien_phan(k, **kw, **B))
ca('binh_dien_phan kiểu lạ chặn', lambda: K5.binh_dien_phan('xyz', **B), chan=True)
ca('thung_dien_phan_Al2O3', lambda: K5.thung_dien_phan_Al2O3(**B))

print('— CH06 kim loại')
ca('lien_ket_kim_loai', lambda: K6.lien_ket_kim_loai(**B))
ca('lien_ket_kim_loai biến dạng', lambda: K6.lien_ket_kim_loai(bien_dang=True, **B))
ca('lien_ket_kim_loai điện trường', lambda: K6.lien_ket_kim_loai(dien_truong=True, **B))
ca('an_mon_dien_hoa', lambda: K6.an_mon_dien_hoa(**B))
ca('an_mon anode Cu – cathode Fe chặn', lambda: K6.an_mon_dien_hoa(anode='Cu', cathode='Fe', **B), chan=True)
for k in ('lptk', 'lptm', 'luc_phuong'):
    ca(f'o_mang_tinh_the {k}', lambda k=k: K6.o_mang_tinh_the(k, **B))

print('— CH08 phức chất')
ca('phuc_chat tat_ca (Bảng 28.1)', lambda: K8.phuc_chat('tat_ca', **B))
ca('cisplatin 2D', lambda: K8.phuc_chat('vuong_phang', '2d', 'Pt', ['Cl', 'Cl', 'NH₃', 'NH₃'], ten='cisplatin', **B))
ca('[PtCl₄]²⁻ ngoặc', lambda: K8.phuc_chat('vuong_phang', '2d', 'Pt', ['Cl'] * 4, ngoac=True, dien_tich='2−', **B))
ca('[Cu(H₂O)₆]²⁺ 3D', lambda: K8.phuc_chat('bat_dien', tam='Cu', phoi_tu=['H₂O'] * 6, ngoac=True, dien_tich='2+', **B))
ca('bát diện 5 phối tử chặn', lambda: K8.phuc_chat('bat_dien', phoi_tu=['L'] * 5, **B), chan=True)
ca('tứ diện 2D chặn', lambda: K8.phuc_chat('tu_dien', '2d', **B), chan=True)
ca('điện tích không ngoặc chặn', lambda: K8.phuc_chat('tu_dien', dien_tich='2−', **B), chan=True)

print(f'\nKẾT QUẢ: {ok}/{tong}')
sys.exit(0 if ok == tong else 1)
