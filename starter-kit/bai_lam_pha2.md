# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Đức Huy
- **Lớp:** CNTT5
- **Link repository:** https://github.com/huydaobang098-prog/HCM_CNTT5_CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://chatgpt.com/share/6b234f43-fa2c-83ec-8a9f-d685dab2c11a

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [`[x]`] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
                    Trường hợp	                             | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai
TH1. | Hàng rỗng	                                         | Đúng	                   | Không có
TH2. | Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng      | Đúng                    | Không có
TH3. | Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới|	Đúng                   | Không có
TH4. | Mã tiêm chủng không có trong hàng	                 | Đúng	                   | Không có

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | | |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | | |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | | |
| TH4. Mã tiêm chủng không có trong hàng | | |

### b) Độ phức tạp của roi_hang

Bước	                                                |Độ phức tạp (xấu nhất)	              |Lý do

Tìm node có giá trị value	                            |\(O(n)\)	                          |Phải duyệt lần lượt các node từ đầu đến cuối hàng để tìm giá trị cần xóa.

Gỡ node khỏi hàng (đã biết node đó và node đứng trước)	|\(O(1)\)	                          | Chỉ cần thay đổi liên kết previous.next và cập nhật tail nếu node bị xóa là node cuối.

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp tổng thể của phương thức roi_hang() vẫn là \(O(n)\) nếu chỉ biết mã tiêm chủng cần xóa. Mặc dù danh sách liên kết đôi cho phép truy cập node trước đó dễ dàng hơn và việc xóa node chỉ mất \(O(1)\), chương trình vẫn phải duyệt qua các node để tìm khách tiêm có mã tương ứng nên độ phức tạp tìm kiếm không thay đổi.
