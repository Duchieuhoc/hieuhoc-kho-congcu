# CẬP NHẬT KHO — mốc 40k (2026-12-02) — Ông Bụt (Hóa THPT)

**Vá hình Hóa 10 Chương 3, nối 40j (`d8fd015`).** Phát hiện khi QC L2 Bài 14 (đề 45B, công thức Lewis của CO).

| File | Đích | Loại |
|---|---|---|
| `hinh_hoa10_ch03.py` | gốc kho | GHI ĐÈ |
| `kiemtra_hinh_hoa10_ch03.py` | gốc kho | GHI ĐÈ (+1 ca CO) |
| `BAN_TRICH_HAM_HOA10_CH03.md` | gốc kho | GHI ĐÈ (regen, thêm 1 câu) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40k]) |
| `00_CAPNHAT_KHO__40k.md` | gốc kho | MỚI |

## Sửa gì
`cong_thuc_electron`: CO được khai bằng 2 dòng trên cùng một cặp nguyên tử, `(0,1,2)` và `(1,0,'cho')`. Khi đó máy vẽ một bó 3 vạch, vạch mang mũi tên nằm ngoài cùng. Trước đây vạch cho – nhận vẽ đè vào giữa liên kết đôi nên hình rối, và kiểu `'electron'` thì các chấm chồng lên nhau.

## Tính chất
ADDITIVE, chữ ký hàm không đổi. Đã so 30 chất mẫu × 3 kiểu = 90 hình: ảnh giống 40j từng byte. Chỉ hình có khai trùng cặp nguyên tử mới đổi.

## THẨM ĐỊNH OB
`kiemtra_hinh_hoa10_ch03.py`: render 18/18, PHANH 8/8. Soát mắt CO (lewis, cau_tao, electron; nằm ngang, dọc, khai đảo thứ tự): sạch.

## THẦY LÀM
Giải nén vào gốc kho, rồi push. Báo OB mã commit để OB điền vào hồ sơ lưu bài B14.
