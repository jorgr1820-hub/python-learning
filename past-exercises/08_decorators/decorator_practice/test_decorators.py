"""Tests for log_call.py, require_numbers.py and adult_user.py."""

import io
import unittest
from datetime import date
from unittest.mock import patch

from adult_user import UNDERAGE_MESSAGE, User, calculate_age, require_adult
from log_call import log_call
from require_numbers import require_numbers


def years_ago(years):
    """Today's date `years` years back (Feb 29 falls back to Feb 28)."""
    today = date.today()
    try:
        return today.replace(year=today.year - years)
    except ValueError:
        return today.replace(year=today.year - years, day=28)


class TestLogCall(unittest.TestCase):
    def call_and_capture(self, func, *args, **kwargs):
        with patch("sys.stdout", new_callable=io.StringIO) as output:
            result = func(*args, **kwargs)
        return result, output.getvalue().splitlines()

    def test_prints_positional_parameters_and_return(self):
        @log_call
        def add(a, b):
            return a + b

        result, lines = self.call_and_capture(add, 2, 3)
        self.assertEqual(result, 5)
        self.assertEqual(lines, [
            "Llamando a add con args=(2, 3) kwargs={}",
            "add retornó 5",
        ])

    def test_prints_keyword_parameters(self):
        @log_call
        def greet(name, greeting="Hola"):
            return f"{greeting}, {name}"

        result, lines = self.call_and_capture(greet, "Ana", greeting="Buenas")
        self.assertEqual(result, "Buenas, Ana")
        self.assertEqual(lines, [
            "Llamando a greet con args=('Ana',) kwargs={'greeting': 'Buenas'}",
            "greet retornó Buenas, Ana",
        ])

    def test_keeps_function_name(self):
        @log_call
        def add(a, b):
            return a + b

        self.assertEqual(add.__name__, "add")


class TestRequireNumbers(unittest.TestCase):
    def setUp(self):
        @require_numbers
        def multiply(a, b):
            return a * b

        self.multiply = multiply

    def test_accepts_int_and_float(self):
        self.assertEqual(self.multiply(4, 2.5), 10.0)

    def test_accepts_keyword_numbers(self):
        self.assertEqual(self.multiply(a=3, b=2), 6)

    def test_rejects_string(self):
        with self.assertRaises(TypeError) as context:
            self.multiply(4, "2")
        self.assertIn("posición 1", str(context.exception))

    def test_rejects_keyword_string(self):
        with self.assertRaises(TypeError) as context:
            self.multiply(4, b="2")
        self.assertIn("'b'", str(context.exception))

    def test_rejects_none_and_list(self):
        with self.assertRaises(TypeError):
            self.multiply(None, 2)
        with self.assertRaises(TypeError):
            self.multiply([1], 2)

    def test_rejects_bool(self):
        with self.assertRaises(TypeError):
            self.multiply(True, 2)

    def test_function_not_called_when_invalid(self):
        calls = []

        @require_numbers
        def record(a):
            calls.append(a)

        with self.assertRaises(TypeError):
            record("x")
        self.assertEqual(calls, [])


class TestUser(unittest.TestCase):
    def test_has_date_of_birth(self):
        birth = date(2000, 1, 1)
        self.assertEqual(User(birth).date_of_birth, birth)

    def test_repr_shows_date_of_birth(self):
        self.assertEqual(repr(User(date(2000, 1, 1))), "User(date_of_birth=2000-01-01)")

    def test_age_is_a_property(self):
        self.assertIsInstance(User.__dict__["age"], property)

    def test_age_from_today(self):
        self.assertEqual(User(years_ago(30)).age, 30)

    def test_calculate_age_before_and_after_birthday(self):
        birth = date(2000, 6, 15)
        self.assertEqual(calculate_age(birth, date(2018, 6, 14)), 17)
        self.assertEqual(calculate_age(birth, date(2018, 6, 15)), 18)
        self.assertEqual(calculate_age(birth, date(2018, 12, 31)), 18)


class TestRequireAdult(unittest.TestCase):
    def setUp(self):
        @require_adult
        def enter_club(user):
            return "Bienvenido"

        self.enter_club = enter_club

    def test_adult_passes(self):
        self.assertEqual(self.enter_club(User(years_ago(30))), "Bienvenido")

    def test_exactly_18_passes(self):
        self.assertEqual(self.enter_club(User(years_ago(18))), "Bienvenido")

    def test_minor_raises(self):
        with self.assertRaises(ValueError) as context:
            self.enter_club(User(years_ago(17)))
        self.assertEqual(str(context.exception), UNDERAGE_MESSAGE)

    def test_user_as_keyword_argument(self):
        with self.assertRaises(ValueError):
            self.enter_club(user=User(years_ago(10)))

    def test_no_user_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.enter_club("not a user")

    def test_any_minor_among_several_users_raises(self):
        @require_adult
        def transfer(sender, receiver):
            return "ok"

        with self.assertRaises(ValueError):
            transfer(User(years_ago(40)), User(years_ago(12)))


if __name__ == "__main__":
    unittest.main()
