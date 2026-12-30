# Phân tích lỗi: báo giá kỳ lưu trú theo giá từng đêm

Kho nộp bài: `[Tên Lớp]_IT301_Session21_Ex04`

Dữ liệu tuần mẫu: `nightly = [800, 800, 950, 1200, 1200, 800, 750]` (đơn vị: nghìn đồng; `7` đêm, chỉ số `0..6`, trong đó đêm `3` và `4` là cuối tuần giá `1200`).

## 1. Mảng cộng dồn hiện tại và mảng đúng

Kết quả `build_prefix(nightly)` trước và sau khi sửa:

- **Mã hiện tại (lỗi):** `[800, 1600, 2550, 3750, 4950, 5750, 6500]` (độ dài **`7`**)
- **Mảng đúng:** `[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]` (độ dài **`8`**)

Bảng đối chiếu từng chỉ số:

| Chỉ số `k` | `prefix[k]` hiện tại | Ý nghĩa hiện tại (sai) | `prefix[k]` đúng | Ý nghĩa đúng |
|---|---|---|---|---|
| `0` | `800` | Tổng 1 đêm (`nightly[0]`) | **`0`** | Tổng 0 đêm đầu |
| `1` | `1600` | Tổng 2 đêm (`nightly[0..1]`) | **`800`** | Tổng 1 đêm đầu (`nightly[0]`) |
| `2` | `2550` | Tổng 3 đêm (`nightly[0..2]`) | **`1600`** | Tổng 2 đêm đầu (`nightly[0..1]`) |
| `3` | `3750` | Tổng 4 đêm (`nightly[0..3]`) | **`2550`** | Tổng 3 đêm đầu (`nightly[0..2]`) |
| `4` | `4950` | Tổng 5 đêm (`nightly[0..4]`) | **`3750`** | Tổng 4 đêm đầu (`nightly[0..3]`) |
| `5` | `5750` | Tổng 6 đêm (`nightly[0..5]`) | **`4950`** | Tổng 5 đêm đầu (`nightly[0..4]`) |
| `6` | `6500` | Tổng 7 đêm (`nightly[0..6]`) | **`5750`** | Tổng 6 đêm đầu (`nightly[0..5]`) |
| `7` | *(không tồn tại)* | Gây `IndexError` | **`6500`** | Tổng 7 đêm đầu (`nightly[0..6]`) |

**Nguyên nhân và điểm khác nhau:** Dòng `3` của `tien_luu_tru.py` gốc viết `prefix = []` (thiếu phần tử `0` ở đầu). Vì vậy mảng cộng dồn ngắn hơn đặc tả `1` phần tử (`len(nightly)` thay vì `len(nightly) + 1`), và mọi giá trị bị **lệch sang trái 1 vị trí**: `prefix[k]` thực chất lưu tổng của `k + 1` đêm đầu (`nightly[0..k]`) thay vì `k` đêm đầu (`nightly[0..k-1]`). Cách sửa là đổi thành `prefix = [0]`.

## 2. stay_total(prefix, 2, 5) đang cộng những đêm nào

Với mảng lỗi `prefix = [800, 1600, 2550, 3750, 4950, 5750, 6500]`:

- `prefix[5] = 5750` = tổng 6 đêm đầu `nightly[0..5]` (`800 + 800 + 950 + 1200 + 1200 + 800`).
- `prefix[2] = 2550` = tổng 3 đêm đầu `nightly[0..2]` (`800 + 800 + 950`).
- Phép trừ `prefix[5] - prefix[2] = 5750 - 2550 = 3200` thực chất tính `nightly[3:6]`, tức là cộng **đêm 3, đêm 4 và đêm 5**:

```text
1200 (đêm 3) + 1200 (đêm 4) + 800 (đêm 5) = 3200 nghìn đồng
```

Tức là bị **trượt sang phải 1 đêm**: bỏ sót đêm 2 (`950`) và tính nhầm đêm 5 (`800`, vốn là đêm ngày trả phòng không được tính).

