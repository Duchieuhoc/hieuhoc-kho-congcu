# CHUẨN TRÌNH BÀY ĐỀ KIỂM TRA MÔN TOÁN — HH2627 (v2)
*Dùng khi tạo đề môn Toán (lớp 6–12). Đi kèm khuôn Word `MAU_CHUAN_DE_TOAN_HH2627.docx` và công cụ `chuan_hoa_de.py`.*

> **NGUYÊN TẮC CỐT LÕI — đọc trước:**
> Phần **TRÌNH BÀY** (khối đầu, header/footer, ghi điểm mỗi phần, bảng Đúng/Sai, căn tab phương án) **KHÔNG làm thủ công** — công cụ `chuan_hoa_de.py` tự chuẩn hoá khi ghép tổng, bất kể nguồn trình bày thô hay đẹp.
> Vì vậy mỗi OB (kể cả **OB Hình**) chỉ cần lo đúng **NỘI DUNG + QUY ƯỚC** ở mục 4–5. Trình bày để công cụ lo → đề luôn ra đúng một mẫu.

## 1. Căn lề & trang
- Giấy **A4**, font **Times New Roman 13**.
- **Lề: trên 1 cm · dưới 1 cm · trái 1,3 cm · phải 1,3 cm** (vùng soạn rộng 18,4 cm). *(Công cụ tự set.)*

## 2. Khối đầu đề — MẪU CHUẨN (công cụ tự dựng)
1. **Header kẻ dưới:** trái "HỆ THỐNG PHÁT TRIỂN NGUỒN LỰC HIẾU HỌC" · phải "Đề kiểm tra cuối học kì {I/II} - Toán {lớp}" (nghiêng, xám).
2. **Tiêu đề** (giữa, đậm): **`ĐỀ KIỂM TRA CUỐI HỌC KÌ I - TOÁN 6 - ĐỀ 01`** (dấu " - ", có "ĐỀ 0X").
3. **Thời gian** (giữa, đậm, **đỏ**): `THỜI GIAN: 90 PHÚT (không kể thời gian phát đề)`.
4. **Bảng khung** 2 ô có viền: trái "Họ và tên: / Điểm:" · phải "Nhận xét của GV:".
5. **Footer kẻ trên:** "© Hiếu Học - TL nội bộ | Tập trung - Tự Tin - Chiến thắng | Trang {số}".
6. Kết đề bằng **`--- HẾT ---`**.

## 3. Cấu trúc & ghi điểm mỗi phần
Mỗi nhãn phần GHI ĐIỂM: `PHẦN I. TRẮC NGHIỆM … (x,x điểm)`.
- **Phần I.** Trắc nghiệm nhiều lựa chọn (A/B/C/D). **Marker A. B. C. D. luôn IN ĐẬM.** **Phương án căn cột — ƯU TIÊN 4 CỘT** (chốt 2026-12-19): cứ còn vừa khổ thì căn **4 cột** (A·B·C·D một hàng); không vừa mới hạ **2 cột** (A·B trên, C·D dưới); vẫn không vừa mới **1 cột** (mỗi phương án một dòng — chỉ khi phương án là câu/mệnh đề dài, biểu thức nhiều tầng).
  - **Đo theo BỀ RỘNG HIỂN THỊ THẬT** của phương án dài nhất, **không đếm ký tự chuỗi LaTeX thô**: `$\sqrt{17}$`, phân số… hiện ngắn trên trang dù chuỗi nguồn dài. *(Lỗi hàm cũ: tính cả ký tự LaTeX + có dấu căn → phình → xếp nhầm "rất dài" → tách mỗi phương án một dòng dù thực ra đủ chỗ 4 cột.)*
  - *(Công cụ `chuan_hoa_de.py` tự chọn 4/2/1 và tự in đậm lại marker kể cả khi pandoc làm mất đậm — không căn tay; trong một câu mọi phương án cùng một kiểu cột.)*
  - ⚠️ **Đã từng lỗi:** 4 phương án dồn một dòng không căn (Toán 9 — marker mất đậm + tab bị pandoc nuốt); phương án ngắn bị tách mỗi cái một dòng (ngưỡng tính theo ký tự thô). Cả hai đã vá; QC phải **render xem mắt** để xác nhận.
