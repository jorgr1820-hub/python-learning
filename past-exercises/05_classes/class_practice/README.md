# Práctica de clases: Rectangle, Animal e Inventory

| Archivo | Ejercicio | Estado |
|---|---|---|
| `rectangle.py` | 1: `Rectangle` con área, perímetro y validación de negativos | ✅ |
| `animals.py` | 2: `Animal`, `Dog`, `Cat` con `speak()` sobrescrito | ✅ |
| `inventory.py` | 3: `Product` e `Inventory` | ✅ (ver "Diferencia con el enunciado") |
| `test_class_practice.py` | verificación de los tres | 18/18 ✅ |

Cómo correrlo (desde esta carpeta):

```bash
python3 -m unittest test_class_practice -v
python3 rectangle.py
python3 animals.py
python3 inventory.py
```

---

## Trazabilidad: enunciado → código → test

| # | El enunciado pide | Dónde | Test que lo verifica |
|---|---|---|---|
| 1 | `Rectangle` con atributos `width` y `height` | `Rectangle.__init__()` | `test_has_width_and_height` |
| 2 | `get_area()` retorna el área | `Rectangle.get_area()` | `test_example_1_area` → **75000** |
| 3 | `get_perimeter()` retorna el perímetro | `Rectangle.get_perimeter()` | `test_example_1_perimeter` → **1100** |
| 4 | Ningún valor negativo; si lo es, excepción con mensaje adecuado | `Rectangle.__init__()` lanza `ValueError(NEGATIVE_VALUE_MESSAGE)` | `test_negative_height_raises`, `test_negative_width_raises` |
| 5 | Ejemplo 1: entrada altura 250, ancho 300 → 75000 y 1100 | `main()` en `rectangle.py` | `test_main_example_1` |
| 6 | Ejemplo 2: altura -250 → "Existe un valor negativo, los valores deben ser positivos" | `main()` atrapa el `ValueError` e imprime el mensaje | `test_main_example_2` |
| 7 | `Animal` con nombre y `speak()` → "Hace un sonido" | `Animal` | `test_animal_has_name_and_generic_sound` |
| 8 | `Dog` sobrescribe `speak()` → "Guau" | `Dog.speak()` | `test_example_dog_says_guau` |
| 9 | `Cat` sobrescribe `speak()` → "Miau" | `Cat.speak()` | `test_cat_says_miau` |
| 10 | `Product` con nombre, precio y cantidad | `Product.__init__()` | `test_product_attributes` |
| 11 | `Inventory` guarda productos en una lista | `Inventory.products` | `test_products_are_stored_in_a_list` |
| 12 | Agregar un producto | `Inventory.add_product()` | `test_products_are_stored_in_a_list` |
| 13 | Mostrar todos los productos | `Inventory.show_products()` + `Product.__str__()` | `test_show_products` |
| 14 | Calcular el valor total del inventario | `Inventory.calculate_total_value_of_inventory()` | `test_example_total_value`, `test_empty_inventory_total_is_zero` |

Casos extra (no pedidos, pero protegen el comportamiento): el 0 se acepta (`test_zero_is_allowed`), una entrada que no es número se vuelve a pedir (`test_main_retries_on_non_number`) y `Dog`/`Cat` son `Animal` (`test_dog_and_cat_are_animals`).

---

## Diferencia con el enunciado

El ejemplo del inventario dice que el total es **34000**, pero con sus propios datos:

```
Mouse    5000 × 3 = 15000
Teclado  8000 × 2 = 16000
                    -----
                    31000
```

El 34000 solo sale si se invierten las cantidades (5000 × 2 + 8000 × 3), así que es casi seguro un error de dedo del enunciado. El código calcula precio × cantidad, que es la definición de valor de inventario, y el test espera **31000**.

El ejemplo también escribe `product.calculate_total_value_of_inventory` sin paréntesis y sobre un `product`. El total es responsabilidad del inventario (un producto no conoce a los demás), por eso es un método de `Inventory`: `inventory.calculate_total_value_of_inventory()`.

---

## Decisiones

- **Validación en el constructor:** así nunca existe un `Rectangle` inválido. Si se validara en `get_area()`, el objeto ya habría nacido roto.
- **El 0 se acepta:** el enunciado solo prohíbe negativos.
- **`ValueError`:** es la excepción estándar de Python para "el tipo es correcto pero el valor no".
- **El mensaje vive en una constante (`NEGATIVE_VALUE_MESSAGE`):** el código y el test usan el mismo texto, así que no se pueden desincronizar.
- **`int()` al leer la entrada:** con `float()` el área se imprimiría `75000.0` y no coincidiría con el ejemplo. Si se escribe algo que no es número, se vuelve a pedir en vez de que el programa se caiga.
- **`show_products()` imprime:** el enunciado dice "mostrar". El formato de cada línea vive en `Product.__str__()`, porque cada producto sabe describirse a sí mismo.