## 3. IndexError khi đặt cả tuần; ví dụ đúng do may mắn

- **Vì sao nhận 0, trả 7 gây `IndexError`:** Với `7` đêm, mảng `prefix` lỗi chỉ có độ dài `7` (các chỉ số hợp lệ là `0..6`). Khi gọi `stay_total(prefix, 0, 7)`, chương trình truy cập `prefix[7]` vượt quá giới hạn chỉ số nên ném `IndexError: list index out of range` (khiến trang báo giá trắng).
- **Vì sao nhận 0, trả 1 lại ra đúng `800`:** `prefix[1] - prefix[0] = 1600 - 800 = 800` thực chất tính giá của **`nightly[1]`** (đêm 1) chứ không phải **`nightly[0]`** (đêm 0). Do tuần mẫu tình cờ có `nightly[0] = 800` và `nightly[1] = 800` bằng nhau nên số tiền in ra trùng khớp `800`, che lấp lỗi (dù số đêm vẫn sai thành `2 đêm`).
- **Nếu đêm 1 có giá `950`** (`nightly = [800, 950, 950, 1200, 1200, 800, 750]`):
  - Mảng `prefix` lỗi sẽ là `[800, 1750, 2700, 3900, 5100, 5900, 6650]`.
  - `stay_total(prefix, 0, 1) = prefix[1] - prefix[0] = 1750 - 800 = 950`.
  - Dòng báo giá sai in ra sẽ là: **`Nhận 0, trả 1: 2 đêm, 950 nghìn đồng`** (thay vì `Nhận 0, trả 1: 1 đêm, 800 nghìn đồng`).

*(Tương tự, với `nhận 5, trả 6` trên dữ liệu mẫu, `prefix[6] - prefix[5] = 6500 - 5750 = 750` thực chất đang lấy nhầm giá đêm 6 thay vì đêm 5 giá `800`.)*

## 4. Lỗi số đêm

- **Dòng gây lỗi số đêm thừa 1:** Dòng `19` trong hàm `report()` của tệp gốc:
  ```python
  nights = checkout - checkin + 1
  ```
  Vì **đêm của ngày trả phòng không tính** (đoạn nửa mở `[checkin, checkout)` giống `nightly[checkin:checkout]`), số đêm lưu trú phải là `checkout - checkin`. Việc cộng thêm `+ 1` làm mọi dòng báo giá đều thừa `1` đêm (`4` thay vì `3`, `2` thay vì `1`). Cách sửa: đổi thành `nights = checkout - checkin`.
- **Khách nhận ngày 2, trả ngày 5 ở những đêm nào:** Khách ở **`3` đêm**, cụ thể là **đêm 2, đêm 3 và đêm 4** (tương ứng `nightly[2:5] = [950, 1200, 1200]`, tổng `3350` nghìn đồng; đêm 5 không tính).

## 5. Chạy tay sau khi sửa

Sau khi sửa `prefix = [0]`, mảng cộng dồn đúng là:

```text
prefix = [0, 800, 1600, 2550, 3750, 4950, 5750, 6500]
          0   1     2     3     4     5     6     7
```

- **`stay_total(prefix, 5, 6)`:**
  - Hai phần tử được trừ: `prefix[6] = 5750` và `prefix[5] = 4950`.
  - Kết quả: `5750 - 4950 = 800` nghìn đồng (khớp `nightly[5] = 800`).
- **`stay_total(prefix, 0, 7)`:**
  - Hai phần tử được trừ: `prefix[7] = 6500` và `prefix[0] = 0`.
  - Kết quả: `6500 - 0 = 6500` nghìn đồng (khớp `800 + 800 + 950 + 1200 + 1200 + 800 + 750 = 6500`).

*(Hàm `stay_total` giữ đúng một phép trừ `return prefix[checkout] - prefix[checkin]`, không dùng `sum()` hay vòng lặp.)*

## 6. 10.000 lượt báo giá trên 365 đêm