- **Phần II.** Trắc nghiệm **Đúng/Sai** — trình bày **bảng 3 cột: Mệnh đề | Đúng | Sai**, mỗi ý a) b) c) d) là một dòng. *(Công cụ tự chuyển từ dạng a) b) c) d) sang bảng, kể cả khi có hình vẽ chen giữa.)*
- **Phần III.** Trả lời ngắn (ghi đáp số).
- **Phần IV.** Tự luận — ghi điểm từng Bài, ví dụ "Bài 1 (2,0đ)".

**Barem đang dùng:**
- **Toán 6** (CV7991, 70%TN/30%TL): I=3,0 · II=2,0 · III=2,0 · IV=3,0.
- **Toán 9** (30%TN/70%TL): I=1,5 · II=1,0 · III=0,5 · IV=7,0.
- *(Lớp khác: cập nhật barem rồi truyền `--diem "I=…;II=…;III=…;IV=…"` cho công cụ.)*

## 4. Quy ước ghép Số/Đại – Hình  ⚠️ OB HÌNH BẮT BUỘC
- Trong **mỗi phần**: Số/Đại chiếm **số câu NHỎ**, Hình chiếm **số câu LỚN** → ghép khít không trùng số.
- **Thang điểm:** Số/Đại 5,5đ – Hình 4,5đ (điều chỉnh theo ma trận từng lớp).

## 5. Quy ước kỹ thuật  ⚠️ OB HÌNH BẮT BUỘC
- **Công thức:** Equation (OMML) của Word — **KHÔNG chèn ảnh công thức**.
  - **Cách dựng OMML (chuẩn):** nội dung soạn viết **LaTeX `$...$`** (vd `$\dfrac{2x-1}{x+1}$`, `$x^3$`, `$Q_1$`); **pandoc** dựng OMML khi xuất .docx; `chuan_hoa_de` **GIỮ nguyên** OMML (nó KHÔNG tạo). ⇒ file base nạp vào `chuan_hoa_de` **phải sẵn OMML** (đi qua pandoc), không viết phân số nội tuyến kiểu `(2x-1)/(x+1)`.
  - **Chống lỗi dấu:** không để `− −` hay `+ −` trong biểu thức — vd `x − (−1)` phải viết `x + 1`; ẩn hệ số 1 (`1x → x`). Số thập phân trong công thức dùng `{,}` (vd `112{,}5`) để dấu phẩy sát số.
  - **Nguồn PHƯƠNG ÁN (để công cụ CĂN CỘT đúng):** 4 phương án viết trên **MỘT dòng**, marker **đậm** — `**A.** … **B.** … **C.** … **D.** …`. Công cụ `chuan_hoa_de` tự chèn tab + đặt tab-stop (4/2/1 cột theo bề rộng). **KHÔNG** viết mỗi PA một dòng rời (công cụ chỉ tự gom khi có dấu ✓ kiểu bản Hình). Phương án là **khoảng/giá trị/phương trình tuyến tính** (vd `(-∞; 1)`, `x = 2`, `y = 3`) để **text thường** (căn 4 cột gọn); chỉ bọc `$…$` (OMML) khi PA là **phân số/biểu thức nhiều tầng**.
- **Hình vẽ:** nhúng trong file (không để link ngoài).
- **Phần Đúng/Sai:** mỗi câu đúng **4 ý a) b) c) d)**, mỗi ý một dòng bắt đầu bằng "a) …" (để công cụ nhận và dựng bảng).
- **Không** ghi nhãn mức độ (NB/TH/VD/VDC), **không** ghi số tiết.
- Mỗi đề 2 bản: **HS** (đề) và **GV** (đề + lời giải). **Lời giải GV ghi theo TỪNG CÂU** (để sau ghép bản GV xen lời giải dưới mỗi câu).
- **Đặt tên file:** `CKI_T{lớp}_DE0{n}_HINH__HS.docx` / `…__GV.docx` (đủ 10 đề, số 01–10).

## 5bis. Chuẩn lời giải BẢN GV (đồng nhất mọi OB)
*Dù OB nào soạn, bản GV phải ra một mẫu. Công cụ `chuan_hoa_de.py` tự ép các biến thể về đúng nhãn dưới đây.*

