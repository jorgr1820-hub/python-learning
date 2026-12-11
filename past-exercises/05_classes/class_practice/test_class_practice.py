"""Tests for rectangle.py, animals.py and inventory.py."""

import io
import unittest
from unittest.mock import patch

from animals import Animal, Cat, Dog
from inventory import Inventory, Product
from rectangle import NEGATIVE_VALUE_MESSAGE, Rectangle, main


class TestRectangle(unittest.TestCase):
    def test_has_width_and_height(self):
        rectangle = Rectangle(300, 250)
        self.assertEqual(rectangle.width, 300)
        self.assertEqual(rectangle.height, 250)

    def test_example_1_area(self):
        self.assertEqual(Rectangle(300, 250).get_area(), 75000)

    def test_example_1_perimeter(self):
        self.assertEqual(Rectangle(300, 250).get_perimeter(), 1100)

    def test_negative_height_raises(self):
        with self.assertRaises(ValueError) as context:
            Rectangle(300, -250)
        self.assertEqual(str(context.exception), NEGATIVE_VALUE_MESSAGE)

    def test_negative_width_raises(self):
        with self.assertRaises(ValueError):
            Rectangle(-300, 250)

    def test_zero_is_allowed(self):
        self.assertEqual(Rectangle(0, 5).get_area(), 0)

    def run_main(self, inputs):
        with patch("builtins.input", side_effect=inputs), \
                patch("sys.stdout", new_callable=io.StringIO) as output:
            main()
        return output.getvalue().splitlines()

    def test_main_example_1(self):
        self.assertEqual(self.run_main(["250", "300"]), ["75000", "1100"])

    def test_main_example_2(self):
        self.assertEqual(self.run_main(["-250", "300"]), [NEGATIVE_VALUE_MESSAGE])

    def test_main_retries_on_non_number(self):
        lines = self.run_main(["abc", "250", "300"])
        self.assertEqual(lines, ["Debe ingresar un numero entero.", "75000", "1100"])


class TestAnimals(unittest.TestCase):
    def test_animal_has_name_and_generic_sound(self):
        animal = Animal("Generic")
        self.assertEqual(animal.name, "Generic")
        self.assertEqual(animal.speak(), "Hace un sonido")

    def test_example_dog_says_guau(self):
        dog = Dog("Firulais")
        self.assertEqual(dog.name, "Firulais")
        self.assertEqual(dog.speak(), "Guau")

    def test_cat_says_miau(self):
        self.assertEqual(Cat("Michi").speak(), "Miau")

    def test_dog_and_cat_are_animals(self):
        self.assertIsInstance(Dog("a"), Animal)
        self.assertIsInstance(Cat("b"), Animal)


class TestInventory(unittest.TestCase):
    def setUp(self):
        self.inventory = Inventory()
        self.inventory.add_product(Product("Mouse", 5000, 3))
        self.inventory.add_product(Product("Teclado", 8000, 2))

    def test_product_attributes(self):
        product = Product("Mouse", 5000, 3)
        self.assertEqual((product.name, product.price, product.quantity), ("Mouse", 5000, 3))

    def test_products_are_stored_in_a_list(self):
        self.assertIsInstance(self.inventory.products, list)
        self.assertEqual(len(self.inventory.products), 2)

    def test_example_total_value(self):
        # The assignment prints 34000, but 5000 * 3 + 8000 * 2 = 31000.
        # See README.md, "Diferencia con el enunciado".
        self.assertEqual(self.inventory.calculate_total_value_of_inventory(), 31000)

    def test_empty_inventory_total_is_zero(self):
        self.assertEqual(Inventory().calculate_total_value_of_inventory(), 0)

    def test_show_products(self):
        with patch("sys.stdout", new_callable=io.StringIO) as output:
            self.inventory.show_products()
        self.assertEqual(output.getvalue().splitlines(), [
            "Mouse - Precio: 5000 - Cantidad: 3",
            "Teclado - Precio: 8000 - Cantidad: 2",
        ])


if __name__ == "__main__":
    unittest.main()
