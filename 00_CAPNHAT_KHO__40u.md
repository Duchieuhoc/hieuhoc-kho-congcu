# CẬP NHẬT KHO 40u — đợt kho Hóa 12 (KNTT), gom trọn hàm vẽ còn thiếu cả bộ
Nối sau: **40t `d1b4340`**. OB Hóa THPT · 09/12/2026. Lập sau khi xong Pha A nguồn Hóa 12 (CH01–CH08).

## Thầy làm
Chép đè 22 file vào gốc repo `hieuhoc-kho-congcu`, commit, push:
- Module MỚI (7): `hinh_hoa12_ch01.py` · `hinh_hoa12_ch02.py` · `hinh_hoa12_ch03.py` · `hinh_hoa12_ch04.py` · `hinh_hoa12_ch05.py` · `hinh_hoa12_ch06.py` · `hinh_hoa12_ch08.py`
- Module sửa ADDITIVE (2): `hinh_hoa11_chung.py` · `hinh_hoa11_thi_nghiem.py`
- Tự kiểm MỚI: `kiemtra_40u.py`
- Bản trích: `BAN_TRICH_HAM_HOA12_CH01/02/03/04/05/06/08.md` (MỚI) · `BAN_TRICH_HAM_HOA11_CHUNG.md` · `BAN_TRICH_HAM_HOA11_THI_NGHIEM.md`
- `00_MUC_LUC_HAM.md` · `00_KHO_VERSION.txt` · `00_CAPNHAT_KHO__40u.md`
(`40u.diff`, `MAU_40u.png` chỉ để tham khảo, không cần đưa lên.)
Commit gợi ý: `40u: kho hinh Hoa 12 (7 module ch01-ch08: xa phong, carbohydrate, amine-protein, polymer, dien hoa, kim loai, phuc chat) + vong 7, mat xich, hoi luu`.
Push xong báo OB mã commit — OB `fetch` + `cmp` rồi ghi mốc.

## Hàm mới (26) — gỡ chặn bài nào
| Module | Hàm | Gỡ chặn |
|---|---|---|
| `hinh_hoa12_ch01` | `dau_duoi` · `cong_thuc_dau_duoi` · `co_che_giat_rua` | B02 (Hình 2.1–2.3), B03 sơ đồ |
| `hinh_hoa12_ch02` | `vong_duong` · `can_bang_duong` · `disaccharide` · `doan_polysaccharide` · `xoan_amylose_iodine` | B04, B05, B06, B07 bảng cấu tạo |
| `hinh_hoa12_ch03` | `mo_hinh_cau_que` · `chuoi_peptide` · `chuoi_hat_peptide` (preset insulin) | B08 (Hình 8.1), B10 (Hình 10.1); B09 tripeptide đẹp hơn |
| `hinh_hoa12_ch04` | `mat_xich_polymer` · `ki_hieu_tai_che` · `luu_hoa_cao_su` (+ vòng 7 trong `cong_thuc_khung`) | B12, B13 (PPF, nylon, capron, caprolactam, Kevlar, Qiana, kí hiệu tái chế) |
| `hinh_hoa12_ch05` | `dien_cuc` · `dien_cuc_hydrogen` · `pin_galvani` · `day_dien_hoa` · `quy_tac_alpha` · `pin_chanh` · `binh_dien_phan` · `thung_dien_phan_Al2O3` | B15a, B15b, B16 |
| `hinh_hoa12_ch06` | `lien_ket_kim_loai` · `an_mon_dien_hoa` · `o_mang_tinh_the` | B18, B19, B22 |
| `hinh_hoa12_ch08` | `phuc_chat` (tứ diện / vuông phẳng / bát diện; 2D cisplatin; ngoặc + điện tích; `tat_ca` = Bảng 28.1) | B28; B29 thay hình cisplatin |

PHANH đáng nhớ (khoá nghĩa theo cờ Pha A): `pin_galvani` tự chọn anode theo E° Bảng 15.1 và chặn số chỉ vôn kế lệch > 0,005 V; `quy_tac_alpha`, `an_mon_dien_hoa` chặn cặp ngược E°; `chuoi_peptide` chỉ 2–4 mắt xích trong 5 amino acid Bảng 9.1 (P5, P7); `chuoi_hat_peptide` cầu S–S phải nối hai Cys; `phuc_chat` không suy dạng từ công thức (P11), 2D chỉ cho vuông phẳng; `ki_hieu_tai_che` chặn chữ không khớp số; `vong_duong` không Fischer/D-L (P1 CH02).

## Mở rộng hàm cũ (ADDITIVE)
| Hàm | Thêm | Ghi chú |
|---|---|---|
| `cong_thuc_khung` | vòng 7 cạnh; S/P hoá trị cao khi có =O (sulfonate) | trước đây hai loại này DỪNG; vòng 8 vẫn dừng; S ba liên kết không =O vẫn dừng |
| `cong_thuc_khung` (nội bộ) | thân tách thành `_khung_ve`; dấu `*` chỉ mở qua `mat_xich_polymer` | chuỗi TikZ sinh ra không đổi |
| `_nhan` | đuôi trạng thái sau công thức: `'NaHCO3(s)'` → NaHCO₃(s) | trước in thô không chỉ số |
| `so_do_chuyen_hoa` | `hoi_luu=[{'tu','den','phia','nhan','nhan_tu'}]` — đường hồi lưu nét đứt (Solvay, CH07 B24) | chỉ kieu='chuoi' một hàng |
| `ong_nghiem` | màu `xanh_nhat` · `xanh_reu` · `hong_do` (thang màu Cu ⚑P4 CH08); `chat_hut_am` (chất rắn hút ẩm đáy ống); `vat` đinh sắt (`gi`, quấn kẽm/đồng) | ống không dùng khoá mới giữ nguyên khoảng cách |

## Kiểm
- `kiemtra_40u.py` **89/89** (mọi hàm mới + 30 ca PHANH).
- 15 self-test cũ chạy trên 40u: kết quả y như trên 40t (40t 30/30 · 40s 19/19 · 40r2 37/37 · 40r 15/15 · hinh_hoa11_chung 29 · hinh_hoa11_thi_nghiem 24 · hoa10_ch01 16 · ch02 16 · ch03 26 · ch06 8 · ch07 6 · hoa_ch07 3 · ch08 5 · ch09 6).
- **152 ảnh** của mọi lời gọi trong các self-test cũ: **giống 40t từng byte** (so md5 cả file .tex lẫn .png, 152/152). Không có ảnh đổi ngoài ý muốn.
- OB đã soi mắt mọi hình mới (bảng mẫu `MAU_40u.png`).

## Hướng dẫn AI Soạn (đã có trong BAN_TRICH)
- Mắt xích polymer: viết SMILES một mắt xích có đúng hai `*`; chỉnh hướng bằng `xoay` (VD PPF `'Oc1c(C[*])cccc1[*]'`, `xoay=-90`). Nhựa epoxy (ngoặc giữa công thức) ngoài phạm vi: dùng chữ/OMML.
- Ống màu luôn kèm CHỮ màu (luật màu CH08).
- Hàm ra file trùng tên ghi đè: dùng `tra_bytes=True`.

## Chưa làm (không chặn)
Dụng cụ SBT Hóa 11 20.28, 23.31, 24.26 (nợ cũ). Hình phụ không dựng theo phiếu: porphyrin (B28 Hình 28.1), cơ chế hình thành vòng glucose (Em có biết B04).