- **Phần I — Trắc nghiệm lựa chọn:** ngay dưới 4 phương án, một dòng **`Đáp án: X.`** (X là A/B/C/D, **có dấu chấm cuối**). Không dùng dấu ✓, không in đậm phương án đúng trong danh sách.
- **Phần II — Đúng/Sai:** ngay dưới bảng, một dòng **`Đáp án: a) Đ, b) S, c) Đ, d) S.`** (viết tắt Đ/S, có chấm). Hai cột Đúng/Sai trong bảng để **TRỐNG**. Không ghi "→ Đ/S" cuối từng mệnh đề.
- **Phần III — Trả lời ngắn:** dưới câu, một dòng **`Đáp án: …`** (đáp số gọn).
- **Phần IV — Tự luận:** dưới mỗi ý, **`Lời giải:`** + các bước; mỗi ý nên kết bằng `Vậy …` hoặc đáp số. Bài nhiều ý a/b/c ghi lời giải theo từng ý.
- **Nhãn thống nhất, không biến thể:** chỉ dùng **`Đáp án:`** (Phần I·II·III) và **`Lời giải:`** (Phần IV). KHÔNG dùng `Đáp án` thiếu chấm, `Lời giải.` (chấm thay hai chấm), `ĐA`, hay `→ Đ/S`.
- **★ NỘI DUNG lời giải — SÚC TÍCH nhưng ĐẦY ĐỦ Ý (HP Điều 44, chốt 21/12/2026):** mỗi lời giải đi đủ **4 bước** *dữ kiện → công thức/định lý → lập luận tính từng bước → kết luận*, viết gọn **2–4 câu**, **KHÔNG tắt ngang**. ⛔ Cấm kiểu bỏ bước lập hàm (vd `$S'=0 \Rightarrow x=4$; $S_{\min}=48$` — thiếu bước dựng $S$). Câu **tối ưu/thực tiễn** phải nêu **hàm cần khảo sát + biến + điều kiện** rồi mới đạo hàm. Câu **thống kê** nêu công thức ($\bar{x}, s^2, s$) trước khi thay số. Kết thúc bằng kết luận/đáp số **kèm đơn vị**.
- **Đề TOÀN trắc nghiệm (vd Toán 12 — không có Phần IV):** bản GV mỗi câu Phần II/III ghi **`Đáp án: …`** rồi **`Lời giải:`** (4 bước súc tích) — đây là nơi chứa lời giải thay cho Phần IV.

## 5ter. Chèn HÌNH trong đề (chốt 21/12/2026)
- **Phần I: TUYỆT ĐỐI KHÔNG hình** (HP Điều 25.1) — diễn đạt bằng lời/toạ độ.
- **Phần II & III: ĐƯỢC chèn hình** khi câu cần (khối đa diện, đồ thị, bảng biến thiên, sơ đồ thực tiễn…). **Câu nào cần hình để hiểu/giải đề thì BẮT BUỘC có hình** — không bỏ hình rồi diễn đạt chay gây khó hiểu.
- **Cách giao (khớp pipeline ghép 1 lần pandoc):** trong schema mỗi câu, thêm khoá **`"hinh": "<đường_dẫn_ảnh.png>"`**; render tự nhúng ảnh vào Word (ngay dưới dòng dẫn, trên mệnh đề/bảng). OB sinh ảnh bằng builder của mình (`so_do_hinh`, `do_thi_khao_sat`, `bang_bien_thien`, khối đa diện…), xuất **PNG**.
- **Hình ĐỀ là dữ-kiện-only** — KHÔNG lộ đáp án (ẩn nhãn nghiệm, không tô sẵn kết quả; HP Đ35/41.4). Hình trong **lời giải** bản GV được phép đủ nhãn.
- Nhúng ảnh **TRONG file** (không link ngoài).

## 6. Vận hành (chống lệch pha)
- Đây là **file chung**. Trước khi cập nhật kho: clone bản mới nhất làm nền rồi sửa; **một thời điểm chỉ một máy sửa file chung**.

*© Hệ thống Phát triển Nguồn lực Hiếu Học — HH2627 (môn Toán).*
