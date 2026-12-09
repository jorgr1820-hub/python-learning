# Decoradores: log_call, require_numbers y require_adult — 2026-12-08

---

## 0. Ficha rapida

| | |
|---|---|
| **Fecha** | 2026-12-08 |
| **Tema** | Decoradores de funciones: envolver, validar antes de ejecutar, `functools.wraps`, `*args/**kwargs`, property calculada |
| **Archivos tocados** | `past-exercises/08_decorators/decorator_practice/` (`log_call.py`, `require_numbers.py`, `adult_user.py`, `test_decorators.py`, `README.md`), arboles en `past-exercises/README.md` y `CLAUDE.md` |
| **Estado** | Terminado. 20/20 tests pasan. |
| **Rama / PR** | `test`, commit `d12e7ed`. Entra en el PR 9 (abierto, sin merge). |
| **Conceptos nuevos** | Decorador, closure, `functools.wraps`, `*args/**kwargs` reenviados, `bool` es subclase de `int`, calculo de edad con fechas |
| **Pendientes** | Mergear el PR 9 |

---

## 1. La analogia maestra

Un **guardia en la puerta de una discoteca**. La discoteca (la funcion) no cambia. El guardia (el decorador) se para enfrente y todos tienen que pasar por el: uno anota quien entra y que se llevo al salir (`log_call`), otro revisa que todos traigan entrada valida (`require_numbers`), otro pide la cedula y no deja pasar a menores (`require_adult`). Si el guardia dice que no, nadie llega a la pista.

| Analogia | Concepto tecnico |
|---|---|
| La discoteca | la funcion original (`func`) |
| El guardia | la funcion `wrapper` que devuelve el decorador |
| Poner un guardia en la puerta | `@decorador` encima de `def` |
| Revisar a todos, vengan como vengan | `*args, **kwargs` |
| El guardia usa el nombre del local en su gafete | `functools.wraps(func)` |
| "No pasa" | `raise` antes de llamar a `func` |
| La cedula | `User.date_of_birth` |
| Calcular la edad mirando la cedula hoy | property `age` |

---

## 2. El mapa

```
@decorador                     equivale a:   func = decorador(func)
def func(...): ...

decorador(func)
   └── define wrapper(*args, **kwargs)
          ├── antes:   imprimir / validar  --falla--> raise (func NO corre)
          ├── result = func(*args, **kwargs)
          ├── despues: imprimir result (solo log_call)
          └── return result
   └── return wrapper   (con @wraps(func) -> conserva __name__ y __doc__)

adult_user.py
   User(date_of_birth) --age--> calculate_age(date_of_birth, date.today())
   @require_adult: busca User en args y kwargs -> age < 18 ? ValueError
```

---

## 3. Conceptos

### Decorador

**Que es:** una funcion que recibe una funcion y devuelve otra funcion que la envuelve.

**Por que existe:** para agregar comportamiento comun (registro, validacion, permisos) a muchas funciones sin copiar el mismo codigo dentro de cada una.

**Analogia:** el guardia de la puerta: la discoteca no sabe que existe.

**Codigo:**

```python
def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Llamando a {func.__name__} con args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} retornó {result}")
        return result
    return wrapper
```

**Que ocurre al ejecutar:** al cargar el modulo, `@log_call` ejecuta `add = log_call(add)`. Desde ese momento el nombre `add` apunta a `wrapper`, que recuerda la `func` original gracias al closure (la variable `func` queda viva dentro de `wrapper`). Cada llamada a `add(2, 3)` corre `wrapper`, que imprime, llama a la original y devuelve su resultado.

**Como verificar:** `python3 log_call.py` imprime `Llamando a add con args=(2, 3) kwargs={}` y `add retornó 5`.

**Que problema futuro evita:** tener el mismo `print` o la misma validacion repetidos en 20 funciones y olvidar actualizar uno.

**Donde se reusa:** `@property`, `@staticmethod` y `@abstractmethod` (ya usados en el repo), rutas de Flask (`@app.route`), `@login_required` de Django, `@pytest.fixture`.

### functools.wraps

**Que es:** un decorador para el `wrapper` que copia nombre, docstring y otros datos de la funcion original.

**Por que existe:** sin el, `add.__name__` seria `"wrapper"` y los errores y herramientas mostrarian el nombre equivocado.

**Analogia:** el gafete del guardia dice el nombre de la discoteca, no "guardia".

**Codigo:**

```python
@wraps(func)
def wrapper(*args, **kwargs):
    ...
```

**Que ocurre al ejecutar:** copia `__name__`, `__doc__`, `__module__` y guarda la original en `wrapper.__wrapped__`.

