"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def show_queue(queue):
    """In các yêu cầu đang chờ theo thứ tự xử lý."""
    for request in queue.requests:
        code, phone, amount = request
        print(f"{code} | {phone} | {money(amount)}")
    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def show_benchmark():
    """In thời gian lấy hết hàng và dung lượng list cùng deque."""
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) | list (byte) | deque (byte)")
    for size, list_ms, linked_ms, deque_ms in bench_drain(SIZES):
        list_bytes, deque_bytes = memory_report(size)
        print(f"{size} | {list_ms:.3f} | {linked_ms:.3f} | {deque_ms:.3f} | {list_bytes} | {deque_bytes}")


def main():
    """Lặp menu, báo lỗi dữ liệu và tiếp tục hoạt động."""
    queue = make_queue()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        try:
            if choice == "1":
                show_queue(queue)
            elif choice == "2":
                phone = input("Số điện thoại: ")
                amount = input("Số tiền (đồng): ")
                request = submit(queue, phone, amount)
                print(f"Đã nhận {request[0]}: {money(request[2])}.")
            elif choice == "3":
                count_text = input("Số yêu cầu cần xử lý: ")
                handled = process(queue, count_text)
                for request in handled:
                    print(f"Đã xử lý {request[0]}: {money(request[2])}")
            elif choice == "4":
                show_benchmark()
            elif choice == "5":
                print("MoMo cảm ơn bạn!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
