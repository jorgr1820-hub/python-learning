# Práctica de decoradores

| Archivo | Ejercicio | Estado |
|---|---|---|
| `log_call.py` | 1: `@log_call` imprime parámetros y retorno | ✅ |
| `require_numbers.py` | 2: `@require_numbers` exige que todos los parámetros sean números | ✅ |
| `adult_user.py` | 3: `User` con `date_of_birth` y `age`, y `@require_adult` | ✅ |
| `usage_example.py` | ejemplo: `User` con los tres decoradores en uso, combinados | ✅ |
| `test_decorators.py` | verificación de los tres | 21/21 ✅ |

Cómo correrlo (desde esta carpeta):

```bash
python3 -m unittest test_decorators -v
python3 log_call.py
python3 require_numbers.py
python3 adult_user.py
python3 usage_example.py
```

---

## Trazabilidad: enunciado → código → test

| # | El enunciado pide | Dónde | Test que lo verifica |
|---|---|---|---|
| 1 | Decorador que imprime los parámetros de la función | `log_call()` → `wrapper`, primer `print` | `test_prints_positional_parameters_and_return`, `test_prints_keyword_parameters` |
| 2 | ...y su retorno | `log_call()` → `wrapper`, segundo `print` | mismos tests |
| 3 | Decorador que revisa que todos los parámetros sean números | `require_numbers()` + `is_number()` | `test_accepts_int_and_float`, `test_accepts_keyword_numbers` |
| 4 | ...y arroja una excepción si no lo son | `raise TypeError(...)` en `require_numbers()` | `test_rejects_string`, `test_rejects_keyword_string`, `test_rejects_none_and_list`, `test_rejects_bool`, `test_function_not_called_when_invalid` |
| 5 | `User` con atributo `date_of_birth` | `User.__init__()` | `test_has_date_of_birth` |
| 6 | `User` con property `age` | `User.age` + `calculate_age()` | `test_age_is_a_property`, `test_age_from_today`, `test_calculate_age_before_and_after_birthday` |
| 7 | Decorador para funciones que reciben un `User`, que revisa si es mayor de edad | `require_adult()` | `test_adult_passes`, `test_exactly_18_passes`, `test_user_as_keyword_argument` |
| 8 | ...y arroja una excepción si no lo es | `raise ValueError(UNDERAGE_MESSAGE)` | `test_minor_raises`, `test_any_minor_among_several_users_raises` |

Casos extra (no pedidos): `@log_call` conserva el nombre de la función (`test_keeps_function_name`) y `@require_adult` lanza `TypeError` si la función no recibe ningún `User` (`test_no_user_raises_type_error`).

---

## Decisiones

- **`functools.wraps`:** sin esto, la función decorada se llamaría `wrapper` y perdería su docstring. Eso se notaría en los mensajes de error, en los tests y en cualquier herramienta que muestre el nombre.
- **`*args, **kwargs` en cada `wrapper`:** así un mismo decorador sirve para funciones con cualquier cantidad de parámetros, posicionales o nombrados.
- **`bool` no cuenta como número:** en Python `True` es un `int` (vale 1). Para este decorador, `multiply(True, 2)` es casi seguro un error, así que se rechaza.
- **`TypeError` en el decorador 2:** el problema es el *tipo* del dato. En cambio, un menor de edad tiene el tipo correcto (`User`) con un *valor* que no cumple la regla, por eso ahí es `ValueError`.
- **La validación ocurre antes de llamar a la función:** si un dato no sirve, la función original nunca se ejecuta (`test_function_not_called_when_invalid`).
- **`age` es property y no atributo:** se calcula cada vez a partir de `date_of_birth`, así nunca queda desactualizada cuando pasa un cumpleaños.
- **`calculate_age(date_of_birth, today)` separada:** así el cálculo se prueba con fechas fijas (el día antes y el día del cumpleaños) sin depender de la fecha real en que se corren los tests.
- **Mayor de edad = 18:** la mayoría de edad en Costa Rica. Vive en la constante `ADULT_AGE`.
- **Decoradores apilados en `usage_example.py`:** se aplican de abajo hacia arriba. `@log_call` va arriba para que registre la llamada aunque la validación de abajo la rechace.
- **`User.__repr__`:** sin él, `@log_call` imprimiría `<adult_user.User object at 0x...>`, que no dice nada.
- **`@require_adult` revisa todos los `User`:** busca entre los parámetros posicionales y nombrados. Si cualquiera es menor, la función no se ejecuta.