**Como verificar:** `test_keeps_function_name` revisa que `add.__name__ == "add"`.

**Que problema futuro evita:** mensajes de error y logs confusos; ademas `@require_adult` usa `func.__name__` en su mensaje.

**Donde se reusa:** en todo decorador que se escriba de ahora en adelante.

### *args y **kwargs en el wrapper

**Que es:** `*args` junta los parametros posicionales en una tupla y `**kwargs` los nombrados en un diccionario; al llamar `func(*args, **kwargs)` se vuelven a desempacar.

**Por que existe:** el decorador no sabe que parametros tiene la funcion que va a envolver.

**Analogia:** el guardia revisa a todos, vengan solos o en grupo.

**Codigo:**

```python
for position, value in enumerate(args):
    if not is_number(value):
        raise TypeError(...)
for name, value in kwargs.items():
    if not is_number(value):
        raise TypeError(...)
return func(*args, **kwargs)
```

**Que ocurre al ejecutar:** `multiply(4, b="2")` llega como `args=(4,)` y `kwargs={'b': '2'}`; el segundo `for` encuentra `'2'` y lanza el error antes de llamar a `multiply`.

**Como verificar:** `test_rejects_keyword_string` y `test_function_not_called_when_invalid`.

**Que problema futuro evita:** un decorador que solo revisa posicionales y deja pasar `multiply(a="x", b=2)`.

**Donde se reusa:** cualquier funcion que reenvie parametros a otra (envoltorios, `super().__init__(*args, **kwargs)`).

### bool es un int

**Que es:** en Python `bool` hereda de `int`: `isinstance(True, int)` es `True` y `True + 1 == 2`.

**Por que existe:** por historia del lenguaje; `True` y `False` valen 1 y 0.

**Analogia:** una entrada de cortesia que tecnicamente es una entrada, pero no es la que se vende.

**Codigo:**

```python
def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)
```

**Que ocurre al ejecutar:** para `True` la primera parte es verdadera y la segunda falsa, asi que se rechaza.

**Como verificar:** `test_rejects_bool`.

**Que problema futuro evita:** que `multiply(True, 2)` devuelva 2 en silencio.

**Donde se reusa:** validaciones de JSON y formularios, donde un `true` se cuela como numero.

### Property calculada (age)

**Que es:** un metodo que se lee como atributo (`user.age`, sin parentesis) y se calcula en cada acceso.

**Por que existe:** la edad depende de la fecha de hoy; si se guardara como atributo quedaria vieja al pasar un cumpleaños.

**Analogia:** no se anota la edad en la cedula; se calcula mirando la fecha de nacimiento.

**Codigo:**

```python
def calculate_age(date_of_birth, today):
    birthday_pending = (today.month, today.day) < (date_of_birth.month, date_of_birth.day)
    return today.year - date_of_birth.year - birthday_pending

@property
def age(self):
    return calculate_age(self.date_of_birth, date.today())
```

**Que ocurre al ejecutar:** se restan los años y, si este año todavia no llega el cumpleaños, la comparacion de tuplas da `True`, que vale 1 y se resta.

**Como verificar:** `test_calculate_age_before_and_after_birthday`: el dia antes del cumpleaños 18 da 17, ese dia da 18.

**Que problema futuro evita:** edades desfasadas un año y tests que fallan segun el dia en que se corren.

**Donde se reusa:** antiguedad de un empleado, dias de vencimiento, cualquier dato derivado de una fecha.

---

## 4. Errores que cometi

| Error | Que significa | Causa raiz | Como reconocerlo |
|-------|---------------|------------|------------------|
| No aplica | No aplica | No aplica | No aplica |

---

## 5. Decisiones de diseno

| | |
|---|---|
| **Decision** | `TypeError` en `require_numbers`, `ValueError` en `require_adult` |
| **Contexto** | El enunciado solo dice "arroje una excepcion" |
| **Razon** | Un texto en vez de un numero es un problema de tipo; un menor de edad es un `User` valido con un valor que no cumple la regla |
| **Alternativas** | Una excepcion propia (`UnderageUserError`) |
| **Impacto** | Quien llame puede atrapar cada caso por separado |
| **Futuro** | Si crece el proyecto, una excepcion propia hereda de `ValueError` sin romper nada |

| | |
|---|---|
| **Decision** | Rechazar `bool` como numero |
| **Contexto** | `isinstance(True, int)` es `True` |
| **Razon** | Pasar `True` a una funcion numerica casi siempre es un error |
| **Alternativas** | Aceptarlo por ser tecnicamente `int` |
| **Impacto** | `multiply(True, 2)` lanza `TypeError` |
| **Futuro** | No aplica |

