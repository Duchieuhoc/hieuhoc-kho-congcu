
## Cập nhật: chuẩn hoá KHỐI ĐẦU ĐỀ (title block) — tự động
Công cụ nay tự đưa mọi đề về **một mẫu đầu đề chuẩn** (mẫu Toán 9):

1. Tiêu đề: `ĐỀ KIỂM TRA CUỐI HỌC KÌ {ki} - {MÔN} - ĐỀ 0X` (số đề tự trích từ nguồn "ĐỀ SỐ 0X").
2. Dòng `THỜI GIAN: 90 PHÚT (không kể thời gian phát đề)` — đậm, đỏ, căn giữa.
3. Chèn **bảng khung** 2 ô: *Họ và tên:/Điểm:* | *Nhận xét của GV:*.
4. Xoá dòng "HỆ THỐNG PHÁT TRIỂN NGUỒN LỰC HIẾU HỌC" lặp ở thân (đã có ở header trang).
5. Bỏ phần ghi chú thừa trong nhãn mục, ví dụ "(Câu 9–12, mỗi câu 0,25 điểm)".

Lưu ý an toàn: khối "ĐÁP ÁN & LỜI GIẢI" trong bản GV **không bị đổi thành tiêu đề đề** — chỉ xoá dòng HỆ THỐNG lặp. Đề đã đúng mẫu (Toán 9) thì giữ nguyên. Idempotent — chạy lại nhiều lần vẫn an toàn.

## Cập nhật: ghi điểm mỗi phần + bảng ĐÚNG/SAI (theo mẫu Vật lý)
- Thêm tham số `--diem "I=3,0;II=2,0;III=2,0;IV=3,0"` → tự ghi "(x,x điểm)" sau mỗi nhãn PHẦN (chỉ nhãn phần thật: TRẮC NGHIỆM/TỰ LUẬN/TRẢ LỜI, không đụng dòng lời giải).
- Tự chuyển phần ĐÚNG/SAI sang **bảng** 3 cột *Mệnh đề | Đúng | Sai* cho MỌI câu (cả câu Số lẫn câu Hình), nhảy qua hình vẽ chen giữa, giữ nguyên công thức Word (OMML) và hình.
- Bảng kẻ viền thủ công (không phụ thuộc style 'Table Grid' có/không trong file nguồn).
- Barem đã dùng: Toán 6 `I=3,0;II=2,0;III=2,0;IV=3,0` · Toán 9 `I=1,5;II=1,0;III=0,5;IV=7,0`.
