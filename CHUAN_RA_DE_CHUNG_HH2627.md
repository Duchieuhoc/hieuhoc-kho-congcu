# CHUẨN RA ĐỀ CHUNG — HH2627 (mọi lớp 6–12)
*Tài liệu nền: định nghĩa CHUẨN RA ĐỀ dùng chung mọi môn/lớp. Đi cùng `QUY_TAC_RADE_HH2627`,
`CHUAN_TRINHBAY_DE_TOAN_HH2627`, `gen_khung.py`, `chuan_hoa_de.py`, `KHUNG_DE_CAC_LOP.md`.*

> **Nguyên lý:** không ép mọi lớp một khung đề giống hệt (THCS có tự luận theo Công văn Bộ;
> THPT 100% trắc nghiệm 12/4/6). Cái CHUNG là **LUẬT + ENGINE + QUY TRÌNH + QC**; cái RIÊNG
> chỉ là **KHUNG (khai báo) + NGÂN HÀNG DẠNG**. Tách 4 tầng dưới đây là ra chuẩn.

## TẦNG 1 — LUẬT (chung mọi lớp, KHÔNG đổi theo lớp)
Nguồn: `QUY_TAC_RADE_HH2627` + `CHUAN_TRINHBAY_DE_TOAN_HH2627` + `QUY_CHUAN_NGUON_LUYENTHI_THPT` + `MA_TRAN_DE_CHUAN_TOAN12`.

### 1.1 — BÁM ĐỀ THI THẬT (tính chất luyện thi, sát nội dung thi)
- **Bám ĐỊNH DẠNG đề thi thật của cấp/kỳ:** cấu trúc phần, số câu, đơn giá, thang lũy tiến y hệt (THPT: 12/4/6 TN, GDPT 2018; THCS: theo Công văn Bộ năm hiện hành).
- **Bám MA TRẬN ĐẾM THẬT:** mỗi chủ đề/chương góp đúng số câu, ở phần nào (I/II/III), mức nào — lấy từ **đếm trực tiếp đề minh hoạ + đề thi thật gần nhất** (hạng A), KHÔNG ước lượng web. (THPT: `MA_TRAN_DE_CHUAN_TOAN12`.)
- **Bám KIỂU HỎI thật:** cách đặt câu, cách gài ý Đúng/Sai, dạng trả lời ngắn — mô phỏng đề thật, không bịa kiểu lạ.
- **Phủ ĐỦ DẠNG TRỌNG ĐIỂM** của phạm vi thi — không sót dạng hay ra; mỗi vị trí có **bản đồ dạng NB→VDC**.
- **Nặng MÔ HÌNH HOÁ THỰC TIỄN** (xu hướng đề TN mới): mỗi đề có câu tối ưu/tăng trưởng/hình học thực tế.
- **Cập nhật theo năm:** Bộ công bố đề mới → rà + cập nhật ma trận · bản đồ dạng · ngân hàng bẫy.

### 1.2 — PHỦ CẤP ĐỘ (mỗi đề đủ phổ, tăng dần ở ĐUÔI)
- **MỖI đề tự nó sát đề thi thật:** đủ phổ **NB · TH · VD · VDC** như một đề thi hoàn chỉnh. **Không đề nào rỗng câu khó** (kể cả đề 01).
- **Phổ mức độ bám đề thật** (TN THPT hiện ~**41% NB · 32% TH · 27% VD**) — đối chiếu lại mỗi năm.
- **"TĂNG DẦN 01→N" = siết tầng VD–VDC + tăng mật độ câu nâng cao (NC) ở đề sau**, KHÔNG bỏ bớt câu khó ở đề đầu. Phân hoá dồn **ý d Phần II + câu cuối Phần III**.
- **Trong câu Đúng/Sai:** 4 ý tăng dần NB→TH→VD→VDC; trộn vị trí + số ý sai.

