import random


def get_numbers_ticket(min, max, quantity):
    print("start")
    for arg in (min, max, quantity):
        if type(arg) != int:
            print("the types of arguments must be integer")
            return

    if min < 1 or max > 1000:
        print("the min/max must be in range from 0 to 1000")
        return

    if quantity > max - min + 1:
        print(
            f"you can`t get more numbers then exists in the range from {min} to {max}"
        )
        return

    random_nmbers = sorted(random.sample(range(min, max + 1), k=quantity))
    print(random_nmbers)


# test
get_numbers_ticket("min", 3, 1)
get_numbers_ticket(0, 10, 3)
get_numbers_ticket(1, 10, 20)
get_numbers_ticket(1, 1000, 1000)
