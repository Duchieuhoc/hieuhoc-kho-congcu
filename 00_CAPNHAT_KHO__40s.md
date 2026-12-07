# CẬP NHẬT KHO 40s — vá hình Hóa 11 sau QC đợt 2 L1
Nối sau: **40r-2 `a26903b`**. OB Hóa THPT · 07/12/2026.

## Thầy làm
Chép đè 14 file vào gốc repo `hieuhoc-kho-congcu`, commit, push:
`hinh_hoa10_ch03.py` · `hinh_hoa10_ch07.py` · `hinh_hoa11_ch02.py` · `hinh_hoa11_chung.py` · `hinh_hoa11_thi_nghiem.py` · `kiemtra_40s.py` (MỚI) ·
`BAN_TRICH_HAM_HOA10_CH03.md` · `BAN_TRICH_HAM_HOA10_CH07.md` · `BAN_TRICH_HAM_HOA11_CH02.md` · `BAN_TRICH_HAM_HOA11_CHUNG.md` · `BAN_TRICH_HAM_HOA11_THI_NGHIEM.md` ·
`00_MUC_LUC_HAM.md` · `00_KHO_VERSION.txt` · `00_CAPNHAT_KHO__40s.md` (`40s.diff` chỉ để tham khảo, không cần đưa lên).
Commit gợi ý: `40s: va hinh Hoa 11 (Lewis cho-nhan gach don, cis/trans nghieng, ethylene 120, truc OXH theo gia tri, GHS an mon, da bot, loi cuon hoi nuoc, mui ten khi, ngoac ion)`.
Push xong báo OB mã commit — OB `fetch` + `cmp` rồi ghi mốc.

## Đã vá
| Lỗi (bài lộ) | Hàm | Cách vá |
|---|---|---|
| Lewis HNO₃ vẽ mũi tên thay vì gạch đơn (B06) | `hinh_hoa10_ch03.cong_thuc_electron` | +`mui_ten_cho=False` → gạch đơn; mặc định giữ mũi tên (Hóa 10 không đổi) |
| Nhãn cis-/trans- in đứng (B16a) | `dong_phan_hinh_hoc`, `cong_thuc_khung` (ten) | tiền tố cis/trans/E/Z in nghiêng |
| Ethylene đầy đủ vẽ góc 90° (B16a) | `cong_thuc_khung` kieu `day_du` | C sp² mang 2 H: H toả ±120° |
| Trục số oxi hoá chia đều (B04, B07) | `truc_so_oxi_hoa` | `chia='gia_tri'` (mặc định mới) đặt mốc theo giá trị + vạch nhỏ số trung gian; `chia='deu'` giữ kiểu cũ |
| Thiếu mũi tên khí vào (B07 H6), bình úp khó đọc (B05 H6) | `so_do_dieu_che_khi` | bình thu / ống thử đứng một mình có mũi tên đỏ "khí" ở đầu ống dẫn |
| Chưng cất thiếu đá bọt, thiếu nhãn (B11) | `bo_tach_chat` chung_cat / phân đoạn | luôn vẽ đá bọt; khoá nhãn tuỳ chọn `da_bot`, `binh_cau`, `nguon_nhiet` |
| Lôi cuốn hơi nước: ống không cắm tới đáy, nhãn đè (B11) | `bo_tach_chat` loi_cuon_hoi_nuoc | ống vẽ sau bình, cắm sát đáy; nhãn hơi ra một dòng phía trên |
| Biểu tượng ăn mòn thô (B08a) | `bieu_tuong_ghs('an_mon')` | vẽ lại theo GHS05 |
| "sul-furic" ngắt gạch nối (B07, B08b…) | `so_do_ung_dung` | tắt ngắt gạch trong ô |
| NH₄⁺ không có ngoặc ion (B05) | `hinh_hoc_phan_tu` | +`dien_tich` → ngoặc vuông + điện tích |

## Kiểm
`kiemtra_40s.py` 19/19 · `kiemtra_40r2.py` 37/37 · `kiemtra_40r.py` 15/15 · `kiemtra_hinh_hoa11_chung.py` 14/14 · 15/15 · `kiemtra_hinh_hoa11_thi_nghiem.py` 12/12 · 12/12 · `kiemtra_hinh_hoa10_ch03.py` 18/18 · 8/8 · `kiemtra_hinh_hoa10_ch07.py` 2/2 · 4/4.
13 lời gọi ngoài phạm vi vá (Lewis mặc định, SO₂, dphh a/b/c/d, but-2-ene/ethane đầy đủ, limonene, trục chia đều, GHS độc/dễ cháy, NH₃ chóp, chuỗi điều chế Cl₂, hồi lưu, chiết) cho ảnh giống 40r-2 từng byte. OB đã soi mắt mọi hình vá.

**Ảnh đổi có chủ đích** (lời gọi cũ cho ảnh mới): trục OXH (mặc định theo giá trị), ethylene/=CH₂ đầy đủ, nhãn cis/trans, chưng cất (thêm đá bọt), lôi cuốn hơi nước, GHS ăn mòn, ô ứng dụng (không ngắt gạch), bình thu đứng một mình (thêm mũi tên).

## Chưa làm (không chặn bài nào — các bài đã dùng dạng lời)
Phân tử S₈, tinh thể sulfur, bình làm khô chất rắn (SBT 7.16), chấm liên kết hydrogen giữa phân tử H₂SO₄; dụng cụ SBT 20.28, 23.31, 24.26.
