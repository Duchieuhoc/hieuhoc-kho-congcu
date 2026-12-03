# CẬP NHẬT KHO — mốc 40n (2026-12-02) — Ông Bụt (Hóa THPT)

**Template v10.61 → v10.62, nối 40m (`564b78f`).** AI Soạn báo khi soạn Hóa 10 Chương 5 (Bài 17–18 L1); OB xác nhận khi QC.

| File | Đích | Loại |
|---|---|---|
| `hieuhoc_template.js` | gốc kho | GHI ĐÈ (v10.62) |
| `API_REFERENCE.md` | gốc kho | GHI ĐÈ (regen, 92 hàm) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40n]) |
| `00_CAPNHAT_KHO__40n.md` | gốc kho | MỚI |

## Thêm gì
- `kiHieuEnthalpy(loai, chuan)`: kí hiệu Δ_r H°_298 (loai `"r"`), Δ_f H°_298 (`"f"`) trong **một** công thức. Nhãn r/f, chữ "o" và 298 in đứng như SGK, H nghiêng. `chuan=false` cho Δ_r H trơn.
- `chiSoDuoi(coSo, chiSo, opts)`: thêm `opts.dung = true` để in đứng chỉ số là nhãn chữ (E_b).

Lý do: trước đây ghép `chiSoDuoi("Δ","r") + kyHieuToHop("H","298","o")` thì r, f, b, o in nghiêng như biến toán, và Δ_r với H là hai khối công thức rời nhau.

## Tính chất
ADDITIVE. `chiSoDuoi` không truyền `opts` cho XML giống 40m từng byte (OB đã so). 91 hàm cũ không đổi hành vi.

## THẨM ĐỊNH OB
Dựng docx thử bằng `taoTaiLieu` + `xuatFile`: kiemMay sạch. pandoc đọc ra `\Delta_{r}H_{298}^{o}`, `\Delta_{f}H_{298}^{o}`, `\Delta_{r}H`, `E_{b}`; lồng trong `phanSo` được.

## THẦY LÀM
Giải nén vào gốc kho rồi push. Báo OB mã commit. AI Soạn nạp lại `API_REFERENCE.md` trước khi làm L2 Chương 5.