| | |
|---|---|
| **Decision** | `calculate_age(date_of_birth, today)` fuera de la clase |
| **Contexto** | `age` depende de `date.today()`, que cambia cada dia |
| **Razon** | Poder probar el calculo con fechas fijas |
| **Alternativas** | Simular `date.today()` con `mock` |
| **Impacto** | Tests deterministas y una funcion reutilizable |
| **Futuro** | No aplica |

| | |
|---|---|
| **Decision** | Carpeta nueva `08_decorators/` |
| **Contexto** | Decoradores no es clases ni excepciones |
| **Razon** | Regla del repo: carpeta numerada nueva solo para un tema nuevo |
| **Alternativas** | Meterlo en `02_functions/` |
| **Impacto** | Se actualizaron los arboles de `past-exercises/README.md` y `CLAUDE.md` |
| **Futuro** | El proximo tema nuevo sera `09_` |

---

## 6. Codigo final

### log_call.py

```python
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
```

### require_numbers.py

```python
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
```

### adult_user.py

```python
"""Exercise 3: User with date_of_birth and age, plus a decorator that only
lets adult users through."""

from datetime import date
from functools import wraps

ADULT_AGE = 18
UNDERAGE_MESSAGE = "El usuario debe ser mayor de edad"


def calculate_age(date_of_birth, today):
    """Full years between date_of_birth and today."""
    # Subtract one year if this year's birthday has not happened yet.
    birthday_pending = (today.month, today.day) < (date_of_birth.month, date_of_birth.day)
    return today.year - date_of_birth.year - birthday_pending


class User:
    def __init__(self, date_of_birth):
        self.date_of_birth = date_of_birth

    @property
    def age(self):
        # Computed on every access so it is never out of date.
        return calculate_age(self.date_of_birth, date.today())


def require_adult(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        users = [value for value in (*args, *kwargs.values()) if isinstance(value, User)]
        if not users:
            raise TypeError(f"{func.__name__} debe recibir un User como parámetro")
        for user in users:
            if user.age < ADULT_AGE:
                raise ValueError(UNDERAGE_MESSAGE)
        return func(*args, **kwargs)
    return wrapper


@require_adult
def buy_alcohol(user):
    return f"Compra aprobada para un usuario de {user.age} años"


if __name__ == "__main__":
    adult = User(date(1995, 6, 15))
    minor = User(date(2015, 6, 15))

    print(buy_alcohol(adult))
    try:
        buy_alcohol(minor)
    except ValueError as error:
        print(error)
```

Los tests completos estan en `past-exercises/08_decorators/decorator_practice/test_decorators.py`.

---

## 7. El metodo

1. Buscar antes de escribir: no habia decoradores ni `date_of_birth` en el repo.
2. Decidir donde va segun las reglas: tema nuevo, numero siguiente, subcarpeta por tener varios archivos.
3. Listar lo que el enunciado no define (nombres, formato, que es "numero", edad minima, tipo de excepcion) y acordarlo antes de programar.
4. Separar lo que depende de la fecha real (`date.today()`) de la logica pura (`calculate_age`) para poder probarla.
5. Probar los bordes: el dia antes y el dia del cumpleaños, exactamente 18, `bool`, parametros nombrados.

---

## 8. Comandos usados

| Comando | Que hace | Por que se uso |
|---------|----------|----------------|
| `grep -rniE "decorat\|wraps\|date_of_birth" --include=*.py .` | Busca trabajo previo | No duplicar |
| `python3 -m unittest test_decorators -v` | Corre los 20 tests | Verificar |
| `python3 log_call.py` | Corre el ejemplo del decorador 1 | Ver la salida real |
| `git add past-exercises/08_decorators past-exercises/README.md CLAUDE.md` | Prepara solo los archivos de esta tarea | Commit limpio |
| `git push origin test` | Sube a la rama de trabajo | Entrega a Lyfter |

---

## 9. Pendientes

- [ ] Mergear el PR 9 con "Create a merge commit" y sincronizar `test` con `main`

---

## 10. Repaso de 10 minutos

1. `@decorador` sobre `def f` es lo mismo que `f = decorador(f)`.
2. El `wrapper` recibe `*args, **kwargs` y llama a `func(*args, **kwargs)`: asi sirve para cualquier funcion.
3. Siempre `@wraps(func)` en el `wrapper`.
4. Validar ANTES de llamar a `func`: si falla, la funcion original nunca corre.
5. Lo que depende de "hoy" va en una property; la logica pura, en una funcion que recibe la fecha.
