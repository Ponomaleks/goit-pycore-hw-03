import re


def normalize_phone(phone_number):
    clean_reg_exp = r"\D"
    result_reg_exp = r"^\+380\d{9}$"

    if type(phone_number) != str:
        try:
            phone_number = str(phone_number)
        except:
            print(f"Невірний формат номера: {phone_number}")
            return None

    digits = re.sub(
        clean_reg_exp, "", phone_number
    )  # я прибираю все окрім цифр, + легше додати ніж пропустити всередині виразу або ускладнювати regExp

    if len(digits) == 9:
        digits = (
            "380" + digits
        )  # коду України +380, тому я додав також варіант що користувач ввів номер без +380
    elif len(digits) == 10:
        digits = "38" + digits
    elif len(digits) == 12:
        pass
    else:
        print(f"Невірний формат номера: {phone_number}")
        return None

    phone_number = "+" + digits

    if re.match(result_reg_exp, phone_number):
        return phone_number
    else:
        print(f"Невірний формат номера: {phone_number}")
        return None


# test
raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    380501234567,
    501234567,
    "+380501234567",
    "    +38(050)123-32-34",
    "503451234",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
