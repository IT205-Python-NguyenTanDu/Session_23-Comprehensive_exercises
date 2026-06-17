from datetime import datetime as dt


def evaluate_flex_time(attendance_book: list) -> None:
    print("\n--- ĐÁNH GIÁ VI PHẠM FLEX-TIME ---")

    latest_allowed = dt.strptime("10:00", "%H:%M")
    required_hours = 9

    for employee in attendance_book:
        employee_id = employee["id"]
        clock_in, clock_out = employee["times"]

        if clock_out is None:
            print(f"{employee_id} - Bỏ qua: Chưa chấm công ra.")
            continue

        clock_in_time  = dt.strptime(clock_in,  "%H:%M")
        clock_out_time = dt.strptime(clock_out, "%H:%M")

        if clock_in_time > latest_allowed:
            print(f"{employee_id} - Vi phạm: Đến muộn quá 90 phút.")
            continue

        working_seconds = (clock_out_time - clock_in_time).total_seconds()
        working_hours   = working_seconds / 3600

        if working_hours < required_hours:
            print(f"{employee_id} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{employee_id} - Hợp lệ: Hoàn thành ca làm việc.")
