"""Exercise 2: decorator that raises if any parameter is not a number."""

from functools import wraps


def is_number(value):
    # bool is a subclass of int, but True/False are not real numbers here.
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def require_numbers(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for position, value in enumerate(args):
            if not is_number(value):
                raise TypeError(
                    f"El parámetro en la posición {position} no es un número: {value!r}"
                )
        for name, value in kwargs.items():
            if not is_number(value):
                raise TypeError(f"El parámetro '{name}' no es un número: {value!r}")
        return func(*args, **kwargs)
    return wrapper


@require_numbers
def multiply(a, b):
    return a * b


if __name__ == "__main__":
    print(multiply(4, 2.5))  # 10.0
    try:
        multiply(4, "2")
    except TypeError as error:
        print(error)
