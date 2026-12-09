# BẢN TRÍCH HÀM VẼ — HOA12_CH01 — tự sinh từ `hinh_hoa12_ch01.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa12_ch01.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 09/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa12_ch01 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.co_che_giat_rua(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `co_che_giat_rua(buoc=('a', 'b', 'c', 'd'), nhan=True, out='hoa12_giatRua', tra_bytes=False)` | Cơ chế giặt rửa (SGK Hình 2.3): các khung xếp ngang nối mũi tên xanh. (a) vết dầu mỡ trên vật liệu, phân tử xà phòng (que = đuôi kị nước, chấm xanh = đầu ưa nước) lơ lửng — nhãn 'Đầu ưa nước', 'Đuôi kị nước', 'Vết bẩn dầu mỡ', 'Vật liệu' (nhan=True); (b) đuôi cắm vào vết bẩn, đầu quay ra nước; (c) vết bẩn bị kéo thành giọt; (d) giọt dầu tách khỏi vật liệu, bao quanh bởi phân tử xà phòng. buoc: tuple con của ('a','b','c','d') theo thứ tự (VD ('b',) cho một khung trong đề). PHANH: khung lạ / lặp / sai thứ tự. |
| `cong_thuc_dau_duoi(chat='xa_phong', nhan=True, out='hoa12_ctDauDuoi', tra_bytes=False)` | Công thức khung chất hoạt động bề mặt + khung nét đứt (SGK Hình 2.2). chat: 'xa_phong' (sodium stearate C₁₇H₃₅COONa) | 'chat_giat_rua' (sodium dodecylbenzenesulfonate C₁₂H₂₅–C₆H₄–SO₃Na). Khung đỏ nét đứt bao phần gốc hydrocarbon (kể cả vòng benzene) — chữ đỏ 'đuôi kị nước'; khung xanh nét đứt bao nhóm ion — chữ xanh 'đầu ưa nước'. Na⁺ ghi cạnh O⁻. PHANH: chat ngoài danh sách. |
| `dau_duoi(kieu='carboxylate', nhan=True, tieu_de=True, out='hoa12_dauDuoi', tra_bytes=False)` | Sơ đồ cấu tạo chung chất hoạt động bề mặt (SGK Hình 2.1): ô vàng 'R' (gốc hydrocarbon, kị nước) nối vòng tròn xanh chứa nhóm ion (ưa nước). kieu: 'carboxylate' (xà phòng R–COO⁻Na⁺) | 'sulfonate' (R–SO₃⁻Na⁺, S gắn trực tiếp R) | 'sulfate' (R–O–SO₃⁻Na⁺) | 'tat_ca' (cả ba: trái xà phòng; phải hai chất giặt rửa tổng hợp). nhan: nhãn 'Phần không phân cực (kị nước)' (cam) / 'Phần phân cực (ưa nước)' (xanh). tieu_de: (khi 'tat_ca') tiêu đề 'Xà phòng' / 'Chất giặt rửa tổng hợp'. PHANH: kieu ngoài danh sách. |

---

**Thống kê:** 3 hàm một-phát (phơi cho AI Soạn).
