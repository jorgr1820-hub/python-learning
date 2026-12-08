# Ejercicios extra — los 4 pilares de OOP

| Archivo | Ejercicio | Pilar principal | Estado |
|---|---|---|---|
| `employee.py` | 1 — `Employee` con `@property` y setters | encapsulamiento | ✅ |
| `users.py` | 2 — `User` abstracta, `AdminUser`, `RegularUser` | abstracción + polimorfismo | ✅ |
| `vehicles.py` | 3 — `Vehicle`, `Car`, `Motorcycle` | herencia + polimorfismo | ✅ |
| `test_extra_oop.py` | verificación de los tres | — | 13/13 ✅ |

---

## Trazabilidad: enunciado → código

| # | El enunciado pide | Dónde | Cómo lo verifico |
|---|---|---|---|
| 1 | Atributos privados `_name`, `_salary` | `Employee.__init__()` (vía setters) | Se guardan en `_name` / `_salary`. |
| 2 | `@property` y setter para mostrar nombre y salario | `Employee.name`, `Employee.salary` | `test_name_and_salary_are_readable` |
| 3 | El salario nunca es negativo | `Employee.salary` setter | Al crear, al asignar y al promover → `ValueError`. El salario no cambia si se rechaza. |
| 4 | `promote()` aumenta un porcentaje | `Employee.promote()` | `Employee("Ana", 1000).promote(0.1)` → **1100.00** |
| 5 | `User` abstracta con `get_role()` y `has_permission()` | `class User(ABC)` + `@abstractmethod` | `User("x")` → `TypeError` que nombra los dos métodos. |
| 6 | `AdminUser` siempre tiene permisos | `AdminUser.has_permission()` | `has_permission("delete")` → **True** |
| 7 | `RegularUser` tiene permisos limitados | `RegularUser.PERMISSIONS` | `"delete"` → **False**, `"read"` → **True** |
| 8 | `Vehicle` con `_brand`, `_year` y `get_info()` | `Vehicle` | `Vehicle("Ford", 1965).get_info()` → `Ford (1965)` |
| 9 | `Car` agrega puertas y sobrescribe `get_info()` | `Car.get_info()` | → `Toyota (2020) - 4 puertas` |
| 10 | `Motorcycle` agrega tipo y sobrescribe `get_info()` | `Motorcycle.get_info()` | → `Yamaha (2022) - Tipo: Deportiva` |

---

## Decisiones

| Decisión | Elegí | Por qué |
|---|---|---|
| Tipo del salario | `Decimal` redondeado a centavos | Con `float`, `1000 * 1.1` da `1100.0000000000002`. Por eso la salida es `1100.00` y no `1100`. |
| Dónde se valida el salario | solo en el setter | `__init__` y `promote()` asignan a través de `self.salary`, así la regla existe una sola vez. |
| `promote()` con 0 o negativo | `ValueError` | Una promoción que no aumenta o que baja el salario no es una promoción. |
| Permisos de `RegularUser` | `frozenset` como atributo de clase | Agregar un permiso es cambiar un dato, no la lógica. |
| `get_info()` de los hijos | `super().get_info()` + lo propio | El formato `Marca (año)` se escribe una sola vez en el padre. |
| Nombre del atributo de la moto | `_kind` | `type` es una función de Python y no conviene taparla. |
| Atributos de `Vehicle` | `@property` sin setter | Marca y año no cambian después de crear el vehículo. |

---

## Cómo correr

```bash
cd past-exercises/ejercicios_OOP/extra_oop
python3 employee.py
python3 users.py
python3 vehicles.py
python3 -m unittest -v
```
