# CẬP NHẬT KHO — mốc 40h (2026-12-01) — Ông Bụt (Hóa THPT)

**Vá hiển thị, nối 40g (`82772c1`).** Phát hiện khi QC Bài 2, 3, 4 Hóa 10 Chương 1.

| File | Đích | Loại |
|---|---|---|
| `hieuhoc_template.js` | gốc kho | GHI ĐÈ (tem v10.59) |
| `API_REFERENCE.md` | gốc kho | GHI ĐÈ (regen: 89 hàm, chữ ký 0 đổi) |
| `hinh_hoa10_ch01.py` | gốc kho | GHI ĐÈ |
| `BAN_TRICH_HAM_HOA10_CH01.md` | gốc kho | GHI ĐÈ (regen) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40h]) |
| `00_CAPNHAT_KHO__40h.md` | gốc kho | MỚI |

## Sửa gì
1. `kiHieuNguyenTu`: kí hiệu nguyên tố **in đứng** như SGK (³⁵₁₇Cl, không *Cl* nghiêng). Ô số khối/số hiệu bỏ trống (đề cố ý viết thiếu, vd ¹⁶O) **không còn ô giữ chỗ** trong Word.
2. Cửa kiểm máy: thêm `m:sty` (thẻ OMML chuẩn, bị sót) vào danh sách cho phép.
3. `pho_khoi_luong`: nhận % dạng chuỗi (`"10,00"`) để in đủ chữ số như đề; vạch kề nhau tự nâng nhãn so le, khỏi chồng chữ.
4. `dang_orbital`: chữ "AO" in đứng.

## Tính chất
ADDITIVE — chữ ký hàm không đổi. Bài cũ dựng lại chỉ đẹp hơn. File template là file CHUNG: nhánh khác không cần làm gì (chỉ tem API đổi).

## THẨM ĐỊNH OB
- Dựng thử docx qua `taoTaiLieu` + `xuatFile`: cửa kiểm máy sạch; XML `<m:r><m:rPr><m:sty m:val="p"/></m:rPr>…<m:t>Cl</m:t>`; ô trống ra U+200B; lồng trong `phanSo` đúng; XML well-formed.
- Render Mg (24/25/26), Si (28/29/30), Ne, Cl: nhãn không chồng, đường dẫn không cắt chữ. `kiemtra_hinh_hoa10_ch01.py`: 9/9 hàm sạch, PHANH 7/7.

## THẦY LÀM
Giải nén vào gốc kho → push. OB tự kéo GitHub kiểm.
