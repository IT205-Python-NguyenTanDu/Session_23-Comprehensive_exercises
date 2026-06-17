from datetime import datetime as dt


def validate_time(time_string: str) -> bool:
    try:
        dt.strptime(time_string, "%H:%M")
        return True
    except ValueError:
        return False
