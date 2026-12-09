# 00_MUC_LUC_HAM — MỤC LỤC HÀM TỔNG (tra "đã-có-chưa" TRƯỚC khi viết)

> **Tự sinh** bởi `sinh_mucluc.py` — TÁI DÙNG `sinh_bantrich.py` (Python) + `API_REFERENCE.md` (output `sinh_apiref.js`, JS). KHÔNG sửa tay.
> Regen: `python3 sinh_mucluc.py > 00_MUC_LUC_HAM.md`. Sinh ngày 09/12/2026.
> **LUẬT VÀNG:** trước khi viết hàm mới → tra file này (Ctrl+F theo NGHĨA). Có hàm khớp → GỌI LẠI. Gần giống → MỞ RỘNG. Viết mới là bậc CUỐI.

*Ẩn: hàm hạ tầng (`_…`) + cửa render (`ve`) theo Đ5.9. Base compose per-bài không vào kho → không liệt kê.*

## Theo chương / khác  · 178 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `an_mon_dien_hoa(vat='Vật bằng gang', anode='Fe', cathode='C', ban_phan_ung=True, dung_dich='Lớp dung dịch điện li', out='hoa12_anMonDienHoa', tra_bytes=False)` | Sơ đồ ăn mòn điện hoá (SGK Hình 22.3): khối xám 'vat'; trên mặt khối ô cathode (trái, ⊕) và ô anode (phải, ⊖); lớp dung dịch điện li xanh nhạt phủ trê | `hinh_hoa12_ch06.py` | method | — |
| `ba_giao_tuyen(quan_he='dong_quy', nhan_mp=('(P)', '(Q)', '(R)'), nhan_gt=('a', 'b', 'c'), goc=(0.0, 0.0))` | ĐỊNH LÍ BA ĐƯỜNG GIAO TUYẾN (H4.23/H4.24): ba mặt phẳng (P),(Q),(R) đôi một cắt nhau theo BA giao tuyến PHÂN BIỆT c=(P)∩(Q), a=(R)∩(P), b=(R)∩(Q) | `hinh_hh11_ch04.py` | method | — |
| `ba_mp(quan_he='song_song', nhan=('(P)', '(Q)', '(R)'), cat_tuyen=False)` | BA MẶT PHẲNG | `hinh_hh11_ch04.py` | method | — |
| `ban_kinh_nguyen_tu(du_lieu, mui_ten=True, canh=1.25, out='hoa10_banKinh', tra_bytes=False)` | Lưới chu kì × nhóm A; mỗi ô một hình tròn bán kính TỈ LỆ giá trị pm, trong ghi _Z X, dưới ghi số pm | `hinh_hoa10_ch02.py` | method | — |
| `ban_song(alpha=35, L_rieng=2.2, L_nuoc=1.6, cao=3.0, nhan_r='\\vec{v}_r', nhan_n='\\vec{v}_n', nhan_v='\\vec{v}')` | H4.17 — thuyền sang sông: hai bờ SONG SONG (d_1 dưới, d_2 trên) + tổng hợp vận tốc | `hinh_hh10_ch04.py` | method | — |
| `bang_bien_thien(moc, dau, gia_tri, danh_dau=None, ten_bien='x', ten_dh="y'", ten_ham='y', ky_am_vc='-\\infty', ky_duong_vc='+\\infty', bar_trai=False, bar_phai=False, out='bangbienthien', tra_bytes=False, scale=1.0)` | BẢNG BIẾN THIÊN (BBT) tổng quát — chuẩn SGK Giải tích 12 (tikz) | `hinh_ds12_giaitich.py` | method | — |
| `bang_tuan_hoan(kieu='day_du', to_mau=True, danh_dau=None, an_ki_hieu=False, chi_hien=None, mui_ten=None, so_chu_ki=None, out='hoa10_BTH', tra_bytes=False)` | Bảng tuần hoàn | `hinh_hoa10_ch02.py` | method | — |
| `bang_xet_dau(moc, dau, ten_ham='f(x)', danh_dau=None, ky_am_vc='-\\infty', ky_duong_vc='+\\infty', out='bangxetdau', tra_bytes=False, scale=1.0)` | BẢNG XÉT DẤU tổng quát (tikz) — chuẩn SGK Việt Nam | `hinh_ds10_ch06.py` | method | — |
| `bang_xet_dau_tam_thuc(a, b, c, ten_ham='f(x)', out='bxd_tamthuc', tra_bytes=False, scale=1.0)` | BẢNG XÉT DẤU TAM THỨC BẬC HAI f(x)=ax^2+bx+c (a!=0) — máy TỰ tính Δ, nghiệm, dấu (Đ5.9) | `hinh_ds10_ch06.py` | method | — |
| `bat_dien(day, cao_tren=2.6, cao_duoi=2.6, dinh_tren='S', dinh_duoi="S'", ten_day=None, goc_o=(0.0, 0.0))` | BÁT DIỆN / SONG-CHÓP — hai chóp đáy ĐA GIÁC CHUNG ĐÁY, một đỉnh LÊN (dinh_tren) một đỉnh XUỐNG (dinh_duoi) — vd 2 chóp tứ giác đều ghép đáy (SBT 10.20 | `hinh_hh12_ch02.py` | method | — |
| `be_dien_phan_nhom(out='hoa6_dienphan', tra_bytes=False)` | Sơ đồ bể điện phân aluminium oxide nóng chảy (gốc Hình 20.1) | `hinh_hoa_ch06.py` | method | — |
| `bieu_do_ven(kieu='cat', nhan=None, phan_tu=None, to=None, bao=None, out='ven', tra_bytes=False, chuThich=None)` | BIỂU ĐỒ VEN minh hoạ tập hợp & phép toán (giấu toạ độ, Đ5.9) | `hinh_tap_hop.py` | method | — |
| `bieu_tuong_ghs(loai, ghi_ten=True, out='hoa11_ghs', tra_bytes=False)` | Biểu tượng cảnh báo GHS: hình thoi viền đỏ, nền trắng, hình vẽ đen; xếp hàng ngang | `hinh_hoa11_ch02.py` | method | — |
| `binh_dien_phan(kieu='nong_chay', chat=None, mau_dd=None, anode='C', cathode='C', khi_anode=False, khi_cathode=False, lop_cathode=None, ion_am=None, ion_duong=None, vat='chìa khoá', nhan_cuc=True, nhan=None, out='hoa12_dienPhan', tra_bytes=False)` | Bình điện phân + nguồn điện một chiều (cực (+) bên TRÁI nối anode, (−) bên PHẢI nối cathode) | `hinh_hoa12_ch05.py` | method | — |
| `bo_chuan_do(buret, binh, chi_thi=None, binh_la=None, trang_thai='truoc', out='hoa11_chuanDo', tra_bytes=False)` | Bộ chuẩn độ: giá sắt + kẹp + burette (có vạch, khoá) chứa dung dịch 'buret' nhỏ xuống bình tam giác chứa 'binh' | `hinh_hoa11_chung.py` | method | — |
| `bo_tach_chat(kieu, nhan=None, mau=None, out='hoa11_tachChat', tra_bytes=False, dun='den')` | Sơ đồ dụng cụ tách / tinh chế / đun | `hinh_hoa11_thi_nghiem.py` | method | — |
| `can_bang_duong(chat='glucose', danh_so=True, ten=True, out='hoa12_canBangDuong', tra_bytes=False)` | α ⇌ mạch hở ⇌ β (SGK B4): ba cấu tạo xếp ngang, hai cặp mũi tên thuận nghịch, nhãn dưới. | `hinh_hoa12_ch02.py` | method | — |
| `cau_parabol_doc(W=4.0, H=2.0, xP=-2.2, nhan_nua='200 m', nhan_doc='Độ dốc tại $P$', nhan_cao='?', ten_A='A', ten_B='B', ten_P='P', out='cau_parabol', tra_bytes=False, scale=1.0)` | SƠ ĐỒ CẦU VƯỢT PARABOL (H9.5) | `hinh_ds11_giaitich.py` | method | — |
| `chay_ethylic(out='hoa8_chay_ethylic', tra_bytes=False)` | Đốt cháy ethylic alcohol trong bát sứ (B26, mục III.1). | `hinh_hoa_ch08.py` | method | — |
| `che_khuat(P0, P1, faces3, nsamp=200, eps=0.006, cop=0.005)` | Đoạn 3D P0→P1 bị các MẶT faces3 che tới đâu | `hinh_netkhuat.py` | method | — |
| `chop(day, dinh='S', cao=2.6, ten_day=None, goc_o=(0.0, 0.0), hien_nhan=True, net_khuat=False)` | CHÓP đáy ĐA GIÁC bất kỳ + 1 đỉnh (apex) trên tâm đáy — phối cảnh xiên, NÉT KHUẤT tự tính theo che | `hinh_hh12_ch02.py` | method | — |
| `chop(day, dinh='S', cao=2.6, ten_day=None, goc_o=(0.0, 0.0), hien_nhan=True, net_khuat=True)` | CHÓP đáy ĐA GIÁC bất kỳ + 1 đỉnh (apex) trên tâm đáy — phối cảnh xiên, NÉT KHUẤT tự tính theo che | `hinh_hh11_ch04.py` | method | — |
| `chop_canh_ben_vuong(day, dinh='S', tren='A', cao=2.6, ten_day=None, goc_o=(0.0, 0.0), net_khuat=True, o_vuong=True)` | CHÓP có CẠNH BÊN ⊥ ĐÁY — apex 'dinh' nằm THẲNG TRÊN đỉnh đáy 'tren' (cạnh dinh–tren ⊥ mặt đáy; khác chop chuẩn: apex trên tâm đáy) | `hinh_hh11_ch07.py` | method | — |
| `chop_cut_deu(n=4, canh_lon=3.2, canh_nho=1.7, cao=2.4, ten_duoi=None, ten_tren=None, goc_o=(0.0, 0.0), duong_cao=False, O='O', Ou="O'")` | CHÓP CỤT ĐỀU n cạnh — đáy lớn (dưới) ∥ đáy nhỏ (trên), tâm thẳng trục; mặt bên hình thang cân; nét khuất tự tính (đỉnh sau = đứt) | `hinh_hh11_ch07.py` | method | — |
| `chu_giai_cau_hinh(out='hoa10_1s1', tra_bytes=False)` | Kí hiệu 1s¹ ở giữa; dẫn: '1' đầu → ① số thứ tự lớp; chỉ số trên → ② số e trong phân lớp; 's' → ③ kí hiệu phân lớp | `hinh_hoa10_ch01.py` | method | — |
| `chuoi_hat_peptide(mach='insulin', cau_SS=None, nhan_dau=True, ten_mach=True, out='hoa12_chuoiHat', tra_bytes=False)` | Chuỗi hạt amino acid (mỗi hạt một kí hiệu 3 chữ) + cầu disulfide S–S đỏ | `hinh_hoa12_ch03.py` | method | — |
| `chuoi_peptide(day, nhan_lien_ket=True, nhan_dau=True, out='hoa12_peptide', tra_bytes=False)` | Peptide dạng công thức thu gọn một hàng: H₂N–CH(R)–CO–NH–…–COOH; gốc R dựng thẳng xuống dưới CH (Gly: –CH₂–) | `hinh_hoa12_ch03.py` | method | — |
| `co_che_giat_rua(buoc=('a', 'b', 'c', 'd'), nhan=True, out='hoa12_giatRua', tra_bytes=False)` | Cơ chế giặt rửa (SGK Hình 2.3): các khung xếp ngang nối mũi tên xanh | `hinh_hoa12_ch01.py` | method | — |
| `cong_thuc_cau_tao(spec=None, mau=None, out='hoa10_ctct', tra_bytes=False)` | Công thức cấu tạo (khai triển hoặc thu gọn) vẽ bằng TikZ thuần | `hinh_hoa10_ch03.py` | method | — |
| `cong_thuc_dau_duoi(chat='xa_phong', nhan=True, out='hoa12_ctDauDuoi', tra_bytes=False)` | Công thức khung chất hoạt động bề mặt + khung nét đứt (SGK Hình 2.2) | `hinh_hoa12_ch01.py` | method | — |
| `cong_thuc_electron(spec, kieu='electron', cho_nhan=None, dien_tich=None, cho_phep_ngoai_le=False, out='hoa10_ctE', tra_bytes=False, mui_ten_cho=True)` | Công thức electron ('electron': mọi e là chấm), Lewis ('lewis': cặp chung = gạch, cặp riêng = chấm) hoặc cấu tạo ('cau_tao': chỉ gạch) | `hinh_hoa10_ch03.py` | method | — |
| `cong_thuc_khung(smiles, kieu='khung', ctpt=None, gop_nhom=None, vong_tron=False, danh_so=None, to_mau=None, ten=None, out='hoa11_ctct', tra_bytes=False)` | Công thức cấu tạo hữu cơ từ SMILES — máy tự bố trí (mạch zig-zag 120°, vòng đa giác đều, liên kết ba thẳng hàng), máy KIỂM hoá trị từng nguyên tử | `hinh_hoa11_chung.py` | method | — |
| `cot_loc_than(out='hoa6_cotthan', tra_bytes=False)` | Thí nghiệm hấp phụ của bột than gỗ (gốc Hình 21.1) | `hinh_hoa_ch06.py` | method | — |
| `cung_goc_3d(ten, nhan=None, mau='orange', br=6)` | Vẽ CUNG đánh dấu GÓC cho hình PHỐI CẢNH — KHÔNG ràng PHANH số đo | `hinh_hh11_ch07.py` | method | — |
| `dam_may_electron(so_cham=900, out='hoa10_dammay', tra_bytes=False)` | Đám chấm dày ở tâm, thưa dần ra ngoài (đối xứng cầu) + hạt nhân đỏ ở tâm | `hinh_hoa10_ch01.py` | method | — |
| `dang_ky(loai, ham_kiem)` | Đăng ký 1 luật kiểm cho PHANH | `hinh_core.py` | method | — |
| `dang_orbital(loai=('s', 'px', 'py', 'pz'), out='hoa10_dangAO', tra_bytes=False)` | Hình dạng orbital trên hệ trục 3D (z lên, y phải, x chéo ra trước-trái) | `hinh_hoa10_ch01.py` | method | — |
| `dau_duoi(kieu='carboxylate', nhan=True, tieu_de=True, out='hoa12_dauDuoi', tra_bytes=False)` | Sơ đồ cấu tạo chung chất hoạt động bề mặt (SGK Hình 2.1): ô vàng 'R' (gốc hydrocarbon, kị nước) nối vòng tròn xanh chứa nhóm ion (ưa nước) | `hinh_hoa12_ch01.py` | method | — |
| `day_dien_hoa(cap=None, mui_ten=True, to_H=True, out='hoa12_dayDienHoa', tra_bytes=False)` | Dãy điện hoá kim loại 2 hàng: trên dạng oxi hoá (ion), dưới dạng khử (kim loại) | `hinh_hoa12_ch05.py` | method | — |
| `diem(ten, x, y, z, nhan='above right', mau=None, moc=True, hop_chieu=False, net_hop='dut', vecto_OM=False, O='O')` | ĐẶT ĐIỂM M theo TỌA ĐỘ (x;y;z) — dữ liệu đề; máy chiếu ra màn hình | `hinh_hh12_oxyz.py` | method | — |
| `diem_giua(ten, A, B, ti_le=0.5, mau=None, nhan='above')` | Điểm 'ten' nằm giữa A,B | `hinh_hh12_ch02.py` | method | — |
| `dien_cuc(dien_cuc, mau_dd=None, lop_bam=None, nhan=True, chu_thich=True, out='hoa12_dienCuc', tra_bytes=False)` | Một hoặc nhiều điện cực (cốc dung dịch + thanh kim loại) xếp ngang | `hinh_hoa12_ch05.py` | method | — |
| `dien_cuc_hydrogen(nhan=True, out='hoa12_dienCucH2', tra_bytes=False)` | Điện cực hydrogen chuẩn (SGK Hình 15.4): ống thuỷ tinh có nhánh dẫn 'H₂ (1 bar)', lá Pt phủ muội ở đáy ống, bọt khí, cốc 'dung dịch acid, [H⁺] = 1 M'. | `hinh_hoa12_ch05.py` | method | — |
| `dieu_che_ethylene(out='hoa7_ethylene', tra_bytes=False)` | Sơ đồ điều chế và thử tính chất ethylene (gốc Hình 24.1, B24) | `hinh_hoa_ch07.py` | method | — |
| `disaccharide(chat='saccharose', dang='vong', danh_so=True, nhan_lien_ket=True, ten=None, out='hoa12_disaccharide', tra_bytes=False)` | Cấu tạo disaccharide kiểu SGK B5 | `hinh_hoa12_ch02.py` | method | — |
| `do_thi_bac_thang(doan, diem_dac=None, diem_ho=None, nhan_ham=None, xmax=1.3, ymax=1.4, xticks=(0.5, 1.0), yticks=(0.5, 1.0), xtick_lab=None, ytick_lab=None, out='bacthang', tra_bytes=False, scale=3.4)` | ĐỒ THỊ HÀM BẬC THANG / PIECEWISE-LINEAR (H5.7 — minh họa liên tục/gián đoạn) | `hinh_ds11_giaitich.py` | method | — |
| `do_thi_cat_tiep(x0=2.2, xQ=5.0, nhan_P='P', nhan_Q='Q', nhan_tt='t', nhan_ham='y=f(x)', out='cat_tiep', tra_bytes=False, scale=1.0)` | CÁT TUYẾN & TIẾP TUYẾN (H9.3 — khi Q→P, cát tuyến PQ dần về tiếp tuyến tại P) | `hinh_ds11_giaitich.py` | method | — |
| `do_thi_cot(cot, truc_y, ghi_so=False, nhan_truc_x=None, out='hoa11_cot', tra_bytes=False)` | Biểu đồ cột: cot = list (nhãn cột, giá trị) — vd [('A', 20), ('B', 78), ('C', 118)] | `hinh_hoa11_chung.py` | method | — |
| `do_thi_dong_hoc(duong=None, diem=None, dinh_tinh=False, truc_x=None, truc_y=None, nhan_truc=('n', 't'), noi='muot', giong=None, rong=7.0, cao=4.6, out='hoa10_dongHoc', tra_bytes=False)` | Đồ thị động học (lượng chất / nồng độ / thể tích khí – thời gian) | `hinh_hoa10_ch06.py` | method | — |
| `do_thi_duong(day, truc_x, truc_y, thu_tu=None, luoi=True, danh_dau=True, out='hoa11_dothi', tra_bytes=False)` | Đồ thị đường nhiều dãy số liệu (vd nhiệt độ sôi theo số nguyên tử C của 4 dãy đồng đẳng) | `hinh_hoa11_chung.py` | method | — |
| `do_thi_ghep(nhanh, xmin=None, xmax=None, ymin=None, ymax=None, nhan=None, hien_nhan=True, out='dothighep', tra_bytes=False)` | ĐỒ THỊ HÀM NHIỀU CÔNG THỨC — ghép nhánh tuyến tính / parabol trên từng khoảng | `hinh_ds10_ch06.py` | method | — |
| `do_thi_ham_log(co_so=2.0, nhan=None, hien_diem=True, tong_quat=False, duong_ngang=None, nhan_ngang=None, out='dothi_log', tra_bytes=False, scale=1.0)` | ĐỒ THỊ HÀM SỐ LÔGARIT y = log_a x (SGK H6.3/H6.4) | `hinh_ds11_mu_logarit.py` | method | — |
| `do_thi_ham_mu(co_so=2.0, nhan=None, hien_diem=True, tong_quat=False, duong_ngang=None, nhan_ngang=None, out='dothi_mu', tra_bytes=False, scale=1.0)` | ĐỒ THỊ HÀM SỐ MŨ y = a^x (SGK H6.1/H6.2) | `hinh_ds11_mu_logarit.py` | method | — |
| `do_thi_huu_ti(dang='doi_truc', a=1.0, b=2.0, c=1.0, k=1.0, xmin=None, xmax=None, ymin=None, ymax=None, nhan=None, hien_tc=True, out='dothi_ht', tra_bytes=False, scale=1.0)` | ĐỒ THỊ HÀM HỮU TỈ (pgfplots — máy dựng đường cong thẳng từ công thức; PHANH nội sinh) | `hinh_ds11_giaitich.py` | method | — |
| `do_thi_khao_sat(ham, nhanh=None, tcd=None, tcn=None, tcx=None, diem=None, xmin=-5, xmax=5, ymin=-5, ymax=5, xtick=None, ytick=None, xticklabels=None, yticklabels=None, mau='blue', samples=300, width=8.0, height=8.0, out='dothikhaosat', tra_bytes=False, scale=1.0)` | ĐỒ THỊ KHẢO SÁT HÀM SỐ — chuẩn SGK Giải tích 12 (pgfplots) | `hinh_ds12_giaitich.py` | method | — |
| `do_thi_luong_giac(ham='sin', out='dothi_lg', tra_bytes=False, scale=1.0)` | ĐỒ THỊ HÀM SỐ LƯỢNG GIÁC (SGK H1.14–1.17): y=sin x, y=cos x, y=tan x, y=cot x trên [-2π; 2π] | `hinh_ds11_luonggiac.py` | method | — |
| `do_thi_nhan_dang(loai, cx=0.0, cy=0.0, r=3.0, a=1.0, b=1.0, h=0.0, k=0.0, xmin=None, xmax=None, ymin=None, ymax=None, nhan=None, out='nhandang', tra_bytes=False)` | ĐỒ THỊ NHẬN DẠNG (pgfplots) — vẽ 1 đường cong trên Oxy để hỏi "có là đồ thị hàm số?" | `hinh_ds10_ch06.py` | method | — |
| `do_thi_tuan_hoan(diem, nhan_truc_dung, truc_y=None, ngat_chu_ki=False, cham_theo_gia_tri=False, mau_theo_loai=True, nhan_diem=True, nhan_truc_ngang='Z', rong=8.0, cao=4.5, out='hoa10_dtTH', tra_bytes=False)` | Đồ thị đại lượng tuần hoàn theo Z | `hinh_hoa10_ch02.py` | method | — |
| `doan_oxyz(A, B, net='lien', mau=None)` | Nối 2 điểm Oxyz đã đặt (tên) — tiện ích; = doan base. | `hinh_hh12_oxyz.py` | method | — |
| `doan_polysaccharide(chat='amylose', so_vong=3, danh_so=True, nhan_lien_ket=True, out='hoa12_polysaccharide', tra_bytes=False)` | Đoạn mạch polysaccharide kiểu SGK B6 (hai đầu: O đỏ + nét đứt — mạch còn tiếp) | `hinh_hoa12_ch02.py` | method | — |
| `doc_ba_do_thi(out='ba_do_thi', tra_bytes=False, scale=1.0)` | BA ĐỒ THỊ VỊ TRÍ–VẬN TỐC–GIA TỐC (H9.10 — SGK 9.32, bài đọc đồ thị) | `hinh_ds11_giaitich.py` | method | — |
| `dong_phan_hinh_hoc(tren_trai, duoi_trai, tren_phai, duoi_phai, ten=None, ghi_goc=False, to_mach=False, out='hoa11_dphh', tra_bytes=False)` | Công thức phẳng quanh liên kết đôi C=C (nằm ngang), bốn nhóm thế toả 120° — vẽ ĐỦ H | `hinh_hoa11_chung.py` | method | — |
| `dong_tu_protein(out='hoa9_dongtu', tra_bytes=False)` | 3 ống nghiệm lòng trắng trứng: + HCl · hơ nóng · đun mạnh (TN B31, mục II). | `hinh_hoa_ch09.py` | method | — |
| `dot_butane(out='hoa7_dotbutane', tra_bytes=False)` | Sơ đồ thí nghiệm đốt cháy butane (gốc Hình 23.2, B23) | `hinh_hoa_ch07.py` | method | — |
| `dung_cu_thu_dan_dien(den_sang=None, coc=None, out='hoa10_thuDanDien', tra_bytes=False, trang_thai=None, nhan_coc=True)` | Dụng cụ thử tính dẫn điện: thân hộp, đèn tín hiệu trên đỉnh ①, hai chân kim loại ② | `hinh_hoa10_ch03.py` | method | — |
| `duong_thang(qua=None, vtcp=None, ten='\\Delta', nhan_u='\\vec u', diem_qua=None, pos=(0.0, 0.0), huong=(2.6, 1.3), ve_vtcp=True)` | ĐƯỜNG THẲNG + VTCP | `hinh_hh12_ch05.py` | method | — |
| `duong_tron_luong_giac(goc=None, ten_M='M', hien_sin_cos=True, goc_phan_tu=False, hien_A=True, R=2.6, out='dtlg', tra_bytes=False, scale=1.0)` | ĐƯỜNG TRÒN LƯỢNG GIÁC đầy đủ (SGK H1.7/H1.9b): tâm O, bán kính 1, điểm gốc A(1;0), chiều dương (ngược kim đồng hồ) | `hinh_ds11_luonggiac.py` | method | — |
| `duong_tron_nghiem(loai='sin', m=0.5, m_tex=None, ten1='M_1', ten2='M_2', R=2.6, out='dtng', tra_bytes=False, scale=1.0)` | ĐƯỜNG TRÒN NGHIỆM phương trình LG cơ bản (SGK Bài 4 — minh họa nghiệm sin x=m / cos x=m): đường tròn đơn vị + đường thẳng cắt tại 2 ĐIỂM NGHIỆM → chỉ  | `hinh_ds11_luonggiac.py` | method | — |
| `duong_vuong_goc_mp(S='S', H='H', K='M', nhan_mp='(P)', u=0.0, v=0.0, cao=2.3, rw=2.2, rd=1.4, goc=(0.0, 0.0), net_SH='lien', o_vuong=True, duong=None)` | DỰNG mặt phẳng (P) + đường SH ⊥ (P) tại chân H | `hinh_hh11_ch07.py` | method | — |
| `ester_hoa(out='hoa8_ester', tra_bytes=False)` | Ester hoá acetic acid + ethylic alcohol trong cốc nước nóng (B27, mục III.2). | `hinh_hoa_ch08.py` | method | — |
| `gian_do_nang_luong(toa_nhiet=True, xuc_tac=False, so_giai_doan=1, nhan=None, hien_Ea=True, hien_dH=True, out='hoa10_gianDoE', tra_bytes=False)` | Giản đồ năng lượng – tiến trình phản ứng | `hinh_hoa10_ch06.py` | method | — |
| `giao(ten, dt1, dt2, mau=None)` | ĐIỂM 'ten' = giao của 2 đường (tên) HOẶC 2 đoạn (tuple mút) | `hinh_hh12_ch02.py` | method | — |
| `goc_luong_giac(goc_v=55.0, goc_m=None, chieu='duong', out='goc_lg', tra_bytes=False, scale=1.0)` | GÓC LƯỢNG GIÁC (SGK H1.3): tia đầu Ou (ngang), tia cuối Ov tại góc goc_v°, tia quay Om (nét đứt, tuỳ chọn) + cung cong chỉ CHIỀU quay (dương=ngược kim | `hinh_ds11_luonggiac.py` | method | — |
| `goc_nhi_dien(canh='a', O='O', x='x', y='y', goc_mo=62.0, rw=2.3, rd=1.5, xr=1.5, nhan_mat=(None, None), vuong=False, hien_cung=True, goc=(0.0, 0.0))` | GÓC NHỊ DIỆN cạnh 'canh' — 2 nửa mặt phẳng chung bờ (gấp như quyển sách) | `hinh_hh11_ch07.py` | method | — |
| `hai_duong_thang(quan_he='cheo', ten=('\\Delta_1', '\\Delta_2'), vtcp=True)` | HAI ĐƯỜNG THẲNG schematic: 'cat' | 'song_song' | 'cheo' | 'vuong_goc' | `hinh_hh12_ch05.py` | method | — |
| `hai_hbh_chung_canh(ten1=('A', 'B', 'C', 'D'), ten2=('A', 'B', 'E', 'F'), goc=(0.0, 0.0))` | HAI HÌNH BÌNH HÀNH chung cạnh AB, không đồng phẳng (H4.16/H4.42): hbh1 = ten1 (nằm ~ngang), hbh2 = ten2 (dựng ~đứng), chung cạnh đầu (A,B) | `hinh_hh11_ch04.py` | method | — |
| `hai_mat_phang(quan_he='cat', nhan=('(P)', '(Q)'), nhan_duong=('b', 'a'), goc=(0.0, 0.0), rw=2.0, rd=1.15, cao=1.9, ve_duong=True, duong2=None)` | HAI MẶT PHẲNG biểu diễn (schematic, Đ5.9 chế độ 2) | `hinh_hh11_ch04.py` | method | — |
| `hai_mat_phang(quan_he='cat', nhan=('(P)', '(Q)'), vtpt=True)` | HAI MẶT PHẲNG ở quan hệ: 'song_song' | 'vuong_goc' | 'cat' | `hinh_hh12_ch05.py` | method | — |
| `he_truc(dai_x=3.2, dai_y=4.2, dai_z=4.2, mp_toado=False, vecto_dv=True, O='O', ten_truc=('x', 'y', 'z'))` | HỆ TRỤC Oxyz: 3 trục đôi một vuông góc (mũi tên + nhãn) + vectơ đơn vị i,j,k | `hinh_hh12_oxyz.py` | method | — |
| `hinh_chu_nhat_noi_tiep(goc_theta=35.0, nhan_theta='\\theta', duong_kinh='30 cm', R=2.5, out='cnnt', tra_bytes=False, scale=1.0)` | CHỮ NHẬT NỘI TIẾP ĐƯỜNG TRÒN (SBT xà gỗ — mặt cắt, ứng dụng LG): đường tròn tâm O; chữ nhật ABCD nội tiếp, đường chéo AC = đường kính (qua O); góc θ g | `hinh_ds11_luonggiac.py` | generator | — |
| `hinh_hoc_phan_tu(kieu, tam, phoi_tu, cap_e=0, goc_lk=None, ten=None, ghi_kieu=False, out='hoa11_hinhHoc', tra_bytes=False, dien_tich=0)` | Hình học phân tử dạng nét đậm (hướng ra phía trước) / nét đứt (phía sau mặt giấy) | `hinh_hoa11_ch02.py` | generator | — |
| `hinh_khuc_xa(goc_toi=50.0, goc_kx_ve=37.0, nhan_i='i', nhan_r='r', nhan_mt1='Không khí', nhan_mt2='$n_2 = 1{,}33$', out='khucxa', tra_bytes=False, scale=1.0)` | KHÚC XẠ ÁNH SÁNG (SGK Bài tập cuối chương, H1.26 — ứng dụng LG): mặt phân cách ngang + pháp tuyến NN' thẳng đứng tại I; tia tới SI (góc tới i với pháp | `hinh_ds11_luonggiac.py` | generator | — |
| `keo_dai(ten, A, B, dai=None, nhan='below right', ve_doan=True, mau=None)` | KÉO DÀI đoạn A→B QUA B: đặt 'ten' sao cho A, B, ten THẲNG HÀNG và B nằm GIỮA A và 'ten' (ten trên TIA ĐỐI của tia BA) | `hinh_hh12_ch02.py` | method | — |
| `khoi_hop_oxyz(a, b, c, goc=(0.0, 0.0, 0.0), ten_dinh=None, nhan=None, net_khuat='dut', hien_dinh=True)` | KHỐI HỘP CHỮ NHẬT đặt trong Oxyz, cạnh song song 3 trục (nét khuất tự tính) | `hinh_hh12_oxyz.py` | method | — |
| `khoi_tron_xoay(ham, a, b, ra=0.0, rb=0.0, cat_trong=None, nhan_ham=None, nhan_can=('a', 'b'), hien_sinh=False, nhan_khoi=None, nhan_khoi_xy=None, mau='blue', mau_to='blue!12', xmin=None, xmax=None, ymin=None, ymax=None, sau=None, samples=160, width=9.0, height=6.0, out='khoitronxoay', tra_bytes=False, scale=1.0)` | KHỐI TRÒN XOAY 3D (silhouette phối cảnh chuẩn SGK Giải tích 12 Bài 13) — pgfplots | `hinh_ds12_giaitich.py` | method | — |
| `khoi_tu_dinh(dinh, canh, mat=None, to_mat=None, net_khuat='dut', hien_dinh=True, mau_dinh=None)` | KHỐI TỔNG QUÁT trong Oxyz từ TOẠ ĐỘ ĐỈNH (đề cho) + CẠNH (+ MẶT) — tự tính nét khuất | `hinh_hh12_oxyz.py` | method | — |
| `ki_hieu_electron(ki_hieu, so_e, out='hoa10_kiHieuE', tra_bytes=False, ghep_cap=None)` | Kí hiệu nguyên tố kèm so_e chấm electron hoá trị, quy ước Lewis: đặt lần lượt 1 e ở 4 phía (trên, phải, dưới, trái) rồi mới ghép cặp | `hinh_hoa10_ch03.py` | method | — |
| `ki_hieu_nguyen_tu(out='hoa10_kihieu', tra_bytes=False)` | Kí hiệu ^A_Z X ở giữa; 3 đường dẫn: A → ① (số khối), Z → ② (số hiệu nguyên tử), X → ③ (kí hiệu nguyên tố) | `hinh_hoa10_ch01.py` | method | — |
| `ki_hieu_tai_che(so, chu=True, ten_day_du=False, out='hoa12_taiChe', tra_bytes=False)` | Kí hiệu nhựa tái chế (tam giác ba mũi tên đuổi nhau, số ở giữa) | `hinh_hoa12_ch04.py` | method | — |
| `lang_tru_xien(day, cao=2.4, lech=1.1, ten_duoi=None, ten_tren=None, goc_o=(0.0, 0.0), apex=None, chan=None, ten_chan='H', duong_cao=False, o_vuong=True, nhan_chan='below')` | LĂNG TRỤ/HỘP XIÊN — đáy trên = đáy dưới TỊNH TIẾN theo cạnh bên nghiêng (lệch 'lech' theo phương ngang + lên 'cao'); cạnh bên KHÔNG ⊥ đáy | `hinh_hh11_ch07.py` | method | — |
| `lien_ket_hydrogen(chat='alcohol', kieu='chuoi', so_phan_tu=3, goc='R', out='hoa11_lkH', tra_bytes=False)` | Liên kết hydrogen (nét chấm ···) giữa các phân tử | `hinh_hoa11_thi_nghiem.py` | method | — |
| `lien_ket_hydrogen(chuoi, kieu='don_gian', delta=True, cham_hai_dau=True, out='hoa10_lkH', tra_bytes=False)` | Chuỗi liên kết hydrogen ngang: ···X–H···Y–H··· chuoi: list đơn vị (X, treo[, co_H]) — X nguyên tử âm điện (N, O, F); treo: nhóm gắn thêm vào X (str ho | `hinh_hoa10_ch03.py` | method | — |
| `lien_ket_kim_loai(hang=4, cot=4, nhan=True, bien_dang=False, dien_truong=False, out='hoa12_lkKimLoai', tra_bytes=False)` | Liên kết kim loại: ion dương (cầu vàng có '+') ở nút mạng, electron tự do (chấm xanh lục) xen giữa | `hinh_hoa12_ch06.py` | method | — |
| `lo_cao_luyen_gang(out='hoa6_locao', tra_bytes=False)` | Sơ đồ lò cao luyện gang (gốc Hình 20.2) | `hinh_hoa_ch06.py` | method | — |
| `lo_thoi_luyen_thep(out='hoa6_lothoi', tra_bytes=False)` | Sơ đồ lò thổi luyện thép (gốc Hình 20.3) | `hinh_hoa_ch06.py` | method | — |
| `luoi_mp(nx, ny, nz=0, mau='black!18')` | LƯỚI Ô VUÔNG đơn vị trên MẶT PHẲNG (Oxy) (sàn) — nx×ny ô, để đọc toạ độ (H.2.38/2.39) | `hinh_hh12_oxyz.py` | method | — |
| `luoi_o_vi_tri(so_hang, so_cot, o, nhan_hang=None, nhan_cot=None, canh=0.8, out='hoa10_luoi', tra_bytes=False)` | Lưới so_hang × so_cot ô vuông (một mảnh bảng tuần hoàn), ô (h, c) — đếm từ 1, h từ trên xuống — ghi nhãn o={(h, c): 'X'} | `hinh_hoa10_ch02.py` | method | — |
| `luoi_xien(goc_b=60, dai_b=1.0, m=4, n=5, luoi=True, co_so=True, nhan_a='\\vec{a}', nhan_b='\\vec{b}', vectos=None)` | H4.27/H4.28 — hệ CƠ SỞ XIÊN: a = (1;0) (ngang), b nghiêng 'goc_b'° dài 'dai_b' | `hinh_hh10_ch04.py` | method | — |
| `luong_cuc_tam_thoi(out='hoa10_luongCuc', tra_bytes=False)` | Ba giai đoạn hình thành tương tác van der Waals: ① phân tử không phân cực (đám mây e đều); ② electron chuyển động dồn về một phía → lưỡng cực tạm thời | `hinh_hoa10_ch03.py` | method | — |
| `luu_hoa_cao_su(so_mach=3, so_cau=6, nhan=True, out='hoa12_luuHoa', tra_bytes=False)` | Sơ đồ lưu hoá cao su (SGK Hình 12.2): trái so_mach mạch lượn sóng (tím) 'cao su' — mũi tên 'nS, t°' — phải các mạch nối nhau bằng so_cau cầu nối (cam) | `hinh_hoa12_ch04.py` | method | — |
| `mach_polymer(out='hoa9_mach', tra_bytes=False)` | 3 kiểu mạch polymer: không phân nhánh · phân nhánh · mạng không gian (gốc Hình 32.1 B32). | `hinh_hoa_ch09.py` | method | — |
| `mach_thu_dan_dien(out='hoa6_mach', tra_bytes=False)` | Mạch nối tiếp thử tính dẫn điện: pin -> công tắc -> bóng đèn -> hai kẹp vật liệu (vật cần thử kẹp giữa) | `hinh_hoa_ch06.py` | method | — |
| `mat_cau(tam=(0.0, 0.0, 0.0), R=1.3, nhan='(S)', tam_ten='I', ban_kinh=True, diem=None, duong_kinh=None, rb_ti=0.34)` | MẶT CẦU tâm I(tam) bán kính R — coordinate-tied (toạ độ + R từ đề) | `hinh_hh12_ch05.py` | method | — |
| `mat_nghieng_luc(goc=30, day=6.0, ti_le_C=0.58, L_P=1.9, L_w=1.25, L_F=1.6, nhan_P='\\vec{P}', nhan_w='\\vec{w}', nhan_F='\\vec{F}')` | H4.18 — kéo vật lên mặt dốc nghiêng góc 'goc'° so phương ngang | `hinh_hh10_ch04.py` | method | — |
| `mat_phang(nhan='(P)', goc=(0.0, 0.0), rw=2.0, rd=1.3, mau='blue!8', diem=None, duong=None, diem_ngoai=None, pre=None, to=True)` | MẶT PHẲNG schematic = hình bình hành phối cảnh nghiêng (nền cao w=0) | `hinh_hh11_ch04.py` | method | — |
| `mat_phang(nhan='(\\alpha)', vtpt=False, nhan_n='\\vec n', cap_vtcp=False, nhan_uv=('\\vec u', '\\vec v'), diem_ngoai=False, mau='blue!9', pos=(0.0, 0.0), rw=1.75, rd=1.15)` | MẶT PHẲNG schematic = hình bình hành phối cảnh (hình bình hành trên nền z=0) | `hinh_hh12_ch05.py` | method | — |
| `mat_phang_doan_chan(a, b, c, nhan='(\\alpha)', to=True, ten=('A', 'B', 'C'))` | MẶT PHẲNG cắt 3 trục tại A(a;0;0), B(0;b;0), C(0;0;c) — coordinate-tied | `hinh_hh12_ch05.py` | method | — |
| `mat_xich_polymer(smiles, kieu='khung', dau='ngoac', he_so='n', ctpt=None, gop_nhom=None, to_mau=None, xoay=0, ten=None, out='hoa12_matXich', tra_bytes=False)` | Mắt xích polymer kiểu SGK | `hinh_hoa12_ch04.py` | method | — |
| `mau_iodine(out='hoa9_iodine', tra_bytes=False)` | Hồ tinh bột phản ứng với iodine tạo màu xanh tím (TN1 B30). | `hinh_hoa_ch09.py` | method | — |
| `mien_nghiem(bpt, diem=None, khung=None, nhan_duong=None, ten_mien=None, out='mien_nghiem', tra_bytes=False, dpi=200)` | Vẽ miền nghiệm của 1 BPT hoặc hệ BPT bậc nhất hai ẩn trên mặt phẳng Oxy | `hinh_bpt.py` | method | — |
| `mo_hinh_cau_que(chat, goc_nhin=(25, 20), nhan=False, ten=None, out='hoa12_cauQue', tra_bytes=False)` | Mô hình quả cầu – que (giả 3D, cầu tô bóng, que xám; vẽ xa → gần) | `hinh_hoa12_ch03.py` | method | — |
| `mo_phong_la_vang(lan=None, hang=4, cot=2, out='hoa10_mplavang', tra_bytes=False)` | Mô phỏng kết quả bắn phá lá vàng: lưới hang×cot nguyên tử vàng (tròn vàng, chấm đen = hạt nhân ở tâm); vạch đứng PHẢI = phía nguồn α, vạch đứng TRÁI = | `hinh_hoa10_ch01.py` | method | — |
| `na_ethylic(out='hoa8_na_ethylic', tra_bytes=False)` | Na phản ứng với ethylic alcohol trong ống nghiệm (gốc Hình 26.4, B26). | `hinh_hoa_ch08.py` | method | — |
| `nhan_toado(ten, x, y, z, nhan='above right', mau=None, moc=True)` | Đặt + GHI NHÃN TOẠ ĐỘ cho đỉnh (khối 'thả' trong Oxyz — H.2.42) | `hinh_hh12_oxyz.py` | method | — |
| `o_mang_tinh_the(kieu='lptk', nhan=True, out='hoa12_oMang', tra_bytes=False)` | Ô mạng tinh thể kim loại (Em có biết B18): 'lptk' lập phương tâm khối (8 đỉnh + 1 tâm), 'lptm' lập phương tâm mặt (8 đỉnh + 6 tâm mặt), 'luc_phuong' l | `hinh_hoa12_ch06.py` | method | — |
| `o_nguyen_to(Z, ki_hieu, ten, nguyen_tu_khoi, chu_thich=True, cau_hinh=None, out='hoa10_oNT', tra_bytes=False)` | Một ô nguyên tố: góc trên-trái số hiệu Z, giữa kí hiệu LỚN, dưới tên (tiếng Anh/IUPAC, ASCII) và nguyên tử khối trung bình (chuỗi, vd '26,982' — giữ d | `hinh_hoa10_ch02.py` | method | — |
| `o_orbital(phan_lop, nhan_duoi=True, cho_phep_sai=False, canh=0.62, out='hoa10_oorb', tra_bytes=False)` | Ô orbital theo phân lớp | `hinh_hoa10_ch01.py` | method | — |
| `o_vuong_3d(ten, mau=None)` | Đánh Ô VUÔNG ⊥ cho hình PHỐI CẢNH — KHÔNG ràng PHANH do=90 | `hinh_hh11_ch07.py` | method | — |
| `ong_nghiem(ong, mui_ten=False, nhan_mui_ten=None, out='hoa11_ongNghiem', tra_bytes=False)` | Dãy 1–5 ống nghiệm xếp ngang | `hinh_hoa11_thi_nghiem.py` | method | — |
| `ong_nghiem_phan_ung(mau_dd, vat, nhan_vat=None, nhan_dd=None, bot=False, bam=None, out='hoa6_ong', tra_bytes=False)` | Kim loại phản ứng trong ỐNG NGHIỆM (thí nghiệm dãy hoạt động hoá học) | `hinh_hoa_ch06.py` | method | — |
| `ong_nghiem_truoc_sau(mau_truoc, mau_sau, nhan_them=None, nhan_dd=None, ket_tua_sau=None, out='hoa10_ongTS', tra_bytes=False)` | Hai ống nghiệm: TRÁI trước phản ứng (màu mau_truoc, mũi tên nhỏ nhỏ thêm thuốc thử nhan_them), mũi tên lớn →, PHẢI sau phản ứng (màu mau_sau; ket_tua_ | `hinh_hoa10_ch02.py` | method | — |
| `ong_tia_am_cuc(out='hoa10_tiaamcuc', tra_bytes=False)` | Ống tia âm cực nằm ngang: màn huỳnh quang (trái), cực dương + cực âm (phải) nối nguồn một chiều; cặp tấm kim loại giữa ống (trên '+', dưới '−') | `hinh_hoa10_ch01.py` | method | — |
| `parabol(a, b, c, xmin=None, xmax=None, ymin=None, ymax=None, hien_dinh=True, ten_dinh='I', hien_truc=True, hien_giao_ox=True, hien_giao_oy=True, diem_doi_xung=True, diem_them=None, nhan=None, hien_nhan=True, out='parabol', tra_bytes=False, scale=1.0)` | DO THI PARABOL y = a x^2 + b x + c (a!=0) tren he Oxy — pgfplots, may tu dung tu cong thuc | `hinh_ds10_ch06.py` | method | — |
| `parabol_2tiep(k=0.22, q=3.6, net='dut', nhan=('L_1', 'L_2'), ten_P='P', ten_Q='Q', out='parabol_2tiep', tra_bytes=False, scale=1.0)` | PARABOL ÚP + 2 TIẾP TUYẾN NÉT ĐỨT (H9.6b — đường ray tàu lượn, dùng ở BT 9.5) | `hinh_ds11_giaitich.py` | method | — |
| `pha_loang_acid(an_toan=True, acid='H2SO4 đặc', nhan=True, ten=None, out='hoa11_phaLoang', tra_bytes=False)` | Pha loãng acid đặc | `hinh_hoa11_ch02.py` | method | — |
| `phan_tu_S8(ghi_nhan=True, ten=None, out='hoa11_S8', tra_bytes=False)` | 40t | `hinh_hoa11_ch02.py` | method | — |
| `phan_ung_phi_kim(ten, out=None, tra_bytes=False)` | Gọi NHANH 1 trong 3 sơ đồ thí nghiệm chuẩn của B18 theo TÊN: 'Fe_O2' (sắt cháy trong oxygen) · 'Na_Cl2' (natri + chlorine) · 'Fe_Cl2' (sắt + chlorine) | `hinh_hoa_ch06.py` | method | — |
| `phanh(V, rang_buoc)` | rang_buoc: list dict, mỗi cái có 'loai' + tham số riêng (xem hinh_phang) | `hinh_core.py` | method | — |
| `phep_chieu_ss(dinh_goc, canh, cao=2.6, phuong=(0.7, -0.35), ten_goc=None, ten_bong=None, goc=(0.0, 0.0), mp_chieu=True, nhan_mp='(\\alpha)', elip=False)` | PHÉP CHIẾU SONG SONG: hình GỐC (ở độ cao 'cao') đổ bóng xuống mặt phẳng chiếu (sàn, w=0) theo phương chiếu; vẽ tia chiếu đôi một song song | `hinh_hh11_ch04.py` | method | — |
| `pho_IR(dinh, ghi_so=True, nen_CH=True, van_tay=True, ten=None, out='hoa11_IR', tra_bytes=False)` | Phổ hồng ngoại (IR) dựng lại theo số liệu: trục hoành số sóng 4000 → 500 cm⁻¹ (giảm dần như SGK), trục tung độ truyền qua (%) | `hinh_hoa11_chung.py` | method | — |
| `pho_MS(peak, M=None, ctpt=None, ghi_so=True, ten=None, out='hoa11_MS', tra_bytes=False)` | Phổ khối lượng (MS) dạng vạch: trục hoành m/z, trục tung cường độ tương đối (%) | `hinh_hoa11_chung.py` | method | — |
| `pho_khoi_luong(vach, x_min=None, x_max=None, buoc_x=None, rong=7.5, cao=4.2, out='hoa10_pho', tra_bytes=False)` | Phổ khối lượng: trục tung % số nguyên tử (0–100, vạch 25), trục hoành m/z | `hinh_hoa10_ch01.py` | method | — |
| `phuc_chat(kieu='bat_dien', ve='3d', tam='M', phoi_tu=None, khung=True, ngoac=False, dien_tich=None, ten=None, cong_thuc=None, out='hoa12_phucChat', tra_bytes=False)` | Dạng hình học phức chất | `hinh_hoa12_ch08.py` | method | — |
| `pin_chanh(so_qua=1, so_chi='?', nhan=True, out='hoa12_pinChanh', tra_bytes=False)` | Pin chanh (SGK Hình 15.11): so_qua=1 — một quả cắm lá Zn và lá Cu, dây nối vôn kế (cực âm ↔ Zn); so_qua=2 — hai quả mắc nối tiếp (Cu quả 1 nối Zn quả  | `hinh_hoa12_ch05.py` | method | — |
| `pin_galvani(trai=('Zn', 'ZnSO₄ 1 M'), phai=('Cu', 'CuSO₄ 1 M'), noi='cau_muoi', thiet_bi='von_ke', so_chi=None, chieu_e=True, ion_cau_muoi=('NO₃⁻', 'K⁺'), nhan_cuc=True, nhan_chu=None, mau_dd=None, nhan_cau_muoi=None, out='hoa12_pinGalvani', tra_bytes=False)` | Pin Galvani hai điện cực | `hinh_hoa12_ch05.py` | method | — |
| `proj(p)` | (u,v,w) → (x,y) màn. | `hinh_netkhuat.py` | method | — |
| `quang_hop(out='hoa9_quanghop', tra_bytes=False)` | Sơ đồ: CO2 + H2O --quang hợp--> glucose --> tinh bột / cellulose (gốc Hình 30.1 B30). | `hinh_hoa_ch09.py` | method | — |
| `quy_tac_alpha(cap_trai=('Cu²⁺', 'Cu'), cap_phai=('Ag⁺', 'Ag'), nhan=True, out='hoa12_quyTacAlpha', tra_bytes=False)` | Hai cặp oxi hoá – khử: dạng oxi hoá ở trên, dạng khử ở dưới; cặp trái E° nhỏ hơn | `hinh_hoa12_ch05.py` | method | — |
| `recon3d(x, y, v)` | Dựng lại (u,v,w) từ vị trí màn (x,y) + độ sâu v đã gán (giữ NGUYÊN vị trí màn → layout bài cũ 0 lệch). | `hinh_netkhuat.py` | method | — |
| `render_tikz_doc(tex_full, out, tra_bytes=False, dpi=200)` | Biên dịch MỘT tài liệu TikZ standalone ĐẦY ĐỦ (documentclass→end) → PNG | `hinh_core.py` | method | — |
| `so_do_cay(goc='O', cap1=None, cap2=None, out='so_do_cay', tra_bytes=False, scale=1.0, dx=2.4, dy=2.3)` | SƠ ĐỒ HÌNH CÂY xác suất (tikz) — chuẩn SGK (gốc trên, nhánh tỏa xuống) | `hinh_xacsuat.py` | method | — |
| `so_do_cay_dem(goc, con, out='so_do_cay_dem', tra_bytes=False, scale=1.0, dx=2.2, dy=2.0, dem_la=False)` | Sơ đồ hình cây ĐẾM (quy tắc cộng/nhân): gốc→nhánh→lá, nhãn cụm từ tiếng Việt, đa tầng & lệch độ sâu; dem_la=True tự đánh số lá | `hinh_ds10_ch08.py` | method | — |
| `so_do_chuyen_hoa(nut, canh=None, kieu='chuoi', moi_hang=5, khung=False, out='hoa11_sodo', tra_bytes=False, hoi_luu=None)` | Sơ đồ chuyển hoá / phản ứng: nút là chất (công thức tự in chỉ số: 'CH3COOH', 'C2H5OH'), mũi tên mang điều kiện phía trên/dưới | `hinh_hoa11_chung.py` | method | — |
| `so_do_dieu_che_khi(buoc, khi=None, out='hoa10_dieuChe', tra_bytes=False)` | Sơ đồ thí nghiệm khí ghép từ KHỐI CHUẨN, xếp trái → phải, máy tự nối ống dẫn | `hinh_hoa10_ch07.py` | method | — |
| `so_do_ham_hop(nhan_g='g', nhan_f='f', nhan_x='x', nhan_u='u=g(x)', nhan_y='y=f(u)', nhan_hop='y=f(g(x))', out='ham_hop', tra_bytes=False, scale=1.0)` | SƠ ĐỒ HÀM SỐ HỢP (H9.8, B32) | `hinh_ds11_giaitich.py` | method | — |
| `so_do_hinh(diem, canh=None, canh_dut=None, goc_vuong=None, nhan_canh=None, nhan_diem=None, nua_tron=None, duong_tron=None, nhan_tong=None, diem_cham=None, out='sodohinh', tra_bytes=False, scale=1.0)` | SƠ ĐỒ HÌNH HỌC PHẲNG (tikz) — bài mô hình hóa (tam giác vuông, tứ giác, nửa tròn+HCN...) | `hinh_ds10_ch06.py` | method | — |
| `so_do_lien_ket(trai, phai=None, kieu='cht', mui_ten_e=True, ba_dang=False, vong_tron=False, out='hoa10_soDoLK', tra_bytes=False)` | Sơ đồ hình thành liên kết, một dòng: nguyên tử (chấm e hoá trị) + … → sản phẩm | `hinh_hoa10_ch03.py` | method | — |
| `so_do_ung_dung(tam, nhanh, mui_ten=False, out='hoa11_ungdung', tra_bytes=False)` | Sơ đồ toả "ứng dụng / vai trò": ô tâm (tam) + 2–8 ô nhánh xếp quanh, chữ tiếng Việt in thẳng (tự xuống dòng trong ô), công thức tự in chỉ số | `hinh_hoa11_chung.py` | method | — |
| `so_sanh_hcl_acetic(out='hoa8_sosanh', tra_bytes=False)` | So sánh tốc độ sinh CO2: đá vôi + HCl (a) vs đá vôi + CH3COOH (b), dẫn vào Ca(OH)2 (gốc Hình 27.1 SBT, B27 — câu 27.16). | `hinh_hoa_ch08.py` | method | — |
| `tam_giac_toa_do(a=2.0, ten_O='O', ten_A='A', ten_B='B', ten_H='H', nhan_h='h', hien_duong_cao=True, out='tamgiac_td', tra_bytes=False, scale=1.0)` | TAM GIÁC VUÔNG OAB TRÊN HỆ Oxy (H5.5) | `hinh_ds11_giaitich.py` | method | — |
| `thang_ph(danh_dau=None, vung=True, mau=True, moc_H=False, out='hoa11_thangPH', tra_bytes=False)` | Thang pH 0–14 dạng dải ô (màu chỉ thị vạn năng nếu mau=True, xám nếu False) | `hinh_hoa11_thi_nghiem.py` | method | — |
| `thi_nghiem_binh_khi(mau_khi, kieu_gia, nhan_khi=None, nhan_mau=None, nhan_sp=None, mau_sp=None, out='hoa6_binhkhi', tra_bytes=False)` | Kim loại cháy trong BÌNH KHÍ (sơ đồ thí nghiệm tác dụng với phi kim) | `hinh_hoa_ch06.py` | method | — |
| `thi_nghiem_dan_nhiet(out='hoa6_nhiet', tra_bytes=False)` | Hai bát: 'HOT' (nước nóng ~90C) và 'ICE' (nước đá); mỗi bát cắm 4 thìa (kim loại / nhựa / gỗ / sứ) | `hinh_hoa_ch06.py` | method | — |
| `thi_nghiem_day_hoat_dong(ten, out=None, tra_bytes=False)` | Gọi NHANH thí nghiệm dãy hoạt động hoá học B19 theo TÊN: 'Fe_HCl' (đinh sắt + dd HCl, sủi bọt) · 'Cu_AgNO3' (dây đồng lò xo + dd AgNO3, bạc xám bám, d | `hinh_hoa_ch06.py` | method | — |
| `thi_nghiem_la_vang(out='hoa10_lavang', tra_bytes=False)` | Bố trí TN Rutherford: hộp nguồn α (phải) bắn chùm tia qua KHE HỞ của màn huỳnh quang hình trụ tới lá vàng ở tâm; sau lá: ĐA SỐ đi thẳng, MỘT SỐ lệch,  | `hinh_hoa10_ch01.py` | method | — |
| `thiet_dien(*dinh, mau='cyan!16', net='lien', mau_vien=None)` | Tô + viền đa giác THIẾT DIỆN theo các đỉnh (tên) đã đặt | `hinh_hh11_ch04.py` | method | — |
| `thung_dien_phan_Al2O3(nhan=True, out='hoa12_dienPhanAl2O3', tra_bytes=False)` | Thùng điện phân aluminium oxide nóng chảy (SGK Hình 16.4): vỏ thép lót than chì (cathode — đáy và thành), các khối anode than chì treo nhúng vào lớp ' | `hinh_hoa12_ch05.py` | method | — |
| `thuy_phan_tinh_bot(out='hoa9_thuyphan', tra_bytes=False)` | Thuỷ phân tinh bột: 2 ống nghiệm (1 có HCl, 2 không) trong cốc nước sôi (TN2 B30, mục II). | `hinh_hoa_ch09.py` | method | — |
| `tia_so_vi_tri(ten_truc='s', xP=3.0, xQ=7.0, L=9.0, nhan_P='Vị trí tại $t_0$', nhan_Q='Vị trí tại $t$', nhan_doan='$s(t)-s(t_0)$', out='tia_vitri', tra_bytes=False, scale=1.0)` | TIA SỐ VỊ TRÍ VẬT (H9.2 — minh họa quãng đường đi được từ t0 đến t) | `hinh_ds11_giaitich.py` | method | — |
| `tiep_xuc_phan_tu(kieu='pentane', out='hoa10_tiepXuc', tra_bytes=False)` | Tương tác van der Waals phụ thuộc diện tích tiếp xúc | `hinh_hoa10_ch03.py` | method | — |
| `tinh_the_nacl(kieu='rong', nhan_ion=True, out='hoa10_NaCl', tra_bytes=False)` | Mạng tinh thể NaCl 3×3×3 nút, ion Na+ (nhỏ, cam) và Cl− (lớn, lục) XEN KẼ theo cả 3 chiều (mỗi ion có 6 ion trái dấu gần nhất) | `hinh_hoa10_ch03.py` | method | — |
| `tinh_the_sulfur(dang='ca_hai', ghi_ten=True, out='hoa11_tinhTheS', tra_bytes=False)` | 40t | `hinh_hoa11_ch02.py` | method | — |
| `to_mien(ham, a, b, ham2=None, nhan_ham=None, nhan_ham2=None, xmin=-1.0, xmax=5.0, ymin=-1.0, ymax=6.0, mau='blue', mau2='red!70!black', mau_to='blue!12', nhan_can=('a', 'b'), hien_can=True, nhan_mien=None, nhan_mien_xy=None, nhan_pos=0.55, xtick=None, xticklabels=None, ytick=None, yticklabels=None, samples=200, width=8.0, height=7.0, out='tomien', tra_bytes=False, scale=1.0)` | TÔ MIỀN DIỆN TÍCH tích phân (pgfplots) — chuẩn SGK Giải tích 12 (Bài 12 hình thang cong · Bài 13 diện tích) | `hinh_ds12_giaitich.py` | method | — |
| `trang_bac(out='hoa9_trangbac', tra_bytes=False)` | Phản ứng tráng bạc của glucose: ống nghiệm trong cốc nước nóng, thành ống tráng lớp bạc (gốc TN B29, mục II.2a). | `hinh_hoa_ch09.py` | method | — |
| `trong_tam(ten, *dinh, nhan='right', moc=True, mau=None)` | Đặt TRỌNG TÂM của các đỉnh đã có (trung bình toạ độ — chiếu affine nên trùng trọng tâm hình học) | `hinh_hh12_ch02.py` | method | — |
| `truc_so_delta_chi(out='hoa10_trucDelta', tra_bytes=False)` | Trục hiệu độ âm điện Δχ với hai mốc 0,4 và 1,7 (quy ước SGK) chia 3 vùng ①②③ — xem .CHU_GIAI | `hinh_hoa10_ch03.py` | method | — |
| `truc_so_oxi_hoa(nguyen_to, moc, nhan=None, vung=False, chia='gia_tri', out='hoa11_trucOXH', tra_bytes=False)` | Trục số oxi hoá ngang | `hinh_hoa11_ch02.py` | method | — |
| `truc_so_tap_hop(cac_khoang, out='truc_tap', tra_bytes=False, chuThich=None)` | TRỤC SỐ biểu diễn tập con của R: khoảng/đoạn/nửa khoảng/tia (giấu toạ độ vẽ) | `hinh_tap_hop.py` | method | — |
| `trung_diem(M, A, B, mau=None)` | M = TRUNG ĐIỂM đoạn AB | `hinh_hh12_ch02.py` | method | — |
| `tu_dien(nhan='ABCD', dinh_tren=None, canh=3.0, goc_o=(0.0, 0.0), hien_nhan=True, net_khuat=False)` | TỨ DIỆN phối cảnh chuẩn — 4 đỉnh, 6 cạnh (1 cạnh đáy sau KHUẤT nét đứt) | `hinh_hh12_ch02.py` | method | — |
| `tu_dien(nhan='ABCD', dinh_tren=None, canh=3.0, goc_o=(0.0, 0.0), hien_nhan=True, net_khuat=True)` | TỨ DIỆN phối cảnh chuẩn — 4 đỉnh, 6 cạnh (1 cạnh đáy sau KHUẤT nét đứt) | `hinh_hh11_ch04.py` | method | — |
| `vat_phong_dung(nhan_v0='$\\vec{v}_0$', nhan_h='h', ten_O='O', H=3.0, out='vat_phong', tra_bytes=False, scale=1.0)` | SƠ ĐỒ VẬT PHÓNG THẲNG ĐỨNG (H9.7, B32 mở đầu) | `hinh_ds11_giaitich.py` | method | — |
| `vong_benzene(nhom_the=None, vong_tron=False, danh_so=False, ctpt=None, ten=None, out='hoa11_benzene', tra_bytes=False)` | Vòng benzene + nhóm thế theo VỊ TRÍ SGK (1 ở đỉnh trên, đánh số theo chiều kim đồng hồ) | `hinh_hoa11_chung.py` | method | — |
| `vong_duong(chat='glucose', dang='alpha', danh_so=True, to_do_hemiacetal=True, chu_thich_nhom=True, the_C1=None, ten=None, out='hoa12_vongDuong', tra_bytes=False)` | Một phân tử glucose/fructose kiểu SGK (công thức khung) | `hinh_hoa12_ch02.py` | method | — |
| `vong_ngung_tu(chat, ctpt=None, ten=None, out='hoa11_vongNT', tra_bytes=False)` | Công thức khung chất có VÒNG NGƯNG TỤ / VÒNG CẦU mà cong_thuc_khung chưa bố trí được | `hinh_hoa11_chung.py` | method | — |
| `xen_phu_orbital(kieu='s-p', nhan=True, out='hoa10_xenPhu', tra_bytes=False)` | Sự xen phủ orbital: AO + AO → vùng xen phủ | `hinh_hoa10_ch03.py` | method | — |
| `xi_lanh_nen_khi(out='hoa10_xilanh', tra_bytes=False)` | Hai xi lanh cạnh nhau: trái — pít-tông cao, phân tử khí thưa; phải — pít-tông bị đẩy xuống (mũi tên lực), CÙNG số phân tử dồn trong thể tích nhỏ hơn ⇒ | `hinh_hoa10_ch06.py` | method | — |
| `xoan_amylose_iodine(so_vong=4, nhan=True, out='hoa12_xoanIod', tra_bytes=False)` | Mô hình xoắn amylose (dải xanh lam) bao chuỗi phân tử iodine (đỏ) dọc trục — SGK Hình 6.1 | `hinh_hoa12_ch02.py` | method | — |

## Đa giác  · 24 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `chu_so_7doan(so, x0=0.0, y0=0.0, rong=1.0, cao=2.0, mau=None, rong_net='dam')` | CHỮ SỐ kiểu 7-ĐOẠN (0..9) — cho bài TÂM đối xứng (lật nửa vòng 6↔9, giữ 0/1/2/5/8) | `hinh_dagiac.py` | method | — |
| `da_giac_canh_goc(ten, canh, goc, goc_o=(0.0, 0.0), huong_dau=0.0, chieu=-1, khep=False, nhan_canh=None, danh_dau_goc=True)` | ĐƯỜNG GẤP KHÚC / ĐA GIÁC dựng theo chuỗi CẠNH + GÓC TRONG (đi quanh chu vi) | `hinh_dagiac.py` | method | — |
| `da_giac_deu(*ten, canh=2.0, xoay=0, to=None)` | Đa giác đều n cạnh (n = số tên truyền vào ≥ 3), đỉnh theo chiều kim đồng hồ, một cạnh nằm ngang phía trên khi xoay=0 | `hinh_dagiac.py` | method | — |
| `da_giac_vuong(ten, buoc, nhan='below right', cham=True, goc_o=(0.0, 0.0))` | Đa giác mọi cạnh song song trục (góc vuông) — hình chữ L, bậc thang, mặt bằng | `hinh_dagiac.py` | method | — |
| `diem_doi_xung_qua_trung_truc(new, P, A, B, nhan='above', mau=None)` | Đặt 'new' = ẢNH của P qua ĐƯỜNG TRUNG TRỰC của đoạn AB (phản chiếu biến A↔B) | `hinh_dagiac.py` | method | — |
| `diem_doi_xung_tam(new, P, O, nhan='below', mau=None)` | Đặt điểm 'new' = ẢNH của P qua TÂM ĐỐI XỨNG O (phép đối xứng tâm) — new = 2·O − P, tức O là TRUNG ĐIỂM của đoạn P–new | `hinh_dagiac.py` | method | — |
| `diem_doi_xung_truc(new, P, A, B, nhan='above right', mau=None)` | Đặt điểm 'new' = ẢNH của điểm P qua TRỤC (đường thẳng) AB — phản chiếu | `hinh_dagiac.py` | method | — |
| `hinh_thang(A, B, Cc, D, day_tren=3.0, day_duoi=5.0, cao=2.5, lech=0.8)` | Hình THANG thường: A,B = đáy trên (day_tren); D,C = đáy dưới (day_duoi); AB ∥ DC (PHANH song_song) | `hinh_dagiac.py` | generator | — |
| `hinh_thang_can(A, B, Cc, D, day_nho=3.0, day_lon=5.0, cao=2.5, cheo=False)` | Hình thang cân đối xứng qua trục dọc: A,B = đáy nhỏ (trên); D,C = đáy lớn (dưới) | `hinh_dagiac.py` | generator | — |
| `hinh_thoi(A, B, Cc, D, a=4, b=3, cheo=True, tam='O')` | Hình thoi "kim cương" dựng theo 2 nửa chéo NGUYÊN ô → tâm + 4 đỉnh rơi NÚT lưới | `hinh_dagiac.py` | generator | — |
| `hinh_vuong(M, N, P_, Q, canh=4, goc_o=(0.0, 0.0), cham=True)` | Hình VUÔNG: M dưới-trái, N trên-trái, P trên-phải, Q dưới-phải | `hinh_dagiac.py` | generator | — |
| `la_ban(goc_O='O', huong=None, dai=3.0, scale=1.0, out='la_ban', tra_bytes=False, chuThich=None)` | LA BÀN định hướng hàng hải — trục N–S (dọc) & W–E (ngang) giao tại O, nhãn 4 phương; mỗi 'tia hướng' theo quy ước Sα°E / Nα°W… + cung góc α với trục m | `hinh_dagiac.py` | method | — |
| `lat_kin_luc_giac(tam='O', canh=1.6, so_hinh=3, xoay=0)` | LÁT KÍN tổ ong: so_hinh lục giác đều cạnh 'canh' ghép khít quanh MỘT điểm chung 'tam' (mỗi góc trong 120° tại tâm; so_hinh × 120° phủ quanh tâm — với  | `hinh_dagiac.py` | method | — |
| `luc_giac_deu(A, B, Cc, D, E, F, canh=2.0, xoay=0, cheo=None, tam=None)` | Lục giác đều 6 đỉnh, thứ tự A→B→C→D→E→F theo chiều kim đồng hồ | `hinh_dagiac.py` | method | — |
| `ngoi_sao(tam, so_canh=5, ban_kinh=2.0, xoay=90, ti_le_trong=None, to=None, nhan=None, cham_tam=False)` | NGÔI SAO so_canh cánh (mặc định 5 — cờ VN/Quốc kỳ; dùng cả 4/6/8 cánh cho Chương V) | `hinh_dagiac.py` | method | — |
| `phoi_canh(O, bo_diem, k, noi_canh=None, net_tia='dut', mau_tia=None, nhan_O='below left', kin=False, to_nguon=None, to_anh=None)` | HÌNH PHỐI CẢNH / VỊ TỰ tâm O tỉ số k (Bài 37 — hình đồng dạng phối cảnh) | `hinh_dagiac.py` | method | — |
| `so_do_tu_duy(trung_tam, nhanh, mau='blue', scale=1.0, out='so_do_tu_duy', tra_bytes=False)` | SƠ ĐỒ TƯ DUY KẺ KHUNG (hộp chữ nhật phân cấp, nối đường) — mục ② TỔNG KẾT / ÔN TẬP CHƯƠNG | `hinh_dagiac.py` | method | — |
| `tam_giac(A, B, Cc, noi=True, goc_o=(0.0, 0.0))` | Tam giác 3 đỉnh (không thẳng hàng) | `hinh_dagiac.py` | method | — |
| `tam_giac_can(A, B, Cc, canh_ben=3.0, day=2.4, danh_dau=True, goc_o=(0.0, 0.0))` | Tam giác CÂN tại đỉnh A (A đỉnh trên; B–C đáy nằm ngang, B trái–C phải) | `hinh_dagiac.py` | method | — |
| `tam_giac_canh(A, B, Cc, AB, BC, CA, goc_o=(0.0, 0.0))` | Tam giác ABC dựng từ 3 CẠNH cho sẵn (SSS): |AB|, |BC|, |CA| (đơn vị bất kỳ, giữ ĐÚNG TỈ LỆ) | `hinh_dagiac.py` | method | — |
| `tam_giac_deu(A, B, Cc, canh=3.0, xoay=0, goc_o=(0.0, 0.0))` | Tam giác ĐỀU 3 đỉnh: B dưới-trái, C dưới-phải, A đỉnh trên | `hinh_dagiac.py` | method | — |
| `tam_giac_goc(A, B, Cc, goc_B, goc_C, day=4.0, goc_o=(0.0, 0.0), an_nhan=False)` | Tam giác ABC với GÓC cho sẵn: góc tại B = goc_B, góc tại C = goc_C (góc A tự = 180 − goc_B − goc_C) | `hinh_dagiac.py` | method | — |
| `tu_giac(A, B, Cc, D, loai=None)` | Tứ giác 4 đỉnh lồi, chiều kim đồng hồ | `hinh_dagiac.py` | method | — |
| `tu_giac_goc(A, B, Cc, D, goc_A, goc_B, goc_C, ab=4.0, bc=3.0, chieu=-1, goc_o=(0.0, 0.0), danh_dau_goc=False)` | Tứ giác LỒI ABCD biết GÓC TRONG tại A, B, C (góc D tự = 360 − tổng) | `hinh_dagiac.py` | method | — |

## Số & Đại số (tia số/trục số/toạ độ/diện tích đại số)  · 2 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `dung_can_hai(canh=2, nhan_diem='A', nhan_can=None)` | DỰNG √2 TRÊN TRỤC SỐ bằng compa — SGK Toán 7 Hình 2.3 (2 panel a/b) | `hinh_daiso.py` | method | L6→9→THPT |
| `hinhDienTichDaiSo(kieu='catghep', nhan=None, chuThich=None, out='dientich_daiso', tra_bytes=False)` | HÌNH DIỆN TÍCH đại số (nhãn BIẾN, giấu toạ độ) | `hinh_daiso.py` | generator | L6→9→THPT |

## Đối xứng  · 2 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `tam_doi_xung(O, *cap_doi_dinh, nhan='O', ve_cheo=True, net='dut')` | TÂM ĐỐI XỨNG O = giao các đường chéo (chấm + nhãn O) | `hinh_doixung.py` | method | — |
| `truc_doi_xung(diem1, diem2, nhan=None, net='dut')` | TRỤC ĐỐI XỨNG: đường thẳng NÉT ĐỨT màu ĐEN, tự kéo dài đều ~15% ra ngoài mỗi đầu (thò ra như SGK) | `hinh_doixung.py` | method | — |

## Góc & đường thẳng  · 2 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `cat_tuyen_2duong(a='a', b='b', c='c', A='A', B='B', song_song=True, xoay_ab=8, xoay_c=108, khoang=1.9, danh_so=True, nhan_dinh=True, danh_dau_ss=False, rut_c_tren=0.5, dai=2.2)` | Cát tuyến c cắt đường a (trên) tại A và đường b (dưới) tại B | `hinh_gocdt.py` | method | — |
| `hai_duong_cat_4goc(ten1='xx′', ten2='yy′', O='O', xoay1=10, xoay2=105, danh_so=True, nhan_dinh=True, prefix='', dai=2.2)` | Hai đường thẳng ten1, ten2 cắt nhau tại đỉnh O | `hinh_gocdt.py` | method | — |

## Hoá học  · 8 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `hop_hat(items, nhan=None, out='hoa2_hop', tra_bytes=False)` | Hộp chữ nhật chứa 'hạt' trừu tượng để phân loại đơn/hợp chất/hỗn hợp | `hinh_hoa_ch02.py` | method | — |
| `lien_ket_cht(cong_thuc, out='hoa2_cht', tra_bytes=False)` | Sơ đồ liên kết cộng hoá trị (dùng chung cặp electron): H2,Cl2,N2,O2,HCl,H2O | `hinh_hoa_ch02.py` | method | — |
| `lien_ket_ion(cho_Z, cho_ch, cho_ten, nhan_Z, nhan_ch, nhan_ten, so_e, ion_duong, ion_am, out='hoa2_ion', tra_bytes=False)` | Sơ đồ: nguyên tử KIM LOẠI (cho) nhường so_e electron cho nguyên tử PHI KIM (nhan) → ion dương + ion âm | `hinh_hoa_ch02.py` | method | — |
| `mo_hinh_hanh_tinh(out='hoa_hanhtinh', tra_bytes=False)` | Mô hình hành tinh Rutherford: hạt nhân dương ở tâm, electron trên NHIỀU quỹ đạo elip nghiêng | `hinh_hoa_ch01.py` | method | — |
| `mo_hinh_hat(loai, nguyen_to=None, cong_thuc=None, ion_duong=None, ion_am=None, out='hoa2_hat', tra_bytes=False)` | Mô hình HẠT của một mẫu chất | `hinh_hoa_ch02.py` | method | — |
| `nguyen_tu_bo(Z, cau_hinh, nhan=None, hien_e=True, out='hoa_ntbo', tra_bytes=False)` | Mô hình Bohr: hạt nhân tâm ghi +Z; vòng đồng tâm = số lớp trong cau_hinh; e là chấm phân bố đều trên mỗi vòng (từ trong ra ngoài) | `hinh_hoa_ch01.py` | method | — |
| `nguyen_tu_hat_nhan(so_p, so_n, cau_hinh_vo, nhan=None, out='hoa_nthn', tra_bytes=False)` | Mô hình chi tiết: hạt nhân vẽ RÕ các quả cầu proton (màu p) + neutron (màu n) + vỏ electron (chấm màu e) trên vòng theo cau_hinh_vo | `hinh_hoa_ch01.py` | method | — |
| `phan_tu(cong_thuc, out='hoa2_pt', tra_bytes=False)` | Mô hình quả cầu-que của 1 phân tử (lớp 7): H2,Cl2,O2,N2,HCl,CO2,H2O,CH4,NH3 | `hinh_hoa_ch02.py` | method | — |

## Khối / không gian  · 11 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `khai_trien_chop(loai, a, b, nhan=None, nhan_canh_ben=None, goc_o=(0.0, 0.0), ten='KC')` | KHAI TRIỂN (net) HÌNH CHÓP ĐỀU — đáy đa giác đều ở GIỮA + các mặt bên là tam giác cân GẤP RA NGOÀI mỗi cạnh đáy (H10.4·10.14·10.20·10.26·10.39 · SBT 1 | `hinh_khoihop.py` | method | — |
| `khai_trien_hop(dai, rong, cao, nhan=None, so_mat=False, goc_o=(0.0, 0.0), ten='KT')` | KHAI TRIỂN (net) HÌNH HỘP CHỮ NHẬT dạng CHỮ THẬP (H10.4 · H10.6): 4 mặt bên thành DẢI ngang (rộng dai·rong·dai·rong, cao=cao) + mặt TRÊN & DƯỚI gắn và | `hinh_khoihop.py` | method | — |
| `khai_trien_lang_tru(day, cao, nhan_cao=None, so_mat=False, goc_o=(0.0, 0.0), ten='KL')` | KHAI TRIỂN (net) LĂNG TRỤ ĐỨNG đáy đa giác (H10.22 · H10.24 · H10.32): DẢI n mặt bên hình chữ nhật (rộng = độ dài từng CẠNH ĐÁY, cao = chiều cao lăng  | `hinh_khoihop.py` | method | — |
| `khoiLapPhuongKhoetGoc(canhLon='2x+3', canhCon='x+1', chuThich=None, out='khoi_khoet_goc', tra_bytes=False, S=4.0, a=1.6)` | KHỐI LẬP PHƯƠNG cạnh 'canhLon' khoét 1 khối lập phương cạnh 'canhCon' ở góc TRÊN-TRƯỚC-PHẢI (phối cảnh xiên cavalier) | `hinh_khoihop.py` | method | — |
| `khoi_ghep_lapphuong(danh_sach_o, goc_o=(0.0, 0.0), ten='GL')` | KHỐI GHÉP từ các LẬP PHƯƠNG ĐƠN VỊ đặt theo Ô NGUYÊN (x,y,z) — gốc (0,0,0) (H10.11 bài 10.1 đếm khối · H10.18 khay đá) | `hinh_khoihop.py` | method | — |
| `khoi_hop_chia_o(dai, rong, cao, o_roi=True, nhan_donvi='1 dm', goc_o=(0.0, 0.0), ten='CO')` | KHỐI HỘP CHỮ NHẬT chia dai×rong×cao Ô ĐƠN VỊ (H10.8 — giới thiệu thể tích: hộp 5×2×4) | `hinh_khoihop.py` | method | — |
| `khoi_hop_chu_nhat(dai, rong, cao, nhan=None, to_day=False, nhan_day=None, an_nap=False, goc_o=(0.0, 0.0), ten='K')` | KHỐI HỘP CHỮ NHẬT phối cảnh xiên (cạnh khuất nét đứt) — chuẩn SGK | `hinh_khoihop.py` | method | — |
| `khoi_hop_ghep(danh_sach_khoi, goc_o=(0.0, 0.0), ten='HG')` | KHỐI GHÉP từ nhiều HỘP CHỮ NHẬT kích thước TỰ DO (H10.35 — 2 lăng trụ ghép hình chữ L) | `hinh_khoihop.py` | method | — |
| `khoi_lap_phuong_chia_o(n, o_roi=True, nhan_donvi='1 dm', goc_o=(0.0, 0.0), ten='CO')` | KHỐI LẬP PHƯƠNG chia n×n×n Ô ĐƠN VỊ (trường hợp riêng của khoi_hop_chia_o, dai=rong=cao=n). | `hinh_khoihop.py` | method | — |
| `lang_tru_dung(day, cao, huong='ngang', sau='phai', nhan_canh_ben=None, ten_dinh=None, chu_thich=None, to_day=False, goc_o=(0.0, 0.0), ten='L')` | LĂNG TRỤ ĐỨNG đáy ĐA GIÁC bất kỳ — phối cảnh xiên, NÉT KHUẤT tự tính theo che | `hinh_khoihop.py` | method | — |
| `net_hop_cat_goc(dai, rong, canh_goc, nhan=None, to_goc=True, goc_o=(0.0, 0.0), ten='N')` | NET (khai triển 2D) miếng bìa chữ nhật CẮT 4 GÓC hình vuông → gấp thành hộp | `hinh_khoihop.py` | method | — |

## Toạ độ & trục số (DÙNG CHUNG)  · 8 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `hinhMatPhangToaDo(xRange=(-5, 5), yRange=(-5, 5), buoc=1, luoi=True, duongThang=None, diem=None, vecto=None, chuThich=None, cungGoc=None, chanVuongGoc=None, duongTron=None, tiepTuyen=None, doan=None, elip=None, hypebol=None, parabol=None, scale=0.72, out='mp_toado', tra_bytes=False)` | MẶT PHẲNG TOẠ ĐỘ Oxy — trục có mũi tên + nhãn O,x,y; lưới mờ tuỳ chọn; đồ thị ĐƯỜNG THẲNG (theo phương trình / 2 điểm) + ĐIỂM có nhãn + đường gióng né | `hinh_toado.py` | generator | L6→9→THPT |
| `kim_tu_thap(hang, o_canh=0.95)` | KIM TỰ THÁP SỐ (2D) — tháp ô vuông, ô trên gối lệch nửa ô giữa 2 ô dưới | `hinh_toado.py` | method | L6→9→THPT |
| `nhiet_ke_cot(cot, thang=(-20, 50), buoc=10, don_vi='°C', hien_muc_so=False)` | NHIET KE COT — nhieu thang do DUNG canh nhau, doc muc thuy ngan | `hinh_toado.py` | method | L6→9→THPT |
| `tia_diem(*args, **kwargs)` | [Đại số] sơ đồ điểm trên đường thẳng — NỀN SẠCH (base hinh_coban mặc định có lưới). | `hinh_toado.py` | method | L6→9→THPT |
| `tia_so(gia_tri_max=None, buoc=1, diem=None, hien_nhan_diem=True, moc_nhan=None, ti_le=True, mui_ten=True, goc_ten='O', nhay=None)` | TIA SỐ tự nhiên — gốc bên trái, mũi tên sang phải; vạch chia + nhãn số + điểm đánh dấu | `hinh_toado.py` | method | L6→9→THPT |
| `truc_do_chinh_xac(trai, phai, a, do_chinh_xac=None, nhan_a='a')` | TRỤC SỐ 'ĐỘ CHÍNH XÁC LÀM TRÒN' — đoạn cục bộ [trai; phai] (KHÔNG cần gốc 0) | `hinh_toado.py` | method | L6→9→THPT |
| `truc_doan_doc_diem(trai, phai, chia=10, diem=None, hien_nhan_diem=False, moc_nhan=None)` | TRỤC SỐ ĐOẠN PHÓNG TO để ĐỌC ĐIỂM — biên THẬP PHÂN, chia nhỏ, kéo rộng | `hinh_toado.py` | method | L6→9→THPT |
| `truc_so_huu_ti(tu=-1, den=4, chia=1, diem=None, hien_nhan_diem=True, moc_nhan=None, mui_ten_am=False, goc_ten='0', khoang_to=None, vach_dut=None, mui_ten_dc=None, ti_le=True)` | TRỤC SỐ biểu diễn số hữu tỉ — gốc O ở giá trị 0, có phần âm & dương | `hinh_toado.py` | method | L6→9→THPT |

## Đường tròn (dựng)  · 19 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `cung(tam, goc_dau, goc_cuoi, mau='red', net='lien', ban_kinh=None)` | CUNG của đường tròn tâm 'tam', quét từ 'goc_dau' đến 'goc_cuoi' (độ, góc ở tâm) | `hinh_tron_ve.py` | method | — |
| `cung_qua(tam, qua, ban_kinh=None, mo=28, mau='black', net='dut')` | Vẽ CUNG NGẮN của đường tròn tâm 'tam' ĐI QUA điểm 'qua' — đánh dấu chỗ giao compa, KHÔNG vẽ trọn đường tròn | `hinh_tron_ve.py` | method | — |
| `diem_ban_kinh(ten, tam, goc, ban_kinh, nhan='above right', mau=None, hien=True)` | Điểm 'ten' cách tâm 'tam' đúng 'ban_kinh' (đơn vị vẽ) theo hướng 'goc' (độ, ngược chiều kim từ ngang) — KHÔNG tọa độ | `hinh_tron_ve.py` | method | — |
| `diem_tren_tron(ten, tam, goc_o_tam, nhan='above right', mau=None)` | Điểm 'ten' NẰM TRÊN đường tròn tâm 'tam', định vị bằng GÓC Ở TÂM 'goc_o_tam' (độ, đo ngược chiều kim đồng hồ từ hướng ngang) — KHÔNG tọa độ | `hinh_tron_ve.py` | method | — |
| `duong_tron(tam, ban_kinh=2.0, mau=None, net='lien', hien_tam=True)` | ĐƯỜNG TRÒN tâm 'tam', bán kính 'ban_kinh' (đơn vị vẽ) | `hinh_tron_ve.py` | method | — |
| `duong_tron_ngoai_tiep(A, B, C, tam='O', mau=None, net='lien', hien_tam=True, noi_tam=False)` | ĐƯỜNG TRÒN NGOẠI TIẾP tam giác A,B,C (3 đỉnh ĐÃ đặt, không thẳng hàng) | `hinh_tron_ve.py` | method | — |
| `duong_tron_noi_tiep(A, B, C, tam='I', mau=None, net='lien', hien_tam=True, chan_vuong=False)` | ĐƯỜNG TRÒN NỘI TIẾP tam giác A,B,C (3 đỉnh ĐÃ đặt) | `hinh_tron_ve.py` | method | — |
| `duong_tron_qua(tam, qua, mau=None, net='lien', hien_tam=True)` | ĐƯỜNG TRÒN tâm 'tam' đi QUA điểm 'qua' (cả hai ĐÃ đặt) | `hinh_tron_ve.py` | method | — |
| `goc_o_tam(tam, A, B, do=None, danh_dau=True)` | Góc ở tâm chắn bởi 2 bán kính 'tam'A, 'tam'B (A,B đã đặt trên đường tròn) | `hinh_tron_ve.py` | method | — |
| `hai_tiep_tuyen(tam, M, A='A', B='B', mau=None, o_vuong=True, noi_tam=False)` | HAI TIẾP TUYẾN kẻ từ điểm 'M' NẰM NGOÀI đường tròn 'tam': tạo hai tiếp điểm A, B trên đường tròn + vẽ hai đoạn MA, MB | `hinh_tron_ve.py` | method | — |
| `hinh_quat(tam, A, B, mau='cyan!18', vien=True)` | TÔ MÀU HÌNH QUẠT TRÒN giới hạn bởi cung nhỏ AB và hai bán kính (tam)A, (tam)B (A,B đã đặt trên đường tròn) | `hinh_tron_ve.py` | generator | — |
| `kim(R, vi_tri, loai='gio', tam='O')` | Vẽ MỘT kim đồng hồ từ tâm 'tam' ra hướng 'vi_tri' (thang 12 giờ, cho phép LẺ: vd 3.5 = giữa số 3 và 4) | `hinh_tron_ve.py` | method | — |
| `mat_dong_ho(gio=None, phut=0, giay=None, R=2.4, tam='O')` | ĐỒNG HỒ chuẩn HH6 — MỘT hàm ra đồng hồ hoàn chỉnh: vành tròn tâm 'tam' + 12 số (đặt bằng diem_tren_tron, nhãn toả ra ngoài) + tuỳ chọn các kim | `hinh_tron_ve.py` | method | — |
| `nua_duong_tron_don_vi(diem=None, R=3.0, scale=1.0, nhan_ABC=False, chuThich=None, out='nua_dt_don_vi', tra_bytes=False)` | NỬA ĐƯỜNG TRÒN ĐƠN VỊ (định nghĩa GTLG góc 0°–180°, SGK H3.2–3.6) | `hinh_tron_ve.py` | method | — |
| `so_quanh_tam(tam, ban_kinh, danh_sach, goc_dau=90, chieu=-1)` | Rải các nhãn 'danh_sach' ĐỀU quanh tâm 'tam' trên vòng bán kính 'ban_kinh', bắt đầu ở hướng 'goc_dau'° (mặc định 90 = trên đỉnh), bước 'chieu'*360/n ( | `hinh_tron_ve.py` | method | — |
| `tiep_tuyen(tam, tiep_diem, dai=1.7, mau=None, net='lien', o_vuong=False)` | TIẾP TUYẾN của đường tròn 'tam' tại 'tiep_diem' (đã đặt TRÊN đường tròn) — đoạn thẳng qua tiếp điểm, VUÔNG GÓC bán kính, nửa dài 'dai' mỗi phía | `hinh_tron_ve.py` | method | — |
| `tiep_tuyen_chung(tam1, tam2, loai='ngoai', phia=1, mau=None, net='lien', tiep1='T', tiep2='T2', dai=0.7)` | TIẾP TUYẾN CHUNG NGOÀI của hai đường tròn 'tam1','tam2' (đã khai): tạo hai tiếp điểm tiep1∈(tam1), tiep2∈(tam2) + vẽ đường tiếp tuyến qua chúng (kéo d | `hinh_tron_ve.py` | method | — |
| `vanhKhan(R='R', r='r', toVanh=True, chuThich=None, nua=False, out='vanh_khan', tra_bytes=False)` | VÀNH KHĂN — hai đường tròn đồng tâm tâm O; bán kính ngoài R, trong r (r<R), mỗi bán kính có nhãn ĐẶT GIỮA đoạn; vành giữa tô nhạt (toVanh) | `hinh_tron_ve.py` | method | — |
| `vien_phan(tam, A, B, mau='cyan!18', vien=True)` | TÔ MÀU HÌNH VIÊN PHÂN giới hạn bởi dây AB và cung nhỏ AB (A,B trên đường tròn 'tam') | `hinh_tron_ve.py` | method | — |

## Dựng Word (template JS v10.62)  · 91 hàm

| Hàm | Nghĩa | File | Kiểu | Tầng |
|---|---|---|---|---|
| `approxLen(item)` | Ước lượng độ dài hiển thị — dùng để quyết định xếp cột/xuống hàng (công thức Math không có .length nên tính tượng trưng 3 ký tự) | `hieuhoc_template.js` | JS | — |
| `baiTapTaiLop({ soBai, mucDo, deBai, cacCau, thamChieu, loiGiaiND, coHinh, hinhBenTrai, hinhBenPhai, anLoiGiai, dai = false })` | 13. BẢNG ĐÁP ÁN PHẦN I (2 hàng × N cột, N=8 THCS, N=12 THPT) [v9.4] Đáp án Phần I trình bày MỘT DÒNG: "Câu 1 - B; Câu 2 - A; ..." (thay dạng bảng 2 hà | `hieuhoc_template.js` | JS | — |
| `bangDapAnPhanI(dapAnArr)` | 13. BẢNG ĐÁP ÁN PHẦN I (2 hàng × N cột, N=8 THCS, N=12 THPT) [v9.4] Đáp án Phần I trình bày MỘT DÒNG: "Câu 1 - B; Câu 2 - A; ..." (thay dạng bảng 2 hà | `hieuhoc_template.js` | JS | — |
| `bangDungSai(menhDeArr, opts = {})` | 14. BẢNG ĐÚNG/SAI — tỉ lệ CỐ ĐỊNH 80%-10%-10%, nền trắng chữ đen | `hieuhoc_template.js` | JS | — |
| `bangNguonGoc({ soChuong, dsNguon })` | — | `hieuhoc_template.js` | JS | — |
| `bangSoLieu(duLieu, opts = {})` | [28r] 14b. BẢNG SỐ LIỆU TỔNG QUÁT — dữ liệu thực tiễn nhiều cột (dân số, tuổi thọ, hồ, hành tinh, khí hiếm, pizza…) — DS7 dày bảng. GỐC: kho chỉ có bả | `hieuhoc_template.js` | JS | — |
| `canBac(soHang, bacCan = 2)` | — | `hieuhoc_template.js` | JS | — |
| `cauTracNghiem({ soCau, cauHoi, dapAn, thamChieu })` | 13. BẢNG ĐÁP ÁN PHẦN I (2 hàng × N cột, N=8 THCS, N=12 THPT) [v9.4] Đáp án Phần I trình bày MỘT DÒNG: "Câu 1 - B; Câu 2 - A; ..." (thay dạng bảng 2 hà | `hieuhoc_template.js` | JS | — |
| `chiSoDuoi(coSo, chiSo, opts)` | [40g] KÍ HIỆU NGUYÊN TỬ (Hóa) — số khối A TRÊN-TRÁI, số hiệu Z DƯỚI-TRÁI kí hiệu X (OMML m:sPre, như Word "Left subscript-superscript"). Chèn thẳng và | `hieuhoc_template.js` | JS | — |
| `danDungSai(soCau, moTa)` | [28m] DÒNG DẪN Đúng/Sai — nhãn "Câu N." TỰ ĐẬM (khớp nhãn câu template tự sinh ở cauTracNghiem/traLoiNgan/tự luận). GỐC: dòng dẫn Đ/S trước đây dựng T | `hieuhoc_template.js` | JS | — |
| `dangToanDayDu({ saiLamArr, soDang, ghiNhoArr, viDuLoiGiai, loiGiaiND, tenDang, ma, viDuDeBai, viDuCacCau, viDuThamChieu, viDuCoHinh, viDuHinhBenPhai, viDuHinhBenTrai, phanTich, soBai, mucDo, deBai, cacCau, thamChieu })` | Gộp toàn bộ 1 Dạng toán thành 1 lệnh gọi duy nhất — khuyến khích AI Soạn dùng hàm này | `hieuhoc_template.js` | JS | — |
| `doDaiBieuThuc(bieuThuc)` | [33k] Chỉ đạo: vá backlog |a⃗ ± b⃗| (mảng A5 luyện thi _LT). Độ dài của BIỂU THỨC vectơ bất kỳ (nhiều vectơ + toán tử), KHÁC doDaiVecto(1 tên). doDaiB | `hieuhoc_template.js` | JS | — |
| `doDaiVecto(ten)` | [33k] Chỉ đạo: vá backlog |a⃗ ± b⃗| (mảng A5 luyện thi _LT). Độ dài của BIỂU THỨC vectơ bất kỳ (nhiều vectơ + toán tử), KHÁC doDaiVecto(1 tên). doDaiB | `hieuhoc_template.js` | JS | — |
| `footerTPC()` | Footer riêng cho tờ phân chương (khác footer file bài học — không số trang) | `hieuhoc_template.js` | JS | — |
| `ghiChuGiangDay({ dsLopBai } = {})` | — | `hieuhoc_template.js` | JS | — |
| `ghiNhoNhanh(dongArr, opts = {})` | — | `hieuhoc_template.js` | JS | — |
| `gioiHan(duoi, than)` | [33b] TOÁN TỬ GTLN–GTNN: min/max với CHỈ SỐ DƯỚI (limLow) — chuẩn SGK $\min\limits_{D} f(x)$. Mirror gioiHan nhưng tên toán tử truyền vào (ten='min'|' | `hieuhoc_template.js` | JS | — |
| `hangHinh(items, { caoCm = 3.2, _tuLuoi = false } = {})` | 22a2. HÀNG NHIỀU HÌNH (mục ② lý thuyết) — [v10.4] HP Điều 18.1 (sửa 12/08): 2–3 hình NHỎ liên quan xếp 1 hàng, cả cụm căn giữa. `hangHinh`: 1 hàng ≤3  | `hieuhoc_template.js` | JS | — |
| `hePhuongTrinh(danhSachPT)` | [31q] TUYỂN NGHIỆM — ngoặc vuông "[" (HOẶC) cho nghiệm phương trình LG Mirror hePhuongTrinh nhưng begChr="[" (tuyển: x=... HOẶC x=...). KHÁC hệ "{" (đ | `hieuhoc_template.js` | JS | — |
| `headerDeKiemTra({ tenDe, phut })` | 16. HEADER ĐỀ KIỂM TRA (tên đề + thời gian + bảng Họ tên/Điểm/NX) | `hieuhoc_template.js` | JS | — |
| `headerFooterBaiHoc({ soBai, tenBai, lop })` | header/footer trang Word cho ĐỀ KIỂM TRA — ĐÚNG MẪU headerFooterBaiHoc, KHÔNG làm khác. Chỉ thay định danh: "Bài n. Tên | Lớp" → tên đề (dạng thường,  | `hieuhoc_template.js` | JS | — |
| `headerFooterDeKT({ tenDe })` | header/footer trang Word cho ĐỀ KIỂM TRA — ĐÚNG MẪU headerFooterBaiHoc, KHÔNG làm khác. Chỉ thay định danh: "Bài n. Tên | Lớp" → tên đề (dạng thường,  | `hieuhoc_template.js` | JS | — |
| `headerRong()` | Header rỗng — dùng để NGẮT KẾ THỪA header khi tạo section riêng cho Trang cuối chương (OOXML mặc định section sau kế thừa header/footer section trước  | `hieuhoc_template.js` | JS | — |
| `hinhIcon(tenIcon, opts = {})` | — | `hieuhoc_template.js` | JS | — |
| `hinhIconHang(danhSachTen, opts = {})` | — | `hieuhoc_template.js` | JS | — |
| `hinhVe({ imageBuffer, rongCm = 8, tiLeGoc, chuThich })` | 22a2. HÀNG NHIỀU HÌNH (mục ② lý thuyết) — [v10.4] HP Điều 18.1 (sửa 12/08): 2–3 hình NHỎ liên quan xếp 1 hàng, cả cụm căn giữa. `hangHinh`: 1 hàng ≤3  | `hieuhoc_template.js` | JS | — |
| `hinhVeTextBox({ imageBuffer, rongCm = 6, tiLeGoc, chuThich })` | — | `hieuhoc_template.js` | JS | — |
| `kiHieuEnthalpy(loai, chuan)` | [40n] KÍ HIỆU BIẾN THIÊN ENTHALPY (Hóa 10 Ch.5) — Δ_r H°_298 trong MỘT công thức (không khe hở giữa Δ_r và H). loai: "r" (phản ứng, mặc định) | "f" (t | `hieuhoc_template.js` | JS | — |
| `kiHieuNguyenTu(kiHieu, soKhoi, soHieu)` | [40g] KÍ HIỆU NGUYÊN TỬ (Hóa) — số khối A TRÊN-TRÁI, số hiệu Z DƯỚI-TRÁI kí hiệu X (OMML m:sPre, như Word "Left subscript-superscript"). Chèn thẳng và | `hieuhoc_template.js` | JS | — |
| `kiemMay(bufOrPath, opts = {})` | [v9.7] CỬA KIỂM MÁY CHUNG — kiemMay(bufOrPath, opts) Code hóa checklist máy (HP Điều 61). AI Soạn (qua xuatFile) và AI QC (gọi trực tiếp trên file nhậ | `hieuhoc_template.js` | JS | — |
| `kyHieuGoc(tenGoc)` | 21.4. KÝ HIỆU GÓC — OMML chuẩn SGK KNTT Việt Nam | `hieuhoc_template.js` | JS | — |
| `kyHieuMu(ten)` | 22a2. HÀNG NHIỀU HÌNH (mục ② lý thuyết) — [v10.4] HP Điều 18.1 (sửa 12/08): 2–3 hình NHỎ liên quan xếp 1 hàng, cả cụm căn giữa. `hangHinh`: 1 hàng ≤3  | `hieuhoc_template.js` | JS | — |
| `kyHieuToHop(ten, duoi, tren)` | [40g] KÍ HIỆU NGUYÊN TỬ (Hóa) — số khối A TRÊN-TRÁI, số hiệu Z DƯỚI-TRÁI kí hiệu X (OMML m:sPre, như Word "Left subscript-superscript"). Chèn thẳng và | `hieuhoc_template.js` | JS | — |
| `kyHieuVecto(ten)` | [33k] Chỉ đạo: vá backlog |a⃗ ± b⃗| (mảng A5 luyện thi _LT). Độ dài của BIỂU THỨC vectơ bất kỳ (nhiều vectơ + toán tử), KHÁC doDaiVecto(1 tên). doDaiB | `hieuhoc_template.js` | JS | — |
| `layoutCauHoi(cauArr, opts = {})` | — | `hieuhoc_template.js` | JS | — |
| `logarit(coSo, bieuThuc, opts = {})` | A10 [33x] — LÔGARIT — toán tử log/ln ĐỨNG (OMML m:func > m:fName, giống lim/min/max → Word render roman). logarit(coSo, bieuThuc) → log_(coSo) bieuThu | `hieuhoc_template.js` | JS | — |
| `loiGiai(noiDung)` | — | `hieuhoc_template.js` | JS | — |
| `luoiHinh(items, opts = {})` | — | `hieuhoc_template.js` | JS | — |
| `luyThua(coSo, soMu)` | — | `hieuhoc_template.js` | JS | — |
| `luyThuaUnicode(coSo, soMu)` | — | `hieuhoc_template.js` | JS | — |
| `lyThuyet(text)` | 4. LÝ THUYẾT — 1 dòng nội dung thường | `hieuhoc_template.js` | JS | — |
| `minMax(ten, duoi, than)` | [33b] TOÁN TỬ GTLN–GTNN: min/max với CHỈ SỐ DƯỚI (limLow) — chuẩn SGK $\min\limits_{D} f(x)$. Mirror gioiHan nhưng tên toán tử truyền vào (ten='min'|' | `hieuhoc_template.js` | JS | — |
| `mucTieu({ kienThuc, kyNang, nangLuc })` | 3. TIÊU ĐỀ MỤC LÝ THUYẾT (dùng trong Kiến thức trọng tâm) | `hieuhoc_template.js` | JS | — |
| `muiTenDK(tren, duoi, kieu)` | [40m] MŨI TÊN PHẢN ỨNG KÈM ĐIỀU KIỆN (Hóa) — điều kiện TRÊN mũi tên (m:limUpp), tuỳ chọn điều kiện DƯỚI (bọc m:limLow). Thay cho luyThua("→","t°") (đặ | `hieuhoc_template.js` | JS | — |
| `ngoac(bieuThuc)` | — | `hieuhoc_template.js` | JS | — |
| `nhanDang(yArr)` | [A.1-mới] Phân tích và hướng dẫn giải — mục A.1 giữa "Bài tập mẫu" và "Lời giải"; gánh nhận dạng + định hướng cách giải (THAY "Phương pháp chung" cũ). | `hieuhoc_template.js` | JS | — |
| `nhatKyCaiTien({ dsPhienBan } = {})` | — | `hieuhoc_template.js` | JS | — |
| `para(children, opts = {})` | A5 v9.0: hỗ trợ keepLines / keepNext — chống nhảy trang 2 tầng keepLines: giữ toàn bộ đoạn trên cùng 1 trang (không bị bẻ đôi giữa chừng) keepNext: gi | `hieuhoc_template.js` | JS | — |
| `paraCoHinhPhai(anhFloating, noiDungInline, opts = {})` | — | `hieuhoc_template.js` | JS | — |
| `paraHePhuongTrinh(danhSachPT, opts = {})` | [31q] TUYỂN NGHIỆM — ngoặc vuông "[" (HOẶC) cho nghiệm phương trình LG Mirror hePhuongTrinh nhưng begChr="[" (tuyển: x=... HOẶC x=...). KHÁC hệ "{" (đ | `hieuhoc_template.js` | JS | — |
| `paraInline(input, opts = {})` | Dựng nhanh 1 Paragraph từ nội dung string|mảng trộn — dùng nội bộ | `hieuhoc_template.js` | JS | — |
| `paraTuyenNghiem(danhSachPT, opts = {})` | Bản tiện dụng — trả 1 Paragraph căn giữa chứa khối tuyển nghiệm (chèn thẳng vào cacBuoc loiGiai). | `hieuhoc_template.js` | JS | — |
| `patchDocPrIds(docBuffer)` | [v9.4] CỬA VÀO DUY NHẤT — dựng sẵn TOÀN BỘ KHUNG (khổ giấy, lề, header, footer). AI Soạn CHỈ đưa nội dung + thông tin bài; hàm lo hết định dạng trang. | `hieuhoc_template.js` | JS | — |
| `phanSo(tuSo, mauSo)` | — | `hieuhoc_template.js` | JS | — |
| `phanTich(noiDung)` | [A.1-mới] Phân tích và hướng dẫn giải — mục A.1 giữa "Bài tập mẫu" và "Lời giải"; gánh nhận dạng + định hướng cách giải (THAY "Phương pháp chung" cũ). | `hieuhoc_template.js` | JS | — |
| `phuongPhapGiai(buocArr, opts = {})` | [A.1-mới] Phân tích và hướng dẫn giải — mục A.1 giữa "Bài tập mẫu" và "Lời giải"; gánh nhận dạng + định hướng cách giải (THAY "Phương pháp chung" cũ). | `hieuhoc_template.js` | JS | — |
| `run(text, opts = {})` | A5 v9.0: hỗ trợ keepLines / keepNext — chống nhảy trang 2 tầng keepLines: giữ toàn bộ đoạn trên cùng 1 trang (không bị bẻ đôi giữa chừng) keepNext: gi | `hieuhoc_template.js` | JS | — |
| `saiLamThuongGap(loiArr, opts = {})` | — | `hieuhoc_template.js` | JS | — |
| `soGachTren(noiDung)` | [33b] TOÁN TỬ GTLN–GTNN: min/max với CHỈ SỐ DƯỚI (limLow) — chuẩn SGK $\min\limits_{D} f(x)$. Mirror gioiHan nhưng tên toán tử truyền vào (ten='min'|' | `hieuhoc_template.js` | JS | — |
| `soOxiHoa(kiHieu, so)` | [40m] SỐ OXI HOÁ ĐẶT TRÊN KÍ HIỆU (Hóa 10 Ch.4) — OMML m:limUpp (như \overset{+3}{Fe} của SGK). KHÔNG dùng luyThua (Fe⁺³ ở góc phải = trông như ĐIỆN T | `hieuhoc_template.js` | JS | — |
| `tabLine(parts, opts = {})` | A2 v9.0: tab stop thật chia đều 18.4cm (TOTAL_W tính theo twip = 10432 ≈ 18.4cm) Thay khoảng trắng giả bằng \t + tabStops chuẩn — căn đều bất kể font/ | `hieuhoc_template.js` | JS | — |
| `taoTaiLieu({ soBai, tenBai, lop, children })` | [v9.4] CỬA VÀO DUY NHẤT — dựng sẵn TOÀN BỘ KHUNG (khổ giấy, lề, header, footer). AI Soạn CHỈ đưa nội dung + thông tin bài; hàm lo hết định dạng trang. | `hieuhoc_template.js` | JS | — |
| `taoTaiLieuDeKT({ tenDe, children, headerFooter = true })` | taoTaiLieuDeKT — dựng Document cho ĐỀ KIỂM TRA (thay khối Document tự dựng trong build script mỗi đề). Header/footer đề KT tự gắn (ĐÚNG MẪU headerFoot | `hieuhoc_template.js` | JS | — |
| `tenBaiHoc({ soBai, tenBai, tiet, sgkTr, sbtTr, ma })` | 3. TIÊU ĐỀ MỤC LÝ THUYẾT (dùng trong Kiến thức trọng tâm) | `hieuhoc_template.js` | JS | — |
| `theoChan(bieuThuc, duoi, tren)` | — | `hieuhoc_template.js` | JS | — |
| `tichPhan(than, duoi, tren)` | A10 [33x] — LÔGARIT — toán tử log/ln ĐỨNG (OMML m:func > m:fName, giống lim/min/max → Word render roman). logarit(coSo, bieuThuc) → log_(coSo) bieuThu | `hieuhoc_template.js` | JS | — |
| `tieuDeDang({ soDang, tenDang, ma })` | — | `hieuhoc_template.js` | JS | — |
| `tieuDeKhoiTracNghiem()` | [V12.1 · 29y] SƠ ĐỒ KHỐI ④ BÀI TẬP VỀ NHÀ — 2 KHỐI: A. Trắc nghiệm (Phần I/II/III con) + B. Tự luận Thay sơ đồ PHẲNG cũ A/B/C/D (tieuDePhanI/II/III +  | `hieuhoc_template.js` | JS | — |
| `tieuDeKhoiTuLuan(soBai, tongDiem)` | — | `hieuhoc_template.js` | JS | — |
| `tieuDeMuc(stt, ten)` | 3. TIÊU ĐỀ MỤC LÝ THUYẾT (dùng trong Kiến thức trọng tâm) | `hieuhoc_template.js` | JS | — |
| `tieuDeMucChinh(stt, ten)` | 4. LÝ THUYẾT — 1 dòng nội dung thường | `hieuhoc_template.js` | JS | — |
| `tieuDePhanI(soCau, tongDiem)` | Tiêu đề khối "A. PHẦN I - CHỌN ĐÁP ÁN (...)" | `hieuhoc_template.js` | JS | — |
| `tieuDePhanII(soCau, soMenhDe, tongDiem)` | — | `hieuhoc_template.js` | JS | — |
| `tieuDePhanIII(soCau, tongDiem)` | — | `hieuhoc_template.js` | JS | — |
| `tieuDePhanIII_DeKT(soCau, tongDiem)` | — | `hieuhoc_template.js` | JS | — |
| `tieuDePhanIII_TN(soCau, tongDiem)` | [v9.7] CỬA KIỂM MÁY CHUNG — kiemMay(bufOrPath, opts) Code hóa checklist máy (HP Điều 61). AI Soạn (qua xuatFile) và AI QC (gọi trực tiếp trên file nhậ | `hieuhoc_template.js` | JS | — |
| `tieuDePhanII_DeKT(soCau, soMenhDe, tongDiem)` | — | `hieuhoc_template.js` | JS | — |
| `tieuDePhanII_TN(soCau, soMenhDe, tongDiem)` | [v9.7] CỬA KIỂM MÁY CHUNG — kiemMay(bufOrPath, opts) Code hóa checklist máy (HP Điều 61). AI Soạn (qua xuatFile) và AI QC (gọi trực tiếp trên file nhậ | `hieuhoc_template.js` | JS | — |
| `tieuDePhanIV_DeKT(soBai, tongDiem)` | — | `hieuhoc_template.js` | JS | — |
| `tieuDePhanI_DeKT(soCau, tongDiem)` | 23. TIÊU ĐỀ CÁC PHẦN ĐỀ KIỂM TRA (I/II/III/IV — khác BTVN dùng A/B/C/D) | `hieuhoc_template.js` | JS | — |
| `tieuDePhanI_TN(soCau, tongDiem)` | — | `hieuhoc_template.js` | JS | — |
| `tieuDeTuLuan(soBai, tongDiem)` | Tiêu đề khối "D. TỰ LUẬN (n bài = Xđ)" | `hieuhoc_template.js` | JS | — |
| `toInline(input, opts = {})` | Dựng nhanh 1 Paragraph từ nội dung string|mảng trộn — dùng nội bộ | `hieuhoc_template.js` | JS | — |
| `traLoiNgan({ soCau, cauHoi, dapAn, thamChieu, anDapAn })` | 16. HEADER ĐỀ KIỂM TRA (tên đề + thời gian + bảng Họ tên/Điểm/NX) | `hieuhoc_template.js` | JS | — |
| `trangCuoiChuong({ dsLopBai, dsPhienBan })` | — | `hieuhoc_template.js` | JS | — |
| `triTuyetDoi(bieuThuc)` | 21.4. KÝ HIỆU GÓC — OMML chuẩn SGK KNTT Việt Nam | `hieuhoc_template.js` | JS | — |
| `tuLuanBTVN({ soBai, mucDo, diem, deBai, cacCau, thamChieu, loiGiaiND, coHinh, hinhBenTrai, hinhBenPhai, anLoiGiai })` | Tiêu đề khối "D. TỰ LUẬN (n bài = Xđ)" | `hieuhoc_template.js` | JS | — |
| `tuyenNghiem(danhSachPT)` | [31q] TUYỂN NGHIỆM — ngoặc vuông "[" (HOẶC) cho nghiệm phương trình LG Mirror hePhuongTrinh nhưng begChr="[" (tuyển: x=... HOẶC x=...). KHÁC hệ "{" (đ | `hieuhoc_template.js` | JS | — |
| `viDu({ nhan = "Ví dụ", deBai, cacCau, dapAn, loiGiaiND, viDuLoiGiai, thamChieu, coHinh, hinhBenTrai, hinhBenPhai, dai = false })` | — | `hieuhoc_template.js` | JS | — |
| `viDuLyThuyet({ cacCau, deBai, nhan, dapAn, loiGiaiND, viDuLoiGiai, thamChieu, coHinh, hinhBenPhai, hinhBenTrai })` | — | `hieuhoc_template.js` | JS | — |
| `xacSuatDK(A, B)` | 21.4. KÝ HIỆU GÓC — OMML chuẩn SGK KNTT Việt Nam | `hieuhoc_template.js` | JS | — |

---
**Thống kê:** 254 hàm Python (vẽ hình) + 91 hàm JS (dựng Word) = 345.
