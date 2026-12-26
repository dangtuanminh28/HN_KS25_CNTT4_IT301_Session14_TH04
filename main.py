"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def stats_menu(tickets, scanned):
    print("1. Đã vào  2. Chưa vào")
    choice_mini = input("Chọn: ").strip()
    match choice_mini:
        case "1":
            print(arrived_line(tickets, scanned))
        case "2":
            waiting = not_arrived(tickets, scanned)
            if len(waiting) == 0:
                print("Chưa vào: không có")
            else:
                print("Chưa vào: " + ", ".join(waiting))
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()
    scanned = set()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            match choice:
                case "1":
                    code_text = input("Mã vé: ")
                    seat = scan(tickets, scanned, code_text)
                    print(f"Mời vào, ghế {seat}.")
                case "2":
                    code_text = input("Mã vé: ")
                    seat = refund(tickets, scanned, code_text)
                    print(f"Đã hoàn vé, ghế {seat} được mở bán lại.")
                case "3":
                    stats_menu(tickets, scanned)
                case "4":
                    print(f"{arrived_line(tickets, scanned)}. Đóng cửa phòng chiếu!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")

if __name__ == "__main__":
    main()