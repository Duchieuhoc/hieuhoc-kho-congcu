# CẬP NHẬT KHO 40t — vá nợ hình Hóa 11 (đợt 2 + đợt 3)
Nối sau: **40s `bf6fdbe`**. OB Hóa THPT · 07/12/2026. Dùng tiếp cho Hóa 12.

## Thầy làm
Chép đè 13 file vào gốc repo `hieuhoc-kho-congcu`, commit, push:
`hinh_hoa10_ch07.py` · `hinh_hoa11_ch02.py` · `hinh_hoa11_chung.py` · `hinh_hoa11_thi_nghiem.py` · `kiemtra_40t.py` (MỚI) ·
`BAN_TRICH_HAM_HOA10_CH07.md` · `BAN_TRICH_HAM_HOA11_CH02.md` · `BAN_TRICH_HAM_HOA11_CHUNG.md` · `BAN_TRICH_HAM_HOA11_THI_NGHIEM.md` ·
`00_MUC_LUC_HAM.md` · `00_KHO_VERSION.txt` · `00_CAPNHAT_KHO__40t.md` (`40t.diff` chỉ để tham khảo, không cần đưa lên).
Commit gợi ý: `40t: va hinh Hoa 11 (R' dau phay tren, dien tich ion, mui ten hai chieu, o/m/p nghieng, mau kim loai Na, lk H H2SO4, S8, tinh the S, ong lam kho)`.
Push xong báo OB mã commit — OB `fetch` + `cmp` rồi ghi mốc.

## Đã vá
| Lỗi (nguồn) | Hàm | Cách vá |
|---|---|---|
| R′ in thành ’ cong (QC đợt 3) | `_nhan` (mọi nhãn hinh_hoa11_chung) | dấu phẩy trên sau chữ/số/ngoặc in `$'$` |
| "Hg2+" ra Hg₂⁺, "SO42-" ra SO₄₂⁻ (QC đợt 3) | `_ct_math` | điện tích ASCII: nguyên tố đơn + số + dấu → điện tích; ≥ 2 chữ số trước dấu → số cuối là điện tích; sau `]` là điện tích; `^` ép điện tích (`Hg2^2+` → Hg₂²⁺); NH4+/NO3- không đổi |
| Mũi tên ⇌ lệch, đè nhãn (QC đợt 3) | `so_do_chuyen_hoa` `hai_chieu` | hai nửa mũi tên song song ±2,2 pt: cạnh ngang, cạnh chéo (theo pháp tuyến), nhánh dọc qua thanh dẫn |
| o-/m-/p- in đứng (QC đợt 3) | `_nhan` | o-/m-/p-/cis-/trans- in nghiêng khi theo sau là chữ/ngoặc |
| "- H2O" in "- H₂O" có khoảng (QC đợt 3) | `_nhan` | gạch rời trước công thức → "–H₂O" liền |
| Na vẽ thành tinh thể (QC đợt 3) | `ong_nghiem` | +`them_kim_loai` (mẩu kim loại xám ánh kim); PHANH một ống chỉ một kiểu thêm chất |
| Thiếu chấm lk H giữa phân tử H₂SO₄ (nợ đợt 2) | `lien_ket_hydrogen` | +`chat='sulfuric'` (2–4 phân tử so le, chỉ kieu='chuoi') |
| Thiếu phân tử S₈ (nợ đợt 2) | `hinh_hoa11_ch02` | +`phan_tu_S8` |
| Thiếu tinh thể sulfur (nợ đợt 2) | `hinh_hoa11_ch02` | +`tinh_the_sulfur(dang='ta_phuong'\|'don_ta'\|'ca_hai')` |
| Thiếu bình làm khô chất rắn (SBT 7.16, nợ đợt 2) | `so_do_dieu_che_khi` | +khối `ong_lam_kho` {'chat','nhan'}; PHANH: khí acid không làm khô bằng CaO/NaOH/KOH/vôi, NH₃ không bằng CaCl₂/P₂O₅/H₂SO₄ |

## Kiểm
`kiemtra_40t.py` 30/30 · `kiemtra_40s.py` 19/19 · `kiemtra_40r2.py` 37/37 · `kiemtra_40r.py` 15/15 · `kiemtra_hinh_hoa11_chung.py` 14/14 · 15/15 · `kiemtra_hinh_hoa11_thi_nghiem.py` 12/12 · 12/12 · `kiemtra_hinh_hoa10_ch03.py` 18/18 · 8/8 · `kiemtra_hinh_hoa10_ch07.py` 2/2 · 4/4.
92 lời gọi trong các self-test cũ: 91 cho ảnh giống 40s từng byte (md5), 1 đổi có chủ đích. OB đã soi mắt mọi hình mới/vá.

**Ảnh đổi có chủ đích** (lời gọi cũ cho ảnh mới): sơ đồ có cạnh `hai_chieu`; nhãn có R′, ion viết ASCII (Hg2+, SO42-…), "- H2O", tiền tố o-/m-/p-.
Hướng dẫn AI Soạn (đã ghi trong BAN_TRICH): kim loại kiềm thả vào ống dùng `them_kim_loai`, ion có chỉ số cạnh điện tích viết `Hg2^2+`.

## Chưa làm (không chặn — các bài đã dùng dạng lời)
Dụng cụ SBT 20.28, 23.31, 24.26 (OB chưa có hình nguồn để dựng đúng; khi Hóa 12 cần sẽ vá riêng).
