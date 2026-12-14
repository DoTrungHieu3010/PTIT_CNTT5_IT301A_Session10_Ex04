# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem bài đang đọc** | Lựa chọn menu `1` (`str`) | `Đang đọc: <mã bài>` (mặc định ban đầu là `A100`) | Không có lỗi; trạng thái `current`, `back`, `forward` giữ nguyên |
| **2. Mở bài** | Lựa chọn menu `2` (`str`), mã bài (`str`, chấp nhận chữ thường và khoảng trắng thừa) | `Đang đọc: <MÃ BÀI VIẾT HOA>` (đưa bài cũ vào cuối `back`, xóa sạch `forward`; nếu `back` đã đủ 5 bài thì bài cũ nhất tự rơi ra) | - Mã sai dạng `A` + 3 chữ số (vd `B12`, `A12`, `A1234`, `""`, `Aabc`): `Lỗi: Mã bài phải có dạng A và 3 chữ số`<br>- Mở lại đúng bài đang đọc (vd đang ở `A202`, nhập `A202` hoặc `a202`): `Lỗi: Bạn đang đọc bài A202`<br>- Bẫy 1 (mở bài mới sau khi quay lại): danh sách `forward` bị xóa sạch<br>- Bẫy 2 (đủ 5 bài): bài cũ nhất rời khỏi `back`, bài vừa đọc luôn được giữ |
| **3. Quay lại** | Lựa chọn menu `3` (`str`) | `Đang đọc: <mã bài gần nhất trong back>` (đẩy bài hiện tại lên đỉnh `forward`, lấy phần tử cuối `back`) | `back` rỗng: `Lỗi: Không có bài để quay lại` |
| **4. Tiến tới** | Lựa chọn menu `4` (`str`) | `Đang đọc: <mã bài trên đỉnh forward>` (đẩy bài hiện tại vào cuối `back`, lấy phần tử cuối `forward`) | `forward` rỗng (chưa quay lại hoặc vừa mở bài mới): `Lỗi: Không có bài để tiến tới` |
| **5. Xem lịch sử** | Lựa chọn menu `5` (`str`), sau đó chọn menu phụ `1` (quay lại) hoặc `2` (tiến tới) (`str`) | Danh sách mã bài nối bằng `", "`, **bài sẽ tới trước đứng trước** (không làm thay đổi `back`, `forward` — Bẫy 4) | - Danh sách tương ứng rỗng: `(trống)`<br>- Menu phụ nhập khác `1`/`2` (vd `x`): `Lựa chọn không hợp lệ.` |
| **6. Thoát** | Lựa chọn menu `6` (`str`) | `Cảm ơn bạn đã đọc VnExpress!` và kết thúc chương trình | Không có |
| **Nhập sai menu chính** | Chuỗi khác `1`–`6` (vd `x`, `0`, `9`, `""`) | *(Không hợp lệ)* | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và tiếp tục vòng lặp menu |

## 2. Luồng chương trình

### Luồng nghiệp vụ (`doc_bao.py`)

```text
Hàm visit(reader, text):
    code = check_code(text)         # strip().upper(), kiểm tra dạng A + 3 chữ số
    Nếu code == reader.current:
        báo ValueError("Bạn đang đọc bài " + code)
    reader.back.append(reader.current)  # deque(maxlen=5) tự bỏ bài cũ nhất nếu đã đủ 5
    reader.current = code
    reader.forward.clear()              # mở bài mới -> xóa sạch lịch sử tiến tới
    trả về code

Hàm go_back(reader):
    Nếu reader.back rỗng:
        báo ValueError("Không có bài để quay lại")
    reader.forward.append(reader.current)
    reader.current = reader.back.pop()  # lấy bài gần nhất ở cuối deque
    trả về reader.current

Hàm go_forward(reader):
    Nếu reader.forward rỗng:
        báo ValueError("Không có bài để tiến tới")
    reader.back.append(reader.current)
    reader.current = reader.forward.pop() # lấy bài trên đỉnh stack forward
    trả về reader.current

Hàm history(reader, which):
    Nếu which == "back":
        trả về list(reversed(reader.back))     # không làm đổi reader.back
    Nếu which == "forward":
        trả về list(reversed(reader.forward))  # không làm đổi reader.forward
```

### Luồng chương trình menu (`main.py`)

```text
1. Khởi tạo reader = Reader() (current = "A100", back = deque(maxlen=5), forward = []).
2. Lặp vô hạn:
   a. In menu chính (1-6) bằng show_menu().
   b. Đọc choice = input("Chọn chức năng (1-6): ").strip().
   c. Xử lý theo choice:
      - "1": In "Đang đọc: " + reader.current.
      - "2": Đọc mã bài -> gọi visit(reader, text) trong try/except ValueError.
             Thành công in "Đang đọc: <mã>", lỗi in "Lỗi: <thông báo>".
      - "3": Gọi go_back(reader) trong try/except ValueError.
             Thành công in "Đang đọc: <mã>", lỗi in "Lỗi: <thông báo>".
      - "4": Gọi go_forward(reader) trong try/except ValueError.
             Thành công in "Đang đọc: <mã>", lỗi in "Lỗi: <thông báo>".
      - "5": In menu phụ (1: quay lại, 2: tiến tới), đọc sub_choice:
             + "1": lấy history(reader, "back"), rỗng in "(trống)", không rỗng nối bằng ", ".
             + "2": lấy history(reader, "forward"), rỗng in "(trống)", không rỗng nối bằng ", ".
             + Khác: in "Lựa chọn không hợp lệ.".
      - "6": In "Cảm ơn bạn đã đọc VnExpress!" và thoát vòng lặp.
      - Khác: In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.".
```

