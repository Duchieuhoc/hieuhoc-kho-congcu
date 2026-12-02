# CẬP NHẬT KHO — mốc 40j (2026-12-02) — Ông Bụt (Hóa THPT)

**Vá hình Hóa 10 Chương 3, nối 40i (`c5d3447`).** Phát hiện khi QC L1 Bài 10–14.

| File | Đích | Loại |
|---|---|---|
| `hinh_hoa10_ch03.py` | gốc kho | GHI ĐÈ |
| `kiemtra_hinh_hoa10_ch03.py` | gốc kho | GHI ĐÈ (+2 ca render, +1 ca PHANH) |
| `BAN_TRICH_HAM_HOA10_CH03.md` | gốc kho | GHI ĐÈ (regen) |
| `00_MUC_LUC_HAM.md` | gốc kho | GHI ĐÈ (đổi 2 dòng hàm ch03) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40j]) |
| `00_CAPNHAT_KHO__40j.md` | gốc kho | MỚI |

## Sửa gì
1. `ki_hieu_electron(..., ghep_cap=None)`: He tự vẽ **một cặp** electron; `ghep_cap=True` cho nhóm IIA (Be, Mg, Ca…) vẽ 2 e thành một cặp như SGK Bảng 10.1. Mặc định nhóm IIA vẫn 2 chấm đơn như cũ. PHANH: `ghep_cap=True` chỉ khi `so_e = 2`.
2. `cong_thuc_electron(kieu='lewis')`: liên kết cho – nhận nay vẽ **mũi tên** từ nguyên tử cho (SO₂, SO₃, ClO₃⁻, NH₄⁺, CO…), như quy ước SBT. Trước đây chỉ `'cau_tao'` có mũi tên.

## Tính chất
ADDITIVE, tham số mới có mặc định. Không đụng template JS nên API_REFERENCE không đổi. Bài cũ dựng lại: He đổi thành 1 cặp; Lewis có cho – nhận đổi gạch thành mũi tên.

## THẨM ĐỊNH OB
`kiemtra_hinh_hoa10_ch03.py`: render 17/17, PHANH 8/8. Soát mắt He, Be(ghep_cap), Mg mặc định, O, SO₂/SO₃/ClO₃⁻/NH₄⁺ (lewis và cau_tao), H₂O: sạch.

## THẦY LÀM
Giải nén vào gốc kho → push. Báo OB mã commit để AI Soạn dựng lại B10, B14 trên 40j.
