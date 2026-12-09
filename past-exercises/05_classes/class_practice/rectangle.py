"""Exercise 1: Rectangle with area, perimeter and negative-value validation."""

NEGATIVE_VALUE_MESSAGE = "Existe un valor negativo, los valores deben ser positivos"


class Rectangle:
    def __init__(self, width, height):
        # Validate before storing so an invalid Rectangle never exists.
        if width < 0 or height < 0:
            raise ValueError(NEGATIVE_VALUE_MESSAGE)
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)


def read_integer(prompt):
    """Ask until the user types a whole number."""
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Debe ingresar un numero entero.")


def main():
    height = read_integer("Ingrese la altura: ")
    width = read_integer("Ingrese el ancho: ")
    try:
        rectangle = Rectangle(width, height)
    except ValueError as error:
        print(error)
        return
    print(rectangle.get_area())
    print(rectangle.get_perimeter())


if __name__ == "__main__":
    main()
