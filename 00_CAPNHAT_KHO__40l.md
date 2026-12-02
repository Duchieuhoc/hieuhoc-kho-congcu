# CẬP NHẬT KHO — mốc 40l (2026-12-02) — Ông Bụt (Vật Lý THPT)

**Thêm công cụ dựng ⑥ Đề kiểm tra, nối 40k (`f56d3eb`).** Đây là tiền đề để soạn Đề kiểm tra từng chương THPT. Template **không đổi** (vẫn v10.60).

| File | Đích trong kho | Loại |
|---|---|---|
| `build_dekt.js` | gốc kho | MỚI |
| `gop_chuong.js` | gốc kho | GHI ĐÈ (sửa 2 dòng + chú thích; xem `gop_chuong__40l.diff`) |
| `vidu_dekt/build_de45_A.js` + `vidu_dekt/fig/h1_xe_dieu_khien.png` | thư mục `vidu_dekt/` ở gốc kho | MỚI (entry mẫu) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+ dòng [40l] trên cùng) |
| `00_CAPNHAT_KHO__40l.md` | gốc kho | MỚI (file này) |

`gop_chuong__40l.diff` chỉ để thầy xem thay đổi, **không** cần chép vào kho.

## build_dekt.js làm gì
- Một nguồn dữ liệu đề cho ra 2 file: **bản GV** (đáp án Phần I, ô Đúng/Sai đã đánh, đáp án trả lời ngắn, lời giải, cuối đề có bảng ma trận) và **bản HS** (đề sạch: ô Đúng/Sai trống, dòng "Trả lời: …", tự luận không in mức độ, nguồn, lời giải). Cờ `ban=GV|HS|CA` (CA là cả hai).
- Kiểm ma trận theo KHUNG_DE_THPT (HP 28.2).
  - **Chặn**, không xuất khi:
    - số câu từng phần sai (90': 12/3/4/2; 45': 8/2/4/2);
    - Phần I có hình;
    - không có bài tự luận nào có hình;
    - tên đề không khớp thời lượng;
    - thiếu đáp án hoặc lời giải.
  - **Cảnh báo**, vẫn xuất khi:
    - phân bố mức độ lệch so với đề xuất;
    - các chữ cái đáp án không đều.
- Điểm từng phần tự tính: 90' là 3/3/2/2; 45' là 2/2/2/4.
- Xuất qua cửa template (`taoTaiLieuDeKT` → `xuatFile` → `kiemMay`), không tự dựng Document.
- Mỗi đề là một file entry, gọi `DK.chay(DE, module)`. Chạy trực tiếp thì ghi file; khi bị công cụ ghép bắt thì chỉ dựng bản GV, đúng QUY_UOC §8④.
- Tên file ra: `DEKT__<mã>__<45|90><A|B>__<GV|HS>.docx`, ví dụ `DEKT__VL10_CH02__90A__GV.docx`.
- Dùng được cho mọi môn THPT, vì khung đề không phụ thuộc môn.

## gop_chuong.js sửa gì
Mảnh Tổng kết chương dựng bằng `H.taoTaiLieu` (khai `loai: "buildBai"`, `soBai` rỗng) trước đây bị xếp **lên đầu** file tổng, trước Bài 1. Nay công cụ xét nhóm `tongket` trước, nên Tổng kết tự nằm sau bài cuối. Mảnh tổng kết kiểu cũ (`buildDe`) không bị ảnh hưởng.

## THẨM ĐỊNH OB
- **Entry mẫu đề 45A:**
  - Xuất được cả GV và HS. kiemMay sạch, 0 `w:r` trong OMML, xmllint sạch.
  - LibreOffice dàn GV 3 trang, HS 2 trang. Đã soát bằng ảnh trang.
- **Bản 90':** tiêu đề phần đúng 3,0 / 3,0 / 2,0 / 2,0 điểm; tự luận 1,0đ mỗi bài.
- **Ghép qua noi_tai_lieu:** bắt được đề, chữ khớp bản GV xuất thẳng, DIFF 0.
- **8 ca lỗi cố ý** (thiếu câu, Phần I có hình, tự luận không hình, tên đề sai, thời lượng sai, mức độ sai, lệch phân bố): chặn hoặc cảnh báo đúng như thiết kế.
- **Cửa template tự chặn** dấu √ gõ thô trong lời giải ví dụ; OB đã sửa ví dụ sang `H.canBac`.
- **gop_chuong mới:**
  - Ghép lại chương VI (bản đã giao) cho chữ khớp DIFF 0.
  - Ghép chương II kèm khung Tổng kết không khai `thutu`: Tổng kết nằm cuối file.

## THẦY LÀM
1. Chép các file trong bảng trên vào gốc kho, giữ thư mục `vidu_dekt/`.
2. Push lên `Duchieuhoc/hieuhoc-kho-congcu` (Add files via upload như mọi lần). Ghi chú commit gợi ý: `40l: +build_dekt.js (de kiem tra THPT GV/HS) + gop_chuong xep tong ket`.
3. Báo OB mã commit. OB sẽ:
   - nâng mốc yêu cầu cho mục ⑥ lên ≥ 40l trong Instructions AI Soạn VL THPT (bỏ dòng "build_dekt.js chưa có trong kho");
   - ghi mốc 40l vào gói giao Đề kiểm tra.