Giả sử một năm có `n = 365` đêm và có `q = 10.000` lượt truy vấn báo giá (trường hợp xấu nhất: mỗi lượt đều tra cả năm, `checkin = 0`, `checkout = 365`):

| Phương án | Số phép toán chi tiết | Tổng số phép toán |
|---|---|---|
| **Cộng lại từ đầu mỗi lượt** | • Vòng lặp `total = 0; total += price`: `365` phép cộng/lượt × `10.000`<br>• *(Nếu cộng trực tiếp `n` số hạng `a[0] + ... + a[364]`: `364` phép cộng/lượt × `10.000`)* | **`3.650.000`** phép cộng *(hoặc `3.640.000`)* |
| **Dùng mảng cộng dồn (dựng 1 lần)** | • Dựng `prefix` 1 lần: `365` phép cộng<br>• `10.000` lượt `stay_total`: `10.000` phép trừ (`1` phép/lượt) | **`10.365`** phép cộng/trừ *(nhanh hơn khoảng **`352` lần**)* |

*Lưu ý thiết kế:* Theo chữ ký hàm `report(nightly, checkin, checkout)` của đề, mỗi lần gọi `report` sẽ gọi lại `build_prefix(nightly)` (tốn `365 + 1 = 366` phép cộng/trừ mỗi lượt, tức `3.660.000` cho `10.000` lượt). Trong hệ thống thực tế của iVIVU, cần gọi `build_prefix(nightly)` **một lần** khi tải bảng giá khách sạn rồi tái sử dụng `prefix` cho toàn bộ các lượt gọi `stay_total(prefix, checkin, checkout)`.

## 7. Độ phức tạp

Gọi `n = len(nightly)` là số đêm trong bảng giá:

| Hàm / Cấu trúc | Độ phức tạp thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| **`build_prefix(nightly)`** | **`O(n)`** | **`O(n)`** | Duyệt `nightly` đúng một lần; tạo list `prefix` dài `n + 1` |
| **`stay_total(prefix, checkin, checkout)`** | **`O(1)`** | **`O(1)`** | Chỉ truy cập 2 chỉ số và thực hiện 1 phép trừ |
| **Mảng cộng dồn `prefix`** | — | **`O(n)`** | Lưu `n + 1` số nguyên tổng tích lũy |

*(Hàm `report(nightly, checkin, checkout)` gọi lại `build_prefix(nightly)` mỗi lần nên riêng `report` tốn `O(n)` thời gian và `O(n)` bộ nhớ phụ cho mỗi lượt gọi.)*

## 8. Bộ dữ liệu thử

Kiểm thử trên `nightly = [800, 800, 950, 1200, 1200, 800, 750]` (đã sửa `tien_luu_tru.py`):

| Nhận, trả | Kết quả mong đợi (cộng tay) | Kết quả sau khi sửa |
|---|---|---|
| **Một đêm đầu tuần:** `(0, 1)` | `1 đêm`, `nightly[0] = 800` nghìn đồng | `Nhận 0, trả 1: 1 đêm, 800 nghìn đồng` *(Đạt)* |
| **Một đêm cuối tuần:** `(3, 4)` | `1 đêm`, `nightly[3] = 1200` nghìn đồng | `Nhận 3, trả 4: 1 đêm, 1200 nghìn đồng` *(Đạt)* |
| **Cả tuần:** `(0, 7)` | `7 đêm`, `800 + 800 + 950 + 1200 + 1200 + 800 + 750 = 6500` nghìn đồng | `Nhận 0, trả 7: 7 đêm, 6500 nghìn đồng` *(Đạt)* |
| **Đêm cuối cùng:** `(6, 7)` | `1 đêm`, `nightly[6] = 750` nghìn đồng | `Nhận 6, trả 7: 1 đêm, 750 nghìn đồng` *(Đạt)* |
| **Hai đêm khác giá:** `(2, 4)` | `2 đêm`, `950 + 1200 = 2150` nghìn đồng | `Nhận 2, trả 4: 2 đêm, 2150 nghìn đồng` *(Đạt)* |
