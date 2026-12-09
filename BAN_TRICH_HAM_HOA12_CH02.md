# BẢN TRÍCH HÀM VẼ — HOA12_CH02 — tự sinh từ `hinh_hoa12_ch02.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa12_ch02.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 09/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa12_ch02 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.can_bang_duong(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `can_bang_duong(chat='glucose', danh_so=True, ten=True, out='hoa12_canBangDuong', tra_bytes=False)` | α ⇌ mạch hở ⇌ β (SGK B4): ba cấu tạo xếp ngang, hai cặp mũi tên thuận nghịch, nhãn dưới. |
| `disaccharide(chat='saccharose', dang='vong', danh_so=True, nhan_lien_ket=True, ten=None, out='hoa12_disaccharide', tra_bytes=False)` | Cấu tạo disaccharide kiểu SGK B5. chat='saccharose': α-glucose (trái) – O đỏ – C2 β-fructose (phải, vòng lật) — liên kết α-1,2-glycoside; không còn –OH hemiacetal/hemiketal. (dang bỏ qua.) chat='maltose': hai đơn vị glucose nối α-1,4-glycoside; dang='vong' — đơn vị thứ hai vòng 6 cạnh, C1 mang –OH nét lượn sóng đỏ (α hoặc β); dang='mo_vong'— đơn vị thứ hai mở vòng: C5 mang –OH, C1 là –CHO đỏ. nhan_lien_ket: nhãn "Liên kết …-glycoside" + mũi tên chỉ O đỏ. ten: nhãn dưới hình. PHANH: chat/dang ngoài danh sách. |
| `doan_polysaccharide(chat='amylose', so_vong=3, danh_so=True, nhan_lien_ket=True, out='hoa12_polysaccharide', tra_bytes=False)` | Đoạn mạch polysaccharide kiểu SGK B6 (hai đầu: O đỏ + nét đứt — mạch còn tiếp). chat='amylose' : so_vong đơn vị α-glucose cùng hướng, nối C1–O–C4 (O thấp giữa hai vòng), α-1,4. chat='amylopectin': như amylose (so_vong ≥ 3) + một vòng nhánh phía trên vòng giữa, C1 nhánh – O – C6 vòng giữa (α-1,6); nhãn α-1,6 và α-1,4. chat='cellulose' : so_vong đơn vị β-glucose nối C1–O–C4, xếp bậc thang đi lên (β-1,4). so_vong: 2–4. PHANH: ngoài khoảng; amylopectin cần so_vong lẻ ≥ 3 (vòng giữa có nhánh). |
| `vong_duong(chat='glucose', dang='alpha', danh_so=True, to_do_hemiacetal=True, chu_thich_nhom=True, the_C1=None, ten=None, out='hoa12_vongDuong', tra_bytes=False)` | Một phân tử glucose/fructose kiểu SGK (công thức khung). chat: 'glucose' (vòng 6 cạnh) | 'fructose' (vòng 5 cạnh). dang: 'alpha' (–OH hemiacetal/hemiketal hướng XUỐNG) | 'beta' (hướng LÊN) | 'mach_ho' (thẳng đứng, số 1–6 bên trái; glucose C1 –CH=O, fructose C2 =O — tô đỏ). to_do_hemiacetal: tô đỏ nhóm –OH ở C1 (glucose) / C2 (fructose). chu_thich_nhom: ghi đỏ "(nhóm –OH hemiacetal/hemiketal)" cạnh nhóm đó. the_C1='OCH3': methyl α/β-glucoside (chỉ glucose). ten: nhãn dưới hình (vd 'α-glucose'). PHANH: chat/dang ngoài danh sách; the_C1 cho fructose hoặc dạng mạch hở. |
| `xoan_amylose_iodine(so_vong=4, nhan=True, out='hoa12_xoanIod', tra_bytes=False)` | Mô hình xoắn amylose (dải xanh lam) bao chuỗi phân tử iodine (đỏ) dọc trục — SGK Hình 6.1. so_vong: 3–5 vòng xoắn. nhan: chú "amylose (xoắn)", "iodine". PHANH: so_vong ngoài 3–5. |

---

**Thống kê:** 5 hàm một-phát (phơi cho AI Soạn).
