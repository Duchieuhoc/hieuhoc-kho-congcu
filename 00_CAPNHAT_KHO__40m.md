# CẬP NHẬT KHO — mốc 40m (2026-12-02) — Ông Bụt (Hóa THPT)

**Template v10.60 → v10.61, nối 40l Vật Lý (`912bb16`, giữ nguyên build_dekt.js, gop_chuong.js).** AI Soạn báo thiếu hàm khi soạn Hóa 10 Chương 4 (Bài 15–16 L1); OB xác nhận khi QC.

| File | Đích | Loại |
|---|---|---|
| `hieuhoc_template.js` | gốc kho | GHI ĐÈ (v10.61) |
| `API_REFERENCE.md` | gốc kho | GHI ĐÈ (regen, 91 hàm) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40m]) |
| `00_CAPNHAT_KHO__40m.md` | gốc kho | MỚI |

## Thêm gì
- `soOxiHoa(kiHieu, so)`: số oxi hoá đặt **trên** kí hiệu, như SGK (`\overset{+3}{Fe}`). Kí hiệu và số in đứng. Dấu âm gõ ASCII `-`. Ví dụ `soOxiHoa("Fe", "+3")`, `soOxiHoa("Fe₃", "+8/3")`.
- `muiTenDK(tren, duoi, kieu)`: mũi tên phản ứng kèm điều kiện trên (và tuỳ chọn dưới). `kieu` mặc định `"→"` (vẽ ⟶ dài), hoặc `"⇌"`. Ví dụ `muiTenDK("t°, MnO₂")`, `muiTenDK("xt", "t°, p", "⇌")`.

Lý do: trước đây phải dùng `luyThua` nên số oxi hoá nằm góc phải (Fe⁺³), trông như điện tích ion, sai quy ước SGK; điều kiện phản ứng cũng nằm góc phải mũi tên.

## Tính chất
ADDITIVE. 89 hàm cũ không đổi chữ ký hay hành vi. Hai hàm mới trả `_dmath`, lồng được trong `phanSo`/`ngoac`.

## THẨM ĐỊNH OB
Dựng docx thử bằng `taoTaiLieu` + `xuatFile`: kiemMay sạch. XML đúng thứ tự CT_LimUpp (`e`, `lim`), thẻ nằm trong whitelist OMML. pandoc đọc ra `\overset{+3}{Fe}`, `\overset{t°, MnO₂}{\longrightarrow}`, `\underset{t°, p}{\overset{xt}{\rightleftharpoons}}`.

## THẦY LÀM
Giải nén vào gốc kho rồi push. Báo OB mã commit. Sau đó AI Soạn nạp lại `API_REFERENCE.md` và làm L2 Chương 4.

## Ghi chú mốc
Bản Hóa này trước đây đóng tên "40l", nhưng mốc 40l trên GitHub (`912bb16`) đã thuộc Vật Lý. Đổi tên thành **40m**, dựng lại trên nền `912bb16`; `hieuhoc_template.js` của `912bb16` giống hệt 40k nên ghép không xung đột. `build_dekt.js` nạp được với template v10.61.
