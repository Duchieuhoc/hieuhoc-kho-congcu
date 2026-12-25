#!/usr/bin/env python3
# kiemtra_cua_quet_de.py — SELF-TEST cho cua_quet_de.py (chống công cụ trôi khỏi chuẩn).
# Chạy: python3 kiemtra_cua_quet_de.py   → in PASS/FAIL, mã thoát 0/1.
import sys, tempfile, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cua_quet_de as Q

KHUNG = {'I': 2, 'II': 1, 'III': 1, 'IV': 1}

DE_TOT = """ĐỀ SỐ 01
PHẦN I.

**Câu 1.** Giá trị của biểu thức bằng

**A.** $\\dfrac{1}{2}$. **B.** 1. **C.** 2. **D.** 3.

Đáp án: B.

**Câu 2.** Mặt phẳng nào song song với đường thẳng?

**A.** (ABD). **B.** (BCD). **C.** (SAB). **D.** (SCD).

Đáp án: A.

PHẦN II.

**Câu 1.** Cho hình chóp S.ABCD.

a) Mệnh đề thứ nhất.
b) Mệnh đề thứ hai.
c) Mệnh đề thứ ba.
d) Mệnh đề thứ tư.

Đáp án: a) Đ, b) S, c) Đ, d) S.

PHẦN III.

**Câu 1.** Tính giới hạn.

Đáp án: 5.

PHẦN IV.

**Bài 1.** *(1,0đ)* Giải phương trình.

Lời giải: Biến đổi và kết luận. Vậy nghiệm là 2.
"""

DE_LOI = """PHẦN I.

**Câu 1.** Giá trị bằng **A.** $\\dfrac{1}{2}$. **B.** 1. **C.** 2. **D.** 3.
→ **Đáp: A.**

**Câu 2.** Mặt phẳng nào?

**A.** $(ABD)$. **B.** $(SAD)$. **C.** $(SBC)$. **D.** $(SBC)$.
Đáp án: B.

PHẦN II.

**Câu 1.** Cho hình chóp.

a) Mệnh đề 1.
b) Mệnh đề 2.
c) Mệnh đề 3.
Đáp án: a) Đ, b) S, c) Đ.
"""

def _quet(text, khung):
    f = tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8')
    f.write(text); f.close()
    try:
        return Q.quet(f.name, khung)
    finally:
        os.unlink(f.name)

def main():
    fails = []

    # 1) Đề tốt PHẢI sạch (0 lỗi cứng)
    loi, canh, dem = _quet(DE_TOT, KHUNG)
    if loi: fails.append(f"DE_TOT phải SẠCH nhưng có lỗi: {loi}")
    if dem != {'I':2,'II':1,'III':1,'IV':1}: fails.append(f"DE_TOT cấu trúc sai: {dem}")

    # 2) Đề lỗi PHẢI bắt đúng các loại
    loi2, canh2, _ = _quet(DE_LOI, KHUNG)
    txt = ' | '.join(loi2 + canh2)
    can_bat = {
        "dính đoạn (§5.6)":            "dính phương án",
        "nhãn sai → **Đáp:":          "→ **Đáp",
        "nhãn mặt phẳng $(...)$":      "mặt phẳng bọc",
        "thiếu ý Đ/S":                 "thiếu ['d']",
        "lệch khung":                  "CẤU TRÚC",
        "phương án trùng (QC①)":       "không phân biệt",
    }
    for ten, mau in can_bat.items():
        if mau not in txt:
            fails.append(f"DE_LOI: KHÔNG bắt được '{ten}' (mẫu '{mau}').")
    if not loi2:
        fails.append("DE_LOI phải có lỗi cứng nhưng loi rỗng.")

    if fails:
        print("❌ FAIL:");  [print("  -", x) for x in fails];  sys.exit(1)
    print(f"✅ PASS — self-test cua_quet_de: DE_TOT sạch; DE_LOI bắt {len(loi2)} lỗi cứng + {len(canh2)} cảnh báo.")
    sys.exit(0)

if __name__ == '__main__':
    main()
