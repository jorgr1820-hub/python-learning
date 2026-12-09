"""Usage example: the User class together with the three decorators."""

from datetime import date

from adult_user import User, require_adult
from log_call import log_call
from require_numbers import require_numbers


@log_call
@require_numbers
def calculate_discount(price, percentage):
    return price * percentage / 100


@log_call
@require_adult
def register_for_driving_test(user):
    return f"Inscrito: usuario de {user.age} años"


def main():
    ana = User(date(1998, 3, 20))
    luis = User(date(2012, 11, 5))
    print(f"Ana tiene {ana.age} años, Luis tiene {luis.age} años")

    print("\n--- @log_call + @require_numbers ---")
    calculate_discount(20000, 15)
    try:
        calculate_discount(20000, "15")
    except TypeError as error:
        print(f"Error: {error}")

    print("\n--- @log_call + @require_adult ---")
    register_for_driving_test(ana)
    try:
        register_for_driving_test(luis)
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
