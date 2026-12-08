"""Exercise 3 — Vehicle: inheritance and method overriding.

Car and Motorcycle reuse Vehicle's attributes and description, and extend
get_info() through super() instead of rewriting it.
"""

FIRST_CAR_YEAR = 1886


class Vehicle:
    """A vehicle identified by its brand and model year."""

    def __init__(self, brand: str, year: int) -> None:
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("brand must be a non-empty string.")
        if not isinstance(year, int) or isinstance(year, bool):
            raise TypeError(f"year must be an integer, got {year!r}.")
        if year < FIRST_CAR_YEAR:
            raise ValueError(
                f"year must be {FIRST_CAR_YEAR} or later, got {year}."
            )
        self._brand = brand.strip()
        self._year = year

    @property
    def brand(self) -> str:
        return self._brand

    @property
    def year(self) -> int:
        return self._year

    def get_info(self) -> str:
        return f"{self._brand} ({self._year})"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._brand!r}, {self._year})"


class Car(Vehicle):
    """A car adds its number of doors."""

    def __init__(self, brand: str, year: int, doors: int) -> None:
        super().__init__(brand, year)
        if not isinstance(doors, int) or isinstance(doors, bool) or doors <= 0:
            raise ValueError(
                f"doors must be a positive integer, got {doors!r}."
            )
        self._doors = doors

    @property
    def doors(self) -> int:
        return self._doors

    def get_info(self) -> str:
        return f"{super().get_info()} - {self._doors} puertas"


class Motorcycle(Vehicle):
    """A motorcycle adds its kind (sport, touring, scooter...)."""

    def __init__(self, brand: str, year: int, kind: str) -> None:
        super().__init__(brand, year)
        if not isinstance(kind, str) or not kind.strip():
            raise ValueError("kind must be a non-empty string.")
        self._kind = kind.strip()

    @property
    def kind(self) -> str:
        return self._kind

    def get_info(self) -> str:
        return f"{super().get_info()} - Tipo: {self._kind}"


if __name__ == "__main__":
    vehicle1 = Car("Toyota", 2020, 4)
    vehicle2 = Motorcycle("Yamaha", 2022, "Deportiva")

    print(vehicle1.get_info())  # Toyota (2020) - 4 puertas
    print(vehicle2.get_info())  # Yamaha (2022) - Tipo: Deportiva

    vehicles: list[Vehicle] = [Vehicle("Ford", 1965), vehicle1, vehicle2]
    for vehicle in vehicles:
        print(f"{vehicle!r:<28} -> {vehicle.get_info()}")
