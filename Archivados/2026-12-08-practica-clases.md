# Practica de clases: Rectangle, Animal e Inventory — 2026-12-08

---

## 0. Ficha rapida

| | |
|---|---|
| **Fecha** | 2026-12-08 |
| **Tema** | Clases basicas: atributos, metodos, validacion con excepciones, herencia y sobrescritura, composicion (una clase que guarda objetos de otra) |
| **Archivos tocados** | `past-exercises/05_classes/class_practice/` (`rectangle.py`, `animals.py`, `inventory.py`, `test_class_practice.py`, `README.md`) |
| **Estado** | Terminado. 18/18 tests pasan. |
| **Rama / PR** | `test`, commit `fae5993`. Sin PR todavia. |
| **Conceptos nuevos** | Validar en el constructor, `ValueError` con mensaje fijo, sobrescritura de metodos, composicion con lista, probar `input()`/`print()` con `unittest.mock.patch` |
| **Pendientes** | Confirmar con Lyfter el 34000 del ejemplo del inventario (con sus datos da 31000) |

---

## 1. La analogia maestra

Una **ferreteria**. El plano de una pieza (la clase) dice que medidas tiene y que se le puede preguntar. El inspector en la puerta de la fabrica (el constructor) rechaza piezas con medidas imposibles antes de que salgan. Los animales del mostrador son como los modelos de un mismo producto: todos traen el boton "hacer sonido" (heredado), pero cada modelo suena distinto (sobrescritura). Y el inventario es la estanteria: no fabrica productos, solo los guarda y sabe sumar cuanto vale lo que tiene.

| Analogia | Concepto tecnico |
|---|---|
| Plano de una pieza | `class Rectangle` |
| Medidas de la pieza | atributos `width`, `height` |
| Inspector en la puerta | validacion en `__init__` + `raise ValueError` |
| Boton "hacer sonido" heredado | `Animal.speak()` |
| Cada modelo suena distinto | `Dog.speak()` / `Cat.speak()` sobrescriben |
| Estanteria | `Inventory` con una lista `products` |
| Sumar lo que vale la estanteria | `calculate_total_value_of_inventory()` |

---

## 2. El mapa

```
rectangle.py
  Rectangle(width, height) --valida--> ValueError(NEGATIVE_VALUE_MESSAGE)
     ├── get_area()      -> width * height
     └── get_perimeter() -> 2 * (width + height)
  main(): input altura -> input ancho -> Rectangle -> print o mensaje de error

animals.py
  Animal(name).speak() -> "Hace un sonido"
     ├── Dog.speak() -> "Guau"
     └── Cat.speak() -> "Miau"

inventory.py
  Inventory.products: [Product, Product, ...]
     ├── add_product(product)
     ├── show_products()  -> print(str(product)) por cada uno
     └── calculate_total_value_of_inventory() -> sum(price * quantity)
```

---

## 3. Conceptos

### Validar en el constructor

**Que es:** revisar los datos dentro de `__init__` y lanzar una excepcion si son invalidos.

**Por que existe:** si el objeto se crea con datos malos, cualquier metodo que lo use despues da un resultado basura sin avisar.

**Analogia:** el inspector que rechaza la pieza en la puerta de la fabrica, no el cliente que la descubre rota en casa.

**Codigo:**

```python
def __init__(self, width, height):
    if width < 0 or height < 0:
        raise ValueError(NEGATIVE_VALUE_MESSAGE)
    self.width = width
    self.height = height
```

**Que ocurre al ejecutar:** `Rectangle(300, -250)` entra a `__init__`, la condicion es verdadera y `raise` corta la ejecucion. El objeto nunca termina de construirse y la variable no queda asignada.

**Como verificar:** `python3 -m unittest test_class_practice -k negative` pasa los dos tests.

**Que problema futuro evita:** areas negativas o perimetros sin sentido que se propagan a otros calculos.

**Donde se reusa:** `Employee` con salario no negativo en `extra_oop/`, modelos de Django (`clean()`), dataclasses con `__post_init__`.

### Sobrescritura de metodos (override)

**Que es:** una clase hija define un metodo con el mismo nombre que el del padre y reemplaza su comportamiento.

