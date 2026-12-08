"""Checks every requirement of the three exercises.

Run from this folder:  python3 -m unittest -v
"""

import unittest
from decimal import Decimal

from employee import Employee
from users import AdminUser, RegularUser, User
from vehicles import Car, Motorcycle, Vehicle


class EmployeeTests(unittest.TestCase):
    def test_promote_example(self):
        employee = Employee("Ana", 1000)
        employee.promote(0.1)
        self.assertEqual(employee.salary, Decimal("1100"))

    def test_name_and_salary_are_readable(self):
        employee = Employee("Ana", 1000)
        self.assertEqual(employee.name, "Ana")
        self.assertEqual(employee.salary, Decimal("1000"))

    def test_negative_salary_is_rejected_everywhere(self):
        with self.assertRaises(ValueError):
            Employee("Ana", -1)
        employee = Employee("Ana", 1000)
        with self.assertRaises(ValueError):
            employee.salary = -1
        self.assertEqual(employee.salary, Decimal("1000"))

    def test_promote_requires_positive_percentage(self):
        employee = Employee("Ana", 1000)
        for percentage in (0, -0.5):
            with self.assertRaises(ValueError):
                employee.promote(percentage)
        self.assertEqual(employee.salary, Decimal("1000"))

    def test_invalid_types_are_rejected(self):
        with self.assertRaises(TypeError):
            Employee("Ana", "mil")
        with self.assertRaises(ValueError):
            Employee("", 1000)


class UserTests(unittest.TestCase):
    def test_permission_example(self):
        self.assertTrue(AdminUser("Carlos").has_permission("delete"))
        self.assertFalse(RegularUser("Andrea").has_permission("delete"))

    def test_regular_user_can_read(self):
        self.assertTrue(RegularUser("Andrea").has_permission("read"))

    def test_roles(self):
        self.assertEqual(AdminUser("Carlos").get_role(), "admin")
        self.assertEqual(RegularUser("Andrea").get_role(), "regular")

    def test_user_is_abstract(self):
        with self.assertRaises(TypeError):
            User("Nobody")


class VehicleTests(unittest.TestCase):
    def test_get_info_examples(self):
        self.assertEqual(Car("Toyota", 2020, 4).get_info(),
                         "Toyota (2020) - 4 puertas")
        self.assertEqual(Motorcycle("Yamaha", 2022, "Deportiva").get_info(),
                         "Yamaha (2022) - Tipo: Deportiva")

    def test_base_get_info(self):
        self.assertEqual(Vehicle("Ford", 1965).get_info(), "Ford (1965)")

    def test_children_inherit_from_vehicle(self):
        self.assertIsInstance(Car("Toyota", 2020, 4), Vehicle)
        self.assertIsInstance(Motorcycle("Yamaha", 2022, "Deportiva"), Vehicle)

    def test_invalid_values_are_rejected(self):
        with self.assertRaises(ValueError):
            Car("Toyota", 2020, 0)
        with self.assertRaises(TypeError):
            Vehicle("Ford", "2020")
        with self.assertRaises(ValueError):
            Motorcycle("Yamaha", 2022, "")


if __name__ == "__main__":
    unittest.main()
