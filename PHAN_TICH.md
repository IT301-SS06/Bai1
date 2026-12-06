# Phân tích lỗi phương thức `insert` — GrabCar nhiều điểm dừng

## 1. Chạy tay lần chèn `"Chợ Lớn"` vào chỉ số `1` trên mã hiện tại

Trạng thái ban đầu trước khi gọi `route.insert(1, "Chợ Lớn")`:
- `_size = 3`, `_capacity = 4`
- `_data = ['Đón khách', 'Bến Thành', 'Sân bay', None]`

Vòng lặp hiện tại chạy `for j in range(1, 3)` (tức `j = 1`, sau đó `j = 2`):

| Bước lặp | Lệnh thực thi | Trạng thái `_data` sau bước lặp | Ghi chú |
| :--- | :--- | :--- | :--- |
| Khởi đầu | — | `['Đón khách', 'Bến Thành', 'Sân bay', None]` | — |
| `j = 1` | `_data[2] = _data[1]` | `['Đón khách', 'Bến Thành', 'Bến Thành', None]` | **Vòng này làm mất `"Sân bay"`** do ghi đè `_data[2]` trước khi `"Sân bay"` kịp dịch sang `_data[3]`. |
| `j = 2` | `_data[3] = _data[2]` | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Bến Thành']` | Chép tiếp giá trị vừa bị ghi đè sang `_data[3]`. |
| Kết thúc | `_data[1] = "Chợ Lớn"`, `_size = 4` | `['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Bến Thành']` | `moves = 2`, `"Sân bay"` mất hẳn. |

---

## 2. Viết lại vòng dịch đúng chiều và chạy tay lại

Vòng dịch đúng chiều phải duyệt ngược từ cuối mảng về vị trí chèn (`j` chạy từ `_size` giảm dần về `index + 1`):

```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
```

Chạy tay lại với `route.insert(1, "Chợ Lớn")` (`_size = 3`, `index = 1`):

| Bước lặp | Lệnh thực thi | Trạng thái `_data` sau bước lặp | `moves` |
| :--- | :--- | :--- | :--- |
| Khởi đầu | — | `['Đón khách', 'Bến Thành', 'Sân bay', None]` | `0` |
| `j = 3` | `_data[3] = _data[2]` | `['Đón khách', 'Bến Thành', 'Sân bay', 'Sân bay']` | `1` |
| `j = 2` | `_data[2] = _data[1]` | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Sân bay']` | `2` |
| Kết thúc | `_data[1] = "Chợ Lớn"`, `_size = 4` | `['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Sân bay']` | `2` |

- Tổng số lần dịch: **`2` lần** ($n - i = 3 - 1 = 2$).

---

## 3. Nguyên nhân lần chèn thứ hai báo `IndexError`

- Sau lần `append` 3 phần tử và lần `insert(1, "Chợ Lớn")` đầu tiên, trạng thái bộ nhớ của mảng động là:
  - **`_size = 4`**
  - **`_capacity = 4`** (mảng lưu trữ `_data` có độ dài đúng 4 ô: chỉ số `0, 1, 2, 3`).
- Ở lần chèn thứ hai (`route.insert(-1, "Quận 3")`), hàm `insert` trong mã cũ **không kiểm tra đầy (`self._size == self._capacity`) để gọi `self._resize(2 * self._capacity)`**.
- Khi vòng dịch cố truy cập `_data[j + 1]` với `j = 3` (tức `_data[4]`), Python ném ngoại lệ `IndexError: list assignment index out of range` vì `_data` chỉ có 4 phần tử (chỉ số tối đa là `3`).

---

## 4. Cách xử lý chỉ số âm (`index = -1` và `index = -99`)

