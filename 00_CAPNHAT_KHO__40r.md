# CẬP NHẬT KHO 40r — vá hình lỗi kho (QC L1 Hóa 11)
Nối sau: **40q `1f71592`**. OB Hóa THPT · 05/12/2026. ADDITIVE (tham số mới đều có mặc định; hình cũ chỉ đổi ở đúng các ca lỗi).

## Thầy làm
Chép đè 10 file vào gốc repo `hieuhoc-kho-congcu`, commit, push:
`hinh_hoa11_chung.py` · `hinh_hoa11_thi_nghiem.py` · `hinh_hoa10_ch03.py` · `kiemtra_40r.py` ·
`BAN_TRICH_HAM_HOA11_CHUNG.md` · `BAN_TRICH_HAM_HOA11_THI_NGHIEM.md` · `BAN_TRICH_HAM_HOA10_CH03.md` ·
`00_MUC_LUC_HAM.md` · `00_KHO_VERSION.txt` · `00_CAPNHAT_KHO__40r.md`.
Commit gợi ý: `40r: va hinh loi kho QC L1 Hoa 11 (pho_MS, day_du nhanh, ket tua, hoi_luu cach thuy, nhan)`.
Push xong báo OB mã commit — OB `fetch` + `cmp` 10/10 rồi ghi mốc.

## Thay đổi
| Hàm | Lỗi (bài) | Vá |
|---|---|---|
| `pho_MS` | nhãn m/z vạch sát nhau chồng (B12: 65/66, 77/78, 108/110, 43/45) | vạch có vạch cao hơn sát bên → nhãn lệch ra ngoài; kẹp giữa → nâng nhãn + gạch dẫn |
| `cong_thuc_khung` kieu='day_du' | nhánh CH₃ trùng H của C kề (B13 2-methylbutane) | nhánh có ≥ 2 H vuông góc mạch dài gấp đôi |
| `_nhan` (mọi nhãn hinh_hoa11_chung / thi_nghiem) | '+H2O' '-HBr' không in chỉ số; '(C6H10O5)n'; α β mất; SO4²⁻ hỏng; 'R32' thành R₃₂ (B19) | xử lý dấu liền, mắt xích polymer, chữ Hy Lạp, ² ³ là mũ, mã R32 là chữ |
| `ong_nghiem` | kết tủa trắng / cùng màu dung dịch không thấy (B21, B23b); trang_duc gần như trắng; nhãn nho_giot dài chồng | kết tủa có viền + hạt; trang_duc chấm vẩn đục (gray!18); nho_giot xuống dòng 1,75 cm |
| `bo_tach_chat('hoi_luu')` | luôn đun đèn — nitro hoá cần cách thuỷ (B17) | `dun='cach_thuy'` (nồi nước nóng, nhãn khoá `be`) |
| `dung_cu_thu_dan_dien` | 'NaCl rắn' vẽ như chất lỏng; nhãn cốc lúc chữ lúc số (B02) | `trang_thai` tự nhận 'rắn' ⇒ khối tinh thể; `nhan_coc=False` |

## Kiểm
`kiemtra_40r.py` 15/15 · `kiemtra_hinh_hoa11_chung.py` 14/14 · 15/15 · `kiemtra_hinh_hoa11_thi_nghiem.py` 12/12 · 12/12 · `kiemtra_hinh_hoa10_ch03.py` 18/18 · 8/8.

## Hình đã thay (OB, trên bản OB_SUA)
B02 Hình 1 (đã vào TONGHOP CH01) · B12 4 phổ MS · B13 Hình 2 2-methylbutane đầy đủ · B17 nitro hoá (cách thuỷ) · B21 Hình 6, 8, 13 · B23b Cu(OH)₂ → Cu₂O.

## Còn lại → 40r-2 (hàm MỚI)
CH02: truc_so_oxi_hoa, hình học phân tử wedge, GHS, pha loãng acid · B11: chưng cất phân đoạn, lôi cuốn hơi nước, kết tinh, sắc kí cột · B16a/b: so_do_dieu_che_khi khối ống thử cuối + bình cầu không phễu; cis/trans thu_gon có H + khung 120° · vòng ngưng tụ/cầu (naphthalene, pinene, borneol, catechin) · dụng cụ: dây đồng nung, ống sinh khí → ống hứng, ống nghiệm nghiêng + bông NaOH.
