# Práctica de algoritmos: bubble sort y bubble sort en reversa

| Archivo | Ejercicio | Estado |
|---|---|---|
| `bubble_sort.py` | `bubble_sort(numbers)` ordena una lista de números con bubble sort | ✅ |
| `bubble_sort.py` | `bubble_sort_reverse(numbers)` ordena igual, pero recorriendo la lista desde el final | ✅ |
| `test_bubble_sort.py` | verificación de las dos funciones | 17/17 ✅ |

Cómo correrlo (desde esta carpeta):

```bash
python3 -m unittest test_bubble_sort -v
python3 bubble_sort.py
```

Salida esperada de `python3 bubble_sort.py`:

```
[1, 2, 4, 5, 8]
[2, 4, 7, 9]
```

---

## Trazabilidad: enunciado → código → test

| # | Requisito | Dónde | Test que lo verifica |
|---|---|---|---|
| 1 | Ordenar `[5, 2, 8, 1, 4]` y obtener `[1, 2, 4, 5, 8]` | `bubble_sort()` + bloque `if __name__ == "__main__"` | `test_example_from_assignment` |
| 2 | Comparar elementos vecinos e intercambiarlos si están en desorden | `if numbers[j] > numbers[j + 1]` + intercambio por tuplas | `test_reverse_sorted`, `test_duplicates`, `test_negative_numbers` |
| 3 | Devolver la lista ordenada | `return numbers` | todos los tests |
| 4 | `bubble_sort_reverse`: ordenar `[9, 4, 7, 2]` y obtener `[2, 4, 7, 9]` | `bubble_sort_reverse()` + bloque `if __name__ == "__main__"` | `TestBubbleSortReverse.test_example_from_assignment` |
| 5 | `bubble_sort_reverse`: recorrer de atrás hacia adelante (`range(n - 1, i, -1)`) e intercambiar si `numbers[j] < numbers[j - 1]` | bucle interno de `bubble_sort_reverse()` | `TestBubbleSortReverse.test_reverse_sorted`, `test_duplicates`, `test_negative_numbers` |
| 6 | `bubble_sort_reverse`: devolver la lista ordenada | `return numbers` | todos los tests de `TestBubbleSortReverse` |

Casos extra (para las dos funciones): lista vacía (`test_empty_list`), un solo elemento (`test_single_element`), lista ya ordenada (`test_already_sorted`) y que ordena la misma lista recibida sin crear una copia (`test_sorts_in_place`). Además, `test_same_result_as_bubble_sort` comprueba que las dos versiones dan el mismo resultado.

---

## Decisiones

- **Carpeta `10_algorithms/`:** bubble sort es un algoritmo, no una estructura de datos, así que es un tema nuevo y le toca el siguiente número.
- **Bucle interno `range(n - i - 1)`:** después de cada pasada el número más grande que queda ya llegó al final, entonces no hace falta volver a compararlo.
- **Intercambio con tuplas** (`a, b = b, a`): es la forma idiomática en Python y evita una variable temporal.
- **Ordena en el lugar:** modifica la lista que recibe y además la devuelve, igual que el código original.
- **`bubble_sort_reverse` recorre al revés, pero ordena de menor a mayor:** el bucle interno va desde el final hacia `i`, y en cada pasada el número más pequeño "sube" hasta la posición `i`. Es el mismo algoritmo visto desde el otro extremo. Lo que va "en reversa" es el recorrido, no el orden del resultado.
- **Las dos funciones en `bubble_sort.py`:** son dos variantes del mismo algoritmo, así que es más fácil compararlas si están juntas.
- **`if __name__ == "__main__":`** para que el `print` del ejemplo no se ejecute cuando el test importa la función.
