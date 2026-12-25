# CHUẨN TRÌNH BÀY ĐỀ KIỂM TRA MÔN TOÁN — HH2627 (v3)
*Dùng khi tạo đề môn Toán (lớp 6–12). Đi kèm khuôn Word `MAU_CHUAN_DE_TOAN_HH2627.docx` và công cụ `chuan_hoa_de.py`.*

> **CHANGELOG v3 (2026-12-25):** +§3bis **bảng barem theo (loại đề × lớp)** bám ĐN/Bộ 2026-2027 (tốt nghiệp · HK 10–11 vs 12 · vào 10 ĐN) — thay danh sách phẳng cũ; +§5.6 tách đoạn bắt buộc (dẫn/phương án/đáp án) — bịt lỗi căn cột; +§5 làm rõ nhãn mặt phẳng `(ABD)` = text thường; +§5ter chuẩn BẢN HS; +§7 Phụ lục Hình khi ra đề (bắt buộc dùng kho + cửa quét). Đồng bộ `chuan_hoa_de.py` đã vá hàm căn cột (đo cả OMML) — pin version khi push.

> **NGUYÊN TẮC CỐT LÕI — đọc trước:**
> Phần **TRÌNH BÀY** (khối đầu, header/footer, ghi điểm mỗi phần, bảng Đúng/Sai, căn tab phương án) **KHÔNG làm thủ công** — công cụ `chuan_hoa_de.py` tự chuẩn hoá khi ghép tổng, bất kể nguồn trình bày thô hay đẹp.
> Vì vậy mỗi OB (kể cả **OB Hình**) chỉ cần lo đúng **NỘI DUNG + QUY ƯỚC** ở mục 4–5. Trình bày để công cụ lo → đề luôn ra đúng một mẫu.
> ⚠️ **Nhưng công cụ chỉ chuẩn khi NGUỒN đúng quy ước §5–§5.6.** Sai quy ước nguồn (dính dẫn vào phương án, bọc `$…$` nhãn mặt phẳng…) → công cụ đo sai → ra lệch. Hai mặt phải khớp.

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
  - ✅ **Đã đồng bộ công cụ (2026-12-25):** `_opt_rat_dai` trong `chuan_hoa_de.py` nay đo bề rộng phương án dài nhất **kể cả chữ trong công thức OMML (`m:t`)**, **bỏ qua câu dẫn** trước marker A.; `max > ~18 ký tự hiển thị` → 1 cột, còn lại 4 cột. (Khi kho push, **pin SHA** vào HOSO bài.)
  - *(Công cụ tự chọn 4/2/1 và tự in đậm lại marker kể cả khi pandoc làm mất đậm — không căn tay; trong một câu mọi phương án cùng một kiểu cột.)*
  - ⚠️ **QC phải render xem mắt** để xác nhận (OMML chỉ hiện trên Word thật; LibreOffice/PDF nuốt OMML → trống là bình thường — soi **bố cục cột**, không soi công thức).
- **Phần II.** Trắc nghiệm **Đúng/Sai** — bảng **3 cột: Mệnh đề | Đúng | Sai**, mỗi ý a) b) c) d) một dòng. *(Công cụ tự chuyển từ dạng a) b) c) d) sang bảng, kể cả khi có hình chen giữa.)*
  - **Cách chấm LŨY TIẾN** (chốt 2026-12-25, bám THPT QG): đúng **1 ý 0,1đ · 2 ý 0,25đ · 3 ý 0,5đ · 4 ý 1,0đ**. Ghi một dòng nhắc chấm ngay dưới tiêu đề Phần II. *(Lớp/kỳ khác dùng barem đều 0,25/ý thì khai rõ khi truyền tham số.)*
- **Phần III.** Trả lời ngắn (ghi đáp số).
- **Phần IV.** Tự luận — ghi điểm từng Bài, ví dụ "Bài 1 (2,0đ)".

### 3bis. BAREM THEO (LOẠI ĐỀ × LỚP) — chuẩn năm học 2026-2027  *(tra Đà Nẵng/Bộ 2026-12-25)*
*Barem KHÔNG đồng nhất — phải chọn đúng theo lớp & loại đề. Số điểm phần truyền qua `--diem` cho `chuan_hoa_de.py`.*

