# BẢN TRÍCH HÀM VẼ — HOA12_CH08 — tự sinh từ `hinh_hoa12_ch08.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa12_ch08.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 09/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa12_ch08 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.phuc_chat(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `phuc_chat(kieu='bat_dien', ve='3d', tam='M', phoi_tu=None, khung=True, ngoac=False, dien_tich=None, ten=None, cong_thuc=None, out='hoa12_phucChat', tra_bytes=False)` | Dạng hình học phức chất. kieu: 'tu_dien' [ML₄] | 'vuong_phang' [ML₄] | 'bat_dien' [ML₆] | 'tat_ca' (ba ô SGK Bảng 28.1, nhãn 'Tứ diện'/'Vuông phẳng'/'Bát diện' + công thức [ML₄]/[ML₄]/[ML₆] + chú thích hai loại nét). ve: '3d' phối cảnh (mọi kieu) | '2d' (chỉ vuông phẳng — dạng chữ X như cisplatin trong SGK/SBT). tam: nguyên tử trung tâm ('M', 'Pt', 'Cu'…). phoi_tu: danh sách nhãn phối tử (mặc định 'L'), đúng số 4/4/6; 2D: [trên trái, trên phải, dưới trái, dưới phải] — VD cisplatin ['Cl','Cl','NH₃','NH₃'] (NH₃ bên trái tự ghi H₃N). khung: vẽ khung đa diện (3D). ngoac + dien_tich ('2−', '+', 'x'): ngoặc vuông và điện tích góc trên phải. ten: nhãn dưới hình. cong_thuc: dòng công thức dưới (VD '[PtCl₂(NH₃)₂]'). PHANH: kieu/ve ngoài danh sách; '2d' cho tứ diện/bát diện; số phối tử sai; dien_tich khi ngoac=False. |

---

**Thống kê:** 1 hàm một-phát (phơi cho AI Soạn).
