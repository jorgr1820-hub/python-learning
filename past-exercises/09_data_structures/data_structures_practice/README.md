# Práctica de estructuras de datos

| Archivo | Ejercicio | Estado |
|---|---|---|
| `stack.py` | 1: `Stack` con `push`, `pop` y `print_structure` | ✅ |
| `double_ended_queue.py` | 2: `DoubleEndedQueue` con `push_left`, `push_right`, `pop_left`, `pop_right` y `print_structure` | ✅ |
| `binary_tree.py` | 3: `BinaryTree` con `insert` y `print_structure` | ✅ |
| `test_data_structures.py` | verificación de los tres | 15/15 ✅ |

Cómo correrlo (desde esta carpeta):

```bash
python3 -m unittest test_data_structures -v
python3 stack.py
python3 double_ended_queue.py
python3 binary_tree.py
```

---

## Trazabilidad: enunciado → código → test

| # | El enunciado pide | Dónde | Test que lo verifica |
|---|---|---|---|
| 1 | Estructura de objetos que asemeje un Stack | `Node` + `Stack` (`top`) | `test_push_adds_on_top`, `test_pop_returns_last_pushed` |
| 2 | Stack: `push` para agregar nodos | `Stack.push()` | `test_push_adds_on_top` |
| 3 | Stack: `pop` para quitar nodos | `Stack.pop()` | `test_pop_returns_last_pushed`, `test_pop_empty_stack_raises` |
| 4 | Stack: método para hacer `print` de toda la estructura | `Stack.print_structure()` | `test_push_adds_on_top`, `test_print_empty_stack` |
| 5 | Estructura de objetos que asemeje un Double Ended Queue | `DequeNode` + `DoubleEndedQueue` (`head`, `tail`) | `test_push_left_and_push_right`, `test_pop_left_and_pop_right` |
| 6 | Deque: `push_left` y `push_right` | `DoubleEndedQueue.push_left()`, `.push_right()` | `test_push_left_and_push_right` |
| 7 | Deque: `pop_left` y `pop_right` | `DoubleEndedQueue.pop_left()`, `.pop_right()` | `test_pop_left_and_pop_right`, `test_popping_last_node_clears_both_ends`, `test_pop_left_empty_raises`, `test_pop_right_empty_raises` |
| 8 | Deque: método para hacer `print` de toda la estructura | `DoubleEndedQueue.print_structure()` | `test_push_left_and_push_right`, `test_print_empty_deque` |
| 9 | Estructura de objetos que asemeje un Binary Tree | `TreeNode` + `BinaryTree` (`root`, `insert()`) | `test_insert_places_smaller_left_and_bigger_right`, `test_duplicate_goes_to_the_right` |
| 10 | Árbol: método para hacer `print` de toda la estructura | `BinaryTree.print_structure()` + `_print_node()` | `test_print_shows_every_level`, `test_print_empty_tree` |
| 11 | Sin `lists`, `dicts`, `tuples` ni módulos como `collections` | los tres archivos | `test_source_files_do_not_use_forbidden_types` |

---

## Decisiones

- **Nodos enlazados en vez de colecciones:** cada nodo guarda su valor y una referencia al siguiente (o a sus hijos). La estructura solo recuerda `top`, `head`/`tail` o `root`; el resto se alcanza siguiendo los enlaces.
- **Deque con nodos dobles (`prev` y `next`):** con un solo enlace, `pop_right` tendría que recorrer toda la fila para encontrar al penúltimo. Con `prev` es inmediato.
- **Al sacar el último nodo del deque, `head` y `tail` quedan en `None`:** si solo se limpiara uno, el siguiente `push` dejaría la estructura inconsistente (`test_popping_last_node_clears_both_ends`).
- **`IndexError` al hacer `pop` en una estructura vacía:** es la misma excepción que lanza Python al hacer `pop` en una lista vacía. Devolver `None` escondería el error.
- **El árbol es de búsqueda:** el enunciado no dice cómo agregar nodos, así que `insert` pone los menores a la izquierda y los mayores o iguales a la derecha. Los repetidos no se pierden.
- **El árbol se imprime "acostado" con recursión:** derecha, nodo, izquierda; cada nivel agrega 4 espacios. La recursión reemplaza a la lista de nodos pendientes que se usaría para recorrerlo de otra forma.
- **`print_structure` como nombre:** el enunciado pide "un método para hacer print" sin darle nombre; un método llamado `print` se confundiría al leerlo con la función `print()` de Python.
- **El test de la restricción usa `ast`:** lee el código fuente de los tres archivos y falla si aparece una lista, diccionario, tupla, `list`/`dict`/`tuple`/`set` o un `import`. Los tests sí pueden usar módulos; la restricción es para las estructuras.
