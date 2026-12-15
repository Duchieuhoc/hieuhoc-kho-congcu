# CHUẨN TRÌNH BÀY ĐỀ KIỂM TRA — DÙNG CHUNG MỌI MÔN — HH2627
*Dùng khi tạo đề kiểm tra mọi môn (Toán · Vật Lí · Hóa Học · KHTN), lớp 6–12.*
*Đi kèm khuôn Word `MAU_CHUAN_DE_CHUNG_HH2627.docx`. · v1.0 · 2026-12-15 · OB Vật Lí.*

> **File CHUNG của hệ thống.** Tổng quát hóa từ `CHUAN_TRINHBAY_DE_TOAN_HH2627.md` (mô hình gốc môn Toán) để mọi môn dùng một khuôn. **Một luật một nhà:** file này CHỈ chốt phần trình bày ĐỀ **chung mọi môn**; phần lệch theo môn (ma trận, số câu, thuật ngữ) → **Phụ lục môn**; khung/ký hiệu/màu/font nền → **Hiến Pháp** + **Chuẩn trình bày Hiếu Học** + **template**. File này **chiếu tới**, không chép lại.
>
> **Vận hành (chống lệch pha):** trước khi cập nhật lên kho — clone bản mới nhất làm nền rồi mới sửa; một thời điểm chỉ một máy sửa file chung; nạp lại bản mới vào mọi Project OB sau khi sửa.

---

## 1. Căn lề & trang
- Giấy **A4**, font **Times New Roman 13**, màu Automatic.
- **Lề: trên 1 cm · dưới 1 cm · trái 1,3 cm · phải 1,3 cm** (vùng soạn rộng 18,4 cm — HP Điều 12).
- Dựng qua template: `H.taoTaiLieuDeKT({ tenDe, children })` lo khổ giấy/lề/header/footer; **không** tự `new Document`.

## 2. Bố cục trang (chung mọi môn)
1. **Header 2 cột, kẻ dưới** (`H.headerFooterDeKT`): trái "HỆ THỐNG PHÁT TRIỂN NGUỒN LỰC HIẾU HỌC"; phải tên đề (nghiêng, xám) để nhận diện, tránh lẫn Đề A/B.
2. **Khối đầu đề** (`H.headerDeKiemTra({ tenDe, phut })`): tiêu đề căn giữa đậm "ĐỀ KIỂM TRA … – MÔN [TÊN MÔN] – LỚP …"; dòng **thời gian** căn giữa đậm **đỏ**; **khung thông tin** (bảng 2 ô có viền mảnh xám #999999): trái "Họ và tên: / Lớp: / Điểm:", phải "Nhận xét của GV:".
   - **KHTN (ghép phân môn):** thêm một dòng "PHÂN MÔN: …" khi cần (như `toPhanChuong` nhận `phanMon`).
3. **Bốn phần I–IV** (mục 3).
4. Kết bằng **"--- HẾT ---"** căn giữa + dòng bản quyền ở footer (template tự gắn).

## 3. Cấu trúc 4 phần (CV7991 — khung chung)
Tiêu đề 4 phần dùng **bộ hàm `_DeKT`** (I/II/III/IV — **khác** BTVN dùng A/B/C/D):
`H.tieuDePhanI_DeKT` · `tieuDePhanII_DeKT` · `tieuDePhanIII_DeKT` · `tieuDePhanIV_DeKT`.

- **Phần I — Trắc nghiệm nhiều lựa chọn** — mỗi câu 0,25đ.
  `H.cauTracNghiem({ soCau, cauHoi, dapAn:[A,B,C,D], thamChieu })` × N → `H.bangDapAnPhanI([...])` (đáp án **1 dòng** "Câu 1-B; …", nhãn đen đậm, đáp án đỏ đậm — **không** bảng). **Phần I KHÔNG có hình** (HP Điều 25.1).
- **Phần II — Đúng/Sai** — mỗi câu **4 ý** a) b) c) d); biểu điểm 1 ý 0,1 – 2 ý 0,25 – 3 ý 0,5 – 4 ý 1,0đ.
  `H.danDungSai(soCau, moTa)` → `H.bangDungSai(menhDeArr)` (viền mảnh xám; câu có hình → hình **căn giữa**).
- **Phần III — Trả lời ngắn** — mỗi câu 0,5đ; ghi kết quả (**Lí/Hóa: kèm đơn vị**).
  `H.traLoiNgan({ soCau, cauHoi, dapAn, thamChieu, anDapAn })`.
- **Phần IV — Tự luận** — `H.tuLuanBTVN({ soBai, mucDo, diem, deBai, cacCau, loiGiaiND, thamChieu, hinhBenPhai, anLoiGiai })`. **≥ 1 bài có hình** (thiết bị/hiện tượng/đồ thị với Lí–Hóa; hình học với Hình).

