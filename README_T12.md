# KHUÔN RA ĐỀ THPT — Toán 10–12 (khung 12/4/6 TN) · HH2627

Thực thi `CHUAN_RA_DE_CHUNG_HH2627` cho cấp THPT. Mẫu chuẩn: Toán 12 HK I.

## Thành phần
- `gen_t12_v2.py` — sinh phần ĐẠI SỐ (ngân hàng dạng gắn mức; độ khó tăng dần 01→10; 2 đề cuối nâng cao; **giải-lại-mù sympy**). Chạy ra bảng ma trận QC.
- `render_t12.py` — render base Đại (HS+GV) ra docx thô (đủ marker cho chuẩn hoá); câu Hình để chỗ.
- `merge_t12_v2.py` — ghép base Đại + base Hình (OB Hình nộp `t12hinh_v2/CKI_T12_DE0X_HINH__{HS,GV}.docx`) theo SỐ CÂU.
- `chuan_hoa_de.py` — chuẩn hoá trình bày (đã có TEN_PHAN Toán 10/11/12).

## Quy trình chạy (10 đề)
1. `python3 gen_t12_v2.py` → xem ma trận: mức không giảm · không lặp quá ngưỡng · `kiem_sympy` ĐẠT.
2. `python3 render_t12.py` → `out_t12/` (20 file base Đại).
3. Nhận base Hình v2 từ OB Hình → `t12hinh_v2/`.
4. `python3 merge_t12_v2.py` → `out_t12full/` (20 file đề đầy đủ).
5. Chuẩn hoá từng file:
   `python3 chuan_hoa_de.py <in> <out> --mon "Toán 12" --ki I --diem "I=3,0;II=4,0;III=3,0"`
6. QC cuối: đủ 22 câu/đề · đếm oMath (xem bằng Word, LibreOffice nuốt OMML).

## Thêm lớp 10/11
Chép `gen_t12_v2.py`, thay ngân hàng dạng theo chương trình lớp; `render_t12`/`merge_t12` dùng lại. Barem giữ `I=3,0;II=4,0;III=3,0`.

## Phụ thuộc: `pip install sympy python-docx`
