"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            # Xem bài hiện tại
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            # Mở bài mới
            article_text = input("Mã bài: ")
            try:
                article_code = visit(reader, article_text)
                print(f"Đang đọc: {article_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            # Quay lại bài trước đó
            try:
                article_code = go_back(reader)
                print(f"Đang đọc: {article_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            # Tiến tới bài vừa rời đi
            try:
                article_code = go_forward(reader)
                print(f"Đang đọc: {article_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            # Menu phụ xem lịch sử quay lại / tiến tới
            print("1. Danh sách có thể quay lại")
            print("2. Danh sách có thể tiến tới")
            sub_choice = input("Chọn danh sách (1-2): ").strip()
            if sub_choice == "1":
                back_items = history(reader, "back")
                print(", ".join(back_items) if back_items else "(trống)")
            elif sub_choice == "2":
                forward_items = history(reader, "forward")
                print(", ".join(forward_items) if forward_items else "(trống)")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
