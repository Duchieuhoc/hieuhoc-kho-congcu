# QUY TẮC RA ĐỀ KIỂM TRA — HH2627

*Tài liệu dùng chung mọi môn, mọi lớp (6–12) và cả 4 Project. Quy định CÁCH SINH NỘI DUNG đề — đi cùng `CHUAN_TRINHBAY_DE_TOAN_HH2627.md` (quy định trình bày) và công cụ `gen_khung.py` + `chuan_hoa_de.py`.*

> **Mục đích:** để 10 đề của một đợt (và các đợt sau) KHÔNG na ná nhau, CÓ tầng vận dụng cao, và ĐỘ KHÓ ĐỒNG ĐỀU giữa các đề (bộ chính) — thành quy tắc bắt buộc thay vì phụ thuộc người soạn. Dạng nâng cao/HSG **tách thành gói riêng**, không trộn vào bộ chính.

---

## 0. Loại đề áp dụng

Quy tắc này áp cho **mọi loại đề** Hiếu Học soạn:
- **Giữa học kì · Cuối học kì I · Cuối học kì II** (lớp 6–12): bám chương trình đã học tới thời điểm kiểm tra, theo **công văn/khung của Sở GD-ĐT năm hiện hành**.
- **Đề tuyển sinh vào lớp 10:** theo **cấu trúc đề tuyển sinh Đà Nẵng** (CT GDPT 2018).
- **Đề tốt nghiệp THPT:** theo **đề minh họa chính thức của Bộ**.

Mỗi loại có ma trận/đặc tả riêng; các mục dưới áp dụng chung.

## ⚠️ 7 QUY TẮC VÀNG CHỐNG LỖI ĐỀ (chốt 2026-12-19 — BẮT BUỘC)

*Bảy lỗi dưới đây đã thực sự xảy ra, chỉ lộ ra khi IN cho học sinh làm → mất uy tín. Mọi đề phải qua đủ 7 cửa này trước khi giao. QC kiểm từng mục.*

**① Phương án trắc nghiệm phải PHÂN BIỆT.** 4 phương án A·B·C·D **khác nhau từng đôi một** và **không phương án nào trùng đáp án đúng**. Đã từng lỗi B≡D cùng "(1;2)". Nhiễu phải là **sai lầm thường gặp** (hiểu nhầm có lý), không vô nghĩa, không trùng. → Ép bằng `assert` trong `opts4`; QC quét ≥300 lần/hàm.

**② Trình bày phương án đúng chuẩn** (chi tiết ở `CHUAN_TRINHBAY_DE_TOAN_HH2627.md`): marker **A. B. C. D. in đậm**; căn cột **ưu tiên 4 cột**, không vừa khổ thì 2, vẫn không vừa thì 1 — đo theo **bề rộng hiển thị thật** (√17, phân số hiện ngắn dù chuỗi LaTeX dài). Đã từng lỗi 4 phương án dồn một dòng không căn.

**③ Hình vẽ phải KHỚP ĐỀ** (dành cho OB Hình — xem mục "Khớp Hình–Đề" bên dưới). Mọi điểm/ký hiệu/đối tượng nêu trong đề phải có trên hình; hình không mang ký hiệu lạ. Đã từng lỗi đề ghi "dây CD, kẻ OM⊥CD" nhưng hình vẽ dây AB.

**④ Không trùng dạng TRONG MỘT đề.** Trong cùng một đề, không hai câu nào cùng dạng (cơ chế `_distinct`).

**⑤ Tự luận ra từ THÔNG HIỂU trở lên.** Mức **NB dồn hết về trắc nghiệm**; tự luận chỉ **TH / VD / VDC**, độ khó tăng dần trong các ý (ý a: TH · ý b: VD · ý cuối: VDC). **Cấm** biểu thức tầm thường 1 bước và rác kiểu "·1", "+0". Sàn độ sâu: phối hợp nhiều phép (|·|, căn số chính phương phân số, mũ 0), tìm x có trị tuyệt đối/phân số nhiều bước.

