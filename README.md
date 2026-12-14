
<h1 align="center">ListaSonora</h1>

<p align="center">
  Reproductor de listas de música por comandos implementado con estructuras de datos enlazadas propias.<br>
  <b>Programación con Estructuras Lineales (PEL) · Caso final (B3 + B4)</b>
</p>

---

## Autores

**Grupo Chufy Music:** Joan Balbastre · Carlos Polo · Víctor Díez · Alejandro Castro

---

## Reparto del trabajo

Cada módulo tiene un responsable y lo revisa otro integrante distinto antes de integrarlo en la rama principal.

### Joan Balbastre: estructuras enlazadas
**Archivos:** `estructuras.py` (`Nodo`, `ListaDoble`, `Pila`, `Cola`), `pruebas/test_estructuras.py` · **Revisa:** el trabajo de Carlos

- `ListaDoble`: `primero`, `ultimo` y contador `n`, sin nodo cabecera ni lista circular; `es_vacia`, `__len__`, `insertar_final`, `insertar_despues` (lista vacía, tras el último y en medio), `insertar_en`, `eliminar` (nodo único, primero, último y en medio), `buscar` (E1) e `indice`.
- `Pila` enlazada simple con referencia a la cima y `Cola` enlazada simple con `frente` y `final`, con `IndexError` si están vacías.
- Costes exigidos: `insertar_final`, `insertar_despues`, `eliminar`, `__len__`, apilar/desapilar y encolar/desencolar en O(1).
- Al eliminar un nodo, dejar sus referencias `ant` y `sig` a `None`.
- Pruebas: todos los casos borde de la lista, la pila y la cola.
- Informe: cambios respecto al diseño del B3 y pregunta G3 (lista simplemente enlazada).

### Carlos Polo: reproductor
**Archivo:** `reproductor.py` · **Revisa:** el trabajo de Joan

- Clase `Reproductor`: estado (catálogo, lista, actual, historial, deshacer y peticiones) y los 15 comandos con sus mensajes exactos.
- Reglas del reproductor (C.1): canción actual, cuándo suena, eliminar y deshacer con posición, historial sin modificar la pila, canciones repetidas, conservación de la actual tras ordenar o invertir.
- Control de errores: ids inexistentes, lista vacía, argumentos incorrectos y comandos desconocidos, sin que el programa termine nunca con una excepción.
- Informe: limitaciones conocidas del programa.

### Víctor Díez: recursividad, ordenación de la lista y pruebas funcionales
**Archivos:** `estructuras.py` (métodos de `ListaDoble`), `main.py`, `pruebas/test_algoritmos.py` · **Revisa:** el trabajo de Alejandro

- D1 `duracion_total_rec` y su versión iterativa `duracion_total_iter`.
- D2 `canciones_de`: ids de un artista en el orden de la lista.
- D3 `invertir`: intercambio recursivo de `ant` y `sig` sin crear nodos.
- F2 `ordenar_insercion`: inserción reenlazando nodos, estable.
- F3 / D5 `ordenar_merge`: mitad con punteros lento/rápido, llamadas recursivas, mezcla iterativa estable y reconstrucción de `ant` y `ultimo`.
- `main.py`: lectura de argumentos, carga del catálogo y ejecución del fichero de comandos.
- Pruebas: estabilidad y ordenación de la lista, y ejecución del plan de pruebas funcional (13 casos) contra las salidas esperadas.
- Informe: preguntas de las Partes D (límite de recursión) y F (estabilidad), y resultado de las pruebas.

### Alejandro Castro: catálogo, búsquedas y eficiencia
**Archivos:** `cancion.py`, `algoritmos.py`, `eficiencia/experimentos.py`, `pruebas/test_algoritmos.py` · **Revisa:** el trabajo de Víctor

- Clase `Cancion` y su representación como texto (`m:ss` o `h:mm:ss`).
- Carga del catálogo desde CSV en UTF-8.
- F1 `ordenar_insercion_array`: ordenación del catálogo por id.
- E2 `busqueda_binaria_iter`, D4 `busqueda_binaria_rec` y E3 `busqueda_secuencial`.
- Pruebas: búsquedas y ordenación del catálogo.
- Estudio experimental (G2): los cuatro experimentos, con gráficas en `eficiencia/graficas/` y tablas.
- Informe: tabla de costes revisada (G1), resultados y discusión de G2, y pregunta de la Parte E.

### Trabajo común
- Diseño previo (B3) entre los cuatro.
- Integración de los módulos y revisión cruzada.
- Montaje final del informe y del ZIP de entrega.

### Trabajo común
- Diseño previo (B3) entre los cuatro.
- Integración de los módulos y revisión cruzada.
- Montaje final del informe y del ZIP de entrega.