> **PHẠM VI HỆ CÔNG CỤ** (generator · `cua_quet_de` · căn cột `chuan_hoa_de`): chỉ cho **đề TRẮC NGHIỆM — HK (lớp 6–12) + tốt nghiệp THPT (12)**. **Mục C (vào 10 ĐN) là đề TỰ LUẬN thuần** → chỉ lưu ở đây **làm tham chiếu barem**, KHÔNG qua generator/cửa quét TN (chúng chỉ dùng chung khối đầu đề + header/footer). `cua_quet_de` tự nhận diện đề tự luận và báo "không áp dụng".

**A. THPT (bám định dạng trắc nghiệm mới — Bộ GD-ĐT):**
| Loại đề | Lớp | Cấu trúc · điểm | `--diem` | T.gian |
|---|---|---|---|---|
| **Tốt nghiệp THPT** | 12 | 12TN(3,0) + 4Đ/S(4,0) + 6TLN(3,0) — **100% TN, KHÔNG tự luận** | `I=3,0;II=4,0;III=3,0` | 90′ |
| **HK I & II** | **12** | **= bám tốt nghiệp:** 12TN(3,0)+4Đ/S(4,0)+6TLN(3,0) | `I=3,0;II=4,0;III=3,0` | 90′ |
| **HK I & II** | **10, 11** | **12TN(3,0)+2Đ/S(2,0)+4TLN(2,0)+3 Tự luận(3,0)** — giữ tự luận để **rèn trình bày** (CV7991) | `I=3,0;II=2,0;III=2,0;IV=3,0` | 90′ |
| **Kiểm tra 45′** | 10–12 | theo `KHUNG_DE_THPT`: 8TN+2Đ/S+4TLN+2 tự luận | (khai riêng) | 45′ |

> **QUYẾT (Giám đốc ủy quyền 2026-12-25):** HK **lớp 10–11 dùng format có tự luận** (ⓐ, như trên); HK **lớp 12 bỏ tự luận, bám tốt nghiệp** (ⓑ). Không trộn: đề 12 còn tự luận = lệch chuẩn luyện thi.

**B. THCS (lớp 6–9):** kết hợp TN + tự luận, phổ biến **30% TN / 70% tự luận**; **lớp 9** nhiều nơi **100% tự luận 90′** (bám tuyển sinh 10). Mức: 40 NB · 30 TH · 30 VD. *(Barem THCS do OB THCS chốt theo ma trận/công văn Sở ĐN năm hiện hành — xác nhận trước mỗi đợt.)*

**C. Tuyển sinh vào lớp 10 — Sở GD-ĐT Đà Nẵng (CV 2081/SGDĐT-GDTrH&HSSV, 5/11/2025):** môn Toán **tự luận, 120′, 10,0đ, 6 câu:**
| Câu | Điểm | Nội dung |
|---|---|---|
| 1 | 1,5 | Căn thức (ĐKXĐ, khử căn mẫu, rút gọn) + thu thập/xử lý dữ liệu thống kê |
| 2 | 2,0 | Hàm số y=ax² & đồ thị + phương trình bậc hai & định lí Viète |
| 3 | 1,0 | Thực tế: xác suất biến cố ngẫu nhiên |
| 4 | 1,5 | Thực tế hình (2 ý): hệ thức lượng Δ vuông, cung, chu vi/diện tích hình tròn–quạt–vành khuyên, hình khối |
| 5 | 2,0 | Thực tế (2 ý): pt/bpt bậc nhất 1 ẩn + bất đẳng thức; hệ pt bậc nhất 2 ẩn |
| 6 | 2,0 | Đường tròn (3 ý): vị trí tương đối, tiếp tuyến, góc ở tâm/nội tiếp, nội–ngoại tiếp Δ |

**D. Chấm Đúng/Sai — LŨY TIẾN (mọi loại đề có phần Đ/S, THPT QG):** đúng **1 ý 0,1đ · 2 ý 0,25đ · 3 ý 0,5đ · 4 ý 1,0đ**.

*(Mỗi đợt: đối chiếu lại công văn/khung Sở ĐN năm hiện hành trước khi chốt barem — QUY_TAC_RADE §0/§7.2.)*