**Ma trận số câu/điểm KHÔNG chốt ở đây** (lệch theo cấp & môn) → tra **Phụ lục môn**:
| Cấp | Phần I | Phần II | Phần III | Phần IV | Tổng |
|---|---|---|---|---|---|
| **THCS** (45') | 8 câu (2đ) | 2 câu×4 ý (2đ) | 2 câu (1đ) | 3 bài TH–VD–VDC (5đ) | 10đ |
| **THCS** (90') | 8 câu (2đ) | 2 câu×4 ý (2đ) | 2 câu (1đ) | 4 bài TH–VD–VDC–NC (5đ) | 10đ |
| **THPT** (45') | 8 (2đ) | 2 (2đ) | 4 (2đ) | 2 (4đ) | 10đ |
| **THPT** (90') | 12 (3đ) | 3 (3đ) | 4 (2đ) | 2 (2đ) | 10đ |
*(THPT: builder `build_dekt.js` đã kiểm ma trận tự động. THCS: khung khác — xem mục 7.)*

## 4. Quy ước ghép phân môn (đề gộp nhiều phân môn)
Áp cho đề có nhiều phân môn trong một bài: **Toán** (Số/Đại ghép Hình) · **KHTN** (Vật Lí · Hóa Học · Sinh Học).
- Trong **mỗi phần**, xếp **phân môn ít câu trước, phân môn nhiều câu sau** để ghép khít; giữ thứ tự phân môn nhất quán giữa các phần.
- **Cân bằng trắc nghiệm:** chia số câu trắc nghiệm cho các phân môn theo ma trận; đảo vị trí phương án để đáp án Phần I rải đều A/B/C/D, không dồn cụm.
- **Thang điểm:** theo ma trận từng lớp/đề (ví dụ Toán Số/Đại 5,5đ – Hình 4,5đ). Đề KHTN: chia theo số tiết từng phân môn; nếu bỏ bớt phân môn thì phân bổ lại cho cân.

## 5. Quy ước kỹ thuật (chung)
- **Công thức:** dựng **OMML qua hàm template** (`phanSo`, `luyThua`, `canBac`, `kyHieuGoc`…), **không** chèn ảnh công thức, **không** giả `a/b` hay `2^3`. Ký hiệu 1 tầng gõ Unicode (HP Điều 16).
- **Dấu & đơn vị:** trừ "-" (U+002D); chia " : "; nhân "×" hoặc viết liền. **Lí/Hóa: mọi số liệu kèm đơn vị, kể cả bước trung gian; PTHH dùng "→".**
- **Phương án trắc nghiệm căn bằng tab stop** (không dùng dấu cách): ngắn → 4 cột (tab 4,6 – 9,2 – 13,8 cm); dài → 2 cột × 2 dòng (tab 9,2 cm). `layoutCauHoi`/`cauTracNghiem` tự xếp.
- **KHÔNG nhãn mức độ** (NB/TH/VD/VDC/NC) và **KHÔNG số tiết** trên đầu câu/bài ở bản phát.
- **Xuất chuẩn:** mọi đề qua `H.xuatFile()` (cửa kiểm tự chặn ký hiệu sai, mất dấu, lộ nguồn ngoài).

## 6. Hai bản & đặt tên file
- Mỗi đề xuất **2 bản**: **HS** (đề sạch — ẩn đáp án/lời giải/mức độ/nguồn) và **GV** (đề + đáp án + lời giải). Cờ ẩn: `anDapAn` (Phần III), `anLoiGiai` (Phần IV).
- Nguồn: chỉ lộ **SGK/SBT**; mọi nguồn khác ghi **"Tự soạn"** (HP Điều 5.7.1 — template tự lọc).
- Tên file: `DEKT__<ma>__<thoiLuong><bo>__<GV|HS>.docx` (vd `DEKT__VL6_CH01__90A__GV.docx`). Mã ASCII (HP Điều 55).

## 7. Khoảng trống cần bổ (OB nêu)
- **Chưa có builder đề THCS** trong kho: `build_dekt.js` chốt **khung THPT** (90': 12/3/4/2 · 45': 8/2/4/2), sẽ **chặn** đề THCS (8/2/2/3–4). Cần một builder THCS song song (hoặc thêm bảng `KHUNG_DE_THCS` vào `build_dekt.js`) để THCS cũng dựng-và-kiểm-ma-trận tự động như THPT. → Chờ Giám đốc quyết tách file hay gộp khung.

*© Hệ thống Phát triển Nguồn lực Hiếu Học — HH2627 (dùng chung mọi môn).*