**Por que existe:** para que codigo que solo sabe "esto es un Animal" obtenga el sonido correcto de cada especie sin `if` por tipo.

**Analogia:** el mismo boton en modelos distintos de un juguete.

**Codigo:**

```python
class Animal:
    def speak(self):
        return "Hace un sonido"

class Dog(Animal):
    def speak(self):
        return "Guau"
```

**Que ocurre al ejecutar:** `Dog("Firulais").speak()` busca `speak` primero en `Dog`, lo encuentra y no llega a `Animal`. `name` si viene de `Animal.__init__`, porque `Dog` no lo redefine.

**Como verificar:** `python3 animals.py` imprime `Guau`.

**Que problema futuro evita:** cadenas de `if type(animal) == ...` que hay que tocar cada vez que llega una especie nueva.

**Donde se reusa:** `get_info()` de `Vehicle`/`Car`, `get_role()` de los usuarios, `__str__` en cualquier clase.

### Composicion: una clase que guarda objetos de otra

**Que es:** `Inventory` tiene una lista de `Product`; no hereda de `Product`.

**Por que existe:** un inventario no ES un producto, TIENE productos. La prueba "ES-UN" falla, asi que no corresponde herencia.

**Analogia:** la estanteria y lo que hay en ella.

**Codigo:**

```python
def calculate_total_value_of_inventory(self):
    return sum(product.price * product.quantity for product in self.products)
```

**Que ocurre al ejecutar:** el generador recorre la lista, calcula `price * quantity` por producto y `sum` los acumula. Con la lista vacia `sum` devuelve 0.

**Como verificar:** `python3 inventory.py` imprime `31000`.

**Que problema futuro evita:** meter en `Product` logica que depende de los demas productos, que un producto solo no puede conocer.

**Donde se reusa:** carrito de compras, `student_control` (lista de estudiantes), cualquier "coleccion de X".

### Probar input() y print() con unittest.mock.patch

**Que es:** reemplazar temporalmente `input` y `sys.stdout` para que el test escriba la entrada y lea la salida.

**Por que existe:** los ejemplos del enunciado son de consola; sin esto solo se podrian probar a mano.

**Analogia:** un actor que lee el guion del usuario y una grabadora que anota lo que dice el programa.

**Codigo:**

```python
with patch("builtins.input", side_effect=["-250", "300"]), \
        patch("sys.stdout", new_callable=io.StringIO) as output:
    main()
```

**Que ocurre al ejecutar:** cada `input()` devuelve el siguiente valor de la lista y cada `print()` escribe en un `StringIO` en memoria. Al salir del `with` todo vuelve a la normalidad.

**Como verificar:** `test_main_example_2` compara la salida con el mensaje exacto.

**Que problema futuro evita:** cambiar un texto de consola sin darse cuenta de que ya no coincide con el enunciado.

**Donde se reusa:** cualquier programa de menu por consola, como `student_control/menu.py`.

---

## 4. Errores que cometi

| Error | Que significa | Causa raiz | Como reconocerlo |
|-------|---------------|------------|------------------|
| `AssertionError: 31000 != 34000` | El test esperaba el numero del enunciado y el codigo dio otro | El ejemplo del enunciado esta mal: 5000 × 3 + 8000 × 2 = 31000 | Hacer la cuenta a mano antes de suponer que el codigo esta mal |

---

## 5. Decisiones de diseno

| | |
|---|---|
| **Decision** | El total del inventario es 31000, no 34000 |
| **Contexto** | El enunciado muestra 34000 con datos que dan 31000 |
| **Razon** | Valor de inventario = precio × cantidad. Forzar 34000 seria programar un error |
| **Alternativas** | Invertir cantidades o inventar otra formula para llegar a 34000 |
| **Impacto** | El test espera 31000 y el README explica la diferencia |
| **Futuro** | Si Lyfter aclara otra regla, se cambia un metodo y un test |

