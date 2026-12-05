# CẬP NHẬT KHO — mốc 40o (2026-12-05) — Ông Bụt (Hóa THPT)

**Module hình dùng chung Hóa 11, nối 40n (`444d059`).** Thầy duyệt 05/12: viết `hinh_hoa11_chung` trước rồi mới giao các bài hữu cơ Hóa 11.

| File | Đích | Loại |
|---|---|---|
| `hinh_hoa11_chung.py` | gốc kho | MỚI (9 hàm) |
| `kiemtra_hinh_hoa11_chung.py` | gốc kho | MỚI (self-test) |
| `BAN_TRICH_HAM_HOA11_CHUNG.md` | gốc kho | MỚI (tự sinh) |
| `00_MUC_LUC_HAM.md` | gốc kho | GHI ĐÈ (regen) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40o]) |
| `00_CAPNHAT_KHO__40o.md` | gốc kho | MỚI |

## Thêm gì
- `cong_thuc_khung(smiles, kieu)`: công thức cấu tạo dạng khung / thu gọn / đầy đủ từ SMILES. Máy tự bố trí hình, kiểm hoá trị từng nguyên tử và đối chiếu CTPT khai (`ctpt='C4H10O'`), vẽ đúng cis/trans, đánh số mạch chính, gộp nhóm COOH/CHO, tô đỏ nhóm chức.
- `vong_benzene(nhom_the)`: vòng benzene với nhóm thế theo vị trí 1–6, đánh số vòng. Chặn nhóm nitro (P19).
- `so_do_chuyen_hoa`, `so_do_ung_dung`: sơ đồ chuỗi/vòng kín/phân nhánh/lưới có điều kiện trên–dưới mũi tên; sơ đồ toả ứng dụng.
- `pho_IR`, `pho_MS`: phổ dựng lại theo số liệu. IR chỉ nhận đỉnh gán nhóm nằm trong Bảng 10.2 SGK (P7). MS bắt M⁺ là vạch m/z lớn nhất, không vẽ chất chứa Cl/Br (P8).
- `do_thi_duong`, `do_thi_cot`: đồ thị đường nhiều dãy (kiểm thứ tự không cắt nhau), biểu đồ cột.
- `bo_chuan_do`: bộ chuẩn độ, màu chỉ thị theo môi trường acid/base.

## Tính chất
ADDITIVE — module mới, không sửa file cũ (ngoài hai file tự sinh/nhật kí). Render bằng XeLaTeX nên chữ tiếng Việt in thẳng trong hình; máy chạy cần `texlive-xetex texlive-pictures texlive-latex-extra` (hàm báo lỗi rõ nếu thiếu xelatex).

## THẨM ĐỊNH OB
`python3 kiemtra_hinh_hoa11_chung.py`: render 14/14 ca, PHANH chặn 15/15 ca sai (hoá trị 5, lệch CTPT, vòng ngưng tụ, nitro, IR ngoài Bảng 10.2, MS có M+1, MS có Cl, đồ thị cắt nhau…). OB soi ảnh từng hàm.

## THẦY LÀM
Giải nén vào gốc kho rồi push. Báo OB mã commit. Project AI Soạn nạp thêm `BAN_TRICH_HAM_HOA11_CHUNG.md`.
