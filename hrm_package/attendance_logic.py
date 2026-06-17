from hrm_package.validator import validate_time


def find_employee_by_id(attendance_book: list, employee_id: str) -> int:
    for index, employee in enumerate(attendance_book):
        if employee["id"] == employee_id:
            return index
    return -1


def clock_in(attendance_book: list) -> None:
    employee_id = input("Nhập mã nhân viên: ").strip()

    if find_employee_by_id(attendance_book, employee_id) != -1:
        print(f"Lỗi: Mã nhân viên {employee_id} đã tồn tại trong hệ thống!")
        return

    employee_name = input("Nhập tên nhân viên: ").strip()

    clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()
    if not validate_time(clock_in_time):
        print("Lỗi: Định dạng giờ không hợp lệ. Vui lòng nhập theo định dạng HH:MM.")
        return

    new_record = {
        "id": employee_id,
        "name": employee_name,
        "times": (clock_in_time, None),
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {employee_id} chấm công vào lúc {clock_in_time}!")


def clock_out(attendance_book: list) -> None:
    employee_id = input("Nhập mã nhân viên: ").strip()

    index = find_employee_by_id(attendance_book, employee_id)
    if index == -1:
        print(f"Lỗi: Không tìm thấy nhân viên có mã {employee_id}.")
        return

    employee = attendance_book[index]

    if employee["times"][1] is not None:
        print(f"Lỗi: Nhân viên {employee_id} đã chấm công ra lúc {employee['times'][1]}.")
        return

    clock_out_time = input("Nhập giờ ra (HH:MM): ").strip()
    if not validate_time(clock_out_time):
        print("Lỗi: Định dạng giờ không hợp lệ. Vui lòng nhập theo định dạng HH:MM.")
        return

    clock_in_time = employee["times"][0]
    employee["times"] = (clock_in_time, clock_out_time)
    print(f"Thành công: Đã ghi nhận {employee_id} chấm công ra lúc {clock_out_time}!")
