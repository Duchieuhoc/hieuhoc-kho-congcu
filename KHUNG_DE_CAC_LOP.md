# KHUNG ĐỀ THEO LỚP — HH2627 (bảng cấu hình chung)
*Tầng 3 của `CHUAN_RA_DE_CHUNG_HH2627`. Engine + luật chung; bảng này khai KHUNG riêng từng lớp.*
*Barem THCS trích từ `README_BORADE_v2_4LOP`; THPT theo định dạng thi tốt nghiệp (GDPT 2018).*

| Lớp | Cấp | Cấu trúc phần | Barem (`--diem`) | Tỉ lệ Số-Đại / Hình |
|---|---|---|---|---|
| 6 | THCS | I. TN nhiều lựa chọn · II. Đúng/Sai · III. Trả lời ngắn · **IV. Tự luận** | `I=3,0;II=2,0;III=2,0;IV=3,0` | 5,5 / 4,5 |
| 7 | THCS | I. TN khách quan · **II. Tự luận** | `I=3,0;II=7,0` | 5,75 / 4,25 |
| 8 | THCS | I. TN khách quan · **II. Tự luận** | `I=3,0;II=7,0` | 6,75 / 3,25 |
| 9 | THCS | I. TN chọn đáp án · II. Đúng/Sai · III. Trả lời ngắn · **IV. Tự luận** | `I=1,5;II=1,0;III=0,5;IV=7,0` | 5,5 / 4,5 |
| **10–12** | **THPT** | **I. TN 12 câu · II. Đúng/Sai 4 câu · III. Trả lời ngắn 6 câu — 100% TN, KHÔNG tự luận** | `I=3,0;II=4,0;III=3,0` (IV=0) | theo chương/kỳ (HK1 lớp 12: **5,0 / 5,0**) |

## Chi tiết khung THPT (10–12) — "12/4/6"
- **Phần I** — 12 câu × 0,25 = 3,0đ · chủ yếu NB–TH, ít VD · **KHÔNG hình/bảng** (Điều 25.1).
- **Phần II** — 4 câu Đúng/Sai (4 ý/câu), lũy tiến 0,1/0,25/0,5/1,0 = 4,0đ · 4 ý tăng dần NB→VDC · trộn vị trí ý sai.
- **Phần III** — 6 câu trả lời ngắn × 0,5 = 3,0đ · VD–VDC · câu cuối chạm nâng cao.
- **Số câu mỗi mức** chốt khi dựng từng đề; phân công Số-Đại ↔ Hình theo ma trận chương/kỳ (file phối hợp riêng).

## Ghi chú
- Số câu chi tiết mỗi phần của THCS: xem trực tiếp `gen_t6/t7/t8/t9_v2.py` (nguồn thi hành).
- `chuan_hoa_de.py` `TEN_PHAN` cần có khoá cho mỗi khung; THPT thêm: I "TRẮC NGHIỆM NHIỀU LỰA CHỌN" · II "TRẮC NGHIỆM ĐÚNG/SAI" · III "TRẢ LỜI NGẮN".
