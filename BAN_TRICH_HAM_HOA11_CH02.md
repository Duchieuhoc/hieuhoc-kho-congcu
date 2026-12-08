# BẢN TRÍCH HÀM VẼ — HOA11_CH02 — tự sinh từ `hinh_hoa11_ch02.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa11_ch02.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 07/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa11_ch02 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.bieu_tuong_ghs(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `bieu_tuong_ghs(loai, ghi_ten=True, out='hoa11_ghs', tra_bytes=False)` | Biểu tượng cảnh báo GHS: hình thoi viền đỏ, nền trắng, hình vẽ đen; xếp hàng ngang. loai: một tên hoặc list tên trong 'an_mon' (ăn mòn — H2SO4 đặc, NaOH), 'doc' (độc cấp tính), 'oxi_hoa' (chất oxi hoá), 'de_chay', 'no' (gây nổ), 'moi_truong', 'kich_ung' (dấu !), 'suc_khoe' (nguy hại sức khoẻ lâu dài). ghi_ten: in tên tiếng Việt dưới mỗi biểu tượng. PHANH: loai hợp lệ, 1–6 biểu tượng, không trùng. |
| `hinh_hoc_phan_tu(kieu, tam, phoi_tu, cap_e=0, goc_lk=None, ten=None, ghi_kieu=False, out='hoa11_hinhHoc', tra_bytes=False, dien_tich=0)` | Hình học phân tử dạng nét đậm (hướng ra phía trước) / nét đứt (phía sau mặt giấy). kieu: 'thang' (CO2) · 'tam_giac_phang' (SO3, BF3) · 'goc' (H2O, H2S, SO2) · 'chop_tam_giac' (NH3, PH3) · 'tu_dien' (CH4, NH4+). tam: nguyên tử trung tâm ('N'). phoi_tu: list nhãn phối tử đúng số lượng của kieu (thang/goc 2, tam_giac_phang/chop 3, tu_dien 4). cap_e: số cặp electron tự do trên nguyên tử trung tâm (vẽ thuỳ + 2 chấm) — chop_tam_giac 1, goc 1–2, còn lại 0. goc_lk: chữ góc liên kết ('107°', '104,5°'); mặc định theo kieu (tứ diện 109,5°, tam giác 120°, thẳng 180°; góc/chóp KHÔNG tự ghi — phải khai). ten: chú thích dưới hình; ghi_kieu: in thêm tên dạng hình học. dien_tich (40s): ion — vẽ ngoặc vuông bao quanh + điện tích ở góc trên phải (VD NH4+: dien_tich=1; SO4 2−: −2). PHANH: kieu hợp lệ; số phối tử đúng; cap_e hợp kieu; dien_tich nguyên trong −3…+3. |
| `pha_loang_acid(an_toan=True, acid='H2SO4 đặc', nhan=True, ten=None, out='hoa11_phaLoang', tra_bytes=False)` | Pha loãng acid đặc. an_toan=True (ĐÚNG): rót TỪ TỪ acid (ống đong nghiêng) theo đũa thuỷ tinh vào cốc NƯỚC. an_toan=False (SAI): rót nước vào cốc acid đặc — vẽ dấu ✗ đỏ và tia bắn. acid: nhãn acid ('H2SO4 đặc'). nhan: ghi nhãn bộ phận (ống đong, đũa thuỷ tinh, cốc). ten: chú thích dưới hình. |
| `phan_tu_S8(ghi_nhan=True, ten=None, out='hoa11_S8', tra_bytes=False)` | 40t. Phân tử S8: vòng 8 nguyên tử S hình vương miện (4 nguyên tử nhô lên, 4 nguyên tử hạ xuống xen kẽ), vẽ phối cảnh — liên kết phía sau nhạt hơn. ghi_nhan: chữ S trên mỗi quả cầu. ten: chú thích dưới hình (vd 'Phân tử S8'). Không tham số toạ độ. |
| `tinh_the_sulfur(dang='ca_hai', ghi_ten=True, out='hoa11_tinhTheS', tra_bytes=False)` | 40t. Hình dạng tinh thể sulfur (minh hoạ, không theo tỉ lệ): dang='ta_phuong' (S tà phương — khối tám mặt thoi, bền ở nhiệt độ thường) | 'don_ta' (S đơn tà — tinh thể hình kim) | 'ca_hai' (đặt cạnh nhau để so sánh). ghi_ten: tên dưới mỗi hình. |
| `truc_so_oxi_hoa(nguyen_to, moc, nhan=None, vung=False, chia='gia_tri', out='hoa11_trucOXH', tra_bytes=False)` | Trục số oxi hoá ngang. nguyen_to: 'N', 'S'… (in ở đầu trục). moc: list số oxi hoá (số nguyên −4…+8, không trùng) — máy tự sắp tăng dần. chia (40s): 'gia_tri' (mặc định) — đặt mốc đúng theo giá trị trên trục số, có vạch nhỏ cho mọi số nguyên ở giữa (VD N: −3 cách 0 ba đơn vị); 'deu' — các mốc cách đều (kiểu cũ ≤ 40r-2). nhan: dict {số oxi hoá: 'NH3, NH4+' …} (chất tiêu biểu, nhiều chất ngăn bằng ', ' — xuống dòng). vung=True: dưới trục vẽ 3 vùng — mốc thấp nhất 'chỉ có tính khử', mốc cao nhất 'chỉ có tính oxi hoá', các mốc giữa 'vừa có tính oxi hoá vừa có tính khử'. PHANH: moc ≥ 2 mốc nguyên, trong −4…+8, không trùng; khoá nhan phải thuộc moc; vung cần ≥ 3 mốc. |

---

**Thống kê:** 6 hàm một-phát (phơi cho AI Soạn).
