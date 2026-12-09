# BẢN TRÍCH HÀM VẼ — HOA12_CH03 — tự sinh từ `hinh_hoa12_ch03.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa12_ch03.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 09/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa12_ch03 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.chuoi_hat_peptide(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `chuoi_hat_peptide(mach='insulin', cau_SS=None, nhan_dau=True, ten_mach=True, out='hoa12_chuoiHat', tra_bytes=False)` | Chuỗi hạt amino acid (mỗi hạt một kí hiệu 3 chữ) + cầu disulfide S–S đỏ. mach='insulin' — preset SGK Hình 10.1: mạch A 21 hạt (vàng cam), mạch B 30 hạt (vàng lục), cầu S–S: A6–A11 (nội mạch), A7–B7, A20–B19; nhãn 'Mạch A (21 đơn vị amino acid)'… mach=dict {'A': [kí hiệu…], …} — chuỗi tuỳ ý (≤ 3 mạch, mỗi mạch ≤ 16 hạt) xếp mỗi mạch một hàng; cau_SS = [(('A', i), ('B', j)), …] đánh số từ 1, hai đầu phải là Cys. nhan_dau: 'Amino acid đầu N' / 'đầu C' ở hai đầu mỗi mạch. ten_mach: nhãn tên mạch + số đơn vị. PHANH: kí hiệu không phải amino acid chuẩn; cầu S–S không nối hai Cys; chỉ số ngoài mạch; chuỗi tuỳ ý quá cỡ. |
| `chuoi_peptide(day, nhan_lien_ket=True, nhan_dau=True, out='hoa12_peptide', tra_bytes=False)` | Peptide dạng công thức thu gọn một hàng: H₂N–CH(R)–CO–NH–…–COOH; gốc R dựng thẳng xuống dưới CH (Gly: –CH₂–). nhan_lien_ket: mũi tên 'Liên kết peptide' chỉ từng liên kết –CO–NH– (từ dưới lên). nhan_dau: ngoặc trên 'Amino acid đầu N' (mắt xích đầu) và 'Amino acid đầu C' (mắt xích cuối). day: 2–4 kí hiệu trong Gly, Ala, Val, Lys, Glu (Bảng 9.1 — cờ CH03 P5, P7). PHANH: ngoài 2–4 mắt xích; kí hiệu ngoài 5 amino acid. |
| `mo_hinh_cau_que(chat, goc_nhin=(25, 20), nhan=False, ten=None, out='hoa12_cauQue', tra_bytes=False)` | Mô hình quả cầu – que (giả 3D, cầu tô bóng, que xám; vẽ xa → gần). chat: 'ammonia' | 'methylamine' | 'dimethylamine' | 'ethylamine' | 'aniline' (N amine hình chóp; aniline vòng benzene phẳng, liên kết đôi xen kẽ vẽ hai que). goc_nhin: (xoay quanh trục đứng, ngẩng) độ. nhan: ghi kí hiệu nguyên tố lên cầu nặng. ten: chú thích dưới (VD '(a) methylamine'). Màu CPK: C đen, N xanh lam, H trắng. PHANH: chat ngoài danh sách (chất khác → xin bổ sung kho, không tự vẽ tay). |

---

**Thống kê:** 3 hàm một-phát (phơi cho AI Soạn).