**⑥ Phủ dạng XUYÊN 10 đề.** Mục tiêu sư phạm: gộp cả 10 đề phải **phủ hết (hoặc gần hết) pool dạng** để học sinh luyện là gặp dạng nào cũng giải được. **Giữ cố định cấu trúc + ma trận mức độ** của 10 đề (công bằng khi chấm); **chỉ xoay dạng cụ thể** trong mỗi mức — ưu tiên dạng chưa dùng cho cùng vị trí ở các đề trước (không random thuần). Pool < 10 ở một vị trí: phủ hết pool rồi mới lặp, và lặp thì **bắt buộc đổi số liệu/bối cảnh** + đánh dấu cần bổ sung dạng.

**⑦ Ưu tiên câu ỨNG DỤNG THỰC TIỄN** (xu hướng ra đề chung CT GDPT 2018). Mỗi đề **tối thiểu 1 bài tự luận thực tiễn mức VD + phần thống kê biểu đồ** (lớp có chương thống kê). Bối cảnh: mua bán–giảm giá, năng suất, chuyển động, phần trăm, lãi suất, hình học ứng dụng… **Xoay bối cảnh qua 10 đề** (ăn khớp ⑥). Điều kiện: bối cảnh **tự nhiên, số liệu hợp lý, đúng tầm lớp** — không gắn vỏ thực tế gượng ép, không ra số lẻ phi lý, không vượt kiến thức đã học.

### Khớp Hình–Đề (dành cho OB Hình)
- Trước khi giao, đối chiếu **từng ký hiệu trong lời đề** với hình: điểm, đoạn, góc, đường kẻ phụ (OM⊥CD…) đều phải hiện trên hình, **đúng tên**.
- Hình không chứa ký hiệu thừa không nhắc trong đề.
- Lỗi này là **ảnh nhúng** → QC ghép tự động của OB Đại **không bắt được** → OB Hình phải **tự rà thủ công** + render xem mắt mỗi đề.

## 1. Ngân hàng dạng (bắt buộc)

- Mỗi **vị trí câu** (từng câu trắc nghiệm, từng câu Đúng/Sai, Trả lời ngắn, từng Bài tự luận) phải có **ngân hàng ≥ 4 dạng** khác nhau.
- Mỗi dạng gắn đúng **một mức**: **NB** (Nhận biết) · **TH** (Thông hiểu) · **VD** (Vận dụng) · **VDC** (Vận dụng cao).
- Dạng chỉ sinh **tham số** (số liệu) ngẫu nhiên; **không** đổi tham số rồi coi là dạng mới.

## 2. Độ khó ĐỒNG ĐỀU giữa 10 đề của bộ chính (bắt buộc)

*Chốt 2026-12-26: BỎ ép "tổng mức tăng dần 01→10". Lý do: (a) đá với mục 6 "giữ ma trận mức cố định cho công bằng khi chấm"; (b) 10 đề dùng để HS luyện thi và dùng song song giữa các lớp → đề 01 quá dễ thì không sát thi, đề 10 dồn VDC thì bất công + khó phủ đều chương trình. Thay bằng ĐỒNG ĐỀU.*

- Gán mỗi dạng một điểm mức (NB=1, TH=2, VD=3, VDC=4). **10 đề bộ chính có tổng mức TƯƠNG ĐƯƠNG nhau** (chênh lệch trong ngưỡng nhỏ) — không đề nào dễ hơn/khó hơn hẳn.
- **Mỗi đề phủ đủ phổ NB→TH→VD→VDC (sát đề thật)**; **mỗi đề có ít nhất 1 câu VDC thật** để phân loại học sinh giỏi (thường ở câu VDC cuối hoặc bài hình nâng cao). Phổ mức tham chiếu đề TN thật: ~41% NB · 32% TH · 27% VD.
- **Giữ cố định ma trận mức theo từng vị trí câu** qua cả 10 đề (công bằng khi chấm, dùng song song được); **chỉ XOAY DẠNG cụ thể** để chống na ná (ăn khớp mục 3 & ⑥).
- "Tăng dần" **chỉ còn áp dụng TRONG MỘT bài tự luận nhiều ý** (ý a: TH · ý b: VD · ý cuối: VDC — ⑤), KHÔNG áp giữa các đề.

