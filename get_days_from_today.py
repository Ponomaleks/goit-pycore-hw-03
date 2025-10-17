import datetime


def get_days_from_today(date: str) -> int | None:
    today = datetime.datetime.today().date()
    try:
        target_date = datetime.datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        print("The date format is incorrect. Input date as yyyy-mm-dd")
        return None
    except TypeError:
        print("The date type is incorrect. Input string")
        return None
    else:
        delta = today - target_date
        return delta.days


# test
print(get_days_from_today("2025-10-10"))
print(get_days_from_today("2025-10-15"))
print(get_days_from_today("2026-10-13"))
print(get_days_from_today("20-25-10-13"))
print(get_days_from_today(2025 - 10 - 13))
