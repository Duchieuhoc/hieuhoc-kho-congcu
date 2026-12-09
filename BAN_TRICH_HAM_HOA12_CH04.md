# BẢN TRÍCH HÀM VẼ — HOA12_CH04 — tự sinh từ `hinh_hoa12_ch04.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa12_ch04.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 09/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa12_ch04 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.ki_hieu_tai_che(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `ki_hieu_tai_che(so, chu=True, ten_day_du=False, out='hoa12_taiChe', tra_bytes=False)` | Kí hiệu nhựa tái chế (tam giác ba mũi tên đuổi nhau, số ở giữa). so: 1–7 (một kí hiệu) | 'tat_ca' (dãy 1–6 như SGK B12 Em có biết). chu: True — in chữ viết tắt chuẩn (1 PET · 2 HDPE · 3 PVC · 4 LDPE · 5 PP · 6 PS · 7 OTHER); False — ẩn chữ (câu hỏi "kí hiệu số … là polymer nào"); chuỗi — phải KHỚP chữ chuẩn của số đó. ten_day_du: in thêm tên đầy đủ dưới chữ. PHANH: so ngoài 1–7; chu chuỗi không khớp số (VD so=5, chu='PS'). |
| `luu_hoa_cao_su(so_mach=3, so_cau=6, nhan=True, out='hoa12_luuHoa', tra_bytes=False)` | Sơ đồ lưu hoá cao su (SGK Hình 12.2): trái so_mach mạch lượn sóng (tím) 'cao su' — mũi tên 'nS, t°' — phải các mạch nối nhau bằng so_cau cầu nối (cam), chú 'cầu nối disulfide', nhãn 'cao su lưu hoá'. so_mach 2–4; so_cau ≥ so_mach − 1 (mọi mạch phải được nối), ≤ 10. PHANH: ngoài khoảng. |
| `mat_xich_polymer(smiles, kieu='khung', dau='ngoac', he_so='n', ctpt=None, gop_nhom=None, to_mau=None, xoay=0, ten=None, out='hoa12_matXich', tra_bytes=False)` | Mắt xích polymer kiểu SGK. smiles: SMILES của MỘT mắt xích, đúng HAI dấu '*' (hoặc '[*]') ở hai đầu, mỗi '*' nối đơn với một nguyên tử. VIẾT MẠCH CHÍNH LIỀN MỘT HÀNG (như cong_thuc_khung). Vòng 3–7 cạnh, benzene 'c'. kieu: 'khung' | 'thu_gon' (như cong_thuc_khung; 'day_du' không dùng cho polymer). dau: 'ngoac' — hai ngoặc đơn cắt hai liên kết tới '*', chỉ số he_so ('n') ở chân ngoặc phải; 'song' — đầu mạch lượn sóng (đoạn mạch, không chỉ số). ctpt: CTPT MẮT XÍCH mong đợi (không tính '*'), lệch là DỪNG. to_mau: chỉ số nguyên tử tô đỏ (đếm cả '*'). xoay: góc xoay cả công thức (độ, ngược chiều kim đồng hồ; chữ vẫn đứng) — chỉnh hướng như SGK (VD PPF 'Oc1c(C[*])cccc1[*]' xoay=-90: OH lên trên, CH₂ bên phải như SGK). ten: chú thích dưới hình. .CTPT = CTPT mắt xích máy đếm. PHANH: số '*' ≠ 2; '*' nối ≠ 1 nguyên tử hoặc nối liên kết bội; kieu ngoài danh sách. Ngoài phạm vi: polymer có ngoặc ở GIỮA công thức (nhựa epoxy) — dùng câu chữ/OMML. |

---

**Thống kê:** 3 hàm một-phát (phơi cho AI Soạn).