## 4. Quy ước ghép Số/Đại – Hình  ⚠️ OB HÌNH BẮT BUỘC
- Trong **mỗi phần**: Số/Đại chiếm **số câu NHỎ**, Hình chiếm **số câu LỚN** → ghép khít không trùng số.
- **Thang điểm:** điều chỉnh theo ma trận từng lớp (vd Toán 11 HK1: Đại 6,5đ – Hình 3,5đ; các lớp khác theo chương đang kiểm).

## 5. Quy ước kỹ thuật  ⚠️ OB HÌNH BẮT BUỘC
- **Công thức:** Equation (OMML) của Word — **KHÔNG chèn ảnh công thức**.
  - **Cách dựng OMML (chuẩn):** nội dung viết **LaTeX `$...$`**; **pandoc** dựng OMML khi xuất .docx; `chuan_hoa_de` **GIỮ nguyên** OMML. ⇒ file base nạp vào `chuan_hoa_de` **phải sẵn OMML** (đi qua pandoc), không viết phân số nội tuyến `(2x-1)/(x+1)`.
  - **Chống lỗi dấu:** không để `− −` hay `+ −`; `x − (−1)` viết `x + 1`; ẩn hệ số 1 (`1x → x`). Số thập phân trong công thức dùng `{,}` (vd `112{,}5`).
  - **Nguồn PHƯƠNG ÁN (để công cụ CĂN CỘT đúng):** 4 phương án viết trên **MỘT dòng**, marker **đậm** — `**A.** … **B.** … **C.** … **D.** …`. **KHÔNG** viết mỗi PA một dòng rời.
  - **Text thường vs `$…$`:** phương án là **khoảng / giá trị / phương trình tuyến tính / NHÃN MẶT PHẲNG & TÊN ĐỐI TƯỢNG HÌNH** → để **text thường** (vd `(-∞; 1)`, `x = 2`, **`(ABD)`**, `(SAD)`, `ABCD`). **CHỈ** bọc `$…$` khi là **phân số / căn / biểu thức nhiều tầng**. ⚠️ **Nhãn mặt phẳng `(ABD)` viết text thường — KHÔNG bọc `$(ABD)$`** (bọc `$…$` làm ngoặc in nghiêng kiểu toán, sai chuẩn; đã từng lỗi ở phần Hình Toán 11). *(Tên điểm/đoạn trong CÂU DẪN vẫn `$AB$`, `$ABCD$` nghiêng — bình thường; quy tắc này cho PHƯƠNG ÁN.)*
- **Hình vẽ:** nhúng trong file (không link ngoài).
- **Phần Đúng/Sai:** mỗi câu đúng **4 ý a) b) c) d)**, mỗi ý một dòng bắt đầu "a) …".
- **Không** ghi nhãn mức độ (NB/TH/VD/VDC), **không** ghi số tiết.
- Mỗi đề 2 bản: **HS** (đề) và **GV** (đề + lời giải). Lời giải GV ghi theo TỪNG CÂU.
- **Đặt tên file:** `CKI_T{lớp}_DE0{n}_{HS|GV}.docx` (đủ 10 đề, số 01–10).

### 5.6 TÁCH ĐOẠN BẮT BUỘC *(mới — v3; bịt lỗi căn cột 2026-12-25)*
Công cụ đo bề rộng & căn cột **theo từng ĐOẠN văn**. Nếu câu dẫn hoặc dòng đáp án dính chung đoạn với phương án → công cụ đo nhầm cả dẫn/đáp án → lệch cột. Vì vậy trong nguồn md, **ba khối sau phải là BA ĐOẠN RIÊNG** (có dòng trống ngăn):

```
**Câu 1.** <câu dẫn…>

**A.** …  **B.** …  **C.** …  **D.** …

Đáp án: B.
```

- Dẫn — phương án — `Đáp án:/Lời giải:` **không được dính một dòng/một đoạn**.
- Áp cho **mọi phần** có phương án. OB dựng nguồn bằng `hieuhoc_template.js`/hàm `tn(...)` đã đạt sẵn (hàm tự chèn dòng trống); OB viết md tay phải tự bảo đảm.

