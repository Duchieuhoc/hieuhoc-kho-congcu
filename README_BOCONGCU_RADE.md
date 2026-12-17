# BỘ CÔNG CỤ RA ĐỀ HH2627 — hướng dẫn nhanh

Hai công cụ thực thi `QUY_TAC_RADE_HH2627.md` + `CHUAN_TRINHBAY_DE_TOAN_HH2627.md`.

## 1. `gen_khung.py` — khung chung ra đề (mọi lớp/môn import)

Mỗi lớp **chỉ khai báo ngân hàng dạng**; khung lo ép độ khó, xoay vòng, 2 đề cuối nâng cao, QC.

```python
from gen_khung import dang, rise, hai_de_cuoi, opts4, ma_tran, qc_cautruc
import random

# 1) Viết hàm sinh dạng, gắn mức:
@dang("NB")
def tn_canbac2(r): ...        # trả dict câu hỏi + đáp án
@dang("VD")
def tn_sosanh(r): ...
@dang("VDC")
def b3_cano(r): ...           # dạng nâng cao, ngoài chương trình

# 2) Gom nhóm theo vị trí:
TN_C1 = [tn_canbac2, tn_pt2an, tn_dkxd, tn_sosanh]
B3_thuong, B3_nangcao = [b3_ve, b3_hcn], [b3_cano]

# 3) Trong blocks(k): bốc dạng
def blocks(k):
    r=random.Random(2000+k)
    c1 = rise(TN_C1, k, salt=11)(r)                 # mức tăng dần theo k
    b3 = hai_de_cuoi(B3_thuong, B3_nangcao, k, 51)(r)  # 2 đề cuối dùng nâng cao
    ...

# 4) QC bắt buộc trước khi giao:
ma_tran({"TN-C1":TN_C1, "Bài 3":(B3_thuong,B3_nangcao)})   # in bảng + kiểm mức không giảm
qc_cautruc(blocks, 10, can_co=["c1","b3",...])             # kiểm đủ khối
```

**Khung tự bảo đảm:** mức không giảm 01→10 · trong cùng mức xoay dạng (chống na ná) · 2 đề cuối nâng cao · cảnh báo nếu một dạng lặp quá ~4/10.

Chạy `python3 gen_khung.py` để xem demo bảng ma trận mẫu.

## 2. `chuan_hoa_de.py` — chuẩn hóa trình bày + lời giải GV (nâng cấp)

Một lệnh, chuẩn hóa mọi bản thô về đúng mẫu HH2627:

```
python3 chuan_hoa_de.py <in.docx> <out.docx> --mon "Toán 9" --ki I --diem "I=1,5;II=1,0;III=0,5;IV=7,0"
```

Tự lo: khối đầu · header/footer · ghi điểm từng phần · bảng Đúng/Sai · **phương án 4/2/1 cột theo độ dài** · **đồng bộ nhãn lời giải GV** (`Đáp án: X.` / `Lời giải:`, thêm dấu chấm, dẹp biến thể `Lời giải.`/`ĐA`/`→ Đ/S`). Idempotent — chạy lại nhiều lần không hỏng.

> **Lưu ý:** LibreOffice không hiển thị công thức OMML (xem bằng Word). Kiểm công thức bằng đếm oMath (lxml), không tin bản PDF của soffice.
