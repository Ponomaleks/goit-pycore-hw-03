from datetime import datetime, timedelta


def get_upcoming_birthdays(users):
    today = datetime.today().date()
    result = []

    date_format = "%Y.%m.%d"
    current_year = today.year

    for user in users:
        user_birthday = datetime.strptime(user["birthday"], date_format).date()
        birthday_this_year = user_birthday.replace(year=current_year)

        next_birthday = (
            birthday_this_year
            if birthday_this_year > today
            else user_birthday.replace(year=current_year + 1)
        )

        days_before_birthday = (next_birthday - today).days

        if days_before_birthday > 6:
            continue

        week_day = next_birthday.weekday()
        if week_day >= 5:
            next_birthday += timedelta(days=7 - week_day)

        result.append(
            {
                "name": user["name"],
                "congratulation_date": next_birthday.strftime(date_format),
            }
        )

    return result


# test
# today = datetime.strptime("2024.01.22", date_format).date()  # test date
users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"},
    {"name": "Lilu Dallas", "birthday": "1990.01.10"},
]


upcoming_birthdays = get_upcoming_birthdays(users)


print("Список привітань на цьому тижні:", upcoming_birthdays)