- **Mã hiện tại:** Chỉ kiểm tra `if index > self._size:`. Không hề chuyển đổi số âm.
  - Với `index = -1`: Vòng lặp `range(-1, 4)` chạy từ `j = -1`, truy cập `_data[-1]` (tức phần tử cuối cùng của list Python), làm sai lệch hoàn toàn logic mảng động và sau đó gán `_data[-1] = value` (ghi đè mất điểm cuối thay vì chèn trước điểm cuối).
  - Với `index = -99`: Vòng lặp `range(-99, 4)` truy cập `_data[-99]` và gây `IndexError` ngay lập tức.
- **Theo đặc tả chuẩn (giống `list.insert`):**
  - Nếu `index < 0`, cộng thêm độ dài hiện tại: `index += self._size`.
  - Nếu sau khi cộng vẫn `< 0` (trường hợp `index < -len`), gán `index = 0` (chèn vào đầu).
  - Cụ thể với lộ trình đang có `_size = 4`:
    - `index = -1` $ightarrow$ `-1 + 4 = 3` (chèn vào chỉ số `3`, tức ngay trước điểm cuối ở chỉ số `3`).
    - `index = -99` $ightarrow$ `-99 + 4 = -95 < 0` $ightarrow$ chuẩn hóa thành chỉ số `0` (chèn vào đầu).

---

## 5. Bảng số tham chiếu phải dịch và độ phức tạp Big-O (lộ trình $n = 6$ điểm)

Công thức số tham chiếu cần dịch khi chèn vào chỉ số $i$ trên mảng $n$ phần tử: $	ext{moves} = n - i$.

| Vị trí chèn (`index`) | Ý nghĩa | Số tham chiếu phải dịch ($6 - i$) |
| :--- | :--- | :--- |
| `0` | Chèn vào đầu lộ trình | $6 - 0 = \mathbf{6}$ |
| `2` | Chèn vào giữa lộ trình (vị trí thứ 3) | $6 - 2 = \mathbf{4}$ |
| `len` (`6`) | Chèn vào cuối lộ trình | $6 - 6 = \mathbf{0}$ |

- **Độ phức tạp thời gian của `insert`:**
  - **Trường hợp tốt nhất:** $O(1)$ — khi chèn vào cuối danh sách (`index >= len`) và mảng chưa đầy, không cần dịch phần tử nào (`moves = 0`).
  - **Trường hợp xấu nhất:** $O(n)$ — khi chèn vào đầu danh sách (`index = 0` hoặc `index <= -len`), phải dịch toàn bộ $n$ phần tử sang phải (và tốn thêm $O(n)$ để sao chép nếu mảng đầy cần `_resize`, tổng vẫn là $O(n)$).

---

## 6. Bốn bộ dữ liệu kiểm thử (Test Cases)

| STT | Tên kịch bản | Trạng thái ban đầu | Thao tác gọi hàm | Kết quả mong đợi (`stops()`, `len`, `moves`) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Lộ trình rỗng** | `Route()` rỗng (`_size = 0`) | `r.insert(0, "Điểm A")` | `stops() == ["Điểm A"]`, `len == 1`, `moves == 0` |
| 2 | **Chèn khi đầy** | `["A", "B", "C", "D"]` (`_size = 4, _capacity = 4`) | `r.insert(0, "Đầu")` | `stops() == ["Đầu", "A", "B", "C", "D"]`, `len == 5`, `moves == 4` (tự động `_resize` lên 8) |
| 3 | **Chỉ số âm** | `["Đón khách", "Bến Thành", "Sân bay"]` | `r.insert(-1, "Quận 3")`<br>`r.insert(-99, "Đổ xăng")` | Sau lệnh 1: `["Đón khách", "Bến Thành", "Quận 3", "Sân bay"]`<br>Sau lệnh 2: `["Đổ xăng", "Đón khách", "Bến Thành", "Quận 3", "Sân bay"]` |
| 4 | **Chỉ số vượt** | `["A", "B"]` (`_size = 2`) | `r.insert(99, "Cuối")` | `stops() == ["A", "B", "Cuối"]`, `len == 3`, `moves == 0` |