## 3. Chống "na ná" (bắt buộc)

- Trong cùng một mức, các đề **bốc dạng khác nhau** (xoay vòng) — không đề nào trùng khuôn đề nào.
- Một dạng **không lặp quá ~4/10 đề** ở cùng vị trí.
- **Chống trùng ĐÁP SỐ:** đáp số/kết quả ở cùng vị trí **không lặp lại đáng ngờ** qua 10 đề (dễ lộ/đoán), kể cả khi khác dạng.
- Kiểm chứng bằng **bảng ma trận dạng** (10 đề × các vị trí) trước khi chốt.

## 4. Bám chương trình & TÁCH GÓI NÂNG CAO / HSG (bắt buộc)

- **Cả 10 đề bộ chính:** bám sát chương trình/cấu trúc chính khóa; chỉ ra dạng **có trong chương trình** của học kỳ/kỳ thi; phủ đủ các chương theo ma trận. **Không đề nào trong bộ chính** chứa dạng ngoài chương trình chính khóa.
- **Gói đề luyện HSG (mặc định 3–5 đề, linh hoạt theo nhu cầu)** → **KHÔNG trộn vào bộ chính**. Yêu cầu **khó đều TOÀN ĐỀ** (TN vận dụng, tự luận nhiều bước + VDC — không chỉ một câu khó). Nâng cao bằng **độ sâu: nhiều bước, nhiều điều kiện, suy luận, chứng minh** trong phạm vi chương trình, **và/hoặc dạng mở rộng ngoài chương trình chính khóa** khi hợp cấp/kỳ (ví dụ ca nô xuôi–ngược dòng ở Toán 9 HK I). Đánh nhãn riêng (vd "ĐỀ HSG 0X"), giao kèm nhưng **tách khỏi bộ chính**.

## 5. QC bắt buộc trước khi giao

1. **QC giải-lại-mù:** đáp án sinh/kiểm độc lập bằng `sympy` — không nhập đáp án bằng tay.
2. **Kiểm độ khó đồng đều:** in tổng mức 10 đề, xác nhận các đề **tương đương** (chênh lệch trong ngưỡng nhỏ), không đề nào lệch hẳn dễ/khó.
3. **Kiểm phân bố dạng:** không dạng nào áp đảo (≤~4/10 cùng vị trí); các đề khác nhau rõ về **dạng** (không về độ khó).
4. **Kiểm cấu trúc:** đủ số câu/bài mỗi phần, công thức OMML còn đủ.
5. **Quét phương án trùng (⚠️①):** gọi mỗi hàm TN ≥300 lần với seed ngẫu nhiên, báo lỗi nếu `len(set(4 phương án)) ≠ 4`. Phải SẠCH 0 lỗi mới giao.
6. **Kiểm tự luận TH trở lên (⚠️⑤):** không ý tự luận nào mang mức NB; mỗi Bài có ý VD–VDC.
7. **Kiểm thực tiễn (⚠️⑦):** mỗi đề có ≥1 bài thực tiễn mức VD; bối cảnh xoay qua 10 đề.
8. **Render xem mắt:** xuất PDF **ít nhất 1–2 đề**, nhìn tận mắt căn cột phương án + (đề có hình) khớp Hình–Đề. Lỗi căn cột/trùng/hình-lệch chỉ lộ khi nhìn bản in. *(Lưu ý: công thức OMML chỉ hiện đúng trên **Word thật**; LibreOffice/PDF nuốt OMML → hiện trống, là bình thường, không phải lỗi.)*
9. **Cân bằng đáp án Phần I (chống đoán mò):** đáp án đúng rải ~đều A/B/C/D qua các câu; **4 câu đầu không rơi thẳng A–B–C–D theo thứ tự**.
10. **Trộn Phần II (Đúng/Sai):** không câu Đ/S nào cùng một mẫu (vd đều Đ-Đ-Đ-S); **biến thiên vị trí ý sai và số ý sai** (1–2 ý/câu) qua các câu và các đề.
11. **Giải-lại-mù THẬT — cả `eq`/`eqf`:** mọi đáp số, kể cả loại "hằng số hiển nhiên", phải được `sympy` **tính lại TỪ ĐỀ** (dữ liệu công khai), không chấm bằng chính biến đã sinh ra đáp án → tránh "mù giả".
12. **Đồng bộ HS ↔ GV:** đối chiếu bản HS và GV **khớp từng câu** (cùng số câu, cùng nội dung đề); GV = HS + đáp án/lời giải, không lệch số liệu, không thiếu câu.
13. **Đáp số đọc được + đơn vị:** đáp số Phần III/tự luận là số "đẹp" (nguyên hoặc 1–2 chữ số thập phân); **câu thực tiễn nêu rõ đơn vị đáp số** (vd "diện tích nhỏ nhất (đơn vị cm²)").

