"""Exercise 3: User with date_of_birth and age, plus a decorator that only
lets adult users through."""

from datetime import date
from functools import wraps

ADULT_AGE = 18
UNDERAGE_MESSAGE = "El usuario debe ser mayor de edad"


def calculate_age(date_of_birth, today):
    """Full years between date_of_birth and today."""
    # Subtract one year if this year's birthday has not happened yet.
    birthday_pending = (today.month, today.day) < (date_of_birth.month, date_of_birth.day)
    return today.year - date_of_birth.year - birthday_pending


class User:
    def __init__(self, date_of_birth):
        self.date_of_birth = date_of_birth

    @property
    def age(self):
        # Computed on every access so it is never out of date.
        return calculate_age(self.date_of_birth, date.today())

    def __repr__(self):
        # Readable form for prints and logs such as @log_call.
        return f"User(date_of_birth={self.date_of_birth})"


def require_adult(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        users = [value for value in (*args, *kwargs.values()) if isinstance(value, User)]
        if not users:
            raise TypeError(f"{func.__name__} debe recibir un User como parámetro")
        for user in users:
            if user.age < ADULT_AGE:
                raise ValueError(UNDERAGE_MESSAGE)
        return func(*args, **kwargs)
    return wrapper


@require_adult
def buy_alcohol(user):
    return f"Compra aprobada para un usuario de {user.age} años"


if __name__ == "__main__":
    adult = User(date(1995, 6, 15))
    minor = User(date(2015, 6, 15))

    print(buy_alcohol(adult))
    try:
        buy_alcohol(minor)
    except ValueError as error:
        print(error)
