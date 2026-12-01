# CẬP NHẬT KHO — mốc 40i (2026-12-01) — Ông Bụt (Hóa THPT)

**Vá hiển thị, nối 40h (`0196289`).** Phát hiện khi QC Bài 5–9 Hóa 10 Chương 2.

| File | Đích | Loại |
|---|---|---|
| `hieuhoc_template.js` | gốc kho | GHI ĐÈ (tem v10.60) |
| `API_REFERENCE.md` | gốc kho | GHI ĐÈ (regen: 89 hàm, chữ ký 0 đổi) |
| `hinh_hoa10_ch02.py` | gốc kho | GHI ĐÈ |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+[40i]) |
| `00_CAPNHAT_KHO__40i.md` | gốc kho | MỚI |

## Sửa gì
1. Mũi tên thuận nghịch `⇌` `⇄` và `↘` `↙` tự sang font Cambria Math (Times New Roman không có, Word dễ hiện ô vuông).
2. Trắc nghiệm có phương án là kí hiệu nguyên tố **B** (boron) hoặc **C** (carbon): template không còn xoá phương án thành rỗng, cửa kiểm máy không còn báo nhầm "nhãn nhân đôi". Nhãn gõ tay thật ("B. hai.") vẫn bị lột như cũ.
3. `ban_kinh_nguyen_tu`: kí hiệu ₍Z₎X in phía trên mỗi hình tròn (tròn nhỏ B, C, N, O, F không còn bị chữ tràn viền), giãn hàng cho thoáng.
4. `ong_nghiem_truoc_sau`: dung dịch không màu có nền rất nhạt và vạch mặt thoáng (trước: ống trông rỗng). Màu `vang_nau` đậm hơn, phân biệt rõ với `da_cam`.
5. `luoi_o_vi_tri`: nhãn cột dài (VIIA…) ở ô hẹp tự thu cỡ chữ, không dính nhau.

## Tính chất
ADDITIVE — chữ ký hàm không đổi. Bài cũ dựng lại chỉ đẹp hơn. Template là file CHUNG: nhánh khác không cần làm gì (chỉ tem API đổi). Bản trích `BAN_TRICH_HAM_HOA10_CH02.md` regen không đổi nội dung nên không gửi.

## THẨM ĐỊNH OB
- Dựng thử docx qua `taoTaiLieu` + `xuatFile`: phương án "B." "C." in đủ; "B. hai." vẫn lột nhãn; ⇌ ↘ ↙ ⇄ ra run Cambria Math; cửa kiểm máy sạch.
- Render lại Hình 2 Bài 6 (28 nguyên tố), ống nghiệm KI/NaBr, lưới VA–VIIA: soát mắt sạch. `kiemtra_hinh_hoa10_ch02.py`: 9/9 render sạch, PHANH 7/7.

## THẦY LÀM
Giải nén vào gốc kho → push. OB tự kéo GitHub kiểm.