## 6. Công cụ

- **`gen_khung.py`** (khung chung — đang xây): mỗi lớp chỉ **khai báo ngân hàng dạng + mức**; khung lo việc bốc dạng, giữ **phổ mức đồng đều** giữa các đề, xoay vòng chống na ná, và chạy QC. Mỗi lớp **không viết lại cơ chế** từ đầu → cách ra đề đồng nhất giữa các lớp và các môn.
- Trình bày và lời giải bản GV do `chuan_hoa_de.py` chuẩn hóa (xem `CHUAN_TRINHBAY_DE_TOAN_HH2627.md`).

## 7. Nguồn soạn đề — THEO ĐỢT + LƯU BÀI TÁI SỬ DỤNG

Không lập kho nguồn tập trung. Nguồn đi theo **từng đợt soạn**, rồi đóng gói lại để lần sau tái dùng.

### 7.1 Khi soạn một đợt đề
- **Giám đốc chọn lọc, đưa nguồn vào** cho đợt đó (đề thật, công văn, ma trận, SGK…).
- **OB tìm bổ sung hoặc tự đề xuất thêm dạng** — bám tiêu chí 7.2.

### 7.2 Tiêu chí nguồn (xếp theo ưu tiên dùng)
1. **Chuẩn kiến thức:** SGK/SBT/SGV KNTT của lớp — gốc nội dung, mức cơ bản.
2. **Ma trận & đặc tả:** Sở GD-ĐT (giữa/cuối kì) · cấu trúc tuyển sinh Đà Nẵng (vào 10) · đề minh họa Bộ (THPT) — quyết định số câu, mức độ, phân bố chương.
3. **Đề tham chiếu thực tế:** đề thật trường/Sở Đà Nẵng năm gần nhất + đề minh họa chính thức — bám định dạng, độ khó thực.
- Chỉ dùng nguồn **đúng chương trình KNTT** và **đúng khung công văn/cấu trúc năm hiện hành**; công văn đổi khung (vd 2026-2027) → cập nhật ma trận trước khi soạn.
- **Bản quyền:** không chép nguyên văn đề/câu có bản quyền — chỉ **tham chiếu dạng** rồi tự sinh số liệu; ưu tiên tình huống gần gũi học sinh Đà Nẵng.

### 7.3 Lưu bài để tái sử dụng (bắt buộc sau mỗi đợt)
- Soạn xong, đóng gói **gói lưu bài** `TAISUDUNG_<đợt>.zip`: generator + ngân hàng dạng + nguồn (md) + sản phẩm + ghi chú nguồn đã dùng.
- Lần sau cần đề tương tự → lấy gói lưu bài ra **tái sử dụng/chỉnh**, không soạn lại từ đầu. Đây thay cho vai trò "kho nguồn".

---

*© Hệ thống Phát triển Nguồn lực Hiếu Học — HH2627.*
