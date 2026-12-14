# Công cụ chuẩn hoá đề — chuan_hoa_de.py (HH2627)

Tự động áp chuẩn trình bày cho file đề .docx (môn Toán), thay cho chỉnh tay.

## Dùng
```
python3 chuan_hoa_de.py <input.docx> [output.docx] --mon "Toán 6" --ki I
```
- Không ghi output → tự tạo `<tên>_chuan.docx`.
- `--mon` tên môn hiện ở header (vd "Toán 6", "Toán 9"). `--ki` học kì (I/II).

## Tự động làm
- Lề chuẩn: trên/dưới 1 cm, trái/phải 1,3 cm (A4); font Times New Roman.
- Header (kẻ dưới): trái "HỆ THỐNG PHÁT TRIỂN NGUỒN LỰC HIẾU HỌC" · phải "Đề kiểm tra cuối học kì … - <Môn>".
- Footer (kẻ trên): "© Hiếu Học - TL nội bộ · Tập trung - Tự Tin - Chiến thắng · Trang <số>".
- Căn tab phương án trắc nghiệm: ngắn 4 cột (4,6–9,2–13,8 cm), dài 2 cột (9,2 cm).
- Khử marker tab còn sót (ZZTABZZ/@T@…), bỏ nhãn mức độ (NB/TH/VD/VDC), cụm "PHẦN HÌNH", "HẾT PHẦN HÌNH", dòng ghi chú nội bộ.
- Idempotent: chạy lại nhiều lần không nhân đôi header/footer.

## Cần
Python 3 + thư viện python-docx (`pip install python-docx`).