---

## Descripción

ListaSonora gestiona una lista de reproducción a partir de un catálogo de canciones en CSV y un fichero de comandos. Permite avanzar y retroceder, insertar y eliminar canciones, deshacer eliminaciones, atender peticiones del público en orden de llegada, consultar el historial, buscar por artista, ordenar e invertir la lista.

Todas las estructuras que guardan el estado del reproductor están implementadas con nodos enlazados propios, sin usar colecciones de Python.

| Componente | Estructura | Motivo |
|---|---|---|
| Lista de reproducción | Lista doblemente enlazada | Avanzar, retroceder, insertar tras la actual y eliminar la actual en O(1) |
| Historial | Pila enlazada | Se consulta siempre lo más reciente primero |
| Deshacer | Pila enlazada | Se revierte primero la última eliminación |
| Peticiones | Cola enlazada (frente y final) | Atención por orden de llegada con encolar y desencolar en O(1) |
| Catálogo | Array (`list`) ordenado por id | Permite búsqueda binaria en O(log m) |

La justificación completa, los diagramas de punteros y el pseudocódigo están en el documento de diseño (B3).

---

## Requisitos

- Python 3.10 o superior
- Solo biblioteca estándar (`sys`, `time`, `random`, `csv`, `unittest`)
- `matplotlib`, únicamente para generar las gráficas del estudio de eficiencia

---

## Uso

```bash
python main.py catalogo.csv comandos.txt
```

El programa lee el catálogo, lo ordena por id, ejecuta los comandos uno por uno y escribe la salida por pantalla, repitiendo cada comando precedido de `> `.

### Comandos

| Comando | Descripción |
|---|---|
| `AGREGAR id` | Añade una canción del catálogo al final de la lista |
| `INSERTAR id` | Inserta una canción justo después de la actual |
| `SIGUIENTE` / `ANTERIOR` | Avanza o retrocede en la lista |
| `ELIMINAR` | Elimina la canción actual |
| `DESHACER` | Restaura la última canción eliminada en su posición |
| `IR_A id` | Salta a la primera aparición de una canción en la lista |
| `PEDIR id` | Registra una petición en la cola |
| `PROCESAR` | Pasa todas las peticiones a la lista en orden de llegada |
| `BUSCAR_ARTISTA nombre` | Lista los ids de un artista en el orden de la lista |
| `DURACION` | Duración total de la lista |
| `ORDENAR campo algoritmo` | Ordena por `titulo`, `artista` o `duracion` con `INSERCION` o `MERGE` |
| `INVERTIR` | Invierte el orden de la lista |
| `HISTORIAL n` | Muestra las n últimas canciones que han sonado |
| `MOSTRAR` | Muestra la lista y marca la canción actual con `*` |

### Ejemplo

```bash
python main.py pruebas/catalogo.csv pruebas/comandos_01.txt
```

```
> AGREGAR C002
Añadida: C002 Luz de marzo - Los Faros (3:32)
> AGREGAR C007
Añadida: C007 Río de invierno - Marta Solé (4:05)
> MOSTRAR
Lista (2 canciones):
* 1. C002 Luz de marzo - Los Faros (3:32)
  2. C007 Río de invierno - Marta Solé (4:05)
```

---

## Estructura del proyecto

```
├── main.py                  Punto de entrada
├── cancion.py               Clase Cancion
├── estructuras.py           Nodo, ListaDoble, Pila y Cola
├── algoritmos.py            Búsquedas y ordenación sobre el catálogo
├── reproductor.py           Clase Reproductor: estado y comandos
├── pruebas/
│   ├── test_estructuras.py  Pruebas unitarias de las estructuras y sus casos borde
│   ├── test_algoritmos.py   Pruebas de búsqueda, ordenación y estabilidad
│   ├── catalogo.csv         Catálogo del enunciado
│   ├── catalogo2.csv        Catálogo propio para estabilidad y duraciones largas
│   ├── comandos_XX.txt      Ficheros del plan de pruebas
│   └── esperada_XX.txt      Salida esperada de cada uno
├── eficiencia/
│   ├── experimentos.py      Estudio experimental (G2)
│   └── graficas/            Gráficas generadas
├── docs/
│   └── logo.png
└── informe.pdf              Informe del B4
```

---

## Interfaz pública

Se respetan los nombres del esqueleto de partida (Anexo A del enunciado), para que las pruebas del profesorado puedan importar las clases.

