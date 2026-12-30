# CẬP NHẬT KHO — chuan_hoa_de.py (gộp + bổ sung THPT) · 2026-12-30
OB_DS_THPT đề xuất → Giám đốc push. **File này THAY cả `chuan_hoa_de.py` cũ lẫn `chuan_hoa_de__BANVA_30-12.py`** (gộp 2 nhánh làm một).

## Gốc "nhìn chưa đạt" của đề THPT = 3 lỗi đã vá:
1. **2 nhánh lệch:** bản cũ có vá căn cột OMML nhưng thiếu header mới; BANVA có header mới nhưng mất vá căn cột → đề THPT dùng BANVA bị phương án công thức tràn. → ĐÃ GỘP: `_so_cot` nay đo cả `m:t` (OMML), bỏ câu dẫn.
2. **TEN_PHAN thiếu TOÁN 10/11/12** → đề THPT không được bung tên phần → mất ghi điểm + dòng dẫn + **bảng Đúng/Sai**. → ĐÃ THÊM 10/11/12.
3. **Thiếu dòng dẫn chuẩn** (in nghiêng dưới tên phần) → thêm hàm `them_dong_dan` (tự chèn theo khung CV7991).

## Gọi (CV7991 THPT):
pandoc -f markdown-fancy_lists de.md -o b.docx
python3 -I chuan_hoa_de.py b.docx out.docx --mon "Toán 11" --ki I --loai giữa|cuối --diem "I=3,0;II=2,0;III=2,0;IV=3,0"
zip -d out.docx '*/'

## Kiểm: Giữa HK1 Toán 11 đề 01 (GV+HS) render đạt chuẩn; cửa quét đề SẠCH; đáp số sympy ĐẠT 0 lỗi.