## 5bis. Chuẩn lời giải BẢN GV (đồng nhất mọi OB)
*Dù OB nào soạn, bản GV phải ra một mẫu. `chuan_hoa_de.py` tự ép các biến thể về đúng nhãn.*
- **Phần I:** ngay dưới 4 phương án, một dòng **`Đáp án: X.`** (X = A/B/C/D, có chấm). Không dấu ✓, không in đậm PA đúng.
- **Phần II:** dưới bảng, một dòng **`Đáp án: a) Đ, b) S, c) Đ, d) S.`**. Hai cột Đúng/Sai để **TRỐNG**.
- **Phần III:** dưới câu, **`Đáp án: …`** (đáp số gọn).
- **Phần IV:** dưới mỗi ý, **`Lời giải:`** + các bước; kết bằng `Vậy …`/đáp số.
- **Nhãn thống nhất:** chỉ **`Đáp án:`** (I·II·III) và **`Lời giải:`** (IV). KHÔNG `Đáp án` thiếu chấm, `Lời giải.`, `ĐA`, `→ Đ/S`.

## 5ter. Chuẩn BẢN HS *(mới — v3)*
Bản HS = bản GV **đã lọc bỏ đáp án/lời giải**, số câu & thứ tự **khớp 100%** bản GV (QC đối chiếu — QUY_TAC_RADE §12).
- **Giữ:** khối đầu (họ tên/điểm/nhận xét), toàn bộ đề, hình, bảng Đ/S (cột Đúng/Sai để trống cho HS tick), dòng nhắc chấm lũy tiến.
- **Ẩn SẠCH:** mọi dòng **`Đáp án:`** và **`Lời giải:`** (và phần tiếp theo của lời giải tới dòng trống) — kiểm **0 dòng lộ**.
- Công cụ sinh HS từ GV bằng **lọc nhãn** (không soạn tay bản HS riêng → chống lệch HS↔GV).

## 6. Vận hành (chống lệch pha)
- Đây là **file chung** (đè cả 4 Project + kho). Trước khi cập nhật: clone bản mới nhất làm nền rồi sửa; **một thời điểm chỉ một máy sửa file chung**; upload web là **ĐÈ, không merge**.

## 7. PHỤ LỤC — HÌNH KHI RA ĐỀ  ⚠️ OB HÌNH BẮT BUỘC *(mới — v3)*
*Mục tiêu: hình đề đồng bộ như hình giáo án — nhanh, đúng một phong cách, tái dùng được. Chống "mỗi người vẽ một kiểu / vẽ tay tốn thời gian".*

1. **Vẽ 100% qua hàm kho** `hinh_<chương>.py` (Đ5.9/34): khai nghĩa hình → **máy tính tọa độ**. **CẤM** tự chế hàm, tự tính tọa độ, gõ tay ký hiệu, dựng TikZ thô, import `hinh_core` trực tiếp.
2. **Bắt buộc qua CỬA QUÉT trước khi nộp:** script render hình đề phải chạy `python3 cua_quet_hinh.py <render_*.py> --kho hinh_<chương>` = **mã thoát 0** mới được nộp. OB lắp (OB Đại) **kiểm lại** cửa quét trước khi ghép.
3. **Thiếu hàm → BÁO `[SỬA]`, CẤM vẽ tay lách:** chương/dạng chưa có hàm kho → yêu cầu **bổ hàm vào kho** (một-máy-sửa → self-test → push → cập nhật mốc) rồi mới gọi. Vẽ tay: chậm, lệch chuẩn, không tái dùng, và **sẽ bị cửa quét chặn** → mất công vô ích.
4. **Nộp kèm `render_*.py` (truy nguyên) — CẤM PNG trần:** mỗi đợt nộp script dựng lại **toàn bộ** PNG từ kho; QC **rebuild byte-identical (md5)**. Hình không dựng lại được từ kho = **LOẠI**.
5. **Hình đề chỉ vẽ DỮ KIỆN, KHÔNG lộ đáp án** (Đ35): không tô thiết diện kết quả, không đánh dấu `//` cần chứng minh.
6. **Khớp Hình–Đề:** mọi điểm/đoạn/góc/đường kẻ phụ nêu trong lời đề phải có trên hình, **đúng tên**; hình không mang ký hiệu thừa. Ảnh nhúng → **QC ghép tự động của OB Đại KHÔNG bắt được** → OB Hình **tự rà mắt + render** từng đề.

*© Hệ thống Phát triển Nguồn lực Hiếu Học — HH2627 (môn Toán).*