### 1.3 — ĐA DẠNG (chống học thuộc đáp án)
- **Ngân hàng ≥ 4 dạng cho mỗi vị trí**, gắn mức NB/TH/VD/VDC; **xoay vòng** (một dạng không lặp quá ~N/2).
- **Khác hàm số / bối cảnh / con số** giữa các đề — không đề nào chỉ thay số của đề khác.
- **NGÂN HÀNG BẪY:** phương án nhiễu phản ánh **sai lầm thật** của HS (quên đổi dấu, lẫn chỉnh hợp↔tổ hợp, quên so đầu mút…), KHÔNG nhiễu vu vơ (Điều 11).
- **Phủ đủ các mạch kiến thức** của phạm vi — không dồn một chương.

### 1.4 — CHUẨN GIAO (bất biến)
- **Mỗi đề ≥ 1 VDC**; **2 đề cuối (N-1, N) nâng cao**.
- **Giải-lại-mù:** mọi đáp số tự giải lại độc lập (sympy) trước khi giao.
- **Trình bày:** đáp án đặt-tại-chỗ; công thức OMML (không ảnh); Phần Đúng/Sai bảng 3 cột; Phần I không hình/bảng (Điều 25.1).
- **Ranh giới:** KHÔNG hứa "trúng tủ"; KHÔNG đạo đề có bản quyền (biên tập lại — Điều 65); minh bạch "luyện chắc, phủ đủ".

> **Phân biệt sản phẩm:** đề luyện **theo chương** → đi sâu đủ dạng của chương (không cần tỉ trọng đề thật); đề **tổng hợp / thi thử** → KHỚP ma trận đề thật (mỗi chương góp đúng số câu). Xem `QUY_CHUAN_NGUON_LUYENTHI_THPT §3`.

## TẦNG 2 — ENGINE (chung, không viết lại theo lớp)
- **`gen_khung.py`** — `dang / rise / hai_de_cuoi / opts4 / ma_tran / qc_cautruc`. Lo ép độ khó, xoay vòng, 2 đề cuối nâng cao, QC ma trận + cấu trúc.
- **`chuan_hoa_de.py`** — chuẩn hoá trình bày (khối đầu, header/footer, bảng Đúng/Sai, căn cột phương án, nhãn lời giải GV). Tham số hoá bằng `--mon --ki --diem`.

## TẦNG 3 — KHUNG THEO LỚP (khai báo trong `KHUNG_DE_CAC_LOP.md`)
Mỗi lớp khai: số phần · số câu mỗi phần · đơn giá · **barem** (chuỗi `--diem`) · tên phần · tỉ lệ điểm Số-Đại/Hình. Thêm lớp = thêm 1 dòng, không code lại.

## TẦNG 4 — NỘI DUNG THEO LỚP (`gen_tN_v2.py` — phần duy nhất soạn mới)
Mỗi lớp CHỈ viết **ngân hàng dạng** (hàm `@dang(...)` gắn mức, gom theo vị trí) rồi gọi engine y hệt. Mẫu chuẩn:
- THPT (10–12, khung 12/4/6 TN): **`gen_t12_v2.py`** (file mẫu trong gói này).
- THCS (6–9): `gen_t6/t7/t8/t9_v2.py` (đã có).

## QUY TRÌNH THÊM MỘT LỚP MỚI (4 bước)
1. Thêm 1 dòng cấu hình lớp vào `KHUNG_DE_CAC_LOP.md` (khung + barem + tên phần + tỉ lệ).
2. Bảo đảm `chuan_hoa_de.py` có `TEN_PHAN` của lớp đó (nếu khung mới).
3. Chép khuôn `gen_tN_v2.py` gần nhất, thay **ngân hàng dạng** theo chương trình lớp; chạy `ma_tran` + `kiem_sympy` tới khi ĐẠT.
4. `merge_tN_v2.py` ghép base Hình → `chuan_hoa_de.py` với barem lớp → xuất HS/GV.

---
*CHUAN_RA_DE_CHUNG_HH2627 — file nền CHUNG, nạp mọi Project OB. Một-người-viết; sửa → phát bản y hệt.*
