# BẢN TRÍCH HÀM VẼ — HOA11_THI_NGHIEM — tự sinh từ `hinh_hoa11_thi_nghiem.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa11_thi_nghiem.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 05/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa11_thi_nghiem as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.bo_tach_chat(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `bo_tach_chat(kieu, nhan=None, mau=None, out='hoa11_tachChat', tra_bytes=False, dun='den')` | Sơ đồ dụng cụ tách / tinh chế / đun. kieu: 'chung_cat' — bình cầu (đun) + nhiệt kế ở nhánh + ống sinh hàn dốc xuống (nước vào ở đầu THẤP, ra ở đầu CAO — máy vẽ đúng) + bình hứng; 'hoi_luu' — bình cầu đun + ống sinh hàn dựng đứng; 'chiet' — phễu chiết trên giá, 2 lớp chất lỏng, cốc hứng; 'loc' — phễu + giấy lọc trên bình; 'ong_dan_nuoc_da' — ống A (đun) nối ống dẫn chữ ∩ sang ống B ngâm cốc nước đá (điều chế, hứng ester). nhan: dict nhãn từng bộ phận (tiếng Việt / công thức), khoá theo kieu — chung_cat: hon_hop, nhiet_ke, sinh_han, binh_hung, nuoc_vao, nuoc_ra · hoi_luu: hon_hop, sinh_han, nuoc_vao, nuoc_ra · chiet: lop_tren, lop_duoi, pheu, coc · loc: hon_hop, giay_loc, nuoc_loc · ong_dan_nuoc_da: ong_A, ong_B, nuoc_da. mau: dict màu {'hon_hop'|'lop_tren'|'lop_duoi': tên màu của ong_nghiem}. PHANH: kieu hợp lệ; khoá nhãn lạ bị chặn; 'chiet' phải khai đủ lop_tren và lop_duoi (hai lớp khác nhau). 40r: dun (chỉ 'hoi_luu') 'den' | 'cach_thuy' (bình cầu ngâm nồi nước nóng trên đèn; nhãn khoá 'be') — phản ứng cần ≤ 100 °C (nitro hoá benzene). |
| `lien_ket_hydrogen(chat='alcohol', kieu='chuoi', so_phan_tu=3, goc='R', out='hoa11_lkH', tra_bytes=False)` | Liên kết hydrogen (nét chấm ···) giữa các phân tử. chat: 'nuoc' | 'alcohol' (R–O–H) | 'phenol' (C6H5–O–H) | 'acid' (R–COOH) | 'alcohol_nuoc' (xen kẽ alcohol – nước) | 'ammonia'. kieu: 'chuoi' (2–4 phân tử nối tiếp) | 'dimer' (CHỈ cho 'acid': hai phân tử úp nhau bằng 2 liên kết hydrogen, vòng 8 nguyên tử). goc: nhãn gốc hydrocarbon ('R', 'CH3', 'C2H5'…). PHANH: liên kết hydrogen luôn vẽ từ H (gắn O/N) tới O/N phân tử bên cạnh; dimer chỉ với acid. |
| `ong_nghiem(ong, mui_ten=False, nhan_mui_ten=None, out='hoa11_ongNghiem', tra_bytes=False)` | Dãy 1–5 ống nghiệm xếp ngang. ong: list dict, mỗi ống: 'lop': list lớp chất lỏng TỪ ĐÁY LÊN, mỗi lớp {'mau': tên màu, 'cao': 0–0,85 (phần ống), 'nhan': nhãn lớp (có đường dẫn)} — 2 lớp cho chất lỏng không tan vào nhau (lớp NHẸ ở trên); 'ket_tua': màu kết tủa lắng đáy ('trang', 'vang', 'do_gach'…); 'guong_bac': True (lớp bạc bám thành ống — thuốc thử Tollens); 'nho_giot': nhãn thuốc thử nhỏ từ ống hút; 'suc_khi': nhãn khí sục qua ống dẫn; 'them_ran': nhãn chất rắn (tinh thể) thêm vào — vẽ tinh thể rơi vào miệng ống (40q); 'dun': True (đèn cồn dưới); 'ngam': {'loai': 'nuoc_da'|'nuoc_nong'|'nuoc_am'| 'nuoc', 'nhan': chữ} (ống ngâm trong cốc); 'nut': True; 'nhan': chữ dưới ống ((1), (2)… hoặc tên). mui_ten=True: mũi tên → giữa các ống liên tiếp (trước → sau), nhan_mui_ten: chữ trên mũi tên. Màu: khong_mau, vang, vang_nhat, vang_nau, nau, nau_do, do_cam, da_cam, do, do_gach, hong, hong_nhat, hong_dam, tim, xanh_tim, xanh_lam, xanh_lam_dam, xanh_luc, luc_nhat, trang, trang_duc, den, vang_luc, bac. PHANH: ≤ 5 ống; ≤ 3 lớp, tổng ≤ 0,85; màu hợp lệ; mỗi ống chỉ một trong nhỏ giọt / sục khí / thêm chất rắn; gương bạc phải có dung dịch; mui_ten cần ≥ 2 ống. 40r: kết tủa luôn có viền + hạt lấm tấm (thấy được cả khi trắng hoặc cùng màu dung dịch); lớp 'trang_duc' có chấm vẩn đục; nhãn nho_giot dài tự xuống dòng. |
| `thang_ph(danh_dau=None, vung=True, mau=True, moc_H=False, out='hoa11_thangPH', tra_bytes=False)` | Thang pH 0–14 dạng dải ô (màu chỉ thị vạn năng nếu mau=True, xám nếu False). danh_dau: list (giá trị pH, nhãn) — mũi tên chỉ xuống vị trí đó, nhãn tiếng Việt in thẳng (vd [(2, 'nước chanh'), (7, 'nước cất')]). vung=True: ghi 3 vùng "acid · trung tính · base" dưới thang (môi trường trung tính đúng tại pH = 7). moc_H=True (40q): hàng trên ghi [H⁺] (mol/L) tại pH 1, 7, 14 (10⁻¹ · 10⁻⁷ · 10⁻¹⁴) — không dùng chung với danh_dau. Hai dấu cách nhau < 2 đơn vị pH thì máy tự so le nhãn hai tầng. PHANH: pH trong 0…14; hai dấu không trùng giá trị. |

---

**Thống kê:** 4 hàm một-phát (phơi cho AI Soạn).
