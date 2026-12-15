# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem hàng đợi | Không có | Các yêu cầu theo thứ tự xử lý và số đang chờ | Hàng rỗng có tổng bằng không |
| Gửi yêu cầu | Điện thoại và tiền dạng chuỗi | Mã YC mới và số tiền | Điện thoại hoặc tiền sai định dạng, sai phạm vi |
| Xử lý yêu cầu | Số lượng dạng chuỗi | Tối đa k yêu cầu đầu hàng theo thứ tự | k sai hoặc hàng đợi trống |
| Đo ba cách | Không có | Thời gian lấy hết hàng và dung lượng list, deque | Không có |
| Thoát | Lựa chọn menu | Lời cảm ơn và kết thúc | Lựa chọn ngoài khoảng 1 đến 5 |

## 2. Luồng chương trình

Tạo hàng mẫu rồi lặp menu. Gửi yêu cầu hợp lệ vào cuối deque. Xử lý bằng popleft để phục vụ theo FIFO. Có thể xem hàng, đo ba cách hoặc thoát. Lỗi dữ liệu được báo và menu tiếp tục.

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | O của n | O của n bình phương |
| LinkedQueue | O của 1 | O của n |
| deque.popleft | O của 1 | O của n |

Python 3.14.5 trên Windows 11. Thời gian một lần lấy hết hàng, tính bằng mili giây.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 31.385 | 4.565 | 1.228 |
| 40.000 | 137.217 | 8.800 | 2.330 |
| 80.000 | 539.480 | 17.604 | 4.470 |

## 4. Bộ nhớ

`memory_report` đo chính container bằng `sys.getsizeof`, không tính các số nguyên bên trong. Với 20.000 phần tử, list dùng 160056 byte và deque dùng 165496 byte. LinkedQueue tạo một node cho mỗi yêu cầu nên có thêm chi phí lưu node và liên kết; cả ba cách đều cần O của n bộ nhớ.

## 5. Kết luận

`deque` phù hợp nhất cho hàng FIFO: thêm cuối và lấy đầu đều O của 1, dễ dùng và đo được nhanh nhất ở các cỡ trên. LinkedQueue cũng có thao tác đầu hàng O của 1 nhưng mỗi yêu cầu cần một node. List đơn giản nhưng pop(0) phải dịch phần tử, nên lấy hết hàng tốn O của n bình phương.
