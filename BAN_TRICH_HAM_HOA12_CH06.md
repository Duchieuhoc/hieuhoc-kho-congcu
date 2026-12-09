# BẢN TRÍCH HÀM VẼ — HOA12_CH06 — tự sinh từ `hinh_hoa12_ch06.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa12_ch06.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 09/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa12_ch06 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.an_mon_dien_hoa(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `an_mon_dien_hoa(vat='Vật bằng gang', anode='Fe', cathode='C', ban_phan_ung=True, dung_dich='Lớp dung dịch điện li', out='hoa12_anMonDienHoa', tra_bytes=False)` | Sơ đồ ăn mòn điện hoá (SGK Hình 22.3): khối xám 'vat'; trên mặt khối ô cathode (trái, ⊕) và ô anode (phải, ⊖); lớp dung dịch điện li xanh nhạt phủ trên; mũi tên cong TRONG vật từ anode sang cathode (dòng electron); ban_phan_ung=True: '½O₂ + H₂O + 2e → 2OH⁻' trên cathode, 'anode²⁺' + mũi tên lên. Dùng lại: thép (Fe–C), sắt tây xây xát (anode 'Fe', cathode 'Sn'), tôn (anode 'Zn', cathode 'Fe'). PHANH: anode ≠ cathode; nếu cả hai là kim loại trong Bảng 15.1 thì anode phải có E° nhỏ hơn. |
| `lien_ket_kim_loai(hang=4, cot=4, nhan=True, bien_dang=False, dien_truong=False, out='hoa12_lkKimLoai', tra_bytes=False)` | Liên kết kim loại: ion dương (cầu vàng có '+') ở nút mạng, electron tự do (chấm xanh lục) xen giữa. nhan=True: chú thích 'Ion kim loại', 'Electron'. bien_dang=True: hai khối — trái chịu 'Lực tác động' (3 mũi tên), mũi tên sang phải, phải là các lớp ion trượt lệch thành bậc nhưng vẫn liền khối (tính dẻo, SGK Hình 19.1). dien_truong=True: hai bản cực (trái '−', phải '+'), mỗi electron có mũi tên nhỏ về cực dương (tính dẫn điện, SGK Hình 19.2). PHANH: 2 ≤ hang, cot ≤ 6; không bật cả bien_dang và dien_truong. |
| `o_mang_tinh_the(kieu='lptk', nhan=True, out='hoa12_oMang', tra_bytes=False)` | Ô mạng tinh thể kim loại (Em có biết B18): 'lptk' lập phương tâm khối (8 đỉnh + 1 tâm), 'lptm' lập phương tâm mặt (8 đỉnh + 6 tâm mặt), 'luc_phuong' lăng trụ lục giác (12 đỉnh + 2 tâm đáy + 3 nguyên tử giữa). Cầu xanh, cạnh xám (cạnh khuất nét đứt). nhan=True: tên kiểu dưới hình. Chỉ dùng ③/⑤ (cờ: không tính toán ô mạng ở ④). |

---

**Thống kê:** 3 hàm một-phát (phơi cho AI Soạn).
