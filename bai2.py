"""
1. Lỗi IndexError: tuple index out of range xảy ra vì chương trình cố truy cập p[2] trong khi dữ liệu của SofM chỉ có 2 phần tử:("SofM", 150)
Levi không bị lỗi vì dữ liệu có đủ 3 phần tử: ("Levi", 120, 2500)

2. Nếu sửa SofM thành: ("SofM", 150, 2800) thì chương trình sẽ chạy đến Optimus và lỗi tại dòng: int(r)
vì: int("N/A") không thể chuyển chữ "N/A" thành số. Lỗi xuất hiện là:ValueError

3. print("Đang xử lý:", p) giúp xác định chương trình đang xử lý bản ghi nào trước khi bị sập. Nhờ đó dễ tìm ra tuyển thủ hoặc dữ liệu gây lỗi để sửa


4. 
    ds = player_records
    p = record
    t = name
    m = matches
    r = mmr
    b = bonus

"""
# Dữ liệu từ API: (Tên, Số trận, MMR)
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:

        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]

            mmr = int(mmr)

            bonus = calculate_bonus(matches, mmr)

            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            name = record[0]
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            name = record[0]
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


# Chạy chương trình
process_bonus(player_records)