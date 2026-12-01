# BẢN TRÍCH HÀM VẼ — HOA10_CH01 — tự sinh từ `hinh_hoa10_ch01.py` (module one-shot)

> **Cho AI Soạn.** Module HÀM MỘT-PHÁT: mỗi hàm nhận DỮ LIỆU/KÍCH THƯỚC THẬT → trả PNG (biểu đồ, mô hình, hoặc hình khối). Không theo lối builder `h.ve()`.
> Tự sinh bằng introspect `hinh_hoa10_ch01.py` qua `sinh_bantrich.py` — KHÔNG sửa tay.
> Sinh ngày 01/12/2026. AI Soạn khai nghĩa theo phiếu → GỌI HÀM → nhúng qua `H.hinhVe`.

Import trong script bài: `import hinh_hoa10_ch01 as BD`.
Gọi hàm với `tra_bytes=True` để lấy PNG buffer: `buf = BD.chu_giai_cau_hinh(...); H.hinhVe({ imageBuffer: buf })`.

---

## HÀM — AI Soạn GỌI theo phiếu

| Hàm (chữ ký) | Dùng khi |
|---|---|
| `chu_giai_cau_hinh(out='hoa10_1s1', tra_bytes=False)` | Kí hiệu 1s¹ ở giữa; dẫn: '1' đầu → ① số thứ tự lớp; chỉ số trên → ② số e trong phân lớp; 's' → ③ kí hiệu phân lớp. Không tham số. |
| `dam_may_electron(so_cham=900, out='hoa10_dammay', tra_bytes=False)` | Đám chấm dày ở tâm, thưa dần ra ngoài (đối xứng cầu) + hạt nhân đỏ ở tâm. Mật độ chấm ~ xác suất tìm thấy electron. Phân bố cố định (seed) để ra hình giống nhau mỗi lần dựng. |
| `dang_orbital(loai=('s', 'px', 'py', 'pz'), out='hoa10_dangAO', tra_bytes=False)` | Hình dạng orbital trên hệ trục 3D (z lên, y phải, x chéo ra trước-trái). loai: tuple con của ('s','px','py','pz') — vẽ thành 1 hàng theo thứ tự, nhãn 'AO s', 'AO p_x'… dưới mỗi hình. AO s = khối cầu tâm gốc; AO p = 2 thuỳ (số 8 nổi) dọc ĐÚNG trục của nó. PHANH: chỉ nhận s, px, py, pz. |
| `ki_hieu_nguyen_tu(out='hoa10_kihieu', tra_bytes=False)` | Kí hiệu ^A_Z X ở giữa; 3 đường dẫn: A → ① (số khối), Z → ② (số hiệu nguyên tử), X → ③ (kí hiệu nguyên tố). Không tham số. |
| `mo_phong_la_vang(lan=None, hang=4, cot=2, out='hoa10_mplavang', tra_bytes=False)` | Mô phỏng kết quả bắn phá lá vàng: lưới hang×cot nguyên tử vàng (tròn vàng, chấm đen = hạt nhân ở tâm); vạch đứng PHẢI = phía nguồn α, vạch đứng TRÁI = màn. lan: list kiểu đường đi mỗi làn từ trên xuống, mỗi phần tử ∈ {'thang','lech_nhe','bat_nguoc','lech_xuong','lech_len'}; mặc định = mẫu SGK (10 làn: 6 thẳng · 1 lệch nhẹ · 2 lệch mạnh · 1 bật ngược). PHANH nghĩa: đường 'bat_nguoc'/'lech_*' phải NHẮM TRÚNG một hạt nhân (máy tự đặt làn đó đúng cao độ hạt nhân cột phải); 'thang' đi qua khoảng rỗng; số làn lệch mạnh + bật ngược ≤ số hạt nhân cột phải; phải còn ĐA SỐ làn 'thang' (> 1/2). |
| `o_orbital(phan_lop, nhan_duoi=True, cho_phep_sai=False, canh=0.62, out='hoa10_oorb', tra_bytes=False)` | Ô orbital theo phân lớp. Khai NGHĨA, máy tự xếp ô + mũi tên. phan_lop: list (nhan, chuoi) — nhan dạng '2p^3' (hoặc None nếu chỉ vẽ ô trần, vd phương án trắc nghiệm); chuoi: các ô ngăn bởi '|', mỗi ô gồm ↑/↓ (hoặc u/d), ô trống để ''/' '. Vd [('1s^2','↑↓'), ('2p^3','↑|↑|↑')]. nhan_duoi: in nhãn phân lớp (1s², 2p³…) dưới mỗi khối. cho_phep_sai=True: CHO PHÉP vẽ cấu hình SAI có chủ đích (↑↑ trong 1 ô, ↓ trước ↑, số e lệch nhãn) — CHỈ dùng cho phương án nhiễu / câu hỏi 'cách nào sai'. Mặc định PHANH chặn (Pauli + Hund/điền ↑ từ trái + số ô theo phân lớp + số e khớp nhãn). Mũi tên: ô 1 e → mũi tên giữa ô; ô 2 e → hai mũi tên lệch trái/phải theo đúng thứ tự khai. |
| `ong_tia_am_cuc(out='hoa10_tiaamcuc', tra_bytes=False)` | Ống tia âm cực nằm ngang: màn huỳnh quang (trái), cực dương + cực âm (phải) nối nguồn một chiều; cặp tấm kim loại giữa ống (trên '+', dưới '−'). Chùm tia (đỏ) từ cực âm, qua lỗ cực dương, LỆCH LÊN về phía tấm '+' rồi đập lên màn. Nghĩa cố định: tia mang điện âm → lệch về bản DƯƠNG (không tham số — hình định tính). |
| `pho_khoi_luong(vach, x_min=None, x_max=None, buoc_x=None, rong=7.5, cao=4.2, out='hoa10_pho', tra_bytes=False)` | Phổ khối lượng: trục tung % số nguyên tử (0–100, vạch 25), trục hoành m/z. vach: list (A, Z, ki_hieu, phan_tram) — vd [(35,17,'Cl',75.77),(37,17,'Cl',24.23)]. Máy tự đặt vạch đứng tại m/z = A, cao = %, nhãn ^A_Z X (x,xx%) — nhãn vạch thấp (< 5%) tự kéo đường dẫn lên trên cho khỏi đè trục. Trục hoành mặc định CO GỌN quanh vùng vạch: x_min = A_min − 2, x_max = A_max + 2, vạch chia 1 (khi khoảng ≤ 14) — có kí hiệu ngắt trục // sát gốc khi x_min > 0. PHANH: tổng % = 100 (±0,5); cùng Z; A tăng dần không trùng; 0 < % ≤ 100. [40h] phan_tram nhận SỐ hoặc CHUỖI ("10,00", "90,0"): chuỗi in NGUYÊN VĂN trên nhãn (giữ đủ chữ số như đề); số → in tối đa 2 chữ số thập phân, bỏ số 0 cuối (như cũ). [40h] Vạch kề nhau (Mg 24/25/26, Si 28/29/30): nhãn tự nâng so le + đường dẫn — KHÔNG cần tăng rong. |
| `thi_nghiem_la_vang(out='hoa10_lavang', tra_bytes=False)` | Bố trí TN Rutherford: hộp nguồn α (phải) bắn chùm tia qua KHE HỞ của màn huỳnh quang hình trụ tới lá vàng ở tâm; sau lá: ĐA SỐ đi thẳng, MỘT SỐ lệch, VÀI hạt bật ngược. Không tham số (hình định tính, tỉ lệ nghĩa cố định). |

---

**Thống kê:** 9 hàm một-phát (phơi cho AI Soạn).
