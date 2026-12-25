# CẬP NHẬT KHO — 2026-12-25 · Cửa quét đề + đồng bộ công cụ ra đề

**Người đề xuất:** OB_DS_THPT · **Người đẩy:** Giám đốc (commit/push — file chung) · **Gộp 3 thay đổi của phiên.**

---

## 1. `chuan_hoa_de.py` — VÁ căn cột (đo cả OMML)
- Hàm `_opt_rat_dai`: đo bề rộng phương án DÀI NHẤT **kể cả chữ trong công thức OMML** (`m:t`), **bỏ qua câu dẫn** trước marker A. → công thức ngắn **4 cột**, nghiệm/mệnh đề dài **1 cột** (đúng §3 CHUAN_TRINHBAY).
- *(Thay bản cũ đo `len(p.text)` → phình → xếp nhầm 1 cột.)*

## 2. `cua_quet_hinh.py` — VÁ nhận mọi chương
- Thêm `_lop_hinh(mod)`: tìm lớp Hình tổng quát (`Hinh` THCS lẫn `HinhHH11CH04`/`HinhDS…` THPT).
- *(Bản cũ cứng `mod.Hinh` → CRASH trên mọi module THPT. Nay `--kho hinh_<chương>` chạy mọi lớp 10/11/12.)*
- Đã test: `cua_quet_hinh.py render_hinh_t11.py --kho hinh_hh11_ch04` → ✅ SẠCH.

## 3. `cua_quet_de.py` — MỚI: CỬA QUÉT ĐỀ (song sinh cua_quet_hinh)
Hậu kiểm markdown nguồn TRƯỚC khi build docx — ép CHUAN_TRINHBAY §5/§5.6/§5bis + QC cấu trúc.

**Dùng:**
```
python3 cua_quet_de.py <de.md> [--khung "I=12;II=2;III=4;IV=3"] [--hs <hs.md>]
```
Mã thoát: 0 sạch · 1 lỗi cứng · 2 lỗi dùng.

**Chặn cứng (■):** nhãn sai (`→ **Đáp:`, `Lời giải.`, `ĐA`…) · dính đoạn dẫn↔phương án↔đáp án (§5.6) · nhãn mặt phẳng bọc `$(ABD)$` (§5) · thiếu marker **A.**…**D.** · đáp án Phần I không hợp lệ · Đ/S không đủ 4 ý · lệch khung · HS lộ đáp án / HS↔GV lệch số câu.
**Cảnh báo (▲):** đáp án Phần I lệch cân bằng / 4 câu đầu thẳng A-B-C-D (QC ⑨) · 4 phương án trùng trong câu (QC ①).

**Khung tham chiếu (truyền `--khung`):**
- Tốt nghiệp / HK lớp 12: `I=12;II=4;III=6` (100% TN)
- HK lớp 10–11: `I=12;II=2;III=4;IV=3`
- Kiểm tra 45′ THPT: `I=8;II=2;III=4;IV=2`

**Kiểm chứng:** quét 10 đề HK1 Toán 11 (GV+HS) → 10/10 ✅ SẠCH; đề cố tình lỗi → bắt đủ 8 lỗi (dính đoạn, nhãn sai, `$(ABD)$`, thiếu ý Đ/S, lệch khung, phương án trùng).

---

## QUY TRÌNH ÁP (gắn cửa quét vào luồng — chống "mỗi người một cách")
1. OB soạn đề md theo CHUAN_TRINHBAY §5/§5.6.
2. **Trước khi build:** `cua_quet_de.py <de.md> --khung … --hs …` = **0** mới build.
3. Phần Hình: `cua_quet_hinh.py <render_*.py> --kho hinh_<chương>` = **0** mới nộp.
4. Build docx: pandoc + `chuan_hoa_de.py`.
→ Cả 4 Project / mọi lớp qua cùng 2 cửa → ra đề một chuẩn.

## VIỆC CỦA GIÁM ĐỐC
Thay 3 file trên trong repo `hieuhoc-kho-congcu` → commit → push → bump `00_KHO_VERSION.txt`. Một-máy-sửa file chung. (Gói này THAY gói `CAPNHAT_KHO__chuan_hoa_de__cancot_OMML` gửi trước — đã gộp.)
