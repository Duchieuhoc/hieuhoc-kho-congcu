# BỘ CÔNG CỤ RA ĐỀ CUỐI HK I v2 — 4 LỚP THCS (HH2627)

Trọn bộ công cụ sinh + ghép + chuẩn hóa đề cuối HK I Toán 6–9 theo `QUY_TAC_RADE_HH2627`. Mỗi lớp ra 10 đề: hết na ná, có VDC, độ khó tăng dần, bản HS/GV đồng nhất.

## Thành phần

**Dùng chung:**
- `gen_khung.py` — khung ra đề (dang, rise, hai_de_cuoi, opts4, ma_tran, qc_cautruc).
- `chuan_hoa_de.py` — chuẩn hóa trình bày + lời giải GV (4/2/1 cột, đồng bộ nhãn).

**Theo lớp (generator phần Đại/Số + merge ghép Hình):**
| Lớp | Generator | Merge | Khung đề |
|---|---|---|---|
| 6 | `gen_t6_v2.py` | `merge_t6_v2.py` | CV7991 4 phần · Số 5,5 / Hình 4,5 |
| 7 | `gen_t7_v2.py` | `merge_t7_v2.py` | CV 2026-2027 2 phần · Đại 5,75 / Hình 4,25 |
| 8 | `gen_t8_v2.py` | `merge_t8_v2.py` | CV 2026-2027 2 phần · Đại 6,75 / Hình 3,25 |
| 9 | `gen_t9_v2.py` | `merge_t9_v2.py` | CV 2026-2027 TN hỗn hợp 4 phần · Đại 5,5 / Hình 4,5 |

## Quy trình chạy lại một lớp (ví dụ lớp N)

1. **Sinh + QC phần Đại:** `python3 gen_tN_v2.py` → in bảng ma trận dạng, xác nhận mức không giảm + không trùng.
2. **Nhận base Hình v2** từ OB Hình → thư mục `tNhinh_v2new/` (tên `CKI_TN_DE0X_HINH__HS/GV.docx`).
3. **Ghép:** `python3 merge_tN_v2.py` → `out/tNfull_v2/` (20 file).
4. **Chèn biểu đồ** (lớp có Bài thống kê: 7, 8, 9) qua marker `@@CHART@@`.
5. **Chuẩn hóa từng file:** `python3 chuan_hoa_de.py <in> <out> --mon "Toán N" --ki I --diem "<barem>"`
   - Toán 6: `"I=3,0;II=2,0;III=2,0;IV=3,0"`
   - Toán 7/8: `"I=3,0;II=7,0"`
   - Toán 9: `"I=1,5;II=1,0;III=0,5;IV=7,0"`
6. **QC cuối:** đủ số câu/bài mỗi phần, công thức OMML còn đủ (đếm oMath bằng lxml — LibreOffice không hiển thị OMML, xem bằng Word).

## Thêm dạng / sửa ngân hàng

Mở `gen_tN_v2.py`, viết hàm sinh dạng mới gắn `@dang("NB"/"TH"/"VD"/"VDC")`, thêm vào nhóm vị trí tương ứng. Chạy lại bước 1 để QC. Khung tự lo ép độ khó + xoay vòng + 2 đề cuối nâng cao.

---

*© Hệ thống Phát triển Nguồn lực Hiếu Học — HH2627. Đợt chuẩn hóa đề cuối HK I 6-9 (2026-12-18).*
