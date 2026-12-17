# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Đức Huy
- **Lớp:** CNTT5
- **Link repository:** https://github.com/huydaobang098-prog/HCM_CNTT5_CTDL-GT_H01.git
- **Hệ điều hành (Windows/macOS):** windows
- **Phiên bản Python (gõ `python --version`):** 3.15

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach_tiem | O(n) | vì tên khách hàng có thể đứng ở cuối danh sách hoặc vị trí xa với đầu danh sách nên lúc cần tìm kiếm là tìm kiếm từ đầu đến cuối.|
| loc_trung | O(n)| vì cần phải đọc từ đầu đến cuối danh sách mới có thể lọc được những mã tiêm chủng và loại bỏ những mã bị trừng lặp |
| goi_het | O(1) | vì duyệt đầu danh sách đến cuối danh sách và không cần tìm kiếm những vị trsi mà nằm ở đầu sanh sách có sẵn và gọi ra.|

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ `[x]`] enqueue
- [ `[x]`] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ `[x]`] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ `[x]`] huy_tiem
- [ `[x]`] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ `[x]`] hoan_tac đẩy thao tác vào _lam_lai
- [ `[x]`] lam_lai
- [ `[x]`] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
"1221"

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

python không đọc được ma[0] là gì nên xin ra lỗi index, 
