# CẬP NHẬT KHO — mốc 40a–40e GỘP (2026-12-01) — Ông Bụt (Hóa THPT)

**Một gói duy nhất, nối thẳng mốc 39a (`e251af7`). THAY gói `CAPNHAT_KHO__40a.zip` cũ — thầy chưa push 40a thì bỏ gói đó, chỉ dùng gói này.**

Thêm 5 module hình Hóa 10 (KNTT), mỗi module một chương, toàn hàm one-shot (trả PNG; `tra_bytes=True` lấy buffer), chữ trong ảnh chỉ ASCII/kí hiệu, tiếng Việt in ở Word qua `.CHU_GIAI`.

| Mốc | Module | Chương | Số hàm | Hàm |
|---|---|---|---|---|
| 40a | `hinh_hoa10_ch01.py` | 1 Cấu tạo nguyên tử | 9 | o_orbital · pho_khoi_luong · ong_tia_am_cuc · thi_nghiem_la_vang · mo_phong_la_vang · dang_orbital · dam_may_electron · ki_hieu_nguyen_tu · chu_giai_cau_hinh |
| 40b | `hinh_hoa10_ch02.py` | 2 Bảng tuần hoàn | 6 | o_nguyen_to · bang_tuan_hoan · luoi_o_vi_tri · do_thi_tuan_hoan · ban_kinh_nguyen_tu · ong_nghiem_truoc_sau |
| 40c | `hinh_hoa10_ch03.py` | 3 Liên kết hoá học | 11 | ki_hieu_electron · cong_thuc_electron · so_do_lien_ket · tinh_the_nacl · dung_cu_thu_dan_dien · xen_phu_orbital · lien_ket_hydrogen · luong_cuc_tam_thoi · cong_thuc_cau_tao · tiep_xuc_phan_tu · truc_so_delta_chi |
| 40d | `hinh_hoa10_ch06.py` | 6 Tốc độ phản ứng (+ giản đồ năng lượng CH5) | 3 | do_thi_dong_hoc · gian_do_nang_luong · xi_lanh_nen_khi |
| 40e | `hinh_hoa10_ch07.py` | 7 Nhóm halogen | 1 | so_do_dieu_che_khi |

CH04 (Phản ứng oxi hoá – khử) và CH05 (Năng lượng hoá học) không cần module riêng.

## DANH MỤC — file nào đi đâu
| File trong gói | Đích trong kho | Loại |
|---|---|---|
| `hinh_hoa10_ch01.py` … `hinh_hoa10_ch07.py` (5 file) | gốc kho | MỚI |
| `kiemtra_hinh_hoa10_ch01.py` … `_ch07.py` (5 file) | gốc kho | MỚI |
| `BAN_TRICH_HAM_HOA10_CH01/02/03/06/07.md` (5 file) | gốc kho | MỚI (tự sinh bằng `sinh_bantrich.py`) |
| `00_CAPNHAT_KHO__40a-e.md` (file này) | gốc kho | MỚI |
| `00_MUC_LUC_HAM.md` | gốc kho | GHI ĐÈ (regen `sinh_mucluc.py`, +30 hàm Hóa 10) |
| `00_KHO_VERSION.txt` | gốc kho | GHI ĐÈ (+4 dòng 40b–40e đầu file; 40a đã có) |
| `XEM_THU/` (40 ảnh) | **KHÔNG push** | chỉ để thầy xem |

## Tính chất
- **ADDITIVE** — KHÔNG đụng `hieuhoc_template.js`, `hinh_core.py`, `hinh_phang.py`, `sinh_*.py` hay module Hóa THCS. Template không đổi → không cần regen API_REFERENCE.
- Phụ thuộc: chỉ `hinh_core` (đã có) + `hinh_hoa10_ch01` (trong gói). Không thêm gói LaTeX mới; **không dùng chemfig**.

## THẨM ĐỊNH OB
| Self-test | Kết quả |
|---|---|
| `python3 kiemtra_hinh_hoa10_ch01.py` | render 9/9 · PHANH chặn 7/7 |
| `python3 kiemtra_hinh_hoa10_ch02.py` | render 9/9 (6 hàm) · PHANH chặn 7/7 |
| `python3 kiemtra_hinh_hoa10_ch03.py` | render 15/15 (11 hàm) · PHANH chặn 7/7 |
| `python3 kiemtra_hinh_hoa10_ch06.py` | render 5/5 (3 hàm) · PHANH chặn 3/3 |
| `python3 kiemtra_hinh_hoa10_ch07.py` | render 2/2 (1 hàm) · PHANH chặn 4/4 |

- Soi mắt 40 ảnh `XEM_THU/` — không đè chữ, nghĩa hoá học đúng (ống dẫn khí vào ngập/ra không ngập, khí nặng thu ngửa, nhãn đường động học giãn khi trùng tiệm cận…).
- Đã đối chiếu: mọi lời gọi hàm trong các PHIEU_KHAI_NGHIA Hóa 10 CH01–CH07 đều có trong 5 module này.

## THẦY LÀM (3 bước)
1. Giải nén vào **gốc** `hieuhoc-kho-congcu`, xoá thư mục `XEM_THU/`.
2. `git add -A && git commit -m "40a-e: hinh Hoa 10 CH01-03,06,07" && git push` (hoặc kéo-thả "Add files via upload" như mọi lần).
3. Báo OB SHA (`git rev-parse HEAD` hoặc mã commit trên GitHub) → OB điền `00_LUAT` các gói giao AI Soạn Hóa 10 rồi thả.
