# CẬP NHẬT KHO 40r-2 — hàm hình MỚI cho Hóa 11 (CH02, B11, B16, vòng ngưng tụ)
Nối sau: **40r-1 `686fce0`**. OB Hóa THPT · 05/12/2026. ADDITIVE (hàm/khối/kiểu mới; lời gọi cũ cho ảnh giống 40r-1 từng byte — OB đã so md5).

## Thầy làm
Chép đè 13 file vào gốc repo `hieuhoc-kho-congcu`, commit, push:
`hinh_hoa11_ch02.py` (MỚI) · `hinh_hoa11_chung.py` · `hinh_hoa11_thi_nghiem.py` · `hinh_hoa10_ch07.py` · `kiemtra_40r2.py` (MỚI) ·
`BAN_TRICH_HAM_HOA11_CH02.md` (MỚI) · `BAN_TRICH_HAM_HOA11_CHUNG.md` · `BAN_TRICH_HAM_HOA11_THI_NGHIEM.md` · `BAN_TRICH_HAM_HOA10_CH07.md` ·
`00_MUC_LUC_HAM.md` · `00_KHO_VERSION.txt` · `00_CAPNHAT_KHO__40r2.md` · `40r2.diff` (tham khảo, có thể bỏ).
Commit gợi ý: `40r-2: ham moi Hoa 11 (CH02 oxi hoa/hinh hoc/GHS, tach chat B11, dieu che khi B16, dong phan hinh hoc, vong ngung tu)`.
Push xong báo OB mã commit — OB `fetch` + `cmp` rồi ghi mốc.

## Hàm mới
| Hàm / khối | Dùng cho | PHANH |
|---|---|---|
| `hinh_hoa11_ch02.truc_so_oxi_hoa` | trục số oxi hoá N, S (vùng khử – oxi hoá) | mốc nguyên −4…+8, không trùng, nhãn thuộc mốc |
| `hinh_hoa11_ch02.hinh_hoc_phan_tu` | hình học phân tử nét đậm/nét đứt, cặp e tự do (NH₃, H₂O, CH₄, SO₃, CO₂) | đúng số phối tử, cặp e hợp kiểu |
| `hinh_hoa11_ch02.bieu_tuong_ghs` | nhãn cảnh báo hoá chất (8 loại, hình đơn giản hoá) | loại có trong bảng, không trùng |
| `hinh_hoa11_ch02.pha_loang_acid` | rót acid vào nước (đúng) / nước vào acid (sai) | an_toan bool |
| `bo_tach_chat` kieu `chung_cat_phan_doan`, `loi_cuon_hoi_nuoc`, `ket_tinh`, `sac_ki_cot` | B11 | khoá nhãn theo kiểu; `dai` chỉ cho sac_ki_cot |
| `so_do_dieu_che_khi` khối `binh_cau`, `ong_thu` | B16 điều chế C₂H₄/C₂H₂ + thử bằng dd Br₂/KMnO₄ | một khối đầu, một khối cuối; màu ống thử trong bảng |
| `hinh_hoa11_chung.dong_phan_hinh_hoc` | cis/trans đủ H, góc 120°, dạng tổng quát a/b/c/d | một C mang 2 nhóm giống ⇒ dừng (P14) |
| `hinh_hoa11_chung.vong_ngung_tu` | naphthalene, α/β-pinene, camphor, borneol, catechin | chất ngoài thư viện; CTPT khai lệch |

## Kiểm
`kiemtra_40r2.py` 37/37 · `kiemtra_40r.py` 15/15 · `kiemtra_hinh_hoa11_chung.py` 14/14 · 15/15 · `kiemtra_hinh_hoa11_thi_nghiem.py` 12/12 · 12/12 · `kiemtra_hinh_hoa10_ch07.py` 2/2 · 4/4 · `kiemtra_hinh_hoa10_ch03.py` 18/18 · 8/8. OB đã soi mắt mọi hình mới.

## Chưa làm (để sau, không chặn bài nào)
Dụng cụ SBT 20.28 (ống nghiệm nghiêng + bông tẩm NaOH), 23.31 (dây đồng nung), 24.26 (ống sinh khí → ống hứng): cả ba đã dùng DẠNG LỜI trong bài đã ĐẠT; dựng hình khi khối ôn tập cần.