## 3. Trạng thái sau từng thao tác

### Màn hình mẫu của đề

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo `Reader()` | `A100` | `[]` | `[]` |
| Chọn `3` (Quay lại -> lỗi vì `back` rỗng) | `A100` | `[]` | `[]` |
| Chọn `2`, nhập `a201` (chuẩn hóa `A201`) | `A201` | `['A100']` | `[]` |
| Chọn `2`, nhập `A202` | `A202` | `['A100', 'A201']` | `[]` |
| Chọn `2`, nhập `A202` (lỗi: đang đọc `A202`) | `A202` | `['A100', 'A201']` | `[]` |

### Minh họa tiếp các bẫy quan trọng (quay lại, mở bài mới xóa `forward`, đủ 5 bài)

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Chọn `2`, nhập `B12` (lỗi: sai định dạng) | `A202` | `['A100', 'A201']` | `[]` |
| Chọn `3` (Quay lại lần 1) | `A201` | `['A100']` | `['A202']` |
| Chọn `3` (Quay lại lần 2) | `A100` | `[]` | `['A202', 'A201']` |
| Chọn `5` -> `2` (Xem `forward`: in `A201, A202`) | `A100` | `[]` | `['A202', 'A201']` |
| Chọn `4` (Tiến tới) | `A201` | `['A100']` | `['A202']` |
| Chọn `2`, nhập `A305` (Bẫy 1: xóa sạch `forward`) | `A305` | `['A100', 'A201']` | `[]` |
| Mở lần lượt `A306`, `A307`, `A308`, `A309` (Bẫy 2: đủ 5 bài, `A100` rơi ra) | `A309` | `['A201', 'A305', 'A306', 'A307', 'A308']` | `[]` |

## 4. deque(maxlen) và Big-O

### Vì sao xóa phần tử đầu `list` mỗi lần đầy vừa chậm vừa dễ sai?
- **Chậm về hiệu năng ($O(k)$ với $k$ là kích thước lịch sử):** `list` trong Python là mảng động liên tiếp trong bộ nhớ. Khi gọi `list.pop(0)` hoặc `del list[0]` để bỏ phần tử cũ nhất, Python buộc phải dịch toàn bộ các phần tử còn lại sang trái 1 vị trí. Nếu mở rộng giới hạn lịch sử lớn hơn (hàng nghìn/chục nghìn mục), chi phí dịch chuyển lặp đi lặp lại sẽ rất tốn kém.
- **Dễ sai về logic:** Lập trình viên phải tự viết điều kiện kiểm tra kích thước (`if len(back) >= MAX_BACK`), tự quản lý thứ tự chèn/xóa (dễ nhầm giữa đầu và cuối `list`, ví dụ dùng nhầm `pop()` thay vì `pop(0)` hoặc cắt sai lát cắt `back = back[:-1]` khiến **xóa nhầm bài vừa đọc** thay vì bài cũ nhất).

### `collections.deque(maxlen=5)` làm gì khi `append` lúc đã đủ?
- `deque` được cài đặt bằng danh sách liên kết hai chiều các khối mảng (doubly-linked list of blocks), nên thêm/xóa ở cả hai đầu đều mất $O(1)$.
- Khi khởi tạo với `maxlen=5` và số phần tử đang là 5, lúc gọi `back.append(x)`: `deque` **tự động loại bỏ phần tử ở đầu trái** (bài cũ nhất) và **thêm `x` vào đầu phải** (bài vừa đọc) trong đúng một thao tác nguyên tử $O(1)$. Nhờ vậy không cần kiểm tra `len(back)` thủ công và không bao giờ xóa nhầm bài vừa đọc.

### Độ phức tạp Big-O của các thao tác
Đặt $M = \text{MAX\_BACK} = 5$ là giới hạn cố định của `back` và $f = |\text{forward}|$ là số bài trong danh sách tiến tới:

| Thao tác | Độ phức tạp thời gian | Độ phức tạp không gian phụ | Giải thích |
|---|---|---|---|
| `check_code(text)` | $O(1)$ | $O(1)$ | Chỉ chuẩn hóa và kiểm tra chuỗi ngắn (kiểm tra độ dài 4, ký tự đầu và 3 chữ số) |
| `visit(reader, text)` | $O(1)$ *(hoặc $O(f)$ khi giải phóng `forward`)* | $O(1)$ | `back.append()` mất $O(1)$ với `deque(maxlen=5)`; `forward.clear()` giải phóng tham chiếu $f$ phần tử |
| `go_back(reader)` | $O(1)$ | $O(1)$ | `forward.append()` là $O(1)$ amortized, `back.pop()` là $O(1)$ |
| `go_forward(reader)` | $O(1)$ | $O(1)$ | `back.append()` là $O(1)$, `forward.pop()` là $O(1)$ |
| `history(reader, "back")` | $O(M) = O(1)$ | $O(M) = O(1)$ | Tạo `list` mới đảo ngược từ tối đa $M = 5$ phần tử |
| `history(reader, "forward")` | $O(f)$ | $O(f)$ | Tạo `list` mới đảo ngược từ $f$ phần tử của `forward` |
| Xóa đầu `list` (`pop(0)`) (cách cũ) | $O(n)$ | $O(1)$ | Phải dịch chuyển $n - 1$ phần tử còn lại sang trái |
