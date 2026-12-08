# BẢN TRÍCH HÀM VẼ — HOA10_CH07 — tự sinh từ `hinh_hoa10_ch07.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa10_ch07.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 07/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa10_ch07 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.so_do_dieu_che_khi(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `so_do_dieu_che_khi(buoc, khi=None, out='hoa10_dieuChe', tra_bytes=False)` | Sơ đồ thí nghiệm khí ghép từ KHỐI CHUẨN, xếp trái → phải, máy tự nối ống dẫn. buoc: list (loai, tuy_chon). Loại khối: • 'binh_cau_phieu' {'phieu': chất trong phễu, 'binh': chất trong bình cầu, 'dun': True|False} — phễu nhỏ giọt + bình cầu có nhánh; dun=True vẽ đèn cồn. Phải là khối ĐẦU. • 'binh_rua_khi' {'dd': dung dịch trong bình, 'nhan': tên bình} — ống vào NGẬP dung dịch, ống ra KHÔNG ngập (máy vẽ đúng chiều). Dùng làm bình làm khô / rửa khí. • 40t 'ong_lam_kho' {'chat': chất làm khô RẮN ('CaCl2 khan', 'CaO', 'P2O5'…), 'nhan': tên} — ống chữ U chứa hạt chất làm khô, nút bông hai đầu (SBT 7.16). Đặt giữa bình phản ứng và bình thu. • 'binh_thu' {'kieu': 'ngua'|'up'|'day_nuoc', 'nhan': khí thu, 'nut': chất tẩm ở miệng bình} — phải là khối CUỐI. • 40r 'binh_cau' {'binh': chất, 'dun': True|False, 'da_bot': True} — bình cầu có nhánh, nút kín, KHÔNG phễu (điều chế C2H4 từ ethanol + H2SO4 đặc). Khối ĐẦU. • 40r 'ong_thu' {'dd': dung dịch thử, 'mau': khong_mau|vang_nau|vang|tim|hong|xanh_lam|trang_duc} — ống nghiệm thử tính chất khí, ống dẫn NGẬP dung dịch. Khối CUỐI (thay binh_thu). • 'dai_phun' {'khi': khí trong bình, 'nuoc': nhãn cốc nước} — TN tính tan (đài phun), đứng MỘT MÌNH. khi: công thức khí cần thu ('Cl2','HCl','NH3','O2','H2','CO2','SO2'…) để PHANH kiểm nghĩa: ngửa ⇔ M > 29; úp ⇔ M < 29; không đẩy nước với khí tan nhiều (HCl, NH3, SO2…); không dùng dung dịch kiềm (NaOH/KOH) ở bình rửa khi khí là khí acid (Cl2, HCl, CO2, SO2…); ong_lam_kho: khí acid không dùng CaO/NaOH/KOH/vôi; NH3 không dùng CaCl2/P2O5/H2SO4. Nhãn tiếng Việt máy đổi thành số chú thích (đọc .CHU_GIAI sau khi gọi). |

---

**Thống kê:** 1 hàm một-phát (phơi cho AI Soạn).