| | |
|---|---|
| **Decision** | Aceptar 0 en `Rectangle` |
| **Contexto** | El enunciado solo dice "ningun valor sea negativo" |
| **Razon** | Implementar al pie de la letra |
| **Alternativas** | Rechazar el 0 como en `oop_pillars/shapes.py` |
| **Impacto** | `Rectangle(0, 5).get_area()` es 0 |
| **Futuro** | Si se pide, se cambia `< 0` por `<= 0` |

| | |
|---|---|
| **Decision** | El total es metodo de `Inventory`, con parentesis |
| **Contexto** | El ejemplo escribe `product.calculate_total_value_of_inventory` |
| **Razon** | Un producto no conoce a los demas; el total es del inventario |
| **Alternativas** | `@property` para llamarlo sin parentesis |
| **Impacto** | Se usa `inventory.calculate_total_value_of_inventory()` |
| **Futuro** | No aplica |

| | |
|---|---|
| **Decision** | `int()` para leer altura y ancho |
| **Contexto** | El ejemplo imprime `75000`, no `75000.0` |
| **Razon** | Coincidir exactamente con la salida del enunciado |
| **Alternativas** | `float()` |
| **Impacto** | No se aceptan decimales por consola (la clase si los acepta) |
| **Futuro** | No aplica |

---

## 6. Codigo final

### rectangle.py

```python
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
```

### animals.py

```python
"""Exercise 2: Animal base class with Dog and Cat overriding speak()."""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Hace un sonido"


class Dog(Animal):
    def speak(self):
        return "Guau"


class Cat(Animal):
    def speak(self):
        return "Miau"


if __name__ == "__main__":
    dog = Dog("Firulais")
    print(dog.speak())  # Guau
```

### inventory.py

```python
"""Exercise 3: Product and an Inventory that stores products in a list."""


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - Precio: {self.price} - Cantidad: {self.quantity}"


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_products(self):
        for product in self.products:
            print(product)

    def calculate_total_value_of_inventory(self):
        return sum(product.price * product.quantity for product in self.products)


if __name__ == "__main__":
    product1 = Product("Mouse", 5000, 3)
    product2 = Product("Teclado", 8000, 2)

    inventory = Inventory()
    inventory.add_product(product1)
    inventory.add_product(product2)

    inventory.show_products()
    print(inventory.calculate_total_value_of_inventory())  # 31000 (the assignment says 34000, see README)
```

Los tests completos estan en `past-exercises/05_classes/class_practice/test_class_practice.py`.

---

## 7. El metodo

1. Buscar antes de escribir: habia un `Rectangle` viejo, pero con otros nombres y otras reglas, asi que no servia.
2. Listar las ambiguedades del enunciado y decidirlas antes de programar.
3. Convertir cada ejemplo del enunciado en un test.
4. Cuando un test falla, revisar primero el dato esperado y no solo el codigo. Aqui el error estaba en el enunciado.
5. Documentar la diferencia en vez de esconderla.

---

## 8. Comandos usados

| Comando | Que hace | Por que se uso |
|---------|----------|----------------|
| `grep -rniE "class (Rectangle\|Animal\|...)" --include=*.py .` | Busca clases y metodos con esos nombres | Ver si el ejercicio ya existia |
| `python3 -m unittest test_class_practice -v` | Corre los tests mostrando cada uno | Verificar los 18 casos |
| `printf '250\n300\n' \| python3 rectangle.py` | Simula lo que escribe el usuario | Probar el ejemplo 1 por consola |
| `git add past-exercises/05_classes/class_practice` | Prepara la carpeta nueva | Commit solo de esta tarea |
| `git push origin test` | Sube a la rama de trabajo | Entrega a Lyfter |

---

## 9. Pendientes

- [ ] Confirmar con Lyfter si el 34000 del ejemplo del inventario es un error del enunciado

---

## 10. Repaso de 10 minutos

1. Valida en el constructor: un objeto invalido nunca debe existir.
2. `ValueError` es la excepcion para "tipo correcto, valor incorrecto".
3. Sobrescribir un metodo = mismo nombre en la hija; Python busca primero en la hija.
4. "TIENE" pide composicion (una lista de objetos), "ES-UN" pide herencia.
5. Si un test contradice el enunciado, haz la cuenta a mano: el enunciado tambien se equivoca.
