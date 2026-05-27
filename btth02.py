# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# INPUT:
# Người dùng nhập lựa chọn menu
# Nhập tên bài hát
# Nhập vị trí muốn chèn
# Nhập tên bài hát muốn xóa
# Nhập số thứ tự muốn xóa

# OUTPUT:
# Hiển thị danh sách phát
# Hiển thị thông báo thêm / xóa thành công
# Hiển thị 3 bài hát đầu tiên
# Hiển thị lỗi nếu nhập sai

# THIẾT KẾ GIẢI PHÁP:
# Dùng while True để tạo menu lặp
# Dùng match-case xử lý menu
# Dùng enumerate() để hiển thị STT
# append() để thêm cuối danh sách
# insert() để chèn vào vị trí cụ thể
# remove() để xóa theo tên
# pop() để xóa theo vị trí
# sort() để sắp xếp A-Z
# slicing [:3] để lấy 3 bài hát đầu tiên

# THIẾT KẾ THUẬT TOÁN
# B1: Khởi tạo playlist rỗng
# B2: Hiển thị menu bằng while True
# B3: Người dùng chọn chức năng
# CASE 1: Thêm bài hát bằng append() hoặc insert()
# CASE 2: Hiển thị playlist bằng enumerate()
# CASE 3: Xóa bài hát bằng remove() hoặc pop()
# CASE 4: sort() danh sách và hiển thị 3 bài đầu bằng slicing [:3]
# CASE 5: Thoát chương trình
# B4: Kiểm tra các trường hợp lỗi:
# Danh sách rỗng
# Sai vị trí
# Không tìm thấy bài hát
# Menu không hợp lệ

playlist = []
while True:
    print("""
========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
=================================================
""")
    choice = input("Nhập lựa chọn của bạn: ")
    if choice not in ["1", "2", "3", "4", "5"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue
    match choice:
        case "1":
            print("""
--- THÊM BÀI HÁT ---
1. Thêm vào cuối danh sách
2. Chèn vào vị trí cụ thể
""")

            sub_choice = input("Nhập lựa chọn: ")
            if sub_choice not in ["1", "2"]:
                print("Lựa chọn không hợp lệ")
                continue
            song_name = input("Nhập tên bài hát: ").strip()
            if song_name == "":
                print("Tên bài hát không được để trống!")
                continue

            if sub_choice == "1":
                playlist.append(song_name)
                print(f"Đã thêm bài hát {song_name}")
                print(f"Tổng số bài hát: {len(playlist)}")

            elif sub_choice == "2":
                position = int(input("Nhập vị trí muốn chèn: "))
                if position < 0 or position > len(playlist):
                    print("Vị trí không hợp lệ.")

                else:
                    playlist.insert(position, song_name)

                    print(f"Đã chèn bài hát {song_name}")
                    print(f"Tổng số bài hát: {len(playlist)}")

        case "2":
            if len(playlist) <= 0:
                print("Danh sách phát hiện đang trống!")
                continue

            print("--- DANH SÁCH PHÁT ---")
            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")
            print(f"Tổng số bài hát: {len(playlist)}")
        case "3":
            if len(playlist) <= 0:
                print("Danh sách phát hiện đang trống!")
                continue

            print("""
--- XÓA BÀI HÁT ---
1. Xóa theo tên bài hát
2. Xóa theo số thứ tự
""")
            delete_choice = input("Nhập lựa chọn: ")
            if delete_choice == "1":
                song_name = input("Nhập tên bài hát muốn xóa: ").strip()
                if song_name not in playlist:
                    print("Không tìm thấy bài hát trong danh sách phát.")
                else:
                    playlist.remove(song_name)
                    print(f"Đã xóa bài hát {song_name} khỏi danh sách")

            elif delete_choice == "2":
                position = int(input("Nhập số thứ tự muốn xóa: "))
                if position <= 0 or position > len(playlist):
                    print("Vị trí không hợp lệ.")
                else:
                    deleted_song = playlist.pop(position - 1)
                    print(f"Đã xóa bài hát {deleted_song} khỏi danh sách")
            else:
                print("Lựa chọn không hợp lệ")

        case "4":

            if len(playlist) <= 0:
                print("Danh sách phát hiện đang trống!")
                continue

            print("""
--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
2. Hiển thị 3 bài hát đầu tiên
""")
            sort_choice = input("Nhập lựa chọn: ")
            if sort_choice == "1":
                playlist.sort()
                print("Đã sắp xếp danh sách phát!")
                for index, song in enumerate(playlist, start=1):
                    print(f"{index}. {song}")
            elif sort_choice == "2":

                print("\n3 bài hát đầu tiên:")
                for index, song in enumerate(playlist[:3], start=1):
                    print(f"{index}. {song}")
            else:
                print("Lựa chọn không hợp lệ")

        case "5":

            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break