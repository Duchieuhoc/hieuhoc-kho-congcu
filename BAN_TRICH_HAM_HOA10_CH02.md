# BẢN TRÍCH HÀM VẼ — HOA10_CH02 — tự sinh từ `hinh_hoa10_ch02.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa10_ch02.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 01/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa10_ch02 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.ban_kinh_nguyen_tu(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `ban_kinh_nguyen_tu(du_lieu, mui_ten=True, canh=1.25, out='hoa10_banKinh', tra_bytes=False)` | Lưới chu kì × nhóm A; mỗi ô một hình tròn bán kính TỈ LỆ giá trị pm, trong ghi _Z X, dưới ghi số pm. du_lieu={(chu_ki, nhom_A 1..8): (Z, ki_hieu, pm)}. Tô: kim loại xanh lam, phi kim đỏ. mui_ten=True: mũi tên dọc ① (chiều tăng bán kính trong nhóm) và ngang ② (chiều giảm trong chu kì) — xem .CHU_GIAI. PHANH: Z khớp kí hiệu VÀ đúng ô (chu kì, nhóm). |
| `bang_tuan_hoan(kieu='day_du', to_mau=True, danh_dau=None, an_ki_hieu=False, chi_hien=None, mui_ten=None, so_chu_ki=None, out='hoa10_BTH', tra_bytes=False)` | Bảng tuần hoàn. kieu: 'day_du' — 18 cột × 7 chu kì + 2 hàng họ Ln/An (ô ghi Z + kí hiệu); tiêu đề nhóm IA…VIIIA, IIIB…IIB. 'rut_gon' — 4 chu kì đầu (Z 1–36), 18 cột. 'nhom_A' — chỉ 8 cột nhóm A (IA…VIIIA); so_chu_ki mặc định = chu kì lớn nhất cần thể hiện (≥ 4). 'nen_mau' — bảng dạng dài KHÔNG chữ, chỉ tô vùng (kim loại · chuyển tiếp · phi kim · khí hiếm) + mui_ten=[('xuong'|'len'|'phai'|'trai', số_dòng_trống), …]: mũi tên rộng có dòng chấm '…?…' để HS điền xu hướng (đáp án ở lời giải, KHÔNG in trên hình). to_mau: tô nền theo loại nguyên tố. danh_dau={Z: 'nhãn'}: ô đó viền đậm + ghi nhãn (chữ cái đề bài). an_ki_hieu=True: GIẤU mọi Z/kí hiệu (đề nhận diện vị trí) — chỉ còn nhãn danh_dau. chi_hien=[Z…]: chỉ ghi chữ ở các ô này (ô khác để trống — bài điền). PHANH: Z trong danh_dau/chi_hien phải tồn tại và nằm trong phần bảng được vẽ. |
| `do_thi_tuan_hoan(diem, nhan_truc_dung, truc_y=None, ngat_chu_ki=False, cham_theo_gia_tri=False, mau_theo_loai=True, nhan_diem=True, nhan_truc_ngang='Z', rong=8.0, cao=4.5, out='hoa10_dtTH', tra_bytes=False)` | Đồ thị đại lượng tuần hoàn theo Z. diem: list (Z, ki_hieu, gia_tri) — số liệu do đề/SGK khai. Trục ngang theo Z (vạch tại từng Z có điểm); nhan_diem=True ghi kí hiệu cạnh mỗi điểm. ngat_chu_ki=True: nối NÉT LIỀN trong cùng chu kì, NÉT CHẤM khi sang chu kì sau (máy tự tính chu kì theo Z). cham_theo_gia_tri=True: chấm to/nhỏ theo giá trị (minh hoạ bán kính). mau_theo_loai: chấm xanh lam = kim loại, đỏ = phi kim, lục = khí hiếm. truc_y=(min, max, buoc) (tự chọn nếu bỏ trống). Nhãn trục tiếng Việt → số chú thích (.CHU_GIAI). PHANH: Z khớp kí hiệu; Z tăng ngặt. |
| `luoi_o_vi_tri(so_hang, so_cot, o, nhan_hang=None, nhan_cot=None, canh=0.8, out='hoa10_luoi', tra_bytes=False)` | Lưới so_hang × so_cot ô vuông (một mảnh bảng tuần hoàn), ô (h, c) — đếm từ 1, h từ trên xuống — ghi nhãn o={(h, c): 'X'}. nhan_hang / nhan_cot: list nhãn đầu hàng (vd ['2','3']) / đầu cột (vd ['VA','VIA','VIIA']). PHANH: (h, c) trong lưới; số nhãn khớp số hàng/cột. |
| `o_nguyen_to(Z, ki_hieu, ten, nguyen_tu_khoi, chu_thich=True, cau_hinh=None, out='hoa10_oNT', tra_bytes=False)` | Một ô nguyên tố: góc trên-trái số hiệu Z, giữa kí hiệu LỚN, dưới tên (tiếng Anh/IUPAC, ASCII) và nguyên tử khối trung bình (chuỗi, vd '26,982' — giữ dấu phẩy). cau_hinh (tuỳ chọn, vd '3s^2 3p^1' hoặc 'ns^2'): dòng cấu hình electron hoá trị. chu_thich=True: đường dẫn ra số ①–④ (⑤ nếu có cau_hinh) — xem .CHU_GIAI. PHANH: Z khớp kí hiệu. |
| `ong_nghiem_truoc_sau(mau_truoc, mau_sau, nhan_them=None, nhan_dd=None, ket_tua_sau=None, out='hoa10_ongTS', tra_bytes=False)` | Hai ống nghiệm: TRÁI trước phản ứng (màu mau_truoc, mũi tên nhỏ nhỏ thêm thuốc thử nhan_them), mũi tên lớn →, PHẢI sau phản ứng (màu mau_sau; ket_tua_sau: màu kết tủa lắng đáy). Màu khai bằng tên: khong_mau · vang · vang_nhat · vang_nau · nau · nau_do · do_cam · da_cam · xanh_tim · tim · xanh_lam · xanh_luc · luc_nhat · hong · do · trang_duc. nhan_dd: nhãn dung dịch ban đầu. Nhãn tiếng Việt → số chú thích (.CHU_GIAI). PHANH: tên màu hợp lệ; trước ≠ sau (trừ khi có kết tủa) — hình 'đổi màu' phải có thay đổi. |

---

**Thống kê:** 6 hàm một-phát (phơi cho AI Soạn).
