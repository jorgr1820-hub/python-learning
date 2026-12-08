"""Exercise 1 — Employee: encapsulation with @property and setters.

Invariant: the salary is never negative.

Every write to the salary (the constructor, a direct assignment and
promote()) goes through the same setter, so the rule lives in one place.
"""

from decimal import Decimal, InvalidOperation

CENTS = Decimal("0.01")


def _to_decimal(value, field: str) -> Decimal:
    """Convert a number to Decimal without inheriting float noise.

    Going through str() turns 0.1 into Decimal("0.1") instead of
    Decimal("0.1000000000000000055511151231257827...").
    """
    if isinstance(value, bool):
        raise TypeError(f"{field} must be a number, got {value!r}.")
    try:
        return Decimal(str(value))
    except InvalidOperation:
        raise TypeError(f"{field} must be a number, got {value!r}.") from None


class Employee:
    """An employee with a validated name and a non-negative salary."""

    def __init__(self, name: str, salary) -> None:
        self.name = name
        self.salary = salary

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("name must be a non-empty string.")
        self._name = value.strip()

    @property
    def salary(self) -> Decimal:
        return self._salary

    @salary.setter
    def salary(self, value) -> None:
        amount = _to_decimal(value, "salary")
        if amount < 0:
            raise ValueError(f"salary cannot be negative, got {amount}.")
        self._salary = amount.quantize(CENTS)

    def promote(self, percentage) -> None:
        """Raise the salary by a fraction: 0.1 means +10%."""
        rate = _to_decimal(percentage, "percentage")
        if rate <= 0:
            raise ValueError(f"percentage must be positive, got {rate}.")
        self.salary = self._salary * (1 + rate)

    def __repr__(self) -> str:
        return f"Employee(name={self._name!r}, salary={self._salary})"


if __name__ == "__main__":
    employee = Employee("Ana", 1000)
    employee.promote(0.1)
    print(employee.salary)  # 1100.00

    for attempt in (lambda: Employee("Luis", -500),
                    lambda: setattr(employee, "salary", -1),
                    lambda: employee.promote(-0.5)):
        try:
            attempt()
        except ValueError as error:
            print(f"Rejected: {error}")

    print(employee)
