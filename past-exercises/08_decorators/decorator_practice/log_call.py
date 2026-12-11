"""Exercise 1: decorator that prints a function's parameters and return value."""

from functools import wraps


def log_call(func):
    @wraps(func)  # keep the decorated function's name and docstring
    def wrapper(*args, **kwargs):
        print(f"Llamando a {func.__name__} con args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} retornó {result}")
        return result
    return wrapper


@log_call
def add(a, b):
    return a + b


if __name__ == "__main__":
    add(2, 3)
    add(a=10, b=5)
