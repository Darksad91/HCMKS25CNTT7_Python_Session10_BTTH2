playlist = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC =====")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue

    if choice == 1:
        print("\n1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí bất kỳ")

        try:
            sub_choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
            continue

        song_name = input("Nhập tên bài hát: ")

        if sub_choice == 1:
            playlist.append(song_name)
            print(f"Đã thêm bài hát '{song_name}' vào cuối danh sách.")
            print(f"Số lượng bài hát hiện tại: {len(playlist)}")

        elif sub_choice == 2:
            try:
                index = int(input("Nhập vị trí muốn chèn: "))

                if index < 0 or index > len(playlist):
                    print("Vị trí không hợp lệ.")
                else:
                    playlist.insert(index, song_name)
                    print(f"Đã chèn bài hát '{song_name}' vào vị trí {index}.")
                    print(f"Số lượng bài hát hiện tại: {len(playlist)}")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        else:
            print("Lựa chọn không hợp lệ.")

    elif choice == 2:
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
        else:
            print("\n===== DANH SÁCH PHÁT =====")
            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")

    elif choice == 3:
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            continue

        print("\n1. Xóa theo tên bài hát")
        print("2. Xóa theo vị trí")

        try:
            sub_choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
            continue

        if sub_choice == 1:
            song_name = input("Nhập tên bài hát cần xóa: ")

            if song_name in playlist:
                playlist.remove(song_name)
                print(f"Đã xóa bài hát '{song_name}' khỏi danh sách.")
            else:
                print("Không tìm thấy bài hát trong danh sách phát.")

        elif sub_choice == 2:
            try:
                index = int(input("Nhập vị trí cần xóa: "))

                if index < 0 or index >= len(playlist):
                    print("Vị trí không hợp lệ.")
                else:
                    removed_song = playlist.pop(index)
                    print(f"Đã xóa bài hát '{removed_song}' khỏi danh sách.")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        else:
            print("Lựa chọn không hợp lệ.")

    elif choice == 4:
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            continue

        print("\n1. Sắp xếp theo bảng chữ cái")
        print("2. Trích xuất 3 bài hát đầu tiên")

        try:
            sub_choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
            continue

        if sub_choice == 1:
            playlist.sort()
            print("Danh sách sau khi sắp xếp:")
            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")

        elif sub_choice == 2:
            print("3 bài hát đầu tiên:")
            for song in playlist[:3]:
                print(song)

        else:
            print("Lựa chọn không hợp lệ.")

    elif choice == 5:
        print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ.")