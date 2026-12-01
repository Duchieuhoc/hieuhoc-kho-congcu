# BẢN TRÍCH HÀM VẼ — HOA10_CH06 — tự sinh từ `hinh_hoa10_ch06.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa10_ch06.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 01/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa10_ch06 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.do_thi_dong_hoc(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `do_thi_dong_hoc(duong=None, diem=None, dinh_tinh=False, truc_x=None, truc_y=None, nhan_truc=('n', 't'), noi='muot', giong=None, rong=7.0, cao=4.6, out='hoa10_dongHoc', tra_bytes=False)` | Đồ thị động học (lượng chất / nồng độ / thể tích khí – thời gian). Khai MỘT trong hai: • duong: list dict đường MÔ HÌNH {'ten': nhãn, 'dang': 'tang'|'giam', 'dau': y(0), 'tiem_can': y(∞), 'toc': k (tuỳ chọn), 'net': 'lien'|'dut'} — máy vẽ y = tc + (dau−tc)·e^(−kt). Mặc định 'tang' đi từ 0, 'giam' về 0. Dùng cho hình định tính (dinh_tinh=True) và câu so sánh tốc độ (k lớn = dốc hơn) / lượng sản phẩm cuối (tiem_can). • diem: số liệu thực nghiệm — list (x, y) (một đường) hoặc list dict {'ten', 'diem': [...], 'net'}; máy nối theo noi='muot' (nội suy đơn điệu, KHÔNG vượt số liệu) | 'gap' (gấp khúc), đánh chấm tại điểm số liệu. truc_x / truc_y = (min, max, buoc) — bỏ trống máy tự chọn. dinh_tinh=True: không ghi số trên trục. nhan_truc = (nhãn trục đứng, nhãn trục ngang); nhãn tiếng Việt máy tự đổi thành số chú thích (đọc .CHU_GIAI sau khi gọi). giong=(x, y) hoặc list: đường gióng nét đứt từ điểm xuống hai trục. PHANH: 'tang' cần tiem_can > dau, 'giam' cần tiem_can < dau; số liệu x tăng ngặt; mọi điểm/tiệm cận nằm trong khung trục. |
| `gian_do_nang_luong(toa_nhiet=True, xuc_tac=False, so_giai_doan=1, nhan=None, hien_Ea=True, hien_dH=True, out='hoa10_gianDoE', tra_bytes=False)` | Giản đồ năng lượng – tiến trình phản ứng. Mức chất đầu và sản phẩm nằm ngang; đường cong qua trạng thái chuyển tiếp (đỉnh). toa_nhiet=True: sản phẩm THẤP hơn chất đầu (ΔH < 0); False: cao hơn. xuc_tac=True: thêm đường NÉT ĐỨT có đỉnh THẤP hơn (Ea giảm); so_giai_doan=2: đường có xúc tác gồm 2 đồi (qua hợp chất trung gian). nhan: list ≤ 3 nhãn ASCII đặt tại [chất đầu, đỉnh, sản phẩm] (vd ['A','B','C'] hoặc công thức). hien_Ea / hien_dH: mũi tên Ea (và Ea' khi có xúc tác), ΔH. Trục: ① năng lượng, ② tiến trình (xem .CHU_GIAI). PHANH: đỉnh có xúc tác < đỉnh không xúc tác; mức đầu/cuối khớp toa_nhiet. |
| `xi_lanh_nen_khi(out='hoa10_xilanh', tra_bytes=False)` | Hai xi lanh cạnh nhau: trái — pít-tông cao, phân tử khí thưa; phải — pít-tông bị đẩy xuống (mũi tên lực), CÙNG số phân tử dồn trong thể tích nhỏ hơn ⇒ nồng độ/áp suất tăng. Không tham số (hình định tính). Chú thích ①–③ (.CHU_GIAI). |

---

**Thống kê:** 3 hàm một-phát (phơi cho AI Soạn).
