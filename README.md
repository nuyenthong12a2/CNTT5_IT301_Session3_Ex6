# Circle K Cash Book CLI

Chương trình dòng lệnh quản lý sổ quỹ tiền mặt trong ca của cửa hàng Circle K Lê Lợi (quỹ đầu ca 2.000.000đ).

## Cấu trúc

| Tệp | Nội dung |
|---|---|
| `so_quy.py` | Hàm nghiệp vụ: tính số dư, số dư từng dòng, ghi giao dịch, tổng thu chi, top khoản chi, đo hiệu năng. Không dùng `input()`, `print()`. |
| `main.py` | Chương trình menu dòng lệnh. |
| `kiem_tra.py` | Bộ tự kiểm tra của đề bài (không sửa). |
| `PHAN_TICH.md` | Phân tích, thiết kế và số đo hiệu năng. |

## Cách chạy

```
python main.py          # chạy chương trình
python kiem_tra.py      # tự kiểm tra, cần đạt 6/6 mục
```

Trên Windows có thể dùng `py` thay cho `python`.

## Chức năng

1. **Xem sổ quỹ**: toàn bộ kèm số dư sau từng giao dịch (một lượt duyệt, O(n)), hoặc k giao dịch gần nhất (mới nhất trước).
2. **Ghi giao dịch**: nhập loại THU/CHI (gõ thường được) và số tiền; mã tự sinh (GD007, ...). Chi lớn hơn số dư bị từ chối, chi đúng bằng số dư thì được.
3. **Báo cáo**: tổng thu, tổng chi, số dư; hoặc top 3 khoản chi lớn nhất (bằng nhau giữ thứ tự trong sổ, không làm đổi sổ).
4. **Đo hiệu năng**: thời gian tính số dư (bằng `timeit`) và `sys.getsizeof` của list sổ với n = 20.000, 40.000, 80.000.
5. **Thoát**: in số dư chốt ca.

## Xử lý dữ liệu sai

Chương trình không dừng vì lỗi nhập liệu: loại giao dịch sai, số tiền không phải số nguyên dương, chi vượt quỹ, k không hợp lệ, hoặc lựa chọn menu sai đều in thông báo rồi quay lại menu. Khi có lỗi, sổ được giữ nguyên.

## Ghi chú thiết kế

- Số dư từng dòng được tính bằng một biến chạy, duyệt sổ một lần: O(n), thay vì cộng lại từ đầu cho mỗi dòng: O(n²).
- Số đo thời gian và kích thước trên máy của tôi xem trong `PHAN_TICH.md`.