```python
# cancion.py
class Cancion(id, titulo, artista, duracion)     # __str__ → "C002 Luz de marzo - Los Faros (3:32)"

# estructuras.py
class Nodo(dato)                                  # dato, ant, sig
class ListaDoble                                  # primero, ultimo, n
    es_vacia(), __len__()
    insertar_final(dato), insertar_despues(nodo, dato), insertar_en(i, dato)
    eliminar(nodo), buscar(id), indice(nodo)
    duracion_total_rec(), duracion_total_iter()   # D1
    canciones_de(artista)                         # D2
    invertir()                                    # D3
    ordenar_insercion(clave)                      # F2
    ordenar_merge(clave)                          # F3, D5
class Pila                                        # apilar, desapilar, cima, es_vacia
class Cola                                        # encolar, desencolar, frente, es_vacia, __len__

# algoritmos.py
ordenar_insercion_array(v, clave)                 # F1
busqueda_secuencial(v, id)                        # E3
busqueda_binaria_iter(v, id)                      # E2
busqueda_binaria_rec(v, id, ini, fin)             # D4

# reproductor.py
class Reproductor(catalogo)
    ejecutar(linea)
```

`clave` es una función que extrae el campo por el que se ordena, por ejemplo `lambda c: c.duracion`.

---

## Algoritmos implementados

| Id | Algoritmo | Sobre | Detalle |
|---|---|---|---|
| E1 | Búsqueda secuencial | Lista enlazada | `IR_A` y `buscar(id)` |
| E2 | Búsqueda binaria iterativa | Catálogo | Usada por `AGREGAR`, `INSERTAR` y `PEDIR` |
| E3 | Búsqueda secuencial | Catálogo | Solo para la comparación experimental |
| F1 | Ordenación por inserción | Catálogo | Ordena por id al cargar |
| F2 | Ordenación por inserción | Lista enlazada | Reenlazando nodos, estable |
| F3 | Mergesort | Lista enlazada | Mitad con punteros lento/rápido, mezcla iterativa, estable |
| D1 | Duración total | Lista enlazada | Recursiva e iterativa |
| D2 | Canciones de un artista | Lista enlazada | Recursiva |
| D3 | Invertir | Lista enlazada | Recursiva, intercambiando `ant` y `sig` sin crear nodos |
| D4 | Búsqueda binaria recursiva | Catálogo | |
| D5 | Mergesort | Lista enlazada | Recursivo (F3) |

Ninguna ordenación ni búsqueda usa funciones de biblioteca (`sorted`, `list.sort`, `bisect`, `list.index` o `in`).

---

## Pruebas

Pruebas unitarias:

```bash
python -m unittest discover pruebas
```

Plan de pruebas funcionales (13 casos, diseñados en el B3). Cada caso compara la salida del programa con su salida esperada:

```bash
python main.py pruebas/catalogo.csv pruebas/comandos_05.txt > salida.txt
diff salida.txt pruebas/esperada_05.txt
```

En Windows, `fc salida.txt pruebas\esperada_05.txt`. Las pruebas 11 y 13 usan `pruebas/catalogo2.csv`.

| Caso | Qué comprueba |
|---|---|
| 01 | Ejemplo completo del enunciado (Anexo B) |
| 02 | Todos los comandos con la lista vacía |
| 03 | Entradas incorrectas y comandos desconocidos |
| 04–07 | Eliminar la única, la primera, la última y en medio, con deshacer |
| 08 | Insertar en lista vacía, tras la última y en medio |
| 09 | Cola de peticiones |
| 10 | Límites de la lista e historial |
| 11 | Estabilidad de las ordenaciones |
| 12 | Invertir y ordenar conservando la canción actual |
| 13 | Duraciones de más de una hora y búsqueda por artista |

---

## Estudio de eficiencia

```bash
python eficiencia/experimentos.py
```

Mide con `time.perf_counter()`, repitiendo cada medida y usando la media, para n = 500, 1000, 2000, 4000 y 8000:

1. Búsqueda secuencial frente a binaria en el catálogo (ids existentes e inexistentes)
2. Inserción frente a mergesort sobre la lista doble (datos aleatorios, ordenados e inversos)
3. Duración total recursiva frente a iterativa
4. `insertar_despues` en la lista enlazada frente a `list.insert(n // 2, x)` de Python

Las gráficas se guardan en `eficiencia/graficas/` y el análisis está en `informe.pdf`.

---

## Documentación

- **B3 · Documento de diseño previo:** especificación de los TAD, diagramas de punteros, pseudocódigo, diseño recursivo, previsión de costes y plan de pruebas.
- **B4 · Informe:** cambios respecto al diseño, tabla de costes revisada (G1), resultados experimentales (G2), respuestas a las preguntas de las Partes D, E, F y G (incluida G3), resultado de las pruebas y limitaciones conocidas.