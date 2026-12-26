# CẬP NHẬT KHO — đợt Toán 6 CKI (2026-12-26)

Đưa các file dưới lên repo `hieuhoc-kho-congcu`. **File chung là ĐÈ, không merge** — clone bản mới nhất, thay file, commit; một thời điểm chỉ một máy sửa.

## 1. BẮT BUỘC đè — luật đã sửa
| File trong gói | Đặt ở kho | Việc |
|---|---|---|
| `QUY_TAC_RADE_HH2627.md` | gốc repo (đè file cùng tên) | Mục 2 (độ khó ĐỒNG ĐỀU), Mục 4 (gói HSG 3–5 đề, khó đều toàn đề), QC cửa 2–3, Mục 6. Nhớ đè sang cả 4 Project. |

## 2. THÊM MỚI — bộ generator đề Toán 6 khung mới (I.TN 3 phần con + II.TL 7đ)
Đặt vào kho (cạnh `gen_tN_v2.py`):
| File | Vai trò |
|---|---|
| `generator_T6_CKI/gen_bo_t6.py` | Sinh 10 đề bộ chính (ngân hàng dạng Số/Hình + tự luận, xoay vòng, cân đáp án P1). |
| `generator_T6_CKI/gen_hsg_t6.py` | Sinh 5 đề HSG (khó đều, đúng/sai = tính chất số). |
| `generator_T6_CKI/figures_t6.py` | Vẽ hình parametrized (HCN/vuông/thoi/bình hành; ruộng/sân/nền có cổng/lối đi). |
| `generator_T6_CKI/postproc_t6.py` | Hậu xử lý docx khung mới (bảng đúng/sai, căn cột, chrome). |

## 3. TÙY CHỌN đè — thư viện trình bày
| File | Lưu ý |
|---|---|
| `chuan_hoa_de.py` | **Bản mới hơn** bản đang có trên kho (có thêm `_rebold_markers`, `_so_cot`, `_ins_2cot`…). `postproc_t6.py` CẦN bản này mới chạy. Chỉ đè khi đã kiểm bản kho cũ không có script nào phụ thuộc kiểu khác — nếu ngại, để `chuan_hoa_de.py` cạnh generator_T6_CKI/ thay vì đè bản gốc. |

## 4. Không đưa lên kho
Sản phẩm 2 bộ đề + gói lưu bài `TAISUDUNG_T6_HKI_v3.zip` → lưu kho tài liệu/đợt, KHÔNG vào repo tool (theo mục 7.3: lưu bài là gói, không lập kho nguồn tập trung).
