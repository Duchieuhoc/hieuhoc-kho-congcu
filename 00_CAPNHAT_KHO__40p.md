# CẬP NHẬT KHO — mốc 40p (2026-12-05) — Ông Bụt (Hóa THPT)

**Module dụng cụ thí nghiệm Hóa 11, nối 40o.** Cần 40o (`hinh_hoa11_chung.py`) có trên kho trước hoặc cùng lượt push.

| File | Đích | Loại |
|---|---|---|
| `hinh_hoa11_thi_nghiem.py` | gốc kho | MỚI (4 hàm) |
| `kiemtra_hinh_hoa11_thi_nghiem.py` | gốc kho | MỚI (self-test) |
| `BAN_TRICH_HAM_HOA11_THI_NGHIEM.md` | gốc kho | MỚI (tự sinh) |
| `00_MUC_LUC_HAM.md` | gốc kho | GHI ĐÈ (regen) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40o] +[40p]) |
| `00_CAPNHAT_KHO__40p.md` | gốc kho | MỚI |

## Thêm gì
- `ong_nghiem`: dãy ống nghiệm cho mọi thí nghiệm nhận biết của Hóa 11. Gồm hai lớp chất lỏng (hexane/nước bromine, benzene/KMnO₄), kết tủa đỏ gạch, gương bạc Tollens, nhỏ giọt, sục khí, ba ống ngâm nước đá/nước nóng (cân bằng NO₂/N₂O₄), đun.
- `lien_ket_hydrogen`: nước, alcohol, phenol, acid dạng chuỗi và dimer, alcohol–nước, NH₃.
- `thang_ph`: thang pH 0–14 có đánh dấu.
- `bo_tach_chat`: chưng cất, đun hồi lưu, chiết, lọc, ống dẫn hứng sản phẩm trong nước đá (điều chế ester).

## Tính chất
ADDITIVE, chữ tiếng Việt in thẳng (XeLaTeX).

## THẨM ĐỊNH OB
`python3 kiemtra_hinh_hoa11_thi_nghiem.py`: render 9/9, PHANH chặn 10/10. Chạy lại sạch trên bản kho GitHub mới tải + 40o.

## THẦY LÀM
Giải nén vào gốc kho (sau hoặc cùng 40o) rồi push. Báo OB mã commit.
