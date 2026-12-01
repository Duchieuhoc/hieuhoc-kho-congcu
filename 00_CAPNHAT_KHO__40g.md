# CẬP NHẬT KHO — mốc 40g (2026-12-01) — Ông Bụt (Hóa THPT)

**Thêm 1 hàm vào template, nối 40f (`c0f2bc4`).** `hieuhoc_template.js` v10.57 → **v10.58**: thêm `kiHieuNguyenTu(kiHieu, soKhoi, soHieu)` — kí hiệu nguyên tử ᴬ_Z X (số khối trên-trái, số hiệu dưới-trái), công thức Word thật (OMML). Bài 2 Hóa 10 (đồng vị, kí hiệu nguyên tử) dùng dày đặc; thiếu hàm này thì B02 bị chặn.

| File | Đích | Loại |
|---|---|---|
| `hieuhoc_template.js` | gốc kho | GHI ĐÈ (+1 hàm, +1 dòng import, tem v10.58) |
| `API_REFERENCE.md` | gốc kho | GHI ĐÈ (regen `sinh_apiref.js`: 89 hàm) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40g]) |
| `00_CAPNHAT_KHO__40g.md` | gốc kho | MỚI |

## Tính chất
- **ADDITIVE** — 88 hàm cũ không đổi. Bài cũ dựng lại không ảnh hưởng.
- Hàm dựng tay đúng thứ tự chuẩn OOXML (sub · sup · e). Không dùng lớp có sẵn của thư viện `docx` vì lớp đó xuất sai thứ tự (Word có thể đòi sửa file).
- **File CHUNG mọi nhánh:** sau khi push, các Project khác (Toán, Vật lý, Hóa THCS…) nạp lại `API_REFERENCE.md` v10.58 khi tiện — không gấp, vì không hàm cũ nào đổi.

## THẨM ĐỊNH OB
- Dựng thử docx qua `taoTaiLieu` + `xuatFile`: cửa kiểm máy sạch; XML ra `<m:sPre><m:sPrePr/><m:sub>17</m:sub><m:sup>35</m:sup><m:e>Cl</m:e></m:sPre>`; pandoc đọc lại đúng ${}^{35}_{17}\mathrm{Cl}$; lồng trong `phanSo` ra đúng.

## THẦY LÀM
Giải nén vào gốc kho → push. OB tự kéo GitHub kiểm, không cần báo SHA.
